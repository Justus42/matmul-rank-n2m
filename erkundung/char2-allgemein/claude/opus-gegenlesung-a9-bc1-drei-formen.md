Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von BM1–BM3 in `chatgpt-a9-bc1-drei-formen.md`

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. BM1 | trägt | Keine Korrektur. An jedem Außenknoten liegen höchstens zwei Ausnahmen. Daraus folgt \|R∩r_A\|=\|R∩r_B\|=1. Damit bleiben genau {v,w} und {u,s} mit neuem s. Gebraucht werden TK3, TK5′(2), EI und die E-Inzidenz, nicht TK5′(3). |
| 2. BM2 | trägt, mit einer Umformulierung | (3,3) und (3,4) fallen zu Recht. Je Form bleiben genau die acht Signaturen D₈. Umzuformulieren ist §1.2, Absatz 2, letzter Satz: Ein skalares C oder D mit r=R={u,s} ist **ausgeschlossen**, nicht nur „nicht automatisch ausgeschlossen“. Hinweis: (3,6) ist die einzige Signatur aus D₈, die eine Einzelausnahme am eigenen Punkt P_σ′ mit σ′ im Außenpaar braucht. Die übernommenen Eingänge erlauben das. |
| 3. BM3 | trägt, mit Korrektur der Schreibweise | BM3 streicht bei (5) und (6) nichts. Bei (4) fällt BM3 mit dem Lagefilter aus OT zusammen, in allen drei Formen und für jede einzelne Verteilung. Statt „(statt des Komplements β)“ muss es „(statt β als Komplement)“ heißen. |
| 4. Lokale Zeugen | tragen | Jeder Zeuge erfüllt die Slotregeln aus TC1, die drei TC1-Formeln, TK3, TK5′(2),(3) bzw. TC4 mit Lagefilter, BC1 und die TK2-Ranggrenze 3. TC3 betrifft eine andere Form und ist hier leer. Die Gegenprobe ist eine Aufzählung auf symbolischen Werten mit Rangsuche über GF(2⁸) (§5). |

**hergeleitet (Prosa)** — Gesamturteil: In BM1–BM3 und in den Zeugen finde ich keinen mathematischen Fehler. Die Kopftabelle von BF stimmt im dort angegebenen lokalen Sinn. BC1 wörtlich lässt in allen drei Formen D₁₀ stehen. Nach BM1 und BM2 bleibt D₈, die Einersignaturen ändern sich nicht. Neu von mir sind die Präzisierung zu §1.2, der Hinweis zu (3,6) und eine Randbemerkung zu OT §5 (§3 unten). **offen** — Wie BF selbst behauptet diese Gegenlesung keine Realisierbarkeit. BM1–BM3 und die Zeugen sind Filter und Gegenbeispiele auf Ebene TK1/TK2/TK3/TK5′, nicht für das volle System mit demselben k∈ker B.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main` bei `0d1883d64ec43f19f78672648671eb9f363b8ede`. Gelesen:

| Kürzel | Datei | Blob | Umfang |
|---|---|---|---|
| — | `CLAUDE.md` | `1152cc52` | ganz (eingeblendet und gelesen) |
| BF | `erkundung/char2-allgemein/claude/chatgpt-a9-bc1-drei-formen.md` | `65100811` | ganz |
| BC | `erkundung/char2-allgemein/claude/chatgpt-a9-k4e-blatt-c.md` | `6f01bfef` | ganz |
| OT | `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-teilkollisionen.md` | `7e8f7088` | Übersicht und §§0–7 (Zeilen 1–158), ohne Anhänge |

**hergeleitet (Prosa)** — Offenlegung:

- Der Auftrag nennt für OT „§4, Lagefilter“. In OT steht der Lagefilter in §5, §4 behandelt TC3. Ich habe deshalb beide Abschnitte gelesen, dazu die Übersicht und §§0–3, 6, 7 als Rahmen. Die Anhänge A und B von OT (Code, Rohausgabe) habe ich nicht gelesen, nur ihre Überschriften in einer Liste aller Überschriften gesehen.
- Ein Verzeichnislisting von `erkundung/char2-allgemein/claude/` zeigte Dateinamen. Darunter waren `pruefung-*.md` und eine bereits vorhandene Datei `opus-gegenlesung-a9-k4e-blatt-c.md`. Keine davon habe ich geöffnet.
- Gesehen habe ich auch die Betreffzeilen der letzten drei Commits auf `main`. Sie enthalten keine Prüfurteile zu BF oder BC.
- Nicht geöffnet habe ich `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, die Übergaben und `erkundung/lage-n2m.md`. Regel 1 von `CLAUDE.md` verlangt `PROTOKOLL.md`, `STATUS.md` und `LOG.md` zuerst. Ich bin der Leseliste des Auftrags gefolgt, wie die früheren Gegenlesungen dieser Reihe.
- Außer `CLAUDE.md` und dem Sitzungsauftrag wurde mir nichts aus dem Projekt eingeblendet, kein Projektgedächtnis und kein Prüfvermerk.
- Die Eingänge, die BF aus TC, GT und SE übernimmt (TK1/EI, TK2, TK3, TK5′(1)–(3), FE), übernehme ich so, wie BF, BC §1.1 und OT §0 sie zitieren. TC, GT und SE selbst habe ich nicht gelesen.

**hergeleitet (Prosa)** — Verbrauch: kein Subagent, kein Fremdmodell. Ein Rechenblock, etwa 22:36 bis 22:41 UTC einschließlich Programmierung. Die Läufe dauern unter 2 s. Code und Rohausgabe stehen in den Anhängen.

**übernommen (Quelle)** — Bezeichnungen wie in BF und OT §0. A und B sind skalare Zentren vom Grad 4 und 3, r_A={u,v}, r_B={u,w}. AB hat τ_{AB,A}=w, τ_{AB,B}=v, τ_{AB,E}=u und das Außenpaar {v,w}. Die A-Slots A₁,A₂,A₃ haben das Außenpaar {a_i,p_i} mit p_i∈r_A, a_i∉r_A und dem E-Parameter r_A∖p_i. Die B-Slots B₁,B₂ haben entsprechend {b_j,q_j} mit q_j∈r_B, b_j∉r_B. a,b,c,f zählen p_i=v, q_j=w, b_j=v, a_i=w. Formen:

- K₂: A₁,A₂,A₃,B₁,B₂ sind Blätter.
- K₃: A₁=AC, B₁=BC, die übrigen Slots sind Blätter.
- K₄−e(A): A₁=AC, A₂=AD, A₃=AZ, B₁=BC, B₂=BD.

Bei zwei häufigen Werten heißt R={σ,σ′} „gemeinsam“, jede andere Kante „Ausnahme“. TK5′(2): Eine Ausnahme markiert auf E an P_σ oder P_σ′. TK5′(3): Ein eigener Einerblock trägt keine Λ-Richtung, ein eigener Zweierblock höchstens zwei. Trägt P_σ zwei Λ-Richtungen, so sind ihre Außenpaare verschieden, enthalten σ′ und meiden σ.

## 1. Kontrollpunkt 1: BM1

**hergeleitet (Prosa)** — Höchstens zwei Ausnahmen je Außenknoten. Zwei häufige Werte sind nach TK3 genau die beiden eigenen E-Parameter, also gibt es genau zwei eigene Punkte P_σ≠P_σ′. Eine Ausnahme durch den Außenknoten X markiert nach TK5′(2) an einem dieser Punkte. Zwei verschiedene Ausnahmen durch X schneiden E in verschiedenen Punkten, denn sonst gingen zwei verschiedene Geraden durch X∉E und denselben Punkt von E. Also gibt es höchstens zwei Ausnahmen durch X. Das gilt an jedem Außenknoten, nicht nur an skalaren. Benutzt werden nur TK3, TK5′(2) und die Inzidenz. Die Kapazität aus TK5′(3) wird nicht gebraucht. Trägt.

**hergeleitet (Prosa)** — Folgerung. In allen drei Formen hat A den Grad 4 und B den Grad 3 (K₃: AB, AC und zwei Blätter bzw. AB, BC und ein Blatt; K₄−e(A): AB, AC, AD, AZ bzw. AB, BC, BD). Also hat A mindestens zwei gemeinsame Kanten und B mindestens eine. Für eine gemeinsame Kante L an X∈{A,B} ist das Außenpaar {τ_{L,X},τ_{L,Y}} mit τ_{L,Y}∈r_X und τ_{L,X}∉r_X (EI). Also gilt |R∩r_X|=1. Fallunterscheidung:

