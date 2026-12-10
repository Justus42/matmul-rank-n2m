Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: K₄−e mit Blatt an C — Markierungshindernis vor der Kontraktion

| Teilklasse | Ergebnis | Tragender Schritt |
|---|---|---|
| [TC3] Gemiedener Wert u; eigene E-Parameter v,w | entfällt | BC2: drei verschiedene E-Schnittpunkte von AC, BC, CZ müssten unter zwei eigenen E-Punkten liegen |
| [TC3] Gemiedener Wert v; eigene E-Parameter u,w | entfällt | BC2: dasselbe für AB, BC, BD |
| [TC3] Gemiedener Wert w; eigene E-Parameter u,v | entfällt | BC2: dasselbe für AB, AC, AD |
| [TC3] Alle vier Häufigkeitssignaturen (3,4), (3,5), (4,4), (4,5) | entfallen | Die drei Teilklassen decken sämtliche Signaturen ab; kein verbleibender Kontraktionsfall |

**hergeleitet (Prosa)** — Ergebnis: Unter TC3 entfällt die gesamte beauftragte Außenform. Der Widerspruch entsteht bereits bei der E-Markierungslage, also vor dem eigentlichen Kontraktions- und Rückhebungsschritt. Die Bildinklusion lässt sich zwar aus einer hypothetischen Belegung herleiten (BC3), aber eine solche Belegung ist wegen BC2 unmöglich. Deshalb muss man weder eine Unabhängigkeitsbedingung P_β ∉ U für eine konkrete Konfiguration noch die Nullheit der rückgehobenen Koeffizienten erzwingen. Es wird nicht behauptet, die Kontraktion von π₀M(β)k in einer realisierbaren Konfiguration ausgeführt zu haben. Der neue tragende Hebel ist eine kurze Inzidenzfolge von TK5′(2), TK1 und der Skalarität der drei Zentren.

