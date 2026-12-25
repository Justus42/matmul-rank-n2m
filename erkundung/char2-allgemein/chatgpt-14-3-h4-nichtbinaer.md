Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H4 außen: der nichtbinäre Teil, gemeinsamer Verdrehungsraum und Aktiv-/Inaktiv-Lift

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

Lesestand: 174ec362f8b426e73bcd960125544cc6ce9a0cbc, erster Commit auf main mit Auftrag erkundung/char2-allgemein/auftrag-chatgpt-14-3-h4-nichtbinaer.md. Die Auftragsdatei liefert dort HTTP 200, am Elterncommit 58288302018386d54d8e3694d23bf904a61cbc0b HTTP 404. Nur lesend gearbeitet. Prüfsummen in ref/repo-blobs.txt.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| 844 von 1040 nichtbinären Masken ausgeschlossen; 196 verbleiben | hergeleitet, nachgerechnet | H4 außen unter (IH₁₄) und den angegebenen Rahmen-Eingängen; kein R₂(14) als Eingang |
| Bei ω_L=0 fallen beide Fälle δ=0 und δ=1, auch die Varianten mit K₂≠0 | hergeleitet, nachgerechnet | Typ (3,1); gemeinsamer Verdrehungsraum und die tatsächlichen Labelrelationen, nicht eine separate Farbschätzung |
| Alle 152 Masken ohne (3,1)-verträgliche Keilkoeffizienten sowie sämtliche h=6-Varianten fallen | hergeleitet, nachgerechnet | die vollständigen h-Intervalle der H4-Eingangsmasken, ohne Grade ≥2 vorab auszuschließen |
| Alle 144 Masken mit gleichen Paketpunkten fallen | hergeleitet, nachgerechnet | zwei Symmetrieklassen gemeinsamer aktiver Schlüsselauswahlen; h=5, K₂=0 |
| Rest: ausschließlich verschiedene Paketpunkte, h=5, eine Keilkoeffizientenrichtung, ω_L≥1 | nachgerechnet | 196 Masken; genaue Schlüsselauswahlen und Kernzahlen in ref/rest-branches.jsonl |
| Gemeinsamer roher Lift: 145 Fälle vollständig ausgeschöpft, 633 an der Suchgrenze behalten | nachgerechnet | 778 untere Graphmodelle für K₂=0, 727 Symmetrieklassen; aus einer Suchgrenze wird kein Ausschluss abgeleitet |

**Kern:** Die Keilrelationen legen nicht nur einzelne Labelorte fest, sondern ganze affine Folgen von sieben Rechtswerten. Deren gemeinsamer Spann in der Verdrehungskoordinate muss mit jedem erforderlichen Kreuzwert den ganzen Verdrehungsraum erzeugen. Das ist erheblich stärker als ein Rangtest auf den Kreuzwerten allein. Der Fall ω_L=0 fällt bereits dort, unabhängig davon, welche der beiden Alternativen in Opus' Gleichung δ+dim(𝒰∩𝔗)=1 vorliegt. Für die Gleichpunktmasken reicht danach ein gemeinsamer Lift aller 17 Ω in denselben reinen Punktrechten.

## 1. Eingänge, Länge und die genaue Maske

**Übernommen.** Pfade unter erkundung/char2-allgemein/: chatgpt-14-3-h4.md (H4) §§1,2,5,8, einschließlich der Außenforderung; opus-gegenlesung-dot-h4.md (insbesondere §1.6); chatgpt-14-3-theta-zwei-binaer.md §§1–3 (der neue gemeinsame Labelrelationsansatz nur als Vorbild). Die dortige binäre K-Auswertung und der Schluss B′ werden für den nichtbinären Teil nicht übernommen. Aus erkundung/moonshots/claude/: opus-satz-k-d-allgemein.md (SK) §§2,3, insbesondere Satz D, reiner Relationspreis P und Griesmer; opus-theta-zwei-allgemein.md (TZ) §§1–3, insbesondere KV, KM, Q; fable-theta-zwei.md (FTZ) §§2,3,5,6, insbesondere G2, N, Keilpunkt, P; opus-theta-zwei-laenge.md (OTZL) §§1–3,5, insbesondere die Labelisomorphie und Paketgeometrie. Die Prosaeingänge sind übernommen, nicht durch diesen Lauf insgesamt gegengelesen.

**Übernommen.** A=F₂³, X=F₂¹⁴, F=F₂(z), dim V=27, B=⊕ B_c der reine Pfadraum mit β=23; B^E=Σ_c B_c in E=A⊗X ist direkt (g=0, K1). Die hypothetische Länge 69 besteht aus 46 Paargliedern, sechs Y in zwei Dreierpaketen und 17 Ω. Paketpunkte P,Q sind gleich oder verschieden. θ=2 gibt D_c/B_c≅T=F₂² in allen Farben; V/B besteht genau aus den Nullsummen-Labeltupeln. Jede nichtreine einfache Komponente p⊗x trägt ein Label t∈T mit

    λ_c p∧ℰ(x)=σ(t),  λ=(1+z,z+z²,z).

Die binären σ-Koordinaten des Registers sind relativ zur gemeinsamen γ-Richtung kodiert. k=dim K₂=dim ker(ℰ|X)≤2, da k_H=12. (IH₁₄) liefert R₂(j)≥5j für 3≤j≤13, R₂(1)=6 und R₂(2)=11. Lemma S gibt für einen rechten Schnitt der Breite j den Preis f_j≤2j−1 bei 1≤j≤11 (insbesondere f₁≤1, f₂≤3). Für j=12,13 benutzen die Programme nur die schwächeren Obergrenzen 24,26. R₂(14) wird nicht benutzt.

