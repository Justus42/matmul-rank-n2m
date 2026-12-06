Außerhalb der Stufen, ungeprüft, kein Status.

# Der nichtkollineare Träger bei $\rho=3$ in $A_9$

**hergeleitet (Prosa)** — Der mittlere Pfadkoeffizient liefert eine ternäre Vektorquartik $\Phi$, die nur von der direkten Y-Zerlegung abhängt. Für den verlangten Zweig muss ihr Koeffizientenrang höchstens sechs sein. Das schließt über $\mathrm{GF}(8)$ sämtliche Systeme mit neun Y-Punkten aus. Über $\mathrm{GF}(16)$ gibt es dagegen ein direktes Blocksystem vom Quartikrang fünf mit neun vollständig inzidenten Geraden und einer leeren Defektgeraden auf der Ebene der gekoppelten Pfadbilder. Dort scheitert die Fortsetzung an den Operatoren. Für den allgemeinen Fall bleibt eine simultane Interpolation binärer Quadriken an den Blöcken offen.

## Eingänge und Träger

**übernommen (Quelle)** — Voraussetzungen sind der bewegte SC/FE-Rahmen und das Profil aus §0 von [A-Familie](../chatgpt-a-familie-9-11.md). Ich benutze dort §1.3, §§2–3, ferner [(A), (B) und den Inzidenzausschluss](astra-a-familie.md), [(C7)–(C14), (C21)](../chatgpt-a9-uomega7-defektgerade.md) und [§2 der Gegenlesung](../gegenlesung-b10-a9-claude.md). Es geht ausschließlich um $u_\Omega=7,\ D=Fk,\ \rho=3$ mit nichtkollinearem $K$. Die Normalen der zehn Rohgeraden sind auf ternären Kubiken unisolvent, d. h. die zehn Auswertungen sind unabhängig. In (15) sind die zehn Spalten bis auf die von null verschiedenen Zeilengewichte genau die Monome $n_i n_j^2$ und $n_0n_1n_2$.

**hergeleitet (Prosa)** — Schreibe $P^2=P\otimes P$, $P^{[2]}=(P_i^2)_i$. Es gilt $\mathcal V=\bigoplus_P X_P$ von Dimension 17 mit $X_P\subset P^2\otimes(P^{[2]})^\perp$. Die Koeffizienten des Pfades auf $L=\mathbb P\ker n$ spannen $U_L=\Gamma^2(\ker n)\otimes Fn^{[2]}$. In einem Rohrahmen $a,b$ ist der Pfad $\lambda(xa+yb)^2\otimes n^{[2]}$. Mit $A_n=\sum n(P)\operatorname{pr}_P$ und $P_0=1$ gilt $\pi_0 A_n=\pi_n$. Die Blockinvarianz von $T,N$ und $A_nz=s_\omega k$ geben für die drei Koeffizienten die Bilder $s_\omega(k,Tk,Nk)$. Auf jeder Defektgeraden ($s_\omega\ne0$) ist $J_L=A_n|_{U_L}$ also injektiv. Ihr Kern ist $U_L\cap\bigoplus_{P\in L}X_P$. Damit ist jede Markierung dort unmöglich. Die Blockgleichung $n(P)z_{\omega,P}=s_\omega k_P$ gibt $K\cap L=\varnothing$. Auf allen nichtdefekten Rohgeraden ist $J_L=0$. Mindestens eine Gerade ist defekt nach dem Inzidenzausschluss. Diese Schlüsse benutzen keine Aussage aus (C18) über einen Schnittpunkt.

**hergeleitet (Prosa)** — Zur Kontrolle der benutzten Inzidenzgrenze: Bei $J_L=0$ auf allen zehn Geraden liefert die quartische Projektion auf jeder regulären Geraden drei Markierungen, auf jeder Ausnahmegeraden acht Blockdimensionen (Bildrang fünf, Kernrang drei). Drei Ausnahmen kosten mindestens $24-6>17$. Bei zwei Ausnahmen bleiben außerhalb höchstens drei Dimensionen für mindestens acht Markierungen, bei einer höchstens neun für mindestens 18. Die jeweiligen Kapazitäten sind fünf und 17, da ein Einerblock höchstens eine, ein Zweierblock höchstens vier Markierungen trägt (fünf konkurrente Geraden verletzen den Kubikrang). Ohne Ausnahme sind 30 Markierungen nötig. Mit $b\le8$ Zweierblöcken und $f$ vierfach markierten Punkten sind höchstens $17+b+f$ verfügbar. Zwei vierfach markierte Punkte müssen eine Rohgerade teilen, sonst decken ihre Büschel und ein drittes für die beiden Restgeraden alle zehn ab, im Dualraum eine verschwindende Kubik. Drei solche Punkte auf derselben Rohgeraden sind aus demselben Grund unmöglich. Daher $f\le5$. Bei $f=5$ sind alle zehn Geraden die Paarverbindungen der fünf Punkte; jeder weitere Punkt sieht höchstens zwei disjunkte Paare. Die Kapazität ist dann höchstens $20+7$, sonst höchstens 29. Der folgende Defekttest nutzt zusätzlich die Tensoren selbst.

