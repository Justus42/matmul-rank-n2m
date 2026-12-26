# Prüfer für chatgpt-14-3-h4-achter.md

Lesestand `ad0725d5ceaed2e8c36feae9d00853621c8d07d1`. Reproduktion ohne Netzverbindung und ohne Repo-Änderung.

`PYTHONSAFEPATH=1 sh run.sh` (C++17, Python 3, POSIX utilities). Zwei unabhängig laufende Rechenketten, jeweils ein Prozess. Die Referenzen sind deterministisch. Das Skript erzeugt `work/` komplett neu. `run-n1.sh` ist der zusätzliche, separat reproduzierbare Symmetriepilot für N₁; sein CAP wird nicht zur Streichung benutzt.

- `input/`: nur notwendige übernommene Register.
- `src/asym0/`: Rang- und Richtungsprüfung; `src/witness/`: zusätzliche f₁-Prüfung mit Protokoll; `src/model/`: roher Lift der ersten 1 601 Orientierungen.
- `src/static/`, `src/deep/`: gemeinsame Code-/Shape-Prüfungen; `src/seven/`, `src/sevenAll/`: gesättigter Quotienten- und Transporterfilter, vollständiger zweiter Baum ohne Abkürzung am ersten Treffer.
- `sevenorbits.py`, `sevenrawall.py`: 768 Treffer zu 16 Bahnen und wirkliche Rohlabelprüfung.
- `controls.py`, `witnesscheck.py`: unabhängige Gegenproben und absichtlich verfälschte formale Kernbedingung.
- `assemble.py`: ausschließlich exakte Streichungen, alle CAP erhalten; gemeinsame Register in `ref/*-new.*`.
- `ref/repo-sha256.txt`: gelesene Eingänge. Keine Kopie fremder Berichte, kein CLAUDE.md.

Kein vollständiger H4-Ausschluss und keine Faktorliste eines binären 69ers. Die positiven Richtungs-/Orientierungstreffer sind nur notwendige Modelle; die 1 601 ersten rohen Kandidaten scheitern, weitere Orientierungen sind nicht damit ausgeschlossen.

Zusätzliche unabhängige Spaltenkontrolle der 16 Siebener-Bahnen (nach dem Hauptlauf):
```sh
(cd work/sevenAll && PYTHONSAFEPATH=1 python3 ../../sevenrawcheck.py > sevenrawcheck.out)
cmp work/sevenAll/sevenrawcheck.out ref/sevenrawcheck.out
```
