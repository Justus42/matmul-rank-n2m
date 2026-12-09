Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Netzkorang und Produktrelationen an HK-, Sechser- und Kern 24

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/steigung-fuenf/claudecode-netzkorang.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Fable (`claude/fable-gemeinsame-groesse.md` §5, §8) schlägt als Größe den Netzkorang ν vor: die generische Dimension des Linkskerns von D(x) = [C_t x]_{t∈Ω} ∈ K^{m×ℓ}, x ∈ K³. Aus dem Ω-Netz folgt ℓ > m ⇒ ν ≥ 1. Astra (`openrouter/astra-defekt-b-seite.md` §1) erklärt den Schnitt T₆ der Sechserkerne vermutlich durch Relationen der Produkte A_u B_u in Charakteristik 2. Beides sind Rangrechnungen an vorhandenen Kernen.

## Schritte

1. **Netzkorang.** Für HK4, HK5, alle dreißig F₂-Sechserkerne und den Kern m = 24, ℓ = 25: dim N_x = m − Rang D(x) für alle x ∈ P²(F₄) und P²(F₁₆). Melde je Kern das Minimum (= ν über diesen Punkten), die Verteilung und ob det D(x) ≢ 0 bei ℓ = m. Erwartung nach Fable: Kern 24 überall ≥ 1. Wichtig: ν bei HK5 und bei den Sechserkernen, und ob ν am Kern 24 genau 1 oder größer ist.
2. **Produktrelationen (Astra (1)).** Über F₂: D_M = Matrix mit Spalten vec(A_u M B_u), M ∈ {I₂, E₁₂, E₂₁}; L = Basis von ker D_I; melde dim ker D_I und rang [D₊L | D₋L] für alle dreißig Sechserkerne, HK4, HK5. Wo der Rang 2 ist: Stimmt T^rel = F(ker D_I ⊗ sl₂) mit dem gemessenen Schnitt T₆ überein (über F₄)?
3. **Nur wenn ν = 0 bei HK5 und ν ≥ 1 am Kern 24:** kleinster Grad e eines b(x) ≠ 0 mit b(x)ᵀ C_t x ≡ 0 für alle t am Kern 24, und die Dimension des Spanns der x b(x)ᵀ in X, auch modulo der vier Kopien von T₆.

Abbruchregel: Läuft Schritt 3 nicht im Zeitrahmen, Schritte 1 und 2 vollständig liefern.

## Lies

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` (§3, §6, §7)
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` (§5, §8)
- `erkundung/steigung-fuenf/openrouter/astra-defekt-b-seite.md` (§1)
- Datenquellen und Bauweise der Kerne: `claudecode-paartest-sechserkerne.py`, `claudecode-kern-24-f4_rahmen.py`, `claudecode-kern-24_lib.py`, die Rahmendateien `claudecode-kern-24-f4_rahmen-hk4-F2.txt`, `-hk5-F2.txt`

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle: eigene Rechnung)** oder **offen**. Tabellen für die Zahlen, Rohausgabe im Anhang, Aufruf und Laufzeit des Skripts angeben.
