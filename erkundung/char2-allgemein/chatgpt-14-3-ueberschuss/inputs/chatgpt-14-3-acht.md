Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3: Normalendirektheit und der Preis der zwei Hyperebenen

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026. Nur gelesen, keine Änderung am Repo.

Lesestand: [`e465cb18c99f9848104b2bff5f095eb5837b005e`](https://github.com/Justus42/matmul-rank-n2m/commit/e465cb18c99f9848104b2bff5f095eb5837b005e), Merge #2072, erster Commit auf der ersten Elternlinie von `main` mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-acht.md`. Dort ist die Datei vorhanden; im ersten Elterncommit `a06513349458ab0ea79366b041c4fc4564a84db2` fehlt sie (nachgesehen: HTTP 200 bzw. 404 am exakten Raw-Ref). Seiteneinstieg `667c12d079deda73e07b4a569cfcb706f23cdc40`.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz A (Normalendirektheit).** Bei Normalenrang 12 und Σ dim M_{R,c} ≤ 24 sind alle 21 quadratischen Farbräume R⊗R⊗M_{R,c} in direkter Summe, die den gesamten 24-dimensionalen symmetrischen Raum ausfüllt. | hergeleitet, §2; Tensoridentitäten und Rangtest nachgerechnet | A=F₂³, M=F₂⁴; alle drei Farben mit gemeinsamen α; kein Lift nötig |
| **Satz B (Punktpreis).** Für jede Farbe, jeden Punkt R: Σ dim Z über die Anordnungen mit R in jener Farbe ≤ 2 dim M_{R,c}. | hergeleitet, §3; Referenzmodell nachgerechnet | unter A; kein (D), keine Annahme an λ |
| **H2(b), β=(6,9,9): Σ dim Z ≤ 14 < 16.** Die zwei Hyperebenen an P,Q kosten jeweils mindestens eine Dimension. (Z)+(N)+(O) sind bereits unerfüllbar; (D) wird nicht gebraucht. | hergeleitet, §4; Schranke am Referenzmodell exakt angenommen | gesamter gehobener Achterfall, einschließlich aller λ; relative Eingänge aus Opus |
| H3b, β=(9,8,6): Σ dim Z ≤ 16 < 17. | hergeleitet, §5.1; Nullwerttest nachgerechnet | getrennte billige Kollisionen mit verschiedenen Kernvektoren |
| H3b, β=(11,6,6): Σ dim Z ≤ 16 < 17. | hergeleitet, §5.2; Nullwerttest nachgerechnet | zwei billige Kollisionen in derselben Farbe mit verschiedenen Kernvektoren |
| Referenzmodell: (N)=12, (O)=14; Originalprüfer: Rang-eins-Spann 65. Ungehobenes kappa-Modell ohne Hyperebenen: (N)=12, (O)=16. | nachgerechnet, §6 | konkrete Repo-Modelle; zweites Modell ist Gegenprobe für das Weglassen der Hyperebenen, kein Verfahren |

**Kern:** Der volle Normalenspann ist hier viel stärker als die bloße Zahl 12. Er erzeugt zunächst die ganze alternierende Hälfte des symmetrischen Tensorraums. Über die Diagonale erzeugt er auch dessen andere Hälfte. Das zwingt die Direktheit aller Farb-Punkt-Hüllen. Dann kann jede Normalenrelation, die an einem festen Punkt einer Farbe entsteht, nur trivial sein: Die beiden anderen Farben identifizieren die übrigen Punkte einzeln. Genau diese Information fehlt in der früheren Dimensionszählung.

## 1. Eingänge und normale Form

**Übernommen** (nicht neu gegengelesen; alle Pfade unter `erkundung/char2-allgemein/`):

- `opus-14-3-acht.md` §1 E0–E6: (IH₁₄), r=69, X=F₂¹⁴, A=F₂³, M=F₂⁴; ℰ:X→A⊗M surjektiv, K=ker ℰ von Dimension zwei. Gemeinsames α für die drei Farbwerte eines Ω. Normalenrang 12. H2(b) im Achterfall: pro Farbe Σ_R dim M_{R,c}≤8; M′_{P,0}, M′_{Q,0} echte Hyperebenen von M_{P,0}, M_{Q,0}; P≠Q; genau 16 Ω; jedes Verfahren hat unabhängige Produkte. Insbesondere §2 Punkte 1–4 (Graph- und Klassenform) und §3 (Formel (Z), Injektivität der Rechtenabbildung auf α).
- `opus-14-3-kappa.md` §1 E1–E4, E9, §4.1 Punkte 1–4 und §5: Punkt-Hüllen U_c=Σ_R R⊗R⊗M_{R,c}, gemeinsame α, Normalenspann, Σ dim M_{R,c}=u_c+s_c mit s_c=dim ∩_R M_{R,c}; s_c=0 bei u_c≤10. §5.2 liefert die beiden 0-Farb-Hyperebenen im Achtermodell zusammen mit `acht` §2. Die Herleitung in §2 unten benutzt die Gleichheit Φ(V)=⊕U_c nicht als zusätzlichen Schluss.
- `opus-14-3-h3.md` §1 E1, E2, E4, E6, E7 und §3.1, §3.3: H3b mit π′=4, θ=1, ℰ wie oben, δ=(1,2,2), β=(9,8,6) bzw. (11,6,6); u_c≤8 für alle Farben. Eine billige Kollision in Farbe c liefert eine zweidimensionale Hülle A′⊗k_c ⊂ D_c∩(A⊗K). Bei zwei billigen Kollisionen mit verschiedenen k sind die entsprechenden zweidimensionalen Hüllen direkt. `opus-14-3-theta.md` §2 (Zeile (0,1,1)), ferner `acht` §8 Punkt 5: genau 17 Ω bei H3b.

**Hergeleitet (Notation).** Bezeichne M_{R,c} kurz mit M_{c,R}, c∈{0,1,2}, R∈A\{0}. Schreibe R² für **R⊗R**, nicht für die Klasse eines symmetrischen Tensorprodukts im Quotienten. Wir arbeiten in

    S = {T∈A⊗A : T ist unter Vertauschung invariant}, dim S=6,
    W = span{e_i⊗e_j+e_j⊗e_i : i<j}, dim W=3.

In Charakteristik zwei ist W der diagonalfreie Teil von S. Insbesondere handelt es sich nicht um das alternierende Element im symmetrischen Quotienten, in welchem das unten benutzte Element null wäre. Sei δ:S→A die Diagonalabbildung; ker δ=W. Über F₂ gilt δ(R²)=R. Nach Fixieren einer Basis identifizieren wir W mit A* durch e₂⊗e₃+e₃⊗e₂ ↔ e₁*, zyklisch. Für p,q unabhängig bezeichne n(p,q) den einzigen Nichtnullvektor in A*, der p und q annihiliert. Es gilt

    ι(n(p,q)) = p⊗q+q⊗p = p²+q²+(p+q)².                 (1)

Das erste Gleichheitszeichen folgt aus der Koordinatenform der äußeren Multiplikation in F₂³. Das zweite folgt durch Ausmultiplizieren.

## 2. Satz A: Normalendirektheit

**Hergeleitet. Satz A.** Sei A=F₂³, M=F₂^a. Für die Räume M_{c,R} gelte

    Σ_{c,R} dim M_{c,R} ≤ 6a.                            (A0)

Es gebe Tripel (p,q,α) mit p,q unabhängig und α∈M_{0,p}∩M_{1,q}∩M_{2,p+q}, deren n(p,q)⊗α den ganzen Raum A*⊗M aufspannen. Dann gilt

    S⊗M = ⊕_{c,R} R²⊗M_{c,R}.                           (A1)

**Hergeleitet (Beweis).** Setze U=Σ_{c,R} R²⊗M_{c,R}, zunächst ohne Direktheit. Für jedes der gegebenen Tripel ist nach (1)

    ι(n(p,q))⊗α = p²⊗α + q²⊗α + (p+q)²⊗α ∈ U.

Der volle Normalenspann gibt deshalb W⊗M⊂U, also bereits eine 3a-dimensionale Teilhülle.

Behauptung: (δ⊗id)(U)=A⊗M. Andernfalls gibt es eine Nichtnull-Linearform auf A⊗M, geschrieben als T:M→A*, mit

    (Tα)(R)=0   für alle c,R und α∈M_{c,R}.

Insbesondere annihiliert bei jedem vorhandenen Ω-Tripel Tα sowohl p als auch q. Damit ist Tα ein Vielfaches von n(p,q) (einschließlich null). Die lineare Abbildung

    A*⊗M → Λ²A*,   n⊗α ↦ n∧Tα                          (2)

verschwindet folglich auf sämtlichen gegebenen Normalentensoren. Weil diese den ganzen Definitionsraum spannen, ist (2) die Nullabbildung. Für jedes α muss also n∧Tα=0 für **alle** n∈A*. Ist Tα nicht null, wähle n außerhalb seiner Geraden; das äußere Produkt wäre nicht null. Daher T=0, Widerspruch.

Somit hat U eine volle Diagonale der Dimension 3a und enthält W⊗M der Dimension 3a als Kern der Diagonalabbildung. Also dim U=6a und U=S⊗M. Die lineare Abbildung von der äußeren direkten Summe ⊕_{c,R}M_{c,R} nach U, α↦R²⊗α, ist surjektiv, und nach (A0) hat ihr Definitionsraum höchstens Dimension 6a. Sie ist also bijektiv. Genau das ist (A1). ∎

**Hergeleitet (Anwendung):** Im Achterfall a=4 liefert (8,8,8) die Schranke (A0). Der Normalenrang 12 aus (N) gibt den ganzen Normalenspann. Folglich sind die 21 Hüllen direkt, ihr Rang ist 24, und jedes Farbbudget 8 ist exakt ausgeschöpft. Hierbei gehen weder (D) noch die λ-Hebung ein. Insbesondere gibt es auch für unterschiedliche Farben am selben R keine gemeinsamen α≠0; dies ist schon eine Konsequenz von (N) und dem gemeinsamen Dimensionsbudget.

## 3. Satz B: der Punktpreis

**Hergeleitet. Satz B.** Unter A seien für alle p≠q, p,q≠0, Z_{p,q} Teilräume von M_{0,p}∩M_{1,q}∩M_{2,p+q}. Dann ist für jeden festen p die Abbildung

    F_p: ⊕_{q≠0,p} Z_{p,q} → p^⊥⊗M_{0,p},
         (α_q)_q ↦ Σ_q n(p,q)⊗α_q                       (3)

injektiv. Insbesondere

    Σ_{q≠0,p} dim Z_{p,q} ≤ 2 dim M_{0,p}.              (B1)

Die Aussage gilt ebenso mit festem Punkt in Farbe 1 oder 2. Setzt man O=Σ_{p≠q}dim Z_{p,q}, so gilt

    O ≤ 2 min_c Σ_R dim M_{c,R}.                        (B2)

**Hergeleitet (Beweis).** Sei (α_q)_q im Kern von (3). Wende ι⊗id an und benutze (1):

    0 = p²⊗(Σ_q α_q) + Σ_q q²⊗α_q + Σ_q (p+q)²⊗α_q.

Die drei Summandenblöcke sind gerade eine Darstellung nach den 21 Farb-Punkt-Hüllen: erster Block Farbe 0, zweiter Farbe 1, dritter Farbe 2. **In Farbe 1 kommt jeder Punkt q genau einmal vor.** Direktheit aus A erzwingt q²⊗α_q=0 für jedes q; also α_q=0. Damit ist (3) injektiv. Der Zielraum hat Dimension 2 dim M_{0,p}, da dim p^⊥=2. Das ergibt (B1) und summiert über p (B2) für c=0. Für c=1 bzw. 2 vertausche die drei Punkte einer Anordnung; die Normale bleibt dieselbe, da sie die gemeinsame Fano-Gerade annihiliert. ∎

**Hergeleitet.** In B genügt es, Z_{p,q} als Spann tatsächlich vorhandener α an der Matrix (p,q) zu nehmen. Die Injektivität von (3) gilt unter A also auch dann, wenn noch keine Gleichungen für eine vollständige Hebung bekannt sind. Beachte den Unterschied: Die Abbildung über **alle** (p,q) muss nicht injektiv sein; (3) hält einen Punkt einer Farbe fest.

## 4. H2(b): die Hyperebenen kosten zwei

**Übernommen.** `acht` §3 (Z) und §6: Schreibe P=1, Q=2, L={P,Q,P+Q} und H_P=M′_{P,0}, H_Q=M′_{Q,0}. Wenn p=P und q nicht auf L liegt, so liegt auch p+q nicht auf L. Die beiden σ-Bits müssen null sein, und die Klassenparität zwingt α∈H_P. Ebenso α∈H_Q für p=Q und q außerhalb L. Diese Folgerung hängt nicht von der Wahl der λ ab.

**Hergeleitet.** Sei n_L die Normale von L. Für p=P oder Q und q∈L\{0,p} ist n(p,q)=n_L. Daher liegt das Bild von (3) für p=P in

    (P^⊥⊗H_P) + (⟨n_L⟩⊗M_{0,P}).                      (4)

Die beiden Summanden schneiden sich in ⟨n_L⟩⊗H_P. Schreibe d_P=dim M_{0,P}. Weil H_P eine echte Hyperebene ist, hat (4) die Dimension

    2(d_P−1) + d_P − (d_P−1) = 2d_P−1.

Mit der Injektivität von (3) folgt

    Σ_q dim Z_{P,q} ≤ 2d_P−1.

Derselbe Schluss gilt für Q. Für die übrigen fünf Punkte genügt (B1). Summiert:

    O = Σ_{p,q} dim Z_{p,q}
      ≤ 2 Σ_p dim M_{0,p} − 2
      ≤ 2·8 − 2 = 14.                                  (5)

Das ist die gesuchte Verbindung von (N) und (O). Insbesondere ist O≥16 unvereinbar mit (Z)+(N). Die Ungleichung ist für **jedes** gehobene Modell unter den Eingängen gültig, nicht bloß eine Schranke für das von Opus ausgewählte Modell; sie gilt sogar für die K-freie Relaxation mit den zwei Hyperebenen. (D) braucht man nicht. Die 16 Ω des hypothetischen Verfahrens können also nicht unabhängig gehoben werden.

**Nachgerechnet (§6).** Opus' konkretes Modell erreicht die Schranke (5) exakt. Bei seinen sieben Punkten sind die O-Beiträge (3,1,4,0,0,0,6); genau dieselben Zahlen ergeben sich als Ränge der jeweiligen Normalentensoren und als die Schranken aus (4)/(B1). Ein niedrigerer allgemeiner Grenzwert als 14 wäre auf dieser Modellklasse falsch.

## 5. H3b: Übertragung, einschließlich α=0

**Übernommen.** `h3` §3.1 liefert für beide vom Auftrag genannten H3b-Zeilen u_c=dim U_c≤8 und δ=(1,2,2). Nach `kappa` §4.1 Punkt 4, ausdrücklich als E2 in `h3` übernommen, gilt s_c=0; somit Σ_R dim M_{c,R}=u_c≤8. Der Normalenrang bleibt 12. Die 17 Ω werden durch E1, E4 und E6 aus `h3` sowie die Produktzahl in `theta` §2 verlangt.

**Hergeleitet.** A liefert sofort Σ_c u_c=24 und daher u=(8,8,8). B ergibt O≤16. Was in `acht` §8 Punkt 5 noch fehlt, ist die Injektivität der Projektion auf α: Es muss auch bei H3b der Kern α=0 behandelt werden. Das gelingt gerade wegen der erzwungenen Gleichheit u_c=8. Schreibe E_c = D_c∩(A⊗K). Dann

    dim E_c = β_c + δ_c − u_c.                         (6)

Fixiere eine linke Matrix (p,q) vom Rang zwei, r=p+q. Bei α=0 sind wegen der gemeinsamen ℰ-Werte alle drei Rechten in K; schreibe sie x,y,x+y. Die Mitgliedschaft der drei Farbpfade lautet

    p⊗x ∈ E_0, q⊗y ∈ E_1, r⊗(x+y) ∈ E_2.              (7)

### 5.1 Getrennte billige Farben: β=(9,8,6)

**Hergeleitet.** Ordne die Farben entsprechend der Zeile von `h3` §3.1. (6) liefert dim E_c=(2,2,0). Aus E7 sind zwei billige zweidimensionale Hüllen A_0′⊗⟨k_0⟩ und A_1′⊗⟨k_1⟩ mit k_0≠k_1 vorhanden. Weil jede ihr gesamtes E_c-Budget ausschöpft, ist E_0=A_0′⊗⟨k_0⟩, E_1=A_1′⊗⟨k_1⟩, E_2=0.

Aus (7) folgt x∈⟨k_0⟩, y∈⟨k_1⟩ und x+y=0. Da die Kernlinien verschieden sind, x=y=0. Der Schluss gilt nach Permutation auch dann, wenn die beiden billigen Farben anders nummeriert werden. Insbesondere ist der gemeinsame α-Wert an jeder festen linken Rang-zwei-Matrix injektiv auf den dort zulässigen Rechten (Schnitt des linearen Produktraums mit dem betreffenden rechten Raum).

**Hergeleitet.** Die unabhängigen Ω-Rechten eines Verfahrens mit fester linker Matrix ergeben also unabhängige α. Setze Z_{p,q} gleich ihrem Spann. Die 17 Ω würden Σ dim Z=17 erzwingen. B liefert ≤16: Widerspruch.

### 5.2 Zwei billige Kollisionen derselben Farbe: β=(11,6,6)

**Hergeleitet.** (6) liefert dim E_c=(4,0,0). Die zwei billigen Hüllen in Farbe 0 haben wegen k_0≠k_1 direkten Spann der Dimension vier; die anderen beiden Farben haben keine Kernpfade. Aus (7) folgt allein aus E_1=E_2=0 zunächst y=0 und dann x+y=0. Wieder ist α injektiv auf den zulässigen Rechten jeder Rang-zwei-Matrix, und die 17 Ω erfordern O≥17 im Widerspruch zu B. In dieser Zeile braucht man die genaue Gestalt von E_0 nicht.

**Hergeleitet (Reichweite).** Damit trägt der neue Hebel für beide erfragten H3b-Zeilen, ohne Paketgraphen und ohne Hyperebenen. Entscheidend ist, dass keine zusätzlichen α=0-Ω möglich sind. Der Satz B selbst gilt für beliebige Farbbudgets mit Gesamtbudget 24: Bei einer Farbe mit Budget ≤7 lautet seine Schranke sogar ≤14. Für die anderen Zeilen der alten Register müsste man daher nur noch den Anschluss von (6)/(7) und die jeweiligen Produktzahlen sichern. Keine anderen H-Zweige dieses Auftrags wurden bearbeitet. Insbesondere wird hier kein vollständiger Ausschluss von 14.3 oder ein Rangwert 70 unabhängig von der übrigen Kette behauptet.

## 6. Prüfer und Gegenproben

**Nachgerechnet.** Anhang `chatgpt-14-3-acht-pruefer.zip`. Der Handbeweis ist nicht auf eine Suche angewiesen. Der unabhängige Python-Prüfer `check.py` benutzt ausschließlich die Standardbibliothek und eine eigene GF(2)-Rangrechnung. Er prüft:

1. Alle 42 linken Matrizen vom Rang zwei und 15 Nichtnullwerte α: 630 Tensoridentitäten (1), Rang 12 des alternierenden Raums, Rang 24 des symmetrischen Raums und Rang 12 der Diagonale. Für alle 4095 nichtnulligen Abbildungen T:M→A* ist die Abbildung (2) nicht null; zusätzlich folgt dies algebraisch aus dem Beweis von A.
2. An `upstream/modell-888.txt`: eigene Z-Formel, Schließung der Z-Räume, Farbdimensionen, Rang N=12, U=24, Diagonale=12, O=14. Punktweise Beiträge und Schranken; eigene Z-Wertemenge gleich `pruefe_hebung.realizable_formula`, und dessen direkte Pi-Kernrechnung liefert exakt denselben Satz von 17 Nichtnulltripeln. Der Originalprüfer liefert V=27, β=(6,9,9), f(K)=3, keine f₁-Verletzung, Rang-eins-Spann 65. (O) wird von diesem Modell nicht erfüllt.
3. **Gegenprobe 1 (absichtlich falsche Bedingung):** Parität in (Z) invertiert. Die eigene falsche Z-Menge unterscheidet sich; der Originalprüfer mit `FALSCHE_FORMEL=True` weist sie anhand des direkten Pi-Kerns zurück. Das prüft nicht einfach nur einen Ausgabestring.
4. **Gegenprobe 2 (fehlender Eingang):** `upstream/kappa-modell-888.txt` auf der M-Ebene **ohne** die beiden Hyperebenenbeschränkungen: N=12, U=24, Diagonale=12, O=16. Daher ist die falsche Variante „O≤14 ohne die zwei Hyperebenen“ widerlegt. Mit den Hyperebenen werden für dieses eine Modell alle 92 Platzierungen/Wahlen durchlaufen; maximale O-Bilanz 14. Das ist ein Test der Schranke, nicht der mathematische Grund ihrer Allgemeinheit.
5. Für H3b 24.696 Null-α-Tests: alle geordneten Paare von Fano-Ebenen, alle verschiedenen Kernlinien in F₂² und alle 42 linken Matrizen, in beiden Zeilen. In jedem Test ist die zulässige rechte Menge bei α=0 genau {(0,0)}. Die allgemeine Injektivität folgt bereits aus §5.

**Kodierungsabgleich (übernommen/nachgerechnet).** `upstream/hebung.py` vom Lesestand unverändert beigelegt (nicht mit einem SAT-Löser ausgeführt): Klauseln zu (Z) für Mitgliedschaft, σ-Bits und Parität, (O) via führenden Bits, (N) via den 4095 von null verschiedenen dualen Normalenfunktionalen gelesen. Die eigene Formel verwendet direkt die Mitgliedschaft, die beiden σ-Bits und den Klassenwert; ihre Auswertung ist mit `pruefe_hebung.py` und der direkten Pi-Rechnung verglichen. Da A–B für die geometrischen Dimensionen gelten, hängt der Ausschluss nicht von Variablen oder Cardinality-Encodings in `hebung.py` ab. Dessen nur in einer Richtung erzwungene z-Bits sind für eine Unerfüllbarkeitssuche unproblematisch, hier nicht benötigt.

**Nachgerechnet.** Ausgabe des eigenen Prüfers (gekürzt auf die tragenden Zahlen; vollständig in `ref/check.txt`):

```text
tensor identities 630 alternating rank 12
nonzero T checked 4095
lifted original:
color_dims [8, 8, 8] N 12 U 24 diag 12 O 14
point_sums [3, 1, 4, 0, 0, 0, 6] normal_ranks [3, 1, 4, 0, 0, 0, 6] caps [3, 1, 4, 0, 0, 0, 6] total_cap 14
counterprobe 1: reversed parity rejected by direct Pi comparison
unlifted original, both hyperplane restrictions deleted:
color_dims [8, 8, 8] N 12 U 24 diag 12 O 16
counterprobe 2: O<=14 with hyperplanes deleted is false
unlifted hyperplane placements 92 max O 14 min N 9
H3b zero-alpha tests 24696 all only zero
all exact checks passed
```

Ausführung: ZIP entpacken, `PYTHONSAFEPATH=1 sh run.sh`. Alle drei Ausgaben werden am Ende mit den beigelegten Referenzen verglichen; darunter auch der neu ausgeführte Originalprüfer und `kappa_hyperebene.py`. POSIX-sh, Python 3, keine Pakete und keine Netzverbindung erforderlich. Laufzeit des vollen Laufs **0,77 Sekunden**, ein Kern, Rückgabecode 0. Das reproduziert die exakten Prüfungen, während der universelle Ausschluss aus den Handargumenten in §§2–5 folgt.

## 7. Abgrenzung und Abbruch

**Übernommen:** die in §1 aufgeführten Rahmenlemmata, Profildaten und Produktzahlen. Sie sind im Auftrag zugelassen, jedoch auf dem Lesestand nicht gegengelesen. **Hergeleitet:** die Sätze A, B, deren Verknüpfung mit (Z), und der Null-α-Schluss für die beiden H3b-Zeilen. **Nachgerechnet:** nur die konkreten Prüfungen in §6, kein vollständiger Brent-Test eines 69ers. Keine Lean-Ausführung. Ein kurzer explorativer Mutationslauf vor dem Handargument fand kein Modell über 14; er ist für keinen Schluss benutzt worden und steht separat als nicht tragender Anhang `exploration/` im ZIP. Abbruch nach Erreichen des beauftragten Ziels; keine Suche nach einem anderen Profil.

**Vermutet (Nutzen für die restliche Kette):** A und B sind hinsichtlich a dimensionsparametrisch und benötigen nur die symmetrische Punktform sowie den vollen Normalenspann. Damit sollten sie auch an anderen θ=1-Zeilen mit Gesamtbudget ≤6a ansetzen, bevor man λ oder vollständige Faktorlisten aufzählt. Diese Übertragung setzt voraus, dass die Normalen wirklich A*⊗M spannen und die Farbhüllen ausschließlich die R²⊗M_{c,R} enthalten; bei θ=2 oder nichtbinärer ℰ ist dies gesondert zu prüfen.
