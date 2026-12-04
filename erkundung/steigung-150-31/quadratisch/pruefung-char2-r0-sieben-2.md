Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu PR 446 (Antigravity: Charakteristik 2, Restzweig r₀ = 7, Fortsetzung)

Gegenstand: `erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2.md` und `antigravity-char2-r0-sieben-2-pruefung.py` (Antigravity, Gemini 4 Neon, high, Prompt vom Chat). Stand des PR wie am 04.12.2026 abgerufen. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In Teil 1 (§2) und Teil 2 (§§3–5) kein Fehler gefunden. Die Lücke in Satz 5 bei N₂ = 3 aus `pruefung-char2-r0-sieben.md` ist nach meiner Rechnung geschlossen. Damit gelten Satz 5 (dim ker T = 1), Korollar 5a, Korollar 5b und §7 der Vorgängerdatei laut Text für alle N₂ ∈ {1,2,3,4}. Die Schlüsse der Sätze 8–10 tragen nach meiner Rechnung, gestützt auf Eingänge aus der Vorgängerdatei (Liste unten). Laut Text bleibt der Restzweig über allgemeinen Körpern der Charakteristik 2 offen, nur enger gefasst (§6.1). §6.2 habe ich nicht gelesen.

## Nachgerechnet (Teil 1)

- §2.2, Schritt 1: Es ist S₁₂ ⊆ Z(E₁) \ {p₂*}, und nach Hilfssatz 0c gilt |Z(E₁)| ≤ 3. Also |S₁₂| ≤ 2.
- Schritt 3, |S₁₂| = 1: Der Auswertungsrang ist höchstens 1 + 1 + 2 = 4 < 5.
- Schritt 3, |S₁₂| = 2, der Z′-Trick. Er trägt unabhängig davon, ob q₁ und q₂ 1- oder 2-dimensionale Fasern sind. Damit deckt er die Lücke ab (p₃ 2-dimensional, q 1-dimensional), ebenso N₂ = 4.
  - p₁*, q₁, q₂ sind nicht kollinear, und die drei Eigenwerte von E₂ sind verschieden. Sonst wäre E₂ auf einer invarianten Ebene skalar und hätte eine affine Eigengerade. Das widerspricht |Z(E₂)| ≤ 3. Die Gerade ist nicht die Ferngerade, weil die drei Punkte affin sind.
  - Das Kreuzprodukt Q′ = P′ × diag(0,1,λ)P′ = ((λ+1)X′Y′, λY′Z′, X′Z′) in Charakteristik 2.
  - q₁ und q₂ sind Eigenvektoren von E₁′. Deshalb ist die erste Zeile von (P′, E₁′P′, E₂′P′) gleich (Z′, μZ′, 0), also gilt Z′ | C′.
  - Bei Z′ = 0 bleibt f₀′(0,X′,Y′)(λ+1)²X′²Y′² = 0. Wegen λ ≠ 1 folgt Z′ | f₀′. Das hängt nicht vom Vertreter modulo R ab, weil R den Term Z′²h₀′ hat. Φ′ ist modulo R wohldefiniert, denn Φ′(R) = (P′·Q′)² = 0.
  - Auf W_{q₁} gibt R|_{W_{q₁}} = 0 die Gleichung h₁′|_{W_{q₁}} = 0. Mit f₀′(e₁) = 0 bleibt nur der h₂′-Anteil, also dim ev_{q₁}(K) ≤ 1. Für q₂ gilt dasselbe symmetrisch.
  - Zusammen: höchstens 1 + 1 + 1 + 1 = 4 < 5 ≤ dim K.
- Satz 7, Ausschluss des Rang-eins-Typs: Bei E* + λI = uvᵀ ist ker vᵀ eine Ebene von Eigenvektoren. Ist v kein Vielfaches von e₀, entsteht eine affine Eigengerade im Widerspruch zu Hilfssatz 0c. Ist v = c·e₀, ergibt sich w* = c²(u₀²h₀ + u₁²h₁₁ + u₂²h₂₂) ∈ H_Y im Widerspruch zu Hilfssatz 0a.