**hergeleitet (Prosa)** — Es gilt sogar $\lvert K\rvert\ge6$. Alle drei unabhängigen Vektoren $k,Tk,Nk$ liegen in $X_K\cap\ker\pi_0$, weil $k\in\ker(\pi_0,\pi_0T,\pi_0N)$. Schreibe ihre Blockkomponenten als $P^2\otimes g_P$. Die Kontraktion ist die Abbildung
$$
  (g_P)_P\longmapsto\sum_{P\in K}P\otimes g_P,\qquad
  g_P\in(P^{[2]})^\perp .
$$
$K$ enthält einen projektiven Rahmen. Tatsächlich kann kein Punkt allein außerhalb einer Geraden mit allen übrigen liegen, denn die Kontraktion der Gleichung für $k$ mit der Geradennormalen würde seine Komponente töten. Ein nichtkollineares Dreieck allein ist aus demselben Grund unmöglich. Sind drei Punkte kollinear, wähle zwei äußere Punkte und auf der Geraden zwei Punkte verschieden von ihrem Verbindungsschnitt. Sonst genügen beliebige vier Punkte. Auf den **vollen** Fasern eines Rahmens hat die Abbildung Rang acht. Ein annihilierendes Matrixfunktional $B$ muss $BP\in FP^{[2]}$ an allen vier Punkten erfüllen. In Rahmenkoordinaten $e_0,e_1,e_2,(1,1,1)$ ist $B$ zunächst diagonal, dann skalar. Bei höchstens fünf Trägerpunkten hätte deshalb selbst der Kern auf den vollen Fasern Dimension höchstens $2\lvert K\rvert-8\le2$.

**hergeleitet (Prosa)** — Für eine **leere** Defektgerade ($d_L=0$) folgt $\lvert K\rvert\ge8$. Dann liegt $U_L$ nach der Blockgleichung ganz in $X_K$. Eine Quadrik $f$, die auf $K$ verschwindet, annihiliert durch Paarung mit den ersten beiden Faktoren auch $U_L$. Ihre Einschränkung auf $L$ ist also als binäre Form null. Damit wäre $f=n h$ mit $h$ linear, und $h$ müsste auf dem nichtkollinearen $K$ außerhalb von $L$ verschwinden. Folglich hat die Matrix der Spalten $P^2$ für $P\in K$ Rang sechs. Projiziere nun die Darstellung jedes $u\in U_L$ blockweise im letzten Faktor modulo $Fn^{[2]}$. Auf jeder beteiligten Faser ist diese Projektion injektiv, da $n(P)^2\ne0$. Die projizierten Komponententupel der drei Basisvektoren von $U_L$ bleiben unabhängig, ihre Tensorsummen sind null. Sie liegen also im Kern der Spaltenmatrix $(P^2)_P$ tensoriell mit dem zweidimensionalen Quotienten. Das gibt $3\le2(\lvert K\rvert-6)$.

## Ein Quartiktest ohne Rohrahmen

**hergeleitet (Prosa)** — Bezeichne mit $E_0,E_1,E_2$ die gemischten Tensoren $e_j\otimes e_k+e_k\otimes e_j$ zum jeweiligen komplementären Indexpaar. Setze in festen Koordinaten
$$
  m(n)=\Big(\sum_i n_i E_i\Big)\otimes n^{[2]},\qquad
  \Phi(n)=A_n m(n),\qquad
  R_\Phi=\dim\langle\text{die 15 Koeffizientenvektoren von }\Phi\rangle .
$$
Für $n=a\times b$ ist $m(n)=(a\otimes b+b\otimes a)\otimes n^{[2]}$. Bei anderer Normierung ändert sich die Richtung nicht. Das ist der Nucleus des Veronesekegelschnitts in $\mathbb P U_L$, also die gemeinsame Richtung seiner Tangenten in Charakteristik zwei. Für die Rechnung genügt die explizite Formel. $\Phi$ ist homogen vom Grad vier und $\pi_0\Phi(n)=\pi_n m(n)=0$. Auf einer nichtdefekten Rohgeraden ist ihr Wert null. Auf einer defekten ist er ein von null verschiedenes Vielfaches von $Tk$. Gerade hier zählt, dass **derselbe** Vektor $Tk$ auf allen Blöcken und für alle Normalen auftritt.

**hergeleitet (Prosa)** — Die zehn Quartikauswertungen haben Rang zehn. Zu jeder Stelle wähle ihre kubische Lagrangeform und multipliziere sie mit einer dort nichtverschwindenden Linearform. Das liefert zehn unabhängige Auswertungsbilder auch über endlichen Körpern. Der Raum verschwindender Quartiken hat folglich Dimension $15-10=5$. Die skalaren Koordinatenquartiken von $\Phi$ spannen einen Raum der Dimension $R_\Phi$, dessen Auswertung nach dem vorigen Absatz Rang eins hat. Damit
$$
                         R_\Phi\le 5+1=6. \tag{I}
