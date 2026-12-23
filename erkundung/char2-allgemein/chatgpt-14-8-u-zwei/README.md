# Prüfer zum Bericht chatgpt-14-8-u-zwei.md

Aufruf: PYTHONSAFEPATH=1 sh run.sh

Benötigt Python 3 (Standardbibliothek), g++ mit C++17 und POSIX sh/diff.
Keine Netzverbindung, keine externen Eingabedateien oder Solver. Die Programme
erzeugen die Register vollständig neu. Die Referenz umfasst Zahlen je T, die
lokalen Simultanmodelle, beide quadratischen Tafeln und den unabhängigen Zweitprüfer.
Bei einem abweichenden Ergebnis endet run.sh nicht mit Erfolg. Der
volle Standardlauf dauerte 51,812 s und endete mit Code 0.

Lesestand: e6fb2e5e83d6232d4455b1791fd6dfceddf2ff7b.

- linear/search.py: vollständiges Q/T-Register für das lineare Büschel.
- linear/check.cpp: universeller Produktraumtest aus chatgpt-14-8-rest.md.
- linear/joint2.cpp: gemeinsamer Normalen-/Brent- und Rohfehler-Mehrreferenztest.
- linear/simul.cpp: gemeinsame Punktmasken und Paarbudget des letzten Dreiers.
- quad/q3.cpp: Viererräume in F₂⁹ und exakte Bahnen.
- quad/search3.py, quad/search4.py: T-Register der quadratischen Modelle.
- quad/quad.cpp: Spezialfarben, Produktraum und vorbereiteter Mehrreferenztest.
- quad/independent.cpp: separate Kodierung und Kontrolle des quadratischen
  Produktraumtests für sämtliche Spezialfarb-Fälle.
