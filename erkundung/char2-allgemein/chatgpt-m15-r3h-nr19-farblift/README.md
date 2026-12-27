# R3h Nr. 19: Zwei gemeinsame Farbschnitte

Input is exactly the 272-row register from chatgpt-m15-r3h.zip,
ref/rest/19-cuts.txt, delivered on 27 December. Previous report/reference
hashes in ref/inputs.sha256. No foreign report text included.

Run from any directory: PYTHONSAFEPATH=1 sh /path/run.sh
C++17 and Python standard library. The main program exhaustively checks
actual colour decompositions at two ordinary points, leaving every other
point relaxed. All signatures in each test are coupled to the same Y
quotient. Independent Python code checks the full orbit map and a small
local instance (with an intentionally false quotient omission).

Output result.txt contains representatives, tested counts, and each orbit
certificate; result.log contains total counters. All results are compared
byte-for-byte in run.sh. A positive or CAP entry would not be an exclusion.

Scope: conditional on the previous R3h register; no other profile or width,
no new claim about the prior m'=14 register coverage.
