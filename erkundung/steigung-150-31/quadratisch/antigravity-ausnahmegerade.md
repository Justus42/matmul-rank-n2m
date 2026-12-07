Außerhalb der Stufen, ungeprüft, kein Status.

# Erkundung zu Verfahren mit langer Ausnahmegerade im Profil $d = d_\Omega = 1, g = d_Y = 0$

## 1. Ausgangslage und Zielsetzung

**übernommen (Quelle)** — Gegenstand dieser Erkundung ist der kleinste offene Fall der projizierten Rangschranke (9) für bilineare Verfahren von $\langle 3, 2, m \rangle$: Bei $d = d_\Omega = 1$ und $g = d_Y = 0$ lautet die Schranke $t_\lambda = 0$ (`quadratisch/chatgpt-atomtest-rangschranke.md`). Aus den charakteristikfreien Resultaten AT7, AT9 sowie IT4, IT7 und IT14 (`quadratisch/chatgpt-atomtest-rangschranke.md`, `quadratisch/chatgpt-atomtest-iteration.md`, `quadratisch/chatgpt-8-rangschranke.md` B.4–B.4.1) sind folgende notwendige Bedingungen für ein Verfahren mit $t_\lambda > 0$ in diesem Profil bekannt:
- FP5-Grad 1 ist über jedem Körper ausgeschlossen (IT4); zu untersuchen ist ausschließlich **FP5-Grad 0** (alle Fasern des Ausnahmeblocks $B$ liegen in derselben festen 2-dimensionalen linken Ebene $V_0 \subset \mathbb{K}^3$).
- Auf dem Träger $E(L) = B \cup (E(L) \cap Y)$ der dualen Linearform $L$ müssen die Rohmatrizen den gesamten 4-dimensionalen Matrixraum $V_0 \otimes \mathbb{K}^2$ aufspannen (IT7), und die 7-zeilige Matrix (AT) mit den Zeilen $[1, x, x^2, x^3, c_\lambda, x c_\lambda, b_0 c_\lambda]$ muss Rang 7 besitzen (AT7).
- Im Grad 0 mit genau drei einfachen $\Omega$-Fasern ($b_B = |B| = 3$) ist zusätzlich die Kopplungsrangsumme $\sum_{y \in V_0} \operatorname{rk} F_y \ge 5$ notwendig (IT14); genau vier einfache $Y$-Fasern reichen nicht aus.

**übernommen (Quelle)** — Die vorangegangene Kurzverfahren-Suche (`quadratisch/antigravity-kurzverfahren-tlambda.md`) fand im Profil $d = d_\Omega = 1, g = d_Y = 0$ ausschließlich Charakteristik-2-Verfahren mit $t_\lambda = 0$, ohne lange Grad-0-Ausnahmegerade; bei ungerader Charakteristik verließ dort keine Wanderung die Startlänge. Die vorliegende Untersuchung führt nun vier gezielte Rechenblöcke über $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$), $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$), zwei großen Primkörpern ($\mathbb{F}_{10007}$ und $\mathbb{F}_{10^9+7}$) sowie Charakteristik 2 ($\mathbb{F}_2, \mathbb{F}_4 \to \mathbb{F}_{2^{12}}$) durch.

## 2. Hauptergebnisse im Überblick

**hergeleitet (Prosa)** — In keinem der vier Rechenblöcke trat eine Verletzung der projizierten Rangschranke (9) auf; jedes einzelne geprüfte Verfahren im Zielprofil $d = d_\Omega = 1, g = d_Y = 0$ besitzt $t_\lambda = 0$. Gleichzeitig liefert die Untersuchung drei präzise konstruktive und strukturelle Befunde:

1. **Verfahren im exakten Zielprofil $d = d_\Omega = 1, g = d_Y = 0$ mit FP5-Grad 0, IT7-Rohspann 4 und vollem $\operatorname{Rang}(\text{AT}) = 7$, aber $t_\lambda = 0$:** In Rechenblock 1 wurden 35 exakte, Brent-geprüfte Verfahren über allen fünf Körpern ($\mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{10007}, \mathbb{F}_{10^9+7}, \mathbb{F}_{2^{12}}$) konstruiert (sowohl einfach besetzte Blöcke $b_B = |B| = 4$ mit $4\text{--}6$ $Y$-Fasern als auch einkomponentig gekoppelte, mehrfach besetzte Blöcke $b_B = 4, |B| \in \{5, 6, 7\}$ mit Strassen- und Hopcroft-Kerr-Blöcken bis hinunter zu $r/m = 5{,}10$ bei $m = 10, r = 51$). In den Rechenblöcken 2–4 kamen 1.374 weitere gefundene `exc_AT7`-Zustände im Zielprofil hinzu (darunter 91 in Charakteristik 2 mit $\dim H_\lambda = 1$). Damit ist rechnerisch belegt, dass **$\operatorname{Rang}(\text{AT}) = 7$ auf der Ausnahmegeraden $V_0$ allein nicht für $t_\lambda \ge 1$ ausreicht** — selbst dann nicht, wenn zusätzlich IT7 $= 4$, Einkomponentigkeit, Mehrfachbesetzung $|B| > b_B$ und (in Charakteristik 2) $\dim H_\lambda \in \{1, 2, 3\}$ erfüllt sind.
2. **Exakte Identifikation der $t_\lambda = 0$ erzwingenden Hindernisse (Abschnitt 4):** Bei sämtlichen im Zielprofil gefundenen `Rang(AT) = 7`-Verfahren fällt der AT-Rang auf dem eigentlichen Träger $E(L)$ der dualen Linearform $L$ auf **$\operatorname{Rang}(\text{AT}|_{E(L)}) = 4 < 7$** ab, weil $L_B \in (M_B)^\perp$ sich durch Null auf $Y \cap V_0$ fortsetzt (geometrische Entkopplung von $L$ und $Y$). Parallel dazu scheitern IT13 ($\dim G(S) = 2 < 5$) und AT §3.1 ($\operatorname{rk}(M_3, M_{xc}) = 1 < 2$). Bei ungerader Charakteristik verschwindet zudem $H_\lambda = 0$; in Charakteristik 2 (`4Om + k*HK`, $\dim H_\lambda = k \in \{1, 2, 3\}$) verschwindet trotz Einkomponentigkeit die Faseraggregation $G(H_\lambda) = 0$ auf der Ausnahmegeraden $V_0$, da sich die Summanden innerhalb der mehrfach besetzten Faser $I_2$ unter $L$ auslöschen.
3. **Direkte IT10-Synthese von 3 einfachen $\Omega$-Fasern + $s_Y$ einfachen $Y$-Fasern und scharfe IT14-Grenze (Abschnitt 5):** Durch exakte algebraische Konstruktion über allen fünf Körpern wurde die IT14-Schwelle unmittelbar überprüft:
   - Für $s_Y = 4$ (3 einfache $\Omega$ + 4 einfache $Y$) ist das 3-Ausgaben-IT10-Kernsystem überbestimmt ($\dim \ker = 0$ über allen fünf Körpern).
   - Für $s_Y = 5$ (8 Summanden, `SPREAD_3Om5Y` in Rechenblock 4B) hat der Kern Dimension 2; die vollen Brent-Verfahren ($m = 6, r = 36$ und $m = 8, r = 47$) erreichen `NF = Grad0(bB=3, |B|=3)`, IT7 $= 4$, $\operatorname{Rang}(\text{AT}) = 7$, **$\operatorname{Rang}(\text{AT}|_{E(L)}) = 7$**, **IT14 $= 5$** und $\operatorname{rk}(M_3, M_{xc}) = 2$, erzwingen aber $g = 1, d_\Omega = 3$ sowie **$\dim G(S) = 4 < 5$** (Verletzung von IT13) und $t_{\text{all}} = 0$.
   - Erst ab $s_Y = 6$ (9 Summanden, 4 $\beta$-Spalten) werden sämtliche AT- und IT-Bedingungen gleichzeitig erfüllt: `SPREAD_3Om6Y(nSt=4)` ($m = 10, r = 59$, Rechenblock 1) erreicht $g = d_Y = 0$, $b_B = |B| = 3$, IT7 $= 4$, $\operatorname{Rang}(\text{AT}) = \operatorname{Rang}(\text{AT}|_{E(L)}) = 7$, IT14 $= 6$, $\dim G(S) = 6$, $\operatorname{rk}(M_3, M_{xc}) = 2$ und sogar **$t_{\text{all}} = 1$** — allerdings bei $d_\Omega = 5 > 1$. Die aktive Vollendung `Active_3Om6Y_Comp` ($m = 8, r = 87$) realisiert denselben 9-Summanden-Kern als echtes Brent-Verfahren mit $d_Y = 0, n = 1, \dim H_\lambda = 1, q = 1$ und **$t_\lambda = 1$** über allen fünf Körpern, dort jedoch bei $g = 42, d_\Omega = 20$. Die zugrundeliegende Erhaltungsgleichung bei ausgabedisjunkter Ergänzung erklärt, weshalb diese Bauart nicht auf $d_\Omega = 1, g = 0$ drückbar ist.

**offen** — Für die vier gezielt gesuchten Unterräume im exakten Profil $d = d_\Omega = 1, g = d_Y = 0$ — nämlich (a) drei einfache $\Omega$-Fasern mit $\ge 5$ $Y$-Fasern auf $V_0$, (b) Ausnahmeblöcke mit $b_B \ge 5$ paarweise verschiedenen $\Omega$-Fasern, (c) Dualform-Trägerrang $\operatorname{Rang}(\text{AT}|_{E(L)}) \ge 5$, und (d) generisches $\dim H_\lambda \ge 1$ bei ungerader Charakteristik bzw. $t_\lambda \ge 1$ über irgendeinem Körper — stellen die Rechenblöcke 2, 3 und 4A eine **Nullmessung** dar. Daraus folgt kein Ausschluss dieser Objekte; die Frage nach $t_\lambda = 0$ im Profil $d = d_\Omega = 1, g = d_Y = 0$ bleibt offen.

## 3. Methodik, Werkzeuge und Vorprüfungen

