import argparse
import os

import river
from river.core.bench_options import add_bench_options

COMMANDS = {
    "run": "build the models the tests need, then run the tests",
    "dry_run": "show what run would do, without building or running",
    "status": "pass/fail/running counts and failures of a run",
    "builds": "models under build/ with configs, overrides and last use",
    "clean": "remove unused models and old run directories",
    "explain": "what an option or bench option does",
}


def build_parser():
    parser = argparse.ArgumentParser(prog="river", description="river %s - build and simulation flow" % river.__version__, add_help=False)
    parser.add_argument("-help", action="help", help="show this help")
    parser.add_argument("-version", action="version", version="river %s" % river.__version__)
    commands = parser.add_subparsers(dest="command", metavar="<command>", required=True)

    for name, text in COMMANDS.items():
        sub_parser = commands.add_parser(name, help=text, description=text, add_help=False)
        sub_parser.add_argument("-help", action="help", help="show this help")

        if name in ("run", "dry_run"):
            add_options(sub_parser)
            add_bench_options(sub_parser)

        elif name == "status":
            sub_parser.add_argument("run", nargs="?", help="run directory (default: run/last)")

        elif name == "explain":
            sub_parser.add_argument("name", help="option or bench option name")

        if name == "dry_run":
            sub_parser.add_argument("-json", type=int, choices=(0, 1), default=0, help="1: print JSON") 
    return parser


def add_options(parser):
    """Options every environment takes."""
    sub_parser = parser.add_argument_group("Run options")
    sub_parser.add_argument("-spec",            type=str, default=None, help="test spec file (test_opts.spec) that defines the test and its options")
    sub_parser.add_argument("-list",            type=str, default=None, help="List file with test names, one per line. Each test is refers to an opt file.")
    sub_parser.add_argument("-test",            metavar="FILE", default=None, help="test program (.s .S .c .elf .hex), relative to the .spec directory (default: <test_name>.* next to the .spec)")
    sub_parser.add_argument("-ip_root",         metavar="DIR", help="repository root (default: $IP_ROOT, then the directory that contains river/)")
    sub_parser.add_argument("-verbose",         type=int, choices=(0, 1, 2, 3, 4, 5), default=0, help="console detail: 0 info, 1 debug, 2 trace (default 0)")
    sub_parser.add_argument("-profile",         metavar="NAME", help="environment profile (default: the environment's own)")
    sub_parser.add_argument("-simulator",       choices=("xrun", "vcs", "verilator"), default="xrun", help="simulator (default xrun)")
    sub_parser.add_argument("-config",          metavar="[IP=]NAME", action="append", default=[], help="processor config; plain NAME is for the main IP; once per IP")
    sub_parser.add_argument("-override",        metavar="[IP:]KEY=VALUE", action="append", default=[], help="override one config define; repeatable")
    sub_parser.add_argument("-dump",            type=int, choices=(0, 1), default=0, help="1: build and run with waves (default 0)")
    sub_parser.add_argument("-coverage",        type=int, choices=(0, 1), default=0, help="1: build and run with coverage (default 0)")
    sub_parser.add_argument("-seed",            type=int, default=1, help="random seed, decimal integer (default 1)")
    sub_parser.add_argument("-repeat",          type=int, default=1, metavar="N", help="run each test N times with new seeds (default 1)")
    sub_parser.add_argument("-timeout",         type=int, default=0, metavar="N", help="stop the simulation after timeout ns; 0: no limit (default 0)")
    sub_parser.add_argument("-jobs",            type=int, default=1, metavar="N", help="tests run in parallel")
    sub_parser.add_argument("-run_name",        metavar="NAME", help="run directory name under run/ (default: a timestamp)")
    sub_parser.add_argument("-skip_build",      type=int, choices=(0, 1), default=0, help="1: use existing models only")
    sub_parser.add_argument("-keep",            type=int, choices=(0, 1), default=0, help="1: keep the directories of passing tests")


def option_parser():
    """The options alone, without sub-commands, for reading one layer (.spec, list line, command line).
    Not build_parser(): a sub-command parses into a fresh namespace and resets earlier layers to the defaults."""
    parser = argparse.ArgumentParser(prog="river", add_help=False)
    add_options(parser)
    add_bench_options(parser)
    return parser
