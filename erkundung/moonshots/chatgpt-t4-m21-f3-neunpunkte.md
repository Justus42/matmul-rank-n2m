Außerhalb der Stufen, ungeprüft, kein Status.

# Vier-Atom-Moonshot: 21 Spalten im treuen Neun-Punkte-Netz über F₃

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **Das Zusatzsternprofil \(2+2+1\) bei \(m=21\) fällt** im treuen F108-Neun-Punkte-Netz über \(\mathbb F_3\) in der Realisierung \((b,t)=(2,1)\). | hergeleitet; vollständige Inzidenzprüfung und Gauß-Rangtest auf dem engen Rand | Andere Realisierungen und Körper sind nicht erfasst. |
| In genau diesem Netz über \(\mathbb F_3\) fallen auch \(3+2,\ 3+1+1,\ 2+1+1+1\). Zusammen mit dem vorigen Bericht fallen damit sämtliche Zusatzsternprofile für den schlupffreien Vier-Atom-Kandidaten \(103/21\). | hergeleitet und vollständig gerechnet | Gegenlesung; keine allgemeine Ranguntergrenze. |
| Neuer lokaler Filter: Eine gewöhnliche Geradengruppe liefert modulo den reinen Termbildern höchstens \(2\dim H-\dim(H\cap K^{I_L})\). | hergeleitet | Übertragung auf andere alte Netze bzw. nichtdreieckige Atome prüfen. |

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand auf [main](https://github.com/Justus42/matmul-rank-n2m/commit/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2). Kein Lean, keine Repo-Änderung.

## 1. Geltungsbereich

**Übernommen (Quelle).** [Astra §§1–5, 8.4][astra], [Fable §§4–6][fable], sowie der unmittelbar vorherige Bericht *Vier Atome mit mehreren Zusatzsternen*. Wie dort: das alte Dreiecksmodell bleibt, drei feste Farben, genau zwölf reine Terme vom Gewicht \(e_t\), und jeder andere Term benutzt wenigstens einen Zusatzstern. Höchstens drei, mindestens einer. Ein Term benutzt drei verschiedenfarbige, verschiedene, kollineare Punkte. An einem alten Stern darf ein Gewichtsvektor nur Koordinaten der Atome haben, die diesen Stern enthalten. Zusatzsternindizes dürfen mit alten oder anderen Zusatzsternindizes geometrisch zusammenfallen, sofern kein einzelner Term zwei zusammenfallende Punkte verwendet.

**Übernommen (Quelle).** F108s treue Realisierung ist [KernsatzEnd.lean][net], hier mit \(b=2,\ t=1\) in \(\mathbb F_3\). Für \(T=4,\ m=21,\ \sigma=h=b_{\rm rel}=0\) lauten die Zielwerte \(n=23,\ d=5,\ r=103\). Der Normalenoperator muss Rang 46 erreichen. Zwölf reine Terme tragen 24 unabhängige Normalenbedingungen, die elf nichtreinen müssen **weitere 22** modulo dem reinen Bild tragen. Die Tests unten lassen jede Kandidatengerade und jeden zulässigen Gewichtsvektor zu; sie benötigen keine gewöhnliche Paarorganisation.

## 2. Die Schärfung, die die Rechnung ermöglicht

**Hergeleitet.** Fixiere einen Zusatzstern \(v\) und eine gewöhnliche Gerade \(L\) mit alten Enden \(a,b\). Mit \(H=W_v\cap K^{J_a\cap J_b}\) (zwei alte Enden zulässig) ist das mögliche Bild dieser Gruppe von \(H\oplus H\) parametrisiert: \(x,y\) können die Koeffizienten an \(a,b\) sein, am Zusatzstern steht \(-x-y\). Ist \(L\) eine reine Seite eines Atoms \(t\), dann ist der reine Transport \((e_t,-e_t,0)\) zwischen denselben alten Enden bereits im reinen Bild. Das gilt für alle \(e_t\) aus \(I_L\), dem Satz der Atome mit reiner Seite \(L\). Folglich liegt das gesamte \(\dim(H\cap K^{I_L})\)-dimensionale Transportstück im reinen Bild. Die obere Schranke pro gewöhnlicher Geradengruppe wird
\[
  2\dim H-\dim(H\cap K^{I_L}).
\]
Das verbessert \(2\dim H\) und lässt sich mit Astras anderem Deckel \(4q_v\) für die Summe aller gewöhnlichen Geraden am Stern kombinieren.

**Hergeleitet.** Für eine Ausnahme mit einem alten Stern und zwei Zusatzsternen \(v,v'\) geht es stets um ihre eine gemeinsame Gerade und den Gewichtsraum \(J=W_v\cap W_{v'}\). Für jeden zulässigen alten Stern \(a\) auf der Geraden ist \(H_a=J\cap K^{J_a}\). Beiträge an \(a\) benötigen höchstens \(\dim H_a\) Dimensionen. Sobald diese Beiträge feststehen, bleibt in der Differenz der Zusatzsternkomponenten nur ein Element von \(\sum_a H_a\). Alle Normalen auf derselben Geraden sind proportional. Damit ist der Gesamtrang der Paar-Ausnahmen höchstens
\[
 \sum_a\dim H_a+\dim\sum_a H_a.
\]
Eine Ausnahme mit drei Zusatzsternen trägt höchstens das Doppelte ihrer gemeinsamen Gewichtsdimension, und nur bei tatsächlicher Kollinearität und drei verschiedenen Farben/Punkten.