**Nachgerechnet.** Das Eingangsregister am genannten Commit ist bytegleich mit dem archivierten H4-Register. Von seinen 3148 Zeilen sind 1040 nichtbinär. input/masks.jsonl ist genau diese geordnete Teilfolge; Index 0 bezeichnet ihre erste Zeile. Kein fremder Bericht liegt im Prüferarchiv. Opus' Trennung stimmt: 144 gleiche Paketpunkte, 744 verschiedene mit binären δ-Koeffizienten (Typ (3,1)-verträglich), 152 verschiedene mit neuer δ-Richtung.

### 1.1 Der stärkere Codepreis gilt auch nichtbinär

**Hergeleitet.** Für jede reine Punktrelation Σ_p p⊗w_p=0 in einer Farbe gilt ℰ(w_p)=p⊗α mit *gemeinsamem* α (einzige Relation der sieben Fanoquadrate). Ist α≠0, liegen alle sieben p⊗α in ℰ(X). Wähle eine lineare Sektion auf A⊗⟨α⟩. Die Differenzen der sieben Rechte sind Kernwerte k_p mit Σp⊗k_p=0; sie bilden eine affine Karte A→K₂ (vier freie Parameter über K₂). Die sieben Rechte selbst sind folglich affine Karte, Rang höchstens vier, während mindestens sechs der reinen Tensoren unabhängig sind. Ergänzung zur reinen Basis erzwingt β_c−w_c≥2. Das ist SK §3.5, hier ohne ℰ binär und ohne U als Modul: A⊗⟨α⟩⊆U folgt bereits aus der vollen Relation.

Falls α=0, liegen alle nichtnulligen w_p in K₂. Wegen f₁≤1 sind sie paarweise verschieden. Bei k≤2 gibt es höchstens drei verschiedene Nichtnullwerte. Drei solche Werte summieren sich nur in der Lage k₁,k₂,k₁+k₂; die Tensorrelation erzwingt dann denselben linken Punkt. Es gibt keine nichttriviale gruppierte Punktrelation. Alle Eingangszeilen haben 0≤β_c−w_c≤1; daher ist ρ=Σρ_c=0 in sämtlichen Masken. Der gruppierte reine Punktspann ist pro Farbe direkt.

**Übernommen und hergeleitet.** Die äußeren puren Rechten spannen X (H4 §2, jede Ebene durch P,Q). Satz D (SK §3) verlangt Mindestgewicht neun im gruppennulligen Code der inaktiven Ω, aus der Unabhängigkeit K4 ihrer Kreuzklassen modulo B^E. Seine Dimension ist mindestens κ₀−(β+ρ−14)=κ₀−9. Griesmer: bei κ₀=11 wäre Dimension ≥2 und Mindestlänge 9+5=14; bei Dimension 3,4,5 usw. wächst der Mehrpreis weiter. Somit κ₀≤10 und mindestens sieben aktive Ω. Der frühere H4-Preis sechs aktive bei direkten Rechten ist nicht scharf genug. Der hier verwendete stärkere Preis gilt gerade auch in der nichtbinären Lage.

**Hergeleitet, endlicher Test.** Für die tatsächlichen aktiven Schlüssel wählen wir Teilmengen der Eingangsmaske. An derselben linken Matrix sind die Labelpaare unabhängig (sonst inaktiver Basistausch). Die Untergrenze sieben, die Außenforderung bezüglich jeder Ebene durch P,Q und beide Kreuzquotientenränge μ_c=max(0,17+β_c−3w_c) müssen auf *derselben* Auswahl gelten. Pro Farbe wird der einfache Rechtsquotient aus den beiden nativen Paketwerten im jeweiligen Transversaltyp berechnet (H4 §5). Keine einfache Vertreterwahl wird aus der Maske allein behauptet.

**Nachgerechnet.** pilot.py prüft alle Teilmengen (höchstens 13 Schlüssel pro Maske). 464 Masken fallen bereits hier. Der davon unabhängige Griesmer-Kontrollfall steht in §8.

## 2. Vollständige Behandlung der Koeffiziententypen, einschließlich nichtgrad-eins

**Hergeleitet.** Definiere N=M_bin=Σ_{f≠0} M_f, M_f=fℰ(X), h=dim₂N. Für jede Ebene L=ker f durch beide Paketpunkte gilt N=M_f: Die äußeren puren Rechten spannen X und ihre Auswertungen haben Form p⊗a, a=fℰ(x)∈M_f. Somit U=ℰ(X)⊂A⊗M_f und umgekehrt sämtliche Koordinaten von U in M_f. Insbesondere liegen die drei Keilwerte γ/λ_c jeder (auch zusätzlichen) Koeffizientenrichtung γ in N, denn sie sind Keile eines wirklichen einfachen Paketvertreters in Farbe c.

Sei H=N∩M_σ, M_σ der F-Spann der Keilkoeffizienten. Satz Q gibt n₀=dim₂(N/H)=4−rank_F M_σ, Bild U auf A⊗(N/H) voll (Dimension 3n₀). Schreibe N=N₀⊕H als **binären** Raum, dim H=h−n₀. Der Verdrehungsraum im Folgenden ist

    U_σ = U ∩ (A⊗H),     dim U_σ = 14−k−3n₀.

Keine Gradannahme wird benutzt. Die Wahl der binären Ergänzung N₀ ändert diese Aussagen nicht.

