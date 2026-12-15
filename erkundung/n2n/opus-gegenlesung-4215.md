Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung ⟨4,2,15⟩: letztes Profil und Kernschranke auf D₀

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-4215.md`.
Gegenstand: `erkundung/n2n/chatgpt-4215-letztes-profil.md`, im Folgenden „der Bericht“.

## Lesestand

Der erste Commit, der die Auftragsdatei enthält, ist `2b10fb3ba0d40d5bce9e414a0c5842d9baf7d1bb` („Ablage 4215, Literaturwache Stapleton plus eins, Auftrag Gegenlesung 4215“). Auf die erste Elternlinie von `main` kam er mit dem Merge `6d52022bc57a2bfbcec8aeafb9a344bda9c6f48e` (PR #1299). Gelesen habe ich an `6d52022`. Die fünf benutzten Dateien (Auftrag, Bericht, Beweisfassung, `hk_teilraum.py`, `zaehlung.py`) sind an `2b10fb3` und `6d52022` gleich. Beweisfassung, Familie einheitlich, Opus-Gegenlesung Familie und Rest14 sind seit dem Lesestand des Berichts (`1ed66bb`) unverändert.

Gelesen habe ich den Bericht vollständig und die Beweisfassung `chatgpt-n4-beweisfassung.md` §§2–3.6. Aus `chatgpt-familie-4m-einheitlich.md` habe ich §§0–3.1 gelesen, um die Bezeichnungen abzugleichen. Dazu kamen `chatgpt-4210-rest14.md` §2.3 für die m-Form von (KT), `opus-gegenlesung-familie-4m.md` §0 und die Kopfzeilen von §9 sowie die beiden Programme. Was ich nicht nachgerechnet habe, steht am Ende.

## Gesamturteil

**Der tragende Ausschluss in §3.2–3.3 stimmt. Ich habe in ihm keine Lücke gefunden.** Er verwendet von dem Profil nur s = 7, k = dim U = 8 und h = 21. Gebraucht werden die Rückkehrkopplung (C), die Injektivität von E_y, (I1) und (P7) aus (QS) und (SN) sowie die Koordinatenverkürzung. Keiner dieser Schritte nimmt D₀ = 0 an, hängt von m ab oder hängt von der Charakteristik ab. Damit fällt (8, 17, 21, 0, 7) bei m = 15 und Länge 92.

Daraus folgt R(⟨4,2,15⟩) ≥ 93. Das gilt relativ zu zwei Eingängen, die ich nicht erneut nachgerechnet habe: der Untergrenze 6m + 2 für m ≥ 10 und der Restliste der Familie, nach der bei m = 15 nur dieses Profil bleibt. Die Restliste habe ich mit `zaehlung.py` nur reproduziert.

Die Kontrollen in §2, §3.1 und §3.4 enthalten keinen Fehler, der den Schluss berührt. Arithmetik und Strukturaussagen stimmen. Zu §2.2 habe ich nur die Zahlen und die m-Form von (KT) abgeglichen. Die Regel aus Prüfpunkt 4 ist korrekt. Das Programm reproduziert die Zahlen 32 → 24, 19 → 13, 8 → 4, 4 → 2, 1 → 0. Eine unabhängige Neuprogrammierung ergibt dieselben Listen.

## Prüfpunkt 1: (HK) in m-Form ohne D₀ = 0

**Erste Lücke: keine.**

Ich habe die Schritte nachgerechnet:

- **D und E_y.** Im Bericht und in der Familie ist D = {y : A b(y) ⊆ B}. In der Beweisfassung ist D = ⋂ ker F_i. Beides ist dasselbe, denn a(x) ⊙ b(y) ∈ J = u ⊙ B gilt genau dann, wenn q_x ⊙ b(y) ∈ B. Für y ∈ D gibt es genau ein E_y x mit b(E_y x) = q_x b(y), weil b injektiv ist. E_y ist linear in x und y, und E_y x₀ = y wegen q_{x₀} = 1. Für y ≠ 0 ist E_y injektiv nach (SN).
- **Kopplung (C).** Es gilt f_i(G_j y) = [q_{x_i} b(E_y x_j)] = [q_{x_i} q_{x_j} b(y)]. Wegen der Kommutativität ist das symmetrisch in i und j. Die Gleichung gilt exakt, also auch in Charakteristik 2.
- **Bild von Γ.** Für Γ = (G₃, −G₂, G₁) sind die Komponenten von HΓ genau f₂G₃ − f₃G₂, −f₁G₃ + f₃G₁ und f₁G₂ − f₂G₁. Ich habe das an der Formel für H aus der Familie §1 nachgerechnet. Alle drei Komponenten verschwinden nach (C). Die Vorzeichen spielen keine Rolle. In Charakteristik 2 ist Γ = (G₃, G₂, G₁) und der Schluss bleibt derselbe.
- **Kern von Γ.** ker Γ = ⋂_{i=1}^3 ker G_i = {y : E_y x_i ∈ D für i = 1, 2, 3}. Zusammen mit E_y x₀ = y ∈ D ist das {y : E_y(X) ⊆ D} = D₀. Die G_i hängen von der Basis ab, D₀ nicht.
- **Dimension.** H auf Y³ ist H̃ ∘ π³ mit surjektivem π. Also hat H̃ auf U³ den Rang h, und dim ker H̃ = 3k − h. Es folgt s − d₀ = rk Γ ≤ 3k − h. Beim Profil ist das 7 − d₀ ≤ 24 − 21 = 3, also d₀ ≥ 4.

Nirgends wird D₀ = 0 angenommen, und m geht nur über k = m − s ein. Die Bemerkung des Berichts über die Konduktoren ist richtig: Aus 1 ∈ A folgt (B : A) = b(D) und (b(D) : A) = b(D₀). Für den Schluss wird sie nicht gebraucht.

## Prüfpunkt 2: (P-sub) für jeden Teilraum T′ ⊆ D, auf D₀ und in jeder Charakteristik

**Erste Lücke: keine.** (P-sub) gilt für jeden Teilraum T′ ⊆ D mit dim T′ = a ≥ 2, insbesondere für T′ = D₀, und das in jeder Charakteristik.

1. **(I1) gilt für je zwei unabhängige y′, y″ ∈ D.** Der Beweis in Beweisfassung §3.4 braucht nur, dass E_{y′} und E_{y″} definiert und injektiv sind. Aus zwei unabhängigen Schnittvektoren folgt μ_{y′} ⊙ (a(a₁′)a(a₂″) − a(a₂′)a(a₁″)) = 0. Nach (QS) für y′ ist dann a₁′a₂″ = a₂′a₁″ im Polynomring. Die eindeutige Faktorzerlegung gibt a_i″ = λa_i′ mit λ ≠ 0. Dann folgt (μ_{y′} − λμ_{y″}) ⊙ a(a₁′) = 0. Nach Multiplikation mit u ergibt (SN) y′ = λy″. Das ist ein Widerspruch. Keiner dieser Schritte hängt von D₀ ab.
2. **(QS) gilt in jeder Charakteristik.** In Beweisfassung §3.2 folgt zunächst Q₀ + Q₀ᵀ = 0. In Charakteristik 2 bleiben nur die Diagonalterme. Sie verschwinden, weil die aktiven Formen X* aufspannen, denn b ∘ E = diag(μ) ∘ a ist injektiv. Die Ableitung nach z ist auch über F = k(z) mit dem algebraischen Abschluss k definiert, wie in der Familie §1. Die eindeutige Faktorzerlegung im Polynomring gilt in jeder Charakteristik.
3. **(P7).** Es gilt A ⊙ b(y) = b(E_y X). Damit ist dim A b(⟨y′, y″⟩) = dim(E_{y′}X + E_{y″}X) ≥ 4 + 4 − 1 = 7.
4. **Verkürzung.** Wähle a − 2 Koordinaten, die auf b(T′) unabhängig sind. Die Projektion auf diese Koordinaten ist auf b(T′) surjektiv, also wegen b(T′) ⊆ A b(T′) auch auf A b(T′). Ihr Kern in b(T′) ist b(T″) mit dim T″ = 2. Das Produkt A ⊙ b(T″) verschwindet auf diesen Koordinaten und liegt deshalb im Kern der Projektion auf A b(T′). Mit (P7) folgt dim A b(T′) ≥ (a − 2) + 7. Für a = 2 ist das (P7) selbst.
5. **Anwendung auf D₀.** Für y ∈ D₀ ist A b(y) = b(E_y X) ⊆ b(D), also A b(D₀) ⊆ b(D). Ist d₀ ≥ 2, so folgt d₀ + 5 ≤ s. Beim Profil müsste also 9 ≤ d₀ + 5 ≤ dim A b(D₀) ≤ 7 gelten. Das ist ein Widerspruch.

**Verschärfung (hergeleitet, für den Ausschluss nicht nötig).** Schon d₀ ≥ 1 gibt eine Bedingung. Für 0 ≠ y ∈ D₀ ist E_y(X) ⊆ D vierdimensional, also s ≥ 4. Zusammen gilt d₀ ≥ 1 ⟹ s ≥ d₀ + 3 (bei d₀ = 1) beziehungsweise s ≥ d₀ + 5 (bei d₀ ≥ 2). Für d₀ = s ≥ 1 ergibt sich ein Widerspruch. Bei der Anwendung in Prüfpunkt 4 entfällt dadurch nichts.

## Prüfpunkt 3: (Qshort) in §3.4, Strukturaussagen in §2 und §3.1

**Erste Lücke: keine, die den Ausschluss berührt.** Es folgen Anmerkungen, keine Reparaturen.

**§3.4 (Qshort).** Die Rechnung ist richtig. Wegen 1 ∈ A ist b(D₀) ⊆ A²b(D₀), also ist die Projektion auf d₀ − 1 Koordinaten surjektiv. Für einen Vektor y im Kern hat A² ⊙ b(y) = u⁻¹ ⊙ (gewichtete Quadriken) nach (QS) die Dimension 10. Das gibt dim A²b(D₀) ≥ d₀ + 9. Aus A b(D₀) ⊆ b(D) folgt A²b(D₀) ⊆ A b(D). Mit dim A b(D) = 12 aus §3.1 ergibt sich 13 ≤ 12. Diese Kontrolle hängt an der Gleichheit p_* = 5 aus §3.1 und ist, wie der Bericht sagt, nicht unabhängig von §3.3.

**§3.1.** Alle Schritte stimmen:

- **Zahlen.** Aus q₀ = 9 ≤ 2t und 21 = h ≥ 2ρ + δ + t = 16 + t folgt t = 5. Damit ist dim M_* = k − t = 3 und dim T = 5.
- **Kopplung modulo I.** Wegen f̄₁ = 0 folgt aus (C) modulo I, dass f̄_j G₁ = 0 für j = 2, 3. Also gilt g₁ = 0. Ebenso folgt c₃g₂ = c₂g₃.
- **Relationsraum.** Die Abbildung (v, w) ↦ c₃v − c₂w hat das Bild im f̄₂ + im f̄₃, und dieses hat die Dimension l − ρ = 9. Also ist dim 𝓡 = 10 − 9 = 1.
- **Abschätzung von U_*.** U_* liegt im Urbild des Spanns der beiden Projektionsgeraden, und dieses Urbild hat höchstens die Dimension 3 + 2. Zusammen mit p_* ≥ 5 aus (P_s) und (Gdim) folgt Gleichheit. Insbesondere gilt M_* ⊆ U_* und dim A b(D) = s + 5 = 12. Die Probe 2q₀ = 18 = 3t + k − p_* stimmt.
- **Rang eins.** Daraus folgen die Aussagen „Rang eins“, „v und w unabhängig“ und „dim ker ℓ = 6“.
- **Andere Richtungen.** Die Übertragung auf jede generische Richtung x ist zulässig. U_* = π(Σ_y E_y X) hängt nicht von der Basis ab. M_x = ⋂_{x′} ker f̄_{x′} hängt nur von x ab, nicht von der Ergänzung x₂, x₃. Die Zahlen t = 5 und dim 𝓡 = 1 brauchen nur, dass x maximalen Rang hat, weil δ_x ≥ 0 ist. Die Aussage gilt also sogar für jede Richtung von maximalem Rang.

**§2.1.** Die Arithmetik stimmt:

- **Schlupf.** υ = 17 + 6 − 21 = 2.
- **Scheibenschranke.** Aus 17 − q ≤ 4·8 − 30 + 4ε = 2 + 4ε und q ≤ 8 folgt ε ≥ 2. Mit ε ≤ Δ − γ ≤ Δ ≤ υ = 2 ergibt sich (Δ, γ, ε) = (2, 0, 2) und η₁ = η₂ = 0.
- **Wert von q.** Aus 17 − q ≤ 10 folgt q ≥ 7, also q ∈ {7, 8}.
- **Dimensionen.** dim D^∨ = 32 − 2 = 30, dim A𝒦 = 92 − 30 = 62 und dim AP/P = 62 − 32 = 30 = 3l − h. Das passt zu η₁ = 0 und λ = 0.

**§2.2.** Die Zahlen stimmen:

- **Fall ε = 0.** Mit ε = 0 ergibt sich l ≤ 5ρ − 2m = 10.
- **Fall ε ≤ 1.** Mit ε ≤ 1 ergibt sich l ≤ 14.
- **Dimensionen.** dim R^c = m + l − 2 = 30. Die Restriktion auf eine gekreuzte Scheibe hat Dimension ≤ m + ρ − 2 = 21, und die Schnitte haben Dimension ≥ (l − 2) − (ρ − 2) = 9.

Das ist genau die m-Form von Lemma (KT) aus Rest14 §2.3, wo dim R^c = 10 + b gilt. Die Übertragung von (CROSS) und der vollen konstanten Kontraktion auf m = 15 habe ich nicht im Einzelnen nachgerechnet. §2.2 endet ohne Widerspruch, deshalb hat das keine Folge für den Ausschluss.

**Kleinigkeiten.**

- Der Bericht schreibt einmal q₀ und einmal q (Scheibenrang). Die Familie trennt die beiden Bezeichnungen ausdrücklich, und der Bericht hält sich daran.
- Die Schreibweise „k^4{}^*“ in §2.2 ist ein Satzfehler für (k⁴)*.

## Prüfpunkt 4: Die Regel und das Programm

**Erste Lücke: keine.**

**Die Regel.** Jede Zerlegung zu einem Profil hat ein d₀ = dim D₀ mit 0 ≤ d₀ ≤ s. Für dieses d₀ gelten drei Bedingungen:

- **(HK):** s − d₀ ≤ 3k − h, nach Prüfpunkt 1.
- **(QS):** Aus d₀ ≥ 1 folgt d₀ + 9 ≤ dim A²b(D₀) ≤ dim B = m, nach Beweisfassung §3.5 mit V₀ ⊆ 𝓑.
- **(P-sub):** Aus d₀ ≥ 2 folgt d₀ + 5 ≤ s, nach Prüfpunkt 2.

Alle drei sind notwendige Bedingungen an dieselbe generische Wahl wie die Profilzahlen. Sie lassen sich deshalb mit dem Familienfilter aus `zaehlung.rest` verbinden. Die Regel „ein Profil überlebt nur, wenn es ein solches d₀ gibt“ ist also korrekt. Das Programm durchläuft d₀ = 0, …, s und setzt die Regel wörtlich um. Die Restliste liest es nur, über `Z.rest(m)`.

**Lauf.** Ich habe `python3 -I hk_teilraum.py` im Ordner `erkundung/n2n/begleitchat-hk-teilraum/` mit Python 3.13 laufen lassen. Die Laufzeit liegt unter einer Sekunde. Die Ausgabe ist zeichengleich mit `ausgabe.txt`: m = 11 bis 15 gibt 32 → 24, 19 → 13, 8 → 4, 4 → 2, 1 → 0.

**Unabhängige Neuprogrammierung.** Mein Programm steht unten. Es übernimmt aus `zaehlung.py` nur die Restliste und gibt dieselben 43 überlebenden Fünftupel aus. Der Abgleich mit `ausgabe.txt` mit `diff` ist leer. Bei m = 15 fällt (8, 17, 21, 0, 7), weil (HK) d₀ ≥ 4 verlangt, (P-sub) aber d₀ ≤ 2.

**Beobachtungen am Ergebnis.**

- **Nur d₀ ∈ {0, 1}.** Bei jedem überlebenden Fünftupel liegen die zulässigen Werte von d₀ in {0, 1}. Der Zweig d₀ ≥ 2 rettet also kein Profil. Auf diesen Listen wirkt der Filter wie die Bedingung s + h ≤ 3k + 1.
- **Nur mit d₀ = 1.** Drei Fünftupel überleben nur mit d₀ = 1: (5, 10, 14, 1, 5) und (7, 13, 18, 0, 4) bei m = 11 sowie (6, 13, 17, 1, 5) bei m = 12.
- **Zwei Verschärfungen.** Die erste ist d₀ = 1 ⟹ s ≥ 4 aus Prüfpunkt 2. Die zweite schätzt (Qshort) gegen A b(D) statt gegen B ab, also d₀ + 9 ≤ s + p_* mit p_* ≤ min(k, 3(k − t), 3t + k − 2q₀) für ein zulässiges t. Keine der beiden ändert eine Zahl: Es bleibt 24, 13, 4, 2, 0. Bei einigen Fünftupeln verschwindet die Option d₀ = 1, aber d₀ = 0 bleibt jeweils zulässig. Wer die Reste bei m = 11 bis 14 weiter angeht, muss also bei allen überlebenden Fünftupeln mit d₀ = 0 rechnen.

Programm, aufgerufen mit dem Ordner `opus-gegenlesung-familie-4m-programme` als Argument:

```python
# independent re-implementation of the kernel filter; restlist taken from zaehlung.rest (read only)
import sys
sys.path.insert(0, sys.argv[1])
import zaehlung as Z

