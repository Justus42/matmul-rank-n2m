"""Exact controls and the remaining seven-line test."""
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "codex-astra-a10-f2-aufzaehlung"))
from enumerate_fano import control

control()
sys.stdout.flush()
subprocess.run([sys.executable, "-I", "-B", HERE / "pappus.py"], check=True)
subprocess.run([sys.executable, "-I", "-B",
                HERE.parent / "fable-farben-jenseits-f2/fano_k.py"], check=True)
