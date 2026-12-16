Außerhalb der Stufen, ungeprüft, kein Status.

# Röntgenbild der Pappus-Verfahren und Abstiegstest nach m = 12

Auftrag: `erkundung/char2-allgemein/auftrag-opus-roentgen-pappus.md`, mit Zusatz „Ziel 5“ aus dem Begleitchat. Lesestand: `752e665d80c41a2fba685e9c1ccd03deacb81453` auf `main`, der erste Commit, der die Auftragsdatei enthält. Gerechnet wurde auf dem Stand `2b786f7`. Die Datendateien unter `erkundung/steigung-fuenf/pappus/` sind zwischen den beiden Ständen unverändert.

Gelesen habe ich `CLAUDE.md`, den Auftrag, `chatgpt-m10-12-quotientenangriff.md` (im Folgenden „Sol“), §0 von `chatgpt-restprofile-9-11.md`, den Prüfer `erkundung/steigung-fuenf/pappus/begleitchat-pruefung-json.py` und die JSON-Dateien. `chatgpt-m12-defektreduktion.md` habe ich nur nach Überschriften durchsucht. Gebraucht habe ich daraus nichts. Mir wurde nichts eingeblendet außer `CLAUDE.md` und der Auftragsnachricht.

Alle Rechnungen sind exakt. Es gibt keine Gleitkommazahlen und keine Stichproben, außer wo es ausdrücklich steht. Programme, Ausgaben und das eine abgelegte Verfahren liegen unter `erkundung/char2-allgemein/opus-roentgen-pappus/`. Jede Rechnung lief in höchstens etwa zehn Minuten.

## Ergebnis in Kürze

1. **Lemma 1** stimmt für die Kodierung der Daten. Die Abbildung der JSON-Felder auf w steht in §1. Ich habe den Beweis nachvollzogen und die Aussage konstruktiv getestet: 763 projizierte Verfahren wurden ausgebaut und exakt geprüft, jedes hat genau r − 3 − d_G Produkte. Eine synthetische Probe mit d_G = 3 kam ebenfalls richtig heraus. Eine Feinheit: Lemma 1 gilt mit dim M an Stelle von r. In allen Dateien ist dim M = r.
2. **Positivkontrolle:** Bei m = 14, 15, 16 über GF(3) und bei der GF(2)-Datei für m = 16 hat **keine Linie d_G ≥ 2**. Überall ist das Maximum 1. Das projizierte Verfahren für m − 1 hat deshalb nie weniger als 5(m − 1) Produkte. Die bekannten Werte 64, 69 und 74 entstehen nicht durch Projektion entlang einer Linie. Das widerspricht Lemma 1 nicht.
3. **Abstieg nach m = 12:** **kein Kandidat**.
   - 64er-Verfahren, alle Linien: über GF(3) (797 161 Linien) und GF(4) (22 369 621 Linien) ist d_G ≤ 1.
   - 69er-Verfahren, Ebenen: über GF(3) und GF(4) hat keine Ebene d_G ≥ 4.
   - 74er-Verfahren, dreidimensionale G: über GF(3) und GF(4) hat kein G d_G ≥ 6.
   - Für j = 2, 3 ist die Rechnung durch den Filter (F) vollständig, nicht stichprobenartig. Sie stützt sich zusätzlich auf (P2) aus Sol §3.2. Den Beweis habe ich nachgerechnet, aber nicht maschinell geprüft. Siehe §3.
   - Ein Verfahren mit 59 Produkten wurde nicht gefunden. Der gescheiterte Ansatz steht in `versuche/V-QA1-pappus-quotientenabstieg.md`.
4. **Röntgenbild des 64er-Verfahrens** in einem zulässigen Rahmen: dim B = 25, dim V₁ = 25, g = 0, n_H = 3, k = 9, L = 18, h* = 5, s = 0. Das ist ein **A-Profil mit L = 18** im Sinne von Sol §4. Der kanonische Quotient G₀ = ker χ hat dim K_{G₀} = 7 = 2j − 1, d_{G₀} = 3 und δ_{G₀} = 4. Er liefert 49 Produkte für m = 9. Über alle Linien ist d_G = 0, außer bei 109 Linien mit d_G = 1.
5. **Ziel 5:** Die Rangverteilung ist (rk u, rk v, rk w) = (1,1,2): 4, (1,1,3): 46, (2,2,3): 14. Im zulässigen Rahmen ist dim J·P_k = 13, 25, 39, 39 für k = 0, 1, 2, 3. In den Datenkoordinaten fallen die Werte ganz anders aus, siehe §5.

