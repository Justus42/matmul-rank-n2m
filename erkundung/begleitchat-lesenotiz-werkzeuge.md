Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zur Bestandsaufnahme der Werkzeuge über F₂

## Opus, Pull Request 1922: `bestandsaufnahme-werkzeuge-f2.md` (22.12.2026)

Antwort auf `auftrag-opus-bestandsaufnahme-werkzeuge-f2.md`. Lesestand d5116ff1, also nach K13 und vor F5.

**Inhalt (übernommen).**
- Teil B nennt sechzehn Kandidaten für Übertragungen und Kombinationen (in einer früheren Fassung dieser Notiz und in `stand.yml` irrtümlich zwölf).
- Teil A ist ein Werkzeugblatt für den Fanokern, mit Voraussetzungen und Prüfstand. Es markiert auch gleiche Namen für verschiedene Aussagen.

**Einordnung nach F5.** Dot hat in F5 die Klassen 1 bis 10 geleert. Damit sind die Kandidaten für die Ziele 2 und 3 der Zielliste überholt, falls die Kette trägt. Das betrifft die Ränge 3, 7, 8, 9 und 10. Weiter einschlägig bleiben:
- **Ränge 1 und 2:** der Bausatz aus K13 und die Frage, wo die Kette noch an R(⟨3,2,11⟩) ≥ 55 hängt, also mittelbar an E₁₁.
- **Rang 4:** Koszul-Werkzeuge für Lean E₁₁.
- **Ränge 5 und 6:** π′ = 3, Zweig (0,0,1).
- **Ränge 11 und 12:** Satz U und rahmenfreie Paarzahl für m = 14 und 15.

Rang 2 ist für eine spätere Einreichung wichtig: Er zeigt, an welchen Stellen das Ergebnis über ⟨3,2,13⟩ von der binären Untergrenze für ⟨3,2,11⟩ abhängt.

## Opus, Pull Request 1930: `lage-n2m.md` neu (22.12.2026)

Antwort auf `auftrag-opus-lagebild.md`. Stand 22.12., 15:30, auf `main` bei 2b63c8bf. Inhalt:
- Stand nach m von 7 bis ≥ 20, getrennt nach Körperklassen;
- Steigungen und die Blöcke mit Ersparnis;
- Abhängigkeitskette über F₂ als Graph;
- Nachbarformate, zehn Fronten, allgemeine Regeln.

Der Begleitchat hat es gelesen. Zwei Abweichungen:
- Front 5 führt S18-11 und S18-08 noch als vergeben. Beide sind zurück, das ist in `stand.yml` nachgezogen.
- Die Zeile „F₂ bei m = 19“ in der Kurzfassung meint 93 ≤ R₂ ≤ 94, wie in Tabelle 1.

`LANDKARTE.md` bleibt als Archiv der Stränge. Das aktuelle Lagebild ist `lage-n2m.md`.

## Kandidat (22.12.2026): gemeinsamer Farbfilter nach Sum-Rank-Codes

Hinweis von Dot: Lao, Pham, Ta, Vu, „Block Tensor Rank of Sum-Rank Metric Codes“, arXiv:2606.14205 (Fassung 1 vom 12.06.2026; die von Dot genannte Fassung vom 16.12. ist nicht nachgesehen, ebenso wenig §4).
- Die Arbeit übersetzt Rangbedingungen in Mindestabstände eines Koordinatencodes.
- Idee für m = 14/15: die drei Fano-Farben gemeinsam als gewichteten Code behandeln (Y belastet zwei Farbblöcke, Ω drei). Statt drei getrennter Budgets entstünde ein Filter über alle Linearkombinationen der Projektionen.
- **Einschränkung:** Ihre Schranke gilt für einen blockgebundenen Rang, nicht für unseren Tensorrang. Übertragbar ist nur die Methode. Der Abstandsansatz gehört zur Familie Brockett–Dobkin/JaJa, die bei ⟨3,2,m⟩ über F₂ bisher schwächere Werte gab.
- **Erster Test, wenn m = 14/15 dran ist:** den gemeinsamen Filter auf ein bekanntes Register anwenden (etwa die 111 Zeilen bei π′ = 3) und prüfen, ob er dort etwas von selbst ausschließt.

## Dot: Rangabschälung (Anthropic crypto-notes 211) am E₁₁-Kontrollfall (22.12.2026)

