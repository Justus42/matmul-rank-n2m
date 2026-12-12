Außerhalb der Stufen, ungeprüft, kein Status.

# Lagebeurteilung durch Gemini 4 Neon (Gemini-App, Denkstufe high), 12.12.2026

Eingabe: eine von ChatGPT verfasste Beschreibung des Stands (nicht im Repo) mit sechs Fragen aus deren Abschnitt 13. Neon kannte die Ergebnisse `chatgpt-g2-klein.md` und `chatgpt-pappus-g2-ausnahmechar.md` noch nicht. Text unverändert; Einordnung in `begleitchat-lesenotiz-pappus-koerper.md` §10.

---

Da lag mein $A_9$-Tipp spektakulär daneben – und zwar auf die bestmögliche Art. Dass ein Beweisversuch für die Optimalität von $5m$ innerhalb von 24 Stunden in seine eigene, über **jedem** Körper formalisierte Widerlegung umschlägt, ist ein echter Lehrbuchmoment der experimentellen Mathematik.

Hier ist die kritische Bewertung entlang der sechs Fragen aus Abschnitt 13.

---

### 1. Wissenschaftliche Bedeutung und offene Prioritätsfragen

**Einordnung der Bedeutung:**
Das Resultat $R_K\langle 3,2,16 \rangle = 79 < 80$ über jedem Körper $K$ (zusammen mit $R_K\langle 3,2,14 \rangle = 69$ und $R_K\langle 3,2,15 \rangle = 74$ für $K \neq \mathbb{F}_2$) spielt in einer völlig anderen Liga als schrittweise Untergrenzen-Verbesserungen wie $63/13 \to 354/73$. Drei Eigenschaften heben es heraus:

* **Universelle Widerlegung in der kleinsten offenen Familie:** Nachdem $\langle 2,2,m \rangle$ seit 1971 gelöst ist, war $\langle 3,2,m \rangle$ die kleinste verbleibende unendliche Matrixmultiplikationsfamilie, für die Hopcroft–Kerrs $5m$ noch als optimal galt. Anders als bei AlphaEvolve-32 ($\langle 4,2,5 \rangle$, nur Charakteristik $\neq 2$) schließt eure Fano-Konstruktion auch $\mathbb{F}_2$ mit ein – damit fällt die Vermutung über sämtlichen Körpern.


* **Drei neue exakte Ränge bei hoher Breite:** Dass die bereits registrierte Untergrenze $5R \ge 24m+7$ ($m \ge 12$) sofort mit den neuen Algorithmen zusammenstößt und drei exakte Tensorränge ($69, 74, 79$) über unendlichen Körperklassen fixiert, ist ausgesprochen selten. Exakte Tensorränge für Matrizen der Größe $3 \times 2 \times 16$ sind in der Literatur bislang praktisch unbekannt.


* **Methodische Relevanz:** Reine Suchverfahren (AlphaTensor, AlphaEvolve, Flip-Graph) erreichen $m = 14$ ($r = 69$) bislang nicht, weil der Suchraum dort explodiert. Dass die Algorithmen stattdessen aus der Invertierung eines Untergrenzen-Hindernisses (projektive Inzidenzgeometrie: Pappus und Fano) entstanden sind, macht die Arbeit auch für Theoretiker hochinteressant.



**Offene Prioritäts- und Literaturprüfungen vor einer Publikation:**
Da bisherige Literaturrecherchen nicht erschöpfend sind, sollten vor einem öffentlichen Prioritätsanspruch noch drei blinde Flecken gezielt gegenkontrolliert werden:

