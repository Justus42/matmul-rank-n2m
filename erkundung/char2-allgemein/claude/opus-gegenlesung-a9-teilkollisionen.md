Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von `chatgpt-a9-teilkollisionen.md` (TC1–TC4)

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. TC1 | trägt | Keine Korrektur. Slots, die drei Formeln, der Ausschluss der Nullklasse und alle acht Zeilen der Zeugentabelle stimmen, ebenso die Ranggrenze. Sprachlich: Mit „erster Dreierblock“ ist die Wertemenge {u,v,w} gemeint. |
| 2. TC2 | trägt mit Präzisierung | „Nichtnullig auf jeder nicht vollständig unsichtbaren Kante“ muss heißen: auf jeder **an diesem Zentrum** sichtbaren Kante. Die Zeile eines Zentrums ist auf den dort unsichtbaren Kanten stets null. Kopplung, Mindestgröße drei, Proportionalität, gleiche Zielparameter und der Fall k_X=0 stimmen. Der Fall k_X=0 lässt sich noch kürzer erledigen (§2). |
| 3. TC2 bei K₄−e, Blatt an A | trägt | Keine Korrektur. Es bleiben nur die Einer-Signaturen (5), (6): (6) bei w, (5) bei w oder u. |
| 4. TC3 | trägt, mit Ergänzung | Keine Korrektur. Ergänzung: In der ganzen Viererkomponente geben die Varianten „keine innere Kante gelöscht“ und „AB gelöscht“ die Vollkollision, also drei häufige Werte. Übrig bleiben nur AD oder BD beidseitig unsichtbar sowie die Teilkomponente ABC. |
| 5. TC4 | trägt mit Korrektur der Bezeichnung | Im ersten Absatz bezeichnen v,w die beiden eigenen E-Parameter, nicht die v,w aus TC1. Besser σ,σ′ schreiben. Ergänzung zum Lagefilter: Bei K₂ und K₃ übersteht von (4) nur β=v mit (a,b,c,f)=(2,1,1,0). Bei β=w fällt (4) immer weg, bei K₃ zusätzlich das Ausnahmepaar AC, BC. |

**hergeleitet (Prosa)** — Gesamturteil: Ich finde keinen Fehler in TC1–TC4. Die Tabelle am Kopf des Berichts stimmt im angegebenen lokalen Sinn: K₂ und K₃ haben je 10 Zweier-, 4 Einer- und 0 Nullsignaturen. K₄−e mit Blatt an A hat 10, 2 und 0, K₄−e mit Blatt an C hat 4, 0 und 0. Die Rechnung bestätigt das unabhängig (§6). Für alle vier Formen, zwei Körper und zwei Sätze von Zufallsrichtungen ergeben sich genau diese Signaturlisten. Der Nachtrag zu TC3 und der Lagefilter zu TC4 sind neu und stammen von mir allein. Ihre Begründung steht in Prosa (§4, §5), die Fallzählung ist mitgerechnet. **offen** — TC1–TC3 sind Filter auf Ebene TK1/TK2/TK3, TC4 ist ein Filter auf E. Keiner davon behauptet, dass die Fälle realisierbar sind. Keine der vier Formen ist durch diese Gegenlesung erledigt.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main` bei `9343b0ecf8848b07a05e2471cd8ac40ad9e91396`. Gelesen:

| Kürzel | Datei | Blob | Umfang |
|---|---|---|---|
| Auftrag | `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-teilkollisionen.md` | `a6071eaf` | ganz |
| — | `CLAUDE.md` | `1152cc52` | ganz (eingeblendet und gelesen) |
| TC | `erkundung/char2-allgemein/claude/chatgpt-a9-teilkollisionen.md` | `2188cbfd` | ganz |
| GT | `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-tk5-strich.md` | `de5f86ca` | ganz |
| TK | `erkundung/char2-allgemein/claude/chatgpt-a9-tau-kollisionen.md` | `7c61ac44` | ganz |
| OT | `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-tau-kollisionen.md` | `9067a62e` | Übersicht (Zeilen 1–14), §3 bis §5 |
| GS | `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-se9.md` | `1ec52f94` | ganz |
| SE | `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` | `1e95031b` | ganz |
| DQ | `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e` | §2 bis §5 |

**hergeleitet (Prosa)** — Offenlegung: Von OT und DQ habe ich zusätzlich die Liste der Überschriften gesehen, um die Abschnitte abzugrenzen. Eine Verzeichnisliste von `erkundung/char2-allgemein/claude/` zeigte Dateinamen, darunter eine Datei `pruefung-…`. Für die Titelform habe ich die Betreffzeilen der letzten Commits auf `main` und die Titel der letzten Pull Requests gelesen. Sie enthalten keine Prüfurteile zu TC. Nicht geöffnet habe ich `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und die Übergaben. `CLAUDE.md` verlangt in Regel 1, zuerst `PROTOKOLL.md`, `STATUS.md` und `LOG.md` zu lesen. Ich bin der Positivliste des Auftrags gefolgt, der zwei dieser Dateien sperrt. `PROTOKOLL.md` habe ich deshalb ebenfalls nicht gelesen. Außer CLAUDE.md und dem Sitzungsauftrag wurde mir nichts aus dem Projekt eingeblendet, insbesondere kein Projektgedächtnis und kein Prüfvermerk.

**hergeleitet (Prosa)** — Verbrauch: kein Subagent, kein Fremdmodell. Ein Rechenblock, etwa 21:15 bis 21:35 UTC einschließlich Programmierung. Ein Lauf dauert 11 s bzw. 23 s. Es gab zwei Hauptläufe mit verschiedenen Körpern und Startwerten und einen Lauf für die Zeugentabelle. Code und Rohausgabe stehen im Anhang.

**übernommen (Quelle)** — Notation wie TC/TK/GT/DQ: Charakteristik 2, V=⊕X_P, X_P=P²⊗G_P, M(x)=x²I+xT+N blocktreu, h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L. τ_{L,P} ist der Parameter der Markierung P auf L. Das Außenpaar von L ist {τ_{L,X},τ_{L,Y}}, m(t) die Häufigkeit von t in den sechs Außenpaaren. TK1: An einem skalaren Zentrum X mit Wurzelmenge r_X gilt für jede dort markierende Kante r_X={τ_{L,Y},τ_{L,M}} und τ_{L,X}∉r_X. An Grad-2-Knoten gilt das pro Eigenrichtung. TK2: Am Zweierblock X mit k_X≠0 liefert die Kante L die Quotientenspalte η_{L,X}(1,τ_{L,X}). Höchstens ein η verschwindet („an X unsichtbar“). TK3: m(β)≥3 ⇒ β ist eigener E-Parameter, höchstens zwei solche. Gebraucht wird dim N≥3, also Rang der gestapelten Zeilen ≤3. TK5′ und GT §1 übernehme ich als Eingang, wie der Auftrag vorsieht.

## 1. Kontrollpunkt 1: TC1

