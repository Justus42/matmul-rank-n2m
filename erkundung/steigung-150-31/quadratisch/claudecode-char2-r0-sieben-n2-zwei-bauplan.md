Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩, Fall A, Restzweig `r₀ = 7`: Bauplan für den Ausschluss von `N₂ = 2`

## 0. Auftrag, Lesestand, Marken — übernommen (Auftrag)

Gegenstand ist ein Plan, keine Ausarbeitung. Bezeichnungen: A1, A2, A3 = `antigravity-char2-r0-sieben.md`, `-2.md`, `-3.md`; A8 = `claudecode-char2-r0-sieben-8.md`; C33, C35, C37 = `chatgpt-33-char2-n2-drei-lesung.md`, `chatgpt-35-char2-n2-drei-fassung.md`, `chatgpt-37-char2-n2-drei-aenderungen.md`. Alle Dateien liegen in `erkundung/steigung-150-31/quadratisch/`.

Lesestand am 4.12.2026, Zweig `main`: A8 vollständig. A1 und A2 vollständig. A3 §§0–5 (ohne Skriptteil §6). C33 §§0, 2–4 und 11. C35 §§0 und 7. C37 §0 und die Schlusstabelle. Vom Prüfskript zu A8 nur die Gliederung (Funktionsnamen, Teile A–E), nicht den Quelltext im Einzelnen. `antigravity-char2-rang-neun.md` nur die Überschriften; Hilfssatz 2(1) zitiere ich nach A1 §3.1 Punkt 4. A4–A6 habe ich nicht gelesen; wo A8 sie zitiert, verweise ich auf A8. Nicht gelesen: `pruefung-*.md`, `gemini-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `stand.md`.

Marken wie in A8: „hergeleitet (Prosa)“ heißt, ich habe den Schritt hier selbst aufgeschrieben. „übernommen (Quelle)“ heißt, er stammt aus der genannten Quelle. „offen“ heißt, er fehlt noch.

## 1. Ausgangslage `N₂ = 2`

### 1.1 Faserzahlen — übernommen (A1 Hilfssatz 0c, Satz 5; A2 Satz 7; A3 §4)

- `N₁ = 17 − 2N₂ = 13`, `|P_Y| = 15`, `P₂ = {p*, q}`.
- `dim ker T = 1` (A1 Satz 5, für alle `N₂` lückenlos nach A2 §2.2). `p*` ist die Faser mit `det T_{p*} = 0`, und es gilt `w* ∈ W_{p*} ∩ W_even`.
- `P₂ \ {p*} ⊆ Z(E*)`, also ist `q` ein affiner Eigenpunkt von `E*`. `p*` ist kein Eigenpunkt, denn `w*|_{p*} ≠ 0`.
- `|Z(E*)| ≤ 3`. Die übrigen Eigenpunkte (null bis zwei) liegen in `P₁`, sind affine Nicht-Fasern oder liegen im Unendlichen. Mit `k := |P₁ ∩ Z(E*)|` gilt `S := P₁ \ Z(E*)` und `|S| = 13 − k`.
- Auf der Geraden `L₀ := p*q` liegen nach Hilfssatz 2(1) höchstens `8 − 2·2 = 4` Punkte von `P₁` (A3 §4).

### 1.2 Normalformen von `E*` — hergeleitet (Prosa), Grundlage übernommen (A2 Satz 7, A3 §3.1)

Der Rang-1-Typ ist ausgeschlossen (A2 Satz 7). Es bleiben `diag₃`, `jordan₂₊₁` und `jordan₃`. Bei `N₂ = 3` schied `jordan₃` nur aus, weil es `|Z(E*)| = 1` hat, aber zwei Eigenpunkte in `P₂` gebraucht wurden (A3 §3.1 Punkt 1). Bei `N₂ = 2` braucht man nur einen Eigenpunkt in `P₂`. **Alle drei Normalformen sind zulässig.** Unterfälle:

| Typ | Eigenpunkte | Lage des `P₂`-Eigenpunkts `q` | `k` | `|S|` |
|---|---|---|---|---|
| `diag₃` | `q₁, q₂, q₃`, je gewöhnlich | `q = q₁` (die drei Wahlen sind gleichwertig) | 0, 1, 2 | 13, 12, 11 |
| `jordan₂₊₁` | Jordanpunkt `J = [1:0:0]` (Gewichte `X:1`, `Y:2`), einfacher Punkt `s = [0:0:1]` | `q = J` oder `q = s` | 0, 1 | 13, 12 |
| `jordan₃` | nur `J = [1:0:0]`, Ideal `⟨Y², XY, ZY + X²⟩` | `q = J` | 0 | 13 |

Bei `jordan₂₊₁` sind `q = J` und `q = s` nicht gleichwertig. Bei `N₂ = 3` lagen beide in `P₂`. Bei `jordan₃` ist das Ideal `I*` krummlinig der Länge 3 längs des Kegelschnitts `ZY + X² = 0`. In der lokalen Koordinate `T = Y + X²/Z` haben alle Elemente von `I₃*` in `J` das Gewicht `≥ 3` bei den Gewichten `X:1`, `T:3`. Hilfssatz 14a (A8 §3.2) gilt mit der freien Erweiterung `X = u`, `T = v³` vom Rang 3 entsprechend: `I_J ≥ ⌈w·w'/3⌉`. Das ist eine neue Zutat. Sie ist im Skript nur an Zufallskubiken kontrolliert (§3.1) und muss in Stufe 2 ausgeschrieben werden.

