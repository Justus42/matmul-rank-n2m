Außerhalb der Stufen, ungeprüft, kein Status.

| Bedingung (Quelle) | modelliert | erfüllt |
|---|---|---|
| B1 Randdaten: 21 Klassen vom Gewicht eins, kein Ausnahmeblock, j = 21 (M3e §1) | ja | ja |
| B1′ g = 3, t = B_* = 5, l = 17 (M3e §1) | nein (Invarianten der ganzen Zerlegung) | — |
| B2 D = ⟨ℓ_γ ⊗ ψ_γ⟩ mit dim D = 21, dim Q = 24 (M3e §1) | ja | ja |
| B3 je Klasse genau drei Terme, Linksfaktoren vom Rang eins, Klassen-Brent, Ausgabeform auf dem eigenen Block getragen (M3e §§1, 3) | ja | ja (exakt über F_P) |
| B4 ℓ_γ paarweise verschieden, höchstens elf auf jeder Geraden, die ℓ_γ spannen X* (M3g §2, M3h §1) | ja | ja |
| B5 dim⟨ψ_γ⟩ ≥ 14 ((RI), M3h §1) | ja | ja (15) |
| B6 (1) aus M3h: dim(D ∩ (x ⊗ Y*)) ≤ 1 für jedes x ≠ 0 | ja | ja (Beweis in §4, Stichproben exakt) |
| B7 29 gemischte Terme mit C_s ∈ D^⊥ und Brent im Quotienten: Σ_s C_s(·) Z_s(p,v) = p(v)·id_Q (M3e §3) | ja (numerisch, reell) | **nein**: kein Modell gefunden (§5) |
| B8 Z_s unabhängig, fester Kern Θ(Q) der Dimension 24, Rang genau 5 auf p(v) = 0 mit Kern Θ(Q) (M3e §§3–4) | nein (setzt B7 voraus) | — |
| B9 R(v) zehndimensional, direkte Summe zweier Fünferbilder, R(v) → Q_γ Isomorphismus für alle γ (M3e §2) | nein (setzt B7 voraus) | — |
| B10 Linksränge: keine gemischten Terme vom Linksrang ≤ 1, höchstens ein Term vom Linksrang zwei, also N ∈ {28, 29}; Rang-zwei-Term meidet die ℓ_γ (M3e §3, M3f §§2–3) | nein (setzt B7 voraus) | — |
| B11 keine reine Abbildung; innerhalb eines Typs [L] unabhängige h_i, höchstens fünf Terme je Typ (M3f §1, M3h §1) | nein (setzt B7 voraus) | — |
| B12 Rang-drei-Restbasis b = e = 5, D ∩ (X* ⊗ T(v)) = 0 (M3g §2) | nein (setzt B7 voraus) | — |
| B13 d = dim S_v ∈ {14, 15}; bei d = 14 kein ψ_γ in S_v, bei d = 15 gemeinsamer Träger J_w mit \|J_w\| ≥ 14 (M3e §3, M3f §2, M3h §2) | nein (setzt B7 voraus) | — |
| B14 Sektorzerlegung S_v = ⊕_λ S_λ(v), mindestens 9 bzw. 10 Typen (M3h §2) | nein (setzt B7 voraus) | — |
| B15 Gradbilanzen: deg D_γ = 15, Σ_G u_G ≤ 15, N − 15 ≤ dim K_γ ≤ 14, bei N = 29 Gleichheit (M3g §3, M3h (3)) | nein (setzt B7 voraus) | — |
| B16 Kreuzinzidenzen ≥ 273 bzw. 294, je Typenpaar höchstens zwölf gemeinsame Klassen (M3h §1) | nein (setzt B7 voraus) | — |
| B17 Gruppenbilanzen (6) und Defizite (M3h §3) | nein (setzt B7 voraus) | — |
| B18 Brent in den D-Richtungen, (R) in §3 (in M3e–M3h nicht formuliert) | nein | — |

# M3i: Teilmodell für den Typ 63 + 29 bei ⟨3,3,15⟩, Δ = 0

Autor: Claude (Opus, Claude Code). Lesestand: `main` bei `132ce02020da2c94cddf85c14214a6641bf874b2`. Auftrag: `erkundung/moonshots/auftrag-opus-m3i-teilmodell.md`.

Gelesen habe ich `CLAUDE.md`, den Auftrag, die vier Berichte `chatgpt-m3e-delta-null.md`, `chatgpt-m3f-gesaettigt.md`, `chatgpt-m3g-rang-drei.md` und `chatgpt-m3h-gradbilanzen.md` ganz, meine Gegenlesung `opus-gegenlesung-m3e-m3g.md` ganz und von `opus-m3-rand-333.md` den Anfang bis §5 (Form des früheren Teilmodells). In `versuche/` liegt zu ⟨3,3,m⟩ nichts. `STATUS.md` und `LOG.md` habe ich nicht gelesen.

