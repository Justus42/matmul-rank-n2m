Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r₀ = 7`: zusammengeführte Fassung des Ausschlusses `N₂ = 3` (kollinear und nichtkollinear)

## 0. Rahmen, Quellen, Lesestand — übernommen (Quelle)

Gegenstand ist der Ausschluss von `N₂ = 3` im Restzweig `r₀ = 7` in Charakteristik 2, für `E*` vom Typ `diag₃` und `jordan₂₊₁` und für beide Lagen von `p*` zu `L₁₂` (kollinear: `p* ∈ L₁₂`; nichtkollinear: `p* ∉ L₁₂`). Diese Datei führt die Kette `antigravity-char2-r0-sieben-4.md`, `-5.md`, `-6.md` (unten A4, A5, A6) mit den Befunden der zweiten Lesung `chatgpt-33-char2-n2-drei-lesung.md` (unten C33) zu einer Fassung zusammen. Grundlagen stammen aus `antigravity-char2-r0-sieben.md`, `-2.md` und `-3.md` (A1, A2, A3).

Lesestand: A4, A5 und A6 vollständig, ihre drei Prüfskripte nur in den Teilen zu Typen und Suche. C33 liegt nicht auf `main`. Ich habe die Datei aus dem Zweig `claude/log-char2-zweitlesung` gelesen (offener Pull Request #469), Stand des Abrufs am 4.12.2026. Von A2 habe ich §§1, 3 und die Einleitung von §4 gelesen, von A3 §0 nur über die Zitate in A4 und C33. Nicht gelesen habe ich `pruefung-*.md`, `gemini-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/` und `stand.md`.

Neues Prüfskript: `claudecode-char2-r0-sieben-7-pruefung.py` (§13). Abschnittsmarken: „hergeleitet (Prosa)“ heißt, dass ich den Schritt hier selbst aufgeschrieben und nachgerechnet habe. „übernommen (Quelle)“ heißt, dass der Schritt aus der genannten Quelle stammt und von mir höchstens in der Arithmetik oder in einzelnen Teilschritten nachgerechnet wurde.

## 1. Ergebnis in Kürze — hergeleitet (Prosa)

1. Alle sechs Befunde aus C33 §11 sind eingearbeitet: (i) in §3.3 und §9, (ii) in §5 und §6, (iii) in §7.3, §9 und §11, (iv) in §9.4, (v) in §7, (vi) in §8.5, §8.6 und §11.
2. Die Buchführung ist neu gefasst (§7). Statt linearer Vergleichsfunktionale mit „Überschüssen“ und „Reserven“ zählt die Fassung jede Komponente von `G` genau einmal mit ihrer eigenen Punktschranke. Jede lokale Ordnung geht genau einmal in die Restschnittzahl ein. Damit gibt es keinen doppelten Abzug, und die Mehrfachfaktor-Frage aus C33 §8.2 stellt sich nicht mehr.
3. Das Skript zählt alle Zerlegungen von `G = gcd(M̃₁, M̃₂)` mit `d = 0,…,4` aus der erweiterten Teilerliste auf, in allen Lagen. Über die reine Arithmetik hinaus bleiben genau die Grenzfälle `d = 4`, `q₃ ∈ P₁` im Diagonalfall übrig. Sie werden durch drei benannte geometrische Regeln geschlossen (T, E1, E2; §8.4–8.6, §11.2). Die Regeln prüfen ihre Voraussetzungen im Skript selbst.
4. Unter den Eingängen aus §2 und §4 schließt jeder Teilfall der Tabelle in §15. Eine nicht schließende Stelle habe ich nicht gefunden. Offen bleibt, was in §14 aufgeführt ist: Eingänge, die ich übernommen und nicht selbst neu hergeleitet habe.
5. Abweichungen von C33 und weitere Befunde stehen gesammelt in §12. Die wichtigsten sind: (a) A4 §2.3 und C33 §6.3 geben im Zweiseitenfall mit `Z'² | Φ̂₂` die Zahl 3; richtig ist 4 über `Φ̂₂/Z'²`, oder 2 über `Φ̂₃/(X'Z'²)`. Der Ausschluss bleibt bestehen. (b) Der nichtkollineare Proportionalfall `D = Z'`, `c₁c₂ ≠ 0` erreicht bei exakter Buchung genau die zulässige Höchstzahl 8 für `q₃ ∈ P₁`. Er ist scharf, aber geschlossen. (c) Ohne die Quotientenbildung an aktiven Koordinatenseiten ergäbe die reine Ordnungsrechnung im kollinearen Diagonalfall bei `d = 4` die Zahl 11. Der Seitenquotient aus A4 ist dort also unverzichtbar und wird hier ausdrücklich als Regel geführt (§6.2).

## 2. Eingänge — übernommen (Quelle)

Übernommen aus A2 §§1–4, A3 §0 und A4 §1.1, ohne Neuherleitung:

- `W = ⊕ W_P`, `dim W = 17`, `N₂ = 3`, `|P₁| = 11`, `P₂ = {p*, q₁, q₂}`, `q₁, q₂ ∈ Z(E*)`. `W_even` hat Dimension 8, `w* = w_D` mit `E = D^{[1/2]}`, `Q* = P × E*P`, `C_w(P) = det(P, E*P, E_wP) = (E_wP)·Q*`.
- `U₀ = ⟨w*, v^{(1)}, v^{(2)}⟩` mit `v^{(2)}|_{p*} = 0`, `H₇ = U₀·P₁ = ker λ`, `r_λ = 3` (A2 Satz 8). Satz 8(3): An keinem S-Punkt verschwinden alle sechs Kubiken zu `ℓ_i(A)v^{(j)}`. Satz 9: Die Minoren `M̃₁, M̃₂` verschwinden nicht beide identisch.
- `L·R ↦ L(A)²h_R` modulo `w*` (A3 §0.2), semilinear gelesen (§3.1).
- Satz 13 (A4 §1.1): Im kollinearen Fall liegt kein Punkt von `P₁` auf `L₁₂`. Alle drei Kubiken zu `v^{(2)}` sind durch `L₁₂` teilbar, die Quotienten `Q₃, Q̃₃ ∈ I₂*` sind linear unabhängig. C33 §2.1 bestätigt die Rechnung.
- `jordan₃` scheidet aus (A4 §1.1). Bei `diag₃` gilt `|S| = 11` für `q₃ ∉ P₁` und `|S| = 10` für `q₃ ∈ P₁`. Bei `jordan₂₊₁` gilt `|S| = 11`.
- Nichtkollinear (A4 §4.1, Satz 16(1)): Auf `L₁₂` liegt höchstens ein Punkt von `S`. Für `S' := S \ L₁₂` gilt also `|S'| ≥ 10` (bzw. `≥ 9` bei `diag₃`, `q₃ ∈ P₁`).

## 3. Werkzeuge — hergeleitet (Prosa); Übernahmen sind je Unterabschnitt markiert

### 3.1 Semilinearität (33.1) — hergeleitet (Prosa)

Für `w = w_D` ist `E_w = D^{[1/2]}` (eintragsweise Quadratwurzel, über `F̄` eindeutig). In Charakteristik 2 ist die eintragsweise Quadratwurzel additiv, also `E_{aw+bv} = √a E_w + √b E_v`. Weil `C_w` linear in `E_w` ist, folgt

    C_{aw+bv} = √a C_w + √b C_v.                                   (33.1)

Die Zuordnung `w ↦ C_w` ist also Frobenius-semilinear. Kern, Unabhängigkeit und Dimensionen bleiben erhalten, aber Skalare werden beim Übergang zwischen `W` und den Kubiken quadriert bzw. radiziert. Skriptkontrolle A1: 800 Zufallsinstanzen über GF(2⁸).

### 3.2 Hilfssatz 14a (gewichtete Schnittzahl) — übernommen (A4 §1.2), nachgerechnet

Gewichte `w(X) = 1`, `w(Y) = 2` in der Karte `Z = 1`. Für teilerfremde `F, H` gilt `I₀(F, H) ≥ ⌈w(F)w(H)/2⌉`. Die Substitution `X = u`, `Y = v²` gibt eine freie Erweiterung vom Rang 2. Die gewöhnlichen Ordnungen der Bilder sind die gewichteten Ordnungen, und die Länge verdoppelt sich. Separabilität wird nicht gebraucht (C33 §2). Die Ungleichung gilt nur für teilerfremde Paare. Darum fordert diese Fassung vor jeder Anwendung die Teilerfremdheit ausdrücklich ein (§7.3).

### 3.3 Hilfssatz 14b in korrigierter Skalierung, Befund (i) — hergeleitet (Prosa)

Angenommen `c₁M̃₁ + c₂M̃₂ ≡ 0`. Im kollinearen Fall ist `M̃₁ = (C_{v₂}C_{w₃} + C_{v₃}C_{w₂})/L₁₂` und `M̃₂ = (C_{v₁}C_{w₃} + C_{v₃}C_{w₁})/L₁₂`. Die Relation lautet daher

    C_{w₃}·(c₂C_{v₁} + c₁C_{v₂}) = C_{v₃}·(c₂C_{w₁} + c₁C_{w₂}).

Nach (33.1) ist `c₂C_{v₁} + c₁C_{v₂} = C_{c₂²v₁ + c₁²v₂}`. Mit `v_i = ℓ_i(A)v^{(2)}` ist das `C_v` für `v = ℓ(A)v^{(2)}`, und ebenso `C_w` für `w = ℓ(A)v^{(1)}`, wobei

    ℓ = c₂²ℓ₁ + c₁²ℓ₂        (nicht c₂ℓ₁ + c₁ℓ₂ wie in A4 §1.2).

