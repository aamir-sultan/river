"""TestSpec: everything river needs to know about one test.

The planner (step 2) makes one TestSpec per test spec (test_opts.spec) file and applies
the layers in order, each one setting only the options given in it:

    spec = TestSpec("testbase/lsu/basic_ldst/test_opts.spec")   # every default, then the .spec
    spec.apply(list_opts, cli_opts)          # {name: value} each; sets only the options it gives

Option values live in spec.opts, a dict ({'seed': 1, 'dump': 0, ...}), so a new
option in options.py needs no change here. River's own values are plain members.
"""

import os
import shlex

from river.core.options import option_parser

# Test type from the program's extension.
KINDS = {".s": "asm", ".S": "asm", ".c": "c", ".elf": "elf", ".hex": "hex", ".py": "script", ".sh": "script"}

MAIN_IP = "juniper"     # the IP a plain -config NAME or -override KEY=VALUE is for (later: from the profile)


def read_spec(path):
    """The options of a .spec file as {name: value}: name=value words, '#' starts a comment."""
    spec_opts = {}
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            for token in shlex.split(line, comments=True):
                if "=" in token:
                    key, value = token.split("=", 1)
                    spec_opts[key] = value
    return spec_opts


def test_kind(path):
    """'basic_ldst.s' -> 'asm'. Unknown extensions are an error."""
    ext = os.path.splitext(str(path))[1]
    if ext not in KINDS:
        raise ValueError("%s: unknown test type '%s' (known: %s)" % (path, ext, " ".join(sorted(KINDS))))
    return KINDS[ext]


class TestSpec:
    """One test: river's own members, plus opts holding every option value."""

    def __init__(self, spec_file):
        self.spec_file = os.path.abspath(spec_file)                         # the test's test_opts.spec file
        self.spec_dir = os.path.dirname(self.spec_file)                     # the directory that holds it
        self.test_name = os.path.basename(self.spec_dir)                    # run/<run_name>/<test_name>/
        self.opts = vars(option_parser().parse_args([]))                    # every option with its default: {'seed': 1, 'dump': 0, ...}
        self.populate()

    def populate(self):
        """Set the options the .spec file gives."""
        spec_opts = read_spec(self.spec_file)
        for key, value in spec_opts.items():
            if key not in self.opts:
                raise ValueError("%s: unknown option '%s'" % (self.spec_file, key))
            self.opts[key] = value

    def apply(self, *layers):
        """Apply layers in order (list line options, command line options): each is {name: value}
        and sets only the options it gives."""
        for layer in layers:
            for key, value in layer.items():
                if key not in self.opts:
                    raise ValueError("unknown option '%s'" % key)
                self.opts[key] = value

    def __repr__(self):
        """Shown by print() and in logs."""
        return "TestSpec(test_name=%r, spec_file=%r, opts=%r)" % (self.test_name, self.spec_file, self.opts)

    def plusargs(self):
        """Simulator plusargs that come from the spec itself."""
        args = ["+seed=%s" % self.opts["seed"]]
        if str(self.opts["timeout"]) != "0":
            args.append("+timeout=%s" % self.opts["timeout"])
        args += ["+%s=%s" % (name, value) for name, value in sorted(self.opts.items()) if name.startswith("bench_")]
        return args

    # def to_opt(self):
    #     """The lines of test_opts.spec: a runnable spec, each value with where it came from."""
    #     def line(text, key):
    #         source = self.provenance.get(key)
    #         return "%-50s # %s" % (text, source) if source else text

    #     lines = [line("-test %s" % self.source, "test")]
    #     for ip, config in self.configs.items():
    #         lines.append(line("-config %s=%s" % (ip, config), "config." + ip))
    #     for ip, defines in self.overrides.items():
    #         for key, value in defines.items():
    #             lines.append(line("-override %s:%s=%s" % (ip, key, value), "override.%s.%s" % (ip, key)))
    #     lines.append(line("-sim %s" % self.sim, "sim"))
    #     for key in ("dump", "coverage", "seed", "timeout"):
    #         lines.append(line("-%s %s" % (key, getattr(self, key)), key))
    #     for name, value in sorted(self.bench.items()):
    #         lines.append(line("-%s %s" % (name, value), name))
    #     return "\n".join(lines) + "\n"
