Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Die neun Produkte a_i h_l als Basis von J

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Zweig `main`, Commit [`dad76b4094b4203270e71bbff31d14cd31e639b0`](https://github.com/Justus42/matmul-rank-n2m/commit/dad76b4094b4203270e71bbff31d14cd31e639b0). Auftrag ganz gelesen, danach `CLAUDE.md`, `erkundung/char2-allgemein/claude/codex-a9-rahmen-lean.md` ganz (im Folgenden C) und `chatgpt-a9-lean-bruecke.md` §§1, 2.1, 2.2 (B). Die Lean-Fundstellen unten sind die von C am dortigen Lesestand `fc9849ae4405` dokumentierten Köpfe; keine erneute Einsicht in Lean-Dateien. Früherer Gesprächskontext war eingeblendet, wird nicht als zusätzlicher mathematischer Eingang verwendet. Keine gesperrten Dateien geöffnet, keine Repository-Änderung.

## 1. Steht das Argument schon in der Brücke?

**übernommen (Quelle)** — Ja. B §2.2(i) enthält das entscheidende Argument ausdrücklich: Eine nichtnullige formale lineare H-Relation erzeugt durch Multiplikation mit X₀, X₁ und X₂ drei unabhängige quadratische H-Relationen. Das widerspricht der dortigen eindimensionalen quadratischen Relation. C findet keinen eigenen Lean-Kopf für die neun Produkte, belegt aber die benötigten numerischen Eingänge:

| Eingang | Fundstelle nach C (unter `lean/YangBounds/`) | Abgleich |
|---|---|---|
| dim H=3, h*=1, s=0 | `nine_short_profile_any` (Explorationsdatei `paket-11/NineShortAnyChar.lean:42`) | Profil unter Moves, Scaled, FiberProp |
| dim S=17 | `K327Decomp:111 decomp_finrank_Kprime`, `SlopeSixteen:727 S_eq_Kprime` | g=0, m=9, r=44 |
| a_i h ∈ J, dim J=9 | `SlopeQuadratic:80 a_mul_H_mem_J`, `FamBasics:133 basics_finrank_Jspace` | Scaled; C belegt beide Eingänge, nicht die Unabhängigkeit |
| bE=0, EE=⊥, HE=H | `SlopeFiberK52:159,202`, `SlopeHasse:480`, `SlopeQuadratic:867`, `SlopeSixteen:479` | Fehlerfreiheit, gute Richtung, dim HE+bE=dim H; η=0 nach der in C angeführten Definition |
| dim K2E≤1 | `SlopeSixteen:471 kernel_count` | h*+3bE+3η−s=1 |
| 6 dim HE≤dim HP2+dim K2E | `SlopeSixteenCharTwoClose:690 six_E_le` | ohne Zusatzhypothese |
| HP2⊆S | `SlopeFiberK52:218 HP2_le_S` | Scaled |

**hergeleitet (Prosa)** — Wichtig ist eine kleine Änderung gegenüber B §2.2(i): Man braucht weder den dort zitierten, in C nicht separat ausgewiesenen Satz `kernel_count_K2` noch eine Identifikation von `K2` mit `K2E`. Die in C ausdrücklich belegten Köpfe `six_E_le`, `kernel_count` und `HP2_le_S` genügen unmittelbar für die Dimension des Bildes HP2. Die anschließende lineare Algebra benutzt nur die Definition der quadratischen H-Auswertung in B (sechs Monome einschließlich der gemischten Monome, keine Division durch zwei).

## 2. Kurze Herleitung aus den belegten Eingängen

**hergeleitet (Prosa)** — Sei F der Rahmenkörper, H⊆F^44 der dreidimensionale Raum, J⊆F^44 der neundimensionale Raum, a₀=1. Schreibe P_d=F[X₀,X₁,X₂]_d für den **formalen** homogenen Polynomraum (nicht für einen Raum bereits ausgewerteter Funktionen). Für d=1,2 sei

$$E_d:P_d\otimes_F H\longrightarrow F^{44},\qquad \sum_I X^I\otimes f_I\longmapsto\sum_I a^I f_I,$$

wobei die Produkte im Ziel punktweise sind. Nach der quadratischen Auswertungsdefinition aus B ist im E₂=HP2. Nach `a_mul_H_mem_J` ist im E₁⊆J.

Aus den in C belegten Eingängen folgt

$$18=6\dim H_E\le\dim HP2+\dim K2E\le\dim HP2+1,$$

und zugleich dim HP2≤dim S=17. Somit dim HP2=17. Der formale Ausgangsraum P₂⊗H hat Dimension 18, also

$$\dim\ker E_2=1.$$

Angenommen, es gebe ein nichtnulliges L∈ker E₁. Für jeden i gilt E₂(X_i L)=a_i E₁(L)=0. Die drei Elemente X₀L, X₁L, X₂L sind im formalen Ausgangsraum von E₂ linear unabhängig: Eine Relation zwischen ihnen wäre

$$(c_0X_0+c_1X_1+c_2X_2)L=0.$$

Schreibt man L in einer beliebigen Basis von H, so hat es mindestens eine nichtnullige Polynomkoordinate. In dieser Koordinate erzwingt die Nullteilerfreiheit des Polynomrings c₀X₀+c₁X₁+c₂X₂=0, somit alle c_i=0. Das widerspricht dim ker E₂=1. Daher ist E₁ injektiv.

Für jede Basis (h₀,h₁,h₂) von H bilden die neun X_i⊗h_l eine Basis von P₁⊗H. Ihre Bilder a_i h_l sind folglich linear unabhängig. Sie liegen in J, und dim J=9; also sind sie eine Basis von J und J=HP₁.

**hergeleitet (Prosa)** — Der Schritt ist charakteristikfrei, sobald die genannten Eingänge gelten. Insbesondere braucht er weder den Diagonalzeugen noch die punktweise Normalenform, noch die erst später aus der Basis hergeleitete kubische Unisolvenz. Die drei Vielfachen müssen nur *formal* unabhängig sein; ihre ausgewerteten Bilder sind sämtlich null. Auch die Normierung a₀=1 ist kein Einwand: X₀ bleibt im homogenen Ausgangsraum eine eigene Unbestimmte. Es liegt kein Zirkelschluss über die Basiseigenschaft vor.

**hergeleitet (Prosa)** — Für eine spätere Formalisierung genügt als eigenständiger Hilfssatz: Sei H ein endlichdimensionaler Unterraum eines punktweisen Funktionenraums, a=(a₀,a₁,a₂) ein Tripel von Funktionen. Hat der Kern der homogenen quadratischen Auswertung P₂⊗H→V Dimension kleiner als drei, dann ist die homogene lineare Auswertung P₁⊗H→V injektiv. In der vorliegenden Instanz liefert C die Kerndimension eins über den Bildrang, nicht über einen zusätzlichen unbelegten Satz. Spezialisierung mit dim H=3, dim J=9 und a_i H⊆J ergibt den gewünschten A₉-Satzkopf: Unter Moves+Scaled+FiberProp für Länge 44 und Format (3,2,9) ist für jede Basis h von H die Familie (i,l)↦a_i h_l linear unabhängig und spannt J auf.

**offen** — Kein eigener Lean-Kopf für diese Basisaussage wurde in C gefunden; hier ist die fehlende Verbindung in Prosa hergeleitet, nicht formalisiert oder am Kernel geprüft. Die zugrunde liegenden Lean-Köpfe werden gemäß Auftrag aus C übernommen. Die andere von C benannte Lücke (punktweise Normalenform) ist nicht Gegenstand dieses Auftrags. Ende nach Teilfrage 2: keine zusätzliche mathematische Annahme für die Basisaussage nötig, kein Lean-Code, kein Lean-Lauf, keine numerische Rechnung, keine Statusvergabe.
