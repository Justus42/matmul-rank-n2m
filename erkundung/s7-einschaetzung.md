# S7-09: Einschätzung zur Familie ⟨3,2,m⟩ (Stufe 7)

> **Hinweis vorab.** Das ist die Einschätzung, die `PROTOKOLL.md` Version 0.9, Abschnitt 3, Stufe 7, Absatz „Ergebnis“ verlangt. Sie ist eine Erkundung. Nichts in dieser Datei hat einen Status über **behauptet**, und diese Datei setzt keinen Status. Sie beweist nichts, beginnt keinen Angriff und sucht kein Verfahren. Alle mathematischen Aussagen aus den Berichten der Runden 1 und 2 sind Rechnungen von Subagenten ohne Prüfung nach Abschnitt 5, nach den Statuswörtern höchstens **vermutet**. Nichts davon ist öffentlich als Ergebnis zu bezeichnen. Den Status setzt nur der Orchestrator.

- Auftrag: S7-09, Stufe 7, Runde 3. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-wfvbdf` (Basis `main` bei `0c27c40`).
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 1 bis 3 (Stufe 7 im Wortlaut); `STATUS.md`; `LOG.md`; ganz die Berichte `erkundung/s7-01-uebertragbarkeit.md`, `s7-02-restfall-m12.md`, `s7-03-restfall-m12.md`, `s7-04-gegenprobe.md`, `s7-05-literatur.md`, `s7-06-zaehlung-k2.md`, `s7-07-einordnung-gegenbeispiel.md`, `s7-08-kern-nach-k2.md`; `lit/WACHE.md` letzter Abschnitt (29.11.2026, Beginn von Stufe 7); aus `lean/prosa/s6_327_bauplan.md` die Gliederung; aus `lean/YangBounds/` die Satzköpfe von `K327Defs`, `K327Restfall`, `K327SatzGM`, `K327SatzG`, `K327Operators`, `K327Local`, `K327Kern`, `K327Endsatz` und `YangN3.yang_n3_infinite`; nach Regel 7 `versuche/s4-blind-r4.md` Abschnitte 1, 2.2 und 4 (die einzige Datei dort zum Gleichheitsfall). `archiv/` nicht gelesen.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen. Lesender Abruf eines öffentlichen Repos (dronperminov/FastMatrixMultiplication, MIT) außerhalb des Repos für die Nachrechnung in Abschnitt 8; keine Domain war gesperrt. Kein Lean-Bau.
- Eingeblendet waren der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-upper-3x2x6` und `hk-verfahren-a10`. Benutzt habe ich daraus nichts.

**Kennzeichen:** **[B: …]** die Angabe stammt aus den genannten Berichten; **[L]** aus einem Lean-Satzkopf auf `main` abgelesen; **[R9]** von mir in diesem Auftrag nachgerechnet (Abschnitt 8); **[E]** meine eigene Abwägung.

---

## 1. Empfehlung

**Angriff lohnt.**

Mit drei Einschränkungen, die zur Empfehlung gehören: Der Angriff zielt nur auf die Restklasse m ≡ 2 mod 5, er verbessert dort Yangs Schranke um genau 1, und er schließt für kein m ≥ 12 eine Lücke ganz. Er beginnt mit dem einen Glied, an dem die Berichte auseinandergingen, und er sollte erst weiterlaufen, wenn dieses Glied hält (Abschnitt 6).

- **Zielaussage:** Für jeden Körper K und jedes k ≥ 1 gilt 24k + 11 ≤ R_K(⟨3,2,5k+2⟩). Für m = 12 heißt das 59 ≤ R(⟨3,2,12⟩) ≤ 60 (Abschnitt 5).
- **Erstes neues Glied:** die Dimensionsschranke (★) dim K″ + 3·dim J ≤ 3·dim K′ + dim f_0(N), als reine Aussage der linearen Algebra (Abschnitt 6).
- **Gegenprobe:** ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩, zuerst der Länge 58 für ⟨3,2,12⟩, in einem öffentlichen Katalog widerlegt die Zielaussage. Ein Verfahren oder ein Paar von Unterräumen mit dim K″ + 3·dim J > 3·dim K′ + dim f_0(N) widerlegt das erste Glied (Abschnitt 7).

Begründung in einem Satz [E]: Für den Gleichheitsfall von Yangs Schranke liegt nach den Berichten ein vollständiger, Glied für Glied benannter Weg vor, jedes Stück ist von mindestens zwei Subagenten unabhängig gerechnet, das einzige Stück, über das sie uneins waren, ist eine kurze Zählung, die an allen verfügbaren Daten hält, und der Rest des Wegs ist im Kern schon als Lean-Beweis für m = 7 vorhanden. Was dagegen spricht, steht in Abschnitt 4 und wiegt nicht leicht.

---

## 2. Antworten auf die vier Fragen

### Frage 1: Übertragbarkeit der Aussagen G-01 bis G-32

