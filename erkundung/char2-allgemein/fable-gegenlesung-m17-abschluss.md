Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: binärer Abschluss bei m = 17 (Fano-Kubiken)

Bericht zu `erkundung/char2-allgemein/auftrag-fable-gegenlesung-m17-abschluss.md`, Auftragsnummer `fable-gegenlesung-m17-abschluss`. Claude Code (Fable 5.2), eine Sitzung, keine Subagenten, keine Fremdmodelle, keine Suche nach Verfahren.

**Lesestand.** Die Auftragsdatei und Dots Bericht lagen beim Lesen noch nicht auf `main`. Gelesen habe ich sie auf `1d32bac` (Kopf von #1777, ein Commit über `main` bei `6f1fc4d`). Alle übrigen Quellen sind auf `6f1fc4d` gelesen. Die abgelegte Auftragsdatei nennt Effort high, die mir übergebene Fassung medium; gearbeitet habe ich nach der übergebenen.

**Gelesen:** `CLAUDE.md`, der Auftrag, `chatgpt-m17-f2-abschluss.md` mit Prüfer, `opus-m17-defekt.md`, `chatgpt-m17a-normalentraeger.md`, `begleitchat-lesenotiz-m17.md`, `chatgpt-restprofile-9-11.md` §§0–5, `chatgpt-restprofile.md` §0, `pruefung-chatgpt-omega-defekt.md`, `erkundung/steigung-150-31/uebergabe-chatgpt.md` §§1–5.1, die Definitionen in `lean/YangBounds/` (`aVec`, `bVec`, `qVec`, `Wmap`, `Kprime`, `Jspace`, `f0N`, `FiberProp`) und `erkundung/stand.yml`. Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `pruefvermerke/`, `archiv/`, die Lean-Beweise selbst.

## 0. Urteil in Kürze

| Punkt | Urteil | Belegart |
|---|---|---|
| Lemma 3s − w ≤ u_S für binäre linke Faktoren | **trägt** | hergeleitet (eigene Rechnung, §1–§3), Mechanik nachgerechnet (§5) |
| Kette u_S ≤ d + q ≤ g + 2d | trägt; gilt in jedem skalierten Rahmen | L1 hergeleitet, q ≤ g + d übernommen, beides nachgerechnet an 600 Kunstproben |
| Ausschluss von M17a, M17b, M17c | trägt | hergeleitet |
| R_{F₂}(⟨3,2,17⟩) = 84 | **trägt mit Präzisierung**, weiter bedingt auf übernommene Rahmensätze | siehe §4 |
| Gegenprobe an echten Verfahren | nicht verletzt, aber **leer**: überall s = 0, die Kette lautet 0 ≤ 0 ≤ 0 ≤ 0 | nachgerechnet |

Eine Lücke habe ich nicht gefunden. Die wichtigste Präzisierung: Der Schluss braucht Opus' Profilfilter gar nicht. Aus DIM1/DIM2 und dem Lemma allein bleibt bei Länge 83 nur das A-Profil (6,0,0,0,1,6,0), und das fällt an 3n ≤ m (§4). Damit entfallen K39, S3Y und die Wachstumslemmata als Eingänge.

## 1. Prüfpunkt 1: Identität (1) und Stellenskalierung

**Übernommen (Definitionen, an der Quelle nachgelesen).** Im Rahmen ist a_i(t) = α_t(e_{i0}), b_i(t) = α_t(e_{i1}), q_k(t) = β_t(e_{1k}), J = span(q_k), K′ = ker(v ↦ Σ_t v_t C_t). Der bewegte Rahmen entsteht aus dem Ausgangsverfahren durch einen äußeren Wechsel M ∈ GL₃ und einen inneren Wechsel γ ∈ GL₂ (die Scherung um z ist Teil von γ), beide für alle Stellen gleich, danach wird jede Stelle durch ihren Eintrag (0,0) geteilt (`uebergabe-chatgpt.md` §5.1, Bauplan S-05).

**Hergeleitet.** Sei (α_t, β_t) der binäre linke Faktor der Stelle t. Nach den Wechseln sind die Spalten M(γ₁₁α_t + γ₂₁β_t) und M(γ₁₂α_t + γ₂₂β_t). Mit τ = γ₂₁/γ₁₁, v_t = α_t + τβ_t und λ = erste Zeile von M gilt

- a(t) = M v_t / λ(v_t),
- (a × b)(t) = κ · cof(M)(α_t × β_t) / λ(v_t)², mit κ = det γ / γ₁₁² ≠ 0.

**τ und κ hängen nicht von der Stelle ab.** Sie hängen nur von γ ab. τ liegt nicht in F₂, sobald γ₂₁ ≠ 0 und γ₂₁ ≠ γ₁₁; im bewegten Rahmen ist τ transzendent. Für rationale M, γ über einer Erweiterung von F₂ genügt τ ∉ F₂, damit λ(v_t) an keiner Stelle verschwindet (v_t ≠ 0, λ generisch).

Die Identität F_ij(v) = τ(1+τ)(α_iβ_j + α_jβ_i) stimmt: Die Einträge v_i liegen in {0, 1, τ, 1+τ}, das Produkt v_i v_j (v_i + v_j) ist null, wenn ein Faktor null ist, sonst das Produkt der drei von null verschiedenen Elemente, also τ(1+τ). Allgemeiner ist das die Moore-Determinante v_i^q v_j − v_i v_j^q = (τ^q − τ)(α_iβ_j − α_jβ_i) für q = 2.

Setze G_l(X) = F_l(M⁻¹X), drei homogene Kubiken mit Koeffizienten im Rahmenkörper. Dann

G_l(a(t)) = τ(1+τ) · (α_t × β_t)_l / λ(v_t)³.

Für z ∈ W³ und z′ = cof(M)ᵀ⁻¹ z (ein fester invertierbarer Wechsel auf W³) folgt

Σ_l G_l(a) z_l = [τ(1+τ)/κ] · (1/λ(v)) · Σ_k (a × b)_k z′_k.

Der Faktor 1/λ(v) ist ein Stellenvektor ohne Nullstelle. Auf Y sind beide Seiten null, weil dort α_t × β_t = 0 ist. Also haben die Kubikmultiplikate von W denselben Rang wie z ↦ Σ (a × b)_k z_k auf W³. Dots Beschreibung (fester invertierbarer Wechsel, gemeinsamer nirgends verschwindender Stellenfaktor) ist richtig. Die Stellenfaktoren von Kubik und Normale unterscheiden sich um 1/λ(v); das schadet nicht.

**Hergeleitet.** ΘΔ(f,g,k) = −c₁f − c₂g − (a₁b₂ − a₂b₁)k, und a × b = (a₁b₂ − a₂b₁, −c₂, c₁). Die Normalenabbildung ist also ΘΔ bis auf Vorzeichen und Reihenfolge, wie in `chatgpt-restprofile-9-11.md` §2.1 benutzt.

## 2. Prüfpunkt 2: W P₃ ⊂ S

**Übernommen (Definitionen stimmen mit der Quelle überein).** `chatgpt-restprofile-9-11.md` §0: H = {h ∈ J : a₁h, a₂h ∈ J}, W = V₀ = {h ∈ H : a₁h, a₂h ∈ H}, I = {h ∈ W : a₁h, a₂h ∈ W}, S = JP₁, U_S = S ∩ F^Ω. P_j sind dort die ausgewerteten homogenen Formen vom Grad j mit X₀ = 1, also derselbe Raum wie bei Dot. H ist `S8.f0N`.

**Hergeleitet.** W P₁ ⊂ H, H P₁ ⊂ J, J P₁ = S nach Definition; also a^μ w ∈ S für jedes Monom vom Grad höchstens 3. S ist ein F-Unterraum, die G_l haben Koeffizienten in F. Damit G_l(a)·W ⊂ S, und wegen des Verschwindens auf Y sogar ⊂ S ∩ F^Ω. Hier ist nichts zu beanstanden.

## 3. Prüfpunkt 3: Rang 3s − w und die Kette

**Hergeleitet.** Δ(W³) ⊂ J³₀, denn die Komponenten a₁f + a₂g, −f + a₂k, −g − a₁k liegen für f, g, k ∈ W in H ⊂ J, und Σ a_i Δ_i = 0. Der Kern von Δ ist {(a₂k, −a₁k, k)}; auf W³ verlangt das k ∈ W und a₁k, a₂k ∈ W, also k ∈ I. Θ ist auf J³ injektiv (übernommen: `K327.decomp_W_Theta_eq_zero`, Hauptbaum). Rang von ΘΔ auf W³ also 3s − w. Mit §1 und §2: **3s − w ≤ u_S.**

**Hergeleitet (L1 nachvollzogen).** dim(S ∩ L₀) = d: Der Beweis in `uebergabe-chatgpt.md` §4.3 über Ξ mit Kern K′ ⊕ Z trägt; er braucht K1 (Z ⊂ C) und T17 (c_iJ ⊂ C), beide übernommen aus dem Hauptbaum. Daraus u_S ≤ d + q: P∘b₀ auf U_S hat Kern in S ∩ L₀ und Bild in P(F^Ω).

**Übernommen.** q ≤ g + d (`chatgpt-omega-defekt.md`, vom Begleitchat nachgerechnet, laut Lesenotiz ohne FE und ohne bewegten Rahmen). Nicht neu hergeleitet.

**Folge.** Die ganze Kette 3s − w ≤ u_S ≤ d + q ≤ g + 2d gilt in jedem skalierten Rahmen eines Verfahrens, dessen linke Faktoren bis auf gemeinsame Basiswechsel und Stellenskalare über F₂ liegen, sofern τ ∉ F₂. Der transzendente Parameter wird für das Lemma nicht gebraucht.

## 4. Prüfpunkt 4: der Profilfilter, und wie man ihn umgeht

**Nachgerechnet (`profil_kubik.py`, eigenes Programm).** DIM1/DIM2 mit nichtnegativen Defekten geben bei (m, r) = (17, 83) genau 119 Profile, wie bei Opus. Mit der schwachen Form 2s ≤ g + 2d des Lemmas (nur w ≤ s) bleibt **ein einziges**: (6,0,0,0,1,6,0), das A-Profil.

**Hergeleitet (Arithmetik).** Bei (17, 7) ist s = −1 + 2g + 3d + 3e + h*. Aus 2s ≤ g + 2d folgt 3g + 4d + 6e + 2h* ≤ 2, also g = d = e = 0 und h* ≤ 1; s ≥ 0 erzwingt h* = 1, s = 0, v = n = 6.

**Hergeleitet aus übernommenen Ungleichungen.** Das A-Profil fällt an 3n ≤ m (18 > 17). Bei g = d = 0 geben ε ≤ g + 2d, σ ≤ d + p, p ≤ q ≤ g + d und B + R ≤ ε + σ aus (3) der Quelle: u₁ = u₂ = 0 und ψ = 0 auf H. Dann ist nach der Rechnung zu (6) der Quelle (von mir nachvollzogen: Anwenden von ψ auf e₀ + a₁e₁ + a₂e₂ = 0 gibt c₁e₁ + c₂e₂ = 0, die c-Injektivität gibt e = 0) HP₁ = H ⊕ a₁H ⊕ a₂H ⊂ J.

**Damit hängt R_{F₂}(⟨3,2,17⟩) ≥ 84 nur noch an:**

1. Existenz des bewegten skalierten Rahmens gleicher Länge (übernommen, Lean in der Erkundung),
2. DIM1/DIM2 und Nichtnegativität von v, g, d, e, h* (übernommen, `SlopeDimensionsIntegrated.lean`, Erkundung),
3. Θ injektiv auf J³, K1, T17 (übernommen, Hauptbaum),
4. q ≤ g + d (übernommen, Prosa),
5. ε ≤ g + 2d, σ ≤ d + p, B + R ≤ ε + σ im bewegten Rahmen (übernommen, Pakete der Steigung 150/31; nur für g = d = 0 gebraucht),
6. dem Kubik-Lemma (hier gegengelesen).

Für r ≤ 82 gibt es bei m = 17 kein Profil, das den Kubikfilter übersteht (nachgerechnet); B-040 wird für die untere Seite also nicht einmal gebraucht, steht aber als geprüfter Satz bereit. Die obere Seite 84 ist B-043.

**Ungeprüft bleibt:** die Punkte 1, 2, 4, 5 dieser Liste (ich habe die Lean-Dateien und die Prosa zu 4 und 5 nicht gelesen). Opus' Eingänge K39, S3Y, GROW, AUX und das Sättigungslemma habe ich nicht geprüft; sie werden nach der Rechnung oben nicht gebraucht. Dots Weg über M17a, M17b, M17c ist richtig gerechnet (4 ≤ 2, 6 ≤ 2, 8 ≤ 3 sind verletzt), hängt aber an Opus' Filter; der Weg hier nicht.

## 5. Prüfpunkt 5: Gegenprobe an echten Verfahren

**Nachgerechnet (`gegenprobe.py`, Ausgabe `gegenprobe-ausgabe.jsonl`).** Rahmen über GF(2¹⁶) mit zufälligen M, γ, drei Startwerte je Datei. Geprüft je Lauf: Brent vor und nach dem Rahmenwechsel, DIM1, DIM2, Identität (1) an jeder Stelle, Kubiken null auf Y, W P₃ ⊂ S, dim(S ∩ L₀) = d, die Kette. Zufällige Spezialisierung statt Funktionenkörper; die Werte sind über die drei Startwerte gleich.

| Datei | Ω | n, s, w | g, d, e, h* | u_S | Kette | Normalen und Kubiken auf H³ |
|---|---|---|---|---|---|---|
| `3x2x17-r84-gf2-terms17.json` | 18 | 5, 0, 0 | 0, 0, 2, 3 | 0 | 0 ≤ 0 ≤ 0 ≤ 0 | 15 = 15 = 3n − s |
| `3x2x16-r79-gf2-binaryTerms16.json` | 17 | 5, 0, 0 | 0, 0, 2, 2 | 0 | 0 ≤ 0 ≤ 0 ≤ 0 | 15 = 15 |
| `3x2x18-r89-gf2-binaryTerms18.json` | 19 | 5, 0, 0 | 0, 0, 2, 4 | 0 | 0 ≤ 0 ≤ 0 ≤ 0 | 15 = 15 |
| zehn binäre Startpunkte m = 13, 14, 15 (Längen 65, 70, 75) | 13–15 | 3–5, 0, 0 | 0, 0, 3–5, 0–6 | 0 | 0 ≤ 0 ≤ 0 ≤ 0 | 9, 12 oder 15, jeweils gleich 3n − s |

**Die Ungleichung ist nirgends verletzt, die Probe ist aber leer:** In allen 13 Verfahren ist s = w = u_S = g = d = 0. Knappheit lässt sich daran nicht ablesen. Das passt zum Lemma: Aus ihm und DIM2 folgt 3m ≤ 8x, sobald s > 0 sein soll (§6), und die bekannten Verfahren sind dafür zu lang.

**Nicht leere Ersatzproben (nachgerechnet).**
- Eine Ebene höher greift dieselbe Mechanik mit H statt W: Die Normalen haben auf H³ Rang 3n − s, die Kubikmultiplikate von H denselben Rang und liegen in S P₁. Das stimmt in allen 39 Läufen (9, 12 oder 15). Es prüft Identität, Stellenfaktor und Θ-Injektivität an echten Daten, nicht aber die Einbettung in S.
- `kunstproben.py`: 600 redundante binäre Zerlegungen (Standardverfahren mit zufälligen Aufspaltungen und sich aufhebenden Paaren, m ≤ 4). Kein Fehlschlag; u_S ≤ d + q ≤ g + 2d wird dort nicht trivial getestet (u_S = 1 in 11 Proben, d + q bis 12), ebenso dim(S ∩ L₀) = d. Auch dort ist immer s = 0.

Ein binäres Verfahren mit s > 0 habe ich nicht gebaut und nicht gefunden. Das Lemma selbst ist also durch Herleitung gestützt, nicht durch ein Beispiel mit s > 0.

## 6. Wo F₂ gebraucht wird

- Nur bei den **linken Faktoren**: Ihre Einträge liegen in F₂ (bis auf gemeinsame Basiswechsel und Stellenskalare). Daraus kommen das Verschwinden der Kubiken auf Y (Rang-eins-Punkte sind Fano-Punkte) und Identität (1).
- Die rechten Faktoren und die Ausgabematrizen dürfen beliebig sein. Das Lemma gilt für jedes Verfahren in Charakteristik 2 mit F₂-rationalen linken Faktoren, auch über größerem Körper.
- Entscheidend ist der Grad: Die Formen, die auf allen F_q-Punkten verschwinden, haben Grad q + 1, und W ist genau so tief, dass W P₃ ⊂ S gilt. Für q = 2 passt das. Für allgemeine Faktoren in Charakteristik 2 gibt es keine solche Kubik; Dots Einschränkung ist nötig.

## 7. Teil 2: Was sich ergibt (vermutet, keine Beweise)

1. **Binäre Steigung 39/8 (vermutet).** Aus 2s ≤ g + 2d und DIM2 folgt 3m ≤ 8x, also 8·R_{F₂}(⟨3,2,m⟩) ≥ 39m. Das läge über 165/34 und unter der oberen Seite 5 − 1/16. Nachgerechnet ist nur die Arithmetik (m ≤ 60). Mit der scharfen Form (w > 0 erzwingt s ≥ w + 3, übernommen) und D0LIN (d = 0 ⇒ 3n ≤ m, übernommen auch für g > 0) überträfe die kleinste nicht ausgeschlossene Länge B-040 bei m = 17 und ab m = 22 um eins, bei m = 32 erstmals um zwei (Tabelle bis m = 40 in `profil_kubik-ausgabe.txt`). Exakt würde davon nur m = 17; bei m = 22 bis 26 und m = 32 bliebe ein Abstand von eins zur binären Obergrenze 5m − ⌊m/16⌋.
2. **Offene binäre Restprofile (vermutet).** Bei den A-Profilen (A₁₀ bis A₁₃) ist s = 0, das Lemma sagt dort nichts. Es träfe aber jedes Profil mit s ≥ 1 und kleinem g + 2d: binär fielen B₁₀, B₁₁ und C₁₁ (3 ≤ 2 bzw. 6 ≤ 3). Bei ⟨3,2,15⟩ und Länge 74 blieben nach DIM, scharfem Kubikfilter und D0LIN noch 17 von 305 Profilen (6 mit d = 0, 11 mit d > 0); kein Abschluss in Sicht. Bei m = 12, 13, 14 blieben 5, 7, 10.
3. **Dasselbe über F₃ eine Stufe tiefer (vermutet).** Über F_q verschwinden X_i^q X_j − X_i X_j^q auf den Rang-eins-Stellen und geben auf Ω die Normalen mal (τ^q − τ). Für q = 3 sind das Quartiken; I P₄ ⊂ S gäbe 3w − w′ ≤ u_S ≤ g + 2d mit w′ = dim des Innenraums von I. Ob das bei ternären Fragen des Repos etwas ausschließt, habe ich nicht gerechnet.

## 8. Reproduktion

```
cd erkundung
P=char2-allgemein/fable-gegenlesung-m17-abschluss
for s in 1 2 3; do python3 $P/gegenprobe.py $s katalog-export/bausteine/3x2x17-r84-gf2-terms17.json \
  katalog-export/bausteine/3x2x16-r79-gf2-binaryTerms16.json \
  katalog-export/bausteine/3x2x18-r89-gf2-binaryTerms18.json flipgraph-m10/startpunkte-f2/m1*.txt; done
cd $P && python3 kunstproben.py 1 300 && python3 kunstproben.py 2 300 && python3 profil_kubik.py
```

Python 3 mit numpy. Laufzeit zusammen unter einer Minute. `profil_kubik.py` zählt nur ganzzahlige Tupel, keine Verfahren.

## 9. Was ich nicht getan habe

- Die übernommenen Rahmensätze (§4, Punkte 1, 2, 4, 5) nicht an der Quelle geprüft.
- Dots drei frühere M17a-Berichte nicht gegengelesen; sie werden hier nicht gebraucht.
- Kein Status, kein Urteil über B-040 oder B-043, keine Einreichung.
