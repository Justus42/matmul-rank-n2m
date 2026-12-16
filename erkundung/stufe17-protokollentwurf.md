Außerhalb der Stufen, ungeprüft, kein Status.

# Entwurf: Stufe 17 (Yang + 1 und Stapleton + 1 im Hauptbaum), schlanke Stufe ohne Orchestrator

Zweite Fassung des Begleitchats vom 16.12.2026, 18 Uhr (erste Fassung 17:50) für eine Protokollversion 0.19. Sie gilt erst, wenn Justus sie freigibt und die Änderungen an `PROTOKOLL.md` und `CLAUDE.md` selbst mergt. Der Begleitchat ändert keine der beiden Dateien. Vorbild ist Stufe 16 (`erkundung/stufe16-protokollentwurf.md`). Wie dort gibt es keinen Orchestrator.

**Voraussetzung für den Start:** Das Lean-Paket Stapleton + 1 baut vollständig, mit E5 und E6. Der Endsatz `stapleton_plus_one_all` ist dann ohne `sorry` bewiesen (`erkundung/format-npm/lean/paket-stapleton/bericht.md`). Bis dahin bleibt dieser Entwurf liegen. Stand 16.12.: E1 bis E4 bauen, für E5 und E6 sind 2–3 Läufe geschätzt.

## Vorbereitung: Ziel in vier Teilen, Machbarkeit offen (Stand 16.12., 18 Uhr)

Justus möchte alle vier Teile im Eintrag haben. Wie realistisch das ist, wird in den nächsten Tagen geprüft. Bis dahin unterscheidet dieser Entwurf zwei Ebenen. Der **Kern** ist sicher, wenn E5 und E6 stehen. Der **Ausbau** wird jeweils nur aufgenommen, wenn sein Tor erreicht ist.

| Teil | Inhalt | Ebene | Tor für die Aufnahme | Stand 16.12. |
|---|---|---|---|---|
| 1 | Schärfe bei p = 2: R(⟨4,2,4⟩) = 26 jeder Körper (B-034, geprüft), R(⟨4,2,5⟩) = 32 bei 2 ≠ 0 | Kern | Lean liegt vor: `paket-425-obergrenze/Upper425Solution.lean` (`rank_four_two_five_eq_32`), `paket-425` | bereit |
| 2 | Absatz im Eintragstext: Konstante n − 2 bei p = 2 scharf, n − 1 ab p = 3; dazu die Neuheitsabgrenzung | Kern | Text, Red-Team-Runde | Rohfassung unten |
| 3 | Mittlere Dimension 3: R(⟨3,3,m⟩) ≥ 6m + 2 über jedem Körper, für m ≥ m₀ | Ausbau | Prosa gegengelesen, danach Lean | offen, Fable-Auftrag `erkundung/auftrag-fable-333-plus-eins.md` |
| 4 | Fortsetzung: Stapleton + 2 in Bereichen (mit ⟨4,4,5⟩ ≥ 44), ⟨4,2,m⟩ ≥ 6m + 3 ab m = 8, ⟨5,2,5⟩ ≥ 39 | Ausbau, auch einzeln | je Satz: Prosa mehrfach gelesen, Lean-Weg geschätzt und gebaut | Lesungen laufen; Machbarkeit `erkundung/auftrag-opus-machbarkeit-plus-eins-paket.md` |

**Zu Teil 3 (berichtigt am 16.12., 21:15, Hinweis von Dot):** Der Satz gilt ab m = 7. Für kleine m ist 6m + 2 schon aus bekannten Schranken richtig, außer bei m = 5 und m = 6:
- m = 1: 9;
- m = 2: R(⟨2,3,3⟩) = 15 ≥ 14;
- m = 3: Ivanov, R(⟨3,3,3⟩) ≥ 21 über jedem Körper, öffentlicher Lean-Satz;
- m = 4: Peng–Wu, R(⟨3,3,4⟩) ≥ 26.

Bei m = 5 und m = 6 (Ziel 32 und 38) ist der Weg offen (`fable-333-plus-eins.md` §7.1). Die frühere Angabe „beste Schranke 19 (Bläser 2003)“ war überholt; im Eintrag fehlt diese Passage.

**Wichtig zu Teil 4:** ⟨5,2,5⟩ ≥ 39 schließt Zustand 71 über die Klassifikation der Flächen minimalen Grades in ℙ⁴. Dafür hat Mathlib nichts. Ohne elementaren Weg bleibt dieser Teil Prosa, kann also nicht in den Eintrag.

