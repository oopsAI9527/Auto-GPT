"""Long garbage collections, with the test they fall in, printed at the end."""
import gc
import os
import time

_started = [0.0]
_long = []


def _collected(phase, info):
    if info["generation"] != 2:
        return
    if phase == "start":
        _started[0] = time.perf_counter()
        return
    took = time.perf_counter() - _started[0]
    if took >= 0.15:
        _long.append((took, os.environ.get("PYTEST_CURRENT_TEST", "-")))


gc.callbacks.append(_collected)


def pytest_terminal_summary(terminalreporter):
    for took, test in _long:
        terminalreporter.write_line(f"GCLONG {took:.3f}s {test}")
