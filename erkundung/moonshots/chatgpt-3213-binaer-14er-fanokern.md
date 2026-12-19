Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres \(\langle3,2,13\rangle\): sieben Profile, Paarzwang und Fano-Kern

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Jeder hypothetische binäre 64er hat nach generischer Yang-Normierung eines von sieben Zahlenprofilen. | hergeleitet, ganzzahlig geprüft | Weitere Ausschlüsse aus den vollständigen Brent-Gleichungen |
| In den beiden Profilen mit \(\dim K''=39\) gibt es nach inneren Basiswechseln genau 25 Rang-eins-Paare und 14 Rang-zwei-Terme. | hergeleitet | Unabhängig gegenlesen; die fünf übrigen Profile sind nicht erfasst |
| Für die gepaarte Bauart ist der 14er-Kerntest notwendig und hinreichend. | hergeleitet | Kern finden oder ausschließen |
| Keine Fano-Gerade trägt mehr als vier Kernterme. Der bisherige Lastfilter lässt 62 Belegungen modulo \(\mathrm{GL}_3(\mathbb F_2)\). | hergeleitet und gerechnet | Rechte Faktoren der 62 Belegungen ungeklärt |
| Bei Last vier ist die Gleichheit starr: Die drei Punktabbildungen im Quotienten sind injektiv und ihre Bilder paarweise komplementär. | hergeleitet, erster Folgeschritt | Gleichheiten verschiedener Geraden koppeln |
| Der exakte binäre Rang bleibt 64 oder 65. | offen | Kein allgemeiner Ausschluss und kein neues Zertifikat |