$$
Das ist eine Schranke vor der Wahl von $K$, $a_\omega,b_\omega$, $T_P,N_P$ oder den $\beta_t$. Sie ist auch bei nur einer Defektgeraden erforderlich.

**hergeleitet (Prosa)** — Projektive Punktvertreter sind im Test zulässig. Ein Ersatz $P\mapsto c_P P$ multipliziert $\Phi$ mit dem festen invertierbaren Blockoperator $\bigoplus_P c_P I$. Ein Koordinatenwechsel $C$ wirkt auf den ersten beiden Faktoren mit $C$ und auf dem letzten mit $(C^{[2]})^{-T}$; die Darstellung des gemischten Tensors durch das Kreuzprodukt ändert sich zusätzlich um einen gemeinsamen Determinantenfaktor. Die Variablen der Quartik erfahren einen invertierbaren linearen Wechsel. Alle diese Operationen erhalten $R_\Phi$.

## Was von den Operatoren übrig bleibt

**hergeleitet (Prosa)** — Für festes $X_\bullet$ und feste Normalen lässt sich der **ganze Vergleich der defekten Pfade** ohne lokale Operatorunbekannte vornehmen. Berechne $J_L$ sowie den algebraischen Kegelschnitt
$$
  C_L=\{[\,J_L(v^2\otimes n^{[2]})\,]:[v]\in L\}
     \ \subset\mathbb P(\operatorname{im}J_L)
$$
bei Rang drei. Verglichen werden die Ebenen und ihre quadratischen Gleichungen. (C21) verlangt für alle Defektgeraden dieselbe Ebene und denselben Kegelschnitt. Umgekehrt reicht diese Gleichheit für die gemeinsame Parametrisierung ihrer **Bilder**. Jeder $J_L$ identifiziert die eingebettete Veronese mit dem gemeinsamen glatten, gespaltenen Kegelschnitt. Zwei solche Parametrisierungen unterscheiden sich durch einen projektiven Automorphismus von $\mathbb P^1$, also ein Element von $\mathrm{PGL}_2(F)$. Nach diesem Rahmenwechsel sind die drei Vektorkoeffizienten auf jeder Geraden bis auf *einen* gemeinsamen Skalar dieselben. Denn zwei Basen quadratischer Formen mit derselben projektiven Parametrisierung unterscheiden sich nur durch einen Gesamtfaktor. Rückprojektion auf $P\in K$ teilt alle drei Koeffizienten durch dasselbe $n(P)$. Bei nur einer Defektgeraden ist der Vergleich zwischen Geraden leer. Die Fortsetzung auf die übrigen Pfade ist in beiden Fällen eine eigene Bedingung.

**hergeleitet (Prosa)** — Ein lokaler Test dafür ist oft sofort entscheidend. Hat $\operatorname{pr}_P U_L$ Dimension eins, muss die Linie unter $T_P,N_P$ invariant sein. Wäre der führende Pfadkoeffizient dort null, müssten nach (24) auch beide anderen null sein. Drei verschiedene solche Bildlinien in einem Zweierblock erzwingen daher, dass beide Operatoren dort skalar sind. Dann muss $\dim\operatorname{pr}_P U_M\le1$ für **jede** weitere Rohgerade $M$ gelten. Auf einer regulären nichtdefekten Geraden sind diese Bildlinien an den drei Markierungen tatsächlich die Markierungsrichtungen. Modulo $Fn^{[2]}$ entstehen die fünf Quartikmonome auf $L$; an höchstens fünf beitragenden Punkten sind ihre Auswertungen unabhängig. Der Projektionskern ist damit die direkte Summe der markierten Linien. Er enthält das dreidimensionale $U_L$ und liegt in $U_L$, hat also genau drei Summanden. Auf drei verschiedenen Markierungspunkten bilden die Quadrate eine Basis von $\Gamma^2(\ker n)$.

**offen** — Die verbleibende Teilfrage lässt sich als **ein simultanes Interpolationsproblem** stellen. Wähle für den gemeinsamen Defektkegelschnitt eine Parametrisierung, auf jeder nichtdefekten Geraden eine Projektivität von der Parametergeraden auf $L$. Schreibe $w_L(x,y)=(xa_L+yb_L)^2\otimes n_L^{[2]}$ für die so festgelegten Pfade, bis auf geradenweise von null verschiedene Faktoren. Für einen Block bilde
$$
  S_P=\operatorname{span}_{L}\{\operatorname{pr}_P w_L(x,y)\}
               \subset X_P\otimes F[x,y]_2,\qquad e_\xi=\operatorname{ev}_\xi|_{S_P}.
