Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: K₃ mit drei Blättern

Ergebnis als neue Datei `chatgpt-a9-k3-drei-blaetter.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-einer-signaturen.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Im Tripel (6,3,1) sind K₄ (SE9) und K₄−e mit Blatt an C (BC1/BC2) ausgeschlossen. In K₂ (3+2), K₃ (2+1+0) und K₄−e mit Blatt an A schließen deine KK1–KK8 (von Opus gegengelesen) und ES1–ES6 (Gegenlesung läuft) alle Häufigkeitstypen aus. Als letzte Außenform aus SE1 bleibt K₃ mit Blättern 1+1+1: drei Dreiecksknoten A, B, C vom Grad drei, je ein Blatt. Generisch fällt sie nicht (`claudecode-a9-se9-system.md`: dim N = 3, wenn k_X an allen drei Knoten in Blattrichtung zeigt).

## Ein Ziel

**Entscheide, ob K₃ mit drei Blättern mit den vorhandenen Werkzeugen entfällt.** Gemeint sind TK3, TK5′, BC1, die Teilkollisionsfilter TC1–TC4, der Büschelfilter KK1/KK2, die gemeinsame Defektauswertung KK3 und die u-Kernsperre ES2.

1. **Reduktion.** Welche Wurzelmengen r_A, r_B, r_C, Blattparameter und Häufigkeitssignaturen lassen TK3, TK5′, TC1–TC4 und BC1 hier übrig? Kein Zentrum hat Grad vier; sage, wo die Argumente aus KK und ES, die das voraussetzen, eine Entsprechung brauchen.
2. **Kopplung über k.** Nur für die Reste aus Teilfrage 1: Schließt ein gemeinsamer Defektwert (KK3, ES1) zusammen mit der u-Kernsperre und KK1/KK2? Achte besonders auf das generische Muster k_X ∥ Blattrichtung an allen drei Knoten.

**Abbruchregel:** Bleibt nach Teilfrage 1 mehr als eine Handvoll Typen ohne gemeinsamen Ansatz, liefere den Zwischenstand mit Typliste und fehlendem Satz und beginne Teilfrage 2 nicht. Schließt Teilfrage 2 nicht einheitlich, nenne den genauen Satz, an dem es hängt. Keine Fallarbeit Typ für Typ, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Halte bei jedem tragenden Schritt fest, welche gemeinsame Bedingung verhindert, dass sich lokale Einsparungen addieren, und ob der Schritt die Ausnahmegerade E braucht.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/claude/claudecode-a9-se9-system.md` (§4 und Bilanz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-tau-kollisionen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-einer-signaturen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` (ganz)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-a9-einer-signaturen.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang eine Tabelle: Typ (Wurzelmengen, Signatur), Schluss ja/nein, gebrauchte Bedingung, braucht E ja/nein.
- Stellen markieren, die Charakteristik 2 benutzen.
- Höchstens etwa 5 Seiten.