Verbrauch: keine Subagenten, kein Fremdmodell, kein Lean. Drei Rechenblöcke: Block 1 von 10:19 bis 10:35 UTC, Block 2 von 10:35 bis 11:01 UTC. Block 3 um 11:03 UTC war die exakte Rahmenprüfung `frame.py` in ihrer endgültigen Form; sie braucht wenige Sekunden. Eine Vorfassung lief schon in Block 2. Ins Projektgedächtnis habe ich nichts geschrieben.

**Kurz:** Ich habe kein Modell gefunden, das alle Bedingungen erfüllt, und auch keine Bedingung, an der jede Konstruktion nachweislich scheitert. Alle Konstruktionsversuche scheitern früher als an den Feinbedingungen aus M3e–M3h, nämlich schon an B7: an der Brent-Gleichung im Quotienten Q mit genau 29 gemischten Termen. Das ist ein numerischer Befund und kein Ausschluss. Alle Bedingungen B8–B17 sind Aussagen über Daten, die erst eine Lösung von B7 liefert. Ein Teilmodell, das sie prüft, braucht also zuerst B7.

## 1. Bezeichnungen

**übernommen (Quelle).** Ich nehme die Bezeichnungen von M3e–M3h: X* = K³, V = K³, Y* = K¹⁵. Ein Term ist ein Tripel (L_s, B_s, C_s) mit L_s: V* → X*, B_s: V → Y* und C_s ∈ X ⊗ Y. Brent lautet
\[
  \textstyle\sum_s \varphi(C_s)\,L_s(p)\otimes B_s(v)=p(v)\,\varphi\qquad(\varphi\in X^*\otimes Y^*,\ p\in V^*,\ v\in V).
\]
Das ist die Form, aus der M3e §3 die Gleichung T_{p,v}Θ(q) = p(v)q abliest. D = ⟨ℓ_γ ⊗ ψ_γ⟩, Q = (X* ⊗ Y*)/D, Π ist die Projektion, Z_s(p,v) = Π(L_s(p) ⊗ B_s(v)), und J ist die Menge der 29 gemischten Terme.

## 2. Die Bedingungen aus M3e–M3h

**übernommen (Quelle).** Die Liste in der Tabelle oben fasst die Bedingungen zusammen, die M3e–M3h für den Typ 63 + 29 als notwendig angeben. Im Einzelnen:

1. **Randdaten** (M3e §1): g = 3, t = B_* = 5, j = 21, l = 17, ε₁ = 0. Es gibt 21 gewöhnliche Klassen vom Gewicht eins und keinen Ausnahmeblock. Es gilt dim D = 21 und dim Q = 24.
2. **Klassen** (M3e §§1, 3): Jede Klasse hat genau drei Terme mit Linksfaktor in Kℓ_γ. Für die Ausgabeform ℓ_γ ⊗ ψ_γ gilt die Klassen-Brent-Gleichung, und die Form ist auf ihrem Block getragen. Außer den 63 Klassentermen gibt es keine Terme vom Linksrang ≤ 1.
3. **29 gemischte Terme, fester Kern** (M3e §§3–4): Die Z_s, s ∈ J, sind unabhängig, und es gilt T_{p,v}Θ(q) = p(v)q. Bei generischem p ⊥ v hat T_{p,v} Rang fünf und Kern Θ(Q), mit dim Θ(Q) = 24. Ferner ist H = K²⁹/Θ(Q) fünfdimensional, R(v) ≅ H ⊗ v^⊥ hat Dimension 10, und R(v) → Q_γ ist für jedes γ ein Isomorphismus.
4. **Linksränge** (M3e §3, M3f §§2–3): Mindestens 28 Terme haben Linksrang drei, höchstens einer hat Linksrang zwei. Ein Rang-zwei-Bild enthält kein ℓ_γ.
5. **Keine reine Abbildung** (M3h §1, verschärft M3f §1): Innerhalb eines projektiven Linkstyps [L] sind die h_i unabhängig, also hat jeder Typ höchstens fünf Terme.
6. **Restbasis** (M3g §2): Die Rang-drei-Terme erzeugen H. Es gilt b = e = 5 und D ∩ (X* ⊗ T(v)) = 0.
7. **Rechtsbedingungen** (M3e §3, M3f §2, M3h §2): d = dim S_v ∈ {14, 15}. Bei d = 14 liegt kein ψ_γ in S_v. Bei d = 15 haben alle ψ_γ den gemeinsamen Träger J_w, und es gilt \|J_w\| ≥ 14.
8. **Sektorzerlegung** (M3h (5)): S_v = ⊕_λ S_λ(v) nach Typen [L]. Jeder Typ trägt außerhalb von T höchstens eine Dimension bei, zusammen 9 bzw. 10.
9. **Gradbilanzen** (M3g §3, M3h (3)): deg D_γ = 15, Σ_G u_G ≤ 15 und N − 15 ≤ dim K_γ ≤ 14. Bei N = 29 gilt Gleichheit, also Gradsumme 15 und K_γ = Θ(Q^lin_γ). Dazu kommen die Kreuzinzidenzzählung (≥ 273 bzw. 294) und die Grenze von zwölf gemeinsamen Klassen je Typenpaar.
10. **(1) aus M3h**: dim(D ∩ (x ⊗ Y*)) ≤ 1 für jedes x ≠ 0. Daraus folgen höchstens elf ℓ_γ auf jeder Geraden, und die ℓ_γ sind verschieden. Ferner gilt dim⟨ψ_γ⟩ ≥ 14 nach (RI).
11. **Gruppenbilanzen** (M3h (6)): Θ^{-1}(K_{γ,G}) ⊆ Π(ℓ_γ ⊗ S_G(v)), k_G ≤ s_G und Σ_G(s_G − k_G) = d − dim K_γ, mit den dort ausgerechneten Defiziten.

