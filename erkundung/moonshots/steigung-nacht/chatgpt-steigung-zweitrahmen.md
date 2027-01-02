Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtangriff IV: Die beiden bewegten Rahmen koppeln

2.1.2027, Dot (OpenAI ChatGPT; genaue Modellversion nicht verlässlich verfügbar). Repo nur gelesen, Lesestand [1b40159cfdfad9308a8846a4c681a8365b2fa6b7](https://github.com/Justus42/matmul-rank-n2m/commit/1b40159cfdfad9308a8846a4c681a8365b2fa6b7). Anschluss an Nachtberichte I–III. H=hergeleitet, N=nachgerechnet, Ü=übernommen, V=vermutet. Keine Statussetzung, kein Lean, unabhängige Gegenlese offen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Dualer Frobenius-Transport:** s′≥2k, s′≤u_B; zwei direkte Quadratslots im selben m-dimensionalen Ausgabeschnitt, und der zweite Frobenius-Dreh liefert einen Rang-2-Code mit gemeinsamem Zeilenspann 2s′ | H/N | Jedes binäre Verfahren |
| **Zweirahmenpreis:** 2|Ω|+u_B≥6n_c+6k, n_c=Dimension der tatsächlich gemeinsamen ersten Transporter auf Ω | H/N | Beliebige Breite und Ersparnis. n_c≥n−2(D−u)−η−2t |
| **Neue bedingte Schranke für straffe Verfahren**: m≥11k+3e−u_B/2. Insbesondere bei u_B=2k: m≥10k+3e; bei zusätzlich e≥2k gilt m≥16k. | H | g=d=0, binär |
| Auch ohne u_B=2k: bei g=d=0 und punktdirekten Farbspannen gilt m≥10k+3e+2l; allgemeiner minus β (konstanter Punktrelationsraum). | H | Straff; l und β in §5 definiert |
| **Vier Klassenmultiplikatoren** (a/d_v,b/d_v,a²/d_v,b²/d_v) des ganzen dualen Ω-Kerns werden auf dieselbe äußere Zeile abgebildet. | H/N | Auch ohne Straffheit |
| Vorige arithmetische Ecke erzwingt u_B/k≥2,5258… statt ≥2. | H/N | Gemeinsame Rahmenbedingungen + Nachtbericht III |
| Keine neue unbedingte Steigungszahl; zwei präzise neue Strukturhebel. | V/Grenze | Nachtauftrag läuft |

**Urteil zuerst.** Diesmal kein weiterer marginaler LP-Gewinn. Stattdessen eine wirkliche Verbindung zwischen Fables zweitem (transponierten) Rahmen und unseren ersten Transportern. Die neue bedingte Rechnung liefert für die nachgerechnete Gestalt der 79er exakt den Faktor 16. Sie ist keine allgemeine Sechzehner-Schranke. Zudem wird der bisher nicht gemessene duale Ω-Defekt u_B zum zentralen quantitativ notwendigen Schlupf. Ein echter, absichtlich nichtminimaler 86er zeigt, dass man diesen Schlupf auch bei gemeinsamen ersten Transportern nicht einfach streichen darf.

## 1. Rahmen [Ü/H]

Eingänge: [Fable zwei Rahmen](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/moonshots/claude/fable-ersparnis-und-steigung.md) §§3,4; [Fables binäres Wörterbuch](https://github.com/Justus42/matmul-rank-n2m/blob/1b40159cfdfad9308a8846a4c681a8365b2fa6b7/erkundung/a10-a12/fable-beweisarchitektur.md) §§1,2,5; Nachtberichte I–III (erster normaler Rahmen). Alle neuen algebraischen Herleitungen unten sind H.

Sei A_t=(p_t,q_t) die linke binäre 3×2-Matrix. B_t und C_t die rechten bzw. Ausgabefaktoren. r=5m−k. Ω={t:n_t=p_t×q_t≠0}. Die beiden Dekoder heißen Γ_B und Γ_C. U_B=ker Γ_B∩F^Ω, u_B=dim U_B. U₀ und u bleiben der bisherige reine Ω-Kern von Γ_C, also ein anderer Raum. Alle ursprünglichen Koeffizienten sind binär; zur Rahmenwahl erweitern wir den Körper.

## 2. Der duale Frobenius-Dreh [H]

Wähle die äußere Zeile v mit v,v²,v⁴ unabhängig (Moore) und mit A_tᵀv≠0 auf allen Stellen. Setze a=v·p,b=v·q, w=v×v², D_v=v⁴·w≠0. Dabei

    d_v=ab²+a²b=w·n

ist auf Ω nichtnull und auf Y null. Es genügt eine generische Wahl (oder v mit drei F₂-unabhängigen Koordinaten in F₈, weil bei Rang zwei a,b dann verschiedene nichtnullige Werte sind).

P_v=C*({N:vᵀN=0}) ist Fables transponierter Raum der Dimension 2m. Definiere den unnormierten quadratischen Transporterraum

    T_v={f:a²f,abf,b²f∈P_v}, s_v=dim T_v.

**Untergrenze.** Mit einem beliebigen invertiblen inneren Basiswechsel macht man den ersten Multiplikator überall nichtnull (dies verändert T_v nicht, weil der formale Raum der drei Quadriken invariant bleibt). Dann ist ε der zweite normierte Multiplikator; P_v+εP_v liegt im passend skalierten ker Γ_B, Dimension ≤r−2m=3m−k. Daraus H′=P_v∩ε^−1P_v mit Dimension ≥m+k. Die zweite Schnittstufe H′∩ε^−1H′ hat Dimension ≥2(m+k)−2m=2k, und Multiplikation mit dem Quadrat des ersten Multiplikators identifiziert sie mit T_v.

**Quadratslots.** Aus f∈T_v folgt a² f=C* N_a, b² f=C* N_b mit N_a,N_b∈ker vᵀ. Weil A binär ist, a²=v²·p,b²=v²·q. Dekodiere die Identität b²(a²f)=a²(b²f) mit Γ_B. Die beiden resultierenden Ausgaben liegen in verschiedenen inneren Zeilen und sind daher beide null. Brent gibt v²ᵀN_a=v²ᵀN_b=0. Also

    N_a=w y_aᵀ, N_b=w y_bᵀ

für eindeutig bestimmte y_a,y_b∈F^m. Dass beide Quadratmaps direkt sind, folgt aus einer hypothetischen Relation a²f_1=b²f_2: Multiplizieren mit a²b² ergibt a⁴ b² f_1=b⁴ a² f_2. Die Dekodierung in der v⁴-Zeile liefert die beiden verschiedenen inneren Zeilen mit Faktor D_v≠0, also b² f_1=a² f_2=0. Mit der Ausgangsgleichung verschwinden auch a²f_1,b²f_2. Da a,b nicht gleichzeitig null sind, f_1=f_2=0. Folglich 2s_v≤m; insbesondere spannen die y_a,y_b zusammen genau 2s_v Dimensionen auf.

**Ω-Transporter.** Die vier kubischen Produkte a³f,a²bf,ab²f,b³f liegen in ker Γ_B (aus aP_v,bP_v). Daher u=d_v f∈U_B. Zudem

    Γ_B(d_v² f)=D_v (e₀ y_bᵀ+e₁ y_aᵀ).

Dies folgt aus d_v² f=a⁴b²f+b⁴a²f und Brent. Wäre d_v f=0, wäre diese dekodierte Summe null und wegen der direkten inneren Zeilen wären beide Quadratslots null, somit f=0. Also F_v=d_v T_v⊆U_B isomorph, s_v≥2k, s_v≤u_B. Das zweite Bild Γ_B(d_v F_v) ist ein Rangmetrikraum mit jedem Nichtnullmatrixrang 2 und gemeinsamem Zeilenspann 2s_v: y_a und y_b laufen gemeinsam direkt, wie oben hergeleitet.

**Die entscheidende gemischte Identität.** Für u=d_v f gilt

    Γ_B(a u)=e₀ yᵀ,   Γ_B(b u)=e₁ yᵀ,            (M)

mit demselben y=v²ᵀN_ab, N_ab=C*^−1(ab f)∈ker vᵀ. Denn a u=a²(ab f)+a²b² f, und der zweite Summand dekodiert null (Quartatbeziehung mit v²ᵀN_b=0). Für b u analog. Das war bisher in den beiden Rahmen noch nicht ausgeschöpft.

## 3. Koppelung mit den ersten Transportern [H]

Der erste Raum H (Dimension n) werde unnormiert mit den linearen Abbildungen G_h:F^m→F³ identifiziert. Definiere H_c als diejenigen, für die auf Ω tatsächlich

    G_h B_tᵀ J = A_t h_t,   J=[[0,1],[1,0]],   n_c=dim H_c.

Es genügt Common auf Ω, keine Bedingung auf Y. Für den früheren F₄-Rahmen ist dies derselbe gemeinsame Ω-Transport, wenn w(h)=π(ℓ h)+ℓ̄ h auf Ω null ist. Nach dem alten Fehlerbeweis schneide H erst auf H_Y (Kodimension χ≤2(D−u)), dann auf H_* (weitere Kodimension ≤η), dann die beiden skalaren Normalenkanäle (Rang ≤2t). Daher n_c≥n−2(D−u)−η−2t. Für g=d=0 gilt D=u=0, also n_c=n. Der Raum n_i H_c auf Ω ist gemeinsam direkt (erste Θ-Injektion, Lemma F), Dimension 3n_c.

Für u∈U_B setze L_i=Γ_B(p_i u), L'_i=Γ_B(q_i u) und r_i = erste Zeile L_i + zweite Zeile L'_i. Für h∈H_c mit G_h-Zeilen G_{h,j} ergibt sich punktweise aus G_h B_tᵀJ=A_t h_t:

    G_{h,j} r_i = Σ_{t∈Ω} h_t u_t (p_{t,i}q_{t,j}+q_{t,i}p_{t,j}).

Somit ist die 3×3-Matrix [G_{h,j}r_i] stets alternierend, deren Mischkoeffizienten genau die Paarung von u mit n_i h sind (Kreuzproduktkoordinaten). Nach (M) gilt für u∈F_v die Gleichung Σ_i v_i r_i=0. Also hat diese alternierende Matrix v im Kern; ihr Kreuzvektor liegt in Fv (auch wenn die Matrix null ist).

Sei A_N:U_B→F³⊗H_c^* die Paarungsabbildung mit n_i H_c, s=rank A_N. Für jeden zulässigen v liegt A_N(F_v) in Fv⊗H_c^*, Dimension mindestens 2k−(u_B−s). Wähle drei unabhängige zulässige v (nichtleere generische offene Menge). Die drei Ziellinien sind direkt. Also

    3(s−u_B+2k)≤s,   s≤3/2(u_B−2k).

Da nH_c Dimension 3n_c hat, seine Paarungsnullrichtungen in U_B Dimension u_B−s, folgt aus der nichtentarteten Stellenpaarung auf F^Ω

    |Ω|≥3n_c+u_B−s ≥3n_c+3k−u_B/2,
    **2|Ω|+u_B≥6n_c+6k.**                       (ZR)

Insbesondere bei u_B=2k ist volle Orthogonalität erzwungen. Dies benutzt wirklich beide Rahmen.

**Weiterhin** sei U_B^* der Teilraum von U_B, der echte Verfahrensrelationen auf Ω liefert, also Σ u_t A_t⊗B_t ein Zielmatrixprodukt-Scheibentensor ist. Diese Eigenschaft ist gleichbedeutend mit allen drei diagonalen Pfadgleichungen (Fables W0/W1). Für u in der gemeinsamen Schnittmenge der F_v an drei unabhängigen v folgen aus (M) die Bedingungen Γ_B(p_i u)=e₀ y_iᵀ, Γ_B(q_i u)=e₁ y_iᵀ für alle i, also die Zielscheibenform. Jeder F_v hat Kodimension höchstens u_B−2k. Folglich dim U_B^*≥max(0,6k−2u_B). Auch dies ist eine globale Folgerung, kein Kleinbreitentrick.

## 4. Vier-Klassen-Brücke [H/N]

Benutze Fables binären Pfadraum V₀, erzeugt von P R_t(P) für die drei Farben. Im Quotienten E/V₀ (E=F^{3×m}) sei L:F^Ω→E/V₀ der Klassenoperator: L(e_t)=[p_t R_t(q_t)ᵀ]=[q_t R_t(p_t)ᵀ]. Diese Gleichheit und [p R(p)ᵀ]=[q R(q)ᵀ]=0 folgen aus den drei Pfadwerten. L ist surjektiv (Fable W3); im straffen Fall bijektiv. Sei (w₀,w₁,w₂) die duale Spaltenbasis zu (v,v²,v⁴), also w₂=w/D_v. Setze

    X_i(t)=[w_i R_t(p_t)ᵀ], Y_i(t)=[w_i R_t(q_t)ᵀ].

Die beiden Gleichungen aX₀+a²X₁+a⁴X₂=0 und bX₀+b²X₁+b⁴X₂=L(e_t) ergeben (d=d_v, g=a²+ab+b²):

    X₀=(a²/d)L(e_t)+d X₂,
    X₁=(a/d)L(e_t)+g X₂.

Analog Y₀=(b²/d)L(e_t)+d Y₂, Y₁=(b/d)L(e_t)+g Y₂. Die Identität a b⁴+b a⁴=d g ist elementar. Hier R_t(p)=B_tᵀJe₀ und R_t(q)=B_tᵀJe₁.

Weil u∈U_B die Gleichungen Σ u_t R_t(p_t)=Σ u_t R_t(q_t)=0 erfüllt, ergibt Summation der vier Identitäten insbesondere

    L((a²/d)u)=[w₂(Σ d u R_t(p_t))ᵀ],
    L((a/d)u)=[w₂(Σ g u R_t(p_t))ᵀ],

und analog für b²,b. Daher

    **L((a/d)U_B+(b/d)U_B+(a²/d)U_B+(b²/d)U_B)
       ⊆ image(w₂⊗F^m → E/V₀).**               (V4)

Die Klassen müssen dafür nicht unabhängig sein. Mit σ₁=|Ω|−codim V₀ folgt für den Rang der vier Produkte auf Ω die obere Schranke m+σ₁ (oder m−dim(V₀∩(w₂⊗F^m))+σ₁). Die tatsächliche 79er-Probe hat Rang 8=4u_B; dass dies allgemein mindestens annähernd 4u_B sein muss, ist NICHT hergeleitet.

## 5. Bedingte Steigungs- und Sechzehner-Folgerungen [H/N/Ü]

Bei g=d=0 sind u=D=q=d_Ω=0; |Ω|=m+k und n=3k+e, n_c=n (übernommene erste Rahmenidentitäten). Aus ZR folgt

    **m≥11k+3e−u_B/2.**

Insbesondere bei u_B=2k: m≥10k+3e. Falls e≥k/3 ergibt dies m≥11k; falls e≥2k, m≥16k. Die binären 79er erfüllen die zweite Bedingung mit Gleichheit. KEINE unbedingte Annahme u_B=2k oder e≥2k.

**Ergänzung für straffe Verfahren mit unabhängigen A⊗B-Faktoren (insbesondere Minimalverfahren) und allgemeineren Pfadrelationen.** Definiere G_{P,c}, r_c und e_c wie Fables §4. Sei X′ der Spann aller rechten Ω-Werte, l=m−dim X′. Sei S_ext=⊕_{P,c}G_{P,c} (äußere direkte Summe), α:S_ext→V₀ die Endpunkttensorabbildung, β_map:S_ext→X′ die Summation, β=dim β_map(ker α). Die Ω-Pfadvektoren vor der Tensorabbildung liegen in ker β_map. Daher

    rank V_Ω ≤ dim α(ker β_map)
             = rank α − dim X′ + β
             ≤ (2m−k−3l)−(m−l)+β.

Die letzte Ungleichung benutzt den straffen Fall, da alle Ω-Klassen aus F³⊗X′ stammen, also V₀+F³⊗X′=E. Die Dimension der vollen Verfahrensrelationen auf Ω ist somit mindestens 2k+2l−β. Jede solche Relation z ist bei gemeinsamem G orthogonal zu nH: die beiden Auswertungen von p_i q_j h (=p_i G_j B_row0=q_j G_i B_row1) liefern dieselbe Matrix N(z), also n-Paarungen null. Folglich

    **m≥10k+3e+2l−β.**                       (P)

Für punktdirekte Farbspannen ist β=0 (α injektiv) und die Schranke m≥10k+3e+2l gilt UNABHÄNGIG von u_B. Dies ist eine neue globale Verstärkung des straffen Rahmens, keine Annahme k=1.

Zu β: in jeder Farbe ist β_map auf einer Hamming-Relation genau der konstante Anteil x₀. Die naive Schranke r_c−w_c≥2β_c wäre attraktiv, ist aber falsch. beta_negative.py liefert sieben paarweise disjunkte 2D-Räume in F₂⁶, r_c=11,w_c=6,β_c=3. Selbst alle 2.824 nichtnulligen rechten Teilräume bestehen die strikte minimale 21/11-Dichtebedingung der einzelnen Farbe. Also genügt die Einfarbgeometrie plus elementare Subraumdichte nicht für diesen Abzug; die Kopplung aller drei Farben ist wesentlich.

**Einordnung des bisherigen arithmetischen Randes:** Für das Tupel aus Nachtbericht III sind n=37221 und n_c≥34935, |Ω|≤125865 (dΩ≤d), k=12124. ZR erzwingt u_B≥30624, also mindestens 2,5258…k statt 2k. Damit fällt der gesamte dual gesättigte Rand, aber NICHT der freie Rand. Die fehlende obere Schranke auf u_B bzw. ein Ersatz für V4 mit quantitativer Ranguntergrenze ist jetzt genau beziffert.

## 6. Reproduktion und Gegenproben [N]

Eigenes F₆₄-Rangprogramm; 79er (übernommene s0.json, alle Brent-Koeffizienten nachgerechnet); 121er (nichtminimal, aus dem früheren Generator), 81er (Verlust der Minimalität durch Verdopplung eines Terms) und ein neuer absichtlich nichtminimaler 86er. Letzterer entsteht durch sieben Rang-zwei-Labels aus einem binären 3D-MRD-Unterraum (A-Spalten p und Multiplikation von p mit einem primitiven F₈-Element). Auf den 5 gemeinsamen Transportern wählt man die B-Faktoren linear in diesen A-Labels mit denselben Projektionen auf die freien G-Zeilen. Die Summe A⊗B über die sieben Labels ist null (alle linearen und quadratischen Momente verschwinden), alle sieben erhalten dasselbe C. Das volle Brent-Tensor bleibt unverändert. Damit bleiben gemeinsame Transporter erhalten, aber u_B steigt und die nH-Paarung mit U_B hat nun Rang 3. Dies widerlegt ausdrücklich eine unbedingte Orthogonalität allein aus gemeinsamem ersten Transporter für beliebige Verfahren.

| m,r | Ω | s_v | u_B | n,n_c | Paarungsrang | Rang vier multip. | u_B^* |
|---|---:|---:|---:|---|---:|---:|---:|
| 16,79 | 17 | 2 | 2 | 5,5 | 0 | 8 | 2 |
| 16,121 | 33 | 0 | 9 | 3,0 | 0 | 32 | 0 |
| 16,81 | 19 | 2 | 4 | 5,5 | 0 | 10 | 4 |
| 16,86 | 24 | 1 | 6 | 5,5 | 3 | 14 | 3 |

Zahlen am F₆₄-Spezialrahmen v in F₈ (keine Behauptung über generische s_v-Maxima). Vollständige Brent-Checks, Bitmutation als Gegenprobe, und die vier Klassenformeln an jeder Basisrichtung von U_B. beta_negative.py: explizite Gegenprobe zur punktweisen Rangabschätzung. POSIX run.sh vergleicht beide Referenzdateien, SHA256SUMS.

## 7. Nächster Angriff [V]

Haupthebel: eine obere Schranke für u_B oder eine quantitative Untergrenze für den Vier-Multiplikator-Rang in V4 aus tatsächlicher Minimalität und gekoppelter Farbgeometrie. Am Nacht-Rand sind nun >2,52k duale Ω-Kerndimensionen nötig, obwohl s′≥2k; also ist gerade die alte Annahme eines stets gesättigten zweiten Rahmens die falsche unbewiesene Abkürzung. Im straffen Fall bietet P einen unabhängigen Weg über den konstanten Anteil β der Punktrelationen. Die aus dem 79er bekannte Gleichheit u_B=2k bzw. β=0 muss mit echter Geometrie in der Breite erzwungen bzw. quantitativ ersetzt werden.

Keine neue unbedingte Steigung; 541341/110693 bleibt der bisherige Nachtwert (noch nicht fremd gegengelesen).
