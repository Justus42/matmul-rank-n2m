Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: BC1 in den drei weiteren Außenformen

| Form | Signaturen vorher (TC, OT) | Nach BC1 allein | Nach Abwandlung (BM1–BM3) | Fehlender Satz |
|---|---|---|---|---|
| K₂ (3+2) | D₁₀; (4),(5),(6) | D₁₀; (4),(5),(6) | D₈; (4),(5),(6) | Globale Operator-/Defektkopplung für Teilkollisionen |
| K₃ (2+1+0) | D₁₀; (4),(5),(6) | D₁₀; (4),(5),(6) | D₈; (4),(5),(6) | Wie K₂, mit getrennten C-Eigenrichtungen |
| K₄−e, Blatt an A | D₁₀; (5),(6) | D₁₀; (5),(6) | D₈; (5),(6) | Globale Kopplung im verbleibenden Rangtyp, insbesondere BCD-Teilkomponente |

**hergeleitet (Prosa)** — D₁₀ bezeichnet die zehn ungeordneten Zweier-Signaturen aus 3,4,5,6 mit Wiederholung; D₈=D₁₀ ohne (3,3) und (3,4). Die Tabelle benutzt die Zählkonvention von TC, im Einmarkierungsfall bereits den Lagefilter aus OT. Sie zählt **lokale Parameter-, Markierungs- und Quotiententypen**, nicht mit dem ganzen A₉-Rahmen verträgliche Fälle. Insbesondere macht das Überstehen dieses Filters keinen früheren Ausschluss durch ein stärkeres Mittel rückgängig. **[BC1]** Die eigentliche Verschärfung betrifft die benannten Paare: Nur {v,w} und {u,s} mit neuem s bleiben; für {u,s} gelten wesentlich stärkere Belegungsbedingungen. Kein vollständiger Formenausschluss durch diesen Auftrag.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`a42339e06ca5b924c1e090d1d979aa3baf1adb1a`](https://github.com/Justus42/matmul-rank-n2m/commit/a42339e06ca5b924c1e090d1d979aa3baf1adb1a). Positivliste (unter `erkundung/char2-allgemein/claude/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang, Blob |
|---|---|---|
| Auftrag | `auftrag-chatgpt-a9-bc1-drei-formen.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, 1152cc52 |
| BC | `chatgpt-a9-k4e-blatt-c.md` | ganz, 6f01bfef |
| TC | `chatgpt-a9-teilkollisionen.md` | ganz, 2188cbfd |
| OT | `opus-gegenlesung-a9-teilkollisionen.md` | Übersicht, §§1–5, 7e8f7088 |
| GT | `chatgpt-gegenlesung-a9-tk5-strich.md` | ganz, de5f86ca |
| SE | `chatgpt-a9-sechs-drei-eins.md` | ganz, 1e95031b |

**hergeleitet (Prosa)** — GT und SE wurden wegen abgeschnittener gemeinsamer Ausgabe separat vollständig abgerufen. OT nach Abschnittsgrenzen ausgewählt; dessen Rechnungen und Anhänge sind kein Eingang. Keine weitere oder gesperrte Datei ausgewertet, insbesondere nicht die Gegenlesung von BC. Früherer Gesprächskontext eingeblendet, kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor. Keine Rechnung, Profilarbeit, Feldsuche, externe Recherche, Lean, Subagent, Fremdmodell oder Repo-Änderung. Die SC/FE-, FL/EI- und SE-Eingänge werden aus den genannten Texten übernommen. **[BC1]** markiert die Anwendung von BC1 sowie die Abwandlungen seines Markierungshindernisses; die Gegenlesung von BC ist nicht vorausgesetzt.

## 1. Teilfrage 1: zwei häufige Werte

### 1.1 Gemeinsames Hindernis

**übernommen (Quelle)** — TC1, OT §1: A,B sind skalare Zentren von Grad 4,3, r_A={u,v}, r_B={u,w}. AB hat Außenpaar {v,w}. Die drei weiteren A-Kanten A_i haben Außenpaare {a_i,p_i}, p_i∈{u,v}, a_i∉{u,v}; die zwei weiteren B-Kanten B_j haben {b_j,q_j}, q_j∈{u,w}, b_j∉{u,w}. Die jeweils andere Wurzel des Zentrums ist der E-Parameter der Kante. Die drei Parameter einer Kante sind verschieden. a,b,c,f in TC1 zählen p_i=v, q_j=w, b_j=v, a_i=w. Insbesondere m(u)=5−a−b, m(v)=1+a+c, m(w)=1+b+f. Die lokale TK2-Zeilenmatrix hat Rang höchstens drei.

**übernommen (Quelle)** — GT §1, TC4, OT §5: Zwei häufige Werte σ,σ′ sind genau die beiden eigenen E-Parameter. Jede Λ-Gerade mit Außenpaar ungleich R={σ,σ′} muss an einem der beiden eigenen E-Punkte markieren (TK5′(2)). Ein eigener E-Einerblock trägt gar keine Λ-Richtung; ein eigener E-Zweierblock trägt höchstens zwei Λ-Richtungen. Bei zwei Λ-Richtungen am P_σ sind ihre Außenpaare verschieden, enthalten σ′ und meiden σ (TK5′(3)). **Charakteristik 2:** Die Eigenrichtungsverschiedenheit beruht auf Frobeniusinjektivität; die monischen Eigenpolynome haben Faktoren (x+τ).

**hergeleitet (Prosa)** — **[BC1] (BM1)** Nenne ein Außenpaar R gemeinsam, alle anderen Kanten Ausnahmen. An jedem Außenzentrum können höchstens zwei Ausnahmen liegen: Sie müssen verschiedene Schnittpunkte mit E haben. A braucht also mindestens zwei gemeinsame Kanten und B mindestens eine. Eine gemeinsame Kante an X besitzt nach EI genau eine Wurzel in r_X (ihr Komplement); die andere ist der Zielparameter außerhalb r_X. Folglich |R∩r_A|=|R∩r_B|=1. Das liefert exakt die zwei Möglichkeiten

- R={v,w}; AB ist gemeinsam.
- R={u,s}, s∉{u,v,w}; AB ist Ausnahme.

**hergeleitet (Prosa)** — **[BC1]** Damit entfallen nicht nur die Paare {u,v},{u,w} durch BC1 wörtlich, sondern auch {v,s},{w,s} und jedes Paar zweier neuer Werte: Mindestens eines der Zentren hätte dann keine einzige gemeinsame Kante. Die Grade 4 und 3 sind entscheidend. BC1 wörtlich lässt dennoch alle zehn groben Signaturen in jeder Form übrig: Die Zeugen von TC §1.1 mit f=2,3 haben die zwei häufigen Werte v,w (wo zwei vorliegen), der Zeuge für (3,3) hat v und den neuen Wert s. Keiner benutzt {u,v} oder {u,w}. Zusätzliche Grad-2-Knoten werden bei diesen Zeugen nicht als skalare Grad-3-Zentren behandelt.

**hergeleitet (Prosa)** — **[BC1] (BM2)** Der stärkere vollständige *Belegungstest* für die Ausnahmegeraden lautet: Die Ausnahmen müssen sich auf P_σ,P_σ′ in Gruppen von höchstens zwei verteilen lassen. Eine Zweiergruppe muss aus Kanten ohne gemeinsamen Außenknoten bestehen und zwei verschiedene Paare mit σ′, aber ohne σ (am P_σ), bzw. mit σ, aber ohne σ′ (am P_σ′) haben. Für tatsächliche geometrische Daten müssen die Schnittpunkte der Kanten dieser Gruppe mit E wirklich derselbe eigene Punkt sein. Eine Einzelgruppe kann ein beliebiges Ausnahme-Außenpaar haben. Eine gemeinsame Kante kann nicht Teil einer Zweiergruppe sein. Dieser Test umfasst die kurze Abwandlung für zwei Grad-2-Zentren: Hat ein solches Zentrum ein skalares Wurzelpaar R, so müssen seine beiden Kanten verschiedene eigene E-Punkte belegen; hat es verschiedene Eigenpolynome, entscheidet man je Richtung, nicht anhand eines erfundenen gemeinsamen Wurzelpaars. Zwei Knoten mit Wurzelpaar R dürfen nicht benachbart sein (EI an der gemeinsamen Kante). Man darf aber nicht allein aus zwei nichtbenachbarten Grad-2-Knoten mit je zwei Ausnahmen einen Widerspruch folgern; dazu braucht man die Paarbedingung und die tatsächlichen Schnitte.

**hergeleitet (Prosa)** — **[BC1]** Sei d die Zahl der Ausnahmen. Es gilt d≤4. Bei d≤2 sind mindestens vier gemeinsame Paare vorhanden, bei d=3 mindestens drei und eine Doppelbelegung, die demselben häufigen Wert zwei weitere Vorkommen gibt. Bei d=4 sind beide Punkte doppelt belegt und die beiden häufigen Werte kommen genau viermal vor. Somit entfallen (3,3),(3,4) unabhängig vom Namen der Werte. Die verbleibenden Signaturen sind genau die in D₈ als Kandidaten; die lokalen Zeugen unten zeigen, dass der Filter keine davon ganz verwirft.

### 1.2 Paar {v,w}: die acht Signaturen und die drei Graphen

**hergeleitet (Prosa)** — **[BC1]** Für A-Slots heißen G={v,w}, X={u,w}, Y={v,s}, Z={u,s}; für B-Slots G={v,w}, X′={u,v}, Y′={w,t}, Z′={u,t}, mit s,t neu (je Slot frei). Das sind alle erlaubten Slotformen. Eine Doppelbelegung am P_v kann nur A-X und B-Y′ verbinden; am P_w nur A-Y und B-X′. Denn die Ausnahmen müssen von verschiedenen Zentren stammen und die Paarbedingung erfüllen. An C bzw. D dürfen die beiden gepaarten Kanten nicht bereits zusammentreffen. Z,Z′ können nur einzeln stehen. Zusammen mit TC1, TK2/TC2 und den tatsächlichen Schnittpunkten ist dies ein benannter Test für jede Verteilung, nicht nur für die grobe Signatur.

**hergeleitet (Prosa)** — **[BC1]** Wäre C in K₃ oder C bzw. D in K₄−e(A) skalar mit r_C=R={v,w}, müssten AC,BC die Paare X,X′ tragen (Komplement u am C-Ende, Ziel w bzw. v am A-/B-Ende). Beide belegen verschiedene eigene Punkte. Weitere Ausnahmen können nur nach BM2 dazu treten. Wären C und D beide skalar mit R, hätten die vier Ausnahmen nur die Paare X und X′; eine Doppelbelegung mit demselben Paar ist verboten, eine mit verschiedenen X,X′ verletzt die Bedingung des gemeinsamen anderen Parameters. Ohnehin würde u viermal auftreten und TK3 widersprechen. Bei nur einem solchen Grad-2-Zentrum entsteht dagegen nicht allein aus seiner Skalarität ein Widerspruch. Bei R={u,s} wäre an C oder D ein skalares R ebenfalls nicht automatisch ausgeschlossen: Die beiden Kanten müssten verschiedene eigene E-Punkte belegen; der nachfolgende AB-Einzelpunkt lässt dafür bei zwei zusätzlichen Ausnahmen keinen Platz.

**hergeleitet (Prosa)** — **[BC1]** Lokale Zeugen für die acht Signaturen: Nicht genannte Slots sind G, AB ist stets G. Für K₂ sind alle A_i,B_j Blätter; für K₃ A₁=AC, B₁=BC, übrige Slots Blätter; für K₄−e(A) A₁=AC,A₂=AD,A₃=AZ, B₁=BC,B₂=BD. Bei zwei neuen Werten in einer Zeile wähle sie verschieden. Die Zeugen respektieren TC1 und die abstrakten Markierungslagen, nicht notwendig den E-Rohpfad oder den globalen Defekt.

| Signatur | Ausnahmen (alle anderen G) | E-Belegung |
|---|---|---|
| (3,5) | A₃=X, B₁=Y′, A₁=Z | A₃/B₁ zusammen am P_v, A₁ einzeln |
| (3,6) | A₃=X, B₁=Y′, A₁=X | ebenso |
| (4,4) | A₁=Z, B₁=Z′ | je einzeln |
| (4,5) | A₁=Z, A₂=X | je einzeln |
| (4,6) | A₁=X, A₂=X | je einzeln |
| (5,5) | A₁=Z | einzeln |
| (5,6) | A₁=X | einzeln |
| (6,6) | keine | keine Zwangsbelegung |

**hergeleitet (Prosa)** — Jeder Zeuge hat am A-Zentrum alle Ziele w oder genau eine Abweichung (A₁=Z), die man dort unsichtbar macht. Also A-Rang eins. Bei K₂ hat B Rang höchstens zwei. Bei K₃ wählt man k_C in AC-Richtung und blendet AB an B aus, wie in TC/OT: Die C-Zeile erzwingt BC=0, die übrigen B-Zeilen liefern höchstens eine Blattbedingung. Bei K₄−e(A) blendet man AC an C, AD an D und AB an B aus, erhält die beiden Zeilen BC,BD und keine weitere B-Bedingung. In allen Fällen ist der Rang höchstens drei. **Charakteristik 2:** Die Wahl der ausgeblendeten Markierungslinie ist wegen der unterschiedlichen Frobeniusrichtungen zulässig. Für die geometrische Belegung sind die doppelt zu belegenden Kanten A₃ und B₁ ohne gemeinsamen Außenzentrumsknoten. Man kann ihre Kreuzung als eigenen E-Punkt vorsehen und die E-Gerade durch diesen Punkt und einen sonst frei gewählten Punkt auf A₁ legen; im Einzelbelegungsfall wählt man die eigenen Punkte getrennt. Dies ist ein Inzidenzschema über hinreichend großem Körper, keine Realisierung des vollständigen Blocksystems. Insbesondere werden die k_X nur im lokalen Quotiententest gewählt, nicht als Teile eines schon vorhandenen globalen k∈ker B.

### 1.3 Paar {u,s}: AB erzwingt Einzelbelegung

**hergeleitet (Prosa)** — **[BC1]** AB meidet beide eigenen Parameter u,s. Nach TK5′(3) kann AB daher an keinem doppelt Λ-markierten eigenen Punkt liegen. Es besetzt einen eigenen Punkt allein. Am anderen dürfen höchstens zwei weitere Ausnahmen liegen, höchstens eine A- und eine B-Kante. Bei drei Ausnahmen insgesamt müssen diese beiden dasselbe eigene Element enthalten und das andere meiden, ihre Paare verschieden sein und ihre Kanten keine gemeinsamen Außenknoten haben. Die gemeinsame Kante in jedem Slot ist nun {u,s}. Die einzig möglichen Häufigkeitssignaturen sind (5,5) bei nur AB, (4,4) oder (4,5) bei einer weiteren Ausnahme, (3,5) bei zwei weiteren Ausnahmen. Insbesondere gibt es keine (3,6) oder (6,6) dieses Namens. Alle vier sind lokal möglich: alle Slots {u,s}; oder B₁={w,t} mit t neu und t≠s; oder B₁={w,s}; oder A₃={v,s} und B₁={w,s} als Doppelbelegung am P_u, AB einzeln am P_s. Die übrigen Slots sind jeweils gemeinsam. Der A-Rang ist eins nach Ausblenden von AB (alle drei Ziele s), und die Quotientenzeugen aus TC/OT wie in §1.2 gelten für B und die Grad-2-Knoten. Die Doppelbelegung A₃/B₁ ist wieder disjunkt außen. Kein globaler Realisierungsanspruch.

**hergeleitet (Prosa)** — **[BC1]** Für K₄−e(A) verschärft TC2/OT §3 dies noch: In einer ganzen ungebundenen Viererkomponente ohne gelöschte innere Kante sind v,w häufig; das passt nicht zu {u,s}. Mit gelöschter BC oder BD entsteht das Dreieck mit Außenpaaren {v,w},{u,w},{u,v}, also drei Ausnahmen. AB muss allein stehen, die anderen beiden müssten gemeinsam stehen, obwohl sie einen Außenzentrumsknoten teilen. Daher bleibt für dieses neue Paar nur die ungebundene Teilkomponente BCD; der disjunkte A-Zeilenraum hat Rang eins. Weil mindestens zwei A-Slots gemeinsam sind, ist ihr Ziel s; AB mit Ziel w muss ausgeblendet sein, alle drei A-Slots haben Ziel s. Eine A-Ausnahme ist somit nur {v,s}. Die vier lokalen Zeugen des vorigen Absatzes erfüllen genau diese Zusatzbedingung. Diese Aufspaltung benutzt TC2 in der durch OT §2–3 präzisierten Form.

## 2. Teilfrage 2: ein häufiger Wert

**übernommen (Quelle)** — TC4, OT §5: Bei nur einem häufigen Wert β hat E genau einen eigenen Markierungspunkt P_β. Jede Kante, deren Außenpaar β meidet, markiert dort. Bei m(β)=4 sind es zwei Λ-Richtungen an einem eigenen Zweierblock, bei 5 genau eine dort; bei 6 keine Ausnahme. (3) entfällt bereits. Der Lagefilter lässt (4) nur für K₂,K₃ bei β=v und (a,b,c,f)=(2,1,1,0) zu, mit disjunkten Ausnahmen. Für K₄−e(A) verbleiben (5) bei u oder w, (6) bei w.

**hergeleitet (Prosa)** — **[BC1] (BM3)** Die Einmarkierungsfassung lautet: In jedem Außenstern darf höchstens eine Kante β meiden. Falls β∈r_X, darf höchstens eine Kante an X den E-Parameter β (statt des Komplements β) haben. Falls β∉r_X, müssen sämtliche Ziele τ_{L,X} bis auf höchstens eines gleich β sein. Grund ist derselbe EI-/Inzidenzschluss wie in BC1: Jede Ausnahme muss durch X und P_β gehen, und diese Gerade ist eindeutig. Anders als bei zwei eigenen E-Parametern kann ein Zentrum mit β als Wurzel beliebig viele Kanten haben, die β im Außenpaar enthalten. Eine Doppelbelegung am eigenen P_β ist nur zwischen zwei außen disjunkten Ausnahmen möglich. Dieser Test wiederholt bzw. formuliert den Lagefilter aus OT lokal; er liefert für (5),(6) keine weitere Ausschließung, da es dort insgesamt höchstens eine Ausnahme gibt.

**hergeleitet (Prosa)** — **[BC1]** Lokaler Rest für (4) bei K₂ und K₃: Setze p₁=p₂=v,p₃=u, q₁=w,q₂=u; Ziele a₁=a₂=s,a₃=t,b₁=v,b₂=z, mit s,t,z neuen verschiedenen Werten. Dann sind die Ausnahmen A₃ und B₂ (bei beiden Formen Blätter verschiedener Zentren), sie müssen sich auf E im eigenen Zweierblock P_v treffen. A₃ an A und B₂ an B unsichtbar; der A-Rang ist zwei, enthält die AB-Achse, weil die beiden anderen sichtbaren A-Ziele s von w verschieden sind. B hat Rang eins. In K₃ erzwingt C nach Ausblenden von AC die BC-Achse; zusammen mit B liegt dann AB in diesem Zeilenraum, also global höchstens Rang drei. Die Markierungslage ist mit BM3 vereinbar. Für K₂ reicht schon die Summe der beiden lokalen Ränge. Dies ist der verlangte lokale Rest, nicht ein Gegenmodell der vollständigen Bedingungen.

**hergeleitet (Prosa)** — **[BC1]** Auch die übrigen Einersignaturen haben lokale Zeugen. Für w mit m=5,6 benutze b=2,a=1,c=0,f=2 bzw. 3 aus TC; die A-Ziele sind alle w bis auf gegebenenfalls eine neue ausgeblendete Abweichung; B-Ziele neu und verschieden. Für v mit m=5,6 in K₂/K₃ setze A-Ziele (s,s,t), B-Ziele (v,v), mit s,t neu und verschieden, und (a,b)=(2,1) bzw. (3,0). A₃ und B₂ werden an ihren Zentren ausgeblendet; derselbe Rangschluss wie bei (4) gilt. Für u mit m=5 in K₂/K₃ setze alle Komplemente u, A-Ziele (s,s,t), B-Ziele (z,z) mit drei neuen verschiedenen Werten. Dann ist AB die einzige Ausnahme; A₃ und B₂ sind unsichtbar, die A-Zeilen enthalten AB und die B-Zeilen liegen auf AB,B₁. Für K₃ kommt nur dieselbe B₁-Achse von C hinzu. Alle diese Zeugen erfüllen BM3; eine einzige Ausnahme erhält einen eigenen Zweierblock, und ohne Ausnahme ist durch BM3 keine E-Belegung vorgegeben.

**hergeleitet (Prosa)** — **[BC1]** Für K₄−e(A) bei u mit m=5 ist der Zeuge aus der ganzen Viererkomponente mit BC beidseitig unsichtbar geeignet: AB,AD,BD haben Paare {v,w},{u,w},{u,v}; AC,AZ,BC haben Komplement u und verschiedene neue Ziele. AZ an A unsichtbar; C liefert nur die AC-Zeile. Die Dreieckszeilen auf AB,AD,BD kann man durch das frei wählbare nichtnullige Quotientenverhältnis am D-Knoten abhängig machen (zwei unabhängige Markierungsrichtungen; **Charakteristik 2:** Zeilensummen). An A ist die zusätzliche AC-Bedingung schon durch C abgedeckt. Also Rang höchstens drei. AB allein meidet u und belegt P_u. Bei w mit 5,6 genügen die vorigen A-Rang-eins-Zeugen, mit BCD-Teilkomponente wie in §1.2. Kein weiterer Widerspruch aus BM3.

## 3. Rest und Abbruch

**offen** — **[BC1]** Der Filter trennt jetzt alle benannten Paare und die möglichen Doppelbelegungen; er lässt für jede Form D₈ sowie die in der Eingangstabelle angegebenen Einersignaturen als lokale Kandidaten. Insbesondere ist für neue Werte nicht eine weitere willkürliche Palette zu untersuchen, sondern nur {u,s} mit AB-Einzelpunkt. Die Zeugen dienen zur Abgrenzung der Reichweite von BC1/BM1–BM3, nicht zur Behauptung, dass alle diese Daten mit den E-Pfadidentitäten, FE auf sämtlichen Y-Punkten oder dem Defekt k verträglich wären.

**offen** — Genau fehlender Satz: Die nach BM1–BM3 zulässigen Belegungs-/Quotientenschemata müssen mit *demselben* k∈ker B, ρ=3, den vollständigen E- und Defektpfaden und den RE1-Polynomen unverträglich sein. Bei K₂ ist etwa der Einmarkierungszeuge (4) mit zwei disjunkten Blatt-Ausnahmen ein enger Test; bei K₃ derselbe mit dem zusätzlichen C-Block (kein gemeinsames Eigenpolynom voraussetzen); bei K₄−e(A) ist z.B. {u,s} mit AB allein und BCD-Teilkomponente ein Rest mit beiden eigenen E-Markierungen. Ein weiterer bloßer Grad-/Häufigkeitsschluss aus BC1 oder BM3 erfasst diese lokalen Schemata nicht. Nächster Eingang wäre die Bildkontrolle und Rückhebung für die wirklichen E-Blöcke oder die globale RE1-Kompensation; keine davon wird hier ausgeführt. Neue Schlüsse BM1–BM3 und die lokalen Zeugen benötigen Gegenlesung. Beide Teilfragen abgearbeitet, pro Form Abbruch beim verbleibenden lokalen Schema. Keine Kontraktion, keine Rechnung, keine Profilarbeit, kein Statuswechsel, keine Repository-Änderung.