Es folgt `C_v Q̃₃ = Q₃ C_w`. Ist `gcd(Q₃, Q̃₃) = 1`, so ist `C_v = P Q₃` und `C_w = P Q̃₃` mit einer Linearform `P`. Der Rest folgt A4 §1.2 (C33 §2): `P ≠ 0`, `P` nicht proportional zu `L₁₂`, und die beiden Funktionale zu `P` und `L₁₂` annullieren denselben zweidimensionalen Raum `⟨h_{Q₃}, h_{Q̃₃}⟩`. Das widerspricht `r_λ = 3`. Die Korrektur ändert nur den Zähler `L` von `ℓ`. In allen Proportionalitätszweigen (§9, §10) ist daher

    L = c₂²αZ' + c₁²βX'   (diag)   bzw.   L = c₂²αZ + c₁²γY   (Jordan),

und `K = c₃P² + L·L₁₂·D²`. `L` ist genau dann zu einer Koordinatenform proportional, wenn `c₁ = 0` oder `c₂ = 0`. Die Fallunterscheidung `c₁c₂ ≠ 0` bzw. Randfälle bleibt also dieselbe. Skriptkontrolle A2: Die quadrierte Kombination stimmt in allen 800 Instanzen. Für die unquadrierte Kombination findet das Skript Gegenbeispiele.

### 3.4 Hilfssatz R (gemeinsamer Quadrikteiler) — übernommen (A4 §1.2, A3 §0.2, C33 §4.2)

Teilt eine Quadrik `Q ∈ I₂*` alle drei Kubiken `C_{ℓ_i(A)v}` (i = 1, 2, 3) zu einem `v ∈ U₀ \ ⟨w*⟩`, so enthält `H₇` die Elemente `L(A)²h_Q` für einen dreidimensionalen Raum von `L`. Dann wäre `r_λ ≤ 2`, im Widerspruch zu `r_λ = 3`. Dieses Argument wird unten „r_λ-Widerspruch“ genannt.

### 3.5 Hilfssatz 16a (Nullstelle `p*`) — übernommen (A6 §1), nachgerechnet nach C33 §3

Nichtkollinear, `P = p*`: `φ_{p*}([v]) := v·Q*(p*)^{[2]}` ist ein von null verschiedenes Funktional auf `W_{p*}`, und `φ_{p*}(w_D|_{p*}) = (Dp*^{[2]})·Q*^{[2]} = C_{w_D}(p*)²`. Es gilt `A_i|_{W_{p*}} = p*_i·id` (nicht `p*_i²`). Folgerungen:

1. `Q₃(p*) = 0` und `Q̃₃(p*) ≠ 0`.
2. `Φ̃₂^{(v)}(p*) = Φ̃₃^{(v)}(p*) = 0` für jedes `v ∈ U₀`.
3. Auf einer Koordinatenseite liegen höchstens `2 − m_p` Punkte von `S'`. Dabei ist `m_p = 1`, wenn `p*` auf der Seite liegt.
4. Teilt die Seite `Q₃` und `Q̃₃`, so liegt höchstens ein Punkt von `S'` auf ihr.

Die Identität `(Dp*^{[2]})·Q*^{[2]} = ((E p*)·Q*)²` ist der Frobenius auf `(E p*)·Q* = C`. Skriptkontrolle A3: 800 Instanzen. Die Lesart, dass `A_i` mit `p_i` und nicht mit `p_i²` wirkt, habe ich nicht selbst neu hergeleitet, sondern aus A6/C33 übernommen.

### 3.6 Ableitungslemma — hergeleitet (Prosa)

Es sei `Φ` homogen, `∂_xΦ = 0` für eine Variable `x`, und `F` ein irreduzibler Teiler von `Φ`.

(a) Ist `∂_xF ≠ 0`, so teilt `F²` das Polynom `Φ`. Begründung: Ist `Φ = F^e H` mit `F ∤ H`, so gilt `0 = eF^{e−1}(∂_xF)H + F^e∂_xH`. Bei ungeradem `e` müsste `F` den Faktor `(∂_xF)H` teilen. Das geht nicht, weil `F ∤ H` und `∂_xF` einen kleineren Grad in `x` hat und nicht null ist.

(b) Ist `∂_xF = 0`, so liegt `F` in `F̄[x², y, z]`. Ist zusätzlich die Ableitung nach einer zweiten Variable `y` null, so liegt `F` in `F̄[x², y², z]`. Bei geradem Grad ist `F` dann ein Quadrat, weil jeder Koeffizient eine Wurzel hat. Bei ungeradem Grad enthält jedes Monom `z` in ungerader Potenz, also teilt `z` das Polynom `F`. Irreduzibel bleibt nur `F = z`.

Skriptkontrolle A4: Die Ableitungsidentitäten der acht Vergleichspolynome aus §4 stimmen auf 50 Zufallsinstanzen.

### 3.7 Lineare Faktoren von Quadriken in `I₂*` — hergeleitet (Prosa)

Diagonal, `Q ∈ span{X'Y', Y'Z', X'Z'}`, `Q = L₁L₂`: Die Koeffizienten von `Z'²`, `X'²`, `Y'²` sind die Produkte der entsprechenden Koeffizienten von `L₁` und `L₂`. Sie verschwinden, also haben die Träger von `L₁` und `L₂` keine gemeinsame Variable. Daher ist ein Faktor eine Koordinatenvariable, und der andere liegt in der Spanne der beiden übrigen Variablen. Die linearen Faktoren sind genau:

- `Y'` und `Z'`, `X'` (die Koordinatenseiten);
- `aX' + bY'` mit `ab ≠ 0`: Gerade `L_{q₁}` durch `q₁`, bei `Q = Z'·L_{q₁}`;
- `aZ' + bY'` mit `ab ≠ 0`: Gerade `L_{q₂}` durch `q₂`, bei `Q = X'·L_{q₂}`;
- `aX' + bZ'` mit `ab ≠ 0`: Gerade `L_{q₃}` durch `q₃`, bei `Q = Y'·L_{q₃}`. Das ist die Familie (33.4), die in A4, A5 und A6 fehlt.

Jordan, `Q = pXY + qYZ + rX²`: Bei `q = 0` ist `Q = X(pY + rX)`. Bei `q ≠ 0`, `r = 0` ist `Q = Y(pX + qZ)`. Bei `qr ≠ 0` ist `Q` linear in `Z` mit Koeffizient `qY`, und `Y ∤ rX² + pXY`, also ist `Q` irreduzibel. Die linearen Faktoren sind daher `X`, `Y`, `L_{q₁} = pY + rX` und `L_{q₂} = Z + sX`, hier ausdrücklich mit `s = 0` (`L_{q₂} = Z`). Eine dritte Geradenfamilie gibt es im Jordanfall nicht.

Skriptkontrolle B: vollständige Aufzählung aller Geradenpaare über GF(4) und GF(8), beide Aussagen ohne Ausnahme. Das ist nur eine Kontrolle; das Argument oben gilt für jeden Körper.

## 4. Normalformen, Polynome, Ordnungen, Schwellen — übernommen (A4 §§2–4, A6 §1; Ordnungen nach C33 §2.2)

Diagonal: Koordinaten `(Z', X', Y')`, `q₁ = [1:0:0]`, `q₂ = [0:1:0]`, `q₃ = [0:0:1]`, `L₁₂ = {Y' = 0}`, `E'* = diag(0, 1, μ)`, `Q'* = ((μ+1)X'Y', μY'Z', X'Z')`, `I₂* = span{X'Y', Y'Z', X'Z'}`. Jordan: Koordinaten `(Z, X, Y)`, `E*P = (X, 0, Y)`, `Q* = (XY, XY + YZ, X²)`, `I₂* = span{XY, YZ, X²}`, `q₁ = [1:0:0]` mit gewichteter Ordnung `w₁`, `q₂ = [0:0:1]`, `L₁₂ = {X = 0}`.

| Lage | Minoren `M̃₁`, `M̃₂` (Ordnungen) | Vergleichspolynome | Ordnungen der Vergleichspolynome | Ableitung null |
|---|---|---|---|---|
| diag kollinear (Grad 5) | `(3,2,2)`, `(2,3,2)` in `(q₁,q₂,q₃)` | `Φ̂₂ = c₃Y'M₁² + αZ'Q₃²`, `Φ̂₃ = c₃Y'M₂² + βX'Q₃²` | `(1,3,2)`, `(3,1,2)` | `∂_{X'}Φ̂₂ = 0`, `∂_{Z'}Φ̂₃ = 0` |
| Jordan kollinear (Grad 5) | `(w₁,m₂) = (5,2)`, `(4,3)` | `Φ̂₂ = XM₁² + αZQ₃²`, `Φ̂₃ = XM₂² + γYQ₃²` | `(3,3)`, `(5,1)` | `∂_YΦ̂₂ = 0`, `∂_ZΦ̂₃ = 0` |
| diag nichtkollinear (Grad 5 bzw. 6) | `(3,2,2,1)`, `(2,3,2,1)` in `(q₁,q₂,q₃,p*)` | `Φ̃₂ = c₃C_{v₁}² + αZ'Y'Q₃²`, `Φ̃₃ = c₃C_{v₂}² + βX'Y'Q₃²` | `(2,4,2,2)`, `(4,2,2,2)` | `∂_{X'}Φ̃₂ = 0`, `∂_{Z'}Φ̃₃ = 0` |
| Jordan nichtkollinear (Grad 5 bzw. 6) | `(5,2,1)`, `(4,3,1)` in `(q₁,q₂,p*)` | `Φ̃₂ = C_{v₁}² + αZXQ₃²`, `Φ̃₃ = C_{v₂}² + γXYQ₃²` | `(4,4,2)`, `(6,2,2)` | `∂_YΦ̃₂ = 0`, `∂_ZΦ̃₃ = 0` |

Jeder Punkt von `S` bzw. `S'` ist Nullstelle von `M̃₁`, `M̃₂` und beiden Vergleichspolynomen. Die Ordnungen in `p*` folgen aus `v^{(2)}|_{p*} = 0`, nicht aus Hilfssatz 16a (C33 §2.2). Zusätzlich verschwindet im kollinearen Diagonalfall `Φ̃₂^{(1)} := c₃C_{w₁}² + αZ'Y'Q̃₃²` (Grad 6, `m₂ ≥ 4`) auf `S`. Das wird nur in §6.3 gebraucht.