**Antwort** [B: S7-01 Abschnitt 1, 3]: Von den 32 Aussagen gelten 7 nach ihrem Lean-Wortlaut schon für jedes m und r (G-14, G-15, G-16, G-23 bis G-26), 7 mit kleiner Änderung ohne neue Voraussetzung (G-02, G-04, G-06, G-07, G-08, G-27, G-28), 7 mit geänderten Zahlen unter einer neuen Voraussetzung (G-09, G-17 bis G-22), und 11 hängen an m = 7 und r = 34 (G-01, G-03, G-05, G-10 bis G-13, G-29 bis G-32).

**Über die Zahl der Formen** [B: S7-01 4.1, 4.2]:

- Ohne Voraussetzung: Jedes Verfahren der Länge r für ⟨3,2,m⟩ hat mindestens 6m − r Formen α_t vom Rang 2, gleichwertig Σ_t rk α_t ≥ 6m. S7-01 gibt zwei Wege (aus den übertragbaren Gliedern und über eine Abflachung). S7-05 findet dieselbe Ungleichung für ⟨3,3,3⟩ als „split flattening“ in arXiv:2609.18722 und rechnet den Rang der Abflachung für fünf Formate nach. An 252 Verfahren hält sie [B: S7-04 5.2].
- Unter (FE) und (R1) (K″ ist ein 𝒜-Modul, Θ(J³_0) ⊆ K″, dim K″ = 3m): genau |Y| = 2r − 6m und |Ω| = 6m − r, bei r = 5m also das Profil 4m/m.

**Abwägung** [E]: Die Einteilung stammt von einem Subagenten, ist aber an den Lean-Satzköpfen abgelesen und wird von S7-02, S7-03 und S7-08 an den Stellen, die sie selbst berühren, nicht bestritten. Ich habe nachgesehen, dass G-18 (`satzG_G0_G3`) und G-20 (`operators`) die Voraussetzung `IsW alg w` nur an `satzG_GM` weiterreichen und von dessen Ergebnis den Teil J³_0 ⊆ (w·P_2)³ nicht benutzen, und dass G-21 (`local_contradiction`) aus G-05 nur w ∈ J und w·P_2 ⊆ J entnimmt [L, Zeilen 90 bis 92 und 114, 216, 217 der jeweiligen Dateien]. Das stützt die Einteilung der Gruppe C an der Stelle, an der der Weg für die Familie sie braucht. Die Rangsumme Σ rk α_t ≥ 6m ist durch zwei Herleitungen, eine Literaturstelle für ein anderes Format und Daten gestützt; sie gibt allein aber nur r ≥ 3m [B: S7-07 5.1] und ist deshalb kein Ziel.

### Frage 2: Gleichheitsfall m = 12, Länge 58

**Restfall** [B: S7-01 2.2, S7-02 2, S7-03 1, S7-08 2]: eindeutig (dim Q, rk L, rk H, dim N, Δ, dim Ŝ) = (10, 10, 6, 6, 2, 4), dazu dim J = 12, dim K′ = 22, dim J³_0 = 14. Für m = 5k + 2, r = 24k + 10 allgemein (4k+2, 4k+2, 2k+2, 3k, 2, 3k−2). Vier Subagenten kommen unabhängig darauf, jeder mit eigener Handrechnung und eigenem Programm (S7-01 bis m = 40, S7-02 bis m = 62, S7-03 bis k = 6, S7-08 bis k = 40). Die benutzten Ungleichungen liegen als Lean-Sätze für allgemeines m und r vor (`lemma_B`, `ineq_G`, `lemma_H`, `lemma_I`, `rank_L_le_q`, `finrank_Kbar`) [B: S7-01 2.2, S7-03 1; L für `K327Restfall` nur als Gebrauch dieser Sätze]. Das ist der am besten gestützte Teil.

**Erster Bruch: G-05 (`vector_w`, K-23)** [B: S7-01, S7-02 3.1, S7-03 3.1]: dim Ŝ = 4 statt 1, es gibt kein bis auf einen Faktor eindeutiges w, und f_0(N) = w·P_1 ist falsch (6 gegen 3). Alle drei Berichte, die es ansehen, nennen dieselbe Stelle mit derselben Zahl.

**Ersatz für G-05** [B: S7-02 4.1, S7-03 3.2, S7-08 3]: der Raum V_0 := f_0(Ŝ) (Dimension 4) statt der Geraden K·w. Dann f_0(N) = V_0·P_1, V_0·P_2 ⊆ J, und (KS) in der Form (KS′) folgt aus der Zählung 3·dim N − dim Ŝ = 14 = dim J³_0. Drei Berichte rechnen das unabhängig, zwei prüfen die Identitäten an Zufallsdaten.

