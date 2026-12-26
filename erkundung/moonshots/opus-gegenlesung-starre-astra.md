Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Sättigungsstarre (Antigravity) und Sechzehner-Anlauf (Astra)

Claude Code, Auftrag `opus-gegenlesung-starre-astra` (`erkundung/moonshots/auftrag-opus-gegenlesung-starre-astra.md`). Lesestand: `main` bei `a94c6a8`. Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.

**Kennzeichnung.** *hergeleitet*: hier von Hand nachvollzogen oder neu hergeleitet. *nachgerechnet*: mit einem eigenen Programm aus dem Anhang (oder durch erneuten Lauf der genannten Prüfer) kontrolliert. *übernommen*: aus der genannten Quelle, hier nicht neu abgesichert. In Teil 2 steht nur Vermutetes.

**Kurznamen.** CA = `erkundung/char2-allgemein/`. AG = `CA/antigravity-saettigungsstarre.md` (mit Ordner), AS = `erkundung/moonshots/astra-sechzehner.md` (mit Ordner), SAT = `CA/chatgpt-14-3-h5-saettigung.md`, UNG = `CA/chatgpt-14-3-h5-ungesaettigt.md`, GL = `CA/opus-gegenlesung-h5-kette.md`, KD = `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md`, FA = `erkundung/moonshots/claude/fable-sechzehner-eins.md`, OV = `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md`, TK = `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`.

## Urteile in Kürze

| Punkt | Urteil | Kern |
|---|---|---|
| (a) Lemma 1, \|U\| ≥ 6, \|U\| ≥ 8 | **trägt mit Präzisierung** | Alle Schritte stimmen. Die Eingangsliste ist ungenau: \|U\| ≥ 6 braucht nur K4 und f₁ ≤ 1 (weder Satz D noch ℰ). \|U\| ≥ 8 bei k = 0 braucht zusätzlich Ausrichtung, Satz D (Unabhängigkeit bis Gewicht acht), Lemma S und die Punktdirektheit. „k₀, k₁ ≥ 3 für jede Zweifarbenrelation“ (Folgerung 4a) gilt nur für \|U\| ≤ 7. |
| (b) Hauptsatz | **trägt mit Präzisierung** | Der Beweis ist in allen drei Bereichen vollständig, auch bei d_J = 10, k = 1. Das Endspiel m_rel = 9 habe ich ohne Normierung erschöpfend nachgerechnet. Der Satz ersetzt Dots Sättigungsfilter vollständig: Alle dort verworfenen Zweige (31, 624 und 1 056) fallen allein am Farbüberschuss. Die Modellliste, die Dot in §§3–4 weiter verwendet, ersetzt er nicht. Kleiner Fehler in AG §4: Bei k = 1 bleibt \|S\| ∈ {6, …, 10}. |
| (c) Modelle bei g = 10 | **Lücke** | Beide Modelle verletzen Lemma S: f(U) ≥ 6 > 5 = f₃ für den dreidimensionalen, nicht gruppenausgerichteten Raum U = A ⊗ ⟨ν⟩ mit ν = 16. Die Folgerung „erst die aktiven Schlüssel geben den Widerspruch“ ist damit nicht belegt. |
| (d) AS §§1–2 | **trägt** | Δ ≤ θ und Δ ≤ e₀ stimmen. Die Fallunterscheidung bei Rang ≤ 1 ist vollständig, der Abschluss über (1 + s + s²)·B·(abᵀ + baᵀ) stimmt, ebenso V1 aus V1′. Gebraucht werden nur die Definitionen und ein allgemeines s ∉ F₄, weder Brent noch Unabhängigkeit. |
| (e) AS §3 | **trägt** | Δ ≤ a und 2λ − b ≤ a − Δ sind richtig hergeleitet (OV R1 und R5 übernommen). Die Folgerungen für h\* = 0 und h\* = 1 stimmen. Präzisierung: Δ = 1 bei a = 1 genau dann, wenn e₀ ≥ 1. |
| (f) Zeuge | **trägt mit Präzisierung** | Ein gültiges binäres ⟨3,2,6⟩-Verfahren der Länge 58 mit unabhängigen Produkten, dim V = 40 und θ = 2, unabhängig nachgerechnet. Dazu gilt Δ = 2, τ = 1, λ = 1. V1′, V1 und V2 scheitern daran in der wörtlich vermuteten Allgemeinheit. Aber k = −28 und g = 26, und beide Zeugenrelationen verletzen Lemma S, sobald k ≥ 1 ist. Über positive Ersparnis sagt der Zeuge nichts. |
| (g) Kodierung | **Antigravity: trägt mit Präzisierung. Astra: Lücke (nur formal)** | Beide Prüfer laufen mit Rückgabecode 0. Drei Prüfschritte bei Antigravity sind schwächer als ihr Wortlaut. Astras Prüfer vergleicht seine Ausgabe entgegen AS §4 nicht selbst mit `reference.txt`. |

---

# Teil 1A: Sättigungsstarre (AG)

## (a) Lemma 1 und die Zweifarben-Mindestgrößen

**Lemma 1 (hergeleitet, trägt).**
- Schritt 1: Satz D gibt das Mindestgewicht neun (KD §3, nur aus K4, übernommen). Griesmer gibt 9 + 5 = 14 > κ₀, also dim ker T ≤ 1. Mit dim J = d_J = κ₀ − 1 folgt dim ker T = 1, und T ist surjektiv. Die Voraussetzung κ₀ = d_J + 1 (gesättigter Fall) ist Teil des Satzes, ebenso κ₀ ≤ 13.
- Schritt 2 ist S* aus SAT §1 (übernommen). S* braucht W = X und die Punktdirektheit, damit dim G = β gilt und b_c − v_c = β_c − w_c die Dimension von ker(s|G_c) ist.
- Schritte 3–4: h hat nur Einträge in Farbe 2. Also verschwinden die Gruppensummen von S und S′ in den Farben 0 und 1. Die ν-Gleichungen folgen aus der Ausrichtung, weil p ⊗ · für p ≠ 0 injektiv ist.
- Schritt 5: |S| + |S′| = m_rel + 2|S ∩ S′| und S ∩ S′ ⊆ {1, …, κ₀} ∖ M. Die drei Paritätsfälle bei κ₀ = 11 habe ich einzeln nachgeprüft.

**Lemma 2 (hergeleitet, trägt).**
- (1) und (2) brauchen nur K4. Nullige Rechte schließt KD §3.3 Schritt 0 aus. Die Komponentenformel Σ_{i∈C} β_i = [p ⊗ Σ ρ_{i,1}] = 0 stimmt, weil jede Gruppengleichung der Farben 0 und 1 ganz in einer Komponente liegt.
- (3): Über F₂ hat die Inzidenzmatrix eines Graphen den Rang (Ecken) − (Komponenten). ν liegt im Zyklenraum ⊗ N, also d_U ≤ |U| − k₀ − k₁ + c.
- (4): b_U − j_U ≥ |U| braucht die Unabhängigkeit der g_i für |U| ≤ 8 (Satz D). Für b_U ≤ f_{j_U} braucht man außerdem die **Punktdirektheit**. Erst sie macht die b_U Gruppenvektoren zu b_U unabhängigen reinen Klassen in V ∩ (A ⊗ X_U)³. AG nennt sie an dieser Stelle nicht. Die Einschränkung „sofern j_U ≤ 11“ ist harmlos: Bei j_U ≥ 12 gilt j_U ≥ |U| + 1 für |U| ≤ 11 ohnehin.

**Lemma 3 und Folgerungen 3a, 3b (hergeleitet, trägt).**
- Lemma 3 braucht nur K4.
- In 3a habe ich nachgerechnet: q₁ + q₂ = p₁ + p₂ folgt aus Lemma 3(1) mit getauschten Farben. Die Kanten (p₁, q₁) und (p₂, q₂) landen in Farbe 2 bei r₁, die beiden anderen bei r₂, und es gilt h_{2,r₁} = x₁ + x₂ + y₁ + y₂ = h_{2,r₂}. f₁ ≤ 1 wird hier in der Form „eine Farbe, zwei Punkte“ benutzt.
- 3b braucht K4 und f₁ ≤ 1, aber weder Satz D noch ℰ noch Lemma S.