## 1. Lemma 1 und Kodierung

**Kodierung.** Der Prüfer `begleitchat-pruefung-json.py` liest ein Verfahren als

  Z[x][y] = Σ_t w_t[x][y] · ⟨u_t, X⟩ · ⟨v_t, Y⟩,  X ∈ F^{3×2}, Y ∈ F^{2×m}, Z = XY,

mit u_t ∈ F^{3×2}, v_t ∈ F^{2×m} und w_t ∈ F^{3×m}. Dabei ist w_t die Ausgabematrix aus der JSON-Datei, nicht der Vektor w aus Lemma 1. Es wird nichts transponiert.

Ich setze a = u_t[:,0] und b = u_t[:,1] als Spalten in A = F³, dazu p = v_t[0,:] und q = v_t[1,:] als Zeilen in U = F^m. Das Produkt ⟨u,X⟩⟨v,Y⟩ hat bei X_{ij}Y_{lk} den Koeffizienten u_{ij}v_{lk}. Nach dem mittleren Indexpaar (j,l) = (0,0), (0,1), (1,0), (1,1) geordnet ist das genau

  w = (a⊗p, a⊗q, b⊗p, b⊗q) ∈ E⁴, E = A⊗U.

Die Ausgabe Z_{xk} = X_{x0}Y_{0k} + X_{x1}Y_{1k} hat den Vektor (e,0,0,e) mit e = e_x⊗e_k, liegt also in D = ker ν. Brent ist genau die Aussage, dass jedes (e,0,0,e) die Kombination Σ_t w_t[x][k]·w(t) ist. Daraus folgt D ⊆ M. GF(4) ist kodiert durch 2 = X, 3 = X+1 und X² = X+1, als Bitpolynom (`ff.py`).

**Brent-Prüfung (`scheme.brent_ok`).** Geprüft wird die volle trilineare Identität Σ_t u_t[i][j] v_t[l][k] w_t[x][y] = [i=x][k=y][j=l] auf allen Indizes, also Tensorgleichheit. Ergebnis: 0 Abweichungen für alle neun benutzten Dateien (`brent_alle-ausgabe.txt`): GF(3) für m = 13 bis 16, GF(4) für m = 13 bis 15, dazu `-pappus` und GF(2) für m = 16. Gegenprobe: Ändert man einen einzigen Ausgabekoeffizienten, gibt es 18 Abweichungen (`kontrolle-ausgabe.txt`).

**Beweis.** Ich habe den Beweis von Sol §1 nachgerechnet und halte ihn für richtig.
- Π⁴ bildet M auf den Raum der projizierten Zeilen ab und D auf die Zieldiagonale D′. Π und ν kommutieren blockweise.
- Weil D′ ⊆ Π⁴(M) ist, gilt ker(ν|Π⁴M) = D′. Das Bild ist Π³(B) mit dim B − d_G, denn ker Π³ = E_G³.
- Also gilt dim Π⁴M = 3(m − j) + dim B − d_G. Eine Basis aus projizierten Produktzeilen hat genau diese Länge und spannt D′ auf.

**Ergänzung:** Allgemein gilt dim B = dim M − 3m und damit dim Π⁴M = dim M − 3j − d_G. Die Form „r − 3j − d_G“ braucht dim M = r. Das trifft in allen untersuchten Dateien zu: dim M = 64, 69, 74, 79 = r, dim B = 2m − 1.

**Unabhängigkeit vom Rahmen.** d_G hängt nicht von der Basis des mittleren Index ab. Die Gruppe GL₂ wirkt auf E⁴ und erhält D und E_G⁴. Das Urbild von E_G³ unter ν ist E_G⁴ + D, also ist d_G = dim(M ∩ (E_G⁴ + D)) − 3m. V₁ und g hängen dagegen vom Rahmen ab, siehe §4.