$$
Existiert eine einzige zulässige Rahmenwahl, bei der auf **jedem** Block
$$
 e_{(1,0)}: S_P\xrightarrow{\sim}X_P,\qquad
 \sum_{\beta\in F}\dim\ker e_{(\beta,1)}=2\dim X_P               \tag{II}
$$
gilt? Der führende Punkt muss die FE-Bedingungen erfüllen, die zu (10) gehörenden gepaarten Zeilen $(a_L\otimes n_L^{[2]},b_L\otimes n_L^{[2]})$ müssen gemeinsam Rang sieben haben. Auf den Defektgeraden bleibt nur **eine gemeinsame** Parameterwahl. Bei $P\in K$ genügt zur Bildung von $S_P$ deshalb eine einzige Defektspalte. Vor Anwendung von (II) müssen die ausgewählten zehn Normalen den Kubiktest bestehen, nichtdefekte Geraden $J_L=0$ und die übrigen den obigen Rang- und Kegelschnitttest erfüllen. Der Träger des gemeinsamen führenden Bildes muss nichtkollinear sein.

**hergeleitet (Prosa)** — (II) ist für den Operator- und Eigenbasisteil notwendig **und** hinreichend. Die Surjektivität der führenden Auswertung ist (26). Sie folgt aus (9), da ein fehlendes Funktional auf $X_P$, auf die anderen Blöcke mit null fortgesetzt, einen von null verschiedenen Vektor in $K'$ mit Träger in einer einzigen Y-Faser ergäbe. (9) benutzt in $A_9$ die rationale Unabhängigkeit der einzigen, nichtverschwindenden Relationsspalte $\mathscr R$: Für einen auf der Faser getragenen Repräsentanten $Q$ liefern zwei unabhängige Linearformen durch $P$ Gleichungen $D_iQ=\mathscr R A_i$ mit linearen $A_i$. Kreuzmultiplikation und Teilerfremdheit ergeben $A_i=cD_i$, also die Nullklasse $Q=c\mathscr R$. Bei (24) ist jedes Element von $S_P$ durch seinen führenden Koeffizienten bestimmt. Umgekehrt liefert die inverse führende Auswertung zu $v$ das eindeutige Polynom $x^2v+xy T_Pv+y^2N_Pv$; so erhält man beide linearen Operatoren auf ganz $X_P$. Der Eigenraum der Begleitmatrix zu $\beta$ besteht aus $(v,\beta v)$ mit $(\beta^2I+\beta T_P+N_P)v=0$. Seine Dimension ist genau der Summand in (II). Eigenräume verschiedener Eigenwerte sind direkt, ihre Dimensionssumme prüft die volle Eigenbasis über dem gewählten Körper. Damit ist präzise angegeben, welche Kompatibilität zum Ausschluss noch fehlt. Eine leere Gerade allein verletzt sie nicht aus Dimensionsgründen.

## Exakte Rechnungen

**hergeleitet (Prosa)** — Über $\mathrm{GF}(4)$ reicht für den vollständig rationalen FE-Rahmen schon die affine Punktzahl. Es gibt mindestens $\lceil17/2\rceil=9$ Y-Punkte und zehn verschiedene $\Omega$-Punkte. Eine gemeinsame Y-/$\Omega$-Faser ist verboten, und zwei $\Omega$-Stellen mit gleichem $a$ hätten nach FE dasselbe normierte $\alpha$, also dieselbe Rohgerade. Die affine Ebene besitzt nur 16 Punkte. Diese Überlegung betrifft rationale Daten im gewählten Rahmen.

### Alle minimalen Y-Punktmengen über GF(8)

**hergeleitet (Prosa)** — Bei neun Y-Punkten müssen acht Blöcke zweidimensional und einer eindimensional sein. Keine vier der acht vollen Blöcke dürfen kollinear sein. Auf einer solchen Geraden mit Normaler $n$ enthielten sie vier Vektoren $P^2\otimes n^{[2]}$ im dreidimensionalen $U_L$, entgegen der direkten Summe. Die acht Punkte enthalten daher einen projektiven Rahmen. Das Programm fixiert diesen als die drei Koordinatenpunkte und $(1,1,1)$ und ergänzt ihn in allen möglichen Weisen. Zur Bahnreduktion normiert es **jeden geordneten Rahmen** einer gefundenen Menge auf diesen Standardrahmen. Die drei Kreuzprodukte berechnen die Koordinaten bezüglich der ersten drei Eckpunkte, die Division durch die Koordinaten des vierten schickt ihn auf $(1,1,1)$. Damit wird genau die Äquivalenz unter projektiven linearen Koordinatenwechseln benutzt. Eine separate Zählung aller verankerten Mengen kontrolliert die Abdeckung.

