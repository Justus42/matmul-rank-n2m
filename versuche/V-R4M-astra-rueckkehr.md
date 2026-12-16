Außerhalb der Stufen, ungeprüft, kein Status.

# V-R4M Astra – getrennte Zählung der Korrekturen

- **Ziel (übernommen aus dem Auftrag).** Stabile Zweige mit bewegtem Zweikern bei ⟨4,2,8⟩ und ⟨4,2,9⟩. Bezug ist §2.1 von `erkundung/n2n/codex-astra-rest-4m.md`.
- **Idee (hergeleitet).** Nach Abzug der gemeinsamen Zusatzzeile auf dem Kern von E direkt die Ränge der Korrekturen aus (3) zählen. Dazu (2) zunächst ohne Symmetrie aus (1) gewinnen und in (3) je Zeile die eigene Form Q_t einsetzen.
- **Woran es scheiterte (hergeleitet).** Die rechten Korrekturfaktoren liegen in einem Zweiraum. Links liefert die Nullstellenauswertung allein nur Q_t(v) = 1. Diese affine Menge spannt vier Dimensionen, also gibt die Tensorproduktzählung nur acht als Obergrenze. Benötigt wird eine Schranke unter vier bzw. drei. Auch über GF(2) lässt die lokale Rechnung alle drei von null verschiedenen rechten Korrekturen zu (rows.py).
- **Was man daraus lernt (hergeleitet).** Erst die Symmetrie auf dem ganzen konstanten Dreiraum identifiziert die linken Formen verschiedener Zeilen. Der Bericht verwendet diesen zusätzlichen Schritt im selben Ansatz.
- **Runde und Datum (übernommen aus der Arbeitsumgebung).** Außerhalb der Stufen, 2026-12-16.
