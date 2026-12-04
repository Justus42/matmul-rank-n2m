Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-32 (m = 11, Tupel (3,0,0,0,3,3,0), Komponentenbudget im Nullüberschuss)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-32-m11-komponenten.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C32), unverändert abgelegt, wie von Justus übergeben. Gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Teilen kein Fehler. Die Zählfilter lassen neun Komponentenverteilungen übrig: drei ungeteilte und sechs geteilte. Für eine geteilte Verteilung gibt der Text sogar ein Y-seitiges Modell an. Bei m = 10 Fall 1 gibt es keinen neuen Ausschluss. Die Abbruchregel ist eingehalten. Der Chat schließt zusätzlich eine der neun Verteilungen aus, siehe Anmerkung unten.

## Nachgerechnet

- **(32.2):** Weil K gerade ist, ist 3m + (3/2)K ganz. Daher ist 3m + (3/2)K ≥ ⌈150m/31⌉ äquivalent zu 31K ≥ 38m.
- **(32.1):** Die strikte Ungleichung K < 2m schließt gegenüber meiner Aufzählung in der Lesung zu C31 die Typen (1,2), (2,4), (3,6), (4,8), (5,10), (6,12) und (7,14) aus. Die Typenliste stimmt dann überein.
- **(32.4):** Aus 3j_Ω = rk Γ⁰ + 12 und rk Γ⁰ = 3M − 21 folgt j_Ω = M − 3. Aus j_Ω ≤ rk Γ⁰ folgt M ≥ 9. Die Eingangsgleichung stammt aus C30 und ist hier nur übernommen.
- **Aufzählung:** Das Skript aus §2 ist aus der Datei herausgelöst und im Chat mit `python3 -I -B` gelaufen, Exitcode 0. Die Ausgabe stimmt Zeile für Zeile mit der Rohausgabe in §2 überein.
- **§3, Determinante 15 − 6 = 9:** stimmt.
- **(32.7) bei m = 10:** Das ist die Korrektur um den Kern der nicht injektiven Paarabbildung, ½ν_C. Die ungeteilte Komponente ist nicht gesättigt, weil 38 nicht durch 3 teilbar ist. Das stimmt.

## Nur gelesen

- (32.5) und (32.6), insbesondere der Rangfilter k_θ ≤ ⌊(3K/2 − m)/2⌋ aus der Gruppenbasis.
- Das Y-seitige Modell in §3 im Einzelnen.

## Anmerkung des Chats: eine Verteilung fällt durch R(⟨3,2,8⟩) = 40

Die Kompression aus C31 §1.3 liefert für jede abgeschlossene Komponente ein Verfahren für ⟨3,2,m_C⟩ der Länge höchstens 3m_C + (3/2)K_C. C31 und C32 vergleichen diese Länge nur mit der allgemeinen Schranke ⌈150m_C/31⌉. Für kleine m_C sind aber schärfere untere Schranken bekannt:

- R(⟨3,2,7⟩) = 35 und R(⟨3,2,8⟩) = 40 über jedem Körper. Beide haben in diesem Repo den Status geprüft (README, `ergebnisse/`).
- Yang gibt 15, 20, 25, 30 für m = 3, 4, 5, 6.

Die Rechnung im Chat für die neun Zeilen ergibt:

| Verteilung | Länge je Komponente | untere Schranke | Ergebnis |
|---|---|---|---|
| (3,4)+(8,10) | 15 und 39 | 15 und 40 | **39 < 40, fällt** |
| (4,6)+(6,8) | 21 und 30 | 20 und 30 | (6,8) genau auf 30 |
| übrige sieben | | | keine Verletzung |

Damit bleiben acht Verteilungen. Der Schluss setzt die Zulässigkeit der Kompression (C31 §1.3, hier nur gelesen) und die Gleichheit a_C = 3m_C − (3/2)K_C aus (31.13) voraus. Der Hebel ist allgemein: Jede künftig bekannte exakte Schranke für kleines m schneidet weitere Komponententypen ab. Mit dem ungeprüften Wert 45 für ⟨3,2,9⟩ in Charakteristik ≠ 2 fällt allerdings nichts Weiteres: Die einzige Komponente mit m = 9, (9,14), hat Länge 48.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Der Lesestand nennt den Main-SHA.
