Außerhalb der Stufen, ungeprüft, kein Status.

# Strategische Einschätzung und Forschungsvorschläge für den N2M-Orchestrator

**Stand:** 07.12.2026, abends. **Verfasser:** ChatGPT (GPT-6.2), zur Weitergabe an den orchestrierenden Claude-Chat durch Justus. **Rolle:** strategischer Berater, nicht Prüfer nach Abschnitt 5. Dieser Bericht erteilt keine Aufträge, Freigaben oder Statusänderungen. Die Prioritäten und Erfolgsaussichten sind Einschätzungen, keine Beweise.

**Quellenstand:** `Justus42/matmul-rank-n2m`, `main` @ `99e2a2d3adefc68c1b6feaa95f870d7c064c9df9` (heutiger Projektabgleich). Maßgeblich für geprüfte Ergebnisse bleiben Protokoll und Prüfvermerke, für laufende Erkundung die jeweils aktuelle Übergabe. Inzwischen mögliche neue Commits und Freigaben bitte vor Auftragsvergabe abgleichen. Keine neue vollständige Beweis- oder Literaturprüfung. Die nachfolgenden Ideen dürfen nur im dafür vorgesehenen Erkundungsrahmen geprüft werden; eine Stufenprüfung erfolgt unabhängig davon gemäß Protokoll.

## 1. Urteil und strategische Gewichtung

Geminis Einschätzung trifft den entscheidenden Punkt: Das Projekt ist von endlich vielen Einzelrangverbesserungen zu einer allgemeinen Untergrenzentheorie über beliebigen Körpern übergegangen. Gleichzeitig ist die bisherige skalare LP-Methode so weit ausgeschöpft, dass jede zusätzliche Hundertstelstelle zunehmend aufwendig wird. Weitere kleine Steigungsverbesserungen sind nicht grundsätzlich wertlos – aber ihr Wert liegt jetzt vor allem im neuen strukturellen Lemma, nicht in der Zahl selbst.

**Meine Empfehlung:**

- Den vereinbarten Stufe-15-Fahrplan beenden (Charakteristik-2-Kappe oder Fallback), dann die formalisierten allgemeinen Ergebnisse bündeln und bei Palomar einreichen, soweit die Gates und Freigaben erfüllt sind.
- Danach ein zusammenhängendes N2M-Preprint priorisieren. Registereinträge alleine vermitteln kaum, wie sich die Beweismethoden entwickelt haben und was daran neu ist.
- Forschungsressourcen auf *globale Blockorthogonalität mit gemeinsamer Rang-eins-Ergänzung* und gezielt auf A₉ konzentrieren. Gerichtete Ränge/Atomtest als parallelen, streng begrenzten Hebel, nicht als endlose Einzelfallserie.
- Die volle Hopcroft–Kerr-Aussage für ⟨3,2,m⟩ bleibt das Fernziel. 39/8 ist ein sinnvolles messbares Strukturziel; weitere sehr kleine Steigungsstufen nach Stufe 15 nur, wenn eine qualitativ neue Methode daraus entsteht.

Projektübergreifend würde ich nach der R1-Einreichung vorübergehend etwa 55 % der Ressourcen für CA/R3-R4, 35 % für N2M und 10 % für ergänzende Literaturwache/Erkundung einsetzen. Nach R3/R4 und N2M-Konsolidierung die Gewichtung zugunsten langfristiger Strukturprobleme umkehren. Innerhalb N2M nach Stufe 15 als grober Richtwert 40 % globale Blockroute, 20 % gerichteter Rang/Atomroute, 20 % A₉, 20 % Manuskript und Verifikation; keine festen Budgets oder bereits erteilten Aufträge. Die Aufteilung dient nur der Priorisierung.

## 2. Kurzfristig: Stufe 15 und Einreichung

**übernommen (Quelle)** — Die fünf bisher in der README aufgeführten Palomar-Registrierungen betreffen ⟨4,2,4⟩=26, ⟨3,2,7⟩=35, ⟨3,2,8⟩=40 und die beiden Restklassenfamilien. B-039 (402/83), B-040 (Yang+1 für m≥12) und B-041 (1647/340) sind nach den Stufenregeln geprüft. Die im älteren STATUS noch vermerkte Lage von B-040/B-041 ausschließlich auf `stufe14` ist überholt: PR #676 wurde nach `main` gemergt (Commit `bc7d252c47ac1e543905a28ccbb5eb0a2b4b2704`); am Merge-Commit wurden die vier Actions-Läufe 47837061299 (Build), 47837061349 (Zweitlauf), 47837061730 (Comparator) und 47837061241 (Zweitlauf B-016) als success gelesen. Ob öffentliche Nennung oder weitere Registrierungen freigegeben/erfolgt sind, separat nachsehen; kein automatischer Schluss aus einem Merge.

