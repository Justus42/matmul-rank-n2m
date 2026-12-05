Außerhalb der Stufen, ungeprüft, kein Status.

# C41 — Lesung der Hasse-Ableitung, der Rangbrücke und der Fall-A-Reduktion

## §0. Lesestand und Ergebnis

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`, am 05.12.2026 abgefragt und fixiert auf [`7a815e04228379dfc8de7203dbc3460df8f1cf88`](https://github.com/Justus42/matmul-rank-n2m/tree/7a815e04228379dfc8de7203dbc3460df8f1cf88). Lesung durch ChatGPT, nicht durch eines der beiden Autorenmodelle. Die folgenden Kürzel bezeichnen ausschließlich die neun zugelassenen Dateien an diesem Commit (L = `erkundung/steigung-150-31/lean/`, F = `erkundung/fable-char2/`):

| Kürzel | Datei | Lesestand |
|---|---|---|
| FA | F `fable-char2-k52-antwort.md` | vollständig |
| FN | F `pruefung-fable-char2-k52.md` | vollständig |
| SH | L `paket-11/SlopeHasse.lean` | vollständig |
| NA | L `paket-11/NineShortAnyChar.lean` | vollständig |
| B11 | L `paket-11/bericht-11.md` | vollständig |
| SQ | L `paket-3/SlopeQuadratic.lean` | insbesondere Definitionen, T-40–T-43, Koszul-Abbildung, Richtungswahl; nicht sämtliche Hilfsbeweise erneut geprüft |
| BM | L `paket-2/SlopeBrentMoving.lean` | insbesondere bis einschließlich T-17, Normierung, erste und zweite gewöhnliche Ableitung; spätere Sätze nicht einzeln geprüft |
| FK | L `paket-6/SlopeFiberK52.lean` | insbesondere T-64–T-80 und die für K52 und die Fehlerfreiheit benötigten Abschnitte |
| N9 | L `paket-7/SmallRanksNine.lean` | vollständig |

**hergeleitet (Prosa)** — Ergebnis: Die Konstruktion des Hasse-Paars, (H2), die Übersetzung (H2′), die Bildinklusion T-17′ und der Anschluss an die Profilreduktion tragen. Der Satzkopf `rank_3_2_9_of_noCaseA` bildet die beabsichtigte bedingte Untergrenze korrekt ab, sofern der Ausschluss über dem dort tatsächlich quantifizierten Grundkörper verstanden wird. Fables §4 trägt hinsichtlich des quadratischen Relationsraums, der Dimension eins, der zusätzlichen Relation R, der Minorengleichung und der Beschreibung von 𝒳. Präzisierungsbedarf besteht bei der Formulierung der Konstanz von J³₀, H und R: Sie ist eine Aussage in den konstanten rechten Eingabekoordinaten, nicht ohne Weiteres in den bewegten Summandenkoordinaten. Außerdem benutzt der alte allgemeine quadratische Zeugenbeweis die Invertierbarkeit von 2 an zwei verschiedenen Stellen; der fehlerfreie Sonderfall lässt sich davon unabhängig behandeln.

**offen** — Kein Lean-Build, kein eigener Rechnerlauf und keine neue allgemeine Untersuchung von Fall A. Alle Nachrechnungen unten sind ausgeschriebene algebraische Argumente, keine numerischen Stichproben oder behaupteten Rechnerergebnisse. Die von B11 dokumentierten Läufe werden nicht als eigene Läufe übernommen. Die Definitionen von `brentU`, `brentQ`, `Theta` selbst liegen in importierten Modulen, nicht als Definitionskörper in SQ; ihre für diesen Auftrag benötigten Auswertungsformeln werden in BM und SQ ausdrücklich benutzt. Diese Verwendungen und ihre Gleichungen sind Gegenstand des Abgleichs; die nicht zugelassenen Importdateien werden nicht geöffnet. Dies ist eine Lesung der vorgegebenen Strecke, kein transitives Audit der gesamten Bibliothek.

## §1. Aufgabe 1 — Hasse-Paar auf dem rationalen Funktionenkörper

**übernommen (Quelle)** — SH, Abschnitt `Hasse`, von `shiftPolynomial` bis `exists_hasse_pair`; FA §§2 und 6. Sei k ein beliebiger Körper, F = k(z) und z das Bild der Polynomvariablen X in F. Die neue Variable ε der formalen Potenzreihen ist von z unabhängig.

**hergeleitet (Prosa)** — Die Abbildung

$$
\sigma_0:k[X]\longrightarrow F[[\varepsilon]],\qquad
p\longmapsto p(z+\varepsilon)
\tag{41.1}
$$

ist ein Ringhomomorphismus, der Konstanten in konstante Potenzreihen abbildet. Der konstante Koeffizient von σ₀(p) ist p(z). Weil z transzendent über k ist, gilt p(z) ≠ 0 für jedes p ≠ 0. Eine Potenzreihe über einem Körper ist genau dann eine Einheit, wenn ihr konstanter Koeffizient nicht null ist. Somit sind sämtliche Bilder der Nichtnullteiler von k[X] Einheiten. Die Lokalisierung liefert eindeutig

$$
\sigma:F\longrightarrow F[[\varepsilon]],\qquad
\sigma(p/q)=p(z+\varepsilon)q(z+\varepsilon)^{-1}.
\tag{41.2}
$$

Dies ist genau die Konstruktion `shiftPolynomial` → `constantCoeff_shiftPolynomial` → `shiftPolynomial_isUnit` → `shiftRatFunc`. Das Ziel muss kein Körper sein: Die universelle Eigenschaft der Lokalisierung verlangt nur die Invertierbarkeit der Nennerbilder. Es gibt keine Voraussetzung an die Vollkommenheit oder die Charakteristik von k.

**hergeleitet (Prosa)** — Der konstante Koeffizient von (41.2) ist p(z)/q(z). Also ist `constantCoeff_shiftRatFunc` richtig. Setze D_j f = [ε^j]σ(f). Die Additivität und k-Linearität folgen aus der Ringhomomorphie und σ(c) = c für c ∈ k. Insbesondere D₀ = id und D₁c = D₂c = 0. Aus der Cauchy-Produktformel erhält man

$$
\begin{aligned}
D_1(fg)&=(D_1f)g+fD_1g,\\
D_2(fg)&=(D_2f)g+(D_1f)(D_1g)+fD_2g.
\end{aligned}
\tag{41.3}
$$

Das sind `hasse_one_mul`, `hasse_two_mul`, `hasse_const_mul`, `hasseLinear` und `hasseDerivation`. In SH steht in der ersten Regel die kommutativ äquivalente Reihenfolge fD₁g + gD₁f. Aus σ(z) = z + ε folgen unmittelbar D₁z = 1 und D₂z = 0. Die drei Forderungen im Kopf von `exists_hasse_pair` treffen daher in jeder Charakteristik zu.

**hergeleitet (Prosa)** — Wesentlich ist, dass D₂ nicht als D₁²/2 definiert ist. Beispielsweise liefert (41.3) direkt D₂(z²) = 1 und D₁(z²) = 2z. Auch in Charakteristik 2 bleibt also die Information über den quadratischen Koeffizienten erhalten. Die Verwendung von `IsLocalization.lift` ist mathematisch passend; eine Division durch 2 findet nirgends statt. Ebenso ist die in SH später für beliebige Paare mit (41.3) verwendete Folgerung D₂1 = 0 zulässig: D₁1 = 0 und D₂1 = D₂1 + D₂1, woraus durch Subtraktion D₂1 = 0 folgt. Mit k-Linearität ergibt sich D₂c = 0.

## §2. Aufgabe 2 — die Normierung von (H2) und (H2′)

### §2.1 Die tatsächlichen Formeln und der unskalierte Jet

**übernommen (Quelle)** — BM `unscaledValue`, `unscaledFirst`, `Q_derivative`, `alpha_parameter_derivative`, `a_scaled`, `b_scaled`, `pi_coordinates`, `first_normalized`, `second_normalized`, ferner SQ `quadratic_coupling`, `koszul_first_error` und FK `c_comb_injective`. Im Folgenden sind alle Produkte von Summandenvektoren koordinatenweise. Zur Vermeidung der doppelten Notation in FA schreibe ich A_i^0,B_i für die konstanten Rohspaltenwerte, A_i=A_i^0+z B_i, A_0(t)≠0, a_i=A_i/A_0, b_i=B_i/A_0, a_0=1 und c_i=b_i-a_i b_0. Die linearen Abbildungen p,q aus F^m haben konstante Koeffizienten; Q=q-zp. Für j∈J³₀ mit j_i=Qξ_i gilt π(j_i)=pξ_i nach `pi_coordinates`. Die durch die erlaubten Dateien verwendeten Formeln sind

$$
\begin{aligned}
\sigma_J(j)&=\sum_{i=0}^2 a_i j_i=0,\\
\Theta(j)&=\sum_{i=0}^2 b_i j_i=c_1j_1+c_2j_2,\\
u(j):=\operatorname{brentU}(j)&=\sum_{i=0}^2 a_i\pi(j_i)-\Theta(j),\\
w(j):=\operatorname{brentQ}(j)&=\sum_{i=0}^2 b_i\pi(j_i).
\end{aligned}
\tag{41.4}
$$

**hergeleitet (Prosa)** — Setze wie FA §2, mit den dortigen konstanten Matrizen G₀,G₁,G₂,

$$
G_0\xi=\sum_i A_i^0q\xi_i,\quad
G_1\xi=\sum_i(B_iq\xi_i-A_i^0p\xi_i),\quad
G_2\xi=\sum_i B_ip\xi_i.
$$

Dann ergeben die tatsächlichen Definitionen von `jetValue` und `jetFirst` in SH (gleich `unscaledValue` bzw. `unscaledFirst` in BM)

$$
\begin{aligned}
L\xi&:=\operatorname{jetValue}(\xi)=(G_0+zG_1-z^2G_2)\xi,\\
L_1\xi&:=\operatorname{jetFirst}(\xi)=(G_1-2zG_2)\xi.
\end{aligned}
\tag{41.5}
$$

Der zweite Hasse-Koeffizient der Matrix L ist −G₂. Der Faktor 2 im ersten Jet ist hier nur ein Polynomkoeffizient, keine invertierte Größe.

**hergeleitet (Prosa)** — Direkte Kontrolle von `Q_second`, `alpha_second` und `total_second`: Für η∈F^m liefern die konstanten Koeffizienten von p,q sowie (41.3)

$$
\begin{aligned}
D_1Q\eta&=Q(D_1\eta)-p\eta,\\
D_2Q\eta&=Q(D_2\eta)-p(D_1\eta),\\
D_1A_i&=B_i,\qquad D_2A_i=0.
\end{aligned}
$$

Daraus folgt, mit komponentenweiser Anwendung von D₁,D₂ auf ξ,

$$
\begin{aligned}
D_2(A_i Q\xi_i)
 &= B_i\big(QD_1\xi_i-p\xi_i\big)
    + A_i\big(QD_2\xi_i-pD_1\xi_i\big)\\
 &= A_i QD_2\xi_i + (B_iQ-A_ip)D_1\xi_i-B_ip\xi_i,\\
D_2(L\xi)&=L(D_2\xi)+L_1(D_1\xi)-G_2\xi.
\end{aligned}
\tag{41.6}
$$

Für Lξ=0 ergibt sich G₂ξ=L(D₂ξ)+L₁(D₁ξ), genau (H2) in FA. Das Minuszeichen im letzten Term von `total_second` stimmt. Anders als bei `total_first` entsteht nur ein B_i pξ_i-Term, nicht dessen doppelter Wert. Die Gleichung (41.6) ist die totale Hasse-Ableitung, die auch das z-Verhalten der Eingabekoordinaten berücksichtigt.

### §2.2 Die drei Normierungslemmata

**hergeleitet (Prosa)** — `sum_normalized`: Für beliebige ξ, nicht nur Syzygien, gilt

$$L\xi=A_0\sum_i a_i Q\xi_i.\tag{41.7a}$$

`first_normalized`: Wenn ξ die Koordinaten von j∈J³₀ sind, dann folgt aus (41.4)

$$
L_1\xi=A_0\sum_i(b_i j_i-a_i\pi(j_i))=-A_0u(j).
\tag{41.7b}
$$

`second_normalized`: Für denselben j gilt

$$
G_2\xi=\sum_i B_ip\xi_i=A_0\sum_i b_i\pi(j_i)=A_0w(j).
\tag{41.7c}
$$

Dies sind die in SH aus BM übernommenen drei Formeln. Das Vorzeichen in (41.7b) ist negativ, das in (41.7c) positiv. Es gibt insbesondere keinen zusätzlichen b₀-Faktor und keine Ableitung von A₀ in diesen drei Schritten: Die Ableitung wird vorher auf die unskalierten Größen angewandt. `hm.a0_ne_zero` erlaubt die Kürzung punktweise, nicht etwa die Inversion eines möglicherweise verschwindenden Minorvektors.

**hergeleitet (Prosa)** — Ist j∈J³₀ und u(j)=0, so gilt wegen (41.7a,b) Lξ=L₁ξ=0. Die erste totale Ableitung ergibt

$$0=D_1(L\xi)=L_1\xi+L(D_1\xi)=L(D_1\xi).$$

Wegen `hm.Q_mem` liegen alle j'_i=Q(D₁ξ_i) in J. Wegen (41.7a) und A₀(t)≠0 ist ihre Summe gegen a_i null. Also ist j' tatsächlich ein Element von J³₀. Dies ist der Inhalt von `hval'`, `hsum` und der Konstruktion des Subtyp-Elements `j'` in `second_hasse_relation`. D₂ξ braucht dagegen nicht selbst eine Syzygie zu liefern.

**hergeleitet (Prosa)** — Setzt man nun in (41.6) die Normierungen ein, erhält man für jede Stelle t

$$
0=A_0(t)\left(\sum_i a_iQ(D_2\xi_i)-u(j')-w(j)\right)(t).
$$

Kürzung liefert

$$
\boxed{w(j)=\sum_i a_iQ(D_2\xi_i)-u(j').}
\tag{41.8}
$$

Das ist wortinhaltlich der Schluss von `second_hasse_relation`, einschließlich der Existenz von j' mit den ausdrücklich angegebenen Koordinaten, und exakt Fables (H2′). Der letzte `linear_combination`-Schritt in SH formt lediglich die skalierte Gleichung um; er verlangt keine Charakteristikannahme.

**hergeleitet (Prosa)** — Vergleich mit `differentiated_second` in BM: Für das konstruierte Hasse-Paar gilt D₁²=2D₂ (etwa durch Entwicklung der verschachtelten Substitution z↦z+ε+δ und Vergleich des εδ-Koeffizienten). Die erste Differentiationsformel BM `differentiated_sum` auf j' liefert somit u(j')=2Σ_i a_i Q(D₂ξ_i). In (41.8) eingesetzt ergibt dies 2w(j)=−u(j'), die alte Formel. In Charakteristik 2 enthält diese alte Formel keine Information mehr über w(j), während (41.8) weiterhin die gesuchte Information enthält. Keine Inversion von 2 ist in der Herleitung von (41.8) nötig.

### §2.3 Die Bildinklusion und ihr genauer Geltungsbereich

**hergeleitet (Prosa)** — Beide Terme rechts in (41.8) gehören zu S=JP₁: Der erste wegen `hm.Q_mem`, a₀=1 und der Definition von S als Summe der drei Multiplikatorräume; der zweite wegen `moving_brent_range` (BM T-14, ohne hTwo). Also ist w(j)∈S. Unabhängig davon liefert `brent_pair_mem` die Zugehörigkeit von (u(j),w(j)) zu Dsp. Die Auswertung dieses Raums in BM `second_mem_U` und der gleichnamigen Kopie in SH gibt w(j)∈K′ und (b₀u(j)−w(j))|Y=0. Aus u(j)=0 folgt w(j)|Y=0, also w(j)∈Usp=K′∩F^Ω. Der Übergang benutzt nur die Y/Ω-Zerlegung im skalierten Rahmen. Damit folgt

$$
\operatorname{brentQ}(\ker\operatorname{brentU})\subseteq S\cap Usp.
\tag{41.9}
$$

Das ist der Satzkopf `moving_second_brent_range'` einschließlich des eingeschränkten Definitionsbereichs. `syzygy_coordinates` liefert die benötigte Wahl von ξ für jedes j; kein zusätzlicher Rang- oder Surjektivitätseingang wurde in SH eingeführt.

