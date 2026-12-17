Außerhalb der Stufen, ungeprüft, kein Status.

# Affine Schranke +8: Auswertung der neuen PRs und Transfer C16 → M17b

17.12.2026. Nur lesend, keine Repo-Änderung. Lesestand main: 8cf7d606ce34ada8e3c5b2a3a20a61d11ada452d (Merge #1437).

**Ergebnis:** Unter den von Opus in #1434 übernommenen SC/FE-Rahmenlemmata lässt sich das dort offene M17b-Profil auch in Charakteristik 2 ausschließen. Der folgende Beweis prüft ausdrücklich die Änderung h*=0 → h*=1 und behandelt beide ν-Zweige einheitlich. Keine neue Lean-Ausführung; Eingangslemmata nicht vollständig neu gegengelesen. Für die affine Schranke bleiben andere Profile offen.

## 1. Ziel und Quellen

Ziel: 5R_K(<3,2,m>) ≥ 24m+8 für m≥8, nicht streng >. Das strenge > widerspricht schon m=8 und dem 64er bei m=13.

Mit x=5r−24m und den vorhandenen Schranken B-040 (x≥7 für m≥12) sowie B-043 (34r≥165m) bleiben, unter Verwendung des in Lean-Erkundung behandelten Werts m=9, genau die Breiten 10,11,12,17,22 neu zu schärfen. Denn x≡m (mod 5); für m≥12 kann x=7 nur bei m≡2 (mod 5) auftreten, und 34x≥9m schließt x=7 ab m=27 aus. Die Zieluntergrenzen sind 50,55,60,84,108.

Gelesene neue einschlägige PRs #1428, #1429, #1431–#1435. Hauptquellen (Pfade unter erkundung/char2-allgemein/):
- gemini-m10-12-nebenanalyse.md, Teile 1–3;
- chatgpt-m10-12-quotientenangriff.md, chatgpt-b11-mischrang-folgeangriff.md;
- opus-roentgen-pappus.md (#1433), besonders §§3–5;
- opus-m17-defekt.md (#1434), §§1–4 und profile_m17.py;
- begleitchat-lesenotiz-a10-nachbau-landkarte.md (#1435);
- chatgpt-c16-char2-abschluss.md, besonders §0, §2;
- chatgpt-restprofile-15-16.md §4.5;
- chatgpt-restprofile-9-11.md §3 (Blob 10ebea5591342bb266e09d2c31850e46e205096a);
- erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md §2 (Blob 32570bc384d786af219328bb3ec82314d7c5fb7b).

## 2. M17b: Restzweig und Budgets

M17b=(v,g,d,e,h*,n,s)=(4,0,1,0,1,7,3), m=17,r=83. Nach Opus bleiben in Charakteristik 2 w=1, B=3, R=0, ν∈{0,1} und (k,L)∈{(12,17),(12,18),(13,20),(13,21)}. Alle vorherigen Filter hier übernommen, nicht neu bewiesen.

Notation wie dort bzw. C16-Abschluss: J,H,W,I, P_j, K', U=K'∩F^Ω, u=dim U, c_i=b_i−a_i b_0, ψ:H→F^Ω, E=ker ψ, dim E=4, u_i,w_i erste/zweite Richtungsfehler (Vorsicht: w_i ist nicht w=dim I). q_Y ist Rang des ersten Brent-Fehlers auf Y. Gute Richtungen können nach Konstantenerweiterung gewählt werden; sie erhalten die Räume und Formeln. Die verwendeten Gleichungen sind C16 (A2),(A3),(A5),(A6), die Vertauschungsidentität (A25) und R43 (C3)–(C6).

**Exakte Nachrechnung:** Das Originalskript profile_m17.py als unveränderter temporärer Import; Aufruf für die vier Restpaare:

```python
from profile_m17 import aux_tuples
pr=(4,0,1,0,1,7,3)
for k,L in [(12,17),(12,18),(13,20),(13,21)]:
    a=[z for z in aux_tuples(17,83,pr,2,1,k,L) if z[5:7]==(3,0)]
    print(k,L,len(a),sorted(set((z[4],z[8],z[0],z[12],z[12]+z[0]-z[8]) for z in a)))
```

Rohausgabe (letzte Tupel = (ν,u,q,d_Ω,ℓ₀)):

```
12 17 6 [(1, 1, 1, 1, 1)]
12 18 22 [(0, 2, 1, 1, 0), (1, 1, 1, 1, 1)]
13 20 22 [(0, 2, 1, 1, 0), (1, 1, 1, 1, 1)]
13 21 22 [(0, 2, 1, 1, 0), (1, 1, 1, 1, 1)]
```

Also 72 Hilfstupel; in beiden Zweigen u+ν=2 und ℓ₀=ν. Dabei gilt q_Y≤ℓ₀, siehe 9-11 (15),(16). Gerade bei ν=0 bleibt q_Y=0, **obwohl h*=1**. Die feinere ℓ₀-Schranke ersetzt hier C16 §0.2, welche q_Y=0 über h*=0 herleitete.

Alternativ: ν≤d_Ω+q−u≤2−u und B=3, ε+σ≥3, ε,σ≤2; damit u≥1. Für ν=0 liefert B≤2u−a_b insbesondere u≥2. Für ν=1 folgt u=1. Das reicht für u+ν=2 und q_Y≤ν.

## 3. Beweis des gemeinsamen Ausschlusses

**Hergeleitet, bedingt auf die übernommenen Rahmenlemmata.**

### 3.1 Zwei Quadrat-Koszulrelationen

Wähle 0≠h∈I. Wegen w=1, s=3, n=7 und der Injektivität der linearen und quadratischen Multiplikate gilt W=hP₁, H=hP₂⊕Fh' (dim hP₂=6). Die Diagonalauswertung H³→HP₂, (e₀,e₁,e₂)↦e₀+a₁²e₁+a₂²e₂, hat Bild, das hP₄ enthält: Jedes homogene Quartikmonom in drei Variablen ist durch ein Quadrat einer Variablen teilbar. Aus h'P₂ bleiben höchstens drei gemischte Monome im Quotienten. Somit dim D_H≤3n−(L−3)=24−L.

R=0 liefert u₁(E)=u₂(E)=0 global. Der vollständige Dreieckszeuge aus R43 (C3)–(C6), gültig ohne h*=0, ergibt für D_*⊆D_E⊆D_H:
 
    dim D_* ≥ dim K₂(E)−q_Y ≥ 24−L−q_Y.

Warum kein weiterer Verlust h* nötig ist: Für die obere Dreiecksmatrix M aus K₂(E) liegen Ma und (M+Mᵀ)a in J³₀, auch wenn J³₀ größer als Δ(H³) ist. Die vollständige Zeugenkernbedingung setzt den Y-Fehler null; R43 (C3) liefert Θ((M+Mᵀ)a)∈K'∩Z=0, dann tötet (C5) mit der c-Paar-Injektivität alle gemischten Koeffizienten. Kein Schritt benötigt die Gleichheit J³₀=Δ(H³).

Daher codim_{D_H} D_*≤q_Y≤1.

Sei G₂=span(h,a₁²h,a₂²h). Die drei Quadrat-Koszultripel (a₁²h,h,0), (a₂²h,0,h), (0,a₂²h,a₁²h) bilden einen dreidimensionalen Unterraum von D_H. Mindestens zwei unabhängige Linearkombinationen liegen in D_*. Ihre Komponenten spannen ganz G₂: in der angegebenen Basis entsprechen sie zwei unabhängigen alternierenden 3×3-Matrizen. Bei gemeinsamer Bildsumme der Dimension ≤2 würde simultane Kongruenz beide in den eindimensionalen Raum alternierender 2×2-Matrizen zwingen. Also G₂⊆E. Dieser Schritt entspricht C16 (A18)–(A21).

### 3.2 Beide Fehlerzweige in einer Rechnung

Aus ψ(h)=ψ(a_i²h)=0 und u_i(E)=0 folgen

    ψ(a_i h)=−c_i h,
    e_i:=u_i(a_i h) ist auf Y getragen,
    w_i(a_i h)= b₀ e_i+c_i²h.

Die beiden Quadrate c₁²h,c₂²h sind unabhängig (aus c-Paar-Injektivität und Frobenius-Minor).

Für ν=0 sind e_i=0, und beide Quadrate bilden eine Basis von U (u=2). Alle ersten Richtungsfehler auf H sind auf Ω getragen, also in U.

Für ν=1 sind u=1, ℓ₀=1. Der Raum ℒ={f∈K': f_Y∈M_{Y,0}} hat Dimension 2 und enthält alle ersten Brent-/Richtungsfehler (9-11 §3). Wären e₁=e₂=0, lägen zwei unabhängige Quadrate in U, unmöglich. Daher ℒ=U⊕Y₀ mit einer eindimensionalen rein Y-getragenen Linie Y₀. Schreibe e₁=αy₀,e₂=βy₀, (α,β)≠0. Die Kombination βw₁(a₁h)−αw₂(a₂h) liegt in U und ist βc₁²h−αc₂²h≠0; sie spannt U.

In beiden Fällen liegen somit die Ω-Projektionen aller ersten Richtungsfehler auf H (nullfortgesetzt) in U, und U⊆span(c₁²h,c₂²h).

### 3.3 Gemischter Fehler: dieselbe Trägerrechnung für u=1 UND u=2

Die Vertauschungsidentität auf W,

    u_i(a_j x)−u_j(a_i x)=a_j u_i(x)−a_i u_j(x),

liefert wegen u_i(h)=0 die globale Gleichheit u₁(a₂h)=u₂(a₁h). Bezeichne deren Ω-Teil mit f. Aus Anwendung der Identität auf a₁h,a₂h∈W und u_i(a_j²h)=0 folgt

    f∈U,   −a₁ f=u₁(a₁a₂h)|_Ω∈U,   −a₂ f=u₂(a₁a₂h)|_Ω∈U.

Also fP₁⊆U. Weil u≤2, gibt es bei f≠0 eine nichtnullige Linearform L₀ mit L₀ f=0 (auch bei u=2). Aus U⊆span(c₁²h,c₂²h) gilt f=(A+B₀(c₂/c₁)²)c₁²h auf Ω nach Wahl guter Richtungen mit c₁ dort invertierbar.

Auf supp(h)∩Ω verschwindet L₀ überall, wo f nicht null ist. Wo f null ist, kann c₂/c₁ nur einen einzigen Wert r₀ haben: A+B₀X² besitzt in Charakteristik 2 höchstens eine verschiedene Nullstelle. Also gilt global (c₂−r₀c₁)L₀h=0, bzw. c₁L₀h=0 falls dieser Teil leer ist. Die c-Paar-Injektivität auf H (L₀h∈H) und lineare Multiplikatinjektivität auf h∈J ergeben L₀=0, Widerspruch. Daher f=0.

Dies ist C16 §2.4 mit der wesentlichen Beobachtung, dass die Trägerrechnung nur dim U≤2 und die Einbettung in den Quadratspann benötigt. Sie gilt also auch für ν=0.

### 3.4 Abschließender Rangwiderspruch

Auf allen sechs Monommultiplikaten von hP₂ verschwinden beide ersten Ω-Fehler. Die ψ-Bilder sind

    ψ(hP₂)=span(c₁h,c₂h,(a₁c₂+a₂c₁)h).

Die drei Erzeuger sind unabhängig: eine Relation wäre c₁(Ah+Ca₂h)+c₂(B₀h+Ca₁h)=0 mit beiden Klammern in H. c-Paar-Injektivität und lineare Unabhängigkeit erzwingen A=B₀=C=0.

Für gute λ gilt auf hP₂ dann w_λ|_Ω=−c_λ ψ, also Rang 3. Aber w_λ(hP₂)⊆K' und der Y-Rang ist ≤ν, da w_λ|_Y=b₀u_λ|_Y. Rang-Nullität gibt Rang w_λ≤u+ν=2. Widerspruch.

**Bedingtes Ergebnis:** M17b fällt, unter den oben bezeichneten und von Opus übernommenen Rahmenlemmata. Das Argument funktioniert sogar für den abstrakten Restblock (n,s,w,B,R)=(7,3,1,3,0), g=0,d=1, h* beliebig, sofern die angegebenen Fehlerbudgets und Rahmenlemmata gelten. Keine neue Lean-Beweisdatei. M17a,c bleiben offen.

Prüfpflicht: C3–C6 im gemeinsamen SC/FE-Rahmen (nicht nur für C16), q/ℓ₀ und gute Richtungen sowie die vollständige Opus-Restliste gegenlesen. Insbesondere keine separate Annahme der Invarianz von Y₀ unter b₀.

## 4. Konsequenz für die gemeinsame Strategie

### A-Familie
Bei Einsparung 1 und g=d=e=0: n=3,s=0,v=3, h*=m−8. In der L=18-Lage ist die präzise Zielaussage h*≥5 (äquivalent m≥13). Pappus-64 misst g=0,n=3,k=9,L=18,s=0,h*=5 bei generischen Stichproben; d=e=0 folgt bedingt aus DIM, nicht aus separat berechneten d,e. SC/FE nicht vollständig geprüft. Der kanonische Quotient hat bei j=4 d_G=3 und δ_G=4. Direkte Quotientenabstiege in den tatsächlich geprüften Richtungsräumen schließen keine Breite unter 5m. Insbesondere der j=4-Abstieg von m=16 ist nicht umfassend geprüft. Röntgenbild misst keinen gemischten ℓ-Rang. Priorität: ℓ-Rang, Θ und Ω/Y im vollständigen Rahmen an Pappus-64 ausrechnen; statt m-unabhängig A ausschließen den notwendigen Ergänzungsraum j=m−9≥4 herleiten. L=17 separat.

### Positiver Defekt
Kanal-Lemma (Sol #1431) bindet mehrere Breiten: β_H≤3 dim D'+dim D'', unter den beiden Bedingungen des Lemmas. Gemeinsame Kanäle der C-Projektionen UND der Syzygiefehler sind erforderlich; bloßes Zählen der Ω-Kanäle reicht nicht.

Bei M17a benötigt man β_H≥6,5,4,3 (k=12,13,14,15); ein Kanal D' und kein D'' würde die ersten drei k ausschließen, nicht den letzten. Bei M17c β_H≥8,7,6 (k=11,12,13); ein D'-Kanal und ein D''-Kanal ergäben ≤4 und schließen alle drei. Vergleich mit C11, E11, F12, J12 und dem B11-Rest, dessen h*=1 getrennt zu behandeln ist. Kein struktureller Kanalsatz in diesem Bericht bewiesen.

### m=22
Opus schließt mit übernommenen Filtern char≠2 aus; in char2 drei Restprofile: zwei v=3-Wachstumsketten und ein Gegenstück zu M17c. Die beiden Wachstumsketten brauchen eine Ausdehnung des Determinanten-/Prolongationsarguments, nicht lediglich erneute LP-Enumeration.

## 5. Abbruchregel

Ergebnis hier nur M17b bedingt ausgeschlossen; kein behaupteter Abschluss von m=17, 22 oder der Schranke +8. Keine neue Suche nach Verfahren, keine neue Lean-Ausführung, keine Repo-Änderung. Empfohlen: eigene kurze Gegenlesung dieses M17b-Transfers; anschließend ein gezieltes strukturelles Kanal-Lemma und exakter Vergleich des gemischten ℓ-Rangs bei Pappus-64 gegenüber A10–A12. Stufe 17 hiervon unabhängig lassen.