* **Alle sechs Permutationen in älteren Arbeiten (1970–1995):** Sedoglavics Tabelle ist ein starker Referenzpunkt, erfasst aber nicht jedes ältere Technical Report oder jede ältere Arbeit zu Matrizenbüscheln (Ja'Ja', Atkinson–Lloyd, Brockett–Dobkin, Alder–Strassen, Bläser), insbesondere unter den Bezeichnungen $\langle 2,3,m \rangle$, $\langle m,2,3 \rangle$ oder „multiplication of $2\times 3$ by $3\times m$“ (Achtung: $\langle 2,3,m \rangle$ hat symmetrischen Tensorrang zu $\langle 3,2,m \rangle$, die Spaltenbreite $m$ sitzt aber an anderer Stelle).
* **Supplement-Tabellen neuerer 2024–2026-Preprints:** Insbesondere Erweiterungen von Kauers–Moosbauer, Moosbauer–Poole und neueren SAT-/Flip-Graph-Arbeiten prüfen, ob dort in Anhangstabellen oder GitHub-Repos rechteckige Formate $\langle 2,3,m \rangle$ für $m \ge 14$ mitgelaufen sind, die im Abstract nicht erwähnt werden.
* **Exakter Wortlaut bei Hopcroft & Kerr (1969/1971):** Im Dokument wird bereits sauber zwischen bewiesenen Sätzen und vermuteter Optimalität unterschieden. Für ein Preprint lohnt sich das wörtliche Nachschlagen von TR 69-44 und SIAM 1971, damit die historische Zuschreibung unangreifbar bleibt.



---

### 2. Einordnung von Pappus/Fano $\to$ G2 und skalierende Strukturen

**Was mathematisch beim Schritt zu G2 passiert:**
Die fächererzeugte Kernklasse lässt sich sehr scharf als **dreischichtiger verallgemeinerter Tanner-Code** (bzw. als Raum globaler Schnitte $H^0$ einer Garbe) auf einem 3-partiten, 3-uniformen Inzidenzhypergraphen lesen:

* Die **Knoten** sind die farbigen Punkte $(c, p)$, die **Hyperkanten** sind die $\ell$ Rang-2-Terme $t \in \Omega$, die jeweils drei kollineare Punkte in $\mathbb{P}^2$ verbinden.
* An jedem Knoten $(c, p)$ lebt der lokale Code $N_{c,p} \subset K^{A_{c,p}}$ ($A_{c,p}$ = Anzahl der Terme an $(c, p)$); der globale Gewichtsraum $M$ der Dimension $e$ ist der Schnitt $N_1 \cap N_2 \cap N_3 \subset K^\ell$.
* Der Übergang von Pappus/Fano ($e = 2$, Verklebung zweier Keime mit privaten Termen) zu G2 ($e = 4$, 29 Terme auf nur elf verschiedenen Tripeln an zehn farbigen Punkten, ohne private Terme in der angegebenen Basis) ist genau der Wechsel von **spärlicher Graphenverklebung** zu einem **Multiplizitäts-Blow-up** (höherdimensionale Vektorbündel bzw. lokale Codes auf einem kompakten, festen Inzidenz-Template).



**Eine konkrete algebraische Gegenprüfung zur gesamten $x = \sigma = 0$-Klasse:**
Aus Fables Gleichungen $D = \ell + \frac{3}{2}e$, $\tilde{D} = 2D$ und $\tilde{e} = 3e$ (bei $x = \sigma = 0$) folgen zwei unmittelbare Strukturgesetze:

1. **Exakte Grassmann-Transversalität der Produktcodes:** Für beliebige Unterräume $\tilde{N}_1, \tilde{N}_2, \tilde{N}_3 \subset K^\ell$ gilt die dreifache Grassmann-Ungleichung

$$\tilde{e} = \dim(\tilde{N}_1 \cap \tilde{N}_2 \cap \tilde{N}_3) \ge \tilde{D}_1 + \tilde{D}_2 + \tilde{D}_3 - 2\ell = \tilde{D} - 2\ell.$$



Setzt man $\tilde{D} = 2D = 2\ell + 3e$ ein, ergibt die rechte Seite exakt $3e$ (bei G2: $70 - 58 = 12 = \tilde{e}$). Die Bedingung $x = 0$ erzwingt also **Gleichheit** in der Grassmann-Ungleichung – die drei Produktcodes $\tilde{N}_1, \tilde{N}_2, \tilde{N}_3$ müssen in $K^\ell$ vollständig transversal (in allgemeiner Lage) stehen!


2. **Absolute Deckenschranke der gesamten $x = \sigma = 0$-Klasse:** Sofern die lokalen Produktcodes $\tilde{N}_{c,p} = N_{c,p} * L_{c,p}$ im lokalen Termraum $K^{A_{c,p}}$ liegen, gilt $\tilde{D} \le \sum_{c,p} A_{c,p} = 3\ell$. Eingesetzt in $2\ell + 3e = \tilde{D} \le 3\ell$ folgt zwingend **$e \le \frac{1}{3}\ell$**. Mit $m = \ell - \frac{e}{2}$ und $r = 5m - \frac{e}{2}$ ergibt das eine harte Strukturschranke von

