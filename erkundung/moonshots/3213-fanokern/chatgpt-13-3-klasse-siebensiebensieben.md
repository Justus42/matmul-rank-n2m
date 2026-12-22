Außerhalb der Stufen, ungeprüft, kein Status.

# 13.3, π′ = 4: Klasse (7,7,7) über eine einzige Rechtsrelation je Farbe

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| V1(b) trägt: zwei rechts direkte Farben erzwingen t ≤ 1 in der dritten. | hergeleitet | zweipaketiger Fall mit θ=2 und Außengeradensatz |
| Bei β_c=w_c=7 und t_c=1 hat die Farbhülle genau eine Rechtsrelation. Fremde einfache Labelvertreter können nur an **einem einzigen** Fano-Punkt vorkommen; die vollständigen Punkt-/Labelmengen sind dadurch endlich. | hergeleitet, nachgerechnet durch ein zweites direktes Tensormodell | unabhängig von κ₀, rechter Breite j und Keiltyp |
| Sobald mindestens eine Farbe t_c=2 hat, gibt es höchstens fünf aktive Schlüssel, mit zwei solchen Farben höchstens zwei. Nötig sind mindestens acht. | hergeleitet, nachgerechnet | sämtliche Farbreihenfolgen, gleiche und verschiedene Paketpunkte |
| Bei (t₀,t₁,t₂)=(1,1,1) bleiben nach gemeinsamer Schlüsselzählung und den drei Farbquotienten 324 Modelle bei verschiedenen und 1.296 bei gleichen Paketpunkten. In jedem liegt die gesamte gemeinsame Keilabbildung auf einer einzigen binären Normalenrichtung. | nachgerechnet, hergeleitet aus dem Rangtest | Klasse 14, alle Registerzeilen |
| **Klasse 14 ist leer.** 68 Breitensignaturen in 68 Zeilen entfallen. Zwei vollständige Zeilen werden leer: κ₀=8 bzw. 7, jeweils j=13, r=(7,7,7), e=(0,0,0), b=0, D=21. | hergeleitet aus den unten genannten Eingängen, nachgerechnet | genau β=w=(7,7,7), π′=4, θ=2 |

Kein anderer Profiltyp wurde bearbeitet. Der Ausschluss liefert keinen 64er und entscheidet nicht die übrigen Klassen von π′=4.

## 0. Eingänge und Gegenstand

**Übernommen.** `auftrag-chatgpt-13-3-klasse-siebensiebensieben.md` auf main (Blob d6ad33425f8dbdda2fcebcbb1a9698c2b33f8803), vollständig gelesen. Alle relativen Berichtspfade im Folgenden liegen unter `erkundung/moonshots/3213-fanokern/`.

- `fable-13-3-rest.md`, §§0–3, insbesondere Satz 1 (Klassenraum), Satz 2 und Hilfssatz K; `gegenlesung-fable-13-3-rest.md`, Teil 1, insbesondere §1.1–1.3, sowie V1 und V3 aus Teil 2.
- `chatgpt-13-3-pi-vier.md`, §§1–3, und `gegenlesung-13-3-pi-vier-werkzeuge.md`, §§0–2: Paketnormalform, Außengeradensatz und Maximalwahl von κ₀≤8.
- `chatgpt-13-3-pi-vier-theta-zwei.md` §§1–3, insbesondere §2 Satz vom gemeinsamen binären Normalenpunkt und §3 Ausschluss σ=0 bei max_c β_c≤8. Gegenlesung hierzu: `gegenlesung-13-3-pi-vier-werkzeuge.md`, Kurzantwort 2, TZ §§2–3. Dieser Eingang ist im letzten Schritt wesentlich.
- `chatgpt-13-3-pi-vier-rest.md` §2 zur gemeinsamen Ausgabebilanz. Die hier benutzte kleinere Quotientenform wird in §4 direkt aus Fables Satz 1 hergeleitet.
- `chatgpt-13-3-stationaritaet.md` §§3–5 gelesen; die dortigen Koeffizientenhüllen, der Einzel-Slot-Schluss und der Hasse-Satz werden **nicht** als Eingänge benötigt. Auch die Schranke dim G≥4+t, das Kontraktionsmodell von TZ §§4–6 und die engere Stiftform sind für dieses Ergebnis entbehrlich.

