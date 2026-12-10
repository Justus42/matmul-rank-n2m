Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Dossier zum gemeinsamen Interpolationskern

## 1. Kernproblem in Standardmathematik (eigenständiger Rechercheprompt)

**übernommen (Quelle)** — Sei F ein beliebiger Körper der Charakteristik 2. In der projektiven Ebene über F seien zehn verschiedene Geraden durch ihre Normalen n_L ∈ (F³)* gegeben. Die Normalen sind *kubisch unisolvent*: Die Auswertung homogener ternärer Kubiken an ihnen hat Rang zehn (keine von null verschiedene Kubik verschwindet an allen zehn). Schreibe n^[2] für das koordinatenweise Frobeniusquadrat und P²=P⊗P. Im 18-dimensionalen Tensorraum Γ²(F³)⊗(F³)* (Γ² bezeichnet symmetrische Tensoren, nicht den symmetrischen Quotienten) sei V der 17-dimensionale Kern der Spurfunktion, die auf P²⊗g den Wert g(P^[2]) hat. Gegeben sei eine direkte Zerlegung

\[
 V=\bigoplus_P X_P,\qquad X_P=P^2\otimes G_P,\quad
 P_0=1,\quad 0<\dim G_P\le2,\quad G_P\subseteq(P^{[2]})^\perp.
\]

Die P sind verschiedene affine Blockpunkte. Für jede Linearform n multipliziert A_n auf X_P mit n(P). Die Kontraktion π₀ im ersten Tensorfaktor mit der nullten Koordinate hat Rang neun; V∞=ker π₀ hat Dimension acht. Ein Punkt P ist auf L tatsächlich markiert, wenn n_L(P)=0 und n_L^[2]∈G_P.

**übernommen (Quelle)** — Konkretes Testproblem: Sechs Geraden L haben je drei verschiedene tatsächliche Markierungen P_{Li}; vier weitere Geraden H meiden sämtliche Blockpunkte und schneiden die sechs L in je sechs verschiedenen projektiven Punkten (Fernschnitte erlaubt). Setze δ_L=(0,n_{L,2},n_{L,1}), w_L=δ_L²⊗n_L^[2], W=span(w_L), dim W=6. Für n=n_H definiere

\[
 G_L(n)=\prod_{i=1}^{3}n(P_{Li}),\quad Q_L(n)=n\times n_L,\quad
 D_L(n)=\prod_{M\ne L}\det(n,n_L,n_M).
\]

Alle Nenner sind ungleich null. Quadrikinterpolation liefert den exakten Transfer A_n⁻¹w_L=Q_L(n)²⊗n_L^[2]/G_L(n). Die gemeinsame Quartik-Kernbedingung lautet

\[
 c_L D_L(n_H)=t_H G_L(n_H)\quad\text{für alle }L,H,
 \qquad c_L,t_H\ne0,\quad c_1=1.
\]

Hier sind die c_L für alle vier H fest; t_H ist je H ein Skalar. Die G_L sind binäre Kubiken auf dem Normalenraum modulo Fn_L; vier verschiedene Projektionsbilder der H bestimmen ihre Interpolation bis auf Normierung. Bei wiederholten Bildern sind Verträglichkeit und freie Koeffizienten zu berücksichtigen. Die Kubiken müssen in drei verschiedene affine Markierungsfaktoren zerfallen. Mindestens ein Punkt trägt drei oder mehr Markierungen (18 Inzidenzen bei 17 Blockdimensionen).

**übernommen (Quelle)** — Setze U_n=Γ²(ker n)⊗Fn^[2], E_n=A_nU_n und J=FΣ_L c_Lw_L. Dann ist E_n ein Dreierraum in V∞, E_n∩W=J, E_n+W=V∞. Wähle ein festes Komplement Z von W in V∞. In V∞/J=(W/J)⊕Z ist E_n/J der Graph einer eindeutig bestimmten linearen Abbildung F_n: Z→W/J (Matrixgröße 5×2). Sie wird durch die vorgegebenen Blockmultiplikatoren und die Quadrikbasis von ker n bestimmt.

