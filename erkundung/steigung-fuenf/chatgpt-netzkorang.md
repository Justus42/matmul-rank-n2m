Außerhalb der Stufen, ungeprüft, kein Status.

# Netzkorang: Gegenkern zur behaupteten Singularität bei ℓ = m

**hergeleitet (Prosa)** — Urteil in drei Sätzen: Die Aussage, dass jeder exakte Blockkern mit ℓ = m generischen Netzkorang mindestens eins hat, ist unter den angegebenen Blockgleichungen falsch. Ein unzerlegbarer Kern mit m = ℓ = 3 aus den drei Koordinatenebenen besitzt generischen Netzkorang null, über jedem Körper mit mehr als zwei Elementen und damit auch in geeigneter Charakteristik 2. Die in Teilfrage 1 gesuchte allgemeine Herleitung kann deshalb nicht schließen; gemäß Abbruchregel bearbeite ich Teilfrage 2 nicht.

## 0. Lesebasis und Abgrenzung

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, fixierter Commit [`e92480fd44c9dce02d65aa85607bdeb5607dbd6b`](https://github.com/Justus42/matmul-rank-n2m/commit/e92480fd44c9dce02d65aa85607bdeb5607dbd6b).

Lesebasis an genau diesem Commit:

- `erkundung/steigung-fuenf/auftrag-chatgpt-netzkorang.md`, ganz;
- `CLAUDE.md`;
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`, ganz;
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md`, §§5–6;
- `erkundung/steigung-fuenf/claudecode-netzkorang.md`, Ergebnis, §§1–2.

Die letzten beiden Dateien wurden technisch vollständig abgerufen und abschnittsweise ausgegeben; bei der zweiten erschien versehentlich auch §0 (Lesebasis des Autors), den ich nicht als mathematische Voraussetzung verwende. Keine weiteren Repo-Dateien geöffnet, insbesondere keine der gesperrten Dateien. Eingeblendeter früherer Gesprächskontext zu den Projekten wird nicht als mathematische Grundlage benutzt. Keine experimentelle Rechnung, kein Programm, keine Fremdmodelle, keine Repo-Änderung. Die folgenden linearen Identitäten sind Teil des Prosabeispiels, keine nachträgliche numerische Prüfung.

## 1. Teilfrage 1 — Mechanismus

### 1.1 Ein Gegenkern aus drei Koordinatenebenen

**hergeleitet (Prosa)** — Sei K ein Körper mit einem Element λ ∈ K, das weder null noch −1 ist. Dies ist genau die für das folgende Beispiel benötigte Körperbedingung. Schreibe e₁,e₂,e₃ für die Standardbasis des dreidimensionalen A-Raums und f₁,f₂,f₃ für eine Basis des dreidimensionalen B-Raums. Die beiden Räume werden getrennt bezeichnet, auch wenn beide Dimension drei haben.

Die drei A-Blöcke seien die Koordinateneinbettungen:

- A₁ hat die geordneten Spalten e₂,e₃;
- A₂ hat die geordneten Spalten e₁,e₃;
- A₃ hat die geordneten Spalten e₁,e₂.

Definiere die linearen Abbildungen C₁,C₂,C₃ vom A-Raum in den B-Raum durch ihre Wirkung auf den Basen:

- C₁ vernichtet e₁ und bildet e₂ auf f₃ sowie e₃ auf f₂ ab.
- C₂ vernichtet e₂ und bildet e₁ auf f₃ sowie e₃ auf f₁ ab.
- C₃ vernichtet e₃ und bildet e₁ auf λ f₂ sowie e₂ auf f₁ ab.

Für jeden Index u definiere Bᵤ als die eindeutige Abbildung vom B-Raum nach K², die fᵤ vernichtet und die beiden geordneten Bilder der Spalten von Aᵤ unter Cᵤ auf die geordnete Standardbasis von K² abbildet. Diese Definition ist möglich: Jene beiden Bilder sind von null verschiedene Vielfache der beiden anderen Basisvektoren, also bilden sie zusammen mit fᵤ eine Basis. Insbesondere hat jedes Bᵤ Rang zwei und Kern K fᵤ. Auch jedes Aᵤ und jedes Cᵤ hat Rang zwei.

**hergeleitet (Prosa)** — Die Blockgleichungen folgen ohne Fallrechnung. Für t = u gilt Bᵤ Cᵤ Aᵤ = I₂ nach Definition. Für t ≠ u enthält die Koordinatenebene im Aᵤ die Gerade K eₜ sowie genau eine weitere Koordinatengerade. Cₜ vernichtet die erste und bildet die zweite in K fᵤ ab: Dies ist gerade die Regel, dass das Bild einer nicht vernichteten Koordinatengeraden den jeweils dritten Index trägt. Daher liegt Cₜ(im Aᵤ) in ker Bᵤ und Bᵤ Cₜ Aᵤ = 0. Die Skalierung λ ändert daran nichts.

Somit erfüllt der Gegenkern sämtliche Gleichungen Bᵤ Cₜ Aᵤ = δₜᵤ I₂, mit m = ℓ = 3. Auch die üblichen unmittelbaren Folgerungen, insbesondere die Unabhängigkeit der Cₜ und W₀ ⊂ X, stehen ihm nicht entgegen. Ein vollständiges Multiplikationsverfahren oder ein Konik-Rahmen ist nach der Definition in Begleitdatei §3 keine Voraussetzung für einen exakten Blockkern.

### 1.2 Weshalb die Netzmatrix nicht überall singulär ist

**hergeleitet (Prosa)** — Betrachte den Punkt x₀ = e₁ + e₂ + e₃. Die ersten beiden Netzspalten sind f₃ + f₂ und f₃ + f₁. Sie sind unabhängig und spannen eine Ebene im B-Raum auf. Die Linearform, deren Werte auf f₁,f₂,f₃ jeweils 1,1,−1 sind, vernichtet genau diese Ebene.

Die dritte Netzspalte ist λ f₂ + f₁. Sie liegt nicht in jener Ebene, denn die genannte Linearform hat auf ihr den von null verschiedenen Wert 1 + λ. Also spannen die drei Netzspalten den gesamten B-Raum auf. D(x₀) ist invertierbar.

Das ist eine geometrische Unabhängigkeitsargumentation, keine Determinantenauswertung an einem Datensatz. Insbesondere ist det D(x) nicht das Nullpolynom und D(x) hat auch über K(x₁,x₂,x₃) vollen Rang. Der generische Netzkorang ist null. Am Punkt x₀ gibt es kein von null verschiedenes b mit x₀ bᵀ ∈ X; ebenso wenig gibt es eine nichttriviale polynomiale Lösung b(x) der Netzgleichungen. Denn eine solche wäre auch ein nichttrivialer Linkskernvektor über dem rationalen Funktionenkörper.

**hergeleitet (Prosa)** — Charakteristik 2: Die Konstruktion benutzt keine Division durch zwei und bleibt unverändert gültig, wenn λ ≠ 0,1 ist. Beispielsweise kann man in F₄ ein Element außerhalb von F₂ wählen. In ungerader Charakteristik ist λ = 1 zulässig. Über F₂ selbst liefert diese konkrete Wahlfamilie dagegen keinen Gegenzeugen; daraus folgt keine Aussage über alle exakten F₂-Kerne. Der universelle Satz scheitert mithin sowohl in Charakteristik ungleich 2 als auch in Charakteristik 2, nicht lediglich an einem Wechsel der Charakteristik.

### 1.3 Minimalität, Unzerlegbarkeit und Einordnung des Mechanismus

**hergeleitet (Prosa)** — Die Breite drei ist für einen nichtleeren exakten Blockkern mit m = ℓ die kleinste mögliche Gegenkernbreite. Breite eins erlaubt die Identität I₂ in der Diagonalgleichung nicht. Bei Breite zwei und zwei Kernindizes wäre jedes Bᵤ invertierbar und jedes Cₜ injektiv, sodass die außerdiagonale Gleichung Cₜ Aᵤ = 0 die Injektivität von Aᵤ verletzen würde. Der Kern oben ist außerdem unzerlegbar im Sinn der direkten Summen in getrennten Spaltengruppen: Zwei aktive Gruppen müssten jeweils mindestens Breite zwei haben. Eine inaktive Gruppe ist wegen des vollen Bildspanns der Cₜ (bereits am Punkt x₀) ausgeschlossen. Somit kann auch der Zusatz „unzerlegbar“ die behauptete untere Schranke bei ℓ = m nicht retten.

**übernommen (Quelle)** — Fable §5 erklärt die Singularität auf den Ebenen im Aᵤ und daraus, zusammen mit der Minorenteilbarkeit, die Singularität des ganzen Netzes für ℓ > m. Claude Code berichtet dagegen ν = 1 bei HK4, HK5 und allen dreißig untersuchten Sechserkernen mit ℓ = m; bei HK4 und HK5 auch über ℚ. Der gemeinsame Linkskern aller Cₜ ist bei diesen gemessenen Kernen null. Die Begleitdatei §6 hält die char-2-konforme Spurbedingung fest.

**hergeleitet (Prosa)** — Das Beispiel realisiert genau Fables zweiten Fall, den die Messung bisher nicht getroffen hat: ℓ = m, aber det D(x) nicht identisch null. Die drei Normalen der A-Ebenen sind die Koordinatenformen. Die Ebenenteilbarkeit ist daher mit vollem generischem Rang völlig verträglich. Bei Gleichheit der Grade kann das Produkt der drei Normalen einen von null verschiedenen skalaren Vorfaktor besitzen; der Gegenkern zeigt, dass dieser Vorfaktor aus den Blockgleichungen allein nicht verschwinden muss. Das ist der konkrete Grund, warum die Minorenteilbarkeit an der Schwelle ℓ = m nicht zum gewünschten Schluss führt.

Auch W₀ ⊂ X kann keine universelle Schar liefern: Es gilt im Gegenkern bereits kraft der Blockgleichungen und der Spur-null-Bedingung. Die Adjunkte kann ebenfalls keinen nichttrivialen polynomialen Linkskern des generisch invertierbaren Netzes erzeugen. Das Hindernis betrifft also die behauptete Existenz selbst, nicht nur einen dieser Beweiswege.

Die vermutete Formel ν = c + (ℓ − m), mit c als Anzahl der unzerlegbaren Spaltengruppenbausteine, scheitert in dieser Allgemeinheit am Gegenkern: c = 1, ℓ − m = 0, ν = 0. Dasselbe gilt für die vorgeschlagene untere Schranke ν ≥ 1 + (ℓ − m) für unzerlegbare Kerne, bereits im Gleichheitsfall. Die aus der angegebenen Minorenteilbarkeit folgende Aussage ν ≥ 1 für ℓ > m wird nicht berührt. Über eine stärkere Schranke ausschließlich für ℓ > m sagt der Gegenkern nichts aus.

## 2. Abbruch und genau fehlende Voraussetzung

**offen** — Die verlangte Aussage „Jeder exakte Blockkern mit ℓ = m hat ν ≥ 1“ ist kein noch fehlender Satz unter den vorgegebenen Annahmen, sondern durch §1 ausgeschlossen. Für eine Erklärung der beobachteten HK- und Sechserkernwerte müsste man zuerst eine zusätzliche, strukturelle Voraussetzung H identifizieren, die bei den betrachteten gemessenen Kernen gilt, den Koordinatendreierkern ausschließt und unter der die Gleichheitsfall-Aussage

> Exakter Blockkern mit ℓ = m und Eigenschaft H ⇒ det D(x) identisch null

herleitbar ist. Eine solche Eigenschaft H ist hier nicht identifiziert; insbesondere behaupte ich nicht, dass die Existenz eines Konik-Rahmens sie liefert oder dass sie aus der Unzerlegbarkeit folgt. Der empirische Netzkorang der genannten Kerne bleibt erklärungsbedürftig.

**offen** — Teilfrage 2 wird entsprechend der Abbruchregel nicht begonnen. Es wird weder ein Rahmen für den Gegenkern konstruiert noch dessen Existenz ausgeschlossen; auch zum Kern 24 wird keine neue Schranke behauptet. Der Gegenkern richtet sich ausschließlich gegen die Aussage für alle exakten Blockkerne. K₀ und die Steigung 5 werden dadurch nicht widerlegt.

Eine spätere unabhängige endliche Prüfung, falls der Orchestrator sie verlangt, könnte über F₃ mit λ = 1 und über F₄ mit λ außerhalb F₂ die hier definierten neun Blockabbildungen auf die Blockgleichungen und D(e₁+e₂+e₃) auf Rang drei prüfen. Diese Prüfung ist nur beschrieben und wurde nicht ausgeführt.
