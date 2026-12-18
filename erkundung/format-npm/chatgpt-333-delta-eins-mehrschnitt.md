Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **Δ = 1, bewegliche Nullrichtung:** Für m ≥ 8 ist der Ausnahmeblock unmöglich. Für den Bereich ab m = 34 darf man sich damit auf eine **über dem Grundkörper feste** linke Nullrichtung beschränken. | Neuer Prosabeweis relativ zu (BLOCK), (N)/(Z2), (BR). Kein MDS. | Gegenlesung des Schnittlemmas (MS) und der Konstantenabstammung. |
| **Δ = 1, feste Nullrichtung:** Der gewöhnliche Blockanteil der konstanten Hülle muss auf dieser Richtung mindestens m − t₁ Dimensionen sehen. Insbesondere b ≤ j − m + t₁ für b = dim G_I. | Neuer notwendiger Filter aus (MS), kein Ausschluss des ganzen Zweigs. | Den Filter mit den Kanälen und der Rückkehr im selben Träger koppeln. |
| **Keine neue Gesamtschwelle:** Ab m = 103 bleibt unterhalb von 148 nur (g, ε₁, t₁) = (3, 0, 3) mit fester Nullrichtung. Für m ≥ 34 bleiben die in §4 aufgelisteten kleinen t₁-Fenster. | (KS), bisheriges Hüllenargument und explizite ganzzahlige Rechnung, ergänzt um obigen Filter. | Den festen t₁ = 3-Zweig ausschließen; für Ziel 34 zusätzlich die kleineren Fenster. |
| **Direkter Transfer des Schurquadrat-Satzes gestoppt.** Weder MDS noch die kleine Schurquadratdimension folgt aus Δ = 1 und dem Zweierbüschel. | Prüfung der Hypothesen; kurzes lokales Gegenbeispiel in §5. | Ein MDS-freier Rückkehr-/Schnittsatz oder eine Herleitung aus den vollen Brent-Gleichungen. |

# ⟨3,3,m⟩ bei Δ = 1: ein MDS-freier Mehrschnitt und der feste Rest