**offen** — Zu zeigen ist, dass unter diesen Hypothesen die vier Werte F_{n_H} nicht alle gleich sein können (oder eine präzise geometrische Ausnahmefamilie sämtliche Gleichheitsfälle enthält). Gemeinsames J allein genügt nicht. Auf einer Karte, auf der die markierten Tensoren V erzeugen, bestimmen die Markierungen die gesamte Blockmultiplikation; sonst gehören zusätzliche Blockrichtungen zu den Daten.

**übernommen (Quelle)** — Dieser Vier-Graphen-Test ist ein spezielles Beispiel. Der breitere gemeinsame Rahmen hat zehn Geraden mit unabhängigen Rahmenvektoren a_L,b_L∈ker n_L, a_{L,0}=1, und Skalaren λ_L≠0. Die zehn Paare (q_L,p_L)=λ_L(a_L,b_L)⊗n_L^[2] haben Rang sieben. Ihre drei linearen Relationen müssen auf denselben Blockdaten kompatibel sein: Mit z_L=λ_La_L²⊗n_L^[2], A_i=A_{P_i}, v_L=(A_i+a_{L,i}I)z_L/(b_{L,i}+a_{L,i}b_{L,0}) für einen zulässigen Index i=1 oder 2 (nichtnulliger Nenner), und ẑ_L=z_L+b_{L,0}v_L müssen beide Summen Σ r_Lv_L und Σ r_Lẑ_L für jede betreffende Paarrelation r in derselben Geraden Fk liegen. Der gemeinsame Kern der drei Kontraktionen π₀,π₀T,π₀N ist Fk; T,N sind blocktreue Endomorphismen, und k,Tk,Nk sind im betrachteten Rest unabhängig. Die defekten Geraden (nichtverschwindendes A_{n_L}z_L) haben gemeinsame gewichtete quadratische Pfade mit diesen drei Koeffizienten. Eine Restgruppe (A) betrifft die Unverträglichkeit der simultanen Pfade und Relationslifts, eine zweite (B) die gemeinsamen Moment- und Blattwerte bei eindimensionalen äußeren Blöcken, eine dritte (C) zweidimensionale äußere Blöcke oder fehlende lokalisierte Annihilatorrichtungen. Die sechs/drei/vier-Inzidenzzahlen, Leerheit, Quartikgleichungen und 5×2-Graphen sind spezifisch für das konkrete Testproblem, nicht Hypothesen aller drei Gruppen. Gesucht werden bekannte mathematische Strukturen oder Resultate zur gemeinsamen gewichteten Interpolation und Relationsverträglichkeit; eine Äquivalenz aller Restgruppen wird nicht vorausgesetzt.

## 2. Versuchte Zugänge und Reichweitengrenzen

**übernommen (Quelle)** — Alle Befunde sind aus den unten genannten Berichten übernommen, nicht erneut geprüft. A, B, C bezeichnen die Restgruppen aus `chatgpt-a9-restliste-kern.md` §1. (r,h,e) zählt nichtdefekte reguläre, defekte reguläre und Ausnahmegeraden; b ist die Zahl äußerer Blöcke des jeweiligen Resttyps. Die genaue lokale Bedeutung der Untertyp-Tupel wird in der zugelassenen Restliste nicht vollständig definiert; sie dienen hier nur als Bezeichner.

