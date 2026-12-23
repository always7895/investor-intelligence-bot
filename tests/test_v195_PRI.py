"""Production processes run above normal priority: on 2026-12-23 pool runs starved behind other programs and were cut off."""
import os
import sys

import pytest

import core_primitives as cp
import v342_cycle
import v345_collect

READ = "import ctypes;k=ctypes.WinDLL('kernel32');k.GetCurrentProcess.restype=ctypes.c_void_p;print(k.GetPriorityClass(ctypes.c_void_p(k.GetCurrentProcess())))"


@pytest.mark.skipif(os.name != "nt", reason="Windows priority classes")
def test_children_and_the_process_itself_run_above_normal(tmp_path):
    assert v342_cycle._run([sys.executable, "-c", READ], tmp_path, seconds=60).stdout.split() == ["32768"]
    code = READ.replace("print(", "raise SystemExit(0 if 32768==").rstrip(")") + "))) else 7)"
    assert v345_collect._g([sys.executable, "-c", code], tmp_path, 60, None) == 0
    script = f"import sys;sys.path.insert(0,{str(cp.__file__).rsplit(os.sep, 1)[0]!r});import core_primitives as c;c.raise_priority();{READ}"
    assert v342_cycle._run([sys.executable, "-c", script], tmp_path, seconds=60).stdout.split() == ["32768"]
