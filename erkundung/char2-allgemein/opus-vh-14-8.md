Außerhalb der Stufen, ungeprüft, kein Status.

# 14.8 bei a_Ω = 3 und a_Ω = 4

Auftragsnummer: `opus-vh-14-8` ([Auftrag](auftrag-opus-vh-14-8.md)). Lesestand: `main` bei 3c2b60d (Merge #2213). Programme: [opus-vh-14-8/](opus-vh-14-8/), Start mit `sh run.sh` (Laufzeit etwa 15 Minuten auf einem Kern).

Kennzeichnung: **[H]** hier hergeleitet, ohne fremde Prüfung. **[N]** nachgerechnet mit einem Programm des Ordners. **[Ü]** übernommen, mit Quelle. **[V]** vermutet. **(Dot)** markiert Schlüsse, die an Dots nicht gegengelesenem Bericht `chatgpt-f2-verdrehungspreis.md` hängen. R₂(14) ist kein Eingang.

## Ergebnistafel

| Nr. | Aussage | Geltung | Art |
|---|---|---|---|
| E1 | **Kreuzkern und Quotient.** Mit Q = T_K/M_s (dim j) und N = L_K/S_s (dim a) ist der Kern der binären Kreuzabbildung κ: A ⊗ T → L isomorph zum Kern von Ψ: A ⊗ Q → N. Also dim Ker κ ≥ 3j − a. Ist κ injektiv, so gilt 3j ≤ a, bei a ≤ 4 also j = 1. | k = 1, g = 0, h* = 0, jedes a | [H] §1 |
| E2 | **Schranke für j.** j ≤ 2a − 2. Enthält T über K̄ keine Matrix vom Rang eins, gilt sogar j ≤ a − 1. Bei 14.8 also j ≤ 4 (a = 3) und j ≤ 6 (a = 4). | wie E1 | [H] §2, mit [Ü] Astra §2 (Rang-eins-Freiheit von S_s, Kernlemma) |
| E3 | **j = 1 mit Kerngerade, symmetrische Alternative:** fällt vollständig (385 primitive Normalen, keine trägt drei unabhängige G_i). Unabhängig von a. | 14.8, a = 3, 4 | [N] §3.2, nachgerechnet wie Dot §3 |
| E4 | **j = 1 mit Kerngerade, Rang-eins-Alternative, Grad zwei und t = 2:** alle Relationsebenen fallen schon am Eingangstest (1 277 bzw. 11 819 Bahnen). Unabhängig von a. | 14.8, a = 3, 4 | [N] §3.5; Typreduktion für t = 2 (Dot) |
| E5 | **j = 1 mit Kerngerade, Grad eins:** Von 1 303 Bahnen (g, z, U) fallen 1 241 am Eingang, 26 sind entartet, 36 bleiben: Preis 1 drei Bahnen, Preis 2 neunundzwanzig, Preis 4 vier. Dots Normierung (g, z) = (1, 2) verliert nichts. Dots 15 Preis-1-Formen haben in meiner Rechnung alle Preis 1 und bilden genau die drei Preis-1-Bahnen (6 + 6 + 3 Formen). | 14.8 | [N] §3.4 |
| E6 | **Folgerung j = 1, Kerngerade.** Bei a = 3 (Überschuss e = 1) bleiben genau die drei Preis-1-Bahnen. Bei a = 4 (e = 2) bleiben 32 Bahnen (Preis 1 und 2), nur die vier Preis-4-Bahnen fallen. | 14.8 | [N]/[H] §3.6, OQ (Dot) |
| E7 | **j = 1 injektiv (Relationsraum der Kodimension 4):** Die Normaltypen „quadratisch“ und „gemischt“ fallen vollständig am Eingangstest, auch ohne den Rang-zwei-Filter. Die Typen „linear“ und „voll“ (t = 2) bleiben offen. In Stichproben fallen beim vollen Typ alle 200 am Eingang, beim linearen Typ haben alle Überlebenden Preis ≥ 5 > e. | 14.8, a = 3, 4 | [N] §4.4 (quad, gemischt); [V] §4.5 (linear, voll) |
| E8 | **Hängestelle H1 mit Gegenmodell.** Die drei Preis-1-Bahnen bestehen in voller Breite (dim W = 14, k_H = 14) Eingangstest und Outputpreis bei e = 1. Es gibt genau eine fehlende Outputrichtung c (Rang 1, 1, 2). Freie konstante Blöcke und die Ω-Zählung (Rang 18 ≤ 21) schließen sie nicht aus. | a = 3 und a = 4 | [N] §5.1 |
| E9 | **Hängestellen H2, H3.** H2: injektiver Fall, Typen linear und voll (Aufzählung der Relationsräume zu groß, Paartafeln lassen 480 bzw. 1 130 Bahnen stehen). H3: j ≥ 2 (2 ≤ j ≤ 4 bzw. 6), keine Normalform. | 14.8 | [N]/[H] §5.2, §5.3 |

**Gesamt.** 14.8 ist bei a_Ω = 3 und a_Ω = 4 **nicht entschieden**. Ausgeschlossen sind: die symmetrische Alternative, die Rang-eins-Alternative vom Grad zwei und mit zwei bewegten Karten, bei a = 4 die Preis-4-Formen, im injektiven Fall die Typen quadratisch und gemischt. Neu ist die Schranke j ≤ 2a − 2 (E2) und die Gliederung des injektiven Falls (E1, E7). Es bleiben drei Lagen: (H1) j = 1 mit Kerngerade, Rang-eins Grad eins, drei Bahnen bei a = 3 und 32 bei a = 4; (H2) j = 1 injektiv, Typen linear und voll; (H3) 2 ≤ j ≤ 2a − 2. Die Abbruchregel greift an H1: Drei Ansätze ohne Fortschritt sind in `versuche/V-VH148-opus-vh-14-8.md` abgelegt, das Gegenmodell steht in §5.1.

## 0. Eingänge und Notation

[Ü] Notation nach Astra (`../moonshots/astra-verdrehung.md` §§1–3, mit Gegenlesung) und OV (`../moonshots/claude/opus-vh-ersparnis-eins.md` §0). A = F₂³, X = F₂^m, K = F₂(s), K̄ sein algebraischer Abschluss. Eine Stelle hat linke Spalten p, q und rechte Werte u, v; ℓ(s) = p + s q, ρ(s) = u + s v.

- M_s: Transporterraum (G: X_K → A_K mit ℓ × Gρ = 0 an jeder Stelle), n = dim M_s. M₀: binäre Transporter für alle drei Farben, n₀ = dim M₀.
- T: kleinster binärer Matrixraum mit M_s ⊆ T_K. j = dim T − n. Es gilt n − n₀ ≤ 2j (Astra §2).
- S_s = D_s^⊥, Kos = [A]_× M_s ⊆ S_s, dim Kos = 3n, h* = dim S_s − 3n. Hier h* = 0, also Kos = S_s und 3n = m + 1.
- L: binärer Spann der Ω-Outputs. a = a_Ω = dim L − dim S_s. Es gilt [A]_× T ⊆ L (Astra §2).
- k_H = m, ρ_H = 1: genau eine K-Relation Σ r_i^T G_i = 0 zwischen den Transporterzeilen, daher höchstens eine projektive Ausnahmerichtung w₀ (Astra §2, Kernlemma).
- 14.8: (k, g, d, e, h*, n) = (1, 0, 2, 0, 0, 5), m = 14. Jedes 14.8-Verfahren ist verdreht, also j ≥ 1 (`opus-vh-frobenius.md` E3).

[Ü] Astra §2: (i) S_s enthält auch über K̄ keine Matrix vom Rang eins. (ii) Kernlemma: Für G ∈ T_K \ M_s hat C_G: w ↦ [w]_× G mod S_s Rang ≥ 2. Jede Kernrichtung w ≠ w₀ ist gewöhnlich, dann G ≡ w ⊗ ξ mod M_s mit ξ ≠ 0. Astra §3: Bei a = 2 ist j ≤ 2, und es gilt die Dichotomie für eine Kerngerade (Rang-eins-Alternative oder symmetrische Alternative).

[Ü] (Dot) Dots Werkzeuge: Eingangsfixpunkttest (§2.1): W_out = {x ∈ W : τ(A ⊗ x) ⊆ P}, P der Spann aller erlaubten projizierten Produkte; ein echtes Verfahren hat W_out = W. Outputpreis OQ (§2.2): price(L₀) = rank τ(L₀^⊥) mod P_Y ≤ dim L − dim L₀. Polynomnormalform und Familien (§4.1), Ausblenden freier Blöcke (§4.3), Übertrag auf a > 2 (§7). [H] Beide Tests habe ich nachvollzogen: Der Fixpunkttest folgt aus der Brent-Gleichung, weil jedes τ(a ⊗ x) Summe erlaubter Produkte ist; OQ folgt, weil für y ∈ L^⊥ alle Ω-Glieder verschwinden. Beide Tests sind monoton: W ⊆ V ⇒ W_out(W) ⊆ W_out(V).

## 1. Gliederung nach j und nach dem Kreuzkern

[H] **Lemma 1 (Quotient).** Bei h* = 0 ist Ψ: A_K ⊗ Q → N, w ⊗ [G] ↦ [w]_× G mod S_s, wohldefiniert (denn [A]_× M_s = Kos = S_s ⊆ L_K). Die binäre Kreuzabbildung κ: A ⊗ T → L, a ⊗ G ↦ [a]_× G, erfüllt Ker κ_K ≅ Ker Ψ.

*Beweis.* Die Projektion A ⊗ T_K → A ⊗ Q bildet Ker κ_K nach Ker Ψ ab. Sie ist dort injektiv, denn Ker κ ∩ (A ⊗ M_s) = 0 wegen dim Kos = 3n. Sie ist surjektiv: Ist Ψ(x̄) = 0 und x ein Urbild, so liegt κ(x) in S_s = κ(A ⊗ M_s), und man korrigiert x um ein Element von A ⊗ M_s. ∎

Folgerungen [H]:
- dim Ker κ = 3j − rank Ψ ≥ 3j − a.
- **Injektiver Fall.** Ist κ injektiv, so gilt 3(n + j) = dim [A]_× T ≤ dim L = 3n + a, also 3j ≤ a. Bei a ∈ {3, 4} folgt j = 1.
- **j = 1.** Dann ist Ψ = C_G modulo S_s für ein G ∉ M_s. Nach dem Kernlemma hat es Rang 2 oder 3, also ist Ker κ eine Gerade oder null. Bei einer Kerngeraden ist dim L₀ = dim [A]_× T = 3n + 2 und der Outputüberschuss e = a − 2. Im injektiven Fall ist dim L₀ = 3n + 3 und e = a − 3.
- **Symmetrische Familien.** Ker κ besteht aus den Tensoren Σ e_a ⊗ G_a, für die die Matrixfamilie x ↦ (G₁x, G₂x, G₃x) symmetrisch ist. Die Spalten liegen in T. Das ist Astras Beschreibung (§3) für beliebiges j.

Damit gliedert sich 14.8 bei a = 3, 4 in drei Lagen: j = 1 mit Kerngerade (§3), j = 1 injektiv (§4) und j ≥ 2 (§2, §5.3).

## 2. Eine Schranke für j

[H] **Satz J.** Bei k = 1, g = 0, h* = 0 gilt j ≤ 2a − 2. Enthält T_K̄ keine Matrix vom Rang eins, gilt j ≤ a − 1.

*Beweis.* Arbeite über K̄. Sei Σ = P(A) × P(Q) ⊂ P(A ⊗ Q) die Segre-Varietät, dim Σ = 2 + (j − 1) = j + 1. Der Kern P(Ker Ψ) hat in P^{3j−1} Kodimension ≤ a. Nach dem projektiven Dimensionssatz hat Σ ∩ P(Ker Ψ) Dimension ≥ j + 1 − a, sofern diese Zahl ≥ 0 ist. Ein Punkt (w, [G]) dieses Schnitts ist eine Kernrichtung von C_G. Nach dem Kernlemma ist w = w₀ oder G ≡ w ⊗ ξ mod M_s. Der Schnitt liegt also in der Vereinigung zweier Teile.

(a) *Gewöhnlicher Teil.* M_s enthält keine Matrix vom Rang eins: Sonst läge [e]_× (w ⊗ ξ) = (e × w) ⊗ ξ in Kos = S_s, entgegen Astra §2 (i). Darum ist w ⊗ ξ ↦ (w, [w ⊗ ξ]) auf dem Rang-eins-Ort Y ⊂ P(T_K̄) injektiv, und der gewöhnliche Teil hat Dimension ≤ dim Y. Für jedes w ⊗ ξ ∈ T liegt w^⊥ ⊗ ξ = [A]_× (w ⊗ ξ) in L_K̄. Die Vereinigung Z dieser Geraden in P(L_K̄) ist abgeschlossen (Bild einer Inzidenzvarietät der Dimension dim Y + 1, Fasern höchstens eindimensional), also dim Z ≥ dim Y. Z besteht aus Matrizen vom Rang eins und trifft daher P(S_s) nicht. P(S_s) hat in P(L_K̄) Kodimension a. Also dim Z ≤ a − 1 und dim Y ≤ a − 1.

(b) *Ausnahmeteil.* Er liegt in {w₀} × P(D) mit D = {q ∈ Q : Ψ(w₀ ⊗ q) = 0}. Wie bei Astra (§3, Ausnahmerichtung) hat in D der Teil, in dem alle Korrekturen v_i Vielfache von w₀ sind, Kodimension ≤ 1. Er besteht aus Klassen [w₀ ⊗ ξ] mit ξ ∈ Ξ₀ = {ξ : w₀ ⊗ ξ ∈ T_K̄}. Also dim D ≤ dim Ξ₀ + 1. Der Raum w₀^⊥ ⊗ Ξ₀ liegt in L_K̄ und hat Dimension 2 dim Ξ₀. Seine Rang-eins-Elemente bilden eine Segre-Varietät der projektiven Dimension dim Ξ₀. Ihr Schnitt mit P(S_s) ist leer (Astra §2 (i)). Also dim Ξ₀ + (2 dim Ξ₀ − 1 − a) < 2 dim Ξ₀ − 1, das heißt dim Ξ₀ ≤ a − 1 und dim P(D) ≤ a − 1.

Zusammen: j + 1 − a ≤ a − 1, also j ≤ 2a − 2. Ohne Rang-eins-Matrix in T ist Y leer und Ξ₀ = 0, also dim P(D) ≤ 0 und j ≤ a − 1. ∎

Für a = 2 gibt Satz J j ≤ 2, wie Astra §3. Bei 14.8 bleibt nach E1 und Satz J: a = 3 mit j ∈ {1, …, 4}, a = 4 mit j ∈ {1, …, 6}. Bei j ≥ 2 ist Ker κ nicht null (dim ≥ 3j − a ≥ 2), also tritt ein injektiver Fall nur bei j = 1 auf.

## 3. j = 1 mit Kerngerade

### 3.1 Rahmen

[Ü] (Dot §4.2, §7) Bei j = 1 und Kerngerade ist die Auswertung F_all: X → A^n ⊕ F₂ wegen k_H = m injektiv. Ihr Bild W hat Kodimension 2 in F₂^{3n+1}, unabhängig von a. Der Outputüberschuss ist e = a − 2 (§1). [H] Bei n = 5 und t = n − n₀ = 1 gibt es n₀ = 4 konstante Transporter, die konstante Spaltenfamilie hat also Rang r ≤ 4. Dots Form mit r = 5 tritt bei 14.8 nicht auf.

### 3.2 Symmetrische Alternative

[N] Abschnitt S von `pruefe.py` (`symmetrisch.py`): Sym₃-Modell mit den drei Hüllerzeugern G₁, G₂, G₃. Von den 385 primitiven Normalen enden die Fixpunktfolgen in (6, 0) 336-mal, (6, 1, 0) 42-mal und (6, 1, 1) 7-mal. Nie bleiben G₁, G₂, G₃ auf dem Fixpunkt unabhängig. Das reproduziert Dot §3. Der Schluss braucht keinen Outputpreis, gilt also für jedes a.

### 3.3 Die Quotientenpaare

[N] Abschnitt P: Von den 30 primitiven Paaren (f, g), Grad ≤ 2, g/f nicht konstant, verlieren 18 im Projektionstest auf F₂⁴ die ξ-Richtung. 12 bleiben, wie bei Dot §4.1. [N] Abschnitt PF: Jedes der 12 Paare wird über alle Relationsebenen gerechnet. Die sechs Grad-eins-Paare geben jeweils dieselbe Verteilung wie Familie (1, s) in §3.4, die sechs Grad-zwei-Paare fallen jeweils vollständig am Eingang. Damit ist Dots Reduktion auf zwei Typen bei t = 1 unabhängig nachgerechnet. Die Reduktion bei t = 2 auf die Familie H₁ = s G₁ + G_*, H₂ = G₂ + s G_* übernehme ich (Dot).

### 3.4 Grad eins: alle Relationsebenen

[N] Abschnitt D: Dots Schnitt (g, z) = (1, 2) mit allen Unterräumen von F₂⁵, die die ξ-Bedingung erfüllen. Ergebnis 307 Formen, 129 fallen am Eingang, 178 bleiben: Preis 1 bei 15 (r = 2: 12, r = 3: 3), Preis 2 bei 139, Preis 4 bei 24. Das ist Dots Tafel in §5 Zahl für Zahl. Dots 15 Preis-1-Formen: alle Preis 1, drei Bahnen unter Stab(e₁) × GL₂ mit 6, 6 und 3 Formen.

[N] Abschnitt F1: Ohne Dots Normierung durchlaufe ich alle Tripel (g, z, U) bis auf die Gruppe Stab(e₁) im Dualen von GL₃ mal GL₂ (144 Elemente), mit r ≤ 4:

| r | Eingang fällt | Preis 1 | Preis 2 | Preis 4 |
|---:|---:|---:|---:|---:|
| 0 | 7 | – | – | – |
| 1 | 113 | – | – | – |
| 2 | 469 | 2 | 3 | – |
| 3 | 494 | 1 | 18 | 4 |
| 4 | 158 | – | 8 | – |
| Summe | 1 241 | 3 | 29 | 4 |

Dazu 26 entartete Bahnen (Hüllelemente abhängig). Alle 36 Überlebenden haben (g, z) in der Bahn von (1, 2). Dots Normierung verliert also nichts.

[N] Abschnitt FB: Füllt man die übrigen konstanten Blöcke frei auf (bis zur vollen Zahl n₀ = 4), ändern sich bei allen 36 Überlebenden weder Eingangsurteil noch Preis.

### 3.5 Grad zwei und zwei bewegte Karten

[N] Abschnitt F2: Familie H = s G + (1 + s²) G_*, alle 1 303 Bahnen: 1 277 fallen am Eingang, 26 entartet. Abschnitt Z: Familie mit zwei bewegten Karten (t = 2, n₀ = 3, r ≤ 3), 11 889 Bahnen: 11 819 fallen am Eingang, 70 entartet. Kein Überlebender. Das bestätigt Dot §6 auf anderem Weg (alle Relationsebenen statt Einzelrelationstafel).

### 3.6 Bilanz

[H] OQ verlangt price ≤ e = a − 2.
- **a = 3:** Es bleiben die drei Preis-1-Bahnen (Dots 15 Formen). Hängestelle H1.
- **a = 4:** Es fallen nur die vier Preis-4-Bahnen. Es bleiben 32 Bahnen (3 mit Preis 1, 29 mit Preis 2).

Der Schluss hängt an OQ und am Ausblenden der freien Blöcke (Dot). Den zweiten Punkt stützt Abschnitt FB numerisch.

## 4. j = 1 mit injektiver Kreuzabbildung

### 4.1 Rahmen

[H] Bei Ker κ = 0 und j = 1 hat T die Basis G₁, …, G_n, G_+. Die Auswertung F: X → A^{n+1} ist injektiv (k_H = m), ihr Bild hat Dimension m = 3n − 1, also Kodimension 4 in F₂^{3(n+1)}. Der Relationsraum R ist vierdimensional, e = a − 3 ∈ {0, 1}. [Ü] Die konstanten Zeilen sind unabhängig, R ∩ (A* ⊗ M₀) = 0 (Astra §2 und OV Satz 2(a)).

[H] **Monotonie der Hülle.** Für jede Teilmenge R' ⊆ R ist W ⊆ Ann(R'). Mit der Monotonie des Fixpunkttests folgt cl(R') := Ann(Fix(Ann R')) ⊆ R. Insbesondere muss jede einzelne Relation und jedes Relationspaar eine Hülle der Dimension ≤ 4 haben, bei der die Hüllelemente unabhängig bleiben.

