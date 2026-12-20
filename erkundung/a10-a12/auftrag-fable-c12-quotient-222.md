Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): C₁₂ über F₂, die Stellen im Träger von U

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält (erkundung/a10-a12/auftrag-fable-c12-quotient-222.md); nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `fable-c12-quotient-222`.

## Lage

Dein Bericht `erkundung/a10-a12/fable-c12-neuer-ansatz.md` (Pull Request 1759, ungegengelesen): In den Resten von C₁₂ mit u = 2 gibt es einen binären Datensatz ohne H (Satz A, §2). Auf den Stellen außerhalb des Trägers von U läuft die straffe Maschine (§3), und Satz C zeigt: Mindestens fünf, mit Dots Punktzerfall sechs der 17 Ω-Stellen liegen im Träger von U. Für diese Stellen versagen (G), (L) und (S) zugleich (§5).

Du hast in §5 zwei Ansatzpunkte genannt:
1. Für jedes ζ ∈ U ist ker ζ ⊇ V_Y; ist ker ζ wieder ein Produkt reiner Teile, greift §3 mit höchstens einer Klassenabhängigkeit.
2. Im Fall e = 0 trägt jedes binäre Element von U auf zwei Geraden durch d (`opus-moonshot-c12.md` §3.4, präzisiert in `chatgpt-c12-lemma-b.md` §3). Der Quotient nach d hat das Format ⟨2,2,12⟩. Über jedem Körper ist R(⟨2,2,m⟩) = ⌈7m/2⌉, also 42 bei m = 12 (Shitov 2026, übernommen aus `erkundung/stufe18/s18-02-literaturwache.md`; im Repo nicht geprüft).

## Frage

Lässt sich einer der beiden Ansatzpunkte zu einem Ausschluss der Stellen im Träger von U ausbauen, sodass Satz C zu einem Widerspruch wird, zumindest für einen der Reste Nr. 3 bis 6 oder für einen der Fälle e = 0, e = 1? Freie Hand beim Weg. Wenn du Shitovs Rang benutzt, kennzeichne ihn als übernommen und nenne die Stelle.

Kontrolle wie zuvor: Benenne die Stelle, an der F₂ gebraucht wird.

Wenn kein Ausschluss gelingt, beschreibe genau, wo jeder Ansatz hängt.

## Lieferung

- Ein Bericht `erkundung/a10-a12/fable-c12-quotient-222.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit `run.sh` und allen Logdateien in `erkundung/a10-a12/fable-c12-quotient-222/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
