Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: π′ = 4 in 13.3, Teil Struktur (Keil, Auswertungsträger, Elf-Spalten-Normalform)

**Autor:** Claude Code. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-13-3-pi-vier-struktur.md` (Auftragsnummer `gegenlesung-13-3-pi-vier-struktur`).

**Lesestand:** `main` bei `d5116ff` (Merge von Pull Request #1920). Der Auftrag und F5 liegen nur auf dem offenen Zweig `begleitchat-pi4-ende` bei `7f2d01f`; beide habe ich von dort gelesen. Die Modelldatei von F5 liegt als unveränderte Kopie in `gegenlesung-13-3-pi-vier-struktur/eingabe/`. `run.sh` kontrolliert ihren Git-Blob.

**Gegenstand.** Alle Pfade ohne Präfix liegen unter `erkundung/moonshots/3213-fanokern/`.
- K14 = `chatgpt-13-3-klasse-siebensiebensieben.md`, §§3–5;
- E13 = `chatgpt-13-3-klassen-elf-bis-dreizehn.md`, §3;
- K13 = `chatgpt-13-3-klasse-dreizehn-schnitt.md`, ganz;
- F5 = `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`, §§3–6.

Den Zählteil (lokale Labelmodelle, Schlüsselkapazität, Querkanäle, die Reduktion auf 148 Modelle in F5 §2 und die Teilmengentests in E13 §4) behandle ich als Eingang.

**Kürzel.**
- TZ = `chatgpt-13-3-pi-vier-theta-zwei.md`.
- GW = `gegenlesung-13-3-pi-vier-werkzeuge.md` (gemeinsamer Keil, Normalenpunkt, Binärzweig; hier vorausgesetzt).
- Fables Satz 1 und der Klassenraum E/E_Y stammen aus `fable-13-3-rest.md` und sind dort gegengelesen (hier vorausgesetzt).
- Meine Programme liegen unter `gegenlesung-13-3-pi-vier-struktur/`.

**Belegarten.**
- *Hergeleitet:* Schritt für Schritt nachvollzogen oder neu hergeleitet.
- *Nachgerechnet:* mit eigenem Programm belegt. Dots Code habe ich weder gelesen noch benutzt. Benutzt habe ich nur seine Daten: die Modelldateien und die Liste der Signaturen.
- *Übernommen:* Eingang, den der Auftrag ausnimmt.

**Schreibweise.**
- A = F₂³; ein Punkt ist eine Zahl 1…7.
- Λ²A ist über die Volumenform mit A* identifiziert, a∧b mit dem Funktional x ↦ det(a,b,x). Daher gilt P∧x = 0 genau dann, wenn x ∈ ⟨P⟩.
- N(t) = t₁(P₁∧U) + t₂(P₂∧U) und P(t) = t₁P₁ + t₂P₂.
- Die Gewichte sind λ = (z(z+1), z+1, z), also λ₀/λ_c = (1, z, 1+z).

## Kurzantwort

1. **Kein Prüfpunkt hat eine Lücke.** Die Prüfpunkte 1, 2, 3, 4, 6 und 7 tragen. Die Prüfpunkte 5 und 8 tragen mit Präzisierung (P1 bis P3). Alle Zahlen der vier Berichte zu diesen Punkten habe ich mit eigenen Programmen genau wiedergefunden. Das betrifft auch beide Histogramme der 18-Bit-Normalform.
2. **Wo die Last liegt.** Ohne die folgenden Schritte fällt jeweils ein Ausschluss weg:
   - der Querquotient in K14: ohne ihn hat N bei 1050 Modellen Dimension 2 oder 3;
   - die Ranguntergrenze 21 aus der Direktheit in F5: ohne sie erreicht der gelockerte Test bei 80 640 Formen den Rang 33;
   - in K13 §5 die Bedingung „projizierter Produktspann mindestens sechs“: ohne sie bleiben 480 Fälle;
   - in K13 §5 die Labelunabhängigkeit bei fester Linksmatrix: ohne sie bleibt je Modell eine Achtermenge.

   Der strenge Test von K13 braucht die Untergrenze 21 dagegen nicht. Er bleibt bei jeder Form unter 32.
3. **Übertragbarkeit (Teil 2, vermutet).** Für π′ = 3 trägt der gelockerte U-Test von F5 nicht mehr. Ein Paket gibt nur dim D′ ≥ 19, und bei reinem Rang 19 und 20 erreicht der gelockerte Test 33. Der strenge Test trägt weiter, falls alle Ω-Endpunkte am Punkt U das Label null haben.

## Teil 1: Urteile

### 1. Klasse 14 (K14 §§3–5)

| Schritt | Urteil | Begründung |
|---|---|---|
| Lokale Modelle bei β = w = 7: 16 bzw. 21 Modelle bei t = 1, eines bei t = 2 (K14 §2, Eingang von §3) | trägt | **Nachgerechnet** (`klasse14.py`): Ich erzeuge die Punkt-/Labelmengen durch Aufzählen aller Summen der Basistensoren und Rang-eins-Test, ohne Formel. Es gibt 16 bzw. 21 verschiedene Mengen. Reine Basisplätze außerhalb der Relation ändern kein Label (**hergeleitet**: Koeffizientenvergleich entlang ihrer eigenen unabhängigen Rechten). Deshalb genügt ein reiner Platz je Punkt der Relation. |
| Schlüsselzählung, alle acht geordneten t-Muster | trägt | **Nachgerechnet:** Höchstwerte 0, 2, 5, 10 (verschiedene Paketpunkte) bzw. 0, 2, 5, 9 (gleiche), wie in K14 §3. Jedes Muster mit einer Farbe t = 2 bleibt unter acht. |
| Querquotient aus Fables Satz 1: Rang mindestens 2 in jeder Farbe | trägt | **Hergeleitet:** dim Q_c ≥ 39 − (21 + 23 − 7) = 2, weil B_c in A⊗W_c und in E_Y liegt. Inaktive Ω haben Bild null. Die Vertreter z₀, z₁, z₂ gehören zu derselben Klasse, und der großzügige Schlüsselvorrat gibt eine obere Schranke. **Nachgerechnet:** 744 → 324 und 1926 → 1296 Modelle. |
| Normalenraum: dim N = 1 in allen verbleibenden Modellen | trägt | **Nachgerechnet:** dim N = 1 in allen 324 bzw. 1296 Modellen. **Hinweis:** Der Querquotient trägt hier wirklich. Unter den Modellen mit mindestens acht Schlüsseln haben ohne ihn 396 + 24 bzw. 630 Modelle dim N ≥ 2, und alle diese fallen durch den Querquotienten. |
| Von dim N = 1 zu σ(T) ⊂ Λ²(ker f)⊗M | trägt | **Hergeleitet:** Jede F-Koordinate von σ löst das binäre System, liegt also in seiner Skalarerweiterung. Ein binäres ν ≠ 0 in Λ²F₂³ ist zerlegbar, also gilt ⟨ν⟩ = Λ²L mit L = ker f für das ν entsprechende f. |
| σ = 0 nach TZ §2, Ausschluss nach TZ §3 wegen max β = 7 ≤ 8 | trägt | GW §§5–6. Die Schlüsselzählung braucht nur verschiedene aktive Schlüssel (GW §0). |

### 2. Normalenmodelle und gemeinsamer Träger (E13 §3, F5 §3)

| Schritt | Urteil | Begründung |
|---|---|---|
| E13 §3: genau 20 Modelle mit dim N = 2, alle mit verschiedenen Paketpunkten | trägt | **Nachgerechnet** (`klasse13.py`), mit eigenem lokalem Modell: t = 2 nur lokal; t = 1 aus der Tensoraufzählung oben; t = 0 als Abschluss über die Rollen (a,d) mit Abhängigkeitsmaske. Ergebnisse: 104/137 Zustände, 88/115 zulässig, 1408/2415 Modelle, 120/252 mit mindestens acht Schlüsseln. dim N = (32, 68, 20) bei verschiedenen und 252-mal 1 bei gleichen Punkten. Meine 20 Modelle sind als Mengen genau die 20 in `models.jsonl`. |
| Normalensystem genau {(0,0), (P₁∧U, P₂∧U)}, U ∉ ⟨P₁,P₂⟩ | trägt | **Nachgerechnet** (`normalen.py`): Alle 64 Paare (n₁,n₂) sind getestet, für alle 20 Modelle von E13 und alle 148 von F5. U ist eindeutig und stimmt mit dem gespeicherten Trägerpunkt überein. **Hergeleitet:** Jede F-Koordinate ist ein F-Vielfaches von (P₁∧U, P₂∧U). Also gilt σ(e_i) = (P_i∧U)⊗γ mit **demselben** γ. |
| Achterfarbe von E13: nur die Rollen (1,P₁), (2,P₂), (3,U) | trägt | **Nachgerechnet:** Erlaubt ist eine Rolle, wenn ihre lokale Bedingung alle (P,t) der Menge L erhält. In allen 20 Modellen sind das genau diese drei; das stimmt mit der gespeicherten Liste überein. |
| Klasse 7 (β_max = 9): eigener Schluss auf σ ≠ 0 über Lemma S (f₁ ≤ 1) | trägt | **Hergeleitet:** In der Siebenerfarbe (t = 1, n = 3, Label 3 an P₁+P₂) gibt der Koordinatenvergleich je u_j die vier Fälle d_j = P₁, P₂, P₁+P₂ oder außen. In jedem Fall gleichen reine Korrekturen an P_i die beiden Paketkoeffizienten an. Die y-Koordinate ist 1, also gilt v ∉ W. In der Neunerfarbe gibt die Summe der (3,U)-Rechten u. Bei σ = 0 liegen ℰ(u) und ℰ(v) in P₁⊗M ∩ P₂⊗M = 0, also u, v ∈ K und u = v. Der Pfad mit Labeln (0, e_i, e_i) liegt in V (Defektraum, TZ §2); nach Abzug reiner Anteile (B ⊂ V farbweise) ist das (0, P_i⊗u, P_i⊗u). Zusammen mit (0, 0, U⊗u) ergibt das Rang zwei über ⟨u⟩, gegen f₁ ≤ 1. **Nachgerechnet:** In allen vier Modellen der Klasse 7 hat die Siebenerfarbe t = 1, n = 3 und (P₁+P₂, 3); die Neunerfarbe hat genau die drei Rollen. |
| Klassen 9 und 10: σ ≠ 0 nach TZ §3 | trägt | max β = 8. |

### 3. Direktheit der Farbhüllen (K13 §1, F5 §5)

| Schritt | Urteil | Begründung |
|---|---|---|
| λ_c·w(d_c) = σ(t_c) für d_c ∈ D_c, mit einem einzigen äußeren Keil w: ℓ⊗r ↦ ℓ∧ℰ(r) | trägt | **Hergeleitet:** w tötet die reinen Erzeuger (Ausrichtung) und damit B_c. Auf den Paketvertretern gilt λ_c P_i∧ℰ(r_ic) = σ(e_i) für jedes c (GW §2). |
| σ(t₀) + zσ(t₁) + (1+z)σ(t₂) = 0 ⇒ t₀ = t₁ = t₂ | trägt | **Hergeleitet:** σ(t) = N(t)⊗γ mit γ ≠ 0. Der Koeffizient bei 1 ist N(t₀)+N(t₂), der bei z ist N(t₁)+N(t₂), und N ist injektiv. **Nachgerechnet** (`lemmata.py`, H1 und H2): alle 64 Labeltripel, alle vier U; die Gewichte ergeben genau (1, z, 1+z). |
| Danach t = 0 und d_c = 0; dim D^E = 27, dim D′^E ≥ 21 | trägt | B^E ⊕ S_Paket ist direkt (Eingang). Kern der Projektion ist A⊗S, Dimension sechs. **Hinweis:** In K13 ist (2) für den Ausschluss gar nicht nötig (Prüfpunkt 7). In F5 trägt (2). |

### 4. Drei Konstanten und ein beweglicher Generator (K13 §2, F5 §4.1)

| Schritt | Urteil | Begründung |
|---|---|---|
| ann(γ) ⊂ H_v hat Dimension drei und ist binär definiert | trägt | **Hergeleitet:** Für h ∈ H_v ist der Paketkeil (P_i∧U)γ(h)/λ_c. Also ist ann(γ) genau die Lösungsmenge der farbweisen Bedingungen „alle reinen und alle sechs Paketkeile null“. Umgekehrt liegt jede solche Lösung in H_v. Die Bedingungen sind binär. |
| Rang neun von (h₁,h₂,h₃) | trägt | Projektion der surjektiven ℰ (k_H = 12) auf drei Koordinaten einer Basis von H_v. |
| Binäre Urbilder φ₀, φ₁ mit den Keiltripeln (1,0,1) und (0,1,1) | trägt | **Hergeleitet:** Sei Φ die binäre Abbildung h ↦ (reine Keile, sechs Paketkeile) mit Bild I. Das Bild über F ist F⊗I. Für binäre c₀, c₁ folgt aus c₀ + zc₁ ∈ F⊗I nach Projektion auf den Quotienten nach I schon c₀, c₁ ∈ I. Das ist Dots „Koeffizientenvergleich“. |
| h₁, h₂, h₃, φ₀+zφ₁ sind eine F-Basis von H_v | trägt | Für einen Pfad mit Labeln t_c gilt Σ_c λ_c (λ₀/λ_c) N(t_c) = λ₀ N(t₀+t₁+t₂) = 0, also φ₀+zφ₁ ∈ H_v. Wegen γ(φ₀+zφ₁) = λ₀ ≠ 0 liegt es nicht in ann(γ). |

### 5. Auswertungsträger (K13 §3.1, F5 §4.2)

| Schritt | Urteil | Begründung |
|---|---|---|
| K13: Tabelle der Werte von h_j, φ₀, φ₁ auf u, v | trägt | **Hergeleitet:** U∧x = 0 und P_i∧x = ε(P_i∧U) erzwingen x = εU. Ebenso erzwingen die beiden Paketbedingungen allein x = εU. **Nachgerechnet** (H4). Nach reiner Korrektur ist P_i⊗v Vertreter von e_i (Relationsträger {P_i, D}). |
| K13: Ausrichtung der Ω-Endpunkte am Punkt U über „nur Nulllabel am U“ | trägt | **Nachgerechnet** (`normalen.py`): In den zwölf Modellen mit gemeinsamem Träger hat keine Farbe ein Nichtnulllabel am Punkt U. Die acht Farben mit Nichtnulllabel am U liegen alle in den acht anderen Modellen (I = e_i, R = U). |
| F5: Spannrechnung über alle lokal möglichen Rollen; die Linearkombination ist unabhängig von h und gilt für jede wirkliche Basis | trägt mit Präzisierung (P1) | **Hergeleitet:** siehe P1. **Nachgerechnet** (`traeger.py`): mein eigenes Gleichungssystem, mit erlaubten Rollen aus L. Lösbar in allen 148 Modellen, in beiden Farben, bei Klasse 9 für alle sieben D und beide k: 348 von 348 Systemen. |
| F5: erweiterter Test am U für 48 Modelle mit Nichtnulllabel | trägt | **Hergeleitet:** Liegt U auf der Linksgeraden eines Ω, haben die beiden anderen Punkte dasselbe Bild b in B. Ihre ψ- und η-Werte liegen in ⟨b⟩, und über die Summenrelation gilt das auch am U. Der Test lässt am U beliebige d₀, d₁ zu und ist damit eine Obermenge des strengen Tests. Die h′-Werte steigen weiter auf ein gemeinsames α ab, weil h_j auch die Paketkeile tötet. **Nachgerechnet:** 48 Modelle mit Nichtnulllabel am U, alle in Klasse 10, Muster (2,0,0), wie in F5 §3. |

### 6. Abhängigkeitsalternative (K13 §3.2, F5 §5)

| Schritt | Urteil | Begründung |
|---|---|---|
| Abhängigkeit gibt φ = U·χ, χ ≠ 0, mit Keiltripel ε ≠ 0 | trägt | **Hergeleitet:** ψ ist auf K′ invertierbar und die h̄_j verschwinden dort. Also ist eine Abhängigkeit eine nichttriviale binäre φ-Kombination plus Konstanten, mit Bild in ⟨U⟩ auf Z und auf S. Der Determinantenschritt (homogenes Quadrat über F₂, das an drei Punkten verschwindet, ist null) ist **nachgerechnet** (H3, alle 256 Matrixpaare). |
| χ(r_ic) = ε_c, χ = 0 auf reinen Rechten außerhalb U; id⊗χ bildet E_Y in ⟨U⟩ ab; E/E_Y → A/⟨U⟩ ist surjektiv | trägt | Wegen ε₀+ε₁+ε₂ = 0 gehen die Paketsummen auf null. id⊗χ ist surjektiv, weil χ ≠ 0. |
| Inaktive Ω haben Bild null | trägt | Zwei von null verschiedene skalare Rechte bräuchten zwei Farben am selben Punkt U. |
| Bilder der aktiven Klassen sind null (K13, Handbeweis mit Nulllabel am U) | trägt | **Hergeleitet:** Fallunterscheidung nach ε und nach der Lage von U; alle Fälle gehen auf. **Nachgerechnet** (H5): Über alle Schlüssel mit Nulllabel am U, alle ε und alle zulässigen (x_s, y_s) verschwinden die drei Bilder. Mit Nichtnulllabel am U bleiben 144 Fälle mit Bild ungleich null. Der Zusatz ist also nötig. Für K13s Modelle ergibt sich 36-mal (0,0,0). |
| F5: 444 Paare (Modell, ε) haben Rang höchstens eins | trägt | **Nachgerechnet** (`abhaengig.py`): 388-mal (0,0,0) und 56-mal (1,1,1). Die 56 liegen alle in den 48 Modellen mit Nichtnulllabel am U. |

### 7. Unabhängige Alternative: 18-Bit-Normalform (K13 §4, F5 §6)

| Schritt | Urteil | Begründung |
|---|---|---|
| Koordinaten Z ≅ (A⊗F₂³) ⊕ B; jeder Erzeuger von D′ hat die Form P⊗R(P,h) mit (4) | trägt | Die reinen Erzeuger sind ausgerichtet. Die Paketvertreter liegen an P_i ≠ U, ihr φ-Wert liegt in εU + ⟨P_i⟩. |
| Normierung: Addition von h̄_j bzw. ψ setzt das Bit (1,1) jeder Matrix auf null; genau 2¹⁸ − 1 Formen | trägt | **Hergeleitet:** h̄_j ändert F_j um π, ψ ändert T um I_B. Beide haben am Platz (1,1) eine Eins und sind unabhängig, also sind die Normalformen ein Vertretersystem. Die zulässigen h an jedem Punkt ändern sich nicht: **nachgerechnet** (H7, Stichprobe von 3000 unnormierten Formen, alle sieben Punkte). |
| Rangformel (5) dim L_η = 23 − h − r + g | trägt | **Nachgerechnet** (`normalform.c`): direkt aus Tensoren für alle 262 143 Formen. Die Formel weicht in keinem Fall ab. Die freie Hülle hat Rang 23 (Kontrolle η = 0). Rang 6 der Punktquadrate und Rang 5 von P⊗P̄ (H6). |
| Ω: gemeinsames α und gemeinsames d; Kreuzblock q⊗R(p,h) | trägt | **Hergeleitet** wie bei Dot. Ist U auf der Geraden, gibt die Summenrelation ein gemeinsames d; am U ist es unsichtbar. |
| Y-Kreuzblöcke liegen in L_η | trägt | **Hergeleitet:** Bei linkem Rang eins ist der Kreuzblock null, ein Farbwert oder die Summe zweier Farbwerte des Pfades. Die Farbwerte liegen in D_c, projiziert also in D′^E ⊂ L_η. Dots Wort „reine Hülle“ meint L_η einschließlich der Paketvertreter. |
| Die Kreuzblöcke aller Produkte müssen ganz A⊗Z (Rang 33) erreichen | trägt | **Hergeleitet:** Der Kreuzblock ist auf τ(E) ⊂ R die Identität, also ist sein Bild auf R gleich A⊗X. Nach Projektion ergibt das A⊗Z. |
| Histogramme K13 §4.3 und F5 §6 | trägt | **Nachgerechnet**, siehe unten (a). Alle Zahlen stimmen genau. |

### 8. Einerquotient (K13 §5)

| Schritt | Urteil | Begründung |
|---|---|---|
| Nur κ₀ = 8, j = 12, D_in = 20; 120 Einträge | trägt | **Nachgerechnet** (`einer.py`) aus `surviving-signatures.jsonl`. |
| Genau ein reiner Tensor außerhalb des Inaktivenspanns, in der Farbe c* mit β_c − r_c = 1, an einem Punkt P* ∉ ⟨P₁,P₂⟩ | trägt | **Hergeleitet:** B̄ hat Dimension höchstens 21 − 20 = 1 und ist nicht null. Jeder reine einfache Tensor mit Rechter außerhalb J liegt also an P*. Läge P* in der Paketebene, lägen alle projizierten Farbwerte dort. Jedes projizierte Produkt mit (x̄,ȳ) ≠ 0 hat zwei Farben ≠ 0, also läge auch sein Kreuzblock dort. **Nachgerechnet:** Jede Signatur hat genau eine Farbe mit Defizit eins. |
| Trägerbits | trägt | **Hergeleitet:** Reine Korrekturen an P_i ≠ P* projizieren auf null. Also gilt r̄_{1,2} = r̄_{2,2} = ū und r̄_{i,1} = v̄. Weiter ist ū = 1 nur bei (c*, P*) = (2, U) möglich, v̄ = 1 nur bei (1, D). |
| Gemeinsamer Schlüsseltest: 30 720 → 4608 → 2640 → 0 | trägt mit Präzisierung (P2, P3) | **Nachgerechnet:** genau diese Zahlen. Ohne den Schritt „Dimension mindestens sechs“ bleiben 480 Fälle. Der Schritt trägt also mit; seine Begründung steht in P2. Tragend ist außerdem, dass nur die Achtermengen aus E13 §4 getestet werden (P3). |

### Präzisierungen

**P1 (F5 §4.2: warum die Linearkombination für jede wirkliche Basis gilt).**
- Die wirkliche Abbildung h (eine der h_j, φ₀, φ₁) liefert einen Punkt des formalen Lösungsraums:
  - s_g = 0 für Rollen, die in der wirklichen Basis fehlen;
  - für vorhandene Rollen ist s_g durch h(u_g) = d_g s_g definiert;
  - dazu h(y) und das ε von h.
  Das gilt, weil die wirklichen r_i und r_* mit denselben formalen Koeffizienten aus den Rollensummen entstehen.
- Die formale Rollenmenge muss jede wirkliche Rolle enthalten:
  - Bei d = 0 heißt das: Die Rolle erhält jedes (P,t) von L. Das gilt, weil L die genaue Menge der wirklichen Basis ist.
  - Bei d = 1 nutzt F5 nur den Vertreter (P₁+P₂, 3), und zwar mit **festem** k. Das ist richtig: Nach (1) hat dieser Vertreter ein einziges k für alle Plätze j. Also liegen alle wirklichen Rollen in der Menge zu (D_wirklich, k_wirklich).
- Die naheliegende Vergröberung „k = 0 oder 1 je Rolle“ trägt nicht. **Nachgerechnet:** In allen vier Modellen der Klasse 9 ist das System dann für jedes D ≠ P₁+P₂ unlösbar (24 von 28 Systemen). F5s Fassung ist also nicht nur zulässig, sondern nötig.
- Ein gefundenes v ist von selbst ungleich null: Bei ε = 1 gilt h(v) = U ≠ 0.

**P2 (K13 §5: „projizierter Produktspann mindestens sechs“).**
- Der projizierte Spann R̄ ist das volle Urbild Π⁻¹(V̄), weil er τ(A⊗(X/J)) = ker Π enthält. Also gilt dim R̄ = 3 + dim V̄.
- R̄ wird von den projizierten Produkten aufgespannt und enthält τ. Wähle unter ihnen eine Basis von R̄. Diese dim R̄ Produkte stellen ⟨3,2,1⟩ dar, also ist dim R̄ ≥ R(⟨3,2,1⟩) = 6 und dim V̄ ≥ 3.
- V̄ wird vom projizierten reinen Pfad an P* und den sechs projizierten Paketpfaden aufgespannt. Dots „Flatteningrang“ meint genau diese Schranke.
- Der Schritt ist kein Zusatz: Ohne ihn bestehen 480 Belegungen den Schlüsseltest.

**P3 (K13 §5: welche Achtermengen).**
- K13 testet nur die 120 Achtermengen, die E13 §4 übrig lässt. Ich habe das unabhängig von E13s Filtern nachgerechnet: alle acht Modelle, jede Farbe c*, alle neun großzügigen Schlüssel.
- Dabei gibt es je Modell genau eine Achtermenge, die den Test besteht.
- Sie verletzt aber die Labelunabhängigkeit bei fester Linksmatrix (E13 §4.1). Beispiel: In Modell 0 haben die drei Schlüssel mit (p,q) = (1,5) die Labelpaare (0,1), (1,0) und (1,1).
- Mit allein dieser Bedingung bleibt nichts (**nachgerechnet**). Der Schluss braucht also von E13 §4 nur die Labelunabhängigkeit. Ihr Beweis (Summe der Produkte mit gleicher Linksmatrix ist ein inaktives Ω; Austausch erhöht κ₀) trägt (**hergeleitet**).

### Welche Klassen fallen

Nach meiner Prüfung fallen unter Annahme des Zählteils (lokale Labelmodelle, Schlüsselkapazität, Querkanäle, die Reduktion auf 148 Modelle in F5 §2 und die Labelunabhängigkeit aus E13 §4.1) die Klassen 7, 9, 10, 13 und 14.

## Unabhängige Nachrechnung

Rechenblock 1 dauerte etwa 15 Sekunden (`normalform.c`, alle Formen). Der ganze Lauf von `run.sh` dauert 79 Sekunden und endet mit Fehlercode 0, auch mit `PYTHONSAFEPATH=1`.

**(a) 18-Bit-Normalform** (`normalform.c`, zur Kontrolle `normalform_check.py`). Die Koordinaten sind U = 4 und B auf den Bits 0 und 1. Für jede der 262 143 Formen rechnet das Programm direkt aus Tensoren in A⊗Z (33 Bit):
- den reinen Rang;
- den strengen Kreuzspann (K13: jeder Endpunkt hat die Form R(ℓ,h), Bedingung (4) an allen drei Punkten);
- den gelockerten Kreuzspann (F5: liegt U auf der Geraden, sind die ψ-Werte b d₀, b d₁, b(d₀+d₁) frei, und η wird nur auf „in ⟨b⟩“ getestet).

Die Formel (5) wird zusätzlich ausgewertet und verglichen. Das Python-Programm ist getrennt geschrieben (explizite Matrizen statt Bitpackung). Es rechnet jede 101. Form nach, darunter 53 mit reinem Rang ≥ 21. Beide stimmen Zeile für Zeile überein.

| reiner Rang | Formen |
|---:|---:|
| 17 | 336 |
| 18 | 28 995 |
| 19 | 150 108 |
| 20 | 77 241 |
| 21 | 5 418 |
| 22 | 45 |

| reiner Rang | streng (K13) | Anzahl | gelockert (F5) | Anzahl |
|---:|---:|---:|---:|---:|
| 21 | 29 | 1 890 | 29 | 630 |
| 21 | 30 | 3 528 | 31 | 1 092 |
| 21 | | | 32 | 3 696 |
| 22 | 31 | 45 | 31 | 45 |

Kontrolle η = 0: reiner Rang 23, beide Spanne 33.

Über alle Formen, ohne Filter auf den reinen Rang:
- Der strenge Spann ist höchstens 31.
- Der gelockerte Spann erreicht bei 80 640 Formen 33, alle mit reinem Rang 19 oder 20 (52 416 + 4 032 + 24 192).

Die vollständige gemeinsame Tabelle steht in `ref/normalform.txt`.

**(b) Trägerbedingung (4)** (`traeger.py`). Gelöst habe ich alle 148 Modelle, nicht nur ein oder zwei. Zwei Beispiele:
- *Modell 8, Klasse 10, Muster (2,0,0), Farbe 1* (U = 4; eines der 48 Modelle mit Nichtnulllabel am U):
  - Es gibt drei erlaubte Rollen; der Lösungsraum hat Dimension drei.
  - v = u(11,4) ist die Summe der (3,U)-Rechten, also K13s u.
- *Modell 4, Klasse 9, Farbe (8,7) mit Zusatzrelation, D = 1, k = 0:*
  - 29 erlaubte Rollen; der Lösungsraum hat Dimension 28.
  - v ist eine Summe aus 18 Rollensummen und y; sie steht in `ref/traeger.txt`.
  - Die Identität h(v) = εU gilt auf einer Basis des Lösungsraums und auf 64 Zufallskombinationen.

**Weitere Läufe:** `klasse14.py`, `klasse13.py`, `normalen.py`, `abhaengig.py`, `einer.py` und `lemmata.py` (H1–H7). Die Ergebnisse stehen in den Tabellen oben.

## Teil 2: Was sich ergibt (vermutet)

1. **Der gelockerte U-Test trägt bei π′ = 3 nicht, der strenge schon.**
   - Bei einem Paket ist dim D_c = β_c + 1 und Σ_c dim D_c = 25. Die Direktheit (wenn sie sich überträgt) gibt dann nur dim D′ ≥ 19.
   - Nach (a) erreicht der gelockerte Test aber bei reinem Rang 19 und 20 den vollen Rang 33. Der strenge Test bleibt bei jeder Form unter 32.
   - Vermutet: Die Elf-Spalten-Normalform überträgt sich auf π′ = 3 genau dann ohne neuen Rangschritt, wenn alle aktiven Ω-Endpunkte am Punkt U das Label null tragen. Sonst braucht man einen schärferen Test am U, etwa mit der wirklichen Labelrealisierung am U statt freier d₀, d₁.
2. **Der Träger U ist bei einem Paket nicht mehr festgelegt.**
   - Bei π′ = 4 bestimmen die zwei unabhängigen Normalen P₁∧U und P₂∧U den Punkt U, und zwei Keilbedingungen erzwingen h(v) = εU.
   - Bei einem Paket P ist die Normale P∧U nur bis auf U ↦ U+P bestimmt. Eine Keilbedingung gibt nur h(v) ∈ εU + ⟨P⟩.
   - Vermutet: Das Trägerlemma braucht dann eine zusätzliche reine Ausrichtung an U oder an U+P, also eine Rolle wie (3,U) in der t = 0-Farbe. Ob die Rollenmodelle von π′ = 3 sie erzwingen, entscheidet über die Übertragung.
   - Beim Nebentupel (1,1,1) mit u = 1 ist zudem k_H = 12 nicht gesichert. Dann fehlt der Rang neun der drei Konstanten.
3. **Der Einerquotient wird bei einem Paket enger.**
   - Die drei projizierten Paketpfade eines Pakets summieren sich zu null. Also gilt dim V̄ ≤ 1 + 2 = 3.
   - Die Schranke dim V̄ ≥ 3 aus P2 erzwingt dann Gleichheit: mindestens zwei der drei Paketbits ungleich null, unabhängig von P*.
   - Vermutet: Zeilen mit dim X/J = 1 bei π′ = 3 fallen mit demselben Schlüsseltest, sogar mit weniger Belegungen als hier.

## Gelesenes, Offenlegung, Verbrauch

**Gelesen:**
- `CLAUDE.md`, `versuche/README.md`, `versuche/V-O133-klassen-eins-zwei-vollsuche.md` und `V-O133-gleichheitsfaelle-sat.md` (Zweig `begleitchat-pi4-ende`);
- der Auftrag;
- K14, E13, K13 und F5 ganz;
- GW ganz;
- TZ §§1–3;
- `chatgpt-13-3-pi-drei.md` §1;
- `auftrag-chatgpt-13-3-pi-drei-nebentupel.md`;
- `PROTOKOLL.md` Abschnitt 5;
- die Datendateien `models.jsonl` und `surviving-signatures.jsonl` von E13 und `models-stage1.jsonl` von F5.

**Nicht gelesen:**
- `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/`;
- Dots Programme;
- der parallele Bericht zum Zählteil.

**Offenlegung:**
- Die Berichte enthalten Dots eigene Belegtabellen und Selbsteinschätzungen; GW enthält Urteile zu den Werkzeugen. Beides habe ich gesehen.
- Der Auftrag nennt die Ergebnisse der Berichte (Register leer).
- Aus dem Projektgedächtnis war nichts eingeblendet.

**Gescheiterter Ansatz:** keiner. Die erste Fassung von `traeger.py` wollte den ganzen Lösungsraum aufzählen (bis 2²⁸ Elemente). Ich habe sie nach etwa zwei Minuten abgebrochen und durch die Kontrolle auf Basis und Zufallskombinationen ersetzt. Das ist nur eine Laufzeitfrage, kein Ansatz; deshalb kein Eintrag in `versuche/`.

**Verbrauch:**
- keine Subagenten, keine Fremdmodell-Anfragen;
- zwei Rechenblöcke (der volle Normalformlauf etwa 15 Sekunden, die übrigen Läufe zusammen unter drei Minuten);
- Dauer der Sitzung etwa zweieinhalb Stunden.
