Außerhalb der Stufen, ungeprüft, kein Status.

# Projektiver Kommutator über endlichen Körpern und Übergabe nach dem 744er

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Setze \(s=np\), \(N_s=(q^s-1)/(q-1)\). Für \(q\ge3\) gilt \(R_{\mathbb F_q}(\langle n,p,N_s\rangle)\le(n+p)N_s+sN_{s-1}\), also \(L_{\mathbb F_q}\le n+p+sN_{s-1}/N_s<n+p+s/q\) bei \(s\ge2\). | hergeleitet: direkter Kommutator von abgeschnittener und punktweiser Multiplikation; Operator- und Auswertungsprüfer im Anhang | unabhängige Gegenlesung und Prior-Art-Check |
| Für \((4,4)\) über \(\mathbb F_5\) liegt die Grenzrate unter 11,2; für \((4,2)\) über \(\mathbb F_{29}\) unter 6,276. | gerechnet; Vergleich mit den **bisher im Projekt diskutierten Formeln**, nicht mit allen Katalogverfahren | Literatur- und Katalogabgleich; keine Aussage über Laufzeit |
| Versetzt man \(b\) der gepaarten Spalten in \((4,2)\), benötigt das diagonale Grundmodell \(\tau\ge b/3\), auch mit beliebig gekoppelten Korrekturen. Ein invertierbarer dichter Übergang bei den alten Eingabestützstellen lässt mindestens den halben Nullfaserpreis stehen. | hergeleitet: alternierender Schnitt; kleine Schnitte modular getestet | unabhängige Gegenlesung; andere Grundoperation bleibt offen |
| Kopplungen auf kleinen Blöcken funktionieren, schlagen aber bislang keine unversetzte Geradenzerlegung. | hergeleitet / gerechnet: Zwei-, Drei- und Sechserpiloten | ausstehend ist eine neue asymptotische Bauart, nicht eine weitere reine Umnummerierung |
| Hermite-Blöcke lassen sich gemeinsam mit nur \(m+D\) Produkten pro Schicht verarbeiten; auf der festen Momentkurve erzwingt die Quadratrelation trotzdem \(\tau\ge m/2\). | hergeleitet; auch für nichtdiagonale Multiplikationsoperatoren in diesen Quotienten | anderes Verfahren ohne die feste Relation bzw. mit anderen Grundoperatoren |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Bezug: 744er-Paket [PR #1655](https://github.com/Justus42/matmul-rank-n2m/pull/1655), frühere Gegenlesung [#1653](https://github.com/Justus42/matmul-rank-n2m/pull/1653), die eigenen Chat-Angriffe danach und Geminis Hinweise zur Einordnung. Kein neuer Repo-Lesestand behauptet, keine Repo-Änderung, kein Lean und keine Nachricht an Dritte. Die neue Konstruktion hier ist nicht durch #1653 abgedeckt. Im Folgenden \(n,p\ge2\).

## 1. Der neue Beweis: die Differenz statt der Zwischenprodukte

**Hergeleitet.** Sei \(q\) eine Primzahlpotenz, \(K=\mathbb F_q\), und indiziere die \(s=np\) Variablen durch \(e=(i,k)\). Zwei Algebren werden nur als Vektorräume identifiziert, jeweils über die gleiche Monombasis mit Einzelgraden \(<q\):
\[
 V_{\rm nil}=K[x_e:e]/(x_e^q:e),\qquad
 V_{\rm ev}=K[x_e:e]/(x_e^q-x_e:e).
\]
Schreibe \(X_e^{\rm nil}\) und \(X_e\) für Multiplikation mit \(x_e\) in diesen beiden Algebren. Sei \(U_e\) die Extraktion des Koeffizienten von \(x_e^{q-1}\), der als Polynom ohne \(x_e\) wieder in den Vektorraum eingebettet wird. Auf der Monombasis gilt genau \(X_e^{\rm nil}=X_e-x_eU_e\). Die gewöhnliche Ableitung \(\partial_e\) ist in der nilpotenten Algebra wohldefiniert, weil \(\partial_e(x_e^q)=0\) in Charakteristik \(\operatorname{char} K\). Sie ist auf dem Vektorraum die normale Ableitung der gewählten Repräsentanten; **es wird nicht in \(V_{\rm ev}\) differenziert**.

**Hergeleitet.** In \(V_{\rm nil}\) ist \([\partial_f,X_e^{\rm nil}]=\delta_{ef}I\). Ferner gilt \([\partial_f,x_eU_e]=\delta_{ef}U_e\): Für \(f\ne e\) kommutieren die Operatoren; für \(f=e\) gilt \(\partial_e x_eU_e=U_e\) und \(U_e\partial_e=0\). Mit \([S,T]=ST-TS\) folgt
\[
 [\partial_f,X_e]=\delta_{ef}(I+U_e).
\]
Für \(M_A=\sum_{i,k}A_{ik}X_{ik}\) und \(D_i(f)=\sum_k\partial_{ik}f_k\) ergibt das **exakt**
\[
 (AB)_i=D_i(M_Af_1,\ldots,M_Af_p)-M_A D_i(f)
            -\sum_k A_{ik} U_{ik}f_k. \tag{1}
\]
Die \(f_k\) sind die \(p\) Zeilen der rechten Eingabe im gemeinsamen Spaltenraum. Die linke Seite steht für \(\sum_k A_{ik}f_k\). Gerade weil nur die Differenz gebraucht wird, müssen keine vollständigen nilpotenten Produkte rekonstruiert werden.

**Hergeleitet.** Zerlege die Monombasis nach Gesamtgrad modulo \(q-1\). Beide Quotientenrelationen respektieren diese Restklassengradierung. Die Multiplikationen verschieben den Grad um eins, die Ableitungen um minus eins, und \(U_e\) erhält ihn. In \(V_{\rm ev}\) ist Auswertung auf \(K^s\) ein Isomorphismus (unabhängige univariate Lagrange-Interpolation pro Variable). Ein Polynom der Restklasse \(d\) erfüllt \(f(cx)=c^d f(x)\) für \(c\in K^\times\). Bei \(d\not\equiv0\) verschwindet es am Ursprung. Daher ist Auswertung an je **einem** Vertreter jedes nichtnull projektiven Punkts ein Isomorphismus für diese Restklasse; die Dimension ist \(N_s\). In Restklasse null genügt dieselbe Auswertung für Polynome, deren Wert am Ursprung bereits als null bekannt ist.

**Hergeleitet.** Wähle \(d=1\) für die rechte Eingabe und die Ausgabe; für \(q\ge3\) ist das eine nichtnull Restklasse. Die \(p\) Produkte \(M_A f_k\) der Restklasse \(d+1\) und die \(n\) Produkte \(M_A D_i(f)\) der Restklasse \(d\) werden punktweise ausgewertet. Da der Faktor \(a_A(x)=\sum A_{ik}x_{ik}\) am Ursprung null ist, wird der Ursprung auch dann kostenlos behandelt, wenn \(d+1=0\) (insbesondere bei \(q=3\)). Damit kosten diese Produkte \((n+p)N_s\). In den \(s-1\) anderen Variablen liegt \(U_e f\) wieder in Restklasse \(d\), weil der abzogene Einzelgrad \(q-1\) das Gewicht nicht verändert. Sein Bild hat Dimension \(N_{s-1}\), und es wird mit nur einer linken Form \(A_{ik}\) multipliziert. Das gibt die behaupteten \(sN_{s-1}\) Randprodukte. Iteration des Blocks liefert die Schranke für \(L\).

**Hergeleitet.** Variante für \(q=2\) oder Restklasse null: Spaltenraum \(N_s+1\); beide Produkte mit Faktor \(a_A\) verschwinden am Ursprung; \(U_e\) hat Rang \(N_{s-1}+1\). Daher gilt auch \(R(\langle n,p,N_s+1\rangle)\le(n+p)N_s+s(N_{s-1}+1)\). Diese Variante ist nicht die oben angegebene \(q\ge3\)-Formel.

**Gerechnet.** \(N_s=qN_{s-1}+1\), also \(sN_{s-1}/N_s<s/q\). Bei \((4,2),q=29\) gibt dies eine Rate unter \(6+8/29\approx6{,}275862\); die projektive Schnittgeradenschranke aus #1655 ist \(6+7/24\approx6{,}291667\). Bei \((4,4),q=5\) ist \(N_{16}=38\,146\,972\,656\); die Rate unter 11,2 ist also **kein** praktikabler Block und kein Vorrang gegenüber irgendeinem konkreten Katalogverfahren. Für großes \(q\) bleibt die führende Konstante \(s-1\) der Schnittgeraden kleiner als die hier erhaltene Konstante \(s\). Es geht um zwei komplementäre obere Schranken, nicht um eine neue Größenordnung des Körperabstands.

**Gerechnet.** Der angehängte Prüfer bestätigt die Monom-Operatoridentität in vier Fällen (1.296, 419.904, 10.000 und 41.472 Vergleiche) und den vollen Rang der beiden verwendeten projektiven Auswertungen für \((s,q)=(4,3),(4,5)\) (je 40 bzw. 156). Das sind **nicht** Milliarden expliziter Brent-Koeffizienten des großen Blocks. Dafür liefert (1) die algebraische Reduktion.

## 2. Die versetzten und die dicht gekoppelten Basen

**Hergeleitet.** In diesem Modell sind \(x_t,y_s\) linke Auswertungsvektoren der beiden diagonalen Grundoperationen. Der Block \(E_{st}\) einer Reparatur muss außerhalb der Zieldiagonale in \(\langle x_t,y_s\rangle\) liegen. Auf der Diagonale muss er modulo dieser Formen die Zielmatrix liefern. Sei \(b\) die Anzahl der Positionen mit unabhängigem \(x_s,y_s\). Für eine alternierende 3-Form \(\omega\) auf dem acht-dimensionalen linken Koeffizientenraum ersetze in Block \((s,t)\) jeden linken Faktor \(\ell\) durch \(\omega(y_s,x_t,\ell)\). Die Grundoperationen verschwinden. Die Zielmatrix liefert eine Blockdiagonale, deren \(4\times2\)-Block an jeder wirklich versetzten Position für generisches \(\omega\) Rang zwei hat: Die möglichen Blöcke sind der Annihilator von \(\langle x_s,y_s\rangle\), also ein Raum der Dimension sechs. Ein linearer Raum nur aus Rang-\(\le1\)-Matrizen in \(4\times2\) hat höchstens Dimension vier, weil alle seine Rang-eins-Glieder eine gemeinsame linke oder rechte Richtung haben müssen. Für die generische Wahl kann man, falls nötig, zum algebraischen Abschluss erweitern. Ein Reparaturprodukt liefert in der großen Schnittmatrix Rang höchstens sechs: Die alternierende Form \(\omega(\cdot,\cdot,\ell)\) auf Dimension acht hat \(\ell\) im Radikal und geraden Rang, und Ein- und Ausgabefaktoren können den Rang nicht vergrößern. Also \(2b\le6\tau\).

**Hergeleitet.** Für einen **beliebigen invertierbaren Übergang** \(T\) steht als Zielblock \(T_{st}A\), nicht nur \(\delta_{st}A\). Wähle eine Rang-eins-Eingabematrix \(A_0\), auf der keine der endlich vielen Auswertungen null ist, und normalisiere beide Auswertungsfamilien auf \(A_0\). Das geht über einem unendlichen Erweiterungskörper, weil die Rang-eins-Matrizen den Matrixraum aufspannen; die Normierungen gehen in die jeweiligen festen Operatoren ein. Für einen Rang-eins-Zeugen \(B\) aus dem alten Eingabenetz setze \(X=\operatorname{diag}(x_t(B))\), \(Y=\operatorname{diag}(y_s(B))\). Wähle eine Abbildung \(\pi:K^4\to K^2\), die die Bilder von \(A_0\) und \(B\) annulliert, und \(J\) mit \(\pi J=I_2\). Nutze als 3-Form den Keil der drei linearen Funktionale \(A_0,B,J\) auf dem linken Koeffizientenraum und projiziere die Ausgaben mit \(\pi\). Der Zielschnitt ist \((TX-YT)\otimes I_2\); ein Reparaturprodukt liefert Rang höchstens zwei, denn die Kontraktion einer zerlegbaren 3-Form ist eine 2-Form vom Rang höchstens zwei. Daher \(\operatorname{rk}(TX-YT)\le\tau\).

**Hergeleitet.** Sei \(d=\dim\ker X\). Da \(T\) invertierbar ist, hat \(T(\ker X)\) Dimension \(d\), und auf diesem Raum hat \(Y\) Rang höchstens \(\tau\). Die Projektion von \(T(\ker X)\) auf die Nullkoordinaten von \(Y\) besitzt also mindestens \(d-\tau\) Dimensionen. In dem so erhaltenen Null-zu-Null-Block fallen bei \(A=B\) beide Grundprodukte weg. Die Zielmatrix ist der entsprechende Teilblock von \(T\) tensoriert mit \(B\), also von Rang mindestens \(d-\tau\). Folglich \(2\tau\ge d\). Für das volle Schnittgeraden-Netz ist \(d=\binom{k-1}{h-1}\). Dies gilt für beliebige **diagonale** Auswertungen auf der Ausgabeseite und beliebige Korrekturprodukte. Bei nichtdiagonalen \(Y\) darf man nicht einfach auf den Kern projizieren: Er kann das Bild schneiden.

## 3. Was die gekoppelten Kleinversuche tatsächlich gezeigt haben

| Versuch | Ergebnis und Umfang |
|---|---|
| Zyklisch versetzte Gerade-an-Gerade-Reparatur | Exakte Paarprüfung über ℚ, \((4,2)\), \(k=8,9,10,11,12\), \(m=8,36,120,330,792\): 0, 0, 10, 33, 72 brauchbare Paare für einzeln kompatible Produkte. Untergrenzen aus Einzelbeiträgen: 48, 216, 700, 1914, 4608. Vier-Eval-Rang vier schließt gemeinsame linke Formen aus; der Rang-drei-Rest wurde exakt nachgeprüft, kein rationaler Schluss nur aus modularer Rangabnahme. |
| Zwei verschiedene linke Formen, zwei Spalten | Bei Vorzeichenpaaren \(z,-z\) teilen die Rang-eins-Matrizen ihre Ausgaberichtung. Auf zwei Spalten können zwei Produkte den richtigen Beitrag dreier Diagonalpositionen liefern, mit notwendiger Kreuzaufhebung. Beim kleinen versetzten \(m=8\) ergeben 12 Patches und 12 Einzelbeiträge 36 Korrekturprodukte statt 48. Gesamt 84 statt 96 im versetzten Modell, weiterhin schlechter als unversetzt 76. Koeffizientenprüfung modulo 101. |
| Ein Vorzeichenast, drei Spalten | Zwei Produkte reparieren drei Spalten. Für drei Parameter \(b_i\) kann der Offdiagonalwert \(b_i+b_j\) als Rang-eins-Matrix ergänzt werden. Der ergänzte Diagonalwert \((b_i+b_j)(b_i+b_k)/(b_j+b_k)\) unterscheidet sich um \((b_i-b_j)(b_i-b_k)/(b_j+b_k)\) von \(2b_i\). Dieser Unterschied trägt genau den fehlenden Beitrag. Test mit \(a=5,\ b=1,2,3\) modulo 101: 576 Koeffizientenbedingungen. Vier Parameter auf einem Ast mit **beiden** Produkten voll getragen erzwingen dagegen wieder die wirkungslose Diagonale. |
| Zwei Vorzeichenäste, sechs Spalten, ein Schnittpunkt | Drei Produkte genügen anstatt der vier aus zwei getrennten Dreiern. Paare Punkte auf verschiedenen Ästen mit **verschiedenen** freien Parametern; der gemeinsame Schnittpunkt liegt auf beiden gekreuzten Geraden. Test modulo 101: 2.304 Koeffizientenbedingungen. Noch schlechter als zwei unversetzte Geraden. Die zwei Produkte würden auf jedem Ast jeweils zwei unabhängige Ein- und Ausgaberichtungen brauchen; die Nullblöcke zwischen den Ästen erzwingen dann beide linken Formen am gemeinsamen Schnittpunkt, wo schon die Diagonale des Dreiers Rang drei hätte. Dies ist ein lokaler Test. |
| Mehrere Schnittpunkte | Ein kleiner Dreieckstest in einer Ebene erreicht drei Reparaturprodukte für sechs Spalten, aber keinen Vorteil gegenüber den drei unversetzten Geraden. Der alternierende Schnitt in §2 schließt eine sublineare Reparatur bei flächendeckendem Versetzen ohnehin aus. Keine Suche nach größeren solchen Blöcken empfohlen. |

**Hergeleitet.** Expliziter Zweierpatch aus der Tabelle: Für Eingabeformen \(x_s,x_t\) und Ausgabewerte \(y_s,y_t\) wähle \(\lambda_1=x_s+y_t\), \(\lambda_2=x_t+y_s-\lambda_1\). Seien \(B_{x_t}=u v_i^\top\), \(B_{y_t}=u v_j^\top\) und \(B_{x_s}=u_s v_s^\top\). Term 1 hat Ausgabe \((u,u_s)\) und Eingabe \((v_i+v_j,v_s)\) auf \(s,t\); Term 2 Ausgabe \((u,0)\), Eingabe \((v_i,v_s)\). Auf \((s,t)\) wird der gemeinsame Faktor von \(\lambda_1+\lambda_2=x_t+y_s\) getragen; auf \((t,s)\) ist \(\lambda_1\) allein zulässig. Diagonal bleiben genau die drei angegebenen Beiträge modulo Ground-Auswertungen. Beim mathematischen Pilot sind \(x_s\) die Dualvektoren zu acht Vandermonde-Normalen und \(y_t\) wird durch Vorzeichenwechsel zugeordnet.

## 4. Hermite-Zwischenversuch und seine Grenze

**Hergeleitet.** Zwei lokale Werte (Wert und erster Ableitungskoeffizient) separat je Zentrum zu multiplizieren kostet drei Produkte. Diese lokale Rechnung addiert sich aber **nicht** zu einer Untergrenze für gemeinsam verarbeitete Zentren. Sei \(g(T)=\prod_i(T-t_i)^2\) vom Grad \(m\). Ein Produkt \(a_A f\) mit \(\deg a_A\le D\), \(\deg f<m\) lässt sich über einem unendlichen Körper mittels \(m+D\) einfacher Auswertungen vollständig rekonstruieren und anschließend modulo \(g\) reduzieren. Die Reduktion liefert sämtliche Doppelwerte. Das ist ein alternativer Grundbaustein mit kleinerem Aufpreis als die isolierten Jets.

**Hergeleitet.** Auf der Standardkurve mit Operatoren \(I,T,T^2,\ldots\) bleibt die Reparatur dagegen linear. Fixiere den skalaren Ein-/Ausgangskanal, dessen Ziel der \(T^2\)-Koeffizient ist. Erlaube sogar verschiedene Ein-/Ausgabeoperatoren \(X,Y\) für \(T\) und einen invertierbaren Übergang \(S\). Die Reparaturschnitte für die Koeffizienten von \(1,T,T^2\) seien \(E_0,E_1,E_2\), alle mit Bild in einem gemeinsamen Raum \(H\) der Dimension \(\le\tau\). Aus den drei Blockgleichungen folgt
\[
S=E_2-E_1X-YE_1+YE_0X.
\]
Also \(\operatorname{im}S\subseteq H+YH\) und \(m\le2\tau\), auch wenn die Operatoren Doppelwerte enthalten.

**Hergeleitet.** Bedingte Variante über Charakteristik null: Sieben Monomexponenten \(w_j\le D\) auf einer invertierbaren Parameter-Multiplikation liefern durch Schubfach eine nichttriviale binomiale Relation von Gesamtgrad \(O(D^{1/6})\) (Monome bis Grad \(L\) liefern \(\Theta(L^7)\) Gewichte im Intervall der Länge \(LD\)). Eine ihrer partiellen Ableitungen ist ein nichtnull Monom und daher invertierbar. Der Kommutator teleskopiert in \(O(L)\) gemeinsame Bildraumkopien und erzwingt \(\Omega(m/D^{1/6})\) Reparaturprodukte im Modell mit demselben Parameteroperator auf beiden Seiten. Wenn man zusätzlich die **vollständigen** Produkte der beiden Grundschichten wiederherstellt, kostet der Produktraum im relevanten Bereich \(D<m\) mindestens \(D\) Zusatzprodukte pro Schicht: Die Intervalle der Monomexponenten überlappen und füllen die Breite \(m+D\). Der Ausgleich beider Terme führt wieder zu \(m^{6/7}\); das ist kein Verbot für eine direkte Differenzmethode wie in §1.

**Offen.** §1 zuerst separat gegenlesen lassen (kritisch: Ableitung nur im nilpotenten Quotienten; Produkte im Auswertungsquotienten; Ursprung bei \(q=3\); Dimension der \(U_e\)-Bilder). Danach gezielter Literaturvergleich für die tatsächliche endliche Obergrenze. Nicht mit dem Prior-Art-Check der Schnittgeraden vermischen. Der theoretische zweite Term über unendlichen Körpern bleibt offen, und die erfolglosen Versätze rechtfertigen ausdrücklich keine allgemeine Ranguntergrenze.

## Anhang: Python-3-Prüfer

```python
from itertools import product

def test_operator(s,q):
    # q is prime in this test. Coefficients in F_q.
    count=0
    for ex in product(range(q),repeat=s):
        for i in range(s):
            for j in range(s):
                def der(e):
                    x=list(e); c=x[i]; x[i]-=1
                    return tuple(x),c
                def mulx(e):
                    x=list(e); x[j]=1 if x[j]==q-1 else x[j]+1
                    return tuple(x)
                a,c=der(mulx(ex))
                b,d=der(ex)
                acc={}
                def add(t,u):
                    if u: acc[t]=(acc.get(t,0)+u)%q
                add(a,c)
                if d: add(mulx(b),-d)
                if i==j:
                    add(ex,-1)
                    if ex[i]==q-1:
                        x=list(ex); x[i]=0; add(tuple(x),-1)
                assert not any(acc.values()),(s,q,ex,i,j,acc)
                count+=1
    return count

def rank(A,q):
    B={}
    for v in A:
        z=v[:]
        for j,c in enumerate(z):
            if c==0: continue
            if j in B:
                z=[(a-c*b)%q for a,b in zip(z,B[j])]
            else:
                B[j]=[(a*pow(c,-1,q))%q for a in z]
                break
    return len(B)

def test_projective(s,q):
    points=[x for x in product(range(q),repeat=s)
            if next((a for a in x if a),0)==1]
    N=(q**s-1)//(q-1)
    assert len(points)==N
    totals=[]
    from math import prod
    for d in (1,2):
        mons=[v for v in product(range(q),repeat=s)
              if sum(v)>0 and (sum(v)-d)%(q-1)==0]
        assert len(mons)==N
        A=[[prod(pow(a,b,q) for a,b in zip(x,v))%q for v in mons]
           for x in points]
        assert rank(A,q)==N
        totals.append(N)
    return tuple(totals)

if __name__=="__main__":
    for s,q in ((4,3),(8,3),(4,5),(9,2)):
        print("Operator",s,q,test_operator(s,q))
    for s,q in ((4,3),(4,5)):
        print("Auswertung",s,q,test_projective(s,q))

```