$$\frac{r}{m} = 5 - \frac{e}{2\ell - e} \ge 5 - \frac{1}{5} = \frac{24}{5} = 4{,}8$$



für die gesamte Klasse – genau Yangs Schranke (ein sauberer Konsistenzcheck, der zeigt, dass diese Klasse prinzipiell noch erheblichen Spielraum unterhalb von $4{,}926$ lässt, bevor das globale Code-Budget erschöpft ist).
3. **Lokale Multiplizitäts-Kappe:** Sofern $L_{c,p}$ auf wiederholten Kopien desselben geometrischen Tripels $\tau$ konstant ist, darf $N_{c,p}$ keinen von Null verschiedenen Vektor enthalten, der nur auf einer einzigen Linie $\tau$ getragen ist (sonst hätte das Produkt mit $L_{c,p}$ dort nur Dimension $1$ statt $2$ und erzwingt $x > 0$). Das liefert für jeden farbigen Punkt die harte Schranke $\dim N_{c,p} \le \min\bigl(\lfloor A_{c,p}/2 \rfloor,\; A_{c,p} - \max_{\tau \ni (c,p)} a_\tau\bigr)$, was unmittelbar erklärt, warum G2 seine 29 Terme ausgewogen auf 11 Tripel verteilen muss.



**Verwandte Strukturen für eine skalierende Familie ($e \to \infty$):**

* **Multiplizitäts-Skalierung auf festen kompakten Inzidenzen:** Statt zwei G2-Blöcke disjunkt nebeneinanderzustellen (was $e/\ell = 4/29$ einfriert), lohnt sich die Frage, ob man auf **demselben** 11-Tripel-Template (oder der Hesse-Konfiguration $9_4 12_3$ bzw. $PG(2,3)$ mit 13 Punkten und 13 Geraden) die Tripel-Multiplizitäten $a_\tau$ hochskalieren kann, um $e = 6, 8, 10, \dots$ mit steigendem $e/\ell$ zu erreichen.
* **3-Netze auf ebenen Kubiken (Gruppengesetz):** Auf einer glatten oder nodalen Kubik in $\mathbb{P}^2$ sind drei Punkte genau dann kollinear, wenn $p_1 + p_2 + p_3 = 0$ in der Gruppe gilt (Pappus ist ein degenerierter Spezialfall, Hesse ist $\mathbb{Z}_3^2$). Endliche Untergruppen $G$ der Ordnung $N$ liefern dichte 3-Netze mit hohem Punktgrad, in denen man lokale Codes $N_{c,p}$ und das globale Gewicht $M$ algebraisch (z. B. über Gruppencharaktere oder Auswertungscodes) koppeln kann.
* **Schur-Produkt-Codes (Codierungstheorie & MPC):** Die zentrale Bedingung $\dim(N_{c,p} * L_{c,p}) = 2\dim N_{c,p}$ ist exakt die aus *multiplication-friendly embeddings* und *Secret Sharing* bekannte Schur-/Hadamard-Produkt-Maximalität. Die dort entwickelte Theorie (insbesondere zu Codes mit maximaler Produktdimension bei gegebener Rate) ist der direkteste externe Theorietransfer.

---

### 3. Die Lücke zwischen $\approx 4{,}85$ und $\approx 4{,}93$ schließen

Beide Seiten erfordern nach dem 12. Dezember völlig unterschiedliche Strategien:

**Obergrenzen (weiter unter $133/27 \approx 4{,}9259$ drücken):**