| Ansatz | Quelle | Was er liefert | Warum er nicht schließt |
|---|---|---|---|
| Fable: Rahmen-Hyperebene / Frobenius-Hopf | `fable-a9-interpolation.md` §§2–3, F5–F6 | Keine Paarrelation auf konkurrenten Geraden; Rang der zehn 2×3-Rahmen ≤5. Gemeinsame Linearformen g₁,g₂ mit g₁(a_L)+g₂(b_L)=0; ein globaler Tensor Υ bindet g₁(P)T_P+g₂(P)N_P=Υ_P auf G_P. | Entartetes Υ (insbesondere skalares Υ_P) und Rahmenrang ≤4 nicht ausgeschlossen. Kein Widerspruch mit großen Spektralklassen. |
| Fable: gemeinsame Klassenabrechnung | `fable-a9-einheitlicher-hebel.md` §§1–3, FL/GA/GB/DET | Nichtdefekte reguläre Geraden: Fehlerkubik modulo K₂(x)=(x²I+xT+N)k ist ein fester Fernvektor mal Kubik mit den drei Markierungswurzeln. Klassenweise Untergrenzen, Gradbilanz 23=23. | Gesamtbilanz unterscheidet im Wesentlichen nur die Klassenzahl; bei großen Korängen zu schwach, auf defekten Geraden ohne Lokalisierung leer. Fano-Vorbehalt bei q_β≥6; DET benötigt sieben geeignete reguläre Geraden. Viererbüschel an skalarem Zweierblock erfüllt lokale (δ,m)=(2,6)-Zählbedingungen (8=6+2), aber nicht als vollständiger Rahmen realisiert. |
| Fable: gemeinsame Polynomrelationen | `fable-a9-einheitlicher-hebel.md` §4; `fable-a9-interpolation.md` §5 | Für dieselben drei Relationstupel gilt Σ r_L Ψ_L(x)=(d₁x+d₀)K₂(x) identisch in x. Rein regulärer Träger ≤6 erzwingt laut Quelle eine gemeinsame Markierungswurzel. | Ein solcher Träger ist nicht gesichert; defekte/außergewöhnliche Außenanteile nicht durch FL beschrieben. Bloße Auswertung an einzelnen Eigenwerten verliert die gemeinsame Kopplung. |
| Spektralbudget | `fable-a9-interpolation.md` §4; `chatgpt-a9-uomega-budget.md` §2; `chatgpt-a9-restliste-kern.md` §1 | Fable: Σδ_β≥11; generisch verschiedene Eigenwerte unmöglich. Budgetbericht: exakte Summe, m_β≥3δ_β und Gesamtschlupf 1 im Spezialzweig; u_Ω≤6 bedingt ausgeräumt. | Keine Unverträglichkeit im verbleibenden Rang-sieben-Zweig. Laut Restlistenbericht wird das volle Budget in den dort gelesenen offenen Absätzen A–C noch nicht als Ausschlusshebel eingesetzt. |
| Gruppe A: nichtverschwindender gemeinsamer Lift | `chatgpt-a9-restliste-kern.md` §2 | Kandidat: auf dem Relationsraum ohne Ausnahmegeraden-Koordinaten ist r↦(Σr_Lẑ_L,Σr_Lv_L) mod Fk nicht die Nullabbildung. Hinreichendes Ziel für beide VN-Zeilen, e=0,r≤5 und RS7 im angegebenen Bereich. | Gültigkeit für reduzierte Daten offen; keine Injektivität gefordert, keine Einheitsrelation voraussetzbar. Nicht auf alle B/C-Fälle übertragen. |
| VN6: VQ1/VQ2/VQ3 | `chatgpt-a9-vn6.md` §§1–2 | Exakte Transfers, gemeinsame Quartikkern-Gerade, geometrischer Vorfilter, danach Pfad-, Operator- und Relationsfortsetzung. | J hat vollen Sechserträger und nur Dimension eins; liefert keine Projektivität aus zwei unabhängigen Kernrichtungen. Kein Doppelschnitt erzwungen. |
| Astra: Kernsatz A auf VQ3 | `codex-astra-a9-kernsatz-vq3.md`, symbolische Elimination und Endkörpersuche | Instanztests und nichtidentisch verschwindender 4×4-Minor der Pfadvereinigung (Zeilen 9–12, nullbasiert). Auf einer einparametrigen Familie lokalisiertes Ideal (1). | Nur eine offene Teilmenge einer Karte ausgeschlossen; mehrparametriger Nullort, andere Pivots, Projektionskoinzidenzen und Blocklagen offen. Kein Kandidat gelangte zum nachgeschalteten Operator-/Spektraltest. |
| Pfadräume: P3′, P5 | `chatgpt-a9-vn6-pfadraeume.md` §§1.2–2 | Exakter Paarvergleich in zehn skalaren Gleichungen, vier Räume: 30 Gleichungen. dim ΣE_i=3+rk[F₂−F₁ \| F₃−F₁ \| F₄−F₁]; dim(E_i∩E_j)=3−rk(F_i−F_j). | Keine geometrische Sonderlage oder Leerheit des Nullortes hergeleitet. Raumgleichheit wäre nur notwendiger Teil der geordneten Pfad-/Relationsfortsetzung. |
| A: gemeinsame Markierungen, Doppelpunktlagen und wenige reguläre Geraden | `chatgpt-a9-restliste-kern.md` §1; `chatgpt-a9-wegdatei-rho3-v2.md` §2 | Bedingte lokale Sperren; in VN6 drei Relationsbasisvektoren mit höchstens zwei aktiven H. | Fremdpfadanteile und Kompensation mehrerer H fehlen; für e=0,r≤5 kein allgemeiner Ersatz der Ausnahmegeraden-Auswertung; RS7 ohne Einheitsrelation. |
| B: Rang-eins-Zentrum / Fano-Blatt | dieselben Restlisten | (5,4,1), b=1: (1;0,3,2) bedingt eingeengt; (1;0,4,1) mit fünf Fano-Normalen offen. | Gemeinsame Momentgleichungen mit denselben Blattwerten und Blockzähler fehlen. Primaler Fano-Blattpunkt auch im Träger von k nicht ausgeschlossen; Nicht-Fano-Nennerkürzung dort unzulässig. |
| C: Rang-zwei-Block / fehlende Richtung | dieselben Restlisten | (5,4,1), b=2: (2;0,5,0), (2;1,3,1), (2;1,4,0) verblieben; e=1,r≤4: insbesondere b=0 und Rang-zwei-Zweierblöcke. | Zweiter Block auf dualer Fano-Geraden, bei 3+2 kein zweiter Fano-Filter, bei letzter Klasse 4+2 offen; Außen-/H-Auswertung ohne lokalisierte Annihilatorrichtung fehlt. b=1 nicht allgemein ausgeschlossen. |