## 3. Brent zerfällt in drei Teile

**hergeleitet.** Sind die Randdaten und die Klassen (Punkte 1, 2) gegeben, so ist Brent äquivalent zu drei Gleichungssystemen:

- **(K) Klassen-Brent.** Nach M3e §1 hat eine Klasse genau drei Terme, und Σ_{s∈γ} φ_γ(C_s) c_s(p) B_s(v) = p(v)ψ_γ mit L_s(p) = c_s(p)ℓ_γ. Daraus folgt: Die c_s bilden eine Basis von V, und B_s = λ_s c̃_s ⊗ ψ_γ mit der Dualbasis c̃_s. Insbesondere liegt L_s(p) ⊗ B_s(v) in D. Die Klassenterme verschwinden also im Quotienten. Das ist der Spezialfall „genau drei Terme" der allgemeineren Aussage in M3e §2.
- **(Q) Brent im Quotienten.** Man projiziert Brent mit Π. Die Klassenterme fallen weg, und für s ∈ J gilt C_s ∈ D^⊥ (Anmerkung A1 der Gegenlesung). Es bleibt
\[
 \textstyle\sum_{s\in J} Z_s(p,v)\otimes C_s \;=\; p(v)\,\mathrm{id}_Q\quad\text{in }\operatorname{Hom}(V^*\otimes V,Q)\otimes Q^* .
\]
  Gleichwertig: Die 29 Abbildungen Z_s spannen einen Raum auf, der alle reinen Abbildungen p(v)q enthält. Das ist B7.
- **(R) Brent in den D-Richtungen.** Wähle ein Komplement W von D, und sei pr_γ der Koeffizient von ℓ_γ ⊗ ψ_γ in der Zerlegung D ⊕ W. Für φ ∈ W setze β_{γ,φ}(p,v) = pr_γ Σ_{s∈J} φ(C_s) L_s(p) ⊗ B_s(v). Die W-Anteile φ(C_s) der Klassenterme sind frei. Die D-Komponente von Brent verlangt dann genau: Für jedes γ liegen alle 24 Bilinearformen β_{γ,φ} in dem dreidimensionalen Raum Δ_γ = ⟨c_s ⊗ c̃_s : s ∈ γ⟩ der Formen, die in der Klassenbasis diagonal sind. Für φ ∈ D ist Brent durch (K) und C_s ∈ D^⊥ schon erfüllt.

**gerechnet.** Zur Größe von (R): Je Klasse müssen 24 Formen aus dem neundimensionalen Raum in einem gemeinsamen Δ_γ liegen. Δ_γ variiert in einer sechsdimensionalen Familie. Das sind erwartet 24 · 6 − 6 = 138 Bedingungen je Klasse, zusammen 2898. Diese Zählung behauptet keine Unabhängigkeit.

**hergeleitet.** Alle Bedingungen aus M3e–M3h sind Aussagen über die Daten von (Q): D, die L_s, B_s und Θ. Keine nennt Δ_γ oder die D-Komponenten. Aus (Q) mit 29 unabhängigen Z_s folgt sofort, dass T_{p,v} auf p(v) = 0 den Kern Θ(Q) enthält, also höchstens Rang fünf hat. Die Teile „Rang genau fünf", „R(v) → Q_γ Isomorphismus" und alles Weitere sind zusätzliche Bedingungen an eine Lösung von (Q). In der Sprache des Auftrags: Ein Modell aller Bedingungen aus M3e–M3h ist eine Lösung von (K) und (Q) mit diesen Zusatzeigenschaften. Was dann noch fehlt, ist (R).

