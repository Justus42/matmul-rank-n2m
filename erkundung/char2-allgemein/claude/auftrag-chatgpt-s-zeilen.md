Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (S-1): Zeilenfassung T₀(x,u) ∩ T₀(y,u) = 0

Ergebnis als neue Datei `chatgpt-s-zeilen.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Neuer Chat. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Ein zweiter Chat arbeitet gleichzeitig an (HH); lies dessen Ergebnis nicht.

## Lage

**übernommen (Quelle)** — Charakteristik 2, generische erste linke Zeile, erlaubt nach `fable-zweiv-2.md` §2. Die Zeile 2t ≤ N + 2R gäbe im GA-LP 1392/287 über jedem Körper (`fable-zweiv.md` §2, nachgerechnet). Die Reduktion von 2t₀ ≤ N₀ auf diese Zeile ist gegengelesen (`chatgpt-gegenlesung-fable-zweiv.md` §0).

**übernommen (Quelle)** — Nach `fable-zweiv-2.md`:
- §6.1: T₀(x,u) ist Kern eines in der Zeile x linearen Netzes M_x. Keine Kernfamilie hat Grad 0 (K0).
- §6.2: K1 und K2.
- §6.3 (K5): 2t₀ ≤ N₀ folgt aus T₀(x,u) ∩ T₀(y,u) = 0 für zwei generische Zeilen x, y bei festem Scherwert u. Im Büschel längs der Geraden durch x und y heißt das: Der unterste und der oberste Koeffizientenraum der Minimalbasis schneiden sich trivial. Familien vom Bigrad (1,1) gibt es nicht.
- §8 nennt (K5) als hinreichende Fassung, die direkter als S auf die Zeile zielt.

## Ein Ziel

Leite (K5) her, oder zeige an einem Modell, das den rohen Brent-Test erfüllt, warum es scheitert. Zwei Teilfragen:

1. **Grad- und Teilbarkeitsargument:** Ein gemeinsames Z hat f_Z = λ_x λ_y g mit λ_x g, λ_y g ∈ 𝒲(u). Lässt sich der Ausschluss des Bigrads (1,1) auf alle Bigrade (a,b) ausdehnen, etwa durch Induktion über den Grad mit (EV), (N) und der Teilerfremdheit verschiedener Zeilen auf Rang-zwei-Stellen? Arbeite die Stelle heraus, an der die Induktion hängt.
2. **Gegenprobe:** Prüfe jeden Schritt an AltS(1,1) (dort t₀ = 9, N₀ = 36) und an `Tri` (im eigenen Rahmen verletzt, nach Zeilenwechsel t₀ = 0). Ein Schritt, der auch in `Tri` im eigenen Rahmen gälte, kann nicht stimmen.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand mit dem genau fehlenden Satz und höre auf. Kein LP, keine neuen Familien.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/fable-zweiv-2.md` §2, §4, §6, §8
- `erkundung/char2-allgemein/claude/fable-zweiv.md` §1, §3
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-zweiv.md` §0

Nicht öffnen: Dateien `pruefung-*.md`, `chatgpt-s-hh.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Höchstens etwa 10 Seiten. Charakteristik-2-Stellen markieren.