**Übernommen (Quelle).** [B-037 und Beweisgliederung](https://github.com/Justus42/matmul-rank-n2m/blob/main/ergebnisse/schranke-familie-3.md#3-proof-outline), [Yang-Normierung und G–I](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/YangN3Teil3.lean), [Rahmen mit FE](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/FamFrame.lean), [Kernschranke K](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3SatzK.lean). Die vorhandene Restfallliste bezieht sich bei Breite 13 auf Länge 63 und wird nicht auf 64 übertragen. Kontrollschema aus [PappusData13.lean am Palomar-Commit 0599b77](https://github.com/Justus42/matmul-rank-n2m/blob/0599b77ac64d9c50a2ed6e82860221038c405ffc/lean/YangBounds/PappusData13.lean). Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

## 1. Neue Bilanz bei r=64

**Hergeleitet.** Eine hypothetische binäre Zerlegung sei minimal; es gibt keine Nullterme, denn B-037 gibt bereits die Untergrenze 64. Arbeite über einer unendlichen Erweiterung mit generischem Rahmen, behalte aber die ursprünglichen binären Formen fest. Schreibe \(\ell=\operatorname{rk}L,\ h=\operatorname{rk}H,\ n=13-h,\ s=\dim\widehat S,\ k=\dim K''\) in Yangs Notation. Dann \(\dim K'=25,\ \dim Q=12\). Rank-Nullity und G–I liefern \(\ell\le12,\ 26+h\le\ell+24,\ \ell+\min(2,n)\le2h,\ n+\ell\le s+2h\). Falls \(s>0\), gilt \(s+2\le n\). Aus [J30](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3J30.lean), K1 und der [oberen Kpp-Schranke](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/S8KppAnwendung.lean) folgt \(51-\ell\le k\le49-h\). Bei Gleichheit links ist \(K''\) ein Modul, und mit FE liefert K die Zusatzbedingung \(s+156\le4k\). Ohne Modul wird diese Bedingung nicht benutzt.

**Hergeleitet.** Frobenius für die ursprünglichen binären linken Formen: Sei \(\lambda_{i,t}=\alpha_t(x_i v^\top)\) im gewählten generischen Rahmen, \(D_i=\operatorname{diag}(\lambda_{i,t}/\lambda_{0,t})\), \(J(y)=(\beta_t(wy^\top))_t\), wobei \(v^\top w=0\) und \((v^{[2]})^\top w\ne0\). Die letztere offene Bedingung ist kompatibel mit der generischen Rahmung. Auf \(N\) gilt \(D_iJ(y)=J(T_i y)\). Falls \(T_i y\in N\), folgt \(D_i^2J(y)=J(T_i^2y)\). Multipliziert man termweise mit \(\lambda_0^2\) und decodiert mit der ursprünglichen Ausgabe, wird dies nach Brent zu \((v^{[2]})^\top w\, x_i^{[2]} y^\top=(v^{[2]})^\top w\, x_0^{[2]}(T_i^2 y)^\top\). Die linke Unabhängigkeit erzwingt \(y=0\). Also \(T_i\) injektiv modulo \(N\), \(2n\le13\) und insbesondere \(s=0\). Der Schritt benötigt nicht, dass die generischen Rahmenkoeffizienten binär sind, sondern dass die **ursprünglichen** linken Formen über F₂ definiert sind.

**Gerechnet.** Vor dem binären Schnitt bleiben in den obigen Ungleichungen 60 Tupel \((\ell,h,n,s,k)\); mit \(s=0,\ 2n\le13\) bleiben diese sieben:

| \(\ell\) | \(h\) | \(n\) | \(k\) |
|---:|---:|---:|---|
| 10 | 8 | 5 | 41 |
| 11 | 8 | 5 | 40, 41 |
| 11 | 9 | 4 | 40 |
| 12 | 9 | 4 | 39, 40 |
| 12 | 10 | 3 | 39 |

**Gerechnet.** Der F₄-Kontrollfall wurde in \(\mathbb F_{64}\) mit Reduktion nach \(X^6+X+1\) ausgewertet; die Wurzel von \(X^2+X+1\) war 58 in Bitkodierung. Ein kompatibler Rahmen hatte \(v=(1,48)\) und linke Basisvektoren \((1,10,25),e_1,e_2\) (Nullindexierung). 21 normalisierte linke Punkte; 108 verschiedene Schnittpunkte der Nullgeraden für SN2 geprüft. Das ergibt \((\ell,h,n,s,k)=(12,10,3,0,39)\) und 50 Rang-eins-Formen. Der Kontrollfall zeigt insbesondere, dass dieses Zahlenprofil nicht allein durch charakteristikfreie Ungleichungen fallen kann.

## 2. Gleichheit erzwingt die Paarform über F₂

**Hergeleitet.** In beiden Profilen mit \(k=39\) liegt Modulgleichheit vor, und [K2](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K2.lean) sowie [K3](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K3.lean) geben \(2(64-39)\le |Y_1|\le2\cdot25\). Folglich hat die Menge \(Y_1\) linker Rang-eins-Terme genau 50 Elemente, ihr Komplement \(\Omega\) genau 14. In K3 ist \((u,s)\mapsto(b_0u-s)|_{Y_1}\) aus \(K'\times K'\) auf \(K^{Y_1}\) surjektiv, also im Gleichheitsfall injektiv. Insbesondere ist \(K'\to K^{Y_1}\) injektiv. K2 enthält alle Koordinatenräume der Rang-zwei-Fasern in \(K''\), und sein lokaler Dimensionsvergleich ist in jeder Rang-eins-Faser scharf. Daher hat die Projektion \(K''\to K^{Y_1}\) Bilddimension 25; die Projektion von \(K'\) ist genau dasselbe Bild. Die 14 Ausgabevektoren von \(\Omega\) sind unabhängig, weil kein nichtnuller Vektor von \(K'\) nur auf \(\Omega\) sitzen kann.

**Hergeleitet.** Eine Rang-eins-Faser wird durch die ursprüngliche äußere Richtung \(u\in\mathbb P^2(\mathbb F_2)\) bestimmt. In ihr bezeichne \(U\) die Projektion des **ursprünglichen**, vor Skalierung binären Ausgabekerns. Die Projektion zerfällt nach diesen Fasern: Die Modulzerlegung von \(K''\) und die vorige Bildgleichheit geben dies nach Erweiterung; eine koordinatenweise Projektion, die einen definierten Unterraum nach Erweiterung erhält, erhält ihn bereits über F₂. Die Skalierung ist diagonal und ändert die Koordinatenträger nicht. Lokal gilt \(U\oplus D U=E_1\oplus E_2\oplus E_3\) nach Erweiterung, wobei \(E_i\) die drei inneren Originalrichtungen sind und \(D\) auf ihnen je ein Skalar ist. Das ist der Gleichheitsfall von K2 (die Bezeichnungen \(D,E_i\) sind hier lokal).

**Hergeleitet.** Setze \(U_{ij}=U\cap(E_i\oplus E_j)\). Wegen der lokalen Überdeckung projiziert \(U\) surjektiv auf jedes \(E_i\); wegen der Direktheit enthält \(U\) keinen nichtnullen Vektor aus nur einem \(E_i\). Also \(\dim U_{ij}=\dim U-\dim E_k\) für den fehlenden Index. Die Summe dieser drei Dimensionen ist \(\dim U\). Eine nichttriviale Dreifachrelation zwischen \(U_{12},U_{13},U_{23}\) würde eine zweidimensionale Ebene in \(U\) erzeugen, die mit ihrem diagonalen Bild in einem gemeinsamen Dreierraum liegt; die beiden Ebenen schneiden sich dann, im Widerspruch zu \(U\cap DU=0\). Daher \(U=\bigoplus U_{ij}\), und jedes \(U_{ij}\) ist ein Graph zwischen zwei Teilräumen der jeweiligen Blöcke. Surjektivität und Dimensionszählung zeigen, dass sich die zwei halben Bilder in jedem \(E_i\) direkt ergänzen. Diese Paarbasis kann über F₂ gewählt werden. Mit vier inneren Richtungen gilt das Argument nicht: Über F₄ nehme \(D=\operatorname{diag}(\lambda)\) für alle vier \(\lambda\in\mathbb F_4\), \(U=\langle(1)_\lambda,(\lambda^2)_\lambda\rangle\). Vandermonde ergibt \(U\oplus DU=K^4\), aber alle nichtnullen Vektoren in \(U\) haben Gewicht mindestens drei.

**Hergeleitet.** Wähle die beiden Basisvektoren je Graphpaar passend, durch Basiswechsel nur innerhalb gleicher Original-\(\alpha\). Dann sind die Ausgaben eines Paars modulo dem Raum \(G\) der 14 Rang-zwei-Ausgaben gleich. Die rechten Faktoren folgen aus \((\lambda_{0,t}\beta_t(wy^\top))_t|_{Y_1}\in K_{\rm alt}|_{Y_1}\), das für jeden generischen Rahmen gilt. Innerhalb eines äußeren Blocks kürzt sich der gemeinsame Faktor \(u^\top x_0\). Für die drei inneren Kovektoren \(\xi_1=(1,0),\xi_2=(0,1),\xi_3=(1,1)\), \(v=(1,t)\), \(w=(t,1)\), sind die drei Blöcke der Polynomvektorgleichung
\[
 tB_1^0+B_1^1,\quad t^2B_2^0+tB_2^1,\quad
 t^2B_3^0+t(B_3^0+B_3^1)+B_3^1,
\]
wobei \(B_i^e(y)\) die rechten Termwerte auf \(e_e\otimes y\) bezeichnet. Generizität heißt hier: Die Modul- und Gleichheitsprofile gelten auf einer nichtleeren offenen Rahmenmenge, und die projizierte Original-Kernfaser ist rahmenunabhängig. Also gehören die Koeffizienten einzeln zu \(U\). Auf einem \(ij\)-Graphpaar folgt durch Koeffizientenvergleich eine gemeinsame Spaltenform \(f\); die rechte Innenrichtung des \(i\)-Terms ist der nichtnullte Vektor orthogonal zu \(\xi_j\), und umgekehrt. Die Summe der beiden inneren Rang-eins-Matrizen ist \(I_2\). Die 25 Paare tragen modulo \(G\) folglich 25 Rang-eins-Scheiben \(u\otimes f\) als Basis des Annullators von \(G\).

## 3. Exakter Test für die 14 Kernprodukte

**Hergeleitet.** Schreibe \(Z=F_2^3\otimes F_2^{13*}\) mit \(\dim Z=39\). Die 25 gepaarten Scheiben spannen einen direkten Farbsummenraum \(E=E_0\oplus E_1\oplus E_2\) von Dimension 25. Die Farben entsprechen den drei möglichen **ungeordneten** Innenpaaren; ihre Rang-eins-Projektoren modulo \(I_2\) sind unabhängig. Für Kernterm \(t\), linker Faktor \((u_{0t},u_{1t})\), rechter Faktor \((f_{0t},f_{1t})\), setze
\[
 p_{0t}=u_{0t}\otimes f_{1t},\qquad
 p_{1t}=u_{1t}\otimes f_{0t},\qquad
 p_{2t}=(u_{0t}+u_{1t})\otimes(f_{0t}+f_{1t}),\qquad
 d_t=u_{0t}\otimes f_{0t}.
\]
Die drei \(p\)-Spalten sind die Koordinaten von \(\alpha_t\otimes\beta_t\bmod I_2\); sie liegen jeweils in \(E_i\). Die 14 \(d_t\) sind modulo \(E\) unabhängig: Die vollständige Brent-Identität modulo den gepaarten Richtungen gibt die zu den Rang-zwei-Ausgaben dualen Diagonalklassen. Außerdem sind \(u_{1t}\otimes f_{1t}\equiv d_t\bmod E\) und beide Außendiagonalen null. Also hat auch \((f_{0t},f_{1t})\) Rang zwei.

**Hergeleitet.** Umgekehrt genügen für einen Kern mit 14 Rang-zwei-Produkten zwei Bedingungen: \(P_c=\langle p_{ct}:t\rangle\) bilden eine direkte Summe \(P_0\oplus P_1\oplus P_2=P\) der Dimension \(\le25\), und die \(d_t\) sind modulo \(P\) unabhängig. Ergänze \(P+\langle d_t\rangle\) durch einfache Tensoren zu \(Z\) (sie spannen \(Z\)); ordne die ergänzenden einfachen Tensoren beliebig den Farben zu, um \(E\) zu bilden. Pro einfachem Basistensor von \(E\) liefern zwei Rang-eins-Produkte den Farbprojektor und sein Komplement zu \(I_2\). Zusammen mit dem jeweiligen Kernprodukt kann man so \(d_t\otimes I_2\) erzeugen: Die drei Abweichungen modulo \(I_2\) liegen in den entsprechenden Farbspannen; der verbleibende Diagonalrest liegt in \(E\otimes I_2\). Damit liegt der volle Multiplikationsscheibenraum im Spann der \(14+2\cdot25=64\) Produkte; Ausgaberekonstruktion ist gewöhnliche lineare Elimination. Kein zusätzlicher Mengenwahl-Schritt für die 25 Paare erforderlich.

## 4. Fano-Lasten und der erste Ansatz bei Last vier

**Hergeleitet.** Die drei linken Punkte jedes Kernterms bilden eine Gerade der Fano-Ebene. Schreibe \(n_L\) für die Zahl ihrer Kernterme, \(\sum_L n_L=14\). Definiere \(T_a:Y^*\to Z/E\) durch \(f\mapsto[a\otimes f]\). Für die \(t\) auf \(L\) spannen ihre rechten Paare einen Raum \(R_L\) von Dimension \(2n_L\) auf: Für zwei unabhängige linke Punkte \(a,b\) auf \(L\) trifft das Paar \((T_a,T_b)\) auf den beiden rechten Vektoren pro \(t\) die zwei unabhängigen Kopien der Basisrichtung \([d_t]\). Das folgt direkt aus den drei Brent-Projektionen, auch wenn \(a,b\) nicht mit der termweisen Basis \(u_{0t},u_{1t}\) übereinstimmen. Auf \(R_L\) trifft jeder Punkt \(a\in L\) genau den \(n_L\)-Raum \(Q_L=\langle[d_t]:t\in L\rangle\). Am Punkt \(a\) liegen mindestens \(\sum_{L\ni a}n_L\) unabhängige Richtungen im Bild, und der Kern enthält für jedes \(L\ni a\) einen Raum der Dimension \(n_L\). Also
\[
 \sum_{L\ni a}n_L+\max_{L\ni a} n_L\le13.
\]
Eine Last 6 ließe auf jeder anderen Geraden höchstens Last 1, also insgesamt höchstens 12. Mindestens vier Geraden sind nötig: Bei höchstens drei wäre die Summe der zwei größten Lasten mindestens 10 und die größte mindestens 5; die beiden Geraden schneiden sich und verletzen die Punktbilanz.

**Hergeleitet.** Bei einer Geraden \(L\) der Last 5 bilden ihre drei Punkte zusammen eine Partition der neun übrigen Kernindizes nach Schnittpunkt. Jeder Teil hat höchstens drei Elemente, also genau drei. Für jeden Punkt \(a\in L\) ist \(\operatorname{rk}T_a=8\) (mindestens acht Basisrichtungen, höchstens acht wegen seines Fünferkerns in \(R_L\)). Modulo \(Q_L\) liegen die drei Bilder daher in genau drei paarweise disjunkten Dreierblöcken. Zugleich gilt \(T_a+T_b+T_{a+b}=0\). Das ist mit diesen drei nichtnullen Bildern unmöglich. Somit alle \(n_L\le4\).

**Gerechnet.** Die Punktbilanz mit \(\max n_L\le5\) lässt 6.623 beschriftete Belegungen und 70 Bahnen unter den 168 invertierbaren binären \(3\times3\)-Abbildungen. Nach dem Ausschluss der Last 5 bleiben 62 Bahnen. Das sind Bahnzahlen für notwendige Lastbedingungen, keine Klassifikation der rechten Faktoren.

**Hergeleitet (Beginn des nächsten Angriffs).** Sei \(n_L=4\), \(X=Y^*/R_L\) (Dimension 5), \(Z'= (Z/E)/Q_L\) (Dimension 10). Die drei induzierten Abbildungen \(A_a,A_b,A_c:X\to Z'\) summieren sich zu null. Ihre Bilder enthalten jeweils den zum Schnittpunkt gehörenden Block \(D_a,D_b,D_c\) der externen Basisrichtungen; \(Z'=D_a\oplus D_b\oplus D_c\). Weil die Summe je zweier Bilder bereits alle drei Bilder enthält, ist sie ganz \(Z'\). Je zwei Bilder sind also komplementäre Fünferräume und jede \(A_a\) ist injektiv. Insbesondere \(\ker T_a\subset R_L\) und \(\dim\ker T_a=4\) für \(a\in L\). Jeder andere Kernterm, dessen Fano-Gerade \(L\) in \(a\) trifft, muss somit mit seinem zu \(a\) gehörenden rechten Nullvektor im **gleichen Viererraum** liegen. Bei zwei Last-vier-Geraden stimmen am Schnittpunkt ihre beiden Viererkerne überein. Das ist die nächste Kopplungsbedingung; ein Widerspruch ist hier noch nicht hergeleitet.

**Offen.** Die 62 Restbelegungen, die fünf nicht gesättigten Yang-Profile und die Unabhängigkeit einer Gegenlesung bleiben offen. Die heutigen lokalen Austauschausschlüsse spielen für diese globale Reduktion keine Rolle.

## Anhang: Zählprüfer (JavaScript)

**Gerechnet.** Die beiden Enumerationen verwenden nur kleine ganze Zahlen. Die Kontrollrechnung über F₆₄ ist hiervon getrennt.

```js

let all=[],binary=[];
for(let l=0;l<=12;l++)for(let h=0;h<=13;h++)for(let s=0;s<=13-h;s++){
 let n=13-h;
 if(26+h>l+24 || l+Math.min(2,n)>2*h || n+l>s+2*h || (s!==0&&s+2>n))continue;
 for(let k=51-l;k<=49-h;k++){
  if(k===51-l&&s+156>4*k)continue;
  all.push([l,h,n,s,k]);if(s===0&&2*n<=13)binary.push([l,h,n,s,k]);
 }
}
if(all.length!==60||binary.length!==7)throw Error('profile count');
const pts=[1,2,3,4,5,6,7],lines=[];
for(let a of pts)for(let b of pts)if(a<b&&(a^b)>b)lines.push([a,b,a^b]);
const inc=pts.map(a=>lines.flatMap((L,i)=>L.includes(a)?[i]:[])),perms=[];
for(let a of pts)for(let b of pts)if(a!==b)for(let c of pts)if(c!==a&&c!==b&&c!==(a^b)){
 const p=x=>(x&1?a:0)^(x&2?b:0)^(x&4?c:0);
 perms.push(lines.map(L=>lines.findIndex(K=>L.map(p).every(x=>K.includes(x)))));
}
let raw=0;const orb=new Set(),noFive=new Set();
function rec(I,n){
 if(I.length<7){for(let i=0;i<=Math.min(5,n);i++)rec([...I,i],n-i);return;}
 if(n||inc.some(p=>{let v=p.map(i=>I[i]);return v.reduce((a,b)=>a+b)+Math.max(...v)>13;}))return;
 raw++;let key=perms.map(p=>p.map(i=>I[i]).join('')).sort()[0];
 orb.add(key);if(!I.includes(5))noFive.add(key);
}
rec([],14);
if(raw!==6623||orb.size!==70||noFive.size!==62)throw Error('Fano count');
console.log({profiles:binary,raw,orbits:orb.size,afterLoadFive:noFive.size});
```