## 4. Exaktes Rahmenmodell über F_P

**gerechnet.** P = 2³¹ − 1, Programm `frame.py` (Anhang). Ich setze Y* = Sym⁴(X*) mit der Monombasis, wähle 21 zufällige Punkte ℓ_γ ∈ F_P³ und setze ψ_γ = ℓ_γ⁴. Dann ist D = ⟨ℓ_γ ⊗ ℓ_γ⁴⟩ das Bild der Polarisierung Sym⁵(X*) → X* ⊗ Sym⁴(X*). Die Klassenterme sind L = ℓ_γ ⊗ e_a und B = e_a* ⊗ ψ_γ mit a = 1, 2, 3, ihre C_s sind dual zur Basis d_γ von D. Ergebnis:

| Prüfung | Ergebnis |
|---|---|
| dim D, dim Q | 21, 24 |
| D hängt nicht von den Punkten ab (Rang von D zusammen mit einem zweiten Punktesatz) | 21, also ja |
| Rang der ℓ_γ (spannen X*) | 3 |
| Rang der ψ_γ | 15 |
| ℓ_γ paarweise verschieden; größte Zahl von ℓ_γ auf einer Geraden | ja; 2 |
| (1) an den 21 Klassenpunkten, an 20 Zufallspunkten, an 200 Punkten eines Büschels | jeweils genau 1 |
| Trägerbedingung ⟨d_δ, C_s⟩ = δ_{γδ} für die 63 Klassenterme | erfüllt |
| Klassen-Brent (K) für alle φ ∈ D, 63 explizite Terme | erfüllt |

**hergeleitet.** (1) gilt für jedes x über \(\bar K\), sofern char K > 5 ist. Angenommen, x ⊗ y liegt in D, also x ⊗ y = (1/5) Σ_i e_i ⊗ ∂_i F mit F ∈ Sym⁵. Dann gilt ∂_i F = 5x_i y. Mit Euler folgt F = x̂·y, wobei x̂ = Σ x_i X_i. Daraus ergibt sich x̂ ∂_i y = 4x_i y für alle i. Also teilt x̂ das y, und Induktion gibt y ∈ Kx̂⁴. Der Schnitt ist daher genau K(x ⊗ x⁴). Die Stichproben bestätigen das.

**Einschätzung.** Bei diesem D ist (1) an **jedem** x scharf. Nach (MM) ist dann jede Ebene ker x so knapp wie eine Klassenebene. Für die gemischten Terme ist das vermutlich eine schlechte Wahl, und die Zahlen in §5 passen dazu. Ein D mit D ∩ (x ⊗ Y*) = 0 für generisches x ließe sich ebenso exakt bauen, etwa mit zufälligen ψ_γ. Dann ist (1) aber nur an Stichproben prüfbar und nicht für alle x.

## 5. Die gemischten Terme: Brent im Quotienten mit 29 Termen

**gerechnet.** Ich habe (Q) über ℝ als Ausgleichsproblem gelöst. Die Unbekannten sind die L_s, B_s und C_s ∈ X ⊗ Y. Q wird mit D^⊥ identifiziert, über den orthogonalen Projektor P_D. Die Zielgröße ist das Residuum Σ_s P_D(L_s ⊗ B_s) ⊗ C_s − id_V ⊗ P_D; das Quadrat seiner Norm ist bei der Lösung null, das Ziel selbst hat Normquadrat 72. Verfahren ist Levenberg–Marquardt mit analytischer Jacobimatrix (Programme `lm2.py`, `lm3.py`, Varianten im Anhang). D ist entweder fest oder wird mitoptimiert (dann über 21 · 18 Parameter ℓ_γ, ψ_γ, mit Differenzenquotienten). Die Ergebnisse, Restquadrat am Ende des Laufs:

| D | Terme | Iterationen | Restquadrat | Verlauf am Ende |
|---|---|---|---|---|
| fest, generisch | 29 | 40 | 26,2 | flach |
| fest, generisch | 36 | 80 | 9,1 | langsam fallend |
| fest, generisch | 45 | 70 | 3,9 | fallend |
| fest, generisch | 60 | 30 | 0,22 | fallend |
| fest, Veronese (§4) | 29 | 220 / 85 (zwei Starts) | 13,2 / 13,9 | flach, Dämpfung 10⁻⁶ |
| fest, Veronese | 36 | 85 | 1,12 | flach |
| fest, Veronese | 40 | 200 | 0,0023 | fallend |
| fest, Veronese | 45 | 55 | 0,099 | fallend |
| mitoptimiert, Start generisch | 29 | 170 / 70 / 275 (drei Starts) | 15,4 / 14,9 / 12,9 | flach |
| mitoptimiert, Start generisch | 32 | 230 | 11,3 | flach |
| mitoptimiert, Start Veronese | 29 | 240 | 13,0 | flach |

