Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): Gegenlesung des binären Abschlusses bei m = 17

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `fable-gegenlesung-m17-abschluss`.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md` (Dot, Prüfer unter `chatgpt-m17-f2-abschluss/`, vom Begleitchat nachgelaufen). Behauptet wird R_{F₂}(⟨3,2,17⟩) = 84, über ein einziges Lemma: Die drei Fano-Kubiken F_ij(X) = X_i X_j (X_i + X_j) verschwinden auf den Rang-eins-Stellen, ihre W-Multiplikate liegen wegen W P₃ ⊂ S in S ∩ F^Ω, und sie haben den Rang von ΘΔ(W³). Daraus 3s − w ≤ u_S ≤ g + 2d, was M17a, M17b und M17c zugleich ausschließt. Die Eingänge (Opus' Profilfilter in `opus-m17-defekt.md` mit `opus-m17-defekt/profile_m17.py`, die Rahmenlemmata aus `chatgpt-restprofile-9-11.md`, B-040, B-043) übernimmt Dot.

Das Ergebnis wäre ein neuer exakter Rang über F₂. Das Argument ist auffällig kurz, und Dots eigene drei frühere Berichte zu M17a (`chatgpt-m17a-fano-kanaele.md`, `chatgpt-m17a-normalentraeger.md`, `chatgpt-m17a-rest.md`) haben es nicht gesehen. Deshalb diese Gegenlesung vor jeder Weiterarbeit.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich Gegenbeispiel). Dot nennt selbst drei Prüfpunkte; dazu kommen die übrigen:
1. Die Identität (1) und die gemeinsame Stellenskalierung: Sind die drei Kubikmultiplikatoren auf Ω bis auf einen festen invertierbaren Wechsel und einen nirgends verschwindenden Stellenfaktor die drei Normalkomponenten im bewegten Rahmen? Insbesondere: ist τ an allen Stellen derselbe, und wie hängen bewegte Spalten, Normierung und Normale nach `chatgpt-restprofile-9-11.md` wirklich zusammen?
2. Die Einbettung W P₃ ⊂ S aus den Definitionen von J, H, W und S = J P₁. Stimmen diese Definitionen so in der Quelle, und ist P₃ dort derselbe Raum (Auswertung homogener Kubiken im Chart a₀ = 1)?
3. Der Rang 3s − w der Kubikmultiplikate und die Kette u_S ≤ d + q ≤ g + 2d mit den Quellen.
4. Die Vollständigkeit des übernommenen Profilfilters (nur M17a, M17b, M17c bleiben bei Länge 83 in Charakteristik 2), soweit du sie aus `opus-m17-defekt.md` beurteilen kannst. Benenne, was davon ungeprüft bleibt.
5. **Gegenprobe an echten Verfahren:** Die Ungleichung 3s − w ≤ u_S soll für binäre Faktoren allgemein gelten. Berechne s, w und u_S (im Sinn von `chatgpt-restprofile-9-11.md`) an echten binären Zerlegungen, etwa `erkundung/katalog-export/bausteine/3x2x17-r84-gf2-terms17.json`, `3x2x16-r79-gf2-binaryTerms16.json` und einem binären 65er unter `erkundung/flipgraph-m10/startpunkte-f2/`. Wird sie dort verletzt, ist das Lemma falsch. Wird sie erfüllt, notiere wie knapp.

Benenne, wo F₂ gebraucht wird.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte. Insbesondere: Greift dasselbe Kubik-Lemma bei anderen offenen binären Fragen des Repos (etwa A₁₀ bis A₁₃ über F₂, ⟨3,2,15⟩)? Keine ausgeführten Beweise.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss.md`, Programme mit Ausgaben in `erkundung/char2-allgemein/fable-gegenlesung-m17-abschluss/`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
