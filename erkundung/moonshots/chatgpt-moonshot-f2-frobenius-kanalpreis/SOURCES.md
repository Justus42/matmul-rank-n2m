# Quellen und Dateien

Repo nur gelesen. Bezug d6feea36eaad850896195f712340290c5ec2a504, wie im vorherigen Dot-Moonshot (Merge #2220). Tragende Quellen:
- erkundung/a10-a12/opus-binaerer-schritt-m10-12.md
- erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md
- erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md
- erkundung/char2-allgemein/opus-gegenlesung-quadrikpreis.md
- erkundung/moonshots/claude/fable-randtyp-steigung.md
- Vorbericht chatgpt-moonshot-f2-relationsfreiheit.md, am 30.12.2026 um 19:38 UTC geliefert (Datei separat, noch nicht als Repo-Quelle vorausgesetzt).

Fables lib.py/raeume.py (GF(2^16), Frame) werden unverändert aus der vorigen Prüfablage verwendet. Prüfe jede neue Brent-Gleichung über F2 und im GF-Rahmen. s0/s2 sind die zuvor verwendeten binären 79er-Zeugen; s0 wird im neuen Lauf direkt geprüft.
- multicouple.py rekonstruiert den gekoppelten Zweirelationszeugen, keine Faktorlisten vorausgesetzt.
- newcheck.py erzeugt das Ergebnis frisch und verifiziert Brent und die individuellen Polynomnullbedingungen, Moore-Normierung, neue Preise und Gegenproben.
- normal_price.py prüft den abstrakten Kanal und die volle Matrixdarstellung unabhängig an allen 42 linken Rank-2-Labels.
- certificate.py, profiles.py sind unabhängig, reine Ganzzahlarithmetik.
- moving_universal.py, moving_subspace.py, moving_reduce.py, quadratic_univ.py, support_projection.py, support_reduce.py, frobquad.py, universal.py, check.py, verify.py: verwendete / wiederverwendete algebraische Hilfskerne der beiden Moonshots; ältere Hauptprogramme nicht Teil des neuen Referenzlaufs. Keine Scipy-Abhängigkeit.
- Vorige Prüfzeugen subspace_hits.json, support_reduce_hit.json dienen nur den alten optionalen Kontrollläufen.
