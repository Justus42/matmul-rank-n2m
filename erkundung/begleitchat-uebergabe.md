Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe des Begleitchats außerhalb der Stufen (Stand 15.12.2026, morgens)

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
- **`erkundung/stand.yml`** (Justus, 15.12.2026): bei jeder Ablage mitpflegen (Ergebnisse, Stränge, Kette n = 4, Aufträge, Palomar, Feld `stand`). Format im Kopf der Datei. Sie ist die einzige Datenquelle des Dashboards; die Landkarte bleibt für Begründungen und Dateien.
- Nicht geändert werden `PROTOKOLL.md`, `CLAUDE.md`, `lean/`, `ergebnisse/` und `lit/`. Kein Force-Push.
- Gegenlesungen macht ein anderes Modell als der Autor. Fable ist ein Claude-Modell; nach Fable liest ein Nicht-Claude-Modell.
- **Antigravity-Aufträge** (Justus, 15.12.2026): Antigravity schreibt seine Datei selbst ins Repo und öffnet einen eigenen PR an `main` (eigener Zweig von `main`, Titel ohne Ziffern und ohne Urteil, nur die eine Datei). Sonst nur lesen.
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
- Ältere Stände: `erkundung/archiv-uebergabe/begleitchat-uebergabe-bis-2026-12-14.md` und `…-bis-2026-12-15.md` (unverändert). `erkundung/lage-n2m.md` ist veraltet (06.12.).
- Nach jedem Arbeitsblock: kurzen Nachtrag unten anfügen; die Landkarte bei Standwechseln eines Strangs nachführen (Zeile ändern, nicht anhängen).

## Neuester Stand (15.12.2026, morgens) – zuerst lesen

Alles außerhalb der Stufen und ungeprüft, soweit nicht B-Nummer. Status setzt nur Justus. Letzter LOG-Teil: der **541.** Der nächste ist der **542.**

### Entscheidungen und Hinweise von Justus

- **Stufe 16 beendet.** Palomar-ID für B-043 steht aus (beantragt 13.12., 21:08:18 UTC, bis 15.12. morgens ohne Reaktion). Palomar nimmt je Repo nur eine Einreichung gleichzeitig an. Sobald die ID da ist: ID nachtragen (STATUS, pruefvermerke, README), README neu (Claude Code, englisch).
- **Meldungen nach außen:** erst Palomar, dann Leaps/Lille; Meldungen schreibt Justus (Regel 9). Kein Preprint.
- **Stufe 17:** Entwurf `erkundung/stufe17-protokollentwurf.md` mit Ergänzung vom 15.12. (Reihenfolge B-043 → A₉ → Yang + 1; Bündel mit n = 4 als Option, Entscheidung bei Registrierung von A₉). Zustimmung von Justus steht aus. Auf n = 4 wird nicht wochenlang gewartet, etwas Zeit ist eingeplant.
- **Modelle:** Fable in Claude Code (mehr Claude- als Codex-Kapazität); Gegenlesungen sonst eher Opus; ChatGPT im Abo für Beweise; Neon-Gegenlesungen bisher alle aus einer Sitzung.
- **Arbeitsweise „Zange“** und gezielte Suchen erlaubt (Klarstellung 14.12.).

### Stand in einem Absatz

⟨4,2,m⟩: Yang + 1, also R ≥ 6m + 2, in Prosa für m = 6 bis 9 (Beweisfassung) und m ≥ 10 (gleichmäßiges Argument), beides von Fable mit „trägt“ gelesen, aber in einer Sitzung; alles hängt an (I1), (P5) ohne Spielraum. m = 4 geprüft (B-034), m = 5 Prosa. Yang + 1 für n ≥ 5 in Lean (Pakete Quadrat und Rechteck). Grundfragen (Fable, `erkundung/fable-grundfragen.md`): gemeinsame Größe ist die Rückkehr des Kerns μ_D; mit den Werkzeugen der ersten Familie geht beweisbar nicht mehr als ein Aufpreis der Ordnung m^(2/3); ein Aufpreis εm über jedem Körper braucht die zweite Familie. Bei Grad 1 ist das Polynommodell eine echte Zerlegung (ChatGPT, `n2n/chatgpt-zweite-familie.md`); Grad 2 ist offen und entscheidet: Entweder ⟨4,2,10⟩ mit 62 Produkten oder die fehlende Bedingung. ⟨5,2,5⟩ geparkt. Lesenotizen: `erkundung/begleitchat-lesenotiz-grundfragen.md`, `erkundung/n2n/begleitchat-lesenotiz-zweite-familie.md`.

### Laufend oder vergeben (Stand 15.12., morgens)

