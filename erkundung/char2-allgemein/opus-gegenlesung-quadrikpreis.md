Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots allgemeiner H-Quadrikpreis (Satz Q) und die Steigungen 3027/619 und 3819/781 über F₂

- **Autor:** Claude Code (Opus).
- **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-quadrikpreis.md`, Auftragsnummer `opus-gegenlesung-quadrikpreis`.
- **Lesestand:** `93ac8cf5fa28b85abf260eaa9477a37ef23c4a64` (Merge #1999). Das ist der erste Commit der ersten Elternlinie von `main`, der den Auftrag enthält; angelegt wurde er in `14c36a1`. Gearbeitet habe ich an `56e41fa` (Merge #2000). Dazwischen kam nur meine eigene Gegenlesung `opus-gegenlesung-fable-randtyp` mit Programmen (#1998), auf die der Auftrag wartet, und eine Zeile in `erkundung/stand.yml`. `git diff 93ac8cf 56e41fa` ist leer für den Gegenstand, seinen Prüfer, Fables Bericht und Programme, `begleitchat-lauf-quadrikpreis.txt`, `lean/` und `versuche/`.
- **Gegenstand:** `erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md` (Dot) mit dem Ordner `chatgpt-quadrikpreis-allgemein/` (`check.py`, `ref.txt`, `run.sh`).
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus-gegenlesung-quadrikpreis/` mit `arithmetik.py`, `hebel.py`, `raeume.py`, `run.sh` und `ausgaben/`.
  - `arithmetik.py` und `hebel.py` brauchen nur die Standardbibliothek. Sie rechnen exakt über ℚ, mit einem eigenen Simplexverfahren.
  - `raeume.py` übernimmt Rahmen, Körper und Hilfsfunktionen aus meinem Programm `moonshots/claude/opus-gegenlesung-fable-randtyp/kernschritt.py`. Die Testverfahren baut es mit Fables `erzeuger.py`. Es rechnet über GF(2¹⁶) mit der Bibliothek `galois` (MIT-Lizenz), als externe Abhängigkeit eingebunden, nicht kopiert (Protokoll 11.3).
- **Verbrauch:** Sechs Rechenblöcke, keiner länger als eine Minute:
  1. Dots `run.sh` mit `PYTHONSAFEPATH=1`;
  2. `arithmetik.py`;
  3. erster Lauf von `raeume.py` an 40 Testverfahren;
  4. mein `run.sh`, etwa 25 Sekunden;
  5. `hebel.py` (Teil 2);
  6. `hebel.py` mit dem bedingten Fall q = 0, dann mein `run.sh` noch einmal.

  Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Build.
- **Kennzeichnung:**
  - *hergeleitet*: von mir hergeleitet oder Schritt für Schritt nachvollzogen;
  - *nachgerechnet*: von meinen Programmen gerechnet oder von mir neu ausgeführt;
  - *übernommen*: aus der genannten Datei, von mir nicht neu bewiesen;
  - *vermutet*: nicht belegt.

  Eine Kennzeichnung gilt bis zur nächsten. „Trägt“ heißt: Ich habe keinen Fehler gefunden. Das ist kein Status.
- **Gelesen:**
  - `CLAUDE.md`, der Auftrag und Dots Auftrag `auftrag-chatgpt-quadrikpreis-allgemein.md`.
  - Der Gegenstand ganz, mit `check.py`, `run.sh` und `ref.txt`.
  - `begleitchat-lauf-quadrikpreis.txt`.
  - `moonshots/claude/fable-randtyp-steigung.md` ganz.
  - Meine Gegenlesung `moonshots/claude/opus-gegenlesung-fable-randtyp.md` ganz, mit `kernschritt.py`.
  - `char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md` §§3–4 und `char2-allgemein/opus-gegenlesung-kopplungspreis.md` §1.5, beide wegen (NS).
  - Aus `versuche/`: `V-RS-randtyp-steigung.md`.
- **Nicht gelesen:** `PROTOKOLL.md`, `STATUS.md`, `LOG.md`; der Auftrag liegt außerhalb der Stufen und nennt nur die Regeln 3, 5, 6, 7, 9, 11, 14 und 15. Ebenfalls nicht gelesen: die Lean-Dateien selbst und Lemma F in `a10-a12/opus-binaerer-schritt-m10-12.md`. Was ich daraus brauche, übernehme ich über Fable, Dot und meine frühere Gegenlesung.

# Teil 1: Urteil

## 0. Urteil je Prüfpunkt