## 3. Vollständigkeit des Scans

**Gerechnet.** Die 5 985 Multimengen von vier Atomen aus den bekannten 18 Atomtypen zerfallen in **89 Bahnen** unter den 108 tatsächlich nachgerechneten projektiven Symmetrien des gefärbten Netzes (globale Farbpermutation erlaubt). Die Symmetrien werden als invertierbare \(3\times3\)-Matrizen über \(\mathbb F_3\) modulo Skalar erzeugt, nicht als angenommene kombinatorische Automorphismen. Jede Bahntransformation permutiert die Atomkoordinaten, setzt auf den Normalen einen invertierbaren gemeinsamen Basiswechsel und pro Gerade einen harmlosen Skalar. Die Rangkriterien bleiben daher gleich. Die 39 Zusatzsternlabels sind die 13 projektiven Punkte mal drei Farben. Mehrere Zusatzsternindizes mit gleichem Label bleiben separat. Die Gewichtsgeraden und Gewichtsebenen werden homogen vollständig enumeriert (40 bzw. 130); ebenso die 40 Hyperräume.

**Gerechnet.** Der Filter aus dem vorigen Bericht für \(U=\sum_v W_v\) wird vorangestellt:
\[
  12 \le 2\sum_{a\in O}\dim(U\cap K^{J_a})-3\dim U
          -2\sum_L \dim(U\cap K^{I_L}).
\]
Hier subtrahiert man zuerst den Rang der Summenabbildung (drei pro unabhängiger Gewichtsdimension) und dann die schon enthaltenen reinen Transporte. Der Checker filtert anschließend zunächst nach Farben und dann nach tatsächlichen Punktlagen. In der zweiten Phase zählt er gewöhnliche Terme nur auf Geraden durch den gewählten Zusatzstern und zwei geeignete alte Punkte; Ausnahmen nur auf den tatsächlichen Verbindungsgeraden der Zusatzsterne. Die hier verwendeten numerischen Schranken sind obere Schranken für **alle** gleichzeitig möglichen Beiträge, auch wenn sie nicht unabhängig sind.