**hergeleitet (Prosa)** — Slots. AB verbindet zwei skalare Zentren. Mit r_A={u,v}, r_B={u,w} folgt τ_{AB,M}=u, τ_{AB,A}=w, τ_{AB,B}=v, Außenpaar {v,w}. In K₂, K₃ und K₄−e mit Blatt an A geht jede andere Kante durch genau eines der Zentren A, B: In K₃ sind das AC, BC und die Blätter, in K₄−e(A) AC, AD, AZ, BC, BD. Für eine A-Kante L=AY erzwingt TK1 an A τ_{L,Y}=p∈r_A und als E-Parameter die andere Wurzel. τ_{L,A}=a liegt außerhalb r_A und ist sonst frei. Am anderen Ende Y verlangt TK1 nichts weiter, wenn Y ein Blatt oder ein Grad-2-Knoten ist. Dort ist nur das Eigenpolynom der L-Richtung festgelegt, nämlich (x+a)(x+r_A∖p). Zwei Richtungen am selben Grad-2-Knoten dürfen deshalb verschiedene Polynome tragen. Für B gilt dasselbe mit r_B. Die Slotbeschreibung trägt.

**hergeleitet (Prosa)** — Formeln. u liegt nicht in {v,w}, ist kein a_i (a_i∉r_A) und kein b_j (b_j∉r_B). u tritt also genau bei p_i=u (3−a Mal) und q_j=u (2−b Mal) auf. Ebenso ist v nur in AB, bei p_i=v (a) und bei b_j=v (c) möglich. w ist nur in AB, bei q_j=w (b) und bei a_i=w (f) möglich. Ein neuer Wert t kann nur als a_i oder b_j auftreten. Das gibt TC1 exakt. Die Summe m(u)+m(v)+m(w)=7+c+f≥7 schließt aus, dass alle drei Werte ≤2 sind. Die Nullklasse fällt also ohne TK2 weg, und ein einzelner häufiger Wert liegt in {u,v,w}. Die Höchstwerte sind m(u)≤5, m(v),m(w)≤6 und ≤5 für neue Werte. Das ergibt höchstens 10 Zweier- und 4 Einer-Signaturen. Trägt.

**hergeleitet (Prosa)** — Zeugenfamilie. Ich habe alle acht Zeilen nachgezählt, nicht nur zwei. Zwei Beispiele: Bei f=2, b=1, a=2, c=0 ist m(u)=2, m(v)=3, m(w)=4; die abweichende A-Kante bekommt einen neuen Wert, also Signatur (3,4). Bei a_i=s für alle drei A-Slots, a=2, b=1, c=0 ist m(u)=2, m(v)=3, m(w)=2, m(s)=3, also (3,3). Zur Ranggrenze, jeweils mit k≠0 an den beteiligten Zentren:

- K₂: A hat Rang eins, weil alle sichtbaren τ an A gleich sind. B hat Rang höchstens zwei. Zusammen ≤3.
- K₃: k_C in AC-Richtung gibt an C die Zeile e_BC. Ist AB an B unsichtbar, liegen alle B-Zeilen in ⟨e_BC,e_B1⟩. Mit A-Rang eins ist der Rang also ≤1+2=3.
- K₄−e(A): AC an C, AD an D und AB an B unsichtbar. Dann liefern C und D die Zeilen e_BC und e_BD, die B-Zeilen liegen in ihrem Spann, und mit A-Rang eins ist der Rang ≤3.

Die Zusatzzeugen für (3), (4) bei K₂ und K₃ stimmen ebenfalls. Bei K₂ ist A-Rang 2 (Werte s,s,t, AB unsichtbar) und B-Rang 1. Bei K₃ erzwingt die C-Zeile AC=0, danach haben A und B je Rang eins. Die Rechnung (§6, Anhang B) bestätigt alle acht Zeilen für alle drei Formen. **Charakteristik 2:** Verschiedene Normalen geben verschiedene Markierungsrichtungen (Frobeniusinjektivität). Die Faktoren lauten (x+τ). Urteil: trägt.

## 2. Kontrollpunkt 2: TC2

**hergeleitet (Prosa)** — Wahl der Zeile. Bei k_X≠0 ist der lokale Zeilenraum ⟨(η_L),(τ_Lη_L)⟩. Eine Zeile ((α+βτ_L)η_L)_L ist genau auf den an X sichtbaren Kanten nichtnull, sobald α+βτ_L≠0 für alle L gilt. Das erreicht man nach endlicher Körpererweiterung, Ränge bleiben dabei gleich. Auf einer an X unsichtbaren Kante ist jede X-Zeile null. Die Formulierung „auf jeder nicht vollständig unsichtbaren Kante“ ist deshalb zu weit. Gemeint und richtig ist „auf jeder an X sichtbaren Kante“. Das ist die Korrektur zu TC2; sie ändert nichts am Schluss. Die Zeile ist nichtnull, weil jeder Block mindestens zwei Kanten und höchstens eine unsichtbare hat.

**hergeleitet (Prosa)** — Kopplung und Komponenten. Sei Σλ_Xρ_X=0. In der Spalte einer Kante XY, die an beiden Enden sichtbar ist, steht λ_Xρ_X(L)+λ_Yρ_Y(L)=0 mit zwei nichtnulligen Einträgen. λ_X und λ_Y verschwinden also nur gemeinsam und sind bis auf einen festen Faktor gekoppelt (**Charakteristik 2:** Summe statt Differenz). Ist eine Kante nur an X sichtbar, oder ein Blatt an X sichtbar, so steht in ihrer Spalte nur λ_Xρ_X(L), also λ_X=0. Eine Komponente mit nur einem Zentrum hätte nur dort unsichtbare Kanten, was bei Grad ≥2 unmöglich ist. Eine Komponente aus zwei Zentren braucht Grad ≤2 an beiden Enden. In beiden K₄−e-Formen sind keine zwei Grad-2-Knoten benachbart: Bei Blatt an A sind das C und D, und CD fehlt. Bei Blatt an C gibt es nur D. Auf einer zusammenhängenden Komponente ist λ bis auf einen Skalar bestimmt. Bei vier Zentren gibt es also höchstens eine abhängige Komponente und den Rang 3 der vier gewählten Zeilen. Trägt.

**hergeleitet (Prosa)** — Proportionalität. Sei σ eine weitere Zeile am Zentrum X, also σ=Σμ_Yρ_Y. In jeder Spalte, die nicht zum Stern von X gehört, ist σ null. Deshalb genügt μ denselben Kopplungen wie λ. Auf jeder Komponente R von (Komponente∖X) gilt μ_Y=κ_Rλ_Y. Für eine sichtbare Kante XY mit Y∈R folgt

    σ(XY)=μ_Xρ_X(XY)+κ_Rλ_Yρ_Y(XY)=(μ_X+κ_Rλ_X)ρ_X(XY)    (**Charakteristik 2**).