**hergeleitet (Prosa)** — Alle Berechnungen verwenden reines Python 3 aus der Standardbibliothek (`python3 -I -B`) und bauen direkt auf `antigravity-empirie-core.py`, `antigravity-kurzverfahren-flips.py` und `antigravity-kurzverfahren-kompakt.py` auf. Neu erstellt wurden fünf Skripte im Ordner `erkundung/steigung-150-31/quadratisch/`:

1. `antigravity-ausnahmegerade-diag.py`: Exaktes Diagnosemodul. Ergänzt `GF7_4Field` ($\mathbb{F}_7[X]/(X^4+X+1)$, explizit auf Irreduzibilität geprüft) zu `GF5_4Field`, `PrimeField` ($\mathbb{F}_{10007}, \mathbb{F}_{10^9+7}$) und `GF2ExtField(12, 0x1053)`. Für jedes Verfahren prüft es die Brent-Gleichungen (SC/FE über `verify_brent` und `analyze_algorithm` in zwei unabhängigen generischen Richtungen $(G, z, T)$), berechnet exakt die Stabilisatoralgebra $\mathcal{A}_M$, die Stabilisatorblöcke $B \subseteq \Omega$, den FP5-Grad ($0, 1, 2$), alle Grad-0-Ebenen $V_0$, den IT7-Rohspann, den Rang der 7-zeiligen (AT)-Matrix auf der gesamten Geraden $V_0$ (`AT`) und auf dem exakten Träger $E(L)$ der dualen Linearform (`L_AT`), die IT14-Kopplungsrangsumme $\sum_{y \in V_0} \operatorname{rk} F_y$, die IT13-Dimension $\dim G(S)$, den AT-§3.1-Rang $\operatorname{rk}(M_3, M_{xc})$, die Faseraggregation $G(H_\lambda)$ auf $V_0$ sowie die automatische Hindernisklassifikation.
2. `antigravity-ausnahmegerade-block1-handbau.py` (**Rechenblock 1**, 18,09 s): Exakte Handkonstruktionen (50 Brent-geprüfte Verfahren über allen fünf Körpern).
3. `antigravity-ausnahmegerade-block2-char2.py` (**Rechenblock 2**, 126,70 s): Geführte Charakteristik-2-Kontrollkampagne über $\mathbb{F}_2$ und $\mathbb{F}_4 \subset \mathbb{F}_{2^{12}}$ (da $|\mathbb{P}^1(\mathbb{F}_2)| = 3$ maximal drei $Y$-Fasern in $V_0$ zulässt, während $|\mathbb{P}^1(\mathbb{F}_4)| = 5$ und $|\mathrm{PGL}_2(\mathbb{F}_4)| = 60$ bis zu fünf $Y$-Fasern auf $V_0$ neben $\dim H_\lambda \ge 1$ ermöglichen).
4. `antigravity-ausnahmegerade-block3-suche.py` (**Rechenblock 3**, 118,58 s): Geführte Flip-, Plus-Step- und $Y$-Migrationssuche über $\mathbb{F}_5$ ($\to \mathbb{F}_{5^4}$) und $\mathbb{F}_7$ ($\to \mathbb{F}_{7^4}$) auf acht Startfamilien ($m \in \{3, 4, 5, 6\}$).
5. `antigravity-ausnahmegerade-block4-v0intern.py` (**Rechenblock 4**, 198,10 s): Teil A führt reine $V_0$-interne $\langle 2, 2, m \rangle$-Flip- und Plus-Step-Wanderungen durch (eingebettet in Zeilen 1–2 von $\langle 3, 2, m \rangle$ mit $2m$ Schulbuch-Summanden in Zeile 3, $r = r_0 + 2m$), wodurch sämtliche $r_0$ Summanden permanent auf derselben Grad-0-Ebene $V_0$ verbleiben und frei zwischen $\Omega$- und $Y$-Fasern mischen können; Teil B prüft die exakte IT14-Grenze $s_Y \in \{4, 5, 6\}$ sowie `SPREAD_3Om5Y` über allen fünf Körpern.

**hergeleitet (Prosa)** — Vor jeder teuren Volldiagnose in den Suchkampagnen (Blöcke 2, 3, 4A) laufen exakte Vorprüfungen: (i) die Längenbedingung $r \le 6m$ (da $g = r - 6m + \rho_J$ bei $r > 6m$ zwangsläufig $g > 0$ erzwingt; für $\dim H_\lambda \ge 1$ gilt sogar $r \le 6m - 2$), (ii) der IT7-Rohspann $\operatorname{rk}(\alpha|_{V_0}) = 4$, und (iii) die Faseranzahl auf $V_0$ (mindestens 6 bzw. 7 paarweise verschiedene Fasern auf $V_0$). Im ungeraden Suchlauf (Block 3) wird zusätzlich an jedem Checkpoint bei $r \le 6m - 2$ ein schneller $H_\lambda$-Test durchgeführt; jeder Einzelrahmen-Treffer wird sofort durch die generische Volldiagnose `analyze_exceptional_line` gegengeprüft (alle 7 Einzelrahmen-Auslöser in Block 3 stellten sich als spezielle $(z, T)$-Degenerationen mit generischem $\dim H_\lambda = 0$ heraus).

## 4. Befund zu $\operatorname{Rang}(\text{AT}) = 7$ bei $t_\lambda = 0$: Welche Bedingungen $t_\lambda = 0$ erzwingen

**hergeleitet (Prosa)** — Ausgangspunkt der Konstruktionen in Rechenblock 1 ist ein $\langle 2, 2, 1 \rangle$-Block `4Om` vom Rang 4 in $V_0 = \operatorname{span}(e_1, e_2)$, dessen vier Summanden sämtlich $\operatorname{rk}(\alpha_t) = 2$ besitzen und vier paarweise verschiedene projektive $\Omega$-Fasern bilden. Da in einem Rang-4-$\langle 2, 2, 1 \rangle$-Verfahren rechnerisch wie algebraisch ausschließlich $0, 1, 2$ oder $4$ Rang-2-Matrizen auftreten können (genau 3 ist unmöglich, weil die Determinantenbedingung auf der 4-elementigen Basis invertierbarer/singulärer Summanden keine 3-1-Aufteilung zulässt), liefert `4Om` den kleinstmöglichen Grad-0-Ausnahmeblock mit $b_B \ge 3$ und nicht-affinem $b_0|_B$. Ergänzt man `4Om` durch $k$ Spalten reiner $Y$-Blöcke in $V_0$ (`4Om+2Y`, `4Om+3Y`) oder koppelt `4Om` über eine gemeinsame $\Omega$-Faser $I_2$ mittels eines exakten $\alpha$-Flips an `Strassen(2,2,2)` (`4Om+St(coup)`, $m=3, r=17$) bzw. an $k \in \{1, 2, 3\}$ Kopien von `HK(3,2,3)` (`4Om+k*HK(coup)`, bis $m=10, r=51, r/m=5{,}10$), so erhält man über jedem der fünf Körper ein echtes, einkomponentig gekoppeltes Verfahren im exakten Zielprofil $d = d_\Omega = 1, g = d_Y = 0$ mit:
- Normalform FP5-Grad 0 (`b_B = 4`, $|B| \in \{4, 5, 6, 7\}$, $\tau = 1$),
- $3\text{--}6$ paarweise verschiedenen $Y$-Fasern auf derselben Geraden $V_0$ (insgesamt $7\text{--}10$ Fasern auf $V_0$),
- IT7-Rohspann $= 4$ und **vollem $\operatorname{Rang}(\text{AT}) = 7$** auf den Fasern von $V_0$,
- und in Charakteristik 2 zusätzlich **$\dim H_\lambda = k \in \{1, 2, 3\}$** (geerbt von `HK(3,2,3)`).

**hergeleitet (Prosa)** — Trotz $\operatorname{Rang}(\text{AT}) = 7$ (und in Charakteristik 2 trotz $\dim H_\lambda \ge 1$ und Einkomponentigkeit) gilt bei all diesen Verfahren $t_\lambda = 0$. Die exakte Dualform-Diagnose in `antigravity-ausnahmegerade-diag.py` identifiziert präzise die Kette der Bedingungen, die $t_\lambda = 0$ erzwingt:

1. **Entkopplung des Dualform-Trägers $E(L)$ von $Y \cap V_0$ ($\operatorname{Rang}(\text{AT}|_{E(L)}) = 4 < 7$):** Die duale Linearform $L \in (K'')^\perp$, welche die Ausnahmerelation auf dem Block $B$ ausliest, annulliert $K''$ bereits dann, wenn man sie auf sämtlichen $Y$-Fasern identisch null setzt ($L|_Y = 0$). Daher ist der tatsächliche Träger $E(L) = B$ (nur $b_B = 4$ Fasern statt $\ge 7$). Eingeschränkt auf $E(L)$ hat die 7-zeilige Matrix (AT) höchstens Rang $|B_{\text{red}}| = 4 < 7$. Der Sieben-Faser-Test AT7 schlägt also nicht auf der geometrischen Geraden $V_0$ fehl, wohl aber **auf dem Träger $E(L)$ der Linearform $L$**.
2. **Zusammenbruch von IT13 ($\dim G(S) = 2 < 5$) und AT §3.1 ($\operatorname{rk}(M_3, M_{xc}) = 1 < 2$):** Weil der 4-$\Omega$-Block $B$ bereits für sich allein die volle 2-dimensionale Relation $\dim(M_B) = 2$ im $B$-Anteil schließt, werden durch das Hinzufügen von $Y$-Fasern (oder durch den $\alpha$-Flip auf $I_2$) keine neuen $B$–$Y$-Koppelrelationen im Sinne von IT10/IT11 erzeugt. In `4Om+St(coup)` und `4Om+k*HK(coup)` ist zwar die Rohkopplungssumme `IT14` formal $\in \{3, 6, 9\}$ wegen der mehrfach besetzten Faser $I_2$, aber die Faserbild-Dimension $\dim G(S)$ bleibt starr bei $2 < 5$ (IT13 verletzt) und der Paarungsrang $\operatorname{rk}(M_3, M_{xc})$ bleibt bei $1 < 2$ (AT §3.1 verletzt).
3. **Verschwinden von $H_\lambda$ (ungerade Charakteristik) bzw. von $G(H_\lambda)$ auf $V_0$ (Charakteristik 2):** Bei ungerader Charakteristik ($\mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{10007}, \mathbb{F}_{10^9+7}$) gilt zusätzlich $\dim H_\lambda = 0$. Bemerkenswert ist der Kontrollfall Charakteristik 2 (`4Om+k*HK(coup)` in Block 1 und 91 Treffer in Block 2 über $\mathbb{F}_4 \to \mathbb{F}_{2^{12}}$): Dort ist $\dim H_\lambda \in \{1, 2, 3\}$ echt positiv, und der $\alpha$-Flip auf der Faser $I_2$ verbindet den `4Om`-Block einkomponentig (`comps=1`) mit `HK(3,2,3)`. Dennoch bleibt die Faseraggregation $G(H_\lambda)$ auf der Ausnahmegeraden $V_0$ identisch null (`G(H_lam)=0_on_line`), weil der HK-Anteil von $H_\lambda$ auf der mehrfach besetzten Faser $I_2$ gegenläufige Koeffizienten besitzt, die sich bei der Projektion auf den Faserraum wegheben; entsprechend gilt $L(b_0 c_\lambda h) = 0$ für alle $h \in H_\lambda$.

