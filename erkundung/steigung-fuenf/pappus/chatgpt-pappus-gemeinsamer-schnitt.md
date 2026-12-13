Außerhalb der Stufen, ungeprüft, kein Status.

# Pappus-Blöcke: ein gemeinsamer Schnitt über mehrere Geradenkomponenten

13.12.2026 · `Justus42/matmul-rank-n2m`, `main` am gelesenen Commit [`4e2739a9440a7b412a155e5992a2e732813e3a4a`](https://github.com/Justus42/matmul-rank-n2m/commit/4e2739a9440a7b412a155e5992a2e732813e3a4a), Merge PR #1107. Ausschließlich lesend. Körper aller Rechnungen: GF(11). Kein Lean, keine neue Kernsuche, keine Repo-Änderung, keine allgemeine Tensorrang-Untergrenze.

## 0. Ergebnis und Neuheitsgrenze

**Hergeleitet:** Die GKS lässt sich um einen lokalen Kopplungsterm erweitern. An einem farbigen Punkt c werden die Randbilder mehrerer Geradenkomponenten in *demselben* lokalen Gewichtsquotienten tensoriell mit ihren jeweiligen Geradennormalen verglichen. Beziehungen zwischen diesen Randbildern liefern Schlupfformen, die modulo sämtlichen getrennt geradenlokalen Schlupfformen unabhängig sind. Dazu reicht die Rechnung auf ausgewählten Komponenten und einem Punkt; ein vollständiger W+Q-Rang ist nicht Teil des Filters.

**Exakt gerechnet:** Der gespeicherte Kandidat 234, `chatgpt-gks27-best-smallcore.json`, besteht die vollständige GKS über alle 846 Gewichts-Flats, hat aber x=3. Auf dem dokumentierten 13-Term-Teilkern beträgt das Budget B=9 und die alte GKS liefert L=9. Drei ausgewählte Komponenten liefern an einem einzigen farbigen Punkt Randbilder der Dimensionen 1,2,2; ihr gemeinsamer Spann hat Dimension 4. Somit L+1=10>B. Der neue lokale Test verwirft den Kandidaten. Der direkte verkürzte W+Q-Rang bestätigt x(S)=1.

**Positivkontrollen:** F27 (gleiche e, ℓ, D und gleicher Körper wie Kandidat 234) besteht sämtliche 35 Flats. F108 hat e=18, ℓ=108, D=135 und direkten x-Wert 0. Beide bestehen den neuen Test auf den berechneten Schnitten. Für F108 wurde keine vollständige Flat-Aufzählung ausgeführt; das Bestehen aller GKS- und neuen notwendigen Bedingungen folgt jedoch aus dem unabhängig berechneten x=0 und den Modellvoraussetzungen. F27 dient zusätzlich als vollständig enumerierte Kontrolle.

**Wesentliche Einschränkung:** Dieser Negativzeuge ist nicht neu gegenüber dem bereits in `chatgpt-gks27-hyperplane.md` §4 hergeleiteten J-Filter für gesättigte Neun-Geraden-Netze. Der dortige volle gemeinsame Gewichtsraum J ist eindimensional und erklärt alle drei Defekte. Auch die einzelne zusätzliche Schlupfform auf dem hier benutzten Schnitt war bereits explizit dokumentiert. Neu hergeleitet in diesem Bericht ist die allgemeine, auf einen Punkt und beliebige ausgewählte Komponenten beschränkte Budgetungleichung und ihre Randbild-/Quotientenbegründung, nicht die Entdeckung des Defekts. Es wurde kein Zeuge gefunden oder gesucht, der auch den neueren J-Filter besteht. Das Erfolgsziel *gegenüber der alten GKS* ist erreicht; ein zusätzlicher praktischer Ausschluss gegenüber der neueren Filterkette ist nicht belegt. Hier wird abgebrochen.

## 1. Lesebasis, Modell und Testwahl

Alle Repo-Pfade in diesem Abschnitt relativ zu `erkundung/steigung-fuenf/pappus/` am oben fixierten Commit. Links lassen sich durch Präfix `https://github.com/Justus42/matmul-rank-n2m/blob/4e2739a9440a7b412a155e5992a2e732813e3a4a/erkundung/steigung-fuenf/pappus/` bilden.

- `chatgpt-whiteley-geradenkomponenten.md`, insbesondere §§2–3: GKS, duale Hebungsmatrix, 14 bisher geprüfte Eingaben. Alle zwölf damaligen Negativzeugen werden bereits verworfen. Die GF(11)-Kerne (4,26) und (4,27) des älteren Berichts sind daher ausdrücklich keine Vergleichszeugen hier.
- `claude/fable-eine-relation.md`, Sätze A–C: Teilkernmonotonie, Verkürzung, Budget und Kollaps. Verwendet wird die allgemeinere GKS-Herleitung, nicht die unreparierte Paarformel für abhängige Spalten.
- `gemini-gegenlesung-gks.md`: Gegenlesung von §§2.3–2.4 der GKS, Urteil trägt.
- `chatgpt-gks27-hyperplane.md`, insbesondere §§2.4,4,5,6: 376 auf Rang-3-Flats GKS-beständige, aber defekte Netzkerne; für die gespeicherten Kandidaten 234 und 41 zusätzlich vollständige Flat-Prüfung. §4 enthält bereits den gemeinsamen Gewichtslinien-/Triadenfilter. §5.1 warnt vor bloßer Lokalisierung eines vollen Q-Vektors ohne echte Verkürzung; §6.1 enthält den gewählten Schnitt und die zusätzliche Form. Blob `78adf88bb9360743275d500ee65b9bf91726ca2e`.
- `chatgpt-t14-e4-27.md`, §§0–2 und Beginn §3: neuere Filterkette einschließlich J=0, B1, F5, Abstands- und Mehrfachtripeltests. Kein Kandidat dieser Läufe erreichte die exakte x-Stufe. Ihre gespeicherten Ausschlusszeugen sind daher keine belegten GKS-beständigen x>0-Vergleichszeugen. Kein vollständiger Beweis, dass im gesamten Repo keine weiteren geeigneten Zeugen existieren.
- `chatgpt-f27-zertifikat.md` §2 und `chatgpt-t3-e4-26.md` §5: formaler Fächerquotient, Positivkontrolle F27.

Testdaten (Original-Blob-SHA; Termindices ab 0):

| Datei | Blob | Rolle |
|---|---|---|
| `chatgpt-gks27-best-smallcore.json` | `f989f8c1d9cb4a93a072d28dd010461b7fb491c4` | Negativzeuge 234 |
| `begleitchat-f27-kern-gf11.json` | `b2647beeefee224caf8c6d6f9871744317796de8` | kleinere Positivkontrolle |
| `begleitchat-f108-kern-gf11.json` | `df138a120c905f8fee08d08f340546edb20e9812` | bevorzugte Positivkontrolle |

Die GitHub-JSON-Inhalte wurden über den GitHub-Lesezugriff bezogen und in den lokalen Code verlustfrei nach Punkten/Tripeln/Gewichtszeilen transkribiert. Als Übertragungskontrolle wurde auf der kompakten JSON-Darstellung `[points,weights]` jeweils der FNV-1a-32-Wert separat im GitHub-Lesezugriff und im Python-Lauf gebildet: `2238c718`, `748c81da`, `1c639103`. Dies ist ein Konsistenzcheck, kein kryptographischer Identitätsbeweis über die Originaldateibytes. Die Blob-SHAs sind die vom Repo gemeldeten, nicht lokal neu gehashten Originalbytes. Direkter Netzwerkzugriff des lokalen Containers war nicht verfügbar.

**Modell:** Split-/Fächer-Klasse 𝔐 mit Termmenge Ω, E=K^e, vollrangiger Gewichtsmatrix A mit nichtnull Spalten a_t, drei verschiedenen kollinearen projektiven Punkten je Term, farbigen Punktidentitäten c, V_c=span{a_t:t∈Ω_c}, lokaler Fächercode N_c=M|Ω_c. D=Σ_c dim V_c; σ_f=2ℓ−2D+3e. Verwendet werden die Schlupfformidentität x=s−σ_f und Teilkernmonotonie aus der Lesebasis. Insbesondere wird kein unverkürzter lokaler Code für einen verkürzten Kern eingesetzt. Im Programm geprüft: kollineare nichtentartete Tripel, Gewichtsrang, B1 (Rang der a_t⊗η_t an jedem farbigen Punkt = 2dim V_c), tatsächliche Gewichtsdimension D−rank N=e und Zweidimensionalität aller rechten Termräume. Alle drei vollen Kerne sind straff (σ_f=0). Die vollständige H-Prüfung für Kandidat 234 wird aus dem früheren Bericht übernommen (dort auch 2^27-Teilmenge-Einzelschleife); sie wird hier nicht erneut durchgeführt. „Vollständige GKS“ im numerischen Vergleich bedeutet, wie im früheren Bericht, sämtliche Flats des konkreten Gewichtsmatroids, nicht alle 2^ℓ beliebigen Löschmengen. Der bewiesene Filter selbst gilt für beliebige T unter den Modellannahmen.

### 1.1 Vergleich mit Arithmetic Tensor Geometry

Gelesen: OpenAI, *Arithmetic tensor geometry*, 11.12.2026, Anhang A, erster Satz (Gaussian cut formula) in der offiziellen [TeX-Quelle](https://github.com/openai/math/blob/main/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex), Blob `0a77d073455e0aad605714aed0fc009598b633a6`, über GitHub-Lesezugriff. Die angegebene PDF-Datei war auf GitHub als Datei auffindbar, aber der Raw-PDF-Abruf und damit die Seitenbildprüfung waren nicht möglich; verwendet wurde deshalb der Satz im TeX-Original. Keine Behauptung, das vollständige PDF oder seine übrigen Resultate geprüft zu haben.

Für einen endlichen abelschen Code M und den zugehörigen Codetensor gilt nach Satz A.1 für einen Schnitt T|S:

    r_tensor(T)=|π_T M| |π_S M| / |M|.

Der Satz integriert logarithmische Schnittränge über gaußsche Schnitte für die geometrische Funktion. Für den linearen Gewichtscode M=row(A) über GF(q) folgt unmittelbar

    log_q r_tensor(T) = r(T)+r(S)−e
                     = dim(span A_T ∩ span A_S).

Dies ist reine Matroid-Konnektivität; für gegebene Teilmengenränge kommt keine neue Information hinzu. Insbesondere wird kein arithmetischer, adelischer oder asymptotischer Satz auf Pappus übertragen. Die verwendete Analogie ist allein das Messen der *gemeinsam* getragenen Information in einem Quotienten. Hier werden zusätzlich farbige Inzidenzen, Normalen und lokale Punktquotienten benötigt. Der neue Filter beruht auf elementarer linearer Algebra und nicht auf dem gaußschen Integral.

## 2. Bewiesener Filter: Ein-Punkt-Randkopplung

### 2.1 Der alte Raum und das alte Budget

Sei T⊂Ω eine Löschmenge, S=Ω\T. Setze V_c^T=span{a_t:t∈T∩Ω_c}, r(T)=rank A_T, E_c=E/V_c^T, und schreibe ā_{t,c} für das Bild von a_t in E_c. Das Budget ist

    B(T) = σ_f(Ω)+2(Σ_c dim V_c^T−|T|)−3r(T).

Jede Schlupfform λ besteht aus drei Inzidenzkoeffizienten je t∈S. Die Gleichungen lauten

    Σ_{c∈t} λ_{t,c}=0                                    (Term)
    Σ_{t∈S∩Ω_c} λ_{t,c} ā_{t,c}⊗η_t=0 ∈ E_c⊗K³*         (Punkt).

Hier ist η_t eine nichtnull Normale der projektiven Geraden, einheitlich normalisiert innerhalb jeder geometrischen Gerade. Die Quotientengleichung ist gleichbedeutend mit allen Auswertungen durch β∈(V_c^T)^⊥. Der Schlupfformraum H(S) hat Dimension s(S). Nach Fables A und B und der Schlupfformidentität gilt

    x(Ω) ≥ x(S) = s(S)−B(T).

Zerlege S in die alten GKS-Komponenten 𝒞(T): zunächst nach geometrischer Gerade, dann nach Zusammenhang über farbige Punkte auf derselben Gerade. Für C∈𝒞(T):

    q_{c,C} = dim(span(A_{C∩Ω_c})+V_c^T)−dim V_c^T,
    h_0(C) = r(T∪C)−r(T),
    L_C = max(0, 2|C|−Σ_c q_{c,C}+h_0(C)).

Die getrennten lokalen Schlupfformen H_C haben Dimension s_C≥L_C. Ihr direkter Summenraum H_loc=⊕_C H_C liegt in H(S), da die Termträger disjunkt sind. Alte GKS: L:=Σ_C L_C≤B(T) ist notwendig für x=0.

### 2.2 Randbilder (gemeinsamer Raum)

**Definition.** A_C ist der Raum aller auf C getragenen Koeffizienten λ, die nur die Termgleichungen erfüllen; dim A_C=2|C|. Für jeden an C inzidenten farbigen Punkt c definiere

    F_{C,c}: A_C → E_c⊗K³*,
    λ ↦ Σ_{t∈C∩Ω_c} λ_{t,c} ā_{t,c}⊗η_t.

Das vollständige Randbild F_C=(F_{C,d})_d hat Kern H_C. Für einen gewählten Punkt c schließe alle anderen Ports und lasse nur c offen:

    A_{C|c} = ∩_{d≠c} ker F_{C,d} ⊂ A_C,
    R_{C,c} = F_{C,c}(A_{C|c}) ⊂ E_c⊗K³*.

Also gilt die exakte Sequenz 0→H_C→A_{C|c}→R_{C,c}→0. Die Bilder verschiedener Komponenten am selben Punkt werden im *gleichen* Quotienten E_c gebildet. Nicht zulässig wäre, für jede Komponente separat durch ihre Gewichte zu quotieren und die so entstehenden Koordinaten ungeprüft zu identifizieren. Ebenfalls nicht zulässig wäre die Gleichsetzung farblich verschiedener Punkte mit gleichen geometrischen Koordinaten.

Wähle eine beliebige Teilfamilie I⊂𝒞(T), deren Komponenten c tragen. Definiere

    δ_c(I) = dim ker( ⊕_{C∈I} R_{C,c} → E_c⊗K³* ),
               (r_C)_C ↦ Σ_C r_C
           = Σ_{C∈I} dim R_{C,c} − dim Σ_{C∈I} R_{C,c}.

**Satz (Ein-Punkt-Randkopplung, EPR).** Notwendig für x(Ω)=0 ist für jedes T, c und I:

    Σ_{C∈𝒞(T)} L_C + δ_c(I) ≤ B(T).                      (EPR)

Sogar x(Ω) ≥ Σ_C s_C + δ_c(I)−B(T); die s_C müssen zur Verwendung der schwächeren EPR nicht exakt bestimmt werden.

**Beweis.** Jeder Tupelrand (r_C)_C in dem definierten Kern hat für jedes C einen Lift λ_C∈A_{C|c}. Die Summe seiner nullfortgesetzten Lifts erfüllt die Termgleichungen, an allen d≠c die Punktgleichungen komponentenweise und an c die Punktgleichung wegen Σ_C r_C=0. Sie ist also in H(S). Eine Änderung der Lifts liegt in H_loc. Die Abbildung des Tupelkerns nach H(S)/H_loc ist daher wohldefiniert. Sie ist linear: das folgt auch ohne Wahl linearer Lifts aus der Exaktheit der Sequenz. Ist die resultierende Klasse null, so sind die Koeffizienten auf jeder Komponente in H_C, da die Termträger disjunkt sind. Damit sind alle Randbilder r_C null. Die Abbildung ist injektiv. Es folgt dim H(S)≥dim H_loc+δ_c(I)≥Σ_C L_C+δ_c(I). Satz A und das Budget liefern EPR. ∎

**Quotienten und Doppelzählung:** Die Addition erfolgt nur auf der Ebene des Schlupfformraums und seines Quotienten nach H_loc. Sie behauptet nicht, dass jede einzelne zusätzliche Schlupfform kanonisch eine Klasse in Rel/Fan repräsentiert: x ist die Differenz s−B, und erst der Budgetüberschuss erzwingt den Defekt dort. Es wird keine Zahl von „gemeinsamen Gewichten“ ungeprüft zu x addiert. Die einzelnen Liftkerne sind gerade die bereits gezählten lokalen Schlupfformen. Für diesen Bericht wird nur ein Punkt auf einmal verwendet, bei Kontrollen der maximale δ-Wert über Punkte. Eine Addition über überlappende Schnittmengen oder über verschiedene T wird nicht benutzt.

### 2.3 Dreigeraden-Spezialform: tatsächlicher gemeinsamer Schnitt

Innerhalb einer Komponente ist η_t=η_C fest, daher R_{C,c}=U_{C,c}⊗⟨η_C⟩ für einen eindeutig bestimmten Unterraum U_{C,c}⊂E_c (nach Wahl einer nichtnull Normalen). Hat c drei Komponenten auf drei verschiedenen Geraden, so liegen deren Normalen im zweidimensionalen Raum x_c^⊥ und es gibt bis auf Skalierung genau eine Relation κ_1η_1+κ_2η_2+κ_3η_3=0 mit sämtlichen κ_i≠0. Dann

    δ_c({C1,C2,C3}) = dim(U_{C1,c} ∩ U_{C2,c} ∩ U_{C3,c}).

Denn die Gleichung Σ_i u_i⊗η_i=0 erzwingt in jeder Gewichtskoordinate die proportionale skalare Relation, also u_i=κ_i u mit einem gemeinsamen u. Umgekehrt liefert jedes solche u ein Tupel im Kern. Ein Schnitt in E_c statt in E ist wesentlich: lokal verkürzte Fächer können andere Gewichtsquotienten haben, auch wenn e(S)=1 ist.

Dies ist eine beschränkte Rechnung. Nur ausgewählte Komponenten werden auf den geschlossenen Ports eliminiert; danach wird in E_c⊗x_c^⊥ (Dimension höchstens 2dim E_c) verglichen. Weder der volle Rel/Fan-Quotient noch der volle W+Q-Rang wird hierzu berechnet. Würde man alle Randbilder F_C unbeschränkt über alle Punkte zusammenführen und ihren vollständigen Kopplungskern berechnen, erhielte man dagegen exakt den gesamten Schlupfformraum modulo H_loc; das wäre lediglich die volle Stressrechnung in Blockform. Diese Abkürzung wird hier ausdrücklich nicht als neuer Filter ausgegeben. Die EPR ist nur eine Untergrenze und kann globale Beziehungen über mehrere offene Ports übersehen.

## 3. Exakter Test

### 3.1 Baseline und Kontrollen

| Kern | e | ℓ | D | rank N | m | Farbränge | W | U | x |
|---|---:|---:|---:|---:|---:|---|---:|---:|---:|
| 234 | 4 | 27 | 33 | 29 | 25 | (17,16,15) | 48 | 72 | 3 |
| F27 | 4 | 27 | 33 | 29 | 25 | (16,16,16) | 48 | 75 | 0 |
| F108 | 18 | 108 | 135 | 117 | 99 | (63,63,63) | 189 | 297 | 0 |

Diese Zahlen wurden durch direkte Rangrechnung im formalen Fächerquotienten bestätigt, getrennt vom Filter und von der Schlupfformrechnung. W und U dienen ausschließlich der Gegenprobe. Für die verkürzte Rechnung werden die neuen Fächer aus den Annihilatoren von V_c^T aufgebaut. Für GKS über alle Flats bei e=4 werden alle projektiven Dualhyperflächen enumeriert und die Menge ihrer Nullträger unter Schnitten abgeschlossen. Jede Flat ist ein solcher Schnitt; umgekehrt sind diese Schnitte Flats. Ergebnis:

| Kern | Flats nach Rang 0–4 | Anzahl | Verstöße | max(L−B) |
|---|---|---:|---:|---:|
| 234 | 1,26,262,556,1 | 846 | 0 | 0 |
| F27 | 1,7,15,11,1 | 35 | 0 | 0 |

F108 ist eine echte Positivkontrolle, aber wegen e=18 wird nicht über alle projektiven Dualhyperflächen enumeriert. Der direkte x=0-Nachweis unter den geprüften Voraussetzungen zertifiziert mittels der bewiesenen notwendigen Bedingungen das Bestehen aller Schnitte. Zusätzlich werden T=∅ und der nichttriviale erste Koordinatenschnitt (99 gelöschte Terme, r(T)=17) tatsächlich gerechnet. F27 wird gewählt, um die vollständige Flat-Baseline mit gleichem e und ℓ wie beim Negativzeugen explizit zu reproduzieren.

### 3.2 Negativzeuge 234: ein Schnitt und drei Komponenten

Über GF(11), β=(7,7,0,1), T={3,6,7,9,12,14,15,16,18,20,21,22,24,26}, S={0,1,2,4,5,8,10,11,13,17,19,23,25}. r(T)=3, D(S)=10, e(S)=1, B=9. Der alte Bericht nennt sechs Komponenten mit L_C=(1,2,0,2,4,0) in der dortigen Reihenfolge; Summe 9. Die neue Rechnung bestätigt auch Σ s_C=9.

Wähle nur die drei Komponenten C1={0,19}, C2={1,11,23}, C3={4,8,17}, alle inzident am farbigen Punkt c=(Farbe 1,(1,0,0)). Hier V_c^T=0; der lokale Quotient hat Dimension 4, obwohl die verkürzte globale Gewichtsdimension nur 1 ist. An den anderen Punkten gelten die jeweils eigenen lokalen Quotienten. Normalisierte Normalen:

    η1=(0,1,1), η2=(0,0,1), η3=(0,1,5),
    η1+4η2−η3=0.

Aus der exakten Randbildrechnung, mit der Standardbasis des lokalen Gewichtsraums und in der Reihenfolge Gewicht⊗Normale, lassen sich die Amplitudenräume unmittelbar ablesen:

    U1=⟨(1,6,5,6)⟩,
    U2=⟨(1,6,0,6),(0,0,1,0)⟩,
    U3=⟨(1,6,0,6),(0,0,1,0)⟩.

Die Dimensionen sind 1,2,2, der gemeinsame Schnitt hat Dimension 1. Die fünf Randbasisvektoren haben Rang 4 (die vollständigen Zeilen stehen in der Rohausgabe). Damit δ=1, L+δ=10>9. Die EPR liefert x(Ω)≥x(S)≥1, obwohl GKS sogar auf diesem Schnitt mit Gleichheit besteht. Man muss keine weitere Komponente für den geradenübergreifenden Test aufnehmen; lediglich die alte GKS-Summe umfasst alle sechs Komponenten.

**Konkrete Form und Unabhängigkeit:** Die im älteren Bericht bereits ausgewiesene zusätzliche Form wird in der neuen Rechnung direkt verifiziert. Nichtnull λ_{t,c} in Farbfolge:

| t | λ |
|---:|---|
| 0 | (10,0,1) |
| 4 | (6,0,5) |
| 8 | (2,0,9) |
| 11 | (4,0,7) |
| 17 | (4,0,7) |
| 19 | (1,0,10) |
| 23 | (1,0,10) |

Der Rand dieser Form ist am gemeinsamen Punkt pro Komponente jeweils nichtnull, die drei Ränder summieren sich zu null. Alle anderen Ports jeder der drei Komponenten sind geschlossen. Wegen des nichtnull Randes ist ihre Klasse in H(S)/H_loc nichtnull; die neun geradenlokalen Formen und diese zehnte Richtung sind unabhängig. Der Schnitt erbringt also eine unabhängige Zusatzrichtung *vor* der vollständigen Stressrechnung. Die letztere bestätigt s=10, x(S)=1; die direkte W+Q-Rechnung bestätigt D(S)=10, m(S)=17, W(S)=29, U(S)=41 und x(S)=52−10−41=1.

### 3.3 Kontrollen des neuen Filters

| Kern/Schnitt | r(T) | B | ΣL | Σs_C (Diagnose) | max δ bzw. gewähltes δ | L+δ | exaktes s | x(S) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 234, obiger Schnitt, gewählte drei Komponenten | 3 | 9 | 9 | 9 | 1 | 10 | 10 | 1 |
| F27, ∅ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F27, Nullträger derselben β | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 0 |
| F108, ∅ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| F108, Nullträger erster Gewichtskomponente | 17 | 3 | 3 | 3 | 0 | 3 | 3 | 0 |

Bei den Kontrollen wird je ausgewähltem Schnitt der maximale Ein-Punkt-Kopplungsterm über sämtliche farbigen Punkte und dortige Komponenten berechnet. Dass für F27 dieselbe β einen Rang-1- statt Rang-3-Schnitt liefert, wird ausdrücklich nicht versteckt; es handelt sich um dieselbe Linearform, nicht um dieselbe Flat-Struktur. F108s erste Koordinatenform ist deterministisch gewählt, keine Suche. Das vollständige Bestehen der EPR für die Positivkontrollen folgt aus x=0, nicht aus einer erschöpfenden Enumeration sämtlicher EPR-Schnitte.

## 4. Verhältnis zum bisherigen J-Filter und Abbruch

**Bewiesen:** EPR nutzt lokale Quotienten, farbige Inzidenzen, mehrere Komponenten und Normalen. Sie verlangt weder ein unmutiertes Neun-Geraden-Netz noch einen globalen gemeinsamen Gewichtsschnitt J≠0 noch unabhängige Spalten auf der einzelnen Gerade. Die EPR-Dimension zählt ausschließlich kopplungsbedingte Richtungen modulo H_loc. Sie ist daher eine notwendige Bedingung für die ganze betrachtete 𝔐-Klasse unter den Voraussetzungen von §1. Sie kann grundsätzlich mit einer Auswahl von drei Komponenten implementiert werden. Sie ist im Beispiel strikt stärker als die alte GKS, auch wenn man dort h_0 durch das exakte h_C ersetzt.

**Übernommen und abgeglichen:** Im gesättigten Netz ist J=∩_τ W_τ bereits ein bekannter globaler Ausschlussfilter. Für Kandidat 234 ist J=⟨(2,1,10,1)⟩; das ist dieselbe Gewichtslinie wie ⟨(1,6,5,6)⟩ in §3.2 (Normierung durch 2^−1=6). Der neue Test lokalisiert also gerade einen Anteil des schon bekannten Defekts und ist auf diesem Kandidaten kein logisch unabhängiger Ausschluss gegenüber dem neueren Filter. Der J-Test würde ihn sogar ohne Verkürzung verwerfen. Der frühere 13-Term-Bericht enthielt auch die drei nichtnull Randbeiträge, allerdings nicht die allgemeine EPR-Budgetformulierung. Der Wert des neuen Arguments ist die allgemeine Quotienten-/Randraumformulierung und die kleine lokale Dimension, nicht ein neuer Rangwert. Eine Überlegenheit gegenüber J auf einer geeigneten gemeinsamen Stichprobe ist nicht nachgewiesen.

**Vermutung/Weiterarbeit, nicht ausgeführt:** Bei mutierten Netzen oder schrägen Geradenräumen mit J=0 könnte eine dreifache lokale Randbild-Intersection nach einem Schnitt weiterhin nichtnull sein. Ein GKS- und J-beständiger, exakt defekter gespeicherter Kandidat wäre der entscheidende nächste Test. Auch dann muss der Überschuss das ganze Budget übersteigen; ein einzelner nichtnull Randkern reicht bei positivem Puffer nicht. Aus dem jetzigen Beispiel folgt weder die Existenz eines solchen Zeugen noch eine Klassifikation aller Defekte. Der Test kann mehrportige globale Beziehungen übersehen. Keine neue Stichprobe, keine Parametersuche, keine asymptotische Steigungsänderung.

## 5. Reproduktion: Code und unveränderte Rohausgabe

Der folgende Code ist der tatsächlich ausgeführte Python/NumPy-Code mit den transkribierten Testdaten. Die Funktion `oneport` bildet die Ein-Punkt-Randbilder, berechnet zu Diagnosezwecken zusätzlich s_C, benutzt aber im Filter ausschließlich L+δ; `stress` und `direct` sind separate exakte Gegenproben. Alle Eliminationsoperationen erfolgen modulo 11 mit Ganzzahlen. Die Rangroutine arbeitet ohne numerische Toleranz. Der vollständige GKS-Flat-Scan wird nur für die zwei e=4-Eingaben aufgerufen. Die Auswahl von T und C für Kandidat 234 stammt aus dem dokumentierten Schnitt, nicht aus einem neuen Scan nach Defekten. Die Tests wurden lokal ausgeführt.

Speichere die beiden folgenden Codeblöcke als `data.py` und `check.py` im selben Verzeichnis und führe `python -u check.py` aus. Keine Repo-Schreibzugriffe oder Abhängigkeit von dessen Hilfsskripten. Alternativ können die Testdaten direkt aus den drei verlinkten Originaldateien gelesen werden.

### 5.1 data.py

```python
# Direct transcription of fixed blobs; compact triplet coding, weights by rows.
P=[(1,0,0),(1,10,1),(0,1,10),(0,1,0),(1,1,0),(1,5,9),(1,1,2),(1,10,9),(0,0,1),(1,3,0),(1,9,7),(1,1,10)]
neg=[(0,1,2),(0,3,4),(5,1,4),(5,1,4),(0,6,7),(5,6,2),(5,3,7),(5,1,4),(0,6,7),(5,6,2),(5,6,2),(0,3,4),(8,1,7),(5,3,7),(8,3,2),(8,6,4),(8,6,4),(0,6,7),(8,3,2),(0,1,2),(8,6,4),(8,1,7),(8,3,2),(0,3,4),(5,3,7),(5,6,2),(5,3,7)]
wn=[[6,8,4,0,3,10,0,3,5,9,10,8,9,9,6,9,0,5,2,2,0,2,4,7,2,6,8],[6,3,7,7,5,4,1,8,7,6,2,1,7,8,7,9,4,6,6,4,0,2,10,10,5,5,5],[4,1,0,1,8,6,4,1,6,6,6,8,10,3,3,10,4,1,9,6,1,7,8,9,6,8,4],[8,6,7,6,0,2,4,0,10,5,9,10,9,5,8,6,5,1,10,6,0,5,1,7,6,10,8]]
pos=[(0,3,4),(0,9,4),(0,6,7),(0,6,10),(8,6,4),(11,6,4),(8,1,7),(8,1,7),(8,1,7),(8,3,2),(8,3,2),(8,3,2),(5,3,7),(5,3,7),(5,3,7),(0,1,2),(0,1,2),(0,1,2),(11,1,2),(5,1,4),(5,1,4),(5,1,4),(5,1,10),(5,6,2),(5,6,2),(5,6,2),(5,9,2)]
wp=[[0,1,0,1,0,1,0,0,0,0,0,0,0,0,0,1,0,0,1,1,0,0,1,1,0,0,1],[0,0,0,0,1,1,1,0,0,1,0,0,1,0,0,0,0,0,1,0,1,0,0,0,1,0,0],[1,1,0,0,0,0,0,1,0,0,1,0,0,1,0,0,1,0,0,0,0,1,0,0,0,0,1],[0,0,1,1,0,0,0,0,1,0,0,1,0,0,1,0,0,1,0,0,0,0,1,0,0,1,0]]
P108=[(0,0,1),(1,1,2),(1,1,0),(1,10,1),(1,10,9),(1,5,9),(1,9,7),(1,1,9),(1,10,4),(0,1,10),(1,1,10),(0,1,5),(0,1,0),(0,1,2),(1,3,0),(1,2,9),(1,10,0),(1,0,0)]
t108=[[0,1,2],[0,3,4],[5,3,2],[6,1,4],[5,7,4],[5,1,8],[0,1,2],[5,3,2],[5,1,9],[10,3,9],[0,11,9],[0,3,8],[0,12,9],[5,1,9],[5,12,4],[13,1,4],[0,8,4],[0,1,7],[0,1,2],[0,12,9],[5,1,9],[14,12,2],[5,11,2],[5,12,7],[0,12,9],[0,3,4],[5,12,4],[15,3,9],[5,8,9],[5,3,11],[0,3,4],[5,3,2],[5,12,4],[16,12,2],[0,7,2],[0,12,11],[17,3,9],[17,1,4],[5,1,9],[8,3,4],[5,15,4],[5,3,6],[17,3,9],[5,3,2],[5,1,9],[10,1,2],[17,14,2],[17,1,6],[17,1,4],[5,1,9],[5,12,4],[13,12,9],[17,15,9],[17,12,14],[17,12,2],[17,1,4],[5,12,4],[7,1,2],[5,6,2],[5,1,14],[17,12,2],[5,3,2],[5,12,4],[16,3,4],[17,6,4],[17,3,15],[17,12,2],[17,3,9],[5,3,2],[11,12,9],[5,14,9],[5,12,15],[17,3,9],[17,1,4],[0,3,4],[8,1,9],[0,13,9],[0,1,10],[17,1,4],[0,1,2],[0,3,4],[6,3,2],[17,16,2],[17,3,10],[17,12,2],[17,1,4],[0,1,2],[7,12,4],[0,16,4],[0,12,13],[17,12,2],[0,1,2],[0,12,9],[14,1,9],[17,10,9],[17,1,13],[17,3,9],[0,12,9],[0,3,4],[15,12,4],[17,13,4],[17,12,16],[17,12,2],[17,3,9],[0,12,9],[11,3,2],[0,10,2],[0,3,16]]
s108=[[0,1,2,3,4,5,11,34,81],[5,6,7,8,9,10,11,22,45],[12,13,14,15,16,17,23,28,51],[10,17,18,19,20,21,22,23,93],[16,24,25,26,27,28,29,35,99],[4,29,30,31,32,33,34,35,63],[36,37,38,39,40,41,47,52,75],[9,41,42,43,44,45,46,47,70],[15,40,48,49,50,51,52,53,59],[53,54,55,56,57,58,59,64,87],[33,58,60,61,62,63,64,65,71],[46,65,66,67,68,69,70,71,105],[39,72,73,74,75,76,77,83,100],[3,77,78,79,80,81,82,83,88],[57,82,84,85,86,87,88,89,95],[21,89,90,91,92,93,94,95,106],[27,76,96,97,98,99,100,101,107],[69,94,101,102,103,104,105,106,107]]
w108=[[int(i in s) for i in range(108)] for s in s108]

```

### 5.2 check.py

```python
import numpy as np
from collections import defaultdict, Counter
from itertools import product
from data import *
import json
p=11
def rr(M,n):
    a=np.array(M,dtype=np.int64).reshape(-1,n).copy()%p if n else np.zeros((len(M),0),dtype=np.int64)
    piv=[]; i=0
    for j in range(n):
        u=np.flatnonzero(a[i:,j]);
        if not len(u): continue
        k=i+u[0]; a[[i,k]]=a[[k,i]]; a[i]=a[i]*pow(int(a[i,j]),-1,p)%p
        v=a[:,j].copy();v[i]=0; a=(a-v[:,None]*a[i])%p
        piv.append(j);i+=1
        if i==len(a): break
    return a[:i],piv

def rank(M,n): return len(rr(M,n)[1])
def ker(M,n):
    a,piv=rr(M,n); out=[]
    for j in range(n):
        if j in piv:continue
        v=np.zeros(n,dtype=np.int64);v[j]=1;v[piv]=-a[:,j]%p;out.append(v)
    return np.array(out,dtype=np.int64).reshape(len(out),n)
def norm(a): return tuple(int(x*pow(int(next(v for v in a if v)),-1,p)%p) for x in a)
def setup(P,tr,w):
    a=np.array(w).T; n,e=a.shape
    pts=[tuple((k,P[i]) for k,i in enumerate(t)) for t in tr]
    eta=[norm(np.cross(P[t[0]],P[t[1]])%p) for t in tr]
    assert all(len(set(t))==3 and np.dot(P[t[2]],h)%p==0 for t,h in zip(tr,eta))
    inc=defaultdict(list)
    for t,cs in enumerate(pts):
        for c in cs:inc[c].append(t)
    assert rank(a,e)==e and all(np.any(v) for v in a)
    d=sum(rank(a[ts],e) for ts in inc.values());sig=2*n-2*d+3*e
    assert all(rank([np.kron(a[t],eta[t]) for t in ts],3*e)==2*rank(a[ts],e) for ts in inc.values())
    # formal fan rows: (rho,s) with local signs s,-rho,rho-s
    rows=[]
    for c,ts in inc.items():
        for k in range(e):
            v=np.zeros(2*n,dtype=np.int64)
            for t in ts:v[2*t:2*t+2]=a[t,k]*np.array([(0,1),(-1,0),(1,-1)][c[0]])
            rows.append(v)
    rN=rank(rows,2*n); assert d-rN==e
    right=ker(rows,2*n)
    assert all(rank(right[:,2*t:2*t+2],2)==2 for t in range(n))
    print('n,e,D,sigma,rankN,m:',n,e,d,sig,rN,2*n-rN)
    return a,pts,eta,inc,d,sig

def cut(data,T,details=False):
    a,pts,eta,inc,d,sig=data;n,e=a.shape;T=set(T);S=set(range(n))-T
    r=rank(a[sorted(T)],e); bases={c:ker(a[sorted(T.intersection(ts))],e) for c,ts in inc.items()}
    B=sig+2*(sum(e-len(b) for b in bases.values())-len(T))-3*r
    todo=set(S); comps=[]
    while todo:
        C={min(todo)};todo-=C
        while True:
            cs={c for t in C for c in pts[t]}; more={t for t in todo if eta[t]==eta[min(C)] and cs.intersection(pts[t])}
            if not more:break
            C|=more;todo-=more
        comps.append(sorted(C))
    L=0; loc=[]
    for C in comps:
        q=sum(rank(a[sorted(set(C).intersection(ts))]@bases[c].T,len(bases[c])) for c,ts in inc.items() if set(C).intersection(ts))
        h=rank(a[sorted(T.union(C))],e)-r; l=max(0,2*len(C)-q+h); L+=l;loc.append(l)
    if not details:return r,B,L
    return r,B,L,comps,loc,bases

def flats(data):
    a=data[0];n,e=a.shape
    # all dual hyperplanes and their intersections, exact over finite field.
    hs=set()
    for i in range(e):
        for tail in product(range(p),repeat=e-i-1):
            b=np.array([0]*i+[1]+list(tail)); hs.add(frozenset(np.flatnonzero(a@b%p==0)))
    fs={frozenset(range(n))}
    for h in hs:fs|={f&h for f in fs}
    counts=Counter(); bad=0; mx=-10**9
    for T in fs:
        r,B,L=cut(data,T);counts[r]+=1;bad+=L>B;mx=max(mx,L-B)
    print('flats, violations, max L-B:',sorted(counts.items()),bad,mx)

def flux(data,C,bases):
    a,pts,eta,inc,d,sig=data
    # domain is term-balanced lambda=(u,v,-u-v), columns 2|C|.
    rows={}
    for c in sorted({c for t in C for c in pts[t]}):
        F=np.zeros((len(bases[c])*3,2*len(C)),dtype=np.int64)
        for j,t in enumerate(C):
            if c not in pts[t]:continue
            v=np.kron(bases[c]@a[t]%p,eta[t]);
            if c[0]==0:F[:,2*j]=v
            elif c[0]==1:F[:,2*j+1]=v
            else:F[:,2*j]=F[:,2*j+1]=-v
        rows[c]=F%p
    return rows

def stack(rows,n):return np.vstack(rows) if len(rows) else np.zeros((0,n),dtype=np.int64)
def oneport(data,T,selected=None,verbose=False):
    r,B,L,comps,loc,bases=cut(data,T,True); ports=defaultdict(list); sl=0
    for C in comps:
        M=flux(data,C,bases);n=2*len(C);s=n-rank(stack(list(M.values()),n),n);sl+=s
        for c,F in M.items():
            if selected is not None and (c!=selected[0] or C not in selected[1]):continue
            Z=ker(stack([v for d,v in M.items() if d!=c],n),n)
            H=rr(Z@F.T,F.shape[0])[0]
            if len(H):ports[c].append((C,H))
    best=0
    for c,ls in ports.items():
        h=sum(len(H) for C,H in ls);R=rank(np.vstack([H for C,H in ls]),ls[0][1].shape[1]);best=max(best,h-R)
        if verbose:print('port',c,'components/dim',[(C,len(H)) for C,H in ls],'sum,rank,defect',h,R,h-R,'bases',[H.tolist() for C,H in ls])
    print('cut rank,B,L,local exact,max port,lower:',r,B,L,sl,best,L+best,'components',len(comps))
    return B,L,best

def stress(data,T):
    a,pts,eta,inc,d,sig=data; r,B,L,comps,loc,bases=cut(data,T,True)
    S=sorted(set(range(len(a)))-set(T));M=flux(data,S,bases);s=2*len(S)-rank(stack(list(M.values()),2*len(S)),2*len(S));print('exact stress s,x(S):',s,s-B)

def direct(data,T):
    a,pts,eta,inc,d,sig=data; S=sorted(set(range(len(a)))-set(T)); n=len(S);e=a.shape[1]; ix={t:j for j,t in enumerate(S)}
    fan=[]; DS=0
    for c,ts in inc.items():
        Z=ker(a[sorted(set(T).intersection(ts))],e); K=[t for t in ts if t in ix]
        DS+=rank(a[K]@Z.T,len(Z))
        for z in Z:
            v=np.zeros(2*n,dtype=np.int64)
            for t in K:v[2*ix[t]:2*ix[t]+2]=int(z@a[t]%p)*np.array([(0,1),(-1,0),(1,-1)][c[0]])
            fan.append(v)
    R=ker(fan,2*n);m=len(R); P=[[],[],[]];Q=[]
    for t in S:
        g,h,c=map(lambda z:np.array(z[1]),pts[t]); g,h=next((i*g%p,j*h%p) for i in range(1,p) for j in range(1,p) if np.all((i*g+j*h-c)%p==0))
        rho,s=R[:,2*ix[t]:2*ix[t]+2].T
        P[0].append(np.kron(g,s));P[1].append(np.kron(h,rho));P[2].append(np.kron(c,rho-s));Q.append(np.kron(g,rho))
    W=P[0]+P[1]+P[2];w=rank(W,3*m);u=rank(W+Q,3*m)
    print('direct D,m,colors,W,U,x:',DS,m,tuple(rank(v,3*m) for v in P),w,u,4*n-DS-u)

def checksum(P,tr,w):
    h=2166136261
    for x in json.dumps([[ [P[i] for i in t] for t in tr],w],separators=(',',':')).encode():h=((h^x)*16777619)&0xffffffff
    return f'{h:08x}'

def explicit(N,T):
    _,_,_,_,_,bases=cut(N,T,True);S=sorted(set(range(len(N[0])))-set(T)); M=flux(N,S,bases)
    vals={0:(10,0),4:(6,0),8:(2,0),11:(4,0),17:(4,0),19:(1,0),23:(1,0)}
    z=np.array([vals.get(t,(0,0)) for t in S]).flatten();assert all(np.all(F@z%p==0) for F in M.values())
    for C in [[0,19],[1,11,23],[4,8,17]]:
        f=flux(N,C,bases);z=np.array([vals.get(t,(0,0)) for t in C]).flatten(); c=(0,(1,0,0)); assert all(np.all(F@z%p==0) for d,F in f.items() if d!=c)
        print('explicit flux',C,(f[c]@z%p).tolist())
def run():
    print('NEG 234',checksum(P,neg,wn));N=setup(P,neg,wn);flats(N);stress(N,[]);direct(N,[])
    T=[3,6,7,9,12,14,15,16,18,20,21,22,24,26];c=(0,(1,0,0));C=[[0,19],[1,11,23],[4,8,17]]
    print('selected T',T,'beta',(7,7,0,1),'C',C)
    assert T==np.flatnonzero(N[0]@np.array([7,7,0,1])%p==0).tolist()
    oneport(N,T,(c,C),True);explicit(N,T);stress(N,T);direct(N,T)
    print('F27',checksum(P,pos,wp));F=setup(P,pos,wp);flats(F);stress(F,[]);direct(F,[]);oneport(F,[])
    T=np.flatnonzero(F[0]@np.array([7,7,0,1])%p==0).tolist();print('same beta cut',T);oneport(F,T);stress(F,T)
    print('F108',checksum(P108,t108,w108));G=setup(P108,t108,w108);oneport(G,[]);stress(G,[]);direct(G,[])
    T=np.flatnonzero(G[0]@np.array([1]+[0]*17)%p==0).tolist();print('F108 first-coordinate cut, |T|',len(T));oneport(G,T);stress(G,T)
if __name__=='__main__':run()

```

### 5.3 Unveränderte Rohausgabe des endgültigen Laufs

```text
NEG 234 2238c718
n,e,D,sigma,rankN,m: 27 4 33 0 29 25
flats, violations, max L-B: [(0, 1), (1, 26), (2, 262), (3, 556), (4, 1)] 0 0
exact stress s,x(S): 3 3
direct D,m,colors,W,U,x: 33 25 (17, 16, 15) 48 72 3
selected T [3, 6, 7, 9, 12, 14, 15, 16, 18, 20, 21, 22, 24, 26] beta (7, 7, 0, 1) C [[0, 19], [1, 11, 23], [4, 8, 17]]
port (0, (1, 0, 0)) components/dim [([0, 19], 1), ([1, 11, 23], 2), ([4, 8, 17], 2)] sum,rank,defect 5 4 1 bases [[[0, 1, 1, 0, 6, 6, 0, 5, 5, 0, 6, 6]], [[0, 0, 1, 0, 0, 6, 0, 0, 0, 0, 0, 6], [0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0]], [[0, 1, 5, 0, 6, 8, 0, 0, 0, 0, 6, 8], [0, 0, 0, 0, 0, 0, 0, 1, 5, 0, 0, 0]]]
cut rank,B,L,local exact,max port,lower: 3 9 9 9 1 10 components 6
explicit flux [0, 19] [0, 7, 7, 0, 9, 9, 0, 2, 2, 0, 9, 9]
explicit flux [1, 11, 23] [0, 0, 6, 0, 0, 3, 0, 0, 8, 0, 0, 3]
explicit flux [4, 8, 17] [0, 4, 9, 0, 2, 10, 0, 9, 1, 0, 2, 10]
exact stress s,x(S): 10 1
direct D,m,colors,W,U,x: 10 17 (9, 10, 10) 29 41 1
F27 748c81da
n,e,D,sigma,rankN,m: 27 4 33 0 29 25
flats, violations, max L-B: [(0, 1), (1, 7), (2, 15), (3, 11), (4, 1)] 0 0
exact stress s,x(S): 0 0
direct D,m,colors,W,U,x: 33 25 (16, 16, 16) 48 75 0
cut rank,B,L,local exact,max port,lower: 0 0 0 0 0 0 components 9
same beta cut [0, 7, 10, 13, 16, 21]
cut rank,B,L,local exact,max port,lower: 1 1 1 1 0 1 components 9
exact stress s,x(S): 1 0
F108 1c639103
n,e,D,sigma,rankN,m: 108 18 135 0 117 99
cut rank,B,L,local exact,max port,lower: 0 0 0 0 0 0 components 9
exact stress s,x(S): 0 0
direct D,m,colors,W,U,x: 135 99 (63, 63, 63) 189 297 0
F108 first-coordinate cut, |T| 99
cut rank,B,L,local exact,max port,lower: 17 3 3 3 0 3 components 6
exact stress s,x(S): 3 0
```
