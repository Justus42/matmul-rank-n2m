Außerhalb der Stufen, ungeprüft, kein Status.

# Bestandsaufnahme der Werkzeuge für m = 9 bis 11

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, fixierter Commit [`91ffe0e6ea05936375635a04e108c8150adaa1ff`](https://github.com/Justus42/matmul-rank-n2m/commit/91ffe0e6ea05936375635a04e108c8150adaa1ff) (Merge PR #833). Auftrag: `erkundung/auftrag-bestandsaufnahme-werkzeuge-chatgpt.md`.

**offen** — Die Tabelle ist eine priorisierte Transferliste, keine neue Prüfung der Lemmata und kein Ausschluss eines Restprofils. „Nicht angewandt“ bedeutet hier: keine entsprechende Anwendung auf den bezeichneten Restzweig in den gesichteten Ergebnisabschnitten und Wegweisern gefunden; angesichts der Lesebegrenzung ist das keine repo-weite Negativbescheinigung. Die Teilzweige sind bewusst enger als die Zielliste gewählt: Eine ausdrücklich genannte Zusatzvoraussetzung muss im Zielzweig gelten, bevor das Werkzeug eingesetzt wird. Wo ein alter Ansatz dieselbe Ungleichung bereits benutzt, wird nur seine bislang nicht dokumentierte strukturelle Verstärkung vorgeschlagen, nicht die Ungleichung nochmals.

## Kandidaten nach erwartetem Nutzen

Pfade in der Tabelle relativ zu `erkundung/`. SC/FE bezeichnet durchgehend den gemeinsamen bewegten Rahmen der Quellen; Symbole sind in der jeweiligen Fundstelle definiert. Insbesondere sind die verschiedenen Größen mit Namen \(D\), \(\mathscr D\), \(C\), \(\rho\), \(\tau\) und \(t\) nicht ohne Definitionsabgleich identisch zu setzen.

| Rang | Werkzeug | Fundstelle | Voraussetzungen | Prüfstand | Ziel | Erster prüfbarer Schritt |
|---:|---|---|---|---|---|---|
| 1 | **Gewichteter gemeinsamer Lift GK7/GK8:** Bei k aktiven einfachen Ω-Dreierblöcken ist der gemeinsame gewichtete Lift auf die externe direkte Summe der festen linken Ebenen surjektiv; \(\sum_y\dim O_y\ge\sum_y\operatorname{rk}\Phi_y\ge2k\). Das ist ein Preis in tatsächlichen Y-Überlappungsdimensionen, nicht in der Zahl der Y-Punkte. | `steigung-150-31/quadratisch/chatgpt-globale-kopplung.md`, §0, §3.2 (GK7/GK8), zusammen mit §2.2 (GK1/GK2). | Charakteristikfrei; SC/FE und volle Brent-Ausgabeidentitäten; \(g=d_Y=0\); aktive Blöcke mit \(\delta_B=1\), genau drei Summanden auf verschiedenen Ω-Fasern. Die Blockaktivität meint den projizierten gerichteten Fehler, nicht bloß \(H_\lambda\ne0\). | Prosa von ChatGPT, in der Fundstelle kein unabhängiger Nachweis für GK7/GK8 ausgewiesen; lokale Vorarbeiten IT3/IT4/T7 laut Übergabe von Opus gegengelesen. | **B₁₀, B₁₁** (Char. 2), insbesondere die offenen Schichten mit \(u>0\), und **E₁₁** (beide Charakteristiken), jeweils nur bei einem aktiven einfachen Dreierblock im reinen d-Stratum. | Prüfe im vorhandenen Restzweig, ob der betreffende Ausnahmeblock einfach und aktiv ist, und stelle dann die dort vorhandenen Y-Überlappungsräume dem bereits formulierten GK8-Budget gegenüber. |
| 2 | **Duale Rohspann-/Lokalisierungsregel BL4/BL5:** Eine duale Blockform kann bei \(d_Y=0\) so fortgesetzt werden, dass ihre Y-Komponenten nur im projektiven Spann ihres Ω-Trägers liegen; der konstante Rohspann auf dem Träger jeder Form \(l\in\mathcal Q^\perp\) ist exakt \(V_l\otimes F_0^2\). Insbesondere ist der projektive linke Spann konstant. | `steigung-150-31/quadratisch/chatgpt-rangschranke-bloecke.md`, §0, §§2.1–2.2 (BL4/BL5). | SC/FE, volle Brent-Ausgaben, konstante Rohkoordinaten; beide Charakteristiken; BL5 ohne Einschränkung an g oder d; BL4 zusätzlich \(d_Y=0\). Für die eigentliche Blockanwendung muss der Quotient eine nichtnullte duale Form besitzen. | Prosa von ChatGPT; IT3 als Vorgänger in der Übergabe mit Opus-Gegenlesung, die volle BL5-Verstärkung dort nicht als selbständig gegengelesen oder Lean-formalisiert ausgewiesen. | **C₁₁** (Char. 2), besonders weil \(g=1\) hier kein Hindernis für BL4/BL5 ist; ferner die noch offenen B₁₀/B₁₁/E₁₁-Zweige mit nichttrivialem Ω-Quotienten. | Wähle eine nichtnullte duale Form eines Ω-Quotienten im C₁₁-Rest und prüfe, ob ihr zulässiger Rohträger den von BL5 verlangten vollen Rechteckspann aufbringen kann, bei \(d_Y=0\) unter der zusätzlichen BL4-Trägerbeschränkung. |
| 3 | **Exakte gemeinsame Fehlerkarte GK5/GK6:** Der projizierte zweite Fehler ist die Summe eines Ω-Kernanteils und derselben Y-Liftkarten \(\Phi_{y,B}\) für alle Blöcke; \(t_\lambda\le r_U+\min(\nu_\lambda^Y,\operatorname{rk}\Phi,\eta)\), mit \(r_U\) als tatsächlichem Quotientenrang und \(\eta=\sum_y\dim O_y\). GK2 identifiziert zudem das Urbild der Y-Überlappungsbedingung unter der Ausgabekarte. | `steigung-150-31/quadratisch/chatgpt-globale-kopplung.md`, §2.2 (GK2), §3.1 (GK5/GK6). | Charakteristikfrei; SC/FE/Brent; \(d_Y=0\); g beliebig; Domäne \(H_\lambda\) und tatsächliche Y-Projektion der ersten Fehler; eine gemeinsame Sektion für sämtliche Blöcke. Der Ω-Kernanteil darf im allgemeinen Block nicht weggelassen werden. | Prosa von ChatGPT; keine unabhängige Gegenlesung dieser Formeln in den gelesenen Wegweisern ausgewiesen. | **B₁₀, B₁₁, C₁₁** (Char. 2), **E₁₁** (beide Charakteristiken), in den Restzweigen mit \(d_Y=0\), insbesondere bei nicht einfachen Blöcken oder nicht voller Sättigung. | Identifiziere die in Restprofile §3 nur global budgetierten Y-Fehler mit ihren einzelnen \(O_y\)-Komponenten und prüfe, ob die gemeinsame GK5-Liftkarte samt Ω-Anteil den im Restzweig geforderten projizierten Fehlerrang tatsächlich tragen kann. |
| 4 | **κ-Injektivität modulo J (KJ):** \(H\to F^r/J,\ h\mapsto[\kappa(h)]\) ist injektiv, nicht nur die Abbildung \(\kappa|_H\) selbst; der Beleg benutzt Brent und die Θ-Trennung. | `char2-allgemein/chatgpt-diagonalkern-2.md`, §2.2 (KJ); `char2-allgemein/bauplan-rueckkehrkette.md`, §2. | Charakteristikfrei; SC/FE, Brent, \(H\subset J\) mit \(a_iH\subset J\), \(a_iJ\subset K'\), die Θ-Trennung und die in RET definierte \(\kappa=\pi-b_0\operatorname{id}\) auf J. Keine Annahme eines nichtnullten Diagonalkerns. | ChatGPT-Prosa; KJ laut Übergabe in Lean-Paket 22 (PR #718) umgesetzt, Bauplan-Gegenlesung durch ChatGPT; Lean-Satzkörper hier nicht geöffnet. | **A₁₀, A₁₁**, in beiden Charakteristiken, in der gemeinsamen AF-Präsentation mit Ergänzungskoordinaten; auch als Kontrolle eines vermeintlichen kleinen Rückkehrraums in den positiven Resten. | Stelle in AF §2–§3 die Abbildung \(\kappa|_H\) in den vorhandenen Präsentations-/Liftkoordinaten modulo dem gesamten J einschließlich der Ergänzung dar und prüfe, ob der Restchart die KJ-Injektivität bereits erzwingt oder einen zusätzlichen Filter benötigt. |
| 5 | **Hasse-stabiler zweiter Fehlerraum und Rückkehrkappe:** Für den fehlerfreien Eingaberaum \(E_0\) ist der rohe zweite Fehlerraum \(\mathcal M\) ableitungsstabil; der Rückkehranteil \(r_H=\dim(\mathcal M\cap H)\) erfüllt \(r_H\le2\alpha\) (H2) und \(r_H\le L-n\); die Konkurrenz im gleichen quadratischen Auswertungsraum wird durch RET-c zusammengefasst. | `char2-allgemein/chatgpt-diagonalkern-2.md`, §0, §§2.1–2.3 (KJ, H2), §§3.1–3.3 (RET-c). | Charakteristik 2; bewegter Rahmen, vollständiger Dreieckszeuge, E₀ als gemeinsamer Kern der ersten Fehler in E, konstanter Eingaberaum; \(\alpha=\dim E_0-\dim(E_0\cap V_0)\). Bei nichtnulltem zweiten Fehler muss dessen Zugehörigkeit zur RET-Domäne nachgesehen werden. | ChatGPT-Prosa; RET-Kette von Opus gegengelesen bzw. nach Übergabe in Lean-Paketen 20–24, H2 in Paket 22 und RET0/RET-v in Paket 23; die tatsächlichen Lean-Aussagen nicht selbst eingesehen. | **E₁₁** in Char. 2, insbesondere niedriger quadratischer Rang und nichtnullter zweiter Fehler; nachrangig B₁₀/B₁₁ bei einem echten RET-Rückkehranteil. | Prüfe an den verbleibenden E₁₁-Gram-Zweigen, ob ein als zweiter Fehler geführter Raum tatsächlich aus \(\mathscr D_0\subset E_0^3\) stammt, und setze erst dann die Rückkehrkappen auf diesen Raum an, statt den schon verwendeten bloßen Diagonalkernrang erneut zu filtern. |

**Abgrenzung der Kandidaten (offen):** GK1 allein ist kein neuer Kandidat gegenüber Restprofile §3: Die alte globale Paarraumbuchhaltung kennt bereits \(\ell_0\). Neu für die hier bezeichnete Anwendung sind die faserweisen Karten, deren gemeinsame Ausgabekopplung und der gewichtete Liftrang. KJ kann in der exakten AF-Präsentation schon implizit enthalten sein; Rang 4 ist deshalb ein Kontrollkandidat, kein zugesicherter zusätzlicher Filter. Bei Rang 5 ist insbesondere kein Nutzen der gröberen skalaren RET-v-Zeile für die kleinen Restprofile zugesichert.

**Nicht aufgenommen (offen):**

- Die im Auftrag schon genannten Transfers (Außenkapazität und Spektralbudget) werden nicht nochmals als Funde gezählt. K1/K2 des Fable-Querschnitts und N0/N1 der Viererschicht wurden bereits an den kleinen Restprofilen getestet; bloßes Wiederholen dieser Filter ist kein neuer Transfer. Auch das Annullatorverbot, die Ratio-Sättigung für Δ_A=2 und die Z7-Kernprüfung der regulären A₁₀-Dreipunkt-Familie sind bereits angewandt.
- Für **A₉, ρ=3, r≤6** ist nach der gesichteten Basis kein zusätzlicher hinreichend sauberer Transfer gefunden: ZA §2 nennt die verfügbaren Überträge einschließlich der Bedingungen für Defekt-Einheitsrelation und GS1–GS6 ausdrücklich; LR10 ist bereits Eingang. Korang-vier-Lokalisierung und gemeinsame Defektwurzel haben in diesem Rang nicht die erforderlichen Voraussetzungen; die älteren Korang-drei-Bedingungen wurden bereits im A₉-Strang untersucht. Z7 aus A₁₀ beruht auf einer anderen Relationspräsentation und wird nicht ohne Nachweis auf A₉ übertragen.
- Für **K₀, kleinste Inzidenzbasis** ist kein weiterer anwendbarer Satz mit einer termweisen oberen Kappe gefunden: Paarzerlegung und Doppeletikett sind in der Inzidenzarbeit §1.5 bereits ausdrücklich berücksichtigt und sind unter den dortigen Basiswechseln invariant, die einzelnen Inzidenzträger dagegen nicht. Der Same-Anchor-Satz der Ergänzungsarbeit §4.4 setzt Δ_A=1 voraus; er ist kein Werkzeug für die gefragte Δ_A=0-Schicht. Der Netzkorang ist als allgemeines Werkzeug durch den dokumentierten Gegenkern ausgeschlossen. Die Daten zur kleinsten Gruppenbasis sind keine universelle obere Kappe.

## Priorität der drei besten Kandidaten

**offen** — Rang 1 hat die beste Aussicht auf einen scharfen neuen lokalen Ausschluss, weil GK8 den aktiven Block an eine knappe reale Y-Ressource bindet; entscheidend ist jedoch, ob der Restzweig tatsächlich einen einfachen aktiven Dreierblock enthält. Rang 2 ist der breiteste geometrische Zugriff und insbesondere für C₁₁ attraktiv, weil BL5 nicht \(g=0\) verlangt. Rang 3 ist die Ausweichroute, wenn die Einfachheitsannahme von Rang 1 scheitert, und ersetzt isolierte Fehlerbudgets durch eine gemeinsame Karte. Ich würde zuerst diese drei Transfers in den bestehenden Restmodellen überprüfen lassen, ohne einen neuen LP-Lauf oder eine neue Profilaufzählung anzusetzen. Keiner der drei Kandidaten wird hier als bereits wirksamer Ausschluss ausgegeben.

## Gelesene Dateien und Lesebegrenzung

**übernommen (Quelle)** — 40 verschiedene Dateien einschließlich Auftrag und Wegweiser; alle Abrufe an dem oben angegebenen Commit. Inhaltlich gesichtet wurden der vollständige Auftrag, das Lagebild, aus der Übergabe die mathematischen Stand- und Ausstehend-Abschnitte, ansonsten Kopf, Ergebnis, Übersichten/Tabellen und bei einschlägigen Kandidaten die ausgewiesenen Lemma-Aussagen. Die Abruftechnik lieferte teilweise ganze Dateien, aus denen die betreffenden Ergebnisabschnitte ausgewählt wurden; dabei waren auch einzelne angrenzende Herleitungsabsätze sichtbar, insbesondere bei den gezielten Rückfragen zu GK, BL und RET. Es wurde keine vollständige Herleitung nachgelesen. Die folgende Liste zählt auch Dateien mit abgeschnittenen Auszügen und reine Ausschluss-/Abgrenzungsquellen mit, statt nur die positiven Funde zu zählen.

Pfade relativ zur Repo-Wurzel:

1. `erkundung/auftrag-bestandsaufnahme-werkzeuge-chatgpt.md`
2. `erkundung/lage-n2m.md`
3. `erkundung/begleitchat-uebergabe.md`
4. `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md`
5. `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`
6. `erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md`
7. `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md`
8. `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md`
9. `erkundung/steigung-fuenf/pruefung-claudecode-gruppenkosten.md`
10. `erkundung/steigung-fuenf/chatgpt-inzidenzlemma.md`
11. `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`
12. `erkundung/char2-allgemein/chatgpt-a10-ungerade.md`
13. `erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md`
14. `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`
15. `erkundung/char2-allgemein/chatgpt-a10-z7-kern.md`
16. `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md`
17. `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`
18. `erkundung/char2-allgemein/chatgpt-c16-char2-abschluss.md`
19. `erkundung/char2-allgemein/chatgpt-c16-w0-r1.md`
20. `erkundung/char2-allgemein/bauplan-rueckkehrkette.md`
21. `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md`
22. `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md`
23. `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md`
24. `erkundung/char2-allgemein/claude/fable-a9-einheitlicher-hebel.md`
25. `erkundung/steigung-fuenf/claudecode-gruppenkosten.md`
26. `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md`
27. `erkundung/steigung-fuenf/chatgpt-netzkorang.md`
28. `erkundung/steigung-fuenf/chatgpt-zweitmeinung-steigung.md`
29. `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md`
30. `erkundung/steigung-fuenf/openrouter/astra-defekt-b-seite.md`
31. `erkundung/steigung-fuenf/openrouter/sol-kandidaten.md`
32. `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md`
33. `erkundung/steigung-150-31/quadratisch/chatgpt-globale-kopplung.md`
34. `erkundung/steigung-150-31/quadratisch/chatgpt-rangschranke-bloecke.md`
35. `erkundung/steigung-150-31/quadratisch/chatgpt-40-m11-dinv-lesung.md`
36. `erkundung/steigung-150-31/quadratisch/chatgpt-21-m10-bewegter-block-abschluss.md`
37. `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md`
38. `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-kd-st.md`
39. `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md`
40. `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-lambda-rho3.md`

**offen** — Einige Ergebnisabschnitte konnten wegen abgeschnittener Sammelausgaben nur ausschnittsweise gesichtet werden; die entscheidenden Formulierungen für die fünf Kandidaten wurden in denselben Dateien gezielt erneut abgerufen. Verzeichnisbaum nur als Pfadindex verwendet. `LOG.md` und Inhalte unter `pruefvermerke/` nicht geöffnet; keine weiteren Dateien, keine Literaturrecherche, keine mathematische Rechnung, keine Herleitung, kein Lean-Lauf, keine Repo-Änderung. Abbruch an der Lesebegrenzung; keine Auffüllung der Liste auf fünfzehn durch offene Lemma-Erfindungen.
