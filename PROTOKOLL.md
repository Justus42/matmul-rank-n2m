# Protokoll: Exakter Rang kleiner Matrixmultiplikations-Formate

Stand: 20.12.2026 · Version 0.22 · Diese Datei ist das Gedächtnis des Projekts. Jeder Chat und jeder Subagent liest sie zuerst.

Geändert mit Version 0.22: neu ist Stufe 18 (Abschnitt 3) mit ihren Rollen (Abschnitt 4); Abschnitt 11.4 nennt Stufe 18 neben den Stufen 16 und 17.

Geändert mit Version 0.21: neu ist Stufe 17 (Abschnitt 3) mit ihren Rollen (Abschnitt 4); Abschnitt 11.4 nennt Stufe 17 neben Stufe 16.

---

## 1. Ziel

Wir wollen wissen, wie viele Multiplikationen man **mindestens** braucht, um eine n×2-Matrix mit einer 2×m-Matrix zu multiplizieren (Tensorrang von ⟨n,2,m⟩, über beliebigen Körpern).

Für jedes Format gibt es zwei Zahlen:

- **untere Schranke:** bewiesen, dass es mit weniger nicht geht
- **obere Schranke:** ein konkretes Verfahren, das mit so vielen auskommt

Stimmen beide überein, ist das Format gelöst. Unsere Ziele sind Formate, bei denen genau 1 fehlt.

### Nicht-Ziele

- 3×3×3 (zu viele andere Gruppen)
- Rekordjagd bei oberen Schranken großer Formate (rechenlastig, überlaufen)
- Asymptotik (ω)

---

## 2. Ausgangslage

| Format | untere Schranke | obere Schranke | Herkunft |
|---|---|---|---|
| 3×2×5 | 25 | 25 | gelöst, Lean-Beweis (Tsyganov u. a.) |
| 3×2×6 | 30 | 30 | gelöst laut Yang v3, **nicht formalisiert gefunden** |
| 3×2×7 | 35 | 35 | gelöst: Lean-Satz in diesem Repo (B-035, `MatMulRank.rank_three_two_seven_eq_35`), untere und obere Schranke. Bis Version 0.8: 34 (Yang v3) und 35 (Verfahren nachgerechnet, B-020) |
| 3×2×(5k+2), k ≥ 1 | 24k + 11 | 25k + 10 | untere Schranke: Lean-Satz in diesem Repo (B-036, `MatMulRank.lower_bound_family`), eins über Yang v3 (24k + 10). Obere: Formel von Hopcroft und Kerr (5m), hier nur für k = 1 nachgerechnet. Für k = 1 ist das die Zeile 3×2×7, für k ≥ 2 bleibt eine Lücke von k − 1. Seit Version 0.11 |
| 3×2×(5k+3), k ≥ 2 | 24k + 16 | 25k + 15 | untere Schranke: Lean-Satz in diesem Repo (B-037, `MatMulRank.lower_bound_family3`), eins über Yang v3 (24k + 15). Obere: Formel von Hopcroft und Kerr (5m), hier nicht nachgerechnet. Es bleibt eine Lücke von k − 1. Seit Version 0.14 |
| 3×2×8 | 40 | 40 | gelöst: Lean-Satz in diesem Repo (B-038, `MatMulRank.rank_three_two_eight_eq_40`), untere und obere Schranke. Bis Version 0.14: 39 (Yang v3) und 40 (Formel von Hopcroft und Kerr) |
| 3×2×m, m ≥ 3 | ⌈(24m+2)/5⌉ | 5m | Yang v3 und Formel von Hopcroft und Kerr, beide übernommen; für einzelne m stehen bessere Werte in den Zeilen darüber. Dazu als Lean-Satz in diesem Repo (B-039, `MatMulRank.rank_three_two_slope_402_83`): 402·m ≤ 83·R_K(⟨3,2,m⟩) für jeden Körper K und jedes m. Ziel der Stufe 14: 24m + 7 ≤ 5·R_K(⟨3,2,m⟩) für m ≥ 12 und 1647·m ≤ 340·R_K(⟨3,2,m⟩) für jedes m, beide für jeden Körper K. Ziel der Stufe 15: 63·m ≤ 13·R_K(⟨3,2,m⟩) für jedes m und jeden Körper K. Alle drei liegen als Lean-Sätze in diesem Repo vor, Status geprüft: B-040 (`MatMulRank.rank_three_two_yang_plus_one`), B-041 (`MatMulRank.rank_three_two_slope_1647_340`) und B-042 (`MatMulRank.rank_three_two_slope_63_13`); B-039 und B-041 folgen aus B-042. Seit Version 0.15, geändert mit den Versionen 0.16 und 0.17; Nachtrag der drei Sätze am 08.12.2026 nach Freigabe von Justus, ohne neue Version |
| 4×2×4 | 26 | 26 | untere Schranke: Lean-Satz in diesem Repo (B-016), obere: Hopcroft-Kerr, hier nachgeprüft (B-010). Bis Version 0.4.1: 25 nach Yang v3 |
| 4×2×5 | 31 | 32 | Yang v3; Quelle des 32er-Verfahrens in Stufe 0 nachtragen (Hopcroft-Kerr-Formel ergäbe 33) |

Formeln:

- untere Schranke (Yang v3): ⌈(24m+2)/5⌉ für m ≥ n = 3; (n+2)·m + n − 3 für m ≥ n ≥ 4
- obere Schranke (Hopcroft-Kerr 1971): ⌈(3nm + max(n,m))/2⌉

Quellen:

- Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393 (v3 vom 12.10.2026)
- Tsyganov, Parkina, Samsonov, Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, arXiv:2609.22054; Lean-Repo: github.com/fallnlove/mm325_proof (Lean 4.19.0 mit mathlib)
- Wang, *Automated Lower Bounds for Tensor Rank over Finite Fields*, arXiv:2603.07280 (Zertifikate über endlichen Körpern)
- Shitov, Beweis für 2×2×m mit GPT-5.6 (Zitat in Yang; genaue Quelle in Stufe 0 nachtragen)

Alle Zahlen dieser Tabelle gelten als **ungeprüft übernommen**, bis Stufe 0 sie bestätigt hat.

---

## 3. Stufenleiter

Jede Stufe hat ein Fertig-Kriterium, das eine Maschine entscheidet. Eine Stufe gilt erst als erreicht, wenn die Prüfung nach Abschnitt 5 bestanden ist.

**Stufenwechsel:** Der Orchestrator wechselt von Stufe 0 zu 1 und von Stufe 1 zu 2 selbst, sobald das Fertig-Kriterium erfüllt und im Logbuch belegt ist. Stufe 3 hat seit Version 0.5 ein Budget. Sie beginnt, sobald die Auflagen aus Justus' Freigabe zu Stufe 2 erledigt sind. Nach Stufe 3 hält der Orchestrator an. Stufe 4 hat Justus mit Version 0.6 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 4 hält der Orchestrator an. Stufe 5 hat Justus mit Version 0.7 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 5 hält der Orchestrator an. Stufe 6 hat Justus mit Version 0.8 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 6 hält der Orchestrator an. Stufe 7 hat Justus mit Version 0.9 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 7 hält der Orchestrator an. Stufe 8 hat Justus mit Version 0.10 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 8 hält der Orchestrator an. Stufe 9 hat Justus mit Version 0.11 beschlossen. Sie beginnt mit seiner Startnachricht, frühestens nach dem Merge von `stufe8` nach `main`. Nach Stufe 9 hält der Orchestrator an. Stufe 10 hat Justus mit Version 0.12 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 10 hält der Orchestrator an. Stufe 11 hat Justus mit Version 0.13 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 11 hält der Orchestrator an. Stufe 12 hat Justus mit Version 0.14 beschlossen. Sie beginnt mit seiner Startnachricht, frühestens nach dem Merge von `stufe11` nach `main`. Nach Stufe 12 hält der Orchestrator an. Stufe 13 hat Justus mit Version 0.15 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 13 hält der Orchestrator an. Stufe 14 hat Justus mit Version 0.16 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 14 hält der Orchestrator an. Stufe 15 hat Justus mit Version 0.17 beschlossen. Sie beginnt mit seiner Startnachricht. Nach Stufe 15 hält der Orchestrator an. Stufe 16 hat Justus mit Version 0.18 beschlossen. Sie beginnt mit seiner Startnachricht und läuft ohne Orchestrator, nach den Rollen in Abschnitt 4. Nach Stufe 16 wird angehalten. Stufe 17 hat Justus mit Version 0.21 beschlossen. Sie beginnt mit seiner Startnachricht und läuft ohne Orchestrator, nach den Rollen in Abschnitt 4. Nach Stufe 17 wird angehalten. Stufe 18 hat Justus mit Version 0.22 beschlossen. Sie beginnt mit seiner Startnachricht und läuft ohne Orchestrator, nach den Rollen in Abschnitt 4. Nach Stufe 18 wird angehalten.

### Stufe 0: Nachbau und Bestandsaufnahme

- Lean-Repo zu 3×2×5 klonen und bauen
- Axiom-Prüfung: nur Standard-Axiome
- Abgleich: Sagt der Lean-Satz dasselbe wie Satz 1 im Paper?
- Tabelle aus Abschnitt 2 gegen die Originalarbeiten prüfen, Quellen nachtragen
- Prüfprogramm für Verfahren schreiben (siehe 5.2) und an den bekannten Verfahren für 3×2×5 und 3×2×6 testen

**Fertig, wenn:** Build grün, Axiom-Bericht liegt vor, Tabelle bestätigt oder korrigiert, Prüfprogramm bestätigt mindestens zwei bekannte Verfahren.

### Stufe 1: Yangs dritte Fassung formalisieren

- Lean-Beweis der beiden Schranken aus Yang v3
- Folgerungen als eigene Lean-Sätze: Rang von 3×2×6 ist 30; Rang von 4×2×4 ist mindestens 25

**Fertig, wenn:** Build grün ohne `sorry`, Axiom-Prüfung bestanden, Aussagen-Abgleich bestanden.

Findet die Formalisierung eine Lücke im Paper, ist das ein Ergebnis. Es wird dokumentiert, nicht überspielt.

### Stufe 2: 4×2×4 (25 oder 26?)

Zwei Spuren laufen parallel und gleichberechtigt:

- **Spur A (Beweis):** untere Schranke 26, zuerst als Prosa-Beweis, dann in Lean
- **Spur B (Verfahren):** ein Verfahren mit 25 Multiplikationen suchen

**Fertig, wenn:** entweder Lean-Beweis für 26 oder ein nach 5.2 bestätigtes Verfahren mit 25.

Endet eine Spur nach Abbruchregel 2, läuft die andere weiter. Ein Auftrag der Spur A darf einen Restfall der Fallunterscheidung in beide Richtungen angreifen: ihn ausschließen oder aus ihm ein Verfahren mit 25 bauen.

### Stufe 3: Erkundung 4×2×5 und 3×2×7

Bis Version 0.4.1 war Stufe 3 der volle Angriff auf 3×2×7. Seit Version 0.5 ist sie eine kurze Erkundung. Sie soll klären, ob sich der Angriff auf ein weiteres Format lohnt, und beweist selbst nichts.

Fragen je Format (4×2×5 bei Länge 31, 3×2×7 bei Länge 34):

- Welche Teile der Lean-Kette zu 4×2×4 gelten unabhängig vom Format, welche sind auf 4×2×4 zugeschnitten?
- Wie viele Restfälle bleiben, wenn man die Fallunterscheidung aus Stufe 2 auf das Format anwendet? Das ist eine Rechnung. Zwei Subagenten führen sie unabhängig voneinander durch, mit eigenen Programmen
- Trägt das Abzählargument am Ende der Kette (Schnittpunkte gegen verschiedene Punkte), oder geht die Rechnung dort nicht auf?

Dazu für 4×2×5 die Gegenrichtung: Suche nach einem Verfahren mit 31, geprüft nach 5.2.

Nichts aus Stufe 3 erhält den Status geprüft, außer einem nach 5.2 bestätigten Verfahren. Alles andere bleibt vermutet oder behauptet.

**Fertig, wenn:** je Format eine Einschätzung unter `erkundung/` liegt: Zahl und Liste der Restfälle mit beiden Rechnungen, übertragbare und nicht übertragbare Teile, Empfehlung „Angriff lohnt" oder „lohnt nicht" mit Begründung. Oder wenn das Budget erschöpft ist.

### Stufe 4: 3×2×7 (34 oder 35?), enger Angriff auf den einen Restfall

Grundlage ist die Einschätzung `erkundung/s3-08-einschaetzung-327.md`. Danach bleibt bei Länge 34 genau ein Restfall. Die Kette zu 4×2×4 überträgt sich nicht. Gebraucht wird ein neues Argument oder ein Verfahren. Die Erfolgschance ist gering. Ein sauber begründetes Scheitern ist ein zulässiges Ergebnis dieser Stufe.

**Runde 1 ist nur Prüfung der Grundlage.** Es laufen ausschließlich:

- Prüfer für die Restfall-Rechnung, für Lemma 15(b) bei d = 2 und für die Übertragung von Lemma I auf die Normalform
- die Nachrechnung des bekannten Verfahrens mit 35 für 3×2×7 nach 5.2. Ohne geprüfte obere Schranke lässt sich der Rang am Ende nicht benennen
- der unabhängige Sucher (bis Version 0.6: Blind-Sucher)

Ergibt die Prüfung mehr als zwei Restfälle oder einen Fehler in einem der beiden Lemmata, der sich in Runde 1 nicht beheben lässt, hält der Orchestrator an und berichtet.

**Ab Runde 2 zwei Spuren,** parallel und gleichberechtigt wie in Stufe 2:

- **Spur A (Ausschluss):** Prosa-Beweis, dass der Restfall unmöglich ist. Lean erst, wenn ein Prüfer und das Fremdmodell den Prosa-Beweis bestätigt haben
- **Spur B (Verfahren):** Suche nach einem Verfahren mit 34. Die im Restfall erzwungenen Kenngrößen dienen als Vorgabe. Zu jedem Fund gehört die Angabe, über welchen Körpern er gilt

Ein Auftrag der Spur A darf den Restfall in beide Richtungen angreifen.

**Fertig, wenn:** entweder ein Lean-Satz für die untere Schranke 35 über jedem Körper vorliegt, geprüft nach 5.1 samt Abgleich des Endsatzes, oder ein nach 5.2 bestätigtes Verfahren mit 34. Oder wenn das Budget erschöpft ist oder eine Abbruchregel beide Spuren beendet.

**Auslegungsfragen in Stufe 4:** Justus ist während dieser Stufe nicht ständig erreichbar. Löst eine Auslegungsfrage keine Abbruchregel aus, nimmt der Orchestrator die strengere Lesart, vermerkt sie im Logbuch und arbeitet weiter. Würde die strengere Lesart eine Spur oder die Stufe beenden, hält er an und fragt.

Nichts aus Stufe 4 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert.

### Stufe 5: Portierung für das Register Palomar und Festigung der Kette zu 3×2×7

Beschlossen von Justus mit Version 0.7. Zwei Spuren laufen parallel. Stufe 5 ist kein neuer Beweisangriff.

Ausgangslage: Der Endsatz zu 4×2×4 (B-016) ist geprüft und seit Auflage 7 vom Paket `mm325_proof` gelöst. Für 3×2×7 liegt aus Stufe 4 eine vollständige Kette von Behauptungen vor, aus der die untere Schranke 35 folgen würde. Diese Kette ist nicht geprüft.

**Spur P (Portierung, Einreichung vorbereiten)**

Ziel: Die Lean-Bibliothek erfüllt die Regeln des Registers Palomar (palomar-registry.org), so dass Justus den Endsatz zu 4×2×4 dort einreichen kann.

- Maßgeblich sind die Regeln von Palomar am Tag der Arbeit: `CONTRIBUTING.md` im Repo PalomarRegistry/PalomarPolicy und `toolchains.json` im Repo PalomarRegistry/PalomarSubmission. Der erste Auftrag der Spur liest sie und legt die Anforderungen mit Fundstellen in `palomar/ANFORDERUNGEN.md` ab. Stand 26.11.2026: mindestens Lean 4.35.0-rc2, Modulsystem in jeder Lean-Datei, die Aussagen-Datei baut nur auf Lean-Kern und Mathlib
- Vor Beginn setzt der Orchestrator das Tag `lean-4.19` auf den letzten Stand von `main` mit Lean 4.19.0
- Die Portierung läuft auf dem Sammelzweig `portierung`. Pull Requests der Spur P gehen dorthin, nicht nach `main`. `main` bleibt grün
- Ein Portierungsauftrag darf alle Dateien unter `lean/` und die zugehörigen Workflows ändern. Seine Zieldatei ist sein Bericht
- Geändert werden Importe, Syntax, Namen aus Mathlib und Beweiskörper. Aussagen und Definitionen bleiben inhaltlich gleich. Jede Änderung am Wortlaut einer Aussage oder Definition der Kette steht im Bericht, mit altem und neuem Wortlaut
- Die Brücke zu `mm325_proof` (`BrueckeMM325.lean`, `AxiomsMM325.lean`) und die Abhängigkeit selbst entfallen auf dem Sammelzweig. Sie bleiben über das Tag erreichbar
- Dazu kommen die Dateien, die Palomar verlangt: Aussagen-Datei, Lösungs-Modul, `comparator.json`, `formalization.yaml`. Die Felder für Autoren und verantwortliche Betreuer füllt nur Justus. KI-Systeme stehen im Feld für die verwendeten Methoden
- Die Aussagen-Datei enthält die Definition des Tensorrangs und die Aussage zu 4×2×4. Reicht das Budget, kommt die obere Schranke 26 als Lean-Satz dazu, so dass die Aussage „Rang gleich 26" lautet. Welche weiteren Sätze in die Einreichung kommen, entscheidet Justus
- Kein Agent reicht ein, und kein Agent ruft das Einreichformular auf

**Fertig (Spur P), wenn:** der Sammelzweig in Actions grün baut, ohne `sorry`, mit Axiom-Bericht für den Endsatz; jede Anforderung aus `palomar/ANFORDERUNGEN.md` einzeln belegt ist; der Aussagen-Abgleich nach 5.1 für die Aussagen-Datei bestanden ist (ein Prüfer und ein Fremdmodell); der Sammelzweig nach `main` gemergt und der Zweitlauf dort wiederholt ist. Dann berichtet der Orchestrator sofort an Justus und arbeitet in Spur K weiter.

**Spur K (Kette zu 3×2×7 festigen)**

Ziel: klären, ob die Kette aus Stufe 4 trägt, bevor jemand sie formalisiert. In dieser Spur entsteht kein Lean.

- Runde 1: ein zusammenhängender Beweis in einer Datei, `lean/prosa/s5_327_kette.md`. Er enthält jedes Glied mit vollständigem Wortlaut und Beweis und nennt jede Voraussetzung. Er berichtigt Lemma F (die Formen sind ungleich null) und den zu engen Wortlaut in S4-27-C. Am Ende steht eine Liste der Glieder mit ihren Abhängigkeiten
- Ab Runde 2: Jedes Glied dieser Datei lesen zwei Prüfer, die einander nicht sehen. Urteile aus Stufe 4 zählen dafür nicht
- Findet ein Prüfer eine Lücke, bekommt ein Beweissucher in der nächsten Runde den Auftrag, sie zu schließen oder zu bestätigen. Eine bestätigte Lücke ist ein Ergebnis dieser Spur
- Fremdmodell: höchstens drei Anfragen, jede zu einem Glied, das zwei Prüfer bestätigt haben

**Fertig (Spur K), wenn:** jedes Glied zwei unabhängige Bestätigungen hat, oder eine Lücke bestätigt ist, die sich in zwei Runden nicht schließen ließ. Der Status bleibt in beiden Fällen behauptet.

**Fortschritt nach Abbruchregel 2 in Stufe 5:**

- Spur P: Mindestens ein Modul der Kette baut neu auf dem Sammelzweig, oder eine Anforderung aus `palomar/ANFORDERUNGEN.md` ist neu erfüllt
- Spur K: Mindestens ein Glied erhält eine neue unabhängige Bestätigung, oder eine Lücke wird gefunden oder geschlossen

**Fertig (Stufe 5), wenn:** beide Spuren fertig sind, das Budget erschöpft ist oder Abbruchregeln beide Spuren beendet haben. Danach hält der Orchestrator an.

In Stufe 5 läuft kein unabhängiger Sucher. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier. Nichts aus Stufe 5 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. `ergebnisse/` bleibt unverändert, die README nennt nur den Stand.

### Stufe 6: 3×2×7 in Lean

Beschlossen von Justus mit Version 0.8. Stufe 6 beginnt mit seiner Startnachricht. Sie ist eine Formalisierung. Sie ist kein neuer Beweisangriff und keine Suche nach einem Verfahren.

Ausgangslage: Für die untere Schranke 35 liegt die Kette K-1 bis K-41 vor (`lean/prosa/s5_327_kette.md`, K-40 in der Fassung von `lean/prosa/s5_327_k40.md`), Status behauptet (B-033). Die obere Schranke 35 ist nach 5.2 geprüft (B-020), steht aber nicht in Lean. Für die Grundlagen der Kette gibt es auf `main` Lean-Sätze aus Stufe 1 (`lean/YangBounds/YangN3Teil1.lean` bis `YangN3Teil3.lean`: Körpererweiterung, Streichen von Nullformen, Basiswechsel, starke Normalisierung, Lemma B, Lemma 10 mit der Grundungleichung, Lemma H, Lemma I, untere Schranke 34). Ob ihr Wortlaut zu den Gliedern passt, klärt der Bauplan.

