Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Untergrenze über 354/73 – der Hebel der zweiten Rückkehr

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`. Antwort auf Deutsch als eine Markdown-Datei mit der ersten Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken: „hergeleitet (Prosa)“, „übernommen (Quelle)“, „offen“. Keine Statuswörter. Du kannst nichts ausführen. Was du nicht von Hand rechnen kannst, beschreibst du als Messauftrag für Codex oder als Lean-Auftrag.

## Lage

**übernommen (Quelle)**

- Untergrenzen für die Steigung von R(⟨3,2,m⟩): 63/13 ≈ 4,846, in Lean geprüft (`lean/YangBounds/SlopeSixtyThreeFinal.lean` und die beigelegten Dateien), und 354/73 ≈ 4,849, Lean in der Erkundung (`paket-354-73`, Bericht und Zertifikat beigelegt).
- Obergrenze seit heute: 69/14 ≈ 4,929 über jedem Körper außer F₂ (Verfahren für ⟨3,2,14⟩ mit 69 Produkten). Über F₂ ist sie 79/16. R(⟨3,2,16⟩) = 79 gilt über jedem Körper.
- ChatGPT (`chatgpt-354-73-d0-rand.md`, beigelegt) hat die Randlage des 354/73-Zertifikats exakt aufgelöst. S = 73r − 354m ist eine gewichtete Summe nichtnegativer Reste, und es gilt 2ν ≤ S.
- Der Rückkehrbeweis (`ret18`) benutzt nur die Richtung i = 1. Die zweite Rückkehr liefert den Zusatzrang G = rank Γ mit G + 2ν ≤ S.
- Eine Steigung über 354/73 folgte bereits aus einer skalierenden Untergrenze (O): dim M₂⁰ − dim{f ∈ M₂⁰ : c₂²f ∈ c₁²M₁⁰} ≥ η′m − C′S.
- ChatGPT zeigt an einem Vandermonde-Beispiel, dass (O) nicht aus der Θ-Separation der unquadrierten Bilder folgt.

## Ziel

**Hebe die Untergrenze über 354/73, oder zeige klar, warum dieser Hebel es nicht kann.**

Du hast freie Hand beim Weg. Mögliche Ansatzpunkte, ohne Verpflichtung:

- (O) aus der konkreten Struktur der M_i⁰ beweisen: aus dem Liftsystem, den Hasse-Relationen, der Brent-Struktur auf Y und Ω. Das Vandermonde-Beispiel reproduziert diese Struktur nicht.
- Eine Überlappung c₂²f = c₁²g selbst als neue Rückkehr nutzen, die ein Element in D₀ erzeugt oder den Kern von w belastet.
- Eine andere, schon im Beweis vorhandene Zeile, die den Gleichheitsfall des Zertifikats ausschließt.
- Einordnung: Welche Steigung kann diese Beweisfamilie höchstens erreichen? Mauer 1, also 44/9 beim Hasse-LP mit erzwungenem exaktem Split, ist ein Hinweis.

## Lieferung

1. Die Kernaussage, genau formuliert, mit Beweis oder Skizze und ehrlich markierten Lücken.
2. Wenn eine neue Steigung herauskommt: die neue Zertifikatszeile bzw. LP-Zeile und die exakte Zahl.
3. Aufträge für Codex (Rechnung) oder Lean, die das prüfen.
4. Zum Schluss eine Zeile mit den Schranken der Steigung je Körperklasse nach deinem Stand.

**Abbruchregel:** Bleibt nur eine Umformulierung des Bekannten, sag das klar und hör auf.