- u∈R: Wegen |R∩r_A|=1 ist v∉R, wegen |R∩r_B|=1 ist w∉R. Also R={u,s} mit s∉{u,v,w}.
- u∉R: Dann gilt v∈R und w∈R, also R={v,w}.

Bei R={v,w} ist AB gemeinsam, bei R={u,s} ist AB eine Ausnahme. Für die Folgerung genügen schon die Grade ≥3 an A und B: Ein Zentrum vom Grad 3 hat bereits eine gemeinsame Kante. BC1 ist der Sonderfall R=r_X von |R∩r_X|=1 und folgt daraus. Die Streichung von {v,s}, {w,s} und von Paaren zweier neuer Werte stimmt: Dort wäre |R∩r_B|=0 oder |R∩r_A|=0, und alle drei bzw. vier Kanten des Zentrums wären Ausnahmen. Trägt.

**hergeleitet (Prosa)** — Gegenprobe (§5, Anhang B): Für alle 6496 kanonischen Slotverteilungen nach TC1 kommt in keiner der drei Formen ein R außerhalb von {v,w} und {u,neu} durch den Belegungstest. Die Zahl 6496 stimmt mit OT §6 überein.

## 2. Kontrollpunkt 2: BM2

**hergeleitet (Prosa)** — Der Belegungstest ist eine notwendige Bedingung und folgt aus TK5′(2),(3) und der Inzidenz.

- Die Ausnahmen verteilen sich auf P_σ und P_σ′, an jedem Punkt höchstens zwei.
- Eine Zweiergruppe an P_σ besteht aus außen disjunkten Kanten. Ihre Paare sind verschieden, enthalten σ′ und meiden σ.
- Eine gemeinsame Kante enthält σ und σ′. Sie kann deshalb in keiner Zweiergruppe stehen.

Der Test berücksichtigt nicht, dass eine gemeinsame Kante selbst an einem eigenen Punkt liegen kann und ihn dann allein besetzt. Er berücksichtigt auch nicht, dass ein eigener Einerblock gar keine Λ-Richtung trägt. Beides verschärft die Bedingung nur. Als notwendiger Filter ist der Test also richtig formuliert. Trägt.

**hergeleitet (Prosa)** — Zählung. Sei d die Zahl der Ausnahmen, also d≤4. Gemeinsame Kanten zählen für σ und σ′ je einmal. Eine Ausnahme enthält höchstens einen der beiden Werte. In einer Zweiergruppe an P_σ enthält sie genau σ′.

- d≤2: Mindestens vier gemeinsame Kanten, also m(σ),m(σ′)≥4.
- d=3: Drei gemeinsame Kanten und eine Zweiergruppe, etwa an P_σ. Also m(σ′)≥5 und m(σ)≥3.
- d=4: Zwei gemeinsame Kanten, zwei Zweiergruppen. An P_σ meiden beide σ, an P_σ′ enthalten beide σ. Also m(σ)=2+2=4 und ebenso m(σ′)=4.

(3,3) und (3,4) verlangen m≤4 für beide Werte und einen davon gleich 3. Das ist in keinem der drei Fälle möglich. Sie fallen also zu Recht, unabhängig von den Namen der Werte. Alle anderen acht Signaturen sind mit der Zählung verträglich. Jede hat in jeder Form einen Zeugen (§4). Es bleiben also genau acht. Trägt.

**hergeleitet (Prosa)** — Gegenprobe (§5): Die Aufzählung findet je Form genau die folgenden Paare aus R-Typ und Signatur:

- R={v,w}: die acht Signaturen D₈.
- R={u,neu}: genau (3,5), (4,4), (4,5), (5,5), wie BF §1.3 sagt.

Ohne den Belegungstest, also mit BC1 allein, bleiben alle zehn. Als Kontrolle habe ich nach der Beschreibung in OT §1 zwei Verteilungen mit (3,4) gebaut, mit R={v,w} und der neuen A-Abweichung in den beiden möglichen Lagen. Dazu kommt die (3,3)-Verteilung aus OT §1 mit R={v,s}. Keine der drei hat eine zulässige Belegung.

**hergeleitet (Prosa)** — Die Slotformen in BF §1.2 stimmen: G, X, Y, Z an A und G, X′, Y′, Z′ an B sind alle Formen mit a∈{w,neu}, p∈{u,v} bzw. b∈{v,neu}, q∈{u,w}. Eine Zweiergruppe an P_v muss w enthalten und v meiden. An A kommt dafür nur X in Frage, an B nur Y′. An P_w kommen nur Y und X′ in Frage. Alle Kanten außer AB gehen durch genau eines der Zentren A, B, und AB ist gemeinsam. Also verbindet eine Zweiergruppe eine A-Kante mit einer B-Kante. AC/BC und AD/BD teilen C bzw. D und sind deshalb als Paar ausgeschlossen. Trägt.

**hergeleitet (Prosa)** — Umformulierung zu §1.2, Absatz 2. Die Aussagen zu R={v,w} stimmen. Ein skalares C mit r_C={v,w} erzwingt AC=X={u,w} und BC=X′={u,v}. Die beiden liegen an verschiedenen eigenen Punkten. Sind C und D beide skalar mit R, kann keine Zweiergruppe entstehen, und m(u)=4 verletzt ohnehin TK3. Den letzten Satz zu R={u,s} sollte man aber umformulieren. Ist C (oder D) skalar mit r=R={u,s}, so sind AC und BC (bzw. AD und BD) Ausnahmen, denn τ_{L,C}∉r_C. Sie gehen durch denselben Knoten und liegen deshalb an verschiedenen eigenen Punkten. AB ist ebenfalls Ausnahme und meidet u und s. Nach §1.3 steht AB also allein an einem eigenen Punkt. Eine der beiden Kanten müsste dorthin, Widerspruch. Der Fall ist also **ausgeschlossen**. Er fällt nicht durch die Skalarität allein, sondern durch BM2 zusammen mit dem AB-Einzelpunkt. Der Satz „ebenfalls nicht automatisch ausgeschlossen“ meint genau das, liest sich aber wie ein offener Fall.

**hergeleitet (Prosa)** — Hinweis zu (3,6), neu. Nach TK5′(3), wie BF und BC §1.1 es zitieren, schränkt der Eingang nur doppelt belegte eigene Punkte ein. Eine Einzelgruppe darf deshalb jedes Ausnahmepaar haben, wie BF sagt. Davon hängt in D₈ genau (3,6) ab. m(σ′)=6 heißt, dass alle sechs Kanten σ′ enthalten. Bei d=3 enthält die Einzelausnahme an P_σ′ also den eigenen Parameter σ′ dieses Punkts. In allen anderen Signaturen aus D₈ gibt es eine Belegung ohne eine solche Einzelausnahme. Die Aufzählung bestätigt das (Anhang B, `strict.py`): Ohne diese Lage fällt in jeder Form genau (3,6) weg. Das ist kein Fehler in BF. Es ist aber die Stelle, an der ein späterer Satz über eine einzelne Λ-Richtung am eigenen Punkt die Liste D₈ verkürzen würde.

## 3. Kontrollpunkt 3: BM3

**hergeleitet (Prosa)** — Ein häufiger Wert β, genau ein eigener Punkt P_β (OT §5). Jede Ausnahme, also jede Kante, die β meidet, markiert an P_β. Durch einen Außenknoten X und P_β geht genau eine Gerade. Also meidet in jedem Außenstern höchstens eine Kante β. Für ein skalares X folgen daraus zwei gleichwertige Fassungen:

- β∈r_X: L meidet β genau dann, wenn p_L=r_X∖β, also wenn der E-Parameter von L gleich β ist. „Höchstens eine Kante mit E-Parameter β“ ist dasselbe wie „höchstens eine Ausnahme an X“.
- β∉r_X: Wegen p_L∈r_X ist p_L≠β. L enthält β genau dann, wenn τ_{L,X}=β. „Alle Ziele bis auf höchstens eines gleich β“ ist wieder dasselbe.

Korrektur der Schreibweise: Statt „(statt des Komplements β)“ muss es „(statt β als Komplement)“ heißen. Die Zusatzaussage, eine Doppelbelegung an P_β gebe es nur zwischen außen disjunkten Ausnahmen, ist der Lagefilter aus OT §5. Trägt.