**Ziel.** Der Lean-Satz `tensorRank K 3 2 7 = 35` für jeden Körper `K`, auf der Lean-Version von `main`. Er steht in einer eigenen Aussagen-Datei nach dem Muster von `lean/MatMulRank/Challenge.lean`: Sie baut nur auf Lean-Kern und Mathlib, und ihr Block der gemeinsamen Definitionen ist zeichengleich mit dem dortigen. Kommt die obere Schranke in Lean nicht zustande, lautet der Endsatz `35 ≤ tensorRank K 3 2 7`. Die Dateien der Einreichung zu 4×2×4 (`Challenge.lean`, `Definitions.lean`, `Solution.lean`, `comparator.json`, `formalization.yaml`) bleiben unverändert.

**Beweisweg: der kurze Weg.** K-35 und K-37 gelten nach ihrem Wortlaut für jede Normalform zu (S, T) ∈ 𝒢* ∩ 𝒢_gen, ohne Bedingung an e (Abschnitt 12.16 der Kette, Strukturhinweis im Abschluss von Stufe 5). Formalisiert wird deshalb: Es gibt ein (S, T) ∈ 𝒢* ∩ 𝒢_gen (aus K-1, K-11, K-32). In der Normalform dazu ist Ω nicht leer (K-35 (G2)), und für z ∈ Ω ist w(z) ≠ 0 (K-35 (G4)) und w(z) = 0 (K-37). Nicht formalisiert wird, was nur der lange Weg braucht: K-4, K-5, K-20, K-34, K-38, K-40, von K-39 alles über die Existenz eines Punktes hinaus, dazu K-30 (b), K-33 (ii) und (iii), K-35 (G5). Der lange Weg benutzt K-35 und K-37 ebenfalls. Er ist deshalb kein Ausweg, wenn der kurze scheitert.

**Gliederung** (Empfehlung, der Bauplan prüft sie):

- **Kern:** Es gibt kein Verfahren der Länge 34 für ⟨3,2,7⟩ über einem Körper, das (SN1) und (SN2) erfüllt, auf α_t(e_{00}) = 1 skaliert ist und die Fasereigenschaft hat: Haben zwei verschiedene Indizes denselben a-Punkt, dann sind ihre Formen α_t gleich oder haben beide Rang 1. Das sind K-19, K-21 bis K-31, K-33 (i), K-35 bis K-37 mit K-2, K-3, K-6. Nach erster Lesung braucht der Kern weder einen unendlichen Körper noch die Zariski-Topologie
- **Rahmen:** Jedes Verfahren der Länge 34 führt über einem unendlichen Erweiterungskörper zu einem Verfahren wie im Kern (K-1, K-8 bis K-12, K-18, K-32, K-33 (iv) und (v)). Hier wird der Lean-Bestand aus Stufe 1 wiederverwendet
- Die Gliederung in Lean darf vom Zuschnitt der Glieder abweichen. Der Bauplan nennt zu jeder Lean-Aussage die Glieder, die sie abdeckt

**Reihenfolge:**

1. Bauplan `lean/prosa/s6_327_bauplan.md`: die Glieder des kurzen Wegs mit berichtigtem Wortlaut (Sammelliste in `pruefvermerke/B-033.md`), zu jedem das vorhandene Lean-Gegenstück oder „fehlt“. Dazu die Aussagen-Datei und die obere Schranke 35 als Lean-Satz, nach dem Muster von `lean/YangBounds/Upper3x2x6.lean`, aus `verfahren/3x2x7-r35-hk71.json`
2. Gerüst: alle Aussagen des Bauplans in Lean, Beweise `sorry`, der Endsatz ohne eigenes `sorry` aus ihnen zusammengesetzt, Bau grün. Vorher wird kein Beweis der Kette gefüllt
3. Beweise. Zuerst die Aussagen zu K-35 bis K-37, dann die übrigen des Kerns, zuletzt der Rahmen

Die Kettendatei wird nicht mehr berichtigt. Maßgeblich sind ab dem Gerüst die Lean-Aussagen.

**Zweig.** Die Arbeit läuft auf dem Sammelzweig `stufe6`. Der Orchestrator legt ihn aus `main` an und nimmt ihn in die Workflows auf. Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen dorthin. `main` bleibt grün und ohne neues `sorry`. Der Sammelzweig wird erst nach `main` gemergt, wenn der Endsatz ohne `sorry` bewiesen ist. Endet die Stufe vorher, bleibt der Zweig stehen, und über einen Merge entscheidet Justus.

**Aussagen ändern.** Aussagen und Definitionen des Gerüsts dürfen geändert werden, wenn ein Beweis es verlangt. Jede Änderung steht mit altem und neuem Wortlaut im Bericht des Auftrags und im Logbuch. Die Aussage des Endsatzes wird nach ihrem Abgleich nicht mehr geändert, außer beim Wechsel auf `35 ≤ tensorRank K 3 2 7`. Keine eigenen Axiome, kein `native_decide`.

**Lücken.** Eine Lücke ist ein mathematischer Befund: Eine Aussage des Gerüsts ist falsch, oder ein Schritt im Prosa-Beweis ihres Glieds folgt nicht. Schwierigkeiten mit Lean allein sind keine Lücke. Die Meldung steht mit Begründung in einer Datei. In der nächsten Runde bekommt ein Auftrag die Lücke zum Schließen oder Bestätigen. Geschlossen ist sie, wenn die betroffene Aussage, geändert oder nicht, ohne `sorry` bewiesen ist und der Endsatz im Gerüst weiter aus den Aussagen folgt.

**Fortschritt nach Abbruchregel 2 in Stufe 6.** Als Fortschritt einer Runde zählt nur:

- vor dem Gerüst: Bauplan, Aussagen-Datei, obere Schranke oder Gerüst liegen neu auf `stufe6`, Lean-Dateien bei grünem Lauf in Actions
- ab dem Gerüst: Mindestens eine Aussage des Gerüsts ist neu vollständig bewiesen. Das heißt: Der Lauf in Actions auf `stufe6` ist grün, und der Axiom-Bericht zeigt für sie kein `sorryAx`
- oder: Eine Lücke wird neu gemeldet oder geschlossen

Jeder Runden-Eintrag im Logbuch nennt, wie viele Aussagen des Gerüsts noch `sorryAx` zeigen und wie viele nicht.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status und keinen eigenen Aussagen-Abgleich. Den Status geprüft erhält nur der Endsatz, nach 5.1. Sein Aussagen-Abgleich (ein Prüfer und ein Fremdmodell) findet statt, sobald die Aussagen-Datei steht, nicht erst am Ende. Am Ende laufen auf dem Merge-Commit von `main` Bau, Axiom-Bericht und Zweitlauf, dazu Comparator wie in Stufe 5 (`palomar/BELEGE.md`). Die Anforderungen aus `palomar/ANFORDERUNGEN.md` gelten für alle neuen Lean-Dateien von Anfang an. Kein Agent reicht ein. Über einen zweiten Eintrag bei Palomar entscheidet Justus nach der Stufe.

**Fertig, wenn:** der Endsatz nach 5.1 geprüft ist; oder das Budget erschöpft ist; oder Abbruchregel 2 greift; oder eine gemeldete Lücke am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet.

In Stufe 6 läuft kein unabhängiger Sucher. Fremdmodell: höchstens zwei Anfragen, nur für den Aussagen-Abgleich des Endsatzes. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier. Nichts aus Stufe 6 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. `ergebnisse/` bleibt unverändert, die README nennt nur den Stand.

### Stufe 7: Erkundung, ob der Kern des Beweises zu 3×2×7 weiter trägt

Beschlossen von Justus mit Version 0.9. Stufe 7 beginnt mit seiner Startnachricht. Sie ist eine kurze Erkundung nach dem Muster von Stufe 3. Sie beweist selbst nichts und sucht kein Verfahren.

Ausgangslage: R(⟨3,2,7⟩) = 35 ist geprüft (B-035). Der Kern des Beweises (`YangBounds.K327.kern`) zeigt für ein Verfahren der Länge 34 in Normalform: 26 der Formen α_t haben Rang 1, 8 haben Rang 2, und daraus folgt ein Widerspruch. Für ⟨3,2,m⟩ mit m ≥ 3 liegt Yangs untere Schranke bei ⌈(24m+2)/5⌉, die Formel von Hopcroft und Kerr bei 5m. Die Lücke wächst mit m. Beobachtung ohne Prüfung (Zählung eines Chats außerhalb des Projekts): In den drei gespeicherten Verfahren `verfahren/3x2x5-r25-hk71.json`, `3x2x6-r30-hk71.json` und `3x2x7-r35-hk71.json` haben 4m der Formen α_t Rang 1 und m Rang 2.

**Leitfrage:** Gibt es eine Aussage für eine ganze Familie ⟨3,2,m⟩, die sich mit den Mitteln des Kerns angreifen lässt?

**Fragen:**

1. Übertragbarkeit. Welche der 32 Aussagen G-01 bis G-32 (`lean/prosa/s6_327_bauplan.md`) gelten nach ihrem Lean-Wortlaut oder mit kleiner Änderung für beliebiges m und beliebige Länge r, und welche hängen an m = 7 und r = 34? Was folgt aus den übertragbaren über die Zahl der Formen vom Rang 1 und vom Rang 2?
2. Gleichheitsfall. Yangs Schranke geht für m ≡ 2 modulo 5 ohne Rest auf. Wie sieht der Restfall für m = 12 und Länge 58 aus (Ränge und Dimensionen wie in G-01)? Das ist eine Rechnung. Zwei Subagenten führen sie unabhängig voneinander durch. An welchem Glied bricht der Beweisweg von 3×2×7 zuerst, und ist ein Ersatz erkennbar?
3. Gegenprobe. Welche Rangprofile (Ränge der Formen α_t und β_t als Matrizen) haben bekannte Verfahren kürzester bekannter Länge für ⟨3,2,m⟩ aus öffentlichen Quellen? Jedes Verfahren wird vor der Zählung mit einem Prüfprogramm aus `pruefer/` nachgerechnet (bis Version 0.9 stand hier irrtümlich `verfahren/`), Quelle und Lizenz nach 11.3. Ein Verfahren der Länge 5m mit einem anderen Profil als 4m und m wird als Gegenbeispiel gemeldet. Es gibt keine eigene Suche nach Verfahren, die Sperre in `STATUS.md` bleibt
4. Literatur. Wo werden untere Schranken über Rangprofile der Faktoren geführt (etwa arXiv:2609.18722 zu ⟨3,3,3⟩ über F_2), und was ist für ⟨n,2,m⟩ dazu bekannt oder widerlegt?

**Ergebnis:** eine Einschätzung `erkundung/s7-einschaetzung.md` mit den Antworten auf die vier Fragen und der Empfehlung „Angriff lohnt“ oder „lohnt nicht“, mit Begründung. Bei „lohnt“ enthält sie eine genau formulierte Zielaussage (als Lean-Aussage oder in gleicher Genauigkeit), das erste Glied, das dafür neu zu beweisen wäre, und eine Gegenprobe, die die Zielaussage widerlegen könnte.

**Regeln der Stufe:**

- Nichts aus Stufe 7 erhält einen Status über behauptet
- Stufe 7 ändert keine Dateien unter `lean/` und keine Workflows. Lean-Versuche liegen unter `erkundung/` und gehören nicht zum Lean-Projekt. Pull Requests gehen an `main`
- Kein unabhängiger Sucher, kein Fremdmodell. Abbruchregel 2 wird nicht angewandt, das Budget begrenzt die Stufe. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier
- Nichts aus Stufe 7 wird öffentlich als Ergebnis bezeichnet

**Daneben, außerhalb der Runden:** Der zweite Eintrag bei Palomar wird außerhalb des Projekts vorbereitet (Pull Request 215, `lean/palomar327/formalization.yaml`). Der Orchestrator lässt einen Prüfer den Abstract und die Angaben dieser Datei gegen die Lean-Dateien und die genannten Belege lesen, nach dem Muster von `palomar/nacharbeit/n-03-bericht.md`. Der Bericht liegt unter `palomar/nacharbeit/`. Der Orchestrator ändert die Datei nicht und mergt den Pull Request nicht. Das entscheidet Justus.

**Fertig, wenn:** die Einschätzung vorliegt oder das Budget erschöpft ist. Danach hält der Orchestrator an.

### Stufe 8: untere Schranke für die Familie ⟨3,2,5k+2⟩ in Lean

Beschlossen von Justus mit Version 0.10. Stufe 8 beginnt mit seiner Startnachricht. Grundlage ist die Einschätzung `erkundung/s7-einschaetzung.md` aus Stufe 7 (Empfehlung „Angriff lohnt“, alles dort ohne Status). Stufe 8 sucht kein Verfahren und beweist nichts über Rangprofile oder andere Restklassen.

**Ziel.** Der Lean-Satz

```lean
theorem lower_bound_family (K : Type u) [Field K] (k : ℕ) (hk : 1 ≤ k) :
    24 * k + 11 ≤ tensorRank K 3 2 (5 * k + 2)
```

in einer eigenen Aussagen-Datei nach dem Muster von `lean/MatMulRank/Challenge327.lean` (nur Lean-Kern und Mathlib, Block der gemeinsamen Definitionen zeichengleich). Gegenprobe im Projekt: Für k = 1 folgt aus dem Endsatz `35 ≤ tensorRank K 3 2 7`. Das wird als Lean-Satz mitgeführt. Die Dateien der beiden Einreichungen zu 4×2×4 und 3×2×7 bleiben unverändert, neue Aussagen stehen in neuen Dateien.

**Weg.** Die elf Glieder aus Abschnitt 5 der Einschätzung: Rahmen und Restfall für allgemeines m und r, die Dimensionsschranke (★), der Raum V_0 = f_0(Ŝ) an der Stelle des Vektors w, (KS′), Satz G mit den Zahlen der Familie, (G4′), (G21′) und der Kern mit vertauschten Quantoren. Die Gestaltsätze G-10 bis G-13 und das Koszul-Lemma G-14 werden nicht gebraucht.

**Tor nach Runde 2.** Die Runden 1 und 2 enthalten nur:

1. Die Dimensionsschranke (★) als Lean-Satz, im Wortlaut von Abschnitt 6 der Einschätzung (`kpp_dim_bound`), ohne `sorry`
2. Ihre Anwendung auf jedes skalierte Verfahren und als Probe `finrank K (Kpp alg) = 21` für m = 7 und r = 34 aus (★), `spaces` und `decomposition`, ohne `shape_e3` und `shape_e2`
3. Eine Wegprüfung durch ein Fremdmodell (siehe unten)
4. Den Bauplan für die Familie in einem Stück (`lean/prosa/s8_familie_bauplan.md`): alle Glieder mit Wortlaut für allgemeines k, zu jedem das vorhandene Lean-Gegenstück oder „fehlt“. Ein zweiter Subagent rechnet die Zahlen und Glieder für k = 2 unabhängig nach, ohne den Bauplan zu sehen
5. Die Aussagen-Datei, danach ihr Aussagen-Abgleich (ein Prüfer und ein Fremdmodell)

Liegen 1 und 2 am Ende von Runde 2 nicht ohne `sorry` auf `stufe8`, endet die Stufe mit Bericht. Dasselbe gilt, wenn bis dahin eine Lücke im Weg bestätigt und nicht geschlossen ist.

**Wegprüfung durch ein Fremdmodell.** Eine Anfrage an GPT 6.2 Astra über die Bridge (ist es dort nicht erreichbar: GPT 6.2 Sol mit hoher Denkstufe), in Runde 1. Gegenstand ist die Strecke nach K″: `erkundung/s7-08-kern-nach-k2.md` und die Abschnitte 4.5 bis 4.9 von `erkundung/s7-02-restfall-m12.md`, dazu die nötigen Definitionen. Die Frage lautet nur: An welcher Stelle folgt ein Schritt nicht? Erwünschtes Ergebnis und Vorgeschichte werden nicht mitgegeben. Nennt die Antwort eine bestimmte Stelle, ist das eine gemeldete Lücke im Sinn dieser Stufe. Nennt sie keine, ändert das keinen Status und ersetzt keinen Lean-Beweis. Das ist eine Anfrage nach 5.5 (Prosa-Beweis, der eine Abbruchregel berührt). Justus hebt dafür die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ für diese eine Anfrage auf.

**Nach dem Tor,** wie in Stufe 6: Gerüst aller Aussagen des Bauplans mit `sorry`, der Endsatz ohne eigenes `sorry` aus ihnen zusammengesetzt. Dann Beweise, zuerst die Strecke nach K″ (Satz G, (G4′), (G21′), Kern), dann Restfall und V_0, zuletzt der Rahmen. Der Orchestrator darf als Zwischenziel k = 2 mit festen Zahlen vorziehen, wenn der Bauplan das empfiehlt.

**Zweig.** Sammelzweig `stufe8`, vom Orchestrator aus `main` angelegt und in die Workflows aufgenommen. Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen dorthin. `main` bleibt unter `lean/` unverändert. Nach `main` gemergt wird erst, wenn der Endsatz ohne `sorry` bewiesen ist und Justus den Merge freigibt. Der Grund: Der Stand auf `main` ist für einen Eintrag bei Palomar eingereicht oder wird es.

**Aussagen ändern, Lücken, Fortschritt:** wie in Stufe 6 (Abschnitte „Aussagen ändern“, „Lücken“ und „Fortschritt nach Abbruchregel 2 in Stufe 6“), mit `stufe8` an der Stelle von `stufe6`. Vor dem Gerüst zählt als Fortschritt einer Runde, dass einer der Punkte 1, 2, 4 oder 5 des Tors neu auf `stufe8` liegt.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status. Den Status geprüft erhält nur der Endsatz, nach 5.1, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem er liegt. Nichts aus Stufe 8 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert. Kein Agent reicht ein.

**Fertig, wenn:** der Endsatz nach 5.1 geprüft ist; oder das Tor nach Runde 2 nicht erreicht ist; oder das Budget erschöpft ist; oder Abbruchregel 2 greift; oder eine gemeldete Lücke am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet.

In Stufe 8 läuft kein unabhängiger Sucher. Fremdmodell: höchstens drei Anfragen, eine für die Wegprüfung und zwei für den Aussagen-Abgleich des Endsatzes (dieser mit GPT 6.2 Sol). Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier.

### Stufe 9: Nacharbeit zum Familiensatz

Beschlossen von Justus mit Version 0.11. Stufe 9 beginnt mit seiner Startnachricht, frühestens nachdem `stufe8` nach `main` gemergt ist. Sie beweist nichts Neues und sucht kein Verfahren. Keine Aussage und kein Beweis in Lean ändert sich.

Ausgangslage: Der Endsatz `MatMulRank.lower_bound_family` ist geprüft (B-036). Justus hat am 29.11.2026 den Merge von `stufe8` nach `main` und die öffentliche Nennung von B-036 freigegeben. Den Merge führt Justus selbst aus (Pull Request 249). Ein dritter Eintrag bei Palomar wird außerhalb des Projekts vorbereitet: eine eigene Datei `formalization.yaml` unter eigenem Pfad, eine Ergebnisseite unter `ergebnisse/` und die Angaben in der README, zusammen in einem Pull Request an `main`. Es reicht nur Justus ein.

**Eine Runde mit vier Aufträgen:**

1. Literatur. Ein Literaturwächter liest die Arbeiten, die in Stufe 7 nicht erreichbar waren (`erkundung/s7-05-literatur.md`: Burichenko 2024, dm1804; Alekseev 2015, cheb433; Alekseev und Smirnov 2013, spm47; uzku1262). Er beantwortet: Stehen dort untere Schranken oder exakte Werte für ⟨n,2,m⟩, die B-034, B-035 oder B-036 vorwegnehmen, übertreffen oder ihnen widersprechen? Welche Angabe zur Neuheit ist danach gedeckt? Der Bericht liegt mit Datum unter `lit/`. Ist eine Arbeit weiter nicht erreichbar, steht das im Bericht. Keine Sperre der Plattform wird umgangen. Nimmt eine Arbeit eines der drei Ergebnisse vorweg, gilt Abbruchregel 3
2. Dritter Eintrag. Ein Prüfer liest den Abstract und die Angaben der Metadaten-Datei des dritten Eintrags gegen die Lean-Dateien und die genannten Belege, nach dem Muster von `palomar/nacharbeit/n-08-bericht.md`. Der Bericht liegt unter `palomar/nacharbeit/` und nennt den Commit der gelesenen Fassung. Der Orchestrator ändert die Datei nicht und mergt den Pull Request nicht. Das entscheidet Justus
3. Kommentare. Die überholten Kommentare „no comparator configuration“ in `lean/MatMulRank/SolutionFamily.lean` und `.github/scripts/lean_report.py` werden berichtigt. In der Lean-Datei ändert sich nur der Kommentar
4. Workflow. Der Schritt in `lean-project.yml`, der den Block der gemeinsamen Definitionen vergleicht, prüft neben `Challenge.lean` auch `Challenge327.lean` und `ChallengeFamily.lean`

**Regeln der Stufe:**