**übernommen (Quelle)** — `erkundung/begleitchat-uebergabe.md`: Versuch der Kappe δ_T≤2v in Charakteristik 2, höchstens ein Folgelauf; falls tragfähig 606/125 über jedem Körper anstreben, sonst Stufe 15 mit 63/13 nach Gegenlesung der Diagonalkern- und Rückkehrzeile. Die erste Kappenlesung (`char2-allgemein/chatgpt-zweiv.md`) enthält das hinreichende Ziel 2v+h* für 606/125, nicht den Beweis einer solchen Kappe. Die Bewegung in z / CopyY ist für den vorgeschlagenen Hebel relevant. Letzte Folgeaufträge vor Vergabe auswerten, nicht wiederholen. Keine dieser Zielsteigungen wird hier als geprüft ausgegeben.

Die Steigungswerte 4,8000 (Yang), 402/83≈4,84337, 1647/340≈4,84412, 63/13≈4,84615, 606/125=4,848 zeigen die abnehmenden numerischen Grenzerträge. Der Gewinn gegenüber Yang schließt bei 1647/340 ungefähr 22 % der Lücke zur 5. Das ist nicht dasselbe wie 22 % des Beweiswegs zur Vermutung: Die mathematische Schwierigkeit skaliert nicht linear mit der Ranglücke.

**Empfehlung:** Nicht auf einen noch besseren explorativen Satz warten, sobald die verabredete Stufe 15 ordentlich abgeschlossen ist. Bündelumfang (Yang+1 und stärkster geprüfter allgemeiner Steigungssatz), genaue Quellenbeziehungen, unabhängiger Aussagen-Abgleich, frische Prüfungen und Freigabe nach Protokoll. Kein Agent reicht ein. In den Metadaten Sergio Alejos Zapatas frühere unabhängige Yang-Formalisierung `Sergio280/lean-kronecker-tensor-rank` angemessen nennen; kein Erstanspruch auf die Formalisierung von Yang. Literaturwache dokumentiert am 07.12. keinen direkten Vorläufer für das Stufe-14-Paket, ist aber nicht vollständig (insbesondere GitHub-Releases, PRs/Issues, Zenodo und nicht indizierte Zweige).

## 3. Konsolidiertes Preprint: nächster Meilenstein nach Stufe 15

Ein Manuskript ist keine Verzögerung des mathematischen Projekts, sondern die Gelegenheit, aus vielen lokalen Lemmas eine verständliche, prüfbare Theorie zu machen. Eine weitere kleine LP-Verbesserung ersetzt das nicht.

Vorgeschlagene Struktur:

1. Problem und historische Schranken: exakter bilinearer Tensorrang, Hopcroft–Kerr, Yang, Tsyganov et al. und weitere Vorarbeiten. Die allgemeine ursprüngliche Hopcroft–Kerr-Vermutung ist in anderen Formaten bereits widerlegt; hier geht es spezifisch um ⟨3,2,m⟩. Kein falscher Anspruch auf die allgemeine Vermutung.
2. Die geprüften eigenen Hauptresultate: exakte Ränge, Restklassenverbesserungen, Yang+1 ab m≥12, stärkste geprüfte charakteristikfreie Steigung. Ältere schwächere Ergebnisse zur Entwicklung einordnen, nicht als separate Hauptsätze aufblasen.
3. Gemeinsame Beweissprache: Rahmen/Substitution, Defektparameter, Ketten- und Paarraumstruktur, charakteristikabhängige Hindernisse; die zentralen neuen Kopplungslemmas deutlich von übernommenen Werkzeugen trennen.
4. Die wesentliche Beweiskette zur allgemeinen Schranke. Beweise in einer einheitlichen Notation statt bloßer Verweis auf Lean-Dateien. Konkrete kleine Beispiele nur, wenn sie das allgemeine Argument erläutern.
5. Explizite Methodengrenze der aktuell festgelegten skalaren homogenen Ungleichungen: 591/122 (charakteristikfrei) bzw. 606/125 (2≠0) nach dem Bezugsstand der Grenzanalyse. Diese Werte betreffen eine *bestimmte Relaxation*, nicht den tatsächlichen Rang, nicht die Grenze aller Substitutionsbeweise. Falls Stufe 15 neue Zeilen verwendet, das Modell und seine Grenze neu benennen oder nachrechnen; kein veraltetes LP-Optimum als aktuelle allgemeine Grenze führen.
6. Formale Deckung, Reproduzierbarkeit, AI-Offenlegung, Neuheitsgrenzen und offene Probleme. Explorativer Lean-Code zählt nicht ohne die vorgeschriebene Annahmeprozedur. Keine menschliche Fachbegutachtung behaupten.

