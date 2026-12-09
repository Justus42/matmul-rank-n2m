Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: A₉ bei ρ = 3 mit höchstens sechs Λ-Geraden

Ergebnis als neue Datei `chatgpt-a9-r-hoechstens-sechs.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-zwei-defekte-eine-ausnahme.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- Bei ρ = 3 gilt r ≤ 7 und R ∩ F^Λ = 0 (LR10). Alle Tripel mit r = 7 sind ausgeschlossen: (7,1,2) über SZ5 bis SZ8, (7,3,0) über SZD und GS1 bis GS6, (7,2,1) über deinen Bericht `chatgpt-a9-zwei-defekte-eine-ausnahme.md`; alle drei von Opus bzw. von dir gegengelesen. Bei zwei Ausnahmegeraden gilt r ≤ 5 (SZ8).
- Offen sind die zwanzig Tripel (r, t, e) mit r ≤ 6, t ≥ 1, e ≤ 2.
- **Deine Reichweitenliste** (`chatgpt-a9-zwei-defekte-eine-ausnahme.md` §2): ZA1, ZA2, Hilfssatz, ZA9/ZA10 und GS1 bis GS6 bleiben verfügbar; ZA3 nur, wenn Λ alle H-Blöcke deckt; R → F^{Ω∖Λ} ist injektiv, aber bei t + e ≥ 4 kein Isomorphismus, eine Defekt-Einheitsrelation ist nicht mehr automatisch da.
- **Opus-Gegenlesung dazu** (`opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md` §2): Für r ≤ 6 sind die Unabhängigkeit von k und den w_L und die der Λ-Paarzeilen nicht eigens belegt.
- **Bestandsaufnahme von Claude Code** (`erkundung/bestandsaufnahme-werkzeuge-claudecode.md`, Rang 8 und 9): Restvektor-Schema der Mischrelation (MR3, MR5, MR6 in `chatgpt-a9-mischrelation.md`), bisher an einer gemeinsamen Defektwurzel, hier an der Paarauswertung x = β aus ZA7; Deckungsschranken RE9 und |K| ≥ 6.

## Ein Ziel

**Bringe die Werkzeuge in Stellung für r ≤ 6.** Zwei Teilfragen:

1. **Grundlagen und Einheitsrelationen.** Leite aus LR10 die Unabhängigkeit der Λ-Paarzeilen und der w_L modulo Fk für jedes r ≤ 7 her (kurz). Dann: R ist dreidimensional und injektiv in F^{t+e}. Wann enthält R eine Relation mit genau einem aktiven äußeren Defektkoeffizienten (einer Defekt-Einheitsrelation), und wann eine mit nur defekten äußeren Koeffizienten? Was lässt sich sonst über die Träger der Relationen auf den äußeren Geraden sagen? Ziel ist eine kurze Fallliste nach (t, e).
2. **MR an der Paarauswertung.** Nur wenn Teilfrage 1 schließt: Welche Schritte von MR3, MR5, MR6 benutzen nur die Inzidenz der h_L an einer Stelle, und gelten sie an x = β aus ZA7 für die bei β markierenden Geraden? Wende das Ergebnis auf den kleinsten Teilfall an, der nach Teilfrage 1 eine Defekt-Einheitsrelation hat, und sage, ob er fällt.

**Abbruchregel:** Schließt Teilfrage 1 nicht, höre dort auf und liefere die Fallliste mit dem genau fehlenden Satz. Keine Profil-für-Profil-Arbeit, keine Rechnung; ein endliches System nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-zwei-defekte-eine-ausnahme.md` (Übersicht, §2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` §3
- `erkundung/char2-allgemein/claude/chatgpt-a9-mischrelation.md` (§1.3, §3)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5
- `erkundung/bestandsaufnahme-werkzeuge-claudecode.md` (Tabelle, Rang 8 und 9)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
