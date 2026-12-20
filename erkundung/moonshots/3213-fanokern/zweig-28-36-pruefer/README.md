# 28/36, δ=10 und t=5

Python 3.10+; keine Drittbibliothek für die binären Rechnungen.
Für models.py im direkten Suchmodus ist libz3.so.4 erforderlich.
source.py ist der unveränderte Prüfer aus dem GitHub-Lesestand des Berichts.

Von hier aus ausführen:
- python3 normal.py : alle 48 Projektionsränge, 32 Normaldatensätze je K=5-Profil.
- python3 gadgets.py --spare : vollständige Liste der inaktiven Helfer, 24 Profile, 1203 Versuche; das unabhängig wiederholte Resultat liegt in spare-check.out.
- python3 gadgets.py --full 0 1 2 3 4 : vollständige Motivlisten dieser fünf Profile auch mit aktiven Helfern; 77442 Versuche.
- python3 gadgets.py : begrenzter Motivlauf.
- python3 gadgets.py --improve 0 1 3 4 5 6 : lokale Variation der gekoppelten Normalteilwerte, kein Flip-Schritt in einer vollständigen Zerlegung.
- python3 normal.py --walk : weiterer Versuch mit gekoppelten Normalbits.
- python3 models.py : Boolescher Zeitlimit-Lauf für K=5; die frühere Grundfassung lief mit 10 s, die beigefügte Fassung ergänzt Implikationen für auf K_i aktive Terme und hat 12 s je Profil.
- python3 check.py : unabhängige Normalrekonstruktion und innerer Test für eventuell gespeicherte äußere SMT-Faktoren. Es gibt im vorliegenden Paket keinen solchen Treffer.
- python3 overview.py : Profil-CSV aus den eingefrorenen Ausgaben erzeugen.

Die Befunde „kein Kandidat“ sind nur für die expliziten vollständigen Motivlisten erschöpfend, nicht für ein vollständiges Breiten-/Kernprofil. Die übrigen Ausgaben unterliegen Stichproben oder Zeitgrenzen.
