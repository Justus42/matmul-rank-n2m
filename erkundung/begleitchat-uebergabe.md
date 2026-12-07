Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe des Begleitchats außerhalb der Stufen (Stand 07.12.2026, 2:30 Uhr, nachgeführt 2:45 Uhr)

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
- PR-Titel und Commit-Betreff sind gleich. Sie enthalten keine Ziffern, keine Zahlwörter und kein Urteil.
- `LOG.md` wird nur ergänzt. Der nächste Teil ist der **hundertachtundsechzigste**.
- Nicht geändert werden `PROTOKOLL.md`, `CLAUDE.md`, `lean/`, `ergebnisse/` und `lit/`. Kein Force-Push.
- Gegenlesungen macht ein anderes Modell als der Autor. Fable ist ein Claude-Modell; nach Fable liest ein Nicht-Claude-Modell.
- Bezahlte Modelle über die Bridge laufen nur nach ausdrücklicher Freigabe **der einzelnen Anfrage** durch Justus. Eine allgemeine Absprache („Astra als Rückfall“) genügt nicht.
- Urheberrechtlich geschützte PDFs kommen nicht ins öffentliche Repo.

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
  - **Keine Folgeaufträge, die nach dem Denken oder Zwischenstand fragen.** Am 06.12.2026 wurde ein solcher Folgeauftrag („auf Grundlage deiner bisherigen Überlegungen“) fünfmal mit `stop_reason: refusal`, Kategorie `reasoning_extraction`, abgelehnt (Nutzungsbedingungen); jeder Versuch kostet die volle Eingabe samt Denkblock. Nach einem Lauf ohne Text frisch neu anfangen, mit Aufgabenbudget. Dasselbe gilt für eine Fortsetzung `continue_from` in der Bridge.

## Ziele und Stand

Siehe `erkundung/lage-n2m.md` (Lagebild, wird überschrieben). Das Inhaltsverzeichnis `erkundung/README.md` ist auf dem Stand vom 06.12.2026.

## Ausstehend

