Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,2,15⟩ über F₂: u=2, B*=28, gemeinsame Wahl der χ=1-Vertreter

**Lesestand:** `4aaccd9ad1f333eb674b4ca05900f0833b5bb2e4` (main, „Ablage: Werkzeuge, Dot-Bericht und neue Aufträge“). Die Auftragsdatei ist in der Pfadhistorie erstmals an diesem Commit vorhanden; am Elterncommit `699606faa46f60f5d5bd582717f5d0e080c8282f` liefert ihr Raw-Pfad 404. [Auftrag am Lesestand](https://github.com/Justus42/matmul-rank-n2m/blob/4aaccd9ad1f333eb674b4ca05900f0833b5bb2e4/erkundung/char2-allgemein/auftrag-chatgpt-m15-qp-rest.md). Repo nur gelesen.

## Tafel

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Alle sechs Modelle der Tafel c=4, B*=28 ausgeschlossen (je 249 Restpaare in 103 Formklassen) | hergeleitet und nachgerechnet, §§2–5 | u=2, dim K₀=1, ε=0, (IH₁₅) und Eingänge §1 |
| Alle 24 Modelle der Tafel c=3, B*=28 ausgeschlossen (je 1623 Restpaare in 649 Formklassen) | hergeleitet und nachgerechnet, §§2–5 | ebenso |
| 40 446 Restpaare geprüft; kein Blatt des notwendigen Tests bleibt | nachgerechnet, §5 | vollständiges Register aus Opus §3 |
| Teilrangpreis (RP): Für jeden bereits erzwungenen farbigen Slotraum A gilt dim(A mod 𝔈) − dim(ΣA mod S) ≤ rem | hergeleitet, §2 | unter Opus' Farbzerlegung und Satz R, unabhängig von der Anzahl bisher gewählter χ=1-Stellen |
| Vollständige lokale Hebung der χ=1-Relationsbilder mit genau 2^slack möglichen Darstellungen je Farbe | hergeleitet, §3 | reine Graphpaarzeilen, Schlupf 0,1,2 |
| Keine Aufzählung aller Punktfärbungen und keine heuristische Suche nötig: der Rangpreis schneidet schon mit den gekoppelten χ=1-Vertretern und einer Obergrenze für den χ=0-Zielrang | hergeleitet und nachgerechnet, §4–5 | diese 30 Modelle |
| Kein Schluss zu ε>0, dim K₀≥2 oder u≥3 | Geltungsgrenze | nicht Teil des Auftrags |

**Ein Ziel:** Unter den angegebenen Eingängen ist der 30er-Rest leer. Das schließt die ganze reine Zeile 15.10 (2,2,0), soweit dim K₀=1 dort wie übernommen erzwungen ist, und den dim-K₀=1-Zweig von 15.9 (2,1,1). Es ist keine Aussage über den gesamten 74er. Die bisherigen Herleitungen von Fable und Opus werden hier als Eingänge geführt, nicht als unabhängig gegengelesen. Keine Lean-Ausführung.

## 1. Übernommene Eingänge und Notation

Alle folgenden Eingänge sind **übernommen**, mit den angegebenen Fundstellen:

- (IH₁₅), Rahmen und 54er-Y-Zählung, wie in `erkundung/char2-allgemein/opus-m15-qp-farben.md` §0; keine Verwendung von R₂(15).
- `fable-m15-q-merkmal.md` §§1.1–1.5 und 2.1: Lemma B, Lemma P, P1/P2, Satz Z, Sechserraum X′=T^⊥⊂A⊗V*, dim X′=15, die Gleichungen (Q1)–(Q3), Formklasse θ und gemeinsamer Wert n(z), U_r = Spann der K₀-Zeilen, χN in der Ebene N_j=0. §2.2–2.3: Vollständigkeit des Formklassenregisters modulo der dortigen Symmetrien.
- `opus-m15-qp-farben.md` §§1.1–1.3: ε-Auswertung, Graphpaarzerlegung und Farbzerlegung mit den drei Farben v. Insbesondere Y besteht aus 27 Graphpaaren und E_Y=ε(𝒴)=⊕_v π_v P^(v). Dabei P=⊕_v P^(v)=⊕_p p²⊗N_p, N_p=⊕_v N_p^(v) ⊂ Np(θ)_p, ∩_p N_p=0, Σ_p dim N_p=27. Γ: E/E_Y identifiziert die Ω-Bilder mit χN; Γ ist auf der Ebene injektiv. Σ bedeutet Summe der drei Komponenten, Σ|E_Y ist injektiv und hat Bild P.
- Ebenda §2: universeller Y-Spann Y_max, Ω-Raum P₀(θ,n), Satz R und die Werte base, rmax, rem. §3: 30 Modelle und Restpaare. §4: frühere vollständige Färbungssuche zu teuer, lokale Suche nur heuristisch.
- Ebenda §1.3: χ=0-Lösungen eines Ω-Typs sind Q_τ(η)=(a₀,a₁;a₁⊗η,a₀⊗η). Die strukturelle Probe Z und die Probe PSI werden für sämtliche Formklassen erneut gerechnet. 
- Der Generator der Modelle, θ-Klassen, Typgleichungen und Rangvorfilter ist aus `opus-m15-qp-farben/src/qpf.cpp` am Lesestand adaptiert (dieser wiederum aus Fables `qmerk.cpp`). Das neue Programm ist keine neue Aufzählung der Symmetrievertreter; die Vollständigkeit der Fable-Normalform ist eine übernommene Voraussetzung. Der exakt gleiche Opus-Rest wird per Referenztabelle und POSIX-cksum nachgerechnet.

Kurznotation:

- A=F₂³, V*=F₂⁶, X′≤A⊗V*, p²=p⊗p. ⊗ mit η∈V* wird in den Raum A⊗X′ gelesen. Dessen Dimension ist 45.
- Zielraum Z=τ(A⊗X′) mit τ(w)=w⊗I (gleiche innere Diagonale, keine Kreuzterme). ε: gesamter Produktraum → (A⊗X′)³; ker ε=Z. Das ist die in Opus §1.1 verwendete volle Auswertungsabbildung (nicht nur ihre Einschränkung auf R).
- Das Programm verwendet für Y-Spann 𝒴 das Symbol Y. Für die Räume Ω verwende ich P₀ wie Opus, für den reinen Zielanteil P. Np(θ)_p wird im Folgenden L_p^θ genannt, um es von den gewählten Räumen N_p zu unterscheiden.
- P=Σ_p p²⊗L_p^θ, dim P=27; P³=⊕_{v=0}² π_v P. 𝔈=ε(P₀), G=𝔈∩P³, S=ΣG.
- W₀=τ⁻¹(Z∩P₀), Y₀=τ⁻¹(Z∩Y_max)=P. Die letzte Gleichheit folgt auch direkt aus den beiden Y-Produkten je Label und dem inneren (0,0)-Block: Y_max enthält τ(P), und die (0,0)-Komponente jedes seiner Produkte liegt P. (Hergeleitet.)
- rmax=dim(P+W₀)−18, base=27−dim S, rem=rmax−base. Im verbleibenden Register ist rem=0 bei c=4 und rem=1 bei c=3 (übernommen, erneut nachgerechnet).
- I=∩_{p=1}⁷ L_p^θ, s=dim I=Schlupf. Es gilt s∈{0,1,2}. Vorsicht: s ist hier *Schlupf*, nicht die Profilgröße s der DIM-Formeln.

## 2. Teilrangpreis statt Gesamtfärbung

**Hergeleitet. Satz RP.** Sei eine hypothetische Zerlegung zu einem festen Paar (θ,n) gegeben. Für jeden Unterraum A'≤E_Y gilt

    r(A') := dim((A'+𝔈)/𝔈)
    b(A') := dim((Σ A'+S)/S)
    0 ≤ r(A')−b(A') ≤ rem.                                (RP)