### 4.2 Normaltypen

[H] Wähle eine primitive Polynomnormale auf dem bewegten Teil U. Bei t = n − n₀ = 1 ist U zweidimensional, und der Spann der Normalenkoeffizienten ist ein primitiver zweidimensionaler Raum binärer Formen. Vom Grad 1 gibt es nur ⟨1, s⟩. Vom Grad 2 gibt es vier primitive Ebenen; unter GL₂(F₂) ist ⟨1, s²⟩ (die Quadrate) eine Bahn, die anderen drei bilden eine zweite. Das gibt die Normalen
- linear: H = U₁ + s U₂,
- quadratisch: H = U₁ + s² U₂,
- gemischt: H = s U₁ + (1 + s²) U₂.

Bei t = 2 (n₀ = 3) spannen die Koeffizienten den ganzen Raum der Formen vom Grad 2. Ich rechne mit dem vollen Typ H₁ = s U₁ + U₂, H₂ = s U₂ + U₃. Dass jede Lage mit t = 2 in diesen Typ übergeht, habe ich nicht vollständig begründet; da der volle Typ offen bleibt (§5.2), hängt kein Ausschluss daran. [H] k_H = m ist gleichwertig damit, dass R → A*_K, ρ ↦ Σ_i quot_i(s) h_i(ρ), K-Rang 3 hat. `kH_ok` prüft das über GF(2⁸).

