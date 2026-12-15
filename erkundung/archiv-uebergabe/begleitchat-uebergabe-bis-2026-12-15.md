Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe des Begleitchats außerhalb der Stufen (Stand 14.12.2026, 16 Uhr)

Diese Datei ist für den nächsten Chatverlauf, der den Begleitchat fortführt. Sie fasst Rolle, Regeln, Stand und offene Punkte zusammen. Maßgeblich bleiben `PROTOKOLL.md`, `CLAUDE.md` und `LOG.md`.

## Rolle

- Der Begleitchat liest und rechnet Ausgaben anderer Agenten nach: Claude Code, ChatGPT, Gemini, GPT 6.2 Astra, Claude Fable.
- Er legt sie mit Lesenotiz und LOG-Eintrag über eigene Pull Requests ab.
- Er schreibt Aufträge für die anderen Agenten und prüft die Literatur.
- Er setzt keinen Status und führt keine Prüfung nach Abschnitt 5 durch.
- Justus ist Arzt und kein Programmierer. Er will geduzt werden, schätzt ehrlichen Widerspruch und muss mit Tokens sparsam sein.
- Modellwahl: Der Begleitchat läuft mit Opus 5.5 (high). Claude Fable und GPT 6.2 Astra nur für Grundsatzentscheidungen und Engstellen. ChatGPT (Abo, ohne Kosten je Anfrage) ist der Hauptrechner für Prosa; Antigravity (Gemini 4 Neon, Modell und Reasoning-Stufe immer angeben) für Gegenlesungen außerhalb von OpenAI; Claude Code (Opus) für Lean und Rechnerläufe.
- Merge: Justus mergt selbst. Vor jedem Push prüfen, ob der Ziel-PR schon gemergt ist; dann neuer Zweig von `main`.

## Regeln für Ablagen

