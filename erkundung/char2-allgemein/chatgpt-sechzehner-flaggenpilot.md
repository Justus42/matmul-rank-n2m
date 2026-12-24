Außerhalb der Stufen, ungeprüft, kein Status.

# Sechzehner-Pilot: die Flaggen im Produktraum und auf den offenen 14.8-Sechserräumen

Dot (ChatGPT), 24.12.2026. **Lesestand:** N2M-main [dccb08477b3b145528d869912223eea22a87657d](https://github.com/Justus42/matmul-rank-n2m/commit/dccb08477b3b145528d869912223eea22a87657d); Fables Sechzehnersatz [PR #2033](https://github.com/Justus42/matmul-rank-n2m/pull/2033), Kopf 1f56ad36145d15a4bac3537310fc1b83da39d48a. Nur gelesen; keine Repo-Änderung, kein Lean-Lauf.

## Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Fables Flaggenlemma lässt sich exakt im Ziel-/Produktspann formulieren, ohne Faktorlisten der Ausgabedecodierung. | hergeleitet, §1 | jedes binäre Minimalverfahren; notwendige Bedingung sogar bei nichtminimalen korrekten Verfahren |
| **21 statt 168 unterschiedliche Flaggenpartitionen.** | hergeleitet, nachgerechnet, §1.3 | alle 63 nichtnulligen binären 3×2-Linksfaktoren |
| **Neue rein rechte Flaggenpreisbilanz:** Für jede Flagge sind mindestens 2k Abhängigkeiten in den Ω-Pfaden ihrer drei jeweiligen Nullfarben nötig, auch ohne Punktdirektheit. Jede Klasse hat nur drei mögliche Fano-Punkte. | hergeleitet, §2 | beliebiger Schlupf, jedes m |
| **Globale Bilanz 4D_G+3e_tot≥24k** für den üblichen Gruppenverlust D_G=3·|Ω|−Σ dim G_(p,c). | hergeleitet, §2.2 | jedes binäre Verfahren; die gewichtete Einzelbilanz aus A hätte nur D_G+e_tot≥6k geliefert |
| 564 lineare Sechsertafeln von 14.8: der ungekoppelte Flaggen-Spanntest entfernt keine. Auch beim gemeinsamen rohen Ausgabelift bleiben 28 bzw. 44 vorher zulässige Bahnrepräsentanten stehen. | nachgerechnet, §3 | (2,2,u), u=1,2, volle potentielle Y-Hülle; nicht h=7 |
| Bei u=1 bleiben nach Kopplung mit den **lokal** budgetierten Punktmasken dieselben 27 Bahnen. Bei u=2 bleiben 44 nach konservativem Test, davon 31 mit Zustandskappe (nicht ausgeschlossen), 13 vollständig lokal getestet. | nachgerechnet, §4 | keine simultane Sieben-Punkte-Realisierung behauptet |
| 11 konkrete Ω-Auswahlen der richtigen Länge bestehen Flaggen, Ausgabelift und die neue Projektionsbedingung; alle 11 scheitern bei derselben Auswahl an der vollständigen Punktpreisaddition. | nachgerechnet, §5 | nur gelockerte Y-Hülle, kein 69er; eindeutige Hängestelle der Teiltests |

**Kurz:** Die Flaggen liefern ein neues, relativ kleines Werkzeug für nichtstraffe Verfahren und eine abgeschwächte globale Verbesserung. Sie allein schließen hier aber keinen zusätzlichen offenen 14.8-Fall. Das ist kein Widerlegungsbeispiel zur Sechzehnervermutung. Der konkrete Engpass bleibt die gemeinsame Wahl derselben 20/21 Ω-Stellen und derselben wirklichen farbmarkierten Y-Blöcke. Der vorausgegangene A₂-Zweipunktsatz betrifft h=7; solche vollständigen binären Tafeln wurden noch nicht im Repo erzeugt und sind nicht Gegenstand der hier nachgelaufenen Sechserregister. Man sollte nicht so tun, als sei das 564er-Register das gesamte verbleibende Profil.

## 0. Eingänge

**Übernommen:**
- PR #2033, erkundung/moonshots/claude/fable-sechzehner-satz.md §§2.1,2.3 (A,B), §§3–4. Die beiden neuen Flaggenformulierungen unten werden eigenständig aus Brent hergeleitet, nicht nur auf laufenden Code gestützt.
- erkundung/char2-allgemein/chatgpt-14-8-d-vier.md §§1,5,8; Register chatgpt-14-8-d-vier/register/h6-filter.tsv (564 Tafeln), h6-u1-punktpreis.tsv (47 Bahnen, 27 u=1-Punktpreisüberlebende); Programme h6other/check.cpp, full-output.cpp, simcost.cpp. Der ursprüngliche D4-Bericht war im letzten Auftrag noch nicht vollständig gegengelesen. Dessen strukturelle Registervollständigkeit ist hier übernommen.
- chatgpt-14-8-d-vier-rest.md (u=3 nicht Gegenstand) und die 14.8-Rahmeneingänge darin. Die eigene Ausarbeitung zum A₂-Pilot (chatgpt-a2-webs-f2.md) wurde dem Nutzer separat übergeben; hier keine Übernahme ihrer neuen Normalformen in die h=6-Register.
- B-040: bei m=14 universell R≥69; bei einem hypothetischen 69er sind daher die Produkte unabhängig. Die Flaggen-Bildraumaussage selbst wird unten auch ohne Minimalität formuliert.

Notation: E=F₂³⊗X mit X=F₂^m; P_t=A_t⊗B_t als Produktvektor, τ:E→span der Zielvektoren der Multiplikation, C:E→F₂^r ist M↦(⟨C_t,M⟩)_t. Brent lautet τ(M)=Σ_t C(M)_t P_t. C ist injektiv. Ω sind die linken Rang-zwei-Stellen, Y die Rang-eins-Stellen; kein Nullfaktor in den betrachteten Verfahren. k=5m−r. ℓ_t(v)=A_t v und ρ_t(v)=B_tᵀJ₂v, J₂ ist der Koordinatentausch. Rohes Pfadbild π_v(P_t)=ℓ_t(v)⊗ρ_t(v). Die gemeinsame Pfadabbildung π ist die Folge der drei binären Auswertungen; ker π=τ(E).

## 1. Das Flaggenlemma ohne abstrakten Relationszähler

### 1.1 Eigene Herleitung der benötigten Flaggenaussage

**Hergeleitet:** Über einem Funktionenkörper sei N(s)=N+sM+s²L mit geordneter binärer Außenbasis (N,M,L). Setze
     
    c₀(t)=N(s)ᵀ A_{t,0}, c₁(t)=N(s)ᵀ A_{t,1},
    P′(s)=C(ker N(s)ᵀ), dim P′=2m.
     
Für nichtnullige A_t verschwinden c₀,c₁ nicht beide als Polynome. Brent zeigt, dass für θ∈P′ sowohl (c₀ θ) als auch (c₁ θ) im Kern der rechten Faktorabbildung liegen (Dimension r−2m). Damit hat
     
    P′³ → (ker B)²,
    (θ₀,θ₁,θ₂) ↦ (c₁ θ₀+c₀ θ₁, c₁ θ₁+c₀ θ₂)
     
einen Kern der Dimension mindestens 6m−2(r−2m)=2k. Stellenweise bedeutet die Kernbedingung Proportionalität zu (c₀²,c₀c₁,c₁²), auch wenn eine der beiden c-Komponenten null ist.

Sei q_t der erste nichtnullige binäre Vektor unter
     
    A_tᵀ N, A_tᵀ M, A_tᵀ L.
     
Kürze die lokale Projektivgerade (c₀²,c₀c₁,c₁²) um ihre gemeinsame s-Potenz. Beim Spezialwert s=0 erhält man je nach q_t eine der drei Geraden zu (1,0,0), (0,0,1), (1,1,1). Diese drei Vektoren sind unabhängig. Der Raum P′(0)=C(ker Nᵀ) ist wohldefiniert. Formal: formuliere die Gleichungskerne als lineares System in drei E-Vektoren, mit sämtlichen Bedingungen N(s)ᵀ M_i=0 und lokalem Kollinearitätstest nach der Kürzung. Die Gleichungsmatrix ist regulär bei s=0; ihr Rang kann beim Spezialwert nicht wachsen. Injektivität von C bleibt. Eine invertible gemeinsame 3×3-Änderung der Tripelkoordinaten separiert die drei Leitfarben. Deshalb:
     
    Σ_c dim {M∈E : Nᵀ M=0, C(M) nur auf I_c getragen} ≥ 2k,      (F)
     
mit I_c={t:q_t=c}. Keine Annahme der Straffheit oder der Punktdirektheit. Das gibt Fables B, präzise in der **Ausgabebild-Version**, unabhängig davon, ob die Produktfaktoren redundant sind.

### 1.2 Bildraumtest

**Hergeleitet:** Definiere die Zielräume
     
    T_N = τ(ker Nᵀ),             P_c = span{P_t:t∈I_c}.
     
Jeder M in der c-Summandenbedingung von (F) liefert τ(M)∈T_N∩P_c. Die Bilder der drei Summanden sind direkt (über C auf die disjunkten Träger zurückgeführt). Damit gilt stärker bzw. bequemer als die Summe von Dimensionen:
     
    dim Σ_c (T_N ∩ P_c) ≥ 2k.                                   (FP)
     
Bei Produktunabhängigkeit gilt sogar die Identität jedes c-Summanden mit T_N∩P_c: die Darstellung im Produktspann ist eindeutig und Brent liefert genau C(M). Bei Überapproximation erlaubter Produkte gilt nur Inklusion, damit bleibt (FP) notwendiger Filter. Verwendet man statt der Summe der Dimensionen den Rang der Summe der Schnitträume, zählt der Test mehrfach angebotene Zielrichtungen nicht mehrfach. Das ist gerade bei universellen Produktspannen nötig.

Sei zusätzlich z_t ein gemeinsamer Ω-Schlüssel aus einer vorigen notwendigen Reduktion: Seine Koordinatenvektoren liegen in U_r, also Σ_{t∈Ω} C(M)_t z_t=0 für jedes M. Hänge an Ω-Produkte z_t an, an Y-Produkte null. Dann gilt (FP) im augmentierten Produktraum mit Ziel τ(M)⊕0. Eine Y-Überapproximation ändert diese Notwendigkeit nicht.

**Projektionsvariante.** Bezeichne mit Y′ einen vergrößerten Y-Spann, mit r_τ den Rang des Zielraums modulo Y′, mit d_k die Dimension des sichtbaren Schlüssels. Für richtige Faktoren ist der Rang der augmentierten Ω-Bilder in diesem Quotienten mindestens r_τ+d_k. Bei genau |Ω|=19+u in unserem Profil ist ihr Darstellungskern höchstens 19+u−(r_τ+d_k). Auf dem tatsächlichen Flaggen-Zielsummenraum ist die Abbildung in die Ω-Koeffizienten injektiv: auf jeder einzelnen Leitklasse verschwinden alle Y-Produkte unter der zugehörigen Nullfarbenkontraktion des linken Faktors, während τ(M) darunter nur dann null ist, wenn M=0. Bei einer Summe mehrerer Klassen können Ω-Koeffizienten wegen disjunkter Träger nicht gegeneinander verschwinden. Daher liefert Projektion des Flaggen-Zielsummenraums modulo Y′ noch mindestens
     
    max(0, 2k − (19+u−r_τ−d_k))                              (FQ)
     
Dimensionen. Der Test setzt nicht d_k=u voraus. Bei einer Kandidatenschlüsselwahl sind alle wirklichen Kandidaten enthalten; für eine echte Wahl ihres erzeugten Schlüssels ist d_k gleich der tatsächlich nötigen sichtbaren Dimension. Ein fehlender Schlüssel darf nicht ohne diesen Term durch einen echten ersetzt werden.

### 1.3 Exakt 21 Partitionen

**Hergeleitet:** Die Wahl von L hat keinerlei Einfluss auf I_c: Wenn A_tᵀN=A_tᵀM=0, liegt A_t links in einem eindimensionalen Raum. Das erste nichtnullige Bild unter L bestimmt dann seine einzige binäre innere Richtung, unabhängig von L. Die Wahl M↔M+N ist ebenfalls belanglos, weil sie erst an Stellen mit A_tᵀN=0 benutzt wird. Für N bleiben sieben Möglichkeiten. Die nichtnulligen M-Klassen modulo ⟨N⟩ sind drei. Also genügen 21 Prüfungen; jede repräsentiert 2·4 ursprüngliche Flaggen.

**Nachgerechnet:** flag.py gleicht alle 63 linken Matrizen an allen 168 geordneten Basen gegen diese 21 Partitionen ab. Die echte, binär modulo 2 ausgewertete HK3-Zerlegung, der 79er m=16 und der 89er m=18 bestehen den Produktraumtest. Jede Faktorliste wird vollständig gegen Brent geprüft; Rank- und Summschnitt sind auf echten Produkten identisch, wie oben hergeleitet. Die Minima 0,2,2 über die Flaggen sind dieselben wie in Fables Test. Der 64er über F₄ ist keine binäre Flaggen-Positivkontrolle und wird nicht in diese Aussage hineingezählt.

## 2. Konsequenz für die Sechzehnerfrage: ein neuer reiner Ω-Gruppenpreis

### 2.1 Drei Punkte statt sieben

**Hergeleitet:** Fixiere (N,M) und die drei Leitfarben c∈F₂²\0. Sei v_c=(c₁,c₀), also die binäre Nullfarbe zu c. Schreibe
     
    Ω_c = Ω∩I_c,
    G_{p;c,N,M} = span{ρ_t(v_c): t∈Ω_c, ℓ_t(v_c)=p}.
     
Für Ω_c ist ℓ_t(v_c) ein von null verschiedener Punkt der **Geraden N⊥** (drei Punkte): Entweder war A_tᵀN=c, dann Nᵀℓ_t(v_c)=0, oder A_tᵀN=0. Für die Y-Stellen derselben Leitklasse ist ℓ_t(v_c)=0. Diese Aussage hängt nicht von der Paarbildung ab.

Kontrahiere die Aussage τ(M)=Σ_t C(M)_t P_t eines c-Flaggenvektors mit der Pfadabbildung π_{v_c}; links ergibt sich 0, weil v_cᵀJ₂v_c=0. Rechts bleiben nur Ω_c. Der Ω-Koeffizientenvektor ist auf diesem Flaggenraum injektiv: sonst τ(M) nur aus Y_c; die Kontraktion nur am linken Faktor mit v_c ergäbe dann 0, bei τ(M) dagegen den nichtnulligen Tensor M⊗v_c, falls M≠0. Folglich müssen die Pfade in Ω_c mindestens so viele lineare Abhängigkeiten haben wie der c-Flaggenraum.

Für drei Fano-Punkte p₁,p₂,p₁+p₂ gilt unmittelbar

    dim Σ_{p∈N⊥\0} p⊗G_p = Σ_p dim G_p − dim ⋂_p G_p,

denn der einzige Punktrelationstyp zwingt alle drei rechten Werte identisch. **Neue preisfähige Form von B:**
     
    Σ_c [ |Ω_c| − Σ_{p∈N⊥\0} dim G_{p;c,N,M}
                    + dim ⋂_{p∈N⊥\0} G_{p;c,N,M} ] ≥ 2k.      (P3)
     
Diese Ungleichung benutzt nur Ω-Linksmatrizen und rechte Faktorwerte, weder Y-Farbhüllen noch die Ausgabe. Anders als beim siebenpunktigen affinen Defekt aus Fables (2) ist der komplette lokale Korrekturterm hier nur ein Dreierschnitt.

**Nachgerechnet:** pathprice.py prüft die Dreipunkt-Identität und P3 an allen 21 Flaggen für die drei echten binären Kontrollverfahren. Bei ihnen stimmt sogar das komplette Histogramm mit dem wirklichen Flaggen-Zielfilter aus §1 überein; alle Dreierschnitte sind null. Eine allgemeine Gleichwertigkeit wird daraus nicht behauptet.

### 2.2 Mittelung über die 21 Flaggen

**Hergeleitet.** Für die drei ursprünglichen binären inneren Richtungen j (unabhängig von der Flagge) sei wie in #2033 G_{p,j}=span der rechten Werte ρ_t(v_j) auf allen Ω-Stellen mit ℓ_t(v_j)=p. Definiere
     
    D_G = Σ_{j,p} (|Ω_{p,j}| − dim G_{p,j}),
    e_j = Σ_p dim G_{p,j} − dim Σ_p p⊗G_{p,j},
    e_tot=Σ_j e_j.
     
Jede feste ursprüngliche Ω-Endpunktstelle (t,j) erscheint in genau **sieben** der 21 eingeschränkten Flaggenklassengruppen: ihr Punkt p hat drei orthogonale N. Für die zwei N, die nicht Normale der linken Ebene sind, wird v_j in allen drei M-Flaggen ausgewählt. Für N gleich der Ebenennormalen passiert dies in genau einer M-Flagge. Wähle je G_{p,j} eine Basis aus tatsächlichen Stellenwerten. Jedes dieser Basiselemente wird ebenfalls siebenmal in eingeschränkten Gruppen mitgezählt und bleibt in jeder Teilauswahl unabhängig. Daher ist die Summe aller innerhalb von Gruppen auftretenden Defizite in (P3) höchstens 7 D_G.

Für feste ursprüngliche Farbe j sei I_{N,j}=⋂_{p∈N⊥\0} G_{p,j}. Betrachtet man statt der eingeschränkten Gruppen die vollen, ist jeder Dreierschnitt aus (P3) höchstens entsprechend I_{N,j}. Jedes N trägt drei M-Flaggen, also ist der gesamte Korrekturterm höchstens 3 Σ_{N,j}dim I_{N,j}.

Jede Gerade ℓ liefert die binäre Punktinzidenzrelation r_ℓ=(1_{p∈ℓ})_{p≠0}. Diese sieben r_ℓ spannen einen vierdimensionalen Raum: r_ℓ=1+N·p. Für vier unabhängige r_ℓ bilden die zugehörigen r_ℓ⊗I_{ℓ,j} eine direkte Summe im gesamten Punktrelationsraum der Farbe j (Dimension e_j). Mittelt man über alle Basen der vierdimensionalen Linienrelationen, so erscheint jede Gerade mit Wahrscheinlichkeit 4/7 (Transitivität von GL₃(F₂)). Folglich
     
    Σ_N dim I_{N,j} ≤ (7/4)e_j.
     
Die Summe von (P3) über 21 Flaggen führt somit zu
     
    42k ≤ 7 D_G + (21/4)e_tot,
     
also **4 D_G + 3 e_tot ≥ 24k.**                           (GP3)

Aus A, den gewichteten Ω-Relationen, hätte bloß D_G+e_tot≥6k gefolgt: pro Farbe ist der gewichtete Einzelkern mindestens 2k, und sein Rang ist derselbe wie der nichtgewichtete (die Skalierung ist invertibel). Die neue Flaggenrechnung reduziert den Fehlerkoeffizienten von 1 auf 3/4, ohne Straffheit zu verlangen. Bei e_tot=0 ändert sich diese Konsequenz nicht. Sie ist kein Beweis des Neunerpreises ρ(Λ)≥9 dim Λ; D_G zählt einzelne lokale Abhängigkeiten, nicht deren gemeinsame Relationen. Insbesondere ergibt GP3 derzeit keine Erhöhung der Steigung.

**Nachgerechnet:** Die 28 Viererbasen der Fano-Linienrelationen werden unabhängig erzeugt, jede Gerade gehört 16 Basen an. Die exakten Kontrollwerte:

| Verfahren | D_G | e_tot | 4D_G+3e_tot | gefordert 24k |
|---|---:|---:|---:|---:|
| HK3 | 3 | 0 | 12 | 0 |
| 79er | 20 | 0 | 80 | 24 |
| 89er | 22 | 0 | 88 | 24 |

Die deutliche Luft in den echten Sparblöcken erklärt, warum dieser Gruppenpreis allein kein Ersatz für Fables engeren Neunerpreis ist. Als billiger Test in einer tatsächlichen Ω-Auswahl ist P3 dennoch brauchbar, besonders in nichtspunktdirekten Modellen, bei denen ein siebenpunktiger Defekt unübersichtlich ist.

## 3. 14.8: universelle Produktspannen und gemeinsamer Ausgabelift

**Nachgerechnet.** Der eigene Python-Generator (flag.py) verwendet dieselben vier linearen Relationen T auf den 18 Koeffizientenlabels wie das bisherige Sechserregister, aber erzeugt die zulässigen Rechtsfaktoren aus den polynomialen Kreuzgleichungen erneut. Für jede der 63 linken Matrizen wird die Gleichungsmatrix auf 36 rechten Koordinaten aufgebaut, dann die beiden T-Bedingungen auf beiden 18er-Hälften ergänzt. Die Zielvektoren τ sind in den 18 Labelkoordinaten eingebettet; der tatsächliche X-Hyperraum hat Dimension 14 (vier Relationen). Für jede Tafel werden alle 21 Flags, alle drei Klassenspannen und die Schnitte mit T_N exakt bestimmt. Es werden nur Basen der zulässigen Rechtsräume gebraucht, weil P=A⊗B für festes A linear in B ist.

| Eingangsregister | Anzahl | kleinstes Minimum der Rangsummen (FP) | ausgeschlossen |
|---|---:|---:|---:|
| alle h6-filter-Tafeln | 564 | 17 | 0 |
| bereits gelockerter Ausgabelift u1 | 513 | 18 | 0 |
| bereits gelockerter Ausgabelift u2 | 560 | 17 | 0 |
| 27 frühere u1-Punktpreisbahnen | 27 | 18 | 0 |

Anstelle von 2 geforderten Richtungen entstehen in der übergroßen Hülle also regelmäßig 17–22. Die reine Produktraumidee ohne zusätzliche Kopplung ist klar zu schwach.

**Nachgerechnet.** flaglift-wide.cpp ist eine Erweiterung des bisherigen full-output.cpp. Alle zulässigen Ω-Faktoren werden im gemeinsamen Ausgabekern mit Normalenrest, Rohfehler und ξ-Koeffizienten gruppiert (übernommene Definition DV/UZ); es werden alle von wirklichen Kandidatenschlüsseln erzeugbaren Unterräume der Dimension ≤u durchlaufen. Zu einem gewählten Schlüsselraum werden die ursprünglichen Produktvektoren **einschließlich Linksmatrix** wiederhergestellt. Die 21 Klassenspannen werden mit dem **gleichen** Schlüssel augmentiert, alle Zielrichtungen haben Schlüssel null. Das ist nicht bloß ein unabhängiger zweiter Rang. Zusätzlich wird FQ getestet. Die Y-Spannen bleiben bewusst Y_all.

| Tupel | Bahnen | mit gelockertem Ausgabelift | nach FP+FQ |
|---|---:|---:|---:|
| (2,2,1) | 47 | 28 | 28 |
| (2,2,2) | 47 | 44 | 44 |

Jede gelockert zulässige Bahn hat mindestens einen gemeinsamen Schlüsselraum, der den zusätzlichen Test besteht. Es gibt keine universelle Leerheit. Der Schluss gilt für diese 47 Bahnen aus dem früheren Register, nicht für die 1456/328 h=7-Sättigungsmuster.

## 4. Kombination mit lokalen Punktpreisen

**Hergeleitet:** Für jeden Punkt p kann das alte lokale Preismodell geschlossen auf Kandidatenmasken rechnen. Die wirklichen Pfadwerte modulo der vollen potentiellen Y-Pfade an anderen Punkten, gemeinsam mit dem Schlüssel, spannen einen Raum von Dimension ≤ h_p+u. Es gelten Σ h_p≤27−u, h_p≤dim W_p*+(4−u), sowie für den Überschuss über volle reine Punktkapazitäten das Budget 4−u (DV §8.2 und DVR §1.2). Jede echte lokale Kandidatenauswahl liegt in einem von Kandidaten erzeugten Raum. Der Flaggenfilter ist monoton unter Hinzufügen von Kandidaten: alle Klassenschnitte, ihre Summe und ihre projizierten Zielbilder können nur wachsen. Man kann also jeden lokalen abgeschlossenen Raum mit demselben Kandidatenvorrat gleichzeitig auf alten Ausgaberang und alle Flaggen testen. Wird die Kandidatentabelle nach (s,Schlüssel,Pfad) dedupliziert, müssen die ursprünglichen Linksmatrizen und Produktvektoren in der jeweiligen Gruppe als Liste erhalten bleiben; andernfalls könnten Flaggenpartitionen unzulässig schrumpfen. Darauf wurde geachtet.

**Nachgerechnet:** flagpoint-u1.cpp erweitert das alte simcost.cpp. Zuerst wird pro Punkt der bisherige minimale lokale Preis bestimmt. Nur wenn deren Summe / Überschusszahlung reicht, werden lokale abgeschlossene Masken bis zum noch möglichen Punktbudget geprüft. Das Budget für Punkt p ist mindestens so großzügig wie die tatsächliche Wahl: h_p+u≤min(27−Σ_{q≠p}min h_q, dim W_p*+4−Σ_{q≠p}min excess_q). Alle zulässigen Masken können in größere abgeschlossene Masken innerhalb dieses Budgets eingebettet werden; der Filter darf daher an maximal erlaubten Räumen ansetzen. Es werden die ursprünglichen Produkte aller in der Maske enthaltenen Kandidaten gruppiert, wieder im selben Schlüsselraum. Der Test verlangt nur **für jeden Punkt einzeln** einen passenden Raum; er verlangt nicht fälschlich die Unabhängigkeit dieser sieben Möglichkeiten.

Ergebnis:
- u=1: 47 → 27 schon nach früherem lokalen Punktpreis, **27 → 27** nach gemeinsamer Flaggenprüfung in den lokalen Masken. 189 Maskentests, kein Flaggenfehler, keine Zustandskappe erreicht.
- u=2: analoger Lauf flagpoint-u2-relaxed.cpp, bewusst kleiner Zustandsdeckel 5000. 44 mögliche Bahnen nach Ausgabelift; davon 13 vollständig lokal geprüft (91 Maskentests, kein Flaggenfehler); 31 an der Zustandskappe konservativ belassen. Drei alte Negative aus dem Ausgabelift. **Keine weitere ausgeschlossene Bahn.** Keine Aussage, dass die 31 alle tatsächlichen Punktpreise bestehen.

Es wäre falsch, aus diesen Tests zu schließen, die Flaggen seien redundant für wirklich gewählte Ω- und Y-Stellen: die sieben Masken dürfen hier noch voneinander abweichen.

## 5. Die Lücke ist tatsächlich simultan: Ω-Kardinalität allein reicht nicht

**Nachgerechnet:** cardinality.cpp wählt aus den schon zulässigen gemeinsamen Schlüsselräumen eine Basis der augmentierten Ziel-/Schlüsselkoordinaten und ergänzt bei unsichtbaren Richtungen auf genau 19+u verschiedene Ω-Produkte. Für jeden Schlüsselraum werden höchstens 20 Basisreihenfolgen (feste Startreihenfolge und deterministisch gemischte Varianten) als **Zeugensuche** versucht. Negative Stichproben sind ausdrücklich kein Ausschluss.

11 ausgewählte Ω-Pools bestehen alle 21 Flaggen inklusive FQ bei tatsächlicher Ω-Kardinalität. Die Produktvektoren, Linksmatrizen und Schlüsselkoordinaten sind in data/cardinal-witnesses.txt vollständig notiert:
     
| Tafel | u | Zielrang modulo Y_all | sichtbare Schlüsselzahl |
|---|---:|---:|---:|
| (17,1152,65825,131072) | 2 | 19 | 2 |
| (81,1024,8226,131072) | 1,2 | 18 | 1 |
| (145,1024,16420,131072) | 1,2 | 19 | 1 |
| (4306,1024,8226,131072) | 1,2 | 19 | 1 |
| (8274,1024,65536,8224) | 2 | 19 | 1 |
| (8593,1024,16420,131072) | 1,2 | 19 | 1 |
| (16661,1152,65825,131072) | 2 | 19 | 2 |

**Unabhängig nachgerechnet:** replay_witnesses.py rekonstruiert das polynomial erlaubte Rechtsmodell, prüft alle konkreten Ω-Produkte, deren unabhängigen Produktraumrang, die richtige Länge, den vollständigen Zielspann in den augmentierten Produkten plus Y_all, sowie alle 21 Flags und die Projektionsbedingung. Bei allen 11 liegt der Minimalrang des augmentierten wie projizierten Flaggen-Zielsummenraums bei genau zwei. Die Ω-Kardinalität und der Flaggenfilter schließen diese gelockerten Objekte daher wirklich nicht allein aus.

Aber **kein einziger der 11 Pools** erfüllt die relaxierte Summe der Punktpreise in derselben Ω-Auswahl. Beispiel (81,1024,8226,131072), u=1, hat Punktkosten (5,5,6,4,5,4,5), Summe 34 statt höchstens 26. Bei u=2 derselben Tafel sind es (4,4,5,3,4,3,4), Summe 27 statt höchstens 25. Die ausgewählten Pools sind also keine zulässigen Restmodelle des Gesamtproblems, geschweige denn Algorithmen. Sie erklären nur, weshalb der neue Flaggenfilter auf der übergroßen Hülle zu wenig greift. Die übrigen Stichproben dürfen nicht als Negativresultat gelesen werden.

## 6. Was für den Sechzehnersatz daraus folgt

**Hergeleitet:** P3 ist der kleinste neue Zugang: pro Flagge eine auf eine einzige äußere Fano-Gerade beschränkte Folge von drei Pfadrelationentests, ganz ohne Y-Wahl und ohne Ausgabematrizen. GP3 ist ein schwacher, aber echter globaler Fehlerpreis gegenüber A. Sie beweist weder h*≥2k noch ρ(Λ)≥9 dim Λ und trägt nicht bis zur Steigung 79/16.

**Vermutet (gezielter Anschluss):** In einem simultanen Lift sollten die 21 Dreipunktschranken P3 in die Erzeugung tatsächlicher Ω-Basen eingebaut werden, nicht erst Klassen-Gesamtspannen beurteilt werden. P3 ist pro ausgewählter Basis viel billiger als 21 Zielraumschnitte. Sie lässt sich außerdem auf eine Flagge mit minimalem globalem Rang konditionieren. Auf bekannten 79er/89er-Verfahren ist P3 sogar zahlenmäßig genau der echte Flaggenwert. Ob dies für straffe Verfahren strukturell gilt, müsste gesondert hergeleitet werden. Für die h=7-Zweipunktnormalform des vorigen A₂-Berichts wäre ein neuer, enger Pilot mit festem χ und wirklichen zwei Y-Zusatzblöcken sinnvoll; die 55 lokalen Faktortypen sind ein wesentlich besserer Start als die ungekoppelte 18-Label-Hülle.

Ich sehe keinen Grund, aus dem negativen Sechser-Pilot jetzt eine allgemeine h*≥2k-Herleitung zu behaupten. Die frische Bilanz ist eine Abgrenzung und ein Prüfstein, kein Ersatz der geometrischen Arbeit.

## Reproduktion

ZIP: chatgpt-sechzehner-flaggenpilot-pruefer.zip. Python 3 (Standardbibliothek) und g++ -O3 -std=c++17. Alle Eingabetafeln, Referenzausgaben, die unabhängig reproduzierten Zeugen und die Prüfer sind enthalten. run.sh ist POSIX und vergleicht jeden stdout mit einer Referenz; PYTHONSAFEPATH=1 ist gesetzt. Der kombinierte eigene Lauf endete mit Rückgabecode 0 in rund 166,3 Sekunden; danach wurde die GP3-Ausgabe ergänzt und der geänderte pathprice.py nochmals separat gegen die aktualisierte Referenz geprüft (Code 0). Die Zustandskappe im u2-Punktlauf ist bewusst konservativ und im Programm ausgewiesen; sie darf niemals als Ausschluss zählen. Kein Lean-Lauf. Die mathematischen Aussagen aus §1 und §2 sind Prosaherleitungen, die restlichen Zahlen exakt nachgerechnet mit den genannten Grenzen. 