**hergeleitet (Prosa)** — Streicht BM3 bei (5) und (6) etwas? Nein. Bei m(β)=5 gibt es genau eine Ausnahme, bei m(β)=6 keine. Die Bedingung „höchstens eine Ausnahme je Stern“ ist dann leer, und die Doppelbelegungsregel greift nicht. Bei (4) gibt es zwei Ausnahmen. BM3 verlangt dann, dass sie in verschiedenen Sternen liegen, also außen disjunkt sind. Das ist wörtlich der Lagefilter. Gegenprobe (§5): In keiner Form und in keiner der 6496 Verteilungen weichen BM3 und der Lagefilter voneinander ab. Die Aussage von BF „wiederholt bzw. formuliert den Lagefilter lokal“ stimmt also. Trägt.

**hergeleitet (Prosa)** — Randbemerkung zu OT §5, nicht zu BF. OT nennt für ein einziges häufiges v mit m(v)=4 die Fälle (3,0,0,·) und (2,1,1,0). Aus a+c=3, a+b≥3 und b+f≤1 folgt aber auch (a,b,c,f)=(3,1,0,0). Der Schluss ändert sich nicht. Bei c=0 meiden beide B-Slots den Wert v, die beiden Ausnahmen teilen also B, wie OT für (3,0,0,·) sagt. Die Übernahme „(4) nur bei β=v mit (2,1,1,0)“ in BF §2 bleibt richtig.

## 4. Kontrollpunkt 4: Lokale Zeugen

**hergeleitet (Prosa)** — Geprüft wurde jeder Zeuge in jeder Form, für die BF ihn angibt, auf diese Punkte:

1. Slotregel nach TC1/EI: p∈r_X, τ_{L,X}∉r_X, drei verschiedene Parameter je Kante.
2. Die drei TC1-Formeln für m(u), m(v), m(w).
3. TK3: Höchstens zwei Werte erreichen m≥3, und das sind die genannten.
4. Bei zwei Werten BM1, BC1 und eine Belegung nach TK5′(2),(3). Bei einem Wert TC4 mit Lagefilter und BM3.
5. Die TK2-Ranggrenze 3 mit der in BF genannten Wahl der ausgeblendeten Kanten.

TC2 ist bei K₄−e(A) über die Teilkomponente BCD bzw. die ganze Komponente mit gelöschter BC eingehalten (OT §3). TC3 gilt für K₄−e mit Blatt an C und ist hier leer. Ergebnis:

| Zeuge (BF) | (a,b,c,f) | Ausnahmen | Belegung | Rang (K₂ / K₃ / K₄−e(A)) |
|---|---|---|---|---|
| {v,w}: (3,5) | (1,2,1,2) | A₁, A₃, B₁ | A₃/B₁ an P_v, A₁ an P_w | 3 / 3 / 3 |
| (3,6) | (1,2,1,3) | A₁, A₃, B₁ | ebenso; A₁={u,w} einzeln an P_w | 3 / 3 / 3 |
| (4,4) | (2,1,1,2) | A₁, B₁ | je einzeln | 3 / 3 / 3 |
| (4,5) | (1,2,2,2) | A₁, A₂ | je einzeln | 2 / 3 / 3 |
| (4,6) | (1,2,2,3) | A₁, A₂ | je einzeln | 2 / 3 / 3 |
| (5,5) | (2,2,2,2) | A₁ | einzeln | 2 / 3 / 3 |
| (5,6) | (2,2,2,3) | A₁ | einzeln | 2 / 3 / 3 |
| (6,6) | (3,2,2,3) | — | — | 2 / 3 / 3 |
| {u,s}: (5,5) | (0,0,0,0) | AB | einzeln | 2 / 3 / 3 |
| (4,4), B₁={w,t} | (0,1,0,0) | AB, B₁ | je einzeln | 3 / 3 / 3 |
| (4,5), B₁={w,s} | (0,1,0,0) | AB, B₁ | je einzeln | 2 / 3 / 3 |
| (3,5), A₃={v,s}, B₁={w,s} | (1,1,0,0) | AB, A₃, B₁ | A₃/B₁ an P_u, AB an P_s | 2 / 3 / 3 |
| β=v, m=4 | (2,1,1,0) | A₃, B₂ | an P_v, außen disjunkt | 3 / 3 / — |
| β=w, m=5 | (1,2,0,2) | eine A-Kante | an P_w | 3 / 3 / 3 |
| β=w, m=6 | (1,2,0,3) | — | — | 3 / 3 / 3 |
| β=v, m=5 | (2,1,2,0) | A₃ | an P_v | 3 / 3 / — |
| β=v, m=6 | (3,0,2,0) | — | — | 3 / 3 / — |
| β=u, m=5 | (0,0,0,0) | AB | an P_u | 3 / 3 / — |
| β=u, m=5, K₄−e(A) | (0,0,1,1) | AB | an P_u | — / — / 3 |

„Rang“ ist der kleinste gefundene Rang der gestapelten TK2-Zeilen. Gesucht wurde mit der in BF angegebenen Ausblendung, über GF(2⁸), mit zwei Sätzen zufälliger Markierungsrichtungen. Beide Läufe stimmen überein. Wo BF eine Wahl offenlässt, habe ich festgelegt:

- β=w: A₁=(u,s) ist die ausgeblendete Abweichung, A₂=(v,w), A₃=(u,w).
- β=v, m=5: A₃=(u,t) trägt p=u.

Jede andere zulässige Wahl ergibt denselben Rangschluss. BC1 ist überall erfüllt: R ist nie r_A oder r_B. C und D haben Grad 2, BC1 greift dort nicht. Trägt.

**hergeleitet (Prosa)** — Einzelbeobachtungen:

- Belegung von (3,6): In K₃ und K₄−e(A) gibt es genau eine zulässige Belegung, in K₂ zwei. Beide enthalten eine Einzelausnahme {u,w} an P_w (§2, Hinweis).
- Zeugen von §1.3 in K₄−e(A): Die A-Ausnahme ist nur {v,s}, wie BF verlangt. Gegenprobe (Anhang B, `sweep_us.py`): Unter allen Verteilungen von K₄−e(A) mit R={u,neu}, die den Belegungstest bestehen, findet die Rangsuche Rang ≤3 nur ohne A-Ausnahme oder mit A-Ausnahme {v,s}. Bei {u,neu}, {u,w}, {v,neu} und {v,w} bleibt der gefundene Rang über 3. Die Suche läuft nur über eine Kandidatenmenge. Das stützt die Prosa von BF §1.3 also, beweist sie aber nicht. Die Prosa selbst trägt. Den von BF genannten Fall „gelöschte BD“ hat OT §3 nur für BC ausgeschrieben. Er ist symmetrisch: Ohne BD gibt TC2 an A die Gleichheit auf AB, AC, an B auf AB, BC und an C auf AC, BC. Das ergibt das Dreieck ABC mit {v,w}, {u,w}, {u,v} und drei Ausnahmen, von denen AC und BC den Knoten C teilen.
- Zeuge β=u in K₄−e(A): Am D-Knoten tragen beide Richtungen das Eigenpolynom (x+v)(x+w). D ist dort also skalar mit r_D={v,w}. Das ist zulässig, denn D hat Grad 2 und es gibt nur einen eigenen E-Parameter. Wesentlich ist das frei wählbare Verhältnis η_AD:η_BD am D-Knoten. Mit allgemeinem k_D bleibt der gefundene Rang bei 4. Die Suche über ganz P¹(F₂₅₆) am D-Knoten findet Rang 3. Das entspricht der Determinante α₁β₂γ₁+α₂β₁γ₂ in Charakteristik 2.
- Gegenkontrolle der Rangsuche: Beim Zeugen (3,5) in K₄−e(A) ohne jede Ausblendung ergibt sich Rang 6. Die Ausblendungen in BF sind also tatsächlich nötig, und die Suche ist nicht leer.

**hergeleitet (Prosa)** — Die geometrische Skizze in BF §1.2 (E durch den Schnittpunkt von A₃ und B₁ und durch einen Punkt auf A₁) ist ein Inzidenzschema. Sie ist mit TK5′ verträglich: A₁ und A₃ gehen durch A und treffen E deshalb in verschiedenen Punkten. Wie BF selbst sagt, ist sie keine Realisierung des Blocksystems. Ich habe sie nicht weiter untersucht.

## 5. Rechenblock

**hergeleitet (Prosa)** — Was gerechnet wird (Anhang A):

