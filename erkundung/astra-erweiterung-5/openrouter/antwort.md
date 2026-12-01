> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 01.12.2026, 09:25
> - Batch: Auftrag openrouter:batch-1796112251-LNOFNmhyRxbprtQoHVAn, abgegeben 01.12.2026, 09:04, fertig 01.12.2026, 09:09
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 72.377 · Ausgabe 9.280 (davon Denken 6.129) · gesamt 81.657
> - Kosten laut OpenRouter: 0,48 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

[bewiesen] **Ergebnis zu (a): Für k ≥ 4 führt der Restfall direkt zum Widerspruch.** Der entscheidende Punkt ist die Gleichheit dim(V₀·P₁) = dim V₀ + 2. Sie erzwingt, dass die a-Punkte aller Fasern, auf denen V₀ nicht verschwindet, auf einem glatten Kegelschnitt liegen. Aus der ersten Komponente von (D2) folgt dann: Bis auf höchstens neun dieser Fasern ist b tangential an den Kegelschnitt, in dem unten präzisierten homogenen Sinn. Dadurch wird dim Θ(J³₀) zu klein.

[bewiesen] Insbesondere gilt für den gesamten angefragten Restfall k ≥ 2 die konstante Schranke η ≤ 34: Nach Ausschluss von k ≥ 4 bleiben nur k = 2, 3, und dort ist η ≤ r − dim K″ = 9k + 7 ≤ 34. Das ist kein Ausschluss dieser beiden kleinen Fälle.

### 1. Kleines Bild des Fehlers in der Produktregel für π

[bewiesen] Schreibe P₁ = span{1,a₁,a₂}, V = V₀, N₀ = D_N, s = 3k − 1 und Z = Θ(J³₀). Die vorausgesetzten Restfallgleichheiten geben

- V·P₁ = N₀, dim N₀ = s + 2, N₀·P₁ ⊆ J,
- J·P₁ = K′, K′·P₁ = K″,
- Z = Θ(δ(N₀³)), dim Z = 6k + 4 = 2s + 6.

Für die letzte Dimension wird die Injektivität von Θ auf J³₀ aus (T7) benutzt.

[bewiesen] **Nachprüfung des benötigten Stufenschritts von Gemini.** Setze ω = a₁b₂ − a₂b₁ und W_c = c₁J + c₂J + ωJ. Nach (C′) ist für j ∈ J der Vektor d_i(j) = c_i j − a_i κ(j) in K′, ebenso κ(j). Somit ist c_i j in K″ und auch ωj = a₁d₂(j) − a₂d₁(j) in K″. Für j ∈ J³₀ ist a_l Θ(j) = Σ_i (a_l b_i − a_i b_l)j_i, weil Σ_i a_i j_i = 0. Die Faktoren sind bis auf Vorzeichen 0, c₁, c₂ oder ω. Also ist a_l Z ⊆ K″. Wegen K″ = K′ ⊕ Z ⊕ K·x* folgt

K″·P₁ = K″ + span{a₁x*,a₂x*}.

Insbesondere ist die erste Stufenhöhe höchstens zwei. Auch die im Auftrag genannte Gleichheit 𝒜·K′ = K″ + 𝒜·x* stimmt: Die rechte Seite ist nach der gerade bewiesenen Formel unter a₁ und a₂ stabil, enthält K′ und ist selbst in 𝒜·K′ enthalten.

[bewiesen] Setze E = {u ∈ K′ : b₀u ∈ K″·P₁}. Dann ist dim E ≤ 3. Denn u ↦ [b₀u] von K′ nach K^r/K″ ist nach (T8) surjektiv, sein Kern hat Dimension (9k + 8) − (9k + 7) = 1, und E ist das Urbild des höchstens zweidimensionalen Raums (K″·P₁)/K″.

[bewiesen] Für h ∈ N₀ und i = 1,2 setze u_i(h) = π(a_i h) − a_iπ(h) + c_i h. **Beide u_i haben Bild in demselben Raum E.** In der Tat gibt (D2) mit zweiter Komponente s_i(h) ∈ K′ die Identität

b₀u_i(h) = s_i(h) + 2c_iπ(h) − c_iκ(h),

denn π(h) = b₀h + κ(h). Hier ist c_iπ(h) = b_iπ(h) − a_i(b₀π(h)) ∈ K″ nach (T5). Weiter ist κ(h) ∈ K′ = J·P₁, also c_iκ(h) ∈ (c_iJ)·P₁ ⊆ K″·P₁. Da u_i(h) ∈ K′ nach (D2), folgt u_i(h) ∈ E. Das bestätigt den hier benötigten Teil aus Geminis Schritt 2, ohne eine Annahme über d₁.