**Lemma 4 (hergeleitet, trägt).**
- In Farbe 2 landen am Eckpunkt q_b genau die Kantenklassen (p₁, q_a) und (p₂, q_c). Die vier anderen Kantenklassen gehen nach q_a, q_c oder in die Ebene span(p₁, p₂). Also ist w₂ = h_{2,q_b}.
- Der Schluss braucht k = 0, Ausrichtung, K4 und f₁ ≤ 1, hier in der Form „zwei Farben, ein Punkt“ (W_{1,q_b} ∩ W_{2,q_b}).

**Folgerung 4a (hergeleitet, trägt mit Präzisierung).**
- Für |U| ∈ {6, 7} stimmt der Schluss: Aus 2k_c ≤ |U| folgt k_c ≤ 3. Also schließen 3a und Lemma 4 jede Verteilung mit einer 2 aus, und (3, 3) gibt d_U ≤ |U| − 5 ≤ 2, j_U ≤ 6 < |U| + 1.
- Der Satz „k₀, k₁ ≥ 3 für jede Zweifarbenrelation“ gilt so nur für |U| ≤ 7. Bei |U| ≥ 8 bleibt etwa (2, 4) unberührt. Benutzt wird er nur für |U| ≤ 7.

**Eingänge genau (hergeleitet).**

| Aussage | Eingänge |
|---|---|
| Lemma 1 | Satz D (also K4), Griesmer, κ₀ = d_J + 1 ≤ 13, S\* (W = X, Punktdirektheit); Schritt 4 zusätzlich Ausrichtung |
| \|U\| ≥ 6 (Folgerung 3b) | K4 (mit KD Schritt 0), f₁ ≤ 1 |
| \|U\| ≥ 8 bei k = 0 (Folgerung 4a) | zusätzlich k = 0, Ausrichtung, Satz D (Unabhängigkeit bis Gewicht 8), Lemma S für j ≤ 6, Punktdirektheit |

f₁ ≤ 1 ist selbst Lemma S bei j = 1 (zusammen mit der Punktdirektheit). In H5 stammen Punktdirektheit und Ausrichtung aus GL P1 und P2. Beide setzen β_c − w_c ≤ 1 und k ≤ 3 voraus (übernommen). Lemma S hängt an IH₁₄ (übernommen).

## (b) Der Hauptsatz

**Fall (A), d_J ≤ 9, beliebiges k (hergeleitet, trägt).** min(|S|, |S′|) ≤ d_J − 4 ≤ 5, Widerspruch zu 3b. Gebraucht werden K4, f₁ ≤ 1, Satz D, Griesmer und S\*. ℰ und Lemma S kommen nicht vor.

**Fall (B), k = 0, d_J ≤ 11, dazu d_J = 12 bei m_rel ≥ 11 (hergeleitet, trägt).** min ≤ 7, im Zusatzfall 13 − 6 = 7. Widerspruch zu 4a.

**Fall (C), d_J = 10, k = 1 (hergeleitet, trägt).** Ich bin jeden Schritt durchgegangen:
- Aus min ≤ 6 und 3b folgt min = 6. Damit entfällt m_rel = 11.
- Bei |S| = 6 bleiben (3, 3), (2, 3) oder (3, 2). Der Fall (3, 3) ist ein Sechseck, d_S ≤ 1 und j_S ≤ 4 < 7.
- Bei (2, 3) gibt Lemma 3 die Form K_{2,3} mit lauter einfachen Kanten. Lemma 2 erzwingt d_S = 2 und j_S = 7. ν₁, ν₂, ν₃ sind die drei verschiedenen nichtnulligen Elemente von N_S. Bei ν₁ = ν₂ wäre ν₃ = 0, aber ν_t ≠ 0 folgt aus K4 und k ≤ 1.
- dim N_in ≥ 4 ist dasselbe Argument wie j ≥ 11 in SAT (2), hier mit j ≤ 3 dim N_in + 1.
- **m_rel = 10:** |S| = |S′| = 6, S ∩ S′ = {e}, also dim(N_S + N_{S′}) ≤ 3. Widerspruch.
- **m_rel = 9:** Für S′ (sieben Kanten) ist (3, 3) wegen d_{S′} ≤ 2 ausgeschlossen. Bei (2, 3) oder (3, 2) ist d_{S′} ≤ 3, also dim(N_S ∩ N_{S′}) = 1 und ν(e₁) = ν(e₂). Damit sind e₁, e₂ die beiden Kanten über demselben q_b. S′ ist ein vollständiger K_{2,3} mit einer doppelten Kante (Lemma 3(2)). Die Teilfälle (i), (ii-a) und (ii-b) habe ich von Hand nachvollzogen: fünf Geraden in (i); in (ii-a) meidet M den Punkt p₁ + p₂, also höchstens vier Geraden; in (ii-b) mindestens zwei Einzelpunkte in Farbe 2 vor der doppelten Kante.
- **Nachgerechnet** (`m9_own.py`, Anhang): erschöpfend und **ohne** die Normierung P₀ = {1, 2}, P₁ = {4, 5, 6} aus `verify.py`. Gezählt sind alle geordneten p₁ ≠ p₂, alle P₁ ⊂ H, alle q_b und alle S′ vom Typ (2, 3) oder (3, 2) als K_{2,3} mit doppelter Kante, die e₁ und e₂ enthalten. Das sind 54 432 Konfigurationen. Jede fällt: 33 264 an Lemma 3(1) für S′, 16 800 an weniger als sechs Geraden und 4 368 an einer Einzelgruppe. Keine bleibt.

**Geltungsbereich (hergeleitet).** Der Satz ist eine bedingte Aussage unter den Eingängen von AG §1. Für H5 sind sie über GL P1 und P2 und IH₁₄ vorhanden. Für „beliebiges d_J“ in (A) und (B) müssen Punktdirektheit, W = X und in (B) Lemma S in der jeweiligen Lage erst bereitstehen. Lemma S in der Form f_j ≤ 2j − 1 gilt bei Länge 5m − 1, sobald R₂(m − j) ≥ 5(m − j) bekannt ist (TK und `CA/opus-m14-f2-lage.md` Eingang 3, übernommen).

**Ersetzt der Satz Dots Aufzählung vollständig? Nachgerechnet** (`satsplit.py`, mit Dots eigenen Registern und `ckrow` aus `quotient.py`).
- Der Sättigungsfilter in `quotient.py` verwirft einen gesättigten Zweig, wenn kein Inaktivtyp passt. Das trifft 31 Zweige bei u = 1, 624 bei u = 0, P = Q und 1 056 bei u = 0, P ≠ Q.
- **Alle** diese Zweige haben in einer Farbe β_c ≠ w_c. Keiner fällt allein am b_c-Typ.
- Die Sättigungsstarre ersetzt also genau diesen Schritt, einschließlich u = 1.

Dots Aufzählung leistet aber mehr (hergeleitet aus dem Code):
- `quotient.py` (SAT §3) testet nur die aufgezählten geordneten Typen b_c ∈ {(6,8,8), (7,7,8), (7,8,8)} mit j ∈ {12, 13} und lässt nur eine oder zwei Ergänzungsrichtungen zu (`assert d in (1,2)`).
- `five.py` (SAT §4.2) liest die konkreten d = 5-Modelle mit U = ℰ(X_in) aus `inactive.jsonl`.

Ohne diese Liste müsste §3 auch j = 11 (drei Ergänzungen), j = 14 (keine) und beliebige b_c ≤ β_c behandeln. AG §6 formuliert das richtig („für die Sättigungsstarre“). Die Tafel in AG §0 („ersetzt die 3 505-Modelle-Aufzählung“) sagt zu viel.

