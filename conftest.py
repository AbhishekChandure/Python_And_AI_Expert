"""Lets each session's tests import the solution file next to them.

The repo runs pytest with --import-mode=importlib, which doesn't put a test's
folder on sys.path. This hook adds the folder of every test file pytest is
about to collect, so `from py02_fundamentals import to_number` works.
"""

import sys


def pytest_collect_file(file_path, parent):
    if file_path.suffix == ".py" and file_path.name.startswith("test_"):
        folder = str(file_path.parent)
        if folder not in sys.path:
            sys.path.insert(0, folder)
