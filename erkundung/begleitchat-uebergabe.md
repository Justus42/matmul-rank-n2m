Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe des Begleitchats außerhalb der Stufen (Stand 14.12.2026, 13:30 Uhr; ältere Teile vom 13., 12., 10. und 09.12.2026)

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

## Neuester Stand (14.12.2026, 13:30 Uhr) – zuerst lesen

Der Abschnitt vom 13.12., 21 Uhr, darunter ist überholt, soweit hier etwas anderes steht. Alles hier ist außerhalb der Stufen und ungeprüft; Status setzt nur Justus.

### Erledigt seit dem 13.12. abends

- Merge `stufe16` → `main` (#1130) und Paket O (#1094) von Justus gemergt. Alle Läufe auf `742d44e` grün (Lean build, Zweitlauf, Comparator, B-016, Erkundung n2n, A₉).
- Alle PRs bis #1138 gemergt. Letzter LOG-Teil: der 495. (dieser PR). Der nächste ist der **496.**
- Vorlage zur Korrektur von `review.notes` (Commit `bebced2` statt `0599b77`): `erkundung/stufe16/yaml-korrektur/` und `s16-08-auftrag-laufangaben.md` (#1106). Sie wird erst als Version 2 derselben Palomar-ID eingereicht, gebündelt mit der nächsten Änderung und nur nach Freigabe.

### Wartet

- **Palomar:** Registrierung beantragt am 13.12.2026 um 21:08:18 UTC, ID stand am 14.12. mittags noch aus. Sobald sie da ist: ID ins LOG, dann README neu ordnen (Auftrag an Claude Code/Opus, englisch, „proved“ nur laut `STATUS.md`, Forschungsfelder getrennt darstellen).
- **Abschluss von Stufe 16:** Die Läufe sind grün. Fällig ist ein Entwurf für STATUS und LOG zum Stufenende. Das Verschieben nach `archiv/` nur auf Anweisung von Justus (Regel 8). Den Zweig `stufe16` nicht löschen.

### Mathematik (alles ungeprüft)

- **⟨n,2,n⟩, n ≥ 5:** R ≥ n²+3n−2, in Lean unter `erkundung/n2n/lean/paket-quadrat/` (Hauptsatz `square_rank_ge`, Workflow „Lean build (erkundung n2n)“, nur Standardaxiome). Aussagen-Datei im Challenge-Format, Abgleich bisher nur lokal.
- **⟨n,2,m⟩, m > n ≥ 5:** R ≥ (n+2)m+n−2 in Prosa (`erkundung/n2n/chatgpt-rechteck-*.md`), von Opus gegengelesen, Katalogabgleich ohne Gegenzeugen. Lean dafür: zwei bis drei Claude-Code-Sitzungen, noch nicht beauftragt.
- **⟨4,2,5⟩:** R ≥ 32 über jedem Körper, jetzt als Gesamtfassung `erkundung/chatgpt-425-geschlossene-beweisfassung.md` mit L1 und L2. Vorher drei Gegenlesungen der Einzelteile (ChatGPT, Neon für Satz Z, Opus mit Skripten, #1137). Obergrenze 32 bei Charakteristik ≠ 2 (AlphaEvolve, Nenner 2). In Charakteristik 2 ist der Rang 32 oder 33 (33 laut Kauers–Moosbauer). Literaturwache: kein früherer Beweis von 32 gefunden; Grenzrang ≤ 31 über ℂ (Dumitriu et al.). Nicht formalisiert; Lean bräuchte Ersatz für die algebraische Geometrie in Satz B.
- **⟨5,2,5⟩ bei Länge 38 (Yang + 2):** 82 Profile, Gruppe Q fällt, T1–T3 und V brauchen neue Ideen. Geparkt (`erkundung/n2n/chatgpt-525-r38-sternprofile.md`).
- **⟨3,2,m⟩ (Hauptlinie):** Steigung zwischen 1626/335 und 54/11. Moonshot V §3 hat eine Lücke (Division durch B₀(t)); die Reparatur brächte nur 233/48. A₁₀ und m = 12 liegen als ChatGPT-Vorarbeit unter `erkundung/char2-allgemein/` und `erkundung/chatgpt-m12-defektreduktion.md`.

### Vorschläge, mit Justus besprochen, noch nicht beauftragt

1. Gegenlesung der Gesamtfassung ⟨4,2,5⟩ durch ein Nicht-ChatGPT-Modell, Schwerpunkt B2 (Transversalität) und die Neuwahl des Basispunkts in C2. Vorschlag: Opus über Claude Code; Neon nur mit enger Teilfrage zu B2.
2. *(Überholt durch die Entscheidung vom 14.12., 13:28 Uhr, siehe Nachtrag 13:35 Uhr.)* Meldung nach außen (Leaps in Bounds, über ℂ definiert, kennt das Projekt schon): erst nach dieser Gegenlesung und einem Preprint; die Mail schreibt Justus selbst (Regel 9). Immer „Tensorrang“, nie „Grenzrang“. KI-Urheberschaft offen nennen.
3. Flip-Graph-Suche (Claude Code) modulo 2 für ⟨2,4,5⟩ mit 32 und über GF(4); dasselbe Werkzeug für ⟨3,2,m⟩, m um 12 bis 16, gegen die Obergrenze 54/11. Vorher prüfen, was Kauers und Kollegen für diese Formate schon durchsucht haben.
4. Billige Vorarbeit für ChatGPT: Tabelle der besten Verhältnisse R(⟨4,2,m⟩)/m aus dem Katalog. Asymptotisch liegt die Steigung bei n = 4 zwischen 6 (Yang) und höchstens 6,4.

### Nachtrag 14.12.2026, 13:30 Uhr

- #1139 ist gemergt. Letzter LOG-Teil: der 496. Der nächste ist der **497.**
- **Entscheidung von Justus:** Zenodo und ein Manuskript werden zurückgestellt, solange es schnell vorangeht. Palomar dient als Zwischenstand.
- **Leaps in Bounds** führt ⟨2,4,4⟩ = 26 schon mit unserer Palomar-ID PALOMAR-2026-11-26-000064 als beste Untergrenze. Ein Dritter hat das Zertifikat am 11.12. eingereicht. Seiten zu ⟨2,3,m⟩ waren am 14.12. nicht abrufbar.
- **Korrektur zu den Obergrenzen:** Wir haben eigene Obergrenzen, nach 5.1 geprüft (B-043): 5m − ⌊m/16⌋ über jedem Körper und 5m − ⌊2m/25⌋ ohne GF(2). Hopcroft–Kerr gibt für ⟨3,2,m⟩ die Steigung 5; geprüft ist also schon eine Steigung ≤ 123/25 < 5. *(Berichtigt 13:45 Uhr: Auch L ≤ 54/11 ist geprüft, siehe Nachtrag 13:45 Uhr.)* Eine Flip-Graph-Suche nach Punkt 3 oben würde bessere Bausteine für diese Verfahren liefern, sie ersetzt sie nicht.
- **Auftrag an ChatGPT liegt bereit:** `erkundung/auftrag-chatgpt-katalogabgleich-ergebnisse.md` (Abgleich der geprüften Ergebnisse mit Leaps und Lille, ohne Kontaktaufnahme). Danach entscheidet Justus, ob er selbst etwas meldet (Regel 9). Die erwartete Antwort heißt `erkundung/chatgpt-katalogabgleich-ergebnisse.md`.
- **Offene Frage von Justus:** Gibt es ein Prinzip, das die Steigung c_n = lim R(⟨n,2,m⟩)/m für alle n vorhersagt? Bekannt ist: Der Grenzwert existiert (Subadditivität), c_2 = 7/2. Für n ≥ 4 liegt c_n zwischen n+2 (Yang) und (3n+1)/2 (Hopcroft–Kerr); die Lücke wächst mit n. Eine Formel ist nicht in Sicht.

### Nachtrag 14.12.2026, 13:35 Uhr

- #1140 war beim Start dieses Chats noch offen; dieser PR baut auf dessen Zweig auf. Letzter LOG-Teil: der 497. Der nächste ist der **498.**
- **Entscheidung von Justus (14.12.2026, 13:28 Uhr):** ⟨4,2,5⟩ wird nirgends gemeldet, solange der Beweis nicht in Lean vorliegt. Danach zuerst Palomar, dann andere Seiten (Leaps in Bounds, Lille). Kein Preprint dafür. Vorschlag 2 oben ist damit überholt.
- Folge: Die Gegenlesung nach Vorschlag 1 bleibt sinnvoll, ist aber keine Vorstufe einer Meldung mehr. Der Weg zu einer Meldung führt über Lean, und dort fehlt noch ein Ersatz für die algebraische Geometrie in Satz B.

### Nachtrag 14.12.2026, 13:45 Uhr

- #1140 und #1141 sind gemergt. Letzter LOG-Teil: der 498. Der nächste ist der **499.**
- **Berichtigung:** `limit_bounds` in `ChallengePappus.lean` (B-043, geprüft) enthält L ≤ 54/11 für Körper mit einem Element außer 0 und 1, `rank_99_bounds` die Obergrenze 486. Die Aussage im Nachtrag 13:30 Uhr, 54/11 sei ungeprüft, war falsch.
- **Katalogabgleich (ChatGPT) abgelegt:** `erkundung/chatgpt-katalogabgleich-ergebnisse.md`, Lesenotiz `erkundung/begleitchat-lesenotiz-katalogabgleich.md`. Zahlen nachgerechnet. Kern: Lille zeigt für ⟨2,3,m⟩ bis m = 30 nur 5m; unsere geprüften Obergrenzen liegen für m = 13 bis 30 um eins oder zwei darunter. Leaps hat für ⟨2,3,m⟩ ab m = 7 keine Einträge.
- **Palomar:** Registrierung weiter ausstehend (Stand 13:36 Uhr).
- **Justus:** ⟨4,2,5⟩ hat keinen Vorrang; eine elegantere Lean-Lösung später ist willkommen.

### Nachtrag 14.12.2026, 13:50 Uhr

- **Ende der Stufe 16** als Schreibhand eingetragen (STATUS, LOG), mit diesem PR; der Merge durch Justus gilt als seine Feststellung. Die Palomar-ID wird nachgetragen, sobald sie da ist. Archiv-Verschiebung nur auf seine Anweisung.
- **Plan von Justus:** Vorarbeit für Leaps und Lille (Koeffizienten-Export, Definitionsabgleich), danach zügig zurück zur Forschung.

### Nachtrag 14.12.2026, 14 Uhr

- #1142 und #1143 sind gemergt (Stufe 16 beendet). Letzter LOG-Teil: der 499. Der nächste ist der **500.**
- Abgelegt: Definitionsabgleich mit Leaps (ChatGPT, trägt laut Text) und n = 6 über festen endlichen Körpern (ChatGPT, 323/40 über 𝔽₂), je mit Lesenotiz. Koeffizienten-Export (Claude Code) ist vergeben, Ergebnis steht aus.
- Nächster ChatGPT-Auftrag: Konsistenztest der Spektralschranke bei n = 3 und Reichweite für allgemeines n (`erkundung/n2n/auftrag-chatgpt-spektralschranke-reichweite.md`).

### Nachtrag 14.12.2026, 14:15 Uhr

- #1144 (Koeffizienten-Export, Claude Code) und #1145 sind gemergt. Letzter LOG-Teil: der 500. Der nächste ist der **501.**
- Export unabhängig nachgerechnet (eigener Prüfer in Leaps-Konvention, GF(2)/GF(3) modulo p); Lille-Einzelseiten zeigen 65 für m = 13 und 80 für m = 16. Damit ist die Vorarbeit für Leaps und Lille technisch fertig; Meldung erst nach der Palomar-ID und nur durch Justus.
- Offen: ChatGPT-Auftrag Spektralschranke (Ergebnis steht aus); danach Forschung: Flip-Graph-Suche für ⟨3,2,m⟩ (Vorschlag 3).

### Nachtrag 14.12.2026, 14:20 Uhr

- #1146 gemergt. Letzter LOG-Teil: der 501. Der nächste ist der **502.**
- **Spektralschranke (ChatGPT):** Konsistenztest bei n = 3 bestanden (Yangs Satz 2 erst ab n = 4; Vorzeichen in der Sternabschätzung). Über festem 𝔽_q: ε_{n,q} = (n−3)/((n−1)q³) für n ≥ 5, neu ε_{4,q} = 2/(18q³+19). Vom Begleitchat nachgerechnet, ungegengelesen. Offen: Gegenlesung (Opus) und Literaturwache.
- **Flip-Graph (Idee von Justus):** Suche ab unseren eigenen Verfahren bei m = 25 bis 30 über GF(3); ein Summand weniger unterböte 54/11 (bei m = 25 bis 27 zugleich exakter Rang). Auftrag an Claude Code im Chat übergeben.
### Nachtrag 14.12.2026, 14:25 Uhr

- #1147 gemergt. Letzter LOG-Teil: der 502. Der nächste ist der **503.**
- **Literaturwache Spektralschranke (ChatGPT):** In neun Quellen keine Steigung > n+2 für ⟨n,2,m⟩ über 𝔽_q. Nächster Verwandter: Shpilka (2003), quadratischer Fall über 𝔽_p mit Zusatz 3/(2(p³−1)), also derselbe q³-Maßstab. Ja'Ja'–Takche (1985): 105m/23 über 𝔽₂ für ⟨3,2,m⟩ (schwächer als 165/34); Original nicht eingesehen.
- **Zangenangriff (Justus):** exakte Werte suchen, um auf allgemeine Sätze zu kommen, und große Schranken nutzen, um exakten Werten näher zu kommen. Arbeitshypothese: Körpergröße ist eine Ressource (Zahl verfügbarer Verhältnisse); passt zu 79/16 gegen 54/11 und zu Pappus über 𝔽₂. Laufend: Flip-Graph (GF(2) und GF(3) gleich gewichtet), ChatGPT „Spektralprinzip bei n = 3“, Opus-Gegenlesung der Spektralschranke.
- **Perspektivisch:** offener Fable-Auftrag zur Musteranalyse, erst wenn diese drei Ergebnisse vorliegen; vorher ein Dossier als Eingabe.

### Nachtrag 14.12.2026, 14:30 Uhr

- #1147 und #1149 gemergt. Letzter LOG-Teil: der 503. Der nächste ist der **504.**
- **Spektralprinzip n = 3 (ChatGPT):** über 𝔽₂ nur 135/28 (< 165/34), keine Körpertrennung. Quantitativ: eine Rückkehrbedingung d ≤ AΔ trennt erst bei A < 1/2. Messbarer Test (9) mit Restträgerrang λ_U. Nachgerechnet, ungegengelesen.
- Nächster Schritt: Diagnose nach §4 an vorhandenen Verfahren (Claude Code), dann zusammen mit dem Flip-Graph-Ergebnis Dossier und Fable-Auftrag.

### Nachtrag 14.12.2026, 14:35 Uhr

- Letzter LOG-Teil: der 504. Der nächste ist der **505.**
- **Opus-Gegenlesung der Spektralschranke** (Claude Code, PR #1150, `erkundung/n2n/claude/opus-gegenlesung-spektralschranke.md`): alle vier Punkte tragen ohne Reparatur, mit Skripten (Zählung q³+1 für q = 2, 3, 4, 5, 7, Spektrallemma scharf, n = 4-Kette am Spielzeugmodell, Elimination für die benutzten Ungleichungen optimal). Einschränkung: Fall κ > 0 nur über κ ≤ 2δ abgedeckt. Damit für n ≥ 4: ChatGPT als Autor, Opus als Gegenleser; weiter ungeprüft im Sinn von Abschnitt 5.
- Offenlegung des Gegenlesers (Regel 12): Reichweite-Datei vom Zweig gelesen, Erwähnung von B-043 und Dateinamen von Lesenotizen gesehen, nicht geöffnet.

### Nachtrag 14.12.2026, 14:50 Uhr

- #1150 bis #1152 gemergt. Letzter LOG-Teil: der 505. Der nächste ist der **506.**
- **Träger-Rang-Diagnose** (Claude Code, PR #1153): λ_U/m bei Dreiermengen 0,44–0,50 (GF(2)) bzw. 0,62–0,86 (GF(3)), weit über der Schwelle 3/17 des bedingten Wegs. Lesenotiz `erkundung/n2n/begleitchat-lesenotiz-diagnose-und-produkt.md`.
- **Produktvariante (Dot):** ε_{n,q} = (n−3)/((n−1)(q²+q)) für n ≥ 5, stärker als die Spektralkette. Vom Begleitchat vorläufig nachgesehen. Auftrag zur Ausarbeitung samt n = 4 an ChatGPT, danach Gegenlesung Opus.
- Flip-Graph-Suche: noch nicht gestartet (kein Ordner `erkundung/flipgraph/`).

### Nachtrag 14.12.2026, 15 Uhr

- Letzter LOG-Teil: der 506. Der nächste ist der **507.**
- **Produktvariante (Dot, ausgearbeitet von ChatGPT):** ε = (n−3)/((n−1)(q²+q)) für n ≥ 5, ε = 2/(18(q²+q)−5) für n = 4 (neu: κ ≤ t). Über 𝔽₂: 6 + 2/103 bzw. 8,1 bei n = 6. Vom Begleitchat Schritt für Schritt nachgerechnet; Gegenlesung durch Opus als nächster Claude-Code-Auftrag.
- Reihenfolge Claude Code: Flip-Graph (noch nicht gestartet), Opus-Gegenlesung Produktvariante.

### Nachtrag 14.12.2026, 15:20 Uhr

- #1155 gemergt. Letzter LOG-Teil: der 507. Der nächste ist der **508.**
- **Opus-Gegenlesung der Produktvariante** (PR #1156): alle fünf Punkte tragen ohne Reparatur; Elimination exakt optimal für die benutzten Ungleichungen; dreidimensionales U₀ ist die kleinste tragende Wahl; die Bedingung x₀ ∉ FU₀ wird nicht gebraucht. Tests an echten Verfahren für n ≥ 4 nur trivial (d = 0). Stand: Idee Dot, Ausarbeitung ChatGPT, Gegenlesung Opus; ungeprüft im Sinn von Abschnitt 5.
- Offen: Flip-Graph-Suche (noch nicht gestartet), danach Dossier und Fable-Musteranalyse.

### Arbeitsweise, neu seit dem 14.12.

- Fable-Aufträge laufen über die Claude-App, nicht mehr über die Bridge; das Bridge-Guthaben ist fast aufgebraucht.
- Gegenlesungen bevorzugt durch Opus (Claude Code); Fable nur für neue Ideen oder wenn es darauf ankommt.

## Stand 13.12.2026, 21 Uhr (älter)

Außerhalb der Stufen, vorbehaltlich einer Prüfung nach Abschnitt 5. Stufe 16 läuft noch (Protokoll 0.20, ohne Orchestrator). Die Abschnitte darunter gelten weiter, soweit hier nichts anderes steht. Der Abschnitt „Nach der Einreichung vormerken“ (18 Uhr) ist jetzt fällig.

- **Status:** B-043 von Justus gesetzt: die neun Sätze in `lean/MatMulRank/ChallengePappus.lean` (SHA-256 `d4e7ece3…51bd8`) sind geprüft, 13.12.2026. Übertragen in `STATUS.md`, `pruefvermerke/README.md` und `behauptungen/B-043.md` (#1101).
- **Eingereicht** hat Justus bei Palomar am 13.12.2026 um 19:58:25 UTC: Commit `0599b77ac64d9c50a2ed6e82860221038c405ffc` (Kopf von `stufe16`), Projekt `lean`, Comparator `lean/comparatorPappus.json`, Metadaten `lean/palomarPappus/formalization.yaml`. Palomars Verifikationslauf ist 49156565738. Den Statuslink hat Justus privat; er kommt nicht ins Repo (über ihn lässt sich die Einreichung stoppen).
- **Vorgeschichte:** Die erste Einreichung auf `bebced2` scheiterte an Palomars Vorprüfung, weil `project.description` länger als 10000 Zeichen und eine Rolle länger als 200 Zeichen war. Die Kürzung lief über S16-07 (#1102, #1103, #1104). Lehre: Palomar prüft Feldlängen, unsere Workflows prüfen die YAML nicht. Bei künftigen Einträgen die Längen vorher messen.
- **Verbrauch der Stufe:** 6 von 10 Claude-Code-Sitzungen, Fremdmodell-Anfragen 3 von 3.
- **Als Nächstes:**
  1. Palomars Prüfung abwarten. Erscheint „Register“, klickt Justus; die Palomar-ID ins LOG eintragen.
  2. Meldet Palomar einen Befund: Korrektur auf `stufe16` über eine Claude-Code-Sitzung, neue Commit-ID, Statusseite.
  3. Nach der Registrierung: Freigabe von Justus für den Merge `stufe16` → `main`, dann Paket O (#1094), dann STATUS und LOG zum Ende der Stufe.
  4. Danach die Vormerkungen von 18 Uhr: zuerst Gegenlesung Moonshot IV–VI, dann die übrigen ChatGPT-Vorarbeiten, ein möglicher zweiter Eintrag (Konstruktionssatz, 54/11).
- **Eigene Läufe** auf `0599b77` gestartet (Lean build 49156332635, Comparator 49156332655, Zweitlauf 49156332633); Ergebnis im neuen Fenster nachsehen.

## Stand 13.12.2026, 12:45 Uhr (älter)

Alles außerhalb der Stufen und vorbehaltlich einer Prüfung nach Abschnitt 5. Der nächste LOG-Teil ist der **vierhunderteinundsiebzigste**. Die Abschnitte darunter gelten weiter, soweit hier nichts anderes steht. Fachlicher Stand der Pappus-Ergebnisse: Lesenotiz `steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md`, §§25–30.

**Heute hat der Palomar-Eintrag Vorrang.** Justus reicht selbst ein, kein Agent ruft das Formular auf (Regel 9). Stufe 16 läuft nach Protokoll 0.20 ohne Orchestrator. Der Begleitchat koordiniert, setzt aber keinen Status, mergt nicht und ändert nichts unter `lean/`, an `PROTOKOLL.md` oder `CLAUDE.md`.

### Lage der Pull Requests

- Auf `main`: Kernsatz Etappen 1–3 (#1057, #1061, #1063), Paket M (#1060), Sternquotient-Bericht (#1067) und seine Gegenlesung durch Antigravity (#1068), Protokoll 0.20 (#1064).
- Offen: #1066 (Lean zu 165/34, Claude Code). Den Konflikt in der Modulliste hat der Begleitchat gelöst (`055bf4d`). Erst mergen, wenn beide Läufe auf diesem Stand grün sind.
- Entstehen wieder Konflikte in `erkundung/steigung-150-31/lean/paket-a9-module.txt`: `main` in den PR-Zweig mergen, beide Blöcke behalten, kein Force-Push. Nur, wenn keine Sitzung mehr auf dem Zweig arbeitet.

### Start von Stufe 16

Sind #1063 und #1066 gemergt, schickt Justus die Startnachricht, etwa:

```
Start Stufe 16 (Protokoll 0.20). Variante der universellen Untergrenze: 165/34 (paket-165-34 grün auf main). Beweisweg für 486: Konstruktionssatz (paket-kernsatz grün auf main).
```

Wird #1066 nicht rechtzeitig grün, gilt Variante B (626/129).

**Danach als Erstes der Portierungsauftrag** an Claude Code (frische Sitzung, Zweig `stufe16`). Er muss enthalten:

- Importabschluss per Programm berechnen, mit SHA-256-Tabelle aller portierten Dateien.
- Zeichengleiche Portierung nach `lean/YangBounds/`. Kernsatz-Weg für 486, also keine F108-Zertifikate.
- Neu nur: `lean/MatMulRank/ChallengePappus.lean`, `lean/MatMulRank/SolutionPappus.lean`, `lean/comparatorPappus.json`, `lean/palomarPappus/formalization.yaml`.
- Die neun Aussagen in `MatMulRank`:
  - `rank_16`;
  - `ranks_13_to_15` (eine Konjunktion, unter ∃ a ≠ 0, 1);
  - `upper_floor16`;
  - `upper_floor25` (Quotient `(2 * m) / 25`);
  - `lower_all` (165/34 bzw. 626/129);
  - `lower_ne_two` (1626/335 unter `(2 : K) ≠ 0`);
  - `rank_25_bounds`;
  - `rank_99_bounds` (481–486);
  - `limit_bounds`: ∃ L, Tendsto, mit dem Koeffizienten von `lower_all`, ≤ 79/16, (2 ≠ 0 → ≥ 1626/335) und (H → ≤ 54/11).
- Astras organisatorische Punkte (`erkundung/codex-durchsicht-einreichungsplan.md`):
  - Import-Kopf der Challenge gegen den Kopfvergleich in `lean-project.yml`;
  - Import für `Tendsto`;
  - Probe über GF(4) oder `RatFunc (ZMod 2)` neben `ZMod 2`, `ZMod 3`, `ZMod 5`;
  - fehlende `four.json` für hk4;
  - Anpassung von `lean_report.py`;
  - Abhängigkeitsliste für Stufe 16.
- Palomar-Regeln (`erkundung/palomar-formalien.md`): jede `.lean`-Datei im ganzen Repo mit `module`-Kopf und höchstens 10.000 Zeilen. Challenge höchstens 1.000 Zeilen bzw. 100 KiB, besser 300 Zeilen bzw. 32 KiB, nur Mathlib-Importe. Nur `propext`, `Classical.choice`, `Quot.sound`, kein `native_decide`.

**Weitere Schritte der Stufe**, je in frischer Sitzung bzw. nach Freigabe je Anfrage:

1. Zweites Prüfprogramm in einer anderen Sprache (5.2). Dabei auch der offene Abgleich der Termlisten des Kernsatzes mit den gespeicherten Verfahren.
2. Prüfer mit Positivliste, dazu ein Batch mit GPT 6.2 Sol für den Aussagen-Abgleich.
3. Schlusslauf mit Comparator und NanoDa.
4. Red-Team-Runden: Gemini 4 Neon über Antigravity, Fable und GPT Astra über Bridge-Batches, nur mit den genannten Dateien. Astra 6.3 ist seit dem 13.12. in der Bridge; die genaue Modell-ID vor der Freigabeanfrage nachschlagen. Sol bleibt 6.2.
5. Endtext für Palomar aus `erkundung/chatgpt-palomar-pappus-v3.md` mit den Korrekturen aus Lesenotiz §30, vorher eine Herkunftstabelle aus dem LOG (welcher PR von welchem Modell).
6. Literaturwache am Einreichungstag.

### Nach der Einreichung vormerken (13.12.2026, 18 Uhr)

- **Gegenlesen und in die Planung einbeziehen:** zwei Vorarbeiten von ChatGPT mit DOT, beide nicht gegengelesen.
  - `erkundung/steigung-fuenf/pappus/chatgpt-c7-barriere-m21.md`: Barriere für drei gleich orientierte C7-1-Kopien bei m = 21 über GF(3). Mit diesen Kernen und Satz A/A′ sind 102 Produkte nicht erreichbar, die Bilanz bleibt bei höchstens 80 statt 81. Das ist keine Ranguntergrenze. Die Skripte in den Anhängen A und B sind ungeprüft.
  - `erkundung/steigung-150-31/quadratisch/chatgpt-39-8-gerichteter-fehler.md`: Die alte 39/8-Route in Charakteristik ≠ 2 bleibt offen. Die Lücke ist als relative Inzidenzaussage im richtigen Quotienten genau benannt, am Rand fehlen 357 Einheiten. Neu ist die ungeprüfte Prosazeile (VI′) mit dem Abzug 20p_Y.
- Weitere Vorarbeiten von ChatGPT (13.12.2026, abends), ebenfalls ungeprüft:
  - `erkundung/steigung-fuenf/pappus/chatgpt-pappus-m22-barriere.md`: Ein fester 21-Term-Kern bei m = 22 über GF(3) lässt sich mit der Methode von Satz A nicht zu 107 Produkten ergänzen; der Rang im Zielquotienten ist 0 statt 4. Das ist eine Barriere der Konstruktion, keine Ranguntergrenze.
  - `erkundung/steigung-fuenf/chatgpt-moonshot-polgrad-ab-kopplung.md`: Polgradbilanz der Brent-Syzygien (Lemma B). Bedingt folgt r ≥ 39m/8 − (3/16)·min(Δ_A, Δ_B), also 39/8 im Stratum mit einem verschwindenden Split-Defekt. Nahe 1626/335 ergeben sich strukturelle Bedingungen. Keine neue allgemeine Steigung.
  - `erkundung/steigung-fuenf/chatgpt-moonshot-ii-ausgabelokalisierung.md`: Ausgabelokalisierung (L1–L8) nahe 1626/335 mit quantitativer Schwelle: Gebraucht werden 65 statt 64 Einsparungen am Rand m = 335. Dazu kommt ein Vandermonde-Gegenmodell gegen ein reines Auswahllemma. Keine neue Steigung.

  Beide Moonshot-Texte beanspruchen neue Lemmata. Vor jeder Übernahme braucht es eine Gegenlesung außerhalb von OpenAI (Fable oder Neon), vor allem zu (P1)–(P3), (P5)/(P6), der Rahmenwahl in Moonshot II §3.2 und der Split-Abflachung in §4.
- **Vorrang nach der Einreichung: Moonshot IV–VI** (ChatGPT, 13.12.2026, abends; ungeprüft). Hier wird ein Fortschritt bei der unteren Steigung in Charakteristik ≠ 2 beansprucht:
  - IV (`erkundung/steigung-fuenf/chatgpt-moonshot-iv-gerichteter-ableitungsquotient.md`): neue Zeile N-IV, Steigung 2626/541 ≈ 4,85397;
  - V (`…-moonshot-v-generischer-scherpunktschnitt.md`): Halbierung des Ableitungsbudgets, Zeile N-V, **48r ≥ 233m**, Steigung ≈ 4,85417 (gegenüber 1626/335 ≈ 4,85373);
  - VI (`…-moonshot-vi-konstanter-y-kern.md`): affine Verbesserung 48R ≥ 233m + 1 und eine Reduktion des Grenzfalls auf reine Rang-zwei-Verfahren.

  Die Zertifikate sind ganzzahlige Linearkombinationen aus N11, N15 und der neuen Zeile. Die Arithmetik ist laut Text mit SymPy geprüft. Die geometrischen Schritte sind neue Prosa: G1–G5, Q-V und H-V in V, (Q), (HΩ) und (D) in IV. **Zuerst Gegenlesung außerhalb von OpenAI** (Fable, danach Neon) entlang der Gegenleseaufträge in IV §9 und V §10. Danach gegebenenfalls ein Lean-Paket für N-V ohne F₁, wie V §10 vorschlägt. Die Vorgänger Moonshot III und der lokale Kopplungstest zu F108 liegen nicht im Repo.
- `erkundung/steigung-fuenf/pappus/chatgpt-f108-rahmenbarriere.md`: Am festen A-Flip-Ausschnitt von F108 über GF(3) erreicht keiner der 624 linken Rahmen eine der drei fehlenden Richtungen. Das ist eine Barriere der Konstruktion, keine Ranguntergrenze.
- **Paket O (A₉):** Auftrag `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-o.md`. Merge erst nach der Einreichung. Danach ist R(⟨3,2,9⟩) = 45 über jedem Körper in Lean, und Breite 9 fällt aus den offenen Fragen des Eintrags heraus.
- **Paket 54/11** (#1082) und der zweite Eintrag zum Konstruktionssatz, siehe oben.

### Nebenstränge

- **A₉ (m = 9):** Auftrag Paket N liegt als `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-n.md` vor und geht an eine frische Claude-Code-Sitzung (Basis `main`). Danach Paket O (NoCaseA und Gleichheit über jedem Körper).
- **Kernsatz Etappe 4 (SQ in Lean):** nach der Einreichung. Auftrag neu schreiben; Grundlage `chatgpt-kernsatz-sternquotient.md` und die Gegenlesung `antigravity-gegenlesung-sternquotient.md`. Möglicher späterer zweiter Palomar-Eintrag: der Konstruktionssatz (Sätze A, B, F, SQ).
- **⟨4,2,5⟩:** Vorarbeit in `erkundung/chatgpt-425-uebergabe.md`, ruht.

## Neuester Stand (13.12.2026, 8:30 Uhr)

Alles außerhalb der Stufen und vorbehaltlich einer Prüfung nach Abschnitt 5. Der nächste LOG-Teil ist der **vierhundertsiebzigste** (Fables Kernsatz liegt vor, Lesenotiz §27) (Stand 10 Uhr: Stufe-16-Entwurf in zweiter Fassung, Fable-Lauf `claude:msgbatch_01LMjUXV1GKCYgWdSmXvWcv8` offen, Lesenotiz §26). Der Abschnitt von 7:30 Uhr darunter gilt weiter, soweit hier nichts anderes steht.

- **Palomar-Formalien:** `erkundung/palomar-formalien.md` (Größen, Axiome, Metadaten, Folgen für Pappus). Wichtigste Folge: Die Pappus-Dateien müssen für einen Eintrag nach `lean/`. Das geht nur über eine Stufe oder eine Entscheidung von Justus.
- **PR #1043** gemergt (Steigung 123/25 ohne Bedingung an die Charakteristik; Konflikt in der Modulliste vom Begleitchat gelöst).
- **PR #1047** (Claude Code): `PappusHeadline.lean`, die Schlusssätze über die Rangdefinition aus `lean/MatMulRank/Definitions.lean`. Vorlage für `Solution`.
- **PR #1046** (Claude Code): F108 in Lean, `rank99_upper_of_fourth` und `rankSlope_upper_of_fourth` unter ∃ a ∉ {0, 1, −1}.
- **PR #1045** (Codex): F40 und F108 über GF(3) mit Fernpunkten. Mit eigenem Prüfer nachgerechnet. Damit trägt 54/11 über jedem Körper ≠ F₂ (Lesenotiz §25).
- **F₂:** `chatgpt-f2-schranke.md`: θ ≥ 11/2 in der Klasse 𝔎*, also ist 79/16 dort scharf; in ganz 𝔐 offen. Die Flip-Graph-Suche (Claude Code) läuft.
- **Eriksson** gelesen (Lesenotiz §25): Er bedroht unsere Neuheitsaussage nicht. Unsere Schranken liegen überall gleich hoch oder höher.

## Neuester Stand (13.12.2026, 7:30 Uhr)

Alles außerhalb der Stufen und vorbehaltlich einer Prüfung nach Abschnitt 5. Zertifikate und Berichte in `erkundung/steigung-fuenf/pappus/`, Lean in `erkundung/steigung-150-31/lean/` (CI grün, nur Standardaxiome). Der nächste LOG-Teil ist der **vierhundertdreiundsechzigste**.

### Heute zuerst: Palomar-Eintrag (Justus reicht selbst ein; kein Agent ruft das Formular auf)

1. Auf `main` nachsehen, was in Lean steht (Satzköpfe, Axiome, CI).
2. Änderungsliste für `erkundung/palomar-entwurf-pappus.md` (dort noch 69/14 und 1722/355): R(⟨3,2,13⟩) = 64 für K ≠ F₂; 5m − ⌊m/13⌋, 5m − ⌊m/16⌋ und 5m − ⌊2m/25⌋; 122 ≤ R(⟨3,2,25⟩) ≤ 123 für K ≠ F₂, Steigung 123/25; Untergrenzen 626/129 für jeden Körper (falls PR #1042 gemergt), 1626/335 bei 2 ≠ 0; Existenz von λ_K = lim R/m. Wort „bilinear“; Eriksson (AIRR, 10.12.2026), Yang, Tsyganov u. a., MMC zitieren; Modellherkunft; kein menschlicher Mathematiker beteiligt; ORCID 0000-0002-4796-075X.
3. Aussagenabgleich Lean gegen Text (Claude Code und Gemini, Schwerpunkt Definition von `tensorRank` und des bilinearen Verfahrens).
4. F40/F108 (Steigung 54/11) als eigener späterer Eintrag.

### Lean (erkundung, nicht nach 5.1 geprüft)

- `paket-pappus`: Ränge 13–18, `rank25_upper_of_third`/`rank25_bounds_of_third` (|K| ≥ 3), `upper_bound_floor13/16/25`, `PappusAsymptotic.lean` mit `lower_bound_slope_558_115_all`, `rankSlope` (Fekete), `tendsto_rankSlope`, `rankSlope_lower`, `rankSlope_bounds` (2 ≠ 0: 1626/335 ≤ λ_K ≤ 123/25).
- `paket-626-129` (PR #1042, Durchsicht in LOG-Teil 462): `lower_bound_slope_626_129` (CharP 2) und `lower_bound_slope_626_129_all` (jeder Körper). Grundlage `chatgpt-qy-rueckkehr-rand.md` in `erkundung/steigung-150-31/`.
- Bereit: `erkundung/steigung-150-31/auftrag-lean-pappus-asymptotik-oben.md` (λ_K ≤ 123/25 auch in Charakteristik 2). Später: Lean für F108 (Zertifikat etwa fünfmal so groß wie F27).

### Zertifikate (alle mit eigenen Prüfern nachgerechnet)

- F27, ⟨3,2,25⟩ mit 123: ℚ (ℤ[1/6]), GF(3), GF(4), GF(9), GF(11), F₂(t), F₃(t) → jeder Körper ≠ F₂.
- F40, ⟨3,2,37⟩ mit 182: nur GF(11).
- F108, ⟨3,2,99⟩ mit 486: GF(11), ℚ (Nenner 6), GF(9), F₃(t), GF(4), F₂(t) → jeder Körper außer F₂ und GF(3); Steigung 54/11. Über GF(3) fehlen F108 Punkte (18 nötig, 13 da).
- Prüfer: `begleitchat-pruefung-q-gf4.py` (ℚ, GF(4)), `-gf9.py`, `-f2t-allgemein.py`, neu `-fpt.py` (F_p(t), beliebiges p, exakt mit numpy), `-json.py` (GF(p), p als zweites Argument!), `-b1.py`, `-g2-unter-14.py`, Bau `begleitchat-f27-bau.py`, `begleitchat-f40-f108-bau.py`.

### Theorie (Lesenotiz `begleitchat-lesenotiz-fable-dichte-bloecke.md` bis §24)

- Fable `claude/fable-umleitung.md`: Atome, Flip-Paarung, ℓ ≥ 6e im Koordinatenmodell 𝔎 (gegengelesen, trägt mit Reparatur).
- Fable `claude/fable-jenseits-k.md`: Satz W (ℓ ≥ 6e in jeder Geometrie bei Koordinaten-Geradenräumen), Kosten-6-Atome = Dreieck mit drei Transversalen. ChatGPT-Gegenlesung `chatgpt-gegenlesung-fable-satz-w.md`: trägt; Reparatur beim Vierfachpunkt; die Farb- und Sichtbarkeitsaussagen folgen nicht allgemein. In ganz 𝔐 offen.
- Q11 (5,5e, schräge Geradenräume) erfüllt Rang, Stützung, Erzeugung, scheitert an den Farben (ChatGPT T-2: x = 2). T-3 (`chatgpt-schraege-geradenraeume.md`): 3601 schräge Überlebende bei e = 4 mit Σw = 25, 26, keine B1-kompatible Färbung in den geprüften Fällen; nichts unter Σw = 24 gefunden, nicht vollständig.
- Gemini Deep Research `gemini-deep-research-querbezuege.pdf`: Kogarbe (s = σ_f + x), Stopping Sets, Pappus-Konfiguration, Tensorprodukt-Matroide; die Aussage „freie Netze erst ab GF(7)/GF(16)“ ist durch die GF(3)/GF(4)-Zertifikate überholt. Literatur dort ungeprüft.

### Offen

- 54/11 in ganz 𝔐 (Farbargument nötig); Doppelumleitung (Kosten 5) fällt unter Satz W, falls Koordinatenräume.
- T-3 fortsetzen (Fortsetzungspunkt im ChatGPT-ZIP), F40 in weiteren Körpern.
- Mail an Yang u. a. erst nach Justus' Entscheidung.

### Bridge-Hinweise (12./13.12.)

- `batch_job`-Abholung: `ref` muss ein **Zweigname** sein (bei 40-stelliger Commit-ID scheitert das Speichern) und ein offener oder frischer Zweig; sonst landet die Antwort auf einem gemergten Zweig.
- Fable-Batches (effort high, 128000) enden oft nur mit Denken; Fortsetzung mit `continue_from` und „Liefere die Antwort.“ (Freigabe je Anfrage) kostet etwa 1,10 US-$, der erste Lauf etwa 2,90 US-$.

## Stand 12.12.2026, 10 Uhr (älter)

### Kurz

**Durchbruch, ungeprüft nach Abschnitt 5.** Über GF(3) und GF(4) gibt es Verfahren für ⟨3,2,15⟩ mit **74** und für ⟨3,2,16⟩ mit **79** Produkten, also eins unter Hopcroft–Kerr (5m).

- Gefunden haben das unabhängig voneinander Codex (PR #971) und ChatGPT (Übergabe). Der Begleitchat hat beide Funde mit eigenen Prüfern nachgerechnet (PR #972): volle Identität auf allen Matrixeinheitenpaaren, Δ_A = Δ_B = 0.
- Mit Claim A (`ergebnisse/schranken-32m.md`, Status geprüft, Lean `MatMulRank.yang_plus_one_from_twelve`: 24m + 7 ≤ 5·R_K für jeden Körper, m ≥ 12) folgen die **exakten Ränge** R(⟨3,2,15⟩) = 74 und R(⟨3,2,16⟩) = 79. Sie gelten in Charakteristik 3 und über jedem Körper, der F₄ enthält.
- Die Steigung ist dort höchstens 74/15 ≈ 4,933, durch direkte Summen entlang m.
- **Das alte Ziel „Steigung 5 in allen Körpern“ ist falsch.**
- **Nachtrag 12.12., 10 Uhr (PR #974, Lesenotiz `pappus/begleitchat-lesenotiz-pappus-koerper.md`):** Der Bau gelingt auch über ℚ mit m = 15, r = 74 und Nennern 1, 2, 4, 8 (vom Begleitchat exakt nachgerechnet). Damit gilt R(⟨3,2,15⟩) = 74 über jedem Körper der Charakteristik ≠ 2, vorbehaltlich einer Prüfung nach Abschnitt 5. Offen sind nur noch Charakteristik 2 ohne F₄, die kleinste Breite und m = 16 über ℚ. Die Literaturprüfung ist jetzt dringend. Das Claude-Volumen ist knapp: Arbeit geht an Codex, ChatGPT und Fable-Batches.
- Offen waren (vor PR #974) Charakteristik 0, GF(2) und andere Primzahlen. Über GF(2) gilt Hopcroft–Kerr 1971, und Pappus lässt sich dort nicht einbetten.
- Nicht berührt sind die charakteristikfreien Untergrenzen 63/13 (Lean, geprüft) und 354/73 (Lean in der Erkundung, `paket-354-73`), sowie der konditionale Starrheitssatz A₉ (m = 9, Charakteristik 2). Seine Verallgemeinerung auf alle m in Charakteristik 2 ist aber über F₄ ausgeschlossen.
- Alle Dateien liegen in `erkundung/steigung-fuenf/pappus/`. Keine Außenwirkung, Neuheitsprüfung offen, Einreichungen entscheidet Justus.

### Mathematik der letzten Läufe (11.–12.12.)

Bezeichnungen:

- Ein Verfahren für ⟨3,2,m⟩ hat Terme (A_t, B_t, C_t) mit A_t ∈ K^{3×2} und B_t ∈ K^{2×m}.
- n_ij zählt die Terme mit rk A_t = i und rk B_t = j.
- Split-Bilanz: r + ℓ_A = 6m + Δ_A mit ℓ_A = n₂₁ + n₂₂, ebenso für B.
- **Exakter Split** heißt Δ_A = Δ_B = 0. Dann ist n₁₂ = n₂₁ = 0, und HK ⇔ ℓ := n₂₂ ≤ m.
- Ω sind die (2,2)-Terme, Y die (1,1)-Terme.

Die Kette:

1. **Moonshots M1–M3** (`forschungsstrategie-steigung-5.md`, `chatgpt-moonshot-hasse-paarraum.md`, `chatgpt-m2-kreuzraum.md`, `claude/fable-m3-stoerung.md`): keine neue Steigung.
   - Das N0+/Hasse-LP steht bei 354/73, bei erzwungenem Δ_A = 0 bei 44/9 („Mauer 1“).
   - Eine Kappe |Ω| ≤ m + c·Δ_A bräuchte für 4,9 genau c < 21/20 (gerechnet, `begleitchat-lp-kappe-c.py`).
2. **Echte Verfahren mit Δ > 0** (`claudecode-reale-verfahren.md`): ⟨3,2,3⟩, r = 15, Δ_A = Δ_B = 1 (W1–W3). Daran ist a ≥ 2, also ist der Kronecker-Umweg tot.
   - AlphaEvolve ⟨4,2,5⟩, r = 32, hat Δ = 0. Ein Argument gegen Mauer 1 braucht deshalb eine Zutat, die nur für n = 3 gilt.
3. **sl₂-Netz** D_M (M ∈ sl₂), mit D_M·E = tr(M)·I (`chatgpt-sl2-netz.md`):
   - exakte Sekantenformel (SN) im exakten Split;
   - lineare Netzbedingungen allein bleiben bei 44/9;
   - Literatur ohne Vorarbeit (`literatur/gemini-deep-research-sl2-netz.pdf`).
4. **Fable, Faserschranke** (`claude/fable-n3-zutat.md`):
   - (F) |Ω_y| + dim X^y ≤ n, mit X = ∩_{ω∈Ω} ker c_ω und den Blockgleichungen B_tC_uA_t = δ_tu·I.
   - Für n = 3 folgt (Z3): durch einen Punkt höchstens zwei Zeilenräume, mit geteiltem linken Faktor.
   - Satz T: unter Hypothese (U) ist ℓ ≤ m.
   - Am AlphaEvolve-Verfahren gilt (U), gebrochen ist nur die Blockfüllung, die n = 3 braucht.
5. **Codex, Schnittgraph** (`codex-schnittgraph.md`): (U) wird nur durch **Fächer** verletzt, also drei Terme mit gemeinsamem linken Punkt.
6. **Fable, ε-Kalkül** (`claude/fable-faecher.md`):
   - ε = ℓ + dim R_Ω − dim W₀ und σ = 3·dim R_Ω − dim W₀ − ℓ ≥ 0.
   - Daraus ℓ = m′ + (ε − σ)/2 mit m′ = dim R_Ω.
   - Überschuss nur aus total redundanten Teilkernen (Satz T′).
   - **Drei-Punkte-Lemma D:** Liegen alle inneren A-Punkte in {e₁, e₂, e₁ + e₂}, so ist ein Kern genau dann zu einem Verfahren mit Δ_A = Δ_B = 0 ergänzbar, wenn P₁ ⊕ P₂ ⊕ P₃ ⊕ Q direkt ist.
     - Normalform A = [g h], B = [ρ; σ].
     - P₁ = span g⊗σ, P₂ = span h⊗ρ, P₃ = span (g+h)⊗(ρ−σ), Q = span g⊗ρ.
     - Identität A M B = tr(M)·q + (M₀₁ − M₁₁)·w₁ + (M₁₀ + M₁₁)·w₂ − M₁₁·w₃.
   - Fächer kosten keinen B-Defekt: Ein Fächerverfahren mit 27 Termen für ⟨3,2,5⟩ hat Δ = 0.
7. **Codex C7** (`codex-epsilon.md`): total redundante Pappus-Kerne über GF(3) und GF(4) mit ε = 1, σ ∈ {1, 3}, ohne Überschuss.
8. **Durchbruch:** Zwei Pappus-Kerne (ℓ = m′ = 8, ε = σ = 1) werden gekoppelt. Das ergibt ε = 2, σ = 0, also ℓ = m′ + 1.
   - Variante `compact`: Zeilenidentifikation, ℓ = 16, m = 15, r = 74.
   - Variante `linked`: Verbindungsterm, ℓ = 17, m = 16, r = 79.

### Laufende und bereite Aufträge

- **Codex**, `pappus/auftrag-codex-pappus-koerper.md`:
  - die vier Verfahren als JSON festhalten;
  - andere Körper, vor allem Charakteristik 0;
  - kleinste Breite m = 9–14. Ein Treffer bei m = 9 über GF(4) mit r < 45 widerspräche A₉.
- **Lean**, `pappus/auftrag-lean-pappus-rang.md`: `tensorRank (ZMod 3) 3 2 15 = 74` und `… 16 = 79`, danach Charakteristik 3 allgemein und optional F₄. Erst nach dem Festhalten durch Codex.
- **Fable**, `pappus/auftrag-fable-pappus-mechanismus.md`: welche Eigenschaft spart das Produkt, und gibt es sie über GF(2) und in Charakteristik 0. Erst nach dem Codex-Bericht, Bridge-Batch nur mit Freigabe. Die Frage stammt von Dot; Astra wäre die Alternative.
- **Lean-Kette A₉:** Pakete A–K gemergt (Nr. 1–24 ohne 13–14). Auftrag L liegt bereit (`char2-allgemein/claude/auftrag-claude-code-a9-paket-l.md`, Nr. 25–28). Danach M (29–30), N (31, Bézout offen) und O (Abschluss NoCaseA). Die nächste geplante Einreichung war m = 9, Entscheidung bei Justus.
- **Ebenfalls offen:** Neuheits- und Literaturprüfung zu Verfahren mit weniger als 5m Produkten (nichts nach außen vorher); Lesenotiz zu Paket L, sobald es da ist.

### Arbeitsweise (seit 11.12.)

- Rechnungen und Suchen gehen an **Codex**, Startprompt: „Lies zuerst CLAUDE.md, seine Regeln gelten auch für dich …“. Ideen und Beweise an **Fable** über die Bridge: `ask_claude`, `claude-fable-5-2`, `batch: true`, `effort: high`, `max_output_tokens` 128000, `ref` = volle Commit-ID von `main` nach dem Merge der Eingabedateien. Abholen mit `batch_job`, `save_to` in einem Ordner `claude`.
- Ein Fable-Lauf kostet etwa 2 bis 2,70 US-$ und läuft 10 bis 20 Minuten. Freigabe je Anfrage durch Justus.
- Der Begleitchat rechnet jeden Befund selbst nach, mit eigenen kleinen Skripten (`begleitchat-*.py`).
- Codex' Lader und Prüfer sind in `codex-*.py` wiederverwendbar. Die Verfahren aus `codex-schlupfsuche.py --dump` entstehen bei jedem Lauf neu.
- Der nächste LOG-Teil ist der **vierhundertfünfundzwanzigste**. Nachtrag 16:15: R(⟨3,2,27⟩) ≤ 133 über jedem Körper der Charakteristik 0 (G2, ℚ-Zertifikat nachgerechnet), Steigung ≤ 133/27 dort; auch GF(7), GF(8), GF(9), GF(11), GF(13), GF(17). Fables Satz 10 (69/14 nur in 𝔓) trägt mit Reparatur. Nachtrag 16 Uhr: ⟨3,2,27⟩ mit 133 über GF(7) (Steigung 133/27 < 69/14, dichter Block ohne private Terme, ChatGPT G2, nachgerechnet). #1004 (558/115, 1626/335) vollständig gegengelesen (Neon §3.2, ChatGPT §4–§6), trägt. Palomar-Entwurf: `erkundung/palomar-entwurf-pappus.md`. Nachtrag 15:45: 558/115 (Char. 2) und 1626/335 (Char. ≠ 2) vorgeschlagen (PR #1004), §3.2 von Neon gegengelesen (trägt), §4 offen. Lageanalyse: `erkundung/chatgpt-lageanalyse-2026-12-12.md`. Nachtrag 15:35: 228/47 in Charakteristik 2 (PR #1002, Entwurf), von Fable gegengelesen, trägt mit Reparatur L1.

### Stand 12.12.2026, 15 Uhr (für den nächsten Chat zuerst lesen)

Alles vorbehaltlich einer Prüfung nach Abschnitt 5. Zertifikate liegen in `erkundung/steigung-fuenf/pappus/`; jedes wurde vom Begleitchat mit eigenen Prüfern (`begleitchat-pruefung-*.py`) nachgerechnet.

- **Ränge (Lean in `erkundung/steigung-150-31/lean/paket-pappus/`):** R(⟨3,2,14⟩) = 69, R(⟨3,2,15⟩) = 74, R(⟨3,2,16⟩) = 79 über jedem Körper mit mindestens drei Elementen. R(⟨3,2,16⟩) = 79 über jedem Körper (`rank16`). Bei m = 17 gilt 83 ≤ R ≤ 84 in Charakteristik 2.
- **Steigung:** Obergrenze 69/14 (K ≠ F₂), 79/16 (F₂). Untergrenze 1722/355 bei 2 ≠ 0 (Lean, `paket-1722-355`, PR #1000), sonst 63/13 (geprüft) bzw. 354/73 (Erkundung). Nach Dot: R ≤ 5m − ⌊m/14⌋ für m ≥ 3, K ≠ F₂.
- **Literatur:** Zwei Berichte (ChatGPT, Gemini): Ein Verfahren unter 5m war für ⟨3,2,m⟩ nicht bekannt. Hopcroft–Kerr beweisen 5m nur für p ≤ 2 und p = n = 3 (modulo 2).
- **Mechanismus:** Fable (`claude/fable-pappus-mechanismus.md`, `claude/fable-dichte.md`). Satz 3 und 4 sind von ChatGPT gegengelesen, Satz 8 von Neon (Richtung (ii) ⇒ (i) trägt). Die Grenze 69/14 in der Klasse 𝔓 (Satz 10) gilt nur mit Vorbehalt. m = 13 ist in allen geprüften Klassen negativ.
- **Untergrenze:** Fable (`steigung-150-31/claude/fable-354-73-hebel.md`): Die Beweisfamilie ist bei 1722/355 gedeckelt; der Hebel der zweiten Rückkehr trägt nicht.
- **Nachtrag 16:45 Uhr (Teil vierhundertfünfundzwanzig):** R_K(⟨3,2,27⟩) ≤ 133 über jedem Körper ≠ F₂ (ℤ[1/6], GF(3), GF(4), F₂(t)). R(⟨3,2,13⟩) = 64 über GF(7), GF(11), GF(13), also Steigung ≤ 64/13 dort; ℚ-Lift beauftragt (ChatGPT). Die Aussage „m = 13 negativ“ oben ist überholt. Lesenotiz §10; Neon-Lagebeurteilung mit Prüfliste für die Literatur. Fable-Batch „Warum trägt G2?“ (`claude:msgbatch_01Hq6NZ6yA7BUmHsTvSpwt6f`) läuft noch, Ablage als `pappus/claude/fable-g2-mechanismus.md`. Nachtrag 16:55: Dieser Batch endete ohne Text (nur Denken); Fortsetzung entfiel, weil der Prompt nicht als Datei vorlag. Neuer Batch `claude:msgbatch_01KdooaDBCfdWD49wMBsk1hr` (Fable, high, 128000, ref 9250fb6…): prompt_file `pappus/claude/auftrag-fable-dichte-bloecke-codes.md`, files in dieser Reihenfolge: `claude/fable-pappus-mechanismus.md`, `claude/fable-dichte.md`, `claude/fable-satz10-reparatur.md`, `chatgpt-pappus-g2.md`, `chatgpt-g2-klein.md`, `chatgpt-g2-kern-gf7.json`, `gemini-neon-lagebeurteilung.md` (alle unter `pappus/`). Ablage als `pappus/claude/fable-dichte-bloecke-codes.md`. Künftig Prompts immer als Datei.
- **Nachtrag 17 Uhr (Teil vierhundertsechsundzwanzig):** R_K(⟨3,2,13⟩) = 64 in jeder Charakteristik ≠ 2 (ℤ[1/2], Nenner 8) und für Körper mit GF(4) oder GF(8); offen: übrige Körper der Charakteristik 2 (F₂(t)-Lift wäre der nächste Auftrag). Da 64 + 69 = 133, folgt G2 bei m = 27 auch aus m = 13 und m = 14; für Lean genügt also m = 13 (plus G2 nur für die Charakteristik-2-Lücke). Lesenotiz §11.
- **Nachtrag 17:15 Uhr (Teil vierhundertsiebenundzwanzig):** ChatGPT hat G2 unter ℓ = 14 gesucht und bei ℓ = 13 (Ziel ⟨3,2,12⟩ mit 59) nichts gefunden, in einer Stichprobe über GF(7), GF(11), GF(13). Die besten Kerne erfüllen H; es fehlt genau eine Q-Relation modulo W (dim U = 35 statt 36). Das ist kein Ausschluss. Rangzahlen und Relationen sind mit eigenem Code nachgerechnet (Träger 5, 6 und 5 Terme), H nicht. Lesenotiz §12. Der nächste LOG-Teil ist der vierhundertachtundzwanzigste. Offen ist weiterhin die Abholung des Fable-Batches `claude:msgbatch_01KdooaDBCfdWD49wMBsk1hr`.
- **Nachtrag 17:30 Uhr (Teil vierhundertachtundzwanzig):** Der Fable-Batch ist abgeholt (`claude/fable-dichte-bloecke-codes.md`, Lesenotiz `begleitchat-lesenotiz-fable-dichte-bloecke.md`). Die Kennzahl θ = δ/e (5r = 24m + δ) ist nachgerechnet. Die Vollrang-Schranke 69/14 gilt in 𝔐; darunter braucht man Punkte kleinen Rangs. **Lücke:** ℓ = 12 und 11 bei e = 2 (⟨3,2,11⟩ mit 54, ⟨3,2,10⟩ mit 49) sind nicht ausgeschlossen, weil Claim A erst ab m = 12 gilt. Offen sind die Tests T1–T5 und eine Gegenlesung durch ein Nicht-Claude-Modell. An ChatGPT vergeben: F₂(t)-Lift für m = 13. Dot schlägt für A₁₀ als ersten Prüfstein vor, ob T2 (|C| ≤ M − 6) mit zwei Sondergeraden gilt. Der nächste LOG-Teil ist der vierhundertneunundzwanzigste.
- **Nachtrag 17:40 Uhr (Teil vierhundertneunundzwanzig):** F₂(t)-Lift für m = 13 (Nenner t²(t+1)², nachgerechnet). Damit gilt R_K(⟨3,2,13⟩) = 64 und R_K(m) ≤ 5m − ⌊m/13⌋ für m ≥ 3 und jeden Körper K ≠ F₂. Steigung ≤ 64/13 dort. Für Lean genügen m = 13, 14, 15 (und 16 für F₂); G2 ist entbehrlich. Lesenotiz §13. Der nächste LOG-Teil ist der vierhundertdreißigste.
- **Nachtrag 17:35 Uhr (Teil vierhundertdreißig):** Neon: Fables Punktsatz (drei Geraden) trägt. Antigravity-SAT über F₂, ℓ = 14: kein Block in 𝔐 (vollständig), bester Abstand (1, 1); allgemeinere Kerne nur teilweise; nicht nachgerechnet. Vergeben an ChatGPT: A (ℓ = 13/12 erweitert), B (Fable-Tests T1/T2), D (A₁₀ T1/T2 mit zwei Doppelgruppen). Der nächste LOG-Teil ist der vierhunderteinunddreißigste.
- **Nachtrag 17:45 Uhr (Teil vierhunderteinunddreißig):** B (T1/T2, ChatGPT): Prüfredundanz = m und Paarlemma in 𝔐 bestätigt; Fables „über F₂ nur Kanten und Triaden“ widerlegt (binärer 79er); G2 unzerlegbar (nachgerechnet). D (A₁₀): T1/T2 mit zwei Sondergeraden tragen, Dots Zählung trägt; Gegenlesung offen. A läuft noch. Antigravity soll seine SAT-Daten per PR ablegen. Der nächste LOG-Teil ist der vierhundertzweiunddreißigste.
- **Nachtrag 17:50 Uhr (Teil vierhundertzweiunddreißig):** Antigravity-Daten (PR #1015) abgelegt, Orbit-Zeugen nachgerechnet, Schranke geklärt. Nächster Fable-Batch erst nach dem Ergebnis von A. Der nächste LOG-Teil ist der vierhundertdreiunddreißigste.
- **Nachtrag 18 Uhr (Teil vierhundertdreiunddreißig):** A (ChatGPT, erweitert): kein x = 0 bei ℓ = 13 und 12, stets genau eine kurze Q-Relation; sechs Kerne nachgerechnet. Fable-Auftrag `pappus/claude/auftrag-fable-eine-relation.md` liegt bereit (Batch nach Freigabe, ref = main nach Merge). Gegenlesung von D in der Gemini-App mit Begleitdatei (Antigravity im Wochenlimit). Der nächste LOG-Teil ist der vierhundertvierunddreißigste.
- **Nachtrag 17:50 Uhr (Teil vierhundertvierunddreißig):** Gemini-Gegenlesung zu A₁₀ (T1 mit zwei Sondergeraden): trägt. Fable-Batch `claude:msgbatch_011jdDUaKJzDHkyo5hLk2oYJ` läuft (Ablage `pappus/claude/fable-eine-relation.md`, ref a81aa9e8). ChatGPT sucht e = 4, ℓ = 27. Der nächste LOG-Teil ist der vierhundertfünfunddreißigste.
- **Nachtrag 18:15 Uhr (Teil vierhundertfünfunddreißig):** e = 4 bei ℓ = 27/26 (ChatGPT): kein Block, x = 1 auch an unzerlegbaren Kernen. Fable (`claude/fable-eine-relation.md`): Monotonie von x, Schnittbudget, Kollaps- und Keimlemma; Relation des ℓ = 12-Kerns aus einem Fünf-Term-Teilkern (nachgerechnet); kein Hindernis für die Klasse. Offen: Gegenlesung A–D, Tests T6–T10. Der Bridge-Zweig `begleitchat-fable-eine-relation` enthält nur die Rohantwort. Der nächste LOG-Teil ist der vierhundertsechsunddreißigste.
- **Nachtrag 18:15 Uhr (Teil vierhundertsechsunddreißig):** Fables Sätze A–D gegengelesen (A, B tragen; C, D mit Reparatur). T6: alle zwölf x = 1-Kerne scheitern an genau einer Richtung mit Kollapsverlust Budget + 1; minimaler Teilkern = Q-Träger. Nächster Schritt: T8 (Suche mit Kollapsfilter). Der nächste LOG-Teil ist der vierhundertsiebenunddreißigste.
- **Nachtrag 18:45 Uhr (Teil vierhundertsiebenunddreißig):** T8: ℓ = 13 (e = 2) besteht Fables Filter nirgends, konstruktiv in allen 118 Rangmustern blockiert. Starrheitstransfer trägt (Whiteley-Inzidenzmatroid). Neue Geradenkomponenten-Schranke (GKS, ChatGPT) erklärt auch die e = 4-Beinahetreffer; Teilkerne nachgerechnet (`begleitchat-pruefung-teilkern.py`). Offen: Beweis ℓ ≥ 14 in 𝔐 (Fable), Gegenlesung GKS, e = 4-Suche mit GKS-Filter. Der nächste LOG-Teil ist der vierhundertachtunddreißigste.
- **Nachtrag 18:50 Uhr (Teil vierhundertachtunddreißig):** GKS von Gemini gegengelesen: trägt. Fable-Batch `claude:msgbatch_015eecJ4FpBrJEjzRoF9nrs1` läuft (Ablage `pappus/claude/fable-schranke-14.md`, ref 34229fcd). ChatGPT: e = 4 mit GKS-Filter. Der nächste LOG-Teil ist der vierhundertneununddreißigste.
- **Nachtrag 19:10 Uhr (Teil vierhundertneununddreißig):** Lean 558/115 und 1626/335 gemergt (PR #1021, CI grün, Standardaxiome). e = 4, ℓ = 27 mit GKS-Filter: 376 Überlebende, alle x = 3 durch eine gemeinsame Gewichtslinie im gesättigten Neun-Geraden-Netz (geradenübergreifend, GKS sieht das nicht). Fable-Batch `claude:msgbatch_015eecJ4FpBrJEjzRoF9nrs1` ohne Text (max_tokens). Codex arbeitet am Lean-Rang für m = 13. Der nächste LOG-Teil ist der vierhundertvierzigste.
- **Nachtrag 19:15 Uhr (Teil vierhundertvierzig):** ChatGPT-Lesung des OpenAI-Papers „Arithmetic tensor geometry“ unter `erkundung/literatur/`: direkt nur 3m, keine Konkurrenz; Anhänge A/B nur methodisch verwandt. Fable-Fortsetzung `claude:msgbatch_015HLg1sb6QhtXVZ7ezjtAcq` läuft (Ablage `pappus/claude/fable-schranke-14.md`). Der nächste LOG-Teil ist der vierhunderteinundvierzigste.
- **Nachtrag 19:30 Uhr (Teil vierhunderteinundvierzig):** Fable (`claude/fable-schranke-14.md`): Satz K (Minimalabstand ≥ 8, an acht Kernen bestätigt) und Satz L (ℓ ≥ 14 bei e = 2 in 𝔐), ungegengelesen. Nicht für die Einreichung. **Einreichung 13.12.:** Ziel von Justus, so viel wie möglich (m = 13 mit Lean, Untergrenzen 558/115 und 1626/335). Aussagen-Abgleich durch Claude Code und parallel Gemini; Herkunftsabschnitt je Modell; Literaturgrenze benennen. A₉ (m = 9) danach, Lean parallel ab 13.12. Der nächste LOG-Teil ist der vierhundertzweiundvierzigste.
- **Nachtrag 20 Uhr (Teile vierhundertzweiundvierzig und vierhundertdreiundvierzig, PR #1024):** Lean für m = 13 und 5m − ⌊m/13⌋ gemergt (PR #1023, CI grün, Standardaxiome). Satz K und Satz L von ChatGPT gegengelesen: tragen mit lokalen Reparaturen. T13 reproduziert: ℓ = 9 bis 13 leer, bei ℓ = 14 bestehen 41 Profile. Fable-Auftrag `pappus/claude/auftrag-fable-e4.md` liegt bereit (Batch nach Freigabe, ref = Commit nach Merge von #1024). Parallel geplant: ChatGPT T14 (e = 4, ℓ = 27 abseits gesättigter Netze). **Morgen früh zuerst die Einreichung:** Builds auf main prüfen, Änderungsliste für `palomar-entwurf-pappus.md`, Aussagen-Abgleich durch Claude Code und Gemini, Herkunft je Modell. Danach geht es in einem neuen Chatfenster weiter. Der nächste LOG-Teil ist der vierhundertvierundvierzigste.
- **Offen, Untergrenzen-Seite (Idee von Dot, 12.12., 19 Uhr):** Im Vojta-Manuskript des OpenAI-Math-Updates vom 12.12.2026 (`preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026`, Abschnitt zum Transport) werden die Fehler vieler Tests getrennt: Was durch denselben kleinen Quotienten läuft, wird einmal bezahlt, der Rest einzeln. Frage für die Brent-Fehler jenseits von 558/115 und 1626/335: Gibt es einen gemeinsamen Quotienten, sodass mehrere Fehlerbudgets einmal statt getrennt bezahlt werden? Aufnehmen, wenn die Untergrenzen wieder dran sind. Das Paper „Arithmetic Tensor Geometry“ desselben Updates hilft für ⟨3,2,m⟩ nicht. Es ist fehlerstabil, also approximativ, und liefert nur das Flattening 3m.
- **Morgen:** Prüfung nach Abschnitt 5 (Verfahren und Lean-Sätze), Palomar-Eintrag (Umfang entscheidet Justus), Entwurf der Mail an Yang (eventuell auch an Tsyganov et al. und Sedoglavic). Danach die Fortsetzung von A₉ (Pakete M bis O).

## Stand vom 10.12.2026, 23:30 Uhr (älter)

- **Kostenlage:** Claude-Wochenkapazität fast aufgebraucht, sparsam arbeiten. Hauptarbeit macht ChatGPT (ein Ziel je Auftrag, wenige Teilfragen, Abbruchregel). Enge Gegenlesungen über Gemini Neon in der App (ein, zwei Punkte). Fable-Batches über die Bridge (Denkstufe high, je Anfrage Freigabe von Justus); Console-Guthaben rund 130 US-$, verfällt in den nächsten Wochen. Astra über OpenRouter nur, wenn es hakt. Claude Code eher Sonnet oder Opus mit mittlerem Aufwand.
- **A₉, Kette:** Wegdatei `claude/chatgpt-a9-wegdatei-rho3-v2.md`, Lean-Inventur `claude/chatgpt-lean-inventur.md`, Brücke `claude/chatgpt-a9-lean-bruecke.md` (je mit Lesenotiz). Lean führt bis zum Profil A₉; Ziel in Lean-Form ist NoCaseA (`rank_3_2_9_of_noCaseA`, nur im Erkundungsbereich). Die Brücke leitet den geometrischen Rahmen und die kubische Unisolvenz aus Lean-Satzköpfen her; die Defektgleichung ist eine lineare Identität für jedes u_Ω.
- **A₉, bedingt ausgeschlossen:** (6,3,1); Gruppe e = 2 (DA); (6,4,0) außer VN6; aus (5,4,1) die Minimalklasse (EH), 2+1 (MH3), die Klassen mit b = 3, 4 (FR3).
- **A₉, u_Ω ≤ 6 bedingt ausgeschlossen** (Teil dreihundertsiebenunddreißig): `claude/chatgpt-a9-uomega-budget.md` mit Lesenotiz; u_Ω ≥ 7 aus Σδ_β = 18 − u_Ω und m_β ≥ 3δ_β unter dem Rahmen der Brücke; Neon-Gegenlesung: §1.1 und §1.5 tragen (Teil dreihundertachtunddreißig). Offen: Lean-Belege für Brücke §2.1, §2.2 (ii) und Brent im bewegten Rahmen, Auftrag `claude/auftrag-codex-a9-rahmen-lean.md` (Sol in Codex; Codex-Volumen wieder verfügbar, für knifflige Stellen, Routine weiter im ChatGPT-Chat).
- **Plan A₉-Rest (Teil dreihundertneununddreißig):** ChatGPT sucht den gemeinsamen Kern der Restliste (`claude/auftrag-chatgpt-a9-restliste-kern.md`); danach Astra in Codex auf genau diesen Kernsatz, mit Rechnererlaubnis (Rechnungen über kleinen Körpern nur als Hinweis). Schlupf eins ist schon im Begriff „Schlupfträger“ benutzt (`chatgpt-a9-schlupftraeger.md`), kein eigener Auftrag dazu. (Korrektur, Teil dreihundertvierzig: laut `chatgpt-a9-restliste-kern.md` ist der Schlupf in den offenen Absätzen noch ungenutzt.)
- **Stand Teil dreihundertvierzig:** Codex belegt den Rahmen der Brücke in Lean bis auf die Basis a_i h_l von J (Prosa aus Lean-Belegen: `claude/chatgpt-a9-basis-j.md`, Teil dreihundertzweiundvierzig; Neon: trägt, Teil dreihundertdreiundvierzig); Kernsatz A an VQ3 (Astra, PR #912, Teil dreihundertvierundvierzig) nicht entschieden; Engpass ist schon die Gleichheit der vier Pfadräume A_{n_H}U_H (GF(16)-Stichprobe: Rang 6–8 statt 3), Pfadräume (Teil dreihundertsechsundvierzig): exakte Paarbedingung F_n = F_m, kein Ausschluss. Plan: ChatGPT-Kerndossier (`claude/auftrag-chatgpt-a9-kerndossier.md`), danach Fable-Strategieauftrag (Diagnose, drei bis vier Ansätze mit billigen Tests; Freigabe je Anfrage) und Gemini-Deep-Research-Prompt (verwandte Probleme in anderen Feldern: Cayley–Bacharach/Interpolation, Tensorrang-Schranken, endliche Geometrie in Charakteristik 2), beide auf Basis des Dossiers. Stand Teil dreihundertsiebenundvierzig: Dossier `claude/chatgpt-a9-kerndossier.md` abgelegt; Aufträge `claude/auftrag-fable-a9-strategie.md` (Bridge-Batch, Freigabe ausstehend) und `claude/auftrag-gemini-deepresearch-a9-kern.md` (Justus kopiert in Deep Research) liegen bereit.
- **Wichtigster Stand (Teil dreihundertachtundvierzig):** `claude/chatgpt-a9-globaler-starrheitssatz.md` behauptet einen konditionalen Ausschluss des ganzen u_Ω = 7-Rahmens (T singulär, e = 2, ρ = 3, Doppel-Ausnahme per Bézout). §§1–3 im Begleitchat nachvollzogen, §4 nicht. Nächster Schritt: zwei unabhängige Gegenlesungen (Nicht-OpenAI), §§1–3 und §4 getrennt. Fable-Strategie und Gemini-Literatur abgelegt, durch den Starrheitssatz vorerst zurückgestellt. Gegenlesungen (Teil dreihundertfünfzig): Neon G2/G4 trägt, Fable §4 trägt mit kleinen Ergänzungen, DA3 entbehrlich. Neon G3, G5, G6, G7 trägt (Teil dreihunderteinundfünfzig): Starrheitssatz vollständig gegengelesen. Offen: Eingänge DQ §2 und (C8)–(C10) außerhalb der Claude-Familie; Wegdatei für die neue Kette; Lean und Prüfung nach Abschnitt 5 (bräuchte eine neue Stufe, Entscheidung bei Justus). Aufträge bereit (Teil dreihundertzweiundfünfzig): `claude/auftrag-chatgpt-a9-wegdatei-starrheit.md`, danach `claude/auftrag-astra-a9-lean-bauplan.md`; Neon-Frage zu DQ §2 und (C8)–(C10) im Chat ausgegeben. Wegdatei abgelegt (Teil dreihundertdreiundfünfzig): `claude/chatgpt-a9-wegdatei-starrheit.md`, offen (a) Nr. 1–10, (b) Budget Nr. 11–14, (c) DQ, (d) Nr. 19/24, (e) §4 außerhalb Claude. (c) DQ durch Neon gegengelesen: trägt (Teil dreihundertvierundfünfzig). u_Ω ≥ 7 auch direkt aus der Quotientenbasis (Q2 in `claude/chatgpt-globale-operatorstarrheit.md`), das Spektralbudget könnte vom kritischen Pfad fallen. Nächstes: Astra-Bauplan, sobald Codex-Limit frei (Q2 dem Auftrag als Hinweis mitgeben). Ideen für A₁₀, A₁₁ und Steigung fünf: `erkundung/ideensammlung.md` (ergänzen, nicht umschreiben). Brent und Konvention in (14A) belegt. Restliste in drei Gruppen A, B, C; Kernsatz A (Liftabbildung nicht null) mit Testinstanz VQ3 ist der nächste Auftrag, an Astra in Codex. Künftig Codex-Ergebnisse direkt als Pull Request mit nur der Ergebnisdatei; Lesenotiz und LOG ergänzt der Begleitchat.
- **A₉, offen:** dreizehn Tripel (VN6, sechs mit e = 1, sechs mit e = 0, RS7 bei r ≤ 3); Rest von MH4 (Blatt ist primaler Fano-Punkt); übrige (5,4,1)-Klassen; ungenutzte Lean-Sätze für Charakteristik 2 (`triangle_witness`, `omega_projection_bound`); Hypothesen von `split_operators` gegen den Satzkopf.
- **Erledigt (Teil dreihundertsechsunddreißig):** Fable-Gegenlesung der Brücke abgelegt als `claude/fable-gegenlesung-a9-lean-bruecke.md` mit Lesenotiz `claude/pruefung-fable-gegenlesung-a9-lean-bruecke.md`. Drei Stellen tragen bedingt; `split_operators` abgeglichen (bedingt auf §2.1). Offen: Lean-Köpfe zu §2.1 und §2.2 (ii) (`witness_kernel_diag`, `brentQ_apply`) gegen den Bericht, am besten durch ein Nicht-Claude-Modell. Fable-Kosten bisher rund 7,78 US-$ (Strategie-Batch 1,93 US-$, Gegenlesung §4 0,92 US-$).
- **Backlog bei Justus:** Palomar-Einträge im ORCID-Profil von Hand nachtragen (Works → Add manually); Antwort auf Issue #896 (Kernsatz: „No human mathematician has been involved at any stage of the project.“).

- **Abendstand 10.12.2026 (Kurzfassung):** A₉ in Charakteristik 2 ist in Prosa konditional ausgeschlossen durch `claude/chatgpt-a9-globaler-starrheitssatz.md`; Kette in `claude/chatgpt-a9-wegdatei-starrheit.md` (31 Schritte). Gegengelesen: G1–G7 im Begleitchat nachgerechnet und durch Neon, §4 durch Fable, DQ §2/(C8)–(C10) durch Neon. Offen außerhalb Claude: Wegdatei (a) Nr. 1–10, (b) Budget (entfällt evtl. durch Q2 aus `claude/chatgpt-globale-operatorstarrheit.md`, u_Ω ≥ 7 aus der Quotientenbasis, im Begleitchat nachgerechnet), (d) Endübergänge Nr. 19/24, (e) §4. Nächster Schritt: Astra-Bauplan `claude/auftrag-astra-a9-lean-bauplan.md`, sobald das Codex-Limit frei ist; Lean-Formalisierung bräuchte eine neue Stufe (Entscheidung Justus). Ideen für A₁₀, A₁₁, Steigung fünf: `erkundung/ideensammlung.md`.
- **Fremdes Paper (10.12.2026, noch nicht abgelegt):** L. Eriksson (mit Google Antigravity), „Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of ⟨3,2,m⟩“, AIRR.SCIENCE ARR-2026-2RB6E9VZMG86RT9Z v1, nicht begutachtet. Benutzt das 32-Variablen-Moving-Frame-Polyeder aus diesem Repo (Commit f7252d9a) als ungeprüfte Eingabe; behauptet 223m ≤ 46r (Char ≠ 2) und r ≥ 126t+64 für m = 13(2t+1). Für A₉ irrelevant. To do: ins Radar aufnehmen; klären, welches Polyeder f7252d9a ist und ob es geprüft ist.

## Ziele und Stand

Siehe `erkundung/lage-n2m.md` (Lagebild, wird überschrieben). Das Inhaltsverzeichnis `erkundung/README.md` ist auf dem Stand vom 06.12.2026.

## Mathematischer Stand (Kurzfassung, 09.12.2026, 01:00 Uhr; A₉ und Steigung 5 um 15 Uhr, A₉ und m = 10, 11 um 23 Uhr ergänzt)

Zum Einlesen für einen neuen Begleitchat. Alles ist ungeprüft, außer wo `pruefvermerke/` etwas anderes sagt; maßgeblich sind die genannten Dateien. Vor jedem neuen Auftrag gegen diesen Abschnitt und `versuche/` auf Doppelarbeit prüfen.

### Rahmen

- Gegenstand ist R(⟨3,2,m⟩), oben 5m (Hopcroft–Kerr). In Lean belegt sind Yang + 1 ab m = 12 (B-040) und die Steigung 63/13 über jedem Körper (B-042). Den Status beider Einträge nennt `pruefvermerke/`.
- Steigung 5 ist wegen Subadditivität dieselbe Aussage wie R = 5m für alle m (`chatgpt-wegekarte-steigung-fuenf.md`).
- Offene Einzelwerte sind m = 9 bis 11. Der aktive Strang ist A₉ (m = 9).

### A₉ (m = 9, Charakteristik 2, u_Ω = 7, dim D = 1)

- **Steht (alles unter den übernommenen Eingängen SC/FE, (FL), (EI), DQ, FP9):**
  - Klassenzählung ausgereizt (Fable: Gradidentität 23 = 23); keine Profilarbeit mehr.
  - **ρ ≤ 2 ist profilunabhängig ausgeschlossen:** FP9 (r ≤ 7, Λ-Paare unabhängig; Opus-Gegenlesung trägt) und das Mischrelations-Ranglemma (`claude/chatgpt-a9-mischrelation.md`, Opus-Gegenlesung trägt, alle sechs Punkte; §3 deckt r = 7 schon selbst). Lesenotizen `claude/pruefung-opus-gegenlesung-a9-f12-pol.md`, `claude/pruefung-chatgpt-a9-mischrelation.md`, `claude/pruefung-opus-gegenlesung-a9-mischrelation.md`.
- **ρ = 3 (Stand 09.12.2026, 15 Uhr):** r ≤ 7 und R ∩ F^Λ = 0 (Λ-Satz `claude/chatgpt-a9-lambda-rho3.md`, Opus trägt). Alle Tripel mit r = 7 ausgeschlossen: (7,1,2) Außenkapazität (`claude/chatgpt-a9-sieben-eins-zwei.md`), (7,3,0) über SD6 (`claude/chatgpt-a9-sieben-zwei-defekte.md`, `claude/claudecode-a9-sd6-system.md`, `claude/chatgpt-gegenlesung-a9-sd6.md`), (7,2,1) über K₄ mit Blattkante (`claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md`); jeweils gegengelesen. u_Ω ≤ 6 fällt über das Spektralbudget (`claude/notiz-a9-uomega-kleiner-sieben.md`, Ausschrift fehlt). **Offen: zwanzig Tripel mit r ≤ 6.** Grundlage `claude/chatgpt-a9-r-hoechstens-sechs.md` (RS1 bis RS7, Opus trägt): Einheitsrelation genau bei g_H = 0, bei r ≤ 3 unmöglich, bei r = 4 bis 6 nicht erzwungen; jede Relation hat mindestens fünf aktive Geraden. (6,3,1) eingeengt (`claude/chatgpt-a9-sechs-drei-eins.md`, sechs Außenformen SE1).
- **(6,3,1), Stand 09.12.2026, 23 Uhr** (alle Dateien unter `char2-allgemein/claude/`, je mit Lesenotiz):
  - *Werkzeuge, je von zwei Familien gelesen, nicht an eine Außenform gebunden:* **TK3** Korangfilter an der Ausnahmegeraden E (Außenparameter von mindestens drei Λ-Kanten ⇒ eigene E-Markierung, höchstens zwei; `chatgpt-a9-tau-kollisionen.md`, `opus-gegenlesung-a9-tau-kollisionen.md`). **TK5′** (bei zwei eigenen E-Parametern v, w hat jede Λ-Gerade, die E außerhalb markiert, Außenpaar {v,w}; eigene Zweierblöcke nichtskalar, höchstens zwei Λ-Richtungen mit Paarbedingung; Opus §5, `chatgpt-gegenlesung-a9-tk5-strich.md`). **Kontraktionsweg KR3–KR5** (π₀M(v)k = 0 mit dem Quadrat eines Zentrums kontrahieren, über pr_E zurückheben, M(v)k = 0 gegen ρ = 3; `chatgpt-a9-k2-restmuster.md`, `opus-gegenlesung-a9-k2-restmuster.md`). **TC1–TC4** Häufigkeitsschwellen, Zeilenraumfilter, Einmarkierungsfilter (`chatgpt-a9-teilkollisionen.md`, `opus-gegenlesung-a9-teilkollisionen.md`, dort neuer Lagefilter). **BC1** Markierungshindernis: kein skalares Außenzentrum mit Wurzelpaar gleich den beiden eigenen E-Parametern trägt drei Λ-Geraden (`chatgpt-a9-k4e-blatt-c.md`, `opus-gegenlesung-a9-k4e-blatt-c.md`).
  - *Ausgeschlossen:* K₄-Außenform (SE9, `claudecode-a9-se9-system.md`, `chatgpt-gegenlesung-a9-se9.md`); K₄−e mit Blatt an C (BC1/BC2 unter TC3); in K₂ (3+2), K₃ (2+1+0) und K₄−e mit Blatt an A die Vollkollisionen.
  - *Offen:* In K₂, K₃ (2+1+0), K₄−e mit Blatt an A je acht Zweier-Signaturen mit eigenem Paar {v,w} oder {u,s} (s neu, AB dann allein an einem eigenen Punkt) und Einer-Signaturen (4) nur β = v, (5), (6) (`chatgpt-a9-bc1-drei-formen.md`, BM1–BM3, nicht gegengelesen). Häufigkeits- und Inzidenzschlüsse sind dort ausgeschöpft; jede weitere Streichung braucht die Kopplung über k, und KR4 erzwingt bei Teilkollisionen an den B-Blättern nicht mehr d = 0 (Gegenprobe Opus). Ferner K₃ mit Blättern 1+1+1, nichtskalares C, (6,4,0), übrige Tripel mit r ≤ 6. Nebenbefund Opus (nicht gegengelesen): BC1 Sonderfall einer allgemeineren Inzidenzregel.
  - *Offene Entscheidung:* gemeinsamer Kopplungsschluss für {v,w} und {u,s} versuchen oder die Werkzeuge TK3, TK5′, BC1, Kontraktion zuerst auf (6,4,0) richten.
  - *Arbeitsweise, die heute trug:* ChatGPT findet (ein Ziel, volle Denkzeit, im Chat des vorigen Berichts), Opus in Claude Code liest gegen (Aufwand hoch, Sitzung nach dem PR beenden), beides parallel; Skripte der Gegenlesungen im Begleitchat neu ausführen. Fehlendes Werkzeug für r ≤ 3: Konsistenzsatz für Relationen mit mehreren Defektgeraden (RS7).
- **m = 10, 11 (09.12.2026):** Profilaufzählung mit Eigenwertbudget und Produktrang auf A₁₀, A₁₁ bei u_Ω = 8 übertragen (`claude/chatgpt-a10-a11-profile.md`, Programm nachgerechnet): 341 von 797 bzw. 70 von 135 Profilen bleiben, Filter P streicht ohne Blockkopplung nichts; konditional auf das nur in Prosa vorliegende Spektralbudget. Kein Folgeauftrag.
- **Gescheitert:** C₄-Koeffizientenspann (`versuche/V-C4-a9-koeffizientenspann.md`), Gröbner direkt, Korang-Fallarbeit, Toeplitz-Ränge; frühere ρ = 3-Läufe von ChatGPT, Astra und Fable.
- **Vor Lean oder Protokolltext:** eine Wegdatei, die die Eingangskette für ρ ≤ 2 vollständig aufzählt.

### Steigung 5

- **Steht:**
  - Grenzrangfeste Werkzeuge allein reichen nicht (14/3); die LP-Methode ist bei 591/122 bzw. 606/125 ausgereizt.
  - Split-Abflachung r + ℓ = 6m + Δ_A. Bei Δ_A = 0: exakter Blockkern plus Konik-Rahmen (Fable). Kandidat K₀: ℓ ≤ m. Begleitdatei für Modelle ohne Repozugang: `steigung-fuenf/begleitdatei-konik-rahmen.md`.
  - **Wo die Information sitzt** (`steigung-fuenf/claude/fable-biorthogonalitaet.md`; Gegenlesung `chatgpt-gegenlesung-fable-paarzerlegung.md` trägt; unabhängig bestätigt von der Gemini-App `gemini-app-konik-rahmen.md`):
    - Drei y-Punkte: rein linear (Zeilen- und Spaltenspanntest). Über F₂ ist jeder Rahmen so; daher die F₂-Befunde.
    - Ab vier Punkten: Paarsummen W_{y_i} + W_{y_k}. Bei lauter Rang-eins-B_s (Δ_B = 0) ist ein Rahmen eine Paarzerlegung X = ⊕ Y_{ik} (Lemma C), daraus der Schnitttest (P1): ∩(W_{y_i} + W_{y_k}) = 0.
    - Gemini: Rahmen = Eigenzerlegung eines Begleitoperators T = [[0, A], [I, B]]; Δ_B = 0 heißt A, B kommutieren.
  - **(B2)** (`chatgpt-rang-zwei-spalten.md`, ungeprüft, Opus-Gegenlesung beauftragt): dim ∩(W_{y_i} + W_{y_k}) ≤ binom(p−2, 2)·⌊b₂/2⌋ für jeden Rahmen.
  - **Kern m = 24, ℓ = 25 über F₄:** Schnitt 8 (`claudecode-paartest-f4.md`, nachgerechnet); also kein Rahmen mit Δ_B = 0, und nach (B2) b₂ ≥ 6. Die Länge 119 ist damit **nicht** ausgeschlossen; der Defekt wandert auf die B-Seite (dort ist „r ≥ 5m“ dieselbe Frage gespiegelt).
  - **Ernüchterung** (`claudecode-paartest-sechserkerne.md`, nachgerechnet): Alle dreißig F₂-Sechserkerne (ℓ = m = 6) haben selbst Schnitt 2 über F₄, F₁₆, F₆₄; die 8 sind viermal diese 2. Der Test sieht eine Eigenschaft dieser Bausteine, nicht den Überschuss ℓ − m.
  - (LR) (Lokalisierung auf Blocksummen): für p = 3, für Pakete mit höchstens vier Termen und einige Zweirelationsfälle erledigt (Astra §4, `chatgpt-lr-ueberlappend.md`); erster offener Pakettyp fünf Terme, zwei Relationen. Literatur ohne Treffer (`literatur/chatgpt-direktsummen.md`).
- **Gescheitert oder ruhend:** Kompression (V-C1), Kappe zu 2v (V-Z2), Blocklinie, Rangschranke (9), SAT-Suche am Kern 24 ohne Struktur, direkte Projektion von Rahmen.
- **Offene Lücke, eingeengt:** eine Größe, die bei HK-Verfahren null ist und mit ℓ − m wächst, vermutlich unter gleichzeitiger Benutzung von A- und B-Seite (Δ_A und Δ_B). Nächster Schritt nach Absprache mit Justus (09.12.2026): Ideensuche in einem neuen Chat über Fable, Astra und Sol, mit der Begleitdatei und den neuen Befunden.
- **Stand 09.12.2026, 15 Uhr:** Suche nach einer Größe Φ ruht (`versuche/V-N1-netzkorang.md`). Inzidenzweg: Σ_s |I_M(s)| ≥ 6ℓ trägt (`chatgpt-inzidenzlemma.md`), an allen Daten scharf und zirkulär (`claudecode-gruppenkosten.md`). (LR): Pakettyp LR(5,2) hat Gegenbeispiele auf Paketebene, tritt bei Δ_B = 0 nicht auf (`claudecode-lr-fuenf-zwei.md`). Keine eigenen Aufträge, solange m = 9 läuft.
- **Leitlinie (Vorschlag ChatGPT, mit Justus vereinbart 09.12.2026):** Bei jedem tragenden Beweisschritt kurz festhalten, welche gemeinsame Bedingung einer vollständigen Zerlegung verhindert, dass sich lokale Einsparungen addieren, mit genauen Voraussetzungen. Ein Transfer auf ein zweites Format (vorzugsweise ⟨4,2,5⟩) erst, wenn ein Lemma nicht an die A₉-Zahlen (Charakteristik 2, u_Ω = 7, dim V = 17, zehn kubisch unisolvente Normalen) gebunden ist. Kein eigener Strang zu ⟨4,2,m⟩.
- **Vorgemerkt (09.12.2026):** Diagonalpilot ⟨5,2,5⟩ mit ⟨3,2,3⟩ als Kontrolle und ⟨6,2,6⟩ als Gegenprobe, nach m = 9 bis 11; Merkposten `erkundung/radar/vorgemerkt-diagonale-n2n.md`.
- **Zuerst lesen:** die Lesenotizen neben `claude/fable-biorthogonalitaet.md`, `chatgpt-rang-zwei-spalten.md` und `claudecode-paartest-sechserkerne.md` (alle in `steigung-fuenf/`).

### Sonst

- ⟨4,2,m⟩: Es gibt nur eine Notiz (`chatgpt-transfer-32m-auf-425.md`), sparsam mitdenken. ⟨4,2,4⟩ = 26 dient als Prüfstand.
- A₁₀ sowie B₁₀ und B₁₁ ruhen. Ihr Stand steht unter „Ausstehend“.

## Ausstehend

- **Stufe 14 ist auf `main`:** PR #676, Merge-Commit `bc7d252`. Alle vier Läufe sind grün (Lean-Bau 516, Comparator 99, Zweitlauf B-016 30, Zweitlauf 149). Fahrplan mit Justus vom 07.12.2026: Erst wird δ_T ≤ 2v in Charakteristik 2 versucht (`char2-allgemein/auftrag-chatgpt-zweiv.md`, höchstens ein Folgelauf, Fable nur bei tragfähigem Ansatz). Gelingt es, folgt Stufe 15 mit 606/125, sonst mit 63/13 (Diagonalkern- und Rückkehrzeile, vorher Gegenlesung durch ChatGPT). Danach die Einreichung bei Palomar, mit Verweis auf `Sergio280/lean-kronecker-tensor-rank`.
- **Kompression:** als Versuch abgelegt (`versuche/V-C1-kompression-zusammenlegen.md`, Beschluss von Justus am 07.12.2026). Ein neuer Anlauf nur mit einem der dort genannten nicht abgedeckten Punkte.
- **Diagonalkern in Charakteristik 2:** Die Linie zur Kappe und zu S ist abgelegt (`versuche/V-Z2-kappe-zwei-v.md`, 08.12.2026). Stufe 15 (63/13 in Lean) wird in einem frischen Chat vorbereitet: `erkundung/stufe15-uebergabe.md`.
- **Wegekarte zur Steigung 5:** liegt vor (`chatgpt-wegekarte-steigung-fuenf.md`, Lesenotiz `pruefung-chatgpt-wegekarte-steigung-fuenf.md`, Auftrag `auftrag-chatgpt-wegekarte-steigung-fuenf.md`). Kernpunkte: Z1 ⇔ Z2 ⇔ Z3 wegen Subadditivität, also ist Steigung 5 die volle Hopcroft–Kerr-Aussage R = 5m für m ≥ 3; Defizit D = n − g − d − e = 3(5m − r) = 3(ℓ − m − Δ_A); grenzrangfeste Werkzeuge allein ausgeschlossen (14/3); (9) braucht einen Verlust relativ zu d_Ω (t_λ ≤ d_Ω/4 im reinen d-Stratum), nicht vor d_Y; Blockkappe ℓ ≤ m + cΔ_A mit c = 13/12 gäbe 39/8. Empfehlung: Stufe 14 sichern, 39/8 bei 2 ≠ 0 als nächstes messbares Ziel, Blockstrang mit Ergänzungstest, k₂ = 0 in die quadratische Abrechnung. Drei Aufträge daraus vergeben (07.12.2026): ChatGPT `steigung-150-31/auftrag-chatgpt-atomtest-rangschranke.md` (kleinster Fall von (9): d = d_Ω = 1, g = d_Y = 0 ⇒ t_λ = 0) – liegt vor, Urteil offen (`quadratisch/chatgpt-atomtest-rangschranke.md`, Lesenotiz `quadratisch/pruefung-chatgpt-atomtest-rangschranke.md`): charakteristikfreier Sieben-Faser-Test (t_λ > 0 ⇒ mindestens sieben passende Fasern auf der Ausnahmegeraden, Grad 1: mindestens sechs Ω-Fasern), Restlücke ψ(K²H_λ) = 0. Folgeaufträge: Gegenlesung durch Opus (`steigung-150-31/auftrag-opus-gegenlesung-atomtest.md`, Aufwand mittel) – liegt vor (PR #645, Lesenotiz `quadratisch/pruefung-opus-gegenlesung-atomtest.md`): alle acht Punkte tragen, zwei mit fehlendem Satz; zweite Gegenlesung zum Grad-1-Ausschluss liegt vor (PR #654, Lesenotiz `quadratisch/pruefung-opus-gegenlesung-iteration.md`): alle sieben Punkte tragen, IT3, IT4 und T7 gegengelesen, Restlücke an ChatGPT (`steigung-150-31/auftrag-chatgpt-atomtest-iteration.md`) – liegt vor (`quadratisch/chatgpt-atomtest-iteration.md`, Lesenotiz `quadratisch/pruefung-chatgpt-atomtest-iteration.md`): FP5-Grad 1 über jedem Körper ausgeschlossen (duale Regel IT3 aus Minorenrelation und Zerlegung T7, vom Chat nachgelesen); Grad 0 braucht vollen Rohspann (IT7), bei drei einfachen Ω-Fasern mindestens fünf Y-Kopplungsdimensionen (IT14); Restlücke IT17; Gegenlesung von IT3, IT4, T7 empfohlen; Folgeauftrag an ChatGPT: duale Regel über mehrere Stabilisatorblöcke (`steigung-150-31/auftrag-chatgpt-rangschranke-bloecke.md`) – liegt vor, Urteil offen (`quadratisch/chatgpt-rangschranke-bloecke.md`, Lesenotiz `quadratisch/pruefung-chatgpt-rangschranke-bloecke.md`): Rechteckregel BL5 für jede Form in Q^⊥, Lokalisierung BL4 bei d_Y = 0, bewegte Normalformen entfallen für jeden Block, summierbare Zeile BL9 ohne Viertelverlust, Koniken bei δ_B = 2; Kopienargument zeigt, dass ein lokaler Preis je Block nicht reicht; Restlücke globale Kopplung; Folgeauftrag dazu an ChatGPT (`steigung-150-31/auftrag-chatgpt-globale-kopplung.md`) – liegt vor, Urteil offen in beiden Charakteristiken (`quadratisch/chatgpt-globale-kopplung.md`, Lesenotiz `quadratisch/pruefung-chatgpt-globale-kopplung.md`): exakte Erhaltung u + Ση_y = d_Ω + τ + g (GK1), gemeinsamer Liftoperator gibt η ≥ 2k für k aktive einfache Dreierblöcke (GK8), also nur halber Viertelpreis; Zweiblockfall eingegrenzt (|Ω| ≥ 8, r ≤ 6m − 4); bei 2 = 0 bringen (i)/(ii) im Kern-LP nichts (591/122), nur bedingt mit der Lesart e_Ω ≤ EE 160/33; Abbruchkriterium ausgelöst, Blocklinie ruht; Berichtigung: die Werte des erweiterten LP gelten nur im reinen Stratum, e_Ω ≤ EE steht schon im globalen LP. Global hebt in Charakteristik 2 nur δ_T: δ_T ≤ N gibt 63/13, δ_T ≤ 2v oder h* + v gibt 606/125 (LP der Grenzanalyse, vom Chat gerechnet). Dazu zwei Aufträge, `char2-allgemein/auftrag-chatgpt-diagonalkern.md` (Theorie) und `char2-allgemein/auftrag-antigravity-diagonalkern-messung.md` (Messung, Gemini 4 Neon, Reasoning hoch); ChatGPT-Bericht liegt vor (`char2-allgemein/chatgpt-diagonalkern.md`, Lesenotiz `char2-allgemein/pruefung-chatgpt-diagonalkern.md`): neue Zeile δ_T ≤ L + ℓ₀ − 3t + 3v + 6R + 7ν über Hasse-Lift zweiter Ordnung (DK1) und Überlappung ℓ₀ = dim O_Y (DK3); im GA-LP über jedem Körper 1347/278 ≈ 4,84532 statt 591/122, vom Chat nachgerechnet; Prosa, ungeprüft; Opus-Gegenlesung liegt vor (PR #673, Lesenotiz `char2-allgemein/pruefung-opus-gegenlesung-diagonalkern.md`): Zeile trägt; Lücke in DK §1 (Term ℓ·π(h) fehlt), ersetzt durch K35a über F und Trägerargument; K35a damit ausdrücklicher Eingang. Folgeberichte liegen vor: `char2-allgemein/chatgpt-diagonalkern-2.md` (Lesenotiz `char2-allgemein/pruefung-chatgpt-diagonalkern-2.md`): Rückkehrzeile RET-v δ_T ≤ N + 4v + q_Y + 4R − 2EE + 2ν über Ableitungsstabilität des zweiten Fehlerraums und quadratische Rückkehr, Prosa-Steigung über jedem Körper 63/13 ≈ 4,84615, vom Chat schrittweise nachgelesen und LP nachgerechnet; Opus-Gegenlesung liegt vor (PR #679, Lesenotiz `char2-allgemein/pruefung-opus-gegenlesung-ret.md`): alle acht Kontrollpunkte tragen, K35a nun in Prosa hergeleitet; Bedingung: R als maximaler Rang über alle Richtungen (GA §0), im Repo zu belegen; `chatgpt-dk-bausteine.md` (Lesenotiz `pruefung-chatgpt-dk-bausteine.md`): kein Gewinn, aber schärfere Bildzählung und ungerades Gleichheitsgesicht auf R = α = β = 0 eingegrenzt; dazu Erkundungsauftrag zum Kompressionsweg (Wegekarte §6.4, einziger noch unversuchter Weg mit Reichweite bis 5) an ChatGPT: `erkundung/auftrag-chatgpt-kompression.md`; liegt vor, Urteil (c) (`chatgpt-kompression.md`, Lesenotiz `pruefung-chatgpt-kompression.md`): exaktes Trägerkriterium a + b − p ≤ k für Spaltenrestriktionen, Yang-Schlupf 5r − 24m = 2s₀ + s₁ + s₂; Gegenprobe an den HK-Dateien: verlustfreier Abbau nur bei m = 6, beste Rate bei m = 8 genau 24/5; kein Mechanismus über 24/5, Linie ruht; ⟨2,2,m⟩ nach Shitov 2026 über Quotienten-Injektion, nicht Induktion; ChatGPT meldet im Chat einen Abbau 40 → 35 im HK-Verfahren m = 8 durch Löschen plus Zusammenlegen gleicher Faktoren (noch nicht belegt); Auftrag dazu und zur gemeinsamen biorthogonalen Ergänzung des F₅-Kerns `m=4 alle-rkB2`: `auftrag-chatgpt-ergaenzung-kompression.md`; Trägertabellen liegen vor (PR #677, Lesenotiz `pruefung-claudecode-traeger-deltaA0.md`): 24 Verfahren mit Δ_A = 0, Vermutungen V1 (Δ_A = 0 ⇒ Δ_B = 0), V2 (Y-Paare auf 2m Linien), V3 (reines Löschen gibt ohne Block 5k − 1, der fehlende Summand ist ein Ω-Summand – passt zum Zusammenlegen 40 → 35); für den Teilfall Δ_A = 0 beauftragt: Trägertabellen per Claude Code (`auftrag-claudecode-traeger-deltaA0.md`, Antigravity ist fast an der Kapazitätsgrenze) und Literatursuche per Gemini Deep Research (`literatur/auftrag-gemini-deep-research-gleichheitsfaelle.md`) – liegt vor (`literatur/gemini-gleichheitsfaelle.pdf`, Notiz `literatur/gemini-gleichheitsfaelle-notiz.md`): Literatur fast ganz bekannt, Neuwert nur in den eigenen Transferanalysen (Strassen gesättigt und unzerlegbar; rechteckige Sättigungsgleichungen; Block-Twist ab m = 6); weitere breite Deep-Research-Läufe zu ⟨3,2,m⟩ lohnen kaum; Fable erst bei Ansatzpunkt; keine Anfragen an Menschen (Justus, 07.12.2026); GitHub-Abgleich vor der nächsten Palomar-Einreichung (`literatur/github-abgleich-2026-12-07.md`): kein Vorläufer für 1647/340 oder Yang + 1, aber eine frühere unabhängige Lean-Formalisierung von Yangs ⌈(24m+2)/5⌉ (`Sergio280/lean-kronecker-tensor-rank`, Oktober 2026), im Repo bisher nicht erwähnt, in `lit/` und den Metadaten zu nennen; geplant, nach dem laufenden Ergänzungsauftrag: gezielte Suche durch Antigravity nach Verfahren dieses Profils mit mindestens sieben Fasern auf der Ausnahmegeraden, Auftrag `steigung-150-31/auftrag-antigravity-ausnahmegerade.md` – liegt vor (PR #663, Lesenotiz `quadratisch/pruefung-antigravity-ausnahmegerade.md`): Nullmessung, überall t_λ = 0; entscheidend ist der (AT)-Rang auf dem Träger E(L), nicht auf der Geraden; Kern drei Ω- und sechs Y-Fasern lokal aktiv, Vollendung nur mit Überschuss (d_Ω = 5 bzw. g = 42, d_Ω = 20, t_λ = 1); Antigravity `abflachung-bloecke/auftrag-antigravity-ergaenzung.md` (Ergänzungstest der Blockroute bei Δ_A = 0, 1) – liegt vor (PR #646, Lesenotiz `abflachung-bloecke/allgemein/pruefung-antigravity-ergaenzung.md`, zwei Skripte vom Chat neu gerechnet, gleich): der lineare Ergänzungstest schließt bei Δ_A = 1 nichts aus (Vollrang-Zeugen schon bei m = 4, wo R = 20 bekannt ist), nötig ist ein biorthogonaler Test; Satz 4.4 (höchstens zwei Rang-1-Blöcke, gleicher Anker unmöglich) ist ein brauchbarer Baustein; bei Δ_A = 0, ℓ = m + 1 kein Kernsystem gefunden; Fable `steigung-150-31/auftrag-fable-koszul-kette.md` (k₂ = 0 einbauen, neue Kettenzeile, exaktes LP) – liegt vor (PR #643, Lesenotiz `quadratisch/pruefung-fable-koszul-kette.md`, LP vom Chat neu gerechnet, gleich): keine Verbesserung; Kettenverlust durch 9v nach oben beschränkt, Turm-Zeile Z2 neu, aber nicht bindend; bedingt gäbe Kettentiefe zwei (I = 0) 39/8 bei 2 ≠ 0 ohne (9). Stufe 14: Protokoll 0.16 mit Stufe 14 liegt auf `main` (PR #633, Merge `4bc2028`); Start mit der Startnachricht von Justus.
- **C16 Charakteristik 2:** Gegenlesung durch Claude Code liegt vor (PR #561): trägt, zwei Punkte mit Korrektur; offen, ob der kubische Lean-Satz Vektoren aus I verlangt. Lean dazu: erster Durchgang PR #564 (Lücken: w = 0 ⇒ H ⊆ WP₁, Normalformlemma, Y-Linie ab (A23)), Folgeauftrag `char2-allgemein/auftrag-lean-c16-char2-abschluss-2.md` → PR #575: w = 0 ⇒ H ⊆ WP₁ und Y-Linie erreicht; offen nur w = 0, R = 1 (Normalformlemma plus Brücke Primitivität/Unabhängigkeit). Fable-Querschnitt PR #565: Ecke von 402/83 bei u = 2d, ν = 0 entspricht der Schicht Δ_A = 4 von B₁₀/B₁₁/E₁₁; ChatGPT dazu (`steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`): neuer linearer Schnitt (N1), Steigung 1647/340 in Prosa über jedem Körper; Gegenlesung durch Antigravity trägt (PR #582); Lean-Paket 18 liegt vor (PR #593, `lower_bound_slope_1647_340`), Abgleich durch ChatGPT stimmt (`quadratisch/chatgpt-abgleich-paket-18.md`); Zusatz 591/122 aus denselben Zeilen, bewusst nicht formalisiert. Grenzanalyse liegt vor (`quadratisch/chatgpt-grenzanalyse-steigung.md`): Methode bei 591/122 bzw. 606/125 ausgereizt; nächster Hebel Rangschranke (9) bei 2 ≠ 0 (39/8), Auftrag an Fable `steigung-150-31/auftrag-fable-rangschranke.md`, parallel Empirie an echten Verfahren durch Antigravity (`steigung-150-31/auftrag-antigravity-empirie-rangschranke.md`). Beide liegen vor (PR #610, #611, Lesenotiz `quadratisch/pruefung-rangschranke-empirie-fable.md`): (9) nicht hergeleitet; keine Verletzung in 163 Verfahren, aber alle mit t_λ > 0 liegen über 19m/3, wo (9) ohnehin gilt; neu k₂ ≡ 0, Längenschranke 19m/3, LP-Landkarte. Kein Verfahren mit H_λ ≠ 0 unterhalb 19m/3 bekannt. Auftrag an Antigravity `steigung-150-31/auftrag-antigravity-kurzverfahren-tlambda.md`: Verfahren mit t_λ > 0 und kleinem Abstand zu (9), vorrangig im reinen d-Stratum; liegt vor (PR #622, Lesenotiz `quadratisch/pruefung-antigravity-kurzverfahren-tlambda.md`): keine Verletzung in 490 Verfahren, S₉ bei t_λ ≥ 1 bis 26, aber weiter alle über 19m/3; reines d-Stratum mit H_λ ≠ 0 nur in Charakteristik 2 (dort Fables Testfall realisiert, t_λ = 0); Split-Vererbungslemma nicht gegengelesen. **Palomar, Entscheidung von Justus (07.12.2026):** Bündel aus Yang + 1 ab m = 12 und bester Steigung (1647/340) in einem Eintrag; m = 9 bis 11 später als eigene Einträge; ⟨4,2,m⟩ o. ä. erst perspektivisch. Vorarbeit `erkundung/stufe14-vorbereitung.md`, Lean-Auftrag Bündelsatz `steigung-150-31/auftrag-lean-paket-19-buendel.md`, Ergebnis liegt vor (PR #620, Lesenotiz `steigung-150-31/quadratisch/pruefung-paket-19.md`: Aussagen und Fallunterscheidung nachgesehen, die 17 Kettendateien blobgleich mit `stufe13`); Aussagen-Abgleich durch ChatGPT liegt vor (`steigung-150-31/quadratisch/chatgpt-abgleich-paket-19.md`, Lesenotiz `pruefung-chatgpt-abgleich-paket-19.md`): alle fünf Kontrollpunkte stimmen überein; Protokolltext zu Stufe 14 schreibt ein eigenes Chatfenster nach Ende von Stufe 13. **Vorgemerkt:** Zenodo-Manuskripte nicht an Palomar-Einträge koppeln; ein Artikel ggf. viel später gebündelt (Entscheidung von Justus, 08.12.2026). Palomar-Einträge müssen für sich stehen. Restfälle: ChatGPT zu A₁₀ bei 2 ≠ 0 liegt vor (`char2-allgemein/chatgpt-a10-ungerade.md`): Reduktion auf u_Ω ∈ {8, 9}, Spektralbudget, Chartproblem; Fable-Gegenlesung trägt (PR #585), Pilot-Chart mit 54 Koordinaten; ChatGPT: Pilot-Chart leer (`char2-allgemein/chatgpt-a10-pilot.md`), Fable trägt den Piloten (PR #604); Überdeckung: 10⁵ bis 10⁶ Zahlentypen, nur über ein einheitliches Argument machbar; ChatGPT zum Kern liegt vor (`char2-allgemein/chatgpt-a10-dreipunkt-kern.md`): Kernmodell K(n) ohne Zusatz für n = 11 bis 14 nicht leer (je ein Blatt), Relationsfilter Z7 schließt die vier Blätter wieder aus; Lemma D: höchstens eine Doppelgerade; drei Teilfälle n = 13 am Zeitlimit; Skripte nachgerechnet, Gegenlesung durch eine andere Modellfamilie steht aus. ChatGPT mit Z7 liegt vor (`char2-allgemein/chatgpt-a10-z7-kern.md`, Lesenotiz `pruefung-chatgpt-a10-z7-kern.md`): reguläre Dreipunkt-Familie ohne P_*-Rohgeraden leer (K(n)+Z7 für n = 11–14, K₀ = 0 per Quotientenzählung, n = 13-Doppelfälle leer), Programme nachgerechnet; Opus-Gegenlesung liegt vor (PR #626, Lesenotiz `char2-allgemein/claude/pruefung-opus-gegenlesung-a10-z7.md`): alle sieben Kontrollpunkte tragen, T4 mit Korrektur der Begründung; Ausschluss für n = 11–14 hängt an T5 (AF (26)), n = 13-Doppelfälle an K4; n = 10 und die P_*-Sonderfälle nicht gegengelesen. Frühere Aufträge: ChatGPT `char2-allgemein/auftrag-chatgpt-a10-z7-kern.md` (K(n) mit Z7 vollständig, samt freiwilliger h-Gleichheiten, offene n = 13-Fälle), Opus-Gegenlesung liegt vor (PR #615, Lesenotiz `char2-allgemein/claude/pruefung-opus-gegenlesung-a10-kern.md`): Z7, Lemma D, Z6, dim K₀ ≤ 1 und Modelltreue tragen; Peeling trägt mit Korrektur (Schwelle höchstens zwei aktive Stellen; ohne feste Klassen nur über alle Ergänzungen oder klassenfrei); die vier Blätter fallen für jede Ergänzung weg; Nachtrag dazu im ChatGPT-Auftrag; Astra erst als zweiter Versuch. m = 16 über jedem Körper in Lean (PR #588, `lower_bound_yang_plus_one_sixteen_any`); Aussagen-Abgleich durch Antigravity stimmt überein (PR #594). Parallel: ChatGPT-Definitionsabgleich zu 402/83 (`steigung-150-31/auftrag-chatgpt-definitionen-402-83.md`), Fable-Querschnitt m = 9 bis 11 (`char2-allgemein/claude/auftrag-fable-querschnitt-9-11.md`). Zurück: ChatGPTs Gegenlesung zu Fables A₉-Text (PR #558).
- **Steigung:** 402/83 über jedem Körper ist in Lean ohne `sorry` (Paket 17, PR #559, Lesenotiz `steigung-150-31/quadratisch/pruefung-paket-17.md`). Kandidat für Stufe 13. Abgleich der Lean-Aussagen gegen die Prosa durch ChatGPT liegt vor (`steigung-150-31/quadratisch/chatgpt-abgleich-paket-17.md`), ebenso der Definitionsabgleich (`chatgpt-definitionen-402-83.md`): übereinstimmend, zwei unschädliche Abweichungen. Antigravity zur Rangschranke (9): kein Abschluss (PR #555).
- **A₉ bei u_Ω = 7:** ChatGPT (ρ = 1, 2), Astra (ρ = 3, PR #548) und Fable (Console, `char2-allgemein/claude/fable-a9-interpolation.md`) ohne Abschluss. Neu von Fable: Sätze A bis C für alle ρ zugleich, darunter Σ_β δ_β ≥ 11. Lesenotizen `pruefung-a9-rho.md` und `claude/pruefung-fable-a9-interpolation.md`. Nächster sinnvoller Schritt: Gegenlesung von Fables Satz C durch ChatGPT oder Antigravity und die dort vorgeschlagenen endlichen Rechnungen. Gegenlesung von Fables Text durch ChatGPT beauftragt (`char2-allgemein/claude/auftrag-chatgpt-gegenlesung-fable-a9.md`). Neu (08.12.2026): `claude/chatgpt-a9-saettigung.md`. Für das Profil 10 × (1,3) + 1 × (1,4) ist der skalare Υ-Fall ausgeschlossen, offen bleiben mindestens zwei nichtkommutierende Zweierblöcke. Vor einem Folgeauftrag eine Gegenlesung außerhalb von ChatGPT. Opus-Gegenlesung (PR #701): Sättigungstext trägt in allen sieben Punkten. ChatGPT Typ III (`claude/chatgpt-a9-typ3.md`): ρ = 1 und ρ = 2 im Profil ausgeschlossen. Fehlend ist dim C₄ ≥ 7. Opus-Gegenlesung dazu liegt vor (PR #707, Lesenotiz `claude/pruefung-opus-gegenlesung-a9-typ3.md`, Skript vom Chat neu gerechnet, gleich): trägt, Korrektur an (T13); C₄ hängt nur von der Blockzerlegung ab; Vorschlag, den fehlenden Satz rein geometrisch zu fassen und rechnend zu prüfen. Folgeauftrag an Claude Code: Gegenbeispielsuche zu dim C₄ ≥ 7 für zulässige Blocksysteme (`claude/auftrag-claudecode-c4-blocksysteme.md`). Liegt vor (PR #712, Lesenotiz `claude/pruefung-claudecode-c4-blocksysteme.md`, Skript vom Chat neu gerechnet, gleich): Gegenbeispiel über GF(4) mit dim C₄ = 6, nicht zu zehn Ω-Geraden ergänzbar; mit vollen Geradendaten ist die geometrische Fassung gleich dem Ziel selbst. Route über C₄ trägt nicht; ob sie als Versuch abgelegt wird, entscheidet Justus. Als Versuch abgelegt (`versuche/V-C4-a9-koeffizientenspann.md`, Empfehlung `claude/chatgpt-c4-ablage.md`); dort auch die Berichtigung, dass dim C₄ ≤ 6 bei mehreren defekten Geraden erst mit L8 folgt. Neuer Zugang: Machbarkeitsprobe für ein Gröbner-Zertifikat über GF(2) durch Claude Code (`claude/auftrag-claudecode-a9-groebner.md`). Liegt vor (PR #745, Lesenotiz `claude/pruefung-claudecode-a9-groebner.md`): kein Zertifikat; der direkte Weg ist zu groß, rechenbar erst nach Elimination der Operatoren; Teilergebnis nur für B*. Gröbner später nur auf kleinen, schon reduzierten Teilsystemen. Abgelehnt ohne Auftrag (08.12.2026): Block-Toeplitz-Ränge der Rückkehrmatrix modulo z², z³ als Filter – M(x) und Dmat sind an jedem Eigenwert halbeinfach (Basis aus 34 Y-Paaren; (A3)), die höheren Ränge folgen also aus m_β und δ_β; ungeprüft nur π₀M(x). Forschungsanalyse von ChatGPT zu m = 9 bis 11 abgelegt (`erkundung/chatgpt-forschungsanalyse-m9-11.md`, Lesenotiz daneben); daraus Auftrag A9-S an ChatGPT (`claude/auftrag-chatgpt-a9-profile.md`) – liegt vor (`claude/chatgpt-a9-profile.md`, Lesenotiz daneben, Aufzählung nachgerechnet): 83 von 195 Profilen bleiben, das bearbeitete ist eins davon; nur vier haben ausschließlich gesättigte Klassen mit δ = 1. Hebel: Klassenlemmata (Einzelklasse, Korang zwei). Gegenlesung liegt vor (PR #742, Lesenotiz `claude/pruefung-opus-gegenlesung-a9-profile.md`): alle fünf Punkte tragen; Klasse (4,12) erzwingt ρ ≤ 2. Lemma zu gesättigten Klassen mit δ ≥ 2, erster Teil δ = 4 (31 von 83 Profilen) an ChatGPT: `claude/auftrag-chatgpt-a9-korang-vier.md` – liegt vor (`claude/chatgpt-a9-korang-vier.md`, Lesenotiz daneben): (4,12) bei ρ = 1, 2 ausgeschlossen über Lokalisierung (KV7)/(KV8) und Bildkapazität 10 ≤ 9; Opus-Gegenlesung liegt vor (PR #748, Lesenotiz `claude/pruefung-opus-gegenlesung-a9-korang-vier.md`): alle fünf Punkte tragen; das Argument hängt allein an K_β ⊆ E_β. Unter den übernommenen Eingängen bleiben 52 von 83 Profilen. Nächster Teil: Korang drei (35 der 52 Profile) an ChatGPT, `claude/auftrag-chatgpt-a9-korang-drei.md`; die Kapazitätsrechnung allein reicht dort nicht (Bildrang 8), Hebel Lokalisierung modulo Q_β und Kopplung über mehrere Klassen. Liegt vor (`claude/chatgpt-a9-korang-drei.md`, Lesenotiz daneben): kein Ausschluss; Lokalisierung nur in der schwächeren Form (KD4); neue ungeprüfte Bedingungen (KD11) und (KD14); kleinster nächster Schritt (3,10) mit e_β = 0 (10 der 52 Profile). Beauftragt an ChatGPT: `claude/auftrag-chatgpt-a9-schlupftraeger.md` (Ausschluss oder explizites Polynomsystem für eine spätere Gröbner-Prüfung). Liegt vor (`claude/chatgpt-a9-schlupftraeger.md`, Lesenotiz daneben): kein Ausschluss; Alternative (ST5), Einerblock-Ziele (ST8); Polynomsystem S1 bis S17 mit etwa 278 Variablen, direkt zu groß, höchstens Fall b₂ = 3 rechenbar. Die Fallarbeit verzweigt weiter. Justus (08.12.2026): nicht pausieren. Opus-Gegenlesung der Werkzeuge liegt vor (PR #759, Lesenotiz `claude/pruefung-opus-gegenlesung-a9-kd-st.md`): alle sechs Punkte tragen. Fable-Batch zum einheitlichen Hebel für Korang 2 und 3 abgeschickt (`claude/auftrag-fable-a9-einheitlicher-hebel.md`, `claude:msgbatch_01PYxYZyA1ze5awsuEFeq5vb`, Stand `4da887e`, abholbar bis 06.01.2027); abholen mit `batch_job`, liegt vor (`claude/fable-a9-einheitlicher-hebel.md`, Lesenotiz daneben, ~1,66 US-$): kein einheitlicher Ausschluss, Klassenabrechnung ist die Gradidentität 23 = 23; Profil-für-Profil-Arbeit nicht fortsetzen. Neue Werkzeuge (FL), (GA), (DET); Kandidat (F12-pol), die Ω-Paarrelationen als Polynomidentität in x. Nebenbefund: Klasse (1,3) erzwingt r ≤ 7 nichtdefekte reguläre Geraden (außer Fano). Gegenlesung durch ChatGPT liegt vor (`claude/chatgpt-gegenlesung-fable-a9-hebel.md`, Lesenotiz daneben): (FL), (F12-pol), (FK) tragen; (DET) nur mit Basisannahme; Fano-Fall nicht durch Unisolvenz ausgeschlossen; (1,3) ⇒ r ≤ 7 außer Fano trägt. Nächste Fragen: Paarrelation mit Träger in Λ? (FL) auf defekten Geraden bei ρ ≤ 2? ChatGPT dazu liegt vor (`claude/chatgpt-a9-f12-pol.md`, Lesenotiz daneben): bei ρ ≤ 2 r ≤ 7 und Λ-Paare unabhängig (FP9); (FL)-Gegenstücke FP13/FP14; fehlend Mischrelations-Ranglemma für (FP18). Gegenlesung von FP3 bis FP8 durch ein Nicht-ChatGPT-Modell steht aus. Gebündelte Opus-Gegenlesung von (KD6), (KD9), (KD11), (KD14) erst, wenn darauf aufgebaut wird. Überträgt sich nicht direkt auf δ = 2, 3 (dort kein K_β ⊆ E_β); parallel Literaturfrage an Gemini Deep Research (`literatur/auftrag-gemini-deep-research-korang-zwei.md`). A-TRANSFER (Gegenlesung des Spektralbudgets durch ein Nicht-ChatGPT-Modell) nach A9-S; A9-Q überholt; A11-SAT, BC-G, A10-Z zurückgestellt.
- **Laufend am 09.12.2026, 01:00 Uhr (neuester Stand zuerst):**
  - Opus-Gegenlesung von (B2): `steigung-fuenf/auftrag-opus-gegenlesung-rang-zwei-spalten.md`.
  - Opus-Gegenlesung von RE1 bis RE9 (A₉, ρ = 3): `char2-allgemein/claude/auftrag-opus-gegenlesung-a9-rho3.md`.
  - Steigung 5: Ideensuche im neuen Chat über Fable, Astra und Sol (Fable als Rückfall; jede bezahlte Anfrage einzeln freigeben).
  - Einreichung bei Palomar läuft in einem eigenen Chatfenster; dieser Begleitchat fasst sie nicht an.
- **Stufe 15 ist beendet (08.12.2026):** B-042 (63/13 über jedem Körper) nach 5.1 geprüft, auf `stufe15` bei `f7252d9`; Schlusseintrag PR #763 auf `main`. Offen bei Justus: Merge von `stufe15` nach `main`, öffentliche Nennung, Einreichung bei Palomar (eigenes Chatfenster).
- **Stufe 15, Vorgeschichte:** Bestandsaufnahme durch Opus (PR #704, `opus-kette-63-13.md`). Für 2 ≠ 0 lässt sich 63/13 aus vorhandenem Lean zusammensetzen, für 2 = 0 fehlt die RET-Kette (vier bis sechs Lean-Aufträge). Lean-Paket 20 liegt vor (PR #711, Lesenotiz `steigung-150-31/lean/pruefung-paket-20.md`); für 2 = 0 fehlt nur noch die Schranke für dim 𝒟′. Aufträge: Lean-Paket 21 (Probe B, `steigung-150-31/auftrag-lean-paket-21-konstante-eingaben.md`) und ChatGPT-Gegenlesung des Bauplans §1, §2 (`char2-allgemein/auftrag-chatgpt-gegenlesung-bauplan.md`); liegt vor (`char2-allgemein/chatgpt-gegenlesung-bauplan.md`, Lesenotiz `pruefung-chatgpt-gegenlesung-bauplan.md`): beide Vereinfachungen tragen. Lean-Paket 21 liegt vor (PR #716, Lesenotiz `steigung-150-31/lean/pruefung-paket-21.md`): Probe bestanden. Auftrag für Paket C: `steigung-150-31/auftrag-lean-paket-22-quotient.md`. Paket 22 liegt vor (PR #718, Lesenotiz `steigung-150-31/lean/pruefung-paket-22.md`): KJ bewiesen, H2 ohne Annahme. Auftrag für Paket D: `steigung-150-31/auftrag-lean-paket-23-rueckkehr.md`, zuerst Abstimmung von v und q_Y mit dem Zertifikat. Paket 23 liegt vor (PR #720, Lesenotiz `steigung-150-31/lean/pruefung-paket-23.md`): Abstimmung ohne Lücke, RET0 und `ret0_v`. Auftrag für Paket E: `steigung-150-31/auftrag-lean-paket-24-endsatz.md`. Paket 24 liegt vor (PR #722, Lesenotiz `steigung-150-31/lean/pruefung-paket-24.md`): Endsätze 63/13 über jedem Körper, ohne offene Annahme, lokal gebaut. Nächster Schritt: Protokollentwurf für Stufe 15. Bauplan für die Pakete B bis E: `char2-allgemein/bauplan-rueckkehrkette.md`; Reihenfolge nach Absprache mit Justus vom 08.12.2026: erst Paket 20, dann B als Probe. Die Aufträge für B bis E sind noch zu schreiben.
- **Paket 16** (PR #531): Hauptsatz für 2 ≠ 0 ohne `sorry`. In Charakteristik 2 fehlen in Lean nur noch w = 0 bei B = 3 und der Y-Linien-Zweig ν = 1; dort ist auch die Prosa nicht in sich geschlossen. ChatGPTs Kappen aus `chatgpt-gegenlesung-r43.md` §2–§3 könnten für w = 0 helfen. Lesenotizen `pruefung-paket-16-zusammenbau.md`, `pruefung-paket-16-char2.md`, `pruefung-paket-16-char2-rest.md`. Gegenlesung der Lean-Aussagen nur durch ein Nicht-Claude-Modell.
- **Gegenlesung durch Claude Code** zu B₁₀/B₁₁ und A₉ bei u_Ω = 7 liegt als PR #544 vor, Lesenotiz `char2-allgemein/pruefung-gegenlesung-b10-a9.md`. Kleine Korrekturen an beiden ChatGPT-Texten stehen dort. Antigravity bleibt für Texte von Fable und Claude Code.
- **Fable über die Bridge:** Der erste Lauf (`claude:msgbatch_01EJ8XTz33GXmkknkf2wMEYZ`, Auftrag `char2-allgemein/auftrag-fable-a9-rho3.md`, `ref` `claude/a9-paket16-auftraege` bei `177b93a`) hat alle 128.000 Tokens zum Denken verbraucht und keinen Text geliefert (rund 2,85 US-$). Im Bridge-Projekt wird eine Fortsetzung `continue_from` über die Batch-ID geplant; das Ergebnis ist bis etwa 04.01.2027 abrufbar. Ein neuer Lauf nur nach Freigabe durch Justus. Fables Antwort braucht eine Gegenlesung durch ein Nicht-Claude-Modell.
- **Offener Punkt aus PR #539:** der fehlende Satz zur reduziblen Kubik in `openrouter/astra-a-familie.md`.
- **Vorschlag an Justus:** Stufe 13 „Übernahme der Erkundungspakete 12 bis 15“ (Prüfung nach Abschnitt 5) und ein Abschnitt zur Erkundung im Protokoll. Ein Entwurf für Protokoll 0.15 kommt vom Begleitchat; beschließen kann nur Justus.
- **Steigung 5, eigener Strang (Vorschlag von ChatGPT Dot, 08.12.2026, kein Auftrag):** drei Wege mit der nötigen Reichweite: Rang-2-Blöcke und Ergänzung gemeinsam (r = 6m + Δ_A − ℓ; zu zeigen: jeder Rang-2-Term kostet bis auf o(m) eine Einheit Δ_A), Bilanz der Substitutionskette über alle Stufen, Verkleinern eines kleinsten Gegenverfahrens. Vorbehalt des Begleitchats: Der vorgeschlagene erste Test ist der Projektortest aus `versuche/V-C1-kompression-zusammenlegen.md` (B) und dort leer (lineare Tests sehen nur die Summenräume); der Biorthogonalitätsfilter ist gelaufen (F₅-Kern ausgeschlossen, HK5 besteht). Der dritte Weg ist V-C1 (A). Nächster sinnvoller Schritt wäre ein mit m skalierender Satz, keine weitere Kleinprüfung. Fable dazu liegt vor (`steigung-fuenf/claude/fable-rang-zwei-kosten.md`, Lesenotiz daneben, ~2,61 US-$): Kandidat Konik-Rahmen-Satz K₀ (Δ_A = 0 ⇒ ℓ ≤ m), Bedingung (KR); Hindernis: exakter Blockkern m = 24, ℓ = 25 über F₂, also folgt aus den Blockgleichungen allein keine Kappe. Schärfster Test: Trägt dieser Kern einen Konik-Rahmen (dann Länge 119 < 120 über F₂)? Gegenlesung durch ChatGPT liegt vor (`steigung-fuenf/chatgpt-gegenlesung-fable-rang-zwei.md`): alle fünf Punkte tragen. Rechnung von Claude Code liegt vor (PR #768, Lesenotiz `steigung-fuenf/pruefung-claudecode-kern-24.md`): Kern über F₂ gebaut; über F₂ kein Rahmen (Kleinkörpereffekt, auch Sechserkerne scheitern); **über F₄ offen** – trüge er dort einen Rahmen, wäre das ein Verfahren der Länge 119 < 120 für ⟨3,2,24⟩ über F₄.
- **⟨4,2,m⟩, für später:** Notiz `erkundung/chatgpt-transfer-32m-auf-425.md` (08.12.2026, ungeprüft): Werkzeuge aus ⟨3,2,m⟩ schließen bei ⟨4,2,5⟩ einen Teilzweig von Fall 5‑6; für Fall 5‑7 fehlt eine Brent-Identität. Alte Restfälle: `erkundung/s10-06-n4-laenge-6m1.md`.
- **LOG.md** hat rund 2900 Zeilen; Archivierung der Stufen 7 bis 12 nach Regel 8 nur auf Anweisung von Justus.