- Pull Requests gehen an `main`. Es gibt keinen Sammelzweig
- Die drei Aussagen-Dateien, alle Beweise, die Comparator-Konfigurationen und die Metadaten der Einträge zu 4×2×4 und 3×2×7 bleiben unverändert
- Nach den Aufträgen 3 und 4 laufen Bau, Zweitlauf und Comparator auf dem Kopf von `main`. Die Schreibhand hält die Belege im Logbuch fest. Das ändert keinen Status
- Stufe 9 ändert weder die README noch `ergebnisse/`. Diese Texte kommen mit dem Pull Request zum dritten Eintrag
- Kein unabhängiger Sucher, kein Fremdmodell. Abbruchregel 2 wird nicht angewandt, das Budget begrenzt die Stufe. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier
- Kein Agent reicht ein

**Fertig, wenn:** die vier Aufträge geliefert sind oder die Runde verbraucht ist. Danach hält der Orchestrator an und berichtet.

### Stufe 10: Erkundung zum Lemma über V_0 und zu ⟨4,2,m⟩

Beschlossen von Justus mit Version 0.12. Stufe 10 beginnt mit seiner Startnachricht. Sie ist eine kurze Erkundung nach dem Muster von Stufe 7. Sie beweist selbst nichts und sucht kein Verfahren.

Ausgangslage: B-034, B-035 und B-036 sind geprüft. Außerhalb der Stufen haben drei Fremdmodelle Prosa geliefert (`erkundung/astra-erweiterung/`, `erkundung/gemini-frage/`, Einträge im Logbuch vom 29. und 30.11.2026). **Nichts davon ist geprüft, nichts davon hat einen Status, und keine Aussage daraus gilt in dieser Stufe als gegeben.** Behauptet wird dort unter anderem:

- ein Lemma: für jedes Verfahren für ⟨3,2,m⟩ mit (SC) ist dim V_0 ≤ 2e, mit V_0 = f_0(Ŝ) und e = Σ_t rk α_t − 6m
- eine Ungleichung: unter (SC) und (FE) ist e ≤ 2δ + 2η, mit δ = dim K″ − 3m und η = dim K[a_1,a_2]·K′ − dim K″
- dass beides mit demselben Beweis für ⟨n,2,m⟩ mit jedem n gilt
- eine Dimensionsschranke für ⟨4,2,m⟩: dim K″ + 6·dim J ≤ 4·dim K′ + dim Z_2

**Fragen:**

1. Allgemeines n. Gelten das Lemma und die Ungleichung, und gelten sie für ⟨n,2,m⟩ mit n ≥ 3? Ein Subagent schreibt beide Beweise Schritt für Schritt aus, zuerst für n = 3, und nennt zu jedem Schritt das Lean-Gegenstück aus `lean/YangBounds/` oder „fehlt“. Dann sagt er, was sich für allgemeines n ändert. Ein Prüfer liest die Niederschrift gegen die darin genannten Lean-Dateien (so vom Orchestrator ausgelegt; mit Version 0.13 ausgeschrieben)
2. Kurzer Weg für ⟨3,2,5k+2⟩. Wenn Frage 1 trägt: Welche Glieder aus `lean/prosa/s8_familie_bauplan.md` braucht ein Beweis von B-036, der mit e = 0 und dem Lemma schließt, und welche entfallen? Ergebnis ist ein Bauplan mit allen Aussagen im Wortlaut und dem Lean-Gegenstück oder „fehlt“
3. ⟨4,2,m⟩ bei Länge 6m + 1, für m = 4 und m = 5. Zwei Subagenten rechnen unabhängig voneinander, ohne den Bericht des anderen zu sehen. Zuerst die Schranke mit Z_2 selbst nachrechnen. Dann für jeden Restfall aus Yangs Ungleichungen für n = 4 (Vorarbeit: `erkundung/s3-01-restfaelle-425.md`, `erkundung/s3-02-restfaelle-425.md` und die Lean-Dateien zu B-034): (a) Ist dim Z_2 ≤ 2m − 4 erzwungen, also dim K″ = 4m? (b) Ist K″ dann unter a_1, a_2, a_3 abgeschlossen? (c) Gibt es ein v ≠ 0 in J und eine Linearkombination ℓ der a_i mit ℓ·v ∈ J und ℓ²·v ∈ J? **Gegenprobe:** Für m = 4 ist Länge 25 nach B-034 unmöglich. Der Weg muss dort in jedem Restfall zum Widerspruch führen. Tut er das nicht, steht das als Befund im Bericht
4. Rechnung. Das Programm `erkundung/s7-01/hk_invarianten.py` wird in einer Kopie unter `erkundung/` erweitert und gibt für die gespeicherten Verfahren aus `verfahren/` und die sieben aus `erkundung/s7-07-einordnung-gegenbeispiel.md` aus: dim J·P_d und dim K′·P_d für d = 0, 1, 2, … bis zum Stillstand, dazu e, δ, η, dim V_0 und das Rangprofil. Der Bericht sagt, ob ein Muster zu sehen ist oder nicht
5. Literatur. Sind Hilbert-Funktionen, Koszul-Homologie oder Betti-Tabellen bei unteren Schranken für den Tensorrang von Matrixmultiplikations-Formaten schon benutzt worden, und was sagt Yang v3 genau über n = 4? Mit wörtlichem Suchprotokoll

**Ergebnis:** eine Einschätzung `erkundung/s10-einschaetzung.md` mit den Antworten auf die fünf Fragen und zwei getrennten Empfehlungen „lohnt“ oder „lohnt nicht“, je mit Begründung:

- für eine Lean-Stufe zum Lemma und zum kurzen Weg (Fragen 1 und 2)
- für einen Angriff auf eine untere Schranke für ⟨4,2,m⟩ über Yangs 6m + 1 hinaus (Frage 3)

Bei „lohnt“ enthält sie jeweils eine genau formulierte Zielaussage (als Lean-Aussage oder in gleicher Genauigkeit), das erste Glied, das dafür neu zu beweisen wäre, und eine Gegenprobe, die die Zielaussage widerlegen könnte.

**Regeln der Stufe:**

- Nichts aus Stufe 10 erhält einen Status über behauptet
- Stufe 10 ändert keine Dateien unter `lean/` und keine Workflows. Lean-Versuche liegen unter `erkundung/` und gehören nicht zum Lean-Projekt. Pull Requests gehen an `main`
- Kein unabhängiger Sucher, kein Fremdmodell. Abbruchregel 2 wird nicht angewandt, das Budget begrenzt die Stufe. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier
- Abrufe aus dem Netz ohne geänderte Browser-Kennung (Entscheidung von Justus vom 30.11.2026, Logbuch)
- Nichts aus Stufe 10 wird öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert

**Fertig, wenn:** die Einschätzung vorliegt oder das Budget erschöpft ist. Danach hält der Orchestrator an.

### Stufe 11: untere Schranke für die Familie ⟨3,2,5k+3⟩ in Lean

Beschlossen von Justus mit Version 0.13. Stufe 11 beginnt mit seiner Startnachricht. Sie sucht kein Verfahren. Zum Ziel gehören weder ⟨3,2,8⟩ noch andere Restklassen.

Ausgangslage: Die Einschätzung der Stufe 10 empfahl für eine Lean-Stufe zum Lemma „lohnt nicht“ und nannte als Bedingung für eine Änderung eine zweite Anwendung des Lemmas, die eine neue Schranke ergibt (`erkundung/s10-einschaetzung.md`, Abschnitt 5.3). Eine solche Anwendung liegt seither als Prosa von Fremdmodellen vor (`erkundung/astra-erweiterung-3/openrouter/antwort.md`, `erkundung/gemini-frage/antwort/schritt-8.txt`, Logbuch vom 30.11.2026). **Diese Prosa ist ungeprüft, hat keinen Status und gilt in dieser Stufe nicht als gegeben.** Ungeprüft sind insbesondere das Lemma (A) dim V_0 ≤ 2e und die Ungleichung (B) e ≤ 2δ + 2η aus `erkundung/s10-01-lemma-ungleichung.md`, die Liste der Restfälle und die Gleichung a_l·Θ(j) = Σ_i (a_l·b_i − a_i·b_l)·j_i.

**Ziel.** Der Lean-Satz

```lean
theorem lower_bound_family3 (K : Type u) [Field K] (k : ℕ) (hk : 2 ≤ k) :
    24 * k + 16 ≤ tensorRank K 3 2 (5 * k + 3)
```

in einer eigenen Aussagen-Datei nach dem Muster von `lean/MatMulRank/ChallengeFamily.lean` (nur Lean-Kern und Mathlib, Block der gemeinsamen Definitionen zeichengleich), mit eigener Lösungsdatei und eigener Comparator-Konfiguration. Die Dateien der drei Einträge zu 4×2×4, 3×2×7 und zur Familie ⟨3,2,5k+2⟩ bleiben unverändert, neue Aussagen stehen in neuen Dateien.

**Weg in sieben Gliedern:**

1. Rahmen: Normalform mit (SC), (SN2), (FE) und keine Nullformen bei Länge 24k + 15, über einem unendlichen Körper (`Fam.frame_gen` liegt für alle m und r vor)
2. Restfälle für m = 5k + 3, r = 24k + 15 aus Yangs Ungleichungen: die Werte von rk L, rk H, dim N und dim V_0
3. dim K″ in jedem Restfall, aus (★) (`S8.kpp_dim_bound_alg`) und K′ ⊕ Θ(J³_0) ⊆ K″
4. (K1) Für jedes Verfahren mit (SC), jedes j ∈ J³_0 und l = 1, 2 liegt a_l·Θ(j) in K″. Ist dim K″ = dim K′ + dim J³_0, so ist K″ unter a_1 und a_2 abgeschlossen
5. (K2) Für jedes Verfahren mit (SC) und (FE), dessen K″ unter a_1 und a_2 abgeschlossen ist, gilt 2·(r − dim K″) ≤ |Y|
6. (K3) Für jedes Verfahren mit (SC) gilt dim V_0 + 2·|Y| ≤ 4·dim K′ (das ist dim V_0 ≤ 2e)
7. Kern und Endsatz: In jedem Restfall widerspricht (K) den Zahlen aus Glied 2, sobald k ≥ 2 ist. Daraus der Endsatz über jedem Körper wie in Stufe 8

**Der allgemeine Satz (K).** Die Glieder 4 bis 6 werden für alle m und r formuliert und zu einem Satz zusammengesetzt: Für jeden Körper K, alle m, r und jedes Verfahren der Länge r für ⟨3,2,m⟩ mit (SC) und (FE) gilt: Ist dim K″ = dim K′ + dim J³_0, so ist dim V_0 + 12m ≤ 4·dim K″. Der Wortlaut in Lean steht im Bauplan. Weicht er von dieser Fassung ab, steht die Abweichung mit Grund im Bauplan und im Logbuch.

**Tor nach Runde 2.** Die Runden 1 und 2 enthalten nur:

1. Den Bauplan in einem Stück (`lean/prosa/s11_familie3_bauplan.md`): alle Glieder mit Wortlaut für allgemeines k, (K1), (K2), (K3) und (K) für allgemeine m und r, zu jeder Aussage das vorhandene Lean-Gegenstück oder „fehlt“
2. Eine unabhängige Nachrechnung von Glied 2 und Glied 3 durch einen zweiten Subagenten, der den Bauplan und die Prosa der Fremdmodelle nicht sieht, mit zwei Gegenproben: k = 0 (m = 3, Länge 15, dort gibt es Verfahren, der Weg darf keinen Widerspruch liefern) und k = 1 (m = 8, Länge 39; der Bericht sagt, welche Restfälle der Weg dort nicht schließt)
3. (K1), (K2), (K3) und (K) als Lean-Sätze ohne `sorry`
4. Eine Wegprüfung durch ein Fremdmodell (siehe unten)
5. Die Aussagen-Datei, danach ihr Aussagen-Abgleich (ein Prüfer und ein Fremdmodell)
6. Eine Karte der Restklassen als Papierauftrag (`erkundung/s11-restklassen.md`): Für m ≡ 0, 1, 2, 3, 4 mod 5 bei Länge ⌈(24m+2)/5⌉, welche Restfälle der Satz (K) schließt und welche offen bleiben. Sie beweist nichts und gehört nicht zum Ziel

Liegt Punkt 3 am Ende von Runde 2 nicht ohne `sorry` auf `stufe11`, endet die Stufe mit Bericht. Dasselbe gilt, wenn bis dahin eine Lücke im Weg bestätigt und nicht geschlossen ist, oder wenn die Nachrechnung aus Punkt 2 einen Restfall findet, den der Weg für k ≥ 2 nicht schließt.

**Wegprüfung durch ein Fremdmodell.** Eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe über die Bridge, in Runde 1. Gegenstand sind die Glieder 3 bis 7 in der Fassung des Bauplans mit den nötigen Definitionen. Die Frage lautet nur: An welcher Stelle folgt ein Schritt nicht? Erwünschtes Ergebnis, Vorgeschichte und die Urteile anderer Modelle werden nicht mitgegeben. Nennt die Antwort eine bestimmte Stelle, ist das eine gemeldete Lücke im Sinn dieser Stufe. Nennt sie keine, ändert das keinen Status und ersetzt keinen Lean-Beweis. Justus hebt dafür die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ für diese eine Anfrage auf.

**Nach dem Tor,** wie in Stufe 8: Gerüst aller Aussagen des Bauplans mit `sorry`, der Endsatz ohne eigenes `sorry` aus ihnen zusammengesetzt, dann die Beweise. **Probe:** ein zweiter Beweis der Aussage von `Fam.kern_fam` (Familie ⟨3,2,5k+2⟩) aus (K), in einer eigenen Datei, ohne die Dateien zu B-036 zu ändern. Die Probe ändert keinen Status.

**Zweig.** Sammelzweig `stufe11`, vom Orchestrator aus `main` angelegt und in die Workflows aufgenommen. Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen dorthin. `main` bleibt unter `lean/` unverändert. Nach `main` gemergt wird erst, wenn der Endsatz ohne `sorry` bewiesen ist und Justus den Merge freigibt.

**Aussagen ändern, Lücken, Fortschritt:** wie in Stufe 6 (Abschnitte „Aussagen ändern“, „Lücken“ und „Fortschritt nach Abbruchregel 2 in Stufe 6“), mit `stufe11` an der Stelle von `stufe6`. Vor dem Gerüst zählt als Fortschritt einer Runde, dass einer der Punkte 1, 2, 3 oder 5 des Tors neu vorliegt.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status, auch der Satz (K) nicht. Den Status geprüft erhält nur der Endsatz, nach 5.1, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem er liegt. Nichts aus Stufe 11 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert. Kein Agent reicht ein.

**Fertig, wenn:** der Endsatz nach 5.1 geprüft ist; oder das Tor nach Runde 2 nicht erreicht ist; oder das Budget erschöpft ist; oder Abbruchregel 2 greift; oder eine gemeldete Lücke am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet.

In Stufe 11 läuft kein unabhängiger Sucher. Fremdmodell: höchstens drei Anfragen, eine für die Wegprüfung und zwei für den Aussagen-Abgleich des Endsatzes (alle mit GPT 6.2 Sol). Abrufe aus dem Netz ohne geänderte Browser-Kennung. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier.

### Stufe 12: 3×2×8 in Lean

Beschlossen von Justus mit Version 0.14. Stufe 12 beginnt mit seiner Startnachricht, frühestens wenn `stufe11` nach `main` gemergt ist und `erkundung/astra-erweiterung-4/` auf `main` liegt. Sie sucht kein Verfahren mit 39 Produkten. Zum Ziel gehören keine anderen Formate und keine anderen Restklassen.

Ausgangslage: Der Satz der Stufe 11 gilt für k ≥ 2 (B-037). Für k = 1, also m = 8 und Länge 39, schließt der Satz (K) nur einen der drei Restfälle (`lean/prosa/s11_familie3_bauplan.md`, Abschnitt 13.2). Seither liegt Prosa von GPT 6.2 Sol vor, die alle Restfälle auszuschließen behauptet (`erkundung/astra-erweiterung-4/openrouter/antwort-sol.md`), dazu eine Nachrechnung von Hand aus einem Chat außerhalb des Projekts (`erkundung/astra-erweiterung-4/nachrechnung.md`). **Beides ist ungeprüft, hat keinen Status und gilt in dieser Stufe nicht als gegeben.** Die obere Schranke 40 ist die Formel von Hopcroft und Kerr; im Repo liegt dazu weder ein Verfahren noch ein Lean-Satz.

**Ziel.** Der Lean-Satz

```lean
theorem rank_three_two_eight_eq_40 (K : Type u) [Field K] : tensorRank K 3 2 8 = 40
```

in einer eigenen Aussagen-Datei nach dem Muster von `lean/MatMulRank/Challenge327.lean` (nur Lean-Kern und Mathlib, Block der gemeinsamen Definitionen zeichengleich), mit eigener Lösungsdatei und eigener Comparator-Konfiguration. Die Dateien der vier vorhandenen Aussagen bleiben unverändert, neue Aussagen stehen in neuen Dateien.

**Weg in sieben Gliedern:**

1. Vorhanden aus Stufe 11, dort für k ≥ 1 bewiesen: Rahmen, Restfälle, dim K″ = dim K′ + dim J³_0, und der Ausschluss des Restfalls mit dim V_0 = 1 durch (K). Aus (K2) und (K3) bleiben für m = 8, r = 39: der Fall dim V_0 = 0 mit |Y| = 30 und der Fall dim V_0 = 2 mit |Y| = 28 oder |Y| = 29
2. Allgemeine Bausteine, für alle m und r und jedes Verfahren mit (SC). Sei D der Raum der Paare (u, s) ∈ K′ × K′, für die b_0·u − s auf Y verschwindet. Für h ∈ D_N und λ ∈ K² seien ℓ = λ_1a_1 + λ_2a_2, c = λ_1c_1 + λ_2c_2 und F_λ(h) = (π(ℓh) − ℓπ(h) + ch, b_0π(ℓh) − (ℓb_0 + c)π(h)).
   - (D1) dim D = 2·dim K′ − |Y|
   - (D2) F_λ(h) liegt in D, und für F_λ(h) = (u, s) ist b_0u − s = c·(π(h) + b_0h)
   - (D3) Für v ∈ V_0 ist c²·v = c·u + ℓ·g − g′, mit (u, s) = F_λ(v), g = b_0u − s und g′ der entsprechende Ausdruck für F_λ(ℓv)
   - (D4) Für λ ≠ 0 ist die Multiplikation mit c auf D_N injektiv
3. (E0), für alle m und r: Ist |Y| = 2·dim K′, so ist 3·dim D_N ≤ m. Das schließt den Fall dim V_0 = 0
4. (E1), für alle m und r: Ist |Y| + 1 = 2·dim K′, so ist dim V_0 ≤ 1. Das schließt |Y| = 29
5. Hauptfall |Y| = 28: der Gleichheitsfall von (K2); D = U × U mit U = K′ ∩ K^Ω und dim U = 1; D_N = V_0 + a_1V_0 + a_2V_0; jede Faser in Ω hat ein Element, und ein Erzeuger von U ist auf ganz Ω ungleich null; b_0 ist auf Ω ohne Einschränkung paarweise verschieden; daraus ein Büschel X·R − S von Abbildungen D_N → K², das für elf Werte von X Rang höchstens 1 hat; daraus ein Widerspruch zu dim V_0 = 2. Der Bauplan zerlegt dieses Glied in Einzelschritte. Er darf den Basiswechsel durch eine stärkere Fassung des Rahmens ersetzen
6. Kern und untere Schranke: Über keinem unendlichen Körper gibt es ein Verfahren der Länge 39 mit (SC), (SN2), (FE). Daraus 40 ≤ R_K(⟨3,2,8⟩) über jedem Körper wie in den Stufen 8 und 11
7. Obere Schranke: ein Verfahren mit 40 Produkten und ganzzahligen Koeffizienten, abgelegt unter `verfahren/`, von den beiden vorhandenen Prüfprogrammen nach 5.2 bestätigt, und daraus ein Lean-Satz R_K(⟨3,2,8⟩) ≤ 40 über jedem Körper nach dem Muster von `lean/YangBounds/Upper3x2x7.lean`. Der Endsatz folgt aus Glied 6 und 7

**Tor nach Runde 2.** Die Runden 1 und 2 enthalten nur:

1. Den Bauplan in einem Stück (`lean/prosa/s12_328_bauplan.md`): alle Glieder mit Wortlaut, (D1) bis (D4), (E0) und (E1) für allgemeine m und r, Glied 5 in Einzelschritten, zu jeder Aussage das vorhandene Lean-Gegenstück oder „fehlt“
2. Eine Gegenprobe mit dem Rechner durch einen zweiten Subagenten, der den Bauplan, die Antwort von Sol und die Nachrechnung nicht sieht. Er erhält nur die Definitionen und den Wortlaut von (D1) bis (D4), (E0) und (E1) und rechnet sie exakt über ℚ an den Verfahren und Normalformen aus `erkundung/s10-01/gegenprobe.py` nach. Der Bericht nennt jeden Verstoß und sagt, an wie vielen Verfahren jede Voraussetzung überhaupt erfüllt war
3. (D1) bis (D4), (E0) und (E1) als Lean-Sätze ohne `sorry`, dazu der Ausschluss der beiden Nebenfälle aus Glied 3 und 4 für m = 8, r = 39
4. Die Wegprüfung von Glied 5 (siehe unten)
5. Die Aussagen-Datei, danach ihr Aussagen-Abgleich (ein Prüfer und ein Fremdmodell)
6. Das Verfahren mit 40 Produkten als Datei, von beiden Prüfprogrammen bestätigt