| Prüfpunkt | Urteil | Kern |
|---|---|---|
| **1.** §2: 𝔻, Kette (D), E und E′ mit (2), χ ≤ 2(D − u), (3), W mit dim W = t | **trägt** | Alle Schritte hergeleitet. Die Kette (D) setzt sich aus Fables (P1) und (NS) zusammen; ρ ≤ u kommt aus (NS), nicht aus §2.1. Die Identitäten sind an 644 Rahmen nachgerechnet. (NS) selbst wird dort nicht wirklich geprüft, denn in keinem Rahmen ist ρ_H > 0. |
| **2.** §2.3, §3.1: dritte Richtung ℓ, Zerlegung (4), Injektivität T ↦ N·z_T | **trägt** | Die Basisänderung ist konstant und invertierbar; (4) ist die Cramer-Zerlegung nach der Basis b, a, ℓ mit Determinante q₀. Zwei Schritte schreibt Dot nicht aus, beide tragen: Lemma F überträgt sich mit der Frobenius-verdrehten Matrix, und dim K₂(H) hängt nicht von der Basis ab. |
| **3.** §3.2–3.3: (Q1), (Q1′), (Q2); 6u, (7), 2t + η₀ | **trägt** | Die drei Preise sind richtig. Der Grundraum hat modulo q₀U höchstens 6u Dimensionen, weil (xy′ + yx′)U = q₀U. (7) gilt exakt. Das Monom zz kostet höchstens 2t + η₀. Alles hergeleitet; die Identitäten (4)–(7) und die Rangschranken sind nachgerechnet, die Ränge in den Proben aber klein (rk G ≤ 1). |
| **4.** §§4–5: Q, QP aus Q1, Q1′, Q2; Zeilen I1–I4; Abhängigkeit von 3819/781 | **trägt** | Q, QP und alle drei Zertifikate sind nachgerechnet. 3819/781 hängt nur an Satz Q und an Rahmeneingängen, nicht an Fables Satz 1. **Nebenbefund:** 3819/781 ist nicht das Beste, was Satz Q allein gibt. (Q2) mit t ≥ 0 und ρ ≥ 0 gibt schon 10m ≥ 91k, also **91·R ≥ 445·m**, Steigung 445/91 ≈ 4,8901099. |
| **Gesamturteil** | **trägt** | Unter Fables Rahmen (P1, P3, P5), Lemma F im binären bewegten Rahmen, (NS) und den Lean-Eingängen q ≤ g + d und e ≥ 0 gelten Satz Q, QP, 619·R ≥ 3027·m und 781·R ≥ 3819·m für jedes m, ohne Satz 1 sogar 91·R ≥ 445·m. Der Schluss ist nur hergeleitet: Kein Rahmen in den Proben hat eine quadratische Relation auf H, und die Preise werden dort kaum ausgereizt. |

## 1. Prüfpunkt 1: §2

### 1.1 Paarraum und Kette (D)

**Übernommen und hergeleitet.** 𝔻, D₁, D, M₀ und δ sind Fables (P1). Ich habe (P1) in `opus-gegenlesung-fable-randtyp.md` §1 Schritt für Schritt nachvollzogen und an 688 Rahmen nachgerechnet. Dots §2.1 wiederholt den Beweis von D ≤ g + d + q mit derselben Surjektivität f ↦ [b₀f]; das stimmt.

Die Kette (D) ist ρ ≤ u ≤ D ≤ g + d + q = A* ≤ 2(g + d). Ihre Glieder:
- u ≤ D, weil U ⊆ D₁ (zu f ∈ U passt w = 0);
- D ≤ g + d + q aus (P1);
- q ≤ g + d (`qOm_le`, übernommen);
- ρ ≤ u: **Anmerkung zum Wortlaut.** Dot schreibt „Daraus folgt“ nach der Rechnung in §2.1. Diese Rechnung gibt aber nur u ≤ D ≤ A*. ρ ≤ u kommt aus (NS) mit F_ℛ ⊆ U, wie Dot selbst in §1 schreibt, oder aus Fables (I4). Am Schluss ändert das nichts.

### 1.2 Die rohen Fehler E, E′ und (2)