- Die erste Zeile jeder Datei lautet „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze tragen eine Marke: „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- PR-Titel und Commit-Betreff sind gleich. Sie enthalten keine Ziffern, keine Zahlwörter und kein Urteil. Auch tiefgestellte Ziffern zählen (also nicht „A₉“ im Titel).
- `LOG.md` wird nur ergänzt. Der nächste Teil steht im Abschnitt „Neuester Stand“.
- Nicht geändert werden `PROTOKOLL.md`, `CLAUDE.md`, `lean/`, `ergebnisse/` und `lit/`. Kein Force-Push.
- Gegenlesungen macht ein anderes Modell als der Autor. Fable ist ein Claude-Modell; nach Fable liest ein Nicht-Claude-Modell.
- Bezahlte Modelle über die Bridge laufen nur nach ausdrücklicher Freigabe **der einzelnen Anfrage** durch Justus. Eine allgemeine Absprache („Astra als Rückfall“) genügt nicht.
- Urheberrechtlich geschützte PDFs kommen nicht ins öffentliche Repo.
- **Leseregel in Claude-Aufträgen außerhalb der Stufen** (Justus, 10.12.2026): `CLAUDE.md` ist für die Stufen gebaut. Jeder Auftrag an Claude Code oder Opus außerhalb der Stufen enthält die Zeile, dass Regel 1 wie die Ausnahme für Prüfer gilt (nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md`, `LOG.md`) und dass die Regeln 3 und 4 dort nicht gelten. Anlass: Offenlegung in PR #866.
- **Zuschnitt von ChatGPT-Aufträgen** (Absprache mit Justus vom 07.12.2026, nach zwei überlangen Läufen): ein Ziel pro Auftrag, Rechnung oder Beweis, nicht beides. Höchstens zwei Teilfragen, mit Abbruchregel („liefere den Zwischenstand, wenn Schritt X nicht schließt“). LP- und andere Rechnungen gehen an Claude Code. Nachhaken in einem hängenden Lauf zählt nicht als Folgelauf.

## Arbeitsweise mit Git

- Arbeitskopie anlegen: `git worktree add -q -b ZWEIG ../logNN BASIS`. Ist ein LOG-PR noch offen, wird auf dessen Zweig aufgebaut. Den Zweig vorher holen mit `git fetch origin Z:refs/remotes/origin/Z`.
- Prüfen, dass die Arbeitskopie existiert, bevor etwas geschrieben wird.
- Pushen: `git -c push.negotiate=true push -q -u origin ZWEIG`.
- PR öffnen: `gh api repos/Justus42/matmul-rank-n2m/pulls -X POST -f title=… -f head=… -f base=main -f body=…`. GraphQL ist gesperrt.

## Werkzeuge

- **Gemini-Bridge:**
  - `ask_openrouter` mit Modell `openai/gpt-6.2-astra`, `batch: true` und Dateien aus dem Repo.
  - `ask_gemini` mit `gemini-4-neon` im Batch, `max_output` ≤ 32768. Synchrone Aufrufe brachen mit HTTP 524 ab.
  - `ask_claude` (seit 06.12.2026) mit `claude-fable-5-2` oder `claude-opus-5-5`, `batch: true`, Dateien aus dem Repo; bezahlt über das Console-Guthaben.
  - Abholen mit `batch_job`: `id`, `repo`, `ref`, `save_to` (Ordner `openrouter`, `gemini` oder `claude`).
- **Claude Console (Fable):** Justus fügt den Auftrag von Hand ins Playground ein.
  - Einstellungen: Modell `claude-fable-5-2`, max tokens 128000, Aufwand „Hoch“. Das Aufgabenbudget (Beta) ist zu empfehlen.
  - Ohne Aufgabenbudget hat ein Lauf alles mit Nachdenken verbraucht und keine Antwort geliefert. Ein Folgeauftrag im selben Verlauf hat dann funktioniert.
  - **Keine Folgeaufträge, die nach dem Denken oder Zwischenstand fragen.** Am 06.12.2026 wurde ein solcher Folgeauftrag („auf Grundlage deiner bisherigen Überlegungen“) fünfmal mit `stop_reason: refusal`, Kategorie `reasoning_extraction`, abgelehnt (Nutzungsbedingungen); jeder Versuch kostet die volle Eingabe samt Denkblock. Nach einem Lauf ohne Text frisch neu anfangen, mit Aufgabenbudget.
  - **Ausnahme Bridge (08.12.2026):** Eine Fortsetzung mit `continue_from` und der neutralen Bitte „Schreibe jetzt die Antwort auf den Auftrag … Beginne sofort mit dem Text.“ wurde nicht abgelehnt und lieferte die Antwort (~1,04 US-$, Eingabe samt Denkblock rund 194.000 Tokens). `ref` muss dabei die volle Commit-ID sein.
- **Weitere Modelle über die Bridge:** `openai/gpt-6.2-sol` (ein Viertel des Astra-Preises), Kimi, DeepSeek. Astra-Läufe kosteten zuletzt rund 0,50 US-$.
- **Gemini-App:** Prompts kurz halten, sonst bricht die Antwort ab; Formeln als Text verlangen. Die Begleitdatei anhängen.

## Orientierung

- **Zuerst `erkundung/LANDKARTE.md` lesen** (Stränge, bester Stand mit Marke, maßgebliche Dateien, Offenes, Sackgassen). Diese Übergabe enthält nur Rolle, Regeln, Werkzeuge und den laufenden Stand.
- Ältere Stände: `erkundung/archiv-uebergabe/begleitchat-uebergabe-bis-2026-12-14.md` (unverändert). `erkundung/lage-n2m.md` ist veraltet (06.12.).
- Nach jedem Arbeitsblock: kurzen Nachtrag unten anfügen; die Landkarte bei Standwechseln eines Strangs nachführen (Zeile ändern, nicht anhängen).

## Neuester Stand (14.12.2026, 16 Uhr) – zuerst lesen

Alles außerhalb der Stufen und ungeprüft, soweit nicht B-Nummer. Status setzt nur Justus. Letzter LOG-Teil: der **525.** Der nächste ist der **526.**

### Entscheidungen von Justus (14.12.)

- **Stufe 16 beendet** (Merge von #1143 als Feststellung). Palomar-ID für B-043 steht aus (Registrierung beantragt 13.12., 21:08:18 UTC). Sobald sie da ist: ID nachtragen (STATUS, pruefvermerke, README), README von Grund auf neu (Claude Code, englisch, „proved“ nur laut STATUS, Stränge getrennt). Ab etwa 48 Stunden Wartezeit fragt Justus selbst beim Support nach.
- **Meldungen nach außen:** ⟨4,2,5⟩ erst nach Lean, dann Palomar vor Leaps und Lille, kein Preprint. Zenodo und Manuskript zurückgestellt. Allgemein: erst Palomar, dann Leaps/Lille, Meldungen schreibt Justus (Regel 9).
- **Einreichungen:** m = 9 und Yang + 1 sind zwei Geschichten, also zwei Palomar-Einträge. Eine schlanke Stufe 17 (nur Portierung und Prüfung) für beide ist denkbar; Protokollentwurf schreibt der Begleitchat auf Zuruf.
- **Sperre „Keine allgemeine SAT- oder Flip-Graph-Suche“ (STATUS, 25.11.):** bezog sich auf ungezielte Suche in Spur B; gezielte Suchen als Ansatzpunkt für Forschung sind erlaubt (Klarstellung 14.12., 15:48).
- **Arbeitsweise „Zange“:** exakte Werte suchen, um auf allgemeine Sätze zu kommen; große Schranken nutzen, um exakten Werten näher zu kommen. Arbeitshypothese: Körpergröße als Ressource.

### Laufend

- **Flip-Graph** ab eigenen Verfahren (m = 25 bis 30, GF(3) und GF(2) gleich gewichtet), Claude Code; bislang kein Fund. Erwartung gering: die frühere GF(2)-Suche fand nicht einmal 80 → 79 bei m = 16.
- **Yang + 1 in Lean:** `rectangle_rank_ge` für alle 5 ≤ n ≤ m über jedem Körper, PR #1159 (Paket `erkundung/n2n/lean/paket-rechteck/`), Actions grün (beide Pakete), nur Standardaxiome, Comparator nicht gelaufen. Nächstes: unabhängiger Aussagen-Abgleich (Nicht-Claude-Modell), dann Stufe 17.

### Nächste Schritte (Vorschlag Begleitchat)

1. Aussagen-Abgleich `RectStatements.lean` gegen Prosa (ChatGPT oder Neon).
2. Protokollentwurf Stufe 17 (m = 9 und Yang + 1, zwei Aussagen-Dateien).
3. Nach dem Flip-Graph-Ergebnis: Dossier aus der Landkarte, dann offener Fable-Auftrag zur Musteranalyse; optional eigener Fable-Auftrag zu ⟨5,2,5⟩ bei Länge 38 (Yang + 2, offene Profile T1–T3, V).
4. Spektral- und Produktschranke ruhen als gegengelesener Prosa-Befund (Lean würde Yangs Satz 2 erfordern).

## Nachträge

- **14.12., 16 Uhr:** #1159 (Rechteck in Lean) und #1160 gemergt. Aussagen-Abgleich ChatGPT (`erkundung/n2n/chatgpt-aussagenabgleich-rechteck.md`): Definitionsblock zeichengleich, vier Satzköpfe zeichengleich, Aussage nicht leer, genau Yang + 1 für m ≥ n ≥ 5. Formulierung nach außen: „Yangs Satz 2 plus eins für alle m ≥ n ≥ 5“, nicht „in seinem ganzen Bereich“ (n = 4 fehlt). Nächstes: Protokollentwurf Stufe 17.
- **14.12., 17 Uhr:** #1161 gemergt. Protokollentwurf Stufe 17 abgelegt (`erkundung/stufe17-protokollentwurf.md`, LOG 510. Teil). Offen bei Justus: Satzname A, Übernahme von `RectStatements.lean`, schlankes Red-Team, Reihenfolge der Einreichungen. Nächster LOG-Teil: der 511.
- **14.12., 17:30 Uhr:** Dossier und ChatGPT-Auftrag zu Yang + 1 bei n = 4 abgelegt (LOG 511. Teil). Nächster LOG-Teil: der 512.
- **14.12., 18 Uhr:** #1162 und #1163 gemergt. ChatGPT zu n = 4 abgelegt: Zweikernbarriere (I1, P7) nachgerechnet, Gegenlesung durch Neon beauftragbar. Flip-Graph (#1164) ohne Treffer, Lesenotiz abgelegt. Nächstes: Dossier und Fable-Auftrag zur Musteranalyse; Folgefrage n = 4: Verallgemeinerung von (I1) auf s-dimensionale Kerne oder Zweig δ ≥ 1. Nächster LOG-Teil: der 513.
- **14.12., 20 Uhr:** #1164 und #1165 gemergt. Neon bestätigt (I1, P7, K5), Datei steht aus. Aufträge Mehrkern (ChatGPT) und Musteranalyse (Fable, in sich geschlossen) abgelegt (LOG 513. Teil). Nächster LOG-Teil: der 514.
- **14.12., 20:30 Uhr:** Mehrkern (ChatGPT) und Musteranalyse (Fable, #1168) abgelegt bzw. gelesen; Gleichheitsfamilie δ = 0, ρ = 5 als nächster Angriff beauftragbar (LOG 514. Teil). Offen: #1167, #1168 mergen; Gegenlesung von Fables §1 durch ein Nicht-Claude-Modell. Nächster LOG-Teil: der 515.
- **14.12., 21 Uhr:** Gleichheitsfamilie ρ = 5, δ = 0 (ChatGPT) abgelegt und nachgerechnet; Aufträge Neon (Gegenlesung) und ChatGPT (Gleichheitsfall δ ≥ 1) abgelegt (LOG 515. Teil). Offen: #1167, #1168, #1169 und dieser PR mergen. Nächster LOG-Teil: der 516.
- **14.12., 21:30 Uhr:** #1167 bis #1170 gemergt. Gleichheitsfall δ ≥ 1 (ChatGPT) abgelegt und nachgerechnet; Neon bestätigt die Gleichheitsfamilie (#1171). Aufträge Neon (Gegenlesung Gleichheitsfall δ ≥ 1) und ChatGPT (Fast-Gleichheit dim D = m − 6) abgelegt (LOG 516. Teil). Nächster LOG-Teil: der 517.
- **14.12., 22 Uhr:** #1172 gemergt. Fast-Gleichheit (ChatGPT) abgelegt und nachgerechnet; Neon bestätigt den Gleichheitsfall δ ≥ 1 (#1173). Eigene Büschelschranke δ ≤ 2, Berichtigung der Zählungen. Aufträge Neon (Fast-Gleichheit plus Büschelschranke) und ChatGPT (δ = 2-Familie) abgelegt (LOG 517. Teil). Nächster LOG-Teil: der 518.
- **14.12., 22:30 Uhr:** #1173 und #1174 gemergt. δ = 2 ausgeschlossen (ChatGPT, nachgerechnet); Kettenschluss ⟨4,2,8⟩ ≥ 50, ⟨4,2,9⟩ ≥ 56 in Prosa. Aufträge Neon (δ = 2 und Kettenschluss) und ChatGPT (kleine Kerne m = 6, 7) abgelegt; der Neon-Auftrag zu Fast-Gleichheit und Büschelschranke vom 22-Uhr-Stand ist noch offen (LOG 518. Teil). Vor jeder Außendarstellung: alle Gegenlesungen, Literaturwache, Zusammenschau. Nächster LOG-Teil: der 519.
- **14.12., 23 Uhr:** #1175, #1176 gemergt; #1177 (Neon: δ = 2, Kettenschluss, P_s tragen) offen. Kleine Kerne (ChatGPT) abgelegt und nachgerechnet; Stand in Prosa R(⟨4,2,m⟩) ≥ 6m + 2 für m = 6 bis 9, Lille-Obergrenzen 39, 45, 51, 58. Aufträge Neon (kleine Kerne) und ChatGPT (Literaturwache) abgelegt (LOG 519. Teil). Danach: zusammenhängende Beweisfassung, Entscheidung Lean. Nächster LOG-Teil: der 520.
- **14.12., 23:30 Uhr:** #1177, #1178 gemergt; #1179 (Neon: kleine Kerne tragen) offen. Literaturwache ⟨2,4,m⟩ ohne Vorrang und Gegenbeleg. Alle Glieder der Kette m = 6 bis 9 von Neon gegengelesen. Auftrag Beweisfassung (ChatGPT) abgelegt (LOG 520. Teil). Offen bei Justus: Lean, Eintrag, eine zweite Gesamtlesung durch ein neues Modell. Palomar-ID zu B-043 weiter ausstehend. Nächster LOG-Teil: der 521.
- **14.12., 22 Uhr (Nachtrag):** #1179, #1180 gemergt. Beweisfassung ⟨4,2,m⟩ (ChatGPT) abgelegt; Auftrag Fable-Gesamtlesung abgelegt. Neon-Lesungen alle aus einer Sitzung. Palomar: eine Einreichung je Repo gleichzeitig. Dots Vorschlag zu Strang 8 im LOG 521. Nächster LOG-Teil: der 522.
- **14.12., 22:30 Uhr:** #1182 gemergt. Moonshots abgelegt: ⟨4,2,m⟩ für alle m ≥ 10 (ChatGPT, nachgerechnet, nicht gegengelesen; Gegenlesungsauftrag abgelegt), ⟨5,2,5⟩ Teilresultat, geparkt. Fable-Gesamtlesung als #1183. Nächster LOG-Teil: der 524.
- **14.12., 23 Uhr:** #1183 bis #1185 gemergt. Gemini-Rückmeldung und Dots Ziele abgelegt; Fable-Auftrag Grundfragen abgelegt (nach der Gegenlesung n4 alle m). Nächster LOG-Teil: der 525.
- **15.12., morgens:** #1187 gemergt, #1188 (Fable-Grundfragen) offen. ChatGPT n = 6 abgelegt. Vier Aufträge abgelegt (zweite Familie, Modellabgleich, Hesse-Superatom, Lean n = 4). Stufe-17-Entwurf um die Reihenfolge der Einträge ergänzt. Nächster LOG-Teil: der 526.
