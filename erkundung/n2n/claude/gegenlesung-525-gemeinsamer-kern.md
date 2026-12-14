Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung und Rechenprobe zu `erkundung/n2n/chatgpt-525-gemeinsamer-kern.md`

Gegenstand: der Beweisvorschlag (ChatGPT) für R_K(⟨5,2,5⟩) ≥ 38 über jedem Körper K.

**Lesestand.** `main` auf Commit `379ea8c`. Gelesen habe ich nur `CLAUDE.md`, den Gegenstand, `lean/YangBounds/SatzC444Kern.lean` und Jason Yang, arXiv:2609.14393v3 (PDF von arxiv.org). Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `erkundung/n2n/begleitchat-lesenotiz-525.md` und alle übrigen Repo-Dateien, darunter die in §0 und §3.1 des Gegenstands zitierten 424-Dateien. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

**Kurzfassung.** Jeder der vier Abschnitte trägt. Ich habe keinen Fehler gefunden. Es bleiben drei kleine Lücken in der Darstellung, keine davon bricht den Schluss; Reparaturen stehen unten. Der Vorschlag stützt sich auf zwei Bausteine Yangs, Lemma 6 und Lemma 10/Gl. (1). Beide habe ich nachgelesen und für tragfähig befunden. Satz 2 wird nur gebraucht, um Summanden mit einem Nullfaktor auszuschließen, und lässt sich mit derselben Kette ersetzen (§2, Punkt e). Die Rechenprobe bestätigt alle geprüften Formeln. Bei r = 40 tritt zudem genau die Symmetrie (S) aus §3.2 auf; dort habe ich (5), (S) und die Vorzeichen von (7) auch exakt nachgerechnet.

Bezeichnungen wie im Gegenstand: p = (1,z), v = (−z,1)ᵀ, a(x)_t = α_t(xp), b(y)_t = β_t(vyᵀ), Ψ(x,y) = a(x)⊙b(y), J = Ψ(x₀,Y), Q = ker W / J, F_i = Ψ(x_i,·) mod J, l = rk L, h = rk H.

---

## §1 Normalform am generischen inneren Punkt: trägt

a) **Nichtnull-Faktoren, dim ker W = 12:** richtig. Eine minimale Zerlegung hat nur Summanden mit drei Nichtnull-Faktoren.

b) **(SN-L):** richtig. Yangs Trägerargument (Lemma 6) überträgt sich wörtlich. Für jeden Träger S von (β_t(B))_t gibt es ein p ∈ {e₀, e₁} ⊂ K² mit pB ≠ 0, also ist ein 5×5-Minor der Matrix (α_t(e_i p))_{t∈S,i} ein homogenes Polynom vom Grad 5 in p. Es hat Koeffizienten in K und ist nicht null. Nach der Enthomogenisierung bleibt es bei p = (1,z) mit transzendentem z ungleich null. Es gibt nur endlich viele Träger, und B darf über jeder Erweiterung liegen. Das genügt.

c) **(SN-R): Lücke in der Begründung, kein Fehler.** Der Satz über die „invertierbare Koordinatentransformation“ ist knapp. *Reparatur:* Man wendet dasselbe Trägerargument mit vertauschten Rollen direkt an. Für jeden Träger S von (α_t(A))_t mit A ≠ 0 wählt man v ∈ {e₀, e₁} mit Av ≠ 0. Dann ist y ↦ (β_t(v yᵀ))_{t∈S} injektiv, wegen W(…) = (Av) yᵀ. Ein maximaler Minor ist ein Nichtnull-Polynom in v und bleibt bei v = (−z,1)ᵀ ungleich null. Über die Transposition muss man dafür nicht gehen.

d) **Wahl von x₀ und y₀ über F, Injektivität von a und b:** richtig.

e) **§1.2 Basiswechsel und (T):** richtig. Die gedrehte Transposition ist wieder eine Zerlegung, und es gilt Ψ^τ(u,w) = −Ψ(Sw,Ru). Beides habe ich mit zufälligen S und R exakt nachgerechnet (Rechenprobe, Eintrag „(T)“). Für den Schluss wird §1.2 nicht gebraucht.

## §2 Rangbudget: trägt

a) **Yang Gl. (1), also h − l ≤ 8:** richtig. In den Koordinaten des Gegenstands ist f_i = Ψ(x_i,·) genau Yangs f_i der normalisierten Zerlegung, und W ändert sich nur um einen Isomorphismus der Ausgabe. Für Lemma 10 genügt, dass D(e₀₀) invertierbar ist, hier also a(x₀) vollen Träger hat. Yangs Beweis habe ich nachgerechnet. Die h(c)-Terme heben sich wegen c_ii = 0 und c_ji = −c_ij auf, auch in Charakteristik 2. Danach bleibt Σ e_{i,1}u_i ∈ e_{0,1}U, also u = 0. Die Rechenprobe bestätigt zusätzlich rk Φ = 20 + h, also ker Φ = 0 ⊕ ker H.