### 4.3 Einzel- und Paartafeln

[N] Abschnitt I1 (Hüllen einzelner Relationen; h bewegter Kovektor, E Spann der konstanten Kovektoren):
- linear: 15 Bahnen, alle 11 mit h ≠ 0 erlaubt (Hülle eindimensional);
- quadratisch, gemischt: h vom Rang 1 nur mit E ⊆ H(ρ), h vom Rang 2 nur mit E ⊄ H(ρ);
- voll: 40 Bahnen, 18 erlaubt. Rang 1 nur mit E = 0; bei Rang 2 hängt es am Kernvektor; Rang 3 ist erlaubt.

[N] Abschnitt I2 (Hüllen von Relationspaaren): linear 732 Bahnen, 480 erlaubt; quadratisch 4; gemischt 5; voll 8 012 Bahnen, 1 130 erlaubt.

### 4.4 Quadratisch und gemischt: vollständig

[N] Abschnitt IS (`injektiv.search_t1`): Alle 15 Bahnen der vierdimensionalen R_U ⊂ F₂⁶ (bewegter Teil). Eine scheitert an k_H. Für die übrigen werden die konstanten Kovektoren zuerst durch die lineare Rang-eins-Bedingung aus I1 eingeschränkt (Rang-eins-Relationen verlangen ev(f, ρ) ∈ H(ρ)). Dann werden alle Unterräume bis zur Dimension 4 durchlaufen und der volle Eingangstest angewendet. Beide Typen: kein Überlebender. Ohne den Rang-zwei-Filter aus I1 fallen ebenfalls alle 2 888 Lagen am Eingang. Der Schluss hängt also nur an der Rang-eins-Bedingung, die selbst aus der Monotonie folgt.

