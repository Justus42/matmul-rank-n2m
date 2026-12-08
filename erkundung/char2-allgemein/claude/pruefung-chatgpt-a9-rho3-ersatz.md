Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-rho3-ersatz.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-rho3-ersatz.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `75f71253d9d479b9`), Lesestand `400996c`. Gelesen ganz. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Kein Ersatz im Sinn von (MR1).** Bei ρ = 3 ist u²k + uvTk + v²Nk ≠ 0 für jeden projektiven Punkt, auch über dem algebraischen Abschluss. Eine gemeinsame Auswertung, die den Defekt auf allen Blöcken tötet und die Rohpfade inzident macht, gibt es nicht. Eine konstante Kombination der drei Koeffizienten zerstört die reine Quadratrichtung, außer in dem Fall, der wieder eine Auswertung ist. Der Kern von c ↦ d_c hilft nicht.
2. **Lokaler Ersatz:**
   - (RE4): homogene Gleichung auf allen Blöcken ohne lokale Defektkomponente bei α.
   - (RE5): wurzelfreie homogene Gleichung im Quotienten Q_P = X_P/Fk_P, auf allen Blöcken, unabhängig von Indexwahl und Spezialisierung. Auf Einerblöcken in K ist sie leer, auf Zweierblöcken in K verliert sie Richtungen.
3. **Exakte Ergänzung:** Ein Konsistenzoperator H auf Z = ker E mit R = {c ∈ Z : H(c) = 0} (RE6, RE7). Das ist eine Umformung von (FP18), kein neuer Zwang.
4. **Neue Deckungsbedingung (RE9):** Bei genau einer defekten Geraden und c_* ≠ 0 tragen mindestens |K| − 1 Punkte von K aktive nichtdefekte Inzidenzen; mit |K| ≥ 6 (Astra) also mindestens fünf.
5. **Quartiktest und Rahmenhyperebene** liefern keine homogene Inzidenzgleichung; sie schränken nur die Geometrie ein.
6. **Kleinster offener Teilfall:** (r, t, e) = (9, 1, 0) mit leerer defekter Gerade (d_{L_*} = 0). Dort sieht (RE5) die defekte Gerade gar nicht, H aber schon. Fehlend ist (RE11): dim ker(H_Λ|Z_Λ) + 1[b_* ∈ H_Λ(Z_Λ)] ≤ 2. Teilfrage 2 nicht begonnen.

## Einordnung

**hergeleitet (Prosa)** —
- **Nachgerechnet:** die Injektivität in (RE8). Die Punkte von K liegen nicht auf L_*. Die Richtung b_* + b_{*,0}a_* liegt in L_*, also verschwindet der lineare Teil von n_* darauf, ihre i-te Koordinate c_i aber nicht. Damit sind die linearen Teile von n_* und P ↦ P_i unabhängig, und (n_*(P), P_i) ist auf der affinen Ebene P₀ = 1 injektiv. Das trägt.
- **Ehrlicher Befund:** Der MR-Mechanismus überträgt sich nicht. Bei ρ = 3 bleibt eine exakte, aber schwächere Gleichung (RE5) und ein Kompensationsproblem auf K. Das deckt sich mit den früheren Läufen (Astra, Fable): ρ = 3 ist der harte Kern.
- **Der kleinste Fall ist gut gewählt.** (9, 1, 0) mit leerer Defektgerade ist genau die Lage von Astras GF(16)-Y-System, das den Quartiktest besteht und erst an der Operatorfortsetzung scheitert. (RE10) und (RE11) sind lineare Algebra auf echten Rohdaten. Für feste Daten ließen sie sich ausrechnen, aber eine Existenzaussage über alle Daten braucht wieder Prosa.
- **Gegenlesung:** (RE6) (Indexunabhängigkeit), (RE7) und (RE9) vor einem Folgeauftrag durch ein Nicht-ChatGPT-Modell.

**offen** — (RE11) im Fall (9, 1, 0); allgemein ρ = 3.
