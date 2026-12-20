Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer 74er: Faktortest in den 21 vorgegebenen 5D-Fenstern

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Quelle der Eingaben: [matmul-rank-n2m, Commit 69f0751](https://github.com/Justus42/matmul-rank-n2m/tree/69f0751b6d9e7e929c037684f2aa7431e739b126/erkundung/moonshots/3215-binaer). Nur lesend, keine Repo-Änderung.

**Kein 74er gefunden. 8 der 21 Fenster sind exakt ausgeschlossen.** Insbesondere fällt der kleinste Versuch 41 → 40. Exakt ausgeschlossen: 0.7, 2.12, 2.3, 2.5, 2.6, 0.4, 0.3, 0.8. Offen: 2.11, 2.4, 0.2, 0.9, 0.5, 2.8, 2.2, 0.6, 2.7, 2.9, 2.10, 2.1, 0.1. Keine anderen 79er, keine Flips und keine größeren Fenster untersucht.

## Tabelle (nachgerechnet)

Die ID besteht aus Quelle (0 = Lean-Export, 2 = Q11) und der **1-basierten** Zeilennummer in `s?.json.5sol`. Herkunft nennt zusätzlich die eindeutige binäre Normalenmaske des linken Hyperebenenraums. Die Spaltenschnitte sind s0: (4100, 6272), s2: (8192, 29006). Ein Belegungsvektor zählt Produkte nach ihren 31 möglichen linken Richtungen. „Vollständig“ betrifft die neuen Rangbedingungen, nicht automatisch die Faktorrealisierung. „Rest“ zählt lineare Möglichkeiten ohne Faktorisierung oder mit noch nicht nachgerechneter Quotientenprüfung.

| Fenster | Herkunft / Normale | Produkte | Ergebnis | Beleg / genauer Rest |
|---|---|---:|---|---|
| 0.7 | s0 / 21 | 41 → 40 | Ausschluss | 20 vollständig; 18 Dim., 2 Spann |
| 2.11 | s2 / 51 | 43 → 42 | offen | 2001 bis Suchgrenze; keine vollständige Faktorprüfung |
| 2.12 | s2 / 63 | 43 → 42 | Ausschluss | 361 vollständig; 105 Dim., 221 Spann, 35 Quot. |
| 2.3 | s2 / 60 | 43 → 42 | Ausschluss | 109 vollständig; 65 Dim., 42 Spann, 2 Quot. |
| 2.5 | s2 / 10 | 43 → 42 | Ausschluss | 41 vollständig; 23 Dim., 16 Spann, 2 Quot. |
| 2.4 | s2 / 34 | 44 → 43 | offen | 2001 bis Suchgrenze; keine vollständige Faktorprüfung |
| 2.6 | s2 / 42 | 44 → 43 | Ausschluss | 361 vollständig; 105 Dim., 221 Spann, 35 Quot. |
| 0.4 | s0 / 2 | 45 → 44 | Ausschluss | 1 vollständig; 1 Dim. |
| 0.2 | s0 / 8 | 46 → 45 | offen | 0 bis Suchgrenze; keine vollständige Faktorprüfung |
| 0.9 | s0 / 63 | 46 → 45 | offen | 2001 bis Suchgrenze; keine vollständige Faktorprüfung |
| 0.3 | s0 / 12 | 47 → 46 | Ausschluss | 39 vollständig; 30 Dim., 9 Spann |
| 0.5 | s0 / 34 | 47 → 46 | offen | 0 bis Suchgrenze; keine vollständige Faktorprüfung |
| 0.8 | s0 / 3 | 47 → 46 | Ausschluss | 32 vollständig; 17 Dim., 10 Spann, 5 Quot. |
| 2.8 | s2 / 5 | 47 → 46 | offen | 0 bis Suchgrenze; keine vollständige Faktorprüfung |
| 2.2 | s2 / 20 | 48 → 47 | offen | 0 bis Suchgrenze; keine vollständige Faktorprüfung |
| 0.6 | s0 / 42 | 50 → 49 | offen | 0 bis Suchgrenze; keine vollständige Faktorprüfung |
| 2.7 | s2 / 17 | 50 → 49 | offen | 0 bis Suchgrenze; keine vollständige Faktorprüfung |
| 2.9 | s2 / 21 | 50 → 49 | offen | 0 bis Suchgrenze; keine vollständige Faktorprüfung |
| 2.10 | s2 / 3 | 51 → 50 | offen | 3 bis Suchgrenze; keine vollständige Faktorprüfung |
| 2.1 | s2 / 32 | 52 → 51 | offen | 2001 bis Suchgrenze; keine vollständige Faktorprüfung |
| 0.1 | s0 / 16 | 56 → 55 | offen | 2001 bis Suchgrenze; keine vollständige Faktorprüfung |

**Übernommen:** Die Auswahl der 21 Fenster aus den zwei `.5sol`-Dateien. Deren ursprüngliche MILP-Negativmeldungen zu *anderen* Fenstern werden hier weder vorausgesetzt noch nachzertifiziert. **Nachgerechnet:** Die beiden Start-75er erfüllen die vollständige Brent-Identität; die im ZIP ausgewiesenen Fenster sind ihre exakt rekonstruierten Teiltensoren. In den offenen Fällen ist ein nicht ausgeschlossener Belegungsvektor kein Zertifikat für eine Zerlegung. Von den ursprünglichen 21 Beispielvektoren scheitern 19 bereits an den neuen Rang-, Dimensions-, Spann- oder Quotiententests. Die Beispielvektoren zu 0.6 und 0.1 blieben dabei bestehen; keine Faktorrealisierung für sie (Datei `witnesses.json`).

## 1. Neue Rangbedingungen (hergeleitet)

Bei einer hypothetischen Neuzerlegung darf man alle linken Faktoren in das Fenster projizieren: Der Teiltensor bleibt unverändert, die Produktzahl steigt nicht. Für jeden Quotienten des linken Raums benutze ich zusätzlich zu den bisherigen Flach- und Schnitträngen die Koszul-Abbildung
`v ⊗ a ↦ Σ_i M_i(v) ⊗ (e_i ∧ a)`
von rechter Eingabe mal ∧ᵖ in rechte Ausgabe mal ∧ᵖ⁺¹. Hier sind M_i die Matrixschnitte des Quotiententensors. In Dimension k hat ein sichtbares Rang-eins-Produkt in dieser Abbildung genau Rang C(k−1,p) und ein unsichtbares Rang null. Zustimmung über Vorzeichen ist in F₂ nicht nötig: die Keilbasis wird durch Mengen kodiert, Wiederholung einer Richtung ergibt null. Die Rechnung prüft p=1,…,k−2. Das ergibt exakte ganzzahlige Untergrenzen für die Zahl der Produkte, die jeder der Dualteilräume sieht.

`exact.cpp` verzweigt über 31 nichtnegative ganzzahlige Zähler mit fester Gesamtlänge. Es propagiert Untergrenzen für die Teilmengen und komplementäre Obergrenzen. Jeder nicht ausgeschlossene Zählerbereich wird in sämtliche ganzzahligen Einzelwerte zerlegt. Nur bei `complete 1` ist die Suche erschöpft. Eine kürzere Zerlegung könnte für diesen notwendigen Test durch bloße zusätzliche Zählerwerte auf die Ziellänge aufgefüllt werden; diese zusätzlichen Werte sind keine behaupteten echten Produkte.

## 2. Gleichheit erzwingt Faktorräume (hergeleitet)

Wenn in einem Quotienten die Summe der Einzelränge genau den Rang der Summe erreicht, ist die Bildsumme direkt und gleich dem Bild der Summe. Dasselbe gilt transponiert für Zeilenräume. Deshalb muss bei jedem sichtbaren Produkt jeder Bildvektor **seiner** Koszul-Abbildung im Bild der beobachteten Abbildung liegen. Für eine feste linke Richtung ist das eine lineare Bedingung an den rechten Faktor. Transponiert erhält man lineare Bedingungen am Eingabefaktor. Dies gilt auch für gewöhnliche Flachränge. Künstlich aufgefüllte Zähler sind in einer gesättigten sichtbaren Menge nicht möglich: dort ist die Untergrenze bereits gleich dem gebuchten Budget.

Nach Schnitt aller so erhaltenen Räume hat jede linke Richtung u ein erlaubtes Paar V_u, W_u. Drei exakte Ausschlüsse:
1. **Dim.** Selbst eine optimale Rangfaktorisierung der Beiträge je u benötigt höchstens min(Zähler, dim V_u, dim W_u) Plätze. Verletzt dieser reduzierte Deckel eine Ranguntergrenze, ist die angenommene Zerlegung unmöglich.
2. **Spann.** Der Teiltensor muss im linearen Spann von u ⊗ V_u ⊗ W_u liegen. Der Code prüft die Mitgliedschaft mit binärer Gaußelimination. Mitgliedschaft allein reicht nicht, weil die einzelnen Faserränge noch begrenzt werden müssen.
3. **Quot.** Nach einem zusätzlichen Quotienten auf Eingabe- oder Ausgabeseite verschwinden ganze erlaubte Faktorräume. Für jeden einzelnen linken Schnitt ist die Zahl der noch sichtbaren Produkte dann eine obere Grenze für den Matrixrang. Der Prüfer `checkcuts.py` rechnet die konkrete Diskrepanz aus dem Teiltensor nach, ohne die Suche nach dem Quotienten zu wiederholen.

**Nachgerechnet, kleinster Fall 0.7:** 2.515 Suchknoten, genau 20 Zählervektoren für Länge 40. 18 scheitern an Dimensionsdeckeln, zwei am Spann. Beispiel einer anderen Prüfstelle: im 43er 2.3 überstehen zwei Belegungen zunächst die lineare Spannprüfung. Nach Ausgabeschnitten liefern die neu projizierten Matrixschnitte mehr Rang, als die verbliebenen Produkte tragen können. Die konkreten Zahlen stehen in `2.3.verified`.

## 3. Abbruch und Reproduktion

Der Lauf endet bei den 21 vorgegebenen Fenstern. Bei offenen Fällen bedeutet „bis Suchgrenze“, dass noch nicht alle Zählervektoren erfasst sind; „Rest“ bei vollständiger Zählerliste bedeutet, dass die aufgeführten Vektoren nach den im Anhang protokollierten Faktortests nicht alle ausgeschieden sind. Kein Ausschluss beruht allein auf MILP. Das ZIP enthält Quellprogramme, Rohdaten, Suchlogs, geprüfte Quotientenzeugen und die Befehle zum Nachlaufen. Es enthält mangels Treffer keinen 74er.