**Zweiter Bruch, die einzige Uneinigkeit: G-10 bis G-13 (Gestalt, Fallunterscheidung nach e).** Vom Weg werden aus ihnen nur (KS) und dim K″ = 36 gebraucht. S7-02 4.3 gibt für dim K″ ≤ 36 die Zählung (★); S7-03 4 sah keinen Ersatz und ließ die Aussage als (R36) offen. S7-06 hat beides nachgerechnet und sagt [B: S7-06 0, 4]: (★) folgt Schritt für Schritt, und S7-03 hat im Kern seiner eigenen gleichwertigen Fassung zwei Familien von Vektoren übersehen ((j_1, j_2, 0) und (0, j_1, j_2) für j ∈ J³_0), die genau die fehlende Dimension 22 liefern. An dieser Stelle trägt also S7-02.

**Nach K″** [B: S7-08]: Unter der Annahme dim K″ ≤ 36 geht der Weg bis zum Widerspruch durch: G-17 aus der Annahme, G-18 mit |Y| = 44, |Ω| = 14, G-19 nur abgeschwächt zu (G4′) „zu jedem z ∈ Ω gibt es v ∈ V_0 mit v(z) ≠ 0“, G-20 mit 22 statt 13, G-21 für jedes v ∈ V_0, G-22 mit vertauschten Quantoren (erst z, dann v). G-14 (Koszul) wird nicht mehr gebraucht. S7-02 4.5 bis 4.9 und S7-03 3.3, 3.4 (dort bedingt) kommen zu denselben Zahlen und Ersatzstücken.

**Abwägung** [E]: Für m = 12 und für jedes k ≥ 1 ist der Weg damit Glied für Glied benannt, und jedes Stück ist von mindestens zwei Subagenten gerechnet. Aber kein Subagent hat den ganzen geänderten Weg in einem Zug gerechnet und danach einen zweiten unabhängigen gehabt: S7-02 rechnet alles, S7-06 nur (★), S7-08 nur die Strecke nach K″ unter Annahme, S7-03 alles außer (★). Zusammengesetzt habe ich die Stücke hier nur am Papier, nicht neu hergeleitet.

### Frage 3: Gegenprobe an bekannten Verfahren

**Antwort** [B: S7-04, S7-07]: Ja, es gibt Gegenbeispiele zum Profil „4m vom Rang 1, m vom Rang 2“ bei Länge 5m: Verfahren für m = 3, 6, 7, 10, 11, 13, 14, 15, 16, zuerst `schemes/results/ZT/2x3x7_m35_ZT_v2.json` (Perminov, Commit `f70078cd`, MIT) mit 27/8. 252 Dateien wurden von beiden Prüfprogrammen angenommen; S7-07 hat das Gegenbeispiel für m = 7 mit eigenem Rangcode bestätigt. In keinem Fall gibt es weniger als m Formen vom Rang 2. S7-07 ordnet ein: An allen 98 nachgerechneten Dateien der Länge 5m gelten (SN2), (FE), 𝒜-Modul, Θ(J³_0) ⊆ K″ und rk L = dim Q; es fällt nur dim K″ = 3m aus, und zwar genau dann, wenn das Profil nicht randscharf ist oder ε > 0. Für m = 3 liegt ein abweichendes Verfahren schon bei der kleinsten Länge 15.

**Abwägung** [E]: Die Gegenbeispiele schließen jede Zielaussage aus, die das Profil 4m/m für alle Verfahren der Länge 5m oder für alle Verfahren kleinster Länge behauptet. Die Zielaussage in Abschnitt 5 behauptet nichts über Profile und betrifft die Länge 24k + 10 < 25k + 10 = 5m; die Gegenbeispiele berühren sie nicht unmittelbar [B: S7-07 5.2]. Mittelbar zeigen sie, dass dim K″ = 3m keine Folge allgemeiner Eigenschaften ist, sondern aus der Länge kommen muss. Für die Zielaussage kommt es aus dem Restfall und (★), und (★) hält auch an den abweichenden Verfahren (Abschnitt 8.1: dort wird die Schranke sogar mit Gleichheit erreicht). Das ist mit dem Weg verträglich, beweist ihn aber nicht, weil keines dieser Verfahren im Restfall liegt.

### Frage 4: Literatur

**Antwort** [B: S7-05]: Untere Schranken über Rangprofile der Faktoren stehen in drei Arbeiten von 2026, alle über endlichen Körpern: arXiv:2609.18722 (⟨3,3,3⟩ über F_2, „split flattening“ Σ rank A_t ≥ 27, Sättigungslemma über jedem Körper), arXiv:2609.06725 (Wang, Profile unter Kapazitätsungleichungen, R_{F_3}(⟨2,3,3⟩) = 15) und D'Ambrosio, Zenodo 10.5281/zenodo.21895176 (R_{F_2}(⟨2,3,4⟩) = 20, höchstens ein erster Faktor vom Rang 2 bei Länge 19). Für ⟨3,2,m⟩ ist Σ rk α_t ≥ 6m nicht ausgeschrieben gefunden. Eine Aussage für die ganze Familie oder für m ≡ 2 mod 5 über Yangs ⌈(24m+2)/5⌉ hinaus ist nicht gefunden. Exakte Werte gibt es in der Literatur für m = 3 bis 6; m = 7 ist projekteigen (B-035, Status geprüft). Die Literaturwache vom 29.11.2026 hat keine neue Arbeit zu ⟨3,2,m⟩ gefunden; FMM-Lille führt ⟨2,3,m⟩ für m = 3 bis 12 durchweg mit 5m [B: `lit/WACHE.md`, letzter Abschnitt].