Auf den Kanten von X nach R ist σ also ein fester Skalar mal ρ_X, wie TC sagt. Außerhalb der ungebundenen Komponente ist μ=0: Jede dortige Komponente hat eine Randspalte, und Kanten, die an X unsichtbar sind, tragen in σ eine Null. Gibt es zwei sichtbare Kanten L₁,L₂ von X nach R, sind (η) und (τη) dort beide zu ((α+βτ)η) proportional, also τ_{L₁,X}=τ_{L₂,X}. Bei k_X=0 hätten die Zeilen auf diesen beiden Kanten Rang zwei, weil u_{L₁},u_{L₂} unabhängig sind. Das widerspricht der Proportionalität, und genau das sagt TC. Noch kürzer: Die Bedingung bei k_X=0 impliziert die Bedingung modulo jeder Geraden Fk′, also N(k_X=0)⊆N(k_X=k′). Für die Frage dim N≥3 darf man k_X=0 daher ganz weglassen, und die Rechnung tut das (§6). Auch die Paarungsaussage für eine vollständig ungebundene Viererkomponente stimmt: Das Blatt ist am Ansatz unsichtbar, und jedes Zentrum hat höchstens eine unsichtbare Kante. Urteil: trägt mit der genannten Präzisierung.

## 3. Kontrollpunkt 3: TC2 bei K₄−e, Blatt an A

**hergeleitet (Prosa)** — A ist zu B, C, D und Z benachbart. Eine echte ungebundene Teilkomponente mit A müsste das Blatt und die Kante zum fehlenden Knoten beide an A ausblenden. Das geht nicht. Also bleibt als Teilkomponente nur BCD mit dem Pfad BC, BD. Dabei sind AB an B, AC an C und AD an D unsichtbar. Die Zeilen von B, C, D liegen auf den Spalten BC, BD und haben dort Rang 2. Die A-Zeilen liegen auf den disjunkten Spalten AB, AC, AD, AZ. Daraus folgen A-Rang 1, k_A≠0 und gleiche sichtbare τ an A, mindestens dreimal.

- Ist dieser Wert neu, erzwingt TC1 zusätzlich einen häufigen Wert aus {u,v,w}.
- Ist er w, folgt f≥2. Für einen einzigen häufigen Wert gilt m(u)+m(v)=6−b+c≤4. Das ergibt b=2, c=0, damit a=1 und m(w)=3+f∈{5,6}.

**hergeleitet (Prosa)** — Ganze Viererkomponente: Das Blatt ist unsichtbar, und als beidseitig unsichtbare innere Kante kommen nur ∅, {BC} oder {BD} in Frage.

- Bei ∅ ist Komponente∖A={B,C,D} zusammenhängend. Das gibt τ_{AC,A}=τ_{AD,A}=w, also f≥2. Ebenso ist Komponente∖B zusammenhängend. Das gibt b_{BC}=b_{BD}=v, also c=2. Damit sind m(w)≥3 und m(v)≥3.
- Bei gelöschter BC gibt A die Gleichheit auf AB, AD (Komponente {B,D}), B die Gleichheit auf AB, BD und D die Gleichheit auf AD, BD (in r_A∩r_B, also u). Die Außenpaare sind {v,w}, {u,w}, {u,v}. Die Komplemente von AC, AZ, BC liegen in r_A, r_A, r_B. Ein einziger häufiger Wert verlangt dreimal u, also m(u)=5.

Damit gibt es nur die Einer-Signaturen (5) und (6). Die Rechnung findet genau (5) bei u, (5) und (6) bei w (Anhang B, K4eA). Urteil: trägt.

## 4. Kontrollpunkt 4: TC3

**hergeleitet (Prosa)** — Teilkomponenten mit drei Zentren: ACD und BCD sind Pfade durch C. C müsste dann das Blatt CZ und die Kante zum vierten Zentrum ausblenden, was nicht geht. Es bleiben die Dreiecke ABC und ABD. In der ganzen Komponente ist CZ unsichtbar. Beidseitig unsichtbare innere Kanten bilden eine Paarung ohne C, also höchstens eine aus AB, AD, BD. In all diesen Fällen und in ABC sind AC, BC beidseitig sichtbar, und C ist kein Schnittknoten. TC2 gibt τ_{AC,C}=τ_{BC,C}. Nach TK1 ist τ_{AC,C}=r_A∖r_C und τ_{BC,C}=r_B∖r_C. Beim Stern r_C={u,t} wären das v≠w, beim Dreieck r_C={v,w} beide u. Das Dreieck ist erzwungen, mit den Außenpaaren AB {v,w}, AC {u,w}, BC {u,v}. Trägt.

**hergeleitet (Prosa)** — Fall ABD: AC ist an A und BC an B unsichtbar. Die Zeilen von A, B, D liegen auf AB, AD, BD. Die C-Zeilen liegen auf AC, BC, CZ, disjunkt dazu und nicht null. Also hat ABD Rang ≤2, und TC2 gibt Gleichheit an A, B und D. Das ergibt AD {u,w} und BD {u,v}.

- Beim Dreieckstyp ABC liefern die fünf inneren Kanten m(u)=4, m(v)=m(w)=3 (OT §4).
- Beim Stern ergeben AC und BC die Außenpaare {t,v} und {t,w}. Danach sind v,w dreimal, u,t zweimal belegt. CZ ergänzt u oder t, also entsteht ein dritter häufiger Wert.

Beides scheitert an TK3. Trägt.

**hergeleitet (Prosa)** — Zählung. u, v, w beginnen mit Häufigkeit 2. AD, BD, CZ ergänzen je ein Komplement aus r_A, r_B, r_C. Wegen r_A∩r_B∩r_C=∅ werden mindestens zwei Werte häufig. Genau zwei werden es, wenn ein Wert z∈{u,v,w} auf allen sechs Zusatzplätzen fehlt und kein neuer Wert alle drei freien Plätze belegt. Bei z=u ist das AD-Komplement v, das BD-Komplement w und das CZ-Komplement frei in {v,w}. Der freie Wert an A ist w oder neu, an B v oder neu, an C neu. Das ergibt die Startwerte (4,3) bzw. (3,4) und die Zuschläge (0|1, 0|1). Die Signaturen sind also genau (3,4), (4,4), (3,5), (4,5). Die Fälle z=v und z=w sind dazu symmetrisch. Der Zeuge mit AD beidseitig und CZ unsichtbar hat Rang 3: An A ist AB/AC gleich w, an C ist AC/BC gleich u. Das Verhältnis η_AB:η_BC an B ist über k_B frei wählbar und macht die drei Dreieckszeilen abhängig (**Charakteristik 2:** Die Determinante α₁γ₁β₂+α₂γ₂β₁ verschwindet). BD erzwingt D. Trägt.

**hergeleitet (Prosa)** — Ergänzung, neu: In der ganzen Viererkomponente erzwingt TC2 in den Varianten „keine innere Kante gelöscht“ und „AB gelöscht“ zusätzlich die Vollkollision.

- Komponente∖A={B,C,D} ist zusammenhängend (über BC, BD). Das gibt τ_{AD,A}=τ_{AC,A}=w.
- Komponente∖B ist zusammenhängend (über AC, AD). Das gibt τ_{BD,B}=v.
- Komponente∖D={A,B,C} ist zusammenhängend. Das gibt τ_{AD,D}=τ_{BD,D}=u.

Damit sind AD {u,w} und BD {u,v} wie in OT §4, und es gibt drei häufige Werte. Die vier Signaturen kommen also nur aus drei Varianten: AD beidseitig unsichtbar, BD beidseitig unsichtbar, oder die Teilkomponente ABC. Ist AD gelöscht, zerfällt Komponente∖B in {A,C} und {D}. Dann wird an B nur AB=BC erzwungen. TC beansprucht diese Aufspaltung nicht. Sie ist mit dem TC-Zeugen verträglich, der AD beidseitig ausblendet.

