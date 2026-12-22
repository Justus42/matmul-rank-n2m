Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Opus' Lage bei m = 14 über F₂, §§2–5

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)

Repo Justus42/matmul-rank-n2m, main, nur gelesen. Auftrag erkundung/char2-allgemein/auftrag-chatgpt-gegenlesung-m14-lage.md (Blob 7afb2dbaa502e0a489cc81515d42318a06f9b5e7), Gegenstand opus-m14-f2-lage.md (Blob 8388b846da53dcd4e811b979c7155fe40f189c60). Kein Lean-Lauf, keine Änderung des Repos.

## Teil 1 — Urteil

| Prüfpunkt | Urteil | Belegart und Reichweite |
|---|---|---|
| §2 DIM-Profilliste | **trägt** | Nachgerechnet, vollständiger Original- und unabhängiger Lauf. Genau 14.1, 14.2, 14.3, 14.7, 14.8 nach den genannten Filtern. |
| §2 Klassen, Lemma D, θ=0 | **trägt** | Hergeleitet aus übernommenen Rahmen-Eingängen; typ-3000/4001 nicht erneut gegengelesen. |
| §3.1 f₁≤1 in 14.7/14.8 ohne 65 | **trägt** | Hergeleitet; kein 64er-Profil mit n′≥5, sogar ein kurzer DIM-Schluss ohne Zählung. |
| §3.2 Satz P′, Ebene f(U)≥4 ⇒ n−1≤n′≤n | **trägt** | Hergeleitet über jedem Körper im generischen Rahmen, unabhängig von Binarität von H. Original-GF(2)/GF(4)-Rechnung und unabhängige duale Aufzählung stimmen. |
| §3.2 f₂≤3 in 14.7/14.8 | **trägt**, bedingt | Satz P′ + 59 + profilweiser C₁₂-Ausschluss; nicht die volle 60. Die C₁₂-Kette und die Entkopplung von der 55 sind übernommene Eingänge. |
| §3.3 Dreierschnitt | **trägt** | Gegenbeispiel dim Adm=3 analytisch nachvollzogen; vollständige j=3-Rechnung nachgelaufen. f₃-Abhängigkeit ist die des vorliegenden Wegs, keine notwendige Abhängigkeit aller möglichen Beweise. |
| §4.1 (K1)–(K8), besonders (K5) | **trägt mit Präzisierung K1/K2** | K5 hat einen direkten Ergänzungsbeweis aus dem Ausschluss straffer 69er; ausdrücklich in §4 unten. K6 verlangt eine maximal inaktive Paarbasis. |
| §4.1 (A1)–(A6), Übertrag | **trägt mit Korrektur K2** | Nur bei π′=1 und (A6) mit f₁≤1. Nicht als allgemeine Klassifikation für π′≥2 verwenden. |
| §4.2/4.3 Paarzahl bei d=1,2 | **trägt mit Präzisierung K3/K4** | Formel und Maxima unabhängig nachgerechnet; für d=2 wird die raumfreie Dreierbudget-Herleitung der Paarzahl benötigt. Registerfilter u≤dΩ+q ergänzen. |
| §4.2/4.3 S24, ℰ, Normalenpreis | **trägt mit Präzisierung K5** | Rang- und Kerndimensionen stimmen; Normalenpreis setzt binäre Ausrichtung und vollen Bildrang voraus. |
| §5 Bilanz und K3-Schnitte | **trägt mit Korrektur K6/K7** | Zahlen 24=24 und 28=28 stimmen; 28>26 hatte Abstand 2, nicht 1. Bei m=14 muss die Zahl der Nichtnull-Kollisionen neu begründet werden. |
| Original-run.sh einschließlich --j3 | **trägt** | Nachgerechnet mit PYTHONSAFEPATH=1, Rückgabecode 0. Eigener Referenzlauf im ZIP. |

**Gesamturteil:** Die beiden zentralen neuen Sätze und die numerische Lage tragen. Keine Lücke im Ebenen-Vererbungssatz oder seinem Einsatz für n=5. Die wichtigsten Korrekturen betreffen den Geltungsbereich der Übertragung aus 13.3: Kleine π′ sind bei Breite 14 nicht automatisch ausgeschlossen, die Kernebene ist nicht mehr eine Kerngerade und die damit zusammenhängende Nichtnull-Argumentation ist neu zu leisten. (K5) lässt sich unabhängig davon sauber absichern. Keine neue Exaktheitsaussage R₂(14)=70. Die drei Restprofile bleiben 14.3, 14.7, 14.8 **unter Übernahme** von typ-3000 und typ-4001.

### 0. Eingänge und Umfang

**Übernommen** (die hier nicht neu zu verifizierenden Rahmenlemmata, jeweils unter erkundung/):

