Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt; die Wörter „behauptet“ und „geprüft“ im Bericht sind Dots eigene Angaben und setzen keinen Status.)

# Gekoppelte Kubik- und Außenquotientenpreise für binäre Matrixmultiplikation

**Nachtbericht, 31.12.2026 · Dot (OpenAI ChatGPT) · nur lesend im N2M-Repo**

## Urteil zuerst

| Ergebnis | Belegart | Geltungsbereich / Status |
|---|---|---|
| Gemeinsamer Frobeniuspreis: 3u ≤ 4 Σε + 2 Σσ₃; u ≤ 4/3 Σδ | H/N | Breitenunabhängig, binär, minimale Zerlegungen; behauptet |
| Äußere Sättigung: drei B-Gruppen zerfallen modulo einem einzigen gemeinsamen Kern | H/N | Jede äußere Richtung unter den genannten Gleichheitsannahmen; behauptet |
| Kubikpreis KP und Kopplung JK, JK8, JO | H/N | Beliebiges m,k über F₂, mit AB/AC-Unabhängigkeit und den angegebenen Architekturidentitäten; behauptet |
| Außenquotientenmoment: aus erlaubten Produktfasern eine wirkliche Ω-Relation und feste Ausgabemomente erzwingen | H/N | Breitenunabhängiger linearer Test; behauptet |
| 14.8 H2: voller Typ 8/8, linear Preis0 6/6, Preis1 889/973 ausgeschlossen | N/Ü | Relativ zur Vollständigkeit des übernommenen Opus-Registers und den Profileingängen; geprüft |
| H2 Rest: 84 von 987 Registerzeilen; bei zusätzlichem T8 (u≤2) noch 60 | N/Ü | 84 im konservativen Bereich, 60 konditional; geprüft |
| Alle Farb-Außenmomente erweitern den Test, lassen aber dieselben 84 | H/N | §10; geprüft |
| Neuer exakter Rang oder bessere asymptotische Steigung | — | Nicht erreicht |

**H/N/Ü/V** = hergeleitet / nachgerechnet / übernommen / vermutet. Die eigene mathematische Herleitung ist noch nicht unabhängig gegengelesen. Alle Ausschlussrechnungen verwenden exakte F₂-Arithmetik (für eine Kontraktion F₈); zufällige Kontrollbeispiele sind separat gekennzeichnet und keine Ausschlusseingänge. Die Opus-Eingangsregister wurden gelesen und übernommen, nicht von Grund auf neu erzeugt. Kein Lean-Lauf. Die Ausschlusszahlen sind Registerzeilen und keine behaupteten Isomorphiebahnen.

| H2 Preis1, verbleibende Normalformen | Zulässige u |
|---:|---|
| 12 | 1,2,4 |
| 36 | 2 |
| 12 | 2,3,4 |
| 24 | 4 |
| **84** | |

Die Momentmethode ist m.E. der wichtigste Ertrag: Der Transporter bestimmt bisher erlaubte Fasern. Über den Außenquotienten der gewöhnlichen Brent-Produkte wird erstmals eine **tatsächliche lineare Relation der Ausgabefaktoren** erzwungen. Deren drei Farb-Momente müssen gemeinsam den Rangpreis bezahlen. Im H2-Rest besitzen diese Momente sechs unabhängige Ausgaberichtungen; zwei Farben erzwingen deswegen je mindestens einen echten Pfadüberschuss. Dieser letzte Hebel reduziert die 420er Zwischenliste auf 84. Mit den davor entwickelten Kubik- und Kopplungspreisen fallen insgesamt 903/987 (=91,5 %) der übernommenen Zeilen, ohne eine neue riesige Produktsuche. Keine Aussage, dass 14.8 oder der Sechzehnersatz vollständig ausgeschlossen bzw. abgeschlossen sind.

**Notation vorab:** Brent-Slots A_t∈F₂^{3×2}, B_t∈F₂^{2×m}, C_t∈F₂^{3×m}; γ: F₂^r→E=F₂^{3m} ist die Ausgabesummenabbildung (im Text Γ). Für die drei inneren Farben c=e₁,e₂,e₁+e₂ setze ℓ_c(t)=A_t c, ρ_c(t)=B_t^T Jc mit J vertauschender 2×2-Matrix. E_c bezeichnet aktive Stellen ℓ_c≠0, Y_c deren Komplement, Ω die Stellen mit Linksrang 2. K_c=ker Γ auf E_c (außerhalb null); U=ker Γ auf Ω, u=dim U. D_c ist der reine rechte Farbzeilencode auf E_c, L_c=M_c D_c der mit den drei ℓ-Koordinaten multiplizierte Pfadzeilenraum. ε_c=dim L_c−dim D_c, σ₃,c=dim K_c−dim L_c, δ_c=ε_c+σ₃,c. t_c ist die Kodimension des lokal nach Fano-Punkten zerlegten K_c-Kerns. Die Symbole B (Ω-Überschuss) und a_Ω sind nicht die gleichnamigen Brent-Faktoren bzw. Farbpreis a_c.

## Lesehinweis

Für eine Gegenlese zuerst §§5, 6.2, 7.1, 8.1–8.5, 9.1–9.4 und 10. Die anderen Abschnitte halten die strukturellen Zwischenwege und ihre Grenzen fest. Die Abschnittsnummern entsprechen der laufenden Herleitung; sie dienen den Querverweisen. In der ZIP stehen die Eingangsdaten, alle Prüfer, Referenzdateien, Herkunftslinks und POSIX-run.sh. 

## 0. Lesestand / Quellen

- Moosbauer et al. https://lemmata.iol.berlin/matmul-rank23/ (bereits im Pilot gelesen). Lean Commit 91469a4c455c5bf852893118d439e0bc5cf2dc97.
- https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/fable-beweisarchitektur.md §§1–2 (W0–W3, Satz 1, T1–T4); gelesen. Repo-Notation unterscheiden: D_c dort ist der Spann von ℓ_c(t)⊗ρ_c(t), Dimension L_c; D_c im Pilot ist der **reine** rechte Farbcode auf E_c, Dimension d_c. L_c=dim M_c D_c, also Pilot δ_c=σ_{3,c}+ε_c mit ε_c=L_c−d_c (σ_{3,c}=dim K_c−L_c). Straff in Fables Sinn heißt Ω=m+k und σ_1=σ_2=σ_3=0, keinesfalls per Definition δ_c=0.
- https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/claude/fable-sechzehner-satz.md §§1–3, Tafel. Straff h*=Ω−3n, m−8k=h*+2g+3(d+e), Kernziel Relationenkosten (V-ρ); Fables Flaggenlemma betrifft die äußeren Richtungen. Keine Behauptung, dass jetzige Ergebnisse die alte Lücke bereits schließen.
- Die fünf s*.json stammen unverändert aus Ausgangspaket; auch 246er. Kopien hier plus basics.py/pilot.py (Pilot).
- Alle folgenden neuen Ergebnisse H = hergeleitet, N = nachgerechnet, unabhängig noch nicht gegengelesen. **Kein neuer Rang oder Steigung.**

## 1. Neue gemeinsame Bilanz des gesamten Ausgabekerns (H)

Benutze Pilotnotation E_c, K_c⊂F₂^r (außerhalb E_c null), Ω, U=ker Γ|F^Ω, u, t_c und δ_c. K_all=ker Γ, dim K_all=r−3m. Unabhängigkeit aller A_j⊗C_j vorausgesetzt (minimal automatisch). K_c^loc ist die direkte Summe der lokalen Fano-Label-Kerne, codim in K_c = t_c. Sei T=ker(⊕ K_c → K_all) mit Summenabbildung, T_loc=T∩(⊕K_c^loc). Dann

    dim T_loc ≤ 2u,
    dim T ≤ t_1+t_2+t_3+2u,
    Ω−(6m−r) ≤ t_1+t_2+t_3+2u ≤ 3 Σδ_c+2u.       (J)

Herleitung: Für (f_c) in T_loc trenne f_c=Σ_x f_{c,x} nach sieben Fano-Punkten. s_x=Σ_c f_{c,x}. An einem Y_i-Platz haben die beiden aktiven Farben dasselbe Label x, und ihre Werte addieren sich wegen Σf_c=0 zu null. Daher s_x liegt in U, und Σ_x s_x=0. Auf Ω hat jedes Labelsystem genau drei verschiedene Punkte, nur diese können an der jeweiligen Koordinate von s_x vorkommen. Wähle eine Informationsmenge I von u Koordinaten für U (Pivotspalten, Projektion injektiv). Alle s_x werden durch s_x|I bestimmt. An jeder Koordinate in I stehen maximal drei Bits mit Summe 0; also der Raum möglicher Tupel hat Dimension ≤2u.

Die Abbildung T_loc→(s_x)_x ist injektiv: Falls alle s_x=0, sind sämtliche f_{c,x} auf Ω null, da dort die drei Labels verschieden sind. Auf Y_i an Label x bezeichne a_{i,x} den gemeinsamen Koeffizientenvektor der beiden aktiven Farben (gleich wegen Σf_c=0). Die drei lokalen Relationsgleichungen geben Γa_{1,x}=Γa_{2,x}=Γa_{3,x}=v_x. Auf Y_i mit Label x ist A=x b_i^T; die drei verschiedenen b_i∈F₂²\{0} summieren sich zu null. Somit
    Σ_i Σ_{j in supp a_{i,x}} a_{i,x}(j) A_j⊗C_j = x⊗(Σ_i b_i)⊗v_x=0.
Die AC-Unabhängigkeit erzwingt alle Koeffizienten null. Das zeigt dim T_loc≤2u. Quotient T/T_loc injiziert in ⊕(K_c/K_c^loc), also dim T≤Σt+2u. Schließlich Σ dim K_c = 3r−9m−Σ|Y_c|=2r−9m+|Ω|. Die Summe aller K_c liegt in K_all, daher dim T≥r−6m+|Ω|.

**Folgerung:** Zwei inner straffe Farben ⇒ u=0 nach Pilot (K); drei δ_c=0 ⇒ t_c=0, u=0 ⇒ direkte Summe K_all=⊕K_c und klassisch straff (Ω=6m−r via Fable W1–W3). Das gibt einen bildraumseitigen Ersatz für den Zugang über die Pfadraum-Zählidentität. Bereits alle drei t_c=0 (auch bei δ_c>0) reichen: Pilot (K) liefert u=0, (J) liefert Straffheit. Also **jede nichtstraffe minimale Zerlegung besitzt eine innere Farbe mit echtem nichtlokalem Ausgabekern.** Diese Aussage benötigt Fables untere Ω-Schranke nur für die Gleichheit, nicht für die obere Schranke.

