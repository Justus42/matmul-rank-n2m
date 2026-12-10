> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 15:20
> - Batch: Auftrag claude:msgbatch_01GKRG45oZVFT2995CmATav8, abgegeben 10.12.2026, 15:07, fertig 10.12.2026, 15:12
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 13.490 · Ausgabe 44.627 (davon Denken 39.890)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,95 US-$ (Eingabe 13.490 × 4 $/M, Ausgabe inkl. Denken 44.627 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Gesamturteil:** In SE1–SE8 finde ich keinen Fehler. Die Schritte tragen aber nur bedingt auf Quellen, die mir nicht vorlagen (RS, RE, ZA, DQ), und es gibt zwei echte Lücken: die Reichweite von SE5/SE6 und den Begriff „unmarkiert“.

**Lesart, unter der ich geprüft habe** (aus dem Text rekonstruiert, nicht aus den Quellen):
- V ist der Kern der Diagonalkontraktion in Γ²(F³)⊗F³; das passt zu dim V = 17 und dim W_L = 8.
- π₀ ist die Kontraktion mit e₀. Wegen P₀ = 1 gilt dann π₀∘A_n = Kontraktion mit n auf V.
- U_H = Γ²(ker n_H)⊗ν_H.
- RE1 lautet blockweise Σ_L c_L F_{L,P}(x) z_{L,P} = d_c(x) k_P; RE2 entsteht daraus durch Anwenden von M_P(y).

| Schritt | Befund | Fehlender Satz / Korrektur |
|---|---|---|
| ZA1: A_n: W_L/X_L ≅ V∞∩X_{P∉L} | trägt, unabhängig von r | Aus der Lesart: A_n⁻¹(V∞) = W_L, ker A_n = X_L, Surjektivität durch blockweise Division. |
| X_E = W_E, pr_E bijektiv | trägt | X_E ⊆ W_E, beide Dimension 8; also V∞∩X_{außen} = 0, pr_E injektiv, 8 = 8. |
| Jede Λ-Gerade markiert genau einmal auf E | trägt | Mindestens einmal: 0 ≠ w_L ∈ V∞. Höchstens einmal: L ≠ E, Markierungen liegen auf L. |
| SE1: sechs Außenformen | trägt, Liste vollständig | Benutzte Bedingungen siehe unten. |
| SE1: d_H ≤ min(5, 10−2b) | trägt; Darstellungsmangel | Die „5“ ist unbegründet. Ergänzung: D⁺ ⊆ V∞∩X_{P∉H}, dessen Dimension 8−d_H ist. |
| SE1: Skalarität, K₄-Wurzeltyp (α, vier γ_P) | trägt | Ohne ZA6 nachvollzogen, siehe unten. |
| SE2: Restkoordinate, Trichotomie | trägt | Trichotomie vollständig; g_H ist unabhängig vom Liftindex i. |
| SE3 ≠ 0, [a_H] ∉ E | trägt, bedingt auf DQ C18; Darstellungsmangel | „Proportional“ deckt den Fall l_H\|_E = 0 nicht wörtlich ab; der Schluss gilt dort ebenso. |
| SE4: D_H(x) = g_H(x+β_H) | trägt, bedingt auf RE1 | Fernschnitt geprüft: F_H(β_H) = e₀, proportional zu n_H\|_E. |
| SE5: gemeinsames β | trägt in beiden Nichteinheitsfällen; **Lücke in der Reichweite** | Kein gemeinsames β, sobald ein g_H = 0 ist (Lücke 2). |
| SE6: Spezialisierungsfilter | trägt, bedingt auf RE2, RS6 und SE5 | Gilt nur für Relationen, deren aktive H denselben β haben. |
| SE7: W∩X_E | trägt | Graphargument für alle sechs Formen einzeln nachgeprüft. |
| K₄, K₂(β) ∉ W ⇒ β = α | trägt, bedingt auf zweivariables RE2 | Bei β = γ_P ist h_L(β) ∈ X_{Q′} und F_{L,Q′} ≢ 0, also c_L = 0. |
| SE8: U_H∩(W_H⁰+X_H) ≅ J | trägt; **Lücke im Begriff** | „Unmarkiert“ aus §0 gegen D_H^Λ aus §1.5 (Lücke 3). |
| p_H ≥ 4, Doppelpaare | trägt; Darstellungsmangel | „Höchstens zwei Spalten je Punkt“ ist unbegründet; siehe Darstellungsmängel. |
| Leerer Fall: nur dim J = 1, p_H = 6 | trägt | ZA9/ZA10 ist hier entbehrlich, siehe unten. |

**Zu SE1: benutzte Bedingungen.** Benutzt werden genau diese:
- Außendimension 17−8 = 9, also b Zweier- und 9−2b Einerblöcke, b ≤ 4.
- Sechs Kanten, keine Schleifen (drei verschiedene Markierungen, genau eine auf E).
- Der Graph ist einfach (verschiedene Geraden teilen höchstens einen Punkt).
- Einerblock-Grad ≤ 1: aus ν_L ∝ ν_{L′} folgt n_L ∝ n_{L′}, auch ohne Perfektheit von F.
- Zweierblock-Grad ≤ 4: Kuben von Normalen durch einen Punkt liegen im vierdimensionalen Raum binärer Kubiken.

Die Zählung habe ich nachgerechnet:
- b = 0: höchstens 4 Kanten.
- b = 1: höchstens 5 Kanten.
- b = 2: AB und fünf Blätter sind erzwungen, Verteilung 3+2.
- b = 3: K₃ und drei Blätter, Verteilung (1,1,1) oder (2,1,0); (3,0,0) verletzt die Gradgrenze.
- b = 4: K₄ mit isoliertem Einerblock, oder K₄−e mit Blatt an einem Grad-3- oder Grad-2-Knoten.

Nicht benutzt sind Kollinearitäten, die E-Seite und die Lage der H. Die Liste ist also eine reine Budgetliste, wie der Text selbst sagt.

**Zu SE1: K₄-Wurzeltyp ohne ZA6.** An einem skalaren Block P auf der Kante PQ hat M_P die Wurzeln {x_Q, x_E}, die Parameter der beiden anderen Markierungen. Benachbarte Blöcke haben daher verschiedene Wurzelmengen, die sich in x_E treffen. Vier verschiedene, paarweise sich treffende Zweiermengen bilden einen Stern. Also gibt es ein gemeinsames α, alle sechs E-Markierungen liegen bei α, und Q hat auf PQ den Parameter γ_P. Das deckt sich mit §1.4.

**Lücke 1 (echt, extern): Quellenabhängigkeit.** Nicht prüfbar waren für mich:
- die genaue Form von RE1/RE2, auf der SE4 und SE6 beruhen;
- RS5 (C_Δ = ker(g_H), jede Kernzeile trägt eine Relation);
- RS6 (fünf aktive Geraden);
- DQ C18 (K nicht kollinear);
- die Unabhängigkeit der Spalten und der Quartikrang aus ZA2.

Die letzten beiden konnte ich unter der Lesart nachvollziehen: Unabhängigkeit folgt aus RS2 und höchstens einer Markierung je H-Block; der Quartikrang entsteht aus Q²⊗(n_L|_H)^[2] mit fünf Monomen. Da RS laut Text selbst nicht gegengelesen ist, bleibt SE4–SE6 nur so belastbar wie RS5/RS6.

**Lücke 2 (echt): Reichweite von SE5/SE6.** Das gemeinsame β ist nur hergeleitet, wenn alle drei g_H ≠ 0 sind. Nicht abgedeckt sind:
- Typ 1 (alle g_H = 0),
- Typ 2 mit einem oder zwei nichtnulligen g_H.

Dort gibt es kein gemeinsames β, und SE6 gilt nicht für den ganzen Raum C_Δ. Ein Ausschluss einer Außenform, der SE5–SE7 benutzt, erfasst daher nur den Nichteinheitszweig; die Einheitszweige brauchen ein eigenes Argument. Der Text sagt das („Einheitsfälle offen“), aber die Folgetexte müssen es je Form einhalten.

Das Q-Argument liefert in Typ 2 bei genau zwei nichtnulligen g_{H₁}, g_{H₂} noch β_{H₁} = β_{H₂}. SE6 gilt dann nur für Relationen mit c_{H₃} = 0. Im Text steht das nicht.

**Lücke 3 (echt, definitorisch): „unmarkiert“.** §0 sagt, H trage „nur unmarkierte Einerblöcke“. §1.5 rechnet dagegen mit Λ-Geraden, die auf H markieren (D_H^Λ, „Blockrichtung bei Markierung“). Zwei Lesarten:
- **Ohne Λ-Markierung:** Dann ist D_H^Λ leer und alle sechs Spalten sind invers übertragen. Die Schranke verschärft sich zu d_H ≤ 1, außer in der K₄-Form mit d_H ≤ 2, weil alle Blätter markiert sind.
- **Andere Bedeutung:** Dann fehlt die Definition.

SE8 trägt in beiden Lesarten. Die Kostenabschätzungen der Folgetexte hängen aber davon ab.

**Darstellungsmängel (keine Lücken).**
- **Höchstens zwei Spalten je Punkt:** Drei ν_L durch Q liegen im zweidimensionalen (Q^[2])⊥ und wären abhängig, gegen die Unabhängigkeit der sechs Spalten.
- **Doppelpunkt endlich:** Läge er bei [a_H], so wäre k ∈ W.
- **Leerer Fall, dim J = 1, p_H = 5:** Alle drei H gingen durch denselben Punkt L₁∩L₂. Das wären fünf Rohgeraden durch einen Punkt, was die kubische Unisolvenz verbietet. ZA9/ZA10 ist für drei leere H also nicht nötig.
- **„Reiner Fernvektor folgt nicht“:** X_E∩V∞ = f_E²⊗(f_E^[2])⊥ besteht nur aus reinen Tensoren, K₂(β) = f_E²⊗g ist also rein. Was nicht folgt, ist g ∝ ν_L für eine bestimmte Gerade. Die Formulierung in §1.3/§1.4 sollte das so sagen.
- **Parenthese „n_H(a_H) = 0 (Diagonalkontraktion null)“:** Sie begründet z_H ∈ V, nicht z_H ∈ W_E; das sollte getrennt stehen.

**Charakteristik 2: wesentliche Stellen.**
- **Frobenius-Injektivität** (ν = n^[2]): Einerblock-Grad ≤ 1 und paarweise unabhängige Richtungen am Zweierblock. Benutzt in SE1, SE7 und bei „höchstens zwei Spalten je Punkt“. Im Text nur in §1.1 markiert.
- **Frobenius-Additivität:** diag(u²⊗n^[2]) = n(u)². Dadurch liegen h_L(x), z_H und Q²⊗ν_L in V. Benutzt bei „[a_H] ∈ E ⇒ z_H ∈ X_E“, bei h_H(β) ∈ X_E und bei den Spalten u_{H,L}. Im Text nicht als Charakteristik-2-Stelle markiert.
- **Quartik in SE8:** Sie entsteht nur durch den Frobenius-Twist. Die fünf Monome haben Koeffizient 1, es entartet kein Binomialkoeffizient.

**Charakteristik 2: bloße Vorzeichenstellen.**
- l_H(a_H) = a_i + a_i = 0 und F_H(x) = 0 am Punkt [xa+b] (Liftform aus RS1).
- Plus in SE3.
- D_H(β_H) = µ_H + µ_H = 0 in SE4.
- Umstellen in SE6.
- Die Koeffizientenwahl c_{H₁} = g_{H_j}, c_{H_j} = g_{H₁} und c_{H₁} = g_E/g_{H₁} in SE9.

**Nicht charakteristikabhängig:**
- die Zählung in SE1 und die Schranke „höchstens vier Geraden je Punkt“,
- „Vektorquadrik hat höchstens zwei Nullstellen“,
- das Graphargument in SE7,
- die Wurzelmengen von M_P; ihre Wurzeln sind verschiedene Markierungsparameter, Inseparabilität tritt nicht auf.

Eine Stelle, an der 2 = 0 stillschweigend für eine sonst falsche Kürzung benutzt wird, habe ich nicht gefunden.
