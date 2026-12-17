Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): quadratischer Preis in Charakteristik 2 und Hasse–Schmidt

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** Trägt der quadratische Preis (Q), also dim 𝒜_H²B_η = C(dim H + 1, 2) mit dem Ableitungsargument (A), in Charakteristik 2 genau mit den Hypothesen, die im Text stehen? Und lässt sich mit Hasse–Schmidt-Hyperableitungen mehr holen, zum Beispiel ein kubischer Preis?

**Lage:**
- (Q) und (A): `erkundung/format-npm/chatgpt-schwellenrand.md` §§3–4; Sonderbehandlung in Charakteristik 2 im Rahmen S2, `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` §§1–3.
- Gegenlesungen: `erkundung/format-npm/antigravity-gegenlesung-schwellenrand.md` (Neon: (Q) mit (A) trägt, auch in Charakteristik 2), `erkundung/format-npm/opus-gegenlesung-schwellenrand.md`.
- Prüfstand: `erkundung/format-npm/opus-pruefstand-lemmata.md` §6. (Q) hielt an echten Verfahren über GF(2²⁰) bis dim H = n. Das ist eine Stichprobe, kein Beweis.
- Anlass: Gemini Deep Research (`erkundung/literatur/gemini-dr-methodenherkunft-notiz.md`, Baustein 4) warnt, gewöhnliche Ableitungen töten in Charakteristik 2 Quadrate, und schlägt Hasse–Schmidt-Hyperableitungen vor. Dein eigener Einwand: Eine Hyperableitung erzeugt keine Unabhängigkeit, wo schon eine Produktrelation besteht (z·z³ = (z²)²).

**Teilfragen:**
1. Schreibe den Rangschritt von (Q) in Charakteristik 2 Zeile für Zeile hin, mit genau den benutzten Hypothesen. Wo kommen die Produkte q_h q_h' B_η mit h = h' vor, und was verhindert dort eine Relation über K(z²)?
2. Gibt ein Hasse–Schmidt-Argument einen einheitlichen Beweis für alle Charakteristiken? Ist er kürzer oder für Lean günstiger?
3. Gibt es einen kubischen Preis, dim 𝒜_H³B_η = C(dim H + 2, 3) unter passenden Hypothesen? Wenn ja: Welche Restprofile in L1, L3, L6 oder bei ⟨3,3,m⟩ unter 16 würde er schließen? Wenn nein: das Gegenbeispiel oder die Relation.

**Erfolg ist eines davon:**
- eine Lücke in (Q) oder (A) in Charakteristik 2, mit Beispiel;
- eine Bestätigung mit präzisem Rangschritt und, falls es ihn gibt, ein einheitlicher Hasse–Schmidt-Beweis;
- ein kubischer oder höherer Preis mit konkreter Anwendung auf ein Restprofil, oder ein klares Hindernis dafür.

**Nicht verfolgen:**
- Lean;
- andere Bausteine;
- neue Fallrunden für kleine m.

**Abbruchregel:** Bringen die Teilfragen 1 und 2 nach einem ersten Durchgang weder eine Lücke noch einen einheitlichen Beweis, und zeigt sich bei 3 schon für dim H = 2 eine Relation, hörst du auf und berichtest.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“.
- Nenne den Lesestand (Commit von `main`) und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).

Hinweis: Du bist Autor von (Q). Eine Bestätigung durch dich ersetzt keine Gegenlesung durch ein anderes Modell.
