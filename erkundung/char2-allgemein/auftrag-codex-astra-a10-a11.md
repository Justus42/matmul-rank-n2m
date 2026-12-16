Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning high): R(⟨3,2,10⟩) ≥ 50 und R(⟨3,2,11⟩) ≥ 55 über jedem Körper

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Lage

Yang + 1 für ⟨3,2,m⟩ (24m + 7 ≤ 5R) liegt über jedem Körper für alle m in Lean vor, **außer m = 10 und m = 11**:
- m ≤ 8: geprüft (B-038);
- m = 9: R = 45 in Lean in der Erkundung (Fall A₉, `erkundung/steigung-150-31/lean/paket-a9-o/bericht-a9-o.md`);
- m ≥ 12: Lean in der Erkundung.

Bei m = 10 und 11 heißt Yang + 1 genau 5m. Die Obergrenzen 50 und 55 gelten über jedem Körper (B-043, R ≤ 5m − ⌊m/16⌋). Auszuschließen ist also eine Zerlegung der Länge 5m − 1, also 49 bzw. 54. Danach stünde **R(⟨3,2,m⟩) = 5m für m = 10 und 11** und Yang + 1 für jedes m.

Nach der Defektreduktion bleiben diese Restprofile (`erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, Tabelle bei Zeile 734):

| m | 2 ≠ 0 | Charakteristik 2 |
|---:|---|---|
| 10 | A₁₀ | A₁₀, B₁₀ |
| 11 | A₁₁, E₁₁ | A₁₁, E₁₁, B₁₁, C₁₁ |

Teilergebnisse, alle nur Prosa:
- **A₁₀:** Ein großer Entscheidungsbaum von ChatGPT (`chatgpt-a10-chart-landkarte.md`) ist bei 2 ≠ 0 zum Teil gegengelesen, ohne Abschluss. Dazu kommen Defektträger, Hilfstensor und neue Werkzeuge, alle im selben Ordner.
- **A₁₁:** Rang-eins-Zweig ausgeschlossen (`claude/chatgpt-a11-operatorstarrheit.md`).
- **E₁₁:** Δ_A ≤ 1 ausgeschlossen.
- **B₁₀, B₁₁:** Δ_A = 2 ausgeschlossen (`chatgpt-b10-b11-deltaA-zwei-gram.md`).

Den Stand je Zweig führt `erkundung/LANDKARTE.md` §3.

## Frage

Lässt sich eine Zerlegung der Länge 49 von ⟨3,2,10⟩ über jedem Körper ausschließen? **Den Weg wählst du selbst.** Die bisherige Fallbaum-Arbeit ist eher Fundgrube als Vorgabe. Ein neuer, kürzerer Zugang ist ausdrücklich erwünscht, auch einer, der die Profilreduktion umgeht. Anregungen:
- Bei ⟨3,3,m⟩ hast du m = 5 und 6 mit Gleichheitsanalyse im höheren Abschluss und gemeinsamer Polynomdarstellung am generischen Punkt geschlossen (`erkundung/codex-astra-333-m5-m6.md`). Fables Rahmen dort ist `erkundung/fable-333-plus-eins.md`. Vielleicht trägt etwas davon hinüber.
- Wie A₉ fiel (Frobenius-Ebene, Diagonalkern), zeigt `erkundung/fable-char2/fable-char2-fallA-antwort.md` mit `restprofile-9-11` §§ um Zeile 120 bis 190. Woran scheitert dasselbe bei A₁₀? Ist das Budget nur um eins zu knapp?
- Rechnungen und Suchen sind erwünscht, etwa über kleinen endlichen Körpern. Ein Modell, das alle notwendigen Bedingungen erfüllt, wäre ebenfalls ein wertvolles Ergebnis.
- Sackgassen stehen unter `versuche/`, z. B. `V-Q1-diagonalkern-rang-drei.md` und `V-M3-moduldefekt.md`.

**Reihenfolge:** zuerst m = 10 über jedem Körper. Trägt dein Weg offensichtlich auf m = 11, nimm m = 11 dazu. Sonst nenne nur, was bei m = 11 anders ist.

Wenn du nicht ganz durchkommst, liefere eine ehrliche Lagekarte:
- Welche Teile fallen, mit welchem Argument?
- Woran hängt der Rest?
- Wie viele weitere Runden schätzt du?

Eine Fortsetzung in weiteren Runden ist vorgesehen.

## Regeln

- Kennzeichne alles als hergeleitet, übernommen, vermutet oder offen.
- Keine Fremdmodelle, keine Subagenten. Rechenblöcke höchstens 30 Minuten.
- Gescheiterte Ansätze kommen nach `versuche/`.
- Fremder Code nach Lizenzregel 11.3 (`PROTOKOLL.md`).

## Form

Bericht `erkundung/char2-allgemein/codex-astra-a10-a11.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Skripte unter `erkundung/char2-allgemein/codex-astra-a10-a11/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
