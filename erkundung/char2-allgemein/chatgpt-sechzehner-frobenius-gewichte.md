Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehner-Angriff VI: Gleichzeitiger Klassendefekt und zwei Frobenius-Gewichte

2. Januar 2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Außerhalb der Stufen. Lesestand [`672051471e353b556f3060c4203c3a9ac469733b`](https://github.com/Justus42/matmul-rank-n2m/commit/672051471e353b556f3060c4203c3a9ac469733b), Zweig main, nur gelesen. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Unabhängige Gegenlese und Lean für die neuen Aussagen stehen aus.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz GC: Gruppenpreis ρ + ΔΩ + 7c ≥ 9b.** Dabei ist c die Dimension des Schnitts von punkt-farbweisen Ω-Relationen und Klassenkern. Schärfer: ρ+ΔΩ+4c+Σ_P c_P−dim(Σ_P C_P)≥9b. | H/N | Beliebige Rahmen und Breiten, keine Klassenunabhängigkeit, keine Straffheit. |
| **Satz SG: m ≥ 16k +17l +8(σ₂+σ₃)−σ₁−10ΔΩ−7c; c≤σ₁−u.** Im Fall c=0 hängt der Gruppenpreis überhaupt nicht von der Klassenredundanz ab. | H/Ü/N | Jedes binäre Verfahren mit unabhängigen A⊗B-Produkten. Ersetzt in ST16⁺ den Term −8σ₁ durch −σ₁−7c. |
| **Satz FW:** Drei Frobenius-konjugierte gewichtete Relationsräume über F₈. Für t=dim(W_v∩W_{v²})−b gelten Q_B+b+t≥4k, 3t≤Q_B−b, 3t≤2h, 2t≤h+a_col; ferner Q_B+2b+e_aff+h≥6k. | H/N | Beliebige Breite und alle Fehlerlagen. h zählt die homogenen Punkt-Farb-Hamming-Relationen. |
| **Satz FP:** Eine über zwei Frobenius-Gewichte gemeinsame Zusatzrelation ist je Farbe ein echter linearer F₈-Pencil β+sγ an allen sieben Punkten. Dieser Pencil hat universelle Dichte ≥5/2, bei injektiven Projektionen sogar Rang ≥2j+d. In einer breitenkleinsten Gegenbreite gegen α<5 folgt θ≥(6−α)max(a_col,t−a_col). | H/N | Beliebige Breite; die Minimalitätsanwendung verwendet einen über F₂ definierten Galois-Gesamtträger. |
| Zwei neue explizite vollständige, aber nichtminimale Brent-Kontrollen: eine mit c>0 und θ>0 (m=4,r=29); eine mit t>0, unabhängigen Produkten und θ>0 (m=42,r=294). | N | Gegenproben gegen vorschnelle Nullannahmen, keine Rangrekorde. |
| Allgemeiner Sechzehnersatz und neue unbedingte Steigungszahl weiterhin offen. | Grenze | Das erweiterte Nacht-LP besitzt einen exakten rationalen Zulässigkeitszeugen am alten Optimum 4317539/882847. |

**Urteil.** Der bislang notwendige Schritt, sämtliche überschüssigen Ω-Klassen wegzustreichen, lässt sich durch einen wesentlich feineren echten Klassendefekt ersetzen. Gleichzeitig ist der gewichtete zweite Rahmen jetzt über zwei und drei Frobenius-Gewichte geometrisch gekoppelt, auch dort, wo die punktweisen Relationsräume zu klein sind. Das sind neue allgemeine Bausteine für θ>0, nicht weitere straffe Dezimalstellen. Sie schließen noch nicht den vollen Fehlerrest. Gerade die Relationen mit zwei Gewichten haben einen konkreten, von der Breite unabhängigen Pencil; dort ist die echte C-Ausgabekopplung der nächste Hebel.

## 1. Notation und Eingänge [Ü/H]

- Fable, [binäres Wörterbuch §§1–5](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/a10-a12/fable-beweisarchitektur.md), und [Sechzehnersatz §§2,4](https://github.com/Justus42/matmul-rank-n2m/blob/672051471e353b556f3060c4203c3a9ac469733b/erkundung/moonshots/claude/fable-sechzehner-satz.md).
- Eigene Runden I–V: N2M_SECHZEHN_FANO_K4_DOT, NORMALSYNDROM_DOT, FANO_MRD_DOT, DEFEKTPREIS_DOT, FARBAUSRICHTUNG_DOT. Insbesondere das 8-Syndrom und der Normalenlift in III §§1–4; hier wird das bisherige Klassenselektionsverfahren ersetzt. Die ersten drei Berichte sind am Lesestand archiviert; MRD-Gegenlese beauftragt, nicht als abgeschlossen vorausgesetzt.
- Nachtangriffe IV/X, Gale-Frobenius, Pgen, A0, sowie VII–XV: gemeinsamer Transporter, Affinpreis, Galoisrahmen. Die alten LP-Ungleichungen werden nur als Ü für den Rechenvergleich verwendet, nicht neu geprüft.

Sei V=F₂³, X=F₂^m, E=V⊗X. Ω=Stellen vom linken Rang zwei, o=|Ω|. An t∈Ω hat der Rahmen die drei Punkte P_{t,c}, c=0,1,2, Normale n_t, rechte lineare Abbildung R_t auf der Geraden und Werte x_{t,c}=R_t(P_{t,c}). Es gilt Σ_c P_{t,c}=Σ_c x_{t,c}=0. D_c ist der volle Farbspan, V₀=ΣD_c. D_Ω=Σ_{P,c} P⊗G_{P,c}, wobei G_{P,c} der rechte Spann der tatsächlichen Ω-Werte dieses Kastens ist. Klassenabbildung L:F₂^Ω→E/V₀, e_t↦[P_{t,0}⊗x_{t,1}]. Im selben Rahmen sind alle gemischten Punkt-Wert-Klassen gleich; die Diagonalen verschwinden. Brent liefert die Surjektivität von L.

    Λ={λ: Σ_{t in (P,c)} λ_t x_{t,c}=0 für alle (P,c)}, b=dimΛ.
    K_cl=ker L, σ₁=dim K_cl, C=Λ∩K_cl, c=dim C.
    ΔΩ=Σ dim G_{P,c}−dim D_Ω.
    f_t∈Λ* ist die t-te Koordinatenfunktion, U_B=span(f_t:t in Box B), M_B=ann U_B.
    S=Σ dim U_B, ρ=S−b.

Die letzte Gleichheit gilt für **volles** Λ: eine Relation unter den formalen Gruppengleichungen bedeutet, dass ihre Koeffizienten an jeder Stelle in allen drei Farben übereinstimmen, weil zwei rechte Endpunkte frei formal gewählt sind. Die gemeinsame Liste λ liegt in Λ, da jede ihrer Boxrestriktionen aus Λ-Restriktionen stammt. Umgekehrt erzeugt jede λ∈Λ genau eine solche Gleichungsrelation.

## 2. GC: MRD ohne Klassenunabhängigkeit [H/N]

### 2.1 Der primäre Klassenfehler ist selbst eine Ω-Relation

Das skalare Normalensystem L_norm hat 84 Zeilen, zwei je orientiertem Rahmen, und je Box zwei Koordinaten modulo der punktparallelen Richtung P. Rang39; 42 reduzierte Spalten. Wie in III addiere die 21 Residualspalten r_B. Ihr Kokernsyndrom hat Rang8 und exakt den Kern der 21 Spalten (1,P)⊗C_c mit C_c=(1,0),(0,1),(1,1). Konkret: bei den sechs Rahmen eines Kastens lauten die beiden Residualbits zunächst (1,2,1) je Farbe, mit den Eigenrichtungsbits (3,1,2) addiert an den Positionen der Masken (0x16,0x15,0x15). Es sind dieselben Spalten wie in III; `direct_certificate.py` erzeugt sie nochmals.

Für a_B∈M_B sei C_H der Raum mit Syndrom null und Farbdifferenzen

    a_{P,0}+a_{P,2}=P·z₀, a_{P,1}+a_{P,2}=P·z₁,
    (z₀,z₁)∈H⊗Λ, H=span(17,34,28)⊂F₂^6.

Hier ist H die bekannte MRD-Dreifläche. Rang8 des Syndroms und drei weitere Kanäle ergeben dim C_H≥10b−S, **ohne** Injektivität der z-Abbildung, also auch wenn es kein Sechs-Normalen-Lemma gibt.

Wähle linear in a einen Urbildvektor g für L_norm g=Σ r_B⊗a_B. Auf den f_t sind die Normalengleichungen an allen drei beteiligten Boxen erfüllt, da a_B∈M_B. Schreibe bei jeder Stelle

    g₀(f_t)+g₂(f_t)=αP₀+γP₂,
    g₁(f_t)+g₂(f_t)=βP₁+γ′P₂.

Dann heißt κ_t=γ+γ′ der Klassenfehler. Weil die Gruppengleichungen gelten, ist Σ_{t,c}g_c(f_t)⊗x_{t,c}=0; modulo V₀ trägt Stelle t gerade κ_t[t]. Deshalb κ∈K_cl (keine Unabhängigkeit benutzt).

**Neuer skalarer Befund (N):** Im Spaltenkern von [L_norm|r_B], dimension16, schneide z∈H und auf Rahmen e nur die drei a-Koordinaten null (noch nicht die g-Koordinaten). Die 42 Rahmenräume haben je Dimension10, ihr Gesamtspann Dimension13. Es gibt eine gemeinsame **lineare Form** auf diesem Spann, deren Wert auf jedem einzelnen Rahmen exakt dessen κ-Wert ist. Der Prüfer löst dieses lineare Erweiterungsproblem durch Zeilenrang; er prüft jeden Basisvektor der 42 Rahmenräume. Da g_B,a_B lineare Abbildungen auf Λ* sind, folgt κ_t=l(f_t) mit einem einzigen l∈Λ. Also κ∈C=Λ∩K_cl. Der erste Filter kostet nur c, nicht σ₁.

Zusatz (N): Auf z=0 sind alle drei a_{P,c}=a_P. Die globale κ-Form aus dem vorigen Absatz ist dann exakt Σ_P a_P. Auch diese Identität wird im skalaren Raum auf sämtlichen Basisrichtungen nachgerechnet.

### 2.2 Sekundärer Klassenfilter, ebenfalls global

Schneide C_H auf κ=0. Nun funktioniert ND aus II unmittelbar, denn ihr erster Schritt verlangte genau γ=γ′, nicht zusätzlich Klassenunabhängigkeit. Es gibt daher eindeutig v_t und a'_{t,c} mit g_c(f_t)=v_t+P_c a'_{t,c}. Die 21 Vektoren d_B=Σ_{t∈B}a'_{t,c}x_{t,c} bilden eine Punkt-Farb-Tensorrelation der Dimension ΔΩ. Schneide auf d=0 (Kosten höchstens ΔΩ). Dann sind die drei Koordinatenlisten von v_t echte Λ-Relationen. Ziehe die dadurch definierte globale Abbildung und die lokalen P-parallelen Teile ab. Übrig bleiben h_B, zwei lokale Koordinaten in M_B, mit L_norm h=Σr_B⊗a_B.

Das bisherige stille Modell aus III wird nun **nicht** mit Paar-Normalen-Pruning oder NK behandelt. Seine 42 Rahmenflächen (alle neun h/a-Koordinaten der drei Boxen null, z∈H) haben je Dimension6; Gesamtspann Dimension12. Löse das universelle Normalensystem auf diesen Flächen. Aus allen seinen Lösungen ergeben sich genau drei unabhängige Klassenfehler-Funktionen (als Zeilen auf den 252 Rahmenbasisvektoren).

**Neuer Befund (N):** Alle drei Funktionen sind Einschränkungen globaler Linearformen auf dem 12-dimensionalen Gesamtspann. Nach Komposition mit der tatsächlichen Abbildung Λ*→K_still liegen somit alle drei Fehlerlisten in Λ; der Klassenfilter aus 2.1 liefert zugleich Zugehörigkeit zu K_cl. Kosten nochmals höchstens 3c. Werden sie null gesetzt, haben die 42 Restflächen Dimension3, Gesamtspann Dimension9. Im gesamten Rest gilt **z=0**, die a-Beobachtungsdimension ist aber noch 6. Man darf diesen Rest insbesondere nicht als null bezeichnen. Die Rangrechnung und die globale Fortsetzbarkeit sind direkt in `direct_certificate.py` und `cf.py` verifiziert.

### 2.3 Der fehlende-Punkt-Preis

Für P setze C_P={λ∈Λ: λ_t=0 wann immer P∈L_t}. Behauptung: C_P⊂C. Dies gilt auch bei beliebig großen Defekten.

Beweis: λ ist nur auf den vier Normalen n mit n·P=1 unterstützt. Aggregiere über jede dieser vier Normalen die rechte Abbildung R_n=Σ_{t:n_t=n} λ_t R_t. Jeder Q≠P liegt auf genau zwei dieser Geraden. Summiere die Gruppengleichungen über die drei Farben in Q: R_n(Q)=R_{n′}(Q). Auf den sechs Punkten Q≠P sind die vier Linearitätsbedingungen der Geraden von Rang3; sie schneiden genau die Einschränkung aller linearen Abbildungen V→X aus (skalar im Prüfer für alle sieben P nachgerechnet). Somit R_n=R|_{L_n} für eine globale lineare Abbildung R. Für alle Q≠P liegt Q⊗R(Q)∈V₀, auch für P, denn Σ_{Q≠0}Q⊗Q=0 in F₂. Damit ist (u,v)↦[u⊗R(v)] eine alternierende bilineare Abbildung V×V→E/V₀, also linear in u×v. Die vier Normalen n·P=1 summieren sich zu null. Ihre aggregierten Klassen summieren sich deshalb zu null. Folglich λ∈K_cl, wie behauptet.

Nach den beiden Filtern ist z=0, also a_{P,c}=a_P∈∩_c M_{P,c}=C_P. Der primäre Fehler ist auf diesem Rest Σ_P a_P und muss weiterhin null sein. Dessen mögliche Dimension ist höchstens Σ_P dim C_P−dim(Σ_P C_P). Setze c_P=dim C_P. Die Bilanz lautet somit

    10b−S ≤ dim C_H ≤ ΔΩ+4c+Σ_P c_P−dim(Σ_P C_P).     (GC+)

Wähle eine Pivotkoordinatenmenge des Spanns Σ_P C_P⊂F₂^Ω. Eine in C_P liegende Liste ist durch ihre Pivotwerte bestimmt; nichtnull dürfen nur P-fremde Normalen sein. Jede Pivotstelle liegt auf genau drei der sieben Punkte und kann daher genau vier Summanden beisteuern. Σ_P c_P≤4 dim(Σ_P C_P). Damit

    **S+ΔΩ+7c≥10b, ρ+ΔΩ+7c≥9b.**                  (GC)

Dies ist die neue vollständige Fehlerübertragung; der alte unabhängige GP folgt mit c=0. Tatsächlich braucht man nur Λ∩K_cl=0, nicht K_cl=0. Es wurde kein Fallregister für b oder m benutzt.

## 3. Anschluss an vollständige Brent-Verfahren [H/Ü]

Setze k=5m−r, l=m−dim X′ für X′=span aller Ω-Rechtswerte, u=dim ker(C-Ausgabefaktorliste auf Ω). Für ein Verfahren mit unabhängigen A⊗B-Produkten ist der Zielkoeffizientenraum T=ker Pfadtupelabbildung isomorph zu E. T_Y (auf den Y-Stellen unterstützt) hat Dimension3m−o+u. Sein Zielbild liegt in V₀. Auch das Zielbild von C=Λ∩K_cl liegt in V₀: Λ⊂T, und die Klasse des Zielbilds einer Ω-Relation ist gerade die Summe ihrer Klassen. T_Y und C sind direkt wegen disjunkter Träger und Injektivität der Zielabbildung. Daher

    c+(3m−o+u)≤dim V₀=3m−o+σ₁, also c≤σ₁−u.          (CC)

Die übrige Zählung aus III–IV (Ü, hier kurz wiederholt): o=m+k+(σ₁+σ₂+σ₃)/2. Wegen der Klassensurjektivität projiziert V₀ surjektiv auf V⊗(X/X′); somit dim DΩ≤3m−o+σ₁−3l. Die Ω-Endpunkttupel vor Tensorierung summieren auf X′ zu null, daher b≥o−Σ dim G_B+dim X′≥2k+σ₂+σ₃+2l−ΔΩ. Die formalen Gruppengleichungen lassen mindestens dim X′ rechte Richtungen übrig; ρ≤2o−dim X′=m+2k+l+Σσ_i.

Mit GC folgt

    **m≥16k+17l+8(σ₂+σ₃)−σ₁−10ΔΩ−7c.**          (SG)

Gegenüber ST16⁺ ersetzt dies 7 Einheiten Klassendefekt durch den wirklichen Schnittdefekt. Insbesondere folgt die Zusatzverbesserung +7u gegenüber ST16⁺, weil σ₁−c≥u. Das gilt auch bei θ>0, anders als der straffe Gruppensatz. Die Aussage soll nicht ohne ΔΩ-Preis gelesen werden.

## 4. Gewichtete Ω-Relationen mit drei Frobenius-Gewichten [H]

Bezeichne Q=ker(B-Faktorliste auf Ω), Q_B=dim Q. Für eine allgemeine äußere Zeile v über K=F₈ sei c_v(P)=v·P≠0 für alle sieben P. Betrachte den **vollen** gewichteten Relationsraum

    W_v={w∈K^Ω: Σ_t (w_t/c_v(P_{t,c}))P_{t,c}⊗x_{t,c}=0 für alle c}.

Nach Fable (Sechzehner §2.1, Ü) gilt dim W_v≥2k für unabhängige Produkte. Zur Erinnerung: der Kern der Abbildung P′³→(ker B_all)² über die beiden inneren linearen Multiplikatoren hat Dimension≥6m−2(r−2m)=2k; auf Ω wird mit dem Produkt der drei c-Werte multipliziert. Die Injektivität folgt aus W2 auf den drei Y-Klassen. Dieser Eingang erlaubt jeden v ohne Fano-Nullwert, nicht nur einen zufällig günstigen v. Für W_v selbst genügt bereits die hier aufgeschriebene gewichtete Pfadbedingung; der tatsächliche zweite Ausgaberahmen ist eine Untermenge. Wir unterscheiden beides bewusst.

Die Abbildung g:w↦(g_{P,c}=Σ_{t∈(P,c)}w_t x_{t,c}) hat auf Q den Kern Λ⊗K. Durch Kontraktion der gewichteten Bedingung mit v folgt Σ_P g_{P,c}=0, also W_v⊂Q⊗K. Die sieben Fano-Punkte haben als Tensorrelationsraum genau die vier affinen Funktionen. Deshalb ist die Bedingung pro Farbe äquivalent zu

    g_{P,c}=c_v(P) f_c(P), f_c(P)=a_c+M_c P∈G_{P,c}⊗K.

Hier heißen die **Räume** der zulässigen affinen Funktionen A_c, ihrer homogenen Teilräume H_c; wir schreiben e_aff=Σ dim A_c, h=Σ dim H_c. Um Verwechslung zu vermeiden, steht a_col=Σ dim A_c^{com} für die Summe der Dimensionen der gemeinsamen **Rechtsräume** A_c^{com}=∩_P G_{P,c}. Mit ΔΩ als Gesamtdefekt und β=Rang der Rechtssummation auf dessen Kern gilt

    e_aff≤ΔΩ, h+β≤ΔΩ, 3 a_col≤h, 4a_col≤e_aff.       (AF)

Denn reine Farbaffinrelationen bilden einen Teil des Gesamtdefekts; die homogenen summieren rechts zu null. Jede gemeinsame Rechtsrichtung trägt alle vier affinen Funktionen (davon drei homogen). Unfarbig analog δ_point≥4a mit a=dim∩_P Σ_c G_{P,c}. Diese naheliegenden Zeilen dürfen in einer LP-Bilanz nicht fehlen.

### 4.1 Die drei Gewichte und ihr exakter Schnitt

Wähle GF(8)=F₂[α]/(α³+α+1), v=(1,α,α²). Die Zeilen v_i=v^{[2^i]}, i=0,1,2, sind unabhängig (Moore-Matrix); alle c_i(P)=v_i·P sind nichtnullig. Es gilt c_i²=c_{i+1}, Indizes modulo 3. Die sechs Funktionen c_0,c_1,c_2,c_0 c_1,c_1 c_2,c_2 c_0 bilden eine Basis des sechsdimensionalen Nullsummenraums auf den sieben Punkten (direkt nachgerechnet).

Der volle skalare Raum c_i·Aff ist folglich

    E_i=span(c_i,c_{i+1},c_i c_{i+1},c_i c_{i+2}).

Seine paarweisen Schnitte sind die drei direkten Zweiflächen E_i∩E_{i+1}=span(c_{i+1},c_i c_{i+1}); dreifacher Schnitt null. Dies gilt tensorisiert mit beliebigen rechten Werten und Farben. Daher ist W_0∩W_1∩W_2=Λ⊗K. Setze t=dim(W_0∩W_1)−b; aufgrund der Galois-Konjugation derselbe Wert für alle Paare. Ihre drei Bilder im Gruppenbild liegen direkt. Aus Dimensionsformeln folgt

    Q_B+b+t≥4k,       3t≤Q_B−b.                      (FW1)

Ein gemeinsamer Gewichtswert hat pro Farbe exakt die Form

    g_{P,c}=c_{i+1}(P) β_c + c_i(P)c_{i+1}(P) γ_c.

Division durch c_i gibt die homogene Funktion β_c c_i +γ_c c_{i+1}; Division durch c_{i+1} gibt β_c+γ_c c_i. Beide sind in A_c. Der erste Ausdruck identifiziert die Paar-Schnittfläche mit einem Unterraum der Summe der H_c, dessen dritte Frobeniuskoordinate fehlt.

Für jede Farbe H_c sei d=dim H_c und s der Rang eines ihrer drei Koordinatenprojektoren in der Basis c_0,c_1,c_2 (alle gleich durch Galois). Dann d≤3s; der auf zwei Koordinaten unterstützte Teil hat Dimension d−s≤2d/3. Außerdem hat jeder Einzelkoordinatenteil genau Dimension dim A_c^{com}, da c_i auf sämtlichen Punkten nichtnull ist. Die Projektion auf die anderen beiden Koordinaten hat Rang≤2s, also d−2s≤dim A_c^{com}. Somit d−s≤(d+dim A_c^{com})/2. Über die Farben summiert:

    **3t≤2h, 2t≤h+a_col.**                           (FW2)

Mit AF und FW1: 3(Q_B+b)+2(ΔΩ−β)≥12k und 2(Q_B+b)+ΔΩ−β+a_col≥8k. Anders als bloße Einzelgewichte identifizieren diese Zeilen den benötigten homogenen Defekt.

### 4.2 Dreifacher Relationskern: Frobenius-Injektivität

Betrachte je Farbe die Multiplikation V*⊗A_c→⊕_P G_{P,c}, (l,f)↦(l(P)f(P)). Schreibe einen Kernvektor in der Basis P_i als drei affine Funktionen f_i=a_i+Σ_j S_ij P_j. Der verschwindende quadratische Ausdruck Σ_i P_i f_i(P) bedeutet wegen P_i²=P_i genau: S ist symmetrisch, a_i=S_ii. (Die sechs quadratischen Punktmonome sind unabhängig.)

Kontrahiere die drei f_i mit v. Der Rang dieser Abbildung ist ≤dim A_c. Auf ihrem Kern gilt S v=0; aus S(v,v)=0 folgt a·v²=0, also ist f_{v²} homogen. Diese zweite Kontraktion **ist auf dem ersten Kern injektiv**: wenn auch f_{v²}=0, dann S v²=0, und a annihiliert v,v² und v⁴ (letzteres aus S(v²,v²)=0). Also a=0. Jede skalare Auswertung von S ist alternierend und hat zwei unabhängige Nullrichtungen in Dimension3, muss also null sein. Damit S=0. Der Multiplikationskern hat folglich Dimension≤dim A_c+dim H_c. Dies gilt nach Körpererweiterung und bei beliebig vielen Koeffizientenkanälen.

Die Summe der drei Gruppenbilder g(W_i) hat Dimension≤Q_B−b; ihre einzelnen Dimensionen sind ≥2k−b. Jede Summationsrelation liegt nach Division durch die drei c_i im eben beschriebenen Kern der Multiplikation (die c_i sind eine Basis des Linearformenraums). Daher

    **Q_B+2b+e_aff+h≥6k.**                           (FW3)

Konsequenz Q_B+2b+2ΔΩ−β≥6k. Kein einzelner F₄-Multiplikatorkatalog steckt in diesem Beleg; der Effekt stammt aus der dreiwertigen Frobenius-Basis.

## 5. Der Preis des Zweigewichts-Pencils [H/N]

Für einen Paarvektor aus §4.1 muss pro Farbe β+sγ∈G_{P,c}⊗F₈ für s=c_i(P) gelten. Bezeichne den Parameterraum (β,γ) dieser Farbe mit L_c (Projektion des vollen Paarbildes), D_c enthält somit sämtliche P⊗(β+sγ). Die skalare Vorlage auf zwei formalen Rechtskoordinaten hat Rang5 in V⊗K²; ihr Annullator ist eine einzelne 3×2-Matrix vom Rang2. Auf jedem der neun eindimensionalen Rechtsquotienten ist ihr Bild der ganze dreidimensionale äußere Raum. `weighted.py` prüft alle diese Behauptungen direkt. Die Rechnung ist für die beiden anderen Gewichte konjugiert.

**Tensorisierter Preis 5/2.** Für einen beliebigen rechten Koeffizientenraum der Paarfamilie entsteht das Pfadbild aus der skalaren Vorlage tensoriert mit diesem Koeffizientenraum und anschließender Rechtsquotientierung. Für jeden Unterraum R der formalen Rechtskoordinaten gilt dim(D_formal∩(V⊗R))≤(5/2)dim R: zerlege nach einer vollständigen Flagge im Koeffizientenraum; die Schichtbilder liegen in der jeweiligen skalaren Schnittfläche, für Dimension0,1,2 mit Grenzen 0,2,5. Summation liefert die Behauptung. Nach Quotientierung ist der Bildrang daher ≥(5/2) mal der tatsächlichen Rechtsbreite. Insbesondere gilt das auch für Projektionen modulo bereits behandelten Rechtsräumen.

**Stärker nach Abtrennung gemeinsamer Werte.** Quotientiere nach A_c^{com}⊗K. In der projizierten Paarfamilie L'_c sind beide Komponentenprojektionen injektiv: wenn β vor Quotient in A_c^{com} lag, dann wegen s≠0 auch γ, und umgekehrt. Setze d_c=dim L'_c, U=pr_1 L'_c, W=pr_2 L'_c, j_c=dim(U+W). Ein Funktional F:(U+W)→V* des Pfadannullators muss auf jeder Paarstelle (β,γ) die Form (Fβ,Fγ)=h(β,γ)(u,v) haben, wobei u,v die unabhängigen Spalten des skalaren Annullators sind. F(U)⊂Ku, F(W)⊂Kv, F(U∩W)=0. Die h-Abbildung ist injektiv auf diesem Annullator und faktorisiert über U/(U∩W), also ist dessen Dimension höchstens j_c−d_c. Somit hat das Pfadbild Rang≥2j_c+d_c. Dieser Preis ist stärker als 5j_c/2, wenn die beiden Rechtsprojektionen überlappen.

Für **Minimalität über F₂** darf man nicht einfach nach einem beliebigen GF₈-Unterraum quotieren. Bilde deshalb je Farbe den Gesamtträger J_c aus dem gemeinsamen Rechtsraum A_c^{com} sowie den drei Galois-konjugierten Paar-Rechtsräumen. Er ist Galois-stabil und hat eine über F₂ definierte Basis (eindeutige RREF ist invariant). Nach dem gemeinsamen Rechteck (Preis 3a_c^{com}) und der ersten Paarfamilie (Preis 2j_c+d_c) bringe die weiteren zwei Familien schichtweise ein; jede neue Rechtsdimension kostet mindestens 5/2 nach dem vorigen Absatz. Daher

    dim(D_c∩(V⊗J_c))≥3a_c^{com}+2(dim J_c−a_c^{com})+d_c.

Das Einsetzlemma (Fable, Nacht X §4) in einer breitenkleinsten Gegenbreite gegen α<5 gibt, mit J=Σ J_c über F₂, Σ dim(D_c∩V⊗J)≤(α−3)dim J+θ. Weil dim J≤Σ dim J_c und dim J_c−a_c^{com}≥d_c, folgt

    θ≥(6−α)(a_col+Σ d_c).

Der ursprüngliche Paarraum hat Dimension t und injiziert in die drei Parameterprojektionen. Quotientieren nach gemeinsamen Rechten kostet höchstens 2a_col, somit Σd_c≥t−2a_col. Also

    **θ≥(6−α)max(a_col,t−a_col).**                    (FP)

Insbesondere t=0 in einer minimalen straffen Gegenbreite. Für θ>0 erhalten wir einen echten Preis, statt die beiden Gewichte fälschlich als zusätzlich unabhängig anzusehen. Die schwächere, separat im Probe-LP benutzte 5/2-Zeile lautet θ≥(5.5−α)(t−a_col)+a_col/2; sie folgt ebenfalls aus der obigen Schichtung (und wird von FP bzw. den gemeinsamen Rechtecken abgedeckt, wo sinnvoll).

## 6. Rechnungen und Gegenproben [N]

`actual.py` prüft sämtliche Brent-Koeffizienten und berechnet die tatsächlichen Gruppen-, Klassen- und Gewichtsrelationen (nicht nur nominelle Dimensionen). Auswahl:

| Modell | m,r | θ | σ₁ | ΔΩ | b | c | Q_B | dim W_i | t |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 79er | 16,79 | 0 | 0 | 0 | 2 | 0 | 2 | 2 | 0 |
| 109er | 22,109 | 0 | 0 | 1 | 3 | 0 | 4 | 3 | 0 |
| Ein-Normalen-Kreis mit voller Ergänzung | 4,29 | 1 | 6 | 2 | 1 | 1 | 1 | 1 | 0 |
| Ergänzter 79er, erste Variante | 16,81 | 3 | 6 | 0 | 2 | 0 | 2 | 2 | 0 |
| Paargewicht-Universalmodell mit voller Ergänzung | 42,294 | 30 | 42 | 18 | 0 | 0 | 3 | 2 | 1 |

- Der Ein-Normalen-Kreis wird aus allen sechs Rahmenorientierungen einer festen äußeren Geraden und deren Gruppengleichungen konstruiert (vier universelle Rechtsrichtungen). Die sechs Produkte sind unabhängig. Ergänze naive Produkte, wähle eine unabhängige Produktbasis und rekonstruiere C aus sämtlichen Zielvektoren. Ergebnis echte Brent-Identität, c=1, θ=1, σ₁=6, u=5; also CC scharf. Das ist eine Gegenprobe zu c=0 für unabhängige Produkte, nicht gegen SG.
- Das Paargewicht-Universalmodell (`weighted_model.py`) verwendet eine fest gesäte Liste nichtnulliger F₈-Gewichte auf allen 42 Rahmen und löst die linearen binären Gleichungen für β,γ und die beiden rechten Endpunkte jeder Stelle. Der erste Versuch hat 42 unabhängige Ω-Produkte auf Breite42. Naive Ergänzung und unabhängige Produktbasis geben ein echtes Verfahren mit t=1 und C-Ω-Rang0 (bewusst redundante Verfahrenslänge in ökonomischem Sinn, aber unabhängige Produkte). Es ist eine Gegenprobe zur Behauptung, **die vollen gewichteten Pfadkerne** hätten nie einen paarweisen Zusatzschnitt. Der tatsächliche zweite Ausgaberahmen ist hier kleiner; dies belegt nicht einen positiven Zusatzschnitt jenes engeren Raums.
- Doppelte Produkte (81er) und die volle redundante Palette auf Breite1 sind zusätzliche negative Kontrollen; die Klassen-/Gruppenbehauptung GC, die Gewichtsschnitte und die algebraischen Ungleichungen werden auch dort geprüft, die auf unabhängige Produkte beschränkte Zählidentität und CC werden nicht angewandt. Die volle Palette hat t=6, h=9, a_col=3, daher sind beide FW2-Zeilen scharf. Weitere drei unabhängige, volle Ω-Basen und vier aufgefüllte 79er werden geprüft.

**Versuch mit echter Ausgabekopplung.** `actual_pair.py` führt den nächstliegenden linearen Universaltest aus: zwei F₈-Ausgabepencils f,g mit d_v f=d_v²g auf Ω; an Y unabhängig. Die sechs Quadratslots sind tatsächliche Zielkoeffizienten, mit den notwendigen äußeren Zeilenannullierungen (Nacht IV). Alle universellen Identitäten nach Multiplikation mit den sechs linken A-Koordinaten (36 Spalten, sieben Identitäten über allen 63 Labels) werden mit ihren Brent-Ausgabegleichungen ausgewertet. Der skalare kompatible Ausgaberaum bleibt dimension8, beide Quadratslotpaare behalten zusammen Rang4. Der Test allein schließt die zwei echten Pencils nicht aus. Er ersetzt keineswegs die volle Brent-Kopplung; diese Negativrechnung ist kein Gegenbeispiel zu einem tatsächlichen Ausgabesatz.

## 7. Numerische Grenze und nächste Hürde [N/V]

Die neuen Zeilen wurden zusammen mit den bisherigen Nacht-LP-Zeilen eingesetzt: SG/CC und FW1–3, AF und FP, Pgen mit explizitem β, die gemeinsamen Punktpreise (a_col≤a+ξ/3 und a≤a_col+3ξ aus A0; δ_point≥4a). Der letzte Vergleich verwendet α=4,9, zulässig bei einem Gegenbeispiel gegen eine geringere Rate. Das Ergebnis lässt die alte Ecke **nicht** fallen; die internen Defekte verschieben sich. `lp_witness.json` enthält die gesamten geladenen ganzzahligen Ungleichungen und einen rationalen Zulässigkeitszeugen; `lp_check.py` prüft sie ausschließlich mit Fraction. Er liegt bei m/k=882847/96696, also r/m=4317539/882847, sogar ξ=0. Keine neue unbedingte Dezimalzahl wird beansprucht. Die älteren Ungleichungen sind im Vergleich Ü, ihre Korrektheit wird durch einen LP-Zeugen nicht nachgewiesen.

[V] Offener Hebel jetzt präziser: Die neuen FW-Zeilen erzwingen im numerischen Rest viele **gleichzeitige Zweigewichts-Pencils** der vollen Pfadkerne. Die gemeinsame lineare Vorlage ist sehr starr und kostet θ; sie kann jedoch noch aus gebundenen homogenen und gemeinsamen Rechtsrichtungen gespeist werden. Den vollen gewichteten Raum durch die tatsächlich aus C abgeleiteten zweiten Rahmen zu ersetzen und den Preis des gemeinsamen Pair-Pencils mit der exakten Y-Normalform und dem C/B-Projektor (§5 der Stabilitätslieferung) zu koppeln, ist der nächste Schwerpunkt. Der bloße 63-Label-Multiplikationstest im vorigen Abschnitt reicht hierfür gerade nicht. Der allgemeine Sechzehnersatz bleibt offen; weitere reine LP-Verfeinerung ist nicht der Schwerpunkt.

Prüfer: POSIX-run.sh (auch PYTHONSAFEPATH=1), reine Standardbibliothek, Referenz ohne Zeiten, SHA256SUMS. Eingänge: s0.json (echter 79er, früherer Nachtprüfer) und k4-actual.json (eigene vollständige 109er-Rekonstruktion, Runde I). Keine Änderung am Repo, kein Lean-Lauf, keine Statussetzung. Ende des Berichts.
