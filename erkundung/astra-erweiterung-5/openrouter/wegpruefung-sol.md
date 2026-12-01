> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 01.12.2026, 09:46
> - Batch: Auftrag openrouter:batch-1796113803-Rb0E14RvRqK29NslZN9B, abgegeben 01.12.2026, 09:30, fertig 01.12.2026, 09:31
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 58.785 · Ausgabe 5.674 (davon Denken 3.093) · gesamt 64.459
> - Kosten laut OpenRouter: 0,09 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**Prüfurteil:** Der Widerspruch für k ≥ 4 und die daraus gezogene Schranke η ≤ 34 folgen. Die einzige Ergänzung betrifft den Übergang von der Nichtsingularität an den aktiven Punkten zur behaupteten Glattheit des ganzen Kegelschnitts.

### Wegprüfung

1. **Ansatz und Dimensionen — folgt.** V = V₀, N₀ = D_N, s = 3k − 1. Die Raumgleichheiten stehen im Restfall des Auftrags; K″ = K′·P₁ ist die Definition aus Abschnitt 3 der Ergebnisdatei. Der Bauplan verwendet V₀ als den Raum der v ∈ D_N mit a₁v, a₂v ∈ D_N (5.8–5.9). Für D_N wird benötigt, dass h, a₁h, a₂h in J liegen (D2.1). Damit ist Geminis Herleitung von N₀ = V·P₁ aus (T15) zulässig: V ist ein nichtnulliger Unterraum von J. Bei δ auf N₀³ ist der Kern nach (T16) genau durch h₂ ∈ V₀ parametrisiert; sein Bild liegt in J³₀ und hat Dimension 3(s+2) − s = 2s+6. (T7) gilt auf ganz J³ und macht Θ dort injektiv. Die benutzte Zerlegung mit x* ist vorgegeben; weder Geminis spezielle Wahl von x* noch ker μ wird gebraucht. Auch die Identifikation mit dem Bild von L muss nicht aus Gemini übernommen werden: K′ = J·P₁ ist bereits Restfallannahme.

2. **Erste Modulstufe — folgt.** Das als (C′) Zitierte ist unter (SC) genau der einschlägige Teil von (T5) für j ∈ J. Er gibt c_iJ ⊆ K″ und über ω = a₁c₂ − a₂c₁ auch ωJ ⊆ K″. In a_lΘ(j) lassen sich wegen der Syzygie die Faktoren durch a_l b_i − a_i b_l ersetzen; sie liegen bis aufs Vorzeichen in der angegebenen Liste. So folgt a_l Z ⊆ K″. Aus der direkten Summe ergibt sich die Formel für K″·P₁. Für die Modulgleichheit liegt x* bereits in K″ = K′·P₁; umgekehrt ist K″ + 𝒜·x* nach der Stufenformel unter a₁ und a₂ stabil. Das prüft die benutzte Aussage unabhängig von Gemini.

3. **Dimension von E — folgt.** (T8) gilt unter (SC), ohne Modulannahme. Die Abbildung in den Quotienten ist surjektiv, ihr Kern eindimensional. Das Urbild von (K″·P₁)/K″ hat daher Dimension höchstens 1+2.

4. **Gemeinsamer Fehlerraum — folgt.** (D2) gilt für beliebige m,r unter (SC), hier für h ∈ N₀ und λ = e_i. Beide Komponenten liegen in K′. Mit π(h) = b₀h + κ(h) ergibt sich das angegebene Vorzeichen: b₀u_i = s_i + 2c_iπ(h) − c_iκ(h). (T5) liefert b_jπ(h) ∈ K′ auch für j = 0, wie ausdrücklich in D2.3 benutzt. Also liegt c_iπ(h) in K″. Aus κ(h) ∈ J·P₁ und c_iJ ⊆ K″ folgt c_iκ(h) ∈ K″·P₁. Damit liegen beide Bilder in demselben E, auch in Charakteristik 2.

