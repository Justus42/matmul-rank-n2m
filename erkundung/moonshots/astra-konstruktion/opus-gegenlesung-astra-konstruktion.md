Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Astras Konstruktion und Nebenbehauptungen (Claude Code, Opus)

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1. Konstruktion (§§1–2) | trägt mit Reparatur (Körperschwelle) | Identität, Interpolation, Termzahl n·N_d + p·N_{d+1} und Bilinearität sind von Hand richtig und an elf Fällen exakt nachgerechnet; die Konstruktion gilt über jedem unendlichen Körper und über F_q genau ab q ≥ d + 1 (nicht erst ab d + 2). |
| 2. Folgerung | trägt | r/m = n + p + p(np−1)/(d+1) → n + p; bei ⟨4,2,m⟩ unter 70/11 ab d = 38, unter 108/17 ab d = 39. |
| 3. §§3–5 (κ₀, rk L, minimale Zerlegungen) | trägt (relativ zu den übernommenen Yang-Eingängen) | K_const ist der Syzygienkern (8), die Schranken (9) und die Formel (10) stimmen und sind nachgerechnet; das Vier-Punkte-Argument ist richtig, an einer Stelle reicht „⊆“ statt „=“. |
| 4. §6 (größere Steigung über F_q) | trägt (relativ zu Yangs (2) und Lemma 11) | Wahl von x, Injektivität, Informationsmenge, Mittelung und Körpererweiterung sind von Hand richtig; nicht numerisch nachgerechnet. |
| 5. §7 (Fehler bei Dot) | trägt: Der Fehler trifft zu, Reparatur für Dot angegeben | Die auf aktive Terme eingeschränkte Identität (22) ist falsch (Astras Test ergibt −1 gegen 0, nachgerechnet); Dots Zählung wird richtig mit „ausgabeaktiven“ Termen; kein späterer Bericht auf `main` benutzt (22). |

**Lesestand.** `main` beim Start: Commit `f9a5ec100e7cec15e5d3ebdad981ea7b6c906f59`. Der Auftrag lag dort noch nicht. Ich habe ihn aus dem offenen Pull Request 1579 gelesen (Zweig `begleitchat-astra-auftraege`, Commit `ff78fda9680d3ae57bf9740c13ac6fe8a7d07b59`). Alle anderen Dateien habe ich auf `f9a5ec10` gelesen.

**Gelesen.** `CLAUDE.md`; der Auftrag; `erkundung/moonshots/openrouter/astra-steigung-n2m.md` (ganz); `erkundung/moonshots/astra-konstruktion/begleitchat-pruefung.md`; `erkundung/moonshots/fable-yang-rkl.md`; `erkundung/moonshots/chatgpt-kappa0.md`; `erkundung/moonshots/gemini-app-yang-rkl.md` (Teil 1–2, für Yangs (2), Lemma 10 und 11). Für Punkt 5 habe ich das Repo nach (22) und „aktive Terme“ durchsucht. Das Yang-PDF habe ich nicht gelesen. Yangs (2) und Lemma 11 sind für mich **übernommen (Quelle: Gemini-Nachlese)**.

**Autor und Verbrauch.** Claude Code (Opus), Effort medium, als Leser. Ein Rechenblock von unter einer Minute Laufzeit (Python mit numpy, exakt über Primkörpern; Programm im Anhang). Keine Fremdmodell-Anfrage, keine Subagenten. Ins Projektgedächtnis ist nichts eingeblendet worden.

---

## 1. Konstruktion (§§1–2)

**hergeleitet (von Hand nachvollzogen).**

