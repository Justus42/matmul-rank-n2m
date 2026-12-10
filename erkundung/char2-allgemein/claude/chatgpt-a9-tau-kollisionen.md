Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Parameterkollisionen in vier Außenformen

| Form | Ergebnis | Tragender Eingang oder fehlender Satz |
|---|---|---|
| K₂, Blätter 3+2 | Typ überlebt die unten ausgeführten notwendigen Tests; volle Verträglichkeit offen | E-Korangfilter (TK3); volle RE1-Kompensation fehlt |
| K₃, Blätter 2+1+0 | Dreieckstyp mit vollständiger Dreierpalette stark eingeschränkt; Rest offen | TK3–TK4; Blattwahl und E-Eigenrichtungen |
| K₄−e, Blatt am inneren Grad-3-Knoten | Vollkollision der Gegenlesung ausgeschlossen; übrige Typen offen | TK3: drei notwendige eigene E-Markierungen |
| K₄−e, Blatt am inneren Grad-2-Knoten | Vollkollision der Gegenlesung ausgeschlossen; übrige Typen offen | TK3: drei notwendige eigene E-Markierungen |

**hergeleitet (Prosa)** — Der neue Hebel ist ein Korangfilter auf der Ausnahmegeraden selbst, nicht eine generische Rangrechnung an den Außenknoten. Er verwirft insbesondere beide in der Gegenlesung angegebenen K₄−e-Vollkollisionsschemata. **offen** — Eine vollständige Klassifikation der mit sämtlichen Eingängen verträglichen Typen gelingt nicht. Die unten verbleibenden Schemata sind notwendige Parameterdaten, keine Modelle von RE1 oder des vollständigen Rahmens. Ich beanspruche keinen weiteren vollständigen Formenausschluss.

## 0. Lesestand

