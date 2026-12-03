Außerhalb der Stufen, ungeprüft, kein Status.

# Frobeniusquadrate auf den Geraden

## hergeleitet (Prosa) – Der Zweig mit Geradenträger

Wir betrachten Fall A für ⟨3,2,9⟩ in Charakteristik zwei, im Zweig (V1) aus (S1)–(S10). **In diesem Zweig entfällt rk M = 10.** Für rk M = 9 ergibt sich unten eine einzelne noch fehlende Rangbedingung. M ist der Graph W → F^Ω. Der Schluss benutzt die volle dritte Graphzeile aus der vierten Brent-Gruppe in (S10). Die erste Stufe der endlichen Suchfrage allein liefert diese Zeile noch nicht.

Schreibe X = (X₀,X₁,X₂)ᵗ und X^[2] für den Spaltenvektor der drei Quadrate. Ordne die H-Basis als (h₀,h₁₁,h₂₂) und die Geradennormale als n_ω = (Δ,c₂,c₁)ᵗ. Der Basiswert an ω ist λ_ω n_ω^[2] mit λ_ω ≠ 0. Die zehn projektiven Normalen lassen **keine nichtverschwindende homogene Kubik** zu, die an allen zehn verschwindet. Das ist genau der volle Auswertungsrang von Sym³ in (S3). Insbesondere sind die Normalen projektiv verschieden. Diese Injektivität bleibt bei Körpererweiterung erhalten.

Der achtdimensionale Raum W_even = ker(MT) besteht aus den Auswertungen der **H-wertigen** Formen D X^[2] mit konstanten 3×3-Matrizen D über dem Arbeitskörper. Hier bedeutet „konstant“ unabhängig von X. Die Abbildung D ↦ w_D hat Kern F·I, denn ihre einzige formale Relation ist R = h₀X₀²+h₁₁X₁²+h₂₂X₂². Damit hat man eine Beschreibung von W_even ohne Wahl von Punkten auf den Geraden.

Fundstellen sind `../steigung-150-31/quadratisch/gemini-15-char2-m9-v1-v2.md` 4A (S1), (S3), (S6), (S9)–(S10) und `../steigung-150-31/quadratisch/gemini-16-char2-m9-v1-restfall.md` 3.2(2–3), (R1)–(R3). Die hier benutzten Rahmenidentitäten gelten auch im guten Zweig.

## hergeleitet (Prosa) – Ein einzelner Faserblock

**Unter (V1) gilt W_P ∩ W_even = 0 für jede Faser P.** Sei w_D in diesem Schnitt. Für jede Ω-Gerade außerhalb des Büschels durch P ist die M-Zeile auf W_P null. Da auch T und S₀ den Block erhalten, verschwinden alle drei Graphzeilen auf w_D. Die homogene Graphidentität liefert auf dieser Geraden formal

```text
(n_ω^[2])ᵗ D X^[2] = 0   für X = s a^ω + t b^ω .
```

Der skalare Faktor λ_ω ist schon gekürzt. Nach Körpererweiterung zum algebraischen Abschluss sei E die Matrix der eindeutigen Quadratwurzeln der Einträge von D. Die linke Seite ist (n_ωᵗ E X)². Also verschwindet die Linearform n_ωᵗ E auf der Ebene ker n_ωᵗ. Das bedeutet genau, dass n_ωᵗ ein Linkseigenvektor von E ist, auch bei Eigenwert null.

Für eine nichtskalare 3×3-Matrix liegen alle projektiven Linkseigenpunkte auf einer Konik. Die Eigenräume zu verschiedenen Eigenwerten sind direkt. Gibt es einen zweidimensionalen Eigenraum, bleiben höchstens seine projektive Gerade und ein Punkt außerhalb. Andernfalls bleiben höchstens drei Punkte. In beiden Fällen kann man zwei Geraden wählen, deren Produkt Q alle Eigenpunkte annulliert. Das Argument umfasst auch Matrizen mit Jordanblöcken. Die übrigen Normalen erfüllen n_ωᵗP=0 (homogenisiere den affinen Faserpunkt P). Somit verschwindet die **nichtnullige** duale Kubik (nᵗP)Q(n) auf sämtlichen zehn Normalen. Das widerspricht (S3). Also ist E skalar, D ebenfalls, und w_D=0.

Insbesondere ist T auf jedem W_P injektiv. Sein Kern dort läge in W_P ∩ ker(MT). Da W die direkte Summe der Blöcke ist, ist T invertierbar. Jetzt folgt rk M = rk(MT) = 9. Gleichwertig würde rk M = 10 erzwingen, dass T die acht Dimensionen von W_even in den siebendimensionalen ker M abbildet und einen Faser-Kernvektor hat. So entfällt der Rang-zehn-Unterfall unabhängig von Faseranzahlen und von den Eigenwerten von β. Das in G15 2.4 genannte Ω-Beispiel hat Rang zehn und kann insbesondere keine Hebung **mit (V1) und den drei Graphzeilen** besitzen. Über den Zweig ohne (V1) sagt dieses Argument nichts aus.