## 5. Kontrollpunkt 5: TC4

**hergeleitet (Prosa)** — Umkehrung über TK5′. Seien σ,σ′ die beiden eigenen E-Parameter und t_σ,t_σ′ die Zahl der Λ-Richtungen an P_σ,P_σ′. Ein eigener Einerblock trägt keine Λ-Richtung, ein Zweierblock höchstens zwei. Nach TK5′(2) haben 6−t_σ−t_σ′ Geraden das Außenpaar {σ,σ′}. Nach TK5′(3) enthalten beide Paare an P_σ den Wert σ′, wenn t_σ=2. Daraus folgt:

- t≤1 an beiden Punkten: mindestens vier gemeinsame Paare, also m≥4 für beide Werte.
- Genau ein t=2: mindestens drei gemeinsame Paare, dazu zwei Zuschläge für den anderen Wert.
- Beide t=2: Jeder Wert ist mindestens viermal belegt.

Zwei eigene Markierungen erzwingen also zwei häufige Werte. Bei genau einem häufigen β hat E nach TK3 also genau eine eigene Markierung. Korrektur der Bezeichnung: TC schreibt dafür v,w und benutzt v,w zugleich in TC1 mit fester Bedeutung (r_A={u,v}). Gemeint ist das beliebige eigene Paar. Trägt.

**hergeleitet (Prosa)** — Leitanteil. Bei m_E=1 ist nach DQ C9 jeder Zweierblock auf E markiert, also ist jeder nicht eigene Block ein Einerblock, und k_E=7. Nimmt man einen transversalen Einerblock P weg, bleiben sieben Dimensionen mit sechs transversalen Punkten. Ihr Projektionsrang ist nach C10 gleich 5, also gilt dim(U_E∩X′)=7−5=2<3. Deshalb ist pr_P U_E≠0. Wäre z_{E,P}=0, so wären wegen Blocktreue auch (Tz_E)_P und (Nz_E)_P null, und mit ihnen der ganze P-Anteil von U_E=⟨z_E,Tz_E,Nz_E⟩. Also ist z_{E,P}≠0 für jeden transversalen Einerblock. Das ist die Aussage „h_{E,P}≢0“, mit der OT §5(a) Zufallsinstanzen verworfen hat. Hier gilt sie allgemein. Trägt.

**hergeleitet (Prosa)** — Schranke. h_E(β)=λ_EP_β²⊗ν_E liegt in D_{P_β}. An jedem anderen Block ist M_P(β)z_{E,P}=0 mit z_{E,P}≠0 im Einerblock, also M_P(β)=0. Nach EI liegt β dann im Außenpaar jeder dort markierenden Λ-Geraden. Ausnahmen gibt es nur an P_β: keine, wenn P_β ein Einerblock ist, höchstens zwei an einem Zweierblock (E-Projektionsunabhängigkeit). Also ist m(β)≥4, und (3) fällt weg. Bei m(β)=4 liegen beide Ausnahmen an P_β. Teilen sie ein Außenzentrum, wären zwei verschiedene Geraden durch zwei gemeinsame Punkte gegeben, Widerspruch. Bei zwei Λ-Richtungen d₀,d₁ an P_β gilt h_E(β)=ce. e ist zu keinem d_i proportional (**Charakteristik 2:** ν_E≠ν_L nach Frobeniusinjektivität), hat also beide Koordinaten ungleich null. Mit M(β)=diag(p₀(β),p₁(β)) folgt p₀(β),p₁(β)≠0. Beide Paare meiden β, auch ohne Annahme an z_{E,P_β}. Bei m(β)=5 ist P_β deshalb ein Zweierblock mit genau einer Λ-Richtung. Trägt.

**hergeleitet (Prosa)** — Scheitern bei β=u. Bei K₂ und K₃ meidet AB den Wert u immer. Bei m(u)=4 ist a+b=1, die zweite Ausnahme ist also eine A- oder B-Kante und teilt A oder B mit AB. Trägt. Dasselbe gilt für K₄−e(A), wo u ohnehin nur mit m=5 vorkommt.

**hergeleitet (Prosa)** — Ergänzung, neu: der Lagefilter bei (4) für K₂ und K₃. Ein einziges häufiges w mit m(w)=4 verlangt nach TC1 m(u)≤2, also a+b≥3, und m(v)≤2, also a+c≤1. Das ergibt a=1, c=0, b=2, f=1. Die beiden Ausnahmen sind dann die zwei A-Slots mit a_i≠w und teilen A. Für β=w fällt (4) also immer weg. Ein einziges häufiges v mit m(v)=4 verlangt a+c=3, a+b≥3 und b+f≤1. Es bleiben zwei Möglichkeiten:

- (a,b,c,f)=(3,0,0,·): Die Ausnahmen sind beide B-Slots, die B teilen. Das fällt weg.
- (a,b,c,f)=(2,1,1,0): Die Ausnahmen sind ein A-Slot mit p=u und ein B-Slot mit b_j≠v.

Bei K₃ teilen AC und BC den Knoten C, auch diese Wahl fällt weg. Für (4) bleibt bei K₂ und K₃ also nur β=v, mit einem A-Slot und einem B-Slot ohne gemeinsamen Knoten als Ausnahmen. Die Fallzählung ist im Anhang mitgerechnet (Zeilen „single beta=… m=4“). Diese Zeilen sind dort zusätzlich nach TK2 als zulässig erkannt.

**hergeleitet (Prosa)** — Bildinklusion, kein eigener Kontrollpunkt, kurz mitgeprüft. An Einerblöcken außerhalb P_β ist M(β)=0. Bei m=4 spannen die zwei Ausnahmerichtungen X_{P_β}, und diese liegen in pr_E S_β. Bei m=5 bilden z und die eine Ausnahmerichtung d eine Basis mit M(β)z=ce und M(β)d∈Fd. Bei m=6 mit einer Λ-Richtung d gilt M(β)d=0. In allen drei Fällen folgt pr_E M(β)k∈D_{P_β}+pr_E S_β. Ein eigener Zweierblock ohne Λ-Richtung trägt beide Quotientenrichtungen von SE §1.2, das ist SE2, erster Typ, mit allen g_H=0. Die Angaben in TC stimmen.

## 6. Rechenblock

**hergeleitet (Prosa)** — Was gerechnet wird: Für jede Form erzeugt der Code alle Verteilungen nach TK1 mit r_A={u,v}, r_B={u,w}. Bei K₄−e(C) kommt r_C∈{{v,w},{u,t}} hinzu. Grad-2-Knoten bleiben ohne Wurzelbedingung. Die freien Zielparameter laufen über die erlaubten bekannten Werte und über neue Werte in kanonischer Nummerierung. Das sind 6496 Verteilungen für K₂, K₃, K₄−e(A) und 416 für K₄−e(C). Danach werden die Formeln aus TC1 verglichen, TK3 angewandt und für jedes Gleichheitsmuster der τ pro Knoten die Ranggrenze geprüft. Es gibt zwei unabhängige Suchen:

- **(G)** über GF(2^16) mit Zufallsrichtungen. Kandidaten pro Zentrum sind die Funktionale, die eine Kante ausblenden, drei zufällige Funktionale und die exakte Lösung von W_X(φ)⊆S, die in φ linear ist. Alle Knotenreihenfolgen werden versucht. Positive Antworten sind Zertifikate für diese Richtungen.
- **(S)** über GF(2^5) bzw. GF(2^6) mit anderen Zufallsrichtungen, erschöpfend über P¹(F_q) an jedem Zentrum. Sobald dim S=3 ist, wird die lineare Bedingung exakt ausgewertet.

k_X=0 entfällt nach §2. **Charakteristik 2:** Körper GF(2^m) mit primitiven Polynomen, Spalten η(1,τ), Ausblenden durch φ=(d₁,d₀).

**hergeleitet (Prosa)** — Ergebnis (Anhang B), in beiden Läufen identisch:

- Keine Abweichung zwischen G und S und keine Abweichung von den Formeln TC1.
- Keine Verteilung ohne häufigen Wert.
- Nach TK3 und TK2 bleiben die Signaturen K₂: 10+4, K₃: 10+4, K₄−e(A): 10+{(5),(6)} und K₄−e(C): genau {(3,4),(3,5),(4,4),(4,5)} ohne Einer- und Nullsignatur.
- Bei K₄−e(C) ist unter den zulässigen Fällen nur r_C={v,w} vertreten, mit den Außenpaaren {v,w}, {u,w}, {u,v} auf AB, AC, BC.
- Die Rangsuche ist nicht trivial: Zulässig sind 71/75, 130/150, 116/300 bzw. 18/70 Muster.
- Die acht Zeugenzeilen aus TC1 sind für K₂, K₃ und K₄−e(A) zulässig und haben die angegebenen Signaturen.

**offen** — Grenzen der Rechnung:

- Die Richtungen sind generisch. Die Kopplung der Skalen aus der Fernvektor-Kontraktion (GS §2) und die globalen Bedingungen an k sind nicht modelliert.
- (S) ist nur über F_q erschöpfend, solange dim S≤2 ist.
- Die Ausschlüsse von TC2 und TC3 gelten strukturell für beliebige nichtnullige Einträge. Die Rechnung stützt sie nur, sie ersetzt die Prosa nicht.

## 7. Bilanz

**hergeleitet (Prosa)** — TC1–TC4 tragen. Zu korrigieren sind zwei Formulierungen: die Sichtbarkeit „an diesem Zentrum“ in TC2 und die Bezeichnung σ,σ′ in TC4. Neu hinzu kommen zwei Einschränkungen, beide nur notwendige Bedingungen. Erstens ist die Aufspaltung von TC3 nach Varianten der Viererkomponente schärfer. Zweitens übersteht von (4) bei K₂ und K₃ nur β=v mit getrennten Ausnahmen.

**offen** — Wie in TC selbst bleiben offen:

- die Rückhebung und die Außenkompensation für die übrigen Einmarkierungsdaten (Signaturen (4) bei v, (5), (6));
- der unmarkierte eigene Zweierblock bei m=6;
- die Zwei-Parameter-Anschlussbedingungen aus GT §2 für alle Zweier-Signaturen.

Keine Untersuchung von K₃ mit 1+1+1 Blättern oder anderer Tripel, kein Statuswechsel.

## Anhang A: Code `tccheck.py`