**Kleiner Fehler in AG §4, Punkt 2 (hergeleitet).** Dort steht, bei k = 1 blieben |S| ∈ {7, …, 10}. Richtig ist {6, …, 10}. Der K_{2,3}-Zeuge aus AG §3 zeigt selbst, dass |S| = 6 bei k = 1 durch die Lemmata 2–4 nicht fällt. Bei g = 10 ist ker T = 0, und die Kopplung mit S′ aus Fall (C) gibt es dort nicht.

## (c) Die beiden Modelle bei g = 10

**Nachgerechnet (erneuter Lauf).** `run.sh` liefert Rückgabecode 0, die Ausgabe ist bytegleich mit den Referenzen. Für c789 und c888 gelten Rang zehn der Gruppentupel, b = 24, j = 14, f₁ ≤ 1, Direktheit, K4 mit Rang 34 und ein wohldefiniertes D̃ mit Bilddimension zehn.

**Hergeleitet.**
- dim im D̃ = 2 dim N_in stimmt, weil s: G = G_in → X surjektiv ist.
- W_c ∩ ker D̃ = ker ν_c und W_a ∩ W_b ⊆ ker D̃ stimmen ebenfalls.
- Der Typ (7, 8, 9) kommt im κ₀ = 10-Register als (7, 9, 8) und (9, 7, 8) mit β = w vor (nachgerechnet). c888 ist kein Registertyp; das sagt AG auch nicht.

**Lücke (hergeleitet und nachgerechnet).**
- Lemma S ist Eingang der H5-Kette (UNG §1, AG §1). Mit f(U) = dim(V ∩ (A ⊗ U)³) gilt bei m = 14, r = 69 die Schranke f₃ ≤ 5 (übernommen, `CA/opus-14-3-theta.md` und `CA/opus-m14-f2-lage.md`).
- In beiden Modellen haben die drei Inaktiven (2,4,6), (2,5,7) und (3,4,7) denselben Koeffizienten ν = 16. Ihre Rechten liegen in U = A ⊗ ⟨16⟩, einem Raum der Dimension drei (k = 0).
- Sie besetzen sechs verschiedene Gruppen: (0,2), (0,3), (1,4), (1,5), (2,6) und (2,7).
- Mit der Punktdirektheit, die der Prüfer selbst bestätigt, ergibt das sechs unabhängige reine Klassen mit Rechten in U, also f(U) ≥ 6 > 5.
- `lemmas_witness.py` (Anhang) findet genau diesen Raum, Basis 16, 512 und 16384 in AGs Kodierung, in beiden Modellen.
- AGs Prüfer testet Lemma S nur auf Vereinigungen ganzer Gruppen und übersieht ihn deshalb. AG legt diese Einschränkung offen.

**Folge.** Die Modelle erfüllen nicht alle Eingänge der Lage. Die Folgerung „ohne aktive KV/Schlüssel kein Widerspruch; erst die Kopplung mit den aktiven Labels greift“ ist damit nicht belegt. Belegt sind zwei schwächere Aussagen:
1. Die reine Dimensionsbilanz dim im D̃ ≤ 10 < 14 widerspricht nichts. Dafür braucht man kein Modell.
2. K4, f₁ ≤ 1, Direktheit, Satz D, die D̃-Faktorisierung und das gruppenweise Lemma S sind bei g = 10 zusammen erfüllbar.

Ob das volle Lemma S (siehe Teil 2, Punkt 3) die Lage schon auf der Inaktivseite schließt, ist offen.

**Nebenbefund (nachgerechnet).** Der K_{2,3}-Zeuge aus AG §3 (k = 1) besteht Lemma S auf **allen** Teilräumen, die von Gruppenvektoren aufgespannt werden (`k23_lemmas.py`). Er ist also als lokaler Zeuge in Ordnung.

---

# Teil 1B: Astras Anlauf (AS)

## (d) §§1–2: Δ ≤ θ und Rang ≤ 1 ⇒ V1′

**Hergeleitet, trägt.**

**Δ ≤ e₀.** D(s) + D(t) ⊆ V₀.

**Δ ≤ θ.**
- Sei Π = ∏ D_c ⊗ K, V_w = diag(w)·V und σ: Π → V₀ die Summe.
- Für s ∉ {0, 1} ist das Gewicht (1 + s, s + s², s) ohne Nulleintrag, also dim V_w = dim V.
- Dann gilt Δ = dim σ(V_s + V_t) − dim σ(V_s) ≤ dim(V_s + V_t) − dim V_s ≤ dim Π − dim V = θ.
- Die erste Ungleichung kommt daher, dass σ eine Surjektion (V_s + V_t)/V_s → σ(V_s + V_t)/σ(V_s) induziert. AS hat das zu knapp formuliert, aber richtig.

**Transporterformeln.**
- Gu = γp + sE und Gv = γq + E stimmen. E ist Fables e_t (FA §8, N9.1).
- Die Paarung ⟨[w]_×G, (p + tq)(u + tv)ᵀ⟩ = (s + t)·w·((p + tq) × E) stimmt, denn det(p + tq, w, γ(p + tq)) = 0.
- „Rang höchstens Δ“: Bei festem G liegen die Funktionale ⟨[w]_×G, ·⟩, eingeschränkt auf D(t), im Bild der Paarung S(s) × D(t). Deren Rang ist dim D(t) − dim(D(t) ∩ D(s)) = Δ.

**§2, der Schluss auf V1′.**
- α_c(P)·P = d_c·Σ_Gruppe x_i E_i mit (d₁, d₂, d₃) = (s, 1, 1 + s) ist FA N9.2.
- *Fall 1* (ein L(t) mit unabhängigen Koeffizienten): Aus E_i · L_i(t) = 0 und der Proportionalität folgt E_i ⊥ a, b. Also liegen alle E_i auf einer festen Geraden K·n, und α_c ≠ 0 geht höchstens an dem einen binären Punkt P ∥ n.
- *Fall 2*: Sind p × E und q × E abhängig, so liegt E in span(p, q). Denn x ↦ x × E ist auf einem Komplement von K·E injektiv. Dann ist n ∥ p × q binär, und alle Fehlerstellen liegen auf einer Fano-Geraden.
- Abschluss: Die Diagonale von Σ x_i γ_i (p + sq)(p + sq)ᵀ = 0 ist Σ x_i γ_i (p + s²q) = (s + s²)·Σ x_i E_i. Also ist Σ x_i E_i = 0 und Σ_P α_c(P)·P = 0 in jeder Farbe (FA N9.3).
- Im Fall 2 sind die drei Werte auf der Geraden gleich B, und B = Σ x_i γ_i hängt nicht von der Farbe ab. Von Hand nachgerechnet: Die Summen der Terme ppᵀ, qqᵀ und (p + q)(p + q)ᵀ über die Gerade ergeben je B·(abᵀ + baᵀ), ebenso die Summe der Terme pqᵀ + qpᵀ. Das ergibt (1 + s + s²)·B·(abᵀ + baᵀ) = 0. Für s ∉ F₄ folgt B = 0.

**V1 aus V1′.**
- N(x) = Σ x q uᵀ stimmt, ebenso Σ x γ pqᵀ symmetrisch (drei Farben).
- Σ x p Eᵀ = Σ_P P·(Σ_Gruppe x E)ᵀ = 0, weil jede Gruppensumme α₁(P)·P/s = 0 ist.
- Also ist N(x)Gᵀ symmetrisch. Die Spur eines alternierenden mal eines symmetrischen Tensors verschwindet in Charakteristik zwei.

**Präzisierung.** §§1–2 benutzen weder die Brent-Identität noch die Unabhängigkeit der Produkte, nur die Definitionen und ein allgemeines s (s ∉ F₄). „Unabhängig von m und k“ stimmt. Neben Δ ≤ θ gilt auch Δ ≤ e₀. Also reicht schon e₀ ≤ 1.

## (e) §3: 2λ ≤ b + a − Δ und die Folgerungen

