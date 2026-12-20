Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Moonshot C₁₂ über F₂, ein einheitlicher Hebel

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält (erkundung/a10-a12/auftrag-opus-moonshot-c12.md); nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`, besonders `V-C12-resttest-direkt.md`, `V-C12-reste-gleichung-mod-d.md` und `V-E11-C12-pfadraeume.md`. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Über F₂ ist C₁₂ = (4,0,1,0,1,4,0) das letzte offene Profil für ⟨3,2,12⟩ (Liste in `erkundung/a10-a12/fable-beweisarchitektur.md` §7). Es ist bisher Fall für Fall bearbeitet worden:
- Astra `codex-astra-e11-c12-f2.md` §§6–7: Zweige (k_H, L) ∈ {(11, 20), (11, 21), (12, 23)};
- dein `opus-c12-resttest.md`;
- Dot `chatgpt-c12-f2-e11-hebel.md`;
- Helium `antigravity-c12-reste.md`: Mehrere Unterzweige fallen, sieben bleiben offen, jeder mit eigener Abbruchstelle (Übersichtstabelle dort).

Neue Werkzeuge seit dem letzten C₁₂-Lauf:
- Fable, Lemma D (`fable-beweisarchitektur.md` §8): u ≥ 3n − k_H = 12 − k_H.
- Fables Beobachtung am Ende von §8: Für n = 4, h* = 0 ist jeder generische rechte Wert ein reiner Tensor, und das Verfahren wird eines für vier Kopien von ⟨3,2,3⟩ mit symmetrischen Stellen. Das wäre ein gemeinsames Modell für E₁₁ und C₁₂; Fable hat daraus keinen Ausschluss gewonnen.
- Astras Nachtrag `codex-astra-e11-u2-luecke.md` (binäre Wahl von M vor der Fallunterscheidung, größerer Produktraumtest). Er ist für E₁₁ gemacht; vielleicht überträgt er sich.

## Frage

Gibt es **ein** Argument, das mehrere oder alle offenen C₁₂-Reste zugleich ausschließt, statt sie einzeln abzuarbeiten?

1. Prüfe, ob Fables Modell (vier Kopien von ⟨3,2,3⟩, symmetrische Stellen) oder Lemma D einen gemeinsamen Hebel gibt.
2. Prüfe, ob sich Astras Nachtrag (binäre Wahl, Produktraumtest) auf die Reste mit u = 2 überträgt.
3. **Kontrolle:** Welche Stelle des Arguments ist F₂-spezifisch? Ein Argument, das C₁₂ auch über F₄ oder F₂(z) ausschlösse, ohne die Fano-Ebene oder Lemma F zu benutzen, ist verdächtig. Benenne die Stelle.

**Abbruchregel:** Trägt nach zwei Ansätzen keiner für mehr als einen Rest, schreibe auf, welche Reste wodurch fallen und wo die übrigen hängen, und höre auf. Auch ein einzelner geschlossener Rest ist ein Ergebnis.

## Lieferung

- Ein Bericht `erkundung/a10-a12/opus-moonshot-c12.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Am Anfang eine Tabelle der sieben Reste aus Heliums Bericht mit Lage vorher und nachher.
- Programme mit `run.sh` und **allen Logdateien** in `erkundung/a10-a12/opus-moonshot-c12/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-moonshot-c12`.