**hergeleitet (Prosa)** — An jedem übrigen Punkt werden alle neun Geraden seiner zweidimensionalen letzten Faktorfaser als Einerblock versucht. Für jede direkte Ergänzung berechnet das Programm die Blockkoordinaten von $m(n)$ durch Gauß-Elimination und multipliziert mit $n(P)$. Fünfzehn unabhängig auf Quartiken auswertende Normalen genügen zur Bestimmung des formalen Koeffizientenrangs. Das Programm konstruiert sie selbst. Gezählt sind Ergänzungen je Vertreter der Achtpunktmengen, ohne weiteren Quotienten nach dessen Stabilisator.

**hergeleitet (Prosa)** — Rohausgabe des folgenden C++17-Programms ($\mathrm{GF}(8)=\mathbf F_2[t]/(t^3+t+1)$, Aufruf `g++ -std=c++17 -O3 probe.cpp -o probe && ./probe`).

```text
anchored 545550 orbits 507 independent 501 bases 243600
quartic-rank 7 776
quartic-rank 8 242824
```

**hergeleitet (Prosa)** — Sämtliche direkten Ergänzungen verletzen (I). Sogar nach Körpererweiterung kann eine dieser Y-Zerlegungen keine zehn passenden Rohgeraden tragen, da sich ihr formaler Quartikrang bei Erweiterung erhält.

