Außerhalb der Stufen, ungeprüft, kein Status.

# Ecke 402/83, Viererschicht und ein linearer Schnitt aus dem gemeinsamen Paarraum

## 0. Rahmen und Ergebnis

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, fixierter SHA `42fbe80c8a221aca6e45e106439f3fe9727f681a`. Auftrag `erkundung/steigung-150-31/auftrag-chatgpt-ecke-deltaA-vier.md`. Gelesen ausschließlich die dort genannten sechs Dateien: `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md` (FQ, einschließlich A.1–A.3), `chatgpt-restprofile-9-11.md` (RP, §§0,3,5,6.1,6.3), `chatgpt-b10-b11-deltaA-zwei-gram.md` (G2), `chatgpt-e11-deltaA-eins-gram.md` (G1), jeweils unter `erkundung/char2-allgemein/`, sowie `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` (GR, §0, §§4–6) und `claudecode-606-char2.md` (CC, §§0–3 einschließlich Kurzfassung). Die in diesen Dateien genannten weiteren Quellen, insbesondere die Lean-Dateien und die ausgeschlossenen Dateien, wurden nicht geöffnet. Die früheren Rahmen- und Rangidentitäten werden aus diesen Quellen übernommen, nicht erneut aus ihren Lean-Satzkörpern kontrolliert.

**hergeleitet (Prosa)** — Ergebnis: Die LP-Zeilen tragen im gemeinsamen bewegten Rahmen; die vier Bezugswerte werden exakt reproduziert. Die Aussage über E₁₁ in FQ §2.4 bedarf einer Korrektur: Acht Hilfstupel in dessen Viererschicht haben B+R=4. K2 trägt. Der Beweisversuch ergibt einen neuen homogenen Schnitt, der auch bei **nicht** voller Ratio-Sättigung gilt. Definiere den Paarraum mit erster Komponente in S und dessen Delta-Kernzahl