**Hergeleitet.** Eine Nichtnullrichtung γ liefert die drei Nichtnullwerte einer binären Ebene H_γ, weil 1/λ₀+1/λ₁+1/λ₂=0. Zwei verschiedene γ,γ′ können nie dieselbe Ebene liefern: Multiplikation mit γ′/γ würde deren drei Nichtnullwerte permutieren; F₂(z) hat keine nichttrivialen Einheitswurzeln. Falls zwei Ebenen sich in einer Geraden schneiden, kommt deren Gleichheit bei zwei *verschiedenen* Farbwerten vor und es gibt sechs Verhältnisfälle. Sonst stehen die vier binären Basiswerte direkt. Aus F-Rang vier und Dimension h≤6 folgt für zwei Richtungen:
- bei F-Unabhängigkeit n₀=2, dim H=4, h=6;
- bei F-Abhängigkeit müssen sich die Ebenen schneiden, n₀=3, dim H=3, h=6;
- F-abhängig und disjunkt würde h≥7 verlangen, entgegen H4 §8.

Für nur eine Richtung gilt n₀=3 und h∈{5,6}, die bekannten Keilwerte spannen zwei Dimensionen von H. Bei h=6 darf eine weitere Richtung in H vorhanden sein; sie wird nicht als Nullkoordinate gesetzt. Im h=5-Fall ist H die binäre Ebene mit den drei Kehrwerten; nach Skalierung wird sie ⟨s,t⟩, also die Koeffizientenform von (3,1). Dies ist die hier benötigte Bedeutung von Typ (3,1), unabhängig von einer Behauptung über höhere minimale Generatorgrade.

**Nachgerechnet.** Alle h=5-Masken mit zweiter binärer δ-Richtung sind unmöglich. Die übrigen Fälle werden mit den sieben h=6-Modellen der Koeffizientenebenen geprüft: eins für direkte Ebenen, sechs für Schnittgeraden. Die binären Koeffizienten 3 im Register werden als Summe der beiden Basisrichtungen umgesetzt, nicht als zusätzlicher freier Parameter. Nach Schlüsselzahl und Koeffizientenraum verbleiben 564 Masken (144 gleiche, 412 verschiedene mit einer Richtung, acht verschiedene mit zweiter Richtung).

## 3. Gemeinsame Labelrelationen als affine Rechtskarten

**Hergeleitet.** Für eine feste Schlüsselauswahl und Farbe c setze L_p⊂T als Spann der tatsächlich benutzten einfachen Labels am Fano-Punkt p, einschließlich der zwei nativen Paketlabels (bei gleichen Punkten im selben L_P). Der Relationsraum ist

    R_L = { (t_p)∈⊕_p L_p : Σ_p t_p=0 }.

Wähle linear einfache Vertreter an den Punkten und eine lineare Zerlegung des bei einer Relation erhaltenen reinen Pfades. Ziehe je Punkt den entsprechenden reinen Anteil ab. Dadurch erhält man linear in r∈R_L sieben Werte v_p(r)∈X mit

    [p⊗v_p(r)]=t_p,      Σ_p p⊗v_p(r)=0,
    p∧ℰ(v_p(r))=σ(t_p)/λ_c.

Die rechtsseitige rohe Relation bedeutet **genau**, dass v_p(r) eine affine Karte auf den sieben Nichtnullpunkten ist: v_p=d+Jp. Denn alle affinen Karten erfüllen die Relation (Σp_i=0, Σp_i p_j=0) und ihr Raum hat Dimension 4 dim X; der Relationsraum der Abbildung X⁷→A⊗X hat dieselbe Dimension. Also gilt die affine Karte auch nach ℰ. Dies ist der neue nichtbinäre Labelrelationshebel; kein gemeinsamer konstanter α wird ohne Rechnung vorausgesetzt.

**Hergeleitet.** Für eine skalare Koeffizientenkoordinate gibt es 4096 affine Karten A→A. Ihre Keilmuster p∧v_p besitzen je genau zwei affine Lifts, verschieden um die Karte p↦p. Denn der Kern besteht aus ausgerichteten v_p∈⟨p⟩ und die einzige Quadratrelation erzwingt alle Koeffizienten gleich. Wähle die eindeutige Lösung mit erster Koordinate von v_1 null. Dies ist eine *lineare* Sektion des Keilmusters. Für N erhält man je Relation eine feste affine Karte v^0_p und alle Bilder v^0_p+p⊗ν mit ν∈N. Für den gesamten Relationsraum muss ν:R_L→N linear sein. Beziehungen für verschiedene r werden daher nicht unabhängig getestet: relations.py erzeugt die zulässigen ν auf einer Basis und prüft alle ihre Summen. Der lineare Schnitt ist dieselbe Karte in jeder Relation.

### 3.1 Zwei Preise für reine Punktwerte

**Hergeleitet.** Für eine Relation sei P₀ die Menge ihrer labelnulligen Stellen mit ℰ(v_p)≠0. Die dazugehörigen reinen Tensoren sind unabhängig (reine Punktrelationsfreiheit aus §1.1). Ihre rechten Originalwerte spannen höchstens den Rang der affinen Punktzeilen (p,1). Ergänzt man diese Tensoren zur Basis, ergibt sich

    β_c−w_c ≥ |P₀| − rank{(p,1):p∈P₀}.