- `bmcheck.py`: Für jeden Zeugen aus BF werden Paare, Häufigkeiten, TC1, TK3, BM1, BC1 und alle Belegungen nach TK5′(2),(3) bzw. TC4/BM3 berechnet. Dazu kommt die TK2-Rangsuche. Danach werden alle Slotverteilungen nach TC1 aufgezählt, die neuen Werte kanonisch nummeriert. Für jede Form werden die Paare aus R-Typ und Signatur nach BC1 allein und nach dem Belegungstest gesammelt. Außerdem werden BM3 und der Lagefilter verglichen.
- `sweep_us.py`: Rangsuche für alle Verteilungen von K₄−e(A) mit R={u,neu}, die den Belegungstest bestehen.
- `strict.py`: Belegungstest mit dem zusätzlichen Verbot einer Einzelausnahme, deren Paar den Parameter ihres Punkts enthält.

TK2-Modell wie in OT §0 und §6: An jedem Zweierblock X liefert die Kante L die Spalte η_{L,X}(1,τ_{L,X}), mit η_{L,X}=φ_{L,X}(k_X) für zufällige, paarweise verschiedene projektive Richtungen φ_{L,X}. Blätter liefern keine Zeile. Gefordert ist ein Rang ≤3. Kandidaten für k_X sind die Kerne der φ_{L,X} (also das Ausblenden von L) und zwei Zufallsvektoren. Am D-Knoten des Zeugen β=u wird ganz P¹(F₂₅₆) durchsucht. **Charakteristik 2:** GF(2⁸) mit dem Polynom x⁸+x⁴+x³+x²+1, Summe statt Differenz.

**hergeleitet (Prosa)** — Ergebnis (Anhang B):

- Alle Zeugen bestehen alle Prüfungen der Liste in §4.
- Es gibt 6496 kanonische Verteilungen. Ohne Belegungstest bleiben je Form alle zehn Zweiersignaturen. Mit dem Test bleiben bei R={v,w} genau D₈ und bei R={u,neu} genau (3,5), (4,4), (4,5), (5,5). Kein anderes R kommt durch.
- BM3 und der Lagefilter stimmen in jeder Form auf jeder Verteilung überein.
- Rein kombinatorisch bleiben bei einem häufigen Wert (u,5), (v,4), (v,5), (v,6), (w,5) und (w,6). Die Einschränkung von K₄−e(A) auf (5) bei u oder w und (6) bei w kommt aus TC2 (OT §3) und wird hier nicht neu gerechnet.
- Unter dem Zusatzverbot aus `strict.py` fällt in jeder Form genau (3,6).

**offen** — Grenzen der Rechnung:

- Die Rangsuche ist nur für die Zeugen ein Nachweis (Existenz). Für die Sweep-Fälle mit gefundenem Rang über 3 ist sie kein Ausschluss.
- Die Richtungen sind zufällig. Die Kopplung der Skalen aus der Fernvektor-Kontraktion, die E-Pfade und die Bedingungen an k sind nicht modelliert.
- Die Belegungsprüfung kodiert TK5′(2),(3) so, wie BF und BC sie zitieren. Sie ist nur so gut wie dieser Eingang.

## 6. Bilanz

**hergeleitet (Prosa)** — BM1–BM3 tragen, ebenso die lokalen Zeugen. Korrekturen:

- Die Schreibweise in BM3 („statt β als Komplement“).
- Der letzte Satz von §1.2, Absatz 2: Ein skalares C oder D mit r=R={u,s} ist durch BM2 und den AB-Einzelpunkt ausgeschlossen.

Neu sind zwei Hinweise. (3,6) hängt als einzige Signatur aus D₈ an einer Einzelausnahme, deren Paar den Parameter ihres eigenen Punkts enthält. Die Fallliste von OT §5 für β=v, m=4 lässt (3,1,0,0) aus, mit demselben Ergebnis.

**offen** — Unverändert offen bleibt, was BF §3 benennt: Die Belegungs- und Quotientenschemata, die BM1–BM3 übrig lassen, müssen mit demselben k∈ker B, ρ=3, den vollen E- und Defektpfaden und den RE1-Polynomen unverträglich gemacht werden. Keine der drei Formen ist durch diese Gegenlesung erledigt. Kein Statuswechsel.

## Anhang A: Code

### `bmcheck.py`