b) **Eigenes Argument für ρ ≥ 4:** richtig. Es gilt J ∩ f_x(Y) ⊆ {Vektoren in J, die auf I verschwinden}, und dieser Raum hat die Dimension 5 − 4 = 1. Also ist dim(J + f_x(Y)) ≥ 9.

c) **§2.1:**
- **Yangs gedruckter Sternraum ist entartet.** Die Bedingung c_{i,:} = 0 für i ≥ 2 zusammen mit der Antisymmetrie erzwingt Γ = 0. Außerdem ist Yangs Formel H(c) = (0, F₁(c₂₁), …) im ersten Eintrag falsch: richtig ist H(c)₁ = Σ_{j≥2} F_j(c_{1j}). Der Gegenstand vermerkt das zu Recht. Seine Fassung (Einträge nur in Zeile und Spalte 1) ist die richtige, und Yangs Ungleichung dim H(Γ) ≥ (n−2)ρ bleibt gültig.
- **Gleichung (2), dim H(Γ) = 3ρ + δ:** richtig, mit exakter Gleichheit. Die Projektion auf die Einträge 2 bis 4 hat das Bild (im F₁)³, also die Dimension 3ρ. Ihr Kern in H(Γ) ist {(Σ_j F_j u_j, 0, 0, 0) : u_j ∈ N}, also die Dimension δ.
- **Projektion modulo I = im F₁:** richtig. Das Bild von H unter dieser Projektion ist im H̄. H(Γ) liegt im Kern. Daraus folgt h ≥ dim H(Γ) + rk H̄, und rk L̄ = l − ρ, weil I ⊆ im L.
- **Untergrenze für d = 3:** richtig, in jeder Charakteristik. Die Abbildung (C,C') ↦ ((−d, a, b+f), (−a−e, −f, c)) ist bijektiv. Man löst nach d = −p₁, a = p₂, f = −q₂, c = q₃, b = p₃ − f, e = −q₁ − a auf. Also gilt 2 rk H̄ ≥ 2 rk L̄.
- **Gleichung (3), h ≥ l + 2ρ + δ:** folgt richtig. Für δ = 0 ist das Yangs Lemma 13 bei n = 5.

d) **§2.2:** richtig. Aus 8 ≥ h − l ≥ 2ρ + δ ≥ 8 folgen ρ = 4, δ = 0, dim N = 1 und F_j(N) = 0 für j = 1, …, 4. N ist also gemeinsamer Kern. Die Tabelle stimmt, und Yangs Bedingung h ≥ ⌈3l/2⌉ streicht keine Zeile. Die Ränge l und h bleiben beim Wechsel von x₁ … x₄ gleich; auch das bestätigt die Rechenprobe.

e) **Bemerkung zur Abhängigkeit von Yangs Satz 2.** Satz 2 wird in §1 nur benutzt, um r < 37 und Nullfaktoren auszuschließen. Dieselbe Kette leistet das selbst. Für eine minimale Zerlegung der Länge r' ≤ 37 liefert (1) die Ungleichung h − l ≤ 4(r' − 35). Für r' ≤ 36 widerspricht das h − l ≥ 2ρ ≥ 8 sofort. Der Vorschlag braucht von Yang also nur Lemma 6 (mit Cor. 7) und Lemma 10/Gl. (1); Lemma 11 für d = 3 und Lemma 14 rechnet er selbst nach.

## §3 Gemeinsame Geometrie: trägt (§3.2); §3.1 und §3.3 werden nicht gebraucht

a) **§3.1** beschreibt den 424-Beweis. Die zitierten 424-Dateien stehen nicht auf meiner Leseliste; diesen Teil habe ich nicht gegengelesen. Er geht in den Schluss nicht ein.

b) **§3.2:** richtig.
- Ψ(X, y_*) ⊆ J, weil F_i(y_*) = 0 für i ≥ 1. Mit (SN-L) und dim X = dim J = 5 folgt Gleichung (5).
- b(y_*) hat vollen Träger, weil J in jeder Koordinate t Einträge ungleich null hat. Daraus folgen μ_t ≠ 0 und (S).
- E ist injektiv.
- **Rationalität:** N ist der Kern einer Matrix über F = K(z), und y_*, E und μ entstehen durch lineare Algebra über F. Die Ableitung D = d/dz ist auf ganz F definiert. Es wird nichts über dem algebraischen Abschluss differenziert. Die Rechenprobe bestätigt das: mit einer rationalen Wahl y_*(z), ausgewertet bei z + ε, gilt (S) auch in erster Ordnung in ε.