- char2-allgemein/chatgpt-f2-kubik-m12-15.md §§1–2 und restlisten.json: DIM, Wachstum zur Kubikschranke, d=0⇒3n≤m und Q0; a10-a12/opus-binaerer-schritt-m10-12.md §§1–3, insbesondere Lemma F: s=0 und Diagonalschritt.
- char2-allgemein/chatgpt-m15-frobenius-koszul.md §1: 2g≤d+e (auch in Fables Architektur); char2-allgemein/chatgpt-restprofile-9-11.md §§0,3: Rahmengrößen und (14),(15).
- moonshots/3213-fanokern/chatgpt-13-3-punktdirektheit.md (SP) §§1–3: Satz P, generische Keilbeschreibung von H, Schnitt nach Auswahl einer Rang-eins-Basis, profilweise Abhängigkeiten des C₁₂-Ausschlusses.
- moonshots/3213-fanokern/fable-beweisarchitektur-m13.md (FA) §§3–4,6,9, opus-gegenlesung-produktspann.md §§1–4: Satz I, Hüllensatz, H5, Paarbasis; a10-a12/fable-beweisarchitektur.md §§3,8: Lemma S und Lemma D.
- moonshots/3213-fanokern/chatgpt-straffe-kette-13-3.md §2.1 (SK) und gegenlesung-paarzahl.md insbesondere §3.4, §4; opus-13-3-pi-drei-quotient.md §§2–4 (Klassenformel); chatgpt-13-3-pi-drei.md §3.3 (Normalenpreis); chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md §3 (K3).
- char2-allgemein/chatgpt-typ-3000.md §§1–4 und chatgpt-typ-4001.md §1: der behauptete Ausschluss aller straffen 69er. Ich prüfe hier den Anschluss dieser Eingänge, nicht noch einmal ihre markierten Datensätze/Fortsetzungswidersprüche.
- Die Rang-Eingänge 64,59,54 über jedem Körper (B-040/B-043); exakt 50,45 und kleinere Ränge wie in Opus §1. Ausschlüsse von A₁₂/C₁₂ und die 65 nur dort, wo ausdrücklich genannt.

### 1. Profilliste (§2)

**Hergeleitet.** Setze r=5m−1 und x=m−5. Aus DIM folgt durch Substitution von h*:

    h* = m−5−v−g−2d−2e,
    s = 3−v+g+d+e,
    n = v+s = 3+g+d+e.

Diese Gleichungen gelten vor Lemma F. Nach s=0 ist v=n und

    h* = m−8−2g−3(d+e).

Opus' Programm profile.py zählt v,g,d,e,h* ab und kontrolliert die Gleichungen. Mein independent.py benutzt die eliminierten Gleichungen: h* und s werden nicht separat abgezählt. Den Kubikfilter rekonstruiere ich aus einer **Existenzwahl für w**: w=0 jederzeit, w=1 erst s≥3, w≥2 erst s≥w+3, und 3s−w≤g+2d. Damit ergibt sich die korrekte gestufte scharfe Form, insbesondere 8 und nicht 9 bei s=3. Das ist eine unabhängige numerische Umsetzung desselben mathematischen Eingangs.

**Nachgerechnet.**

| m | DIM | Kubik | d=0⇒3n≤m | Lemma F | Q0 | 2g≤d+e |
|---:|---:|---:|---:|---:|---:|---:|
| 12 | 112 | 6 | 5 | 4 | 2 | 2 |
| 13 | 162 | 10 | 7 | 5 | 5 | 3 |
| 14 | 225 | 15 | 10 | 7 | 7 | 5 |
| 15 | 305 | 21 | 17 | 11 | 8 | 5 |

Alle vier Zahlenreihen stimmen in beiden Programmen. Opus' Abgleich mit der ganzen veröffentlichten Zwischenliste (restlisten.json) durchlief seine Assertions. Die endgültige Liste habe ich zusätzlich durch direktes Abzählen nach s=0 und den beiden einfachen Ungleichungen für d=0 und 2g≤d+e erzeugt; auch diese stimmt tupelweise.

**Hergeleitet (kurzer zweiter Schluss für m=14).** Nach s=0 gilt 6≥2g+3(d+e). Wäre g≥1, ergäbe 2g≤d+e die untere Schranke 2g+6g≥8; Widerspruch. Somit g=0, d+e≤2. Die drei Summen 0,1,2 liefern zunächst 1+2+3 Fälle. Bei d+e=2,n=5,d=0 scheitert schon 3n≤14, und ebenfalls Q0 (30>27). Genau fünf Zeilen:

| ID | (v,g,d,e,h*,n,s) | dim C | Bemerkung |
|---|---|---:|---|
| 14.1 | (3,0,0,0,6,3,0) | 42 | straffer Zweig (Eingang typ-3000) |
| 14.2 | (4,0,0,1,3,4,0) | 42 | straffer Zweig (Eingang typ-4001) |
| 14.3 | (4,0,1,0,3,4,0) | 43 | θ≥1 nach Ausschluss von θ=0 |
| 14.7 | (5,0,1,1,0,5,0) | 43 | Klasse n=5 |
| 14.8 | (5,0,2,0,0,5,0) | 44 | dieselbe Satz-I-Klasse n=5 |

dim V=dim S=27 und ρ_J=15 in allen fünf.

**Hergeleitet.** Lemma D folgt aus der von Fable angegebenen Frobenius-Drehung: Eine H-Relation Σ a_k h_k=0 liefert Σ a_k²h_k∈S, verschwindet auf Y wegen binärer P und ist nach Lemma F injektiv auf dem Relationsraum. Damit u≥3n−k_H. Aus k_H≤min(m,3n) bei n=5 folgt zwingend u≥1. Bei n=4 bleibt u=0 nur mit k_H=12. Opus nennt in der Tabelle k_H-Bereiche als notwendige grobe Grenzen; für d=0 ist sogar k_H=3n wegen des fehlenden quadratischen Kerns (eine lineare Relation ergäbe quadratische Vielfache). Das ändert keine Restzeile.

**Hergeleitet.** H5 und Satz I trennen die beiden n=4-Zeilen: θ=0 bedeutet Existenz einer d=0-Basis, nicht notwendig d=0 in jeder Basis. In der n=4-Klasse wäre diese 14.2. Ihr Ausschluss ist übernommen; deshalb ist θ=0 von 14.3 kein unabhängiger Rest. In der Klasse n=5 gibt es niemals eine d=0-Basis. Eine d=1-Basis jedes Spanns folgt daraus gerade nicht.

### 2. Die geerbte Gerade und die 65 (§3.1)

**Hergeleitet aus SP §1 und Lemma S.** Für rechten Unterraum U unterscheide V_U=V∩(A⊗U)^3 und dessen generisch ausgewertetes Bild S_U in A_F⊗U_F. Bei g=0 ist die Auswertung injektiv, dim S_U=f(U). Der H-Raum ist normierungsfrei

    H^map = { T:X_F→A_F : wedge(id_A⊗T)(S_v)=0 },

dim H^map=n. Bei U=⟨r⟩ binär und f(U)≥2 enthält S_U zwei unabhängige P⊗r,Q⊗r. Somit T(r) zugleich in FP und FQ, also null. Beim quotientierten Spann ist S_v′ das Bild von S_v; die Keilbedingung auf S_v′ ist exakt die alte Bedingung für die durch X/U faktorisierten Abbildungen. Also n′=n, k_H′=k_H. Das gilt auch bei Basiswahl aus den quotientierten Rang-eins-Produkten. Die Binarität der ursprünglichen Produkte ist erhalten; eine Binarität der generischen H-Basis wird nicht verlangt.

B-040/B-043 in Breite 13 liefern 64, Lemma S also f₁≤69−3−64=2. Bei f₁=2 hat der Quotient Produktrangspann der Dimension 64 und enthält den ganzen Ausgabekern. Damit gibt es ein binäres Minimalverfahren mit genau 64 Produkten. Alle drei Rang-Eingänge (DIM, Lemma F, Frobenius–Koszul) sind dort anwendbar, denn die Länge ist auch über jedem Körper kritisch. Aus der Vererbung käme n′=5 für 14.7/14.8.

**Hergeleitet, ohne Fallaufzählung.** Bei m′=13 nach Lemma F:

    n′=3+g′+d′+e′,
    h*′=5−2g′−3(d′+e′).

n′≥5 impliziert g′+d′+e′≥2. Gilt g′=0, so h*′≤−1. Gilt g′≥1, so 2g′≤d′+e′ impliziert ebenfalls h*′≤5−8g′<0. Kein solches Profil. Damit folgt f₁≤1 in 14.7/14.8 ohne 65. Auch keine Verwendung von C₁₂, A₁₃ oder 13.3 ist für **diesen** Schluss nötig.

**Nachgerechnet.** Independent.py reproduziert für m′=13 ausschließlich n′=3,4, für m′=12 ausschließlich 12.1(n′=3),12.3(n′=4). Die 14.3-Lage n=4 würde bei f₁=2 die verbleibenden kritischen 13.2/13.3-Profile treffen. Opus' Schluss dort ist der des vorliegenden Vererbungswegs; keine Behauptung, dass jeder andere Beweis der Punktdirektheit die 65 brauchen müsse.

### 3. Satz P′ und die Zweier-/Dreierschnitte (§3.2–3.3)

**Hergeleitet.** Für binäre Ebene U, dim U_F=2, und f(U)≥4 setze S_U wie oben. Für jede lineare φ:U_F→A_F sei

    w_φ: A_F⊗U_F → Λ² A_F,   P⊗u ↦ P∧φ(u)
    Adm(S_U)={φ : w_φ(S_U)=0}.

