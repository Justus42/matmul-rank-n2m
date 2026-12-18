Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres ⟨3,2,13⟩: Alle 28 Sechs-gegen-fünf-Fälle der Schnittstarts ausgeschlossen

| Start | Geprüfte Sechser-Auswahlen | Außenklassen mit mindestens zwei linken Richtungen (Summe über die Auswahlen) | Erreichter Höchstrang 2 / 3 / 4 (Anzahl Auswahlen) |
|---|---:|---:|---:|
| Koordinatenschnitt \(1,3,4\) | 10 | 1 120 931 | 9 / 1 / 0 |
| Koordinatenschnitt \(10,12,13\) | 9 | 994 487 | 0 / 9 / 0 |
| Schiefer Schnitt | 9 | 993 320 | 5 / 4 / 0 |

**Herleitung und exakte Rechnung.** Die drei aus dem binären 79er gewonnenen Schnittstarts sind auch mit sechs entfernten und fünf neuen Produkten nicht auf 64 verkürzbar. Es fehlen im besten Fall mindestens eine der vier benötigten Ausgaberichtungen. Kein Ausschluss eines beliebigen 64ers und keine Prüfung der zusätzlichen 312 Sechser-Auswahlen der drei HK-Starts. Aus den bekannten Schranken bleibt über \(\mathbb F_2\) weiterhin \(64\le R\le65\).

