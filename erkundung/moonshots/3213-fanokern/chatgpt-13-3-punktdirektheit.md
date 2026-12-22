Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: Punktdirektheit durch Vererbung des H-Raums

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Auftrag `erkundung/moonshots/3213-fanokern/auftrag-chatgpt-13-3-punktdirektheit.md` von main vollständig gelesen (Blob c4016ef5d61866f36de45ac0e0ac58dcec87543b). Repo nur gelesen. Keine spätere Hebung wiederholt, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Ein rechter Linienschnitt mit zwei Pfaddimensionen vererbt den gesamten generischen H-Raum isomorph.** Insbesondere bleiben n und k_H exakt gleich, nicht nur eine Untergrenze. | hergeleitet | g=0; der Schnitt und alle ursprünglichen Faktoren binär; keine binäre Ausrichtung von H erforderlich |
| Bei f(U)=2 im Profil 13.3 hätte der Quotient Länge 59 und das Profil **C₁₂**, nicht A₁₂ oder B₁₂. | hergeleitet aus DIM, Lemma F und dem quadratischen Rangbudget | Nur die Untergrenze 59 über jedem Körper und allgemeine Rahmenlemmata |
| Der **profilweise Ausschluss von C₁₂** benötigt weder R₂(11)≥55 noch R₂(12)≥60. Die scheinbar kritische Verwendung von B4 bei j=1 entfällt mit Opus' Punktsumme 18; die Lift-Budgets brauchen nur kleine Schnitte. | Abhängigkeitsuntersuchung hergeleitet; Fallbeweise und Programme übernommen mit Fundstellen | Die acht C₁₂-Reste, ausdrücklich ohne A₁₂ und ohne E₁₁-Gesamtausschluss |
| **f(U)≤1 für jede rechte Linie U in 13.3**, also die volle frühere Punktmaske, auch vor der binären Ausrichtung von H_v. | hergeleitet, bedingt auf die profilweisen C₁₂-Ausschlüsse in §3 | Alle π′, alle θ des Nichtmodulprofils; keine Annahme reiner Pfade für den Satz nötig |
| Die Lösung hängt weiterhin an den vorhandenen C₁₂-Rechnungen, besonders den beiden Grad-eins-Lifts von Nr. 2. | übernommen, Abhängigkeitsbefund | Kein neuer C₁₂-freier Kurzbeweis und kein Nachbau dieser Programme |

**Kurz:** Der Umweg über den allgemeinen Rang 60 und damit über A₁₂ ist vermeidbar. Entscheidend ist, dass der hypothetische 59er nicht irgendein 59er wäre. Er erbt alle vier H-Abbildungen und gehört ausschließlich zum Profil C₁₂. Dessen tatsächliche Ausschlusskette habe ich auf die Rang-Eingänge zurückverfolgt. Die einzige unmittelbare Verwendung von Punktdirektheit aus der 55 im singulären Fünfer-Test ist durch die bereits gelaufene schwächere Punktsumme 18 ersetzbar; die übrigen benutzten Einsetzpreise betreffen kleine Restbreiten. Somit ist eine Herleitung ohne die beiden verbotenen **Rang-Untergrenzen** möglich. Das ist keine neue unabhängige Verifikation des C₁₂-Fallbeweises.

## 0. Eingänge und Bezeichnungen