Höchstzahl, die eine Schranke erreichen darf, damit ein Widerspruch entsteht:

| Lage | Schwelle | zulässige Höchstzahl |
|---|---|---|
| diag kollinear, `q₃ ∉ P₁` | `|S| = 11` | 10 |
| diag kollinear, `q₃ ∈ P₁` | `|S| = 10` | 9 |
| Jordan kollinear | `|S| = 11` | 10 |
| diag nichtkollinear, `q₃ ∉ P₁` | `|S'| ≥ 10` | 9 |
| diag nichtkollinear, `q₃ ∈ P₁` | `|S'| ≥ 9` | 8 |
| Jordan nichtkollinear | `|S'| ≥ 10` | 9 |

## 5. Vollständige Teilerliste, Befund (ii) — hergeleitet (Prosa)

**Satz T.** Es sei `F` ein irreduzibler Faktor von `G = gcd(M̃₁, M̃₂)`. Dann ist `F` zu beiden Vergleichspolynomen teilerfremd („allgemein“), oder `F` gehört zu genau einer der folgenden Klassen:

| Lage | Klassen der Teiler eines Vergleichspolynoms |
|---|---|
| diag kollinear | `Y'`, `Z'`, `X'`; `L_{q₂} = aZ' + bY'`; `L_{q₁} = aX' + bY'`; `L_{q₃} = aX' + bZ'` aus (33.4); irreduzibles `Q₃`; `F₂ = X'²A_{k−2}(Z',Y') + B_k(Z',Y')` mit `A ≠ 0`; `F₃ = Z'²A_{k−2}(X',Y') + B_k(X',Y')` mit `A ≠ 0` |
| diag nichtkollinear | dieselben Klassen; `L_{q₃}` aus (33.4) geht dann durch `p*` |
| Jordan kollinear und nichtkollinear | `X`, `Y`; `L_{q₁} = aY + bX`; `L_{q₂} = Z + sX`, auch `s = 0`; irreduzibles `Q₃`; Typ A `= Y²A_{k−2}(Z,X) + B_k(Z,X)` mit `A ≠ 0`; Typ B `= Z²A_{k−2}(X,Y) + B_k(X,Y)` mit `A ≠ 0` |

Zusatz: `F₂` und Typ A teilen nur das erste Vergleichspolynom, `F₃` und Typ B nur das zweite. Eine Gerade aus (33.4) teilt höchstens eines der beiden.

*Vollständigkeitsargument (diag kollinear; die drei anderen Lagen gehen wörtlich gleich).* Es teile `F` das Polynom `Φ̂₂` (`∂_{X'}Φ̂₂ = 0`).

- Fall `∂_{X'}F ≠ 0`. Nach §3.6(a) ist `F² | Φ̂₂`. Wegen `∂_{Y'}Φ̂₂ = c₃M₁²` und `∂_{Z'}Φ̂₂ = αQ₃²` (Skript A4) teilt `F` dann `M₁` und `Q₃`. Also ist `F` ein Faktor von `Q₃`, in dem `X'` vorkommt. Nach §3.7 ist `F` dann `X'`, `L_{q₁}`, `L_{q₃}` oder das irreduzible `Q₃`.
- Fall `∂_{X'}F = 0`. Dann liegt `F` in `F̄[Z', Y', X'²]`. Wegen `m₂(Φ̂₂) ≥ 3` ist `deg_{X'}Φ̂₂ ≤ 2`, also `F = X'²A + B` mit `A, B ∈ F̄[Z', Y']`. Für `A = 0` ist `F` eine irreduzible binäre Form, also eine Gerade durch `q₂`: `Y'`, `Z'` oder `L_{q₂}`. Für `A ≠ 0` gehört `F` zur Klasse `F₂`.

  Ist dabei `∂_{Z'}F = 0`, so ist nach §3.6(b) `F = Y'`. Das widerspricht `A ≠ 0`. Also ist `∂_{Z'}F ≠ 0`. Teilte `F` auch `Φ̂₃` (`∂_{Z'}Φ̂₃ = 0`), so teilte `F` nach §3.6(a) und `∂_{X'}Φ̂₃ = βQ₃²` das Polynom `Q₃`. In `Q₃` fehlt aber das Monom `X'²`. Also teilt `F₂` das Polynom `Φ̂₃` nicht.

Für `Φ̂₃` gilt dasselbe mit vertauschten Rollen von `Z'` und `X'`. So erhält man `Y'`, `Z'`, `X'`, `L_{q₁}`, `L_{q₂}`, `L_{q₃}`, `Q₃` und `F₃`.

Eine Gerade aus (33.4) teilt nicht beide Vergleichspolynome. Sonst teilte sie `M₁`, `M₂` und `Q₃`, und `Q₃ = Y'L_{q₃}` wäre gemeinsamer Teiler aller drei Kubiken: r_λ-Widerspruch. Im nichtkollinearen Fall sind `F | C_{v₁}` und `F | C_{v₂}`. Die Quotienten sind Quadriken mit Doppelpunkt in `q₂` bzw. `q₁` und einfacher Nullstelle im jeweils anderen Punkt. Sie enthalten daher `Y'`: Auf `Y'` hätten sie sonst die Schnittzahl `2 + 1 > 2`. Auch dann teilt `Q₃` alle drei Kubiken (C33 §4.2, nachgerechnet).

Jordan: `Φ̂₂` hat `∂_Y = 0`, `∂_X = M₁²`, `∂_Z = αQ₃²`. `Φ̂₃` hat `∂_Z = 0`, `∂_X = M₂²`, `∂_Y = γQ₃²`. Die Grade in der Variable mit verschwindender Ableitung sind höchstens 2: `m₂(Φ̂₂) ≥ 3` gibt `deg_Y ≤ 2`. `w₁(Φ̂₃) ≥ 5` gibt gewöhnliche Vielfachheit `≥ 3` in `q₁`, also `deg_Z ≤ 2`. Typ A hat `m₂ = k − 2`. Typ B hat gewöhnliche Vielfachheit `k − 2` in `q₁` und `k − 2 ≤ w₁ ≤ 2(k − 2)`. Die Gerade `Z` (`s = 0`) entsteht im Fall `A = 0` als binäre Form in `Z, X`. Sie muss deshalb ausdrücklich in der Liste stehen (C33 §6.1). Nichtkollinear gilt dasselbe mit `Φ̃`: `∂_{Z'}Φ̃₂ = αY'Q₃²`, `∂_{Y'}Φ̃₂ = αZ'Q₃²` usw. In der Variable mit verschwindender Ableitung haben die `Φ̃` den Grad `≤ 2`, wegen `m₂(Φ̃₂) ≥ 4` bzw. `m₁(Φ̃₃) ≥ 4` bei Grad 6.

Polynomkontrolle A5: Die Konfiguration `Q₃ = M₁ = Y'(X' + Z')` ergibt `Φ̂₂ = (c₃Y' + αZ')Q₃²`. Also teilt `X' + Z'` das Polynom `Φ̂₂`, und die Familie (33.4) lässt sich nicht polynomial ausschließen. Das ist ein Beispiel auf Polynomebene, keine Faser- oder Tensorkonfiguration (wie C33 §4.2).

## 6. Punktschranken je Klasse — hergeleitet (Prosa); Übernahmen sind je Unterabschnitt markiert

Bezeichnung: `on(F)` ist die Zahl der Punkte von `S` bzw. `S'` auf `F`. Die Schranken gelten jeweils für eine einzelne Komponente.

### 6.1 `L₁₂` — übernommen (Satz 13, Definition von `S'`)

`on(Y') = 0` bzw. `on(X) = 0`.

### 6.2 Koordinatenseiten und Seitenquotient — hergeleitet (Prosa) mit Übernahme der binären Quadrik (A4 §2.2(1), A6 §1, C33 §3)

Schranken: `on(Z')`, `on(X') ≤ 2` (kollinear), `≤ 2 − m_p` (nichtkollinear). Jordan: `on(Y) ≤ 2` bzw. `≤ 2 − m_p`.

Seitenquotient: Die Seite `Z'` trifft `Φ̂₂` in `q₂` und `q₃` mit Schnittzahl `≥ 3 + 2 = 5 = deg Φ̂₂`. Liegt ein Punkt von `S` auf `Z'`, so teilt `Z'` also `Φ̂₂`. Ebenso gilt:

- `X' | Φ̂₃` (Schnittzahl `3 + 2`);
- nichtkollinear `Z' | Φ̃₂` (`4 + 2 = 6`) und `X' | Φ̃₃`;
- Jordan `Y | Φ̂₃`, weil `I(q₁; Y, Φ̂₃) ≥ ⌈2·5/2⌉ = 5`;
- Jordan nichtkollinear `Y | Φ̃₃`, weil `2·6/2 = 6`.

Eine Seite heißt aktiv, wenn sie Punkte von `S` trägt. Für alle anderen Komponenten darf man dann das Quotientenpolynom vom Grad `D − 1` verwenden, mit um die Seitenordnungen verminderten Ordnungen. Eine inaktive Seite trägt keinen Punkt. Das Skript nimmt über beide Möglichkeiten je Seite das Maximum.

### 6.3 Geraden durch `q₂` bzw. `q₁` (diag), `L_{q₂}` einschließlich `s = 0` (Jordan) — übernommen (A4 §2.2(2), A6 §§3.1–3.2), mit den Korrekturen aus C33 §§6.1, 8.1

Schranken: `on(L) ≤ 2` (kollinear), `on(L) ≤ 2 − m_p(L)` (nichtkollinear). Begründung:

- Teilt `L` nicht `Φ̂₂` bzw. `Φ̃₂^{(1)}`, so folgt `5 − 3 = 2` bzw. `6 − 4 = 2`, nichtkollinear `6 − 4 − m_p`.
- Andernfalls betrachtet man die Einschränkungen der Quadriken auf `L` in der Karte `Y' = 1`, Jordan `X = 1`. Die Unterscheidung lautet „nicht proportional“ gegen „proportional“, nicht „teilerfremd“ gegen „proportional“. Zwei konstante, von null verschiedene Einschränkungen gehören in den proportionalen Zweig.