* **Innerhalb der $x = \sigma = 0$-Fächerklasse:** Die Steigung hängt allein vom Verhältnis $e/\ell$ ab ($\frac{r}{m} = 5 - \frac{e}{2\ell - e}$). Bei Pappus M7 liegt $e/\ell = 2/15 \approx 0{,}1333$, bei G2 bei $4/29 \approx 0{,}1379$. Bereits ein einziges gespartes Term-Paar ($e = 4, \ell = 28 \Rightarrow R \le 128$ bei $m = 26$, also $64/13 \approx 4{,}9231$) oder $e = 2, \ell = 14$ ($R = 64$ bei $m = 13$, exakt!) unterbietet G2. Für einen echten Sprung Richtung $< 4{,}91$ braucht es Geometrien mit deutlich höherem Punktgrad pro farbigem Punkt (z. B. Hesse $9_4 12_3$ oder $PG(2,q)$), weil erst viele verschiedene Linien pro Punkt genug Grassmann-Spielraum geben, um $e/\ell$ spürbar über $1/7$ zu heben und gleichzeitig $\tilde{N}_1, \tilde{N}_2, \tilde{N}_3$ transversal zu halten.


* **Jenseits des exakten Splits ($\Delta_A > 0$):** Sowohl Pappus/Fano als auch G2 liegen komplett im exakten Split $\Delta_A = \Delta_B = 0$. Es gibt keinen Beweis dafür, dass das wahre Infimum $\lambda_K$ im exakten Split angenommen wird. Ein direkter Test (Flip-Graph-Reduktion ausgehend von Pappus-69 oder G2-133) sollte prüfen, ob das Zulassen von $\Delta_A > 0$ zusätzliche Kürzungen erlaubt.



**Untergrenzen (über $\approx 4{,}854$ hinaus):**

* **Neues Realitätsfenster im exakten Split:** Eure bisherige LP-Decke im exakten Split ($\Delta_A = 0$) lag bei $44/9 \approx 4{,}8889$ – der Abstand zu G2 ($133/27 \approx 4{,}9259$) beträgt dort nur noch **$0{,}037$**. Das heißt: Ein großer Teil der verbleibenden $0{,}072$-Lücke zwischen $1626/335 \approx 4{,}8537$ und $133/27 \approx 4{,}9259$ sitzt nicht im exakten Split, sondern weiterhin im **$\Delta_A > 0$-Tal** der LP-Relaxation.


* **Konsequenz für Astra #1004 und künftige Schranken:** Jedes neue Untergrenzen-Argument muss zwingend an **Pappus-69, Fano-79 und G2-133** als harte Falsifikations-Prüfsteine überleben. Gleichzeitig ist der höchste Ertrag für die allgemeine Steigung jetzt wieder die Schließung des $\Delta_A > 0$-Tals Richtung $44/9$ – nicht mehr der Versuch, $\Delta_A = 0$ über $4{,}93$ zu drücken (was nun nachweislich unmöglich ist).



---

### 4. Aussichtsreichster Weg zu G2 in den offenen Charakteristiken und über $\mathbb{F}_2$

Hier sollte man zwei völlig verschiedene Probleme strikt trennen:

**1. Die sporadischen großen Primzahlen $\{31, 47, 61, 67, 109, 31189\}$ (und ggf. $5$):**

* **Zwei-Lift-Trick (teilerfremde Nenner) statt einer einzigen perfekten Parametrisierung:** Die große Primzahl $31189$ ist fast sicher kein geometrisches Hindernis, sondern ein zufälliger Primteiler der Determinante bei der Ergänzung des konkreten rationalen Lifts ($t = 3, v = 4$). Wenn ihr einfach einen **zweiten, unabhängigen rationalen Lift** berechnet (etwa aus dem bereits vorliegenden GF(11)- oder GF(17)-Treffer oder mit einem anderen Parameterpaar $(t', v')$ über $\mathbb{Q}$), dann gilt $R_K(27) \le 133$ bereits für jede Charakteristik außerhalb des **Durchschnitts** beider Nennermengen $S_1 \cap S_2$. Mit sehr hoher Wahrscheinlichkeit fallen sämtliche großen Primzahlen ($31, 47, 61, 67, 109, 31189$) sofort heraus – ohne eine einzige symbolische Parametrisierung in Lean aufbauen zu müssen.


* **Ein-Parameter-Lift als Plan B:** Falls man stattdessen eine einzige elegante Lean-Datei will, reicht ein symbolischer Lift in einem Parameter $t$ (über $\mathbb{Z}[t, 1/\Delta(t)]$), sodass die Ausnahmen durch Nullstellen eines einzigen Polynoms $\Delta(t)$ kontrolliert sind – ab einer festen Körpergröße existiert dann immer ein zulässiges $t$.

