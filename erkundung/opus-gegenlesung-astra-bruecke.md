Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Astra-Brücke – Rückkehr in einer Zeilenebene“, §§1–4

Gegenlesung von `erkundung/codex-astra-bruecke.md` nach dem Auftrag `erkundung/auftrag-opus-gegenlesung-astra-bruecke.md`. Im Folgenden heißt die Datei kurz „Bericht“. Die Marken „hergeleitet“, „übernommen“ und „offen“ sagen, woher eine Aussage kommt. Sie sagen nicht, dass sie stimmt. Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls.

## 0. Urteile

**Gesamturteil: §§1–4 tragen.** Ich habe in keinem der vier Prüfpunkte eine Lücke gefunden. Die Injektion (2), die Schranke (3), die Kette c₁ ≤ g ≤ 2b₂, die Identitäten (4), der Teilbarkeitsschluss, die Behauptung, (5), die Kette (6) und die beiden Folgerungen rechne ich nach. Vier Stellen sind im Bericht knapp. Ich schreibe sie als Präzisierungen P1 bis P4 aus. Keine davon ändert eine Aussage.

- **Prüfpunkt 1 (§2): stimmt.** Erste Lücke: keine. Präzisierung P1 betrifft die Bemerkung zu Produkten mit linkem Nullfaktor (§2 unten).
- **Prüfpunkt 2 (§3): stimmt.** Erste Lücke: keine. P2 betrifft die Reihenfolge der dualen Koordinaten in J, P3 die Generizität der drei Schnitte (§3 unten).
- **Prüfpunkt 3 (§4): stimmt, mit einer Bemerkung zur Herkunft.** Die drei übernommenen Eingänge sind wörtlich Teile von (BUD). Erste Lücke im Bericht: keine. Zur Herkunft: Von den drei Eingängen hat die Opus-Gegenlesung nur rk G_x ≤ τ + κ nachvollzogen. κ ≤ τ hat sie nur nachgelesen. Ich rechne es hier nach (P4). τ + κ ≤ 6e hängt an Yangs Lemmata 10 und 11, die in der Kette niemand gelesen hat. (6) hat damit genau die offene Abhängigkeit von (ZW), keine zusätzliche (§4 unten).
- **Prüfpunkt 4: Einordnung.** Nein, die abgeschwächte Brücke ist nicht schwächer als die Steigungsaussage. Fables Schluss aus §6.3 gilt wörtlich auch hier: Aus r ≥ (6 + ε)m folgt b₂ ≤ 2m ≤ (2/ε)e, also gilt die Brücke dann sogar mit δ′ = 0. Damit ist jede Fassung „es gibt C mit b₂ ≤ Ce + δ′m“ mit festem δ′ < 1/6 zur Steigungsaussage gleichwertig. Schwächer ist sie nur gegenüber (BR) bei festen Konstanten. Ihr Gewinn ist quantitativ: Ein Gegenbeispiel zur Steigung bräuchte jetzt b₂ ≥ m/6 − O(e) statt m/36 − O(e).

**Rechnung.** Ein Rechenblock von unter zehn Sekunden (§6). Er bestätigt (1), (2), (3), c₁ ≤ g ≤ 2b₂, die Behauptung, (5) und bei n = 4 die Eingänge und (6) an 117 Zuständen. Bei n = 4 war in allen Zuständen s = 0. Dort sind §3 und (6) nur trivial berührt.

## 1. Lesestand und Gelesenes