**übernommen (Quelle)** — Repo Justus42/matmul-rank-n2m, main, Commit `c2294a6745d6837e1c6fddf2a76f38970c57cf64`. Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-tau-kollisionen.md` ganz. Lesebasis unter `erkundung/char2-allgemein/` (außer CLAUDE.md):

- CLAUDE.md, ganz, Blob 1152cc52.
- GS = claude/chatgpt-gegenlesung-a9-se9.md, ganz.
- CC = claude/claudecode-a9-se9-system.md, §§0–2, e7d86ab7.
- SE = claude/chatgpt-a9-sechs-drei-eins.md, ganz, 1e95031b.
- RS = claude/chatgpt-a9-r-hoechstens-sechs.md, ganz, c569d3fe.
- ZA = claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md, §1.3, bffbc6aa.
- RE = claude/chatgpt-a9-rho3-ersatz.md, §§1–3, 9ce2f048.
- DQ = chatgpt-a9-uomega7-defektgerade.md, §§2–5, d4f2451e.

**hergeleitet (Prosa)** — Die Abschnitte wurden am fixierten Commit abgerufen; die gemeinsame Ausgabe war teilweise abgeschnitten. Die betreffenden unveränderten Texte lagen aus der unmittelbar vorausgehenden Gegenlesung vollständig vor. Keine gesperrte Datei geöffnet. Früherer Gesprächskontext eingeblendet, kein zusätzlicher mathematischer Eingang. Keine Rechnung, Feldsuche, Profilarbeit, externe Recherche, Fremdmodell, Subagent oder Repo-Änderung. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor. Alle Schlüsse konditional auf die übernommenen SC/FE-, FL/EI- und Paarraum-Eingänge.

## 1. Teilfrage 1: Wurzelmengen und notwendige Parameterdaten

**übernommen (Quelle)** — SE1, GS §2: sechs Λ-Kanten, drei defekte H, eine nichtdefekte Ausnahme E. Jede Λ-Gerade hat zwei Außenmarkierungen X,Y und eine E-Markierung M. Die sechs Fernvektoren w_L sind unabhängig, ihre E-Projektionen ebenfalls (SE §1.2). An einem Zentrum mit mindestens drei Markierungen sind T,N skalar. An einem Zweierblock mit zwei Markierungen hat man nur die zwei konkreten Eigenrichtungen, nicht notwendig Skalarität. DQ C13: H meidet alle Zweierblöcke und K=supp k. RE1 gilt für alle c∈R, dim R=3; p_Λ ist nach RS6 injektiv.

**hergeleitet (Prosa)** — (TK1) Schreibe r_X für die Zweiermenge der Wurzeln des Eigenpolynoms an einem skalaren Zentrum X. An einer Kante zwischen skalaren Zentren gilt exakt

    r_X={τ_Y,τ_M}, r_Y={τ_X,τ_M}, r_X∩r_Y={τ_M}.

Die drei Parameter sind verschieden und endlich. An einem Blatt XZ ist die Wahl von τ_M aus r_X frei auf Ebene des Wurzelvergleichs; τ_Z ist die andere Wurzel, τ_X liegt außerhalb r_X. Am Blatt ist das Eigenpolynom durch {τ_X,τ_M} festgelegt. An einem nichtskalaren Grad-2-Zentrum D gilt dieselbe Regel pro Eigenrichtung, nicht für ein gemeinsames r_D. Insbesondere darf man dort die beiden Eigenpolynome unabhängig wählen, sofern sie die beiden tatsächlichen Richtungen erhalten. FE schließt den Parameter ∞ an einer Markierung aus, und die affine Karte verlangt τ+b₀≠0. Für drei vorgegebene verschiedene Parameter und drei verschiedene projektive Punkte gibt es eine eindeutige projektive Parametrisierung; ihr Fernparameterbild [a] ist von diesen drei Punkten verschieden. Ob es ein anderer Y-Punkt ist, bleibt eine zusätzliche FE-Bedingung. Man darf deshalb die abstrakte Wahl von τ nicht mit einer globalen FE-Realisierung verwechseln.

**hergeleitet (Prosa)** — (TK2) Die vollständige lokale RE1-Bedingung am Zweierblock X ist

    Σ_{L markiert X} c_L(x+τ_{L,X})u_{L,X}=B_X(c;x) k_X,
    u_{L,X}=z_{L,X}/(τ_{L,X}+b_{L,0}),
    B_X=d_c+Σ_H c_H s_H F_{H,X}/n_H(X).

**Charakteristik 2:** Plus beim Umstellen der Defektterme; auch die Eigenpolynome sind Produkte (x+τ). E trägt an X nichts bei. Quotient nach Fk_X ergibt zwei Koeffizientenzeilen. Bei k_X≠0 und mindestens drei Markierungen hat dieser Test Rang eins genau dann, wenn alle τ mit nichtverschwindendem Quotientenbild gleich sind; höchstens eine Richtung kann im Quotienten verschwinden. Andernfalls Rang zwei. Bei k_X=0 muss man die vollen Vektorkoeffizienten vergleichen. Insbesondere ist vollständige Gleichheit aller τ nicht die einzige gefährliche Kollision: eine abweichende τ an der Richtung Fk_X kann unsichtbar sein. GS §2 liefert Ausschluss bei verschiedenen τ an den dort genannten Zentren. TK2 ist die präzisere notwendige Prüfung für beliebige Gleichheitsmuster, nicht die volle RE1-Kompensation.

**hergeleitet (Prosa)** — Die lokalen Wurzelverteilungen lassen sich ohne Feldaufzählung wie folgt parametrisieren. Buchstaben u,v,w sind verschieden; neue Parameter müssen nur die jeweils ausdrücklich genannten Ausschlüsse erfüllen. Dies ist eine Liste der Wurzelregeln, keine Liste realisierter Gesamttypen.

- K₂ (3+2): r_A={u,v}, r_B={u,w}. Die AB-Kante hat τ_A=w, τ_B=v, τ_M=u. Die drei A-Blätter bzw. zwei B-Blätter haben je die Wahl aus r_A bzw. r_B für τ_M, und beliebige τ_X außerhalb der jeweiligen Zweiermenge. Vollkollision entsteht bei τ_A=w auf allen A-Blättern und τ_B=v auf allen B-Blättern; Teilkollisionen entstehen durch Gleichsetzen einer Teilmenge dieser freien Zielparameter.
- K₃ (2+1+0): r_A,r_B,r_C paarweise verschieden und paarweise schneidend. Entweder gemeinsames u mit drei verschiedenen zweiten Wurzeln (dann sind die beiden inneren τ an jedem Zentrum verschieden), oder die drei Mengen {u,v},{u,w},{v,w} (dann sind die inneren τ an jedem Zentrum gleich). C hat nur Grad zwei: diese Alternative gilt nur bei skalarem C. Bei nichtskalarem C darf jede der beiden C-Richtungen ihr eigenes Paar nach TK1 tragen. Die Blattwahl an A und B bleibt wie oben.
- K₄−e, fehlend CD, Blatt an A: A,B skalar; C,D Grad zwei. Für jede Richtung an C oder D ist die Schnittwurzel mit r_A bzw. r_B die E-Markierung, die andere Wurzel der Zielparameter am entsprechenden skalaren Zentrum. Bei skalarem C oder D bildet dessen Paar mit r_A,r_B entweder einen Stern oder ein Dreieck. Beide Dreieckswahlen erzwingen dasselbe Paar {v,w}, wenn r_A={u,v}, r_B={u,w}. Bei nichtskalarem C oder D gelten die Regeln getrennt pro Kante. Das A-Blatt folgt TK1.
- K₄−e, Blatt an C: A,B,C skalar, D Grad zwei. Das Dreieck ABC ist Stern oder Dreieck von Zweiermengen. D kann auf seinen zwei Richtungen verschiedene Paare tragen; bei skalarem D gilt wieder die Stern-/Dreiecksalternative mit A,B. Das C-Blatt folgt TK1.

**offen** — Diese Regeln erzwingen keine allgemeine Verschiedenheit der τ. Sie sind noch nicht hinreichend für die vollen Eingänge: TK2 koppelt die Koeffizienten über die tatsächlichen Defektlifts, und die E-Markierungsrichtungen müssen in demselben acht-dimensionalen X_E liegen. Daher folgt Teilfrage 2 für die noch nicht ausgeschlossenen Wurzeltypen.

## 2. Teilfrage 2: E-Projektion und der neue Korangfilter

**hergeleitet (Prosa)** — (TK3) Sei β ein endlicher Parameter, der keine eigene Markierung von E trifft. Der reine Tensor h_E(β)=λ_E(βa_E+b_E)²⊗ν_E ist nicht null und liegt in X_E. Projiziere den letzten Faktor modulo Fν_E. Die projizierten Blockanteile summieren sich zu null. Wenn alle verschwinden, liegt h_E(β) im Spann der eigenen markierten Blocklinien von E. Nach DQ C9/C10 hat E höchstens zwei eigene Markierungen. Eine reine Quadratrichtung im Spann von höchstens zwei verschiedenen reinen Quadratrichtungen muss eine von ihnen sein (gemischter Tensor bei zwei nichtnulligen Koordinaten). Das widerspricht der Wahl von β. Also gibt es nichtnullige projizierte Blockanteile. DQ C10 (Unabhängigkeit von höchstens fünf quartischen Auswertungsrichtungen) erzwingt mindestens sechs verschiedene solche Blockpunkte. Wegen Blocktreue von M(β) liegt jeder dieser nichtnulligen Anteile im Bild des jeweiligen Blockoperators. Damit hat M(β)|X_E Rang mindestens sechs, Korang höchstens zwei.

**hergeleitet (Prosa)** — Für jede Λ-Gerade ist die E-Komponente von w_L eine nichtnullige gemeinsame Eigenrichtung mit Wurzelpaar {τ_X,τ_Y}. Die sechs E-Komponenten sind unabhängig, auch wenn zwei am selben Block liegen. Definiere m(β)=Anzahl der Λ-Kanten, bei denen β einer der beiden Außenparameter ist. Dann liegen m(β) unabhängige E-Richtungen im Kern von M(β)|X_E. Folglich

    m(β)≥3  ⇒  β ist eigener Markierungsparameter von E.

Da E höchstens zwei eigene Markierungen hat, können höchstens zwei verschiedene β die Schwelle drei erreichen. Dieser Satz gilt ohne Skalarität der Außenblöcke und ohne Annahme an die Restkoordinaten g_H. **Charakteristik 2:** Benutzt werden die Frobeniusrichtungen und der Quartiktest aus DQ C10. Der Satz ist stärker als eine bloße Kapazitätszählung der E-Markierungen.

**hergeleitet (Prosa)** — (TK4) Anwendung auf die Vollkollisionsschemata aus GS §2. Haben alle sechs Kanten dieselbe Dreierpalette {u,v,w}, so ist m(β)=6−e(β), wobei e(β) die Anzahl der Kanten mit E-Parameter β bezeichnet. Die drei e-Zahlen summieren sich zu sechs. Mindestens eine muss mindestens vier betragen, sonst wären alle drei m≥3 und E müsste drei eigene Markierungen besitzen. Bei beiden K₄−e-Schemata aus GS sind die fünf inneren E-Parameter u einmal, v zweimal, w zweimal. Die zusätzliche Blattkante erhöht genau eine dieser Häufigkeiten um eins. Keine erreicht vier. Also sind beide konkreten Vollkollisionsschemata ausgeschlossen. Dies benutzt die E-Operatoridentität und nicht die bloße Fernvektor-Kontraktion. Es schließt nicht sämtliche Teilkollisionen aus.

**hergeleitet (Prosa)** — Beim skalaren Dreieckstyp K₃ mit 2+1+0 hat jede innere Kante einen anderen E-Parameter. Im Vollkollisionsschema benutzen die drei Blätter ebenfalls die Palette {u,v,w}. Damit e(β)≥4 möglich ist, müssen alle drei Blätter denselben E-Parameter wählen. Dieser muss in r_A∩r_B liegen, also u bei r_A={u,v}, r_B={u,w}, r_C={v,w}. Jede andere Blattwahl ist ausgeschlossen. Im verbleibenden Muster sind e(u)=4, e(v)=e(w)=1; E muss eigene Markierungen bei v und w haben. Für K₂ im Vollkollisionsschema gilt ebenfalls TK4: e(u)≥1 (AB), e(v)≤3, e(w)≤2. Daher müssen mindestens drei der fünf Blätter u als E-Parameter wählen. Die beiden anderen Parameter müssen dann eigene Markierungen von E sein. Dies sind notwendige Restmuster, keine Realisierungsbehauptungen.

**hergeleitet (Prosa)** — (TK5) Zusätzlicher Filter für diese Restmuster: Hat E eigene Markierungen bei v,w, so ist d_E=8, m_E=2 und nach DQ C9 genau sechs Blockpunkte mit transversalem Projektionsbild. TK3 bei einem Nichtmarkierungsparameter verlangt an allen sechs Punkten nichtnullige transversale Auswertungsanteile; daraus folgt ohne weiteres Operatorargument nicht dieselbe Aussage für den Leitkoeffizienten. Sicher gilt auf jedem Block außerhalb der beiden eigenen Markierungspunkte M_P(v)z_{E,P}=M_P(w)z_{E,P}=0. Ist z_{E,P}≠0, ist dieser Vektor gemeinsame Eigenrichtung mit Wurzelpaar {v,w}, durch Subtraktion der beiden monischen Operatorgleichungen. Auf einem Einerblock ist das die ganze Richtung. Eine dort markierende Λ-Kante muss dann E-Parameter u haben, sofern ihre Palette {u,v,w} ist. Auf Zweierblöcken darf dagegen eine andere Eigenrichtung vorhanden sein. Die Lage der beiden eigenen Markierungen und die zwei fehlenden E-Richtungen sind deshalb entscheidend. Ich benutze nicht die stärkere, ohne Operatorargument unzulässige Behauptung, alle sechs transversalen Leitanteile seien notwendig nichtnullig.

## 3. Rest und Abbruch je Form

**hergeleitet (Prosa)** — Die Fernvektor-Kontraktion aus GS §2 gilt für jede Kante XY: Schreibe u_{L,X}=s_{L,X}X²⊗ν_L und entsprechend an Y. Aus π₀v_L=0 folgt nach Kontraktion mit n_E die Gleichung n_E(X)s_{L,X}+n_E(Y)s_{L,Y}=0 (**Charakteristik 2**). Sie koppelt die beiden Außenkoeffizienten, aber nicht unmittelbar die Zielparameter. Insbesondere liefert sie allein keinen Widerspruch zu den in TK4 verbliebenen Häufigkeiten. Sie darf nicht als unabhängige Wahl der s an beiden Enden modelliert werden.

**offen** — Für K₂ bleibt beispielsweise das abstrakte Vollkollisionsmuster mit sämtlichen Blatt-E-Parametern u. Es erfüllt TK1, die drei verschiedenen Parameter je Gerade und TK3 (m(u)=0, m(v)=m(w)=6). FE ist nur an den drei Markierungen gesichert, nicht an sämtlichen Y-Punkten. TK2 im Quotienten kann bei nichtnulligem k an A,B je Rang eins haben; dies reicht nicht zur Kontrolle von B_X. Die Kontraktion verlangt die obige feste Relation der s; sie widerspricht den Parameterdaten nicht. E muss v,w markieren und die sechs E-Richtungen müssen in ker M(v)∩ker M(w) liegen. Ob diese Forderungen zusammen mit z_E, den Defektlifts und k∈ker B erfüllt werden können, bleibt offen. Der fehlende Satz ist ein Ausschluss dieser gemeinsamen sechs-dimensionalen Eigenrichtungsfamilie unter der vollständigen E- und Defektpfadidentität, oder ein Ausschluss der zugehörigen RE1-Kompensation. Kein vollständiges lokales Schema mit allen Eingängen beansprucht.

**offen** — Für K₃ (2+1+0) bleibt im skalaren Vollkollisionszweig nur die oben genannte Blattwahl u; bei nichtskalarem C und bei Teilkollisionen ist TK3 auf die tatsächlichen sechs Außenpaare anzuwenden. Es fehlt die Kontrolle der gemeinsamen E-Eigenrichtungen und der RE1-Kompensation, insbesondere der beiden inneren Richtungen mit E-Parameter v bzw. w. Die Sternwahl allein beseitigt keine Blattkollisionen. Keine vollständige Verträglichkeit nachgewiesen.

**offen** — Für beide K₄−e-Formen ist das frühere konkrete Gegenkontrollschema verworfen. Bei nichtskalaren Grad-2-Knoten und bei abweichenden Blattparametern können die Außenpaare zusätzliche Wurzeln enthalten; TK4 ist dann nicht anwendbar, TK3 aber weiterhin. Der genau fehlende Satz für einen Formenausschluss lautet: Jede Parameterverteilung nach TK1, für die der globale Quotientenraum aus TK2 Dimension mindestens drei hat, verletzt entweder TK3 oder die volle RE1-Kompensation mit denselben k, H, F und E-Pfaden. Dies ist nicht aus den bisher kontrollierten Bedingungen hergeleitet. Insbesondere ist die generische Tabelle aus CC kein Ersatz für diesen Satz.

**offen** — Abbruch dieses Durchgangs: keine vollständige Entscheidung der vier Formen, kein mit allen Eingängen kontrolliertes Gegenmodell. Der neue unbedingte Filter TK3 und die konkreten Ausschlüsse TK4 sind die belastbare Zwischenbilanz; TK5 ist eine zusätzliche notwendige Bedingung, keine abgeschlossene Klassifikation. Keine Untersuchung des nicht beauftragten K₃ mit 1+1+1 Blättern, kein anderes Tripel, keine Rechnung oder Profilarbeit. Unabhängige Gegenlesung insbesondere zu TK3 erforderlich. Kein Statuswechsel.