**hergeleitet (Prosa)** — Ein analoges Phänomen zeigte sich auch im Suchlauf von Block 3 (`Str1+sb1(m3,r17)` über $\mathbb{F}_5$, Kennung `block3:F_5:Str1+sb1(m3,r17):seed=3501:R=3:S=39`): Dort liegt im Zielprofil $d = d_\Omega = 1, g = d_Y = 0$ eine Grad-0-Ebene $V_0$ mit $3$ einfachen $\Omega$-Fasern, $4$ $Y$-Fasern, IT7 $= 4$ und **$\operatorname{Rang}(\text{AT}) = 7$** vor, doch besitzt $M_\Omega$ gar keinen $\delta_B = 1$-Stabilisatorblock (`NF = none`, $M_\Omega$ ist vollständig stabilisatorinvariant, $\operatorname{Rang}(\text{AT}|_{E(L)}) = 0$). Auch dies unterstreicht, dass erst die Kopplung an den Träger $E(L)$ (und nicht das bloße Zählen kollinearer Fasern auf $V_0$) die scharfe Hürde darstellt.

## 5. Direkte IT10-Synthese (3 einfache $\Omega$ + $s_Y$ einfache $Y$) und Erhaltungsobstruktion

**hergeleitet (Prosa)** — Um zu prüfen, ob die Hürde $\operatorname{Rang}(\text{AT}|_{E(L)}) = 7$ zusammen mit IT13 und AT §3.1 überhaupt durch einen Grad-0-Block mit genau drei einfachen $\Omega$-Fasern erreichbar ist, wurde das IT10-Gleichungssystem für $B = \{b_1, b_2, b_3\}$ (nicht-affines $b_0|_B$, $U_B = 0$) und $s_Y \in \{4, 5, 6\}$ paarweise verschiedene $Y$-Fasern auf $V_0$ exakt berechnet (`_build_3om_sy_core` in Block 4B bzw. `_build_3om_6y_core` in Block 1). Zuvor war algebraisch zu beobachten, dass der Fall $\dim U_B = 1$ bei drei einfachen $\Omega$-Fasern mit nicht-affinem $b_0$ keine nichttriviale konstante $Y$-Kopplung zulässt (da $M_B = U_B + x U_B$ nicht konstant in $z$ ist); der relevante Fall ist also $U_B = 0$ mit 3 Ausgaben auf dem Block.

**hergeleitet (Prosa)** — Für $N = 3 + s_Y$ Summanden und 3 Ausgaben hat das lineare Brent-System auf dem Block 24 Gleichungen in $2N + 6 = 12 + 2s_Y$ Unbekannten mit konstantem Rang 20 über allen fünf Körpern ($\mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_{10007}, \mathbb{F}_{10^9+7}, \mathbb{F}_{2^{12}}$). Daraus ergibt sich eine scharfe Stufung an der IT14-Grenze:
- **$s_Y = 4$ (7 Summanden):** $2N + 6 = 20$ Spalten bei Rang 20 $\implies$ Lösungsraumdimension $0$. Es existiert kein nichttrivialer 3-Ausgaben-IT10-Kern (rechnerische Bestätigung der IT14-Ausschlussgrenze über allen fünf Körpern).
- **$s_Y = 5$ (8 Summanden, `SPREAD_3Om5Y` in Rechenblock 4B):** $2N + 6 = 22$ Spalten $\implies$ Lösungsraumdimension $2$ (zwei unabhängige $\beta$-Spalten). Eingebettet mit $n_{\text{St}} \in \{2, 3\}$ Strassen-Blöcken ($m = 6, r = 36$ bzw. $m = 8, r = 47$) entstehen echte Brent-Verfahren über allen fünf Körpern mit `NF = Grad0(bB=3, |B|=3, tau=1)`, IT7 $= 4$, $\operatorname{Rang}(\text{AT}) = 7$, **$\operatorname{Rang}(\text{AT}|_{E(L)}) = 7$**, **IT14 $= 5$** und $\operatorname{rk}(M_3, M_{xc}) = 2$. Weil die 2 unabhängigen $\beta$-Spalten jedoch nur 2 von 3 Ausgaben-Freiheitsgraden abdecken, erzwingt diese Konstruktion $g = 1, d_\Omega = 3$, **$\dim G(S) = 4 < 5$** (Verletzung von IT13 trotz IT14 $= 5$) und $t_{\text{all}} = 0$.
- **$s_Y = 6$ (9 Summanden, `SPREAD_3Om6Y` und `Active_3Om6Y_Comp` in Rechenblock 1):** $2N + 6 = 24$ Spalten $\implies$ Lösungsraumdimension $4$. Hier passieren **sämtliche** AT- und IT-Bedingungen gleichzeitig: `NF = Grad0(bB=3, |B|=3, tau=1)`, IT7 $= 4$, $\operatorname{Rang}(\text{AT}) = \operatorname{Rang}(\text{AT}|_{E(L)}) = 7$, IT14 $= 6$, **$\dim G(S) = 6 \ge 5$** und **$\operatorname{rk}(M_3, M_{xc}) = 2$**. Mit $n_{\text{St}} = 4$ Strassen-Blöcken (`SPREAD_3Om6Y(nSt=4)`, $m = 10, r = 59$, $r/m = 5{,}90$) wird über allen fünf Körpern $g = d_Y = 0$ sowie **$t_{\text{all}} = 1$** (bei $H_\lambda = 0, t_\lambda = 0$) erreicht; mit einer aktiven Grad-3-Polynomrelation auf den 4 $\beta$-Spalten (`Active_3Om6Y_Comp`, $m = 8, r = 87$) wird sogar ein volles Brent-Verfahren mit $d_Y = 0, n = 1, \dim H_\lambda = 1, q = 1$ und **$t_\lambda = 1$** über allen fünf Körpern realisiert (bei $g = 42, d_\Omega = 20$, `ok_9 = True`).

**hergeleitet (Prosa)** — Weshalb liefern diese ausgabedisjunkten Vervollständigungen ($C_{\text{roh}} = C_{\text{Block}} \oplus C_R$) des 9-Summanden-IT10-Kerns kein Verfahren mit $d_\Omega = 1, g = 0$? Der 9-Summanden-Block deckt 3 Ausgaben in $V_0$ ab, besitzt also gegenüber der Schulbuch-Grundrate $2 \cdot 3 = 6$ einen **Summandenüberschuss von $+3$** und trägt bereits $\dim(K''_{\text{Block}}/K'_{\text{Block}}) = 2$ zur $\Omega$-Defektdimension bei. Um global $g = r - 6m + \rho_J = 0$ mit $\rho_J \ge 1$ zu erreichen, muss der ausgabedisjunkte Rest $R$ mindestens $3 + \rho_J \ge 4$ Summanden gegenüber $6m_R$ einsparen. Jede Einsparung durch einen Strassen-$\langle 2, 2, 2 \rangle$-Block spart genau 1 Summanden, fügt aber seinerseits eine $\Omega$-Faser und damit $+1$ zu $\dim(K''_R/K'_R)$ hinzu; bei $n_{\text{St}} = 4$ resultiert exakt $d_\Omega = 2 + 4 - 1 = 5$ (bei $n_{\text{St}} = 3$ und $\rho_J = 0$ ebenfalls $d_\Omega = 5$, da die 4 $\beta$-Spalten auf $m=8$ eine zusätzliche $\Omega$-Relation erzeugen). Eine Vervollständigung des 3-$\Omega$-6-$Y$-Kerns ins Zielprofil $d_\Omega = 1, g = 0$ wäre daher nur über **ausgabenverkoppelte** Ergänzungen möglich, die Summanden einsparen, ohne zusätzliche $d_\Omega$-Defekte zu erzeugen — wofür bislang keine Konstruktion vorliegt.

## 6. Kandidatentabelle

**hergeleitet (Prosa)** — Die folgende Tabelle fasst die repräsentativen Brent-geprüften Kandidaten aller fünf Körper ($\mathbb{F}_5 \to \mathbb{F}_{5^4}$, $\mathbb{F}_7 \to \mathbb{F}_{7^4}$, $\mathbb{F}_{10007}$, $\mathbb{F}_{10^9+7}$, $\mathbb{F}_2/\mathbb{F}_4 \to \mathbb{F}_{2^{12}}$) aus den vier Rechenblöcken zusammen. In der Spalte „Fasern auf der Geraden ($\Omega/Y$)“ steht `b_B(|B|) / b_Y(n_Y)` (Anzahl paarweise verschiedener Fasern und in Klammern die Gesamtzahl der Summanden auf $V_0$); `Rang (AT)` gibt den Rang der 7-zeiligen (AT)-Matrix auf allen Fasern von $V_0$ an, `AT|_E(L)` den Rang eingeschränkt auf den Träger $E(L)$ der dualen Linearform $L$.

### 6.1 Exaktes Zielprofil $d = d_\Omega = 1, g = d_Y = 0$ (FP5-Grad 0 und Suchtreffer)

