Außerhalb der Stufen, ungeprüft, kein Status.

# G1 — Neun- und Zehnterme-Keime: vollständige Pfadprüfung über GF(3), GF(4), GF(5)

**Stand 12.12.2026. Nur Rechnung. Keine Repo-Änderung.**

## 0. Ergebnis

**Gerechnet: kein 64er-Verfahren durch die vorgegebene Pfadverklebung.** Die Suche in der unten genau definierten M6-Klasse ist in allen drei Körpern abgeschlossen, kein Klassenlimit erreicht. 6 792 198 normierte geometrische Einbettungen der 867 vorgefilterten farbtreuen Strukturklassen wurden geprüft; 5 036 406 davon sind zulässige Keime mit einem Gewicht und Schlupf eins.

- (9,9,4): Alle Viererpfade in zulässigen Neunerkeimen haben beide Endwerte null. Es gibt keine zwei unabhängigen Einschränkungen. Der beste Rang im Pushout ist **37 statt 39**, in jedem der drei Körper direkt erreicht und geprüft. In der Kontrollverklebung hat W Rang 25, Q modulo W Rang 12 statt 14.
- (9,10,5): Kein Neunerkeim hat einen Fünferpfad. Die Fünferpfade der Zehnerkeime haben außerdem sämtlich Endwert (0,0).
- (10,10,6): Kein Zehnerkeim hat einen Sechserpfad.

Das Ergebnis betrifft nur G1 in der fächererzeugten Ein-Gewicht-Vollträgerklasse und die Pfadverklebung aus Satz 8. Kein allgemeiner Ausschluss eines 64er-Verfahrens. Kein Verfahrens-JSON, keine Matrixeinheitenprüfung eines neuen Verfahrens, da kein Treffer.

## 1. Lesestand