\[
 \mathscr D_S=\{(f,w)\in S\times K':w_Y=b_0f_Y\},\qquad
 D_S=\dim\mathscr D_S,\qquad a''_S=\dim\{f\in S:b_0f\in K'\}.
\]

**hergeleitet (Prosa)** — Die neue gemeinsame Abrechnung (§5) lautet

\[
 \boxed{2s+B+R+2a''_S\le 3D_S+u_S+3\nu.}\tag{N0}
\]

**hergeleitet (Prosa)** — Insbesondere folgt mit den bereits verfügbaren Kappen

\[
 \boxed{2s+B+3R\le 3g+4u_S+3d_\Omega+3q+3\nu.}\tag{N1}
\]

**hergeleitet (Prosa)** — Der Schnitt gilt charakteristikfrei, ist nicht auf d=1 oder S=K′ begrenzt und benötigt weder den Diagonalkern noch volle Sättigung. Bei g=0, u=2d, ν=0 und B+R=4d erzwingt er s+R≤5d, statt der an der alten Ecke verlangten Größe s=16d/3. Das exakte LP ergibt mit (N1), sogar ohne LPQ, die Steigung **1647/340**. Ein ganzzahliges Dualzertifikat in §5.5 liefert die stärkere gewichtete Form

\[
 \boxed{15m+28v+131e+53h^*+13R\le68x,\qquad 1647m\le340r.}\tag{N2}
\]

**offen** — Neue Prosa, unabhängig gegenzulesen. Keine Lean-Ausführung, keine Repo-Änderung, keine Suche nach Brent-Verfahren. Die kleine Viererschicht wird durch (N0) allein nicht ausgeschlossen; die neue Steigung benötigt keine solche vollständige Kleinfallentscheidung. Keine Behauptung, dass die neue LP-Ecke algebraisch realisierbar oder diese Steigung optimal unter allen denkbaren Schnitten sei.

## 1. Kontrollpunkt 1 — jede Programmzeile

**übernommen (Quelle)** — Notation wie RP §0 und GR §0. V=F^r über dem gemeinsamen bewegten SC/FE-Rahmen F=k(z), nötigenfalls Konstantenkörpererweiterung. K′=ker Γ, S=JP₁⊆K′, C=K′P₁, P:V→V/C, U=K′∩F^Ω, U_S=S∩U. a=(1,a₁,a₂), b=(b₀,b₁,b₂), c_i=b_i−a_ib₀, c_i|Y=0. H={h∈J:a₁h,a₂h∈J}, W=V₀={h∈H:a₁h,a₂h∈H}, n=dim H, s=dim W, v=n−s. ψ(j)=(π(j)+b₀j)|Ω, ℬ=ψ(H), B=dim ℬ, E=ker ψ|H, N=n−B, T=W∩E, t=dim T. EE als Raum ist u₁(E)+u₂(E), im LP bezeichnet `EE` dessen Dimension. `h` im Code steht für h*. Die Fehler u_i, w_i und u_B, w_B sind die gerichteten bzw. globalen Brent-Fehler, nicht die Dimensionszahl u. δ_T ist der Verlustterm des Dreieckszeugen in der korrigierten Fassung GR. Alle Größen des LP sind nichtnegative reelle Relaxationsvariablen; normiert m=1, Ziel min x mit x=5r−24m vor Normierung.

**hergeleitet (Prosa)** — Die folgende Tabelle deckt sämtliche Zeilen von `model` in FQ A.2 ab. Die angegebenen Fundstellen bezeichnen ausschließlich geöffnete Dateien. Bei übernommenen Paket-Sätzen ist die Herleitung innerhalb des gelesenen Quellenbestandes (nicht die unabhängige Lean-Implementierung) maßgeblich. Alle Zeilen sind notwendige Bedingungen unter den angegebenen Rahmenannahmen, keine Hinlänglichkeit.

| LP-Zeile | Fundstelle / Rechnung |
|---|---|
| x=v+g+2d+2e+h* (DIM1) | RP §0 (3); GR §5.1 |
| 5s=3m−8x+10g+15d+15e+5h* (DIM2) | RP §0 (3); GR §5.1 |
| 5n=3m−3x+5g+5d+5e (DIM3) | GR §5.1; folgt auch aus DIM1, DIM2 und n=s+v |
| v=n−s | RP §0 Definition |
| s≤t+B | RP §0 (3); ψ auf W hat Kern T |
| 2t≤B+EE | GR §5.1; CC §2.3, C_T=c₁T+c₂T⊆ℬ+EE\|Ω |
| 2t≤B+2ν | GR §5.1; Projektion modulo U, Y-Fehler beider Richtungen |
| 2t≤B+2R | GR §5.1; EE≤2R |
| EE≤d | RP §0 (3), EE⊆A, dim A=d |
| EE≤2R | GR §5.1, maximale generische Ränge auf E |
| B+R≤ε+σ | RP §0 (2),(3); CC §2.1, Paarrang |
| ε≤g+2d | RP §0 (3); CC §2.1 |
| ν+σ≤g+2d | RP §0 (3); CC §2.1; GR §5.1 |
| ν≤ε | GR §5.1, Restriktionsrang |
| t≤s | T⊆W |
| t≤n−B | T⊆E, dim E=n−B |
| B≤n | Rang ψ\|H |
| R≤d | EE⊆A, R≤dim EE |
| s≤t+3κ+4ν | CC §2.3, R43; GR §5.1 |
| κ≤B | CC §2.3, κ=dim(ℬ+C_T)−2t, dim C_T=2t |
| κ≤B+EE−2t | CC §2.3, C_T⊆ℬ+EE\|Ω |
| B+R≤2g+4d−ν (Q19) | CC §2.1; GR §4, Summe aus drei Paar-/Fehlerrangzeilen |
| 6(n−B)≤n+5v+4ν+h*+3EE+δ_T (LPQ) | GR §5.1, Q12 und Q20 plus korrigierte C4; RP §0 (4) |
| δ_T≤h*+v+B | RP §0 (4); GR §5.3 (C7, Kappe ohne Zusatzannahme) |
| δ_T≤2v+B | RP §0 (4); GR §5.4 |
| δ_T≤2(n−B) | RP §0 (4); GR §§5.3–5.5 |
| δ_T=0 (wenn lpq=False) | Reine Hilfsvariable ohne quadratische Zeile, beliebige Nullwahl erlaubt; mit LPQ ist δ_T=0 nur die alte symmetrische Abrechnung bei 2≠0 (CC §2.2, GR §5.1) oder bedingter Transfertest |
| d_Ω≤d | RP §3 (14), Quotientenraum C/(K′⊕Z) |
| q≤g+d | RP §0 (3) |
| u+ν≤g+d_Ω+q | RP §3 (15),(16), ν≤ℓ₀ |
| u_S≤u | Definition |
| u_S≤d+q | RP §3 (14); Rang-Nullität von Pb₀ auf U_S |
| σ≤u_S | RP §3 (16); CC §2.1, W_λ⊆S∩U |
| ε−ν≤u_S | RP §3 (16), erste gerichtete Fehler in S, Y-Kern in U |
| ε+σ≤g+u+d_Ω+q | RP §3 (16), dim Paarraum; G1 (G2),(G4) und G2 (6),(9) |
| Nichtnegativität | Definition als Dimensionen/Ränge/Defekte; DIM1 liefert auch x≥0 |

**hergeleitet (Prosa)** — Die scheinbar auf d=1 beschränkte Überschrift von RP §3 ist für die acht dort entnommenen LP-Zeilen unschädlich: Ihre Rechnungen verwenden nur U⊕Z⊆C∩F^Ω, dim C=3m+g+d, die vollen Y-Summen und Rang-Nullität. Im Einzelnen mit ρ_J=6m−r+g und d_Ω=dim(C∩F^Ω)−u−ρ_J gilt

\[
 |\Omega|=\rho_J+u+d_\Omega+q,\quad
 \Delta_A=r+|\Omega|-6m=g+u+d_\Omega+q,
 \quad \ell_0=2\dim K'_Y-|Y|=g+d_\Omega+q-u.\tag{1}
\]

**hergeleitet (Prosa)** — Hier kommt F^Y=K′_Y+b₀K′_Y aus RP §3; dim K′_Y=r−3m−u. Die Menge M_{Y,0}={f_Y∈K′_Y:b₀f_Y∈K′_Y} hat Dimension ℓ₀. Der Paarraum 𝒟 hat daher Dimension 2u+ℓ₀=Δ_A, denn beide Ω-Lifts sind frei um U. Kein d=1-Schritt. Für u_S≤d+q hat Pb₀|U_S Kern A∩U der Dimension ≤d und Bild in P(F^Ω) der Dimension ≤q. Die Fehler in den beiden Richtungen sind durch die Brent-Paare auf J³₀ gegeben; im bewegten Rahmen ist u_B sogar S-wertig (GR §0). Die Maximalränge R und ν auf H bzw. H_λ werden durch eine gemeinsame gute Richtung erreicht (GR §5.1). Eine zweite unabhängige generische Richtung kann mit denselben oberen Ranggrenzen gewählt werden. Kein Wechsel in einen inkompatiblen Rahmen.

**hergeleitet (Prosa)** — Kontrolle LPQ: L=dim HP₂≤n+5v (Q12, GR §5.1); q_Y≤4ν+h* (Q20, gleiche Stelle). Rang-Nullität auf E⁶ und die Dreiecksabschätzung 6N≤L+q_Y+3dim EE+δ_T liefern die LP-Zeile, wobei die korrigierten Kappen aus GR und nicht die vorläufige schwächere (D)-Fassung von CC zu verwenden sind. Die LP-Sonderfälle mit lpq=False löschen das ganze Quadrikbudget, nicht nur den Verlust. Damit können sie charakteristikfrei verwendet werden. Keine der in A.2 als Basismodell verwendeten Zeilen ist nach der gelesenen Kette unbegründet. Der Zusatz `u<=d` und die übrigen Was-wäre-wenn-Zeilen werden nicht als Eingänge übernommen.

### 1.1 Fehlende Schnitte

**hergeleitet (Prosa)** — Ja, als **exaktes endliches Profil** ist die Ecke längst abgeschnitten: GR §5.4 gibt für s≥2 die K39b-Folge v≥3 und das daraus folgende 83x≥18m+105. Auf der Ecke ist s=48m/83>0, bei jeder ganzzahligen Skalierung s≥2, aber v=0. Zudem liefert GR §5.5 bei N>0 die Kappe δ_T≤2N−1, also 3n+1≤4B+5v+4ν+h*+3EE; auf m=83 scheitert 145≤144. Die K1-Kappe 2N−2 aus FQ §3.1 ist unter dem dort ausdrücklich erforderlichen Körpererweiterungseingang ebenfalls affin. Nach Normierung und m→∞ verschwindet jeweils der konstante Zusatz. Diese Schnitte ersetzen deshalb keinen neuen homogenen Steigungshebel.

**hergeleitet (Prosa)** — Weitere schon hergeleitete, aber nicht ausdrücklich kodierte notwendige Bedingungen: R≤n−B und R≤ε (Paarränge); u−g≤u_S (RP (14)); das feinere q_Y≤h*+min(4ν,2ν+v) aus GR §5.1 zusammen mit q_Y≤ℓ₀; Kernbudget 6N≤L+h*+3B+3η−s aus RP §0 (4) (volle allgemeine Prosa-Fassung als solche gekennzeichnet); P11 bei d=0; weitere nichtlineare Bedingungen bei voller Gleichheit, beispielsweise s≤t wenn R=ν=0 und B=2t. An der alten Ecke sind R=ν=0, B=36m/83, t=12m/83, N=12m/83; insbesondere B≠2t. GR §5.4 prüft die übrigen angeführten Rangbudgets dort explizit (etwa η=0, k_H=L=48m/83). Keiner dieser hier kontrollierten schon vorhandenen **homogenen** Schnitte verwirft den angegebenen Punkt. Der neue Schnitt (N1) aus §5 tut dies.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 1: **trägt mit Korrektur** der Vollständigkeitsinterpretation. Alle Basiszeilen haben Fundstellen, doch ein LP-Optimum ist keine mögliche tatsächliche Zerlegung. Die alten affinen Schnitte fehlen, ein neuer homogener Schnitt wird unten hergeleitet.

## 2. Kontrollpunkt 2 — exakte rationale Arithmetik

**hergeleitet (Prosa)** — Das unabhängige Skript in Anhang A löst die Primalprogramme mit `sympy.solvers.simplex.linprog` in rationaler Arithmetik und prüft anschließend alle Ungleichungen, Gleichungen, Nichtnegativitäten und Zielfunktionswerte exakt. Für das Dual wird lediglich die Stütze eines Zertifikats durch HiGHS vorgeschlagen; die Multiplikatoren werden anschließend durch rationale Gauß-Elimination ermittelt, nicht aus Fließkommazahlen zurückgerundet. Jede Vorzeichen- und Komponentenbedingung sowie die starke Dualwertgleichheit werden in exakter Arithmetik kontrolliert. Der Primalpunkt ist unabhängig vom Float-Vorschlag. Die anfänglich versuchte direkte symmetrische Dualformulierung in SymPy meldete bei redundanten Gleichungen und dem Nullzielfunktionsanteil `UnboundedLPError`; diese Implementierungsroute wurde verworfen, die nachfolgende exakte Zertifikatsprüfung ist davon unabhängig. Die vollständige Rohausgabe des erfolgreichen Skripts steht im Anhang.

| Modell | x/m exakt | r/m exakt |
|---|---:|---:|
| nur Kette | 6/31 | 150/31 |
| Kette+Q19+LPQ ohne R43 | 78/373 | 1806/373 |
| volles A.2 | 18/83 | 402/83 |
| volles A.2 mit δ_T=0 | 6/25 | 606/125 |
| bedingt u≤d | 12/47 | 228/47 |
| K2, nur B+R≤Δ_A | 18/83 | 402/83 |
| neu (N1), auch ohne LPQ | 15/68 | 1647/340 |

**hergeleitet (Prosa)** — Exakte alte Ecke (Skalierung m=83; alle nicht genannten LP-Größen null):

| Größe | Wert |
|---|---:|
| m,r,x | 83,402,18 |
| d | 9 |
| n,s | 48,48 |
| B,t,N | 36,12,12 |
| ε,σ,u,u_S | 18,18,18,18 |
| d_Ω,q | 9,9 |
| κ,δ_T | 12,24 |

**hergeleitet (Prosa)** — ℓ₀=g+d_Ω+q−u=0, Δ_A=4d=36. Einsetzen in DIM1–DIM3 ergibt 18=2·9, 240=249−144+135 und 240=249−54+45. LPQ wird 72≤48+24, R43 wird 48≤12+36, Q19 wird 36≤36. Der Punkt erfüllt die komplette A.2-Liste exakt.

### 2.1 Kurzes ganzzahliges Zertifikat für 402/83

**hergeleitet (Prosa)** — Das folgende Zertifikat ist eine einfachere Wahl als die vom Rechenlauf gelieferte (dieser gibt im Anhang ebenfalls alle Multiplikatoren). Alle Zeilen werden in der Konvention LHS≤0 bzw. LHS=RHS verwendet. Multipliziere die R43-Zeile mit 5, κ≤B+EE−2t mit 15, s≤t+B mit 25. Die Summe ist 30s−40B−15EE−20ν≤0. Addiere 15·(EE−2R≤0) und 40·(B+R−2g−4d+ν≤0). Ergebnis

\[
30s-80g-160d+20\nu+10R\le0.\tag{2}
\]

**hergeleitet (Prosa)** — Für das duale Zertifikat subtrahiere die gerade gewichteten fünf Ungleichungen von 65·DIM1 + 6·DIM3 + 30·(v−n+s=0), wobei DIM1 als x−v−g−2d−2e−h*=0 und DIM3 als 5n+3x−5g−5d−5e=3m geschrieben wird. Die Zeilenidentität lautet

\[
83x\ \ge\ 18m+35v+15g+160e+65h^*+20\nu+10R.\tag{3}
\]

**hergeleitet (Prosa)** — Anders ausgedrückt: Der Vektor 83e_x ist gleich 65·DIM1 + 6·DIM3 + 30·(v−n+s) minus den gewichteten fünf ≤-Zeilen plus dem nichtnegativen Rest 35e_v+15e_g+160e_e+65e_h+20e_ν+10e_R. Dies sind explizite duale Multiplikatoren (durch 83 für Ziel x). Q19 darf bei Bedarf durch die Summe der drei ursprünglichen Paarzeilen ersetzt werden, jeweils mit demselben Gewicht 40. Mit x=5r−24m folgt 402m≤83r; die exakte Ecke erreicht Gleichheit. Alle Gewichte der ≤-Zeilen sind nichtnegativ. Unabhängig vom LPQ-Verlust und der Charakteristik, wie bereits GR §5.2.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 2: **trägt**. Die vier Werte und die alte Ecke stimmen exakt; rationale Primal- und Dualzertifikate liegen vor. Die neue Rechnung geht über eine Rückrundung von Gleitkommalösungen hinaus.

## 3. Kontrollpunkt 3 — Schicht Δ_A=4

**hergeleitet (Prosa)** — Für die drei kleinen Profile gilt g=0,d=1,n=4; aus (1), 0≤d_Ω,q≤1 und ℓ₀≥0 folgt

\[
 4=u+d_\Omega+q\le 2(d_\Omega+q)\le4.
\]

**hergeleitet (Prosa)** — Damit exakt u=u_S=2, d_Ω=q=1, ℓ₀=ν=q_Y=0. RP §3 (15),(16) liefern außerdem ℓ=g+d+q−u=0 und a_U=dim(A∩U)=1. Weil S=K′ und ℓ₀=0 ist 𝒟=U×U. Ferner a''=a_b∈{0,1}, EE⊆U und η=0 (RP (16)); für R=1 gilt e_Ω=1, für R=0 e_Ω=0. Die Größen stimmen also mit den auf d=1 skalierten Ω-/Y-Daten der alten Ecke überein, nicht aber mit der ganzen Ecke: Dort ist v=0, s=16/3, B=4, t=4/3; in den kleinen B-Profilen v=3,s=1 und in E₁₁ v=4,s=0.

**hergeleitet (Prosa)** — Die Formulierung in FQ §2.4 „nur ist dort B+R≤3 statt 4“ ist für die B-Profile korrekt, aber nicht für E₁₁. Bei B₁₀/B₁₁ und B+R=4 läge die vollständige Paarsättigung auf H mit ν=0, u_S=u=2, s=1>0 vor; das Sättigungslemma RP §5.1 schließt sie aus. Folglich B+R≤3, also ein ganzzahliges Defizit von mindestens eins. Das ist keine neue allgemeine homogene Schranke: RP §5.1 benutzt wesentlich u≤2 und W≠0. Bei E₁₁ fehlt W, und RP §5.2 erfasst dort nur gewisse Sättigungen mit k_H≥10.

**hergeleitet (Prosa)** — Das eigene reduzierte Enumerationsskript Anhang B reproduziert die Zahlen aus FQ A.1 für Δ_A=4. Es benutzt exakt dieselben notwendigen Filter, nach der obigen Spezialisierung; keine Prosa-Ausschlüsse in anderen Schichten sind relevant. Die Charakteristik ≠2-Zahlen für B dienen ausschließlich dem Filtervergleich, nicht der Aufhebung älterer spezieller Ausschlüsse. Die Tabelle gibt die Anzahl vor neuen Schnitten an, aufgeteilt nach Schlupf 4−(B+R).

| Profil | Char. | Schlupf 0 | Schlupf 1 | Schlupf 2 | Schlupf 3 | Summe |
|---|---:|---:|---:|---:|---:|---:|
| B₁₀ | 2 | 0 | 36 | 32 | 0 | 68 |
| B₁₁ | 2 | 0 | 96 | 112 | 0 | 208 |
| E₁₁ | 2 | 8 | 54 | 74 | 26 | 162 |
| B₁₀ | ≠2 | 0 | 24 | 24 | 0 | 48 |
| B₁₁ | ≠2 | 0 | 72 | 80 | 0 | 152 |
| E₁₁ | ≠2 | 8 | 39 | 45 | 4 | 96 |

**hergeleitet (Prosa)** — Die acht voll gesättigten E₁₁-Tupel (je Charakteristik) haben ε=σ=2, p=1, t=0 und folgende (k_H,L,B,R,a_b)-Projektionen: (k_H,3k_H−12,3,1,1) für k_H=7,8,9,10,11, und (k_H,3k_H−12,4,0,0) für k_H=7,8,9. Diese acht sind notwendige Filtertreffer, keine Realisierungen. Insbesondere wäre ein universeller Schlupfschnitt mit θ>0 und B+R≤Δ_A−θu in E₁₁ noch nicht aus dem alten Sättigungslemma gewonnen. Der neue Schnitt unten liefert stattdessen eine lineare Kostenbedingung unter Mitrechnung von s.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 3: **trägt mit Korrektur**. Die Ω-/Y-Daten stimmen exakt für alle drei Viererschichten. B+R≤3 gilt nur für die zwei B-Profile, nicht für die vollständige E₁₁-Filterliste.

## 4. Kontrollpunkt 4 — K2, einschließlich der Vorzeichen

**hergeleitet (Prosa)** — Setze 𝒟={(f,w)∈K′²:w_Y=b₀f_Y}, δ(f,w)=b₀f−w∈F^Ω, A″={f∈K′:b₀f∈K′}, a″=dim A″. Aus (1) gilt dim 𝒟=Δ_A. Der Isomorphismus ker δ≅A″ ist f↦(f,b₀f), daher dim δ(𝒟)=Δ_A−a″. Beide Komponenten eines globalen Brent-Paars liegen in K′; im bewegten Rahmen liegt die erste sogar in S (GR §0). Für j∈J³₀ folgt durch Ausmultiplizieren

\[
 \begin{aligned}
 \delta(u_B(j),w_B(j))
 &=b_0\sum a_i\pi(j_i)-b_0\Theta(j)-\sum b_i\pi(j_i)\\
 &=-\sum c_i\pi(j_i)-b_0\sum b_i j_i\\
 &=-c_1\psi(j_1)-c_2\psi(j_2).
 \end{aligned}\tag{4}
\]

**hergeleitet (Prosa)** — Die letzte Zeile verwendet Σa_i j_i=0 und c₀=0. Auf Y ist sie null. Für j_i(h)=(-a_i h,h,0) bzw. (-a_i h,0,h) ist (u_B,w_B)=−(u_i,w_i); folglich δ(u_i(h),w_i(h))=c_iψ(h). Damit liegen c₁ℬ+c₂ℬ in δ(𝒟). Ebenso U+b₀U⊆δ(𝒟) aus U²⊆𝒟. Auf E gilt b₀u_i(e)=w_i(e)∈K′, also EE⊆A″. Ferner {f∈U:b₀f∈U}⊆A″. Insgesamt

\[
 \boxed{\dim(c_1\mathcal B+c_2\mathcal B)+a''\le\Delta_A,\qquad
 a''\ge\max(R,a_b).}\tag{5}
\]

**hergeleitet (Prosa)** — Für eine gute Richtung λ ist c_λ auf Ω invertierbar, daher dim c_λℬ=B. Mit β₂=dim(c₁ℬ+c₂ℬ)−B gilt β₂≥0. Wenn B+R=Δ_A, zwingt (5) sämtliche Zwischenungleichungen zu Gleichheit: a″=R, β₂=0, a_b≤R, δ(𝒟)=c_λℬ für jede gute Richtung. Für zwei unabhängige gute Richtungen λ,μ folgt also Invarianz von c_λℬ (auch von ℬ) unter c_μ/c_λ. Daraus allein folgt nicht, dass U unter diesem Multiplikator invariant oder auf nur einer Ratio-Klasse getragen ist. Ein diagonaler invarianter Raum kann viele Eigenwertklassen enthalten, U ist hier nur Teilraum von δ(𝒟). Dies ist die in FQ §3.2 klar bezeichnete Lücke. Die neue Abrechnung umgeht sie, statt eine falsche Invarianz von U anzunehmen.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 4: **trägt**. K2 ist charakteristikfrei, ohne zusätzliche Injektivität der ersten Paarprojektion. FQ A.3 trifft in den angegebenen Kleinstfalltests nur H=0; die allgemeine Aussage folgt aus (4),(5), nicht aus dieser Testreihe.

## 5. Kontrollpunkt 5 — linearer Preis von Paar-Sättigung, auch mit Schlupf

### 5.1 Kleinerer Paarraum und genaue Kosten

**hergeleitet (Prosa)** — Benutzt werden nur folgende Eingänge: (i) die bewegte S-Wertigkeit des ersten globalen Brent-Fehlers (GR §0), (ii) Zugehörigkeit sämtlicher globaler Paare zu 𝒟, (iii) Rang B+R des gerichteten Paars auf H bei guter Richtung, (iv) obere Y-Ränge ν für beide guten Richtungen auf H, (v) die Liftidentität auf W und (vi) die kombinierte c-Injektivität auf H² aus RP §0. Alle gehören zu demselben Rahmen. Insbesondere wird keine Minimalitätsbedingung, kein Annullatorverbot, keine Diagonalkernkappe und keine U-Invarianz vorausgesetzt. Für die neue Rechnung dürfen wir die zwei unabhängigen guten Richtungen als Koordinaten 1 und 2 benutzen; H, W, S, C, ψ, Ω, U bleiben unverändert. Die durch generische Wahl erreichbare obere Y-Rangschranke gilt auf H in beiden Richtungen (GR §5.1). Die Richtung 1 wird für ε,σ,R,ν im LP verwendet, c₁ ist auf Ω überall ungleich null.

**hergeleitet (Prosa)** — Definiere

\[
 \mathscr D_S=\mathscr D\cap(S\times K'),\quad
 D_S=\dim\mathscr D_S,\quad \mathcal M=\delta(\mathscr D_S),\quad
 a''_S=\dim\{f\in S:b_0 f\in K'\}.
\tag{6}
\]

**hergeleitet (Prosa)** — Hier ist D_S eine Zahl, 𝓜 ein Raum auf Ω, und a″_S nicht mit a_U oder a_b zu verwechseln. Wegen (i),(ii) liegen die globalen Brent-Paare und damit auch die gerichteten Paare in 𝒟_S. Folglich

\[
\begin{aligned}
 \dim\mathcal M&=D_S-a''_S, &a''_S&\ge R,\\
 U+b_0 U_S&\subseteq\mathcal M,& c_i\mathcal B&\subseteq\mathcal M.\tag{7}
\end{aligned}
\]

**hergeleitet (Prosa)** — Der erste Teil ist Rang-Nullität; a″_S≥R weil u_1(E)⊆S und b₀u_1(E)=w_1(E)∈K′. Die Inklusion U+b₀U_S folgt aus U_S×U⊆𝒟_S und die zweite aus der gerichteten δ-Gleichung. Zur Dimensionskappe: Die Restriktion eines Paars auf Y ist durch f_Y∈S_Y∩M_{Y,0} bestimmt; beide Lifts existieren nach Definition dieses Schnitts und haben frei die Ω-Kerne U_S bzw. U. Damit exakt

\[
 D_S=u_S+u+\dim(S_Y\cap M_{Y,0})\le u_S+u+\ell_0
   =g+u_S+d_\Omega+q.\tag{8}
\]

**hergeleitet (Prosa)** — Der Schlupf des gerichteten Paars in diesem Raum ist die nichtnegative Zahl

\[
 \zeta=D_S-(B+R)\ge0.\tag{9}
\]

**hergeleitet (Prosa)** — Er misst genau die fehlenden Paarwerte auf H, nicht den Unterschied zweier unabhängiger erster Fehlerbilder. Im kritischen Gesicht der alten Ecke gilt S=K′, ℓ₀=0 und ζ=0. Der folgende Beweis hält ζ als linearen Kostenterm; ein Übergang von Gleichheit zu fast gleicher Lage braucht daher keine Störungsabschätzung für Eigenräume.

### 5.2 Die gemischte Koszul-Identität, jetzt für (f,0)

**hergeleitet (Prosa)** — Für h∈H ist j=(0,a₂h,−a₁h)∈J³₀. Setze m(h)=u_B(j), w(h)=w_B(j). Einsetzen von π(a_i h)=a_iπ(h)−c_i h+u_i(h) liefert über jedem Körper

\[
\begin{aligned}
 m(h)&=a_1u_2(h)-a_2u_1(h),\\
 w(h)&=b_1u_2(h)-b_2u_1(h)+(a_2c_1-a_1c_2)\psi(h).
\end{aligned}\tag{10}
\]

**hergeleitet (Prosa)** — Zur zweiten Zeile: Die π(h)-Koeffizienten sind b₁a₂−b₂a₁=a₂c₁−a₁c₂. Die h-Koeffizienten aus den beiden gerichteten π-Formeln sind b₂c₁−b₁c₂=b₀(a₂c₁−a₁c₂). Auf Y verschwindet dieser gemeinsame Koeffizient. Das ist genau G2 (14), hier mit allgemeinen Vorzeichen. In der ersten Zeile hebt sich der durch c_i entstehende Term gegen Θ(j) auf. Also

\[
 \delta(m(h),w(h))=c_2u_1(h)-c_1u_2(h)-(a_2c_1-a_1c_2)\psi(h)\in\mathcal M.\tag{11}
\]

**hergeleitet (Prosa)** — Schreibe F_1:H→𝒟_S für h↦(u₁(h),w₁(h)), Rang B+R. Der Unterraum U_S×0 von 𝒟_S hat Dimension u_S. Nach Grassmann ist die Menge

\[
 V_1=\{f\in U_S:(f,0)\in F_1(H)\}\tag{12}
\]

**hergeleitet (Prosa)** — höchstens um ζ in U_S kleiner. Wähle eine lineare Hebung f↦h_f∈H auf V₁, mit u₁(h_f)=f, w₁(h_f)=0. Eine solche Hebung existiert durch Basiswahl (kein inverses erstes Fehlerbild nötig). Restriktiere nun auf den Unterraum V₂⊆V₁ mit u₂(h_f)|Y=0. Dies kostet höchstens ν Dimensionen, da der Y-Rang der zweiten Richtung auf ganz H höchstens ν ist. Also

\[
 \operatorname{codim}_{U_S}V_2\le\zeta+\nu.\tag{13}
\]

**hergeleitet (Prosa)** — Für f∈V₂ schreibe g_f=u₂(h_f)∈U_S, w_f=w₂(h_f)∈U. Die zweite Zugehörigkeit folgt aus w₂|Y=b₀u₂|Y und w₂∈K′. Beide Werte sind null auf Y. Auch m(h_f)=a₁g_f−a₂f∈U_S, weil es als globaler erster Fehler in S liegt und auf Ω getragen ist. Nun sind

\[
 c_1\psi(h_f)=b_0f,\qquad c_2\psi(h_f)=b_0g_f-w_f.
\]

**hergeleitet (Prosa)** — In (11) eingesetzt erhält man **ohne irgendeine Division**

\[
 \begin{aligned}
 \delta(m(h_f),w(h_f))&=c_2 f-c_1g_f-a_2 b_0f+a_1(b_0g_f-w_f)\\
 &=c_2f-c_1g_f+b_0m(h_f)-a_1w_f.
 \end{aligned}\tag{14}
\]

**hergeleitet (Prosa)** — Dies ist der neue Hebel: b₀m(h_f)∈𝓜, denn m(h_f)∈U_S, und w_f∈U⊆𝓜. Da δ(m,w) ebenfalls in 𝓜 liegt, folgt unmittelbar

\[
 \boxed{c_2 V_2\subseteq\mathcal M+a_1\mathcal M+c_1U_S.}\tag{15}
\]

**hergeleitet (Prosa)** — Keine Annahme über die Ratio-Klassen oder deren Anzahl. Für eine Ergänzung L₂ von V₂ in U_S gilt dim L₂≤ζ+ν. Setze \(X=\mathcal M+a_1\mathcal M+c_1U_S\). Gleichung (15) besagt

\[
 X+c_2U_S=X+c_2L_2,\qquad
 \dim(X+c_2U_S)\le2(D_S-a''_S)+u_S+\zeta+\nu.\tag{16}
\]

**hergeleitet (Prosa)** — Der entscheidende Vorteil gegenüber der vormaligen exakten Ratio-Sättigung ist, dass wir die fehlenden Paare (f,0) lediglich mit einer Codimension abrechnen. Ein möglicherweise großes Spektrum einer fast invarianten Ratio-Abbildung muss nicht diagonalisiert oder in Klassen zerlegt werden.

### 5.3 Der Lift auf W und Rangkosten

**hergeleitet (Prosa)** — Auf ganz H gilt die Liftidentität aus RP (2), und für h∈W liegen h,a₁h∈H. Multipliziere die erste Liftidentität einmal mit c₁ und einmal mit c₂:

\[
 \begin{aligned}
 c_1^2 h&=a_1c_1\psi(h)+c_1u_1(h)|_\Omega-c_1\psi(a_1h),\\
 c_1c_2 h&=a_1c_2\psi(h)+c_2u_1(h)|_\Omega-c_2\psi(a_1h).
 \end{aligned}\tag{17}
\]

**hergeleitet (Prosa)** — Die vier ψ-Bilder nach c-Multiplikation liegen in 𝓜 nach (7). Der Raum u₁(H)⊆S hat unter Y-Restriktion Rang ≤ν. Sein Y-Kern liegt in U_S. Durch Wahl einer Ergänzung und Nullfortsetzung der Ω-Restriktionen gibt es V₃⊆F^Ω mit dim V₃≤ν und u₁(H)|Ω⊆U_S+V₃. Aus (17) folgt daher

\[
 c_1^2W+c_1c_2W\subseteq X+c_2U_S+c_1V_3+c_2V_3.\tag{18}
\]

**hergeleitet (Prosa)** — Die linke Seite hat exakt Dimension 2s: (h,k)↦c₁h+c₂k ist auf H² injektiv (RP §0, GR §0), und auf dessen Ω-getragenem Bild ist Multiplikation mit c₁ injektiv, da c₁ auf Ω nicht verschwindet. Es genügt die Injektivität auf W². Die rechte Seite hat nach (16) Dimension höchstens 2(D_S−a″_S)+u_S+ζ+ν+2ν. Also

\[
 2s\le 2(D_S-a''_S)+u_S+\zeta+3\nu.\tag{19}
\]

**hergeleitet (Prosa)** — Mit (9) ist dies (N0). Setze die Kappen (7),(8) ein, und erhalte (N1):

\[
\boxed{\begin{aligned}
 2s+B+R+2a''_S&\le3D_S+u_S+3\nu,\\
 2s+B+3R&\le3g+4u_S+3d_\Omega+3q+3\nu.
\end{aligned}}\tag{20}
\]

**hergeleitet (Prosa)** — Kontrollrechnung zu den Kosten: ζ für den Schnitt mit U_S×0, ν für das Herausheben des zweiten Y-Fehlers, 2ν für die beiden Multiplikate derselben Ω-Ergänzung des ersten Y-Fehlers. Dagegen keine Kosten für w_f oder b₀m(h_f), weil sie in 𝓜 bzw. a₁𝓜 bereits gezählt sind. Gerade hierfür braucht es den zweiten Fehler, nicht nur die erste Projektion. Die Kapazitäten bleiben gültig, wenn eine der Unterraumdimensionen null ist oder ζ+ν>u_S ist (die Codimensionskappe ist dann lediglich gröber). Alle Produkte mit c_i verschwinden auf Y; keine zusätzliche Trägerannahme an W wird benötigt. S-Wertigkeit ist hier ausdrücklich der Eingang aus GR §0; ohne sie kann man dieselbe Rechnung mit 𝒟 und U durchführen, mit schwächerem Ergebnis 2s+B+3R≤3Δ_A+u+3ν. Dieses schwächere Lemma liefert im Anhang bereits 155/32. Die beiden Zwischenvarianten des Anhangs nutzen schrittweise die S-Wertigkeit der gerichteten Fehler bzw. der gemischten Syzygie; sie dienen der Kontrolle, dass die Verbesserung nicht auf einer stillen Identifikation von 𝒟 mit 𝒟_S beruht.

### 5.4 Prüfung der Viererschicht und der alten Ecke

**hergeleitet (Prosa)** — Bei g=0, u=2d, ν=0 erzwingt (1) mit d_Ω,q≤d genau d_Ω=q=d, ℓ₀=0, U_S=U, D_S=Δ_A=4d. Bei B+R=4d gilt nach K2 a″_S=a″=R. In (19) ist ζ=0; deshalb

\[
 2s\le2(4d-R)+2d,
 \quad\boxed{s+R\le5d.}\tag{21}
\]

**hergeleitet (Prosa)** — Ohne volle Sättigung ergibt (20) auf derselben Schicht

\[
 2s+B+3R\le14d,
 \quad B+R\le\min(4d,14d-2s-2R).\tag{22}
\]

**hergeleitet (Prosa)** — Das ist eine in d lineare Verteuerung, die genau die hohe Innenraumdimension der Steigungsecke betrifft. An der alten Ecke s=16d/3 und R=0 erzwingt (22) B+R≤10d/3 statt 4d. Der fehlende Betrag ist 2d/3, also u/3 beziehungsweise Δ_A/6 auf **diesem s-Wert**. Gleichwertig muss ein voll gesättigter Raum seinen Innenraum gegenüber der alten Ecke um wenigstens d/3 vermindern. Anders als ein bloßes Verbot der exakten Ecke schneidet (N1) auch eine relative Umgebung in der homogenen Relaxation ab: bei m=83 gilt links 132, rechts 126, Verstoß 6. Die Aussage B+R≤Δ_A−u/3 wird nicht pauschal für andere s behauptet.

**hergeleitet (Prosa)** — Prüfung d=1: In der B-Schicht s=1, B+R≤3, R≤1. In E₁₁ s=0, B+R≤4, R≤1. Daher erfüllen alle diese Tupel (22), sogar mit Reserve. Die stärkere Fassung (N0) hat D_S=4, a″_S=a_b≤1 und rechte Seite 14. Anhang B prüft sie auf allen 68+208+162=438 Hilfstupeln bei 2=0 (und den Vergleichstupeln bei 2≠0); keine fällt. Speziell bei den acht voll gesättigten E₁₁-Tupeln liefert (21) nur R≤5, während bereits R≤1 gilt. Die früheren B-Ausschlüsse der vollen Sättigung werden durch (21) nicht ersetzt. Damit ist der in d lineare Hebel erfolgreich für die Steigung, aber nicht für den vollständigen Kleinfallabschluss. Die ausbleibende kleine Verschärfung ist erklärt: der Innenraum s ist dort viel kleiner als das LP-Budget. Eine reine Schranke u≤d für alle Profile bleibt offen.

### 5.5 Exakte neue Steigung und direktes Dualzertifikat

**hergeleitet (Prosa)** — Anhang A ergänzt im Originalprogramm (N1) als eine Zeile. Der neue Optimalwert ist x/m=15/68 und damit r/m=1647/340≈4,844117647. Das Ergebnis bleibt ohne LPQ unverändert. Der Vergleich (155/32, 993/205, 528/109, 1647/340) bei schrittweise schärferer Verwendung von S zeigt, welcher Teil des Paarraums tatsächlich gebraucht wird. Diese Werte betreffen die jeweiligen LPs; kein Anspruch auf eine gemeinsame optimal mögliche Ranguntergrenze.

**hergeleitet (Prosa)** — Die stärkste Variante besitzt folgenden exakten Primalpunkt (gemeinsamer Nenner 340, also m=340). Alle nicht genannten Größen sind null; δ_T=96 mit LPQ, ohne LPQ als unbenutzte Variable 0.

| Größe | Wert |
|---|---:|
| m,r,x | 340,1647,75 |
| g,d | 3,36 |
| n,s | 198,198 |
| t,B,N | 51,147,51 |
| ε,σ,ν | 75,72,3 |
| κ | 45 |
| u,u_S,d_Ω,q | 75,75,36,39 |
| ℓ₀, Δ_A | 3,153 |

**hergeleitet (Prosa)** — Das Primalzeugnis ist ausschließlich eine rationale Konfiguration; insbesondere widerspricht v=0 bei s≥2 weiterhin der echten Wachstumsbedingung. Bei den angezeigten Zahlen ist D_S≤153, B+R=147, ζ mindestens 0 und die Obergrenze für ζ gleich 6. (N1) wird mit Gleichheit erfüllt: links 2·198+147=543, rechts 3·3+4·75+3·36+3·39+3·3=543. R43 hat ebenfalls Gleichheit 198=51+3·45+4·3, Q19 147=2·3+4·36−3. LPQ ist bei δ_T=96 erfüllt, da 6N=306 und n+4ν+δ_T=306. Alle Zeilen werden im Skript exakt geprüft.

**hergeleitet (Prosa)** — Das folgende ganzzahlige Zertifikat ohne LPQ ist aus der rationalen Dualausgabe durch Multiplikation mit 136 gewonnen. Schreibweise wie in §2.1. Verwende die Gleichungen mit den Gewichten

| Gleichung | Gewicht |
|---|---:|
| DIM1: x−v−g−2d−2e−h*=0 | 106 |
| DIM3: 5n+3x−5g−5d−5e=3m | 10 |
| v−n+s=0 | 50 |

**hergeleitet (Prosa)** — Subtrahiere die folgenden gewichteten ≤0-Zeilen:

| Zeile | Gewicht |
|---|---:|
| s−t−B | 30 |
| EE−2R | 18 |
| s−t−3κ−4ν | 6 |
| κ−B−EE+2t | 18 |
| B+R−2g−4d+ν | 41 |
| d_Ω−d | 25 |
| q−g−d | 49 |
| u+ν−g−d_Ω−q | 4 |
| u_S−u | 4 |
| u_S−d−q | 24 |
| 2s+B+3R−3g−4u_S−3d_Ω−3q−3ν | 7 |

**hergeleitet (Prosa)** — Der Rest zur Zielfunktion 136x besteht exakt aus den nichtnegativen Termen 56v+262e+106h*+26R. Direkt folgt

\[
 136x\ge30m+56v+262e+106h^*+26R.
\tag{23}
\]

**hergeleitet (Prosa)** — Dies ist (N2) nach Division der **ganzzahligen** Dimensionsungleichung durch zwei; keine Division durch das Körperelement 2. Mit x=5r−24m ergibt sich 340r≥(1632+15)m=1647m. Nach der Rangbrücke GR §5.2 gilt für ein Verfahren minimaler Länge über K nach zulässigem Körperwechsel und im bewegten Rahmen

\[
 \boxed{1647m\le340R_K(\langle3,2,m\rangle).}\tag{24}
\]

**hergeleitet (Prosa)** — Diese Folgerung benutzt R43, die charakteristikfreie Kette, Q19, die Ω-/Y-Rangbudgets und die neue Abrechnung, also in keiner Weise δ_T. Für 2≠0 ist die vorhandene stärkere 606/125-Schranke selbstverständlich beizubehalten. Für eine einheitliche Schranke ist (24) unter den angegebenen Eingängen ein neuer Zwischenschritt oberhalb 402/83. Die nur bedingte Variante u≤d gäbe 228/47, wie FQ korrekt angibt; sie wird hier nicht unterstellt.

### 5.6 Rechnerprüfbarer Kern und weitere Lücke

**hergeleitet (Prosa)** — Für gegebene Brent-Daten ist der gesamte neue Schritt mit linearer Algebra prüfbar, auch über endlichen Erweiterungen: (a) Matrizen der Paarräume 𝒟,𝒟_S aus w_Y=b₀f_Y mit ersten Komponenten in S; (b) δ-Bild 𝓜, Rang D_S−a″_S; (c) gerichtete Paarmatrix F₁ auf H und Rang B+R; (d) Schnitt mit U_S×0, Hebematrix und Kern der zweiten Y-Projektion, also V₂; (e) die beiden globalen gemischten Fehler aus (10) und die Gleichung (14) auf einer Basis von V₂; (f) Rang der horizontalen Verkettung [𝓜|a₁𝓜|c₁U_S|c₂V₂] gleich Rang ohne die letzte Gruppe; (g) Rangtest auf (18), insbesondere rk[c₁²W|c₁c₂W]=2s. Alle Bedingungen sind explizit; ein Scheitern von (f) oder (g) in einem angeblichen Verfahren würde die betreffenden Rahmenbedingungen oder die Auswertung widerlegen. Kein tatsächlicher Brent-Test durchgeführt, die LP- und Hilfsdimensionentests sind nicht damit zu verwechseln.

**offen** — Ein Ausschluss von u=2d, ν=0 ohne zusätzliche Innenraumgröße bzw. eine allgemeine Schranke B+R≤Δ_A−θu für alle s bleibt offen. Ebenso die kleinen Δ_A=4-Profile. Der neue lineare Schnitt beantwortet den verlangten Steigungshebel, nicht die Frage nach maximaler Steigung oder nach vollständiger Klassifikation der kleinen Profile. Unabhängige Kontrolle insbesondere der S-Wertigkeit im einheitlichen bewegten Rahmen (als Quelle GR §0), der Hebekosten (13) und der beiden Vorzeichen in (14) ist vor jeder Übernahme sinnvoll. Für das neue allgemeine Lemma ist kein endlicher Feldtest erforderlich; ein Lean-Bau könnte direkt die Rang-Nullität, Grassmann-Ungleichung und die Identitäten aus §5.2–5.3 abbilden.

**hergeleitet (Prosa)** — Urteil Kontrollpunkt 5: **erreicht** im verlangten Sinn eines homogenen linearen Kostenlemmas, das die Ecke auch ohne exakte Sättigung abschneidet und die Steigung verbessert. Kein vollständiger Ausschluss der Δ_A=4-Schicht; (20) ist nicht als eine allgemeine Verkleinerung von u unabhängig von s zu lesen.

## Anhang A — exaktes LP und Zertifikatsprüfung

**hergeleitet (Prosa)** — Python 3, SymPy für die rationale primale Optimierung und exakte Zertifikatsrechnung, SciPy ausschließlich zum Vorschlag einer Dualstütze. Keine Gleitkomma-Rückrundung der primalen oder dualen Zahlen. Im Code steht `D_S` im Namen der letzten Schnittvarianten für die Verwendung des kleineren Paarraums. Die schwächeren Vergleichsschnitte folgen aus (19), wenn man (a) überall 𝒟,U verwendet, (b) bei der Schnittkostenrechnung U_S und 𝒟_S verwendet, für das Delta-Bild aber noch 𝒟, oder (c) im Lift das Delta-Bild von 𝒟_S und für den gemischten Fehler noch das volle Delta-Bild zulässt; in der stärksten Variante wird konsequent 𝒟_S benutzt. Alle Prüfungen laufen exakt. Das primale LP und die Zertifikatsprüfung sind auf die genannten Zeilen des Modells beschränkt. Ausgeführt wurde das folgende Skript, mit der danach abgedruckten vollständigen Ausgabe.

```python
from sympy import Matrix, Rational as Q
from sympy.solvers.simplex import linprog
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us'.split()
def row(**kw): return [Q(kw.get(k,0)) for k in V]
def model(r43=True,q19=True,lpq=True,extra=()):
    E=[]; A=[]
    def eq(name,b=0,**kw): E.append((name,row(**kw),Q(b)))
    def le(name,b=0,**kw): A.append((name,row(**kw),Q(b)))
    eq('DIM1',x=1,v=-1,g=-1,d=-2,e=-2,h=-1)
    eq('DIM2',3,s=5,x=8,g=-10,d=-15,e=-15,h=-5)
    eq('DIM3',3,n=5,x=3,g=-5,d=-5,e=-5)
    eq('v=n-s',v=1,n=-1,s=1)
    le('s<=t+B',s=1,t=-1,B=-1)
    le('2t<=B+EE',t=2,B=-1,EE=-1)
    le('2t<=B+2nu',t=2,B=-1,nu=-2)
    le('2t<=B+2R',t=2,B=-1,R=-2)
    le('EE<=d',EE=1,d=-1)
    le('EE<=2R',EE=1,R=-2)
    le('B+R<=eps+sig',B=1,R=1,eps=-1,sig=-1)
    le('eps<=g+2d',eps=1,g=-1,d=-2)
    le('nu+sig<=g+2d',nu=1,sig=1,g=-1,d=-2)
    le('nu<=eps',nu=1,eps=-1)
    le('t<=s',t=1,s=-1)
    le('t<=n-B',t=1,n=-1,B=1)
    le('B<=n',B=1,n=-1)
    le('R<=d',R=1,d=-1)
    if r43:
        le('R43',s=1,t=-1,kap=-3,nu=-4)
        le('kap<=B',kap=1,B=-1)
        le('kap<=B+EE-2t',kap=1,B=-1,EE=-1,t=2)
    if q19: le('Q19',B=1,R=1,g=-2,d=-4,nu=1)
    if lpq:
        le('LPQ',n=5,B=-6,v=-5,nu=-4,h=-1,EE=-3,dT=-1)
        le('dT<=h+v+B',dT=1,h=-1,v=-1,B=-1)
        le('dT<=2v+B',dT=1,v=-2,B=-1)
        le('dT<=2(n-B)',dT=1,n=-2,B=2)
    else: eq('dT=0',dT=1)
    le('dO<=d',dO=1,d=-1)
    le('q<=g+d',q=1,g=-1,d=-1)
    le('nu<=ell0',u=1,nu=1,g=-1,dO=-1,q=-1)
    le('us<=u',us=1,u=-1)
    le('us<=d+q',us=1,d=-1,q=-1)
    le('sig<=us',sig=1,us=-1)
    le('eps-nu<=us',eps=1,nu=-1,us=-1)
    le('eps+sig<=DeltaA',eps=1,sig=1,u=-1,g=-1,dO=-1,q=-1)
    for name,kw in extra: le(name,**kw)
    return E,A

def solve(label,**kw):
    E,A=model(**kw); c=row(x=1)
    M=Matrix([r for _,r,_ in A]); b=Matrix([b for _,_,b in A]); G=Matrix([r for _,r,_ in E]); h=Matrix([b for _,_,b in E]); cc=Matrix(c)
    val,z=linprog(c,M,b,G,h)
    z=Matrix(z)
    assert all(t>=0 for t in z) and all(t>=0 for t in b-M*z) and G*z==h and (cc.T*z)[0]==val
    # Only use a floating solver to propose a support for an exact dual.
    # Reconstruct the coefficients by exact linear algebra; reject if any
    # exact feasibility or strong-duality check fails.
    from scipy.optimize import linprog as float_lp
    fp=float_lp(list(map(float,c)), A_ub=M.tolist(), b_ub=list(b),
                A_eq=G.tolist(), b_eq=list(h), bounds=(0,None),method='highs')
    assert fp.success
    # columns of the identity account for the nonnegative dual residual.
    cols=Matrix.hstack(G.T,-M.T,Matrix.eye(len(V)))
    fweights=list(fp.eqlin.marginals)+list(-fp.ineqlin.marginals)+list(fp.lower.marginals)
    inds=[i for i,w in enumerate(fweights) if abs(w)>1e-8]
    sol,params=cols[:,inds].gauss_jordan_solve(cc)
    if params: sol=sol.subs({p:0 for p in params})
    weights=[Q(0)]*cols.cols
    for i,w in zip(inds,sol): weights[i]=w
    lam=Matrix(weights[:len(E)]); y=Matrix(weights[len(E):len(E)+len(A)])
    rest=Matrix(weights[len(E)+len(A):]);
    assert all(t>=0 for t in y) and all(t>=0 for t in rest)
    assert G.T*lam-M.T*y+rest==cc and (h.T*lam-b.T*y)[0]==val
    print(label,'x=',val,'r/m=',(24+val)/5,flush=True)
    print('primal:',{k:str(t) for k,t in zip(V,z) if t},flush=True)
    print('dual eq:',{name:str(t) for (name,_,_),t in zip(E,lam) if t},flush=True)
    print('dual le (subtract):',{name:str(t) for (name,_,_),t in zip(A,y) if t},flush=True)
    print('rest:',{k:str(t) for k,t in zip(V,rest) if t},flush=True)
    return val
if __name__=='__main__':
    solve('Kette',r43=False,q19=False,lpq=False)
    solve('ohne R43',r43=False)
    solve('voll')
    solve('dT=0',extra=[('dT=0',dict(dT=1))])
    solve('u<=d (bedingt)',extra=[('u<=d',dict(u=1,d=-1))])
    solve('K2',extra=[('K2',dict(B=1,R=1,g=-1,u=-1,dO=-1,q=-1))])
    # 2s <= 3 DeltaA + u - B - R + 3nu - 2a'', a'' >= R
    solve('neuer Schnitt',extra=[('Schnitt',dict(s=2,B=1,R=3,g=-3,u=-4,dO=-3,q=-3,nu=-3))])
    solve('neuer Schnitt mit u_S',extra=[('SchnittS',dict(s=2,B=1,R=3,g=-3,u=-2,us=-2,dO=-3,q=-3,nu=-3))])
    solve('Schnitt mit delta(D_S)',extra=[('SchnittSS',dict(s=2,B=1,R=3,g=-3,u=-1,us=-3,dO=-3,q=-3,nu=-3))])
    solve('Schnitt nur D_S',extra=[('SchnittSSS',dict(s=2,B=1,R=3,g=-3,us=-4,dO=-3,q=-3,nu=-3))])
    solve('Schnitt nur D_S ohne LPQ',lpq=False,extra=[('SchnittSSS',dict(s=2,B=1,R=3,g=-3,us=-4,dO=-3,q=-3,nu=-3))])

```

**hergeleitet (Prosa)** — Rohausgabe (`python _ecke_lp.py`):

```text
Kette x= 6/31 r/m= 150/31
primal: {'x': '6/31', 'd': '3/31', 'n': '18/31', 's': '18/31', 't': '6/31', 'B': '12/31', 'eps': '6/31', 'sig': '6/31', 'u': '6/31', 'dO': '3/31', 'q': '3/31', 'us': '6/31'}
dual eq: {'DIM2': '5/31', 'DIM3': '-3/31', 'v=n-s': '-15/31'}
dual le (subtract): {'s<=t+B': '10/31', '2t<=B+2R': '5/31', 'B+R<=eps+sig': '15/31', 'eps<=g+2d': '25/62', 'nu+sig<=g+2d': '25/62', 'dO<=d': '5/31', 'q<=g+d': '5/31', 'nu<=ell0': '5/62', 'eps+sig<=DeltaA': '5/62'}
rest: {'v': '15/31', 'e': '60/31', 'h': '25/31', 'R': '5/31', 'nu': '15/31'}
ohne R43 x= 78/373 r/m= 1806/373
primal: {'x': '78/373', 'd': '39/373', 'n': '216/373', 's': '216/373', 't': '72/373', 'B': '144/373', 'R': '12/373', 'EE': '24/373', 'eps': '78/373', 'sig': '78/373', 'dT': '144/373', 'u': '78/373', 'dO': '39/373', 'q': '39/373', 'us': '78/373'}
dual eq: {'DIM1': '295/373', 'DIM3': '26/373', 'v=n-s': '40/373'}
dual le (subtract): {'s<=t+B': '40/373', '2t<=B+2nu': '20/373', 'EE<=2R': '90/373', 'Q19': '180/373', 'LPQ': '30/373', 'dT<=2(n-B)': '30/373'}
rest: {'v': '105/373', 'g': '65/373', 'e': '720/373', 'h': '265/373', 'nu': '20/373'}
voll x= 18/83 r/m= 402/83
primal: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
dual eq: {'DIM1': '65/83', 'DIM3': '6/83', 'v=n-s': '30/83'}
dual le (subtract): {'s<=t+B': '25/83', 'EE<=2R': '15/83', 'B+R<=eps+sig': '15/166', 'R43': '5/83', 'kap<=B+EE-2t': '15/83', 'Q19': '65/166', 'dO<=d': '15/83', 'q<=g+d': '15/83', 'nu<=ell0': '15/166', 'eps+sig<=DeltaA': '15/166'}
rest: {'v': '35/83', 'e': '160/83', 'h': '65/83', 'R': '10/83', 'nu': '20/83'}
dT=0 x= 6/25 r/m= 606/125
primal: {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '39/250', 'B': '21/50', 'R': '3/50', 'EE': '3/25', 'eps': '6/25', 'sig': '6/25', 'kap': '57/250', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25'}
dual eq: {'DIM1': '19/25', 'DIM3': '2/25'}
dual le (subtract): {'EE<=2R': '6/25', 'B+R<=eps+sig': '1/10', 'Q19': '19/50', 'LPQ': '2/25', 'dO<=d': '1/5', 'q<=g+d': '1/5', 'nu<=ell0': '1/10', 'eps+sig<=DeltaA': '1/10', 'dT=0': '2/25'}
rest: {'v': '9/25', 'e': '48/25', 'h': '17/25', 'nu': '4/25'}
u<=d (bedingt) x= 12/47 r/m= 228/47
primal: {'x': '12/47', 'd': '6/47', 'n': '27/47', 's': '27/47', 't': '9/47', 'B': '18/47', 'eps': '12/47', 'sig': '6/47', 'nu': '6/47', 'dT': '3/47', 'u': '6/47', 'dO': '6/47', 'q': '6/47', 'us': '6/47'}
dual eq: {'DIM1': '35/47', 'DIM3': '4/47', 'v=n-s': '20/47'}
dual le (subtract): {'s<=t+B': '20/47', 'EE<=2R': '10/47', 'B+R<=eps+sig': '55/94', 'kap<=B+EE-2t': '10/47', 'Q19': '5/94', 'dO<=d': '25/47', 'q<=g+d': '25/47', 'us<=u': '5/47', 'sig<=us': '5/94', 'eps-nu<=us': '5/94', 'eps+sig<=DeltaA': '25/47', 'u<=d': '30/47'}
rest: {'v': '15/47', 'e': '90/47', 'h': '35/47', 'R': '10/47', 'kap': '10/47'}
K2 x= 18/83 r/m= 402/83
primal: {'x': '18/83', 'd': '9/83', 'n': '48/83', 's': '48/83', 't': '12/83', 'B': '36/83', 'eps': '18/83', 'sig': '18/83', 'dT': '24/83', 'kap': '12/83', 'u': '18/83', 'dO': '9/83', 'q': '9/83', 'us': '18/83'}
dual eq: {'DIM1': '65/83', 'DIM3': '6/83', 'v=n-s': '20/83'}
dual le (subtract): {'s<=t+B': '50/249', 'EE<=2R': '20/83', 'R43': '10/249', 'kap<=B+EE-2t': '10/83', 'Q19': '65/166', 'LPQ': '10/249', 'dT<=2(n-B)': '10/249', 'dO<=d': '15/83', 'q<=g+d': '15/83', 'nu<=ell0': '15/166', 'K2': '15/166'}
rest: {'v': '85/249', 'e': '160/83', 'h': '185/249', 'nu': '40/249'}
neuer Schnitt x= 7/32 r/m= 155/32
primal: {'x': '7/32', 'g': '1/96', 'd': '5/48', 'n': '7/12', 's': '7/12', 't': '7/48', 'B': '7/16', 'eps': '7/32', 'sig': '7/32', 'dT': '7/24', 'kap': '7/48', 'u': '11/48', 'dO': '5/48', 'q': '11/96', 'us': '7/32'}
dual eq: {'DIM1': '25/32', 'DIM3': '7/96', 'v=n-s': '5/24'}
dual le (subtract): {'s<=t+B': '25/192', 'EE<=2R': '15/64', 'R43': '5/192', 'kap<=B+EE-2t': '5/64', 'Q19': '25/64', 'LPQ': '5/96', 'dT<=2(n-B)': '5/96', 'dO<=d': '35/192', 'q<=g+d': '35/192', 'nu<=ell0': '5/48', 'Schnitt': '5/192'}
rest: {'v': '5/16', 'e': '185/96', 'h': '35/48', 'nu': '5/48'}
neuer Schnitt mit u_S x= 9/41 r/m= 993/205
primal: {'x': '9/41', 'g': '3/205', 'd': '21/205', 'n': '24/41', 's': '24/41', 't': '6/41', 'B': '18/41', 'eps': '9/41', 'sig': '9/41', 'dT': '12/41', 'kap': '6/41', 'u': '48/205', 'dO': '21/205', 'q': '24/205', 'us': '9/41'}
dual eq: {'DIM1': '32/41', 'DIM3': '3/41', 'v=n-s': '15/41'}
dual le (subtract): {'s<=t+B': '10/41', 'EE<=2R': '6/41', 'R43': '2/41', 'kap<=B+EE-2t': '6/41', 'Q19': '29/82', 'dO<=d': '15/82', 'q<=g+d': '21/82', 'nu<=ell0': '3/41', 'us<=d+q': '3/41', 'SchnittS': '3/82'}
rest: {'v': '17/41', 'e': '79/41', 'h': '32/41', 'R': '7/41', 'nu': '5/41'}
Schnitt mit delta(D_S) x= 24/109 r/m= 528/109
primal: {'x': '24/109', 'g': '2/109', 'd': '11/109', 'n': '64/109', 's': '64/109', 't': '16/109', 'B': '48/109', 'eps': '24/109', 'sig': '24/109', 'dT': '32/109', 'kap': '16/109', 'u': '26/109', 'dO': '11/109', 'q': '13/109', 'us': '24/109'}
dual eq: {'DIM1': '85/109', 'DIM3': '8/109', 'v=n-s': '65/218'}
dual le (subtract): {'s<=t+B': '75/436', 'EE<=2R': '25/109', 'R43': '15/436', 'kap<=B+EE-2t': '45/436', 'Q19': '35/109', 'LPQ': '5/218', 'dT<=2(n-B)': '5/218', 'dO<=d': '20/109', 'q<=g+d': '35/109', 'nu<=ell0': '5/109', 'us<=d+q': '15/109', 'SchnittSS': '5/109'}
rest: {'v': '40/109', 'e': '210/109', 'h': '165/218', 'EE': '25/436'}
Schnitt nur D_S x= 15/68 r/m= 1647/340
primal: {'x': '15/68', 'g': '3/340', 'd': '9/85', 'n': '99/170', 's': '99/170', 't': '3/20', 'B': '147/340', 'eps': '15/68', 'sig': '18/85', 'nu': '3/340', 'dT': '24/85', 'kap': '9/68', 'u': '15/68', 'dO': '9/85', 'q': '39/340', 'us': '15/68'}
dual eq: {'DIM1': '53/68', 'DIM3': '5/68', 'v=n-s': '25/68'}
dual le (subtract): {'s<=t+B': '15/68', 'EE<=2R': '9/68', 'R43': '3/68', 'kap<=B+EE-2t': '9/68', 'Q19': '41/136', 'dO<=d': '25/136', 'q<=g+d': '49/136', 'nu<=ell0': '1/34', 'us<=u': '1/34', 'us<=d+q': '3/17', 'SchnittSSS': '7/136'}
rest: {'v': '7/17', 'e': '131/68', 'h': '53/68', 'R': '13/68'}
Schnitt nur D_S ohne LPQ x= 15/68 r/m= 1647/340
primal: {'x': '15/68', 'g': '3/340', 'd': '9/85', 'n': '99/170', 's': '99/170', 't': '3/20', 'B': '147/340', 'eps': '15/68', 'sig': '18/85', 'nu': '3/340', 'kap': '9/68', 'u': '15/68', 'dO': '9/85', 'q': '39/340', 'us': '15/68'}
dual eq: {'DIM1': '53/68', 'DIM3': '5/68', 'v=n-s': '25/68'}
dual le (subtract): {'s<=t+B': '15/68', 'EE<=2R': '9/68', 'R43': '3/68', 'kap<=B+EE-2t': '9/68', 'Q19': '41/136', 'dO<=d': '25/136', 'q<=g+d': '49/136', 'nu<=ell0': '1/34', 'us<=u': '1/34', 'us<=d+q': '3/17', 'SchnittSSS': '7/136'}
rest: {'v': '7/17', 'e': '131/68', 'h': '53/68', 'R': '13/68'}

```

## Anhang B — Viererschicht, reduzierte Abzählung

**hergeleitet (Prosa)** — Annahmen ausdrücklich: g=0,d=1,n=4, e=0, s=1,h*=m−10 für B, s=0,h*=0 für E; r=5m−1; Δ_A=4. Aus (1) und RP (14)–(16) folgen die im Code vorangestellten festen Parameter; die restlichen Schleifen sind die Spezialisierung von FQ A.1. Der alte Sättigungsfilter und Annullatorfilter werden nur in den dortigen Gültigkeitsbereichen übernommen. Keine neue Gleichheit zwischen unabhängigen Hilfsrängen. Die Zeile `after new cut` testet die stärkere Ungleichung (N0) und nicht nur (N1); a″_S=a_b ist hier exakt. Ausgabe zählt Hilfstupel.

```python
# Specialize the allowed Fable A.1 filter to Delta_A=4 and g=0,d=1.
# From the dimension identities: u=us=2, dO=q=aU=1,
# nu=qY=ell=ell0=eta=0. n=4, v=4-s.
from itertools import product
from collections import Counter

def witnesses(m,s,h,char2):
    n=4; v=n-s; rho=m+1; S=2*m-1
    for k in range(max(n+3,8 if s else 7),min(m,3*v)+1):
      for L in range(max(3*k-rho,10 if s else 6), min(S,3*k-rho+h,n+5*v)+1):
       for eps,sig,p,B,R,t,ab in product(range(3),range(3),range(2),range(5),range(2),range(s+1),range(2)):
        N=n-B; eo=R # d=aU=1; R=0 => eo=0, R=1 => eo=1
        if p>sig or sig>1+p or s>2*(eps+sig): continue
        if B+R>min(n,eps+sig) or R>eps: continue
        if s>t+B or t>N or 2*t>B: continue
        if R==0 and B==2*t and s>t: continue
        if not char2 and sig>eps: continue
        jrel=3*n-k-2*s
        if jrel<0: continue
        extra=0 if jrel<=2 else jrel//2
        if eps+sig>B+R+h+extra: continue
        if not max(0,sig-1)<=sig-p<=1: continue
        if B>4-ab or R>ab: continue
        if 6*N>L+h+3*B-s: continue
        if 3*N>k: continue
        j=max(0,3-B) if s==1 else 0
        if j*(j-1)//2>0: continue
        if s and B+R==4: continue # Restprofile §5.1
        if not s and k>=10 and B==4 and R==0: continue # §5.2
        delta=min(2*v+B,2*N,h+v+B) if char2 else 0
        if char2 and s: delta=min(delta,3,16-L)
        if char2 and not s and k==11 and h==0: delta=0
        if 6*N>L+3*eo+delta: continue
        yield (k,L,eps,sig,p,B,R,t,ab,eo)

for name,m,s,h in [('B10',10,1,0),('B11',11,1,1),('E11',11,0,0)]:
    for char2 in [True,False]:
        rows=list(witnesses(m,s,h,char2))
        print(name,'char2=',char2,'rows',len(rows))
        print('slack:',sorted(Counter(4-a[5]-a[6] for a in rows).items()))
        sat=[a for a in rows if a[5]+a[6]==4]
        print('saturated (k,L,eps,sig,p,B,R,t,ab,eo):',sat)
        # Delta_S=Delta_A=4, a''_S=ab, nu=0. Exact new inequality.
        survivors=[a for a in rows if 2*s+a[5]+a[6]+2*a[8]<=14]
        print('after new cut:',len(survivors))

```

**hergeleitet (Prosa)** — Rohausgabe (`python _ecke_enum4.py`):

```text
B10 char2= True rows 68
slack: [(1, 36), (2, 32)]
saturated (k,L,eps,sig,p,B,R,t,ab,eo): []
after new cut: 68
B10 char2= False rows 48
slack: [(1, 24), (2, 24)]
saturated (k,L,eps,sig,p,B,R,t,ab,eo): []
after new cut: 48
B11 char2= True rows 208
slack: [(1, 96), (2, 112)]
saturated (k,L,eps,sig,p,B,R,t,ab,eo): []
after new cut: 208
B11 char2= False rows 152
slack: [(1, 72), (2, 80)]
saturated (k,L,eps,sig,p,B,R,t,ab,eo): []
after new cut: 152
E11 char2= True rows 162
slack: [(0, 8), (1, 54), (2, 74), (3, 26)]
saturated (k,L,eps,sig,p,B,R,t,ab,eo): [(7, 9, 2, 2, 1, 3, 1, 0, 1, 1), (7, 9, 2, 2, 1, 4, 0, 0, 0, 0), (8, 12, 2, 2, 1, 3, 1, 0, 1, 1), (8, 12, 2, 2, 1, 4, 0, 0, 0, 0), (9, 15, 2, 2, 1, 3, 1, 0, 1, 1), (9, 15, 2, 2, 1, 4, 0, 0, 0, 0), (10, 18, 2, 2, 1, 3, 1, 0, 1, 1), (11, 21, 2, 2, 1, 3, 1, 0, 1, 1)]
after new cut: 162
E11 char2= False rows 96
slack: [(0, 8), (1, 39), (2, 45), (3, 4)]
saturated (k,L,eps,sig,p,B,R,t,ab,eo): [(7, 9, 2, 2, 1, 3, 1, 0, 1, 1), (7, 9, 2, 2, 1, 4, 0, 0, 0, 0), (8, 12, 2, 2, 1, 3, 1, 0, 1, 1), (8, 12, 2, 2, 1, 4, 0, 0, 0, 0), (9, 15, 2, 2, 1, 3, 1, 0, 1, 1), (9, 15, 2, 2, 1, 4, 0, 0, 0, 0), (10, 18, 2, 2, 1, 3, 1, 0, 1, 1), (11, 21, 2, 2, 1, 3, 1, 0, 1, 1)]
after new cut: 96
```

## Bilanz

| Kontrollpunkt | Urteil | Ergebnis / Prüfgrenze |
|---|---|---|
| 1 — LP-Zeilen | trägt mit Korrektur | Jede Basiszeile zugeordnet; bekannte affine Schnitte fehlen und schneiden endliche Gleichheitsprofile ab, nicht den homogenen Grenzwert. |
| 2 — rationale Ecke und Zertifikate | trägt | Vier Referenzwerte exakt; 402/83 mit expliziter Linearkombination; keine bloße Rückrundung. |
| 3 — Δ_A=4 | trägt mit Korrektur | u=2, d_Ω=q=1, ν=ℓ₀=0 für alle drei; B+R≤3 nur B₁₀/B₁₁; E₁₁ besitzt acht gesättigte Hilfstupel je Charakteristik. |
| 4 — K2 | trägt | Charakteristikfreie Delta-Kerndimension und gemeinsame Bildinklusion, Vorzeichen kontrolliert. |
| 5 — linearer Sättigungspreis | erreicht | (N0)/(N1) aus gemischter Koszul-Identität, Schnittcodimension und Lift; auf voller kritischer Schicht s+R≤5d; auch für Schlupf gültig. |
| 5 — kleine Viererschicht | offen | Alle 438 Char.-2-Hilfstupel passieren den neuen Schnitt; kein vollständiger Kleinfallabschluss. |
| 5 — Steigung mit neuem Schnitt | hergeleitet (Prosa) | 68x≥15m+28v+131e+53h*+13R; 1647m≤340r; exaktes LP-Optimum mit und ohne LPQ. |
| Weiterarbeit | offen | Unabhängige Gegenlesung, insbesondere (13)–(19); Lean-Bau; reine u-Schranke und kleinprofilbezogene Zusatzargumente. |