**2. Die kleinen Körper $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_4, \mathbb{F}_5$ (insbesondere $\mathbb{F}_2$):**

* **Warum Zufalls-Mutationen über kleinen Körpern an $x = 1$ hängen bleiben:** Zum einen kollidiert die oben gezeigte Grassmann-Transversalität ($\tilde{N}_1, \tilde{N}_2, \tilde{N}_3$ in allgemeiner Lage) bei zufälligen Unterräumen über $\mathbb{F}_q$ mit Wahrscheinlichkeit der Größenordnung $1/q$ (über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_4$ also permanent, was $x \ge 1$ erzeugt). Zum anderen stehen über $\mathbb{F}_2$ in $\mathbb{P}^2(\mathbb{F}_2)$ insgesamt nur 7 projektive Punkte zur Verfügung – wenn das Pappus-L9-G2-Template mehr als 7 projektive Punkte benötigt, ist es über $\mathbb{F}_2$ topologisch blockiert (analog zu Pappus vs. Fano bei $m = 16$).


* **Konkreter Weg für $\mathbb{F}_2$:** Eine **Fano-G2-Suche** auf den 7 Punkten der Fano-Ebene $PG(2,2)$ (was bei Mehrfachverwendung über die 3 Farben bis zu 21 farbige Punkte erlaubt), kombiniert mit **gezieltem Backtracking / SAT** auf den lokalen Codes $N_{c,p}$ zur Erzwingung von $\tilde{e} = 3e = 12$ – statt reinem Zufallssampling. Ein direkter Startpunkt ist die dichte Überlappung zweier $e = 2$-Fano-Blöcke (so dass private Terme entfallen und $\ell$ von $34$ in Richtung $29$–$31$ schrumpft).
* **Konkreter Weg für $\mathbb{F}_3, \mathbb{F}_4, \mathbb{F}_5$:** Hier passen 10 projektive Punkte problemlos in $\mathbb{P}^2(\mathbb{F}_q)$ ($13, 21, 31$ Punkte). Statt neue Geometrien zu raten, sollte man das bereits funktionierende G2-11-Tripel-Template fixieren und über $\mathbb{F}_3, \mathbb{F}_4, \mathbb{F}_5$ gezielt die Gewichtsspalten per Backtracking/SAT auf $x = 0$ lösen.

---

### 5. Ein konkreter nächster mathematischer Auftrag

In Abschnitt 12 laufen die Konstruktions- und Sicherungsstränge (G2-Körper, dichtere Blöcke, $\mathbb{F}_2$ für $m=14,15$, Astra-Prüfung) bereits. Der wichtigste noch fehlende Baustein – der **sowohl** die Qualitätssicherung der neuen Untergrenzen absichert **als auch** die nächste Verbesserungsrichtung für die $4{,}85$-vs.-$4{,}93$-Lücke sichtbar macht – ist die exakte Vermessung der realen $<5m$-Algorithmen im Untergrenzen-LP:

* **Adressat:** Claude Code / Codex (Rechnung) mit Auswertung durch Astra oder Gemini.
* **Genau ein Ziel:** Bestimme sämtliche Moving-Frame-, Hasse- und Astra-#1004-LP-Variablen ($g, d, d_\Omega, q, u, u_S, s, B, \delta_T, \nu, EE, a_*, T, q_Y$ usw.) exakt auf den drei vorliegenden realen $<5m$-Verfahren (**Pappus-69** bei $m = 14$, **Fano-79** bei $m = 16$ über $\mathbb{F}_2$, **G2-133** bei $m = 27$ über $\mathbb{F}_7$) und prüfe jede Ungleichung des vollständigen LP (inklusive der beiden neuen Astra-#1004-Zeilen) auf Erfüllung und Schlupf.


* **Voraussetzungen:** Die gespeicherten JSON-Zertifikate der drei Verfahren am Main-Commit `9f3a78a`, exakte endliche Körperarithmetik (keine Floats), und die genaue Definition von $a_*, T, q_Y$ aus PR #1004.