| Zusätzliche Gewichtsdimensionen | Eingrenzung und Ergebnis |
|---|---|
| \(2+2+1\) | 30 313 400 Gewichtsbelegungen über die Bahnen. Verschärfte Punktschranke lässt nur 15 276 Fälle mit oberer Ranggrenze mindestens 20 durch. **Jeder** dieser Fälle hat in voller Gaußrechnung genau **14** Dimensionen über dem reinen Bild. Alle anderen haben höchstens 19. |
| \(3+1+1\) | 2 919 200 Gewichtsbelegungen. Die noch relevanten tatsächlichen Punktlagen liefern höchstens 21, keine erreicht 22. |
| \(3+2\) | 462 800 Gewichtsbelegungen. Bereits die nach tatsächlichen Geraden gebildeten, pro Farbe maximierten Teilschranken kommen zusammen höchstens auf 19. Hier braucht es keine gemeinsame Punktwahl mehr. |
| \(2+1+1+1\) | Drei Fälle nach den Gewichtsgeraden der kleinen Sterne: alle verschieden, genau zwei gleich, alle gleich. Die ersten zwei haben keine Konfiguration, die nach Gewichtspivot und Punktkapazitäten noch 22 erreicht. Sind alle drei gleich, ergibt sich höchstens 20. |

**Hergeleitet / gerechnet (genauer Gaußtest für \(2+2+1\)).** Für jeden legalen Term und jede zulässige Gewichtslinie füge ich beide Generatoren des zweidimensionalen Koeffizientenraums ein: Normalenform mal Gewicht an zwei der drei Sterne, jeweils mit Gegenbuchung am dritten. Reine Terme kommen mit \(e_t\) hinzu. Der Rang der gesamten zulässigen Liste minus 24 ist eine Obergrenze für jeden ausgewählten Kern. Die 15 276 Randfälle haben einheitlich Rang \(24+14=38\), nicht 46. Die Schranke 20 im Vorfilter war also deutlich zu großzügig. Es gibt keinen Punktfall dieses Profils, den man bis zur Ausgabe- oder Brent-Prüfung verfolgen müsste.

**Hergeleitet (Vier-Stern-Sieb).** Bei \(2+1+1+1\) ist der zweidimensionale Stern fest. Die drei kleinen Sterne werden nach ihren Gewichtslinien gruppiert. Zwischen verschiedenen Gruppen entsteht keine Paar- oder Dreierausnahme: Dafür müssten alle beteiligten Sterne eine gemeinsame Richtung haben. Daher dürfen die Gruppen separat maximiert und addiert werden (eine sichere Überschätzung). Bei einer Gruppe gleicher Linie wird jede Punktkombination gegen die tatsächlichen Paar- und Dreiergeraden geprüft, einmal mit und einmal ohne Mitgliedschaft der Linie in der Ebene des großen Sterns. Wenn alle drei kleinen Sterne dieselbe Linie außerhalb der großen Ebene tragen, gilt für sie die Schranke des eindimensionalen Falls (höchstens sechs nichtreine Terme); plus höchstens acht Dimensionen am großen Stern ergibt höchstens 20. Die übrigen Profile, ein einziger Stern, \(4+1\) und ausschließlich eindimensionale Sterne, fallen bereits nach dem vorigen Bericht.

**Offen.** Dies schließt \(103/21\) nur als **schlupffreien Vier-Dreiecks-Kern in genau diesem Netz und dieser \(\mathbb F_3\)-Realisierung** aus. Ein allgemeiner 103er, ein anderes Netz, größere Felder, nichtdreieckige Atome und ein anderer Vervollständigungstyp sind nicht ausgeschlossen. Für den nächsten Konstruktionsversuch würde ich das alte Netz verlassen, statt dieselbe \(\mathbb F_3\)-Geometrie weiter umzubauen. Der neue pro Gerade abgezogene Transport lässt sich dabei als billiger Vorfilter behalten.

[astra]: https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/openrouter/astra-32m-dichte-netze.md
[fable]: https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/claude/fable-ceva-kerne.md
[net]: https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/lean/YangBounds/KernsatzEnd.lean