Im proportionalen Zweig ergibt sich eine Gesamtschranke für ganz `S` (A4: `4 + 2 + 4 = 10`; nichtkollinear nach A6 §3 und C33 §8.1 `3+2+4`, `4+2+3`, `4+1+4`, also `9`). Für `q₃ ∈ P₁` ergibt sie `2 + 2 + 4 = 8` oder einen r_λ-Widerspruch. Alle Werte liegen unter der zulässigen Höchstzahl (§15, Skript Teil D). Im Jordanfall wird die Karte `X = 1` verwendet, sodass `s = 0` eingeschlossen ist (C33 §6.1). Ich habe diese Restriktionsrechnungen nicht neu geführt, nur ihre Arithmetik und den Aufbau der Fallunterscheidung.

### 6.4 Geraden durch `q₃`, Familie (33.4) — hergeleitet (Prosa)

Kollinear: Eine Gerade `L` durch `q₃`, nicht `Z'` oder `X'`, geht weder durch `q₁` noch durch `q₂` und teilt höchstens ein Vergleichspolynom (§5). Über das andere ergibt sich `on(L) ≤ 5 − 2 = 3`.

Nichtkollinear: Ist `L` nicht der (33.4)-Faktor von `Q₃`, so teilt `L` keines der beiden Vergleichspolynome (§5: `∂_{X'}L ≠ 0 ≠ ∂_{Z'}L` und `L ∤ Q₃`). Dann gilt `on(L) ≤ 6 − 2 − 2m_p(L)`. Ist `L` der (33.4)-Faktor, so liegt `p*` auf `L` (`Q₃(p*) = 0`, `Y'(p*) ≠ 0`), und es gilt `on(L) ≤ 6 − 2 − 2 = 2`. Das stimmt mit C33 §4.2 überein.

### 6.5 Jordan `L_{q₁} = aY + bX`, `ab ≠ 0` — hergeleitet (Prosa)

`L_{q₁}` teilt höchstens ein Vergleichspolynom: Teilt es `Φ̂₂` (`∂_Y ≠ 0`), so teilt es `Q₃` und `M₁`. Teilte es auch `Φ̂₃`, so teilte es `M₂`, und `Q₃ = X·L_{q₁}` teilte alle drei Kubiken.

- Kollinear: `5 − ⌈3/2⌉ = 3` über `Φ̂₂`, bzw. `5 − ⌈5/2⌉ = 2` über `Φ̂₃`. Also `on ≤ 3`.
- Nichtkollinear: `6 − 2 − 2m_p = 4 − 2m_p`, bzw. `3 − 2m_p`. Also `on ≤ 4 − 2m_p`.

Der falsche Satz aus A4, `L_{q₁}` könne `Q₃` nicht teilen, ist damit ersetzt (A5 §2.1).

### 6.6 Irreduzibles `Q₃` — übernommen (A4 §2.2, A6 §3.3, C33 §§6.1, 8.1), nachgerechnet

Auf `Q₃ = 0` verschwinden an jedem Punkt von `S` auch `C_{v₁}` und `C_{v₂}`, wegen der Faserrelation und `ℓ₃ ≠ 0` außerhalb `L₁₂`. `Q₃` teilt nicht beide, sonst r_λ-Widerspruch. Schranken:

- diag kollinear: `4 − 2 = 2` über `M₁` oder `M₂`;
- diag nichtkollinear: `6 − (2 + 1 + 1) = 2` über `C_{v₁}` oder `C_{v₂}`;
- Jordan kollinear: `w₁(Q₃) = 2`, `m₂ = 1`, also `4 − 2 = 2`;
- Jordan nichtkollinear: `6 − 4 = 2` über `C_{v₂}`, bzw. `6 − 5` über `C_{v₁}`.

Also gilt stets `on(Q₃) ≤ 2`.

### 6.7 Klassen `F₂`, `F₃`, Typ A, Typ B — hergeleitet (Prosa)

Nach §5 teilen sie nur ein Vergleichspolynom. Bézout mit dem anderen gibt die Schranke:

- `on(F₂) ≤ 5k − 3m₁ − (k − 2) − 2m₃` (kollinear) bzw. `6k − 4m₁ − 2(k − 2) − 2m₃ − 2m_p`;
- `on(A) ≤ 5k − ⌈5w₁/2⌉ − (k − 2)` bzw. `6k − 3w₁ − 2(k − 2) − 2m_p`;
- `on(B) ≤ 5k − ⌈3w₁/2⌉ − 3m₂` bzw. `6k − 2w₁ − 4m₂ − 2m_p`;
- `F₃` symmetrisch zu `F₂`.

Das Skript läuft alle Ordnungen durch, die mit Irreduzibilität verträglich sind: Schnitt mit jeder Seite und jeder Verbindungsgeraden höchstens `k`, Geschlechtsschranke `Σ m(m − 1)/2 ≤ (k − 1)(k − 2)/2`, Bézout-Wert `≥ 0`.

### 6.8 Allgemeine Komponenten — hergeleitet (Prosa)

Sie sind zu beiden Vergleichspolynomen teilerfremd. Für ihr Produkt `G_a` vom Grad `e` gilt

    on(G_a) ≤ Σ_F min(B₂(F), B₃(F)) ≤ min(B₂(G_a), B₃(G_a)),

mit `B_j(F) = D·deg F − Σ_q I_q`. Das ist stärker als das Mittel aus A4, A6 und C33 und ebenfalls gültig. Gewichtete Abzüge gehen ohne Aufrundung ein, aufgerundet wird erst am Ende.

## 7. Einheitliche Buchführung, Befund (v) — hergeleitet (Prosa)

### 7.1 Die Zählformel — hergeleitet (Prosa)

Es sei `G = gcd(M̃₁, M̃₂)` mit `d = deg G ≤ 4`, und `A = M̃₁/G`, `B = M̃₂/G`. `A` und `B` sind nach Konstruktion teilerfremd. Punkte von `S` außerhalb von `G` sind gemeinsame Nullstellen von `A` und `B`, die keine Basispunkte sind. Mit `m_q = m_q(G)` ist die Ordnung von `A` in `q` mindestens `(a_q − m_q)₊`, die von `B` mindestens `(b_q − m_q)₊`. Dabei sind `a_q`, `b_q` die Ordnungen der Minoren aus §4. Daraus folgt

    off_G ≤ (5 − d)² − Σ_q I_q,   I_q ≥ (a_q − m_q)₊(b_q − m_q)₊   (in q₁ bei Jordan ⌈·/2⌉).

Die Punkte auf `G` werden je verschiedener irreduzibler Komponente einmal gezählt:

    |S| ≤ off_G + Σ_{F verschieden} on(F).                                   (7.1)

Jede lokale Ordnung geht genau einmal ein, nämlich mit der Summe der Ordnungen aller Komponenten samt Vielfachheit in `I_q`. Jede Punktmenge wird genau einmal gezählt, wiederholte Faktoren also einmal. Damit wird keine Reserve zweimal verwendet. Auch die `p*`-Reserve geht nur einmal ein, über den Term `(1 − m_p(G))₊²` in `off_G`. Die Nullstelle `p*` auf einer Seite geht nur einmal ein, über `on ≤ 2 − m_p`.

### 7.2 Verhältnis zu C33 §8.2 — hergeleitet (Prosa)

C33 zählt mit linearen Funktionalen und benötigt deshalb die Abschätzung, dass eine `r`-fache Seite durch `p*` einen Überschuss `1 + r` hat, der von der Reserve `2r − 1` auf `2 − r` gedrückt wird. Diese Abschätzung ist richtig. In (7.1) wird sie nicht gebraucht: Die Seite trägt höchstens `2 − m_p` Punkte, unabhängig von `r`, und `r` erhöht nur `m_p(G)` in `off_G`. Wer die Funktionale verwendet, darf die Reserve `2m_p(G) − 1` nur einmal ansetzen. Das ist genau die Bedingung, die C33 §8.3 am Ende als „einheitlich, nicht doppelt“ verlangt. (7.1) erfüllt sie per Konstruktion.

### 7.3 Teilerfremdheit vor jedem Bézout, Befund (iii) — hergeleitet (Prosa)

In dieser Fassung wird Bézout nur auf drei Arten von Paaren angewendet:

1. auf `(A, B)`, teilerfremd nach Konstruktion;
2. auf `(F, Φ)`, wobei `F ∤ Φ` aus der Klasse von `F` folgt (§5, §6) oder `F` allgemein ist;
3. auf ausdrücklich genannte Paare in §9, §10 und §11 mit jeweils angegebenem Teilerfremdheitsgrund.

Ist ein Paar nicht teilerfremd, so wird zuerst ein GCD abgezogen. Die Restkurven werden dann einzeln nach ihrer Klasse gezählt. So entsteht die Aufzählung in §8 und §11, und so werden die Quotientenkurven in §8.5, §8.6 und §11.2 behandelt, Befund (vi).

### 7.4 Zulässige Filter im Skript — hergeleitet (Prosa)

Das Skript verwirft nur Konfigurationen, die eine der folgenden notwendigen Bedingungen verletzen:

- `off_G ≥ 0`;
- Restordnung `≤` Restgrad (bei Jordan in `q₁`: `≤ 2·`Restgrad);
- für Restgrad 1: Es gibt eine Gerade mit den verlangten Restordnungen;
- Schnitt einer Komponente mit Seiten und Verbindungsgeraden höchstens ihr Grad;
- Geschlechtsschranke für `F₂` und `F₃`;
- Bézout-Wert `≥ 0` für teilerfremde Paare.

Familien (`L_{q₁}`, `L_{q₂}`, `L_{q₃}`, `F₂`, …) werden bei Wiederholung vorsichtshalber mehrfach mit Punkten gezählt. Nur die eindeutig bestimmten Kurven werden bei Wiederholung einmal gezählt: Seiten, `Q₃`, die Verbindungsgerade `q_i p*`.