c) **§3.3:** richtig, aber nicht gebraucht. Wegen der Kommutativität von ⊙ gilt Ψ(E⁻¹y₀, Y) = μ⁻¹⊙b(y₀)⊙b(Y) = Ψ(X, y₀). Der Satz „Projektivkorrespondenz … gegenseitig invers“ ist unscharf, hat aber keine Folgen.

## §4 Generische Symmetrie unmöglich: trägt

a) **Gleichung (6):** richtig, mit (Dp)·v = 1 und p·(Dv) = −1. Die Rechenprobe bestätigt (6) exakt.

b) **Gleichung (7):** richtig, mit dem Vorzeichen −[y(Ex)ᵀ + x(Ey)ᵀ]. Das Differenzieren von (S) bei konstantem x ist zulässig, weil α_t, β_t und C_t über K liegen und D auf K verschwindet. In der Rechenprobe bei r = 40 gilt (7) exakt für alle Paare (e_i, e_j) über ℚ und über GF(2³¹).

c) **Vergleich mit `SatzC444Kern.satzC_kern`:** Der Ablauf ist derselbe: Ableitung von (S), Identität (Kl), Quadrik im Kern, (Q+Qᵀ)Eᵀ = 0, und in Charakteristik 2 Additivität und Spann. Das Lean-Vorzeichen (p·Dv)·(e_a(Ee_b)ᵀ + e_b(Ee_a)ᵀ) mit p·Dv = −1 stimmt mit (7) überein. Es gibt zwei Unterschiede, und beide sind zulässig:
- Hier ist μ_t ≠ 0 für alle t. Deshalb entfällt die Lean-Voraussetzung `hb`; ihre Prämisse ist leer, weil kein b_t verschwindet.
- Den Spann der A_t liefert hier die Injektivität von a statt des Lean-Arguments über `identD`.

d) **§4.2:** richtig. μ_t A_ti A_tj = a(e_i)_t · b(Ee_j)_t liegt in P. Die Dimension 15 der Quadriken gilt auch in Charakteristik 2.
- *Vereinfachung (keine Lücke):* Wie in Lean genügt ker W statt P. Es gilt dim ker W = r − 25 = 12 < 15, und das bleibt für jedes r ≤ 39 wahr. Der Teil §4 hängt also nicht von l ab.
- Eine Lean-Fassung für 5×5 wäre damit eine mechanische Portierung von `satzC_kern`: `Fin 4` → `Fin 5`, `card_UTIdx` 10 → 15, `G3` mit 25 statt 16, Voraussetzung r ≤ 39.

e) **§4.3:** richtig.
- Σ_{i≤j} Q_ij(e_j e_iᵀ + e_i e_jᵀ)Eᵀ = (Q + Qᵀ)Eᵀ, und E ist invertierbar.
- In Charakteristik ungleich 2 folgt Q = 0 direkt.
- In Charakteristik 2 ist q additiv und es gilt q(cx) = c²q(x). Die A_t spannen F⁵ auf, also ist q(e_i) = Q_ii = 0. Das braucht weder eine Division durch 2 noch Wurzeln.

f) **Die Zählung ist scharf.** Bei r = 40 hat das Verfahren der Rechenprobe genau die Symmetrie (S). Dort hat die Abbildung q ↦ (μ_t q(A_t))_t den Rang 15 = dim P = 5 + l, also existiert keine Quadrik. Das passt zum Gegenstand: Der Widerspruch entsteht erst bei dim ker W < 15 beziehungsweise dim P < 15.

---

## Rechenprobe

Die Skripte und Ausgaben liegen in diesem Ordner. Gerechnet wird exakt mit Brüchen über ℚ und mit Ganzzahlarithmetik über GF(p) und GF(2³¹). Jeder Lauf brauchte weniger als zwei Minuten.

### Das Verfahren mit 40 Produkten (`verfahren525.py`)