φ↦w_φ ist linear. Der Einschränkungsraum res_U(H^map) liegt in Adm(S_U). Mit der Quotientenabbildung q:X→X/U identifiziert sich H′^map via Rückzug exakt mit ker res_U, weil die Keilbedingung wieder auf dem projizierten Bildraum getestet wird. Dies bleibt richtig, wenn die generische Auswertung des Quotienten ihrerseits einen Kern hat; g=0 wurde auf dem **ursprünglichen** V gebraucht.

- rank φ=2: Das Bild von w_φ ist A_F∧im φ=Λ²A_F: Zwei unabhängige Vektoren in im φ geben mit einem dritten Basisvektor alle drei Keile. Damit dim ker w_φ=6−3=3. Nicht möglich bei dim S_U≥4.
- rank φ=1: Schreibe φ(u)=λ(u)a. Dann w_φ hat Rang 2 und sein Kern ist A_F⊗ker λ+(Fa)⊗U_F, Dimension 3+2−1=4. Also ist bei f(U)=4 der ganze S_U genau dieser Kern; bei f(U)>4 ist φ unmöglich.
- Sind φ und ψ unabhängige Rang-eins-Matrizen in Adm(S_U), müssen sie Bildgerade oder Kerngerade teilen. Sonst wählen wir zwei u mit λ(u),μ(u)=(1,0),(0,1), und φ+ψ hätte Rang 2. Bei gleicher Bildgerade, verschiedener Kerngerade unterscheiden sich die Kerne von w an P⊗u mit u in genau einer der Kerngeraden und P außerhalb des gemeinsamen Bildes. Bei gleicher Kerngerade, verschiedenen Bildern unterscheiden sie sich an a⊗u für u außerhalb des gemeinsamen Kerns. Sie können also nicht beide S_U als Kern haben. Folglich dim Adm(S_U)≤1 (und bei f(U)≥5 sogar 0).

Damit exakt

    n′ = n − dim res_U(H^map),    n−1 ≤ n′ ≤ n.

Satz P′ trägt. Die Herleitung benutzt keine bestimmte Charakteristik, keine kleinen Körperaufzählung und keine Binarität von H. Für Anwendung im Repo müssen U und projizierte Produkte binär sein.

**Nachgerechnet, unabhängiger Zählweg.** Opus zählt sämtliche S in RREF-Form und löst die Keilgleichungen nach φ. Stattdessen zähle ich sämtliche φ und kanonisiere den **Zeilenraum von w_φ**, also das Annullatorbild des Kerns. Die nichtnulligen Rang-eins-φ bilden je q−1 gleiche Vertreter eines Kerns. Für q=2 und 4 bestätigt die direkte Rechnung, dass alle diese Kerne verschieden sind. Die Anzahl ist auch analytisch ((q³−1)/(q−1))·(q+1); das sind 21 bzw. 105. Alle anderen vierdimensionalen S haben Adm=0. Fünfdimensionale haben immer Adm=0.

| q | dim S | Zahl | Adm=0 | Adm=1 |
|---:|---:|---:|---:|---:|
| 2 | 4 | 651 | 630 | 21 |
| 2 | 5 | 63 | 63 | 0 |
| 4 | 4 | 93093 | 92988 | 105 |
| 4 | 5 | 1365 | 1365 | 0 |

Original adm.py liefert identische Zahlen. Auch Linienfälle über GF(2), GF(4), GF(8) liefern Adm=0 für jede zweidimensionale S.

**Hergeleitet (f₂-Folge).** Mit j=2 und 59 ergibt Lemma S f₂≤4. Falls gleich 4, liefert der Quotient Länge 59 und beim alten n=5 den Wert n′∈{4,5}. Seine DIM-Liste enthält nur 12.1(n′=3) und 12.3=C₁₂(n′=4). Also bleibt allein C₁₂. Unter Übernahme des profilweisen Ausschlusses von C₁₂ und SP §3 (Abhängigkeitsuntersuchung ohne 55/60) folgt f₂≤3. Die Kette enthält den C₁₂-Ausschluss, nicht die Behauptung aller 59er-Nichtexistenz. Bei altem n=4 kommen hingegen auch 12.1 und 12.3 in Betracht; auf diesem Weg gelten die im Bericht genannten A₁₂-/E₁₁-Abhängigkeiten.