**offen** — Über die eigenständige reduzible Kubik ist der genaue fehlende Satz in der Restliste unklar. Die ρ≤2-Kette (FP9/MR) ist dort konditional, mit fehlender vollständiger Ausschrift; sie gehört nicht zum neuen Mehrdefekt-Kern. Die Gruppen überlappen; insbesondere RS7 und MH4 sind keine zusätzlichen Tripel. Keine der Tabellenzeilen begründet eine Äquivalenz aller Gruppen.

## 3. Invarianten, Budgets und Zahlen

**übernommen (Quelle)** — Gemeinsamer Rahmen (`chatgpt-a9-lean-bruecke.md` §1; Budget §2; Restliste §§1–2; Fable-Berichte):

- 44 Stellen insgesamt: 34 Y-Stellen, zehn Ω-Rahmen. V: 17, V∞: 8, Zielraum π₀: 9. Ein Block X_P hat Dimension d_P=1 oder 2 und 2d_P Y-Stellen im vollständigen Rahmen (Begleiteigenbasis). Kubische Unisolvenz: zehn unabhängige Kubikbedingungen, höchstens vier konkurrente Geraden. Frobeniusquadrat nicht mit gewöhnlichem symmetrischem Produkt verwechseln.
- B=(π₀,π₀T,π₀N), u_Ω=Rang der zehn Paarzeilen. Allgemein im Budgetrahmen u_Ω+dim ker B=8. Der gesonderte Markierungsausschluss von ker B=0 liefert konditional u_Ω≤7; Budget liefert u_Ω≥7. Im Spezialzweig: u_Ω=7, rk B=16, ker B=Fk, dim Paarrelationsraum=3. Im betrachteten Rest zusätzlich ρ=dim span(k,Tk,Nk)=3; diese Größe ist nicht generell mit der Relationsdimension identisch. K=supp k bezeichnet den Blockträger, nicht die 17×3-Pfadmatrix.
- M(x)=x²I+xT+N; vollständige diagonalisierbare Begleitmatrix auf V⊕V mit 34 Eigenvektoren, nicht 34 notwendig verschiedenen Eigenwerten. m_β=dim ker M(β) zählt Y-Stellen, δ_β=9−rk(π₀M(β)). Es gelten

\[
 \sum m_\beta=34,\qquad\sum\delta_\beta=18-u_\Omega=11,
 \quad m_\beta\ge3\delta_\beta,\quad
 \sum(m_\beta-3\delta_\beta)=3u_\Omega-20=1.
\]

