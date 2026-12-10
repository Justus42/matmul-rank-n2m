Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-kopplung-k.md`

ChatGPT zum Auftrag `auftrag-chatgpt-a9-kopplung-k.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `969200ab4f7c2006`), Lesestand `0d1883d`. Ganz gelesen. Keine Rechnung.

## Ergebnis

**übernommen (Quelle)** —
1. **KK1, Büschelfilter:** Kein nichtnulliges c ∈ R_Δ ist auf höchstens zwei Λ-Geraden durch dasselbe Zentrum A oder B beschränkt. Begründung: Kontraktion mit X^[2] und ein Quintiklemma für fünf Rahmenpaare in einem zweidimensionalen Raum (Charakteristik 2). Braucht E nicht.
2. **KK2:** Die Restriktion von R_Δ auf den A-Stern ist injektiv, auf den B-Stern hat sie Kern höchstens eins. Mit der vollen RE1 folgt: Nichtkonstante Ziele an einem Zentrum X erzwingen k_X ≠ 0. Braucht E nicht.
3. **KK3:** [a_H] ∉ E. Der Schnittparameter β_H ist keiner der beiden eigenen E-Parameter, weil K₂ dort auf höchstens zwei Blockpunkten sitzt und als Fernvektor null wäre.
4. **{v,w} (KK4–KK7):** Es gibt die u-Sperre, die Restklasse κ von k in Q_E und die Bildinklusion bei v und w. Fallteilung: ein Zentrum ist voll, oder beide sind nicht voll mit zwei, einer oder keiner Doppelbelegung. Jeder Fall endet an KK1 oder KK2, ohne das allgemeine d = 0 aus KR4.
5. **{u,s} (KK8):** Kurz. Beide Zentren haben nichtkonstante Ziele, also k_A, k_B ≠ 0. Damit liegt β_H in r_A ∩ r_B = {u}, und u ist eigen. Widerspruch zu KK3.

## Einordnung

**hergeleitet (Prosa)** —
- Die Kopplung über k trägt in der Form, die der Auftrag wollte. Die gemeinsame Bedingung ist ein einziges k: ein gemeinsamer Defektwert β_H und eine gemeinsame Restklasse κ. Lokale Rangverluste an A, B und den eigenen Punkten zählen deshalb nicht als freie Koordinaten. Das passt zur Leitlinie.
- Vom Chat nachgelesen (nur Plausibilität, keine Gegenlesung): KK8 samt KK3. K₂(x) liegt nach ker B für alle x in V∞, also greift der π₀-Schluss in KK3. Mit k_X ≠ 0 an einem skalaren Zentrum ist β_H eine Wurzel von r_X. Das Risiko sitzt in KK1 (Quintiklemma), im lokalen Rangtest von KK2 und vor allem in KK7 (Vollständigkeit der Belegungen, Rückhebung).
- KK7 sollte gegen die Zählung D₈ aus der Opus-Gegenlesung (PR #866) geprüft werden, besonders die Signatur (3,6). Dort sitzt eine einzelne Ausnahme an dem eigenen Punkt, dessen Parameter im eigenen Außenpaar liegt.
- Für (6,4,0) überträgt sich nur der Teil KK1–KK2, und KK1 nur für Relationen mit höchstens drei aktiven Defekten. KK3, KK8 und die Sperren brauchen E.

**offen** — Gegenlesung von KK1–KK8 durch Opus (Auftrag `auftrag-opus-gegenlesung-a9-kopplung-k.md`). Erst danach darauf aufbauen. Nicht untersucht: die Einer-Signaturen (4) mit β = v, (5) und (6) in den drei Formen, K₃ mit drei Blättern, nichtskalares C, (6,4,0) und die übrigen Tripel mit r ≤ 6.