- **Identität.** Für f = (f_0, …, f_{p−1}) ∈ P_d^p und a = Σ A_{ik} X_{ik} gilt nach der Produktregel ∂_{ik}(a f_k) = A_{ik} f_k + a ∂_{ik} f_k. Summiert über k ergibt das D_i(a f) = (AB)_i + a·D_i(f). Die Produktregel für formale Ableitungen gilt in jeder Charakteristik. Es wird nirgends dividiert. Die Gradbuchhaltung stimmt: a f_k ∈ P_{d+1}, ∂_{ik}(a f_k) ∈ P_d, D_i(f) ∈ P_{d−1}, a·D_i(f) ∈ P_d.
- **Format.** Y = F^m wird über die Monombasis mit P_d identifiziert (m = N_d). B ∈ F^{p×m} entspricht f ∈ P_d^p, die i-te Ausgabezeile entspricht (AB)_i = Σ_k A_{ik} f_k ∈ P_d. Das ist genau das Matrixprodukt ⟨n,p,m⟩.
- **Terme.** Klasse I gibt es für jeden Punkt π einer unisolventen Menge 𝒫 von P_{d+1} (|𝒫| = N_{d+1}) und jedes k < p. Der Term ist das Produkt a(π)·f_k(π) mit Ausgabe (∂_{1k}ℓ_π, …, ∂_{nk}ℓ_π), wobei ℓ_π das Lagrange-Polynom ist. Klasse II gibt es für jeden Punkt ϰ einer unisolventen Menge 𝒬 von P_d (|𝒬| = N_d) und jedes b ≤ n. Der Term ist a(ϰ)·(−D_b(f)(ϰ)) mit Ausgabe e_b·u_ϰ. Hier ist a(π) linear in A und f_k(π) bzw. D_b(f)(ϰ) linear in B. Jeder Term ist also ein Produkt zweier Linearformen. Die Ausgaben sind feste Matrizen. Damit liegt eine exakte bilineare Zerlegung mit p·N_{d+1} + n·N_d Termen vor. Die beiden Punktmengen sind unabhängig voneinander wählbar.
- **Körper.** Gebraucht wird nur, dass die Auswertung P_e → F^{N_e} an einer Punktmenge für e = d und e = d + 1 bijektiv ist.
  - Über einem unendlichen Körper ist das immer erfüllt, in jeder Charakteristik.
  - **Über F_q gilt es genau dann, wenn d + 1 ≤ q** (bei np ≥ 2). Für e ≤ q ist die Auswertung auf ganz F_q^{np} injektiv auf P_e. Die Reduktion X^q ↦ X bildet die Monome vom Grad e injektiv auf reduzierte Monome ab: Nur X_i^e mit e = q wird reduziert, und zwar auf X_i vom Grad 1 ≠ q. Reduzierte Polynome sind als Funktionen verschieden. Daraus wählt man N_e Zeilen aus. Für e = q + 1 verschwindet X^qY − XY^q auf F_q^{np}.
  - Der Begleitchat schreibt „q ≥ d + 2“. Das reicht aus, ist aber nicht scharf. **Reparatur: q ≥ d + 1.**
  - Für q ≤ d versagt die Konstruktion in dieser Form. Ob eine andere Rechnung der Produkte a·g dort hilft, habe ich nicht untersucht.

**gerechnet.** Das Programm (Anhang A) baut die Zerlegung mit Lagrange-Basen und vergleicht Σ_r A_r ⊗ B_r ⊗ C_r eintragsweise mit dem Tensor ⟨n,p,m⟩:

| Körper | (n, p, d) | m | Terme | Abweichungen |
|---|---|---|---|---|
| F_32003, Zufallspunkte | (2,2,1), (3,2,2), (5,2,1), (2,3,2), (3,3,1), (4,2,2), (2,4,1), (3,2,3), (5,2,2), (4,2,3), (3,4,1) | 4 … 120 | jeweils n·N_d + p·N_{d+1} (bis 1140) | 0 |
| F_2, q = d + 1 | (2,2,1), (3,2,1) | 4, 6 | 28, 60 | 0 |
| F_3, q = d + 1 | (2,2,2), (3,2,2), (2,3,2) | 10, 21, 21 | 60, 175, 210 | 0 |
| F_5, q = d + 1 bzw. d + 2 | (2,2,4), (2,2,3) | 35, 20 | 182, 110 | 0 |
| F_2, F_3, F_3 mit q ≤ d | (2,2,2), (2,2,3), (2,2,4) | | | keine unisolvente Menge für P_{d+1} (vollständige Suche) |

Negativkontrolle: Wird eine Ausgabe C_r verdoppelt, so gibt es 7938 Abweichungen. Die Fälle mit q = d + 1 über F_2 und F_3 decken zugleich die Charakteristiken 2 und 3 ab.

## 2. Folgerung

**gerechnet.** Aus N_{d+1}/N_d = (d + np)/(d + 1) folgt

r/m = n + p·(d + np)/(d + 1) = n + p + p(np − 1)/(d + 1) → n + p.

Für p = 2 ist das Astras (3). Die Tabelle für n = 5 (d = 17: 8; d = 179: 7,1) stimmt. Das Auffüllen auf N_d in (4) ist eine Einschränkung und ändert den Rang nicht nach oben. Die Abschätzung N_d − m ≤ N_d − N_{d−1} = O(d^{2n−2}) = O(m^{1−1/(2n−1)}) stimmt.

Für ⟨4,2,m⟩ ist r/m = 6 + 14/(d + 1):

| d | m = N_d = C(d+7, 7) | r | r/m | < 70/11 ≈ 6,3636 | < 108/17 ≈ 6,3529 |
|---|---|---|---|---|---|
| 37 | 38 320 568 | 244 041 512 | 6,3684 | nein | nein |
| 38 | 45 379 620 | 288 567 840 | 6,3590 | ja | nein |
| 39 | 53 524 680 | 339 881 718 | 6,3500 | ja | ja |

Unter 70/11 also ab d = 38, unter 108/17 ab d = 39. Mit Auffüllen (m < N_d) liegt der Quotient unter 70/11 ab m = 45 346 375 (d = 38) und unter 108/17 ab m = 53 499 901 (d = 39). Über F_q braucht das q ≥ 39 bzw. q ≥ 40, also mindestens F_41. Über F_2 und F_3 liefert die Konstruktion für ⟨4,2,m⟩ nichts unter der naiven Schranke.

