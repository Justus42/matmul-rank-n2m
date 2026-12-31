Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): der letzte offene Zweig für die 70 – H6 bei u = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Nach dem Lagebild `erkundung/lage-siebzig.md` ist für R₂(⟨3,2,14⟩) ≥ 70 **nur noch ein Zweig offen**: 14.3, H6 nichtbinär, Tupel (1, 1, 1), π′ = 2, θ = 2, u = 1.

- Rest: ρ′ = 0, n = 1, h = 5, k ∈ {0, 1}, κ₀ ≤ 11, **828 Masken** mit den Mustern (0,3,5) und (1,3,4) (`antigravity-14-3-h6-endrest.md` mit Restregister, gegengelesen #2177).
- Hängestelle: N6Ω und SLOT allein schließen keine Zeile; eine Inaktiv-Untergrenze Σ r_n^in ≥ 9 fehlt, Gegenmodelle A, B, C (`opus-omega-inaktivseite.md` §0).
- Deine x.3-Teile V bis XIV haben den Nachbarzweig u = 0, (0, 1, 1) geschlossen (VIII bis XIII gegengelesen, XIV gegengelesen #2230). Dort war der Fünferkern mit G11, N12, Br13 und S14 tragend.

Andere Zweige der 70 (14.8, u = 0, u = 2) gehören nicht zu diesem Auftrag. Greife sie nicht neu an.

## Ziel

Ein Ziel: **Schließe (1, 1, 1) bei π′ = 2, θ = 2, u = 1.**

Der naheliegende Weg ist die Übertragung deiner x.3-Werkzeuge auf die Lage mit einer Ausgaberelation u = 1, statt eine Inaktiv-Untergrenze allein zu suchen. Die Wahl des Wegs liegt bei dir. Deine Preise vom 31.12. (Kubikpreis KP, JK, Außenquotientenmoment, `erkundung/moonshots/chatgpt-n2m-moonshot-kubikpreis-nacht.md`) und Satz A2/B aus `chatgpt-moonshot-f2-relationsfreiheit.md` (gegengelesen #2229) dürfen helfen.

Findest du einen vollständigen Koeffizientenzeugen, prüfe ihn getrennt an den übrigen H6-Voraussetzungen und melde ihn als Gegenmodell. Das ist ein gleichwertiges Ergebnis.

Eingänge: (IH₁₄), die Eingänge von `antigravity-14-3-h6-endrest.md` und deine x.3-Teile. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle mit einem kleinen Gegenmodell und hör auf.

## Lieferung

- Bericht `chatgpt-f2-h6-u-eins.md` als Datei, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, danach eine Tafel (Satz, Voraussetzungen, Geltungsbereich, Belegart und offene Teile). Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet. Statuswörter setzt nur Justus; „geprüft“ nicht für eigene Rechnungen.
- Wenn es Rechnungen gibt, ein ZIP mit POSIX-`run.sh` (Rückgabecode 0, auch mit PYTHONSAFEPATH, zwei Kerne, höchstens 30 Minuten, gemessene Laufzeit im Bericht), Referenzen als `.txt` und mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung. Keine Kopie von `CLAUDE.md` oder fremden Berichten.