## Nur gelesen, nicht nachgerechnet

- In Satz 7 die Isomorphie W_even/⟨w*⟩ ≅ I₃*, also dass der Kern von E ↦ det(P, EP, E*P) modulo F̄·I genau eindimensional ist. Ebenso die Angaben gcd = 1, dim I₂* = 3 und dim I₃* = 7 für die drei Normalformen. Für die Lücke wird nur gcd(Q₀,Q₁,Q₂) = 1 gebraucht.
- Die Schritte 1 und 2 von Satz 5 und die Schranken bei p₁* und p₂*. Sie stammen aus der Vorgängerdatei, die ich schon gelesen hatte.
- §6.2 (Rechnerläufe zur Orientierung) habe ich nicht gelesen.

## Nachgerechnet (Teil 2, am selben Tag ergänzt)

- Hilfssatz 8a: Ein Element liegt genau dann in W_even, wenn seine Koeffizienten bei X, Y und XY verschwinden. Das ist modulo R wohldefiniert, weil R nur 1, X² und Y² enthält. Aus A₁u, A₂u ∈ W_even folgt deshalb u = 0.
- Hilfssatz 8b (3×2-Laplace-Lemma):
  - Die Entwicklung von det[Ñ, Spalte i] = 0 gibt r̃_iℓ̃₀² + f̃_iℓ̃₁² + g̃_iℓ̃₂² = 0.
  - Im Fall d = 3 sind die neun Monome verschieden.
  - Im Fall d = 2 sind u² und v² teilerfremd, also verschwinden beide Klammern. Die quadrierten Koeffizientenvektoren sind unabhängig, also sind die Zeilen proportional und δ = 0 in Charakteristik 2.
  - Im Fall d = 1 ist Z ∈ ⟨w*⟩ ausgeschlossen: bei c = 0 durch Koeffizientenvergleich mit R, bei c ≠ 0 nach Hilfssatz 0a oder 0c.
- Satz 8, Schritt 1:
  - δ ≢ 0. Eine 2×2-Matrix affin-linearer Formen mit Determinante null hat entweder proportionale Zeilen mit konstantem Faktor oder eine gemeinsame konstante Spaltenrichtung. Beide Fälle (i) und (ii) sind vollständig, ebenso die drei Unterfälle von (ii) nach L.
  - Die Identität L(A)²Z ∈ ⟨w*⟩: Die v⁽¹⁾- und v⁽²⁾-Terme heben sich in Charakteristik 2 auf, und A_i w* = 0.
- Satz 8, Schritt 2:
  - Fall 1 folgt direkt.
  - Fall 2: (A_i + s_i)²H_Y ⊆ H₇ wegen λ_i = s_i²λ₀. Z_μ ist quadratisch in μ und verschwindet auf allen Fasern außer p* und s. Die Unterfälle 2a und 2b haben je eine Nullstelle in F̄ ∪ {∞}. Bei s ∈ P₂ hat N⁽⁰⁾(s) einen Kern, weil H₇ auf W_s nicht verschwindet.
  - Fall 3: Die Relation zwischen λ₀, λ₁, λ₂ ergibt L² mit nichtkonstantem L. Die Vorbeobachtungen (a) und (b) brauchen nur r_λ ≠ 1 und gelten deshalb auch für die Folgerungen 1–3. Daraus folgen Z ∈ W_{p*} und die Fallunterscheidung nach L(0,0).
- §4:
  - |S| ≥ 13 − N₂ aus |Z(E*)| ≤ 3.
  - Der Rang eins der 2×3-Matrix auf S.
  - Hilfssatz 9a (GCD-Lemma): Ein irreduzibles F hat in Charakteristik 2 eine nichtverschwindende partielle Ableitung, außerdem ∂_xΦ₂ = 0 und ∂_yΦ₂ = C₀².