Die Konstruktion hat die Hopcroft–Kerr-Zählung 2n + 3·n(n−1)/2 = 40. Sie ist im zyklisch äquivalenten Format ⟨n,n,2⟩ hergeleitet und nach ⟨5,2,5⟩ umgeschrieben:
- **Je Diagonalblock i** zwei Rang-1-Matrizen e₁(1,−a_i) und (a_i,1)e₂ᵀ. Sie summieren sich zur Einheitsmatrix.
- **Je Paar i < j** drei Rang-1-Matrizen. Ihr Spann enthält, zusammen mit den Diagonalblöcken, die beiden Scheiben M_ij und M_ji. Das Büschel hat det = −st(a_i − a_j)(s − t), also drei verschiedene rationale Wurzeln, sobald a_i ≠ a_j.

Die Konstruktion braucht fünf paarweise verschiedene a_i, also einen Körper mit mindestens fünf Elementen. Die Zerlegungsidentität ist für den ganzen Tensor exakt verifiziert, über ℚ, GF(5), GF(7) und GF(2³¹).

**Abweichung vom Auftrag:** Ein Verfahren mit 40 Produkten und Koeffizienten in GF(2) oder GF(3) habe ich nicht gefunden.
- Die Konstruktion selbst braucht mindestens fünf Körperelemente.
- Eine Flip-Graph-Suche über GF(2) (`flip.py`, `flip2.py`) startete bei 44 Produkten, zusammengesetzt aus ⟨3,2,3⟩, ⟨3,2,2⟩, ⟨2,2,3⟩ und ⟨2,2,2⟩ mit 15, 11, 11 und 7 Produkten. Sie kam in rund 15 Minuten nicht unter 44 und wurde abgebrochen.

Für Charakteristik 2 habe ich deshalb das Verfahren über GF(2³¹) genommen, mit a_i = 0, 1, x, x+1, x² und einem zufälligen z ∈ GF(2³¹). Charakteristik 3 ist nicht abgedeckt.

### Zahlen am zufälligen inneren Punkt (`rechenprobe.py`, `lauf.py`, `lauf_char2.py`, `lauf_vergleich.py`)

Je Verfahren gab es zwei oder drei Läufe mit verschiedenen Zufallswerten. Alle lieferten dieselben Zahlen.

| Verfahren | Körper | r | dim ker W | dim J | dim Q | l | h | ρ | dim N | δ | dim H(Γ) | rk L̄ | rk H̄ | rk Φ | gem. Kern |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Konstruktion | ℚ | 40 | 15 | 5 | 10 | 10 | 20 | 4 | 1 | 0 | 12 | 6 | 8 | 40 | 1 |
| Konstruktion | GF(2³¹) | 40 | 15 | 5 | 10 | 10 | 20 | 4 | 1 | 0 | 12 | 6 | 8 | 40 | 1 |
| ⟨4,2,4⟩ mit Rand | ℚ | 44 | 19 | 5 | 14 | 14 | 26 | 5 | 0 | 0 | 15 | 9 | 11 | 46 | 0 |
| naiv | ℚ | 50 | 25 | 5 | 20 | 20 | 30 | 5 | 0 | 0 | 15 | 15 | 15 | 50 | 0 |

Die Zeile mit r = 44 bettet die Konstruktion für ⟨4,2,4⟩ (26 Produkte) ein und ergänzt Zeile 5 und Spalte 5 naiv mit 18 Produkten.

In allen Läufen gilt (`True`):
- **(1):** 4·5 + h ≤ l + 4·dim Q. Bei r = 40 heißt das 40 ≤ 50.
- **Lemma 10:** rk Φ = 20 + h.
- **(2):** dim H(Γ) = 3ρ + δ.
- **Ränge modulo I:** rk L̄ = l − ρ, rk H̄ ≥ rk L̄, und der Rang der Projektion von H ist gleich rk H̄.
- **(3):** h ≥ dim H(Γ) + rk H̄ ≥ l + 2ρ + δ. Bei r = 40 ist das 20 ≥ 20 ≥ 18.
- **Lemma 13 (n = 5):** h ≥ 2ρ + l.
- **Lemma 11 (d = 4):** 2h ≥ 3l.
- **Lemma 14:** ρ ≥ 4.
- **Yang (2):** 4(r − 35) ≥ h − l.
- **Sonstiges:** (6), (T), W·g = 0, Injektivität von a und b, kein a_t oder b_t ist null, und l und h ändern sich beim Basiswechsel auf F₁ mit maximalem Rang nicht.

Rohdaten: `rechenprobe-ausgabe.txt`, `rechenprobe-ausgabe-char2.txt`, `rechenprobe-ausgabe-vergleich.txt`.

### §3.2 und §4 am Verfahren mit r = 40 (`symmetrie.py`, `lauf_sym.py`)

