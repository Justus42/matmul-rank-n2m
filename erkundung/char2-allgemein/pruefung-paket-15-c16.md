Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu Paket 15 (PR #528), zur Gegenlesung durch Antigravity (PR #527) und zu `chatgpt-c16.md`

**übernommen (Quelle)** — Paket 15 (Claude Code, Opus): kubische und quartische Unabhängigkeit (10), Innenraum (7), Ausschlüsse A15, A16, B16, D16 (Kernabrechnung (16) nur im Fall B = 0, EE = 0, h* = 0) und der Hauptsatz `rank_three_two_yang_plus_one_fifteen`: 24·15 + 7 ≤ 5·R(⟨3,2,15⟩), also R ≥ 74, über jedem Körper. Für m = 16 führt jedes kurze Verfahren auf das Profil C16 (`sixteen_short_profile`). Die allgemeine Kernabrechnung (16) ist nicht in Lean.

**übernommen (Quelle)** — Antigravity (Gemini 4 Neon): Die Abschnitte (7)–(8), (9)–(10), (11)–(12), (13)–(16) und (17) der Vorarbeit tragen in jeder Charakteristik; exakte Kontrollrechnung über 𝔽₂, 𝔽₃, 𝔽₅, ℚ und den zugehörigen Funktionenkörpern.

**übernommen (Quelle)** — ChatGPT, C16: Alle Restzweige von C16 fallen in jeder Charakteristik, damit (in Prosa) 24·16 + 7 ≤ 5·R(⟨3,2,16⟩), also R ≥ 79. Neue Werkzeuge: Trägerlemmata L1–L3, die Sättigung des Paarbilds mit Ratio-Invarianz, ein Multiplikationsbüschel vom Rang ≤ 1, die Dreieckskopplung (20) mit Gradientenrang ≤ 1 und ein Gradientensatz für zwei Quadriken.

**hergeleitet (Prosa)** — Kontrolle des Chats: Die Challenge-Aussage zu m = 15 verlangt nur `[Field K]`; die 2 kommt in `SlopeFifteen.lean` nur als Fallunterscheidung `by_cases hTwo : (2 : F) = 0` vor (quartische Unabhängigkeit). Bei C16 nachvollzogen: Trägerlemma L1 (die Kombination c_μ − r₀c_λ hat F-Koeffizienten, die Injektivität (2) gilt dafür, danach K35a) und der Gradientensatz (gcd-Argument; in Charakteristik 2 bleiben nur Quadriken aus span(X₀², X₁², X₂²)).

**offen** — Die übrigen Schritte von `chatgpt-c16.md` (§2.2–2.4, §4, §5) sind nicht nachgerechnet. Der Schluss auf m = 16 braucht zusätzlich die allgemeine Kernabrechnung (16) (Ausschluss von B = 2 in der Restliste) in Lean. Keine eigenen Builds.