`erkundung/char2-allgemein/chatgpt-rangabschaelung-e11.md` mit Prüfer. Den Prüfer hat der Begleitchat nachgelaufen, die Ausgabe ist gleich. Die Quelle (github.com/anthropics/crypto-notes, Notiz 211) ist nicht nachgesehen.
- **Abschällemma (hergeleitet, unabhängig vom Partitionsrang-Hauptsatz).** Für einen linearen Matrixraum über F₂ mit Maximalrang r gilt: Nach einem Maximalrang-Pivot hat die gemeinsame Restecke Rang ≤ ⌊r/2⌋. Bei r = 2 oder 3 genügt danach eine weitere Zeile oder Spalte. Voraussetzung ist ein Ranglimit für den **ganzen** linearen Raum, nicht nur für Erzeuger oder Punkte.
- **Kontrollfall E₁₁, D mit dim D = 5:** Das Lemma greift nicht, weil mindestens 24 der 31 Elemente vollen Rang 3 haben.
- **Nebenbefund:** Die Rang-≤2-Lage von D liegt in sieben Teilräumen D_G, einem je Fano-Gerade, mit dim D_G ≤ dim D − dim H. Bei Defekt eins sind das höchstens sieben Kandidaten. Das kann künftige Aufzählungen verkleinern.
- **Einsatz:** erst an einem echten gemeinsamen Fehlerkanal bei m = 14, dessen Maximalrang kleiner ist als beide Matrixmaße. Kandidaten liefert `opus-m14-f2-lage.md`.

## Fable, #1965: Ersparnis und Steigung (22.12.2026)

`erkundung/moonshots/claude/fable-ersparnis-und-steigung.md` mit Programmen. Die Programme sind nachgelaufen und gleich; dafür braucht es PYTHONPATH=. und `--big` für die Profile. Nicht gegengelesen.
- Die Ersparnis k eines Verfahrens erfüllt k ≤ n/3 und k ≤ T/2. Dabei ist n die H-Dimension, T die Dimension des Transporterraums im zweiten Rahmen.
- Alle 13 gerechneten Sparblöcke haben T = 2k. Die Blöcke mit drittem Körperelement haben auch n = 3k. Hopcroft–Kerr hat n ≤ 1 und T = 0.
- Ivanovs Indexformel ist zu einer Gleichung umgeordnet: (d+1)Δ = dim 𝒦 − m + κ₁ + κ₂ + κ₃. Seine Untergrenze braucht drei freie Zeilen oder zwei Zeilen mit zwei freien inneren Koordinaten; genau das fehlt (2,2) und (2,3).
- **Negativ und scharf:** Bei (2,3) gibt Ivanovs Technik genau Yangs 24m/5.
- Zählen trägt bis 39/8 bzw. 44/9, und nur unter Zusatzannahmen. Bis 54/11 fehlt ein geometrisches Argument.
- **Vermutet:** Steigung 54/11 bei mindestens drei Körperelementen, 79/16 über F₂.
- **Werkzeug:** die beiden Kennzahlen n und T je Verfahren, berechenbar mit `profile.py`. Als Kandidat für die untere Seite: Eine Schranke für T oder n in Abhängigkeit von k würde direkt eine Steigungsschranke geben.

## Dot: Ω-Relationsbudget im zweiten Rahmen (23.12.2026)

Aus `erkundung/char2-allgemein/chatgpt-zweiter-rahmen-frobenius.md` (nicht gegengelesen). Werkzeug: i′ ≤ max(0, b_Ω − 3), mit b_Ω = |Ω| − rank(B_t : t ∈ Ω).

Grund: Jede auf Ω getragene Ausgaberichtung w ⊗ x mit binär unabhängigem w hat zwei Eigenschaften. Ihr Träger spannt links den ganzen sechsdimensionalen Faktorraum. Und sie erzwingt mindestens vier unabhängige rechte Relationen.

Einsetzbar als Trägertest für jede künftige Aufzählung mit Ω-Ausgabeträgern. Als Bindeglied zu Fables Kennzahlen n und T der Kandidat, um die zweite Kette zu begrenzen.

## Opus, #1984: Steigung 44/9 in Lean (23.12.2026)

`erkundung/char2-allgemein/opus-lean-kopplungspreis.md`, Paket `paket-kopplungspreis`. Alle 21 Jobs in Actions sind grün.
- `lower_bound_slope_44_9_zmod_two`: 44m ≤ 9·R über `ZMod 2` für jedes m; mit +1 für m ≥ 1, über den Null-Defekt-Satz `six_n_le_S`.
- Allgemeiner gilt `binary_slope_length` über jedem Körper mit 2 = 0 für Verfahren mit binären α.
- Nicht formalisiert sind (NS) und (K+). Daran hängen +2 ab m = 20 und die Schranke (B); der nächste Schritt steht in §7.
- Für den F₂-Eintrag müssten `paket-lemma-f` und dieses Paket in den Hauptbaum portiert werden.