```python
#!/usr/bin/env python3
"""Check of TC1/TC3 (A9, rho=3, six Lambda, three defects, one exception E).

Enumerates all symbolic parameter distributions allowed by TK1 for the four
outer forms, applies TK3 (at most two values with m>=3), and tests the local
TK2 quotient condition (stacked row rank <= 3, i.e. dim N >= 3) with random
directions.  Two independent rank searches:
  (G) GF(2^16), random directions; candidates per Zweierblock: the
      functionals that hide one edge, a few random ones, and the exact linear
      solution "W_X(phi) inside S"; all node orders.  Positive answers are
      certificates for these directions.
  (S) GF(2^m) small field, random directions, exhaustive over P^1(F_q) for
      every node (exact linear solve once dim S = 3).  Complete over F_q.
k_X = 0 is never needed: it gives a subset of the conditions for any phi.
"""
import itertools, random, sys, zlib
from collections import defaultdict

# ---------------------------------------------------------------- field
class GF:
    def __init__(self, m, poly):
        self.m, self.q = m, 1 << m
        self.exp = [0] * (2 * self.q)
        self.log = [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x
            self.log[x] = i
            x <<= 1
            if x & self.q:
                x ^= poly
        assert x == 1, "polynomial not primitive"
        for i in range(self.q - 1, 2 * self.q):
            self.exp[i] = self.exp[i - (self.q - 1)]
    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        return self.exp[(self.q - 1) - self.log[a]]

NE = 6  # number of Lambda edges = columns

def reduce(F, S, v):
    v = list(v)
    for p, b in S:
        c = v[p]
        if c:
            v = [vi ^ F.mul(c, bi) for vi, bi in zip(v, b)]
    return v

def add(F, S, v):
    v = reduce(F, S, v)
    for p, c in enumerate(v):
        if c:
            ic = F.inv(c)
            return S + [(p, [F.mul(ic, x) for x in v])], True
    return S, False

def span_add(F, S, vecs):
    for v in vecs:
        S, _ = add(F, S, v)
    return S

# ---------------------------------------------------------------- forms
# edges: (name, X, Y); Y may be a leaf (Einerblock, name starting with Z)
FORMS = {
    'K2':   dict(scalar=['A', 'B'], deg2=[],
                 edges=[('AB', 'A', 'B'), ('A1', 'A', 'Z1'), ('A2', 'A', 'Z2'),
                        ('A3', 'A', 'Z3'), ('B1', 'B', 'Z4'), ('B2', 'B', 'Z5')]),
    'K3':   dict(scalar=['A', 'B'], deg2=['C'],
                 edges=[('AB', 'A', 'B'), ('AC', 'A', 'C'), ('A1', 'A', 'Z1'),
                        ('A2', 'A', 'Z2'), ('BC', 'B', 'C'), ('B1', 'B', 'Z3')]),
    'K4eA': dict(scalar=['A', 'B'], deg2=['C', 'D'],
                 edges=[('AB', 'A', 'B'), ('AC', 'A', 'C'), ('AD', 'A', 'D'),
                        ('AZ', 'A', 'Z'), ('BC', 'B', 'C'), ('BD', 'B', 'D')]),
    'K4eC': dict(scalar=['A', 'B', 'C'], deg2=['D'],
                 edges=[('AB', 'A', 'B'), ('AC', 'A', 'C'), ('AD', 'A', 'D'),
                        ('BC', 'B', 'C'), ('BD', 'B', 'D'), ('CZ', 'C', 'Z')]),
}
KNOWN = ['u', 'v', 'w', 't']

def assignments(form):
    """Yield dicts edge -> (tau_X, tau_Y, tau_M) plus root sets (TK1)."""
    fd = FORMS[form]
    rootopts = [{'A': frozenset('uv'), 'B': frozenset('uw')}]
    if 'C' in fd['scalar']:
        rootopts = [dict(rootopts[0], C=frozenset('vw')),
                    dict(rootopts[0], C=frozenset('ut'))]
    for r in rootopts:
        fixed, slots = {}, []
        ok = True
        for (L, X, Y) in fd['edges']:
            if X in r and Y in r:
                I = r[X] & r[Y]
                if len(I) != 1 or r[X] == r[Y]:
                    ok = False; break
                m = next(iter(I))
                fixed[L] = (next(iter(r[Y] - I)), next(iter(r[X] - I)), m)
            else:
                slots.append((L, X, Y))
        if not ok:
            continue
        known = sorted(set().union(*r.values()) | {'u', 'v', 'w'})
        # E choice for each slot, then free tau_X outside r_X
        for echoice in itertools.product([0, 1], repeat=len(slots)):
            base = dict(fixed)
            for (L, X, Y), e in zip(slots, echoice):
                rr = sorted(r[X])
                base[L] = [None, rr[1 - e], rr[e]]  # tau_X free, tau_Y, tau_M
            def rec(i, nnew, cur):
                if i == len(slots):
                    yield {k: tuple(v) for k, v in cur.items()}, r
                    return
                L, X, Y = slots[i]
                opts = [k for k in known if k not in r[X]]
                opts += ['n%d' % j for j in range(1, nnew + 1)]
                for o in opts + ['n%d' % (nnew + 1)]:
                    cur[L] = [o, cur[L][1], cur[L][2]]
                    yield from rec(i + 1, max(nnew, int(o[1:]) if o[0] == 'n' else 0), cur)
            yield from rec(0, 0, {k: list(v) for k, v in base.items()})

def outer_pairs(form, A):
    return {L: frozenset((A[L][0], A[L][1])) for (L, X, Y) in FORMS[form]['edges']}

def mult(form, A):
    m = defaultdict(int)
    for p in outer_pairs(form, A).values():
        for t in p:
            m[t] += 1
    return m

def node_data(form, A):
    """per Zweierblock: list of (edge index, tau at that node)."""
    fd = FORMS[form]
    nodes = fd['scalar'] + fd['deg2']
    data = {X: [] for X in nodes}
    for i, (L, X, Y) in enumerate(fd['edges']):
        data[X].append((i, A[L][0]))
        if Y in data:
            data[Y].append((i, A[L][1]))
    return data

def key_of(data):
    """per-node equality pattern of tau (what the rank depends on)."""
    k = []
    for X in sorted(data):
        lab, out = {}, []
        for i, t in data[X]:
            lab.setdefault(t, len(lab))
            out.append((i, lab[t]))
        k.append((X, tuple(out)))
    return tuple(k)

# ---------------------------------------------------------------- rank search
class Model:
    def __init__(self, F, rng, form):
        self.F, self.rng = F, rng
        fd = FORMS[form]
        self.nodes = fd['scalar'] + fd['deg2']
        self.dirs = {}
        for X in self.nodes:
            used = set()
            for (i, (L, a, b)) in enumerate(fd['edges']):
                if X in (a, b):
                    while True:
                        d = (rng.randrange(1, F.q), rng.randrange(F.q))
                        # projective point of d: (1, d1/d0)
                        pt = F.mul(d[1], F.inv(d[0]))
                        if pt not in used:
                            used.add(pt); break
                    self.dirs[(X, i)] = d
        self.vals = {}
    def tau(self, X, lab):
        key = (X, lab)
        if key not in self.vals:
            self.vals[key] = self.rng.randrange(self.F.q)
        return self.vals[key]
    def rows(self, X, items, phi):
        F = self.F
        eta, th = [0] * NE, [0] * NE
        for i, lab in items:
            d = self.dirs[(X, i)]
            e = F.mul(phi[0], d[0]) ^ F.mul(phi[1], d[1])
            eta[i] = e
            th[i] = F.mul(self.taus[(X, lab)], e)
        return eta, th
    def setup_taus(self, key):
        # distinct random values per node for distinct labels
        self.taus = {}
        for X, items in key:
            labs = sorted(set(l for _, l in items))
            vals = self.rng.sample(range(self.F.q), len(labs))
            for l, v in zip(labs, vals):
                self.taus[(X, l)] = v
    def in_S_solution(self, S, X, items):
        """phi != 0 with eta(phi), theta(phi) in S (linear in phi), or None."""
        F = self.F
        r = []
        for phi in ((1, 0), (0, 1)):
            eta, th = self.rows(X, items, phi)
            r.append(reduce(F, S, eta) + reduce(F, S, th))
        r1, r2 = r
        if not any(r1):
            return (1, 0)
        # find c with r2 = c r1
        p = next(j for j, x in enumerate(r1) if x)
        c = F.mul(r2[p], F.inv(r1[p]))
        if all((F.mul(c, a) ^ b) == 0 for a, b in zip(r1, r2)):
            return (c, 1)  # c*e1 + e2 -> phi=(c,1): r(c,1)= c r1 + r2 = 0
        return None

def search(model, key, cand_fn, orders):
    for order in orders:
        nodes = [dict(key)[X] for X in order]
        def rec(i, S):
            if i == len(order):
                return True
            if len(S) == 3:
                for X in order[i:]:
                    if model.in_S_solution(S, X, dict(key)[X]) is None:
                        return False
                return True
            X = order[i]
            items = dict(key)[X]
            cands = list(cand_fn(X, items))
            sol = model.in_S_solution(S, X, items)
            if sol is not None:
                cands = [sol] + cands
            for phi in cands:
                eta, th = model.rows(X, items, phi)
                S2 = span_add(model.F, S, [eta, th])
                if len(S2) <= 3 and rec(i + 1, S2):
                    return True
            return False
        if rec(0, []):
            return True
    return False

def feasible_G(model, key, nrand=3):
    F, rng = model.F, model.rng
    def cands(X, items):
        out = []
        for i, _ in items:
            d = model.dirs[(X, i)]
            out.append((d[1], d[0]))  # phi(d)=d1 d0 + d0 d1 = 0 (char 2)
        for _ in range(nrand):
            out.append((rng.randrange(F.q), rng.randrange(1, F.q)))
        return out
    order0 = [X for X, _ in key]
    return search(model, key, cands, itertools.permutations(order0))

def feasible_S(model, key):
    F = model.F
    allphi = [(1, x) for x in range(F.q)] + [(0, 1)]
    def cands(X, items):
        return allphi
    order0 = [X for X, _ in key]
    # sort: higher degree first (pruning only, completeness unaffected)
    order0.sort(key=lambda X: -len(dict(key)[X]))
    return search(model, key, cands, [order0])

# ---------------------------------------------------------------- driver
def analyse(form, seedG=1, seedS=2, mS=5):
    FG = GF(16, 0x1100B)
    FS = GF(mS, {4: 0x13, 5: 0x25, 6: 0x43}[mS])
    keys, allA = {}, []
    for A, r in assignments(form):
        m = mult(form, A)
        freq = sorted(m[t] for t in m if m[t] >= 3)
        k = key_of(node_data(form, A))
        allA.append((A, r, m, freq, k))
        keys[k] = None
    res = {}
    for k in keys:
        mg = Model(FG, random.Random(zlib.crc32(repr((seedG, k)).encode())), form)
        mg.setup_taus(k)
        ms = Model(FS, random.Random(zlib.crc32(repr((seedS, k)).encode())), form)
        ms.setup_taus(k)
        res[k] = (feasible_G(mg, k), feasible_S(ms, k))
    return allA, res

def tc1_formula(A):
    a = sum(1 for L in A if L[0] in 'A' and L != 'AB' and A[L][1] == 'v')
    b = sum(1 for L in A if L[0] == 'B' and L != 'AB' and A[L][1] == 'w')
    c = sum(1 for L in A if L[0] == 'B' and L != 'AB' and A[L][0] == 'v')
    f = sum(1 for L in A if L[0] == 'A' and L != 'AB' and A[L][0] == 'w')
    return 5 - a - b, 1 + a + c, 1 + b + f

if __name__ == '__main__':
    mS = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    seeds = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (1, 2)
    for form in ['K2', 'K3', 'K4eA', 'K4eC']:
        allA, res = analyse(form, seeds[0], seeds[1], mS)
        n3 = sum(1 for x in allA if len(x[3]) >= 3)
        disagree = [k for k, (g, s) in res.items() if g != s]

        print(f'== {form}: {len(allA)} distributions, {len(res)} rank keys, '
              f'{n3} with >=3 frequent (TK3), G/S disagreements: {len(disagree)}')
        for k in disagree:
            print('   disagree', res[k], k)
        nfk = sum(1 for g, s in res.values() if g)
        surv = [x for x in allA if len(x[3]) <= 2]
        nfd = sum(1 for x in surv if res[x[4]][0])
        print(f'   rank keys feasible (G): {nfk}/{len(res)}; '
              f'TK3 survivors feasible (G): {nfd}/{len(surv)}')
        # TC1 formula check
        if form != 'K4eC':
            bad = sum(1 for A, r, m, fr, k in allA
                      if (m['u'], m['v'], m['w']) != tc1_formula(A))
            print(f'   TC1 formula mismatches: {bad}')
        null = sum(1 for x in allA if len(x[3]) == 0)
        print(f'   distributions without any m>=3 (before TK2): {null}')
        for label, idx in (('G', 0), ('S', 1)):
            sig = defaultdict(int)
            for A, r, m, fr, k in allA:
                if len(fr) <= 2 and res[k][idx]:
                    sig[tuple(fr)] += 1
            two = sorted(s for s in sig if len(s) == 2)
            one = sorted(s for s in sig if len(s) == 1)
            zero = sorted(s for s in sig if len(s) == 0)
            print(f'   [{label}] pairs {len(two)}: {two}')
            print(f'   [{label}] singles {len(one)}: {one}   zero: {zero}')
        # details for singles (which value, TC4 location filter)
        singles = defaultdict(set)
        for A, r, m, fr, k in allA:
            if len(fr) == 1 and res[k][0]:
                beta = [t for t in m if m[t] >= 3][0]
                exc = [L for L, p in outer_pairs(form, A).items() if beta not in p]
                ends = {}
                for (L, X, Y) in FORMS[form]['edges']:
                    ends[L] = {X, Y}
                share = any(ends[x] & ends[y] for x, y in itertools.combinations(exc, 2))
                tc4 = m[beta] >= 5 or (m[beta] == 4 and not share)
                singles[(beta, m[beta])].add(('TC4 ok' if tc4 else 'TC4 fails') +
                                             (' exc=' + '+'.join(sorted(exc)) if m[beta] == 4 else ''))
        for s in sorted(singles):
            print(f'   single beta={s[0]} m={s[1]}: {sorted(singles[s])}')
        if form == 'K4eC':
            rc = defaultdict(set)
            for A, r, m, fr, k in allA:
                if len(fr) <= 2 and res[k][0]:
                    pr = outer_pairs(form, A)
                    rc[''.join(sorted(r['C']))].add(
                        tuple(''.join(sorted(pr[L])) for L in ('AB', 'AC', 'BC')))
            print(f'   r_C among G-feasible: {dict(rc)}')
```