5. **Geradenrang — folgt.** Die Einzelfassung von (T15) unter (SC), (SN2) macht jede nichtnullige formale Linearform in 1,a₁,a₂ auf V injektiv. Ihr s-dimensionales Bild liegt im Einschränkungskern auf den Fasern der Geraden. Da N₀ Dimension s+2 hat, bleibt Rang höchstens zwei.

6. **Einzelfaserrang — folgt.** Eine einzige aktive Faser widerspräche derselben Einzelfassung von (T15). Auf zwei verschiedenen Fasern trennen affine Linearformen die beiden a-Punkte, sodass das gemeinsame Bild von N₀ beide Einzelbilder von V als direkte Summe enthält. Der Geradenrang erzwingt Rang eins je aktiver Faser. Auf einer einzelnen Faser ist N₀|_T = V|_T, weil P₁ dort skalar wirkt.

7. **Rang auf t ≤ s aktiven Fasern — folgt.** Bei Rang d < t ist der verschwindende Unterraum V′ nicht null und liegt in J. Genau dafür gilt die Unterraumfassung von (T15); man braucht weder einen 𝒜-Modul noch einen neuen Rahmen für V′. Die Dimensionsrechnung macht die Einschränkungsbilder von V und N₀ gleich. Dieses gemeinsame Bild ist somit unter a₁,a₂ stabil. Die Produkte der trennenden Linearformen liefern seine Einzelprojektionen; daraus folgt Rang t. Insbesondere sind keine drei aktiven Punkte kollinear.

8. **Mindestens 2s+6 aktive Punkte — folgt.** Die Formel für Θδ ist (T16). Auf Y verschwinden c₁,c₂ und damit ω nach (T1). Nach (FE) kann eine Ω treffende Faser nur gleiche α-Formen enthalten: Die Rang-eins-Alternative ist dort ausgeschlossen. Genau das macht c₁,c₂,ω auf ihr skalar. Jede aktive Ω-Faser trägt also höchstens Rang eins zu Z bei. Die gemeinsame Einschränkung auf die tragenden Fasern ist injektiv; es wird keine Modulzerlegung von Z behauptet.

9. **Quadrik nach Weglassen von s−2 Punkten — folgt.** Der verschwindende Raum in V hat Dimension zwei, sein Bild ist auf jeder übrigen aktiven Faser nicht null, und der entsprechende Kern in N₀ hat Dimension höchstens vier. Die sechs formalen Produkte liefern deshalb zwei unabhängige Relationen. Wären L,M in einer nichttrivialen Relation abhängig, würde eine nichtnullige Linearform einen nichtnulligen Vektor in V töten, entgegen (T15). Aus der Teilerfremdheit von L,M folgt, dass eine identisch verschwindende Determinante die beiden Relationen proportional machen würde. An jedem übrigen Punkt verschwindet die Determinante dagegen, weil die beiden Restriktionen nicht beide null sind.

10. **Gemeinsamer, glatter Kegelschnitt — folgt mit Ergänzung.** Je zwei Auswahlen lassen mindestens zehn gemeinsame Punkte stehen. Fünf genügen: Für jeden der fünf trennt ein Produkt zweier Paargeraden ihn von den vier anderen. Damit ist der Raum der Quadriken durch diese fünf Punkte eindimensional. Jeder aktive Punkt kann stehen bleiben. Auch eine Gerade über dem algebraischen Abschluss enthält höchstens zwei aktive Punkte, denn der Rang dreier K-Punktvektoren ändert sich durch Körpererweiterung nicht. Das schließt Zerfallen aus. Für die im Vorspann behauptete *globale* Glattheit wende man den angegebenen Koordinatenwechsel an einem beliebigen geometrischen singulären Punkt an, nicht nur an aktiven Punkten: Q und Gradient null machen Q dort binär, also zerfallend. Das gilt auch in Charakteristik 2.