### 4.5 Linear und voll: Stichproben

[V] Abschnitt IR, zufällige R mit festen Startwerten: Beim vollen Typ fallen 200 von 200 am Eingang. Beim linearen Typ fallen 138 von 300 am Eingang, 4 an k_H, die übrigen haben Preis 5 bis 10, also mehr als e ≤ 1. Ich vermute, dass beide Typen vollständig fallen. Eine Aufzählung schaffe ich im Rechenblock nicht (§5.2).

## 5. Hängestellen

### 5.1 H1: drei Preis-1-Bahnen (Gegenmodell)

[N] Abschnitt GM: die drei Bahnen in voller Breite (alle vier konstanten Blöcke, m = 14).

| Bahn (g, z, Spalten) | dim W | Eingang | Preis(L₀) | dim L₀ | Preis(L₀ + c) | Rang c | k_H |
|---|---:|---|---:|---:|---:|---:|---:|
| (1, 2, [2, 40]) | 14 | [14, 14] | 1 | 17 | 0 | 1 | 14 |
| (1, 2, [2, 44]) | 14 | [14, 14] | 1 | 17 | 0 | 1 | 14 |
| (1, 2, [2, 4, 24]) | 14 | [14, 14] | 1 | 17 | 0 | 2 | 14 |

Jedes der drei Modelle besteht alle linearen Tests: Fixpunkttest, OQ bei e = 1 und k_H = m. Die fehlende Outputrichtung c ist modulo L₀ eindeutig. Das ist das kleine Gegenmodell der Abbruchregel: Ein lokales Modell, das jeder verfügbare Test durchlässt. Es ist kein Verfahren, Brent außerhalb des Quotienten ist nicht geprüft.

