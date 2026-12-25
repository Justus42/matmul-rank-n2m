Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H5 bei θ = 1: ein Fremdpunkt je Label

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

**Lesestand:** [efa0e60b341bf6d7ff3bd8dae3032b3a6c82a3c9](https://github.com/Justus42/matmul-rank-n2m/commit/efa0e60b341bf6d7ff3bd8dae3032b3a6c82a3c9), „Ablage: Karte der Werkzeuge, Dot-Bericht und neue Aufträge“. Erster Commit auf main mit `auftrag-chatgpt-14-3-h5-gleichpunktig.md`; im Commit-Diff added, beim ersten Elterncommit c59b5fe5b70a3ffa8d7e739776fc623a0f23bfb0 ist die Datei nicht vorhanden (HTTP 404). Nur gelesen, keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz E: Je Farbe und nichtnulliger Labelklasse mit einfachem Vertreter am nativen Punkt P sind höchstens zwei einfache Punktorte möglich, P und höchstens ein Fremdpunkt.** | hergeleitet, lokal nachgerechnet | binäre, diagonale Auswertung, dim K=2, Normalenrang 12, Σdim D_c=28, dim D_c≤12 in der betrachteten Farbe, f₁≤1, 18 Ω |
| Volle Vergleichsrelation kostet u_c≥11; zwei volle Vergleiche mit gleicher Koeffizientenrichtung kosten κ_c≥2, mit verschiedenen Richtungen bereits u_c>12. | hergeleitet | gleicher nativer Punkt, zwei verschiedene Fremdpunkte; keine Annahme der Rechtsdirektheit |
| Billige Vergleiche: gleiche Kerngerade verletzt f₁≤1; verschiedene Kerngeraden erzwingen Direktheit der Farbhüllen und O≤16. | hergeleitet, nachgerechnet | unter Satz A und B, die Null-α-Hebung wird mitgeführt |
| **(1,1,1), θ=1, P=Q_c: alle 848 Restmasken ausgeschlossen.** | hergeleitet, nachgerechnet | 1.928 Zweige, kein überlebender; beide Farbreihenfolgen |
| Auch das frühere Register mit 1.468 Zeilen wird direkt geleert. | nachgerechnet | 3.264 Zweige; vorherige lokale Masken-DP und der Zwei-Label-Fremdvergleich aus H5-θ1 §§4.2–4.3 nicht benötigt |
| Mit dem Ausschluss von (0,1,1) und den verschiedenpunktigen Fällen aus den Vorberichten bleibt bei H5, θ=1 kein Teilfall. | hergeleitet unter übernommenen Eingängen | keine Behauptung über θ=2,3 oder H6; Gegenlesung der H5-Kette steht aus |

**Kern:** Es ist nicht erforderlich, (S*) um drei gekoppelte Labelspalten zu erweitern. Ein stärkeres örtliches Ausschlusslemma verhindert bereits, dass eine einzige Klasse an drei Punkten einfach ist. Der kurze Endtest verwendet weiterhin die echte Zusatz-Ω und den gemeinsamen Klassenraum. Der Hyperebenenpreis aus Opus' Karte ist hier nicht nötig; der Punktpreis B wird nur im scharfen Kerndimensionsfall eingesetzt.

## 1. Eingänge, nicht neu gegengelesen

**Übernommen.** Pfade ohne weiteres Präfix in `erkundung/char2-allgemein/`.

- `chatgpt-14-3-h5.md` (H5) §§1–3, 4, 6: (IH₁₄), Lemma S, insbesondere f₁≤1 und f₂≤3. A=F₂³, X=F₂¹⁴, E=A⊗X, K=ker ℰ. Bei θ=1 ist ℰ:X→A⊗M binär, surjektiv, dim M=4, dim K=2. Die Ausrichtung gilt sowohl für die reinen Punktpfade als auch die einfachen nichtreinen Vertreter. Die Herleitung dieser Binarität aus den generischen Eingängen wird hier nicht erneut durchgeführt.
- H5 §1, §6: β=24, B=⊕B_c (reine Pfade), B^E=ΣB_c direkt in E; β_c=dim B_c, W_c rechter Spann von B_c, w_c=dim W_c, Ŵ_c rechter Spann von D_c, t_c=dim(Ŵ_c/W_c). Bei u=1 genau 18 Ω; drei Defektbits (a₀,a₁,b); ein Dreierpaket mit Punkt P und Referenz-Ω mit Punkten Q=(Q₀,Q₁,Q₂)=(1,2,3). P=Q_c in der Kollisionsfarbe c. Die beiden Farbfolgen e=(1,0,2),(1,2,0), P=1, erfassen alle Lagen. Die lokale Bezeichnung e_c=0,1,2 kennzeichnet, ob das Zusatzlabel rein, gleich dem Paketlabel oder unabhängig ist; sie ist nicht der Profilparameter e. dim D_c=β_c+δ_c mit δ_c=1+[e_c=2]. Σdim D_c=28. Aus der maximalen Wahl der reinen Paarbasis bzw. inaktiven Ω folgt die Unabhängigkeit der Defektbits der aktiven Ω an jeder festen linken Matrix (H5 §1). Das Register aus H5 §6 ist vollständig als notwendiges Register, nicht als Liste vorhandener Konfigurationen, übernommen.
- H5 §1, §3: Σ_c W_c=X. Der gruppennullige Relationscode der inaktiven Ω hat Mindestgewicht mindestens neun (Satz D, unter K4 und f₁≤1). Dieser Eingang ist in der H5-Kette noch nicht gegengelesen.
- `chatgpt-14-3-acht.md` §§2–3 (A,B), `opus-14-3-normalen.md` §§1–2 (A*, B′, I): Die Normalen n(p,q)⊗α sämtlicher Ω spannen A*⊗M (Rang zwölf). Die drei Rechten einer Ω mit linken Punkten (p,q,p+q) haben gemeinsame Auswertung p⊗α, q⊗α, (p+q)⊗α. Satz A* gibt Σ_c U_c=S⊗M, wobei S der symmetrische Invariantenraum in A⊗A (dim 6) und U_c=(id_A⊗ℰ)(D_c) ist. Gleichheit Σ_c dim U_c=24 bedeutet farbweise Direktheit. B' braucht nur diese Farbdirektheit. `opus-gegenlesung-dot-143.md` ist dafür gelesen; die Unterscheidung zwischen voller Direktheit der Punktstücke und Direktheit der Farbhüllen wird beachtet.
- `opus-14-3-theta.md` §3 (Lemma H, billige Relation), `chatgpt-14-3-h5-theta-eins.md` (H5-T1) §§2,4.1 (reiner Relationspreis, κ₀≤11); unten werden die für E tragenden lokalen Schlüsse erneut ausgerechnet und hergeleitet.
- `erkundung/moonshots/claude/opus-kartierung-allgemein.md` §4: Vorschlag, den Hyperebenenpreis am Doppelrollenpunkt P auszunutzen. Das Werkzeug ist hier kein zusätzlicher Eingang, weil Satz E bereits aus dem normalen Punktpreis und den Vergleichsrelationen folgt.

**Nachgerechnet.** Das Eingangsregister `chatgpt-14-3-h5-theta-eins/ref/rest-foreign.jsonl` enthält 848 Zeilen, das frühere `chatgpt-14-3-h5/ref/uone-theta1.jsonl` 1.468. Beide wurden vom genannten Commit gelesen und byteweise mit den eigenen Vorberichtsregistern verglichen. In beiden Registern gilt für alle Farben

    β_c − w_c ∈ {0,1},    β_c+δ_c ≤ 12.

Die neue Herleitung benutzt weder R₂(14) noch eine Annahme, dass die beiden nativen Labelrichtungen in K liegen.

## 2. Die Normalen- und Kernpreise für Satz E

### 2.1 Elementare Normalengrenze

**Hergeleitet.** Für eine Farbe c setze

    M_{c,R} = { α∈M : es existiert x mit R⊗x∈D_c, ℰ(x)=R⊗α },
    u_c=dim U_c,       κ_c=dim(D_c∩(A⊗K)),
    s_c=dim ⋂_{R≠0} M_{c,R}.

Hier ist D_c selbst durch einfache ausgerichtete Vertreter erzeugt, also U_c=Σ_R R²⊗M_{c,R}, wobei R²=R⊗R im Tensorraum (nicht im symmetrischen Quotienten). Die sieben R² haben genau eine Relation, ihre Gesamtsumme. Folglich

    u_c = Σ_R dim M_{c,R} − s_c.                         (1)

Alle Normalen der wirklichen Ω mit Punkt R in Farbe c liegen in R^⊥⊗M_{c,R}. Daher gilt mit ihrem vollen Normalenrang zwölf

    12 ≤ 2 Σ_R dim M_{c,R}.                              (2)

Wenn u_c≤5, dann s_c=0, denn jede gemeinsame Nichtnullrichtung liefert S⊗⟨α⟩ in U_c, Rang sechs. (1) und (2) widersprechen u_c≤5. Also u_c≥6. Die gleiche Überlegung nach Quotient M/N gilt mit den Bildern der Punktkoeffizienten M_{c,R} in M/N: Der gesamte Normalenspann projiziert auf den vollen A*⊗(M/N). Diese Aussage setzt nicht voraus, dass alle einfachen Vertreter des quotientierten Raums aus wirklichen Ω kommen; wir verwenden nur die projizierten ursprünglichen Punktstücke.

**Hergeleitet. Volle-Richtungs-Preis.** Enthält U_c den Raum S⊗⟨α⟩, α≠0, so hat sein Bild in S⊗(M/⟨α⟩) Rang u_c−6. Hätte dieses Bild Rang höchstens vier, hätten seine sieben Punktkoeffizienten keinen gemeinsamen Nichtnullvektor (der wieder Rang sechs erzwänge). Wie in (1), (2) könnte der projizierte Normalenspann höchstens acht Dimensionen haben. Er muss aber Rang neun haben. Somit

    S⊗⟨α⟩ ⊂ U_c, α≠0  ⇒  u_c≥11.                    (3)

Das ist der hier benötigte Normalenpreis mit kurzer eigener Herleitung.

**Hergeleitet. Zwei volle Richtungen.** Enthält U_c sowohl S⊗⟨α⟩ als auch S⊗⟨α′⟩ für α≠α′ beide nichtnull, so enthält es S⊗N, N=⟨α,α′⟩, Rang zwölf. Im Fall u_c≤12 wäre U_c genau S⊗N und jede wirkliche Ω hätte α_ω∈N (ein einzelnes R²⊗α_ω kann sonst nicht in S⊗N liegen). Die Normalen hätten Rang höchstens sechs, nicht zwölf. Daher u_c>12. Das schwächere, hier ausreichende strikte „>12“ benötigt nicht den 15er-Preis des Vorberichts.

### 2.2 Der gesättigte Farbkern schließt 18 Ω aus

**Hergeleitet aus A*, B′, I.** Rang-Nullität gibt dim D_c=u_c+κ_c. Weil Σdim D_c=28 und Σu_c≥24 gilt

    Σ_c κ_c ≤ 4.                                         (4)

Falls eine einzige Farbe κ_c≥4 hat, so gilt Gleichheit, die zwei anderen Farbkerne sind null und Σu_c=24. Da die drei U_c zusammen S⊗M erzeugen, sind sie in direkter Summe.

An jeder festen linken Matrix (p,q) ist in diesem Fall die Abbildung der tatsächlich gewählten Ω-Rechten auf ihre gemeinsamen α-Werte injektiv auf deren Spann: Eine Linearkombination mit α-Summe null hat alle drei Endpunktrechte in K. In den zwei Farben mit Kern null muss der jeweilige Endpunkttensor null sein; ihre linken Punkte sind nichtnull, also sind zwei Rechte null. Die dritte ist ihre Summe und ebenfalls null. Die Linearkombination der ursprünglichen Produkte mit derselben linken Matrix wäre null, gegen die Unabhängigkeit der Basisprodukte. Folglich ist O=Σ_{p≠q}dim Z_{p,q}≥18, wobei Z_{p,q} der Spann der α der wirklichen Ω bei (p,q) ist.

B′ gibt unter der Farbdirektheit

    O ≤ 2 min_c (u_c+s_c).                               (5)

Zur Geltung von (5): Eine Nullrelation der Normalen an einem festen p gibt nach n↦p⊗q+q⊗p die Summe dreier farbweiser symmetrischer Tensoren (p², q², (p+q)²). Farbdirektheit macht den mittleren Farbanteil null. Es kommen in ihm nur sechs verschiedene q vor; die sechs q² sind unabhängig. Damit ist die Abbildung der einzelnen Z_{p,q} auf p^⊥⊗M_{0,p} injektiv. Summation über p und Farbenvertauschung gibt (5).

Sind alle s_c=0, so liefert Σu_c=24 den Wert O≤16. Ist ein s_c>0, hat jene Farbe nach (3) u_c≥11. Wegen u_d≥6 können zwei solche Farben nicht vorkommen; die beiden anderen haben s=0 und Summe ihrer u höchstens 13, also min u≤6. Dann O≤12. In jedem Fall 18≤O≤16 ist unmöglich.

**Folgerung.** Kein Farbkanal kann κ_c≥4 besitzen. Es wird nicht angenommen, dass vor Erreichen von κ_c=4 die Farbhüllen direkt sind; die Null-α-Injektivität wird erst in dieser Gleichheitslage eingesetzt.

## 3. Satz E: ein Fremdpunkt je Label

### 3.1 Vergleich zweier einfacher Vertreter

**Hergeleitet.** Sei in einer beliebigen der drei Farben ein nichtnulliges Label λ∈D_c/B_c am nativen Punkt P einfach, also dargestellt durch P⊗v. Das Label kann z.B. das Paketlabel in einer einfachen Farbe oder eines der beiden einzelnen nativen Label in einer Doppelfarbe sein. Angenommen, es ist auch an R≠P einfach. Dann liegt die Summe des P- und R-Vertreters in B_c. Schreibe diese Summe als Summe der reinen Punktpfade, gruppiere nach den sieben Punkten und ziehe die reinen Anteile an P und R in deren Vertreter hinein. Man erhält

    Σ_{T≠0} T⊗x_T=0,
    T⊗x_T∈B_c für T∉{P,R},
    [P⊗x_P]=[R⊗x_R]=λ≠0 in D_c/B_c.                    (6)

Alle sieben Terme sind ausgerichtet: ℰ(x_T)=T⊗a_T. Durch id⊗ℰ ergibt sich Σ_T T²⊗a_T=0. Weil die Gesamtsumme der R² die einzige Relation ist, sind alle a_T gleich einem a∈M.

- **Voll:** a≠0. Jeder der sieben Terme ist nichtnull, fünf sind rein. U_c enthält alle T²⊗a, mithin S⊗⟨a⟩. Nach (3) u_c≥11.
- **Billig:** a=0, alle x_T∈K. Lemma H aus theta §3 klassifiziert nach dem Rang der affinen Abbildung die Möglichkeiten. Zur unabhängigen Kontrolle: Der Kernel von Σ_T T⊗x_T auf K⁷ hat Dimension 14−6=8. Die Einschränkungen aller affinen Abbildungen A→K liefern 2⁸ verschiedene Lösungen, weil Σ_T T=0 und Σ_T T_iT=0. Die nichtnulligen reinen Werte müssen wegen f₁≤1 verschieden sein. Außerdem x_P,x_R≠0, da λ≠0. Die vollständige Tafel in `local_check.py` ergibt über alle 21 ungeordneten Punktpaare exakt:

| Billiger Typ | Zahl | Kernpreis |
|---|---:|---:|
| kollinear: x_P=x_R=k≠0, einziger reiner Pfad (P+R)⊗k | 63 | κ_c≥2 |
| Rang zwei: x_P≠x_R, drei reine Werte K∖0 | 504 | κ_c≥4 |

Für kollinear liegen also ⟨P,R⟩⊗k in D_c∩(A⊗K); für Rang zwei haben die fünf Terme zusammen Rang vier. Die Rang-zwei-Variante fällt nach §2.2 bereits einzeln.

### 3.2 Zwei Fremdpunkte in derselben Labelklasse

**Hergeleitet. Satz E.** Unter den Eingängen in §1 (binäre Diagonalform, Normalenrang zwölf, dim K=2, Σdim D_c=28, f₁≤1, 18 Ω) gilt: In jeder Farbe mit dim D_c≤12 hat ein nichtnulliges Label mit einfachem Vertreter an P **höchstens zwei** einfache Punktorte. Es kann höchstens einen Fremdpunkt R≠P haben.

**Herleitung.** Angenommen, das Label ist an zwei verschiedenen Fremdpunkten R,S einfach. Führe für (P,R) und (P,S) je einen Vergleich (6) aus. Die gruppierten P-Vertreter müssen nicht gleich sein; sie sind beide Repräsentanten desselben nichtnulligen Labels modulo B_c. Die folgende Unterscheidung deckt alle Auswahlen von Vergleichsrelationen ab:

1. **Beide billig.** Rang zwei fällt nach §2.2. Für zwei kollineare Vergleiche seien k,k′ die Kerngeraden. Ist k=k′, so liegen die beiden reinen Pfade (P+R)⊗k und (P+S)⊗k in derselben Farbe, mit verschiedenen Nichtnullpunkten. Das verletzt f₁≤1. Ist k≠k′, so sind die beiden Räume ⟨P,R⟩⊗k und ⟨P,S⟩⊗k′ direkt, da die beiden k unabhängig sind. Also κ_c≥4, wieder §2.2.

2. **Einer voll, einer billig.** Der volle Vergleich liefert u_c≥11, der billige wenigstens κ_c≥2. dim D_c=u_c+κ_c≥13>12.

3. **Beide voll, verschiedene gemeinsame a.** Dann U_c⊃S⊗⟨a,a′⟩ mit dim⟨a,a′⟩=2. §2.1 zeigt u_c>12.

4. **Beide voll, gleiches a.** Am Punkt R hat die erste Relation einen nichtreinen Vertreter R⊗x_R der Klasse λ, die zweite aber einen reinen Vertreter R⊗x′_R in B_c, denn R∉{P,S}. Beide haben Bild R²⊗a. Ihre Summe ist ein einfacher Nichtnulltensor R⊗k_R über K, denn die Labelklasse dieser Summe ist λ≠0. Ebenso erhält man am Punkt S einen Nichtnulltensor S⊗k_S über K durch Vertauschung der beiden Relationen. Beide liegen in D_c∩(A⊗K) und sind unabhängig wegen R≠S. Damit κ_c≥2. Schon eine volle Relation gibt u_c≥11. Wieder dim D_c≥13.

Alle Fälle widersprechen den Eingängen. Damit folgt E. ∎

**Nachgerechnet.** `local_check.py` zählt alle 4⁷ Kerntupel, vergleicht den Relationskern mit seinen 256 affinen Lösungen und kontrolliert die 63/504 Klassifikationsfälle inklusive der rohen Tensorränge. Für die Kombination zweier kollinearer Vergleiche an einem gemeinsamen nativen Punkt: 315 Fälle gleicher k, in denen f₁ verletzt wäre, und 630 Fälle verschiedener k, in denen der Kerntensorrang vier ist. Für die beiden Nichtnull-K-Differenzen im gleich-a-vollen Fall ergeben alle 945 Punkt-/Kerndaten Rang zwei. Die vollständige Auszählung dient als Prüfer der kleinen lokalen Schritte; die Anwendung von A/B und der Dimensionsschluss sind die vorstehende Herleitung.

**Abgrenzung.** Das Lemma liefert nicht eine gemeinsame Kerngerade aller Label und nicht die Direktheit aller reinen Rechtsräume. Insbesondere zählt es nicht die verschiedenen Label einer Farbe zusammen. Anders als H5-T1 §4.3 vergleicht E jeweils zwei Fremdpunkte **derselben** Klasse. Die beiden Aussagen sind unabhängig als Filter einsetzbar; E allein reicht unten zusammen mit der Einzelfarbenbedingung und dem Neunerpreis.

## 4. Der genaue Eingang zum letzten Registertest

### 4.1 Sieben aktive Ω, kein einfaches Mischlabel

**Übernommen und kurz rekonstruiert.** H5-T1 §2: Für eine volle reine Punktrelation (6) mit λ=0 sind alle sieben Terme rein. Mit der gemeinsamen Bildrichtung a≠0 schreiben wir nach einer linearen Sektion x_T=j(T⊗a)+k_T. Die Restgleichung Σ_T T⊗k_T=0 hat genau die 256 affinen Lösungen aus §3.1. Die sieben rechten Werte haben daher Spann höchstens vier. Der Tensorenspann hat Rang sechs (nach Projektion auf die Fano-Quadrate und wegen der Summenrelation), so dass sechs reine Basisvektoren mit höchstens vier rechten Dimensionen vorliegen. Ergänzung zur reinen Basis gibt β_c−w_c≥2. Für a=0 ist wegen f₁≤1 eine nichtnullige reine Punktrelation unmöglich: die Nichtnull-k müssten verschieden sein, also höchstens drei; die einzige mögliche Dreierverteilung k₁,k₂,k₁+k₂ verlangt nach Koeffizientenvergleich drei gleiche Punkte. Da beide Register β_c−w_c≤1 haben, ist somit Σ_{c,R}dim W_{c,R}=β=24.

**Hergeleitet aus Satz D und H5 §1.** Für die κ₀ inaktiven Ω bilde die lineare Abbildung von F₂^{κ₀} in die äußere Summe der reinen Punkt-Rechtsräume, indem jeweils die rechten Werte in jeder Farb-Punkt-Gruppe summiert werden. Nach Summation der Punktgruppen je Farbe liegen die so erhaltenen drei Werte in

    ker(W₀⊕W₁⊕W₂ → X),              dim = Σ_c w_c−14,

denn die drei Rechte jedes Ω summieren sich zu null und ΣW_c=X. Der zusätzliche Kern der drei Gruppensummationen hat Dimension 24−Σw_c. Also hat das Bild Rang höchstens 10. Der gruppennullige Code hat Dimension b≥κ₀−10. Wäre κ₀≥12, wäre b≥2. Mit Satz D (Mindestgewicht neun) gibt Griesmer κ₀≥9+5+(b−2)=b+12, im Widerspruch zu κ₀≤b+10. Folglich κ₀≤11 und mindestens sieben der 18 Ω sind aktiv.

**Hergeleitet (Einzelfarbenbedingung).** Bei e=(1,0,2) lautet das Labeltripel zu den Bits (a₀,a₁,b), a₂=a₀+a₁,

    (a₀+b, a₁, a₂+2b),

wobei in der Doppelfarbe a₂ und b zwei unabhängige Bits sind. Der Defekt a₀=b=1,a₁=0 hat allein das Mischlabel 3 in der Doppelfarbe. Wäre dieses Label irgendwo einfach, könnte man die reinen Anteile der anderen Farben abziehen und bekäme aus V einen einfarbigen einfachen, also reinen Pfad, der das Nichtnulllabel trägt. Widerspruch zur Definition von B. Das gilt auch für den anderen e-Typ nach Farbenwechsel: Dort liefert der eindeutig bestimmte Einzelfarbdefekt dieselbe Mischklasse. Daher sind alle Schlüssel mit Label 3 in der Doppelfarbe verboten, nicht nur der Einzelfarbschlüssel selber. Diese Beobachtung aus H5-T1 §4.2 wird auch beim direkten Lauf auf 1.468 Urzeilen benutzt.

### 4.2 Die noch notwendigen Kapazitäts- und Querausgabebedingungen

**Übernommen, mit der folgenden Rechnung erneut implementiert.** Aus H5 §1 und H5-T1 §4: Jedes aktive tatsächliche Ω wählt einen Schlüssel (p,q,p+q;a), a=a₀+2a₁+4b, p≠q, beide nichtnull. Der echte Referenzschlüssel Q=(1,2,3), a=4 bleibt zwingend. Für jede feste linke Matrix sind die aktiven Defektbits einer maximalen Paarbasis unabhängig. Ist K_m eine verbleibende Schlüsselmenge, so ist

    cap(K_m) = Σ_{(p,q)} rank_F₂ { a : (p,q,p+q;a)∈K_m } ≥7.        (7)

Für jeden vorhandenen Schlüssel werden die Klassenrepräsentanten (H5 §1) im Quotienten Ŵ_c/W_c ausgerechnet. Bezeichne die nativen rechten Labelwerte modulo W_c durch r_c und z_c und den rechten Wert des Schlüssels durch v_c. In der Kollisionsfarbe z_c=r_c modulo W_c, in der einfachen reinen Zusatzfarbe z_c=0. In der Doppelfarbe benutzen wir beide Spalten der Normform ts des Registers (sie können dort auch im Rechtsquotienten abhängig sein). Der Tensor des rechten Quotienten am Punkt L_c ist zwingend

    L_c⊗v_c = a_c P⊗r_c + b Q_c⊗z_c.

Die transversal korrigierten Ausgaben plus die Referenzkoordinate b lauten

    n₀ = q⊗v₀       + a₁ P⊗r₀ + b Q₁⊗z₀,
    n₁ = p⊗v₁       + a₀ P⊗r₁ + b Q₀⊗z₁,
    n₂ = q⊗v₂       + a₁ P⊗r₂ + b Q₁⊗z₂,
    N_c = (n_c,b).                                             (8)

Die 18 Ω-Klassen müssen den 18-dimensionalen Klassenraum (E/E₀ und b, dim E₀=25) gemeinsam erzeugen. Innerhalb A⊗W_c modulo B_c können höchstens 3w_c−β_c Dimensionen liegen. Also muss für jede Farbe c gelten

    rank span{ N_c : Schlüssel in K_m } ≥ max(0,18+β_c−3w_c).   (9)

Für inaktive Schlüssel ist der transversale Wert null. Damit ist (9) auch bei t_c=0 und bei abhängigen rechten Labelwerten korrekt. Wir verwenden keinen Rang lediglich der nativen Labelbits, sondern den vollen korrigierten Tensor plus b. Insbesondere wird die Zusatz-Ω nicht als vom Rest frei wählbare Richtung behandelt.

### 4.3 Der endliche Ausschluss

**Hergeleitet.** Jedes Label 1 (Paket) hat den nativen Punkt P in seiner Farbe, Label 2 (nur Doppelfarbe) den nativen Q_c. Beide besitzen einen wirklichen einfachen Vertreter, nicht bloß eine mögliche Maskenstelle. Wegen E gibt es pro Farbe und pro Nichtnulllabel höchstens einen anderen Punkt. Alle 848 bzw. 1.468 Zeilen erfüllen dim D_c≤12; kein Fall wird wegen einer vermuteten stärkeren Dimensionsgrenze entfernt.

Der Hauptprüfer geht für jedes nichtnullige Label über die in der gegebenen Maske vorkommenden Fremdpunkte. Wenn mehr als einer vorhanden ist, lässt er jeweils genau einen zu und entfernt die Schlüssel an den übrigen. Wenn kein tatsächlicher Fremdpunkt vorkommt, ist seine Schlüsselmenge in jeder dieser Alternativen enthalten. Wenn nur einer vorkommt, bleibt die ganze Maskenstelle erlaubt; wir verlangen nicht, dass die tatsächliche Basis sie nutzt. Über die Farben und Label wird das kartesische Produkt der Alternativen durchlaufen. Jede wirkliche Schlüsselauswahl liegt daher in wenigstens einer der verbleibenden Masken. Die Filter (7), (9) und die Referenzanwesenheit sind monoton unter Vergrößerung der Schlüsselmenge. Wenn bereits jede dieser Obermengen versagt, gibt es keine tatsächliche Schlüsselauswahl.

**Nachgerechnet (zwei vollständige Läufe).**

| Register | Eingangszeilen | Alternativen | an (7) gescheitert | zusätzlich an (9) gescheitert | ohne Referenz | verbleibend |
|---|---:|---:|---:|---:|---:|---:|
| H5-T1 `rest-foreign.jsonl` | 848 | 1.928 | 984 | 944 | 0 | **0** |
| H5 `uone-theta1.jsonl` | 1.468 | 3.264 | 2.272 | 992 | 0 | **0** |

Die 16 Zeilen mit beiden einfachen Farben β=w=7 und großer Doppelfarbe β=10, w=9 (± Farbreihenfolge) aus dem Auftrag sind enthalten. Beide t-Lagen fallen. Jede Zeile beider Register wurde einzeln durchlaufen. Das vollständige Typenregister, die exakten Rang- und Kapazitätszahlen stehen in `ref/filter.txt`; die zwei leeren Restdateien enthalten bewusst keine Zeilen.

**Nachgerechnet, unabhängiger zweiter Test.** Ohne dieselbe Alternativenrekursion: `independent.py` baut einen Konfliktgraphen auf den erlaubten Schlüsseln. Zwei Schlüssel kollidieren, wenn sie in einer Farbe dasselbe Nichtnulllabel an zwei verschiedenen Fremdpunkten tragen. Jede wirkliche Menge aktiver Schlüssel ist eine Clique des Kompatibilitätsgraphen und liegt in einer maximalen Clique. Alle maximalen Cliquen werden mit der Bron–Kerbosch-Rekursion vollständig erzeugt. Die Querspalten werden aus den 3×2-Tensormatrizen und nicht durch die Bit-Tensorfunktion des ersten Programms berechnet; ihr Rang sowie die Kapazitätsränge stammen aus einer eigenen Zeilenelimination. Die Maximalcliquenzahlen und die Rangfilterzahlen stimmen in beiden Registern mit der ersten Auszählung überein. Kein Zufallsfilter, keine Annahme einer symmetrischen Lösung.

**Hergeleitet.** E, die sieben aktiven Ω und die notwendigen Korrekturbedingungen sind mit jeder Registerzeile unverträglich. Der gleichpunktige Fall (1,1,1), θ=1 ist unter den übernommenen Eingängen ausgeschlossen. Es ist nicht nur eine kürzere Restliste entstanden. Der direkte Lauf auf das ursprüngliche 1.468er-Register macht die vorherige lokale DP und die Bedingung „höchstens eines von zwei Doppellabeln hat einen Fremdpunkt“ für diesen Ausschluss entbehrlich. Der reiner-Relationspreis und Satz D bleiben nötig.

## 5. Gegenproben und Reproduktion

**Nachgerechnet.** Positivkontrolle im rohen K-Modell: Sei P=1 und R=2, k=1 in der Kernebene. Setze B_c=⟨3⊗k⟩, D_c=⟨3⊗k,1⊗k⟩. Der Nichtnullkoset von 1⊗k hat genau die beiden einfachen Punktorte 1 und 2. Dies ist ein legitimes lokales Modell des kollinearen Vergleichs, kein vollständiger Brent-Lift. Der Preis schließt also nicht bereits einen Fremdpunkt generell aus.

Zwei absichtlich falsche Ausschlussversuche:

1. Ohne E, bei ansonsten gleichen Tests, bleiben alle 848 Zeilen des engeren Registers. Das Programm erkennt die falsche Ausschlussforderung und endet mit Code 7.
2. Mit E, aber ohne den Querrang (9), bleiben 944 Alternativen aus 440 Eingangszeilen. Auch diese falsche Ausschlussforderung wird mit Code 7 erkannt. Das zeigt, warum E mit der gemeinsamen Korrektur (8) und nicht nur mit der Anzahl aktiver Stellen zusammenwirkt.

`run.sh` (POSIX, Python-Standardbibliothek und sha256sum) prüft die Eingabeprüfsummen, berechnet die lokalen Tafelwerte, beide vollständigen Registertests und beide Negativläufe. Es vergleicht alle Ausgaben mit den beigelegten Referenzen, einschließlich der leeren Restregister. Das positive Ein-Fremdpunkt-Beispiel und der Rang-vier-Kernpreis werden im lokalen Prüfer mit Assertions kontrolliert.

**Nachgerechnet (voller Lauf).** Aus /tmp auf zwei Kernen mit `taskset -c 0,1 env PYTHONSAFEPATH=1 sh /absoluter/Pfad/run.sh`: 3,568 Sekunden, Rückgabecode 0. Schlusszeile „All reference comparisons and all counterprobes passed.“ Keine Lean-Ausführung. Keine Fremdmodell-Anfragen oder Subagenten. Das ZIP enthält Quelltexte, die zwei eigenen notwendigen Eingaberegister, Referenzen und Prüfsummen der gelesenen Repo-Dateien; keine Kopie von CLAUDE.md oder fremder Berichte.

**Übernommen / Geltungsgrenze.** Der Ausschluss des anderen θ=1-Tupels (0,1,1) aus H5-T1 §§2–3 und des verschiedenpunktigen Anteils aus H5 §6 wurde in diesem Auftrag nicht erneut geprüft. Die H5-Eingänge, insbesondere die θ=1-Binarität und der Neunerpreis D, bleiben Gegenstände der Gegenlesung. Unter ihnen hat H5 bei θ=1 nun keinen Rest. θ=2 und θ=3 werden hier nicht bearbeitet.