**gerechnet.** Mit 29 Termen bleibt jeder Lauf bei einem Restquadrat zwischen 12,9 und 15,4 stehen, bei verschwindender Dämpfung. Das sind lokale Minima, keine Lösungen. Mit Veronese-D fällt das Residuum ab etwa 40 Termen gegen null, mit generischem D erst ab etwa 60. Ein Vorlauf mit alternierenden kleinsten Quadraten (`als.py`, nicht im Anhang) blieb schon bei 48 Termen stecken und ist als Maßstab unbrauchbar.

**Einschätzung.** Das ist kein Beweis, dass (Q) mit 29 Termen unlösbar ist. Zerlegungen von Matrixtensoren sind numerisch notorisch schwer zu finden, und sieben Läufe mit 29 Termen sind wenig. Die Läufe zeigen aber, wo die Schwierigkeit liegt. Auf der Quadrik p(v) = 0 müssen die 29 Rang-eins-Tensoren L_s(p) ⊗ B_s(v) in D plus einem Fünferraum liegen. Ein generischer 26-dimensionaler Unterraum von X* ⊗ Y* enthält keinen Rang-eins-Tensor: Die Segre-Varietät ℙ² × ℙ¹⁴ hat Dimension 16, und 16 + 25 − 44 < 0. Der Raum D ⊕ (5) enthält dagegen die 21 Tensoren ℓ_γ ⊗ ψ_γ und für jedes (p, v) auf der Quadrik 29 weitere, die sich mit (p, v) bewegen. D und der Fünferraum müssen also in sehr besonderer Lage sein. Weder das generische D noch das Veronese-D noch das mitoptimierte D meiner Läufe erreichen das.

## 6. Ergebnis

**offen.** Keine der beiden Alternativen des Auftrags ist erreicht.

- Ein Modell aller Bedingungen aus M3e–M3h habe ich nicht. Exakt über F_P erfüllt sind nur die Bedingungen, die das Modell ohne gemischte Terme abbildet (B1–B6). Mit ihnen ist auch (K) erfüllt.
- Eine Bedingung, an der *jeder* Konstruktionsversuch scheitert, kann ich nicht belegen. Alle meine Versuche scheitern an derselben Stelle: an (Q) mit genau 29 Termen, also an der Zerlegung 24 + 5. Das liegt vor allen Feinbedingungen B8–B17. Diese sind Folgerungen aus (Q) oder Zusatzbedingungen an eine Lösung von (Q) und konnten deshalb nicht geprüft werden.

**Einschätzung.** Weitere Zählungen im Stil von M3e–M3h setzen eine Lösung von (Q) voraus. Ohne eine solche Lösung bleibt offen, ob ihre Bedingungen zusammen erfüllbar sind. Ein lohnenderer nächster Schritt wäre ein direkter Angriff auf (Q): eine untere Schranke für den „Quotientenrang" von ⟨3,3,15⟩ modulo V ⊗ V* ⊗ D, für alle D mit den Randdaten B2–B6. Ist sie ≥ 30, ist der Typ 63 + 29 ausgeschlossen. Andernfalls wäre eine gezielte Suche nach einem 29-Term-Zeugen nötig, etwa mit dem Typenansatz aus M3h (wenige Linksklassen [L] und D mit vielen Eigenlinien-Koinzidenzen). Ist dann auch (R) erfüllt, hätte man ein Verfahren der Länge 92. R(⟨3,3,15⟩) ≥ 93 folgt aus diesem Bericht nicht.

## Anhang: Programme

### `frame.py` (exakt, F_P)