[N] Abschnitt OM (Ansatz 3): Die Ω-Produktblöcke der 42 nicht abhängigen linken Paare haben Dimensionssumme 122 bzw. 108, ihr Spann hat Dimension 19. rank [τ] mod P_Y = 18 ≤ |Ω| ≤ m + 1 + u + a ≤ 21 ([Ü] OV S1, T1). Kein Widerspruch.

Die drei Ansätze (freie Blöcke, Richtung c, Ω-Zählung) stehen in `versuche/V-VH148-opus-vh-14-8.md`. Für einen Ausschluss braucht man Information außerhalb des lokalen Quotienten: die Zuordnung der Ω-Stellen zu ihren linken Paaren und den Brent-Abgleich in den übrigen Koordinaten.

Bei a = 4 kommen die 29 Preis-2-Bahnen dazu. Sie hängen an derselben Stelle.

### 5.2 H2: injektiver Fall, Typen linear und voll

Der Relationsraum hat Kodimension 4 statt 2. Beim linearen Typ sind die Einzelhüllen alle trivial (I1), die Paartafel lässt 480 Bahnen stehen. Beim vollen Typ sind es 1 130. Die konstanten Kovektoren von vier Relationen laufen über einen zu großen Raum für eine Aufzählung in 30 Minuten. Gebraucht wird eine Normalform des vierdimensionalen R unter Stab und GL₂ oder eine stärkere lineare Bedingung aus Tripeln.

