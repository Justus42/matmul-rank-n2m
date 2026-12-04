Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-34 (zweite Lesung der Astra-Antwort A9, Reichweite des Quotientenverfahrens)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-34-m11-quotient.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C34), unverändert abgelegt, wie von Justus übergeben. Gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis:** C34 liest A9 §1–§3 unabhängig und findet keinen algebraischen Fehler. Bestätigt werden:
- die Raumgleichheit (A9.2), über eine Blockmatrixrechnung und eine zweite Kontrolle über den Rohgraphen;
- die Rang-eins-Erhaltung im Quotientenverfahren;
- der Gleichheitsfall M = 10, auch für Stellen mit c̄_ω = 0. Die Unabhängigkeit von A^ω und B^ω folgt aus der Definition von Ω als Menge der Stellen vom Rang zwei.

Damit ist der Ausschluss von sieben der neun Verteilungen aus C32 zweimal gelesen, von Chat und ChatGPT, nach Astra als Autor. (3,4)+(8,10) fällt unter dem Eingang R(⟨3,2,8⟩) ≥ 40 (im Repo in Lean geprüft). Im Nullüberschuss bleibt (11,14).

## Neu in C34

- **(34.13)**: Der ganze rechte Ω-Kern liegt in I_in², auch ohne Sättigung und auch bei ε_C = 1.
- **(34.15) mit (34.16)**: Das Quotientenverfahren auf dem Spaltenraum I_col aller Y-Ausgaben gibt in allen Zweigen I_col = I, (34.17). Bei ε_C = 1, t = 8 gilt der Gleichheitsschluss ohne Sättigung.
- **Kein ganzer Zweig fällt.** Für allgemeinere Ausgabeprojektionen benennt C34 das fehlende Kriterium (34.20): (G ⊗ J₀) ∩ 𝓓_Y = 0 für ein J₀ ausreichender Dimension. Ein lineares Gegenbeispiel zeigt, dass die Ausgabedimension allein nicht genügt.

## Nachgerechnet

- **(34.14)**: dim V₀^quo = 2(m − h₀) − (2m − t) = t − 2h₀.
- **(34.15)**: rk D ≤ N − t + 2h₀.
- Bei N − t ∈ {2, 3}: Für h₀ = 1 ist 4 bzw. 5 < 6. Für h₀ = 2 ist 7 < 10. Für größere h₀ wächst 2h₀ + 3 langsamer als ⌈150h₀/31⌉.
- Bei m = 11, t = 8, ε_C = 1 ist N − t = 4. Für h₀ = 1 ergibt sich Gleichheit 6. In (34.16) gilt dim (V₀^quo)³ = 3·6 = 18 = 2·9 = dim (ker C)². Wegen der Bijektivität von 𝓛_roh bei t = 8 folgt die Raumgleichheit.
- Die Tabelle in §2.4: u(h) = min(N, N − t + 2h) und die Kerndimension 3t − 2N stimmen in allen Zeilen.

## Nur gelesen

§1.1–§1.4 im Einzelnen (deckt sich mit meiner Lesung zu A9), §2.3 und §3.

## Stand

Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0:
- **m = 11, (3,0,0,0,3,3,0):**
  - Im Nullüberschuss t = 8, ε_C = 0 ist nur (11,14) offen. Das Ziel ist (A9.10).
  - Die Zweige t = 9, 10 und ε_C = 1 sind offen. Der Hebel (34.20) ist nicht erzwungen.
- **m = 10 Fall 1:** offen.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Der Lesestand nennt den Main-SHA. Das eingebettete Skript ist laut Text mit Exitcode 0 gelaufen.