Diese Formel nutzt keinen Kernausschluss und keine spezielle Gestalt des Keilpunkts. Bei mehreren Relationen seien F_{c,p} die aus labelnulligen Werten erzwungenen Bild-Rechtsräume pro Punkt. Die wirklichen rechten Räume an diesen Punkten haben mindestens deren Dimension, und ihre Summe hat Rechtsrang höchstens rank Σ_p F_{c,p}+k, weil die ℰ-Kernrichtung höchstens k Dimensionen hat. Daher gilt weiterhin

    Σ_p dim F_{c,p}≤β_c,
    β_c−w_c ≥ Σ_p dim F_{c,p} − dim Σ_p F_{c,p} − k.

Die Formel benutzt ausdrücklich die direkte gruppierte reine Basis; für h=6 genauso wie für h=5.

**Hergeleitet.** Der durch H4 §5 vorgeschriebene rechte Quotient q_p(t) am Punkt p wird aus der nativen Transversalform berechnet. Die gemeinsame Belegung (ℰ(v_p(r)), q_p(t_p)) besitzt gegenüber ihrem ℰ-Rechtsspann höchstens k Zusatzdimensionen: sie ist Bild eines linearen Paars von Abbildungen auf X und dessen erster Kern hat Dimension k. Dies ist eine weitere gekoppelte Bedingung, gerade wenn die affine Folge mehrere gleiche Rechtswerte an verschiedenen Labelorten verlangt. coupled.py bildet diese untere Graphstruktur mit denselben ν-Wahlen. Die konstanten Koordinaten werden in der dritten Farbe bis auf GL(N₀) normalisiert (erste neue unabhängige Koordinate auf die nächste Basisrichtung); die beiden anderen Farben bleiben vollständig unnormalisiert, damit gemeinsame Belegungen nicht verlorengehen.

**Nachgerechnet.** Der lokale Test allein streicht keine der 564 Masken weiter. Er ist aber ein endlicher Eingang des gemeinsamen Tests und erzeugt die nötigen affinen Repräsentanten und alle erzwungenen reinen Punktgruppen. Resultat vor Mehrebenenfilter: 129648 Zweige (Schlüsselauswahl, h, Koeffiziententyp, k), mit jeweiligen unteren Graphmodellen. Weder ein unterer Graph noch eine überlebende Auswahl ist eine Faktorliste.

## 4. Der entscheidende gemeinsame Verdrehungsschnitt

### 4.1 Kreuzdefekte aus tatsächlichen Schlüsseln

**Übernommen.** KV/TZ §2.1: Für ein Ω mit Linker (p,q) hängen die Keile durch genau einen N_b zusammen, und

    ℰ(x)=p⊗ν_b+N_b/λ₀,  ℰ(y)=q⊗ν_b+N_b/λ₁,
    (p+q)∧N_b=σ(t₂).

Für eine zulässige Linke und ein vollständiges Labeltupel ist N_b eindeutig. Es ist komponentenweise eine lineare Gleichung im dreidimensionalen linken Raum. Im Grad-eins-Fall schreibt man N_b/λ_c=ñ_b⊗κ_c. In allen Koeffizientenmodellen aus §2 liegen diese drei Vektoren in A⊗H; sie sind schon durch Schlüssel und die festgelegten Keilkoeffizienten gegeben. Sie verschwinden für inaktive Ω.

**Hergeleitet, KM.** Für eine Ebene L=ker f durch P,Q sei W_f der Spann der tatsächlichen N_b/λ_c für aktive Ω außerhalb L, wobei c die innere Farbe des Ω ist. Innere Ω tragen nach KM keinen Defekt, Y liefern nach der linearen Labelkorrektur Werte in U. Bei einer Dekodierung verschwinden die Gesamtlabels. Also gilt A⊗N⊆U+W_f, weil M_f=N aus §2. Da W_f⊂A⊗H, folgt notwendig

    U_σ+W_f=A⊗H.                                     (D1)

Der reine Rangtest dim W_f≥3h−14+k wird für jede durch beide Paketpunkte gehende Ebene auf derselben tatsächlichen Schlüsselauswahl geprüft. Die ursprüngliche H4-Maske hatte im Wesentlichen nur eine einzelne maximale korrigierte Kreuzrangschranke; (D1) benutzt alle Ebenen und die wirkliche gemeinsame U_σ-Lage.

**Nachgerechnet.** defect.py erzeugt für jedes Koeffizientenmodell alle Schlüssel-N_b durch direkten linearen Keiltest (acht Kandidaten je skalarem Koeffizienten). Nach diesem notwendigen Rangpreis verbleiben 81676 der 129648 Auswahlzweige, zunächst noch dieselben 564 Masken.

### 4.2 Zusammen mit den affinen Rechtskarten

**Hergeleitet.** Seien aus den drei lokalen Graphen R_low der Spann aller erzwungenen Bild-Rechtswerte, und

    L_low = R_low ∩ (A⊗H) ⊂ U_σ.

Für jeden zulässigen Lift muss gelten

    dim L_low ≤ 14−k−3n₀,
    dim(W_f mod L_low) ≥ 3h−14+k                      (D2)

für sämtliche Ebenen f. Die zweite Ungleichung folgt durch Projektion auf (A⊗H)/U_σ. Im Gegensatz zu einer unabhängigen Schätzung der Farbränge wird derselbe R_low aus allen Farben gebildet, dann sein *Schnitt* mit dem gemeinsamen Verdrehungsraum. Zwei Rechtswerte mit verschiedenen Konstantenteilen dürfen bei der Bildung von L_low zusammenwirken: genau diese linearen Kombinationen erfasst kernelimg.

