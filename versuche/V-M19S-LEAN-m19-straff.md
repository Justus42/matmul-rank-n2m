# V-M19S-LEAN – straffe Lage bei m = 19 in Lean; Bausteine 1, 2 und 4 (generisch), Abstieg nicht begonnen

- **Ziel:** Endsatz `94 ≤ tensorRank (ZMod 2) 3 2 19` ohne `sorry`, über den noch fehlenden Satz `no_tight_m19` (Bericht `opus-lean-m19.md` §6). Außerhalb der Stufen. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-m19-straff.md`, Bericht `erkundung/char2-allgemein/opus-lean-m19-straff.md`.
- **Erreicht (in Lean, lokal ohne `sorry`, nur Standardaxiome; der Actions-Lauf startet mit dem Pull Request):** drei neue Module in `erkundung/char2-allgemein/lean/paket-m19/`.
  - Baustein 1, `BinaryTightM19.lean`: HP₂ = S mit injektiver quadratischer Auswertung, dim HP₁ = 18 ⊆ J, |Ω| = dim J³₀ = 21, |Y| = 72, Θ(J³₀) = F^Ω, K″ = S ⊕ F^Ω (`tight_m19`).
  - Baustein 2, `BinaryFrameBeta.lean`: `BinaryFrameAB` (rechte Faktoren binär, gleiches T), Rahmenbrücke und Profil damit (`tight_m19_AB`).
  - Baustein 4, generischer Teil, `BinaryPointKernels.lean`: die Punktkerne H_P⁰ sind direkt, und in der straffen Lage gilt Σ_P dim H_P⁰ = n, also H = ⊕_P H_P⁰ (`point_kernels_m19`).
- **Nicht begonnen:** Baustein 3 (binärer Abstieg: 𝓜, Q_ν, Eichung), der binäre Teil von Baustein 4 (K_P, `LocalImage`) und Baustein 5 (augmentierte Zeilen). Grund: Umfang; der Abstieg ist weiterhin der größte Brocken. Ein mathematisches Hindernis habe ich nicht gesehen. Der nächste Schritt steht im Bericht, §4.
- **Verschlankung (hergeleitet):**
  - Eine reine Dimensionszeile schließt das Profil nicht aus. Die Zeile HP₃ ⊆ K″ auf Y gibt 7n − Σ_P dim H_P⁰ ≤ dim S. Zusammen mit der Direktheit folgt 6n ≤ dim S. Im straffen Fall gilt dort Gleichheit, also kein Widerspruch, aber H = ⊕_P H_P⁰. Die Zeile aus h* = 3 zählt genau die drei τ-Lifts.
  - Die β-Erweiterung lässt sich nicht umgehen, ist aber klein: Über `ZMod 2` sind die β-Koeffizienten binär, und der Rahmen trägt sie mit T⁻¹ mit.
  - `image_rank_six` braucht die binären Q_ν, also den Abstieg. Ohne ihn lassen sich nur die generischen Vorbedingungen bauen.
- **Was hilft (hergeleitet):**
  - Die quadratische Auswertung in den Koordinaten ℓ = C·a hat dasselbe Bild HP₂ wie die in a (`range_quadEvalL`). Damit kann man an binären Punkten rechnen, ohne Sym²(C) zu invertieren.
  - Die Fano-Punkte als `Fin 7` mit Booleschen Trägern; `pts_surj`, `pts_inj`, `tri_val` und `moebius_parity` laufen mit `decide`. Die Indikatorkubik δ_P = Σ_{Q ⊇ P} m_Q ist Möbius-Inversion mod 2.
  - Teilräume von `↥(S8.f0N M)` als `Submodule K ↥H` geben Instanzkonflikte bei `Module.Free` (`addCommMonoid` gegen `AddCommGroup`). Als Teilraum von `Fin r → K` mit `v ∈ S8.f0N M` als erster Bedingung geht es.
- **Technisches:**
  - `elan` lädt die Toolchain von einem gesperrten Host. Das Archiv `lean-4.36.0-linux.tar.zst` aus den GitHub-Releases von `leanprover/lean4` mit Python `zstandard` entpacken und mit `elan toolchain link` einhängen.
  - `profile_arith` in `BinaryProfileM19.lean` ist privat. Wer `binary_profile` mit anderem Rahmenprädikat braucht, muss die Arithmetik kopieren.
- **Runde und Datum:** Auftragsnummer `opus-lean-m19-straff`, 23.12.2026.