```python
#!/usr/bin/env python3
"""Check the local witnesses and the occupancy tests BM1-BM3 of
chatgpt-a9-bc1-drei-formen.md on symbolic values, plus a TK2 rank search
over GF(2^8) with random marking directions (characteristic 2)."""
import itertools, random, sys

# ------------------------------------------------------------ GF(2^8)
POLY = 0x11D
EXP = [0] * 512
LOG = [0] * 256
x = 1
for i in range(255):
    EXP[i] = x
    LOG[x] = i
    x <<= 1
    if x & 0x100:
        x ^= POLY
for i in range(255, 512):
    EXP[i] = EXP[i - 255]

def mul(a, b):
    if a == 0 or b == 0:
        return 0
    return EXP[LOG[a] + LOG[b]]

def inv(a):
    return EXP[255 - LOG[a]]

def rank(rows):
    m = [list(r) for r in rows if any(r)]
    rk, ncol = 0, (len(m[0]) if m else 0)
    for c in range(ncol):
        piv = next((i for i in range(rk, len(m)) if m[i][c]), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        iv = inv(m[rk][c])
        m[rk] = [mul(iv, e) for e in m[rk]]
        for i in range(len(m)):
            if i != rk and m[i][c]:
                f = m[i][c]
                m[i] = [e ^ mul(f, p) for e, p in zip(m[i], m[rk])]
        rk += 1
    return rk

# ------------------------------------------------------------ forms
# edge name -> (A-side node, other node); slots A1..A3 at A, B1..B2 at B
FORMS = {
    'K2':   {'AB': ('A', 'B'), 'A1': ('A', 'Z1'), 'A2': ('A', 'Z2'), 'A3': ('A', 'Z3'),
             'B1': ('B', 'Z4'), 'B2': ('B', 'Z5')},
    'K3':   {'AB': ('A', 'B'), 'A1': ('A', 'C'), 'A2': ('A', 'Z1'), 'A3': ('A', 'Z2'),
             'B1': ('B', 'C'), 'B2': ('B', 'Z3')},
    'K4eA': {'AB': ('A', 'B'), 'A1': ('A', 'C'), 'A2': ('A', 'D'), 'A3': ('A', 'Z'),
             'B1': ('B', 'C'), 'B2': ('B', 'D')},
}
EDGES = ['AB', 'A1', 'A2', 'A3', 'B1', 'B2']
rA, rB = {'u', 'v'}, {'u', 'w'}

def params(slots):
    """slots: A_i -> (p, a), B_j -> (q, b).  Returns per edge the dict
    {endpoint-role: tau} with roles 'X' (centre), 'Y' (other end), 'E'."""
    P = {'AB': {'A': 'w', 'B': 'v', 'E': 'u'}}
    for e in ['A1', 'A2', 'A3']:
        p, a = slots[e]
        assert p in rA and a not in rA, (e, p, a)
        P[e] = {'A': a, 'Y': p, 'E': (rA - {p}).pop()}
    for e in ['B1', 'B2']:
        q, b = slots[e]
        assert q in rB and b not in rB, (e, q, b)
        P[e] = {'B': b, 'Y': q, 'E': (rB - {q}).pop()}
    for e in EDGES:
        assert len(set(P[e].values())) == 3, (e, P[e])   # FE: three distinct
    return P

def outer_pair(P, e):
    return frozenset(v for k, v in P[e].items() if k != 'E')

def freq(P):
    m = {}
    for e in EDGES:
        for t in outer_pair(P, e):
            m[t] = m.get(t, 0) + 1
    return m

def tc1(slots):
    a = sum(slots[e][0] == 'v' for e in ['A1', 'A2', 'A3'])
    b = sum(slots[e][0] == 'w' for e in ['B1', 'B2'])
    c = sum(slots[e][1] == 'v' for e in ['B1', 'B2'])
    f = sum(slots[e][1] == 'w' for e in ['A1', 'A2', 'A3'])
    return (a, b, c, f), {'u': 5 - a - b, 'v': 1 + a + c, 'w': 1 + b + f}

def outer_nodes(form, e):
    return set(FORMS[form][e])

# ------------------------------------------------------------ TK5' placement
def placements_two(form, P, R):
    """All assignments of the exceptions (pair != R) to the two own points
    P_s, s in R, obeying TK5'(2),(3): capacity 2, a pair at P_s has distinct
    outer pairs that contain the other own value and avoid s, and two lines
    on one own point share no outer node (else they coincide)."""
    s1, s2 = sorted(R)
    exc = [e for e in EDGES if outer_pair(P, e) != R]
    res = []
    for assign in itertools.product([s1, s2], repeat=len(exc)):
        ok = True
        for s in (s1, s2):
            grp = [e for e, t in zip(exc, assign) if t == s]
            if len(grp) > 2:
                ok = False; break
            if len(grp) == 2:
                o = next(iter(R - {s}))
                p1, p2 = outer_pair(P, grp[0]), outer_pair(P, grp[1])
                if p1 == p2 or not (o in p1 and o in p2) or s in p1 or s in p2:
                    ok = False; break
                if outer_nodes(form, grp[0]) & outer_nodes(form, grp[1]):
                    ok = False; break
        if ok:
            res.append(dict(zip(exc, assign)))
    return exc, res

def placement_one(form, P, beta):
    exc = [e for e in EDGES if beta not in outer_pair(P, e)]
    if len(exc) > 2:
        return exc, False
    if len(exc) == 2 and outer_nodes(form, exc[0]) & outer_nodes(form, exc[1]):
        return exc, False
    return exc, True

def bm3(form, P, beta):
    """BM3 as stated: per outer star at most one edge avoids beta; for a
    scalar centre X: beta in r_X -> at most one edge with E-parameter beta;
    beta not in r_X -> all targets tau_{L,X} but at most one equal beta."""
    nodes = {n for e in EDGES for n in FORMS[form][e]}
    for n in nodes:
        star = [e for e in EDGES if n in FORMS[form][e]]
        if sum(beta not in outer_pair(P, e) for e in star) > 1:
            return False
    for X, r in (('A', rA), ('B', rB)):
        star = [e for e in EDGES if X in FORMS[form][e]]
        if beta in r:
            if sum(P[e]['E'] == beta for e in star) > 1:
                return False
        else:
            if sum(P[e][X] != beta for e in star) > 1:
                return False
    return True

def bc1(form, P, R):
    # scalar centres with >= 3 markings: A (deg 4), B (deg 3)
    return R != frozenset(rA) and R != frozenset(rB)

# ------------------------------------------------------------ TK2 rank
def tau_at(form, P, e, node):
    a, y = FORMS[form][e]
    if e == 'AB':
        return P[e][node]
    if node in ('A', 'B'):
        return P[e][node]
    return P[e]['Y']

def two_dim_nodes(form):
    return sorted({n for e in EDGES for n in FORMS[form][e] if not n.startswith('Z')})

def setup_field(form, P, seed):
    rnd = random.Random(seed)
    vals = sorted({t for e in EDGES for t in P[e].values()})
    fv = dict(zip(vals, rnd.sample(range(1, 256), len(vals))))
    phi = {}
    for n in two_dim_nodes(form):
        used = set()
        for e in EDGES:
            if n in FORMS[form][e]:
                while True:
                    d = (1, rnd.randrange(256))       # projective direction
                    if d[1] not in used:
                        used.add(d[1]); break
                phi[(e, n)] = d
    return fv, phi, rnd

def rows_at(form, P, fv, phi, n, k):
    star = [e for e in EDGES if n in FORMS[form][e]]
    eta = {e: mul(phi[(e, n)][0], k[0]) ^ mul(phi[(e, n)][1], k[1]) for e in star}
    r1 = [eta.get(e, 0) for e in EDGES]
    r2 = [mul(fv[tau_at(form, P, e, n)], eta[e]) if e in star else 0 for e in EDGES]
    return [r1, r2], [e for e in star if eta[e] == 0]

def kill_vec(d):
    # k with d0*k0 + d1*k1 = 0  (characteristic 2)
    return (d[1], d[0])

def rank_search(form, P, seed, forced=None, full_p1=()):
    """Minimum stacked rank over candidate k_X: kernels of each phi (one
    invisible edge), two random vectors; nodes in full_p1 run over all of
    P^1(F_256).  forced: node -> edge to make invisible (stated choice)."""
    fv, phi, rnd = setup_field(form, P, seed)
    cand = {}
    for n in two_dim_nodes(form):
        if forced and n in forced:
            cand[n] = [kill_vec(phi[(forced[n], n)])]
            continue
        if n in full_p1:
            cand[n] = [(1, t) for t in range(256)] + [(0, 1)]
            continue
        c = [kill_vec(phi[(e, n)]) for e in EDGES if n in FORMS[form][e]]
        c += [(1, rnd.randrange(1, 256)) for _ in range(2)]
        cand[n] = c
    nodes = list(cand)
    best, arg = 99, None
    for ks in itertools.product(*(cand[n] for n in nodes)):
        rows = []
        for n, k in zip(nodes, ks):
            rows += rows_at(form, P, fv, phi, n, k)[0]
        r = rank(rows)
        if r < best:
            best = r
            arg = {n: rows_at(form, P, fv, phi, n, k)[1] for n, k in zip(nodes, ks)}
            if best <= 3 and not full_p1:
                break
    return best, arg

# ------------------------------------------------------------ witnesses
G, X, Y, Z = ('v', 'w'), ('u', 'w'), ('v', 's'), ('u', 's')
Gb, Xb, Yb, Zb = ('w', 'v'), ('u', 'v'), ('w', 't'), ('u', 't')

def fill(**kw):
    d = {'A1': G, 'A2': G, 'A3': G, 'B1': Gb, 'B2': Gb}
    d.update(kw)
    return d

TWO_VW = {
    (3, 5): fill(A3=X, B1=Yb, A1=Z),
    (3, 6): fill(A3=X, B1=Yb, A1=X),
    (4, 4): fill(A1=Z, B1=Zb),
    (4, 5): fill(A1=Z, A2=X),
    (4, 6): fill(A1=X, A2=X),
    (5, 5): fill(A1=Z),
    (5, 6): fill(A1=X),
    (6, 6): fill(),
}
US = ('u', 's')
def fill_us(**kw):
    d = {'A1': US, 'A2': US, 'A3': US, 'B1': US, 'B2': US}
    d.update(kw)
    return d
TWO_US = {
    (5, 5): fill_us(),
    (4, 4): fill_us(B1=('w', 't')),
    (4, 5): fill_us(B1=('w', 's')),
    (3, 5): fill_us(A3=('v', 's'), B1=('w', 's')),
}
ONE = {
    ('v', 4, 'K2K3'): {'A1': ('v', 's'), 'A2': ('v', 's'), 'A3': ('u', 't'),
                       'B1': ('w', 'v'), 'B2': ('u', 'z')},
    ('w', 5, 'all'):  {'A1': ('u', 's'), 'A2': ('v', 'w'), 'A3': ('u', 'w'),
                       'B1': ('w', 't'), 'B2': ('w', 'z')},
    ('w', 6, 'all'):  {'A1': ('u', 'w'), 'A2': ('v', 'w'), 'A3': ('u', 'w'),
                       'B1': ('w', 't'), 'B2': ('w', 'z')},
    ('v', 5, 'K2K3'): {'A1': ('v', 's'), 'A2': ('v', 's'), 'A3': ('u', 't'),
                       'B1': ('w', 'v'), 'B2': ('u', 'v')},
    ('v', 6, 'K2K3'): {'A1': ('v', 's'), 'A2': ('v', 's'), 'A3': ('v', 't'),
                       'B1': ('u', 'v'), 'B2': ('u', 'v')},
    ('u', 5, 'K2K3'): {'A1': ('u', 's'), 'A2': ('u', 's'), 'A3': ('u', 't'),
                       'B1': ('u', 'z'), 'B2': ('u', 'z')},
    # K4-e(A): A1=AC, A2=AD, A3=AZ, B1=BC, B2=BD
    ('u', 5, 'K4eA'): {'A1': ('u', 's'), 'A2': ('u', 'w'), 'A3': ('u', 't'),
                       'B1': ('u', 'z'), 'B2': ('u', 'v')},
}

# stated invisibility schemes of the file (centre -> invisible edge)
def scheme_two(form, slots, R):
    P = params(slots)
    f = {}
    # A: hide the single deviating target if any (vw case), AB in us case
    tA = [e for e in ['AB', 'A1', 'A2', 'A3'] if P[e]['A'] != ('w' if R == {'v', 'w'} else 's')]
    assert len(tA) <= 1, tA
    if tA:
        f['A'] = tA[0]
    if form in ('K3', 'K4eA'):
        f['C'] = 'A1'
        f['B'] = 'AB'
    if form == 'K4eA':
        f['D'] = 'A2'
    return f

def main():
    seeds = [11, 23]
    out = []
    def say(*a):
        s = ' '.join(str(t) for t in a)
        out.append(s); print(s)

    say('== two frequent values, R={v,w}')
    for sig, slots in TWO_VW.items():
        P = params(slots)
        m = freq(P)
        abcf, tm = tc1(slots)
        hot = sorted(t for t in m if m[t] >= 3)
        R = frozenset(hot)
        assert R == {'v', 'w'}, hot
        got = tuple(sorted(m[t] for t in hot))
        assert got == sig, (sig, got)
        assert all(m.get(k, 0) == tm[k] for k in 'uvw'), (m, tm)
        for form in FORMS:
            exc, pl = placements_two(form, P, R)
            per_node = max(sum(1 for e in exc if n in FORMS[form][e]) for n in 'AB')
            rk = []
            for sd in seeds:
                rk.append(rank_search(form, P, sd, forced=scheme_two(form, slots, {'v', 'w'}))[0])
            say(f'{sig} {form}: abcf={abcf} TK3 ok, exc={exc}, '
                f'BM1 max/centre={per_node}, placements={len(pl)}, '
                f'BC1={bc1(form, P, R)}, rank(stated scheme)={rk}')
            if pl:
                say('    e.g.', pl[0])

    say('== two frequent values, R={u,s}')
    for sig, slots in TWO_US.items():
        P = params(slots)
        m = freq(P)
        abcf, tm = tc1(slots)
        hot = sorted(t for t in m if m[t] >= 3)
        R = frozenset(hot)
        assert R == {'u', 's'}, hot
        got = tuple(sorted(m[t] for t in hot))
        assert got == sig, (sig, got)
        assert all(m.get(k, 0) == tm[k] for k in 'uvw')
        for form in FORMS:
            exc, pl = placements_two(form, P, R)
            per_node = max(sum(1 for e in exc if n in FORMS[form][e]) for n in 'AB')
            rk = [rank_search(form, P, sd, forced=scheme_two(form, slots, {'u', 's'}))[0] for sd in seeds]
            Aexc = [outer_pair(P, e) for e in ['A1', 'A2', 'A3'] if e in exc]
            say(f'{sig} {form}: abcf={abcf}, exc={exc}, BM1 max/centre={per_node}, '
                f'placements={len(pl)}, BC1={bc1(form, P, R)}, rank={rk}, A-exc={[sorted(p) for p in Aexc]}')
            if pl:
                say('    e.g.', pl[0])

    say('== one frequent value')
    for (beta, mb, forms), slots in ONE.items():
        P = params(slots)
        m = freq(P)
        abcf, tm = tc1(slots)
        hot = sorted(t for t in m if m[t] >= 3)
        assert hot == [beta] and m[beta] == mb, (hot, m)
        assert all(m.get(k, 0) == tm[k] for k in 'uvw')
        fl = {'K2K3': ['K2', 'K3'], 'all': ['K2', 'K3', 'K4eA'], 'K4eA': ['K4eA']}[forms]
        for form in fl:
            exc, ok = placement_one(form, P, beta)
            b3 = bm3(form, P, beta)
            # stated schemes
            if (beta, mb) in (('v', 4), ('v', 5), ('v', 6), ('u', 5)) and form != 'K4eA':
                forced = {'A': 'A3', 'B': 'B2'}
                if form == 'K3':
                    forced['C'] = 'A1'
                full = ()
            elif beta == 'w':
                hid = [e for e in ['AB', 'A1', 'A2', 'A3'] if P[e]['A'] != 'w']
                forced = {'A': hid[0]} if hid else {}
                if form in ('K3', 'K4eA'):
                    forced.update({'C': 'A1', 'B': 'AB'})
                if form == 'K4eA':
                    forced['D'] = 'A2'
                full = ()
            else:   # K4eA, u, m=5: BC hidden at B and C, AZ at A, D free ratio
                forced = {'A': 'A3', 'B': 'B1', 'C': 'B1'}
                full = ('D',)
            rk = [rank_search(form, P, sd, forced=forced, full_p1=full)[0] for sd in seeds]
            say(f'{beta}^{mb} {form}: abcf={abcf}, exc={exc}, TC4/Lagefilter={ok}, '
                f'BM3={b3}, rank(stated)={rk}')

    # -------------------------------------------------------- controls
    say('== controls')
    # (3,4) and (3,3) TC witnesses must fail BM1/BM2
    w34a = {'A1': G, 'A2': ('u', 'w'), 'A3': ('v', 's'), 'B1': ('w', 't'), 'B2': ('u', 'z')}
    w34b = {'A1': G, 'A2': G, 'A3': ('u', 's'), 'B1': ('w', 't'), 'B2': ('u', 'z')}
    w33 = {'A1': ('v', 's'), 'A2': ('v', 's'), 'A3': ('u', 's'), 'B1': ('w', 't'), 'B2': ('u', 'z')}
    for name, sl in (('(3,4)a', w34a), ('(3,4)b', w34b), ('(3,3)', w33)):
        P = params(sl); m = freq(P)
        hot = frozenset(t for t in m if m[t] >= 3)
        exc, pl = placements_two('K2', P, hot)
        say(f'{name}: m={dict(sorted(m.items()))}, R={sorted(hot)}, exc={exc}, '
            f'placements K2={len(pl)}')
    # stated scheme vs. no invisibility: rank must rise (test not vacuous)
    P = params(TWO_VW[(3, 5)])
    fv, phi, rnd = setup_field('K4eA', P, 11)
    rows = []
    for n in two_dim_nodes('K4eA'):
        rows += rows_at('K4eA', P, fv, phi, n, (1, rnd.randrange(1, 256)))[0]
    say('(3,5) K4eA generic k (no hiding): rank', rank(rows))
    P = params(ONE[('u', 5, 'K4eA')])
    say('u^5 K4eA with D generic instead of free ratio: rank',
        rank_search('K4eA', P, 11, forced={'A': 'A3', 'B': 'B1', 'C': 'B1'}, full_p1=())[0],
        '(candidate set for D: kernels + random only)')

    # -------------------------------------------------------- full enumeration of BM1/BM2
    say('== enumeration of all TC1 slot distributions (combinatorics only)')
    newpool = ['n1', 'n2', 'n3', 'n4', 'n5']
    def canon(slots):
        ren, nxt = {}, 0
        outl = {}
        for e in ['A1', 'A2', 'A3', 'B1', 'B2']:
            p, t = slots[e]
            if t.startswith('n'):
                if t not in ren:
                    ren[t] = newpool[nxt]; nxt += 1
                t = ren[t]
            outl[e] = (p, t)
        return tuple(sorted(outl.items()))
    Aopts = [(p, t) for p in ('u', 'v') for t in ['w'] + newpool]
    Bopts = [(q, t) for q in ('u', 'w') for t in ['v'] + newpool]
    seen = set()
    stats = {f: {} for f in FORMS}
    one_stats = {f: {} for f in FORMS}
    for combo in itertools.product(Aopts, Aopts, Aopts, Bopts, Bopts):
        slots = dict(zip(['A1', 'A2', 'A3', 'B1', 'B2'], combo))
        c = canon(slots)
        if c in seen:
            continue
        seen.add(c)
        slots = dict(c)
        P = params(slots); m = freq(P)
        hot = sorted(t for t in m if m[t] >= 3)
        if len(hot) > 2 or not hot:
            continue
        if len(hot) == 2:
            R = frozenset(hot)
            sig = tuple(sorted(m[t] for t in hot))
            rtype = 'vw' if R == {'v', 'w'} else ('u+new' if 'u' in R and not (R & {'v', 'w'}) else 'other:' + ''.join(sorted(t[0] for t in R)))
            for form in FORMS:
                exc, pl = placements_two(form, P, R)
                key = (rtype, sig, 'BC1' if bc1(form, P, R) else 'notBC1', bool(pl))
                stats[form][key] = stats[form].get(key, 0) + 1
        else:
            beta = hot[0]
            for form in FORMS:
                exc, ok = placement_one(form, P, beta)
                b3 = bm3(form, P, beta)
                key = (beta, m[beta], ok, b3)
                one_stats[form][key] = one_stats[form].get(key, 0) + 1
    say('distributions (canonical):', len(seen))
    for form in FORMS:
        surv = sorted({(k[0], k[1]) for k, n in stats[form].items() if k[3]})
        bc1only = sorted({k[1] for k, n in stats[form].items() if k[2] == 'BC1'})
        say(f'{form}: signatures passing BC1 literally: {bc1only}')
        say(f'{form}: (R-type, signature) passing BM1+BM2 placement: {surv}')
        bad = [k for k in stats[form] if k[3] and k[0] not in ('vw', 'u+new')]
        say(f'{form}: placements with R outside {{v,w}},{{u,new}}: {bad}')
        mism = [k for k in one_stats[form] if k[2] != k[3]]
        say(f'{form}: one-value cases where BM3 and TC4-Lagefilter differ: {mism}')
        say(f'{form}: one-value (beta,m) passing: '
            f'{sorted({(k[0], k[1]) for k in one_stats[form] if k[2]})}')
    with open(sys.argv[1] if len(sys.argv) > 1 else '/dev/null', 'w') as fh:
        fh.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
```

