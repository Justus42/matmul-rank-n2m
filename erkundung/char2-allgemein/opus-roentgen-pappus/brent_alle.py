"""Exact Brent check (full trilinear identity) of all files used in the report."""
from scheme import load, brent_ok
P='/home/user/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/'
for f in ['3x2x13-r64-gf3-new.json','3x2x13-r64-gf4-new.json','3x2x14-r69-gf3-m7.json','3x2x14-r69-gf4-m7.json','3x2x15-r74-gf3.json','3x2x15-r74-gf4.json','3x2x16-r79-gf3.json','3x2x16-r79-pappus.json','3x2x16-r79-gf2.json']:
    S=load(P+f); print(f, S['F'].name, 'm', S['m'], 'r', S['r'], 'Brent mismatches', brent_ok(S)[0])