**Übernommen, Notation.** A=F₂³, X=F₂¹³, E=A⊗X. P₁,P₂ sind die beiden nichtnulligen Paketpunkte, T=F₂² mit Labels e₁,e₂. Pro Farbe c ist

```
D_c = B_c ⊕ <P₁⊗r_{1c}, P₂⊗r_{2c}>,
λ_c : D_c → T, ker λ_c = B_c,
β_c = dim B_c = 7,   w_c = dim W_c = 7,
Ŵ_c = W_c + <r_{1c},r_{2c}>,  t_c = dim(Ŵ_c/W_c).
```

D_c hat Dimension neun; B_c ist von einfachen Tensoren aufgespannt. Ein Basis-Ω besitzt unabhängige linke Punkte p,q, also drei verschiedene nichtnullige Farbwerte (p,q,p+q), rechte Werte (x,y,x+y) und Labels (a,b,a+b). Aktive Schlüssel sind (p,q,a,b) mit (a,b)≠(0,0). Sie sind in einer Basis mit maximalem κ₀ paarweise verschieden: Die Summe zweier Produkte mit gleichem Schlüssel wäre ein inaktives Ω und könnte eines ersetzen. 16−κ₀≥8 verschiedene aktive Schlüssel sind nötig. Die gesamte generische Keilabbildung σ:T→Λ²A_F⊗M (F=F₂(z)) ist linear, und für jeden einfachen Tensor P⊗v∈D_c mit Label a gilt P∧σ(a)=0. Die Bedingung gilt auch für einfache Farbvertreter, die nicht als gewählte Ω vorkommen, denn die gewichtete Keilabbildung faktorisiert über λ_c. Diese Tatsache folgt aus der in TZ §2 hergeleiteten Keilgleichung auf V und der Definition von D_c als Projektion von V.

Fables Klassenraum ist E_Y=B^E⊕S, Dimension 23, mit B^E=Σ_c B_c und S aus den beiden Paketsummen. Die 16 Ω liefern eine Basis des Quotienten E/E_Y. Die Eingänge werden nicht als neue unabhängige Gegenlese der ganzen Kette ausgegeben.

## 1. V1 vor der Benutzung

**Hergeleitet.** Eine rechts direkte Farbe hat Ŵ_c-Dimension dim D_c=9. Die neun Rechten einer Basis aus sieben reinen Tensoren und zwei Paketvertretern sind dann unabhängig. Vergleich ihrer Koordinaten zeigt: Ein einfacher Tensor mit einem Nichtnulllabel kann nur an einem der zu diesem Label gehörigen Paketpunkte sitzen. Bei verschiedenen P₁,P₂ kommen am Punkt P_i nur Label e_i und null vor. Bei gleichen Paketpunkten P sind alle Labels an P möglich, außerhalb nur null. Dies ist genau (R2) aus Fable/der Gegenlesung §1.3, ohne Starrheit der Fünferfarbe.

Sind nun zwei Farben a,b rechts direkt, wähle eine Fano-Gerade durch beide Paketpunkte (bei gleichen Punkten eine beliebige solche Gerade). Nach dem übernommenen Außengeradensatz existiert ein aktives Basis-Ω, dessen linke Ebene nicht diese Gerade ist. Höchstens einer seiner drei Farbpunkte liegt auf der Gerade, also können nicht beide direkten Farben Nichtnulllabel tragen. Beide null ist wegen der Nullsumme der Labels und Aktivität ebenfalls unmöglich. Genau eine direkte Farbe hat daher einen Nichtnullwert am Paketpunkt, und die dritte Farbe hat denselben Labelwert an einem anderen Punkt. Bei verschiedenen Paketpunkten ist das Label e_i, bei gleichen Punkten ein beliebiges Nichtnulllabel. Hilfssatz K (via Lemma H, Gegenlesung §1.3) zieht die entsprechende Linearkombination der Paketrechten in W_c. Somit t_c≤1. Insbesondere fällt (2,2,2). V1(b) ist damit hergeleitet, nicht nur aus der vermuteten Skizze übernommen.

