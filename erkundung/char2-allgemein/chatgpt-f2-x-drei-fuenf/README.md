# Prüfer zu chatgpt-f2-x-drei-fuenf.md

Provenienz: SOURCES.txt. Es wird kein Repo-Checkout benötigt. Keine Eingangsregister von Profilen oder Inaktivmodellen, keine fremden Berichte.

## Start

    PYTHONSAFEPATH=1 sh run.sh

Benötigt Python 3 (Standardbibliothek), g++ (C++17, GNU/Clang-artiges unsigned __int128), POSIX sh, grep, cmp, mktemp. Die beiden Python-Umgebungsvariablen werden in produce.sh aufgehoben, damit lokale Modulimporte auch mit PYTHONSAFEPATH funktionieren. Keine Downloads oder Installation.

produce.sh erzeugt neue Ausgaben in einem angegebenen Ordner; run.sh benutzt einen temporären Ordner und vergleicht jeden Eintrag in ref/ byteweise. Die temporären Typtafeln werden nur im Lauf selbst erzeugt und anschließend entfernt. Bei Abweichung liefert cmp einen Fehlercode. Der Referenzlauf wurde separat ausgeführt.

## Programme

- fano.cpp: abgeleitet vom Opus-Programm csp.cpp (Blob in SOURCES.txt), vollständige lokale Fano-Hüllen modulo W. Neu: alle sieben Relationspunkte, gemeinsame skalare Syndromgleichung, Rankverlust der gekoppelten Spalten. Keine Enumeration realer Rechtswerte.
- support.cpp: eigener Suchbaum auf verschiedenen Typen (p,q,v,s), gemeinsame Ränge/Parität/K4; optional Codewort, Fehlpunktmenge, Normalenverlust und Gleichheits-Slotpreis. Der Codeworttest bei totalbudget 12 ist nur bei D_col≥11 vollständig; bei drei oder mehr Zusatzdimensionen bewusst gelockert. Die im Bericht verwendete Gleichheitsprüfung gilt genau für κ=7,k=0,r=t=2,j=8,9 und D_N=Δ=5.
- closure.py, glue.py, normal.py: verkürzte Bausteine aus dem eigenen Normalenquotienten-Bericht. Neu Kapazitätsschnitt im gemeinsamen Abschluss.
- keil_full.py: exakte lokale Keil-Unterräume, gemeinsame Masken, Ebenenfilter.
- joint.py: vollständiger Test auf die im Bericht angegebenen oberen D_N-Signaturen. Das zweite Argument begrenzt D_N nach unten, das dritte die erforderliche Schlüsselkapazität.
- independent.py: unabhängige kleine Rank-/Paritäts-/Inverse-Checks der ausgewiesenen Träger.
- ref/: Referenztexte, einschließlich absichtlich verfälschter K4- und Keilbedingungen.

Kein bestehender abstrakter Träger ist eine vollständige Faktorliste.