### 1.3 Ordnungsregeln und Kollinearitätsteilbarkeit — hergeleitet (Prosa)

Wie in A3 §3 sei `U₀ = ⟨w*, v^{(1)}, v^{(2)}⟩` mit `v^{(2)}|_{p*} = 0`. Für eine Linearform `F` sei `u_F := (F/Z)(A)v^{(2)}` und `w_F := (F/Z)(A)v^{(1)}`, beide in `H₇ ⊆ W_even`. Aus `C_w = (EP)·Q*` und `w_D|_P ≅ DP^{[2]} mod P^{[2]}` (C33 §3) folgt:

1. Jede Kubik in `I₃*` hat in jedem Eigenpunkt die Ordnung `≥ 1`. Im Jordanpunkt von `jordan₂₊₁` ist das Gewicht `≥ 2`, in `J` von `jordan₃` das `(1,3)`-Gewicht `≥ 3`.
2. Verschwindet `w ∈ W_even` im `P₂`-Eigenpunkt `q`, so sind zwei Außerdiagonaleinträge einer Spalte von `E` null, und die Ordnung steigt um 1 (Gewicht: 3 bzw. 4). Das gilt für `C_{u_F}` und `C_{w_F}` genau dann, wenn `F(q) = 0`.
3. `C_{u_F}(p*) = 0` für alle `F` (Ordnung 1, wegen `v^{(2)}|_{p*} = 0`). `C_{w_F}(p*) = 0` genau dann, wenn `F(p*) = 0`. Das folgt aus `φ_{p*}(v^{(1)}|_{p*}) ≠ 0` (C33 §3, A2 Satz 8(2)).
4. Eigenpunkte in `P₁` (eindimensionale Fasern) erhöhen die Ordnung nicht. Sie geben nur die Tangentenbedingung mit `L_ν` (A8 §8.4).

**Kollinearitätsteilbarkeit.** Es liege `p*` auf einer `E*`-invarianten Geraden `L` durch `q`. Für `F(q) = 0` hat `C_{u_F}|_L` dann mindestens vier Nullstellen samt Vielfachheit: eine doppelte in `q`, eine in `p*` und eine weitere. Die weitere ist ein zweiter Eigenpunkt auf `L` (diag; `jordan₂₊₁` mit `L = X`) oder die dritte Ordnung von `J` längs der Tangente (`jordan₂₊₁` mit `q = J`, `L = Y`; `jordan₃`, `L = Y`). Es folgt `L | C_{u_F}`, und ebenso `L | C_{w_F}`, wenn zusätzlich `F(p*) = 0`. Das ist das Gegenstück zu „`L₁₂` teilt alle Kubiken zu `v^{(2)}`“ (Satz 13, A8 §2). Liegt `p*` auf keiner invarianten Geraden durch `q`, so gibt es diese Teilbarkeit nicht.

Kontrolle: Skript Teil „order rules“, 300 Zufallskubiken je Typ über GF(2⁸), keine Verletzung. Das ist nur eine Kontrolle der unteren Schranken, kein Argument.

### 1.4 Polynome auf `S` — hergeleitet (Prosa)