Im Folgenden wird V1 sogar verschärft: Der direkte Schlüsseltest von §3 erfasst alle acht geordneten t-Muster einschließlich (2,2,2) selbst.

## 2. Der neue Hebel: die einzige Rechtsrelation

### 2.1 Die vollständige Punkt-/Labelmenge

**Hergeleitet.** Wähle eine einfache Basis P_j⊗u_j, j=1,…,7, von B_c, und ergänze durch die zwei Paketvertreter. Da w_c=β_c=7, sind u₁,…,u₇ binär unabhängig. Die neun Tensoren sind eine Basis von D_c. Schreibe ihre linken Punkte als d_h (h=1,…,9), ihre Rechten als v_h. Die beiden letzten Basisplätze sind die Pakete. Es gilt:

- Ist t_c=2, so sind alle neun v_h unabhängig; es gibt nur die in §1 angegebene lokale Punkt-/Labelmenge.
- Ist t_c=1, so hat die Abbildung F₂⁹→Ŵ_c, e_h↦v_h, einen eindimensionalen Kern, erzeugt von genau einem Nichtnullvektor s. Die beiden letzten Bits von s ergeben ein Nichtnulllabel I∈T, weil die ersten sieben Rechten unabhängig sind. Genau I erzeugt den Kern von T→Ŵ_c/W_c. Nenne S={d_h:s_h=1} die **Punktmenge** dieser einen Rechtsrelation (Mehrfachvorkommen werden hier nicht gezählt).

S enthält mindestens zwei verschiedene Punkte. Sonst wäre Σ_{s_h=1} d_h⊗v_h=P⊗Σ_{s_h=1} v_h=0, eine nichttriviale Relation der Basis von D_c.

Sei P⊗v∈D_c ein einfacher Tensor mit Label t. Wähle einen Lift v=Σ_h a_h v_h. Die Darstellung in der Basis von D_c sei Σ_h b_h d_h⊗v_h, wobei (b_8,b_9)=t (Bitnotation mit 1,2 für e₁,e₂). Tensorieren der Kernfolge mit A liefert genau

```
b_h d_h + a_h P = s_h Z       für alle h,                    (*)
```

mit einem gemeinsamen Z∈A. Modulo <P> gibt es zwei Fälle.

1. Z∈<P>. Dann ist für jeden b_h=1 der Punkt d_h=P. Für die Paketstellen heißt das: t_i kann nur bei P_i=P gesetzt sein. Dies sind genau die lokalen Labels. Sie sind tatsächlich realisierbar, durch Addition der Paketvertreter am selben Punkt.
2. Z∉<P>. Für **jede** Stelle mit s_h=1 muss b_h=1 sein, d_h≠P und d_h≡Z mod <P>. Es gibt genau zwei solche Punkte, Z und Z+P. Weil S mindestens zwei verschiedene Punkte enthält, gilt zwingend S={Z,Z+P}. Folglich ist P die Summe der beiden Punkte von S. Das ist der **einzige mögliche fremde Punkt** R. Für die Paketstellen mit P_i≠R muss t_i=s_{7+i} gelten. Bei P_i=R und s_{7+i}=0 kann t_i frei sein (lokales zusätzliches Label). Dieser Fall ist nicht nur notwendig: Wähle Z als einen der beiden Punkte von S, setze die Koeffizienten b_h auf dem Relationsträger gleich 1, bei übrigen Punkten außer R gleich 0, und bei lokalen Paketplätzen am R entsprechend der freien Wahl. Jede Gleichung (*) lässt sich dann durch a_h∈F₂ erfüllen. Ein Nichtnulllabel garantiert, dass der erhaltene Tensor nicht null ist, weil er eine nichtleere Basisdarstellung in D_c hat.

