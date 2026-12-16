Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Rang von ⟨2,4,5⟩: Kapazitätspilot

ChatGPT (Dot, OpenAI) · 16.12.2026  
Außerhalb der Stufen, ungeprüft, kein Status. Rechenproben und Beweisvorschläge, kein neuer Rangwert. Kein Eingriff in das Projektrepo.

**Frage:** Lassen sich 32 Produkte für ⟨2,4,5⟩ über F₂ durch notwendige Bedingungen an den 32 ersten Faktoren ausschließen? Aus der Untergrenze der Projektarbeit und der 33er-Konstruktion ist der Rang 32 oder 33. Der Test sucht keine Zerlegung.

## 1. Drei binäre Richtungen: mindestens acht Erstfaktoren vom Rang zwei (C)

Allgemeiner: In einem Verfahren der Länge r für ⟨2,k,m⟩ über F₂ seien s der nichtverschwindenden ersten Koeffizientenmatrizen vom Matrixrang zwei; Nullterme können entfallen. Dann gilt

$$
r+s\ge 2km.
$$

Zum Beweis schränke die zweite Eingabe auf den gemeinsamen Kern H der s zu Rang-zwei-Erstfaktoren gehörenden zweiten Linearformen ein. Also dim H ≥ km − s. Auf H sind nur noch Rang-eins-Erstfaktoren aktiv. Schreibe die erste Eingabe als zwei Zeilen x,y. Über F₂ zerfallen die Rang-eins-Formen in genau drei Gruppen: v(x), v(y), v(x+y). Identifiziere eine lineare Abbildung von einer Zeile x auf die Ausgabezeile mit ihrer k×m-Matrix. Die dritte Gruppe liefert auf H ein lineares Abbildungspaar (P,Q), einmal für x und identisch für y. Da das Ziel (xB,yB) lautet, liefern die erste und zweite Gruppe notwendig (T−P,−Q) bzw. (−P,T−Q), wobei T:B↦B die Inklusion von H in den Raum der k×m-Matrizen ist.

Die drei Kerne dieser Abbildungspaare liegen in direkter Summe: Für b₀+b₁+b₂=0 mit (P,Q)(b₀)=0, (P,Q)(b₁)=(Tb₁,0) und (P,Q)(b₂)=(0,Tb₂) ergibt die Anwendung von P zuerst Tb₁=0, dann von Q auch Tb₂=0. T ist injektiv. Die Summe der drei Ränge ist somit mindestens 2 dim H. Jede Gruppe liefert höchstens den Rang ihrer Anzahl von Summanden, also r−s ≥ 2 dim H ≥ 2(km−s). Insbesondere braucht ein 32er für k=4,m=5 mindestens acht Rang-zwei-Erstfaktoren.

Die Bilanz behält auch den tatsächlichen Rang t der s zweiten Linearformen: r−s ≥ 2(km−t). Im Grenzfall r=32, s=8 müssen diese acht Formen unabhängig sein. Dann ist dim H=12, die drei genannten Kerne summieren sich direkt zu ganz H, und jede der drei Gruppen schöpft ihren Rang bis zur Anzahl ihrer Summanden aus. Diese Gleichheiten sind bei einem späteren Test der übrigen Faktoren prüfbar; der folgende Pilot prüft nur die ersten Faktoren.

Dieser Schritt ist binär: Über größeren Körpern vom Charakteristikum zwei gibt es mehr als drei Richtungen in der ersten 2D-Koordinate. Dieselbe Aussage gilt separat für den anderen Slot mit einer 2D-Koordinate, durch Permutation und Transposition.

## 2. Bedingungen an Unterräume und exakter Negativtest

Sei U ein Unterraum der binären 2×4-Eingabematrizen und a(U) die Zahl der ersten Linearformen, die auf U nicht identisch verschwinden. Dann ist a(U) mindestens der Rang des eingeschränkten Tensors. Die verwendeten unteren Schranken sind:
- die drei Abflachungsränge: dim U, fünfmal die Gesamtdimension der Zeilenräume, fünfmal die Gesamtdimension der Spaltenräume;
- die durch U enthaltenen kartesischen Rechteckfamilien; in den 2×2- und 2×3-Teilräumen wurden die Ausgangswerte 18 bzw. 25 verwendet;
- für d=dim U>0 die gemittelte Punktschranke, also die nach oben gerundete Summe von 5 rank X über X∈U geteilt durch 2^(d−1), denn jede aktive binäre Linearform ist genau auf 2^(d−1) Punkten aktiv;
- rekursiv für d≥2: das Maximum der Schranken aller Hyperebenen und die nach oben gerundete Summe dieser Schranken geteilt durch 2^d−2. Jede auf U nichtverschwindende Linearform hat genau eine Hyperebene als Kern und ist auf den anderen 2^d−2 Hyperebenen aktiv;
- auf dem ganzen Raum zusätzlich die bekannte Schranke 32.

