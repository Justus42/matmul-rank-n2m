Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre Steigung, Nachtangriff III: Normalenkonduktor und gekoppelte Zweierschnitte

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Anschluss an Nachtberichte I und II. Repo-Lesestand unverändert [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Nur lesend, keine Statussetzung, kein Lean, unabhängige Gegenlese offen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **110693 R_F₂(⟨3,2,m⟩) ≥ 541341 m**, Steigung ≥ 4,89047184555… | H/N, relativ zu den Rahmenlemmata und Nachtbericht I | Jede Breite |
| **Normalenkonduktor C = N + Fg**, dim C=4, ℓ C=ℓ N, N C=M_f | N/H | Alle 42 binären Rang-zwei-Labels, fester F₄-Farbwechsel |
| **3 dim(CW) ≥ 9t+v−δ_M** | H | Beliebig viele Koeffizientenkanäle, auch über Erweiterungskörper |
| **Fünf-Zweierschnitte-Preis:** 15K ≤195D−210u+30M−36t−4v+45η+7δ | H/N | Beliebige Breite; die fünf äußeren Richtungen sind einmalig auf 42 Labels geprüft |
| Einfache diagonal-konjugierte Codeverklebung mit zwei Kopien erreicht die angestrebte Ranguntergrenze 6,5t nicht über die getesteten Voll-Konduktor-Kriterien. | N/H | Vollständiger relativer F₄-Diagonaltest; keine Aussage über beliebige Erweiterungsskalare oder Matrixmultiplikatoren |
| Exakte Steigung bzw. Abstand zu 54/11 nach wie vor offen. | V/Grenze | Nachtauftrag läuft weiter |

Der numerische Gewinn ist erneut klein, ca. 0,000043 gegenüber Nachtbericht I. Der Hauptgewinn ist ein echter **globaler Preis für dieselbe Schnittfamilie**, statt weiterer reiner Skalarrelationstypen. Der neue Konduktor macht die Kopplung quantitativ, ohne die Breite eines Brent-Verfahrens zu beschränken.

## 1. Notation [Ü]

Verwendet werden die Rahmen und F₄-Spezialfarbe aus Nachtbericht I. Eingänge zur Quadrikzählung: [allgemeiner H-Quadrikpreis, §3.3](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md), [polarisierter Kanalpreis, §§2–4](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/moonshots/chatgpt-moonshot-f2-frobenius-kanalpreis.md), Gegenlesung Opus #2229. Die neue Herleitung benutzt nicht CV2 (keine unzulässige generische innere Rangmaximalität).

Auf Ω sei ℓ=A(1,ω), ℓ̄=ℓ², ω²+ω+1=0, n=ℓ×ℓ̄ der ursprüngliche binäre Normalenvektor. U₀ ist der binär definierte reine Ω-Ausgabekern mit Dimension u. W={w:n_i w∈U₀}, t=dim W. Schreibe N=span{n_i}, P=span{ℓ_i n_j}, Q_f=span{ℓ_iℓ_j}, M_f=span{ℓ_iℓ̄_j}, F=Q_f+M_f; v=dim NW≤u. Die Größen L,M im LP meinen wie früher dim ℓU₀ und dim(ℓU₀+ℓ̄U₀), nicht die Funktionencodes P,M_f. Defizite

    δ_M=9t−dim M_f W,
    δ=15t−dim F W ≥ δ_M.

W ist binär definiert; daher ist der Rang von (Q̄_f+M_f)W ebenfalls 15t−δ (Konjugation). Alle Rechnungen können nach gemeinsamer Erweiterung des Körpers gemacht werden.

## 2. Ein neuer vierdimensionaler Konduktor [N/H]

Die folgende explizite Funktion g ist auf allen Ω-Labels eindeutig bestimmt durch gℓ_i = Σ_jk c_ijk ℓ_j n_k. Zeilen der drei Koeffizientenmatrizen in Reihenfolge (j,k)=(0,0),(0,1),…,(2,2):

    (ω,0,0,0,1,1,0,1,0)
    (1,0,1,ω,0,1,1,0,0)
    (1,1,0,1,0,0,ω²,1,0)

Der Prüfer kontrolliert die Existenz und Eindeutigkeit von g durch Division an einer nichtnullen ℓ-Koordinate und alle drei Identitäten an jeder der 42 binären Rang-zwei-Matrizen. Eine Änderung der ℓ-Phase lässt g invariant. Setze C=N+Fg (hier F als Skalarkörper; der Funktionscode F oben wird nur mit W multipliziert). Die vollständige punktweise Rangrechnung ergibt:

    dim C=4, dim P=8, ℓ C=P, N C=M_f, dim M_f=9.

Vor allem hat die Multiplikation N⊗C→M_f genau den dreidimensionalen alternierenden Kern in N⊗N (drei Relationen n_i⊗n_j+n_j⊗n_i). Denn die 12 Produkte haben Rang 9, und diese drei unabhängigen Relationen gelten durch Kommutativität. Keine Annahme über W. Diese kleine Rechnung ist auch über jedem Erweiterungskörper gültig; sie ist ein vollständiger 42-Label-Test, kein großer Verfahrenskatalog.

## 3. Breitenunabhängiger Konduktorpreis [H]

Setze c=dim CW, R_C=ker(C⊗W→V_Ω), r_C=4t−c; R_N=R_C∩(N⊗W), s=dim R_N=3t−v. Durch Multiplikation mit N bildet N⊗R_C in den δ_M-dimensionalen Auswertungskern von M_f⊗W ab. Der Kern dieser Multiplikation liegt in Λ² N⊗W und wegen der g-Koordinaten in N⊗R_N. Bezeichne ihn K_alt.

Wir zeigen dim K_alt≤s. Identifiziere Λ² N mit F³ durch die drei Mischkoordinaten einer alternierenden 3×3-Matrix. Die drei Zeilenkontraktionen auf K_alt sind die drei Kreuzprodukte e_i× mit W-wertigen Komponenten; ihre Bilder liegen sämtlich in R_N. Allgemein gilt für einen Unterraum K⊆F³⊗W:

    dim Σ_i (e_i×K) ≥ dim K.

Herleitung: Ordne eine Basis des Koeffizientenraums W. Eine nach dieser Basis gefilterte Stufenbasis von K besitzt an Koeffizientenposition j einen führenden Vektorraum A_j⊆F³; Σ dim A_j=dim K. Die Kreuzprodukte wirken nur im ersten Faktor; an derselben führenden Position erzeugen sie Σ_i e_i×A_j. Ist dim A_j=1, hat dies Rang 2; bei Rang 2 oder 3 Rang 3 (die Orthogonale zu beiden Ebenen ist null); bei Rang 0 Rang 0. Unabhängige führende Positionen addieren ihre Ränge. Also ≥Σ dim A_j. Die Rechnung ist auch in Charakteristik 2 gültig, da der Kreuzproduktkern bei jedem nichtnullen Vektor gerade seine Gerade ist.

Folglich δ_M≥3r_C−s. Umgestellt:

    **3c≥9t+v−δ_M ≥9t+v−δ.**                (C4)

Insbesondere v=3t und volle gemischte Injektivität erzwingen c=4t. Wichtig: Dies ist nicht die reine Ein-Kanal-Rechnung aus Bericht II; die Multiplikationskernherleitung geht für jede Dimension t. Die Gegenproben mit nur einem Label und allen sechs Labels einer einzigen Normale zeigen, dass man weder die normale Kerndimension noch das gemischte Defizit unbesehen streichen darf.

## 4. Fünf gleichzeitig gültige Zweierschnitte [H/N]

### 4.1 Ein einzelner Schnitt

Sei B=ℓU₀+ℓ̄U₀ (dim M). Wähle äußere Zeilen v_a,w_a so, dass x=v_a·ℓ,y=w_a·ℓ und q₀=x ȳ+y x̄ überall auf Ω nichtnull sind, mit x̄=v_a·ℓ̄,ȳ=w_a·ℓ̄ (NICHT die Konjugation der äußeren Zeile). Dies ist genau der zulässige Zweierschnitt der früheren QP2*-Rechnung, in unnormierten Koordinaten. Der Grundraum C_xy der sieben Monome aus QP2* liegt in xB+yB. Modulo q₀U₀ kostet er höchstens

    2M − dim(xB∩yB) − u.

Andere Basiskoeffizienten kosten höchstens 2t+3η; die Y-Kosten höchstens 13(D−u), wie QP2* §4.1 und allgemeiner Quadrikpreis §3.3. Insbesondere

    dim(xB∩yB) ≤ B_max :=13(D−u)+2M−u+2t+3η−K.   (S)

Hier benutzen wir ausdrücklich den vollen Raum B, nicht die Behauptung, dass jeder speziell gewählte x,y bereits B erzeugt.

Definiere den reinen Funktionsraum J_xy=(xy)^−1(x(P+P̄)∩y(P+P̄)), wobei P̄=span ℓ̄_i n_j. Weil NW⊆U₀, liegen xy J_xy W in xB∩yB. Und C⊆J_xy folgt aus ℓ C=P. Somit

    dim J_xy W≤B_max und CW⊆J_xy W.

### 4.2 Konkrete fünf Schnitte

Im Körper F₆₄=F₂[z]/(z⁶+z+1) mit Bitpolynom 67 verwende die folgenden Zeilen in Bitmaskenschreibweise:

    (31,17,56),(55,42,56)
    (3,9,21),(45,30,17)
    (41,56,34),(57,24,31)
    (34,57,27),(51,22,46)
    (47,63,38),(30,5,28)

Jede Wahl erfüllt die Nichtnullbedingungen x,y,q₀ an allen 42 Labels. Die skalare Rechnung zerlegt J_xy in zwei Phasenteile: (xy)^−1(xP∩yP) von Rang 5 und (xy)^−1(xP̄∩yP̄) von Rang 3. Auf den drei Phasen stehen diese in getrennten Charakteren 1 bzw. γ; die Zerlegung ist direkt (die drei verschiedenen Zeichen des zyklischen Dreiergroups sind unabhängig). Beide Teile enthalten zusammen C. Die Rechnung ist somit unabhängig von einer konkreten Anzahl oder Wiederholung der Produktlabels.

Setze J_Σ=Σ_{a=1}^5 J_a. Mit dem festen n-Multiplikator s=(1,4,16)·n (nirgends null) findet pair_union.py:

    dim(s J_Σ∩M_f)=5,
    dim(s J_Σ∩Q̄_f)=5,
    direkter gemeinsamer Rang 10.

Die beiden Schnitte werden in getrennten Phasen gerechnet und mit einer expliziten Intersektionsbasis nochmals kontrolliert. Folglich enthält s J_Σ einen 10-dimensionalen Teilraum von M_f+Q̄_f. Dessen Multiplikation mit W hat Rang mindestens 10t−δ, da M_f+Q̄_f den Gesamtauswertungskern δ hat. Da s invertierbar ist, dim J_Σ W≥10t−δ. Andererseits enthalten alle fünf J_a W bereits CW, daher dim J_Σ W≤5 B_max−4c. Aus (C4):

    15 B_max ≥ 66t+4v−7δ.

Einsetzen in (S) ergibt den neuen uniformen Preis

    **15K≤195D−210u+30M−36t−4v+45η+7δ.**        (P2union)

Keine Verallgemeinerung aus einem Skalar-Minimum: Die 10 Produktfunktionen werden als linearer Raum in M_f+Q̄_f identifiziert; erst danach wird die Auswertungsdefektdimension δ in beliebiger Breite eingesetzt. Es wird nicht angenommen, dass J_Σ W direkte Summe der fünf Schnittbilder sei.

## 5. Steigung [H/N]

Neben I1,I2,A*,R0,E1,E2,Dcap,qcap aus Bericht I sind nichtnegativ:

    F4v =26D−26u+9t+5v+12η−2K,
    F4exact=13D−13u+15t−v+6η−δ−K,
    Vcap=u−v,
    P2union=195D−210u+30M−36t−4v+45η+7δ−15K.

F4v ist NP4 vor der Abschwächung v≤u, F4exact dieselbe Injektionszählung mit tatsächlichem Rang 15t−δ und Quotientierung nach dem v-dimensionalen NW⊆U₀. Das Zertifikat lautet exakt

    763812m−6973659k =
      99351 I1+565110 I2+9723 A*+188370 R0
      +317730 E1+64680 E2+1145718 Dcap+1145718 qcap
      +99351g+2291436e+29169μ
      +15149 F4v+49854 Vcap+17267 F4exact+2175δ+2156 P2union.

Alle Koeffizienten positiv, links kürzen durch 63: 12124m≥110693k. Daher

    **110693r≥541341m.**

Exakter Ganzzahlprüfer in cert.py; keine Solverabhängigkeit. Die verbleibende arithmetische Ecke (m,k,g,d,e,q,D,u,μ,ρ,K,L,M,t,η,v,δ) lautet

    (110693,12124,0,849,0,849,1698,1350,0,970,14064,2910,5130,450,690,1350,0).

Sie erfüllt sämtliche verwendeten Zeilen mit Gleichheit und ist KEIN Verfahren. Jetzt L/t=97/15, M/t=57/5, η/t=23/15; weiterhin v=u=3t und volle 15t-Produktauswertung. Gegenüber Nachtbericht II wurde der erforderliche entangled Relationsraum von 7t/9 auf höchstens 8t/15 am neuen arithmetischen Rand reduziert. Ziel bleibt L≥7t oder ein weitergehender Hebel, nicht eine Serie winziger LP-Gewinne.

## 6. Weitere Suchbefunde und Risiken [N/V]

- Der vollständige relative F₄-Diagonaltest zwischen P und P̄ auf den 14 Projektivpunkten (alle 3¹³ Gewichte nach gemeinsamer Skalierung) ergibt Vereinigungsränge 11:63,12:10626,13:308910,14:1274724. Für alle Ränge 11/12 wurden die Voll-Konduktoren von Vereinigungsdual zu M_f^⊥ und Schnitt zu M_f geprüft. Keiner besitzt in diesen Fällen einen volltragenden Multiplikator in der nötigen Kombination. Darum fällt die naheliegende Zweikopien-Konstruktion, die Rang 6,5t durch gleichzeitige Einbettungen von Schnitt und Vereinigung allein erzwingen würde (bei Rang 11 müsste eine Einbettung vollständig sein, bei Rang 12 beide). Nur relative F₄-Skalierungen geprüft, keine Behauptung über alle Erweiterungsskalare. Die eigentliche Rangvergleichsvermutung bleibt offen. Der Diagonaltest ist zusätzlicher Suchbefund; er geht nicht in das Zertifikat ein.
- Neuer struktureller Anschluss: an LP-Gleichheit werden alle fünf Schnitträume modulo CW maximal ausgeschöpft. Noch mehr **unterschiedliche Schnitte mit demselben Konduktor** könnten einen stärkeren Preis liefern, vor allem wenn die Schnittbilder gemeinsame zusätzliche Teilräume haben, die in der jetzigen Summenabschätzung nicht berücksichtigt sind.
- Unabhängig davon sollte der zweite Rahmen (quadratische Transporter auf Ausgabefaktoren) ernsthaft mit dem ersten gekoppelt werden. Ein weiterer Verbesserungsschritt der rein arithmetischen Preisbilanz allein wird das Fernziel 54/11 wohl nicht erreichen.

## 7. Prüfer [N]

Python-Standardbibliothek, kein Solver. conductor_check.py: alle 42 Labels, 2.000 deterministisch erzeugte Mehrkanalmodelle, explizite Gegenproben, tatsächliche Brent-Identitäten für 79er, 121er (nicht minimal), und absichtlich nichtminimalen 81er mit positivem t durch Verdreifachung eines Rang-zwei-Terms. Beim 81er ist lediglich die Prüfung der allgemeinen Ungleichungen beabsichtigt, kein neuer Algorithmus. pair_union.py: F₆₄-Arithmetik, fünf konkrete Paare, Rang- und Intersektionsbasistests, verwirft abhängiges Paar. cert.py: exakte Identität und zwei mutierte Zertifikate. phase_exact.c und phase_conduct.py: vollständiger Diagonaltest (C-Compiler erforderlich), nicht Eingang des Steigungsnachweises. Referenzausgaben ohne Zeiten im ZIP; POSIX run.sh vergleicht die Kerntests und den vollständigen Diagonaltest.

**Keine unabhängige Gegenlese, keine endgültige Steigung.** Nachtarbeit wird fortgesetzt.