Damit gilt exakt:
- Falls |S|≥3: keine fremden Labels.
- Falls S={U,V}, U≠V: Es gibt den einen fremden Punkt R=U+V, und dort genau die zusätzlich zugelassenen Labels t mit t_i=I_i an allen Paketstellen P_i≠R. Die gesetzten Paketbits von I müssen Punkte in {U,V} haben.
- Die lokalen Labels bleiben immer vorhanden.

Diese Aussage hängt weder an der Zahl der inaktiven Ω noch an den Inaktivbreiten oder einer Punktdirektheit der *ganzen* Farbhülle. Sie ist eine direkte Fano-Version der Kollision aus Hilfssatz K und Lemma H, hier wegen nur einer Rechtsrelation stärker: pro Farbe gibt es höchstens einen Ort einer fremden Labelklasse. Es dürfen nicht alle möglichen Fremdorte verschiedener Ω unabhängig gewählt werden.

### 2.2 Endliche Darstellung und Normalisierung

**Hergeleitet.** GL(A) ist transitiv auf geordneten Paaren verschiedener nichtnulliger Punkte und auf einzelnen Punkten. Wir dürfen somit P₁=1, P₂=2 bei verschiedenen Punkten und P₁=P₂=1 bei gleichen Punkten setzen (Fano-Punkte binär 1,…,7, Addition XOR). Keine Farbpermutation wird zur Reduktion der t-Muster benutzt; alle acht geordneten Muster werden durchlaufen.

Ein Modell einer Farbe ist genau (I,R,L), L die Menge der erlaubten (P,t). Bei t=2 gibt es ein Modell I=R=0. Bei t=1:
- Für I=1,2,3 erzeuge L=L_lokal mit R=0 (der Fall ohne Fremdort).
- Für alle ungeordneten Paare U,V aus den sieben Punkten, die sämtliche durch I markierten Paketpunkte enthalten, füge die nach §2.1 zugelassenen Paare am Punkt R=U+V hinzu.

Dies liefert 16 Modelle einer t=1-Farbe für verschiedene Paketpunkte und 21 für gleiche Paketpunkte. Bei unterschiedlichen tatsächlichen rechten Relationsträgern kann dasselbe Modell entstehen. Die Vollständigkeit des Tests benötigt nur die Vollständigkeit dieser Punkt-/Labelmodelle, nicht eine Aufzählung aller rechten Vektoren in X.

**Nachgerechnet (zweiter, direkter Tensortest).** `pruefer.py`, Funktionen `direct_label_set` und `verify_options`, bauen tatsächlich einen 9-Generator-Tensorraum in A⊗F₂⁸ bzw. A⊗F₂⁹ auf. Für jedes I und jede mögliche Punktmenge S des Rechtsträgers (mit allen markierten Paketpunkten und |S|≥2) wird eine normalisierte Relation mit genau diesen Punkten gebildet: ein markierter reiner Platz pro noch nicht durch die markierten Paketplätze erfasstem Punkt; weitere unmarkierte reine Plätze beliebig. Der Quotient F₂⁹/<s> wird explizit gebildet. Die sieben reinen Rechte haben Rang sieben und der Tensorraum Rang neun, jeweils assertiert. Alle 512 Summen der neun Basisvektoren werden direkt daraufhin untersucht, ob sie ein einfaches P⊗v sind und welches Label sie besitzen. Für verschiedene Paketpunkte sind es 158 Punktmengen, für gleiche 189. Die Mengen der (I,R,L) stimmen **exakt** mit der Formel aus §2.1 überein (16 bzw. 21). Der direkte Test überprüft die Punktmengen-Normalform, nicht alle Rohvektoren von X; deren Reduktion liefert (*).

