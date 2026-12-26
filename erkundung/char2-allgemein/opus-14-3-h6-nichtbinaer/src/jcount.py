"""Count the relation types J for n = 1, 2, 3 (expected 1, 7, 225)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kmc import jtypes
print(' '.join(str(len(jtypes(n))) for n in (1, 2, 3)))
