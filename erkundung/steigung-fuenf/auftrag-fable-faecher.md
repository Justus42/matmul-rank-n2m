Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Fächer und B-Defekt (Satz T ohne Hypothese (U))

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`. Antwort auf Deutsch als eine Markdown-Datei mit der ersten Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken: „hergeleitet (Prosa)“, „übernommen (Quelle)“, „offen“. Keine Statuswörter. Du kannst nichts ausführen. Was du nicht von Hand rechnen kannst, beschreibst du als Messauftrag.

## Lage

**übernommen (Quelle)**

- **Deine letzte Antwort (`claude/fable-n3-zutat.md`):**
  - Faserschranke (F), für n = 3 die Regel (Z3);
  - Satz T: Im exakten A-Split mit n = 3 gilt unter (U) ℓ ≤ m.
- **Begleitchat-Rechnung (`pruefung-fable-n3-zutat.md`):**
  - (F) ist nachgerechnet.
  - HK3–HK8 haben Kreise als Schnittgraphen.
  - Das ⟨4,2,5⟩-Verfahren (n = 4, Δ = 0, ℓ = 8 > 7,5) erfüllt (U) vollständig und hat nur geteilte Zweifachschnitte. Sein Schnittgraph ist dreiregulär. Gebrochen ist allein die Blockfüllung aus (I), die n = 3 braucht.
- **Codex-Messung (`pruefung-codex-schnittgraph.md`):**
  - (U) wird an den F₂-Sechserkernen (ℓ = m = 6) und am Blockkern m = 24, ℓ = 25 ausschließlich durch **Fächer** verletzt. Ein Fächer sind drei Terme mit gemeinsamem linken Punkt x und linear abhängigen rechten Punkten.
  - Mit s = Zahl der Kanten (geteilte Konikelemente) und θ = 3ℓ − s − dim W₀ gilt ℓ ≤ m + (s + θ − ℓ)/3:

    | Objekt | s + θ − ℓ |
    |---|---:|
    | HK | 0 |
    | Sechserkern | 1 |
    | Kern 24 | 3 |

  - Der Kern 24 erfüllt nur die Blockgleichungen. Er ist kein Verfahren. Nach dem M2-Bericht (§2.4) erzwingt die B-Seite dort Δ_B ≥ 6.

## Ziel

**Schließe die Lücke in Satz T: Zeige, dass Fächerrelationen B-Defekt kosten oder durch Baumkomponenten aufgewogen werden. Ideal ist s + θ − ℓ ≤ c·Δ_B mit einer Konstanten c, oder ein Ausschluss von Fächern bei Δ_B = 0. Daraus folgte im beidseitig exakten Split ℓ ≤ m für n = 3.**

Der Weg ist frei. Mögliche Ansatzpunkte, ohne Verpflichtung:

- **Die B-seitige Lage eines Fächers.** Drei Terme mit gemeinsamem x ∈ H_t und abhängigen rechten Punkten. Was erzwingen die B-Split-Gleichungen (die transponierte Faserschranke |Ω^x| + dim X_x ≤ m, die Blockgleichungen der B-Seite, die Y-Terme), und wo entsteht B-Defekt?
- **Der Y-Teil der Brent-Identität.** Satz T benutzt nur die Ω-Blockgleichungen. Der Kern 24 zeigt, dass das nicht reicht. Welche Gleichung zwischen Y- und Ω-Termen verbietet einen Fächer oder macht ihn teuer?
- **Die Kreuzzeilen aus M2** (M2.1–M2.4, Kopplung von Δ_A und Δ_B) als mögliche Zahlstelle.
- Prüfe auch, ob Satz T ohne (U) mit θ als Korrektur sauber formulierbar ist, also welche Graphstruktur dann noch folgt.

## Lieferung

1. Die stärkste Aussage, die du herleiten kannst, genau formuliert, mit Beweis oder Beweisskizze. Lücken ehrlich markieren.
2. Kontrolle an HK, an den Sechserkernen und am Kern 24, soweit von Hand möglich. Der Kern 24 muss die Aussage über Δ_B > 0 bestehen.
3. **Einen Messauftrag für Codex**, der die Aussage testet. Vor allem: Lassen sich die Sechserkerne zu vollen Verfahren mit Δ_B = 0 fortsetzen? Welches Δ_B erzwingt ein Fächer an echten Daten?
4. Zum Schluss eine Zeile: Was folgt für Mauer 1 und für die Steigung, gerechnet, abgeschätzt oder offen?

**Abbruchregel:** Findest du nur Umformulierungen von ℓ ≤ m oder nur Schranken, die die Blockgleichungen allein schon liefern (die also am Kern 24 nicht greifen), dann sag das klar und hör auf.