## 3. Gemeinsame Schlüsselzählung

**Hergeleitet.** Für ein Tripel L₀,L₁,L₂ zählt das Programm alle 42 geordneten unabhängigen Paare p,q und 15 aktiven Labelpaare a,b, für die

```
(p,a) ∈ L₀,    (q,b) ∈ L₁,    (p+q,a+b) ∈ L₂.
```

Das ist zunächst eine Übermenge der tatsächlich realisierbaren Schlüssel, aber jeder Basis-Ω-Schlüssel liegt darin. Nötig sind mindestens acht verschiedene. Die verschiedenen Farben werden durch die beiden Summen gekoppelt; sie dürfen nicht separat ihr größtes Schlüsselangebot wählen.

**Nachgerechnet.** Vollständige Maxima (jedes Muster mit jeder Farbreihenfolge wurde gerechnet):

| t-Muster bis auf Reihenfolge | max. Schlüssel, P₁≠P₂ | max. Schlüssel, P₁=P₂ |
|---|---:|---:|
| (2,2,2) | 0 | 0 |
| (2,2,1) | 2 | 2 |
| (2,1,1) | 5 | 5 |
| (1,1,1) | 10 | 9 |

Die ersten drei Muster können daher bei keinem κ₀≤8 vorkommen. Für (1,1,1) erreicht eine Teilmenge die notwendige Schlüsselzahl: 744 von 4.096 Modellen mit verschiedenen Punkten, 1.926 von 9.261 mit gleichen Punkten. Das sind Modellzahlen, keine Anzahl von Tensorrealisierungen.

## 4. Der gekoppelte Querquotient in allen drei Farben

**Hergeleitet aus Fables Satz 1.** Es verbleibt t_c=1 für jede Farbe c. Sei

```
Q_c = E / ((A⊗W_c) + E_Y).
```

Da dim E=39, dim(A⊗W_c)=21, dim E_Y=23 und B_c⊂(A⊗W_c)∩E_Y Dimension sieben hat, gilt

```
dim Q_c ≥ 39 − (21 + 23 − 7) = 2.
```

Die 16 Ω-Klassen aus Fable Satz 1 spannen E/E_Y, damit auch Q_c auf. Nach demselben Satz hat jede Klasse einen Vertreter in A⊗Ŵ_c. Die Bilder der inaktiven Ω verschwinden in Q_c (der rechte Hauptwert liegt in W_c und die Labelkorrektur ist null). Die aktiven Ω müssen also Q_c aufspannen.

Identifiziere Ŵ_c/W_c mit F₂ durch die eindeutige Nichtnullform χ_c:T→F₂ mit Kerngerade <I_c>, I_c aus §2. Für jedes Label t sei

```
C_c(t) = Σ_{i=1,2} t_i χ_c(e_i) P_i ∈ A.
```

Auf einem möglichen Schlüssel (p,q,a,b) setze ℓ=(p,q,p+q), T_c=(a,b,a+b). Die rechte Komponente modulo W_c ist ein Bit ρ_c, genau bestimmt durch ℓ_c ρ_c=C_c(T_c). Das Programm verlangt diese Gleichung sogar explizit; sie folgt schon aus dem echten Punkt-/Labelmodell. Nach den drei Vertreterformeln von Fables Satz 1 ist das Bild der **gleichen** Ausgabeklasse in A⊗(Ŵ_c/W_c) gleich

```
z₀ = q ρ₀ + C₀(b),
z₁ = p ρ₁ + C₁(a),
z₂ = q ρ₂ + C₂(b).
```

Die drei Ausgaben dürfen also nicht beliebig gewählt werden. Jeder dieser binären Dreiräume bildet sich linear nach Q_c ab. In jeder Farbe muss deshalb der Spann aller z_c aus dem großzügig erlaubten Schlüsselvorrat Rang **mindestens zwei** haben. Die tatsächliche Auswahl aus diesem Vorrat kann diesen Rang nicht erhöhen. Dieser notwendige Test benutzt alle drei Farben und die Formeln des echten Klassenraums; er kommt ohne ein separates Stiftmodell aus.

