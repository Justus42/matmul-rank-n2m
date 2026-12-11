Außerhalb der Stufen, ungeprüft, kein Status.

# M2 — Gemeinsame A-/B-Defektstarrheit: alternierender Kreuzraum

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main` @ [`157c8c71994f8821d1b4d5ed7aed6d8af7d6b936`](https://github.com/Justus42/matmul-rank-n2m/tree/157c8c71994f8821d1b4d5ed7aed6d8af7d6b936). Auftrag: `erkundung/steigung-fuenf/auftrag-chatgpt-m2-kreuzraum.md` (Blob `0f18a615f9a1f7caefa941c43243348dcd03bf69`). Lesebasis: Strategie §§2,3.2,4, M2; Konik-Begleitdatei insbesondere §§2–5,7; Rang-zwei-Spalten und Lesenotiz; Kern-24-F4-Bericht (Urteil, Rahmen, Reduktion und Lesenotiz; nicht sämtliche SAT-Rohausgaben erneut geprüft); Lesenotiz Strategie/Hasse. Zusätzlich für die Referenzdaten: `verfahren/README.md`, die vier HK-JSON-Dateien für m=5–8, `claudecode-paketmessung.py` (HK3 aus HK6), `claudecode-kern-24-schritt3.py` (HK4-Lader), `erkundung/abflachung-bloecke/allgemein/positivkontrollen.py` (HK4-Konstruktion). Keine Repo-Änderung, kein Lean, keine Fremdmodell-Anfrage. Frühere A-Buchhaltung als Eingang, keine erneute Prüfung aller ihrer Sätze.

**hergeleitet (Prosa)** — Ergebnis: Beide Split-Abflachungen lassen sich als verschiedene linke Inverse derselben Ausgabeeinbettung formulieren. Ihr Unterschied faktorisiert durch einen einzigen alternierenden Kreuzoperator D. Sei ρ× sein Rang, z× die Anzahl seiner Nullspalten. Dann gilt charakteristikfrei

$$\Delta_A+\Delta_B\ge 2(r-3m-\rho_\times)-z_\times.\tag{M2.1}$$

Eine stärkere Fassung mit zwei expliziten Kreuzbildrängen sowie eine zweite Zeile für den Beitrag der (2,2)-Terme folgen unten. Dies sind gemeinsame Bedingungen, nicht bloß eine zusätzliche einseitige Untergrenze für Δ_B. Sie liefern aber noch keine neue Steigung: Der benötigte quantitative Zusammenhang zwischen dem Kreuzoperator und der vorhandenen A-Buchhaltung fehlt.

**gerechnet (Programm)** — HK3–HK8 über F₂, F₃, F₁₀₁ bestehen alle vollständigen Brent-Prüfungen und Kreuzzeilen. M2.1 ist jeweils scharf. Die Referenzen sind keine voneinander unabhängigen Stichproben (HK3 ist ein Teil von HK6).

## 1. Teilfrage 1 — gemeinsame Normalform (kurz)

**hergeleitet (Prosa)** — Schreibe die nichtverschwindenden Koeffiziententerme als (A_t,B_t,C_t), mit A_t=(a_{t0},a_{t1}) ∈ K^{3×2}, B_t mit Zeilen b_{t0}^T,b_{t1}^T ∈ K^{2×m}, und C_t als Ausgabe-Koeffizientenfunktional c_t auf V=K^3⊗K^m. Hier werden die Ausgabekoeffizienten über die Standardkoordinaten als Funktionale gelesen. Setze v_{tij}=a_{ti}⊗b_{tj}. Die vollständigen Brent-Identitäten lauten

$$\sum_t v_{tij}c_t=\delta_{ij}I_V.\tag{1}$$

In X=(K²)^r und Y=V² definiere die gemeinsame Einbettung R:Y→X durch (R(y_0,y_1))_t=(c_t(y_0),c_t(y_1)). Zwei Abbildungen L_A,L_B:X→Y sind

$$ (L_A x)_j=\sum_{t,i}x_{ti}v_{tij},\qquad (L_B x)_j=\sum_{t,i}x_{ti}v_{tji}.\tag{2}$$

Nach (1) gilt L_A R=L_B R=I_Y. Die lokalen Kerne sind P_A=⊕_t ker A_t und P_B=⊕_t ker B_t^T, als Unterräume von X. Die lokalen Beiträge in (2) haben Ränge rk A_t und rk B_t, weil jeweils der andere Faktor nicht null ist. Nach Quotientieren von X durch P_A bzw. P_B erhält man genau die beiden Split-Faktorisierungen, mit überzähligen Dimensionen

$$\dim(\ker L_A/P_A)=\Delta_A,\quad \dim(\ker L_B/P_B)=\Delta_B.\tag{3}$$

Somit r+ℓ_A=r+n21+n22=6m+Δ_A und analog B. Es ist nicht erforderlich, die beiden Überräume künstlich unabhängig zu wählen. Beide verwenden dasselbe R; beide Kerne sind Komplemente von im R.

**hergeleitet (Prosa)** — Diese Normalform ist in jedem Körper ohne bewegten Rahmen gültig. Für den Anschluss an die bisherige SC-Normierung kann man nach Konstantenkörpererweiterung gemeinsam den inneren Basiswechsel A_t→A_t H, B_t→H⁻¹B_t und unabhängig die äußeren Koordinaten wählen. Generisch sind die jeweils ausgewählten ersten Einträge bei A_t und B_t^T nicht null; reziproke Termreskalierungen erhalten die Brent-Identität. Die B-Normalisierung ist die des transponierten Produkts B^T A^T, nicht die unzulässige Identifikation der A- und B-Richtungen. Der Kreuzoperator unten ist in einer festen gemeinsamen inneren Basis definiert, sein Rang kann bei Wechsel dieser Basis variieren. Keine simultane FE- oder Hasse-Aussage wird für den Kreuzbeweis benötigt.

| A-Seite | B-Gegenstück nach Transposition |
|---|---|
| erster Faktor 3×2; J_A der Dimension m | erster Faktor m×2; J_B der Dimension 3 |
| K'_A der Dimension r−3m, S_A=J_A P_1 mit drei Multiplikatoren | K'_B ebenfalls Dimension r−3m nach eigener Normierung, S_B=J_B P_1 mit m Multiplikatoren |
| g_A=r−3m−dim S_A; ρ_{J,A}=3m−dim S_A | dieselben Definitionsformen für g_B, ρ_{J,B}, keine Identifikation der Werte |
| d_A=dim(K'_A P_1)−dim K'_A−ρ_{J,A}; Ω_A | entsprechende Definition d_B mit m Multiplikatoren und Ω_B |
| U_A=K'_A∩K^Ω_A, U_{S,A}=S_A∩U_A; q_A=codim_{K^Ω_A}((K'_A P_1)∩K^Ω_A) | entsprechende Räume mit B; d_{Ω,B}=dim((K'_B P_1)∩K^Ω_B)−dim U_B−ρ_{J,B}, sofern die zugehörigen FE-/Trägeridentitäten vorliegen |
| D_{S,A} aus (f,w)∈S_A×K'_A, w_Y=b₀f_Y | derselbe Paartyp mit eigener normierter B-Koordinate und Y_B |

**offen** — Die spezialisierten DIM-/Quadratikzeilen der A-Seite lassen sich nicht unverändert transponieren: auf B gibt es m−1 nichttriviale Richtungen und H_B⊆J_B hat höchstens Dimension 3. Die analogen Raumdefinitionen sind keine nachgewiesenen neuen LP-Zeilen. Der folgende Kreuzbeweis benutzt ausschließlich (1)–(3).

## 2. Teilfrage 2 — ein gemeinsamer Kreuzraum

### 2.1 Alternierender Operator und gemeinsame Kernbilanz

**hergeleitet (Prosa)** — Definiere D:K^r→V mit Spalten

$$D_t=a_{t0}\otimes b_{t1}-a_{t1}\otimes b_{t0},\qquad \rho_\times=\operatorname{rk}D.$$

Schreibe x∈X als (x_0,x_1)∈(K^r)^2. Aus (2) folgt exakt

$$(L_A-L_B)x=(-Dx_1,Dx_0).\tag{4}$$

Das gilt auch bei 2=0: das Minuszeichen wird dann zum Pluszeichen, ohne dass der Operator verschwindet. Schreibe E:V→K^r für y↦(c_t(y))_t. Aus (1) folgt DE=0 und E ist injektiv. Insbesondere ρ×≤r−3m. Mit K_A=ker L_A, K_B=ker L_B und S×=K_A∩K_B folgt

$$S_\times=K_A\cap(\ker D)^2,\qquad \dim S_\times=2(r-3m-\rho_\times).\tag{5}$$

Beweis der Dimensionsgleichheit: (ker D)^2 enthält R(Y), auf dem L_A die Inverse von R ist. Die Einschränkung von L_A auf (ker D)^2 ist also surjektiv auf Y der Dimension 6m; ihr Kern ist nach (4) genau S×. Insbesondere gilt sogar die direkte Summe (ker D)^2=R(Y)⊕S×. Der skalare Kreuzquotient ker D/im E hat Dimension k×=r−3m−ρ×, also dim S×=2k×.

**hergeleitet (Prosa)** — Ein Term D_t verschwindet genau dann, wenn A_t und B_t Rang eins besitzen und die beiden inneren Richtungen (Zeile von A_t bzw. Spalte von B_t) proportional sind. Denn ein Rang-zwei-A_t hat zwei unabhängige Spalten, so dass D_t=0 beide B-Zeilen null machen würde; analog für B_t. Bei Rang eins auf beiden Seiten ist D_t ein skalares Vielfaches eines nichtnulligen reinen Tensors, und der Skalar ist die Determinante der beiden inneren Richtungen. Damit ist

$$\dim(P_A\cap P_B)=z_\times:=\#\{t:D_t=0\}.$$

Diese Schnittmenge ist in S× enthalten. Die beiden Quotientenabbildungen

$$S_\times\to K_A/P_A,\qquad S_\times\to K_B/P_B$$

haben gemeinsamen Kern P_A∩P_B. Ihre direkte Kombination liefert deshalb eine **Injektion**

$$S_\times/(P_A\cap P_B)\hookrightarrow (K_A/P_A)\oplus(K_B/P_B).\tag{6}$$

Dies ist die gemeinsame, nicht doppelt zählbare Restdimension. Rang-Nullität gibt M2.1. Zudem 0≤z×≤2k×. Hier werden keine lokalen Trägeradditivitäten angenommen.

### 2.2 Zweite Kreuzzeile: tatsächliche Kreuzbildränge und (2,2)-Terme

**hergeleitet (Prosa)** — Sei J_A=(L_A−L_B)(P_A), J_B=(L_A−L_B)(P_B), mit j_A,j_B ihren Dimensionen. Beide liegen im selben Raum (im D)^2. Die Einschränkung von L_A−L_B auf K_A und auf K_B ist jeweils surjektiv auf (im D)^2: Jede x∈X ist R(y)+k_A, und die Differenz verschwindet auf R(Y); analog B. Wegen (3) folgt

$$0\le2\rho_\times-j_A\le\Delta_A,\qquad 0\le2\rho_\times-j_B\le\Delta_B.\tag{7}$$

Die Restdimension in (6) lässt sich genauer bezahlen: dim(S×∩P_A)=dim P_A−j_A und dim(S×∩P_B)=dim P_B−j_B. Also ist die Kodimension von S×∩P_A in S× genau Δ_A−(2ρ×−j_A), analog B. Da beide Teilräume Schnittdimension z× haben, ergibt die Grassmann-Ungleichung

$$\boxed{\Delta_A+\Delta_B\ge 2k_\times-z_\times+(2\rho_\times-j_A)+(2\rho_\times-j_B).}\tag{M2.2}$$

Die beiden Defekte bezahlen gemeinsam die Schnittrestgröße, nachdem ihre jeweiligen Kreuzbildverluste bereits abgezogen sind.

**hergeleitet (Prosa)** — Für den direkten Bezug auf die (2,2)-Terme setze V_11=span{D_t:Typ(1,1)}, ρ_11=dim V_11 und

$$\tau_{22}=\dim\big((V_{11}+\operatorname{span}\{D_t:\text{Typ}(2,2)\})/V_{11}\big).$$

Auf P_A tragen nur die Typen (1,1) und (1,2) bei, jeder mit höchstens einer Kreuzbilddimension. Nach Projektion auf (im D/V_11)^2 verschwinden die (1,1)-Beiträge. Die projizierte Bilddimension von J_A ist daher höchstens n12. Wegen (7) ist die Kodimension des projizierten Bildes höchstens Δ_A. Analog ist die entsprechende B-Bilddimension höchstens n21. Folglich

$$2(\rho_\times-\rho_{11})\le \min(n_{12}+\Delta_A,\ n_{21}+\Delta_B).\tag{8}$$

Da τ22≤ρ×−ρ11, insbesondere

$$\boxed{4\tau_{22}\le n_{12}+n_{21}+\Delta_A+\Delta_B.}\tag{M2.3}$$

Mit n12+n21=2(6m−r−n22)+Δ_A+Δ_B ist dies äquivalent zu

$$\boxed{\Delta_A+\Delta_B\ge 2\tau_{22}+n_{22}-(6m-r).}\tag{M2.4}$$

Die Zeile gilt für beliebigen Split-Defekt und ist in m homogen. Bei Δ_A=Δ_B=0 gilt n12=n21=0 (weil jede Rang-zwei-Spalte auf einer exakten Split-Seite auf der anderen Seite ebenfalls Rang zwei haben muss, aus der invertierbaren Diagonalblockgleichung). Dann erzwingt (8), dass die alternierenden Kreuzbilder sämtlicher (2,2)-Terme im Spann der (1,1)-Kreuzbilder liegen. Keine Behauptung, dass dies allein ℓ≤m erzwingt.

### 2.3 HK-Prüfung

**gerechnet (Programm)** — Jeweils alle 36m² Brent-Koeffizienten und exakte Ränge über F₂, F₃, F₁₀₁. Die drei Körper liefern dieselben Zahlen in diesem festen Koordinatenrahmen. HK3 ist der erste Dreierblock von HK6, HK4 nach `build_hk4_Z()` (hier mit exakt modularer Bestimmung der Ausgaben), HK5–HK8 aus `verfahren/`. In allen Fällen Δ_A=Δ_B=0, n12=n21=0, n11=4m, n22=m, τ22=0, j_A=j_B=2ρ×.

| m | ρ× | k× | z× | ρ11 | j_A=j_B |
|---:|---:|---:|---:|---:|---:|
|3|4|2|4|4|8|
|4|4|4|8|4|8|
|5|6|4|8|6|12|
|6|8|4|8|8|16|
|7|8|6|12|8|16|
|8|8|8|16|8|16|

**hergeleitet (Prosa)** — M2.1 und M2.2 sind in allen Kontrollen scharf, M2.3 ebenso (beide Seiten null). Die Positivkontrollen sagen nicht, dass die neuen Zeilen allein kurze Verfahren ausschließen. Kein hypothetischer Rahmen am Kern 24 wird als reales Verfahren behandelt.

### 2.4 Auswirkung auf die Steigung und Abbruch

**übernommen (Quelle)** — Am Kern 24 mit Δ_A=0, r=119, n22=25, n21=0 und n12=Δ_B liefert B2 schon Δ_B≥6. Es existiert bisher kein vollständiger Rahmen, an dem D, J_A,J_B berechnet werden könnten.

**hergeleitet (Prosa)** — In diesem Stratum reduziert sich M2.1 zu Δ_B≥2k×−z×. M2.3 liefert Δ_B≥2τ22. Ohne obere Kontrolle von Δ_B oder einen Widerspruch zu den vollständigen Brent-Daten reichen solche Untergrenzen dort nicht weiter. Der allgemeine Kreuzraum ist zwar gemeinsam definiert und bezahlt, aber die bisherige Buchhaltung enthält keine Untergrenze für seine Restgröße, die eine lineare Einsparung 5m−r ausschließt.

**hergeleitet (Prosa)** — Konkretes skalares Hindernis: Aus dem veröffentlichten N0+-Primalpunkt der Strategie ergeben sich bei m=219: r=1062, Δ_A=124, ℓ_A=376. (Alle übrigen A-Koordinaten wie in dieser Quelle.) Die folgenden Zusatzwerte verletzen keine der hier abgeleiteten skalaren Kreuzzeilen:

| Größe | Wert |
|---|---:|
|Δ_B|124|
|n11,n12,n21,n22|686,0,0,376|
|ρ×=ρ11|405|
|k×,z×,τ22|0,0,0|
|j_A,j_B|686,686|

Dabei ist 2ρ×−j_A=2ρ×−j_B=124 und M2.2 hat Gleichheit. M2.3 lautet 0≤248, M2.4 lautet 248≥376−252=124. Die beiden Split-Bilanzen gelten. Dies ist ein Zahlenzeuge für die Erweiterung des N0+-LP um die angegebenen Zeilen und die offensichtlichen Dimensionskappen, ausdrücklich kein tatsächliches Brent-Verfahren. Ein neues Gesamt-LP mit sämtlichen denkbaren B-seitigen Bedingungen wurde nicht gerechnet. Die Hasse-Erweiterung des LP wurde in diesem Auftrag nicht erneut geladen oder gelöst.

**offen** — Es fehlt eine Kopplung, die ρ×, z× oder τ22 mit den vorhandenen A-Defekten (g,d,d_Ω,q,u,...) so beschränkt, dass die rechte Seite in M2.2 oder M2.4 bei r/m≤4,9 tatsächlich zusätzliche Last erzeugt. Insbesondere ist der Fall ρ×=r−3m, τ22=0 nicht durch diese Zeilen verboten. Der Beweisversuch endet hier. Eine neue einseitige Untergrenze für Δ_B allein wäre gerade die im Auftrag ausgeschlossene Wiederholung des Kern-24-Problems. Keine Neuheitsbehauptung gegenüber sämtlichen übrigen Repo-Berichten oder der Literatur; neue Prosa zur Gegenlesung.

**Steigungszeile:** Mit der bisherigen N0+-Buchhaltung allein bleibt 354/73≈4,849315; kein neuer allgemeiner Steigungsgewinn aus M2.1–M2.4. Der Auftrag liefert die gemeinsame Normalform und den Kreuzraum, nicht den gewünschten universellen Defekt-Starrheitssatz.

## Anhang A — ausgeführter Code

**gerechnet (Programm)** — JavaScript, mit lesendem GitHub-Abruf am fixierten Commit. Der folgende Code ist der erfolgreiche Lauf. `tools.mcp__GitHub__fetch_file` ist der GitHub-Lesezugriff; bei lokaler Wiederholung kann `fetch` durch `JSON.parse(fs.readFileSync(...))` aus einem Checkout desselben Commits und `text` durch `console.log` ersetzt werden. Die Rechenlogik bleibt unverändert. HK4 wurde aus der genannten Konstruktion übertragen, die Ausgabekoeffizienten mit modularer Gauß-Elimination bestimmt. Alle Zahlenoperationen sind kleine ganze Zahlen exakt im JavaScript-Number-Bereich, keine approximativen Rangtests.

```javascript
const ref="157c8c71994f8821d1b4d5ed7aed6d8af7d6b936", repo="Justus42/matmul-rank-n2m";
const fetch=async m=>JSON.parse((await tools.mcp__GitHub__fetch_file({repository_full_name:repo,path:`verfahren/3x2x${m}-r${5*m}-hk71.json`,ref})).result.content).products.map(t=>[t.u,t.v,t.w].map(M=>M.map(a=>a.map(Number))));
const all=await Promise.all([5,6,7,8].map(fetch));const h3=all[1].slice(0,15).map(([A,B,C])=>[A,B.map(r=>r.slice(0,3)),C.map(r=>r.slice(0,3))]);
const mod=(a,p)=>(a%p+p)%p;
function rref(rows,p,ncol=rows[0]?.length||0){let a=rows.map(r=>r.map(x=>mod(x,p))),k=0;for(let j=0;j<ncol&&k<a.length;j++){let i=a.findIndex((r,i)=>i>=k&&r[j]!==0);if(i<0)continue;[a[k],a[i]]=[a[i],a[k]];let t=1;while(mod(t*a[k][j],p)!==1)t++;a[k]=a[k].map(x=>mod(x*t,p));for(i=0;i<a.length;i++)if(i!==k&&a[i][j]){let t=a[i][j];a[i]=a[i].map((x,l)=>mod(x-t*a[k][l],p))}k++}return [k,a]}
const rank=(rows,p)=>rref(rows,p)[0];
const ar=(n)=>Array.from({length:n},(_,i)=>i);
function hk4(p){const M=[[1,0,0],[0,1,0],[0,0,1],[1,1,1]],uv=[];const u=(r,v)=>r.map(x=>v.map(y=>x*y));const v=(x,y)=>[x,y].map(o=>ar(4).map(i=>o[i]||0));const add=(A,B)=>A.map((r,i)=>r.map((x,j)=>x+B[i][j]));for(let k=0;k<4;k++){let r=M[k];if(k%2===0){uv.push([u(r,[0,1]),v({[k]:1},{[k]:1})],[u(r,[1,-1]),v({[k]:1},{})])}else{uv.push([u(r,[1,-1]),v({},{[k]:1})],[u(r,[1,0]),v({[k]:1},{[k]:1})])}}
for(let a=0;a<4;a++){let b=(a+1)%4,r=M[a],s=M[b],d=r.map((x,i)=>x-s[i]);if(a%2===0){uv.push([add(u(r,[0,1]),u(s,[-1,0])),v({[a]:1},{[b]:-1})],[u(d,[0,1]),v({},{[a]:1,[b]:1})],[u(d,[1,0]),v({[a]:1,[b]:1},{})])}else{uv.push([u(d,[0,1]),v({},{[a]:1,[b]:-1})],[u(d,[1,0]),v({[a]:1,[b]:-1},{})],[add(u(r,[1,0]),u(s,[0,-1])),v({[b]:1},{[a]:1})])}}
let aug=[];for(let i of ar(3))for(let a of ar(2))for(let b of ar(2))for(let j of ar(4))aug.push(uv.map(([A,B])=>A[i][a]*B[b][j]).concat(ar(12).map(k=>+(a===b&&k===4*i+j))));let [k,R]=rref(aug,p,20);if(k!==20)throw Error("HK4 rank");return uv.map(([A,B],t)=>[A,B,ar(3).map(i=>R[t].slice(20+4*i,24+4*i))])}
function test(m,T,p){let r=T.length,N=3*m;let D=[],D11=[],D22=[],z=0,cnt=[0,0,0,0],JA=[],JB=[];let C=T.map(t=>t[2].flat());let check=0;
for(let i of ar(3))for(let a of ar(2))for(let b of ar(2))for(let j of ar(m))for(let k of ar(N)){let s=T.reduce((s,[A,B,C])=>s+A[i][a]*B[b][j]*C[Math.floor(k/m)][k%m],0);if(mod(s-(+(a===b&&k===i*m+j)),p))throw Error("Brent");check++}
for(let [A,B,C] of T){let a=rank(A,p),b=rank(B,p),d=A.flatMap(row=>ar(m).map(j=>mod(row[0]*B[1][j]-row[1]*B[0][j],p)));cnt[2*(a-1)+(b-1)]++;D.push(d);if(a===1&&b===1)D11.push(d);if(a===2&&b===2)D22.push(d);if(d.every(x=>x===0))z++;
for(let [M,J] of [[A,JA],[ar(m).map(i=>[B[0][i],B[1][i]]),JB]])if(rank(M,p)===1){let v=M.find(row=>row.some(x=>mod(x,p)));let k=[-v[1],v[0]];J.push(k.flatMap(x=>d.map(y=>mod(x*y,p))))}}
let [n11,n12,n21,n22]=cnt,da=r+n21+n22-6*m,db=r+n12+n22-6*m,rho=rank(D,p),k=r-N-rho,ra=rank(JA,p),rb=rank(JB,p),rho11=rank(D11,p),rho22=rank(D11.concat(D22),p)-rho11;
if(!(2*k<=da+db+z&&2*rho-ra<=da&&2*rho-rb<=db&&4*rho22<=n12+n21+da+db))throw Error("cross");
text(`HK${m} F${p} Brent=${check} n=${cnt.join(",")} DA=${da} DB=${db} z=${z} rho=${rho} k=${k} JA=${ra} JB=${rb} rho11=${rho11} rho22mod11=${rho22}`)
}
for(let p of [2,3,101]){for(let m=3;m<=8;m++)test(m,m===3?h3:m===4?hk4(p):all[m-5],p)}
```

Hinweis: JA/JB im Programm werden ohne den festen invertierbaren inneren Vierteldrehungsoperator aus (4) aufgebaut; ihre Dimensionen stimmen deswegen genau mit j_A,j_B überein. M2.2 und (8) wurden anhand der ausgegebenen Werte zusätzlich in Prosa ausgewertet (nicht als separate `if`-Zeilen im Programm).

## Anhang B — unveränderte Rohausgabe

**gerechnet (Programm)** — Erster Lauf: ein Übertragungsfehler in HK4 (`v({[a]:1,[b]:1},{})` statt `v({[b]:1},{[a]:1})` beim letzten Term des zweiten Paartyps) wurde von der vollständigen Brent-Prüfung erkannt. Abbruchausgabe:

```text
HK3 F2 Brent=324 n=12,0,0,3 DA=0 DB=0 z=4 rho=4 k=2 JA=8 JB=8 rho11=4 rho22mod11=0
Script error:
Error: Brent
    at test (exec_main.mjs:12:210)
    at exec_main.mjs:19:46