### 5.3 H3: j ≥ 2

Satz J lässt 2 ≤ j ≤ 4 (a = 3) und 2 ≤ j ≤ 6 (a = 4). Ker κ hat Dimension ≥ 3j − a ≥ 2. Die Kerngeraden-Dichotomie und Dots Normalform setzen dim Ker κ = 1 voraus und greifen nicht. Ohne Rang-eins-Matrix in T bleibt j ≤ a − 1, also j = 2 bei a = 3 und j ∈ {2, 3} bei a = 4. Mit Rang-eins-Matrix sind die Teile (a) und (b) im Beweis von Satz J die einzigen Quellen von Kernpunkten; für j > a − 1 muss T über K̄ Rang-eins-Matrizen enthalten. Eine Polynomnormalform für mehrere bewegte Rang-eins-Richtungen habe ich nicht.

## 6. Programme, Kontrollen, Gegenproben

Ordner `opus-vh-14-8/`, Python 3 ohne fremde Pakete. `run.sh` ruft `pruefe.py` und `gegenproben.py` auf und vergleicht mit `ref/ausgabe.txt` und `ref/gegenproben.txt`. Rückgabecode 0 bei Gleichheit. Die Module setzen ihren eigenen Ordner auf `sys.path`, darum läuft es auch mit `PYTHONSAFEPATH=1`.

