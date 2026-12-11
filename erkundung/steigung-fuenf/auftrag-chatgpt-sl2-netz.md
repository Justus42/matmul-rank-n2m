Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: das sl₂-Netz der Kreuzoperatoren (M1 und M2 als ein Objekt)

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Keine Repo-Änderung, kein Lean. Kleine Rechnungen sind erlaubt, mit Code und unveränderter Ausgabe.

## Lesebasis

- `erkundung/steigung-fuenf/chatgpt-m2-kreuzraum.md`: dein M2-Bericht.
- `erkundung/steigung-fuenf/chatgpt-moonshot-hasse-paarraum.md`: §1 (P(z), S_raw, Hasse-Ableitungen, G).
- `erkundung/steigung-fuenf/pruefung-m2-m3-gemini.md`: §5 (Kopplung an u_A, sl₂-Bündel, k×(generisch) ≤ g_A) und §2 (Kappe c im vollen LP).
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
- Bisher entstehen nur obere Schranken für Kreuzgrößen. Untere Schranken, die Δ_A oder Δ_B belasten, fehlen.

## Ein Ziel

**Untersuche das ganze Netz {D_M : M ∈ sl₂} als ein Objekt. Finde eine Ungleichung, in der der Rangabfall auf der Konik nach unten gegen Δ_A + Δ_B oder gegen 5m − r bezahlt wird. Oder zeige an einem Zahlenhaushalt, dass es eine solche Ungleichung mit den vorhandenen Mitteln nicht gibt.**

### Teilfrage 1: Aufbau (höchstens eine Seite)

- Ist die B-seitige Hasse-Familie dieselbe Konik (u wᵀ mit w ⊥ u) und damit dasselbe P(z)? Oder ist sie eine andere Kurve? Folgt daraus eine Beziehung zwischen g_A und g_B?
- Was ändert sich in Charakteristik 2? Dort ist I spurfrei, D_I·E = 2I = 0, und M′(z) = I.
- Welche Größen des Netzes sind unabhängig von der Basiswahl, welche hängen nur vom Verfahren ab, und welche entsprechen den M1-Größen g, d, u, u_S?

### Teilfrage 2: Bezahlung

- Gesucht ist eine Zeile, die den Rangabfall auf der Konik, die Kerne von D_M an Punkten mit det ≠ 0 und die Split-Kerne K_A, K_B aus M2 verbindet. Ein Kandidat: ein Koszul- oder Wronski-Argument entlang der Konik, das die Kernfamilie von P(z) mit den lokalen Kernen P_A, P_B vergleicht.
- Prüfe die Zeile an HK3–HK8.
- Prüfe sie außerdem am m = 73-Punkt aus `pruefung-m2-m3-gemini.md`: g = 6, u = 24, Δ_A = 48, r = 354.

## Form

- Deutsch, Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“, „gerechnet (Programm)“ oder „offen“. Keine Statuswörter.
- Am Ende eine Zeile: Welche Steigung ergäbe die neue Zeile mit der bestehenden Buchhaltung? Gerechnet, oder ausdrücklich als offen markiert.

**Abbruchregel:** Höchstens zwei Teilfragen. Entstehen nur obere Schranken für Kreuzgrößen, etwa noch eine Variante von k× ≤ g_A, oder nur eine einseitige Schranke für Δ_B, dann sag das klar und hör auf.
