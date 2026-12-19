Außerhalb der Stufen, ungeprüft, kein Status.

# Zweiter Rangterm: ein Produkt pro Schnittgerade

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Für \(h=np-1\), \(m=\binom{k}{h}\) und \(k\) verschiedenen nichtnull Körperelementen: \(R_K(\langle n,p,m\rangle)\le(n+p)m+\binom{k}{h-1}\). | hergeleitet: Rang-eins-Hyperflächen, explizite lineare Ausgleichsmatrizen | unabhängige Gegenlesung und Literaturabgrenzung |
| An derselben Breite beträgt der Zuschlag in [Astras Produktregel-Konstruktion](https://github.com/Justus42/matmul-rank-n2m/blob/ae8d46feab3b80fe171a34149635131e03a61995/erkundung/moonshots/openrouter/astra-steigung-n2m.md) \(p\binom{k}{h-1}\). Der neue Zuschlag ist also \(1/p\) davon; der Exponent bleibt gleich. | gerechnet aus beiden Formeln | keine Aussage über minimale Ränge |
| Über \(\mathbb F_q\), \(q>h\), ergibt sich \(L_{\mathbb F_q}(n,p)\le n+p+h/(q-h)\). | hergeleitet: \(k=q-1\) und Blocksumme | keine Aussage über eine scharfe Körperabstandskonstante |
| Wenn jeder Korrekturterm außerhalb der Diagonale für sich schon im Spann der passenden zwei Auswertungsformen liegt, braucht das Modell in Charakteristik null \(\Omega_h(m^{1-1/h})\) Korrekturprodukte. | hergeleitet: unabhängige Geradenrichtungen an jedem Punkt, elementarer Polynom-Beweis | Korrekturen mit Aufhebung zwischen verschiedenen linken Richtungen sind nicht erfasst |
| Verstreute Punkte allein reichen nicht für \(o(\sqrt m)\) im betrachteten Direktmodell; niedriggradige Ausgaberäume und die getesteten relationsbasierten Kandidaten fallen bereits einseitig aus. | hergeleitet / gerechnet, §5 | globale gekoppelte Korrektur bleibt offen |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Vergleichsstand für Astras Bericht: öffentliches Repo Justus42/matmul-rank-n2m, Commit ae8d46feab3b80fe171a34149635131e03a61995; dies ist kein Claim zum aktuellen Branch-Status. Der übrige Inhalt stammt aus diesem Forschungsstrang. Keine Repo-Änderung, kein Lean und keine Prüfung einer Prioritätsbehauptung. Hier ist \(n,p\ge2\).

## 1. Expliziter Bau

**Hergeleitet.** Identifiziere die Koeffizienten eines Polynoms vom Grad höchstens \(h=np-1\) mit einer \(n\times p\)-Matrix, zeilenweise. Schreibe \(\langle A,a\rangle=\sum A_{ij}a_{ij}\), ohne Transposition des einseitig flach geschriebenen Vektors. Ein Punkt \(I\) ist eine \(h\)-Teilmenge von \(k\) verschiedenen nichtnull Parametern \(z_1,\dots,z_k\) aus \(K\). Sein Vektor \(a_I\) ist der Koeffizientenvektor von
\[
a_I(Z)=\prod_{i\in I}(1-Z/z_i).
\]
Setze \(\lambda_I(A)=\langle A,a_I\rangle\). Die \(m\) Spalten des rechten Faktors sind frei und werden mit \(I\) indiziert. Es wird keine Auswertungsannahme an diese Eingabespalten gemacht.

**Hergeleitet.** Für eine \((h-1)\)-Teilmenge \(S\) ist der feste Richtungsvektor \(d_S\) der Koeffizientenvektor von
\[
d_S(Z)=Z\prod_{i\in S}(1-Z/z_i).
\]
Die auf dieser Gerade liegenden Punkte sind \(I=S\cup\{i\}\), \(i\notin S\). Für zwei von ihnen ist \(a_I-a_J=\delta_{IJ}d_S\) mit \(\delta_{IJ}=z_j^{-1}-z_i^{-1}\ne0\) für \(J=S\cup\{j\}\). Insbesondere liegt \(d_S\) im Spann von \(a_I,a_J\).

**Hergeleitet.** Die Matrix \(B_i=(z_i^{pr+c})_{0\le r<n,\ 0\le c<p}\) hat Rang eins: \(B_i=u_i v_i^\top\) mit \(u_i=(z_i^{pr})_r\), \(v_i=(z_i^c)_c\). Ihre Koeffizientenpaarung mit einem Polynomvektor ist dessen Wert bei \(z_i\). Sei \(J_0\) der Matrixeintrag in Position \((0,0)\), als Elementarmatrix. Am Punkt \(I\) gilt die Identität in \(A\)
\[
 A=\lambda_I(A)J_0+
   \sum_{i\in I}\langle A,d_{I\setminus i}\rangle
       \frac{B_i}{d_{I\setminus i}(z_i)}. \tag{1}
\]
Zur Prüfung paaren wir die rechte Seite nacheinander mit \(a_I\) und allen \(d_{I\setminus i}\). Die Paarungen sind dieselben wie für \(A\), weil jede fremde Auswertung eine Nullstelle trifft, \(a_I(0)=1\) und \(d_S(0)=0\). Dieselben Paarungen zeigen, dass diese \(h+1\) Vektoren eine Basis bilden. Die Nenner sind nichtnull.

**Hergeleitet.** Pro Gerade \(S\) verwende genau **ein** Produkt:
\[
 \langle A,d_S\rangle\,\left(
       \sum_{j\notin S}
       \frac{v_j^\top b_{S\cup\{j\}}}{d_S(z_j)}
       \right).
\]
Sende sein Ergebnis mit Ausgabefaktor \(u_i\) auf die Spalte \(S\cup\{i\}\). Der Beitrag des Produkts vom rechten Eingang \(J=S\cup\{j\}\) zur Ausgabe \(I=S\cup\{i\}\) ist somit \(\langle A,d_S\rangle C_{IJ}\), wobei \(C_{IJ}=u_i v_j^\top/d_S(z_j)\). Auf der Diagonale fehlen nach (1) nur die \(\lambda_I(A)J_0\)-Beiträge.

**Hergeleitet.** Beide linearen Blockoperatoren \(P,Q:(K^p)^m\to(K^n)^m\) haben außerhalb der Diagonale den Block \(C_{IJ}/\delta_{IJ}\), wenn \(I,J\) auf einer gemeinsamen Gerade liegen, sonst Null. Auf der Diagonale ist \(P_{II}=J_0,\ Q_{II}=0\). Schreibe \(D_A\) für diagonale Skalierung mit \(\lambda_I(A)\), im jeweiligen Eingabe- oder Ausgaberaum. Dann ist
\[
 AB=\big(PD_A-D_AQ\big)b + \text{Summe der Geradenprodukte}.
\]
Außerhalb der Diagonale liefert der Operatorblock \((\lambda_J-\lambda_I) C_{IJ}/\delta_{IJ}=-\langle A,d_S\rangle C_{IJ}\). Auf der Diagonale gilt (1). \(PD_A b\) kostet \(pm\) Produkte, \(D_AQb\) kostet \(nm\). Die Anzahl der Geraden ist \(\binom{k}{h-1}\). Damit ist die exakte Identität bewiesen. Diese Produktzählung ist keine Aussage über Additionen, Koeffizientenwachstum oder Laufzeit.

## 2. Konsequenzen und Größen

**Gerechnet.** Astras Grad ist \(d=k-h\), daher \(N_d=\binom{k}{h}=m\) und \(N_{d+1}-N_d=\binom{k}{h-1}\). Der neue Zuschlag pro Spalte ist \(h/(k-h+1)\), statt \(ph/(k-h+1)\) für die betreffende Orientierung bei Astra. Symmetrisiert ist bei Astra der günstigere Faktor \(\min(n,p)\), und hier bleibt der Faktor eins. Über endlichen Körpern gibt \(k=q-1\) bei \(q>h\) die oben genannte Schranke via Wiederholung des endlichen Blocks. Für die Dichotomie im Dachsatz ist das eine Verbesserung der **oberen** Konstante, keine neue untere Schranke.

**Hergeleitet.** Über unendlichen Körpern kann man auch jede Breite \(m\) statt nur die Binomialbreiten bedienen. Nimm die größte Binomialbreite \(M\le m\) und addiere eine Zerlegung für die restlichen \(m-M=O(m^{1-1/h})\) Spalten. Für diesen Rest gibt bereits Nullauffüllung auf die nächste Binomialbreite einen Zuschlag \(O((m-M)^{1-1/h})\). Damit folgt
\[
R-(n+p)m\le
\frac{h}{(h!)^{1/h}}\,m^{1-1/h}
+O_{n,p}\bigl(m^{(1-1/h)^2}\bigr).
\]
Hier ist der Hauptkoeffizient des *bewiesenen Zuschlags in der Obergrenze* gemeint, nicht der des unbekannten minimalen Zuschlags.

**Gerechnet.** Bei \((4,2)\) ist \(k=26\) der erste Spezialblock, dessen Rate unter \(108/17\) fällt: \(m=657800\). Bei \((4,4)\), \(k=18\), ergibt sich \(m=816\), \(r=9588\), gegenüber \(9792\) für die reine \(12m\)-Kachelung. Bei \(k=19\) sind es \(m=3876\), \(r=42636\), also \(11m\). Der Vergleich ist allein gegen diese Kachelungen; weder aktueller Katalog-Bestwert noch Rechenzeit sind hier geprüft.

## 3. Warum die Gerade allein den Exponenten nicht ändert

**Hergeleitet.** Betrachte dieselbe Grundarchitektur \((n+p)m\) mit beliebigen linearen Vor- und Nachoperatoren. Fordere zusätzlich: Jedes einzelne Korrekturprodukt hat für jeden von ihm nichtnull bedienten Offdiagonalblock \(I,J\) seinen linken Faktor in \(\langle a_I,a_J\rangle\). Die Auswertungspunkte seien paarweise projektiv verschieden und im selben affinen Chart. Dann entspricht jeder Korrekturterm höchstens einer nötigen Gerade: Zwei verschiedene Punkte, die der Term auf der Diagonale mit einer nichttrivialen Richtung modulo \(a_I\) trifft, bilden auch ein Offdiagonalpaar in seinem Rang-eins-Träger. Ihre Gerade enthält deshalb den linken Faktor. Gibt es mehr solche Punkte, liegen sie alle auf derselben Gerade. Bei nur einem Punkt ergänze die Gerade durch den Punkt und den (projektiv verschiedenen) linken Faktor; bei keinem zähle den Term nicht.

**Hergeleitet.** Modulo \(a_I\) verschwindet am Punkt \(I\) der Beitrag der Grundoperation. Die diagonale Zielabbildung \(A\mapsto A\) liefert dort alle \(h\) unabhängigen linken Richtungen modulo \(a_I\). Die gezählten Geraden durch \(I\) müssen also \(h\) unabhängige affine Richtungen liefern. Folglich sind die \(m\) Punkte Knoten von \(N\le\tau\) Geraden mit \(h\) unabhängigen Richtungen an jedem Knoten, wobei \(\tau\) die Zahl der Korrekturprodukte ist. Auch gruppenweise darf man schon kompatible Produkte mit gleichem projektivem Linksfaktor zusammenfassen: Entferne einen eventuellen Punkt mit diesem Linksfaktor. Außerhalb dieser Zeile und Spalte ist die Gruppenabbildung nach den Geraden durch den Faktor blockdiagonal. Jede tatsächlich benutzte Geradenkomponente kostet mindestens einen Rang der Gruppenabbildung. Der Schluss gilt damit ebenfalls, wenn die Kompatibilität nur gruppenweise für **gleiche** Linksfaktoren gefordert ist.

**Hergeleitet.** Elementarer Polynomschritt in Charakteristik null: Wähle \(D\) mit \(\binom{D+h}{h}>m\), \(D=O_h(m^{1/h})\). Wäre \(m>ND\), dann entferne wiederholt jede Gerade mit höchstens \(D\) verbliebenen Knoten und gleichzeitig diese Knoten. Es bleibt mindestens ein Knoten; alle dort benötigten Geraden haben mehr als \(D\) Knoten. Ein von null verschiedenes Polynom minimalen Grades \(\le D\), das auf den restlichen Knoten verschwindet, verschwindet identisch auf jeder verbliebenen Gerade. Seine Ableitungen verschwinden an jedem Knoten, weil dessen Richtungen spannen. Eine in Charakteristik null nichtnull Ableitung liefert ein Polynom kleineren Grades, Widerspruch. Daher \(\tau\ge N\ge m/D=\Omega_h(m^{1-1/h})\). Das ist **keine** Untergrenze für beliebige Zerlegungen oder für Reparaturen, deren unzulässige Offdiagonalbeiträge erst zwischen verschiedenen Linksfaktoren verschwinden.

## 4. Prüfstand und nächster Schritt

**Gerechnet.** Der Python-Prüfer im Anhang konstruiert dieselbe Punkt-Geraden-Inzidenz und prüft jeden Koeffizienten der Blockidentität modulo 101. Die Herleitung oben gilt exakt über den angegebenen Körpern; der modulare Lauf ist ein zusätzlicher Implementationscheck, kein Ersatzbeweis. Die Ergebnisse stehen unter dem Programm.

**Offen.** Für einen kleineren Exponenten muss der nächste Bauversuch über die vorstehende Klasse hinaus: Korrekturprodukte müssen Offdiagonalbeiträge zulassen, die sich erst zwischen verschiedenen linken Richtungen aufheben. Das ist der konstruktive Prüfstein, nicht eine dichtere Gerade-Anordnung. Für die Gegenlesung würde ich zuerst (1), die Faktoren \(B_i\) und das Vorzeichen von \(PD_A-D_AQ\) prüfen lassen, danach die Trennung von Einzelterm- und Gruppenbarriere. Eine Literatur- oder Prioritätsaussage ist noch nicht geprüft.

## 5. Herkunft des Zwischenstands

**Hergeleitet / gerechnet.** Die zuvor geprüften Varianten sind hier als Wegweiser dokumentiert. Sie sind nicht als allgemeine Ranguntergrenzen zu lesen.

| Versuch | Ergebnis und genauer Umfang |
|---|---|
| Beide Leibniz-Zwischenergebnisse gemeinsam, aber separat rekonstruierbar | Über \(\mathbb Q\) bei \((4,2)\) exakter gemeinsamer Ausgaberang \(4N_d+2N_{d+1}-(d+3)\binom{d+4}{3}\). Die duale Produktregel reduziert den Kern auf die Syzygien der generischen \(2\times4\)-Variablenmatrix. Ihr Kokern in Grad \(h'=d+1\) hat Normalformen für die \(z\)-Monome vom Grad \(h'\) und \(u,v\)-Monome vom Grad \(h'+1\), also \((h'+2)\binom{h'+3}{3}\). Hergeleitet; Grade 1–5 modulo 101 nachgerechnet. Hauptzuschlag nicht sparbar. |
| Direkte Kommutator-Korrektur / feste Kurve | Wenn eine Koordinate ein Polynom vom Grad \(D\) in einer anderen ist, erzwingt die Kommutatoridentität \(m\le D\tau\). Nach Abzug von \(P-Q\) über die konstante Koordinate haben alle Fehlerschnitte gemeinsamen Ausgabeträger \(H\); Polynomteleskopie gibt \(K^m=H+TH+\cdots+T^{D-1}H\) im benutzten Einzelschnitt. |
| Rechteck mit gewöhnlicher Randableitung | \(m=L^7\). Führende Korrektur \(11L^6\); ein fixer linker Schnitt liefert mindestens \(11(L-2)^6\), weil die sieben einzelnen Randflächen nach Beschränkung der anderen Koordinaten auf Innenräume unabhängig sind. Das schließt andere Vor- und Nachoperatoren nicht aus. Genau diese Änderung lieferte später die Gerade-Korrektur mit \(10L^6\), zusätzlich an drei Gittern bis \(m=432\) modulo 101 getestet. |
| Gewöhnliches Simplex-Gitter mit beliebigen Vor- und Nachoperatoren | Auf einer Randfläche mit festem, nichtnull Koordinatenwert fällt die Grenzoperation bei einer linken Matrix vom Rang zwei aus. Die Korrektur braucht dort mindestens \(2\binom{d+6}{6}\) Produkte. Das sind **nicht** die Punkte aus §1: Hier werden die Gitterpunkte von einem unteren ganzzahligen Indexsimplex genommen, nicht aus Schnittpunkten generischer Rang-eins-Hyperflächen. |
| Generische verstreute Punkte: zweiseitiger Fehler | In zwei Diagonalkoordinaten gibt es eine Relation \(F(T,U)=0\) mit Bidegraden \(<a,<b\), wenn \(ab>m\). Generisch kann man beide partiellen Ableitungen an allen Punkten nichtnull wählen: Für jeden ausgewählten Punkt sind dessen Auswertung und die entsprechende Ableitung unabhängig; weitere Auswertungen lassen sich über einem unendlichen Körper unabhängig ergänzen. Für jeden einzelnen Term von \(F\) trennt die Kommutator-Produktregel erst die \(T\)-, dann die \(U\)-Potenzen. Die erste Fehlerfamilie hat gemeinsamen **Ausgabe**träger in \(a-1\) aufgeschobenen Kopien; die zweite gemeinsamen **Eingabe**träger in \(b\) Kopien (einschließlich der Korrektur für \(P-Q\)). Wählt man die zwei Koordinaten in verschiedenen Zeilen und Spalten abseits des konstanten Eintrags, hat der abgeleitete Sollblock Rang zwei pro Punkt. So \(2m\le(a+b-1)\tau\). Rechteckige Interpolation an vier kleinen Stichproben modulo 1009 geprüft. Kein Ausschluss von \(O(\sqrt m)\). |
| Linearer Test für feste Reparaturräume | Für jedes \(I,J\) außerhalb der Diagonale muss \(E_{IJ}\) im Spann \(a_I,a_J\) liegen. Auf der Diagonale ist \(E_{II}\) modulo \(a_I\) die Zieloperation. Bei vorgegebenen Trägern sind diese Bedingungen linear. Einseitiger Schnelltest bei festem \(J\): Modulo \(a_J\) müssen zwei Folgenspalten in \(H\) liegen und außerhalb \(J\) durch die Quotienten der Koordinatendifferenzen verbunden sein; die vorgeschriebene Diagonale verhindert die Nulllösung. Bei niedriggradigem polynomiellen \(H\) macht die Eindeutigkeit der Auswertung diese außerdiagonale Beziehung zu einer Identität, die auch am Knoten gilt und den Sollwert verhindert. Fünf relationsbasierte Paare an je vier Stichprobenbreiten \(12,20,30,42\) ergaben nur die Nullkorrektur. Der einseitige Test verwarf sechs Varianten auf je sechs Stichprobenbreiten bis 110, modulo 101. Beispiele, kein Ausschluss aller angepassten Räume. |
| Gerade als gemeinsamer Träger | Der positive Gittertest zeigte erstmals, dass die linearen Kompatibilitätsbedingungen einen echten Bau liefern. §1 ersetzt die kartesischen Achsen durch die Schnittgeraden der Rang-eins-Hyperflächen; dadurch genügt ein Produkt pro Gerade. |

## Anhang: Prüfer (Python 3)

```python
from itertools import combinations
from math import comb

def verify(n,p,k,mod=101):
    h=n*p-1
    assert h <= k < mod
    params=list(range(1,k+1))
    records=list(combinations(params,h))
    index={I:s for s,I in enumerate(records)}
    lines=list(combinations(params,h-1))
    def poly(I):
        v=[1]
        for z in I:
            w=[0]*(len(v)+1)
            for i,a in enumerate(v):
                w[i]=(w[i]+a)%mod
                w[i+1]=(w[i+1]-a*pow(z,-1,mod))%mod
            v=w
        return v
    def outer(i,j):
        return [pow(i,p*r,mod)*pow(j,c,mod)%mod for r in range(n) for c in range(p)]
    av=[poly(I) for I in records]
    # R: line-products. P, Q: fixed linear maps after/before pointwise products.
    blocks={}
    for S in lines:
        d=[0]+poly(S)
        inc=[(i,index[tuple(sorted(S+(i,)))]) for i in params if i not in S]
        for j,t in inc:
            denom=sum(a*pow(j,q,mod) for q,a in enumerate(d))%mod
            assert denom
            for i,s in inc:
                B=[b*pow(denom,-1,mod)%mod for b in outer(i,j)]
                C=blocks.setdefault((s,t), [])
                C.append((d,B))
    count=0
    z=[0]*(h+1)
    for s,a_s in enumerate(av):
        for t,a_t in enumerate(av):
            pieces=blocks.get((s,t),[])
            if s==t:
                P=[1]+z[1:]; Q=z
            elif pieces:
                assert len(pieces)==1
                d,B=pieces[0]
                delta=(a_s[1]-a_t[1])%mod
                assert delta
                assert all((u-v-delta*w)%mod==0 for u,v,w in zip(a_s,a_t,d))
                P=Q=[b*pow(delta,-1,mod)%mod for b in B]
            else:
                P=Q=z
            for j in range(h+1):
                for v in range(h+1):
                    C=sum(d[j]*B[v] for d,B in pieces)
                    assert (a_t[j]*P[v]-a_s[j]*Q[v]+C-(s==t and j==v))%mod==0
                    count+=1
    m=len(records)
    return (n,p,k,m,(n+p)*m+len(lines),count)

if __name__=="__main__":
    for n,p,k in [(4,2,8),(4,2,9),(4,2,10),(3,3,10),(4,4,17)]:
        print(verify(n,p,k))
    for n,p,k in [(4,2,26),(4,4,18),(4,4,19)]:
        h=n*p-1; m=comb(k,h)
        print("Vergleich",n,p,k,m,(n+p)*m+comb(k,h-1))

```

**Gerechnet.** Prüfläufe modulo 101, Tupel (n, p, k, m, Produkte, Koeffizienten):

```text
(4, 2, 8, 8, 76, 4096)
(4, 2, 9, 36, 300, 82944)
(4, 2, 10, 120, 930, 921600)
(3, 3, 10, 45, 390, 164025)
(4, 4, 17, 136, 1768, 4734976)
```

## Nachrechnung (Begleitchat)

**gerechnet.** Der Prüfer lief am 19.12. unverändert. Alle fünf Blockidentitäten modulo 101 bestanden, die Tupel sind wie angegeben, ebenso die Vergleichszeilen (4,2,26), (4,4,18) und (4,4,19). Von Hand nachgerechnet: (4,2,8) ergibt 6 · 8 + C(8,6) = 76.

**Einordnung (Begleitchat).** Die neue Obergrenze L_{F_q} ≤ n + p + h/(q − h) mit h = np − 1 schlägt die symmetrisierte Astra-Schranke n + p + min(n,p)·h/q genau dann, wenn q > h·min(n,p)/(min(n,p) − 1) ist, also bei großem q. Der Einseiter behauptet keine Optimalität der Konstanten und bleibt damit gültig. Die Herleitung §§1 und 3 ist nicht gegengelesen.

## Prüfvermerk zur Gegenlesung (Begleitchat)

Geminis Gegenlesung liegt in `gemini-gegenlesung-schnittgeraden-reye107.md`. Die Ergänzung k = q (t-Parameter, t = 0 erlaubt) ist in `schnittgeraden-ergaenzung-k-gleich-q.md` abgelegt und dort über F₃ bis F₁₁ nachgerechnet.
