Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Netzkorang an weiteren Kernen

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/steigung-fuenf/claudecode-netzkorang-daten.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

`claudecode-netzkorang.md` misst den Netzkorang ν (generische Dimension von N_x = {b : bᵀ C_t x = 0 für alle t}): ν = 1 bei HK4, HK5 und allen dreißig Sechserkernen, ν = 4 bei den vier Kopien, ν = 5 am Kern 24 (ℓ − m = 1). Vermutetes Muster: ν = c + (ℓ − m), c = Zahl der unzerlegbaren Bausteine. Das ist ein einziger Datenpunkt. Diese Rechnung soll es bestätigen oder brechen.

## Schritte

1. **Direkte Summen** in getrennten Spaltengruppen: HK4 ⊕ HK5, HK5 ⊕ Sechserkern S0, S0 ⊕ S1. Erwartung bei Additivität: ν = 2.
2. **Teilkerne** (ℓ < m): Streiche aus HK5, S0 und dem Kern 24 jeweils j Kerntripel (j = 1, 2, 3; alle Wahlen bei HK5 und S0, einige bei Kern 24). Die Blockgleichungen bleiben für die übrigen Tripel gültig. Melde ν gegen ℓ − m. Trivial ist ν ≥ m − ℓ; interessant ist, ob ν = m − ℓ + 1 oder anders.
3. **Mehr angebaute Terme:** Versuche nach der Bauweise aus `claudecode-kern-24.md` (neues Paar über vier Kopien, Fable `claude/fable-rang-zwei-kosten.md` §3.2) exakte Kerne mit ℓ − m = 2 oder 3, etwa zwei Paare über acht Kopien oder zwei Paare über dieselben vier Kopien. Prüfe die Blockgleichungen exakt. Gelingt es, miss ν. Gelingt es nicht, nenne das Hindernis in einem Satz.
4. **Polynomialer Kernvektor bei ℓ = m:** Bei HK5 und S0 den kleinsten Grad e eines b(x) ≠ 0 mit b(x)ᵀ C_t x ≡ 0 für alle t, und ein solches b(x) explizit, über F₂ und bei HK5 auch über ℚ.

Generische Werte wie im ersten Bericht über eine ausreichend große Punktmenge entscheiden (q > min(m, ℓ)); bei großem m eine Zufallsauswertung über F_{2^k} mit k groß genug genügt, mit Angabe.

Abbruchregel: Läuft Schritt 3 nicht im Zeitrahmen, Schritte 1, 2 und 4 vollständig liefern.

## Lies

- `erkundung/steigung-fuenf/claudecode-netzkorang.md` und `.py`
- `erkundung/steigung-fuenf/claudecode-kern-24.md` (Bauweise), `claudecode-kern-24.py`, `claudecode-kern-24_lib.py`
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` §3

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle: eigene Rechnung)** oder **offen**. Eine Tabelle: Kern, m, ℓ, ℓ − m, Zahl der Bausteine, ν. Rohausgabe im Anhang, Aufruf und Laufzeit angeben.
