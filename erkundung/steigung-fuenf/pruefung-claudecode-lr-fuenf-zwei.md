Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-lr-fuenf-zwei.md` (Pull Request 839)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-lr-fuenf-zwei.md`, mit Skript `claudecode-lr-fuenf-zwei.py`. SHA-256 des Berichts beginnt mit `87d4e272ab25a0a0`. Gelesen: Zusammenfassung im Chat und Gliederung. Das Skript hat der Chat in einem Abzug des PR-Stands neu ausgeführt (`--qs 2,3,4`, etwa 56 s); die Rohausgabe stimmt bis auf Zeitangaben. Den getrennten GF(5)-Lauf (668 s) nicht wiederholt.

## Ergebnis

**übernommen (Quelle)** —
1. **Fassung:** LR(5,2) reduziert sich auf fünf Tripel (x_s, y_s, a_s) in K² mit Σ x_s ⊗ y_s ⊗ a_s = 0, Rangbedingungen und einer Schnittbedingung (C1) aus der Biorthogonalität. Die Zielaussage ist gleichwertig mit Tensorrang 3 von Σ x_s ⊗ y_s ⊗ a_s ⊗ a_s. Nicht gegengelesen.
2. **Paketebene:** Gegenbeispiele ohne reine Drei-Term-Faktorisierung über GF(3) (72 von 480), GF(4) (1 062 von 25 434), GF(5) (2 880 von 370 800); über GF(2) keine gültige Instanz. Je eine Instanz über GF(3) und GF(4) als echte Rahmenterme realisiert (Gram-Matrix I₅, Kreuzsummen null).
3. **Einbettung offen:** Keines dieser Pakete ließ sich zu einem vollständigen Rahmen ergänzen; die Methode ist zu eng, das Scheitern sagt nichts.
4. **Lagrange-Beispiel** erfüllt die Paketbedingungen nur bei nichtverschwindender Hankel-Determinante; ChatGPTs „beliebig“ ist zu weit.
5. **Paarzerlegung:** Der Typ erzwingt Rang B_s = 2 für alle fünf Paketterme; bei Δ_B = 0 tritt er nicht auf. Die vorhandenen Verfahren enthalten kein Paket.

## Einordnung

**hergeleitet (Prosa)** —
- Paketweise Reparatur ist für LR(5,2) im Allgemeinen nicht möglich; ob das (LR) selbst trifft, hängt an der Einbettung.
- **Gute Nachricht für den doppelt exakten Fall:** Bei Δ_B = 0 kommt der Typ nicht vor. Dort bleibt (LR) über Fables Paarzerlegung offen, aber ohne dieses Hindernis.
- Für Steigung 5 ist (LR) weiter ein Hilfsbaustein; dieser Befund ändert die Lage dort nicht wesentlich.

**offen** — Einbettung eines Pakets in einen vollständigen Rahmen; (LR) bei Δ_B = 0.
