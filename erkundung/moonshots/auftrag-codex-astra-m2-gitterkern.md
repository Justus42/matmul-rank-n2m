Außerhalb der Stufen, ungeprüft, kein Status.

# M2, Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): Satz-A-Kern aus gekoppelten Quadrikgittern

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15).

## Ausgangslage

Für Fables Satz A gilt bei ausgeglichener Bilanz m = (2ℓ − e)/3 und r = 8m − ℓ; die Steigung liegt genau dann unter 108/17, wenn ℓ/e < 28/5. Reye liefert ℓ = 5e + 3 (bis e = 5 belegt, e = 6 nicht gefunden). Dot hat gezeigt (`erkundung/reye-42m/chatgpt-katalog-45er.md`), dass der Lille-45er und der 51er Satz-A-Kerne auf Quadrikgittern sind und lokale Mehrrelationen haben, die ein einzelner globaler Gewichtsvektor nicht erfasst (lokal D = 16, rk R = 15; global 9 und 8). Sein Bilanzziel: (ℓ, e, m, r) = (38, 7, 23, 146), Steigung ≈ 6,348. Bloßes Aneinanderhängen von Gittern gibt ℓ/e ≥ 6.

## Lies

- `erkundung/reye-42m/chatgpt-katalog-45er.md` mit Anhang (Programme)
- `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md` §§2–6
- `erkundung/reye-42m/codex-astra-reye-127.md` und `erkundung/reye-42m/chatgpt-reye-127-uebergabe.md` (Filter, Barrieren)

## Aufgabe

Baue einen Satz-A-Kern für ⟨4,2,m⟩ mit ℓ/e < 28/5, der lokale Relationen (nicht nur globale Gewichte) nutzt, etwa überlappende Quadrikgitter, die echte Terme gemeinsam tragen. Den Weg wählst du. Ein Fund zählt nur als ausgeschriebenes Verfahren mit null verletzten Brent-Gleichungen, geprüft mit einem eigenen Prüfer, der nur die Datei liest; nenne die Charakteristiken.

## Rahmen

Rechnen in Blöcken zu je höchstens 30 Minuten, höchstens vier. Kein Lean. Gescheiterte Wege und die besten Defekte kommen in einen eigenen Abschnitt.

## Form

Schreibe `erkundung/moonshots/codex-astra-m2-gitterkern.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main`. Titel ohne Urteil und ohne Zahlen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Höchstens fünf Kernaussagen am Anfang, jede markiert. Programme und Dateien unter `erkundung/moonshots/codex-astra-m2-gitterkern/`.