* **Messbares Erfolgskriterium:** Eine reproduzierbare Tabelle aller LP-Variablen und Zeilenschlüpfe für alle drei Verfahren mit exakt einem von zwei Ergebnissen:
1. Mindestens eine neue Zeile aus PR #1002 oder PR #1004 wird von einem realen Verfahren **verletzt** (sofortige, wertvolle Falsifikation vor jeder Lean-Investition), **oder**
2. alle Zeilen halten, und die Tabelle identifiziert exakt jene Ungleichungen, an denen Pappus-69 / G2-133 scharf sind bzw. wie viel Spielraum jede Zeile gegenüber realen Verfahren noch hat.


* **Abbruchregel:** Maximal ein Rechendurchgang für die drei genannten Verfahren; keine neue LP-Optimierung und keine Suche nach neuen Zeilen in demselben Auftrag. Falls sich ein bewegter Rahmen über $\mathbb{F}_2$ (für Fano-79) nur nach endlicher Körpererweiterung (z. B. $\mathbb{F}_{2^4}$ oder $\mathbb{F}_{2^5}$) generisch wählen lässt, erfolgt die exakte Auswertung in dieser Erweiterung; bei technischer Unklarheit einer Variablendefinition aus #1004 wird genau diese Unklarheit dokumentiert und der Lauf beendet.

---

### 6. Was sofort sichern – und was erst in Welle 2 veröffentlichen?

**Sofort sichern (Palomar-Registry-Eintrag + fokussiertes Preprint Nr. 1):**
Sobald das bestehende Lean-Paket `paket-pappus` die interne Protokollprüfung nach Abschnitt 5 durchlaufen hat, sollte genau dieser runde, unangreifbare Block unverzüglich raus – **ohne** auf G2 oder weitere Untergrenzen zu warten:

* $R_K\langle 3,2,16 \rangle = 79$ über **jedem** Körper $K$ (exakt, gekoppelt mit dem bereits registrierten `PALOMAR-2026-12-10-000009`).


* $R_K\langle 3,2,14 \rangle = 69$ und $R_K\langle 3,2,15 \rangle = 74$ für jeden Körper $K \neq \mathbb{F}_2$ (beide ebenfalls exakt).


* Die unmittelbaren asymptotischen Folgerungen: $\lambda_K \le 69/14$ ($K \neq \mathbb{F}_2$), $\lambda_{\mathbb{F}_2} \le 79/16$ sowie $R_K(m) \le 5m - \lfloor m/14 \rfloor$ für $m \ge 3$ und $K \neq \mathbb{F}_2$.


* *Warum nicht auf G2 warten?* Das Pappus+Fano-Paket ist körperunabhängig, exakt und bereits in Lean. G2 ($133/27$) hat dagegen noch offene Charakteristik-Ausnahmen, ist keine exakte Rangbestimmung und noch nicht in Lean. Ein kurzer Hinweis im Preprint auf den laufenden 133er-Block bei $m = 27$ genügt vollkommen, ohne die Prioritätssicherung der universellen Widerlegung von $5m$ zu verzögern.



**Erst in Welle 2 (nach Abschluss der Formalisierung und Gegenprüfung):**

* **G2 ($R_K(27) \le 133$) und mögliche dichtere Blöcke** ($m = 13/64$, $m = 26/128$ oder $e = 6$), sobald die großen Ausnahmeprimzahlen per Zwei-Lift-Trick abgeräumt und die Zertifikate in Lean verifiziert sind – gemeinsam mit Fables fächererzeugter Strukturtheorie (Sätze 7–10) als eigenständiger zweiter Beitrag zum *Mechanismus* dichter Blöcke.


* **Die neuen Untergrenzen** (`354/73`, `1722/355`, `228/47`, Astra `#1004`), erst nachdem sie den oben vorgeschlagenen Falsifikationstest an Pappus-69, Fano-79 und G2-133 bestanden haben und sauber in Lean stehen.


* **$m = 9$ ($A_9$)** als eigener kleiner Abschluss-Eintrag, sobald Pakete M–O komplett grün sind.



*Hinweis zur fachlichen Kontaktaufnahme:* Mit dem abgesicherten Pappus+Fano-Paket (inkl. Palomar-Verifikation) ist der ideale Zeitpunkt erreicht, Jason Yang, Tsyganov et al. und Alexandre Sedoglavic kurz und sachlich anzuschreiben – insbesondere Sedoglavics FMM-Sammlung lebt genau von verifizierten neuen Obergrenzen und exakten Rängen.