### `sweep_us.py`

```python
#!/usr/bin/env python3
"""Sweep: K4-e(A), two frequent values R={u,new}, all canonical slot
distributions passing the BM1/BM2 placement; TK2 rank search with candidate
k_X (kernels of each marking functional + two random) at every node.
Non-exhaustive: an upper bound for the minimum rank only."""
import itertools, sys
sys.path.insert(0, '.')
import bmcheck as M

newpool = ['n1', 'n2', 'n3', 'n4', 'n5']
Aopts = [(p, t) for p in ('u', 'v') for t in ['w'] + newpool]
Bopts = [(q, t) for q in ('u', 'w') for t in ['v'] + newpool]
seen = set(); res = {}
for combo in itertools.product(Aopts, Aopts, Aopts, Bopts, Bopts):
    slots = dict(zip(['A1', 'A2', 'A3', 'B1', 'B2'], combo))
    ren, nxt, out = {}, 0, {}
    for e in ['A1', 'A2', 'A3', 'B1', 'B2']:
        p, t = slots[e]
        if t.startswith('n'):
            if t not in ren:
                ren[t] = newpool[nxt]; nxt += 1
            t = ren[t]
        out[e] = (p, t)
    c = tuple(sorted(out.items()))
    if c in seen: continue
    seen.add(c)
    slots = dict(c); P = M.params(slots); m = M.freq(P)
    hot = sorted(t for t in m if m[t] >= 3)
    if len(hot) != 2 or 'u' not in hot or set(hot) & {'v', 'w'}: continue
    R = frozenset(hot)
    exc, pl = M.placements_two('K4eA', P, R)
    if not pl: continue
    s = next(iter(R - {'u'}))
    aexc = tuple(sorted(tuple(sorted(M.outer_pair(P, e))) for e in ['A1', 'A2', 'A3'] if e in exc))
    aexc = tuple(tuple('s' if x == s else ('new' if x.startswith('n') else x) for x in p) for p in aexc)
    rk = min(M.rank_search('K4eA', P, sd)[0] for sd in (11, 23))
    key = (aexc, rk <= 3)
    res[key] = res.get(key, 0) + 1
for k in sorted(res): print(k, res[k])
```

