Außerhalb der Stufen, ungeprüft, kein Status.

# Aufträge: Gegenlesung „plus zwei ohne Geometrie“ (Opus und Neon, unabhängig)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit.

Zwei Leser, die einander nicht sehen. Keiner liest die Antwort des anderen. Keiner bekommt ein erwünschtes Ergebnis. Urteile je Punkt getrennt: „trägt“, „trägt mit Reparatur (welche)“, „Lücke (wo)“.

## Gegenstand

Zwei Berichte von ChatGPT (Dot) behaupten einen neuen Beweisweg für

R_K(⟨n,p,m⟩) ≥ (n+p)m + n für n ≥ 4, p ≥ 3, m ≥ n, über jedem Körper,

ohne Segre-Schnitte und ohne determinantielle Orte (DG), ohne Schwellen und Restlisten, relativ zu B-044, S1 (SN), (5), (9), (10), (CH)/(CH*)/(KZ) und (BLOCK):

- **Q:** `erkundung/story/chatgpt-plus-zwei-quotient.md`, §1: lineare Schnitte (Q1) B_* ≥ a(S − w) und (Q2) B_* ≥ am + d − C mit dem Hadamard-Schritt; die Zusammensetzung zu l ≥ min{a(d − Δ), d − Δ + (a − 1)j} als Ersatz für (KD)/(K-DG).
- **A:** `erkundung/story/chatgpt-dg-aufrufe.md`, §§2–5: die Bilanz (C) aus Stern, (CH), (CH*); verschärftes (RT) in allgemeiner Fassung und (T) aψ ≤ j, (a−1)ψ ≤ Δ ≤ σ, σ ≥ 1; (R) aus (RI) bei b′ ≥ d; der gemeinsame Beweis für n ≥ 5 (§3, (E), u = 0, Fälle für b′ ≥ d, Schlusswiderspruch); die beiden Viererformate (§4.1 d = a = 3, §4.2 d = 3, a = 2 mit u = 0, 1, 2, 3, darin der Einzelkanal bei m = 4 über S1 §5.1); die Reichweite (§5, Umorientierung über B-044).

## Grundlage, gilt als gegeben, nur nach Bedarf lesen

S1 `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`; Neon `antigravity-stapleton-potential.md` §2.1 (alte (KD)/(K-DG) und Kette); `opus-ch-luecken.md` ((CH*)); `fable-delta-positiv.md` §§2, 7 ((KZ), (CH)); `fable-critical-pairs.md` §5 ((RT)/(RI)); `chatgpt-rt-verschaerfung-l5-l6.md`; `antigravity-gegenlesung-buendel-1218.md` Punkt 1; die Übersicht `erkundung/story/opus-gesamtdarstellung-plus-zwei.md`.

## Besonders prüfen

1. (Q1), (Q2) und der Hadamard-Schritt (Q §1); die Fallunterscheidung in der Zusammensetzung.
2. (T): der Übergang von Blockträgern zu aψ ≤ j und (a−1)ψ ≤ Δ; die Existenz des voll getragenen Vektors; „jeder aktive Block hat k_ν ≥ 1“.
3. (C) und Δ ≤ σ ≤ d − 1 in allen Formaten (A §2).
4. Alle Fälle b′ ≥ d vor (R) (A §3 und §4).
5. Der Einzelkanal bei ⟨4,3,4⟩, m = 4 (A §4.2, u = 3): Gewichtung, dim 𝒜²B_η = 10 > 7.
6. Bleibt irgendwo ein versteckter Aufruf von (DG), (G+) oder S1 (7)?

Ein kurzer Rechenblock zur Kontrolle der Fallarithmetik ist erlaubt.

---

## Leser 1: Claude Code (Opus, Effort medium)

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15). Ergebnis: eine Datei `erkundung/story/opus-gegenlesung-plus-zwei-ohne-geometrie.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, oben eine Tabelle (Punkt, Urteil, Begründung in einem Satz). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.

## Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)

Lies `CLAUDE.md`. Ergebnis: eine Datei `erkundung/story/antigravity-gegenlesung-plus-zwei-ohne-geometrie.md`, gleiche Form. Schreibe die Datei selbst ins Repo, eigener Branch von `main`, eigener Pull Request an `main`, Titel ohne Urteil und ohne Zahlen.