**hergeleitet (Prosa)** — Präzisierung: Der alte Satz T-17 in BM liefert bei 2≠0 sogar die Inklusion in `range brentU ⊓ Usp`, also im Allgemeinen einen kleineren Raum als S∩Usp. T-17′ ist keine charakteristikfreie Behauptung dieses stärkeren Wortlauts. Für d=0 mit FE genügt der schwächere neue Zielraum, da er dann null ist. Die zweite gerichtete Bildinklusion T-18 wird damit nicht automatisch ersetzt; B11 nennt diese Grenze ausdrücklich.

### §2.4 Kontrolle der Konsequenzen bei d=0

**übernommen (Quelle)** — FK `zero_d_omega_le_Kpp`, `dsp_fst_mem_L0`, `zero_d_brentU`, `zero_brent_directional`, `zero_brent_quadratic_budgets`, `usp_le_g`, `c_comb_injective`; SH `zero_d_S_inf_Usp`, `directional_square_eq`, `zero_d_brentQ`, `zero_d_s_eq_zero`.

**hergeleitet (Prosa)** — Für d=0 gilt K^Ω⊆K″ nach FK T-67. Für w∈Usp gilt b₀w∈K^Ω⊆K″ und w∈K′, folglich w∈L₀. Da dim(S∩L₀)=d=0, erhält man S∩Usp=0. FK T-69 ergibt u=0, und (41.9) liefert w=0 auf dem ganzen J³₀. SH `zero_d_brentQ` hat gerade die hierfür benötigten Hypothesen Moves, SC, FE, d=0. Es wird nicht die stärkere, ohne FE formulierte alte Nullfehler-Implikation übernommen.