**Hergeleitet und nachgerechnet (Grenze j=3).** Bei U=F³ und U₀ einer 2-Ebene ist S=A⊗U₀ sechsdimensional. Adm(S) besteht exakt aus den Abbildungen φ mit φ(U₀)=0: auf einem vollen A⊗u müssen alle P∧φ(u) null sein. Dieser Raum hat Dimension drei. Das ist ein echtes Gegenbeispiel gegen die unmodifizierte Ebenenabschätzung bei j=3 (kein behauptetes Matrixmultiplikationsprofil). Deshalb kann die geerbte Untergrenze nach diesem Argument bis n−3 sinken. Der vollständige Originaltest liefert 788035 sechsdimensionale S über F₂, Hist {0:781392,1:6636,3:7}. Die f₃≤5-Schranke via Lemma S verwendet die 55; der beschriebene Vererbungsweg eliminiert E₁₁ hier nicht.

### 4. Gerüst, Kernsatz und Paarzahlen (§§4.1–4.3)

#### K1 — Kernsatz K5: Übergang vom straffen Ausschluss zum teilweisen Datensatz

**Ort:** Opus §4.1, Satz „K5 k₀≤m braucht nur, dass es keinen straffen 69er gibt“. **Art:** Präzisierung des Schlusses, mit vollständiger Ergänzung. Das ist für zukünftige Angriffe wichtig: Die 15 inaktiven Ω einer hypothetischen 69er-Paarbasis sind zunächst nur **ein Teil** eines Datensatzes, kein straffes Verfahren. Der Bericht zitiert FA §9, wo die Abwesenheit eines Astra-Datensatzes formuliert ist. Die folgende Konstruktion rechtfertigt den stärkeren Anschluss direkt, ohne einen neuen Ausschluss von partiellen Daten zu unterstellen.

**Hergeleitet.** Es gelte r=5m−1, g=0. Setze E=A⊗X mit dim E=3m, B=∏B_c reiner Paarraum, β=dim B, B^E=⊕B_c (K1). Angenommen eine Paarbasis enthält mindestens m+1 inaktive Kernterme. Wähle genau m+1 davon. Nach K3/K4 sind es Ω-Terme, deren Klassen in E/B^E unabhängig sind. Sei C_cl der Spann je eines Vertreters dieser m+1 Klassen; sein Schnitt mit B^E ist null. Die Pfade der ausgewählten Terme liegen in B. β≤2m−1.

Erweitere B^E durch 2m−1−β **reine Tensoren** P⊗y zu einem Raum B_new^E von Dimension 2m−1, so dass der Schnitt mit C_cl null bleibt. Das geht: E wird von den reinen Tensoren aufgespannt. Wähle jeweils einen davon außerhalb des bisherigen B^E+C_cl, bis B_new^E+C_cl=E. Ordne die neuen Tensoren einer beliebigen Farbe zu. Die neuen B_c bleiben gemeinsam direkt; B_new=∏B_c^new hat Dimension 2m−1.

Nimm nun die beiden Paarglieder zu jedem Element einer reinen Basis von B_new, also 2(2m−1) Produkte, und die ausgewählten m+1 Ω-Terme. Das sind 5m−1 Produkte. Der Paarspann enthält τ(B_new^E) und projiziert auf B_new. Für jedes ausgewählte Ω lässt sich sein Pfad durch einen Vektor des Paarspanns eliminieren. Die Produktrelation so erhalten liegt in τ(E); ihre Kreuzklasse modulo B_new^E ist nach denselben linearen Kreuzabbildungen wie in K4 die alte Klasse modulo B_new^E. Diese m+1 Klassen sind unabhängig und ergänzen B_new^E zu E. Also enthält der neue Produktspann τ(E) und sein Pfadraum ist genau B_new.

Da die Farben in E direkt sind, ist die generische Pfadauswertung von B_new injektiv, g_new=0; θ_new=0 ohnehin. H4/H5 geben eine straffe Basis. Aus der gemeinsamen Untergrenze 5m−1 (bei m=14: 69) folgt Minimalität, oder unmittelbar aus dim E+dim B_new=5m−1. Das widerspricht dem übernommenen Ausschluss **straffer** Verfahren dieser Länge.

Also k₀≤m bedingt auf den straffen Ausschluss bei derselben Breite. Die neuen Paare müssen nicht im alten Spann R liegen, und die neue Konstruktion muss auch nicht dessen alte H-Dimension erben. Beides wird für diesen Widerspruch nicht benötigt. Bei m=14 genügt folglich wirklich typ-3000 zusammen mit typ-4001, vorausgesetzt ihre Aussagen tragen. K5 benutzt keine 65 als isolierten Rang-Eingang; die Abhängigkeiten dieser straffen Ausschlüsse bleiben natürlich erhalten.

#### K2 — Geltungsbereich der übrigen FA-Bausteine

**Hergeleitet.** K1–K4, K7–K8 hängen bei g=0 nur an den linearen Raumargumenten. Die Anzahl der Produkte in der Paarbasis ist 2β plus m+1+2π′ Kernterme, denn β=2m−1−π′. Der K8-Schluss ergibt in dieser Basis

    dim C = β + m+1+2π′ − ρ_x = 3m+d,
    also π′=d+ρ_x.

