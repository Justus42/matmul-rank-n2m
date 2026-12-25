Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H3a: der äußere Punktpreis trotz zweier überschüssiger Farbdimensionen

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026. Nur gelesen; keine Änderung am Repo.

Lesestand: [9d63b74e88052b69c11948dcf9531f844f3a6c16](https://github.com/Justus42/matmul-rank-n2m/commit/9d63b74e88052b69c11948dcf9531f844f3a6c16), Merge #2078. Erster Commit auf der ersten Elternlinie von `main` mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-ueberschuss.md`: an diesem Ref vorhanden, an der vorherigen main-Basis `dfb89bbc08437533ff868b959ab0baf601c2899d` HTTP 404. Auftrag und die relevanten Abschnitte der im Prüfer mitgelieferten Textquellen an diesem Ref gelesen; ihre Blob-Hashes stimmen mit den heruntergeladenen Dateien überein.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **H3a, kollineare Paketkollision: ausgeschlossen.** Der reine Innenkern erzwingt i=9; der äußere Punktpreis gibt κ_out≤9. Ergänzungskosten höchstens 34<35. | hergeleitet, lokale Identitäten und Arithmetik nachgerechnet | IH₁₄, π′=4, (u,dΩ,qΩ)=(0,1,1), θ=1, alle aktiven Ω in L |
| **H3a, volle Paketkollision, i=9: ausgeschlossen.** Dieselbe Zählung, ohne Annahme an Σκ. | hergeleitet | gleicher Zweig |
| **H3a, volle Paketkollision, i=8: ausgeschlossen.** Der volle Fano-Umlauf erzwingt einen einzigen zusätzlichen Innenvektor, mit nichtnulligem Φ-Bild, aber Diagonale null. Dadurch κ_out≤8. Keine inaktiven Ω innen und höchstens sechs aktive Ω innen. 8+6<17. | hergeleitet, lokale Identitäten und Klassenbelegung nachgerechnet | gleicher Zweig, auch ε=1 |
| **Neues Werkzeug (Punktpreis C):** Wenn die äußeren Rechtsspannen farbweise direkt sind und der gemeinsame Diagonalkern in der Innenhülle höchstens eine Dimension hat, unter der in Satz C präzisierten Zusatzbedingung, so κ_out≤i. | hergeleitet, endliche lokale Tests | Kernebene K=F₂²; Paketgerade L, gemeinsames α; keine Direktheit der U_c erforderlich |
| H4, h=4: i=9 fällt ebenfalls, sofern alle aktiven Ω in L. Für i=8 weitere Bedingungen nötig. | hergeleitet unter den Eingängen von h3 §4.1 | θ=2; nur der bezeichnete Unterfall, keine neue H4-Gesamttafel |

**Kern:** Man muss nicht die 24-dimensionale Bildhülle straffen. Stattdessen misst man den Punktpreis in der ursprünglichen binären Breite, und zwar nur für Ω, deren linke Ebene die Paketgerade verlässt. Ihre inneren Endpunktsrechten müssen innerhalb jedes Farb-Punkt-Stücks unabhängig sein. Die Kernebene K und f₁≤1 verhindern, dass die einzige mögliche überschüssige Innenrichtung eine Relation zwischen diesen Endpunktsrechten trägt. Bei der vollen Kollision ist sogar das Bild jener überschüssigen Richtung bekannt. Die übrigen sechs inneren Ω-Schlüssel zählen wir anschließend ohne Auswertungsinjektivität.

## 1. Eingänge, Notation und Reichweite

**Übernommen.** Alle Pfade in diesem Abschnitt unter `erkundung/char2-allgemein/`, soweit nicht anders angegeben. Die folgenden Resultate sind Eingänge, keine erneute Gegenlesung der gesamten 14.3-Kette.

1. `opus-14-3-kappa.md` §1 E0–E2, E5–E7, E9; §§2.1–2.3: IH₁₄, Produkt- und Pfadspannen, binäre Auswertung ℰ, Kernebene, gemeinsames α, volle Normalen, Paketgerade, äußere reine Rechten spannen X, i/o-Zählung. Insbesondere f₁≤1 aus Lemma S und IH₁₄. Den bereits korrigierten Wert (8,15) ausdrücklich mitnehmen.
2. `opus-14-3-h3.md` §§1–2: genau 17 Ω, β=23, zwei Dreierpakete, θ=1, δ=(1,2,2), Ergänzungslemma gegen R₂(⟨2,2,10⟩)≥35 (dort E5). H3a bedeutet: alle aktiven Ω links in der Paketgeraden L. Bei θ=1 sind alle aktiven Rechten in K_f. Die nach dem Ergänzungstest verbliebenen Unterfälle (κ_out≥10 bei ε=0, und bei ε=1 der in h3 §2.3 beschriebene Rest κ_out+q≥10 nach der verfeinerten Wegnahme q) werden hier nicht über eine vorausgesetzte Schranke für κ₀ reduziert.
3. `opus-14-3-theta.md` §§2–3, §5; `opus-14-3-theta-zwei.md` §§3–5: β_c≥6 und Klassifikation der billigen Kollisionen aus Lemma H; im kollinearen Fall ein reiner Pfad über K am Summenpunkt der beiden Endpunkte, im Rang-zwei-Fall dim(D_c∩(A⊗K))≥4. Preis einer vollen Farbe dim U_c≥11. Zwei unabhängige volle Koeffizienten in einer Farbe geben dim U_c≥15 (die Quotientenfassung des Normalenpreises).
4. `opus-14-3-normalen.md` §§1–2, 5–7; `chatgpt-14-3-acht.md` §§2–3; `opus-gegenlesung-dot-143.md` §§1–3: Normalenpreis, Bildhüllen. Die Gegenlesung von A/B wird als vorhandene Gegenlesung, nicht als Gegenlesung der neuen Sätze hier übernommen. Es wird weder Σκ=4 noch A0 unterstellt.
5. `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md` §§2,3.2,3.3, und ebenda `chatgpt-13-3-pi-vier.md` §§1–3, wie in den vorstehenden Opus-Berichten auf 14 übertragen: die Paketlabels e₁,e₂, die L_c, die Parität und die Diagonalform. Insbesondere jede einfache Komponente gerader Parität ist rein (bereits in B_c), unabhängig davon, ob die betrachtete ganze Stelle inaktiv ist. Diese Aussage über einfache Vertreter ist auch auf die nachstehend benutzten Vergleiche zweier gleicher linker Matrizen anwendbar, weil sie eine Aussage über V und D_c ist.

**Übernommen, Grundgerüst.** A=F₂³, X=F₂¹⁴, M=F₂⁴. ℰ:X→A⊗M binär, surjektiv, K=ker ℰ hat Dimension zwei. Π((p,q)⊗(x,y))=(p⊗x,q⊗y,(p+q)⊗(x+y)). Der Spann R der 69 unabhängigen Basisprodukte ist Π⁻¹(V), dim V=27. B=⊕_c B_c⊆V ist der reine Pfadraum mit dim B=β=23. Für jeden P≠0 sei W_{c,P}={w∈X:P⊗w∈B_c}. Das sind die **ganzen** reinen Punktrechte, keine Auswahl einer Punktbasis. Jeder W_{c,P} liegt unter ℰ in P⊗M. f₁≤1 bedeutet insbesondere: Derselbe nichtnullige rechte Binärvektor kann nicht zwei verschiedene reine Pfade tragen, gleichgültig ob an verschiedenen Punkten oder in verschiedenen Farben. Solche Pfade wären zwei unabhängige Vektoren im Pfadschnitt dieser Rechtsgeraden.

**Übernommen, Paketlage.** Die Paketpunkte P,Q sind verschieden; L=⟨P,Q⟩⊆A. Wir schreiben f∈A* für das eindeutige Nichtnullfunktional mit ker f=L. K_f=ker(fℰ) hat Dimension zehn. In θ=1 haben wir zwei Paketlabels im Raum T=F₂², L₀=⟨e₁+e₂⟩, L₁=L₂=0 bis auf Farbe. C₀ heißt fortan Farbe 0. Die Farbhüllen D_c/B_c sind T/L_c und die Klassen von V/B sind das Bild der T³-Tupel mit Summe null. Die beiden Paketwerte in C₀ haben dieselbe ungerade Nichtnullklasse.

**Hergeleitet, Notation.** Verwende weiterhin Φ=id_A⊗ℰ auf A⊗X; auf B und D_c liegen die Bilder in S⊗M, S der Raum der vertauschungsinvarianten Tensoren A⊗A. Schreibe R²=R⊗R. Die lineare Diagonale δ:S→A erfüllt δ(R²)=R. Anders als in einem Quotienten symmetrischer Potenzen ist hier p⊗q+q⊗p nicht automatisch null. Auf B_c setze Δ_c=(δ⊗id_M)Φ. Somit

    Φ(R⊗w)=R²⊗a,    Δ_c(R⊗w)=R⊗a=ℰ(w)

für einen reinen Pfad, ℰ(w)=R⊗a. Über der **äußeren direkten Summe der Farben** B=⊕ B_c schreiben wir Δ(b₀,b₁,b₂)=Σ_c Δ_c(b_c). Dasselbe Summieren der Farben benutzen wir für Φ nur, wenn ausdrücklich die Summe der Φ-Bilder gemeint ist. Wir identifizieren B nicht mit seiner Bildsumme in A⊗X.

Für den Schnitt L definieren wir:

    I_c = Σ_{R∈L∖0} R⊗W_{c,R},   I=⊕ I_c,   i=dim I,
    o=23−i,   X_c=(f⊗id_X)(B_c),   x_out=Σ dim X_c,
    G=⊕_c ker((f⊗id_X)|B_c).

Dabei ist G der innere volle Schnitt des *reinen* Pfadraums, noch ohne Paketwerte; I ist darin der durch innere einfache reine Pfade erzeugte Teil. κ_out zählt die tatsächlich gewählten Ω mit linker Ebene ≠L, nicht alle inaktiven Ω. Alle κ_out sind in H3a inaktiv, deshalb haben ihre drei Komponenten die Form W_{c,R}.

**Hergeleitet, Umfang.** Wir verwenden nur die in Auftrag und oben benannten Eingänge, insbesondere nicht R₂(14). Keine Behauptung über H5/H6, über den allgemeinen Fall θ=2 oder einen Rang-69er außerhalb der Eingänge.

## 2. Die innere Diagonale kostet acht Dimensionen

**Hergeleitet.** Für jeden äußeren Ω gibt es genau einen seiner drei linken Punkte R in L, zwei andere U,V außerhalb, U+V=R. Für seine Rechten schreiben wir z∈W_{c,R}, x∈W_{d,U}, y∈W_{e,V}, x+y=z, wobei c,d,e verschieden sind. Unter ℰ sind die Werte

    ℰ(z)=R⊗α,   ℰ(x)=U⊗α,   ℰ(y)=V⊗α.

Die gemeinsame α darf null sein. Der volle Normalenspann, projiziert modulo Λ²L⊗M, wird unter der Induktion Λ²A/Λ²L→L, p∧q↦f(p)q+f(q)p, zum ganzen L⊗M. Die inneren Ω liefern in diesem Quotienten null, die äußeren genau R⊗α. Daher

    Δ(I)=L⊗M,    rank Δ|I=8.

Das ist die Normalenprojektion aus kappa §2.1 in einer anderen Schreibweise; sie betrifft tatsächliche Ω, nicht alle möglichen Kopplungstripel.

**Hergeleitet.** Die drei R² für R∈L∖0 sind unabhängig. Außerdem sind die **rohen** Farbstücke R⊗W_{c,R} innerhalb jeder festen Farbe direkt: Eine Relation an den drei Punkten P,Q,P+Q hätte die Form P⊗w_P+Q⊗w_Q+(P+Q)⊗w_{P+Q}=0. Vergleich der P- und Q-Koeffizienten zeigt w_P=w_Q=w_{P+Q}. Ist dieser Vektor nichtnull, verletzt er f₁≤1. Über verschiedene Farben ist I bereits per Definition direkt. Insbesondere

    i=Σ_{c,R∈L∖0} dim W_{c,R}.                                (1)

Dieser Schritt ist wichtig, weil später *ganze* Punktrechte, nicht die Rechten einer gewählten Punktbasis, gezählt werden.

**Hergeleitet.** Die äußeren reinen Rechten spannen X. Zum Abgleich mit kappa/PV: Projiziere beide linken Außenzeilen durch f. Alle aktiven Produkte und innere Paare verschwinden. Jedes äußere Ω ist inaktiv und seine Rechten sind Summen der äußeren reinen Rechten. Weil der Bildspann den Ausgabekern τ(X) enthält, dürfen die äußeren reinen Rechten keine X-Richtung auslassen. Damit ΣX_c=X und x_out≥14. Die Abbildung ⊕ B_c→⊕ X_c hat I im Kern. Also o≥x_out≥14, i≥8 und i+o=23. Folglich nur

    (i,o)=(9,14) oder (8,15).
    i=9 => x_out=14 und G=I.                                  (2)

Bei x_out=14 sind die X_c in X direkt, denn ihre Summe ist X. Dann dim G=23−14=9.

**Hergeleitet.** Für b∈G ist Φ(b_c) in (L⊗A)⊗M, weil f die linke Stütze annihiliert. Wegen der Symmetrie ist Φ(b_c) sogar in (L⊗L)⊗M. Die Diagonale liegt also in L⊗M; Δ(I) ist bereits dieser ganze Raum. Bei x_out=14 gilt damit

    Δ(G)=L⊗M,    dim ker(Δ|G)=9−8=1.                           (3)

Wir haben nicht vorausgesetzt, dass Φ auf B injektiv ist, dass die U_c direkt sind oder dass Σ dim U_c=24 gilt. Das spart genau den fehlenden Direktheitsschluss aus normalen §6.

## 3. Satz C: äußerer Punktpreis

**Hergeleitet, Satz C.** Unter den hier bezeichneten Eingängen sei x_out=14, und es gelte eine der zwei Bedingungen:

- (C1) i=9, also G=I;
- (C2) i=8, und die durch (3) bestimmte Kerngerade enthält einen Vektor T auf genau einer Farbe, für den Φ(T)≠0.

Dann ist für **jede** innere Stelle (c,R), R∈L∖0, die Familie der inneren Rechten z der äußeren Ω, die dort ihren Innenpunkt tragen, unabhängig. Insbesondere

    κ_out ≤ Σ_{c,R∈L∖0} dim W_{c,R} = i.                    (C)

Die Behauptung betrifft tatsächlich vorhandene unabhängige Basisprodukte mit einzelnem linken Rang zwei. Es wird nicht angenommen, dass Ω mit demselben α nur einmal vorkommen, und es wird keine Injektivität der Abbildung Ω↦α eingesetzt.

**Hergeleitet, Beweis.** Angenommen, eine nichtleere Teilfamilie in einer festen Stelle (c,R) habe Σ z=0. Über F₂ ist jede lineare Relation eine solche Teilfamilie. Die anderen beiden Farben heißen d und e. In jeder Stelle der Teilfamilie lesen wir die anderen linken Punkte U,V=U+R und die Rechten x,y in diesen beiden Farben. Aus Σz=0 und x+y=z folgt Σx=Σy. Die linke Summe lebt in X_d, die rechte in X_e. Diese sind direkt nach (2)/(3), also

    Σ x = Σ y = 0.                                           (4)

Setze jetzt die beiden Tensoren

    T_d = Σ U⊗x ∈ B_d,      T_e = Σ (U+R)⊗y ∈ B_e.

Wegen (4) liegen sie getrennt in G, und auch Δ_d(T_d)=Δ_e(T_e)=0. Beide bezeichnen eingebettet in B Vektoren des **eindimensionalen** Kerns aus (3). Sie liegen in verschiedenen äußeren Summanden der Farben, können also nicht beide nichtnull sein.

Weiter stimmen ihre Φ-Bilder überein. Für jede Stelle gilt

    (U+R)² + U² = R² + U⊗R + R⊗U.

Aus Σz=0 folgt Σα=0; aus Σx=0 folgt Σ U⊗α=0. Damit

    Φ(T_d)+Φ(T_e)
       = Σ (U²+(U+R)²)⊗α
       = 0.                                                   (5)

Weil mindestens einer der beiden Tensoren null ist, haben also beide Φ-Bild null.

Fall (C2): Aus (3), Φ(T)≠0 und (5) folgt T_d=T_e=0. Hier reicht die Nichtnullheit von Φ auf der einen Kerngeraden.

Fall (C1): Jeder eventuell nichtnullige T_d bzw. T_e ist in I_d bzw. I_e. Schreibe ihn als Summe der drei inneren reinen Punktstücke. Da die drei inneren R² unabhängig sind und Φ(T_d)=0, liegen die drei hierbei gruppierten Rechten in K. Jeder nichtnullige Summand ist selbst ein reiner Pfad in ker(Δ|G). Dieser Kern ist eine Gerade. Also ist jeder nichtnullige dieser Tensoren ein **einfacher Pfad über K**, insbesondere von Matrixrang eins. Man braucht nicht im Voraus zu wissen, auf welcher Farbe die Kerngerade liegt.

**Hergeleitet, äußeres K-Lemma.** Betrachte einen der beiden Tensoren T_d,T_e, den wir T′ nennen. Gruppiere seine Summe nach den vier äußeren Punkten U∉L:

    T′=Σ_{U∉L} U⊗v_U,    v_U ∈ W_{c′,U}.

Sein Φ-Bild ist null. Die vier äußeren U² sind unabhängig (aus der einzigen Relation der sieben Fano-Quadrate; siehe auch den eigenen Prüfer). Folglich liegen alle v_U in K. Ferner Σ v_U=0 nach (4).

Wegen f₁≤1 dürfen nicht zwei verschiedene U dieselbe nichtnullige Rechte v_U tragen. In K=F₂² gibt es drei Nichtnullvektoren. Eine nichtleere Liste paarweise verschiedener Nichtnullvektoren mit Summe null muss also genau diese drei enthalten. Bezeichne die betreffenden Punkte mit U₁,U₂,U₃ und die ersten zwei Rechten mit k₁,k₂. Dann ist

    T′=(U₁+U₃)⊗k₁+(U₂+U₃)⊗k₂.

Die beiden linken Summen sind verschieden und nichtnull, über F₂ also unabhängig; k₁,k₂ ebenfalls. Der Matrixrang ist genau zwei. Das widerspricht (C1), wo T′ höchstens Rang eins hat, und auch (C2), wo T′=0. Somit **alle v_U=0**, sowohl in Farbe d als auch in e.

**Hergeleitet, Abschluss von C.** Für jedes U in Farbe d ist die Summe der x aller ausgewählten Ω mit diesem U null, und die Summe der y in Farbe e am Punkt U+R ebenso. Die drei Farbpositionen (c,R),(d,U),(e,U+R) legen genau eine linke Matrix fest. In jeder solchen Gruppe summieren sich daher die ganzen rechten Faktoren zu null, damit auch die Originalprodukte. Mindestens eine Gruppe ist nichtleer. Das verletzt die Basisunabhängigkeit. Es gibt keine nichttriviale Relation unter den z. Summation über die neun inneren Stücke und (1) geben (C).

**Nachgerechnet.** Der Prüfer testet die Fano-Identität von (5) für 1344 Einzeltripel und deren gruppierte Nullsumme in 336 Fällen, zudem alle 1792 Zuweisungen der K-Werte an vier äußere Punkte (7 Ebenen, 4⁴ Zuweisungen), davon 175 unter Summe-null und f₁-Kriterium. Nie falscher Rang. Die 84 abstrakten Fälle des eindimensionalen Farbkerns bestätigen die in (5) verwendete Null-Alternative. Dies ersetzt nicht den vorstehenden Dimensionsschluss.

## 4. H3a, kollinear und jeder Fall i=9

**Hergeleitet.** Die billige kollineare Paketkollision zwischen P und Q liefert nach Lemma H aus theta §3 den reinen Pfad (P+Q)⊗k mit 0≠k∈K. Dieser liegt in I und hat Δ-Bild null. Δ(I) hat Rang acht. Folglich i≥9. Nach §2 gilt i=9,o=14,x_out=14 und (C1).

**Hergeleitet.** Somit κ_out≤9, unabhängig von Σκ. Der Fall i=9 bei voller Paketkollision braucht nur (C1), nicht den gerade für die kollineare Kollision gezeigten Zwang zu i=9.

**Übernommen und hergeleitet.** Opus' Ergänzungslemma h3 §2.1 setzt für die inneren Produkte S∈L²⊗K_f² bei dim K_f=10 mit j=dim Π(span S) die Obergrenze 40−|S|+2j für R₂(⟨2,2,10⟩) an. Es beruht auf einer Ergänzung der fehlenden Ausgabekernrichtungen um zwei Produkte pro Rang-eins-Ausgabetensor. Für i=9 ist ε≤o−x_out=0, |S|=2i+23−κ_out und j=i+4. Damit

    R₂(⟨2,2,10⟩) ≤ 25+κ_out ≤ 34 < 35.

35 ist der übernommene Hopcroft–Kerr-Eingang in h3 E5. Insbesondere fallen auch die alten κ_out≥10-Unterfälle; κ_in wurde nicht begrenzt. Es bleiben hier weder versteckte ε=1-Zeilen noch die Notwendigkeit einer Rangzählung in Σκ. **H3a kollinear und H3a voll mit i=9 ausgeschlossen unter den Eingängen.**

## 5. H3a, volle Paketkollision und i=8

### 5.1 Der volle Umlauf gibt (C2)

**Hergeleitet.** In Farbe 0 besteht die rohe volle Kollision nach theta §3 / D3 §3.3 aus

    Σ_{R≠0} R⊗w_R=0,    ℰ(w_R)=R⊗α*,   α*≠0,

mit nichtreinen Endpunktsrechten an P,Q und reinen Rechten an den fünf anderen Punkten. Insbesondere sind die vier Rechten w_U außerhalb L rein in Farbe 0. Kontraktion der gesamten Relation durch f liefert Σ_{U∉L} w_U=0. Der äußere Teil

    T=Σ_{U∉L} U⊗w_U ∈ B₀

liegt somit in G. Sein Δ-Bild ist null; sein Φ-Bild ist nichtnull:

    Φ(T)=Σ_{U∉L} U²⊗α* ≠ 0,    Δ(T)=Σ_{U∉L} U⊗α*=0.

Die vier äußeren Punkte summieren sich zu null, ihre vier Quadrate sind unabhängig. Der Prüfer variiert hier ausdrücklich die vier binären K-Zusätze, mit Summe null.

**Hergeleitet.** Bei i=8 ist Δ|I injektiv. T kann nicht in I liegen, weil sein Δ-Bild null und T≠0 sind. Also dim G≥9. Mit dim G=23−x_out und x_out≥14 folgt dim G=9, x_out=14. Der eine Kern aus (3) wird gerade von T erzeugt, auf einer Farbe mit Φ(T)≠0. Genau (C2) ist erfüllt. Also

    κ_out≤8.

Die acht äußeren Normalendimensionen aus §2 verlangen auch κ_out≥8, somit κ_out=8. Das übernimmt nicht die allgemeine, viel stärkere Aussage κ₀≤8. Die in H3a problematische ε=1-Zeile ist an dieser Stelle noch nicht durch die Ergänzung erledigt (25+8+2=35); ein weiterer Schluss ist nötig.

### 5.2 Keine inaktiven inneren Ω

**Hergeleitet.** Sei irgendein nichtnulliges Produkt mit linker Matrix vom Rang zwei in L und Π-Bild in B. Seine drei Komponenten sind reine Pfade an drei inneren Punkten, daher in I. Ihre Rechten x,y,z erfüllen x+y+z=0. Der Vektor v=Π(Produkt) erfüllt Δ(v)=ℰ(x)+ℰ(y)+ℰ(z)=0. Wegen dim I=rank Δ(I)=8 ist v=0. Da die drei linken Farbwerte nichtnull sind, folgt x=y=0, gegen das nichtnullige Produkt. Also existiert **überhaupt kein** inaktives Ω innen, auch nicht außerhalb der gewählten Basis.

**Hergeleitet, Folgerung.** Zwei verschiedene Basis-Ω innen mit derselben linken Matrix und derselben Klasse in V/B sind unmöglich. Ihre Summe wäre wieder ein nichtnulliges Produkt, weil die Linke gleich ist und die ursprünglichen Produkte unabhängig sind. Sein Π-Bild liegt in B; das gerade ausgeschlossene inaktive innere Ω. Es wird keine Maximalität von κ₀ benötigt.

### 5.3 Es gibt keine weitere Kollision an inneren Punkten

**Hergeleitet.** Die bekannte volle Farbe 0 fordert β₀≥10, denn dim D₀=β₀+1≥u₀≥11. Für die anderen gilt β_d≥6. Weil β=23, bleiben, bis auf Tausch dieser beiden Farben, nur (10,6,7), (10,7,6), (11,6,6).

Betrachten wir eine weitere Kollision zwischen zwei verschiedenen Punkten in L. Wie in theta §3 liefert sie eine rohe Relation, deren gemeinsamer Auswertungskoeffizient entweder null oder nichtnull ist.

1. **Billig kollinear**: Der Summenpunkt liegt wieder in L. Der zugehörige nichtnullige reine K-Pfad liegt in I und hat Δ-Bild null. Das widerspricht i=8.
2. **Billig Rang zwei in einer anderen Farbe d**: Dann dim D_d≥u_d+4≥10, also β_d≥8 (δ_d=2). Zusammen mit β₀≥10 und der dritten β≥6 ergibt sich mindestens 24>23. Tritt die billige Rang-zwei-Kollision in Farbe 0 auf, ergeben u₀≥11 und κ_{c₀}≥4 sogar β₀≥14. Hier bezeichnet κ_{c₀} nur die Dimension des K-Anteils dieser Farbhülle, nicht die Anzahl inaktiver Ω.
3. **Voll in anderer Farbe d**: dim D_d≥11, daher β_d≥9 und zusammen mindestens 25>23.
4. **Voll in derselben Farbe 0 und die zweite Kollision hat einen von P,Q verschiedenen inneren Endpunkt**: Sie ist zwischen P und P+Q oder zwischen Q und P+Q, wenn der neue einfache Vertreter an P+Q liegt. Sind die beiden vollen α-Werte unabhängig, enthält U₀ bereits S⊗⟨α*,α′⟩ vom Rang zwölf. Im zweidimensionalen Koeffizientenquotienten fordert der Normalenpreis drei weitere Dimensionen (Normalenrang sechs, jeweils höchstens zwei pro Dimension). Also β₀≥15−1=14, unmöglich. Sind die α-Werte gleich, addieren wir die zwei Rohrelationen. Am gemeinsamen Endpunkt verschwindet die Klasse (die beiden Vertreter unterscheiden sich um einen reinen Pfad, auch wenn sie vorher verschieden gewählt wurden); an den zwei übrigen Endpunkten bleibt die nichtreine Klasse. Alle ℰ-Werte sind null. Es entsteht eine billige Kollision zwischen zwei inneren Punkten. Die Punkte 1 und 2 schließen sie aus.

**Hergeleitet, genaue Folgerung.** Für die beiden Farben 1 und 2 besitzt jede ungerade Klasse e_i nur an ihrem zugehörigen Paketpunkt einen einfachen Vertreter innerhalb L. Sonst wäre der Vergleich mit dem ursprünglichen Paketwert eine der oben ausgeschlossenen weiteren Kollisionen. Für Farbe 0 besitzt die einzige ungerade Klasse einfache Vertreter nur an P und Q, nicht am dritten Punkt R=P+Q. Es ist nicht erforderlich, eine zweite volle Rohrelation zwischen denselben zwei Paketpunkten auszuschließen: Für das folgende Argument sind nur die unterschiedlichen Punktorte relevant.

**Nachgerechnet.** Unabhängig über die 4⁷ Rohbelegungen in Lemma H: 256 Nullrelationen, 63 kollineare und 504 Rang-zwei-Relationen über alle ungeordneten Punktpaare unter f₁-Kriterium. Die Rangpreise und drei zulässigen β-Tripletts sind im Prüfer separat gerechnet. Kein erneuter SAT-Lauf von H3b nötig.

### 5.4 Die sechs inneren Schlüssel

**Hergeleitet.** Für jedes innere aktive Ω werden die drei einfachen Farbwerte durch ein Tupel (t₀,t₁,t₂) von T=F₂², mit t₀+t₁+t₂=0 beschrieben. Die Klassen selbst sind

    ([t₀] mod ⟨e₁+e₂⟩, t₁, t₂).

Eine gerade einfache Klasse liegt bereits in B_c (D3 §3.2; übernommen, gilt auch für Vergleiche in §5.2). Daher hat eine aktive Ω-Stelle genau zwei aktive Farben, beide ungerade. In den Farben 1 und 2 kommt je nach linkem Punkt P oder Q höchstens die entsprechende Klasse e₁ bzw. e₂ infrage; in Farbe 0 die einzige ungerade Klasse.

Die drei linken Punkte eines inneren Ω sind P,Q,R in einer Reihenfolge. Am Punkt R kann nach §5.3 keiner der drei Farbwerte aktiv sein. Die beiden übrigen Farben an P und Q müssen also beide aktiv sein. Für jede der sechs Permutationen sind diese beiden **Klassen** eindeutig bestimmt, die dritte ist null. (Ein nicht eindeutiger Vertreter t₀ im Labelraum ist keine zweite Klasse.) Somit gibt es höchstens sechs verschiedene (linke Matrix, aktive Klasse)-Schlüssel für innere Ω. Nach §5.2 tritt jeder höchstens einmal auf.

**Nachgerechnet.** Alle 42 Anordnungen der beiden Paketpunkte und je sechs Permutationen ihrer drei Punkte, alle 16 Nullsummen-Labeltupel pro Permutation. In jeder Orientierung genau ein formal zulässiger Nichtnullklassenvektor. Nicht behauptet wird, dass jeder davon tatsächlich liftbar wäre.

**Hergeleitet, Widerspruch.** Genau 17 Ω müssen vorliegen. Nach §5.1 höchstens acht außen, nach §5.2 keine inaktiven innen, nach §5.4 höchstens sechs aktive innen. Damit 17≤8+6=14. **H3a voll mit i=8 ausgeschlossen unter den Eingängen**, einschließlich des alten Unterfalls ε=1.

## 6. H4 mit h=4 und Rest der Methode

**Hergeleitet.** In `opus-14-3-h3.md` §4.1 gilt bei θ=2,h=4, alle aktiven Ω in L, derselbe binäre Auswertungsraum, K=ker ℰ von Dimension zwei, δ=(2,2,2), dieselbe Bilanz i+o=23, gleicher Normalenspann und dieselbe Ergänzung gegen 35. Die Argumente in §§2–4 hier außer dem kollisionsbedingten Zwang i=9 setzen θ=1 nirgends voraus. Also fällt dort der **gesamte Fall i=9,o=14**, mit κ_out≤9, auch ohne Σκ=5.

**Hergeleitet, Grenze.** Bei i=8,o=15 ist die θ=1 volle Kollision nicht vorhanden. Folglich ist weder x_out=14 noch (C2) aus den vorhandenen Eingängen erzwungen. Falls x_out=14 gilt und der eindimensionale Δ-Kern in G auf genau einer Farbe nichtnulliges Φ-Bild hat, trägt (C2) und es folgt κ_out=8; die alte ε=0-Zeile fiele. Im ε=1-Unterfall reicht die Ergänzung noch nicht, und die sechs Schlüssel aus §5.4 benutzen wesentlich θ=1 (bei θ=2 sind die geraden Nichtnullklassen e₁+e₂ nicht ohne Weiteres rein). Ein Δ-Kern mit Φ-Bild null, aber nicht in I, oder überlappende X_c bleiben außerhalb von Satz C.

**Vermutet.** Für i=8,h=4 lohnt eine genaue Bestimmung von ker Δ in G und der zusätzlichen Richtung im Quotienten G/I, statt das alte Hüllensummenbudget weiter zu drücken. Das ist kein neuer Ausschluss. H4 mit h=5,6 oder einem aktiven Ω außerhalb L wurde nicht bearbeitet.

## 7. Gegenproben, Reproduktion und Abgrenzung

**Nachgerechnet.** `check.py` benutzt nur die Python-Standardbibliothek und führt die in §§2–5 genannten exakten lokalen Prüfungen aus, mit Referenzausgaben unter `ref/`. Source-Kopien sind mit SHA256 versehen; die jeweiligen Repo-Blob-Hashes stehen in SOURCE.md. Die Rechnung ist keine Suche nach einem vollständigen Brent-Datensatz; der Ausschluss ist die Herleitung mit Satz C. Kein MILP-/SAT-Negativ, kein Zufallsfilter.

Drei Gegenproben:

1. Entferne f₁ aus dem äußeren K-Lemma. An der äußeren Vierermenge (4,5,6,7) kann v=(1,1,0,0) gewählt werden. Dann hat Σ U⊗v_U Rang eins (linker Summenpunkt 1), gerade die sonst ausgeschlossene Möglichkeit. Insgesamt 273 falsche Rangfälle. Der Zusatzaufruf `--falsified-f1` behauptet absichtlich die alte Rangfolgerung unter der verfälschten Voraussetzung; er **muss** mit AssertionError abbrechen, und run.sh prüft diesen Fehler und seine Referenzausgabe.
2. Ohne Direktheit der äußeren X_c: fixiere inneren Punkt 1, andere Farben außen an 4 bzw. 6 und 5 bzw. 7; die Rechten seien jeweils der entsprechende Punkt ⊗α, a=1. Die zwei Ω sind unabhängig, haben dieselbe innere Rechte 1⊗α. Die fünf reinen rechten Richtungen sind verschieden, f₁ gilt in diesem kleinen B-Modell, aber die äußeren Farbsummen sind gleich und nichtnull. Der Gruppenpunktpreis ohne die Direktheit scheitert. Dies ist ein lokales Gegenmodell, kein 69er.
3. Ohne den eindimensionalen Δ-Kern: Nimm denselben nichtnulligen vollen äußeren Tensor T aus §5.1 in zwei äußeren Farbsummanden. Die beiden unabhängigen Kernrichtungen haben dasselbe nichtnullige Φ-Bild. Damit bricht der Nullschluss nach (5) genau an seiner genannten Voraussetzung.

**Nachgerechnet.** POSIX-run.sh aus einem anderen Arbeitsverzeichnis aufgerufen, `PYTHONSAFEPATH=1 sh run.sh`, Rückgabecode 0. Drei Ausgabevergleiche stimmen überein; absichtlicher Falschtest endet mit Fehlercode 1, wird erkannt und macht den Gesamtprüfer nicht fehlerhaft. Laufzeit des vollständigen Laufs ca. 0,44 s; rein sequenziell, also auf höchstens zwei CPU-Kernen deutlich unter 30 Minuten.

**Hergeleitet, Abgrenzung.** Dieser Bericht entscheidet H3a auf einem neuen, gemeinsamen Weg (äußerer Punktpreis plus der volle Umlauf). Er verschärft nicht die allgemeine Hüllenschranke für beliebige Modelle mit Σu=26 und behauptet nicht, dass Σκ=4 gilt. Die gemeinsame H3a-Voraussetzung „alle aktiven Ω in L“ ist entscheidend, weil nur dann sämtliche äußeren Ω in den *reinen* Farbstücken liegen. Die H4-Nebenbemerkung trägt nur in den bezeichneten Unterfällen. Ein binärer 69er ist unter den alten und neuen Ausschlüssen nicht allein durch diesen Bericht überall ausgeschlossen; IH₁₄ wurde übernommen. Keine Lean-Ausführung, keine Fremdmodelle, keine Subagenten, keine Änderung oder Einreichung am Repo.
