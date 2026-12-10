Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: der doppelpunktfreie Rest VN6

| Teilfall | Schluss | Gebrauchte Bedingung | Neu oder übernommen |
|---|---|---|---|
| D=∅, gemeinsamer Quartikkern | ja: explizite gemeinsame Normalenidentität; nein: Ausschluss | feste Fernvektoren, drei tatsächliche Markierungen je Λ, p_H=6 | neu: VQ1–VQ2 |
| D=∅, gemeinsame Defektpfade und Paarrelationen | nein | gemeinsames k, derselbe dreidimensionale Relationsraum | RS/VN übernommen; reduziertes System VQ3 |
| D≠∅ | nicht begonnen | Abbruchregel | — |

**hergeleitet (Prosa)** — Zwischenstand: Die vier Quartikkerne lassen sich ohne unbekannte lokale Transferskalare durch eine einzige projektiv normierte Identität ausdrücken. Sie liefert einen geometrischen Vorfilter und reduziert die unbekannten Markierungstripel auf kubische Interpolation. Einen Widerspruch mit der kubischen Unisolvenz und den vollen Defektpfaden erhalte ich nicht. Insbesondere entsteht aus dem eindimensionalen J nicht die Projektivität von SD §1.3 bzw. VN5. Das unten angegebene System ist ein reduzierter notwendiger Test für D=∅ einschließlich der gemeinsamen Operator- und Relationsbedingungen; seine Leerheit bleibt offen. Abbruch nach Teilfrage 1.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`a08fa0d89ed2a3d52aeda283e14f2be482d629b4`](https://github.com/Justus42/matmul-rank-n2m/commit/a08fa0d89ed2a3d52aeda283e14f2be482d629b4). Positivliste (unter `erkundung/char2-allgemein/claude/`, außer CLAUDE.md):

| Datei | Umfang, Blob |
|---|---|
| `auftrag-chatgpt-a9-vn6.md` | ganz |
| `CLAUDE.md` | ganz, 1152cc52 |
| `chatgpt-a9-sechs-vier-null.md` (VN) | ganz, d0e67050 |
| `chatgpt-a9-sieben-zwei-defekte.md` (SD) | §§1.1–1.4, SD7, d13a057f |
| `chatgpt-a9-r-hoechstens-sechs.md` (RS) | RS1–RS7 einschließlich Erläuterungen, c569d3fe |
| `chatgpt-a9-kopplung-k.md` (KK) | §1.1, 34939bd4 |

**hergeleitet (Prosa)** — Abschnittsauswahl nach Überschriften. Beim ersten SD-Abruf war SD7 am Formelende abgeschnitten; der Ausdruck wurde separat abgerufen (einschließlich des unmittelbar folgenden Absatzanfangs). Keine gesperrte Datei ausgewertet. Früherer Gesprächskontext eingeblendet, kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor. Keine Rechnung, Profilarbeit, Feldsuche, externe Recherche, Lean, Subagent, Fremdmodell oder Repo-Änderung. VN1–VN5 und SC/FE, FL/EI, LR10, RS werden als konditionale Eingänge benutzt.

## 1. Teilfrage 1: vier leere H

**übernommen (Quelle)** — VN1–VN6: F hat Charakteristik 2. V=⊕_P X_P im symmetrischen Tensorraum, X_P=P²⊗G_P, P₀=1, G_P⊆(P^[2])⊥, dim V=17, dim X_P≤2. P²=P⊗P, [2] koordinatenweises Quadrat. V∞=ker π₀, dim V∞=8. B=(π₀,π₀T,π₀N), ker B=Fk, D⁺=⟨k,Tk,Nk⟩⊆V∞, dim D⁺=3. M(x)=x²I+xT+N ist blocktreu. Für die sechs Λ-Geraden und die vier defekten H gelten kubische Unisolvenz der zehn Normalen n_L, ν_L=n_L^[2], drei tatsächliche Markierungen je Λ, h_L(x)=λ_L(xa_L+b_L)²⊗ν_L, FE und A_{n_H}h_H=s_H K₂(x), s_H≠0. A_n multipliziert den P-Block mit n(P). K₂(x)=M(x)k. Im vorliegenden Teilfall meiden sämtliche H alle tatsächlichen Blöcke, p_H=6, W=⟨w_L⟩ hat Dimension sechs und W∩Fk=0. J=D⁺∩W ist eindimensional mit vollen sechs w-Koordinaten. A_n:U_H→D⁺ ist ein Isomorphismus; die invers übertragenen sechs Richtungen sind nach SD2/VN3 unabhängig. Die Paarrelationen bilden nach RS3/RS6 einen dreidimensionalen Raum R, der in die Λ-Koordinaten injiziert und auf den vier H-Koordinaten genau eine Hyperbene ergibt.

### 1.1 Exakte Transferskalare

**hergeleitet (Prosa)** — (VQ1) Nummeriere Λ mit L=1,…,6. Normiere jede projektive Normale einmal fest (etwa erste nichtnullige Koordinate eins). Da L affine Markierungen hat, ist δ_L=(0,n_{L,2},n_{L,1})≠0 seine Fernrichtung. Wähle einen beliebigen affinen Punkt A_L auf L. Die drei normierten Markierungspunkte sind P_{Li}=A_L+t_{Li}δ_L (i=1,2,3) mit verschiedenen t_{Li}. Setze w_L=δ_L²⊗ν_L; diese zulässige Skalierung wird für alle H beibehalten. Für eine H-Normale n definiere

    G_L(n)=∏_{i=1}³ n(P_{Li}),
    Q_L(n)=n × n_L=n(δ_L)A_L+n(A_L)δ_L.

**hergeleitet (Prosa)** — **Charakteristik 2:** Das Kreuzprodukt und die Darstellung von Q haben Pluszeichen; die Gleichheit folgt aus n_L(A_L)=0 und A_{L,0}=1. G_L(n_H)≠0, da H leer ist. Q_L(n_H) ist ein nichtnulliger, gegebenenfalls ferner Repräsentant von L∩H. In der Basis der drei markierten Quadrate P_{Li}² des symmetrischen Quadratraums auf L sind die Koeffizienten von δ_L² die inversen Produkte ∏_{j≠i}(t_{Li}+t_{Lj})⁻¹ (Leitkoeffizienten der Lagrange-Polynome). Die Koeffizienten von Q_L(n)² sind dieselben, multipliziert mit ∏_{j≠i}n(P_{Lj}). Die binäre homogene Quadrikinterpolation liefert dies auch für n(δ_L)=0, ohne eine affine Normierung des Schnittpunktes. Da A_n am i-ten Markierungsblock mit n(P_{Li}) multipliziert, folgt die exakte Version von SD2:

\[
 \boxed{A_{n_H}^{-1}w_L=\frac{Q_L(n_H)^2\otimes\nu_L}{G_L(n_H)}.}\tag{VQ1}
\]

**hergeleitet (Prosa)** — Die Rechnung ist hier nur ein symbolischer Interpolationsschluss, kein Rechenblock. Es gibt keinen freien Skalierungsfaktor pro H und L mehr. Gemeinsame Bedingung: dieselben drei realen Markierungen und dieselbe w-Normierung liefern alle vier inversen Übertragungen. Aus SD/VN übernommen ist die Zugehörigkeit zu U_L und die Invertierbarkeit auf den Blockdaten; neu ist die geschlossene Formel für den Skalar.

### 1.2 Eine einzige Normalenidentität statt vier freier Kerne

**hergeleitet (Prosa)** — (VQ2) Schreibe J=Fj_* mit j_*=Σ_L c_L w_L, c_L≠0; normiere c_1=1. (Die c_L in diesem Absatz sind J-Koordinaten, keine Paarrelationskoeffizienten.) Definiere die homogenen Produkte

    D_L(n)=∏_{M∈Λ, M≠L} det(n,n_L,n_M).

**hergeleitet (Prosa)** — Bei n=n_H sind sämtliche Faktoren nichtnullig, denn p_H=6. Wähle auf H eine affine Basis A_H,δ_H wie oben. Für Q_L(n_H) lauten die binären Koordinaten (r_L,s_L)=(n_L(δ_H),n_L(A_H)). Modulo Fν_H kann die letzte Faktorrichtung durch ihre Paarungen mit A_H^[2],δ_H^[2] beschrieben werden; sie hat dort die Koordinaten (s_L²,r_L²). Somit ist die Projektion von Q_L²⊗ν_L eine feste injektive lineare Einbettung des binären Quartikauswertungsvektors (r_L⁴,r_L³s_L,r_L²s_L²,r_Ls_L³,s_L⁴), unabhängig von L. Die binären Determinanten r_Ls_M+s_Lr_M sind genau det(n_H,n_L,n_M), weil A_H×δ_H=n_H. **Charakteristik 2:** Frobeniusquadrat und symmetrische Tensoren (der gemischte Koeffizient ist r_Ls_L, nicht 2r_Ls_L).

**hergeleitet (Prosa)** — Der einzige Kern der sechs Quartikspalten hat daher Koordinaten proportional zu 1/D_L(n_H). Zur Kontrolle: in einer Karte mit sechs endlichen Punkten sind es die inversen Lagrange-Nenner (Leitkoeffizient bei Interpolation von Polynomen vom Grad ≤4 an sechs Stellen); die homogene Formel folgt, da jeder binäre Determinantenfaktor unter Skalierung seiner beiden Argumente entsprechend skaliert. Bei Bedarf kann die Karte über einer Körpererweiterung gewählt werden; der Rang und die homogene Identität ändern sich nicht. Mit VQ1 sind die tatsächlichen Kernkoordinaten c_L/G_L(n_H). Daraus folgt der äquivalente geometrische Test für die gemeinsame Kerngerade in den festen w-Koordinaten:

\[
 \boxed{c_L D_L(n_H)=t_H G_L(n_H)\qquad(L=1,\ldots,6;\ H\in\Delta),}\tag{VQ2}
\]

**hergeleitet (Prosa)** — Dabei ist t_H≠0 ein einziger Normierungsskalar je H; er ist schon durch L=1 bestimmt. Umgekehrt ergeben diese Identitäten bei leerem H, p_H=6 und den vorgegebenen unabhängigen w genau A_{n_H}^{-1}j_*∈U_H für alle H, da die Quartikprojektion null ist. Dies allein sagt noch nicht j_*∈D⁺; dafür müssen die Defektpfade mit demselben k die unten geforderte Dreierbasis liefern. Der Test ist homogen in n_H (t_H hat Gewicht zwei); er gilt auch bei Fernschnitten. Gemeinsame Bedingung: sechs feste nichtnullige c_L, nicht vier unabhängig normierte Sechsertupel.

**hergeleitet (Prosa)** — Ein nützlicher geometrischer Vorfilter folgt ohne weitere Inzidenztypen: Für festes L ist G_L eine binäre Kubik auf dem Quotienten des Normalenraums modulo Fn_L, mit drei verschiedenen affinen markierten Nullpunkten auf L. Haben die vier n_H auf diesem Quotienten vier verschiedene projektive Bilder, bestimmt VQ2 diese Kubik bis auf Skalar durch vier homogene Interpolationswerte c_L D_L(n_H)/t_H. Der Skalar c_L ist für ihre Nullpunkte belanglos. Also kann man zuerst zehn Normalen und das projektive Tupel (t_{H_1}:…:t_{H_4}) wählen, dann die sechs Markierungstripel interpolieren statt separat suchen. Bei wiederholten Projektionsbildern müssen die vorgegebenen Werte kubisch homogen verträglich sein; die verbleibenden Kubikkoeffizienten werden als freie Interpolationskoordinaten belassen. Man darf hier nicht aus p_H=6 die Verschiedenheit der vier H-Bilder auf jeder L folgern. Die Kubik muss jeweils in drei verschiedene lineare Faktoren n(P_{Li}) mit affinem P_{Li}∈L zerfallen. Ferner erzwingen 18 tatsächliche Λ-Markierungsinzidenzen in 17 Blockdimensionen wenigstens einen Punkt mit mindestens drei Λ-Markierungen (bei höchstens zwei Markierungen sind die Richtungen unabhängig). Diese Bedingung kann bereits vor den Operatoren geprüft werden.

**offen** — VQ2 ist kein Analogon der Projektivitätsfolgerung aus SD §1.3: Dort geben zwei unabhängige Kernkoordinatenrichtungen sechs oder sieben projektive Daten auf einer Geraden. Hier haben alle nichtnulligen Kernkoordinaten dieselbe projektive Richtung im eindimensionalen J. Die Faktoren G_L hängen von L ab; aus VQ2 folgt nicht, dass die zehn Normalen auf einer gemeinsamen Kubik oder acht davon auf einer Quadrik liegen. Auch ein Konikpunkt in J würde wegen seines vollen Sechserträgers nicht VN4 mit zwei Fernvektoren liefern. Ich erhalte aus den gemeinsamen Quartikkernen keinen solchen kleinen Träger. Die fehlende Kontrolle betrifft die Verträglichkeit von VQ2 mit der gemeinsamen Dreierbasis D⁺ und den Paarrelationen.

### 1.3 Reduziertes explizites Bedingungssystem (VQ3)

**hergeleitet (Prosa)** — Für Claude Code gebe ich das kleinste hier gewonnene System in zwei aufeinander aufbauenden Ebenen an. Es ist nicht als nachgewiesen minimal unter allen denkbaren Parametrisierungen gemeint. Keine unabhängigen Transfervektoren, vier freien lokalen J-Geraden oder vier unabhängigen k-Vektoren verwenden. Sämtliche Gleichungen gelten im Grundkörper, Rangbedingungen und Nichtnullbedingungen ausdrücklich mitführen.

**hergeleitet (Prosa)** — **Geometrischer Vorfilter.** Unbekannte: zehn projektive Normalen, vier nichtnullige t_H bis auf gemeinsamen Skalar, nur bei nicht eindeutiger Interpolation zusätzliche Kubikkoeffizienten. Normiere die Normalen wie in VQ1 und t_{H_1}=1; interpoliere die sechs G_L zunächst mit c_L=1. Nach Zerlegung in normierte affine Faktoren n(P_{Li}) erhält man eine feste monische Faktorisierung im Sinne der P₀-Normierung (nicht bezüglich einer beliebigen Quotientenkoordinate). Die dabei anfallenden sechs Skalare sind genau die notwendigen c_L, bis auf gemeinsame Skalierung von c und t. Alternativ direkt die sechs c_L und vier t_H mit c_1=1 als Unbekannte führen, t_{H_1} dann nicht zusätzlich auf eins setzen. Bedingungen: zehn verschiedene Normalen, Rang zehn der homogenen Kubikauswertungsmatrix; p_H=6; G_L(n_H)≠0; drei verschiedene affine Markierungen je L; VQ2 und mindestens ein mehrfacher Markierungspunkt mit ≥3 Λ. Keine Y-Geometrie der H erfinden. Dieser Vorfilter ist genau für die gemeinsame Quartikkernbedingung, nicht für den Gesamtrahmen.

**hergeleitet (Prosa)** — **Block- und Pfadfortsetzung.** Für einen Geometriekandidaten ergänze die tatsächlichen Punkte P und je eine Basis von G_P (Dimension 1 oder 2, Σ dim G_P=17, alle H leer, P₀=1, G_P⊆(P^[2])⊥). Fordere Rang 17 der 17 Tensorbasisspalten P²⊗g im 18-dimensionalen symmetrischen Tensorraum; damit ist die direkte Zerlegung fixiert. Markierungsinzidenzen sind exakt: ν_L∈G_P und n_L(P)=0 genau an den vorgegebenen drei P_{Li}. Alle übrigen Punkte und Richtungen sind echte Blockunbekannte, keine zusätzlichen Markierungen. A_n, π₀ und sämtliche Blockprojektionen sind daraus deterministisch. Aus VQ1/VQ2 sind w_L und j_* bereits fest; keine weiteren Fernvektorvariablen.

**hergeleitet (Prosa)** — **Gemeinsame Defektpfade.** Für jede Ω-Gerade wähle einen Rahmen a_L,b_L auf L mit a_{L,0}=1, unabhängig, [a_L] kein Y-Punkt. Die Λ-Rohpfade können mit λ_L=1 skaliert werden (skalare Zeilennormierung ändert R nur diagonal). Für H teile den Rohpfad durch s_H, schreibe μ_H=λ_H/s_H≠0 und normiere μ_{H_1}=1 durch globale Skalierung des Defektvektors. Setze für H

    Z_H=μ_H a_H²⊗ν_H,
    Y_H=μ_H(a_H⊗b_H+b_H⊗a_H)⊗ν_H,
    C_H=μ_H b_H²⊗ν_H.

**hergeleitet (Prosa)** — **Charakteristik 2:** symmetrischer gemischter Koeffizient. Bilde (k,k_1,k_2) deterministisch aus (A_{n_{H_1}}Z_{H_1}, A_{n_{H_1}}Y_{H_1}, A_{n_{H_1}}C_{H_1}). Für die übrigen drei H fordere genau dieselben drei Vektoren nach A_{n_H}. Fordere Rang drei von (k,k_1,k_2), π₀ aller drei gleich null, und Rang acht von (w_1,…,w_6,k,k_1,k_2). Zusätzlich j_*∈⟨k,k_1,k_2⟩ (ein Rangtest), k∉W. So ist J genau Fj_*, nicht bloß eine beliebige geometrische Kerngerade. Die drei Vektorgleichheiten je H enthalten die vollen gemeinsamen Defektpfade, nicht nur deren Leitkoeffizienten.

**hergeleitet (Prosa)** — **Gemeinsame Operatoren.** Für Λ berechne die drei Markierungsparameter τ_{L,P} aus dem Rahmen, alle endlich und verschieden. An jedem P fordere für zwei Endomorphismen T_P,N_P auf X_P

    T_P k_P=(k_1)_P,  N_P k_P=(k_2)_P,
    T_P e_{L,P}=(τ_{L,Q}+τ_{L,R}) e_{L,P},
    N_P e_{L,P}=τ_{L,Q}τ_{L,R} e_{L,P},
    e_{L,P}=P²⊗ν_L  (L markiert P; Q,R andere Markierungen).

**hergeleitet (Prosa)** — **Charakteristik 2:** EI-Faktoren. Diese linearen Vorschriften kann man zuerst durch Erhaltung der linearen Abhängigkeiten ihrer Eingangsvektoren prüfen; nur auf einem nicht aufgespannten Komplement bleiben Operatorunbekannte. Sie implizieren alle Λ-Pfadidentitäten durch Interpolation und die H-Pfade durch Kommutieren mit dem invertierbaren A_{n_H}. Schließlich Rang B=16 fordern (dann ker B=Fk), sowie gegebenenfalls die in SC/FE erforderliche volle Begleiteigenbasis an der gefundenen Operatorfortsetzung kontrollieren. Die Vorschriften allein enthalten diese letzte Eigenschaft nicht automatisch.

**hergeleitet (Prosa)** — **Paarraum und RE1 (RS1–RS7, KK §1.1 wörtlich als Eingang).** Bilde aus den normalisierten Rohpfaden die zehn Paarzeilen λ_L(a_L,b_L)⊗ν_L, für H mit λ_H=μ_H. Fordere Rang sieben, Rang sechs auf Λ und Unabhängigkeit jeder Auswahl von vier Zeilen (RS6). Berechne g_H im eindimensionalen Quotienten modulo den sechs Λ-Paarzeilen. Wenigstens ein g_H≠0; wähle H_0 mit g_{H_0}≠0 und als Basis der äußeren Relationskoordinaten für H≠H_0 die drei Tupel e_H+(g_H/g_{H_0})e_{H_0}. Ergänze jeweils eindeutige Λ-Koeffizienten. Damit hat jede Basisrelation höchstens zwei aktive H (auch wenn die gesamte Hyperbene Vierrelationen enthält). Dies ist RS4, nicht die unzulässige Annahme vier unabhängiger Einheiten. Die Basis genügt, weil alle Relationsgleichungen linear im Relationstupel sind.

**hergeleitet (Prosa)** — Fixiere pro L genau einen Liftindex i mit b_i+a_i b₀≠0, setze l_L(P)=(P_i+a_i)/(b_i+a_i b₀), F_{L,P}(x)=1+(x+b₀)l_L(P). Für die drei berechneten Relationen r fordere blockweise die volle RE1:

    Σ_{L∈Λ} r_L F_{L,P}(x) z_{L,P}
     = (d_r(x)+Σ_{H} r_H F_{H,P}(x)/n_H(P)) k_P,  deg d_r≤1.

**hergeleitet (Prosa)** — **Charakteristik 2:** Pluszeichen; die H-Pfade sind bereits auf s_H=1 normiert. Alle Nenner sind wegen leerer H erlaubt; z_L=λ_L a_L²⊗ν_L. d_r wird aus einem nichtnulligen k_P-Koordinateneintrag eindeutig berechnet und auf allen anderen Blöcken kontrolliert; keine eigenen d pro Block. Bei vollständiger Operator- und Paarraumfortsetzung ist RE1 eine Folgerung von RS1/KK, kann aber als früher notwendiger Filter verwendet werden. Keine zusätzliche Relation mit vier aktiven H muss als unabhängige Unbekannte eingeführt werden. Das System enthält die gemeinsame Kompensation, nicht bloß die vier separat erfüllten Quartikgleichungen. Es ist ein notwendiges System für die hier übernommenen Rahmenbedingungen, keine Behauptung der Äquivalenz zum ursprünglichen Brent-System; eine Lösung des Vorfilters wäre kein Gegenmodell des A₉-Rahmens.

## 2. Abbruch und genau fehlender Satz

**offen** — Es fehlt der Satz, dass bei zehn kubisch unisolventen Normalen, sechs regulären Λ mit drei tatsächlichen Markierungen und vier leeren H mit p_H=6 die gemeinsame geometrische Kernidentität VQ2 keine gemeinsame Dreierbasis und Paarraumfortsetzung VQ3 mit j_*∈D⁺, dim(D⁺∩W)=1 und ker B=Fk zulässt. Alternativ genügte ein aus diesen Bedingungen erzwungener Doppelschnitt (gegen p_H=6) oder eine kleine K₂-Auswertung außerhalb J. Die eindimensionale Kerngerade selbst liefert wegen ihrer sechs nichtnulligen Koordinaten keine kleine Auswertung in W. RS4 stellt zwar drei Basisrelationen auf kleinen Defektträgern bereit, aber nicht vier Einheiten; KK1 greift erst nach Einschränkung der Λ-Träger. Ich kann diese Einschränkung nicht aus VQ2 herleiten. Insbesondere beanspruche ich weder die Leerheit des geometrischen Vorfilters noch die Existenz eines Kandidaten, der die vollen Bedingungen erfüllt.

**offen** — Teilfrage 1 schließt nicht. Gemäß Abbruchregel kein Einstieg in D≠∅ und keine Anwendung von SD4 auf nicht vorhandene Einheitsrelationen. Neue Formeln VQ1–VQ2, Interpolationsvorfilter und die Systemfortsetzung benötigen unabhängige Gegenlesung. Keine Rechnung, Profilarbeit, andere Zahlensituation oder Repository-Änderung; kein Statuswechsel.
