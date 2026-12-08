Außerhalb der Stufen, ungeprüft, kein Status.

# S-2 — Gegenmodell zu (HH) bei generischer linker Zeile

Lesestand: `Justus42/matmul-rank-n2m`, `main`, Commit `a8bf282c6adde739b29b7a9adb5c4d531b5199a2`.

## 0. Urteil (drei Sätze)

**hergeleitet (Prosa)** — (HH) gilt im allgemeinen generischen Rahmen nicht: Unten steht ein tatsächliches rohes Brent-Modell in Charakteristik 2 mit ausschließlich Rang-zwei-Stellen, m = 9 und einem nichttrivialen gemeinsamen H-Eingabevektor für jede reguläre linke Zeile und zwei verschiedene generische Scherwerte. In diesem Modell stimmen sogar die rekonstruierten Lifts überein, aber die Ω-Karten unterscheiden sich um eine von null verschiedene konstante Funktion; damit ist die fehlende Folgerung γ = 0 aus FN und Generizität nicht zulässig. Da das Modell G₀ = 0 hat und nicht auf kleine Verfahrenslänge optimiert ist, bleiben S, die ursprüngliche Schichtskizze mit nichttrivialem G₀ und die gewünschte LP-Zeile offen.

## 1. Wo FE nicht auf H übergeht

**übernommen (Quelle)** — Notation und rohe Ausgabe (FB): FZ = `fable-zweiv.md` §1, §3; FZ2 = `fable-zweiv-2.md` §2, §4, §6, §8; GL = `chatgpt-gegenlesung-fable-zweiv.md` §3. Ich schreibe q für q_raw, Q für W_out, V_in = K^m, und verwende die unskalierten A_i, B_i. Für beliebige Eingaben ξ gelten

$$Q(A_i p\xi)=Q(B_i q\xi)=e_i\otimes\xi,\qquad Q(A_i q\xi)=Q(B_i p\xi)=0.\tag{FB}$$

Dabei ist Q konstant bezüglich Scherwert und Zeilenwahl (bei einer anderen linken Basis werden die drei Ausgabekomponenten entsprechend umgeschrieben). Für eine Zeile x sei X_x = x·A, Y_x = x·B, D_x(u) = X_x+uY_x. Alle Karten auf Ω werden koordinatenweise gelesen. Die Rechnung verwendet Charakteristik 2, sofern nicht anders angegeben.

**hergeleitet (Prosa)** — Sei η im gemeinsamen H-Eingaberaum für u,u′, und seien χ = q_uη/D_x(u), χ′ = q_{u′}η/D_x(u′) auf Ω. Direktes Ausmultiplizieren (**Charakteristik 2**) ergibt