- **Wegekarte zur Steigung 5:** Auftrag an ChatGPT `erkundung/auftrag-chatgpt-wegekarte-steigung-fuenf.md` (welche Wege können Steigung 5 nicht erreichen, welche bleiben; Grenzrang, Barrieren, Zielstärken Z1 bis Z3). **Entscheidung von Justus (07.12.2026):** Der Auftrag geht erst nach dem laufenden Gemini-Deep-Research-Bericht an ChatGPT; der Bericht kommt vorher in die Leseliste.
- **C16 Charakteristik 2:** Gegenlesung durch Claude Code liegt vor (PR #561): trägt, zwei Punkte mit Korrektur; offen, ob der kubische Lean-Satz Vektoren aus I verlangt. Lean dazu: erster Durchgang PR #564 (Lücken: w = 0 ⇒ H ⊆ WP₁, Normalformlemma, Y-Linie ab (A23)), Folgeauftrag `char2-allgemein/auftrag-lean-c16-char2-abschluss-2.md` → PR #575: w = 0 ⇒ H ⊆ WP₁ und Y-Linie erreicht; offen nur w = 0, R = 1 (Normalformlemma plus Brücke Primitivität/Unabhängigkeit). Fable-Querschnitt PR #565: Ecke von 402/83 bei u = 2d, ν = 0 entspricht der Schicht Δ_A = 4 von B₁₀/B₁₁/E₁₁; ChatGPT dazu (`steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`): neuer linearer Schnitt (N1), Steigung 1647/340 in Prosa über jedem Körper; Gegenlesung durch Antigravity trägt (PR #582); Lean-Paket 18 liegt vor (PR #593, `lower_bound_slope_1647_340`), Abgleich durch ChatGPT stimmt (`quadratisch/chatgpt-abgleich-paket-18.md`); Zusatz 591/122 aus denselben Zeilen, bewusst nicht formalisiert. Grenzanalyse liegt vor (`quadratisch/chatgpt-grenzanalyse-steigung.md`): Methode bei 591/122 bzw. 606/125 ausgereizt; nächster Hebel Rangschranke (9) bei 2 ≠ 0 (39/8), Auftrag an Fable `steigung-150-31/auftrag-fable-rangschranke.md`, parallel Empirie an echten Verfahren durch Antigravity (`steigung-150-31/auftrag-antigravity-empirie-rangschranke.md`). Beide liegen vor (PR #610, #611, Lesenotiz `quadratisch/pruefung-rangschranke-empirie-fable.md`): (9) nicht hergeleitet; keine Verletzung in 163 Verfahren, aber alle mit t_λ > 0 liegen über 19m/3, wo (9) ohnehin gilt; neu k₂ ≡ 0, Längenschranke 19m/3, LP-Landkarte. Kein Verfahren mit H_λ ≠ 0 unterhalb 19m/3 bekannt. Auftrag an Antigravity `steigung-150-31/auftrag-antigravity-kurzverfahren-tlambda.md`: Verfahren mit t_λ > 0 und kleinem Abstand zu (9), vorrangig im reinen d-Stratum. **Palomar, Entscheidung von Justus (07.12.2026):** Bündel aus Yang + 1 ab m = 12 und bester Steigung (1647/340) in einem Eintrag; m = 9 bis 11 später als eigene Einträge; ⟨4,2,m⟩ o. ä. erst perspektivisch. Vorarbeit `erkundung/stufe14-vorbereitung.md`, Lean-Auftrag Bündelsatz `steigung-150-31/auftrag-lean-paket-19-buendel.md`, Ergebnis liegt vor (PR #620, Lesenotiz `steigung-150-31/quadratisch/pruefung-paket-19.md`: Aussagen und Fallunterscheidung nachgesehen, die 17 Kettendateien blobgleich mit `stufe13`); Aussagen-Abgleich durch ChatGPT liegt vor (`steigung-150-31/quadratisch/chatgpt-abgleich-paket-19.md`, Lesenotiz `pruefung-chatgpt-abgleich-paket-19.md`): alle fünf Kontrollpunkte stimmen überein; Protokolltext zu Stufe 14 schreibt ein eigenes Chatfenster nach Ende von Stufe 13. **Vorgemerkt:** Zenodo-Manuskripte zu Palomar-Einträgen später nachliefern (nur geprüfte Ergebnisse, Upload durch Justus; Palomar hat Vorrang). Restfälle: ChatGPT zu A₁₀ bei 2 ≠ 0 liegt vor (`char2-allgemein/chatgpt-a10-ungerade.md`): Reduktion auf u_Ω ∈ {8, 9}, Spektralbudget, Chartproblem; Fable-Gegenlesung trägt (PR #585), Pilot-Chart mit 54 Koordinaten; ChatGPT: Pilot-Chart leer (`char2-allgemein/chatgpt-a10-pilot.md`), Fable trägt den Piloten (PR #604); Überdeckung: 10⁵ bis 10⁶ Zahlentypen, nur über ein einheitliches Argument machbar; ChatGPT zum Kern liegt vor (`char2-allgemein/chatgpt-a10-dreipunkt-kern.md`): Kernmodell K(n) ohne Zusatz für n = 11 bis 14 nicht leer (je ein Blatt), Relationsfilter Z7 schließt die vier Blätter wieder aus; Lemma D: höchstens eine Doppelgerade; drei Teilfälle n = 13 am Zeitlimit; Skripte nachgerechnet, Gegenlesung durch eine andere Modellfamilie steht aus. ChatGPT mit Z7 liegt vor (`char2-allgemein/chatgpt-a10-z7-kern.md`, Lesenotiz `pruefung-chatgpt-a10-z7-kern.md`): reguläre Dreipunkt-Familie ohne P_*-Rohgeraden leer (K(n)+Z7 für n = 11–14, K₀ = 0 per Quotientenzählung, n = 13-Doppelfälle leer), Programme nachgerechnet; Gegenlesung beauftragt `char2-allgemein/claude/auftrag-opus-gegenlesung-a10-z7.md`. Frühere Aufträge: ChatGPT `char2-allgemein/auftrag-chatgpt-a10-z7-kern.md` (K(n) mit Z7 vollständig, samt freiwilliger h-Gleichheiten, offene n = 13-Fälle), Opus-Gegenlesung liegt vor (PR #615, Lesenotiz `char2-allgemein/claude/pruefung-opus-gegenlesung-a10-kern.md`): Z7, Lemma D, Z6, dim K₀ ≤ 1 und Modelltreue tragen; Peeling trägt mit Korrektur (Schwelle höchstens zwei aktive Stellen; ohne feste Klassen nur über alle Ergänzungen oder klassenfrei); die vier Blätter fallen für jede Ergänzung weg; Nachtrag dazu im ChatGPT-Auftrag; Astra erst als zweiter Versuch. m = 16 über jedem Körper in Lean (PR #588, `lower_bound_yang_plus_one_sixteen_any`); Aussagen-Abgleich durch Antigravity stimmt überein (PR #594). Parallel: ChatGPT-Definitionsabgleich zu 402/83 (`steigung-150-31/auftrag-chatgpt-definitionen-402-83.md`), Fable-Querschnitt m = 9 bis 11 (`char2-allgemein/claude/auftrag-fable-querschnitt-9-11.md`). Zurück: ChatGPTs Gegenlesung zu Fables A₉-Text (PR #558).
- **Steigung:** 402/83 über jedem Körper ist in Lean ohne `sorry` (Paket 17, PR #559, Lesenotiz `steigung-150-31/quadratisch/pruefung-paket-17.md`). Kandidat für Stufe 13. Abgleich der Lean-Aussagen gegen die Prosa durch ChatGPT liegt vor (`steigung-150-31/quadratisch/chatgpt-abgleich-paket-17.md`), ebenso der Definitionsabgleich (`chatgpt-definitionen-402-83.md`): übereinstimmend, zwei unschädliche Abweichungen. Antigravity zur Rangschranke (9): kein Abschluss (PR #555).
- **A₉ bei u_Ω = 7:** ChatGPT (ρ = 1, 2), Astra (ρ = 3, PR #548) und Fable (Console, `char2-allgemein/claude/fable-a9-interpolation.md`) ohne Abschluss. Neu von Fable: Sätze A bis C für alle ρ zugleich, darunter Σ_β δ_β ≥ 11. Lesenotizen `pruefung-a9-rho.md` und `claude/pruefung-fable-a9-interpolation.md`. Nächster sinnvoller Schritt: Gegenlesung von Fables Satz C durch ChatGPT oder Antigravity und die dort vorgeschlagenen endlichen Rechnungen. Gegenlesung von Fables Text durch ChatGPT beauftragt (`char2-allgemein/claude/auftrag-chatgpt-gegenlesung-fable-a9.md`).
- **Paket 16** (PR #531): Hauptsatz für 2 ≠ 0 ohne `sorry`. In Charakteristik 2 fehlen in Lean nur noch w = 0 bei B = 3 und der Y-Linien-Zweig ν = 1; dort ist auch die Prosa nicht in sich geschlossen. ChatGPTs Kappen aus `chatgpt-gegenlesung-r43.md` §2–§3 könnten für w = 0 helfen. Lesenotizen `pruefung-paket-16-zusammenbau.md`, `pruefung-paket-16-char2.md`, `pruefung-paket-16-char2-rest.md`. Gegenlesung der Lean-Aussagen nur durch ein Nicht-Claude-Modell.
- **Gegenlesung durch Claude Code** zu B₁₀/B₁₁ und A₉ bei u_Ω = 7 liegt als PR #544 vor, Lesenotiz `char2-allgemein/pruefung-gegenlesung-b10-a9.md`. Kleine Korrekturen an beiden ChatGPT-Texten stehen dort. Antigravity bleibt für Texte von Fable und Claude Code.
- **Fable über die Bridge:** Der erste Lauf (`claude:msgbatch_01EJ8XTz33GXmkknkf2wMEYZ`, Auftrag `char2-allgemein/auftrag-fable-a9-rho3.md`, `ref` `claude/a9-paket16-auftraege` bei `177b93a`) hat alle 128.000 Tokens zum Denken verbraucht und keinen Text geliefert (rund 2,85 US-$). Im Bridge-Projekt wird eine Fortsetzung `continue_from` über die Batch-ID geplant; das Ergebnis ist bis etwa 04.01.2027 abrufbar. Ein neuer Lauf nur nach Freigabe durch Justus. Fables Antwort braucht eine Gegenlesung durch ein Nicht-Claude-Modell.
- **Offener Punkt aus PR #539:** der fehlende Satz zur reduziblen Kubik in `openrouter/astra-a-familie.md`.
- **Vorschlag an Justus:** Stufe 13 „Übernahme der Erkundungspakete 12 bis 15“ (Prüfung nach Abschnitt 5) und ein Abschnitt zur Erkundung im Protokoll. Ein Entwurf für Protokoll 0.15 kommt vom Begleitchat; beschließen kann nur Justus.
- **LOG.md** hat rund 2900 Zeilen; Archivierung der Stufen 7 bis 12 nach Regel 8 nur auf Anweisung von Justus.
