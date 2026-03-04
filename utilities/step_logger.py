"""
utilities/step_logger.py
==========================================================
Thread-safe per-test step recorder.

How it works:
  • Every BasePage method and every test calls log_step(test_id, message).
  • test_id comes from:
        os.environ["PYTEST_CURRENT_TEST"].split(" ")[0]
    which pytest sets automatically to the full node id while a test runs.
  • html_report_plugin reads these steps via get_steps(item.nodeid)
    and renders them in the report.
==========================================================
"""

import threading

_lock  = threading.Lock()
_store: dict = {}   # { nodeid: [step_msg, step_msg, ...] }


def log_step(test_id: str, message: str) -> None:
    """Append one step message for the given test node id."""
    with _lock:
        _store.setdefault(test_id, []).append(message)


def get_steps(test_id: str) -> list:
    """Return a snapshot of all steps logged for this test."""
    with _lock:
        return list(_store.get(test_id, []))


def clear_steps(test_id: str) -> None:
    """Remove steps after the report has been built for this test."""
    with _lock:
        _store.pop(test_id, None)


def clear_all() -> None:
    """Wipe the entire store (called once at session start)."""
    with _lock:
        _store.clear()
