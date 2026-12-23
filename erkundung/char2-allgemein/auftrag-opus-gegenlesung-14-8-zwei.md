Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der 14.8-Berichte zu (2,1,2), (2,1,3) und (1,2,u)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

Zwei Berichte von Dot unter `erkundung/char2-allgemein/`, mit Prüfern in den Ordnern daneben:
- `chatgpt-14-8-u-zwei.md` (UZ): fester Rohsyzygienraum K₁ mit dim K₁ ≤ j(ℒ) + j(U), Sechserraum auch bei beweglichem ξ, Mehrreferenzlift (4), Ausschluss von (2,1,2) und (2,1,3), quadratischer Zweig;
- `chatgpt-14-8-d-eins.md` (DE): K₁ ohne C_Y = S_Y, Y-Bilanz (Y1) mit einer quer liegenden Relation, die nach (Y3) alle sieben Punkte trifft, voller 18er-Ausgabelift (O18), Punktkostentest (P18) mit Maskenkopplung, Ausschluss von (1,2,1), (1,2,2), (1,2,3).

Eingang ist deine Gegenlesung `opus-gegenlesung-14-8-teil.md` (#2016) der ersten drei 14.8-Berichte. Die Prüfer hat der Begleitchat nachlaufen lassen; die Ausgaben sind gleich. Zu prüfen sind die Herleitungen.

## Prüfpunkte

1. **UZ §1:** Definition von K₁ und K₀, die Schranke (1), die Folgerung „immer Sechserraum“ und die Gleichung 5 = c + t − 1 in (2).
2. **UZ §§3–5:** ξ als polynomialer Koeffizientenvektor, Rohfehler als weitere Ausgaberelationen, die Bedingung (4) und der simultane Fano-Label-Lift für (23,1,0).
3. **UZ §6:** das quadratische Modell mit gemeinsamem χ_t und der universelle Produktraumtest.
4. **DE §§1–2:** K₁ ohne C_Y = S_Y, die Bilanz (Y1) aus der Paarzahl-Gegenlesung §3.4 und der Schluss (Y3).
5. **DE §§3–4:** der Y-Zielkerntest (Y_all ∩ τ(E) = τ(B*)) und (O18).
6. **DE §§5–7:** (P18), die Vollständigkeit der Enumeration in §5.2, die Maskenkopplung, und für (1,2,3) der Schluss, dass Y rein ist.

Die Prüfer laufen lassen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten. Trägt ein Schritt nicht, benenne die Lücke genau und sage, welche Tupel dann wieder offen sind.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-14-8-zwei.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte. Nenne dort, welche Werkzeuge für die vier Tupel (2,2,u) am meisten versprechen.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-14-8-zwei`.
