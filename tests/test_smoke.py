"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import docloom


def test_version_is_set() -> None:
    assert docloom.__version__
