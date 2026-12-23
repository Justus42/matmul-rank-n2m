Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots zweitem Rahmen und von Profil 14.7

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

Zwei Berichte von Dot, beide unter `erkundung/char2-allgemein/`, mit ihren Programmordnern:
- **F** = `chatgpt-zweiter-rahmen-frobenius.md`;
- **Z** = `chatgpt-14-7-ziel-b.md`.

Eingänge, auf die sie sich stützen: `opus-m14-f2-lage.md`, `chatgpt-gegenlesung-m14-lage.md`, `opus-gegenlesung-typ-3000-4001.md`, `chatgpt-restprofile-9-11.md`, dazu unter `erkundung/a10-a12/`: `opus-binaerer-schritt-m10-12.md` (Lemma F), `fable-beweisarchitektur.md` (Lemma D), `codex-astra-e11-c12-f2.md` und `chatgpt-e11-f2-letzter-datensatz.md` (lokaler E₁₁-Mechanismus).

## Prüfpunkte

1. **F §§1–2:** Frobenius-Schritt (1), 2s′ ≤ m, 4i′ ≤ m und der Satz i′ ≤ j_Ω ≤ max(0, b_Ω − 3), besonders die Induktion in §2.2.
2. **F §4 gegen Z §2.1:** Z zeigt 3c ≤ m für den konstanten Teil H₀. Dann ist ein ganz farbunabhängiges H bei n = 5, m = 14 unmöglich. Trägt das, und ist F §4 damit für 14.7 gegenstandslos?
3. **Z §1:** keine lineare Syzygie des Frobenius-Raums bei ρ ≤ 2 und der Ausschluss der drei gesättigten Hilfstupel.
4. **Z §2.2–2.3:** die Kerne R P₁ und R P₂ ⊕ F T sowie die Schranken für j. Prüfe besonders, dass der übernommene lokale E₁₁-Mechanismus in §2.3 weder R₂(11) = 55 noch die Nichtexistenz von E₁₁ benutzt.
5. **Z §3:** π′ ≥ 2 in der ganzen Klasse n = 5 und die Resttafel R1a, R1b, R1c, R2.

Programme beider Berichte laufen lassen und dort, wo eine Zählung tragend ist, unabhängig nachbauen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-frobenius-ziel-b.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte, keine ausgeführten Beweise.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-frobenius-ziel-b`.
