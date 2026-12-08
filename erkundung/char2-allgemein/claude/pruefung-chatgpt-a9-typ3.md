Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-typ3.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-typ3.md`. Abgelegt unverändert (SHA-256 beginnt mit `81da1988eb8a2a1c`), Lesestand `aa1718b`. Keine Rechnungen.

## Ergebnis

1. **Teilfrage 1 schließt nicht.**
   - Der Verträglichkeitstest (T6) für ein globales Υ an zwei Typ-III-Punkten ist exakt linear.
   - Die Eliminante in den Normalen (T7) hat aber Grad sieben, nicht drei. Kubische Unisolvenz greift deshalb nicht.
2. **Teilfrage 2, neuer Ausschluss:** Für das Profil 10 × (1,3) + 1 × (1,4) fallen die Defektränge ρ = 1 und ρ = 2.
   - Grundlage ist das Spektralträgerlemma (T8)/(T9): m_β ≥ |K| an jeder Nullstelle der Defektquadrik.
   - ρ = 1 erzwingt eine kollineare gesättigte Dreierklasse, im Widerspruch zu (S1).
   - ρ = 2 erzwingt eine Klasse mit mindestens fünf Stellen.
   - Es bleibt ρ = 3 mit |K| ≥ 5, K nicht kollinear (T10).
3. **Im Rest ρ = 3:**
   - Dreiecksträgerbedingung (T13).
   - Quadriktest (T14)/(T15).
   - Gemeinsame quartische Interpolation: dim ⟨f_{βi}⟩ ≤ 6 (T22) und dim C₄ ≤ 6 (T23).
4. **Fehlender Satz:** Zwei Typ-III-Blöcke außerhalb Q erzwingen dim C₄ ≥ 7. Daraus folgte sofort die Kappe von eins.

## Nachgeprüft (Arithmetik)

- dim S₄ = 15 und ev₄ surjektiv auf F¹⁰, also Kern der Dimension 5. Damit folgt (T22) mit 1 + 5 = 6.
- ρ = 1: Mindestens eine der beiden Wurzeln ist eine Dreierklasse, weil nur eine Klasse vier Stellen hat. Mit |K| ≥ 3 folgt |K| = 3, also kollinear nach C16.

Nicht nachgeprüft: (T1) bis (T7), (T11) bis (T21).

## Einordnung

Echter Fortschritt: Zwei der drei Defektränge sind für das einfachste Profil ausgeschlossen. Der Rest ist ein konkretes Rangziel (dim C₄ ≥ 7). Vor einem weiteren Schritt bräuchte es eine Gegenlesung außerhalb von ChatGPT, wie bei der Sättigung durch Opus.
