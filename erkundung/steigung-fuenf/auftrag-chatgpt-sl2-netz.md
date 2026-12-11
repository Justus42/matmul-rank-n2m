Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: das sl₂-Netz der Kreuzoperatoren und seine Sekantenanordnung

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Keine Repo-Änderung, kein Lean. Kleine Rechnungen sind erlaubt, mit Code und unveränderter Ausgabe.

## Lesebasis

- `erkundung/steigung-fuenf/chatgpt-m2-kreuzraum.md`: dein M2-Bericht.
- `erkundung/steigung-fuenf/chatgpt-moonshot-hasse-paarraum.md`: §1 (P(z), S_raw, Hasse-Ableitungen, G).
- `erkundung/steigung-fuenf/pruefung-m2-m3-gemini.md`: §5 (Kopplung an u_A, sl₂-Bündel, k×(generisch) ≤ g_A), §2 (Kappe c) und §9 (zwei Mauern, Leiter der Minimalindizes).
- `erkundung/steigung-fuenf/claude/fable-m3-stoerung.md`: §§3–4 (Defektbilanz (Z), Paarraum als Linkskern von R).
- `erkundung/steigung-fuenf/begleitchat-m2-sl2-pruefung.py`: HK-Zahlen zum Netz.

## Lage

**übernommen (Quelle)** — Für M ∈ gl₂ sei D_M die Abbildung K^r → V mit den Spalten Σ_{ij} M_ij·a_{ti}⊗b_{tj}.

- Aus den Brent-Identitäten folgt D_M·E = tr(M)·I. Für spurfreies M liegt im D_Mᵀ deshalb im Relationsraum C_raw.
- Darin stecken drei bisher getrennte Objekte:
  - P(z) aus M1 ist D_{M(z)}ᵀ auf der nilpotenten Konik det M = 0, mit M(z) = u wᵀ, u = (1, z).
  - Die Hasse-Ableitung P^{[1]} liegt bei det = −1.
  - D_J aus M2 ist ein Punkt mit det = 1.
- Ein innerer Basiswechsel H wirkt als Konjugation M ↦ HMH⁻¹.
- Der generische Rang des Netzes ist mindestens r − 3m − g_A. Daraus folgt k×(generisch) ≤ g_A.
- Bisher entstehen nur obere Schranken für Kreuzgrößen.
- **Wichtig:** Der generische Rangabfall auf der Konik ist höchstens g_A ≤ Δ_A. Ihn gegen Δ zu bezahlen ist trivial, und bei Δ_A = Δ_B = 0 ist er null (Lesenotiz §9).
- Das LP steht bei erzwungenem Δ_A = 0 bei 44/9. Über 4,9 kommt man also nur, wenn auch der exakte Split-Fall gehoben wird („Mauer 1“).

## Ein Ziel

**Finde eine untere Schranke für Ausgabegrößen (n₂₂ = ℓ, oder die kurzen Minimalindizes des Lift-Büschels), die aus der nichtgenerischen Entartung des Netzes kommt und auch bei Δ_A = Δ_B = 0 nicht verschwindet. Oder zeige an einem Zahlenhaushalt, dass es eine solche Schranke mit diesen Mitteln nicht gibt.**

Die Entartungsstruktur nach Spaltentyp, in P(sl₂) ≅ P²:

- Ein (1,1)-Term A_t = u_t α_tᵀ, B_t = β_t v_tᵀ gibt die Spalte (α_tᵀ M β_t)·u_t⊗v_t. Sie verschwindet auf einer Geraden, der Sekante durch die Konikpunkte z_A(t) und z_B(t).
- (1,2)- und (2,1)-Terme verschwinden in je einem Konikpunkt.
- (2,2)-Terme verschwinden nirgends.

Bei Δ = 0 gilt n₁₂ = n₂₁ = 0. Dann besteht das Netz aus n₁₁ Sekantenspalten und ℓ = n₂₂ nirgends verschwindenden Spalten. Das Bild liegt im Relationsraum der Dimension r − 3m, und die Bedingung D_M·E = 0 gilt für alle M.

### Teilfrage 1: Struktur (höchstens eine Seite)

- Welche Bedingungen legt die Brent-Identität der Sekantenanordnung auf? Etwa: Wie viele (1,1)-Spalten dürfen durch einen Punkt von P² gehen, ohne dass der Rang dort unter r − 3m − (Defekt) fällt?
- Ist die B-seitige Familie dieselbe Konik?
- Was ändert sich in Charakteristik 2? Dort ist I spurfrei und M′(z) = I.

### Teilfrage 2: Schranke

- Gesucht ist eine Ungleichung, die bei Δ = 0 ℓ = n₂₂ nach oben beschränkt (HK hieße ℓ ≤ m) oder Minimalindizes 2 bis 4 des Lift-Büschels ausschließt (Lesenotiz §9, Leiter: Index ≥ 5 im Mittel ergäbe 54/11).
- Prüfe sie an HK3–HK8. Das Prüfskript zeigt, dass D_J in der Standardbasis dort entartet ist (z. B. Rang 6 statt 10 bei HK5), weil J auf vielen Sekanten liegt.

## Form

- Deutsch, Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“, „gerechnet (Programm)“ oder „offen“. Keine Statuswörter.
- Am Ende eine Zeile: Welche Steigung ergäbe die neue Zeile mit der bestehenden Buchhaltung? Gerechnet, oder ausdrücklich als offen markiert.

**Abbruchregel:** Höchstens zwei Teilfragen. Entstehen nur obere Schranken für Kreuzgrößen, nur Schranken, die bei Δ = 0 trivial werden, oder nur eine einseitige Schranke für Δ_B, dann sag das klar und hör auf.