Zeugentabelle `witness.py` (benutzt `tccheck.py`):

```python
"""TC1 witness rows: build the distributions of the table and test them (G)."""
import random, zlib, sys
sys.path.insert(0, '.')
from tccheck import *
FG = GF(16, 0x1100B)
SLOTS = {'K2': (['A1','A2','A3'], ['B1','B2']),
         'K3': (['AC','A1','A2'], ['BC','B1']),
         'K4eA': (['AC','AD','AZ'], ['BC','BD'])}
def build(form, avals, pvals, bvals, qvals):
    A = {'AB': ('w', 'v', 'u')}
    As, Bs = SLOTS[form]
    for L, a, p in zip(As, avals, pvals):
        A[L] = (a, p, 'u' if p == 'v' else 'v')
    for L, b, q in zip(Bs, bvals, qvals):
        A[L] = (b, q, 'u' if q == 'w' else 'w')
    return A
rows = {  # name: (a_i, p_i, b_j, q_j) ; n* = new values
 '(6)   f3 b2 a1 c0': (['w','w','w'], ['v','u','u'], ['n1','n2'], ['w','w']),
 '(3,6) f3 b2 a1 c1': (['w','w','w'], ['v','u','u'], ['v','n2'], ['w','w']),
 '(6,6) f3 b2 a3 c2': (['w','w','w'], ['v','v','v'], ['v','v'], ['w','w']),
 '(3,5) f3 b1 a2 c0': (['w','w','w'], ['v','v','u'], ['n1','n2'], ['w','u']),
 '(4,4) f3 b0 a3 c0': (['w','w','w'], ['v','v','v'], ['n1','n2'], ['u','u']),
 '(3,4) f2 b1 a2 c0': (['w','w','n3'], ['v','v','u'], ['n1','n2'], ['w','u']),
 '(5)   f2 b2 a1 c0': (['w','w','n3'], ['v','u','u'], ['n1','n2'], ['w','w']),
 '(3,3) s  b1 a2 c0': (['s','s','s'], ['v','v','u'], ['n1','n2'], ['w','u']),
}
for form in SLOTS:
    for name, (a, p, b, q) in rows.items():
        A = build(form, a, p, b, q)
        m = mult(form, A)
        fr = sorted(m[t] for t in m if m[t] >= 3)
        k = key_of(node_data(form, A))
        mg = Model(FG, random.Random(zlib.crc32(repr((5, k)).encode())), form)
        mg.setup_taus(k)
        print(form, name, '-> signature', tuple(fr), 'rank<=3 found:', feasible_G(mg, k))
```

## Anhang B: Rohausgabe

Lauf 1: `python3 tccheck.py 5 1 2` (S über GF(2^5), Startwerte 1, 2).

