Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): binäre Restprofile m = 10 bis 15 in Lean, dann A₁₀

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-lean-f2-restprofile`.

## Lage

Deine Pakete `paket-lemma-f` und `paket-kubik` (`opus-lean-lemma-f.md`, `opus-lean-m17.md`) geben in Lean für binäre Verfahren in Charakteristik 2: s = w = 0, 6n ≤ dim S bei d = 0, 84 ≤ R bei m = 17, 89 ≤ R bei m = 18, 39m ≤ 8r. Für einen F₂-Eintrag sind die Breiten dazwischen und darunter die Lücken:

- m = 10, 11: R_{F₂} = 50, 55 nur in Prosa (`opus-binaerer-schritt-m10-12.md`, `fable-beweisarchitektur.md` mit Gegenlesung `antigravity-gegenlesung-beweisarchitektur.md`, `codex-astra-a10-f2-aufzaehlung.md`, `chatgpt-e11-f2-letzter-datensatz.md`; Einträge `a10-f2-ausschluss`, `a-profile-straff-f2`, `e11-f2-ausschluss` in `erkundung/stand.yml`).
- m = 12: nur das Profil C₁₂ bleibt; dessen Reste werden getrennt bearbeitet.
- m = 13, 14, 15: Dots Restlisten (`chatgpt-f2-kubik-m12-15.md`): drei, sieben, acht Profile an den kritischen Längen 64, 69, 74.

## Ziel

1. **Restprofil-Sätze in Lean**, ohne `sorry`: Für m = 10 bis 15 und jedes binäre Verfahren in Charakteristik 2 der Länge 5m − 1 (m = 10, 11, 12) bzw. der kritischen Länge (64, 69, 74 bei m = 13, 14, 15) liegt das Profil (g, d, e, h*, n, …) in einer ausdrücklich angegebenen endlichen Liste. Benutze nur, was in deinen Paketen und im Hauptbaum steht (Lemma F, `six_n_le_S`, DIM1/DIM2, Nichtnegativität, Yangs Schranke). Vergleiche die Listen mit Dots Restlisten und mit den Profilnamen der Prosa (A₁₀, A₁₁, E₁₁, A₁₂, C₁₂ …) und nenne jede Abweichung.
2. **Wenn 1 steht: A₁₀ in Lean**, so weit es geht. Ziel ist `50 ≤ tensorRank (ZMod 2) 3 2 10`. Wähle den Weg selbst (Fables straffer Weg über |Ω| ≥ 14, Astras Aufzählung oder etwas Kürzeres mit Lemma F). Wo ein Schritt den exakten Rang einer kleineren Breite braucht, nenne ihn; A₉ steht als B-045 (`rank_three_two_nine_eq_45_all`, Stufe 18) und darf als Voraussetzung eines Satzes erscheinen.

Ändere nichts unter `lean/` und nichts in `paket-lemma-f/` und `paket-kubik/`.

**Abbruchregel:** Höchstens acht Rechenblöcke insgesamt. Schließt Ziel 2 nicht, liefere die Dateien, die ohne `sorry` bauen, benenne das offene Ziel genau (Lean-Aussage und woran es hängt) und lege den Ansatz in `versuche/` ab.

## Lieferung

- Ein neues Lean-Paket `erkundung/char2-allgemein/lean/paket-f2-rest/` mit Modulliste `erkundung/char2-allgemein/lean/paket-f2-rest-module.txt`. In `.github/workflows/erkundung-n2n.yml` darfst du genau einen Matrixeintrag samt Pfaden ergänzen; sonst nichts an Workflows.
- Ein Bericht `erkundung/char2-allgemein/opus-lean-f2-restprofile.md`: Sätze im Wortlaut, die Restlisten als Tabelle, Abgleich mit der Prosa, Achsenliste, Build-Ergebnis. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