Begründung:

1. Aus Γ folgt Z⊂𝒴+P₀. Die Definition von P₀ lässt bewusst alle zulässigen χ=0-Lösungen zu und alle Kombinationen der χ=1-Vertreter mit Summe der χN gleich null. Jedes Zielelement der hypothetischen Zerlegung liegt darin, denn der Ω-Anteil hat Γ-Wert 0.
2. Wegen ker ε=Z gilt
   `45=27+dim W₀−dim(𝒴∩P₀)+dim(E_Y∩𝔈)`.
   Dabei ist dim(𝒴)=54 und dim E_Y=27. Da Z∩𝒴=τ(P), sind die ersten drei Summanden höchstens dim(P+W₀). Somit dim(E_Y∩𝔈)≥45−dim(P+W₀). Das ist die Dimensionsrechnung von Opus Satz R, hier in der Form
   `dim((E_Y+𝔈)/𝔈)≤dim(P+W₀)−18=rmax`.
3. Definiere die lineare Abbildung
   `f: (E_Y+𝔈)/𝔈→P/S,quad e+𝔈↦Σe+S`
   mit e∈E_Y. Sie ist wohldefiniert: Differenzen zweier solcher e liegen in E_Y∩𝔈⊂G. Sie ist surjektiv, weil ΣE_Y=P. Ihr Kern hat folglich Dimension höchstens rmax−(27−dim S)=rem.
