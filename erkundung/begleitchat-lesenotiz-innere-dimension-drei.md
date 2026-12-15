Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: kleinste Dimension 3 (Fable, Gemini-App)

Bezug: `erkundung/fable-innere-dimension-drei.md` (Fable, #1234, Lesestand `2195f7f`), `erkundung/gemini-app-uebertragbarkeit.md` (Gemini-App, Stand des Repos vom 14.12. mittags). Gelesen am 15.12.2026.

## Fable

- **Ergebnis:** Der Schnitt geht über. An die Stelle des Büschelparameters tritt ein Punkt der Ebene, an die Stelle von Y der Raum U = T ⊗ Y mit dim U = 2m. Sternabbildungen, gemeinsamer Kern, Rückkehr und (AS) gelten wörtlich. Die ganze Bruchstelle ist eine neue Zahl, der Zeilendefekt σ_R. Bei kleinster Dimension 2 ist er festgelegt, bei Dimension 3 nur eingeschränkt.
- **Schranken:** Ohne Zusatz folgen R(⟨3,3,m⟩) ≥ 6m + 1 (nur Charakteristik 0 oder groß) und R(⟨n,3,m⟩) ≥ (n+3)m + n − 2 für n ≥ 4. Das ist nicht neu.
- **Neu ist die offene Ungleichung (H):** (n−1)e ≥ h. An 31 Schnitten bekannter Verfahren mit n ≥ 3 ist sie erfüllt, mit Gleichheit genau bei den Verfahren mit den besten Katalogsteigungen. Bei n = 2 ist sie falsch (Pappus). Aus (H) und freier Rückkehr folgte R(⟨3,3,m⟩) ≥ 20m/3, also mehr als Steigung 6.
- **Empfehlung:** Ein kleiner Strang mit harter Abbruchregel. Erst die Literaturwache, dann eine Opus-Gegenlesung von §8 Punkte 3 bis 6, dann ChatGPT zu (H).

## Literaturwache, vom Begleitchat erledigt

Zenodo 24732045 (Stapleton, 01.12.2026) per Abruf der Eintragsseite (Zusammenfassung über das Abrufwerkzeug, die PDF selbst nicht gelesen): Satz A R_K(⟨3,3,m⟩) ≥ 6m + 1 über jedem Körper; Satz B R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2 für n ≥ 4, l ≥ 3, n − 1 ≤ (l−1)m; laut Eintrag in Lean. In Zusammenfassung und Metadaten steht weder σ_R noch eine Ungleichung wie (H), auch keine Steigung über 6. Der Strang entfällt also nicht. Fables n = 3-Herleitung deckt nur Charakteristik 0 oder groß. Der Eintrag beansprucht jeden Körper.

## Gemini-App

- Die Einschätzung stimmt in der Richtung mit Fable überein: Normalform und Kernmaschinerie gehen über, die Werkzeuge von ⟨3,2,m⟩ (Rang-Dichotomie, LP, Hasse) brechen.
- ⟨3,3,m⟩ vor ⟨n,4,m⟩.
- Gemini kennt Fables σ_R nicht. Gemini nennt die Übertragung von Säule 1 „hoch“. Fable zeigt genauer, dass die Buchführung übergeht, aber nicht der Weg über die Schranke hinaus.
- Gemini schlägt einen Piloten bei ⟨3,3,4⟩ vor. Dort liegt laut Fable §7 Peng–Wu (Zenodo 24979807) mit ≥ 26 schon über dem, was der Schnitt gibt. Fables erste Frage (H) ist der bessere Prüfstein.

## Nachgerechnet

Nichts an Fables Herleitungen. Fables Rechnungen liegen als Programme bei (`erkundung/innere-dimension-drei-programme/`), nicht nachgefahren.

## Weiter

Opus-Gegenlesung beauftragt (`erkundung/auftrag-opus-gegenlesung-innere-dimension-drei.md`). Der ChatGPT-Auftrag zu (H) folgt erst nach der Gegenlesung. So hat es Fable vorgeschlagen; Abbruchregel siehe Fable §11.

## Nachtrag 15.12.2026, 14 Uhr: Gegenlesung und (H), Ende des Strangs

- **Opus** (#1237): Fables Punkte 3 bis 6 tragen. Sie sind reine lineare Algebra und brauchen keine Annahme an die Charakteristik.
- **ChatGPT zu (H)** (`erkundung/chatgpt-dimension-drei-h.md`, Lesestand `fe875779…`): Weder ein Beweis noch ein Gegenmodell. Neu ist die Zeilenraumbarriere (Z). Mit ihr und einer Paritätsaussage gilt (H) in jedem Modell mit l ≤ 3, also für m ≤ 2. Außerdem e ≥ 1 charakteristikfrei, wie bei Stapleton. Der erste offene Ort ist m = 3, r = 19. Zwei Auswertungsmodelle dort (Hankel, Gale, über 𝔽₁₀₁) lassen sich nicht zu (E2), (E3) ergänzen. Die direkte Pappus-Hebung um eine dritte Zeile verletzt (H) nicht. Der Begleitchat hat das Prüfprogramm aus §3.3 unverändert ausgeführt, die Ausgabe ist zeichengleich. (Z) und die Tabelle in §2.4 sind nicht nachgerechnet.
- **Abbruchregel aus Fable §11:** Der Lauf zur ersten Frage lieferte weder eine Herleitung noch ein Modell. Der Strang endet damit. (H) steht als offene Zeile im Werkzeugregister. Wiederaufnahme nur auf Entscheidung von Justus.

## Nachtrag 15.12.2026, 14:45 Uhr: Gesamtbericht aus Justus' ChatGPT-Fenster

Justus hat die Frage nach dem Ende des Strangs in einem einzelnen ChatGPT-Chat weiterverfolgt (`erkundung/chatgpt-dimension-drei-gesamtbericht.md`). Teil I ist der bekannte Bericht zu (H). Neu sind:

- **Satz F (unbedingt, über jedem festen endlichen Körper):** R_{𝔽_q}(⟨3,3,m⟩) ≥ ⌈(6 + 3/(8L_q − 11))m⌉ mit L_q = q + 1 + (q³ − 1)(q³ − q)/(q − 1); über 𝔽₂ Steigung 2097/349 ≈ 6,0086, über 𝔽₃ 6 + 1/839. Bauart wie unsere Produktschranke für ⟨n,2,m⟩ über 𝔽_q: endlich viele Richtungen, deren Diagonaloperatoren zusammen null sind, gegen die Rückkehrkette D ⊃ D₁. Nach dem Stand des Begleitchats liegt Wangs Schranke über 𝔽₂ (⌈91m/16⌉) unter 6; Stapletons 6m + 1 hat Steigung 6. Satz F hätte über 𝔽₂ als erste eine Steigung über 6, vorbehaltlich Literaturprüfung.
- **Bedingt, körperuniform:** Steigung 6 + 7/183 bei Δ = 0 (Teil II, Vierpunktschnitt, Lemmata A, B), allgemeiner 6 + 7/(183 + 180b) bei b beweglichen Klassen (Teil III.1).
- **Engpass benannt:** polynomielle Kodimension δ_a (Teil III.2); ein (AS) in jeder Charakteristik (Teil III.4).

Vom Begleitchat nachgerechnet: L₂ = 45, 8L₂ − 11 = 349; L₃ = 316, 3/2517 = 1/839; die Kette (F2), (F3) ⟹ 3m ≤ e + (2L − 3)g ≤ (8L − 11)e; Satz F übertrifft 6m + 1 über 𝔽₂ ab m = 117. Nicht nachgerechnet: Lemma B, (M), Satz C, (P2), die Annullierung durch die L_q Richtungen.

**Stand des Strangs:** Nach der Abbruchregel beendet; Justus' eigene Fortsetzung hat einen Kandidaten für ein echtes Ergebnis geliefert. Gegenlesung von Satz F an Opus beauftragt; ob der Strang wieder aufgenommen wird, entscheidet Justus. Literatur: Peng–Wu und Stapleton als Pflichtlektüre (`erkundung/literatur/dot-literaturwache-2026-12-15.md`).

## Nachtrag 15.12.2026, 15:20: Gegenlesung Satz F

`erkundung/opus-gegenlesung-dimension-drei-satz-f.md` (#1257, Opus): **trägt**, alle fünf Prüfpunkte, ohne Annahme an die Charakteristik. Offen sind nur drei redaktionelle Stellen (g ≥ 0 aus Fable §2.5; „aus (II.1)“ ist ohne Teil II herleitbar; Disjunktheit der beiden Richtungssorten). L₂ = 45 und L₃ = 316 unabhängig nachgezählt. Literaturwache an ChatGPT beauftragt. Der Strang bleibt nach der Abbruchregel beendet; eine Fortsetzung (Brückenfrage) liegt bei Fable.

## Nachtrag 15.12.2026, 15:30: Literaturwache Satz F, Strang geparkt

`erkundung/literatur/chatgpt-literaturwache-satz-f.md` (ChatGPT): In den gelesenen Arbeiten fand sich für ⟨3,3,m⟩ keine Untergrenze mit Steigung über 6. Die nächsten Vergleichswerte sind JáJá–Takche über 𝔽₂ mit 91/16 und Stapleton mit 6m + 1. Für einzelne kleine m sind neuere Schranken stärker, etwa ⟨3,3,3⟩ = 23 über 𝔽₂ (Tomar); das berührt die Steigung nicht.

**Vorbehalt Nazarov 2023** (DOI 10.3103/S0278641923040155): Die Arbeit gibt eine untere Schranke über endlichen Körpern für beliebige Formate. Nach einer frei zugänglichen Zusammenfassung (Bohrium, vom Begleitchat gelesen) gilt sie für 2 ≤ n ≤ s, wird per Dualität verallgemeinert und verbessert die bekannte Schranke für hinreichend großes m bei festen n, s und K. Das ist genau unser Regime. Die Formel selbst hat weder ChatGPT noch der Begleitchat gesehen; die russische Seite und Springer waren nicht frei erreichbar. Zum Vergleich: Die Vorarbeit Alekseev–Nazarov 2019 erreicht bei ⟨2,2,m⟩ Steigung 3 + 3/(K² + 2). Das ist dieselbe Bauart wie Satz F (Grundsteigung plus ein Bruch, der von der Körpergröße abhängt). Ob Nazarovs Grundsteigung bei ⟨3,3,m⟩ unter oder über 6 liegt, ist offen. Vor jeder Außenverwendung von Satz F muss diese Arbeit im Volltext gelesen werden.

**Entscheidung Justus:** Strang geparkt bis zu einer neuen Idee. Die Brückenfrage an Fable läuft weiter; sie betrifft beide Formate.

## Nachtrag 15.12.2026, 15:45: Nazarov gelesen

Justus hat das PDF beschafft, `erkundung/literatur/begleitchat-lesung-nazarov-2023.md`. Nazarovs Schranke hat die Grundsteigung n + s − 1, also 5 bei ⟨3,3,m⟩, und einen Zuschlag, der von K abhängt. Über 𝔽₂ ergibt das 245/44 ≈ 5,57, weniger als 6. **Der Vorbehalt zur Neuheit von Satz F entfällt** (im Rahmen eines einzelnen Literaturdurchgangs). Auch ⟨n,2,m⟩ ist nicht berührt: Dort ist die Steigung (n + 1)(1 + 1/K^n) < n + 2. Der Strang bleibt geparkt.

## Nachtrag 15.12.2026, 16:15: Brückenfrage (Fable)

`erkundung/fable-bruecke-schnitte.md` (#1266, nur Prosa, mit Programmen unter `erkundung/bruecke-programme/`). Fable beschreibt (DS)/(ZW), Lemma B und die Konduktoren von Peng–Wu als Koordinaten eines Objekts: des Zeilenraums Row(ω) der Produktsyzygien eines Schnitts. Die Brückenaussage (BR) b₂ ≤ C·e ergäbe r ≥ (6 + 2/(67 + 72C))m bei ⟨4,2,m⟩ und r ≥ (6 + 7/(15 + 42C))m bei ⟨3,3,m⟩. Sie ist aber in jedem Format gleichwertig zur Steigung selbst. Eine schwächere gemeinsame Zwischenaussage dieser Bauart gibt es also nicht. Neu sind die Zweipunktfassung von Lemma B (7m ≤ 15e − 6υ + 42b₂) und Lemma S über statische Koordinaten. Die Rechnung zeigt b₂ = 0 in allen 44 echten Lagen. Sie trifft aber den Bereich e < m/36 nicht, in dem (BR) etwas sagen würde.

**Einschätzung des Begleitchats:** Das ist ein nützliches Negativergebnis. Die Brücke ist kein Zwischenschritt, sondern das Problem selbst in einer gemeinsamen Sprache. Fables Vorschlag (Opus-Gegenlesung der Zweipunktfassung, dann ein ChatGPT-Beweisversuch mit Kalibrierung an ⟨2,2,m⟩) liegt in §11 des Berichts bereit. Bis zu einer neuen Idee geparkt.

## Nachtrag 15.12.2026, 17:10: Astra auf Fables Brücke

`erkundung/codex-astra-bruecke.md` (#1274, Astra 6.3 medium, nur Prosa). Astra zeigt: Bei ⟨n,2,m⟩ reicht es, die Bewegung auf den Rückkehrrelationen einer einzigen generischen Richtung zu messen (c₁ ≤ g ≤ 2b₂). Zwei aufeinanderfolgende Rückkehren in derselben Richtung schließen sich aus; der Beweis läuft über eine Teilbarkeit von Linearformen und gilt auch in Charakteristik 2. Für ⟨4,2,m⟩ wird (ZW) 2m ≤ 67e + 72b_mov damit zu **2m ≤ 31e + 12b₂**. Statt (BR) b₂ ≤ Ce genügt jetzt b₂ ≤ Ce + δ′m mit δ′ < 1/6, und das ergibt r ≥ (6 + (2 − 12δ′)/(31 + 12C))m. Damit ist Fables Befund relativiert: Es gibt eine Brücke, die auch einen Anteil linear in m zulässt. Bei ⟨2,2,m⟩ leitet Astra die Kalibrierung direkt her, b₂ ≤ r − 3m und r ≥ ⌈7m/2⌉. Die Prüfung an Fables Daten (389 Zustände) zeigt keine Verletzung.

Vom Begleitchat nachgerechnet: Die Kette (6) ist bei gegebenen Eingängen arithmetisch richtig. Aus τ + κ ≤ 6e folgen 5(τ + κ) ≤ 30e und e + 30e = 31e. Mit κ ≤ τ gilt 4τ + 6κ ≤ 5(τ + κ). Die Folgerung r ≥ (6 + (2 − 12δ′)/(31 + 12C))m ergibt sich durch Einsetzen von e = r − 6m. Nicht nachgerechnet sind §2 und §3. Gegenlesung an Opus beauftragt.

## Nachtrag 15.12.2026, 17:40: Gegenlesung Astra-Brücke, Korrektur

`erkundung/opus-gegenlesung-astra-bruecke.md` (#1277, Opus): **§§1–4 tragen**, mit vier Präzisierungen. Der Nachtrag von 17:10 hatte gesagt, die abgeschwächte Brücke relativiere Fables Befund. **Das war falsch.** Aus r ≥ (6 + ε)m folgt b₂ ≤ 2m ≤ (2/ε)e. Jede Fassung „b₂ ≤ Ce + δ′m mit festem δ′ < 1/6“ ist deshalb zur Steigungsaussage ebenso gleichwertig wie (BR). Astras Gewinn ist quantitativ: 2m ≤ 31e + 12b₂ statt (ZW), dazu eine einfachere Größe, die man messen kann. Zur Herkunft: τ + κ ≤ 6e hängt an Yangs Lemmata 10 und 11, die im Projekt niemand gelesen hat. Das ist dieselbe offene Abhängigkeit wie bei (ZW). Der Strang bleibt geparkt.
