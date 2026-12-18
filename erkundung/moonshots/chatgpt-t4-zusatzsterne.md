Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Moonshot: Vier Atome mit mehreren Zusatzsternen

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Wenn jeder Zusatzstern nur eine Gewichtsrichtung trägt, gilt auch mit Zweier- und Dreier-Ausnahmetermen weiterhin \(n\le3T+2d\) im schlupffreien Dreiecksmodell. | hergeleitet | Gegenlesung, besonders gemeinsame Fünfpunktmenge. |
| \(T=4\), \(m=17,18,19\) sind selbst mit mehrdimensionalen Zusatzsternen ausgeschlossen. | hergeleitet | Nur im angegebenen Dreiecksmodell, nicht für den allgemeinen Rang. |
| \(m=20\) ist in jeder treuen Realisierung des alten Neun-Punkte-Netzes ausgeschlossen, auch mit mehrfach verwendeten Atomen. | hergeleitet; vollständige feldfreie Inzidenzzählung | Kein Ausschluss anderer alter Netze. |
| \(m=21\): Profile \(4+1\), ein einzelner Zusatzstern und sämtliche rein eindimensionalen Konfigurationen fallen. Im alten Netz über \(\mathbb F_3\) fällt bei vier **verschiedenen** Atomen auch \(3+2\) mit gemeinsamer Ebene. | hergeleitet und gerechnet | Rest bei \(d=5\), insbesondere \(3+2\) mit Schnittgerade, und die Fälle mit mindestens drei Zusatzsternen. Keine Konstruktion. |

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main 34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2](https://github.com/Justus42/matmul-rank-n2m/commit/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2). Kein Lean, keine Änderung am Repo.

## 1. Rahmen und Ziel

**Übernommen (Quelle).** [Astra §§1–5, 8.4][astra], [Fable §§4–6][fable]. Es gibt \(T\) unabhängige Atomkoordinaten \(e_t\). Jedes Dreiecksatom hat genau sechs alte Sterne (zwei pro Farbe) und drei reine Seitenterme vom Gewicht \(e_t\). Eine benutzte Gerade durch drei alte Punkte desselben Atoms ist eine seiner Seiten. Alte Sternindizes, Geometrie und die drei festen Farben bleiben erhalten. Jeder nichtreine Term hat drei verschiedene kollineare Punkte in drei verschiedenen Farben, benutzt mindestens einen Zusatzstern und nimmt an einem alten Stern nur Gewichtskoordinaten der Atome an, die diesen Stern enthalten. Neu gegenüber Astra sind Terme mit einem alten und zwei zusätzlichen Sternen oder mit drei Zusatzsternen. Nullgewichte fallen wegen der angenommenen Injektivität von \(\Lambda=\Lambda_w\) aus.

**Übernommen (Quelle).** \(q_v=\dim W_v\) für den Gewichtsraum eines Zusatzsterns, \(d=\sum_v q_v\). Im schlupffreien Modell \(\sigma=h=b=0\) gilt \(m=n-T/2,\ r=5m-T/2,\ d=m-4T\) und der Normalenoperator muss Rang \(2n\) haben. Folglich müssen die \(d+6\) nichtreinen Terme bei \(T=4\) im Quotienten nach den zwölf reinen Termbildern Rang \(2d+12\) liefern. Der Zielkorridor ist \(m=17,\dots,21\) (also \(d=1,\ldots,5\)): \(5r\ge24m+7\) verlangt \(m\ge17\), während \(r/m<54/11\) genau \(m<22\) verlangt.

## 2. Neue Schranke: eindimensionale Zusatzsterne

**Hergeleitet.** Nehme \(q_v=1\) für jeden Zusatzstern an. Gruppiere die nichtreinen Terme nach ihrer projektiven Gewichtsrichtung \(w\). Solch eine Gruppe benutzt genau die Zusatzsterne ihrer Richtung; ihre Anzahl sei \(s\). Jeder benutzte alte Stern liegt in der gemeinsamen alten Punktmenge aller Atome im Träger von \(w\). Sei \(o\) die Größe dieser Menge. Ein Normalenbild der Gruppe hat am Stern eine Form in \(p_v^\perp\) mit Koeffizient in \(Kw\), und die Summe der Formkomponenten über alle Sterne ist null. Da in einer nichtleeren Gruppe wenigstens zwei verschiedene geometrische Punkte vorkommen, hat die Summenabbildung auf dem umgebenden Raum Rang drei. Vor Quotientierung nach den reinen Bildern hat die Gruppe damit höchstens \(2(o+s)-3\) Dimensionen.

**Hergeleitet (Abzug gemeinsamer reiner Richtungen).** Bei \(o=6\) ist die Dreiecksseitenmenge der beteiligten Atome gleich (jede benutzte Gerade mit drei dieser Punkte ist eine Seite). Damit gibt es sechs unabhängige reine Bildrichtungen mit Gewicht \(w\) in dieser Umgebung. Bei \(o=5\) gibt es wenigstens zwei. Für letzteren Fall ist der fehlende Stern in jedem Atom von derselben Farbe, sage A. Ist der gemeinsame A-Punkt eine Ecke, dann sind die zwei Seiten durch ihn voll in den fünf gemeinsamen Punkten und daher Seiten jedes Atoms; er kann also nicht in einem anderen Atom ein Seitenpunkt sein. Ist er überall Seitenpunkt, hat die ihm zugeordnete Seite ein B–C-Paar. Wenn dieses Paar bei allen Atomen gleich ist, liefert diese gemeinsame Seite zwei Bildrichtungen. Andernfalls müssen die zwei möglichen B–C-Paare auf den zwei Geraden durch A disjunkt sein (verschiedene Geraden durch A teilen keinen zweiten Punkt). In jedem Atom sind dann die beiden übrigen B–C-Kreuzpaare Seitenpaare. Für jede dieser beiden Geraden liegt der reine Normalentransport zwischen den beiden gemeinsamen Endpunkten in allen betroffenen reinen Bildern. Die beiden Transporte sind unabhängig (verschiedene Paare), also können zwei Dimensionen abgezogen werden. Die reinen Richtungen gehören auch mit Gewicht \(w\) zum reinen Bild, da man sie mit den \(t\)-Komponenten von \(w\) addieren kann.

**Hergeleitet.** Für \(o\le4\) folgt aus der Rohdimension, für \(o=5\) bzw. \(6\) nach dem Abzug, dass höchstens \(s+2\) unabhängige **Terme** dieser Gewichtsgruppe möglich sind. (Jeder Term liefert zwei unabhängige Normalenbedingungen modulo dem reinen Bild.) Für \(s\ge2\) ist \(s+2\le2s\). Für \(s=1\) gibt es keine Ausnahmeterme; Astras (19)–(22) mit der korrigierten Färbung liefert ebenfalls höchstens zwei Terme in der Gruppe. Summieren ergibt \(n-3T\le2d\), also keinen Gewinn unter \(54/11\). Der Beweis setzt kein Neun-Punkte-Netz und keine Paarorganisation voraus.

## 3. Kleines Überlappungsbudget

**Hergeleitet.** Setze \(U=\sum_{v\in N} W_v\), \(u=\dim U\). Dann hat die Additionsabbildung \(\bigoplus_v W_v\to U\) genau \(d-u\) Kerndimensionen. Jede gemeinsame Nichtnullrichtung zweier Sterne liefert in diesem Kern eine Relation, die genau auf diesem Sternpaar liegt. Relationen auf verschiedenen Paaren sind paarweise unabhängig; drei Sterne mit gemeinsamer Richtung liefern mindestens zwei unabhängige Relationen. Ist also \(d-u\le1\), dann gibt es höchstens ein Paar mit Schnittgerade und keinen Term mit drei Zusatzsternen.

**Hergeleitet.** Für ein solches Paar liegt jede Ausnahme auf derselben geometrischen Geraden; ihre Farbe bestimmt die Farbe des alten Sterns. Für eine gemeinsame Gewichtsgerade \(Kw\) können höchstens zwei alte Sterne der dritten Farbe auf dieser Geraden liegen und das Gewicht tragen (fixiere ein Atom im Träger). Im Normalenbild ist pro beteiligtem Stern am Paar oder alten Ende nur ein Skalar entlang derselben Normalen frei, und ihre Summe ist null. Das gibt höchstens drei Dimensionen. Zusammen mit Astras gewöhnlicher Schranke \(4d\) **modulo dem reinen Bild** ergibt sich \(2d+12\le4d+3\), unmöglich für \(d\le4\). Für \(d\le3\) haben wir damit alle Profile: \(u=1\) fällt nach §2 (alle nichtnullen \(W_v\) eindimensional); \(u\ge2\) hat \(d-u\le1\). Bei \(d=4\) bleiben nur \(u=2\) und die Verteilungen \(2+2\) bzw. \(2+1+1\). Ohne Ausnahmen gilt die alte Schranke, unabhängig von \(u\).

## 4. Breite 20 im treuen Neun-Punkte-Netz

**Hergeleitet (Gewichtspivot).** Der alte Stern \(v\) gehört zu den Atomen \(J_v\). Jeder nichtreine Beitrag an ihm liegt in \(p_v^\perp\otimes(U\cap K^{J_v})\). Setze \(s_0=\sum_{v\in O}\dim(U\cap K^{J_v})\). Die ganze Nichtrein-Umgebung hat vor der Summenbedingung Dimension \(2s_0+2d\). Die Summenabbildung ist auf ihr surjektiv auf \((K^3)^*\otimes U\): Für einen tatsächlichen Term mit Gewicht \(w\) tragen je zwei seiner verschiedenen Punkte den ganzen Summenraum \((K^3)^*\otimes Kw\); die Gewichte spannen \(U\). Auf jeder alten Netzgeraden \(L\) mit reinen Atomen \(I_L\) können außerdem \(2\dim(U\cap K^{I_L})\) reine Richtungen innerhalb dieser Umgebung abgezogen werden. Sie sind über die Geraden unabhängig, weil das ursprüngliche reine Bild injektiv ist. Daher die notwendige Ungleichung
\[
12\le 2s_0-3u-p,\qquad p=2\sum_L\dim(U\cap K^{I_L}).
\]

**Gerechnet.** Im treuen Netz sind die neun Geraden \(A_i,B_j,C_{i+j\pmod3}\). Die 18 möglichen Atome entsprechen den ausgelassenen Tripeln, die keine Netzgerade sind. Der Checker erlaubt alle **5 985 Multimengen** von vier Atomen. Die 36 möglichen Profile einer Gewichtsebene \(U\subset K^4\) werden feldfrei durch die Nullen und Proportionalitätsklassen ihrer vier Koordinatenfunktionen beschrieben. Die Dimension \(U\cap K^I\) ist zwei minus dem Rang der außerhalb \(I\) verbleibenden Koordinatenfunktionen; der Rang ist die Anzahl ihrer verschiedenen Nichtnull-Klassen, bei zwei abgeschnitten. Das schließt jede Realisierung über jedem Körper ein. In den 215 460 Fällen erfüllen nur 144 den Pivotfilter, stets mit \(s_0=9,\ p=0\).

**Hergeleitet (Geometrie ohne Koordinatenspezialisierung).** Bei einem Zusatzstern fester Farbe sind gewöhnliche Terme auf Netzkanten zwischen den beiden anderen Farben. Jede der beiden anderen Farben hat drei alte Punkte. Verschiedene Netzkanten durch den Zusatzstern können keinen ihrer alten Endpunkte teilen, weil durch zwei verschiedene Punkte nur eine Gerade geht; innerhalb eines Terms sind alle Punkte verschieden. Also bilden die Netzkanten eine Teilpaarung zwischen zwei Dreiermengen. Als Obergrenze für den Rang genügt die schwerste vollständige Paarung (maximal sechs Permutationen), mit Gewicht \(2\dim(W_v\cap K^{J_a\cap J_b})\) für ein altes Paar \(a,b\). Beiträge eines Ausnahme-Paars liegen auf einer Linie; ohne Geometrieprüfung ist \(c+\sum_a\dim((W_v\cap W_{v'})\cap K^{J_a})\) eine sichere Obergrenze, \(c=\dim(W_v\cap W_{v'})\), summiert über **alle drei** alten Punkte der verbleibenden Farbe. Für einen Ausnahme-Dreier kommt höchstens zweimal die gemeinsame Dimension hinzu. Verschiedene Farben sind zwingend. Für eine Gewichtsgerade in \(U\) sind alle möglichen Trägermasken die Kerne der Koordinatenklassen und die generische Maske. Im Checker darf dieselbe generische Maske als gemeinsame Gerade benutzt werden; das ist eine Überabschätzung, auch falls in einem konkreten Feld keine solche Gerade existiert.

**Gerechnet.** Beim Profil \(2+2\) ist der kombinierte Rang modulo dem reinen Bild höchstens **17**, bei \(2+1+1\) höchstens **18**, durch Maximum über Farben und mögliche Gewichtsrichtungen der kleinen Sterne nach dem Pivotfilter. Erforderlich sind 20. Damit ist der Kandidat \(m=20,r=98\) in diesem alten Netz ausgeschlossen, ohne \((b,t)\) zu spezialisieren. Dass geometrische Positionen der Zusatzsterne eventuell noch mehr ausschließen, wird gar nicht benötigt.

## 5. Breite 21: abgegrenzter Rest

**Hergeleitet.** Für \(d=5\) ist \(4+1\) ebenfalls unmöglich. Beim Zusatzstern mit \(W=K^4\) darf man für eine Obergrenze die Beiträge atomweise getrennt zählen. Pro Atom gibt es höchstens zwei gewöhnliche Geraden mit unabhängigen Normalen und nur eine erlaubte Nichtseite. Modulo dem reinen Bild bleiben damit höchstens zwei Dimensionen am Zusatzstern und eine alte Transportrichtung: auf einer Seite lässt deren reines Bild nur die Zusatzstern-Komponente stehen; auf der Nichtseite kann eine zusätzliche Transportrichtung bleiben (Fables §5.1). Für die vier Atome ergibt das höchstens 12, für den eindimensionalen Stern höchstens 4, für Ausnahmen am einzigen Paar höchstens 3. Insgesamt \(19<22\). Ein einzelner Stern kann keine Ausnahme bilden; rein eindimensionale Profile sind nach §2 ausgeschlossen.

**Gerechnet.** Für \(3+2\) und gemeinsamen zweidimensionalen Schnitt („Ebene“) über \(\mathbb F_3\) im Neun-Punkte-Netz mit vier verschiedenen Atomen wurde zusätzlich über alle 40 Hyperräume, 130 Ebenen und ihre tatsächlichen Schnitte gerechnet. Nach demselben Pivotfilter ergibt die geometriefreie Paarungsschranke für den Rang modulo dem reinen Bild höchstens **21**, benötigt werden 22. Das betrifft nur diesen Unterfall; dieser Test ist nicht auf größere Körper oder wiederholte Atome extrapoliert.

**Offen.** Für \(m=21\) bleiben insbesondere \(3+2\) mit Schnittgerade (oder allgemeiner über größeren Körpern), \(3+1+1,\ 2+2+1,\ 2+1+1+1\), sofern hinreichende Schnittbeziehungen vorkommen. Für andere alte Netze bleibt schon \(m=20\) offen. Nicht untersucht: alte Atome mit anderer Geometrie (etwa Desargues), andere Farbvervollständigung, Schlupf, oder neue alte reine Mischterme. Kein 103er wird behauptet und keine allgemeine Ranguntergrenze folgt. Der nächste enge Schritt wäre \(m=21\) mit \(2+2+1\) und geometrischem Rangtest (je Paar müssen die Ausnahmegeraden zugleich die gewöhnlichen Paarungen zulassen).

[astra]: https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/openrouter/astra-32m-dichte-netze.md
[fable]: https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/claude/fable-ceva-kerne.md

## Anhang

Je einen Block als Node.js-Datei speichern. Beide berechnen nur notwendige Dimensionsschranken, keine Brent-Zertifikate.

### Feldfreier Test für Breite 20

```js
console.log((()=>{
let profiles=[];
function step(V,k){if(V.length===4){if(k<2)return;let active=V.reduce((s,x,i)=>s|(x?1<<i:0),0),dim=Array.from({length:16},(_,m)=>Math.max(0,2-new Set(V.filter((x,i)=>x&&!(m>>i&1))).size));
  let masks=Array.from({length:k},(_,l)=>V.reduce((s,x,i)=>s|(x&&x!==l+1?1<<i:0),0));masks.push(active);
  profiles.push({V,dim,masks});return;}
 for(let i=0;i<=Math.min(k+1,4);i++)step(V.concat(i),Math.max(k,i));}
step([],0);
const L=Array.from({length:9},(_,i)=>{let a=Math.floor(i/3),c=i%3;return [a,3+(c-a+3)%3,6+c];});
const T=[];
for(let a=0;a<3;a++)for(let b=3;b<6;b++)for(let c=6;c<9;c++){
 let bad=[a,b,c],pure=L.map((v,i)=>[v,i]).filter(([v])=>v.every(i=>!bad.includes(i))).map(x=>x[1]);
 if(pure.length===3)T.push({bad,pure});
}
let perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function audit(){
 let hist={}, pre=0,mx=[0,0],scanned=0,sample=null;
 for(let a=0;a<18;a++)for(let b=a;b<18;b++)for(let c=b;c<18;c++)for(let d=c;d<18;d++){
 let Q=[a,b,c,d].map(i=>T[i]), old=Array.from({length:9},(_,v)=>Q.reduce((s,t,i)=>s|(!t.bad.includes(v)?1<<i:0),0));
 let lines=Array.from({length:9},(_,v)=>Q.reduce((s,t,i)=>s|(t.pure.includes(v)?1<<i:0),0));
 for(let W of profiles){
   scanned++;
   const A=old.reduce((x,v)=>x+W.dim[v],0),p=2*lines.reduce((x,v)=>x+W.dim[v],0),val=2*A-6-p;
   hist[val]=(hist[val]??0)+1;
   if(val<12)continue;pre++;
   const cap=(color,dim)=>{let [a,b]=[0,1,2].filter(x=>x!==color);return 2*Math.max(...perm.map(p=>p.reduce((x,j,i)=>x+dim(old[3*a+i]&old[3*b+j]),0)));};
   let full=[0,1,2].map(c=>cap(c,m=>W.dim[m]));
   let small=[0,1,2].map(c=>W.masks.map(x=>cap(c,m=>Number(!(x&~m)))));
   let e1=(a,b,q)=>{if(a===b)return 0;let k=[0,1,2].filter(j=>!(W.masks[q]&~old[3*(3-a-b)+j])).length;return k?1+k:0;};
   let e2=(a,b)=>{if(a===b)return 0;let k=[0,1,2].reduce((s,j)=>s+W.dim[old[3*(3-a-b)+j]],0);return k?2+k:0;};
   for(let a=0;a<3;a++)for(let b=0;b<3;b++){
      if(a!==b)mx[0]=Math.max(mx[0],full[a]+full[b]+e2(a,b));
      for(let c=0;c<3;c++)for(let q=0;q<W.masks.length;q++)for(let r=0;r<W.masks.length;r++){
       // The last mask is generic: q=r is an upper bound that allows these lines to coincide.
       let n=full[a]+small[b][q]+small[c][r]+e1(a,b,q)+e1(a,c,r)+(q===r?e1(b,c,q):0)+((q===r&&new Set([a,b,c]).size===3)?2:0);
       mx[1]=Math.max(mx[1],n);
      }
   }
   if(!sample)sample={atoms:[a,b,c,d],W:W.V,A,p};
 }
 }
 return {profiles:profiles.length,scanned,hist,pre,mx,sample};
}
return audit();
})());
```

### Test des Schnitt-Ebenen-Unterfalls bei Breite 21 über F₃

```js
console.log((()=>{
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
S[4]=[{dim:Array.from({length:16},(_,i)=>i.toString(2).replaceAll('0','').length)}];
let L=Array.from({length:9},(_,i)=>{let a=Math.floor(i/3),c=i%3;return [a,3+(c-a+3)%3,6+c];});
let T=[];for(let a=0;a<3;a++)for(let b=3;b<6;b++)for(let c=6;c<9;c++){let bad=[a,b,c],pure=L.map((v,i)=>[v,i]).filter(([v])=>v.every(i=>!bad.includes(i))).map(x=>x[1]);if(pure.length===3)T.push({bad,pure});}

let sample=null, samples=[];
function dimSum(X,Y){let ys=new Set(Y.V), c=X.V.filter(z=>ys.has(z));return {c:Math.round(Math.log(c.length)/Math.log(3)),dim:dims(c),V:c};}
let joins=S[3].map(A=>S[2].map(B=>dimSum(A,B)));
let perm=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
function cap(od,D){return [0,1,2].map(c=>{let [a,b]=[0,1,2].filter(x=>x!==c);return 2*Math.max(...perm.map(p=>p.reduce((s,j,i)=>s+D[od[3*a+i]&od[3*b+j]],0)));});}
let mx=0, hist={};
choose(18,4,ids=>{
 
 let Q=ids.map(i=>T[i]), old=Array.from({length:9},(_,v)=>Q.reduce((s,t,i)=>s|(!t.bad.includes(v)?(1<<i):0),0)), linesL=Array.from({length:9},(_,v)=>Q.reduce((s,t,i)=>s|(t.pure.includes(v)?(1<<i):0),0));
 let cap3=S[3].map(X=>cap(old,X.dim)),cap2=S[2].map(X=>cap(old,X.dim));
 for(let [i,H] of S[3].entries())for(let [j,P] of S[2].entries()){
 let J=joins[i][j];if(J.c!==2)continue;
 let crit=2*old.reduce((x,v)=>x+H.dim[v],0)-9-2*linesL.reduce((x,v)=>x+H.dim[v],0);
 if(crit<12)continue;
 for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a!==b){let c=3-a-b,ec=2+[0,1,2].reduce((s,k)=>s+J.dim[old[3*c+k]],0), r=cap3[i][a]+cap2[j][b]+ec;
 if(r>mx)mx=r;
 if(r>=22&&!sample)sample={ids,A:H.I.map(i=>pts[i]),B:P.I.map(i=>pts[i]),size:[3,2],a,b,bound:r,cap:[cap3[i][a],cap2[j][b],ec],crit,old};}
 }
});
return {mx,sample};
})());
```


## Ablage (Begleitchat)

Auftrag direkt im Chat (Fables Suchkriterium, kleinste Fälle T = 4). Programme nicht nachgerechnet, nicht gegengelesen.