**hergeleitet (Prosa)** — Bei u=w=0 verschwinden beide gerichteten Fehler auf allen zulässigen Richtungs-Domänen (FK T-71a). Auf F=k(z) kann eine gute Richtung mit c_λ(t)≠0 auf Ω gewählt werden. FK T-71b liefert b_E=0, damit ψ=0. Alternativ folgt auf H für beide Standardrichtungen aus `directional_d2` direkt c_i(π(h)+b₀h)=0; an jedem Ω-Punkt ist wenigstens eines der c_i nicht null. Das ist dieselbe Aussage ψ=0 ohne Wahl einer Richtung.

**hergeleitet (Prosa)** — Sei h∈V₀, sodass h und a₁h zu H gehören. Schreibe τ(h)=π(h)+b₀h (τ hier der Vektor, kein numerischer Defekt). Aus dem ersten gerichteten Nullfehler in Richtung (1,0) folgt π(a₁h)=a₁π(h)−c₁h, also τ(a₁h)=a₁τ(h)−c₁h. Das zweite gerichtete Fehlerpaar erfüllt b₀u_1−w_1=c₁τ, somit w_1(a₁h)=−c₁τ(a₁h)=c₁²h, da c₁τ(h)=0. Genau diese Rechnung steht in SH `directional_square_eq`. Wegen w_1=0 gilt c₁²h=0, also an jedem Feldkoordinatenplatz c₁h=0. FK `c_comb_injective` mit h₁=h, h₂=0 ergibt h=0. V₀=0 und s=0 folgen. Keine Division durch 2, kein Frobenius-Wurzelargument und keine Vollkommenheit sind erforderlich. Das ist der in NA eingesetzte neue Filter.