**Hergeleitet.** Für h = Q(y) ∈ H mit a_i h = Q(y_i) ist p_i = π(y_i).
- **Komponenten in K′.** Es ist Γ(a_j(p_k + b_k h)) = e_j y_kᵀ + e_k y_jᵀ. Dieser Ausdruck ist symmetrisch in j und k. Es ist E_i = a_{i+1}(p_{i+2} + b_{i+2}h) + a_{i+2}(p_{i+1} + b_{i+1}h), also Γ(E_i) = 0. Ferner ist Γ(b_j p_k) = 0, also Γ(E′_i) = 0.
- **Paare in 𝔻.** Auf Y ist b = b₀a und N = 0. Dort ist E = a × p und E′ = b₀(a × p) = b₀E.
- **(2).** a·E = a·(a × p) + (a·N)h = 0 und b·E′ = 0. Weiter ist a·E′ = det(a, b, p) und b·E = det(b, a, p) + (b·N)h, in Charakteristik 2 also gleich.
- **Anschluss an Fable.** Mit a₀ = 1 ist E₂ = p₁ + b₁h + a₁(p₀ + b₀h) = u₁ und E₁ = u₂. Es ist E₀ = a₁E₁ + a₂E₂ aus a·E = 0.

### 1.3 χ, η₀ und (3)

