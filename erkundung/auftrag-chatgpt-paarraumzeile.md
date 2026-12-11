Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: eine schärfere Paarraum- oder Ω-Zeile am Extremalprofil

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Keine Repo-Änderung, kein Lean. Kleine Rechnungen sind erlaubt, wenn du sie mit Code und Ausgabe angibst.

## Lesebasis

- `erkundung/pruefung-claudecode-extremalprofil.md`: das LP-Ergebnis. Liegt `erkundung/claudecode-extremalprofil.md` (PR #951) schon auf `main`, lies dort auch die Zeilentabelle und das duale Zertifikat.
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md`: die Zeilen in Profilkoordinaten.
- `erkundung/char2-allgemein/opus-kette-63-13.md`: die Kette zu 63/13.

Nicht lesen und nicht verwenden: `antigravity-rangschranke.md`. Fable liest sie gerade gegen; ihre Zeilen sind ungeprüft.

## Lage

Das Optimum der 63/13-Zeilen ist ein Punkt mit d = d_Ω = q = 3m/26, u = 3m/13 und Δ_A = 6m/13. Am meisten bringt dort eine Verschärfung einer der drei Zeilen D_S ≤ u + d + q, q ≤ g + d und d_Ω ≤ d, mit dr/dε = 5/26 je Zeile.

## Ein Ziel

**Finde eine neue, charakteristikfreie Zeile, die am Extremalprofil verletzt ist.** Am besten ist es eine Verschärfung einer der drei Zeilen, etwa d_Ω ≤ d − c·q oder D_S ≤ u + d + q − c·(…). Sie muss aus der echten Zerlegung folgen (Brent-Gleichungen, Paarraum, Quotientenbasis), nicht nur aus Zählung.

Teilfrage 1: Welche der drei Zeilen ist am Profil d = d_Ω = q = 3m/26 am wahrscheinlichsten nicht scharf? Begründe am Inhalt der Herleitung, nicht am LP.

Teilfrage 2: Leite für diese eine Zeile eine Verschärfung her oder nenne die Stelle, an der sie scharf ist. Gibt es eine Verschärfung, dann nenne die neue Steigung, die sie im LP ergibt, gerechnet oder abgeschätzt.

## Form

- Deutsch, Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Keine Statuswörter.

**Abbruchregel:** Höchstens zwei Teilfragen. Ist die gewählte Zeile am Profil scharf, also gibt es eine echte Konfiguration mit Gleichheit, dann beschreibe sie und hör auf.