**Quellen.** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). [Vorgängerbericht, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/moonshots/chatgpt-3213-binaer-struktur.md); [79er-Zertifikat, gepinnt](https://github.com/Justus42/matmul-rank-n2m/blob/5aae696e67f93c87b7262f1f6aafea2048abf045/erkundung/katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json). Zählung mit exakter Elimination, nicht unabhängig gegengelesen. Keine Repo-Änderung.

## Warum der Test vollständig ist

**Herleitung.** Sei \(E=\mathbb F_2^6\otimes\mathbb F_2^{26}\), \(P\) der 65-dimensionale alte Produktspann, \(K\) der 59-dimensionale Spann der behaltenen Produkte und \(M\subseteq P\) der Spann der 39 Brent-Ausgabescheiben. Setze \(N=K+M\) und \(\pi:E\to E/N\). Die 28 Auswahlen haben \(\dim(N/K)=4\). Die Kandidatenliste ist vollständig nach dem Vorgänger: Zwei notwendige Relationen auf höchstens sechs Stellen können bei Mindestgewicht drei durch zwei Relationen vom Gewicht höchstens vier erzeugt werden. Der Vorbereitungscode baut alle Relationen dieser Gewichte aus Paar- und Dreiergleichungen.

**Herleitung.** Ein neuer Produktspann \(W\) muss \(N\) enthalten und hat modulo \(K\) höchstens fünf Dimensionen. Mindestens ein neues Produkt muss außerhalb \(P\) liegen, da der Vorgänger bereits alle Lösungen innerhalb \(P\) ausschließt. Somit ist \(\pi(W)=\{0,t\}\) mit \(t\notin\pi(P)\). Die vier benötigten Richtungen müssen im Kern der Außenprojektion entstehen.

**Herleitung.** Für eine binäre linke Richtung \(a\ne0\) sei \(L_a=a\otimes\mathbb F_2^{26}\). Alle inneren Produkte erzeugen modulo \(K\) den Raum \(D=\sum_a(N\cap L_a+K)/K\). Für eine feste Außenklasse \(t\) wähle, für jede Richtung mit \(t\in\pi(L_a)\), genau einen Vertreter \(g_a\). Alle anderen Vertreter derselben Richtung unterscheiden sich von \(g_a\) um Elemente von \(D\). Die im Inneren erreichbaren Richtungen sind daher exakt
\[
D+\left\langle g_a-g_{a_0}+K:\ t\in\pi(L_a)\right\rangle \subseteq N/K .
\]
Bei höchstens einer linken Richtung bleibt nur \(D\), dessen Rang in allen Fällen höchstens eins ist. Alle anderen Außenklassen kommen in mindestens einem Schnitt \(\pi(L_a)\cap\pi(L_b)\) vor. Der Prüfer enumeriert genau diese Schnitte und filtert die vier Klassen von \(\pi(P)\) heraus. Er darf die Rangrechnung überspringen, sobald \(\dim D+\#\{a:t\in\pi(L_a)\}-1\) den bereits erreichten Rang nicht übersteigt. Damit ist das angegebene Maximum exakt.

## Reproduktion

**Gerechnet.** Zertifikat als `zertifikat.json` neben die beiden Programme legen. Mit `node input.js zertifikat.json > input` die drei Startbasen rekonstruieren und sämtliche Brent-Scheiben prüfen. Danach `g++ -O3 -std=c++20 verifier.cpp -o verifier && ./verifier < input`. Ergebniszeile: Startindex, entfernte Basisindizes (nullbasiert), Zahl der Außenklassen, Innenrang und Höchstrang.

### Vollständige Prüfausgabe

```
0 0,2,5,15,16,55, 110710 0 2
0 0,2,5,33,34,55, 109790 0 2
0 2,5,6,37,38,55, 113963 0 2
0 2,3,5,39,40,55, 109748 1 3
0 2,5,6,21,22,55, 110785 0 2
0 2,5,8,12,55,60, 113673 0 2
0 7,8,12,23,24,60, 112576 0 2
0 8,12,14,43,44,60, 113401 0 2
0 8,9,12,45,46,60, 113596 0 2
0 8,12,14,29,30,60, 112689 0 2
1 9,10,13,27,28,63, 109627 1 3
1 9,12,14,45,46,64, 109534 1 3
1 10,13,14,47,48,63, 112755 1 3
1 10,11,13,49,50,63, 109534 1 3
1 10,12,13,14,63,64, 110688 0 3
1 10,13,14,31,32,63, 109681 1 3
1 10,12,14,47,48,64, 112969 1 3
1 11,12,14,29,30,64, 109831 1 3
1 12,13,14,31,32,64, 109868 1 3
2 4,5,7,21,22,59, 109915 0 2
2 4,5,7,41,42,59, 109579 0 2
2 5,7,8,43,44,59, 111011 0 2
2 5,7,8,25,26,59, 109911 0 2
2 5,7,12,14,59,64, 110702 0 2
2 9,12,14,45,46,64, 109534 1 3
2 10,12,14,47,48,64, 112969 1 3
2 11,12,14,29,30,64, 109831 1 3
2 12,13,14,31,32,64, 109868 1 3
```

### input.js

```js
const assert=(x,s)=>{if(!x)throw Error(s??'assert')};
const bit=i=>1n<<BigInt(i);
const ids=x=>{let a=[];while(x){let y=x&-x;a.push(y.toString(2).length-1);x^=y}return a};
const singleton=x=>x!==0n&&!(x&(x-1n));
const odd=x=>{let z=0;while(x){x&=x-1n;z^=1}return z};
const pack=a=>a.reduce((s,x,i)=>s|((BigInt(x)&1n)<<BigInt(i)),0n);
function gf(vs,track=false){let E=new Map(),dep=[];for(let i=0;i<vs.length;i++){let x=vs[i],c=track?bit(i):0n;while(x){let j=x&-x;if(!E.has(j)){E.set(j,[x,c,i]);break}let [v,w]=E.get(j);x^=v;c^=w}if(!x&&track)dep.push(c)}return {E,dep,rank:E.size};}
function red(x,E){let cs=0n;while(x){let j=x&-x;if(!E.has(j))return null;let [v,w]=E.get(j);x^=v;cs^=w}return cs;}
function norm(x,E){let y=0n;while(x){let j=x&-x;if(!E.has(j)){x^=j;y^=j}else x^=E.get(j)[0]}return y;}
function fixture(D){return D.summanden.map(x=>[pack(x.u.flat()),x.v.map(pack),x.w.map(pack)]);}
const tensorB=(v,m)=>v[0]|(v[1]<<BigInt(m));
function prod(a,b,m){let x=0n;for(let i of ids(a))x^=b<<BigInt(2*m*i);return x;}
function target(i,c,m){return bit((2*i)*2*m+c)^bit((2*i+1)*2*m+m+c);}
function verify(Z,m){let S=Array(3*m).fill(0n);for(let [a,B,C] of Z){let x=prod(a,tensorB(B,m),m);C.forEach((v,i)=>{for(let j of ids(v))S[i*m+j]^=x;});}for(let i=0;i<3;i++)for(let j=0;j<m;j++)assert(S[i*m+j]===target(i,j,m),'Brent '+i+','+j);return 36*m*m;}
function fit(F,m){let E=gf(F.map(([a,B])=>prod(a,tensorB(B,m),m)),true).E;
let Z=Array.from(E.values(),([_v,_w,i])=>[i,F[i][0],F[i][1],Array(3).fill(0n)]);
let by=new Map(Z.map(z=>[z[0],z]));for(let i=0;i<3;i++)for(let j=0;j<m;j++){let v=red(target(i,j,m),E);assert(v!==null,'span');for(let k of ids(v))by.get(k)[3][i]^=bit(j);}
let out=Z.map(x=>x.slice(1));verify(out,m);return out;}
function pc(x){return ids(x).length;}
function cutAxis(Z,m,cut){let keep=Array.from({length:m},(_,i)=>i).filter(i=>!cut.includes(i));function proj(x){return pack(keep.map(j=>(x&bit(j))!==0n));}return fit(Z.map(([a,B])=>[a,B.map(proj)]),keep.length);}
function punch(P,Q,m){let keep=Array.from({length:m},(_,i)=>i).filter(i=>i!==P&&i!==Q);let cv=x=>pack(keep.map(j=>(x&bit(j))!==0n));return [keep,cv]}
function outputRows(Z,m){return Z.map(([a,B,C])=>C.reduce((s,v,i)=>s^(v<<BigInt(i*m)),0n));}
function cutGeneral(Z,m,a,b,eta){
 let [keep,cv]=punch(a,b,m),dim=keep.length,pivot=ids(eta)[0], rest=Array.from({length:dim},(_,i)=>i).filter(i=>i!==pivot);
 let proj=x=>{let v=cv(x);if(v&bit(pivot))v^=eta;return pack(rest.map(j=>(v&bit(j))!==0n));};
 return fit(Z.map(([a,B])=>[a,B.map(proj)]),m-3);
}


const fs=require("node:fs"); const src=fixture(JSON.parse(fs.readFileSync(process.argv[2],"utf8")));
const T=[cutAxis(src,16,[1,3,4]),cutAxis(src,16,[10,12,13]),cutGeneral(src,16,14,15,515n)];
function sets6(Z){
 let V=outputRows(Z,13),pairs=new Map(),W=new Set();
 for(let i=0;i<65;i++)for(let j=i+1;j<65;j++){let v=V[i]^V[j];if(!pairs.has(v))pairs.set(v,[]);pairs.get(v).push(bit(i)|bit(j));}
 for(let [v,L] of pairs){for(let i=0;i<65;i++)if(V[i]===v)for(let a of L) if(!(a&bit(i)))W.add(a|bit(i));for(let i=0;i<L.length;i++)for(let j=i+1;j<L.length;j++)W.add(L[i]^L[j]);}
 let A=[...W],S=new Set();for(let i=0;i<A.length;i++)for(let j=i+1;j<A.length;j++)if(pc(A[i]|A[j])===6)S.add(A[i]|A[j]);return [...S];
}

const l=[];const emit=v=>[0n,64n,128n].map(j=>BigInt.asUintN(64,v>>j)).join(' ');
for(let [i,Z] of T.entries()){assert(Z.length===65);verify(Z,13);let orig=Z.map(([a,B])=>prod(a,tensorB(B,13),13));let S=sets6(Z);assert(S.length===[10,9,9][i]);l.push(S.length,...orig.map(emit),...S.map(emit));}process.stdout.write(l.join('\n')+'\n');
```

### verifier.cpp

```cpp
#include <bits/stdc++.h>
using namespace std;
using U=uint64_t;
struct B { array<U,3> a{}; bool operator==(const B&)const=default; explicit operator bool()const{return a[0]||a[1]||a[2];}
 B& operator^=(B y){for(int i=0;i<3;i++)a[i]^=y.a[i];return *this;} 
 friend B operator^(B x,B y){return x^=y;}
 int top()const{for(int j=2;j>=0;j--)if(a[j])return 64*j+63-__builtin_clzll(a[j]);return -1;}
 bool at(int i)const{return a[i/64]>>(i%64)&1;}
};
struct hashB {size_t operator()(B b)const{ U x=b.a[0]+0x9e3779b97f4a7c15ull,y=b.a[1]+0x517cc1b727220a95ull,z=b.a[2]+0x94d049bb133111ebull; x^=y+0x9e3779b97f4a7c15ull+(x<<6)+(x>>2);return x^(z+(x<<6)+(x>>2));}};
B unit(int i){B x;x.a[i/64]=1ull<<(i%64);return x;}
B read(){B x;for(auto&v:x.a)cin>>v;return x;}
struct E { array<B,156> p{}; array<U,156> c{}; int rank=0;
 bool push(B x,U w=0){for(int j;(j=x.top())>=0;){if(!p[j]){p[j]=x;c[j]=w;rank++;return true;}x^=p[j];w^=c[j];}return false;}
 B norm(B x)const{B out;for(int j;(j=x.top())>=0;){if(!p[j]){auto z=unit(j);x^=z;out^=z;}else x^=p[j];}return out;}
};
B product(int a,U b){B x;for(int i=0;i<6;i++)if((a>>i)&1)for(int j=0;j<26;j++)if((b>>j)&1)x^=unit(26*i+j);return x;}
int main(){for(int g=0;g<3;g++){
 int n;cin>>n;vector<B>P(65);for(auto&x:P)x=read();for(int k=0;k<n;k++){B sel=read(); E K;for(int i=0;i<65;i++)if(!sel.at(i))K.push(P[i]);E N=K;for(int i=0;i<3;i++)for(int j=0;j<13;j++)N.push(unit(26*2*i+j)^unit(26*(2*i+1)+13+j));assert(K.rank==59&&N.rank==63);
 E O;for(B x:P)O.push(N.norm(x));assert(O.rank==2);
 E C; vector<E> F(64);array<array<B,26>,64>A{};
 for(int a=1;a<64;a++)for(int j=0;j<26;j++){B x=A[a][j]=N.norm(product(a,1ull<<j));U w=1ull<<j;
   for(int p;(p=x.top())>=0;){if(!F[a].p[p])break;x^=F[a].p[p];w^=F[a].c[p];}
   if(x) F[a].push(x,w); else C.push(K.norm(product(a,w)));
 }
 assert(C.rank<4);
 unordered_map<B,U,hashB> W;W.reserve(220000);
 for(int a=1;a<64;a++)for(int b=a+1;b<64;b++){E D=F[a],I;
    for(B x:A[b]){U w=0;for(int j;(j=x.top())>=0;){if(!D.p[j])break;x^=D.p[j];w^=D.c[j];}if(x)D.push(x,w);else if(w)I.push(N.norm(product(a,w)));}
    if(!I.rank)continue; vector<B>S(1);
    for(B v:I.p)if(v){size_t n=S.size();for(size_t j=0;j<n;j++)S.push_back(v^S[j]);}
    U tags=(1ull<<a)|(1ull<<b);
    for(B t:S)if(O.norm(t))W[t]|=tags;
 }
 int best=C.rank; for(auto [t0,tags]:W){if(__builtin_popcountll(tags)-1+C.rank<=best)continue;E R=C;B first;bool got=0;
   while(tags){int a=__builtin_ctzll(tags);tags&=tags-1;U w=0;B t=t0;
     for(int j;(j=t.top())>=0;){assert(F[a].p[j]);t^=F[a].p[j];w^=F[a].c[j];}
     B v=K.norm(product(a,w));if(got)R.push(v^first);else first=v,got=1;}
   best=max(best,R.rank);assert(best<=4);}
 cout<<g<<" ";for(int j=0;j<65;j++)if(sel.at(j))cout<<j<<",";cout<<" "<<W.size()<<" "<<C.rank<<" "<<best<<endl;
}}}
```

## Nachrechnung (Begleitchat)

**gerechnet.** `input.js` und `verifier.cpp` liefen am 18.12. unverändert gegen das 79er-Zertifikat bei Commit 5aae696 in etwa einer Sekunde. Die 28 Ausgabezeilen sind zeichengleich mit der Prüfausgabe des Berichts, der Höchstrang bleibt überall unter 4. Die Herleitung der Vollständigkeit ist nicht gegengelesen.