- Nichtnegative ganzzahlige Einzelschlupfe ε_β=m_β−3δ_β. q_β=dim(im M(β)∩V∞)=8−2δ_β−ε_β; Σ(8−q_β)=23, der Grad der Determinante im Fable-Bericht. Dort 52 Spektralprofile; keine erneute Aufzählung. Fables schwächere Spektralschranke: höchstens 22 verschiedene β, beitragende Klassen nicht kollinear. Jeweils nur unter den Quellenhypothesen.
- VN6: (6,4,0), 18 Markierungen, mindestens ein Dreifachpunkt; dim W=6, dim J=1, dim E_n=3, dim(W+E_n)=8; k∉W. Vier leere H mit sechs verschiedenen Schnitten je H. 24 VQ2-Gleichungen; P3′ 10 je Paar bzw. 30 gegen einen Referenzraum, nicht notwendig algebraisch unabhängig. Paarraum injiziert in die sechs Λ-Koordinaten, Projektion auf die vier H-Koordinaten ist eine Hyperbene. Drei Basisrelationen mit höchstens zwei aktiven H sind keine vier Einheitsrelationen.
- Astra, VQ3-Kartenzählung: m verschiedene Blockpunkte, s Markierungsinzidenzen an Einerblöcken; 46+4m Unbekannte, 339+s skalare Gleichungen einschließlich Lokalisierung. Beispiel 110 Unbekannte, 354 Gleichungen. Keine Aussage über unabhängige Gleichungen oder Dimension des Lösungsorts.

**übernommen (Quelle)** — Astras Programmbefunde (nicht reproduziert):

| Körper / Test | Berichteter Befund |
|---|---|
| GF(2), GF(4) | Keine zulässige Viererauswahl schon wegen der Schnittzahl. |
| GF(8) | 612 normierte Sechserkonfigurationen, 536 988 Viererauswahlen außerhalb der Sekanten, 450 744 mit Kubikrang zehn, 0 gemeinsame VQ2-Werte. Vollständiger Instanztest mit möglichen Mehrfachzählungen. |
| GF(16) | Stichprobe 1 000 000 (genau ein kollineares duales Λ-Tripel, vier verschiedene Projektionsbilder je L); 931 142 mit Kubikrang zehn; 126 VQ2-Kandidaten, jeweils ein gemeinsamer Wert; markierte Richtungen stets Rang 17. Vereinigung der vier Pfadräume: 8× Rang 6, 105× Rang 7, 13× Rang 8, nie Rang 3. |
| F₂(t) | Nichtnulliger Minor; auf der konkreten Familie Restideal-Erzeuger t⁵+t⁴+1, durch notwendige Determinanten lokalisiert zu (1). Keine globale Idealaussage. |

**offen** — Weder diese Instanzbefunde noch die 46 Beispiele zum Paarschnitt aus Wegdatei §2 sind allgemeine Aussagen. Wegdatei zählt 13 von 20 Tripeln im dort betrachteten Rest nach r=7 als nicht vollständig ausgeschlossen; kein Schluss auf A₉ insgesamt. Gemeinsame Markierungsmenge ≠ ker B (beide andernorts D genannt); in VN6 bedeutet D=∅ die erstere. Keine neuen Beweisansätze oder Prüfungen in diesem Dossier.

---

**übernommen (Quelle)** — Lesestand: `Justus42/matmul-rank-n2m`, `main`, Commit [`3488bd5157dfa960d5947bb27e662f573c1dccce`](https://github.com/Justus42/matmul-rank-n2m/commit/3488bd5157dfa960d5947bb27e662f573c1dccce). Auftrag und `CLAUDE.md` vollständig; unter `erkundung/char2-allgemein/claude/` vollständig: `chatgpt-a9-vn6-pfadraeume.md`, `chatgpt-a9-vn6.md`, `chatgpt-a9-restliste-kern.md`, `codex-astra-a9-kernsatz-vq3.md`, `fable-a9-interpolation.md`, `fable-a9-einheitlicher-hebel.md`; abschnittsweise `chatgpt-a9-uomega-budget.md` §2, `chatgpt-a9-lean-bruecke.md` §1, `chatgpt-a9-wegdatei-rho3-v2.md` §2. **hergeleitet (Prosa)** — Redaktionelle Zusammenführung und Notationsabgleich, keine neuen mathematischen Herleitungen. Keine gesperrte Datei ausgewertet; frühere Gesprächsinformationen eingeblendet, kein zusätzlicher mathematischer Eingang. Keine externe Suche, Rechnung, Lean, Fremdmodelle, Subagenten oder Repository-Änderung. Spezielle Lieferanweisung (Justus legt die Datei ab) geht der allgemeinen PR-Anweisung vor.