## 8. Kollinearer Fall, nicht proportional (Sätze 14 und 15) — hergeleitet (Prosa); Übernahmen sind je Unterabschnitt markiert

### 8.1 Rahmen — hergeleitet (Prosa)

Nach Satz 9 und §9 ist `d = deg G ≤ 4`. Das Skript (Teil C) bildet alle Multimengen aus den Klassen von §5 vom Grad `≤ 4`. Es ergänzt jeweils einen allgemeinen Block mit allen Ordnungen, prüft die Filter aus §7.4 und berechnet (7.1), mit Seitenaktivität nach §6.2.

### 8.2 Ergebnis diag — hergeleitet (Prosa), Skript

Höchste Schranken für `d = 0..4`: `[9, 9, 9, 8, 10]`.

- `q₃ ∉ P₁` (zulässig 10): Jeder Fall schließt arithmetisch.
- `q₃ ∈ P₁` (zulässig 9): Genau die folgenden Konfigurationen mit `d = 4` erreichen 10:
  1. `G` ohne aktive Seite mit `m(G) = (2,2,1)`, nämlich `G` allgemein, `G = F₂` (`k = 4`) oder `G = F₃` (`k = 4`). Regel T, §8.4.
  2. Eine aktive Seite, `m₃(G) = 1`: `Z'·G'` mit `G'` allgemein oder `F₂` (`k = 3`) und symmetrisch `X'·G'`. Regel E1, §8.5.
  3. Zwei aktive Seiten: `Z'X'·G''` mit `G''` allgemein. Regel E2, §8.6.

  Nach den Regeln gilt überall `≤ 9`.

Die neue Gerade (33.4) erreicht in keinem `d` die Schwelle, weil `on = 3` dem Bézout-Wert entspricht.

### 8.3 Ergebnis Jordan — hergeleitet (Prosa), Skript

Höchste Schranken für `d = 0..4`: `[9, 9, 8, 8, 10]`, zulässig 10. Jeder Fall schließt arithmetisch, auch die Typen A und B, `L_{q₂} = Z` und `L_{q₁}` als Teiler von `Q₃`. Bei `d = 4` mit aktivem `Y` ersetzt der Quotient `Φ̂₃/Y` (Grad 4, `w₁ ≥ 3`, `m₂ ≥ 1`) das Funktional `(9/2)deg − (3/2)w₁ − 2m₂` aus A4 §3.2.

### 8.4 Regel T (Tangente in `q₃`) — übernommen (A4 §2.3, A5 §1.2), Voraussetzungen hergeleitet

Voraussetzungen: `q₃ ∈ P₁`, `d = 4`, keine aktive Seite, `m(G) = (2,2,1)`.

Die Resteinträge erzwingen `A = X'` und `B = Z'`. `A` muss `q₁` und `q₃` enthalten, `B` muss `q₂` und `q₃` enthalten. Also gilt `M̃₁ = X'G` und `M̃₂ = Z'G`, und `G` ist glatt in `q₃`.

Da `q₃` eine eindimensionale Faser ist, haben alle Kubiken zu den Richtungen 1 und 2 in `q₃` (Karte `Y' = 1`) lineare Terme, die proportional zu derselben Linearform `L_ν = (μ+1)√ν₁X' + μ√ν₀Z'` sind. Daraus folgt:

- Die führenden Quadriken von `M̃₁` und `M̃₂` sind durch `L_ν` teilbar.
- Wegen `gcd(X', Z') = 1` ist der lineare Term von `G` in `q₃` proportional zu `L_ν`.
- `Φ̂₂` hat in `q₃` den Tangentialkegel `L_ν²` oder Ordnung `≥ 3`, denn `αZ'Q₃²` hat Ordnung 3. Ebenso `Φ̂₃`.

Für die Komponente von `G` durch `q₃` ist die lokale Schnittzahl mit dem Vergleichspolynom daher `≥ 3` statt `2`. Diese Komponente muss zu dem verwendeten Vergleichspolynom teilerfremd sein: allgemein (beide), `F₂` (über `Φ̂₃`) oder `F₃` (über `Φ̂₂`). Das prüft das Skript. Ergebnis `≤ 9`.

### 8.5 Regel E1 (eine aktive Seite, Entartung) und Befund (vi) — übernommen (A4 §2.3, A5 §1.2), Rechnung hergeleitet

Voraussetzungen für `Z'`: `q₃ ∈ P₁`, `d = 4`, `Z'` als einzige Seite aktiv, `m₃(G) = 1`, `m₂(G) = 2`. Dann muss `B` durch `q₂` und `q₃` gehen, also `B = Z'` und `M̃₂ = Z'²G'` mit `G'(q₃) ≠ 0`. Die führende Quadrik `G'(q₃)Z'²` ist durch `L_ν` teilbar, also `L_ν ∥ Z'` und `ν₁ = 0`. Aus `v₂|_{q₃} = 0` folgt `e'₀₂(v₂) = 0`.

Auf `Z' = 0` gilt `C_w = (μ+1)X'Y'(e'₀₁X' + e'₀₂Y')`. Die Gleichung `c₃Y'C_{v₂}² = βX'C_{v₃}²` wird dort zu

    X'·(c₃e'₀₁(v₂)²X' + βe'₀₂(v₃)²Y') = 0.

Daraus folgen zwei Möglichkeiten:

- (i) Der lineare Faktor ist nicht null. Dann liegt höchstens ein Punkt auf `Z'`, nichtkollinear mit `p*` auf `Z'` keiner (§11.2).
- (ii) Beide Koeffizienten sind null. Dann verschwinden `C_{v₂}` und `C_{v₃} = Y'Q₃` auf `Z'`, also `Z' | M₂` und `Z' | Q₃`. Mit `Z' | M₁` (aus `Z' | Φ̂₂`, weil die Seite aktiv ist) folgt `Z'² | Φ̂₂` und `Z'² | Φ̂₃`.

In (ii) werden die Komponenten von `G'` einzeln gezählt, Befund (vi):

- allgemeine Komponenten gegen `Φ̂₂/Z'²` (Grad 3, Ordnungen `(1,1,0)`) und `Φ̂₃/Z'²` (Grad 3, Ordnungen `≥ (3,0,0)`);
- `F₂` gegen `Φ̂₃/Z'²`. `F₂` teilt `Φ̂₃` nicht, also auch nicht den Quotienten;
- lineare Faktoren (`Y'`, `L_{q₁}`, `L_{q₂}`) und `Q₃` mit ihren eigenen Schranken aus §6. Teilerfremdheit mit dem Quotienten wird für sie nicht vorausgesetzt.

Das Skript nimmt das Maximum über (i) und (ii). Ergebnis `≤ 9`. Symmetrisch für `X'` mit `m₁(G) = 2`.

### 8.6 Regel E2 (zwei aktive Seiten) — übernommen (A4 §2.3), Rechnung hergeleitet, mit Abweichung

Voraussetzungen: `q₃ ∈ P₁`, `d = 4`, `Z'` und `X'` aktiv. Aus `Z' | Φ̂₂` folgt `Z' | M₁ = Z'L₁ + s₁Y'L_ν`. Aus `X' | Φ̂₃` folgt `X' | M₂ = X'L₂ + s₂Y'L_ν`. Da `L_ν` nicht zugleich zu `Z'` und `X'` proportional ist, gilt `s₁ = 0` oder `s₂ = 0`. Bei `s₂ = 0` gilt `e'₀₂(v₂) = 0`, und auf `Z'` greift die Entartung aus §8.5. Bei `s₁ = 0` greift sie symmetrisch auf `X'`.

Das Skript nimmt das Maximum über beide Seiten und beide Möglichkeiten (i) und (ii). Ergebnis `≤ 9`.

Abweichung: A4 §2.3 nennt in (ii) für `G''` die Zahl `≤ 3`, C33 §6.3 „`6 − 1 − 2 = 3`“. Über `Φ̂₂/Z'²` mit den Ordnungen `(1,1,0)` erhält man für einen Kegelschnitt mit `m₁, m₂ ≥ 1` nur `6 − 1 − 1 = 4`. Über `Φ̂₃/(X'Z'²)` (Grad 2, Ordnung `≥ 2` in `q₁`) erhält man `4 − 2 = 2`. Die Summe bleibt `≤ 1 + 2 + 2 + 4 = 9`. Der Ausschluss hält also, nur die Zwischenzahl war ungenau.

## 9. Kollinearer Proportionalitätszweig `c₁M̃₁ + c₂M̃₂ ≡ 0`, Befunde (i), (iii), (iv) — hergeleitet (Prosa); Übernahmen sind je Unterabschnitt markiert

### 9.1 Gemeinsamer Anfang — hergeleitet (Prosa)

Mit `ℓ` aus §3.3 gilt `C_vQ̃₃ = Q₃C_w`. Es sei `D = gcd(Q₃, Q̃₃)`, `Q₃ = DL₃`, `Q̃₃ = DL̃₃`. Dann ist `C_v = L₃P` und `C_w = L̃₃P` mit einer Quadrik `P`. `D` ist eine Koordinatengerade (diag: `Y'`, `Z'`, `X'`; Jordan: `X`, `Y`). Eine Gerade, die nicht zu einer Koordinatenachse parallel ist, teilt in `I₂*` nur einen eindimensionalen Teilraum (§3.7). `L₃` und `L̃₃` verschwinden gemeinsam nur in einem Eigenpunkt.

Aus der Faserrelation folgt an jedem Punkt von `S`, nach Division durch `L₁₂·L₃²` bzw. `L₁₂·L̃₃²`:

    K := c₃P² + L·L₁₂·D² = 0,   L wie in §3.3.

`K ≢ 0`, denn `L` und `L₁₂` sind unabhängig, und `L·L₁₂` ist kein Quadrat. `D²` wird dabei nicht gekürzt. Also liegt jeder Punkt von `S` auf `K = 0`, auch die Punkte auf `D`.

### 9.2 diag, `D = Y'` — übernommen (A4 §2.1, A5 §1.3, C33 §5.1), nachgerechnet

Es gilt `P = Y'L_P` und `K = Y'²·K₂` mit `K₂ = c₃L_P² + LY'`.

