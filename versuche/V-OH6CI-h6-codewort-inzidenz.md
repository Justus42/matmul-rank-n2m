Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6CI: Codewort-Inzidenztest für k = 1, r = 2 in H6, Teilansätze ohne Ergebnis

- **Ziel:** die offenen Zeilen (κ₀, 1, 2, II, j) aus OFZ §6 mit einem spaltenfreien Test über den Träger von M schließen.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-codewort-inzidenz.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-codewort-inzidenz.md` und der gleichnamige Ordner. Dort steht, was getragen hat (10 der 13 Zeilen fallen).
- **Idee und Scheitern:**
  1. **Suche Block für Block über die Farbe-0-Punkte** (je Punkt P alle Zählvektoren der sechs Typen mit p = P, Kostenschranke aus den schon benutzten Farbe-1/2-Punkten, Kanonisierung an jedem Blatt).
     - Grund des Scheiterns: zu langsam. Schon Gewicht 9 lief über zwei Minuten ohne Ende und wurde abgebrochen. Die Farbe-1/2-Gruppen schließen erst am Ende, die Kostenschranke greift zu spät, und jedes Blatt wird unter 168 Elementen kanonisiert.
     - Abhilfe: zuerst die Punktmengentripel (S₀, S₁, S₂) bis auf die Gruppe, dann nur Typen mit Punkten darin und Vorwärtsschranke für fehlende Treffer. Der volle Lauf braucht dann etwa eine Sekunde.
  2. **MPreis mit den M-Zeilen als Ersatz für Spalten** in den drei Restzeilen (10, 1, 2, II, 11), (11, 1, 2, II, 12), (11, 1, 2, II, 13).
     - Grund des Scheiterns: Δ_M = 3·Kosten − R_M ist 11, 12 oder 13. Das gibt D_N ≥ 4, 5 oder 6, NK erlaubt 5 bzw. 6. Kein Widerspruch, nur Gleichheitslagen.
- **Was man daraus lernt:**
  - Alle K4-Träger von M bei Gewicht 9 bis 11 kosten 10 oder 11, treffen sechs Geraden, und eine Farbe hat genau die fehlende Gerade als Punktmenge. Die Filter „sechs Geraden“ und n_c ≥ 3 folgen aus K4.
  - In den Restzeilen ist Tot − Kosten ≤ 1. Die lokalen Codes sind dort fast ganz durch M bestimmt. Das ist der Hebel für den nächsten Schritt: Spalten aus Lemma Z mit diesen Codes koppeln.
- **Wiedereinstieg:** Bericht §6. Für jedes der 112 überlebenden Paare die Spaltenbits v_i, v′_i, s_i mit lokalen Codes ⟨M|⟩ (plus höchstens eine Zusatzrichtung) aufzählen und Lemma T′, SP, K4 mit Spalten- und M-Zeilen und die Rohrelation r_η prüfen.
- **Runde und Datum:** außerhalb der Stufen, 29.12.2026.
