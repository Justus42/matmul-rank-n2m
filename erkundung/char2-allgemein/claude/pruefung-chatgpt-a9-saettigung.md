Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-saettigung.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-saettigung.md`, abgelegt unverändert (SHA-256 beginnt mit `a4310c643db7823f`). Lesestand `679dcd9`. Keine Rechnungen, alles symbolisch.

## Ergebnis

1. **Teilfrage 1, Normalform einer gesättigten δ = 1-Klasse** (S1 bis S8):
   - Die drei Stellen liegen an drei nichtkollinearen Punkten. Die Ausgaben sind eindeutig, Γ_i = c_i⁻¹ D_i ⊗ χ.
   - Es gibt genau drei lokale Operatortypen: I (Einerblock), II (Zweierblock mit gemeinsamer linker Zeile), III (Zweierblock, nichtgemeinsam, nichtkommutierend, vier verschiedene lokale Spektralwerte).
   - **Neuer Ausschluss (S12):** Hat eine Klasse drei gemeinsame linke Zeilen, so hat χ Rang mindestens zwei. Das folgt aus kubischer Unisolvenz und einem Determinantentest. Dazu kommt die Partnerrelation (S13).
2. **Teilfrage 2, Profil 10 × (1,3) + 1 × (1,4):**
   - Durch eine Partnerzählung (S16/S17) haben mindestens fünf (bzw. sechs) der zehn Klassen eine Typ-III-Stelle außerhalb des gemeinsamen Nullpunkts Q von g₁, g₂.
   - **Damit ist der ganze skalare Υ-Fall für dieses Profil ausgeschlossen, für Rang X₀ = 2 und = 1.**
   - Übrig bleibt: mindestens zwei nichtkommutierende Zweierblöcke mit nichtskalarem Υ_P.
   - Zusätzliche notwendige Tests: die Determinante det 𝒟(x) = (x + β_*)³ ∏ (x + β)² (S20) und die Defektkopplung (S14).
3. **Offen:** ein Widerspruch für das nichtskalare System mit mindestens zwei Typ-III-Blöcken, oder seine Realisierung.

## Nachgeprüft (Arithmetik)

- (S16): 3(10 − b) − 4 ≤ 2b + 4 gibt 5b ≥ 22, also b ≥ 5.
- (S17): 30 − 3b ≤ 2b + 4 gibt b ≥ 6.
- Grad in (S20): 7 · 3 + 2 = 23 = 10 · 2 + 3.
- Ein Zweierblock trägt höchstens vier verschiedene Spektralwerte. Bei b ≥ 5 braucht es also mindestens zwei Typ-III-Blöcke.

Nicht nachgeprüft: die Herleitungen von S1 bis S15 selbst.

## Einordnung

Echter Fortschritt bei A₉: Ein ganzer Sonderfall (skalare Υ) ist für das einfachste noch erlaubte Profil gefallen. Die übrigen Profile mit Σδ = 11 sind nicht behandelt. Vor einem Folgeauftrag sollte jemand außerhalb von ChatGPT gegenlesen, etwa Claude Code oder Antigravity.