- Satz 9:
  - Die Faktorisierung C⁽¹⁾ = B·P, C⁽²⁾ = A·P mit d_A ∈ {1,2}.
  - Fall 1 mit Bézout: höchstens 4 Schnittpunkte, beziehungsweise 9 − 2 = 7. Die Vielfachheit ≥ 2 im Fernpunkt folgt aus YΨ̃₁ + XΨ̃₂ = Z(YP₁² + XP₂²) und I(Ψ̃₂, Z) = I(P₀², Z) ≥ 2.
  - Fall 2: K₂ = span{XY, YZ, XZ, Z²} für diag₃. Bei jordan₃ liegt X² in K₂. Weiter dim(V₃ ∩ I₂*) ≥ 2, und daraus folgt die Abhängigkeit von λ_A und λ_B, also r_λ ≤ 2.
- Satz 10:
  - Die Identität b₀h₀ + a₁b₁h₁₁ + a₂b₂h₂₂ = λc₁c₂Δ auf Ω und daraus χ(b₀h₀) = 1.
  - Die Auswertung von χ·b₁ auf den Erzeugern von J|_Ω.
  - Die Existenz von j* mit verschwindenden Konstanttermen.
  - Δu₁ = a₂L(j*) und Δu₂ = a₁L(j*).

## Nur gelesen in Teil 2

- Die Eingänge aus der Vorgängerdatei: Hilfssätze 0a und 0c, ev_{2,Y} als Isomorphismus, K₁(H) = 0, W_{p*} ∩ W_even = ⟨w*⟩, W_even|_{W_s} = W_s, (R4), Korollar 5a mit V₉ = ker χ, dim (J|_Ω)^⊥ = 3, h₁₁|_Ω = λc₂², h₂₂|_Ω = λc₁² und c₁h ∈ V₉.
- Die Auswertung w|_P = C_w(1,x,y)² und die Gleichungen Φ₁, Φ₂ auf S. Beide hängen an der Isomorphie aus Satz 7.
- In Satz 9, Fall 2, die Werte von K₂ für jordan₂₊₁ und die Gleichheit K₂ = I₂*, wenn q nicht in V(I*) liegt.
- Die Zuordnung R ↦ h_R und L·R ↦ L(A)²h_R unter der Isomorphie aus Satz 7.
- §4.2 (Grenzen reiner Bézout-Zählung) ist eine Einordnung und kein Schluss. Ich habe die Zählungen nicht nachgeprüft.

## Skript

`python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-char2-r0-sieben-2-pruefung.py`: Exitcode 0, Laufzeit 1,2 s. Die SHA-256 `e018a8dcaf7c73ee260b8d5e9184e42175eab8b05fb8d87d333f78700ad76589` stimmt mit dem PR überein. Das Skript nutzt nur die Standardbibliothek (random, time, collections) und greift weder auf Dateien noch auf das Netz zu. Laut Text dienen die Läufe nur der Orientierung.

## Formales

Der PR enthält zwei neue Dateien, die Markdown-Datei mit Statuszeile. „bewiesen“ und „gelöst“ kommen nicht vor. Der Titel „Erkundung: Charakteristik zwei, Restzweig, Fortsetzung“ enthält keine Ziffern und kein Urteil. Im PR-Text steht „Vollständige Schließung der Lücke“. Das ist ein Urteil in eigener Sache, gehört aber zur Beschreibung, nicht zum Titel.

## Nachtrag: Isomorphie aus Satz 7 nachgerechnet (04.12.2026)

**Ergebnis:** Kein Fehler gefunden. Die Isomorphie W_even/⟨w*⟩ ≅ I₃* trägt nach meiner Rechnung. Damit ist der meistgenutzte, bisher nur gelesene Eingang aus Teil 2 nachgerechnet.