## §3. Aufgabe 3 — Aussagenabgleich und Reichweite von NoCaseA

### §3.1 Profilreduktion

**übernommen (Quelle)** — NA `nine_short_profile_any`, `zero_d_no_positive_s`; N9 `nine_short_profiles`. Die Dimensionen werden hier im Wortlaut der dort verwendeten Identitäten und der in FA/B11 ausgeschriebenen Spezialisierung verwendet. Die Definitionen der Defektgrößen werden nicht aus weiteren Dateien neu gelesen.

**hergeleitet (Prosa)** — Für m=9, r=44 ist x=5r−24m=4. DIM1, DIM2 und v=n−s lauten damit

$$
\begin{aligned}
v+g+2d+2e+h_*&=4,\\
s&=-1+2g+3d+3e+h_*,\\
n&=v+s.
\end{aligned}
\tag{41.10}
$$

Alle Defekte sowie s sind nichtnegativ. Bei d=0 liefert der neue Filter s=0 und daher 2g+3e+h_*=1. Folglich g=e=0, h_*=1, v=n=3. Bei d≥1 ergibt die zweite Zeile s≥2. K39a (positive_s_defect) fordert v≥2, daher erzwingt die erste Zeile d=1, v=2, g=e=h_*=0. Dann s=2; K39b (large_s_defect) fordert v≥3, Widerspruch. In dieser Fallunterscheidung ist die alte Kernungleichung nicht nötig. NA `nine_short_profile_any` gibt also unter Moves, SC, FE genau das einzig übrig gebliebene Tupel (3,0,0,0,1,3,0) zurück.

### §3.2 Quantoren und tatsächlicher Satzkopf

**übernommen (Quelle)** — NA definiert:

```lean
def NoCaseA (k : Type u) [Field k] : Prop :=
  ∀ (alg : BilinearAlgorithm k 3 2 9 44)
    (M : BilinearAlgorithm (RatFunc k) 3 2 9 44),
    Scaled alg → FiberProp alg → Scaled M → Moves alg M → FiberProp M →
    (v M = 3 ∧ g M = 0 ∧ d M = 0 ∧ e M = 0 ∧ hStar M = 1 ∧ n M = 3 ∧ s M = 0) → False
```

**hergeleitet (Prosa)** — Der Prädikatskopf besagt, dass kein Paar aus skaliertem Ausgangsverfahren über k mit FE und einem zugehörigen bewegten skalierten Verfahren über k(z) mit FE das Profil A realisiert. Er fordert nicht das Nichtauftreten des Profils in jedem beliebigen, nicht bewegten Rahmen. Diese Einschränkung entspricht dem Forschungskontext und ist für die Rangbrücke ausreichend. Er enthält weder eine Behauptung über alle Profile als zusätzliche Hypothese noch eine stillschweigende Charakteristikannahme. Alle sieben Profilkomponenten stimmen, ebenso das Format und die Länge.

**hergeleitet (Prosa)** — Die Forderung ist in der Anwendung nicht durch unerreichbare Rahmenannahmen leer: `nine_short_scaled_caseA` nimmt ein skaliertes Ausgangsverfahren mit FE, wählt mittels `exists_moving_frame` ein M, überträgt FE mittels FK `moving_fiberProp` und erhält das verlangte Tupel aus §3.1. Wenn ein hypothetisches kurzes Verfahren existiert, stellt die Rangbrücke genau die benötigten Rahmenzeugen her. Das bedeutet nicht, dass die Existenz eines solchen Verfahrens behauptet wird. Für ein beliebiges endliches k außerhalb dieser Anwendung ist allein aus dem Prädikatswortlaut keine Rahmenexistenz für jedes unnormierte Verfahren abzulesen.

**übernommen (Quelle)** — Der neue Endsatz NA lautet:

```lean
theorem rank_3_2_9_of_noCaseA (K : Type u) [Field K]
    (hA : NoCaseA (RatFunc K)) :
    45 ≤ YangBounds.tensorRank K 3 2 9
```

**hergeleitet (Prosa)** — Die Voraussetzung ist ausdrücklich `NoCaseA (RatFunc K)`, nicht nur `NoCaseA K`. Bei Anwendung auf einen Körper K ist der Ausgangskörper des skalierten Verfahrens E=K(t), und der bewegte Rahmen liegt über E(z)=K(t)(z), mit einem weiteren unabhängigen Parameter. Die Variable t bezeichnet hier zur Unterscheidung den ersten Transzendenzparameter. Die Körpererweiterung erhält die Charakteristik. Ein Fall-A-Ausschluss in der allgemeinen Klasse der bewegten Rahmen über Körpern der Charakteristik 2 würde daher genau die noch fehlende Hypothese liefern. Ein Ausschluss nur für Ausgangsverfahren über einem festen endlichen K würde nicht ohne Weiteres genügen. Die Formulierung „sobald Fall A ausgeschlossen ist“ ist mit diesem Quantorenvorbehalt korrekt; eine Gleichheit des Tensorrangs unter Körpererweiterungen wird nicht vorausgesetzt oder aus dem Satz gefolgert.