**Abwägung** [E]: Die Literatursuche ist einmal gemacht, mit wörtlichem Suchprotokoll, aber mit Lücken: mathnet.ru und geodesic.mathdoc.fr waren gesperrt (Burichenko 2024, Alekseev), Verlagsseiten nicht freigegeben, ECCC nicht gesichtet [B: S7-05 5]. Dass niemand die Restklasse m ≡ 2 mod 5 verschärft hat, ist deshalb „nicht gefunden“, nicht „nicht vorhanden“.

---

## 3. Abwägung der tragenden Schritte

Für die Zielaussage in Abschnitt 5 braucht man die folgenden Stücke. Die Spalte „Stütze“ sagt, wie jedes gestützt ist.

| Stück | Inhalt | gerechnet von | Art | Stütze an Daten oder Lean | hängt an |
|---|---|---|---|---|---|
| Restfall | eindeutiges Tupel (4k+2, 4k+2, 2k+2, 3k, 2, 3k−2) | S7-01, S7-02, S7-03, S7-08 | Hand und vier Programme | benutzte Ungleichungen sind Lean-Sätze für allgemeines m, r | SN1, SN2 nach Normalform |
| Erster Bruch | G-05 trägt nicht, 3k ≠ 3 für k ≥ 2 | S7-01, S7-02, S7-03 | Hand | – | – |
| (E1) | f_0(N) = V_0·P_1, V_0·P_2 ⊆ J | S7-02, S7-03, S7-08 | Hand | – | K-13 mit Gleichheit, K-21 |
| (E2) (KS′) | J³_0 = δ(f_0(N)³) | S7-02, S7-03, S7-08 | Hand | Identitäten an Zufallsdaten (S7-03 Teil 3, S7-08 Rechnung 3) | rk L = dim Q, dim ker δ = dim Ŝ |
| (E3) | K′ ⊕ Θ(J³_0) ⊆ K″ | S7-02, S7-03, S7-08 | Hand | Formel für Θ(δ(h)) an Zufallsdaten (S7-08) | K-25, K-26 |
| **(★)** | dim K″ ≤ 3·dim K′ − 3m + dim f_0(N) | S7-02, S7-06 | Hand | 9 Läufe an drei Verfahren (S7-02), 5 künstliche Räume (S7-06), **378 Läufe an 126 Verfahren und 3000 Zufallsbeispiele [R9]**; bei m = 7 gleich dem Lean-Wert `finrank K (Kpp alg) = 21` | nur K-14, K-22 (A), K-21 (c) |
| Satz G | \|Y\| = 18k+8, \|Ω\| = 6k+2, K″ = K′ ⊕ K^Ω | S7-01 (unter R1), S7-02, S7-03 (bedingt), S7-08 | Hand | Zählung an HK-Verfahren (S7-01) | (GM) aus (★) und (E3) |
| (G4′) | ∀ z ∈ Ω ∃ v ∈ V_0: v(z) ≠ 0 | S7-02, S7-03, S7-08 | Hand | – | Θ(J³_0) = K^Ω |
| (G21′) | ∀ v ∈ V_0, z ∈ Ω: v(z) = 0 | S7-02, S7-03, S7-08 | Hand | lokales System exakt über ℚ in 50 Fällen (S7-08 Rechnung 2) | v·P_2 ⊆ J, (G1); im Lean-Beweis für m = 7 nur w ∈ J und w·P_2 ⊆ J [L] |
| Rahmen | Normalform mit (SC), (SN2), (FE) für allgemeines m, r | S7-01 (Gruppe A, B) | Ablesen | G-23 bis G-26 in Lean schon mit `{m r}` [B: S7-01] | keine Nullform bei Länge 24k+10 (Yang, `yang_n3_infinite` für jedes m ≥ 2 [L]) |

**Was nur einmal oder nur von Hand gerechnet ist** [E]: Keines der Stücke ist nur einmal gerechnet. Alle außer dem Restfall sind nur von Hand gerechnet; Programme prüfen jeweils allgemeine Identitäten an Daten, nie den Restfall selbst, weil es kein Verfahren der Länge 58 gibt und eines zu bauen verboten ist [B: S7-08 8].

**Was sich widerspricht** [E]: S7-02 und S7-03 widersprechen sich nur bei (★). S7-06 löst das zugunsten von S7-02 und benennt den Fehler bei S7-03 konkret. Sonst stimmen die Berichte in allen Zahlen überein: Restfall, erster Bruch, Ersatz V_0, |Y| = 44, |Ω| = 14, G-19 nur abgeschwächt.

