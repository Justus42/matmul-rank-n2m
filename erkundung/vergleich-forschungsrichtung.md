Außerhalb der Stufen, ungeprüft, kein Status.

# Vergleich der Antworten von ChatGPT und Fable zur Forschungsrichtung

Notiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: `chatgpt-forschungsrichtung.md`, `claude/fable-forschungsrichtung.md` und zur Kontrolle `lage-n2m.md`, Abschnitt „Stand nach m“.

## Rangfolgen

| Rang | ChatGPT | Fable |
|---|---|---|
| 1 | A₁₁: Operatorstarrheit, glatter Rang-zwei-Fall (Graphentest mit Q4) | Extremalprofil der Steigungszeilen (LP, neue Zeile jenseits 63/13) |
| 2 | Moonshot: Nichtlift-Vektoren und Netz (X3) | A₁₀ bei 2 ≠ 0: Einzelwert R(⟨3,2,10⟩) = 50 |
| 3 | A₁₀ in Charakteristik 2 über die Restriktionsbrücke zum A₉-Endsatz | Moonshot, verengt auf Hesse-Prüfstein und (NL₀) |
| nicht | χ-Weg, LP-Umgewichtung, ungezielte Enumeration | A₁₁ bis zum Ende, χ-Weg, Umgewichtung der Zählzeilen, SAT am Kern 24, Grenzrang |

## Wo beide übereinstimmen

**hergeleitet (Prosa)**

- **Moonshot:** geringe Chance. Der erste Schritt ist in beiden Antworten der Hesse-Prüfstein, der schon vergeben ist (`auftrag-claudecode-hesse-pruefstein.md`). Tragen kann der Ansatz den Lokal-global-Test nur mit T und N und der gemeinsamen Quotientenbasis.
- **A₁₀:** Beide haben A₁₀ unter den drei Richtungen.
- **Nicht weiter:** χ-Weg und reine Umgewichtung vorhandener Zeilen.

## Wo sie sich widersprechen

**hergeleitet (Prosa)**

- **A₁₁:** ChatGPT setzt es auf Rang 1, Fable rät ab. Fables Grund lässt sich im Lagebild nachprüfen: Bei m = 11 sind in Charakteristik ≠ 2 noch A₁₁ und E₁₁ offen, in Charakteristik 2 zusätzlich B₁₁ und C₁₁. Selbst ein vollständiger Ausschluss von A₁₁ gäbe also keinen Einzelwert. ChatGPT hat nach eigener Angabe von der A₁₁-Datei nur §5 gelesen und begründet mit dem Werkzeugwert. **Hier überzeugt Fable.** A₁₁ ruht.
- **A₁₀:** Bei ChatGPT geht es um Charakteristik 2 und braucht den A₉-Endsatz. Bei Fable geht es um 2 ≠ 0. Laut Lagebild ist A₁₀ dort die einzige offene Familie. Ein Ausschluss gäbe also unmittelbar R(⟨3,2,10⟩) = 50 bei 2 ≠ 0. Auch hier ist Fables Fassung die mit dem klareren Ertrag. Sie hängt allerdings an einem offenen Punkt, den Fable selbst nennt: Ist die Brücke (38) charakteristikfrei?
- **Extremalprofil:** Nur Fable hat das als Richtung. Die Leitbeobachtung lautet: Mit r + ℓ = 6m + Δ_A und der Kappe ℓ ≤ m + (7/6)·Δ_A gilt r ≥ 5m − Δ_A/6. Die Schranke 63/13 wird also bei Δ_A = 12m/13 angenommen, weit weg vom exakten Split-Fall. Nachgerechnet: 5 − (12/13)/6 = 5 − 2/13 = 63/13. Die Arithmetik stimmt. Ob die Kappe die Zeilen aus Rahmen §2 richtig zusammenfasst, habe ich nicht geprüft. Wenn ja, folgt daraus: Der Moonshot kann im Stratum Δ_A = 0 die allgemeine Schranke nicht bewegen. Das sagt der Moonshot-Bericht selbst auch (§5 „offen“).

## Empfehlung des Begleitchats

**hergeleitet (Prosa)**

1. **Hesse-Prüfstein (Claude Code, schon vergeben):** von beiden empfohlen, billig.
2. **Extremalprofil-LP (Claude Code, Sonnet):** billig, rein rechnerisch. Er prüft Fables Leitbeobachtung und zeigt, wo eine neue Zeile ansetzen müsste. Wenn das Ergebnis die Leitbeobachtung bestätigt, ist das die Richtung, die die allgemeine Untergrenze bewegen kann.
3. **A₁₀ bei 2 ≠ 0 (ChatGPT, Prosa):** zuerst die eine Frage, ob die Brücke (38) charakteristikfrei ist und bei 2 ≠ 0 δ_H ≥ 1 gibt. Das ist Fables erster Auftrag, mit Abbruch an der ersten Stelle, die Charakteristik 2 braucht.
4. **A₁₁:** ruht.
5. **Moonshot:** nach dem Hesse-Ergebnis genau ein weiterer Versuch, wie von Fable vorgeschlagen, sonst ruht die Linie.