An jedem `P ∈ S` gilt `C_{u_F}(P)² ∝ F(P)` und `C_{w_F}(P)² ∝ F(P)` mit festen Faktoren (A3 §0.2). Daher verschwinden auf `S`:

- die Minoren `M(F,G) := C_{u_F}C_{w_G} + C_{u_G}C_{w_F}` vom Grad 6;
- die Vergleichspolynome `Φ_u(F,G) := G·C_{u_F}² + F·C_{u_G}²` und `Φ_w(F,G)` vom Grad 7.

Wegen der Semilinearität (33.1) hängen alle drei bis auf einen Skalar nur von `span{F,G}` ab, also vom Schnittpunkt `x` der Geraden `F = 0` und `G = 0`. Ich schreibe deshalb `M_x`, `Φ_{u,x}` und `Φ_{w,x}`. Es gilt `M_x = Σ √x_k·N_k` mit drei Grundminoren `N_k`, also die Plücker-Struktur von A2 §4. Nach A2 Satz 9 ist `M_x` für allgemeines `x` nicht identisch null. Für ein festes `x` (etwa `x = q`) kann `M_x ≡ 0` sein. Das ist der Proportionalitätszweig (§2, Zeile Hilfssatz 14b).

Die Ordnungen der wichtigsten Polynome im Diagonalfall mit allgemeinem `p*` (Reihenfolge `q, q₂, q₃, p*`):

| Polynom | Grad | Ordnungen | Ableitung null |
|---|---|---|---|
| `M_q` | 6 | `(4, 2, 2, 1)` | — |
| `M_{p*}` | 6 | `(3, 2, 2, 2)` | — |
| `M_{q₂}` | 6 | `(3, 2, 2, 1)` | — |
| `Φ_{u,q} = Y'C_{u_{X'}}² + X'C_{u_{Y'}}²` | 7 | `(5, 2, 2, 2)` | `∂_{Z'}` |
| `Φ_{w,q}` | 7 | `(5, 2, 2, 0)` | `∂_{Z'}` |

Zum Vergleich hatten die Minoren bei `N₂ = 3` (kollinear) den Grad 5 und die Ordnungen `(3,2,2)` und `(2,3,2)` (A8 §4). Der Grad sank dort wegen `L₁₂ | C_{u₃}` von 6 auf 5, und zwei Eigenpunkte trugen doppelte Ordnungen. Beides fehlt hier im allgemeinen Fall.

### 1.5 Lagen von `p*` und Schwellen — hergeleitet (Prosa)

Invariante Geraden: bei `diag₃` die drei Seiten; bei `jordan₂₊₁` die Gerade `X = 0` (durch `J` und `s`) und die Tangente `Y = 0` (nur durch `J`); bei `jordan₃` die Tangente `Y = 0`. Die Lagen von `p*` sind:

- **kollinear:** `p*` liegt auf einer invarianten Geraden durch `q`. Das sind bei diag die Seiten `qq₂` und `qq₃` (gleichwertig), bei `jordan₂₊₁` mit `q = J` die Geraden `X` und `Y`, mit `q = s` die Gerade `X`, bei `jordan₃` die Gerade `Y`.
- **Gegenseite:** `p*` liegt auf einer invarianten Geraden, die `q` nicht enthält. Das ist bei diag die Seite `q₂q₃`, bei `jordan₂₊₁` mit `q = s` die Tangente `Y`.
- **allgemein:** sonst.

Bei `k = 1` hängt im kollinearen Diagonalfall die Schranke für `S ∩ L` davon ab, ob der Eigenpunkt in `P₁` auf `L` liegt. Das Skript rechnet mit dem ungünstigeren Fall.

Schwellen: Ein Teilfall schließt, wenn die Schranke für `|S|` kleiner als `|S| = 13 − k` ist. Die zulässige Höchstzahl ist also `12 − k`. In den kollinearen Lagen wird `L` aus den Polynomen herausgeteilt. Die Punkte von `S` auf `L` werden getrennt mit `b_L ≤ 4` gezählt (Hilfssatz 2(1)), bzw. mit `≤ 3`, wenn der zweite Eigenpunkt auf `L` sicher in `P₁` liegt.

## 2. Übertragbarkeit aus A1–A8 — hergeleitet (Prosa), Fundstellen übernommen