| Körper | $m$ | $r$ | $r/m$ | Normalform | Fasern auf der Geraden ($\Omega/Y$) | Rang (AT) | $\text{AT}|_{E(L)}$ | IT14 | $\dim H_\lambda$ | $t_\lambda$ | Brent geprüft | Reproduktionskennung |
| :--- | ---: | ---: | ---: | :--- | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 3 | 18 | 6,00 | Grad 0 ($b_B=4, |B|=4$) | 4(4) / 4(8) | 7 | 4 | 0 | 0 | 0 | ja (SC/FE) | `block1:4Om+2Y:F_5:seed=2026` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 4 | 24 | 6,00 | Grad 0 ($b_B=4, |B|=4$) | 4(4) / 6(12) | 7 | 4 | 0 | 0 | 0 | ja (SC/FE) | `block1:4Om+3Y:F_5:seed=2026` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 3 | 17 | 5,67 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+St:F_5:seed=2026` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 4 | 21 | 5,25 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+HK:F_5:seed=2026` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 5 | 27 | 5,40 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 5(10) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+HK+Y:F_5:seed=2026` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 7 | 36 | 5,14 | Grad 0 ($b_B=4, |B|=6$) | 4(6) / 3(12) | 7 | 4 | 6 | 0 | 0 | ja (SC/FE) | `block1:4Om+2HK:F_5:seed=2026` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 10 | 51 | 5,10 | Grad 0 ($b_B=4, |B|=7$) | 4(7) / 3(18) | 7 | 4 | 9 | 0 | 0 | ja (SC/FE) | `block1:4Om+3HK:F_5:seed=2026` |
| $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$) | 3 | 17 | 5,67 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+St:F_7:seed=2026` |
| $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$) | 4 | 21 | 5,25 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+HK:F_7:seed=2026` |
| $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$) | 10 | 51 | 5,10 | Grad 0 ($b_B=4, |B|=7$) | 4(7) / 3(18) | 7 | 4 | 9 | 0 | 0 | ja (SC/FE) | `block1:4Om+3HK:F_7:seed=2026` |
| $\mathbb{F}_{10007}$ | 3 | 17 | 5,67 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+St:F_10007:seed=2026` |
| $\mathbb{F}_{10007}$ | 4 | 21 | 5,25 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+HK:F_10007:seed=2026` |
| $\mathbb{F}_{10007}$ | 10 | 51 | 5,10 | Grad 0 ($b_B=4, |B|=7$) | 4(7) / 3(18) | 7 | 4 | 9 | 0 | 0 | ja (SC/FE) | `block1:4Om+3HK:F_10007:seed=2026` |
| $\mathbb{F}_{10^9+7}$ | 3 | 17 | 5,67 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+St:F_1e9+7:seed=2026` |
| $\mathbb{F}_{10^9+7}$ | 4 | 21 | 5,25 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | 0 | 0 | ja (SC/FE) | `block1:4Om+HK:F_1e9+7:seed=2026` |
| $\mathbb{F}_{10^9+7}$ | 10 | 51 | 5,10 | Grad 0 ($b_B=4, |B|=7$) | 4(7) / 3(18) | 7 | 4 | 9 | 0 | 0 | ja (SC/FE) | `block1:4Om+3HK:F_1e9+7:seed=2026` |
| $\mathbb{F}_{2^{12}}$ | 4 | 21 | 5,25 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 3(6) | 7 | 4 | 3 | **1** | 0 | ja (SC/FE) | `block1:4Om+HK:F_{2^12}:seed=2026` |
| $\mathbb{F}_{2^{12}}$ | 5 | 27 | 5,40 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 5(10) | 7 | 4 | 3 | **1** | 0 | ja (SC/FE) | `block1:4Om+HK+Y:F_{2^12}:seed=2026` |
| $\mathbb{F}_{2^{12}}$ | 7 | 36 | 5,14 | Grad 0 ($b_B=4, |B|=6$) | 4(6) / 3(12) | 7 | 4 | 6 | **2** | 0 | ja (SC/FE) | `block1:4Om+2HK:F_{2^12}:seed=2026` |
| $\mathbb{F}_{2^{12}}$ | 10 | 51 | 5,10 | Grad 0 ($b_B=4, |B|=7$) | 4(7) / 3(18) | 7 | 4 | 9 | **3** | 0 | ja (SC/FE) | `block1:4Om+3HK:F_{2^12}:seed=2026` |
| $\mathbb{F}_4 \to \mathbb{F}_{2^{12}}$ | 5 | 27 | 5,40 | Grad 0 ($b_B=4, |B|=5$) | 4(5) / 5(10) | 7 | 4 | 3 | **1** | 0 | ja (SC/FE) | `block2:F_4:4Om+HK+Y(m=5):seed=2402:R=12:S=7` |
| $\mathbb{F}_4 \to \mathbb{F}_{2^{12}}$ | 5 | 26 | 5,20 | Grad 0 ($b_B=2, |B|=3$) | 2(3) / 3(10) | 5 | 4 | 5 | **1** | 0 | ja (SC/FE) | `block2:F_4:HK+St2(m=5):seed=2402:R=1:S=47` |
| $\mathbb{F}_2 \to \mathbb{F}_{2^{12}}$ | 5 | 26 | 5,20 | keine ($\delta_B=0$) | 1(2) / 3(11) | 4 | 0 | — | **1** | 0 | ja (SC/FE) | `block2:F_2:HK+St2(m=5):seed=2401:R=0:S=15` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 3 | 17 | 5,67 | keine ($\delta_B=0$) | 3(3) / 4(8) | 7 | 0 | — | 0 | 0 | ja (SC/FE) | `block3:F_5:Str1+sb1(m3,r17):seed=3501:R=3:S=39` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 3 | 17 | 5,67 | Grad 0 ($b_B=2, |B|=2$) | 2(2) / 4(8) | 6 | 4 | 2 | 0 | 0 | ja (SC/FE) | `block3:F_5:Str1+sb1(m3,r17):seed=3501:R=1:S=15` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 5 | 28 | 5,60 | Grad 0 ($b_B=4, |B|=4$) | 4(4) / 3(12) | 7 | 4 | 0 | 0 | 0 | ja (SC/FE) | `block4A:F_5:4Om+2St(m5,r0=18):seed=4501:R=0:S=5` |
| $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$) | 5 | 28 | 5,60 | Grad 0 ($b_B=4, |B|=4$) | 4(4) / 3(12) | 7 | 4 | 0 | 0 | 0 | ja (SC/FE) | `block4A:F_7:4Om+2St(m5,r0=18):seed=4701:R=0:S=5` |

### 6.2 Direkte IT10-Konstruktionen mit 3 einfachen $\Omega$-Fasern + 5–6 einfachen $Y$-Fasern (außerhalb $d_\Omega = 1, g = 0$)