## 3. §§3–5: κ₀, rk L, minimale Zerlegungen

**hergeleitet (von Hand).**

- **(6)–(8).** Für Klasse I ist (A_r^T t B_r^T)_{kl} = δ_{lj} G_k(t)(π). Eine Matrix mit nur einer von null verschiedenen Spalte ist nur als Nullmatrix skalar. Mit der Unisolvenz von 𝒫 folgt G_0(t) = G_1(t) = 0. Für Klasse II ergibt die Produktregel −Σ_i ϰ_{ik} ∂_{bl}t_i(ϰ) = δ_{kl} t_b(ϰ) − ∂_{bl}G_k(t)(ϰ). Unter (6) ist das t_b(ϰ)·I₂, also automatisch skalar. Damit ist (8) richtig. Die Kopplung von t an die Eingaben ist überall die Koordinatenpaarung der Monombasis, genau wie in Fables Definition von K_const.
- **(9).** Die untere Schranke ist die Dimension des Zielraums. Für die obere wird die Einschränkung auf (t_1, t_2) betrachtet: Aus X_{10}t_1 + X_{20}t_2 = X_{11}t_1 + X_{21}t_2 = 0 folgt nach Cramer Δ_{12}·t_1 = Δ_{12}·t_2 = 0. Da P ein Integritätsbereich ist, ist die Einschränkung injektiv. Die Arithmetik in (9) stimmt.
- **(10).** Der spurlose Schnitt ist σ_r(x)(t) = xᵀ(A_r^T t B_r^T)y mit y = (−x₁, x₀). Die Rechnungen für die Klassen I und II stimmen. Der Schlüssel ist ∂_{b,y}L_i = δ_{bi}·(x₀y₀ + x₁y₁) = 0. Damit ist S_x^⊥ = {t : Σ L_i t_i = 0}. Weil die L_i linear unabhängig sind, gilt dim S_x = N_{d+1} − C(d+n, n−1). Das gilt für jedes x ≠ 0. Die Gleichsetzung mit Yangs rk L braucht einen Basispunkt mit invertierbarem D(e₀,₀). In der Familie gibt es ihn bei generischem x, weil alle A_r ≠ 0 sind (unisolvente Punkte sind ≠ 0, weil der Nullpunkt eine Nullzeile liefert).
- **§5.1, Vier-Punkte-Argument.** Das Argument ist richtig, und es ist elementarer als Fables Bündelrechnung.
  - Die Auswertung von 𝒯 an drei Punkten ist injektiv, denn eine binäre quadratische Form mit drei verschiedenen Nullstellen verschwindet.
  - Die Interpolationskoeffizienten c_i sind ≠ 0, weil x₄ von x₁, x₂, x₃ verschieden ist. Deshalb ist im ψ = S₁ + S₂ + S₃.
  - S₁ + S₂ + S₃ = Y gilt, weil die Koeffizienten jedes σ_r Linearkombinationen der drei Werte sind.
  - **Kleine Reparatur:** Astra schreibt ψ(T) = S₄. Gezeigt und gebraucht ist nur ψ(T) ⊆ S₄. Für dim T ≤ dim ker ψ + dim ψ(T) reicht das.
  - Mit dim S_i = m + s und dim Y = nm − κ₀ folgen (11) und (12). Y^⊥ = K_const habe ich nachgeprüft: ⟨t, A_r 𝔰 B_r⟩ = ⟨A_r^T t B_r^T, 𝔰⟩ in der Spurpaarung, und das orthogonale Komplement der spurlosen Matrizen sind die Skalare, in jeder Charakteristik.
  - Gebraucht werden Minimalität (dim 𝒯 = r − nm) und Fables (U) bei generischem Basispunkt.
- **§5.2.** Die Rechnung ist κ₀ ≥ (n−2)m + δ − 4δ/c_n = (n−2)m − ((7n−4)/(n−4))·δ, also (14). Mit 0 ≤ δ = O(m^{1−1/(2n−1)}) aus §2 und Yangs unterer Schranke folgt (15). Eingang ist Yangs δ ≥ c_n·s am **generischen** Basispunkt. Fable hatte dafür in §0 die Annahme „Basispunkt generisch wählbar“ offen gelassen. Astras §6.4 erledigt sie: Lemma 10 und (2) brauchen nur ein invertierbares D(e₀,₀), und bei generischem x und v₀ ist das erfüllt, sobald kein A_r null ist. Diese Schlussweise stützt sich auf die Wiedergabe von Lemma 10 in der Gemini-Nachlese, nicht auf das PDF.

**gerechnet** (Anhang B, F_32003, p = 2). Spalten: κ₀ aus der Definition von K_const über alle Terme; Gleichheit mit dem Syzygienkern (8) als Räume; (9); dim S_x bei zufälligem x und bei x = (1,0); die Formel aus (10).