| Aussage | Fundstelle | bei `N₂ = 2` |
|---|---|---|
| Satz 1 (`rk M = 10`), Hilfssatz 0a–0c, Satz 5 (`dim ker T = 1`) | A1 §§1.2, 2, 4; A2 §2.2 | gilt unverändert; A2 §2.2 behandelt `|S₁₂| ∈ {0,1,2}` für alle `N₂` |
| Korollar 5a, 5b (`dim U₀ = 3`, `dim H₇ = 7`) | A1 §4 | gilt unverändert |
| Satz 7 (kein Rang-1-Typ, `W_even/⟨w*⟩ ≅ I₃*`) | A2 §2.1 | gilt; die drei Normalformen bleiben, `jordan₃` kommt hinzu (§1.2) |
| Satz 8 (`r_λ = 3`, `U₀|_{p*} = W_{p*}`, 8(3) kein Ausnahmepunkt) | A2 §3.2 | gilt unverändert; trägt den r_λ-Widerspruch |
| Hilfssatz 9a, Satz 9 (Minoren nicht alle null) | A2 §4.1; `K₂(A,B)` für `jordan₂₊₁` in A3 §0.1 | gilt; für `jordan₃` ist `dim K₂ ≤ 4` in A2 §4.1 angegeben, aber nur in der Lage `q ∈ V(I*)` |
| Satz 10, Satz 11 (`Ψ_{Ω,1}`, `Ψ_{Ω,2}` vom Grad 5 auf `S`) | A2 §5, A3 §1.1 | gelten für alle `N₂`; in A8 nicht benutzt; Kandidat für den neuen Hebel (§4) |
| Zuordnung `L·R ↦ L(A)²h_R` | A3 §0.2 | gilt unverändert |
| Satz 12 (`N₂ = 4`) | A3 §2 | nicht übertragbar; benutzt `ev_{P₂}` als Isomorphie und ein Kegelschnittbüschel aus vier Basispunkten; bei `N₂ = 2` ist der Kern von `ev_{P₂}` vierdimensional (A3 §4) |
| Satz 13 (kollinear: `P₁ ∩ L₁₂ = ∅`, `L₁₂` teilt alle Kubiken zu `v^{(2)}`) | A3 §3.1; A8 §2 | hängt an drei `P₂`-Punkten auf einer Geraden; die Teilbarkeit überträgt sich als §1.3 nur in kollinearen Lagen; `P₁ ∩ L = ∅` fehlt: **offen** (§4, Hebel H3) |
| Kollineare Interpolation (`x(x+1)(x+t) = 0`) | A3 §3.1 Herleitung Punkt 2; C33 §2.1 | hängt an drei Werten `0, 1, t`; mit zwei `P₂`-Punkten auf `L` bleibt je `v` eine affin-lineare Freiheit mehr. Mein vorläufiger Ansatz gibt nur „höchstens ein weiterer Punkt je `v`“, das ist nicht nachgeprüft: **offen** |
| Semilinearität (33.1), Skalierung `ℓ = c₂²ℓ₁ + c₁²ℓ₂` | A8 §3.1, §3.3 | gilt unverändert; ist für die Parametrisierung `M_x` in §1.4 tragend |
| Hilfssatz 14a (gewichtete Schnittzahl) | A8 §3.2 | gilt; für `jordan₃` braucht man die Fassung mit Gewicht `(1,3)` (§1.2), **offen** |
| Hilfssatz 14b (`gcd(Q₃, Q̃₃) = 1` ⇒ r_λ-Widerspruch) | A8 §3.3 | Gerüst übertragbar (`c₁M̃₁ + c₂M̃₂ ≡ 0` ⇒ Proportionalität der Kubiken zu einer Form); `Q₃`, `Q̃₃` als Quotienten durch `L₁₂` gibt es nur in kollinearen Lagen. Allgemeine Lage: der Fall `M_q ≡ 0` braucht eine eigene Fassung, **offen** |
| Hilfssatz R (gemeinsamer Quadrikteiler ⇒ `r_λ ≤ 2`) | A8 §3.4 | gilt unverändert |
| Hilfssatz 16a (Nullstelle `p*`, Punkte 1–2) | A8 §3.5; C33 §3 | Punkte 1–2 gelten (nur `p*` zweidimensional, kein Eigenpunkt); Punkte 3–4 (Seiten) hängen an der binären Quadrik auf Seiten durch zwei `P₂`-Eigenpunkte, **neu herzuleiten** |
| Ableitungslemma | A8 §3.6 | gilt unverändert; `Φ_{u,q}` hat eine verschwindende Ableitung (Tabelle §1.4) |
| Lineare Faktoren von Quadriken in `I₂*` | A8 §3.7 | gilt für diag und `jordan₂₊₁`; für `jordan₃` neu: `I₂* = span{Y², XY, ZY + X²}` |
| Teilerliste (Satz T) | A8 §5 | **nicht wörtlich übertragbar**. Die Methode (Ableitungslemma, Grad in der Variablen mit Ableitung null `≤ 2`) trägt. Die Klassen hängen aber an Grad 5, an den Ordnungen `(1,3,2)`/`(3,1,2)` und an `L₁₂`. Bei Grad 7 und Ordnung 5 in `q` ist der Grad in der Variablen mit Ableitung null bis 4 möglich; neue Klassen `X'⁴A + X'²B + C` sind zu erwarten. Neu aufzustellen |
| Punktschranken je Klasse | A8 §6 | Seitenquotient (§6.2) überträgt sich nur für Seiten mit genügender Schnittzahl; die Zahlen sind neu zu rechnen |
| Buchung (7.1), Filter | A8 §7 | gilt als Methode unverändert; sie ist der richtige Rahmen, um die Fehler (v) und (vi) zu vermeiden |
| Regeln T, E1, E2 | A8 §§8.4–8.6 | Methode (Tangente `L_ν` an eindimensionaler Eigenfaser) überträgt sich auf jeden Eigenpunkt in `P₁`; Zahlen neu |
| Proportionalitätszweige Satz 17 | A8 §§9–10 | hängen an `L₁₂`; neu aufzustellen |

