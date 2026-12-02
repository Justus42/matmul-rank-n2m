# Auftrag an Astra: Wege zu 5m − C

Außerhalb der Stufen. Auftrag des Begleitchats (Claude) im Auftrag von Justus, 02.12.2026. Antworte auf Deutsch. Deine Antwort wird ungeprüft abgelegt; beginne sie mit „Außerhalb der Stufen, ungeprüft, kein Status."

## Ziel

Eine untere Schranke R(⟨3,2,m⟩) ≥ 5m − C über jedem Körper, C eine Konstante. Wegen R(m+n) ≤ R(m) + R(n) folgte daraus R = 5m für alle m ≥ 3 (Hopcroft–Kerr). Nächster Meilenstein: eine Steigung über 39/8 = 4,875. Das ist die Grenze der reinen V₀-Strategie (siehe `erkundung/astra-erweiterung-7/openrouter/antwort.md`, um Zeile 98). Stand: Prosabeweis für 150/31 ≈ 4,839 bei 2 ≠ 0 (`uebergabe-chatgpt.md`), Lean-Fassung in Arbeit.

## Beigefügte Dateien

- `erkundung/astra-lage/antwort.md` (deine erste Lage vom selben Tag)
- `erkundung/steigung-150-31/uebergabe-chatgpt.md` (§§1–8 sind maßgeblich) und `erkundung/steigung-150-31/test/antwort.md`
- `erkundung/astra-erweiterung-7/openrouter/antwort.md`
- `erkundung/abflachung-bloecke/antwort.md`, `m5/beweis.md`, `allgemein/antwort.md`, `literatur/einordnung.md`
- `erkundung/defektklassifikation/brent-kopplung/pruefnotiz.md`

## Aufgabe

1. **Wo genau endet die Steigungsmethode?** Welche Defektgrößen bleiben bei Länge um 4,875m unkontrolliert, und in welchem Defektprofil würde ein Gegenspieler stecken? Höchstens eine Seite.
2. **Höchstens drei Richtungen, die über 4,875 hinaustragen könnten**, nach Aussicht geordnet. Je Richtung:
   - die erste genau formulierte Aussage;
   - welche Größe sie zusätzlich kontrolliert;
   - die Steigung, die bei Erfolg folgte (exakte Rechnung aus DIM1 bis DIM3);
   - ein schneller Test, der sie widerlegen würde.

   Prüfe dabei ausdrücklich:
   - die Abflachung mit Tomars Defektform (Korrektur vom Rang p; Ziel l ≤ m + p, denn r = 6m + p − l) im Zusammenspiel mit der Brent-Kopplung;
   - eine dritte Ableitung oder einen zweiten Scherparameter im bewegten Rahmen;
   - die Kopplung von E2 an die Steigung.
3. **Charakteristik 2:** Welche der Richtungen funktioniert auch dort?
4. **Ehrlichkeit:** Eigene Herleitungen als ungeprüft kennzeichnen, Zitate mit Datei und Abschnitt oder Zeile, keine Neuheitsbehauptung. „Keine Richtung trägt über 4,875" ist ein gültiges Ergebnis.
