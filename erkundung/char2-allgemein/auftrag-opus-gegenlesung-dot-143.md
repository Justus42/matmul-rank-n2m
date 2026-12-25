Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots Normalendirektheit bei 14.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `opus-gegenlesung-dot-143`. Lies `CLAUDE.md`.

## Lage

Dots Bericht `erkundung/char2-allgemein/chatgpt-14-3-acht.md` behauptet mit einem Handbeweis, ohne Suche:
- **Satz A (Normalendirektheit):** Unter (N) und Σ dim M_{c,R} ≤ 24 sind die 21 Hüllen R⊗R⊗M_{c,R} direkt und füllen S⊗M.
- **Satz B (Punktpreis):** Σ_q dim Z_{p,q} ≤ 2 dim M_{0,p}, ebenso in den anderen Farben.
- **§4:** Bei H2 (b), β = (6, 9, 9), kosten die zwei Hyperebenen je eine Dimension, also O ≤ 14 < 16. Damit sind (Z), (N) und (O) zusammen unerfüllbar.
- **§5:** Für H3b bei β = (9, 8, 6) und (11, 6, 6) gilt O ≤ 16 < 17, einschließlich des Falls α = 0.

Der Prüfer im Ordner `chatgpt-14-3-acht/` lief beim Begleitchat gleich. Er prüft nur konkrete Modelle, nicht die Allgemeinheit.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe jeden Punkt: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich mit Gegenbeispiel). Besonders:
1. **Satz A:**
   - Folgt W⊗M ⊂ U aus der Identität (1)?
   - Ist das Diagonalargument (Abbildung (2)) richtig?
   - Ist die Dimensionszählung zur Direktheit richtig, gerade in Charakteristik 2 (S, W, δ)?
2. **Satz B:** Ist F_p injektiv? Kommt dabei in Farbe 1 wirklich jeder Punkt q nur einmal vor?
3. **Anschluss an deine eigenen Berichte:**
   - Stimmen die übernommenen Eingänge? Das sind s_c = 0 bei u_c ≤ 10, die zwei Hyperebenen an P und Q, genau 16 Ω bei H2 (b) und 17 bei H3b, und die Injektivität von α (`opus-14-3-acht` §3).
   - Ist O hier dieselbe Größe wie deine Bilanz (O)?
4. **§4:** Stimmt die Dimension 2d_P − 1 des Raums (4)?
5. **§5:** Stimmen (6) und (7) und die Folgerung x = y = 0 in beiden Zeilen?

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte, keine ausgeführten Beweise. Insbesondere: Auf welche übrigen Zweige von 14.3 (H2 (b) {7, 8, 9} und {7, 7, 10}, H3a, H4, H5, H6) und auf welche anderen θ = 1-Profile (13.3, 15.3) greifen die Sätze A und B wohl unmittelbar?

## Lieferung

- Genau eine Datei `erkundung/char2-allgemein/opus-gegenlesung-dot-143.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-gegenlesung-dot-143` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Keine Fremdmodelle.