- **Zurückführung auf Normalformen.** Die Abbildung E ↦ det(P, EP, E*P) = (EP)·Q* ist linear in E. Ihr Bild liegt in I₃*, weil jeder Summand ein Vielfaches eines Q*_i mit einer Linearform ist. Ersetzt man E* durch E* + λI, ändert sich der Wert nicht, denn det(P, EP, P) = 0. Skalierung und Konjugation mit GL₃ ändern Rang und Kerndimension nicht. Bis auf diese Operationen gibt es über F̄ genau fünf Fälle: diagonal mit drei verschiedenen Eigenwerten, diagonal mit doppeltem Eigenwert, J₂ ⊕ J₁ mit verschiedenen Eigenwerten, J₂ ⊕ J₁ mit gleichem Eigenwert und J₃. Im zweiten und vierten Fall hat E* + λI für passendes λ den Rang eins, und diese Fälle schließt Satz 7 aus. Es bleiben drei Normalformen.
- **diag(0, 1, μ), μ ∉ {0, 1}:** Q* = ((μ+1)XY, μYZ, XZ), und I₃* wird von allen Kubiken außer X³, Y³ und Z³ aufgespannt, Dimension 7. Die Koeffizienten von (EP)·Q* sind:
  - XYZ: (μ+1)e₀₀ + μe₁₁ + e₂₂
  - X²Y: (μ+1)e₀₁
  - XY²: (μ+1)e₀₂
  - YZ²: μe₁₀
  - Y²Z: μe₁₂
  - X²Z: e₂₀
  - XZ²: e₂₁

  Der Rang ist 7, der Kern ist ⟨I, E*⟩, die Abbildung ist surjektiv.
- **J₂ ⊕ J₁ mit E*P = (X, 0, Y):** Q* = (XY, XY + YZ, X²), I₃* = ⟨XYZ, X²Y, XY², YZ², Y²Z, X²Z, X³⟩. Die Koeffizienten sind:
  - XYZ: e₀₀ + e₁₀ + e₁₁
  - X²Y: e₀₁ + e₁₁ + e₂₂
  - XY²: e₀₂ + e₁₂
  - YZ²: e₁₀
  - Y²Z: e₁₂
  - X²Z: e₂₀
  - X³: e₂₁

  Rang 7, Kern ⟨I, E*⟩.
- **J₃ mit E*P = (X, Y, 0):** Q* = (Y², XY, YZ + X²). Die Koeffizienten sind:
  - Y²Z: e₀₀ + e₂₂
  - XY²: e₀₁ + e₁₂
  - Y³: e₀₂
  - XYZ: e₁₀ + e₂₁
  - X²Y: e₁₁ + e₂₂
  - Z(YZ + X²): e₂₀
  - X³: e₂₁

  Rang 7, Kern ⟨I, E*⟩.
- In allen drei Fällen gelten gcd(Q*₀, Q*₁, Q*₂) = 1, dim I₂* = 3 und dim I₃* = 7.
- Über D = E^{[2]} entspricht M₃/F̄·I bijektiv W_even. Die Abbildung ist damit Frobenius-semilinear, wie es im Text angemerkt ist.
- **Auswertung auf den 1-dimensionalen Fasern.** Für P ∈ P₁ \ Z(E*) liegt μ_P im Kern von P^{[2]} (wegen R) und von E*^{[2]}P^{[2]} (wegen w*|_P = 0). Also ist μ_P parallel zu (P × E*P)^{[2]} = Q*(P)^{[2]}. Für w = w_D folgt w|_P ∝ (DP^{[2]})·Q*(P)^{[2]} = ((EP)·Q*(P))² = C_w(P)². Das ist die in §4 benutzte Formel. Das Fasermodell, also wie w|_P durch f(P) und μ_P gegeben ist, stammt aus der Vorgängerdatei.
- **Weiterhin nur gelesen:** K₂ für J₂ ⊕ J₁ in Satz 9 und die übrigen Eingänge aus der Vorgängerdatei (Liste oben).
