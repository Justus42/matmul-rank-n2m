"""Verify the Brent equations mod p for the schemes used in this report."""
import sys, glob, os
from modp import load_scheme, check_brent, rank
import numpy as np
base = os.path.join(os.path.dirname(__file__), '..', '..', '..', 'steigung-fuenf', 'pappus')
vdir = os.path.join(os.path.dirname(__file__), '..', '..', '..', '..', 'verfahren')
files = sorted(glob.glob(os.path.join(vdir, '3x2x*-hk71.json'))) + sorted(glob.glob(os.path.join(base, '3x2x*-q*.json')))
for f in files:
    A, B, C = load_scheme(f)
    r, m = A.shape[0], B.shape[2]
    om = sum(1 for t in range(r) if rank(A[t]) == 2)
    print(os.path.basename(f), 'm', m, 'r', r, 'save', 5*m - r, 'brent', check_brent(A, B, C), 'Omega', om)
