Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Kontraktionsweg in K₄−e mit Blatt an C

Ergebnis als neue Datei `chatgpt-a9-k4e-blatt-c.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-teilkollisionen.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Dein Bericht `chatgpt-a9-teilkollisionen.md` (TC3) lässt in der Außenform K₄−e mit Blatt an C (CD fehlt) nur das Dreieck ABC mit Außenpaaren {v,w}, {u,w}, {u,v} und vier grobe Signaturen (3,4), (3,5), (4,4), (4,5), jeweils mit genau zwei häufigen Werten, also zwei eigenen E-Parametern nach TK3. Deine Gegenlesung `chatgpt-gegenlesung-a9-tk5-strich.md` §2 nennt dafür die Anschlussklasse 4 des Kontraktionswegs (KR3 bis KR5, von Opus gegengelesen) mit den noch zu kontrollierenden Punkten: E-Bildinklusion, Kontraktionsbedingung P_β ∉ U, möglicher Zusatz der Blattkante CZ, Rückhebung. TC1 bis TC4 werden parallel von Opus gegengelesen.

## Ein Ziel

**Entscheide mit dem Kontraktionsweg, ob die Verteilungen von K₄−e mit Blatt an C entfallen.** Zwei Teilfragen:

1. **Bildinklusion und Kontraktion.** Für die beiden eigenen E-Parameter (nach TC3 aus {u, v, w}, der gemiedene Wert fehlt): Gilt pr_E M(β)k ∈ D_{P_β} + pr_E S_β für ein β, und gibt es ein Zentrum X, dessen Kontraktion mit X^[2] P_β von allen übrigen Beiträgen trennt (einschließlich des Blatts Z und der Grad-2-Richtungen an D)? Gehe die Wahlen der Komplemente auf AD, BD, CZ und der Zielparameter einzeln durch, soweit sie für den Schluss zählen.
2. **Rückhebung.** Nur wo Teilfrage 1 trägt: Verschwinden die zurückgehobenen Koeffizienten über pr_E und die Projektion auf geeignete Außenblöcke, so dass M(β)k = 0 gegen ρ = 3 folgt?

**Abbruchregel:** Scheitert der Weg in einer Teilklasse, gib die Klasse als lokales Schema an, nenne den fehlenden Satz und höre bei dieser Klasse auf. Markiere jeden Schritt, der TC3 benutzt. Keine Rechnung, keine Profilarbeit, keine anderen Außenformen.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-k2-restmuster.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-k2-restmuster.md` (Übersicht, §3 bis §6)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-a9-teilkollisionen.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Teilklasse, Ergebnis (entfällt, offen), tragender Schritt oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 5 Seiten.