**Hergeleitet, trägt.**
- S(s) ⊆ L folgt aus Y = Σ μ_i C_i mit μ_i = 0 außerhalb Ω (OV 2.2 und 2.3, übernommen). Damit gilt Δ ≤ a.
- Die Formel μ_i = (M_i)₁₂ + (M_i)₁₁/s folgt aus der ersten Zeile von M_iφ = μ_i Jφ.
- **Injektivität Λ → L\*.** Die Blöcke von Σ x_i A_i ⊗ B_i sind (1,1) = (2,2) = N(x), und (1,2) = Σ x p uᵀ = 0 sowie (2,1) = Σ x q vᵀ = 0, nach den Gruppengleichungen der Farben 1 und 2. Brent kontrahiert mit N(x) ergibt denselben Tensor mit Koeffizienten ⟨C_t, N(x)⟩. Aus der Unabhängigkeit folgt x_t = ⟨C_t, N(x)⟩.
- Beide Kerne haben dieselbe allgemeine Dimension λ, ihr Schnitt mindestens 2λ − b. Er injiziert in Ann(S(s) + S(t)) ⊆ L\*, und dieser Raum hat die Dimension a − Δ.
- b − λ ≤ h\* + τ ist OV R5 (übernommen). Daraus folgt 2(h\* + τ) ≥ b − a + Δ. Bei Δ ≤ 1 gilt τ = 0 nach (d).
- Bei a = Δ = 1 gilt h\* ≥ ⌈b/2⌉. Daraus folgen die Aussagen der Tafel: h\* = 0 entfällt bei b ≥ 1, h\* = 1 bei b ≥ 3.

**Präzisierung.**
- „Bei a = 1 ist Δ = 1 garantiert, wenn D(s) nicht konstant ist“ heißt genau: wenn D(s) ≠ V₀ ⊗ K, also e₀ ≥ 1.
- Der Koeffizientenvergleich in t zeigt D(s) = D(t) ⇒ D(s) = V₀. Die Umkehrung ist klar.

**Nachgerechnet am Zeugen** (`astra_own.py`). b = 2, λ = 1, τ = 1, h\* = 1, a = 14, Δ = 2. Damit gilt 2λ − b = 0 ≤ a − Δ = 12 und h\* ≥ b − λ − τ = 0. Beides stimmt, scharf ist es hier nicht.

## (f) §4: der Zeuge

**Gültigkeit, nachgerechnet** (`astra_own.py`, eigene Kodierung, unabhängig von `check.py`).
- Alle Brent-Gleichungen von ⟨3,2,6⟩ gelten, ohne Verletzung. Die 58 Produkte sind binär unabhängig, k = 5m − r = −28.
- |Ω| = 44, dim D_c = 14 in jeder Farbe, dim V = 40, θ = 2, dim V₀ = 16.
- Die allgemeinen Größen habe ich an zwei zufälligen Stellen s, t ∈ GF(2¹²⁷) mit gleichem Ergebnis bestimmt: dim D(s) = 14, g = 26, e₀ = 2, Δ = 2.
- Transporter: n = 1 (nur G(s) = (I, sI)), n₀ = 0, dim Syz = 4, dim Kos = 3, h\* = 1. Der Rang der L_i(t) für G(s) ist 2.

**Die beiden Relationen, nachgerechnet und hergeleitet.**
- x (Zeilen 1–8) ist eine Gruppenrelation mit N(x) = (e₁ + e₂)f₄ᵀ.
- Die Gewichte sind γ = 1 auf den Zeilen 1–4 und γ = s auf den Zeilen 5–8. Daraus folgt α¹ ≡ 0, α²_P = 1 und α³_P = 1 + s an den vier Punkten P mit dritter Koordinate eins (4, 5, 6, 7), sonst null.
- α ist also affin wie in FA N9.4, mit a₁ = 0 und a₂ = a₃/(1 + s) = dritte Koordinatenform. Wegen a₁ ≠ s²a₂ ist τ ≠ 0, im Einklang mit FA N9.5.
- ⟨[e₃]_×G(s), N(x)⟩ = det(e₁ + e₂, e₃, s·e₁) = s. Die Rechnung ist von Hand. `check.py` druckt den Wert nur als Text, mein τ = 1 bestätigt ihn.
- y (Zeilen 9–14): Alle sechs Zeilen haben u = p und v = q. N(y) ist die Summe der sechs Terme p qᵀ über die geordneten Paare verschiedener Punkte von ⟨e₁, e₂⟩. Das ergibt e₁f₂ᵀ + e₂f₁ᵀ. Mit (N(y), 0, 0) ∈ V gilt (1 + s)·N(y) ∈ D(s), also λ ≥ 1. Nachgerechnet ist λ = 1.

**Scheitern die Vermutungen in ihrer Form? Hergeleitet: ja, in der wörtlichen Allgemeinheit.**
- OV formuliert V1 („τ = 0 in jedem binären Verfahren“) und V2 („λ = 0 in jedem binären Verfahren“) im Rahmen „binär, unabhängige Produkte, allgemeines φ“. Der Zeuge erfüllt diesen Rahmen.
- FA §8 formuliert V1′ „für alle Gruppen, alle x ∈ Λ und alle Transporter“.
- Alle drei scheitern am Zeugen.
- Präzisierung zu AS §4: Der Satz „In Farbe eins hat die Gruppe p = e₂ zwei Beiträge s“ beschreibt eine Gruppe mit Summe null. Die von null verschiedenen Gruppensummen liegen in den Farben 2 und 3 (siehe oben). Das ist harmlos.

**Was unter positiver Ersparnis bleibt (hergeleitet und nachgerechnet).**
1. AS §§1–3 gelten für jedes k. Also gelten V1′ und V1 bei Δ ≤ 1 (insbesondere bei θ ≤ 1 oder e₀ ≤ 1), dazu 2λ ≤ b + a − Δ.
2. Der Zeuge liegt weit weg von der Klasse, um die es geht. Er hat k = −28 und g = 26, die Klasse k = 1, m ≤ 15 hat g = 0 (S4 in OV §0, übernommen). Außerdem ist n = 1 < 3k + g in der dort benutzten Form nicht vergleichbar.
3. **Beide Zeugenrelationen sind bei k ≥ 1 lokal unmöglich.**
   - Lemma S lautet f(U) ≤ r − 3j − R(m − j) (übernommen, `CA/opus-m14-f2-lage.md` Eingang 3). Mit r = 5m − k und B-040 (R(m′) ≥ 5m′ − 1, übernommen) folgt f(U) ≤ 2j − k + 1 ≤ 2j bei k ≥ 1.
   - Die Rechten der Zeilen 1–8 spannen j = 3 auf, ihre eigenen Pfade haben Rang 7 > 6.
   - Die Rechten der Zeilen 9–14 spannen j = 2 auf, ihre Pfade haben Rang 5 > 4 (`pathrank.py`).
   - Kein Verfahren mit k ≥ 1 enthält also diese Produkte, auch nicht nach einer linearen Einbettung der Rechten. Mit IH statt B-040 ist die Schranke 2j − 1, also noch enger.

Unter der Zusatzvoraussetzung k ≥ 1 berührt der Zeuge die drei Vermutungen also nicht. Sie bleiben vermutet, mit der Beleggrenze, die OV und FA selbst nennen: kein Testverfahren mit k = 1 und θ ≥ 1.

## (g) Kodierung (Stichprobe)

