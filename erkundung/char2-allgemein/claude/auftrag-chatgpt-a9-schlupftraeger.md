Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: der Schlupfträger (3,10) ohne Defektwurzel bei A₉

Ergebnis als neue Datei `chatgpt-a9-schlupftraeger.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-korang-drei.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — aus `chatgpt-a9-korang-drei.md` (ungeprüft):
- Der Schlupfträger (3,10) kommt in 10 der 52 übrigen Spektralprofile vor (Zählung des Begleitchats).
- Ohne Defektwurzel, also e_β = 0 und g_β = M(β)k ≠ 0, gilt: f_β = 0 in (KD9), U′ ⊆ Π_β, Q_β = F·g_β (§1.3, (KD9)).
- Der Träger von g_β liegt auf einer festen Geraden J und hat mindestens drei Punkte (§1.2). Alle defekten Geraden meiden ihn, ihre Fehlerziele liegen auf J. Ein nichtdefekter Fehler kann nur L = J sein (§1.3).
- (KD7): Auf einer defekten Geraden L ist h_L nicht lokalisiert. Seine Komponenten außerhalb L sind (s_L / n_L(P))·(g_β)_P, mit festen Richtungen und festen Skalaren.
- (KD8): Lokalisiert sind mindestens 9 − t und höchstens 10 − t Geraden, t die Zahl der defekten Geraden.
- (KD10): Das Produktbudget hat genau eine Dimension Spiel. (KD11): höchstens drei volle Bildblöcke, und drei liegen kollinear; drei volle Bildblöcke auf J erzeugen einen Fehlervektor mit genau diesen drei Trägerpunkten, also ganz Q_β.
- (KD12): Bildkapazität mit b₁ + 2b₂ = 7.

## Ein Ziel

**Den Teilfall (3,10) mit e_β = 0 ausschließen, oder ihn auf ein explizites kleines Gleichungssystem zurückführen.** Zwei Teilfragen:

1. **Ausschluss.** Führt die Starrheit des Fehlers zu einem Widerspruch? Gemeint ist: ein einziger Fehlervektor g_β mit kollinearem Träger auf J, auf jeder defekten Geraden mit vorgegebenen Skalaren s_L / n_L(P), dazu f_β = 0, das Budget (KD10) mit einer Dimension Spiel, (KD11) und (KD12). Prüfe insbesondere, ob mehrere defekte Geraden mit denselben Richtungen (g_β)_P und verschiedenen Skalaren mit der Blockzerlegung und der kubischen Unisolvenz verträglich sind, und was die Lage von J zu K = supp k erzwingt.
2. **Reduktion, falls Teilfrage 1 nicht schließt.** Schreibe den verbleibenden Fall als explizites Polynomsystem über einem Körper der Charakteristik 2: Liste der Unbekannten (Punkte, Räume G_P, Rahmen der zehn Ω-Geraden, Skalare), Gleichungen, Ungleichungen und Fundstelle jeder Bedingung. Ziel ist ein System, das Claude Code mit Singular oder msolve über GF(2) prüfen kann. Kennzeichne, welche Bedingungen notwendig sind und welche nur vereinfachen. Weggelassene notwendige Bedingungen schwächen das System; zusätzliche, nicht belegte machen ein späteres Zertifikat ungültig.

**Abbruchregel:** Schließt Teilfrage 1, höre auf. Sonst liefere das System aus Teilfrage 2 und höre auf. Keine Rechnung über eine kleine Kontrolle hinaus. Kein (3,9), kein e_β = 1, kein Korang zwei, kein Angriff auf das Referenzprofil oder auf ρ = 3 selbst.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` §1 bis §4
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §0 bis §6
- bei Bedarf `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` §0 und `erkundung/char2-allgemein/claude/claudecode-a9-groebner.md` §1 (Form früherer Systeme)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten; das Gleichungssystem aus Teilfrage 2 darf als Anhang dazukommen.