| (n, d) | m | κ₀ | K_const = Kern (8) | (9) erfüllt | dim S_x zufällig / (1,0) / Formel |
|---|---|---|---|---|---|
| (3,1) | 6 | 0 | ja | ja | 15 / 15 / 15 |
| (3,2) | 21 | 1 | ja | ja | 46 / 46 / 46 |
| (4,2) | 36 | 4 | ja | ja | 100 / 100 / 100 |
| (5,1) | 10 | 0 | ja | ja | 40 / 40 / 40 |
| (5,2) | 55 | 10 | ja | ja | 185 / 185 / 185 |
| (3,3) | 56 | 6 | ja | ja | 111 / 111 / 111 |
| (4,3) | 120 | 30 | ja | ja | 295 / 295 / 295 |

Bei so kleinem d ist (9) unten leer, und κ₀ ist noch weit von (n−2)m entfernt. Die Asymptotik selbst ist reine Dimensionsrechnung und hängt nicht an diesen Zahlen.

## 4. §6: größere Steigung über festem F_q

**hergeleitet (von Hand).**

- **(16).** Für v ∈ F_q^n \ {0} mit vᵀA_r ≠ 0 ist {x : vᵀA_r x = 0} eine Gerade in K². Es gibt nur endlich viele Paare (v, r), also lässt sich x im unendlichen K außerhalb dieser Geraden wählen. Hier wird gebraucht, dass v nur über die **endliche** Menge F_q^n läuft und die A_r über F_q definiert sind.
- **Injektivität in 6.1.** Aus (vᵀA_r x)·β_r(B) = 0 für alle r folgt mit (16) (vᵀA_r e_k)·β_r(B) = 0. Mit A = v e_kᵀ gibt Brent (v e_kᵀ)B = 0, also verschwindet jede Zeile von B. Das ist richtig.
- **6.2.**
  - M_{v₀}(x) ist invertierbar für generisches v₀ ∈ K^n, weil A_r x ≠ 0 für jedes r gilt. Das folgt aus (16), denn ein A_r ≠ 0 über F_q hat ein v ∈ F_q^n mit vᵀA_r ≠ 0.
  - dim U = m folgt aus der Injektivität.
  - Der Schritt dim(J + M_v U) ≥ m + |Z_v| stimmt: J ∩ M_v U liegt in den Vektoren von J, die auf Z_v ⊆ I verschwinden, und die bilden einen Raum der Dimension m − |Z_v|.
  - Beide Räume liegen im Bild Σ_v M_v(x)U. Das ist Yangs J + im l am Basispunkt (x, v₀) und hat die Dimension m + rk L. Daher gilt (17), und zwar bei **demselben** Basispunkt, an dem (19) angewandt wird.
- **6.3.** Jedes A_r^T hat Rang ≤ 2, also einen Kern der Dimension ≥ n − 2 in F_q^n. Das liefert q^{n−2} − 1 Vektoren v ≠ 0 je Term. Die Mittelung über q^n − 1 Vektoren ist richtig.
- **6.4/6.5.** Die Nachrechnung von Lemma 10 stimmt mit der Gemini-Wiedergabe überein. (19) und 2·rk H ≥ (n−2)·s sind übernommen. Für n = 5 ist c₅ = 1/8, und die Zusätze 7/248, 13/968 und 31/6248 habe ich nachgerechnet.
- **Körpererweiterung.** Der Auftrag nennt sie als Prüfpunkt. Sie ist unbedenklich:
  - Eine Zerlegung über F_q mit r Termen ist auch eine über K. Eine untere Schranke für r über K gilt also für die Zerlegung über F_q.
  - Yangs (2) braucht laut Wiedergabe nur ein unendliches K und ein invertierbares D(e₀,₀), keine Minimalität.
  - Die Rationalität der A_r über F_q geht nur in (16) und in 6.3 ein.
  - Verträglich mit §1: Die Konstruktion braucht über F_q die Bedingung q ≥ d + 1 und hat dann r/m ≥ n + 2 + (4n−2)/q. Das liegt über der Schranke aus §6.

**offen.** §6 habe ich nicht numerisch nachgerechnet, weil im Container keine Arithmetik für Körpererweiterungen bereitstand. Das Urteil beruht auf der Prüfung von Hand und auf den übernommenen Yang-Eingängen. Den Literaturstatus der Schranke (20) habe ich nicht geprüft. Für die obere Seite ist dafür die Literaturwache beauftragt.

## 5. §7: Dots Identität (22)

**hergeleitet.** Volles Brent, kontrahiert mit t ∈ K₀, ergibt Σ_{**alle** r} t(C_r)·α_r ⊗ β_r = t ⊗ tr. Dot schränkt die Summe auf Terme ein, die über λ_r **aktiv** sind, also über die Eingabeseite (A_r^T t B_r^T = λ_r(t)·I₂). Die Koeffizienten der Summe sind aber t(C_r), also die Ausgabeseite. Aus λ_r|_{K₀} ≡ 0 folgt nicht t(C_r) = 0. Astras Einwand ist richtig.

**gerechnet** (Anhang B). Ich habe Astras Test (n = 3, d = 3) und dieselbe Probe bei n = 4, d = 3 in der expliziten Zerlegung nachgerechnet, über F_32003:

| n | m | Terme | t ∈ K_const | κ₀ | t(AB) | Summe über alle Terme | Summe über λ-aktive | λ-aktiv | ausgabeaktiv | a | b |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 56 | 420 | ja | 6 | −1 | −1 | 0 | 168 (nur Klasse II) | 420 | 3 | 16 |
| 4 | 120 | 1140 | ja | 30 | −1 | −1 | 0 | 480 (nur Klasse II) | 1140 | 4 | 40 |

Astras Handrechnung ⟨t₁, f₀⟩ = 1 − 2 = −1 stimmt. In Charakteristik 2 ist der Wert 1 ≠ 0, also gilt der Test dort auch.

**Was das für Dots Bericht bedeutet.**

- **Tabellenzeile 1** (h ≥ κ₀ + max(a, b) für die λ-aktiven Terme): Der Beweis fällt. **Reparatur:** Ersetzt man „aktiv“ durch „ausgabeaktiv“ (t(C_r) ≢ 0 auf K₀), ist die eingeschränkte Identität richtig. Dots übrige Schritte gehen dann unverändert durch:
  - Der rohe β-Spann enthält U* ⊗ Y₀*.
  - Bei generischem spurlosem x ist a_r(x) ≠ 0 für jeden Term mit A_r ≠ 0. Den Linksrang zwei braucht man dafür nicht.
  - Der Kern der Auswertung enthält K₀ ⊗ tr.
  - Ein von Rang-eins-Tensoren erzeugter Raum hat mindestens die Dimension jedes seiner Träger.

  Es folgt h_aus ≥ κ₀ + max(a, b). In beiden Proben gilt das (420 ≥ 22, 1140 ≥ 70). Für die λ-aktiven Terme bleibt h ≥ κ₀ auf anderem Weg richtig, über Fables Injektivität von λ auf K₀. Mit max(a, b) zusätzlich ist es unbewiesen. In den Proben gilt es trotzdem (168 ≥ 22, 480 ≥ 70).
- **Tabellenzeile 2:** κ₀ ≤ (a−1)(b−1) benutzt (22) nicht und bleibt bestehen. Der Zusatz h ≥ κ₀ + 1 + ⌈κ₀/(n−1)⌉ gilt dann für h_aus.
- **Tabellenzeile 3 und §2** (die Projektion auf K₀*, die M3d/(MM)-Projektion): Diese Teile benutzen (22) nicht. Sie benutzen nur σ_r(x)(t) = λ_r(t)·xᵀy für t ∈ K₀, und das ist richtig. Dort ändert sich nichts.

**Spätere Berichte.**

- Auf `main` (`f9a5ec10`) steht (22) nur in `erkundung/moonshots/chatgpt-kappa0.md` und als Zitat bei Astra. Gesucht habe ich nach `t\otimes\operatorname{tr}`, „aktive Terme“, `λ_r`/`K_0` in den Moonshot-, Story- und n2n-Berichten.
- Die Formel h ≥ κ₀ + max(a, b) wird nur zitiert, nicht weiterverwendet: in `erkundung/stand.yml` (Eintrag `dot-kappa0`, Feld `hinweis`), in `LOG.md` und in der Lesenotiz `erkundung/format-npm/begleitchat-lesenotiz-stapleton-buendelung-potential.md`, Zeile 730. Die Lesenotiz zitiert nur die Projektionsaussage, die unberührt bleibt.
- „Aktive Terme“ heißt in `erkundung/chatgpt-kompression.md` (§3.3) und in `erkundung/char2-allgemein/chatgpt-a9-substitutionspivot.md` etwas anderes: Terme, die bei Einschränkung der Eingabe bzw. unter dem Ausgabetest nicht verschwinden. Dort ist es zulässig, die Summe einzuschränken. Der Fehler betrifft diese Berichte nicht.
- Die Kette M3d–M3h bei ⟨3,3,15⟩ arbeitet mit festen Koeffizientenkernen in Quotienten, nicht mit (22). Ich habe sie nur auf diese Formel hin durchsucht, nicht gegengelesen.

## 6. Nicht geprüft

- Das Yang-PDF selbst: (2), Lemma 10 und Lemma 11 sind aus der Gemini-Nachlese übernommen.
- Die Literatur zur Konstruktion. Astra selbst beansprucht keine Priorität.
- Die numerische Prüfung von §6.
- Allgemeines p in §§3–5. Astra formuliert diese Abschnitte nur für p = 2.

---

## Anhang A: `pruefe.py` (Konstruktion und Brent-Prüfung)