Das Verfahren hat bei r = 40 einen eindimensionalen gemeinsamen Kern. Daran habe ich mit dualen Zahlen z + ε nachgerechnet; Ergebnisse in `symmetrie-ausgabe.txt` und am Ende von `rechenprobe-ausgabe-char2.txt`:
- (5) Ψ(X, y_*) = J gilt.
- (S) gilt bis zur ersten Ordnung in ε.
- μ_t ≠ 0 für alle t, und E ist invertierbar.
- (7) gilt mit dem Vorzeichen des Gegenstands.
- Die Abbildung auf die Quadriken hat den Rang 15, ihr Kern ist 0.

Alles gilt über ℚ wie über GF(2³¹).

### Synthetischer Test von (2) und (3) mit δ > 0 (`synthetisch.py`)

In allen Verfahren ist δ = 0. Deshalb habe ich die reine lineare Algebra von (2) und (3) zusätzlich an zufälligen Abbildungen F₁ … F₄ : U → F⁷ mit Rängen 1 bis 4 getestet. Getestet wird also die Ungleichungskette, nicht die Maximalität von ρ.

Je Körper gab es 300 Versuche über GF(1000003), GF(2³¹), GF(2) und GF(3), mit 26, 25, 144 und 102 verschiedenen Profilen, alle mit δ > 0. Alle Prüfungen gelten (`synthetisch-ausgabe.txt`).

### Grenzen der Probe

Die Probe ist eine Positivkontrolle und kein Beweis.
- Der innere Punkt ist ein zufälliges Körperelement, nicht transzendent. Er ist nur mit hoher Wahrscheinlichkeit generisch.
- (SN-L) und (SN-R) prüft sie nicht vollständig, sondern nur ihre Folgerungen: a und b sind injektiv, und a(x₀) hat vollen Träger.
- Für ein Verfahren mit r = 37 kann sie nichts sagen.

---

## Gesamturteil

| Abschnitt | Urteil | Bemerkung |
|---|---|---|
| §1 | trägt | (SN-R) knapp begründet; Reparatur in §1 c). §1.2 ist richtig, wird aber nicht gebraucht. |
| §2 | trägt | (2) mit exakter Gleichheit und (3) sind richtig. Yangs gedruckter Sternraum in Lemma 13 ist zu Recht als entartet benannt. |
| §3 | trägt | §3.2 ist richtig, auch die Rationalität. §3.1 habe ich nicht gegengelesen (Dateien nicht auf der Leseliste), §3.3 wird nicht gebraucht. |
| §4 | trägt | (6) und (7) mit Vorzeichen sind richtig, ebenso Charakteristik 2. Vereinfachung: ker W (Dimension 12 < 15) statt P. |

Einen Fehler habe ich nicht gefunden. Der Schluss auf R_K(⟨5,2,5⟩) ≥ 38 trägt nach meiner Gegenlesung, sofern Yangs Lemma 6 und Lemma 10 tragen. Beide habe ich nachgelesen und dabei keinen Fehler gefunden. Lemma 10 bestätigt außerdem die Rechenprobe. Zusammen mit dem hier exakt verifizierten Verfahren mit 40 Produkten (über jedem Körper mit mindestens fünf Elementen) ergäbe sich das Intervall 38 bis 40.

Den Status setze ich nicht. Offen bleiben eine unabhängige Prüfung und gegebenenfalls eine Formalisierung. Für §4 liegt die Vorlage `satzC_kern` nahe; siehe §4 d).

---

## Dateien in diesem Ordner

| Datei | Inhalt |
|---|---|
| `felder.py` | exakte Körper (ℚ, GF(p), GF(2^k)), duale Zahlen, Gauß-Elimination |
| `verfahren525.py` | Konstruktion mit 40 Produkten, Zerlegungsprüfung, naives Verfahren, Variante mit r = 44 |
| `rechenprobe.py` | Invarianten und Prüfungen am inneren Punkt, einschließlich (6), Lemma 10 und (T) |
| `symmetrie.py` | (5), (S), (7) und der Quadrikenrang mit dualen Zahlen |
| `synthetisch.py` | Zufallstest von (2) und (3) mit δ > 0 |
| `lauf.py`, `lauf_char2.py`, `lauf_vergleich.py`, `lauf_sym.py` | Läufe, die die Ausgabedateien erzeugen |
| `flip.py`, `flip2.py` | erfolglose Flip-Graph-Suche über GF(2); nur zur Dokumentation |
| `*-ausgabe*.txt` | Rohausgaben |

Aufruf aus diesem Ordner, mit Python 3 ohne Zusatzpakete: `python3 lauf.py`, `python3 lauf_char2.py`, `python3 lauf_vergleich.py`, `python3 lauf_sym.py`, `python3 synthetisch.py`.
