Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres ⟨3,2,13⟩: der quadratische Rand mit zwölf Ausnahmetermen fällt

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| In den beiden Nichtmodulprofilen gibt es im quadratischen Fall höchstens elf Ausnahmeterme. | hergeleitet und exakt gerechnet | Unabhängig gegenlesen; geringere Besetzungen bleiben offen. |
| Bei zwölf Ausnahmetermen wären alle Paare und Dreierblöcke des Außenraums in einer festen Zweiebene. | hergeleitet und gerechnet | Paar-/Dreierprüfer erneut ausführen und die Quotientenpassage gegenlesen. |
| Die benötigten Yang-Signaturen sind nicht auf Länge 63 fixiert. | übernommen (direkte Lean-Quelltextprüfung) | Kein neuer Lean-Bau; keine unabhängige Gegenlesung durch den Autor. |
| Der exakte binäre Rang bleibt 64 oder 65. | offen | Alle verbleibenden Zweige oder einen 64er entscheiden. |

**Übernommen (Quelle).** Vorberichte *chatgpt-3213-binaer-14er-fanokern.md* und *chatgpt-3213-ausnahmegerade-hankel.md* (letzterer mit Prüfer in [PR #1666](https://github.com/Justus42/matmul-rank-n2m/pull/1666)). Beweisstand der Eingangssignaturen: die unten benannten Dateien auf main, jeweils als Quelltext gelesen, kein neuer Lean-Lauf. Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

## 1. Räumliche Form der Außenprodukte

**Übernommen (Quelle).** Es sei eine minimale Länge-64-Zerlegung im Nichtmodulprofil mit k=dim M∈{40,41} gegeben. Die Normalform liefert eine Hyperebene M₀⊂M und einen diagonalen Multiplikator B, der beide erhält. Die projektive Ausnahmegerade ist der Eigenwertblock E, auf dem M/M₀ sitzt. Außerhalb E gibt es die Aufspaltung in einzelne Richtungsfasern. Im quadratischen Fall kann man die Normale durch einen binären Zeilenwechsel zu (s²,st,t²) machen. Alle ausnahmsweise auf E liegenden Produkte haben linken Rang zwei. Die zulässigen ursprünglichen linken Formen dort sind die drei nichtnull Elemente der linearen Syzygienebene, erzeugt von (t,s,0) und (0,t,s).

**Hergeleitet.** Angenommen, E trägt genau zwölf Terme. Die restlichen 52 müssen den Hankel-Schnitt exakt realisieren. Mit X=F₂⁴ links und Koszul-Außenpotenz zwei hat ein Produkt Rang höchstens drei, während die volle Auswertung Rang 156 hat. Faktorisiert man jedes Produkt als R_j L_j durch seinen dreidimensionalen Keilbildraum, so sind die zusammengesetzten Abbildungen R und L quadratisch und invertierbar und F=RL. Folglich ist L F⁻¹ R=I: die Diagonalblöcke sind Identitäten, die übrigen null. Jede dieser Gleichungen hängt für festgelegte linke Formen nur von den sechs Skalaren β_{i,α}(C_{j,γ}) ab (2 rechte und 3 Ausgabezeilen). Die vorige Komponentenrechnung schließt fünf der 15 linken Hankel-Formen aus; es bleiben die vollständig zerfallenden binären Kubiken.

**Hergeleitet.** Setze Y₁ für die Rang-eins-Terme, y=|Y₁|; sie liegen alle außerhalb E. Sei U die ursprüngliche binäre Ausgabekernprojektion auf Y₁ und W ihre nach äußeren Richtungen aufgespaltene Hülle. K3 liefert U+D U=K^Y₁ über der generischen Erweiterung, also auch W+D W=K^Y₁. Die Summe W liegt nach der diagonalen Skalierung in M, weil M außerhalb des Ausnahmeblocks nach Richtungsfasern spaltet. K2s lokaler Überdeckungsschritt (b₀ skalar auf jeder einzelnen Rang-zwei-Faser) zeigt dort, dass M alle einzelnen Koordinaten der Rang-zwei-Terme enthält. Das sind 52−y Koordinaten. Mit w=dim M_E und ε=2 dim W−y folgt:
dim W ≤ k−w−(52−y), daher ε ≤ 2k−2w−104+y.

**Hergeleitet.** Die Rang-eins-Terme kernerhalten nach binärem Basiswechsel innerhalb identischer linker Originalformen Singletons, Paare und Dreierblöcke. Der Basiswechsel erhält auch das Hankel-Verfahren in Länge 52. Die rechte Original-Polynomidentität liegt in U und damit in W. Sie erzwingt im Paar die gemeinsame Spaltenform f mit den zwei inneren Richtungen senkrecht zur jeweils anderen linken Innenrichtung. Im Dreierblock in Innenreihenfolge (1,0),(0,1),(1,1) liefert sie die drei rechten Zeilenpaare (h+f,f),(g,h+g),(g,f). Diese Aussagen betreffen die tatsächlichen rechten Faktoren, nicht nur deren Bilder nach Ausgabeprojektion.

## 2. Kleinrechnung: alle Nicht-Singletons in derselben Ebene

**Gerechnet.** Kodierung u∈{1,…,7} als binärer äußerer Dreier und ξ∈{1,2,3} als binärer innerer Zweier. Der linke Hankel-Koeffizient ist das Produkt der homogenen Formen von u und ξ, also die XOR-Faltung. Für ein Paar (u,ξ,ξ′) haben beide rechten Faktoren denselben f. In jedem der zwei Ausgabetermen gibt es daher nur drei Unbekannte f(C_{j,γ}); der Prüfer testet für beide Ausgabetermen zusammen alle Selbst- und gegenseitigen Kreuzbedingungen. Nach dem Kubikfilter bleiben genau (u,ξ,ξ′)=(1,2,3),(4,1,3),(5,1,2).

**Gerechnet.** Beim Dreierblock gibt es pro Ausgabeterm neun Unbekannte h(C_{j,γ}), f(C_{j,γ}), g(C_{j,γ}), also 512 Fälle. Teste alle drei Eingangszeilen des Blocks gegen diesen Ausgabeterm (eine Selbstbedingung und zwei Kreuzbedingungen). Nach dem Kubikfilter bleiben genau u∈{1,4,5}. Für die Ausschlüsse wird nur die notwendige Existenz einer Lösung pro Ausgabeterm verwendet; kein Kandidat wird deshalb als ganzes Verfahren beansprucht.

**Hergeleitet.** Die drei überlebenden äußeren Richtungen sind genau die drei nichtnull binären Vektoren der Ebene {u : u₁=0} in Nullindexierung. Der ursprüngliche Brent-Schnitt in der mittleren Eingabezeile, mit beiden freien inneren Koordinaten, tötet damit **alle** Paare und Dreierblöcke. Die einzige verbleibende Form von Rang-eins-Term sind Singletons, und deren Zahl ist nach der lokalen Defektbilanz höchstens ε. Als Operation sendet dieser Schnitt die zwei rechten Eingabezeilen auf zwei unabhängige linke Koeffizienten in der mittleren Ausgabezeile. Abflachung am rechten Eingabemodus hat daher Rang 2⋅13=26. Selbst wenn alle 64−y Rang-zwei-Terme beitragen, folgt
26 ≤ 64−y+ε ≤ 2k−2w−40,
also w≤k−33≤8 (genauer 7 bei k=40, 8 bei k=41).

## 3. Der Ausnahmeblock verlangt mindestens zehn Dimensionen

**Hergeleitet.** Sei A der zu B unabhängige Yang-Multiplikator. Wegen der Hyperebene (M₀)_E⊂M_E und A(M₀)_E⊂M_E steigt die Dimension beim Zunehmen von A M_E höchstens um eins. Auch A² M_E erhöht sie danach höchstens um eins: Das Bild unter A von M_E+A M_E modulo demselben Raum stammt nur aus seiner höchstens eindimensionalen Ergänzung zu M_E. Insgesamt gilt
dim(M_E+A M_E+A² M_E)≤w+2.
Auf E gibt es höchstens drei verschiedene linke Formen. A trennt ihre unterschiedlichen Auswertungspunkte, weil B dort konstant ist. Bei gleichem Punkt ist b₀ gleich (FE, linker Rang zwei), also ist b₀ auf E ein Polynom vom Grad ≤2 in A. Aus der Brent-Überdeckung K^64=M+b₀K′ folgt durch Projektion auf den Eigenwertblock K^E=M_E+b₀ π_E K′⊂M_E+A M_E+A² M_E. Daher 12≤w+2, also w≥10. Das widerspricht Abschnitt 2. Damit im quadratischen Fall höchstens elf Ausnahmeterme; es ist **kein Ausschluss des ganzen quadratischen Falls**.

## 4. Signaturprüfung und Reproduktion

**Übernommen (Quelle).** Direkt gelesen: [FamFrame](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/FamFrame.lean) (frame_gen parametrisch in m,r, unendlicher Erweiterungskörper, keine linken Nullterme; der Beweis verwendet lemmaA_with_factor für die generischen Bedingungen), [Fam3K1](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K1.lean) (Scaled; Modul nur bei Dimensionsgleichheit), [Fam3K2](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K2.lean) (Scaled, FE, Modul), [Fam3K3](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3K3.lean) (Scaled, keine Modulhypothese; surjektiver Schritt auf Y₁), [Fam3J30](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/Fam3J30.lean) (dim J30+rk L=2m), [S8KppAnwendung](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/S8KppAnwendung.lean) (allgemeines kpp_dim_bound_alg; der darunter stehende Beispielsatz kpp_finrank_eq_21 ist spezifisch für 7/34 und wird nicht verwendet) und [YangN3Teil3](https://github.com/Justus42/matmul-rank-n2m/blob/main/lean/YangBounds/YangN3Teil3.lean) (G–I). Die Ssub-Definition nimmt genau die Rückkehr nach N auf; f0N ist dagegen der Schnitt J∩a₁⁻¹J∩a₂⁻¹J ohne weiteren Rückkehrschritt. Die Quellen stützen damit die Benutzung für r=64 auf Signatur- und Definitionsniveau. Das ist keine neue Formalisierung des Frobenius-Schritts oder dieser Kette.

**Gerechnet.** Der erweiterte Node-Prüfer im Anhang erzeugt die Koszul-Matrizen, invertiert den 12×12-Schnitt, testet alle 225 Kreuzblöcke und prüft die Paar- und Dreierlisten exakt über F₂. Aufruf: `node fanokern-hankel-gleichheit.js`. Er enthält keine Repo-Abhängigkeiten.

**Offen.** Der wesentliche nächste Schritt wäre, die Gleichheitsrechnung zu stabilisieren. Bei elf Ausnahmetermen bleiben 53 statt 52 Außenprodukte; der zusammengesetzte Koszul-Faktor ist dann nicht quadratisch, und die strikte Paar-/Dreierliste darf nicht einfach übertragen werden. Der feste und lineare Fall sowie die übrigen Modulprofile bleiben unverändert offen.