**Übernommen:**
- `fable-beweisarchitektur-m13.md` (FA) §§0,3,6.1 (Blob 9b4fc26c544a15d0176a7b86186fa601f250f634), `opus-gegenlesung-produktspann.md` Teil 1, und `chatgpt-straffe-kette-13-3.md` (SK) Teil 2 (Blob 3888d6a5a4c888219ad37dd73bb98dbc2e55588c). Hier nur die Pfadabbildung, Satz I, die Quotientenregel Lemma S, und g=0,n=4,d=1,e=0 des Profils 13.3; **keine** der Punktmasken oder inaktiven Kernzählungen.
- `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` (OF) §§1–3 (Blob 6fe7a0061d956b873b9da2d895b34e892085d852): Lemma F, Folgerungen s=0 und Diagonalverlust null, insbesondere §3.4 (d=0,n=4,m=12 unmöglich).
- `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` §1 (Blob c70aced3469a9422c084b7547aa3143736298066): 2g≤d+e; Herleitung auch in FA §2. DIM und die Rahmendimensionen aus `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, `erkundung/chatgpt-m12-defektreduktion.md` §§2–3.
- Der allgemeine Rang 59 in Breite 12, 54 in Breite 11 aus `erkundung/stand.yml` (r-3212, r-3211). Die binären Schranken 45 und 50 gemäß Atlas §1. Für die kleinen Hilfsquotienten im C₁₂-Profil die alten Ränge 6 und 11 in Breite 1 und 2, wie in `erkundung/a10-a12/fable-beweisarchitektur.md` §3 ausdrücklich getrennt von den Induktionsrängen 55 und 60 angegeben.
- Der zu prüfende Nutzungsatlas `chatgpt-13-3-ohne-fuenfundfuenfzig.md` (Blob 11cc075b0a8efa5ff6fe20859a7c4056a08c9688) §§1,6,7. Die C₁₂-Quellen werden unten einzeln zugeordnet. Ein Bezug auf die Schlusszeile „R₂(12)=60“ in einer älteren Lesenotiz ist kein Eingang.

Schreibe A=F₂³, X=F₂¹³, E=A⊗X; R ist der Produktspann der 64 binären Rang-eins-Produkte, Π ist die Pfadabbildung, V=Π(R)≤E³, τ(E)=ker Π. Vollständiges Brent bedeutet τ(E)⊆R, also R=Π⁻¹(V). Hier dim V=25. Die Produktunabhängigkeit folgt auch schon aus der unteren Schranke 64 über jedem Körper (B-043); sie steckt im Profileingang.

Die drei binären Farben sind c=0,1,2. Für U≤X:

    f(U)=dim_F₂ ( V ∩ (A⊗U)^3 ).

Beachte: Der Satz unten benutzt f(U) selbst, nicht nur den von reinen Pfaden erzeugten Teil dieses Schnitts. Ein reiner Pfad in Farbe c am Punkt P ist (P⊗r)_c. Zwei solche unabhängigen Pfade über derselben rechten Linie erzwingen erst recht f(U)≥2.

## 1. Neuer Vererbungssatz für H_v

### 1.1 Normierungsfreie Form

**Hergeleitet aus FA Satz I und dem Pfadwörterbuch.** Arbeite mit dem generischen inneren Argument v=(1,z) über einem Funktionenkörper F der Charakteristik zwei. Für einen ursprünglichen binären Faktor seien l_t(v)=A_t v und q_t(v)=B_t^T J₂ v (J₂ vertauscht die beiden Koordinaten). Beide liegen in den entsprechenden Skalarkörpererweiterungen. Setze

    S_v = span_F { l_t(v) ⊗ q_t(v) : t } ⊆ A_F ⊗ X_F.

Die gewöhnliche Auswertung ev_v:V_F→S_v ist linear, weil der Pfad die drei quadratischen Auswertungen an den binären inneren Punkten enthält. Konkret gehören die Gewichte (s(s+t), t(s+t), st) zu v=(s,t) in der Konvention (1,0),(0,1),(1,1). Ihr Reihenwechsel ist unerheblich. Bei g=0 ist ev_v injektiv: nach FA §3 ist dim S_v=dim V−g=25. Dieser Rang ist dieselbe Größe wie dim S=dim JP₁ in der Rahmennotation (Zeilen- bzw. Spaltenrang derselben Matrix). Rohwerte statt normierter Werte erhält man durch invertible Stellenskalierung und äußeren Basiswechsel.

Definiere den Raum linearer Abbildungen

    H_v^map = { T:X_F→A_F : wedge(id_A⊗T)(S_v)=0 },

wobei wedge(P⊗Q)=P∧Q. Das bedeutet für jede ursprüngliche Stelle l_t(v)∧T(q_t(v))=0. Er ist isomorph zum H-Raum des bewegten Rahmens: Wähle eine äußere Basis mit erster Koordinate von l_t(v) für alle Stellen ungleich null, normiere l_t=(1,a₁,t,a₂,t), mit der inversen Skalierung der q-Zeile. Dann ist T(q_t)=l_t h_t genau die Bedingung, dass der Spaltenvektor h=(h_t) in J liegt und a₁h,a₂h ebenfalls in J liegen. Die Injektivität der q-Auswertung (dim J=m aus Brent) garantiert, dass die drei linearen Rechtsformen eindeutig zu h existieren. Deshalb dim_F H_v^map=n. Insbesondere braucht T nicht über F₂ definiert zu sein. k_H ist der Rang der gemeinsamen Auswertung der drei Koordinatenformen aller T; er ist dim HP₁=dim des Spanns dieser Rechtsformen.

Damit lässt sich der gesamte bewegte H-Raum ohne jede seiner späteren Normalformen vergleichen.

### 1.2 Linienschnitt

**Satz P (hergeleitet).** Sei U=⟨r⟩ binär, r≠0; die Pfadauswertung sei generisch injektiv und f(U)≥2. Dann gilt

    T(r)=0 für alle T∈H_v^map,

und für den projizierten Produktspann auf X/U gilt mit q:X_F→(X/U)_F

    H_v^map = { T' ∘ q : T' ∈ H_v'^map }.        (P)

Insbesondere n′=n und k_H′=k_H. Es ist egal, ob V∩(A⊗U)^3 von reinen Pfaden erzeugt ist.

**Beweis (hergeleitet).** Die Auswertung des Schnitts f(U) liegt in A_F⊗U_F und ist wegen g=0 injektiv. Wähle zwei unabhängige ausgewertete Vektoren P⊗r,Q⊗r darin. P,Q dürfen vom Parameter abhängen; ihre Unabhängigkeit gilt über F. Für T∈H_v^map folgt

    P∧T(r)=0,   Q∧T(r)=0.

Also ist T(r) zugleich Vielfaches zweier unabhängiger Außenvektoren, somit null. Dies zeigt die Faktorisierung **jeder** generischen H-Abbildung durch X/U.

Die Pfadabbildung kommutiert mit q in allen drei Kanälen. Auch die Auswertung kommutiert mit q. Der generische S_v'-Raum eines Verfahrens, dessen Produkte eine Rang-eins-Basis des projizierten Produktspanns sind, ist daher genau (id_A⊗q)(S_v): Die Pfad- und die Auswertungsabbildung sind auf den Produktkoeffizienten linear. Jede faktorierte Abbildung T' erfüllt also die Keilbedingung auf S_v'. Umgekehrt erfüllt jede Abbildung T' mit dieser Eigenschaft nach Rückzug die Keilbedingung auf S_v. Die Faktorisierung ist eindeutig, weil q surjektiv ist. Dies ergibt (P) in beiden Richtungen. Die Koordinatenformen aller T' ziehen sich injektiv auf die entsprechenden Formen aller T zurück; deshalb bleibt auch deren gemeinsamer Spannrang k_H exakt gleich. QED.

**Hergeleitet (Kontrolle der Rahmenwahl).** Die Beweisformulierung benutzt keine spezielle Normierung und keine Wahl einer Basis von H. H_v^map wird als Keilkern auf S_v definiert. Bei einem anderen generischen inneren Parameter wird lediglich der rational definierte Kern umparametrisiert. Wählt man für das projizierte Verfahren den im Repo benutzten bewegten Rahmen, so ist dessen innere Richtung ebenfalls transzendent (OF §2.2); der generische Rang hängt nicht von der Umparametrisierung ab. Der äußere Wechsel conjugiert nur die linearen Abbildungen, während Stellenskalierungen die Keilbedingung nicht ändern. Daher gelten die verglichenen n,k_H im jeweils zulässigen bewegten Rahmen der beiden Verfahren. Insbesondere wird *nicht* die spätere Binarität oder Surjektivität der H-Auswertung in 13.3 unterstellt.

**Bemerkung (hergeleitet).** Bei zwei unabhängigen reinen Pfaden liefert der bekannte Anschauungsweg dieselbe Rechnung: Sind die äußeren Punkte verschieden, muss jede Auswertung von r null sein. Derselbe Punkt in zwei Farben würde wegen g=0 bzw. der Injektivität der Auswertung einen Kernvektor liefern, und derselbe Punkt in derselben Farbe gibt keinen zweiten unabhängigen Pfad. Satz P umgeht sogar diese Fallunterscheidung.

### 1.3 Der geerbte Quotient hat Länge genau 59

**Hergeleitet.** Aus der erlaubten Untergrenze 59 und Lemma S bei j=1:

    f(U) ≤ 64 − 3 − 59 = 2.

Angenommen f(U)≥2, dann f(U)=2. Im quotientierten Produktspann R′ ist die Zielausgabe τ(A⊗X/U) enthalten und die Zahl der wegfallenden Dimensionen ist genau 3+f(U)=5: Auf der Produktkernschicht liegen genau die drei Ausgaberichtungen über U, und das Pfadbild dieses Kerns ist der gesamte Pfadschnitt (FA / Fable Lemma S). Daher

    dim R′=59, dim V′=23.

Eine Basis aus den projizierten Rang-eins-Produkten liefert eine echte binäre Brent-Zerlegung der Länge 59. Die Ausgabeformeln existieren, weil alle Zielscheiben im Spann liegen. Es wird nicht angenommen, dass einfach nur fünf ursprüngliche Produkte verschwinden oder dass die alten Ω/Y-Stellen dieselbe Basis liefern. Genau das Auswählen einer Basis der projizierten Produkte ist notwendig.

Satz P gilt deshalb für diesen Quotienten und liefert n′=4, k_H′=k_H. Dieser Teil ist vollständig unabhängig von A₁₂, B₁₂, C₁₂ und von jeder kleineren exakten binären Ranguntergrenze.

## 2. Der geerbte 59er ist ausschließlich C₁₂

**Übernommen.** Rahmeneingänge OF §§1–3, DIM (oben), Frobenius–Koszul §1: s′=0 und 2g′≤d′+e′ für binäre linke Originalfaktoren. Die letztere Ungleichung benutzt den Frobenius-Rang dim(J+a₁²J+a₂²J)=3m und die formale Multiplikation der linearen J-Relationen, nicht eine Ranguntergrenze bei kleinerer Breite. Die Zerlegung des Quotienten ist aufgrund R≥59 minimal, auch nach Körpererweiterung, also sind die allgemeinen Rahmeneingänge anwendbar (keine Nullterme).

**Hergeleitet.** Bei m′=12,r′=59 ist aus DIM bei s′=0

    n′=3+g′+d′+e′,
    h*′=4−2g′−3(d′+e′),
    dim S′=23−g′, dim C′=36+g′+d′.

Da n′=4 erhalten bleibt, folgt g′+d′+e′=1. Wegen 2g′≤d′+e′ ist g′=0. Folglich d′+e′=1 und h*′=1.

- A₁₂ mit n′=3 kann auf diesem Weg überhaupt nicht auftreten. Sein Ausschluss benutzt die Induktionsschranken in Fables Lemma S und wird hier **nicht** übernommen.
- Bei d′=0,e′=1 wäre der geerbte Quotient B₁₂. OF §1.3/§3.4 (übernommen): Im fehlerfreien d=0-Rahmen ist der quadratische H-Kern rein diagonal; Lemma F sperrt jeden solchen Kern. Also dim H′P₂=6n′=24 > dim S′=23. Hierfür braucht man keine 55. B₁₂ ist damit nicht möglich.
- Übrig bleibt einzig **C₁₂**, d′=1,e′=0,h*′=1,g′=0,n′=4,s′=0.

Das ist eine strengere Aussage als der bisherige Ansatz „es entsteht ein hypothetischer 59er“. Es entsteht ein 59er mit der vollständig geerbten H-Struktur. Kein Ausschluss eines A₁₂-Profils gebraucht.

## 3. Abhängigkeit des C₁₂-Profilbeweises: die 55 ist kein notwendiger Eingang

Dieser Abschnitt ist eine **Abhängigkeitsprüfung** der bereits im Repo vorhandenen C₁₂-Ausschlüsse, keine nachgeholte allgemeine Verifikation ihrer Prosa und keine neue Rechnung. Ich übernehme die benannten Fall-Ausschlüsse und ihre vorhandenen Prüfer, soweit ihre eigentlichen Voraussetzungen ohne die exakte 55 und 60 hergeleitet werden. Für den verlangten Ersatz ist das wesentlich: Man darf hier nicht einfach `R₂(12)=60` oder die zusammenfassende Lesenotiz als Satz benutzen.

### 3.1 Rahmenreduktion und gemeinsame Struktureingänge

**Übernommen (Fundstellen).** `erkundung/a10-a12/codex-astra-e11-c12-f2.md` §§1–3, §7 (Blob 1024f2c9c7229a646df68921a245ed8b3b5396d4), `chatgpt-c12-f2-e11-hebel.md` §§1–5, `antigravity-c12-reste.md` §§1–5, `opus-moonshot-c12.md` Tabelle/§§1,3. Dies sind Aussagen über das vorgegebene Profil mit dim J=12, dim S=23, dim C=37, n=4. Astra §2 leitet das Kubikbudget aus den zwölf unabhängigen Normalenspalten, der Dimension des linearen Relationskerns, dem formalen quadratischen Multiplikationsrang und den Y/Ω-Bilanzen her. Die zulässigen Hilfspaare sind (10,18),(11,20),(11,21),(12,23); §3 sperrt das erste durch die formalen Relationen, den binären Fano-Test und die Θ-Injektivität. Das verwendet nicht den Rang von <3,2,11>.

**Hergeleitet (Entkopplung des formalen E₁₁-Hebels).** Für die beiden Paare mit k_H=11 ist der lineare H-Kern eine Dimension R (Rang mindestens zwei nach K35a). Bei L=20 ist der quadratische H-Kern P₁R+FQ, bei L=21 P₁R. Wie in Opus, `opus-c12-eingaenge.md` Teile E1–E3 (Blob 1555d483eb45607482b91f96ea23942610e889ae), genügt für L=20 die Dimensionsrechnung: dim HP₃≤31, J=HP₁+Fg, dim C=37≤31+6, also Gleichheit und exakter kubischer Kern. Bei L=21 ist dim HP₃≤34, die einzige Komplementrelation Dg∈HP₂ kostet drei Dimensionen in gP₂, und wieder erzwingt 37≤34+3 Gleichheit. Bei k_H=12,L=23 sind J=HP₁, S=HP₂, C=HP₃; die Kerne in Grad zwei/drei sind ⟨Q⟩ und P₁Q. Teilerargumente modulo einer linearen Form, K35a und die Unabhängigkeit der zwölf Normalenspalten liefern die Nichtannullator-Lemmata. **Keine** dieser Aussagen setzt die Nichtexistenz des E₁₁-Verfahrens voraus.

Die von Helium/Dot zitierten *Beweisteile* aus `chatgpt-e11-f2-letzter-datensatz.md` §§3–5 (Blob babb6c377deab4066c4207517a51ceb42dac406a) sind ebenfalls zu unterscheiden vom Schlusssatz §6:
- Wedge der ersten Fehlersyzygie mit R, binäre Geradenfaktoren und die drei Rechtsformen beruhen auf den dort im C₁₂-Bericht eigens überprüften Dimensionsbudgets.
- Der abschließende ⟨2,2,3⟩-Test ist ein Zielspannargument: drei unabhängige Zielrichtungen modulo den inaktiven Rechtecken, höchstens zwei verbleibende Produkttypen. Er verwendet nicht einmal eine vorab zitierte Rangzahl für ⟨2,2,3⟩.
- Der Sonderfall aus Astra §5/§5.1 (u=2, binärer Punkt mit isolierter Form) wird in `antigravity-c12-reste.md` §4.1 mit den C₁₂-Dimensionen neu geprüft; seine 48 projizierten Ebenen werden durch fehlende Zielrichtungen ausgeschlossen. Auch dies ist ein lokaler Brent-Test, keine Verwendung der 55.
- In `chatgpt-c12-restfaelle.md` §2 wird der absorbierbare erste Fehler mit R Rang zwei durch genau diesen Drei-Rechtsformen-Beweis bzw. die nichtbinäre Nullpunktrechnung behandelt. Hier geht die E₁₁-Methode als algebraische Teilherleitung ein, nicht die E₁₁-Nichtexistenz.

Damit ist die oft verkürzte Abhängigkeitsangabe „C₁₂ über den E₁₁-Hebel“ nicht mit „C₁₂ aus R₂(11)≥55“ gleichzusetzen. Der Satz über den Gesamtrang E₁₁ bzw. dessen letzter Datensatz wird an diesen Übergängen nicht übernommen.

### 3.2 Kritische Stelle: der singuläre Fünfer-Test bei j=1

**Übernommen.** `fable-c12-neuer-ansatz.md` §2, Satz B4, benutzt tatsächlich die 55 bei einem rechten Linienschnitt. Die ursprüngliche Fassung von `chatgpt-c12-singulaere-projektion.md` §2 beruft sich darauf, um eine Punktsumme ≥20 zu folgern. Heliums `antigravity-gegenlesung-c12-singulaer.md` Lücke 1 zeigt, dass das sogar bei zugelassener 55 nicht ausreicht. Der entscheidende Folgebericht ist `opus-c12-j1-lauf.md` §1–2 (Blob 11abbecccb5e7c2cea69ff04232b388c04b4efd2), in dessen Arbeitsannahmen B4 zwar noch genannt wird, dessen endgültige Schranke aber ohne B4 bewiesen ist.

**Hergeleitet (reiner Ersatz).** Bei u=2, ℓ₀=0 und d_Ω=1 gilt (Satz A1,A2,A5 in Fables Vorbericht; E₁₁-Hebel §2):

    V_Y=B₁×B₂×B₃, sum dim B_c=21; B=B₁⊕B₂⊕B₃.
    B=⊕_{P∈PG(2,2)} P⊗W_P,
    W_P=⊕_c W_{P,c},  Σ_P dim W_P=21.

Diese beiden Direktheiten sind **Tensor-Direktheit**, nicht paarweise Trivialität der rechten Schnittmengen an verschiedenen Punkten. Die Farbdirektheit folgt aus g=0 und generisch injektiver Auswertung. Für die Punktdirektheit in der Tensor-Summe ist S_Y=C_Y unter D_i invariant; die sieben Projektivpunkte sind getrennte gemeinsame Eigenblöcke. Der Gesamtrang ist daher Summe der Zeilenränge dieser Blöcke. Zwei Farbanteile am selben P können wegen der Farbdirektheit keinen gemeinsamen rechten Vektor haben. Hierfür braucht man weder B4 noch die alte 55 noch das Relationengewicht ≥9 aus Fables Maschine.

Sei nun die gemeinsame binäre Auswertung Xi:X→A⊗D* mit einer binären Kernlinie K=⟨x₀⟩ (der J1-Fünferfall). Wenn x₀ in W_P für k verschiedene Punkte P liegt, dann sind die k Tensoren P⊗x₀ linear unabhängig, weil sie in verschiedenen direkten Summanden von B liegen. Also sind die P selbst linear unabhängig, somit k≤3. Daher

    Σ_P dim Xi(W_P) = 21−k ≥18.

Im projizierten Matrixmodell erhält man bei h=dim im M und D_P={m:mP=0}

    Σ_P(5−h+dim D_P) ≥18,
    Σ_P rk(m ↦ mP) ≤17.

Damit gibt es mindestens zwei Punkte mit Bildrang höchstens zwei (sonst hätten mindestens sechs Punkte Rang≥3 und die Summe wäre≥18). Dots Einbettung in die drei acht-dimensionalen Matrizenräume bleibt gültig. **Kein Schritt verwendet die Schranke k≤1 oder f₁≤1 in Breite 12.**

**Übernommen, nicht neu gerechnet.** Opus hat den vollständigen Lauf mit Schranke 18 durchgeführt, `opus-c12-j1-lauf/search4orb-j1.cpp`, Zeile 141:

    if(sum<18||X.n!=3*h-4)return;

Blob 1a9ef49529f5bc9dea1c4f5f3767b6bf1063244d. Die restliche Schleife prüft Rang und lineare Pfadklassen; es gibt keine anschließende Beschränkung auf rechte Punktüberschneidungen. Seine Ausgabe `ausgabe-j1-voll.txt` (§2) lautet nach übernommenem Lauf:

| Grad | gültige Koeffiziententupel | mit Signaturebene | nach Rang | linear kompatibel |
|---:|---:|---:|---:|---:|
|0|3 488 927|24 422 489|32 557|0|
|1|175 533|109 357 059|2 250|0|

Die bloße B4-Annahme kann daher aus dem Eingang dieses endgültigen Tests entfernt werden. Bei j=0 ist Xi injektiv und die Punktsumme 21 unmittelbar, unabhängig von B4. Der Originaltest `chatgpt-c12-singulaere-projektion/search.cpp` (Zeile 117) fordert sum≥21 und die exakte rechte Projektionsdimension 3h−3; beides folgt ohne exakte Rang-Eingänge. Damit bleibt der vorhandene Fünfer-Ausschluss in Nr. 4–6 erhalten.

Wichtig: Das ist **nicht** dieselbe Punktdirektheit wie in SK. Die hier benutzte lineare Unabhängigkeit der P⊗W_P im Tensorraum lässt Überschneidungen W_P∩W_Q im Rechtsraum zu. Sie entsteht aus d_Ω=1 und der Punktinterpolation; der Beweis ist also nicht zirkulär.

### 3.3 Weitere Einsetzpreise: gute Paare und Fano-Label

**Hergeleitet (Ersatz für alle benötigten kleinen Schnittpreise in den Atom-Lifts).** C₁₂ hat r=59,m=12. Ein Raum von 19,20 oder21 unabhängigen guten Pfaden benötigt rechte Breite ≥11: Läge ihr Rechtsraum in einem Teilraum der Dimension höchstens zehn, erweitere diesen auf Dimension zehn. Lemma S gibt für diesen Teilraum

    f₁₂,₅₉(U₁₀) ≤59−30−R(⟨3,2,2⟩) =18.

Die benutzte 11 ist der Rang der **Breite zwei**, nicht die 55 der Breite elf. Analog kann man für 21 gute Pfade sogar Breite zwölf folgern (j=11: 59−33−6=20), doch der tatsächlich gelaufene Filter braucht nur Breite ≥11. Die Vergrößerung eines kürzeren Rechtsraums auf U₁₀ verhindert insbesondere, dass man eine gleichmäßige Formel 2j−1 mit unbekanntem genauem Rang bei j=1 benutzen müsste.

Diese Rechnung ersetzt den Verweis auf „alle Rangwerte bis 11“ in `chatgpt-c12-gemeinsamer-lift.md` §2, Absatz gute Paare (Blob 7c713f0ae928985cdad3967780b4e42b70d61ec1), und `chatgpt-c12-atomreste.md` §2. Der Filter X.n≥3h−4 ist derselbe: Die Projektion auf den h-dimensionalen Matrixparameterraum verliert höchstens 3(5−h) rechte Dimensionen. Bei Nr.1/Dreieratom ist der Ersatz bereits wörtlich in `chatgpt-c12-nr1-rest.md` §3 formuliert (19/20 gute Paare). In den gelesenen Programmen stehen entsprechend:
- `chatgpt-c12-gemeinsamer-lift/projection.cpp` Zeile 118: sum≥21 und X.n≥3h−4.
- `chatgpt-c12-atomreste/trio.cpp` Zeile 123: sum≥20 und X.n≥3h−4.
- `chatgpt-c12-atomreste/zwei.cpp` Zeile 138: sum≥21 und X.n≥3h−4.
- `chatgpt-c12-nr1-rest/projection.cpp` Zeile 241/246: sum≥19 bzw. im betreffenden Ast ≥20, X.n≥3h−4.

Keine Änderung dieser Grenzen, also kein neues Register. Die genaue alte Zeile „≤2j−1“ aus einer straffen Folgerung S1 darf durch die obige direkte Anwendung von Lemma S ersetzt werden, auch im nichtstraffen Profil.

**Hergeleitet (Labeltest).** In `chatgpt-c12-atomreste.md` §1 ist die Erklärung, warum P Pᵀ⊗η∈B_c bereits ein Label η des Punktes P liefert, aus einem anderen Grund richtig: Eine unzulässige Darstellung müsste wegen der einzigen Fano-Relation Σ_P PPᵀ=0 an allen sechs anderen Punkten denselben nichtnullen Labelwert tragen. Das sind sechs unabhängige gute Pfade im rechten Raum von Dimension höchstens drei (Q⊗η für verschiedene Q). Erweitere nötigenfalls diesen Raum auf Dimension drei. Lemma S gibt 59−9−45=5. Die zugelassene binäre 45 genügt. Die Aussage wird in `chatgpt-c12-nr1-rest.md` §3 und in Heliums Gegenlesung A1b/A2b wieder benutzt; die Bezugsrechnung ist dieselbe. Die Farbdirektheit am selben Punkt kommt dort aus Produktunabhängigkeit, nicht aus der rechten Punktmaske f₁=1.

**Hergeleitet (Programm-Abhängigkeiten).** Die nachgelagerten Lifttests in `lift.cpp` und `tl_fast.cpp` benutzen die Dimension 21/20 der guten Pfade, den gemeinsamen Signaturschnitt, die Vollständigkeit des lokalen Produktspanns und die Sollränge des Ausgabequotienten. Ihre Punkt-Farb-Basen werden in Sym²(A)⊗Λ über der Koeffizientenmenge der fünf Abbildungen ergänzt; Ablehnung bei Kollision zweier Farblabel am selben Punkt bzw. bei einer über alle sieben Punkte gemeinsamen Fano-Relation ist eine Tensorrelation, keine Annahme paarweise disjunkter rechter Spanne. Das ist die in den Texten und Gegenlesungen angegebene Voraussetzung. Es ist nicht erforderlich, die Lifttabellen neu zu berechnen, denn kein einziger notwendiger Parameterfilter wird geändert. Das ersetzt keine unabhängige Vollständigkeitsprüfung ihrer Suchprogramme.

### 3.4 Fallabdeckung des Profils C₁₂ ohne die 55

**Übernommen mit geprüftem Anschluss.** Alle Pfade in der Tabelle relativ zu `erkundung/a10-a12/`. Die Nummerierung entspricht `opus-moonshot-c12.md`. Die Tabelle ist bewusst eine Auswahl der *wirklich tragenden* Ausschlüsse, nicht eine Zusammenfassung sämtlicher älterer Versuche.

| Nr. | Tatsächlich benötigter Beweisteil | Rank-Eingang außer dem hypothetischen Profil / dem allgemeinen Rang 59 |
|---|---|---|
|1: (12,23),u=0 | `chatgpt-c12-restfaelle.md` §1 (Atome/Büschel); `chatgpt-c12-atomreste.md` §1; Korrektur `chatgpt-c12-nr1-luecke.md`, `chatgpt-c12-nr1-drei-rahmen.md` §§1–3 (gemeinsamer erweiterter Moment, NICHT die zurückgezogene p-Relation); `chatgpt-c12-nr1-rest.md` §§2–4 (Gradfilter, Dreier, Normalenbudget); `opus-gegenlesung-c12-nr1.md` Fallabdeckung | Labeltest j=3 mit 45; 19–21 gute Pfade ⇒ j≥11 aus Breite-2-Rang 11; keine 55. Moment- und Normalenränge stammen aus C₁₂-Dimensionen und Brent. |
|2: (12,23),u=1 | `chatgpt-c12-gemeinsamer-lift.md` §§1–3 (Einzelatom Grad 1); `chatgpt-c12-atomreste.md` §2 (Dreier Grad 1); `chatgpt-c12-nr2-grad2.md` §§1–2 (alle beiden Atomtypen Grad 2); `gegenlesung-c12-nr2-nr7.md` U1–U3,U12 und `opus-c12-eingaenge.md` R1/R2 | j≥11 aus Breite-2-Rang 11, Labeltest falls benötigt aus 45. Der kubische Nichtannullator ist aus k_H=12,L=23. Keine 55. |
|3: (12,23),u=2 | `opus-moonshot-c12.md` Lemma B, r=1 und e≤1; `codex-astra-c12-rest3.md` §§1–4 (eine Normalform, höchstens zehn Ω für siebzehn); `antigravity-gegenlesung-c12-rest3.md` Punkte 1–5 | Kein Einsetzen in kleinere Breite. Die Autorin/der Autor verwendet ausdrücklich weder Fables inaktive Stellenzahl noch Satz F. B1/B2 und Punktzerfall stammen aus d_Ω=1, ℓ₀=0, g=0. |
|4: (11,21),u=2, nichtannullierbares U | `antigravity-c12-reste.md` §4.1 (binärer Punkt, j∈HP₁, 5-Koordinaten-Projektion); danach Fünferfall `chatgpt-c12-singulaere-projektion.md` §§1–2; `opus-c12-j1-lauf.md` §§1–2 | B4 mit j=1 wird durch 21−k≥18 ersetzt (§3.2 dieses Berichts). Alle übrigen Preise sind Normalen- und Zielspanndimensionen. |
|5: (11,21),u=2, annullierbares S | Wenn U nicht annullierbar: Fünferfall wie Nr.4. Wenn U annullierbar: `chatgpt-c12-restfaelle.md` §4.1, Widerspruch Dg=B₂h₂ und K35a; `antigravity-gegenlesung-c12-restfaelle.md` | Derselbe 18-Filter, bzw. Handrechnung ohne Rang kleinerer Breite. Keine Verwendung der zurückgezogenen beweglichen Geraden-Schritte aus Singularprojektion §3. |
|6: (11,20),u=2 | Nichtannullierbares U: Fünferfall; annullierbares U: `chatgpt-c12-restfaelle.md` §4.2 (K₃=K₄=0, F₁ verschwindet an sechs Fano-Punkten), Gegenlesung wie Nr.5 | Derselbe 18-Filter, bzw. quadratische Fano-Auswertungsdimensionen. |
|7: (11,20),u=1 | `chatgpt-c12-restfaelle.md` §2 und §4.3 (Rang zwei, absorbierbare und Rang-eins-Fehler); `antigravity-c12-nr7-nr8.md` §2 und `antigravity-c12-nr7-unterfaelle.md` für die Struktur; `opus-c12-nr7-a1.md` (A1, IIa-1/2), `opus-gegenlesung-c12-nr7-nr8.md` A3,A4 (III, IIb); `chatgpt-c12-nr7-iia3.md` §§2–3 (IIa-3 und dritte IIb-Bahn). Abdeckung in `gegenlesung-c12-nr2-nr7.md` U4–U11. | Formale H-Budgets, K35a, zwölf Normalen, kleine direkte Zielspannprojektionen. Insbesondere **nicht** Heliums W₀-Lift-Programme mit ungeklärten B4.3-Filtern; diese tragen nach der abschließenden Gegenlesung keinen Fall. Keine 55. |
|8: (11,21),u=1,f außerhalb HP₂ | `chatgpt-c12-restfaelle.md` §3; `antigravity-c12-nr7-nr8.md` §1; `opus-c12-nr7-a1.md` A1 §1.2; `gegenlesung-c12-nr2-nr7.md` U4,U11 | Formale H-Budgets, eindeutige Komplementbeziehung und Kürzung. Kein Rang kleinerer Breite. |

**Hergeleitet (Verwendungsgrenze).** Fables `fable-c12-neuer-ansatz.md` §§3–4 mit B4, Lemma C1–C3 und Satz C sowie `fable-c12-quotient-222.md` (Satz C/F mit Einsetzen) gehören nicht zu den tragenden Fall-Ausschlüssen in dieser Tabelle. Ihre Verschärfung |Ω₀|≤11 ist für Astra Nr.3 und die singulären Projektionen nicht benötigt. Deshalb wird der Verweis auf den Fable-Bericht bei den übernommenen Satz-A- und B1/B2-Struktureingängen auf genau diese Aussagen begrenzt. Ebenso wird der frühere E₁₁-Abschnitt nur mit den im C₁₂-Beweis neu ermittelten konkreten Budgets benutzt und nicht als Abkürzung „E₁₁ fällt“.

Soweit ich die Fallquellen und Gegenlesungen für diese Abhängigkeit gelesen habe, gibt es in der finalen Abdeckung keinen weiteren notwendigen Schritt mit R₂(11)≥55, R₂(12)≥60 oder der binären Punktdirektheit in 13.3. Die drei numerischen Eingänge aus §3.2–3.3 werden durch die schwächere Punktsumme 18 bzw. die Restbreiten 2 und 9 gerechtfertigt. Der bekannte Rechenausgang bleibt gleich; kein späterer Lift muss wiederholt werden. Die noch nicht unabhängig nachimplementierten zwei Grad-eins-Stellen von Nr.2 bleiben als Rechen-Eingänge (`lift.cpp`, `tl_fast.cpp` und die zugehörigen Projektionsprogramme) ausdrücklich erhalten. Sie werden nicht durch die neue H-Vererbung ersetzt.

## 4. Abschluss des beauftragten Satzes

**Hergeleitet unter den übernommenen C₁₂-Fallbeweisen mit den in §3 präzisierten Eingängen.** Angenommen f(U)≥2 für einen eindimensionalen rechten Teilraum U eines hypothetischen binären 64ers vom Profil 13.3. Lemma S mit 59 ergibt f(U)=2. Nach Satz P bleibt der generische H-Raum im echten 59er-Quotienten erhalten, n′=4. DIM, Frobenius und das allgemeine Koszul-Budget lassen nur B₁₂ oder C₁₂ zu. B₁₂ ist durch die diagonale Frobenius-Injektivität ausgeschlossen. C₁₂ fällt über die Fallbeweise aus §3, deren notwendige Rang-Eingänge nicht die 55 oder 60 sind. Widerspruch.

    Für jede binäre rechte Linie U gilt f(U)≤1.

Äquivalent im Sinn der alten Punktmasken: Kein rechter Nichtnullwert besitzt gleichzeitig zwei unabhängige reine Pfade. Dabei ist es nicht nötig, dass die generischen H-Abbildungen fest binär, polynomial niedrigen Grades, voll surjektiv oder farbweise ausgerichtet sind. Dieser Schluss ist stärker als die bloße Zweipunkt-Paar-Direktheit.

**Hergeleitet (konkrete Registerwirkung):**

| Stelle | Ersetzung | neue Zeilen? |
|---|---|---|
| SK §2.2, triviale rechte Punktschnitte | Satz P + C₁₂-Profilabstieg statt Lemma S mit Rang 60 | keine |
| FA §6.2 (A6), Rang-1/2-Fall von x und gleiche Rechtsvektoren | f₁≤1 wie zuvor | keine; auch kein neuer Vierpunkt-Typ |
| P1 §5, rechter Einrelationsträger s=2 | weiterhin verboten: zwei unabhängige reine Pfade über einer Linie | keine; Punktkapazität bei Lücke eins bleibt drei |
| P2R §2, rechte Relationen auf höchstens zwei Punktgruppen | weiterhin verboten wie zuvor | keine; keine zusätzlichen 5⁷-Typen |
| Andere f₁-Preise (auch PR/ST bei einer Kerngeraden) | derselbe Satz, sofern sie f(U) im ursprünglichen V bei Breite13 bestimmen | keine durch f₁-Verlust |

Die Stelle in FA §6.3, „der Quotient nach einem Paarvektor y hat Länge60“, ist ebenfalls wieder korrekt als reine Dimensionsfolgerung: f(⟨y⟩)≥1 und ≤1. Ohne R₂(12)≥60 als Eingang darf man daraus allerdings nicht auf allgemeine Klassifikationsaussagen *aller* optimalen Verfahren der Breite12 schließen; das ist nicht Bestandteil des Auftrags. Die bloßen späteren Untergrenzen für f₂ und die breiteren Schnitte sind gesondert (Atlas). Der neue Satz ist keine Aussage f₂≤3 und kein Nachweis einer von sämtlichen Rang-Eingängen unabhängigen Gesamtkette, soweit noch andere Nutzungen der 55 geprüft werden müssen.

## 5. Reichweite, genaue Restverpflichtung und Prüfstellen

**Hergeleitet.** Der neue Teil ist kurz: Erhaltung des gesamten H-Raums, Auswahl des Quotientenverfahrens, anschließende Verengung auf ausschließlich C₁₂. Dazu kommt die Prüfung, dass die endgültigen C₁₂-Tests unabhängig von der verbotenen 55 angewendet werden können. Der Gesamtschluss verletzt nicht die Rang-Eingangsliste des Auftrags, verwendet allerdings **weiterhin C₁₂ als spezifischen Profilausschluss**, einschließlich seiner formalen Rahmenbedingungen und langen Fallrechnungen. Er spart den Ausschluss A₁₂ und die exakte Rang-Untergrenze 60; ebenso spart er das letzte E₁₁-Profil bzw. R₂(11)=55. Es wäre nicht richtig, ihn als neuen eigenständigen Beweis gegen jede C₁₂-Konfiguration ohne diese Arbeiten darzustellen.

Für das gewünschte Entkoppeln von E₁₁ ist genau dieser Unterschied entscheidend. In der Datei `erkundung/lage-n2m.md` §3 sollte man „E₁₁-Hebel als Rahmeneingang“ nicht mit „E₁₁-Nichtexistenz“ verbinden. Der A₁₂-Pfad hängt weiterhin an den Induktionsschranken; er ist hier nicht nötig. Eine Formalisierung des neuen Satzes, die schon den langen C₁₂-Profilbeweis als verfügbar voraussetzt, ist wesentlich kürzer als eine Formalisierung des ganzen Ranges 60. Sie ersetzt nicht die Formalisierung dieses Profilausschlusses selbst.

Wenn unter „ohne 60“ zusätzlich **ohne irgendeinen C₁₂-Fallbeweis** verstanden werden soll, ist das hier nicht erreicht. Dann ist die exakt fehlende Zusatzaufgabe: Einen C₁₂-59er ausschließen, der Produktspann-Quotient eines 64ers mit zwei Linienschnittdimensionen und vier geerbten H-Abbildungen ist. Aus n'=4 allein folgt C₁₂, aber kein Widerspruch zu DIM, Lemma F oder den Rahmendimensionen. Dafür bräuchte man einen weiteren Hebel, nicht eine neue Punktmaske, die angeblich schon aus dem Profil leer sei.

Die beiden Kernprüfstellen für eine erneute Gegenprüfung:
1. Satz P: Generische Auswertung g=0 und Vererbung der Keilbedingung in beiden Richtungen; besonders, dass der ausgewählte 59er dieselbe projizierte S_v-Auswertung besitzt. Dies ist eine lineare Identität für Produktspannen, keine Behauptung über die ursprüngliche Basis.
2. §3: Der tatsächliche C₁₂-Fallbeweis ist an **B1/B2 und nicht B4** anzuschließen. Bei j=1 im Fünfer-Test muss der von Opus vollständig gelaufene 18er-Filter verwendet werden, nicht der alte 20er. In den Atom-Lifts müssen die Einsetzpreise explizit auf Restbreite 2 und 9 reduziert werden. Die bestehenden Programme der beiden Grad-eins-Lifts bleiben notwendige Belege.

Keine spätere Hebung nachgerechnet. Kein verändertes Eingangsregister und daher kein neuer ZIP-Prüfer. Die Rechen-Aussagen sind ausschließlich aus den angegebenen vorhandenen Ausgaben übernommen.

## Quellenregister zum Abgleich

**Übernommen / gelesen auf main.** Zur leichteren Identifikation einige insbesondere für die neue Abhängigkeit maßgebliche Blob-IDs (Dateien unter `erkundung/a10-a12/`):
- `fable-c12-neuer-ansatz.md` 08844e0a63751f1b9a6ac3381b37a7cce96077ef.
- `opus-moonshot-c12.md` (Tabelle, E1–E5, §3 Lemma B).
- `codex-astra-c12-rest3.md` 1969750a52bcbf8802354fea9c76ac85cb5a434a.
- `antigravity-gegenlesung-c12-rest3.md` 056c83c932848a12fffcaa471dd6409f279669ca.
- `antigravity-gegenlesung-c12-singulaer.md` 38c23b87c27b7efeb58650018612be33d1473322.
- `opus-c12-j1-lauf.md` 11abbecccb5e7c2cea69ff04232b388c04b4efd2.
- `chatgpt-c12-restfaelle.md` b86d8c1ca6b69b51440fd92ac9f26ef6c7cf16b4.
- `antigravity-gegenlesung-c12-restfaelle.md` 20b711fb1f4e0f162e1a2365c19f46cc8f8b6aad.
- `chatgpt-c12-atomreste.md` c8ea68f73566b18714449f0e7178c1a4b535914a.
- `chatgpt-c12-nr1-luecke.md` 4ec11dd95e39f86373e684440eb50231735bae50.
- `chatgpt-c12-nr1-drei-rahmen.md` 22e8b1db1495662276801f667db65d099fe6cc12.
- `chatgpt-c12-nr1-rest.md` 57027ebd957d56beea0526799bda4229b46e7215.
- `opus-gegenlesung-c12-nr1.md` aa4f802357b839ec15cb39ef4ed1696dee2c9deb.
- `chatgpt-c12-nr2-grad2.md` c12b84d20ac1825ccd342454773487b60f26d87f.
- `opus-c12-nr7-a1.md` 827726b94b3d68e5796077a89be5be39a66e2626.
- `opus-gegenlesung-c12-nr7-nr8.md` b3a4107ffa774f17fc7eaddcf2bf42a37935addc.
- `chatgpt-c12-nr7-iia3.md` 930565208844284eb6430d48544be81ac04ab8d6.
- `gegenlesung-c12-nr2-nr7.md` 3f532630e2a34f2d3b6f8ecd7934554e6eddcab8.
- `opus-c12-eingaenge.md` 1555d483eb45607482b91f96ea23942610e889ae.
