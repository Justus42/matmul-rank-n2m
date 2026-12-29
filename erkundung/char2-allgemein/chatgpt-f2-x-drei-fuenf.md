Außerhalb der Stufen, ungeprüft, kein Status.

# Einheitlicher x.3-Satz V – skalare Punktrelationen und der gemeinsame Normalenpreis

29.12.2026 · OpenAI ChatGPT (Dot, genaue Modellversion nicht verifiziert)

**Lesestand [Ü]:** [ecd8f453e0fe3c0d22ad4b6adddc90cfa220a0ab](https://github.com/Justus42/matmul-rank-n2m/commit/ecd8f453e0fe3c0d22ad4b6adddc90cfa220a0ab), Merge #2196. Dies ist der erste Commit auf der Hauptlinie mit `erkundung/char2-allgemein/auftrag-chatgpt-f2-x-drei-fuenf.md` (Blob 2ad4792341c83294951edd41da3fe62f5368171d); im ersten Elterncommit fehlt der Pfad. Nur lesend, keine Repoänderung, kein Lean. Kennzeichnung [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Die folgenden Resultate sind bedingt durch die jeweils ausdrücklich genannten Eingänge. Keine Gegenlesung durch eine andere Modellfamilie.

## Tafel – Ergebnis zuerst

| Satz / Ergebnis | Voraussetzungen | Geltungsbereich | Belegart und offene Teile |
|---|---|---|---|
| **PR⁺: Voller Punktträger und Kernrichtung.** Eine reine Punktrelation hat bei kleinem Auswertungskern notwendig sieben nichtnullige Rechte, eine affine Viererhülle und einen nichtnulligen konstanten Kernwert. | Ausrichtung reiner Gruppen, f₁≤1, Lemma S für 3, dim ker ℰ≤2 | alle entsprechenden x.3-Lagen, beliebiges θ; insbesondere H6, u=0 | [H], §2. Keine Registerzeile |
| **SP: Skalarisierte Spaltenrelation.** Die Rohrelation auf allen sieben Punkten induziert ein einziges skalares Paritätssystem über den lokalen Spaltenräumen modulo V_r. | PR⁺ und ORR Lemma Z, K4 | jede Breite, jede Punktrelation mit α≠0; r=1,2 numerisch geprüft | [H/N], §3 |
| **SR1: Die ganze Klasse Fall II, r=1 in H6 ist leer.** Bei κ≤12 und k=0,1, wie im Auftrag, genügt allein die skalare Spaltenrelation und ein 2-Bit-Fano-Trägertest. | IH₁₄, H6-Rahmen, K4, ORR Z/G/L, Satz D | sämtliche r=1-Lagen, unabhängig von j, Slack und Farb-/Y-Lage. Laut Aggregat OFZ §6 sind dies fünf der 78 Fall-II-Zeilen | [H/N], §4. Keine Inaktiv- oder Profilregister gerechnet |
| **NK: Keil und Normalen gemeinsam.** Bei zwei Y-Referenzen und nicht gemeinsamem Keil ist D_N≤6 auch ohne Kernschranke; bei gemeinsamem Y-Punkt ≤5. Ab neun aktiven Ω bereits ≤5 bzw. 4, ab elf ≤4 bzw. 2, ab fünfzehn stets 0. | Normalen-C (Bericht NR), K(A–C) für m≤14, keine Kapazitätsannahme über Farben | jeder entsprechende u=0-Zweig, zwei Y, beliebige Breite unter den Keilvoraussetzungen | [H/N], §5; genaue Kapazitätstafel. Hängt an C, nicht an N0 |
| **MPreis: Preis der fehlenden Punkte.** Mit t=Rang des Fehlpunktträgers, Δ dem gemeinsamen Spalten-/Normalenverlust gilt D_N≥7m−4β−7k+Δ+4−2^(3−t). | Fall II, ORR Z/G, K4 und NR SLOT, keine Sättigung | allgemeine Breite, auch r=3; §6 | [H], ergänzt durch exakte Kleinrechnungen |
| **Weitere H6-Ausschlüsse:** Bei r=2,k=0 fällt κ≤6 ganz; bei κ=7,8 fällt der Fehlpunktrang t=1. Bei κ=7,t=2 bleiben nur Gleichheitslagen D_N=5, verschiedene Y-Punkte/Nullfarben, Δ=5, j=8 oder 9. | zusätzlich NK, SP und MPreis | Fall II; universelle Spaltentests, keine alten Zeilen | [H/N], §7. Der inverse Slottest lässt 110 Hüllen/Fehlpunktmarken mit je mindestens einem abstrakten Träger bestehen; kein Faktorlift |
| **r=3,k=0:** t=1 verlangt κ≥7, t=2 verlangt κ≥5, t=3 verlangt κ≥3. | MPreis + NK sowie voller Punktträger | H6; weitere Ausschlüsse bedingt durch Stärke der Normalen-/Keilmodelle | [H/N], §7. Keine Behauptung über den übrigen Zweig |
| **ZK: Zwei getrennte Keilkanäle.** Bei F-unabhängigen Keilkoeffizienten zu zwei verschiedenen Normalen erzwingt die duale Kopplung t_U≤5. Bei t_U=5 gibt es einen nichtnulligen Rechtsfunktional, der alle Inaktiven tötet und dessen reiner Träger nur der Schnittpunkt der Keilebenen ist. | zwei Y-Referenzen, k_H=12, m−dim₂ker ℰ≤14, N, KW/KM | unabhängig von β und Punktrelation; m=13 mit PR⁺ fällt dieser Typ; m=14 bei PR⁺ bleibt nur dim ker ℰ=1, j≤13; Übertragung auf m=15 soweit dieselben Voraussetzungen gelten | [H], §8. Nicht für F-abhängige Kanäle |
| **Gesamter θ≥2-Zweig** | IH_m | noch nicht leer; genauer struktureller Rest §9 | Nicht als Ausschluss von 14.3, 70 oder 75 zu benutzen |

**Wesentliche Neuerung:** Die Punktrelation wird nicht mehr als Folge von sechs oder sieben unabhängigen Gruppenzählungen behandelt. Eine einzige skalare Auswertung ihres gemeinsamen Koeffizienten liefert eine gemeinsame Parität auf allen Gruppen. Mit der lokalen Injektivität und der *globalen* K4-Bedingung auf den Spaltentypen entsteht ein kleines endliches Zertifikat. Dies ist wesentlich weniger als die Rekonstruktion aller rechten Werte. Die Normalenrechnung kann mit denselben Spaltendaten gekoppelt werden. Ein zweiter, rein algebraischer Gewinn ist der Satz ZK, der zwei getrennte Keilkanäle über ihre duale Kopplung kontrolliert.

## 1. Eingänge, Reichweite der bisherigen Sätze

**[Ü] Quellenkurznamen** (unter `erkundung/char2-allgemein/`): I–IV = `chatgpt-f2-x-drei-{satz,zwei,drei,vier}.md`; NR = `chatgpt-f2-normalen-relationspreis.md`; ONB = `opus-14-3-h6-nichtbinaer.md`; OBU = `opus-14-3-h6-budget.md`; AGU = `antigravity-14-3-h6-u-eins-zwei.md` §4; ORR = `opus-14-3-h6-rho-eins-rest.md` (Lemma Z, T′, G und die lokale Injektivität aus OPR); OFZ = `opus-14-3-h6-fall-zwei.md`; OAX = `opus-14-3-h6-abgleich-x-drei.md`. Ferner `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`, `opus-satz-k-d-allgemein.md` und `opus-theta-zwei-allgemein.md` in diesem Ordner. I–III sind nach dem Auftrag gegengelesen, IV und NR nicht. ORR und die spätere Opus-Kette werden als Eingänge kenntlich gemacht; im hiesigen Schluss wird weder deren Restregister noch OGL Lemma K für Fall I benötigt. Keine Annahme R₂(14) oder R₂(15).

**[Ü] Notation.** A=F₂³, X=F₂^m, E=A⊗X, Produktraum R eines hypothetischen unabhängigen Verfahrens der Länge 5m−1. Auf einem Rang-eins-Produkt mit Linken p,q und Rechten x,y:

    Π=(p⊗x,q⊗y,(p+q)⊗(x+y)),    τ(E)=ker Π⊂R.
    V=Π(R), dim V=2m−1.
    B=⊕_c B_c, B^E=Σ_c B_c⊂E direkt (g=0).
    β=dim B, D=V/B, π′=dim D, δ_c=dim D_c/B_c.
    θ=Σδ_c−π′.

W′_{c,P}={x:P⊗x∈B_c}, W_c=Σ_P W′_{c,P}. Für u=0 und π′=2, (0,1,1) gibt es genau zwei Y-Referenzen mit Klassenbasis von D; b=(p,q;t) ist ein Ω-Schlüssel mit t∈D\{0}. H6 bei m=14 hier: β=25, #Ω=17, ρ′=1 (eindeutige reine Punktrelation in einer Farbe), κ=κ₀≤12, k=dim ker T_in∈{0,1}. **k ist ab hier der Relationscodekern der Inaktiven, nicht Ersparnis 5m−R.** Den binären Auswertungskern nenne ich K₂, seine Dimension k₂. Generischer H-Rang ist 12 bei u=0, also k₂≤m−12. D und U_C aus früheren Berichten werden nicht mit den hiesigen lokalen Codes verwechselt.

**[H/Ü] Werkzeugaudit.** Die Frage im Auftrag, welche Sätze weiter gelten, beantworte ich getrennt nach Aussage und Anwendungsbedingung:

| Werkzeug | Bei θ≥2 |
|---|---|
| SKl (I §2) | unverändert. Die exakte Folge R/P_a→D ist unabhängig von θ. |
| QK (IV §3.2) | unverändert als Label-/Kreuzrang. Die in IV verwendete Ein-Label-Palette je Punkt ist dagegen falsch für allgemeines θ≥2. Ersetze sie durch L_{c,P}=Bild({P⊗x∈D_c}→D_c/B_c), einen Teilraum. X/W_c-Rechte sind je L_{c,P} linear wohldefiniert; derselbe Labelwert an zwei verschiedenen Punkten hat dort nullen Rechtswert. Zulässige Schlüssel müssen gemeinsam in D liegen. |
| Kt | unverändert mit Σdim(D_c∩A⊗S)≤f(S)+θ, nicht mehr +1. Kernkosten klein, wenn der tatsächliche binäre Kern klein ist. |
| K12 | gilt aus Satz K(A–C) bei gemeinsamer Ebene sämtlicher nichtausgerichteter Produkte oder bei vollständiger Ausrichtung. Ohne diese Voraussetzung folgt k_H=12 für u>0 nicht aus 12−u. |
| NP, N(11,7,8), N2R | exakt unter den alten symmetrischen, binären Hüllenvoraussetzungen. Insbesondere braucht N(11,7,8) dieselbe gemeinsame Normalenauswahl; N2R den vollen S⊗α-Anteil und die Rangannahmen aus III §2. Für nichtausgerichtete Keile ist die Hülle nicht S⊗N. |
| O, O_f, äußerer Preis | nur mit der tatsächlichen Ebene für **alle aktiven** äußeren Schlüssel und den jeweiligen Direktheits- bzw. Relationsvoraussetzungen; ein nichtnulliger Keil in einer Ebene reicht bei θ≥2 nicht. |
| N, C, C0, N6 | unverändert im Zwei-Y-Fall, unabhängig von θ und Keilausrichtung. C0 braucht die unabhängige gemeinsame Erreichbarkeit der Inaktivquotienten; N6 in der Fassung für D_N≤6 braucht b_N≤2 oder die dort genannten Sonderbedingungen. Ich benutze hier eine neue keilbedingte Fassung ohne b_N-Schranke. |
| N0 | exakt bei einem äußeren Einslot und der dort geforderten Nullfarbe in allen Inaktivquotienten. Nicht auf Fall II ohne diese Eingänge übertragbar. |
| Paarbasis-/Maximal-Y-Wahl | wie IV §1.1, jedoch sind lokale Labelmengen jetzt Teilräume, keine ungeraden Einzelwerte. Die numerische Palettentafel von IV wird nicht übernommen. |

Die eigentliche neue Arbeit benutzt die Punktrelation in H6 und nicht die θ=1-Parität. Sie setzt IV nur für die allgemeine Einordnung und die Paarbasisnotation ein. Der Ausschluss in §4 benutzt weder ein Ergebnis aus IV noch NR. §§5–7 benutzen NR; §8 nur den allgemeinen Ebenensatz, KM und N.

## 2. Ansatz 1: Die volle Punktrelation und eine skalare Auswertung

**[H] Satz PR⁺ (Punktträger).** Sei (w_P)_{P≠0} eine nichttriviale reine Punktrelation in einer Farbe, Σ_P P⊗w_P=0. Die gesättigten Gruppen seien ausgerichtet. Vorausgesetzt seien f₁≤1, f(S)≤5 für dim S=3 sowie k₂=dim ker₂ℰ≤2. Dann gibt es ein α≠0 in M, ein d≠0 in ker₂ℰ und eine injektive binäre lineare Karte J:A→X mit

    w_P=d+J(P),       ℰ(J(P))=P⊗α.
    dim⟨w_P⟩=4,      dim⟨P⊗w_P⟩=6.

Alle sieben w_P sind nichtnullig.

*Herleitung.* Je Rechtskoordinate hat die Gleichung Σ_P P⊗w_P=0 drei unabhängige lineare Bedingungen auf sieben Werte. Die affinen Karten P↦d+J(P) erfüllen sie (ΣP=0 und ΣP⊗P=0). Sie bilden genau einen Viererraum für jede Koordinate, also alle Lösungen. Aus Ausrichtung folgt ℰ(w_P)=P⊗α_P. Die einzige Relation der sieben Fanoquadrate P⊗P ist ihre Gesamtsumme; das gilt nach Erweiterung auf F₂(z) ebenso. Daher sind alle α_P gleich α. Wäre α=0, so lägen alle w_P im höchstens zweidimensionalen K₂. Ein nichtnulliger Wert darf nach f₁≤1 nicht bei zwei verschiedenen P vorkommen. Eine nichttriviale affine Karte in höchstens zwei Dimensionen hat jedoch in einer nichtnulligen Faser mindestens zwei Punkte unter den sieben P: bei Rang zwei gibt es vier Zweierfasern in A, und mindestens zwei nichtnullige Zweierfasern bleiben auch nach Entfernen des Nullpunkts. Bei kleinerem Rang ist das noch deutlicher. Somit α≠0, J hat Rang drei und ℰ(d)=0 (Summe der Werte auf einer Fano-Geraden). Wäre d=0, so lägen sechs unabhängige reine Punkttensoren in A⊗J(A), ein Widerspruch zu f(J(A))≤5. Also d≠0; J(A)∩ker ℰ=0, damit rechte Dimension vier. Die Bildquadrate haben Rang sechs, die rohe Gesamtrelation gibt höchstens sechs.

**[H] Konsequenz:** In H6 u=0, m≤14, ρ′>0 gilt k₂≥1, bei m=13 genau k₂=1. Für m=15 gilt dieselbe Aussage, sofern α≠0; die Möglichkeit α=0 bei k₂=3 muss separat erhalten bleiben. Das ist der erste Unterschied zur bloßen Trägergröße ≥6 (AGU Hilfssatz 2). `independent.py` rechnet die Ränge 3/6 bzw. 4/6 direkt nach; das Weglassen von Lemma S erlaubt das Gegenmodell d=0, J=id.

### 2.1 Die skalare Relation in den Inaktiven

**[Ü] ORR-Rahmen.** Nach Farbwechsel liegt die einzige Punktrelation in Farbe 0. G′=⊕_{c,P}W′_{c,P}, dim G′=β+1, J′=ker(s:G′→X), wobei s die Summe ist. Die reinen Rechte der κ Inaktiven a_i,b_i,a_i+b_i liegen an (0,p_i),(1,q_i),(2,p_i+q_i). T_in:F₂^κ→J′ sendet e_i auf diesen Gruppendreier. k=dim ker T_in. Setze G′_in=Spann der inaktiven Werte *je Gruppe*, X_in=s(G′_in), j=dim X_in, b′_in=dim G′_in, e=dim(J′∩G′_in)/Im T_in. ORR Lemma G:

    Tot := Σdim L_{c,P} = 2κ−j+k−e,
    b′_in = j+κ−k+e.

L_{c,P} sind die lokalen Rohrelationscodes der Inaktiven; K4 verlangt unabhängige Kreuzklassen q_i⊗a_i modulo B_in^E. In Fall II liegt w nicht in G′_in, also β_in=dim B_in^E=b′_in, und b′_in≤f_j. K=ker(F₂^{2κ}→X_in), K_loc=(L₀,0)+(0,L₁)+diag L₂, dim K/K_loc=e (folgt auch ohne Sättigung aus dim K=2κ−j und dim K_loc=Tot−k).

Bezeichne R_η=(η(P) w_P)_P∈J′, für η∈A*. Der Rang der Klassen R_η modulo Im T_in sei r, W=V_r=(ker r̄)^⊥⊂A. r≤dim J′−κ+k. ORR Lemma Z: Für P∉W liegt w_P in W^in_{0,P} und es gibt Spalten v_i, v'_i in A/W, mit gemeinsamen lokalen Codes:

    v_i' = v_i + (p_i mod W) s_i,
    s_i ∈ {0,1}, bei p_i∈W zunächst 0,
    Σ_{i∈(0,P)} s_i a_i = w_P       (P∉W).

Die Zeilen von (v_i') liegen gruppenweise in L₀, die von v_i in L₁ und L₂. Dies folgt, weil für jede η∈ker r̄ ein Preimage von R_η unter T_in gewählt und linear fortgesetzt werden kann. Die Injektivität der lokalen D-Abbildungen aus ORR/OPR ist eine Folge von K4, nicht der Sättigungsannahme.

**[H] Satz SP.** Zusätzlich zu ORR gibt es **dieselben skalaren Bits** λ_i für alle drei Farben mit

    Σ_{i∈(0,P)} λ_i s_i = 1             (P∉W),
    Σ_{i∈(0,P)} λ_i v'_i = 0,
    Σ_{i∈(1,Q)} λ_i v_i = 0,
    Σ_{i∈(2,R)} λ_i v_i = 0.             (SP)

*Herleitung.* Inaktivität/Ausrichtung liefert `ℰ(a_i)=p_i⊗ν_i, ℰ(b_i)=q_i⊗ν_i` mit gemeinsamem ν_i (Unabhängigkeit p_i,q_i und Ausrichtung von a_i+b_i). Jede lokale Rohrelation hat deshalb Summe der entsprechenden ν_i gleich null. PR⁺ liefert Σ_{i∈(0,P)} s_i ν_i=α≠0. Wähle eine einzige F₂-lineare Form h auf dem binären Spann der ν_i und α mit h(α)=1. λ_i=h(ν_i) ergibt SP. Insbesondere ist die Parität nicht für jede Gruppe getrennt wählbar.

Die Gleichungen bleiben gültig, wenn s_i auch für alle P∉M₀ gewählt werden, wobei M₀={P:w_P∉W^in_{0,P}}⊂W die nichtleere Fehlpunktmenge ist. Für P∈W\M₀ hat die Wahl von s_i keinen Einfluss auf v'_i, weil p_i mod W=0, wohl aber auf SP. Damit gilt die erste Gleichung in SP an **allen sieben Punkten außer M₀**.

## 3. Kleiner vollständiger Trägertest, statt Inaktivmodelle

**[H] Die lokalen Unbekannten.** Schreibe U_{c,P}⊂A/W für den Spann der v'_i in Farbe 0 bzw. v_i in den anderen Farben. Jeder wirkliche (c,P)-Gruppencode enthält die Zeilen der betreffenden Spalten. Insbesondere

    D_col=Σ dim U_{c,P} ≤ Tot,    2Σ_P dim U_{c,P} ≤ κ   je Farbe.

Die lokale Injektivität (ORR Lemma T′) verlangt, dass für jede Gruppe alle Tensoren n_i⊗v_i (bzw. n_i⊗v'_i) den Rang 2 dim U_{c,P} haben, n_i die Normale der linken Geraden. Dies ist **nur eine Rechnung im Quotienten A/W**, also höchstens zwei Spaltenbits bei r≥1. Jeder P außerhalb W muss wegen PR⁺ in den Relationspunkten von ORR vorkommen. Die vorige Abzählung mit Mindestzahl sechs darf durch sieben ersetzt werden.

**[H/N] Stufe A – lokale Hüllen.** Für r=1 und 2 zählen wir die 21 Teilräume U_{c,P} (Quotientdimensionen 2 bzw. 1), bis auf den Stabilisator von W. Dazu wird der Hüllenteil von Opus' `csp.cpp` am Lesestand benutzt (ORR §7–8), mit `relmin=7`; `fano.cpp` ist die klar gekennzeichnete abgeleitete Umsetzung, nicht ein neuer unabhängiger Nachbau von dessen Symmetriecode. Die Überdeckungsbedingung (R′) benutzt die maximal möglichen Typen (p,q,v,s) mit

    v∈U_{1,q}∩U_{2,p+q},     v+(p mod W)s∈U_{0,p}.

Zusätzlich wird SP in *einem* linearen Syndromraum geprüft: je Typ hat der Vektor an den drei Gruppenadressen die Einträge v',v,v, an der s-Adresse p den Eintrag s. Das Ziel hat dort Eins genau an allen P außerhalb W (zunächst, noch ohne die zusätzlichen s-Stellen innerhalb W). Ein wirklicher Satz ausgewählter Typen und λ_i muss dieses Ziel im Spann haben. Alle möglichen Typen zu nehmen ist eine Lockerung; negativer Spanntest ist daher endgültig. Das neue Syndrom braucht 70 Bits (21 Gruppen à 3 Bits, sieben s-Bits; im Quotienten W kann man kürzer kodieren).

**[H/N] Stufe B – gemeinsame Auswahl.** `support.cpp` durchläuft Teilmengen der *verschiedenen* formalen Typen der Hülle. Ein und derselbe Typ darf in einer wirklichen Rechnung mehrfach auftreten. Für den lokalen Rang und die SP-Bedingung genügt es, ihn einmal zu führen (die λ_i gleicher Typen addieren sich). Typen mit v=v'=s=0 tragen hierzu nichts. Die richtige Auswahl hat also höchstens κ Typen. Bei jeder Einzelgruppe wird der vollständige Rang 2dim U verlangt, SP mit den ausgewählten Typen geprüft. Der Suchbaum fügt bei einer fehlenden Rangbedingung einen Typ hinzu, dessen Restvektor ein erforderliches Bit beiträgt. Bei fehlendem Syndromziel ebenso. Für jedes fehlende Bit muss in jeder erweiternden Lösung mindestens einer der angebotenen Typen gewählt sein; die Zweige decken diese Alternativen ab, in späteren Zweigen werden die früheren Angebote ausgeschlossen. Dimensions- und verbleibende Kapazitätsschranken sind monotone Negativtests. Dies ist eine vollständige Suche, kein Suchlimit.

**[H] Stufe C – K4 auf demselben Träger.** Auf der Menge I der verschiedenen Typen bilde den formalen Rechtsraum F₂^{2|I|} mit Basis a_i,b_i. Der induzierte Relationsraum K* enthält die lokalen Codezeilen aus v',v,v in den bekannten a-, b- und a+b-Koordinaten. Zusätzlich enthält er für jede η, die auf allen Fehlpunkten verschwindet, den a-Vektor (η(p_i)s_i). Letzterer ist eine wirkliche Rohrelation, weil alle betroffenen w_P Summen der betreffenden Inaktiven sind. K4 wird exakt in A⊗F₂^{2|I|}/(A⊗K*) geprüft. Der Rangzuwachs der |I| Kreuztensoren q_i⊗a_i modulo den reinen Tensoren muss |I| sein. Ein Gegenbeispiel zu diesem Rang hebt tatsächlich: ersetze a_i bzw. b_i formal durch die Summe über alle Vorkommen des Typs. Die Codezeilen werden dabei genau wiederholt, und ein nichtnulliger Koeffizientenvektor der Kreuze bleibt nichtnullig (disjunkte Vorkommen). Die zusätzliche physische Quotientierung kann eine solche Relation nicht aufheben. Das gilt auch bei mehrfachen Nulltypen. Umgekehrt wird von einem Bestehen nicht auf einen Lift geschlossen. K4 ist **nicht** monoton beim Hinzufügen von Typen: bei einem Scheitern nach Erreichen der lokalen Ränge prüft der Suchbaum daher ausdrücklich alle noch möglichen Erweiterungen bis zur Kapazität, statt die Lage schon zu verwerfen.

**[H] Stufe D – gemeinsames Codewort für k=1.** Sei Tot≤12, D_col≥11. Wäre k=1, so gäbe es ein nichtnulliges Wort M in L₀∩L₁∩L₂. Nach Satz D hat es Gewicht ≥9. Die zusätzliche Schranke von mindestens sechs getroffenen Fano-Geraden aus AGU §2 wird ausdrücklich **nicht benötigt**. Da höchstens eine zusätzliche lokale Codedimension über den induzierten Räumen vorhanden ist, sind mindestens zwei Farben in ihren gesamten lokalen Codes exakt durch die induzierten Räume bestimmt. Insbesondere ist M konstant auf wiederholten Typen und null auf Nulltypen. Es genügt, jedes Wort eines der drei induzierten Farbcode-Spanne zu testen. Musste ein Typ mehrfach vorkommen, kann das Gewicht von M um höchstens κ−|I| über das Gewicht auf I steigen; auch bei beliebigen Wiederholungszahlen bleibt diese Gewichtsobergrenze gültig. Alle Gruppenrestriktionen von M müssen in den tatsächlichen lokalen Codes liegen. Berechne also die **Summe** der zusätzlichen Dimensionen dieser Restriktionen, nicht nur den Rang eines globalen Wortes. Sie darf Tot−D_col nicht überschreiten. Weiter muss λ die Restriktionen von M annihilieren (21 zusätzliche Syndrombits), und K4 muss auch mit diesen neuen Rohrelationen gelten. Alle diese Prüfungen sind erforderlich, ohne irgendeine Wahl der tatsächlichen Rechten. Für Tot−D_col≥3 wird in der Umsetzung die Codewortprüfung gelockert; die in §4 beanspruchte Grenze benutzt das nicht.

**[N] Gegenproben.** Ohne K4 finden sich bei κ≤10 unter den r=1-Formen 18 bzw. 106 bestehende Spaltenhälften (lokale Kosten 11 bzw. 12); bei K4 keine. Die unabhängige Rangrechnung `independent.py` rekonstruiert etwa den zehn Typen umfassenden verfälschten Zeugen. Er hat im K4-Test Zuwachs 8 statt 10. Das ist eine Gegenprobe zu einem falschen Weglassen der gemeinsamen Kreuzklassen, keine Faktorliste.

## 4. Satz SR1: Alle r=1-Lagen in H6 Fall II

**[H] Numerische Voraussetzungen aus dem allgemeinen Gerüst, nicht der Fallliste.** r=1 ⇒ κ≤11+k, da dim J′=β+1−m=12. Für j≤11 gilt f_j≤2j−1, also j≥κ−k+1; für j≥12 ist dieselbe Ungleichung mit κ≤11+k erfüllt, außer eventuell κ=12,k=1,j=12. Diese Ausnahme fällt, weil b′_in≥12+12−1=23>22=f₁₂. j≥13 in dieser Lage. Daraus

    k=0: κ≤11, Tot≤2κ−(κ+1)≤10,
    k=1: κ≤12, Tot≤12.

Bei κ=12,k=1 ergibt sich Tot≤24−13+1=12, bei κ≤11 aus Tot≤κ+2k−1. e wurde nur mit e≥0 angesetzt. Weil W eine Gerade (eindimensional) ist, ist in Fall II genau ein Punkt fehlend: M₀=W\{0}.

**[N] Einheitliche Rechnung** mit maximaler Kapazität zwölf und maximalen lokalen Kosten zwölf, W eindimensional. Nach Stufe A mit relmin=7 ist der kleinste lokale Preis 11. Die gemeinsame skalare Prüfung lässt genau folgende Fälle bei Kosten ≤12 (jede U₀-Hülle bis zur entsprechenden Symmetrie normiert, die U₁,U₂-Zuweisungen nicht weiter quotientiert):

| Kosten | Kapazitätsuntergrenze aus den lokalen Gruppen | SP-Hüllen |
|---:|---:|---:|
| 11 | 10 | 42 |
| 12 | 10 | 744 |
| 12 | 12 | 556 |

Für k=0 ergibt schon 11>10 den Widerspruch. Für k=1 werden alle 1.342 Hüllen mit der tatsächlichen gemeinsamen Auswahl aus §3 und dem Codeworttest (Tot≤12) geprüft. **Keine** besteht. Die Codewortprüfung scheitert spätestens an den lokalen Ergänzungskosten: 70.615 Suchknoten, 45.992 vollständige lokale Rang-/Syndromwahlen, 11.092 Gewichts-Kandidaten für ein Codewort, null mit passendem Ergänzungsbudget (ohne den Sechs-Geraden-Filter). Die Zählungen der Teilbedingungen stehen in `ref/r1-k1.txt`. Keine Aufzählung von X_in, der Faktorgeometrie, j oder einzelnen Profilzeilen. Die gesamte Rechnung enthält nur Spalten in A/W ≅ F₂² und höchstens zwölf Typen.

**[H/N] Ergebnis:** Für H6 mit einer vollen Punktrelation fällt der ganze r=1-Fall II relativ zu ORR Z/G, PR⁺, K4 und Satz D. OFZ §6 nennt in seiner aggregierten Zählung fünf Zeilen mit r=1, alle in Fall II (die vier Fall-I-Zeilen betrafen r=2,3). Ich benutze diese Zahl nur zur Einordnung, nicht als Eingang eines Programms. Der Satz funktioniert auch für andere Breiten, wenn die genannte Kombination κ≤12, Tot≤12 bzw. 10 und voller Punktträger vorliegt. Insbesondere bei m=13, β=23, ρ′=1, u=0, π′=2 folgt dim J′=11, κ≤12 aus Griesmer (κ≥13 verlangt k≥2, κ=13 ist zu kurz; κ=14 verlangt k≥3 und Länge≥17, κ=15 ebenso); für r=1 gilt κ≤10+k. Damit Tot≤12 wiederum aus Lemma S (j=m−2 bzw. m−1 gesondert) und k≤1, soweit dieselben Rahmen- und K4-Eingänge gelten.

## 5. Ansatz 2: Keilmasken und gemeinsamer Normalenquotient

**[Ü/H] Allgemeine Normalenrechnung (NR).** Zu jeder nichtnulligen n∈A* setze L_n=ker n, W_n den Spann aller reinen Rechten an Punkten außerhalb L_n, X_n=X/W_n, Z_n=Ann W_n, d_n=dim X_n und D_N=Σd_n. Bei zwei Y-Referenzen an P₁,P₂ gilt

    d_n≤i_n=n(P₁)+n(P₂)   (Summe als ganze Zahl),
    D_N≤8.

Denn nach Kontraktion mit n und Übergang zu X_n verschwinden reine Paare, und jedes inaktive Ω hat beide Rechten im getöteten Raum, wenn seine Gerade nicht L_n ist (sonst verschwindet es durch die Kontraktion). Das Bild enthält τ(X_n) und der kontrahierte Pfadraum wird von höchstens i_n Referenzen erzeugt. Eine rang-eins-erzeugte Hülle der kontrahierten Matrixmultiplikation hat mindestens 2d_n Dimensionen (Rechtsabflachung). Das liefert d_n+i_n≥2d_n.

Allgemein mit einer beliebigen Klassenbasis von π′ Referenzprodukten gilt dieselbe Herleitung mit i_n = Zahl der Referenzen, deren beide linken Werte nicht zugleich von n getötet werden. Jede Y-Referenz zählt viermal, jede Ω-Referenz sechsmal. Daher D_N≤4(π′−u)+6u. Die Zahlen des folgenden Volltests sind ausdrücklich **nur** für zwei Y-Referenzen, nicht für diese größere allgemeine Schranke.

**[H] Warum eine gemeinsame Maskenwahl möglich ist.** Für u=0, π′=2 sei a,b∈Λ²A_F⊗M der jeweilige gewichtete Keil der zwei Y-Referenzen in ihren beiden sichtbaren Farben. Er ist in der Nullfarbe null; die dritte Labelklasse hat die Summe der beiden Keile, farbweise. Die gewichtete Nullsumme und alle binären Linkspunkte erzwingen, dass die skalaren Koeffizienten der beiden Keile in einem binären Unterraum S der vierdimensionalen Menge {(a₀,b₀)∈A*² : a₀(P₁)=b₀(P₂)=0} liegen. Hier A*≅Λ²A über die feste Volumenform. Dies wird durch eine Basis des binären Koeffizientenspanns erreicht, nicht durch Annahme F-linearer Unabhängigkeit. Ein Ω-Schlüssel ist notwendig zulässig, wenn für jede skalare Richtung in S der jeweilige linke Punkt von seiner Keilnormalen annulliert wird.

Bei m≤14 und k_H=12 darf im nichtbinären Zweig kein gemeinsames L alle nichtausgerichteten Produkte tragen (Satz K(A,B): dann h≤4, somit binär und Keilnull). Daher:
- Keine der beiden Y-Keilreferenzen ist null: wäre nur eine nichtnullig, so liegen entweder ihre zwei sichtbaren Ω-Punkte in derselben Keilebene oder ihr Keil annihiliert nur einen Punkt und kann kein nichtausgerichtetes Ω erzeugen. Alle nichtausgerichteten Y liegen dann an einem Punkt; ein gemeinsames L existiert.
- Alle Nichtnullnormalen dürfen nicht dieselbe sein.
- Erfasst die maximale zulässige Schlüsselmenge samt nichtausgerichteten Y-Punkten höchstens eine Ebene, fällt die skalare Lage ebenso.

`keil_full.py` zählt alle Unterräume von S (höchstens vier Bits), bildet zulässige Schlüsselmasken und behält die maximalen unter Inklusion. Dies ist vollständig als Lockerung für eine wirkliche Keillage. Gleiche Nullfarbe: 6 bzw. 8 maximale Masken bei gleichen bzw. verschiedenen Y-Punkten; verschiedene Nullfarben ebenso 6 bzw. 8. Ihre Kapazitäten sind 18 und 16. Nicht behandelt als ausgeschlossene Fälle: m=15 mit gemeinsamer Ebene und fünf binären Koeffizienten, sofern K(A,B) Keilnull nicht liefert. Ohne diesen Ebenenausschluss kann die einfache Normalenrechnung weiter benutzt werden.

**[H] Relationenabschluss C mit dieser Maske.** Schreibe formal J=⊕Z_n, T=ker(J→X*, Summe), so dass die gemeinsamen rechten Quotientenwerte in T^⊥ liegen. Für jeden n und jede Y-Referenz mit n(P)=1 wähle die beiden lokalen Rechte (dim X_n≤2); die unsichtbaren Koordinaten bleiben offen. Für Ω-Schlüssel (p,q;t) muss je n die Kontraktion

    (n(p)x, n(q)y, (n(p)+n(q))(x+y))

gleich der kontrahierten Summe seiner Referenzpfade sein. Ist mindestens eines n(p),n(q) nichtnullig, bestimmt dies x,y in X_n eindeutig. Andernfalls muss die Pfadsumme null sein, und beide Werte sind dort frei. Das korrigierte Ausgabebild e in X_n ist n(q)(x+y)+Summe der kontrahierten Y-Kreuzwerte. Die Paare und inaktiven Kreuze sind im gemeinsamen Normalenquotienten null.

Beginne mit T₀=0 und der **selben** Keilmaske für alle n. In Stufe T₀ behalte nur gemeinsam extendierbare Werte/Schlüssel und bilde W(T₀)=Spann ihrer Ausgabebilder. Notwendig ist I(T_w)⊂W(T₀) für den wirklichen Relationsraum T_w⊃T₀. Mit M_j den blockdiagonalen Multiplikationen um das j-te Bit von n gilt I(T_w)^⊥={z : M_j z∈T_w für alle j}. Daraus T_next=T₀+Σ M_j W(T₀)^⊥⊂T_w. Wird eine Blockinjektion oder eine korrekte Referenzextension zerstört, oder fehlt einzelner Normalenrang, fällt die Lage. Weiter kann die Kapazität der noch verfügbaren Schlüssel nur abnehmen: für jede linke Matrix sind höchstens zwei unabhängige Defektbits zulässig. Ist diese Kapazität kleiner als die Zahl der tatsächlichen Aktiven, fällt sie. Im stationären Fall gilt I(T₀)=W(T₀), denn die extendierbaren Werte liefern umgekehrt Ausgabebilder in I(T₀). Dies ist ein Modell der **Lockerung**, kein vollständiger Brent-Lift. Ein größerer T kann die Kapazität nicht erhöhen; deshalb reicht hier die minimale abgeschlossene Hülle (es wird keine nichtmonotone b_N-Grenze eingesetzt).

**[N] Satz NK.** Vollständige lokale Wahl aller d_n≤i_n, aller neun Nullfarbenlagen, beide normalisierte Y-Punktlagen, GL(d_n)-Normierung der lokalen Rechte, dann C mit Keilmaske und Kapazitätsfilter. Maximal mögliche D_N nach dieser Lockerung (für die oberen Schranken wurden alle darüber liegenden Signaturen geprüft):

| tatsächliche aktive Ω mindestens | gleiche Y-Punkte: D_N höchstens | verschiedene Y-Punkte: D_N höchstens |
|---:|---:|---:|
| 5 | 5 | 6 |
| 9 | 4 | 5 |
| 10 | 3 | 5 |
| 11 | 2 | 4 |
| 12 | 2 | 4 |
| 13 | 1 | 2 |
| 14 | 1 | 2 |
| 15 | 0 | 0 |

Keine Abhängigkeit von m oder j in der lokalen Rechnung, nur die gemeinsame Schlüsselkapazität. Bei Ziel 10 und D_N=5 überleben genau 24 normalisierte Signaturen, alle mit verschiedenen Y-Punkten **und verschiedenen Nullfarben** (vier d-Vektoren, je sechs Nullfarbenlagen). Bei Ziel 5 und D_N≥7 keine Signatur, selbst bei beliebigem T. Ohne Kopplung an den Keil besitzt die Normalenlockerung dagegen D_N=7-Modelle (`counter-normal.txt`). Die Verwendung der gesamten gemeinsamen Maske ist daher mathematisch relevant. Der numerische Nachweis baut auf dem Relationsabschluss aus NR auf, nicht auf den dortigen Fall-I-Rangpreisen.

## 6. Ansatz 3: Fehlpunktpreis und gemeinsamer Spalten-/Normalenverlust

**[H] Satz MPreis.** In Fall II setze M₀={P:w_P∉W^in_{0,P}}, t=dim span M₀ (1≤t≤r), v=m−j, s=β−β_in, s′=dim G′/G′_in=s+1. Nach den Eingängen gilt e≥r−t: Für η∈Ann M₀ liegt R_η in J′∩G′_in, und deren Klassen modulo Im T_in haben Rang r−t, weil Ann W⊂Ann M₀. Wähle unter den s′ Komplementvektoren der Gruppenspannen die w_P an jedem fehlenden Punkt. Für jede Normale n ist

    Σ_{P:n(P)=1} w_P = 0.

Sämtliche Summanden an nichtfehlenden Punkten sind schon im Spann der inaktiven Rechten außerhalb L_n. Sobald n mindestens einen fehlenden Punkt trifft, ist also unter den sichtbaren Komplementvektoren eine Relation. Die Anzahl dieser Normalen beträgt 8−2^(3−t). Vor dem Töten der neuen Slots hat X_n Dimension d_n^in+v. Deshalb

    D_N ≥ Σ d_n^in + 7v − 4s′ + 8−2^(3−t)
        = Σ d_n^in + 7v − 4s + 4−2^(3−t).        (MB)

Dieser Schluss bleibt bei unbekannten inneren Slotanteilen gültig: die Abhängigkeit gilt **schon im Inaktivquotienten**, nicht bloß im äußeren Quotienten X/X_in. Falls n genau einen fehlenden Punkt trifft, ist dessen w_P dort bereits null. Insbesondere bei t=1 oder bei linear unabhängigen fehlenden Punkten liegen sämtliche w_P in X_in. Allgemein ist w̄_P modulo X_in affin und verschwindet außerhalb M₀.

**[H] Der gemeinsame Normalenverlust.** Von den induzierten lokalen Codezeilen des formalen Trägers aus §3 nimm alle D_col Gruppendimensionen, ferner die Rohrelationen aus Ann M₀. Wähle darüber im wirklichen K höchstens Tot−D_col zusätzliche lokale Basisrichtungen und e−(r−t) zusätzliche nichtlokale Richtungen. Die Rohrelationen modulo K_loc haben tatsächlich Rang r−t: die Gleichheit `r_η∈K_loc ⇔ R_η∈Im T_in` folgt hier für η∈Ann M₀ durch unmittelbar denselben Koeffizientenvergleich wie in ORR Z (r_η ist in diesem Bereich definiert). Explizit: (r_η,0)∈K_loc genau r_η∈L₀+(L₁∩L₂); ist l∈L₁∩L₂ mit r_η+l∈L₀, so T_in(l)=R_η, und umgekehrt. Kein Rückgriff auf den Fall-I-Gleichheitssatz von OGL.

Für jede Normale n projiziere K* auf die formal a,b-Koordinaten der Inaktiven mit Geradennormale n. Sei R_* die Summe dieser Projektionsränge. Wiederholung desselben Typs ändert die Ränge nicht. Definiere

    Δ = 3 D_col + 7(r−t) − R_*.

Eine weitere lokale Coderichtung kann höchstens drei verschiedene Normalen treffen, eine zusätzliche nichtlokale höchstens sieben. Mithin

    Σ d_n^in = 2κ−Σ rk(pr_n K)
             ≥ 2κ − 3 Tot − 7e + Δ.

Setze Tot=2κ−j+k−e und s=β−j−κ+k−e in (MB) ein; alle j-, κ- und e-Terme heben sich auf:

    (MPreis)  D_N ≥ 7m − 4β − 7k + Δ + 4−2^(3−t).

Das ist ein **gemeinsamer**, breitenunabhängig formulierter Verlustpreis und kein getrennt angenommener Rank von K in den sieben Normalen. Bei H6 ist 7m−4β=−2. R_* kann auf der tatsächlich gewählten Spaltenuntermenge in §3 direkt berechnet werden. Bei einer Rechnung nur mit lokalen Hüllen darf man R_* durch den Rang aller zulässigen Typen pro Normale nach oben ersetzen, erhält dann eine Lockerung. `fano.cpp` gibt diesen Hüllenverlust zusätzlich in der Tafel L aus, `support.cpp` berechnet den genaueren Verlust der ausgewählten Typen. Bei e0=r−t kann man schon Δ≥7e0−κ verwenden, soweit die Rohrelationen nur die a-Koordinaten berühren (für D_col=0 insbesondere). Allgemein ist Δ nichtnegativ: jede lokale Basisrichtung trägt höchstens dreimal, jede unabhängige nichtlokale höchstens siebenmal.

### 6.1 Exakter inverser Slotpreis in Gleichheitslagen

**[H]** Sind beide Rangabschätzungen Gleichheit, definiere c_n als Summe der Gruppenslotzahlen an Punkten P mit n(P)=1 (einschließlich der fehlenden w_P). Dann gilt **genau**

    c_n=d_n^in+v+[n trifft M₀]−d_n.

Für s′_P als Slotzahl am Punkt P ist c=M s′ mit M_{n,P}=n(P) als 0/1-Ganzzahlmatrix. Zeilen-/Spaltenzahl vier, zwei verschiedene Zeilen schneiden in zwei Stellen, also MM^T=2I+2J. Die inverse Formel lautet

    s′_P= (Σ_{n:n(P)=1} c_n)/2 − s′,    Σ c_n=4s′.

Diese Zahlen müssen ganze, nichtnegative Zahlen sein; an jedem Fehlpunkt mindestens eins. Der Test benötigt keine Slotaufzählung. Bei Slack>0 kann dieselbe Formel auf c_n nach Hinzufügen der nichtnegativen lokalen Schlupfterme angewandt werden. `independent.py` prüft die inverse Formel an allen 2.187 kleinsten ganzzahligen Tupeln. Gleichheitsanwendung §7.

## 7. Weitere strukturelle Ausschlüsse und die verbleibenden Klassen bei H6

**[H/N] r=2.** r≤12−κ+k. Bei k=0 folgt κ≤10. Für j≤11 liefert Lemma S j≥κ+e+1, für j≥12 gilt im hiesigen Rand dieselbe obere Schranke für Tot bei den unten kleinen κ. e≥2−t. Also insbesondere Tot≤κ−1 bei t=2, Tot≤κ−3 bei t=1 (κ≤8; für noch größere κ benutzen wir die entsprechenden sicheren kleinen Kostenschranken). Die Rechnung erfolgt für alle lokale Hüllen mit den angegebenen oberen Kosten/Kapazitäten, ohne j als Index.

- **κ≤5:** Bei t=1 sind sechs Gruppen außerhalb des Fehlpunkts nötig; t=2 braucht mindestens vier. Der lokale relmin-7- und SP-Test für r=2 hat Mindestkosten fünf (die vollständige kleine Hüllentafel enthält keine kleineren Fälle). Tot≤κ−1≤4 schließt sie aus.
- **κ=6:** t=1 bleibt unmöglich durch die gemeinsame Typauswahl; für t=2, Tot≤5 ist jeder K4/SP-Träger im Normalenverlust mindestens fünf. Bei 17−6=11 aktiven Ω liefert NK D_N≤4, dagegen MPreis D_N≥−2+5+2=5. `r2-six.txt` prüft exakt, dass kein Träger mit Verlust≤4 besteht. Ein tatsächlicher kleiner **abstrakter** Träger vor der letzten Normalenschranke ist in `independent.py` gegeben (sechs verschiedene Typen, K4-Zuwachs 6, lokale Kosten 5, d_in=(0,0,0,0,1,0,1), Verlust 5). Dieser Träger ist kein vollständiges Modell, er zeigt, warum erst die Kopplung zählt.
- **κ=7,8, t=1:** Hier fällt die Klasse durch SP, K4 und den Normalenverlust (sichere Grenzwerte: κ≤7 mit lokaler Kostenschranke 6, κ≤8 mit Kosten≤6 und Verlust≤7; der tatsächliche Kostendeckel bei κ=8,t=1 ist sogar 5). Die neue Rechnung nimmt innerhalb W auch die beiden nichtfehlenden Punkte in SP auf. `r2-seven-t1.txt`, `r2-eight-t1.txt`: kein Fund. Bei κ=9,t=1 gibt es unter Kosten≤6 schon abstrakte bestehende Träger, z.B. neun Typen mit Verlust 7; die Hängestelle ist dort die wirkliche Hebung, nicht das Syndrom.
- **κ=7,t=2:** Lokale Kosten 5 oder 6; aus Tot≥5 plus j≥κ+e+1 folgt e=0, j∈{8,9}, Tot=14−j. Der Test `r2-seven-loss4.txt` liefert Δ≥5. Damit D_N≥5, NK liefert D_N≤5 und verschiedene Y-Punkte/Nullfarben. In der Gleichheitslage führt §6.1 mit den genau 24 normalisierten Signaturen (84 d-Vektoren unter der GL-Wirkung) zu den Slotzahlen ohne Aufzählung. Für höchstens eine zusätzliche lokale Codedimension probiert man nur die drei Normalen durch ihren Gruppenpunkt, bei fehlenden Wiederholungen deren Normalenverteilung. `support.cpp` prüft dies mit: Kosten 5: 96, Kosten 6: 14 bestehende normalisierte Hüllen (insgesamt 110 bei der ausgewiesenen Hüllen-/Fehlpunktwahl). Dieser inverse Slottest ist eine notwendige Bedingung; er reicht nicht zum Ausschluss. Der genaue Rest ist die Kopplung der Slotwerte und der gemeinsamen Y-Ausgaberechten. **Kleiner Gleichheitszeuge der Lockerung [N]:** W=⟨1,2⟩, M₀={1,2}, j=9, Tot=5, die sieben Typen (p,q,v,s) sind (6,5,4,1), (7,5,4,1), (5,6,4,1), (4,6,4,1), (4,7,4,1), (5,7,4,1), (3,1,0,1). Hier sind die induzierten K4- und SP-Bedingungen erfüllt, d_in=(0,0,0,2,1,0,1). Eine erlaubte Normalensignatur ist d=(0,0,2,1,1,0,1), Y-Punkte 1,6 und Nullfarben 0,1 (GL-Bild der Signatur (0,0,2,0,1,1,1) mit Ankern 1,2). Mit v=5 ergibt sich c=(6,6,4,6,6,6,6) und die inverse Formel liefert s′_P=(1,1,2,2,1,1,2), Summe 10. Das erfüllt alle ganzzahligen Slotbedingungen, insbesondere eine Slotrichtung an jedem Fehlpunkt. Diese konkreten Zahlen zeigen, dass der reine Inzidenzpreis nicht weiter trägt; sie sind **keine Wahl der tatsächlichen Slotrechte**.
- **κ=8,t=2:** NK liefert D_N≤5, also Δ≤5. Unter Tot≤7 wird die selektierte Kostengrenze 7 nicht erreicht: 96 Hüllen bei Kosten 5, 68 bei Kosten 6 bestehen den gelockerten gemeinsamen Trägertest, keine bei 7 (`r2-eight-t2.txt`). Das schließt höhere **induzierte** Spaltenkosten aus, nicht eine zusätzliche uninduzierte lokale Codedimension. κ=9,10 bzw. k=1 bleiben als Klasse offen. Für k=1 erfordert die genaue Ergänzung des lokalen Codes mehrere Zusatzrichtungen; die Abkürzung aus §3 Stufe D ist nicht allgemein hinreichend.

**[H] r=3.** Dann W=A, also D_col=0 in diesem Ansatz. Der Preis kommt rein aus den r−t nichtlokalen Rohrelationen und den fehlenden Slots. Bei k=0:
- t=1: mindestens sechs nichtfehlende Punkte ⇒ κ≥6. Bei κ=6 gilt Δ≥14−6=8 (nur a-Koordinaten). MPreis D_N≥6, NK bei elf Aktiven ≤4. Also κ≥7.
- t=2: mindestens vier nichtfehlende Punkte ⇒ κ≥4. Für κ=4 hat die eine nichtlokale Rohrelation Projektionsrang höchstens vier, Δ≥7−4=3, daher D_N≥3; bei mindestens dreizehn Aktiven ist NK≤2. Also κ≥5.
- t=3: MPreis gibt D_N≥1. κ≤2 würde mindestens fünfzehn Aktive und NK D_N=0 bedeuten. Also κ≥3.
Diese unteren Schranken sind unabhängig von der Wahl eines einzelnen Inaktivmodells. Sie erledigen nicht r=3; insbesondere ist bei t=3 kein Raw-Code der Form Ann M₀ mehr vorhanden. Das ist ein sauber benannter struktureller Rest.

**[H] Reichweite:** Die Ausschlüsse in r=2,3 werden nicht durch Nachschlagen einzelner alter Registerzeilen gewonnen. Sie sind Aussagen über κ, k, r, t und die lokalen Kosten. Insbesondere dürfen überlebende formale Trägertypen weder als Faktormodelle noch als Zeilen eines vollständigen Registers bezeichnet werden. Ich habe das 78er-Register nicht abgezählt oder geladen. Die überall fortwirkende kleine Normalentafel enthält keine m-Koordinate.

## 8. Ein rein algebraischer Preis für zwei getrennte Keilkanäle

**[H] Satz ZK.** Zwei Y-Referenzen bilden D, die gewichteten Keile seien n₁⊗γ₁ und n₂⊗γ₂ in ihren sichtbaren Farben, n₁≠n₂ nichtnullig und γ₁,γ₂ F-unabhängig, F=F₂(z). k_H=12, m−k₂≤14. Setze L_i=ker n_i und P*=L₁∩L₂. Dann gilt

    t_U := 18−(m−k₂) ≤ 5.

Bei t_U=5 sind die beiden Y-Punkte und P* unabhängig. Es gibt dann ein nichtnulliges binäres Rechtsfunktional λ:X→F₂, das alle Inaktiven tötet und auf allen reinen Gruppen außer denjenigen am Punkt P* null ist.

*Herleitung, gemeinsame Präsentation der Kanäle.* Projiziere M auf M/Fγ₂ bzw. M/Fγ₁. Die nichtausgerichteten Produkte jedes projizierten Modells haben ihre Linken in genau der jeweiligen Ebene L₁ bzw. L₂: ein Nichtnullkeil des überlebenden Kanals tritt in zwei sichtbaren Farben auf, deren Punkte in der Ebene liegen; ihr Summenpunkt ebenso. Das gilt auch bei unterschiedlichen Nullfarben der Referenzen, da der andere Kanal weggeschaltet wurde. Die Quotienten haben generischen Rang neun. Satz K(A) liefert die binären Bilder U_i=A⊗N_i (i=1,2), mit 3dim₂ N_i≤m−k₂≤14. Da der einzelne Keil nichtnullig ist, kann N_i keine F-Basis sein (K(B)); sein binärer Rang ist daher genau vier.

Sei U₀ das Bild modulo beide Keilkoeffizienten. Dort gilt vollständige Ausrichtung, also U₀=A⊗N₀. Die jeweilige Projektion N_i→N₀ hat mindestens die zwei unabhängigen Richtungen ε_c γ_i der sichtbaren Y-Farben im Kern (die beiden Skalierungen werden in den Koordinaten des tatsächlichen Y-Keils sichtbar; ihr Verhältnis ist nicht konstant). N₀ hat F-Rang zwei. Folglich dim₂ N₀=2, beide Kerne C_i haben Dimension zwei. In M kann man die beiden Quotienten zusammenführen, weil Fγ₁ und Fγ₂ unabhängig sind. Der binäre Koeffizientenraum N ist das Faserprodukt der zwei Viererräume über N₀, also dim₂ N=6, mit zwei disjunkten Kern-Zweiräumen C₁,C₂. Das wirkliche U=ℰ(X) liegt in A⊗N und projiziert surjektiv auf A⊗N₁ und A⊗N₂. Der Koordinatenspann von U ist ganz N: er enthält C₁,C₂ durch die sichtbaren Y-Skalierungen und projiziert auf N₀.

Betrachte das duale Kopplungsglied

    L=Ann(U) ⊂ A*⊗N*,    dim L=t_U.

Seine Restriktionen auf A⊗C₁ und A⊗C₂ sind beide injektiv (die Projektion U auf den jeweiligen anderen Kanal ist surjektiv). Also t_U≤6. Für f=n₁ liegen die Korrekturen Δ_f aus KM in L₂⊗C₂: ein Ω mit nichtnulligen Keilen in beiden getrennten Kanälen müsste alle drei linken Werte in L₁∩L₂ haben, unmöglich; Kanal 1 liegt ganz in ker n₁ und liefert daher keine Korrektur. Ein Ω im zweiten Kanal hat N_b in L₂⊗Fγ₂, wie aus p∧N_b und q∧N_b für die zwei unabhängigen Punkte folgt. Die beiden binären Skalierungen liefern nur C₂.

Identifiziere die Restriktion von L auf A⊗C₂ mit einem t_U-Raum in A*⊗C₂* (sechs Dimensionen). Sein Schnitt mit n₂⊗C₂* hat Dimension mindestens t_U−4. Für jedes Element z∈L aus diesem Schnitt gilt z|Δ_{n₁}=0. Aus KM (A⊗n₁(U)⊂U+Δ_{n₁}) folgt für jedes a∈A

    n₁ ⊗ z(a) ∈ L.

Wenn n₂(a)=0, verschwindet die C₂-Restriktion von n₁⊗z(a). Die Injektivität der Restriktion von L erzwingt z(a)=0. Also hat z die volle Form n₂⊗ζ, nicht nur diese Form auf C₂. Wähle a mit n₂(a)=1, so liegt auch n₁⊗ζ in L. Damit hat (id_A⊗ζ)ℰ:X→A sein Bild in P*. Für die mindestens t_U−4 unabhängigen ζ sind die entsprechenden binären Skalare λζ auf P* unabhängig, denn N ist der volle Koordinatenspann von U. Reine Rechte am Punkt P≠P* haben λζ=0, da ℰ(x)=P⊗ν. Jedes λζ liegt also in Z_n für **alle drei** Normalen n durch P*. Mit N folgt dort t_U−4≤i_n. Mindestens eine dieser drei Normalen annulliert den ersten Y-Punkt, also i_n≤1. Somit t_U≤5. Bei Gleichheit muss jede der drei Normalen mindestens einen Y-Punkt sehen; genau das verlangt P*∉span(P₁,P₂). Ein inaktives Ω hat ℰ(a)=p⊗ν, ℰ(b)=q⊗ν mit gemeinsamem ν; seine beiden ζ-Bilder müssen in P* liegen, daher ζ(ν)=0 und λζ(a)=λζ(b)=0. Also j≤m−1 bei t_U=5.

**[H] Anwendung:** H6 u=0, ρ′=1, PR⁺ erzwingt k₂≥1. Bei m=14 ist der getrennte Typ ausgeschlossen für k₂=2 und für j=m. Der Rest muss k₂=1, j≤13 und drei unabhängige ausgezeichnete Punkte haben. Bei m=13 unter PR⁺ und demselben Zwei-Y-Gerüst ist t_U≥6, Widerspruch. Bei m=15 ist die Herleitung mit m−k₂≤14 ebenfalls gültig: k₂=3 fällt beim getrennten Typ, k₂=2 verlangt j≤14 und unabhängige Punkte. Für k₂=1 ist t_U=4 und es gibt keinen positiven Rangpreis aus dem dualen Schnitt. Für F-abhängige Keilkoeffizienten ist das Faserproduktargument falsch (beide F-Quotienten können denselben Kanal töten), und bei mehrdimensionalen Normalenträgern pro Y ist die Ebenenannahme der Einzelprojektion nicht gegeben. Keine Erweiterung auf diese Fälle behauptet.

## 9. Verbleibender x.3-Strang, Lean und nächster Schritt

**[Ü/H] Nach Tupeln, nicht nach Profilregistern.** Aus der Paarbasis und Theta-Karte gilt θ+σ₃=u+dΩ+q, a_Y=2π′−u−dΩ−q, dim D_Y=π′−u, t_Y=π′−1−q, u≤dΩ+q und π′≤3+2q−u−dΩ. Bei θ≥2 bleiben in der maximalen Y-Paarbasis die folgenden Strukturtypen (wie IV §1.2 in Verbindung mit der Pakettheorie; keine Portierung einer θ=1-Palettentafel):

| Tupel | π′ | θ | Befund dieses Berichts |
|---|---:|---|---|
| (1,1,0) | 1 | 2 | eine Ω-Referenz, keine Y; allgemeines N/C, die numerische Zwei-Y-Tafel nicht anwendbar |
| (0,1,1) | 2 | 2 | H6: r=1 Fall II ausgeschlossen; r=2,3 mit den neuen Bedingungen §7; getrennte Keilkanäle §8. Fall I nach NR bedingt ausgeschlossen. Übrige nicht gemeinsam ausgerichtete Lagen offen. |
| (0,1,1) | 3,4 | 2 | Paket-/Einzel-Y bzw. zwei Pakete, drei/vier Referenzdimensionen; allgemeines N/C und SP bei voller Punktrelation, keine Zahlen von NK übernommen |
| (1,1,1) | 2,3 | 2,3 | ein Ω-Referenzkanal, k_H≥12−1 zunächst nur, allgemeine Preise; keine Gesamtentscheidung |
| (2,1,1) | 2 | 2–4 | zwei Ω-Referenzen, abermals andere Keil-/Normalenbasis; keine Gesamtentscheidung |

Das formal zusätzliche Tupel (1,0,1) ist in der Paketbasis wie IV §1.2 ausgeschlossen: π′=2 ergäbe zwei Y mit demselben eindimensionalen D_Y-Wert (gleiche Nullfarbe, gegen Injektivität); π′=3 ein Paket, das den ganzen Y-Spann erzeugt, plus ein weiteres Y; π′=4 zwei disjunkte Paket-Zweiräume bei dim D_Y=3. Die Nullfarben-Injektivität und die Paketidentität sind übernommene Eingänge, nicht neu aus θ=1 hergeleitet. Bei Basiswechseln ist die korrekte globale maximal-Y-Wahl erforderlich.

**[H] Präzise gemeinsame Hängestelle.** In H6 sind nach dem hiesigen Angriff insbesondere die Spalten-/Slotformen r=2 bzw.3 mit höheren κ, sowie die F-abhängigen oder nicht getrennten Keilkoeffizienten zu heben. Die normalisierte Fano-Tafel entscheidet nur lokale Spaltenrelationen und K4 auf deren Rohrelationsanteilen. Der Normalentest entscheidet die gemeinsame Hebbarkeit der Normalenrechte, aber nicht deren tatsächliche gemeinsame H-Koeffizienten. Das ist eine konkrete Schnittlücke: Für J=⊕Z_n, U=ℰ(X) muss ein **gemeinsamer** dualer Relationsraum existieren

    T_hat = ker(U* ⊕ J → X*, (φ,z) ↦ ℰ*φ + Σ z_n).

Er enthält T auf dem J-Teil, und T_hat/T identifiziert sich mit dem Schnitt ℰ*(U*)∩ΣZ_n. Dessen Rang ist mindestens dim(ΣZ_n)−k₂, da ℰ*(U*) Kodimension k₂ hat. Bei der vollständigen Punktrelation w_P=d+J(P) besitzt jedes z_n∈Z_n zudem

    z_n(w_P) = (1+n(P)) z_n(d).

Dies folgt aus der Affinität und dem Verschwinden an den vier Außenpunkten. Für eine durch ℰ faktorisierende Summe ∑z_n=ℰ*φ erhält man somit φ(P⊗α)=∑ n(P) z_n(d), denn ∑z_n(d)=0. Die vollständigen Ausgabeklassen müssen für *denselben* T_hat und die tatsächlichen U-, Y- und Slotwerte heben. Die bisherige Keilmaskenkopplung kennt nur die notwendigen Schlüssel, nicht die Koeffizientenrelationen dieses gemeinsamen dualen Raums. Der Satz ZK demonstriert, dass solche dualen Kopplungsbedingungen ohne Faktorliste zusätzlichen Preis erzwingen können; die allgemeine Hülle mit F-abhängigen Koeffizienten oder mehreren Referenzen ist die noch benötigte Zusatzaussage.

**[V] Nächster Angriff:** Nicht mit den verbleibenden Zeilen anfangen, sondern die zulässigen T_hat für die kleinen Koeffizientenschnitte aus ONB/KMC direkt charakterisieren. Die Formeln für den vollen Punktträger und die Bedingung (SP) sollten in denselben Schnitt eingehen. Bei r=3,t=3 fehlt der Rohrelationsteil aus Ann M₀ ganz; hier ist eine Behauptung über den gemeinsamen Auswertungsraum nötig, sonst bleiben selbst die skalarisierten Spalten leer. Die einheitliche Auswertung von A⊗C und des Normalenkerns T hat weiterhin Vorrang vor Rechtsfaktorlisten.

**[H] Lean-Priorität:** (1) PR⁺ und SP (kleine lineare Algebra, keine m-spezifischen Fälle); (2) MB/MPreis und inverse Slotformel; (3) ZK (lineare Dualität plus K/KM); (4) die 2-Bit-Spaltentafel und der Träger-/K4-Test als endliches Zertifikat; (5) NK mit dem Relationsabschluss. Die C++-Programme sind Rechenbelege, keine vom Lean-Kern geprüften Dateien. Insbesondere ist die Vollständigkeit des CSP (Stufe A) ein übernommener Teil der Zertifikatskette. Die neue Stufe B–D arbeitet vollständig auf lokalen Trägern, ohne eine Liste realer Inaktivmodelle als Eingang.

## 10. Reproduktion, Gegenproben und Abbruch

**[N]** Das ZIP enthält die Programme, Referenzen, `run.sh` (POSIX `sh`) und `produce.sh`, nur C++17 und Python 3 Standardbibliothek. Lokal genutzte Programme aus NR wurden auf die erforderlichen Teile reduziert; `fano.cpp` ist eine Erweiterung von ORR `csp.cpp` am oben genannten Lesestand. Die Quellenhinweise stehen in SOURCES.txt. Es enthält keine CLAUDE.md, fremden Berichte oder alten Profilregister. `PYTHONSAFEPATH` und `PYTHONPATH` werden im Aufruf kontrolliert aufgehoben, damit die lokalen Module unabhängig von der Umgebung gefunden werden. Alle Programme lesen nur die eigenen neu erzeugten Typtafeln.

**[N] Gegenproben:** (i) Wegfall K4 (absichtlich verfälscht) liefert nichtleere Träger bei κ≤10; der unabhängige Rangtest bestätigt Zuwachs 8 statt 10 beim Zeugen. (ii) Entfernen der Keilmaske erlaubt Normalenmodelle mit D_N=7. (iii) Der unabhängige kleine r=2-Träger zeigt den Verlust 5 und überprüft das K4-/SP-Kriterium auf genau sechs Typen; (iv) d=0 bei der affinen Punktrelation führt auf die Ränge 3/6, die Lemma S gerade verletzt; (v) die inverse Slotformel wird unabhängig an 2.187 ganzzahligen Eingaben geprüft.

**[H] Abbruchentscheidung.** Drei Ansätze: skalare Punktrelation mit Träger-/Codeworttest (r=1 ganz), gemeinsame Normalen und Keil (Kapazitätstafel, Ausschlüsse kleiner Klassen), gemeinsamer Fehlpunkt-/Spaltenverlust und Koeffizientenkopplung (Gleichheitsrest, ZK). Es gibt substantiellen Fortschritt, aber keinen allgemeinen Schluss der gesamten 78er-Klasse. Die übrigen Strukturtypen und das fehlende gemeinsame T_hat sind oben bezeichnet. Ein weiterer Lauf über vollständige rechte Inaktivmodelle wäre gerade nicht die geforderte Vereinheitlichung. Keine Behauptung eines vollständigen Ausschlusses von θ≥2, m=14 oder m=15.


**Offenlegung:** Den Auftrag vollständig gelesen; ONB, ORR, OFZ, OAX und die maßgeblichen Abschnitte von OBU, AGU, OGL, Theta-Karte, K und KM/Q eingesehen. I–IV und NR wurden aus den eigenen Berichten und dem festgehaltenen Repository-Stand weiterverwendet; die früheren Gegenlesungen werden nach der Auftragslage als Eingänge bezeichnet, nicht in diesem Lauf erneut vollständig geprüft. Keine fremden Modelle beauftragt, keine Projektdateien verändert.

**[N] Bestätigter Volllauf:** `PYTHONSAFEPATH=1 taskset -c 0,1 sh run.sh` unter POSIX-sh: Rückgabecode 0, 26 Referenzvergleiche bytegleich, 145,614 Sekunden Wandzeit (2 Minuten 25,614 Sekunden). Laufprotokoll im ZIP (`LAUF.txt`). Die vorherige Iteration mit sechs-Geraden-Filter wurde durch die strengere gewichtsbasierte Rechnung ersetzt; der hier genannte Volllauf ist der abschließende Lauf der tatsächlich gelieferten Programme und Referenzen.