```python
"""Independent check of the product-rule construction (Astra report, sections 1-4, 7).

Builds the decomposition of <n,p,N_d> over a prime field F_P explicitly,
checks the Brent equations entrywise, and for p = 2 computes K_const,
the trace-free span dimension dim S_x, and the section-7 test.
"""
import itertools, math, random, sys
import numpy as np


def rank_mod(M, P):
    M = np.array(M, dtype=np.int64) % P
    rows, cols = M.shape
    r = 0
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c]:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), P - 2, P)
        M[r] = (M[r] * inv) % P
        nz = np.nonzero(M[:, c])[0]
        for i in nz:
            if i != r:
                M[i] = (M[i] - M[i, c] * M[r]) % P
        r += 1
        if r == rows:
            break
    return r


def nullspace_mod(M, P):
    """Basis of {x : M x = 0} over F_P, as rows."""
    M = np.array(M, dtype=np.int64) % P
    rows, cols = M.shape
    r = 0
    pivcols = []
    for c in range(cols):
        piv = None
        for i in range(r, rows):
            if M[i, c]:
                piv = i
                break
        if piv is None:
            continue
        M[[r, piv]] = M[[piv, r]]
        inv = pow(int(M[r, c]), P - 2, P)
        M[r] = (M[r] * inv) % P
        for i in np.nonzero(M[:, c])[0]:
            if i != r:
                M[i] = (M[i] - M[i, c] * M[r]) % P
        pivcols.append(c)
        r += 1
        if r == rows:
            break
    free = [c for c in range(cols) if c not in set(pivcols)]
    basis = []
    for f in free:
        v = np.zeros(cols, dtype=np.int64)
        v[f] = 1
        for i, pc in enumerate(pivcols):
            v[pc] = (-M[i, f]) % P
        basis.append(v)
    return np.array(basis, dtype=np.int64).reshape(len(basis), cols)


def inv_mod(M, P):
    n = M.shape[0]
    A = np.concatenate([np.array(M, dtype=np.int64) % P, np.eye(n, dtype=np.int64)], axis=1)
    for c in range(n):
        piv = next((i for i in range(c, n) if A[i, c]), None)
        if piv is None:
            raise ValueError("singular")
        A[[c, piv]] = A[[piv, c]]
        A[c] = (A[c] * pow(int(A[c, c]), P - 2, P)) % P
        for i in np.nonzero(A[:, c])[0]:
            if i != c:
                A[i] = (A[i] - A[i, c] * A[c]) % P
    return A[:, n:]


def monomials(nv, d):
    """Exponent tuples of degree d in nv variables."""
    out = []
    for c in itertools.combinations_with_replacement(range(nv), d):
        e = [0] * nv
        for v in c:
            e[v] += 1
        out.append(tuple(e))
    return out


def evalmat(points, mons, P):
    """E[j, mu] = mu(point_j)."""
    E = np.ones((len(points), len(mons)), dtype=np.int64)
    for j, pt in enumerate(points):
        for k, e in enumerate(mons):
            v = 1
            for x, a in zip(pt, e):
                if a:
                    v = v * pow(int(x), a, P) % P
            E[j, k] = v
    return E


def deriv_matrix(src, dst, var, P):
    """Matrix of d/dX_var : span(src) -> span(dst) (dst has degree one less)."""
    idx = {e: i for i, e in enumerate(dst)}
    D = np.zeros((len(dst), len(src)), dtype=np.int64)
    for j, e in enumerate(src):
        if e[var]:
            f = list(e)
            f[var] -= 1
            D[idx[tuple(f)], j] = e[var] % P
    return D


def unisolvent(nv, mons, P, rng, field_points=None):
    """Return N points whose evaluation matrix on mons is invertible."""
    N = len(mons)
    if field_points is None:
        for _ in range(50):
            pts = [tuple(rng.randrange(P) for _ in range(nv)) for _ in range(N)]
            E = evalmat(pts, mons, P)
            if rank_mod(E, P) == N:
                return pts, E
        raise RuntimeError("no unisolvent set found")
    # finite field: greedy over all points of F_P^nv
    chosen, rows = [], []
    for pt in field_points:
        row = evalmat([pt], mons, P)[0]
        if rank_mod(np.array(rows + [row]), P) == len(rows) + 1:
            rows.append(row)
            chosen.append(pt)
            if len(chosen) == N:
                return chosen, np.array(rows)
    return None, None


def build(n, p, d, P, seed=1, exhaustive=False):
    rng = random.Random(seed)
    nv = n * p
    var = lambda i, k: i * p + k  # X_{ik}
    Md, Md1, Mdm1 = monomials(nv, d), monomials(nv, d + 1), monomials(nv, d - 1)
    m = len(Md)
    fp = list(itertools.product(range(P), repeat=nv)) if exhaustive else None
    Pp, E1 = unisolvent(nv, Md1, P, rng, fp)
    if Pp is None:
        return None
    Qq, E0 = unisolvent(nv, Md, P, rng, fp)
    if Qq is None:
        return None
    L1 = inv_mod(E1, P)  # columns: Lagrange basis l_p in monomial coords of P_{d+1}
    L0 = inv_mod(E0, P)  # columns: u_q in P_d
    # derivative maps P_{d+1} -> P_d
    Dd1 = {(i, k): deriv_matrix(Md1, Md, var(i, k), P) for i in range(n) for k in range(p)}
    Dd = {(i, k): deriv_matrix(Md, Mdm1, var(i, k), P) for i in range(n) for k in range(p)}
    Em1 = None
    terms = []  # (A n x p, B p x m, C n x m)
    # class I
    for j, pt in enumerate(Pp):
        A = np.array([[pt[var(i, k)] for k in range(p)] for i in range(n)], dtype=np.int64)
        ev = E1[j]  # unused: B acts on P_d, need mu(pt) for mu in Md
        evd = evalmat([pt], Md, P)[0]
        lp = L1[:, j]
        for k in range(p):
            B = np.zeros((p, m), dtype=np.int64)
            B[k] = evd
            C = np.array([Dd1[(i, k)] @ lp % P for i in range(n)], dtype=np.int64)
            terms.append((A, B, C, ("I", j, k)))
    # class II
    Edm1 = None
    for j, qt in enumerate(Qq):
        A = np.array([[qt[var(i, k)] for k in range(p)] for i in range(n)], dtype=np.int64)
        evm1 = evalmat([qt], Mdm1, P)[0] if d >= 1 else None
        uq = L0[:, j]
        for b in range(n):
            B = np.zeros((p, m), dtype=np.int64)
            for l in range(p):
                # -(d_{bl} mu)(q) for each mu in P_d
                B[l] = (-(evm1 @ Dd[(b, l)])) % P
            C = np.zeros((n, m), dtype=np.int64)
            C[b] = uq
            terms.append((A, B, C, ("II", j, b)))
    return dict(n=n, p=p, d=d, m=m, P=P, terms=terms, Md=Md, Md1=Md1, var=var)


def brent_defects(S):
    n, p, m, P = S["n"], S["p"], S["m"], S["P"]
    Aa = np.array([t[0].reshape(-1) for t in S["terms"]])
    Bb = np.array([t[1].reshape(-1) for t in S["terms"]])
    Cc = np.array([t[2].reshape(-1) for t in S["terms"]])
    T = np.einsum("ra,rb,rc->abc", Aa, Bb, Cc) % P
    M = np.zeros((n * p, p * m, n * m), dtype=np.int64)
    for i in range(n):
        for k in range(p):
            for mu in range(m):
                M[i * p + k, k * m + mu, i * m + mu] = 1
    return int(np.count_nonzero((T - M) % P))


if __name__ == "__main__":
    P = 32003
    for (n, p, d) in [(2, 2, 1), (3, 2, 2), (5, 2, 1), (2, 3, 2), (3, 3, 1), (4, 2, 2), (2, 4, 1), (3, 2, 3)]:
        S = build(n, p, d, P)
        r = len(S["terms"])
        Nd1 = math.comb(d + n * p, n * p - 1)
        print(f"F_{P} n={n} p={p} d={d} m={S['m']} r={r} formula={n*S['m']+p*Nd1} brent_defects={brent_defects(S)}")
```

