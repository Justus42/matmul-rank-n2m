Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zum Radar #4 (27.12.2026)

Gegenstand: `radar-2026-12-27.md`.

**Am 27.12.2026 auf leapsinbounds.org/families/matmul-rank/ nachgesehen:**
- Unsere Quelle PALOMAR-2026-12-19-000180 steht dort in der Zeile vom 19.12.2026. Ausdrücklich aufgeführt sind ⟨2,4,5⟩ = 32, ⟨2,4,6⟩ ≥ 38, ⟨2,5,5⟩ ≥ 38, ⟨2,5,6⟩ ≥ 45, ⟨2,6,6⟩ ≥ 52 und ⟨3,3,5⟩ ≥ 32, dazu „16 more“ ohne Liste. Die Seite definiert den Rang über ℂ. Unsere Aussagen gelten über jedem Körper, ⟨4,2,5⟩ = 32 bei 2 ≠ 0; beides deckt ℂ ab.
- Fremde Meldungen: ⟨4,4,4⟩ untere Schranke 34 → 40 (20.12.2026, NicholasWierenga) und ⟨3,4,5⟩ 38 → 39 (22.12.2026, pjrpjr), beide per Zertifikat. Die Zertifikate hat der Begleitchat nicht geprüft.

**Einordnung:**
1. Die beiden fremden Meldungen betreffen weder ⟨3,2,m⟩ noch F₂. Sie werden notiert, ein Auftrag folgt daraus nicht. Der Radar setzt ihre Prüfung auf Platz 1; das passt nicht zum aktuellen Ziel (70/75).
2. Die Methodentabelle des Radars (A₁₀, C₁₂, A₁₃, Fano-Kern) entspricht nicht den aktuell offenen Stellen: Offen sind das nichtbinäre H6 bei 14.3 sowie die R3h- und Qm-Zeilen bei m = 15.
3. Der Radar übersieht die Arbeit von David Ganz (hexagon:2612.07615v1, 25.12.2026) mit ihrer offenen Frage 15.3, die in den Berichtszeitraum fällt. Siehe `erkundung/ganz-masken/`.
4. Das F₂-Werkzeug `wcgbg/tensor-rank-lower-bound` ist als Ansatz interessant, aber für ein Format wie ⟨3,3,3⟩ gebaut. Unsere Restfälle bearbeitet Dot schon mit Bahnreduktion und endlichen Zertifikaten. Aufgegriffen wird es erst, wenn wir bei H6 festhängen.