### 2. Der Kegelschnitt auf dem Träger von V

[bewiesen] Nenne eine Faser T **aktiv**, wenn V|_T ≠ 0. Identifiziere ihren a-Punkt mit (1,a₁(T),a₂(T)) in der projektiven Ebene. Für jede Gerade L ist der Rang der Einschränkung von N₀ auf die aktiven Fasern auf L höchstens zwei. Denn Multiplikation mit der Gleichung L(a) ist auf V injektiv: Für v ≠ 0 in V ⊆ J sind v,a₁v,a₂v nach (T15) unabhängig. Also enthält der Kern der Einschränkung den s-dimensionalen Raum L(a)V ⊆ N₀.

[bewiesen] Es gibt mindestens zwei aktive Fasern, sonst wären a₁v und a₂v für jedes v ∈ V Vielfache von v. Für zwei verschiedene aktive Fasern T,T′ enthält die Einschränkung von N₀ = V·P₁ die direkte Summe der beiden Einzelbilder V|_T und V|_T′: Eine affine Linearform kann an den beiden Punkten die Werte 1,0 annehmen, eine andere die Werte 0,1. Die Gerade durch die beiden Punkte gibt nach dem vorigen Absatz Rang höchstens zwei. Somit hat V auf **jeder aktiven Faser Rang eins**. Dasselbe gilt für N₀, da P₁ auf jeder Faser skalar wirkt.

[bewiesen] Auf je t ≤ s verschiedenen aktiven Fasern hat V Einschränkungsrang t. Zum Beweis sei der Rang d < t. Der auf diesen Fasern verschwindende Unterraum V′ ⊆ V hat Dimension s − d > 0. Nach (T15) hat V′·P₁ Dimension mindestens s − d + 2. Er verschwindet ebenfalls dort; wegen dim N₀ = s + 2 hat N₀ also Einschränkungsrang höchstens d. Die Einschränkungsbilder von V und N₀ sind folglich gleich. Wegen N₀ = V·P₁ ist dieses gemeinsame Bild unter a₁,a₂ stabil. Es enthält damit jede seiner einzelnen Faserprojektionen: Für einen der t Punkte multipliziere die affinen Linearformen, die dort 1 und jeweils an einem der anderen Punkte 0 sind. Die t Einzelbilder sind eindimensional und haben disjunkte Träger. Damit ist d ≥ t, ein Widerspruch. Insbesondere liegen keine drei aktiven Punkte auf einer Geraden, da der Rang auf einer Geraden höchstens zwei ist.

[bewiesen] Es gibt mindestens 2s + 6 aktive Punkte. Denn explizit ist Θ(δ(h)) = −c₁h₀ − c₂h₁ − ωh₂ für h ∈ N₀³. Auf Y verschwinden alle Faktoren c₁,c₂,ω. Jede Ω treffende Faser liegt nach (FE) ganz in Ω und hat konstante α-Form, denn die Alternative „beide Rang eins“ ist dort unmöglich. Auf jeder solchen Faser liegt das Bild von Z also in N₀|_T und hat Rang höchstens eins, auf inaktiven Fasern Rang null. Die Summe dieser Ränge ist mindestens dim Z = 2s + 6.

[bewiesen] **Alle aktiven Punkte liegen auf einem gemeinsamen Kegelschnitt Q.** Wähle beliebige s − 2 aktive Punkte zum Weglassen. Der dort verschwindende Teil von V hat nach dem Rangsatz eine Basis v,w. Auf jedem übrigen aktiven Punkt verschwinden v,w nicht beide als Faserrestriktionen, da das Hinzufügen des Punktes den Einschränkungsrang um eins erhöht. Alle Produkte aus v,w mit P₁ liegen im dort, d. h. auf den *weggelassenen* Punkten, verschwindenden Teil von N₀; dieser hat Dimension höchstens (s + 2) − (s − 2) = 4. Es gibt daher zwei unabhängige Relationen

L(a)v + M(a)w = 0,     L′(a)v + M′(a)w = 0

mit homogenen Linearformen in drei Variablen (Auswertung bei a = (1,a₁,a₂)). In einer nichttrivialen Relation sind L,M unabhängig: Andernfalls würde eine nichtnullige Linearform einen nichtnulligen Vektor aus span{v,w} annullieren, entgegen (T15). Also sind L,M teilerfremd; wäre LM′ − L′M identisch null, so wäre L′ ein skalares Vielfaches von L und M′ dasselbe Vielfache von M. Die Determinante ist somit eine nichtnullige Quadrik. Sie verschwindet an allen übrigen aktiven Punkten, weil dort das Relationssystem eine nichtnullige Lösung hat.