Endliche Körper und Negativkontrolle (`ff.py`, im selben Verzeichnis):

```python
import sys, math
sys.path.insert(0, '.')
from pruefe import *
# negative control: perturb one term
S = build(3, 2, 2, 32003)
A, B, C, tag = S["terms"][5]
S["terms"][5] = (A, B, (C * 2) % 32003, tag)
print("negative control defects:", brent_defects(S))
# larger infinite-field-like cases
for (n,p,d) in [(5,2,2),(4,2,3),(3,4,1)]:
    S = build(n,p,d,32003)
    print(f"F_32003 n={n} p={p} d={d} m={S['m']} r={len(S['terms'])} defects={brent_defects(S)}")
# finite fields: q = d+1 (exhaustive search for unisolvent sets) and q = d (must fail for e=d+1=q+1)
for (n,p,d,q) in [(2,2,1,2),(3,2,1,2),(2,2,2,3),(3,2,2,3),(2,2,4,5),(2,3,2,3),(2,2,3,5),(2,2,2,2),(2,2,3,3),(2,2,4,3)]:
    S = build(n,p,d,q,exhaustive=True)
    if S is None:
        print(f"F_{q} n={n} p={p} d={d}: no unisolvent set for P_{d+1}")
    else:
        print(f"F_{q} n={n} p={p} d={d} m={S['m']} r={len(S['terms'])} defects={brent_defects(S)}")
```

## Anhang B: `checks.py` (K_const, dim S_x, §7, Dots Zählung)