Liegt Punkt 3 am Ende von Runde 2 nicht ohne `sorry` auf `stufe12`, endet die Stufe mit Bericht. Dasselbe gilt, wenn bis dahin eine Lücke im Weg bestätigt und nicht geschlossen ist, oder wenn die Gegenprobe aus Punkt 2 einen Verstoß findet.

**Wegprüfung von Glied 5.** Zwei Leser, unabhängig voneinander, in Runde 1 oder 2: ein Prüfer und eine Anfrage an GPT 6.2 Astra mit hoher Denkstufe über die Bridge, als Batch. Astra und nicht Sol, weil die Vorlage von Sol stammt. Gegenstand ist Glied 5 in der Fassung des Bauplans mit den nötigen Definitionen und den Aussagen, die es aus den Gliedern 1 und 2 benutzt. Die Frage lautet nur: An welcher Stelle folgt ein Schritt nicht? Herkunft, erwünschtes Ergebnis, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Nennt ein Leser eine bestimmte Stelle, ist das eine gemeldete Lücke im Sinn dieser Stufe. Nennt keiner eine, ändert das keinen Status und ersetzt keinen Lean-Beweis. Justus hebt dafür die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ für diese beiden Leser auf.

**Nach dem Tor,** wie in Stufe 8: Gerüst aller noch fehlenden Aussagen des Bauplans mit `sorry`, der Endsatz ohne eigenes `sorry` aus ihnen zusammengesetzt, dann die Beweise. **Zusatz ohne Status:** der Satz 24k + 16 ≤ R_K(⟨3,2,5k+3⟩) für k ≥ 1 in der Projektbibliothek, zusammengesetzt aus dem Satz der Stufe 11 und Glied 6, in einer eigenen Datei, ohne die Dateien zu B-037 zu ändern.

**Zweig.** Sammelzweig `stufe12`, vom Orchestrator aus `main` angelegt und in die Workflows aufgenommen. Pull Requests, die Dateien unter `lean/`, `verfahren/` oder Workflows ändern, gehen dorthin. `main` bleibt unter `lean/` unverändert. Nach `main` gemergt wird erst, wenn der Endsatz ohne `sorry` bewiesen ist und Justus den Merge freigibt.

**Aussagen ändern, Lücken, Fortschritt:** wie in Stufe 6 (Abschnitte „Aussagen ändern“, „Lücken“ und „Fortschritt nach Abbruchregel 2 in Stufe 6“), mit `stufe12` an der Stelle von `stufe6`. Vor dem Gerüst zählt als Fortschritt einer Runde, dass einer der Punkte 1, 2, 3, 5 oder 6 des Tors neu vorliegt.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status, auch (D1) bis (D4), (E0), (E1), die untere und die obere Schranke nicht. Den Status geprüft erhält nur der Endsatz, nach 5.1, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem er liegt. Nichts aus Stufe 12 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert. Kein Agent reicht ein.

**Fertig, wenn:** der Endsatz nach 5.1 geprüft ist; oder das Tor nach Runde 2 nicht erreicht ist; oder das Budget erschöpft ist; oder Abbruchregel 2 greift; oder eine gemeldete Lücke am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet. Der Bericht nennt auch, welche Glieder ohne `sorry` vorliegen, wenn der Endsatz nicht erreicht ist.

In Stufe 12 läuft kein unabhängiger Sucher. Fremdmodell: höchstens drei Anfragen, eine an GPT 6.2 Astra für die Wegprüfung und zwei an GPT 6.2 Sol für den Aussagen-Abgleich des Endsatzes. Abrufe aus dem Netz ohne geänderte Browser-Kennung. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier.

### Stufe 13: Steigung 402/83 für ⟨3,2,m⟩ im Hauptbaum

Beschlossen von Justus mit Version 0.15. Stufe 13 beginnt mit seiner Startnachricht, frühestens wenn Version 0.15 auf `main` liegt. Sie überführt eine vorhandene Lean-Kette in den Hauptbaum `lean/` und prüft den Endsatz nach 5.1. Sie ist kein neuer Beweisangriff und sucht kein Verfahren. Zum Ziel gehören nicht: Yang + 1 für m = 9, 10, 11 oder 16, eine bessere Steigung als 402/83, andere Formate.

Ausgangslage: Außerhalb der Stufen liegt unter `erkundung/` eine Lean-Kette aus 17 Dateien vor, dazu eine Aussagen-Datei und eine Lösungsdatei (Liste unten, Bericht `erkundung/steigung-150-31/lean/paket-17/bericht-17.md`). Aus ihr soll 402·m ≤ 83·R_K(⟨3,2,m⟩) für jeden Körper K und jedes m folgen. Die Dateien wurden bisher nur für einzelne Läufe nach `lean/` kopiert und danach entfernt. Gebaut hat sie nur Claude Code in eigenen Sitzungen. Ein Lauf in Actions, ein Zweitlauf und Comparator fehlen. Zur Kette gehören Prosa (`erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md`, `chatgpt-gegenlesung-r43.md` im selben Ordner, `erkundung/steigung-bauplan/bauplan.md`), zwei Abgleiche durch ChatGPT (`chatgpt-abgleich-paket-17.md`, `chatgpt-definitionen-402-83.md`) und Lesenotizen eines Chats außerhalb des Projekts (`pruefung-*.md`). **Nichts davon ist geprüft, nichts davon hat einen Status, und nichts davon gilt in dieser Stufe als gegeben.** Der Abgleich der Aussagen-Datei durch ChatGPT zählt nicht als Urteil nach 5.1: ChatGPT hat am Beweisweg mitgeschrieben und kannte die Herkunft der Lean-Fassung.

**Ziel.** Der Lean-Satz