### `strict.py`

```python
#!/usr/bin/env python3
"""Sensitivity: which D8 signatures need a single exception at P_s whose
outer pair contains s?  Re-run the BM2 placement with that forbidden."""
import itertools, sys
sys.path.insert(0, '.')
import bmcheck as M

def placements_strict(form, P, R):
    exc, pl = M.placements_two(form, P, R)
    good = []
    for a in pl:
        ok = True
        for s in R:
            grp = [e for e in exc if a[e] == s]
            if len(grp) == 1 and s in M.outer_pair(P, grp[0]):
                ok = False
        if ok: good.append(a)
    return good

newpool = ['n1', 'n2', 'n3', 'n4', 'n5']
Aopts = [(p, t) for p in ('u', 'v') for t in ['w'] + newpool]
Bopts = [(q, t) for q in ('u', 'w') for t in ['v'] + newpool]
seen = set(); loose = {f: set() for f in M.FORMS}; strict = {f: set() for f in M.FORMS}
for combo in itertools.product(Aopts, Aopts, Aopts, Bopts, Bopts):
    slots = dict(zip(['A1', 'A2', 'A3', 'B1', 'B2'], combo))
    ren, nxt, out = {}, 0, {}
    for e in ['A1', 'A2', 'A3', 'B1', 'B2']:
        p, t = slots[e]
        if t.startswith('n'):
            if t not in ren: ren[t] = newpool[nxt]; nxt += 1
            t = ren[t]
        out[e] = (p, t)
    c = tuple(sorted(out.items()))
    if c in seen: continue
    seen.add(c)
    P = M.params(dict(c)); m = M.freq(P)
    hot = sorted(t for t in m if m[t] >= 3)
    if len(hot) != 2: continue
    R = frozenset(hot); sig = tuple(sorted(m[t] for t in hot))
    for f in M.FORMS:
        if M.placements_two(f, P, R)[1]: loose[f].add(sig)
        if placements_strict(f, P, R): strict[f].add(sig)
for f in M.FORMS:
    print(f, 'loose-only:', sorted(loose[f] - strict[f]))
```

## Anhang B: Rohausgabe

### `python3 bmcheck.py`