**Konstruktive Prüfung (`project.py`, `kontrolle.py`).** Für G wird Y = Y′·Ann gesetzt, wobei Ann die (m − j)×m-Matrix der Funktionale ist, die auf G verschwinden. Dann gilt v_t ↦ v_t Annᵀ. Danach wird gierig eine Basis aus den projizierten Zeilen gewählt, und die neuen Ausgaben ergeben sich durch Lösen der Zielvektoren in dieser Basis. Anschließend folgt eine exakte Brent-Prüfung. Ergebnisse:
- Alle Linien mit d_G = 1 wurden so ausgebaut, und zwar über GF(3) bei m = 13, 14, 15, 16 (109, 95, 225 und 253 Linien) und über GF(2) bei m = 16 (81 Linien). Jedes dieser Verfahren besteht die Prüfung. Jedes hat genau r − 4 Produkte, also 60, 65, 70, 75 und 75.
- Synthetische Probe mit d_G = 3: Das 64er-Verfahren wird um eine naive vierzehnte Spalte mit 6 Produkten erweitert, r = 70. Der Linienscan findet genau eine Linie mit d_G = 3, nämlich G = e₁₄. Der Ausbau liefert 64 Produkte und besteht die Prüfung. Der Scan erkennt also d_G ≥ 2, wenn es vorkommt.
- Unabhängige Gegenprobe mit dem Repo-Prüfer: Das Verfahren aus der Linie g = e₁₃ beim 64er-Verfahren ist als `3x2x12-r60-gf3-projektion.json` abgelegt. `begleitchat-pruefung-json.py` meldet 144 Einheitspaare und 200 Zufallsproben, jeweils ohne Fehler, und 5m − r = 0 (`beispiel-ausgabe.txt`).

## 2. Positivkontrolle: Linien bei m = 14, 15, 16

**Methode (`lines.py`), exakt und vollständig.** Ein Vektor x⊗g liegt in B, mit x ∈ F⁹ = A³ und g ∈ U.
- Für jedes projektive x berechne ich den Unterraum U_x = {u : x⊗u ∈ B}. Das ist ein lineares System.
- Eine Linie hat d_G ≥ 1 genau dann, wenn g in einem U_x liegt. Für alle diese Linien rechne ich d_G = dim{x : x⊗g ∈ B} direkt aus. Alle übrigen Linien haben d_G = 0.
- Gegenprobe mit Sols zweiter Formel d_G = dim B − rk Π³(B): auf allen Linien mit d_G ≥ 1 und auf 200 Zufallslinien je Datei, 0 Abweichungen.

| Datei | Körper | m | r | Linien | d_G = 0 | d_G = 1 | d_G ≥ 2 |
|---|---|---:|---:|---:|---:|---:|---:|
| 3x2x13-r64-gf3-new | GF(3) | 13 | 64 | 797 161 | 797 052 | 109 | 0 |
| 3x2x13-r64-gf4-new | GF(4) | 13 | 64 | 22 369 621 | 22 369 431 | 190 | 0 |
| 3x2x14-r69-gf3-m7 | GF(3) | 14 | 69 | 2 391 484 | 2 391 389 | 95 | 0 |
| 3x2x14-r69-gf4-m7 | GF(4) | 14 | 69 | 89 478 485 | 89 478 323 | 162 | 0 |
| 3x2x15-r74-gf3 | GF(3) | 15 | 74 | 7 174 453 | 7 174 228 | 225 | 0 |
| 3x2x16-r79-gf3 | GF(3) | 16 | 79 | 21 523 360 | 21 523 107 | 253 | 0 |
| 3x2x16-r79-pappus | GF(3) | 16 | 79 | 21 523 360 | 21 523 107 | 253 | 0 |
| 3x2x16-r79-gf2 | GF(2) | 16 | 79 | 65 535 | 65 454 | 81 | 0 |

(Ausgaben: `lines-gf3-gf2-ausgabe.txt`, `lines-gf4-ausgabe.txt`.)

**Befund.** In keiner Datei gibt es eine Linie mit d_G ≥ 2. Der Ausbau nach Lemma 1 erreicht also nie die bekannten Zielwerte 64, 69 und 74, sondern bestenfalls 5(m − 1). Ein Widerspruch zu Lemma 1 ist das nicht: Lemma 1 sagt nur, wie viele Zeilen die Projektion übrig lässt. Dass die Pappus-Familie längs einer Spalte nicht „vererbt“, passt zu §4. Die Verfahren sind A-Profile mit L = 18, und für diesen Typ folgert Sol §4.1 schon aus der Prosa d_G ≤ 1 für jede Linie, allerdings dort bei m = 10. Wenn man §4.1 von m = 10 auf allgemeines m überträgt, was ich nicht geprüft habe, bestätigt die Rechnung die Aussage an den Daten. Für den GF(2)-Fall m = 16 ist der Rahmen ein anderer, siehe §4. Das Ergebnis d_G ≤ 1 gilt dort trotzdem.