Für K6 muss die Paarbasis über einer reinen Basis von B gewählt sein und κ₀ maximal sein (siehe opus-gegenlesung-produktspann.md §3). Mehr als π′ linear unabhängige aktive Klassen beim selben linken A würden durch eine Kombination mit Pfad in B einen weiteren inaktiven Rang-eins-Term ermöglichen; im maximierten Spann geht das nicht. Aus K5 folgt mindestens 1+2π′ aktive Terme. Kein neuer m-abhängiger Schritt hier.

**Korrektur.** A1–A6 stammen aber aus FA §6.2, ausdrücklich π′=1. A6 verwendet zusätzlich die Punktdirektheit f₁≤1 über binären Linien (so lautet der Hebel bei 14.3 bedingt auf §3.1, nicht unabhängig davon). Der Übertrag auf m=14 ist in diesem Bereich richtig, keineswegs eine Klassifikation aller Defektdimensionen. Insbesondere sind bei 14.3 **π′=1,2** durch die neuen Zahlen nicht entfernt. Die Formulierung in Opus §4.2 „Fallstruktur von 13.3 (π′ ∈ {3,4,5})“ darf nur als Bezeichnung der bereits bei 13 bearbeiteten Teilzweige gelesen werden; die vollständige 14.3-Aufzählung muss zunächst π′∈{1,2,3,4,5} erlauben. Die π′=1/2-Ausschlüsse in Breite 13 enthalten breitenabhängige Kapazitäten und sind nicht automatisch übertragbar.

#### K3 — Paarzahl gerade auch bei d=2

**Hergeleitet aus übernommenem Blocklemma.** Der alte SK-Beweis über Invarianz war in seiner ersten Fassung auf d=1 zugeschnitten. Für d=2 reicht die später von Opus gegengelesene **rahmenfreie** Alternative (gegenlesung-paarzahl.md §3.4): Mit Z̃_P den lokalen Pfadwerten, Δ=⋂_P Z̃_P, U_Y=S_Y, M=C_Y gilt

    dim W − dim M = dim Δ,
    dim M − dim U_Y ≥ 3 dim Δ.

Das folgt aus der einzigen Relation der sieben P⊗P und den vier unabhängigen Relationen der sieben P. Bei g=0 gilt dim M−dim U_Y=d−dΩ≤2. Daher Δ=0, dim W=dim M. Nun funktioniert die graphpaar-/Dreierblock-Zerlegung von §4 der Paarzahlgegenlesung, unabhängig von d=1 oder d=2.

Zur Arithmetik: y=54−u−dΩ−q, dim C_Y=27+d−u−dΩ. Wenn c die Zahl der Dreierblöcke ist, ist die Blockrelation p=y−dim W−c, und c≤ε=2 dim W−y. Daher β≥p≥2y−3 dim C_Y. Also

    β ≥ 27−3d+u+dΩ−2q
    π′ ≤ 3d−u−dΩ+2q.

Für d=1 ist das genau 24+u+dΩ−2q auf der linken Seite; d=2 ergibt 21+u+dΩ−2q. Keine unzulässige Verwendung des älteren Invarianzbeweises bei d=2.

#### K4 — Hilfstupel und Wahl der Basis

**Hergeleitet/nachgerechnet.** u≥3n−k_H, k_H≤min(m,3n) und 0≤dΩ,q≤d. Original bilanz.py lässt u≤d+q zu. Die stärkere notwendige Schranke ist u≤dΩ+q aus ℓ₀=dΩ+q−u≥0 (RP (15), g=0). Mein Prüfer setzt sie ein. Alle Maxima des Originals bleiben, einzelne zu großzügige Hilfstupel können entfallen.

| n,d | max π′ | max u | kleinster möglicher k_H nach Lemma D |
|---|---:|---:|---:|
| 4,1 | 5 | 2 | 10 |
| 5,1 | 4 | 2 | 13 |
| 5,2 | 9 | 4 | 11 |

Dies sind obere/untere Abschätzungen, keine realisierbaren Datensätze. Maximal π′=5 n=4,d=1 verlangt (u,dΩ,q)=(0,0,1) und k_H=12. Maximal π′=4 n=5,d=1 verlangt (1,0,1), k_H=14; maximal π′=9 n=5,d=2 verlangt (1,0,2), k_H=14. Unabhängig nachgerechnet.

Noch eine Basispräzisierung: β ist invariant, deshalb genügt für π′≤4 die Existenz **irgendeiner** d=1-Basis. Dass jeder n=5-Spann diese besitzt, ist nicht gezeigt. Auch Existenz einer solchen Basis bedeutet nicht automatisch, dass eine maximal inaktive Paarbasis noch d=1 hat. Individuelle u,dΩ,q und d müssen sich auf dieselbe verwendete Basis beziehen. Opus bemerkt die erste Einschränkung am Ende §4.3 bereits selbst.

