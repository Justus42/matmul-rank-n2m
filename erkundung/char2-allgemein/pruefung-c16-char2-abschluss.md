Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-c16-char2-abschluss.md`

**übernommen (Quelle)** — ChatGPT (Auftrag `auftrag-chatgpt-c16-char2-abschluss.md`) schließt in Prosa die beiden Restzweige von C16 bei B = 3 in Charakteristik 2:
- **w = 0:**
  - Die Kernabrechnung (A4) erzwingt L = dim HP₂ = 18.
  - Neu hergeleitet wird die Präsentation H = WP₁ mit genau zwei linearen Syzygien und primitivem Kreuzprodukt. Daraus folgt die Diagonalsurjektivität, also dim D_H = 3 (A10).
  - Mit dem vollständigen Dreieckszeugen aus `chatgpt-gegenlesung-r43.md` fallen R = 0 (beide ν) durch Zählung. R = 1 erzwingt volle Diagonalsättigung (A11).
  - Das Normalformlemma ist neu hergeleitet: Der Koeffizientenspann von D_H hat Dimension mindestens 5, im regulären wie im singulären Matrixbüschel. Das widerspricht dim E = 4.
- **Y-Linien-Zweig w = 1, R = 0, ν = 1:**
  - Der Y-Anteil des ersten Brent-Fehlers wird durch eine einzige lineare Bedingung abgerechnet (A17)–(A19).
  - Zwei Quadrat-Koszulrelationen genügen über ein Kongruenzlemma für alternierende 3×3-Matrizen. Daraus folgen (24) (A21) und (33) (A23).
  - Zum Schluss steht ein Rangwiderspruch: Rang 3 auf Ω gegen höchstens dim U + ν = 2 (A29)/(A30).
- Mitgeliefert ist eine Liste der Lean-Schritte mit Anschluss an die Sätze aus Bericht 16.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- Das Skript in Anhang A ausgeführt (mit SymPy 1.14); die Ausgabe ist zeichengleich.
- **Zählung bei w = 0, R = 0:** Aus (A6) folgt 24 ≤ 18 + q_Y + δ ≤ 18 + 1 + 3 = 22, Widerspruch.
- **Kongruenzlemma:** Liegen die Bilder zweier unabhängiger alternierender 3×3-Matrizen in einer Ebene, dann sind nach Basiswechsel letzte Zeile und Spalte null. Der Raum alternierender 2×2-Matrizen ist aber eindimensional. Stimmt, ohne Division durch 2.
- **Schluss (A30):** Der Kern der Restriktion von w_λ(hP₂) auf Y liegt in U (Dimension 1), und das Y-Bild hat höchstens Dimension ν = 1. Also ist der Rang höchstens 2, gegen Rang 3 auf Ω. Stimmt.

**offen** — Nicht nachgerechnet:
- die Syzygienpräsentation in §1.1;
- die Fallunterscheidung der Matrixbüschel in §1.3 jenseits der beiden Minoren;
- (A18), (A22)–(A28).

Die Prosa stammt von ChatGPT; eine Gegenlesung durch Claude Code oder Antigravity steht aus. Danach Lean nach der Liste in §3.