## 3. Abstiegstest nach m = 12

### 3.1 Linien beim 64er-Verfahren

Gerechnet ist vollständig über GF(3) und GF(4), siehe die Tabelle in §2. Es gibt keine Linie mit d_G ≥ 2, also kein 59er-Verfahren auf diesem Weg. Die 109 Linien mit d_G = 1 über GF(3) liefern geprüfte Verfahren mit 60 Produkten bei m = 12.

### 3.2 Werkzeug für j = 2, 3 (`descent.py`)

Ich rechne im Rahmen s = 2, also mit a′ = a + 2b und q′ = q − 2p. Dort ist g = 0 (§4). Daraus folgt:

(i) **d_G ≤ dim K_G** mit K_G = V₁ ∩ (A⊗G). Bei g = 0 ist die Projektion von B auf den ersten Block injektiv, und B ∩ (A⊗G)³ landet in K_G. Das ist Sol (M) mit η_G = 0, braucht aber Lemma 2 nicht.

(ii) **Exakte Zerlegung.** Seien χ: U → A⊗B_H, G₀ = ker χ, D = G ∩ G₀, U_H = χ(G) und t = dim U_H. Dann gilt

  dim K_G = κ(D) + dim{ y ∈ Y_U : (id⊗σ)(y) ∈ V₁ + A⊗D }.

Dabei ist κ(D) = dim(V₁ ∩ A⊗D), Y = (id⊗χ)(V₁), Y_U = (A⊗U_H) ∩ Y, und σ: U_H → G ist die Umkehrung von χ auf einem Komplement von D in G. Beweis: Die Abbildung K_G → Y_U, z ↦ (id⊗χ)z, hat den Kern V₁ ∩ A⊗D. Ihr Bild sind genau die y, deren Lift modulo A⊗D in V₁ liegt. Das ist (P) aus Sol §3.1 in exakter Form. Geprüft an zufälligen G mit t = 1, 2, 3 (bis zu 60 Versuche, ausgelassen werden Versuche mit zu kleinem Rang), ohne Abweichung (`validierung-ausgabe.txt` (1)).

(iii) **(P2):** dim Y_U ≤ t(t+1)/2, mit Gleichheit nur für U_H = A_t⊗b. Den Prosabeweis aus Sol §3.2 habe ich nachgerechnet und halte ihn für richtig:
- Die Cartan-Abschätzung ergibt dim U_H^(1) ≤ dim U₁ + dim U₂ + dim U₃.
- Gleichheit erzwingt, dass jede Kontraktion c_f höchstens Rang 1 hat.
- Ein linearer Raum von Abbildungen vom Rang ≤ 1 hat ein gemeinsames Bild oder einen gemeinsamen Kern. Ein gemeinsamer Kern wäre ein Tensor, den alle Kontraktionen töten, also null.

Maschinell geprüft habe ich (P2) nicht. Benutzt wird es für die Schranke bei t = 2 und für die Gleichheitsaussage bei t = 3, beim 74er-Verfahren auch für die Schranke bei t = 1. In den vorliegenden Daten ist Y = SymInv²(A)⊗B_H, denn L = 18 = 6·3 und Y ist symmetrisch (geprüft). Deshalb hängt (P2) hier nur von A⊗B_H ab, nicht von den Daten.

(iv) **Filter (F).** Ein G kommt nur infrage, wenn κ(D) + t(t+1)/2 ≥ 2j ist. Ich zähle für jedes t alle D ⊆ G₀ der Dimension j − t vollständig auf und berechne κ(D) exakt. Die Bedingung „ganz Y_U liftet“ ist linear im Lift γ: U_H → G₀/D und wird exakt gelöst. Jede Lösung würde anschließend exakt ausgewertet, mit d_G = dim(B ∩ (A⊗G)³).

Validierung des linearen Lösers: Ich pflanze in V₁ künstlich den Lift von Sym²(A)⊗b längs eines zufälligen Graphen ein. Der Löser findet das eingepflanzte γ (`validierung-ausgabe.txt` (2)).

### 3.3 69er-Verfahren, Ebenen (j = 2, Ziel d_G ≥ 4)