#### K5 — ℰ und S24: Kern- und Kokernbedingungen

**Hergeleitet aus übernommenen Auswertungsformeln.** Für binär ausgerichtetes H: ℰ:X→A⊗M, M=H* binärer Raum der Dimension n. Bei n=4: Ziel 12, also ker ℰ≥2, bei k_H=12 exakt 2. Die Summenabbildung F auf V hat Ziel Sym²(A)⊗M von Dimension 6n=24. Bei dim V=27 also ker F≥3. Das ist richtig; eine konkrete Lage des Kerns F folgt daraus nicht. Bei n=5 sind die Zielgrößen 15 und 30; k_H≤14 erzwingt Kokern von ℰ, die Abbildung F liefert keine positive Kernschranke.

Der Normalenpreis 11 aus D3 §3.3 überträgt sich als Aussage für n=4 mit binärem surjektivem ℰ und einer vorhandenen Kollision mit α≠0: Die Kollisionsrelation liefert die sieben P²⊗α und damit einen sechsdimensionalen Teil; der Normalenspann modulo α muss neun Dimensionen haben, der Preis ≥⌈9/2⌉=5. Die untere Schranke 11 (und die allgemeine 6) ist unabhängig von m. Ohne volle Auswertung in Rang 12 gilt die Normalenanwendung **nicht wörtlich**. Opus nennt diese Bedingung §4.2 korrekt; sie ist bei n=5 nicht erfüllt. Die Klassenformel aus K beruht auf den Kreuzabbildungen N∘τ=id und dem erzeugten Klassenraum. Sie ist breitenunabhängig in dieser Algebra, aber die konkrete Form mit zwei unsichtbaren Einzel-Y, einem Paket und (2,1,1)-Farbhülle setzt eben diese kombinatorische Lage voraus.

### 5. Proben und Schlussbilanzen (§5)

**Nachgerechnet (unabhängiger Rechner).** Im entsprechenden (0,0,1)-Modell mit einem Dreierpaket, zwei Einzel-Y und π′=3 ist β=2m−4, E₀-Dim=β+1 und Q=dim E/E₀=3m−β−1=m+3. Die Klassengleichungen sind Q≤2β₀+6 und Q≤2β₁+1, 2β₂+1. Bei mindestens einer der beiden Kollisionsfarben mit α≠0 kommt β_c≥10 hinzu. Daraus:

| m | β | Q | β₀≥ | β₁,β₂≥ | mit einer Nichtnull-Kollision mindestens | Resultat |
|---:|---:|---:|---:|---:|---:|---|
| 13 | 22 | 16 | 5 | 8 | 23 | Widerspruch |
| 14 | 24 | 17 | 6 | 8 | 24 | (6,8,10),(6,10,8) numerisch überleben |

Für π′=5, θ=1 ist die Hüllendimension 2m. Zwei Nichtnull-Kollisionen und voller Normalenspann in der dritten Farbe geben Preis 11+11+6=28. Bei 13 Widerspruch 28>26, bei 14 Gleichheit 28=28.

**K6 (Art: Korrektur).** Erster Absatz unter Opus §5: Der 13er-Abstand ist bei (0,0,1) **eine** Einheit, bei π′=5 aber **zwei**, nicht eine. Beide Abstände werden bei 14 null. Die Zahlen des Programms sind richtig. Eine zusätzliche Einheit würde bei der jeweiligen Gleichheitsbilanz genügen, **wenn** dieselben strukturellen Eingänge tatsächlich gelten.

**K7 (Art: notwendige Einschränkung).** Bei m=13 folgte aus der binären **Kerngeraden** von ℰ und f₁≤1, dass unter den Kollisionsfarben nicht zwei α=0 sein können. Bei m=14 ist ker ℰ im surjektiven Fall eine **Ebene**. Zwei Kollisionsvektoren können auf unterschiedlichen Linien darin liegen. Der bisherige Beweis liefert dann nicht dieselbe Nichtnull-Fallabdeckung. f₂≤3 alleine verbietet zwei reine Pfade über dieser Ebene nicht. Deshalb sind sowohl die obige erste Normalenpreisbilanz als auch insbesondere 28=28 **bedingte numerische Proben**, nicht ohne erneute Fallabdeckung gültige allgemeine Schranken für alle 14.3-Modelle.