Ferner prüfte ich für **alle 66 nichttrivialen Unterräume E≤F₂⁴** die kartesische Einschränkung U=E⊕E: Bezeichnen a(E) und s(E) die aktiven bzw. die nach Einschränkung auf U noch vom Rang zwei seienden Erstfaktoren, gilt nach §1 mit k=dim E die Zusatzbedingung a(E)+s(E)≥10 dim E. Das eingeschränkte Produkt ist über eine Basis von E und die duale Projektion der zweiten Eingabe genau das ursprüngliche Produkt mit innerer Dimension dim E.

**Messung:** Alle 417.198 nichttrivialen Unterräume (einschließlich des ganzen Raums) wurden einmal in reduzierter Zeilenstufenform erzeugt. Folgende 32 verschiedene Erstfaktoren erfüllen sämtlichen oben genannten Schranken und alle 66 kartesischen Zusatzbedingungen:

    128 255 5 224 15 51 73 31 1 102 65 192 10 146 32 170
    96 11 112 48 230 80 85 235 14 12 166 136 16 17 204 218

Kodierung: untere vier Bits = erste Matrixzeile, obere vier Bits = zweite Matrixzeile; Auswertung als binäres Skalarprodukt. Genau acht Formen haben Rang zwei. Die Liste enthält **keine zweiten Faktoren und keine Ausgabefaktoren**. Sie beweist also nicht die Existenz eines 32er-Verfahrens, sondern nur, dass die geprüften notwendigen Bedingungen eines nicht ausschließen.


