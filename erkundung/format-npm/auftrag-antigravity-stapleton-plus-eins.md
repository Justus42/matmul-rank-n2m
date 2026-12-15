Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Hydrogen, Reasoning hoch): unabhängige Lesung „Stapleton + 1“ für ⟨n,p,m⟩

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: aktueller `main`; nenne den Commit.

## Hintergrund

`erkundung/format-npm/chatgpt-stapleton-plus-eins.md` behauptet: Für jeden Körper und n ≥ 4, p ≥ 3, m ≥ 4 mit (p − 1)m ≥ n − 1 gilt R(⟨n,p,m⟩) ≥ (n + p)m + n − 1. Das ist eins mehr als Stapletons allgemeiner Satz (Zenodo 24732045). Bisher hat nur ein Claude-Modell den Beweis gelesen. Gesucht ist eine Lesung durch ein anderes Modell, ohne Kenntnis dieser ersten Lesung.

## Lies nur

- `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` §§3–7 (Normalform bis Ende des Beweises); §§0–2 zur Orientierung
- zum Vergleich der Werkzeuge bei einer einzigen inneren Richtung: `erkundung/n2n/chatgpt-moonshot-4210.md` §3 (Dualinklusion) und `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§3.3–3.4 (Zweikernbarriere)

Lies keine Datei, deren Name mit `opus-` oder `begleitchat-` beginnt.

## Teilaufgaben (ein Lauf, in dieser Reihenfolge)

**A. Dualinklusion (5) und Hauptungleichung (6), §4.3.** Folgt R^{⊕a} ⊆ row M aus den gemischten Brent-Identitäten für jede der a = p − 1 inneren Richtungen? Prüfe die beiden Gleichungen Ŵ(C_{i,v} B_η) = v ⊗ y_i und Ŵ(q_v D_y) = v ⊗ y, das Spannen über die v mit voll getragenem q_v und die Definition von B_* ≥ 0. Folgt (6) dann aus (4)?

**B. Segre-Restbudget (7), §4.4.** Stimmt die Dimensionsschranke für die Komponente des Nullorts von R auf P(X) × P(Y) und ihr Bild unter der dreifachen Segre-Einbettung mit P^{a−1}? Ist der Gebrauch von (SN) nach algebraischem Abschluss zulässig? Gilt (7) wirklich nur im Zweig j ≤ m + d − 1, und folgt im anderen Zweig l ≥ ad?

**C. Zweikernbarriere (9), (10), §5.** Gilt die Ableitung (9) nach jedem z_i bei mehreren transzendenten Parametern? Gilt die gewichtete Quadrikeninjektivität in Charakteristik 2? Haben zwei Rückkehrbilder höchstens eine Gerade gemeinsam, und folgt s ≥ 2 ⟹ k ≥ 2d − 1 aus der Projektion auf s − 2 Koordinaten?

**D. Fallunterscheidung §6 und §7.** Ist die Reduktion auf e = d − 1 und dann auf (d, a) ∈ {(4, 2), (3, 3), (3, 2)} vollständig? Trägt die Büschel-Normalform bei n = 4, p = 3, besonders der dritte Schur-Koeffizient und A_i(T) ⊂ T bei q = 3 (§7.4)?

Rechnen ist erlaubt, etwa die ganzzahlige Fallunterscheidung in §6 für kleine (n, p, m) abzählen, höchstens 30 Minuten. Programme nicht ins Repo legen, außer als kurzer Anhang im Bericht.

## Abbruchregel

Ein Durchgang. Kein Lean-Build. Findest du in einer Teilaufgabe eine Lücke, die du nicht reparieren kannst, lies die übrigen trotzdem zu Ende.

## Form

Schreibe `erkundung/format-npm/antigravity-lesung-stapleton-plus-eins.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main` (Titel ohne Urteil). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Je Teilaufgabe ein Urteil (trägt / trägt mit Reparatur / trägt nicht) und die erste Lücke. Keine anderen Dateien ändern.