$$D_x(u)D_x(u')\,(\chi+\chi')=(u+u')(X_x p\eta+Y_x q\eta).\tag{1}$$

Der Ausdruck rechts nach Weglassen von u+u′ ist gerade D_x(u)ψ_u(q_uη). Im ersten Schritt von FE (GL §3.2(1)) wird deshalb ψ = 0 benötigt: Er identifiziert χ und χ′ bereits **vor** Anwendung von FN. Auf H allein gibt es keine solche Identifikation. In den restlichen Schritten von FE wird ψ = 0 nicht nochmals unabhängig gebraucht; gleiche Karten liefern gleiche Lifts und dann über die zwei Scherwerte die konstanten Rohgleichungen für G₀.

**hergeleitet (Prosa)** — FN liefert für jedes Paar von Zeilen y,z die Differenzidentität

$$Q(n_{yz}\gamma)=y\otimes\Delta_z+z\otimes\Delta_y$$

in entsprechender Basisnotation (d.h. in der Basis x,y,z sind die Ausgabefaktoren die zugehörigen Standardvektoren). Hier γ = χ+χ′ auf Ω, Δ_y = S_χ y + S′_{χ′} y, Δ_x = 0. Insbesondere ergibt sich exakt das System FZ2 §6.3(K4) in der Basis x=e₀. FN ist eine Rekonstruktion aus der Karte, nicht umgekehrt eine Injektivität der Karte auf der Summe zweier verschiedener Kartenräume. ΩB gilt je Scherwert; es liefert keine Injektivität auf deren Summe. Selbst Δ_y=0 für alle y würde nur besagen, dass γ im gemeinsamen Kern der Normalenausgaben liegt. Im Gegenmodell unten tritt genau dieser stärkere Fall ein.

## 2. Ein generisches Gegenmodell zu (HH)

### 2.1 Symbolische Rohdaten

**hergeleitet (Prosa)** — Alle folgenden Konstruktionen erfolgen in **Charakteristik 2**. Sei L ein dreidimensionaler Raum mit Basis l₀,l₁,l₂ und U ein dreidimensionaler Raum mit Basis b₀,b₁,b₂. Setze V_in = L ⊗ U (also m = 9). Den linken Ausgabefaktor L identifiziere ich mit dem Raum der Zeilenkoeffizienten; sein Standardvektor ist l_i. Für v = v₀b₀+v₁b₁+v₂b₂ definiere

$$E_{ij}(v)=l_i\otimes(l_j\otimes v),\qquad S_{ij}^{(k)}=E_{ij}(b_k)+E_{ji}(b_k).$$

Insbesondere S_ii^(k)=0 (**Charakteristik 2**). Wir arbeiten zunächst mit formalen unabhängigen Variablen A₀,A₁,A₂,B₀,B₁,B₂,F₀,F₁,F₂; hier F_k sind drei Funktionsvariablen, **nicht** der Konstantenkörper der Quellen. Setze F_v = ∑v_k F_k. Die Eingabekarten sind

$$\begin{aligned}
q(l_j\otimes v)&=A_j F_v+B_jv_0,\\
p(l_j\otimes v)&=B_j F_v+B_jv_1+A_jv_2.
\end{aligned}\tag{2}$$

Definiere Q zuerst auf dem 84-dimensionalen Polynomraum P, der von allen quadratischen Monomen in den sechs A_i,B_i, jeweils multipliziert mit 1,F₀,F₁,F₂, aufgespannt wird. Die vollständige Definition ist:

| Argument | Wert von Q |
|---|---|
| A_i A_j | S_ij^(2) |
| A_i B_j | S_ij^(1) |
| B_i B_j | S_ij^(0) |
| A_i A_j F_v | v₀ S_ij^(1) |
| A_i B_j F_v | E_ji(v)+v₀ S_ij^(0) |
| B_i B_j F_v | v₁ S_ij^(0)+v₂ S_ij^(1) |

Die Tabelle ist wohldefiniert: die AA- und BB-Zeilen sind symmetrisch in i,j; bei AB gibt es genau einen A- und einen B-Index; F_v hängt linear von v ab. Es gibt keine weiteren Monomrelationen im formalen P.

### 2.2 Voller Brent-Test

**hergeleitet (Prosa)** — Für ξ=l_j⊗v ergeben (2) und die Tabelle:

$$\begin{aligned}
Q(A_iq\xi)&=v_0S_{ij}^{(1)}+v_0S_{ij}^{(1)}=0,\\
Q(B_ip\xi)&=v_1S_{ij}^{(0)}+v_2S_{ij}^{(1)}+v_1S_{ij}^{(0)}+v_2S_{ij}^{(1)}=0,\\
Q(B_iq\xi)&=E_{ij}(v)+v_0S_{ij}^{(0)}+v_0S_{ij}^{(0)}=E_{ij}(v),\\
Q(A_ip\xi)&=E_{ji}(v)+v_0S_{ij}^{(0)}+v_1S_{ij}^{(1)}+v_2S_{ij}^{(2)}=E_{ij}(v).
\end{aligned}$$

Die letzte Gleichheit benutzt ∑v_k S_ij^(k)=E_ij(v)+E_ji(v); alle doppelten Summanden verschwinden in **Charakteristik 2**. Damit gilt FB auf allen Eingaben durch Linearität. Es handelt sich nicht nur um FN-kompatible Daten: Die vier Gleichungen von FB sind vollständig erfüllt.

### 2.3 Realisierung durch endlich viele tatsächliche Summanden

**hergeleitet (Prosa)** — Um die formale Rechnung in Koordinatenmultiplikation K^r zu realisieren, nehme als Konstantenkörper k=F₂(t) mit t transzendent. Ordne die neun Variablen in der Reihenfolge A₀,A₁,A₂,B₀,B₁,B₂,F₀,F₁,F₂ an. Nummeriere sie z_a, 0≤a≤8. An Stelle s=1,…,84 setze

$$z_a(s)=t^{s3^a}.\tag{3}$$

Die 84 Monome von P haben paarweise verschiedene Exponenten M=∑d_a3^a, weil 0≤d_a≤2 und die ternäre Darstellung eindeutig ist. Ihre Auswertungsmatrix hat Einträge (t^M)^s. Sie ist eine Vandermonde-Matrix (mit je einem zusätzlichen nichtnulligen Spaltenfaktor t^M), also invertierbar über k. Damit ist ev:P→k^84 ein Isomorphismus, und Q_out := Q∘ev⁻¹ ist ein konstanter linearer Ausgabeoperator auf dem gesamten Summandenraum. Die Koordinatenprodukte der ausgewerteten Eingabekarten (2) sind genau die Auswertungen der Produkte in §2.2. FB bleibt daher exakt erhalten.

**hergeleitet (Prosa)** — Dies definiert eine bilineare Zerlegung der Matrixmultiplikation: An Stelle s stehen die sechs linken Koeffizienten A_i(s), B_i(s), die rechten Koeffizienten aus (2) mit der FB-Zuordnung und der Ausgabevektor Q_out(δ_s). Die vier FB-Identitäten auf der Eingabebasis kontrollieren sämtliche Koeffizienten des entsprechenden Tensors. Falls ein Ausgabevektor null ist, streiche diesen Summanden (Q_out auf den verbleibenden Koordinaten liefert weiterhin alle FB-Identitäten). Die Zahl r der verbleibenden Summanden ist höchstens 84; sie ist hier nicht minimiert. Alle übrigen linken und rechten Formen sind von null verschieden: die A_i sind nichtnullig, und etwa q(l_j⊗b₁)=A_j F₁ ist an jeder Stelle nichtnullig. Mindestens eine Stelle bleibt, da FB eine nichtnullige Ausgabe verlangt.

**hergeleitet (Prosa)** — Jede Stelle ist vom Roh-Rang zwei: beispielsweise A₀B₁ und A₁B₀ sind nach (3) verschiedene Potenzen von t. Die Rohformen an verschiedenen Stellen sind nicht proportional (bereits A₀/A₁=t^{s(1−3)} unterscheidet sie). Somit Ω=alle verbleibenden Stellen und Y=∅. Die Rechnung arbeitet über dem unendlichen Körper k, die beiden Scherwerte können über einer weiteren rationalen Erweiterung gewählt werden.

### 2.4 Der gemeinsame H-Eingabevektor

**hergeleitet (Prosa)** — Seien u,u′ zwei verschiedene Scherwerte, z.B. unabhängig transzendent über k. Setze in U über dem gemeinsamen Erweiterungskörper

$$v=uu' b_0+(u+u')b_1+b_2\ne0.$$

