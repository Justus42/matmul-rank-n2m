Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gemeinsame Endpunktkompensation in der kleinsten (5,4,1)-Lage

| Schritt | Schluss ja/nein | Gebrauchte Bedingung |
|---|---|---|
| EP1: Einzelkante, Polynom- und Steigungsgleichheit | ja | dieselben Defektkoeffizienten und derselbe Λ-Koeffizient an beiden Enden |
| EP2: reiner Relationsraum hat Dimension genau drei | ja | EA1/EA3, alle äußeren Operatoren skalar, gemeinsame E-Markierung |
| EP3: gemeinsames d aus der ersten Kante, Bedingungen an der zweiten | ja | zwei verschiedene Endpunktparameter, ein einziges d_c |
| EP4: vereinfachte Gleichung an sämtlichen Endpunkten und am Zentrum | ja | q-Relation, gemeinsame Ziele am X, fester Außenraum |
| EP5: Widerspruch aus dem verbleibenden Steigungsrang | nein, offen | mindestens Rang zwei der Differenzmatrix nicht hergeleitet |

**hergeleitet (Prosa)** — Ergebnis: Teilfrage 1 liefert echte kantenübergreifende Bedingungen. Im angegebenen Minimaltyp lässt sich außerdem der reine Relationsraum auf **genau drei** Dimensionen festlegen. Nach Benutzung der Paarrelation reduziert sich die gesamte äußere RE1 einschließlich des Zentrums auf eine einzige Steigungsfunktion, die an allen acht Außenpunkten denselben Wert annehmen muss. Ihr konstanter Polynomanteil ist automatisch konsistent. Die Unverträglichkeit der verbleibenden Steigungen konnte ich nicht herleiten; kein Ausschluss des Typs.

