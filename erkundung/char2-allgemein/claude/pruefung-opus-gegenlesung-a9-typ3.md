Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `opus-gegenlesung-a9-typ3.md` (Pull Request 707)

Gegenlesung von `chatgpt-a9-typ3.md` durch Claude Opus in Claude Code, Auftrag `auftrag-opus-gegenlesung-a9-typ3.md`. Gelesen auf dem Zweig `ccr-9c969852-cik3ip`.

## Nachrechnung

**hergeleitet (Prosa)** — Das Skript aus dem Anhang lief unverändert mit `python3 -I -B`, nur Standardbibliothek. Die Ausgabe stimmt zeilengleich mit der Rohausgabe (13 Zeilen). Die Rechnung ist eine Stichprobe über GF(2⁸) mit festem Seed, keine Klassifikation.

## Ergebnis

**übernommen (Quelle)** —
1. **(T1) bis (T10) und (T14) bis (T23) tragen.** (T7) hat wirklich Grad sieben, für skalares Υ ist (T7) leer.
2. **Korrektur an (T13):** „nicht konkurrent“ setzt mindestens zwei defekte Geraden voraus. Bei genau einer defekten Geraden ist nur P_j ∈ L erzwungen.
3. **Neu:** C₄ hängt nur von der Blockzerlegung ab, nicht von T, N oder Υ. Für zufällige Blocksysteme ist dim C₄ = 8, also ist (T23) eine echte Bedingung.
4. **Fehlender Satz:** Er ist hinreichend, aber nicht leichter als der volle Ausschluss. Opus schlägt eine rein geometrische Fassung vor: Jede Blockzerlegung mit den Rahmenbedingungen aus (T10) und (S1) für zehn gesättigte Dreiecke hat dim C₄ ≥ 7. Das ist lineare Algebra auf der Blockzerlegung und damit endlich prüfbar.

**übernommen (Quelle)** — Die Ausschlüsse aus D §3.2 und §4, auf denen (T8) bis (T10) ruhen, hat Opus nicht nachgeprüft.

## Einordnung

**hergeleitet (Prosa)** — Gegenlesung durch eine andere Modellfamilie als der Autor (ChatGPT): erfüllt. Ein Folgeauftrag läge nahe als Rechnung, nicht als Prosa: dim C₄ über alle zulässigen Blocksysteme, etwa als Suche per Claude Code mit Abbruchregel. Die Lage ist dabei nicht einfach, weil die zulässigen Systeme über einem Funktionenkörper leben und die Stichprobe nur generische Systeme trifft.

**offen** — Ob Blocksysteme mit dim C₄ ≤ 6 existieren, die die übrigen Bedingungen erfüllen.