Repo `Justus42/matmul-rank-n2m`, `main` zum Lesezeitpunkt: Commit [`70d9329c32bac557a72796f895ddd0e97323c451`](https://github.com/Justus42/matmul-rank-n2m/commit/70d9329c32bac557a72796f895ddd0e97323c451).

- [`claude/fable-dichte.md`](https://github.com/Justus42/matmul-rank-n2m/blob/70d9329c32bac557a72796f895ddd0e97323c451/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md), §§1, 2 Satz 8, 4 Umgehungen, 6 G1. Blob `2fb13456b0984b26a4a2df4dd7f8c8ab3d00081b`.
- [`chatgpt-pappus-m6.md`](https://github.com/Justus42/matmul-rank-n2m/blob/70d9329c32bac557a72796f895ddd0e97323c451/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m6.md), Rechenkonventionen und Aufzählungsansatz. Blob `3d2178759d81fddfa2525ecf06d895fb80eb6ebd`.
- [`claude/fable-pappus-mechanismus.md`](https://github.com/Justus42/matmul-rank-n2m/blob/70d9329c32bac557a72796f895ddd0e97323c451/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md), §§1–2, für die Blockdefinition.

## 2. Suchklasse und Vollständigkeit des Vorfilters

**Rechenkonvention wie M6:** ℓ verschiedene Termpositionen, p=ℓ+1 farbige Punkte, Grad mindestens zwei. Innerhalb einer Farbe sind die projektiven Punkte verschieden; über Farbgrenzen sind Gleichheiten gestattet, sofern jeder einzelne Term drei verschiedene kollineare Punkte besitzt. Linear heißt hier: zwei Terme teilen höchstens einen farbigen Punkt (nicht: alle geometrischen Geraden verschieden). Einbettungen mit global paarweise verschiedenen Punkten werden zusätzlich gezählt.

Ein Keim hat ein Gewicht auf dem vollen Träger. Wie M6 normiere ich dieses Gewicht zu Eins und nehme N als Spann der Summen der Eckzeilen an den farbigen Punkten. Für einen zulässigen Keim e=σ=1 folgt aus der vorgegebenen Bilanz D=ℓ+1, sodass bei Vollträger jeder Punkt genau einen Fächer beiträgt. Die Normierung verliert dann keine Keime: gemeinsame Skalierung der beiden formalen rechten Koordinaten jedes Terms mit seinem von null verschiedenen Gewicht. Zusammenhang ist nötig für e=1 in diesem Modell.

**Exakter Vorfilter für die Nichtlinearität:** Ein Paar, das zwei farbige Punkte teilt, hat dieselbe linke Gerade. Es liefert eine Schlupfform mit Träger auf genau diesen beiden Termen: an den beiden gemeinsamen Farben eines Terms die Koeffizienten (1,-1), am anderen Term das Negative, an der dritten Farbe und allen anderen Termen null. Die normierte Geradenkoordinate ist gleich, daher erfüllt diese Form sämtliche Punkt- und Termgleichungen. Zwei unterschiedliche solche Termpaare liefern unabhängige Formen (verschiedene Träger). Teilen zwei Terme alle drei farbigen Punkte, gibt es schon auf diesen beiden Termen einen zweidimensionalen Lösungsraum. Daher kann ein Keim mit dim Λ=1 höchstens eine einzige Paarwiederholung in den drei Zweifarbenprojektionen haben. Das ist lediglich der Vollständigkeitsnachweis des Rechenfilters, keine allgemeine Rangschranke.

Im Programm ist die Zahl dieser Paarwiederholungen die Summe über die drei Zweifarbenprojektionen und alle Zellen der Binomialkoeffizienten binom(Besetzung,2). Nur Werte 0 und 1 werden enumeriert. Damit sind alle linearen Keime und alle nichtlinearen Keime mit möglicher Nullität eins erfasst; Strukturen mit mehreren Kollisionen werden nicht einzeln durchlaufen. Daraus folgt auch der notwendige Profilfilter p_i p_j ≥ ℓ-1.

Die verbleibenden Termtripel werden lexikographisch aufgebaut, neue Punktlabels in der Reihenfolge ihres ersten Auftretens eingeführt, Graddefizite gegen die restliche Termzahl geprüft, dann exakt bis auf Punktumbenennungen innerhalb der Farben kanonisiert. Farben werden nicht permutiert. Zur Kanonisierung werden die Grade je Farbe sortiert und alle Permutationen innerhalb gleicher Grade verglichen. Jeder Orbit hat eine Darstellung mit der verwendeten Erstauftretensordnung: Zeilen der ersten Farbe ordnen, Labels der zweiten Farbe nach ihrem erstmaligen Auftreten in den Zeilen vergeben, schließlich die dritte Farbe nach ihrem ersten Auftreten beim Scan der Zweifarbenzellen benennen. In einer mehrfach belegten Zelle können die Terme nach den bisherigen und danach den neu eingeführten Labels sortiert werden.

**Unabhängige Kontrolle der Enumeration:** Das zweite Programm `enum_check.cpp` erzeugt zuerst die gesamte A-B-Besetzungsmatrix (Gradfolgen sortiert) und färbt danach ihre Termpositionen mit C. Es vergleicht die vollständigen kanonischen Mengen, nicht nur deren Kardinalitäten. Alle 12 Profilvergleiche stimmen exakt überein. Beide Programme nutzen dieselbe Kanonisierung, aber unterschiedliche Generationsordnungen. Alle 867 verbleibenden Klassen sind zusammenhängend.

| ℓ | Farbprofil bis auf Farbpermutation | Klassen pro geordnetem Profil | geordnete Profile | Gesamt |
|---:|---|---:|---:|---:|
| 9 | (2,4,4) | 0 | 3 | 0 |
| 9 | (3,3,4) | 19 | 3 | 57 |
| 10 | (3,3,5) | 5 | 3 | 15 |
| 10 | (3,4,4) | 265 | 3 | 795 |

Alle weiteren Profile scheitern am Vorfilter. 9: 6 lineare + 51 nichtlineare Klassen. 10: 60 lineare + 750 nichtlineare Klassen. Dies sind Kandidaten vor der geometrischen Einbettung, nicht bereits zulässige Keime.

## 3. Einbettungs- und Blockkontrolle

Der erste Term jeder kanonischen Struktur wird auf (e1,e2,e1+e2) normiert. Das verliert keine projektiven Einbettungen, da PGL(3,K) auf geordneten Tripeln verschiedener kollinearer Punkte transitiv wirkt. Alle übrigen farbigen Punkte werden über PG(2,q) per vollständigem Backtracking zugewiesen, mit dynamischer Wahl des Punkts mit den wenigsten Möglichkeiten. Keine weitere Quotientierung nach dem Stabilisator des ersten Terms oder Strukturautomorphismen; daher sind die Einbettungszahlen keine Isomorphieklassenzahlen.

Für jeden Term werden die zwei formalen Eckzeilenkoordinaten f1=σ, f2=−ρ benutzt; die dritte Eckzeile ist −f1−f2. Über dem exakten Körper wird Λ durch das Gleichungssystem mit zwei Unbekannten pro Term berechnet:

- λ(t,3)=−λ(t,1)−λ(t,2),
- für jeden farbigen Punkt c: Summe der λ(t,i) η_t über die inzidenten Terme ist null (drei Koordinaten).

GF(4) ist F₂[X]/(X²+X+1), kodiert 0,1,2=X,3=X+1. Kein Float. Einbettungen mit Nullität eins werden zusätzlich auf rang N=ℓ und N∩F_t=0 für jedes t kontrolliert (strukturabhängig, deshalb gecacht). Alle haben bestanden. Die p=ℓ+1 Fächersummen im direkten formalen Raum der 4ℓ Generatoren sind unabhängig, weil jeder Eckgenerator genau einem Punktfächer zugehört. Mit m=ℓ und dim Λ=1 ist der tatsächliche U-Rang 3ℓ−1=4ℓ−p. Somit sind die Fächersummen sämtliche Generatorrelationen; W hat Rang 2ℓ−1, die Farben sind direkt und Q modulo W hat Rang ℓ. Diese Blockkontrolle verwendet die exakte Λ-Rangrechnung für jede Einbettung, nicht nur eine formale σ-Bilanz. Der unabhängige Python-Check baut zusätzlich tatsächliche Quotienten und Tensorvektoren für die gespeicherten Zeugen auf.

## 4. Keimzahlen

| Körper | ℓ | Einbettungen insgesamt (nach Vorfilter) | gültige Keime | linear | nichtlinear | gültige Strukturklassen |
|---|---:|---:|---:|---:|---:|---:|
| GF(3) | 9 | 1 296 | 1 296 | 540 | 756 | 36 |
| GF(3) | 10 | 12 690 | 9 882 | 1 674 | 8 208 | 303 |
| GF(4) | 9 | 21 600 | 20 448 | 5 472 | 14 976 | 51 |
| GF(4) | 10 | 511 176 | 398 880 | 48 096 | 350 784 | 666 |
| GF(5) | 9 | 159 504 | 137 400 | 29 400 | 108 000 | 51 |
| GF(5) | 10 | 6 085 932 | 4 468 500 | 499 500 | 3 969 000 | 669 |

| Körper | ℓ | gültige lineare / nichtlineare Strukturklassen | gültige global injektive Einbettungen | davon linear |
|---|---:|---:|---:|---:|
| GF(3) | 9 | 6 / 30 | 648 | 108 |
| GF(3) | 10 | 30 / 273 | 1 188 | 0 |
| GF(4) | 9 | 6 / 45 | 17 280 | 3 456 |
| GF(4) | 10 | 60 / 606 | 271 584 | 27 936 |
| GF(5) | 9 | 6 / 45 | 127 800 | 23 400 |
| GF(5) | 10 | 60 / 609 | 3 787 500 | 397 500 |

Alle sechs Läufe melden `capped=0`. Es wurden 57 bzw. 810 Klassen je Körper tatsächlich vollständig durchlaufen. Die kleinste Nullität ist jeweils eins.

## 5. Kanten und Pfade

Kante = voller Zweierfächer an einem Grad-zwei-Punkt. Der Code prüft zusätzlich, dass die beiden zugehörigen Geraden verschieden sind; bei einem zulässigen Keim wurde keine Ausnahme gefunden (Assertion). Für jeden gültigen Keim werden alle einfachen orientierten Pfade per DFS durchlaufen, j zählt die Terme, nicht die Kanten. Jede Kante wird also in zwei Orientierungen gezählt. An jedem Ende wird die λ-Koordinate der zyklisch nächsten Farbe nach der Kantenfarbe gelesen; bei einer Kante ist die Kantenkoordinate null und die zwei anderen sind entgegengesetzt. Die Werte verwenden die normierten η_t. Bei (0,0) wird zusätzlich explizit geprüft, dass sämtliche 3j λ-Koordinaten des Pfads null sind, nicht nur die Endwerte. Diese Assertion hat in allen Läufen bestanden.

| Körper | ℓ | j=2 | j=3 | j=4 | j=5 | j≥6 |
|---|---:|---:|---:|---:|---:|---:|
| GF(3) | 9 | 9 936 | 2 160 | 108 | 0 | 0 |
| GF(3) | 10 | 89 532 | 35 424 | 6 912 | 972 | 0 |
| GF(4) | 9 | 164 160 | 41 472 | 2 304 | 0 | 0 |
| GF(4) | 10 | 3 650 400 | 1 528 416 | 302 976 | 43 200 | 0 |
| GF(5) | 9 | 1 112 400 | 288 000 | 16 200 | 0 | 0 |
| GF(5) | 10 | 40 741 800 | 16 982 400 | 3 424 800 | 462 600 | 0 |

Die Pfade ab j=4 werden zusätzlich auf genau j−1 vollständig enthaltene Fächer und Rang m0=j+1 der gemeinsamen rechten Zeilen getestet. Alle in der Tabelle vorkommenden Pfade ab j=4 erfüllen diese beiden Tests. Für j=4 in 9er-Keimen und j=5 in 10er-Keimen ist der Endwert stets (0,0).

| Körper | (9,4) Pfade / davon beide Enden null | (10,5) Pfade / davon beide Enden null | (10,6) |
|---|---:|---:|---:|
| GF(3) | 108 / 108 | 972 / 972 | 0 |
| GF(4) | 2 304 / 2 304 | 43 200 / 43 200 | 0 |
| GF(5) | 16 200 / 16 200 | 462 600 / 462 600 | 0 |

Die Rohdaten enthalten auch die projektiv normierten Endwert-Histogramme für alle j≥2 (`endhist`). Die Normierung ist hier pro Einbettung: (x,y) wird bei x≠0 zu (1,y/x), bei x=0,y≠0 zu (0,1), sonst (0,0). Diese Histogramme sind noch keine Invarianten unter einem Wechsel der linken Projektivkoordinaten. Für einen möglichen Paarvergleich kanonisiert das Programm zusätzlich den gemeinsamen Pfad unter dem Stabilisator des normierten ersten Terms und transformiert η entsprechend. Dieser Zweig hatte in G1 keinen einzigen nichtverschwindenden Zielpfad und musste daher kein geometrisches Paar testen. Null bleibt bei jeder zulässigen Zeilen- oder Koordinatenidentifikation null.

Die Rechnung bestimmt Λ und die Endwerte je gültiger Einbettung. Die vollständige Einzelausgabe (Millionen Keime, zig Millionen Pfade) ist nicht als Anhang gespeichert; mit dem Argument `dump` werden alle Einzelwerte einschließlich der Geometrie in `keims_q.txt` ausgegeben. Standardmäßig werden Histogramme, exakte Zählwerte und Zeugen gespeichert. Dies ist eine bewusste Ausgabeentscheidung, keine Einschränkung der Rechnung.

## 6. Beste Verklebung, direkte Kontrolle

Es bleibt nur (9,9,4). Alle Einschränkungen Λ_i|V0 sind null. Bei jeder tatsächlich passenden Pfadidentifikation im Pushout aus Satz 8 gilt m0=5, m=9+9−5=13. Die beiden U_i haben jeweils Rang 26. Weil beide Λ auf V0 verschwinden, enthalten beide U_i den gesamten Raum K³⊗V0. Der Schnitt liegt dort und hat Rang 15. Damit ist der Gesamtrang 26+26−15=37, nicht 39. Das folgt direkt aus den berechneten Nullformen und der Pushout-Definition; kein Vertrauen auf einen bloßen Endwertvergleich nötig.

Konkreter Zeuge in allen drei Körpern, dieselbe farbige Struktur (Punkte je Farbe A=0,1,2; B=3,4,5; C=6,7,8,9):

```
Term 0: 0,4,9
Term 1: 0,5,6
Term 2: 1,3,9
Term 3: 1,4,7
Term 4: 1,5,8
Term 5: 2,3,6
Term 6: 2,4,8
Term 7: 2,5,7
Term 8: 2,5,9
Pfad: 0,1,5,2
```

Gemeinsame Fächer: Punkt 0 (Farbe 1), Punkt 6 (Farbe 3), Punkt 3 (Farbe 2). Die einzigen nichtverschwindenden λ-Koordinaten befinden sich in Term 7 und 8; die Werte sind in den Zeugen unten enthalten. Projektive Punktindizes beziehen sich auf die lexikographische Liste aller normierten Nichtnullvektoren (erste Nichtnullkoordinate=1). Zwei Kopien dieser Struktur werden auf den vier Pfadtermen identifiziert, alle anderen rechten formalen Zeilen bleiben getrennt. Es handelt sich nicht um das bloße Zusammenlegen geometrisch gleicher Terme außerhalb des Pfads.

Der unabhängige Python-Code stellt N in den 28 formalen rechten Koordinaten der 14 verschiedenen Terme auf, bildet den Quotienten und baut die tatsächlichen Tensorvektoren auf. Er prüft je Term Rang zwei der rechten Zeilen und die drei direkten Farbräume sowie Q modulo W. Ergebnis in GF(3), GF(4), GF(5) jeweils identisch:

| Größe | Wert |
|---|---:|
| ℓ | 14 |
| Rang N | 15 |
| m | 13 |
| (dim P1, dim P2, dim P3) | (9,9,7) |
| dim W | 25 |
| dim(Q modulo W) | 12 |
| dim(W+Q) | 37 |
| notwendiger Rang | 39 |
| dim V0 / dim U0 | 5 / 13 |

**Beste erreichte Zielverklebung: Rang 37 bei m=13, ℓ=14, W-Rang 25.** Das ist kein 64-Produkte-Verfahren. Eine Rang-38-Verklebung im selben Zielpfadmodell ist ebenfalls durch die Nullrestriktionen ausgeschlossen. Keine Aussage zu anderen Zeilenverklebungen, Kernen mit Zusatzrelationen oder größeren Gewichten.

## 7. Reproduktion und Abbruch

Aus den drei Codeblöcken die Dateien `g1.cpp`, `enum_check.cpp`, `check.py` erzeugen und im selben Verzeichnis ausführen:

```sh
g++ -O3 -std=c++17 g1.cpp -o g1
for q in 3 4 5; do ./g1 "$q" 2000000 > "raw_$q.txt" 2> "enum_$q.txt"; done
g++ -O3 -std=c++17 enum_check.cpp -o enum_check
./enum_check > enum_check_raw.txt 2> enum_check_stderr.txt
python3 check.py > check_raw.txt
```

Das Limit ist pro Struktur 2 000 000 Einbettungen bzw. 2 000 000 Backtracking-Knoten. Kein Limit wurde erreicht (`capped=0`). Die 45-Minuten-Abbruchregel wurde nicht benötigt: abgeschlossener Lauf statt bloßem Zwischenstand. Der erste explorative Stichprobenlauf wurde nicht in diese Zahlen eingerechnet. Die unabhängige Tensorprüfung ist eine Zeugenprüfung (15 Einzelkeime und drei Verklebungen); die volle Λ-Rechnung und Blockkontrolle sind dagegen für alle gültigen Einbettungen erfolgt. Die C++-Suche enthält für ein hypothetisches positives Pfadpaar eine Signatur- und Endwertprüfung, aber keinen ausgeführten Brent-/Ergänzungsschritt; der Fall ist nicht aufgetreten. Es wird kein JSON eines Verfahrens behauptet.

### 7.1 g1.cpp

```cpp
#include <bits/stdc++.h>
using namespace std; using V=array<int,3>; using T=array<int,3>; using M=array<V,3>;
int q,ad[5][5],mu[5][5],ng[5],iv[5]; vector<V> pts; int pid[5][5][5]; int ln[32][32]; vector<int> on[32]; mt19937 rng(12012026);
int a(int x,int y){return ad[x][y];}int m(int x,int y){return mu[x][y];}int s(int x,int y){return a(x,ng[y]);}
V scale(V x,int k){for(int &v:x)v=m(v,k);return x;}V vplus(V x,V y){for(int i=0;i<3;i++)x[i]=a(x[i],y[i]);return x;}V cross(V x,V y){return {s(m(x[1],y[2]),m(x[2],y[1])),s(m(x[2],y[0]),m(x[0],y[2])),s(m(x[0],y[1]),m(x[1],y[0]))};}int dot(V x,V y){int r=0;for(int i=0;i<3;i++)r=a(r,m(x[i],y[i]));return r;}int first(V v){for(int z:v)if(z)return z;return 0;}V norm(V v){return scale(v,iv[first(v)]);}int id(V v){v=norm(v);return pid[v[0]][v[1]][v[2]];}V mat(M A,V x){return {dot(A[0],x),dot(A[1],x),dot(A[2],x)};}
void init(int f){q=f;for(int i=0;i<q;i++)for(int j=0;j<q;j++){ad[i][j]=q==4?i^j:(i+j)%q;int z=0;if(q==4){for(int k=0;k<2;k++)if(j>>k&1)z^=i<<k;if(z&4)z^=7;}else z=i*j%q;mu[i][j]=z;}for(int i=0;i<q;i++)for(int j=0;j<q;j++){if(!a(i,j))ng[i]=j;if(m(i,j)==1)iv[i]=j;}pts.clear();for(int i=0;i<q;i++)for(int j=0;j<q;j++)for(int k=0;k<q;k++){V v={i,j,k};if(first(v)==1){pid[i][j][k]=pts.size();pts.push_back(v);}}for(int i=0;i<(int)pts.size();i++){on[i].clear();for(int j=0;j<(int)pts.size();j++)if(!dot(pts[i],pts[j]))on[i].push_back(j);for(int j=0;j<(int)pts.size();j++)ln[i][j]=i==j?-1:id(cross(pts[i],pts[j]));}}
int rref(vector<vector<int>>& A,int n,vector<int>* piv=nullptr){int r=0;for(int c=0;c<n;c++){int i=r;while(i<(int)A.size()&&!A[i][c])i++;if(i==(int)A.size())continue;swap(A[r],A[i]);int z=iv[A[r][c]];for(int k=c;k<n;k++)A[r][k]=m(A[r][k],z);for(int j=0;j<(int)A.size();j++)if(j!=r&&A[j][c]){int w=A[j][c];for(int k=c;k<n;k++)A[j][k]=s(A[j][k],m(w,A[r][k]));}if(piv)piv->push_back(c);r++;}return r;}
struct Stat{long long draws=0,structures=0,emb=0,one=0,valid=0,linearone=0,validlinear=0,validglobal=0,validgloballinear=0,classesvalid=0,classeslinearvalid=0,classesemb=0,paths[11]={},cut=0,linearstructures=0,nonlinstructures=0,done=0;long long zero[11]={},nonzero[11]={},goodpath[11]={},goodzero[11]={};int mind=99;};
struct Rec{int n; vector<T> t;vector<int> p,lam,path;int val;};map<vector<int>,map<int,Rec>> signatures;ofstream found,keims,witness; bool hit=false; int targetN=0;long long cap=0;Stat st; vector<T> ts;vector<vector<pair<int,int>>> inc;vector<int> color,ass; vector<int> lens; vector<vector<pair<int,int>>> edges;bool linear;int n; int p;long long localemb;int maxpath; set<pair<int,int>> saved; vector<vector<int>> Rcache; bool rightok; int pathok[1024]; bool verbose=false; map<array<int,4>,long long> endhist;
void dump(ostream& o,const Rec& r){o<<"n "<<r.n<<" points ";for(int x:r.p)o<<x<<",";o<<" terms ";for(auto t:r.t)o<<t[0]<<","<<t[1]<<","<<t[2]<<";";o<<" lambda ";for(int x:r.lam)o<<x<<",";o<<" path ";for(int x:r.path)o<<x<<",";o<<" value "<<r.val<<"\n";}
// all projective maps taking first term to (e1,e2,e1+e2), including its stabilizer.
void path_test(const vector<int>& path,const vector<int>& lam){int j=path.size();int other=14+j-n;if(other!=9&&other!=10)return;T t=ts[path[0]];V g=pts[ass[t[0]]],h=pts[ass[t[1]]],c=pts[ass[t[2]]];for(int k=1;k<q;k++)if(norm(vplus(g,scale(h,k)))==c){h=scale(h,k);break;}V z={1,0,0};for(V w:pts)if(dot(cross(g,h),w)){z=w;break;}M B={cross(h,z),cross(z,g),cross(g,h)}; // adjugate (common factor irrelevant)
vector<int> keybest;set<int> vals; int u=path.front(),v=path.back();int ec1=-1,ec2=-1;for(auto [b,col]:edges[u])if(b==path[1])ec1=col;for(auto [b,col]:edges[v])if(b==path[j-2])ec2=col;int e1=(ec1+1)%3,e2=(ec2+1)%3;
for(int x=0;x<q;x++)for(int y=0;y<q;y++)for(int k=1;k<q;k++){M A=B;A[0]=vplus(B[0],scale(B[2],x));A[1]=vplus(B[1],scale(B[2],y));A[2]=scale(B[2],k);vector<int> key={j};for(int w:path)for(int col=0;col<3;col++)key.push_back(id(mat(A,pts[ass[ts[w][col]]]))); // include edge colors, geometry alone insufficient for repeated colored points elsewhere
for(int i=0;i<j-1;i++){int cc=-1;for(auto [b,col]:edges[path[i]])if(b==path[i+1])cc=col;key.push_back(cc);}if(!keybest.empty()&&key>keybest)continue;
auto ev=[&](int w,int col){V P=pts[ass[ts[w][0]]],Q=pts[ass[ts[w][1]]];return m(lam[3*w+col],m(first(cross(mat(A,P),mat(A,Q))),iv[first(cross(P,Q))]));};int l=ev(u,e1),r=ev(v,e2);int val=l?m(r,iv[l]):r?q:-1;if(keybest.empty()||key<keybest){keybest=key;vals.clear();}vals.insert(val);}
for(int val:vals){if(val<0)continue;Rec rec={n,ts,ass,lam,path,val}; auto &bucket=signatures[keybest];for(auto &[idx,old]:bucket)if(old.n==other&&old.val!=val){found<<"MATCH q="<<q<<" j="<<j<<"\n";dump(found,old);dump(found,rec);found<<"key ";for(int x:keybest)found<<x<<",";found<<"\n";found.flush();hit=true;}bucket.emplace(n*10+val,rec);}
}
void evaluate(){st.emb++;localemb++;vector<vector<int>> A(p*3,vector<int>(2*n));for(int t=0;t<n;t++){int line=ln[ass[ts[t][0]]][ass[ts[t][1]]];V eta=pts[line];for(int col=0;col<3;col++)for(int k=0;k<3;k++){auto& row=A[3*ts[t][col]+k];if(col<2)row[2*t+col]=eta[k];else row[2*t]=row[2*t+1]=ng[eta[k]];}}
vector<int> piv;int d=2*n-rref(A,2*n,&piv);st.mind=min(st.mind,d);if(d!=1)return;st.one++;st.linearone+=linear;vector<int> l(2*n),lam(3*n);int free=0;while(find(piv.begin(),piv.end(),free)!=piv.end())free++;l[free]=1;for(int i=0;i<(int)piv.size();i++)l[piv[i]]=ng[A[i][free]];for(int t=0;t<n;t++){lam[3*t]=l[2*t];lam[3*t+1]=l[2*t+1];lam[3*t+2]=ng[a(l[2*t],l[2*t+1])];}
// Verify N∩F_t=0; rank 4n-p=3n-1 from lambda and p fan sums. Connected N rank n.
if(!rightok)return;
// edges: degree two, distinct geometric lines. count all simple oriented paths; no chord/internal extra shared point tested later.
st.valid++;st.validlinear+=linear;{set<int> distinct(ass.begin(),ass.end());if((int)distinct.size()==p){st.validglobal++;st.validgloballinear+=linear;}}edges.assign(n,{});for(int c=0;c<p;c++)if(inc[c].size()==2){auto [t,i]=inc[c][0];auto [u,j]=inc[c][1];if(ln[ass[ts[t][0]]][ass[ts[t][1]]]!=ln[ass[ts[u][0]]][ass[ts[u][1]]]){edges[t].push_back({u,i});edges[u].push_back({t,j});}else{assert(false && "degree-two same-line point in admissible core");}}
Rec rec={n,ts,ass,lam,{},-1};if(verbose){keims<<"q "<<q<<" linear "<<linear<<" ";dump(keims,rec);}if(saved.insert({n,0}).second){witness<<"first keim q "<<q<<" linear "<<linear<<" ";dump(witness,rec);}vector<int> path;function<void(int,int)> dfs=[&](int t,int mask){path.push_back(t);if(path.size()>=2){int ec1=-1,ec2=-1;for(auto [b,col]:edges[path.front()])if(b==path[1])ec1=col;for(auto [b,col]:edges[path.back()])if(b==path[path.size()-2])ec2=col;bool zero= !lam[3*path.front()+(ec1+1)%3]&&!lam[3*path.back()+(ec2+1)%3];int x=lam[3*path.front()+(ec1+1)%3],y=lam[3*path.back()+(ec2+1)%3];endhist[{n,(int)path.size(),x?1:0,x?m(y,iv[x]):y?1:0}]++;if(verbose){keims<<"path ";for(int u:path)keims<<u<<",";keims<<" ends "<<x<<":"<<y<<"\n";}if(zero){for(int u:path)for(int c=0;c<3;c++)assert(lam[3*u+c]==0);st.zero[path.size()]++;}else st.nonzero[path.size()]++;st.paths[path.size()]++;maxpath=max(maxpath,(int)path.size());if(path.size()>=4){ // only common paths having exactly j-1 induced full fans and no other induced full fan
if(pathok[mask]==-1){int cnt=0;for(int c=0;c<p;c++){bool all=true;for(auto [u,i]:inc[c])if(!(mask>>u&1))all=false;if(all)cnt++;}pathok[mask]=0;if(cnt==(int)path.size()-1){auto S=Rcache;for(int u:path)for(int col=0;col<2;col++){vector<int> row(2*n);row[2*u+col]=1;S.push_back(row);}if(rref(S,2*n)==n+(int)path.size()+1)pathok[mask]=1;}}if(pathok[mask]){{st.goodpath[path.size()]++;st.goodzero[path.size()]+=zero;if(saved.insert({n,(int)path.size()}).second){witness<<"path witness q "<<q<<" linear "<<linear<<" ";rec.path=path;dump(witness,rec);}if(!zero)path_test(path,lam);}}}}
for(auto [u,col]:edges[t])if(!(mask>>u&1))dfs(u,mask|1<<u);path.pop_back();};for(int t=0;t<n;t++)dfs(t,1<<t);
}
int budget=300;long long nodes=0; bool stopped=false;
void embed(int rem){if(localemb>=budget||nodes++>=2000000||hit){stopped=true;return;}if(!rem){evaluate();return;}int best=-1;uint32_t opts=0;int bestcnt=100;for(int v=0;v<p;v++)if(ass[v]<0){uint32_t mask=(1u<<pts.size())-1;for(int w=0;w<p;w++)if(ass[w]>=0&&color[w]==color[v])mask&=~(1u<<ass[w]);for(auto [t,col]:inc[v]){int x=ass[ts[t][(col+1)%3]],y=ass[ts[t][(col+2)%3]];if(x>=0)mask&=~(1u<<x);if(y>=0)mask&=~(1u<<y);if(x>=0&&y>=0){uint32_t mk=0;for(int u:on[ln[x][y]])mk|=1u<<u;mask&=mk;}}int k=__builtin_popcount(mask);if(!k)return;if(k<bestcnt){bestcnt=k;best=v;opts=mask;}}
vector<int> vs;while(opts){int k=__builtin_ctz(opts);opts&=opts-1;vs.push_back(k);}for(int k:vs){ass[best]=k;embed(rem-1);ass[best]=-1;if(stopped)return;}}
bool setup(vector<T> t,int P){ts=t;p=P;inc.assign(p,{});color.assign(p,-1);linear=true;for(int i=0;i<n;i++)for(int c=0;c<3;c++){inc[ts[i][c]].push_back({i,c});color[ts[i][c]]=c;}for(int i=0;i<n;i++)for(int j=0;j<i;j++){int k=0;for(int c=0;c<3;c++)k+=ts[i][c]==ts[j][c];if(k>=3)return false;if(k>=2)linear=false;}int mask=1;for(int k=0;k<n;k++)for(int t=0;t<n;t++)if(mask>>t&1)for(int c:ts[t])for(auto [u,i]:inc[c])mask|=1<<u;if(mask!=(1<<n)-1)return false;Rcache.assign(p,vector<int>(2*n));for(int t=0;t<n;t++){Rcache[ts[t][0]][2*t]=1;Rcache[ts[t][1]][2*t+1]=1;Rcache[ts[t][2]][2*t]=Rcache[ts[t][2]][2*t+1]=ng[1];}rightok=rref(Rcache,2*n)==n;for(int t=0;t<n;t++){auto S=Rcache;vector<int> a1(2*n),a2(2*n);a1[2*t]=a2[2*t+1]=1;S.push_back(a1);S.push_back(a2);if(rref(S,2*n)!=n+2)rightok=false;}fill(pathok,pathok+1024,-1);return true;}
vector<T> randomstruct(){vector<array<int,3>> profiles;for(int i=1;i<=n/2;i++)for(int j=i;j<=n/2;j++){int k=n+1-i-j;if(k>=j&&k<=n/2)profiles.push_back({i,j,k});}auto pr=profiles[rng()%profiles.size()];vector<T> t(n);int offset=0;for(int c=0;c<3;c++){vector<int> v;for(int j=0;j<pr[c];j++){v.push_back(offset+j);v.push_back(offset+j);}while((int)v.size()<n)v.push_back(offset+rng()%pr[c]);shuffle(v.begin(),v.end(),rng);for(int i=0;i<n;i++)t[i][c]=v[i];offset+=pr[c];}sort(t.begin(),t.end());return t;}

// Canonicalize by independent color relabeling; labels within equal-degree classes permuted.
vector<T> canon(const vector<T>& t,array<int,3> pr){vector<vector<vector<int>>> perms(3);int off=0;for(int c=0;c<3;c++){vector<int> deg(pr[c]);for(auto u:t)deg[u[c]-off]++;vector<int> d=deg;sort(d.begin(),d.end());vector<int> v(pr[c]);iota(v.begin(),v.end(),0);do{bool ok=true;for(int j=0;j<pr[c];j++)if(deg[j]!=d[v[j]])ok=false;if(ok){vector<int> w=v;for(int &x:w)x+=off;perms[c].push_back(w);}}while(next_permutation(v.begin(),v.end()));off+=pr[c];}
vector<T> best;for(auto &u:perms[0])for(auto &v:perms[1])for(auto &w:perms[2]){vector<T> x;for(auto a:t)x.push_back({u[a[0]],v[a[1]-pr[0]],w[a[2]-pr[0]-pr[1]]});sort(x.begin(),x.end());if(best.empty()||x<best)best=x;}return best;}
set<vector<T>> enumerate(int n,array<int,3> pr){set<vector<T>> ret;vector<T> t;int deg[3][6]={};int use[3]={};int ab[6][6]={},ac[6][6]={},bc[6][6]={};long long leaves=0;function<void(int,int,int,int)> go=[&](int a0,int b0,int c0,int coll){int rem=n-t.size();for(int col=0;col<3;col++){int need=0;for(int i=0;i<pr[col];i++)need+=max(0,2-deg[col][i]);if(need>rem)return;}if(!rem){leaves++;auto x=canon(t,pr);ret.insert(x);return;}for(int i=a0;i<pr[0]&&i<=use[0];i++){if(i>a0&&deg[0][a0]<2)break;int bmin=i==a0?b0:0;for(int j=bmin;j<pr[1]&&j<=use[1];j++){int cmin=i==a0&&j==b0?c0+1:0;for(int k=cmin;k<pr[2]&&k<=use[2];k++){int z=coll+ab[i][j]+ac[i][k]+bc[j][k];if(z>1)continue;int old[3]={use[0],use[1],use[2]};use[0]=max(use[0],i+1);use[1]=max(use[1],j+1);use[2]=max(use[2],k+1);deg[0][i]++;deg[1][j]++;deg[2][k]++;ab[i][j]++;ac[i][k]++;bc[j][k]++;t.push_back({i,j+pr[0],k+pr[0]+pr[1]});go(i,j,k,z);t.pop_back();deg[0][i]--;deg[1][j]--;deg[2][k]--;ab[i][j]--;ac[i][k]--;bc[j][k]--;copy(old,old+3,use);}}}};go(0,0,-1,0);cerr<<"enum "<<n<<" "<<pr[0]<<","<<pr[1]<<","<<pr[2]<<" leaves="<<leaves<<" classes="<<ret.size()<<endl;return ret;}
int main(int argc,char**argv){int f=atoi(argv[1]);budget=atoi(argv[2]);init(f);verbose=argc>3&&string(argv[3])=="dump";if(verbose)keims.open(string("keims_")+argv[1]+".txt");found.open(string("matches_")+argv[1]+".txt");witness.open(string("witness_")+argv[1]+".txt");for(n=9;n<=10;n++){endhist.clear();st=Stat();maxpath=0;for(int i=1;i<=n/2;i++)for(int j=1;j<=n/2;j++){int k=n+1-i-j;if(k<1||k>n/2)continue;if(i*j<n-1||i*k<n-1||j*k<n-1)continue;auto S=enumerate(n,{i,j,k});for(auto t:S){st.draws++;if(!setup(t,n+1))continue;st.structures++;if(linear)st.linearstructures++;else st.nonlinstructures++;ass.assign(p,-1);ass[ts[0][0]]=id({1,0,0});ass[ts[0][1]]=id({0,1,0});ass[ts[0][2]]=id({1,1,0});localemb=nodes=0;stopped=false;long long before=st.valid;embed(p-3);if(localemb)st.classesemb++;if(st.valid>before){st.classesvalid++;st.classeslinearvalid+=linear;}if(stopped)st.cut++;else st.done++;if(hit)break;}if(hit)break;}cout<<"q="<<q<<" n="<<n<<" classes="<<st.draws<<" structures="<<st.structures<<" linear="<<st.linearstructures<<" nonlinear="<<st.nonlinstructures<<" completed="<<st.done<<" capped="<<st.cut<<" embeddings="<<st.emb<<" nullity1="<<st.one<<" valid="<<st.valid<<" validlinear="<<st.validlinear<<" validglobal="<<st.validglobal<<" validgloballinear="<<st.validgloballinear<<" embclasses="<<st.classesemb<<" validclasses="<<st.classesvalid<<" validlinearclasses="<<st.classeslinearvalid<<" minnullity="<<st.mind<<" maxpath="<<maxpath<<" paths=";for(int j=2;j<=n;j++)cout<<j<<":"<<st.paths[j]<<",";cout<<" zero=";for(int j=2;j<=n;j++)cout<<j<<":"<<st.zero[j]<<",";cout<<" eligible=";for(int j=4;j<=n;j++)cout<<j<<":"<<st.goodpath[j]<<"/"<<st.goodzero[j]<<",";cout<<" signatures="<<signatures.size()<<" hit="<<hit<<endl;witness.flush();for(auto [k,v]:endhist)cout<<"endhist q="<<q<<" n="<<k[0]<<" j="<<k[1]<<" pair="<<k[2]<<":"<<k[3]<<" count="<<v<<endl;if(hit)break;}return 0;}
```

### 7.2 enum_check.cpp

```cpp
#define main g1_main
#include "g1.cpp"
#undef main
// Alternative enumeration: choose the complete A-B occupancy multiset first,
// with row/column degrees sorted; then color the edges by C via restricted growth.
set<vector<T>> alternative(int n,array<int,3> pr){
 int A=pr[0],B=pr[1],C=pr[2];set<vector<T>> out;vector<pair<int,int>> ab;int da[6]={},db[6]={};
 auto finish=[&](int abcoll){
  if(!is_sorted(da,da+A)||!is_sorted(db,db+B)||da[0]<2||db[0]<2)return;
  vector<T> t;int dc[6]={},ac[6][6]={},bc[6][6]={};
  function<void(int,int,int)> go=[&](int h,int used,int coll){
   int need=0;for(int z=0;z<C;z++)need+=max(0,2-dc[z]);if(need>n-h)return;
   if(h==n){out.insert(canon(t,pr));return;}
   auto [a,b]=ab[h];int lo=0;if(h&&ab[h]==ab[h-1])lo=t.back()[2]-A-B+1;
   for(int c=lo;c<C&&c<=used;c++){
    int z=coll+ac[a][c]+bc[b][c];if(z>1)continue;
    dc[c]++;ac[a][c]++;bc[b][c]++;t.push_back({a,A+b,A+B+c});go(h+1,max(used,c+1),z);t.pop_back();dc[c]--;ac[a][c]--;bc[b][c]--;
   }
  };go(0,0,abcoll);
 };
 function<void(int,int)> choose=[&](int cell,int coll){
  if((int)ab.size()==n){finish(coll);return;}
  if(cell==A*B||n-(int)ab.size()>A*B-cell+1-coll)return;
  choose(cell+1,coll);
  int a=cell/B,b=cell%B;
  for(int d=1;d<=2-coll&&((int)ab.size()+d<=n);d++){
   da[a]+=d;db[b]+=d;for(int k=0;k<d;k++)ab.push_back({a,b});choose(cell+1,coll+d-1);for(int k=0;k<d;k++)ab.pop_back();da[a]-=d;db[b]-=d;
  }
 };choose(0,0);return out;
}
int main(){for(int n:{9,10})for(int a=1;a<=n/2;a++)for(int b=1;b<=n/2;b++){
 int c=n+1-a-b;if(c<1||c>n/2||a*b<n-1||a*c<n-1||b*c<n-1)continue;
 auto S=enumerate(n,{a,b,c}),T=alternative(n,{a,b,c});cout<<n<<" "<<a<<","<<b<<","<<c<<" first="<<S.size()<<" second="<<T.size()<<" equal="<<(S==T)<<endl;assert(S==T);
}}
```

### 7.3 check.py

```python
#!/usr/bin/env python3
# Independent quotient and tensor ranks. GF(4) via polynomial multiplication.
from itertools import product
import re
from pathlib import Path

def run(q):
 def add(a,b): return a^b if q==4 else (a+b)%q
 def neg(a): return a if q==4 else -a%q
 def mul(a,b):
  if q!=4:return a*b%q
  p=0
  while b:
   if b&1:p^=a
   b>>=1;a<<=1
   if a&4:a^=7
  return p
 def inv(a):return next(b for b in range(1,q) if mul(a,b)==1)
 def sub(a,b):return add(a,neg(b))
 def rref(A,N):
  A=[list(v) for v in A]; piv=[]
  for c in range(N):
   r=len(piv);k=next((k for k in range(r,len(A)) if A[k][c]),None)
   if k is None:continue
   A[r],A[k]=A[k],A[r];v=inv(A[r][c]);A[r]=[mul(v,x) for x in A[r]]
   for k in range(len(A)):
    if k==r or not A[k][c]:continue
    w=A[k][c];A[k]=[sub(x,mul(w,y)) for x,y in zip(A[k],A[r])]
   piv.append(c)
  return A[:len(piv)],piv
 def rank(A,N):return len(rref(A,N)[1])
 def cross(x,y):return tuple(sub(mul(x[(i+1)%3],y[(i+2)%3]),mul(x[(i+2)%3],y[(i+1)%3])) for i in range(3))
 def dot(x,y):
  v=0
  for a,b in zip(x,y):v=add(v,mul(a,b))
  return v
 def norm(x):
  k=inv(next(z for z in x if z));return tuple(mul(k,z) for z in x)
 pts=[v for v in product(range(q),repeat=3) if next((a for a in v if a),0)==1]
 def vec(x,y,N):
  a=[0]*N;a[x]=1
  if y is not None:a[y]=neg(1)
  return a
 def analyze(terms,geoms,fan_groups,N,shared=None):
  R=[]
  for fan in fan_groups:
   v=[0]*N
   for t,c in fan:
    j=2*t
    if c<2:v[j+c]=add(v[j+c],1)
    else:
     v[j]=add(v[j],neg(1));v[j+1]=add(v[j+1],neg(1))
   R.append(v)
  E,piv=rref(R,N);free=[i for i in range(N) if i not in piv];m=len(free)
  def proj(v):
   v=list(v)
   for c,r in zip(piv,E):
    z=v[c];v=[sub(a,mul(z,b)) for a,b in zip(v,r)]
   return [v[c] for c in free]
  def tens(x,y):return [mul(a,b) for a in x for b in y]
  W=[[],[],[]];Q=[];right=[];etas=[]
  for t,(g,h,c) in enumerate(geoms):
   assert g!=h and g!=c and h!=c and dot(cross(g,h),c)==0
   h1=next(tuple(mul(k,a) for a in h) for k in range(1,q) if norm(tuple(add(x,mul(k,y)) for x,y in zip(g,h)))==c)
   r1=proj(vec(2*t,None,N));r2=proj(vec(2*t+1,None,N));r3=[neg(add(x,y)) for x,y in zip(r1,r2)]
   assert rank([r1,r2],m)==2
   right.append((r1,r2,r3));etas.append(norm(cross(g,h)))
   for i,(l,r) in enumerate(zip((g,h1,tuple(add(a,b) for a,b in zip(g,h1))),(r1,r2,r3))):W[i].append(tens(l,r))
   Q.append(tens(g,r2))
  ww=sum(W,[]);U=ww+Q
  result={'n':len(terms),'m':m,'rankN':len(piv),'P':tuple(rank(w,3*m) for w in W),'W':rank(ww,3*m),'U':rank(U,3*m)}
  result['QmodW']=result['U']-result['W']
  if shared is not None:
   result['m0']=rank([r for t in shared for r in right[t][:2]],m)
   result['U0']=rank([W[i][t] for i in range(3) for t in shared]+[Q[t] for t in shared],3*m)
  return result, right,etas
 def read(line):
  mm=re.search(r'n (\d+) points (.*?) terms (.*?) lambda (.*?) path (.*?) value',line)
  n=int(mm[1]);p=list(map(int,mm[2].strip(',').split(',')));ts=[tuple(map(int,t.split(','))) for t in mm[3].strip(';').split(';')];la=list(map(int,mm[4].strip(',').split(',')));pa=list(map(int,mm[5].strip(',').split(','))) if mm[5] else []
  geo=[tuple(pts[p[c]] for c in t) for t in ts];fans=[[(t,i) for t,s in enumerate(ts) for i in range(3) if s[i]==c] for c in range(len(p))]
  return n,ts,geo,fans,la,pa
 for line in Path(f'witness_{q}.txt').read_text().splitlines():
  n,ts,geo,fans,la,pa=read(line)
  stats,rr,eta=analyze(ts,geo,fans,2*n,pa or None)
  # Independent exact check of the reported Lambda values against each point fan.
  for t in range(n):assert add(add(la[3*t],la[3*t+1]),la[3*t+2])==0
  for fan in fans:
   for k in range(3):
    z=0
    for t,c in fan:z=add(z,mul(la[3*t+c],eta[t][k]))
    assert z==0
  assert any(la) and stats['m']==n and stats['U']==3*n-1 and stats['W']==2*n-1 and stats['QmodW']==n
  print('q',q,'single',stats,'path',pa,'all_path_lambda_zero',all(not la[3*t+c] for t in pa for c in range(3)))
  if n==9 and len(pa)==4:
   # Identical shared rows, all nonshared formal coordinates kept independent.
   idx=list(range(n));nextidx=n
   for t in range(n):
    if t not in pa:idx[t]=nextidx;nextidx+=1
   G=geo+[geo[t] for t in range(n) if t not in pa];T=ts+[ts[t] for t in range(n) if t not in pa]
   F=fans+[[(idx[t],c) for t,c in fan] for fan in fans]
   glued,_,_=analyze(T,G,F,2*len(T),pa)
   print('q',q,'SELF_GLUE',glued,'path',pa)
   assert glued['m']==13 and glued['U']==37
for q in (3,4,5):run(q)
```

## 8. Unveränderte Rohausgaben

### raw_3.txt

```text
q=3 n=9 classes=57 structures=57 linear=6 nonlinear=51 completed=57 capped=0 embeddings=1296 nullity1=1296 valid=1296 validlinear=540 validglobal=648 validgloballinear=108 embclasses=36 validclasses=36 validlinearclasses=6 minnullity=1 maxpath=4 paths=2:9936,3:2160,4:108,5:0,6:0,7:0,8:0,9:0, zero=2:4536,3:1728,4:108,5:0,6:0,7:0,8:0,9:0, eligible=4:108/108,5:0/0,6:0/0,7:0/0,8:0/0,9:0/0, signatures=0 hit=0
endhist q=3 n=9 j=2 pair=0:0 count=4536
endhist q=3 n=9 j=2 pair=0:1 count=1080
endhist q=3 n=9 j=2 pair=1:0 count=1080
endhist q=3 n=9 j=2 pair=1:1 count=1476
endhist q=3 n=9 j=2 pair=1:2 count=1764
endhist q=3 n=9 j=3 pair=0:0 count=1728
endhist q=3 n=9 j=3 pair=0:1 count=216
endhist q=3 n=9 j=3 pair=1:0 count=216
endhist q=3 n=9 j=4 pair=0:0 count=108
q=3 n=10 classes=810 structures=810 linear=60 nonlinear=750 completed=810 capped=0 embeddings=12690 nullity1=9882 valid=9882 validlinear=1674 validglobal=1188 validgloballinear=0 embclasses=363 validclasses=303 validlinearclasses=30 minnullity=1 maxpath=5 paths=2:89532,3:35424,4:6912,5:972,6:0,7:0,8:0,9:0,10:0, zero=2:58104,3:19224,4:6264,5:972,6:0,7:0,8:0,9:0,10:0, eligible=4:6912/6264,5:972/972,6:0/0,7:0/0,8:0/0,9:0/0,10:0/0, signatures=0 hit=0
endhist q=3 n=10 j=2 pair=0:0 count=58104
endhist q=3 n=10 j=2 pair=0:1 count=13716
endhist q=3 n=10 j=2 pair=1:0 count=13716
endhist q=3 n=10 j=2 pair=1:1 count=2376
endhist q=3 n=10 j=2 pair=1:2 count=1620
endhist q=3 n=10 j=3 pair=0:0 count=19224
endhist q=3 n=10 j=3 pair=0:1 count=6048
endhist q=3 n=10 j=3 pair=1:0 count=6048
endhist q=3 n=10 j=3 pair=1:1 count=2160
endhist q=3 n=10 j=3 pair=1:2 count=1944
endhist q=3 n=10 j=4 pair=0:0 count=6264
endhist q=3 n=10 j=4 pair=0:1 count=216
endhist q=3 n=10 j=4 pair=1:0 count=216
endhist q=3 n=10 j=4 pair=1:1 count=108
endhist q=3 n=10 j=4 pair=1:2 count=108
endhist q=3 n=10 j=5 pair=0:0 count=972
```

### raw_4.txt

```text
q=4 n=9 classes=57 structures=57 linear=6 nonlinear=51 completed=57 capped=0 embeddings=21600 nullity1=20448 valid=20448 validlinear=5472 validglobal=17280 validgloballinear=3456 embclasses=57 validclasses=51 validlinearclasses=6 minnullity=1 maxpath=4 paths=2:164160,3:41472,4:2304,5:0,6:0,7:0,8:0,9:0, zero=2:88704,3:29952,4:2304,5:0,6:0,7:0,8:0,9:0, eligible=4:2304/2304,5:0/0,6:0/0,7:0/0,8:0/0,9:0/0, signatures=0 hit=0
endhist q=4 n=9 j=2 pair=0:0 count=88704
endhist q=4 n=9 j=2 pair=0:1 count=21312
endhist q=4 n=9 j=2 pair=1:0 count=21312
endhist q=4 n=9 j=2 pair=1:1 count=9920
endhist q=4 n=9 j=2 pair=1:2 count=11456
endhist q=4 n=9 j=2 pair=1:3 count=11456
endhist q=4 n=9 j=3 pair=0:0 count=29952
endhist q=4 n=9 j=3 pair=0:1 count=5760
endhist q=4 n=9 j=3 pair=1:0 count=5760
endhist q=4 n=9 j=4 pair=0:0 count=2304
q=4 n=10 classes=810 structures=810 linear=60 nonlinear=750 completed=810 capped=0 embeddings=511176 nullity1=398880 valid=398880 validlinear=48096 validglobal=271584 validgloballinear=27936 embclasses=810 validclasses=666 validlinearclasses=60 minnullity=1 maxpath=5 paths=2:3650400,3:1528416,4:302976,5:43200,6:0,7:0,8:0,9:0,10:0, zero=2:2604672,3:914688,4:223488,5:43200,6:0,7:0,8:0,9:0,10:0, eligible=4:302976/223488,5:43200/43200,6:0/0,7:0/0,8:0/0,9:0/0,10:0/0, signatures=0 hit=0
endhist q=4 n=10 j=2 pair=0:0 count=2604672
endhist q=4 n=10 j=2 pair=0:1 count=465984
endhist q=4 n=10 j=2 pair=1:0 count=465984
endhist q=4 n=10 j=2 pair=1:1 count=45728
endhist q=4 n=10 j=2 pair=1:2 count=34016
endhist q=4 n=10 j=2 pair=1:3 count=34016
endhist q=4 n=10 j=3 pair=0:0 count=914688
endhist q=4 n=10 j=3 pair=0:1 count=248832
endhist q=4 n=10 j=3 pair=1:0 count=248832
endhist q=4 n=10 j=3 pair=1:1 count=44768
endhist q=4 n=10 j=3 pair=1:2 count=35648
endhist q=4 n=10 j=3 pair=1:3 count=35648
endhist q=4 n=10 j=4 pair=0:0 count=223488
endhist q=4 n=10 j=4 pair=0:1 count=30528
endhist q=4 n=10 j=4 pair=1:0 count=30528
endhist q=4 n=10 j=4 pair=1:1 count=9984
endhist q=4 n=10 j=4 pair=1:2 count=4224
endhist q=4 n=10 j=4 pair=1:3 count=4224
endhist q=4 n=10 j=5 pair=0:0 count=43200
```

### raw_5.txt

```text
q=5 n=9 classes=57 structures=57 linear=6 nonlinear=51 completed=57 capped=0 embeddings=159504 nullity1=137400 valid=137400 validlinear=29400 validglobal=127800 validgloballinear=23400 embclasses=57 validclasses=51 validlinearclasses=6 minnullity=1 maxpath=4 paths=2:1112400,3:288000,4:16200,5:0,6:0,7:0,8:0,9:0, zero=2:633600,3:194400,4:16200,5:0,6:0,7:0,8:0,9:0, eligible=4:16200/16200,5:0/0,6:0/0,7:0/0,8:0/0,9:0/0, signatures=0 hit=0
endhist q=5 n=9 j=2 pair=0:0 count=633600
endhist q=5 n=9 j=2 pair=0:1 count=151200
endhist q=5 n=9 j=2 pair=1:0 count=151200
endhist q=5 n=9 j=2 pair=1:1 count=39400
endhist q=5 n=9 j=2 pair=1:2 count=45400
endhist q=5 n=9 j=2 pair=1:3 count=45400
endhist q=5 n=9 j=2 pair=1:4 count=46200
endhist q=5 n=9 j=3 pair=0:0 count=194400
endhist q=5 n=9 j=3 pair=0:1 count=46800
endhist q=5 n=9 j=3 pair=1:0 count=46800
endhist q=5 n=9 j=4 pair=0:0 count=16200
q=5 n=10 classes=810 structures=810 linear=60 nonlinear=750 completed=810 capped=0 embeddings=6085932 nullity1=4468500 valid=4468500 validlinear=499500 validglobal=3787500 validgloballinear=397500 embclasses=810 validclasses=669 validlinearclasses=60 minnullity=1 maxpath=5 paths=2:40741800,3:16982400,4:3424800,5:462600,6:0,7:0,8:0,9:0,10:0, zero=2:29542800,3:10483200,4:2377200,5:462600,6:0,7:0,8:0,9:0,10:0, eligible=4:3424800/2377200,5:462600/462600,6:0/0,7:0/0,8:0/0,9:0/0,10:0/0, signatures=0 hit=0
endhist q=5 n=10 j=2 pair=0:0 count=29542800
endhist q=5 n=10 j=2 pair=0:1 count=4996200
endhist q=5 n=10 j=2 pair=1:0 count=4996200
endhist q=5 n=10 j=2 pair=1:1 count=338600
endhist q=5 n=10 j=2 pair=1:2 count=287200
endhist q=5 n=10 j=2 pair=1:3 count=287200
endhist q=5 n=10 j=2 pair=1:4 count=293600
endhist q=5 n=10 j=3 pair=0:0 count=10483200
endhist q=5 n=10 j=3 pair=0:1 count=2682000
endhist q=5 n=10 j=3 pair=1:0 count=2682000
endhist q=5 n=10 j=3 pair=1:1 count=281800
endhist q=5 n=10 j=3 pair=1:2 count=271800
endhist q=5 n=10 j=3 pair=1:3 count=271800
endhist q=5 n=10 j=3 pair=1:4 count=309800
endhist q=5 n=10 j=4 pair=0:0 count=2377200
endhist q=5 n=10 j=4 pair=0:1 count=410400
endhist q=5 n=10 j=4 pair=1:0 count=410400
endhist q=5 n=10 j=4 pair=1:1 count=47800
endhist q=5 n=10 j=4 pair=1:2 count=38400
endhist q=5 n=10 j=4 pair=1:3 count=38400
endhist q=5 n=10 j=4 pair=1:4 count=102200
endhist q=5 n=10 j=5 pair=0:0 count=462600
```

### enum_3.txt

```text
enum 9 2,4,4 leaves=0 classes=0
enum 9 3,3,4 leaves=624 classes=19
enum 9 3,4,3 leaves=894 classes=19
enum 9 4,2,4 leaves=0 classes=0
enum 9 4,3,3 leaves=1194 classes=19
enum 9 4,4,2 leaves=0 classes=0
enum 10 3,3,5 leaves=198 classes=5
enum 10 3,4,4 leaves=18232 classes=265
enum 10 3,5,3 leaves=384 classes=5
enum 10 4,3,4 leaves=23452 classes=265
enum 10 4,4,3 leaves=29426 classes=265
enum 10 5,3,3 leaves=960 classes=5
```

### enum_4.txt

```text
enum 9 2,4,4 leaves=0 classes=0
enum 9 3,3,4 leaves=624 classes=19
enum 9 3,4,3 leaves=894 classes=19
enum 9 4,2,4 leaves=0 classes=0
enum 9 4,3,3 leaves=1194 classes=19
enum 9 4,4,2 leaves=0 classes=0
enum 10 3,3,5 leaves=198 classes=5
enum 10 3,4,4 leaves=18232 classes=265
enum 10 3,5,3 leaves=384 classes=5
enum 10 4,3,4 leaves=23452 classes=265
enum 10 4,4,3 leaves=29426 classes=265
enum 10 5,3,3 leaves=960 classes=5
```

### enum_5.txt

```text
enum 9 2,4,4 leaves=0 classes=0
enum 9 3,3,4 leaves=624 classes=19
enum 9 3,4,3 leaves=894 classes=19
enum 9 4,2,4 leaves=0 classes=0
enum 9 4,3,3 leaves=1194 classes=19
enum 9 4,4,2 leaves=0 classes=0
enum 10 3,3,5 leaves=198 classes=5
enum 10 3,4,4 leaves=18232 classes=265
enum 10 3,5,3 leaves=384 classes=5
enum 10 4,3,4 leaves=23452 classes=265
enum 10 4,4,3 leaves=29426 classes=265
enum 10 5,3,3 leaves=960 classes=5
```

### witness_3.txt

```text
first keim q 3 linear 1 n 9 points 4,6,0,1,11,8,7,9,10,2, terms 0,3,6;0,4,7;0,5,9;1,3,7;1,4,9;1,5,8;2,3,9;2,4,8;2,5,6; lambda 2,1,0,2,1,0,1,2,0,1,2,0,1,2,0,1,2,0,2,1,0,2,1,0,2,1,0, path  value -1
path witness q 3 linear 0 n 9 points 4,0,6,8,1,11,3,2,12,7, terms 0,4,9;0,5,6;1,3,9;1,4,7;1,5,8;2,3,6;2,4,8;2,5,7;2,5,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,0,2,1,0, path 0,1,5,2, value -1
first keim q 3 linear 0 n 10 points 4,2,0,1,5,8,7,0,2,9,4, terms 0,3,6;0,4,7;0,5,8;1,3,7;1,4,9;1,5,10;2,3,8;2,4,10;2,5,6;2,5,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,0,2,1,0, path  value -1
path witness q 3 linear 0 n 10 points 4,0,5,1,8,10,3,7,2,12,1, terms 0,3,7;0,4,9;0,5,10;1,3,8;1,5,9;1,6,10;2,4,10;2,5,8;2,6,7;2,6,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,2,0,2,1,0, path 7,3,0,8, value -1
path witness q 3 linear 0 n 10 points 4,11,0,1,8,7,3,7,2,1,9, terms 0,3,7;0,5,9;0,6,10;1,4,9;1,5,8;1,6,10;2,3,8;2,4,7;2,5,10;2,6,9; lambda 0,0,0,0,0,0,0,2,1,0,0,0,0,0,0,0,1,2,0,0,0,0,0,0,0,0,0,0,0,0, path 3,7,0,6,4, value -1
```

### witness_4.txt

```text
first keim q 4 linear 0 n 9 points 5,8,0,1,4,10,9,12,15,3, terms 0,3,6;0,4,7;0,5,8;1,3,7;1,4,8;1,5,9;2,3,9;2,4,9;2,5,6; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,0,1,1,0,1,0,0,0, path  value -1
path witness q 4 linear 0 n 9 points 5,0,6,10,1,16,18,2,14,9, terms 0,4,9;0,5,6;1,3,9;1,4,7;1,5,8;2,3,6;2,4,8;2,5,7;2,5,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,1,1,0, path 0,1,5,2, value -1
first keim q 4 linear 0 n 10 points 5,2,0,1,8,10,9,0,2,11,5, terms 0,3,6;0,4,7;0,5,8;1,3,7;1,4,9;1,5,10;2,3,8;2,4,10;2,5,6;2,5,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,1,1,0, path  value -1
path witness q 4 linear 0 n 10 points 5,20,10,1,14,0,13,9,8,19,6, terms 0,3,7;0,4,9;0,5,10;1,3,8;1,5,9;1,6,10;2,4,10;2,5,7;2,6,8;2,6,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1,0,1,1,0, path 7,0,3,8, value -1
path witness q 4 linear 0 n 10 points 5,18,0,1,13,10,8,9,2,15,6, terms 0,3,7;0,5,9;0,6,10;1,4,8;1,5,10;1,6,9;2,3,8;2,4,9;2,5,7;2,6,10; lambda 0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,1, path 7,3,6,0,8, value -1
```

### witness_5.txt

```text
first keim q 5 linear 0 n 9 points 6,10,0,1,5,12,11,15,18,3, terms 0,3,6;0,4,7;0,5,8;1,3,7;1,4,8;1,5,9;2,3,9;2,4,9;2,5,6; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,4,0,1,1,0,4,0,0,0, path  value -1
path witness q 5 linear 0 n 9 points 6,0,10,12,1,17,28,2,20,11, terms 0,4,9;0,5,6;1,3,9;1,4,7;1,5,8;2,3,6;2,4,8;2,5,7;2,5,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,4,0,4,1,0, path 0,1,5,2, value -1
first keim q 5 linear 0 n 10 points 6,2,0,1,7,12,11,0,2,13,6, terms 0,3,6;0,4,7;0,5,8;1,3,7;1,4,9;1,5,10;2,3,8;2,4,10;2,5,6;2,5,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,4,0,4,1,0, path  value -1
path witness q 5 linear 0 n 10 points 6,23,12,1,17,0,16,11,8,25,7, terms 0,3,7;0,4,9;0,5,10;1,3,8;1,5,9;1,6,10;2,4,10;2,5,7;2,6,8;2,6,9; lambda 0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,4,0,4,1,0, path 7,0,3,8, value -1
path witness q 5 linear 0 n 10 points 6,22,0,1,16,12,10,11,2,18,7, terms 0,3,7;0,5,9;0,6,10;1,4,8;1,5,10;1,6,9;2,3,8;2,4,9;2,5,7;2,6,10; lambda 0,0,0,0,0,0,0,4,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1,4, path 7,3,6,0,8, value -1
```

### matches_3.txt

```text
```

### matches_4.txt

```text
```

### matches_5.txt

```text
```

### enum_check_raw.txt

```text
9 2,4,4 first=0 second=0 equal=1
9 3,3,4 first=19 second=19 equal=1
9 3,4,3 first=19 second=19 equal=1
9 4,2,4 first=0 second=0 equal=1
9 4,3,3 first=19 second=19 equal=1
9 4,4,2 first=0 second=0 equal=1
10 3,3,5 first=5 second=5 equal=1
10 3,4,4 first=265 second=265 equal=1
10 3,5,3 first=5 second=5 equal=1
10 4,3,4 first=265 second=265 equal=1
10 4,4,3 first=265 second=265 equal=1
10 5,3,3 first=5 second=5 equal=1
```

### enum_check_stderr.txt

```text
enum 9 2,4,4 leaves=0 classes=0
enum 9 3,3,4 leaves=624 classes=19
enum 9 3,4,3 leaves=894 classes=19
enum 9 4,2,4 leaves=0 classes=0
enum 9 4,3,3 leaves=1194 classes=19
enum 9 4,4,2 leaves=0 classes=0
enum 10 3,3,5 leaves=198 classes=5
enum 10 3,4,4 leaves=18232 classes=265
enum 10 3,5,3 leaves=384 classes=5
enum 10 4,3,4 leaves=23452 classes=265
enum 10 4,4,3 leaves=29426 classes=265
enum 10 5,3,3 leaves=960 classes=5
```

### check_raw.txt

```text
q 3 single {'n': 9, 'm': 9, 'rankN': 9, 'P': (6, 6, 5), 'W': 17, 'U': 26, 'QmodW': 9} path [] all_path_lambda_zero True
q 3 single {'n': 9, 'm': 9, 'rankN': 9, 'P': (6, 6, 5), 'W': 17, 'U': 26, 'QmodW': 9, 'm0': 5, 'U0': 13} path [0, 1, 5, 2] all_path_lambda_zero True
q 3 SELF_GLUE {'n': 14, 'm': 13, 'rankN': 15, 'P': (9, 9, 7), 'W': 25, 'U': 37, 'QmodW': 12, 'm0': 5, 'U0': 13} path [0, 1, 5, 2]
q 3 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 7, 5), 'W': 19, 'U': 29, 'QmodW': 10} path [] all_path_lambda_zero True
q 3 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 6, 6), 'W': 19, 'U': 29, 'QmodW': 10, 'm0': 5, 'U0': 13} path [7, 3, 0, 8] all_path_lambda_zero False
q 3 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 6, 6), 'W': 19, 'U': 29, 'QmodW': 10, 'm0': 6, 'U0': 16} path [3, 7, 0, 6, 4] all_path_lambda_zero True
q 4 single {'n': 9, 'm': 9, 'rankN': 9, 'P': (6, 6, 5), 'W': 17, 'U': 26, 'QmodW': 9} path [] all_path_lambda_zero True
q 4 single {'n': 9, 'm': 9, 'rankN': 9, 'P': (6, 6, 5), 'W': 17, 'U': 26, 'QmodW': 9, 'm0': 5, 'U0': 13} path [0, 1, 5, 2] all_path_lambda_zero True
q 4 SELF_GLUE {'n': 14, 'm': 13, 'rankN': 15, 'P': (9, 9, 7), 'W': 25, 'U': 37, 'QmodW': 12, 'm0': 5, 'U0': 13} path [0, 1, 5, 2]
q 4 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 7, 5), 'W': 19, 'U': 29, 'QmodW': 10} path [] all_path_lambda_zero True
q 4 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 6, 6), 'W': 19, 'U': 29, 'QmodW': 10, 'm0': 5, 'U0': 13} path [7, 0, 3, 8] all_path_lambda_zero False
q 4 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 6, 6), 'W': 19, 'U': 29, 'QmodW': 10, 'm0': 6, 'U0': 16} path [7, 3, 6, 0, 8] all_path_lambda_zero True
q 5 single {'n': 9, 'm': 9, 'rankN': 9, 'P': (6, 6, 5), 'W': 17, 'U': 26, 'QmodW': 9} path [] all_path_lambda_zero True
q 5 single {'n': 9, 'm': 9, 'rankN': 9, 'P': (6, 6, 5), 'W': 17, 'U': 26, 'QmodW': 9, 'm0': 5, 'U0': 13} path [0, 1, 5, 2] all_path_lambda_zero True
q 5 SELF_GLUE {'n': 14, 'm': 13, 'rankN': 15, 'P': (9, 9, 7), 'W': 25, 'U': 37, 'QmodW': 12, 'm0': 5, 'U0': 13} path [0, 1, 5, 2]
q 5 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 7, 5), 'W': 19, 'U': 29, 'QmodW': 10} path [] all_path_lambda_zero True
q 5 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 6, 6), 'W': 19, 'U': 29, 'QmodW': 10, 'm0': 5, 'U0': 13} path [7, 0, 3, 8] all_path_lambda_zero False
q 5 single {'n': 10, 'm': 10, 'rankN': 10, 'P': (7, 6, 6), 'W': 19, 'U': 29, 'QmodW': 10, 'm0': 6, 'U0': 16} path [7, 3, 6, 0, 8] all_path_lambda_zero True
```

## 9. Prüfsummen (SHA-256)

- `1227bd89c17e918bedcd13c01a7c40b10da41721df9da7b2228b0b89e0fd29d7  g1.cpp`
- `dac3bc2965818aee348aff4a27cea09db92c797f4cf50d67037ee73d0714bc0b  enum_check.cpp`
- `8dc559a2127dd1e4278505b071ae411ede884f4f4a941fe82c13570b3ad86575  check.py`
- `d40cd5322133c745023a5bc23fd9dadd55a960026a74cc2890dc016690e9b295  raw_3.txt`
- `c1c7046b7cf8d52dc1a71db580712a40a1a9a03594be898919382328f6e25af1  raw_4.txt`
- `cf678d49ddfe747c024486dc55c136d04521be88f01ab45dc096a3a31d315e40  raw_5.txt`
- `1814a41e3bf48a1fdff6c8bd270e14492f5509e3ac4883ed44135920b6e1c548  enum_3.txt`
- `1814a41e3bf48a1fdff6c8bd270e14492f5509e3ac4883ed44135920b6e1c548  enum_4.txt`
- `1814a41e3bf48a1fdff6c8bd270e14492f5509e3ac4883ed44135920b6e1c548  enum_5.txt`
- `3ff1a4ee8167f6df1e1f6fbf5823b14dac0554cbc0515c9da0675c0d82c472b0  witness_3.txt`
- `b9793d040deab0ece78fd06a435356e042c1ae47999f834d87ab9a1d795be0a6  witness_4.txt`
- `bb95133e1f321984cc837742818990444911cc96cac9d929b97c9fa51c62374c  witness_5.txt`
- `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  matches_3.txt`
- `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  matches_4.txt`
- `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  matches_5.txt`
- `ec33f3590be3a34d8b580f8b62e00a94a404692411adc05640aa8679355797d6  enum_check_raw.txt`
- `1814a41e3bf48a1fdff6c8bd270e14492f5509e3ac4883ed44135920b6e1c548  enum_check_stderr.txt`
- `be38af32b1d9ee65277394c86824680a984c0513aea982771c12fb873dbc4b7f  check_raw.txt`

**Schluss:** G1 in der beschriebenen Klasse beendet. Kein 64er; beste Zielverklebung Rang 37. Keine Repo-Änderung.
