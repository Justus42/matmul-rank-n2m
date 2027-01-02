# Inputs and optional explorations
Canonical read-only reference main 1b40159cfdfad9308a8846a4c681a8365b2fa6b7.
s0.json: erkundung/moonshots/chatgpt-moonshot-f2-frobenius-kanalpreis/s0.json
Git blob d11fda0ab29af2264f8b2361064c70ce4c5de541 (the file has a final newline).
All mandatory verifier mathematics is documented in accompanying report.
Optional programs are exploratory; not required for the certificate. Run from
this directory with PYTHONPATH=. if desired (e.g. python3 optional/lp.py);
lp.py uses numpy and scipy for finding candidates, not for checking the identity.
Other optional searches concern failed conductor and scalar tests; no claims of
large-dimensional completeness are drawn from them. check.py reconstructs the
single-relation example using the idea of moving_universal.py from the previous
Moonshot, but with independent bit-vector code and full Brent verification.