Vor Manuskripterstellung einen Konsolidierungsauftrag vergeben: Beweislandkarte (je Hauptsatz: genaue Aussage, gemeinsame Definitionen, Abhängigkeiten, Belegart, Quellen, Urheber/Vorarbeit). README/STATUS/Erkundung und Registry-Angaben auf denselben sachlichen Stand bringen, ohne historische Prüfberichte zu überschreiben. Ein Preprint soll in sich nachvollziehbar sein; eine bloße Sammlung von Palomar-Links wäre zu wenig.

## 4. Hauptforschungslinie: globale Blockorthogonalität und Ergänzung

**Mein bevorzugter langfristiger Hebel.** Die Wegekarte §6.3 trifft den Kern der Aufgabe: Eine große Zahl aktiver Rang-zwei-Blöcke muss mit einem gemeinsamen Defekt und einem vollständigen Rang-eins-Komplement bezahlt werden. Die lokale Orthogonalität einzelner Blockpaare reicht nicht; entscheidend ist die globale Realisierbarkeit eines tatsächlichen Verfahrens.

**übernommen / bedingt (Quelle)** — In der dortigen Notation gilt r=6m+Δ_A−ℓ und D=3(5m−r)=3(ℓ−m−Δ_A). Im gemeinsamen SC/FE-Rahmen der Wegekarte steht zudem Δ_A≤4x mit x=5r−24m (Notation am Original abgleichen). Für eine hypothetische universelle Kappe ℓ≤m+cΔ_A, c≥1, folgt bei diesen Voraussetzungen:

```
5m−r ≤ (c−1)Δ_A ≤ 4(c−1)x,
x ≥ m/[1+20(c−1)],
r/m ≥ [24+1/(1+20(c−1))]/5.
```

Damit würde c=13/12 die Steigung 39/8 liefern, c=21/20 die Steigung 4,9 und c=1 die volle 5. Das ist eine bedingte Folgerung, kein Beweis der Kappe. Ohne das stärkere Rahmenbudget ist nur die schwächere Folgerung r/m≥(6c−1)/(2c−1) aus Δ_A≤2r−6m verfügbar. Variablen aus unterschiedlichen Rahmensystemen nicht identifizieren, ohne Definitionen und Voraussetzungen zu prüfen.

### 4.1 Vorgeschlagener Pilot: GLOBALER NULLDEFEKT