Für jede Zeile x∈L (nichtnullig) sei η=x⊗v; für jede weitere Zeile y definiere ζ_y=y⊗v. Für jeden Scherwert w gilt nach (2)

$$q_w(y\otimes v)=(X_y+wY_y)(F_v+w)+Y_y\bigl(uu'+w(u+u')+w^2\bigr).\tag{4}$$

Das letzte Polynom ist (w+u)(w+u′) (**Charakteristik 2**). Deshalb für w=u oder u′:

$$q_w(y\otimes v)=C_y(w)(F_v+w).\tag{5}$$

Insbesondere ist q_wη=D_x(w)(F_v+w). Für jede weitere Zeile y ist

$$q_w\zeta_y=\frac{C_y(w)}{D_x(w)}q_w\eta.$$

Wähle x generisch, so dass D_x(u), D_x(u′) an allen Stellen nichtnullig sind. (5) liefert die tatsächlichen H-Lifts für beide Scherwerte, also η∈q_u⁻¹(H)∩q_{u′}⁻¹(H′). Dieser Vektor ist nichtnullig, weil x und v nichtnullig sind. Die Rechnung gilt für jede solche Zeile x, nicht nur für eine ausgezeichnete oder singuläre Zeile.

**hergeleitet (Prosa)** — Die zwei Ω-Karten sind χ=F_v+u und χ′=F_v+u′. Es folgt