**Was an Annahmen hängt** [E]: S7-08 rechnet nach K″ unter der Annahme dim K″ ≤ 36. Sie ist gleichwertig zu (★) im Restfall. (★) selbst hängt an keiner Annahme über den Restfall.

**Ein Nebenbefund mit Gewicht** [B: S7-02 4.3, S7-03 3.2, S7-06 5]: Für m = 7 würde (★) mit K-24 die Gestaltsätze K-28 bis K-31 (G-10 bis G-13) und K-3 (G-14) ersetzen, also mehrere Seiten der Kette durch zwei Rangsätze. Das wirkt verdächtig einfach (S7-02 sagt es selbst). Es widerspricht aber nichts Bekanntem: Der Lean-Beweis für m = 7 liefert über die Gestaltsätze dieselbe Zahl 21, und die Lean-Datei `K327SatzGM` entnimmt den Gestaltsätzen genau (KS) und diese Zahl [L]. Dass ein kürzerer Weg zu einer schon geprüften Aussage führt, macht diese Aussage nicht unsicherer.

---

## 4. Was gegen einen Angriff spricht

1. **Alles ist ungeprüft.** Kein Stück des geänderten Wegs hat eine Prüfung nach Abschnitt 5. S7-06 und S7-08 sind Nachrechnungen durch Subagenten, keine Prüfer (Auslegung des Orchestrators im Logbuch). Kein Mensch vom Fach hat etwas davon gelesen.
2. **Der tragende Ersatz ist auffällig einfach.** (★) ersetzt eine Fallunterscheidung über mehrere Seiten durch zwei Rangsätze. Bei so etwas liegt der Fehler oft in einer Voraussetzung, die man übersieht. Die Voraussetzungen sind hier wenige (J ⊆ K′, a_i·J ⊆ K′, Definition von K″) und an Daten geprüft, aber nicht in Lean.
3. **Der Gewinn ist klein.** Die Zielaussage hebt Yangs Schranke nur für m ≡ 2 mod 5 um 1. Für kein m ≥ 12 wird der Rang dadurch bekannt: Die Lücke zur oberen Schranke 5m schrumpft von k auf k − 1. Bei m = 12 bleibt 59 ≤ R ≤ 60. In den gesichteten Katalogen gibt es für kein m von 3 bis 32 ein Verfahren unter 5m [B: S7-04 1, `lit/WACHE.md`], und die Suche danach ist gesperrt. Immerhin würde ⟨3,2,12⟩ damit ein Format, bei dem „genau 1 fehlt“ (Protokoll Abschnitt 1).
4. **Die Methode reicht nur für den Gleichheitsfall.** Außerhalb von m ≡ 2 mod 5 oder bei größerer Länge lassen die Ungleichungen Fälle mit Ŝ = 0 zu, und dann gibt es kein V_0 [B: S7-01 2.2, 4.4; S7-07 5.2]. Eine Aussage für alle m ist auf diesem Weg nicht in Sicht.
5. **Die Gegenbeispiele zum Profil.** Sie widerlegen nicht die Zielaussage, aber sie zeigen, dass die naheliegende Familienaussage „Länge 5m erzwingt 4m/m“ falsch ist und dass dim K″ = 3m ohne den Restfall nicht zu haben ist. Wer den Angriff auf Profile stützen wollte, hätte keine Grundlage.
6. **Die Zielaussage lässt sich nicht selbst gegenprüfen.** Widerlegen könnte sie nur ein Verfahren der Länge 24k + 10. Selbst danach zu suchen ist gesperrt (Spur B aufgegeben, Stufe 7 sucht kein Verfahren). Die Gegenprobe bleibt daher bei Katalogen und bei den einzelnen Gliedern (Abschnitt 7).
7. **Der Aufwand in Lean ist nicht klein.** 11 Aussagen hängen an 7/34 und 7 brauchen neue Zahlen [B: S7-01]; für die Familie müssen die Dimensionen als Ausdrücke in k laufen. Mechanisch, aber lang, wie Stufe 6 gezeigt hat.
8. **Die Literatur ist nicht vollständig gesichtet** (Abschnitt 2, Frage 4). Eine Verschärfung für die Restklasse könnte in nicht erreichbaren Quellen stehen.

Abwägung [E]: Die Punkte 1, 2 und 6 sind Gründe, den Angriff mit dem ersten Glied zu beginnen und daran zu entscheiden, nicht Gründe gegen ihn. Punkt 3 ist eine Frage des Werts, die Justus entscheidet. Punkt 4 begrenzt die Zielaussage, nicht ihre Erreichbarkeit. Ich empfehle deshalb „Angriff lohnt“, mit der Zielaussage aus Abschnitt 5 und nicht mit einer weiteren.

---

## 5. Zielaussage

**In Worten.** Für jeden Körper K und jedes k ≥ 1 gibt es kein bilineares Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩. Mit Yangs Schranke (`yang_n3_infinite`) heißt das

  **24k + 11 ≤ R_K(⟨3,2,5k+2⟩) für jeden Körper K und jedes k ≥ 1**,

