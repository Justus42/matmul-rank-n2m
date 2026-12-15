Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable (Claude Code): Bewegung zwischen Schnitten — eine gemeinsame Brückenfrage

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15), `erkundung/LANDKARTE.md` und `erkundung/werkzeugregister.md`.

## Ausgangslage

Für eine Steigung über der jeweiligen Yang-Steigung hängen zwei Stränge am selben Engpass:

- **⟨4,2,m⟩:** (ZW) 2m ≤ 67e + 72·b_mov; es fehlt eine Schranke für die Bewegung b_mov der Produktsyzygien zwischen zwei Schnitten (`erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §2, gegengelesen in `erkundung/n2n/opus-gegenlesung-steigung-n4.md`).
- **⟨3,3,m⟩:** (M) 183e ≥ 7m + 90(υ − c); es fehlt c ≤ CΔ, oder schwächer δ_a ≤ C_a·e für die polynomielle Kodimension (`erkundung/chatgpt-dimension-drei-gesamtbericht.md` Teile II und III, nur Prosa; Satz F dort wird gerade gegengelesen).
- Peng und Wu arbeiten mit zwei gekoppelten Konduktoren (https://github.com/zxcipo753/all-field-matmul-lower-bounds, §2; CC BY 4.0), die unserem D^∨ und dem Dualspalt (DS) verwandt sind (`erkundung/n2n/chatgpt-moonshot-4210.md` §§2–4, `erkundung/n2n/opus-gegenlesung-ds.md`).
- Über festem 𝔽_q gelingt beides mit derselben Bauart (endlich viele annullierende Richtungen): `erkundung/n2n/chatgpt-produktvariante.md` und Satz F.

## Leitfrage

Lege die drei Sprachen nebeneinander: unser (DS)/(ZS)/(ZW), der Vierpunktschnitt (Lemma B) und die Konduktoren von Peng–Wu. Was ist die gemeinsame Größe, die sich zwischen Schnitten bewegt, und welche eine Brückenaussage würde in beiden Formaten zugleich eine Steigung über der Yang-Steigung liefern, über jedem Körper? Formuliere sie so genau, dass ein späterer Auftrag (ChatGPT oder Astra) sie direkt angreifen kann. Wenn du zeigen kannst, dass keine solche gemeinsame Aussage existiert, ist das ebenso ein Ergebnis.

Du hast freie Hand beim Weg. Die beiden Lokalmodelle (`erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §4.3; die Diagonalraumwarnung in Teil III.1 des Gesamtberichts) zeigen, woran rein lokale Argumente scheitern.

## Rahmen

- Rechnen erlaubt, Blöcke zu je höchstens 30 Minuten, höchstens drei. Kein Lean.
- Keine Arbeit an ⟨4,2,10⟩ bei Länge 62 und an ⟨4,2,5⟩.
- Neue Behauptungen so genau, dass Opus oder ChatGPT sie gezielt prüfen können.

## Form

`erkundung/fable-bruecke-schnitte.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen, jede markiert als „hergeleitet“, „übernommen (Quelle)“, „vermutet“ oder „offen“. Am Ende die Brückenfrage als Auftragsentwurf mit Abbruchregel und eine Empfehlung, an welches Modell. Programme dürfen unter `erkundung/bruecke-programme/` in denselben Pull Request. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