- `K₂` irreduzibel: Eine der Ableitungen `∂_{X'}K₂`, `∂_{Z'}K₂` ist nicht null. Bézout mit der passenden quartischen Kurve `Φ̂_i/Y'` gibt `≤ 2·4 = 8`.
- `K₂` reduzibel: Jede Gerade außer `Y'` teilt nicht beide Vergleichspolynome, sonst r_λ-Widerspruch über `Y'L₃`. Ergebnis `≤ 4 + 4 = 8`.

Zulässig ist 9 bzw. 10.

### 9.3 diag, `D = Z'` (symmetrisch `X'`), Befund (iii) — hergeleitet (Prosa) nach C33 §5.2, mit eigener Nachrechnung

`Q₃ = Z'L₃` mit `L₃ ∈ span{X', Y'}`. Nach Satz 9 ist einer der Minoren nicht null. `N := M̃_i/Z'` hat Grad 4 und Ordnungen `(3,1,1)` oder `(2,2,1)`.

**(a) `P = Y'L_P`, `L_P ∈ span{Z', X'}`.** Dann ist `K = Y'·K₃` mit `K₃ = c₃Y'L_P² + LZ'²` und `m₂(K₃) ≥ 1`, `m₃(K₃) ≥ 2`. Auf `Z' = 0` ist `K₃ = c₃Y'L_P²`. Ist `K₃` irreduzibel, so liegt `L_P` nicht in `F̄·Z'`, und `K₃` hat auf `Z'` außerhalb von `q₃` keinen Punkt. Das ergänze ich: Die Punkte auf `D` sind im irreduziblen Fall also nicht zusätzlich zu zählen.

- `K₃` irreduzibel, `K₃ ∤ N`: Bézout `12 − 1 − 2 = 9`.
- `K₃` irreduzibel, `K₃ | N`, Lücke (iii) von A4: Ein Doppelpunkt in `q₃` erzwingt `m₁(K₃)`, `m₂(K₃) ≤ 1`. Bei `N` mit `(3,1,1)` wäre `m₁(N) = 3 > 1 + 1`, das ist ausgeschlossen. Bei `(2,2,1)` muss der lineare Kofaktor `Y'` sein und `m₁(K₃) = 1`. `K₃(q₁) = c₂²α = 0` gibt `c₂ = 0`, also `L ∥ X'` und `∂_{X'}K₃ ≠ 0`. Wegen `∂_{X'}Φ̂₂ = 0` müsste `K₃²` das Polynom `Φ̂₂` teilen (§3.6), was am Grad scheitert (`6 > 5`). Bézout mit `Φ̂₂`:

      |S| ≤ 15 − (1·1 + 1·3 + 2·2) = 7.                              (33.5)

- `K₃` reduzibel: `K₃` ist linear in `Y'`. Reduzibilität verlangt `Z' | L_P` oder `L_P | L`.
  - `L = aL_P`, `Z' ∤ L_P`: `K₃ = L_P·(c₃Y'L_P + aZ'²)`. Der Kegelschnitt ist glatt, geht durch `q₂` und `q₃` und hat `∂_{X'} ≠ 0`. Er teilt `Φ̂₂` nicht, sonst teilte er `Q₃ = Z'L₃`. Er trägt also `≤ 10 − 3 − 2 = 5`. `L_P` trägt `≤ 3` (§6.4), oder `≤ 2`, falls `L_P = X'`. Ergebnis `≤ 8`.
  - `Z' | L_P`: `K₃ = Z'²(c₃a²Y' + L)`. `Z'` trägt `≤ 2`, die zweite Gerade `≤ 5`. Teilt sie beide Vergleichspolynome, so ist sie nach §5 Teiler von `Q₃`, also `X'` oder `L_{q₁}`, mit `≤ 2`. Ergebnis `≤ 7`.

**(b) `Y' | L₃`, also `Q₃ = Y'Z'`.** Die gemeinsamen Faktoren der Quartiken `Φ̂₂/Y'` und `Φ̂₃/Y'` sind `Y'^a Z'^b` mit `a ∈ {0, 1}`, `b ∈ {0, 2}` (C33 §5.2). Schranken `8`, `5`, `4`, `3`. Die Arithmetik steht im Skript, Teil D.

### 9.4 Jordan, `D = X` oder `D = Y`, Befunde (iii) und (iv) — hergeleitet (Prosa) nach C33 §5.3, mit eigener Nachrechnung

`D = X`, `X | P`: `K₂ = L_P² + LX`. Nach §3.6 hat jede irreduzible Komponente eine Ableitung ungleich null und damit eine nicht teilbare quartische Gegenkurve. Ergebnis `≤ 8`.

`D = X` mit `Q₃ = X²` bzw. `D = Y` mit `Q₃ = XY`, bei Teilerfremdheit: `12 − 4 = 8` bzw. `12 − 2 = 10`. Für einen gemeinsamen Geradenanteil vom Grad `h` gilt `3h + (3 − h)(4 − h)`, also `9`, `8`, `9`. Gemeinsame Typ-B-Faktoren teilen `Φ̂₂` nicht. Ergebnis `≤ 10`.

`D = Y`, `X | P`: `K = X·K₃` mit `K₃ = XL_P² + LY²`, `L_P ∈ span{X, Y}`, `L = aZ + bY`, `a = c₂²α`, `b = c₁²γ`, `w₁(K₃) ≥ 3`. Auf `Y = 0` gilt `K₃ = XL_P²`, also liegt kein Punkt von `S` dort, wenn `Y ∤ L_P`.

- `K₃` irreduzibel, teilerfremd zu `N`: `12 − 3 = 9`.
- `K₃` irreduzibel, `K₃ | N`, Lücke (iii): Ist `b ≠ 0`, so ist `∂_YK₃ = bY² ≠ 0` und `∂_YΦ̂₂ = 0`. Die Kubik teilt `Φ̂₂` also nicht (`K₃²` hätte Grad 6), und es gilt `15 − ⌈3·3/2⌉ = 10`. Ist `b = 0`, so ist `a ≠ 0` und `∂_ZK₃ = aY² ≠ 0`. Über `Φ̂₃` folgt `15 − ⌈3·5/2⌉ = 7`.
- Binärer Kubikzweig `a = 0` (also `c₂ = 0`), Befund (iv): `K₃ = XL_P² + bY³` ist eine binäre Kubik in `X, Y` und zerfällt in drei Geraden durch `q₁`. `X` trägt 0 Punkte, `Y` höchstens 2, jedes `L_{q₁}` höchstens 3 (§6.5). Ergebnis `≤ 9`. Dieser Zweig fehlt in A4. Er schließt mit der allgemeinen Geradenschranke und braucht keine Sonderrechnung.
- `a ≠ 0`, `K₃` reduzibel: `K₃` ist linear in `Z`. Reduzibilität erzwingt `Y | L_P`, also `K₃ = Y²(aZ + bY + c²X)`. `Y` trägt `≤ 2`. Die Restgerade trägt `≤ 5`, es sei denn, sie teilt beide Vergleichspolynome. Dann ist `∂_Z ≠ 0`, also teilt sie `Q₃` und ist eine `L_{q₂}`, auch `s = 0`, mit `≤ 2`. Ergebnis `≤ 7`.

## 10. Nichtkollinearer Proportionalitätszweig (Satz 17) — übernommen (A6 §2, C33 §§7.2–7.4), Buchung neu

Gemeinsamer Anfang (A6 §2.1, C33 §7.2): Es gilt `ℓ` aus §3.3, `D(p*) ≠ 0`, `L₃(p*) = 0`, `K(p*) = 0`. Bei `c₁c₂ ≠ 0` sind beide Minoren durch `L₁₂` teilbar: diag `6 > 5`, Jordan `⌈5/2⌉ + 3 = 6 > 5`.

Die Ordnungen von `K` und `N` je Unterfall übernehme ich aus A6 §2.2–2.3 ohne Neuherleitung:

| Unterfall | `K` | `N` | Punkte auf `D` außerhalb `K ∩ N` |
|---|---|---|---|
| diag `D = Z'`, `c₁c₂ ≠ 0`, `Z' ∤ P` | Grad 4, `(0,2,2,1)` | `N₃ = M̃₁/(Z'Y')`, Grad 3, `(2,1,1,1)` | `≤ 1` (§3.5 Punkt 4) |
| diag `D = Y'`, `c₁c₂ ≠ 0` | Grad 4, `(2,2,·,1)`, `m₃(K) ≤ 1` | Grad 4, `(2,2,2,1)` | 0 (`D = L₁₂`) |
| diag `D = Z'`, `c₂ = 0`, `Z' ∤ P` | Grad 4, `(2,2,2,1)` | `M̃₂/Z'`, `(2,2,1,1)` | `≤ 1` |
| Jordan `D = Y`, `c₁c₂ ≠ 0`, `Y ∤ P` | Grad 4, `(4,0,1)` | `N₃ = M̃₁/(XY)`, Grad 3, `(2,2,1)` | `≤ 1` |
| Jordan `D = X`, `c₁c₂ ≠ 0` | Grad 4, `(2,2,1)`, `w₁(K) ≤ 3` | `M̃₁/X`, `(4,2,1)` | 0 |
| Jordan `D = Y`, `c₁ = 0` | `(4,2,1)` | `(3,2,1)` | `≤ 1` |
| Jordan `D = X`, `c₂ = 0` | `(4,2,1)` | `(3,2,1)` | 0 |

Für `H = gcd(K, N)` habe ich die Rechnung aus A6 und C33 nicht mit dem Mittelfunktional samt „Nettoüberschuss“ geführt. Stattdessen habe ich sie mit der Buchung (7.1) neu durchgezählt (Skript, Teil E). Dabei sind `(deg K − h)(deg N − h)` die Restschnittzahl, die Klassen aus §5 und §6 die Komponenten von `H`, und `D` ist aus `H` ausgeschlossen, wenn `D ∤ P`. Ergebnis: höchstens `8`, `7`, `7` (diag, zulässig 8) bzw. `8`, `7`, `7`, `7` (Jordan, zulässig 9). Der erste Unterfall ist scharf: genau 8 bei zulässigen 8 für `q₃ ∈ P₁`.

