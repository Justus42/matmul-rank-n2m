Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Warum hat jeder exakte Kern mit ℓ = m Netzkorang eins?

Ergebnis als neue Datei `chatgpt-netzkorang.md`; Justus legt sie unter `erkundung/steigung-fuenf/` ab. Neuer Chat. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- Begriffe aus `begleitdatei-konik-rahmen.md` §2, §3, §6: exakter Blockkern (A_t, B_t, C_t), B_u C_t A_u = δ_{tu} I₂, X = S^⊥, Ω-Netz.
- Fable (`claude/fable-gemeinsame-groesse.md` §5): Netzmatrix D(x) = [C_t x] ∈ K^{m×ℓ}, Linkskern N_x = {b : x bᵀ ∈ X}, Netzkorang ν = generisches dim N_x. Aus der Minorenteilbarkeit: ℓ > m ⇒ ν ≥ 1.
- Messung (`claudecode-netzkorang.md`): ν = 1 bei HK4, HK5 und allen dreißig F₂-Sechserkernen (ℓ = m; det D(x) ≡ 0, bei HK auch über ℚ); ν = 4 bei vier Sechserkern-Kopien, ν = 5 am Kern m = 24, ℓ = 25. Grund für det D ≡ 0 ungeklärt; die Dimensionszählung erklärt es nicht.
- Vermutetes Muster: ν = c + (ℓ − m), c = Zahl der unzerlegbaren Bausteine. Wichtig: Eine reine Kerngröße kann K₀ nicht liefern, denn der Kern 24 erfüllt alle Blockgleichungen mit ℓ > m. Nutzen hätte ν nur zusammen mit einer Schranke aus dem Konik-Rahmen.

## Ein Ziel

**Erkläre ν ≥ 1 für exakte Blockkerne mit ℓ = m:** Gib aus den Blockgleichungen ein explizites polynomiales b(x) ≠ 0 mit b(x)ᵀ C_t x ≡ 0 für alle t an, oder zeige, woraus det D(x) ≡ 0 sonst folgt. Zwei Teilfragen:

1. **Mechanismus.** Woher kommt die Rang-eins-Matrix x b(x)ᵀ ∈ X für jedes x? Mögliche Ansatzpunkte: W₀ = Σ A_u sl₂ B_u ⊂ X, Adjunkte oder Cramer-Regel auf den Blöcken, die Ebenen im A_t, Spurbedingungen. Gilt das Argument charakteristikfrei? Folgt daraus ν ≥ 1 + (ℓ − m) für unzerlegbare Kerne, oder nur ν ≥ 1?
2. **Bezug zum Rahmen.** Nur wenn Teilfrage 1 schließt: Rahmenspalten sind Rang-eins-Elemente x_s b_sᵀ ∈ X. Erzwingt ein Konik-Rahmen eine obere Schranke für ν oder für die Lage der b(x), etwa dass die Schar x ↦ b(x) mit Rahmenspalten verträglich sein muss? Gesucht ist eine Aussage, die bei HK gilt und am Kern 24 verletzt wäre.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand und den genau fehlenden Satz. Nur Prosa, keine Rechnung; eine endliche Rechnung, die dein Argument prüfen könnte, nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` (ganz)
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` §5 und §6
- `erkundung/steigung-fuenf/claudecode-netzkorang.md` (Ergebnis, §1, §2)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik 2 markieren, wo sie eingeht.
- Höchstens etwa 5 Seiten.
