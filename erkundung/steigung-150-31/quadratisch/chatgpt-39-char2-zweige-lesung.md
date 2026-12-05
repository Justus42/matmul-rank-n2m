Außerhalb der Stufen, ungeprüft, kein Status.

# C39 — Unabhängige Lesung der Zweig-Erkundung zu N₂ = 2 und N₂ = 1

## §0 Lesestand und Ergebnis

**übernommen (Quelle).** Repo `Justus42/matmul-rank-n2m`, [main am festen SHA `ea277d0f24b2a01efd7cadb1ef5e811a2905028d`](https://github.com/Justus42/matmul-rank-n2m/tree/ea277d0f24b2a01efd7cadb1ef5e811a2905028d/erkundung/steigung-150-31/quadratisch), abgefragt am 5.12.2026 nach dem Merge von [PR 486](https://github.com/Justus42/matmul-rank-n2m/pull/486) (Merge-SHA `9441dd1f1e8080441b2e73c7486a74edd3b36f6d`, Vorfahr des gelesenen Main-SHA); gelesen: [claudecode-char2-r0-sieben-zweige.md](https://github.com/Justus42/matmul-rank-n2m/blob/ea277d0f24b2a01efd7cadb1ef5e811a2905028d/erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-zweige.md) (Z), zugehöriges `.py`, `claudecode-char2-r0-sieben-hebel.md` (H), `chatgpt-38-char2-hebel-lesung.md` (C38), `claudecode-char2-r0-sieben-n2-zwei-bauplan.md` §1 (Plan), die benötigten Eingänge aus `antigravity-char2-r0-sieben.md` §1 (A1), `-2.md` §§2.1, 3.2, 4 (A2) und `-3.md` §§0.2, 1.1 (A3); die ausgeschlossenen Dateien wurden nicht geöffnet, kein Lean, keine Repo-Änderung.

**hergeleitet (Prosa).** Die Quintiken, die Reduktion über P₀ und die Interpolation tragen unter den übernommenen Eingängen, mit Präzisierungen zur fünften Quintik, zur Null-Leitteilabbildung und zur Skalarenweiterung. Die gewichtete Tangentenregel trägt für die in den Tabellen verwendeten Mindestordnungen, aber die Begründung von (Z8) muss den Fall höherer tatsächlicher Ordnungen getrennt behandeln; als allgemeine Formel mit den tatsächlichen Ordnungen ist sie so nicht hergeleitet. Die beiden ausgewählten Tabellenzeilen stimmen einschließlich des Zusatzgewinns in J, unter der Voraussetzung nichtnulliger, nach der vorgesehenen Kürzung teilerfremder Formen.

**offen.** (F2) über dem algebraischen Abschluss ist hinreichend, aber stärker als für die Ausschlüsse erforderlich; eine Herleitung von (F2) und eine GCD-Aufzählung wurden nicht begonnen, der Originallauf wurde durch SHA-256 der GitHub-Bytes ersetzt.

## §1 Punkt 1 — Z §§2.1–2.5: Quintiken und Reduktion auf D

### 1.1 Rahmen, Frobenius und Darstellung

**übernommen (Quelle).** A1 §1.1(1),(4)–(6), A2 Satz 7 und Satz 8, A3 §0.2 und Satz 11, C38 §§1–2: `U₀ = ⟨w*,v¹,v²⟩`, `ker T = Kw*`, `T(U₀)=J₀`, `T(J₀)⊆H_Y·P₁`, `(S₀+T²)(J₀)⊆H_Y·P₁`, `v²|p*=0`, `C₀(v¹)(p*)≠0`, `H₇=U₀·P₁⊆W_even`, `dim H₇=7`. Ich benutze die R-/V-Eingänge sowie Satz 11 in der Fassung von C38, ohne die gesamte Kette aus den Brent-Gleichungen neu herzuleiten. In den folgenden Rechnungen bezeichnet K den algebraischen Abschluss des Rahmenkörpers F (in A1 ursprünglich `F=K(z)` mit anderer Bedeutung des Buchstabens K); alle Räume und Operatoren sind nach K erweitert. Insbesondere sind Frobenius und seine inverse Wurzelabbildung Automorphismen des Skalarfeldes. Die Faserdimensionen, linearen Relationen und Kernangaben ändern sich durch die Körpererweiterung nicht. Bei den Operatoren `ℓ(A)` ist stets `(ℓ/H)(A)` in der ursprünglichen affinen Karte gemeint, nicht die Auswertung einer beliebigen neuen homogenisierenden Koordinate.

**hergeleitet (Prosa).** Die Eindeutigkeit von `h=Σ ℓ_k(A)h_{G_k}` folgt aus `ker ev₂=⟨R⟩`, wobei R einen nichtverschwindenden Grad-2-Anteil hat; folglich ist die Auswertung auf `H⊗P₁` injektiv. Nach A3 §0.2 ist `G↦h_G` eine Frobenius-semilineare Bijektion, nicht eine K-lineare Bijektion in dieser Schreibweise. Für einen Basiswechsel `ℓ'=Mℓ` muss daher für die Spalten G,G' gelten `G^[2]=MᵀG'^[2]`, d.h. die quadrierten Koeffizienten transformieren gewöhnlich linear. Damit sind Basisunabhängigkeit und K-Linearität von rep unmittelbar:

```text
rep(h)=ℓᵀG^[2]=ℓ'ᵀG'^[2],   rep(ch)=c rep(h).       (39.1)
```

**hergeleitet (Prosa).** Die Abbildung `C_k` ist additiv und invers-Frobenius-semilinear, wie `[Ov]_k` für lineares O. Insbesondere ist das Produkt der beiden semilinearen Faktoren bei gemeinsamem Skalieren linear in c, nicht in √c. Für `𝒪` aus Z §2.1 sind die drei Operatoren `T,T²,(S₀+T²)T` zulässig: die Inklusionen folgen aus den oben genannten Bildern von J₀, die Fasertreue und Kommutation mit den A_i aus (V2), und alle drei Operatoren annullieren w*. Die Abbildungen

```text
Ψ^O(v,v')=Σ_k([Ov]_k C_k(v')+[Ov']_k C_k(v)),
Q(v)=rep(Tv)+Σ_k[T²v]_k C_k(v)                         (39.2)
```

**hergeleitet (Prosa).** sind homogen in den Polynomvariablen vom Grad 5 oder null. Beide sind auf `U₀/Kw*` wohldefiniert, weil `ℓ_k(A)w*=ℓ_k(p*)w*`, die Kubik von w* null ist und die Operatoren w* annullieren. Aus Additivität, Charakteristik 2 und (39.1) folgt

```text
Ψ^O(cv,v')=√c Ψ^O(v,v'),   Ψ^O(v,v)=0,
Q(cv)=cQ(v),
Q(v+v')=Q(v)+Q(v')+Ψ^{T²}(v,v'),
Q(v¹+c v²)=Ψ₃+c Ψ₂+√c Ψ₄.                             (39.3)
```

**hergeleitet (Prosa).** Somit stimmen (Z1),(Z2),(Z5) und die Identifikation der fünf Kandidaten. Bei Ψ₂ ist die Konstantenfreiheit `[Tv²]₀=[T²v²]₀=0` aus A3 Satz 11/C38 wesentlich; die Verwendung von `Z,X,Y` in der expliziten Formel für Ψ₃ bedeutet die Basis `ℓ₀,ℓ₁,ℓ₂`, nicht notwendig die Normalformkoordinaten. „Drei weitere Quintiken“ bedeutet drei weitere Kandidaten, nicht drei garantiert nichtnullige oder linear unabhängige Polynome.

### 1.2 Verschwinden auf S, Eigenpunkte und p*

**hergeleitet (Prosa).** Für P∈S wähle einen gemeinsamen skalaren Fasermaßstab, schreibe v_P für die entsprechende Koordinate und κ für den Nichtnullfaktor aus A3 §0.2. Da `C_k(v)(P)²=ℓ_k(P)v_P/κ` in H=1 und `Σℓ_k(P)[Ov]_k(P)²=(Ov)_P/κ`, ergibt Quadrieren von (39.2) ohne Kreuzterme:

```text
κ² Ψ^O(v,v')(P)²=(Ov)_P v'_P+(Ov')_P v_P=0,
κ² Q(v)(P)²=(Tv)_P²+(T²v)_P v_P=0.                   (39.4)
```

**hergeleitet (Prosa).** Im ersten Fall wirkt O als Skalar o_P auf der eindimensionalen Faser, im zweiten T als t_P und T² als t_P². Man muss durch keinen dieser Skalare teilen. Injektivität des Frobenius liefert das Verschwinden der Quintiken selbst. Jede liegt in `(I*²)₅`; die minimalen gewichteten Ordnungen der Faktoren aus `I₂*` und `I₃*` sind b(e) (C38 (38.8)), also haben die Produkte und deren Summen mindestens Gewicht 2b(e) an jedem Eigenpunkt e. Lineare Faktoren in rep können die Ordnung nur erhöhen. Das gilt auch für Ψ₅ ohne irgendeine Annahme über S₀T=TS₀.

**hergeleitet (Prosa).** In p* ist die Funktionalargumentation von Z §2.2 tragfähig: `W_even→W_{p*}` ist surjektiv (bereits H_Y wertet dort surjektiv aus). Die Kubik ist an p* die Determinante mit den Spalten `p*,E_w p*,E* p*`; weil p* kein Eigenpunkt ist, ist ihr Quadrat ein von null verschiedenes lineares Funktional φ auf W_{p*} mit Kern `Kw*|p*`. Insbesondere ist die Definition unabhängig vom Repräsentanten der Faser. Für `h=Σℓ_k(A)h_{G_k}` gilt `φ(h|p*)=G₀(p*)²` durch `C_{h_G}=H G`, und `C_k(v)(p*)=0` für k>0. Da T_{p*} Rang 1 hat und denselben Kern wie φ, existiert ein fester Vektor e mit `T_{p*}x=φ(x)e`. Für jedes O aus 𝒪 gilt ebenso `O_{p*}x=φ(x)e_O`, weil O fasertreu ist und w* annulliert. Demnach gilt mit unterdrücktem Faserindex p*:

```text
Ψ^O(v,v')(p*)²=φ(Ov)φ(v')+φ(Ov')φ(v)=0,
Q(v)(p*)²=φ(Tv)²+φ(T²v)φ(v)
          =φ(e)²φ(v)²+φ(e)²φ(v)²=0.                 (39.5)
```

**hergeleitet (Prosa).** Damit ist auch die nicht unmittelbar aus der Normierung von v² folgende Ordnung der neuen Ψ₃ korrekt; alle fünf Kandidaten haben in p* mindestens Ordnung 1. Das Argument benutzt nicht, dass T_{p*} diagonalisierbar wäre. Einzelne quadratische Koeffizienten brauchen in p* nicht zu verschwinden. Ergebnis zu §§2.1–2.2: nachgerechnet.

### 1.3 Leitteile in q: vier sichere Vielfache, ein Vorbehalt

**übernommen (Quelle).** Für N₂=2 liefert C38 (38.8)–(38.11) die lineare Injektion ι_q, die Frobenius-semilineare Faseridentifikation `f_q:K³/Kq→W_q`, und die Basis a,b der Wurzelwerte von v¹,v² mit `Δ=det(a,b)≠0`. Ich verwende diese Basisbedingung aus r_λ=3, nicht bloß die im Zufallsmodell vorgegebene Unabhängigkeit.

**hergeleitet (Prosa).** Für jeden K-linearen fasertreuen Operator O ist `O'=f_q⁻¹ O_q f_q` linear, weil `f_q(cx)=c²f_q(x)` und die inverse Abbildung die Quadratwurzel desselben Skalars zurückholt. Konjugation respektiert Komposition und Addition. Mit `s_k=√ℓ_k(q)` in H(q)=1 und Wurzelwert x von v gilt modulo Kq

```text
Σ s_k c_[Ov]_k = O'x,   [C_k(v)]_b=s_k ι_q(x),
[rep(Tv)]_(2b) = (Σ s_k ι_q(c_[Tv]_k))²=ι_q(T'x)².   (39.6)
```

**hergeleitet (Prosa).** Variable Anteile der ℓ_k tragen nur zu höheren Gewichten bei. Die Rechnung ist auch bei einzelnen s_k=0 gültig, ohne Division. Mit `B_A(x,y)=ι_q(Ax)ι_q(y)+ι_q(x)ι_q(Ay)` ist B_A alternierend und bilinear, also `B_A(x,y)=det(x,y)B_{A,0}`. Aus (39.6) folgen `[Ψ^O(v,v')]_(2b)=B_{O'}(x,x')` und `[Q(v)]_(2b)=B_{T'}(x,T'x)`. Cayley–Hamilton in Charakteristik 2 liefert `T'²=tr(T')T'+det(T')id`, und B annulliert skalare Operatoren. Somit bei `T'a=t₁₁a+t₂₁b`, `T'b=t₁₂a+t₂₂b`:

```text
([Ψ₁],[Ψ₂],[Ψ₃],[Ψ₄])=Δ B₀ (1,t₁₂,t₂₁,t₁₁+t₂₂),
[Ψ₅]=Δ B_{O',0},   O'=(S₀'+T'²)T'.                  (39.7)
```

**hergeleitet (Prosa).** Alle Faktoren in (39.7) stimmen, insbesondere stehen dort t_ij ohne zusätzliche Wurzel; t_ij sind bereits Matrixeinträge in Wurzelkoordinaten. Für `f=ι_q(e₁)`, `g=ι_q(e₂)` ist `B_{A,0}=A₁₂ f²+(A₁₁+A₂₂)fg+A₂₁ g²`. Die drei Produkte sind unabhängig in den gewöhnlichen und den beiden gewichteten lokalen Koordinaten. Daher ist der Kern von `A↦B_{A,0}` genau die skalare Gerade; `[Ψ₅]∈KB₀` gilt genau dann, wenn `O'∈span{id,T'}`. Das gilt auch bei B₀=0 in der Lesart `O'` skalar.

**offen.** Fehler/Präzisierung Z §0 Punkt 1 und §2.3 letzter Absatz: Die pauschale Formulierung, die Leitteile aller drei zusätzlichen Quintiken seien Vielfache von B₀, ist für Ψ₅ nicht gesichert. Für nichtskalares T' genügt zwar die Kommutation von S₀' und T' (der Zentralisator eines nichtskalaren 2×2-Endomorphismus ist `span{id,T'}`), im skalaren Fall ist diese Kommutation aber automatisch und reicht nicht: dann müsste O' selbst skalar sein. (V2) garantiert nur die Kommutation mit A_i, nicht die hier benötigte. Reparatur: im Überblick und in der Folgerung ausdrücklich nur Ψ₁,…,Ψ₄ verwenden und Ψ₅ als zusätzlichen Kandidaten mit offenem Leitteil belassen; genau diese Beschränkung wird im folgenden §2.4 tatsächlich vorgenommen. Kein Einfluss auf die dortige Reduktion.

### 1.4 Ersatzelement und D

**hergeleitet (Prosa).** Sei `P₀=span{Ψ₁,…,Ψ₄}` und `L_q:P₀→K[x,y]_(2b)` die lineare Abbildung auf den gewichteten Teil vom Gewicht 2b(q). Definiere in beiden Fällen einheitlich

```text
V₊=ker L_q.                                          (39.8)
```

**hergeleitet (Prosa).** Ist T' nichtskalar, so ist B₀≠0, und (39.7) gibt `im L_q=KB₀`, weil Δ≠0. Genau bei `dim P₀=1` ist V₊=0, dann `P₀=KΨ₁` und die Faktoren der drei Proportionalitäten sind durch (39.7) bestimmt. Ist T' skalar, so ist L_q=0 und V₊=P₀, sodass genau der gemeinsame Nullzweig den Hebel verhindert. Dies ist D. Die Definition in Z (Z4) über einen „Koeffizienten von B₀“ ist bei B₀=0 nicht eindeutig; (39.8) behebt diese rein definitorische Lücke.

**hergeleitet (Prosa).** Jedes nichtnullige Ψ'∈V₊ erfüllt dieselben Mindestordnungen wie Ψ₊ aus H: in q mindestens 2b(q)+1, in anderen Eigenpunkten mindestens 2b(e), in p* mindestens 1. Das Verschwindungsargument auf S gilt für jede lineare Kombination. Die Geradenteilbarkeit folgt in den kollinearen Lagen aus denselben Restriktionsschranken wie in H §1.5 und C38 §4.1. Die Ersatzwahl Ψ' muss nicht die alte Ψ₊ sein (gerade diese kann null sein), entgegen der zu starken Kurzformulierung in Z §3.4 „Wo D nicht eintritt, ist Ψ′=Ψ₊“. Korrektur: *kann* gewählt werden, falls Ψ₊≠0; sonst ein anderes nichtnulliges Element von V₊. Es wird keine Teilerfremdheit dadurch gesichert.

### 1.5 D und die Identität Q(v)=0

**hergeleitet (Prosa).** In D schreibe `Ψ_i=α_i Ψ₀` für i=2,3,4 (mit Ψ₀=Ψ₁ bei nichtskalarem T', sonst Ψ₀=0). Setze `c=γ²` in (39.3). Die Gleichung

```text
Q(v¹+γ²v²)=(α₃+α₄γ+α₂γ²)Ψ₀=0                      (39.9)
```

**hergeleitet (Prosa).** hat für `α₂≠0` oder `α₄≠0` eine Lösung über dem algebraischen Abschluss. Sind beide null, wähle v=v², dessen Q bereits null ist; im skalaren Nullzweig kann man ebenfalls v² nehmen. Die Klassen von v¹,v² sind unabhängig modulo Kw*, also ist die gewählte Klasse nichtnullig. Es gibt keine implizite Forderung, dass γ bereits im ursprünglichen F liegt. Der Nachweis von (Z6) in D trägt mit der ausdrücklichen Skalarenweiterung. Im nichtskalaren D-Fall ist Q(v) wegen `P₀=KΨ₁` mit nichtverschwindendem Leitteil genau dann null, wenn sein Leitteil null ist, also `det(x,T'x)=0` für den Wurzelwert x. Da x≠0, ist das genau die Eigenvektorbedingung. Für x=a+γb lautet sie `t₁₂γ²+(t₁₁+t₂₂)γ+t₂₁=0`; die Richtung b ist im homogenen Ansatz ebenfalls enthalten. Ergebnis Punkt 1: nachgerechnet, mit den genannten Präzisierungen; kein Ausschluss von D.

## §2 Punkt 2 — Z §§3.1–3.2: Interpolation auf L

**hergeleitet (Prosa).** Auf der E*-invarianten zweidimensionalen Ebene über L liegt `P×E*P` in deren eindimensionalem Normalenraum, also `Q*|L=D_L n_L`, mit nichtnulliger binärer Quadrik D_L. Wäre D_L null, bestünde L aus Eigenpunkten, ausgeschlossen nach A2 Satz 7. Seine projektiven Nullstellen sind genau die Eigenpunkte auf L, auch wenn sie mehrfach auftreten. Daher `C_w|L=D_L m_w` mit `m_w(P)=n_L·E_wP`, unabhängig von den Repräsentanten modulo I und E*. Für P∈S∩L darf D_L(P)² gekürzt werden, sodass (Z7) korrekt ist. Die folgende Rechnung nutzt nur die beiden affinen Punkte p*,q in H=1, nicht eine Annahme über Diagonalisierbarkeit auf L.

**hergeleitet (Prosa).** Parametrisiere `P(t)=p*+td` in dieser Karte, `q=P(t_q)`, `t_q≠0`, `ℓ_k(P(t))=λ_k t` für k=1,2. Mindestens ein λ_k ist nichtnullig, da sonst die beiden unabhängigen Linearformen auf L verschwänden. Für das v²-Tripel gilt wegen des Nullwertes in p* `m_k(t)=μ_k t`. Die Werte am anderen Punkt q sind nach (38.10) `μ_k t_q=s_k n_L b`, mit `s₀=1` und `s_k²=t_qλ_k`. Somit

```text
μ_k²=t_qλ_k μ₀²,
P(t)∈S∩L ⇒ μ_k²=tλ_k μ₀² ⇒ (t+t_q)λ_k μ₀²=0.        (39.10)
```

**hergeleitet (Prosa).** Die Kürzung durch t² in (39.10) ist erlaubt, da p*∉S. Falls `n_L b≠0`, ist μ₀≠0 und jeder Kandidat ist q, ebenfalls nicht in S. Falls `n_L b=0`, verschwinden die linearen m_k in den zwei verschiedenen Punkten p*,q, also auf der ganzen Geraden. Dann teilt L alle drei Kubiken zu v².

**hergeleitet (Prosa).** Für das v¹-Tripel ist `m₀(t)=γ+δt`, γ≠0 (Z §2.2, A2 Satz 8(2)), und `m_k(t)=μ_k t` für k>0. Aus den q-Werten folgt `μ_k²=λ_k(n_L a)²/t_q`; für t≠0 liefert (Z7) nach Kürzung mit einem nichtnulligen λ_k

```text
t_q δ² t²+(n_L a)²t+t_q γ²=0.                         (39.11)
```

**hergeleitet (Prosa).** q ist eine Wurzel dieser Gleichung, denn `γ+δt_q=n_L a`. Das konstante Glied ist nichtnullig; bei `n_L a≠0` ist die Gleichung insbesondere nicht identisch null. Sie hat höchstens eine von t_q verschiedene Wurzel. Falls δ=0, ist sie linear und hat nur die Wurzel t_q; die Formel der Vorlage für die zweite Wurzel `γ²/(δ²t_q)` ist deshalb nur bei δ≠0 zu schreiben. Die Zählung selbst bleibt richtig. Da a,b eine Basis des Quotienten bilden, können `n_L a` und `n_L b` nicht beide null sein. In Verbindung mit (39.10) folgt `b_L=|S∩L|≤1` ohne Verwendung einer Quintik.

**hergeleitet (Prosa).** Die stärkere Aussage zum Unterzweig Σ_L benötigt Ψ₂, aber nicht ihre globale Nichtnulligkeit. Nach C38 (38.18) ist `Ψ₂|L=D_L² l₂` mit binärer Linearform l₂, `l₂(p*)=0` und

```text
l₂(q)=(n_L T'b)²+(n_L T'²b)(n_L b).                  (39.12)
```

**hergeleitet (Prosa).** Im einzig möglichen Zweig `n_L b=0` ist l₂(q)=(n_L T'b)². Ist das nicht null, hat l₂ genau die Nullstelle p* und kein Punkt von S∩L kann Ψ₂ annullieren. Andernfalls liegt T'b in `ker n_L=Kb`. Der Kern ist eine Gerade im zweidimensionalen Quotienten, also ist sie T'-invariant genau dann, wenn `n_L T'∈K n_L`. Damit gilt

```text
S∩L≠∅ ⇒ n_L b=n_L T'b=0 ⇒ n_L T'∈K n_L.             (39.13)
```

**hergeleitet (Prosa).** Ergebnis Punkt 2: nachgerechnet; `b_L≤1` stets, `S∩L=∅` außerhalb Σ_L und damit auch außerhalb der Invarianz (38.18). Weder die Umkehrung noch ein Ausschluss von Σ_L folgt. Die Aussage in Z §3.2, „weder Ψ … wird dafür gebraucht“, gilt für b_L≤1 und für das Verschwinden bei `n_L b≠0`; für die stärkere notwendige Bedingung `n_L T'b=0` wird gerade (39.12) verwendet. Präzisierung: unabhängig von der Nichtnulligkeit des Büschels, nicht unabhängig von allen Quintikidentitäten. Auch die degenerierten Fälle δ=0 und mehrfacher Eigenpunkt auf L erfordern keine zusätzliche Zählannahme.

## §3 Punkt 3 — Z §4.2: gewichtete Tangentenregel (Z8)

### 3.1 Gemeinsamer Faktor des Gewicht-2r-Anteils

**übernommen (Quelle).** In J∈P₁ gilt für `r=2` (jordan₂₊₁) bzw. `r=3` (jordan₃) die gewichtete Koordinatenwahl `(x,y)` mit Gewichten (1,r), wobei y im dritten Jordanfall die lokale Koordinate `T=Y+X²/Z` ist (in der Karte Z=1). Nach H §1.2/C38 (38.8) gilt `ι_J:K³/KJ→V_J=span{y,x^r}` bijektiv. Für die eindimensionale Faser ist die Auswertung auf W_even das Quadrat eines von null verschiedenen linearen Funktionals `η(c)=n·c` auf K³/KJ, nach Wahl eines Fasermaßstabs. Dies ist die bereits in H/C38 benutzte Wurzelform der Faser, nicht eine neu angenommene Glattheit von J. Sie folgt ebenso aus der nichtnulligen linearen Auswertung auf den quadrierten Koeffizienten modulo J^[2]; die Umkehrung des Frobenius macht sie linear auf dem Quotienten. Die beiden lokalen Koordinaten sind auch bei r=3 reguläre Parameter.

**hergeleitet (Prosa).** Schreibe `f=ι_J⁻¹(x^r)`, `g=ι_J⁻¹(y)`, `A=η(f)`, `B=η(g)`. Falls A≠0, ist das Funktional auf V_J das A-fache der Auswertung bei `(x,y)=(1,B/A)`; falls A=0, ist es das B-fache der Auswertung bei `(0,1)`. A und B sind nicht beide null. Ein etwaiger Unterschied zwischen dem Vertreter H(J)=1 und der lokalen Normalformkarte multipliziert die homogenen Leitteile durch gemeinsame von null verschiedene Faktoren und ändert den Nullrichtungsbefund nicht.

**hergeleitet (Prosa).** Setze `A_v=η(E_v J)` und `s_k=√ℓ_k(J)` in H=1. Aus den eindimensionalen Fasergleichungen folgen `η(E_{C_k(v)}J)=s_k A_v` sowie `Σ s_k η(c_[Ov]_k)=√o_J A_v`. Bei T und T² sind dies √t_J bzw. t_J. Unter der Auswertung des Gewichts-2r-Anteils in der gerade gewählten Richtung ergeben sich, bis auf denselben nichtnulligen Maßstabsfaktor, die folgenden Ausdrücke:

```text
Ψ^O: √o_J (A_v A_v' + A_v' A_v)=0,
Q:   (√t_J A_v)² + t_J A_v²=0,
M(F,G): √F(J)√G(J)(A_u A_w+A_w A_u)=0,
Φ_u(F,G): G(J)F(J) A_u² + F(J)G(J) A_u²=0.            (39.14)
```

**hergeleitet (Prosa).** Die letzte Rechnung gilt ebenso für Φ_w. Dies rechtfertigt den behaupteten Nullwert für den *Anteil* vom Gewicht 2r, auch wenn er identisch null ist. Ein gewichtshomogener Anteil von Gewicht 2r ist eine binäre Quadrik in `X=x^r,Y=y`. Sein Verschwinden bei (1,μ) bzw. (0,1) impliziert Teilbarkeit durch `y+μx^r` bzw. `x^r`. Das ist eine Polynomteilbarkeit des gewichteten Anteils, nicht des gesamten lokalen Polynoms. Bis hierher trägt Z §4.2 vollständig.

### 3.2 Schnittlänge unter der endlichen Überlagerung

**hergeleitet (Prosa).** Sei `R=K[[x,y]]`, `R'=K[[u,v]]` und `π(x)=u,π(y)=v^r`. Als R-Modul ist R' frei mit Basis `1,v,…,v^{r−1}`, denn jede Potenzreihe zerfällt eindeutig nach dem Exponenten von v modulo r. Für zwei Kurven F,G ohne gemeinsame Komponente ist `R/(F,G)` von endlicher Länge am betrachteten Punkt, und durch Quotientieren der freien Modulzerlegung folgt

```text
I₀(πF,πG)=dim_K R'/(πF,πG)=r dim_K R/(F,G)=r I_J(F,G). (39.15)
```

**hergeleitet (Prosa).** Die Bilder bleiben also lokal schnittendlich; insbesondere erzeugt auch die rein inseparable Erweiterung bei r=2 keine gemeinsame Kurvenkomponente. Die ordentlichen Ordnungen der Bilder sind die tatsächlichen gewichteten Ordnungen α,β der Originale, denn unterschiedliche Monome `(i,j)` werden auf unterschiedliche `(i,rj)` abgebildet. Der Teil von Gewicht 2r wird zum gewöhnlichen homogenen Anteil vom Grad 2r.

**hergeleitet (Prosa).** Falls α=β=2r, sind beide Anteile aus §3.1 nichtnullig und zugleich die tatsächlichen Leitformen. Ihr gemeinsamer Faktor wird unter π zu `v^r+μu^r` oder `u^r`. Für r=2 ist ersterer das Quadrat einer Linearform; für r=3 ist er bei μ≠0 das Produkt dreier verschiedener Linearformen über K, bei μ=0 ist er v³. In jedem Fall teilen die gewöhnlichen Tangentenkegel mindestens eine lineare Richtung. Beim Aufblasen der glatten Ebene im Ursprung lautet die lokale Schnittformel `I₀=αβ+Σ I_z(F~,G~)` über die gemeinsamen Punkte auf der Ausnahmekurve. Die strikten Transformierten treffen sich an mindestens einem solchen Punkt, mit positiver endlicher Schnittmultiplizität. Also

```text
α=β=2r ⇒ I₀(πF,πG)≥(2r)²+1 ⇒ I_J≥4r+1.            (39.16)
```

**hergeleitet (Prosa).** Dies benutzt keinen separablen Tangentenkegel und keine gewöhnliche Singularität des ursprünglichen Eigenpunktes. Bei r=2 genügt der eine doppelte lineare Faktor; bei r=3 muss man die drei Richtungen nicht einzeln zählen. Die Rundung in (39.16) ist berechtigt, weil I_J eine ganze Zahl ist und (39.15) exakt gilt.

### 3.3 Lücke im Wortlaut von (Z8) und Reparatur

**offen.** Z §4.2, Übergang „In jedem Fall haben πF und πG eine gemeinsame Tangente“ zu (Z8): Dieser Schluss gilt nicht allein aus dem Verschwinden des Gewicht-2r-Anteils, wenn eine tatsächliche Ordnung größer als 2r ist. In diesem Fall ist der genannte Anteil null, und die nächste nichtnullige Leitform muss nicht denselben Faktor besitzen. Bei beliebigen tatsächlichen Ordnungen α,β ist deshalb `I_J≥ceil((αβ+1)/r)` aus diesem Argument nicht gesichert. Zudem ist `ceil((ab+1)/r)` nicht für beliebige a,b um eins größer als `ceil(ab/r)`, sondern nur bei `r|ab`. Der Originaltext definiert a,b an dieser Stelle nicht ausdrücklich als die benutzten Mindestordnungen. Als lokale Illustration (kein Gegenbeispiel zur vollständigen R-/V-Konfiguration oder zur speziellen Liste): Für F=x^(2r+1), G=y³ ist der Anteil vom Gewicht 2r auf beiden Seiten null; die Bilder haben verschiedene Tangenten, und die Schnittlänge ist exakt `(2r+1)·3`, weil die Monome mit x-Exponent <2r+1 und y-Exponent <3 eine Basis des Quotienten bilden. Die Rechnung in §4 zeigt, dass die um eins erhöhte Formel mit den tatsächlichen Ordnungen in diesem Beispiel scheitert, für beide r.

**hergeleitet (Prosa).** Reparatur ohne neue Strukturannahme: In allen hier benutzten ungekürzten Paaren an J∈P₁ sind die *garantierten* Ordnungen a=b=2r. Sind die tatsächlichen Ordnungen α,β genau 2r, gilt (39.16). Ist eine höher, gilt unabhängig von der Tangentenrichtung die gewöhnliche Produktschranke für die Bilder, daher

```text
α,β≥2r, max(α,β)>2r
⇒ I_J≥ceil(αβ/r)≥ceil((2r+1)·2r/r)=4r+2.             (39.17)
```

**hergeleitet (Prosa).** Die für die vorliegende Liste hinreichende, präzise Fassung ist deshalb

```text
(Z8') Für nichtnullige, lokal schnittendliche F,G der Liste
      an J∈P₁ mit den garantierten Ordnungen a=b=2r gilt
      I_J(F,G)≥4r+1=ceil((ab+1)/r).                   (39.18)
```

**hergeleitet (Prosa).** Für die in §5 verwendeten Fälle (N₂=1 alle Paare aus P₀, N₂=2 mit q=s und J abseits einer gekürzten Geraden) gilt exakt diese Fassung. Wenn die Gerade L an J nicht verschwindet, ist die Kürzung eine Multiplikation mit einer Einheit, also bleiben lokale Schnittlänge und tatsächliche Ordnungen unverändert. An J∈L wird (39.18) nicht auf die Quotienten angewendet. Ergebnis Punkt 3: nachgerechnet, mit echter Begründungslücke im allgemeinen Wortlaut von (Z8), durch die Zweiteilung nach tatsächlicher Ordnung vollständig für die verwendeten Mindestordnungen repariert. Keine allgemeine Aussage über beliebige höhere tatsächliche Ordnungen wird beansprucht.

## §4 Punkt 4 — Z §5: zwei Tabellenzeilen

**übernommen (Quelle).** Die Schwellen sind `12−k` für N₂=2 (Plan §1.5) und `14−k` für N₂=1 (H §3). Für diese Rechnung bedeutet d=0: Die *eingesetzten* Formen sind teilerfremd, also im kollinearen Fall die Quotienten nach der vorgesehenen Teilung durch L. Für die ungekürzten Formen wäre d=0 dort wegen des gemeinsamen Faktors L nicht möglich. Das sollte im allgemeinen Vorbehalt von Z §0/§5 ausdrücklich so stehen. Nichtnulligkeit von M_q und Teilerfremdheit der jeweiligen eingesetzten Paare bleiben Voraussetzungen.

**hergeleitet (Prosa).** N₂=2: Ich wähle die knappe Zeile `jordan₂₊₁, q=J, p* auf Y`, nicht D, `b_L≤1`. Die Ordnungen vor Teilung folgen aus C38 §4 und §1 dieses Berichts, die Geradenordnung aus Plan/H und Z §3.4. In der Reihenfolge J,s,p* sind sie `(6,2,1)` und `(5,2,1)`, die Ordnung von L ist `(2,0,1)`. Beide Polynome sind durch L teilbar (für M_J siehe Plan §1.3, für Ψ' die Restriktion in §1.4). Nach genau einmaliger Teilung sind die Grade 5,4, die Ordnungen `(4,2,0)` und `(3,2,0)`. Der Punkt s liegt nicht auf L; bei k=1 liegt s in P₁ und H4 darf dort angewendet werden. Am Punkt J wird keine Tangentenverbesserung für das gekürzte Paar beansprucht. Mit den getrennt verbuchten Punkten auf L ergibt sich

```text
B_off(k)=5·4−ceil(4·3/2)−(2·2+k),
Rand(k)=(12−k)−(B_off(k)+1).                          (39.19)
```

**hergeleitet (Prosa).** N₂=1: Ich wähle `jordan₂₊₁, dim P₀≥2`, weil diese Zeile gewöhnlichen und gewichteten Zusatzgewinn sowie die ungünstigste Verteilung von k umfasst. Es werden zwei nichtnullige unabhängige Quintiken eingesetzt, deren Teilerfremdheit gesondert vorausgesetzt wird. Beide haben Mindestordnung 4 in J, 2 in s und 1 in p*. Ohne H4 kostet J `ceil(4·4/2)`, s kostet `2·2`, p* kostet 1. Liegt J in P₁, erhöht (39.18) den gebuchten Mindestbeitrag um eins, und für s∈P₁ gilt entsprechend H4. Im ungünstigsten Fall mit nur gewöhnlicher H4 liegt bei k=1 zuerst J in P₁. Die Zählung verwendet nur diese Beiträge, keine neue Kandidatensuche.

**hergeleitet (Prosa).** Eigener Rechenlauf mit `python3 -I -B count.py` (nur Standardbibliothek), Code vollständig; er kontrolliert die beiden ausgewählten Zeilen und die in §3.3 erläuterte lokale Illustration. Er ist unabhängig vom Originalskript und enthält keine GCD-Aufzählung.

```python
from itertools import combinations

def ceildiv(n,r): return -(-n//r)
# N2=2, jordan2+1, q=J, L=Y
M=(6,2,1); P=(5,2,1); L=(2,0,1)
a=tuple(x-z for x,z in zip(M,L))
b=tuple(y-z for y,z in zip(P,L))
print('N2=2 quotient orders:',a,b)
for k in (0,1):
    local=(ceildiv(a[0]*b[0],2),a[1]*b[1]+k,a[2]*b[2])
    off=5*4-sum(local); allowed=12-k
    print(f'k={k} local={local} off={off} allowed={allowed} margins={allowed-off}/{allowed-off-1}')
# N2=1, jordan2+1, J and s; p* contributes 1
for k in range(3):
    rest=[]
    for mode in ('none','ordinary','weighted'):
        worst=max(25-(ceildiv(4*4+int(mode=='weighted' and 'J' in sub),2)
                       +2*2+int(mode!='none' and 's' in sub)+1)
                  for sub in combinations(('J','s'),k))
        rest.append(worst)
    print(f'N2=1 k={k} allowed={14-k} rest={tuple(rest)} margins={tuple(14-k-z for z in rest)}')
# Z8, distinction between actual and guaranteed orders
for r in (2,3):
    i,j=2*r+1,3
    a,b=i,r*j
    print(f'r={r} monomials x^{i},y^{j}: actual orders={a,b} length={i*j} claimed={ceildiv(a*b+1,r)}')
    print(f'r={r} baseline={ceildiv((2*r)**2,r)} tangent={ceildiv((2*r)**2+1,r)} higher={ceildiv((2*r+1)*2*r,r)}')
```

**hergeleitet (Prosa).** Rohausgabe:

```text
N2=2 quotient orders: (4, 2, 0) (3, 2, 0)
k=0 local=(6, 4, 0) off=10 allowed=12 margins=2/1
k=1 local=(6, 5, 0) off=9 allowed=11 margins=2/1
N2=1 k=0 allowed=14 rest=(12, 12, 12) margins=(2, 2, 2)
N2=1 k=1 allowed=13 rest=(12, 12, 11) margins=(1, 1, 2)
N2=1 k=2 allowed=12 rest=(12, 11, 10) margins=(0, 1, 2)
r=2 monomials x^5,y^3: actual orders=(5, 6) length=15 claimed=16
r=2 baseline=8 tangent=9 higher=10
r=3 monomials x^7,y^3: actual orders=(7, 9) length=21 claimed=22
r=3 baseline=12 tangent=13 higher=14
```

**hergeleitet (Prosa).** Ergebnis Punkt 4: nachgerechnet; beide Zeilen aus Z §5 stimmen. In N₂=2 ist der Rand bei b_L≤1 jeweils +1 für k=0,1; in N₂=1 stimmen die drei Reihen ohne H4, mit gewöhnlicher H4 und mit (Z8') jeweils mit Z §4.3 überein, insbesondere +2 durchweg mit gewichteter Regel. Die übrigen Tabellenzeilen sind nicht einzeln unabhängig nachgerechnet; die Grundregeln für ihre Beiträge sind in §§1–3 geprüft. Der Code bestätigt auch die Unterscheidung der tatsächlichen und garantierten Ordnungen in §3, aber die lokale Schnittregel selbst wird durch Prosa und nicht durch die Arithmetik begründet.

## §5 Punkt 5 — Z §2.6: genaue Rolle von (F2)

**hergeleitet (Prosa).** Die hinreichende Aussage lautet nach expliziter Skalarenweiterung für jede der beiden Faserverteilungen N₂=1,2 im vollständigen Rahmen (R1)–(R9), mit den oben übernommenen Eingängen:

```text
(F2_K) Für jedes v∈(U₀⊗_F K)\(K w*) gilt
       Q(v)=rep(Tv)+Σ_k[T²v]_k C_k(v) ≢ 0
       in K[Z,X,Y]_5,  K=F_bar.                     (39.20)
```

**hergeleitet (Prosa).** Genau diese Fassung widerspricht (39.9), also schließt sie D aus, sowohl bei nichtskalarem als auch bei skalarem T'. Auch bei N₂=1 führt `dim P₀≤1` mit denselben Koeffizientenregeln aus (39.3) zu einem solchen nichtnulligen v modulo Kw*: die Gleichung in γ hat eine Wurzel, sofern sie nicht konstant ist, andernfalls wählt man v². Dieser Schluss ist nur eine Prüfung der bereits in Z angegebenen Reduktion, keine Herleitung von (F2_K). Eine Formulierung, die nur v im ursprünglichen F-Raum ausschließt, genügt nicht: die benötigte Wurzel kann außerhalb von F liegen. Die Konfiguration darf jedoch ohne Änderung ihrer linearen Voraussetzungen nach K erweitert werden.

**hergeleitet (Prosa).** (F2_K) ist *hinreichend*, nicht logisch äquivalent zum Ausschluss von D. Für N₂=2 wäre die genau für diesen Hebel benötigte Aussage `V₊≠0` (also `dim P₀≥2` bei nichtskalarem T', `P₀≠0` bei skalarem T'); für N₂=1 genügt `dim P₀≥2`. Ein einzelner Nullwert Q(v)=0 erzwingt nicht umgekehrt sämtliche drei Proportionalitäten aus D. Auch der Satz in Z §4.1, „der Zweig Ψ₁∥Ψ₂ ist also in (F2) enthalten“, ist in dieser strengen Lesart zu weit: die beiden ursprünglichen Quintiken dürfen proportional sein, solange Ψ₃ oder Ψ₄ eine zweite Richtung liefert. Reparatur: (F2_K) schließt den erweiterten schädlichen Zweig `dim P₀≤1` aus; es wird nicht verlangt, dass das ursprüngliche Paar selbst unabhängig ist. Entsprechend ist M_q bei N₂=1 kein benötigter Vorbehalt; dort bleiben Nichtnulligkeit und Teilerfremdheit des gewählten Quintikenpaars zu beachten.

**offen.** Einschätzung: (F2_K) ist als globaler Strukturhebel plausibel genug, um gezielt untersucht zu werden, aber durch die hier geprüften lokalen Identitäten nicht nahegelegt im Sinne eines bereits erkennbaren Widerspruchs. In q ist der niedrigste Teil in einer Eigenrichtung automatisch null, in p* ist der Konstantterm für alle v null und die S-Auswertung verschwindet ohnehin. Ein Ausschluss der gesamten Polynomidentität benötigt eine weitere globale Bedingung; die in Z §2.6 angedeutete Paritäts-/r_λ-Kopplung ist ein möglicher Ansatz, kein Befund. Gerade weil (F2_K) stärker als der erforderliche Dimensionsausschluss ist, sollte ein späterer Gegenbefund zu (F2_K) nicht ohne weiteres als Scheitern des Hebels interpretiert werden. Ergebnis Punkt 5: Formulierung mit algebraischem Abschluss und präziser Implikationsrichtung hinreichend und vollständig für die beabsichtigte Reduktion; offen bleibt die Aussage selbst. Keine eigene Herleitung von (F2_K).

## §6 Punkt 6 — Skript / Originalbytes

**übernommen (Quelle).** `claudecode-char2-r0-sieben-zweige.py` am festen Main-SHA wurde gelesen (Teile A–D). Teil A prüft formale Identitäten in GF(2)-Polynomringen; Teil B konstruiert lokale Wurzelwertmodelle und prüft die ersten vier Leitteile und Kombinationen; Teil C kontrolliert Interpolation im Diagonalfall, Teil D zählt die vorgegebenen lokalen Beiträge. Teil D setzt die Verbesserung aus (Z8) bereits in seiner Funktion `inter` ein; er prüft nicht den lokalen Schnittzahlsatz selbst. Auch B und C realisieren nicht die gesamte R-/V-Konfiguration, und Ψ₅ wird nicht durch Teil B abgesichert. Die Deklaration eines „nonscalar“-Modells erzwingt in `model_q` bei `scalar=False` nicht explizit die Nichtskalarität oder Invertibilität von T'; die Identitäten aus Teil A und die geprüften unteren Schranken gelten aber auch für solche Zufallswerte.

**offen.** Der direkte Download der Rohdatei in die Python-Umgebung scheiterte mit `curl: (6) Could not resolve host: raw.githubusercontent.com`; der alternative direkte Dateidownload war ebenfalls nicht verfügbar. Damit ist der Originallauf `python3 -I -B claudecode-char2-r0-sieben-zweige.py` nicht reproduziert. Ich verwende den vom Auftrag ausdrücklich zugelassenen Ersatz: Base64 der GitHub-Originalbytes am fixierten SHA, Dekodierung und SHA-256 in der GitHub-Lesenumgebung. Kein aus dem Markdown kopierter oder normalisierter Skripttext.

**hergeleitet (Prosa).** Verwendeter Code für die Hash-Berechnung (GitHub-Leseaufruf und vollständige Berechnung in derselben Umgebung; der Testvektor `abc` wird mit ausgegeben):

```javascript
const r=await tools.mcp__GitHub__fetch_file({repository_full_name:"Justus42/matmul-rank-n2m",ref:"ea277d0f24b2a01efd7cadb1ef5e811a2905028d",path:"erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-zweige.py",encoding:"base64"});
function b64(s){const a="ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/";let out=[],v=0,n=0;for(const c of s){if(c==="=")break;const x=a.indexOf(c);if(x<0)continue;v=(v<<6)|x;n+=6;if(n>=8){n-=8;out.push((v>>>n)&255)}}return out}
function sha256(bytes){
const K=[0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2];
let H=[0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19], m=bytes.slice(), len=bytes.length*8;
m.push(128);while(m.length%64!==56)m.push(0);for(let i=7;i>=0;i--)m.push(Math.floor(len/2**(8*i))%256);
const R=(x,n)=>(x>>>n)|(x<<(32-n));
for(let o=0;o<m.length;o+=64){let w=[];for(let i=0;i<16;i++){let j=o+4*i;w[i]=(m[j]<<24)|(m[j+1]<<16)|(m[j+2]<<8)|m[j+3]}for(let i=16;i<64;i++){let a=w[i-15],b=w[i-2];w[i]=(w[i-16]+(R(a,7)^R(a,18)^(a>>>3))+w[i-7]+(R(b,17)^R(b,19)^(b>>>10)))|0}let [a,b,c,d,e,f,g,h]=H;for(let i=0;i<64;i++){let t1=(h+(R(e,6)^R(e,11)^R(e,25))+((e&f)^(~e&g))+K[i]+w[i])|0,t2=((R(a,2)^R(a,13)^R(a,22))+((a&b)^(a&c)^(b&c)))|0;[a,b,c,d,e,f,g,h]=[(t1+t2)|0,a,b,c,(d+t1)|0,e,f,g]}H=H.map((x,i)=>(x+[a,b,c,d,e,f,g,h][i])|0)}return H.map(x=>(x>>>0).toString(16).padStart(8,"0")).join("")}
const bytes=b64(r.result.content);
text("test abc: "+sha256([97,98,99]));
text("encoding: "+r.result.encoding);
text("blob: "+r.result.sha);
text("bytes: "+bytes.length);
text("SHA-256: "+sha256(bytes));
```

**hergeleitet (Prosa).** Rohausgabe:

```text
test abc: ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad
encoding: base64
blob: b5b81e6e428fb635b85d1f24d116983b33bee2ce
bytes: 25344
SHA-256: 1cd572e9f5a23a243c061329a5c1b5287d543f6f92febd1d6d8443da9b065d60
```

**hergeleitet (Prosa).** Ergebnis Punkt 6: SHA-256 stimmt exakt mit Z §7 überein, Testvektor korrekt. Das Originalskript ist gelesen und bytegenau identifiziert; sein gemeldeter Exitcode, die Stichprobenausgaben und die Laufzeit wurden nicht unabhängig reproduziert. Die eigene Zählarithmetik in §4 ist tatsächlich ausgeführt und davon unabhängig.

## §7 Ergebnistabelle

| Punkt | Ergebnis |
|---|---|
| 1 — §§2.1–2.5 | **hergeleitet (Prosa): nachgerechnet.** Quintiken, Verschwindungen, Frobenius, die ersten vier Leitteile und Ersatzwahl tragen. **offen:** Ψ₅-Leitteil ohne Zusatzannahme; skalare Fallunterscheidung und Definition von V₊ präzisieren; D bleibt offen. |
| 2 — §§3.1–3.2 | **hergeleitet (Prosa): nachgerechnet.** b_L≤1; außerhalb Σ_L keine S-Punkte. Kleine Reparaturen: δ=0 separat behandeln; für die stärkere Σ_L-Bedingung ist die Ψ₂-Identität nötig. |
| 3 — §4.2 | **hergeleitet (Prosa): nachgerechnet.** Gewichtete Tangentenregel für die Mindestordnungen 2r trägt nach (39.15)–(39.18). **offen:** ursprünglicher allgemeiner Wortlaut für höhere tatsächliche Ordnungen nicht hergeleitet; Reparatur für sämtliche in den Tabellen eingesetzten Fälle angegeben. |
| 4 — §5 | **hergeleitet (Prosa): nachgerechnet.** N₂=2, q=J auf Y, Rand +1/+1 bei b_L≤1; N₂=1, jordan₂₊₁, Rand +2 durchweg mit (Z8'). Eigener Python-Lauf mit Code und Rohausgabe. Andere Zeilen nicht einzeln nachgerechnet. |
| 5 — §2.6 | **hergeleitet (Prosa): nachgerechnet (Implikation).** (F2_K) über dem algebraischen Abschluss ist hinreichend, stärker als erforderlich; nur der erweiterte schädliche Proportionalitätszweig wird ausgeschlossen. **offen:** (F2_K) selbst, kein eigener Ansatz ausgearbeitet. |
| 6 — Skript | **hergeleitet (Prosa): nachgerechnet.** SHA-256 der GitHub-Bytes stimmt. **übernommen (Quelle):** Originalskript gelesen. **offen:** Originallauf wegen fehlendem Download in Python-Umgebung nicht reproduziert. |