**Hergeleitet.** Zusätzlich prüfen wir:
- Die erzwungenen reinen Bildtensoren aller Farben stammen aus der direkten Summe B^E. Ihre lokale Gruppendimensionssumme minus ihr gesamter Bildrang ist höchstens 3k.
- Für jeden getesteten Teilraum S₀⊂U gilt: Die drei unteren Bildgraphen geschnitten auf A⊗S₀ liefern einen Raum kompatibler Nullsummen-Labeltupel. Dieser Raum hebt in V∩(A⊗ℰ⁻¹(S₀))³, weil jede seiner Bildkomponenten einen tatsächlichen D_c-Vertreter in der Urbildbreite besitzt und das Labeltupel nullsummig ist. Seine Dimension ist daher höchstens f_j, j=dim S₀+k. Die Programme testen den gemeinsamen beobachteten Rechtsspann, die Farbrechte, den gemeinsamen Verdrehungsschnitt sowie beobachtete Geraden und Zweierspanne. Kein Ausschluss beruht auf einer ungetesteten Schnittmenge.
- Im Typ (3,1), k=0, ω_L=0: Alle W_f liegen in a₀⊗⟨s,t⟩. (D1) zeigt, dass dieser zweidimensionale Raum U nicht ganz enthalten sein kann. Somit trifft ihn die Hyperebene U in genau einer Dimension, und die Voraussetzung für Opus' geschärfte P-Bilanz ist erfüllt. Bezeichne die Untergraphbilder mit C_c. Der echte Überlapp δ ist mindestens Σdim C_c−dimΣ C_c; ebenso dim(𝒰∩𝔗)≥dim((Σ C_c)∩𝔗). Ihre Summe darf höchstens eins sein. Dieser Test wird gemeinsam ausgeführt. Er ist hier nicht der tragende Ausschluss, siehe unten.

**Nachgerechnet.** globaltest.py koppelt alle drei unteren Graphen (mit normalisierten großen und unnormalisierten anderen Farben) mit (D2), dem direkten reinen Bild und den Schnittpreisen. 348 Masken und 10160 Auswahlzweige bleiben. Einzelne geprüfte Graphkombinationen (nicht Masken): 75632 am Verdrehungsrang, 115820 am Verdrehungsquotienten, 1976 an der reinen gemeinsamen Direktheit, 564 an rechten Schnitten verworfen. 9712 Graphkombinationen führen in konservativ behaltene Auswahlzweige; wegen Zwischencache gibt es 10160 solche Zweige. Die P-Zusatzbilanz muss in keiner getesteten Kombination als letztes Filterglied einen Ausschluss liefern.

Insbesondere **kein einziges ω_L=0-Modell** bleibt. Dies trifft beide Alternativen δ=1,dim(𝒰∩𝔗)=0 und δ=0,dim(𝒰∩𝔗)=1 bei k=0. Das Programm braucht sie nicht getrennt vorauszusetzen: Es findet schon keinen gemeinsamen Verdrehungsschnitt für die erzwungenen affinen Rechte. Auch k=1,2 überleben bei ω_L=0 nicht. Anschaulich muss W_f⊂a₀⊗⟨s,t⟩ einen Quotienten von Dimension 1+k erzeugen. Liegen z.B. die beiden verschiedenen Farbrichtungen a₀⊗κ₀ und a₀⊗κ₁ bereits in L_low, ist das unmöglich. Die unabhängige Gegenrechnung in §8 zeigt einen solchen realen Registerfall.

**Nachgerechnet.** Alle acht noch zugelassenen Masken mit zweiter δ-Richtung fallen, und auch *jede* h=6-Variante der übrigen Masken. Der gemeinsame Test enthält somit nicht stillschweigend nur den Grad-eins-Typ. Es bleibt ausschließlich h=5,n₀=3,dim H=2. Die Überprüfung von k=1,2 hat zu diesem Zeitpunkt noch 120 Masken mit wenigstens einer solchen Variante, später unverändert.

## 5. Roher gemeinsamer Lift bei h=5, k=0

**Hergeleitet.** Nun ist ℰ injektiv, sodass die rohen rechten Koordinaten in einem binären 15-dimensionalen Raum liegen und X eine Hyperebene dieses Raums ist. Der Normalensatz N verlangt Normalenrang genau 15: Jeder nichtnullige ζ:N→A erzeugt eine Keilabbildung vom Rang mindestens zwei, daher kann ihr Kern eine Hyperebene U nicht enthalten. Die 17 tatsächlichen Ω müssen also 15 normale Dimensionen erzeugen. Das gilt auch bei Verdrehung und wird nicht aus der binären Punktpreisform übernommen.

Für jede noch zulässige Auswahl wird jede mögliche gemeinsame untere Relationengraph-Belegung als Start gewählt. Die folgende endliche Suche enthält alle tatsächlichen aktiven Produkte und inaktiven Produkte (aber nicht alle Y-Fertigstellungen; das ist eine Ausschlussrelaxation). Sie führt:
- P_{c,p}: den bereits erzwungenen **reinen** Bild-Rechtsraum an jedem Punkt in jeder Farbe;
- je Punkt eine Tabelle einfacher Labelrepräsentanten, linear modulo P_{c,p};
- den gemeinsamen Rechtsspann R_low und den bisher gewählten Normalenspann.