**Nachgerechnet.** 324 der 744 bzw. 1.296 der 1.926 Modelle erfüllen diese drei Rangbedingungen. Genauer: bei verschiedenen Punkten 306 mit acht und 18 mit zehn Schlüsseln nach dem Quotientenfilter, bei gleichen Punkten 1.296 mit acht. Für den letzten Schritt wird der ganze verbleibende Vorrat berücksichtigt, nicht eine handgewählte Teilmenge.

## 5. Gemeinsamer Normalenraum: alle verbleibenden Modelle fallen

**Hergeleitet.** Identifiziere Λ²A mit A* über die binäre Volumenform. Ein binärer skalarer Keilkoeffizient ist dann ein Paar (n₁,n₂)∈A*². Für einen Punkt-/Labelvertreter (P,t) gilt zwingend

```
P · (t₁ n₁ + t₂ n₂) = 0.                                  (N)
```

Wesentlich: (N) gilt für **alle** einfachen Farbvertreter in D_c, auch wenn sie nicht in einem ausgewählten Ω vorkommen (TZ §2, siehe §0). Die in §2 exakt beschriebenen Fremdvertreter daher nicht bloß als mögliche Schlüssel behandeln, sondern auch als echte lineare Bedingungen auf den gemeinsamen Keil.

Für jede der 324 bzw. 1.296 Modellkombinationen liste alle 8² binären Paare (n₁,n₂), die (N) für sämtliche drei Punkt-/Labelmengen erfüllen, insbesondere P_i·n_i=0. Nenne den Spann aller darin auftretenden Normalenkomponenten N. Das ist ein exakter binärer linearer Test. Jede Koordinate der F-wertigen gemeinsamen Keilabbildung σ erfüllt dieses binäre Gleichungssystem. Sein F-Lösungsraum ist die Skalarkörpererweiterung des binären Lösungsraums. Daher gilt σ(T)⊂N_F⊗M. Wir benötigen keinerlei Gradannahme über den beweglichen Generator, keinen Separabilitätsschluss und keine obere Schranke für seine Koeffizientenhülle.

**Nachgerechnet.** In sämtlichen 324 bzw. 1.296 verbleibenden Modellen ist dim₂ N **genau eins**. Keines hat Rang≥2. (Das Programm berechnet N, nicht separat für die drei Farben oder für die einzelnen Labels.)

**Hergeleitet, Anschluss an den übernommenen Ausschluss.** Ist f der Erzeuger dieser binären Normalengeraden, so liegt die ganze Keilabbildung σ(T) in Λ²ker(f)⊗M. Der Satz vom gemeinsamen binären Normalenpunkt (TZ §2, Gegenlesung der Werkzeuge) erzwingt σ=0. Das gilt auch, wenn ein Paket mit Nullkeil außerhalb von ker(f) liegt. Nun gilt wegen β=(7,7,7) die Voraussetzung max β_c≤8 des Ausschlusses von TZ §3. Also kann σ=0 hier ebenfalls nicht vorkommen. Damit ist jedes Modell von (1,1,1) ausgeschlossen.

Der gesamte Schluss verwendet nur die in §0 angegebenen Eingänge. Keine Fano-Gerade oder Relation wurde aus einer inaktiven Basis abgeleitet; die Maximalwahl von κ₀ liefert lediglich die einheitliche Zahl von mindestens acht verschiedenen Schlüsseln. Daher gilt er zugleich für κ₀=0 und für alle übrigen Zeilen der Klasse.

## 6. Register und genaue Reichweite

