Außerhalb der Stufen, kein Status.

# Kegelschnitt-Kodimension τ für neun Zerlegungen von ⟨3,2,m⟩

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Hopcroft–Kerr, m = 3, 4, 5: τ = 0 = 2k in allen geprüften Schnitten. | gerechnet, Vollerhebung | Keine Aussage über andere Zertifikate. |
| q13–q16: τ = m statt 2. Beim binären 79er: τ = 12 statt 2. | gerechnet, Vollerhebung | Keine Minimierung über alle Schnitte im algebraischen Abschluss. |
| F108/486: **τ = 99**, nicht 18. Kein einziger auf einem Kegelschnitt getragener rechter Vektor in den geprüften Schnitten. | gerechnet, Vollerhebung; generischer Schluss unten | Spezielle Schnitte in größeren Körpern sind nicht klassifiziert. |
| Abbruch nach Teil 1: Gleichheit in Astras zweiter Differenz impliziert keine Kegelschnitt-Sättigung. | hergeleitet aus den Messwerten und der Abbruchregel | Teil 2 nicht verfolgt; kein allgemeiner Nicht­existenzbeweis für eine geeignete τ-Obergrenze. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo Justus42/matmul-rank-n2m, [main bei 7eeb4c8211cd13d37dde120d6cd1f823604a3ba6][main], nach Merge [#1630][pr]. Gelesen: [Auftrag][auftrag], [Astra §§1–4, 6][astra], [Opus' Gegenlesung][opus] einschließlich der Zertifikatskodierung im Anhang und [486er-Vorbericht][dot]. Keine Änderung am Repo.

## 1. Ergebnisse

**Gerechnet.** Die Tabelle zeigt zwei nach festem Seed ausgewählte gültige innere Richtungen \(x=(1,z)\) pro Zerlegung. Zusätzlich wurden alle übrigen gültigen projektiven Schnitte über demselben kleinen Feld aufgezählt. „Max. Masken“ zählt inklusionsmaximale Mengen von getroffenen linken Punkten, nicht Kegelschnitte mit Vielfachheiten. Die Spalte \(\dim U_{\rm lok}\) gibt den Rang der Summe der lokalen Räume an.

| Zertifikat | Feld | m | r | z in zwei Läufen | Max. Masken | \(\dim U_{\rm lok}\) | τ | 2k | τ−2k |
|---|---|---:|---:|---|---|---:|---:|---:|---:|
| hk3 | 𝔽₇ | 3 | 15 | 3, 2 | 33, 33 | 3 | 0 | 0 | 0 |
| hk4 | 𝔽₇ | 4 | 20 | 3, 2 | 153, 187 | 4 | 0 | 0 | 0 |
| hk5 | 𝔽₇ | 5 | 25 | 3, 2 | 732, 637 | 5 | 0 | 0 | 0 |
| q13 | 𝔽₇ | 13 | 64 | 3, 2 | 2802, 1481 | 0 | 13 | 2 | 11 |
| q14 | 𝔽₇ | 14 | 69 | 3, 5 | 5548, 5548 | 0 | 14 | 2 | 12 |
| q15 | 𝔽₇ | 15 | 74 | 3, 2 | 1260, 1195 | 0 | 15 | 2 | 13 |
| q16 | 𝔽₇ | 16 | 79 | 3, 2 | 2003, 1195 | 0 | 16 | 2 | 14 |
| binaryTerms16 | 𝔽₈ | 16 | 79 | 4, 6 | 1858, 1858 | 4 | 12 | 2 | 10 |
| F108, \(b=2,t=3\) | 𝔽₇ | 99 | 486 | 6, 2 | 16761, 16761 | 0 | 99 | 18 | **81** |

**Gerechnet.** Insgesamt 46 gültige innere Richtungen: je fünf für die acht Zeilen über 𝔽₇, sechs für das binäre Zertifikat über 𝔽₈. Je Zertifikat blieb τ konstant, obwohl sich teilweise Punktzahl und Kegelschnittmasken änderten. Bei Hopcroft–Kerr und beim binären 79er stammen die Beiträge zu \(U_{\rm lok}\) von eindimensionalen Räumen. Bei q13–q16 und F108 hat **jede** geprüfte maximale Maske einen vollrangigen rechten Komplementraum, also \(U_Q=0\). Kontrollläufe für F108: über 𝔽₅ bei \(z=2,3,4\) je 3265 maximale Masken und τ = 99; über 𝔽₃ mit \(b=2,t=1,z=2\) 78 maximale Masken und τ = 99. Die 𝔽₃-/𝔽₅-Kontrollen sind im angehängten Programm optional.

**Hergeleitet (Feld und Normalisierung).** Die rationalen und ganzzahligen Zertifikate wurden modulo 7 gelesen; 8 und 16 als Ausgabeskalen sind Einheiten. Die binäre Zerlegung kann nicht in ungerade Charakteristik übertragen werden. Die Rechnung verwendet dort 𝔽₈ mit \(T^3+T+1=0\); die Faktoren des Verfahrens selbst bleiben binär. Für jede innere Richtung bilden wir \(d_j=A_jx\) und \(b_j=y^\top B_j\) mit \(x^\top y=0\). Gültig heißt: jedes \(d_j\ne0\). Eine äußere affine Bezugsrichtung \(u\) mit \(u^\top d_j\ne0\) wird, soweit vorhanden, im Testfeld ausgewiesen. Beim 486er und beim binären 79er existiert sie in diesen Schnitten nicht im kleinen Testfeld; man nimmt ausdrücklich \(u=(1,\theta,\theta^2)\) in einer kubischen Erweiterung, wobei \(\theta\) Grad drei hat. Der eigentliche Masken- und Rangtest findet weiterhin im kleinen Feld statt. Projektive Basiswechsel ändern die erlaubten Masken nicht; die Normalisierung skaliert \(U\) nur mit einer invertierbaren Diagonalen und bewahrt Träger und Dimensionen. Die innere Richtung \(x\) ist der für τ relevante Normalisierungsparameter; **diese** wurde variiert.

## 2. Warum die Vollerhebung vollständig ist

**Hergeleitet.** Zu \([d_j]\) bilde ich \(\nu_2(d_j)\) aus den sechs Monomen \(d_0^2,d_0d_1,d_0d_2,d_1^2,d_1d_2,d_2^2\), auch in Charakteristik zwei ohne zusätzliche Faktoren. Schleife über alle von null verschiedenen Koeffizientenvektoren eines Kegelschnitts, bis auf Skalar (erste Nichtnullkoordinate eins). Das sind 19.608 Formen über 𝔽₇ und 37.449 über 𝔽₈. Die Masken sind die Nullmengen auf den verschiedenen projektiven Punkten \([d_j]\), wobei bei wiederholten Punkten alle zugehörigen Termine gemeinsam in die Maske gehen. Enthaltene Masken darf man verwerfen, da \(U_S\subseteq U_T\) für \(S\subseteq T\).

**Hergeleitet.** Auch Kegelschnitte über einem größeren Feld liefern **keine zusätzlichen lokalen Dimensionen** für die fest gewählten kleinen Schnitte. Schneidet eine Form über der Erweiterung einen Träger \(S\) aus, so hat das über dem Testfeld definierte Auswertungssystem auf \(S\) Rang höchstens fünf. Es besitzt daher schon im Testfeld einen nichtnullten Kernvektor. Der so definierte rationale Kegelschnitt trifft mindestens \(S\). Die Kerne der rechten Komplementmatrizen über der Erweiterung sind die Skalarerweiterungen der Kerne über dem Testfeld. Durch Aufsummieren folgt Gleichheit der lokalen Spanne, bis auf Skalarerweiterung. Insbesondere macht die kubische Erweiterung für \(u\) den Befund nicht schwächer.

**Hergeleitet.** Für eine Maske \(S\) ist \(U_S\) über die injektive Abbildung \(v\mapsto (b_j v)_j\) genau der Kern der Matrix mit Zeilen \(b_j\) für \(j\notin S\). Das Programm wählt zunächst eine Informationsmenge von \(m\) unabhängigen Zeilen des gesamten rechten Auswertungsraums. In diesen Koordinaten verschwinden alle nicht in \(S\) liegenden Informationskoordinaten sofort. Die Komplementmatrix wird daher nur auf die verbleibenden Koordinaten eingeschränkt. Die berechneten Kerne werden anschließend in den gemeinsamen \(m\)-dimensionalen Koordinatenraum zurückgelegt und dort aufgespannt. Bei τ = m sind alle Einzelkerne null; bei τ < m liefert die Elimination explizit den Rang ihrer Summe.

**Hergeleitet (generischer Schluss, nicht Minimierung).** Für ein festes der getesteten Zertifikate mit τ = m bei einem guten \(z_0\) folgt τ = m auch über dem rationalen Funktionenkörper des inneren Schnittparameters, über demselben Grundfeld. Wäre dort ein nichtnullter lokaler Vektor mit Träger \(S\) vorhanden, verschwänden alle \(6\times6\)-Minoren der Veronese-Matrix auf \(S\) und alle \(m\times m\)-Minoren der rechten Komplementmatrix identisch als Polynome in \(z\). Beides bliebe bei \(z_0\) wahr. Dort würde ein rationaler Kegelschnitt mindestens \(S\) treffen und ein nichtnullter rechter Kern existieren, Widerspruch. Das betrifft insbesondere F108 in den gemessenen Realisierungen und q13–q16 modulo 7. Es schließt nicht aus, dass über größeren Körpern ein spezieller innerer Schnitt τ senkt.

## 3. Abbruch und Einordnung

**Hergeleitet.** Die Abbruchbedingung ist klar erfüllt. Bei F108 haben \(2k=\delta_2=18\) nach Opus, aber \(\tau=99\); bei q13–q16 steht \(\delta_2=2\) neben \(\tau=m\), in den jeweils geprüften Zertifikaten und Feldschnitten. Astras **erste** Ungleichung kann eine Konstruktion exakt beschreiben, während die Abschätzung über Kegelschnitte bei derselben Konstruktion stark an Information verliert. Insbesondere sind 18 Dreiecksatome beim 486er kein Nachweis für eine Kegelschnitt-Sättigung. Für einen konkreten Kandidaten bleibt \(\delta_2\) der bessere billige Filter.

**Offen.** Teil 2 wurde nach der im Auftrag gesetzten Abbruchregel nicht begonnen. Es gibt hier weder einen Beweis noch eine Widerlegung einer universellen Obergrenze für **optimal gewähltes** τ bei beliebigem innerem Schnitt. Ein erneuter Versuch müsste entweder spezielle Schnitte über größeren Körpern begründet kontrollieren oder eine feinere geometrische Größe anstelle von τ benutzen. Die zweite Differenz selbst ist von diesem Negativbefund nicht betroffen.

[main]: https://github.com/Justus42/matmul-rank-n2m/tree/7eeb4c8211cd13d37dde120d6cd1f823604a3ba6
[pr]: https://github.com/Justus42/matmul-rank-n2m/pull/1630
[auftrag]: https://github.com/Justus42/matmul-rank-n2m/blob/7eeb4c8211cd13d37dde120d6cd1f823604a3ba6/erkundung/moonshots/auftrag-chatgpt-tau-unterseite.md
[astra]: https://github.com/Justus42/matmul-rank-n2m/blob/7eeb4c8211cd13d37dde120d6cd1f823604a3ba6/erkundung/moonshots/openrouter/astra-32m-obere-steigung.md
[opus]: https://github.com/Justus42/matmul-rank-n2m/blob/7eeb4c8211cd13d37dde120d6cd1f823604a3ba6/erkundung/moonshots/opus-gegenlesung-zweite-differenz.md
[dot]: https://github.com/Justus42/matmul-rank-n2m/blob/7eeb4c8211cd13d37dde120d6cd1f823604a3ba6/erkundung/moonshots/chatgpt-486er-produktraum.md

## Anhang: Eigenständiger Prüfer (Node.js)

**Gerechnet.** Aus diesem Anhang als tau.js speichern. Aufruf: „node tau.js /pfad/zum/repo“ auf dem oben genannten Stand; mit „--controls“ nach dem Repo-Pfad zusätzlich 𝔽₃- und 𝔽₅-Läufe für F108. Keine Abhängigkeiten außer Node.js und den Lean-Quelldateien. Ein vollständiger Node-Nachlauf der neun Zeilen ergab die 46 Werte. Das Programm führt keine Lean-Prüfung aus; es verwendet die von Opus bereits kontrollierten Zertifikate und bildet den hier neuen Konik-Rangtest nach.

```js
'use strict';
const fs=require('node:fs');const root=process.argv[2]||'.';const read=name=>fs.readFileSync(root+'/lean/YangBounds/'+name,'utf8');const lean=read('KernsatzEnd.lean');
const assemble = (P,b,t,z,x0=[1,2,4])=>{
const mod=x=>((x%P)+P)%P, inv=x=>{let y=mod(x),a=1,k=P-2;if(!y)throw Error('zero');while(k){if(k%2)a=mod(a*y);y=mod(y*y);k=Math.floor(k/2)}return a}, dot=(a,b)=>mod(a.reduce((s,x,i)=>s+x*b[i],0)),cross=(a,b)=>a.map((_,i)=>mod(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]));
function echelon(n){const bas=Array(n);let r=0;return {bas,rank:()=>r,add(v){v=v.map(mod);for(let i=0;i<n;i++){let c=v[i];if(!c)continue;if(!bas[i]){let u=inv(c);for(let j=i;j<n;j++)v[j]=mod(v[j]*u);bas[i]=v;r++;return true}for(let j=i;j<n;j++)v[j]=mod(v[j]-c*bas[i][j])}return false}}}
const sE=lean.split("def F108 :")[1].split("  redir_eq")[0];
const tri=[...sE.split("  valid")[0].matchAll(/\.inl \((\d), (\d), (\d)\)/g)].map(m=>m.slice(1).map(Number));
const red=[...sE.split("  red :=")[1].split("  line :=")[0].matchAll(/!\[(\d+), (\d+)\]/g)].map(m=>m.slice(1).map(Number));
const lns=[...sE.split("  line :=")[1].matchAll(/!\[\((\d), (\d)\), \((\d), (\d)\)\]/g)].map(m=>[3*Number(m[1])+Number(m[2]),3*Number(m[3])+Number(m[4])]);
const pts=[[1,0,0],[0,0,1],[b,b+t*(b-1),t],[0,1,0],[b,1,-1],[1,1,t],[1,1,0],[0,1,-1],[b,1,t]], nrms=[[0,0,1],[0,1,1],[0,t,-1],[1,-1,0],[1,0,0],[1,-b,0],[1,-1,b-1],[-1-t,1,1],[t,0,-b]];
const ids=l=>{let i=Math.floor(l/3),j=l%3;return [i,3+(j-i+3)%3,6+j]};
for(let l=0;l<9;l++)for(let j=0;j<9;j++)if((dot(nrms[l],pts[j])===0)!==ids(l).includes(j))throw Error("faithfulness");
let T=[];for(let i=0;i<18;i++)for(let l=0;l<9;l++)if(ids(l).every((j,k)=>j%3!==tri[i][k]))T.push({ids:ids(l),wt:[i]});
let star=pts.slice(), col=Array.from({length:9},(_,i)=>Math.floor(i/3));
for(let j=0;j<27;j++){star.push(cross(nrms[lns[j][0]],nrms[lns[j][1]]));col.push(Math.floor(j/9));for(let l of lns[j]){let a=ids(l);a[col[9+j]]=9+j;T.push({ids:a,wt:red[j]})}}
const cc=[[],[],[]], R=new Map(), E=echelon(216);
for(let [i,v] of T.entries()){
 const [a,b,c]=v.ids.map(j=>star[j]);let found=false;
 for(let h=0;h<3&&!found;h++)for(let k=h+1;k<3&&!found;k++){let d=mod(a[h]*b[k]-a[k]*b[h]);if(!d)continue;let A=mod((c[h]*b[k]-c[k]*b[h])*inv(d)), B=mod((a[h]*c[k]-a[k]*c[h])*inv(d));v.g=a.map(x=>mod(A*x)); v.h=b.map(x=>mod(B*x));if(!A||!B||c.some((x,j)=>mod(x-v.g[j]-v.h[j])))throw Error('frame');found=true;}
 if(!found)throw Error('dependent');
 for(let k=0;k<3;k++)for(let at of v.wt){let key=v.ids[k]+','+at;let row=R.get(key)??Array(216).fill(0);if(k!==0)row[i]=k===1?-1:1;if(k!==1)row[i+108]=k===0?1:-1;R.set(key,row);}
}
for(const row of R.values())E.add(row);
const U=[];for(let i=0;i<216;i++)if(!E.bas[i]){let v=Array(216).fill(0);v[i]=1;for(let j=i-1;j>=0;j--)if(E.bas[j]){let d=0;for(let k=j+1;k<216;k++)d+=E.bas[j][k]*v[k];v[j]=mod(-d)}U.push(v)}
const L=[],B=[];const a1=echelon(3*99);const vout=(a,b)=>a.flatMap(x=>b.map(y=>mod(x*y)));
for(let [i,v] of T.entries()){let r=U.map(u=>u[i]),s=U.map(u=>u[i+108]);L.push([v.g,v.h]);B.push([r,s]);a1.add(vout(v.g,r));}
let jins=0;const U1=[[1,0],[1,-1],[1,0]], U2=[[-1,1],[0,1],[0,1]], V1=[[1,1],[1,0],[1,0]], V2=[[0,1],[1,1],[0,1]];
let byJ=[];
for(let j=0;j<36;j++){
 let E=echelon(99),k=col[j],a=star[j],S=[],basis=[];
 for(let [i,v] of T.entries())if(v.ids[k]===j){
 let [r,s]=B[i], d=k===0?s:k===1?r:r.map((x,h)=>mod(x-s[h]));
 S.push([i,d]);
 if(E.add(d)){basis.push(d);jins++;a1.add(vout(a,d));for(let [u,w] of [[U1[k],V1[k]],[U2[k],V2[k]]]){L.push(u.map(x=>a.map(y=>mod(x*y))));B.push(w.map(x=>d.map(y=>mod(x*y))));}}}
 let e=echelon(99+basis.length);basis.forEach((v,i)=>e.add(v.concat(basis.map((_,j)=>Number(j===i)))));
 let spans=basis.map(()=>[]), coeff=basis.map(()=>[]);
 for(let [i,r] of S){let v=r.concat(basis.map(()=>0));for(let j=0;j<99;j++)if(v[j]){let c=v[j];if(!e.bas[j])throw Error('span');for(let k=j;k<v.length;k++)v[k]=mod(v[k]-c*e.bas[j][k]);}for(let j=0;j<basis.length;j++)if(v[j+99]){spans[j].push(i);coeff[j].push(mod(-v[j+99]));}}
 for(let i=0;i<spans.length;i++)byJ.push({j,pair:byJ.length,sp:spans[i],coeff:coeff[i]});
}
return {L,B,byJ,a1:a1.rank(),R:E.rank()};};
function tau(raw,q,x,seed){
const bin=q===8, neg=a=>bin?a:(q-a)%q, add=(a,b)=>bin?a^b:(a+b)%q;
const tab=Array.from({length:q},(_,a)=>Array.from({length:q},(_,b)=>{if(!bin)return a*b%q;let c=0,aa=a;while(b){if(b&1)c^=aa;b>>=1;aa<<=1;if(aa&8)aa^=11;}return c;}));
const inv=tab.map(row=>row.indexOf(1)), mul=(a,b)=>tab[a][b], sub=(a,b)=>add(a,neg(b));
function dot(a,b){let v=0;for(let i=0;i<a.length;i++)v=add(v,mul(a[i],b[i]));return v;}
function insert(E,w,n){let v=w.slice();for(let i=0;i<n;i++)if(v[i]){let c=v[i],r=E[i];if(!r){for(let j=i;j<n;j++)v[j]=mul(inv[c],v[j]);E[i]=v;return true}for(let j=i;j<n;j++)v[j]=sub(v[j],mul(c,r[j]));}return false;}
let y=[neg(x[1]),x[0]],m=raw[0][1].length/2,D=[],B=[];
for(let [a,b] of raw){let d=[0,1,2].map(i=>dot(x,[a[i],a[i+3]]));if(!d.some(Boolean))return {invalid:true,x};D.push(d);B.push(b.slice(0,m).map((w,i)=>dot(y,[w,b[i+m]])));}
function rand(){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed;}
let u=null;
for(let t=0,j=rand()%q**3;t<q**3;t++,j=(j+1)%q**3){let cand=[j%q,Math.floor(j/q)%q,Math.floor(j/q**2)];if(D.every(d=>dot(d,cand))){u=cand;break;}}
let pts=[],keys=new Map(),rid=D.map(d=>{let c=inv[d.find(Boolean)],v=d.map(x=>mul(c,x)),k=v.join("");if(!keys.has(k)){keys.set(k,pts.length);pts.push(v.flatMap((a,i)=>v.slice(i).map(b=>mul(a,b))));}return keys.get(k)});
let bits=pts.map((_,j)=>1n<<BigInt(j)), masks=new Map();
for(let j=0;j<6;j++){let v=Array(6).fill(0);v[j]=1;
function go(h){if(h===6){let mask=0n,k=0;for(let i=0;i<pts.length;i++)if(!dot(v,pts[i])){mask|=bits[i];k++;}masks.set(mask,k);return;}for(let k=0;k<q;k++){v[h]=k;go(h+1);}}go(j+1);}
let maximal=[];
for(let [s,k] of [...masks].sort((a,b)=>b[1]-a[1]))if(!maximal.some(t=>(t&s)===s))maximal.push(s);
let E=Array(m),I=[];
B.forEach((v,i)=>{if(insert(E,v,m))I.push(i);});if(I.length!==m)throw Error('U not full');
let aug=I.map((i,j)=>B[i].concat(Array.from({length:m},(_,l)=>+(j===l))));
for(let i=0;i<m;i++){let j=aug.findIndex((v,j)=>j>=i&&v[i]);[aug[i],aug[j]]=[aug[j],aug[i]];let u=inv[aug[i][i]];aug[i]=aug[i].map(x=>mul(x,u));for(let j=0;j<m;j++)if(i!==j&&aug[j][i]){let c=aug[j][i];aug[j]=aug[j].map((x,k)=>sub(x,mul(c,aug[i][k])));}}
let C=B.map(v=>Array.from({length:m},(_,j)=>dot(v,aug.map(a=>a[m+j]))));if(!I.every((k,j)=>C[k].every((y,i)=>y===+(i===j))))throw 'information';
let loc=Array(m),ld=0,hist={},bitrow=rid.map(j=>bits[j]);
for(let s of maximal){const J=I.flatMap((i,j)=>(bitrow[i]&s)?[j]:[]);let E=Array(J.length),rk=0;
for(let i=0;i<C.length&&rk<J.length;i++)if(!(bitrow[i]&s))if(insert(E,J.map(j=>C[i][j]),J.length))rk++;
let d=J.length-rk;hist[d]=(hist[d]??0)+1;
if(d)for(let f=0;f<J.length;f++)if(!E[f]){
let v=Array(J.length).fill(0);v[f]=1;for(let j=f-1;j>=0;j--)if(E[j])v[j]=neg(dot(E[j],v));let w=Array(m).fill(0);J.forEach((i,j)=>{w[i]=v[j]});if(insert(loc,w,m))ld++;
}}
return {q,x,u,m,r:raw.length,points:pts.length,masks:masks.size,maximal:maximal.length,hist,local:ld,tau:m-ld};
}
function main(tau,assemble,read) {
const P=7,mod=x=>(x%P+P)%P, get=(t,b,n)=>{let o=[];b=BigInt(b);for(let i=0;i<n;i++){o.push(Number(t%b));t/=b;}return o;};
function raw(file,nm,m,b,dec,q){let t=read(file).split("def "+nm+" : List Term := [")[1].split("]")[0];return [...t.matchAll(/\((\d+),\s*(\d+),\s*(\d+)\)/g)].map(z=>{let a=get(BigInt(z[1]),b,6).map(dec),y=get(BigInt(z[2]),b,2*m).map(dec);return [[a[0],a[2],a[4],a[1],a[3],a[5]],y];});}
const result=[];
const hk="PappusHopcroftKerr.lean", read5=x=>mod(x<=2?x:x-5),readq=x=>mod(x%2===0?x/2:-(x+1)/2);
const d=assemble(7,2,3,5);
const cases=[...[[3,hk],[4,hk],[5,hk]].map(([m,f])=>["hk"+m,P,raw(f,"hk"+m,m,5,read5,P)]),...[13,14,15,16].map(m=>["q"+m,P,raw(m<=14?"PappusData"+m+".lean":"PappusDyadic.lean","q"+m,m,256,readq,P)]),["binär16",8,raw("PappusBinary16.lean","binaryTerms16",16,256,x=>x,8)],["F108",P,d.L.map((x,i)=>[x.flat(),d.B[i].flat()])]];
for(let [n,q,r] of cases){
  let a=Array.from({length:q},(_,i)=>[1,i]).concat([[0,1]]), seed=20261218+n.length*17;
  for(let i=a.length-1;i>0;i--){seed=(Math.imul(seed,1664525)+1013904223)>>>0;let j=seed%(i+1);[a[i],a[j]]=[a[j],a[i]];}
  for(let x of a){let z=tau(r,q,x,seed);if(!z.invalid){result.push({n,...z});console.log(JSON.stringify({n,...z}));}}
}
return result;
}
main(tau,assemble,read);
if(process.argv.includes('--controls'))for(let [q,b,t,zs] of [[3,2,1,[2]],[5,2,3,[2,3,4]]]){
 const A=assemble(q,b,t,2), raw=A.L.map((x,i)=>[x.flat(),A.B[i].flat()]);
 for(let z of zs) console.log(JSON.stringify({n:'F108-control',...tau(raw,q,[1,z],20261218)}));
}
```


## Nachrechnung (Begleitchat)

**gerechnet.** Das Skript `tau.js` aus dem Anhang lief am 18.12. unverändert mit `--controls` gegen `lean/YangBounds/` bei Commit 7eeb4c8, unter Node 22, in etwa 12 Sekunden. Es lieferte alle 46 Werte des Berichts und die Kontrollläufe über F₃ und F₅. τ lag bei hk3–hk5 durchweg bei 0, bei q13–q16 bei m, beim binären 79er bei 12 und bei F108 bei 99. Das gilt in jeder geprüften inneren Richtung.
