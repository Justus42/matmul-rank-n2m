Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): A₁₀ über F₂, endliche Aufzählung

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, bevor du beginnst.

## Lage

Zwischenziel ist R_F₂(⟨3,2,10⟩) = 50: Über F₂ soll es keinen Algorithmus der Länge 49 geben.

Dafür gibt es zwei Gründe:
- Über F₂ bleibt nur das Profil A₁₀, und dort sind alle Faktoren binär. Diese Starrheit wurde bisher in keinem A₁₀-Zweig benutzt.
- Nach `erkundung/moonshots/3213-fanokern/chatgpt-3213-brent-aussenquotient.md` würde ein Zweig eines binären 64ers für ⟨3,2,13⟩ einen binären 49er für ⟨3,2,10⟩ erzwingen.

Lagebild: `erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md`, §2, §7.3 (Punkt 3) und §9.2 (Auftrag 3). Die Daten von A₁₀ (|Ω| = 11, |Y| = 38, Haushalte, L = 17 und L = 18) stehen in `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §10, und in `erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`. Deine eigene erste Runde liegt in `erkundung/char2-allgemein/codex-astra-a10-a11.md`.

## Frage

Baue einen endlichen Test, der A₁₀ über F₂ ganz oder in großen Teilen ausschließt, und lass ihn laufen.

Die naheliegende Form wäre:
- die binären Linksfaktoren der Ω-Stellen (Rang zwei, 42 Möglichkeiten) und der Y-Stellen (Rang eins, 21 Möglichkeiten) modulo GL₃(F₂) × GL₂(F₂) aufzählen;
- dann je Konfiguration mit einem linearen Test prüfen, ob sie zu einem 49er ergänzbar ist, wie bei den Pappus-Schnitten (`erkundung/moonshots/pappus64-schnitte/`).

Die volle Aufzählung ist vermutlich zu groß. Die Wahl der Invarianten, der Reihenfolge und der Schnitte ist deshalb Teil der Aufgabe. Wenn sich ein anderer endlicher Zugang als besser erweist, nimm ihn.

Wichtig:
- **Positivkontrolle:** Prüfe vorher an einem bekannten Fall, dass der Test einen existierenden Algorithmus findet, zum Beispiel an einem binären 50er für ⟨3,2,10⟩ oder einem kleineren Format. Opus' Flip-Graph-Suche ist genau an einer fehlenden Positivkontrolle gescheitert (Bestandsaufnahme §8.3).
- **Ein Ablauf höchstens 30 Minuten.** Teile die Aufzählung bei Bedarf in Blöcke.

## Lieferung

- Ein Bericht `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md`. Er enthält:
  - die Reduktionen, jede als hergeleitet, nachgerechnet oder übernommen gekennzeichnet;
  - die Zählungen je Schritt;
  - das Ergebnis der Positivkontrolle;
  - eine Tabelle, welche Zweige fallen und welche bleiben.
- Das Programm und seine Ausgabe in `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung/`, mit `run.sh` und `run.log`, nur mit Standardbibliotheken oder npm/pip mit Lockdatei.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `codex-astra-a10-f2-aufzaehlung`.