**übernommen (Quelle: Git).** Der erste Commit auf der Hauptlinie von `main`, der den Auftrag enthält, ist `3470b588802b4a4b493327ef830d080ca7c4b83a` (Merge von #1275). Angelegt wurde der Auftrag im Zweigcommit `133577356b026bfa39fb873811be94a816fe445f`. Dieser Merge war beim Start die Spitze von `main`, und auf ihm habe ich gelesen. Vor dem Schreiben stand `main` auf `127e4ea` (Merge von #1276). Dazwischen haben sich nur `LOG.md`, `erkundung/begleitchat-uebergabe.md` und `erkundung/n2n/auftrag-antigravity-kette-4210.md` geändert. Diese drei Dateien habe ich nicht gelesen. Der Zweig dieses Berichts setzt auf `127e4ea` auf. Blobs der gelesenen Dateien:

- `erkundung/codex-astra-bruecke.md`: `83da0c6e`
- `erkundung/auftrag-opus-gegenlesung-astra-bruecke.md`: `8e6480c5`
- `erkundung/n2n/chatgpt-moonshot-steigung-n4.md`: `cf93420f`
- `erkundung/n2n/opus-gegenlesung-steigung-n4.md`: `ed7750d5`
- `erkundung/fable-bruecke-schnitte.md`: `b555ae76`
- `erkundung/n2n/chatgpt-produktvariante.md`: `8a318b4c`

**Gelesen.** `CLAUDE.md` und der Auftrag. Den Bericht habe ich ganz gelesen, gegengelesen nur §§1–4. Von der Moonshot-Steigung habe ich §§0–2 gelesen, von der Opus-Gegenlesung §§0–2 und §5. Fables Bericht habe ich ganz gelesen, Schwerpunkt §§2–3 und §6. Von der Produktvariante habe ich §1.1 und §§2.1–2.5 gelesen, als Herkunft von (BUD). Für die Rechnung kamen `erkundung/bruecke-programme/` (`LIESMICH.md`, `bewegung.py`, `flipwalk.py`) und `erkundung/innere-dimension-drei-programme/schnitt.py` dazu, von denen ich nur Hilfsfunktionen benutze. `versuche/` habe ich nicht gelesen, denn ich beginne keinen eigenen Ansatz.

**Rahmen.** Keine Fremdmodelle, keine Subagenten, kein Lean. Im Projektgedächtnis steht aus dieser Sitzung nichts, und dort wurde mir nichts eingeblendet. Bezeichnungen wie im Bericht. Insbesondere ist Φ(ω) die Matrix mit j-ter Zeile (L_j ⊗ B_j)(ω), (G) lautet W·Φ(ω) = tr(ω)·id, und es gilt 𝔏 = ⋂_{tr ω = 0} ker Φ(ω).

## 2. Prüfpunkt 1: §2 des Berichts

**hergeleitet. Die Identitäten (1).** Mit der Dualität p(v) = p′(v′) = 0, p(v′) = p′(v) = 1 haben p⊗v, p′⊗v, p⊗v′, p′⊗v′ die Spuren 0, 1, 1, 0. Die j-te Zeile von Φ(p⊗v) auf x_i⊗y ist L_j(p)(x_i)·B_j(v)(y) = u_j·(A_i)_j·B(y)_j. Also ist Φ(p⊗v)(x_i⊗y) = diag(u)·A_iB(y). Ebenso ist Φ(p′⊗v)(x_i⊗y) = diag(u)·C_iB(y), Φ(p⊗v′)(x_i⊗y) = diag(u)·A_iT(y) und Φ(p′⊗v′)(x_i⊗y) = diag(u)·C_iT(y). Mit (G) und U = W·diag(u) folgen die vier Gleichungen in (1). **(1) stimmt.** Aus der zweiten Gleichung mit i = 0 folgt, dass B injektiv ist. Mit allen i folgt, dass U surjektiv ist. Also ist dim H = r − nm. Die erste Gleichung mit i = 0 gibt B(Y) ⊂ H, wegen A_0 = 1.

**hergeleitet. Injektion (2).** Für y ∈ D_1 ist U(C_0B(y) − T(y)) = x_0⊗y − U A_0T(y) = x_0⊗y − x_0⊗y = 0, also liegt die Differenz in H. Die Abbildung h ↦ UA_1h ist auf ganz K^r erklärt. Sie verschwindet auf B(Y) nach der ersten Gleichung mit i = 1 und ist daher auf H/B(Y) wohldefiniert. Weil die Diagonalmatrizen kommutieren, gilt A_1C_0B(y) = C_0A_1B(y) = C_0B(E_1y). Damit wird die Klasse von y auf x_0⊗E_1y − x_1⊗y abgebildet. Da x_0, x_1 linear unabhängig sind, ist X⊗Y = x_0⊗Y ⊕ x_1⊗Y ⊕ (Rest). Die x_1-Komponente ist −y, und auch in Charakteristik zwei folgt aus −y = 0, dass y = 0. Also ist (2) injektiv. **(2) stimmt.** Das beantwortet die erste Prüfstelle aus dem Schlusssatz des Berichts, die Faktorisierung über den Quotienten.

**hergeleitet. Schranke (3).** dim H/B(Y) = (r − nm) − m = r − (n+1)m, und D ⊂ D_1 nach Definition. **(3) stimmt**, für jedes n ≥ 2.

**hergeleitet. Folgerung bei n = 2.** Es ist ker Φ(p⊗v) = {x_0⊗y_0 + x_1⊗y_1 : B(y_0) + A_1B(y_1) = 0}. Aus der Gleichung folgt A_1B(y_1) ∈ B(Y), also y_1 ∈ D_1 = D (bei n = 2 gibt es nur die Richtung x_1), und y_0 = −E_1y_1, weil B injektiv ist. Die Abbildung ℓ: D → ker Φ(p⊗v) ist also bijektiv, und s = 2m − ρ_R. Weiter ist b₂ = rk(Φ(ω′)|ker Φ(ω)) ≤ dim ker Φ(ω) = s. Mit (3) gilt also b₂ ≤ s ≤ r − 3m. Aus ρ_R = dim P ≤ dim H = r − 2m folgt s ≥ 4m − r, zusammen also r ≥ ⌈7m/2⌉. Gebraucht werden nur die ersten drei Gleichungen von (1), wie der Bericht sagt. **Die Folgerung b₂ ≤ r − 3m stimmt.**

**Präzisierung P1.** Nach §1 des Berichts dürfen Produkte mit linkem Nullfaktor entfallen. Das ist richtig, aber man muss sagen, wofür s dann steht. Für ein solches Produkt ist u_j = 0, und A_i, C_i, D sind für die ursprüngliche Zerlegung gar nicht erklärt. Die Zeile j von Φ(ω) ist für jedes ω null. Streichen lässt also ρ_R, b₂, 𝔏 und ker Φ(ω) unverändert und senkt r. Gemeint ist s der bereinigten Zerlegung. Bei n = 2 ist das wegen s = 2m − ρ_R ohnehin eine Größe der ursprünglichen Zerlegung. Ein rechter Nullfaktor bei L_j ≠ 0 stört nirgends, dort sind B(y)_j = T(y)_j = 0.

## 3. Prüfpunkt 2: §3 des Berichts

**hergeleitet. c₁ ≤ g.** Weil p⊗v spurfrei ist, gilt 𝔏 ⊂ ker Φ(p⊗v). Für y ∈ D ist Φ(p⊗v)ℓ(y) = diag(u)(A_1B(y) − B(E_1y)) = 0. Die Abbildung ℓ ist injektiv, denn ihre x_1-Komponente ist y. Also ist c₁ = dim ℓ(D) − dim(ℓ(D) ∩ 𝔏) = dim((ℓ(D) + 𝔏)/𝔏) ≤ dim(ker Φ(p⊗v)/𝔏) = nm − ρ_R − dim 𝔏 = g. **Stimmt.**

**hergeleitet. g ≤ 2b₂, auch in Charakteristik zwei.** Die Matrizen H = E_11 − E_22, E_12 und E_21 bilden in jeder Charakteristik eine Basis der spurfreien 2×2-Matrizen. In Charakteristik zwei ist H die Einheitsmatrix, die dort spurfrei ist. Die Schnitte sind Ω_z = (1, z)ᵀ(z, −1) = z·H − E_12 + z²·E_21. Die Koeffizientenmatrix zu drei Werten z_1, z_2, z_3 hat bis auf Vorzeichen die Vandermonde-Determinante (z_2 − z_1)(z_3 − z_1)(z_3 − z_2). Sind die Werte paarweise verschieden, spannen Ω_{z_1}, Ω_{z_2}, Ω_{z_3} den spurfreien Raum. Wegen der Linearität von Φ gilt dann 𝔏 = ⋂_k ker Φ(Ω_{z_k}). Jeder der beiden weiteren Schnitte senkt die Dimension in ker Φ(Ω_{z_1}) um rk(Φ(Ω_{z_k})|ker Φ(Ω_{z_1})). Das ist (20) der Moonshot-Steigung und (U1) bei Fable mit q = 2. **Stimmt.**

**Präzisierung P3.** Damit beide Ränge gleich b₂ sind, muss der Basisschnitt selbst generisch sein, und z_2, z_3 müssen über dem Körper des Basisschnitts unabhängig transzendent sein. Dann führt Umbenennen von z_2 in z_3 die eine Rangbedingung in die andere über, genau wie in Opus-Gegenlesung Steigung §2.1. Der Basisschnitt des Berichts ist generisch gewählt, also ist das erfüllt.

**hergeleitet. Die Identitäten (4).** Es sei h = a·p + b·p′ und Jh = −b·v′ + a·v. Dann ist

  h(Jh) = −ab·p(v′) + a²·p(v) − b²·p′(v′) + ab·p′(v) = −ab + 0 − 0 + ab = 0.

Also ist h⊗Jh für jedes h spurfrei, und J(p) = v. Die j-te Zeile von Φ(h⊗Jh) auf x⊗y ist L_j(h)(x)·B_j(Jh)(y). Für ζ = x_1⊗y_0 − x_0⊗y_1 ∈ 𝔏 gilt also a_1f_0 − a_0f_1 = 0 für jedes h. Ebenso gilt für ζ = x_1⊗y_1 − x_0⊗y_2 die Gleichung a_1f_1 = a_0f_2. Multipliziert man die erste mit a_1 und setzt die zweite ein, erhält man a_1²f_0 = a_0a_1f_1 = a_0²f_2. **(4) stimmt.**

**Präzisierung P2.** Die Rechnung hängt von der Reihenfolge der Koordinaten ab. Liest man (a, b) in V bezüglich (v, v′), so wird h(Jh) = a² − b², und h⊗Jh ist nicht spurfrei. Der Bericht schreibt „duale Basen p,p′ und v′,v“ und legt damit die richtige Reihenfolge fest. Er sollte die Eigenschaft h(Jh) = 0 ausdrücklich nennen, denn nur sie wird benutzt.

**hergeleitet. Frische Variable.** 𝔏 ist ein Durchschnitt von Kernen von Matrizen über K und hängt von keinem Schnitt ab. Für jede Körpererweiterung L/K ist 𝔏_L = 𝔏 ⊗ L. Die y_k liegen über K(p, x_0, x_1, …), ℓ(y_0) und ℓ(y_1) liegen in 𝔏 über diesem Körper. Für jedes spurfreie ω über einer weiteren Erweiterung gilt Φ(ω)ℓ(y_k) = 0, insbesondere für h⊗Jh mit h transzendent über K(p, x, …). Daher ist (4) eine Identität im Polynomring über K(p, x, …) in den Koordinaten (a, b) von h, und die y_k sind dort Konstanten. Hier liegt der Unterschied zu Moonshot §2.2: Dort musste man D_* über k definieren, weil die Kurvenvariable z zugleich den Basisschnitt trug. Der Bericht vermeidet das, weil der Schnitt, an dem die Syzygie ausgewertet wird, nicht der Basisschnitt sein muss. **Damit ist die zweite Prüfstelle aus dem Schlusssatz des Berichts beantwortet, die Unabhängigkeit der frischen Variablen in (4).**

**hergeleitet. Teilbarkeit bei Rang zwei.** Es ist a_i(h) = h(L_j^∨x_i) mit der dualen Abbildung L_j^∨: X → V. Hat L_j Rang zwei, so ist L_j^∨ surjektiv, und die Bilder von x_0 und x_1 sind auf einer nichtleeren offenen Menge von Paaren (x_0, x_1) linear unabhängig. Das gilt für die endlich vielen j zugleich und zusammen mit u_j ≠ 0. Zwei unabhängige Linearformen in zwei Variablen sind nicht assoziierte Primelemente im faktoriellen Ring K(…)[a, b], in jeder Charakteristik. Aus a_1²f_0 = a_0²f_2 folgt a_0² | f_0. Weil f_0 höchstens Grad eins hat, ist f_0 = 0. Da J bijektiv ist, gilt B_j(w)(y) = 0 für alle w ∈ V, insbesondere B(y)_j = 0. Die erste Identität allein gäbe nur f_0 ∈ K·a_0, das ist die Teilbarkeit aus Moonshot §2.2. Erst die zweite Rückkehr tötet den Faktor, entsprechend γ_t(y) = 0 dort. **Stimmt.**

**hergeleitet. Rang eins.** Es ist L_j(h)(x) = h(w_j)·ξ_j(x). Dann gilt u_j = p(w_j)ξ_j(x_0), (A_1)_j = ξ_j(x_1)/ξ_j(x_0) und (C_i)_j = p′(w_j)ξ_j(x_i)/u_j. Daraus folgt (A_1C_0)_j = p′(w_j)ξ_j(x_1)/u_j = (C_1)_j. Rang null ist wegen u_j ≠ 0 ausgeschlossen. **Stimmt.**

**hergeleitet. Schluss der Behauptung.** Koordinatenweise ist (C_1 − A_1C_0)⊙B(y) = 0. Mit (1) gilt U C_1B(y) = x_1⊗y und U A_1C_0B(y) = U C_0B(E_1y) = x_0⊗E_1y, also x_1⊗y = x_0⊗E_1y und damit y = 0. Gebraucht werden y ∈ D′ und E_1y ∈ D′ ⊂ D. Das Zweite ist nötig, damit y_2 = E_1y_1 erklärt ist. Die vierte Gleichung von (1) kommt nicht vor. **Die Behauptung stimmt**, für jedes n ≥ 2.

**hergeleitet. (5).** Nach der Behauptung ist φ: D′ → Y/D′, y ↦ E_1y mod D′ injektiv, hat also Rang s − c₁. Die Projektion π: Y/D′ → Y/D hat den Kern D/D′ der Dimension c₁. Daher gilt rk G_1 ≥ rk(G_1|D′) = rk(π∘φ) ≥ s − 2c₁. Mit rk G_1 ≤ dim Y/D = m − s folgt 2s ≤ m + 2c₁ ≤ m + 2g. **(5) stimmt.** Die Messvorschrift für c₁ am Ende von §3 stimmt ebenfalls, denn ℓ(D) ∩ 𝔏 = ℓ(D) ∩ ker Φ(Ω_{z_2}) ∩ ker Φ(Ω_{z_3}).

## 4. Prüfpunkt 3: §4 des Berichts

**hergeleitet. Gleiche Größen.** Der generische Schnitt p des Berichts entspricht dem Schnitt z der Moonshot-Texte, und u = L(p)(x_0) entspricht a_z(x_0). Dann sind A_x = q_x, B = b_z, D, s, E_x und G_x = E_x mod D dieselben Objekte. Weil B(Y) ⊂ P und dim P = ρ_R ist, gilt l = dim(P/B(Y)) = ρ_R − m, wie im Bericht. ρ, τ = 3ρ − l und κ = m − s − ρ stimmen mit Moonshot §1 überein.

**hergeleitet. Abgleich mit (BUD).** (BUD) enthält rk G_x ≤ τ + κ, 0 ≤ κ ≤ min(2δ, τ) und τ + κ ≤ 6e. Die drei Eingänge des Berichts sind diese Ungleichungen, die mittlere ohne 2δ. **Sie stimmen mit (BUD) überein.**

**übernommen (Quelle: Opus-Gegenlesung Steigung §2.4 und §5).** Zur Herkunft der drei Eingänge:

- rk G_x ≤ τ + κ gilt für jedes x ∉ Fx_0. Opus hat das nachvollzogen (Produktvariante (14)). Das generische x_1 des Berichts liegt nicht in Fx_0. Dass G_1 und c₁ dieselbe Richtung x_1 benutzen, ist also unbedenklich. Damit ist die dritte Prüfstelle aus dem Schlusssatz des Berichts beantwortet.
- κ ≤ τ und τ + κ ≤ 6e hat Opus nur nachgelesen und nicht neu gegengelesen.

**hergeleitet. Präzisierung P4, κ ≤ τ und κ ≤ 2δ.** Ich rechne Produktvariante §2.5 nach. Es sei x_1 eine Richtung mit rk F_1 = ρ, und x_1, x_2, x_3 ergänze x_0 zu einer Basis. Setze I_i = im F_i und G = (F_1, F_2, F_3): Y → I_1 ⊕ I_2 ⊕ I_3 (äußere direkte Summe). Dann ist ker G = D, also rk G = m − s = ρ + κ. Die Summenabbildung Σ hat das Bild I_1 + I_2 + I_3 = im L der Dimension l, also ist dim ker Σ = Σ dim I_i − l ≤ 3ρ − l = τ. ΣG = F_{x_1+x_2+x_3} hat Rang höchstens ρ, also ist dim(ker Σ ∩ im G) ≥ κ. Zusammen gilt κ ≤ τ. Für κ ≤ 2δ: N → Q², y ↦ (F_2y, F_3y) mit N = ker F_1 hat den Kern D, und das Bild liegt in F_2(N) ⊕ F_3(N), wobei jeder Summand im δ-dimensionalen Raum Σ_{i≥2}F_i(N) liegt. **Beide Ungleichungen stimmen.** Ebenso folgt τ + κ ≤ 6e aus τ + 2δ ≤ 6e.

**offen (für die Kette, nicht für den Bericht).** τ + 2δ ≤ 6e ist (11) der Produktvariante. Es folgt aus (3) und (4) dort mit n = 4, also aus 3e ≥ h − l ≥ τ/2 + δ. Diese Rechnung stimmt. Ihre Eingänge sind aber Yangs Lemma 10 und Yangs Lemma 11 (in der Sternschranke), und die hat weder die Opus-Gegenlesung noch diese Lesung gelesen. Die Produktvariante ist außerdem für minimale Zerlegungen über F_q formuliert. Die Übertragung auf beliebige Körper und Zerlegungen ohne Nullfaktoren stammt aus der Moonshot-Steigung. Opus hat sie nur für (14) bestätigt. (6) hat damit genau die offene Abhängigkeit von (ZW), keine zusätzliche. Der Bericht markiert die Eingänge richtig als übernommen und formuliert §4 bedingt.

**hergeleitet. Wahl von x_0.** Der Bericht verlangt drei Dinge zugleich von x_0: u_j ≠ 0 für alle j, die Wahl aus der Produktvariante (dort genügt jedes voll getragene x_0, §1.1) und für jedes j vom Rang zwei die Unabhängigkeit der Bilder von x_0 und x_1. Das sind endlich viele offene Bedingungen, die nicht leer sind. Über einem unendlichen Körper sind sie zugleich erfüllbar.

**hergeleitet. 2m ≤ e + τ + 3κ + 3s.** Aus κ = m − s − ρ und 3ρ = τ + l folgt 3s = 3m − l − τ − 3κ. Das ist eine reine Umformung der Definitionen. Mit l = ρ_R − m ≤ (r − 4m) − m = m + e folgt die Ungleichung. **Stimmt, wie im Bericht angegeben.**

**hergeleitet. Kette (6).** Aus (5) und rk G_1 ≤ τ + κ folgt 3s ≤ 3τ + 3κ + 6c₁. Also ist 2m ≤ e + 4τ + 6κ + 6c₁. Wegen κ ≤ τ ist 4τ + 6κ ≤ 5(τ + κ), und wegen τ + κ ≤ 6e ist das ≤ 30e. Also gilt 2m ≤ 31e + 6c₁ ≤ 31e + 6g ≤ 31e + 12b₂. κ ≥ 0 wird nicht gebraucht. **(6) stimmt.**

**hergeleitet. Folgerungen.** Aus b₂ ≤ Ce + δ′m folgt 2m ≤ (31 + 12C)e + 12δ′m, also e ≥ (2 − 12δ′)m/(31 + 12C). Für δ′ < 1/6 ist das eine positive Steigung. Aus c₁ ≤ Ce + αm folgt e ≥ (2 − 6α)m/(31 + 6C), positiv für α < 1/3. Bei e = o(m) folgt c₁ ≥ m/3 − 31e/6 und b₂ ≥ m/6 − 31e/12. Zum Vergleich gab (ZW) nur b_mov ≥ m/36 − 67e/72. **Die Folgerungen stimmen.** Für δ′ = 0 lautet die Steigung 6 + 2/(31 + 12C) statt 6 + 2/(67 + 72C) aus (ZW).

## 5. Prüfpunkt 4: Einordnung

**hergeleitet.** Die abgeschwächte Brücke ist nicht schwächer als die Steigungsaussage. Fables Argument aus §6.3 überträgt sich wörtlich: Aus r ≥ (6 + ε)m folgt e ≥ εm und b₂ ≤ min(ρ_R, 4m − ρ_R) ≤ 2m ≤ (2/ε)e. Die Brücke gilt dann also schon mit δ′ = 0, und umgekehrt gibt (6) die Steigung. Jede Fassung „es gibt C, so dass b₂ ≤ Ce + δ′m für alle Zerlegungen gilt“ mit festem δ′ < 1/6 ist deshalb zur Steigungsaussage gleichwertig. Schwächer ist sie nur gegenüber (BR) mit festen Konstanten. Ihr Gewinn ist quantitativ. Ein Gegenbeispiel zur Steigung bräuchte entlang e = o(m) jetzt b₂ ≥ m/6 − O(e) statt m/36 − O(e), oder c₁ ≥ m/3 − O(e) in einer einzigen generischen Richtung. Fables Einordnung „eine Lokalisierung, kein Zwischenlemma“ gilt also auch für die abgeschwächte Fassung.

## 6. Rechnung

**Rechnung, kein Beweis.** Ein Block, etwa 8 Sekunden. Alle Ränge sind modulo P = 2³¹ − 1 an Zufallspunkten gerechnet, mit zwei Keimen, die dieselben Werte geben müssen. Das Programm steht im Anhang und benutzt die Hilfsfunktionen aus `schnitt.py` und `flipwalk.py`.

**Eingaben.** Strassens Zerlegung von ⟨2,2,2⟩ und die Standardzerlegungen, von mir eingetippt und gegen die Brent-Gleichungen gerechnet. Daraus direkte Summen: ⟨2,2,m⟩ für m = 2 bis 5 in Länge ⌈7m/2⌉, ⟨4,2,2⟩, ⟨4,2,3⟩ und ⟨4,2,4⟩. Aus dem Repo kommen `verfahren/4x2x4-r26-s001.json` sowie die Lagen ⟨3,2,m⟩ von `verfahren/3x2x{5,6}-r*-hk71.json`. Dazu kommt ⟨4,2,m⟩ = hk71 ⊕ ⟨1,2,m⟩ für m = 5, 6, 7. Auf jede Eingabe wurden 0, 1, 2, 3 oder 5 Störpaare gesetzt, mit `add_junk` aus `flipwalk.py`, gefolgt von 60 Flips. Keine Katalogdateien.

**Geprüft je Zustand.** Die vier Gleichungen (1) für jedes i. Dass (2) in H landet und modulo B(Y) injektiv ist. s ≤ dim D_1 ≤ r − (n+1)m. c₁ ≤ g ≤ 2b₂. Die Behauptung, als dim{y ∈ D′ : E_1y ∈ D′} = 0. s ≤ rk G_1 + 2c₁ und 2s ≤ m + 2g. Bei n = 2 zusätzlich b₂ ≤ s = 2m − ρ_R ≤ r − 3m und s ≥ 4m − r. Bei n = 4 zusätzlich rk G_1 ≤ τ + κ, 0 ≤ κ ≤ τ, τ + κ ≤ 6e und jede Stufe der Kette (6). ρ ist dabei als Maximum über drei Zufallsrichtungen geschätzt.

**Befund.** Alle 117 Zustände bestehen alle Prüfungen (36 mit n = 2, 18 mit n = 3, 63 mit n = 4). b₂ > 0 kommt in 48 Zuständen vor, c₁ > 0 in 4, alle mit n = 2. Nicht trivial berührt ist die Behauptung (D′ ≠ 0) in 5 Zuständen: den vier ⟨2,2,m⟩-Zerlegungen ohne Störpaare, mit s = 1 oder 2 und D′ = D, und hk71 in der Lage ⟨3,2,5⟩. In den Zerlegungen der Länge ⌈7m/2⌉ gilt s = ⌊m/2⌋ = dim 𝔏 und b₂ = 0. Dort ist 4m − r ≤ s in allen vier Fällen scharf, s ≤ r − 3m bei m = 2 und m = 4.

**Grenze der Rechnung.** In allen Zuständen mit n = 4 ist s = 0. Dort sind die Behauptung und die Kette (6) nur trivial getestet, ebenso die Eingänge mit κ = 0. Die Beispiele liegen weit außerhalb von e = o(m). Wie in V-Q2 und V-M3 festgehalten, sagen sie nichts über den Bereich, in dem die Aussage gebraucht wird.

## 7. Grenzen dieser Lesung

- Eine Sitzung, ein Modell. Gegengelesen habe ich §§1–4 des Berichts. §0 nur, soweit es §§1–4 zusammenfasst. §5 (Abgleich mit den Ausgaben) und §6 nicht, außer den drei Prüfstellen im Schlusssatz, die ich in §§2–4 beantworte.
- Yangs Lemmata 10 und 11 sowie die Sternschranke (4) der Produktvariante habe ich nicht gelesen. Siehe den offenen Punkt in §4.
- Die ⌈7m/2⌉-Folgerung in §2 habe ich nachgerechnet. Mit der Literatur habe ich sie nicht abgeglichen. Der Bericht erhebt dort keinen Neuheitsanspruch.

## Anhang: Programm

Aufruf vom Wurzelverzeichnis des Repos: `python3 -I astra_check.py`. Ausgabe je Zustand: `n m r e rhoR b2 L g s D1 c1 rkG1 rho l tau kap | ok`. Letzte Zeile `ALL OK`.

```python
#!/usr/bin/env python3
"""Numerical sample (Opus cross-reading, outside the stages, unverified) for codex-astra-bruecke.md §§2-4 (inner dimension 2). Ranks mod P at random points."""
import os, sys
import numpy as np
R = 'erkundung'                                   # run from the repository root
sys.path.insert(0, R + '/innere-dimension-drei-programme'); sys.path.insert(0, R + '/bruecke-programme')
from schnitt import P, modmat, rank, nullspace, load, orientations, brent_ok
from flipwalk import moves, flip, add_junk

def inv(a): return pow(int(a) % P, P - 2, P)
def rnd(rng, *s): return rng.integers(1, P, size=s, dtype=np.int64)
def mul(a, b): return modmat(a, b)

def phi(u, v, Om):            # r x nm, row t = u_t Om v_t flattened (index i*m+c)
    r = u.shape[0]
    return np.array([mul(mul(u[t], Om), v[t]).reshape(-1) for t in range(r)]) % P

def kron(x, y): return (x[:, None] * y[None, :] % P).reshape(-1)

def analyse(n, m, u, v, w, seed):
    rng = np.random.default_rng(seed)
    r = u.shape[0]; q = 2
    al = rnd(rng, 2); be = nullspace(al.reshape(1, 2))[:, 0]          # base cut: beta.alpha = 0
    bp = rnd(rng, 2); bp = bp * inv(int(mul(bp.reshape(1,2), al.reshape(2,1))[0,0])) % P               # beta'.alpha = 1
    M = np.array([be, bp]) % P                                           # alpha' : be.a'=1, bp.a'=0
    det = int((M[0, 0] * M[1, 1] % P - M[0, 1] * M[1, 0] % P) % P); di = inv(det)
    Minv = np.array([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]]) % P * di % P
    ap = Minv[:, 0] % P                                                  # M ap = (1,0)
    X = rnd(rng, n, n)                                                   # generic basis x_0..x_{n-1} (columns)
    W = np.array([w[t].reshape(-1) for t in range(r)]).T % P            # nm x r
    La = np.array([mul(X.T, mul(u[t], al.reshape(2,1)))[:, 0] for t in range(r)])   # r x n
    Lap = np.array([mul(X.T, mul(u[t], ap.reshape(2,1)))[:, 0] for t in range(r)])
    uu = La[:, 0] % P
    assert all(uu != 0)
    ui = np.array([inv(x) for x in uu])
    A = [La[:, i] * ui % P for i in range(n)]; C = [Lap[:, i] * ui % P for i in range(n)]
    B = np.array([mul(be.reshape(1,2), v[t])[0] for t in range(r)])                    # r x m
    T = np.array([mul(bp.reshape(1,2), v[t])[0] for t in range(r)])
    U = W * uu[None, :] % P
    # identities (1)
    assert mul(be.reshape(1, 2), ap.reshape(2, 1))[0, 0] == 1 and not mul(bp.reshape(1, 2), ap.reshape(2, 1)).any()
    for i in range(n):
        Ei = np.zeros((n * m, m), dtype=np.int64)
        for c in range(m): Ei[:, c] = kron(X[:, i], np.eye(m, dtype=np.int64)[c])
        assert not mul(U, A[i][:, None] * B % P).any()
        assert np.array_equal(mul(U, C[i][:, None] * B % P), Ei)
        assert np.array_equal(mul(U, A[i][:, None] * T % P), Ei)
        assert not mul(U, C[i][:, None] * T % P).any()
    def ret(idx):      # basis of {y : A_i B y in B(Y) for i in idx} and E_i on it
        if not idx: return np.eye(m, dtype=np.int64), {}
        k = len(idx)
        Mt = np.zeros((k * r, m + k * m), dtype=np.int64)
        for a, i in enumerate(idx):
            Mt[a * r:(a + 1) * r, :m] = A[i][:, None] * B % P
            Mt[a * r:(a + 1) * r, m + a * m:m + (a + 1) * m] = (-B) % P
        N = nullspace(Mt)
        return N[:m], {i: N[m + a * m:m + (a + 1) * m] for a, i in enumerate(idx)}
    D1, _ = ret([1]); d1 = D1.shape[1]
    D, E = ret(list(range(1, n))); s = D.shape[1]
    E1 = E[1]
    # injectivity of (2) into H / B(Y)
    img = (C[0][:, None] * mul(B, D1) - mul(T, D1)) % P
    assert not mul(U, img).any()
    inj = rank(np.hstack([B, img])) - m == d1
    rhoR = rank(phi(u, v, np.outer(al, be) % P))
    al2 = rnd(rng, 2); be2 = nullspace(al2.reshape(1, 2))[:, 0]
    b2 = rank(np.vstack([phi(u, v, np.outer(al, be) % P), phi(u, v, np.outer(al2, be2) % P)])) - rhoR
    sl = [np.array([[0, 1], [0, 0]]), np.array([[0, 0], [1, 0]]), np.array([[1, 0], [0, P - 1]])]
    Sl = np.vstack([phi(u, v, Om) for Om in sl])
    Ldim = n * m - rank(Sl); g = n * m - rhoR - Ldim
    ell = np.array([(kron(X[:, 1], D[:, k]) - kron(X[:, 0], E1[:, k])) % P for k in range(s)]).T if s else np.zeros((n * m, 0), dtype=np.int64)
    Dp = mul(D, nullspace(mul(Sl, ell))) if s else D                 # D' in Y-coordinates
    c1 = s - Dp.shape[1]
    # claim: {y in D' : E1 y in D'} = 0.  y = D gamma with gamma in coords of D'
    if s and Dp.shape[1]:
        cD = nullspace(mul(Sl, ell))                                    # coords of D' in D
        E1Dp = mul(E1, cD)                                              # E1 y for y in D'
        Mt = np.hstack([E1Dp, (-Dp) % P])
        claim = nullspace(Mt).shape[1] == 0
    else:
        claim = True
    rkG1 = rank(np.hstack([D, E1])) - s if s else 0
    def Fr(x):  # rank of y -> A_x B y mod B(Y)
        Ax = mul(np.array(A).T, x.reshape(n,1))[:, 0]
        return rank(np.hstack([B, Ax[:, None] * B % P])) - m
    rho = max(Fr(rnd(rng, n)) for _ in range(3))
    l = rhoR - m; e = r - (n + 2) * m; tau = 3 * rho - l; kap = m - s - rho
    res = dict(n=n, m=m, r=r, e=e, rhoR=rhoR, b2=b2, L=Ldim, g=g, s=s, D1=d1, c1=c1, rkG1=rkG1, rho=rho, l=l, tau=tau, kap=kap)
    ok = inj and claim and s <= d1 <= r - (n + 1) * m and c1 <= g <= 2 * b2 and s <= rkG1 + 2 * c1 and 2 * s <= m + 2 * g
    if n == 2: ok &= b2 <= s == 2 * m - rhoR <= r - 3 * m and 4 * m - r <= s
    if n == 4:
        ok &= rkG1 <= tau + kap and 0 <= kap <= tau and tau + kap <= 6 * e
        ok &= 2 * m <= e + tau + 3 * kap + 3 * s <= e + 4 * tau + 6 * kap + 6 * c1 <= 31 * e + 6 * c1 <= 31 * e + 12 * b2
    res['ok'] = bool(ok)
    return res

def strassen():
    U = [[[1,0],[0,1]],[[0,0],[1,1]],[[1,0],[0,0]],[[0,0],[0,1]],[[1,1],[0,0]],[[-1,0],[1,0]],[[0,1],[0,-1]]]
    V = [[[1,0],[0,1]],[[1,0],[0,0]],[[0,1],[0,-1]],[[-1,0],[1,0]],[[0,0],[0,1]],[[1,1],[0,0]],[[0,0],[1,1]]]
    Wc = [[[1,0],[0,1]],[[0,0],[1,-1]],[[0,1],[0,1]],[[1,0],[1,0]],[[-1,1],[0,0]],[[0,0],[0,1]],[[1,0],[0,0]]]
    return [np.array(x, dtype=np.int64) % P for x in (U, V, Wc)]

def naive(n, q, m):
    u, v, w = [], [], []
    for i in range(n):
        for j in range(q):
            for c in range(m):
                a = np.zeros((n, q), np.int64); a[i, j] = 1; b = np.zeros((q, m), np.int64); b[j, c] = 1
                o = np.zeros((n, m), np.int64); o[i, c] = 1; u.append(a); v.append(b); w.append(o)
    return [np.array(x) for x in (u, v, w)]

def dsum(f1, f2, axis):   # axis 'm' or 'n'
    u1, v1, w1 = f1; u2, v2, w2 = f2
    n1, q, m1 = u1.shape[1], u1.shape[2], v1.shape[2]; n2, m2 = u2.shape[1], v2.shape[2]
    if axis == 'm':
        u = np.concatenate([u1, u2]); v = np.zeros((len(u), q, m1 + m2), np.int64); w = np.zeros((len(u), n1, m1 + m2), np.int64)
        v[:len(u1), :, :m1] = v1; v[len(u1):, :, m1:] = v2; w[:len(u1), :, :m1] = w1; w[len(u1):, :, m1:] = w2
    else:
        v = np.concatenate([v1, v2]); u = np.zeros((len(v), n1 + n2, q), np.int64); w = np.zeros((len(v), n1 + n2, m1), np.int64)
        u[:len(u1), :n1] = u1; u[len(u1):, n1:] = u2; w[:len(u1), :n1] = w1; w[len(u1):, n1:] = w2
    return [u % P, v % P, w % P]

if __name__ == '__main__':
    st = strassen(); assert brent_ok(2, 2, 2, *st)
    one = naive(2, 2, 1); assert brent_ok(2, 2, 1, *one)
    cases = {}
    cases['<2,2,2> Strassen'] = (2, 2, st)
    cases['<2,2,3> S+naiv'] = (2, 3, dsum(st, one, 'm'))
    cases['<2,2,4> 2S'] = (2, 4, dsum(st, st, 'm'))
    cases['<2,2,5> 2S+naiv'] = (2, 5, dsum(dsum(st, st, 'm'), one, 'm'))
    cases['<4,2,2> 2S'] = (4, 2, dsum(st, st, 'n'))
    s4 = dsum(st, st, 'm'); cases['<4,2,4> 4S'] = (4, 4, dsum(s4, s4, 'n'))
    n0, k0, m0, u0, v0, w0 = load('verfahren/4x2x4-r26-s001.json', 3)
    for o in orientations(n0, k0, m0, u0, v0, w0):
        if o[1] == 2 and o[0] == 4: cases['<4,2,4> s001'] = (4, 4, list(o[3:]))
    for fn in ['3x2x5-r25-hk71.json', '3x2x6-r30-hk71.json']:
        n0, k0, m0, u0, v0, w0 = load('verfahren/' + fn, 3)
        for o in orientations(n0, k0, m0, u0, v0, w0):
            if o[1] == 2 and o[0] == 3: cases['<3,2,%d> %s' % (o[2], fn[:-5])] = (3, o[2], list(o[3:]))
    for fn in ['3x2x5-r25-hk71.json', '3x2x6-r30-hk71.json', '3x2x7-r35-hk71.json']:
        n0, k0, m0, u0, v0, w0 = load('verfahren/' + fn, 3)
        for o in orientations(n0, k0, m0, u0, v0, w0):
            if o[1] == 2 and o[0] == 3:
                cases['<4,2,%d> %s+naiv' % (o[2], fn[:-5])] = (4, o[2], dsum(list(o[3:]), naive(1, 2, o[2]), 'n'))
    cases['<4,2,3> 2S+naiv'] = (4, 3, dsum(dsum(st, st, 'n'), naive(4, 2, 1), 'm'))
    allok = True
    print('case junk walk | n m r e rhoR b2 L g s D1 c1 rkG1 rho l tau kap | ok')
    for name, (n, m, f) in cases.items():
        for junk in [0, 1, 2, 3, 5]:
            for walk in range(2 if junk else 1):
                rng = np.random.default_rng(100 * junk + walk + 7)
                fac = add_junk([x.copy() for x in f], junk, rng)
                for _ in range(60):
                    mv = moves(fac)
                    if not mv: break
                    flip(fac, mv[int(rng.integers(len(mv)))], int(rng.choice([1, P - 1])))
                assert brent_ok(n, 2, m, *fac)
                rs = [analyse(n, m, *fac, sd) for sd in (1, 2)]
                same = all(rs[0][k] == rs[1][k] for k in rs[0] if k != 'rho')
                ok = rs[0]['ok'] and rs[1]['ok'] and same
                allok &= ok
                x = rs[0]
                print(name, junk, walk, '|', ' '.join(str(x[k]) for k in ['n','m','r','e','rhoR','b2','L','g','s','D1','c1','rkG1','rho','l','tau','kap']), '|', 'ok' if ok else 'FAIL', flush=True)
    print('ALL OK' if allok else 'SOME FAIL')
```