**Hergeleitet, Aktivlift.** Für jeden aktiven Schlüssel werden alle ν_b∈N gewählt; N_b wurde bereits exakt aus (p,q,t₀,t₁,t₂) rekonstruiert. Die drei Rechte folgen aus KV. Ist das Label null, muss die Rechte in P_{c,p} aufgenommen werden. Existiert schon ein Vertreter desselben Labels, muss ihre Differenz in P_{c,p} aufgenommen werden. Sonst wird die Labeltabelle linear ergänzt. Alle reinen Punktgruppen müssen gleichzeitig direkt bleiben (in B^E), die rechte Lücke pro Farbe darf β_c−w_c nicht überschreiten, und die vorgeschriebene Quotientenabbildung auf dem gesamten beobachteten Rechtsspann muss linear sein. R_low hat Rang höchstens 14, und der notwendige gemeinsame Verdrehungspreis (D2) bleibt an jedem Knoten erhalten.

**Hergeleitet, Normalisierung.** Die rechte Konstantenprojektion der bisher gewählten Werte lässt einen Teilraum von N₀ fest. Konstantenkoeffizienten ν in diesem Spann werden vollständig aufgezählt. Eine erste neue unabhängige Konstantenrichtung kann durch eine GL(N₀)-Abbildung auf den nächsten gewählten Vertreter geschickt werden; ihre H-Komponente kann durch eine Scherung dieser neuen Richtung in H auf null gesetzt werden. Beide Transformationen lassen alle bereits gewählten Werte und den ganzen Keilraum fest. Dies ist eine Symmetriereduktion der gesamten gemeinsamen Suchlage, kein Zufallsfilter. Auch wenn der zugrunde liegende höhere Grad nicht festgelegt war, genügt sie für den verbleibenden abstrakten h=5-Raum.

### 5.1 Inaktive Ω auf derselben reinen Ergänzung

**Hergeleitet.** Nach der Wahl der aktiven Werte müssen genau 17−a inaktive Ω ergänzt werden, a Zahl der aktiven Schlüssel. Da ihre Labels null sind, haben sie N_b=0. Ihre drei Rechten lauten p⊗ν, q⊗ν, (p+q)⊗ν mit ν∈N∖0. Alle 42·31 Möglichkeiten werden erzeugt, keine weiteren Linken gesucht. Jede Wahl erweitert dieselben drei P_{c,p} und denselben Rechtsspann. Die K4-Kreuzklassen p⊗ℰ(y) müssen modulo dem gemeinsamen reinen Bild unabhängig sein; geprüft wird diese Unabhängigkeit modulo dem bereits **erzwungenen** Teil, also notwendig für jedes weitere Ausfüllen. Die Normale ist (p∧q)⊗ν.

Für schon gewählte Normalen N_act und P_{c,p} können die inaktiven Normalen in Farbe c nur in der Summe der Räume p^⊥⊗Coeff(P_{c,p}) und ihren möglichen Ergänzungen liegen. Jede noch nicht vergebene reine Punktdimension liefert höchstens zwei normale Richtungen. Damit ist die folgende Obergrenze notwendig (r ist Zahl der noch zu wählenden aktiven Ω):

    15 ≤ dim(N_act + Σ_p p^⊥⊗Coeff(P_{c,p}))
          + 2(β_c−Σ_p dim P_{c,p}) + r             für jede Farbe c.

Bei Abschluss der aktiven Wahl werden alle noch möglichen inaktiven Kandidaten unter den bisherigen Punkt-, Rechts- und Defektbudgets erzeugt. Ihr gemeinsamer Normalenspann muss mit den gewählten Ω Rang 15 erreichen; ihre Kreuzklassen müssen die fehlende K4-Dimension erreichen. Das ist eine Oberraumprüfung: ein zu kleiner Rang schließt aus, ein ausreichender Rang entlässt die Kandidaten noch nicht. Bei der Auswahl inaktiver Ω werden die drei Endpunktzwänge und K4 jedes Mal erneut auf dem gleichen Modell getestet. Die misslingenden Bedingungen sind monoton unter weiterer Vergrößerung der erzwungenen Räume; ein verworfener Kandidat kann nicht durch spätere Erweiterung gerettet werden. Die Auswahl erfolgt in aufsteigender Kandidatenreihenfolge und ist vollständig bis zu einer ausdrücklich protokollierten Suchgrenze.

**Hergeleitet, Grenzen.** Der C++-Lift ist bewusst etwas schwächer als die direkte Python-Kontrolle: Er lässt die zusätzlichen Schnittprüfungen am Blatt weg. Er lässt außerdem fehlende reine/Y-Richtungen offen. Ein OUT braucht keine Fertigstellung: Es zeigt bereits die Unvereinbarkeit der notwendigen Aktiv-/Inaktiv-Daten. Ein PASS oder LIMIT wäre keine Faktorliste. Der Lauf liefert keinen PASS, nur OUT und LIMIT.

### 5.2 Exakte Symmetrien

**Hergeleitet.** Eine GL₃-Karte auf A wirkt gleichzeitig auf Linke und den ersten A-Faktor der Rechtsauswertung; der Keilwert geht gemäß der Außenquadratkarte mit. Über F₂ ist die Determinante jeder invertiblen Karte eins. Innere GL₂-Aktionen permutieren die drei Farben; dabei permutieren auch κ₀,κ₁,κ₂ durch genau eine GL₂-Karte des gemeinsamen Verdrehungsraums. Nullsummen-Labels bleiben Nullsummen-Labels. Für inaktive Ω ändern die dadurch vertauschten Kreuzklassen sich nur um die reinen Endpunktwerte (K4). Alle Rangbedingungen bleiben invariant.