Die Unterfälle mit `D | P`, die Randfälle mit binärem `K₂` und die Korrektur „Faktor `Y'` genau bei `a = 0`, nicht bei `b = 0`“ (C33 §7.3) übernehme ich mit den in C33 §7.3–7.4 angegebenen Teilschritten. Ihre Arithmetik ist in Teil D nachgerechnet (Werte `6`, `7`, `8`, `7`, `6`, `7`, `9`, `8`, `9`, `7`, `6`). Teilerfremdheit: In jedem dieser Schritte gibt C33 die Ableitung ungleich null an, mit der die verwendete Gegenkurve nicht teilbar ist, etwa `∂_{Z'}K₂ ≠ 0` gegen `Φ̃₃` oder `∂_ZK₂ ≠ 0` gegen `Φ̃₃`. Die Begründungen habe ich gelesen und mit §3.6 verträglich gefunden, aber die Ordnungsangaben nicht neu hergeleitet.

## 11. Nichtkollinearer Fall, nicht proportional (Satz 18) — hergeleitet (Prosa); Übernahmen sind je Unterabschnitt markiert

### 11.1 Ergebnis — hergeleitet (Prosa), Skript

Lagen von `p*`: diag allgemein, auf `Z'` oder auf `X'` (nicht beide, da `Z' ∩ X' = q₃`). Jordan: allgemein oder auf `Y`. Die Verbindungsgeraden `q_i p*` sind eigene Atome: Ihre Schranke ist `2 − 1 = 1` bzw. bei `q₃p*` gleich 2, bei Jordan `L_{q₁}` durch `p*` gleich 2.

| Lage | höchste Schranke für `d = 0..4` | zulässig |
|---|---|---|
| diag, `p*` allgemein, `q₃ ∉ P₁` | `[8, 8, 8, 7, 9]` | 9 |
| diag, `p*` allgemein, `q₃ ∈ P₁` | `[8, 8, 8, 7, 8]` nach E2 | 8 |
| diag, `p*` auf `Z'` bzw. `X'`, `q₃ ∉ P₁` | `[8, 8, 8, 8, 9]` | 9 |
| diag, `p*` auf `Z'` bzw. `X'`, `q₃ ∈ P₁` | `[8, 8, 8, 8, 8]` nach E1 und E2 | 8 |
| Jordan, `p*` allgemein bzw. auf `Y` | `[8, 8, 7, 8, 9]` | 9 |

Im Jordanfall schließt alles arithmetisch, auch Typ A und B, `L_{q₂} = Z` und die Verbindungsgerade `q₂p*`. Die Behauptung in A6 §4.2, `L_{q₂,p}` könne `G'` nicht teilen, wird nicht gebraucht. Sie ist zu streichen (C33 §8.4). Hier geht diese Gerade mit ihrer Schranke 1 ein.

### 11.2 Regeln E1 und E2 nichtkollinear — übernommen (A6 §4.1, C33 §8.3), Rechnung hergeleitet, mit Abweichung

Die Herleitung von `L_ν` in `q₃` ist dieselbe wie kollinear, weil `q₃ ∈ P₁` eine eindimensionale Faser ist. Die Voraussetzungen von E1 sind dieselben wie in §8.5: `B = Z'` erzwingt `M̃₂ = Z'²G'`. `B` muss in `p*` nur verschwinden, wenn `m_p(G) = 0`, und das ist nur mit `p* ∈ Z'` verträglich.

Möglichkeit (i): Liegt `p*` auf der Seite, so ist `p*` nach §3.5 Punkt 2 Nullstelle der entarteten Gleichung. Dabei ist `X'(p*) ≠ 0`, weil `p* ≠ q₃`. Der lineare Faktor hat dann keine weitere Nullstelle, und es liegt kein Punkt von `S'` auf der Seite. Hier weiche ich in der Begründung ab: C33 §8.3 schließt über `C_{v₂}(p*) = 0` auf `e'₀₁(v₂) = 0` und landet so in (ii) oder bei keinem Punkt. Beide Wege führen zum selben Ergebnis.

Möglichkeit (ii): `Z'² | Φ̃₂` und `Z'² | Φ̃₃`. Die Komponenten werden einzeln gezählt, Befund (vi). Die Lücke aus A6 §4.1 (Teilerfremdheit von `Φ̃₃/(X'Z'²)` mit `G''`, C33 §8.3) entfällt so: Allgemeine Komponenten sind teilerfremd. Geraden und `Q₃` haben eigene Schranken. `F₂` und `F₃` werden gegen das Polynom gezählt, das sie nicht teilen.

Im Fall von zwei Geraden `L_{q₁}`, `L_{q₂}` als `G''` erhält das Skript `≤ 2 + 2 = 4`, wie in C33 §8.3 angegeben, nicht `≤ 3` wie in A6.

## 12. Abweichungen von C33 und weitere Befunde — hergeleitet (Prosa)

1. Befund (i): bestätigt. `ℓ = c₂²ℓ₁ + c₁²ℓ₂`. Das Skript findet für die unquadrierte Form Gegenbeispiele (§3.3).
2. Befund (ii): bestätigt, und die Liste ist in §5 vollständig hergeleitet. C33 behandelt (33.4) im kollinearen Fall mit der Schranke 3 und im nichtkollinearen mit 2. Zusätzlich halte ich fest: Eine Gerade durch `q₃`, die `Q₃` nicht teilt, ist allgemein. Nichtkollinear hat sie die Schranke `4 − 2m_p`, nicht 2. Das Skript führt sie mit dieser Schranke.
3. Zweiseitenfall kollinear (A4 §2.3, C33 §6.3): Die Zwischenzahl `≤ 3` ist mit `Φ̂₂/Z'²` nicht zu erreichen. Richtig ist `4`, bzw. `2` über `Φ̂₃/(X'Z'²)`. Der Ausschluss bleibt (§8.6).
4. Seitenquotient: Ohne ihn liefert die Ordnungsrechnung im kollinearen Diagonalfall bei `d = 4` für `Z'X'·Kegelschnitt` die Zahl 11 > 10. Das Argument aus A4 §2.2(1), dass eine Seite mit Punkten das Vergleichspolynom teilt, ist also tragend. Hier ist es als Regel geführt (§6.2).
5. Allgemeine Komponenten werden gegen das Minimum statt das Mittel der beiden Bézout-Werte gezählt (§6.8). Das ist gültig und schärfer.
6. Satz 17, Fall diag `D = Z'`, `c₁c₂ ≠ 0`, `Z' ∤ P`: Die exakte Buchung gibt 8 einschließlich des Punktes auf `D`, bei zulässigen 8 für `q₃ ∈ P₁`. C33 §7.3 nennt die Werte „≤ 7“. Ob der Punkt auf `D` darin enthalten ist, geht aus dem Text nicht eindeutig hervor. Der Teilfall schließt, aber ohne Spielraum.
7. Möglichkeit (i) in E1/E2 mit `p*` auf der Seite: anderer Weg als C33, gleiches Ergebnis (§11.2).
8. Im kollinearen Fall `D = Z'` mit irreduziblem `K₃` liegt kein Punkt von `S` zusätzlich auf `D` (§9.3). Weder A4 noch C33 schreiben das aus. Die Schranke 9 braucht es aber.
9. Die Angabe in A5, die Liste sei nach Ergänzung von `F₂`, `F₃` vollständig, ist falsch. Das stellt C33 fest, und ich bestätige es: Es fehlt (33.4). Im Skript von A6 fehlt der Eintrag ebenfalls.
10. Eine weitere Lücke, die nicht schließt, habe ich nicht gefunden.

## 13. Prüfskript — hergeleitet (Prosa)

Datei: `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-7-pruefung.py`, 853 Zeilen. Nur Standardbibliothek.

Befehl (im Verzeichnis der Datei):

    python3 -I -B claudecode-char2-r0-sieben-7-pruefung.py

Python 3.13.18, Exitcode `0`, Laufzeit laut Skript 0.2 s.

SHA-256 des Skripts: `c7abcf129e8c24c73e6349bc484c4a1e26f34a8680a9423ae6db9a7904cc3a15`

Teile:

- **A:** Identitäten über GF(2⁸): (33.1), die Skalierung aus §3.3 samt Gegenbeispiel zur unquadrierten Form, `φ`-Identität, Ableitungen, Beispiel (33.4).
- **B:** Lemma §3.7 über GF(4) und GF(8).
- **C:** Aufzählung aller Zerlegungen von `G` mit `d = 0..4` in allen Lagen, mit den Regeln T, E1, E2.
- **E:** Satz-17-Unterfälle mit Buchung (7.1).
- **D:** 49 explizite Schranken der Proportionalitätszweige.

Mit `--raw` schaltet das Skript die Regeln ab und listet alle Konfigurationen über der zulässigen Höchstzahl. Daraus stammt die Liste in §8.2.

Endliche Körper dienen nur der Kontrolle expliziter Identitäten, nie als Argument für alle Körper. Teil C prüft notwendige Bedingungen und die Arithmetik der Buchung. Die Gültigkeit der einzelnen Punktschranken und Regeln beruht auf §§5–11, nicht auf dem Lauf.

Ausgabe (gekürzt auf die Zusammenfassungszeilen):