Im Rahmen s = 2 gilt g = 0, n = 3, k = 9, L = 18 und dim G₀ = 5.

| Körper | t = 0: κ(D) für alle Ebenen D ⊆ G₀ | t = 1: κ(D) für alle Linien D ⊆ G₀ (nötig: 3) | t = 2 |
|---|---|---|---|
| GF(3) | {0: 531, 1: 540, 2: 128, 3: 10, 4: 1} | {0: 112, 1: 7, 2: 2} | y ≤ 3 < 4, unmöglich |
| GF(4) | {0: 3500, 1: 2173, 2: 122, 3: 2} | {0: 328, 1: 13} | unmöglich |

- Über GF(3) gibt es genau einen Kandidaten. Das ist die Ebene D ⊆ G₀ mit κ = 4. Für sie ist exakt d_G = 0, also δ_G = 4.
- Sonst gibt es keine Kandidaten, also keine Ebene mit d_G ≥ 4 (`descent-m14-gf3-ausgabe.txt`, `descent-m14-gf4-ausgabe.txt`).

**Unabhängige Gegenprobe über GF(3), ohne χ und ohne (P2).** Aus dim K_G ≥ 4 folgt, dass jede der vier Linien von G ein Rang-eins-Element a⊗g von V₁ trägt.
- 388 Linien tragen ein solches Element.
- Diese Linien spannen 1958 Ebenen auf, deren sämtliche Linien in dieser Menge liegen.
- Unter diesen Ebenen ist dim K_G höchstens 4. Den Wert 4 erreicht genau eine Ebene: sie liegt in G₀ (t = 0) und hat d_G = 0 (`validierung-ausgabe.txt` (3)).

Das stimmt mit dem χ-Filter überein.

### 3.4 74er-Verfahren, dreidimensionale G (j = 3, Ziel d_G ≥ 6)

Im Rahmen s = 2 gilt g = 0, n = 3, k = 9, L = 18 und dim G₀ = 6.

| Körper | t = 0: κ(D), dim D = 3 (nötig: 6) | t = 1: κ(D), dim D = 2 (nötig: 5) | t = 2: κ(D), dim D = 1 (nötig: 3) | t = 3 |
|---|---|---|---|---|
| GF(3) | {2: 26874, 3: 6330, 4: 644, 5: 32} | {0: 6930, 1: 3360, 2: 655, 3: 65, 4: 1} | {0: 337, 1: 23, 2: 4} | 13 reine Fasern A⊗b, Liftsystem (free) ohne Lösung |
| GF(4) | {2: 351792, 3: 24524, 4: 484, 5: 5} | {0: 77084, 1: 15481, 2: 518, 3: 10} | {0: 1338, 1: 27} | 21 reine Fasern, ohne Lösung |

- Kein G erreicht d_G ≥ 6 (`descent-m15-gf3-ausgabe.txt`, `descent-m15-gf4-ausgabe.txt`).
- Bei t = 3 ist der einzige überhaupt mögliche Typ der vollständig transversale „free“-Typ aus Sol §4.3. Ihn schließt das lineare System aus.

### 3.5 Weitere Dateien

- Bei der GF(2)-Datei für m = 16 ist nur der Linienfall gerechnet (§2). Ein Abstieg nach 59 bräuchte dort j = 4 und d_G ≥ 8. Das habe ich nicht gerechnet.
- Ebenso nicht gerechnet: j = 2, 3 für die m = 16-Verfahren über GF(3).

## 4. Röntgenbild des 64er-Verfahrens (m = 13, GF(3))

**Rahmen.** Die Größen aus Sol §2 und restprofile §0 hängen von der Basis des mittleren Index ab. Ich setze a′ = a + s·b und q′ = q − s·p; s = ∞ heißt, die beiden mittleren Indizes werden vertauscht.
- Im Rahmen ist a = (1, a₁, a₂) normiert. Das setzt a′_t ≠ 0 für alle t voraus. Das gilt genau für s = 2. Bei s = 0, 1, ∞ verschwinden 16 oder 17 der a′_t, diese Datenkoordinaten sind also kein zulässiger Rahmen.
- Für zufälliges s ∈ GF(3⁶) erhalte ich dieselben Werte wie bei s = 2 (dreimal gerechnet, `roentgen-ausgabe.txt`). Ich nenne sie deshalb generisch. Ein Beweis, dass sie für alle zulässigen Rahmen gleich sind, ist das nicht.
- Was „SC/FE“ am Rahmen zusätzlich verlangt, steht in den gelesenen Dateien nicht. Diese Bedingungen habe ich nicht geprüft.