**Nachgerechnet.** Eingabe `fable-13-3-rest/rest-nach-farbquotient.jsonl`, Git-Blob 117f93375edff4399d6f42ade2fd10b137485ce8, 71 Zeilen und 3.791 Breitensignaturen. Das Programm erkennt die Klasse ausschließlich über β=w=(7,7,7). Es entfernt **alle** und **nur** diese Signaturen, berechnet die Keilmaske jeder verbleibenden Zeile neu, und lässt jede Signatur anderer Klassen unverändert.

| κ₀ | entfallene Signaturen der Klasse 14 | verbleibende der Klasse 14 |
|---:|---:|---:|
| 0 | 1 | 0 |
| 1 | 1 | 0 |
| 2 | 2 | 0 |
| 3 | 4 | 0 |
| 4 | 8 | 0 |
| 5 | 13 | 0 |
| 6 | 20 | 0 |
| 7 | 17 | 0 |
| 8 | 2 | 0 |
| Summe | 68 | 0 |

Da die Beta-/w-Listen hier alle (7,7,7) sind, gibt es pro betroffener Zeile genau eine solche Signatur. Zwei vollständige Zeilen werden dadurch leer:
- (κ₀,j,r,e,b,D)=(8,13,(7,7,7),(0,0,0),0,21);
- (κ₀,j,r,e,b,D)=(7,13,(7,7,7),(0,0,0),0,21).

Für das gesamte Eingangsregister ergibt der isolierte Schritt 69 Zeilen und 3.723 Breitensignaturen; diese beziehen sich **ausschließlich** auf die gleichzeitigen Eingangsdaten dieses Auftrags, nicht auf möglicherweise inzwischen erfolgte Ausschlüsse anderer Sitzungen. Es ist kein neuer Test der anderen Klassen. Klasse 14 hat keine überlebende Modellzeile und es gibt keine Konfiguration, die alle hier angegebenen notwendigen Tests besteht. Die zwei leeren Zeilen und sämtliche entfernten Signaturen liegen gesondert im ZIP.

## 7. Prüfer und Reproduktion

**Nachgerechnet.** Gesamtumfang: ein eigener Python-Prüfer mit zwei logisch unterschiedlichen Kontrollen der Punkt-/Labelmodelle (Formel und direkte Tensoralgebra), Schlüsselzählung, Quotientrang, gemeinsamer Normalenraum und Registerfilter. Nur Standardbibliothek; kein Zufall. `run.sh` ruft ihn auf und vergleicht am Ende fünf erzeugte Dateien bytegenau mit `ref/`. Auch mit `PYTHONSAFEPATH=1` endet der vollständige Lauf mit Exitcode 0. Gemessene Wandzeit **0,726 Sekunden**. Keine Subagenten, kein Lean-Lauf, keine Repo-Änderung.

```sh
unzip chatgpt-13-3-klasse-siebensiebensieben.zip
cd chatgpt-13-3-klasse-siebensiebensieben
PYTHONSAFEPATH=1 ./run.sh
```

Dateien: `pruefer.py`, `input.jsonl` (Originalsnapshot), `run.sh`, `ref/lauf.txt`, `ref/removed.jsonl`, `ref/rest.jsonl`, `ref/emptyrows.jsonl`, `ref/models-rest.jsonl` (leer). Das Programm erzeugt dieselben Dateien im Hauptverzeichnis und vergleicht sie; die Veränderungen sind nicht von Hand in eine Tabelle eingetragen.

**Einordnung.** Der neue Satz ist die genaue Punkt-/Labelgeometrie einer Farbhülle mit unabhängigen reinen Rechten und genau einer zusätzlichen Rechtsrelation. Er ersetzt im vorliegenden Fall die aufwendige Suche nach gemeinsamen beweglichen H-Generatoren. Die aus Fables Klassenraum folgende Quotientbedingung und der bereits vorhandene gemeinsame Normalenpunkt-Ausschluss genügen dann. Die Idee ist nicht auf den Achterrand beschränkt. Es wurde jedoch gemäß Auftrag kein anderer Profiltyp damit getestet.