def ok_basic(m, P, d0):
    r, l, h, dl, s = P; k = m - s
    if not (0 <= d0 <= s): return False
    if s - d0 > 3*k - h: return False          # (HK)
    if d0 >= 1 and d0 + 9 > m: return False    # (Qshort) in B
    if d0 >= 2 and d0 + 5 > s: return False    # (P-sub) on D0
    return True

def ok_sharp(m, P, d0, ts):
    # additional: d0 = 1 => s >= 4 (E_y(X) inside D, E_y injective)
    #             d0 >= 1 => d0 + 9 <= s + p*, p* <= min(k, 3(k-t), 3t+k-2q0) for some admissible t
    if not ok_basic(m, P, d0): return False
    r, l, h, dl, s = P; k = m - s; q0 = l - r
    if d0 == 1 and s < 4: return False
    if d0 >= 1:
        if not any(d0 + 9 <= s + min(k, 3*(k - t), 3*t + k - 2*q0) for t in ts): return False
    return True

for m in range(11, 16):
    _, res = Z.rest(m)
    A = sorted(P for P in res if any(ok_basic(m, P, d) for d in range(P[4] + 1)))
    B = sorted(P for P in res if any(ok_sharp(m, P, d, res[P][0]) for d in range(P[4] + 1)))
    print(f"m={m}: {len(res)} -> {len(A)} (rule) -> {len(B)} (sharpened)")
```

Ausgabe der Zählzeilen: `m=11: 32 -> 24 -> 24`, `m=12: 19 -> 13 -> 13`, `m=13: 8 -> 4 -> 4`, `m=14: 4 -> 2 -> 2`, `m=15: 1 -> 0 -> 0`.

## Nicht nachgerechnet

- Die Untergrenze R ≥ 6m + 2 für m ≥ 10 (`n4_rank_ge`) und die Nulltermfreiheit, die daraus folgt.
- Die Herleitung der Restliste: (ZB), (PZ+_m), Lemma 2 und die Sonderfälle bei Δ ≤ 1 aus der Familie und ihrer Gegenlesung. Ich habe nur reproduziert, dass `zaehlung.py` bei m = 15 genau (8, 17, 21, 0, 7) liefert.
- Die Übertragung von (CROSS) und der konstanten Kontraktion in §2.2. Der Ausschluss braucht sie nicht.

## Offenlegung und Verbrauch

Kein Fremdmodell, keine Subagenten. Ein Rechenblock von unter einer Minute. Mir wurde kein Projektgedächtnis eingeblendet. Außer dieser Datei habe ich nichts geändert.