**Definitionen ohne Normierung (`frame.py`).**
- V₁ = span{a′_t⊗q′_t}, dim S = dim V₁.
- H ≅ {Φ: A* → U* : Φ q′_t ∥ a′_t für alle t}, n = dim H. Bei a′_t ≠ 0 ist das genau h ∈ J mit a_i h ∈ J. Die Normierung durch eine Richtung μ mit μ(a_t) ≠ 0 verschiebt nur koordinatenweise Skalare.
- W und I sind analog mit a′_t^{⊗2} und a′_t^{⊗3} definiert.
- χ: u ↦ (Φ_ν u)_ν, k = rk χ = dim HP₁, L = dim (id⊗χ)V₁ = dim HP₂, ρ_J = 3m − dim S, v = n − s, h* = ρ_J − 3n + s und x = 5r − 24m.

| Größe | Wert | Bemerkung |
|---|---:|---|
| dim M | 64 | = r, die w_t sind unabhängig |
| dim B | 25 | = 2m − 1 |
| dim V₁ = dim S | 25 | Datenkoordinaten s = 0: nur 8 |
| g = dim V_vert | 0 | |
| n = dim H | 3 | n_H = 3 |
| k = dim HP₁ | 9 | = 3n, also HP₁ = H ⊕ a₁H ⊕ a₂H |
| L = dim HP₂ | 18 | Y = SymInv²(A)⊗B_H voll, keine reine Relation |
| s = dim W, dim I | 0, 0 | v = 3 |
| ρ_J, h* | 14, 5 | h* = m − 8 wie in Sol §4 |
| x = 5r − 24m | 8 | |
| dim G₀ = dim ker χ | 4 | = m − 9 |

**Urteil der Rechnung:** Das Verfahren sieht wie ein **A-Profil** aus, mit g = 0, n_H = 3 und k = 9 = 3n_H. Es liegt im Zweig **L = 18**.
- Aus der Bilanz x = v + g + 2d + 2e + h* in (3) folgt 8 = 3 + 0 + 2(d + e) + 5, also d + e = 0. Das setzt voraus, dass (3) mit diesen Definitionen gilt. Die Gleichung (3) selbst habe ich nicht geprüft.
- d und e einzeln habe ich nicht berechnet, siehe die Liste offener Größen unten. Ein positiver Defekt ist nach der Bilanz aber ausgeschlossen.
- Dieselben Werte (g = 0, n = 3, k = 9, L = 18, h* = m − 8) zeigen die GF(3)-Verfahren für m = 14, 15, 16 und das GF(4)-Verfahren für m = 13 (`struktur-ausgabe.txt`).

**Ausnahme GF(2), m = 16.** Bei `3x2x16-r79-gf2.json` hat jeder generische Rahmen über GF(2⁸) die Werte g = 0, n = 5, k = 15, L = 30, dim G₀ = 1 und h* = 2. Mit x = 11 folgt d + e = 2. Das ist ein anderer Typ. Ich habe ihn nicht weiter untersucht.

**Kanonischer Quotient G₀ = ker χ** (j = 4, nach m = 9):
- dim K_{G₀} = 7 = 2j − 1. Das ist der L = 18-Wert aus Sol §4.
- Exakt gilt d_{G₀} = 3, also δ_{G₀} = 4.
- Projiziert ergeben sich 64 − 12 − 3 = 49 Produkte für ⟨3,2,9⟩. Das ist verträglich mit R(9) ≥ 45 und mit Sol (Q9), d_G ≤ 2j − 1.

**Verteilung von d_G über alle Linien:** {0: 797 052, 1: 109}. Nach t = dim χ(G) aufgeteilt liegen 3 der 109 Linien in G₀ (t = 0), 106 haben t = 1.

**Nicht berechnet, weil die Definitionen in den gelesenen Dateien nicht eindeutig genug sind:**
- d = dim A mit A = S ∩ L₀ und L₀ = ker(Pb₀|K′). Dafür braucht man K′ = ker Γ und Γ selbst. Γ ist in §0 nicht definiert.
- e, η, B, R, ε, ν und σ hängen von ψ, π und der Wahl der „guten Richtung“ λ ab, außerdem von Ω/Y und P. Das habe ich nicht aufgebaut.
- Der ℓ-Rang der gemischten Relationen aus Sol §4 ist nicht berechnet.