```python
# Exact check of the frame data (D, 63 class terms) over F_P, P = 2^31 - 1.
import random, itertools
P = 2**31 - 1
random.seed(20261218)
def rank(rows):
    M = [[x % P for x in r] for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((r for r in range(rk, len(M)) if M[r][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], P - 2, P)
        M[rk] = [x * inv % P for x in M[rk]]
        for r in range(len(M)):
            if r != rk and M[r][c]:
                f = M[r][c]; M[r] = [(x - f * y) % P for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk
MON = [m for m in itertools.product(range(5), repeat=3) if sum(m) == 4]   # basis of Y* = Sym^4
from math import factorial
def quartic(l):   # coefficients of (l.x)^4 in the monomial basis
    return [factorial(4) // (factorial(m[0]) * factorial(m[1]) * factorial(m[2])) *
            pow(l[0], m[0], P) * pow(l[1], m[1], P) * pow(l[2], m[2], P) % P for m in MON]
NG = 21
ell = [[random.randrange(1, P) for _ in range(3)] for _ in range(NG)]
psi = [quartic(l) for l in ell]
def kron(a, b): return [x * y % P for x in a for y in b]
D = [kron(ell[g], psi[g]) for g in range(NG)]          # elements of X* (x) Y*, index (i,k)
out = {}
out['dim D'] = rank(D)
out['dim Q'] = 45 - out['dim D']
out['rank ell (span X*)'] = rank(ell)
out['rank psi'] = rank(psi)
# pairwise distinct points, max number on a line
def cross(a, b): return [(a[1]*b[2]-a[2]*b[1]) % P, (a[2]*b[0]-a[0]*b[2]) % P, (a[0]*b[1]-a[1]*b[0]) % P]
out['ell pairwise distinct'] = all(any(cross(ell[a], ell[b])) for a in range(NG) for b in range(a))
mx = 2
for a in range(NG):
    for b in range(a):
        n = cross(ell[a], ell[b]); c = sum(1 for g in range(NG) if sum(x*y for x, y in zip(n, ell[g])) % P == 0)
        mx = max(mx, c)
out['max points on a line'] = mx
# Veronese: D equals the polarised Sym^5 (D does not depend on the chosen points)
ell2 = [[random.randrange(1, P) for _ in range(3)] for _ in range(NG)]
D2 = [kron(l, quartic(l)) for l in ell2]
out['D independent of points'] = rank(D + D2) == 21
# (1): dim D cap (x (x) Y*) <= 1, tested at the 21 class points and at random x
def meet(x):
    rows = D + [kron(x, [1 if j == k else 0 for j in range(15)]) for k in range(15)]
    return 21 + 15 - rank(rows)
out['(1) at class points'] = sorted(set(meet(l) for l in ell))
out['(1) at 20 random x'] = sorted(set(meet([random.randrange(P) for _ in range(3)]) for _ in range(20)))
# (1) for all x: proof in the report; here 200 points of a pencil
out['(1) on 200 points of a pencil'] = sorted(set(meet([1, t, 0]) for t in range(200)))
# class terms, built explicitly: L = ell_g (x) e_a, B = e_a^* (x) psi_g, C_s = dual vector of d_g
def solve(A, b):   # A square, mod P
    n = len(A); M = [A[r][:] + [b[r]] for r in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] % P)
        M[c], M[piv] = M[piv], M[c]; inv = pow(M[c][c], P - 2, P); M[c] = [x * inv % P for x in M[c]]
        for r in range(n):
            if r != c and M[r][c]:
                f = M[r][c]; M[r] = [(x - f * y) % P for x, y in zip(M[r], M[c])]
    return [M[r][n] for r in range(n)]
Gram = [[sum(x * y for x, y in zip(D[a], D[b])) % P for b in range(NG)] for a in range(NG)]
Cdual = []
for g in range(NG):
    coef = solve(Gram, [1 if h == g else 0 for h in range(NG)])
    Cdual.append([sum(coef[h] * D[h][t] for h in range(NG)) % P for t in range(45)])
terms = []   # (L[a][i], B[b][k], C[(i,k)])
for g in range(NG):
    for a in range(3):
        L = [[ell[g][i] if aa == a else 0 for i in range(3)] for aa in range(3)]
        B = [[psi[g][k] if bb == a else 0 for k in range(15)] for bb in range(3)]
        terms.append((g, L, B, Cdual[g]))
def pair(x, y): return sum(u * w for u, w in zip(x, y)) % P
out['support: <d_delta,C_s> = delta'] = all(pair(D[h], C) == (1 if h == g else 0) for (g, L, B, C) in terms for h in range(NG))
ok = True
for h in range(NG):                       # output form phi = d_h, test Brent coefficientwise in p_a v_b
    for a in range(3):
        for b in range(3):
            lhs = [0] * 45
            for (g, L, B, C) in terms:
                c = pair(D[h], C)
                if c:
                    for i in range(3):
                        for k in range(15):
                            lhs[i * 15 + k] = (lhs[i * 15 + k] + c * L[a][i] * B[b][k]) % P
            rhs = D[h] if a == b else [0] * 45
            ok &= lhs == rhs
out['class Brent on all of D (63 terms, explicit)'] = ok
out['class terms per class'] = 3
for k, v in out.items(): print(k, ':', v)
```

