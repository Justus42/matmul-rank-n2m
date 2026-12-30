Teil XIII. No network or third-party Python modules in the principal run.
Use: PYTHONSAFEPATH=1 sh run.sh
Needs Python 3, g++ (C++20), sha256sum, POSIX shell and xargs -P2.
All 142 card inputs come unchanged from the XII handoff. The original
manifest and exact rest table are included; not an enumeration of new profiles.

The principal run checks all necessary exclusions, the positive 79er,
mutants, independent root normals, literal gauge equivariance, and the rest.
The open/capped exploratory logs ref/explore231.txt and ref/lazy212.txt
are not exclusion certificates. The former can be replayed with xiii.cpp,
mode 1023, node cap 600, depth 22, on the 10 remaining 231 rows.
The latter used lazy13.py with system libz3.so.4 (optional), a timeout,
and opts/212_2_0.txt; do not treat "unknown" as unsat. Its timeout
and diagnostic output may not be deterministic. No such output is used
for any closure. The principal run has no Z3 dependency.