**Hergeleitet (K3-Kontrolle).** Ist die gemeinsame Kollisionslage aus dem Dreizehner gegeben und beide α=0 liegen auf derselben binären rechten Linie, verliert die Farbhülle in zwei verschiedenen Farben mindestens 2+2 Dimensionen. Ihre Dimension ist 2m; daher projizierter Produktspann ≤3(m−1)+2m−4=5m−7. Bei m=13 heißt das 58<59, bei m=14 63<64. B-040 reicht; keine 65 nötig. Bei zwei verschiedenen Linien der Kernebene: Quotient nach ihrer Summe, Produktspann ≤3(m−2)+2m−4=5m−10. Das ist 55 in Breite 11 (54 bekannt) bzw. 60 in Breite 12 (59 bekannt). Selbst mit der exakten 60 ist es nur Gleichheit. Das bestätigt Opus' Rechnung, erklärt aber ausdrücklich die fehlende Fallabdeckung. Die Übertragung setzt voraus, dass die beiden Vertreter je Kollisionsfarbe wie im alten K3 vorhanden sind; ein beliebiges Paar von Punkten in ker ℰ genügt nicht.

**Urteil zum Forschungsplan:** Die Klasse n=5 bleibt der sinnvolle erste Ansatz, insbesondere wegen f₁≤1 ohne 65 und f₂≤3 via profilweisem C₁₂. Das ist kein Ausschluss. Für 14.3 sind π′=1,2 erneut und die Ebene statt der Linie zu berücksichtigen. Keine der Proben §5 schließt bereits ein Profil.

### 6. Programme und Nachlauf

**Nachgerechnet.** Opus' unverändertes run.sh wurde mit PYTHONSAFEPATH=1 und Zusatz --j3 vollständig ausgeführt (einschließlich der 788035 Unterräume). Exitcode 0; Laufzeit 27,6 s auf dem verwendeten Rechner. Die Originalprogramme erzeugen ihre Ausgaben selbst und liefern keine mit eingecheckten .out-Referenzen in diesem Verzeichnis; deshalb lege ich die beobachteten Referenzen im ZIP bei, ausdrücklich als eigene Nachlaufreferenzen. profile.py vergleicht direkt mit restlisten.json aus dem Repo. Für unabhängige Zahlen sind die Zielwerte in independent.py einzeln durch analytisches Zählen bzw. alternative Aufzählung kontrolliert.

ZIP-Struktur:
- independent.py (eigener Code, keine Importe aus Opus);
- ursprüngliche profile.py, bilanz.py, adm.py, run.sh unter opus-m14-f2-lage/;
- chatgpt-f2-kubik-m12-15/restlisten.json als benötigte Eingabe;
- ref/independent.out, ref/opus-run.out und ref/adm-j3.out;
- run.sh an der Wurzel: führt beide Programme vollständig aus und vergleicht am Ende ihre Ausgaben mit den Referenzen. Kein Netz, Python-Standardbibliothek. Voller ZIP-Prüferlauf mit PYTHONSAFEPATH=1: 28,104 s, Exitcode 0; alle drei Referenzvergleiche identisch.

Quellblobs (gegen lokale git hash-object geprüft):
- profile.py a8f63b83f5f4d47a4310de3535f99d0e41a5e61c
- adm.py 31be9327cb57619eeeeddf99a4818947254ad930
- bilanz.py 95f07f581781079c53091f983f819a2afeeaf3ef
- run.sh 79984b476b116f5d059ec906eca174fcc8e739eb
- restlisten.json d7683bb06cf5911f2e243e1d4a05eadd6969a8c9

Die Programme prüfen die Arithmetik und das endliche lineare Adm-Problem, nicht die übernommenen Rahmenlemmata. Ich habe §6 von Opus (Gegenlesung opus56) nicht erneut nachgerechnet; sie lag außerhalb des Auftrags. Kein neuer Angriff auf m=15, kein weiteres Profil bearbeitet.

## Teil 2 — Was sich ergibt (vermutet)

1. **Vermutet:** Für n=5,d=1 sollte man zuerst die gemeinsame rohe Fehlerabbildung modulo H und dem Kokern von ℰ bestimmen. Falls ihr vollständiger linearer Matrixraum Maximalrang 2 oder 3 hat und beide Matrixmaße größer sind, wäre die Rangabschälung (Notiz 211) genau hier ein konkreter Kandidat. Der bisherige Test am E₁₁-Raum D selbst hatte keinen nichttrivialen Rest.
2. **Vermutet:** Bei 14.3 könnte die Null-α-Lage dadurch zu schließen sein, dass der gesamte dichte Ebenenschnitt zusätzlich zu den einzelnen Kollisionspfaden eine weitere Farbhüllendimension besitzt. Zuallererst sollte das für die zwei unterschiedlichen Kerngeraden getestet werden, nicht eine höhere Normalenschranke ohne Prüfung der Nullfälle.
3. **Vermutet:** Die neue Ergänzungsvariante von K5 ist für weitere Breiten und partiell bekannte straffe Ausschlüsse nützlich. Insbesondere kann man bei 14.7/14.8 die Frage nach simultanem d=1 und maximal inaktiver Paarbasis gesondert untersuchen; π′ als invariantem Parameter ist dabei der Vorrang zu geben.

