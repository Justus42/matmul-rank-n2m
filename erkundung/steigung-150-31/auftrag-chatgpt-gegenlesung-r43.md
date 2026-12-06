Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung zu R43, (D) und dem LP für die Steigung 402/83

Gegenlesung eines Textes von Claude Code durch ein Modell einer anderen Familie. Ergebnis als neue Datei `chatgpt-gegenlesung-r43.md`; Justus legt sie ab.

## Lies

- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` (Gegenstand, vollständig)
- `erkundung/steigung-150-31/quadratisch/char2_lp.py` und `char2_lp.out.txt` (das LP)
- als Grundlage:
  - `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md` (deine eigene Herleitung von 606/125, Q17 bis Q21)
  - `erkundung/steigung-150-31/uebergabe-chatgpt.md` (Herleitung von 150/31)
  - `erkundung/steigung-150-31/lean/paket-14/bericht-14.md`, Abschnitte „Ergebnis in Kürze“ bis „Befunde zur Prosa“ (Paket 14, §4.3 `s_le_t_of_bE_eq`, `nu_add_sigma_le`, `pair_rank_bound`, `finrank_Lam_le`)
  - `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0 (Notation, (1) bis (4))

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Kontrollpunkte

1. **R43 (§2.3):** s ≤ t + 3κ + 4ν mit κ = dim(ψ(H) + C_T) − 2t.
   - Trägt Schritt 1, also die Anwendung von (14) und der c-Injektivität modulo K′ auf (x′ − a₁x + h, y′ − a₁y)?
   - Sind die Kosten der Bedingungen C1 bis C7 richtig, insbesondere C6 und C7 als Kerne von Kompositionen mit Rang höchstens ν?
   - Ist u_i(h) für h ∈ H wirklich in K′, sodass „u₁(h)|_Ω = u₁(h) ∈ K′“ nach C4 gilt?
   - Gilt R43 in jeder Charakteristik?
2. **(D) (§2.2):** δ_T ≤ h* + v + B + min(B, t_E) in Charakteristik 2.
   - Ist der Kern des Dreieckszeugen richtig beschrieben (Koszul-Anteil y ∈ T_E plus Diagonalanteil)?
   - Ist ker Δ|H³ bei 2 = 0 richtig angegeben?
   - Tragen die Schritte 1 bis 7?
3. **Befund zur Vorlage:** Claude Code sagt, die Aussage „Restkern rein diagonal“ in `chatgpt-restprofile-9-11.md` §0 (4) gelte nur bei T_E = 0. Stimmt das? Auf welchen Annahmen beruhen die übrigen Kappen in (4), nämlich 2v + B, 2N und die Verfeinerungen für s = 1 und s = 2 in §9?
4. **Ersatz von Q19 (§2.1):** Folgt Q19 wirklich charakteristikfrei aus `nu_add_sigma_le` und `pair_rank_bound`?
5. **LP (§3 und `char2_lp.py`):**
   - Sind alle Ungleichungen der Kette (Grundbedingungen, Q21 bzw. (Q21₂), R43) richtig übertragen und im selben bewegten Rahmen mit derselben guten Richtung gültig?
   - Fehlt eine Bedingung, oder ist eine zu stark?
   - Prüfe die Ecke von S4 (v = g = e = h* = 0, d = 9/83, x = 18/83) auf Verträglichkeit mit allen Ungleichungen, die du kennst. Kannst du sie mit einer weiteren gültigen Ungleichung abschneiden, die das LP nicht enthält, so ist das ein eigener Gewinn.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (wo genau).
- Führst du das LP-Skript aus oder änderst du es, dann Code und Rohausgabe angeben.
- Am Ende eine Bilanz: Steht 402/83 unter den übernommenen Eingängen? Was fehlt für Lean?