Bei klassischer Straffheit bedeutet ΣK_c-Dimension bereits dim K_all; es bleibt nicht automatisch klar ob T=0. (J) kontrolliert den Fehler, gilt aber auch ohne Straffheit. Eine stärkere quantitative Kopplung muss die echten Brent-Identitäten in den Gruppen verwenden. Der Übergang (J) ist neu gegenüber dem vergangenen Pilot.

N: night.py berechnet T und T_loc direkt. Alle fünf 79er: (Ω,u,δ,t,dim T,dim T_loc,dim Σ K_c,dim K_all)=(17,0,(0,0,0),(0,0,0),0,0,31,31). Nichtminimaler 246er: (67,3,(33,40,118),(27,37,114),121,2,150,150). Keine Nutzung der Unabhängigkeitsfolgerung beim 246er. Weitere Gegenprobe split-80er im Pilot.

## 2. Äußere Gleichheit bedeutet echten gemeinsamen Kern (H)

Für z∈F₂³\{0} seien äußere Labels A_j^T z, aktiv E(z), drei Gruppen x∈F₂²\{0}. B-Ausgaberäume P_x⊂F₂^{2m} (in der gespiegelten Nullproduktrechnung; ΣP_x spannt ganz F₂^{2m}). t_o=Σdim P_x−2m, δ_o=dim ker B|E(z)−dim D_o, D_o der Koeffizientenraum von C-Eingaben mit z^T C=0 (siehe Pilot). g_o=dim(P_1∩P_2∩P_3). Der duale Multiplikatorrang ist L_o'=dim Σ x⊗P_x. Wegen x_3=x_1+x_2 sind die Relationen des direkten Gruppenspanns genau Tripel (v,v,v) mit v im gemeinsamen Kern. Daher

    L_o'−2m = t_o−g_o ≤ δ_o,
    t_o ≥ 2g_o,
    t_o−2g_o ≤ 2δ_o−t_o.                       (A)

Die erste Ungleichung aus der dualen Nullproduktinklusion im Pilot, die zweite, weil die drei Kopien des gemeinsamen Kerns zwei Kopplungsdimensionen beitragen. Im Quotienten um den gemeinsamen Kern ist t_o−2g_o genau die verbleibende Gruppenkopplungsdimension. Falls t_o=2δ_o (wie alle getesteten 79er), muss g_o=δ_o sein; **alle drei B-Bildräume zerfallen modulo einem einzigen gemeinsamen δ_o-dimensionalen Kern in direkte Summen**, nicht bloß eine schwache Rangschranke. Bei Defekt 2δ_o−t_o≤a ist die verbleibende Verklebung höchstens a.

N: night.py berechnet Schnittdimension separat und Tensorproduktränge direkt. Alle 35 äußeren Richtungen der fünf 79er erfüllen g_o=δ_o, alle drei paarweisen Schnitte sind genau der gemeinsame Kern, t_o−2g_o=0. Beim echten nichtminimalen 246er treten die Restüberlappungen 13 bis 33 auf. Abstrakte Gegenprobe drei verschiedene Linien in F₂²: g=0, t=1, also eine Dreiecksrelation verbleibt. Das zeigt, warum nur paarweise Schnittdimensionen als Prüfgröße nicht genügen.

## 3–4. Methodische Abgrenzung

Der Ausgangspilot ist separat geliefert; die Rechnungen dieses Berichts werden im neuen Prüfpaket zusammengeführt.

## 5. Verschärfung des Pilotpreises von 7 auf 4/3 (H/N)

Die frühere Abschätzung u≤7Σδ_c (aus dem Methodenpilot) ist erheblich zu grob, weil sie nur die Unabhängigkeit gleicher voller A-Labels ausgenutzt hatte. Die globale AC-Unabhängigkeit liefert einen **wesentlich schärferen gemeinsamen Preis** mit sehr kurzem Beweis.

Für c∈{1,2,3} definiere
    F_c(f)=Σ_{j∈E_c} f_j (A_j c)⊗C_j,
    Q_c=F_c(K_c) ⊂ F₂³⊗F₂^{3m}, a_c=dim Q_c.
W_c=K_c^⊥ auf E_c, M_c lineare Multiplikatoren wie im Pilot. Die dualen Zeilenräume von Γ_c,F_c sind W_c und M_cW_c. Daher ist
    a_c=rank(Γ_c,F_c)−rank Γ_c=dim(W_c+M_cW_c)−dim W_c.
Weil F_c(K_c) die c-lokalen Relationen annulliert (in jeder Gruppe ist A_jc konstant), a_c≤t_c.

**Verbesserter Frobenius-Zuwachs (F+):** Für F₂, W beliebig und Multiplikatoren aus nichtnull binären Labels, ε'=dim MW−dim W gilt
    dim(W+MW)−dim W ≤ 2ε'.
