"""Top-level command dispatch for river.

Step 0 skeleton: knows the command names and the exit codes. Option parsing,
RunRequest and the commands themselves come next.
"""

import sys
import river
from river.core.options import *
from river.core.logger import *

# Exit codes (design section 3)
EXIT_OK = 0
EXIT_FAILURE = 1          # build or test failure
EXIT_USAGE = 2            # command-line error
EXIT_NOT_IMPLEMENTED = 3

# COMMANDS = {
#     "run": "Build the models the tests need, then run the tests",
#     "dry_run": "Show what run would do, without building or running",
#     "status": "Pass/fail/running counts and failures of a run",
#     "builds": "Models under build/ with configs, overrides and last use",
#     "clean": "Remove unused models and old run directories",
#     "explain": "What an option or bench option does",
# }


def usage():
    width = max(len(name) for name in COMMANDS)
    lines = ["river %s - build and simulation flow" % river.__version__, "",
             "usage: river <command> [options]", "", "commands:"]
    lines += ["  %-*s  %s" % (width, name, text) for name, text in COMMANDS.items()]
    lines += ["", "river -help        show this help",
              "river -version     show the version"]
    return "\n".join(lines)


def main(argv=None):
    """Run river with argv (default: sys.argv[1:]) and return the exit code."""
    # Get all the the command line arguments, except the program name. If argv is provided, use that instead.
    # opts = sys.argv[1:] if argv is None else list(argv)

    parser = build_parser();
    opts = parser.parse_args(argv)  # just to show errors and help, we don't use the Namespace yet

    if opts.verbose == 5:
        log_level = logging.DEBUG
    elif opts.verbose == 4:
        log_level = logging.INFO
    elif opts.verbose == 3:
        log_level = logging.WARNING
    elif opts.verbose == 2:
        log_level = logging.ERROR
    elif opts.verbose == 1:
        log_level = logging.CRITICAL
    else:
        log_level = logging.INFO 


    log = Log.create("river", level=log_level)
    log.debug("Arguments: %s {}", opts)

    command = opts.command
    if command == "run":
        log.info("Running...")
        return EXIT_NOT_IMPLEMENTED

    if command == "dry_run":
        log.info("Dry running...")
        return EXIT_NOT_IMPLEMENTED

    if command == "status":
        log.info("Reporting status...")
        return EXIT_NOT_IMPLEMENTED

    if command == "builds":
        log.info("Collecting builds...")
        return EXIT_NOT_IMPLEMENTED

    if command == "clean":
        log.info("Cleaning unused models and old run directories...")
        return EXIT_NOT_IMPLEMENTED

    if command == "explain":
        log.info("Explaining options...")
        return EXIT_NOT_IMPLEMENTED