```
== K2: 6496 distributions, 75 rank keys, 1534 with >=3 frequent (TK3), G/S disagreements: 0
   rank keys feasible (G): 71/75; TK3 survivors feasible (G): 3874/4962
   TC1 formula mismatches: 0
   distributions without any m>=3 (before TK2): 0
   [G] pairs 10: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   [G] singles 4: [(3,), (4,), (5,), (6,)]   zero: []
   [S] pairs 10: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   [S] singles 4: [(3,), (4,), (5,), (6,)]   zero: []
   single beta=u m=3: ['TC4 fails']
   single beta=u m=4: ['TC4 fails exc=A1+AB', 'TC4 fails exc=A2+AB', 'TC4 fails exc=A3+AB', 'TC4 fails exc=AB+B1', 'TC4 fails exc=AB+B2']
   single beta=u m=5: ['TC4 ok']
   single beta=v m=3: ['TC4 fails']
   single beta=v m=4: ['TC4 fails exc=B1+B2', 'TC4 ok exc=A1+B1', 'TC4 ok exc=A1+B2', 'TC4 ok exc=A2+B1', 'TC4 ok exc=A2+B2', 'TC4 ok exc=A3+B1', 'TC4 ok exc=A3+B2']
   single beta=v m=5: ['TC4 ok']
   single beta=v m=6: ['TC4 ok']
   single beta=w m=3: ['TC4 fails']
   single beta=w m=4: ['TC4 fails exc=A1+A2', 'TC4 fails exc=A1+A3', 'TC4 fails exc=A2+A3']
   single beta=w m=5: ['TC4 ok']
   single beta=w m=6: ['TC4 ok']
== K3: 6496 distributions, 150 rank keys, 1534 with >=3 frequent (TK3), G/S disagreements: 0
   rank keys feasible (G): 130/150; TK3 survivors feasible (G): 3319/4962
   TC1 formula mismatches: 0
   distributions without any m>=3 (before TK2): 0
   [G] pairs 10: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   [G] singles 4: [(3,), (4,), (5,), (6,)]   zero: []
   [S] pairs 10: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   [S] singles 4: [(3,), (4,), (5,), (6,)]   zero: []
   single beta=u m=3: ['TC4 fails']
   single beta=u m=4: ['TC4 fails exc=A1+AB', 'TC4 fails exc=A2+AB', 'TC4 fails exc=AB+AC', 'TC4 fails exc=AB+B1', 'TC4 fails exc=AB+BC']
   single beta=u m=5: ['TC4 ok']
   single beta=v m=3: ['TC4 fails']
   single beta=v m=4: ['TC4 fails exc=AC+BC', 'TC4 fails exc=B1+BC', 'TC4 ok exc=A1+B1', 'TC4 ok exc=A1+BC', 'TC4 ok exc=A2+B1', 'TC4 ok exc=A2+BC', 'TC4 ok exc=AC+B1']
   single beta=v m=5: ['TC4 ok']
   single beta=v m=6: ['TC4 ok']
   single beta=w m=3: ['TC4 fails']
   single beta=w m=4: ['TC4 fails exc=A1+A2', 'TC4 fails exc=A1+AC', 'TC4 fails exc=A2+AC']
   single beta=w m=5: ['TC4 ok']
   single beta=w m=6: ['TC4 ok']
== K4eA: 6496 distributions, 300 rank keys, 1534 with >=3 frequent (TK3), G/S disagreements: 0
   rank keys feasible (G): 116/300; TK3 survivors feasible (G): 1006/4962
   TC1 formula mismatches: 0
   distributions without any m>=3 (before TK2): 0
   [G] pairs 10: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   [G] singles 2: [(5,), (6,)]   zero: []
   [S] pairs 10: [(3, 3), (3, 4), (3, 5), (3, 6), (4, 4), (4, 5), (4, 6), (5, 5), (5, 6), (6, 6)]
   [S] singles 2: [(5,), (6,)]   zero: []
   single beta=u m=5: ['TC4 ok']
   single beta=w m=5: ['TC4 ok']
   single beta=w m=6: ['TC4 ok']
== K4eC: 416 distributions, 70 rank keys, 195 with >=3 frequent (TK3), G/S disagreements: 0
   rank keys feasible (G): 18/70; TK3 survivors feasible (G): 54/221
   distributions without any m>=3 (before TK2): 0
   [G] pairs 4: [(3, 4), (3, 5), (4, 4), (4, 5)]
   [G] singles 0: []   zero: []
   [S] pairs 4: [(3, 4), (3, 5), (4, 4), (4, 5)]
   [S] singles 0: []   zero: []
   r_C among G-feasible: {'vw': {('vw', 'uw', 'uv')}}

real	0m11.239s
user	0m11.059s
sys	0m0.024s
```

Lauf 2: `python3 tccheck.py 6 11 12` (S über GF(2^6), Startwerte 11, 12). Die Ausgabe ist bis auf die Zeitangaben zeichengleich mit Lauf 1 (`diff` leer); Laufzeit:

```
real	0m23.488s
user	0m23.236s
sys	0m0.031s
```

Zeugentabelle: `python3 witness.py`

```
K2 (6)   f3 b2 a1 c0 -> signature (6,) rank<=3 found: True
K2 (3,6) f3 b2 a1 c1 -> signature (3, 6) rank<=3 found: True
K2 (6,6) f3 b2 a3 c2 -> signature (6, 6) rank<=3 found: True
K2 (3,5) f3 b1 a2 c0 -> signature (3, 5) rank<=3 found: True
K2 (4,4) f3 b0 a3 c0 -> signature (4, 4) rank<=3 found: True
K2 (3,4) f2 b1 a2 c0 -> signature (3, 4) rank<=3 found: True
K2 (5)   f2 b2 a1 c0 -> signature (5,) rank<=3 found: True
K2 (3,3) s  b1 a2 c0 -> signature (3, 3) rank<=3 found: True
K3 (6)   f3 b2 a1 c0 -> signature (6,) rank<=3 found: True
K3 (3,6) f3 b2 a1 c1 -> signature (3, 6) rank<=3 found: True
K3 (6,6) f3 b2 a3 c2 -> signature (6, 6) rank<=3 found: True
K3 (3,5) f3 b1 a2 c0 -> signature (3, 5) rank<=3 found: True
K3 (4,4) f3 b0 a3 c0 -> signature (4, 4) rank<=3 found: True
K3 (3,4) f2 b1 a2 c0 -> signature (3, 4) rank<=3 found: True
K3 (5)   f2 b2 a1 c0 -> signature (5,) rank<=3 found: True
K3 (3,3) s  b1 a2 c0 -> signature (3, 3) rank<=3 found: True
K4eA (6)   f3 b2 a1 c0 -> signature (6,) rank<=3 found: True
K4eA (3,6) f3 b2 a1 c1 -> signature (3, 6) rank<=3 found: True
K4eA (6,6) f3 b2 a3 c2 -> signature (6, 6) rank<=3 found: True
K4eA (3,5) f3 b1 a2 c0 -> signature (3, 5) rank<=3 found: True
K4eA (4,4) f3 b0 a3 c0 -> signature (4, 4) rank<=3 found: True
K4eA (3,4) f2 b1 a2 c0 -> signature (3, 4) rank<=3 found: True
K4eA (5)   f2 b2 a1 c0 -> signature (5,) rank<=3 found: True
K4eA (3,3) s  b1 a2 c0 -> signature (3, 3) rank<=3 found: True
```