4. Einschränkung derselben Abbildung auf (A'+𝔈)/𝔈 liefert genau (RP). Der Preis ist monoton, wenn weitere tatsächlich erzwungene Slots hinzugefügt werden: es handelt sich um den Rang eines wachsenden Unterraums im Kern von f.

**Hergeleitet.** Für einen schon bekannten farbigen Slot π_v(p²⊗η) der tatsächlichen Paare darf man folglich den Quotientenrang sofort bezahlen. Es ist nicht erforderlich, die noch unbekannten 27 Paare zuerst zu färben. Der entscheidende Unterschied zu Opus' Gesamtprüfung besteht darin, nicht die bloße obere Grenze rmax auf Teilräume anzuwenden, sondern ihren **Mehrpreis über die bereits getroffenen Richtungen von P/S**. Bei rem=0 ist jede einzelne zusätzliche Kernrichtung verboten, bei rem=1 bereits die zweite.

## 3. Gemeinsame Hebung aller χ=1-Relationsbilder

### 3.1 Zwei Referenzen, alle übrigen Typen

**Hergeleitet.** Ein Typ τ=(a₀,a₁) mit Normalenvektor N=a₀×a₁ hat nach Q3 entweder keine zulässige χ=1-Lösung oder einen affinen Raum

    rep_τ + Q_τ(L_τ),

wobei Q_τ(L_τ) der χ=0-Lösungsraum *desselben Typs* mit Formwert null ist. Begründung: alle Gleichungen für die rechten Faktoren und χ sind für festen linken Typ linear (Fable §1.5, Typprüfung Opus §1.3). Insbesondere liegt die Differenz zweier echter χ=1-Produkte dieses Typs in diesem χ=0-Raum.

Sei J die Menge der tatsächlich genutzten χ=1-Typen. Wähle je Typ ein tatsächliches Produkt o_τ aus dem affinen Raum. Mehrere Produkte desselben Typs werden durch dieses Produkt und χ=0-Differenzen erzeugt. Die beiden unabhängigen Normalenrichtungen N_α,N_β aus J existieren, weil U_r die Dimension 2 hat und nach Fable §2.1 durch χN erzeugt wird. Die Γ-null Kombinationen der ausgewählten o_τ haben die Basis

    g_τ = o_τ + λ_τ o_α + μ_τ o_β ,   N_τ=λ_τ N_α+μ_τ N_β,

für τ∈J\{α,β}. Damit gibt es |J|−2 solcher Generatoren. Ihre ε-Bilder liegen einzeln in E_Y, nicht nur in P³. Genau hier ist der **gemeinsame** Bezug auf die zwei Referenzprodukte entscheidend: Die rechten Faktoren der beiden Referenzen werden einmal gewählt und bleiben bei sämtlichen g_τ dieselben.

Der Suchbaum darf daher Typen weglassen, eine erste und eine zweite unabhängige Referenz wählen, und anschließend über die endlichen affinen Räume der restlichen Typen laufen. Ein Typ mit derselben Normale wie die erste Referenz vor Wahl der zweiten liefert bereits eine Nullkombination mit der ersten. Die vom Programm erzeugten Affinräume sind vollständig (alle 2^dim s₀ Summen seiner Basisrichtungen). Es werden keine Vielfachheiten der Originalprodukte geraten.

### 3.2 Lokale Darstellungen und simultane Direktheit

**Hergeleitet.** Sei g eine dieser Γ-null Kombinationen. Schreibe ε(g)=(e₀,e₁,e₂). Notwendig ist e_v∈P^(v). Daraus folgt für jede Farbe v eine Darstellung

    e_v = Σ_{p=1}⁷ p²⊗η_{p,v},       η_{p,v}∈N_p^(v).

Wir kennen N_p^(v) nicht, aber die Räume L_p^θ sind bekannt. Zu einer einzigen Darstellung e_v=Σ p²⊗η_p mit η_p∈L_p^θ sind **alle** Darstellungen durch η_p↦η_p+δ für ein gemeinsames δ∈I gegeben. Denn die einzige lineare Relation der sieben p² ist ihre Summe; tensoriert mit V* heißt das: der Kern der Summenabbildung besteht genau aus den sieben gleichen Labels. Jede der 2^s Verschiebungen bleibt in den L_p^θ. Dabei ist e_v=0 in einer tatsächlichen direkten Punktzerlegung nur durch die Nulldarstellung möglich.

Für jede gewählte Darstellung werden sämtliche nichtnullen Slots π_v(p²⊗η_{p,v}) erzwungen. Man führt drei Arten von Spann zugleich mit:

- C_p: alle bislang am Punkt p geforderten reinen Vektoren p²⊗η, unabhängig von der Farbe.
- C_v: alle bislang der Farbe v zugewiesenen reinen Vektoren, unabhängig vom Punkt.
- C: ihr gemeinsamer Spann in P.

In der tatsächlichen Zerlegung müssen die C_p untereinander direkt sein und ebenso die C_v. Zu einem neuen Slot w am Punkt p und in Farbe v:

- Liegt w∈C_p schon vor, muss w∈C_v gelten. Andernfalls würde w eine nichtnullige Komponente in einer anderen Farbe brauchen.
- Liegt w nicht in C_p, muss das Hinzufügen zu C dessen Rang erhöhen. Andernfalls wäre die Punktdirektheit verletzt.
- Im zweiten Fall wird w zu C_p,C_v,C hinzugefügt, π_v w zum Bildrang mod 𝔈 und w zum Summenrang mod S. (RP) ist unmittelbar zu testen.

Dies sind notwendige, nicht hinreichende Bedingungen. Insbesondere wird keine Erweiterung eines Teilmodells zu allen 27 Paaren vorausgesetzt.

**Präzisierung zum Schlupf (hergeleitet).** Eine direkte Färbung des *Quotienten* nach Σ_p p²⊗I wird nicht angenommen. Dieser Raum muss unter den Farbprojektoren nicht invariant sein. Stattdessen werden die 1, 2 bzw. 4 Darstellungen jeder Farbkomponente explizit gemeinsam in den **ursprünglichen** Punkt- und Farbräumen gewählt. Der Rangtest läuft auf P und P³, nicht auf einem farbweise gespaltenen Ersatzquotienten. Das ist wichtig für die Fälle Schlupf 1 und 2.

## 4. Zielpreis: warum wir nicht einmal bis zur Regenbogensuche kommen

**Hergeleitet.** Für alle b mit ε(b)∈P³ ist eine lineare Abbildung ψ in den 18-dimensionalen Raum (A⊗X′)/P definiert:

1. Wähle einmal eine lineare Hebung Ysec: P³→Y_max von ε. Sie existiert, weil Y_max alle Graphpaarfarben für alle L_p^θ enthält.
2. b−Ysec ε(b) liegt in ker ε=Z.
3. ψ(b) sei sein Bild unter τ⁻¹ modulo P.

ψ ist linear und unabhängig von der Wahl der Hebung: Zwei Hebungen unterscheiden sich in Z∩Y_max=τ(P). Für b mit ε(b)∈E_Y stimmt ψ(b) insbesondere mit der Berichtigung durch den *tatsächlichen* Y-Spann modulo P überein.

Für ein echtes Ω-Produkt mit χ=0 sowie für die Differenz zweier χ=1-Produkte desselben Typs hat b=Q_τ(η), und ε(b)∈E_Y. Sein Beitrag zu Ziel/P ist daher ψ(Q_τ(η)). Bezeichne

    Q_all=span{ψ(Q_τ(η)) : jede zulässige χ=0-Lösung jedes Ω-Typs}.

Der Raum lässt **alle** Labels und Typen zu, also auch nicht regenbogenverträgliche. Es ist eine Obermenge des tatsächlich nutzbaren χ=0-Spanns; die Orientierung kann mitgeführt werden. Die Probe PSI aus Opus erlaubt auch, die Klasse über Gerade und Label zu lesen; für den Ausschluss wird diese Orientierungsgleichheit nicht benötigt.

Aus §3.1 folgt zwingend

    18 = dim(Z/τ(P)) ≤ dim ( Q_all + span_τ ψ(g_τ) ).       (ZP)

Denn nach Abzug der Y-Produkte liegen sämtliche Zielrichtungen im Bild der Γ-null Ω-Kombinationen. Diese sind von χ=0-Produkten, den Differenzen desselben χ=1-Typs und den |J|−2 Referenzkombinationen erzeugt. Die χ=0-Anteile liegen in Q_all. Es gibt keine Annahme, dass die rechte Seite 18 tatsächlich anheben kann.

**Hergeleitet. Suchalgorithmus.** Laufe in fester Reihenfolge über die verfügbaren χ=1-Typen. Ein Zustand enthält:

- Zahl der noch möglichen Typen a, gewählte unabhängige Referenzen r∈{0,1,2} samt ihren vollständigen Produkten;
- die gemeinsam erzwungenen Punkte/Farben und ihre beiden Quotientenbasen (§3.2);
- den Spann B der bereits gebildeten ψ(g_τ).

Bei noch nicht festgelegten Typen bleiben höchstens max(0,a−(2−r)) zusätzliche Γ-null Referenzkombinationen möglich, weil die fehlenden Referenzen erst gewählt werden müssen. Jeder kann höchstens **eine** neue Zielrichtung beisteuern. Schneide deshalb ab, wenn

    dim(Q_all+B) + max(0,a−(2−r)) < 18.                    (ZP-teil)

Sonst Typ weglassen oder jedes seiner affinen Produkte ausprobieren. Im Falle einer neuen Referenz führe das Produkt mit. Im Falle einer Γ-null Kombination verzweige über jede Darstellung der drei Farbkomponenten aus §3.2; nur gemeinsam direkte Zustände, die RP erfüllen, werden fortgesetzt. Nach jeder Wahl wird (ZP-teil) erneut ausgewertet. Das ist ein endlicher DFS, keine Zufallsauswahl. Ein echter 74er in diesem Modell könnte jeden seiner Typen, Referenzen, Produkte und tatsächlichen Punktdarstellungen im Suchbaum wählen und würde von keiner dieser notwendigen Bedingungen geschnitten.

Ein verbleibendes Blatt mit beiden Referenzen und dim(Q_all+B)≥18 wäre **nur** ein offener notwendiger Test, noch keine Zerlegung. Das Programm enthält zusätzlich einen individuell verträglichen Regenbogen-Rang-Obertest für solche Blätter; im vollständigen Lauf wird kein einziges erreicht. Deshalb hängt die Entscheidung nicht von diesem letzten Obertest ab. Die Prüfung hört genau beim 30er-Register auf.


## 5. Vollständige Rechnung

**Nachgerechnet.** Der neue Prüfer liest die 30 Modellzeilen aus dem unveränderten Opus-Register. Er erzeugt alle Fable-Formvertreter (544 bzw. 4678 pro Modell) und sämtliche 64 n-Werte. Die Rangvorfilter erzeugen *genau* Opus' `rank.sum`, und der sortierte Rest hat POSIX-`cksum` **2824467503 3285807**. Alle Strukturprüfungen Z/PSI in diesem Lauf melden null Verstöße. Auch die Zahl der Γ-erfüllenden Paare stimmt zeilenweise mit der Opus-Tafel.

| Tafel | Modelle | alte Restpaare je Modell | neue Ausschlüsse je Modell | neue Restpaare |
|---|---:|---:|---:|---:|
| c=4, T=(32,1024,65536) | 6 | 249 | 249 | 0 |
| c=3, T=(16,512,32768) | 24 | 1623 | 1623 | 0 |
| Gesamt | 30 | 40 446 insgesamt | 40 446 insgesamt | 0 |

**Tafel je Modell (nachgerechnet).** „0“ bezeichnet die Zahl der Restpaare nach dem neuen Test; es gibt keine überlebende Modellzeile unter den Eingängen §1.

| c | Familienindex | p-Vektor | Eingangsrest | neuer Rest |
|---:|---:|---|---:|---:|
| 4 | 10 | (2,6) | 249 | 0 |
| 4 | 13 | (3,2) | 249 | 0 |
| 4 | 16 | (3,6) | 249 | 0 |
| 4 | 31 | (6,2) | 249 | 0 |
| 4 | 32 | (6,3) | 249 | 0 |
| 4 | 7 | (2,3) | 249 | 0 |
| 3 | 124 | (6,2,1) | 1623 | 0 |
| 3 | 125 | (6,2,3) | 1623 | 0 |
| 3 | 126 | (6,2,5) | 1623 | 0 |
| 3 | 127 | (6,2,7) | 1623 | 0 |
| 3 | 128 | (6,3,1) | 1623 | 0 |
| 3 | 129 | (6,3,2) | 1623 | 0 |
| 3 | 130 | (6,3,4) | 1623 | 0 |
| 3 | 131 | (6,3,7) | 1623 | 0 |
| 3 | 28 | (2,3,4) | 1623 | 0 |
| 3 | 29 | (2,3,5) | 1623 | 0 |
| 3 | 30 | (2,3,6) | 1623 | 0 |
| 3 | 31 | (2,3,7) | 1623 | 0 |
| 3 | 40 | (2,6,1) | 1623 | 0 |
| 3 | 41 | (2,6,3) | 1623 | 0 |
| 3 | 42 | (2,6,5) | 1623 | 0 |
| 3 | 43 | (2,6,7) | 1623 | 0 |
| 3 | 52 | (3,2,4) | 1623 | 0 |
| 3 | 53 | (3,2,5) | 1623 | 0 |
| 3 | 54 | (3,2,6) | 1623 | 0 |
| 3 | 55 | (3,2,7) | 1623 | 0 |
| 3 | 64 | (3,6,1) | 1623 | 0 |
| 3 | 65 | (3,6,2) | 1623 | 0 |
| 3 | 66 | (3,6,4) | 1623 | 0 |
| 3 | 67 | (3,6,7) | 1623 | 0 |

**Nachgerechnet, Suchumfang:** 28 620 Paare mit Schlupf 0, 11 592 mit Schlupf 1, 234 mit Schlupf 2; 12 259 510 DFS-Knoten insgesamt, höchstens 4876 bei einem einzelnen (θ,n)-Paar. Null erreichte Endblätter mit zwei Referenzen und nicht widerlegtem Zielpreis. Die internen Verwerfungszähler betragen 15 739 784 Direktheitsverstöße, 56 347 912 Verstöße gegen RP und 5 406 618 Sanktionen von ZP-teil. Diese Zähler sind **keine disjunkten Fallzahlen**: Bei den Verzweigungen über Darstellungen wird jede verworfene Teilwahl separat gezählt, und es können mehrere Teilwahlen zu demselben (θ,n) gehören. Die vollständige Liste pro Paar steht in `ref/new.txt`, die Zahlen je Modell in `ref/new.sum`.

### 5.1 Unabhängige Nachrechnung

**Nachgerechnet.** `check/independent.py` teilt keinen Code mit dem C++-Generator. An sechs festen Restpaaren (je eine Klasse pro Schlupf in jeder Tafel) erzeugt er sämtliche χ=0-/χ=1-Produkte nach den expliziten Gleichungen in Fable §1.5 direkt durch die 64 möglichen Labels. Er prüft die gewählte Quadrikhebung an allen Punktlabels, erzeugt die Produkte und die drei ε-Auswertungen in einem 216-Bit-Rohmodell, bildet P, G, S, W₀, RP und ψ erneut. Die vom C++-Programm exportierte Formhebung ist ein Eingang der Stichprobe; ihre Wirkung wird getestet. Der unabhängige DFS verwendet eine andere Typreihenfolge (wenigste affine Möglichkeiten zuerst), direkte 54-Bit-Punktvektoren und explizite Darstellungen im Labelraum anstelle der 27-Bit-Koordinaten des Hauptprogramms. Er führt niemals die zusätzliche abschließende Regenbogen-Obergrenze aus.

```text
c 4 family 10 slack 2 chi 6 S 15 rem 0 Qrank 13 relax 0 global 0 OUT nodes 43 leaves 0
c 4 family 10 slack 1 chi 7 S 15 rem 0 Qrank 13 relax 0 global 0 OUT nodes 70 leaves 0
c 4 family 10 slack 0 chi 7 S 15 rem 0 Qrank 13 relax 0 global 0 OUT nodes 46 leaves 0
c 3 family 124 slack 2 chi 6 S 16 rem 1 Qrank 13 relax 0 global 0 OUT nodes 23 leaves 0
c 3 family 124 slack 1 chi 7 S 16 rem 1 Qrank 13 relax 0 global 0 OUT nodes 70 leaves 0
c 3 family 124 slack 0 chi 7 S 16 rem 1 Qrank 13 relax 0 global 0 OUT nodes 46 leaves 0
```

Alle sechs unabhängigen Tests haben null Endblätter. Das ist eine Stichprobe der neuen Rechnung, keine zweite unabhängige Vollaufzählung aller 30 Modelle. Der Hauptlauf entscheidet alle 40 446 Paare.

### 5.2 Zwei gezielte Gegenproben

**Nachgerechnet.** Beide Gegenproben betreffen dieselbe c=4-Restklasse mit Schlupf 2 (erste Zeile von `ref/cases.txt`, Familie 10, θ=(0,0,1,0,2,35,0), n=0).

1. **Nur globale Farbdirektheit, ohne die gemeinsame lokale Punktdarstellung:** Behalte jede volle Farbkomponente als einen erzwungenen Vektor in P anstatt ihre Stücke an den sieben Punkten zu erzwingen. RP und der Zielpreis bleiben aktiv. Es kommt ein notwendiges Restblatt wieder durch.
2. **Absichtlich verfälschter Rangpreis:** Entferne RP aus dem unabhängigen DFS, behalte die lokalen Darstellungen, Direktheit und Zielpreis. Auch jetzt kommt ein Restblatt durch; die behauptete Leerheit würde die strenge Ergebnisprüfung nicht mehr bestehen. Der Gegenprobenzweig meldet absichtlich Rückgabecode 7. `run.sh` verlangt genau diesen Code; würde die verfälschte Bedingung nicht erkannt, endet das Gesamtskript nicht mit Code 0.

```text
c 4 family 10 slack 2 chi 6 S 15 rem 0 Qrank 13 relax 0 global 1 REST nodes 9 leaves 1
c 4 family 10 slack 2 chi 6 S 15 rem 0 Qrank 13 relax 1 global 0 REST nodes 1614 leaves 1
```

Diese REST-Ausgaben bedeuten nicht, dass die gelockerten Daten einen binären 74er liefern. Sie zeigen konkret, dass die neue notwendige Zwischenprüfung empfindlich auf beide tragenden Verschärfungen reagiert.

### 5.3 Reproduktion

**Nachgerechnet.** `run.sh` ist POSIX-sh, braucht einen C++17-Compiler und Python 3 (Standardbibliothek, kein pip). Der vollständige Lauf benutzt zwei Prozesse und vergleicht am Ende die vollständige neu erzeugte Einzelentscheidungsliste, die Tafel pro Modell, den übernommenen Opus-Registerchecksum, die sechs unabhängigen Rohrechnungen sowie beide Gegenproben. Kein Zufall, keine Zeitgrenze innerhalb der Suche, keine Solver-Negativmeldungen. Mit der expliziten Behandlung der falschen Gegenprobe muss das Skript insgesamt Code 0 liefern.

Die vollständige Laufzeit und der Rückgabecode sind unten zusammen mit der abschließenden Ausgabereferenz angegeben. `ref/repo-sha256.txt` enthält Prüfsummen der gelesenen Auftrags-, Prosa- und Programmdateien. Keine Kopie von CLAUDE.md oder fremden Berichten liegt im ZIP. Die übernommenen Modellzeilen und die alten Referenzzahlen sind die Eingangsregister.

## 6. Reichweite und genau verbleibende Gegenstände

**Hergeleitet aus §1–5, relativ zu den Eingängen:**

| Zeile | ε | dim K₀ | Folgerung |
|---|---:|---:|---|
| 15.9 (u,dΩ,qΩ)=(2,1,1) | 0 | 1 | ausgeschlossen: alle 30 Modelle mit B*=28, die B*=27-Tafel nach Fable übernommen ausgeschlossen |
| 15.10 (2,2,0) | 0 | 1 | ebenso; dies ist die ganze Zeile, sofern die erzwungene dim K₀=1 aus Fable/Opus trägt |
| 15.9 (2,1,1) | 0 | 2 | hier nicht geprüft |
| 15.10 (2,0,2), (2,1,1) | 4 bzw. 2 | 1 | hier nicht geprüft; Graphpaar-Farbzerlegung und RP können dort nicht ungeprüft übernommen werden |
| u≥3 | – | – | hier nicht geprüft |

**Vermutet (kein zusätzlicher Angriff):** Der Teilrangpreis hat einen größeren Geltungsbereich als die konkrete Aufzählung. In anderen reinen Graphpaarprofilen mit explizitem Γ und kleinem rem kann man zunächst ebenfalls die Γ-null-Kombinationen der affinen Ω-Vertreter gemeinsam lokal anheben; erst wenn deren Teilrang- und Zielpreis ein Blatt zulassen, ist die eigentliche Färbungssuche nötig. Für ε>0 wäre zuerst ein Ersatz für die Injektivität von Σ|E_Y zu entwickeln (Opus §5); ein direkter Übertrag dieser Rechnung darauf ist nicht begründet.

Die Abbruchregel ist erreicht: Der verlangte 30er-Rest ist unter seinen Eingängen leer. Andere Profile werden nicht weiter untersucht.

## 7. Abschließender Referenzlauf

**Nachgerechnet:** Der vollständige POSIX-Lauf aus einem anderen Arbeitsverzeichnis, auf genau zwei CPU-Kerne begrenzt und mit gesetztem PYTHONSAFEPATH=1, dauerte **188 Sekunden (3 min 8 s)**. Rückgabecode **0**. Die untenstehenden Ausgaben sind unverändert aus dem abschließenden Lauf. Damit ist die verlangte Grenze von 30 Minuten eingehalten.

```text
exit=0 wall_seconds=188
[1] build
[2] all models, complete two-process search
TOTAL pairs=40446 s0=28620 s1=11592 s2=234 nodes=12259510 max=4876 direct=15739784 budget=56347912 rank=5406618
[3] six independent raw-factor checks: two tables x three slacks
c 4 family 10 slack 2 chi 6 S 15 rem 0 Qrank 13 relax 0 global 0 OUT nodes 43 leaves 0
c 4 family 10 slack 1 chi 7 S 15 rem 0 Qrank 13 relax 0 global 0 OUT nodes 70 leaves 0
c 4 family 10 slack 0 chi 7 S 15 rem 0 Qrank 13 relax 0 global 0 OUT nodes 46 leaves 0
c 3 family 124 slack 2 chi 6 S 16 rem 1 Qrank 13 relax 0 global 0 OUT nodes 23 leaves 0
c 3 family 124 slack 1 chi 7 S 16 rem 1 Qrank 13 relax 0 global 0 OUT nodes 70 leaves 0
c 3 family 124 slack 0 chi 7 S 16 rem 1 Qrank 13 relax 0 global 0 OUT nodes 46 leaves 0
[4] counterprobe: weaken point-locality, keep global directness
c 4 family 10 slack 2 chi 6 S 15 rem 0 Qrank 13 relax 0 global 1 REST nodes 9 leaves 1
[5] deliberately falsified rank budget; OUT assertion must fail with code 7
c 4 family 10 slack 2 chi 6 S 15 rem 0 Qrank 13 relax 1 global 0 REST nodes 1614 leaves 1
all comparisons passed
```