```text
A1-A3: 800 random instances per identity, unsquared-scaling counterexample found: True
A4: derivative identities on 50 random instances; A5: (X'+Z') divides Phi2 in the example
B GF(4): diagonal factor supports [(1, 1), (1, 2)], lemma holds: True; Jordan lemma holds: True
B GF(8): diagonal factor supports [(1, 1), (1, 2)], lemma holds: True; Jordan lemma holds: True
C diag kollinear / q3 nicht in P1   max bound d=0..4: [9, 9, 9, 8, 10]  allowed 10
C diag kollinear / q3 in P1         max bound d=0..4: [9, 9, 9, 8, 9]  allowed 9   (E1 4x, E2 1x, T 3x)
C jord kollinear                    max bound d=0..4: [9, 9, 8, 8, 10]  allowed 10
C diag nichtkollinear p* allgemein / q3 nicht in P1  [8, 8, 8, 7, 9]  allowed 9
C diag nichtkollinear p* allgemein / q3 in P1        [8, 8, 8, 7, 8]  allowed 8   (E2 2x)
C diag nichtkollinear p* auf Z / q3 nicht in P1      [8, 8, 8, 8, 9]  allowed 9
C diag nichtkollinear p* auf Z / q3 in P1            [8, 8, 8, 8, 8]  allowed 8   (E1 4x, E2 2x)
C diag nichtkollinear p* auf X / q3 nicht in P1      [8, 8, 8, 8, 9]  allowed 9
C diag nichtkollinear p* auf X / q3 in P1            [8, 8, 8, 8, 8]  allowed 8   (E1 4x, E2 2x)
C jord nichtkollinear p* allgemein                   [8, 8, 7, 8, 9]  allowed 9
C jord nichtkollinear p* auf Y                       [8, 8, 7, 8, 9]  allowed 9
C total configurations evaluated: 4010
E diag D=Z', c1c2!=0 ... = 8 allowed 8;  E diag D=Y' ... = 7;  E diag D=Z', c2=0 ... = 7
E jord D=Y ... = 8 allowed 9;  E jord D=X ... = 7;  E jord D=Y, c1=0 ... = 7;  E jord D=X, c2=0 ... = 7
D: 49 explicit bounds recomputed, 0 above their threshold
open (not closed by arithmetic or a named rule): 0
runtime 0.2 s
all checks passed
```

## 14. Übernommene, nicht neu hergeleitete Eingänge — offen

Die folgenden Eingänge sind übernommen und nicht von mir neu hergeleitet. Die Fassung schließt jeden Teilfall nur unter ihnen:

1. Die Grundlagen aus §2: A2 Satz 5–9, die Konstruktion von `H₇` und `w*`, die Klassifikation der zweidimensionalen Fasern, Satz 13.
2. Die Ordnungstabelle aus §4. C33 §2.2 bestätigt sie; ich habe sie nicht neu gerechnet.
3. Die Restriktionsrechnung im proportionalen Unterzweig der Geraden `L_{q₂}`, `L_{q₁}` (§6.3), einschließlich der `ν`-Rechnung für `q₃ ∈ P₁`.
4. Die binäre Quadrik auf den Koordinatenseiten (§6.2) und die Lesart `A_i|_{W_{p*}} = p*_i` in Hilfssatz 16a (§3.5).
5. Die Fasergleichung in `q₃` mit `L_ν`, `s_i` und `e'₀₂` (§8.4–8.6): übernommen aus A4 §2.3 und A5 §1.2, nachvollzogen, nicht unabhängig neu hergeleitet.
6. Die Ordnungen von `K` und `N` in Satz 17 (§10) sowie die dortigen Unterfälle mit `D | P` und die Randfälle.
7. Der Schritt „`L_ν` teilt die führenden Quadriken“ wurde in A4 über GF(16) kontrolliert. Ich habe ihn nur nachvollzogen und nicht erneut durchgerechnet.

Eine Stelle, an der die Kette unter diesen Eingängen nicht schließt, habe ich nicht gefunden.

## 15. Tabelle der Teilfälle — hergeleitet (Prosa)

„Schranke“ ist die hergeleitete Höchstzahl der Punkte von `S` bzw. `S'`. „Schwelle“ ist die verlangte Mindestzahl. Ein Teilfall schließt, wenn die Schranke kleiner als die Schwelle ist.

| Teilfall | Schranke | Schwelle | Quelle des Schritts |
|---|---|---|---|
| Hilfssatz 14b, `gcd(Q₃, Q̃₃) = 1` | r_λ-Widerspruch | — | §3.3; A4 §1.2 mit (i) |
| diag kol., proportional, `D = Y'` | 8 | 10 bzw. 11 | §9.2; A4 §2.1, A5 §1.3 |
| diag kol., proportional, `D = Z'`, `K₃` irred., `K₃ ∤ N` | 9 | 10 bzw. 11 | §9.3 |
| diag kol., proportional, `D = Z'`, `K₃ | N` | 7 | 10 bzw. 11 | §9.3 (33.5); C33 §5.2 |
| diag kol., proportional, `D = Z'`, `K₃` reduzibel | 8 bzw. 7 | 10 bzw. 11 | §9.3; C33 §5.2 |
| diag kol., proportional, `Q₃ = Y'Z'` | 8 / 5 / 4 / 3 | 10 bzw. 11 | §9.3(b); C33 §5.2 |
| Jordan kol., proportional, `D = X`, `X | P` | 8 | 11 | §9.4; A5 §2.3 |
| Jordan kol., proportional, `Q₃ = X²` bzw. `XY` | 8 bzw. 10 | 11 | §9.4 |
| Jordan kol., proportional, gemeinsamer Geradenanteil | 9 / 8 / 9 | 11 | §9.4; C33 §5.3 |
| Jordan kol., proportional, `D = Y`, `K₃ | N`, `b ≠ 0` | 10 | 11 | §9.4 (iii) |
| Jordan kol., proportional, `D = Y`, `K₃ | N`, `b = 0` | 7 | 11 | §9.4 (iii) |
| Jordan kol., proportional, binäre Kubik `a = 0` | 9 | 11 | §9.4 (iv) |
| Jordan kol., proportional, `K₃ = Y²·Gerade` | 7 | 11 | §9.4 |
| diag kol., Gerade `L_{q₂}` bzw. `L_{q₁}`, proportionaler Unterzweig | 10; bei `q₃ ∈ P₁` 8 oder r_λ-Widerspruch | 11 bzw. 10 | §6.3; A4 §2.2 |
| Jordan kol., `L_{q₂}` einschl. `s = 0`, proportionaler Unterzweig | 10 | 11 | §6.3; A6 §3.2, C33 §6.1 |
| diag kol., nicht proportional, `q₃ ∉ P₁`, `d = 0..4` | 9, 9, 9, 8, 10 | 11 | §8.2; Skript C |
| diag kol., nicht proportional, `q₃ ∈ P₁`, `d = 0..3` | 9, 9, 9, 8 | 10 | §8.2; Skript C |
| diag kol., `q₃ ∈ P₁`, `d = 4`, keine Seite, `m = (2,2,1)` | 9 | 10 | §8.4 Regel T; A4 §2.3, A5 §1.2 |
| diag kol., `q₃ ∈ P₁`, `d = 4`, eine Seite, `m₃ = 1` | 9 | 10 | §8.5 Regel E1 (vi); A4 §2.3, A5 §1.2 |
| diag kol., `q₃ ∈ P₁`, `d = 4`, zwei Seiten | 9 | 10 | §8.6 Regel E2; A4 §2.3 (Zwischenzahl korrigiert) |
| diag kol., `q₃ ∈ P₁`, `d = 4`, übrige Zerlegungen | ≤ 9 | 10 | §8.2; Skript C |
| Jordan kol., nicht proportional, `d = 0..4` | 9, 9, 8, 8, 10 | 11 | §8.3; Skript C |
| diag nk., proportional, `D = Z'`, `Z' | P` | 6 / 7 / 8 / 7 | 10 bzw. 9 | §10; A6 §2.2, C33 §7.3; Skript D |
| diag nk., proportional, `D = Z'`, `Z' ∤ P` | 8 | 10 bzw. 9 | §10; Skript E |
| diag nk., proportional, `D = Y'` | 7 | 10 bzw. 9 | §10; Skript E |
| diag nk., proportional, Randfälle `D = Y'`, `c₂ = 0` / `D = Z'`, `c₁ = 0` | 6 / 7 | 10 bzw. 9 | §10; C33 §7.3 |
| diag nk., proportional, `D = Z'`, `c₂ = 0` | 7 (`Z' | P`: 7) | 10 bzw. 9 | §10; Skript E, D |
| Jordan nk., proportional, `D = Y`, `Y | P` | 6 / 9 / 8 / 9 | 10 | §10; A6 §2.3, C33 §7.4 |
| Jordan nk., proportional, `D = Y`, `Y ∤ P` | 8 | 10 | §10; Skript E |
| Jordan nk., proportional, `D = X` | 7 | 10 | §10; Skript E |
| Jordan nk., proportional, Randfälle `P ∈ I₂*` | 7 / 7 | 10 | §10; Skript E |
| Jordan nk., proportional, Randfälle mit binärem `K₂` | 7 / 6 | 10 | §10; A6 §2.3(3) |
| diag nk., Geraden `L_{q₂}`, `L_{q₁}`, proportionaler Unterzweig | 9; bei `q₃ ∈ P₁` 8 oder r_λ-Widerspruch | 10 bzw. 9 | §6.3; A6 §3.1, C33 §8.1 |
| Jordan nk., `L_{q₂}` einschl. `s = 0`, proportionaler Unterzweig | 9 | 10 | §6.3; A6 §3.2, C33 §8.1 |
| diag nk., nicht proportional, `q₃ ∉ P₁`, alle Lagen von `p*` | ≤ 9 | 10 | §11.1; Skript C |
| diag nk., nicht proportional, `q₃ ∈ P₁`, `d ≤ 3` | ≤ 8 | 9 | §11.1; Skript C |
| diag nk., `q₃ ∈ P₁`, `d = 4`, eine Seite durch `p*` | 8 | 9 | §11.2 Regel E1; C33 §8.3 |
| diag nk., `q₃ ∈ P₁`, `d = 4`, zwei Seiten | 8 | 9 | §11.2 Regel E2 (vi); C33 §8.3 |
| diag nk., `q₃ ∈ P₁`, `d = 4`, übrige Zerlegungen | ≤ 8 | 9 | §11.1; Skript C |
| Jordan nk., nicht proportional, alle Lagen von `p*`, `d = 0..4` | 8, 8, 7, 8, 9 | 10 | §11.1; Skript C |
