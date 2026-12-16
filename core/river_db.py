"""RiverDB: the state of one run. Skeleton only; filled in at step 4.

How it is organised (river_arch.md 4.12):

- Data, not behaviour. It records what happens; it does not parse files,
  merge options, name builds, create directories or log.
- Three kinds of records: TestRecord (one per test, wraps its TestSpec),
  ModelRecord (one per model to build) and state events (every change, with
  a time stamp, replacing run_status.log).
- One writer. Only the main process (the scheduler) calls the add_*/set_*/
  record_* methods. Workers get a TestSpec and return a result; they never
  touch RiverDB. Everyone else (river status, reports, resume) only reads.
- Storage is private. All file access goes through _load() and _save(), so
  sqlite3 or a JSON file can be chosen later without changing the methods
  the rest of river calls.
"""


class TestState:
    """Where a test is. The order is the normal life of a test."""
    QUEUED = "queued"           # planned, not started
    WAITING = "waiting"         # its model is still building
    RUNNING = "running"         # simulating now
    PASSED = "passed"           # finished, no failures
    FAILED = "failed"           # finished with a failure, or could not run
    SKIPPED = "skipped"         # not run (its model failed, or stopped by the user)


class ModelState:
    """Where a model (a build) is."""
    QUEUED = "queued"           # needed, not started
    BUILDING = "building"       # compiling now
    READY = "ready"             # built now or reused
    FAILED = "failed"           # compile failed


class TestRecord:
    """One test of the run."""

    def __init__(self, spec, model):
        self.spec = spec                    # its TestSpec (test_spec.py)
        self.model = model                  # build name of the model it needs
        self.state = TestState.QUEUED       # where it is now (TestState)
        self.verdict = ""                   # PASS, FAIL, TIMEOUT, ... (from findings, step 4)
        self.signature = ""                 # failure signature, for grouping failures
        self.times = {}                     # when it entered each state: {'queued': t, 'running': t, 'done': t}


class ModelRecord:
    """One model the run needs."""

    def __init__(self, name):
        self.name = name                    # build name: the directory build/<name>
        self.state = ModelState.QUEUED      # where it is now (ModelState)
        self.log = ""                       # path of its compile.log


class RiverDB:
    """The record of one run, kept in run/<run>/river.db."""

    def __init__(self, path):
        self.path = path            # where it is stored: run/<run>/river.db
        self.tests = {}             # every test of the run: test_id -> TestRecord
        self.models = {}            # every model the run needs: name -> ModelRecord
        self.events = []            # every state change, in order: (time, test_id or model name, new state)

    # -- written by the scheduler only ----------------------------------------
    def add_tests(self, specs, model_of):
        """Add the planned tests; model_of(spec) gives each one's build name."""
        raise NotImplementedError

    def add_model(self, name):
        raise NotImplementedError

    def set_test_state(self, test_id, state):
        raise NotImplementedError

    def set_model_state(self, name, state):
        raise NotImplementedError

    def record_result(self, test_id, result):
        """Store a finished test's verdict, signature and times."""
        raise NotImplementedError

    # -- read by anyone -----------------------------------------------------------
    def tests_in(self, *states):
        """TestRecords in the given states (all when none given): status, resume, fail.list."""
        raise NotImplementedError

    def summary(self):
        """{state: count} for reports and river status."""
        raise NotImplementedError

    # -- storage (sqlite3 or JSON, open decision) -------------------------------------
    def _load(self):
        raise NotImplementedError

    def _save(self):
        raise NotImplementedError