### §3.3 Die Rangbrücke im Vergleich

**hergeleitet (Prosa)** — In `nine_algorithm_length_bound_of_noCaseA` ist der Weg bis zur Normalisierung derselbe wie in N9 `nine_algorithm_length_bound`: Ein beliebiges Verfahren der Länge r über K wird nach E erweitert, ohne die Länge zu vergrößern. Null-α-Formen werden gestrichen. Die verbleibende Länge r′ erfüllt r′≤r und nach Yang über E die Untergrenze ⌈(24·9+2)/5⌉=44. Unter der Gegenannahme r<45 folgt r′=44. Da E unendlich ist, liefert `Fam.frame_gen` ein skaliertes Verfahren A mit FE. Die Typtransport-Gleichheit r′=44 ändert nur den Längenindex. `nine_short_scaled_caseA A` erzeugt M mit allen benötigten Hypothesen; `hA A M hsA hfA hsM hm hprof` ist genau der Widerspruch. Schließlich liefert `tensorRank_attained` ein Verfahren minimaler Länge. Die Brücke benutzt an keiner Stelle eine Gleichheit des minimalen Rangs über K und E, sondern nur das konkrete erweiterte Verfahren und die untere Schranke über E.

**hergeleitet (Prosa)** — In N9 wird an derselben Stelle des Arguments `exclude_nine_short_scaled A hsA hfA (two_ne_zero_ratFunc K hTwo)` aufgerufen. Dieser alte Ausschluss benutzt K52 und die alte Kernungleichung bei 2≠0. In NA ist der Ausschluss durch Profilreduktion plus hA ersetzt. Der öffentliche Satzkopf ist damit ehrlich bedingt. Er enthält keine bereits angenommene Untergrenze als verkappte Hypothese und gibt insbesondere keinen unbedingten Rang 45 in Charakteristik 2 aus. Die bekannte obere Schranke 45 ist nicht Bestandteil dieses Satzes.

## §4. Aufgabe 4 — Fall A und die quadratischen Relationen

### §4.1 Domäne von K₂, Fehlerfreiheit und der alte Zeugenbeweis

**übernommen (Quelle)** — SQ `psi`, `HE`, `heInAmbient`, `quadWeight`, `quadraticEval`, `HP2`, `K2`, `symmSix`, `qRows`, `qSyzygy`, `row_error_identity`, `quadratic_coupling`, `quadratic_witness_injective`, `quadratic_kernel_bound`; FK `HP2_le_S`, `zero_d_quadratic_bound`. Es ist wichtig, dass das tatsächliche `K2 M` zunächst der Kern der quadratischen Auswertung auf sechs Kopien von HE=ker ψ ist, nicht auf sechs beliebigen Kopien von H. In der vorliegenden d=0-Lage mit FE ist nach §2.4 ψ=0 und damit HE kanonisch gleich H. Erst dann darf Fables Schreibweise K₂(H) mit dem Lean-Raum identifiziert werden.

**hergeleitet (Prosa)** — `quadWeight` hat die Reihenfolge (1,a₁,a₂,a₁²,a₁a₂,a₂²). Der von Fable betrachtete Relationsvektor (h₀,h₁,h₂,h₁₁,h₁₂,h₂₂) liegt daher genau im Kern der tatsächlichen Auswertung. Die drei in SQ `qRows` konstruierten Zeilen sind

$$
\begin{aligned}
q_0&=2h_0+a_1h_1+a_2h_2,\\
q_1&=h_1+2a_1h_{11}+a_2h_{12},\\
q_2&=h_2+a_1h_{12}+2a_2h_{22}.
\end{aligned}
\tag{41.11}
$$

`sum_alpha_rows` ergibt σ_J(q)=2·quadraticEval(h). Das ist auch in Charakteristik 2 eine gültige Identität. Der alte Zeugenbeweis `quadratic_witness_injective` benutzt 2≠0 zunächst in der Folgerung aus u(q)=−2Θ(q) und u(q)=0 auf Θ(q)=0 und sodann bei der Rückgewinnung der drei Diagonaleinträge aus `symmSix`. Die letzte Stelle entspricht genau der Beobachtung in FN und FA. Die erste Stelle darf aber nicht übersehen werden: Ohne Zusatzargument liefert die alte allgemeine Injektivitätsrechnung bei 2=0 nicht einmal die Nullheit aller q_i. Fables fehlerfreie Sonderrechnung unten ersetzt diesen Schritt und ist keine allgemeine charakteristikfreie Fassung von T-42.

### §4.2 Kontrolle von (F-a), (F-b), (F-c) und K₁(H)

**hergeleitet (Prosa)** — Schreibe τ(x)=π(x)+b₀x für x∈J. Aus dem ersten gerichteten Fehler auf H, `uOnH_formula` in SQ mit den Standardrichtungen, folgt bei Fehlerfreiheit π(a_i h)=a_iπ(h)−c_i h. Somit

$$\tau(a_i h)=a_i\tau(h)-c_i h.\tag{41.12a}$$

Die zweite Beziehung von `directional_d2` ergibt bei beiden gerichteten Nullfehlern

$$c_i\tau(h)=0\quad (i=1,2),\tag{41.12b}$$

also τ(h)|Ω=0. Schließlich ergibt u(j)=0 aus (41.4) zusammen mit σ_J(j)=0

$$
\sum_i a_i\tau(j_i)=\sum_i b_i j_i=c_1j_1+c_2j_2,
\qquad j\in J^3_0.
\tag{41.12c}
$$

Das sind genau Fables (F-a,b,c), mit den Vorzeichen von SQ/BM. Insbesondere wird (41.12b) nur für h∈H benötigt, nicht für beliebige j_i∈J.

**hergeleitet (Prosa)** — Für eine lineare Relation h₀+a₁h₁+a₂h₂=0 mit h_i∈H gilt (41.12c). Links stehen ausschließlich auf Y getragene Vektoren, rechts ausschließlich auf Ω getragene. Beide Seiten müssen daher null sein. Aus c₁h₁+c₂h₂=0 folgt mit `c_comb_injective` h₁=h₂=0, und die lineare Relation liefert h₀=0. Also