**Antigravity, `verify.py` (nachgerechnet und gelesen).** `run.sh` liefert Rückgabecode 0, die Ausgabe ist bytegleich mit `ref/verify.out` und `ref/false.out`.
- *Die 3 505 Modelle:* Der Code testet wirklich Ausrichtung, ν ≠ 0, ρ ≠ 0, dim ker T = 1 mit Träger {1, …, m_rel}, b − j = 10, f₁, Direktheit, K4 (Rang b + 11), b_c = v_c und Zweifarben-Nullität genau ⟨M⟩. Das testet die Folgerung an Daten, an denen sie schon bekannt war, nicht den Beweis.
- *Folgerung 3a „auf allen 42 Ebenenpaaren“:* Der Code prüft nur die Punktidentitäten q₁ + q₂ = p₁ + p₂, r₁ = p₁ + q₁ = p₂ + q₂ und r₁ ≠ r₂. Die Vektoridentität h_{2,r₁} = h_{2,r₂} kommt nur in der Gegenprobe `--false` an einem formalen Beispiel vor. Das Wort „nachgerechnet“ sagt hier mehr, als der Code tut.
- *Lemma 4 „auf allen 84 Tripeln“:* Getestet wird nur, dass die Ecke eindeutig ist (Punktarithmetik).
- *m_rel = 9:* Der Code legt P₀ = {1, 2} und P₁ = {4, 5, 6} fest. Diese Normierung ist über GL₃(F₂) und den Tausch p₁ ↔ p₂ zulässig, steht aber nirgends. Meine Rechnung ohne Normierung bestätigt das Ergebnis (siehe (b)).
- *g = 10:* Lemma S wird nur auf Vereinigungen ganzer Gruppen getestet. Die Verletzung aus (c) entgeht dem Prüfer.
- *Gegenprobe `--false`:* Sie zeigt, dass f₁ ≤ 1 nötig ist: Eine formale Konfiguration aus vier Ω hat Kreuzrang vier und h_{2,5} = h_{2,6}. Der Rückgabecode eins ist fest eingebaut. Ein verfälschter Prüfer oder verfälschte Daten werden nicht getestet.
- **Urteil: trägt mit Präzisierung.**

**Astra, `check.py` (nachgerechnet und gelesen).** `run.sh` liefert Rückgabecode 0. Ich habe die Ausgabe selbst mit `reference.txt` verglichen, sie ist bytegleich.
- Getestet werden:
  - die Transporteridentität G(s)(u + sv) = (a + sb)(p + sq) für alle 58 Zeilen, durch Koeffizientenvergleich;
  - die Wertebereiche einschließlich C_i ≠ 0;
  - Rang 58 und Brent auf allen 18 Ausgabescheiben;
  - dim V und θ;
  - die Gruppengleichungen von x und y, N(x), N(y) und (N(y), 0, 0) ∈ V.
- Beide Gegenproben werden verworfen: ein gekipptes Ausgabebit an Brent, Zeile 1 aus x entfernt an den Gruppengleichungen.
- Nicht berechnet werden der Paarungswert s, der nur als Text ausgegeben wird, sowie α, Δ, λ und τ. Das deckt sich mit der Kennzeichnung „hergeleitet“ in AS. Mein Programm rechnet diese Größen nach.
- **Lücke (formal):** AS §4 sagt „Der Prüfer vergleicht die Ausgabe selbst mit reference.txt“, und der Auftrag verlangt das. Weder `check.py` noch `run.sh` liest `reference.txt`. Den Vergleich hat nur der Begleitchat gemacht. Inhaltlich trägt der Prüfer.

---

# Teil 2: Was sich ergibt (vermutet)

1. **V1′, V1 und V2 mit Lemma-S-Zusatz.**
   - Vorschlag: „In jedem binären Verfahren, in dem Lemma S mit positiver Ersparnis gilt (f(U) ≤ 2j − k + 1 für alle rechten U, k ≥ 1), ist α = 0 für alle Gruppen, Relationen x ∈ Λ und Transporter; ebenso τ = λ = 0.“
   - Diese Form schließt den Zeugen aus, denn beide Relationen verletzen die Schranke (f).
   - Sie reicht für OV R6, denn die Klasse k = 1 erfüllt Lemma S mit B-040.
   - Als nächste Frage scheint mir lohnend: Erzwingt der Fehlerrang zwei aus AS §2 (rank L_i(t) ≥ 2) viele Pfade über einem kleinen Rechtsraum? Im Zeugen sitzen die Fehlerzeilen von x mit sieben Pfaden über einem dreidimensionalen Rechtsraum. Ein lokaler Satz „Fehlerrang ≥ 2 ⇒ f(U) > 2j für den Rechtsspann U des Fehlerträgers“ gäbe mit Lemma S die Aussage V1′ bei k ≥ 1.
   - Prüfen ließe sich die Fassung mit Astras Bauweise (Produkte in Transporterform) und einem zusätzlichen Lemma-S-Filter.

2. **Astras a ist d_Ω + q.**
   - Nach FA N3 hat U_r = {x ∈ K^Ω : Σ x_t C_t = 0} die Dimension u und schneidet 𝕄 trivial (übernommen). Also ist dim L = |Ω| − u.
   - Mit S1 und TK T1 (θ + σ₃ = g + u + d_Ω + q, übernommen) folgt a = θ + σ₃ − g − u = d_Ω + q.
   - Damit gilt Δ ≤ min(θ, e₀, d_Ω + q). In jeder Basis mit d_Ω + q ≤ 1 gälten V1′ und V1 nach AS §2, also τ = 0, und OV R5 gäbe h\* ≥ b − λ.
   - Nach TK T2 erzwingt u + d_Ω + q = 1 schon θ = 1. Neu wäre der Fall θ ≥ 2 mit u ≥ 1 und d_Ω + q ≤ 1.
   - Nächste Frage: Welche Zweige der Profile mit d = 1 (E₁₁, C₁₂, 14.7, 15.9) lassen eine Basis mit d_Ω + q ≤ 1 zu? Bei 14.8 hilft das nicht (TK T8: d_Ω = q = 2).
   - Ich habe nur die Identität a = |Ω| − dim U_r − dim Syz am Zeugen nachgerechnet (14 = 44 − 26 − 4), nicht T1.

3. **Koeffizientenform von Lemma S für den Fall g = 10 (Teil A).**
   - Bei k = 0 sei N′ ⊆ N ein Teilraum der Dimension e mit 3e ≤ 11. Dann enthält U = ℰ⁻¹(A ⊗ N′) jeden Gruppenvektor mit Koeffizient in N′, und dim U ≤ 3e.
   - Mit der Punktdirektheit folgt Σ_{c,p} dim(ν(W_{c,p}) ∩ N′) ≤ 6e − 1. Bei k = 1 tritt 3e + 1 an die Stelle von 3e.
   - Für e = 1 heißt das: Zwei Inaktive mit gleichem ν teilen eine Gruppe. Sonst gäben ihre sechs Plätze sechs Gruppen.
   - Beide Modelle aus AG §4 verletzen genau diese Bedingung.
   - Vermutung: Eine Modellsuche bei g = 10 mit diesem Filter, zusammen mit D̃ und dim ker D̃ ≥ 4, wird sehr eng. Vielleicht schließt sie g = 10 schon auf der Inaktivseite, ohne `rank10` und `length10`. Das wäre die eigentliche Antwort auf GL Teil 2, Punkt 3.

---

## Offenlegung und Verbrauch

**Gelesen:**
- `CLAUDE.md` und der Auftrag. Von `PROTOKOLL.md` nur die Gliederung, von `STATUS.md` den Kopf, von `LOG.md` die letzten Einträge. Die Dateien sind sehr groß, und der Auftrag liegt außerhalb der Stufen.
- AG mit `verify.py`, `run.sh` und `ref/`; AS mit `check.py`, `run.sh`, `witness.txt` und `reference.txt`.
- Die Aufträge `CA/auftrag-antigravity-saettigungsstarre.md` und `erkundung/moonshots/auftrag-astra-sechzehner.md`, dazu `versuche/V-AS-astra-sechzehner.md` und die beiden Begleitchat-Läufe.
- SAT ganz, UNG §§1–5, aus GL die Tafel, P1, P2, S\* und Teil 2.
- KD §§1–3, FA §0, §1, §§8–9, OV §§0–7, die Tafel von TK.
- Aus `CA/opus-m14-f2-lage.md` die Eingänge, aus `CA/opus-14-3-theta.md` die Tafel und Lemma S.
- Aus SATs Ordner `src/quotient.py` (Filter und `main`), den Eingang von `src/five.py`, `ref/sat.out`, `ref/final-u0-*.jsonl` und `input/pilot-u*.jsonl`.

**Projektgedächtnis:** Mir wurde nichts eingeblendet.