```python
# Checks run on top of pruefe.py (same directory). Output quoted in the report.
import sys, math, random
sys.path.insert(0, '.')
from pruefe import *
P = 32003

def kconst(S):
    rows = []
    for (A, B, C, tag) in S["terms"]:
        e = lambda k, l: np.outer(A[:, k], B[l]).reshape(-1) % P
        rows += [e(0, 1), e(1, 0), (e(0, 0) - e(1, 1)) % P]
    return nullspace_mod(np.array(rows), P)

def syz_matrix(S):
    n, m, Md, Md1, var = S["n"], S["m"], S["Md"], S["Md1"], S["var"]
    idx = {e: i for i, e in enumerate(Md1)}
    M = np.zeros((2 * len(Md1), n * m), dtype=np.int64)
    for k in range(2):
        for i in range(n):
            for mu, e in enumerate(Md):
                f = list(e); f[var(i, k)] += 1
                M[k * len(Md1) + idx[tuple(f)], i * m + mu] = 1
    return M

def Sx_dim(S, x):
    y = np.array([-x[1], x[0]]) % P
    return rank_mod(np.array([np.kron(A @ x % P, B.T @ y % P) % P for (A, B, C, t) in S["terms"]]), P)

# (a) K_const = syzygy kernel, bounds (9), dim S_x = N_{d+1} - C(d+n, n-1)
for (n, d) in [(3, 1), (3, 2), (4, 2), (5, 1), (5, 2), (3, 3), (4, 3)]:
    S = build(n, 2, d, P, seed=7); m = S["m"]
    K = kconst(S); kap = K.shape[0]; Z = syz_matrix(S)
    same = rank_mod(np.vstack([K, nullspace_mod(Z, P)]), P) == kap == n * m - rank_mod(Z, P)
    lo, hi = n * m - 2 * math.comb(d + 2 * n, 2 * n - 1), (n - 2) * m
    form = math.comb(d + 2 * n, 2 * n - 1) - math.comb(d + n, n - 1)
    print(n, d, m, kap, same, lo <= kap <= hi,
          Sx_dim(S, np.array([random.randrange(P), random.randrange(P)])), Sx_dim(S, np.array([1, 0])), form)

# (b) section 7 test and Dot's count, n = 3, 4, d = 3
def P_(dct, mons):
    v = np.zeros(len(mons), dtype=np.int64); ix = {e: i for i, e in enumerate(mons)}
    for e, c in dct.items(): v[ix[e]] = (v[ix[e]] + c) % P
    return v
def mul(a, b):
    o = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            e = tuple(x + y for x, y in zip(ea, eb)); o[e] = (o.get(e, 0) + ca * cb) % P
    return {e: c for e, c in o.items() if c}
def add(*ps):
    o = {}
    for p_ in ps:
        for e, c in p_.items(): o[e] = (o.get(e, 0) + c) % P
    return {e: c for e, c in o.items() if c}
neg = lambda a: {e: (-c) % P for e, c in a.items()}
for n in [3, 4]:
    S = build(n, 2, 3, P, seed=11); m, var, Md = S["m"], S["var"], S["Md"]
    X = lambda i, k: {tuple(1 if v == var(i - 1, k) else 0 for v in range(2 * n)): 1}
    Det = lambda i, j: add(mul(X(i, 0), X(j, 1)), neg(mul(X(i, 1), X(j, 0))))
    t = np.concatenate([P_(p_, Md) for p_ in [mul(X(2, 0), Det(2, 3)), mul(X(2, 0), neg(Det(1, 3))), mul(X(2, 0), Det(1, 2))] + [{}] * (n - 3)])
    K = kconst(S); kap = K.shape[0]; Ks = [k.reshape(n, m) for k in K]
    L0, L1 = add(X(2, 0), X(3, 0)), add(X(2, 1), X(3, 1))
    B = np.vstack([P_(mul(mul(L0, L0), L1), Md), P_(neg(mul(L0, mul(L1, L1))), Md)])
    A = np.zeros((n, 2), dtype=np.int64); A[0, 0] = 1
    lam = [r for r, (Ar, Br, Cr, _) in enumerate(S["terms"]) if any(int((Ar[:, 0] @ k @ Br[0]) % P) for k in Ks)]
    out = [r for r, (Ar, Br, Cr, _) in enumerate(S["terms"]) if any(int((k.reshape(-1) @ Cr.reshape(-1)) % P) for k in K)]
    term = lambda r: int((t @ S["terms"][r][2].reshape(-1)) % P) * int((S["terms"][r][0] * A).sum() % P) % P * int((S["terms"][r][1] * B).sum() % P) % P
    a_, b_ = rank_mod(np.hstack(Ks), P), rank_mod(np.vstack(Ks), P)
    span_out = rank_mod(np.array([np.kron(S["terms"][r][0].reshape(-1), S["terms"][r][1].reshape(-1)) % P for r in out]), P)
    print(n, rank_mod(np.vstack([K, t]), P) == kap, kap, int(t @ (A @ B % P).reshape(-1) % P),
          sum(term(r) for r in range(len(S["terms"]))) % P, sum(term(r) for r in lam) % P,
          len(lam), len(out), span_out, a_, b_)
```

Ausgabe von `checks.py` (Spalten wie in den Tabellen oben; 32002 = −1 in F_32003):

```
3 1 6 0 True True 15 15 15
3 2 21 1 True True 46 46 46
4 2 36 4 True True 100 100 100
5 1 10 0 True True 40 40 40
5 2 55 10 True True 185 185 185
3 3 56 6 True True 111 111 111
4 3 120 30 True True 295 295 295
3 True 6 32002 32002 0 168 420 420 3 16
4 True 30 32002 32002 0 480 1140 1140 4 40
```