$$K_1(H)=0.\tag{41.13}$$

Dies ist gleichbedeutend mit der Injektivität der linearen Auswertung auf H³, also H+a₁H+a₂H als direkte Summe. Der Schluss gilt bei beiden Brent-Nullfehlern in jeder Charakteristik.

### §4.3 Die exakte Form von K₂(H)

**hergeleitet (Prosa)** — Sei x=(h₀,h₁,h₂,h₁₁,h₁₂,h₂₂)∈K₂(H). Anders als die symmetrisierten Zeilen (41.11) konstruiert FA die nicht symmetrisierte Syzygie

$$j=(h_0,\ h_1+a_1h_{11}+a_2h_{12},\ h_2+a_2h_{22}).$$

Alle drei Komponenten liegen in J nach SQ `a_mul_H_mem_J`; die Syzygienbedingung ist genau die quadratische Relation. In (41.12c) eingesetzt und mit (41.12a) ausmultipliziert ergibt sie

$$
\tau(h_0)+a_1\tau(h_1)+a_2\tau(h_2)+a_1^2\tau(h_{11})
+a_1a_2\tau(h_{12})+a_2^2\tau(h_{22})=c_1q_1+c_2q_2.
\tag{41.14}
$$

Die linke Seite ist auf Y getragen, die rechte auf Ω. Folglich c₁q₁+c₂q₂=0. Die quadratische Relation liefert außerdem a₁q₁+a₂q₂=−(2h₀+a₁h₁+a₂h₂)=−q₀∈J. Obwohl q₁,q₂ im Allgemeinen nicht in H liegen, liegen sie in J. Deshalb lässt sich nicht unmittelbar der Kopf von `c_comb_injective` anwenden, wohl aber sein tatsächliches Argument aus FK: Das Tripel (q₀,q₁,q₂) liegt in J³₀ und Θ(q₀,q₁,q₂)=c₁q₁+c₂q₂=0. Die in FK verwendete Injektivität von Θ auf J³₀ ergibt q₀=q₁=q₂=0. Damit ist der in FA nur kurz angegebene Übergang gerechtfertigt.

**hergeleitet (Prosa)** — Auf jede der drei Nullzeilen in (41.11) ist nun (41.13) anwendbar, weil alle dortigen Koeffizienten zu H gehören. Es folgen

$$
h_1=h_2=h_{12}=0,\qquad 2h_0=2h_{11}=2h_{22}=0.
\tag{41.15}
$$

In Charakteristik ≠2 verschwindet damit der gesamte Kern. In Charakteristik 2 bleibt exakt

$$
\boxed{K_2(H)=\{(h_0,0,0,h_{11},0,h_{22}):
 h_0+a_1^2 h_{11}+a_2^2 h_{22}=0\}}.
\tag{41.16}
$$

Die umgekehrte Inklusion gilt definitionsgemäß durch Einsetzen in `quadraticEval`, nicht nur als notwendige Bedingung. Dies ist Fables K₂(H)-Formel. Mit κ=dim K₂(H), n=dim H und FK `HP2_le_S` ergibt Rang–Nullität

$$6n-\kappa=\dim HP2\le\dim S.\tag{41.17}$$

Der Satz gilt unter den Fehlerfreiheitsvoraussetzungen; d=0 und FE im bewegten Rahmen liefern diese Voraussetzungen über §2.4. Eine neue Kernungleichung für d>0 folgt daraus nicht.

### §4.4 Fall A: κ=1 und die eine zusätzliche Syzygie R

**hergeleitet (Prosa)** — In Fall A gelten n=3, m=9 und g=0. N9 `hS` gibt dim S=17−g=17; J hat Dimension m. Die Koordinatenabbildung Q:F^m→J ist ein Isomorphismus: Ihre Surjektivität ist `syzygy_coordinates` zugrunde gelegt; aus Qη=0 folgt pη=π(0)=0 nach der Koordinatenformel und damit qη=0. Wegen der BilinearAlgorithm-Identität hat die gemeinsame Abbildung aus p und q keinen nichttrivialen Kern: Sonst verschwänden alle rechten Formen auf einer nichtnulligen rechten Matrix mit nur einer nichtnulligen Zeile, die durch Linksmultiplikation ein nichtnulliges Produkt erzeugt. Die nötige Koordinatendimension wird also durch die eigentliche Matrixmultiplikation gesichert.

**hergeleitet (Prosa)** — Nach (41.13) ist dim HP₁=3n=9=m. Weil HP₁⊆J, gilt J=HP₁ und daher S=JP₁=HP₂. Rang–Nullität in (41.17) gibt κ=6·3−17=1. Ferner dim J³₀=3 dim J−dim S=27−17=10. Für eine nichtnullige Relation (h₀,0,0,h₁₁,0,h₂₂) aus (41.16) ist

$$R=(h_0,a_1h_{11},a_2h_{22})\in J^3_0.\tag{41.18}$$

**hergeleitet (Prosa)** — Die Koszul-Abbildung `koszulOnH` hat gemäß SQ `koszul_first_error` die Form

$$
(w_0,w_1,w_2)\mapsto
(a_1w_0+a_2w_1,-w_0+a_2w_2,-w_1-a_1w_2).
$$

Wegen der direkten Summe aus (41.13) ist sie injektiv: Die erste Nullkomponente erzwingt w₀=w₁=0, die zweite dann w₂=0. Ihr Bild hat Dimension neun. Die Relation R kann nicht in diesem Bild liegen. Ein Vergleich der ersten Komponenten ergäbe h₀=a₁w₀+a₂w₁, also h₀=w₀=w₁=0. Die zweite Komponente ergäbe a₁h₁₁=a₂w₂, also h₁₁=w₂=0; die dritte ebenso h₂₂=0. Das widerspricht der Wahl einer nichtnulligen quadratischen Relation. Also gilt die direkte Summe J³₀=im(koszulOnH)⊕F R. Fables Behauptung „neun Koszul-Syzygien und die eine Relation R“ ist damit nicht nur eine Dimensionsvermutung.

### §4.5 Die Minorengleichung und ihre Trägerinformation

