# Prüfer zur straffen Kette und zum inaktiven Kern

Start: `./run.sh` (Python 3.10+, C++17, keine Zusatzpakete). Das Skript schreibt alle Textausgaben nach `ausgabe/` und kontrolliert abschließend die im Bericht genannten Ausschlusszahlen. Es greift weder auf das Netz noch auf Eingabedateien außerhalb dieses Ordners zu. Compiler über `CXX` wählbar.

- `budgets.py`, `rahmen-audit.cpp`: ganzzahlige Budgets und beschriftete Rahmen ohne Symmetriereduktion für Teil 1.
- `a13_anchor.py`: unveränderter Programmblock aus Justus42/matmul-rank-n2m, Commit b41250b2a98c75443d41f2fb960a8b68750e0de2, Datei erkundung/a10-a12/chatgpt-a13-restfall.md, Autor OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Für diese Übernahme liegt der Repository-Lizenztext bei.
- `marked.cpp`, `marked.py`, `marked-rank.py`: markierte Rahmen und universelle Rechtsquotienten. Der Normalenranglauf ist eine Kontrolle, die keine markierten Daten entfernt.
- `complete.py`, `grau.py`, `quot1.py`, `lift1-full.py`: bytegenaue binäre Pfad- und Produktraumrechnung, inklusive vollem Lift.
- `projected.cpp`, `quot1all.py`: projizierte Tests. Modi 3 und 4 bezeichnen Dreier- und Viererquotient, `extra` den Viererquotienten mit einem zusätzlichen reinen Erzeuger.

Alle Daten in `ausgabe/` beziehen sich nur auf die im Bericht genannten Filter und Teilfälle; sie enthalten keinen neuen 64er.