## Anhang: reproduzierbarer Prüfer

Als pruefe-m21.js speichern. Vier Aufrufe: node pruefe-m21.js 221, node pruefe-m21.js 311, node pruefe-m21.js 32, node pruefe-m21.js 2111. Bei 221 wird absichtlich schon ab der großzügigen Schranke 20 vollständig gaußeliminiert; damit ist die stärkere 19er-Obergrenze reproduzierbar.

```js

const pts=[];for(let i=1;i<81;i++){let a=Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3);if(a.find(Boolean)===1)pts.push(a);}
function numb(v){return v.reduce((s,x,j)=>s+x*3**j,0);}
function choose(n,k,f){let s=[];(function loop(i){if(s.length===k){f(s.slice());return;}for(let j=i;j<=n-k+s.length;j++){s.push(j);loop(j+1);s.pop();}})(0);}
function dims(V){let hist=Array(16).fill(0);for(let n of V){let z=0;for(let j=0;j<4;j++)if(Math.floor(n/3**j)%3)z|=1<<j;hist[z]++;}
return hist.map((_,m)=>{let x=hist.reduce((k,v,s)=>(s&~m)?k:k+v,0);return Math.round(Math.log(x)/Math.log(3));});}
let S=Array.from({length:5},()=>[]);
for(let u=1;u<=3;u++){
 let map=new Map;
 choose(pts.length,u,I=>{let V=[0];for(let i of I){let L=V.slice();for(let c=1;c<3;c++)for(let n of V)L.push(numb(pts[i].map((x,j)=>(c*x+Math.floor(n/3**j)%3)%3)));V=[...new Set(L)];}if(V.length!==3**u)return;V.sort((a,b)=>a-b);let key=V.join(',');if(!map.has(key))map.set(key,{dim:dims(V),I,V});});
 S[u]=[...map.values()];
}
S[4]=[{dim:Array.from({length:16},(_,i)=>i.toString(2).replaceAll('0','').length),V:Array.from({length:81},(_,i)=>i)}];
let L=Array.from({length:9},(_,i)=>{let a=Math.floor(i/3),c=i%3;return [a,3+(c-a+3)%3,6+c];});
let T=[];for(let a=0;a<3;a++)for(let b=3;b<6;b++)for(let c=6;c<9;c++){let bad=[a,b,c],pure=L.map((v,i)=>[v,i]).filter(([v])=>v.every(i=>!bad.includes(i))).map(x=>x[1]);if(pure.length===3)T.push({bad,pure});}

const norm=a=>{let b=a.find(x=>x);return b?a.map(x=>x*b%3):a;};
function cr(a,b){return a.map((_,i)=>(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3]+12)%3);}
const dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0)%3;
const geoOld=[[1,0,0],[0,0,1],[2,0,1],[0,1,0],[2,1,2],[1,1,1],[1,1,0],[0,1,2],[2,1,1]];
const geo=[];for(let i=1;i<27;i++){let p=[i%3,Math.floor(i/3)%3,Math.floor(i/9)];if(p.find(Boolean)===1)geo.push(p);}
const slot=Array.from({length:39},(_,i)=>({p:geo[i%13],c:Math.floor(i/13)}));
function line(a,b,c){let n=cr(a,b);if(!n.some(Boolean)||!cr(a,c).some(Boolean)||!cr(b,c).some(Boolean)||dot(n,c))return null;return norm(n);}
let ordinary=slot.map(({p,c})=>{let out=[];for(let i=0;i<9;i++)for(let j=i+1;j<9;j++){let cs=[c,Math.floor(i/3),Math.floor(j/3)];if(new Set(cs).size!==3)continue;
let n=line(p,geoOld[i],geoOld[j]);if(n)out.push([i,j,n]);}return out;});
let pairs=[];
for(let a=0;a<39;a++)for(let b=a+1;b<39;b++){let A=slot[a],B=slot[b];if(A.c===B.c)continue;let E=[];for(let j=0;j<9;j++){if(Math.floor(j/3)!==3-A.c-B.c)continue;let n=line(A.p,B.p,geoOld[j]);if(n)E.push([j,n]);}if(E.length)pairs.push([a,b,E]);}
function reduce(rows,N=72){let E=Array(N);
let r=0;for(let v of rows){let a=v.slice();for(let j=0;j<N;j++){let z=a[j];if(!z)continue;if(!E[j]){E[j]=a.map(x=>x*z%3);r++;break;}for(let k=j;k<N;k++)if(E[j][k])a[k]=(a[k]+6-E[j][k]*z)%3;}}
return r;}

let allMat=[];
for(let i=0;i<19683;i++){
 let n=i,M=Array.from({length:3},()=>Array.from({length:3},()=>{let x=n%3;n=Math.floor(n/3);return x;}));
 let flat=M.flat();if(flat.find(Boolean)!==1||!dot(M[0],cr(M[1],M[2])))continue;
 let g=geoOld.map(p=>norm(M.map(r=>dot(r,p))).join(',')).map(k=>geoOld.findIndex(v=>norm(v).join(',')===k));
 if(g.some(i=>i<0)||[0,1,2].some(c=>new Set(g.slice(3*c,3*c+3).map(i=>Math.floor(i/3))).size!==1))continue;
 allMat.push(g);
}
let Tr=T.map(a=>a.bad), mat=allMat.map(g=>Tr.map(v=>Tr.findIndex(x=>x.join(',')===v.map(i=>g[i]).sort((a,b)=>a-b).join(','))));
if(mat.length!==108||mat.some(g=>new Set(g).size!==18||g.includes(-1)))throw Error('automorphisms');
let T4=[],Sseen=new Set();for(let a=0;a<18;a++)for(let b=a;b<18;b++)for(let c=b;c<18;c++)for(let d=c;d<18;d++){let q=[a,b,c,d],k=q.join(',');if(Sseen.has(k))continue;T4.push(q);for(let g of mat)Sseen.add(q.map(i=>g[i]).sort((a,b)=>a-b).join(','));}
if(Sseen.size!==5985||T4.length!==89)throw Error('orbit coverage');

const all=[{V:[0],dim:Array(16).fill(0)}].concat(...S);
const map=new Map(all.map((x,i)=>[x.V.join(','),i]));
const ps1=S[1].map(X=>map.get(X.V.join(','))),ps2=S[2].map(X=>map.get(X.V.join(','))),ps3=S[3].map(X=>map.get(X.V.join(',')));
const cords=Array.from({length:81},(_,i)=>Array.from({length:4},(_,j)=>Math.floor(i/3**j)%3));
const support=cords.map(a=>a.reduce((s,x,j)=>s|(x?1<<j:0),0));
const xadd=cords.map(a=>cords.map(b=>numb(a.map((x,j)=>(x+b[j])%3))));
for(let X of all){X.k=X.dim[15];X.hero=X.V.filter(x=>cords[x].find(Boolean)===1);X.mask=X.V.reduce((m,x)=>m|(1n<<BigInt(x)),0n);}
const capI=all.map(X=>all.map(Y=>map.get(X.V.filter(x=>Y.mask&(1n<<BigInt(x))).join(','))));
function add(i,j){
 let a=new Set();for(let x of all[i].V)for(let y of all[j].V)a.add(xadd[x][y]);
 return map.get([...a].sort((a,b)=>a-b).join(','));
}
const add2=all.map((X,i)=>all.map((Y,j)=>add(i,j)));
const Eab=Array.from({length:39},()=>Array(39).fill(null));
for(let [a,b,E] of pairs){Eab[a][b]=Eab[b][a]=E;}
const Eabc=Array.from({length:39},(_,a)=>Array.from({length:39},(_,b)=>Array.from({length:39},(_,c)=>new Set([slot[a].c,slot[b].c,slot[c].c]).size===3?line(slot[a].p,slot[b].p,slot[c].p):null)));
const normL=L.map(v=>norm(cr(geoOld[v[0]],geoOld[v[1]])));
let G=Array.from({length:3},(_,c)=>slot.map((_,i)=>i).filter(i=>slot[i].c===c));
function solve21(mode){
 const P=mode==='221'?ps2:ps3, Q=mode==='311'?ps1:ps2, J=mode==='32'?[0]:ps1, lim=mode==='221'?20:22;
 let report={orbits:T4.length,weights:0,underPivot:0,underColor:0,actual:0,pass:0,max:0,hist:{},maxColor:0,maxPoint:0,ranks:{},win:null};
 for(let [it,ids] of T4.entries()){
  let TS=ids.map(i=>T[i]), old=Array.from({length:9},(_,v)=>TS.reduce((s,t,i)=>s|(!t.bad.includes(v)?1<<i:0),0));
  let lines=Array.from({length:9},(_,v)=>TS.reduce((s,t,i)=>s|(t.pure.includes(v)?1<<i:0),0));
  let pivot=all.map(X=>2*old.reduce((x,k)=>x+X.dim[k],0)-3*X.k-2*lines.reduce((x,k)=>x+X.dim[k],0));
  let ord=all.map(X=>ordinary.map((O,i)=>Math.min(4*X.k,O.reduce((s,[u,v])=>{let M=old[u]&old[v], l=L.findIndex(q=>q.includes(u)&&q.includes(v));if(l<0)throw Error('ordinary net line');return s+2*X.dim[M]-X.dim[M&lines[l]];},0))));
  let ov=ord.map(X=>G.map(A=>Math.max(...A.map(a=>X[a]))));
  let exc=all.map(X=>Array.from({length:39},()=>Array(39).fill(0)));
  let ev=all.map(X=>Array.from({length:3},()=>Array(3).fill(0)));
  for(let i=1;i<all.length;i++)for(let [a,b,E] of pairs){
    let X=all[i],k=0,V=new Set([0]);
    for(let [j,n] of E){k+=X.dim[old[j]];let Vj=X.V.filter(v=>!(support[v]&~old[j]));
      let W=new Set();for(let v of Vj)for(let w of V)W.add(xadd[v][w]);V=W;
    }
    let ca=slot[a].c,cb=slot[b].c;let z=k+Math.round(Math.log(V.size)/Math.log(3));exc[i][a][b]=exc[i][b][a]=z;
    ev[i][ca][cb]=ev[i][cb][ca]=Math.max(ev[i][ca][cb],z);
  }
  function rankCase(i,j,k,a,b,c,UV){
    let rows=[];
    function cols(A,B,C,n,w){let x=new Uint8Array(144),y=x.slice(),v=cords[w];for(let j=0;j<3;j++)for(let z=0;z<4;z++){
      let m=4*j+z,g=n[j]*v[z]%3,h=(3-g)%3;x[12*A+m]=g;x[12*C+m]=h;y[12*B+m]=g;y[12*C+m]=h;}
      rows.push(x,y);
    }
    for(let t=0;t<4;t++)for(let l of TS[t].pure)cols(...L[l],normL[l],3**t);
    for(let [I,g,s] of [[i,a,9],[j,b,10],[k,c,11]])for(let [u,v,n] of ordinary[g])for(let w of all[I].hero)if(!(support[w]&~(old[u]&old[v])))cols(u,v,s,n,w);
    for(let [h,x,y,A,B] of [[UV[0],a,b,9,10],[UV[1],a,c,9,11],[UV[2],b,c,10,11]])
       for(let [z,n] of Eab[x][y]??[])for(let w of all[h].hero)if(!(support[w]&~old[z]))cols(z,A,B,n,w);
    if(Eabc[a][b][c])for(let w of all[UV[3]].hero)cols(9,10,11,Eabc[a][b][c],w);
    return reduce(rows,144)-24;
  }
  for(let ii=0;ii<P.length;ii++)for(let jj=(mode==='221'?ii:0);jj<Q.length;jj++){
    let i=P[ii],j=Q[jj],v=add2[i][j],x=capI[i][j];
    for(let k of J){if(mode==='311'&&k<j)continue;report.weights++;let u=add2[v][k];if(pivot[u]<12){report.underPivot++;continue;}
      let y=capI[i][k],z=capI[j][k],t=capI[x][k];
      if(!(x||y||z))continue;
      let Oi=ov[i],Oj=ov[j],Ok=ov[k];
      for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let c=0;c<(mode==='32'?1:3);c++){
        if(i===j&&a>b)continue;
        let th=t&&a!==b&&a!==c&&b!==c?2:0;
        const ub=Oi[a]+Oj[b]+Ok[c]+ev[x][a][b]+ev[y][a][c]+ev[z][b][c]+th;
        if(ub>report.maxColor)report.maxColor=ub;
        if(ub<lim){report.underColor++;continue;}
        for(let v1 of G[a])for(let v2 of G[b]){
         if(i===j&&a===b&&v1>v2)continue;
         const o=ord[i][v1]+ord[j][v2]+exc[x][v1][v2];
         if(o+Ok[c]+ev[y][a][c]+ev[z][b][c]+th<lim)continue;
         for(let v3 of (mode==='32'?[0]:G[c])){
          const ub=o+ord[k][v3]+exc[y][v1][v3]+exc[z][v2][v3]+(th&&Eabc[v1][v2][v3]?2:0);
          if(ub>report.maxPoint){report.maxPoint=ub;report.peak={ids,s:[i,j,k],v:[v1,v2,v3],cap:ub,rank:rankCase(i,j,k,v1,v2,v3,[x,y,z,t])};}
          if(ub<lim)continue;
          report.actual++;let k0=rankCase(i,j,k,v1,v2,v3,[x,y,z,t]);report.ranks[k0]=(report.ranks[k0]??0)+1;
          if(k0>=22){report.pass++;if(!report.win)report.win={ids,i,j,k,v1,v2,v3,k0,weights:[i,j,k].map(a=>all[a].hero.map(w=>cords[w]))};}
         }
        }
      }
    }
  }
  if(it%10===0)console.log('progress',it,report.actual,report.pass,report.maxColor,report.maxPoint);
 }
 return report;
}

function solve4(){
 let rep={orbits:T4.length,top:[0,0,0],pivot:[0,0,0],tested:[0,0,0],pass:[0,0,0],peak:null};
 for(let [it,ids] of T4.entries()){
  let TS=ids.map(i=>T[i]), old=Array.from({length:9},(_,v)=>TS.reduce((s,t,i)=>s|(!t.bad.includes(v)?1<<i:0),0));
  let lines=Array.from({length:9},(_,v)=>TS.reduce((s,t,i)=>s|(t.pure.includes(v)?1<<i:0),0));
  let pivot=all.map(X=>2*old.reduce((x,k)=>x+X.dim[k],0)-3*X.k-2*lines.reduce((x,k)=>x+X.dim[k],0));
  let ord=all.map(X=>ordinary.map((O,i)=>Math.min(4*X.k,O.reduce((s,[u,v])=>{let M=old[u]&old[v], l=L.findIndex(q=>q.includes(u)&&q.includes(v));if(l<0)throw Error('ordinary net line');return s+2*X.dim[M]-X.dim[M&lines[l]];},0))));
  let ec=ps1.map(i=>{let X=all[i],E=Array.from({length:39},()=>Array(39).fill(0));
    for(let [a,b,P] of pairs){let k=P.reduce((s,[j])=>s+X.dim[old[j]],0);E[a][b]=E[b][a]=k?k+1:0;}return E;});
  let g1=ps1.map((i,k)=>slot.map((_,a)=>Math.max(...ord[i].map((x,b)=>x+ec[k][a][b]))));
  let g1free=ps1.map(i=>Math.max(...ord[i]));
  let g2=ps1.map((i,k)=>slot.map((_,a)=>{
    let q=0;x:for(let b=0;b<39;b++)for(let c=b;c<39;c++){
      let m=ord[i][b]+ord[i][c]+ec[k][a][b]+ec[k][a][c]+ec[k][b][c]+(Eabc[a][b][c]?2:0);q=Math.max(q,m);
    }
    return q;
  }));
  let g2free=ps1.map((i,k)=>{let q=0;for(let b=0;b<39;b++)for(let c=b;c<39;c++)q=Math.max(q,ord[i][b]+ord[i][c]+ec[k][b][c]);return q;});
  const g3memo=new Map();
  function g3(k,a){let key=39*k+a;if(g3memo.has(key))return g3memo.get(key);
    let i=ps1[k],E=ec[k],O=ord[i],q=0;
    for(let b=0;b<39;b++)for(let c=b;c<39;c++)for(let d=c;d<39;d++){
      let m=O[b]+O[c]+O[d]+E[a][b]+E[a][c]+E[a][d]+E[b][c]+E[b][d]+E[c][d]+2*(Number(!!Eabc[a][b][c])+Number(!!Eabc[a][b][d])+Number(!!Eabc[a][c][d])+Number(!!Eabc[b][c][d]));q=Math.max(q,m);
    }
    g3memo.set(key,q);return q;
  }
  function upd(k,cap,rec){rep.tested[k]++;if(cap>rep.top[k])rep.top[k]=cap;if(cap>=22){rep.pass[k]++;if(!rep.peak)rep.peak={ids,cap,k,rec};}}
  for(let i of ps2){
    let inside=ps1.map(j=>capI[i][j]===j);
    for(let a=0;a<39;a++){
      let p=ord[i][a];
      let g=ps1.map((_,k)=>inside[k]?g1[k][a]:g1free[k]);
      let ix=ps1.map((_,k)=>k).sort((j,k)=>g[k]-g[j]);
      if(p+g[ix[0]]+g[ix[1]]+g[ix[2]]>=22)
      for(let j=0;j<40;j++)for(let k=j+1;k<40;k++)for(let l=k+1;l<40;l++){
       let cap=p+g[j]+g[k]+g[l];if(cap<22)continue;
       let u=add2[add2[add2[i][ps1[j]]][ps1[k]]][ps1[l]];
       if(pivot[u]<12){rep.pivot[0]++;continue;}upd(0,cap,[i,a,j,k,l]);}
      for(let j=0;j<40;j++){
       let cap0=p+(inside[j]?g2[j][a]:g2free[j]);
       if(cap0+g[ix[0]]>=22)for(let k=0;k<40;k++)if(j!==k){
         let cap=cap0+g[k];if(cap<22)continue;
         let u=add2[add2[i][ps1[j]]][ps1[k]];
         if(pivot[u]<12){rep.pivot[1]++;continue;}upd(1,cap,[i,a,j,k]);
       }
       if(inside[j]&&pivot[i]>=12){let cap=p+g3(j,a);upd(2,cap,[i,a,j]);}
      }
    }
  }
  if(it%10===0)console.log('progress',it,rep.pass,rep.peak);
 }
 return rep;
}

const mode=process.argv[2];if(!['221','311','32','2111'].includes(mode))throw Error('Use 221, 311, 32 or 2111');console.log(JSON.stringify(mode==='2111'?solve4():solve21(mode)));
```


## Ablage (Begleitchat)

Auftrag direkt im Chat (Fables Suchkriterium, kleinste Fälle T = 4). Programme nicht nachgerechnet, nicht gegengelesen.
