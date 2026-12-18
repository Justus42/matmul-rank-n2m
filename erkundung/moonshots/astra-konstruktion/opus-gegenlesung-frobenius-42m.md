Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Frobenius-Schnitt bei ⟨4,2,m⟩ über F_q

Autor: Claude Code (Opus).

| Punkt | Urteil | Begründung in einem Satz | Belegart |
|---|---|---|---|
| 1. Kostenschranke für feste Richtung u | trägt | Die Schranke codim_D {c ∈ D : E_u c ∈ D} ≤ t/2 + κ aus §3 braucht nur u ∉ Fv₀ und zwei Maximalrangpartner, nicht den Umlauf; als Urbild unter E_u^{k−1} kostet jeder der q − 1 Schritte höchstens so viel, und der q-te Schritt ist ohne Bedingung definiert. | hergeleitet, Kostenschranke übernommen (#1589 §3.4–3.5), gerechnet |
| 2. Frobenius-Identität und Brent | trägt | Nach Multiplikation mit (v₀ᵀA_jι)^{q−1} und Frobenius gilt koordinatenweise (u^{[q]})ᵀA_jι^{[q]}·β_j(ybᵀ) = (v₀^{[q]})ᵀA_jι^{[q]}·β_j(yb′ᵀ); Brent mit innerer Zeile ι^{[q]} = (1, z^q) gegen y = (−z, 1)ᵀ gibt den Faktor z^q − z; u^{[q]}, v₀^{[q]} sind unabhängig, also b = 0 und dim D ≤ (q−1)(t/2 + κ). | hergeleitet, gerechnet |
| 3. Endbilanz | trägt | 2m ≤ e + ((3q−1)/2)t + 3qκ; das lineare Maximum unter κ ≤ t, t + κ ≤ 6e liegt bei t = κ = 3e und gibt 2m ≤ (27q−1)e/2, also e ≥ ⌈4m/(27q−1)⌉. | hergeleitet, Bilanz übernommen (#1589 §3.7), gerechnet |
| 4. Übertragung auf n ≥ 4, p = 2 | trägt | R(n,2,m) ≥ R(n−1,2,m) + m über jedem Körper gibt R(n,2,m) ≥ (n+2)m + ⌈4m/(27q−1)⌉; neben c_n(q) aus §2 nimmt man das Maximum, der neue Zuschlag ist für n ≥ 5 erst ab q = 4 bzw. 5 größer. | hergeleitet aus übernommenem Lemma, gerechnet |

Keine Lücke in 1–3 gefunden. Nach meiner Lesung trägt R_{F_q}(⟨4,2,m⟩) ≥ 6m + ⌈4m/(27q − 1)⌉ für jede Primzahlpotenz q und jedes m ≥ 1, unter den übernommenen Bausteinen aus §§1–3 von `chatgpt-koerperabstand-allgemein.md` in der Lesung von `opus-gegenlesung-koerperabstand.md` (#1589). Das Argument ist kürzer als der alte Umlauf: Es braucht weder die Injektivität der E_u noch rationale u.

**Lesestand.** `main` bei `cd99e2f` (nach Merge von #1620). Der Auftrag lag dort vor.

**Gelesen.** `CLAUDE.md`; der Auftrag `auftrag-opus-gegenlesung-frobenius-42m.md`; `chatgpt-42m-koerperabstand-frobenius.md` (ganz); `chatgpt-koerperabstand-allgemein.md` (ganz); `opus-gegenlesung-koerperabstand.md` Kurztabelle, §§3–5 und Anhang A in Teilen; `chatgpt-333-koerperabstand-frobenius.md` (ganz); `opus-gegenlesung-frobenius.md` §§0–6; `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §§1–2 und §6.5 (für die Oberseite und die Produktregel-Zerlegung im Programm). Von `PROTOKOLL.md` nur die Gliederung; `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt.

**Verbrauch.** Zwei Python-Programme ohne Fremdbibliotheken, exakt in GF(2¹²) und GF(3⁶) (Anhang). Laufzeit zusammen etwa 1 Minute 45 Sekunden. Keine Subagenten, keine Fremdmodell-Anfrage. Ins Projektgedächtnis ist nichts eingeblendet worden.

---

## Schreibweise

Wie in §1 von `chatgpt-koerperabstand-allgemein.md`: K = F_q, F = K(z), n = 4. Die linken Formen sind α_j(X) = Σ A_j[i,k] X[i,k] mit A_j ∈ K^{4×2}, die rechten β_j, die Ausgaberekomposition W. Ich schreibe ι = (1, z) für die innere Zeile (dort u = (1, z)), damit u frei für die Richtung bleibt, und y = (−z, 1)ᵀ. Für v ∈ F⁴ und eine Zeile ι′ ∈ F² sei λ_j(v, ι′) = vᵀA_j ι′ᵀ. Dann ist

f_v(b)_j = λ_j(v, ι) · β_j(y bᵀ), b ∈ Y = F^m.

v₀ ∈ F⁴ ist so gewählt, dass alle λ_j(v₀, ι) ≠ 0 sind. J = f_{v₀}(Y), F_v = f_v mod J, D = ∩_v ker F_v, d = dim D, ρ = max rk F_v, κ = codim_{ker F₁} D, t = 3ρ − l. Die normierte Diagonale ist T_u = diag(λ_j(u, ι)/λ_j(v₀, ι)), also T_u f_{v₀} = f_u. Auf D ist E_u durch f_{v₀}(E_u c) = f_u(c) erklärt; das geht, weil F_u c = 0 heißt f_u(c) ∈ J, und f_{v₀} injektiv ist.

**Brent in der benutzten Form (hergeleitet).** Die Zerlegung erfüllt XB = W(α(X) ⊙ β(B)) als Polynomidentität über K, also für alle X ∈ F^{4×2}, B ∈ F^{2×m}. Mit X = v ι′ (Spalte mal Zeile) und B = y cᵀ ist α_j(X) = λ_j(v, ι′) und XB = (ι′y) · v cᵀ:

W(λ(v, ι′) ⊙ β(y cᵀ)) = (ι′ · y) · v ⊗ c für alle v ∈ F⁴, ι′ ∈ F², c ∈ F^m. (B′)

Für ι′ = ι ist ι · y = 0, das ist W f_v = 0. Für ι′ = ι^{[q]} = (1, z^q) ist ι′ · y = z^q − z.

---

## 1. Kostenschranke für eine feste Richtung u

**übernommen (Quelle: `chatgpt-koerperabstand-allgemein.md` §3, gegengelesen in `opus-gegenlesung-koerperabstand.md` §§3.4–3.5, #1589).** Für eine Richtung u ∉ Fv₀ wählt man zwei Maximalrangpartner w₁, w₂ so, dass u, w₁, w₂ eine Basis modulo Fv₀ bilden. Für einen der beiden, w, gilt dim(I_u ∩ I_w) ≤ t/2. Wegen F_w E_u = F_u E_w auf D hat F_w E_u|_D Rang ≤ t/2, und ker F_w / D hat Dimension κ. Also

codim_D S_u ≤ t/2 + κ mit S_u = {c ∈ D : E_u c ∈ D}.

**hergeleitet.** Diese Schranke gehört zu *einer* Richtung u. Die Wahl der Partner hängt nur von u ab. Rationalität von u wird nirgends benutzt, nur u ∉ Fv₀. Der Umlauf über die q² + q + 1 Punkte von V₀ kam im alten Beweis erst im nächsten Schritt hinzu (Nullprodukt). Dots Satz „Sein Zwei-Partner-Argument liefert bereits für eine feste Richtung u …“ ist also richtig.

**Kette für festes u (hergeleitet).** Setze D_0 = D und D_k = {b ∈ D : E_u^i b ∈ D für 0 ≤ i ≤ k}. Für b ∈ D_{k−1} ist E_u^{k−1} b ∈ D definiert. Es gilt D_k = (E_u^{k−1}|_{D_{k−1}})^{−1}(S_u). Für jede lineare Abbildung φ: X → D und jeden Unterraum S ⊆ D ist codim_X φ^{−1}(S) ≤ codim_D S. Injektivität von φ wird dafür nicht gebraucht. Also gilt codim_{D_{k−1}} D_k ≤ t/2 + κ und

dim D_{q−1} ≥ d − (q−1)(t/2 + κ).

**Der q-te Schritt (hergeleitet).** Für b ∈ D_{q−1} liegt c = E_u^{q−1} b in D. Dann ist f_u(c) ∈ J, also b′ := E_u c = E_u^q b definiert, ohne weitere Bedingung. Induktiv ist f_{v₀}(E_u^i b) = T_u^i f_{v₀}(b) für i ≤ q, denn f_{v₀}(E_u c′) = f_u(c′) = T_u f_{v₀}(c′). Also

T_u^q f_{v₀}(b) = f_{v₀}(b′), f_{v₀}(b′) ∈ J.

Das sind q − 1 erzwungene Rückkehren (nach E_u b, …, E_u^{q−1} b), wie im Auftrag beschrieben. Für q = 2 ist es eine einzige.

**gerechnet (Programm 1).** In den Beispielen mit D ≠ 0 kostet der erste Schritt 1 ≤ 1,5 (q = 2 und 3, Produktregel d = 1: t = 3, κ = 0) und 7 ≤ 10 (q = 3, Produktregel d = 2: d = 8, t = 20, κ = 0). Die Kette fällt dort 8 → 1 → 0. Die Beispiele sind weit von optimal (e ≥ 56). Sie zeigen nur, dass die Schranke nicht verletzt wird.

**Urteil 1: trägt.**

## 2. Frobenius-Identität und Brent

**hergeleitet: unnormierte Gleichung.** Die j-te Koordinate von T_u^q f_{v₀}(b) = f_{v₀}(b′) lautet

(λ_j(u,ι)/λ_j(v₀,ι))^q · λ_j(v₀,ι) · β_j(ybᵀ) = λ_j(v₀,ι) · β_j(yb′ᵀ).

Multiplikation mit λ_j(v₀,ι)^{q−1} ≠ 0 gibt

λ_j(u,ι)^q · β_j(ybᵀ) = λ_j(v₀,ι)^q · β_j(yb′ᵀ). (∗)

**hergeleitet: Frobenius.** z ↦ z^q ist ein Ringhomomorphismus von F, und A_j[i,k]^q = A_j[i,k] wegen A_j ∈ F_q^{4×2}. Also

λ_j(v, ι)^q = Σ_{i,k} A_j[i,k] v_i^q ι_k^q = λ_j(v^{[q]}, ι^{[q]}).

Benutzt wird nur, dass die **linken** Koeffizienten in F_q liegen. β_j und W gehen nicht ein, und b, b′ werden nicht getwistet. Für rationales u ist u^{[q]} = u; Dots u^{[q]} ist für jedes u richtig. (∗) wird zu

λ_j(u^{[q]}, ι^{[q]}) · β_j(ybᵀ) = λ_j(v₀^{[q]}, ι^{[q]}) · β_j(yb′ᵀ) für alle j.

**hergeleitet: Brent.** W auf beide Seiten, mit (B′) für ι′ = ι^{[q]}:

(z^q − z) · u^{[q]} ⊗ b = (z^q − z) · v₀^{[q]} ⊗ b′.

Das ist Dots Gleichung. **Woher z^q − z kommt:** Die innere Zeile ι = (1, z) geht unter Frobenius in ι^{[q]} = (1, z^q) über, die rechte Eingabe bleibt y bᵀ mit y = (−z, 1)ᵀ, und Brent liefert das Skalarprodukt ι^{[q]} · y = −z + z^q. Die Zeile ι ist zu y orthogonal, ι^{[q]} nicht. Weil z über K transzendent ist, gilt z^q ≠ z.

**hergeleitet: b = 0.** Die 2×2-Minoren von (u^{[q]} v₀^{[q]}) sind die q-ten Potenzen der Minoren von (u v₀). Mindestens einer davon ist ≠ 0, weil u ∉ Fv₀, und z ↦ z^q injektiv ist. Also sind u^{[q]}, v₀^{[q]} linear unabhängig, und aus der Gleichung folgen b = 0 und b′ = 0. Dots Bemerkung zum Unterschied zu ⟨3,3,m⟩ stimmt: Dort ist der rechte Kern p^⊥ zweidimensional, und von p^⊥ ∩ p′^⊥ bleibt eine Gerade übrig, also m Dimensionen. Hier ist p^⊥ = Fy eindimensional, und ι^{[q]} · y ≠ 0 tötet ihn ganz.

**Folgerung (hergeleitet).** D_{q−1} = 0, also

d ≤ (q−1)(t/2 + κ).

Weder die Injektivität der E_u noch ein Nullprodukt werden gebraucht.

**gerechnet (Programm 1).** Exakt in E = GF(2¹²) für q = 2, 4 und in E = GF(3⁶) für q = 3, mit z ∈ E, z^q ≠ z, zufälligem v₀ ∈ E⁴ (alle λ_j(v₀, ι) ≠ 0) und u rational oder zufällig in E⁴. Zerlegungen von ⟨4,2,m⟩ über F_q, jeweils mit zufälligen P ∈ GL₄(F_q), Q ∈ GL₂(F_q), R ∈ GL_m(F_q) verschränkt, Brent exakt nachgerechnet:

- Standardalgorithmus, m = 3, r = 24;
- Strassen-Blöcke, m = 4, r = 28;
- Astras Produktregel (§1 dort) mit d = 1, m = 8, r = 104 (q = 2, 3);
- dieselbe mit d = 2, m = 36, r = 384 (q = 3; Brent dort an vier Zufallspunkten statt auf der Basis).

In jedem Fall gelten exakt: die Frobenius-Identität λ_j(v,ι)^q = λ_j(v^{[q]}, ι^{[q]}) für alle j und v ∈ {u, v₀}, und die getwistete Brent-Gleichung W(λ(v,ι)^q ⊙ β(ybᵀ)) = (z^q − z) v^{[q]} ⊗ b für zufällige b. Dazu habe ich Z_j = {b ∈ Y : T_u^j f_{v₀}(b) ∈ J} berechnet (dim Z_j = 2m − rk[T_u^j f_{v₀} | f_{v₀}]):

| q | Zerlegung | dim Z₁ | dim Z₂ | dim Z_q | dim Z_{q²} | dim Z_{|E|} |
|---|---|---|---|---|---|---|
| 2, 3, 4 | Standard, Strassen | 0 | 0 | 0 | 0 | 0 |
| 2 | Produktregel d = 1 | 1 | 0 (= Z_q) | 0 | 0 | 1 |
| 3 | Produktregel d = 1 | 1 | 0 | 0 | 0 | 1 |
| 3 | Produktregel d = 2 | 8 | 1 | 0 | 0 | 8 |

Je zwei Zufallspunkte, rationales und allgemeines u geben dieselben Zahlen. Zwei Kontrollen:

- **j = |E|.** In E ist z^{|E|} = z, also verschwindet dort der Faktor z^j − z, und T_u^{|E|} = T_u. Dann ist Z_{|E|} = Z₁ ≠ 0. Ohne z^q ≠ z fällt der Schluss also wirklich weg. Bei d = 2 ist außerdem Z₂ ≠ 0 bei Z₃ = 0.
- **Koeffizienten außerhalb von F_q.** Verschränkt man mit P, Q, R über E, so scheitern Frobenius-Identität und getwistete Brent-Gleichung in allen Fällen. Die Dimensionen Z_q bleiben in diesen kleinen Beispielen trotzdem 0; die Kontrolle zeigt nur, dass die Rationalität der A_j in die Identität eingeht, nicht dass der Satz ohne sie falsch wird.

**Urteil 2: trägt.**

## 3. Endbilanz

**übernommen (Quelle: #1589 §§3.2, 3.3, 3.7).** Aus l ≤ m + e, l = 3ρ − t und ρ = m − d − κ folgt 2m ≤ e + t + 3d + 3κ. Ferner κ ≤ t und t + κ ≤ 6e (aus 3e ≥ t/2 + δ und κ ≤ 2δ).

**hergeleitet.** Mit d ≤ (q−1)(t/2 + κ):

t + 3d + 3κ ≤ t + (3(q−1)/2) t + 3(q−1)κ + 3κ = ((3q−1)/2) t + 3q κ.

Das ist linear in (t, κ). Der zulässige Bereich {0 ≤ κ ≤ t, t + κ ≤ 6e} ist das Dreieck mit den Ecken (0,0), (6e,0), (3e,3e). An den Ecken ergeben sich 0, (9q−3)e und (27q−3)e/2. Der letzte Wert ist der größte, weil 18q − 6 < 27q − 3. Also

2m ≤ e + (27q−3)e/2 = ((27q−1)/2) e, e ≥ 4m/(27q−1).

e ist ganz, also r = 6m + e ≥ 6m + ⌈4m/(27q−1)⌉. Für m ≥ 1 ist e ≥ 1. Die Rechnung im Begleitchat (Maximum bei t = κ = 3e, Wert 3e(9q−1)/2) stimmt. Der alte Beweis ersetzt q durch Q = q² + q und schätzt gröber ab (t/2 + κ ≤ 3(t+κ)/4); er landet bei derselben Form 27Q − 1, weil das Maximum auch dort bei t = κ liegt.

**gerechnet (Programm 2).** Für 20 Werte von q zwischen 2 und 256 exakt mit Brüchen: Einsetzen an den Ecken und Maximum (27q−1)/2. Bei q = 2 ist 27q − 1 = 53 (alt 161), bei q = 3 ist 4/(27q−1) = 1/20. Der neue Zuschlag ist für alle getesteten q größer als 4/(27(q²+q) − 1).

**Urteil 3: trägt.**

## 4. Kurz: Übertragung auf n ≥ 4 bei innerer Dimension zwei

**übernommen (Quelle: `chatgpt-literaturwache-konstruktion.md` §4.2, gegengelesen in #1589 §4).** R(n,p,m) ≥ R(n,p−1,m) + m über jedem Körper, und R(n,p,m) ist unter Permutation von (n,p,m) invariant.

**hergeleitet.** R(n,2,m) = R(2,n,m) ≥ R(2,n−1,m) + m = R(n−1,2,m) + m. Iteriert ist R(n,2,m) ≥ R(4,2,m) + (n−4)m ≥ (n+2)m + ⌈4m/(27q−1)⌉. Die Aufrundung bleibt erhalten. Dasselbe für p ≥ 2 mit max(n,p) ≥ 4. Die Zuschlagsrate 4/(27q−1) überträgt sich also unverändert. Dots Satz trägt.

**Einordnung (hergeleitet, gerechnet).** Für n ≥ 5 steht daneben c_n(q) aus §2 von `chatgpt-koerperabstand-allgemein.md`; man nimmt das Maximum. c_n(q) < q^{−2} ist von der Ordnung 1/q², 4/(27q−1) von der Ordnung 1/q. Bei q = 2 und 3 ist c_n(q) für n = 5, 6, 7 größer (bei q = 2: 7/62, 1/7 gegen 4/53). Ab q = 4 (n = 5, 6) bzw. q = 5 (n = 7) ist der neue Zuschlag größer (Programm 2). Für jedes n ≥ 5 ist er es spätestens ab q ≥ 7, weil dann 4/(27q−1) > 1/q² > c_n(q).

**Oberseite (hergeleitet, Argument übernommen aus `opus-gegenlesung-frobenius.md` §6b, #1618).** Astras §1 mit 2n Variablen gibt R ≤ 2N_{d+1} + nN_d. Über F_q braucht man Auswertung in Grad d + 1 ≤ q auf F_q^{2n}. Sie ist injektiv nach demselben Reduktionsargument wie bei ⟨3,3,m⟩ (nur X_i^q wird reduziert, zu X_i, ohne Kollision). Mit d = q − 1 ist r/m = n + 2 + (4n−2)/q, also mit Subadditivität eine Grenzsteigung ≤ n + 2 + (4n−2)/q. Damit ist der Zuschlag über F_q bei innerer Dimension zwei für jedes feste n ≥ 4 von der Ordnung Θ(1/q). Für n = 4 liegt zwischen unten und oben für großes q der Faktor 14·27/4 = 94,5.

**Nicht beurteilt.** Dots Einordnung für n, p ≥ 3 stützt sich auf den ⟨3,3,m⟩-Schritt (#1618) und gehört nicht zu diesem Auftrag. Die Aussagen zu (2,2) und (2,3) habe ich nicht nachgesehen.

**Urteil 4: trägt.**

## Offen

- Ob d wirklich in der Nähe von (q−1)(t/2 + κ) liegen kann, habe ich nicht untersucht. In meinen Beispielen ist der Abstand groß.
- Die Konstante 27 kommt aus κ ≤ 2δ, κ ≤ t und der Partnerwahl in §3. Ob sich die nun nur noch q − 1 Schritte enger buchen lassen, etwa wie bei ⟨3,3,m⟩ mit injektiven Quotienten, habe ich nicht untersucht.
- Ein Modell mit transzendentem z habe ich nicht gebaut. Die Rechnungen spezialisieren z in E; die Herleitung braucht nur z^q ≠ z und die Nichtnull-Bedingungen, und die sind dort kontrolliert.

---

## Anhang: Programme

Aufruf: `python3 -I frob42.py` (Programm 1, etwa 1 Minute 40 Sekunden; mit Argument `d=1` oder `d=2` nur die Produktregel) und `python3 -I konst42.py` (Programm 2, unter einer Sekunde). Python 3.13, nur Standardbibliothek, Seed 1.

### Ausgabe Programm 1 (gekürzt auf je eine Zeile pro Fall)

```
q=2 standard m=3           r= 24 u rational: frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 4096: 0} d=0 chain=[0, 0, 0] rho=3 l=9 t=0 kappa=0 cost1=0
q=2 standard m=3           r= 24 u generic : frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 4096: 0} d=0 chain=[0, 0, 0] rho=3 l=9 t=0 kappa=0 cost1=0
q=2 standard m=3           CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 0, 2: 0, 3: 0, 4: 0, 4096: 0}
q=2 strassen m=4           r= 28 u rational: frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 4096: 0} d=0 chain=[0, 0, 0] rho=4 l=8 t=4 kappa=0 cost1=0
q=2 strassen m=4           r= 28 u generic : frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 4096: 0} d=0 chain=[0, 0, 0] rho=4 l=8 t=4 kappa=0 cost1=0
q=2 strassen m=4           CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 0, 2: 0, 3: 0, 4: 0, 4096: 0}
q=2 product rule d=1 m=8   r=104 u rational: frob=True brent_q=True Z_j={1: 1, 2: 0, 3: 0, 4: 0, 4096: 1} d=1 chain=[1, 0, 0] rho=7 l=18 t=3 kappa=0 cost1=1
q=2 product rule d=1 m=8   r=104 u generic : frob=True brent_q=True Z_j={1: 1, 2: 0, 3: 0, 4: 0, 4096: 1} d=1 chain=[1, 0, 0] rho=7 l=18 t=3 kappa=0 cost1=1
q=2 product rule d=1 m=8   CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 1, 2: 0, 3: 0, 4: 0, 4096: 1}
q=3 standard m=3           r= 24 u rational: frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 0} d=0 chain=[0, 0, 0, 0] rho=3 l=9 t=0 kappa=0 cost1=0
q=3 standard m=3           r= 24 u generic : frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 0} d=0 chain=[0, 0, 0, 0] rho=3 l=9 t=0 kappa=0 cost1=0
q=3 standard m=3           CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 0}
q=3 strassen m=4           r= 28 u rational: frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 0} d=0 chain=[0, 0, 0, 0] rho=4 l=8 t=4 kappa=0 cost1=0
q=3 strassen m=4           r= 28 u generic : frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 0} d=0 chain=[0, 0, 0, 0] rho=4 l=8 t=4 kappa=0 cost1=0
q=3 strassen m=4           CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 0, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 0}
q=3 product rule d=1 m=8   r=104 u rational: frob=True brent_q=True Z_j={1: 1, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 1} d=1 chain=[1, 0, 0, 0] rho=7 l=18 t=3 kappa=0 cost1=1
q=3 product rule d=1 m=8   r=104 u generic : frob=True brent_q=True Z_j={1: 1, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 1} d=1 chain=[1, 0, 0, 0] rho=7 l=18 t=3 kappa=0 cost1=1
q=3 product rule d=1 m=8   CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 1, 2: 0, 3: 0, 4: 0, 6: 0, 9: 0, 729: 1}
q=3 product rule d=2 m=36  r=384 u rational: frob=True brent_q=True Z_j={1: 8, 2: 1, 3: 0, 4: 0, 6: 0, 9: 0, 729: 8} d=8 chain=[8, 1, 0, 0] rho=28 l=64 t=20 kappa=0 cost1=7
q=3 product rule d=2 m=36  r=384 u generic : frob=True brent_q=True Z_j={1: 8, 2: 1, 3: 0, 4: 0, 6: 0, 9: 0, 729: 8} d=8 chain=[8, 1, 0, 0] rho=28 l=64 t=20 kappa=0 cost1=7
q=3 product rule d=2 m=36  CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 8, 2: 1, 3: 0, 4: 0, 6: 0, 9: 0, 729: 8}
q=4 standard m=3           r= 24 u rational: frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 8: 0, 16: 0, 4096: 0} d=0 chain=[0, 0, 0, 0, 0] rho=3 l=9 t=0 kappa=0 cost1=0
q=4 standard m=3           r= 24 u generic : frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 8: 0, 16: 0, 4096: 0} d=0 chain=[0, 0, 0, 0, 0] rho=3 l=9 t=0 kappa=0 cost1=0
q=4 standard m=3           CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 8: 0, 16: 0, 4096: 0}
q=4 strassen m=4           r= 28 u rational: frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 8: 0, 16: 0, 4096: 0} d=0 chain=[0, 0, 0, 0, 0] rho=4 l=8 t=4 kappa=0 cost1=0
q=4 strassen m=4           r= 28 u generic : frob=True brent_q=True Z_j={1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 8: 0, 16: 0, 4096: 0} d=0 chain=[0, 0, 0, 0, 0] rho=4 l=8 t=4 kappa=0 cost1=0
q=4 strassen m=4           CONTROL coefficients outside F_q: frob=False brent_q=False Z_j={1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 8: 0, 16: 0, 4096: 0}
```

Spalten: `frob` Frobenius-Identität für alle j, `brent_q` getwistete Brent-Gleichung, `Z_j` die Dimensionen dim Z_j, `d` = dim D, `chain` = (dim D_0, …, dim D_q) für festes u, `cost1` = codim_D D_1. ρ ist an drei Zufallsrichtungen bestimmt.

### frob42.py

```python
#!/usr/bin/env python3
# Exact checks for the Frobenius step in the <4,2,m> four-branch.
# Field E = GF(p^k) contains F_q; z in E \ F_q plays the transcendental z.
import random, itertools, sys

class GF:
    def __init__(self, p, k):
        self.p, self.k, self.size = p, k, p ** k
        # find a primitive polynomial by brute force
        for tail in itertools.product(range(p), repeat=k):
            poly = list(tail) + [1]            # coefficients c_0..c_{k-1}, monic
            if poly[0] == 0: continue
            exp, x = [], 1
            ok = True
            for i in range(self.size - 1):
                exp.append(x)
                x = self._mulx(x, poly)
                if x == 1 and i < self.size - 2: ok = False; break
            if ok and x == 1 and len(set(exp)) == self.size - 1:
                break
        self.exp = exp + exp
        self.log = {v: i for i, v in enumerate(exp)}
        if p == 2:
            self.addt = None
        else:
            self.addt = [[self._add(a, b) for b in range(self.size)] for a in range(self.size)]
            self.negt = [self._neg(a) for a in range(self.size)]
    def _digits(self, a):
        d = []
        for _ in range(self.k): d.append(a % self.p); a //= self.p
        return d
    def _from(self, d):
        a = 0
        for c in reversed(d): a = a * self.p + c
        return a
    def _add(self, a, b):
        return self._from([(x + y) % self.p for x, y in zip(self._digits(a), self._digits(b))])
    def _neg(self, a):
        return self._from([(-x) % self.p for x in self._digits(a)])
    def _mulx(self, a, poly):
        d = [0] + self._digits(a)
        top = d.pop()
        d = [(d[i] - top * poly[i]) % self.p for i in range(self.k)]
        return self._from(d)
    def add(self, a, b): return a ^ b if self.p == 2 else self.addt[a][b]
    def neg(self, a): return a if self.p == 2 else self.negt[a]
    def sub(self, a, b): return self.add(a, self.neg(b))
    def mul(self, a, b):
        if a == 0 or b == 0: return 0
        return self.exp[self.log[a] + self.log[b]]
    def inv(self, a): return self.exp[(self.size - 1 - self.log[a]) % (self.size - 1)]
    def pw(self, a, e):
        if e == 0: return 1
        if a == 0: return 0
        return self.exp[(self.log[a] * e) % (self.size - 1)]
    def from_int(self, c):   # prime field element
        c %= self.p
        return c
    def subfield(self, q):
        return [x for x in range(self.size) if self.pw(x, q) == x]

def rank(E, M):
    M = [row[:] for row in M]
    if not M: return 0
    r = 0; rows, cols = len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        iv = E.inv(M[r][c]); M[r] = [E.mul(iv, x) for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]:
                f = M[i][c]
                M[i] = [E.sub(x, E.mul(f, y)) for x, y in zip(M[i], M[r])]
        r += 1
        if r == rows: break
    return r

def kernel(E, M, ncols):
    """basis of right kernel (list of vectors)"""
    A = [row[:] for row in M]; piv = []; r = 0; rows = len(A)
    for c in range(ncols):
        pr = next((i for i in range(r, rows) if A[i][c]), None)
        if pr is None: continue
        A[r], A[pr] = A[pr], A[r]
        iv = E.inv(A[r][c]); A[r] = [E.mul(iv, x) for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [E.sub(x, E.mul(f, y)) for x, y in zip(A[i], A[r])]
        piv.append(c); r += 1
        if r == rows: break
    free = [c for c in range(ncols) if c not in piv]
    B = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for i, c in enumerate(piv): v[c] = E.neg(A[i][f])
        B.append(v)
    return B

def matinv(E, M):
    n = len(M)
    A = [M[i][:] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next((i for i in range(c, n) if A[i][c]), None)
        if piv is None: return None
        A[c], A[piv] = A[piv], A[c]
        iv = E.inv(A[c][c]); A[c] = [E.mul(iv, x) for x in A[c]]
        for i in range(n):
            if i != c and A[i][c]:
                f = A[i][c]; A[i] = [E.sub(x, E.mul(f, y)) for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]

def matmul(E, A, B):
    return [[_dot(E, A[i], [B[k][j] for k in range(len(B))]) for j in range(len(B[0]))] for i in range(len(A))]

def _dot(E, a, b):
    s = 0
    for x, y in zip(a, b):
        if x and y: s = E.add(s, E.mul(x, y))
    return s

def transpose(M): return [list(r) for r in zip(*M)]

# ---------------- decompositions: terms (A_j n x 2, Bf_j 2 x m, C_j n x m) ----------------
N = 4

def zero(r, c): return [[0] * c for _ in range(r)]

def standard(E, m):
    T = []
    for i in range(N):
        for k in range(2):
            for s in range(m):
                A = zero(N, 2); A[i][k] = 1
                B = zero(2, m); B[k][s] = 1
                C = zero(N, m); C[i][s] = 1
                T.append((A, B, C))
    return T

def strassen(E, m):
    assert m % 2 == 0
    one, mo = 1, E.neg(1)
    # (coeffs on A11,A12,A21,A22), (coeffs on B11,B12,B21,B22), (coeffs on C11,C12,C21,C22)
    S = [((1,0,0,1),(1,0,0,1),(1,0,0,1)),
         ((0,0,1,1),(1,0,0,0),(0,0,1,-1)),
         ((1,0,0,0),(0,1,0,-1),(0,1,0,1)),
         ((0,0,0,1),(-1,0,1,0),(1,0,1,0)),
         ((1,1,0,0),(0,0,0,1),(-1,1,0,0)),
         ((-1,0,1,0),(1,1,0,0),(0,0,0,1)),
         ((0,1,0,-1),(0,0,1,1),(1,0,0,0))]
    pos = [(0,0),(0,1),(1,0),(1,1)]
    T = []
    for rb in range(2):
        for cb in range(m // 2):
            for a, b, c in S:
                A = zero(N, 2); B = zero(2, m); C = zero(N, m)
                for (i, k), x in zip(pos, a): A[2*rb+i][k] = E.from_int(x)
                for (k, s), x in zip(pos, b): B[k][2*cb+s] = E.from_int(x)
                for (i, s), x in zip(pos, c): C[2*rb+i][2*cb+s] = E.from_int(x)
                T.append((A, B, C))
    return T

def product_rule(E, q, d=1):
    """Astra section 1 with n = 4 over F_q (q prime): m = N_d, r = 2*N_{d+1} + 4*N_d."""
    assert q == E.p and d + 1 <= q
    nv = 2 * N; var = [(i, k) for i in range(N) for k in range(2)]
    def monos(e):
        return [tuple(sum(1 for x in c if x == v) for v in range(nv))
                for c in itertools.combinations_with_replacement(range(nv), e)]
    def ev(pt, mo):
        x = 1
        for v, a in enumerate(mo):
            if a: x = E.mul(x, E.pw(pt[v], a))
        return x
    def interp(e):
        ms = monos(e); pts, rows = [], []
        allpts = list(itertools.product(range(q), repeat=nv)); random.shuffle(allpts)
        for pt in allpts:
            row = [ev(pt, mo) for mo in ms]
            if rank(E, rows + [row]) > len(rows):
                rows.append(row); pts.append(pt)
                if len(rows) == len(ms): break
        assert len(rows) == len(ms)
        return ms, pts, matinv(E, rows)
    def deriv(mo, v):               # d/dX_v X^mo = (coef, monomial)
        if mo[v] == 0: return 0, None
        m2 = list(mo); m2[v] -= 1
        return E.from_int(mo[v]), tuple(m2)
    md, pd, Vd = interp(d)
    mh, ph, Vh = interp(d + 1)
    m = len(md); idx = {mo: i for i, mo in enumerate(md)}
    T = []
    for k in range(2):
        for j, pt in enumerate(ph):
            A = zero(N, 2)
            for v, (i, kk) in enumerate(var): A[i][kk] = E.from_int(pt[v])
            B = zero(2, m)
            for s, mo in enumerate(md): B[k][s] = ev(pt, mo)
            C = zero(N, m)
            for mi, mo in enumerate(mh):
                c = Vh[mi][j]
                if not c: continue
                for i in range(N):
                    cf, m2 = deriv(mo, var.index((i, k)))
                    if cf: C[i][idx[m2]] = E.add(C[i][idx[m2]], E.mul(cf, c))
            T.append((A, B, C))
    for i in range(N):
        for j, pt in enumerate(pd):
            A = zero(N, 2)
            for v, (ii, kk) in enumerate(var): A[ii][kk] = E.from_int(pt[v])
            B = zero(2, m)
            for s, mo in enumerate(md):
                for k in range(2):
                    cf, m2 = deriv(mo, var.index((i, k)))
                    if cf: B[k][s] = E.mul(cf, ev(pt, m2))
            C = zero(N, m)
            for mi, mo in enumerate(md):
                c = Vd[mi][j]
                if c: C[i][mi] = E.neg(c)
            T.append((A, B, C))
    return T, m

def brent_ok(E, T, m):
    if len(T) > 120: return brent_rand(E, T, m)
    # sum_j A_j[i,k] B_j[k',s] C_j = delta_{kk'} E_{is}
    for i in range(N):
        for k in range(2):
            for k2 in range(2):
                for s in range(m):
                    acc = zero(N, m)
                    for A, B, C in T:
                        c = E.mul(A[i][k], B[k2][s])
                        if c:
                            for a in range(N):
                                for b in range(m):
                                    if C[a][b]: acc[a][b] = E.add(acc[a][b], E.mul(c, C[a][b]))
                    for a in range(N):
                        for b in range(m):
                            want = 1 if (k == k2 and a == i and b == s) else 0
                            if acc[a][b] != want: return False
    return True

def brent_rand(E, T, m, tests=4):
    for _ in range(tests):
        X = [[random.randrange(E.size) for _ in range(2)] for _ in range(N)]
        Bm = [[random.randrange(E.size) for _ in range(m)] for _ in range(2)]
        acc = zero(N, m)
        for A, B, C in T:
            c = E.mul(sum_(E, [E.mul(A[i][k], X[i][k]) for i in range(N) for k in range(2)]),
                      sum_(E, [E.mul(B[k][s], Bm[k][s]) for k in range(2) for s in range(m)]))
            if c:
                for a in range(N):
                    for b in range(m):
                        if C[a][b]: acc[a][b] = E.add(acc[a][b], E.mul(c, C[a][b]))
        if acc != matmul(E, X, Bm): return False
    return True

def sum_(E, xs):
    s = 0
    for x in xs: s = E.add(s, x)
    return s

def twist(E, T, m, sub):
    """random P in GL_4, Q in GL_2, R in GL_m with entries in `sub`."""
    def rnd_inv(n):
        while True:
            M = [[random.choice(sub) for _ in range(n)] for _ in range(n)]
            Mi = matinv(E, M)
            if Mi: return M, Mi
    P, Pi = rnd_inv(N); Q, Qi = rnd_inv(2); R, Ri = rnd_inv(m)
    out = []
    for A, B, C in T:
        A2 = matmul(E, matmul(E, transpose(P), A), transpose(Q))
        B2 = matmul(E, matmul(E, transpose(Qi), B), transpose(R))
        C2 = matmul(E, matmul(E, Pi, C), Ri)
        out.append((A2, B2, C2))
    return out

# ---------------- analysis ----------------
def analyse(E, q, T, m, label, rational_u=True, trials=2):
    Fq = E.subfield(q)
    res = []
    for _ in range(trials):
        while True:
            z = random.randrange(E.size)
            if E.pw(z, q) != z: break
        iota = [1, z]; iq = [1, E.pw(z, q)]; y = [E.neg(z), 1]
        def lam(v, A, io):          # v^T A io
            return _dot(E, [_dot(E, A[i], io) for i in range(N)], v)
        def beta(B, b):             # beta(y b^T)
            return _dot(E, [_dot(E, [B[0][s], B[1][s]], y) for s in range(m)], b)
        while True:
            v0 = [random.randrange(E.size) for _ in range(N)]
            den = [lam(v0, A, iota) for A, _, _ in T]
            if all(den): break
        while True:
            u = [random.choice(Fq) for _ in range(N)] if rational_u else [random.randrange(E.size) for _ in range(N)]
            if rank(E, [u, v0]) == 2: break
        ycol = [[_dot(E, [B[0][s], B[1][s]], y) for s in range(m)] for _, B, _ in T]
        def fmat(v):
            return [[E.mul(lam(v, A, iota), x) for x in ycol[j]] for j, (A, _, _) in enumerate(T)]
        M0 = fmat(v0)
        assert rank(E, M0) == m, "f_v0 not injective"
        t = [E.mul(lam(u, A, iota), E.inv(den[j])) for j, (A, _, _) in enumerate(T)]
        # (a) Frobenius identity on every coordinate
        uq = [E.pw(x, q) for x in u]; v0q = [E.pw(x, q) for x in v0]
        frob = all(E.pw(lam(u, A, iota), q) == lam(uq, A, iq) and E.pw(lam(v0, A, iota), q) == lam(v0q, A, iq)
                   for A, _, _ in T)
        # (b) unnormalised Brent: W(diag((v^T A iota)^q) beta(y b^T)) = (z^q - z) v^[q] (x) b
        fac = E.sub(E.pw(z, q), z)
        brentq = True
        for v, vq in ((u, uq), (v0, v0q)):
            b = [random.randrange(E.size) for _ in range(m)]
            acc = zero(N, m)
            for j, (A, B, C) in enumerate(T):
                c = E.mul(E.pw(lam(v, A, iota), q), beta(B, b))
                if c:
                    for a in range(N):
                        for s in range(m):
                            if C[a][s]: acc[a][s] = E.add(acc[a][s], E.mul(c, C[a][s]))
            want = [[E.mul(fac, E.mul(vq[a], b[s])) for s in range(m)] for a in range(N)]
            brentq &= (acc == want)
        # (c) Z_j = {b : T_u^j f_v0 b in J}, dim = 2m - rank[M_j | M0]
        zdims = {}
        for j in sorted(set([1, 2, 3, q - 1, q, q + 1, 2 * q, q * q, E.size]) - {0}):
            Mj = [[E.mul(E.pw(t[r], j), x) for x in M0[r]] for r in range(len(T))]
            zdims[j] = 2 * m - rank(E, [Mj[r] + M0[r] for r in range(len(T))])
        # (d) D, E_u, the chain D_k for fixed u; rho, l, t, kappa
        es = [[1 if i == a else 0 for i in range(N)] for a in range(N)]
        Fe = [fmat(e) for e in es]
        # unknowns (b, c_1..c_4): Fe[a] b - M0 c_a = 0
        rr = len(T); big = []
        for a in range(N):
            for r in range(rr):
                row = [0] * (5 * m)
                for s in range(m): row[s] = Fe[a][r][s]; row[(a + 1) * m + s] = E.neg(M0[r][s])
                big.append(row)
        K = kernel(E, big, 5 * m)
        Dbas = [v[:m] for v in K]
        d = rank(E, Dbas) if Dbas else 0
        # E_u on D: f_u(b) = f_v0(c)
        Mu = fmat(u)
        def Eu(b):
            rhs = [_dot(E, Mu[r], b) for r in range(rr)]
            sys_ = [M0[r] + [rhs[r]] for r in range(rr)]
            kk = kernel(E, sys_, m + 1)
            sol = [v for v in kk if v[m]]
            if not sol: return None
            v = sol[0]; iv = E.inv(v[m])
            return [E.neg(E.mul(iv, x)) for x in v[:m]]
        chain = [d]
        cur = Dbas[:]                     # basis of D_k (vectors b), with images E_u^k b
        imgs = cur[:]
        def in_D(w):
            return rank(E, Dbas + [w]) == d
        for k in range(1, q + 1):
            if not cur: chain.append(0); continue
            # D_k = {b in D_{k-1} : E_u^k b in D}; parametrise b = sum c_i cur_i
            nxt = [Eu(w) for w in imgs]
            assert all(x is not None for x in nxt)
            # condition: sum c_i nxt_i in span(D): kernel of [nxt^T | -Dbas^T]
            cols = len(cur) + len(Dbas)
            Mx = [[nxt[i][s] for i in range(len(cur))] + [E.neg(Dbas[i][s]) for i in range(len(Dbas))] for s in range(m)]
            kk = kernel(E, Mx, cols) if Mx else []
            newcur, newimg = [], []
            for v in kk:
                c = v[:len(cur)]
                if not any(c): continue
                newcur.append([_dot(E, c, [w[s] for w in cur]) for s in range(m)])
                newimg.append([_dot(E, c, [w[s] for w in nxt]) for s in range(m)])
            rk_ = rank(E, newcur) if newcur else 0
            # reduce to a basis
            bas, bimg = [], []
            for w, im in zip(newcur, newimg):
                if rank(E, bas + [w]) > len(bas): bas.append(w); bimg.append(im)
            cur, imgs = bas, bimg
            chain.append(len(cur))
        # rho, l, t, kappa from a random basis v1 (max rank), v2, v3 completing v0
        def Fmod(v):  # F_v = f_v mod J : rank of [f_v | M0] - m
            Mv = fmat(v)
            return Mv, rank(E, [Mv[r] + M0[r] for r in range(rr)]) - m
        vs = [[random.randrange(E.size) for _ in range(N)] for _ in range(3)]
        mats = [Fmod(v) for v in vs]
        rho = max(x[1] for x in mats)
        l = rank(E, [mats[0][0][r] + mats[1][0][r] + mats[2][0][r] + M0[r] for r in range(rr)]) - m
        tt = 3 * rho - l; kap = (m - rho) - d
        # one-step cost for fixed u: codim_D {c in D: E_u c in D}
        cost = (chain[0] - chain[1]) if d else 0
        res.append(dict(frob=frob, brentq=brentq, zdims=zdims, d=d, chain=chain, rho=rho, l=l, t=tt,
                        kappa=kap, cost=cost))
    return res

def main():
    random.seed(1)
    only = sys.argv[1] if len(sys.argv) > 1 else None
    fields = {2: GF(2, 12), 3: GF(3, 6)}
    for q, p in ((2, 2), (3, 3), (4, 2)):
        E = fields[p]; Fq = E.subfield(q)
        cases = [("standard m=3", standard(E, 3), 3), ("strassen m=4", strassen(E, 4), 4)]
        if q == p:
            T, m = product_rule(E, q, 1); cases.append(("product rule d=1 m=8", T, m))
            if q == 3:
                T, m = product_rule(E, q, 2); cases.append(("product rule d=2 m=36", T, m))
        for label, T, m in cases:
            if only and only not in label: continue
            assert brent_ok(E, T, m), label
            Tt = twist(E, T, m, Fq)
            assert brent_ok(E, Tt, m), label + " twisted"
            for ru in (True, False):
                for r in analyse(E, q, Tt, m, label, rational_u=ru):
                    print(f"q={q} {label:22s} r={len(Tt):3d} u {'rational' if ru else 'generic '}: "
                          f"frob={r['frob']} brent_q={r['brentq']} Z_j={r['zdims']} "
                          f"d={r['d']} chain={r['chain']} rho={r['rho']} l={r['l']} t={r['t']} "
                          f"kappa={r['kappa']} cost1={r['cost']}")
            # control: same decomposition twisted by P over E (coefficients not in F_q)
            Tc = twist(E, T, m, list(range(E.size)))
            assert brent_ok(E, Tc, m)
            for r in analyse(E, q, Tc, m, label, rational_u=True, trials=1):
                print(f"q={q} {label:22s} CONTROL coefficients outside F_q: frob={r['frob']} "
                      f"brent_q={r['brentq']} Z_j={r['zdims']}")
            sys.stdout.flush()

if __name__ == "__main__":
    main()
```

### Ausgabe Programm 2

```
q=  2  4/(27q-1)=    4/53 = 0.07547   old 4/(27(q^2+q)-1)=0.024845   c5=0.112903 c6=0.142857 c7=0.162730   new>c5:False new>c6:False new>c7:False
q=  3  4/(27q-1)=    1/20 = 0.05000   old 4/(27(q^2+q)-1)=0.012384   c5=0.053719 c6=0.065934 c7=0.073803   new>c5:False new>c6:False new>c7:False
q=  4  4/(27q-1)=   4/107 = 0.03738   old 4/(27(q^2+q)-1)=0.007421   c5=0.030792 c6=0.037363 c7=0.041629   new>c5:True new>c6:True new>c7:False
q=  5  4/(27q-1)=    2/67 = 0.02985   old 4/(27(q^2+q)-1)=0.004944   c5=0.019846 c6=0.023963 c7=0.026658   new>c5:True new>c6:True new>c7:True
q=  7  4/(27q-1)=    1/47 = 0.02128   old 4/(27(q^2+q)-1)=0.002647   c5=0.010175 c6=0.012240 c7=0.013605   new>c5:True new>c6:True new>c7:True
q=  8  4/(27q-1)=   4/215 = 0.01860   old 4/(27(q^2+q)-1)=0.002059   c5=0.007797 c6=0.009373 c7=0.010416   new>c5:True new>c6:True new>c7:True
q=  9  4/(27q-1)=   2/121 = 0.01653   old 4/(27(q^2+q)-1)=0.001647   c5=0.006164 c6=0.007406 c7=0.008230   new>c5:True new>c6:True new>c7:True
q= 11  4/(27q-1)=    1/74 = 0.01351   old 4/(27(q^2+q)-1)=0.001123   c5=0.004129 c6=0.004958 c7=0.005510   new>c5:True new>c6:True new>c7:True
q= 13  4/(27q-1)=   2/175 = 0.01143   old 4/(27(q^2+q)-1)=0.000814   c5=0.002957 c6=0.003550 c7=0.003945   new>c5:True new>c6:True new>c7:True
q= 16  4/(27q-1)=   4/431 = 0.00928   old 4/(27(q^2+q)-1)=0.000545   c5=0.001953 c6=0.002344 c7=0.002604   new>c5:True new>c6:True new>c7:True
q= 25  4/(27q-1)=   2/337 = 0.00593   old 4/(27(q^2+q)-1)=0.000228   c5=0.000800 c6=0.000960 c7=0.001067   new>c5:True new>c6:True new>c7:True
q= 27  4/(27q-1)=   1/182 = 0.00549   old 4/(27(q^2+q)-1)=0.000196   c5=0.000686 c6=0.000823 c7=0.000914   new>c5:True new>c6:True new>c7:True
q= 32  4/(27q-1)=   4/863 = 0.00463   old 4/(27(q^2+q)-1)=0.000140   c5=0.000488 c6=0.000586 c7=0.000651   new>c5:True new>c6:True new>c7:True
q= 49  4/(27q-1)=   2/661 = 0.00303   old 4/(27(q^2+q)-1)=0.000060   c5=0.000208 c6=0.000250 c7=0.000278   new>c5:True new>c6:True new>c7:True
q= 64  4/(27q-1)=  4/1727 = 0.00232   old 4/(27(q^2+q)-1)=0.000036   c5=0.000122 c6=0.000146 c7=0.000163   new>c5:True new>c6:True new>c7:True
q= 81  4/(27q-1)=  2/1093 = 0.00183   old 4/(27(q^2+q)-1)=0.000022   c5=0.000076 c6=0.000091 c7=0.000102   new>c5:True new>c6:True new>c7:True
q=125  4/(27q-1)=  2/1687 = 0.00119   old 4/(27(q^2+q)-1)=0.000009   c5=0.000032 c6=0.000038 c7=0.000043   new>c5:True new>c6:True new>c7:True
q=128  4/(27q-1)=  4/3455 = 0.00116   old 4/(27(q^2+q)-1)=0.000009   c5=0.000031 c6=0.000037 c7=0.000041   new>c5:True new>c6:True new>c7:True
q=243  4/(27q-1)=  1/1640 = 0.00061   old 4/(27(q^2+q)-1)=0.000002   c5=0.000008 c6=0.000010 c7=0.000011   new>c5:True new>c6:True new>c7:True
q=256  4/(27q-1)=  4/6911 = 0.00058   old 4/(27(q^2+q)-1)=0.000002   c5=0.000008 c6=0.000009 c7=0.000010   new>c5:True new>c6:True new>c7:True
q=2: 27q-1 = 53  old denominator 27*6-1 = 161
n=4: upper extra (4n-2)/q, ratio to lower extra 4/(27q-1) -> 94.5 for large q
n=5: upper extra (4n-2)/q, ratio to lower extra 4/(27q-1) -> 121.5 for large q
n=6: upper extra (4n-2)/q, ratio to lower extra 4/(27q-1) -> 148.5 for large q
all identities: True
```

### konst42.py

```python
#!/usr/bin/env python3
# Exact constants for check points 3 and 4 (fractions).
from fractions import Fraction as Fr

def lp_max(q):
    # max of (3q-1)/2 t + 3q kappa  s.t. 0 <= kappa <= t, t + kappa <= 6 (e = 1); vertices of the polygon
    verts = [(Fr(0), Fr(0)), (Fr(6), Fr(0)), (Fr(3), Fr(3))]
    return max(Fr(3*q - 1, 2) * t + 3*q * k for t, k in verts), verts

def c_n(n, q):
    return Fr(n - 3, n - 1) * Fr(q**(n - 2) - 1, q**n - 1)

ok = True
for q in [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27, 32, 49, 64, 81, 125, 128, 243, 256]:
    best, verts = lp_max(q)
    # 2m <= e + best*e  ->  2m <= (27q-1)/2 e
    ok &= (1 + best == Fr(27*q - 1, 2))
    # substitute d <= (q-1)(t/2+kappa) into e + t + 3d + 3kappa
    for t, k in verts:
        ok &= (t + 3*(q - 1)*(t/2 + k) + 3*k == Fr(3*q - 1, 2)*t + 3*q*k)
    new, old = Fr(4, 27*q - 1), Fr(4, 27*(q*q + q) - 1)
    ok &= new > old
    print(f"q={q:3d}  4/(27q-1)={str(new):>8s} = {float(new):.5f}   old 4/(27(q^2+q)-1)={float(old):.6f}"
          f"   c5={float(c_n(5,q)):.6f} c6={float(c_n(6,q)):.6f} c7={float(c_n(7,q)):.6f}"
          f"   new>c5:{new > c_n(5,q)} new>c6:{new > c_n(6,q)} new>c7:{new > c_n(7,q)}")
print("q=2: 27q-1 =", 27*2 - 1, " old denominator 27*6-1 =", 27*6 - 1)
# Astra upper bound over F_q for <n,2,m>, d = q-1: r/m = n + 2 + (4n-2)/q
for n in (4, 5, 6):
    print(f"n={n}: upper extra (4n-2)/q, ratio to lower extra 4/(27q-1) -> {(4*n-2)*27/4} for large q")
print("all identities:", ok)
```
