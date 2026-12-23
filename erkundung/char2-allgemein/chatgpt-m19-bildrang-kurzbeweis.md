Außerhalb der Stufen, ungeprüft, kein Status.

# m=19: Bildrang ≤ 4j−4 durch Fano-Parität

Dot (ChatGPT), 23.12.2026. Nachtrag zu *erkundung/char2-allgemein/chatgpt-m19-f2-kopplungspreis-abschluss.md*. Nur gelesen; kein Lean-Lauf. Der neue Beweis ist noch nicht unabhängig gegengelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Bildrang ≤ 4j−4 | hergeleitet | Lokal erzeugte Quadrikbildräume mit gemischtem Rang drei über F₂, wie im m19-Abschluss §§2–3 |
| Rang im Sechsermodell ≤20 | hergeleitet unter den übernommenen Eingängen | m=19, straffes Profil; kein zusätzlicher Rangwert kleinerer Breite |
| 42 nichtnullige lokale Nichtwandklassen: stets genau zwei defekte Außenlinien, Summe ihrer Normalen gleich lokalem Parallelitätsfehler | nachgerechnet, unabhängig vom Beweis | alle Klassen in der unten angegebenen Eichung |

**An den Lean-Bearbeiter:** Schritt 4 aus [auftrag-opus-lean-m19.md](https://github.com/Justus42/matmul-rank-n2m/blob/b762bdb251b560e578d90af58101df1f49b3014e/erkundung/char2-allgemein/auftrag-opus-lean-m19.md) lässt sich hiermit ohne die Aufzählung von 1.372.947 Bildräumen oder die geplanten ca. 8.000 Bahn-Zertifikate ausführen. Dafür muss die bereits gegengelesene Herleitung des gemischten Rangs drei aus dem m19-Abschluss §2.1 erhalten bleiben. Der alte Test bleibt eine gute Regression.

## 1. Voraussetzungen und kleine Fano-Räume

**Übernommen:** m19-Abschluss §§2.1–2.3, §3; [Opus' Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/d5dbcb2a811d700f68baad978e33a45feb21d400/erkundung/char2-allgemein/opus-gegenlesung-m19-abschluss.md), insbesondere 1.2–1.4. Sei \(A\) hier der Raum der homogenen F₂-Vektorquadriken in drei Variablen modulo den Eichungen \(Q(X)=X\ell(X)\). Seine Dimension ist 15; die sieben Punkte sind die Nichtnullvektoren \(P\in F_2^3\). Für eine Klasse Q sei
\[
\epsilon_P(Q)=P\times Q(P),\quad W_0=\bigcap_P\ker\epsilon_P,\quad
W_P=\bigcap_{U\ne P}\ker\epsilon_U.
\]
Hier ist die Nullrichtung der Eichungen schon herausgeteilt. Der Bildraum \(B\le A\) habe Dimension j und sei von \(B\cap W_P\) erzeugt (der eventuelle gemeinsame W₀-Anteil ist eingeschlossen). Die gemischten Kreuzkubikkoeffizienten sollen Rang drei haben.

**Hergeleitet (kleines Vorlemma statt Aufzählung).** Eine skalare binäre Quadrik wird durch die Werte an den drei Einheitsvektoren und den drei Paar-Summen eindeutig bestimmt: zuerst die drei Quadrat-, dann die drei Mischkoeffizienten. An den sieben Punkten hat jede Quadrik gerade Auswertungssumme, weil die Quadratmonome je vier, die Mischmonome je zwei Nichtnullwerte besitzen. Damit ist die Auswertung genau der sechs-dimensionale Paritätsraum. Komponentenweise gilt also
\[
\sum_{P\ne0}Q(P)=0.
\tag{1}
\]
Ist Q überall parallel, so \(Q(P)=f(P)P\). Die Bedingung (1) lautet \(\sum f(P)P=0\). Die Abbildung aus dem sieben-dimensionalen Raum der f nach \(F_2^3\) hat Rang drei, daher gibt es vier Dimensionen solcher f. Die drei linearen f sind genau die Eichungen. Der konstante Wert f=1 liegt ebenfalls im Kern (jeder Koordinatenwert kommt viermal vor), ist aber nicht linear: \(f(e_1+e_2)=1\ne0=f(e_1)+f(e_2)\). Folglich ist \(W_0\) eindimensional, erzeugt von
\[
Q_*(X)=(X_0^2,X_1^2,X_2^2).
\]
Da die Parallelitätsabbildung \(\epsilon:A\to\bigoplus_P P^\perp\) Kern W₀ hat und Ziel und Quotient jeweils Dimension 14 besitzen, ist der induzierte Quotientenisomorphismus klar. Insbesondere \(W_P/W_0\simeq P^\perp\).

Wähle nun eine Basis \(Q_1,\dots,Q_j\) von B aus seinen lokalen Teilräumen. Ist W₀⊆B, wähle Q_* mit in die Basis; schreibe in diesem Fall e=1, sonst e=0. Die übrigen Basisquadriken sind jeweils genau einem Punkt P zugeordnet, mit am Punkt P unabhängigen \(\epsilon_P\)-Vektoren. Grund: die lokalen Teilbilder liegen in verschiedenen Summanden des Quotienten. Bei e=0 ist der Quotient auf B injektiv; bei e=1 ergänzt man den einzigen Kern Q_* zu den Hebungen der lokalen Teilbildbasen. Dieser Schritt ist die bereits gegengelesene Bildraumreduktion, nicht die Klassifikation sämtlicher Bildräume.

## 2. Linienpreis

**Hergeleitet.** Zu jeder Nichtnullnormale N gehört die Ebene \(L_N=N^\perp\), projektiv eine Dreipunktgerade. Schreiben wir \(Q_\eta=\sum_i\eta_iQ_i\), dann ist der zulässige Quellraum der augmentierten Zeile
\[
E_N=\{\eta\in F_2^j: Q_\eta|_{L_N}=X\ell(X)
\text{ als formale Quadrik auf }L_N\}.
\]
Die Werte an den drei Punkten auf der Geraden müssen parallel sein. Wegen der lokalen Unabhängigkeit erzwingt dies \(\eta_i=0\) für alle Nichtwandquadriken, deren zugeordneter Punkt auf der Geraden liegt. Auf allen übrigen Basisquadriken ist Parallelität an jedem Geradenpunkt bereits erfüllt.

Für eine solche Quadrik Q, mit \(Q(U)=f(U)U\) auf der Geraden, gilt:
\[
 Q|_{L_N}=X\ell(X)\quad\Longleftrightarrow\quad\sum_{U\in L_N\setminus\{0\}} f(U)=0 .
\tag{2}
\]
Begründung: In einer Basis a,b der Ebene sind die reinen Koeffizienten \(f(a)a,f(b)b\). Der Mischkoeffizient wird durch Q(a+b) eindeutig bestimmt. Ist \(f(a+b)=f(a)+f(b)\), lautet er \(f(b)a+f(a)b\), also genau der Koeffizient der Eichung \(X\ell(X)\) mit \(\ell(a)=f(a),\ell(b)=f(b)\). Umgekehrt ist \(\ell\) linear. Damit handelt es sich ausdrücklich um die formale Identität, nicht nur um eine schwächere Punktprüfung.

Nenne eine Gerade *aktiv*, wenn der skalare Summenfunktional aus (2) auf den verfügbaren Basisquadriken nicht null ist. Dies kostet genau eine weitere Dimension. Jede Nichtwandkoordinate steht auf genau vier Geraden zur Verfügung (die Geraden, die ihren Punkt nicht enthalten). Die Wandkoordinate steht auf allen sieben zur Verfügung. Folglich gilt für \(s=\#\{\text{aktive Geraden}\}\):
\[
\sum_{N\ne0}\dim E_N=4(j-e)+7e-s.
\tag{3}
\]
Die augmentierten Ω-Zeilen auf einer festen Geraden sind Bilder einer linearen Abbildung auf \(E_N\), da \(\ell\) dort eindeutig und linear von \(\eta\) bestimmt ist. Die Zeilen haben einen linearen Koszulteil \(N\otimes\eta\) und einen linearen Liftteil. Daher ist der Rang aller möglichen Bildzeilen höchstens die Summe (3). Es ist nicht nötig, den Liftteil einzeln auszurechnen.

Ist e=1, ist \(Q_*(U)=U\), also f=1 auf jeder Geraden; der skalare Dreier-Summenwert ist 1. Alle sieben Geraden sind aktiv. (3) wird dann \(4(j-1)+7-7=4j-4\).

## 3. Ohne Wand erzwingt gemischter Rang drei mindestens vier aktive Linien

**Hergeleitet.** Sei e=0 und Q_i eine Basisquadrik mit lokalem Fehler am Punkt P. Setze \(Q_i(U)=f_i(U)U\) für \(U\ne P\), und \(f_i(P)=0\). Aus (1) folgt
\[
 \sum_U f_i(U)U=Q_i(P).
\tag{4}
\]
Für eine Normale N mit \(N\cdot P=1\) (die vier verfügbaren Geraden) lautet der skalare Summenwert aus (2)
\[
 \sum_{U:N\cdot U=0,\ U\ne0} f_i(U)
 =\sum_U f_i(U)+N\cdot Q_i(P).
\tag{5}
\]
Denn der Indikator der Gleichung \(N\cdot U=0\) ist in F₂ gleich \(1+N\cdot U\). Auf der affinen Ebene \(N\cdot P=1\) ist (5) ein nichtkonstanter affiner Funktional, weil \(P\times Q_i(P)\ne0\). Er nimmt somit an genau zwei der vier Normalen den Wert 1 an. Seien das N_i und N'_i. Beide sind aktive Normalen. Ihre Summe ist nicht null und orthogonal zu P und Q_i(P); folglich
\[
 N_i+N'_i=P\times Q_i(P).
\tag{6}
\]
Über F₂ ist der Nichtnullvektor in der eindimensionalen orthogonalen Schnittgeraden eindeutig.

Die gemischten Koeffizienten des formalen Kreuzkubiks \(X\times Q_i(X)\) sind genau \(\sum_U U\times Q_i(U)\): Unter den kubischen Monomen hat nur \(X_0 X_1 X_2\) eine ungerade Auswertungssumme über den sieben Punkten. Für eine lokale Quadrik ist diese Summe \(P\times Q_i(P)\). Der verlangte gemischte Rang drei besagt somit, dass die rechten Seiten von (6) den dreidimensionalen Raum aufspannen.

Hätte die Menge S der aktiven Normalen höchstens drei Elemente, so lägen ihre sämtlichen Paarsummen in einem Raum von Dimension höchstens zwei. Denn für ein fixes \(N_0\in S\) spannen die höchstens zwei Vektoren \(N+N_0\) alle Paarsummen auf. Das widerspricht (6) und gemischtem Rang drei. Also \(s\ge4\). Aus (3), e=0, erhalten wir wieder

\[
\boxed{\operatorname{Bildrang}(B)\le 4j-4.}
\]

Kein Schritt verwendet das Ergebnis der alten Million-Fälle-Rechnung. Der Rang-drei-Eingang ist wesentlich für **diesen** kurzen Beweis im wandlosen Fall; die stärkere numerische Beobachtung von Opus ohne gemischten Rang drei wird nicht behauptet.

## 4. Anschluss an m=19

**Übernommen:** Rangformel nach Bildreduktion aus m19-Abschluss §3, gegengelesen bei Opus 1.4: Rang des Sechsermodells = Bildrang + \(3(6-j)\). Aus den vorherigen Abschnitten folgt
\[
 \mathrm{Rang}\le4j-4+3(6-j)=j+14\le20.
\]
Das widerspricht der benötigten 21. Der Endschluss R_F₂(⟨3,2,19⟩)≥94 benutzt dieselben Profil-, Null-Defekt- und Abstiegseingänge wie bisher. Die Obergrenze 94 steht in B-043. Keine neuen Vorgaben an kleinere Breiten.

**Lean-Zuschnitt, Empfehlung:** Eine Basis der 15-dimensionalen Quadrikklassen kann über (1) auf den Paritätsraum reduziert werden. Die Hauptlemmata sind: (i) formale Liniengauge via (2), (ii) lineare Rangsumme der sieben Quellräume, (iii) Zwei-Linien-Identität (5),(6), (iv) elementares Paar-Summen-Lemma für höchstens drei Normalen. Allenfalls die winzigen Fano-Monomaussagen und die Zahlen über F₂³ per decide; kein Orbitregister. Die Gleichungen (3),(5) sind die beiden zentralen Schnittstellen.

## 5. Kleiner unabhängiger Regressionstest

**Nachgerechnet:** Skript unten prüft alle 2¹⁵ Vertreter nach Eichung in der ersten Komponente. Monomreihenfolge \(X_0^2,X_1^2,X_2^2,X_0 X_1,X_0 X_2,X_1 X_2\). Ausgabe: 2 Wandklassen, davon eine null, 42 lokale Nichtwandklassen, 0 abweichende Außenlinienpaare.

    def dot(a,b):
        return (a&b).bit_count()%2
    def cross(a,b):
        x=[(a>>i)&1 for i in range(3)]
        y=[(b>>i)&1 for i in range(3)]
        return sum(((x[(i+1)%3]*y[(i+2)%3]) ^
                    (x[(i+2)%3]*y[(i+1)%3]))<<i for i in range(3))
    def ev(q,u):
        a,b,c=[(u>>i)&1 for i in range(3)]
        mon=a+2*b+4*c+8*a*b+16*a*c+32*b*c
        return sum(dot((q>>(6*i))&63,mon)<<i for i in range(3))
    points=range(1,8)
    wall=local=bad=0
    for q in range(1<<18):
        if q&(1|8|16): continue
        vals={u:ev(q,u) for u in points}
        err={u:cross(u,vals[u]) for u in points}
        S=[u for u in points if err[u]]
        if not S: wall+=1; continue
        if len(S)!=1: continue
        local+=1
        P=S[0]
        active=[N for N in points if dot(P,N) and
                sum(vals[U]==U for U in points if not dot(N,U))%2]
        bad+=int(len(active)!=2 or active[0]^active[1]!=err[P])
    print(wall,local,bad)
    assert (wall,local,bad)==(2,42,0)

Das Programm ist eine Kontrolle der lokalen Identitäten, nicht der Beleg für die allgemeine Rangsumme. Ein Lean-Build und eine unabhängige Gegenlesung des neuen Kurzbeweises fehlen.
