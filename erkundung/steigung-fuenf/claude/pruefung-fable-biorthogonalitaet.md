Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `fable-biorthogonalitaet.md`

Antwort von Fable (`claude-fable-5-2`, Denkstufe high) über die Bridge. Erster Lauf `claude:msgbatch_01CtXG9FvN5tNoQN2eTUt9SR`: alle 128.000 Tokens Denken, kein Text, ~2,83 US-$. Fortsetzung `claude:msgbatch_01BLCvXQ9uVKN5QbN8KhUnVq` mit `continue_from` und der neutralen Bitte, die Antwort zu schreiben: vollständig (`end_turn`), Eingabe 194.469, Ausgabe 12.990 Tokens, ~1,04 US-$. Zusammen ~3,87 US-$. Auftrag `auftrag-fable-biorthogonalitaet.md`, Stand `adc13cb`. Abgelegt von der Bridge mit Kopf. Gelesen ganz. Keine Rechnungen; die Abgleiche mit der Rohausgabe von Claude Code (21, 82, 20) hat der Chat mit der Formel aus §2 nachvollzogen.

## Ergebnis

**übernommen (Quelle)** —
1. **Unterraumform (Lemma A):** Ein Rahmen ist durch p Unterräume X_i ⊃ W_{y_i} festgelegt, mit V^* = ⊕ y_i ⊗ Γ_i (F1) und rein aufgespannten Schnitten U_i (F2). Die Biorthogonalität steckt ganz in der Reinheit (F2).
2. **Drei Punkte sind rein linear (Lemma B):** Ein Dreipunktrahmen existiert genau dann, wenn (a) dim W₀ = Σ w(y_i) (Zeilenspanntest) und (b) X rang-eins-aufgespannt ist (Spaltenspanntest).
   - Über F₂ ist jeder Rahmen ein Dreipunktrahmen. Die F₂-Befunde am Sechserkern (21) und am Kern 24 (82) sind genau das Scheitern von (a).
   - (LR) gilt für p = 3.
3. **Fehlender Satz (S3):** K₀ für Dreipunktrahmen ist eine rein lineare Aussage über vier Räume aus p_t, q_t, β_t, γ_t. Fable erinnert sich, dass Hopcroft–Kerr 5m über F₂ zeigen; dann gälte (S3) über F₂. Ungeprüft.
4. **Paarzerlegung (Lemma C):** Bei Δ_B = 0 (alle B_s vom Rang eins) ist ein Rahmen dasselbe wie X = ⊕ Y_{ik} über Paare benutzter Punkte, mit rein aufgespannten Stücken und W_{y_j} ⊂ X_j. Daraus folgen (P1) bis (P3) und ℓ ≤ m + (S − 2m)/(3P − 1). Die Paarsummen W_{y_i} + W_{y_k} sind die Information jenseits der Summenräume.
5. **Kern 24 über F₄:**
   - 𝒩 = 𝒩₆^{⊕4}, also s_{ik}(24) = 4 s_{ik}(6).
   - Ein Rahmen mit Δ_B = 0 braucht Σ_{zehn Paare} s_{ik}(6) ≥ 20. Aus den vorhandenen Daten folgt nur ≥ 17.
   - Entscheidbar mit zehn Rängen von 12×18-Matrizen über F₄ (R1).
6. **Nebenbefund:** Das Ω-Netz scheidet als Hebel aus; an HK5 ist det M(x) ≡ 0 in Charakteristik 2.
7. **Offen:** (S3), (PZ), (B2) (Rang-zwei-B_s, Δ_B > 0), (LR) für p ≥ 4. Δ_A ≥ 1 ist nicht behandelt.

## Einordnung

**hergeleitet (Prosa)** —
- **Bisher die klarste Antwort auf die Kernfrage.** Ab vier Punkten steckt die Information jenseits der Summenräume in den Paarsummen W_{y_i} + W_{y_k}. Bei drei Punkten gibt es keine solche Information. Das erklärt rückwirkend, warum über F₂ alles linear entscheidbar war und warum die linearen Tests ab fünf Punkten leer werden.
- **R1 ist der billigste scharfe Test im ganzen Strang.** Er ist beauftragt (`auftrag-claudecode-paartest-f4.md`). Er entscheidet am Kern 24 aber nur den Fall Δ_B = 0. Ein Rahmen mit Rang-zwei-B_s bliebe möglich, solange (B2) fehlt.
- **(S3) ist ein konkreter, m-freier linearer Satz.** Die Erinnerung an Hopcroft–Kerr über F₂ muss an der Quelle geprüft werden. Trägt sie und ist ihr Argument körperunabhängig, wäre K₀ für Dreipunktrahmen erledigt.
- **Die Fortsetzung über `continue_from` hat diesmal funktioniert,** mit neutraler Bitte statt einer Frage nach den Überlegungen. Das ist für die Übergabe festzuhalten.
- **Gegenlesung nötig** durch ein Nicht-Claude-Modell: Lemma A bis C, (P2), die Identität 𝒩 = 𝒩₆^{⊕4} und der Schluss auf Σ s_{ik}(6) ≥ 20.

**offen** — (S3), (PZ), (B2), (LR) für p ≥ 4; R1 und R2.