<details>
<summary>Code zur vollständigen Aufzählung über GF(8)</summary>

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <set>
#include <vector>
using namespace std;
using P = array<int,3>;
using Row = array<int,35>; // 18 tensor coordinates, then 17 block coordinates
using Key = array<int,4>;
int M[8][8], I[8], id[512];
vector<P> plane;
int code(P a) { return 64*a[0]+8*a[1]+a[2]; }
int dot(P a,P b) {
    return M[a[0]][b[0]] ^ M[a[1]][b[1]] ^ M[a[2]][b[2]];
}
P cross(P a,P b) {
    P c{};
    for(int i=0;i<3;i++) {
        int j=(i+1)%3,k=(i+2)%3;
        c[i]=M[a[j]][b[k]] ^ M[a[k]][b[j]];
    }
    return c;
}
int point(P a) { return id[code(a)]; }
void init() {
    for(int a=0;a<8;a++) for(int b=0;b<8;b++) {
        int v=a;
        for(int t=b;t;t>>=1) {
            if(t&1) M[a][b]^=v;
            v<<=1;
            if(v&8) v^=11;
        }
        if(M[a][b]==1) I[a]=b;
    }
    id[0]=-1;
    for(int u=1;u<512;u++) {
        P a={u>>6,(u>>3)&7,u&7}, b=a;
        int s=b[0]?b[0]:(b[1]?b[1]:b[2]);
        for(int &c:b) c=M[c][I[s]];
        if(b==a) {id[u]=plane.size();plane.push_back(a);}
        else id[u]=id[code(b)];
    }
    assert(plane.size()==73);
}
struct Basis {
    array<Row,35> piv{};
    int rank=0;
    bool add(Row &v,int stop,int width) {
        for(int j=0;j<stop;j++) if(int s=v[j]) {
            if(!piv[j][j]) {
                for(int k=j;k<width;k++) piv[j][k]=M[I[s]][v[k]];
                rank++;
                return true;
            }
            for(int k=j;k<width;k++) v[k]^=M[s][piv[j][k]];
        }
        return false;
    }
};
Row block(P p,P g) {
    Row r{}; int k=0;
    for(int i=0;i<3;i++) for(int j=i;j<3;j++)
        for(int h:g) r[k++]=M[M[p[i]][p[j]]][h];
    return r;
}
Row mixed(P n) {
    Row r{}; int k=0;
    for(int i=0;i<3;i++) for(int j=i;j<3;j++) for(int x:n)
        r[k++]=(i==j)?0:M[n[3-i-j]][M[x][x]];
    return r;
}
Row monomials(P n,int d) {
    Row r{}; int k=0;
    for(int i=0;i<=d;i++) for(int j=0;j<=d-i;j++) {
        int c=1;
        for(int s=0;s<d;s++) c=M[c][n[s<i?0:(s<i+j?1:2)]];
        r[k++]=c;
    }
    return r;
}
vector<int> orth[73], quartic_basis;
Row mixed_rows[73];
void tables() {
    Basis polys;
    for(int i=0;i<73;i++) {
        P p=plane[i],s={M[p[0]][p[0]],M[p[1]][p[1]],M[p[2]][p[2]]};
        for(int j=0;j<73;j++) if(!dot(s,plane[j])) orth[i].push_back(j);
        assert(orth[i].size()==9);
        mixed_rows[i]=mixed(p);
        Row q=monomials(p,4);
        if(polys.add(q,15,15)) quartic_basis.push_back(i);
    }
    assert(quartic_basis.size()==15);
}
set<Key> seen;
void mark_orbit(const vector<int>& a,const set<int>& frame) {
    for(int i:a) for(int j:a) for(int k:a) {
        P u=cross(plane[j],plane[k]),v=cross(plane[k],plane[i]),
          w=cross(plane[i],plane[j]);
        if(!dot(u,plane[i])) continue;
        for(int l:a) {
            P d={dot(u,plane[l]),dot(v,plane[l]),dot(w,plane[l])};
            if(!d[0] || !d[1] || !d[2]) continue;
            Key extra{};int h=0;
            for(int m:a) if(m!=i && m!=j && m!=k && m!=l) {
                P p=plane[m];
                int x=point({M[I[d[0]]][dot(u,p)],M[I[d[1]]][dot(v,p)],
                             M[I[d[2]]][dot(w,p)]});
                assert(!frame.count(x));
                extra[h++]=x;
            }
            sort(extra.begin(),extra.end()); seen.insert(extra);
        }
    }
}
long long anchored=0, reps=0, independent=0, bases=0, hist[18]={};
void test(const Basis& base,const array<int,17>& nodes) {
    auto value=[&](int n) {
        Row v=mixed_rows[n], out{};
        // base is complete on the trace hyperplane, so this only reduces v
        for(int j=0;j<18;j++) if(int s=v[j]) {
            assert(base.piv[j][j]);
            for(int k=j;k<35;k++) v[k]^=M[s][base.piv[j][k]];
        }
        for(int j=0;j<17;j++)
            out[j]=M[v[18+j]][dot(plane[n],plane[nodes[j]])];
        return out;
    };
    Basis span;
    for(int n:quartic_basis) {
        Row v=value(n); span.add(v,17,17);
    }
    hist[span.rank]++;

}
void extensions(const vector<int>& a) {
    Basis partial;
    array<int,17> nodes{};int t=0;
    for(int i:a) for(int j=0;j<2;j++) {
        Row r=block(plane[i],plane[orth[i][j]]);r[18+t]=1;
        nodes[t++]=i;
        if(!partial.add(r,18,35)) return;
    }
    independent++;
    for(int p=0;p<73;p++) if(find(a.begin(),a.end(),p)==a.end()) {
        nodes[16]=p;
        for(int j:orth[p]) {
            Basis base=partial;Row r=block(plane[p],plane[j]);r[34]=1;
            if(base.add(r,18,35)) { bases++;test(base,nodes); }
        }
    }
}
int main() {
    init();tables();
    vector<int> a={point({1,0,0}),point({0,1,0}),point({0,0,1}),point({1,1,1})};
    set<int> frame(a.begin(),a.end());vector<int> rest;
    for(int n=0;n<73;n++) if(!frame.count(n)) rest.push_back(n);
    for(int i=0;i<69;i++) for(int j=i+1;j<69;j++)
      for(int k=j+1;k<69;k++) for(int l=k+1;l<69;l++) {
        Key key={rest[i],rest[j],rest[k],rest[l]};
        a.resize(4);a.insert(a.end(),key.begin(),key.end());
        bool ok=true;int pairs[73]={};
        for(int t=0;t<8 && ok;t++) for(int s=0;s<t;s++) {
            int line=point(cross(plane[a[s]],plane[a[t]]));
            if(++pairs[line]>3) {ok=false;break;}
        }
        if(!ok) continue;
        anchored++;
        if(seen.count(key)) continue;
        mark_orbit(a,frame);reps++;extensions(a);
    }
    assert(anchored==static_cast<long long>(seen.size()));
    cout<<"anchored "<<seen.size()<<" orbits "<<reps<<" independent "<<independent
        <<" bases "<<bases<<"\n";
    for(int r=0;r<18;r++) if(hist[r]) cout<<"quartic-rank "<<r<<" "<<hist[r]<<"\n";
}
```

</details>

### Eine Grenze des Quartiktests und die Fortsetzung auf Y

**hergeleitet (Prosa)** — Ein feldunabhängiger Versuch, $R_\Phi\ge7$ aus der direkten Zerlegung abzuleiten, scheitert. Für eine Gegenrechnung verwende ich die neun projektiven Punkte $H=\{P\in\mathbb P^2(\mathrm{GF}(4)):\sum P_i^3=0\}$ im Körper $\mathrm{GF}(16)$. Bei $P=(0,1,1)$ nehme ich den Einerblock mit letztem Faktor $(1,0,0)$, sonst die vollen Blöcke. Der größere Körper erlaubt eine affine Karte außerhalb aller neun Punkte. Die Rechnung umfasst alle 273 Normalen und benutzt für jede $J_L$ drei explizite Spalten.

**hergeleitet (Prosa)** — Die neun Geraden mit $J_L=0$ haben unabhängige Kubikauswertungen. Von den 144 Geraden ohne Blockpunkt ergänzen 132 den Kubikrang auf zehn. Für $n=(1,0,2)$ und $a=(1,0,9)$ hat $J_L(a^2\otimes n^{[2]})$ vollen, nichtkollinearen Träger; $J_L$ hat Rang drei. Die neun Nullgeraden sichern bereits (26): Jede hat genau drei Markierungen, und an jedem Zweierblock gibt es mindestens drei verschiedene Markierungsrichtungen. Wählt man den führenden Punkt auf jeder Nullgeraden außerhalb der Markierungen, hat sein Quadrat an allen drei Markierungen von null verschiedene Interpolationskoeffizienten (ihre Nullstellen sind genau die beiden jeweils anderen Markierungen). Eine gemeinsame affine Karte lässt sich auch außerhalb von $a$ wählen. Darin können die neun führenden Punkte nacheinander verschieden von $a$, den Y-Punkten und ihren Vorgängern gewählt werden, da jede Gerade 17 projektive Punkte hat. Hier kann man also eine leere Gerade als einzigen Defekt an alle neun inzidenten Geraden anfügen, wenn man zunächst nur die gemeinsamen Pfadbilder, den Kubikrang und (26) verlangt.

**hergeleitet (Prosa)** — Für dieses feste Y-System scheitert sogar jede Wahl der zehn Geraden über $\mathrm{GF}(16)$ im betrachteten Zweig. Eine Defektgerade muss alle Zweierblöcke meiden. Unter diesen Normalen kommen 157 dreidimensionale Bilder von $J_L$ vor, jedes nur einmal. Wegen des notwendigen gemeinsamen Bildes kann es daher höchstens eine Defektgerade geben. Die neun Nullgeraden sind dann alle erzwungen und machen alle Zweierblockoperatoren skalar. Die Rechnung verwirft nach Kubikrang und dem lokalen Bildrangtest sämtliche verbleibenden Kandidaten. Beim angegebenen leeren $L$ sieht man unmittelbar warum: Seine Projektion hat auf **jedem** Zweierblock Rang zwei. Der Quartikrang des Systems beträgt fünf. Das Beispiel trennt somit die geometrische Kopplung von der simultanen Interpolation (II); es beansprucht keinen realisierten Wert von $u_\Omega$.

**hergeleitet (Prosa)** — Code und Rohausgabe verwenden die Polynombasis modulo $t^4+t+1$; die Zahlen in $n,a$ sind Bitmuster. Der Unterkörper wird durch $x^4=x$ bestimmt. Für die Gleichheit der Bildräume dient ihre reduzierte Zeilenstufenform. Die gemischte Spalte aus einer beliebigen Basis von $\ker n$ unterscheidet sich von $m(n)$ nur um einen von null verschiedenen Faktor; ihr Auswertungsrang ist derselbe. Die Rohgeraden sind hier vollständig aufgezählt, die Y-Zerlegung ist fest.

```text
simple (0, 1, 1) direction (1, 0, 0) zero 9 cubic 9
empty 144 with ten 132
quartic rank 5 marks [1, 3, 3, 3, 3, 3, 3, 4, 4] scalar filter 0
planes 157 max multiplicity 1
groups left 0
full support: n (1, 0, 2) a (1, 0, 9) local ranks [1, 2, 2, 2, 2, 2, 2, 2, 2]
```

<details>
<summary>Code zur Gegenrechnung über GF(16), Python ohne Zusatzpakete</summary>

```python
from itertools import product, combinations

