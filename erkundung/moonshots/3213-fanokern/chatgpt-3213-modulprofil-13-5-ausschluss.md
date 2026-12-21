Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres ⟨3,2,13⟩: Ausschluss des ganzen Modulprofils 13.5

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der H-Raum und die zusätzliche Richtung von J besitzen in der hier benötigten gekoppelten Form eine binäre Basis. | hergeleitet | Binäre Originalfaktoren, d=0 mit den fehlerfreien FE-Identitäten; injektive quadratische H-Auswertung und S=HP₂ |
| Der augmentierte Syzygienrang ist in beiden möglichen H-Aufteilungen höchstens 12. | exakt nachgerechnet | n=4, Fano-Punktkerne summieren direkt zu einer Dimension ≥3 |
| **Profil 13.5 ist leer**: Es bräuchte Rang 15. | hergeleitet aus übernommenen Eingängen und exaktem Lauf | Alle drei Blockformen; keine Paar- oder Defektannahme im Ausschluss |
| Andere Profile bleiben offen. | Abgrenzung | Keine Behauptung, dass der binäre Rang 65 sei |

## 1. Übernommene Eingänge

- `erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md`, §§1–2: 13.5 hat \((v,g,d,e,h_*,n,s)=(4,1,0,0,3,4,0)\), also \((\ell,h,k)=(11,9,40)\), Modulgleichheit \(k=51-\ell\).
- `erkundung/moonshots/3213-fanokern/chatgpt-3213-ausnahmegerade-hankel.md`, §1: Bei Modulgleichheit ist \(C=K''\) unter den linken Multiplikatoren stabil. Hier \(\dim C=40\).
- `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, §§1–2 (längenunabhängiger Frobenius- und d=0-Schritt), sowie `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §0, (1)–(3): \(S=JP_1\) hat Dimension 24; die formale quadratische H-Auswertung ist injektiv und \(HP_2=S\). Die lineare Auswertung ist ebenfalls injektiv. \(J\) ist der 13-dimensionale Bildraum von \(q\), \(\pi(q(y))=p(y)\), und \(\Theta(j)=\sum b_i j_i\) ist injektiv auf den 15-dimensionalen J-Syzygien, mit Bild auf \(\Omega\). Hier und unten bedeutet \(\Omega\) Rang-zwei-Stellen, \(Y\) das Komplement.
- `erkundung/char2-allgemein/chatgpt-m19-f2.md`, §§1–3, mit den dort genannten Quellen: \(\mathbb F^\Omega\subset C\), \(S\cap\{f\in K':b_0f\in C\}=0\) bei \(d=0\). Für eine J-Syzygie \(\sum a_i j_i=0\) gilt \(\sum(a_i\pi(j_i)+b_i j_i)=0\) und \(\sum b_i\pi(j_i)=0\). Für \(h\in H\) gilt \(\pi(a_i h)=a_i\pi(h)+(b_i-a_ib_0)h\) und auf \(\Omega\) \(\pi(h)=b_0h\). Die beiden Fehleridentitäten werden auch auf \(Y\) benutzt, soweit dort \(b_i=b_0a_i\). Die Quellen im m=19-Bericht sind insbesondere `erkundung/steigung-150-31/lean/paket-11/bericht-11.md` und `erkundung/steigung-150-31/uebergabe-chatgpt.md` §4.3.

Aus diesen Eingängen folgt \(S\cap\mathbb F^\Omega=0\), \(15\le|\Omega|\le16\) und \(J=HP_1\oplus\mathbb F\tau\) für eine Ergänzungsrichtung \(\tau\). \(\mathbb F\) bezeichnet den generischen Rahmenkörper.

## 2. Binärer Abstieg beider gekoppelten Räume

**Hergeleitet.** Bezeichne den ursprünglichen linken Faktor an einer Stelle t als binäre Abbildung \(L_t:\mathbb F_2^2\to A_0=\mathbb F_2^3\). Für die rechte Abbildung \(R_t:\mathbb F_2^2\to Y_0^*\) vertauschen wir die beiden ursprünglichen inneren Richtungen. In Charakteristik zwei ist dies die übliche Identifikation durch die alternierende \(2\times2\)-Matrix: Für einen inneren Wechsel \(D\) gilt \(DJ_2D^{\mathsf T}=\det(D)J_2\). Nach Rückkehr zur ursprünglichen äußeren Basis lassen sich daher für eine generische innere Basis \(v,w\) die linken Auswertungen als \(a=L_t(v)/\lambda_t,\ b=L_t(w)/\lambda_t\), und \(q_t(y),p_t(y)\) als \(\nu_t R_t(v)(y),\nu_t R_t(w)(y)\) schreiben, mit gemeinsamen Nichtnullfaktoren \(\lambda_t,\nu_t\) pro Stelle. Die Komponente \(a_0=1\) gilt in der normierten äußeren Basis; die Formeln mit allen drei Komponenten bleiben homogen bei der Rückkehr zur ursprünglichen Basis.

**Hergeleitet (binäres H).** Bilde über F₂ den linearen Raum \(\mathscr M\) von Abbildungen \(B:Y_0^*\to A_0\) mit folgenden Bedingungen. An \(\Omega\) ist \(BR_t(x)=\eta_t(B)L_t(x)\) für alle \(x\), mit einem gemeinsamen Skalar für die beiden inneren Richtungen. Auf \(Y\) schreibe \(L_t(x)=P_t\ell_t(x)\) mit binärem Fano-Punkt \(P_t\); dort ist \(BR_t(x)=P_t\rho_t(B)(x)\) für eine Linearform \(\rho_t(B)\).

Über \(\mathbb F\) entspricht dies genau \(H\). Die drei Zeilen von \(B\) sind räumliche Vektoren \(y_i\) mit \(q(y_i)=a_i h\). Aus den übernommenen p-Identitäten folgt auf \(\Omega\) die gleiche Proportionalität für beide inneren Richtungen. Auf \(Y\) ergibt sich für beide Richtungen wenigstens das gemeinsame Bild \(P_t\), da \(b=b_0a\). Umgekehrt definieren die Proportionalitäten \(q(y_i)=a_i h\) stellenweise; in der normierten äußeren Basis ist \(h=q(y_0)\), und alle \(a_i h\) liegen in \(J\). Injektivität von \(q\) macht die Darstellung eindeutig. Also ist \(\mathscr M\otimes\mathbb F\simeq H\). Fixiere eine binäre Basis \(B_\nu\), deren H-Vektoren \(h_\nu\) erfüllen
\[
 h_\nu(t)=
 \begin{cases}
  \nu_t\lambda_t\eta_t(B_\nu) & t\in\Omega,\\
  \nu_t\lambda_t\,\rho_t(B_\nu)(v)/\ell_t(v)&t\in Y.
 \end{cases}
\]

**Hergeleitet (binäre Ergänzung).** Baue einen zweiten linearen Raum über F₂ mit Unbekannten \(y\in Y_0\) und vier skalaren Vektorquadriken \(Q_\nu(X)\in A_0\otimes P_2^{\rm formal}\). Seine Bedingungen sind ausdrücklich Polynomidentitäten:
\[
\begin{aligned}
 \sum_\nu\eta_t(B_\nu)Q_\nu(L_t(X))&=L_t(X)\,R_t(X)(y) &&(t\in\Omega),\\
 \sum_\nu\rho_t(B_\nu)(X)Q_\nu(P_t)&=P_t\,R_t(X)(y) &&(t\in Y).
\end{aligned}
\tag{1}
\]
Über \(\mathbb F\) ist dieser Raum isomorph zu \(J\), durch \((y,Q)\mapsto \tau=q(y)\). Details:

1. Für \(\tau\in J\) geben \(a_i\tau\in S\) eindeutige H-wertige Quadriken \(Q_i\), d. h. die Komponenten von \(\sum h_\nu Q_\nu\).
2. Hebe \(Q_i(a)=a_i\tau\) zu einer J-Syzygie, indem ein Koeffizient von \(X_jX_k h_\nu\), \(j\le k\), im \(j\)-ten Block durch \(a_k h_\nu\) repräsentiert wird. An \(\Omega\) gibt die Gleichung selbst den Koeffizienten von \(s^2\) auf \(sa+tb\). Die beiden fehlerfreien Identitäten geben den Koeffizienten von \(st\) als \(a\pi(\tau)+b\tau\) und den von \(t^2\) als \(b\pi(\tau)\), weil \(\pi(a_k h_\nu)=b_k h_\nu\) dort gilt. Nach Einsetzen der gemeinsamen Skalare ist das die erste Identität von (1).
3. An \(Y\) gibt die Ausgangsgleichung nach Kürzen von \(\nu_t\ell_t(v)/\lambda_t\) die zweite Identität bei \(v\). In der ersten Fehleridentität fällt \(\sum b_j j_j=b_0\sum a_j j_j=0\) weg. Weil \(\pi(a_k h_\nu)=a_k\pi(h_\nu)\) gilt, liefert \(\sum a_j\pi(j_j)=0\) dieselbe Gleichung mit \(\rho_t(B_\nu)(w)\) und \(R_t(w)\), nach Kürzen desselben Faktors. Da \(v,w\) eine Basis sind, gilt die lineare Identität für alle \(X\).
4. Umgekehrt liefert (1) bei \(v\) genau \(a_i q(y)=\sum h_\nu Q_{\nu,i}(a)\); für gegebenes \(y\) sind die Quadriken wegen injektiver Auswertung eindeutig. Die Dimensionsaussage folgt.

Der Teilraum der Eichungen \(Q_\nu(X)=X\ell_\nu(X)\) entspricht dem 12-dimensionalen \(HP_1\); er ist über F₂ definiert, da die räumlichen Vektoren die entsprechenden Zeilenkombinationen der \(B_\nu\) sind. Der Quotient des **linearen** Raums (1) nach den Eichungen hat also schon über F₂ Dimension eins. Wähle einen binären Vertreter außerhalb der Eichungen. So wird **nicht** ein beliebiger generischer Vertreter spezialisiert, und es geht keine offene Nichtnullbedingung verloren. Die gemischten Koeffizienten der drei Kreuzsyzygien sind für jede solche Ergänzung unabhängig, wie in `chatgpt-m19-f2.md` §2: Eine Relation der drei Kreuzsyzygien erzwingt \(\tau\in HP_1\) durch Teilbarkeit und Frobenius-Injektivität. Der Neun-Monom-Quadratteil der kubischen Auswertung ist injektiv, sodass der gemischte Koeffizient auf dem dreidimensionalen Syzygienraum injektiv ist.

## 3. Fano-Split und augmentierter Test

**Hergeleitet.** Der Kern \(H_P^0\) der H-Auswertung auf der Rang-eins-Faser am Punkt \(P\) ist binär: In der B-Darstellung bedeutet er, alle zugehörigen \(\rho_t(B)\) zu annullieren. Die sieben Kerne summieren direkt: Eine Punktsumme null wäre der Wertetupel einer H-wertigen Quadrik (skalare Fano-Quadrikauswertung = Paritätsraum). Diese Quadrik verschwände auf \(Y\), im Widerspruch zur Injektivität von \(S|_Y\), sofern nicht alle Werte null sind. Das direkte Punktbild hat Dimension 24 oder 25: Es enthält \(S|_Y\) der Dimension 24 und liegt in \(C|_Y\) der Dimension höchstens 25. Für den zweiten Einschluss projiziert man über die Multiplikatoren auf jeden Punktblock und benutzt Modulinvarianz. Also hat \(\bigoplus_P H_P^0\) Dimension 4 oder 3. Wähle die binäre H-Basis angepasst an die Punktkerne und ein eventuelles eindimensionales Komplement.

**Hergeleitet.** Für eine Basiskoordinate aus \(H_P^0\) ist die zugehörige Vektorquadrik \(Q_\nu\) an den anderen sechs Fano-Punkten parallel zum jeweiligen Punkt. Für eine Komplementkoordinate ist sie an allen sieben parallel. Das folgt durch Auswertung von \(Q_i(a)=a_i\tau\) am Punktblock modulo dessen Kern. Pro Koordinate eichen wir die drei Monome durch den Faktor \(X_0\) in \(Q_{\nu,0}\) auf null. Das ist bijektiv im Quotienten nach \(X\ell_\nu\).

**Hergeleitet.** Für jede binäre Gerade mit Basis \(a,b\), Normale \(N=a\times b\), und jede binäre Stellenzeile \(\eta\in H^*\), setze \(Q^\eta=\sum\eta_\nu Q_\nu\). Auf der Geraden muss \(Q^\eta(x)=x\ell(x)\) polynomial gelten. Zulässig genau dann, wenn \(Q^\eta(a)=a\ell(a)\), \(Q^\eta(b)=b\ell(b)\) und der gemischte Koeffizient \(a\ell(b)+b\ell(a)\) ist. Die zugehörige augmentierte Zeile ist
\[
 \big(N\otimes\eta;\ b\,\ell(a)+\operatorname{bil}(Q^\eta)(b,a)\big).
\]
Hier ist die Liftschreibweise \(\operatorname{bil}(X_jX_k)(b,a)=b_j a_k\) für \(j\le k\). Die Formel ist die \(\Theta\)-Auswertung der 12 Koszul-Syzygien plus drei \(\tau\)-Lifts. Auf der Geraden ist der zweite Teil alternierend (auf der Diagonalen null), daher ändern der generische innere Basiswechsel und die Normierung die ganze Zeile nur um einen gemeinsamen Nichtnullfaktor. Die binären Zeilen des Prüfers enthalten somit bis auf Skalare **alle** tatsächlichen augmentierten Zeilen; der benötigte Rang ist 15.

**Nachgerechnet.** Vollständige Enumeration modulo GL₃ der Stützpunktdimensionen und über sämtliche binäre Quadriken in der Eichung, alle sieben Geraden und alle 15 Nichtnullzeilen. Der gemischte Koeffizient ist \(\sum_{P\ne0}P\times Q_\nu(P)\), da die neun Quadratmonome gerade Auswertungssumme haben und allein \(X_0X_1X_2\) ungerade Summe hat.

| Direkte Punktkernsumme | Dimensionsmuster bis GL₃ | Quadriktupel mit gemischtem Rang 3 | Histogramm der augmentierten Ränge 9, 10, 11, 12 | Maximum |
|---:|---:|---:|---|---:|
| 4 | 7 | 10.752 | 334, 2.256, 4.292, 3.870 | 12 |
| 3 plus Komplement 1 | 4 | 672 | 22, 114, 200, 336 | 12 |

**Hergeleitet.** \(12<15\) schließt Profil 13.5 aus. Es wurde nirgends angenommen, dass der Kandidat aus 24 reinen Paaren besteht. Die Profile 13.3 und 13.7 mit \(d=1\) sind nicht erfasst. Der neue Abstieg und seine Voraussetzungen sollten unabhängig gegengelesen werden.

## Anhang: Prüfer

Als `pruefer.js` speichern und mit `node pruefer.js` starten. Die Assert-Zeile prüft die beiden Fallzahlen und Rangmaxima.

```js
const pts=[1,2,3,4,5,6,7],pc=x=>{let s=0;for(;x;x&=x-1)s++;return s}
const mons=[[0,0],[1,1],[2,2],[0,1],[0,2],[1,2]], free=[];for(let i=0;i<3;i++)for(let j=0;j<6;j++)if(i!==0||![0,3,4].includes(j))free.push([i,j])
const L=pts.map(n=>pts.filter(p=>!(pc(n&p)%2)).slice(0,2));
function cross(a,b){return (((a>>1&1)*(b>>2&1))^((a>>2&1)*(b>>1&1)))|((((a>>2&1)*(b&1))^((a&1)*(b>>2&1)))<<1)|((((a&1)*(b>>1&1))^((a>>1&1)*(b&1)))<<2);}
function add(b,x){while(x){let j=31-Math.clz32(x);if(b[j])x^=b[j];else{b[j]=x;return 1}}return 0}
function rank(xs){let b=[],r=0;for(let x of xs)r+=add(b,x);return r}
const ev=(k,a,b)=>{let r=0;for(let j=0;j<15;j++)if(k>>j&1){let [i,t]=free[j],[s,l]=mons[t];if((a>>s&1)&&(b>>l&1))r^=1<<i}return r}
const mixed=new Uint8Array(32768), W=Array.from({length:7},()=>[]),tab=Array.from({length:7},()=>new Int8Array(32768).fill(-1));
for(let k=0;k<32768;k++){
 let par=pts.map(p=>cross(p,ev(k,p,p)));
 mixed[k]=par.reduce((a,b)=>a^b,0);
 for(let i=0;i<7;i++){
  if(par.every((x,j)=>j===i||x===0))W[i].push(k);
  let [a,b]=L[i],aa=ev(k,a,a),bb=ev(k,b,b);
  if((aa===0||aa===a)&&(bb===0||bb===b)&&(ev(k,a,b)^ev(k,b,a))===((bb?a:0)^(aa?b:0)))
     tab[i][k]=(aa?b:0)^ev(k,b,a);
 }
}
const gl=[];for(let a of pts)for(let b of pts)for(let c of pts)if(rank([a,b,c])===3)gl.push(pts.map(x=>((x&1?a:0)^(x&2?b:0)^(x&4?c:0))-1));
function placements(n){let out=[];function go(s,k){if(s.length===7){if(k)return;let a=s.join("");if(!gl.some(g=>g.map(i=>s[i]).join("")<a))out.push([...s]);return}for(let j=0;j<=k;j++)go([...s,j],k-j)}go([],n);return out}
function scan(n,extra=0){let Wall=W[0].filter(q=>W.every(w=>w.includes(q)));let ps=placements(n-extra), counts={},max=0,sample=null,num=0;
 for(let d of ps){let w=d.flatMap((v,i)=>Array(v).fill(W[i])).concat(Array(extra).fill(Wall));
  function go(Q){if(Q.length<n){for(let k of w[Q.length])go([...Q,k]);return}
   if(rank(Q.map(k=>mixed[k]))!==3)return;
   num++;
   let sums=[0];for(let q of Q)sums.push(...sums.map(z=>z^q));
   let B=[],r=0,lineCounts=[];
   for(let i=0;i<7;i++){let count=0;for(let e=1;e<(1<<n);e++){let h=tab[i][sums[e]];if(h<0)continue;count++;
    let normal=i+1,row=h<<3*n;for(let t=0;t<n;t++)if(e>>t&1)row^=normal<<(3*t);
    r+=add(B,row);}
   lineCounts.push(count)}
   counts[r]=(counts[r]??0)+1;
   if(r>max){max=r;sample={d,Q,r,lineCounts}}
  }
  go([]);
 }
 return {n,extra,placements:ps.length,num,counts,max,sample}
}
const result={pencilDims:W.map(a=>a.length),m13:scan(4),m13complement:scan(4,1)}; if(result.m13.max!==12||result.m13complement.max!==12||result.m13.num!==10752||result.m13complement.num!==672)throw Error('unexpected'); console.log(JSON.stringify(result,null,2));
```