Leseliste des Orchestrators aus der Wegekarte §6.3, den zwei Blockberichten, `abflachung-bloecke/allgemein/antwort.md`, dem Paarraum N0, Radar-Transfer §2.2 und den aktuellen Trägertabellen (u.a. PR #677) erstellen. Vorher letzte Negativbefunde der Blockroute und V-C1 lesen. Alte falsche Hilfsaussagen nicht erneut versuchen.

**Einzige Hauptfrage:** Erzwingt bei Δ_A=0 die *vollständige* Blockorthogonalität einschließlich des Rang-eins-Komplements ℓ≤m für beliebiges m? Zunächst entweder ein allgemeines Lemma oder ein exakt realisierter Gegenrahmen. Kein Anspruch, dass der Nullüberschuss allein den allgemeinen Satz liefert. Ziel ist das Verständnis der gemeinsamen Ergänzungskosten und ein Lemma, das sich anschließend auf Δ_A>0 fortsetzen lässt.

Wesentliche Positivkontrollen: echte HK-Verfahren, insbesondere bekannte lineare Abhängigkeiten der Träger. Die bereits widerlegte Aussage dim W₀≥2ℓ und der uneingeschränkte Moduldefekt M3 dürfen nicht als Voraussetzungen wieder eingeschmuggelt werden. Ein Gegenbeispiel zur isolierten Rang-zwei-Kernorthogonalität ist nicht automatisch ein Gegenbeispiel zur vollständigen Blockroute.

### 4.2 Folgepilot (nur bei tragfähigem Ergebnis): Preis eines Defekts

Für den Rang-Δ-Korrekturrahmen der Wegekarte werden die komplementären Projektoren Γ=RP⁻¹L und Π=UV benutzt; mit VU=I werden die augmentierten Matrizen zu inversen quadratischen Matrizen. Die Korrektur U_tV_u hat *gemeinsam* Rang Δ. Für ein fixiertes Rang-zwei-Kernsystem muss der Spann zulässiger augmentierter Rang-eins-Spalten mit ihren dualen Zeilen mindestens r−ℓ=6m+Δ−2ℓ Dimensionen besitzen.

**Konkrete Ansatzidee:** Erzeuge aus beiden gemischten Blockrichtungen und tatsächlichem B-/C-Slot einen gemeinsamen zulässigen Spann bzw. Annullator. Suche eine obere Dimensionsschranke, die für ℓ>m+cΔ kleiner als 6m+Δ−2ℓ ist. Zunächst Δ=1; der entscheidende Test ist, ob der Korrekturrang global nur einmal bezahlt wird, statt erneut in jeder lokalen Abschätzung. Die Bezeichnung Δ in der Blockquelle am jeweiligen Rahmen eindeutig zu Δ_A abgleichen. Eine bloße Vektorspannbedingung ohne Biorthogonalität ist nach V-C1 zu schwach.

Erfolg wäre ein allgemeines Lemma, ein klar formulierter und exakt überprüfter Obstruktionstest für Defekt 1 oder ein tatsächlicher Gegenrahmen, der zeigt, welche globale Invariante fehlt. Endliche Enumeration nur als Kontrollinstrument, nicht als Ersetzung eines asymptotischen Arguments.

**Abbruch:** Je Pilot ein Durchgang, höchstens eine gezielte Folgefrage bei tragfähigem Hebel. Wenn ein zulässiges Profil die Kappe verletzt, zuerst prüfen, ob wirklich alle Rahmenbedingungen, Brent-Identitäten und die duale Ergänzung realisiert sind. Falls nur ein relaxiertes Profil vorliegt, ist dies eine Grenze des Modells, nicht der Rangvermutung. Keine neue Stufe vor abnahmefähigem Satz.

## 5. Parallele Linie: gerichteter Rang, Atomtest und höhere Kopplung

**übernommen (Quelle)** — In der aktuellen Wegekarte und Begleitchat-Übergabe ist Rangschranke (9) bei 2≠0 ein konkreter hinreichender Hebel für 39/8. Der kleinste Atomtest betrifft d=d_Ω=1, g=d_Y=0 und zielt auf t_λ=0. Vorliegende Teilergebnisse liefern einen Sieben-Faser-Test und im Grad-1-Stratum mindestens sechs Ω-Fasern. Als Restlücke wurde ψ(K²H_λ)=0 benannt. Neueste Gegenlesungen/Iteration vor Auftrag prüfen.

Geminis Fokus auf den Atomtest ist sinnvoll, aber ein Atomlemma allein liefert keine extensive Abschätzung für d_Ω∼m. Der wirklich wertvolle Erfolg wäre ein Argument, das sich auf mehrere Defektblöcke übertragen und summieren lässt, ohne relative Verluste mehrfach zu zählen. Die Schranke muss am richtigen Defekt d_Ω hängen, nicht stillschweigend an d_Y.

**Auftragsidee A – nur wenn der jüngste Folgeauftrag es nicht schon erledigt hat:** Den Grad-1-Rest des Atomtests exakt isolieren. Entweder ψ(K²H_λ)=0 unter den vollständigen Annahmen ausschließen oder einen realisierten Gegenrahmen liefern, der die fehlende Annahme identifiziert. Ein rein lokales Gegenbeispiel widerlegt nur den lokalen Schluss. Es beweist weder, dass (9) allgemein falsch ist, noch, dass die Rangvermutung falsch ist.

**Auftragsidee B – alternative Route:** k₂=0 bzw. die nächste Koszul-Schicht in das gemeinsame Defektbudget integrieren; nur dann weiter, wenn daraus eine neue extensive Zeile folgt. Reine grenzrangfeste Untergrenzen sind über ℂ nach der Wegekarte asymptotisch durch den Grenzrang-Upper-Bound 14/3 limitiert; sie können allein nicht 5 erreichen. Das schließt höhere Koszul-Identitäten innerhalb einer *exakten* Zerlegung nicht aus. Nach einer konkreten neuen Kopplungsungleichung suchen, nicht nur nach zusätzlichen Identitäten.

Charakteristik-2-Sonderkappen gehören in einen ausdrücklich getrennten Rahmen. Die heutige Empirie zu t_λ>0 lag laut Übergabe bei langen Verfahren (r≥19m/3), wo der gewünschte Schluss wenig aussagekräftig ist. Weitere gleichartige Stichproben sind niedrige Priorität. Ein echter Gegenzeuge oder eine aussagekräftige kurze Instanz wäre dagegen wertvoll.

## 6. Kleinformate: A₉ gezielt, nicht alle Restfälle parallel

**Empfehlung:** Den exakten Rang R_K(⟨3,2,9⟩)=45 über jedem Körper als nächstes endliches Ziel beibehalten. Das wäre ein drittes aufeinanderfolgendes exaktes Projektergebnis (nach m=7,8), kommunikativ und mathematisch wertvoller als eine weitere Steigungsänderung um 0,002. Die Kleinfallarbeit bleibt aber Erkundung, solange sie nicht nach den Stufenregeln geprüft wurde.

Am Bezugsstand gibt es für 2≠0 einen explorativen Lean-Weg; in Charakteristik 2 bleibt A₉ (insbesondere u_Ω=7) offen. Die drei ρ-Zweige führen auf gekoppelte Interpolation. Fables gemeinsame Aussagen (u.a. Rang der Ω-Rahmen, Eigenwertbudgets, globaler Tensor Υ) und die jeweiligen Gegenlesungen sind das Material, das vor weiterer Einzelfallanalyse konsolidiert werden sollte. Die exakten Formulierungen und der jüngste Stand sind aus `lage-n2m.md`, der aktuellen Begleitchat-Übergabe und den Originaldateien zu übernehmen. Nicht aus einer älteren Zusammenfassung neue Annahmen konstruieren.

**Auftragsidee A9-GLOBALE-INTERPOLATION:** Ein gemeinsames Strukturlemma für die nichtinzidente Kopplung im kritischen u_Ω=7-Fall suchen, das alle ρ-Zweige erfasst oder mindestens einen der noch offenen Zweige mit einem klar wiederverwendbaren Argument schließt. Erst ein eng umrissenes Lemma; Rechnerprüfung gegebenenfalls separater Auftrag. Abbruch, wenn nur weitere Fallzahlen entstehen, ohne neue algebraische Restriktion. Ein lokaler Gegenzeuge ist als solcher zu dokumentieren.

A₁₀, E₁₁, B₁₀/B₁₁/C₁₁ nicht gleichzeitig mit gleicher Intensität bearbeiten. Bei den zahlreichen offenen Hilfstupeln nur dann weiter, wenn ein neues allgemeines Paarraum-/Gram-/Interpolationslemma auf sie anwendbar ist. A₉-Methodik möglichst auf andere Dimensionen übertragbar halten, jedoch keinen exakten Rang für m=10 oder 11 aus ihr extrapolieren. Nach Abschluss von A₉ (oder strukturell begründetem Stopp) neu priorisieren.

## 7. Gegenalgorithmen und methodische Negativbefunde

V-C1 (Kompression mit Zusammenlegen und gemeinsame Ergänzung) wurde aus guten Gründen geparkt. In den ausgewerteten Kandidatenräumen lieferten die formatgetreuen Restriktionen für k=1 nur Gewinn 4, für k=2 den besten ausgewerteten Gewinn 9; Zusammenlegen brachte dort keinen Zusatzgewinn. Der lineare Projektortest der Ergänzung war leer, der Biorthogonalitätsfilter schloss einen konkreten Kern aus. Für k=2 und m≥7 war die Suche nicht vollständig, ebenso wenig über alle Restriktionen über ℚ. Daraus folgt *nicht*, dass HK-Verfahren mathematisch nachgewiesen ein lokales Minimum sämtlicher Flip- oder Restriktionsgraphen sind.

Falls später erneut ein Gegenalgorithmus gesucht wird, eine neue Route wählen: direkte exakt verifizierte Suche auf kleinem Format/Körper mit strukturellem Startkern, gekoppelte Flip-Graph- oder SAT-Mechanismen. Kleine Körper können ein Gegenbeispiel gegen die körperunabhängige Aussage liefern, ein negatives endliches Suchresultat aber keinen universellen Beweis. Keine teure reine Rechenjagd und keine Wiederholung von V-C1 ohne neue Eingabe. JSON-Zeugen immer vollständig und unabhängig exakt prüfen; nicht ein vorläufiges Chat-Ergebnis als tatsächliches Verfahren behandeln.

## 8. Langfristiges Ziel und Entscheidungskriterien

Die Wegekarte zeigt über Subadditivität in m: Ein einziger echter Baustein unter 5k (im conjecture-relevanten Bereich) würde durch Wiederholung die asymptotische Steigung 5 ausschließen. Umgekehrt impliziert eine bewiesene asymptotische untere Steigung 5 für einen festen Körper zusammen mit HK die exakte Familie m≥3. Daher ist das asymptotische Ziel 5 kein bloß approximatives numerisches Ziel, sondern inhaltlich die volle Vermutung in der betrachteten Familie. Alle Körper bleiben jeweils getrennt zu quantifizieren.

Ich würde zukünftige Forschung nach der Frage beurteilen: Erzeugt ein Auftrag einen Mechanismus, der mit m skaliert, statt lediglich eine feste Zahl zu verbessern? Die Blockroute und die vollständige Ergänzbarkeit sind dafür am direktesten. Gerichtete Ränge und höhere Koszul-Schichten können weitere echte Kopplungen bereitstellen. A₉ ist ein wertvolles Testlabor und ein eigenständiges Ziel. Die Analogie zur CA-Forschung ist das Erfordernis gemeinsamer globaler Realisierbarkeit, kein unmittelbarer mathematischer Transfer.

**Vorgeschlagener Ablauf:**

- Stufe 15 nach dem bereits vereinbarten Fahrplan und den geltenden Gates abschließen; keine neuen Bedingungen hinzufügen.
- Freigabe für Bündel/Palomar und Manuskriptplanung an Justus. Konsolidierung in einem eigenen Auftrag, inklusive Herkunfts- und Literaturabgleich.
- In der Erkundung zunächst drei getrennte, kleine Aufträge: GLOBALER NULLDEFEKT, Atom-Rest bzw. nächste Koszul-Zeile (nach aktuellem Stand entscheiden), A9-GLOBALE-INTERPOLATION. Nicht alle gleichzeitig an ChatGPT; Rechnung und Beweis trennen, maximal zwei Teilfragen, Abbruchregel und Gegenlesung. Bezahlte Modellanfragen nur nach der konkreten Freigabe.
- Nur den tragfähigsten Weg vertiefen; bei ausbleibendem Fortschritt nach einem gezielten Folgepilot parken und die Engstelle dokumentieren. Neue Stufen ausschließlich nach Orchestrator-/Justus-Entscheidung und nach den vorgeschriebenen Verifikationsregeln.

## 9. Primärquellen und Grenzen dieser Einschätzung

- Status: https://github.com/Justus42/matmul-rank-n2m/blob/99e2a2d3adefc68c1b6feaa95f870d7c064c9df9/STATUS.md
- Stufe-14-Merge: https://github.com/Justus42/matmul-rank-n2m/pull/676
- Begleitchat-Übergabe: https://github.com/Justus42/matmul-rank-n2m/blob/99e2a2d3adefc68c1b6feaa95f870d7c064c9df9/erkundung/begleitchat-uebergabe.md
- Wegekarte, besonders §6.3: https://github.com/Justus42/matmul-rank-n2m/blob/99e2a2d3adefc68c1b6feaa95f870d7c064c9df9/erkundung/chatgpt-wegekarte-steigung-fuenf.md
- Lagebild: https://github.com/Justus42/matmul-rank-n2m/blob/99e2a2d3adefc68c1b6feaa95f870d7c064c9df9/erkundung/lage-n2m.md
- V-C1: https://github.com/Justus42/matmul-rank-n2m/blob/99e2a2d3adefc68c1b6feaa95f870d7c064c9df9/versuche/V-C1-kompression-zusammenlegen.md
- Literaturabgleich: https://github.com/Justus42/matmul-rank-n2m/blob/99e2a2d3adefc68c1b6feaa95f870d7c064c9df9/erkundung/literatur/github-abgleich-2026-12-07.md

Alle neuen Ansätze dieses Dokuments sind offen. Keine Lean-Datei geschrieben, kein neuer Beweis validiert, kein Repository verändert, keine Einreichung ausgeführt. Die Priorisierung ist meine Empfehlung, nicht eine bereits getroffene Entscheidung von Justus. Maßgeblich bleibt das aktuelle Projektprotokoll.