Zusammengefasst: Die algebraischen Grundlagen (Sätze 1, 5, 7, 8, 9, 10, 11, Hilfssätze 14a, R, 16a(1–2), Ableitungslemma, §3.7, Buchung (7.1)) gelten unverändert. Alles, was in A8 eine konkrete Zahl trägt, hängt an `N₂ = 3`: Grad 5, die Ordnungen, Satz 13, `L₁₂`, die Teilerliste und die Proportionalitätszweige.

## 3. Zahlenübersicht vor jeder Fallunterscheidung — hergeleitet (Prosa), Skript

### 3.1 Skript — hergeleitet (Prosa)

Datei: `claudecode-char2-r0-sieben-n2-zwei-bauplan.py`, nur Standardbibliothek. Befehl im Verzeichnis der Datei:

    python3 -I -B claudecode-char2-r0-sieben-n2-zwei-bauplan.py

Python 3.13.18, Exitcode `0`, Laufzeit 0.1 s. SHA-256: `874d93c012f5bb51ccda303c99bced5bc4f47ff49f783f8ff85f4d651a871704`.

Das Skript bildet je Lage alle `M_x`, `Φ_{u,x}` und `Φ_{w,x}` für Geradenpaare aus einer Liste: Seiten bzw. invariante Geraden, Verbindungsgeraden von `p*` mit Eigenpunkten und eine allgemeine Gerade. Gleiche Polynome (gleicher Punkt `x`) werden zusammengelegt. In kollinearen Lagen wird `L` herausgeteilt. Dann berechnet es für jedes Paar verschiedener Polynome die Bézout-Zahl `deg·deg − Σ I_x` (in `J`: `⌈ab/2⌉` bzw. `⌈ab/3⌉`) und nimmt das beste Paar. Für dieses Paar gibt es eine grobe Zahl für `d = 1..4` aus: `off_G` nach (7.1) plus `on(G)` über ein drittes Polynom. Dabei ist `G` als „allgemein“ angenommen (teilerfremd zum dritten Polynom, keine Geradenkomponente durch zwei Sonderpunkte). Die Zahlen für `d ≥ 1` sind deshalb **keine** Schranke für Geraden-, Quadrik- oder Sonderklassen. In A8 lagen gerade diese Klassen bei `d = 4` über dem Wert für `d = 0`. Zusätzlich kontrolliert das Skript die Ordnungsregeln aus §1.3 an Zufallskubiken.

### 3.2 Ergebnis — hergeleitet (Prosa), Skript

