Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Kosten der Rang-zwei-Blöcke für Steigung 5

Modell: `claude-fable-5-2` über die Bridge (`ask_claude`, Batch), Denkstufe high, Ausgabe bis 128.000 Tokens. Dateien aus dem Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Antwort als `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md`. Bezahlt; nur nach Freigabe der konkreten Anfrage durch Justus.

## Prompt

Du arbeitest an einem Forschungsprojekt zu unteren Schranken für den Tensorrang R_K(⟨3,2,m⟩) über jedem Körper K. Bekannt ist R_K ≤ 5m (Hopcroft–Kerr). Das Projekt hat 63/13 als Steigung in Lean; das Fernziel ist Steigung 5, also R_K(m) = 5m für alle m ≥ 3. Wegen Subadditivität genügt dafür schon R_K(m) ≥ 5m − o(m) (`chatgpt-wegekarte-steigung-fuenf.md` §4.2). Alle Dateien im Anhang sind ungeprüfte Prosa verschiedener Modelle; nichts darin gilt als gegeben, nenne jede Stelle, auf der du aufbaust.

**Rahmen.** In der gesplitteten Abflachung gilt exakt r = 6m + Δ_A − ℓ, mit ℓ der Zahl der Rang-zwei-Blöcke und Δ_A dem gemeinsamen Rangüberschuss (Wegekarte §1.5, §6.3). Steigung 5 heißt also: Jeder Rang-zwei-Block kostet bis auf o(m) eine Einheit Δ_A, ℓ ≤ m + Δ_A + o(m). Die Wegekarte §6.3 formuliert dafür eine Kappe ℓ ≤ m + cΔ_A und einen gesuchten oberen Rangtest für den Spann zulässiger augmentierter Rang-eins-Spalten.

**Was schon versucht ist** (`versuche/V-C1-kompression-zusammenlegen.md`): Ein linearer Projektortest ist leer, weil er wegen der Bilinearität nur die Summenräume sieht. Ein nichtlinearer Biorthogonalitätsfilter schließt einen Kern über F₅ bei Länge 13 aus und lässt das Hopcroft–Kerr-Verfahren für m = 5 durch. Kompression durch Löschen und Zusammenlegen bringt an Hopcroft–Kerr-Verfahren nie mehr als 5k − 1. Blocktests: `antigravity-ergaenzung.md` (lineare Ergänzung schließt bei Δ_A = 1 nichts aus; höchstens zwei Rang-eins-Blöcke, gleicher Anker unmöglich), `chatgpt-rangschranke-bloecke.md` (Rechteckregel BL5, Lokalisierung BL4, summierbare Zeile BL9; ein lokaler Preis je Block reicht nicht).

**Ein Ziel.** Formuliere einen Kandidatensatz, der mit m und Δ_A skaliert und Steigung 5 oder eine Steigung über 63/13 gäbe, und prüfe, ob er plausibel ist. Gemeint ist eine Aussage vom Typ „ℓ ≤ m + cΔ_A + O(1)“ oder eine gleichwertige Rangungleichung für den zulässigen Spann, nicht eine weitere Ausschlussliste kleiner Fälle.

Zwei Teilfragen:

1. **Kandidat und Prüfstand.** Welche genaue Aussage? Hopcroft–Kerr-Verfahren müssen sie mit Gleichheit erfüllen; die bekannten Gegenzeugen (der F₅-Kern, die Vollrang-Zeugen bei m = 4) müssen sie verletzen oder an einer anderen Bedingung scheitern. Welche nichtlineare Struktur (Biorthogonalität, gemeinsame Korrektur U_tV_u vom Rang Δ, Gram-Form) müsste der Beweis benutzen, damit er nicht an den Summenräumen scheitert?
2. **Beweisskizze oder Hindernis.** Skizziere einen Beweis, mindestens für Δ_A = 0 oder 1 bei beliebigem m. Oder zeige an einer Konfiguration, die alle in den Dateien genannten Bedingungen erfüllt, warum eine solche Kappe aus ihnen allein nicht folgt, und nenne die fehlende Bedingung.

**Abbruchregel.** Schließt Teilfrage 2 nicht in wenigen Schritten, liefere den Kandidaten aus Teilfrage 1 und den genauen Zwischenstand. Keine neuen Zeilen für das bisherige LP, keine Kleinfall-Ausschlüsse, keine numerische Suche. Charakteristik 2 nur markieren, wo sie eingeht.

**Form.** Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Am Anfang ein Urteil in drei Sätzen. Höchstens etwa 10 Seiten. **Beginne mit dem Schreiben der Antwort, bevor du lange nachdenkst, und schreibe einen Zwischenstand, wenn ein Weg nicht schließt.**

## Dateien

- `erkundung/chatgpt-wegekarte-steigung-fuenf.md`
- `versuche/V-C1-kompression-zusammenlegen.md`
- `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-rangschranke-bloecke.md`

Zusammen etwa 212.000 Zeichen.
