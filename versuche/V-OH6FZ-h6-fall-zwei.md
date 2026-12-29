Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6FZ: k = 0 in Fall I über Inaktivmodelle allein

- **Ziel:** Die vier Zeilen (8, 0, 3, I, 12), (8, 0, 3, I, 13), (9, 0, 3, I, 13) und (10, 0, 2, I, 13) bei u = 0, ρ′ = 1 schließen. Das sind die Zeilen mit k = 0 in Fall I, die Lemma P und Lemma F (i) übrig lassen.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-fall-zwei.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-fall-zwei.md` und der gleichnamige Ordner.
- **Idee:** Wie bei (12, 1, 12) im Vorbericht `opus-14-3-h6-r-alpha.md`: Bei k = 0 ist K = K_loc ⊕ ⟨r_α⟩ (OGL Lemma K), und Lemma F (i) gibt dim L_c ≤ 1 bzw. 0. Dann sollte schon das Inaktivmodell (eine Punktrelation in einer Farbe, Direktheit, K4, f₁) keine Lösung haben.
- **Woran es scheiterte:** In allen vier Zeilen gibt es Inaktivmodelle, die jede dieser Prüfungen bestehen.
  - Sie wurden mit `src/kzero.py` als Stichprobe gefunden: 7, 10, 231 und 77 Modelle (Dateien `ref/models_*.txt` im Programmordner).
  - Bei (8, 0, 3, I, 13) ist das auch von Hand klar. Mit L = 0 ist K = ⟨r_α⟩, und K4 heißt nur, dass die acht Tensoren n_i⊗p_i eine Basis von sl(A) bilden (Bericht §3.3).
- **Was man daraus lernt:**
  - Für k = 0 trägt das Inaktivmodell allein nicht. Gebraucht wird der Slotteil und der Brent-Test mit den aktiven Ω.
  - Bei j = 13 mit slackS = 0 ist der Slotteil sehr klein: genau eine Slotrichtung z außerhalb von X_in (Lemma E (2), (4)). Der volle Brent-Test schließt dann jedes Modell der Stichproben aus (Bericht §4). Eine vollständige Aufzählung der Inaktivmodelle bei k = 0 fehlt aber. Ohne Träger von M aus Stufe A sind es zu viele Geradenmengen (grob 10⁷ Bahnen bei κ₀ = 10).
  - Bei (8, 0, 3, I, 12) (drei Slots, d = 2) und (8, 0, 3, I, 13) (slackS = 1, kein Lemma E) ist auch der Slotteil nicht festgelegt.
- **Runde und Datum:** außerhalb der Stufen, 28.12.2026.
