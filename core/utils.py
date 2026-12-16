"""Helpers used everywhere in river.

run_cmd() is the one way river runs a command on the system:

    result = run_cmd(["make", "-f", mk, "build"], log=build_dir / "compile.log", check=True)
"""

import os
import signal
import subprocess

KILL_GRACE_SECONDS = 5     # between SIGTERM and SIGKILL when a command is stopped


def run_cmd(cmd, cwd=None, env=None, log=None, timeout=None, check=False):
    """Run cmd and return a subprocess.CompletedProcess.

    cmd:     argument list, e.g. ["xrun", "-f", "sources.f"]. No shell is used, so
             there is no quoting to get wrong; a string is refused.
    cwd:     working directory (default: the current one).
    env:     extra environment variables, added to os.environ.
    log:     file for the output (stdout and stderr together); its directory is
             created and an existing file is replaced. Without log the output is
             returned in result.stdout.
    timeout: seconds. When it runs out, or on Ctrl-C, the command and every
             process it started are stopped (SIGTERM, then SIGKILL), and the
             exception (subprocess.TimeoutExpired, KeyboardInterrupt) is raised.
    check:   raise subprocess.CalledProcessError on a non-zero exit code.

    A program that does not exist raises FileNotFoundError.
    """
    if isinstance(cmd, (str, bytes)):
        raise TypeError("run_cmd takes an argument list, not a string: %r" % (cmd,))
    cmd = [str(arg) for arg in cmd]

    full_env = None
    if env:
        full_env = dict(os.environ)
        full_env.update({key: str(value) for key, value in env.items()})

    log_file = None
    if log is not None:
        os.makedirs(os.path.dirname(os.path.abspath(str(log))), exist_ok=True)
        log_file = open(str(log), "w", encoding="utf-8")

    try:
        proc = subprocess.Popen(
            cmd, cwd=cwd, env=full_env, stdin=subprocess.DEVNULL,
            stdout=log_file or subprocess.PIPE, stderr=subprocess.STDOUT,
            universal_newlines=True, errors="replace",
            start_new_session=True)      # own process group, so it can be stopped as a whole
        try:
            output, _ = proc.communicate(timeout=timeout)
        except BaseException:            # timeout or Ctrl-C: stop the whole process group
            for sig in (signal.SIGTERM, signal.SIGKILL):
                try:
                    os.killpg(proc.pid, sig)
                except ProcessLookupError:
                    break
                try:
                    proc.wait(timeout=KILL_GRACE_SECONDS)
                    break
                except subprocess.TimeoutExpired:
                    continue
            raise
    finally:
        if log_file:
            log_file.close()

    result = subprocess.CompletedProcess(cmd, proc.returncode, output)
    if check:
        result.check_returncode()
    return result
