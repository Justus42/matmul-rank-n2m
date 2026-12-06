Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Paket 16 (PR #531, erster Teil und Folgeauftrag)

**übernommen (Quelle)** — Paket 16 (Claude Code, Opus, zwei Blöcke): `SlopeSixteen.lean` baut nach dem Bericht ohne `sorry`, die Axiomzeilen nennen nur `propext`, `Classical.choice` und `Quot.sound`, die Probe über ZMod 2 läuft. Erreicht:
- `c16_B_ne_two`: B ≠ 2 in beiden Zweigen, über die Koszul-Schranke dim HP₂ + 3n ≤ 3·dim HP₁ + s statt über die Syzygien aus §3.2.
- Größen aus (20)–(22) mit Budgets.
- Sättigung des Paarbilds und Ratio-Invarianz.
- Ausschlüsse der Zweige §2.1, §2.3 und §2.4, jeweils unter den Annahmen ν = 0, u = 2, B + R = 4 und a_b = 0.

Offen:
- die Herleitung dieser Annahmen aus den Budgets;
- unendlich viele gute Richtungen über RatFunc k;
- der zweite Schritt von §2.2, über die 2×2-Minoren;
- §3 (Charakteristik ≠ 2), §4 und §5 (Charakteristik 2);
- der Zusammenbau bis zur Aussage über den Tensorrang.

Es gibt noch keine Challenge- und Solution-Dateien.

**hergeleitet (Prosa)** — Vom Chat nachgesehen, ohne eigenen Lean-Lauf:
- Die Datei auf dem Zweig enthält kein `sorry` und keine `axiom`-Deklaration.
- Sie hat `#print axioms`-Zeilen für die neuen Sätze.
- Die Aussage von `c16_B_ne_two` verlangt nur die Profilwerte g = 0, d = 1, h* = 0, n = 7, s = 3 und keine Annahme über die Charakteristik.

**offen** — Kein eigener Build, keine Gegenlesung der Lean-Aussagen gegen `chatgpt-c16.md`. Die Ausschlüsse §2.1, §2.3 und §2.4 sind bedingte Sätze; sie tragen erst, wenn ihre Annahmen hergeleitet sind.
