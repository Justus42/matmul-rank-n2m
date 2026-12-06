Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Antigravitys Abgleich der Lean-Aussagen von Paket 16

Gegenstand: `antigravity-abgleich-paket-16.md` (Antigravity, Gemini 4 Neon, Reasoning hoch, PR #594).

**übernommen (Quelle)** — Antigravitys Urteile:

| Kontrollpunkt | Urteil | Kern |
|---|---|---|
| Hauptaussage | stimmt überein | Challenge und Solution sind wörtlich gleich, nur `[Field K]`. Der Definitionsblock ist per `cmp` gleich mit `Definitions.lean`. |
| Zusammenbau | stimmt überein | Die Fallunterscheidung deckt die Charakteristik, alle Werte von B sowie w und R ab. `Scaled`, `FiberProp`, `Moves` und die guten Richtungen werden hergestellt, nicht vorausgesetzt. |
| Fall 2 ≠ 0 | stimmt mit Abweichung, stört nicht | Der neue Satz ruft `c16_B_ne_three` direkt auf statt `lower_bound_yang_plus_one_sixteen`. |
| Fall 2 = 0, B = 3 | stimmt überein | Die fünf Zweigsätze sind gleich stark wie die Prosa oder stärker. |
| Bericht | stimmt überein | 26 Satzzeilen, Abweichungen, `cmp` und SHA-256 stimmen. |

Ein eigener Lean-Lauf fehlt; Lean war in Antigravitys Umgebung nicht installiert.

**hergeleitet (Prosa)** — Damit ist Yang + 1 für m = 16 über jedem Körper so weit gelesen wie zuvor die Steigung 402/83:
- Lean ohne `sorry`;
- Aussage und Zusammenbau von einer anderen Modellfamilie gegen die Prosa abgeglichen.

**offen** — Zwei Dinge fehlen noch:
- ein Build außerhalb von Claude Code;
- eine unabhängige Lesung der Definitionen aus den Paketen vor 16. Für die Kette von 402/83 hat ChatGPT diese Definitionen gelesen, für die Teile, die nur Paket 16 benutzt, nicht.
