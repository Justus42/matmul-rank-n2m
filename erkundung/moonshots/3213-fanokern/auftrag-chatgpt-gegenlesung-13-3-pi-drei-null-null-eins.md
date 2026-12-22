Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Gegenlesung von Opus' Ausschluss des Zweigs (0,0,1)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, eigene Programme mit `run.sh` als ZIP.

## Gegenstand

`erkundung/moonshots/3213-fanokern/opus-13-3-pi-drei-quotient.md` mit den Programmen unter `opus-13-3-pi-drei-quotient/` (Opus, nicht gegengelesen). Behauptung: Im Profil 13.3 fällt der Zweig π′ = 3, (u, d_Ω, q_Ω) = (0,0,1) über eine Farbbilanz.
- Lemma K gibt β₀ ≥ 5 und β₁, β₂ ≥ 8.
- Der Normalenpreis gibt β_c ≥ 10 in der Kollisionsfarbe mit α ≠ 0.
- Zusammen ergibt das β ≥ 23 > 22.
Eingänge sind D3 §§1–2 und §4.1 in der Fassung von `gegenlesung-13-3-pi-drei-kern.md` §7. Dazu kommt f₁ ≤ 1. Diese Punktdirektheit gilt jetzt ohne die 60 nach `chatgpt-13-3-punktdirektheit.md` (gegengelesen).

## Ziel

Gib ein Urteil, ob der Ausschluss trägt. Prüfe besonders:
- Lemma K (§2): Trägt die Klassenformel je Farbe, und folgen β₀ ≥ 5, β₁, β₂ ≥ 8 ohne die H-Abbildungen?
- §4: Ist das Minimum dim D_c ≥ 11 erschöpfend? Ist α ≠ 0 in einer der beiden Kollisionsfarben gesichert?
- Die Bilanz in §5: Ist jeder Fall abgedeckt, auch Q = R gegenüber Q ≠ R?
- Wo genau geht f₁ ≤ 1 ein?

Lass `run.sh` selbst laufen. Rechne mindestens eine tragende Zahl unabhängig nach.

Form:
- **Teil 1** zuerst und vollständig: Urteil je Prüfpunkt (trägt, trägt mit Korrektur, trägt nicht) und ein Gesamturteil.
- **Teil 2:** höchstens drei vermutete Punkte, keine ausgeführten Beweise.

**Abbruchregel:** höchstens drei Stunden. Bleibt ein Punkt offen, benenne ihn.

## Lieferung

- Bericht `chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage gekennzeichnet als hergeleitet, nachgerechnet oder übernommen.
- Eigene Programme als ZIP mit `run.sh` und Referenzvergleich. `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