Bei gleichen Paketpunkten kann zusätzlich die Labelbasis beliebig gewechselt werden (die beiden nativen Labels spannen am selben Punkt ganz T). Bei verschiedenen Paketpunkten verwenden wir nur die linke Stabilisierung der beiden Punkte oder die gleichzeitige Vertauschung der beiden Paketpunkte und der beiden Labels. Die Transversaltypen werden durch die entsprechende Umbenennung der Rechtsquotientenbasis mitgeführt. prepare_lift.py erzeugt für jede Auswahl alle zulässigen Transformationen und bildet einen kanonischen Schlüssel aus β,w,Transversalformen, tatsächlichen aktiven Schlüsseln und Keilmap (bei gleichen Punkten wird diese in den Normalenkoordinaten kanonisch ausgerichtet). Diese Gleichheiten sind auf dem **relaxierten gemeinsamen Liftmodell** gemeint; eine Symmetrie einer nicht vorliegenden gesamten Faktorzerlegung wird nicht behauptet.

**Nachgerechnet.** Von 10160 nach §4 verbleibenden Auswahlzweigen haben 8708 k=0. Sie ergeben 727 Symmetrieklassen, davon zwei mit gleichen Paketpunkten (je 144 Mitglieder). Alle möglichen gemeinsamen unteren Graphbelegungen für die Vertreter, soweit (D2) und gemeinsame reine Direktheit tragen, ergeben 778 Rohsuchfälle. Die zwei gleichpunktigen Fälle werden vollständig ausgeschöpft, auch unabhängig im Python-Lift mit zusätzlichen Schnittprüfungen:
- acht aktive Ω: Python 3649 Knoten, keine vollständige Belegung;
- neun aktive Ω: Python 16645 Knoten, ebenfalls keine Belegung.

Der C++-Lauf mit zusätzlichem Normalenpreis endet in diesen zwei Fällen bei 4331 bzw. 7285 Knoten ohne Blatt. Beide Symmetrieklassen und damit alle 144 gleichen Paketpunktmasken fallen.

**Nachgerechnet.** Der breitere Rohsuchlauf (zwei Kerne, rund 4 Minuten 42 Sekunden für die reine C++-Phase) verwendet höchstens 50000 Knoten für die zwei gleichpunktigen Fälle, höchstens 10000 für jeden übrigen Rohsuchfall. Insgesamt 145 Fälle OUT, 633 LIMIT, kein PASS. Jede Auswahl einer Symmetrieklasse entfällt nur, wenn **alle** ihre gemeinsamen unteren Rohmodelle OUT sind. Die LIMIT-Fälle werden einschließlich ihrer Auswahl und Modell-ID in der Restliste behalten. Bei k=1,2 wurde die echte Rohhebung in X mit den gemeinsamen Kernwerten nicht durchgeführt; sie bleibt vollständig im Register.

## 6. Bilanz und Rest

| Stufe | Gleiche Punkte, Typ (3,1) | Verschiedene Punkte, Typ (3,1)-verträglich | Zweite Keilkoeffizientenrichtung | Summe |
|---|---:|---:|---:|---:|
| Eingangsregister |144|744|152|1040|
| Schlüsselzahl, Koeffiziententyp, lokale Relationen |144|412|8|564|
| Gemeinsamer Verdrehungsschnitt |144|204|0|348|
| Gemeinsamer Aktiv-/Inaktiv-Lift k=0, begrenzt |0|196|0|196|

**Nachgerechnet.** Die 196 Masken haben genau folgende Breiten:

| β | w | Masken |
|---|---|---:|
| (6,6,11) | (6,6,10) |8|
| (6,7,10) | (6,7,9) |112|
| (7,7,9) | (7,7,8) |16|
| (7,7,9) | (7,7,9) |60|

Damit sind unter anderem alle Masken (7,8,8), alle (6,8,9), die 152 Keiltypfremden und alle h=6-Varianten ausgeschlossen. Die Resttabelle betrifft nur verschiedene Paketpunkte. Sämtliche 196 haben ausschließlich h=5, ω_L≥1; es gibt 76 Masken nur mit k=0, 104 mit k=0 oder 1, und 16 mit k=0,1,2.

**Nachgerechnet.** ref/rest.jsonl listet jede Maskenzeile mit ihrem Index in input/masks.jsonl. ref/rest-branches.jsonl enthält die genaue Schlüsselauswahl, h, Koeffiziententyp, k, jeden W_f (Basisbitvektoren), Symmetrieorbit, Ergebnis (offen oder K2-nicht-gehoben), die noch nicht ausgeschöpften Modell-IDs und ω_L. Die 8336 verbleibenden Auswahlzweige splitten sich in 6884 bei k=0, 1292 bei k=1, 160 bei k=2. Im k=0-Fall sind ausschließlich unvollständige Rohsuchfälle übrig. Es wurden *keine* anderen Profile, H5 oder H6 aufgenommen.

**Hergeleitet, genaue Hängestelle.** Bei k=0 fehlt im Rest der vollständige gemeinsame Lift von den ausgewählten tatsächlichen Labelschlüsseln und unteren affinen Relationengraphen zu allen 17 Ω mit gemeinsamem P_{c,p}; der notwendige Normalenrang 15 und K4 werden bereits im Lift verwendet. Die 633 Rohsuchfälle endeten an der Suchgrenze, nicht an einem erfüllten Blatt. Bei k=1,2 kommen zusätzlich die unabhängigen Kernkoordinaten der affinen Rechtskarten dazu: Man muss sie farbübergreifend in *denselben* k-dimensionalen Kern K₂ heben, einschließlich der rechten Quotientenabbildungen. Die bisherigen unteren Bildgraphen verteilen diese fehlenden Koordinaten noch nicht. Eine weitere reine Maske reicht nicht.

