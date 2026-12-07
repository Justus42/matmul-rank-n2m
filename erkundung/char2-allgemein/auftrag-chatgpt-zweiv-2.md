Außerhalb der Stufen, ungeprüft, kein Status.

# Folgeauftrag an ChatGPT: Restlücke der Kappe 2v + h* über die Bewegung des Scherwerts

Ergebnis als neue Datei `chatgpt-zweiv-2.md`; Justus legt sie unter `erkundung/char2-allgemein/` ab. Im selben Chat wie `chatgpt-zweiv.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Das ist der letzte Lauf zu dieser Kappe.

## Ein Ziel

**übernommen (Quelle)** — Dein Bericht `chatgpt-zweiv.md`:
- 2v + h* genügt für 606/125 (§2).
- Die Restlücke ist dim 𝒟_K ≤ 2v (§4, „Rest“).
- CopyY (§6) zeigt: Bei festem Scherwert gibt es Brent-lösbare Daten mit δ_T > 2v. Ein Beweis muss also benutzen, dass der Rahmen generisch in z bewegt ist.

**Ziel:** Leite dim 𝒟_K ≤ 2v im generischen Rahmen in Charakteristik 2 her, oder eine andere Zeile, die mit dem GA-LP 606/125 gibt. Benutze dafür ausdrücklich die Bewegung in z. Zwei Teilfragen:

1. **z-Ableitung der Kette:** Was erzwingen die Hasse-Ableitungen in z (oder der Vergleich zweier Scherwerte wie in deinem ZV1) für Elemente von 𝒟_K, deren Bild unter F_K null ist? Warum fällt dieser Kern bei CopyY generisch weg, und lässt sich das zu einer Aussage über beliebige Verfahren verallgemeinern?
2. **Gegenprobe:** Prüfe jede neue Zeile an CopyY bei z = 1. Dort muss sie verletzt oder unanwendbar sein, weil der Rahmen nicht generisch ist. Bei z = 0 und an `AltS` muss sie gelten.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand. Nenne dann den genauen Schritt, der fehlt, und höre auf. Keine weiteren Familien, kein neues LP außer zur Prüfung einer neuen Zeile.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-zweiv.md` (dein Bericht)
- bei Bedarf `erkundung/char2-allgemein/chatgpt-diagonalkern.md` §3 (Hasse-Lift) und `chatgpt-diagonalkern-2.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Höchstens etwa 15 Seiten. Code nur, wenn er eine neue Zeile prüft.