```

Nach Korrektur erfolgreicher Lauf (unverändert):

```text
HK3 F2 Brent=324 n=12,0,0,3 DA=0 DB=0 z=4 rho=4 k=2 JA=8 JB=8 rho11=4 rho22mod11=0
HK4 F2 Brent=576 n=16,0,0,4 DA=0 DB=0 z=8 rho=4 k=4 JA=8 JB=8 rho11=4 rho22mod11=0
HK5 F2 Brent=900 n=20,0,0,5 DA=0 DB=0 z=8 rho=6 k=4 JA=12 JB=12 rho11=6 rho22mod11=0
HK6 F2 Brent=1296 n=24,0,0,6 DA=0 DB=0 z=8 rho=8 k=4 JA=16 JB=16 rho11=8 rho22mod11=0
HK7 F2 Brent=1764 n=28,0,0,7 DA=0 DB=0 z=12 rho=8 k=6 JA=16 JB=16 rho11=8 rho22mod11=0
HK8 F2 Brent=2304 n=32,0,0,8 DA=0 DB=0 z=16 rho=8 k=8 JA=16 JB=16 rho11=8 rho22mod11=0
HK3 F3 Brent=324 n=12,0,0,3 DA=0 DB=0 z=4 rho=4 k=2 JA=8 JB=8 rho11=4 rho22mod11=0
HK4 F3 Brent=576 n=16,0,0,4 DA=0 DB=0 z=8 rho=4 k=4 JA=8 JB=8 rho11=4 rho22mod11=0
HK5 F3 Brent=900 n=20,0,0,5 DA=0 DB=0 z=8 rho=6 k=4 JA=12 JB=12 rho11=6 rho22mod11=0
HK6 F3 Brent=1296 n=24,0,0,6 DA=0 DB=0 z=8 rho=8 k=4 JA=16 JB=16 rho11=8 rho22mod11=0
HK7 F3 Brent=1764 n=28,0,0,7 DA=0 DB=0 z=12 rho=8 k=6 JA=16 JB=16 rho11=8 rho22mod11=0
HK8 F3 Brent=2304 n=32,0,0,8 DA=0 DB=0 z=16 rho=8 k=8 JA=16 JB=16 rho11=8 rho22mod11=0
HK3 F101 Brent=324 n=12,0,0,3 DA=0 DB=0 z=4 rho=4 k=2 JA=8 JB=8 rho11=4 rho22mod11=0
HK4 F101 Brent=576 n=16,0,0,4 DA=0 DB=0 z=8 rho=4 k=4 JA=8 JB=8 rho11=4 rho22mod11=0
HK5 F101 Brent=900 n=20,0,0,5 DA=0 DB=0 z=8 rho=6 k=4 JA=12 JB=12 rho11=6 rho22mod11=0
HK6 F101 Brent=1296 n=24,0,0,6 DA=0 DB=0 z=8 rho=8 k=4 JA=16 JB=16 rho11=8 rho22mod11=0
HK7 F101 Brent=1764 n=28,0,0,7 DA=0 DB=0 z=12 rho=8 k=6 JA=16 JB=16 rho11=8 rho22mod11=0
HK8 F101 Brent=2304 n=32,0,0,8 DA=0 DB=0 z=16 rho=8 k=8 JA=16 JB=16 rho11=8 rho22mod11=0
```

**Steigung am Ende:** 354/73 bleibt die Vergleichsschranke; keine neue Steigung hergeleitet.