**offen** — Die Anwendung auf die gesamte Außenform bleibt konditional auf TC3, dessen parallele Gegenlesung nicht gelesen wird. Der neue Schluss BC1–BC3 benötigt eigene Gegenlesung. Das Markierungshindernis BC1 selbst ist unabhängig von TC3.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`9343b0ecf8848b07a05e2471cd8ac40ad9e91396`](https://github.com/Justus42/matmul-rank-n2m/commit/9343b0ecf8848b07a05e2471cd8ac40ad9e91396). Die Lesebasis ist die folgende (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang, Blob |
|---|---|---|
| Auftrag | `claude/auftrag-chatgpt-a9-k4e-blatt-c.md` | zuerst, ganz |
| — | `CLAUDE.md` | ganz, `1152cc52` |
| TC | `claude/chatgpt-a9-teilkollisionen.md` | ganz, `2188cbfd` |
| GT | `claude/chatgpt-gegenlesung-a9-tk5-strich.md` | ganz, `de5f86ca` |
| KR | `claude/chatgpt-a9-k2-restmuster.md` | ganz, `f4a054a6` |
| OK | `claude/opus-gegenlesung-a9-k2-restmuster.md` | Übersicht, §§3–6, `459df2c3` |
| SE | `claude/chatgpt-a9-sechs-drei-eins.md` | ganz, `1e95031b` |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | §§2–5, `d4f2451e` |

**hergeleitet (Prosa)** — Keine weitere oder gesperrte Datei ausgewertet; insbesondere nicht die Gegenlesung von TC. Abschnittsgrenzen von OK anhand der Überschriften, DQ anhand der Zeilenbereiche ausgewählt. Die in OK erwähnte Rechnung ist kein Eingang. Früherer Gesprächskontext war eingeblendet, kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform (Justus legt die Datei ab) geht der allgemeinen PR-Anweisung vor. Keine Rechnung, Feldsuche, Profilarbeit, externe Recherche, Lean, Subagent, Fremdmodell oder Repo-Änderung. Die folgenden Schlüsse setzen die in der Positivliste formulierten SC/FE-, FL/EI- und SE-Eingänge voraus. Mit **[TC3]** werden die Anwendungen und ihre Folgerungen markiert; die Häufigkeitssignaturen werden nicht als Realisierungsnachweise gelesen.

## 1. Teilfrage 1: Bildinklusion und Kontraktion

### 1.1 Eingänge und Markierungshindernis

**übernommen (Quelle)** — SE §0–§1.2, DQ C7–C15, DQ §5.1, GT §1: Charakteristik 2. Die innere direkte Blocksumme ist V=⊕_P X_P mit X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥. Hier ist P² der symmetrische Tensor P⊗P und [2] das koordinatenweise Quadrat. T,N sind blocktreu, M(x)=x²I+xT+N. Für k∈ker B, B=(π₀,π₀T,π₀N), gilt K₂(x)=M(x)k∈V∞=ker π₀; wegen ρ=dim⟨k,Tk,Nk⟩=3 ist K₂(x) für jeden endlichen x von null verschieden. E ist eine nichtdefekte Ausnahmegerade mit X_E=W_E von Dimension acht. pr_E:V∞→X_E ist ein Isomorphismus. Jede der sechs regulären nichtdefekten Λ-Geraden besitzt genau drei Markierungen, zwei außerhalb und eine auf E. Die sechs Fernvektoren w_L und ihre E-Bilder sind unabhängig; w_L hat genau an den drei Markierungen nichtnullige Blockanteile. Auf der Markierungsrichtung am Punkt P lautet das monische Eigenpolynom nach EI (x+τ_Q)(x+τ_R), wobei Q,R die beiden anderen Markierungspunkte sind. Die drei Parameter einer Λ-Gerade sind paarweise verschieden und endlich (FE, DQ §5.1).

**übernommen (Quelle)** — SE1: Außerhalb E gibt es genau vier Zweierblöcke A,B,C,D und einen Einerblock Z. Die sechs Λ-Geraden sind AB, AC, BC, AD, BD, CZ; CD fehlt. A,B,C haben je drei markierende Geraden und deshalb skalare Operatoren; am D-Block sind die beiden unabhängigen Markierungsrichtungen eine gemeinsame Eigenbasis, aber seine Operatoren müssen nicht skalar sein. Der Z-Block trägt genau die Blattmarkierung. **Charakteristik 2:** Die Eigenrichtungen an einem Zweierblock sind für verschiedene Λ-Geraden verschieden, da ν_L=n_L^[2] durch Frobeniusinjektivität verschiedene projektive Normalenrichtungen liefert; ein zweidimensionaler Endomorphismus mit drei Eigenlinien ist skalar.

**übernommen (Quelle)** — GT §1.2–§1.3, TK5′(2): Falls E genau zwei eigene Markierungen P_β,P_γ mit verschiedenen Parametern β,γ hat, muss jede Λ-Gerade, deren E-Markierung außerhalb dieser Punkte liegt, das Außenpaar {β,γ} haben. An den beiden eigenen Punkten selbst ist ein Λ-freier Einerblock möglich, und ein eigener Zweierblock ist nichtskalar und trägt höchstens zwei Λ-Richtungen. Bei zwei Λ-Richtungen am P_σ enthalten beide Außenpaare den jeweils anderen eigenen Parameter σ′, keines enthält σ, und die Paare sind verschieden. Die kontrapositive Verwendung von TK5′(2) ist zulässig: Hat L ein Außenpaar ungleich {β,γ}, so liegt seine tatsächliche E-Markierung zwingend in {P_β,P_γ}. Es ist keine Gleichheit zwischen dem E-Parameter von L und dem eigenen E-Parameter von P=L∩E vorausgesetzt.

**hergeleitet (Prosa)** — (BC1) Allgemeines Markierungshindernis, hier nur für die beauftragte Form verwendet. Sei E wie im vorigen Absatz gegeben und sei X außerhalb E ein skalarer Zweierblock mit Wurzelpaar r_X={β,γ}. Markiere eine reguläre Λ-Gerade L an X, am anderen Außenpunkt Y und am E-Punkt Q. Nach EI ist r_X={τ_{L,Y},τ_{L,Q}}, während das Außenpaar von L gleich {τ_{L,X},τ_{L,Y}} ist. Da auf L die drei Parameter verschieden sind, gilt τ_{L,X}∉r_X. Das Außenpaar ist daher nicht {β,γ}. TK5′(2) erzwingt Q∈{P_β,P_γ}. Dies gilt für jede an X markierende Λ-Gerade, auch wenn sie am anderen Ende einen nichtskalaren Zweierblock hat oder ein Blatt ist. Die verschiedenen Λ-Geraden durch X haben verschiedene E-Schnittpunkte: Zwei verschiedene Geraden durch X und denselben Q∈E wären dieselbe Gerade, weil X∉E. Folglich können höchstens zwei Λ-Geraden an X markieren. Insbesondere gilt im betrachteten Rahmen:

\[
 \boxed{\text{Hat ein skalares Außenzentrum mindestens drei Λ-Markierungen,}\quad
 r_X\ne\{\beta,\gamma\}.}\tag{BC1}
\]

**hergeleitet (Prosa)** — Der Schluss benutzt nur TK5′(2), die EI-Wurzelregel (TK1), die Verschiedenheit der drei Markierungsparameter pro Gerade und die E-Inzidenz. Die Kapazität zwei pro eigenem E-Zweierblock aus TK5′(3) wird für BC1 nicht benötigt; insbesondere rettet eine Doppelbelegung den Fall nicht, weil die beteiligten Geraden bereits in X konkurrieren. Die **Charakteristik-2**-Eingänge sind die Frobeniusrichtung und die Quartik-/Leitstellenargumente von TK5′ sowie EI; der Inzidenzschluss selbst ist körperunabhängig. Keine Bedingung an k, die Defektlifts oder die Lage von P_β relativ zu einer Kontraktionsebene ist nötig.

### 1.2 Anwendung auf TC3, einschließlich aller Zusatzkanten

**übernommen (Quelle)** — **[TC3]** TC §1.3 liefert für die verbliebenen Quotiententypen von K₄−e mit Blatt an C das skalare Dreieck mit r_A={u,v}, r_B={u,w}, r_C={v,w}, u,v,w verschieden. Die Außenpaare der drei inneren Kanten lauten AB={v,w}, AC={u,w}, BC={u,v}. Jeder der drei Werte kommt darin zweimal vor. Die folgenden Anwendungen übernehmen genau diese Dreiecksreduktion, nicht die Behauptung, dass irgendeines ihrer lokalen Quotientenschemata im vollständigen Rahmen realisierbar ist.

**hergeleitet (Prosa)** — **[TC3]** Schreibe a=τ_{AD,A}, b=τ_{BD,B}, c=τ_{CZ,C} für die Zielparameter am jeweiligen skalaren Zentrum und p_A=τ_{AD,D}, p_B=τ_{BD,D}, p_C=τ_{CZ,Z} für die Komplemente, die im Außenpaar stehen. Dann gilt nach der EI-Regel

\[
 \begin{array}{c|c|c|c}
 L & \text{Außenpaar} & \text{Komplement} & \text{Zielparameter am Zentrum}\\
 \hline
 AD&\{a,p_A\}&p_A\in\{u,v\}&a\notin\{u,v\}\\
 BD&\{b,p_B\}&p_B\in\{u,w\}&b\notin\{u,w\}\\
 CZ&\{c,p_C\}&p_C\in\{v,w\}&c\notin\{v,w\}.
 \end{array}
\]

**hergeleitet (Prosa)** — **[TC3]** Der jeweilige E-Parameter ist die andere Wurzel des betreffenden Zentrums. Die drei Komplemente können nicht sämtlich gleich sein (der Schnitt der drei Wurzelmengen ist leer). Mindestens zwei der Werte u,v,w erreichen damit die Schwelle drei. TK3 macht sie zu eigenen E-Parametern; wegen m_E≤2 sind es genau zwei. Der dritte Wert δ aus {u,v,w} ist auf allen sechs Zusatzplätzen a,p_A,b,p_B,c,p_C ausgeschlossen, da jedes weitere Vorkommen ihn zum dritten häufigen Wert machen würde. Ein außerhalb {u,v,w} liegender Wert darf ebenfalls nicht dreimal vorkommen. Für den folgenden Widerspruch braucht man keine genauere Häufigkeit der neuen Werte, keine der vier Signaturen als separaten Eingang und keine weitere Auswertung des TK2-Zeilenraums.

**hergeleitet (Prosa)** — **[TC3]** Vollständige Wahlübersicht. „Neu“ bedeutet hier lediglich außerhalb {u,v,w}; verschiedene neue Einträge dürfen zusammenfallen, sofern sie TK3 nicht verletzen. Bei einem variablen Komplement bleiben beide angegebenen Möglichkeiten zugelassen. Damit sind sämtliche Zielparameter- und Komplementwahlen auf AD, BD, CZ erfasst, soweit sie für den Schluss zählen. Es wird insbesondere kein gemeinsames Wurzelpaar am D-Block vorausgesetzt.

| Gemiedener Wert δ | AD: (p_A,a) | BD: (p_B,b) | CZ: (p_C,c) | Zentrum X mit r_X gleich den eigenen E-Parametern |
|---|---|---|---|---|
| u | (v, w oder neu) | (w, v oder neu) | (v oder w, neu) | C, mit {v,w} |
| v | (u, w oder neu) | (u oder w, neu) | (w, u oder neu) | B, mit {u,w} |
| w | (u oder v, neu) | (u, v oder neu) | (v, u oder neu) | A, mit {u,v} |

**hergeleitet (Prosa)** — **[TC3]** (BC2) Anwendung von BC1 auf jede Tabellenzeile:

- δ=u. Die Geraden AC und BC haben Außenpaare {u,w} bzw. {u,v}, also beide ungleich {v,w}. Auch CZ hat ungleiches Außenpaar, weil c außerhalb {v,w} liegt. Alle drei Geraden konkurrieren in C. Ihre drei verschiedenen E-Schnittpunkte müssten sämtlich eigene E-Markierungen P_v oder P_w sein. Unmöglich, unabhängig von p_C und den Entscheidungen für a,b.
- δ=v. AB und BC haben Außenpaare {v,w} bzw. {u,v}, also ungleich {u,w}. Bei BD liegt b außerhalb {u,w}, unabhängig vom Komplement p_B und der Eigenrichtung am D-Block. AB, BC, BD konkurrieren in B. Ihre drei verschiedenen E-Schnittpunkte müssten sämtlich P_u oder P_w sein. Unmöglich.
- δ=w. AB und AC haben Außenpaare {v,w} bzw. {u,w}, also ungleich {u,v}. Bei AD liegt a außerhalb {u,v}, unabhängig von p_A und der Eigenrichtung am D-Block. AB, AC, AD konkurrieren in A. Wieder drei verschiedene E-Schnittpunkte unter nur zwei eigenen Markierungen. Unmöglich.

**hergeleitet (Prosa)** — **[TC3]** Das ist der vollständige Widerspruch für die beauftragten Typen. Er lässt auch keine Wahl zu, bei der ein eigener E-Zweierblock zwei dieser drei Λ-Geraden trägt: Zwei von ihnen könnten sich nicht gleichzeitig im Außenzentrum und auf E schneiden. Die Lage der übrigen drei Λ-Markierungen, mögliche Wiederholungen neuer Zielwerte und der Fall eines nichtskalaren D spielen dafür keine Rolle. Auch ein im TK2-Quotienten unsichtbarer Koeffizient beseitigt die entsprechende tatsächliche Λ-Markierung nicht. Die Inzidenzforderung betrifft alle Λ-Geraden, nicht nur den Träger einer gewählten Relation.

### 1.3 Bildinklusion: Anschluss an den beauftragten KR-Weg

**hergeleitet (Prosa)** — **[TC3]** (BC3) Man kann, wenn man zunächst den Widerspruch über die drei verschiedenen E-Schnittpunkte noch nicht benutzt, auch die E-Bildbedingung von GT §2 formal erzwingen. Sei {β,γ} das Paar der eigenen E-Parameter. Die drei an X aus BC2 markierenden Λ-Geraden haben sämtlich ein davon verschiedenes Außenpaar. Nach TK5′(2) können sie nur an P_β,P_γ markieren. Nach TK5′(3) gibt es an jedem dieser Punkte höchstens zwei Λ-Richtungen; ein eigener Markierungs-Einerblock trägt gar keine Λ-Richtung (Frobeniusinjektivität, **Charakteristik 2**). Somit müssten beide eigenen Punkte Zweierblöcke mit mindestens einer Λ-Richtung sein. Kein zusätzlicher unmarkierter eigener Zweierblock bleibt. Diese notwendige Bildvoraussetzung scheitert nicht an einer fehlenden Operatorfortsetzung.

**hergeleitet (Prosa)** — Unter dieser hypothetischen Belegung gilt für σ=β und σ=γ jeweils, mit S_σ=⟨w_L: σ nicht im Außenpaar von L⟩ und D_{P_σ}=FP_σ²⊗ν_E,

\[
 \operatorname{pr}_E M(\sigma)k\in D_{P_\sigma}+\operatorname{pr}_E S_\sigma.
 \tag{BC3}
\]

**hergeleitet (Prosa)** — Die Begründung ist diejenige von GT §2, hier mit expliziter Kontrolle der Belegung: Außerhalb der beiden eigenen E-Punkte ist M_P(σ)=0 nach TK5′(1). Hat ein eigener Zweierblock nur eine Λ-Richtung d, sind z_{E,P},d eine Basis, denn die Auswertung von z_{E,P} beim eigenen Parameter ist nichtnullig in der von d verschiedenen E-Markierungslinie. Das Bild von z_{E,P} bei σ ist dort entweder in D_{P_σ} oder null; das Bild von d ist in seiner eigenen Λ-Richtung und verschwindet, wenn ihr Außenpaar σ enthält. Bei zwei Λ-Richtungen bilden diese eine Eigenbasis. Am P_σ selbst liegen dann beide Bilder in pr_E S_σ, am anderen eigenen Punkt sind beide null (Paarbedingung TK5′(3)). Die direkten Blocksumme liefert (BC3). Es ist kein neuer Schluss über die Begleiteigenbasis eines unbelegten Blocks erforderlich. **Charakteristik 2:** Markierungsrichtungsverschiedenheit und Wurzelfaktoren (x+τ) wie in GT.

**hergeleitet (Prosa)** — **[TC3]** Damit wäre die in der Aufgabenstellung zuerst verlangte Bildinklusion für beide Auswertungen gesichert. Aber die dazu notwendige Belegung ist schon durch BC2 widerlegt. Eine nachfolgende Kontraktion, welche P_σ aus dem Span der anderen Beiträge (einschließlich Z und D) trennt, ist kein notwendiger weiterer Satz: Es gibt keinen Teilfall mit konsistenter E-Markierungslage, in dem dieser Test noch gestellt werden müsste. Ich setze daher weder eine günstige Lage von Z noch irgendeine zusätzliche Verschiedenheit der Zielparameter oder Skalarität von D voraus. Insbesondere wird nicht aus (BC3) allein behauptet, dass für einen beliebigen hypothetischen lokalen Operator das Kontraktionskriterium P_σ∉U erfüllt sei. Der Widerspruch ist stärker und vorgelagert.

## 2. Teilfrage 2: Rückhebung und Abbruch

**hergeleitet (Prosa)** — **[TC3]** Kein Resttyp erreicht die Rückhebungsstufe KR5. Die vier Signaturen und sämtliche in §1.2 angegebenen Zusatzparameterwahlen sind durch BC2 ausgeschlossen, bevor man K₂(σ) in S_σ heben oder seine äußeren Koeffizienten bestimmen muss. KR5 wäre unter seiner Voraussetzung die Rückhebung über den Isomorphismus pr_E; OK §§3–6 kontrollieren dieses Mittel für die früheren Muster. In der vorliegenden Form ist es entbehrlich. Es wird kein konkretes M(σ)k=0 und kein neuer allgemeiner Kontraktionssatz behauptet. Der Widerspruch zu den tatsächlichen Λ-Markierungen schließt die hypothetischen A₉-Daten bereits aus. Das ist eine positive Erledigung der Zielsetzung über einen kürzeren Eingang der verlangten ersten Teilfrage, nicht ein erfolgloser Kontraktionsversuch mit offenem Rest.

**offen** — Die konditionale Reichweite ist genau: TC3 muss die Dreiecksreduktion für sämtliche Quotiententypen der beauftragten Form liefern. Die Entscheidung setzt ferner TK3 und TK5′(2) voraus. Für die optional mitgeführte Bildinklusion BC3 wird zusätzlich TK5′(3) benutzt. Sollte sich eine Lücke in TC3 ergeben, deckt BC1 nur die Typen ab, in denen das Paar der eigenen E-Parameter mit dem Wurzelpaar eines skalaren Außenzentrums von Grad mindestens drei übereinstimmt; über abweichende Dreieckstypen wird hier nichts ausgesagt. Keine weitere Klasse oder andere Außenform untersucht. Keine Rechnung, keine Profilarbeit, kein Statuswechsel, keine Repository-Änderung. Die Teilfrage 1 endet mit einem Widerspruch; Teilfrage 2 ist gemäß ihrer Voraussetzung ohne verbleibenden Fall.
