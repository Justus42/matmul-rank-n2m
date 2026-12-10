Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-basis-j.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Bericht ganz. Zum Abgleich habe ich in Lean nachgeschlagen, wie J, HP2 und K2E definiert sind. Kein Lean-Lauf.

## Was der Bericht liefert

**übernommen (Quelle)** —
- Die Brücke §2.2 (i) enthält das Argument schon. Eine lineare H-Relation L ≠ 0 gibt die drei formal unabhängigen quadratischen Relationen X₀L, X₁L, X₂L; die quadratische Auswertung hat aber nur einen eindimensionalen Kern.
- Die Kerndimension eins folgt aus belegten Köpfen: 18 = 6·dim H_E ≤ dim HP2 + dim K2E ≤ dim HP2 + 1 und HP2 ⊆ S mit dim S = 17. Ein eigener Satz `kernel_count_K2` ist dafür nicht nötig.
- Also ist die lineare Auswertung P₁ ⊗ H → J injektiv, und wegen dim J = 9 bilden die a_i h_l eine Basis von J. Der Schritt ist charakteristikfrei.

## Was ich nachgeprüft habe

**hergeleitet (Prosa)** —
- Der Schluss ist richtig. Aus E₁(L) = 0 folgt E₂(X_i L) = a_i E₁(L) = 0. Die X_i L sind im Polynomring formal unabhängig. Das gäbe einen mindestens dreidimensionalen Kern von E₂, Widerspruch.
- **Gleiches J:** In `SlopeQuadratic.lean` steht `J` als lokale Schreibweise für `S4BedingterAusschluss.Jspace`. Dieselbe Definition (Spann der q-Vektoren) zählt `basics_finrank_Jspace`, und auch `SlopeFrame.lean:66` verweist darauf. dim J = 9 und a_i h ∈ J sprechen also über denselben Raum.
- **HP2 und K2E** (`SlopeQuadratic.lean:120`, `SlopeSixteen.lean:135`): HP2 ist das Bild und K2E der Kern derselben `quadraticEval` auf `Fin 6 → H`, K2E zusätzlich geschnitten mit Epow. Mit H_E = H ist Epow der ganze Raum. Dann ist 18 = dim HP2 + dim K2E sogar Rang-Nullität, und die sechs Komponenten entsprechen den sechs quadratischen Monomen.

## Folge

**offen** —
- Damit hat jeder Eingang der Brücke §2.1 und §2.2 einen Lean-Beleg oder einen kurzen Prosaschritt aus Lean-Belegen: die Basis von J hier, die punktweise Normalenform in der Lesenotiz zu `codex-a9-rahmen-lean.md`.
- Formalisiert sind diese beiden Prosaschritte nicht. Das Profil stammt weiterhin aus einer Lean-Datei im Erkundungsbereich (Paket 11).
- Eine Gegenlesung durch ein Nicht-OpenAI-Modell steht aus. Wegen der Kürze genügt eine Frage an Neon.

## Nachtrag: Gegenlesung durch Gemini 4 Neon

**übernommen (Quelle)** — `neon-gegenlesung-a9-basis-j.md`: trägt, charakteristikfrei und ohne Annahmen an a₀, a₁, a₂. Schon dim ker E₂ < 3 genügt. Neon schreibt beide Teilschritte aus: E₂(X_i L) = a_i E₁(L) auf Basistensoren, und die formale Unabhängigkeit über eine nichtnullige Polynomkoordinate.
