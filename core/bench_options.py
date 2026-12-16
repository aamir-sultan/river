"""Bench options: testbench knobs, -bench_<name> VALUE on the command line,
passed to the simulation as +bench_<name>=VALUE.

They differ per environment, so argparse does not declare them: cli.py
takes them out of argv before argparse runs (split), and later the
planner checks them against the profile's .bench files (load).

.bench file, one declaration per line, '#' starts a comment:

    # name                          type  default  help
    bench_axi4_max_response_delay   int   0        maximum AXI response delay in cycles
"""

# from collections import namedtuple

# PREFIX = "-bench_"

# BenchOption = namedtuple("BenchOption", "name type default help")


# def split(argv):
#     """Take the -bench_<name> VALUE pairs out of argv.

#     ['run', 'a.list', '-bench_x', '4'] -> (['run', 'a.list'], {'bench_x': '4'})
#     Raises ValueError when a bench option has no value or is given twice.
#     """
#     rest, values = [], {}
#     words = list(argv)
#     while words:
#         word = words.pop(0)
#         if not word.startswith(PREFIX):
#             rest.append(word)
#             continue
#         if not words or words[0].startswith("-"):
#             raise ValueError("%s needs a value" % word)
#         if word[1:] in values:
#             raise ValueError("%s is given twice" % word)
#         values[word[1:]] = words.pop(0)
#     return rest, values


# def load(paths):
#     """Read .bench files -> {name: BenchOption}."""
#     options = {}
#     for path in paths:
#         with open(str(path), encoding="utf-8") as handle:
#             for number, raw in enumerate(handle, 1):
#                 line = raw.split("#", 1)[0].strip()
#                 if not line:
#                     continue
#                 fields = line.split(None, 3)
#                 if len(fields) < 4 or not fields[0].startswith("bench_"):
#                     raise ValueError("%s:%d: expected 'bench_<name> type default help'" % (path, number))
#                 options[fields[0]] = BenchOption(*fields)
#     return options


# def plusargs(values):
#     """{'bench_x': '4'} -> ['+bench_x=4'], in name order."""
#     return ["+%s=%s" % (name, values[name]) for name in sorted(values)]

def add_bench_options(parser):
    """Options every environment takes."""
    sub_parser = parser.add_argument_group("Bench options")
    sub_parser.add_argument("-bench_x",             type=int, default=1, help="Testbench knob x (default 1)")
    sub_parser.add_argument("-bench_y",             type=str, default="default_string", help="Testbench knob y (default default_string)")
    sub_parser.add_argument("-bench_z",             type=int, choices=(0, 1), default=0, help="Testbench knob z (default 0)")