```lean
theorem rank_three_two_slope_402_83 (K : Type u) [Field K] (m : ℕ) :
    402 * m ≤ 83 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, in der Aussagen-Datei `lean/MatMulRank/ChallengeSlope40283.lean` nach dem Muster von `lean/MatMulRank/Challenge328.lean` (nur Lean-Kern und Mathlib, Block der gemeinsamen Definitionen zeichengleich), mit der Lösungsdatei `lean/MatMulRank/SolutionSlope40283.lean` und eigener Comparator-Konfiguration. Ziel ist genau dieser eine Satz. Die Dateien der fünf vorhandenen Aussagen bleiben unverändert, neue Aussagen stehen in neuen Dateien.

**Portierung.** Die 19 Dateien kommen zeichengleich nach `lean/`:

| Quelle unter `erkundung/` | Ziel unter `lean/` |
|---|---|
| `steigung-bauplan/paket-a/SlopePolynomial.lean` | `YangBounds/SlopePolynomial.lean` |
| `steigung-bauplan/paket-b/SlopeFrame.lean` | `YangBounds/SlopeFrame.lean` |
| `steigung-bauplan/paket-d/SlopeErrorSpace.lean` | `YangBounds/SlopeErrorSpace.lean` |
| `steigung-bauplan/paket-e/SlopeMovingRelations1.lean` | `YangBounds/SlopeMovingRelations1.lean` |
| `steigung-bauplan/paket-f/SlopeDimensionsIntegrated.lean` | `YangBounds/SlopeDimensions.lean` |
| `steigung-150-31/lean/paket-1/SlopeBrentFixed.lean` | `YangBounds/SlopeBrentFixed.lean` |
| `steigung-150-31/lean/paket-2/SlopeBrentMoving.lean` | `YangBounds/SlopeBrentMoving.lean` |
| `steigung-150-31/lean/paket-3/SlopeQuadratic.lean` | `YangBounds/SlopeQuadratic.lean` |
| `steigung-150-31/lean/paket-4/SlopeQuadraticBound.lean` | `YangBounds/SlopeQuadraticBound.lean` |
| `steigung-150-31/lean/paket-5/SlopeGrowth.lean` | `YangBounds/SlopeGrowth.lean` |
| `steigung-150-31/lean/paket-6/SlopeGrowthTwo.lean` | `YangBounds/SlopeGrowthTwo.lean` |
| `steigung-150-31/lean/paket-6/SlopeFiberK52.lean` | `YangBounds/SlopeFiberK52.lean` |
| `steigung-150-31/lean/paket-11/SlopeHasse.lean` | `YangBounds/SlopeHasse.lean` |
| `steigung-150-31/lean/paket-13/SlopeOmega.lean` | `YangBounds/SlopeOmega.lean` |
| `steigung-150-31/lean/paket-14/SlopeRestProfiles.lean` | `YangBounds/SlopeRestProfiles.lean` |
| `steigung-150-31/lean/paket-14/SlopeTwentyOne.lean` | `YangBounds/SlopeTwentyOne.lean` |
| `steigung-150-31/lean/paket-17/SlopeKappa.lean` | `YangBounds/SlopeKappa.lean` |
| `steigung-150-31/lean/paket-17/ChallengeSlope40283.lean` | `MatMulRank/ChallengeSlope40283.lean` |
| `steigung-150-31/lean/paket-17/SolutionSlope40283.lean` | `MatMulRank/SolutionSlope40283.lean` |

- Ausgangsstand ist `main` bei `42fbe80`. Der Orchestrator hält die SHA-256-Summen der 19 Quelldateien im Start-Eintrag fest. Weicht eine Quelldatei beim Anlegen des Sammelzweigs von diesem Stand ab, hält er an und fragt
- Nichts wird gekürzt, umbenannt oder überarbeitet. Kürzen und Überarbeiten der Kette gehören nicht zur Stufe
- Verlangt der Bau im Hauptbaum eine Änderung an einer der 19 Dateien, ist das eine Abweichung (siehe unten). Keine eigenen Axiome, kein `native_decide`
- Ein Schritt im Workflow vergleicht jede der 19 Dateien unter `lean/` mit ihrer Quelle und meldet jede Abweichung. Der Schritt, der den Block der gemeinsamen Definitionen vergleicht, prüft auch die neue Aussagen-Datei
- Die Kette enthält mehr, als der Endsatz braucht, darunter `YangBounds.lower_bound_slope_150_31` und `YangBounds.lower_bound_yang_plus_one_seventeen_all`. Diese Sätze kommen als Zwischenaussagen mit. Sie erhalten keinen Status und keine eigene Aussagen-Datei. Die Aussagen- und Lösungsdateien aus Paket 14 werden nicht portiert
- Ein Portierungsauftrag darf die Dateien unter `lean/` und `.github/` ändern, die sein Auftrag nennt. Seine Zieldatei ist sein Bericht. Die Anforderungen aus `palomar/ANFORDERUNGEN.md` gelten für alle neuen Lean-Dateien

**Wegdatei.** `lean/prosa/s13_steigung_weg.md` enthält den Beweisweg zum Endsatz in einem Stück: Körperwechsel und bewegter Rahmen, die Räume und Abbildungen, die Defekte mit den beiden Dimensionsidentitäten, die gute Richtung, das Lemma R43, die Ungleichung Q19 ohne Halbierung, die Elimination bis 402·m ≤ 83·r und die Rangbrücke. Zu jedem Schritt stehen Wortlaut, Beweis in Prosa und Name und Datei der Lean-Aussage. Quellen sind `claudecode-606-char2.md` §2.3, `chatgpt-gegenlesung-r43.md` §0, §1, §5 und §6, `erkundung/steigung-bauplan/bauplan.md` §3 bis §7 und die Kettendateien. Weicht die Prosa von einer Lean-Aussage ab, steht die Abweichung in der Wegdatei. Maßgeblich ist Lean. Die Wegdatei setzt keinen Status.

**Tor nach Runde 2.** Die Runden 1 und 2 enthalten nur:

1. Die Portierung: Die 17 Kettendateien liegen auf `stufe13`, der Bau in Actions ist grün und ohne `sorry`, und der Axiom-Bericht zeigt für `YangBounds.lower_bound_slope_402_83` nur Standard-Axiome
2. Die Aussagen-Datei, die Lösungsdatei und die Comparator-Konfiguration auf `stufe13`, danach den Aussagen-Abgleich (siehe unten)
3. Die Wegdatei
4. Die Wegprüfung (siehe unten)
5. Die Literaturwache nach Abschnitt 7 mit einer Zusatzfrage: Ist für ⟨3,2,m⟩ oder ⟨n,2,m⟩ eine untere Schranke für den Rang bekannt, deren Steigung in m über 24/5 liegt? Vorarbeit ohne Status: `erkundung/radar/` und `erkundung/literatur/`. Nennt eine fremde Arbeit eine Steigung von mindestens 402/83, gilt Abbruchregel 3

Liegt Punkt 1 am Ende von Runde 2 nicht vor, endet die Stufe mit Bericht.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, an der Aussagen-Datei auf `stufe13`: ein Prüfer und eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe über die Bridge, als Batch. Herkunft, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Die Aussage des Endsatzes wird nicht geändert. Bestätigt ein Leser den Abgleich nicht, hält der Orchestrator an und berichtet. Eine zweite Anfrage an Sol gibt es nur, wenn sich die Aussagen-Datei nach dem ersten Abgleich ändert.

**Wegprüfung.** Zwei Leser, unabhängig voneinander: ein Prüfer und eine Anfrage an GPT 6.2 Astra mit hoher Denkstufe über die Bridge, als Batch. Gegenstand ist die Wegdatei. Die Frage lautet nur: An welcher Stelle folgt ein Schritt nicht? Herkunft, erwünschtes Ergebnis, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Nennt ein Leser eine bestimmte Stelle, vergleicht ein Auftrag der nächsten Runde sie mit der Lean-Aussage des Schritts und berichtigt die Wegdatei oder hält fest, warum die Stelle trägt. Die Wegprüfung ändert keinen Status. Sie gehört nicht zur Bedingung des Tors und beendet die Stufe nicht, denn den Beweis prüft Lean. Justus hebt dafür die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ für diese beiden Leser auf.

**Positivlisten.** Jeder Prüfer bekommt eine Positivliste nach Abschnitt 4. Die Abgleiche durch ChatGPT, die Lesenotizen `pruefung-*.md`, die Berichte der Pakete und `erkundung/lage-n2m.md` stehen auf keiner Positivliste.

**Schlusslauf.** Auf einem Commit von `stufe13` laufen Bau, Axiom-Bericht, Zweitlauf und Comparator, dazu der Vergleich der 19 Dateien mit ihren Quellen. Das Paar aus Aussagen- und Lösungsdatei steht in der Schleife des Comparators, mit Gegenprobe. Zum Schlusslauf gehört die **Abhängigkeitsliste** `lean/prosa/s13_abhaengigkeiten.md`: eine von Lean erzeugte Liste der Deklarationen aus `YangBounds` und `MatMulRank`, von denen der Endsatz abhängt, nach Dateien geordnet, mit dem Programm, das sie erzeugt hat, und je Kettendatei der Zahl der benutzten und der nicht benutzten Deklarationen. Sie setzt keinen Status und ändert keine Lean-Datei.

**Zweig.** Sammelzweig `stufe13`, vom Orchestrator aus `main` angelegt und in die Workflows aufgenommen. Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen dorthin. `main` bleibt unter `lean/` unverändert. Das gilt während der Stufe auch für Arbeiten außerhalb der Stufen. Ändert sich `lean/` auf `main` doch, weil Justus es freigegeben hat, mergt der Orchestrator `main` nach `stufe13` und wiederholt Bau, Zweitlauf und Comparator. Nach `main` gemergt wird erst, wenn der Endsatz nach 5.1 geprüft ist und Justus den Merge freigibt. Einen Merge von `stufe13` nach `main` gibt nur Justus frei.

**Laufende Erkundung.** Außerhalb der Stufen laufen Arbeiten unter `erkundung/` weiter, etwa Lean-Paket 16, die Restfälle und die Suche nach einer besseren Steigung. Die Stufe ändert keine Datei unter `erkundung/`. Ergebnisse der Erkundung gelten in der Stufe nicht als gegeben und ändern ihr Ziel nicht. Eine bessere Steigung aus der Erkundung ist kein Fall von Abbruchregel 3 und nicht Teil der Stufe 13.

**Abweichungen und Fortschritt.** Eine Abweichung liegt vor, wenn eine der 19 Dateien unter `lean/` nicht zeichengleich mit ihrer Quelle ist oder nicht baut, oder wenn der Bau in Actions ein `sorry`, ein eigenes Axiom oder ein anderes als die Standard-Axiome zeigt. Die Meldung steht mit Begründung in einer Datei. In der nächsten Runde bekommt ein Auftrag die Abweichung zum Beheben. Geschlossen ist sie, wenn der Bau grün ist und jede Änderung mit altem und neuem Wortlaut im Bericht des Auftrags und im Logbuch steht. Aussagen und Definitionen der Kette dürfen dabei nur geändert werden, wenn der Bau es verlangt. Als Fortschritt einer Runde nach Abbruchregel 2 zählt nur: Einer der Punkte 1 bis 4 des Tors liegt neu vor; oder eine Abweichung wird neu gemeldet oder geschlossen; oder der Schlusslauf ist auf einem Commit grün.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status, auch R43 und die mitportierten Sätze zu 150/31 und zu m ≥ 17 nicht. Den Status geprüft erhält nur der Endsatz, nach 5.1, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem er liegt. Nichts aus Stufe 13 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert. Kein Agent reicht ein. Über einen Eintrag bei einem Register entscheidet Justus nach der Stufe.

**Fertig, wenn:** der Endsatz nach 5.1 geprüft ist; oder das Tor nach Runde 2 nicht erreicht ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 2 oder 3 greift; oder eine gemeldete Abweichung am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet. Der Bericht nennt auch, ob Wegdatei, Wegprüfung und Abhängigkeitsliste vorliegen.

In Stufe 13 läuft kein unabhängiger Sucher. Fremdmodell: höchstens drei Anfragen, eine an GPT 6.2 Astra für die Wegprüfung und zwei an GPT 6.2 Sol für den Aussagen-Abgleich des Endsatzes. Abrufe aus dem Netz ohne geänderte Browser-Kennung. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier.

### Stufe 14: Yang + 1 ab m = 12 und Steigung 1647/340 für ⟨3,2,m⟩ im Hauptbaum

Beschlossen von Justus mit Version 0.16. Stufe 14 beginnt mit seiner Startnachricht, frühestens wenn Version 0.16 auf `main` liegt. Sie überführt vorhandene Lean-Dateien in den Hauptbaum `lean/` und prüft zwei Endsätze nach 5.1. Sie ist kein neuer Beweisangriff und sucht kein Verfahren. Zum Ziel gehören nicht: Yang + 1 für m = 9, 10 oder 11, die Fälle m = 7 und 8, eine bessere Steigung als 1647/340, die Steigung 606/125 (sie gilt nur bei 2 ≠ 0), andere Formate.

Ausgangslage: Stufe 13 ist beendet, B-039 ist geprüft, und die 17 Kettendateien liegen seit dem Merge von `stufe13` (Pull Request 629, Merge `adff120`) unter `lean/YangBounds/`. Außerhalb der Stufen liegen unter `erkundung/steigung-150-31/lean/` neun weitere Lean-Dateien und Paket 19 mit Bündeldatei, Aussagen-Datei, Lösungsdatei und Comparator-Konfiguration (Liste unten, Berichte `paket-18/bericht-18.md` und `paket-19/bericht-19.md`, Vorarbeit `erkundung/stufe14-vorbereitung.md`). Gebaut hat sie nur Claude Code in eigenen Sitzungen. Ein Lauf in Actions, ein Zweitlauf und Comparator fehlen. Dazu gehören Prosa unter `erkundung/steigung-150-31/quadratisch/` und `erkundung/char2-allgemein/`, Abgleiche und Gegenlesungen durch ChatGPT und Antigravity (`chatgpt-abgleich-paket-18.md`, `chatgpt-abgleich-paket-19.md`, `antigravity-gegenlesung-ecke.md`, `paket-16/antigravity-abgleich-paket-16.md`) und Lesenotizen eines Chats außerhalb des Projekts (`pruefung-*.md`). **Nichts davon ist geprüft, nichts davon hat einen Status, und nichts davon gilt in dieser Stufe als gegeben.** Der Abgleich der Aussagen-Datei durch ChatGPT zählt nicht als Urteil nach 5.1. Als gegeben gelten nur die geprüften Sätze des Hauptbaums, hier B-036 und B-037, die der Bündelsatz benutzt.

**Ziel.** Die beiden Lean-Sätze

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m

theorem rank_three_two_slope_1647_340 (K : Type u) [Field K] (m : ℕ) :
    1647 * m ≤ 340 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, in der einen Aussagen-Datei `lean/MatMulRank/ChallengeBundle.lean` nach dem Muster von `lean/MatMulRank/Challenge328.lean` (nur Lean-Kern und Mathlib, Block der gemeinsamen Definitionen zeichengleich), mit der Lösungsdatei `lean/MatMulRank/SolutionBundle.lean` und der einen Comparator-Konfiguration `lean/comparatorBundle.json`, die beide Namen in `theorem_names` führt. Ziel sind genau diese zwei Sätze. Die Dateien der sechs vorhandenen Aussagen bleiben unverändert, auch die zu B-039.

**Charakteristik 2.** Beide Sätze gelten für jeden Körper, Charakteristik 2 eingeschlossen. Die Aussagen-Datei enthält keine Annahme an die Charakteristik, weder als Voraussetzung noch als Instanz.

- Sechs der neun neuen Dateien (Paket 16) behandeln m = 16, getrennt nach 2 ≠ 0 und Charakteristik 2. Auch B-036 und B-037 gelten über jedem Körper
- Zwischenaussagen, die 2 ≠ 0 voraussetzen, kommen mit, etwa `YangBounds.lower_bound_yang_plus_one_sixteen`. Sie gelten nur unter dieser Voraussetzung und werden nirgends als Aussage über jedem Körper geführt
- Die Leser des Aussagen-Abgleichs prüfen ausdrücklich, dass beide Sätze ohne Annahme an die Charakteristik formuliert sind
- Zum Schlusslauf gehört eine Probe, die beide Sätze der Lösungsdatei auf `ZMod 2` und `ZMod 3` anwendet (Vorbild: Abschnitt „Probe über ZMod 2 und ZMod 3“ in `bericht-19.md`). Sie liegt unter `.github/scripts/`, nicht unter `lean/`, und läuft als Schritt im Workflow. Sie setzt keinen Status. Läuft sie nicht durch, hält der Orchestrator an und fragt Justus

**Portierung.** Die 13 Dateien kommen zeichengleich nach `lean/`:

| Quelle unter `erkundung/steigung-150-31/lean/` | Ziel unter `lean/` |
|---|---|
| `paket-12/YangPlusOneAnyChar.lean` | `YangBounds/YangPlusOneAnyChar.lean` |
| `paket-15/SlopeFifteen.lean` | `YangBounds/SlopeFifteen.lean` |
| `paket-16/SlopeSixteen.lean` | `YangBounds/SlopeSixteen.lean` |
| `paket-16/SlopeSixteenCharTwo.lean` | `YangBounds/SlopeSixteenCharTwo.lean` |
| `paket-16/SlopeSixteenCharTwoClose.lean` | `YangBounds/SlopeSixteenCharTwoClose.lean` |
| `paket-16/SlopeSixteenCharTwoWzero.lean` | `YangBounds/SlopeSixteenCharTwoWzero.lean` |
| `paket-16/SlopeSixteenCharTwoYline.lean` | `YangBounds/SlopeSixteenCharTwoYline.lean` |
| `paket-16/SlopeSixteenCharTwoWzeroR1.lean` | `YangBounds/SlopeSixteenCharTwoWzeroR1.lean` |
| `paket-18/SlopePairSpace.lean` | `YangBounds/SlopePairSpace.lean` |
| `paket-19/YangPlusOneBundle.lean` | `MatMulRank/YangPlusOneBundle.lean` |
| `paket-19/ChallengeBundle.lean` | `MatMulRank/ChallengeBundle.lean` |
| `paket-19/SolutionBundle.lean` | `MatMulRank/SolutionBundle.lean` |
| `paket-19/comparatorBundle.json` | `comparatorBundle.json` |

- Ausgangsstand ist `main` bei `a8c9f1e`. Der Orchestrator hält die SHA-256-Summen der 13 Quelldateien im Start-Eintrag fest. Weicht eine Quelldatei beim Anlegen des Sammelzweigs von diesem Stand ab, hält er an und fragt
- Nichts wird gekürzt, umbenannt oder überarbeitet. Die 17 Kettendateien aus Stufe 13 und alle übrigen Dateien unter `lean/` bleiben unverändert
- Der Bündelsatz bleibt in der Form von Paket 19: im Namensraum `MatMulRank`, mit den Sätzen `MatMulRank.lower_bound_family` (B-036) und `MatMulRank.lower_bound_family3` (B-037) aus den Lösungsdateien des Hauptbaums
- Verlangt der Bau im Hauptbaum eine Änderung an einer der 13 Dateien, ist das eine Abweichung (siehe unten). Keine eigenen Axiome, kein `native_decide`
- Ein Schritt im Workflow vergleicht jede der 13 Dateien unter `lean/` mit ihrer Quelle und meldet jede Abweichung. Der Vergleich der 19 Dateien aus Stufe 13 bleibt bestehen. Der Schritt, der den Block der gemeinsamen Definitionen vergleicht, prüft auch die neue Aussagen-Datei
- Die neuen Dateien enthalten mehr, als die Endsätze brauchen, darunter `YangBounds.lower_bound_yang_plus_one_small_any`. Solche Sätze kommen als Zwischenaussagen mit. Sie erhalten keinen Status und keine eigene Aussagen-Datei. Die Dateien `*Probe.lean` aus Paket 16 und die Aussagen- und Lösungsdateien der Pakete 12, 15, 16 und 18 werden nicht portiert
- Ein Portierungsauftrag darf die Dateien unter `lean/` und `.github/` ändern, die sein Auftrag nennt. Der Auftrag nennt die Workflows und `.github/scripts/lean_report.py` ausdrücklich, wenn sie angepasst werden müssen. Seine Zieldatei ist sein Bericht. Die Anforderungen aus `palomar/ANFORDERUNGEN.md` gelten für alle neuen Lean-Dateien

**Wegdateien.** Es gibt zwei. Weicht die Prosa von einer Lean-Aussage ab, steht die Abweichung in der Wegdatei. Maßgeblich ist Lean. Die Wegdateien setzen keinen Status.

- `lean/prosa/s14_steigung_weg.md` setzt `lean/prosa/s13_steigung_weg.md` fort und enthält den Weg von dort bis 1647·m ≤ 340·r: den kleineren Paarraum, den linearen Schnitt (N1), das Zertifikat und die Rangbrücke. Zu jedem Schritt stehen Wortlaut, Beweis in Prosa und Name und Datei der Lean-Aussage. Quellen sind `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` §0 bis §5 und Anhang A, `paket-18/bericht-18.md` (Abschnitt „Abweichungen“) und `YangBounds/SlopePairSpace.lean`
- `lean/prosa/s14_yang_plus_one_uebersicht.md` enthält den Beweis des Bündelsatzes in einem Stück: die Fallunterscheidung nach m mod 5, je Restklasse den benutzten Lean-Satz mit Datei, die Umrechnungen für B-036 und B-037 und den Nachweis, dass jedes m ≥ 12 erfasst ist. Je Restklasse nennt sie, wo Charakteristik 2 eigens behandelt wird, und verweist auf die Prosa unter `erkundung/`. Sie ersetzt keine Beweisprosa der einzelnen Restklassen

**Tor nach Runde 2.** Die Runden 1 und 2 enthalten nur:

1. Die Portierung: Die neun neuen Dateien unter `YangBounds/` und `MatMulRank/YangPlusOneBundle.lean` liegen auf `stufe14`, der Bau in Actions ist grün und ohne `sorry`, und der Axiom-Bericht zeigt für `YangBounds.lower_bound_slope_1647_340` und `MatMulRank.yang_plus_one_from_twelve` nur Standard-Axiome
2. Die Aussagen-Datei, die Lösungsdatei und die Comparator-Konfiguration auf `stufe14`, danach den Aussagen-Abgleich (siehe unten)
3. Die beiden Wegdateien
4. Die Wegprüfung (siehe unten)
5. Die Literaturwache nach Abschnitt 7 mit einer Zusatzfrage: Ist für das Format ⟨3,2,m⟩ eine untere Schranke für den Rang bekannt, die für ein m ≥ 12 über ⌈(24m+2)/5⌉ liegt oder deren Steigung in m über 24/5 liegt, und über welchen Körpern? Vorarbeit ohne Status: `erkundung/radar/` und `erkundung/literatur/`

Liegt Punkt 1 am Ende von Runde 2 nicht vor, endet die Stufe mit Bericht.

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit für das Format ⟨3,2,m⟩ selbst einen der beiden Endsätze oder eine stärkere Aussage enthält: 24m + 7 ≤ 5·R für jedes m ≥ 12 über jedem Körper, oder eine untere Schranke mit Steigung von mindestens 1647/340 über jedem Körper. Dem steht eine Aussage gleich, aus der das für n = 3 folgt. Schranken für ⟨n,2,m⟩ mit n ≥ 4 sind kein solcher Fall, denn untere Schranken für das größere Format geben nichts für ⟨3,2,m⟩ her. Deckt ein Fund nur einen Teil ab, etwa einzelne m oder nur bestimmte Körper, hält der Orchestrator an und fragt Justus.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, an der Aussagen-Datei auf `stufe14`: ein Prüfer und eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe über die Bridge, als Batch. Jeder Leser urteilt über beide Sätze je für sich. Herkunft, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Die Aussagen der Endsätze werden nicht geändert. Bestätigt ein Leser den Abgleich für einen der beiden Sätze nicht, hält der Orchestrator an und berichtet. Eine zweite Anfrage an Sol gibt es nur, wenn sich die Aussagen-Datei nach dem ersten Abgleich ändert.

Für die Gültigkeit nach 5.4 gilt in dieser Stufe die Entscheidung von Justus vom 06.12.2026 (Logbuch, 22:02:02 UTC): Weiß ein Prüfer aus der eingeblendeten `CLAUDE.md`, dass ein Satz zum Ziel der Stufe gehört, macht das seinen Aussagen-Abgleich nicht ungültig, wenn er es offenlegt. Ungültig bleibt der Abgleich, wenn der Prüfer vorher ein Urteil zur selben Frage gesehen hat. Der Prüfer liest keine Job-Logs. Dass die gelesene Datei die gebaute ist, stellt der Orchestrator über die Prüfsumme fest.

**Wegprüfung.** Zwei Leser, unabhängig voneinander: ein Prüfer und eine Anfrage an GPT 6.2 Astra mit hoher Denkstufe über die Bridge, als Batch. Gegenstand sind die beiden Wegdateien, dazu `lean/prosa/s13_steigung_weg.md` als Grundlage der ersten. Die Frage lautet nur: An welcher Stelle folgt ein Schritt nicht? Herkunft, erwünschtes Ergebnis, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Nennt ein Leser eine bestimmte Stelle, vergleicht ein Auftrag der nächsten Runde sie mit der Lean-Aussage des Schritts und berichtigt die Wegdatei oder hält fest, warum die Stelle trägt. Die Wegprüfung erstreckt sich nicht auf die Beweise der einzelnen Restklassen von Yang + 1. Sie ändert keinen Status. Sie gehört nicht zur Bedingung des Tors und beendet die Stufe nicht, denn den Beweis prüft Lean. Justus hebt dafür die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ für diese beiden Leser auf.

**Positivlisten.** Jeder Prüfer bekommt eine Positivliste nach Abschnitt 4. Die Abgleiche und Gegenlesungen durch ChatGPT und Antigravity, die Lesenotizen `pruefung-*.md`, die Berichte der Pakete, `erkundung/stufe14-vorbereitung.md`, `erkundung/begleitchat-uebergabe.md` und `erkundung/lage-n2m.md` stehen auf keiner Positivliste.

**Schlusslauf.** Auf einem Commit von `stufe14` laufen Bau, Axiom-Bericht, Zweitlauf und Comparator, dazu der Vergleich der 13 Dateien mit ihren Quellen und die Probe über `ZMod 2` und `ZMod 3`. Das Paar aus Aussagen- und Lösungsdatei steht in der Schleife des Comparators, mit beiden Namen und mit Gegenprobe. Zum Schlusslauf gehört die **Abhängigkeitsliste** `lean/prosa/s14_abhaengigkeiten.md`: je Endsatz eine von Lean erzeugte Liste der Deklarationen aus `YangBounds` und `MatMulRank`, von denen er abhängt, nach Dateien geordnet, mit dem Programm, das sie erzeugt hat, und je Datei der Zahl der benutzten und der nicht benutzten Deklarationen. Sie setzt keinen Status und ändert keine Lean-Datei.

**Zweig.** Sammelzweig `stufe14`, vom Orchestrator aus `main` angelegt und in die Workflows aufgenommen. Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen dorthin. `main` bleibt unter `lean/` unverändert. Das gilt während der Stufe auch für Arbeiten außerhalb der Stufen. Ändert sich `lean/` auf `main` doch, weil Justus es freigegeben hat, mergt der Orchestrator `main` nach `stufe14` und wiederholt Bau, Zweitlauf und Comparator. Nach `main` gemergt wird erst, wenn beide Endsätze nach 5.1 geprüft sind und Justus den Merge freigibt. Einen Merge von `stufe14` nach `main` gibt nur Justus frei.

**Laufende Erkundung.** Außerhalb der Stufen laufen Arbeiten unter `erkundung/` weiter, etwa zu m = 9, 10 und 11 und zu einer besseren Steigung. Die Stufe ändert keine Datei unter `erkundung/`. Ergebnisse der Erkundung gelten in der Stufe nicht als gegeben und ändern ihr Ziel nicht. Eine bessere Steigung aus der Erkundung ist kein Fall von Abbruchregel 3 und nicht Teil der Stufe 14.

**Abweichungen und Fortschritt.** Eine Abweichung liegt vor, wenn eine der 13 Dateien unter `lean/` nicht zeichengleich mit ihrer Quelle ist oder nicht baut, oder wenn der Bau in Actions ein `sorry`, ein eigenes Axiom oder ein anderes als die Standard-Axiome zeigt. Die beiden gewollten `sorry` der Aussagen-Datei zählen nicht. Die Meldung steht mit Begründung in einer Datei. In der nächsten Runde bekommt ein Auftrag die Abweichung zum Beheben. Geschlossen ist sie, wenn der Bau grün ist und jede Änderung mit altem und neuem Wortlaut im Bericht des Auftrags und im Logbuch steht. Aussagen und Definitionen der neuen Dateien dürfen dabei nur geändert werden, wenn der Bau es verlangt. Als Fortschritt einer Runde nach Abbruchregel 2 zählt nur: Einer der Punkte 1 bis 4 des Tors liegt neu vor; oder eine Abweichung wird neu gemeldet oder geschlossen; oder der Schlusslauf ist auf einem Commit grün.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status, auch der Schnitt (N1), der Bündelsatz `MatMulRank.yang_plus_one_from_twelve` und die Sätze der einzelnen Restklassen nicht. Den Status geprüft erhalten nur die beiden Endsätze, jeder für sich, nach 5.1, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem sie liegen. Nichts aus Stufe 14 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert. Kein Agent reicht ein. Beide Sätze stehen in einer Aussagen-Datei mit einer Comparator-Konfiguration, damit sie ein Eintrag bei einem Register sein können. Ob es dazu kommt, entscheidet Justus nach der Stufe.

**Fertig, wenn:** beide Endsätze nach 5.1 geprüft sind; oder das Tor nach Runde 2 nicht erreicht ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 2 oder 3 greift; oder eine gemeldete Abweichung am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet. Der Bericht nennt auch, ob Wegdateien, Wegprüfung, Abhängigkeitsliste und Probe vorliegen.

In Stufe 14 läuft kein unabhängiger Sucher. Threads zählen für das Budget wie Subagenten. Fremdmodell: höchstens drei Anfragen, eine an GPT 6.2 Astra für die Wegprüfung und zwei an GPT 6.2 Sol für den Aussagen-Abgleich der Endsätze. Abrufe aus dem Netz ohne geänderte Browser-Kennung. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier.

### Stufe 15: Steigung 63/13 für ⟨3,2,m⟩ im Hauptbaum, gebündelt mit Yang + 1 ab m = 12

Beschlossen von Justus mit Version 0.17. Stufe 15 beginnt mit seiner Startnachricht, frühestens wenn Version 0.17 auf `main` liegt. Sie überführt vorhandene Lean-Dateien in den Hauptbaum `lean/`, prüft einen neuen Endsatz nach 5.1 und stellt ihn mit dem geprüften Satz B-040 in eine gemeinsame Aussagen-Datei. Sie ist kein neuer Beweisangriff und sucht kein Verfahren. Zum Ziel gehören nicht: eine bessere Steigung als 63/13, die Steigungen 606/125 und 1392/287, Aussagen, die nur bei 2 ≠ 0 gelten, Yang + 1 für m = 9, 10 oder 11, die Fälle m = 7 und 8, andere Formate.

Ausgangslage: Stufe 14 ist beendet, B-040 und B-041 sind geprüft, und die 13 Dateien liegen seit dem Merge von `stufe14` (Pull Request 676, Merge `bc7d252`) unter `lean/`. Außerhalb der Stufen liegen unter `erkundung/steigung-150-31/lean/` sechs weitere Lean-Dateien aus den Paketen 20 bis 24 (Liste unten, Berichte `paket-20/bericht-20.md` bis `paket-24/bericht-24.md`). Gebaut hat sie nur Claude Code in eigenen Sitzungen, mit von Hand eingebundener Toolchain. Ein Lauf in Actions, ein Zweitlauf, eine Aussagen-Datei und Comparator fehlen. Dazu gehören Prosa unter `erkundung/char2-allgemein/` (`chatgpt-diagonalkern-2.md`, `opus-kette-63-13.md`, `bauplan-rueckkehrkette.md`), Gegenlesungen durch Opus und ChatGPT (`opus-gegenlesung-ret.md`, `chatgpt-gegenlesung-bauplan.md`) und Lesenotizen eines Chats außerhalb des Projekts (`pruefung-*.md`). **Nichts davon ist geprüft, nichts davon hat einen Status, und nichts davon gilt in dieser Stufe als gegeben.** Als gegeben gelten nur die geprüften Sätze des Hauptbaums, hier B-040. Der Bündelsatz `MatMulRank.yang_plus_one_from_twelve`, über den die neue Lösungsdatei den Satz zu Yang + 1 erneut herleitet, bleibt eine Zwischenaussage ohne Status; ihn prüft Lean im Schlusslauf mit.

**Ziel.** Die beiden Lean-Sätze

```lean
theorem rank_three_two_yang_plus_one (K : Type u) [Field K] (m : ℕ) (hm : 12 ≤ m) :
    24 * m + 7 ≤ 5 * tensorRank K 3 2 m

theorem rank_three_two_slope_63_13 (K : Type u) [Field K] (m : ℕ) :
    63 * m ≤ 13 * tensorRank K 3 2 m
```

im Namensraum `MatMulRank`, in der einen Aussagen-Datei `lean/MatMulRank/ChallengeBundle6313.lean` nach dem Muster von `lean/MatMulRank/ChallengeBundle.lean` (nur Lean-Kern und Mathlib, Block der gemeinsamen Definitionen zeichengleich), mit der Lösungsdatei `lean/MatMulRank/SolutionBundle6313.lean` und der einen Comparator-Konfiguration `lean/comparatorBundle6313.json`, die beide Namen in `theorem_names` führt. Neu ist nur der zweite Satz. Der erste ist B-040 und steht zeichengleich wie in `ChallengeBundle.lean`. Beide stehen in einer Datei, damit sie ein Eintrag bei einem Register sein können. Die sieben vorhandenen Aussagen-Dateien bleiben unverändert.

**Charakteristik 2.** Beide Sätze gelten für jeden Körper, Charakteristik 2 eingeschlossen. Die Aussagen-Datei enthält keine Annahme an die Charakteristik, weder als Voraussetzung noch als Instanz.

- Die Kette trennt im Beweis nach 2 ≠ 0 (Paket 20) und 2 = 0 (Pakete 21 bis 24)
- Zwischenaussagen mit einer Annahme an die Charakteristik kommen mit, etwa `YangBounds.lower_bound_slope_63_13_ne_two` und `slope_63_13_moving_two`. Sie gelten nur unter ihrer Voraussetzung und werden nirgends als Aussage über jedem Körper geführt
- Die Leser des Aussagen-Abgleichs prüfen ausdrücklich, dass beide Sätze ohne Annahme an die Charakteristik formuliert sind
- Zum Schlusslauf gehört eine Probe, die beide Sätze der Lösungsdatei auf `ZMod 2` und `ZMod 3` anwendet (Vorbild: `.github/scripts/s14_probe.lean`). Sie liegt als `.github/scripts/s15_probe.lean` vor, nicht unter `lean/`, und läuft als Schritt im Workflow. Sie setzt keinen Status. Läuft sie nicht durch, hält der Orchestrator an und fragt Justus

**Portierung.** Die sechs Dateien kommen zeichengleich nach `lean/`, in dieser Bau-Reihenfolge:

| Quelle unter `erkundung/steigung-150-31/lean/` | Ziel unter `lean/` |
|---|---|
| `paket-20/SlopeSixtyThree.lean` | `YangBounds/SlopeSixtyThree.lean` |
| `paket-20/SlopeSixtyThreeCharTwo.lean` | `YangBounds/SlopeSixtyThreeCharTwo.lean` |
| `paket-21/SlopeConstantInputs.lean` | `YangBounds/SlopeConstantInputs.lean` |
| `paket-22/SlopeQuotientKappa.lean` | `YangBounds/SlopeQuotientKappa.lean` |
| `paket-23/SlopeQuadraticReturn.lean` | `YangBounds/SlopeQuadraticReturn.lean` |
| `paket-24/SlopeSixtyThreeFinal.lean` | `YangBounds/SlopeSixtyThreeFinal.lean` |

- Ausgangsstand ist `main` bei `2b69539`. Der Orchestrator hält die SHA-256-Summen der sechs Quelldateien im Start-Eintrag fest. Weicht eine Quelldatei beim Anlegen des Sammelzweigs von diesem Stand ab, hält er an und fragt
- Nichts wird gekürzt, umbenannt oder überarbeitet. Die Dateien aus den Stufen 13 und 14 und alle übrigen Dateien unter `lean/` bleiben unverändert, auch `MatMulRank/YangPlusOneBundle.lean` und das Paar `ChallengeBundle.lean` und `SolutionBundle.lean`
- Jede der sechs Dateien importiert außer Mathlib nur die vorige der sechs und Module, die schon unter `lean/YangBounds/` liegen (`SlopePairSpace`, `SlopeSixteen`, `SlopeQuadraticBound`, `SlopeSixteenCharTwoClose`, `SlopeHasse`). Aus Mathlib importiert die erste `Mathlib.LinearAlgebra.Charpoly.Basic` und die letzte `Mathlib.Algebra.Field.ZMod`
- Verlangt der Bau im Hauptbaum eine Änderung an einer der sechs Dateien, ist das eine Abweichung (siehe unten). Keine eigenen Axiome, kein `native_decide`
- Ein Schritt im Workflow vergleicht jede der sechs Dateien unter `lean/` mit ihrer Quelle und meldet jede Abweichung. Die Vergleiche aus den Stufen 13 und 14 bleiben bestehen
- Die Dateien enthalten mehr, als der Endsatz braucht, darunter die Sätze `…_ne_two` aus Paket 20, `YangBounds.slope_63_13_algorithm_length`, zwei `example` über `ZMod 2` und `ZMod 3` und Zeilen mit `#print axioms`. Das kommt als Zwischenaussage oder unverändert mit. Es erhält keinen Status und keine eigene Aussagen-Datei
- Ein Portierungsauftrag darf die Dateien unter `lean/` und `.github/` ändern, die sein Auftrag nennt. Der Auftrag nennt die Workflows und `.github/scripts/lean_report.py` ausdrücklich, wenn sie angepasst werden müssen. Seine Zieldatei ist sein Bericht. Die Anforderungen aus `palomar/ANFORDERUNGEN.md` gelten für alle neuen Lean-Dateien