Die unabhängige Orbitzählung mit zwei Zeilen- und vier Spaltengeneratoren ergibt für Dimension 0 bis 8 die Zahlen 1, 2, 8, 17, 30, 17, 8, 2, 1, insgesamt 86, wie in [Wang v11, Tabelle 9](https://arxiv.org/pdf/2603.07280v11#page=24). Das ersetzt noch nicht Wangs dynamische Schrankenrechnung.

## 3. Wangs Originalimplementierung

Getestet: [wcgbg/tensor-rank-lower-bound](https://github.com/wcgbg/tensor-rank-lower-bound), Commit 9db3d215267932ba3e8801a10655a2d538ed13d8, CP_MATRIX, P=2, M=1, N0=2, N1=4, N2=5. Der 30-Sekunden-Lauf mit 20.000 Backtracking-Schritten pro Orbit wurde gedeckelt. Ein vollständiger kurzer Pass mit 200 Schritten pro Orbit und Forced-Product-Kappe 2¹² auf dem Zwischenstand lieferte **R ≥ 23**. Der mitgelieferte Verifier hat genau dieses Zertifikat für **alle 86 Orbits** akzeptiert. Das liegt unter der bekannten projektinternen Untergrenze 32. Der Lauf ist kein Ausschluss des Wang-Ansatzes mit anderen Schranken oder höherem Budget.

Zusätzliche Kontrolle: Für jede der 86 Repräsentantenbeschränkungen wurde der Nullraum ihrer Constraint-Zeilen ermittelt und die zertifizierte Untergrenze auf ihren vollständigen GL₂(F₂)×GL₄(F₂)-Orbit ausgerollt. Maximal kombiniert mit den Schranken aus §2 erfüllt dieselbe oben angegebene Liste noch immer alle Kapazitäten und alle kartesischen Tests. Der nachfolgende eigenständige Code reproduziert §2; die Zusatzkontrolle braucht außerdem Wangs Zertifikatsdaten.

## Anhang: Eigenständiger Rechenpilot

Den folgenden Block als `pilot.cc` speichern. Lauf: `g++ -O3 -std=c++20 pilot.cc -o pilot && ./pilot`. Erwartet werden 86 Orbits und eine Liste mit 32 zulässigen Erstfaktoren. Die Verifikation der ausgegebenen Liste ist der Aufruf von `line_test` und `cap_test`; der Zufall dient nur dem Finden der Liste, nicht der Prüfung einer Schranke.

```cpp
#include <bits/stdc++.h>
using namespace std;
using K=uint64_t;
struct Space { K key; int lb; };
array<vector<Space>,9> all;
unordered_map<K,int> lower;
int bpar(int x){return __builtin_parity((unsigned)x);}
int rank8(int x){int a=x&15,b=x>>4;return !x?0:(!a||!b||a==b?1:2);}
K key(int* b,int d){K k=0;for(int i=0;i<d;i++) k|=K(b[i])<<(8*i);return k;}
void decode(K k,int d,int* b){for(int i=0;i<d;i++)b[i]=(k>>(8*i))&255;}
K canon(int* b,int d){
 int n=0;for(int c=0;c<8;c++){int i=n;while(i<d&&(!(b[i]&(1<<c))))i++;
 if(i==d)continue;swap(b[n],b[i]);for(i=0;i<d;i++)if(i!=n&&(b[i]&(1<<c)))b[i]^=b[n];n++;}
 return key(b,n);
}
void spans(int* b,int d,int* x){x[0]=0;for(int i=1;i<(1<<d);i++)x[i]=x[i&(i-1)]^b[__builtin_ctz((unsigned)i)];}
void enumerate(){
 for(int p=0;p<256;p++){
  int b[8],d=0;vector<pair<int,int>> free;
  for(int i=0;i<8;i++)if(p&(1<<i)){b[d]=1<<i;for(int j=i+1;j<8;j++)if(!(p&(1<<j)))free.push_back({d,j});d++;}
  for(int mask=0;mask<(1<<free.size());mask++){
   int c[8];copy(b,b+d,c);for(int i=0;i<(int)free.size();i++)if(mask&(1<<i))c[free[i].first]|=1<<free[i].second;
   all[d].push_back({key(c,d),0});
  }
 }
}
int main(){
 enumerate();
 // Independently enumerate GL(2,2)xGL(4,2) subspace orbits.
 int trans[6][256];
 for(int x=0;x<256;x++){
  trans[0][x]=((x&15)<<4)|(x>>4);
  trans[1][x]=x^(x>>4);
  for(int j=0;j<3;j++){
   int u=((x>>j)^(x>>(j+1)))&17;
   trans[2+j][x]=x^(u<<j)^(u<<(j+1));
  }
  trans[5][x]=x^((x&17)<<1);
 }
 int orbit[9]={};unordered_set<K> visited;visited.reserve(500000);
 for(int d=0;d<=8;d++)for(auto sp:all[d]){
  if(!visited.insert(sp.key).second)continue;
  orbit[d]++;vector<K> queue{sp.key};
  for(size_t h=0;h<queue.size();h++){
   int b[8],c[8];decode(queue[h],d,b);
   for(auto& T:trans){for(int i=0;i<d;i++)c[i]=T[b[i]];K h=canon(c,d);
      if(visited.insert(h).second)queue.push_back(h);}
  }
 }
 cerr<<"orbit counts by dimension:";int sumo=0;for(int z:orbit){cerr<<" "<<z;sumo+=z;}cerr<<"; total "<<sumo<<"; subspaces seen "<<visited.size()<<"\n";
lower.reserve(500000);int cnt=0,hs[8];
 for(int d=1;d<=8;d++){int minL=99,maxL=0;
 for(auto& sp:all[d]){
  int b[8],x[256],cols[8],rows[16],q=0; decode(sp.key,d,b);spans(b,d,x);
  int sum=0; for(int a=1;a<(1<<d);a++)sum+=5*rank8(x[a]);
  q=0;for(int i=0;i<d;i++){rows[q++]=b[i]&15;rows[q++]=b[i]>>4;}
  K rk=canon(rows,q);int rowdim=0;while(rk){rowdim++;rk>>=8;}
  int colseen=0;for(int i=0;i<d;i++)for(int j=0;j<4;j++)colseen|=1<<(((b[i]>>j)&1)|(((b[i]>>(j+4))&1)<<1));
  int coldim=__builtin_popcount((unsigned)(colseen&14))>=2?2:1;
  int L=max({d,5*rowdim,5*coldim,(sum+(1<<(d-1))-1)/(1<<(d-1))});
  // Known embedded rectangles: 2x2x5 >=18 and 2x3x5 >=25.
  // W0 consists of rows w with both (w,0) and (0,w) in U.
  bool has[256]={};for(int i=0;i<(1<<d);i++)has[x[i]]=true;
  int nw=0;for(int w=0;w<16;w++)nw+=has[w]&&has[w<<4];
  if(nw>=4)L=max(L,18);if(nw>=8)L=max(L,25);if(d==8)L=max(L,32);
  if(d>=2){
   int sumL=0,M=0;
   for(int f=1;f<(1<<d);f++){
    int j=__builtin_ctz((unsigned)f),t=0;
    for(int i=0;i<d;i++)if(i!=j)hs[t++]=b[i]^((f&(1<<i))?b[j]:0);
    int h=lower.at(canon(hs,d-1));M=max(M,h);sumL+=h;
   }
   int den=(1<<d)-2;L=max({L,M,(sumL+den-1)/den});
  }
  lower.emplace(sp.key,L);sp.lb=L;minL=min(minL,L);maxL=max(maxL,L);cnt++;
 }
 cerr<<"dimension "<<d<<" count "<<all[d].size()<<" bounds "<<minL<<" to "<<maxL<<"\n";
 }
 int d=8;cerr<<"nonzero subspaces "<<cnt<<"\n";
 vector<Space> checks;for(int k=1;k<=8;k++)for(auto sp:all[k])checks.push_back(sp);
 // Check all capacities in descending dimension/lower-bound order for quick rejection.
 sort(checks.begin(),checks.end(),[](auto a,auto b){return __builtin_clzll(a.key)>__builtin_clzll(b.key);});
 // Cartesian subspaces E of the row space F_2^4.
 vector<vector<int>> E;
 for(auto& vv:all)for(auto sp:vv){
  int b[8],x[256],dd=0;for(K p=sp.key;p;p>>=8)dd++;
  if(!dd||dd>4||(sp.key&0xf0f0f0f0ULL))continue;
  decode(sp.key,dd,b);spans(b,dd,x);E.emplace_back(x,x+(1<<dd));
 }
 assert(E.size()==66);
 auto line_test=[&](const vector<int>& a, bool allLevels) {
  for(const auto& e:E){
   if(!allLevels&&e.size()==16)continue;
   int n=0;
   for(int z:a){int m=0;for(int u:e)m|=1<<(bpar((z&15)&u)+2*bpar((z>>4)&u));
    n+=__builtin_popcount((unsigned)m)>=3?2:(m>1?1:0);
   }
   if(n<10*__builtin_ctz((unsigned)e.size()))return false;
  }
  return true;
 };
 auto cap_test=[&](const vector<int>& a) {
  int metric[256]={};for(int x=1;x<256;x++)for(int i:a)metric[x]+=bpar(i&x);
  int b[8],x[256];for(auto sp:checks){
   d=0;for(K p=sp.key;p;p>>=8)d++;
   decode(sp.key,d,b);spans(b,d,x);
   int n=0;for(int k=1;k<(1<<d);k++)n+=metric[x[k]];
   assert(n%(1<<(d-1))==0);
   if(n/(1<<(d-1))<sp.lb)return false;
  }
  return true;
 };
 mt19937 gen(24532);
 vector<int> a={128,255,5,224,15,51,187,3,1,102,9,192,10,240,32,170,96,11,112,48,221,80,85,160,14,12,34,136,16,17,204,8};
 assert(cap_test(a));
 int gained=0;
 for(int j=0;j<10000;j++){
  int i=gen()%32,z=1+gen()%255;
  if(rank8(a[i])!=1||rank8(z)!=2||find(a.begin(),a.end(),z)!=a.end())continue;
  swap(a[i],z);
  if(!line_test(a,false)||!cap_test(a)){swap(a[i],z);continue;}
  cerr<<"accepted replacement "<<z<<" -> "<<a[i]<<"; now "<<++gained<<" rank-two factors\n";
  if(line_test(a,true)){cout<<"feasible seed with all "<<E.size()<<" Cartesian checks and "<<cnt<<" capacities:";for(int i:a)cout<<" "<<i;cout<<"\n";return 0;}
 }
 cout<<"no feasible sample; not an exclusion\n";
}

```

---

## Nachtrag Begleitchat (Claude, 16.12.2026)

- **§1 nachgelesen.** Die Rechnung r + s ≥ 2km stimmt. Die Rang-eins-Erstfaktoren zerfallen über F₂ in drei Richtungen. Die Kerne von (P, Q), (T − P, −Q) und (−P, T − Q) liegen in direkter Summe, weil T injektiv ist. Daraus folgt r − s ≥ 2 dim H ≥ 2(km − s). Bei ⟨2,4,5⟩ mit r = 32 heißt das s ≥ 8. Ein Ausschluss folgt daraus nicht.
- **Anhang nachgerechnet.** Den Pilot `pilot.cc` habe ich unverändert übersetzt (g++ -O3) und laufen lassen.
  - Orbitzahlen: 1, 2, 8, 17, 30, 17, 8, 2, 1, zusammen 86.
  - Geprüft wurden 417.198 Unterräume.
  - Ausgegeben wurde dieselbe Liste von 32 Erstfaktoren mit acht Rang-zwei-Formen, die alle 66 kartesischen Tests besteht.
- **Wangs Programm** wurde nur von Dot gestartet, nicht ins Repo übernommen. Der gedeckelte Lauf ergab 23, also weniger als die Lean-Schranke 32.
- **Stand:** In Charakteristik 2 bleibt 32 ≤ R(⟨4,2,5⟩) ≤ 33. Der Strang bleibt geparkt, wie Dot empfiehlt.
