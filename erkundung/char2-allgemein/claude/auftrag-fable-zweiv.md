Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable in Claude Code: die Kappe δ_T ≤ 2v + h* in Charakteristik 2

Eine Claude-Code-Sitzung mit dem Modell Claude Fable, außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten je Block (CLAUDE.md Regel 15), ihre Zahl ist frei. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/char2-allgemein/claude/fable-zweiv.md`, dazu bei Bedarf Skripte `fable-zweiv-*.py` im selben Ordner. Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Im GA-LP gibt δ_T ≤ 2v + h* über jedem Körper die Steigung 606/125 (`chatgpt-zweiv.md` §2, mit rationalem Dual). In ungerader Charakteristik ist δ_T = 0. Zu zeigen ist die Kappe also nur in Charakteristik 2. Der gemeinsame Prosastand über jedem Körper ist 63/13 (`chatgpt-diagonalkern-2.md`, Rückkehrzeile).

**übernommen (Quelle)** — Zwei ChatGPT-Läufe ohne Abschluss:
- `chatgpt-zweiv.md`: Die Restlücke ist dim 𝒟_K ≤ 2v (§4). Mit CopyY (§6) gibt es bei festem Scherwert z = 1 Brent-lösbare Daten mit δ_T > 2v. Ein Beweis muss also benutzen, dass der Rahmen generisch in z bewegt ist.
- `chatgpt-zweiv-2.md`:
  - Z2-1 beschreibt ker F_K genau.
  - Z2-3 bis Z2-8 sind genaue Hasse-Tests.
  - Bei CopyY verschwindet der tiefe Kern generisch.
  - Bei AltS(1,1) bleibt er auch generisch, mit verschwindender erster Hasse-Ableitung (AS5, AS6). Ein Nullschluss über die Bewegung ist damit ausgeschlossen.
  - Es fehlt eine gemeinsame Rangkopplung zwischen dem Quotienten der Hasse-Restkarte und dem Kokern von F_K, die auch nicht fehlerfreie Tripel erfasst (§5).

## Ziel

Entscheide die Kappe δ_T ≤ 2v + h* im generischen bewegten Rahmen in Charakteristik 2, in eine der beiden Richtungen:

1. **Herleitung:** eine Herleitung von dim 𝒟_K ≤ 2v (Z2-2) oder einer anderen Zeile, die mit dem GA-LP 606/125 gibt. Prüfe eine neue Zeile mit dem LP-Code aus `chatgpt-zweiv.md` Anhang A.
2. **Gegenbeispiel:** eine Familie mit generischem δ_T > 2v + h*. Der Roh-Brent-Test muss lösbar sein, mit dem Polynomkoeffizienten-Code aus `chatgpt-zweiv.md` Anhang B/C. Das Profil muss generisch bestimmt sein, nicht bei festem Scherwert, etwa über die Halbstetigkeit wie bei CopyY oder über einen zweiten Scherwert. Ein solches Gegenbeispiel würde die Linie schließen, auch das ist ein Ergebnis.

Du darfst rechnen, um Vermutungen zu prüfen oder Familien zu durchsuchen. Prüfe jede Aussage an CopyY (z = 1 und generisch) und an AltS(1,1).

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`
- `erkundung/char2-allgemein/chatgpt-zweiv.md` und `chatgpt-zweiv-2.md` (ganz, mit Anhängen)
- `erkundung/char2-allgemein/chatgpt-diagonalkern.md` §1 bis §3 und `chatgpt-diagonalkern-2.md` §1 bis §3
- `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` und `opus-gegenlesung-ret.md`
- bei Bedarf `erkundung/char2-allgemein/antigravity-diagonalkern-messung.md` und die Skripte `antigravity-diagonalkern-*.py`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`, `erkundung/char2-allgemein/openrouter/`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: Kappe hergeleitet, Gegenbeispiel, oder offen mit genau benanntem Schritt.
- Charakteristik-2-Stellen ausdrücklich markieren. Code mit Aufruf `python3 -I -B` und Rohausgabe im Anhang.