**Hergeleitet.**
- **χ ≤ 2(D − u).** E|_Y ist durch (E₁|_Y, E₂|_Y) ∈ (D₁|_Y)² bestimmt, und dim D₁|_Y = D − u.
- **E und E′ auf H_Y.** Für h ∈ H_Y liegen beide in U³: E_i ∈ K′ verschwindet auf Y, und E′ = b₀E = 0 auf Y.
- **dim Z_a ≤ 3(u − ρ).** (NS) heißt: v ∈ F_ℛ³ und a·v = 0 erzwingen v = 0 (übernommen, Dot `chatgpt-f2-kopplungspreis-44-9.md` §3, gegengelesen in #1977 §1.5). Also Z_a ∩ F_ℛ³ = 0, mit F_ℛ³ ⊆ U³ und dim F_ℛ = ρ.
- **η₀ ≤ 3(u − ρ) − t.** E(H_Y) ⊆ Z_a. Der Rang von h ↦ b·E(h) auf H_Y ist höchstens dim b·(Z_a) = dim Z_a − dim Z_ab.
- **(3)** folgt durch Addition.
- **(NS) nach einer Basisänderung.** (NS) ist die Injektivität von F_ℛ ⊗ P₁ → V. Sie hängt nur vom Raum P₁ ab, nicht von seiner Basis. Auch der Stellenfaktor 1/λ zwischen binärer und normierter Basis ändert nichts, denn die Multiplikation mit ihm ist auf V bijektiv. Dots Satz „auch nach jeder gemeinsamen invertiblen äußeren Basisänderung“ stimmt.

### 1.4 Der Normalenraum W

**Hergeleitet.**
- Auf Ω sind a und b punktweise unabhängig, denn N ≠ 0. Also ist {v ∈ F³ : a·v = b·v = 0} an jeder Ω-Stelle die Gerade durch N.
- Jedes v ∈ Z_ab ist auf Ω getragen. Daher ist v = Nω mit genau einem ω ∈ F^Ω, und Nω ∈ U³ heißt ω ∈ W. Umgekehrt liegt Nω für ω ∈ W in Z_ab.
- Also ist ω ↦ Nω eine Bijektion W → Z_ab, und dim W = t.

### 1.5 Nachgerechnet

`raeume.py`, 644 Rahmen in zwei Läufen mit verschiedenen Startwerten. Dazu gehören:
- 44 Rahmen (je Lauf 22) der Verfahren HK5–7, b79, b89 und der sechs GF(4)-Verfahren aus `steigung-fuenf/pappus/`;
- 600 Rahmen von Testverfahren aus Fables Erzeuger, 300 je Lauf.

Geprüft und bestätigt:
- E und E′ in K′, die Paarbedingung, E ∈ D₁ und die drei Gleichungen (2);
- χ ≤ 2(D − u), dazu E und E′ in U³ auf H_Y;
- dim Z_a ≤ 3(u − ρ) und η₀ ≤ 3(u − ρ) − t;
- dim W = t, unabhängig berechnet als {ω : N_iω ∈ U}.

Spannweite: u bis 9, D bis 23, t bis 7, χ ≤ 1, η₀ ≤ 1. In 86 bzw. 81 Testverfahren der beiden Läufe ist t > 0.

**Grenze:** In keinem Rahmen ist ρ_H > 0. Die Schranke dim Z_a ≤ 3(u − ρ) wird daher nur mit ρ = 0 geprüft, und (NS) geht in die Proben nicht ein.

## 2. Prüfpunkt 2: §2.3 und §3.1

### 2.1 Die dritte Richtung ℓ und die Basisänderung

**Hergeleitet.**
- **Wie die Vektoren sich ändern.** Eine konstante Änderung der Außenbasis wirkt als a′ = Mᵀa, b′ = Mᵀb, p′ = Mᵀp. Dabei ist p′_i(h) = π(a′_i h), weil π linear ist.
- Die Kreuzvektoren gehen über in N′ = det M · M⁻¹N, E entsprechend. Normiert wird nicht neu.
- **Was q₀ ≠ 0 verlangt.** q₀ = N′_z = det(b′, a′, e₃) ist auf Ω genau dann ungleich null, wenn N·ℓ ≠ 0 für ℓ = M⁻ᵀe₃. ℓ ist also der dritte Basisvektor in den Koordinaten, in denen a, b und p stehen. So ist Dots „ℓ als dritter Basisvektor“ zu lesen.
- **Wahl von ℓ.** Ein solches ℓ gibt es: Ω ist endlich, jedes N_t ≠ 0, und F ist unendlich.
- **Was unverändert bleibt.**
  - b = b₀a auf Y, mit derselben Funktion b₀; damit auch 𝔻, D₁ und U.
  - Θ′ = Θ∘M auf J³, also bleibt Θ injektiv, und V = K′ ⊕ Θ(J³) bleibt.
  - H, χ, Z_a, Z_ab, t und η₀: Sie ändern sich höchstens um den Faktor det M bzw. die Matrix M⁻¹.

### 2.2 Die Zerlegung (4)

**Hergeleitet.** Auf Ω ist det(b, a, ℓ) = q₀ ≠ 0. Also hat p + bh punktweise genau eine Darstellung bφ + aξ + ℓη. Sie ist linear in h; das ist die Cramer-Regel.
- Wegen a × (bh) = Nh ist E = a × (p + bh) = Nφ + (a × ℓ)η. Ebenso E′ = b × (p + bh) = Nξ + (b × ℓ)η.
- Mit ℓ = e₃ ist a × ℓ = (y, x, 0) und b × ℓ = (y′, x′, 0). Also E_z = q₀φ = Φ und E′_z = q₀ξ = Ξ. Für h ∈ H_Y liegen beide in U.
- b·E = det(b, a, ℓ)η = q₀η. Daraus folgt ker η|_{H_Y} = H_*, und der Rang von η auf H_Y ist η₀.
- Für h ∈ H_* ist E = Nφ und E′ = Nξ in Z_ab, also φ, ξ ∈ W.

### 2.3 Injektivität von T ↦ N·z_T

**Hergeleitet.** Identität (5):
- Es ist u_B(Ta) = Σ_{i≤k}[a_i p_k(T_ik) + b_i a_k T_ik], weil π(j_i) = Σ_k p_k(T_ik).
- Also ist die rechte Seite von (5) gleich Σ_{i≤k}(a_i b_k + a_k b_i)T_ik. Die Diagonale fällt weg, und es bleibt N·z_T.
- (5) gilt für jede obere Dreiecksmatrix T, nicht nur für Relationen. Für eine Relation ist u_B(Ta) ein Paar in 𝔻 (Fables (P3), in jeder Basis).

Die Injektivität auf K₂(H):
- N·z_T = Θ(a × z_T) mit a × z_T ∈ J³₀. Θ ist injektiv, also gilt z_T = f·a.
- Eine feste Kombination c·a ist 1, daher f = c·z_T ∈ H und a_i f ∈ H. Also f ∈ W_H = 0.
- Es bleibt Σ a′_i²T_ii = 0.

**Ergänzung (hergeleitet).** Dot schreibt hier nur „nach Lemma F“. Lemma F steht aber für die ursprüngliche Basis. Der Übertrag:
- In Charakteristik 2 ist a′_i² = Σ_j M_ji² a_j². Also ist Σ_i a′_i²T_ii = Σ_j a_j²·(Σ_i M_ji²T_ii).
- Die Matrix (M_ji²) hat die Determinante (det M)² ≠ 0.
- Lemma F gibt Σ_i M_ji²T_ii = 0 für jedes j, also T_ii = 0.

**Ergänzung (hergeleitet).** K₂(H) hängt von der Basis ab, seine Dimension nicht. Die sechs Monome a′_ia′_k spannen dasselbe P₂ auf, und dim K₂(H) = 6n − dim HP₂.

### 2.4 Der Schluss in §3.1

**Hergeleitet.** Sei T ∈ K₂(H) mit Einträgen in H_Y, G(T) ∈ U und u_B(Ta)|_Y = 0. Setze X = N·z_T − u_B(Ta).
- Auf Ω ist X = G(T).
- Auf Y ist N = 0, also X = −u_B(Ta)|_Y = 0.
- Also ist X die Fortsetzung von G(T) durch null und liegt in U ⊆ K′. Mit u_B(Ta) ∈ K′ folgt N·z_T ∈ K′ ∩ Θ(J³) = 0, also T = 0.

Damit ist T ↦ ([G(T)] ∈ F^Ω/U, u_B(Ta)|_Y ∈ D₁|_Y) auf diesen Relationen injektiv. Dot schätzt das Bild von G über *allen* oberen Dreiecksmatrizen mit Einträgen in H_Y ab, nicht nur über den Relationen; als obere Schranke ist das zulässig. Der Tausch von G gegen q₀G und von U gegen q₀U ist richtig, denn q₀ ist auf Ω invertierbar.

### 2.5 Nachgerechnet

`raeume.py`, in jedem der 644 Rahmen mit n > 0. Dazu wird eine zufällige konstante Basis mit q₀ ≠ 0 auf Ω gewählt; geprüft und bestätigt:
- p′_i(h) = π(a′_i h) über die Urbilder;
- die Cramer-Lösung rekonstruiert p + bh exakt;
- E = Nφ + (a × ℓ)η und E′ = Nξ + (b × ℓ)η;
- Φ = E_z und Ξ = E′_z, beide in U auf H_Y;
- φ, ξ ∈ W auf H_*, b·E = q₀η und rk η|_{H_Y} = η₀;
- (5) für zwei zufällige T mit Einträgen in H, global auf V.

**Grenze:** Die Injektivität auf K₂(H) wird nicht berührt, denn auch nach der Basisänderung ist in allen Rahmen K₂(H) = 0.

## 3. Prüfpunkt 3: die Preise (§3.2–3.3)

### 3.1 (Q1) und (Q1′)

**Hergeleitet.**
- **Das Bild von G auf H_*.** Für Einträge in H_* ist η = 0. Dann ist G(T) = Σ_{i≤k} a_i(b_kφ + a_kξ)(T_ik) eine lineare Funktion der zwölf Werte φ(T_ik), ξ(T_ik) ∈ W. Ihr Bild hat Dimension höchstens 12t.
- **Der Preis der Einschränkung.** Die Einschränkung von H auf H_* kostet höchstens 6·codim_H H_*.
- **(Q1).** Mit (3) folgt K ≤ 6[2(D − u) + 3(u − ρ) − t] + 12t + (D − u) = 13D + 5u − 18ρ + 6t.
- **(Q1′).** Es ist t = dim Z_ab ≤ dim Z_a ≤ 3(u − ρ). Daraus folgt (Q1′): K ≤ 13D + 23u − 36ρ.

### 3.2 (Q2)

**Hergeleitet.** Für Einträge in H_Y ist q₀G(T) = Σ_{i≤k} a_i[b_kΦ + a_kΞ + q₀ℓ_kη](T_ik), mit a = (x, y, z), b = (x′, y′, z′), ℓ = e₃.

- **Die drei Monome xx, xy, yy** geben xx′Φ, x²Ξ, xy′Φ, xyΞ, yy′Φ und y²Ξ. Alle liegen in C_xy.
- **Der Grundraum.** C_xy + q₀U = Ux² + Uxy + Uy² + Uxx′ + Uxy′ + Uyy′ + q₀U, denn (xy′ + yx′)f = q₀f. Also ist dim (C_xy + q₀U)/q₀U ≤ 6u. Das stimmt.
- **(7).** Aus a·N = b·N = 0 folgen z = r₀x + s₀y und z′ = r₀x′ + s₀y′, mit r₀ = N_x/q₀ und s₀ = N_y/q₀. Aus E = Nφ + (y, x, 0)η folgen r₀Φ = E_x + yη und s₀Φ = E_y + xη, ebenso für Ξ. Einsetzen gibt
  - z′Φ = x′E_x + y′E_y + q₀η,
  - zΞ = xE′_x + yE′_y + q₀η.

  Die Summe ist (7); die beiden q₀η heben sich in Charakteristik 2 weg.
- **Die Monome xz und yz.** Mit (7) ist a_i(z′Φ + zΞ + q₀η) für i = x, y gleich a_i(x′E_x + y′E_y + xE′_x + yE′_y) + a_iq₀η. Der erste Teil liegt in C_xy; dafür braucht man auch Uyx′, das in C_xy enthalten ist. Der Rest a_iq₀η(H_Y) hat Dimension höchstens η₀. Zusammen höchstens 2η₀.
- **Das Monom zz.** Auf H_* ist der Beitrag z(z′Φ + zΞ) eine Funktion von (φ, ξ) ∈ W², also vom Rang höchstens 2t. Ein Komplement von H_* in H_Y hat Dimension η₀. Zusammen höchstens 2t + η₀, ohne Quotient. Das stimmt, und es wird nirgends behauptet, der Diagonalteil verschwinde.
- **Summe und (Q2).** Das Bild hat modulo U höchstens 6u + 2t + 3η₀ Dimensionen. Mit χ ≤ 2(D − u) und η₀ ≤ 3(u − ρ) − t folgt (Q2): K ≤ 13D + 2u − 9ρ − t. Die Rechnung stimmt.

### 3.3 Eine Gegenprobe der Preise (hergeleitet)

Die Kette ergibt eine Plausibilitätsprobe, die Dot nicht ausschreibt. Bei D = u = ρ gibt (Q1) die Schranke K ≤ 6t ≤ 0. Mit K ≥ 3ρ folgt daraus ρ = 0. Das ist (K+) in quantitativer Form, und es stimmt mit Dots direktem Beweis von (K+) überein:
- Aus D = u = ρ folgt H_Y = H und Z_a = 0.
- Also sind E = E′ = 0 und p = bh auf Ω.
- Dann ist G = 0, und die Vielfachen einer linearen Relation könnten nicht injektiv auf N·z abbilden.

### 3.4 Nachgerechnet

`raeume.py`. Geprüft und bestätigt:
- (6) Monom für Monom gegen die direkte Definition G = Σ a_i(p_k + b_kh);
- (7) für eine Basis von H;
- z = r₀x + s₀y und z′ = r₀x′ + s₀y′;
- dim (C_xy + q₀U)/q₀U ≤ 6u;
- die Monome xx, xy und yy liegen in C_xy, die Monome xz und yz in C_xy + x q₀η(H_Y) + y q₀η(H_Y);
- dim (Bild G + U)/U ≤ 6u + 2t + 3η₀;
- rk G(H_*-Einträge) ≤ 12t.

**Grenze:** Die Ränge sind klein. rk G modulo U ist höchstens 1 (in 10 der 600 Testverfahren ungleich null), rk G auf H_* höchstens 2. Die Ungleichungen werden also bestätigt, aber nicht ausgereizt. An echten quadratischen Relationen sind sie nicht nachgerechnet, weil es in keinem Rahmen eine gibt.

## 4. Prüfpunkt 4: §§4–5

### 4.1 Q und QP

**Hergeleitet, nachgerechnet (`arithmetik.py`, Teil A).**
- **Q.** Q1 + 6·Q2 ergibt 7K ≤ 91D + 17u − 72ρ. Beide Zeilen gelten für dasselbe t, also ist die Elimination zulässig.
- **QP.** Q + 5·Q1′ ergibt 12K ≤ 156D + 132u − 252ρ. Mit u ≤ D ≤ A* folgt K ≤ 13D + 11u − 21ρ ≤ 24A* − 21ρ = 3ρ + 24(A* − ρ).
- **Dots Zahlen in §4.** K ≤ 36(A* − ρ) aus Q1′, ρ ≤ (12/13)A* aus K ≥ 3ρ, und K ≤ 6(g + d) bei ρ ≥ 11(g + d)/6: Alle drei stimmen.
- **Belegstelle für K ≥ 3ρ.** Dot nennt dafür „die Alternierung in §3 von #1977“. #1977 hat genau diese Bemerkung nicht geprüft (dort §1.5, letzter Satz). Hergeleitet ist K ≥ 3ρ in meiner Gegenlesung #1998, §2, Nebenbefund. Dot benutzt die Schranke nur zur Einordnung; für die Zertifikate ist sie nicht nötig.

### 4.2 Die Zeilen I1–I4

**Hergeleitet.**
- I1 und I2 sind Fables (I1) und (I2), mit HP₂ ⊆ S und HP₁ ⊆ J, n = 3k + g + d + e und dim S = 2m − k − g. Ich habe sie in #1998 nachvollzogen.
- I3 ist Fables Satz 1, dort mit „trägt“ gegengelesen. Dots §3.4 leitet ihn richtig nach.
- I4 ist Satz Q.

### 4.3 Die Zertifikate

**Nachgerechnet** (`arithmetik.py`, eigene Kodierung):
- 272m − 2476k = 28·I1 + 216·I2 + 7·I3 + 3·I4 + 86(D − u) + 408(A* − D) + 408(g + d − q) + 21μ + 28g + 816e, Koeffizient für Koeffizient. Daraus folgt 619·R ≥ 3027·m.
- 86m − 781k = 7·I1 + 72·I2 + I4 + 17(D − u) + 108(A* − D) + 108(g + d − q) + 49g + 42d + 258e. Daraus folgt 781·R ≥ 3819·m.
- 136m − 1256k für q = 0. Daraus folgt 157·R ≥ 768·m, bedingt.
- 3027/619 − 885/181 = 72/112039.

**Ist 619/68 das genaue Optimum?** Ja (nachgerechnet, exaktes Simplexverfahren, Teil B). Das gilt auch dann, wenn man Q1, Q2, t ≤ 3(u − ρ), ρ ≤ u und K ≥ 3ρ einzeln hinzunimmt. Dots Ecke erfüllt alle diese Zeilen, mit t = 0 und u = 3ρ. Dots Satz in §7, die linearen Zeilen allein könnten die Steigung nicht verbessern, stimmt also.

### 4.4 Hängt 3819/781 nur an Satz Q und den Rahmeneingängen?

**Ja (hergeleitet).** Das Zertifikat benutzt neben Satz Q:
- I1 und I2;
- D ≥ u und D ≤ g + d + q (Fable P1);
- q ≤ g + d (`qOm_le`);
- g, d, e ≥ 0. Statt d ≥ 0 genügt q ≥ 0 (nachgerechnet).

Es benutzt weder I3 (Fables 6B-Argument mit (P2′) und EE) noch μ, (K+), Dots (B), den Null-Defekt-Satz oder ρ ≤ u als eigene Zeile.

Satz Q selbst steht auf diesen Eingängen:
- Fables Rahmenteile: (B), V = K′ ⊕ Θ(J³), (P1), (P3), (P5) mit W_H = 0;
- Lemma F (übernommen, im Erkundungspaket `paket-lemma-f`, ungeprüft);
- (NS) (übernommen, gegengelesen in #1977).

Fables (P2), (P2′) und die Schranke von Satz 1 gehen nicht ein. „Unabhängig von Satz 1“ stimmt also. Unabhängig von Fables Rahmen ist die Route nicht.

### 4.5 Nebenbefund: Satz Q allein gibt mehr als 3819/781

**Hergeleitet, nachgerechnet (`arithmetik.py`).** Das Zertifikat ohne Satz 1 lässt zwei triviale Zeilen ungenutzt:
- **ρ ≥ 0.** Ohne diese Zeile ist 781/86 genau das Optimum der Zeilen, mit ρ frei. Mit ρ ≥ 0 wird es 655/72:

  72m − 655k = 7·I1 + 58·I2 + I4 + 17(D − u) + 108(A* − D) + 108(g + d − q) + 7g + 216e + 14ρ.

  Daraus folgt 655·R ≥ 3203·m, Steigung ≈ 4,8900763.
- **t ≥ 0.** Q entsteht aus Q1 + 6·Q2 und vergisst dabei t ≥ 0. Q2 allein, mit t ≥ 0 und ρ ≥ 0, gibt

  **10m − 91k = I1 + 8·I2 + Q2 + 2(D − u) + 15(A* − D) + 15(g + d − q) + g + 30e + ρ + t.**

  Daraus folgt **91·R ≥ 445·m**, Steigung 445/91 ≈ 4,8901099.

Das ist das Optimum aller Zeilen ohne Satz 1. Es liegt nur 3,5·10⁻⁵ unter 3027/619. Q2 ist besser als Q, sobald u ≥ 3ρ; die Differenz ist Q − 7·Q2 = 3u − 9ρ bei t = 0. Diese Route braucht nur §3.3 und (3), nicht den Preis 12t aus §3.2.

Die Steigung über F₂ hängt damit kaum noch an Fables Satz 1. Ich empfehle, 445/91 statt 3819/781 als Route ohne Satz 1 zu führen.

### 4.6 Profiltafel §6

**Nachgerechnet, nur durch Neulauf.** Dots `run.sh` endet mit `PYTHONSAFEPATH=1` mit Rückgabecode 0 und gleicher Referenz, in 0,2 s, wie im Begleitchat-Lauf. Die Tafel habe ich nicht unabhängig neu geschrieben.

Die Tafel benutzt zusätzlich die Filter SK, (K+), 2n ≤ m und 2g ≤ d + e aus Fables `schranke.py`. In der Relaxation ersetzt sie D und u durch die Obergrenze 2(g + d). Das ist eine Lockerung und darum für notwendige Bedingungen zulässig. Die Spalte „Fable“ ist Dots Nachbau von Fables Arithmetik. Bei m = 209, 218, 227, 371 und 380 stimmt sie mit Fables Spalte „neu“ überein.

## 5. Eingänge, auf denen das Urteil steht

- **Hergeleitet von mir:** §§2–4 des Gegenstands, die drei Zertifikate, der Nebenbefund 4.5, die Basisänderung samt Lemma-F-Übertrag.
- **Übernommen:**
  - Fables (P1), (P3), (P5) und V = K′ ⊕ Θ(J³), gegengelesen in #1998.
  - Lemma F und W_H = 0 im binären bewegten Rahmen: Erkundung, ungeprüft.
  - (NS): Dot `chatgpt-f2-kopplungspreis-44-9.md` §3, gegengelesen in #1977.
  - `qOm_le`, `koszul_defects_nonneg` und `slope_dimension_identities`: Lean-Hauptbaum, gelesen über Dot und Fable.
- **Rahmenwahl:** Die Wahl von ℓ braucht einen unendlichen Körper; in den Rechnungen steht GF(2¹⁶) dafür.

# Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**. Die Zahlen darin sind nachgerechnet (`hebel.py`, exaktes Simplexverfahren mit denselben Zeilen).

1. **Billigere Preise in (Q2) bringen wenig; die Engstelle wandert.**
   - *Die Rechnung.* Bei den heutigen Zeilen (mit Satz 1, Q1, t ≤ 3(u − ρ), ρ ≤ u, K ≥ 3ρ) habe ich Q2 versuchsweise verbilligt:

     | Annahme | Steigung |
     |---|---|
     | zz ohne η₀-Anteil (3η₀ → 2η₀) | 7135/1459 ≈ 4,89034 |
     | zz ganz frei | 2587/529 ≈ 4,89036 |
     | Grundraum 3u statt 6u | 357/73 ≈ 4,89041 |
   - *Die Decke ohne Satz 1.* Ohne Satz 1 enden alle drei Varianten bei 1159/237 ≈ 4,89030. Dann bindet nicht mehr (Q2), sondern eine andere Zeile.
   - *Folgerung.* Für einen deutlichen Schritt Richtung 93/19 ≈ 4,8947 reicht kein Hebel an einem einzelnen Glied von (Q2). Gebraucht wird eine gemeinsame Verbesserung von Q1, Q2 und I3 an der Ecke t = 0, u = 3ρ, D = u. Das deckt sich mit Dots §7.
2. **Die kürzeste Route über 885/181 ist (Q2) allein, und sie ist das richtige erste Ziel für eine Absicherung.**
   - *Was sie braucht.* 445/91 braucht nur §§2.1–2.3, §3.1 und §3.3, dazu (NS) und Lemma F. Nicht gebraucht werden Fables (P2′) und EE, Dots §3.2 (der Preis 12t) und die Elimination von t.
   - *Was sie kostet.* Gegenüber 3027/619 verliert sie nur 3,5·10⁻⁵ in der Steigung.
   - *Unter q = 0.* Auch die bedingte Fassung gewinnt nichts, wenn man Q1 und Q2 einzeln statt Q nimmt: Sie bleibt bei 768/157 (nachgerechnet, `hebel.py`). q = 0 bleibt dabei selbst vermutet.
   - *Was folgt.* Wer einen Teil dieser Kette sichern will, durch eine zweite Gegenlesung oder in Lean, sollte mit (Q2) beginnen.
3. **Satz Q ist für Lean geeignet, wie Satz 1.**
   - *Warum.* Satz Q lebt in einem festen Rahmen. Die Identitäten (4)–(7) sind punktweise Polynomidentitäten in Charakteristik 2, also mit `ring` beweisbar. Der Rest sind Rangschätzungen auf festen Räumen. Lemma F geht nur über die Injektivität aus §3.1 ein, (NS) nur über dim Z_a.
   - *Umfang.* Zusammen mit Satz 1 schätze ich ihn auf den von `SlopePairSpace.lean`.
   - *Warum Lean statt Proben.* Proben helfen hier wenig: In keinem bekannten oder erzeugten Verfahren gibt es ρ_H > 0 oder K₂(H) ≠ 0, und die Preise werden in den Proben höchstens mit Rang 1 berührt.
