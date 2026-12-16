"""Logging for river: Log creates and deletes named loggers.

    log = Log.create("river", level=logging.DEBUG)
    log.info("building %s", name)
    Log.delete("river")

Messages go to stderr, so stdout stays clean for command output (-version, -json).
"""

import logging
import sys

CONSOLE_FORMAT = "[%(asctime)s]   [%(levelname)s]  %(message)s"
FILE_FORMAT = "[%(asctime)s]   [%(levelname)s]   %(message)s"
TIME_FORMAT = "%H:%M:%S"


class Log():
    loggers = {}

    def __init__(self, name):
        self.name = name

    @classmethod
    def create(cls, log_name, level=logging.INFO):
        if log_name not in cls.loggers.keys():
            logger = logging.getLogger(log_name)
            logger.setLevel(level)
            handler = logging.StreamHandler(sys.stderr)
            formatter = logging.Formatter(CONSOLE_FORMAT, datefmt=TIME_FORMAT)
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            cls.loggers[log_name] = logger
        return cls.loggers[log_name]

    @classmethod
    def delete(cls, log_name):
        if log_name in cls.loggers:
            logger = cls.loggers[log_name]
            for handler in list(logger.handlers):   # a copy: the loop removes from the list
                handler.close()
                logger.removeHandler(handler)
            del cls.loggers[log_name]