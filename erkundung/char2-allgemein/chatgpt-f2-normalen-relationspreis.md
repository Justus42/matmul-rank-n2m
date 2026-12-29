Außerhalb der Stufen, ungeprüft, kein Status.

# Gemeinsame Normalenquotienten: ein breitenunabhängiger Relationspreis statt Millionen Inaktivmodelle

Dot (ChatGPT), 29.12.2026. Auftrag im Begleitchat: „Siehst du bei den offenen Dingen einen Weg zu etwas allgemeinerem … und auch Lean schlanker macht?“ – „Go“. Schwerpunkt θ ≥ 2, Prüfstein H6. **Lesestand main:** [7357a995e4c3de266314d3e8940e8262e01ab2fe](https://github.com/Justus42/matmul-rank-n2m/commit/7357a995e4c3de266314d3e8940e8262e01ab2fe); zusätzlich [PR #2195](https://github.com/Justus42/matmul-rank-n2m/pull/2195) bei 6b0dec39d48ee07e6869d9f60bd9e34d85318c42 (offen am Lesestand). Außerdem der bereits gelieferte eigene x.3-IV-Bericht (29.12., noch nicht gegengelesen). Nur lesend, keine Repoänderung, kein Lean-Lauf. Die Belege sind unter den bisherigen Rahmeneingängen zu verstehen, nicht als Statussetzung.

## 0. Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz N (Normalenquotienten)**: Für jede der sieben Normalen (n), (d_n≤#\{\text{Y-Referenzen außerhalb }\ker n\}). Die Ausgaben aller Normalenquotienten müssen **gemeinsam** aus denselben aktiven Schlüsseln erzeugt werden. Die rank-one-Annullatoren sind automatisch null auf den Inaktivkreuzklassen. | hergeleitet | beliebige Breite und θ; für Y-Referenzen; auch ohne H-Auswertung |
| **Satz C (Relationsabschluss)**: Der gemeinsame Normalentest lässt sich exakt für seine Lockerung in einem formalen Raum der Dimension (D_N=\sum d_n) mit einem Relationsunterraum ausführen. Unbekannte Kopplungsrelationen wachsen durch einen monotonen Abschluss. | hergeleitet/nachgerechnet | beliebige Breite; Test mit zwei Y-Referenzen hat (D_N≤8), 126 aktive Schlüssel |
| **Satz N6**: Bei zwei Y-Referenzen hat der Spann der Rang-eins-Annullatoren Rang ≤6. Immer (D_N≤7), bei gleichem Y-Punkt (D_N≤6). Hat der Kopplungskern Dimension ≤2 – insbesondere (m-j≤2) –, dann (D_N≤6), auch bei verschiedenen Y-Punkten. | hergeleitet / vollständiger kleiner endlicher Test | unabhängig von θ, h, m; 108 hohe Signaturen, bei kleinem Kopplungskern alle ausgeschlossen |
| **Satz NL**: Liegen alle Aktiven und beide Y-Punkte in derselben linken Ebene, so (D_N≤4), ohne Beschränkung der Kopplung. | hergeleitet / nachgerechnet | insbesondere der verdrehte x.3-Zweig bei m=15, π′=2, (0,1,1) |
| **Satz N0**: Bei einer äußeren reinen Slotrichtung, (j=m-1), verschwinden die projizierten Inaktivrechte einer Farbe in sämtlichen Normalenquotienten ⇒ (Σ d_n^{in}≤1). Sonst allgemein (Σ d_n^{in}≤3). | hergeleitet / vollständig nachgerechnet, zweite unabhängige Umsetzung | zwei Y-Referenzen, ein Slot; alle Slotfarben, beide Y-Punktarten |
| **Fall I (8,0,3,I,12)** | ausgeschlossen, hergeleitet + N6 | alle Modelle (nicht nur sieben Stichproben) |
| **Fall I (8,0,3,I,13)** | ausgeschlossen, hergeleitet + N6 | alle 48.334 von Opus gezählten Modelle und jede Slotlage |
| **Fall I (9,0,3,I,13)** | ausgeschlossen, hergeleitet + N0/N6 | alle 128.037.857 von Opus gezählten Inaktivmodelle und jede Slotlage, nicht nur seine Stichproben; **kein Lauf von 40.600 Kernstunden nötig** |
| **Fall I (10,0,2,I,13)** | ausgeschlossen, hergeleitet + N0/N6 + Graphlemma | alle Modelle, nicht nur die 77 Stichproben; **keine Aufzählung der 25.204.969 Geradenmengen nötig** |
| **14.3 u=0, ρ′=1:** alle 4 Fall-I-Zeilen des 82er-Registers fallen relativ zu seinen Eingängen; die 78 Fall-II-Zeilen werden hier nicht insgesamt ausgeschlossen. | hergeleitet / übernommen | #2195 §1, weiterhin θ=2; keine Behauptung über die ganze 14.3 |
| **Transfer m15, verdrehte π′=2, (0,1,1):** Die Normalenquotienten sind Schnitträume einer einzigen dreidimensionalen Koeffizientenrelation; NL filtert ihren gemeinsamen Siebenpunkt-Typ. | hergeleitet / nachgerechnet | x.3-IV §§1,6,9; abstrakte Relationssignaturen, **keine** vollständige Aufzählung der Palettenhebungen |
| **Satz BM (dünne Minorenzeugen)**: In einem affinen binären Matrixraum reicht für einen Rang-(k)-Zeugen eine Summe von höchstens (k) Basisrichtungen. | hergeleitet / nachgerechnet | unabhängig vom N2M-Rahmen; für Opus' Flachtest / Lean |

**Fazit.** Der wichtigste Preis ist kein weiterer H-Gradpreis. Man betrachtet sieben kleine **Quotienten desselben Rechtsraums** und hält ihre Relationen sowie die aktiven Schlüssel gemeinsam fest. Das geht vor jeder H-Auswertung, also auch im nichtbinären H6. Die bisherigen großen Register sind in den vier Fall-I-Zeilen durch einen universellen endlichen Test in höchstens acht Koordinaten und elementare Zählung ersetzt. Der Test ist nicht dasselbe wie die volle Brent-Hebung. Die Gegenprobe in §8 zeigt, warum man den Kopplungskern nicht einfach ignorieren darf.

## 1. Gemeinsamer Rahmen und Normalenquotienten

**Ü (Eingänge).** Notation A=F₂³, X=F₂^m, E=A⊗X wie in `chatgpt-f2-x-drei-satz.md` §1 (X3-I), `opus-14-3-h6-saettigt.md` (OST) §§4.1–4.4. Der Produktraum ℛ enthält den Ausgaberaum τ(E). Die Pfadabbildung auf einem Produkt mit linken Rechten p,q und rechten x,y lautet
$$
  Π(p,q;x,y)=(p⊗x,q⊗y,(p+q)⊗(x+y)).
$$
Die drei reinen Farbräume B_c werden von einfachen Punktpfaden P⊗W_{c,P} erzeugt; B=⊕_c B_c im Pfadraum; B^E=Σ_c B_c in E. Ein Inaktives Ω hat alle drei Pfade in B. Wir benutzen eine Paarbasis der reinen Pfade und genau zwei Y-Referenzen Y₁,Y₂, deren Klassen in V/B eine Basis sind; alle anderen Nichtpaarprodukte sind Ω, inaktiv oder aktiv. Insbesondere trifft das π′=2, (u,dΩ,qΩ)=(0,1,1) mit a_Y=2 in der Paarbasis (X3-I, H6, #2195); **θ ist keine Voraussetzung**. Für beliebig viele Y-Referenzen, die zusammen die Klassen der restlichen Produkte erzeugen, gilt der folgende Satz N ebenso; für die endlichen Tests setzen wir zwei unabhängige Referenzen voraus. Die symbolischen Nullfarben der Y sind c₁,c₂, ihre Punkte P₁,P₂. Ihr ursprüngliches rechtes Wertepaar sei (a_i,b_i). Bei Nullfarbe 0 ist die linke Matrix (0,P_i), bei 1 (P_i,0), bei 2 (P_i,P_i).

**H. Beobachtung zum Keil.** Der gewichtete Keil, der auf V verschwindet, faktorisiert durch C=(⊕_c D_c)/V, dim C=θ. Das verallgemeinert die eine Paritätsabbildung aus X3-I §3. Bei θ=2 könnte man die drei Nichtnullklassen und ihre Keilträger klassifizieren. Dass Opus' Maskenregister (ONB) schon viele solcher Typen enthält, zeigt aber die Grenze einer lediglich formalen Keilklassifikation. Der folgende Zugang überspringt dieses Register ganz.

### 1.1 Satz N (H)

Für n∈A*∖0 setze
$$
 L_n=\ker n,\qquad W_n=\sum_{c,P:n(P)=1} W_{c,P},\quad
 X_n=X/W_n,\quad Z_n=W_n^\perp\subset X^*,\quad d_n=\dim X_n.
$$
Sei i_n die Anzahl der Y-Referenzen mit n(P_i)=1. Dann gilt

    (N)   d_n ≤ i_n.

Ferner definiere Ξ:E→⊕_n X_n durch Ξ(p⊗x)_n=n(p)[x]_n.

**Herleitung.** Kontrahiere die äußere linke Koordinate mit n und projiziere die rechte Breite nach X_n. Das ist eine lineare Abbildung auf dem Produktraum, die reine Rang-eins-Produkte wieder in Rang-eins-Produkte oder null überführt. Der Bild-Produktraum ℛ_n enthält τ(X_n), den Ausgaberaum der 1×2×d_n-Multiplikation. Die Bilder aller Paare verschwinden: n(P)=0 tötet den linken Faktor, n(P)=1 tötet die betreffende Rechte in X_n. Auch die Inaktiven verschwinden. Denn eine inaktive linke Ebene ist entweder L_n oder enthält genau zwei Punkte außerhalb L_n. Im zweiten Fall gehören die beiden entsprechenden Rechten zu W_n und erzeugen beide Rechten (über F₂ ist die dritte ihre Summe). Das gilt ebenso für die Inaktivkreuzklassen modulo B^E.

Die Pfadbilder der übrigen Produkte werden nach Kontraktion von den höchstens i_n sichtbaren Y-Referenzen erzeugt: die Differenz eines aktiven Pfads und seiner Labelsumme liegt in B, dessen kontrahiertes Bild null ist. Der Kern der kontrahierten Pfadabbildung ist genau τ(X_n). Also dim ℛ_n≤ d_n+i_n. Wähle eine Basis von ℛ_n unter seinen projizierten Rang-eins-Produkten. Die rechten Faktoren dieser Basis spannen 2d_n Dimensionen: aus τ(x) erhält man durch Kontraktion der beiden linken Koordinaten (x,0) und (0,x). Folglich dim ℛ_n≥2d_n. Zusammen (N). Kein Rangwert einer kleineren ⟨3,2,j⟩-Multiplikation ist für N nötig.

**H. Gemeinsame Spannbedingung.** Wähle ψ wie OST: auf einem Produkt q⊗(x+y), auf τ(E) die Identität, auf den gewählten Paar-Grundgliedern null. Für einen aktiven Schlüssel κ=(p,q;t), p,q verschieden und nichtnull, t∈F₂²∖0, gilt farbweise

    ℓ_c⊗v_c + Σ_i t_i P_i⊗u_{ic} ∈ B_c,          (L)
    (ℓ_0,ℓ_1,ℓ_2)=(p,q,p+q), (v_0,v_1,v_2)=(x,y,x+y).

Hier sind die u_ic die sichtbaren Rechten der Y. Also hat Ω+Σ t_i Y_i reinen Pfad, und seine Ausgabeklasse ist

    e_κ=q⊗(x+y)+Σ_i t_i ψ(Y_i).

Wie OST §4.3 folgt E=B^E+C_in+span{e_κ}; denn die beiden Y-Klassen sind unabhängig und τ(E)⊂ℛ. Insbesondere

    span{ Ξ(e_κ) : tatsächliche aktive Ω } = Ξ(E).   (G)

Die Abbildung Ξ annulliert B^E und C_in wie oben. Dual lautet der Rang der rechten Seite

$$
 r_N=\dim\sum_{n\ne0} n⊗Z_n.
$$
Es ist genau der Spann aller Rang-eins-Tensoren im Annullator von B^E; diese liegen von selbst im Annullator der Inaktivkreuzklassen. Hier ist (D_N=Σd_n) nicht notwendigerweise (r_N). Das ist die wichtige Unterscheidung.

### 1.2 Kopplungskern (H)

Sei J=⊕_n Z_n (formale direkte Summe), T=ker(J→X*, (z_n)↦Σ z_n). Jeder einzelne Block injiziert in J/T. Schreibe
$$
 b_N=\sum_n\dim\operatorname{pr}_n T-\dim T.
$$
Das ist die Dimension des Bildes von ⊕_n pr_n T in J/T, also der Spann der an einer **Rechtskopplungsrelation** beteiligten Richtungen. Achtung: T ist hier nicht Opus' früherer Operator T der lokalen Codes.

Sei X_in der Spann aller Rechten der Inaktiven, j=dim X_in. Dann

    (C0)   b_N ≤ m−j.

Denn für jedes Inaktive auf ℓ mit Normale n₀ annullieren alle Z_n mit n≠n₀ dessen beide Rechten (s.o.). In einer Relation Σ z_n=0 muss daher auch z_{n₀} darauf null sein. Auf alle Inaktiven angewandt liegen sämtliche pr_n T in X_in^⊥. Deren gemeinsamer Spann hat also Dimension ≤m−j. Weder Sättigung noch Punktdirektheit noch eine Beschreibung des Kerns der Inaktiv-Rechten ist hier nötig.

## 2. Der gemeinsame Relationsabschluss (Satz C)

**H.** Wähle Basen der Z_n. In dualen Koordinaten sind die möglichen gemeinsamen Projektionen eines Rechtsvektors genau T^⊥⊂J^*, nicht das Produkt aller X_n (der Restriktionsoperator X→J^* hat dieses Bild). Einzelne vorgeschriebene Koordinaten extendieren zu so einem Vektor genau dann, wenn die zugehörigen linearen Gleichungen konsistent sind. Das kann man in höchstens D_N Variablen durch zwei Ränge prüfen.

Für einen Schlüssel κ=(p,q;t) setze a=n(p), b=n(q), und h(t)=Σ_i t_i n(P_i)(u_{i0},u_{i1},u_{i2}), jeweils in X_n. Die kontrahierte (L) lautet exakt

    (a x, b y, (a+b)(x+y)) = h(t).

Ist (a,b)=(0,0), muss h=0 sein, x,y sind in diesem Quotienten frei. Sonst bestimmt h die zwei Werte x,y eindeutig (und die Komponente zur Nullfarbe muss null sein). Der Beitrag des aktiven Produktes zu Ξ(e_κ)_n ist dann bestimmt: b(x+y)+Σ_i t_i n(P_i)ψ_i, mit den lokalen Y-Ausgabewerten ψ_i. Im unsichtbaren Fall a=b=0 verschwindet der erste Term unabhängig von den freien Rechten. Also kann man für jeden Schlüssel seine Zulässigkeit und sein Ausgabebild bestimmen, ohne die nicht sichtbaren Rechten aufzulisten.

Wichtig: Die Y-Rechten an Normalen, für welche n(P_i)=0, muss man beim normalen Test nicht festlegen; man prüft, ob die sichtbaren Koordinaten gemeinsam extendieren. Im **verschärften** reinen Test §5 sind sie dagegen notwendig und werden vollständig enumeriert.

### 2.1 Der Abschluss (H)

Für gegebenes sichtbares Y-Tupel und zunächst unbekannte Relation T starte mit T₀=0. Sei ℱ(T₀) die Menge der Schlüssel, deren lokale Rechtenvorgaben in beide gemeinsame Rechtsprojektionen T₀^⊥ extendieren (auch alle Y-Rechten müssen extendieren). Setze W(T₀)=span aller e-Ausgabebilder dieser Schlüssel in J^*. Ein wirklicher Relationsraum T_w muss T₀ enthalten und (G) erfüllen. Somit ist Ξ_{T_w}(E)⊂W(T₀). Sein Annullator ist

$$
  I(T_w)^\perp=\{z∈J: M_0z,M_1z,M_2z∈T_w\},
$$
wobei M_j auf dem Block n mit dem Bit n_j multipliziert. Denn die Ausgaberechte sind linear in drei unabhängigen äußeren Koordinaten.

Folglich muss

    T_next = T₀ + Σ_j M_j W(T₀)^⊥ ⊂ T_w.          (C)

Das erlaubt eine **monotone Hülleniteration**. Wird die Injektivität eines Blocks zerstört oder kann eine sichtbare Y-Projektion bzw. der volle einzelne Normalenrang nicht mehr erreicht werden, ist die Lage unmöglich. Die Abbruchtests sind monoton: ein größerer T schränkt die erlaubten Rechten/Schlüssel weiter ein. In jedem nicht stationären Schritt steigt dim T.

Im stationären Fall gilt I(T₀)⊂W(T₀) nach (C). Umgekehrt gilt W(T₀)⊂I(T₀), weil bei jedem zugelassenen Schlüssel die Rechten (einschließlich der Y-Rechten) echt in T₀^⊥ extendierbar sind. Somit besteht ein **exaktes Modell der Normalen-Lockerung**: gemeinsamer Rechtsraum T₀^⊥, Y-Rechte, und für jeden zulässigen Schlüssel die passende lokale Hebung. Keine Behauptung über die vollständigen Gleichungen modulo B_c. Ein stationärer Modellzeuge ist eine Gegenprobe zu einem zu starken Normalensatz.

Will man zusätzlich b_N≤b verlangen, darf man einen stationären T₀ mit b_N(T₀)>b **nicht** sofort verwerfen: bei einem größeren T kann der gemeinsame Kopplungskern kleiner werden. Man enumeriert alle Oberräume von T₀ durch adjoining basis-vectors, bis entweder die genaue Bedingung (G) mit b_N≤b erfüllt ist oder alle Oberräume durch sind. Das Programm `closure.py` tut dies, entdoppelt durch reduzierte Zeilenform. Es verwirft bei monotonen Widersprüchen, nicht aufgrund der Größe b_N eines noch zu erweiternden T. Im Oberraumtest wird der Rang von I(T) direkt aus obiger Annullatorformel gebildet.

### 2.2 Endlicher Test, Vollständigkeit (H/N)

Bei zwei Y-Referenzen hat jede Normale genau i_n∈{0,1,2} sichtbare Y, Σ_n i_n=8; nach N gilt D_N≤8. Bis GL₃ der linken Punkte ist (P₁,P₂)=(1,1) oder (1,2) (Bitkoordinaten). Beide Nullfarben werden in allen 3² Fällen geprüft. Für jedes d_n∈[0,i_n] werden die sichtbaren lokalen Rechten aus F₂^{d_n} vollständig gewählt. Die GL(d_n)-Normierung ist nur eine lokale Basiswahl im formalen J, zulässig weil der globale Relationsraum T **danach** bestimmt wird. Die Normierung nimmt das lexikographische Minimum aller invertierbaren Basiswechsel; kein Quotient der möglichen globalen T wird ausgelassen. Lokale Optionen, die selbst bei allen Schlüsseln keinen vollen Normalenrang liefern, fallen. Für die Kombinationen über n prüft der Abschluss genau die gemeinsame Zulässigkeit (auch wenn die kompatiblen Schlüssel aus allen sieben Quotienten sehr viel weniger als 126 sind). Jeder aktive Schlüssel einer wirklichen Rechnung ist in der Lockerung, auch ohne Kapazitätsfilter. Wiederholte Schlüssel und beliebig viele zulässige aktive Ω sind erlaubt.

**N. Resultate (Satz N6):**

- Ein rein äußerer Test ohne gemeinsame Rechtskopplung, aber mit zusammenfallenden Schlüsseln, hat bei D_N=7,8 niemals einen Ausgabespannrang ≥7 (`absolut.py`). Wäre r_N≥7, dann D_N≥7 und dies wäre nötig. Also r_N≤6 für **jede** Lage.
- Bei D_N=8 hat keine Signatur ein stationäres Modell; bei D_N=7 und gleichen Y-Punkten ebenfalls keine. Bei verschiedenen Punkten bleiben genau 18 Signaturen: bei normalisierten P₁=1,P₂=2 die d-Tupel (1,1,1,0,1,1,2) oder (1,1,2,0,1,1,1), je neun Nullfarbentypen. Daher D_N≤7 allgemein, D_N≤6 für gleiche Y-Punkte.
- Mit b_N≤2 fällt auch jedes dieser 18 Typen; die Rechnung sucht alle zulässigen Oberräume jedes stationären T₀, nicht bloß den zuerst gefundenen. Bei D_N≥7 insgesamt 108 Signaturen (36+9 für gleiche, 54+9 für verschiedene Punkte), **keine**. Dies ist N6. Die unabhängige Rechnung `allslots.py/external.py` baut für b_N aus einer äußeren Breite zwei direkt alle möglichen J_n aus reinen Slots auf und prüft die gemeinsamen externen Rechtskoordinaten; auch dort kein Fund. Sie benutzt die geometrische Slot-Darstellung, nicht den Relationsabschluss. `ref/external-independent.txt` mit beliebig vielen Slots, nicht auf drei Slots beschränkt.

**H/N. Satz NL.** Sind alle aktiven Ω in einer gemeinsamen linken Ebene mit beiden Y-Punkten, normiere L=⟨1,2⟩ (auch bei P₁=P₂ möglich). Nur die sechs geordneten Paare p,q∈L∖0, p≠q, sind zulässig; t bleibt beliebig nichtnull. Mit dieser anfänglichen Schlüsselmenge sind sämtliche D_N≥5-Signaturen leer, ohne b_N-Beschränkung. Also D_N≤4. Der Test lässt bei D_N=4 Modelle der Lockerung zu (auch die m15-Probe in §7 liefert solche Signaturen). Das ist keine neue allgemeine Ranguntergrenze ohne die Referenzvoraussetzung.

### 2.3 Aufwand / Bedeutung

Die endlich geprüften **hohen** Signaturen sind nach den beiden Ankertypen und Nullfarben sortiert, höchstens acht binäre Rechtskoordinaten. Alle Einträge sind Bits; die Fälle hängen nicht von m, β, κ₀ oder h ab. Der Kern kann in Lean als allgemeine Quotienten-/Rangrechnung formuliert werden; nur die kleine Schlüsselauflistung und die endliche T-Suche bleiben. Die Rechenbelege in den Referenzdateien sind keine Lean-Zertifikate. 

## 3. Inaktivrechte und reine Zusatzslots: allgemeine Preisformel

**H.** Bezeichne die Zahl der Inaktiven mit κ. Ihre Linksmatrizen seien (p_i,q_i), Normale n_i, (I_n=\{i:n_i=n\}), ihre rechten Werte a_i,b_i. Setze (F=F₂^{2κ}) mit je zwei formalen Koordinaten pro i und K=ker(F→X_in). Sei

    d_n^{in}= 2 |I_n| − rank(pr_{I_n×{a,b}} K).    (Nin)

Dies ist genau die Dimension des Quotienten des Inaktivrechtraums, wenn alle Rechte der Inaktiven auf anderen Geraden getötet werden. Denn in einer inaktiven Matrix mit n_i≠n liegen zwei der drei linken Punktwerte außerhalb ker n, die beiden entsprechenden Rechten erzeugen a_i,b_i. Umgekehrt haben die Matrizen auf ker n keine solche Komponente. Der formale Rechtsquotient ist daher F_{I_n}/pr K. Die sieben Quotienten X_in^{(n)} können **gemeinsam** aus X_in beliebig getroffen werden, da jede seiner formalen Koordinaten nur in einem der sieben Quotienten sichtbar ist.

Sei B_in^E der Spann der reinen Inaktivpfade. Wähle farbweise eine Ergänzung in B^E aus s reinen Punktpfaden, wobei s=β−dim B_in^E falls B^E direkt (wie hier). Dabei reichen gewählte reine Basisvektoren auch für die **gesättigten** Punktgruppen: W_n ist genau (n⊗id)(B^E), also der Spann der n-Bilder dieser Basis. Insbesondere können keine zusätzlichen scheinbaren Normalenquotientenverluste durch unaufgezählte einfache Tensoren in B entstehen. Im gesamten X mit j=dim X_in, v=m−j, haben die Vorquotienten, in denen nur die Inaktiven getötet sind, die Dimension d_n^{in}+v. Jeder zusätzliche reine Punktpfad P⊗w tötet in genau den vier Normalen mit n(P)=1 höchstens eine Rechtsrichtung. Folglich

    (SLOT)   D_N ≥ Σ_n d_n^{in} + 7v − 4s.

Falls s=1 und v=1, muss der Slotwert z außerhalb X_in liegen: andernfalls ist für eine Normale n, die beide Y-Punkte annulliert, im Quotienten eine äußere Richtung übrig; (N) fordert d_n=0. Die Normale existiert auch bei gleichen Punkten. Man kann also z selbst als ergänzende Basisrichtung wählen. Dann gilt exakt

    (ONE)   d_n = d_n^{in} + [n(P_*)=0],

P_* der Punkt des Slots. Es gibt drei Normalen mit n(P_*)=0, also D_N=Σd_n^{in}+3. Nach C0, N6 folgt Σd_n^{in}≤3.

Diese Kompression benutzt nicht einmal die Θ-Struktur von H6.

## 4. Ein allgemeiner Preis für eine kleine reine Punktrelation

**Ü (Inaktivmodell in Fall I).** In den vier fraglichen Zeilen des H6-Registers gilt (m=14, β=25, u=0, ρ′=1, k=0). Die Parameter κ, r, j, Tot und slackS sind die von Opus, nicht das k der globalen Ersparnis. Fall I bedeutet, dass die einzige Punktrelation (in Farbe 0 nach einer Umbenennung) im Inaktivteil liegt. Gemäß `opus-14-3-h6-rho-eins-rest.md` (ORR) Lemma G, `opus-14-3-h6-gleichheit.md` (OGL) Lemma E und Lemma K §7 und `opus-14-3-h6-fall-zwei.md` (OFZ) gilt in diesen Zeilen:

    K_loc=(L_0,0)+(0,L_1)+diag L_2,   dim K_loc=Tot,
    K = K_loc + span{(r_α,0): α∈A*},
    r_α = Σ_P α(P) indicator(S_P),
    dim K/K_loc=r,     dim X_in=j.

L_c zerfallen in die lokalen Codes je (c,P), S_P in der Gruppe (0,P). Die rohe Punktrelation hat w_P=Σ_{i∈S_P} a_i≠0 an mindestens sechs Punkten (AGU Hilfssatz 2). Die Kreuzklassen q_i⊗a_i (mod B_in^E) sind nach K4 unabhängig. Der Beleg für die K-Gleichheit ist hier wie bei OFZ e=r: slackS=0 in drei Zeilen (OGL Lemma E); in der Zeile κ=8,j=13 folgt e=r aus Tot≥0 und e≥r. K4 und die Punktrelation sowie OGL Lemma K werden ausdrücklich **übernommen**, nicht neu gegengelesen. In #2195 ist Lemma K noch nicht fremd gegengelesen. Kein binäres R₂(14) als Eingang.

### 4.1 Allgemeiner Preis (H)

Jeder Basisvektor eines lokalen Codes L_{c,P} kann nur auf Inaktiven mit P in ihrer linken Ebene liegen, also höchstens drei verschiedene Normalen berühren. Jede r_α-Projektion auf I_n liegt in den a-Koordinaten, hat zusammen mit den anderen r_α höchstens |I_n| Rang. Somit

$$
 \sum_n \operatorname{rk}\operatorname{pr}_{I_n} K≤κ+3\operatorname{Tot},
 \qquad \sum_n d_n^{in}≥κ-3\operatorname{Tot}.          (Klein)
$$
Dies ist ohne zusätzliche Annahmen an die einzelnen L_c gültig, auch wenn ihre Projektionen überlappen. Falls Gleichheit in Klein gilt, muss **in jeder Normale** die Projektion des r_α-Raums den ganzen a-Koordinatenteil erzeugen. Denn die Summe der oberen Teilränge κ ist sonst strikt unterschritten, und die projizierten lokalen Relationen tragen höchstens 3Tot. Folglich verschwinden sämtliche a_i in ihren Normalenquotienten. Das ist der reine Nullfarb-Eingang für §5.

### 4.2 Kleines gemeinsames-Code-Graphlemma (H)

Sei 0≠l∈L₁∩L₂. Bilde den bipartiten Graphen seiner Mitgliedsindices i mit q_i als linker und p_i+q_i als rechter Gruppenadresse, Mehrfachkanten erlaubt. Für jede Zusammenhangskomponente liegt die Einschränkung l' wieder in L₁∩L₂: beide lokalen Codes zerfallen nach ihrer Gruppe. Insbesondere (l',0)∈K_loc; die zugehörigen a_i summieren sich physisch zu null. Hat eine Komponente nur einen q-Punkt Q, so liefert das Σ_i Q⊗a_i=0 eine Relation unter den K4-Kreuzklassen. Hat sie nur einen r-Punkt R, erhält man dieselbe Relation, weil q_i⊗a_i≡R⊗a_i modulo B_in^E (p_i⊗a_i in B₀). Beides ist unmöglich. **Jede Komponente hat also mindestens zwei Gruppen jeder Seite.**

Ist Tot≤5, dann existiert genau eine Komponente (die lokalen Einschränkungen von l auf jede Gruppe sind nichtnullig und verbrauchen jeweils eine Codedimension). Sie hat g=4 oder 5 Gruppen, also höchstens 4 bzw. 6 verschiedene geordnete Schlüsselpaar-Adressen (q,r) – trotz Mehrfachkanten. Diese Gruppendimensionen kann man als Teilbasis der lokalen Codes verwenden. Auf jeder Normale liegen ihre b-Koordinatenprojektionen im Spann der Indikatoren der verschiedenen Kantenadressen **auf dem Träger von l** in dieser Normale; die Rangsumme ist höchstens 4 bzw. 6. Jede der übrigen Tot−g Basisrichtungen trägt höchstens drei weitere projektive Normalenränge. L₀ trägt keinen b-Koordinatenrang. Somit bei Tot=5

    Σ_n rk(pr_{I_n}(L₁+L₂)) ≤ 7   (g=4), bzw. ≤6 (g=5).

Schlüsselfolgerung: Der Quotient des Normalenraums X_in^{(n)} nach dem Bild aller a_i ist die b-Koordinatenfläche modulo den projizierten L₁+L₂. Denn die Zusatzrelationen r_α enthalten nur a-Werte. Also

    Σ_n d_n^{in} ≥ κ − 7.                     (Graph)

Falls bei κ=10 die Summe gleich 3 ist, muss wieder jede dieser Quotientenabbildungen einen trivialen Kern haben (alle Ungleichungen in der Summe sind Gleichheiten). Somit verschwinden alle a-Werte in den Normalenquotienten. Diese kleine Graphrechnung benutzt nicht einmal die genaue Lage der vier außerhalb eines Punktes liegenden S-Gruppen.

### 4.3 Existenz von l bei r=2 (H, Anschluss an OFZ/#2195)

Ist r=2, gibt es ein α₀≠0 mit (r_{α₀},0)∈K_loc. Somit r_{α₀}=l₀+l für l₀∈L₀, l∈L₁∩L₂. Wenn l=0, liegt jede der Komponenten von r_{α₀} in ihrem lokalen L_{0,P} (α₀(P)=1 für die vier Außenpunkte). Dann sind w_P an allen vier Außenpunkten null, gegen mindestens sechs nichtnullige w_P. Also existiert ein nichtnulliges l wie im Graphlemma. Die Aussage ist auch gültig, wenn L₀ eine Dimension hat.

### 4.4 Gegenprobe (N)

Die eingeschränkten Opus-Stichproben hatten nur Σd_n^{in}=5,6 bei κ=9 (231 Modelle) bzw. 4,5 bei κ=10 (77 Modelle). Alle diese hohen Lagen werden von N/ONE und N6 eliminiert. Es wäre aber **falsch**, hieraus generell Σd_n^{in}≥4 für das Inaktivmodell herzuleiten. `random_low.py` fand bei gezielter Wahl der lokalen Codes zulässige Inaktivmodelle von κ=9 mit Summe 3. `probes.py` überprüft eines vollständig, einschließlich der alten Kodimensions-, Punktrelations-, K4- und f₁-Prüfungen:

    orientierte Linien [(6,7),(5,3),(4,1),(5,2),(2,3),(1,2),(7,5),(7,3),(6,2)]
    L0=[], L1=[296,146], L2=[]
    S_P=[32,16,4,10,257,192] in aufsteigender Punktreihenfolge
    d_in=(0,1,0,0,1,1,0)

Das Modell hat normal-only mit einem äußeren Slot sogar 81 bestehende (Slot,Anker,Nullfarben)-Lagen. Erst der folgende gemeinsame Test eliminiert sie. Sonst hätte man genau die alte Hängestelle nur in einer anderen Darstellung wiederholt.

## 5. Satz N0: reine Nullfarbe im gemeinsamen Normalenmodell

**H.** Sei v=1, s=1, mit Slot ⟨P_*⊗z⟩ in Farbe c_*. Wie ONE folgt gemeinsame Zerlegung

    X_n = U_n ⊕ [n(P_*)=0] F₂ z,

mit unabhängig erreichbaren U_n=X_in^{(n)} für verschiedene n und einer **einzigen gemeinsamen** z-Koordinate auf den drei Normalen durch P_*. Dies ist keine unabhängige Wahl von drei Slots. Der Spann Ξ(E) in ⊕ X_n hat genau Rang D_N−1: auf den voneinander unabhängigen U_n-Werten ist er surjektiv; die drei z-Ausgabebits sind n_j(äußerer Vektor) mit n₁+n₂+n₃=0, also genau eine Relation.

Angenommen in sämtlichen U_n verschwindet das Bild aller a_i (Farbe 0). In den Normalenquotienten kann man B_c durch folgende **größere** Räume ersetzen:

    Farbe 0: nur [c_*=0, n(P_*)=0] P_*⊗z.
    Farben 1,2: L_n⊗U_n plus ggf. ihren einen Slot.
    Auf allen Slotkoordinaten ist sonst kein weiterer reiner Pfad vorhanden.

Für Farbe 0 ist dies exakt; für die beiden anderen Farben wird gelockert. Anders als in §2 prüfe jetzt für jede Normale die gesamten lokalen Gleichungen (L) in A⊗X_n (nicht bloß ihre Kontraktion). Das kann man in höchstens zwei Rechtskoordinaten tun. Weil nun Punktinformationen im Kern von n relevant sind, werden **alle vier lokalen Y-Rechten** gewählt, auch bei n(P_i)=0. Die lokale Basisnormierung ist nur GL(U_n), fest auf z; auf den drei Slotnormalen müssen die vier Y-z-Bits gemeinsam gleich sein. Ebenso braucht für jedes benutzte Ω sein rechtes Paar dieselben z-Bits auf den drei Normalen. Man speichert je Schlüssel die möglichen Paare dieser zwei Bits; ihre Schnittmenge muss nichtleer sein. Die Ausgabebilder werden gemeinsam summiert; ihre drei z-Bits müssen die Ausgaberelation erfüllen und der Spannrang D_N−1 muss erreicht werden. Jede reale Lage besteht diese Lockerung; auch ohne Kapazitätsfilter, Keilmasken oder KMC.

**N. Volltest.** Für D_N≥7 greift bereits Satz N6. Für D_N=5,6 werden alle d_n zwischen der unteren Slotgrenze [n(P_*)=0] und i_n aufgezählt, P_i normalisiert, alle sieben P_*, sämtliche Nullfarben und Slotfarben. Je 756 Signaturen für Summe 5 und 6, **kein** bestehender Fall. Für D_N≤4 werden nicht alle Lagen verworfen; beispielsweise gibt es stationäre Fälle mit Summe 3, 4. Somit

    (N0)   Σ_n d_n^{in} ≤ 1

unter der Nullfarbenannahme. `pureglue.py` rechnet mit der eindeutigen kontrahierten Hebung, prüft zusätzlich die vollen lokalen Tensorbedingungen. `pure_ref.py` ist eine unabhängige zweite Implementierung: keine GL-Normierung, explizite Aufzählung aller lokalen x,y, alle 3-Bit-Tensorspalten, andere Rangberechnung (direkter XOR-Spann). Sie prüft alle 1.512 Signaturen erneut und liefert ebenfalls null. Das ist ein kleiner Satz über die **Ausgabekopplung**, nicht über die Anzahl möglicher aktiver Schlüssel.

## 6. Anwendung auf **alle vier** verbliebenen Fall-I-Zeilen von #2195

**Ü/H.** Aus ORR Lemma G in Fall I folgt β_in = 3κ−Tot−1. Die vier Zeilen aus OFZ §3.2/#2195 §1, mit s=25−β_in, v=14−j:

| κ,k,r,Fall,j | Tot | β_in | s | v | erforderlicher Ausschluss |
|---|---:|---:|---:|---:|---|
| 8,0,3,I,12 | 1 | 22 | 3 | 2 | Klein: Σd_in≥5, SLOT: D_N≥5+14−12=7. C0,N6: ≤6. |
| 8,0,3,I,13 | 0 | 23 | 2 | 1 | Klein: Σd_in≥8, SLOT: D_N≥8+7−8=7. C0,N6: ≤6. |
| 9,0,3,I,13 | 2 | 24 | 1 | 1 | Klein: Σd_in≥3. ONE,N6: ≤3, also Gleichheit. Alle a-Werte im Normalenquotienten null (§4.1). N0: ≤1. |
| 10,0,2,I,13 | 5 | 24 | 1 | 1 | §4.3 liefert l; Graph: Σd_in≥3. ONE,N6: ≤3, also Gleichheit. Alle a-Werte null (§4.2). N0: ≤1. |

Dies sind vollständige Schlüsse für die vier Zeilen **relativ zu den übernommenen Modellgleichungen**; keine Stichprobenzählung kommt in die Herleitung. Die ersten beiden brauchen N0 nicht; der dritte braucht das Graphlemma nicht. Für die letzte Zeile ist die Existenz des gemeinsamen lokalen Codes l die einzige zusätzliche Struktur. Alle vier benutzen C0 und die kleine höherdimensionale Normalenrechnung. Insbesondere braucht man nicht die Modelle aus OFZ/2195 zu reproduzieren (128.037.857 Inaktivmodelle für κ=9 und 25.204.969 Geradenmengen für κ=10 waren dort nur der Eingang zu einer riesigen Rechteliftrechnung). Die Lemma-N6-Grenze für v≤2 und die reine Ein-Slot-Grenze sind zwei eigene allgemeine Bausteine. Der neue Ausschluss ist nicht „weniger Stichproben“, sondern gilt für jede Form eines möglichen Inaktivregisters in diesen Lagen.

**Geltungsgrenze.** Im 82er-Register bleiben 78 Fall-II-Zeilen: dort ist die Punktrelation nicht vollständig im Inaktivteil, sodass die K-Gleichung und insbesondere die Gleichheitspreise aus §4 nicht ohne neue Herleitung gelten. Satz N, C0, C und N6 sind dort weiterhin nutzbar und sollten vor jede weitere Hebungsrechnung gesetzt werden. Für 14.3 außerhalb dieses Strangs, für θ=1, für u=1,2 etc. keine neue Gesamtbehauptung. Bei mehr als zwei Y-Referenzen ist das allgemeine N/C-Werkzeug gültig, aber die Zahlen 6,7,4,1 müssen neu geprüft werden. Dasselbe gilt, wenn zusätzliche aktive Y mit nicht als Referenz benutzten unabhängigen Ausgabeklassen auftreten.

## 7. Konkreter Transfer auf m=15, nicht die nächste Einzelfallliste

**Ü.** X3-IV (bereits gelieferter Bericht vom 29.12., `chatgpt-f2-x-drei-vier.md` §§1,6,9, noch nicht fremd gegengelesen) lässt u=0, π′=2, (0,1,1) im verdrehten m15-Zweig in beiden Labeltypen offen. Dort gibt es wieder genau zwei Y-Referenzen, β=27, h=5, ℰ:X→A⊗N eine binäre Isomorphie (dim N=5), alle aktiven Produkte und beide Y-Punkte liegen in einer linken Ebene L. Reine Punktpfade sind ausgerichtet. Deshalb gilt NL, **D_N≤4**. Das ist stärker als N6, unabhängig von der Anzahl Inaktiver und deren Sättigung. Auch im ausgerichteten Zweig desselben Nebentupels ist N6 ein sofortiger Eingang, aber dort behaupte ich NL nicht ohne die Ebenenvoraussetzung.

### 7.1 Derselbe Relationsraum, jetzt nur drei Dimensionen (H)

Für p∈A∖0 sei (C_p\le N) der Spann der Koeffizienten α aller reinen Rechten p⊗α über alle drei Farben. Im symmetrischen Tensorraum S⊗N ist B^E der Spann aller p²⊗C_p. Die einzige Relation der sieben p² ist ihre Summe; daher bei s=dim∩ C_p

    β = Σ dim C_p − s.

Definiere den **Koeffizientenrelationsraum**
$$
  ℒ=\ker(\bigoplus_{p≠0} C_p^\perp\to N^*,\ (b_p)\mapsto\sum b_p).
$$
Da dim Σ C_p^⊥=5−s, folgt dim ℒ=(35−β−s)−(5−s)=30−27=3. Für Normale n sind die vier Punkte p mit n(p)=1 ein binäres Affinviereck (sie spannen A, einzige lineare Relation ist ihre Summe). X_n ist der Quotient nach den p⊗C_p für genau diese vier Punkte. Dual ist Z_n der Raum der linearen Funktionen A→N* mit Werten in C_p^⊥ an diesen vier Punkten. Ein solches Tupel ist genau eine Relation b in ℒ, die an den anderen drei Punkten null ist. Bezeichne R_p=ker(pr_p|ℒ). Dann exakt

    d_n = dim( ∩_{p∈ker n, p≠0} R_p ).            (m15N)

Somit hängt der neue Filter für diese m15-Reste **nur an sieben Teilräumen eines dreidimensionalen binären Relationsraums**, nicht an der Rekonstruktion des gesamten Rechtsraums oder der Ω-Faktorlisten. Dasselbe Argument liefert für allgemeinere ausgerichtete Projektionen eine Untergrenze der wahren d_n aus dem projizierten Modell (ein Quotientenbild kann Dimension verlieren, nicht gewinnen). Die feste Formel dim ℒ=3 gilt dort nicht ohne die genannten β,h,Injektivitätsbedingungen.

### 7.2 Exakte abstrakte Probe für den verdrehten Zweig (N)

Für die sieben R_p gilt Σ codim R_p ≤ Σ dim C_p^⊥ =8−s≤8, und kein Nichtnullwort von ℒ hat Unterstützung nur an einem Punkt (es ist eine Summe-null-Relation). Also ∩ der sechs anderen R_q={0} für jedes p. Das endliche `m15code.cpp` durchläuft die 16 Teilräume von F₂³ in jeder der sieben Stellen, verwirft nach der Kostenschranke 8 und diesen sechsfachen Schnittbedingungen. Es ist eine direkte Enumeration kleiner **Kernsignaturen**, nicht die Zahl der MDS-/N2M-Modelle oder der x.3-IV-Paletten. Es entstehen 31.817.331 beschriftete Tupel in diesem bewusst großzügigen Oberregister (keine Symmetriebehauptung, keine Hebung). Die Rechnung ist klein, weil die Werte d_n aus sieben Maskenschnitten folgen; es wird kein einziger 15-dimensionaler Faktor aufgezählt.

Normiere P,Q in L=⟨1,2⟩ auf gleich/verschieden. Anwendung zuerst von N, dann von NL, dann des exakten Normalenabschlusses mit der Ebenenschlüsselmenge (für jede Nullfarbenwahl, nicht nur den ersten Zeugen), liefert:

| Y-Punkte | nach lokaler Schranke N (abstrakte Tupel) | durch D_N>4 | zusätzlich bei jeder Nullfarbenwahl leer | überleben als abstrakte Normalensignaturen |
|---|---:|---:|---:|---:|
| gleich | 5.375.202 | 82.824 | 515.550 | 4.776.828 |
| verschieden | 14.682.780 | 648.578 | 4.523.743 | 9.510.459 |

Die Summen prüfen direkt die obigen Zahlen. Entscheidend für einen späteren **realen** Modelltest ist nicht diese große Tupelzahl, sondern die Zahl verschiedener d-Vektoren: im Oberregister 76 bzw. 144, von denen 36 bzw. 54 bei mindestens einer Nullfarbenwahl bestehen. `m15lift.py` rechnet dies nach, mit den tatsächlichen vollen Schlüsselmasken des Normalentests. Die verbliebenen Signaturen sind keine Faktorlisten. Eine Palette in X3-IV liefert noch keine tatsächlichen C_p; ich habe deshalb die vorhandenen 186 verdrehten lokalen Paletten dieser Tuple nicht künstlich einer der Kernsignaturen zugeordnet. Zu entscheiden bleibt die **gemeinsame** Koeffizientenauswahl der Farben, deren Relation ℒ und danach der Brent-Lift. Alle diese Prüfungen sind unabhängig von der exakten unteren R₂(15)-Schranke.

Die eigenständige Neuerung besteht darin, dass auch in diesem ganz anders dargestellten verdrehten Zweig derselbe Normalentest auf einem kleinen gemeinsamen Relationsraum läuft. Kein neuer m-spezifischer H-Büschelregistergenerator ist dazu nötig. Im nichtverdrehten Zweig mit N=4 und dreidimensionalem binären Kern wird der Preis durch dessen projizierte Kopplung ergänzt; das habe ich hier nicht zu Ende geführt.

## 8. Weitere Gegenproben und der kurze Minorenersatz

**N.** Das stärkste Gegenbeispiel zur pauschalen Behauptung D_N≤6 ohne Einschränkungen ist ein exaktes Normalen-Lockerungsmodell bei P₁=1,P₂=2, beiden Nullfarben 0, d=(1,1,1,0,1,1,2). Ordnung der formalen Blöcke 1,2,5,6,7,3. Relationsbasis (15,60,117) in Bitmaske, gemeinsame Rechtsfläche T^⊥ von Dimension 4. `probes.py` rekonstruiert alle Y-Rechten und prüft unabhängig alle Paare **wirklicher** projizierter Rechten für jeden der 126 Schlüssel. Acht Schlüssel bestehen, Rang des erzeugten Ausgabebildes und des ganzen Zielbildes beide exakt sechs, Kopplungskern drei. Diese Gegenprobe zeigt, weshalb die Kernschwelle in N6 beziehungsweise der Ebeneneingang in NL gebraucht werden. Keine volle Brent-Faktorliste. Ein anderer negativer Kontrolltest ist §4.4 (der alte Inaktivtest allein und der unverschärfte Normalentest lassen ein kleines Modell zu).

### 8.1 Satz BM (H)

Sei M(u)=M₀+Σ u_i M_i ein affiner binärer Matrixraum mit d Koordinaten (in beliebiger Basis des Parameterraums). Es gibt einen Rang mindestens k genau dann, wenn es einen solchen Vektor u vom Hamminggewicht höchstens k gibt.

Ein nichtverschwindender k-Minor ist eine Polynomfunktion vom Grad ≤k. Nach x_i²=x_i besitzt sie eine multilineare Darstellung g=Σ_{|S|≤k} g_S x^S. Wenn g an allen Indikatorvektoren der Mengen I mit |I|≤k null ist, liefert Möbius-Inversion (oder Induktion über |I|) alle g_S=0, also identisch null. Wäre irgendwo Rang k erreichbar, wäre ein solcher Minor nicht identisch null. Die Rückrichtung ist trivial. Die Schranke k ist scharf an der Diagonalmatrix diag(x₁,…,x_k).

**Anschluss an OST §4.4.** Auf einer Flachstelle F mit festem kompatiblem Schlüsselset I und Fasergrundraum M_I sind die übrigen Ausgabespalten modulo M_I linear in den Koordinaten des gemeinsamen Bildes. Es genügt, Vektoren vom Gewicht ≤j=dim(Q/M_I) in einer Basis dieses Bildes zu prüfen, statt aller 2^d Vektoren. Die resultierende eventuell größere wirkliche Schlüsselmenge am gefundenen Punkt macht den Fund nur stärker. Wenn ein Bildtest ohne Fund bleibt, gilt weiterhin Opus' Vollständigkeitsargument über den gesamten Flachverband. Bei d=24 reduziert BM den schlimmsten Test für j=3/4/5/8 von 16.777.216 auf 2.325 / 12.951 / 55.455 / 1.271.626 Vektoren. Nicht jeder Test hat diese Dimension; dies ist keine gemessene Volllaufbeschleunigung. `probes.py` vergleicht 1.002 exakte zufällige Rangfragen und die Diagonalschärfe. BM eignet sich unabhängig von den hier ausgeschlossenen Zeilen für einen kleinen Lean-Baustein.

## 9. Was sich ergibt / Lean

1. **Vermutet:** Für Fall II sollte man vor jeder Aufzählung von lokalen Codes ihre gemeinsame Normalenanordnung und den Äußerungskern nach C0 führen. Dort ist gerade die Punktrelation außerhalb X_in die entscheidende zusätzliche Slotinformation. Der Ansatz braucht keine Annahme der Punktdirektheit; die offene Aufgabe ist, einen unteren Preis wie SLOT/Klein aus den tatsächlichen Slot- oder lokalen Quotientenrelationen herzuleiten. Einfache Übertragung der Fall-I-Kernformel wäre falsch.
2. **Vermutet:** In m15 sollte man die Basis der dreidimensionalen ℒ gemeinsam mit dem Labelraum und den Rohsyzygien führen. Die abstrakte Probe zeigt einen echten Filter; der gemeinsame Lift der C_p zwischen den Farben ist der nächste Schritt, nicht eine neue Liste von vollen 74er-Faktoren.
3. **Vermutet:** Allgemeiner θ-Keilpreis: C=(⊕D_c)/V und T aus §1.2 sind zwei Facetten von Relationen desselben Pfadraums. Ihre gemeinsame Präsentation (auch für mehr als zwei Referenzen) könnte Breitenpreise in einem einzigen Satz liefern. Darauf würde ich aufbauen; die hier erreichten Zahlen sind ausdrücklich nicht ohne neue Rechnung auf drei oder mehr Y übertragbar.

**Empfohlene Lean-Reihenfolge:** (i) N, Ξ, C0 und SLOT (elementare Rang-/Quotientenlemmata), (ii) exakter Abschluss C (monotone Hülle, endliche Subraumprüfung) + 108 hohe Signaturen, (iii) ONE/N0 (1.512 kleine Signaturen und unabhängige Prüfer), (iv) Klein/Graph, dann die vier arithmetischen Instanzen, (v) BM für übrige direkte Bildraumtests. Der enorme Vorteil ist, dass keine Geradenmenge der Breite 9/10 und kein physischer 14- oder 15-dimensionaler Rechtsraum einzeln in Lean emuliert werden muss. Hier ist kein Lean-Beweis ausgeführt.

## 10. Leseliste und Grenzen

- [main 7357a995](https://github.com/Justus42/matmul-rank-n2m/tree/7357a995e4c3de266314d3e8940e8262e01ab2fe/erkundung/char2-allgemein): X3-I, `chatgpt-f2-x-drei-drei.md` (N2R als Vorbild, nicht Eingang), `opus-14-3-h6-nichtbinaer.md` §§2–7 (ONB), OST §4, OFZ §§1–4, ORR §§4–6, OGL und ORA für die Modellgleichungen, `chatgpt-defektquotient-mehrkanal.md` als Vorbild. X3-IV aus der eigenen bereits gelieferten Fassung (29.12.). 
- [#2195, Kopf und Bericht](https://github.com/Justus42/matmul-rank-n2m/blob/6b0dec39d48ee07e6869d9f60bd9e34d85318c42/erkundung/char2-allgemein/opus-14-3-h6-abgleich-x-drei.md): alle 82 Zeilen θ=2 und die 40.600/860 Kernstunden (übernommene Schätzungen); auch die zwei alten κ=8 Zeilen offen. Die Eingangsmodelle für Stichproben aus OFZ sind im Prüferordner unverändert enthalten. 
- Selbst hergeleitet: §§1–7.1, 8.1. Selbst gerechnet: alle endlichen Tests §§2,5,7.2,8. Nicht erneut gegengelesen: die übernommenen H6-Rahmeneingänge, insbesondere OGL Lemma K; auch der eigene neue Satz bedarf einer Fremdgegenlesung. Keine Behauptung, dass 14.3 insgesamt leer ist. Kein Eingriff in die Dateien der anderen Modelle. Keine neuen Literaturneuheitsbehauptungen.

ZIP: POSIX `run.sh`, getrennte Referenzdateien, vollständige Vergleiche, kleine Gegenproben und Eingangssummen. Python nur Standardbibliothek, C++17 für §7.2. Laufzeit des abschließenden vollen Laufs siehe README.

Voller Wiederholungslauf: 143 s Wandzeit, CPU-Affinität 0,1 (Programme seriell), PYTHONSAFEPATH=1, Rückgabecode 0. Alle elf Referenzvergleiche identisch.