**Neue Dateien.** Aussagen-Datei, Lösungsdatei und Comparator-Konfiguration schreibt ein Lean-Auftrag der Stufe, denn in der Erkundung liegen sie nicht vor.

- Die Aussagen-Datei enthält den Block der gemeinsamen Definitionen zeichengleich und genau die zwei Sätze mit `sorry`. Der Satz zu Yang + 1 steht zeichengleich wie in `ChallengeBundle.lean`. Sie hängt nicht von der Portierung ab
- Die Lösungsdatei importiert `MatMulRank.Definitions`, `MatMulRank.Solution`, `MatMulRank.YangPlusOneBundle` und `YangBounds.SlopeSixtyThreeFinal`. Der Satz zu Yang + 1 ist `yang_plus_one_from_twelve`, wie in `SolutionBundle.lean`. Der Satz zu 63/13 rechnet mit `tensorRank_eq_yangBounds` um und schließt mit `YangBounds.lower_bound_slope_63_13`. Mehr enthalten die Beweise nicht
- Die Lösungsdatei importiert `MatMulRank.SolutionBundle` nicht, denn beide deklarieren `MatMulRank.rank_three_two_yang_plus_one`. Kein Programm und kein Workflow-Schritt importiert beide Module zusammen. Der Auftrag passt `.github/scripts/lean_report.py` dafür an
- Die Comparator-Konfiguration nennt die beiden Module, beide Namen in `theorem_names` und die drei Standard-Axiome
- Der Schritt im Workflow, der den Block der gemeinsamen Definitionen vergleicht, prüft auch die neue Aussagen-Datei

**Wegdatei.** Es gibt eine: `lean/prosa/s15_steigung_weg.md`. Sie setzt `lean/prosa/s14_steigung_weg.md` fort und enthält den Weg von dort bis 63·m ≤ 13·r. Für Yang + 1 gilt `lean/prosa/s14_yang_plus_one_uebersicht.md` weiter; sie wird nicht neu geschrieben. Weicht die Prosa von einer Lean-Aussage ab, steht die Abweichung in der Wegdatei. Maßgeblich ist Lean. Die Wegdatei setzt keinen Status.

- Schritte: das Zertifikat mit δ als Parameter (`weighted_Z63`), die gute Richtung mit t ≠ 0, der Abschluss bei 2 ≠ 0, in Charakteristik 2 das konstante Eingabesystem mit Hasse-Lift, die ∇-Stabilität, der Quotientenschritt KJ, die quadratische Rückkehr (RET0), die Zeilen (20) für 𝒟′ und (21), die Rückkehrzeile RET-v, die Zusammenführung beider Fälle und die Rangbrücke
- Zu jedem Schritt stehen Wortlaut, Beweis in Prosa und Name und Datei der Lean-Aussage
- Quellen sind `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` (§2 und §3), `opus-kette-63-13.md`, `bauplan-rueckkehrkette.md`, `paket-20/bericht-20.md` (Ziele 1 bis 4), die Abschnitte „Wo die Lean-Fassung von der Prosa abweicht“ in `bericht-21.md` bis `bericht-24.md` und die sechs Lean-Dateien

**Tor nach Runde 2.** Die Runden 1 und 2 enthalten nur:

1. Die Portierung: Die sechs Dateien liegen auf `stufe15`, der Bau in Actions ist grün und ohne `sorry`, und der Axiom-Bericht zeigt für `YangBounds.lower_bound_slope_63_13` nur Standard-Axiome
2. Die Aussagen-Datei, die Lösungsdatei und die Comparator-Konfiguration auf `stufe15`, danach den Aussagen-Abgleich (siehe unten)
3. Die Wegdatei
4. Die Wegprüfung (siehe unten)
5. Die Literaturwache nach Abschnitt 7 mit einer Zusatzfrage: Ist für das Format ⟨3,2,m⟩ eine untere Schranke für den Rang bekannt, deren Steigung in m über 24/5 liegt, und über welchen Körpern? Vorarbeit ohne Status: `erkundung/radar/` und `erkundung/literatur/`

Liegt Punkt 1 am Ende von Runde 2 nicht vor, endet die Stufe mit Bericht.

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit für das Format ⟨3,2,m⟩ selbst den neuen Endsatz oder eine stärkere Aussage enthält: eine untere Schranke mit Steigung von mindestens 63/13 über jedem Körper. Dem steht eine Aussage gleich, aus der das für n = 3 folgt. Schranken für ⟨n,2,m⟩ mit n ≥ 4 sind kein solcher Fall. Deckt ein Fund nur einen Teil ab, etwa nur bestimmte Körper, oder betrifft er Yang + 1 ab m = 12, hält der Orchestrator an und fragt Justus.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, an der Aussagen-Datei auf `stufe15`: ein Prüfer und eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe über die Bridge, als Batch. Jeder Leser urteilt über beide Sätze je für sich. Herkunft, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Die Aussagen der beiden Sätze werden nicht geändert. Bestätigt ein Leser den Abgleich für einen der beiden Sätze nicht, hält der Orchestrator an und berichtet. Eine zweite Anfrage an Sol gibt es nur, wenn sich die Aussagen-Datei nach dem ersten Abgleich ändert.

Für die Gültigkeit nach 5.4 gilt wie in Stufe 14 die Entscheidung von Justus vom 06.12.2026 (Logbuch, 22:02:02 UTC): Weiß ein Prüfer aus der eingeblendeten `CLAUDE.md`, dass ein Satz zum Ziel der Stufe gehört, macht das seinen Aussagen-Abgleich nicht ungültig, wenn er es offenlegt. Ungültig bleibt der Abgleich, wenn der Prüfer vorher ein Urteil zur selben Frage gesehen hat. Der Prüfer liest keine Job-Logs. Dass die gelesene Datei die gebaute ist, stellt der Orchestrator über die Prüfsumme fest.

**Wegprüfung.** Zwei Leser, unabhängig voneinander: ein Prüfer und eine Anfrage an GPT 6.2 Astra mit hoher Denkstufe über die Bridge, als Batch. Gegenstand ist die Wegdatei, dazu `lean/prosa/s13_steigung_weg.md` und `lean/prosa/s14_steigung_weg.md` als Grundlage. Die Frage lautet nur: An welcher Stelle folgt ein Schritt nicht? Herkunft, erwünschtes Ergebnis, Vorgeschichte und die Urteile anderer Leser werden nicht mitgegeben. Nennt ein Leser eine bestimmte Stelle, vergleicht ein Auftrag der nächsten Runde sie mit der Lean-Aussage des Schritts und berichtigt die Wegdatei oder hält fest, warum die Stelle trägt. Die Wegprüfung ändert keinen Status. Sie gehört nicht zur Bedingung des Tors und beendet die Stufe nicht, denn den Beweis prüft Lean. Justus hebt dafür die Sperre „kein Gegenlesen von Prosa vor einer Formalisierung“ für diese beiden Leser auf.

**Positivlisten.** Jeder Prüfer bekommt eine Positivliste nach Abschnitt 4. Die Gegenlesungen durch Opus und ChatGPT, die Lesenotizen `pruefung-*.md`, die Berichte der Pakete, `erkundung/stufe15-uebergabe.md`, `erkundung/stufe15-protokollentwurf.md`, `erkundung/begleitchat-uebergabe.md` und `erkundung/lage-n2m.md` stehen auf keiner Positivliste.

**Schlusslauf.** Auf einem Commit von `stufe15` laufen Bau, Axiom-Bericht, Zweitlauf und Comparator, dazu der Vergleich der sechs Dateien mit ihren Quellen und die Probe über `ZMod 2` und `ZMod 3`. Das Paar aus Aussagen- und Lösungsdatei steht in der Schleife des Comparators, mit beiden Namen und mit Gegenprobe. Zum Schlusslauf gehört die **Abhängigkeitsliste** `lean/prosa/s15_abhaengigkeiten.md`: eine von Lean erzeugte Liste der Deklarationen aus `YangBounds` und `MatMulRank`, von denen der Satz zu 63/13 abhängt, nach Dateien geordnet, mit dem Programm, das sie erzeugt hat, und je Datei der Zahl der benutzten und der nicht benutzten Deklarationen. Für Yang + 1 gilt `lean/prosa/s14_abhaengigkeiten.md` weiter. Sie setzt keinen Status und ändert keine Lean-Datei.

**Zweig.** Sammelzweig `stufe15`, vom Orchestrator aus `main` angelegt und in die Workflows aufgenommen. Pull Requests, die Dateien unter `lean/` oder Workflows ändern, gehen dorthin. `main` bleibt unter `lean/` unverändert. Das gilt während der Stufe auch für Arbeiten außerhalb der Stufen. Ändert sich `lean/` auf `main` doch, weil Justus es freigegeben hat, mergt der Orchestrator `main` nach `stufe15` und wiederholt Bau, Zweitlauf und Comparator. Einen Merge von `stufe15` nach `main` gibt nur Justus frei, und erst, wenn der Satz zu 63/13 nach 5.1 geprüft ist.

**Laufende Erkundung.** Außerhalb der Stufen laufen Arbeiten unter `erkundung/` weiter. Die Stufe ändert keine Datei unter `erkundung/`. Ergebnisse der Erkundung gelten in der Stufe nicht als gegeben und ändern ihr Ziel nicht. Eine bessere Steigung aus der Erkundung ist kein Fall von Abbruchregel 3 und nicht Teil der Stufe 15.

**Abweichungen und Fortschritt.** Eine Abweichung liegt vor, wenn eine der sechs Dateien unter `lean/` nicht zeichengleich mit ihrer Quelle ist oder nicht baut, oder wenn der Bau in Actions ein `sorry`, ein eigenes Axiom oder ein anderes als die Standard-Axiome zeigt. Die beiden gewollten `sorry` der Aussagen-Datei zählen nicht. Die Meldung steht mit Begründung in einer Datei. In der nächsten Runde bekommt ein Auftrag die Abweichung zum Beheben. Geschlossen ist sie, wenn der Bau grün ist und jede Änderung mit altem und neuem Wortlaut im Bericht des Auftrags und im Logbuch steht. Aussagen und Definitionen der sechs Dateien dürfen dabei nur geändert werden, wenn der Bau es verlangt. Als Fortschritt einer Runde nach Abbruchregel 2 zählt nur: Einer der Punkte 1 bis 4 des Tors liegt neu vor; oder eine Abweichung wird neu gemeldet oder geschlossen; oder der Schlusslauf ist auf einem Commit grün.

**Prüfung.** Zwischenaussagen erhalten keinen eigenen Status, auch das Zertifikat, die Rückkehrzeile RET-v und die Sätze mit Annahme an die Charakteristik nicht. Den Status geprüft erhält neu nur der Satz zu 63/13, nach 5.1, mit Bau, Axiom-Bericht, Zweitlauf und Comparator auf dem Commit, auf dem er liegt. B-040 bleibt, wie es ist. Der Satz zu Yang + 1 erhält in der neuen Aussagen-Datei keinen zweiten Status; der Schlusslauf belegt für das neue Paar beide Namen. Nichts aus Stufe 15 wird ohne Freigabe von Justus öffentlich als Ergebnis bezeichnet. README und `ergebnisse/` bleiben unverändert. Kein Agent reicht ein. Ob und wann das Bündel bei einem Register eingereicht wird, entscheidet Justus nach der Stufe.

**Fertig, wenn:** der Satz zu 63/13 nach 5.1 geprüft ist; oder das Tor nach Runde 2 nicht erreicht ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 2 oder 3 greift; oder eine gemeldete Abweichung am Ende der zweiten Runde nach ihrer Meldung nicht geschlossen ist. In jedem Fall hält der Orchestrator an und berichtet. Der Bericht nennt auch, ob Wegdatei, Wegprüfung, Abhängigkeitsliste und Probe vorliegen.

In Stufe 15 läuft kein unabhängiger Sucher. Threads zählen für das Budget wie Subagenten. Fremdmodell: höchstens drei Anfragen, eine an GPT 6.2 Astra für die Wegprüfung und zwei an GPT 6.2 Sol für den Aussagen-Abgleich der beiden Sätze. Abrufe aus dem Netz ohne geänderte Browser-Kennung. Die Regel zu Auslegungsfragen aus Stufe 4 gilt auch hier.

### Stufe 16: Verfahren unter 5m für ⟨3,2,m⟩ im Hauptbaum

Beschlossen von Justus mit Version 0.18. Stufe 16 beginnt mit seiner Startnachricht, frühestens wenn Version 0.18 auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft die neuen Endsätze nach 5.1 und stellt sie in eine gemeinsame Aussagen-Datei, die ein Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff und sucht kein Verfahren.

Ausgangslage: Unter `erkundung/steigung-150-31/lean/paket-pappus/` liegen Lean-Dateien mit expliziten Verfahren (Zertifikate, mit `decide +kernel` geprüft) und den daraus folgenden Schranken. Gebaut werden sie bisher nur in Actions über `erkundung-pakete.yml`, als Kopie in den Baum `lean/`. Die Schlusssatz-Datei `PappusHeadline.lean` (Pull Request 1047) fasst die Aussagen über die Rangdefinition aus `lean/MatMulRank/Definitions.lean` zusammen. Die exakten Ränge stützen sich nur auf den geprüften Satz B-040 (Yang + 1 ab m = 12). `PappusHeadline.lean` importiert `Slope626`, und `PappusAsymptotic.lean` importiert `Slope558`. Die Lean-Beweise der Untergrenzen 626/129 und 1626/335 liegen also ohnehin im Abschluss, der portiert werden muss.

**Ziel.** Neun Lean-Sätze im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`. R(m) steht für R(⟨3,2,m⟩), H für die Hypothese `∃ a : K, a ≠ 0 ∧ a ≠ 1`:

1. `rank_16`: Für jeden Körper: R(16) = 79
2. `ranks_13_to_15`: Unter H: R(13) = 64 ∧ R(14) = 69 ∧ R(15) = 74
3. `upper_floor16`: Für jeden Körper und m ≥ 3: R(m) ≤ 5m − ⌊m/16⌋
4. `upper_floor25`: Unter H und m ≥ 3: R(m) ≤ 5m − ⌊2m/25⌋, in Lean `(2 * m) / 25`
5. `lower_all`: Für jeden Körper und jedes m: 165m ≤ 34R(m). Liegt bei Start der Stufe auf `main` kein grüner Lean-Beweis dafür im Paket `paket-165-34`, dann 626m ≤ 129R(m)
6. `lower_ne_two`: Unter (2 : K) ≠ 0, für jedes m: 1626m ≤ 335R(m)
7. `rank_25_bounds`: Unter H: 122 ≤ R(25) ≤ 123
8. `rank_99_bounds`: Unter H: 481 ≤ R(99) ≤ 486
9. `limit_bounds`: Für jeden Körper gibt es L mit `Tendsto` von R(m)/m gegen L, mit der unteren Schranke wie in `lower_all` und L ≤ 79/16, dazu (2 : K) ≠ 0 → 1626/335 ≤ L und H → L ≤ 54/11

Die Obergrenze 486 bei m = 99 (in `rank_99_bounds` und im Teil L ≤ 54/11 von `limit_bounds`) beweist die Lösungsdatei über den Konstruktionssatz aus `erkundung/steigung-150-31/lean/paket-kernsatz/` (Satz `tensorRank_3_2_99_le`). Die Dateien dieses Pakets werden zeichengleich portiert. Die F108-Zertifikate (`PappusData99*`, `PappusCheck99*`, `PappusLift99`, `PappusLift99Three`, `PappusSplit`, `PappusSigned`, `PappusPolyMod`, soweit nur von ihnen gebraucht) werden nicht portiert. Ist der Lauf des Pakets in Actions bei Stufenstart nicht grün, gilt stattdessen der Weg über die drei Zertifikate über ℚ, über 𝔽₂(t) und über GF(3) wie in Version 0.19.

Alle Grenzwertaussagen stehen in der Aussagen-Datei als ∃ L mit `Tendsto`, auch die Schranke 54/11, nicht über eine Hilfsdefinition wie `rankSlope`.

Die Untergrenze aus `lower_all` und die Untergrenze 1626/335 sind neu (früher Teil B). Sie kommen ohne eigene Wegdatei und ohne Wegprüfung in die Stufe, weil Lean ihre Beweise prüft. Abgesichert werden sie wie alle Sätze durch den Aussagen-Abgleich, den Schlusslauf und die Red-Team-Runden. Die Aussagen-Datei enthält genau diese neun Sätze und bleibt unter 300 Zeilen.

**Charakteristik.** Jeder Satz nennt seine Körperbedingung als Hypothese (∃ a, a ≠ 0 ∧ a ≠ 1), nicht als Instanz. Ohne Körperbedingung sind `rank_16`, `upper_floor16`, `lower_all` und der Grundteil von `limit_bounds` (Konvergenz, untere Schranke aus `lower_all`, L ≤ 79/16). `lower_ne_two` und der entsprechende Teil von `limit_bounds` nennen (2 : K) ≠ 0 als Hypothese; `ranks_13_to_15`, `upper_floor25`, `rank_25_bounds`, `rank_99_bounds` und der Teil L ≤ 54/11 nennen H als Hypothese. Zum Schlusslauf gehört eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5` als Schritt im Workflow, nach dem Vorbild von `.github/scripts/s15_probe.lean`.

**Portierung.**

- Ein Programm bestimmt aus den Importen die Liste aller nötigen Dateien unter `erkundung/` (transitiver Abschluss) und schreibt sie mit SHA-256 in den Start-Eintrag
- Die Dateien kommen zeichengleich nach `lean/YangBounds/`. Nichts wird gekürzt, umbenannt oder überarbeitet
- Alle übrigen Dateien unter `lean/` bleiben unverändert. Ein Schritt im Workflow vergleicht jede portierte Datei mit ihrer Quelle
- Verlangt der Bau eine Änderung, ist das eine Abweichung (wie in Stufe 15)
- Kein `native_decide`, keine eigenen Axiome
- Jede `.lean`-Datei im Repo braucht den `module`-Kopf und höchstens 10.000 physische Zeilen (Anforderung von Palomar, siehe `erkundung/palomar-formalien.md`)

**Neue Dateien.**

- `lean/MatMulRank/ChallengePappus.lean`: Block der gemeinsamen Definitionen zeichengleich, die Sätze des Ziels mit `sorry`. Nur Lean-Kern und Mathlib. Grenzwertaussagen mit ∃ L, ohne eigene Definition einer Steigung
- `lean/MatMulRank/SolutionPappus.lean`
- `lean/comparatorPappus.json`
- `lean/palomarPappus/formalization.yaml`

**Verfahren nach 5.2.** Für jedes Zertifikat, auf das sich ein Satz stützt, gilt Lean (`decide +kernel` auf dem ausgeschriebenen Verfahren) als eines der beiden Prüfprogramme. Das zweite schreibt eine frische Sitzung in einer anderen Sprache, mit exakter Arithmetik und ohne Einsicht in vorhandene Prüfer. Es prüft dieselben JSON-Dateien wie die Generatoren, über die Prüfsumme festgestellt. Je Zertifikat wird der Zahlbereich angegeben.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, an `ChallengePappus.lean`: ein Prüfer (frische Sitzung, Positivliste) und eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe als Batch. Jeder Leser urteilt über jeden Satz für sich. Herkunft, Vorgeschichte und andere Urteile werden nicht mitgegeben. Bestätigt ein Leser einen Satz nicht, wird angehalten und Justus gefragt.