**hergeleitet (Prosa)** — Auf Ω gilt nach (41.12b) π(h)=−b₀h für h∈H. Aus (41.12a) folgt π(a_i h)=−b_i h auf Ω. Daher ergibt die tatsächliche Definition (41.4) für R aus (41.18)

$$
0=w(R)|_\Omega=-\big(b_0^2h_0+b_1^2h_{11}+b_2^2h_{22}\big)|_\Omega.
$$

Subtrahiere die mit b₀² multiplizierte Relation (41.16); in Charakteristik 2 ist b_i²−a_i²b₀²=(b_i−a_i b₀)²=c_i². Folglich

$$\boxed{c_1^2h_{11}+c_2^2h_{22}=0.}\tag{41.19}$$

Die Gleichung gilt global, weil auf Y beide c_i verschwinden. Der direkte Ausdruck `brentQ(R)` ist zunächst die Summe b_iπ(R_i), nicht wörtlich die linke Seite von (41.19); erst die eben verwendeten Ω-Identitäten und die quadratische Relation liefern die Gleichwertigkeit des benötigten Verschwindens auf Ω. Dies präzisiert FA §4.

**hergeleitet (Prosa)** — An jedem Ω-Punkt sind c₁,c₂ nicht gleichzeitig null. In Charakteristik 2 ist der Kern der Zeile (c₁²,c₂²) dort die Gerade mit Richtung (c₂²,c₁²). (41.16) ergibt dann punktweise

$$
(h_0,h_{11},h_{22})(t)=\lambda_t
\big((a_1c_2-a_2c_1)^2,c_2^2,c_1^2\big)(t).
\tag{41.20}
$$

Das ist die quadrierte Kreuzprodukt-/Minorenrichtung der beiden linken Spalten (a,b), einschließlich des korrekten vertauschten Minorindex für h₁₁ und h₂₂. Die rohen Minoren unterscheiden sich von den normalisierten nur durch die gemeinsame von null verschiedene Skalierung A₀², da die Scherung Determinante eins hat. Die Faktoren λ_t dürfen null sein; es wird weder ihre Nichtnullheit noch ihre Unabhängigkeit von t behauptet. Auf Y liefert (41.19) keine zusätzliche Bedingung.

### §4.6 Konstante Beschreibung von 𝒳 und Präzisierung zur Unabhängigkeit von z

**hergeleitet (Prosa)** — Identifiziere (F^m)^3 mit der rechten Eingabekoordinatendarstellung von J³ durch die komponentenweise Isomorphie Q. Dann entspricht J³₀ exakt ker L, wobei L=G₀+zG₁−z²G₂ aus (41.5) ist. Wegen (41.7b,c) gilt für jedes ξ∈ker L bei den beiden Brent-Nullfehlern

$$G_2\xi=0,\quad (G_1-2zG_2)\xi=0,\quad
(G_0+zG_1-z^2G_2)\xi=0.$$

Es folgt G₀ξ=G₁ξ=G₂ξ=0. Umgekehrt liegt jedes Element dieses gemeinsamen Kerns in ker L. Also

$$
\ker L=(\ker_k G_0\cap\ker_k G_1\cap\ker_k G_2)\otimes_k F.
\tag{41.21}
$$

Die letzte Gleichheit ist gewöhnliche Körpererweiterung eines Kerns einer konstanten gestapelten Matrix, etwa durch Gauß-Elimination über k. Sie benötigt keine Argumentation mit beliebig hohen Ableitungen. Sie gilt in der fehlerfreien Lage in jeder Charakteristik.

**hergeleitet (Prosa)** — Für die Rohkoeffizienten einer Stelle t seien α_t=[A^0(t),B(t)] eine 3×2-Matrix und β_t die 2×m-Matrix mit Zeilen p_t,q_t. Schreibe Ξ für die 3×m-Matrix mit Zeilen ξ_i. Dann ist

$$
\alpha_t^{\mathsf T}\Xi\beta_t^{\mathsf T}
=\begin{pmatrix}
\sum_i A_i^0(t)p_t\xi_i & (G_0\xi)(t)\\
(G_2\xi)(t) & \sum_i B_i(t)q_t\xi_i
\end{pmatrix}.
$$

Der Unterschied der beiden Diagonaleinträge (unten rechts minus oben links) ist (G₁ξ)(t). Die drei gemeinsamen Kernbedingungen besagen somit genau, dass die Matrix an jeder Stelle ein skalares Vielfaches der 2×2-Einheitsmatrix ist, wobei der Skalar von t abhängen darf. Es gibt keine Spurbedingung als Ersatz für die Gleichheit der Diagonalen; gerade in Charakteristik 2 wäre das unzulässige Dividieren durch 2 hier zu vermeiden. Die tatsächliche Diagonalgleichheit ist korrekt. Damit ist Fables Fassung

$$
\mathcal X=\{\Xi\in k^{3\times m}:\alpha_t^{\mathsf T}\Xi\beta_t^{\mathsf T}\in k I_2\ \forall t\}
\tag{41.22}
$$

identisch mit dem konstanten gemeinsamen Kern in (41.21). Weil dim_F ker L=3m−dim S und dim S=r−3m−g, folgt

$$
\dim_k\mathcal X=6m-r+g,
\qquad \text{in Fall A: }6\cdot9-44+0=10.
\tag{41.23}
$$

Die Gleichheit ist eine notwendige Beschreibung jedes hypothetischen Verfahrens dieser Lage, keine hinreichende Bedingung für die Existenz eines solchen Verfahrens. Die übrigen Brent-Gleichungen sind nicht durch die reine Dimensionsaussage über 𝒳 ersetzt.

**hergeleitet (Prosa)** — Präzisierung des Satzes „J³₀, H und R sind also über k definiert und hängen nicht von z ab“ in FA §4: (41.21) identifiziert den Syzygienraum in den ξ-Koordinaten mit der Körpererweiterung von 𝒳. Das Bild unter der bewegten Abbildung Q=q−zp in (F^r)^3 kann dennoch von z abhängen. Die wörtliche Konstanz im Summandenraum folgt nicht aus (41.21). Für H und die Relationsgerade lässt sich die beabsichtigte Aussage in Eingabekoordinaten wie folgt nachrechnen. Sei C=Q^{-1}(H)⊂F^m. Die Bedingung ξ∈C ist, dass es η₁,η₂∈F^m gibt, sodass