**Verbrauch:** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit insgesamt wenige Minuten, jeder Lauf unter zwei Minuten. Eine breitere Lemma-S-Suche bis Dimension sechs habe ich nach etwa zwei Minuten abgebrochen. Für den Befund in (c) reicht der Lauf bis Dimension drei.

## Anhang: eigene Programme

Python 3, nur Standardbibliothek, Aufruf jeweils mit `python3 -I` aus der Wurzel des Repos. `astra_own.py` bestimmt die allgemeinen Ränge durch Einsetzen zufälliger s, t ∈ GF(2¹²⁷). Ich habe es mit den Saaten 1 und 2 laufen lassen, beide mit derselben Ausgabe.


| Programm | Aufruf | Zweck | Ausgabe (gekürzt) |
|---|---|---|---|
| `astra_own.py` | `python3 -I astra_own.py erkundung/moonshots/astra-sechzehner/witness.txt 1` | (f): Brent, Rang, V, θ, Δ, g, e₀, b, λ, n, h\*, τ, a, α | `Delta 2 g 26 e0 2`, `lambda 1`, `h* 1 tau 1 … a 14` |
| `satsplit.py` | `python3 -I satsplit.py erkundung/char2-allgemein/chatgpt-14-3-h5-saettigung` | (b): Ursache der Sättigungs-Ausfälle | `1 0 {out-excess: 31}`, `0 1 {out-excess: 624, pass: 2208}`, `0 0 {out-excess: 1056, pass: 192}` |
| `m9_own.py` | `python3 -I m9_own.py` | (b): Endspiel m_rel = 9 ohne Normierung | 33 264 / 16 800 / 4 368 ausgeschlossen, kein Überlebender |
| `lemmas_witness.py` | `python3 -I lemmas_witness.py` | (c): Lemma S auf dreidimensionalen Räumen | U = [16384, 512, 16], f = 6, in c789 und c888 |
| `k23_lemmas.py` | `python3 -I k23_lemmas.py` | (c), Nebenbefund: K_{2,3}-Zeuge | größter Überschuss 0 in Dimension 1–7 |
| `pathrank.py` | `python3 -I pathrank.py erkundung/moonshots/astra-sechzehner/witness.txt` | (f): f(U) der Zeugenrelationen | `x … j 3 own path rank 7`, `y … j 2 own path rank 5` |

### `astra_own.py`

