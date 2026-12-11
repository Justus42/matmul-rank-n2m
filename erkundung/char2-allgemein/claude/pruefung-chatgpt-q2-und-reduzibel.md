Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-q2-abhaengigkeit.md` und `chatgpt-a11-rang2-reduzibel.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: beide Antworten ganz.

## A₉: Q2 vor der Defektgeraden

**übernommen (Quelle)** — Die Quotientenbasis aus G2 hängt nur an Nr. 1–8 der Wegdatei, vor allem an der kubischen Unisolvenz in Nr. 7 (Starrheitssatz §1, Zeile 42). ChatGPT nennt diesen Teil G2a. Erst der folgende Absatz (G2b: Paarprojektion, Unabhängigkeit der z, Singularität von T) braucht Nr. 16. Q2 braucht nur G2a und den Rahmen aus Nr. 8. Daraus folgt die Kette:

- Q2 gibt u ≥ 7.
- Nr. 12 (u + dim D = 8) gibt dim D ≤ 1.
- Nr. 15 (D ≠ ⊥) gibt dim D = 1 und u = 7.

Damit entfallen Nr. 13–14, also Spektralschnitt und Brent-Budget.

**hergeleitet (Prosa)** — Das deckt sich mit der Lesenotiz zum Bauplan. Für den Lean-Bau heißt es:

- Paket F (Nr. 13–14) entfällt.
- An seine Stelle tritt ein kleineres Paket F′ mit G2a und Q2. Es braucht die Pakete C und D (Unisolvenz, Zeilenmodell) und E (Nr. 12) und muss vor Paket H (Nr. 16) fertig sein.
- G2a wandert damit aus Paket I nach vorn. Paket I behält G2b.
- Die Brent-Identitäten aus Nr. 4 bleiben nötig; sie liegen schon in Paket A.

Den Bauplan schreibe ich nicht um. Diese Notiz ist die maßgebliche Änderung für die Aufträge der späteren Pakete.

## A₁₁: reduzibler Rang-zwei-Typ

**übernommen (Quelle)** — Ergebnis:

- **Normalformen:** Es gibt zwei, den diagonalen Typ diag(X₀, X₁) und den dreieckigen Typ [[X₀, X₂], [0, X₁]].
- **Wo R2.1 bricht:** Im diagonalen Typ ist ∇D₁ ∝ (0, n₂, n₁) und ∇D₂ ∝ (n₂, 0, n₀). Die gemeinsame Gradientenrichtung aus R2.1 fehlt, also entfällt die doppelte Schnittzählung. Bézout gibt nur die Ranggrenzen 16, 13, 11 und 10, kein Widerspruch zu Kubikrang zehn.
- **Lokales Beispiel:** F₁ = (X₁X₂, X₂², 0) und F₂ = (X₂², X₀X₂, 0) mit transversalem Schnitt.

Ein Ausschluss des reduziblen Typs gelingt nicht.

**hergeleitet (Prosa)** — Nachgerechnet:

- Am Punkt n = (1,1,1) gilt D₁ = n₀²n₁n₂ + n₁⁴ = 0 und D₂ = n₁²n₀n₂ + n₀⁴ = 0. Die Gradienten sind (0, n₀²n₂, n₀²n₁) = (0,1,1) und (n₁²n₂, 0, n₁²n₀) = (1,0,1). Sie sind unabhängig, der Schnitt ist also transversal.
- D₁ entsteht aus F₁(P₀) mit P₀ = (0, n₂, n₁) und F₁(P₀) = (n₁n₂, n₁², 0). Das stimmt.

Das Beispiel ist lokal: kein Θ-Rang, keine Realisierung. Es zeigt nur, dass der Hebel aus R2.1 hier fehlt. Der reduzible Typ bleibt offen, ebenso der glatte Typ mit d_q = 8.
