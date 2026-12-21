Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: binärer Abstieg und Ausschluss des Modulprofils 13.5

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus-gegenlesung-binaerer-abstieg.md`, Auftragsnummer `opus-gegenlesung-binaerer-abstieg`.

**Gegenstand:** Dots `chatgpt-3213-modulprofil-13-5-ausschluss.md` mit `chatgpt-3213-modulprofil-13-5-ausschluss/pruefer.js`.

**Lesestand:** Der erste Commit auf `main` mit dem Auftrag ist `4d63fc355b55f8391ab702a9fe4fdb553f824a55`. Gearbeitet habe ich am Stand `b45d3b4` (Merge von #1821, der diesen Commit enthält).

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Ein Rechenblock unter fünf Minuten: Dots Prüfer, mein Gegenprüfer, der Zusatzlauf und eine Stichprobe.

**Belegarten.**
- *hergeleitet*: eigene Herleitung in diesem Bericht, nicht in Lean.
- *nachgerechnet*: von meinem Programm in `opus-gegenlesung-binaerer-abstieg/` bestätigt. Das Programm ist eigenständig geschrieben, mit anderer Eichung als Dot.
- *übernommen (Fundstelle)*: ein Lean-Satz oder eine Prosaaussage, die ich nur an der Quelle nachgesehen und nicht neu geprüft habe.

Alle Aussagen sind behauptet. Geprüft ist nichts.

**Gelesen:** `CLAUDE.md`; `PROTOKOLL.md` §5; den Kopf von `STATUS.md`; die Liste unter `versuche/` (zu diesem Ansatz kein Eintrag); Dots Bericht und Prüfer; `begleitchat-lauf-modulprofil-13-5-ausschluss.txt`; die Eingangsquellen aus Dots §1 an den genannten Stellen: `chatgpt-f2-kubik-m12-15.md` §§1–2, `chatgpt-3213-ausnahmegerade-hankel.md` §1, `chatgpt-restprofile-9-11.md` §0, `chatgpt-m19-f2.md` §§1–4, `uebergabe-chatgpt.md` §§1, 4.3 und 5.1, `paket-11/bericht-11.md`. In Lean: `SlopeFrame.lean` (`Moves`), `SlopeBrentFixed.lean` (`brentU`, `brentQ`, `directionalU`), `SlopeQuadratic.lean` (`psi`), `SlopeFiberK52.lean`, `SlopeHasse.lean` und `SlopeSixtyThreeCharTwo.lean` (`quadratic_budget_two`) im Hauptbaum, dazu meine Pakete `paket-lemma-f` und `paket-f2-rest` unter `erkundung/char2-allgemein/lean/`. `opus-binaerer-schritt-m10-12.md` habe ich nur über meinen Lean-Bericht `opus-lean-lemma-f.md` herangezogen.

## Kurzantwort

| Punkt | Urteil |
|---|---|
| 1. Eingänge | **trägt.** Alle Eingänge stehen an den genannten Stellen und gelten für das Tupel. Die Fehlerfreiheiten stehen im Lean-Hauptbaum. Lemma F, 6n ≤ dim S und die Profilzeile stehen in meinen Paketen. |
| 2. Binäres H | **trägt mit Präzisierung.** Der Abstieg braucht auch den binären rechten Faktor β. Das Lean-Prädikat `BinaryFrame` hält nur α fest. |
| 3. Binäre Ergänzung | **trägt.** Die Identitäten (1), die Isomorphie zu J und die Eichung lassen sich Zeile für Zeile nachvollziehen. Ein binärer Vertreter verliert keine Bedingung, denn danach wird nur τ ∉ HP₁ benutzt. |
| 4. Punktkerne, Zeilen | **trägt mit Präzisierung.** Dass die Kerne H_P⁰ binär sind, ist nicht gezeigt. Man kommt aber ohne diese Aussage aus: Mit den binären Kernen K_P ⊆ H_P⁰ ergeben sich dieselben Parallelitätsbedingungen. Der gemischte Rang drei erzwingt Σ dim K_P ≥ 3. Augmentierte Zeile und Vollständigkeit tragen. |
| 5. Prüfer | **trägt.** Er testet genau §3. Sein Lauf ist zeichengleich mit dem Begleitchat-Lauf. Mein Gegenprüfer bestätigt das Maximum 12, auch über alle Platzierungen ohne GL₃-Reduktion. Über alle binären Kernsummen 0 bis 4 bleibt das Maximum bei höchstens 13 < 15, mit und ohne Filter. |

Insgesamt ist der Ausschluss von 13.5 relativ zu den übernommenen Eingängen schlüssig. Ich habe keine Lücke gefunden, die das Ergebnis berührt.

---

# Teil 1: Urteil

## Punkt 1: Übernommene Eingänge (trägt)

**Übernommen (Fundstelle), Arithmetik nachgerechnet von Hand.** In `chatgpt-f2-kubik-m12-15.md` §2 steht Zeile 13.5 = `(4,1,0,0,3,4,0)`, dim K″ = 40, Abgleich „Rest“. Mit r = 64, m = 13 gelten:
- x = 5·64 − 24·13 = 8 = v + g + 2d + 2e + h* = 4 + 1 + 0 + 0 + 3;
- dim K′ = 25, dim S = 24, ρ_J = 39 − 24 = 15, dim C = 3m + g + d = 40;
- h* = ρ_J − 3n + s = 3.

Die Übersetzung (ℓ,h,n,k) = (12−g, 13−n, n, 39+g+d) aus §1 gibt (11, 9, 4, 40), und 51 − ℓ = 40 = k.

| Eingang bei Dot | Quelle (Prosa) | Lean |
|---|---|---|
| Profil 13.5 in der binären Restliste | f2-kubik §2 | `binary_rest_profile_thirteen` (`erkundung/char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean`), mein Paket, nicht im Hauptbaum |
| C = K″ ist unter den Multiplikatoren stabil | Hankel §1 (Modulgleichheit) | bei d = 0 direkt `zero_d_isAModule` (T-66), Hauptbaum `SlopeFiberK52.lean`. Der Hankel-Eingang wird damit nicht gebraucht. |
| F^Ω ⊆ C | m19 §1 | `zero_d_omega_le_Kpp` (T-67), Hauptbaum `SlopeFiberK52.lean` |
| S ∩ L₀ = 0, also S ∩ F^Ω = 0 | uebergabe §4.3 (L1) | `zero_d_inf_eq_bot` (privat, `SlopeFiberK52.lean`). Unmittelbar: `zero_d_S_inf_Usp` (öffentlich, `SlopeHasse.lean`), S ⊓ U = ⊥ |
| beide Brent-Fehler auf J³₀ sind null | m19 §1, bericht-11 | `zero_d_brentU` (T-69), `zero_d_brentQ` (T-70′), Hauptbaum. `brentU j = Σ aᵢπ(jᵢ) − Θ j`, `brentQ j = Σ bᵢπ(jᵢ)` als Vektoren in F^r, also überall, auch auf Y |
| π(aᵢh) = aᵢπ(h) + cᵢh | restprofile §0 (2) | `zero_brent_directional` (T-71a): `directionalU = 0`, Hauptbaum |
| π(h) = b₀h auf Ω | restprofile §0 (3) | `zero_brent_quadratic_budgets` (T-71b): `bE = 0`, also `psi = 0`, Hauptbaum |
| s = 0, dim Δ(H³) = 3n = 12 | restprofile §0 (1) | `zero_d_s_eq_zero`, Hauptbaum `SlopeHasse.lean` |
| Lemma F (J ⊕ a₁²J ⊕ a₂²J direkt) | opus-binaerer-schritt §§1–2 | `diag_injective`, `binary_DH_eq_bot` in `paket-lemma-f`, mein Paket |
| HP₂ = S, Auswertung von H ⊗ P₂ injektiv | restprofile §0, f2-kubik Q0 | `six_n_le_S` (`paket-lemma-f/BinaryZeroD.lean`). Im Beweis steht 6n ≤ dim HP₂ aus `quadratic_budget_two` (Hauptbaum) und `HP2_le_S`. Bei dim S = 24 = 6n folgen Gleichheit und Injektivität. Die Zwischenungleichung ist kein eigener Satz. |
| Θ injektiv auf J³₀, Bild auf Ω | restprofile §0 (1) | `theta_inj_zero` (privat, `SlopeQuadratic.lean`). Z ⊆ F^Ω, weil c₁, c₂ auf Y verschwinden. |
| Rahmen mit FE, Scherung, binäres α | uebergabe §5.1 | `Moves` (`SlopeFrame.lean`), `binary_moving_frame` und `BinaryFrame` (`paket-lemma-f`) |

**Hergeleitet.** Die Folgerungen in Dots §1 stimmen:
- S ∩ F^Ω = 0 folgt aus F^Ω ⊆ C und S ∩ L₀ = 0.
- Es gilt |Ω| ≥ dim Z = 15, und C ⊇ S ⊕ F^Ω gibt |Ω| ≤ 40 − 24 = 16.
- Die lineare Auswertung ist injektiv, also dim HP₁ = 12 und J = HP₁ ⊕ Fτ.

Die Schreibweise „π(h) = b₀h auf Ω“ ist ψ = 0, nicht nur dim ψ(H) klein. In Lean steht das als `bE = 0`.

## Punkt 2: Binäres H, 𝓜 ⊗ F ≅ H (trägt mit Präzisierung)

**Übernommen (Fundstelle).** `Moves` legt den Rahmen fest:
- a = (A + zB)/(A₀ + zB₀) und b = B/(A₀ + zB₀);
- p unverändert, q_z = q − z·p.

Davor baut `frame_gen_binary` einen Ausgangsrahmen mit α_t(X) = ν_t Σ c_t(S X T), c binär, S, T, ν über RatFunc K. Das ist genau Dots Ansatz: innere Basis v = T(1,z), w = T(0,1), äußere Basis S, Stellenfaktoren λ_t, ν_t.

**Hergeleitet.** Die Vertauschung der inneren Richtungen stimmt. Setzt man R(x) = x₁β₁ + x₀β₂ (Zeilen β₁ = p, β₂ = q), so gilt für eine innere Basis (v, w) in Charakteristik zwei:
- die zweite Zeile des neuen Faktors ist R(v)/det;
- die erste Zeile ist R(w)/det.

In `Moves` ist det = 1, mit q_z = R(1,z) und p = R(0,1).

**Hergeleitet, Richtung H → 𝓜 ⊗ F.** Es sei h ∈ H und y_i = q⁻¹(aᵢh). Dann gilt B R_t(v) = (h_t/ν_tλ_t)·L_t(v). Die Zeile w folgt aus p(y_i) = π(aᵢh):
- Auf Ω gilt π(aᵢh) = aᵢπ(h) + cᵢh = bᵢh, wegen ψ = 0 und u = 0. Also ist B R_t(w) = (h_t/ν_tλ_t)·L_t(w), mit demselben Skalar.
- Auf Y ist cᵢ = 0, also π(aᵢh) = aᵢπ(h). Beide Spalten liegen in F·P_t.

**Hergeleitet, Richtung 𝓜 ⊗ F → H.** Hier wird nur die Spalte v gebraucht. Aus B R_t(v) ∈ F·L_t(v) folgt q(y_i) = aᵢ q(y₀) im normierten Rahmen. Dabei ist L_t(v) ≠ 0 auf allen Stellen, wegen `a0_ne_zero`.

Die Bedingungen von 𝓜 sind lineare Gleichungen mit Koeffizienten in F₂, in den Unbekannten (B, η_t, ρ_t). Ihr Lösungsraum über F ist daher 𝓜 ⊗ F. Injektivität folgt aus der von q. Die Formel für h_ν stimmt, mit λ_t = (S L_t(v))₀ bis auf ν_t.

**Präzisierung.** Der Abstieg braucht neben α auch den **rechten Faktor β binär**, und zwar bis auf Stellenfaktoren und den globalen inneren Wechsel T⁻¹. Für ein Verfahren über F₂ gilt das. Aber `BinaryCoeffs` und `BinaryFrame` in meinem Paket halten nur α fest. Eine Lean-Fassung bräuchte also ein erweitertes Rahmenprädikat. Mathematisch ist das kein Einwand.

## Punkt 3: Binäre Ergänzung (trägt)

**Hergeleitet.** Ich habe (1) Koeffizient für Koeffizient nachvollzogen. Für τ = q(y) ∈ J gibt aᵢτ ∈ S = HP₂ eindeutige Q_{ν,i}. Der Lift jⱼ = Σ_{k≥j} c^{ν,i}_{jk} a_k h_ν − δ_{ij}τ liegt in J³₀, weil a_k h_ν ∈ J. Damit:
- **Koeffizient von s²:** die Ausgangsgleichung; nach Einsetzen von h_ν = ν_tλ_tη_t(B_ν) und τ_t = ν_t R_t(v)(y) folgt die erste Zeile von (1) bei X = v.
- **Koeffizient von st:** brentU = 0 und π(a_k h_ν) = b_k h_ν auf Ω geben Σ_ν h_ν·Pol(Q_{ν,i})(a,b) = aᵢπ(τ) + bᵢτ. Das Diagonalglied der Polarisation verschwindet in Charakteristik zwei.
- **Koeffizient von t²:** brentQ = 0 gibt Σ_ν h_ν Q_{ν,i}(b) = bᵢπ(τ).

Auf Y gibt die Ausgangsgleichung die zweite Zeile von (1) bei v, nach Kürzen von ν_tℓ_t(v)/λ_t. Wegen bⱼ = b₀aⱼ wird aus brentU = 0 die Gleichung Σ aⱼπ(jⱼ) = 0. Das ist dieselbe Zeile bei w, mit π(h_ν)_t = ν_tλ_tρ_t(B_ν)(w)/ℓ_t(v) und demselben Faktor. Die Gleichungen sind ausdrücklich Polynomidentitäten (Grad zwei auf Ω, linear auf Y), nicht bloße Punktproben.

Umkehrung: Es sei (y, Q) eine Lösung von (1) über F. Aus (1) bei v folgt aᵢq(y) = Σ h_ν Q_{ν,i}(a). Aus q(y) = 0 folgen y = 0 und Q = 0, wegen der injektiven Auswertung. Also ist der Lösungsraum über F isomorph zu J und hat Dimension 13; über F₂ ebenso.

**Hergeleitet, Eichung.** (Xℓ_ν, y = Σ_ν ℓ_νᵀB_ν) löst (1) direkt über F₂. Das Bild ist HP₁ mit Dimension 12 = 3n. Der Quotient hat über F₂ Dimension eins.

**Hergeleitet, kein Verlust einer Nichtnullbedingung.** Nach §2 werden von der Ergänzung nur zwei Dinge benutzt: (1) selbst, das für jedes Element des Lösungsraums gilt, und τ ∉ HP₁. Daran hängen J = HP₁ ⊕ Fτ und die Unabhängigkeit der drei Kreuzsyzygien. Jeder binäre Vertreter außerhalb der Eichung erfüllt beides. Es wird also nichts generisch gewählt und dann spezialisiert.

Der Schluss über die Kreuzsyzygien hängt an zwei Aussagen:
- Die Auswertung des Neun-Monom-Teils span{X_i²X_j} ist injektiv. Das folgt aus Lemma F und der injektiven linearen Auswertung.
- Dieser Teilraum ist invariant unter dem äußeren Basiswechsel (Frobenius).

Beides gilt längenunabhängig.

## Punkt 4: Punktkerne, Parallelität, augmentierte Zeile (trägt mit Präzisierung)

**Hergeleitet, Direktheit und Dimension.** Das Paritätsargument trägt auch über F:
- Aus Σ h_P = 0 entsteht eine H-wertige Quadrik Φ mit Φ(P) = h_P.
- Ihr Bild in S verschwindet auf jedem Y_P, denn dort ist a(t) ein Vielfaches von P und h_P|_{Y_P} = 0.
- Wegen S ∩ F^Ω = 0 ist das Bild null. Die Injektivität gibt dann Φ = 0.

Die Schranke 24 ≤ Σ dim H|_{Y_P} ≤ 25 trägt ebenfalls:
- Die sieben normierten Punktwerte (a₁, a₂) sind verschieden. Interpolation in a₁, a₂ erzeugt die Blockprojektionen in C (Modul).
- Den Anteil auf Ω zieht man mit F^Ω ⊆ C ab.
- dim C|_Y = 40 − |Ω| ≤ 25.

**Lücke in der Begründung, nicht im Ergebnis: „H_P⁰ ist binär“.** H_P⁰ ist der Kern von h ↦ h|_{Y_P}. In der B-Darstellung heißt das ρ_t(B)(v) = 0 für t ∈ Y_P, bei *einem* generischen v. Für B ∈ 𝓜 ⊗ F folgt daraus nicht ρ_t(B) = 0.
- Ist die binäre Matrix [ρ_t(·)(e₁); ρ_t(·)(e₂)] auf Y_P vom Rang u_P, so ist der Rang von ρ(·)(v) bei generischem v nur höchstens u_P.
- Gleichheit bräuchte, dass h|_{Y_P} = 0 auch π(h)|_{Y_P} = 0 erzwingt. Eine solche Identität auf Y habe ich in den Eingängen nicht gefunden. Auf Y gilt nur π(aᵢh) = aᵢπ(h).

**Hergeleitet, Reparatur.** Setze K_P = {B ∈ 𝓜 : ρ_t(B) = 0 für alle t ∈ Y_P}. Das ist binär, und K_P ⊗ F ⊆ H_P⁰.
1. *Direktheit:* Die K_P summieren direkt, weil die H_P⁰ es tun. Also ist κ := Σ dim K_P ≤ 4.
2. *Parallelität:* Setzt man die zweite Zeile von (1) bei t ∈ Y_P in das Kreuzprodukt mit P ein, folgt Σ_ν ρ_t(B_ν)(X)·(P × Q_ν(P)) = 0 für alle t und X. Damit liegt Σ_ν B_ν ⊗ (P × Q_ν(P)) in K_P ⊗ F₂³. In einer an ⊕K_P ⊕ Komplement angepassten binären Basis heißt das:
   - Q_ν ist an allen Punkten außer dem eigenen parallel.
   - Komplementvektoren sind an allen sieben Punkten parallel.

   Das sind genau die Mengen W[i] und `Wall` im Prüfer.
3. *Untergrenze:* Komplementvektoren haben gemischten Koeffizienten null. Den Rechenweg dazu gibt Dot selbst an; nachgerechnet: `WallMixedZero: true`. Der verlangte gemischte Rang drei erzwingt daher κ ≥ 3, und κ ∈ {3, 4} sind genau Dots zwei Fälle.

Ohne den Filter auf gemischten Rang drei sind auch κ = 0, 1, 2 möglich. Nachgerechnet: Dort ist das Maximum 12, ohne Filter bei κ = 4 ist es 13. Das Ergebnis hängt also weder an der Binarität von H_P⁰ noch am Filter.

**Hergeleitet, augmentierte Zeile.**
- *Koszul-Anteil:* Θ(Koszul_{ij}(h_ν)) = (a × b)_k h_ν ergibt N ⊗ η.
- *τ-Lift:* Θ = Σ h_ν bil(Q_{ν,i})(b,a) − bᵢτ ergibt den zweiten Teil.
- *Gemeinsamer Faktor:* Beide Teile tragen den Faktor (ν_t/λ_t)·det(v,w).
- *Basiswechsel:* φ(y,x) = bil(Q^η)(y,x) − yℓ(x) ist bilinear und auf der Geraden alternierend, weil bil(Q)(x,x) = Q(x) = xℓ(x). Unter einem Basiswechsel der Geraden skaliert der zweite Teil also mit derselben Determinante wie N.

Über F₂ ist die Determinante eins, also sind die Zeilen basisunabhängig. Nachgerechnet: an allen sechs geordneten Basen jeder Geraden, 2.628.948 Vergleiche ohne Abweichung.

Wechselt man den Eichvertreter, ändert sich der zweite Teil um eine globale lineare Funktion des N ⊗ η-Teils. Der Rang bleibt gleich (nachgerechnet: Stichprobe mit 3000 Fällen, keine Abweichung).

Zur Vollständigkeit:
- Jede Ω-Stelle liegt auf einer binären Geraden und trägt ein binäres η_t.
- Ihre tatsächliche Zeile ist ein Nichtnullvielfaches einer Zeile des Prüfers. Zeilen mit η_t = 0 sind null.
- Die fünfzehn J³₀-Erzeuger sind die zwölf Koszul-Syzygien (dim Δ(H³) = 3n − s = 12) und drei Lifts, unabhängig modulo HP₁³. Sie spannen J³₀ auf. Θ ist injektiv, also braucht es Rang 15.

## Punkt 5: Der Prüfer (trägt)

**Nachgerechnet.**
- *Lauf:* `node pruefer.js` mit Node 22, Exit 0, Assert erfüllt.
- *Übereinstimmung:* Die Ausgabe ist zeichengleich mit `begleitchat-lauf-modulprofil-13-5-ausschluss.txt`. Die Datei `pruefer.js` ist zeichengleich mit dem Anhang des Berichts.

**Hergeleitet: Was der Prüfer testet.**
- *Eichung:* `free` streicht X₀², X₀X₁, X₀X₂ in der Komponente 0. Das ist Dots Eichung.
- *Parallelität:* `W[i]` und `Wall` sind die Parallelitätsmengen. `mixed` ist Σ_P P × Q(P). Dass das gleich dem X₀X₁X₂-Koeffizienten von X × Q ist, rechnet mein Programm aus den Koeffizienten nach.
- *Zeilen:* `tab` ist der Zulässigkeitstest Q(x) = xℓ(x) auf der Geraden mit dem Zeilenwert bℓ(a) + bil(Q)(b,a). `L` nimmt die ersten zwei Punkte als Basis; das ist zulässig, weil die Zeile basisunabhängig ist.
- *Rang:* Gerechnet wird über alle Geraden und alle fünfzehn η ≠ 0.
- *Symmetrie:* `placements` nimmt je Bahn der 168 Kollineationen den lexikographisch kleinsten Vertreter.

Die Assert-Zeile prüft nur die zwei Fallzahlen und Maxima, nicht die Histogramme.

**Nachgerechnet, Gegenprüfer** (`opus-gegenlesung-binaerer-abstieg/gegenpruefer.js`, `zusatz.js`). Andere Eichung: X₂², X₀X₂, X₁X₂ in Komponente 2 gestrichen, Bijektivität geprüft. Die Zeilen stammen aus der Θ-Liftformel auf allen geordneten Basen. Gezählt wird über alle Platzierungen.

| Fall | Tupel | Maximum | Histogramm (Rang: Anzahl) |
|---|---:|---:|---|
| κ = 4, alle 210 Platzierungen | 355.488 | 12 | 9: 10.192, 10: 71.610, 11: 141.470, 12: 132.216 |
| κ = 3 plus Komplement, alle 84 | 16.128 | 12 | 9: 448, 10: 2.520, 11: 5.096, 12: 8.064 |
| κ = 4, nur Dots 7 kanonische | 10.752 | 12 | 334, 2.256, 4.292, 3.870, wie bei Dot |
| κ = 3 plus 1, nur Dots 4 kanonische | 672 | 12 | 22, 114, 200, 336, wie bei Dot |
| κ = 2 plus 2 / 1 plus 3, mit Filter | 0 / 0 | – | – |
| κ = 4 ohne Filter | 860.160 | 13 | 13 tritt 588-mal auf |
| κ = 3, 2, 1, 0 ohne Filter | 86.016 / 7.168 / 448 / 16 | 12 | – |

Die GL₃-Reduktion ist damit bestätigt: Über alle Platzierungen gibt es dasselbe Maximum. Bei Dots kanonischen Vertretern sind die Histogramme gleich.

Aufruf: `node gegenpruefer.js` und `node zusatz.js` im Ordner, ohne Abhängigkeiten. Die Ausgaben liegen in `ausgabe-gegenpruefer.json` und `ausgabe-zusatz.json`, Laufzeit zusammen etwa vier Sekunden.

---

# Teil 2: Was sich ergibt (vermutet)

1. **Das straffe Tupel bei m = 19 (Länge 93).** Der Abstieg sollte wörtlich übertragbar sein. Alle Eingänge sind d = 0-Eingänge mit FE, und es gilt dim S = 36 = 6n mit n = 6. Dazu kommen J = HP₁ ⊕ Fτ und |Ω| = 21 aus `chatgpt-m19-f2.md` §3. Dots Abbruchstelle dort war, dass binäre Sechser-Splits über dem Rahmenkörper nicht erschöpfend seien. Dieser Einwand würde entfallen. Der Test wird endlich: κ von 3 bis 6 binäre Kerndimensionen plus Komplement aus `Wall`, mit 8⁶ Quadriktupeln je Platzierung.
   - Eine Stichprobe (`stichprobe-m19.js`, 250.000 Ziehungen, **kein Beweis**) ergab das Maximum 20 bei benötigten 21.
   - Ich vermute, dass ein vollständiger Lauf über die kanonischen Platzierungen in wenigen Minuten entscheidet und dass er Länge 93 auf dieser Linie ausschließt.
   - Vorher wären die m = 19-Eingänge (|Ω| = 21 genau, Direktheit) so gegenzulesen wie hier.
2. **13.3 und 13.7 (d = 1) erreicht der Abstieg so nicht.** Er stützt sich an drei Stellen auf d = 0:
   - `zero_d_brentU`/`zero_d_brentQ` und ψ = 0, also die gleiche Proportionalität für beide inneren Richtungen auf Ω;
   - F^Ω ⊆ C;
   - S ∩ L₀ = 0.

   Bei d = 1 bleibt ein Fehler in einem eindimensionalen A = S ∩ L₀. Ohne die w-Zeile hängt der Raum H dann von v ab und ist nicht mehr als 𝓜 ⊗ F binär darstellbar. Vermutung: Eine Fortsetzung bräuchte einen binären Fehlerterm in (1), also eine weitere Unbekannte je Stelle. Ob das endlich bleibt, ist offen.
3. **Innerhalb von m = 12 bis 15 ist 13.5 die einzige d = 0-Zeile mit dim S = 6n.** Die Arithmetik ist hergeleitet aus dim S = 2m − 1 − g. Die übrigen d = 0-Zeilen haben folgende Überschüsse dim S − 6n:

   | Zeile | dim S − 6n |
   |---|---:|
   | 14.1 | 9 |
   | 14.2 | 3 |
   | 14.5 | 2 |
   | 15.1 | 11 |
   | 15.2 | 5 |
   | 15.6 | 4 |

   Dort ist HP₂ ≠ S, und aᵢτ ∈ S ist keine H-wertige Quadrik. Vermutung: Der Abstieg trägt dort nur, wenn man auch S/HP₂ binär darstellen kann. In dieser Form erreicht er keine weitere Zeile dieser Listen.

Außerhalb der Stufen, ungeprüft, kein Status.