```python
# Independent re-check of Astra's witness: generic quantities via random s,t in GF(2^127).
import sys, random, itertools
random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
POLY = (1 << 127) | 3   # x^127 + x + 1, irreducible trinomial
def gmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> 127: a ^= POLY
    return r
def ginv(a):
    # a^(2^127-2)
    r, e = 1, (1 << 127) - 2
    while e:
        if e & 1: r = gmul(r, a)
        a = gmul(a, a); e >>= 1
    return r
def rank_field(rows, ncols):
    rows = [list(r) for r in rows]; rk = 0; piv_cols = []
    for c in range(ncols):
        pr = None
        for i in range(rk, len(rows)):
            if rows[i][c]: pr = i; break
        if pr is None: continue
        rows[rk], rows[pr] = rows[pr], rows[rk]
        inv = ginv(rows[rk][c]); rows[rk] = [gmul(inv, x) for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c]:
                f = rows[i][c]; rows[i] = [x ^ gmul(f, y) for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk, rows[:rk]
def nullspace_field(rows, ncols):
    rk, R = rank_field(rows, ncols)
    pivs = []
    for r in R:
        pivs.append(next(j for j, x in enumerate(r) if x))
    free = [j for j in range(ncols) if j not in pivs]
    basis = []
    for f in free:
        v = [0]*ncols; v[f] = 1
        for r, pc in zip(R, pivs): v[pc] = r[f]
        basis.append(v)
    return basis
bit = lambda x, i: (x >> i) & 1
m = 6
rows = [tuple(map(int, l.split())) for l in open(sys.argv[1])]
r = len(rows)
vec3 = lambda x: [bit(x, i) for i in range(3)]
vecm = lambda x: [bit(x, i) for i in range(m)]
# --- Brent, own encoding
A = [[[vec3(p)[i], vec3(q)[i]] for i in range(3)] for p,q,u,v,c in rows]
B = [[vecm(v), vecm(u)] for p,q,u,v,c in rows]
C = [[[bit(c, 6*i+j) for j in range(m)] for i in range(3)] for p,q,u,v,c in rows]
bad = 0
for i,a,a2,j,i2,j2 in itertools.product(range(3),range(2),range(2),range(m),range(3),range(m)):
    s_ = 0
    for t in range(r): s_ ^= A[t][i][a] & B[t][a2][j] & C[t][i2][j2]
    if s_ != (1 if (a==a2 and i==i2 and j==j2) else 0): bad += 1
print("brent_violations", bad)
# product independence (binary rank of vec(A) x vec(B))
def f2rank(vs):
    b = []
    for v in vs:
        for x in b: v = min(v, v ^ x)
        if v: b.append(v)
    return len(b)
prodvecs = []
for t in range(r):
    v = 0; k = 0
    for i in range(3):
        for a in range(2):
            for a2 in range(2):
                for j in range(m):
                    if A[t][i][a] & B[t][a2][j]: v |= 1 << k
                    k += 1
    prodvecs.append(v)
print("product_rank", f2rank(prodvecs), "r", r, "k=5m-r", 5*m - r)
# --- paths
def outer(P, U): # 3 x m binary matrix -> int
    x = 0
    for i in range(3):
        if bit(P,i):
            x |= U << (m*i)
    return x
z = [(outer(p,u), outer(q,v), outer(p^q, u^v)) for p,q,u,v,c in rows]
dimV = f2rank([z1 | z2 << 18 | z3 << 36 for z1,z2,z3 in z])
dimD = [f2rank([zz[cc] for zz in z]) for cc in range(3)]
dimV0 = f2rank([zz[cc] for zz in z for cc in range(3)])
theta = sum(dimD) - dimV
Omega = [t for t,(p,q,u,v,c) in enumerate(rows) if p and q and p != q]
print("dimV", dimV, "dimD", dimD, "theta", theta, "dimV0", dimV0, "|Omega|", len(Omega))
# --- generic D(s)
def to_field_mat(x):  # binary 3x m matrix int -> list of 18
    return [bit(x, k) for k in range(18)]
def Dgens(s):
    gens = []
    for p,q,u,v,c in rows:
        l = [bit(p,i) ^ gmul(s, bit(q,i)) for i in range(3)]
        rr = [bit(u,j) ^ gmul(s, bit(v,j)) for j in range(m)]
        gens.append([gmul(l[i], rr[j]) for i in range(3) for j in range(m)])
    return gens
s = random.getrandbits(127) | 2; t = random.getrandbits(127) | 4
Ds = Dgens(s); Dt = Dgens(t)
dimDs, _ = rank_field(Ds, 18); dimDt, _ = rank_field(Dt, 18)
dimDst, _ = rank_field(Ds + Dt, 18)
Delta = dimDst - dimDs
g = dimV - dimDs; e0 = dimV0 - dimDs
print("dimD(s)", dimDs, "dimD(t)", dimDt, "Delta", Delta, "g", g, "e0", e0)
# --- Lambda: binary group relations on Omega
cols = []
for t_ in Omega:
    p,q,u,v,c = rows[t_]
    x = 0
    for col,(P,U) in enumerate(((p,u),(q,v),(p^q,u^v))):
        x |= U << (m*(7*col + P - 1))
    cols.append(x)
# binary nullspace
def f2null(cols):
    n = len(cols); rowsb = {}
    for i,cv in enumerate(cols):
        k = 0
        while cv:
            if cv & 1: rowsb[k] = rowsb.get(k,0) ^ (1 << i)
            cv >>= 1; k += 1
    piv = {}
    for rv in rowsb.values():
        while rv:
            h = rv.bit_length()-1
            if h in piv: rv ^= piv[h]
            else: piv[h] = rv; break
    # solve via brute: use Gaussian elimination to RREF
    R = sorted(piv.values(), reverse=True)
    # full reduce
    pl = []
    for rv in R:
        h = rv.bit_length()-1
        pl.append((h, rv))
    pl.sort(reverse=True)
    red = []
    for h, rv in pl:
        for h2, r2 in red:
            if (rv >> h2) & 1: rv ^= r2
        for idx,(h2,r2) in enumerate(red):
            if (r2 >> h) & 1: red[idx] = (h2, r2 ^ rv)
        red.append((h, rv))
    pivset = {h for h,_ in red}
    basis = []
    for f in range(n):
        if f in pivset: continue
        vv = 1 << f
        for h, rv in red:
            if (rv >> f) & 1: vv |= 1 << h
        basis.append(vv)
    for vv in basis:
        acc = 0
        for i in range(n):
            if (vv >> i) & 1: acc ^= cols[i]
        assert acc == 0
    return basis
Lam = f2null(cols); b = len(Lam)
def Nmat(xmask):
    acc = 0
    for i,t_ in enumerate(Omega):
        if (xmask >> i) & 1:
            p,q,u,v,c = rows[t_]; acc ^= outer(p, v)
    return acc
print("b=dim Lambda", b)
# lambda = b - rank(N(Lambda) mod D(s))
NL = [to_field_mat(Nmat(x)) for x in Lam]
rk_all, _ = rank_field(Ds + NL, 18)
lam = b - (rk_all - dimDs)
print("lambda", lam)
# --- transporters over K at s: G (3x6) with l_phi x (G rho_phi) = 0 for all rows
def cross_rows(l):  # matrix of y -> l x y
    l0,l1,l2 = l
    return [[0, l2, l1], [l2, 0, l0], [l1, l0, 0]]  # char 2
eqs = []
for p,q,u,v,c in rows:
    l = [bit(p,i) ^ gmul(s, bit(q,i)) for i in range(3)]
    rr = [bit(u,j) ^ gmul(s, bit(v,j)) for j in range(m)]
    X = cross_rows(l)
    for a in range(3):
        # (l x G rr)_a = sum_b X[a][b] * sum_j G[b][j] rr[j]
        eqs.append([gmul(X[a][bb], rr[j]) for bb in range(3) for j in range(m)])
Gbasis = nullspace_field(eqs, 18); n = len(Gbasis)
# n0: binary color-independent transporters
eqs0 = []
for p,q,u,v,c in rows:
    for P,U in ((p,u),(q,v),(p^q,u^v)):
        X = cross_rows(vec3(P))
        for a in range(3):
            eqs0.append([X[a][bb] & bit(U,j) for bb in range(3) for j in range(m)])
n0 = len(nullspace_field(eqs0, 18))
# Kos
def crossmat(w):
    return cross_rows(w)
Kos = []
for G in Gbasis:
    for w in ([1,0,0],[0,1,0],[0,0,1]):
        W = crossmat(w)
        Y = [0]*18
        for i in range(3):
            for j in range(m):
                acc = 0
                for k_ in range(3): acc ^= gmul(W[i][k_], G[k_*m + j])
                Y[i*m+j] = acc
        Kos.append(Y)
dimKos, KosB = rank_field(Kos, 18)
dimSyz = 18 - dimDs
hstar = dimSyz - dimKos
# tau: rank of pairing Kos x N(Lambda)
pair = [[0]*b for _ in range(len(KosB))]
for i,Y in enumerate(KosB):
    for jx, x in enumerate(Lam):
        N = to_field_mat(Nmat(x)); acc = 0
        for a_, b_ in zip(Y, N):
            if b_: acc ^= a_
        pair[i][jx] = acc
tau, _ = rank_field(pair, b) if b else (0, None)
# a = dim L - dim Syz
L = f2rank([rows[t_][4] for t_ in Omega])
a = L - dimSyz
print("n", n, "n0", n0, "dimSyz", dimSyz, "dimKos", dimKos, "h*", hstar, "tau", tau, "dimL", L, "a", a, "u=|Omega|-dimL", len(Omega) - L)
print("check Delta<=theta", Delta <= theta, "Delta<=a", Delta <= a, "Delta<=e0", Delta <= e0)
print("check 2lam-b<=a-Delta", 2*lam - b <= a - Delta, "check h*>=b-lam-tau", hstar >= b - lam - tau)
# --- G(s) = (I, sI): Gx = x_low + s x_high
def Gs(x, sv):
    return [bit(x, i) ^ gmul(sv, bit(x, 3+i)) for i in range(3)]
# verify transporter and compute gamma, E at Omega
ok = True; gam = {}; E = {}
for t_, (p,q,u,v,c) in enumerate(rows):
    lhs = [x ^ gmul(s, y) for x, y in zip(Gs(u, s), Gs(v, s))]
    l = [bit(p,i) ^ gmul(s, bit(q,i)) for i in range(3)]
    # check lhs parallel to l
    X = cross_rows(l)
    cr = [0,0,0]
    for a_ in range(3):
        for bb in range(3): cr[a_] ^= gmul(X[a_][bb], lhs[bb])
    if any(cr): ok = False
    if t_ in Omega:
        idx = next(i for i in range(3) if l[i])
        g_ = gmul(lhs[idx], ginv(l[idx])); gam[t_] = g_
        E[t_] = [x ^ gmul(g_, bit(q, i)) for i, x in enumerate(Gs(v, s))]
print("G(s) transporter on all rows", ok)
# rank of L_i(t) = p x E + t (q x E), evaluated at random t
def cross(a_, b_):
    return [gmul(a_[1], b_[2]) ^ gmul(a_[2], b_[1]), gmul(a_[2], b_[0]) ^ gmul(a_[0], b_[2]), gmul(a_[0], b_[1]) ^ gmul(a_[1], b_[0])]
Lvecs = []
for t_ in Omega:
    p,q,u,v,c = rows[t_]
    pe = cross(vec3(p), E[t_]); qe = cross(vec3(q), E[t_])
    Lvecs.append([x ^ gmul(t, y) for x, y in zip(pe, qe)])
print("rank of L_i(t) over Omega for G(s)", rank_field(Lvecs, 3)[0])
# x = rows 1..8 (0-based 0..7), check group relation and alpha
xs = list(range(8))
from collections import defaultdict
alpha = defaultdict(int)
for t_ in xs:
    p,q,u,v,c = rows[t_]
    for col, P in enumerate((p, q, p^q)):
        alpha[(col, P)] ^= gam[t_]
nz = {k_: v_ for k_, v_ in alpha.items() if v_}
print("alpha nonzero groups for x (color,point): value in {1,s,1+s,other}:",
      {k_: ('1' if v_ == 1 else 's' if v_ == s else '1+s' if v_ == s ^ 1 else 'other') for k_, v_ in nz.items()})
```

### `satsplit.py`

```python
# Split the saturation-outs of quotient.py by cause: colour excess (beta_c != w_c) vs b_c type.
import sys, json, itertools
from collections import Counter, defaultdict
BASE = sys.argv[1]
sys.path.insert(0, BASE + '/src')
import quotient as qm
Qs = defaultdict(set)
for l in open(BASE + '/ref/inactive.jsonl'):
    m,pat,d,nu,k,X,bcs,wcs,r,dc = json.loads(l)
    for p in itertools.permutations(range(3)):
        Qs[k].add((tuple(bcs[j] for j in p), tuple(dc[j] for j in p)))
for u,eq in ((1,0),(0,1),(0,0)):
    ct = Counter()
    for line in open(BASE + f'/input/pilot-u{u}-{eq}.jsonl'):
        nm,i,a,R = json.loads(line)
        P,Q,e,B,w,ts,n,C = qm.ckrow(a,u)
        for b,*old in R:
            k,S,model = b[:3]
            if len(S) != 6+u: continue
            exc = tuple(x-y for x,y in zip(B,w))
            choices = [bc for bc,dc in Qs[k] if dc == exc and all(x<=y for x,y in zip(bc,B))]
            if not choices:
                ct['out-excess' if any(exc) else 'out-bctype'] += 1
            else:
                ct['pass'] += 1

    print(u, eq, dict(ct))
```

### `m9_own.py`

