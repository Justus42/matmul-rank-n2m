Außerhalb der Stufen, ungeprüft, kein Status.

# Entwurf: Stufe 17 (Yang + 1 und Stapleton + 1 im Hauptbaum), schlanke Stufe ohne Orchestrator

Erste Fassung des Begleitchats vom 16.12.2026 für eine Protokollversion 0.19. Sie gilt erst, wenn Justus sie freigibt und die Änderungen an `PROTOKOLL.md` und `CLAUDE.md` selbst mergt. Der Begleitchat ändert keine der beiden Dateien. Vorbild ist Stufe 16 (`erkundung/stufe16-protokollentwurf.md`). Wie dort gibt es keinen Orchestrator.

**Voraussetzung für den Start:** Das Lean-Paket Stapleton + 1 baut vollständig, mit E5 und E6. Der Endsatz `stapleton_plus_one_all` ist dann ohne `sorry` bewiesen (`erkundung/format-npm/lean/paket-stapleton/bericht.md`). Bis dahin bleibt dieser Entwurf liegen. Stand 16.12.: E1 bis E4 bauen, für E5 und E6 sind 2–3 Läufe geschätzt.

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
3. Wahlweise die Folgerungen aus dem Plan `erkundung/format-npm/opus-buendelung-stapleton-yang.md` §7:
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
- **Folgerungen im Eintrag:** ⟨4,2,5⟩ = 32 bei 2 ≠ 0 (Obergrenze aus `paket-425-obergrenze`) gehört eher zu einer eigenen kleinen Story. Gemeint ist der Hinweis zu r-425 in `stand.yml`.
- **Stapleton + 2** (in Bereichen, ⟨4,4,5⟩ ≥ 44) ist bewusst nicht Teil der Stufe. Er folgt als eigene Story, nach der Drittlesung und nach Lean.
- Satznamen und B-Nummern.
- **Palomar:** ob es ein Eintrag wird oder zwei. Der Entwurf geht von einem aus. Pro Repo geht nur eine Einreichung zugleich, also erst nach der Registrierung des Pappus-Eintrags.