$$(-\eta_1,\xi,0),\ (-\eta_2,0,\xi)\in\mathcal X\otimes_k F.\tag{41.24}$$

Tatsächlich entspricht dies Qη_i=a_iQξ und somit Qξ∈H (h∈J mit a₁h,a₂h∈J). Die Bedingung ist ein Schnitt von Projektionen konstanter linearer Räume. Sie definiert folglich C über k. Die η_i sind wegen der Injektivität von Q eindeutig. In (41.24) kann für ξ aus dem k-Raum C_k auch η_i über k gewählt werden (Lösen eines konsistenten linearen Systems über k). Die beiden Abbildungen C→F^m, ξ↦η_i, sind daher ebenfalls über k definiert; bezeichne sie mit T_i.

**hergeleitet (Prosa)** — In Fall A ist die Diagonalrelationsbedingung für drei Elemente ξ₀,ξ₁₁,ξ₂₂∈C genau

$$ (\xi_0,T_1\xi_{11},T_2\xi_{22})\in\mathcal X\otimes_k F.\tag{41.25}$$

Dies ist wieder ein konstantes lineares System. Seine Lösungsgerade hat nach (41.16) und §4.4 Dimension eins. Sie besitzt einen nichtnulligen Erzeuger über k, und dessen zugehörige Syzygie R besitzt konstante Eingabekoordinaten. Dies prüft die Behauptung von FA §4 über H und R im sachlich passenden Sinn. Ein beliebiger mit einem z-abhängigen Skalar gewählter Erzeuger ist natürlich nicht notwendig konstant. Empfohlener Wortlaut: „J³₀ und H sind in den rechten Eingabekoordinaten Körpererweiterungen konstanter Räume; die zusätzliche Relationsgerade und ein Erzeuger R können dort über k gewählt werden.“

**hergeleitet (Prosa)** — Auch die Bemerkung über die zweite Hasse-Ableitung der Diagonalrelation stimmt mit dieser Wahl: Die Vektoren h_j=Qξ_j sind für konstante ξ_j linear in z, also D₂h_j=0. Aus a_i=A_i/A₀ folgt durch die erste Produktregel D₁a_i=c_i. In Charakteristik 2 gilt D₁(a_i²)=0 und D₂(a_i²)=(D₁a_i)²=c_i². Die Anwendung von D₂ auf h₀+a₁²h₁₁+a₂²h₂₂=0 liefert daher erneut (41.19). Für eine willkürlich z-abhängig gewählte Relation würde diese verkürzte Rechnung die Ableitungen der h_j unterschlagen. Die konstante Eingabebasis ist der richtige zusätzliche Hinweis.

**hergeleitet (Prosa)** — Der unskalierte Syzygienoperator ist quadratisch in z und hat in der fehlerfreien Lage den vollständig konstant beschriebenen Kern (41.21). Höhere Hasse-Ableitungen seiner Gleichung liefern insoweit keine weitere unabhängige lineare Kernbedingung. Das ist die sachliche Reichweite von Fables Bemerkung; sie ist kein allgemeiner Satz, dass höhere Ableitungen sämtlicher anderer Gleichungen des hypothetischen Verfahrens nutzlos wären. Die neue Beschreibung schließt Fall A nicht aus.

## §5. Ergebnistabelle

| Aufgabe | Ergebnis der Lesung | Präzisierung / verbleibende Grenze |
|---|---|---|
| 1 — Hasse-Paar | **hergeleitet (Prosa):** Konstruktion, Lokalisierung, k-Linearität, D₁z=1, D₂z=0 und Leibniz-Regel stimmen in jeder Charakteristik. | Keine Division durch 2; keine Vollkommenheitsannahme. |
| 2 — (H2), (H2′), T-17′ | **hergeleitet (Prosa):** alle Normierungsfaktoren und Vorzeichen stimmen; die neue Syzygie j′ und die Bildinklusion sind gerechtfertigt. | T-17′ zielt auf S∩Usp, nicht allgemein auf range(brentU)∩Usp; T-18 bleibt unberührt. |
| 2 — Folge d=0 | **hergeleitet (Prosa):** mit SC, FE, Moves folgt u=w=0 und s=0. | Die benötigten importierten Grundsätze wurden an den erlaubten Verwendungsstellen, nicht transitiv geprüft. |
| 3 — Profilreduktion | **hergeleitet (Prosa):** genau A bleibt; Fall B entfällt ohne 2≠0. | Die allgemeinen Wachstums- und Dimensionssätze sind Eingänge der Lesung. |
| 3 — `NoCaseA` und Rangbrücke | **hergeleitet (Prosa):** richtige Quantoren für den vorgesehenen Rahmen; der bedingte Endsatz stimmt mit dem alten Reduktionsweg überein. | Voraussetzung ist `NoCaseA (RatFunc K)`, nicht nur `NoCaseA K`. Keine unbedingte Untergrenze 45 in Char. 2. |
| 4 — K₂(H), K52′ und κ | **hergeleitet (Prosa):** exakte Kernformel (41.16), Dimensionsformel und κ=1 in Fall A tragen. | HE=H erst bei Fehlerfreiheit; alter allgemeiner Zeugenbeweis verwendet 2≠0 auch vor der Rückgewinnung der Diagonalen. |
| 4 — R und Minorengleichung | **hergeleitet (Prosa):** direkte Ergänzung zu neun Koszul-Syzygien; (41.19) und Minorenrichtung (41.20) stimmen. | `brentQ(R)` muss zunächst auf Ω ausgewertet werden; λ_t kann null sein. |
| 4 — 𝒳, dim 𝒳=10, Konstanz | **hergeleitet (Prosa):** (41.21)–(41.25) tragen in Eingabekoordinaten; ein konstanter Erzeuger R ist wählbar. | Keine behauptete Konstanz des bewegten Bildes in F^r. Die Dimension ist nur eine notwendige Bedingung für ein kurzes Verfahren. |
| Gesamt | **offen:** Fall A bleibt als mathematische Voraussetzung der Rangbrücke bestehen. | Kein Lean-Build, keine weiteren Dateien, keine Rechnerbefunde, keine Repository-Änderung. |