| Körper | $m$ | $r$ | $r/m$ | $(g, d_\Omega, d_Y)$ | Normalform | Fasern auf der Geraden ($\Omega/Y$) | Rang (AT) | $\text{AT}|_{E(L)}$ | IT14 | $\dim G(S)$ | $\dim H_\lambda$ | $t_\lambda$ | Brent geprüft | Reproduktionskennung |
| :--- | ---: | ---: | ---: | :--- | :--- | :--- | ---: | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 6 | 36 | 6,00 | $(1, 3, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 6(19) | 7 | **7** | **5** | 4 | 0 | 0 | ja (SC/FE) | `block4B:spread3Om5Y:F_5:nSt=2:seed=42` |
| $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$) | 8 | 47 | 5,88 | $(1, 3, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 7(25) | 7 | **7** | **5** | 4 | 0 | 0 | ja (SC/FE) | `block4B:spread3Om5Y:F_7:nSt=3:seed=42` |
| $\mathbb{F}_{10007}$ | 8 | 47 | 5,88 | $(1, 3, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 7(25) | 7 | **7** | **5** | 4 | 0 | 0 | ja (SC/FE) | `block4B:spread3Om5Y:F_10007:nSt=3:seed=42` |
| $\mathbb{F}_{10^9+7}$ | 8 | 47 | 5,88 | $(1, 3, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 7(25) | 7 | **7** | **5** | 4 | 0 | 0 | ja (SC/FE) | `block4B:spread3Om5Y:F_1e9+7:nSt=3:seed=42` |
| $\mathbb{F}_{2^{12}}$ | 8 | 47 | 5,88 | $(1, 3, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 6(25) | 7 | **7** | **5** | 4 | 0 | 0 | ja (SC/FE) | `block4B:spread3Om5Y:F_{2^12}:nSt=3:seed=42` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 10 | 59 | 5,90 | $(0, 5, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 6(32) | 7 | **7** | **6** | **6** | 0 | 0 ($t_{\text{all}}=1$) | ja (SC/FE) | `block1:spread3Om6Y:F_5:nSt=4:seed=42` |
| $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$) | 10 | 59 | 5,90 | $(0, 5, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 8(32) | 7 | **7** | **6** | **6** | 0 | 0 ($t_{\text{all}}=1$) | ja (SC/FE) | `block1:spread3Om6Y:F_7:nSt=4:seed=42` |
| $\mathbb{F}_{10007}$ | 10 | 59 | 5,90 | $(0, 5, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 8(32) | 7 | **7** | **6** | **6** | 0 | 0 ($t_{\text{all}}=1$) | ja (SC/FE) | `block1:spread3Om6Y:F_10007:nSt=4:seed=42` |
| $\mathbb{F}_{10^9+7}$ | 10 | 59 | 5,90 | $(0, 5, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 8(32) | 7 | **7** | **6** | **6** | 0 | 0 ($t_{\text{all}}=1$) | ja (SC/FE) | `block1:spread3Om6Y:F_1e9+7:nSt=4:seed=42` |
| $\mathbb{F}_{2^{12}}$ | 10 | 59 | 5,90 | $(0, 5, 0)$ | Grad 0 ($b_B=3, |B|=3$) | 3(3) / 7(32) | 7 | **7** | **6** | **6** | 0 | 0 ($t_{\text{all}}=1$) | ja (SC/FE) | `block1:spread3Om6Y:F_{2^12}:nSt=4:seed=42` |
| $\mathbb{F}_5$ ($\mathbb{F}_{5^4}$) | 8 | 87 | 10,88 | $(42, 20, 0)$ | Grad 0 ($b_B=3, |B|=3$ im Kern) | 3(3) / 6(6) im Kern | 7 | **7** | **6** | **6** | **1** | **1** | ja (SC/FE) | `block1:active3Om6Y:F_5:seed=42` |
| $\mathbb{F}_7$ ($\mathbb{F}_{7^4}$) | 8 | 87 | 10,88 | $(42, 20, 0)$ | Grad 0 ($b_B=3, |B|=3$ im Kern) | 3(3) / 6(6) im Kern | 7 | **7** | **6** | **6** | **1** | **1** | ja (SC/FE) | `block1:active3Om6Y:F_7:seed=43` |
| $\mathbb{F}_{10007}$ | 8 | 87 | 10,88 | $(42, 20, 0)$ | Grad 0 ($b_B=3, |B|=3$ im Kern) | 3(3) / 6(6) im Kern | 7 | **7** | **6** | **6** | **1** | **1** | ja (SC/FE) | `block1:active3Om6Y:F_10007:seed=42` |
| $\mathbb{F}_{10^9+7}$ | 8 | 87 | 10,88 | $(42, 20, 0)$ | Grad 0 ($b_B=3, |B|=3$ im Kern) | 3(3) / 6(6) im Kern | 7 | **7** | **6** | **6** | **1** | **1** | ja (SC/FE) | `block1:active3Om6Y:F_1e9+7:seed=42` |
| $\mathbb{F}_{2^{12}}$ | 8 | 87 | 10,88 | $(42, 20, 0)$ | Grad 0 ($b_B=3, |B|=3$ im Kern) | 3(3) / 6(6) im Kern | 7 | **7** | **6** | **6** | **1** | **1** | ja (SC/FE) | `block1:active3Om6Y:F_{2^12}:seed=42` |

## 7. Abgedeckte Teilräume und Nullmessungen

**offen** — Über die vier Rechenblöcke (Gesamt-Rechenzeit 461,47 s, weit innerhalb der sechs zulässigen 30-Minuten-Blöcke) wurden insgesamt 60 handkonstruierte Vollverfahren sowie 9.567 gescreente Such-Checkpoints (davon 5.744 voll diagnostiziert und 1.561 im exakten Profil $d = d_\Omega = 1, g = d_Y = 0$) untersucht. Die folgenden Teilräume blieben ohne Treffer (**Nullmessung**, kein Ausschluss):

1. **Drei einfache $\Omega$-Fasern + $\ge 5$ $Y$-Fasern in $V_0$ im exakten Profil $d = d_\Omega = 1, g = d_Y = 0$:** 0 Treffer in Block 2 ($\mathbb{F}_2, \mathbb{F}_4$; 1.305 gescreent), Block 3 ($\mathbb{F}_5, \mathbb{F}_7$; 2.592 gescreent, 8 Startfamilien $m \in \{3..6\}$) und Block 4A (reine $V_0$-interne $\langle 2, 2, m \rangle$-Wanderungen über $\mathbb{F}_5, \mathbb{F}_7, \mathbb{F}_4$; 5.670 gescreent, 7 Startfamilien $m \in \{2..5\}, r_0 \le 19$).
2. **Ausnahmeblöcke mit $b_B \ge 5$ paarweise verschiedenen $\Omega$-Fasern in $d = d_\Omega = 1, g = d_Y = 0$:** 0 Treffer über alle Blöcke 2, 3, 4A; in sämtlichen Suchläufen blieb $b_B \le 4$.
3. **Dualform-Trägerrang $\operatorname{Rang}(\text{AT}|_{E(L)}) \ge 5$ im exakten Profil $d = d_\Omega = 1, g = d_Y = 0$:** 0 Treffer über alle Blöcke 1–4; das Maximum im exakten Zielprofil war durchgängig $\operatorname{Rang}(\text{AT}|_{E(L)}) = 4$ (trotz $\operatorname{Rang}(\text{AT}) = 7$ auf ganz $V_0$).
4. **Generisches $\dim H_\lambda \ge 1$ bei ungerader Charakteristik ($\mathbb{F}_5, \mathbb{F}_7$) bei $r \le 6m - 2$:** 0 bestätigte Treffer unter allen 2.592 Checkpoints in Block 3 (die 7 Einzelrahmen-Auslöser von `quick_dim_Hlam` erwiesen sich bei generischer Nachprüfung als $\dim H_\lambda = 0$).
5. **$G(H_\lambda) > 0$ auf $V_0$ und $t_\lambda \ge 1$ im exakten Profil $d = d_\Omega = 1, g = d_Y = 0$:** 0 Treffer über alle vier Rechenblöcke und alle fünf Körper (einschließlich der 231 Charakteristik-2-Treffer mit $\dim H_\lambda = 1$ in Block 2 und der 4 gekoppelten `4Om + k*HK`-Verfahren mit $\dim H_\lambda \in \{1, 2, 3\}$ in Block 1).

**offen** — Nicht abgedeckt wurden insbesondere: (i) ausgabenverkoppelte (nicht ausgabedisjunkte) algebraische Vervollständigungen des 9-Summanden-IT10-Kerns mit $m \ge 8$ ohne Erhöhung von $d_\Omega$, (ii) systematische Flip-Graphen für $m \ge 7$ bei ungerader Charakteristik, sowie (iii) nicht-lokale algebraische Varietätensuchen nach $\langle 2, 2, m \rangle$-Verfahren mit $b_B \ge 5$ und $d_\Omega = 1$.

## 8. Leseprotokoll und Offenlegung

**übernommen (Quelle)** — Folgende freigegebene Dateien wurden gelesen: `CLAUDE.md`, `versuche/README.md`, `versuche/V-R9-relativer-rangverlust.md`, `erkundung/steigung-150-31/auftrag-antigravity-ausnahmegerade.md`, `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md`, `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md`, `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md`, `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-flips.py`, `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-kompakt.py`, `erkundung/steigung-150-31/quadratisch/antigravity-empirie-core.py`, `erkundung/steigung-150-31/quadratisch/antigravity-empirie-suche-rangschranke.py`, `erkundung/steigung-150-31/quadratisch/antigravity-empirie-testlauf.py`, `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` (Abschnitte B.3–B.4.1), `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` (§3, §5).

**hergeleitet (Prosa)** — Keine Datei der Sperrliste (`pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`) wurde geöffnet. Es wurden keine Subagenten und keine Fremdmodelle eingesetzt. Genutzt wurden vier Rechenblöcke (Gesamtdauer 461,47 s). Alle Ergebnisse sind direkt über folgende Befehle im Wurzelverzeichnis des Repositories reproduzierbar:

```bash
python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade-diag.py
python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade-block1-handbau.py
python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade-block2-char2.py
python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade-block3-suche.py
python3 -I -B erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade-block4-v0intern.py
```

## Anhang: Unveränderte Rohausgaben

### A.1 Selbsttest `antigravity-ausnahmegerade-diag.py`

```text
HK F_5^4                         | F_{5^4}  | m= 3 r=15 | g=0 d=0(O=0,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=1(1),Y=3(6),sp=4,AT=4,L_AT=0]           | -
HK F_7^4                         | F_{7^4}  | m= 3 r=15 | g=0 d=0(O=0,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=1(1),Y=3(6),sp=4,AT=4,L_AT=0]           | -
HK F_10007                       | F_10007  | m= 3 r=15 | g=0 d=0(O=0,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=1(1),Y=3(6),sp=4,AT=4,L_AT=0]           | -
HK F_2^12                        | F_{2^12} | m= 3 r=15 | g=0 d=0(O=0,Y=0) H=1 tL=0 | NF=none                   | maxV0[Om=1(1),Y=3(6),sp=4,AT=4,L_AT=0]           | -
```

### A.2 Rechenblock 1: `antigravity-ausnahmegerade-block1-handbau.py`

```text
=====================================================================================================================================================================
COMPUTE BLOCK 1 / PART 1: EXACT PROFILE d = d_Om = 1, g = d_Y = 0, FP5 GRAD 0, IT7 = 4, RANK(AT) = 7
=====================================================================================================================================================================
[comps=3] 4Om+2Y:F_5                       | F_{5^4}  | m= 3 r=18 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=4(8),sp=4,AT=7,L_AT=4,IT14=0]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2Y:F_5:seed=2026
[comps=4] 4Om+3Y:F_5                       | F_{5^4}  | m= 4 r=24 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=6(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3Y:F_5:seed=2026
[comps=1] 4Om+St(coup):F_5                 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+St:F_5:seed=2026
[comps=1] 4Om+HK(coup):F_5                 | F_{5^4}  | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK:F_5:seed=2026
[comps=2] 4Om+HK+Y(coup):F_5               | F_{5^4}  | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK+Y:F_5:seed=2026
[comps=1] 4Om+2HK(coup):F_5                | F_{5^4}  | m= 7 r=36 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=6,tau=1) | exc[Om=4(6),Y=3(12),sp=4,AT=7,L_AT=4,IT14=6]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2HK:F_5:seed=2026
[comps=1] 4Om+3HK(coup):F_5                | F_{5^4}  | m=10 r=51 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=7,tau=1) | exc[Om=4(7),Y=3(18),sp=4,AT=7,L_AT=4,IT14=9]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3HK:F_5:seed=2026
[comps=3] 4Om+2Y:F_7                       | F_{7^4}  | m= 3 r=18 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=4(8),sp=4,AT=7,L_AT=4,IT14=0]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2Y:F_7:seed=2026
[comps=4] 4Om+3Y:F_7                       | F_{7^4}  | m= 4 r=24 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=6(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3Y:F_7:seed=2026
[comps=1] 4Om+St(coup):F_7                 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+St:F_7:seed=2026
[comps=1] 4Om+HK(coup):F_7                 | F_{7^4}  | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK:F_7:seed=2026
[comps=2] 4Om+HK+Y(coup):F_7               | F_{7^4}  | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK+Y:F_7:seed=2026
[comps=1] 4Om+2HK(coup):F_7                | F_{7^4}  | m= 7 r=36 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=6,tau=1) | exc[Om=4(6),Y=3(12),sp=4,AT=7,L_AT=4,IT14=6]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2HK:F_7:seed=2026
[comps=1] 4Om+3HK(coup):F_7                | F_{7^4}  | m=10 r=51 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=7,tau=1) | exc[Om=4(7),Y=3(18),sp=4,AT=7,L_AT=4,IT14=9]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3HK:F_7:seed=2026
[comps=3] 4Om+2Y:F_10007                   | F_10007  | m= 3 r=18 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=4(8),sp=4,AT=7,L_AT=4,IT14=0]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2Y:F_10007:seed=2026
[comps=4] 4Om+3Y:F_10007                   | F_10007  | m= 4 r=24 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=6(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3Y:F_10007:seed=2026
[comps=1] 4Om+St(coup):F_10007             | F_10007  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+St:F_10007:seed=2026
[comps=1] 4Om+HK(coup):F_10007             | F_10007  | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK:F_10007:seed=2026
[comps=2] 4Om+HK+Y(coup):F_10007           | F_10007  | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK+Y:F_10007:seed=2026
[comps=1] 4Om+2HK(coup):F_10007            | F_10007  | m= 7 r=36 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=6,tau=1) | exc[Om=4(6),Y=3(12),sp=4,AT=7,L_AT=4,IT14=6]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2HK:F_10007:seed=2026
[comps=1] 4Om+3HK(coup):F_10007            | F_10007  | m=10 r=51 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=7,tau=1) | exc[Om=4(7),Y=3(18),sp=4,AT=7,L_AT=4,IT14=9]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3HK:F_10007:seed=2026
[comps=3] 4Om+2Y:F_1e9+7                   | F_1000000007 | m= 3 r=18 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=4(8),sp=4,AT=7,L_AT=4,IT14=0]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2Y:F_1e9+7:seed=2026
[comps=4] 4Om+3Y:F_1e9+7                   | F_1000000007 | m= 4 r=24 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=6(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3Y:F_1e9+7:seed=2026
[comps=1] 4Om+St(coup):F_1e9+7             | F_1000000007 | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+St:F_1e9+7:seed=2026
[comps=1] 4Om+HK(coup):F_1e9+7             | F_1000000007 | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK:F_1e9+7:seed=2026
[comps=2] 4Om+HK+Y(coup):F_1e9+7           | F_1000000007 | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+HK+Y:F_1e9+7:seed=2026
[comps=1] 4Om+2HK(coup):F_1e9+7            | F_1000000007 | m= 7 r=36 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=6,tau=1) | exc[Om=4(6),Y=3(12),sp=4,AT=7,L_AT=4,IT14=6]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2HK:F_1e9+7:seed=2026
[comps=1] 4Om+3HK(coup):F_1e9+7            | F_1000000007 | m=10 r=51 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=7,tau=1) | exc[Om=4(7),Y=3(18),sp=4,AT=7,L_AT=4,IT14=9]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3HK:F_1e9+7:seed=2026
[comps=3] 4Om+2Y:F_{2^12}                  | F_{2^12} | m= 3 r=18 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=4(8),sp=4,AT=7,L_AT=4,IT14=0]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+2Y:F_{2^12}:seed=2026
[comps=4] 4Om+3Y:F_{2^12}                  | F_{2^12} | m= 4 r=24 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=6(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+3Y:F_{2^12}:seed=2026
[comps=1] 4Om+St(coup):F_{2^12}            | F_{2^12} | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13) | block1:4Om+St:F_{2^12}:seed=2026
[comps=1] 4Om+HK(coup):F_{2^12}            | F_{2^12} | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line | block1:4Om+HK:F_{2^12}:seed=2026
[comps=2] 4Om+HK+Y(coup):F_{2^12}          | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line | block1:4Om+HK+Y:F_{2^12}:seed=2026
[comps=1] 4Om+2HK(coup):F_{2^12}           | F_{2^12} | m= 7 r=36 | g=0 d=1(O=1,Y=0) H=2 tL=0 | NF=Grad0(bB=4,|B|=6,tau=1) | exc[Om=4(6),Y=3(12),sp=4,AT=7,L_AT=4,IT14=6]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line | block1:4Om+2HK:F_{2^12}:seed=2026
[comps=1] 4Om+3HK(coup):F_{2^12}           | F_{2^12} | m=10 r=51 | g=0 d=1(O=1,Y=0) H=3 tL=0 | NF=Grad0(bB=4,|B|=7,tau=1) | exc[Om=4(7),Y=3(18),sp=4,AT=7,L_AT=4,IT14=9]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line | block1:4Om+3HK:F_{2^12}:seed=2026

=====================================================================================================================================================================
COMPUTE BLOCK 1 / PART 2: DIRECT IT10 3-SIMPLE-OMEGA + 6-SIMPLE-Y CONSTRUCTIONS (SPREAD g=0 & ACTIVE t_lam=1)
=====================================================================================================================================================================
SPREAD_3Om6Y(nSt=3):F_5          | F_{5^4}  | m= 8 r=48 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=6(26),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=0 rkM=2 dimGS=6 | block1:spread3Om6Y:F_5:nSt=3:seed=42
SPREAD_3Om6Y(nSt=4):F_5          | F_{5^4}  | m=10 r=59 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=6(32),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=1 rkM=2 dimGS=6 | block1:spread3Om6Y:F_5:nSt=4:seed=42
SPREAD_3Om6Y(nSt=3):F_7          | F_{7^4}  | m= 8 r=48 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=8(26),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=0 rkM=2 dimGS=6 | block1:spread3Om6Y:F_7:nSt=3:seed=42
SPREAD_3Om6Y(nSt=4):F_7          | F_{7^4}  | m=10 r=59 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=8(32),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=1 rkM=2 dimGS=6 | block1:spread3Om6Y:F_7:nSt=4:seed=42
SPREAD_3Om6Y(nSt=3):F_10007      | F_10007  | m= 8 r=48 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=8(26),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=0 rkM=2 dimGS=6 | block1:spread3Om6Y:F_10007:nSt=3:seed=42
SPREAD_3Om6Y(nSt=4):F_10007      | F_10007  | m=10 r=59 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=8(32),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=1 rkM=2 dimGS=6 | block1:spread3Om6Y:F_10007:nSt=4:seed=42
SPREAD_3Om6Y(nSt=3):F_1e9+7      | F_1000000007 | m= 8 r=48 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=8(26),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=0 rkM=2 dimGS=6 | block1:spread3Om6Y:F_1e9+7:nSt=3:seed=42
SPREAD_3Om6Y(nSt=4):F_1e9+7      | F_1000000007 | m=10 r=59 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=8(32),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=1 rkM=2 dimGS=6 | block1:spread3Om6Y:F_1e9+7:nSt=4:seed=42
SPREAD_3Om6Y(nSt=3):F_{2^12}     | F_{2^12} | m= 8 r=48 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(26),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=0 rkM=2 dimGS=6 | block1:spread3Om6Y:F_{2^12}:nSt=3:seed=42
SPREAD_3Om6Y(nSt=4):F_{2^12}     | F_{2^12} | m=10 r=59 | g=0 d=5(O=5,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(32),sp=4,AT=7,L_AT=7,IT14=6]     | - | t_all=1 rkM=2 dimGS=6 | block1:spread3Om6Y:F_{2^12}:nSt=4:seed=42
Active_3Om6Y_Comp:F_5            | F_{5^4}  | m= 8 r= 87 | s= 0 n= 1 v= 1 g= 42 d=20 e= 80 h*= 0 x=243 | dO=20 dY= 0 q= 1 u=29 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 142 s9p= 1670 | OK[9=1,9'=1,K=1,C=1] | block1:active3Om6Y:F_5:seed=42
Active_3Om6Y_Comp:F_7            | F_{7^4}  | m= 8 r= 87 | s= 0 n= 1 v= 1 g= 42 d=20 e= 80 h*= 0 x=243 | dO=20 dY= 0 q= 1 u=29 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 142 s9p= 1670 | OK[9=1,9'=1,K=1,C=1] | block1:active3Om6Y:F_7:seed=43
Active_3Om6Y_Comp:F_10007        | F_10007  | m= 8 r= 87 | s= 0 n= 1 v= 1 g= 42 d=20 e= 80 h*= 0 x=243 | dO=20 dY= 0 q= 1 u=29 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 142 s9p= 1670 | OK[9=1,9'=1,K=1,C=1] | block1:active3Om6Y:F_10007:seed=42
Active_3Om6Y_Comp:F_1e9+7        | F_1000000007 | m= 8 r= 87 | s= 0 n= 1 v= 1 g= 42 d=20 e= 80 h*= 0 x=243 | dO=20 dY= 0 q= 1 u=29 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 142 s9p= 1670 | OK[9=1,9'=1,K=1,C=1] | block1:active3Om6Y:F_1e9+7:seed=42
Active_3Om6Y_Comp:F_{2^12}       | F_{2^12} | m= 8 r= 87 | s= 0 n= 1 v= 1 g= 42 d=20 e= 80 h*= 0 x=243 | dO=20 dY= 0 q= 1 u=29 uS= 0 tL= 1 p= 0 | i= 0 h1= 0 L= 6 k2= 0 h2= 0 | s9= 142 s9p= 1670 | OK[9=1,9'=1,K=1,C=1] | block1:active3Om6Y:F_{2^12}:seed=42

Block 1 complete: total_checked=50, violations_of_(9)=0, elapsed=18.09s
```

### A.3 Rechenblock 2: `antigravity-ausnahmegerade-block2-char2.py`

```text
=====================================================================================================================================================================
COMPUTE BLOCK 2: CHAR-2 GUIDED CAMPAIGN (F_2 & F_4 -> F_{2^12}) FOR d=d_Om=1, g=d_Y=0, H_lam>=1 + LONG GRAD-0 LINE
=====================================================================================================================================================================

--- Char-2 Guided Campaign over F_2 (analyzed in F_{2^12}, seed=2401) ---
  HK(m=3)        : profile_hits=  0, exc_AT7=  0, max_AT=0, max_L_AT=0
  HK+St2(m=5)    : profile_hits= 55, exc_AT7=  0, max_AT=4, max_L_AT=0
  HK+HK(m=6)     : profile_hits=  0, exc_AT7=  0, max_AT=0, max_L_AT=0
  TOTAL F_2: screened=405, full_analyzed=303, profile(d=dO=1,g=dY=0,H>=1)=55, exc_AT7=0, G(H_lam)>0=0, t_lam>=1=0

--- Char-2 Guided Campaign over F_4 (analyzed in F_{2^12}, seed=2402) ---
  HK(m=3)        : profile_hits=  0, exc_AT7=  0, max_AT=0, max_L_AT=0
  HK+St2(m=5)    : profile_hits= 85, exc_AT7=  0, max_AT=5, max_L_AT=4
  HK+HK(m=6)     : profile_hits=  0, exc_AT7=  0, max_AT=0, max_L_AT=0
  [HIT comps=1] block2:F_4:4Om+HK(m=4):seed=2402:R=1:S=7 | F_{2^12} | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  [HIT comps=2] block2:F_4:4Om+HK(m=4):seed=2402:R=12:S=23 | F_{2^12} | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  4Om+HK(m=4)    : profile_hits= 77, exc_AT7= 77, max_AT=7, max_L_AT=4
  [HIT comps=2] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=1:S=7 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  [HIT comps=1] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=5:S=15 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=4(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  [HIT comps=1] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=11:S=71 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  [HIT comps=1] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=12:S=7 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  4Om+HK+Y(m=5)  : profile_hits= 14, exc_AT7= 14, max_AT=7, max_L_AT=4
  TOTAL F_4: screened=900, full_analyzed=849, profile(d=dO=1,g=dY=0,H>=1)=176, exc_AT7=91, G(H_lam)>0=0, t_lam>=1=0

=====================================================================================================================================================================
CATALOG OF ALL DISTINCT (d=d_Om=1, g=d_Y=0, dim H_lam >= 1) PROFILES FOUND IN BLOCK 2
=====================================================================================================================================================================
  cnt= 76 [comps=1] block2:F_4:4Om+HK(m=4):seed=2402:R=1:S=7 | F_{2^12} | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt=  1 [comps=2] block2:F_4:4Om+HK(m=4):seed=2402:R=12:S=23 | F_{2^12} | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt=  1 [comps=2] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=1:S=7 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt=  6 [comps=1] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=5:S=15 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=4(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt=  2 [comps=1] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=11:S=71 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt=  5 [comps=1] block2:F_4:4Om+HK+Y(m=5):seed=2402:R=12:S=7 | F_{2^12} | m= 5 r=27 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=5(10),sp=4,AT=7,L_AT=4,IT14=3]     | supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt=  8 [comps=1] block2:F_4:HK+St2(m=5):seed=2402:R=1:S=39 | F_{2^12} | m= 5 r=26 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=2,|B|=2,tau=1) | exc[Om=2(2),Y=3(10),sp=4,AT=5,L_AT=4,IT14=2]     | b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=5<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt=  6 [comps=1] block2:F_4:HK+St2(m=5):seed=2402:R=1:S=47 | F_{2^12} | m= 5 r=26 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=Grad0(bB=2,|B|=3,tau=1) | exc[Om=2(3),Y=3(10),sp=4,AT=5,L_AT=4,IT14=5]     | b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=5<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13);G(H_lam)=0_on_line
  cnt= 53 [comps=1] block2:F_4:HK+St2(m=5):seed=2402:R=0:S=7 | F_{2^12} | m= 5 r=26 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=none                   | maxV0[Om=2(2),Y=3(11),sp=4,AT=5,L_AT=0]          | no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt= 55 [comps=1] block2:F_2:HK+St2(m=5):seed=2401:R=0:S=15 | F_{2^12} | m= 5 r=26 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=none                   | maxV0[Om=1(2),Y=3(11),sp=4,AT=4,L_AT=0]          | no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt= 18 [comps=1] block2:F_4:HK+St2(m=5):seed=2402:R=1:S=55 | F_{2^12} | m= 5 r=26 | g=0 d=1(O=1,Y=0) H=1 tL=0 | NF=none                   | maxV0[Om=1(2),Y=3(11),sp=4,AT=4,L_AT=0]          | no_delta_B=1_block(M_Om_stabilizer_invariant)

Block 2 complete: distinct_profiles=11, elapsed=126.70s
```

### A.4 Rechenblock 3: `antigravity-ausnahmegerade-block3-suche.py`

```text
=====================================================================================================================================================================
COMPUTE BLOCK 3: ODD-CHARACTERISTIC GUIDED FLIP + PLUS-STEP + Y-MIGRATION CAMPAIGN OVER F_5 AND F_7
=====================================================================================================================================================================

--- Odd-Char Guided Campaign over F_5 (analyzed in F_{5^4}, seed=3501) ---
  Str1+sb1(m3,r17)  : prof= 19, exc_AT7=  0, max_bB=2, max_exc_AT=6, max_L_AT=4, odd_H_hits=0
  Str1+sb2(m4,r23)  : prof=  7, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  4Om+2Y(m3,r18)    : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  [NEW comps=1] block3:F_5:4Om+St(m3,r17):seed=3501:R=0:S=7 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+St(m3,r17)    : prof= 33, exc_AT7= 33, max_bB=4, max_exc_AT=7, max_L_AT=4, odd_H_hits=0
  [NEW comps=1] block3:F_5:4Om+HK(m4,r21):seed=3501:R=1:S=15 | F_{5^4}  | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+HK(m4,r21)    : prof= 44, exc_AT7= 44, max_bB=4, max_exc_AT=7, max_L_AT=4, odd_H_hits=0
  HK(m3,r15)        : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  HK+St2(m5,r26)    : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  HK+HK(m6,r30)     : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  TOTAL F_5: screened=1296, prefiltered=708, analyzed=708, profile(d=dO=1,g=dY=0)=103, exc_AT7=77, 3Om+>=5Y=0, bB>=5=0, L_AT>=5=0, odd_H>=1=0, t_lam>=1=0

--- Odd-Char Guided Campaign over F_7 (analyzed in F_{7^4}, seed=3701) ---
  Str1+sb1(m3,r17)  : prof= 19, exc_AT7=  0, max_bB=2, max_exc_AT=6, max_L_AT=4, odd_H_hits=0
  Str1+sb2(m4,r23)  : prof=  1, exc_AT7=  0, max_bB=2, max_exc_AT=6, max_L_AT=4, odd_H_hits=0
  4Om+2Y(m3,r18)    : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  [NEW comps=1] block3:F_7:4Om+St(m3,r17):seed=3701:R=0:S=7 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+St(m3,r17)    : prof= 43, exc_AT7= 43, max_bB=4, max_exc_AT=7, max_L_AT=4, odd_H_hits=0
  [NEW comps=1] block3:F_7:4Om+HK(m4,r21):seed=3701:R=0:S=7 | F_{7^4}  | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+HK(m4,r21)    : prof=141, exc_AT7=141, max_bB=4, max_exc_AT=7, max_L_AT=4, odd_H_hits=0
  HK(m3,r15)        : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  HK+St2(m5,r26)    : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  HK+HK(m6,r30)     : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, odd_H_hits=0
  TOTAL F_7: screened=1296, prefiltered=664, analyzed=664, profile(d=dO=1,g=dY=0)=204, exc_AT7=184, 3Om+>=5Y=0, bB>=5=0, L_AT>=5=0, odd_H>=1=0, t_lam>=1=0

=====================================================================================================================================================================
CATALOG OF ALL DISTINCT (d=d_Om=1, g=d_Y=0) PROFILES FOUND IN BLOCK 3 (F_5 & F_7)
=====================================================================================================================================================================
  cnt= 33 [comps=1] block3:F_5:4Om+St(m3,r17):seed=3501:R=0:S=7 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt= 43 [comps=1] block3:F_7:4Om+St(m3,r17):seed=3701:R=0:S=7 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt= 44 [comps=1] block3:F_5:4Om+HK(m4,r21):seed=3501:R=1:S=15 | F_{5^4}  | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=141 [comps=1] block3:F_7:4Om+HK(m4,r21):seed=3701:R=0:S=7 | F_{7^4}  | m= 4 r=21 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=  1 [comps=1] block3:F_5:Str1+sb1(m3,r17):seed=3501:R=3:S=39 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=3(3),Y=4(8),sp=4,AT=7,L_AT=0]           | H_lam=0;no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt=  8 [comps=1] block3:F_5:Str1+sb1(m3,r17):seed=3501:R=1:S=15 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=2,|B|=2,tau=1) | exc[Om=2(2),Y=4(8),sp=4,AT=6,L_AT=4,IT14=2]      | H_lam=0;b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=6<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=  1 [comps=1] block3:F_7:Str1+sb1(m3,r17):seed=3701:R=14:S=64 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=2,|B|=2,tau=1) | exc[Om=2(2),Y=4(8),sp=4,AT=6,L_AT=4,IT14=2]      | H_lam=0;b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=6<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=  1 [comps=2] block3:F_7:Str1+sb2(m4,r23):seed=3701:R=3:S=7 | F_{7^4}  | m= 4 r=23 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=2,|B|=2,tau=1) | exc[Om=2(2),Y=4(12),sp=4,AT=6,L_AT=4,IT14=2]     | H_lam=0;b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=6<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=  1 [comps=1] block3:F_5:Str1+sb1(m3,r17):seed=3501:R=12:S=7 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=2(2),Y=4(9),sp=4,AT=6,L_AT=0]           | H_lam=0;no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt=  2 [comps=1] block3:F_7:Str1+sb1(m3,r17):seed=3701:R=10:S=31 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=2(2),Y=4(9),sp=4,AT=6,L_AT=0]           | H_lam=0;no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt=  2 [comps=1] block3:F_5:Str1+sb2(m4,r23):seed=3501:R=8:S=7 | F_{5^4}  | m= 4 r=23 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=2(2),Y=4(13),sp=4,AT=6,L_AT=0]          | H_lam=0;no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt=  1 [comps=2] block3:F_5:Str1+sb1(m3,r17):seed=3501:R=8:S=7 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=3(3),Y=3(8),sp=4,AT=6,L_AT=0]           | H_lam=0;no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt=  9 [comps=1] block3:F_7:Str1+sb1(m3,r17):seed=3701:R=8:S=23 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=3(3),Y=3(8),sp=4,AT=6,L_AT=0]           | H_lam=0;no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt=  5 [comps=1] block3:F_5:Str1+sb2(m4,r23):seed=3501:R=13:S=63 | F_{5^4}  | m= 4 r=23 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=none                   | maxV0[Om=3(3),Y=3(12),sp=4,AT=6,L_AT=0]          | H_lam=0;no_delta_B=1_block(M_Om_stabilizer_invariant)
  cnt=  8 [comps=1] block3:F_5:Str1+sb1(m3,r17):seed=3501:R=13:S=15 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=2,|B|=2,tau=1) | exc[Om=2(2),Y=3(8),sp=4,AT=5,L_AT=4,IT14=2]      | H_lam=0;b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=5<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=  7 [comps=1] block3:F_7:Str1+sb1(m3,r17):seed=3701:R=17:S=7 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=2,|B|=2,tau=1) | exc[Om=2(2),Y=3(8),sp=4,AT=5,L_AT=4,IT14=2]      | H_lam=0;b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=5<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)

Block 3 complete: distinct_profiles=16, elapsed=118.58s
```

### A.5 Rechenblock 4: `antigravity-ausnahmegerade-block4-v0intern.py`

```text
=====================================================================================================================================================================
COMPUTE BLOCK 4 / PART A: PURE V_0-INTERNAL <2,2,m> FLIP/PLUS-STEP CAMPAIGN (F_5, F_7, F_4 -> F_{2^12})
=====================================================================================================================================================================

--- Part A: Pure V_0-Internal <2, 2, m> Campaign over F_5 (analyzed in F_{5^4}, seed=4501) ---
  St2+plus(m2,r0=8)   : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  Naive2(m2,r0=8)     : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  [NEW AT=7]   block4A:F_5:4Om+St(m3,r0=11):seed=4501:R=2:S=5 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+St(m3,r0=11)    : prof= 87, exc_AT7= 86, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  4Om+St_3Y(m3,r0=11) : prof=150, exc_AT7=150, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  Naive3(m3,r0=12)    : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  2St+plus(m4,r0=15)  : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  [NEW AT=7]   block4A:F_5:4Om+2St(m5,r0=18):seed=4501:R=0:S=5 | F_{5^4}  | m= 5 r=28 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=3(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+2St(m5,r0=18)   : prof= 89, exc_AT7= 89, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  TOTAL F_5: screened=1890, analyzed=1083, prof(d=dO=1,g=dY=0)=326, exc_AT7=325, 3Om+>=5Y=0, bB>=5=0, L_AT>=5=0, t_lam>=1=0

--- Part A: Pure V_0-Internal <2, 2, m> Campaign over F_7 (analyzed in F_{7^4}, seed=4701) ---
  St2+plus(m2,r0=8)   : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  Naive2(m2,r0=8)     : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  [NEW AT=7]   block4A:F_7:4Om+St(m3,r0=11):seed=4701:R=0:S=5 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+St(m3,r0=11)    : prof=102, exc_AT7=102, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  4Om+St_3Y(m3,r0=11) : prof=154, exc_AT7=154, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  Naive3(m3,r0=12)    : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  2St+plus(m4,r0=15)  : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  [NEW AT=7]   block4A:F_7:4Om+2St(m5,r0=18):seed=4701:R=0:S=5 | F_{7^4}  | m= 5 r=28 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=3(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+2St(m5,r0=18)   : prof= 63, exc_AT7= 63, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  TOTAL F_7: screened=1890, analyzed=1114, prof(d=dO=1,g=dY=0)=319, exc_AT7=319, 3Om+>=5Y=0, bB>=5=0, L_AT>=5=0, t_lam>=1=0

--- Part A: Pure V_0-Internal <2, 2, m> Campaign over F_4 (analyzed in F_{2^12}, seed=4401) ---
  St2+plus(m2,r0=8)   : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  Naive2(m2,r0=8)     : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  [NEW AT=7]   block4A:F_4:4Om+St(m3,r0=11):seed=4401:R=0:S=5 | F_{2^12} | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+St(m3,r0=11)    : prof= 93, exc_AT7= 93, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  4Om+St_3Y(m3,r0=11) : prof=160, exc_AT7=160, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  Naive3(m3,r0=12)    : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  2St+plus(m4,r0=15)  : prof=  0, exc_AT7=  0, max_bB=0, max_exc_AT=0, max_L_AT=0, 3Om+>=5Y=0
  [NEW AT=7]   block4A:F_4:4Om+2St(m5,r0=18):seed=4401:R=0:S=5 | F_{2^12} | m= 5 r=28 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=3(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  4Om+2St(m5,r0=18)   : prof=125, exc_AT7=125, max_bB=4, max_exc_AT=7, max_L_AT=4, 3Om+>=5Y=0
  TOTAL F_4: screened=1890, analyzed=1023, prof(d=dO=1,g=dY=0)=378, exc_AT7=378, 3Om+>=5Y=0, bB>=5=0, L_AT>=5=0, t_lam>=1=0

=====================================================================================================================================================================
COMPUTE BLOCK 4 / PART B: EXACT IT14 BOUNDARY (s_Y = 4 vs 5 vs 6) AND SPREAD_3Om5Y ACROSS 5 FIELDS
=====================================================================================================================================================================
  IT10 core nullspace dim(F_5): s_Y=4 -> 0 (overdetermined), s_Y=5 -> 2, s_Y=6 -> 4
  SPREAD_3Om5Y(nSt=2):F_5          | F_{5^4}  | m= 6 r=36 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=6(19),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_5:nSt=2:seed=42
  SPREAD_3Om5Y(nSt=3):F_5          | F_{5^4}  | m= 8 r=47 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=6(25),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_5:nSt=3:seed=42
  IT10 core nullspace dim(F_7): s_Y=4 -> 0 (overdetermined), s_Y=5 -> 2, s_Y=6 -> 4
  SPREAD_3Om5Y(nSt=2):F_7          | F_{7^4}  | m= 6 r=36 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(19),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_7:nSt=2:seed=42
  SPREAD_3Om5Y(nSt=3):F_7          | F_{7^4}  | m= 8 r=47 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(25),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_7:nSt=3:seed=42
  IT10 core nullspace dim(F_10007): s_Y=4 -> 0 (overdetermined), s_Y=5 -> 2, s_Y=6 -> 4
  SPREAD_3Om5Y(nSt=2):F_10007      | F_10007  | m= 6 r=36 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(19),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_10007:nSt=2:seed=42
  SPREAD_3Om5Y(nSt=3):F_10007      | F_10007  | m= 8 r=47 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(25),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_10007:nSt=3:seed=42
  IT10 core nullspace dim(F_1e9+7): s_Y=4 -> 0 (overdetermined), s_Y=5 -> 2, s_Y=6 -> 4
  SPREAD_3Om5Y(nSt=2):F_1e9+7      | F_1000000007 | m= 6 r=36 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(19),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_1e9+7:nSt=2:seed=42
  SPREAD_3Om5Y(nSt=3):F_1e9+7      | F_1000000007 | m= 8 r=47 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=7(25),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_1e9+7:nSt=3:seed=42
  IT10 core nullspace dim(F_{2^12}): s_Y=4 -> 0 (overdetermined), s_Y=5 -> 2, s_Y=6 -> 4
  SPREAD_3Om5Y(nSt=2):F_{2^12}     | F_{2^12} | m= 6 r=36 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=6(19),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_{2^12}:nSt=2:seed=42
  SPREAD_3Om5Y(nSt=3):F_{2^12}     | F_{2^12} | m= 8 r=47 | g=1 d=3(O=3,Y=0) H=0 tL=0 | NF=Grad0(bB=3,|B|=3,tau=1) | exc[Om=3(3),Y=6(25),sp=4,AT=7,L_AT=7,IT14=5]     | - | t_all=0 rkM=2 dimGS=4 | block4B:spread3Om5Y:F_{2^12}:nSt=3:seed=42

=====================================================================================================================================================================
CATALOG OF ALL DISTINCT (d=d_Om=1, g=d_Y=0) PROFILES FOUND IN BLOCK 4 / PART A (V_0-INTERNAL)
=====================================================================================================================================================================
  cnt=253 block4A:F_4:4Om+St(m3,r0=11):seed=4401:R=0:S=5 | F_{2^12} | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=125 block4A:F_4:4Om+2St(m5,r0=18):seed=4401:R=0:S=5 | F_{2^12} | m= 5 r=28 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=3(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=236 block4A:F_5:4Om+St(m3,r0=11):seed=4501:R=2:S=5 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt= 89 block4A:F_5:4Om+2St(m5,r0=18):seed=4501:R=0:S=5 | F_{5^4}  | m= 5 r=28 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=3(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=256 block4A:F_7:4Om+St(m3,r0=11):seed=4701:R=0:S=5 | F_{7^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=5,tau=1) | exc[Om=4(5),Y=3(6),sp=4,AT=7,L_AT=4,IT14=3]      | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt= 63 block4A:F_7:4Om+2St(m5,r0=18):seed=4701:R=0:S=5 | F_{7^4}  | m= 5 r=28 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=4,|B|=4,tau=1) | exc[Om=4(4),Y=3(12),sp=4,AT=7,L_AT=4,IT14=0]     | H_lam=0;supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)
  cnt=  1 block4A:F_5:4Om+St(m3,r0=11):seed=4501:R=12:S=71 | F_{5^4}  | m= 3 r=17 | g=0 d=1(O=1,Y=0) H=0 tL=0 | NF=Grad0(bB=2,|B|=2,tau=1) | exc[Om=2(2),Y=4(8),sp=4,AT=6,L_AT=4,IT14=2]      | H_lam=0;b_B=2<3(FP3/FP4);b0_affine_on_B(FP4);rank_AT=6<7(AT7);supp_L_rank_AT=4<7(AT7);rank(M3,Mxc)=1<2(AT3.1);dim_G(S)=2<5(IT13)

Block 4 complete: distinct_profiles=7, standouts=0, elapsed=198.10s
```