# GF(16), t^4+t+1, polynomial basis
def mul(a,b):
    v=0
    while b:
        if b&1: v ^= a
        b >>= 1
        a <<= 1
        if a&16: a ^= 19
    return v

F=range(16)
inv={a:next(b for b in F if mul(a,b)==1) for a in range(1,16)}
def times(c,v):
    return tuple(mul(c,x) for x in v)
def plus(v,w):
    return tuple(a^b for a,b in zip(v,w))
def dot(v,w):
    r=0
    for a,b in zip(v,w): r ^= mul(a,b)
    return r
def norm(v):
    return times(inv[next(a for a in v if a)],v)
def echelon(rows):
    piv={}
    for v in rows:
        for i in sorted(piv):
            if v[i]: v=plus(v,times(v[i],piv[i]))
        if any(v):
            i=next(i for i,c in enumerate(v) if c)
            piv[i]=times(inv[v[i]],v)
    return piv
def rank(rows):
    return len(echelon(rows))
plane=[p for p in product(F,repeat=3) if any(p) and norm(p)==p]
sub=[p for p in plane if all(mul(mul(x,x),mul(x,x))==x for x in p)]
def sq(v):
    return tuple(mul(x,x) for x in v)
def tensor(p,q,g):
    return tuple(mul(mul(p[i],q[j]),c)
                 for i in range(3) for j in range(i,3) for c in g)
def cube(n):
    return tuple(mul(mul(n[i],n[j]),n[k]) for i in range(3)
                 for j in range(i,3) for k in range(j,3))
H=[p for p in sub if dot(p,sq(p))==0]
def directions(p):
    return [g for g in sub if dot(g,sq(p))==0]
P=H[0]
rows=[]; nodes=[]
for p in H:
    ds=directions(p)[1:2] if p==P else directions(p)[:2]
    for g in ds:
        rows.append(tensor(p,p,g)); nodes.append(p)