gleichwertig R_K(⟨3,2,m⟩) ≥ (24m + 7)/5 für m ≡ 2 mod 5, m ≥ 7. Für k = 1 ist das die untere Schranke 35 aus B-035 (Status geprüft); neu wäre sie ab k = 2, zuerst R(⟨3,2,12⟩) ≥ 59.

**In Lean** (Muster `K327Endsatz.lower_bound_35`, gleiche Definitionen aus `YangBounds/Basic.lean`):

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)
```

mit dem Kern in der Form

```lean
theorem no_algorithm_family [Infinite K] (k : ℕ) (hk : 1 ≤ k) :
    IsEmpty (BilinearAlgorithm K 3 2 (5 * k + 2) (24 * k + 10))
```

und dem Übergang zu beliebigem K über `le_tensorRank_of_infinite` wie in `lower_bound_35` [L].

**Weg in Gliedern** (aus den Berichten zusammengestellt, Reihenfolge des Beweises; „neu“ heißt: nicht in der Kette zu 3×2×7):

1. Rahmen G-23 bis G-28 mit allgemeinem m, r (Übertragung, S7-01 Gruppe A, B).
2. Restfall für m = 5k + 2, r = 24k + 10 aus den allgemeinen Lean-Ungleichungen (Übertragung von G-01; S7-08 2 gibt die Rechnung für allgemeines k).
3. **(★) dim K″ ≤ 3·dim K′ − 3m + dim f_0(N)** (neu; S7-02 4.3, S7-06), mit G-06 also dim K″ = 3m.
4. (E1) f_0(N) = V_0·P_1, V_0·P_2 ⊆ J (neu als Raumfassung von G-05; S7-08 3).
5. (E2) (KS′) J³_0 = δ(f_0(N)³) aus der Zählung 3·3k − (3k − 2) = 6k + 2 (neu; ersetzt G-09 mit G-11, G-13, G-14).
6. (E3) und (GM) für die Familie (geändertes G-17).
7. Satz G mit |Y| = 18k + 8, |Ω| = 6k + 2 (G-18 mit neuen Zahlen).
8. (G4′) statt G-19 (neu, kurz; S7-08 4.3).
9. G-20 mit dim K″|_Y = 9k + 4 (Übertragung).
10. (G21′) G-21 für jedes v ∈ V_0 (Übertragung des Lean-Beweises mit v statt w).
11. Kern: z ∈ Ω wählen, dann v nach (G4′), Widerspruch mit (G21′).

Nicht gebraucht: G-10 bis G-14 (Gestaltsätze, Koszul), G-05 in der Form „∃ w“, G-19 im Wortlaut, G-31 und G-32 (keine obere Schranke).

**Zwischenziel** [E]: Wer die Familie nicht in einem Schritt angehen will, kann zuerst k = 2 mit festen Zahlen nehmen (`IsEmpty (BilinearAlgorithm K 3 2 12 58)`, also 59 ≤ tensorRank K 3 2 12). Das ist näher am vorhandenen Lean-Code, aber nur ein Glied der Familie.

---

## 6. Erstes neues Glied

**Warum dieses** [E]: Es ist das einzige Stück, über das die Berichte uneins waren, alles nach K″ hängt daran (S7-08: „die tragende Stelle“), es braucht keinen Restfall und kein Verfahren, und es lässt sich an m = 7 gegen einen vorhandenen Lean-Satz halten. Hält es nicht, ist der Angriff in dieser Form beendet, bevor Aufwand in die Übertragung fließt. Der Restfall (Glied 2) steht zwar im Beweis davor, ist aber eine Übertragung mit vier übereinstimmenden Rechnungen, keine neue Mathematik.

**Als Auftrag an einen Beweiser:**

> Beweise in Lean, unter `erkundung/` oder auf einem Sammelzweig nach Vorgabe des Protokolls, ohne `sorry`, ohne eigene Axiome, ohne `native_decide`:
>
> ```lean
> theorem kpp_dim_bound {K : Type*} [Field K] {r : ℕ} (a₁ a₂ : Fin r → K)
>     (J Kp : Submodule K (Fin r → K)) (hJ : J ≤ Kp)
>     (h₁ : J.map (LinearMap.mulLeft K a₁) ≤ Kp) (h₂ : J.map (LinearMap.mulLeft K a₂) ≤ Kp) :
>     finrank K ↥(Kp ⊔ Kp.map (LinearMap.mulLeft K a₁) ⊔ Kp.map (LinearMap.mulLeft K a₂))
>         + 3 * finrank K J
>       ≤ 3 * finrank K Kp
>         + finrank K ↥(J ⊓ J.comap (LinearMap.mulLeft K a₁) ⊓ J.comap (LinearMap.mulLeft K a₂))
> ```
>
> Beweisweg nach `erkundung/s7-02-restfall-m12.md` 4.3 und `erkundung/s7-06-zaehlung-k2.md` Abschnitt 2: σ : Kp³ → K^r, (x_0, x_1, x_2) ↦ x_0 + a_1x_1 + a_2x_2 hat das Bild K″; κ : J³ → Kp³, (h_01, h_02, h_12) ↦ (a_1h_01 + a_2h_02, −h_01 + a_2h_12, −h_02 − a_1h_12) erfüllt σ ∘ κ = 0, und ker κ ≅ J ⊓ a_1^{-1}J ⊓ a_2^{-1}J über g ↦ (a_2g, −a_1g, g). Zweimal Rangsatz.
>
> Danach die Anwendung für jedes skalierte Verfahren `alg : BilinearAlgorithm K 3 2 m r` mit `J := Jspace alg`, `Kp := Kprime alg`, `a_i := aVec alg i`: die Voraussetzungen hJ, h₁, h₂ für allgemeines m, r (in Lean bisher `decomp_J_le_Kprime` und `brent_groups` (A), letzteres nur für 7/34), und als Probe die Folgerung `finrank K (Kpp alg) = 21` für m = 7, r = 34 aus dieser Schranke, `spaces` und `decomposition`, ohne `shape_e3` und `shape_e2`.

Die Lean-Namen `Kpp`, `Kprime`, `Jspace`, `aVec` und die Schreibweise J ⊓ a_1^{-1}J ⊓ a_2^{-1}J für f_0(N) stehen so in `K327Defs.lean`, `S4BedingterAusschluss.lean` und `K327Spaces.lean` [L]. Ob die abstrakte Fassung mit `Submodule.map`/`comap` die bequemste ist, entscheidet der Beweiser; der Inhalt darf nicht schwächer werden.

---

## 7. Gegenprobe

**Gegen die Zielaussage:**

- Ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩ (in irgendeiner Vertauschung, über irgendeinem Körper) widerlegt sie. Der kleinste offene Fall ist **Länge 58 für ⟨3,2,12⟩** (k = 1 ist durch B-035 erledigt). Stand: FMM-Lille führt ⟨2,3,12⟩ mit 60, Perminov hat für m = 12 nur Länge 60, Lille für m bis 32 nur 5m [B: S7-04 3, `lit/WACHE.md`]. Die Literaturwache sollte die Zeilen 2x3x12, 2x3x17 und 2x3x22 ab jetzt eigens nennen. Eine eigene Suche ist gesperrt (Abschnitt 4 Punkt 6).
- Eine Arbeit mit R(⟨3,2,12⟩) = 58 oder einer Konstruktion unter 5m für m ≡ 2 mod 5 widerlegt sie ebenso.

**Gegen das erste Glied, an Daten und an kleinen Fällen (scheitert, sobald eine Zeile falsch ist):**

- An jedem Verfahren nach zufälligem Basiswechsel und Skalierung: dim K″ + 3m ≤ 3·dim K′ + dim f_0(N). Rechnung `erkundung/s7-09/stern_daten.py` (Abschnitt 8.1). Neue Verfahren in den Katalogen lassen sich damit ohne Umbau nachprüfen.
- An beliebigen Unterräumen J ⊆ K′ mit a_i·J ⊆ K′, ohne Verfahren: `erkundung/s7-09/stern_zufall.py` (Abschnitt 8.2). Das prüft die abstrakte Fassung aus Abschnitt 6 genau in ihrer Allgemeinheit, auch über F_2 und F_3 und mit vielen gleichen a-Punkten.
- Kleiner Fall m = 7, r = 34: (★) gibt 3·13 − 21 + 3 = 21, Lean beweist `finrank K (Kpp alg) = 21` auf anderem Weg [L, `shape_e3`, `shape_e2`]. Käme in Lean für die Anwendung auf 7/34 etwas anderes als 21 heraus, wäre das Glied oder seine Anwendung falsch.

**Gegen den weiteren Weg** (für spätere Glieder): Restfall für `3 2 12 58` aus den allgemeinen Lean-Ungleichungen muss genau (10, 10, 6, 6, 4) geben; das lokale System von K-37 muss mit G ∈ P_2 und c(z) ≠ 0 den Wert v(z) = 0 erzwingen (S7-08 Rechnung 2, 50 von 50).

---

## 8. Eigene Nachrechnungen in diesem Auftrag

Beide Programme liegen unter `erkundung/s7-09/`, Python 3 ohne Abhängigkeiten, Aufruf aus der Wurzel des Repos. Sie prüfen das erste Glied an Daten; sie beweisen es nicht.

### 8.1 (★) an veröffentlichten Verfahren

- `erkundung/s7-09/stern_daten.py`, SHA-256 `2c34768129044e81ece8e023ee979c1a79b15f68862380083f3e4cc7d9dac70f`. Benutzt `analyse()` aus `erkundung/s7-01/hk_invarianten.py` unverändert (Basiswechsel und Skalierung modulo p = 2³¹ − 1) und rechnet daraus slack = 3·dim K′ − 3m + dim f_0(N) − dim K″.
- Daten: die 114 Perminov-Dateien am Commit `f70078cd` (MIT, `LICENSE` gelesen), geholt außerhalb des Repos wie Teil 1 von `erkundung/s7-04/holen.sh`, umgerechnet mit `erkundung/s7-04/gegenprobe.py` unverändert, dazu die drei Dateien aus `verfahren/`. Die Tabelle, die `gegenprobe.py` dabei ausgab, stimmt in ihren ersten 128 Zeilen byteweise mit `erkundung/s7-04/ergebnis.tsv` überein (dort folgen Lille und Lacelle, die ich nicht geholt habe). Keine fremden Koeffizienten im Repo.
- Aufruf `python3 -I erkundung/s7-09/stern_daten.py <out> <ergebnis.tsv> 1 2 3`, Laufzeit 56 s auf einem Kern. Ausgabe wörtlich: `erkundung/s7-09/stern_daten-ausgabe.txt`. Schluss der Ausgabe:

```
# accepted Z files in table: 126
# analysed (file, seed) pairs: 378, skipped: 3
# (*) violated: 0
# slack histogram: {0: 126, 1: 108, 2: 39, 3: 54, 4: 39, 5: 6, 6: 6}
# tight (slack 0) / total: length 5m 126/309, other lengths 0/69
```

- Lesart [R9]: 126 Dateien (m = 2 bis 16, Längen 5m und darüber), je drei Zufallszahlen mit gleichen Werten; übersprungen nur die eine Datei mit Brüchen, die `hk_invarianten.py` nicht liest. (★) gilt in allen 378 Läufen. Mit Gleichheit in 42 Dateien, alle der Länge 5m; dort ist dim K″ − 3m = dim f_0(N), darunter die abweichenden Verfahren aus S7-07 für m = 3, 7, 10, 13 (Überschuss 1, 1, 2, 2 bei dim N = 1, 1, 2, 2). rk L = dim Q gilt in allen Läufen, die untere Schranke dim K″ ≥ r − dim K′ (K-24) ebenfalls.
- Grenzen: Kein Verfahren liegt im Restfall. In den Daten ist dim f_0(N) höchstens 4 und dim Ŝ nach S7-07 überall 0; im Restfall wäre dim f_0(N) = 3k und dim Ŝ = 3k − 2. Die Rechnung zeigt das Verhalten einer generischen Normalform nur mit hoher Wahrscheinlichkeit.

### 8.2 (★) in der abstrakten Fassung an Zufallsbeispielen

- `erkundung/s7-09/stern_zufall.py`, SHA-256 `c8498b1edf5fd6fa5dd12729a98325e0b80cbd168f47342dfdaf2e2a9fc88958`. Zufällige p ∈ {2, 3, 5, 7}, r von 4 bis 14, a-Punkte mit Wiederholungen, J zufällig oder als Summe von v·P_1 bzw. v·P_2, K′ = J + a_1J + a_2J plus bis zu drei Zufallsvektoren; geprüft wird genau die Ungleichung aus Abschnitt 6.
- Aufruf `python3 -I erkundung/s7-09/stern_zufall.py 3000 20261129`, Laufzeit unter 1 s. Ausgabe wörtlich in `erkundung/s7-09/stern_zufall-ausgabe.txt`:

```
seed 20261129, trials 3000: (*) holds in 3000, with equality in 589
```

---

## 9. Was offen bleibt

- Ob (★) hält, entscheidet erst ein Beweis oder ein Prüfer, nicht diese Daten.
- Ob die Strecke nach K″ für k ≥ 2 Glied für Glied hält, haben zwei Subagenten von Hand gerechnet (S7-02, S7-08) und einer bedingt (S7-03); geprüft ist sie nicht. Besonders nachzulesen: (G4′) und die Übertragung von K-37 auf jedes v ∈ V_0.
- Ob die Fasern in Ω für k ≥ 2 einelementig sind; der Weg braucht es nicht.
- Ob eine Verschärfung für m ≡ 2 mod 5 in den nicht erreichbaren Quellen steht.
- Ob sich der Weg auf Längen über dem Gleichheitsfall oder andere Restklassen ausdehnen lässt; nach S7-01 und S7-07 nicht ohne neuen Gedanken.
- Über Wert und Reihenfolge eines Angriffs (Familie oder zuerst m = 12, Lean oder zuerst Prosa mit Prüfern) entscheidet Justus. Stufe 7 beginnt keinen Angriff.

## 10. Dateien und Verbrauch

- `erkundung/s7-einschaetzung.md` (diese Datei)
- `erkundung/s7-09/stern_daten.py`, `erkundung/s7-09/stern_daten-ausgabe.txt`
- `erkundung/s7-09/stern_zufall.py`, `erkundung/s7-09/stern_zufall-ausgabe.txt`
- Subagenten: keine. Fremdmodell-Anfragen: keine. Rechenzeit zusammen etwa eine Minute auf einem Kern. Dauer: aus den Git-Zeitstempeln des Zweigs.
