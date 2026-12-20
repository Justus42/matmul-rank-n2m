Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): binärer Dreizehner, Zweig 28/36 (δ = 10, t = 5)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als **eine .md-Datei**, Programme und Ausgaben als ZIP.

## Lage

Für R_F₂(⟨3,2,13⟩) = 65 sind die gesättigten Profile (A₁₃) über Opus' Abstieg und deinen Restfall erledigt (`erkundung/a10-a12/opus-moonshot-a13-f2.md`, `erkundung/a10-a12/chatgpt-a13-restfall.md`, beide ungegengelesen). Offen sind die ungesättigten Profile. Dort bleibt der feste Fano-Zweig mit 26 bis 28 Innentermen (`chatgpt-3213-rand25-normalzeilen.md`, sieben Tabellenzeilen).

Dein letzter Bericht `chatgpt-3213-ausgabequotient.md` (Prüfer unter `ausgabequotient-pruefer/`, vom Begleitchat nachgelaufen) zeigt:
- Alle Ausgabereparaturen liegen in einem Raum D der Dimension δ − 2 dim U*. Für 28/36 ist D = 0: Die Außenausgaben sind durch Außenprodukte und U eindeutig bestimmt.
- Der innere Ergänzungstest modulo D ist für feste Außenprodukte und festes U* exakt (positiv anhebbar, negativ endgültig).
- U lässt sich kanonisch aus (k_i, r_i) aufbauen; es gibt 48 Breiten-/Kernprofile.
- Offen ist, welche Außenprodukträume P den 28/36-Typ realisieren.

## Frage

Entscheide den Zweig 28/36 (δ = 10, t = 5): Gibt es einen Außenproduktraum P mit kanonischem U, dessen drei Gruppen samt gekoppelten Normalteilwerten realisierbar sind und der den inneren Test modulo D besteht? Vorgehen nach deinem §4: erst Gruppen und Teilwerte erzeugen, dann die Normalzeilen über das lineare System, dann sofort den inneren Test.

**Abbruchregel:** nur der Zweig 28/36. Lässt er sich nicht vollständig aufzählen, beschreibe genau, welche Profile erledigt sind und welche offen bleiben, und höre auf. Keine anderen δ.

## Lieferung

Ein Bericht `chatgpt-3213-zweig-28-36.md`. Bei einem Treffer: die vollständige Zerlegung mit Brent-Prüfung. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Keine Statuswörter außer „vermutet“.