$$\boxed{\gamma=(u+u')\,\mathbf1_\Omega\ne0.}\tag{6}$$

Die Lifts sind sogar dieselben ζ_y=y⊗v an beiden Werten, also Δ_y=0. Aus der Tabelle Q(A_i B_j)=S_ij^(1)=S_ji^(1) folgt Q(n_ij)=0 (**Charakteristik 2**), in Übereinstimmung mit allen FN-Differenzgleichungen. Gleichung (1) lautet hier X_x pη+Y_x qη=D_x(u)D_x(u′). Auch dies folgt direkt aus (2). Somit liegt η nach FE bzw. nach den konstanten Rohgleichungen nicht in G₀. Keine Beschränkung auf einen nichtgenerischen Zeilenrahmen wurde benutzt.

### 2.5 SC/FE und Reichweite

**hergeleitet (Prosa)** — Zur Rahmenwahl: Die Nichtnullbedingungen an x sowie die üblichen SC/FE-Bedingungen lassen sich nach FZ2 §2 gemeinsam generisch wählen. Die Gegenkonstruktion ist mit dem dort verwendeten GL₂-Wechsel verträglich: Wird (A′,B′)=(aA+bB,cA+dB) mit ad+bc≠0 gewählt, so sind (q′,p′)=(a q+b p,c q+d p)/(ad+bc) die passenden Rohkarten für FB in **Charakteristik 2**. Insbesondere C′(w)=(a+cw)A+(b+dw)B und q′_w ist, bis auf einen nichtnulligen skalaren Faktor, q am selben alten projektiven Scherwert. Verschiedene generische neue Scherwerte entsprechen verschiedenen generischen alten Scherwerten. Also bleibt (5) als H-Eingabeaussage erhalten. Eine koordinatenweise Links-Skalierung der Rohformen (mit inverser Anpassung der Ausgabe) ändert die Quotienten C_y/D_x und damit H als Eingaberaum nicht; sie dient insbesondere der Normalisierung. Ein linker Basiswechsel ist bereits in (5) berücksichtigt. Folglich kann die zusätzliche Generizität von FZ2 §2 das Gegenmodell nicht entfernen.

**hergeleitet (Prosa)** — Hier ist G₀=0. Direkte Kontrolle ohne Dimensionsannahme: Für Z∈𝒵₀ und i≠k gilt auf ganz Ω die Gleichheit A_k p(Ze_i)=B_i q(Ze_k), da beide gleich A_k B_i φ_Z sind. FB gibt e_k⊗Ze_i=e_i⊗Ze_k, woraus Ze_i=Ze_k=0 folgt. Also Z=0, und G₀=𝒵₀x=0. Das Gegenmodell liefert daher strikt

$$\dim(q_u^{-1}(H)\cap q_{u'}^{-1}(H'))\ge1>\dim G_{0,x}=0.$$

**offen** — Keine Behauptung über die tatsächliche minimal mögliche r-Zahl dieses Modells, über Profile im Bereich r<5m oder über die Gültigkeit von HH unter zusätzlichen Defizitannahmen. Insbesondere ist I=T₀(x,u)∩T₀(x,u′)=0 hier trivial, da T₀⊆G₀=0. Das Modell entscheidet S nicht und verletzt nicht die Zeile 2t₀≤N₀. Auch die Ungleichung 2n−N₀≤m wurde durch das Modell nicht als falsch nachgewiesen; nur der vorgeschlagene Weg über HH ist nicht allgemein tragfähig.

## 3. Die Schichtskizze aus FZ2 §8

**übernommen (Quelle)** — §8 skizziert einen Schichtraum aus den Koeffizienten von X_x^{e−j}Y_x^j (0≤j≤e) mit t₀≥e bei N₀≥3(e+1), sofern die Rohgleichungen realisierbar sind. X_x,Y_x lese ich hier als x·A,x·B. Der Abschnitt spezifiziert weder die Y-Karten noch die zweiten Lifts oder den Ausgabeoperator; die Skizze ist daher noch kein Modell.

**hergeleitet (Prosa)** — Die bloßen Dimensionsangaben erzwingen keinen gemeinsamen Vektor in zwei T₀-Räumen. Der beabsichtigte Mechanismus wäre bei e≥2 vielmehr folgende konkrete Wahl auf Ω (gegebenenfalls mit einer gemeinsamen festen Gewichtsfunktion ρ₀):

$$\phi_Z=D_x(u)D_x(u')X_x^{e-2}\rho_0.$$ 

Diese Funktion liegt im vollständigen Koeffizientenraum der Schichten, weil das Produkt in **Charakteristik 2** gleich [X_x^e+(u+u′)X_x^{e−1}Y_x+uu′X_x^{e−2}Y_x²]ρ₀ ist. Wenn sie nichtnullig ist, wenn sie zu einem tatsächlichen Z∈𝒵₀ gehört, und wenn f_Z^u/D_x(u)∈𝒲(u) sowie f_Z^{u′}/D_x(u′)∈𝒲(u′) (hier auf Y die vollständigen f-Karten, nicht nur Ω-Restriktionen) gelten, dann ist Z∈I nichtnullig. Das würde S und nach K4 auch HH verletzen. Genau diese Bedingungen fehlen der Skizze; Teilbarkeit auf Ω allein ersetzt sie nicht.

**hergeleitet (Prosa)** — Ein Hindernis für die wörtliche Vollschicht (alle Koeffizienten von allen j in der φ-Projektion von 𝒵₀) ergibt sich für **gerades e≥2 in Charakteristik 2** schon aus (N) in FZ2 §4.2. Betrachte die Schicht X_x^{e−1}Y_x ρ₀. Der Koeffizient von x₀^{e−1}x_i ist wegen e−1 ungerade

$$A_0^{e-2}(A_0B_i+A_iB_0)\rho_0=n_{0i}\rho,\qquad\rho=A_0^{e-2}\rho_0,\quad i=1,2.$$

Eine generische Basis lässt A₀ und n₀₁ auf Ω nirgends verschwinden. Sind beide Koeffizienten tatsächliche φ-Karten von Elementen von 𝒵₀, verlangt (N) ρ=0. Also ist für nichttriviales ρ₀ eine solche Vollschicht bei geradem e mit FB nicht vereinbar. Für ungerades e verschwindet gerade der verwendete Mischterm; das Argument entscheidet diesen Fall nicht. Auch eine ausgewählte Teilschicht, die nicht sämtliche Koeffizienten als konstante φ-Karten verlangt, wird hiermit nicht ausgeschlossen. Diese Zusatzbeobachtung benutzt die Quellenform von (N), nicht eine neue Annahme über r.

**hergeleitet (Prosa)** — Allgemeiner, notwendiger und hinreichender linearer FB-Test für eine konkretisierte Schichtskizze: Fixiere die tatsächlichen Stellenwerte A_i,B_i, den Eingaberaum V_in und die beiden linearen Karten q,p:V_in→K^r. Dann existiert Q_out mit FB genau dann, wenn für alle ξ_i,η_i,ζ_i,τ_i∈V_in gilt

$$\sum_i(A_i p\xi_i+B_i q\eta_i+A_i q\zeta_i+B_i p\tau_i)=0\quad\Longrightarrow\quad\xi_i+\eta_i=0\quad(\text{für jedes }i).\tag{7}$$

Notwendigkeit folgt durch Anwenden von Q_out. Hinreichend: Definiere die Ausgabe auf dem Spann der links auftretenden Produkte durch die vorgeschriebenen Werte; (7) ist genau deren Wohldefiniertheit, und der Operator lässt sich linear auf K^r fortsetzen. Dieser Test prüft auch Relationen zwischen verschiedenen Schichten und zwischen Ω und Y, nicht nur Relationen innerhalb der Normalenausgaben. Zusätzlich müssen die H- und W-Lifts und die konstanten Z-Karten wirklich als Rohvektoren vorliegen. Für das Modell aus §2 wurde (7) durch die explizite Ausgabe bereits erfüllt; dort wird die schwächere Eigenschaft HH ohne Z-Schichten verletzt.

**offen** — Für ungerade e der ursprünglichen Schichtskizze liegt kein vollständiger Satz von q,p,Y-Daten und zweiten Lifts vor. Daher ist (7) dort nicht abschließend entscheidbar. Für S wäre weiterhin entweder eine solche tatsächlich FB-kompatible Schicht mit I≠0 oder ein Ausschluss von I≠0 unter den vollen Rohbedingungen erforderlich. Der Gegenbefund zu HH erledigt nur den stärkeren Ansatz; insbesondere kein Übergang von „HH falsch“ zu „S falsch“.

## 4. Kurze unabhängige symbolische Kontrolle

**hergeleitet (Prosa)** — Die nachstehende Python-Kontrolle wurde ausgeführt; Mengen stellen die Träger von Vektoren in der 27-dimensionalen Ausgabebasis dar, symmetrische Differenz ist Addition über F₂. Sie prüft alle 108 Basisidentitäten von FB und die Anzahl verschiedener Exponenten für die Vandermonde-Realisierung. Die Existenz des Gegenvektors und die Rahmenwahl sind symbolisch in §2.4–2.5 hergeleitet, nicht numerisch getestet.

```python
from itertools import product
E=lambda i,j,k:{(i,j,k)}
S=lambda i,j,k:E(i,j,k)^E(j,i,k)
def T(a,b):
    p,i=a; q,j=b
    return S(i,j,2 if p==q=='A' else 0 if p==q=='B' else 1)
def F(a,b,k):
    p,i=a; q,j=b
    if p==q=='A': return S(i,j,1) if k==0 else set()
    if p==q=='B': return S(i,j,0) if k==1 else S(i,j,1) if k==2 else set()
    if p=='B': i,j=j,i
    return E(j,i,k)^(S(i,j,0) if k==0 else set())
counts=[0]*4
for i,j,k in product(range(3),repeat=3):
    A=('A',i); B=('B',i); a=('A',j); b=('B',j)
    Q=lambda c:F(c,a,k)^(T(c,b) if k==0 else set())
    P=lambda c:F(c,b,k)^(T(c,b) if k==1 else set())^(T(c,a) if k==2 else set())
    for z,(got,expect) in enumerate([(Q(A),set()),(P(B),set()),(P(A),E(i,j,k)),(Q(B),E(i,j,k))]):
        assert got==expect,(i,j,k,z,got,expect)
        counts[z]+=1
print('FB checks A_i q=0, B_i p=0, A_i p=id_i, B_i q=id_i:',counts)
print('all 108 identities passed (symbolic XOR over F2)')
exps=[3**i for i in range(9)]
M=[exps[i]+exps[j]+f for i in range(6) for j in range(i,6) for f in [0,*exps[6:]]]
assert len(M)==len(set(M))==84
print('evaluation monomial exponents:',len(M),'distinct:',len(set(M)))
```

Rohausgabe (`python /tmp/check_hh.py`):

```text
FB checks A_i q=0, B_i p=0, A_i p=id_i, B_i q=id_i: [27, 27, 27, 27]
all 108 identities passed (symbolic XOR over F2)
evaluation monomial exponents: 84 distinct: 84
```

## 5. Weitergabe und Lesedisziplin

**hergeleitet (Prosa)** — Empfehlung: HH in dieser Allgemeinheit als Gegenbefund zur Gegenlesung vorlegen; besonders die explizite FB-Tabelle, die Koordinatenrealisierung und den invarianten Gegenvektor kontrollieren. Die offene Gleichheit γ=0 ist nicht durch bessere FN-Algebra im allgemeinen Rahmen erreichbar. Für die GA-Zeile bleibt ein schwächerer Ansatz (S oder eine direkt hinreichende Aussage) erforderlich; die unabhängige Zeilenfassung wurde nicht bearbeitet. Die ursprüngliche Vollschicht bei geradem e sollte wegen (N) nicht als FB-kompatibler Kandidat weitergeführt werden; ungerade e oder Teilschichten sind damit nicht entschieden.

**übernommen (Quelle)** — Gelesene Arbeitsquellen am genannten Commit (Links auf den festen Stand):

- [Auftrag S-2](https://github.com/Justus42/matmul-rank-n2m/blob/a8bf282c6adde739b29b7a9adb5c4d531b5199a2/erkundung/char2-allgemein/claude/auftrag-chatgpt-s-hh.md), vollständig; Blob `473a66439fefc1b7414997532592709d799cb305`.
- [CLAUDE.md](https://github.com/Justus42/matmul-rank-n2m/blob/a8bf282c6adde739b29b7a9adb5c4d531b5199a2/CLAUDE.md), vollständig.
- [FZ2](https://github.com/Justus42/matmul-rank-n2m/blob/a8bf282c6adde739b29b7a9adb5c4d531b5199a2/erkundung/char2-allgemein/claude/fable-zweiv-2.md), §§2,4,6,8.
- [FZ](https://github.com/Justus42/matmul-rank-n2m/blob/a8bf282c6adde739b29b7a9adb5c4d531b5199a2/erkundung/char2-allgemein/claude/fable-zweiv.md), §§1,3.
- [GL](https://github.com/Justus42/matmul-rank-n2m/blob/a8bf282c6adde739b29b7a9adb5c4d531b5199a2/erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-zweiv.md), §3.

**offen** — Keine gesperrte Datei geöffnet, keine weiteren Repoquellen herangezogen; zur Abschnittslokalisierung wurden die erlaubten Dateien als Ganzes abgerufen und daraus zunächst Überschriften/Endzeilen, dann die geforderten Abschnitte ausgegeben. Allgemeiner Projektkontext aus früheren Sitzungen war eingeblendet, wurde für die mathematische Herleitung nicht verwendet. Kein Lean-Lauf, keine Änderung des Repositorys, kein eigener Commit; Ablage der einzigen Ergebnisdatei durch Justus wie im Auftrag vorgesehen. Kein Anspruch auf Abnahme oder Statusänderung.