**Rohfassung zu Teil 2 (Eintragstext, Entwurf):** Für p = 2 ist das Zusatzglied n − 2 im Allgemeinen nicht zu verbessern: Es wird bei ⟨4,2,4⟩ (26, jeder Körper) und bei ⟨4,2,5⟩ (32, Körper mit 2 ≠ 0) erreicht. Ab p = 3 gilt eins mehr, n − 1. Ein Format mit p ≥ 3, bei dem n − 1 erreicht wird, ist nicht bekannt. Die Schranken verbessern Yang (arXiv:2609.14393, Satz 2) und Stapletons Anspruch (Zenodo 24732045) um eins. In einzelnen Bereichen sind ältere Schranken stärker, nämlich Bläser 1999 mit Substitution sowie Landsberg 2014 über ℂ. Diese Bereiche nennt der Eintrag ausdrücklich. Der Lean-Beweis prüft dabei auch Stapletons Schranke (n+p)m + n − 2 maschinell, unabhängig von dessen Material.

**Stand 16.12., 18:50 (Machbarkeit #1389, E6 #1390, Fable #1392):**
- **Kern:** Er ist fertig gebaut: `stapleton_plus_one_all` ohne `sorry`, Lösungsdatei, Comparator und `plus_one_bundle`. Die Voraussetzung für den Start ist erfüllt.
- **Teil 3:** Fable hat einen Beweisentwurf für ⟨3,3,m⟩ ≥ 6m + 2 ab m₀ = 7 geliefert. Gegenlesung läuft; Lean nach Fable 3 000–5 000 Zeilen.
- **Teil 4:** ⟨4,4,5⟩ ≥ 44 braucht in Lean den Segre-Dimensionssatz (2 600–5 100 Zeilen). 6m + 3 und ⟨5,2,5⟩ ≥ 39 bleiben vorerst Prosa.
- **Folge:** Die Teile 3 und 4 erreichen ihr Tor nicht in 1–3 Wochen. Justus entscheidet:
  - (a) Kern jetzt, Ausbau als zweiter Eintrag;
  - (b) warten.

**Stand 16.12., 21:15 (Dot, Justus):**
- **Umfang des nächsten Eintrags:** Yang + 1, Stapleton + 1, ⟨3,3,m⟩ ≥ 6m + 2 ab m = 7 und die Schärfe mit 26 und 32. Bei 32 gilt die Gleichheit nur in Charakteristik ≠ 2; die Untergrenze 32 gilt über jedem Körper. Nach Etappe 3 von ⟨3,3,m⟩ wird der Umfang eingefroren. Nicht dabei sind Stapleton + 2, 6m + 3, ⟨5,2,5⟩ und A₉.
- **Begriffe im Eintrag:** „Plus eins überall“ ist nur der interne Arbeitstitel. Der Eintrag nennt die genauen Bereiche.
- **Vor den Schlussläufen**, nach der Aufräumrunde, wird der gesamte Einreichungscommit geprüft, einschließlich `erkundung/`: jede `.lean`-Datei mit `module`-Kopf und höchstens 10 000 Zeilen. Erst danach werden die Schlussläufe auf genau diesem Commit festgehalten. Das vermeidet das Größenproblem und den Commit-Hinweis aus dem Pappus-Review.

**Stand 16.12., 20:15:**
- Der Pappus-Eintrag ist registriert (PALOMAR-2026-12-16-000056 v1). Die Warteschlange des Repos ist damit frei.
- **Vor der Portierung** ist eine Aufräumrunde durch Opus vorgemerkt, nach Etappe 2 von ⟨3,3,m⟩:
  - die Kopien aus `paket-n4` zusammenführen;
  - ungenutzte Sätze entfernen;
  - Namen vereinheitlichen, etwa `kerR`/`commonKer`;
  - die Aussagen-Datei glätten.

  Codex und Astra sind dafür nicht vorgesehen.

## Neuer Abschnitt für Abschnitt 3: Stufe 17

### Stufe 17: Yang + 1 und Stapleton + 1 für ⟨n,p,m⟩ im Hauptbaum

Beschlossen von Justus mit Version 0.19. Stufe 17 beginnt mit seiner Startnachricht, frühestens wenn Version 0.19 auf `main` liegt. Sie überführt vorhandene Lean-Dateien aus `erkundung/` in den Hauptbaum `lean/`. Dort prüft sie die beiden Endsätze nach 5.1 und stellt sie in eine gemeinsame Aussagen-Datei, die ein Eintrag bei einem Register sein kann. Sie ist kein neuer Beweisangriff.

**Ausgangslage.**
- **Yang + 1:** `erkundung/n2n/lean/paket-buendel/` beweist `yang_plus_one_all` (#1246). Der Beweis setzt sich zusammen aus Rechteck (`paket-rechteck`), Quadrat (`paket-quadrat`), n = 4 (`paket-n4`, `N4Small`), ⟨4,2,5⟩ ≥ 32 (`paket-425`, `C425End`) und dem geprüften B-034 aus dem Hauptbaum.
- **Stapleton + 1:** `erkundung/format-npm/lean/paket-stapleton/` beweist `stapleton_plus_one_all`, Bauliste `paket-stapleton-module.txt`.
- Gebaut wird bisher nur in Actions, als Kopie in den Baum `lean/`.

**Ziel.** Lean-Sätze im Namensraum `MatMulRank`, über `tensorRank` aus `lean/MatMulRank/Definitions.lean`, ohne Bedingung an den Körper:

1. R(⟨n,2,m⟩) ≥ (n+2)m + n − 2 für 4 ≤ n ≤ m (Yang + 1).
2. R(⟨n,p,m⟩) ≥ (n+p)m + n − 1 für 4 ≤ n ≤ m und p ≥ 3 (Stapleton + 1, günstig orientiert).
3. **Schärfe (Teil 1):** R(⟨4,2,4⟩) = 26 für jeden Körper; R(⟨4,2,5⟩) = 32 für Körper mit 2 ≠ 0, Hypothese `(2 : K) ≠ 0`.
4. **Ausbau (Teile 3 und 4):** nur die Sätze, deren Tor laut Tabelle oben erreicht ist. Jeder nennt seinen Bereich und seine Körperbedingung.
5. Wahlweise die Folgerungen aus dem Plan `erkundung/format-npm/opus-buendelung-stapleton-yang.md` §7:
   - die Transpositionsbrücke `tensorRank_transpose`;
   - die symmetrische Fassung;
   - ein gemeinsamer Bündelsatz `plus_one_bundle`.

   Die Aussagen-Datei soll dadurch übersichtlich bleiben, unter 300 Zeilen.

**Portierung.** Wie in Stufe 16:
- transitiver Abschluss der Importe per Programm, mit SHA-256 im Start-Eintrag;
- zeichengleich nach `lean/YangBounds/`, ohne Kürzen oder Umbenennen;
- ein Workflow-Schritt vergleicht jede portierte Datei mit ihrer Quelle;
- jede nötige Änderung ist eine Abweichung;
- kein `native_decide`, keine eigenen Axiome, `module`-Kopf, höchstens 10 000 physische Zeilen je Datei.

Namenskonflikte zwischen den Paketen fängt die Portierung als Abweichung ab. Dazu gehört `kerR` gegen `commonKer` aus E3.

**Neue Dateien.**
- `lean/MatMulRank/ChallengePlusOne.lean`: gemeinsamer Definitionsblock zeichengleich, die Sätze des Ziels mit `sorry`, nur Lean-Kern und Mathlib;
- `lean/MatMulRank/SolutionPlusOne.lean`;
- `lean/comparatorPlusOne.json`;
- `lean/palomarPlusOne/formalization.yaml`.

**Charakteristik.** Keine Bedingung. Zum Schlusslauf gehört eine Probe über `ZMod 2`, `ZMod 3` und `ZMod 5`, wie in Stufe 16.

**Aussagen-Abgleich.** Zwei Leser, unabhängig voneinander, lesen `ChallengePlusOne.lean`:
- ein Prüfer: frische Sitzung, Positivliste;
- eine Anfrage an GPT 6.2 Sol, hohe Denkstufe, als Batch.

Jeder Leser urteilt über jeden Satz für sich. Bestätigt ein Leser einen Satz nicht, wird angehalten und Justus gefragt.

**Literaturwache** nach Abschnitt 7, mit Zusatzfrage zur Neuheitsabgrenzung. Wo sind bekannte Schranken in Teilbereichen stärker oder gleich?
- Bläser 1999 (FOCS, 5/2 n² − 3n) mit Substitution;
- Landsberg 2014 (nur über ℂ);
- Peng–Wu und Wu–Peng;
- Stapletons Anspruch (n+p)m + n − 2.

Vorarbeit ohne Status:
- `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`;
- `erkundung/format-npm/chatgpt-literaturwache-445.md` §3;
- `erkundung/literatur/begleitchat-lesung-nazarov-2023.md`.

Der Eintragstext nennt die Bereiche, in denen die Schranke neu ist, und behauptet nicht pauschal Neuheit.

**Abbruchregel 3.** Sie greift nur, wenn eine fremde Arbeit eine der beiden Schranken in ihrem ganzen Bereich über jedem Körper beweist. Dann wird angehalten und Justus gefragt.

**Zweig.** Sammelzweig `stufe17` aus `main`, in die Workflows aufgenommen. Pull Requests, die `lean/` oder Workflows ändern, gehen dorthin. Einen Merge nach `main` gibt nur Justus frei.

**Red-Team-Runden (vor der Einreichung, nach dem Schlusslauf).** Drei Leser lesen unabhängig voneinander die Aussagen-Datei, die Lösungsdatei, `formalization.yaml` und den Eintragstext: Gemini 4 Neon (Antigravity), Claude Fable und GPT 6.2 Astra. Die Frage ist dieselbe wie in Stufe 16. Hinzu kommt die Neuheitsabgrenzung. Herkunft und erwünschtes Ergebnis werden nicht mitgegeben. Jeder Fund wird in einer Datei beantwortet.

**Fertig, wenn:** beide Sätze nach 5.1 geprüft sind; oder ein Leser den Aussagen-Abgleich nicht bestätigt; oder das Budget erschöpft ist; oder Abbruchregel 3 greift. Dann folgt ein Bericht.

**Budget.** Höchstens zwölf Claude-Code-Sitzungen: Portierung, Lean-Dateien, Prüfer, Nacharbeit. Fremdmodelle: eine Anfrage an GPT 6.2 Sol für den Aussagen-Abgleich, je eine an Claude Fable und GPT 6.2 Astra für die Red-Team-Runden. Neon läuft über Antigravity. Jede Anfrage gibt Justus einzeln frei.

## Abschnitt 4: Rollen in Stufe 17

Wie in Stufe 16:
- Koordination durch den Begleitchat;
- Aufträge an frische Claude-Code-Sitzungen;
- Prüfer mit Positivliste;
- den Status setzt Justus, der Begleitchat überträgt ihn als Schreibhand;
- Merge nur durch Justus.

## Nötige Änderungen an bestehenden Stellen

- Abschnitt 11.4 und `CLAUDE.md` („nicht über Stufe 15 hinaus“): Zusatz, dass auch Stufe 17 ohne Orchestrator nach den Rollen oben läuft.
- `CLAUDE.md` Regel 2: Portierungs- und Lean-Aufträge der Stufe 17 aufnehmen.
- `CLAUDE.md` Regel 3: Sammelzweig `stufe17` aufnehmen.
- `CLAUDE.md` Regel 6: In Stufe 17 setzt Justus den Status.

**offen:**
- **Teile 3 und 4:** Welche davon rechtzeitig ihr Tor erreichen, entscheidet die Machbarkeitsanalyse. Sonst gibt es zwei Wege: die Stufe mit dem Kern beginnen und den Ausbau als zweiten Eintrag nachreichen, oder die Stufe verschieben. Das entscheidet Justus.
- Satznamen und B-Nummern.
- **Palomar:** ob es ein Eintrag wird oder zwei. Der Entwurf geht von einem aus. Pro Repo geht nur eine Einreichung zugleich, also erst nach der Registrierung des Pappus-Eintrags.

## Nachtrag 16.12., 21:45 (Justus)

- **⟨3,2,9⟩ = 45** (A₉, Lean in der Erkundung) kommt in den Eintrag, als Baustein der ⟨3,2,m⟩-Familie unter „plus eins für ganze Familien“. Das ersetzt die Zeile „nicht dabei: A₉“ oben.
- **A₁₀ und A₁₁:** Justus sind ein paar Runden Arbeit die bessere Story wert. Fallen beide, gilt Yang + 1 für jedes m, und R(⟨3,2,m⟩) = 5m für m = 9, 10, 11. Auftrag an Astra: `erkundung/char2-allgemein/auftrag-codex-astra-a10-a11.md`.
- **⟨3,3,m⟩:** Hält Astras m = 5, 6 (#1412) der Gegenlesung stand, kommt eine Lean-Etappe 4 dazu. Der Satz lautet dann „ab m = 5“. Der Text nennt m ≤ 4 mit Quelle.
- **Einfrieren:** Der Umfang wird nicht mehr nach Etappe 3 eingefroren, sondern wenn A₁₀/A₁₁ steht oder aufgegeben ist.

## Nachtrag 16.12., 22:15 (Dot)

- **Erzählung, falls A₁₀ und A₁₁ fallen:** R(⟨3,2,m⟩) = 5m für m = 9, 10, 11 über jedem Körper. Das ist das Gegenstück zu Pappus (B-043, R ≤ 5m − ⌊m/16⌋): Nahe am Anfang ist 5m zwingend, weiter draußen lässt es sich unterbieten. Den ersten Knick nicht behaupten, denn m = 12 steht bei 59 oder 60.
- **⟨4,2,5⟩ in Charakteristik 2** bleibt 32 ≤ R ≤ 33 (`erkundung/n2n/chatgpt-425-wang-pilot.md`). Die Schärfe 32 gilt also wie geplant nur bei 2 ≠ 0.

## Nachtrag 16.12., 22:30 (Justus, Dot, Begleitchat): zwei getrennte Einträge

Dieser Nachtrag ersetzt die Nachträge von 21:45 und 22:15, soweit sie widersprechen.

- **Stufe 17 fragt: Wie lassen sich Untergrenzen für ganze Familien verbessern?** Umfang:
  - Yang + 1;
  - Stapleton + 1;
  - ⟨3,3,m⟩ ≥ 6m + 2 ab m = 5, mit m ≤ 4 aus der Literatur mit Quelle;
  - die Schärfe 26 und 32 (32 nur bei 2 ≠ 0).
- **Nicht in Stufe 17:** A₉, A₁₀, A₁₁, m = 12, Stapleton + 2, 6m + 3, ⟨5,2,5⟩.
- **Einfrieren:** nach Lean-Etappe 4 (m = 5, 6), sobald die Gegenlesung (#1415) und der Lean-Bau sauber sind. Stufe 17 wartet nicht auf A₁₀.
- **Zweiter, späterer Eintrag:** kleine ⟨3,2,m⟩. Er fragt: Wie lange sind fünf Produkte pro Spalte tatsächlich unvermeidbar? Das ist das Gegenstück zu Pappus (B-043).
  - Kern: A₉ (R = 45, Lean vorhanden), dazu A₁₀ und A₁₁, wenn sie fallen.
  - Bonus mit dem größten erzählerischen Wert: m = 12. Sind 10, 11 und 12 exakt 5m, dann ist 13 über Körpern mit mindestens drei Elementen die erste Breite unter 5m (13–15 sind dort mit 5m − 1 geprüft, B-043).
  - A₉ wird nicht auf unbestimmte Zeit zurückgehalten. Bleiben A₁₀ und A₁₁ länger offen, wird der 45er eigenständig veröffentlicht (Dot).
- **Budgetregel A₁₀ (Dot):** Nach Runde 2 wird nur dann direkt weiter Budget eingesetzt, wenn ein ganzer Restzweig fällt oder ein neues Lemma mehrere offene Fälle auf einmal erfasst. Eine nochmals kürzere Fallliste reicht nicht.

## Nachtrag 16.12., 23:00: Umfang eingefroren

- **Lean-Etappe 4b steht** (#1423): `three_three_plus_one_ge_five`, m ≥ 5, über jedem Körper. Der Umfang von Stufe 17 ist damit **eingefroren**:
  - Yang + 1;
  - Stapleton + 1 mit Bündelsatz;
  - ⟨3,3,m⟩ ≥ 6m + 2 ab m = 5;
  - die Schärfe 26 und 32 (32 bei 2 ≠ 0).
- **Aufräumrunde vergeben:** `erkundung/stufe17-vorbereitung/auftrag-opus-aufraeumrunde.md`. Sie liefert ein Paket `paket-plus-eins` mit gemeinsamer Aussagen-Datei. Stufe 17 portiert dann dieses Paket, nicht die alten.
- **Prüfung auf `module`-Kopf und Zeilenzahl:** Am Kopf von #1423 erfüllen alle 461 `.lean`-Dateien beides. Vor den Schlussläufen wird das wiederholt.
- **Noch offen vor dem Start:**
  - dieser Entwurf als Fassung 0.19 von `PROTOKOLL.md` und `CLAUDE.md`, an den eingefrorenen Umfang angepasst; das ändert nur Justus selbst;
  - der Eintragstext (Teil 2) mit dem Absatz zu ⟨3,3,m⟩ und der Literatur für m ≤ 4.