```python
# Own exhaustive check of the m_rel=9, k=1 endgame (Antigravity §3 (C)), no normalisation of P0/P1.
import itertools
from collections import Counter
pts = range(1, 8)
def span(a, b): return {0, a, b, a ^ b}
stats = Counter()
for p1, p2 in itertools.permutations(pts, 2):
    H = [q for q in pts if q not in span(p1, p2)]
    for P1 in itertools.combinations(H, 3):
        for qb in P1:
            S = [(p, q) for p in (p1, p2) for q in P1]
            e1, e2 = (p1, qb), (p2, qb)
            Aset = [e for e in S if e not in (e1, e2)]
            # S' : size 7, K_{2,3}+duplicate, (k0',k1') in {(2,3),(3,2)}, contains e1,e2 as edge types
            for P0s in itertools.combinations(pts, 2):
                for P1s in itertools.combinations(pts, 3):
                    for (A0, A1) in ((P0s, P1s), (P1s, P0s)):  # (2,3) or (3,2)
                        if not ({p1, p2} <= set(A0) and qb in A1): continue
                        edges = [(a, b) for a in A0 for b in A1]
                        if any(a == b for a, b in edges): continue
                        # Lemma 3(1): the side of size 2 spans a plane avoided by the other side
                        small, big = (A0, A1) if len(A0) == 2 else (A1, A0)
                        lem31 = not (set(big) & span(*small))
                        for dup in edges:
                            Sp = edges + [dup]
                            B0 = list(Sp); B0.remove(e1); B0.remove(e2)
                            M = Aset + B0
                            lines = {frozenset((a, b, a ^ b)) for a, b in M}
                            single = any(v == 1 for c in range(3) for v in Counter((a, b, a ^ b)[c] for a, b in M).values())
                            if not lem31: stats['excluded: S\' violates Lemma 3(1)'] += 1
                            elif len(lines) < 6: stats['excluded: <6 lines'] += 1
                            elif single: stats['excluded: singleton group'] += 1
                            else: stats['SURVIVES'] += 1
print(dict(stats))
```

### `lemmas_witness.py`

```python
# Lemma S check f(U)=dim(V ∩ (A⊗U)^3) on all 3-dim subspaces spanned by group vectors (Antigravity g=10 models).
import itertools
h = 5
def tens(p, v, dim):
    out = 0
    for b in range(3):
        if (p >> b) & 1: out |= v << (b*dim)
    return out
def basis(vs):
    b = []
    for v in vs:
        for x in b: v = min(v, v ^ x)
        if v: b.append(v); b.sort(reverse=True)
    return b
def in_span(v, b):
    for x in b: v = min(v, v ^ x)
    return v == 0
def spanset(g):
    s = {0}
    for v in g: s |= {x ^ v for x in s}
    return s
models = {
 'c789': [((1,4,5),1),((1,4,5),2),((1,5,4),4),((1,5,4),8),((2,4,6),16),((2,5,7),16),((3,4,7),16),((3,5,6),28),((1,7,6),1),((1,7,6),7)],
 'c888': [((1,4,5),1),((1,4,5),2),((1,5,4),4),((1,5,4),8),((2,4,6),16),((2,5,7),16),((3,4,7),16),((3,5,6),24),((1,6,7),13),((2,7,5),1)],
}
for name, cand in models.items():
    groups = {}
    for (p0,p1,p2), nu in cand:
        x = tens(p0, nu, h); y = tens(p1, nu, h)
        for col,(p,v) in enumerate(((p0,x),(p1,y),(p2,x^y))): groups.setdefault((col,p), []).append(v)
    gb = {k: basis(g) for k, g in groups.items()}
    vecs = sorted({v for g in gb.values() for v in spanset(g)} - {0})
    best = None; found = 0
    for trip in itertools.combinations(vecs, 3):
        U = basis(list(trip))
        if len(U) != 3: continue
        f = 0; parts = []
        for k, g in gb.items():
            c = sum(1 for s in spanset(g) if in_span(s, U))
            d = c.bit_length() - 1
            if d: parts.append((k, d))
            f += d
        if f >= 6:
            found += 1
            if best is None: best = (U, f, parts)
    print(name, 'violations f3>=6 (triples counted with multiplicity):', found)
    if best:
        U, f, parts = best
        print('  U basis (15-bit A(x)N coords, ints):', U, 'f=', f)
        print('  groups (color,point): dim of intersection', parts)
        for k, d in parts:
            print('   ', k, 'group basis', gb[k], 'in U:', [s for s in spanset(gb[k]) if s and in_span(s, U)])
```

### `k23_lemmas.py`

```python
# Lemma S check on all subspaces spanned by group vectors for the K_{2,3} witness (Antigravity §3, k=1).
def tens(p, v, dim):
    out = 0
    for b in range(3):
        if (p >> b) & 1: out |= v << (b*dim)
    return out
def basis(vs):
    b = []
    for v in vs:
        for x in b: v = min(v, v ^ x)
        if v: b.append(v); b.sort(reverse=True)
    return b
def rref(vs):
    b = sorted(basis(vs), reverse=True)
    for i in range(len(b)):
        for j in range(len(b)):
            if i != j and (b[j] >> (b[i].bit_length()-1)) & 1: b[j] ^= b[i]
    return tuple(sorted(b, reverse=True))
def in_span(v, b):
    for x in b: v = min(v, v ^ x)
    return v == 0
def spanset(g):
    s = {0}
    for v in g: s |= {x ^ v for x in s}
    return s
dn = 2
trip = [(1,4,5),(1,5,4),(1,6,7),(2,4,6),(2,5,7),(2,6,4)]
pairs = [(tens(1,1,dn),tens(4,1,dn)),(tens(1,2,dn),tens(5,2,dn)),(tens(1,3,dn),tens(6,3,dn)^(1<<6)),
         (tens(2,1,dn),tens(4,1,dn)),(tens(2,2,dn),tens(5,2,dn)),(tens(2,3,dn),tens(6,3,dn)^(1<<6))]
groups = {}
for (p0,p1,p2),(x,y) in zip(trip,pairs):
    for col,(p,v) in enumerate(((p0,x),(p1,y),(p2,x^y))): groups.setdefault((col,p),[]).append(v)
gb = {k: basis(g) for k,g in groups.items()}
vecs = sorted({v for g in gb.values() for v in spanset(g)} - {0})
frontier = {()}; seen=set(); worst=-99
for d in range(1, 8):
    new=set()
    for U in frontier:
        for v in vecs:
            if in_span(v,U): continue
            W = rref(list(U)+[v])
            if W not in seen: seen.add(W); new.add(W)
    frontier = new
    for U in frontier:
        f = sum((sum(1 for s in spanset(g) if in_span(s,U))).bit_length()-1 for g in gb.values())
        worst = max(worst, f-(2*d-1))
    print('dim',d,'subspaces',len(frontier),'max slack',worst)
```

### `pathrank.py`

```python
# f(U) = dim(V ∩ (A⊗U)^3) for the right spans of Astra's two witness relations.
import sys
rows = [tuple(map(int, l.split())) for l in open(sys.argv[1])]
m = 6
def outer(P, U):
    x = 0
    for i in range(3):
        if (P >> i) & 1: x |= U << (m*i)
    return x
def basis(vs):
    b = []
    for v in vs:
        for x in b: v = min(v, v ^ x)
        if v: b.append(v); b.sort(reverse=True)
    return b
def z(r):
    p, q, u, v, c = r
    return outer(p, u) | outer(q, v) << 18 | outer(p ^ q, u ^ v) << 36
V = basis([z(r) for r in rows])
for name, idx in (('x rows 1-8', range(0, 8)), ('y rows 9-14', range(8, 14))):
    U = basis([w for t in idx for w in rows[t][2:4]])
    W = basis([outer(1 << i, uu) << (18*c) for c in range(3) for i in range(3) for uu in U])
    f = len(V) + len(W) - len(basis(V + W))
    own = len(basis([z(rows[t]) for t in idx]))
    print(name, 'j', len(U), 'own path rank', own, 'f(U)', f)
```
