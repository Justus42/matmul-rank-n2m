Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Was kosten Rang-zwei-B-Spalten in einem Konik-Rahmen? (B2)

Ergebnis als neue Datei `chatgpt-rang-zwei-spalten.md`; Justus legt sie unter `erkundung/steigung-fuenf/` ab. Am besten im Chat von `chatgpt-gegenlesung-fable-paarzerlegung.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- **Fable (`claude/fable-biorthogonalitaet.md`) und deine Gegenlesung:** Ein Konik-Rahmen mit lauter Rang-eins-B_s (Δ_B = 0) ist eine Paarzerlegung X = ⊕ Y_{ik} (Lemma C). Daraus folgen (P1) bis (P3), insbesondere (P1): ∩_{Paare}(W_{y_i} + W_{y_k}) = 0.
- **Claude Code (`claudecode-paartest-f4.md`):** Am Kern m = 24, ℓ = 25 hat dieser Schnitt über F₄ und F₆₄ Dimension 8, je 2 pro Spaltengruppe. Ein Rahmen mit Δ_B = 0 ist dort also ausgeschlossen.
- **Offen ist Δ_B ≥ 1:** Rahmen mit b₂ Spalten, deren B_s Rang zwei hat. Fable §3 (Kandidat 2):
  - Bei Δ_A = 0 ist Δ_B = b₂.
  - Rang-eins-Spalten der Gruppe i liegen in ⊕_{k≠i} w_k ⊗ Y_{ik}, also b₂ ≥ 2(d − Σ dim Y_{ik}).
  - Fehlend ist **(B2):** eine Schranke d ≤ Σ_{Paare} c_{ik} + κ·b₂.
- **Gemini (`gemini-app-konik-rahmen.md` §1, §2):**
  - Mit einem unbenutzten Punkt z ist ein Rahmen die Eigenzerlegung eines diagonalisierbaren Begleitoperators T = [[0, A], [I, B]].
  - Lauter Rang-eins-B_s heißt: A und B kommutieren, und die Y_{ik} sind ihre gemeinsamen Eigenräume.
  - Rang-zwei-B_s erlauben [A, B] ≠ 0.
  - Rahmenunabhängig gilt Q(λ)(−A_tE₁₂B_t) = p_t(λ).

## Ein Ziel

**Zeige (B2) oder eine schwächere Fassung, die am Kern 24 über F₄ entscheidet.** Zwei Teilfragen:

1. **Allgemein:** Wie viel kann eine einzelne Rang-zwei-Spalte zur Verletzung von (P1) oder (P2) beitragen?
   - Gesucht ist eine Ungleichung der Form dim ∩_{Paare}(W_{y_i} + W_{y_k}) ≤ κ·b₂ oder d ≤ Σ c_{ik} + κ·b₂, mit explizitem κ.
   - Mögliche Wege: Fables Beschreibung einer Rang-zwei-Spalte als Gerade in P(E′_x), die p − 1 Unterräume trifft; Geminis Zerlegung von X in den kommutativen Anteil (gemeinsame Eigenräume von A, B) und einen Rest.
   - Sag, wo Charakteristik 2 und |K| eingehen.
2. **Am Kern 24:** Nur wenn Teilfrage 1 eine Ungleichung liefert: Welches b₂ erzwingt sie mindestens, wenn der Schnitt Dimension 8 hat? Ist das mit der Länge 119 verträglich? Bei Δ_A = 0 ist Δ_B = b₂; prüfe, ob ein positives Δ_B mit den bekannten Bilanzen (r + ℓ_B = 6m + Δ_B) zusammenpasst.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand, den kleinsten Fall (Zahl der Punkte, b₂), an dem es scheitert, und den genau fehlenden Satz. Keine Rechnung; ein endliches System nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md` §0, §3, §4, §6
- `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-paarzerlegung.md` §3, §4
- `erkundung/steigung-fuenf/gemini-app-konik-rahmen.md` §1, §2
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- bei Bedarf: `erkundung/steigung-fuenf/claudecode-paartest-f4.md` (Urteil, Ergebnisse)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2- und |K|-Stellen markieren.
- Höchstens etwa 8 Seiten.