- Grad 2: Kette (V) → Normierung → Satz 2 → (Q4) von Neon gegengelesen (trägt, §1 mit Reparatur der Darstellung).
- Vierte Gleichung (ChatGPT) zurück, §4–5 von Neon gegengelesen (trägt, #1202). Nächster Auftrag: `erkundung/n2n/auftrag-codex-astra-grad-zwei.md` (Codex, Astra 6.3 medium; Vorschlag von Justus). Keine Doppelbearbeitung durch Fable.
- Palomar-Vorrat: `erkundung/stufe16/auftrag-claudecode-yaml-variante-b.md` (Entwurfs-PR, nur bei Bedarf mergen). Justus fragt am Abend des 15.12. bei Palomar nach, wenn nichts kommt; Begleitchat hilft beim Text (Repo, Commit `0599b77`, Einreichung 13.12., 21:08 UTC, Frage nach Hängen oder Fehlendem).
- Dashboard: privates Repo `n2m-dashboard` (PR #1 dort); liest `erkundung/stand.yml` von `main`. Korrektur „Yang + 1“ auf der Erklärseite angefordert.
- Lean n = 4: Etappe 2 zurück (#1199), alle vier Punkte. Nächste Etappe 3 (Blockform, Schurkomplement, δ ≤ 2, δ ≤ 1), noch nicht beauftragt.
- Prüf-Action für `stand.yml` (#1200): Schema lehnt unbekannte Schlüssel ab; neue Felder brauchen eine Schema-Änderung.

### Nächste Schritte (Vorschlag Begleitchat)

1. Ergebnisse der vier Aufträge ablegen, nachrechnen, Landkarte nachführen.
2. Bei Erfolg von Grad 2: sofort exakte Prüfung und Abgleich mit Lille und Katalog, vor jeder weiteren Verwendung.
3. Eine wirklich unabhängige Lesung von (I1) (Modell außerhalb von Claude und ChatGPT oder frische Neon-Sitzung), vor der Lean-Fassung von n = 4 oder parallel.
4. m = 5: Gegenlesung der Gesamtfassung ⟨4,2,5⟩ durch ein Nicht-ChatGPT-Modell; Lean-Ersatz für Satz B klären.
5. Warten: Fables Aufträge aus `fable-grundfragen.md` §9 Punkte 1, 3, 5, 6.

## Nachträge


- **15.12., morgens:** #1188, #1189 gemergt. Zweite Familie bei Grad 1 (ChatGPT) abgelegt und nachgerechnet; Auftrag Grad 2 abgelegt; Übergabe für einen neuen Begleitchat neu gefasst (alte Fassung unter `archiv-uebergabe/`). Nächster LOG-Teil: der 527.
- **15.12., vormittags:** #1191 bis #1193 gemergt. Grad 2 (ChatGPT) abgelegt mit Lesenotiz; Landkarte (1.4, 5) nachgeführt. Vorschlag: Gegenlesung Grad 2 (Schwerpunkt (V)) durch ein Nicht-ChatGPT-Modell; unabhängige Lesung von (I1) bleibt offen. Nächster LOG-Teil: der 528.
- **15.12., vormittags (2):** #1194 bis #1196 gemergt. Neon-Gegenlesung Grad 2 abgelegt; Auftrag vierte Gleichung an ChatGPT abgelegt; Regel zu Antigravity-PRs aufgenommen. Nächster LOG-Teil: der 529.
- **15.12., vormittags (3):** #1197 gemergt. `erkundung/stand.yml` angelegt (Dashboard-Vorhaben von Justus). Nächster LOG-Teil: der 530.
- **15.12., vormittags (4):** #1198 gemergt; #1199 (Lean Etappe 2) und #1200 (Prüf-Action) grün. Vierte Gleichung (ChatGPT) abgelegt mit Nachtrag zur Lesenotiz; Gegenlesung §4–5 an Antigravity abgelegt; `stand.yml` nachgeführt. Nächster LOG-Teil: der 531.
- **15.12., vormittags (5):** #1199 bis #1201 gemergt; Neon-Gegenlesung der vierten Gleichung (#1202, eigener PR) trägt. Codex-Auftrag und Palomar-Vorrat abgelegt; Dashboard-PR gelesen. Nächster LOG-Teil: der 532.
- **15.12., 9:30 Uhr:** Zweiter Begleitchat geschlossen, Ablagen wieder im ersten. #1203 (Astra: Grad-2-Modell ist keine echte Zerlegung) gemergt, Lesenotiz und Gegenlesungsauftrag (Opus) abgelegt. #1205 nicht mergen: 13 Lean-Dateien der Erkundung ohne `module` in Zeile 1, Auftrag zur Berichtigung abgelegt; künftige Lean-Aufträge mit dieser Regel. Dashboard-PR #1 gebaut und gelesen. Nächster LOG-Teil: der 533.
- **15.12., 9:45 Uhr:** #1206, #1207 gemergt; #1208 (Opus: Astra trägt, nur im Modell) offen; #1205 auf main gebracht, wieder Entwurf, Lean-Lauf läuft. Dots Vorschlag zu B2 (⟨4,2,5⟩) und zwei Aufträge (Opus B2, ChatGPT Länge 62) abgelegt. Dashboard: Cloudflare-Anleitung an Justus gegeben (Access vor dem ersten Deploy). Lean n = 4 Etappe 3 weiter nicht beauftragt. Nächster LOG-Teil: der 534.
- **15.12., 10 Uhr:** #1208, #1209 gemergt. ChatGPT zu Länge 62 bei ⟨4,2,10⟩ abgelegt: Zweig D₀ ≠ 0 fällt über die Brücke zu Astra, D₀ = 0 offen, kein R ≥ 63. Offene Aufträge: Opus B2 (⟨4,2,5⟩). Nächster LOG-Teil: der 535.
- **15.12., 10:15 Uhr:** #1210, #1211 gemergt; #1205 grün, bleibt Entwurf. B2 trägt mit Reparatur. Drei Lean-Aufträge abgelegt (B2, Bestandsaufnahme ⟨4,2,5⟩, n = 4 Etappe 3). Regel: jede `.lean`-Datei beginnt mit `module`. Nächster LOG-Teil: der 536.
- **15.12., 10:50 Uhr:** #1212 gemergt; #1213 (n4 Etappe 3) und #1214 (Bestandsaufnahme ⟨4,2,5⟩) offen. Vier Aufträge abgelegt (ChatGPT Q1; Opus n4 Etappen 4 und 5; Opus bilineare Schranke). B2-Sitzung läuft möglicherweise noch. Nächster LOG-Teil: der 537.
- **15.12., 11 Uhr:** #1213 bis #1215 gemergt. Q1 von ChatGPT gegengelesen (trägt), Satz B entfällt. Auftrag E1 (⟨4,2,5⟩-Gerüst) abgelegt, Start nach (Qmin) aus n = 4 Etappe 5. Laufend: n = 4 Etappen 4 und 5, bilineare Schranke, evtl. B2. Nächster LOG-Teil: der 538.
- **15.12., 11:25 Uhr:** #1216, #1217, #1219 gemergt: ⟨4,2,m⟩ ab m = 10 in Lean, bilineare Schranke in Lean. #1218 als #1220 neu aufgesetzt (Bauliste). Laufend: n = 4 Etappe 5. Danach E1 für ⟨4,2,5⟩, dann Aufträge für Satz C, Satz A, Satz Z. Nächster LOG-Teil: der 539.
- **15.12., 11:50 Uhr:** #1220, #1221 gemergt, #1218 geschlossen; #1222 (n = 4 ab m = 6 in Lean) grün. A₁₀ (Teilausschluss Chart F) und Moonshot ⟨4,2,10⟩ ((DS)) abgelegt; drei Aufträge (Opus zwei Gegenlesungen, ChatGPT gesättigte Profile). E1 für ⟨4,2,5⟩ startklar nach Merge von #1222. Nächster LOG-Teil: der 540.
- **15.12., 12:10 Uhr:** #1222 bis #1226 gemergt: n = 4 ab m = 6 in Lean, Gerüst ⟨4,2,5⟩, (DS) und A₁₀-Defektträger gegengelesen. Lean-Aufträge E3, E5 (sofort), E2, E4 (nach E3) abgelegt; ChatGPT: gesättigte Profile, Moonshot Steigung. Nächster LOG-Teil: der 541.
- **15.12., 12:15 Uhr:** #1227 gemergt. ⟨4,2,10⟩: alle 139 gesättigten Profile bei Länge 62 ausgeschlossen (ChatGPT, nicht gegengelesen); Gegenlesung (Opus) und Schlupf eins (ChatGPT) beauftragt. Nächster LOG-Teil: der 542.
- **15.12., 12:30 Uhr:** #1228 gemergt. Moonshot Steigung n = 4 abgelegt (bedingt (ZW), (AS) in jeder Charakteristik); Werkzeugregister `erkundung/werkzeugregister.md` angelegt; Aufträge: Opus Gegenlesung Steigung n = 4, Fable kleinste Dimension 3. Nächster LOG-Teil: der 543.