**Vermutet (gezielter Wiedereinstieg).** Beim Rest mit min β_c=6 dürfte eine Zustandskompression der inaktiven Ergänzung durch den bereits erzwungenen reinen Punktspann und dessen Quotientennormalen die Suche deutlich verkürzen. Der Rohsuchlauf zeigt viele Verwerfungen am gemeinsamen Normalenbudget, aber bisher keinen hinreichend kleinen erschöpfenden Test für diese 120 Masken. Bei k>0 soll der gemeinsame K₂-Lift der affinen Folgen direkt als 4k-Parameter-Abbildung je Relation aufgesetzt werden, statt getrennte Fehlkoordinaten je Punkt zu wählen. Beides ist hier nicht als Eingang benutzt.

## 7. Prüfer und Laufgrenzen

**Nachgerechnet.** Das ZIP enthält ausschließlich den nichtbinären Eingangsdatensatz, eigene Programme, Prüfsummen und Referenzen. run.sh ist POSIX-sh; es setzt PYTHONSAFEPATH=1 und nutzt bei der C++-Phase zwei parallele Prozesse. Es sind weder externe Python-Pakete noch Lean nötig.

Standardlauf erzeugt die gesamten gemeinsamen Register, 778 Rohmodelle, und rechnet **alle 145 ausschließenden Rohsuchfälle** eigenständig erneut, zusätzlich den ersten LIMIT-Fall als Kontrolle (146 Tests). Die übrigen 632 unvollständigen Rohsuchfälle werden konservativ behalten, nicht aus Referenzzahlen ausgeschlossen. Der ursprüngliche vollständige begrenzte Lauf mit 778 Fällen steht in ref/pilot-full.out. FULL=1 sh run.sh rechnet auf Wunsch alle 778 mit denselben Knotengrenzen erneut. Der Standardlauf liefert exakt das gleiche Restregister; ref/recheck.out ist seine exakte C++-Referenz. Die großen Zwischenregister werden über SHA256 vollständig verglichen. Keine Kopie von CLAUDE.md oder fremden Berichten. Alle Programme laufen lokal, nur Lesedaten des Repos.

**Nachgerechnet.** Laufzeit des Standard-Gesamtprüfers: 73 Sekunden, Rückgabecode 0 (aus /tmp, mit gesetztem PYTHONSAFEPATH=1). Der explorative vollständige 778er-C++-Lauf brauchte 282 Sekunden parallel, zuzüglich derselben Vorstufen. Alle Verhältnisse sind exakte F₂-Rechnungen; nirgends MILP-Negativ, Fließkomma oder Zufallsfilter.

## 8. Unabhängige Kontrollen und Gegenproben

**Nachgerechnet.**
1. independent.py zählt die 128 skalaren Belegungen der sieben Punkte direkt: exakt 16 erfüllen Σ p v_p=0, und dies sind genau die affinen Folgen. Unabhängig von der Templateabbildung des Hauptprüfers.
2. Die 32767 Nichtnullabbildungen ζ:F₂⁵→A liefern per direkter Auszählung 217 Keilabbildungen vom Rang zwei und 32550 vom Rang drei. Kein Rang eins. Dies kontrolliert den Normalenrang 15 genau für die verwendete Hyperebenenlage k=0.
3. Gezielte Gegenprobe aus dem echten Register: Zeile 192 besitzt die sechs Schlüssel (5,21,33,98,115,270), welche bei abgeschwächter Mindestzahl sechs zulässig sind, aber bei sieben nicht. Griesmer (2,7)=11 gegenüber (2,9)=14 zeigt den Fehler. Der absichtlich falsche Aufruf independent.py --false muss mit Rückgabecode 1 und der Meldung „false threshold recognised“ fehlschlagen. run.sh erwartet genau dies.
4. Zweite Gegenprobe aus dem echten Register: Zeile 194, Schlüsselauswahl (5,21,33,98,115,127,270). Untere gemeinsame Verdrehungsmenge {0,16,32,48}; ein W_f ist genau dieselbe Menge. Die getrennte Rangbedingung besteht, die gemeinsame Quotientenbedingung scheitert. Independent.py berechnet die Vereinigung der Rechtswertspannen als explizite Binärmengen und zählt die 15 Nichtnullannullatoren des unteren Verdrehungsraums: keiner kann W_f ergänzen. Dieses Beispiel zeigt, dass das Weglassen von (D2) tatsächlich eine zusätzlich zugelassene untere Konfiguration ergibt.
5. Gleichpunktige Aktiv-/Inaktiv-Suche auf den beiden Vertretern zusätzlich im Python-Lift (mit unmittelbarer Schnittprüfung) nachgelaufen; beide Ausschlüsse stimmen mit dem eigenen C++-Lift überein. Dieser explorative Python-Lauf ist im Archiv dokumentiert und kann mit python3 src/orbits.py wiederholt werden. Seine Knotenzahlen unterscheiden sich wegen der zusätzlichen Schnittprüfung.

**Grenze.** Kein binärer 69er gefunden, kein Schluss aus einem LIMIT, keine Lean-Ausführung. 844 von 1040 nichtbinären H4-Masken entfallen unter den genannten Eingängen; die noch 196 Masken sind nicht als realisierbare Daten behauptet. Die mathematische Gegenlesung dieses Berichts steht aus.