Ω, der Träger mit Rang 2, umfasst 14 Produkte (siehe §5). Die Normalform des Rahmens habe ich dafür nicht gebraucht.

## 5. Ziel 5 (Zusatz)

**(a) Gemeinsame Rangverteilung** (rk u_t, rk v_t, rk w_t) über alle 64 Terme. Ich lese α = u, β = v, γ = w. Die Ränge hängen nicht vom Rahmen ab.

| (rk α, rk β, rk γ) | Anzahl |
|---|---:|
| (1, 1, 2) | 4 |
| (1, 1, 3) | 46 |
| (2, 2, 3) | 14 |

Es gibt keine Terme vom Typ (2,1,·) oder (1,2,·). Der Rang-2-Träger hat also 14 Elemente.

**(b) dim(J·P_k), k = 0 bis 3.** Ohne Normierung ist J·P_k = span{(f(a′_t)·φ(q′_t))_t : f vom Grad k in A*, φ ∈ U*} ⊆ F^r. Die Normierung a = (1, a₁, a₂) mit X₀ = 1 ändert nur einen festen koordinatenweisen Faktor, der von k abhängt, und damit nicht die Dimension.

| Rahmen | J | JP₁ = S | JP₂ | JP₃ |
|---|---:|---:|---:|---:|
| s = 2 (zulässig) | 13 | 25 | 39 | 39 |
| generisch, s ∈ GF(3⁶) (zweimal) | 13 | 25 | 39 | 39 |
| s = 0 oder ∞ (Datenkoordinaten, unzulässig) | 13 | 8 | 8 | 8 |
| s = 1 (unzulässig) | 13 | 9 | 9 | 9 |

Eindeutig sind die Werte nur für einen zulässigen Rahmen, also wenn alle a′_t ≠ 0 sind, und dort habe ich sie nur generisch belegt. In den Datenkoordinaten sind sie bedeutungslos, weil dort viele a_t = 0 sind. Ob JP₂ = JP₃ = 39 = r − dim B für die Frage eine Rolle spielt, habe ich nicht untersucht.

## 6. Grenzen

- Für j = 2 über GF(3) hängt das Ergebnis nur an exakten Rechnungen; die Gegenprobe in §3.3 kommt ohne χ und ohne (P2) aus.
- Für j = 2 über GF(4) und für j = 3 auf beiden Körpern hängt das Ergebnis zusätzlich an (P2). Ich habe es von Hand nachgerechnet, aber nicht maschinell bewiesen.
- „Generisch“ heißt in §4 und §5: geprüft an s = 2 und an zufälligen Elementen von GF(3⁶). Es heißt nicht: über dem Funktionenkörper bewiesen.
- Nur die genannten Dateien sind untersucht. Andere Körper (GF(5) bis GF(13), Q, F₂(t)) und andere Verfahren der Familie habe ich nicht angesehen.
- Keine eigene Suche nach neuen Verfahren, keine Fremdmodelle, keine Subagenten.

## 7. Dateien

Unter `erkundung/char2-allgemein/opus-roentgen-pappus/`:
- `ff.py`: Körperarithmetik GF(p^k) und exakte lineare Algebra.
- `scheme.py`: Laden, Brent-Prüfung, w-Vektoren, M, B, V₁, V_vert, Rahmenwechsel.
- `lines.py`: vollständiger Linienscan für d_G.
- `project.py`: Ausbau des projizierten Verfahrens.
- `frame.py`: H, W, I, χ, k, L, G₀.
- `ext.py`: Einbettung in GF(3⁶) und GF(2⁸).
- `descent.py`: Filter (F) und Liftsystem für j = 2, 3.
- `brent_alle.py`, `validierung.py`, `kontrolle.py`, `struktur.py`, `roentgen.py`, `beispiel.py`: Kontrollen und Ausgaben.
- `*-ausgabe.txt`: die Ausgaben, auf die sich dieser Bericht bezieht.
- `3x2x12-r60-gf3-projektion.json`: Beispiel für Lemma 1, 60 Produkte, kein neuer Rang.

Aufruf zum Beispiel: `python3 lines.py <datei.json>`, `python3 descent.py <datei.json> 2 <j>`. Benötigt werden nur Python 3 und numpy.