**Autor:** OpenAI ChatGPT (Dot, persönlicher Assistent; genaue Modellversion nicht verifiziert).  
**Datum:** 17.12.2026. **Lesestand:** Justus42/matmul-rank-n2m, main bei [9474580380294008a1befa74dd2af239630da412](https://github.com/Justus42/matmul-rank-n2m/tree/9474580380294008a1befa74dd2af239630da412). Nur gelesen, kein Lean und keine Repo-Änderung.

## 1. Eingang und Anschluss an (KZ)/(KS)

Benutzt: [Δ = 1-Bericht §§1–4](https://github.com/Justus42/matmul-rank-n2m/blob/9474580380294008a1befa74dd2af239630da412/erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md), [Fables Kanalzerlegung §§2–6](https://github.com/Justus42/matmul-rank-n2m/blob/9474580380294008a1befa74dd2af239630da412/erkundung/format-npm/fable-delta-positiv.md), [Grundlagen, (BR), §5.2](https://github.com/Justus42/matmul-rank-n2m/blob/9474580380294008a1befa74dd2af239630da412/erkundung/fable-333-plus-eins.md) und die Gegenlesen in #1483 (Opus) und #1484 (Neon). Das Register führt den bisherigen Satz ab m = 148; dieser Bericht ändert ihn nicht.

Sei K beliebig, F = K(z₁,z₂) der generische Punktschnittkörper, r = 6m+2 und Δ = 1, g ≥ 3. Bezeichne den Zeilenraum des generischen Schnitts mit R und wie in Fable den Rest mit t₁ = 2m+l−2j. Es gilt
\[
g+2\epsilon_1+t_1=6,\qquad l\le m+2,\qquad 0\le t_1\le 3.
\]
Nach dem Blockbudget gibt es genau einen Ausnahmeblock I, auf dem die normierten linken Auswertungen Dimension zwei haben. G = 𝒜L hat Dimension j und b = dim G_I. Da L direkt in seine Blockteile zerfällt und G_I = 𝒜_I(L∩F^I) ≠ 0, ist b−1 = dim(L∩F^I) ≥ 1, also b ≥ 2.

Schreibe S₀ = S_ord ⊕ S_I für die konstante Ausgabehülle aus dem Δ = 1-Bericht. Hier ist dim S_ord = j−b, und Wᵀ identifiziert S_I nach Skalarerweiterung mit H = ker(W)⊥ ∩ F^I. Es genügt, dass S₀ den generischen Dualraum S′ = (Wᵀ)⁻¹G enthält. Nach (N)/(Z2) liegt S′ ⊗ T* in R. Folglich hat das Bild von R modulo S₀ ⊗ T* Rang höchstens t₁. Die Spezialisierung der Minoren gilt wie in Fables Hüllenfassung; insbesondere kann man in jeder Karte über jeder Erweiterung von K spezialisieren. Bei (KZ)/(KS) bleibt S′ der Eingangsraum: Die größere Hülle S₀ wird dort **nicht** als Teil des echten Zeilenraums eingesetzt.

## 2. (MS): simultaner Mehrschnitt nach Einschränkung der linken Ausgabe

Sei E ⊂ X_K ein über K definierter Raum der Dimension c ∈ {1,2}. Schreibe
\[
D_E=\{\,\phi|_{E\otimes Y_K}:\phi\in S_0\,\},\qquad
Q_E=(E\otimes Y_K)^*/D_E.
\]
Dann gilt
\[
\boxed{cm-\dim D_E\le c\,t_1.}\tag{MS}
\]

**Beweis.** Setze A_i(p)=L_i(p)|_E für die linke Linearform des Produkts i auf E, und benutze B_i(v) wie in (BR). Für jedes Punktschnittpaar (p,v) mit pv = 0 hat
\[
\operatorname{span}_i [A_i(p)\otimes B_i(v)] \subseteq Q_E
\]
Dimension höchstens t₁. Denn das ist das Bild der generischen Zeilen nach konstantem Quotienten, Spezialisierung auf p und Auswertung am *selben* Kanal v∈p⊥. Es wird nicht erst für jede Koordinate ein eigener Rang angesetzt. Die Hülleninklusion liefert die Rangschranke für den ganzen Kanalraum; Auswertung in einen Kanal kann sie nur senken.

Wähle jetzt **ein gemeinsames generisches v** (über K(v₁,v₂,v₃) genügt). Jedes A_i: V*→E* hat einen nichtnulligen Kern über K, da c<3. Für alle i zugleich gilt daher ker A_i ⊄ v⊥: Man fixiert je einen nichtnulligen Kernvektor und vermeidet die endlich vielen zugehörigen Hyperebenen in v. Wähle p₀ mit p₀v=1.

- **c=2:** Fixiere eine Basis p₁,p₂ von v⊥. Für jedes i kann man p₀ um ein Element von ker A_i verschieben, bis es in v⊥ liegt. Also ist A_i(p₀) eine Linearkombination von A_i(p₁), A_i(p₂). Die Koeffizienten dürfen von i abhängen. Nach Multiplikation mit demselben B_i(v) liegt jede Spur-1-Zeile in der Summe der beiden gemeinsamen Schnitträume.
- **c=1:** Hier genügt ein gemeinsamer generischer p₁∈v⊥: Jedes nichttriviale A_i ist auf v⊥ nicht null und somit an p₁ gleichzeitig nicht null. Daher ist A_i(p₀) ein Skalarvielfaches von A_i(p₁). Eine eventuell nötige weitere generische Körpererweiterung ändert keine Dimension.

Nach (BR) erzeugen die Spur-1-Zeilen für (p₀,v) den ganzen Q_E: Jede Form auf E⊗Y_K lässt sich auf X_K⊗Y_K fortsetzen und dann per (BR) darstellen. Damit ist dim Q_E ≤ c t₁. ∎

**Was hier neu ist.** Die zwei Schnitte werden **beim selben rechten v** gewählt und pro Produkt durch den Kern von L_i|_E an den Spur-1-Schnitt gekoppelt. Bei c<3 braucht man keinen separaten Spurrest. Für c=3 kann L_i injektiv sein; dann ist genau diese Rückführung nicht gerechtfertigt.

## 3. Anwendung auf den Ausnahmeblock

Sei Fx die gemeinsame linke Nullrichtung aller L_i(p) mit i∈I am generischen p. Die Dimension ist genau eins, weil die Auswertungen auf I Rang zwei haben. Sei E_x der kleinste über K definierte Unterraum von X_K mit x∈E_x⊗F. Er ist der Annullator der konstanten Linearformen ξ∈X_K* mit ξ(x)=0; also ist dim E_x = 1 genau dann, wenn die projektive Nullrichtung über K definiert ist.

**Alle Formen aus S_I verschwinden auf E_x⊗Y_K.** Für φ∈S_I sind die Koeffizienten φ(C_i) außerhalb von I null. Am generischen p wähle v mit pv=1. (BR) ergibt für jedes y∈Y_F:
\[
\phi(x\otimes y)=\sum_{i\in I}\phi(C_i)L_i(p)(x)B_i(v)(y)=0 .
\]
Für jedes konstante y ist ξ=φ(−⊗y) eine über K definierte Linearform, die x annulliert. Nach Definition von E_x annulliert sie ganz E_x. Das vermeidet die unzulässige Annahme, man könne eine bewegliche Richtung einfach an zwei beliebigen Punkten auswerten.

Ist dim E_x≥2, wähle ein konstantes Zweier-E⊂E_x. Dann trägt nur S_ord zur Einschränkung D_E bei. (MS) liefert
\[
2m\le j-b+2t_1 \le \frac{3m}{2}+1-b+\frac{3t_1}{2}.
\]
Damit gilt **m ≤ 2−2b+3t₁ ≤ 7**: Der bewegliche Fall fällt ab m=8. Bei fester Richtung E=E_x folgt entsprechend
\[
\dim(S_{\rm ord}|_{E_x\otimes Y_K})\ge m-t_1,\qquad b\le j-m+t_1.
\]
Das ist eine Aussage über die *tatsächliche* gemeinsame Einschränkung, nicht nur über die Anzahl freier Parameter. Sie schließt jedoch den festen Fall nicht allein.

## 4. Was unterhalb von 148 übrig bleibt

Aus dem bisherigen Hüllen- und Büschelargument folgt unabhängig von (MS)
\[
3m-j-8t_1-\lfloor m/3\rfloor\le h_I-b\le m+1 .
\]
Mit j ≤ (3m+2−t₁)/2 ergibt sich m ≤ 12+45t₁. Die Parität l ≡ t₁ mod 2 und die Rundung schließen die Grenzwerte 12, 57, 102, 147 allein nicht weiter aus. Ab m=34 (bestehende Δ=0-Schwelle) ist die folgende Tabelle daher ausreichend; eine offene Zeile ist kein realisierter Zeuge:

| Profil (g, ε₁, t₁) bei Δ=1 | Rest ab m=34 |
|---|---|
| (4,1,0), (6,0,0) | keiner; Hülle bereits ab 13, (KS) deckt auch (4,1,0) ab 24 ab |
| (3,1,1) | keiner; (KS) ab 24 |
| (5,0,1) | 34–57, nur fester und nicht ausgearteter Kanalzweig; ausgeartet fällt nach (KS) |
| (4,0,2) | 34–102, nur fest |
| (3,0,3) | 34–147, nur fest |

Rechenprobe am äußersten Rand: m=147, l=149, t₁=3 ergibt j=220. Die Hülle verlangt h_I−b≥441−220−24−49=148; das Büschel erlaubt h_I−b≤148. Der neue Filter verlangt b≤76. Diese Zahlen sind nicht widersprüchlich. Daher kein abgesenktes m₀. Für eine Schwelle 24 wäre zusätzlich Δ=0 auf m=24–33 zu bearbeiten.

## 5. Literatur und Abbruchpunkt

Alain Couvreur, Nihan Tanısalı, Gilles Zémor, [*Inverse theorems for MDS codes with small Schur squares*, v2](https://arxiv.org/html/2612.22790v2), **Theorem B**, **Lemma 4.1** und **Theorem 4.2** in §4, sowie **Theorem A** und der Rückweg aus den Schnitten in §5.2. Theorem B nutzt ein Wort minimalen Gewichts im Quadrat, um zu punktieren und den Quadratrang um eins zu senken. Der ursprüngliche Code wird als MDS vorausgesetzt; dadurch bleiben die punktierte Dimension und die MDS-Eigenschaft erhalten, bevor der inverse Produktsatz angewandt wird. Theorem A setzt ebenfalls MDS für den Ausgangscode voraus, zusätzlich für sein Schurquadrat.

Das lokale Büschel allein rechtfertigt diese Eingänge nicht: Über einem unendlichen Körper wähle N≥2h verschiedene Auswertungsstellen, jede zweimal, und H als doppelte Auswertung der Polynome vom Grad <h, mit h≥2. Für z als doppelt ausgewertete Koordinatenfunktion gilt dim(H+zH)=h+1 und dim(H∩z⁻¹H)=h−1 (Auswertungsstellen nichtnull wählen). Doch zwei Kopien derselben Stelle geben proportionale Generatorspalten, also ist H nicht MDS. Auch nach Entfernen je einer Kopie ist das Schurquadrat in diesem Beispiel von Dimension 2h−1, nicht 2h. Das ist nur ein Gegenbeispiel zur *lokalen Implikation*, nicht zur Brent-Normalform oder zur Rangschranke.

Der wörtliche Transfer wird hier abgebrochen, nicht durch eine MDS-Annahme gerettet. (MS) nutzt stattdessen die lineare Struktur der vollen Brent-Gleichungen; es punktiert keinen hypothetischen MDS-Code. **Für die Gegenlese** zuerst (MS) und die feste/variable Nullrichtung prüfen. Der nächste Angriff müsste im festen Profil (3,0,3) die neue Einschränkung von S_ord mit einem konkreten gemeinsamen Rückkehrkern aus (KZ) koppeln, ohne die Hülle als echten Rückkanal und ohne MDS vorauszusetzen.