Die Klassenterme werden explizit gebaut. C_s ist der Dualvektor zu d_γ (über die Gram-Matrix). Brent wird für jede Basisform d_h von D koeffizientenweise in p_a v_b geprüft; wegen der Linearität in φ genügt die Basis. Ausgabe:

```
dim D : 21
dim Q : 24
rank ell (span X*) : 3
rank psi : 15
ell pairwise distinct : True
max points on a line : 2
D independent of points : True
(1) at class points : [1]
(1) at 20 random x : [1]
(1) on 200 points of a pencil : [1]
support: <d_delta,C_s> = delta : True
class Brent on all of D (63 terms, explicit) : True
class terms per class : 3
```

### `lm3.py` (Brent im Quotienten, D mitoptimiert)

Aufruf `python3 lm3.py seed NS iters`.

```python
import numpy as np, sys, time
# joint LM: relaxed Q-Brent with D optimised; projector formulation
seed=int(sys.argv[1]); NS=int(sys.argv[2]); iters=int(sys.argv[3])
NG=21; rng=np.random.default_rng(seed)
nL,nB,nC=NS*9,NS*45,NS*45; nx=nL+nB+nC; nd=NG*18
def Pof(d):
  l=d[:NG*3].reshape(NG,3); psi=d[NG*3:].reshape(NG,15)
  Dm=np.einsum('gi,gk->gik',l,psi).reshape(NG,45)
  return np.eye(45)-Dm.T@np.linalg.solve(Dm@Dm.T,Dm)
def unpack(x): return x[:nL].reshape(NS,9),x[nL:nL+nB].reshape(NS,45),x[nL+nB:].reshape(NS,45)
def LB(L,B): return np.einsum('sai,sbk->sabik',L.reshape(NS,3,3),B.reshape(NS,3,15)).reshape(NS,9,45)
I9=np.eye(3).ravel()
def res(x,P):
  L,B,C=unpack(x); Z=LB(L,B)@P  # s,ab,ik
  return (np.einsum('sbi,sc->bic',Z,C)-I9[:,None,None]*P[None]).ravel()
def jacx(x,P):
  L,B,C=unpack(x); L3=L.reshape(NS,3,3); B3=B.reshape(NS,3,15)
  Z=LB(L,B)@P
  P4=P.reshape(3,15,45)
  BP=np.einsum('sbk,ikm->sbim',B3,P4)
  dL=np.einsum('sbim,sc,ae->ebmcsai',BP,C,np.eye(3)).reshape(9*45*45,nL)
  LP=np.einsum('sai,ikm->sakm',L3,P4)
  dB=np.einsum('sakm,sc,be->aemcsbk',LP,C,np.eye(3)).reshape(9*45*45,nB)
  dC=np.einsum('sbi,cd->bicsd',Z,np.eye(45)).reshape(9*45*45,nC)
  return np.hstack([dL,dB,dC])
x=rng.standard_normal(nx)*0.5; d=rng.standard_normal(nd)
if len(sys.argv)>4:
  z=np.load(sys.argv[4]); x=z['x']; d=z['d']
P=Pof(d); r=res(x,P); f=r@r; mu=1.0; t0=time.time()
for it in range(iters):
  Jx=jacx(x,P); eps=1e-7; Jd=np.zeros((len(r),nd))
  for t in range(nd):
    dd=d.copy(); dd[t]+=eps; Jd[:,t]=(res(x,Pof(dd))-r)/eps
  J=np.hstack([Jx,Jd]); A=J.T@J; g=J.T@r; dg=np.diag(A)+1e-9
  while True:
    dz=np.linalg.solve(A+mu*np.diag(dg),-g)
    xn=x+dz[:nx]; dn=d+dz[nx:]; Pn=Pof(dn); rn=res(xn,Pn); fn=rn@rn
    if fn<f: x,d,P,r,f=xn,dn,Pn,rn,fn; mu=max(mu/3,1e-12); break
    mu*=4
    if mu>1e14: break
  l=d[:NG*3].reshape(NG,3); psi=d[NG*3:].reshape(NG,15)
  l/=np.linalg.norm(l,axis=1,keepdims=True); psi/=np.linalg.norm(psi,axis=1,keepdims=True)
  d=np.concatenate([l.ravel(),psi.ravel()]); P=Pof(d); r=res(x,P); f=r@r
  if it%5==0: print(it,f,mu,round(time.time()-t0),flush=True)
  if f<1e-26: break
  if it%20==19: np.savez('lm3_%d_%d.npz'%(seed,NS),x=x,d=d)
print('final',f); np.savez('lm3_%d_%d.npz'%(seed,NS),x=x,d=d)
```