„Rand“ ist zulässige Höchstzahl minus Bézout-Zahl bei `d = 0`. Negativ heißt: Schon der teilerfremde Fall schließt mit diesen Polynomen nicht.

| Lage | `|S|` | zulässig | bestes Paar | `d = 0` | grob `d = 0..4` | Rand |
|---|---|---|---|---|---|---|
| diag, `p*` allgemein, `k = 0` | 13 | 12 | `M_q × Φ_{u,q}` | 12 | 12, 10, 9, 10, 10 | 0 |
| diag, `p*` allgemein, `k = 1` / `2` | 12 / 11 | 11 / 10 | dto. | 12 | dto. | −1 / −2 |
| diag, `p*` auf Gegenseite, `k = 0, 1, 2` | 13–11 | 12–10 | dto. | 12 | dto. | 0, −1, −2 |
| diag, kollinear, `k = 0, 1, 2` | 13–11 | 12–10 | `M_q/L × Φ_{u,q}/L²` (Grad 5, 5) | 12 + `b_L` (4, 4, 3) | 16, 14, 14, 14, 16 (`k = 0`) | −4, −5, −5 |
| `jordan₂₊₁`, `q = s`, `p*` allgemein bzw. auf `Y`, `k = 0` / `1` | 13 / 12 | 12 / 11 | `M_s × Φ_{u,s}` | 12 | 12, 10, 9, 10, 10 | 0 / −1 |
| `jordan₂₊₁`, `q = s`, `p*` auf `X`, `k = 0` / `1` | 13 / 12 | 12 / 11 | Grad 5, 5 | 13 + `b_L` | 17, … | −5 |
| `jordan₂₊₁`, `q = J`, `p*` allgemein, `k = 0` / `1` | 13 / 12 | 12 / 11 | `M_J × M_{p*}` | 15 | 15, 13, 12, 12, 13 | −3 / −4 |
| `jordan₂₊₁`, `q = J`, `p*` auf `X`, `k = 0` / `1` | 13 / 12 | 12 / 11 | Grad 5, 5 | 12 + `b_L` (4, 3) | 16, 15, 14, 15, 16 | −4 |
| `jordan₂₊₁`, `q = J`, `p*` auf `Y`, `k = 0` / `1` | 13 / 12 | 12 / 11 | `M_s × M_x` | 18 | 18, 16, 14, 13, 13 | −6 / −7 |
| `jordan₃`, `p*` allgemein | 13 | 12 | `M_J × M_x` | 16 | 16, 13, 13, 12, 13 | −4 |
| `jordan₃`, `p*` auf `Y` | 13 | 12 | Grad 5, 5 | 15 + 4 | 19, 16, 16, 16, 17 | −7 |

Die Kernzahl lässt sich von Hand nachrechnen: `M_q` (Grad 6, `(4,2,2,1)`) gegen `Φ_{u,q}` (Grad 7, `(5,2,2,2)`) gibt `42 − (20 + 4 + 4 + 2) = 12`. Zum Vergleich: Bei `N₂ = 3` gab das teilerfremde Minorenpaar `25 − 6 − 6 − 4 = 9` gegen zulässige 10 (A8 §4, C33 §2.2). Dort war also bei `d = 0` ein Rand von 1 bis 2 Punkten vorhanden, und erst `d = 4` verbrauchte ihn.

### 3.3 Lesart — hergeleitet (Prosa)