| Datei | Inhalt |
|---|---|
| `gf2.py` | Lineare Algebra über F₂ in Bitmasken, Unterraumaufzählung (2, 5, 16, 67, 374, 2 825 für n = 1…6) |
| `modell.py` | Projektionsmodell: polynomiale Transportergleichungen, Fixpunkttest, Preis OQ |
| `grad1.py` | Rang-eins-Alternative: Familien, Bahnen (g, z, U), Auswertung |
| `paare.py` | 30 Quotientenpaare, Projektionstest, die 12 Paare über alle Relationsebenen |
| `symmetrisch.py` | symmetrische Alternative, 385 primitive Normalen |
| `injektiv.py` | injektiver Fall: Typen, GF(2⁸), k_H, Einzel- und Paarhüllen, Suche |
| `kontrolle.py` | Positivkontrollen auf echten binären Zerlegungen |
| `gegenmodell.py` | die drei Preis-1-Bahnen in voller Breite |
| `pruefe.py` | Treiber für alle Tafeln dieses Berichts |
| `gegenproben.py` | Gegenproben G1–G5 |

[N] **Positivkontrollen** (Abschnitt K): Der 79er (`../steigung-fuenf/pappus/3x2x16-r79-gf2.json`, m = 16) und der verdrehte Zeuge (`../moonshots/claude/opus-vh-ersparnis-eins/zeuge-verdreht.json`, m = 17) erfüllen Brent. Auf dem Bild ihrer Gradeins-Transporter besteht ihr Bild W den Fixpunkttest, ihr Preis gegenüber dem wahren L ist 0, und [A]_× T ⊆ L gilt. Die Tests verwerfen also keine echten Verfahren.

[N] **Gegenproben** (`gegenproben.py`):
- G1: Ein gekipptes Ausgabebit im 79er wird vom Brent-Test erkannt.
- G2 (verfälschte Bedingung): Ersetzt man P durch die Y-Produkte allein, fällt der echte 79er am Eingangstest ([15, 0]). Der Test mit dem richtigen P ist also nicht leer.
- G3 (verfälschte Bedingung): Lässt man die Kreuzprodukte eines Hüllelements aus L₀ weg, bekommt der 79er Preis 3 statt 0.
- G4: 60 zufällige Relationsebenen haben dasselbe Urteil wie ihr Bahnvertreter. Mit einer falschen Symmetrie (Tausch e₁* ↔ e₂*, bewegt w) ändert sich ein Urteil.
- G5 (verfälschte Bedingung): Die umgekehrte Rang-zwei-Bedingung (E ⊆ H) wird von der Einzeltafel widerlegt.

## 7. Verbrauch und Offenlegung

Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke unter 30 Minuten; der längste Einzelblock war die Paartafel des vollen Typs mit etwa 4 Minuten. Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Eingelesen habe ich `CLAUDE.md`, `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, den Auftrag, die vier Eingänge und `versuche/`.
