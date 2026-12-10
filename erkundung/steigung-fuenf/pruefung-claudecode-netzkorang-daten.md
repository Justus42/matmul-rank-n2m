Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-netzkorang-daten.md` (Pull Request 812)

Bericht von Claude Code (Opus 5.5) zum Auftrag `auftrag-claudecode-netzkorang-daten.md`, mit Skript `claudecode-netzkorang-daten.py`. SHA-256 des Berichts beginnt mit `feacee7b9ec95810`. Gelesen: Zusammenfassung im Chat und Gesamttabelle. Das Skript hat der Chat in einem Abzug des PR-Stands neu ausgeführt (`python3 -I -B … all`, etwa 108 s); die Rohausgabe stimmt bis auf Zeitangaben und eine Leerzeile.

## Ergebnis

**übernommen (Quelle)** —
1. **Direkte Summen:** ν = 2, wie bei getrennten Spaltengruppen erwartet.
2. **Teilkerne:** HK5 immer ν = m − ℓ′ (über F₂ und ℚ); S0 ν = m − ℓ′ oder m − ℓ′ + 1, je nach Träger des Rechtskerns; Kern 24 bleibt bei ν ≥ 5.
3. **Abhängigkeit von C_t:** Kern 24 ohne Block 25 hat ν = 6, die vier Kopien mit denselben A, B aber ν = 4.
4. **Mehr angebaute Paare:** Bau gelingt (ℓ − m = 2 bei m = 48, 54; ℓ − m = 3 bei m = 72). Aus S0-Kopien ν = c + (ℓ − m) in allen elf Fällen; aus S3-Kopien und gemischt ν = c. Kern 24 aus den dreißig Sechserkernen: zwölfmal ν = 5, achtzehnmal ν = 4. Zwei Paare über dieselben vier Kopien gehen nicht.
5. **Polynomialer Kernvektor bei ℓ = m:** kleinster Grad 2 (HK4), 3 (HK5, alle Sechserkerne), jeweils eindeutig bis auf Skalar; über ℚ und F₂ verträglich.

## Einordnung

**hergeleitet (Prosa)** —
- **Das Muster ist gebrochen:** ν wächst nicht verlässlich mit ℓ − m (S3-Kopien) und hängt von der Wahl der C_t ab. Mit ChatGPTs Gegenkern (ν = 0 bei ℓ = m) ist ν als Größe für K₀ erledigt.
- Nebenbefund für die Strangübersicht: Exakte Kerne mit ℓ − m = 3 existieren (m = 72); Blockgleichungen erlauben also mehr Überschuss als nur das eine angebaute Paar.

**offen** — was die zwölf Sechserkerne mit ν = 5 von den achtzehn mit ν = 4 trennt; nur relevant, falls ν doch wieder gebraucht wird.
