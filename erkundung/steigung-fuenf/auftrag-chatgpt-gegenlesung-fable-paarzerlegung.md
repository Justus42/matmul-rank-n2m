Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung von Fables Paarzerlegung

Ergebnis als neue Datei `chatgpt-gegenlesung-fable-paarzerlegung.md`; Justus legt sie unter `erkundung/steigung-fuenf/` ab. Am besten in einem frischen Chat oder im Chat von `chatgpt-gegenlesung-fable-rang-zwei.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Zweck

Fable (`claude/fable-biorthogonalitaet.md`) leitet her:
- Ein Konik-Rahmen, in dem alle B_s Rang eins haben (Δ_B = 0), ist eine Paarzerlegung X = ⊕ Y_{ik} (Lemma C).
- Daraus folgen die Bedingungen (P1) bis (P3).

Claude Code (`claudecode-paartest-f4.md`) hat (P1) am Kern m = 24, ℓ = 25 gerechnet. Der Schnitt der zehn Paarsummen hat über F₄ und F₆₄ Dimension 8 statt 0. An HK5 ist er 0. Gelten Lemma C und (P1), trägt der Kern 24 über F₄ also keinen Rahmen mit Δ_B = 0. Diese Gegenlesung klärt, ob Lemma C und (P1) tragen. Fable ist ein Claude-Modell; deshalb liest ein Nicht-Claude-Modell gegen.

## Kontrollpunkte

1. **Lemma A (§1):** (F1), (F2) und die Rückrichtung; die Folgerung ∩_{j≠i} X_j = 0.
2. **Lemma B und Dreipunktkriterium (§2):** (a), (b); der Abgleich mit 21, 82 und 20; die Aussage, dass über F₂ jeder Rahmen ein Dreipunktrahmen ist; (LR) für p = 3.
3. **Lemma C (§4):** Hinrichtung (u_s ∝ w_k für genau ein k, g_s ∈ Y_{ik}), Direktheit von G_i, Dimension Σ dim Y_{ik} = d und Rückrichtung. Gilt die Hinrichtung auch dann, wenn ein Punkt y_k nur über ein einziges Paar mit y_i verbunden ist?
4. **(P1) bis (P3):** Herleitung aus den zu Y_{ik} dualen Funktionalen. Folgt (P1), also ∩ (W_{y_i} + W_{y_k}) = 0, wirklich aus Lemma C? Der Schnitt läuft nach der Herleitung über die Paare mit Y_{ik} ≠ 0. Ein Schnitt über weniger Paare ist nur größer; ist er schon über alle zehn Paare ≠ 0, gilt das für jede Auswahl. Bestätige oder widerlege diese Richtung, denn Claude Codes Rechnung stützt sich darauf.
5. **Kern 24:** die Identität 𝒩 = 𝒩₆^{⊕4} und die Formel c_{ik}(24) = 4 s_{ik}(6) − 3.

Kannst du einen Punkt nicht entscheiden, sag genau, welcher Schritt fehlt, und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md` (ganz)
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- `erkundung/steigung-fuenf/claudecode-paartest-f4.md` (Urteil, Ergebnisse, nur zur Einordnung von Punkt 4)
- bei Bedarf: `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` §1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2- und |K|-Stellen markieren.
- Höchstens etwa 8 Seiten. Keine Rechnung.
