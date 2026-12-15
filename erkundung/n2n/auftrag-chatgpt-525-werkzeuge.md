Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: ⟨5,2,5⟩ bei Länge 38 mit den Werkzeugen von ⟨4,2,10⟩

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, nur lesen). Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn.

## Lage

- R(⟨5,2,5⟩) ≥ 38 über jedem Körper (Yang + 1, Lean in der Erkundung). Die Obergrenze ist 40 (Hopcroft–Kerr). R ≥ 39 wäre Yang + 2.
- Bei Länge 38 gab es 82 Sternprofile. Die Gruppe Q (25) fällt mit dem Quadrikenschluss, das Dreifachbüschel schließt 10 weitere aus, 47 bleiben. Der Strang wurde geparkt, weil „ein Werkzeug aus der Produktform“ fehlte: Ein abstraktes Modell erfüllt alle Büschelbedingungen in T1 bis T3.
- Bei ⟨4,2,10⟩, Länge 62, gibt es inzwischen genau solche Werkzeuge. Sie haben alle 238 Profile ausgeschlossen. Dazu gehören der Dualspalt (DS) mit der Bilanz Δ + η₁ + η₂ = υ, die Sättigungsargumente, die Punktklassen und konstanten Hüllen, der lineare Kneser-Satz (BLOCK) und die Konduktorkette mit (W2) und (K7). Die Kette steht in `erkundung/n2n/opus-kette-4210-63.md`.

## Lies

- `erkundung/n2n/chatgpt-moonshot-525.md` und `erkundung/n2n/chatgpt-525-r38-sternprofile.md` (Stand bei ⟨5,2,5⟩)
- `erkundung/n2n/opus-kette-4210-63.md` §§0–1 (Überblick über die Glieder G1–G22 und ihre Fundstellen)
- nach Bedarf die Fundstellen der Werkzeuge, vor allem `erkundung/n2n/chatgpt-moonshot-4210.md` §§2–4 und `erkundung/n2n/chatgpt-4210-rest6-kopplung.md` §§2–3

## Ziel (eines)

Übertrage die Produktform-Werkzeuge von ⟨4,2,10⟩ auf ⟨5,2,5⟩ bei Länge 38 und schließe möglichst viele der 47 Profile aus. Stelle dafür zuerst die Normalform und die Bilanz (DS)/(SB) für n = 5, m = 5, r = 38 auf. Teile dann die 47 Profile nach Yang-Schlupf und Dualspalt auf und wende die Werkzeuge an. Achte auf die Stellen, an denen n = 5 statt n = 4 etwas ändert: vier statt drei Ergänzungsrichtungen, eine andere Koszulabbildung, andere Budgets. Prüfe auch, ob das abstrakte Modell in T1 bis T3 an einer Produktform-Bedingung scheitert.

## Abbruchregel

Höchstens zwei Ansätze. Ein Teilausschluss mit klar benanntem Rest ist ein gutes Ergebnis. Keine Rechnersuche nach Verfahren.

## Form

Markdown-Datei `chatgpt-525-werkzeuge.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst mit der Liste der verbleibenden Profile, jeder Absatz markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Reproduzierbares Zählprogramm im Anhang. Am Ende die Stellen, die eine Gegenlesung prüfen sollte. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
