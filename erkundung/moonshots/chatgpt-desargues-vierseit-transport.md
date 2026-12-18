Außerhalb der Stufen, ungeprüft, kein Status.

# Desargues-Tetraeder: Der 42er-Deckel und ein echter Ausnahmetransport

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Im vollen Tetraeder gibt es **keine gewöhnliche Nichtseite**. | hergeleitet | keiner unter der Paarfarbregel |
| Solange jeder benutzte Term auf einer Standardgeraden liegt, gilt **\(\operatorname{rk}\Lambda_w\le8T+2d\)**; auch mehrere Zusatzsterne ändern daran nichts. | hergeleitet über die affine Relation der fünf Punkte | Gegenlesung; nicht auf abweichende Termgeraden extrapolieren |
| Beim schlupffreien Ziel \(T=4,d=5\) sind damit **mindestens zwei Terme auf Nichtstandardgeraden** nötig. | hergeleitet | noch kein globaler Vier-Atom-Kern |
| Zwei Ausnahmeterme auf der Diagonalen \(p_{12}p_{34}\) erzeugen tatsächlich einen neuen alten Transport. In F₅: Reinform-Rang \(8\), Rang mit Transport \(9\). | hergeleitet; exakt gerechnet | Vier solche unabhängigen Richtungen gemeinsam in das Budget bringen |
| Drei statt vier Seiten schaffen eine gewöhnliche Nichtseite, reichen auf Standardgeraden alleine aber immer noch nicht. | hergeleitet | Dreiecksvariante mit echten abweichenden Termgeraden koppeln |

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Anlass [#1642](https://github.com/Justus42/matmul-rank-n2m/pull/1642) und Claudes Vierseit-Einwand. Lesestand [39d96e15ea7a7a168db5e432d7465f86b7b0208b](https://github.com/Justus42/matmul-rank-n2m/commit/39d96e15ea7a7a168db5e432d7465f86b7b0208b). Kein Lean, keine Repo-Änderung.

## 1. Paarfarben und fehlende Nichtseite

**Übernommen (Quelle).** [Fable §§3–6][fable]: Eine Paarfarbe ist ein Paar verschiedener Parameterpunkte; an einem Term mit drei Parameterpunkten sind die Farben die drei Zweiermengen. Wähle fünf affine Punkte \(v_1,\ldots,v_5\) im Dreiraum, keine vier koplanar, und fünf verschiedene Parameterpunkte. Der kanonische Stern der Paarfarbe \(ij\) ist \(p_{ij}=[v_j-v_i]\). Die Standardgerade \(L_{ijk}\) geht durch \(p_{ij},p_{ik},p_{jk}\). Das Atom zum Viererset \(S\) hat als alte Sterne die sechs Paare in \(S\), als reine Terme die vier Dreier in \(S\). Die Normalenabbildung ist die aus [Astra §§1–3][astra]; im schlupffreien Modell ist ihr nötiger Rang \(2n\).

**Hergeleitet.** Zwei alte Paare im selben Term müssen einen Index gemeinsam haben, damit sie zu drei Paaren eines Dreiers ergänzt werden können. Ihre Gerade ist damit eine der vier reinen Seiten. Zwei disjunkte Paare sind unvereinbar. Folglich gibt es in diesem Tetraeder **keine gewöhnliche Nichtseite**. Ein nichtkanonisch platzierter Zusatzstern der Farbe \(ij\) kann sogar auf höchstens einer gewöhnlichen Standardgeraden liegen, da alle Standardgeraden seiner Farbe durch \(p_{ij}\) gehen. Das ist eine Inzidenzaussage, kein Schluss aus einer missverständlich übertragenen Dreiecksschranke.

## 2. Warum 42 im Standardgeraden-Modell tatsächlich gilt

**Hergeleitet.** Es gibt eine affine Relation \(\sum_i\alpha_i v_i=0,\ \sum_i\alpha_i=0\) mit allen \(\alpha_i\ne0\). Potenziale auf den fünf Punkten beschreiben Linearformen auf den Differenzen: \((f_i)\) mit \(\sum_i\alpha_i f_i=0\), modulo additive Konstante. Schreibe formal \(\theta_i=\varepsilon_i/\alpha_i\) mit der i-ten Koordinatenform \(\varepsilon_i\); Differenzen \(\theta_i-\theta_j\) liegen in diesem Potenzialraum. Für die Standardgerade \(L_{ijk}\) kann man als Normale \(\theta_a-\theta_b\) nehmen, wobei \(\{a,b\}\) das Komplement von \(\{i,j,k\}\) ist. Die Normale verschwindet genau auf den Differenzen zwischen den drei Punkten des Dreiers.

**Hergeleitet.** Pro Atom \(S=\{i,j,k,l\}\) sei \(x\) der fehlende Index. Nachdem man die Zusatzsternkomponenten des Bildes auf null gesetzt hat, darf man zunächst die Komponenten der gleichfarbigen Sternkopien zusammenlegen. Wenn nur auf Standardgeraden gerechnet wird, liegt die einzelne Atomkomponente damit im Bild des Master-Systems aller zehn Standarddreier auf den zehn Paaren. Es verbleibt ein Vektor auf den alten Paaren in \(S\). Ich zeige, dass dieser Vektor im reinen Vier-Seiten-Bild liegt. Das Argument unterscheidet nicht, ob eine gelöschte Zusatzsternkopie geometrisch kanonisch liegt.

**Hergeleitet.** Die vier Master-Dreier innerhalb von \(S\) sind die reinen Seiten; sie haben keine Komponente an den äußeren Paaren \(xi,xj,xk,xl\). Jeder der sechs äußeren Dreier \(xij\) hat zwei äußere Paarstufen und eine alte Paarstufe \(ij\). Die zwei Koeffizienten an den äußeren Paarstufen sind frei und bestimmen den alten Koeffizienten als ihr negatives Summenglied. Am festen äußeren Paar \(xi\) sind die drei Normalen \(\theta_k-\theta_l,\theta_l-\theta_j,\theta_j-\theta_k\); je zwei sind unabhängig (sonst lägen vier affine Punkte in derselben Ebene). Ihre einzige Relation ist die zyklische Summe. Damit besteht der Kern der Projektion auf alle äußeren Komponenten aus den vier getrennten Zyklen, zusammen mit den reinen Seiten.

**Hergeleitet.** Jeder solche Zyklus transportiert auf den alten Paaren nur einen reinen Vektor. Für \(xi\) buche auf \(ij,ik,il\) die drei negativen Normalen. Setze \(a_s=\theta_s-\theta_x\); dann ist etwa \(\theta_k-\theta_l=a_k-a_l\). Der Anteil \(a_k\) wird zwischen \(ij\) und \(il\) entgegengesetzt gebucht, genau ein reiner Transport auf der Seite \(ijl\). Für \(a_l,a_j\) gilt dasselbe auf den beiden anderen Seiten durch \(i\). Somit liefert jeder Zyklus nur reine Normalentransporte. Die reine Vier-Seiten-Abbildung hat Rang acht: An jedem alten Paar treffen zwei verschiedene Seitennormalen ein, die unabhängig sind. Also ist ihr Kern null.

**Hergeleitet.** Die Projektion des Gesamtbildes \(\Lambda_w\) auf die Zusatzsterne hat Rang höchstens \(2d\); am Stern \(v\) sind die Zielkoeffizienten in \(p_v^\perp\otimes W_v\). Ihr Kern hat nach der Master-Rechnung höchstens \(8T\) Dimensionen. Das beweist \(8T+2d\), also 42 statt 46 im Ziel. Lässt man \(B\) Terme auf Nichtstandardgeraden zu, kommt höchstens \(2B\) hinzu. Schlupffrei gilt \(2n=9T+2d\), also \(2B\ge T\). Bei \(T=4\) sind **mindestens zwei** solche Terme nötig. Ein Term auf einer Nichtstandardgeraden hat wenigstens zwei nichtkanonisch platzierte Sternpunkte: Zwei kanonische Punkte seiner Paarfarben würden bereits die Standardgerade des Dreiers fixieren.

## 3. Ein Ausnahmetransport ist tatsächlich möglich

**Hergeleitet.** Im alten Atom 1234 wähle die inkompatiblen alten Enden \(12,34\) und ihre geometrische Diagonale \(L\). Platziere drei Zusatzsterne der Farben \(13,23,14\) auf \(L\), alle verschieden und verschieden von den alten Enden. Die Farbdreier mit Alt/Neu sind
\[
  (12_{\mathrm{alt}},13_{\mathrm{neu}},23_{\mathrm{neu}}),\qquad
  (13_{\mathrm{neu}},34_{\mathrm{alt}},14_{\mathrm{neu}}).
\]
Beide Terme dürfen Gewicht \(e_{1234}\) haben. Buche entlang derselben Normalen \(+\lambda,-\lambda\) an \(12,13'\) und \(+\lambda,-\lambda\) an \(13',34\), mit null an den beiden anderen Zusatzsternen. Die Zusatzkomponenten löschen sich, der alte Transport vom Paar 12 zum disjunkten Paar 34 bleibt. Er ist nicht rein: An jedem alten Stern sind die zwei reinen Seitennormalen unabhängig. Soll eine Kombination reiner Bilder nur an den Paaren 12 und 34 liegen, müsste jede Seite höchstens an einem ihrer drei Enden beitragen; ihr Summenzwang erzwingt null.

**Gerechnet.** Über \(\mathbb F_5\) mit \(v_i=0,e_1,e_2,e_3,(1,1,1)\) sind \(p_{12}=(1,0,0)\), \(p_{34}=(0,-1,1)\). Wähle für \(13',23',14'\) die Punkte \(p_{12}+j p_{34}\) für \(j=1,2,3\). Die Normale kann als \((0,1,1)\) gewählt werden. Gauß ergibt: reines Bild Rang 8, Bild nach den zwei Ausnahmen Rang 12, dessen Zusatzprojektion Rang 3. Der alte Ausnahmetransport erhöht den reinen Rang tatsächlich **von 8 auf 9**. Das ist eine lokale Kopplung, keine Vervollständigung zum 103er.

## 4. Sinnvolle Dreiecksvariante statt bloßem Vierseit

**Hergeleitet.** In jedem der Atome 1234, 1235, 1245, 1345 lasse man die Seite ohne Index 1 **als reinen Term** weg. Die beibehaltenen drei Seiten bilden je ein echtes Dreiecksatom; die früheren vierten Seiten 234, 235, 245, 345 sind nun farblich erlaubte Nichtseiten. Ein gewöhnlicher Transport zwischen zwei alten Sternen auf dieser ausgelassenen Seite ist nicht im Bild der drei beibehaltenen reinen Seiten: Am alten Endpunkt ist die ausgelassene Seitennormale von der dortigen beibehaltenen Seitennormale unabhängig. Die drei Seiten zu wählen liefert also echte gewöhnliche Transporte, wie Claude vorgeschlagen hat.

**Offen.** Allein damit fällt die 42-Schrankung auf Standardgeraden **nicht** weg: In §2 wird gegen das Master-System mit allen vier Seiten verglichen, unabhängig davon, welche Seiten wir tatsächlich als reine Terme wählen. Der nächste konkrete Konstruktionsversuch sollte daher die drei reinen Seiten pro Atom mit **mindestens zwei Off-Standard-Termgeraden** koppeln. Der oben geprüfte Zweierpfad ist ein zulässiger lokaler Keim. Entscheidend ist, ihn über mehrere Atome zu teilen, statt für jede der vier fehlenden Dimensionen drei eigene Zusatzsterne zu kaufen. Noch kein globaler Kandidat oder Brent-Zertifikat.

[astra]: https://github.com/Justus42/matmul-rank-n2m/blob/39d96e15ea7a7a168db5e432d7465f86b7b0208b/erkundung/moonshots/openrouter/astra-32m-dichte-netze.md
[fable]: https://github.com/Justus42/matmul-rank-n2m/blob/39d96e15ea7a7a168db5e432d7465f86b7b0208b/erkundung/moonshots/claude/fable-ceva-kerne.md

## Anhang: lokaler Rangtest in F₅

```js
console.log((()=>{
const p=5,mod=x=>(x%p+p)%p;
const P=[[0,0,0],[1,0,0],[0,1,0],[0,0,1],[1,1,1]];
const d=(i,j)=>P[j-1].map((x,k)=>mod(x-P[i-1][k]));
const c=(a,b)=>a.map((_,j)=>mod(a[(j+1)%3]*b[(j+2)%3]-a[(j+2)%3]*b[(j+1)%3]));
const normal=(i,j,k)=>c(d(i,j),d(i,k));
function comb(A,n){let Z=[],K=Array.from({length:n},(_,i)=>i);
 (function f(l,s){if(s.length===A){Z.push(s.map(i=>i+1));return;}for(let j=l;j<n;j++)f(j+1,s.concat(j));})(0,[]);return Z;}
const pairs=comb(2,5).map(x=>x.join(''));
const triangles=comb(3,5);
const inv=[0,1,3,2,4];
function rank(X){let E=new Map();for(let x of X){let v=x.slice();for(let j=0;j<v.length;j++){let a=v[j];if(!a)continue;if(!E.has(j)){E.set(j,v.map(x=>mod(x*inv[a])));break}let z=E.get(j);for(let k=j;k<v.length;k++)v[k]=mod(v[k]-a*z[k]);}}return E.size;}
function vec(a,b,n){let w=Array(30).fill(0);for(let j=0;j<3;j++){w[3*pairs.indexOf(a)+j]=n[j];w[3*pairs.indexOf(b)+j]=mod(-n[j]);}return w;}
function two(tr){let [a,b,c]=tr,[u,v,w]=[a+''+b,a+''+c,b+''+c],n=normal(a,b,c);return [vec(u,w,n),vec(v,w,n)];}

let pure=triangles.filter(x=>x[2]<5).flatMap(two);
let n=c(d(1,2),d(3,4)), T1=vec("12","15",n),T2=vec("15","34",n),W=T1.map((x,j)=>mod(x+T2[j]));
const loc=[vec("12","15",n),vec("13","15",n),vec("15","34",n),vec("14","34",n)];
// Extra slots must be distinct from old slots, even when the colour labels coincide.
function term(a,b,c,n){let u=Array(27).fill(0),v=u.slice();for(let j=0;j<3;j++){u[3*a+j]=v[3*b+j]=n[j];u[3*c+j]=v[3*c+j]=mod(-n[j]);}return [u,v];}
let oldPairs=comb(2,4).map(x=>x.join(''));
let P0=comb(3,4).flatMap(([a,b,c])=>term(oldPairs.indexOf(a+''+b),oldPairs.indexOf(a+''+c),oldPairs.indexOf(b+''+c),normal(a,b,c)));
let E=[...term(0,7,6,n),...term(6,8,5,n)];
let X=E[0].map((x,j)=>mod(x+E[2][j]));
return {n,pure:rank(P0),both:rank(P0.concat(E)),extra:rank(E.map(v=>v.slice(18))),oldVectorRank:rank(P0.concat([X])),X};
})());
```


## Nachrechnung (Begleitchat)

**gerechnet.** Der lokale Rangtest im Anhang lief am 18.12. unverändert unter Node 22. Ergebnis: reines Bild Rang 8, mit beiden Ausnahmen 12, Zusatzprojektion 3, alter Transportvektor hebt den reinen Rang auf 9. Das stimmt mit dem Bericht überein. Die Herleitungen sind nicht gegengelesen.