1. **Spielraum gibt es nirgends.** Der größte Rand bei `d = 0` ist 0. Er tritt nur in den Lagen diag allgemein bzw. Gegenseite mit `k = 0` und `jordan₂₊₁` mit `q = s` (allgemein oder `p*` auf `Y`) und `k = 0` auf.
2. **Jeder Eigenpunkt in `P₁` kostet einen Punkt.** Der Rand fällt um `k`. Eine Tangentenregel wie T (A8 §8.4) an jedem Eigenpunkt in `P₁` könnte das zurückholen, falls sie je Punkt die Schnittzahl um 1 erhöht. Das ist offen.
3. **Kollineare Lagen sind am weitesten entfernt** (Rand −4 bis −7). Die Teilbarkeit durch `L` senkt den Grad, entfernt aber auch die Ordnung in `p*`, und `b_L = 4` kommt dazu. Auch mit `b_L = 0`, also einem Gegenstück zu Satz 13, bliebe der Rand bei 0 (diag) bzw. −1 (`jordan₂₊₁`, `q = s`) und −3 (`jordan₃`).
4. **Jordanpunkt in `P₂`** (`q = J`, und `jordan₃`) ist schlechter als `q = s`. Gewichtete Ordnungen gehen nur halb bzw. zu einem Drittel in die Schnittzahl ein.
5. Die Grobwerte für `d ≥ 1` liegen unter dem Wert für `d = 0`. Das liegt nur an der Annahme „allgemeines `G`“. Die Klassen (Geraden durch `q`, Seitenquotienten, Typen wie `F₂`) sind nicht eingerechnet. Erfahrungsgemäß steigen sie (A8 §8.2: `d = 4` gab 10 gegen 9 bei `d = 0`).
6. Die Schranken sind untere Ordnungsschranken aus §1.3 für eine endliche Kandidatenliste. Polynome mit anderen Formen oder Kombinationen aus `u`- und `w`-Familie, die höhere Ordnungen haben, sind nicht ausgeschlossen. Ich habe keine gefunden.

**Vorab ausschließbarer Unterfall:** keiner. Kein Unterfall hat bei `d = 0` einen positiven Rand.

## 4. Einschätzung — hergeleitet (Prosa)

**Reicht die Methode von A8?** Voraussichtlich nicht. A8 brauchte einen Rand von 1–2 bei `d = 0` und drei geometrische Regeln, um `d = 4` zu schließen. Bei `N₂ = 2` ist der Rand im besten Fall 0 und meist negativ. Das passt zu A3 §4: Die `P₂`-Bedingungen schränken die Kubiken kaum ein (Kern von `ev_{P₂}` vierdimensional), und die reine Überbestimmtheit `2|S| ≥ 22 > 21` ergibt keinen Ausschluss. Ein Ausschluss allein über Paare von Kurven und GCD-Aufzählung ist nicht in Sicht.

**Kandidaten für einen neuen Hebel** (Reihenfolge nach meiner Einschätzung des Ertrags):

- **H1, drei Kurven zugleich.** `S` liegt auf `M_q`, `Φ_{u,q}`, `Φ_{w,q}`, `M_{p*}` und dem Netz `M_x`. Die Plücker-Relation `Σ C_{u_{ℓ_k}}N_k = 0` und die Ableitungsstruktur (`∂_{Z'}Φ_{u,q} = 0`) könnten eine Restschnittzahl liefern, die kleiner ist als jedes Paar. Vorbild ist §9.3(b) in A8: Dort wurde die Proportionalität zusätzlich eingesetzt (35.3)–(35.7).
- **H2, Satz 11.** `Ψ_{Ω,1}` und `Ψ_{Ω,2}` haben Grad 5, liegen in `(I*²)₅` (Ordnung `≥ 2` in jedem Eigenpunkt) und verschwinden auf `S` (A3 §1.1). Ein Paar vom Grad 5 mit doppelten Ordnungen in drei Eigenpunkten gäbe vor Zusatzordnungen `25 − 12 = 13`. Mit den `q`- und `p*`-Ordnungen, die erst zu bestimmen sind, könnte das unter die Schwelle fallen. Die Ordnungen von `R_k`, `W_k`, `U_k` in `q` und `p*` sind **offen**. Satz 11 wurde in der `N₂ = 3`-Kette nicht gebraucht und ist nur in A3 abgeleitet, nicht gegengelesen.
- **H3, Gegenstück zu Satz 13** für die kollinearen Lagen: `|S ∩ L| ≤ 1` oder `= 0` über die Interpolation auf `L` mit zwei `P₂`-Punkten. Das allein reicht nicht (§3.3 Punkt 3), ist aber für jede kollineare Lage nötig.
- **H4, Tangentenregel** an jedem Eigenpunkt in `P₁` (Verallgemeinerung von T, A8 §8.4). Sie gleicht vermutlich genau den Verlust `k` aus, nicht mehr.
- **H5, `Ω`-Seite.** `B₀ ≤ 2` und die Doppelzählung aus A1 §7.1 (47 Profile bei `N₂ = 2`) als Zusatzbedingung. Keine Kopplung an die Kurven bekannt.