11. **Zweifache π-Formel — folgt.** Für h ∈ V liegt a_jh in N₀ und a_i a_jh in J, auch bei Index 0 mit der angegebenen Konvention. Zweimaliges Umstellen der Definition von u ergibt genau die Formel. Beim Summieren ist die linke Seite π(Q(a)h) = π(0), da π auf J linear ist. Auf dem aktiven Träger verschwindet zusätzlich Q(a)π(h). Die Koeffizienten von c_i sind die formalen Ableitungen, auch für eine unsymmetrische A-Matrix und ohne Division durch zwei.

12. **Rang von HV höchstens neun — folgt.** Die aufsummierten Fehler liegen vor Einschränkung in E·P₁; dessen Dimension ist höchstens 3 dim E. Auf zehn aktiven Ω-Fasern mit H ≠ 0 würde faserweise Multiplikation mit H den Rang zehn aus Schritt 7 erhalten. Für k ≥ 4 gilt s > 9. Die Konstanz auf diesen Fasern folgt aus (FE).

13. **Tangentialität — folgt.** Euler liefert a·grad Q(a) = 2Q(a) = 0, und H = 0 liefert b·grad Q(a) = 0. Auf Ω sind a,b unabhängig. Ihr gemeinsamer Annullator ist eindimensional und wird vom angegebenen Minorenvektor erzeugt. Der Gradient ist nicht null. Das Argument funktioniert unverändert in Charakteristik 2.

14. **Schlussungleichung — folgt.** Auf der Vereinigung der guten aktiven Ω-Fasern ist die Einschränkung von Z im Bild *eines festen diagonalen Multiplikators* auf der Einschränkung von N₀·P₁. Der Faktor hängt von der Faser, nicht von h oder von der Gradientenkomponente ab. Ergänzt man V um zwei Basisvektoren zu N₀, kommen bei Multiplikation mit P₁ höchstens vier weitere Vektoren hinzu. Der gute Teil hat also Rang höchstens s+6, der Ausnahmeteil höchstens neun, der Rest null. Damit folgt 2s+6 ≤ s+15, also s ≤ 9.

15. **Konstante Schranke und 5m-Gegenprobe — folgt.** Für k = 2,3 gilt η ≤ r − dim K″ = 9k+7 ≤ 34. Das schließt diese Fälle nicht aus. Bei dem im Auftrag angegebenen V₀ = 0 der 5m-Verfahren fehlt bereits der positive aktive Rang; auch die Restfalldimensionen für die η-Schranke werden dort nicht vorausgesetzt.

### Abstrakter Bruchversuch

Auf n = 2s+6 verschiedenen Stellen x eines unendlichen Körpers nehme man Singleton-Fasern mit a = (1,x,x²). Sei J der Auswertungsraum der Polynome bis Grad s+3; dann sind N₀ und V₀ nach den Multiplikationsbedingungen die Räume bis Grad s+1 bzw. s−1. Auch die Unterraumfassung von (T15) hält: Für ein Element maximalen Grades in einem Unterraum liefern x und x² zwei unabhängige neue Grade. Setze b₀ = x, c₁ = 1, c₂ = x^(s+3). Dann ist ω = x^(s+4) − x², und c₁N₀ + c₂N₀ + ωN₀ hat Rang n: Die ersten beiden Summanden lassen nur die Grade s+2 und 2s+5 aus, die ωN₀ ergänzt. Das Modell erfüllt also die geometrischen Rangbedingungen einschließlich der großen Z-Dimension, aber H = x^(s+3) − 2x kann an sämtlichen Stellen ungleich null sein. Es ist **kein** Gegenbeispiel unter allen Voraussetzungen: Der Neunerrang aus der Produktregel wäre verletzt, und auch Z ⊆ K″ gilt in diesem Modell nicht. Der Versuch zeigt, dass die Geometrie allein die Tangentialität nicht erzwingt.

**Lückenliste:** Nur die explizite Ergänzung zur globalen Glattheit in Schritt 10; keine offene Schlusslücke. Die schwächste Stelle ist **Schritt 11–12**: Die Rangschranke hängt entscheidend davon ab, dass beide Fehlerabbildungen schon in Schritt 4 in *demselben* höchstens dreidimensionalen Raum landen. Diese Inklusion hält der Nachrechnung stand.
