

import argparse
import os

import river
from river.core.options import add_options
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
