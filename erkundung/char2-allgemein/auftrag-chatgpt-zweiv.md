Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: die Kappe δ_T ≤ 2v in Charakteristik 2

Ergebnis als neue Datei `chatgpt-zweiv.md`; Justus legt sie unter `erkundung/char2-allgemein/` ab. Am besten im selben Chat wie `chatgpt-diagonalkern-2.md`, sonst in einem neuen. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

Zeitrahmen: dieser und höchstens ein Folgelauf. Danach entscheidet Justus, ob 63/13 in Lean geht.

## Lage

**übernommen (Quelle)** — Im GA-LP gibt δ_T ≤ 2v über jedem Körper die Steigung 606/125. In ungerader Charakteristik liegt 606/125 in Prosa vor (`claudecode-606-char2.md`, `chatgpt-2-606-125.md`). Es fehlt die Kappe in Charakteristik 2. Bekannt sind:
- δ_T ≤ min(h* + v + B, 2v + B, 2N, 2(N − t) + B) (`chatgpt-kernungleichung.md`);
- die Diagonalkern-Zeile δ_T ≤ L + ℓ₀ − 3t + 3v + 6R + 7ν (`chatgpt-diagonalkern.md`);
- die Rückkehrzeile δ_T ≤ N + 4v + q_Y + 4R − 2EE + 2ν (`chatgpt-diagonalkern-2.md`).

Gesucht ist also, den Summanden B in 2v + B loszuwerden.

**übernommen (Quelle)** — Messung von Antigravity (`antigravity-diagonalkern-messung.md`) an 81 Brent-geprüften Verfahren in Charakteristik 2:
- Es gilt überall δ_T ≤ 2v. Der Koszul-Anteil ist stets null, δ_T ist also ganz der Diagonalanteil D_*.
- Die Familie `AltS(a, b)` hat N = v, h* = 0, B = s = δ_T = 3t und δ_B = 2t. Daraus folgt δ_T/2v → 3/4. Ab (a, b) = (4, 3) wäre δ_T > N; dieser Fall ist ungerechnet, der Fall (1, 1) ist nachgerechnet.
- §5 nennt drei Brent-Hindernisse, an denen alle Versuche mit δ_T > 2v scheiterten:
  - (i) kein Nicht-Null-e mit u₁(e)|_Ω = 0 darf auf Y verschwinden;
  - (ii) gleichzeitige x- und y-Proportionalität erzwingt D_ij|_Y = 0;
  - (iii) algebraische Restriktionen auf x, y brechen den Brent-Block (0, 0).
- Für Polynommodule mit h* = 0 gilt dort v = N − t₂ und δ_T = 3t − t₂.

**hergeleitet (Prosa, Begleitchat)** — Weil δ_T ≤ h* + v an `AltS(4, 3)` scheitern würde, falls die Formel hält, ist 2v die natürliche Zielkappe, nicht h* + v. Ob 2v + h* für 606/125 genügt, ist nicht gerechnet.

## Ziel

1. **LP:** Rechne im GA-LP aus `chatgpt-grenzanalyse-steigung.md` Anhang A, welche Steigung δ_T ≤ 2v + h* gibt und welche δ_T ≤ 2v + c·B für c = 1/2, 1/3. Damit ist klar, welche schwächere Kappe noch etwas bringt.
2. **Beweisversuch δ_T ≤ 2v**, sonst der stärksten Kappe aus 1, in Charakteristik 2:
   - Ansatz: Der Kern ist ganz Diagonalanteil, die Tripel (e₀, e₁, e₂) erfüllen e₀ + a₁²e₁ + a₂²e₂ = 0. Verallgemeinere die Hindernisse (i) und (ii) aus der Messung von Einzelfällen zu einer Aussage über beliebige Verfahren.
   - Ziel ist eine injektive oder zwei-zu-eins Abbildung von D_* in zwei Kopien von V bzw. in V ⊕ V.
   - Prüfe, ob die Quadrat-Rückkehr aus der Rückkehrzeile (w = c_i² f) mit (i) zusammen den B-Anteil δ_B tötet oder auf v drückt.
3. **Gegenprobe:**
   - Prüfe jede neue Zeile an `AltS(a, b)` mit der geschlossenen Form.
   - Prüfe sie an `PolyD5` (δ_T = 2, v = 17) mit den Werten aus der Tabelle in §4 der Messung.
   - Gibt es keinen Beweis, beschreibe die genaue Restlücke. Nenne außerdem ein Verfahrensmuster, das δ_T > 2v ergäbe, falls es Brent erfüllte. Es muss alle drei Hindernisse umgehen.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`
- `erkundung/char2-allgemein/antigravity-diagonalkern-messung.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-kernungleichung.md`
- `erkundung/char2-allgemein/chatgpt-diagonalkern.md` und `chatgpt-diagonalkern-2.md`
- `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` und `opus-gegenlesung-ret.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1.4, §2, Anhang A
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`
- bei Bedarf die Skripte `erkundung/char2-allgemein/antigravity-diagonalkern-*.py`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: Kappe hergeleitet mit Steigung, Restlücke benannt, oder Gegenmuster.
- Charakteristik-2-Stellen ausdrücklich markieren. LP und Rechnungen mit Code, Rohausgabe und rationalem Zertifikat im Anhang.
