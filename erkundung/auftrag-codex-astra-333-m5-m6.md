Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): R(⟨3,3,m⟩) ≥ 6m + 2 bei m = 5 und m = 6

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

Fable hat R_K(⟨3,3,m⟩) ≥ 6m + 2 über jedem Körper für m ≥ 7 hergeleitet (`erkundung/fable-333-plus-eins.md`). Neon hat gegengelesen: trägt (`erkundung/antigravity-gegenlesung-333.md`). Der Lean-Beweis ist fast fertig. Für m ≤ 4 folgt 6m + 2 aus bekannten Schranken, für m = 3 aus Ivanovs 21 und für m = 4 aus Peng–Wus 26. **Offen sind m = 5 (Ziel 32) und m = 6 (Ziel 38).** Bekannt ist dort über jedem Körper nur Stapletons 6m + 1, und das nur als Anspruch.

Auszuschließen ist also jeweils eine Zerlegung der Länge 6m + 1, also e = 1. Nach Fable §6 bleiben die Profile aus §7.1:

| m | Ziel | g | h | l | s | σ_R | Bemerkung |
|---:|---:|---:|---:|---:|---:|---:|---|
| 6 | 38 | 3 | 4 | 5 | 8 | 8 | t₀ = 1, L starr |
| 6 | 38 | 3 | 5 | 7 | 7 | 9 | t₀ = 1, L starr |
| 5 | 32 | 3 | 4 | 5 | 6 | 7 | t₀ = 1, L starr |
| 5 | 32 | 2 | 4 | 6 | 6 | 7 oder 8 | Kette (6, 4, 2, 0) möglich, C(5,2) = 10 = 2m |

Rechne diese Tabelle zuerst selbst nach. Fable hat dafür bei m ≤ 5 die Zeilenraumbarriere (Z) benutzt (`erkundung/chatgpt-dimension-drei-gesamtbericht.md`, Teil I §2.1).

## Frage

Lassen sich diese Restprofile über jedem Körper ausschließen? Den Weg wählst du selbst. Hinweise:
- **Fable §7.1:** Eine schärfere Zählung in Schritt 1 von Lemma B könnte reichen: Bei t₀ = 1 erzeugt jeder Punkt höchstens einen Tensor in Q ⊗ T*. Ebenso eine Kopplung von Lemma B mit der Kette.
- **Fable §7.2:** wo die Hälfte g ∈ {3,4} mehrere Schnitte zugleich braucht.
- **Für m = 5 mit g = 2:** Die Kette (6,4,2,0) erreicht die Grenze C(5,2) = 10 = 2m von (AS) genau. Gefragt ist eine Gleichheitsanalyse.
- **Die Methode von Peng–Wu für ⟨3,3,4⟩ ≥ 26:** zwei koordinatenweise Konduktoren und Symmetrisierer. TeX unter github.com/zxcipo753/all-field-matmul-lower-bounds, nur lesen.
- **Rechnungen und Suchen** sind ausdrücklich erwünscht, etwa Modelle, die die Bedingungen erfüllen, oder Zählungen über kleinen Körpern. Ein gefundenes Modell, das alle Bedingungen erfüllt, ist ein wertvolles Ergebnis.

Wenn du nicht ganz durchkommst, liefere eine ehrliche Lagekarte: Welche Profile fallen, mit welchem Argument? Woran hängt der Rest? Wie weit ist der Weg ungefähr?

## Regeln

- Kennzeichne alles als hergeleitet, übernommen, vermutet oder offen.
- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Gescheiterte Ansätze kommen nach `versuche/`.
- Fremder Code nach Lizenzregel 11.3 (`PROTOKOLL.md`).

## Form

Bericht `erkundung/codex-astra-333-m5-m6.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Skripte unter `erkundung/codex-astra-333-m5-m6/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