**Literaturwache.** Nach Abschnitt 7, mit einer Zusatzfrage: Ist ein bilineares Verfahren für ⟨3,2,m⟩ (oder eine Permutation des Formats) mit weniger als 5m Produkten für ein m ≥ 3 bekannt, und über welchen Körpern? Vorarbeit ohne Status: `erkundung/literatur/`, `erkundung/radar/`, Lesenotiz §25 (Eriksson).

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit ein Verfahren für ⟨3,2,m⟩ mit weniger als 5m Produkten enthält. Sie greift auch bei einer fremden Untergrenze mit Steigung von mindestens der Steigung aus `lower_all` über jedem Körper. Eriksson (Lesenotiz §25) ist kein solcher Fall. Greift sie, wird angehalten und Justus gefragt.

**Schlusslauf.** Auf einem Commit von `stufe16` laufen wie in Stufe 15 Bau, Axiom-Bericht, Zweitlauf und Comparator, dieser mit NanoDa wie im Workflow `comparator.yml`, dazu der Vergleich jeder portierten Datei mit ihrer Quelle und die Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`. Das Paar aus Aussagen- und Lösungsdatei steht in der Schleife des Comparators, mit allen Namen und mit Gegenprobe. Zum Schlusslauf gehört die **Abhängigkeitsliste** `lean/prosa/s16_abhaengigkeiten.md`: eine von Lean erzeugte Liste der Deklarationen aus `YangBounds` und `MatMulRank`, von denen die Sätze des Ziels abhängen, nach Dateien geordnet, mit dem Programm, das sie erzeugt hat, und je Datei der Zahl der benutzten und der nicht benutzten Deklarationen. Sie setzt keinen Status und ändert keine Lean-Datei.

**Zweig.** Sammelzweig `stufe16` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.

**Red-Team-Runden (vor der Einreichung, nach dem Schlusslauf).** Drei Leser lesen unabhängig voneinander die Aussagen-Datei, die Lösungsdatei, `formalization.yaml` und den Eintragstext: Gemini 4 Neon (Antigravity), Claude Fable und GPT Astra in der jeweils aktuellen Fassung, die beiden letzten als Batch über die Bridge. Die Frage lautet: Wo sagt der Text mehr als die Lean-Aussage, wo ist eine Aussage leer, trivial oder anders, als sie gelesen wird, und was würde ein kritischer Gutachter beanstanden? Herkunft und erwünschtes Ergebnis werden nicht mitgegeben. Jeder Fund wird in einer Datei beantwortet, entweder mit einer Korrektur oder mit einer Begründung, warum die Stelle trägt. Die Red-Team-Runden setzen keinen Status. Eingereicht wird erst, wenn Justus nach den Antworten freigibt.

**Fertig, wenn:** jeder Satz des Ziels nach 5.1 geprüft ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 3 greift. Dann folgt ein Bericht.

**Budget.** Höchstens zehn Claude-Code-Sitzungen (Portierung, Lean-Dateien, Prüfer, zweites Prüfprogramm, Nacharbeit). Fremdmodell: eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich und je eine an Claude Fable und GPT Astra in der jeweils aktuellen Fassung über die Bridge für die Red-Team-Runden. Neon läuft über Antigravity. Jede Anfrage gibt Justus einzeln frei.

---

### Stufe 17: Plus eins für ganze Familien im Hauptbaum

Beschlossen von Justus mit Version 0.21. Stufe 17 beginnt mit seiner Startnachricht, frühestens wenn Version 0.21 auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft die Endsätze nach 5.1 und stellt sie in eine gemeinsame Aussagen-Datei, die ein Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff und sucht kein Verfahren.

**Ausgangslage.** Das Paket `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/` aus der Aufräumrunde fasst die nötigen Lean-Dateien zusammen, mit Bauliste, gemeinsamer Aussagen-Datei und Lösungsdatei. Es stammt aus diesen Paketen:
- `erkundung/n2n/lean/paket-buendel/` mit `paket-rechteck`, `paket-quadrat`, `paket-n4` und `paket-425` (Yang + 1);
- `erkundung/format-npm/lean/paket-stapleton/` (Stapleton + 1 und ⟨3,3,m⟩);
- `erkundung/n2n/lean/paket-425-obergrenze/` (⟨4,2,5⟩ ≤ 32).

Gebaut wird bisher nur in Actions, als Kopie in den Baum `lean/`. Ist das Paket aus der Aufräumrunde bei Stufenstart nicht grün, werden stattdessen die genannten Quellpakete portiert. Alles unter `erkundung/` ist ungeprüft und gilt nicht als gegeben.

**Ziel.** Fünf Lean-Sätze im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`. Die Aussagen stehen wörtlich in `erkundung/stufe17-vorbereitung/lean/paket-plus-eins/PlusOneFamilyStatements.lean`:

1. `yang_plus_one_all`: Für jeden Körper und 4 ≤ n ≤ m gilt (n + 2)m + n − 2 ≤ R(⟨n,2,m⟩).
2. `stapleton_plus_one_all`: Für jeden Körper, 4 ≤ n ≤ m und p ≥ 3 gilt (n + p)m + n − 1 ≤ R(⟨n,p,m⟩).
3. `plus_one_bundle`: Für jeden Körper, 4 ≤ n ≤ m und p ≥ 2 gilt (n + p)m + n − 2 + [p ≥ 3] ≤ R(⟨n,p,m⟩). Das ist eine Folgerung aus 1 und 2.
4. `three_three_plus_one_ge_five`: Für jeden Körper und m ≥ 5 gilt 6m + 2 ≤ R(⟨3,3,m⟩).
5. `rank_four_two_five_eq_32`: Unter (2 : K) ≠ 0 gilt R(⟨4,2,5⟩) = 32.

R(⟨4,2,4⟩) = 26 über jedem Körper ist B-034 und bei Palomar schon registriert. Der Eintragstext nennt den Satz, die Aussagen-Datei enthält ihn nicht. Sie enthält genau die fünf Sätze und bleibt unter 300 Zeilen.

**Charakteristik.** Jede Körperbedingung steht als Hypothese im Satz, nicht als Instanz. Nur Satz 5 hat eine, nämlich (2 : K) ≠ 0. Zum Schlusslauf gehört eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5` als Schritt im Workflow, wie in Stufe 16.

**Portierung.** Wie in Stufe 16:
- Ein Programm bestimmt den transitiven Abschluss der Importe und schreibt ihn mit SHA-256 in den Start-Eintrag.
- Die Dateien kommen zeichengleich nach `lean/YangBounds/`. Nichts wird gekürzt, umbenannt oder überarbeitet.
- Alle übrigen Dateien unter `lean/` bleiben unverändert. Ein Schritt im Workflow vergleicht jede portierte Datei mit ihrer Quelle.
- Verlangt der Bau eine Änderung, ist das eine Abweichung.
- Kein `native_decide`, keine eigenen Axiome.
- Jede `.lean`-Datei im Repo braucht den `module`-Kopf und höchstens 10 000 physische Zeilen.

**Neue Dateien.**
- `lean/MatMulRank/ChallengePlusOne.lean`: Block der gemeinsamen Definitionen zeichengleich, die Sätze des Ziels mit `sorry`, nur Lean-Kern und Mathlib;
- `lean/MatMulRank/SolutionPlusOne.lean`;
- `lean/comparatorPlusOne.json`;
- `lean/palomarPlusOne/formalization.yaml`.
- `lean/palomarPlusOne/OVERVIEW.md` (englisch). Je Satz des Ziels eine Zeile mit der exakten Aussage, dem Gültigkeitsbereich mit Körperbedingung, dem Link auf den Satz in `lean/` am Einreichungscommit und dem entscheidenden Lemma. Bei den Sätzen 1 und 2 nennt die Übersicht, was beide Beweise gemeinsam nutzen und wo ein eigener Schritt nötig ist. Sie entsteht nach dem Schlusslauf und behauptet nichts, was nicht in Lean steht. Vorbild ist die Veröffentlichung der Lean-Beweise von Alpöge (Hinweis von Dot), in kleiner Form, ohne eigenen Explorer.

**Verfahren nach 5.2.** Die Obergrenze in Satz 5 stützt sich auf eine Zerlegung der Länge 32 (`scheme-2x4x5-r32.json`, Herkunft und Lizenz nach 11.3 im Eintragstext). Lean gilt als eines der beiden Prüfprogramme. Das zweite schreibt eine frische Sitzung in einer anderen Sprache, mit exakter Arithmetik und ohne Einsicht in vorhandene Prüfer. Es prüft dieselbe Datei, über die Prüfsumme festgestellt. Der Zahlbereich wird angegeben.

**Aussagen-Abgleich.** Zwei Leser lesen `ChallengePlusOne.lean` unabhängig voneinander:
- ein Prüfer (frische Sitzung, Positivliste);
- eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe.

Jeder Leser urteilt über jeden Satz für sich. Herkunft, Vorgeschichte und andere Urteile werden nicht mitgegeben. Bestätigt ein Leser einen Satz nicht, wird angehalten und Justus gefragt.

**Literaturwache.** Nach Abschnitt 7, mit einer Zusatzfrage zur Neuheitsabgrenzung: Wo sind bekannte Schranken in Teilbereichen gleich stark oder stärker als die Sätze 1, 2 und 4, und über welchen Körpern? Zu prüfen sind mindestens:
- Bläser 1999 (quadratisch und rechteckig, auch mit Substitution) und Bläser 2003;
- Landsberg 2014 (über ℂ);
- Yang (arXiv:2609.14393);
- Stapletons Ansprüche ((n + p)m + n − 2 und 6m + 1 für ⟨3,3,m⟩);
- Peng–Wu und Wu–Peng;
- Ivanov (⟨3,3,3⟩ ≥ 21);
- die Ergebnisse über 𝔽₂: ⟨3,3,3⟩ = 23 (Tomar), Schranken von Wang und Sun, besonders für ⟨3,3,5⟩ und ⟨3,3,6⟩ über endlichen Körpern.

Vorarbeit ohne Status:
- `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`;
- `erkundung/format-npm/chatgpt-literaturwache-445.md`;
- `erkundung/opus-grenzverschiebung.md` §5.

Der Eintragstext nennt die Bereiche, in denen eine Schranke neu ist, und behauptet nicht pauschal Neuheit.

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit einen der Sätze 1, 2 oder 4 in seinem ganzen Bereich über jedem Körper beweist. Dann wird angehalten und Justus gefragt.

**Schlusslauf.** Er läuft wie in Stufe 16 auf einem Commit von `stufe17`:
- Bau, Axiom-Bericht, Zweitlauf und Comparator mit NanoDa;
- Vergleich jeder portierten Datei mit ihrer Quelle;
- Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`;
- Prüfung aller `.lean`-Dateien des Repos auf `module`-Kopf und Zeilenzahl;
- Abhängigkeitsliste `lean/prosa/s17_abhaengigkeiten.md`.

**Zweig.** Sammelzweig `stufe17` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.

**Red-Team-Runden (vor der Einreichung, nach dem Schlusslauf).** Drei Leser lesen unabhängig voneinander die Aussagen-Datei, die Lösungsdatei, `formalization.yaml` und den Eintragstext: Gemini 4 Neon (Antigravity), Claude Fable und GPT Astra, jeweils in der aktuellen Fassung. Die Frage ist dieselbe wie in Stufe 16. Hinzu kommt die Neuheitsabgrenzung. Herkunft und erwünschtes Ergebnis werden nicht mitgegeben. Jeder Fund wird in einer Datei beantwortet, mit einer Korrektur oder mit einer Begründung, warum die Stelle trägt.

**Fertig, wenn:** jeder Satz des Ziels nach 5.1 geprüft ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 3 greift. Dann folgt ein Bericht.

**Budget.** Höchstens zwölf Claude-Code-Sitzungen: Portierung, Lean-Dateien, Prüfer, zweites Prüfprogramm, Nacharbeit. Fremdmodelle:
- eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich;
- je eine an Claude Fable und GPT Astra für die Red-Team-Runden.

Neon läuft über Antigravity. Jede Anfrage gibt Justus einzeln frei, auch den Weg (Bridge, Claude-App oder Codex).

### Stufe 18: R(⟨3,2,9⟩) = 45 über jedem Körper im Hauptbaum

Beschlossen von Justus mit Version 0.22. Stufe 18 beginnt mit seiner Startnachricht, frühestens wenn Version 0.22 auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`, prüft den Endsatz nach 5.1 und stellt ihn in eine Aussagen-Datei, die ein Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff und sucht kein Verfahren. Die Ergebnisse über 𝔽₂ für größere m gehören nicht in diese Stufe.

**Ausgangslage.** `erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean` beweist `MatMulRank.rank_three_two_nine_eq_all (K : Type u) [Field K] : tensorRank K 3 2 9 = 45`. Der Satz unterscheidet innen nach `(2 : K) = 0`. Die nötigen Dateien aus `erkundung/` liegen in den Paketen `paket-5`, `paket-7`, `paket-11` und `paket-a9-a` bis `paket-a9-o` unter `erkundung/steigung-150-31/lean/`, Bauliste `erkundung/steigung-150-31/lean/paket-a9-module.txt`. Die Obergrenze 45 kommt aus `lean/YangBounds/Upper3x2x9.lean` auf `main`. Vorarbeit ohne Status: `erkundung/lean-machbarkeit/opus-machbarkeit-a9-plus-zwei.md` §A (31 Dateien, 13 469 Zeilen, lokaler Bau ohne `sorry`, nur Standard-Axiome) und `erkundung/stufe18-protokollentwurf.md`.

**Ziel.** Ein Lean-Satz im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`, ohne Bedingung an den Körper: `tensorRank K 3 2 9 = 45`. Sein Name in der Aussagen-Datei unterscheidet sich von `MatMulRank.rank_three_two_nine_eq_all`, weil `RankNineAllO.lean` diesen Namen schon deklariert.

**Portierung.**
- Der transitive Abschluss der Importe ab `RankNineAllO.lean` wird per Programm bestimmt. Die Dateiliste steht mit SHA-256 im Start-Eintrag.
- Die Dateien kommen zeichengleich nach `lean/YangBounds/`. Nichts wird gekürzt, umbenannt oder überarbeitet.
- Alle übrigen Dateien unter `lean/` bleiben unverändert. Ein Schritt im Workflow vergleicht jede portierte Datei mit ihrer Quelle.
- Verlangt der Bau eine Änderung, ist das eine Abweichung.
- Kein `native_decide`, keine eigenen Axiome.
- Jede `.lean`-Datei im Repo braucht den `module`-Kopf und höchstens 10 000 physische Zeilen.

**Neue Dateien.**
- `lean/MatMulRank/ChallengeRankNine.lean`: Block der gemeinsamen Definitionen zeichengleich, der Satz des Ziels mit `sorry`, nur Lean-Kern und Mathlib;
- `lean/MatMulRank/SolutionRankNine.lean`;
- `lean/comparatorRankNine.json`;
- `lean/palomarRankNine/formalization.yaml`;
- `lean/palomarRankNine/OVERVIEW.md` (englisch), wie in Stufe 17: die exakte Aussage, der Gültigkeitsbereich, der Link auf den Satz in `lean/` am Einreichungscommit und die entscheidenden Lemmata. Sie entsteht nach dem Schlusslauf und behauptet nichts, was nicht in Lean steht.

**Verfahren nach 5.2.** Die Obergrenze 45 stützt sich auf `Upper3x2x9.lean`. Der erste Auftrag stellt fest, ob für die zugrunde liegende Zerlegung schon zwei Prüfprogramme nach 5.2 gelaufen sind, und nennt die Belege. Wenn nicht, schreibt eine frische Sitzung das fehlende Prüfprogramm, in einer anderen Sprache, mit exakter Arithmetik und ohne Einsicht in vorhandene Prüfer. Lean gilt als eines der beiden. Der Zahlbereich wird angegeben.

**Charakteristik.** Keine Bedingung. Zum Schlusslauf gehört eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`.

**Aussagen-Abgleich.** Zwei Leser lesen `ChallengeRankNine.lean` unabhängig voneinander:
- ein Prüfer (frische Sitzung, Positivliste);
- eine Anfrage an GPT 6.2 Sol mit hoher Denkstufe.

Herkunft, Vorgeschichte und andere Urteile werden nicht mitgegeben. Bestätigt ein Leser den Satz nicht, wird angehalten und Justus gefragt.

**Literaturwache.** Nach Abschnitt 7, durch ChatGPT, mit einer Zusatzfrage: Ist R(⟨3,2,9⟩) = 45 oder eine untere Schranke 45 irgendwo bekannt, über einem Körper oder über allen? Zu prüfen sind mindestens Yang (arXiv:2609.14393, 44 ≤ R), Hopcroft–Kerr (R ≤ 45), Bläser und die Ergebnisse über endlichen Körpern. Der Eintragstext nennt den Stand der Literatur und behauptet nicht pauschal Neuheit.

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit R(⟨3,2,9⟩) ≥ 45 über jedem Körper beweist. Dann wird angehalten und Justus gefragt.

**Schlusslauf.** Er läuft wie in Stufe 17 auf einem Commit von `stufe18`:
- Bau, Axiom-Bericht, Zweitlauf und Comparator mit NanoDa;
- Vergleich jeder portierten Datei mit ihrer Quelle;
- Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`;
- Prüfung aller `.lean`-Dateien des Repos auf `module`-Kopf und Zeilenzahl;
- Abhängigkeitsliste `lean/prosa/s18_abhaengigkeiten.md`.

**Zweig.** Sammelzweig `stufe18` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.

**Red-Team-Runde (vor der Einreichung, nach dem Schlusslauf).** Drei Leser lesen unabhängig voneinander die Aussagen-Datei, die Lösungsdatei, `formalization.yaml` und den Eintragstext: Gemini 4 Helium (Antigravity), Claude Fable (Claude Code) und GPT Astra (Codex), jeweils in der aktuellen Fassung. Die Frage ist dieselbe wie in Stufe 17. Herkunft und erwünschtes Ergebnis werden nicht mitgegeben. Jeder Fund wird in einer Datei beantwortet, mit einer Korrektur oder mit einer Begründung, warum die Stelle trägt.

**Fertig, wenn:** der Satz des Ziels nach 5.1 geprüft ist; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 3 greift. Dann folgt ein Bericht.

**Budget.** Höchstens sechs Claude-Code-Sitzungen: Portierung mit Aussagen- und Lösungsdatei, Prüfer, Schlusslauf mit Übersicht, Nacharbeit, gegebenenfalls zweites Prüfprogramm. Fremdmodelle über die Bridge: eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich. Helium, Fable und Astra laufen über Antigravity, Claude Code und Codex. Jede Anfrage gibt Justus einzeln frei, auch den Weg.

---

## 4. Rollen

**Orchestrator** (der Chat): plant Runden, vergibt Aufträge, führt das Logbuch, entscheidet über Fortsetzen oder Abbruch nach Abschnitt 6. Er führt das Projekt ohne Rückfragen; seine Rechte und Grenzen stehen in Abschnitt 11. Er beweist und prüft nicht selbst.

**Subagenten** bekommen genau einen Auftrag und liefern genau eine Datei:

| Rolle | Auftrag | bekommt zu sehen |
|---|---|---|
| Beweissucher | Prosa-Beweis oder Teil-Lemma | Protokoll, Quellen, Logbuch |
| Unabhängiger Sucher (bis Version 0.6: Blind-Sucher) | wie Beweissucher | **nur** die Problemstellung |
| Verfahrenssucher | Verfahren mit vorgegebenem Rang | Protokoll, Prüfprogramm |
| Formalisierer | Lean-Fassung eines Prosa-Beweises | Prosa-Beweis, Lean-Bestand |
| Prüfer | eine Behauptung bestätigen oder widerlegen | **nur** Behauptung und Artefakt, keine Vorgeschichte |
| Literaturwächter | neue Arbeiten zum Thema finden | Quellenliste |

In den Stufen 2 bis 4 läuft pro Runde mindestens ein unabhängiger Sucher. Die Plattform blendet jedem Thread den Index des Projektgedächtnisses ein. „Blind" heißt ein Sucher deshalb nur, wenn ihm nachweislich nichts eingeblendet war. Prüfer sehen nie die Urteile früherer Prüfer.

**Positivliste:** Jeder Auftrag an einen Prüfer oder unabhängigen Sucher nennt die Dateien, die er lesen darf. Alles andere ist für ihn gesperrt, ausdrücklich auch `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`. Ein Prüfer liest von diesem Protokoll nur Abschnitt 5. Ein unabhängiger Sucher liest nur `CLAUDE.md` und die Problemstellung in seinem Auftrag.

Die Positivliste nennt genaue Dateipfade und, wo nötig, die Nummer eines Actions-Jobs. Verzeichnislisten, Lauflisten und Commit-Listen gehören nicht hinein. Ein Auftrag an einen Prüfer nennt weder Fristen noch Zählerstände noch ein erwünschtes Ergebnis.

**Projektgedächtnis:** Prüfurteile, Befunde und Zwischenstände gehören nicht ins Projektgedächtnis. Sie stehen im Repo. Wer als Prüfer oder unabhängiger Sucher trotzdem etwas eingeblendet bekommt, legt es in seinem Bericht offen.

**Fremdmodell:** Ein Modell einer anderen Familie liest gegen, über die Bridge oder von Justus selbst weitergereicht. Wann, regelt Abschnitt 5.5.