[bewiesen] Zwei solche Auswahlen haben mindestens (2s + 6) − 2(s − 2) = 10 nicht weggelassene Punkte gemeinsam. Schon fünf davon bestimmen die Quadrik bis auf Skalierung: Die fünf Auswertungen auf dem sechsdimensionalen Raum der Quadriken sind unabhängig, denn das Produkt der Geraden durch zwei Paare der jeweils vier anderen Punkte trennt den fünften ab. Folglich erhält man stets dieselbe Quadrik Q bis auf Skalierung. Jeder aktive Punkt kann nicht weggelassen werden, liegt also auf Q. Diese Quadrik zerfällt auch über dem algebraischen Abschluss nicht in Geraden, da zwei Geraden höchstens vier der Punkte enthalten können. Insbesondere ist ihr Gradient an jedem aktiven Punkt ungleich null: Wäre er an einem solchen Punkt null, so wäre nach Koordinatenwechsel auf (1,0,0) wegen Q(1,0,0) = 0 die Quadrik binär in den letzten zwei Variablen und würde über dem Abschluss zerfallen.

### 3. Tangentialität mit höchstens neun Ausnahmen

[bewiesen] Setze a₀ = 1, c₀ = 0 und u₀ = 0. Schreibe Q(X) = Σ_ij A_ij X_i X_j, ohne Symmetriebedingung, und setze H = Σ_i (∂_i Q)(a)c_i. Auf der Vereinigung der aktiven Fasern hat H·V Einschränkungsrang höchstens neun. Denn für h ∈ V gilt Q(a)h = 0 überall. Da a_j h ∈ N₀ und a_i a_j h ∈ J, liefert zweimaliges Einsetzen der Definition von u die Formel

π(a_i a_j h) = a_i a_j π(h) − (a_i c_j + c_i a_j)h + a_i u_j(h) + u_i(a_j h).

Summiere mit A_ij. Links steht π(0) = 0; auf den aktiven Fasern verschwindet auch Q(a)π(h). Somit stimmt dort Hh mit der Summe der Fehlerterme überein. Diese liegt in E·P₁, von Dimension höchstens 3 dim E ≤ 9. Die Rechnung benutzt keine Division durch zwei.

[bewiesen] Sei nun k ≥ 4, also s > 9. Auf höchstens neun aktiven Ω-Fasern ist H ungleich null. Andernfalls wähle zehn solche Fasern: H ist dort jeweils konstant und nicht null nach (FE), also hat HV dort denselben Rang zehn wie V nach Abschnitt 2. Das widerspricht der Neunerschranke.

[bewiesen] Auf den übrigen aktiven Ω-Fasern ist der Vektor (ω,−c₂,c₁) ein skalares Vielfaches von grad Q(a). Tatsächlich annulliert der Gradient a nach der Euler-Identität a·grad Q(a) = 2Q(a) = 0 und ebenso b = b₀a + (0,c₁,c₂) wegen H = 0. Da a,b unabhängig sind, ist ihr gemeinsamer Annullator eindimensional, erzeugt durch (ω,−c₂,c₁); der Gradient ist nach Abschnitt 2 nicht null.

[bewiesen] Auf diesen Fasern liegt folglich die Einschränkung von Z in der Einschränkung von N₀·P₁, multipliziert mit **einem festen faserweisen Skalarfaktor**: In der Formel für Θ(δ(h)) werden die drei Multiplikatoren durch denselben Faktor mal die entsprechend vorzeichenbehafteten und permutierten Komponenten von grad Q(a) ersetzt. Diese Komponenten sind Linearformen in a. Nun ist dim(N₀·P₁) ≤ s + 6: Ergänze V in N₀ um zwei Basisvektoren; über V·P₁ = N₀ hinaus kommen höchstens deren vier Produkte mit a₁,a₂ hinzu. Jede der höchstens neun Ausnahmefasern trägt höchstens Rang eins zu Z bei, alle anderen Koordinaten außerhalb der aktiven Ω-Fasern Rang null. Insgesamt also

2s + 6 = dim Z ≤ (s + 6) + 9,

im Widerspruch zu s > 9. Damit ist (a) für große k entschieden; der Operator Ψ aus (★), (FB) und die höheren Stufen von 𝒜·x* werden nicht benötigt.

[bewiesen] **Gegenprobe.** Für die genannten Verfahren der Länge 5m ist V = 0. Insbesondere greift weder die Konstruktion durch Weglassen von s − 2 aktiven Punkten noch der Schluss für s > 9. Die Schranke η ≤ 34 benutzt für kleine k ausdrücklich die Dimensionen dieses Restfalls und ist keine allgemeine Schranke durch d.