Fundstellen sind `geruest.md`, „Koeffizienten am Graphen“ und „Gute Lifte und Geradenträger“, sowie `../steigung-150-31/quadratisch/gemini-15-char2-m9-v1-v2.md` 2.4, 3b, 4A.

## offen – Die verbleibende Koordinate

Für den vollständigen Ausschluss von (V1) fehlt nun der Rang-neun-Fall. Es gibt darin einen expliziten Test mit eindimensionalem Ziel. Sei χ das Funktional auf F^Ω, das in der Basis der zehn Vektoren λ n₀ⁱn₁ʲn₂ᵏ, i+j+k=3, den Koeffizienten von λ n₀n₁n₂ ausliest. Mit χ_ω=χ(e_ω) sind die Gewichte allein durch die Normalen und λ bestimmt. Die neun anderen Basisvektoren spannen im(MT). Es gilt also

```text
rk M = 9   ⇔   χM = 0
           ⇔   für jeden P ist  Σ_{ω: P∈L_ω} χ_ω m_{ω,P} = 0  im Dualraum von W_P.
```

Die letzte Äquivalenz benutzt (V1) und die direkte Summe. Die **fehlende Aussage** lautet: Bei den verbliebenen Daten mit invertierbarem T, (S1)–(S10) und den drei Graphzeilen gibt es einen Block P, für den diese gewichtete Summe ungleich null ist. Ein einziges w ∈ W_P mit nichtverschwindendem Wert genügt. Das würde rk M ≥ 10 und damit den Widerspruch zum vorigen Abschnitt liefern.

Die örtliche Rechnung schränkt eine mögliche Auslöschung weiter ein. Für jeden P liegen die beteiligten Normalen auf der dualen Geraden nᵗP=0. Dort haben binäre Kubiken Dimension vier, also kommen wegen (S3) höchstens vier Normalen vor. Ferner spannen die aktiven m_{ω,P} den Dualraum von W_P, weil M|W_P injektiv ist. Bei genau d_P=dim W_P aktiven Zeilen sind sie daher unabhängig, und χ müsste auf **jeder** dieser Zeilen verschwinden. Insbesondere braucht ein Block, der eine Zeile mit χ_ω ≠ 0 aktiv trägt, mindestens d_P+1 aktive Zeilen. Der Nachweis einer nichtverschwindenden gewichteten Summe auch bei solchen mehrfach besetzten Blöcken steht aus. Die Zahl der Geraden und die Injektivität auf Einzelblöcken reichen für diesen Nachweis bisher nicht.

Fundstellen sind `../steigung-150-31/quadratisch/gemini-16-char2-m9-v1-restfall.md` 3.2(1), (R8b) für die Bildrechnung, und `geruest.md`, „Gute Lifte und Geradenträger“.

## Skizze – Einstieg in Lean

1. **Direkte Summe und Transfer.** Für endliche Koordinatenräume zuerst die Paarabbildung (x,y) ↦ y|Y+βx|Y als lineare Äquivalenz aus Kern und Dimension formulieren. Die Projektionen ihrer Inversen definieren S₀ und T. Der Transfer folgt aus der einen Gleichung π(j)_Y=(β−T)j_Y und Kommutation mit den Erzeugern. Dazu genügen endliche lineare Algebra und die Brent-Gruppen.
2. **Guter Raum und Rangintervall.** G als Kern von c₂D₁−c₁D₂ definieren. Für die Eindeutigkeit von ρ reicht die injektive Abbildung t ↦ (c₁t,c₂t). Rang-Nullität gibt die obere Schranke. Für die untere Schranke liefert T7 die beiden Urbildfamilien (z,0),(0,z) der Paarabbildung. Beide Aussagen kommen ohne projektive Geometrie und ohne Charakteristikannahme aus.
3. **Graphkoeffizienten.** Die drei Formeln zuerst für XᵢXⱼ einschließlich i=j formulieren, dann per Linearität auf P₂ erweitern. Ein Lemma über die formale Restriktion auf eine zweidimensionale Ebene gibt die Konikenbedingung. Für einen späteren Schritt lassen sich Richtungsabschluss und die spezielle Relation R als eigene Hypothesen einsetzen.

Anknüpfungspunkte sind `lean/YangBounds/FamBrent.lean` (`brent_groups_gen`, `decomp_gen`), `lean/YangBounds/Fam3K1.lean` (`k1`) und `../steigung-150-31/uebergabe-chatgpt.md` §1.1, D1. Die Pfade unter `lean/` zählen ab Repositorywurzel.
