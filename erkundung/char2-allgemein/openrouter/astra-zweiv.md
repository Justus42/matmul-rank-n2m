> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 07.12.2026, 22:07
> - Batch: Auftrag openrouter:batch-1796673623-zEe15Qou6MUFP42yckWK, abgegeben 07.12.2026, 21:00, fertig 07.12.2026, 21:07
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 62.662 · Ausgabe 13.110 (davon Denken 8.442) · gesamt 75.772
> - Kosten laut OpenRouter: 0,51 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status.

**offen** — Z2-2 und eine unbedingte GA-Zeile für \(606/125\) leite ich nicht her. **hergeleitet (Prosa)** — Zwei lineare Abbildungen bezahlen aber einen Teil von \(\ker F_K\) aus tatsächlich freien Randdimensionen: die erste benutzt \(a_1f_1+a_2f_2\) bei \(z\), die zweite den Eingang von \(f_0\) bei einem unabhängigen Scherwert \(z'\). **hergeleitet (Prosa)** — Bei AltS(1,1) bezahlt die zweite Abbildung den ganzen eindimensionalen tiefen Kern; allgemein bleibt ein unten explizit beschriebener Schnitt von Eingaberäumen, zusätzlich zu zwei Kern- und Fehlerkosten.

## 1. Welche Randdimensionen sind frei?

**übernommen (Quelle)** — Ich verwende die Diagonalbeschreibung \((D)\) und die Koszulabbildung \(\Delta\) aus `chatgpt-zweiv.md` §§1, 4. Der Übergang zur Zielgröße benutzt nur
\[
\delta_T=\dim\mathscr D,\qquad
c:=\operatorname{codim}_{\mathscr D}\mathscr D_K\le h^*.
\]
Für die zweite Beziehung ist die relevante Abbildung \(f\mapsto j(f)\bmod\operatorname{im}\Delta\): Ihr Kern ist \(\mathscr D_K\), ihr Rang höchstens die Koszul-Kodimension. Die Identifikation der ursprünglichen Zeugennullität mit \(\dim\mathscr D\) ist hier Eingang; ich arbeite nicht mit dem größeren Kern der nackten Quadratrelation.

**hergeleitet (Prosa)** — Schreibe \(\mathcal L=\ker F_K\), \(I=\operatorname{im}F_K\) und zerlege das **Bild**, nicht die Domäne, durch
\[
 I_1=\operatorname{pr}_1 I,\qquad I_2=\{u\in V:(0,u)\in I\},\qquad
 d_1=\dim I_1,\quad d_2=\dim I_2 .
\]
Dann ist \(\dim I=d_1+d_2\). Die freie erste Koordinate ist \(V/I_1\); die freie zweite Koordinate **bei erster Koordinate null** ist \(V/I_2\). Genauer:
\[
 0\longrightarrow V/I_2\xrightarrow{\,u\mapsto[(0,u)]\,}
 (V\oplus V)/I\xrightarrow{\,[(x,y)]\mapsto[x]\,}V/I_1
 \longrightarrow0 .
\]
Daher dürfen die Ränge von Abbildungen in diese beiden Quotienten addiert werden, wenn die zweite Abbildung erst auf dem Kern der ersten angesetzt wird. Dafür ist keine Wahl eines Komplements zu \(I\) nötig.

**hergeleitet (Prosa)** — Für \(f\in\mathcal L\) gilt \(f_0\in W,\ a_1f_1,a_2f_2\in H\). Zur Prüfung von Z2-1: Ist \([k]=0\), so ist \(k\in W\), und Addition von \((a_2k,a_1k,k)\in\ker\Delta\) setzt den Repräsentanten auf \(k=0\). Umgekehrt liefert \((a_1f_1,a_2f_2,0)\) den verlangten Repräsentanten, weil \(f_0=a_1^2f_1+a_2^2f_2\). Insbesondere ist die folgende erste Zahlung definiert:
\[
 \lambda:\mathcal L\longrightarrow V/I_1,\qquad
 f\longmapsto [a_1f_1+a_2f_2]\bmod I_1 .
 \tag{1}
\]

**hergeleitet (Prosa)** — Vor Quotientenbildung geht bei (1) nichts verloren. Setze \(h(f)=a_1f_1+a_2f_2\in H\). Wegen \(\psi(f_i)=0\) und \(u_i(f_i)|_\Omega=0\) in \((D)\) gilt \(\psi(h(f))=(c_1f_1+c_2f_2)|_\Omega\). Ist \(h(f)=0\), so verschwindet das \(c\)-Paar auch global, da \(c_i|_Y=0\). Schreibt man \(f_i=q_z\xi_i\), so ergibt Anwendung von \(\Gamma\) auf \(b_1f_1+b_2f_2+b_0h(f)=0\) nach (Br) insbesondere \(\xi_1=\xi_2=0\); die Diagonalrelation gibt \(f_0=0\). Der genaue Verlust von (1) entsteht also beim Übergang **modulo \(W\) und \(I_1\)**, nicht schon bei der Addition der beiden ersten Multiplikate.

## 2. Eine zweite Zahlung durch Transport von \(f_0\)

**hergeleitet (Prosa)** — Sei \(M=\ker\lambda\). Für den Transport muss nicht das ganze Tripel vollständig fehlerfrei sein. Es genügt der Unterraum
\[
 M^0=\{f\in M:f_0\in E_0(z)\},\qquad
 \rho=\dim(M/M^0)
 \le \dim(E\cap W)-\dim(E_0\cap W).
 \tag{2}
\]
Die Schranke folgt durch Projektion auf \(f_0\), da \(f_0\in E\cap W\). Insbesondere wird der Übergang zu \(M^0\) nicht kostenlos angenommen.

**hergeleitet (Prosa)** — Die für den Transport nötige Stelle in RET §2.1 lässt sich direkt prüfen. Für \(f_0=q_z\xi\in E_0(z)\) gibt \(\psi(f_0)=0\) auf \(\Omega\) die konstante Gleichung \(A_0p\xi+B_0q_{\rm raw}\xi=0\), also \((q_{\rm raw}\xi,p\xi)=(A_0\phi,B_0\phi)\). Für den Lift \(\eta_i\) von \(a_if_0\) ergibt \(u_i(f_0)=0\) dann \((q_{\rm raw}\eta_i,p\eta_i)=(A_i\phi,B_i\phi)\) auf \(\Omega\); auf \(Y\) ist das Rohpaar das \(a_i|_Y\)-Fache des ursprünglichen Rohpaars. Umgekehrt liefern diese Rohgleichungen die Liftgleichungen und Fehlernullheit bei jedem transzendenten Scherwert. Ihre Projektion auf \(\xi\) ist also ein konstanter Raum \(G_0\). **Nur den Eingang \(\xi\) halten wir fest**, nicht den ausgewerteten Vektor \(f_0\) oder einen zweiten Lift.

**hergeleitet (Prosa)** — Erweitere auf \(F_0(z,z')\). Größen mit Strich werden aus denselben Rohdaten bei \(z'\) gebildet. Die zweite Zahlung ist
\[
 \mu:M^0(z)\longrightarrow V(z')/I_2(z'),\qquad
 f\longmapsto [q_{z'}q_z^{-1}f_0]\bmod I_2(z').
 \tag{3}
\]
Wegen \(q_{z'}q_z^{-1}f_0\in E_0(z')\subset H(z')\) ist dies eine lineare Abbildung. Ihr Ziel hat Dimension \(v-d_2\): Umbenennen der Transzendenten erhält die generischen Ränge. Wir identifizieren **nicht** \(W(z)\) mit \(W(z')\); gerade die Verschiedenheit dieser Räume kann (3) einen positiven Rang geben.

**hergeleitet (Prosa)** — Der Verlust von (3) hat einen expliziten Zweischerwert-Test. Definiere im gemeinsamen erweiterten \(G_0\)
\[
 \begin{aligned}
 P(z)&=\{q_z^{-1}f_0:f\in M^0(z)\},\\
 B_2(z')&=\{\xi\in G_0\otimes F_0(z,z'):[q_{z'}\xi]\in I_2(z')\},\\
 \gamma&=\dim\{f\in M:f_0=0\},\qquad
 \beta=\dim\bigl(P(z)\cap B_2(z')\bigr).
 \end{aligned}
\]
Dann gilt \(\dim\ker\mu=\gamma+\beta\): Die Projektion auf den Eingang von \(f_0\) hat Kern der Dimension \(\gamma\), und ein projizierter Eingang geht genau dann verloren, wenn er in \(B_2(z')\) liegt. Es reicht hier **nicht**, nur \(q_{z'}\xi\in W(z')\) zu testen; auch eine bereits durch \(I_2(z')\) besetzte Klasse ist unbrauchbar.

**hergeleitet (Prosa)** — Setze \(r_1=\operatorname{rk}\lambda,\ r_2=\operatorname{rk}\mu\) und \(s_i=v-d_i-r_i\ge0\). Rang-Nullität entlang \(\mathcal L\supset M\supset M^0\) gibt die Bilanz
\[
 \dim\mathcal L=r_1+r_2+\rho+\gamma+\beta,\qquad
 \boxed{\dim\mathscr D_K-2v=\rho+\gamma+\beta-s_1-s_2.}
 \tag{4}
\]
Die Terme \(r_1,r_2\) sind damit bereits gemeinsam bezahlt. Insbesondere ist ein Scherwertvergleich auch dann brauchbar, wenn er keinen Nullschluss liefert: Jeder Rang von (3) zählt gegen eine **freie** zweite Dimension, nicht gegen die volle Dimension eines Hilfsraums.

**offen** — Für diesen Ansatz fehlt genau \(\rho+\gamma+\beta\le s_1+s_2\). Der spezifisch bewegte Teil ist die Schranke für \(P(z)\cap B_2(z')\). ZV1 vergleicht dagegen vollständige Diagonaltripel im konstanten Y-Gleichungsraum: Subtraktion der beiden Quadratgleichungen liefert dort die zusätzliche \(B_i^2\)-Gleichung. Hier liegt nur ein **Komponenteneingang** in beiden Bedingungen, und die zweite Bedingung ist eine Zugehörigkeit zum vertikalen Bild, keine Diagonalgleichung für dasselbe Tripel. Auch RET gibt auf einem allgemeinen Tripel nur \(w=c_1^2f_1+c_2^2f_2\), durch Einsetzen der Diagonalrelation in \(\sum b_i^2 f_i\); die injektive Zahlung \(w=c_i^2 f\) gilt für die getrennte Zweikomponenten-Rückkehr. Schließlich testet Z2-8 den Austritt eines Tripels aus dem tiefen Normalenteil, nicht den Austritt seines Komponenteneingangs aus \(B_2(z')\). Keine dieser drei Rechnungen liefert mir den fehlenden Rangabzug.

## 3. Gegenproben

**übernommen (Quelle)** — Die verwendeten Profilränge stehen in `chatgpt-zweiv.md` Anhang C und `chatgpt-zweiv-2.md` Anhang A. Dort testet `inner` beide ersten Liftzugehörigkeiten, `deepcols` die drei Bedingungen aus Z2-1 und `PJ` die Zugehörigkeit zum Bild der drei Koszul-Spaltenblöcke. Die GF(2)-Eliminationen und die rohen Brent-Tests habe ich **nicht erneut ausgeführt**. Die folgenden Kontrollen unterscheiden die Verwendung dieser Rangdaten von der Prüfung der neuen Abbildungen.

**hergeleitet (Prosa)** — **CopyY(7), generisch.** Die 792 V-Spalten mit Index 0 haben die Spalten mit Index 1 und 2 als erste Lifts. Sie erschöpfen generisch \(H\): Die Nullität des polynomialen Liftgleichungssystems ist generisch höchstens die bei \(z=0\) ausgewiesene Nullität 792, und die Lifts sind eindeutig. Die drei Eingabeblöcke sind disjunkt. In \(a_1f_1=x+a_2k\) steht daher Block 1 gegen die Blöcke 0 und 2, also \(f_1=x=k=0\); die beiden übrigen Gleichungen geben \(f_2=y=f_0=0\). Somit ist \(\mathscr D_K=0\). In (4) verschwinden beide Zahlungsränge und alle drei Restkosten, wie erforderlich.

**hergeleitet (Prosa)** — **CopyY(7), fest bei \(z=1\).** Aus der Koszuldarstellung über den sechs Quadratvariablen in `chatgpt-zweiv-2.md` §3.2 folgt \(3\cdot462-252=1134\) für \(\dim\mathscr D_K\); nach der zusätzlichen Teilbarkeit aller Komponenten durch \(X_0\) bleiben \(3\cdot252-126=630\) tiefe Dimensionen. Damit sind bei \(v=540\) nur \(1080-(1134-630)=576\) Randdimensionen frei, also **54 zu wenig**. Die exakte Sequenz und (1) bleiben sinnvoll. Dagegen wäre es falsch, den Rang von (3) an einem unabhängigen generischen \(z'\) mit dem Randbudget dieses Sprungwerts zu verrechnen: Bereits \(\dim I\) ist nicht dieselbe.

**hergeleitet (Prosa)** — **AltS(1,1), generisch.** Hier lässt sich die Zahlung (3) am Vektor selbst prüfen. Mit \(C_i=A_i+zB_i,\ Q_i=x_i+z^2y_i,\ h=x\times y\) hat der tiefe Erzeuger die Komponenten \(f_i=C_0Q_0h_i\). In AS3–AS4 ist der gemeinsame Faktor von \(x\times y\) im Bigrad \((0,0)\) skalar; der Kern hat also Dimension eins. Wegen \(a_i f_i=C_0^2 C_i h_i\in W\) ist (1) auf ihm null. Sein Eingang von \(f_0\) liegt jedoch in \(G_0\) und ist nicht null. Nach Transport hat er auf \(\Omega\) den Wert
\[
 C'_0 Q_0(z)h_0,\qquad h_0=x_1y_2+x_2y_1.
\]
Er liegt nicht in \(W(z')\): Für eine E-Komponente dort wäre \(Q_0(z')\mid Q_0(z)h_0\) nötig. Die beiden Linearformen \(x_0+z^2y_0,\ x_0+z'^2y_0\) sind nicht proportional, und \(h_0\ne0\) ist von \(x_0,y_0\) unabhängig.

**hergeleitet (Prosa)** — Entscheidend ist der zusätzliche Test modulo \(I_2(z')\). Nach Einsetzen der Koszul-Repräsentanten aus AS2 haben **alle** zweiten Bildkoordinaten Vertreter \(C'_0C'_1C'_2g_0\). Im Polynomring mit Variablen \(C'_i,B_i\) haben diese Terme drei ungerade \(C'\)-Exponenten, während der transportierte E-Vektor nur bei \(C'_0\) einen ungeraden Exponenten hat. Auch \(W(z')=\sum_i (C'_0)^2 C'_i G\) hat keinen Term der dreifach ungeraden Parität: Die Inklusion folgt aus AS1, die Gleichheit aus den drei unabhängigen Blöcken von zusammen \(3\dim G=27=s\). Also kann kein nichtnulliger Vertreter \(C'_0C'_1C'_2g_0\) die transportierte Klasse modulo \(W(z')\) treffen. Damit ist \(r_2=1\), \(\rho=\gamma=\beta=0\). Bei \(v=36\) und \(\dim I=27-1=26\) bleiben nach dieser Zahlung \(72-26-1=45\) Dimensionen frei. Dies prüft mehr als die numerische Verträglichkeit: Es benennt die freie Quotientenklasse trotz verschwindender erster Hasse-Ableitung.

## 4. LP-Spielraum und Gestalt eines Gegenbeispiels

**hergeleitet (Prosa)** — Für das Steigungsziel darf in (4) sogar ein positiver Rest bleiben. Direkt aus den Zeilen in `chatgpt-zweiv.md` Anhang A folgt **ohne** hypothetische Zusatzkappe
\[
 25x\ \ge\ 6m+9v+5g+48e+19h^*+10\nu-2\delta_T .
 \tag{5}
\]
Zur Kontrolle: LPQ, \(L\le n+5v\) und \(e_\Omega\le EE\le2R\) geben \(5s\le6(B+R)+q_Y+\delta_T\). Die beiden \(D_S\)-Zeilen geben \(q_Y\le d+q-u_S\le g+2d-\epsilon+\nu\). Mit \(B+R\le\epsilon+\sigma,\ \epsilon\le g+2d,\ \sigma\le g+2d-\nu\) folgt \(5s\le12g+24d-5\nu+\delta_T\). Einsetzen von DIM2 und Eliminieren von \(2d\) mit DIM1 ergibt (5). Ein Optimierungslauf wurde nicht ausgeführt.

**hergeleitet (Prosa)** — Da \(\delta_T=2v+c+\rho+\gamma+\beta-s_1-s_2\) und \(c\le h^*\), wäre für \(125r\ge606m\) schon hinreichend:
\[
 2(\rho+\gamma+\beta-s_1-s_2)
 \ \le\ 5v+5g+48e+17h^*+10\nu .
 \tag{6}
\]
Dann gibt (5) nämlich \(25x\ge6m\) mit \(x=5r-24m\). Auch (6) ist allgemein offen. Bei CopyY generisch und AltS(1,1) ist ihre linke Seite nach (4) nichtpositiv. Sogar der **numerische** Überschuss von CopyY bei \(z=1\), verdoppelt \(108\), liegt unter \(5v=2700\). Das feste Beispiel widerlegt die feste Z2-2-Zeile, nicht jede für das LP hinreichende Abschwächung.

**offen** — Für ein generisches Gegenbeispiel gibt es einen Mechanismus, aber in den beiden Familien keinen positiven Befund: CopyY zeigt, dass volle Brent-Ausgaben mit einem zu großen Koszul-Diagonalraum verträglich sind; AltS zeigt, dass tiefe Normalenrichtungen die Bewegung überleben können. Ein Gegenbeispiel zu Z2-2 müsste **beides bei transzendentem \(z\)** so verbinden, dass die unbezahlten Dimensionen in (4) die verbliebenen beiden Randquotienten übersteigen. Im vollständig fehlerfreien Normalenfall mit injektiver erster Komponentenprojektion fallen \(\rho,\gamma\) weg: Hier müsste gerade der Schnitt \(P(z)\cap B_2(z')\) groß bleiben, obwohl \(z,z'\) unabhängig sind. Außerhalb dieses Falls könnten stattdessen Fehlerkosten oder Tripel mit \(f_0=0\) beitragen. Für ein Gegenbeispiel zur eigentlichen Kappe \(\delta_T\le2v+h^*\) müsste der Überschuss zusätzlich \(h^*-c\) übertreffen. Weder ein einzelner springender Scherwert noch ein einzelner überlebender Hasse-Kern ist dafür ein Indiz ausreichender Größe.

| Aussage | Ergebnis | Marke | Fehlender Schritt |
|---|---|---|---|
| Erste und zweite Randzahlung | \(r_1+r_2\) bezahlt aus den zwei Quotienten des Kokerns | **hergeleitet (Prosa)** | Keiner für diese Teilzahlung |
| CopyY(7) | Generisch \(\mathscr D_K=0\); fest bei 1 fehlen 54 Dimensionen | **hergeleitet (Prosa)** | Verwendete Spezialisierungsränge nicht erneut maschinell erhoben |
| AltS(1,1) | Rang eins durch Schertransport, auch modulo \(I_2(z')\) | **hergeleitet (Prosa)** | Keiner innerhalb des angegebenen Polynomprofils |
| Z2-2 | Exakte Restbilanz (4) | **offen** | \(\rho+\gamma+\dim(P(z)\cap B_2(z'))\le s_1+s_2\) |
| Steigung \(606/125\) | Die schwächere Zeile (6) würde genügen | **offen** | Allgemeine extensive Schranke für denselben unbezahlten Rest |