**Varianten.**
- `lm4.py` (Veronese-D fest): Der Startwert ist d = VER(rng) mit ψ_γ = (ℓ_γ-Monome vom Grad 4) statt eines Zufallsvektors. Die Differenzenspalten für d entfallen (J = Jx), und der Schritt lässt d unverändert (dn = d).
- `lm5.py` (D mitoptimiert, Start Veronese): wie `lm3.py`, nur mit dem Veronese-Startwert.
- `lm2.py` (fester generischer D): dieselbe Gleichung mit einer Orthonormalbasis F von D^⊥, also C_s ∈ K²⁴ und Ziel id_V ⊗ id_24. Das Normquadrat des Ziels ist ebenfalls 72.

Die Varianten erzeugt dieses Skript aus `lm3.py`:

```python
s=open('lm3.py').read()
ver='''import itertools
MON=[m for m in itertools.product(range(5),repeat=3) if sum(m)==4]
l0=rng.standard_normal((NG,3)); p0=np.array([[np.prod(l0[g]**np.array(m)) for m in MON] for g in range(NG)])
x=rng.standard_normal(nx)*0.5; d=np.concatenate([l0.ravel(),p0.ravel()])'''
old="x=rng.standard_normal(nx)*0.5; d=rng.standard_normal(nd)"
open('lm5.py','w').write(s.replace(old,ver))
s4=s.replace(old,ver).replace("  Jx=jacx(x,P); eps=1e-7; Jd=np.zeros((len(r),nd))\n  for t in range(nd):\n    dd=d.copy(); dd[t]+=eps; Jd[:,t]=(res(x,Pof(dd))-r)/eps\n","  Jx=jacx(x,P)\n")
s4=s4.replace("J=np.hstack([Jx,Jd])","J=Jx").replace("dn=d+dz[nx:]","dn=d")
open('lm4.py','w').write(s4)
```

### `lm2.py` (fester generischer D)

```python
import numpy as np, sys, time
seed=int(sys.argv[1]); NS=int(sys.argv[2]); iters=int(sys.argv[3]); optD=int(sys.argv[4])
NG=21
rng=np.random.default_rng(seed)
d0=rng.standard_normal(NG*18)
def Fof(d):
  l=d[:NG*3].reshape(NG,3); psi=d[NG*3:].reshape(NG,15)
  Dm=np.array([np.outer(l[g],psi[g]).ravel() for g in range(NG)])
  q,_=np.linalg.qr(Dm.T,mode='complete'); return q[:,NG:].reshape(3,15,24)
nL,nB,nc=NS*9,NS*45,NS*24; n=nL+nB+nc
tgt=np.einsum('ab,jk->abjk',np.eye(3),np.eye(24))
def unpack(x):
  return x[:nL].reshape(NS,3,3),x[nL:nL+nB].reshape(NS,3,15),x[nL+nB:].reshape(NS,24)
def res(x,F3):
  L,B,c=unpack(x)
  Z=np.einsum('sai,sbk,ikj->sabj',L,B,F3,optimize=True)
  return (np.einsum('sabj,sm->abjm',Z,c)-tgt).ravel()
def jac(x,F3):
  L,B,c=unpack(x)
  Z=np.einsum('sai,sbk,ikj->sabj',L,B,F3,optimize=True)
  BF=np.einsum('sbk,ikj->sbij',B,F3,optimize=True)
  dL=np.einsum('sbij,sm,ac->abjmsci',BF,c,np.eye(3),optimize=True).reshape(-1,nL)
  LF=np.einsum('sai,ikj->sakj',L,F3,optimize=True)
  dB=np.einsum('sakj,sm,bd->abjmsdk',LF,c,np.eye(3),optimize=True).reshape(-1,nB)
  dc=np.einsum('sabj,mn->abjmsn',Z,np.eye(24),optimize=True).reshape(-1,nc)
  return np.hstack([dL,dB,dc])
x=rng.standard_normal(n)*0.5; d=d0.copy(); F3=Fof(d)
mu=1.0; r=res(x,F3); f=r@r; t0=time.time()
for it in range(iters):
  J=jac(x,F3); g=J.T@r; A=J.T@J
  while True:
    dx=np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-9),-g)
    r2=res(x+dx,F3); f2=r2@r2
    if f2<f: x=x+dx; r=r2; f=f2; mu=max(mu/3,1e-12); break
    mu*=4
    if mu>1e12: break
  if it%10==0: print(it,f,mu,round(time.time()-t0),flush=True)
  if f<1e-24: break
print('final',f)
```

In den Läufen der Tabelle stand bei `lm2.py` immer optD = 0. Den Zweig für optD = 1 (Gradientenschritt auf D) habe ich hier weggelassen, er wurde nicht benutzt.