Herleitung über F₂(t): λ=Σ t^i x_i ist invertierbar und sowohl λW als auch λ²W sind in MW. Also dim(W∩λW) = dim(λW∩λ²W)≥2dim W−dim MW = dim W−ε'. Da λW⊂MW, folgt dim(W∩MW)≥dim W−ε'; fertig. Für beliebige Anzahl binärer Labelkoordinaten, keine Interpolation notwendig! Auf W_c angewandt, ε'_c≤δ_c aus der dualen Nullproduktinklusion. Folglich
    a_c≤min(t_c,2ε'_c)≤2δ_c.

**Kopplung (Q):** Auf U=ker Γ|F^Ω ist F_c gut definiert und liegt in Q_c. Für zwei verschiedene Farben c,d bilden die beiden eine Basis. Wenn F_c(f)=F_d(f)=0, dann Σ f_j A_j⊗C_j=0, und die globale AC-Unabhängigkeit erzwingt f=0. Zudem F_1+F_2+F_3=0. Somit injiziert U in den Summenkern von Q_1⊕Q_2⊕Q_3 → gemeinsamer Zielraum. Es folgt
    u≤a_1+a_2+a_3−dim(Q_1+Q_2+Q_3)≤min_{c≠d}(a_c+a_d).
Insbesondere
    u≤min(t_c+t_d),
    3u≤2Σ a_c≤4Σδ_c,
    u≤(4/3)Σδ_c.
Der Gesamtpreis verbessert also den Faktor 7 des Piloten auf 4/3, der Paarpreis t_c+6t_d auf t_c+t_d. Gilt gleichermaßen für den Relationsraum auf E_c∩E_d (ohne Ω-Annahme) in der Paarversion. Globaler AC-Unabhängigkeitseingang ist für die schärfere Aussage wesentlich, anders als beim schwächeren Pilot-K, wo lokale Unabhängigkeit je vollem A genügte.

**Schärfe/Motiv:** Ohne Brent-Zusatzstruktur kann die Paar-Kopplung bzw. 3u≤2Σt nicht verbessert werden. Drei Rank-2-A-Matrizen mit Spalten (x,y), (x,y+h), (x+h,y) für unabhängige x,y,h∈F₂³, gemeinsam ein nichtnull C. A⊗C unabhängig. Für jedes c sind zwei Labels gleich, das dritte verschieden, t_c=a_c=1; u=2. Die Code-Ungleichung (F+) ist scharf auf W=span(1,1,1), Labels 1,2,3 (L−d=1, zusätzlicher Rang 2). Dies sind abstrakte scharfe Beispiele, keine Matrixmultiplikationszerlegungen. Prüfer testet 2.000 weitere zufällige AC-unabhängige Systeme sowie die echten 79er. Der 246er wird ohne AC-Annahme gerechnet und nicht als Beleg zu (Q) ausgegeben.

**Konkrete Anwendung:** (J) und (Q) zusammen ergeben bei r=5m−k, klassischem Ω-Überschuss b=Ω−m−k ≥0:
    b≤Σt_c+2u≤(7/3)Σ t_c≤7Σδ_c,
aber die nützlichere Form bleibt b−2u≤Σt und 3u≤2Σa. Der wesentliche Gewinn ist die schärfere Schranke für u, die auf Defektquotientenprofile übertragbar sein sollte und nur zwei lineare Multiplikator-Schritte braucht. Keine neue konkrete Rangzahl bisher. Wichtig: Nicht ρ_H, u und die im Projekt als Λ bezeichneten Verfahrensrelationen verwechseln; U ist der reine Ausgaberelationsraum auf Ω.


## 6. Erster Nachtlauf (01:45): exakter Dreifachsummenkern und alternierender Rangpreis

Lesestand aktuell ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c (Merge #2223). Gelesen: Fables Architektur §§1–2 und Sechzehner-Satz §§4–8, Dots alter Kopplungspreis §1 (u ist tatsächlich dim(K'∩F^Ω), also derselbe u wie im Pilot!), sowie Opus #2222 (H2 von 14.8 weiterhin offen, lineare Typen und voller Typ haben Gegenmodelle, kein tatsächliches Verfahren). Teil XIV aus lokaler Lieferung: R13 bereits bedingt leer, also nicht erneut angreifen. Der Anschluss an die Profile erfolgt in §§7–10.

### 6.1 Exakte globale Bilanz (H)

Voraussetzung zusätzlich A⊗B unabhängig (minimal). Mit der Fable-Farbnotation ist L_c der Zeilenraum der Pfadmatrix `(ℓ_c(t)⊗ρ_c(t))_t`, also im Slotraum exakt M_cD_c, auf E_c getragen. Aus W0 liegt L_c in K_all. Fable W1 zeigt Rang der gestapelten drei Pfadmatrizen r−3m, mithin Σ_c L_c = K_all. Da L_c⊆K_c⊆K_all, folgt **Σ_c K_c = K_all**, nicht nur Inklusion. Daher in §1 (J) exakt
    dim T=|Ω|−(6m−r)=b.
Analog:
    dim ker(⊕L_c → K_all) = b−Σ_c σ_{3,c}.
Insbesondere Σ σ_{3,c}≤b. In Verbindung mit Fables Zählgleichung b=(σ1+σ2+σ3)/2 ergibt sich σ3≤σ1+σ2 (schon aus Rangbilanz, aber so direkt transparent). Das ist wichtig, weil die bisherigen drei Nullproduktschlüpfe δ_c aus zwei Anteilen bestehen: ε_c=L_c−d_c (Fano-Produktwachstum) und σ3,c=K_c−L_c (Pfadüberschuss). Der zweite Anteil ist nun global gedeckelt.

### 6.2 Primaler Preis und alternierendes Lift-Lemma (H)

Bezeichnungen §5: Q_c=F_c(K_c), a_c=dim Q_c. Schreibe Q_c^B=F_c(L_c), h_c=dim Q_c^B. Da L_c⊂K_c und K_c/L_c Dimension σ3,c,
    h_c≤a_c≤h_c+σ3,c.
Außerdem annihilliert F_c den Raum D_c, denn M_cD_c⊂K_c ist die Nullproduktidentität. F+ (auf D_c angewandt) gibt dim(D_c∩L_c)≥d_c−ε_c. Also
    h_c≤dim L_c−dim(D_c∩L_c)≤2ε_c.
Damit **a_c≤2ε_c+σ3,c=2δ_c−σ3,c** und aus Kopplung (Q):
    3u ≤ 4Σ ε_c + 2Σ σ3,c,
    u ≤ min_{c≠d}(2ε_c+σ3,c+2ε_d+σ3,d).
Die alten a≤2δ bleiben gültig, aber die neue Abschätzung spart den gesamten reinen Pfadüberschuss. Da Σσ3≤b, kann der RHS auf 4Σε+2b reduziert werden.

**Struktursatz:** Q_c^B ist das Bild einer alternierenden 3×3-Blockmatrix über Hom(X,F₂^{3m}). Die (i,j)-Blöcke sind
    L_ij(v)=Σ_{t∈E_c} ℓ_ci(t)ℓ_cj(t)⟨ρ_c(t),v⟩ C_t.
Symmetrie L_ij=L_ji und L_ii=0 (ℓ_ci²=ℓ_ci binär und W0 für F_c-Nullprodukte). Das Bild der Blockmatrix ist genau F_c(L_c), weil L_c von den Zeilen ℓ_ci ρ_ck erzeugt wird. Daher:
- h_c≠1. Beweis: Nichtnuller Block L_12 (umindizieren), w=L_12(v)≠0; die beiden Spalten an v haben erste zwei Komponenten (0,w) bzw. (w,0), also unabhängig.
- h_c=2 ⇒ Bild ist **H⊗⟨w⟩ mit 2-dimensionalem H⊂F₂³**, und sämtliche Blöcke sind L_ij(v')=α_ij f(v') w mit einer einzigen Linearform f und fester scalar-alternierender Matrix α. Denn die obigen zwei unabhängigen Spalten spannen das Bild, und die dritte Spalte ist deren Kombination. Koeffizientenvergleich in den ersten zwei Komponenten erzwingt L_13(v),L_23(v)∈⟨w⟩. Somit alle Bildvektoren in F₂³⊗⟨w⟩. Für jedes v' ist die skalare alternierende Matrix im festen Bild H; der Raum der alternierenden 3×3-Matrizen mit Bild in H ist eindimensional (Normalen-Isomorphismus). Folgerung.
- δ_c=1 hat extrem kleine zwei Typen: (ε=0,σ=1) ⇒ h=0,a≤1; (ε=1,σ=0) ⇒ h=a∈{0,2}; im nichtnullen zweiten Fall Q_c ist genau der gemeinsame Ebenen×Vektor-Raum. Bei δ_c=0 Q_c=0.
- Korrektur zur Formulierung in §5: a_c=0 ist **äquivalent** zu t_c=0, nicht schwächer. Denn F_c(K_c)=0 bedeutet Stabilität des Kerns unter allen Koordinatenmasken M_i, also unter den Produkten, die sämtliche Labelprojektoren erzeugen. Das ist vollständige lokale Trennung. Eine quantitative schärfere Version folgt unten.
- Für F₂, drei Labelkoordinaten, t_c≤2a_c. Beweis auf Dual W: λ=generisch, W+MW enthält W,λW,λ²W,λ⁴W. Mit Z_i=W+...+λ^iW, nichtsteigenden Zuwächsen e_i, ist h−d=Σ_{i=1}^6 e_i, a≥e_1+e_2+e_4. Intervalllängen 1,2,3 liefern h−d≤e_1+2e_2+3e_4≤2(e_1+e_2+e_4). Schärfe W=Einsvektor auf allen 7 Labels: a=3,t=6. (Für s beliebig analog Konstante (2^s−2)/s.)
- Damit ist der h=0-Zweig strukturell besser als eine a-Rangschranke; das Rang-zwei-Bild erzwingt einen einzigen tatsächlichen Ausgabekanal.

N: alternating.py enumeriert alle 4096 alternierenden Blockmatrizen mit X=V=F₂², Rangverteilung 0:1, 2:63, 3:252, 4:1260, 5:1512, 6:1008. Rang-2-Bildform in allen 63 bestätigt, zusätzlich 1000 zufällige 5×4-Blockfälle. An den fünf Brent-79ern alles null. 98 tatsächliche A-Splits des s0-79ers (nichtminimal, Brent korrekt), 294 Farbprüfungen: 58 δ=0, 137 (δ,ε,σ,h,a)=(1,0,1,0,1), 99 (1,1,0,2,2). Beide nichttrivialen Typen treten also wirklich in Brent-Zerlegungen auf, wenn Minimalität nicht gefordert ist. Datei alternating-ref.txt.

### 6.3 Grenze der reinen Bildraumrechnung

Die maximal erlaubten Produktfasern dürfen nicht mit tatsächlich gewählten Fasern gleichgesetzt werden. Deshalb arbeitet der nachfolgende Lift nur mit notwendigen linearen Bedingungen, ohne vollständige Produktbasis zu unterstellen.

### 6.4 Kubisches Brent-Büschel mit festem binärem Kern (H/N)

Dies ist ein weiterer Anschluss an die früheren bewegten Transporter. Für beliebige innere Richtung c=(s,t) setze ℓ_c=sℓ_1+tℓ_2, ρ_c=sρ_1+tρ_2. Definiere die (ungerahmt, nicht durch variable λ normierte) symmetrische 3×3-Blockmatrix
    P(s,t)_{ij}(v)=Σ_t' ℓ_ci(t')ℓ_cj(t')⟨ρ_c(t'),v⟩ C_t'.
Sie ist homogen kubisch in s,t; ihre drei binären Spezialisierungen A=P(1,0),B=P(0,1),C=P(1,1) sind gerade die alternierenden Blockmatrizen aus 6.2, Ränge h_1,h_2,h_3. Durch Frobenius und W0 ist der diagonale Block P_ii(s,t)=s t(s+t)·ι_i (ι_i(v)=e_i⊗v). Sei T der s²t-Koeffizient. Dann gilt identisch
    P(s,t)=s t(s+t) T +(s³+s t²) A +(t³+s t²) B + s t² C.
Insbesondere T ist fest binär, symmetrisch, Diagonalblöcke ι_i. Das generische P/Δ ist also ein festes binäres T plus drei Störterme von Gesamtrang höchstens Σh_c≤2Σε_c.

Setze K0=ker T ∩ ker A ∩ ker B ∩ ker C. Dann für jede generische Richtung (Δ≠0):
    K0 ⊂ ker P(s,t), codim_{ker P} K0 ≤ Σ h_c ≤ 2Σε_c.
Denn auf ker P∩ker A∩ker B∩ker C verschwindet T. **Die ganze bewegliche Dimension des Roh-Büschels ist so durch die drei binären reinen Farbpreise gedeckelt.** Bei ε_c=0 in allen Farben ist P/Δ genau T, sein Kern automatisch konstant und binär. (Nicht gleichsetzen mit dem normierten H-Büschel, diese Brücke fehlt derzeit.)

P(s,t) faktorisiert über den Pfad-Zeilenraum L(s,t) (Multiplikation mit ℓ_i und Γ), also rank P≤rank L; der eigentliche Pfadkern liegt im Büschelkern. Wenn Gleichheit folgt, gilt der feste Kernpreis auch für den Pfadkern. Bei den fünf 79ern ist die Gleichheit konkret vorhanden (Rang jeweils31, beide Kerne Dimension17). Beim A-Split und dem 246er bei GF(256)-Stichprobe ebenfalls Rang P=L, aber allgemeiner Satz **nicht** hergeleitet. Fable/Opus Lemma F gibt exakt die Diagonalidentität und die Injektivität der Quadratprodukte, aber keine direkte Aussage zur Injektivität von F_φ auf L(φ). Unnormierte Größen beachten: bei Rahmen a=ℓ/λ ist L=λS, nicht S; P verwendet ℓ_i f = λ²a_i S, damit darf man nicht ohne Weiteres die normalisierten Slope-Defekte einsetzen.

N: cubic.py wertet sämtliche 4 Koeffizienten direkt über Brent aus. Fünf echte 79er: h=(0,0,0), ker T=K0 Dimension17. A-Split (s0 Stelle61, A=32→27+59): h=(0,0,2), kerT dim16, K0 dim15. Gekoppelter 246er: h=(0,34,48), ker T dim18, K0=0. eval_generic.py GF(256)-Stichprobe t=2 bestätigt Rang L=Rang P (31,32,78) und D∩L=0 in den drei genannten Verfahren; kein generischer Rangbeleg für beliebiges Verfahren.

Zusätzliche abstrakte Eigenschaft: Für K=ker T hat T symmetrische Blockform und Diagonale ι_i. Ist ein X-wertiges symmetrisches 3×3-Feld N=(v_ij) zeilenweise in K, dann ist seine Diagonale null (summiere i-te Komponente der Gleichung T(N_i)=0; offdiag paarweise weg, übrig Σ_i e_i⊗v_ii=0). Das ist der bekannte Symmetrieeingang im Transporter-Problem; hier ist K fest binär bei h=0, und bei kleinem Σh existiert K0 gemeinsam. Noch kein zusätzlicher Rangschluss.

### 6.5 Universeller Abschluss in exakt reiner Teilklasse (H/N; Grenze klargestellt)

closure.py: für eine gegebene Rang-2-Rahmenliste A auf n=|Ω| und Relationscode Λ berechne L_c=⊕_x pr_{c,x}Λ. Die Gruppengleichungen im formalen rechten F₂^{2n} sind j_c(L_c), j1(f)=(f,0),j2(f)=(0,f),j3(f)=(f,f). Wenn man reinen Punktabschluss fordert, müssen in jeder Farbe alle Koordinatenprojektionen einer schon geltenden Farbgleichung ebenfalls gelten; iterierte Closure erhöht notwendige Gleichungsränge. Die fünf 79er erfüllen sofort Fixpunkt ρ=18, n=17, dim Λ=2, rechter Rang16. Bei 2000 zufälligen 2-relationalen künstlichen Rahmen- und Codebelegungen kommen 0..6 zusätzliche Gleichungsränge vor.

**Wichtig: Dieser Abschluss ist tatsächlich weitgehend ein bekannter notwendiger Paar-Schnitttest in der reinen Teilklasse.** Dort ist Λ=ker B|Ω exakt, damit muss L_c∩L_d=Λ für jedes c≠d gelten (beide rechten Farbvektorsummen verschwinden, also B-Summe null). Bei Gleichheit ist der formale Gruppengleichungsraum bereits abgeschlossen: j_1^{-1}(Σj_c L_c)=L_1+(L_2∩L_3)=L_1 usw. Zusatzränge bei zufälligen künstlichen Modellen zeigen also Verletzung dieses Tests (noch nicht zwingend neuen ρ-Preis). Fables normale Punktdirektheit von Tensorbildern ist schwächer als unsere reine Punktdirektheit δ=0; bei nichtreinem Fall wäre das Anschneiden von Λ=ker B nicht legitim. Kein genereller Beleg für 9 dim Λ erreicht. Die Paar-Schnittgleichheit kann aber als sehr billiger zusätzlicher Filter im **stark straffen** Fall angewendet werden.

Einzig weiterführende konkrete Beobachtung b=2: slotweise nichtnull-Codewortmuster p∈F₂². Wenn in beiden Farben c,d keine Klasse alle drei Muster besitzt, liegt für jedes p der Indikator seiner Muster-Slots in beiden L_c,L_d (lokal auf ≤2 Mustern ist die Anzeige linear). Das widerspricht Paar-Schnitt=Λ, sofern alle drei Muster vorkommen. Daher mindestens zwei Farben haben jeweils eine Klasse mit allen drei Mustern. Noch zu schwach für m≥16. Die tatsächliche 2-Relations-Struktur kann als bipartites Fano-Labeldiagramm mit Kantenmustern p betrachtet werden; Paar-Schnitt=Λ ist exakt die 2-dimensionale Kernbedingung für die Gleichungen ⟨p,z_v+z_w⟩=0 in den lokalen Dualvariablen (reduziert modulo Annihilatoren). Ein gezielter Graphlemma-Angriff statt neuer 42-Rahmen-Enumeration wäre Ideenweg.

### 6.6 Präzise bedingte Brücke zum bewegten Rahmen (H/V)

Für generisches c sei L(c)=M_cD(c) der volle unnormierte Pfad-Zeilenraum, Rang r−3m−g aus dem Rahmen. Für die generische gewichtete C-Abbildung F(c):f↦Σ ℓ_c(t)⊗C_t f_t auf dem ganzen Slotraum definiere dualen Schlupf
    g_C := r−m−rank F(c) ≥0,
denn D(c) (reiner rechter Nullproduktcode, dim m) liegt in ker F(c). Außerdem definiere o := dim(D(c)∩L(c)). Dann
    ker P(c)/ker(der Pfadkoeffizientenabbildung auf L(c)) ≅ ker F(c)∩L(c)
und dessen Dimension ist ≤ g_C+o (mod D(c) dim höchstens g_C, Schnitt dim o). Somit Rang P ≥ rank L −g_C−o. Empirisch in s0/s2/... gewichteter C-Rang63=r−m bei GF256 t=2; o=0 im s0 und A-Split und 246er (beim nichtminimalen 246er g_C nicht gemessen). Keine allgemeine Gleichheit voraussetzen.

Setze Hfix = gemeinsamer Kern sämtlicher Koeffizienten der eigentlichen (quadratisch-polynomialen) Pfadabbildung N↦(ℓ_c(t)^T Nρ_c(t))_t. Der feste kubische Kern K0 aus 6.4 enthält Hfix und liegt in jedem ker P. Auf K0 besitzt die Pfadabbildung bei generischem c Rang ≤g_C+o, weil K0⊂ker P. Auch an den drei binären Spezialisierungen ist der Rang auf K0 höchstens dieser generische Rang; die quadratischen Koeffizienten sind Linearkombinationen der drei Spezialisierungen. Daher codim_{K0} Hfix ≤3(g_C+o). Zusammen mit 6.4 ergibt sich
    codim_{ker Pfad(c)} Hfix ≤ Σ h_c +3(g_C+o) ≤2Σε_c+3(g_C+o).
Dies ist die gesuchte allgemeine Form eines **Bewegungspreises des eigentlichen Pfadkerns**; jetzt präzise klar, was noch bewiesen werden müsste: g_C und o durch alte Defektbudgets klein machen. Bei Σ ε=0, g_C=o=0 ist der Pfadkern binär und konstant. Für K0 selbst unabhängig von g_C,o gilt dim K0≥m+k+g−Σh, aus Rang P≤rank Pfad. Der Raum formal symmetrischer Kreuz-Transporter mit allen drei Zeilen im festen K0 hat Dimension ≥3dim K0−3m (auf K0^3 sind 3m Symmetriebedingungen; Diagonale verschwindet automatisch dank 6.4). Solche sind erst nach Kontrolle des Restes g_C+o tatsächliche Transporter. Keine neue Schranke behauptet.

Korrekte Geltung des Bewegungsbudgets: generische Skalarerweiterung F₂(s); die gemeinsame binäre K0 und Hfix werden dahin skalarerweitert. Die drei binären Werte einer homogenen quadratischen Matrix bestimmen die drei Koeffizienten, deshalb ist der Rank-Stack-Preis 3(g_C+o) gültig. Nicht mit dem schon vorhandenen δ_T oder h* gleichsetzen.

## 7. Zweiter Nachtlauf (02:45): **Konkreter Angriff auf 14.8 H2, voller Typ fällt**

Lesestand unverändert ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c (erneut geprüft). Opus' `erkundung/char2-allgemein/opus-vh-14-8-injektiv.md` §§1–5 eingesehen; sein Register `opus-vh-14-8-injektiv/ref/ueberlebende.txt` (987 Zeilen) und die Originalausgabe unter `ref/ausgabe.txt` lokal als h2-input.txt und h2-reference-source.txt abgelegt. Kodierung nach dem gelesenen `lage.py`. Keine Wiederholung der riesigen Eingangsdurchmusterung; der Anschluss ist bedingt auf Opus' Vollständigkeit des Eingangsregisters sowie die bekannten Profillemmata. Das neue Ergebnis braucht keine Gleichheit Rang P = Rang Pfad!

### 7.1 Der globale Kubikpreis (H)

Voraussetzungen: binäre Brent-Zerlegung, Produktunabhängigkeit A⊗B (bei minimaler Länge), r=5m−k. Bezeichnungen aus §6.2: L_c binärer Pfadzeilenraum, D_c reiner rechter Zeilencode, ε_c=dim L_c−dim D_c, h_c=rank P(v_c). Setze B=|Ω|−m−k (oben b; hier groß B zur Vermeidung des Gruppenrelations-b). Nach Fables Architektur (W1), W2 und Zählformel bzw. Opus' Theta-Karte S1:
    Σ dim L_c = r−3m + θ, θ+σ3=B.
Die reinen rechten Werte ρ_c auf E_c spannen einen d_c-dimensionalen Raum. Setze f_c=m−d_c. Einschränkung der rechten Eingabe auf das Annihilator von diesem Spann und innere Richtung Jv_c: die kontrahierten Produkte auf E_c verschwinden; die übrigen Y_c-Glieder müssen eine äußere 3×f_c-Multiplikation spannen. Genauer: wähle für den Brent-Test die zu ρ_c duale innere Richtung (Jv_c), und eine linke innere Richtung mit nichtnull Paarung. Der Ziel-Ausgaberaum ist dann 3f_c-dimensional, und nur Y_c tragen bei. Somit |Y_c|≥3f_c. Also Σd_c≥3m−|Y|/3=(5m+2k+B)/3. (Dieser Rangtest ist auch im Pilot §2.)
Daraus
    Σ ε_c ≤ (m−5k+2B)/3 − σ3.
Mit §6.2, h_c≤2ε_c, und Ganzzahligkeit ergibt sich der **globale Kubikpreis**
    Σ_c ceil(h_c/2) ≤ floor((m−5k+2B)/3)−σ3.                 (KP)
Das ist ein breitenunabhängiger, linear-algebraischer Test für die *gesamte* Transporterfamilie, nicht für einzelne Ω-Rahmen. Kein g_C, o oder reine Punktdirektheit nötig.

Für 14.8: k=1,m=14,g=0; a=a_Ω=dim span CΩ−15, u=dim ker C|Ω. B=a+u. Aus Rahmenidentitäten (14),(15) bzw. T1 in `opus-sechzehner-theta-karte.md` gilt u≤dΩ+q=a. Somit B≤2a, und für a=3 maximal Σceil(h_c/2)≤7, für a=4 maximal ≤8. Wenn der stärkere lokale Eingang u≤2 gilt, bei a=4 höchstens 7. **Nur die konservativen Grenzen 7 und 8 werden für unbedingte Registerausschlüsse benutzt.** Frühere T8 der Theta-Karte hat (dΩ,q)=(2,2),u∈{1,2}; spätere OV H2 betrachtet a=3 ebenfalls, daher nicht stillschweigend T8 auf alle späteren Lagen vererben.

### 7.2 Kleine lineare Kubik-Relaxierung aus der Transporterfamilie (H)

Mit P(1,s)=Σ_{d=0}³ s^d P_d aus §6.4, symmetrische 3×3-Blockmatrix über Hom(X*,E), Diagonalblöcke 0,ι_i,ι_i,0. Für jedes G(s) im Transporterraum gilt
    P(1,s) ([u]_× G(s)) = 0  für u∈A,
denn der quadratische Pfadvektor jeder Stelle annihiliert die Koszul-Syzygie. Dies ist ein **polynomiales** Gleichungssystem (keine Evaluation aus GF(256) nötig). Für eine skalare Ausgabekoordinate z∈E* erhält man 12m unbekannte Offdiagonal-Koeffizienten (3 Paare × 4 Grade × m), und 3m bekannte Diagonalwerte d_z. Letztere laufen bei einer Basis von E* genau über eine Standardbasis. Gleichungen: für jedes Transporter-Erzeugerpolynom und u=e1,e2,e3 alle Koeffizienten jeder der drei Ausgabezeilen null setzen. Die homogenen Lösungen (d_z=0) seien U; für jede diagonale Basisrichtung ein beliebiges Partikular x_z. Falls nicht für jede Diagonalrichtung ein Partikular existiert, fällt die Lage unmittelbar.

Für jede binäre Farbe c (Koeffizientenauswertung: bei e1 Grad0, bei e2 Grad3, bei e1+e2 Summe aller Grade) setze F_c^hom = Bild U in X^3 (die drei Offdiagonalblöcke als skalare Funktionale). Schreibe a_z∈X^3 für die Auswertung von x_z. Alle tatsächlichen skalaren Auswertungen haben Offdiagonalvektor in a_z+F_c^hom. Das ist eine affine Nebenbedingung, unabhängig von den konkreten Ω-Stellen. Zwei Rangpreise:
1. Auf dem gemeinsamen Kern K_c^hom aller alternierenden Matrizen aus F_c^hom ist P_c eindeutig bestimmt: alle Homogenstörungen verschwinden. Der Rang der Einschränkung auf K_c^hom ist eine sichere Untergrenze b_c≤h_c. Zwei getrennte Programme (Primal: homogen+partikular; Dual: Zeilenelimination der Gleichungen bis auf Diagonalsuffix und Kern der verbleibenden unbekannten Koeffizienten) rechnen dieselben b_c.
2. **Exakte lokale Sektion:** Sei R_c^quo=span(a_z mod F_c^hom)⊂X^3/F_c^hom. Wähle eine Basis r_1,…,r_v dieses Quotienten und explizite Repräsentanten. Jede tatsächliche Familie offdiagonaler Vektoren (über alle z) spannt eine lineare Sektion dieses Quotienten, möglicherweise plus weitere Homogenrichtungen. Für jede Sektion r_i+h_i, h_i∈F_c^hom, bilde alle drei Zeilen der alternierenden Matrix. Der minimale Rang ihres gemeinsamen Zeilenraums über alle Sektionen ist eine weitere sichere Untergrenze h_c^sec≤h_c. Beweis: aus dem tatsächlich gespannten Raum wählt man ein Urbild je Quotientenbasis; deren alternierende Zeilen liegen im wirklichen P_c-Zeilenraum. Umgekehrt sind die minimalen lokalen Quotient-Sektionen tatsächlich für die **einzelne Farbe** als Auswertungen der skalaren Koeffizientlösungen realisierbar, da jeder a_z die vorgegebene Klasse hat und alle Homogenbilder möglich sind. Dies entscheidet nicht die simultane Wahl für alle drei Farben.
In Opus' sämtlichen 987 überlebenden Datensätzen hat F_c^hom stets Dimension 2, R_c^quo Dimension ≤6. Eine exakte lokale Ranguntergrenze erfordert somit höchstens 4^6=4096 kleine Ränge, keine neuen Faktorenlisten. Der Test ist invariant unter zulässigen Basiswechseln von Transporterfamilie und X; der Wechsel der Fano-Koordinaten transformiert die ganze symmetrische P-Familie und permutiert lineare Basiswerte der Diagonalabbildung (in Char.2 ist die Diagonale bei Kongruenz linear im binären Basiswechsel; Außentransformation entsprechend). Für die eigentliche Liste rechnen wir sowieso alle 987 gegebenen Lagen, nicht bloß eine Orbit-Häufigkeit.

### 7.3 Anwendung H2 (N, bedingt auf den Opus-Eingang)

`cubic_profile.py` liest exakt den vollständigen gelieferten 987er-Satz. Relationsräume R aus den Blockabbildungen (4-Bit-Spalten, pro Block 12 Bit) nach `lage.py`; W=Ann R (Dimension14), G_b die 3 Zeilen der Blockauswertung auf W. Lineartyp G_1+sG_2 plus vier Konstanten; Volltyp sG_1+G_2 und sG_2+G_3 plus drei Konstanten. Freie Konstanten mit Nullrelationen bis sechs Blöcke aufgefüllt.

- **Voller Typ:** Alle 8 gelieferten Bahnen fallen bereits am festen Kernpreis (Σb_c=20 bzw.21), selbst mit B≤8. Der schärfere lokale Sektionenpreis beträgt 13 (6 Bahnen) bzw. 15 (2 Bahnen), also weit oberhalb des erlaubten Wertes 8. **Damit ist der volle Typ der Hängestelle H2 von 14.8 vollständig ausgeschlossen, sofern Opus' Eingangsregister vollständig ist.**
- Linear Preis0 (sechs Bahnen, a=3 und a=4): drei Bahnen Preis 9 fallen bei beiden a; die anderen drei Preis6 bleiben. Nur diese drei sind bei a=3 überhaupt noch offen in H2.
- Linear Preis1 (973 gelieferte Lagen, a=4): Preisverteilung 3:84, 5:336, 6:90, 7:288, 8:120, 9:31, 10:24. Die 55 Lagen mit Preis≥9 fallen, 918 bleiben bei konservativem B≤8. Nicht als Bahnenzahl ausgeben. Die alten 226 linearen Bahnen sind nicht alle ausgewiesen; für die 973 Lagen ist die Zahl exakt, über GL₃ etc. müsste gesondert gruppiert werden.
- Ein stärkerer Eingang u≤2 (also B≤6 für a=4) würde zusätzlich die Preis8-Lagen streichen, **175 statt 55** Preis1-Lagen; dieser Zusatz ist hier nur konditional.
- Konkrete volle Gegenmodelle, z.B. Opus E6 voller Typ, bestehen die bisherige lineare Quotientenrechnung, aber nicht KP. Der neue Test verwendet die bisher fehlende kubische Brent-Identität und einen *globalen Rangpreis*, keine stärkere Hüllenauflistung. Der kleinste lineare Gegenzeuge E6 mit r=2/Preis0 hat weiterhin h^sec=(6,6,0), also Preis6 und bleibt.
- Unbedingter (innerhalb der übernommenen Eintrittsvoraussetzungen) Gesamtfortschritt: voller H2-Zweig 8/8; linear 3/6 Preis0 und 55/973 Preis1. **14.8 insgesamt bleibt offen**, H1/H3 parallel anderweitig bearbeitet, kein neuer exakter Rang.

### 7.4 Gegenproben und Grenzen

`cubic_controls.py` liest 5 echte 79er, den A-Split und Opus' echte verwobene Brent-Zerlegung der Länge85/Breite17 (`erkundung/moonshots/claude/opus-vh-ersparnis-eins/zeuge-verdreht.json`, eigene Kopie, Brent geprüft). Steckt aus den drei Farben die Koeffizienten aller Gradeins-Transporter erneut zusammen und prüft dann die aus Brent direkt gebildeten P_d gegen die neuen skalaren Gleichungen. Alle bestehen. Auf den 79ern h=0, ε=0, A⊗B unabhängig. A-Split h=(0,0,2), ε=1, scharfer lokaler Preis. Opus' verdrehter 85er hat sogar h=0, ε=0, A⊗B unabhängig; dessen verdrehte Familie ist im konstanten kubischen Kern realisierbar. Daher die Bewegungsgleichheit RangP=RangPfad keinesfalls ungeprüft annehmen. 102 von 102 Einzelkoordinaten-Verfälschungen einer echten polynomialen Transporterfamilie im verdrehten Zeugen werden in der Kubikprüfung erkannt. Reines Umkehren der Gradeins-Koeffizienten wird im selben Beispiel dagegen nicht erkannt (0/4): Die Relaxierung ist nachweislich schwächer als die volle Transporterbedingung.
Zwei unabhängige Rank-Implementierungen stimmen bei allen 987 Lagen überein (cubic_profile.py, die duale Elimination benutzt nicht die primal berechneten Partikularlösungen). Die lokalen Sektionen sind vollständig (jede Wahl der 2-dimensionalen Homogenraumwerte auf der Quotientenbasis); die gemeinsame Wahl aller drei Auswertungen ist noch offen.


## 8. Dritter Nachtlauf (03:45): gekoppelte Kubikpreise, gesamter Preis-0-Zweig von H2 fällt

Repo-Stand weiterhin ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c (erneut GitHub main abgefragt). Weiter auf Opus' 987er Eingangsregister aus §7 gearbeitet. Kein neuer Rahmen- oder Breitenregisterlauf. Der folgende Beweis kombiniert die Frobenius-Trennung nun tatsächlich mit der Kopplung aller drei Farben. Alle H-Aussagen noch nicht unabhängig gegengelesen.

### 8.1 Stärkerer Frobenius-Kontraktionspreis (H)

Für eine Farbe c und generische äußere Linearform λ auf A=F₂³ sei λ auch der diagonale Slotmultiplikator λ(ℓ_c(t)) auf E_c. Wir dürfen in F₈ λ=(1,α,α²) wählen, α³+α+1=0: jeder der sieben nichtnullen Labelwerte ist dann ≠0. D=D_c ist der reine rechte Code, L=M D der Pfadcode, dim L−dim D=ε. Sowohl λD als auch λ²D liegen in L_K, weil die Labelkoordinaten binär sind, und λ²D liegt außerdem in λL. Da λ invertierbar ist,
    dim ((λL+L)/L) ≤ dim L−dim D=ε.
Γ annihiliert L, und Γ λL ist genau das Bild der äußeren Kontraktion λᵀP_c des alternierenden Blocks aus §6.2. Also
    g_c(λ):=rank(λᵀP_c) ≤ ε_c.                              (KC)
Damit ist ein zulässiger Preiseingang pro Farbe
    ε_c≥max(ceil(rank P_c/2),rank(λᵀP_c)).
Der Rang in (KC) kann strikt größer als ceil(h_c/2) sein, etwa in den kleinsten Preis1-Modellen von Opus (h=6, g≥4). Kein generischer Rangbeleg: die Rechnung benötigt nur eine einzige explizite GF(8)-Auswertung, und der obere Preis gilt exakt an dieser Auswertung. Code contract.py: GF(8) in 3-bit-Lanes, unabhängig von GF(256)-Stichproben des ersten Laufs. Minimum jeder Kontraktion über dieselben kleinen Quotientsektionen (nicht gemeinsame Wahl aller Farben). (KC) verändert die absoluten 55 Preis1-Ausschlüsse aus §7 allein nicht; unter u≤2 jedoch 247 statt 175. Wichtiger im gekoppelten Preis unten.

### 8.2 Gemeinsamer linearer Brent-Kubik-Lift (H)

Für jeden linken Nichtnullfaktor a=(p,q)∈F₂^{3×2} bestimme seinen maximal erlaubten rechten Faserraum V_a⊂X² durch die Koeffizientengleichungen
    (p+s q)×G(s)(u+s v)=0
für alle Erzeugerpolynome G des Transporterraums. Für festes a,G sind das lineare Gleichungen an (u,v). Zu jedem erlaubten (a,u,v) gehört der lineare Lift
    L_a(u,v) = (p⊗u,q⊗u,p⊗v,q⊗v ; drei offdiagonale Kubikkoeffizienten je Grad 0,1,2,3).
Die ersten vier Komponenten sind die gewöhnlichen Brent-Produkte in der ρ-Konvention; für jedes skalare Outputfunktional z ist Ziel τ_z=(0,z,z,0). Die letzten 12m Koordinaten exakt die Offdiagonalen des P(s) aus §6.4; die Diagonalen sind durch die ersten vier Komponenten und Binarität bestimmt. Alle Komponenten sind linear in (u,v); es genügt eine Basis jeder V_a. Sei L_all der Spann dieser gelifteten Produkte, L_Y der entsprechende Spann nur über die 21 Linksrang-eins-Labels (Rest 42 Ω-Labels).
Für ein echtes Verfahren liegt (τ_z,P_z) stets in L_all. Wenn z den Ω-Ausgabespann annihiliert, liegt das Paar in L_Y. Damit erhält man den Homogenraum F_all des Kubiklifts (Kern der linearen Produktprojektion), für jedes z einen Partikularvektor P_z, und analog F_Y bzw. Y-Partikularwerte. Das ist stärker als die bloßen polynomialen Gleichungen aus §7.2, weil zusätzlich die liftbare Brent-Identität und die einzelnen erlaubten linken Fasern berücksichtigt werden.
Code lift.py: direkte 63-Linksfaserrechnung (keine Auswahl von Stellen); Lesestand wie §7. Keines der 987 Modelle fällt an der bloßen Existenz dieses Lifts. Einzelne Farb-Sektions-Mindestpreise von §7.3 bleiben gleich, aber F_all schrumpft vom alten homogenen Koeffizientenraum auf bis zu 2,6,7,8 Dimensionen. Die gemeinsame binäre Auswertung in drei Farben hat Rang 5 bzw.6 bei linear Preis1 und Rang6 bei Preis0; voller Typ Rang2. F_Y ist oft nochmals kleiner. Die gemeinsame Kopplung ist also auf wenige binäre Variablen komprimiert.

### 8.3 Gemeinsamer Bildrangpreis (H)

Setze J_c=im P_c (also Q_c^B aus §6.2), Q_c=F_c(K_c) und H=dim(J_1+J_2+J_3). J_c⊂Q_c, codim≤σ3,c. Die Ausgaberelationen U (Dimension u) injizieren wegen AC-Produktunabhängigkeit in den Summenkern von Q_1⊕Q_2⊕Q_3 (§5 Q). Der Summenkern des kleineren Produkts hat Dimension Σh_c−H, und sein Kodimensionspreis im größeren Summenkern ist höchstens Σσ3,c=σ3. Deshalb
    u+H ≤ Σh_c+σ3 ≤ 2 floor((m−5k+2B)/3)−σ3.             (JK)
Äußerlich kontrahiert: Sei H_λ=dim Σ_c im(λᵀP_c). Auf U kann nach Kontraktion eine Relation verschwinden, aber der Rang u_λ beträgt mindestens ceil(u/3). Beweis: U und seine Abbildung in (A⊗E)^3 sind binär. Die drei Frobeniuskonjugierten λ,λ²,λ⁴ haben gleichen Restriktionsrang und sind linear unabhängig über F₈ (Moore-Matrix der binären Basis 1,α,α²). Ihr gemeinsamer Kern auf U ist null. Die drei kontrahierten Summenkerne haben daher je Rang mindestens ceil(u/3); der einzelne Summenkern hat Dimension ≤Σ ε_c−H_λ+σ3, nach (KC). Folglich
    ceil(u/3)+H_λ ≤ floor((m−5k+2B)/3).                    (JK8)
Diese Formel ist der konkrete Ertrag der Moosbauer-Anregung: nicht bloß ein lokaler Frostpreis, sondern gemeinsamer Ausgaberang und Frobenius-Injektivität. Sie gilt für alle Breiten und k (unter AB,AC-Unabhängigkeit, insbesondere bei Minimalität).

Nachrechnung der unteren H-Schranke: Bilde *gemeinsame* Auswertungen F^join={(eval_1 f,eval_2 f,eval_3 f): f∈F_all} als 9m-Vektoren. Die drei alternierenden Zeilen eines solchen Vektors werden horizontal verkettet. Auf dem gemeinsamen Kern sämtlicher homogener Zeilen sind die tatsächlichen Bilder fest. Der daraus berechnete feste Ausgaberaum I liegt immer in Σ J_c; H≥dim I. Ebenso berechnet `joint.py` eine untere H_λ-Schranke durch Projektion der skalaren kontrahierten Zeilen modulo der Homogenauswertungen. Alles notwendige Bedingungen; keine Unabhängigkeit der drei Sektionen angenommen.

14.8 Anwendung mit B=a+u≤2a (u=0..a konservativ), σ3≥0, a=3,4:
- Alle 6 linearen Preis0-Lagen bei a=3 fallen jetzt (H≥12 oder18, JK erlaubt höchstens 11).
- Bei a=4 bleiben davon genau die drei Lagen H≥12, nur u∈{2,4}. Die drei anderen fallen.
- Alle 8 vollen Lagen fallen (schon §7).
- Preis1/a=4: 211/973 Lagen fallen, 762 bleiben. Notwendige u-Mengen in den 762: 348 alle 0..4, 96 nur 1..4, 168 nur 2..4, 78 nur {2,4}, 72 nur {4}. Falls unabhängig u≤2 nachgewiesen ist, fallen noch die 72 nur-u4-Lagen. Die Absolutzahlen vor der nächsten Stufe stehen in joint-ref.txt, joint-survivors.txt enthält den Ausgang.

### 8.4 Exakter Sättigungsschnitt statt Verzweigung über Produkte (H/N)

Wenn `dim I = 2 floor((m−5k+2B)/3)−u`, muss (JK) in jeder Stufe mit Gleichheit gelten: σ3=0, tatsächlicher gemeinsamer Bildraum ist exakt I, Σh_c=dim I+u, alle h_c sind gerade, und Σceil(h_c/2)=Preisgrenze. Das ist die wichtige allgemeine Sättigungsregel.
Dann müssen *alle Spalten* der drei Kubikmatrizen in I liegen, also (linear!) die Projektion mod I verschwinden. Unbekannte sind allein die Koeffizienten des kleinen Homogenraums pro skalarem Output. `saturation.py` setzt die gemeinsame exakte Bedingung: für die drei Preis0-Restlagen sind nur 12 freie Bits übrig, vollständige Rechnung 4096 Möglichkeiten je Lage. Bei H=12 sind die möglichen h-Werte je nach Farbe (6 oder9, 6 oder9, 0 oder3 oder6) bis Farbpermutation; jede zulässige Summe ist Vielfaches von3, aber Gleichheit bei u=2 bzw.4 verlangt Summe14 bzw.16 (unmöglich).
`satlocal.py` nimmt sogar die schwächere, getrennte Sättigungsrechnung, je Farbe nur vier freie Bits. Sie lässt alle tatsächlichen gemeinsamen Lösungen zu (ein gemeinsames F darf nur mehr Bedingungen stellen). Berechnet für jede mögliche h-Zahl auch Kontraktionspreis aus (KC). Kein erlaubtes Tripel für:
- die drei letzten Preis0-Lagen, weder u=2 noch u=4;
- sämtliche 78 Preis1-Lagen mit u∈{2,4};
- sämtliche 72 Preis1-Lagen mit u=4.
**Damit der gesamte Preis0-Zweig von H2 bei a=3 UND a=4 ausgeschlossen; alle vollen Typen ebenfalls.** Preis1: weitere 150 Lagen ausgeschlossen. Vor der nächsten Stufe 612 von 973 übrig. Vollständigkeit des lokalen Sättigungstests: je Farbe alle 2^4 Homogenkoeffizienten exakt; für die drei Preis0-Modelle außerdem unabhängiger gemeinsamer 2^12-Test. Kein RREF auf echten Produkten.

### 8.5 Exakter Ω-Ausgabespann, Projektion der Kubikrelationen (H/N)

Hier wird der bisherige OQ-Preis nicht nur als Zahl eingesetzt. Sei L₀ der bekannte Kreuzhüllraum (Dimension18 bei H2), Y sein maximaler gewöhnlicher Produktspann, Z=L₀^⊥. Ordentliche lineare Brent-Projektion modulo Y gibt `φ:Z→(A⊗B)/Y, z↦τ_z mod Y`. Wenn rank φ = erlaubter Outputüberschuss e=a−3 gilt, ist
    LΩ^⊥ = ker φ auf Z,
weil LΩ^⊥ darin liegt (Brent ohne Ω) und beide die gleiche Dimension besitzen. Daher ist **der tatsächliche Ω-Ausgabespann LΩ vollständig bekannt**, nicht nur seine Dimension. Das gilt bei Preis1/a=4 und Preis0/a=3, nicht automatisch bei Preis0/a=4.
Nun sei W=A⊗LΩ im gemeinsamen Ausgaberaum. Für f∈U liegen alle F_c(f) in W (Träger Ω) und Q_c. Setze J'_c=J_c∩W, Q'_c=Q_c∩W. Der Kodimensionspreis Q'_c/J'_c ist ≤σ3,c wie vorher. Sei g_c^out=rank(P_c mod W). Dann dim J'_c=h_c−g_c^out. Der Summenkern auf Q'_c gibt
    u + Σ g_c^out + dim Σ J'_c ≤ Σ h_c+σ3
                                  ≤2 floor((m−5k+2B)/3)−σ3.      (JO)
Das ist ein zusätzlicher, anderer notwendiger Rangpreis. Untere Schranken: feste individuelle P_c-Bilder I_c aus dem homogenen Kern; Σ (I_c∩W)⊂Σ J'_c. Die projizierten Ränge g_c^out sind die Ränge der skalaren P_c-Auswertungen auf Z0=ker φ. Für diese Ausgabefunktionale ist der Lift **Y-only** (F_Y statt F_all), weshalb der kleine lokale Sektionstest nun oft einen echten projizierten Rang erzwingt. `omegalift.py` rechnet die Summenschranke exakt; Eingangsprüfung: bei allen 987 Lagen ist dim Z−dim Z0 der von Opus ausgegebene Preis; für jeden z in einer Basis Z0 existiert der Y-Lift.
Anwendung: unter den 612 Preis1-Lagen nach §8.4 fallen weitere **192 Lagen**, bei denen JO mindestens 15 als gemeinsamen Preis erzwingt, während u+15>2cap für alle u=0..4. Ihre projizierten h-Preise (2,3,3) bzw. (3,3,3) entstehen durch genau eine nichttriviale Y-Quotientrichtung. Die anderen 420 Lagen bleiben vor dem Spektraltest in §8.6. JO ist also nachweislich keine bloße Umformulierung des unprojizierten JK.

### 8.6 Kontrollen und verbleibender Rest

`lift_controls.py`: fünf echte 79er, A-Split und Opus' verdrehter 85er; sämtliche Brent-Identitäten, erlaubte Faserzuordnung und direkt aus jedem Slot rekonstruierte vollständige Liftvektoren stimmen. Bei A-Split u=1, h=(0,0,2), σ3=(1,1,0); JK und JK8 geprüft. Zusätzlich 24 echte Brent-A-Splits mit u=1 und AC-Unabhängigkeit, 17 davon h=(2,2,2), gemeinsamer Rang3; 7 mit einer nichtnullen Rang2-Farbe. KC, JK und JK8 halten in allen. Verdrehter Opus-85er hat AC-Abhängigkeit, daher dort keine Anwendung der U-Kopplung; Lift und KC dennoch geprüft. Früherer Split80er mit AC-Abhängigkeit ist die Gegenprobe zur Notwendigkeit des Eingangs AC. 
Separate `spectrum.py`: exakte Spektren aller möglichen lokalen Offdiagonalenräume (nicht nur Minimalsektion); jede mögliche Schnittlage mit dem zweidimensionalen Homogenraum J'∈Sub(F_c^hom), danach alle Sektionen modulo J' enumerieren. Für jedes mögliche Paar (h_c,e_c) wird geprüft, ob die globale Preisbilanz und JK/JO gleichzeitig möglich sind. Ausgabe folgt am Ende des dritten Laufs.

Zwischenstand vor dem Spektrum: 8/8 voller Typ; 6/6 Preis0; 553/973 Preis1-Lagen ausgeschieden (211+150+192), 420 Preis1-Lagen übrig. Dies sind **Registerlagen, nicht 553 Bahnen**. 14.8 selbst ist offen. Die Eingangsregister und die Profilidentitäten sind übernommen, alle neuen Löschungen exakt nachgerechnet. Kein neuer Tensorrang, kein Lean-Lauf. Die neue Methode ist breitenunabhängig und ein konkreter Ersatz für einen Teil der bisherigen nichtlinearen Suche. 

Spektrum fertig: keine weitere ganze Lage fällt, aber 72 Lagen verlieren u=1, 168 Lagen verlieren u=3. Die endgültige **420er Resttafel** (konservativer u-Bereich):
- 156 Lagen u∈{0,1,2,3,4};
- 24 Lagen u∈{1,2,3,4};
- 72 Lagen u∈{2,3,4};
- 168 Lagen u∈{2,4}.
Bei übernommenem u≥ρ_H=1 kann u=0 in erster Zeile gestrichen werden; unter separat abgesichertem u≤2 beschränken sich alle bis auf 180 Lagen auf u=2. `spectrum-survivors.txt` enthält die genauen Lagen und zulässigen u.


## 9. Vierter Nachtlauf (04:45): eine erzwungene echte Ω-Relation, 420 auf 84 Restlagen

Ausgang: 420 Zeilen `spectrum-survivors.txt` aus §8. Weiterer erheblicher Fortschritt **ohne neue Produktregister**. Der allgemeine Außenquotientenmoment verbindet die Transporter-Relaxierung jetzt mit einer tatsächlichen Ausgaberelation U. Nur die bereits übernommenen 14.8-H2-Normalformen und Eingänge; keine Veränderung des Repos.

### 9.1 Außenquotient und Moment einer echten Relation (H)

Für eine Transporterfamilie H(s) bezeichne R_Y den maximalen gewöhnlichen AB-Produktspann (alle erlaubten Y-Fasern) und R_all den maximalen AB-Produktspann aller 63 Fasern wie §8.2, aber zunächst ohne Kubikkoeffizienten. Die Brent-Zielabbildung τ:E*→R_all liegt darin, denn andernfalls ist schon der alte Eingangstest verletzt. Im Quotienten Q=R_all/R_Y sei T=(τ(E*)+R_Y)/R_Y. **Allgemeines Außenquotientenlemma:** Für jede Linearform ξ auf Q/T definiere e_ξ∈F₂^r stellenweise durch e_ξ(t)=ξ(A_t⊗B_t mod (R_Y+τ(E*))). Dann e_ξ ist auf Ω getragen, und Γ(e_ξ)=0 aufgrund Brent. Also ist e_ξ∈U (auch ohne AC-Unabhängigkeit). Wenn e_ξ ≠0, liefert es eine wirkliche Ausgaberelation, nicht bloß ein abstraktes Normalformenregister. 
Seien ferner die sechs Funktionen über den erlaubten Produkten
    f_i(a,r)=a_i ξ(a⊗r mod (R_Y+τ(E*))),  i=1,…,6.
Sie sind für festes a linear in r. **Falls jede f_i auf allen erlaubten Produktfasern von einer linearen Form auf dem gewöhnlichen AB-Produktspann dargestellt wird**, sind die sechs Ausgabewerte w_i=Σ_t f_i(A_t,B_t) C_t eindeutig durch Brent bestimmt: ihr skalares z-Koordinatenpaar ist f_i(τ_z). Dies kann man mit einer einzigen Zeilenelimination der gewöhnlichen Produktbasis prüfen (gekoppelte Momentmatrix). Insbesondere garantiert ein nichtnulles w_i, dass e_ξ≠0; die Rank-3-Tupel v_c=(w_{1,c},w_{2,c},w_{3,c}) (bzw. Summe) sind dann **bekannte, echte F_c(e_ξ)∈Q_c**.
Das ist überbreitenunabhängig, gilt auch wenn eine andere polynomial-transporterbasierte Eingangsfamilie benutzt wird. Für mehrere ξ kann man denselben Test wiederholen und die erzwungenen Relationen bündeln.

### 9.2 Konkreter Außenquotient bei 14.8-H2 (N)

In sämtlichen 420 Restlagen hat Q Dimension20, T Dimension19. Also genau ein nichtnulles ξ auf Q/T. Die 42 Ω-Fasern besitzen kleine Quotientenräume. `quotient.py`: Bedingung, dass alle Ω-Produktprojektionen in T liegen (e=0), bedeutet die jeweilige erlaubte Faser auf den Kern von ξ einzuschränken. Der so verkleinerte gewöhnliche Spann enthält den Brent-Zielraum **in keiner** der 420 Lagen.
`exterior.py`: An den Lift (gewöhnliche AB-Koordinaten plus Kubik) aus §8 wird pro erlaubtem Produkt die sechsbitige Momentfunktion e(a,r)·a angehängt. Homogene Bildrichtungen mit gewöhnlichem AB-Anteil null haben ausnahmslos e·a-Anteil null; die sechs erzwungenen Outputwerte sind in jeder Lage linear unabhängig (Rang6). Daher e∈U\{0}, und v_1,v_2,v_3=v_1+v_2 besitzen jeweils Außenrang3. Sie liegen in A⊗LΩ (überprüft, folgt auch aus Ω-Träger).
`exterior_verify.py`: **unabhängiger dualer Test** ohne Kubik: eliminiert ausschließlich gewöhnliche AB-Produktspalten mit den angehängten sechs Werten, kontrolliert jeden Relationenkern und berechnet die sechs Werte auf τ. Stimmt in allen 420 Lagen bitgenau mit `exterior.py` überein. Außerdem eigenständig der Rangdefekt des auf ξ=0 eingeschränkten Zielspanns: 6 in 84 Lagen, 7 in 336. Die Nichtnullheit von e folgt bereits aus der Rang6-Momentidentität; der Zielspanntest ist zusätzliche Kontrolle.

### 9.3 Erzwungener Schlupf und verschärfte Kopplung (H)

Da v_c∈Q_c, setze J_c^+=J_c+⟨v_c⟩⊂Q_c. Schreibe η_c=dim J_c^+−h_c∈{0,1}; dann σ3,c≥η_c und J^+=Σ J_c+span(v_1,v_2). Die Herleitung von JK gilt noch mit
    H^+=dim J^+,     u+H^+ ≤ Σ h_c+σ3.
Analog nach Kontraktion mit λ (GF8) erhält man
    ceil(u/3)+dim Σ λᵀJ_c^+ ≤ Σ ε_c+σ3.
Sichere Ranguntergrenze aus den festen Bildern: rank(I+v_1+v_2) (hier Summe der Spanne gemeint) bzw. im λ-Test die erzwungenen zusätzlichen zweispaltigen Ausgabewerte auf die beiden festen Vektoren direkt anhängen. Außerdem H^+≥max_c(h_c+η_c). Alle diese Tests nutzen die neue echte Relation.
**Ausgabeträgerlemma:** Für eine Farbe sei D_hom=F_c^hom der maximal erlaubte homogene Offdiagonalraum. Schreibe den skalaren Kubikmap z↦A_c(z)∈X³; mod D_hom ist er fest. Sei E_c^0⊂E der Spann der Outputkoeffizienten der Quotientenabbildung z↦A_c(z) mod D_hom (transponierte Zeilen). Der tatsächliche gesamte skalare Outputträger E_c^1 (Spann aller L_ij(X*) über drei Offdiagonalblöcke) enthält E_c^0 und
    dim E_c^1−dim E_c^0≤dim D_hom.
Denn der Quotientenmap entsteht durch Projektion des tatsächlichen skalaren Maps, und dessen Rangüberschuss ist höchstens dim D_hom. Zudem J_c⊂A⊗E_c^1. Wenn die drei Zeilen von v_c modulo E_c^0 mehr als dim D_hom neue Richtungen haben, ist v_c∉J_c und η_c=1. Das kostet einen **wirklichen σ3,c**, nicht bloß eine schwache h-Abschätzung.
In den 420 Lagen ergibt der Test in **genau zwei Farben** jeweils drei neue Richtungen bei dim D_hom=2; in der dritten Farbe null. Also stets σ3≥2, unabhängig von u. Diese große Verstärkung ist der strukturelle Hebel statt Fallarbeit.

Zusätzlich allgemeines kleines Lemma (H): Hat eine alternierende 3×3-Blockabbildung über F₂ Gesamtrang ≤4, so enthält ihr Bild keine Matrix mit Außenrang3. Beweis: schreibe t(x)=(L_23 x,L_13 x,L_12 x) und I_x=P(A⊗x). Für t(x)≠0 hat I_x Rang2 (wenn t(x) Außenrang1) oder Rang3 (wenn t(x) Außenrang≥2).
- Falls irgendein t(x) Rang3 hat, besteht jedes nichtnull I_x-Element aus einer Matrix vom Rang2, deren eindeutige linke Nullgerade der Eingabe a∈A entspricht. Ein I_y mit t(y) Rang1 besteht aus Rang1-Elementen und schneidet I_x trivial, also wäre Gesamtrang≥5. Bei t(y) Rang≥2 beträgt dim I_x∩I_y≥2. Die gemeinsamen Rang2-Elemente haben denselben linken Nullvektor a für beide Darstellungen, also P(a⊗(x+y))=0 für zwei unabhängige a. Das zwingt t(x+y)=0 (jede nichtnull alternierende Einzelabbildung hat mindestens Rang2). Also t(y)=t(x). Gesamtes Bild I_x, kein Rang3.
- Falls der maximale t(x)-Rang2 ist, fixiere solches x mit zweidimensionalem Ausgabeträger E_x. Ein y vom Typ Rang1 mit Träger außerhalb E_x gäbe trivialen Schnitt, also Gesamtrang≥5. Für y vom Typ Rang2 mit verschiedenem Träger E_y ist jeder Vektor in I_x∩I_y auf E_x∩E_y (dim≤1) getragen, hat also Rang≤1. Nach Koordinatenwechsel t(x)=(w_1,w_2,0) mit unabhängigen w_i; der gesamte Rang1-Unterraum von I_x ist {(0,0,w):w∈E_x}, Dimension2. Der Schnitt I_x∩I_y müsste mindestens zweidimensional sein, also diesen ganzen Unterraum enthalten; das verlangte E_x⊂E_y, Widerspruch. Somit t(y) stets in A⊗E_x. Kein Außenrang3.
- Falls alle t(x) Rang≤1 haben, ist ihr Spann ein Rang1-Raum: sämtliche reinen Tensoren haben einen gemeinsamen Faktor auf der einen oder anderen Seite (zwei Punkte mit beiden Faktoren unabhängig würden Rang2 der Summe ergeben). Dann liegt das gesamte alternierende Bild in A⊗E0 mit dim E0=1 oder in a0^⊥⊗E. Auch kein Außenrang3.
Daher v_c Außenrang3 ⇒ h_c<5 erzwingt η_c=1. `exterior_verify.py` zusätzlich alle 2^18 alternierenden 2-Eingang×3-Ausgabe-Blockfamilien gerechnet, bei Rang≤4 niemals Rang3; **Gegenprobe Schärfe bei Rang5**: Offdiagonalen (4,6),(7,5),(0,2) (3-bit-Outputspalten) geben Gesamtrang5 und ein Außenrang3-Bild. Im aktuellen H2 ist dieses zusätzliche Lemma nach dem Ausgabeträgerlemma redundant für die zwei schlechten Farben; es ist aber ein allgemeines eigenständiges Werkzeug.

### 9.4 Endliche Ausschlüsse und genaue Resttafel (N)

Für jede lokale Spektralkombination (h_c,e_c) (e_c ist die Untergrenze max(ceil h/2, KC), nicht der tatsächliche Preis), jede zulässige u und cap=floor((9+2(4+u))/3) muss eine ganze Zahl σ∈[Ση_min,cap−Σe_c] existieren, mit u+H^+_min≤Σh_c+σ und ceil(u/3)+H^+_λ,min≤cap. In der zweiten Ungleichung muss cap verwendet werden: die unteren e_c dürfen nicht als obere Schranken der tatsächlichen ε_c eingesetzt werden. Ebenso muss der σ-Anteil in der unkontrahierten Kopplungsabschätzung berücksichtigt werden. Diese beiden Fehler in Zwischenversionen der Rechenfilter sind korrigiert und vollständig nachgerechnet; die Ausschlusszahlen blieben unverändert.

Der unabhängige Sättigungsschnitt `exterior_sat.py`: Falls u+j=2cap−2, erzwingt σ≥2 die Gleichheit, also σ=2, den exakten augmentierten Bildraum I+span(v_1,v_2) und ausschließlich gerade h. Linearer Sättigungsschnitt je Farbe mit zwei freien Bits. Die beiden notwendigen Restregister aus `exterior_max.py` und `exterior_sat.py` werden exakt geschnitten (`exterior_merge.py`).

Opus' ältere Theta-Karte §4.2 (T8) gibt dΩ=q=2, u∈{1,2} an. Dieser Eingang stützt sich auf frühere teilweise noch nicht gegengelesene Berichte. Deshalb bleibt hier der konservative Bereich u≤a die Hauptrechnung; das Ergebnis mit T8 wird separat angegeben.

Ergänzende echte Gegen-/Positivkontrolle `exterior_controls.py`: dort R_all nur der tatsächliche Produktspann, Y die tatsächlichen Y-Stellen (kein künstliches Register). Fünf echte 79er besitzen Außenquotientdimension0=dim U. AB-unabhängiger echter A-Split der Stelle61 besitzt Außenquotientdimension1=dim U, erzwungene Relation vom Gewicht2 und sechsbitiges Moment vom Rang1. Momentwerte durch direkte Slotrechnung und lineare AB-Basisdarstellung von τ stimmen exakt. Dies zeigt, dass Rang6 nicht allgemein gilt; er ist ein Zusatzbefund der getesteten H2-Modelle.

**Korrigierte Resttafel:** voller Typ 8/8; Preis0 6/6; Preis1 889/973 fallen, 84 bleiben; bei separat gültigem T8 u≤2 noch 60. Die Korrekturen verändern keine Ausschlusszahl.

## 10. Letzter Nachtlauf: alle Farb-Außenmomente (H/N)

Der Momentensatz aus §9.1 ist nicht an Ω gebunden. Sei `R` der maximale gewöhnliche AB-Produktspann und `R_c^0` der Spann erlaubter Produkte mit A c=0. Sei `r_j` eine Liste von Basisprodukten aller erlaubten linken Fasern, mit Fano-Label ℓ_j=A_j c; lineare Relationen zwischen ihnen seien `Rel`. Definiere

    Z_c = τ(E*) + R_c^0 + span{ Σ_j f_j ℓ_ji r_j : f∈Rel, i=1,2,3 } ⊂ R.

Für jede ξ∈Ann_R(Z_c) ist eξ(t)=ξ(A_t⊗B_t) eine tatsächliche Relation in K_c. Und alle drei gewichteten Funktionen ℓ_i ξ auf den erlaubten Produkten sind wohldefinierte Linearformen auf R: die Erzeuger aus Rel werden genau wegen Z_c annulliert. Damit sind F_c(eξ) durch Auswertung dieser drei Linearformen an τ vollständig festgelegt. Sei V_c ihr Spann. **V_c⊂Q_c**, unabhängig von der Wahl der tatsächlichen Produkte. Die Berechnung braucht nur lineare Elimination; sie enthält den gewöhnlichen Ω-Moment, wenn dessen Voraussetzungen gelten. Prüfung: V_c enthält in allen 84 Lagen jeweils die aus §9 erzwungene Relation. Die Dimensionen der Annulatoren sind 21 oder22; die *tatsächlich erzwungenen* V_c haben Dimensionen zwischen 1 und7 (nicht 21 oder22!). Keine behauptete Existenz genauso vieler unabhängig wirkender Slotrelationen.

Erweiterte notwendige Preise: ersetze J_c^+ durch J_c+V_c, η_c=dim V_c−dim(V_c∩J_c). Dann σ3,c≥η_c, und dieselben JK/JK8 mit der augmentierten Summe. Ferner ε_c+σ3,c≥rank(λᵀV_c). Das Moment-Trägerlemma lässt sich mit dem **tatsächlichen** Schnitt H_c=S_c∩D_hom schärfen, wobei S_c der Spann der skalaren Kubikwerte ist. Der Zeilenrangzuwachs des tatsächlichen Outputträgers über E_c^0 beträgt exakt dim H_c (Rang-Nullität). Für jeden denkbaren Unterraum L des Outputquotienten E/E_c^0 mit dim L≤dim H_c gilt als notwendige Bedingung
    dim(V_c∩J_c) ≤ max_L dim{v∈V_c: alle drei Zeilen v_i mod E_c^0 in L}.
Es genügt, L innerhalb des Spanns aller projizierten V_c-Zeilen zu nehmen: L∩diesem Spann hat dieselbe Wirkung und kann nötigenfalls erweitert werden. `moment_spectrum.py` enumeriert nur diese kleinen Räume und die schon bekannten 2-dimensionalen Homogenraum-Sektionen; kein Slotregister. Für r>7 benutzt es konservativ die triviale Abschätzung. `all_moments.py` bildet die Momenträume durch gewöhnliche AB-Relationen, und rechnet die gemeinsamen augmentierten Rangpreise. In beiden Tests bleiben exakt die 84 Endlagen aus §9, mit unveränderten u-Mengen. Die zusätzlichen Momentinformationen allein reichen also noch nicht. **Keine weitere ganze Lage fällt.**

Hürde konkret: Der maximal erlaubte Produktspann lässt die Farbrelationen zu; die neuen Preise koppeln sie an feste Outputvektoren, aber noch nicht an die gleichzeitige Auswahl der tatsächlichen AB-Basis bzw. die gemeinsamen Stellen von K_1,K_2,K_3. Statt weiterer Enumeration ist der nächste Hebel die tatsächliche Y-Sättigung: wenn die globale Kubikpreisbilanz |Y_c|=3(m−d_c) für jede Farbe erzwingt, dann C(Y_c) spannt exakt A⊗(span der aktiven rechten Farbwerte)^⊥. Dieser Schluss folgt aus der in §7.1 verwendeten Brent-Einschränkung und Gleichheit der Dimensionen. Er müsste mit dem exakt bekannten Ω-Outputspann und den V_c-Momenten gekoppelt werden. Ein solcher Ausschluss ist noch nicht hergeleitet.

Ergebnis der Nacht (endgültig): 987 übernommene Registerzeilen H2, 903 ausgeschlossen relativ zu den übernommenen Eingängen, 84 bleiben (bei separat gültigem T8 u≤2 noch 60). Kein neuer exakter Tensorrang, kein Steigungsgewinn, keine Lean-Ausführung. Mehrere breitenunabhängige Lemmas sind neu hergeleitet; ihre unabhängige Gegenlese steht aus. Das Repo wurde nicht verändert.


## 11. Was sich ergibt (V, keine weiteren Herleitungen)

1. Der Außenmoment-Test ist wahrscheinlich auch auf die offenen 14.3/15.3-Profile übertragbar, sofern deren polynomialer Transporter bekannt ist. Er braucht nur erlaubte lineare Fasern, keine minimale Faktorliste.
2. Die schärfste nächste strukturelle Frage ist die gemeinsame Y-Sättigung, mit dem exakt bestimmbaren Ω-Ausgabespann und den erzwungenen Momenträumen. 84 getrennte Produkte-Register erneut zu enumerieren wäre nicht meine Empfehlung.
3. Für Lean würde ich zuerst die allgemeinen kurzen Lemmas F+, Q, den alternierenden Preis und KP formalisieren; anschließend die Frobenius-Kontraktion JK8 und das Außenquotientenlemma. Die endlichen H2-Prüfungen können danach als kleine lineare Zertifikate geliefert werden. Der Nutzen geht damit über m=14 hinaus.

## Reproduktion

`PYTHONSAFEPATH=1 sh run.sh` in der entpackten ZIP. Standardbibliothek Python 3, POSIX-Shell, sha256sum. Ausgabe ohne Zeitstempel; die Referenzregister werden in einem temporären Verzeichnis neu erzeugt und bytegenau verglichen. SOURCES.md enthält die konkreten Quellen und die übernommenen Daten. Gegenproben umfassen fünf echte 79er, A-Splits (auch solche mit AC-Abhängigkeit, bei denen die entsprechende Folgerung nicht angewandt wird), einen echten verdrehten 85er, den gekoppelten 246er, scharfe abstrakte Alternationsbeispiele, und 102 absichtliche Transporter-Verfälschungen. Das Originalrepo bleibt unverändert.

**Abschlussprüfung:** Der vollständige POSIX-Lauf mit gesetztem PYTHONSAFEPATH endete am 31.12. mit Rückgabecode 0 und `all checks OK`; sämtliche SHA256-Prüfsummen, 28 Programmreferenzen und alle neu erzeugten Restregister stimmten bytegenau.