**Justus:** legt Budgets fest, ändert Protokoll und CLAUDE.md, entscheidet über Veröffentlichung und Kontakt nach außen, kann jederzeit stoppen.

### Rollen in Stufe 16

In Stufe 16 gibt es keinen Orchestrator-Chat. An seine Stelle treten:

- **Koordination durch den Begleitchat.** Er schreibt die Aufträge, legt Positivlisten fest, rechnet nach und führt Logbuch. Er prüft nicht nach 5.1, setzt keinen Status, mergt nicht und ändert nichts unter `lean/`, `PROTOKOLL.md` oder `CLAUDE.md`
- **Aufträge** an frische Claude-Code-Sitzungen. Portierungs- und Lean-Aufträge dürfen die Dateien unter `lean/` und `.github/` ändern, die ihr Auftrag nennt
- **Prüfer** sind frische Sitzungen mit Positivliste nach Abschnitt 4. Sie lesen nur Abschnitt 5 von `PROTOKOLL.md` und ihre Liste. Ihren Prüfvermerk legen sie unter `pruefvermerke/` ab
- **Status setzt Justus.** Er nennt dem Begleitchat Wortlaut und Datum. Der Begleitchat überträgt den Eintrag als Schreibhand in `STATUS.md` und `pruefvermerke/README.md`, mit Verweis auf den Prüfvermerk
- **Merge** nur durch Justus


### Rollen in Stufe 17

Wie in Stufe 16: Es gibt keinen Orchestrator-Chat. Koordination durch den Begleitchat, Aufträge an frische Claude-Code-Sitzungen, Prüfer mit Positivliste, Status setzt Justus (der Begleitchat überträgt ihn als Schreibhand), Merge nur durch Justus.

### Rollen in Stufe 18

Wie in den Stufen 16 und 17: Es gibt keinen Orchestrator-Chat. Koordination durch den Begleitchat, Aufträge an frische Claude-Code-Sitzungen, Prüfer mit Positivliste, Status setzt Justus (der Begleitchat überträgt ihn als Schreibhand), Merge nur durch Justus. Es reicht nur Justus ein.

---

## 5. Prüfpflicht

Nichts gilt als wahr, weil ein Agent es sagt.

### 5.1 Beweise

1. Lean-Build läuft durch, ohne `sorry` und ohne eigene Axiome
2. `#print axioms` zeigt nur Standard-Axiome
3. Aussagen-Abgleich: Zwei Leser bestätigen unabhängig voneinander, dass der Lean-Satz die behauptete Aussage ist (richtiges Format, richtiger Körper, richtige Zahl). Beim Endsatz einer Stufe sind das ein Prüfer und ein Fremdmodell. Bei Zwischenaussagen genügen zwei Prüfer, die einander nicht sehen
4. Der Build läuft zusätzlich in GitHub Actions. Maßgeblich ist das grüne Ergebnis dort, nicht ein lokaler Lauf

### 5.2 Verfahren

Ein Verfahren ist eine Liste von Produkten, die zusammen das Matrixprodukt ergeben.

1. Zwei unabhängig geschriebene Prüfprogramme in zwei verschiedenen Sprachen rechnen mit exakter Arithmetik nach (keine Gleitkommazahlen)
2. Beide Programme stammen von verschiedenen Subagenten, die den Code des anderen nicht sehen
3. Angabe, über welchem Zahlbereich das Verfahren gilt

### 5.3 Statuswörter

Nur diese fünf, überall im Repo:

- **vermutet:** Idee ohne Beleg
- **behauptet:** ein Agent hält es für gezeigt, ungeprüft
- **geprüft:** Abschnitt 5.1 oder 5.2 bestanden
- **widerlegt:** Gegenbeleg liegt vor
- **aufgegeben:** nach Abschnitt 6 beendet, Grund notiert

Die Wörter „bewiesen" und „gelöst" stehen nur bei Status **geprüft**.

Den Status setzt nur der Orchestrator, nie der Prüfer selbst. In Stufe 16 setzt Justus den Status.

### 5.4 Trennung der Prüfvermerke

- `behauptungen/B-xxx.md` enthält nur Aussage, Herkunft und Artefakt
- Status, Prüfurteile, Vorbehalte und die Übersicht stehen in `pruefvermerke/`
- Eine Prüfung ist ungültig, wenn der Prüfer vor seinem Urteil ein Urteil zur selben Behauptung gesehen hat oder wusste, welches Ergebnis erwünscht ist oder was von seinem Urteil abhängt
- Bloße Spuren früherer Prüfungen (Dateinamen, Verweise in Quelltext-Kommentaren) machen eine Prüfung nicht ungültig. Der Prüfer legt sie offen
- Eine ungültige Prüfung wird einmal mit einem unbeeinflussten Prüfer wiederholt. Ist auch die Wiederholung ungültig, zählt ein vorhandenes unbeeinflusstes Urteil des Fremdmodells allein, mit Vermerk. Fehlt ein solches, bleibt der Status behauptet
- Ein Urteil des Fremdmodells bleibt gültig, wenn das Fremdmodell selbst weder ein Urteil gesehen hat noch das erwünschte Ergebnis kannte

Abschnitt 5 nennt keine einzelne Behauptung und keinen Prüfstand, weil Prüfer ihn lesen. Übergangsregeln stehen in Abschnitt 6.

### 5.5 Fremdmodelle sparsam

Anfragen an ein Fremdmodell kosten Justus eigenes Geld. Ein Fremdmodell wird nur eingesetzt für:

- den Aussagen-Abgleich des Endsatzes einer Stufe
- neue Prosa-Beweise, die als Fortschritt nach Abbruchregel 2 b) zählen sollen oder sonst eine Abbruchregel berühren

Ein vorhandenes, unbeeinflusstes Urteil wird weiterverwendet und nicht neu angefragt. Standard ist GPT 6.2 Sol mit hoher Denkstufe als Batch über die Bridge.

---

## 6. Budget und Abbruch

Eine **Runde** ist ein Orchestrator-Durchgang mit höchstens 4 Subagenten, ab Runde 9 der Stufe 2 mit höchstens 6. Aufträge einer Runde hängen nie voneinander ab; Abhängigkeiten gibt es nur zwischen Runden. Rechenblöcke dauern höchstens 30 Minuten auf 4 Kernen. Nichts läuft im Hintergrund weiter, was nicht im Logbuch steht.

Subagenten vergeben keine eigenen Subagenten. Braucht ein Auftrag Hilfe, meldet der Thread das dem Orchestrator, und der vergibt einen eigenen Platz. In Stufe 16 meldet er es dem Begleitchat.

| Stufe | Rundenbudget |
|---|---|
| 0 | 2 |
| 1 | 8 |
| 2 | 24 (beide Spuren zusammen; bis Version 0.3: 12) |
| 3 | 2, je bis zu 6 Subagenten, keine Fremdmodell-Anfrage |
| 4 | 6, je bis zu 6 Subagenten, Fremdmodell nur nach 5.5 |
| 5 | 6 (beide Spuren zusammen), je bis zu 6 Subagenten, höchstens 4 Fremdmodell-Anfragen (eine für den Abgleich in Spur P, drei in Spur K) |
| 6 | 12, je bis zu 6 Subagenten, höchstens 2 Fremdmodell-Anfragen (nur Aussagen-Abgleich des Endsatzes) |
| 7 | 3, je bis zu 4 Subagenten, keine Fremdmodell-Anfrage. Dazu ein Prüfer außerhalb der Runden (Abschnitt 3) |
| 8 | 10, je bis zu 6 Subagenten, höchstens 3 Fremdmodell-Anfragen (eine Wegprüfung, zwei für den Aussagen-Abgleich des Endsatzes). Tor nach Runde 2 (Abschnitt 3) |
| 9 | 1, bis zu 4 Subagenten, keine Fremdmodell-Anfrage |
| 10 | 3, je bis zu 4 Subagenten, keine Fremdmodell-Anfrage |
| 11 | 10, je bis zu 6 Subagenten, höchstens 3 Fremdmodell-Anfragen (eine Wegprüfung, zwei für den Aussagen-Abgleich des Endsatzes). Tor nach Runde 2 (Abschnitt 3) |
| 12 | 10, je bis zu 6 Subagenten, höchstens 3 Fremdmodell-Anfragen (eine Wegprüfung mit GPT 6.2 Astra, zwei für den Aussagen-Abgleich des Endsatzes mit GPT 6.2 Sol). Tor nach Runde 2 (Abschnitt 3) |
| 13 | 5, je bis zu 4 Subagenten, höchstens 3 Fremdmodell-Anfragen (eine Wegprüfung mit GPT 6.2 Astra, zwei für den Aussagen-Abgleich des Endsatzes mit GPT 6.2 Sol). Tor nach Runde 2 (Abschnitt 3) |
| 14 | 5, je bis zu 4 Subagenten (Threads zählen wie Subagenten), höchstens 3 Fremdmodell-Anfragen (eine Wegprüfung mit GPT 6.2 Astra, zwei für den Aussagen-Abgleich der Endsätze mit GPT 6.2 Sol). Tor nach Runde 2 (Abschnitt 3) |
| 15 | 5, je bis zu 4 Subagenten (Threads zählen wie Subagenten), höchstens 3 Fremdmodell-Anfragen (eine Wegprüfung mit GPT 6.2 Astra, zwei für den Aussagen-Abgleich der beiden Sätze mit GPT 6.2 Sol). Tor nach Runde 2 (Abschnitt 3) |

In Stufe 16 gibt es keine Runden im Sinn dieses Abschnitts; das Budget steht im Abschnitt der Stufe.

Die Zahlen sind Startwerte. Nur Justus ändert sie.

**Abbruchregeln:**

1. **Budget erschöpft:** Stufe endet, Abschlussbericht mit dem Erreichten
2. **Stillstand:** 3 Runden in Folge ohne Fortschritt: Spur endet mit Status aufgegeben. Als Fortschritt einer Runde zählt nur:
   - a) ein neues Artefakt mit Status geprüft, das eine Schranke des Zielformats ändert oder einen benannten Fall der Fallunterscheidung ausschließt
   - b) eine neue Behauptung dieser Art mit Status behauptet, die ein Prüfer und ein Fremdmodell unabhängig voneinander bestätigt haben. Sie muss bis zum Ende der übernächsten Runde Status geprüft haben. Sonst zählt sie nachträglich nicht, und der Zähler wird neu berechnet

   In den Stufen 5, 6, 8, 11, 12, 13, 14 und 15 gilt stattdessen die jeweilige Fortschrittsregel aus Abschnitt 3. In den Stufen 7, 9, 10 und 16 wird diese Regel nicht angewandt.

   Die Bestätigung eines schon bekannten Werts zählt nicht. Jeder Runden-Eintrag im Logbuch nennt den Zählerstand je Spur und, bei Fortschritt nach b), die Frist.

   Übergang zu Version 0.3: B-008 und B-009 zählen als Fortschritt von Spur A in Runde 3 der Stufe 2. Ihre Frist für Status geprüft ist das Ende von Runde 5. B-010 zählt nicht.

   Übergang zu Version 0.4 (bis Version 0.4 in Abschnitt 5.4, verschoben, weil Prüfer Abschnitt 5 lesen): Die Aussagen-Abgleiche zu B-008, B-009, B-012 und B-013 und die Prosa-Prüfung von B-014 werden in Runde 9 der Stufe 2 mit unbeeinflussten Prüfern wiederholt. Die vorhandenen Urteile von GPT 6.2 Sol gelten weiter. Bestätigen die neuen Prüfer die vier Abgleiche, gelten die Fristen aus Runde 3 und Runde 6 als gehalten. Bestätigt der neue Prüfer B-014, zählt das als Fortschritt in Runde 9, mit Frist Ende Runde 11. Bis dahin bleiben die Statuseinträge mit Vorbehalt stehen.
3. **Überholt:** Der Literaturwächter findet das Ziel anderswo gelöst: Arbeit stoppt sofort. Der Rest der Runde prüft das fremde Ergebnis nach
4. **Fundamentfehler:** Stufe 0 oder 1 findet einen Fehler in einer Quelle: Stopp, Bericht an Justus, keine Weiterarbeit auf dem fehlerhaften Fundament

Kein Agent verlängert ein Budget oder setzt eine Abbruchregel aus. Das gilt auch für den Orchestrator.

---

## 7. Literaturwache

Zu Beginn jeder Sitzung, vor jeder anderen Arbeit:

- neue Fassungen von arXiv:2609.14393 und arXiv:2609.22054
- neue Commits im Repo fallnlove/mm325_proof
- neue arXiv-Arbeiten zu „tensor rank", „matrix multiplication", „lower bound" in cs.CC seit dem letzten Eintrag
- im Repo github.com/openai/math: neue Commits, neue Familien in `CONTENTS.md`, neue Verzeichnisse in `preprints/` (Entscheidung von Justus vom 25.11.2026)
- im Register Palomar (palomar-registry.org): Einträge zum Tensorrang von Matrixmultiplikations-Formaten (seit Version 0.7)

Ergebnis mit Datum in `lit/WACHE.md`, auch wenn nichts Neues da ist.

---

## 8. Aufbau des Repos

```
PROTOKOLL.md        diese Datei
CLAUDE.md           Kurzregeln, die jede Claude-Sitzung im Repo automatisch lädt
README.md           englische Übersicht für Außenstehende
STATUS.md           aktuelle Stufe, laufende Aufträge, verbrauchte Runden
LOG.md              ein Eintrag pro Runde, nur anhängen, nie umschreiben
behauptungen/       eine Datei pro Behauptung: Aussage, Herkunft, Artefakt
pruefvermerke/      Status, Prüfurteile, Vorbehalte, Übersicht (für Prüfer gesperrt)
archiv/             ausgelagerte Altbestände (für Prüfer und unabhängige Sucher gesperrt)
versuche/           gescheiterte Ansätze mit Grund des Scheiterns
lean/               Lean-Projekt
verfahren/          Verfahren als Datendateien
pruefer/            die beiden Prüfprogramme
lit/                QUELLEN.md, WACHE.md, LIZENZEN.md, Notizen
palomar/            Anforderungen des Registers und Belege (seit Stufe 5)
```

Gescheiterte Ansätze bleiben erhalten. Wer einen Ansatz beginnt, liest zuerst `versuche/`.

Ein Logbuch-Eintrag enthält: Datum, Rundennummer, Aufträge, gelieferte Dateien, neuer Status je Behauptung, Entscheidung für die nächste Runde.

Dazu der Verbrauch der Runde: Zahl der Subagenten, Dauer von der Vergabe bis zum letzten Merge, Zahl der Fremdmodell-Anfragen. Dauern stammen aus den Git-Zeitstempeln, nicht aus Angaben der Threads.

---

## 9. Veröffentlichung und Redlichkeit

- Das Repo ist öffentlich. Die README nennt offen, dass KI-Modelle die Arbeit leisten, und welche
- Fremde Ergebnisse werden mit Quelle genannt. Eine Formalisierung von Yangs Beweis ist Yangs Satz, nicht unserer
- Ein Ergebnis wird erst nach Status **geprüft** und nach Freigabe durch Justus öffentlich als Ergebnis bezeichnet
- Meldeweg nach Freigabe: Eintrag im Register Palomar und Release im Repo mit Zenodo-DOI. Bei Palomar reicht nur Justus selbst ein. Keine Mails, keine Posts, keine Einreichungen, keine Pull Requests an fremde Repos durch Agenten
- Auch negative Ergebnisse (aufgegeben, mit Begründung) werden als Release festgehalten

---

## 10. Startauftrag für den Orchestrator-Chat

> Lies PROTOKOLL.md, STATUS.md und LOG.md im Repo. Du bist der Orchestrator mit den Rechten aus Abschnitt 11. Führe zuerst die Literaturwache nach Abschnitt 7 aus. Arbeite dann die aktuelle Stufe in Runden nach Abschnitt 6 ab: höchstens so viele Subagenten pro Runde, wie Abschnitt 6 erlaubt, jeder mit genau einem Auftrag und einer Zieldatei, keine Abhängigkeiten innerhalb einer Runde. Gib Prüfern und unabhängigen Suchern eine Positivliste nach Abschnitt 4. Prüfe nichts selbst, sondern vergib Prüfaufträge nach Abschnitt 5. Beantworte Rückfragen der Threads selbst und merge ihre Pull Requests nach Abschnitt 11.2. Schreibe nach jeder Runde LOG.md und STATUS.md und stelle sie ein. Wechsle die Stufe nach Abschnitt 3 selbst. Halte nur in den Fällen aus Abschnitt 11.4 an und berichte dann in fünf Sätzen.

---

## 11. Git-Regeln und Rechte des Orchestrators

Testweise seit 25.11.2026: Der Orchestrator führt das Projekt ohne Rückfragen an Justus.

### 11.1 Für jeden Thread und Subagenten

- Committe deine Zieldatei ohne Rückfrage, pushe auf deinen eigenen Zweig und öffne einen Pull Request. Der Titel beginnt mit der Auftragsnummer
- Ändere nur Dateien deines Auftrags
- Kein Force-Push, keine Änderung an der Historie
- Rückfragen gehen an den Orchestrator, nicht an Justus. In Stufe 16 gehen sie an den Begleitchat; was er nicht entscheiden darf (Status, Merge, Änderungen an PROTOKOLL.md und CLAUDE.md, bezahlte Anfragen), geht an Justus
- Commit-Betreffe und Titel von Pull Requests nennen Auftragsnummer und Gegenstand. Sie nennen keine Zählerstände, Fristen, Budgets, Statuswörter oder Urteile, weil Prüfer die Git-Historie sehen. Das gilt auch für den Orchestrator und seine Schreibhand
- In Spur P der Stufe 5 ist der Sammelzweig `portierung` das Ziel der Pull Requests
- In Stufe 6 ist der Sammelzweig `stufe6` das Ziel aller Pull Requests, die Dateien unter `lean/` oder Workflows ändern
- In Stufe 8 ist es der Sammelzweig `stufe8`
- In Stufe 11 ist es der Sammelzweig `stufe11`
- In Stufe 12 ist es der Sammelzweig `stufe12`, auch für Dateien unter `verfahren/`
- In Stufe 13 ist es der Sammelzweig `stufe13`
- In Stufe 14 ist es der Sammelzweig `stufe14`
- In Stufe 15 ist es der Sammelzweig `stufe15`
- In Stufe 16 ist es der Sammelzweig `stufe16`
- In den Stufen 9 und 10 gehen alle Pull Requests an `main`

### 11.2 Rechte des Orchestrators

- Pull Requests der Threads mergen, schließen oder zur Nacharbeit zurückgeben
- Rückfragen der Threads selbst beantworten
- Aufträge anlegen, ändern, neu vergeben oder streichen
- STATUS.md, LOG.md und die Übersicht in `behauptungen/` pflegen und direkt einstellen
- Stufenwechsel nach Abschnitt 3
- Lizenzfragen nach 11.3 entscheiden
- GitHub Actions einrichten, Zweige nach dem Merge löschen

**Merge-Bedingungen:** Der Pull Request ändert nur Dateien seines Auftrags. Er ändert weder PROTOKOLL.md noch CLAUDE.md. LOG.md wird höchstens ergänzt.

**Ein Merge ändert keinen Status.** Was auf `main` liegt, ist damit nicht geprüft. Den Status ändert allein die Prüfung nach Abschnitt 5.

**Falls die Plattform das Mergen verweigert:** Pull Requests der Runde sammeln, Justus einmal pro Runde um den Merge bitten, im Logbuch vermerken.

### 11.3 Lizenzregel

- Fremder Code mit klarer offener Lizenz (Apache 2.0, MIT, BSD): Übernahme erlaubt, mit Quelle und Lizenz in `lit/LIZENZEN.md` und im Kopf der Datei
- Keine oder unklare Lizenz: keine Kopie ins Repo. Stattdessen als externe Abhängigkeit einbinden (Verweis statt Kopie) oder aus dem Paper neu schreiben
- Im Zweifel gilt die zweite Regel

### 11.4 Grenzen

Auch der Orchestrator darf nicht:

- ein Budget verlängern oder eine Abbruchregel aussetzen (Abschnitt 6)
- PROTOKOLL.md oder CLAUDE.md ändern
- selbst beweisen oder prüfen (Abschnitte 4 und 5)
- etwas veröffentlichen oder nach außen Kontakt aufnehmen (Abschnitt 9)
- über Stufe 15 hinaus weiterarbeiten, in Stufe 15 ein anderes Ziel als das dort genannte angreifen oder bei einem Register etwas einreichen. Die Stufen 16, 17 und 18 laufen ohne Orchestrator, nach den Rollen in Abschnitt 4

Er hält an und berichtet an Justus, wenn:

- eine Abbruchregel greift
- das Fertig-Kriterium von Stufe 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14 oder 15 erfüllt ist. Ist in Stufe 5 nur Spur P fertig, berichtet er und arbeitet in Spur K weiter
- die Plattform eine nötige Aktion verweigert und es keinen Ausweg nach diesem Protokoll gibt
- eine Regel dieses Protokolls geändert werden müsste, um weiterzukommen

In den Stufen 16, 17 und 18 gibt es keinen Orchestrator. Ist ihr Fertig-Kriterium erfüllt oder liegt einer der anderen Fälle vor, wird angehalten und an Justus berichtet.