**Schwerster Unterfall:** `jordan₂₊₁` mit `q = J` und `p*` auf der Tangente `Y`, und `jordan₃` mit `p*` auf `Y` (Rand −6/−7). Dort fallen gewichtete Ordnungen, Kollinearität und `b_L` zusammen. Unter den Lagen ohne Kollinearität ist `jordan₃` am schwersten: neue lokale Algebra, Rand −4.

**Grobe Größe.** Vorausgesetzt, ein Hebel aus H1/H2 bringt den Rand bei `d = 0` auf mindestens 2: Es gibt 23 Lagen (A8: 6) in drei Normalformen, und die Teilerliste ist neu. Ich schätze das Zwei- bis Dreifache von A8, also etwa 1200–1800 Zeilen Prosa und ein Skript von etwa 2000 Zeilen. Dazu kommen ein bis zwei Lesungen wie C33/C35. Ohne neuen Hebel halte ich die Ausarbeitung nicht für machbar. Dann sollte Stufe 2 zunächst nur H1/H2 erkunden.

**Fehlerkunde aus der `N₂ = 3`-Kette** — übernommen (C33 §11, C35 §7, C37 Schlusstabelle). Daraus folgt eine Prüfliste für Stufe 2:

1. Semilineare Skalare (C33 (i)): Kombinationen mit quadrierten Koeffizienten (`ℓ = c₂²ℓ₁ + c₁²ℓ₂`).
2. Teilerliste vollständig herleiten, nicht aus Beispielen (C33 (ii), fehlende Familie (33.4)).
3. Teilerfremdheit vor jedem Bézout, Gegenkurve nach Ableitung wählen (C33 (iii)).
4. Reduzible binäre Zweige mitführen (C33 (iv)).
5. Buchung (7.1) statt Reservefunktionale, Mehrfachfaktoren einmal (C33 (v)).
6. Restquotienten an aktiven Seiten komponentenweise zählen (C33 (vi)).
7. Ordnungen nicht aus Vorgängern übernehmen, sondern je Polynom herleiten. Die Ordnung in einem Punkt ist nicht automatisch positiv, etwa `F(q₁) = cM₁(q₁)²` (C35 §1).
8. Übertragungen zwischen Lagen einzeln prüfen; in C35 §4.3 trug der Schluss für `q₁p*` nicht (C35 §4.3, C37 Punkt 2).
9. Größter GCD-Grad mitzählen, `h = min(deg K, deg N)` (C35 §5.3).
10. Skript und Prosa am selben Stand halten und den Originallauf mit Hash melden (C37 Punkt 5).

## 5. Vorschlag für die Gliederung der Ausarbeitung (Stufe 2) — offen

0. Rahmen, Eingänge, Lesestand, Liste der übernommenen Sätze (aus §2 dieser Datei).
1. Lokale Algebra: Ordnungsregeln §1.3 für alle drei Normalformen, Gewicht `(1,3)` für `jordan₃` samt Schnittzahllemma, lineare Faktoren in `I₂*` für `jordan₃`, Kollinearitätsteilbarkeit.
2. Das Netz `M_x`, die Polynome `Φ_{u,x}` und `Φ_{w,x}`, die Plücker-Relation, die Ableitungen.
3. **Hebel** (H1 und/oder H2), mit eigener Zahlenübersicht. Erst wenn der Rand bei `d = 0` in jeder Lage mindestens 2 ist, weiter mit 4.
4. Proportionalitätszweig `M_q ≡ 0` (Gegenstück zu Hilfssatz 14b und Satz 17), je Normalform.
5. Teilerliste (Gegenstück zu Satz T) für die tatsächlich benutzten Kurven, mit Ableitungslemma.
6. Punktschranken je Klasse, Seitenquotienten, Geraden durch `q` und durch `p*`.
7. Kollineare Lagen: Gegenstück zu Satz 13 (H3), dann Zählung.
8. Tangentenregeln an Eigenpunkten in `P₁` (H4).
9. GCD-Aufzählung `d = 0..d_max` je Lage mit Buchung (7.1), Skript wie A8 Teil C/E, mit dem größten GCD-Grad.
10. `jordan₃` gesondert.
11. Tabelle aller Teilfälle, übernommene Eingänge, Abweichungen, Prüfliste aus §4.

Empfohlene Reihenfolge der Arbeit: 1 → 2 → 3 als eigener Auftrag (Erkundung des Hebels), erst danach 4–11.
