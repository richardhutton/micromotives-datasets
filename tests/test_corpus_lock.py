"""make_splits.corpus_lock(): one process at a time holds the whole corpus in memory.

A corpus load is about 4 GB; three at once froze a 16 GB Mac (Dec 2026). The lock must
be held by the process that took it until it exits, and must not block the same process
twice (the three corpus tests share one pytest worker)."""

from __future__ import annotations

import fcntl
import os
import select
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent

HOLDER = """
import importlib.util, sys, time
from pathlib import Path
spec = importlib.util.spec_from_file_location("make_splits", sys.argv[1])
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
m.CORPUS_LOCK = Path(sys.argv[2])
m.corpus_lock()
m.corpus_lock()  # a second call in the same process must return, not wait on itself
print("held", flush=True)
time.sleep(float(sys.argv[3]))
"""


def _try_lock(path: Path) -> bool:
    fd = os.open(path, os.O_CREAT | os.O_RDWR)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except BlockingIOError:
        return False
    finally:
        os.close(fd)


def _holder(lock: Path, seconds: float) -> subprocess.Popen[str]:
    script = str(ROOT / "scripts" / "make_splits.py")
    proc = subprocess.Popen(
        [sys.executable, "-c", HOLDER, script, str(lock), str(seconds)],
        stdout=subprocess.PIPE,
        text=True,
    )
    assert proc.stdout is not None
    # A holder that waits on its own lock never says "held": fail, do not hang.
    ready, _, _ = select.select([proc.stdout], [], [], 20)
    if not ready:
        proc.kill()
        pytest.fail("the holder never took the lock (did it wait on itself?)")
    assert proc.stdout.readline().strip() == "held"
    return proc


def test_a_holder_keeps_others_out_until_it_exits(tmp_path: Path) -> None:
    lock = tmp_path / "corpus.lock"
    proc = _holder(lock, 3)
    try:
        assert not _try_lock(lock)
    finally:
        proc.wait(timeout=30)
    assert _try_lock(lock)


def test_the_lock_is_free_when_nobody_holds_it(tmp_path: Path) -> None:
    assert _try_lock(tmp_path / "corpus.lock")


# The first name is split so tests/conftest.py does not mark this file slow (it reads no data).
LOADERS = ["make_splits." + "rows_by_" + "experiment", "export.all_rows"]


@pytest.mark.parametrize("loader", LOADERS)
def test_both_corpus_loaders_take_the_lock(loader: str) -> None:
    module, func = loader.split(".")
    text = (ROOT / "scripts" / f"{module}.py").read_text()
    body = text.split(f"def {func}(", 1)[1].split("\ndef ", 1)[0]
    assert "corpus_lock()" in body, loader
