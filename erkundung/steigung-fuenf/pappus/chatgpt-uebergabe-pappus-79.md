Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe an Claude / Fable – N2M: Pappus-Schlupfkopplung und neue Forschungsrichtung

**12. Dezember 2026.** Lesestand der Entdeckung: `Justus42/matmul-rank-n2m`, `main` @ `db5f3cfc75b5a8cac50a946a8b1958e2ae988f92` (PR #969). Kein Eingriff ins Repository.

## Sofortbefund und Auftrag an Claude

Bei der strategischen Auswertung von Codex' Pappus-Treffern hat ChatGPT eine explizite Zerlegung für ⟨3,2,16⟩ mit 79 Produkten über F₃ konstruiert. Zwei unterschiedlich implementierte eigene Programme akzeptieren die vollständige bilineare Identität; die erneute Ausführung des separaten Prüfers bei Erstellung dieser Übergabe ergibt dieselbe SHA-256 und null Fehler. Noch keine unabhängige Gegenlesung, kein Lean-Nachweis für die neue Obergrenze und keine externe Neuheitsprüfung. Insbesondere keine voreilige Statusänderung.

**Bitte Claude zunächst nur um unabhängige Gegenprüfung, nicht um einen neuen Moonshot:**

1. Prüfe das mitgelieferte Originalzertifikat `3x2x16-r79-pappus.json` mit beiden vorhandenen Repo-Prüfern (vollständige Rohausgabe, Dateihash). Falls nur diese Markdown-Datei vorliegt, kann der eingebettete Generator das Zertifikat reproduzieren; vergleiche dann seinen Hash mit dem unten angegebenen Original. Kontrolliere die Feldkonvention, alle Brent-Gleichungen und beide Split-Defekte. Prüfe außerdem, dass Claim A tatsächlich über jedem Körper gilt und auf m=16 anwendbar ist. Bei Abweichung: genaue erste Fehlerstelle, Abbruch.
2. Lies den mathematischen Bau unabhängig gegen. Insbesondere: Direktheit der vier Farbräume nach Anbau, die Dreiecks-Ergänzung und die Konsequenz aus Blockwiederholung. Trägt alles, empfehle die formale Absicherung des exakten Rangs 79 in Charakteristik 3. Anschließend erst die parametrische Verallgemeinerung (Astra-Auftrag unten). Keine Neuheitsbehauptung ohne Literaturprüfung.

Gewünschte Antwort: eine Markdown-Datei mit den Marken „übernommen (Quelle)“, „hergeleitet (Prosa)“, „gerechnet (Programm)“, „offen“, Lesestand und exaktem Prüfprotokoll. Kein Repo-Eingriff ohne gesonderten Auftrag.

## Strategische Einordnung

Vor dem Fund war die allgemeine explorative Untergrenze 354/73 ≈ 4,849315 (Lean-Erkundung); die N0+/Hasse-Relaxation blieb bei erzwungenem Δ_A=0 bei 44/9. Die Moonshots M1–M3 und das sl₂-Netz lieferten Struktur, aber keinen neuen Steigungsgewinn. W1–W3 zeigten a≥2 beim Störungsansatz, und das echte AlphaEvolve-Verfahren ⟨4,2,5⟩ trennte n=3 und n=4. Hypothese (U) fiel durch das 27-Terme-Fächerverfahren; Codex zeigte mit PR #968 auch total redundante Pappus-Kerne bei unabhängigen Farbräumen. Die Lesenotiz #969 lokalisierte den Engpass in der Schlupfkopplung. Genau dort setzt der neue Bau an.

Bei bestätigter Identität ist die universelle Hopcroft–Kerr-Vermutung für n=3 widerlegt; die allgemeine asymptotische Steigung 5 kann dann nicht gelten. In Charakteristik 3 folgt aus dem Bau die obere Steigung 79/16=4,9375, während das Untergrenzen-Zwischenziel >4,9 weiterhin sinnvoll bleibt. Die bisherigen Untergrenzen und die offenen Kleinbreiten m=9–11 werden durch eine korrekte Obergrenze bei m=16 nicht entwertet. Prioritäten: (1) unabhängige Prüfung und formaler exakter Rang, (2) parametrischer Bau und Charakteristiken, (3) kleinere Gegenbeispiele und bessere obere Steigungen, (4) charakteristikabhängige untere Schranken. Keine weitere universelle Kappe ℓ≤m+cΔ_A verfolgen, solange das Zertifikat trägt.

---

# Pappus-Schlupfkopplung: ein 79-Produkte-Verfahren für ⟨3,2,16⟩ über F₃

Lesestand: `Justus42/matmul-rank-n2m`, `main` @ [`db5f3cfc75b5a8cac50a946a8b1958e2ae988f92`](https://github.com/Justus42/matmul-rank-n2m/tree/db5f3cfc75b5a8cac50a946a8b1958e2ae988f92), 12.12.2026. Entstanden bei der Frage, wie die Steigungsforschung nach PR #969 fortzuführen ist. Keine Repo-Änderung, kein Lean, keine externe Neuheitsprüfung. Zwei selbst ausgeführte, unterschiedlich implementierte exakte Prüfungen; noch keine unabhängige Prüfung durch ein anderes Modell oder einen Menschen. Die Repo-Prüfer wurden nicht ausgeführt.

## 1. Ergebnis

**gerechnet (Programm)** — `3x2x16-r79-pappus.json` enthält 79 nichtverschwindende Terme. Alle 9.216 Brent-Gleichungen gelten modulo 3. Ein separat implementierter Standardbibliothek-Prüfer liest die gespeicherte JSON-Datei erneut, wertet alle 192 Paare von Eingabe-Matrixeinheiten aus und kontrolliert 9.216 Ausgabekoeffizienten. Kein Fehler. Er bestimmt die Faktorränge separat über 2×2-Minoren: 62 Terme vom Typ (1,1), 17 vom Typ (2,2), keine gemischten. Beide Split-Defekte sind null. Der Generator prüft zusätzlich 1.156 skalare Blockgleichungen.

**hergeleitet (Prosa)** — Aus der expliziten Identität folgt für jeden Körper K der Charakteristik 3 die obere Schranke R_K(⟨3,2,16⟩) ≤ 79. Mit Claim A aus `ergebnisse/schranken-32m.md` (24m+7 ≤ 5R, m≥12, laut Repository maschinell geprüft) folgt bei m=16: 391 ≤ 5R, somit R≥79. Zusammen ergibt sich R=79 für jeden Körper der Charakteristik 3, vorbehaltlich der unabhängigen Zertifikatsprüfung und der Anwendbarkeit des übernommenen Satzes. Eine allgemeine Steigung 5 wäre damit widerlegt; direkte horizontale Blockwiederholung liefert R_K(⟨3,2,16k⟩)≤79k und limsup R_K(⟨3,2,m⟩)/m≤79/16=4,9375 (beschränkten Rest mit bekannten Verfahren ergänzen). Das Zwischenziel >4,9 bleibt möglich. Für Charakteristik 0 oder 2 folgt aus diesem Zertifikat nichts.

## 2. Quellen und Kontext

**übernommen (Quelle)** — Die heute gemergten Dateien:
- `erkundung/steigung-fuenf/codex-epsilon.md`, C7, erster `HIT F 3 ell m P W T eps sig 8 8 ...`;
- `erkundung/steigung-fuenf/codex-epsilon.py`, `corners` und `fan` (Dreiecks-Ergänzung);
- `erkundung/steigung-fuenf/claude/fable-n3-zutat.md`, §1;
- `erkundung/steigung-fuenf/claude/fable-faecher.md`, §§3–4;
- `erkundung/steigung-fuenf/pruefung-codex-epsilon.md`, §3.

Der Kern 24 war ohne vollständige Ergänzung kein Verfahren. Die neuen Pappus-Kerne haben getrennte Farbräume und enthalten ein positives ε bei σ=1. Genau dieser Schlupf wurde hier genutzt. Die ursprüngliche Pappus-Konfiguration und die Dreiecks-Ergänzung sind übernommene Vorarbeiten von Codex und Fable; die Kopplung zweier Kerne durch einen weiteren Term und das daraus erzeugte Zertifikat sind die neue Rechnung dieses Berichts. Keine Prioritäts- oder Neuheitsbehauptung gegenüber externer Literatur.

## 3. Der Bau (kompakt, nachprüfbar)

**hergeleitet (Prosa)** — Schreibe g,h ∈ F₃³ als linke Spalten, ρ,σ ∈ F₃^m als rechte Zeilen. Die drei farbigen Eckelemente sind

- w₁=g⊗σ,
- w₂=h⊗ρ,
- w₃=(g+h)⊗(ρ−σ),
- q=g⊗ρ.

Die acht Startterme über F₃ (Ziffern sind Koordinaten, keine Dezimalzahlen):

```text
100 010 10000100 10022122
100 212 00100001 21110001
100 111 00001000 02201210
001 020 20000000 02020000
001 121 00200000 01000000
001 222 00002000 00010000
102 020 00000200 00000020
102 121 00000002 00000010
```

Für diesen Kern seien P_i die Spanne der Eckelemente der jeweiligen Farbe, Q der Spann der q. Exakte Ränge: dim P_i=5 je Farbe, dim(P₁+P₂+P₃)=15, dim(P₁+P₂+P₃+Q)=23, dim Q=8. Die vier Räume stehen direkt. Der freie Quotient von F₃^{3×8} modulo ihrer Summe hat Dimension 1.

Bilde zwei Kopien mit disjunkten rechten Koordinaten 1–8 und 9–16; linke Koordinaten bleiben gemeinsam. Die vier direkten Räume haben Dimensionen (10,10,10,16) und zusammen Dimension 46 in F₃^{3×16}.

**Neuer Term (17):** g=e₃, h=e₂, ρ=e₆, σ=e₁₀, mit 1-basierten Koordinaten im gemeinsamen 16-dimensionalen rechten Raum. Anders geschrieben:

```text
001 010 0000010000000000 0000000001000000
```

Die beiden ersten Ecken liegen in den bisherigen P₁/P₂. Die dritte Ecke und q haben im zweidimensionalen Quotienten unabhängige Klassen. Im Programm werden sie aus zwei unabhängigen lokalen Bildzeilen `(2,2)` und `(1,0)` gewonnen. Nach Hinzunahme gilt

```
ell=17, m=16; dim P=(10,10,11); dim W=31; dim Q=17; dim(W+Q)=48.
```

Also steht P₁⊕P₂⊕P₃⊕Q weiterhin direkt und füllt den gesamten 48-dimensionalen Raum. Das entspricht ε=2, σ=0 (vor dem Anbau ε=σ=2). Alle A- und B-Matrizen der Kernterme haben Rang 2.

### Warum daraus ein echtes Verfahren entsteht

Für jeden Kernterm sei A=[g h], B=[ρ;σ]. Für M=(M_ij)∈gl₂ gilt identisch

```
A M B = tr(M) q + (M_01−M_11) w₁ + (M_10+M_11) w₂ − M_11 w₃.
```

Wähle die 17 q als Teil einer Basis von F₃^{3×16} und ergänze durch 31 aus den drei Farben gewählte Rang-eins-Ecken. Bezeichne die dualen Funktionale zu q_t mit c_t und zu einem farbigen Basisvektor v_j mit d_j. Das Produkt A_t M B_t der 17 Kernterme besitzt den q-Anteil tr(M)q_t und die farbigen Beiträge. Die linearen Formen f_i(M) der Farben sind die drei Koeffizienten der obigen Identität. Ihre Normierungen F_i=f_i/f_i(I) haben Rang eins als 2×2-Koeffizientenmatrizen, F_i(I)=1; ebenso tr−F_i. Für jeden farbigen Basisvektor v_j=x_j⊗y_j benutze zwei Rang-(1,1)-Terme mit Kontraktionen F_i(M)v_j bzw. (tr−F_i)(M)v_j. Ihre Ausgabefunktionale sind d_j minus die benötigte lineare Kombination der c_t, bzw. d_j. Die Korrektur hebt den farbigen Beitrag der 17 Kernterme exakt auf. Somit gilt Σ_t A_t M B_t c_t=tr(M)I auf dem 48-dimensionalen Matrixraum für alle M, äquivalent zu allen Brent-Gleichungen. Länge: 17+2·31=79.

Der Generator implementiert dies mit modularer Gauß-Elimination und der in Codex C5 verwendeten Konvention der nichttransponierten Ausgabe `w`. Die zweite Prüfung verwendet weder diese Herleitung noch die modularen Basisroutinen, sondern nur die gespeicherten Koeffizienten.

## 4. Reproduktion und unveränderte Rohausgaben

Dateien im selben Verzeichnis:

- `pappus_schlupf_f3.py`: Generator, benötigt NumPy; eingebettete Startdaten, kein Repo-Zugriff nötig.
- `3x2x16-r79-pappus.json`: konkrete Verfahrensdatei gemäß dem JSON-Schema des Repos; Zahlenbereich GF(3).
- `pappus_pruefung.py`: zweiter Prüfer, nur Python-Standardbibliothek.

```
python pappus_schlupf_f3.py
python pappus_pruefung.py 3x2x16-r79-pappus.json
```

**gerechnet (Programm)** — Generator, unveränderte Ausgabe:

```text
seed ranks [5, 5, 5] 15 23 slack 1
image rank 2 basis images [[0, 0], [2, 2], [1, 0], [2, 0]]
new term g,h [0, 0, 1] [0, 1, 0] block vectors r,s [0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0] [0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0] images [[2, 2], [1, 0]]
extended ell,m 17 16 P ranks [10, 10, 11] W 31 Q 17 T 48
block coefficient checks 1156
r 79 Brent coefficients 9216 bad 0 rank sums 96 96
wrote 3x2x16-r79-pappus.json
```

Separater Prüfer, unveränderte Ausgabe:

```text
file 3x2x16-r79-pappus.json
SHA256 4fce675b2327a812310552b36a24eb1c83ab1636860f272c0751ef0f67d95461
basis input pairs 192 output coefficients 9216 failed pairs 0
term types [((1, 1), 62), ((2, 2), 17)]
Delta_A 0 Delta_B 0
PASS: full bilinear identity over GF(3)
```

## 5. Konsequenz für die Forschungsstrategie und Prüfauftrag

**offen** — Unabhängig prüfen: originale Repo-Prüfer, zusätzlich Lean-Zertifikat und exakter Vergleich der unteren Schranke. Keine Statusänderung aus diesem Bericht. Neuheit und Priorität extern prüfen, bevor eine Veröffentlichungsbehauptung erfolgt.

Wenn die unabhängige Prüfung trägt, ist der universelle Steigung-5-Beweis nicht mehr das richtige Ziel. Priorität haben die exakte Rangbestimmung in Charakteristik 3, die parametrische Verallgemeinerung des Baus, seine kleinste Breite und seine Übertragbarkeit auf andere Charakteristiken. Das allgemeine Untergrenzen-Zwischenziel >4,9 bleibt bestehen, ist aber für Charakteristik 3 durch die neue Obergrenze 4,9375 begrenzt. Die zuvor gesuchten universellen Kappen ℓ≤m+cΔ_A und ε≤σ wären falsch, denn der Bau hat Δ_A=0, ℓ=17>16 und ε=2>σ=0.

Die mögliche weitere Kopplung ist ein konkretes algebraisches Problem: Für einen balancierten Kern mit σ=1, seien T=P₁⊕P₂⊕P₃⊕Q und λ ein Erzeuger von T^⊥. Halte g,h unabhängig fest. Verlange g⊗σ∈P₁ und h⊗ρ∈P₂. Die Bildabbildung auf (λ((g+h)⊗(ρ−σ)), λ(g⊗ρ)) ist linear in (ρ,σ). Ist ihr Rang 2, können zwei Kopien mit identischer linker Ebene zwei unabhängige Quotientenzeilen liefern und genau einen zusätzlichen Term tragen. Untersuche diesen Mechanismus symbolisch für Pappus-Familien und andere Körper, statt den konkreten Fall erneut mit LP zu bearbeiten.


---

# Anhang A – Vollständiger Generator und separater Prüfer

Die folgenden beiden Skripte sind unverändert aus dem Prüfpaket übernommen. Speichere sie unter den angegebenen Dateinamen im selben Verzeichnis. Der Generator benötigt NumPy; der Prüfer nur die Python-Standardbibliothek. Die Rohausgaben stehen bereits im Bericht. Die Original-JSON liegt separat im Prüfpaket; sie wird hier nicht erneut in voller Länge abgedruckt.

## `pappus_schlupf_f3.py`

```python
import numpy as np
import json
from itertools import product
from pathlib import Path
p=3
# First F3 ell=m=8 HIT in codex-epsilon.md, main db5f3cfc75b5a8cac50a946a8b1958e2ae988f92
DATA='''100 010 10000100 10022122
100 212 00100001 21110001
100 111 00001000 02201210
001 020 20000000 02020000
001 121 00200000 01000000
001 222 00002000 00010000
102 020 00000200 00000020
102 121 00000002 00000010'''
def rr(a,n=None):
    a=np.array(a,dtype=np.int64)%p
    if n is not None: a=a.reshape(-1,n)
    k=0; piv=[]
    for j in range(a.shape[1]):
        ids=np.flatnonzero(a[k:,j])
        if len(ids)==0: continue
        i=k+ids[0]; a[[k,i]]=a[[i,k]]
        a[k]=a[k]*pow(int(a[k,j]),-1,p)%p
        c=a[:,j].copy();c[k]=0
        a=(a-c[:,None]*a[k])%p
        piv.append(j);k+=1
        if k==len(a):break
    return a,piv
def rank(a):return len(rr(a)[1])
def null(a,n):
    r,piv=rr(a,n);out=[]
    for j in range(n):
        if j in piv:continue
        v=np.zeros(n,dtype=np.int64);v[j]=1;v[piv]=-r[:len(piv),j]%p;out.append(v)
    return np.array(out,dtype=np.int64).reshape(-1,n)
def corners(t):
    g,h,r,s=t
    return np.array([np.outer(g,s),np.outer(h,r),np.outer(g+h,r-s),np.outer(g,r)]).reshape(4,-1)%p
T=[tuple(np.array(list(map(int,w))) for w in line.split()) for line in DATA.splitlines()]
D=np.array([corners(t) for t in T]);m=8
P=[D[:,i] for i in range(3)];Q=D[:,3];K=null(D.reshape(-1,24),24)
print('seed ranks', [rank(x) for x in P],rank(D[:,:3].reshape(-1,24)),rank(D.reshape(-1,24)), 'slack',len(K))
assert len(K)==1
f=K[0].reshape(3,m);g=np.array([0,0,1]);h=np.array([0,1,0]);z=np.zeros(m,dtype=np.int64)
# Keep corners 0 and 1 in old spaces, allow corner 2 to grow.
A=np.array([np.r_[z,g@a.reshape(3,m)] for a in null(P[0],24)]+[np.r_[h@a.reshape(3,m),z] for a in null(P[1],24)])%p
N=null(A,2*m); w=np.r_[(g+h)@f,-(g+h)@f]%p;q=np.r_[g@f,z]%p
I=N@np.array([w,q]).T%p
print('image rank',rank(I),'basis images',I.tolist())
assert rank(I)==2
inds=[]
for i in range(len(N)):
    if rank(I[inds+[i]])>len(inds):inds.append(i)
    if len(inds)==2:break
v,u=N[inds];print('new term g,h',g.tolist(),h.tolist(),'block vectors r,s',v.tolist(),u.tolist(),'images',I[inds].tolist())
S=[]
for k in range(2):
    for a,b,r,s in T:S.append((a,b,np.pad(r,(k*m,(1-k)*m)),np.pad(s,(k*m,(1-k)*m))))
S.append((g,h,np.r_[v[:m],u[:m]],np.r_[v[m:],u[m:]]));m=16;ell=len(S)
D=np.array([corners(t) for t in S]);P=[D[:,i] for i in range(3)];Q=D[:,3]
print('extended ell,m',ell,m,'P ranks',[rank(x) for x in P],'W',rank(D[:,:3].reshape(-1,3*m)),'Q',rank(Q),'T',rank(D.reshape(-1,3*m)))
assert rank(D.reshape(-1,3*m))==3*m==sum(rank(x) for x in P)+ell
As=[np.column_stack((g,h))%p for g,h,r,s in S];Bs=[np.stack((r,s))%p for g,h,r,s in S]
assert all(rank(a)==rank(b)==2 for a,b in zip(As,Bs))
# Complete with rank-one colored bases; dual computed by exact modular inverse.
basis=list(Q);colors=[]
for k,cand in enumerate(P+[np.eye(3*m,dtype=np.int64)]):
    for x in cand:
        if rank(basis+[x])>len(basis):basis.append(x);colors.append(k)
assert len(basis)==3*m
basis=np.array(basis)
aug,piv=rr(np.c_[basis,np.eye(3*m,dtype=np.int64)])
assert piv==list(range(3*m)) and np.array_equal(aug[:,:3*m],np.eye(3*m,dtype=np.int64))
dual=aug[:,3*m:].T
assert np.array_equal(basis@dual.T%p,np.eye(3*m,dtype=np.int64))
Cs=list(dual[:ell].reshape(-1,3,m));block=0
for u,t in product(range(ell),repeat=2):
    assert np.array_equal(Bs[u]@Cs[t].T@As[u]%p,np.eye(2,dtype=np.int64)*int(u==t));block+=4
print('block coefficient checks',block)
def factor(M):
    M=np.array(M)%p;i,j=np.argwhere(M)[0];a=M[:,j];b=M[i]*pow(int(a[i]),-1,p)%p
    assert np.array_equal(np.outer(a,b)%p,M);return a,b
forms=np.array([[[0,1],[0,-1]],[[0,0],[1,1]],[[0,0],[0,-1]]]);eye=np.eye(2,dtype=np.int64)
for i,k in enumerate(colors,ell):
    a,b=factor(basis[i].reshape(3,m))
    if k<3:
        F=forms[k];scale=int(F.trace());adj=dual[i]@D[:,k].T@dual[:ell]%p
    else:F=np.diag([1,0]);scale=1;adj=0
    for M,c in [(scale*F,dual[i]-scale*adj),(eye-scale*F,dual[i])]:
        u,v=factor(M);As.append(np.outer(a,u)%p);Bs.append(np.outer(v,b)%p);Cs.append(c.reshape(3,m)%p)
As,Bs,Cs=map(np.array,(As,Bs,Cs));r=len(As)
assert r==2*3*m-ell==79
# Independent full tensor coefficient test using scalar loops on nonzero entries.
actual=np.zeros((3,2,2,m,3,m),dtype=np.int64)
for A,B,C in zip(As,Bs,Cs):
    for (i,a),(b,j),(k,l) in product(np.argwhere(A),np.argwhere(B),np.argwhere(C)):
        actual[i,a,b,j,k,l]+=int(A[i,a])*int(B[b,j])*int(C[k,l])
want=np.zeros_like(actual)
for i,a,j in product(range(3),range(2),range(m)):want[i,a,a,j,i,j]=1
bad=np.count_nonzero((actual-want)%p)
print('r',r,'Brent coefficients',actual.size,'bad',bad,'rank sums',sum(rank(a) for a in As),sum(rank(b) for b in Bs))
assert bad==0
obj={'format_version':1,'id':'3x2x16-r79-pappus','n':3,'k':2,'m':m,'rank':r,'ring':'GF(3)','origin':{'source':'codex-epsilon.md main db5f3cfc75b5a8cac50a946a8b1958e2ae988f92, first F3 ell=m=8 HIT','method':'Two disjoint copies; one extra rank-two term by slack fusion; exact colored rank-one basis completion','created':'2026-12-12','created_by':'ChatGPT'},'products':[{'u':A.astype(str).tolist(),'v':B.astype(str).tolist(),'w':C.astype(str).tolist()} for A,B,C in zip(As,Bs,Cs)]}
out=Path(__file__).with_name(obj['id']+'.json');out.write_text(json.dumps(obj,indent=2)+'\n');print('wrote',out.name)
```

## `pappus_pruefung.py`

```python
"""Independent, standard-library-only verification of the serialized scheme.
Tests every pair of input matrix units; does not import the generator.
"""
import json, sys, hashlib
from pathlib import Path
from itertools import product
from collections import Counter
path = Path(sys.argv[1])
raw = path.read_bytes(); d = json.loads(raw)
n,k,m,r=(d[x] for x in ('n','k','m','rank')); p=3
assert (n,k,m,r,d['ring'])==(3,2,16,79,'GF(3)')
assert d['id']==path.stem and len(d['products'])==r
T=[]
for t in d['products']:
    assert set(t)=={'u','v','w'}
    mats=[]
    for key,a,b in [('u',n,k),('v',k,m),('w',n,m)]:
        M=t[key]; assert len(M)==a and all(len(row)==b for row in M)
        assert all(isinstance(x,str) and x in ('0','1','2') for row in M for x in row)
        M=[[int(x) for x in row] for row in M];assert any(x for row in M for x in row)
        mats.append(M)
    T.append(mats)
# Evaluate bilinear scheme on all 6*32 pairs of matrix units.
checked=0;bad=[]
for i,j,b,l in product(range(n),range(k),range(k),range(m)):
    out=[[0]*m for _ in range(n)]
    for U,V,W in T:
        a=U[i][j]*V[b][l]
        if a:
            for x,y in product(range(n),range(m)):out[x][y]=(out[x][y]+a*W[x][y])%p
    exp=[[int(j==b and x==i and y==l) for y in range(m)] for x in range(n)]
    if out!=exp:bad.append((i,j,b,l))
    checked+=1
assert not bad,bad
# Independently determine ranks using 2x2 minors, not generator's elimination.
def rk(M):
    a,b=len(M),len(M[0]);return 2 if any((M[i][j]*M[h][l]-M[i][l]*M[h][j])%p for i in range(a) for h in range(i+1,a) for j in range(b) for l in range(j+1,b)) else 1
counts=Counter((rk(U),rk(V)) for U,V,_ in T)
assert counts=={(2,2):17,(1,1):62}
print('file',path.name)
print('SHA256',hashlib.sha256(raw).hexdigest())
print('basis input pairs',checked,'output coefficients',checked*n*m,'failed pairs',len(bad))
print('term types',sorted(counts.items()))
print('Delta_A',sum(rk(U) for U,V,W in T)-2*n*m,'Delta_B',sum(rk(V) for U,V,W in T)-2*n*m)
print('PASS: full bilinear identity over GF(3)')
```

---

# Anhang B – Vorgeschlagener Folgeauftrag an Astra

# Auftrag an Astra: unabhängige Prüfung und parametrische Schlupfkopplung

Repo `Justus42/matmul-rank-n2m`, `main`, Lesestand der Entdeckung `db5f3cfc75b5a8cac50a946a8b1958e2ae988f92`. Nutze die übergebenen Dateien `3x2x16-r79-pappus.json`, `pappus-schlupf-bericht.md`, `pappus_schlupf_f3.py`, `pappus_pruefung.py`. Keine Repo-Änderung. Ein Durchgang, höchstens zwei Teilfragen. Liefere `astra-pappus-schlupf.md`, exakten Code und unveränderte Rohausgabe für jede Rechnung. Keine Statuswörter.

## Lesebasis

- `erkundung/steigung-fuenf/codex-epsilon.md` C7 und `codex-epsilon.py` C5/C7;
- `erkundung/steigung-fuenf/claude/fable-faecher.md` §§3–4 und `claude/fable-n3-zutat.md` §1;
- `erkundung/steigung-fuenf/pruefung-codex-epsilon.md`;
- `ergebnisse/schranken-32m.md`, Claim A;
- mitgeliefertes Zertifikat und Bericht.

## Teilfrage 1 — unabhängige Verifikation (Pflicht, kurz)

Prüfe zuerst die konkrete JSON-Datei, nicht nur den Generator, mit den beiden vorhandenen, unabhängig geschriebenen Repo-Prüfern. Prüfe alle Brent-Koeffizienten, die Faktorränge, die Split-Defekte und die Anwendung von Claim A bei m=16. SHA-256 der übergebenen JSON laut ChatGPT: `4fce675b2327a812310552b36a24eb1c83ab1636860f272c0751ef0f67d95461`. Wenn eine Prüfung fehlschlägt, nenne die genaue verletzte Gleichung, die Feldkonvention oder den Dateifehler; Ende. Keine bloße Wiederholung der Konstruktorrechnung. Keine externe Neuheitsbehauptung.

## Teilfrage 2 — der eigentliche mathematische Auftrag

Gesucht ist eine **parametrische Schlupfkopplung**: Unter welchen strukturellen Bedingungen an einen balancierten Drei-Punkte-Kern mit ε=σ=1 kann man zwei Kopien über denselben linken 3-Raum durch einen zusätzlichen Rang-(2,2)-Term verbinden? Ziel ist ein allgemeiner Satz, der die F₃-Konstruktion erklärt und möglichst über weitere Körper (insbesondere F₄ und charakteristisch 0) funktioniert.

Setze P₁=span(g_t⊗σ_t), P₂=span(h_t⊗ρ_t), P₃=span((g_t+h_t)⊗(ρ_t−σ_t)), Q=span(g_t⊗ρ_t), T=P₁⊕P₂⊕P₃⊕Q mit codim T=1. Sei λ ein Erzeuger von T^⊥. Für feste unabhängige g,h∈K³ betrachte den Raum der (ρ,σ) mit g⊗σ∈P₁ und h⊗ρ∈P₂ und die lineare Abbildung

```
(ρ,σ) ↦ (λ((g+h)⊗(ρ−σ)), λ(g⊗ρ)).
```

Wenn diese Rang 2 hat, liefert die Wahl zweier Urbilder in zwei rechten Kopien einen weiteren unabhängigen q und eine weitere dritte Ecke. Damit ist der vergrößerte Kern weiterhin dreifarbig direkt ergänzbar. Nutze dies als Ausgangspunkt, nicht als zu beweisende Steigung 5. Prüfe die Bedingungen für die F₄-Pappus-Daten und suche eine algebraische Familie (z.B. über einem Parameterkörper mit klaren Ausnahmewerten), die dieselbe Rangsignatur besitzt. Eine systematische Theorie des linken 3-Raums und der Quotientenabbildung ist wertvoller als eine große Flip-Suche. Falls keine allgemeine Familie gelingt, gib die erste nachweisliche charakteristikabhängige Barriere oder einen expliziten weiteren Körper mit verifiziertem Zertifikat an. Keine allgemeine Gültigkeit aus F₃ oder F₄ extrapolieren.

## Abbruchregel

Wenn Teilfrage 1 scheitert, keine Verallgemeinerung. Wenn Teilfrage 2 lediglich bekannte ε/σ-Identitäten wiedergibt oder nur ein größeres, nicht skalierendes Suchproblem formuliert, benenne den ersten fehlenden Satz und beende den Durchgang. Keine Lean-Arbeit in Teilfrage 2, keine Repo-Änderung. Die alte universelle Steigung 5 ist bei bestätigtem Zertifikat nicht mehr das Ziel.