```
== two frequent values, R={v,w}
(3, 5) K2: abcf=(1, 2, 1, 2) TK3 ok, exc=['A1', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'w', 'A3': 'v', 'B1': 'v'}
(3, 5) K3: abcf=(1, 2, 1, 2) TK3 ok, exc=['A1', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'w', 'A3': 'v', 'B1': 'v'}
(3, 5) K4eA: abcf=(1, 2, 1, 2) TK3 ok, exc=['A1', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'w', 'A3': 'v', 'B1': 'v'}
(3, 6) K2: abcf=(1, 2, 1, 3) TK3 ok, exc=['A1', 'A3', 'B1'], BM1 max/centre=2, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'A3': 'w', 'B1': 'v'}
(3, 6) K3: abcf=(1, 2, 1, 3) TK3 ok, exc=['A1', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'w', 'A3': 'v', 'B1': 'v'}
(3, 6) K4eA: abcf=(1, 2, 1, 3) TK3 ok, exc=['A1', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'w', 'A3': 'v', 'B1': 'v'}
(4, 4) K2: abcf=(2, 1, 1, 2) TK3 ok, exc=['A1', 'B1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'B1': 'w'}
(4, 4) K3: abcf=(2, 1, 1, 2) TK3 ok, exc=['A1', 'B1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'B1': 'w'}
(4, 4) K4eA: abcf=(2, 1, 1, 2) TK3 ok, exc=['A1', 'B1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'B1': 'w'}
(4, 5) K2: abcf=(1, 2, 2, 2) TK3 ok, exc=['A1', 'A2'], BM1 max/centre=2, placements=2, BC1=True, rank(stated scheme)=[2, 2]
    e.g. {'A1': 'v', 'A2': 'w'}
(4, 5) K3: abcf=(1, 2, 2, 2) TK3 ok, exc=['A1', 'A2'], BM1 max/centre=2, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'A2': 'w'}
(4, 5) K4eA: abcf=(1, 2, 2, 2) TK3 ok, exc=['A1', 'A2'], BM1 max/centre=2, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'A2': 'w'}
(4, 6) K2: abcf=(1, 2, 2, 3) TK3 ok, exc=['A1', 'A2'], BM1 max/centre=2, placements=2, BC1=True, rank(stated scheme)=[2, 2]
    e.g. {'A1': 'v', 'A2': 'w'}
(4, 6) K3: abcf=(1, 2, 2, 3) TK3 ok, exc=['A1', 'A2'], BM1 max/centre=2, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'A2': 'w'}
(4, 6) K4eA: abcf=(1, 2, 2, 3) TK3 ok, exc=['A1', 'A2'], BM1 max/centre=2, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v', 'A2': 'w'}
(5, 5) K2: abcf=(2, 2, 2, 2) TK3 ok, exc=['A1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[2, 2]
    e.g. {'A1': 'v'}
(5, 5) K3: abcf=(2, 2, 2, 2) TK3 ok, exc=['A1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v'}
(5, 5) K4eA: abcf=(2, 2, 2, 2) TK3 ok, exc=['A1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v'}
(5, 6) K2: abcf=(2, 2, 2, 3) TK3 ok, exc=['A1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[2, 2]
    e.g. {'A1': 'v'}
(5, 6) K3: abcf=(2, 2, 2, 3) TK3 ok, exc=['A1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v'}
(5, 6) K4eA: abcf=(2, 2, 2, 3) TK3 ok, exc=['A1'], BM1 max/centre=1, placements=2, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {'A1': 'v'}
(6, 6) K2: abcf=(3, 2, 2, 3) TK3 ok, exc=[], BM1 max/centre=0, placements=1, BC1=True, rank(stated scheme)=[2, 2]
    e.g. {}
(6, 6) K3: abcf=(3, 2, 2, 3) TK3 ok, exc=[], BM1 max/centre=0, placements=1, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {}
(6, 6) K4eA: abcf=(3, 2, 2, 3) TK3 ok, exc=[], BM1 max/centre=0, placements=1, BC1=True, rank(stated scheme)=[3, 3]
    e.g. {}
== two frequent values, R={u,s}
(5, 5) K2: abcf=(0, 0, 0, 0), exc=['AB'], BM1 max/centre=1, placements=2, BC1=True, rank=[2, 2], A-exc=[]
    e.g. {'AB': 's'}
(5, 5) K3: abcf=(0, 0, 0, 0), exc=['AB'], BM1 max/centre=1, placements=2, BC1=True, rank=[3, 3], A-exc=[]
    e.g. {'AB': 's'}
(5, 5) K4eA: abcf=(0, 0, 0, 0), exc=['AB'], BM1 max/centre=1, placements=2, BC1=True, rank=[3, 3], A-exc=[]
    e.g. {'AB': 's'}
(4, 4) K2: abcf=(0, 1, 0, 0), exc=['AB', 'B1'], BM1 max/centre=2, placements=2, BC1=True, rank=[3, 3], A-exc=[]
    e.g. {'AB': 's', 'B1': 'u'}
(4, 4) K3: abcf=(0, 1, 0, 0), exc=['AB', 'B1'], BM1 max/centre=2, placements=2, BC1=True, rank=[3, 3], A-exc=[]
    e.g. {'AB': 's', 'B1': 'u'}
(4, 4) K4eA: abcf=(0, 1, 0, 0), exc=['AB', 'B1'], BM1 max/centre=2, placements=2, BC1=True, rank=[3, 3], A-exc=[]
    e.g. {'AB': 's', 'B1': 'u'}
(4, 5) K2: abcf=(0, 1, 0, 0), exc=['AB', 'B1'], BM1 max/centre=2, placements=2, BC1=True, rank=[2, 2], A-exc=[]
    e.g. {'AB': 's', 'B1': 'u'}
(4, 5) K3: abcf=(0, 1, 0, 0), exc=['AB', 'B1'], BM1 max/centre=2, placements=2, BC1=True, rank=[3, 3], A-exc=[]
    e.g. {'AB': 's', 'B1': 'u'}
(4, 5) K4eA: abcf=(0, 1, 0, 0), exc=['AB', 'B1'], BM1 max/centre=2, placements=2, BC1=True, rank=[3, 3], A-exc=[]
    e.g. {'AB': 's', 'B1': 'u'}
(3, 5) K2: abcf=(1, 1, 0, 0), exc=['AB', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank=[2, 2], A-exc=[['s', 'v']]
    e.g. {'AB': 's', 'A3': 'u', 'B1': 'u'}
(3, 5) K3: abcf=(1, 1, 0, 0), exc=['AB', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank=[3, 3], A-exc=[['s', 'v']]
    e.g. {'AB': 's', 'A3': 'u', 'B1': 'u'}
(3, 5) K4eA: abcf=(1, 1, 0, 0), exc=['AB', 'A3', 'B1'], BM1 max/centre=2, placements=1, BC1=True, rank=[3, 3], A-exc=[['s', 'v']]
    e.g. {'AB': 's', 'A3': 'u', 'B1': 'u'}
== one frequent value
v^4 K2: abcf=(2, 1, 1, 0), exc=['A3', 'B2'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
v^4 K3: abcf=(2, 1, 1, 0), exc=['A3', 'B2'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
w^5 K2: abcf=(1, 2, 0, 2), exc=['A1'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
w^5 K3: abcf=(1, 2, 0, 2), exc=['A1'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
w^5 K4eA: abcf=(1, 2, 0, 2), exc=['A1'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
w^6 K2: abcf=(1, 2, 0, 3), exc=[], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
w^6 K3: abcf=(1, 2, 0, 3), exc=[], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
w^6 K4eA: abcf=(1, 2, 0, 3), exc=[], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
v^5 K2: abcf=(2, 1, 2, 0), exc=['A3'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
v^5 K3: abcf=(2, 1, 2, 0), exc=['A3'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
v^6 K2: abcf=(3, 0, 2, 0), exc=[], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
v^6 K3: abcf=(3, 0, 2, 0), exc=[], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
u^5 K2: abcf=(0, 0, 0, 0), exc=['AB'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
u^5 K3: abcf=(0, 0, 0, 0), exc=['AB'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
u^5 K4eA: abcf=(0, 0, 1, 1), exc=['AB'], TC4/Lagefilter=True, BM3=True, rank(stated)=[3, 3]
== controls
(3,4)a: m={'s': 1, 't': 1, 'u': 2, 'v': 3, 'w': 4, 'z': 1}, R=['v', 'w'], exc=['A2', 'A3', 'B1', 'B2'], placements K2=0
(3,4)b: m={'s': 1, 't': 1, 'u': 2, 'v': 3, 'w': 4, 'z': 1}, R=['v', 'w'], exc=['A3', 'B1', 'B2'], placements K2=0
(3,3): m={'s': 3, 't': 1, 'u': 2, 'v': 3, 'w': 2, 'z': 1}, R=['s', 'v'], exc=['AB', 'A3', 'B1', 'B2'], placements K2=0
(3,5) K4eA generic k (no hiding): rank 6
u^5 K4eA with D generic instead of free ratio: rank 4 (candidate set for D: kernels + random only)
== enumeration of all TC1 slot distributions (combinatorics only)
distributions (canonical): 6496
K2: signatures passing BC1 literally: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
K2: (R-type, signature) passing BM1+BM2 placement: [('u+new', (3, 5)), ('u+new', (4, 4)), ('u+new', (4, 5)), ('u+new', (5, 5)), ('vw', (3, 5)), ('vw', (3, 6)), ('vw', (4, 4)), ('vw', (4, 5)), ('vw', (4, 6)), ('vw', (5, 5)), ('vw', (5, 6)), ('vw', (6, 6))]
K2: placements with R outside {v,w},{u,new}: []
K2: one-value cases where BM3 and TC4-Lagefilter differ: []
K2: one-value (beta,m) passing: [('u', 5), ('v', 4), ('v', 5), ('v', 6), ('w', 5), ('w', 6)]
K3: signatures passing BC1 literally: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
K3: (R-type, signature) passing BM1+BM2 placement: [('u+new', (3, 5)), ('u+new', (4, 4)), ('u+new', (4, 5)), ('u+new', (5, 5)), ('vw', (3, 5)), ('vw', (3, 6)), ('vw', (4, 4)), ('vw', (4, 5)), ('vw', (4, 6)), ('vw', (5, 5)), ('vw', (5, 6)), ('vw', (6, 6))]
K3: placements with R outside {v,w},{u,new}: []
K3: one-value cases where BM3 and TC4-Lagefilter differ: []
K3: one-value (beta,m) passing: [('u', 5), ('v', 4), ('v', 5), ('v', 6), ('w', 5), ('w', 6)]
K4eA: signatures passing BC1 literally: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
K4eA: (R-type, signature) passing BM1+BM2 placement: [('u+new', (3, 5)), ('u+new', (4, 4)), ('u+new', (4, 5)), ('u+new', (5, 5)), ('vw', (3, 5)), ('vw', (3, 6)), ('vw', (4, 4)), ('vw', (4, 5)), ('vw', (4, 6)), ('vw', (5, 5)), ('vw', (5, 6)), ('vw', (6, 6))]
K4eA: placements with R outside {v,w},{u,new}: []
K4eA: one-value cases where BM3 and TC4-Lagefilter differ: []
K4eA: one-value (beta,m) passing: [('u', 5), ('v', 4), ('v', 5), ('v', 6), ('w', 5), ('w', 6)]
```

### `python3 sweep_us.py`

Schlüssel: (A-Ausnahmepaare, Rang ≤3 gefunden), Anzahl der Verteilungen.

```
((), True) 11
((('new', 'u'),), False) 11
((('new', 'v'),), False) 3
((('s', 'v'),), True) 7
((('u', 'w'),), False) 11
((('v', 'w'),), False) 3
```

### `python3 strict.py`

```
K2 loose-only: [(3, 6)]
K3 loose-only: [(3, 6)]
K4eA loose-only: [(3, 6)]
```
