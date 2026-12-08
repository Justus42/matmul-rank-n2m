Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Soll die Route über dim C₄ ≥ 7 bei A₉ als Versuch abgelegt werden?

Ergebnis als neue Datei `chatgpt-c4-ablage.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- `chatgpt-a9-typ3.md` §4 nennt als fehlenden Satz: Im Profil 10 × (1,3) + 1 × (1,4) mit ρ = 3 erzwingen zwei Typ-III-Blöcke außerhalb Q dim C₄ ≥ 7; zusammen mit (T23) folgte die Kappe von eins.
- `opus-gegenlesung-a9-typ3.md` §5 schlägt vor, diesen Satz rein geometrisch zu fassen.
- `claudecode-c4-blocksysteme.md` findet über GF(4) ein Blocksystem mit dim C₄ = 6, das alle reinen Blockbedingungen erfüllt, sich aber nicht zu zehn Ω-Geraden ergänzen lässt (§3). Nach §1.3 erzwingen die vollen Geradendaten dim C₄ ≤ 6 von selbst; die geometrische Fassung ist dann gleich dem vollen Ausschluss.

## Ein Ziel

Eine Empfehlung: **Route über C₄ als Versuch ablegen, ja oder nein.** Zwei Teilfragen:

1. **Trägt der Schluss?** Folgt aus §1.3 und dem Gegenbeispiel wirklich, dass die Route über C₄ keinen eigenen Satz mehr liefert? Achte auf die Fälle mit mehreren defekten Geraden (L4, L8) und auf die offenen Ablesepunkte O1 bis O4 in §1.4.
2. **Gibt es eine Zwischenfassung?** §4 nennt als nicht untersucht eine Fassung mit einem Teil von L6 und L7, etwa „mindestens neun Geraden mit drei markierten Blöcken und unisolventen Normalen“. Ist eine solche Fassung schwächer als das Ziel und doch stark genug für dim C₄ ≥ 7? Ein Ja mit konkreter Formulierung hält die Route offen.

**Abbruchregel:** Kein neuer Beweisversuch für dim C₄ ≥ 7 und keine Rechnungen über eine kleine Kontrolle hinaus. Ist Teilfrage 1 klar mit Ja beantwortet und findest du zu Teilfrage 2 keine Fassung in wenigen Schritten, empfiehl die Ablage und höre auf.

## Lies

- `CLAUDE.md`
- `versuche/V-Z2-kappe-zwei-v.md` als Muster eines Versuchseintrags
- `erkundung/char2-allgemein/claude/claudecode-c4-blocksysteme.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-typ3.md` §4, §5
- `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` §3, §4

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang die Empfehlung in einem Satz, dann die Begründung in höchstens drei Sätzen.
- Bei Empfehlung „ablegen“: am Ende ein fertiger Entwurf für `versuche/V-C4-a9-koeffizientenspann.md` im Format des Musters (Ziel, Idee, Woran es scheiterte, Was man daraus lernt, Nicht abgedeckt, Runde und Datum).
- Höchstens etwa drei Seiten.
