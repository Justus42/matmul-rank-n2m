Außerhalb der Stufen, kein Status.

# Gegenlesung: Astras Kapazitätsschranke 11r ≥ 54m für die Dreiecksbauart

Autor: Claude Code (Opus)
Auftrag: `erkundung/moonshots/auftrag-opus-gegenlesung-kapazitaet.md`
Lesestand: `main` bei 91db79a (Merge von #1633)
Gegenstand: `erkundung/moonshots/openrouter/astra-32m-dichte-netze.md` (Astra), §§1–5 und §8.3–8.4; Hintergrund `erkundung/moonshots/chatgpt-486er-produktraum.md` (Dot), dazu `lean/YangBounds/KernsatzEnd.lean`, `KernsatzF.lean`, `KernsatzNet.lean`, `KernsatzAlgebra.lean` (nur die Definitionen von F108, Sternen, Gewichten, Ecken und Netz).
Keine Subagenten, keine Fremdmodell-Anfragen.

| Punkt | Gegenstand | Urteil | Belegart |
|---|---|---|---|
| 1 | §1–2: r = n + 2j, Spannbedingung (3), D, T, dim 𝒮 = j − n + T, (11)–(13) | trägt | hergeleitet |
| 2 | §3: rk Λ ≥ 2n − 3h, Verschwinden des Funktionals, Injektion ker Λ ↪ (K³)* ⊗ (𝒮/Z) | trägt | hergeleitet |
| 3a | §4.1 Klassenabgrenzung | trägt mit Reparatur (zwei Unschärfen, s. 3.1) | hergeleitet |
| 3b | §4.3 Geometrie-Lemma (19) | **trägt mit Reparatur**: die Fallunterscheidung übersieht die Ecktransversalen; für einen Ceva-Punkt gibt es drei Geraden | hergeleitet (Gegenbeispiel zur Aussage (19), nicht zu 11r ≥ 54m) |
| 3c | §4.4 Pivot-Ungleichung (20) | trägt, sobald (19) gilt | hergeleitet |
| 3d | §4.5 Rangschranke (22) „modulo P höchstens 2 dim W_{v,L}“, dazu (21), (23), (24) | trägt; Astras Begründung ist knapp, die fehlende Zeile (gemeinsame Orientierung) ist unten ergänzt | hergeleitet |
| 4 | §5: (26)–(34), Gleichheitsfamilie §5.3 | trägt | hergeleitet (Zeile für Zeile nachgerechnet) |
| 5 | 486er (F108) in der Klasse, σ = h = b = 0, d = 27, Gleichheit in (22) und (25), rk Λ direkt | trägt: alle Voraussetzungen erfüllt, rk Λ = rk Λ_w = 216 = 2n = 6T + 4d | gerechnet (drei Körper, eigene Implementierung) |
| 6 | §8.3–8.4: Zählung für 481/98, (44), (45) | trägt; (44) plausibel unter der von Astra genannten Annahme | hergeleitet, gerechnet |

**Kurzfassung.** Die Rechnung von §§1–5 geht auf. An einer Stelle ist sie für die Klasse aus §4.1 zu eng begründet: In §4.3 fehlen die drei Ecktransversalen eines Dreiecks (Ecke mit gegenüberliegendem Seitenpunkt). Liegt ein Umleitungspunkt auf allen dreien (Ceva-Punkt), gibt es drei statt zwei benutzbare Geraden, und (19) gilt nicht. Die naheliegende Reparatur ist eine Zusatzvoraussetzung in §4.1. Der 486er erfüllt sie (gerechnet: höchstens zwei Geraden je Paar aus Umleitungsstern und Atom, in allen drei Körpern). Mit dieser Voraussetzung tragen (20), (22) und die Elimination. Am 486er wird (22) mit Gleichheit erreicht.

---

## 1. Punkt 1: Termzählung und Gewichte (§§1–2)

**hergeleitet.** (2) r = n + 2j ist die Definition der Bauart (je Sternbasisrichtung zwei Produkte). Das deckt sich mit Dots Vervollständigung (σ_j, τ_j je Basisrichtung, Dot §1) und mit `satzA_basis` in `KernsatzAlgebra.lean` (Länge 2nm − ℓ).

**hergeleitet.** (3) ⇒ n + j ≥ 3m, weil die Summe links höchstens n + Σ_v dim J_v = n + j Erzeugende hat. σ ≥ 0 ist dann eine Definition.

**hergeleitet.** (5): Jeder Term liegt in genau drei Sternen, also Σ_v |I_v| = 3n und Σ_v dim D_v = 3n − j. Das trägt.

**hergeleitet.** §2.2: Das Bild von K^m → K^{I_v}, y ↦ (z_{iv}(y))_i, hat Dimension j_v und Annihilator D_v, also S_v = D_v^⊥. Die zu ∂ duale Abbildung ist K^n → ⊕_v K^{I_v}/D_v, a ↦ (a|_{I_v} mod D_v). Ihr Kern ist genau D. Damit ist rk ∂ = n − T und dim 𝒮 = j − (n − T). Z liegt wegen (1) in 𝒮. Die Abbildung y ↦ (z_{iv}(y)) ist injektiv: Verschwinden alle z_{iv} bei y, dann auch alle ρ_i und alle d ∈ J_v, also nach (3) jede Ausgabematrix bei y. Also dim Z = m und h ≥ 0. Das trägt.

**hergeleitet.** (11): Aus σ = n + j − 3m folgt j = 3m + σ − n, also r = 6m − n + 2σ. (12): Aus (10) folgt r = n + 2(m + n − T + h) = 3n + 2m − 2T + 2h. (13): Setzt man n = 6m + 2σ − r in (12) ein, erhält man 4r = 20m + 6σ − 2T + 2h, also T = 10m − 2r + 3σ + h = 2k + h + 3σ. Das trägt.

## 2. Punkt 2: Der Normalenoperator (§3)

**hergeleitet.** c ∈ ker Λ heißt: Für jeden Stern v und jedes a ∈ D_v ist Σ_{i∈I_v} c_{iv} a_i λ_i = 0. Koordinatenweise liegt (c_{iv} λ_i[k])_{i∈I_v} also in D_v^⊥ = S_v. Wegen Σ_v c_{iv} = 0 verschwinden die Termsummen. Damit ist x = (c_{iv} λ_i) ∈ (K³)* ⊗ 𝒮. Die Zuordnung c ↦ x mod (K³)* ⊗ Z ist linear.

**hergeleitet.** Angenommen x ∈ (K³)* ⊗ Z. Dann gibt es y_1, y_2, y_3 ∈ K^m mit x_{iv} = Σ_k z_{iv}(y_k) e_k*. Das Funktional Φ(p ⊗ ζ) = Σ_k e_k*(p) ζ(y_k) auf K³ ⊗ (K^m)* erfüllt Φ(p ⊗ z_{iv}) = x_{iv}(p) für jedes p ∈ K³.

- **Sternbasen:** J_v wird von den z_{iv}, i ∈ I_v, aufgespannt. Φ(p_v ⊗ z_{iv}) = c_{iv} λ_i(p_v) = 0, denn der Punkt p_v des Sterns ist einer der drei Punkte g_i, h_i, g_i + h_i des Terms und liegt auf L_i. Diese Zuordnung ist im Modell gegeben (in Lean: `cornerPt_on`; die Ecke der Farbe k ist der Sternpunkt der Farbe k bis auf einen Rahmenskalar).
- **Kernmatrizen:** ρ_i = −z_{i,v_1}, also Φ(g_i ⊗ ρ_i) = −c_{i,v_1} λ_i(g_i) = 0.

Nach (3) ist Φ = 0, also x = 0. Weil λ_i ≠ 0 ist, folgt c = 0. Die Abbildung ker Λ → (K³)* ⊗ (𝒮/Z) ist injektiv, der Zielraum hat Dimension 3h, also gilt (15). Das trägt. Benutzt wird nur, dass jeder Sternpunkt eines Terms auf dessen Gerade liegt. Die Farbzuordnung (welche Ecke welchem Stern) spielt keine Rolle.

## 3. Punkt 3: Die Kapazität (§4)

### 3.1 Klassenabgrenzung §4.1

**hergeleitet.** Die Abgrenzung ist für die Rechnung im Wesentlichen klar. Zwei Unschärfen sind zu beheben, beide ohne Folgen für den 486er:

1. **„Rein“ ist nicht definiert.** Bedingung 2 verlangt nur, dass die drei Seiten mit Gewicht e_t vorkommen. Bedingung 4 macht jeden anderen Term zur Umleitung. Ein Term mit drei alten Sternen und gemischtem Gewicht (etwa auf einer gemeinsamen Seite zweier Atome) ist weder rein noch eine Umleitung. Dann ist nicht gesichert, dass sein Bild in P liegt, wie es (21) und (22) brauchen. **Reparaturvorschlag:** „Ein Kernterm ohne zusätzlichen Stern hat Gewicht e_t für ein t und liegt auf einer Seite von t.“ Mehrfache reine Terme auf derselben Seite schaden (21) nicht (gleiches Bild). Im Gleichheitsfall von §5.3 sind sie durch rk Λ = 2n ohnehin ausgeschlossen.
2. **Verschiedenheit der sechs Punkte.** Benutzt wird, dass die sechs Sterne von P_t sechs verschiedene Punkte haben und jeder Punkt in P_t genau einen Stern hat. Das ist mit „auf jeder drei Punkte“ gemeint, sollte aber ausdrücklich dastehen.

**hergeleitet.** Nicht zu eng für den 486er (Punkt 5). Bewusst nicht erfasst sind Punktatome (`.inr` in `KernsatzNet.lean`), also F27 und F40 mit n_S ≠ 0. Das ist eine Reichweitenangabe, kein Fehler.

### 3.2 Geometrie-Lemma (19)

**hergeleitet (Lücke in der Fallunterscheidung).** Die Ecken seien X, Y, Z, die Seitenpunkte C ∈ XY, A ∈ YZ, B ∈ ZX. Der Satz „jedes Punktpaar mit mindestens einem Eckpunkt liegt auf einer Atomseite“ ist falsch: X und A liegen nicht auf einer gemeinsamen Seite. Von den 15 Punktpaaren liegen 9 auf den Seiten. Die übrigen sechs bestimmen die **Ecktransversalen** XA, YB, ZC und die Verbindungsgeraden AB, BC, CA. Es gibt also neun (nicht sechs) Geraden durch zwei der sechs Punkte.

**hergeleitet.** Neu zu zählen ist der Fall, dass p außerhalb der sechs Punkte liegt:
- Höchstens eine Seite (Seiten treffen sich in Ecken), höchstens eine Verbindungsgerade (diese treffen sich in Seitenpunkten).
- Eine Seite schließt jede Ecktransversale aus: XY ∩ XA = X, XY ∩ YB = Y, XY ∩ ZC = C.
- Eine Verbindungsgerade AB lässt nur ZC zu (AB ∩ XA = A, AB ∩ YB = B).
- **Drei Ecktransversalen können sich in einem Punkt treffen (Satz von Ceva).** Dann hat p drei benutzbare Geraden, jede mit zwei von p verschiedenen Punkten aus P_t.

Beispiel (hergeleitet): Über ℚ seien A, B, C die Seitenmitten und p der Schwerpunkt. Dann gehen die drei Seitenhalbierenden durch p. Ein zusätzlicher Stern bei p mit drei Umleitungstermen auf XA, YB, ZC, alle mit Komponente t, erfüllt die Bedingungen 3–5 und die Nichtentartung von §4.1. Für (v, t) werden dann drei Geraden benutzt, und (19) gilt nicht.

Der Eckfall (höchstens 2) und der Seitenpunktfall (höchstens 1) stimmen. Die Ecktransversale XA durch p = X enthält nur einen weiteren Punkt von P_t, ebenso XA durch p = A.

**Reparaturvorschlag.** In §4.1 als sechste Bedingung aufnehmen: „Kein zusätzlicher Stern mit Gewichtskomponente t liegt auf drei Geraden, die je zwei Punkte von P_t enthalten (Ceva-Punkt von t).“ Kürzer und gleichwertig für die Rechnung: (19) selbst als Voraussetzung. Damit gilt (19) mit dem obigen Fallbeweis. Ohne Zusatz gibt dieselbe Rechnung nur Σ_L dim W_{v,L} ≤ 3q_v, also rk Λ_w ≤ 6T + 6d. Für σ = h = b = 0 folgt daraus nur m ≥ 19T/4, also r ≥ 93m/19 (≈ 4,895 statt 54/11 ≈ 4,909). Hergeleitet von Hand nach dem Muster von §5.1. Ob ein Ceva-Punkt die Schranke tatsächlich unterschreiten kann, ist offen. Der Beweis erfasst ihn jedenfalls nicht.

**gerechnet.** F108 erfüllt die Zusatzbedingung. Für jeden der 27 zusätzlichen Sterne und jedes der 18 Atome gibt es höchstens zwei Geraden durch p_v mit zwei Punkten aus P_t, nicht nur für die Atome im Träger (Anhang, letzte Zeile). Im Pappus-Netz gehen die Ecktransversalen jeweils durch einen fehlenden Punkt, und die Umleitungspunkte liegen außerhalb des Netzes.

### 3.3 Pivot-Ungleichung (20)

**hergeleitet.** Die Projektion von W_v auf q_v Pivotkoordinaten ist injektiv, also auch auf jedem W_{v,L}. Das Bild von W_{v,L} liegt im Koordinatenraum der Pivots, die auf W_{v,L} nicht identisch verschwinden. Also ist Σ_L dim W_{v,L} ≤ Σ_{Pivot t} #{L : t ≠ 0 auf W_{v,L}}. Ist t ≠ 0 auf W_{v,L}, dann hat ein Term i auf L am Stern v die Komponente (w_i)_t ≠ 0. Nach Bedingung 3 liegen seine beiden alten Sterne in P_t, und die drei Punkte des Terms sind verschieden. L ist also eine benutzte Gerade für (v, t). Mit (19) folgt (20). Das trägt unter der Reparatur aus 3.2.

### 3.4 Rangschranke (22)

**hergeleitet.** Λ_w schickt c auf (Σ_{i∈I_v} c_{iv} λ_i ⊗ w_i)_v ∈ ⊕_v (K³)* ⊗ W_v. Ein Term i trägt span{u_{i,v} − u_{i,v'}} bei, mit u_{i,v} = λ_i ⊗ w_i an Stelle v. (21) ist klar: drei reine Terme je Atom, je zwei Dimensionen.

Fixiere eine Gruppe (v, L) und ihre Terme i mit den alten Sternen o_1(i), o_2(i) auf L. Zerlege die Atome t mit Komponente in W_{v,L} in
- S: L ist Seite von t;
- N: L ist keine Seite von t. Dann enthält L genau zwei Punkte von P_t (Nichtentartung), also genau zwei Sterne {a_t, b_t}.

Modulo P gilt für t ∈ S: λ_L ⊗ e_t an o_1 ≡ an o_2 ≡ an einem festen Bezugsstern r_t der Seite, weil der reine Seitenterm von t genau diese Differenzen enthält. Setze β(x) = Σ_{t∈S} x_t λ_L ⊗ e_t an r_t.

**Ergänzter Schritt (fehlt bei Astra):** Für t ∈ N mit (w_i)_t ≠ 0 ist {o_1(i), o_2(i)} = {a_t, b_t}. Alle N-Atome im Träger *eines* Terms haben also dasselbe Sternpaar. Wähle die Bezeichnung a_t, b_t innerhalb jeder Klasse gleichen Sternpaars einheitlich. Dann ist für jeden Term o_1(i) entweder für alle t ∈ N ∩ supp(w_i) gleich a_t oder für alle gleich b_t. Mit den linearen Abbildungen A(y) = Σ_{t∈N} y_t λ_L ⊗ e_t an a_t und B(y) analog an b_t gilt modulo P:

- c = (1, −1, 0): α(w_i) − β(π_S w_i) − A(π_N w_i) oder dasselbe minus (B − A)(π_N w_i), je nach Orientierung;
- c = (1, 0, −1): analog mit vertauschten Rollen.

Dabei ist α(w) = λ_L ⊗ w an v. Alle Bildvektoren der Gruppe liegen also in F(W_{v,L}) + (B − A)(π_N W_{v,L}), mit F(w) = α(w) − β(π_S w) − A(π_N w). Das hat Dimension höchstens 2 dim W_{v,L}, in jeder Charakteristik. Ohne die einheitliche Orientierung wäre die zweite Komponente nur „linear bis auf Vorzeichen je Atom“, und die Schranke wäre nicht gesichert. Astras dritter Spiegelpunkt („festes Paar alter Punkte oder Atomseite“) ist genau dieser Schritt, aber ohne die Feststellung, dass das Paar für alle N-Komponenten eines Terms dasselbe ist.

**hergeleitet.** Mit (20) folgt rk Λ_w ≤ 6T + 4d. (23): Λ ist Λ_w, gefolgt von der Einschränkung (K³)* ⊗ D_v* → (K³)* ⊗ (D_v^w)* mit D_v^w ⊆ D_v. Diese hat einen Kern der Dimension 3(dim D_v − q_v). Also gilt rk Λ ≤ rk Λ_w + 3b. Dass D_v^w ⊆ D_v ist und Dimension q_v hat, steht in (6)–(7). (24) und (25) folgen mit (15). Das trägt unter der Reparatur aus 3.2.

## 4. Punkt 4: Elimination (§5)

**hergeleitet.** Nachgerechnet:
- (26): (10) mit h = 0 ergibt j = m + n − T, (18) mit b = 0 ergibt j = 3n − 6T − d. Gleichsetzen: m = 2n − 5T − d.
- (27): σ = 0 heißt n + j = 3m. Mit j = m + n − T folgt n = m + T/2.
- (28): d = m − 4T.
- (29): m + T/2 ≤ 3T + 2m − 8T, also m ≥ 11T/2.
- (30): T = 2k, m ≥ 11(5m − r), also 11r ≥ 54m.
- (31): d = (3n − 6T − b) − (m + n − T + h) = 2n − 5T − m − h − b.
- (32): Einsetzen in (24) ergibt 2n ≤ 8n − 14T − 4m − h − b, also 6n ≥ 14T + 4m + h + b.
- (33): 7 · (12) gibt 7r = 21n + 14m − 14T + 14h ≥ 15n + 18m + 15h + b.
- (34): Mit n = 6m − r + 2σ folgt 22r ≥ 108m + 30σ + 15h + b.

Alle Koeffizienten von σ, h, b sind positiv. Gleichheit verlangt also σ = h = b = 0 und Gleichheit in (24). Das trägt.

**hergeleitet.** §5.3: m = 11T/2, n = 6T, d = 3T/2, j = m + n − T = 21T/2, r = n + 2j = 27T, k = 5m − r = T/2. Die Aufteilung in 3T reine und 3T umgeleitete Terme setzt genau drei reine Terme je Atom voraus. Im Gleichheitsfall erzwingt das h = 0: rk Λ = 2n, und ein doppelter reiner Term läge im Kern. Das trägt.

## 5. Punkt 5: Abgleich am 486er

**gerechnet.** Eigenes Python-Programm (Anhang), unabhängig von Dots JavaScript. Es liest F108 aus `KernsatzEnd.lean`, das Netz (`netPt`, `missing`, `Pure`, `redir`) nach `KernsatzNet.lean`, Sterne und Gewichte nach `KernsatzF.lean` (`star`, `wt`: Umleitungsgewicht e_a + e_b) und die Ecken nach `KernsatzAlgebra.lean` (W_0 = g sᵀ, W_1 = h ρᵀ, W_2 = (g + h)(ρ − s)ᵀ). Z ist der Kern der Gewichtsrelationen, eine Zeile je Paar aus Stern und Atom (wie Dot §1). Gerechnet über GF(1009) mit (b, t) = (2, 3), über GF(10007) mit (7, 11) und über 𝔽₃ mit (2, 1). Alle drei Läufe geben dieselben Zahlen:

| Größe | Wert | Astra-Vorhersage (T = 18) |
|---|---|---|
| n (rein / umgeleitet) | 108 (54 / 54) | 6T (3T / 3T) |
| rk R, m | 117, 99 | m = 11T/2 = 99 |
| j, Σ dim D_v = 3n − j | 189, 135 | 21T/2 = 189; 6T + d = 135 |
| Σ_O q_v, d, b | 108, 27, 0 | 6T, 3T/2, 0 |
| T = dim D | 18; D ist genau der Spann der 18 Gewichtskoordinaten | 18 |
| σ, h | 0, 0 | 0, 0 |
| r, k | 486, 9 | 27T, T/2 |
| Rang in (3) | 297 = 3m | voller Ausgaberang |
| rk Λ | 216 = 2n | (16) |
| rk Λ_w | 216 = 6T + 4d | Gleichheit in (22) |
| dim P | 108 = 6T | Gleichheit in (21) |
| Gruppen (v, L) | 54; je dim W_{v,L} = 1 und modulo P genau 2; Summe 108 = 4d | Gleichheit in (20) und (22) |
| q_v alt / neu | 12 / 1; jeder alte Stern liegt in 12 der 18 P_t | (17) |
| j_v alt / neu | 18 / 1 | |

**gerechnet.** Bedingungen aus §4.1: Jedes Atom hat sechs Punkte (das Komplement der drei fehlenden), drei nicht konkurrente reine Seiten, und jede Netzgerade mit drei Punkten aus P_t ist eine Seite (Bedingung 1 mit Nichtentartung). Die alten Sterne jedes Terms liegen in P_t für jedes t des Gewichtsträgers (Bedingung 3). Jeder Umleitungsterm hat zwei alte Sterne und einen neuen (Bedingung 4). Die Farben sind verschieden und hängen nur vom Stern ab (Bedingung 5). Die Zusatzbedingung aus 3.2 ist erfüllt. Jeder Umleitungsterm liegt auf einer Geraden, die für das eine Atom des Paars Seite ist (`partner_pure`) und für das andere nicht (`redir_eq`). Beide Fälle S und N aus 3.4 kommen also vor.

**gerechnet.** Damit ist der 486er ein Gleichheitsfall von (22) und (25): n = 108 = 3T + 2d = 54 + 54. Das deckt sich mit der Nachrechnung des Begleitchats am Ende von Astras Datei.

## 6. Punkt 6: §8.3–8.4

**gerechnet.** 108 · 98 − 22 · 481 = 10584 − 10582 = 2. Für (m, r) = (98, 481) ist k = 9, T = 18, n = m + T/2 = 107, j = 98 + 107 − 18 = 187, r = 107 + 374 = 481, d = 98 − 72 = 26. Nach (25) ist n ≤ 54 + 52 = 106 < 107. Es fehlt genau ein Term Kapazität, (43) stimmt.

**hergeleitet.** (44): Jeder Ausnahmeterm hat dim E_i = 2 und trägt also höchstens 2 zum Rang bei. Das ist trivial richtig. Die Gruppenschranke (20)/(22) für die gewöhnlichen Umleitungen bleibt, denn W_{v,L} wird nur über Umleitungen gebildet, und q_v kann durch Ausnahmeterme nur wachsen (das steckt in d). Die Elimination ändert sich nur um −2B: 6n ≥ 14T + 4m + h + b − 2B, also 22r ≥ 108m + 30σ + 15h + b − 2B. Plausibel ist das unter der von Astra ausdrücklich genannten Annahme, dass Ausnahmeterme (17) und (18) unverändert lassen. Das heißt insbesondere: Ihre alten Sterne erfüllen Bedingung 3, und sie tragen keine neue alte Gewichtsdimension bei. Für einen Term mit einem alten und zwei neuen Sternen ist das naheliegend, aber nicht automatisch. (45) und die Tabelle: 481/98 → 2/2 = 1; 485/99 → 22/2 = 11; 122/25 → 16/2 = 8; 103/21 → 2/2 = 1. Gerechnet, stimmt. Das gilt mit der Reparatur aus 3.2. Ohne sie wäre B ≥ 1 für 481/98 nicht hergeleitet.

## 7. Offen

- Ob ein Ceva-Punkt (3.2) in einer sonst gleichen Bauart unter 54/11 führen kann. Die Rechnung oben gibt dafür nur die schwächere Schranke 93/19.
- Die Annahme „übrige Gewichts- und Sternrechnung unverändert“ in §8.4 ist für konkrete Ausnahmetypen einzeln zu prüfen.

Lesehinweis nach `CLAUDE.md` Regel 12: Außer dem Auftrag und den oben genannten Dateien habe ich das Ende von `STATUS.md` gesehen (Sperren, Verweise). Daraus ist nichts in diese Gegenlesung eingeflossen. Das Projektgedächtnis hat nichts eingeblendet.

---

## Anhang: Programm `kap486.py`

Aufruf vom Wurzelverzeichnis: `python3 -I kap486.py lean/YangBounds/KernsatzEnd.lean 1009 2 3` (ebenso `10007 7 11` und `3 2 1`). Nur die Python-Standardbibliothek, Laufzeit etwa 30 s.

Ausgabe (alle drei Läufe gleich):

```
n = 108  pure = 54
rk R = 117  m = 99
j = 189  sum dim D_v = 135  (3n - j = 135 )
sum_O q_v = 108  d = 27  b = 0
T = 18  sigma = 0  h = 0  r = n + 2j = 486  k = 5m - r = 9
rank(weight columns) = 18  rank(D + weight columns) = 18
span (3): rank = 297  of 3m = 297  (rows: 297 )
rk Lambda = 216  (2n = 216 )   rk Lambda_w = 216  (6T+4d = 216 )
dim P = 108  (6T = 108 )
groups (v,L): 54  max (dim mod P, dim W_vL): (2, 1)  all <= 2 dim W: True  sum of group dims: 108
cond 1 (triangle, 6 points, 3 non-concurrent sides, nondegeneracy): True
cond 3 (old stars in P_t for weight support): True
cond 4 (redirect: two old, one new star): True
q_v for old stars: [12]  #atoms per old star: [12]
q_v for new stars: [1]  j_v new: [1]  j_v old: [18]
(19): max #lines through p_v with two P_t points: support atoms 2  all atoms 2
```

```python
#!/usr/bin/env python3
"""Check of Astra's capacity bound (astra-32m-dichte-netze.md, sections 1-5) on F108.

Reads F108 from lean/YangBounds/KernsatzEnd.lean and the net from KernsatzNet.lean
(netPt, missing, Pure, redir as defined there), realises it with famPt/famNrm over GF(p),
builds the right space Z as kernel of the weight relations (Satz F), and computes
j_v, D_v, q_v, b, T, h, sigma, the span condition (3), rk Lambda, rk Lambda_w, dim P,
the group bounds of (22), and the class conditions of section 4.1.
Usage: python3 -I kap486.py path/to/KernsatzEnd.lean P b t
"""
import re, sys, itertools

src = open(sys.argv[1]).read()
P = int(sys.argv[2]); B_ = int(sys.argv[3]); T_ = int(sys.argv[4])
md = lambda x: x % P
inv = lambda x: pow(x % P, P - 2, P)

def rref(rows, ncols):
    """returns (pivot rows dict col->row) in reduced echelon form"""
    piv = {}
    order = []
    for r in rows:
        v = [md(x) for x in r]
        for c in order:
            if v[c]:
                f = v[c]; pr = piv[c]
                v = [md(a - f * b) for a, b in zip(v, pr)]
        lead = next((i for i, x in enumerate(v) if x), None)
        if lead is None:
            continue
        u = inv(v[lead]); v = [md(x * u) for x in v]
        for c in order:
            pr = piv[c]
            if pr[lead]:
                f = pr[lead]; piv[c] = [md(a - f * b) for a, b in zip(pr, v)]
        piv[lead] = v; order.append(lead)
    return piv

def rank(rows, ncols):
    return len(rref(rows, ncols))

def nullspace(rows, ncols):
    piv = rref(rows, ncols)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for c, pr in piv.items():
            v[c] = md(-pr[f])
        basis.append(v)
    return basis

# ---- parse F108
sE = src.split("def F108 :")[1].split("redir_eq")[0]
atoms = [tuple(map(int, m)) for m in re.findall(r"\.inl \((\d), (\d), (\d)\)", sE.split("valid")[0])]
col = list(map(int, re.search(r"col := !\[([^\]]*)\]", sE).group(1).split(",")))
red = [tuple(map(int, m)) for m in re.findall(r"!\[(\d+), (\d+)\]", sE.split("red :=")[1].split("line :=")[0])]
lnp = [((int(a), int(b)), (int(c), int(d))) for a, b, c, d in
       re.findall(r"!\[\((\d), (\d)\), \((\d), (\d)\)\]", sE.split("line :=")[1])]
assert len(atoms) == 18 and len(col) == 27 and len(red) == 27 and len(lnp) == 27

# ---- net (KernsatzNet.lean)
def netPt(tau, c):
    return (c, [tau[0], (tau[1] - tau[0]) % 3, tau[1]][c])
lines = [(i, k) for i in range(3) for k in range(3)]
ptsI = [(c, i) for c in range(3) for i in range(3)]
def on(x, tau): return netPt(tau, x[0]) == x
def missing(a): return {(0, a[0]), (1, a[1]), (2, a[2])}
def pure(a, tau): return all(netPt(tau, c) not in missing(a) for c in range(3))
def redir(a, X):
    for tau in lines:  # allLn order
        if netPt(tau, X) == (X, a[X]) and all(netPt(tau, c) not in missing(a) for c in range(3) if c != X):
            return tau
    return None

# ---- realisation (KernsatzEnd.lean famPt / famNrm)
b, t = B_, T_
famPt = [[[1, 0, 0], [0, 0, 1], [b, b + t * (b - 1), t]],
         [[0, 1, 0], [b, 1, -1], [1, 1, t]],
         [[1, 1, 0], [0, 1, -1], [b, 1, t]]]
famNrm = [[[0, 0, 1], [0, 1, 1], [0, t, -1]],
          [[1, -1, 0], [1, 0, 0], [1, -b, 0]],
          [[1, -1, b - 1], [-1 - t, 1, 1], [t, 0, -b]]]
pt = {x: [md(v) for v in famPt[x[0]][x[1]]] for x in ptsI}
nrm = {tau: [md(v) for v in famNrm[tau[0]][tau[1]]] for tau in lines}
dot = lambda u, v: md(sum(a * c for a, c in zip(u, v)))
cross = lambda a, c: [md(a[1] * c[2] - a[2] * c[1]), md(a[2] * c[0] - a[0] * c[2]), md(a[0] * c[1] - a[1] * c[0])]
for x in ptsI:
    for tau in lines:
        assert (dot(nrm[tau], pt[x]) == 0) == on(x, tau), "faithfulness"

# ---- stars: ('o', point) old, ('n', q) new
starPt = {('o', x): pt[x] for x in ptsI}
starCol = {('o', x): x[0] for x in ptsI}
for q in range(27):
    starPt[('n', q)] = cross(nrm[lnp[q][0]], nrm[lnp[q][1]])
    starCol[('n', q)] = col[q]

# ---- terms
terms = []  # dict(stars[3], line, wt dict, kind, atomsupport)
for a_idx, a in enumerate(atoms):
    for tau in lines:
        if pure(a, tau):
            terms.append(dict(stars=[('o', netPt(tau, c)) for c in range(3)], line=tau,
                              wt={a_idx: 1}, kind='pure'))
for q in range(27):
    for s in range(2):
        tau = lnp[q][s]
        assert redir(atoms[red[q][s]], col[q]) == tau, "redir_eq"
        assert pure(atoms[red[q][1 - s]], tau), "partner_pure"
        st = [('n', q) if c == col[q] else ('o', netPt(tau, c)) for c in range(3)]
        terms.append(dict(stars=st, line=tau, wt={red[q][0]: 1, red[q][1]: 1}, kind='redir', q=q))
n = len(terms)
Tn = len(atoms)
print("n =", n, " pure =", sum(1 for x in terms if x['kind'] == 'pure'))

# frames: g = alpha*corner0, h = beta*corner1, g + h = corner2
for tm in terms:
    A, Bv, C = [starPt[s] for s in tm['stars']]
    done = False
    for i0, i1 in itertools.combinations(range(3), 2):
        d = md(A[i0] * Bv[i1] - A[i1] * Bv[i0])
        if d:
            al = md((C[i0] * Bv[i1] - C[i1] * Bv[i0]) * inv(d))
            be = md((A[i0] * C[i1] - A[i1] * C[i0]) * inv(d))
            g = [md(al * x) for x in A]; h = [md(be * x) for x in Bv]
            assert al and be and all(md(C[k] - g[k] - h[k]) == 0 for k in range(3))
            tm['g'], tm['h'] = g, h; done = True; break
    assert done
    tm['lam'] = nrm[tm['line']]
    for s in tm['stars']:
        assert dot(tm['lam'], starPt[s]) == 0

# ---- incidence of stars
stars = sorted(starPt)
I = {s: [] for s in stars}
for i, tm in enumerate(terms):
    assert len(set(tm['stars'])) == 3
    assert sorted(starCol[s] for s in tm['stars']) == [0, 1, 2], "colours"
    for k, s in enumerate(tm['stars']):
        assert starCol[s] == k
        I[s].append((i, k))

# corner functional on K^{2n} (coords rho_i = i, s_i = n+i): colour0: s, colour1: rho, colour2: rho - s
def zfun(i, k):
    v = [0] * (2 * n)
    if k == 0: v[n + i] = 1
    elif k == 1: v[i] = 1
    else: v[i] = 1; v[n + i] = P - 1
    return v

# ---- Z: kernel of weight relations (one row per star and atom)
R = []
for s in stars:
    ats = set(a for (i, k) in I[s] for a in terms[i]['wt'])
    for a in ats:
        row = [0] * (2 * n)
        for (i, k) in I[s]:
            w = terms[i]['wt'].get(a, 0)
            if w:
                row = [md(x + w * y) for x, y in zip(row, zfun(i, k))]
        R.append(row)
U = nullspace(R, 2 * n)  # basis of Z inside K^{2n}
m = len(U)
print("rk R =", 2 * n - m, " m =", m)
# z_{iv} as vectors in K^m (coordinates w.r.t. U)
def zvec(i, k):
    f = zfun(i, k)
    return [dot(f, u) for u in U]

# ---- local data
jv, Dv, qv = {}, {}, {}
for s in stars:
    Zs = [zvec(i, k) for (i, k) in I[s]]
    jv[s] = rank(Zs, m)
    # D_v: relations a with sum a_i z_i = 0 -> nullspace of transpose
    ZT = [[Zs[r][c] for r in range(len(Zs))] for c in range(m)]
    Dv[s] = nullspace(ZT, len(Zs))
    assert len(Dv[s]) == len(Zs) - jv[s]
    W = [[terms[i]['wt'].get(a, 0) for a in range(Tn)] for (i, k) in I[s]]
    qv[s] = rank(W, Tn)
j = sum(jv.values())
bexc = sum(len(Dv[s]) - qv[s] for s in stars)
old = [s for s in stars if s[0] == 'o']; new = [s for s in stars if s[0] == 'n']
d = sum(qv[s] for s in new)
print("j =", j, " sum dim D_v =", sum(len(Dv[s]) for s in stars), " (3n - j =", 3 * n - j, ")")
print("sum_O q_v =", sum(qv[s] for s in old), " d =", d, " b =", bexc)
# weight relations contained in D_v?
for s in stars:
    for a in range(Tn):
        col_a = [terms[i]['wt'].get(a, 0) for (i, k) in I[s]]
        if any(col_a):
            tot = [0] * m
            for (i, k), c in zip(I[s], col_a):
                tot = [md(x + c * y) for x, y in zip(tot, zvec(i, k))]
            assert not any(tot)

# ---- global D and T
# a in K^n with a|_{I_v} in D_v for all v  <=>  a|_{I_v} orthogonal to S_v = rowspace of z's^T ...
# equivalently: sum_{i in I_v} a_i z_{iv} = 0 for all v
rowsD = []
for s in stars:
    for c in range(m):
        row = [0] * n
        for (i, k) in I[s]:
            row[i] = md(row[i] + zvec(i, k)[c])
        rowsD.append(row)
Dglob = nullspace(rowsD, n)
Tdim = len(Dglob)
sig = n + j - 3 * m
hh = j - n + Tdim - m
print("T =", Tdim, " sigma =", sig, " h =", hh, " r = n + 2j =", n + 2 * j, " k = 5m - r =", 5 * m - (n + 2 * j))
# D equals span of the 18 weight coordinate vectors?
Wcols = [[terms[i]['wt'].get(a, 0) for i in range(n)] for a in range(Tn)]
print("rank(weight columns) =", rank(Wcols, n), " rank(D + weight columns) =", rank(Dglob + Wcols, n))

# ---- span condition (3)
out = []
for i, tm in enumerate(terms):
    rho = zvec(i, 1)
    out.append([md(x * y) for x in tm['g'] for y in rho])
for s in stars:
    Zs = [zvec(i, k) for (i, k) in I[s]]
    piv = rref(Zs, m)
    for dvec in piv.values():
        out.append([md(x * y) for x in starPt[s] for y in dvec])
print("span (3): rank =", rank(out, 3 * m), " of 3m =", 3 * m, " (rows:", len(out), ")")

# ---- Lambda and Lambda_w
# basis of E_i: c = e_{v0} - e_{v2}, e_{v1} - e_{v2}
Ebasis = []
for i, tm in enumerate(terms):
    for kk in (0, 1):
        c = {tm['stars'][kk]: 1, tm['stars'][2]: P - 1}
        Ebasis.append((i, c))
def lam_image(i, c, relspace):
    """vector in ⊕_v (K^3)^* ⊗ R_v^*; relspace[s] = list of relation vectors indexed by I[s]"""
    vec = []
    for s in stars:
        pos = {ii: p for p, (ii, k) in enumerate(I[s])}
        cv = c.get(s, 0)
        for a in relspace[s]:
            coef = md(cv * a[pos[i]]) if (cv and i in pos) else 0
            vec.extend(md(coef * x) for x in terms[i]['lam'])
    return vec
def wrel(s):
    rows = []
    for a in range(Tn):
        colv = [terms[i]['wt'].get(a, 0) for (i, k) in I[s]]
        if any(colv): rows.append(colv)
    return list(rref(rows, len(I[s])).values())
Wrel = {s: wrel(s) for s in stars}
ncod = 3 * sum(len(Dv[s]) for s in stars)
LamRows = [lam_image(i, c, Dv) for (i, c) in Ebasis]
rkL = rank(LamRows, ncod)
LamWRows = [lam_image(i, c, Wrel) for (i, c) in Ebasis]
rkLw = rank(LamWRows, 3 * sum(len(Wrel[s]) for s in stars))
print("rk Lambda =", rkL, " (2n =", 2 * n, ")   rk Lambda_w =", rkLw, " (6T+4d =", 6 * Tdim + 4 * d, ")")
pureRows = [LamWRows[e] for e, (i, c) in enumerate(Ebasis) if terms[i]['kind'] == 'pure']
dimP = rank(pureRows, len(LamWRows[0]))
print("dim P =", dimP, " (6T =", 6 * Tn, ")")
# groups (v, L) modulo P
groups = {}
for e, (i, c) in enumerate(Ebasis):
    tm = terms[i]
    if tm['kind'] == 'redir':
        groups.setdefault((('n', tm['q']), tm['line']), []).append(e)
gmax = []
for key, es in groups.items():
    vs = [terms[Ebasis[e][0]] for e in es]
    dimW = rank([[tm['wt'].get(a, 0) for a in range(Tn)] for tm in vs], Tn)
    gdim = rank(pureRows + [LamWRows[e] for e in es], len(LamWRows[0])) - dimP
    gmax.append((gdim, dimW))
print("groups (v,L):", len(groups), " max (dim mod P, dim W_vL):", max(gmax), " all <= 2 dim W:",
      all(g <= 2 * w for g, w in gmax), " sum of group dims:", sum(g for g, w in gmax))

# ---- class conditions 4.1
Pt_ = {a: [('o', x) for x in ptsI if x not in missing(atoms[a])] for a in range(Tn)}
ok1 = True
for a in range(Tn):
    sides = [tau for tau in lines if pure(atoms[a], tau)]
    pts6 = set(x for (_, x) in Pt_[a])
    if len(sides) != 3: ok1 = False
    if set(netPt(tau, c) for tau in sides for c in range(3)) != pts6: ok1 = False
    common = set.intersection(*[set(netPt(tau, c) for c in range(3)) for tau in sides])
    if common: ok1 = False  # concurrent
    # nondegeneracy: every net line with 3 points in P_t is a side
    for tau in lines:
        if all(netPt(tau, c) in pts6 for c in range(3)) and tau not in sides: ok1 = False
print("cond 1 (triangle, 6 points, 3 non-concurrent sides, nondegeneracy):", ok1)
ok3 = all(s in Pt_[a] for tm in terms for a in tm['wt'] for s in tm['stars'] if s[0] == 'o')
print("cond 3 (old stars in P_t for weight support):", ok3)
ok4 = all(sum(1 for s in tm['stars'] if s[0] == 'n') == 1 for tm in terms if tm['kind'] == 'redir')
print("cond 4 (redirect: two old, one new star):", ok4)
print("q_v for old stars:", sorted(set(qv[s] for s in old)), " #atoms per old star:",
      sorted(set(sum(1 for a in range(Tn) if s in Pt_[a]) for s in old)))
print("q_v for new stars:", sorted(set(qv[s] for s in new)), " j_v new:", sorted(set(jv[s] for s in new)),
      " j_v old:", sorted(set(jv[s] for s in old)))

# ---- geometric lemma (19): for every new star v and atom t of its support, count all lines
# through p_v containing two points of P_t different from p_v (all 15 pairs of the six points)
def proj_eq(u, v):
    return all(md(u[a] * v[c] - u[c] * v[a]) == 0 for a in range(3) for c in range(3))
worst = 0; worst_all = 0
for v in new:
    p = starPt[v]
    sup = set(a for (i, k) in I[v] for a in terms[i]['wt'])
    for a in range(Tn):
        six = [pt[x] for (_, x) in Pt_[a]]
        lns = []
        for u1, u2 in itertools.combinations(six, 2):
            if proj_eq(u1, p) or proj_eq(u2, p): continue
            L = cross(u1, u2)
            if dot(L, p) == 0 and not any(proj_eq(L, M) for M in lns):
                lns.append(L)
        worst_all = max(worst_all, len(lns))
        if a in sup: worst = max(worst, len(lns))
print("(19): max #lines through p_v with two P_t points: support atoms", worst, " all atoms", worst_all)
```