## 0. Lesestand

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`4fd1e0006fb332798654d561c7209da4bdc0cafd`](https://github.com/Justus42/matmul-rank-n2m/commit/4fd1e0006fb332798654d561c7209da4bdc0cafd). Auftrag `auftrag-chatgpt-a9-endpunkte.md` zuerst und ganz. Positivliste (unter `erkundung/char2-allgemein/claude/`, außer CLAUDE.md): EK `chatgpt-a9-ein-e-kopplung.md` (ganz, 8fed73c6), EA `chatgpt-a9-eine-ausnahme.md` (EA1–EA3, 2f809043), KK `chatgpt-a9-kopplung-k.md` (§1.1, 34939bd4), RS `chatgpt-a9-r-hoechstens-sechs.md` (RS1–RS7, c569d3fe); `CLAUDE.md` (ganz, 1152cc52). Bei RS wurde auch die umgebende Fallliste und Schlussdiskussion ausgegeben. Keine weitere oder gesperrte Datei ausgewertet; frühere Gesprächsinhalte eingeblendet, kein zusätzlicher mathematischer Eingang. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor. Keine Rechnung im Sinne eines Rechenblocks, keine Profilarbeit, Feldsuche, externe Recherche oder Repository-Änderung. Die folgenden Schlüsse sind symbolische Prosa und konditional auf die Eingänge.

**übernommen (Quelle)** — EK4 und Auftrag: außen ein Zweierblock X mit drei Zentrumskanten L₁,L₂,L₃ zu drei Blättern, zwei disjunkte Einer-Einer-Kanten L₄,L₅, alle acht äußeren Punkte in K=supp k; die vier H haben keine äußeren Blockpunkte. Alle fünf Λ markieren γ auf E, die drei Ziele am X sind gleich. EA1: C=π_{n_E} identifiziert die Außensumme mit Y=F³⊗F³; Y_P=n_E(P)P⊗G_P ist die feste Blockzerlegung. EA3: K₂(γ) und h_H(γ) liegen auf E. Für alle L≠E gilt h_L(x)=λ_L(xa_L+b_L)²⊗ν_L, a_{L,0}=1, ν_L=n_L^[2]. Für Defekte A_{n_H}z_H=s_H k. RS1–RS7 und volle RE1 wie KK §1.1. R_Δ={c∈R:c_E=0}, dim R=3, dim R_Δ≥2. F hat Charakteristik 2.

## 1. Einzelkanten

**hergeleitet (Prosa)** — (EP1) Verschiebe den formalen Parameter: y=x+γ, b'_L=b_L+γa_L. Setze θ_{L,P}=τ_{L,P}+γ. Auf einer äußeren Λ-Markierung ist θ_{L,P}≠0 und F_{L,P}(y+γ)=(y+θ_{L,P})/(θ_{L,P}+b'_{L,0}). Der Liftfaktor l_L(P) bleibt unverändert. Schreibe d_c(y+γ)=d₀+d₁y und H-Koeffizienten u_j=c_{H_j}. Definiere die festen affinen Polynome

    r_j(P;y)=s_j[1+(y+b'_{H_j,0})l_{H_j}(P)]/n_{H_j}(P)
             =r_{j,0}(P)+y r_{j,1}(P).

**hergeleitet (Prosa)** — Die Nenner sind an sämtlichen äußeren Punkten nichtnullig. Für eine Einzelkante L mit Enden P,Q setze z_{L,P}=ζ_P k_P, z_{L,Q}=ζ_Q k_Q und β_P=ζ_P/(θ_{L,P}+b'_{L,0}), β_Q entsprechend. Beide β sind nichtnullig. Setze A(P;y)=d₀+d₁y+Σ_j u_j r_j(P;y). Die zwei Endpunktgleichungen sind genau äquivalent zu

    A(P;θ_{L,P})=0,   A(Q;θ_{L,Q})=0,
    β_Q (d₁+Σ_j u_j r_{j,1}(P))
       = β_P (d₁+Σ_j u_j r_{j,1}(Q)).                    (EP1)

**hergeleitet (Prosa)** — Die dritte Gleichung erzwingt denselben c_L an beiden Enden; er ergibt sich als (d₁+Σ_j u_j r_{j,1}(P))/β_P. **Charakteristik 2:** Verschiebung und Pluszeichen in A; der Polynomtest selbst ist linear. Gemeinsame Bedingung: nicht zwei unabhängig skalierte Endpunktpolynome, sondern eine gemeinsame Kantenkoordinate.

**hergeleitet (Prosa)** — (EP2) Der für diese Bedingungen verfügbare Relationsraum ist sogar größer als zunächst in EK4 vorausgesetzt. Auf jedem äußeren Einerblock ist T_P skalar und von null verschieden: EI gibt dem monischen M_P(y+γ) die verschiedenen Wurzeln 0 und θ der anderen äußeren Markierung. Am X sind T_X,N_X skalar (drei verschiedene Eigenlinien in Dimension zwei), und dieselbe Aussage gilt wegen EI. Also ist der äußere Operator T_out auf Y, mit C T=T_out C, invertierbar. Der lineare Koeffizient des verschobenen Pfads ist weiterhin Tz_L (**Charakteristik 2**). Für alle neun L≠E, also H wie gute Λ, gilt n_E(b'_L)=0 und n_E(a_L)≠0. Mit q_L=λ_L a_L⊗ν_L und p'_L=λ_L b'_L⊗ν_L liefert die Kontraktion

    C(z_L)=n_E(a_L)q_L,
    C(Tz_L)=n_E(a_L)p'_L,
    T_out q_L=p'_L.

**hergeleitet (Prosa)** — Alle p'_L liegen im sechsdimensionalen Raum ker n_E⊗F³. Weil T_out invertierbar ist, haben die neun Paarzeilen (q_L,p'_L) Rang höchstens sechs. Ihr Relationsraum ist R_Δ (die Verschiebung p'=p+γq ändert ihn nicht). Er hat also Dimension mindestens drei, wegen dim R=3 genau drei: R_Δ=R. Insbesondere haben diese neun Paarzeilen Rang genau sechs. Nach RS3–RS5 mit h=2 spannen die vier Defektquotientenspalten g_H einen eindimensionalen Raum. Die Projektion auf die vier u_j identifiziert R_Δ exakt mit einer Hyperbene Σ_j g_j u_j=0, g=(g₁,…,g₄)≠0. Jede Auswahl zweier H trägt nun eine reine Relation. Das ist keine Annahme vier unabhängiger Einheiten. Gemeinsame Bedingung: ein einziger invertierbarer äußerer T_out bildet sämtliche q auf ihre p' ab; lokale Eigenwerte werden nicht pro H frei gewählt.

**hergeleitet (Prosa)** — (EP3) Schon ohne die Vereinfachung im nächsten Abschnitt bestimmt L₄ das *gesamte* d. Bezeichne seine beiden Endpunktparameter mit θ_P,θ_Q; sie sind verschieden. Dann

    d₁ = Σ_j u_j [r_j(P;θ_P)+r_j(Q;θ_Q)]/(θ_P+θ_Q),
    d₀ = Σ_j u_j r_j(P;θ_P)+θ_P d₁.

**hergeleitet (Prosa)** — Setzt man dies in die dritte Zeile von EP1 sowie in die drei Bedingungen für L₅ ein, erhält man vier homogene lineare Bedingungen in denselben vier u_j, mit festen Koeffizienten aus der Geometrie. Das ist eine gemeinsame Bedingungsmatrix für beide Kanten, nicht bloß ein lokaler Test. Sie muss wegen EP2 Rang höchstens eins haben und jede ihrer Zeilen muss in Fg liegen. Insbesondere ist Teilfrage 1 nicht an der Abbruchbedingung gescheitert. Eine Unabhängigkeit dieser vier Zeilen ist nicht aus RE8 ableitbar; im Folgenden lässt sich ihr Inhalt genauer reduzieren.

## 2. Zentrum und vereinheitlichte Endpunktgleichung

**hergeleitet (Prosa)** — (EP4) Setze α_L=n_E(a_L)≠0. An jedem Außenpunkt P haben sämtliche ihn markierenden Λ denselben θ_P: an den Einerblöcken ist es die einzige Markierung, am X der vorausgesetzte gemeinsame Zielwert. Aus dem affinen normierten Punkt P=(θ_P a_L+b'_L)/(θ_P+b'_{L,0}) folgt für jede dieser Λ

    α_L F_{L,P}(y+γ)=n_E(P)(1+y/θ_P).

**hergeleitet (Prosa)** — Die q-Komponente der Paarrelation Σ c_L q_L=0, mit C(z_L)=α_L q_L und C auf der Außensumme bijektiv, ergibt an jedem P die Vektorgleichung

    Σ_{L∈Λ} c_L z_{L,P}/α_L
       = [Σ_j u_j s_j/(α_{H_j} n_{H_j}(P))] k_P.        (Q)

**hergeleitet (Prosa)** — Am Einzelkanten-Ende bestimmt (Q) den Koeffizienten c_L durch c_L ζ_P/α_L=Σ_j u_j s_j/(α_{H_j}n_{H_j}(P)), am anderen Ende durch genau dieselbe Formel mit Q. Diese beiden Bestimmungen stimmen für eine Paarrelation überein. Am X ist (Q) eine volle Vektorgleichung, nicht nur eine Quotientenzeile. Weil der Faktor α_L F_{L,P} für alle drei Zentrumskanten gleich ist, bestimmt (Q) bereits deren gesamten RE1-Beitrag. Einsetzen in RE1 und Kürzen des nichtnulligen k_P liefert exakt

    d₀+d₁y = Σ_j (u_j s_j/n_{H_j}(P))
       ·[1+(y+b'_{H_j,0})l_{H_j}(P)
                      +(n_E(P)/α_{H_j})(1+y/θ_P)]        (EP4)

an **allen acht Außenpunkten**. Dies ist äquivalent zur äußeren RE1 für c∈R_Δ, sofern (Q) mit den tatsächlichen c_L erfüllt ist. Keine neue Wahl von c_L oder d am X. **Charakteristik 2:** Addition statt Subtraktion. Gemeinsame Bedingung: die Paarrelation koppelt alle Beiträge schon vor der Auswertung; die gemeinsamen Ziele am X erlauben dieselbe Multiplikation wie an den Einzelkanten.

**hergeleitet (Prosa)** — Der konstante Koeffizient ist automatisch punktunabhängig. Homogenisiere den Liftfaktor l_j als Linearform, mit l_j(a_H)=0, l_j(b'_H)=1 (RS1: l_j(P)=(P_i+a_i P₀)/(b'_i+a_i b'_0)). Die Form

    e₀+b'_{H_j,0}l_j+n_E/α_{H_j}

verschwindet auf beiden Rahmenvektoren a_H,b'_H, also auf H_j. Sie ist daher δ_j n_{H_j} mit festem δ_j∈F. Das gilt auch bei b'_{H_j,0}=0; es wird nicht durch diesen Parameter dividiert. Somit ist d₀=Σ_j u_j s_j δ_j. Die einzig verbleibenden äußeren Polynomgleichungen für eine Paarrelation sind

    d₁ = Σ_j u_j D_j(P),
    D_j(P)= s_j/n_{H_j}(P) · [l_j(P)+n_E(P)/(α_{H_j} θ_P)].   (EP5)

**hergeleitet (Prosa)** — Die drei Blätter haben denselben θ-Wert (die andere Wurzel des Zentrums), am X gilt der gemeinsame, davon verschiedene Zielwert. An den beiden Einzelkanten sind die zwei Werte jeweils verschieden. Alle acht Werte von θ_P sind fest; sie sind nicht unabhängig pro Relation zu wählen. Wähle einen Referenzpunkt P* unter den acht. Die sieben Zeilen der Matrix

    D_* = ((D_j(P)+D_j(P*))_{j=1}^4)_{P≠P*}

müssen die Hyperbene aus EP2 annihilieren. Ein Wechsel des Liftindexes für H verändert l_j um ein Vielfaches von n_H (beide Lifts stimmen auf a_H,b'_H überein); er addiert zu D_j(P) lediglich eine konstante Spalte, die in D_* verschwindet. Die Differenzmatrix ist somit unabhängig von diesem Wahlrecht. Dies ist eine reduzierte, gemeinsame Fassung von EP3 und des Zentrumstests: **rang D_*≤1** ist notwendig, und d₁ ist bei Erfüllung eindeutig bestimmt. Der Rangtest benutzt weder die Injektivität einer Summe von RE8-Termen noch die Annahme unabhängiger d_c an verschiedenen Punkten.

**offen** — (EP5) Genau fehlender Satz: Unter den tatsächlichen Block-, Rahmen-, EI- und EA3-Eingängen der genannten Minimalgeometrie ist entweder rang D_*≥2 oder wenigstens eine Zeile von D_* liegt nicht in Fg (g aus EP2). Gleichwertig genügt, dass auf der durch die Paarzeilen festgelegten Hyperbene eine der sieben gemeinsamen Steigungsdifferenzen nicht identisch verschwindet. Dann widerspricht bereits die äußere RE1 der exakt dreidimensionalen reinen Relationsfamilie. Die Formeln allein erzwingen diesen Satz nicht durch bloße Dimensionszählung; mehrere rationale Zeilen können auf demselben eindimensionalen Annihilator liegen. Insbesondere kann ich nicht ausschließen, dass die beiden Einzelkanten und der Zentrumstest gerade dieselbe Restriktion liefern. Rang D_*≤1 ist hier keine Realisierungsbehauptung. Auch KK1 und RS6 allein schließen einen dreidimensionalen Raum nicht aus: Nullsetzen beider Einzelkanten kann eine Relation mit vier H und drei Zentrumskanten lassen; KK1 erfasst dies nicht. Selbst der jetzt verfügbare Zweier-H-Träger garantiert nicht zugleich die benötigten Λ-Nullkoordinaten.

**offen** — Abbruch am Ende von Teilfrage 2. EP1–EP4 liefern die verlangte gemeinsame Endpunktkompensation als explizites Rangproblem und die neue Relationsdimension; der Widerspruch bleibt offen. Keine Untersuchung anderer Außenlagen, keine Erweiterung KK1, keine Rechnung oder Profilarbeit. Unabhängige Gegenlesung insbesondere von EP2 (Invertierbarkeit und gemeinsamer Paaroperator) und EP4 (Vektorgleichung am X, konstanter Anteil auch bei Fernschnitt H∩E). Kein Statuswechsel, keine Repository-Änderung.