assert len(rows)==17
aug=[v+tuple(int(i==j) for j in range(17)) for i,v in enumerate(rows)]
piv=echelon(aug)
assert len(piv)==17 and max(piv)<18
def coords(v):
    w=v+(0,)*17
    for i in sorted(piv):
        if w[i]: w=plus(w,times(w[i],piv[i]))
    assert not any(w[:18])
    return w[18:]
def maps(n):
    # A_n on a basis of U_L: z, mixed, r.
    a,b=[p for p in plane if dot(n,p)==0][:2]; h=sq(n)
    mixed=plus(tensor(a,b,h),tensor(b,a,h))
    return [tuple(mul(c,dot(n,p)) for c,p in zip(coords(v),nodes))
            for v in (tensor(a,a,h),mixed,tensor(b,b,h))]
Z=[]; empty=[]; nuclei=[]; data={}
idx={p:[i for i,q in enumerate(nodes) if q==p] for p in H}
for n in plane:
    images=maps(n)
    nuclei.append(images[1]); data[n]=images
    if not any(map(any,images)): Z.append(n)
    if all(dot(n,p) for p in H): empty.append(n)
print("simple",P,"direction",directions(P)[1],"zero",len(Z),"cubic",rank(map(cube,Z)))
print("empty",len(empty),"with ten",sum(rank(map(cube,Z+[n]))==10 for n in empty))
viable=[n for n in empty if rank(map(cube,Z+[n]))==10]
def local_rank(n,p):
    return rank([tuple(row[i] for i in idx[p]) for row in data[n]])
def marked(p,n):
    if dot(n,p): return False
    return p!=P or norm(sq(n))==norm(directions(P)[1])
assert all(sum(marked(p,n) for p in H)==3 for n in Z)
assert max(sum(dot(n,p)==0 for p in H) for n in plane)==3
marks=[sum(marked(p,n) for n in Z) for p in H]
passed=[n for n in viable if all(local_rank(n,p)<=1 for p in H if p!=P)]
print("quartic rank",rank(nuclei),"marks",sorted(marks),"scalar filter",len(passed))
def space_key(rows):
    b=echelon(rows)
    for i in sorted(b,reverse=True):
        for j in sorted(b):
            if j<i and b[j][i]: b[j]=plus(b[j],times(b[j][i],b[i]))
    return tuple(b[i] for i in sorted(b))
groups={}
for n in plane:
    if any(dot(n,p)==0 for p in H if p!=P): continue
    key=space_key(data[n])
    if len(key)==3: groups.setdefault(key,[]).append(n)
print("planes",len(groups),"max multiplicity",max(map(len,groups.values())))
possible=0
for group in groups.values():
    if rank(map(cube,Z+group))<10: continue
    if len(group)==1 and any(local_rank(group[0],p)>1 for p in H if p!=P):
        continue
    possible+=1
print("groups left",possible)
for n in viable:
    for a in plane:
        if dot(n,a): continue
        c=coords(tensor(a,a,sq(n)))
        if all(any(c[i] for i in idx[p]) for p in H):
            print("full support: n",n,"a",a,"local ranks",[local_rank(n,p) for p in H])
            raise SystemExit(0)
raise AssertionError("no witness")
```

</details>

## Bilanz

**hergeleitet (Prosa)** — Ausgeschlossen sind $\lvert K\rvert\le5$, bei einer leeren Defektgeraden auch $\lvert K\rvert\le7$, ein vollständig rationaler FE-Rahmen über $\mathrm{GF}(4)$ und über $\mathrm{GF}(8)$ sämtliche Y-Zerlegungen mit neun Punkten. Für das einzelne angegebene Y-System über $\mathrm{GF}(16)$ entscheidet erst der Blockoperatortest den Fall.

**offen** — Für allgemeine Körper der Charakteristik zwei bleibt der nichtkollineare Zweig $\rho=3$ offen, über $\mathrm{GF}(8)$ insbesondere die Systeme mit mindestens zehn Y-Punkten. Die konkrete Restfrage ist die Existenz gemeinsamer Parameter mit (II) bei gepaartem Rang sieben nach dem Ebenen- und Kegelschnittvergleich. Für eine endliche Rechnung lassen sich bei festem Körper erst die direkten Blocksysteme, dann pro System die Normalen nach $J_L=0$ oder gleichem Bildkegelschnitt gruppieren. Nur Gruppen, die zusammen mit den Nullgeraden Kubikrang zehn erreichen, benötigen die Auswahl von zehn Geraden und den endlichen Parameter- und Auswertungstest. Die angegebene Aufzählung über $\mathrm{GF}(8)$ umfasst genau den Neunpunktfall.

**offen** — Eine Gegenlesung sollte den Übergang von (C21) zur formalen Quartikschranke (I), die Trägerschranke bei $d_L=0$, die Vollständigkeit der projektiven Bahnreduktion und die Identifikation der Begleiteigenräume mit den Auswertungskernen in (II) kontrollieren.
