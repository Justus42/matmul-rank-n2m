Außerhalb der Stufen, ungeprüft, kein Status.

# Werkzeugregister: wo welches Werkzeug sonst noch trägt

Angelegt vom Begleitchat am 15.12.2026 auf Wunsch von Justus. Das Register sammelt, ob ein Werkzeug, das für ein Format entwickelt wurde, auch in einem anderen Format trägt: anderes n, Charakteristik 2, andere kleinste Dimension. Es ist ein Wegweiser zu den Berichten, keine eigene Quelle. Maßgeblich ist immer die genannte Datei.

## Regeln

- Der Begleitchat führt das Register bei jeder Ablage nach, in der ein Bericht eine Übertragung prüft. Andere Agenten ändern es nicht. Sie liefern ihre Befunde im eigenen Bericht, am besten schon als Tabellenzeile im Format unten.
- Jede Zeile nennt eine Quelle. Ohne Quelle gibt es keine Zeile.
- Ein negativer Befund („greift nicht“, „kein Ausschluss“) ist ebenso eine Zeile wie ein positiver. Er erspart den nächsten Versuch.
- Marken wie in der Landkarte: **nur Prosa**, **vom Begleitchat nachgerechnet**, **gegengelesen durch …**, **Lean in der Erkundung**, **geprüft**, dazu **offen** für eine noch nicht untersuchte Übertragung.
- Ein Werkzeug, das in einer Zeile „trägt“, ist damit nicht bewiesen. Die Zeile sagt nur, was der genannte Bericht behauptet.

## A. Innerhalb von ⟨n,2,m⟩

| Werkzeug | Herkunft | Übertragen auf | Befund | Marke | Quelle |
|---|---|---|---|---|---|
| Quadratische Relationen, Relationsrang, quadratische Rückkehr | ⟨3,2,m⟩ | ⟨4,2,5⟩, alte Restfälle | Fall 5‑6: Zweig dim D = 1 fällt; Fall 5‑7: greift nicht (Diagonalmodell über GF(17)) | nur Prosa | `erkundung/chatgpt-transfer-32m-auf-425.md` |
| Kette über den gemeinsamen Kern (Yang + 1) | ⟨n,2,m⟩, n ≥ 5 | ⟨4,2,m⟩ | greift nicht: l-Koeffizient bei n = 4 negativ; n = 4 brauchte eigene Kette | vom Begleitchat nachgerechnet | `erkundung/n2n/begleitchat-lesenotiz-allgemein.md` |
| Kernbuchführung, modellfreie Dualisierung | ⟨4,2,m⟩ | A₁₀ (⟨3,2,10⟩, Länge 49, 2 ≠ 0) | kein vollständiger Ausschluss; Buchführung im A₁₀-Profil exakt | nur Prosa | `erkundung/char2-allgemein/chatgpt-a10-neue-werkzeuge.md` |
| Defektträger | aus derselben Linie | A₁₀ | Teilausschluss in Chart F | gegengelesen durch Opus (#1225) | `erkundung/char2-allgemein/chatgpt-a10-defekttraeger.md`, `…/opus-gegenlesung-a10-defekttraeger.md` |
| Dualspalt (DS) Δ ≤ υ | ⟨4,2,10⟩, Länge 62 | ⟨4,2,m⟩, jede Länge 6m + e | trägt | gegengelesen durch Opus (#1226) | `erkundung/n2n/chatgpt-moonshot-4210.md`, `erkundung/n2n/opus-gegenlesung-ds.md` |
| Dualspalt (DS) | ⟨4,2,m⟩ | ⟨n,2,m⟩, n ≥ 5 | nicht untersucht | offen | — |
| Höherer Abschluss (AS), (R_k) | ⟨4,2,m⟩, Charakteristik 0 oder groß | jeder Körper | Frobenius-Abstieg schließt die Charakteristiklücke; daraus bedingter Aufpreis (K1) | nur Prosa, Rechnung vom Begleitchat nachgerechnet | `erkundung/fable-grundfragen.md` §3.3; `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §4.1 |
| Zweitschnitt-Bewegung (ZW) | ⟨4,2,m⟩ | ⟨n,2,m⟩, n ≥ 5 | dieselbe Route, bedingt, Formel (23) | nur Prosa | `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §2.3 |
| Produkt- und Spektralschranke über 𝔽_q | ⟨n,2,m⟩, n ≥ 5 | ⟨4,2,m⟩ | Steigung über 6 über festem 𝔽_q, keine körperunabhängige Konstante | gegengelesen durch Opus (n ≥ 5); n = 4 vom Begleitchat nicht eigens geprüft | `erkundung/n2n/chatgpt-produktvariante.md`; Moonshot Steigung §5 |

## B. Andere kleinste Dimension (⟨n,3,m⟩ und darüber)

Das Format ⟨n,p,m⟩ hat denselben Rang für jede Vertauschung von n, p und m. „Innere Dimension 3“ heißt also: Die kleinste der drei Dimensionen ist 3, das kleinste neue Format ist ⟨3,3,m⟩.

Noch leer. Die Erkundung `erkundung/auftrag-fable-innere-dimension-drei.md` soll die erste Fassung liefern.

| Werkzeug | Herkunft | Gegenstück bei kleinster Dimension 3 | Bruchstelle | Marke | Quelle |
|---|---|---|---|---|---|

## C. Prüfsteine (Modelle, an denen Werkzeuge scheitern sollen)

| Modell | erfüllt | verletzt | Quelle |
|---|---|---|---|
| Polynommodell | erste Familie, Büschelbedingungen; bei Grad 1 echte Zerlegung ⟨4,2,4⟩ mit 26 | bei Grad 2 keine echte Zerlegung (Astra) | `erkundung/fable-grundfragen.md` §3.6, `erkundung/n2n/chatgpt-zweite-familie.md`, `erkundung/n2n/opus-polynommodell-abgleich.md` |
| Lokales Auswertungsmodell mit DS | erste Familie mit höherem Abschluss, beide gemischten Gleichungen an einem Schnitt, (N), (DS), (SB), Koszul-Budgets; e = O(m^(2/3)) | vierte Brent-Gleichung | `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §4.3 |
