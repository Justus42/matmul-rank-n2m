Außerhalb der Stufen, ungeprüft, kein Status.

# Defektpreis und Gleichheit bei zwei binären Ausgaberichtungen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Exakter lokaler Test: Die drei gleichfarbigen Differenzräume dürfen zusammen höchstens eine Dimension des Kerns verfehlen. | hergeleitet | Zwei binäre Ausgabedimensionen, beliebig viele Eingabekanäle |
| \(s\) Kopien einer vollen Zweiermatrix benötigen mindestens \(s-1\) gemeinsame Defektdimensionen. | hergeleitet | Kein Bezug auf eine Breite \(m\) |
| Bei minimalem Defekt zerfällt er entlang dreier fester Kantenrichtungen; bei \(r\) Einheiten Mehrdefekt hat der kantenweise Teil Kodimension höchstens \(2r\). | hergeleitet | Derselbe lokale Kern |
| Bei zwei Kanälen und Defekt eins sind genau 9 von 63 Defektgeraden zulässig; bei drei Kanälen und Defekt zwei genau 147 von 43.435 Räumen. | nachgerechnet | Exakter Lokalkern, keine vollständigen Brent-Zerlegungen |
| Bei \(m=13\) wird die einzige Restspalte in zwei Ausgabeprofilen eingeschränkt. | hergeleitet / Profilarithmetik | IDs 33 und 35 des Zweigs 28/36; kein neuer Gesamtausschluss |

## 1. Exaktes lokales Lemma

**Hergeleitet.** Sei \(V=\mathbb F_2^2\) der Ausgaberaum. Seine drei nichtnulligen Richtungen seien \(h_1,h_2,h_3=h_1+h_2\). Sei \(X\) ein beliebiger linearer Raum und \(E_i=X\otimes\langle h_i\rangle\subset Z=X\otimes V\). Wir suchen einen Raum \(W\subset V\oplus Z\), der von Vektoren \((h_i,z)\) mit \(z\in E_i\) aufgespannt wird, auf \(V\) surjektiv ist und dessen Kern unter der ersten Projektion genau \(0\oplus S\) ist. Setze \(R=\sum_i(S\cap E_i)\).

Dann existiert \(W\) genau dann, wenn
\[
\boxed{\dim S-\dim R\le1.}
\]

Notwendig: Je Richtung sind die Differenzen zweier Hebungen in \(S\cap E_i\). Nach Abzug dieser Differenzen bleibt je Farbe höchstens ein Erzeuger, also höchstens eine Relation über den zweidimensionalen ersten Slot. Hinreichend: Wähle \(z\in S\) mit \(S=R+\langle z\rangle\), ggf. \(z=0\). Schreibe \(z=z_1+z_2+z_3\) mit \(z_i\in E_i\), möglich weil \(E_1+E_2=Z\). Wähle \(W=S+\langle(h_1,z_1),(h_2,z_2)\rangle\). Die Hebung \((h_3,z_3)\) liegt ebenfalls darin. Subtraktion zweier zulässiger Hebungen derselben Farbe erzeugt alle \(S\cap E_i\), die Summe der drei gewählten Hebungen erzeugt \(z\). Also wird ganz \(W\) von zulässigen Vektoren erzeugt. Das ist eine Suffizienz nur für diesen lokalen Raum.

## 2. Der Defektpreis mit beliebig vielen Kanälen

**Hergeleitet.** Setze \(A=\mathbb F_2^s\), \(Z=A\otimes\operatorname{Mat}_2(\mathbb F_2)\). Der feste Anteil des Kerns sei \(S_0=A\otimes\langle I_2\rangle\subset S\). Sei \(D=S/S_0\) mit \(\dim D=\delta\). \(\bar E_i\) bezeichne jetzt die Bilder der zweidimensionalen einseitigen Räume in \(\operatorname{Mat}_2/\langle I_2\rangle\), jeweils vor dem Tensorieren mit \(A\). Die drei \(\bar E_i\) sind Koordinatenebenen bezüglich ihrer drei paarweisen Schnittgeraden \(\lambda_{12},\lambda_{23},\lambda_{31}\).

Direkte Koordinatenkontrolle: In Spaltenkodierung ist \(I_2=9\), die Quotientenrepräsentanten der drei Schnittgeraden sind \(1,3,5\); sie sind unabhängig im Quotienten. Die beiden Hebungen jeder Schnittgeraden in den beteiligten Farben unterscheiden sich um \(I_2\). Jede Farbe projiziert injektiv, da \(I_2\) Rang zwei hat.

Schreibe \(D_i=D\cap(A\otimes\bar E_i)\). Der Relationsraum \(L\) ist der Kern der Summenabbildung auf \(D_1\oplus D_2\oplus D_3\). In Kantenkoordinaten ist eine Relation eindeutig durch \((a,b,c)\in A^3\) beschrieben, mit Zeilen \((a,0,c),(a,b,0),(0,b,c)\). Die Summe der drei eindeutigen gleichfarbigen Hebungen ist \(I_2\) mal \(\Phi(a,b,c)=a+b+c\). Daher folgt aus Rang–Nullität
\[
\operatorname{codim}_S R=
 \underbrace{\delta-\dim(D_1+D_2+D_3)}_{\text{nicht von Farben erreicht}}
 +\underbrace{s-\operatorname{rk}\Phi}_{\text{nicht im festen Anteil repariert}}. \tag{1}
\]
Zusammen mit §1 ist (1) ein exakter Test für beliebigen Defekt.

Über \(\mathbb F_4\), mit \(\omega^2+\omega+1=0\), ist
\[
(a,b,c)\longmapsto (1+\omega)a\ \oplus\ \omega b\ \oplus\ c
\]
eine Injektion \(L_{\mathbb F_4}\to D_{\mathbb F_4}\). Es handelt sich um die erste Relationszeile plus \(\omega\) mal die zweite. Folglich \(\dim L\le\delta\). Der zweite Summand in (1) ist bei Realisierbarkeit höchstens eins; daher \(\operatorname{rk}\Phi\ge s-1\) und \(\delta\ge s-1\).

## 3. Stabilität und scharfe Gleichheit

**Hergeleitet.** Sei \(D^\square\) der Spann der drei Schnitte von \(D\) mit den einzelnen Kantenachsen. Setze \(k=\delta-\dim L\). Über \(\mathbb F_4\) sei \(B\) das Bild der obigen Injektion. Seine konjugierte Einbettung erhält man durch einen Diagonaloperator \(T\) mit drei verschiedenen Eigenwerten \(\omega^2,\omega,1\); insbesondere liegen \(B\) und \(TB\) beide in \(D_{\mathbb F_4}\). Für \(x\in B\) ist \(Tx\in D_{\mathbb F_4}\); die zusätzliche Forderung \(Tx\in B\) hat daher höchstens \(k\) unabhängige Bedingungen. Für die verbleibenden mindestens \(\delta-2k\) Dimensionen liegen \(x,Tx,T^2x\) in \(D_{\mathbb F_4}\). Die Projektoren auf die drei Achsen sind Polynome in \(T\) vom Grad höchstens zwei. Also liegt jede Achsenkomponente schon in \(D_{\mathbb F_4}\). Schnitte, Summen und deren Dimensionen gehen mit Körpererweiterung mit; damit
\[
 \operatorname{codim}_D D^\square\le2k\le2\bigl(\delta-(s-1)\bigr)
\]
für realisierbare Daten.

Bei \(\delta=s-1\) ist folglich \(D=\bigoplus_{e\in\{12,23,31\}}\lambda_e\otimes U_e\). Dann ist \(D_1+D_2+D_3=D\) und \(\operatorname{im}\Phi=U_{12}+U_{23}+U_{31}\). Da \(\sum_e\dim U_e=s-1\), ist (1) genau dann höchstens eins, wenn diese drei **Kanalräume** sich direkt zu einer Hyperebene von \(A\) summieren. Das liefert zugleich Beispiele bei jeder Kanalzahl (eine Kante trägt eine ganze Hyperebene, die anderen tragen null) und zeigt die Schärfe.

## 4. Wo sich das einsetzen lässt

**Übernommen.** `chatgpt-3213-doppelraum.md` §1 (vorheriger Bericht) und `erkundung/moonshots/3213-fanokern/antigravity-ungesaettigte-profile.md` §1 liefern im exakt gespaltenen Fano-Schnitt die Normalzeilen-Identifikation. Der durch die bekannte Eingabefaser erzeugte innere Raum ist \(M\oplus M\); die nicht von ihr erreichten rechten Eingabedimensionen liefern die zusätzlichen Richtungen in \(S\). Die Identifikation hängt an den unabhängigen Gruppenausgaben, nicht an der Zahl 13. Ist \(M\) eindimensional mit Erzeuger vom Rang zwei, ist dies nach Basiswechsel der Fall \(s=2\) oben. Gibt es genau eine zusätzliche Eingabedimension, muss der Defekt **wirklich** Dimension eins haben; pro Kanal sind seine beiden Matrizen modulo \(M\) entweder null oder derselbe feste Kantenrepräsentant. Insbesondere kann eine Restspalte nicht zwei unabhängige Klassen reparieren.

**Nachgerechnet.** An den 111 geerbten Ausgabeprofilen von 28/36 betrifft die Spezialisierung genau ID 33 mit \(g=(6,2,2)\) und ID 35 mit \(g=(4,4,2)\), je in der dritten Farbe. In beiden ist der Ausgaberaum zweidimensional, der einseitige Raum höchstens eindimensional und wegen voller Ausgabespannung durch eine Rang-zwei-Matrix erzeugt. Es gibt je eine nicht erfasste rechte Dimension. Lokaler Zulässigkeitstest: 9 statt 63 Defektgeraden; keine Aussage, dass diese neun global mit den anderen Farben zusammenpassen.

**Hergeleitet, Übertragungsbedingung.** Bei beliebigem \(m\) ist der Satz anwendbar, sobald ein lokaler Brent-Kern mit zwei binären Ausgabedimensionen und identischen Rang-zwei-Kanälen identifiziert ist. Ein Quotient aus größerem Ausgaberaum ist nur dann ohne Zusatzdefekt zulässig, wenn entlang gemeinsam benutzter Ausgaberichtungen gekürzt wird (vorheriger Bericht, §2). Bei größerem linken Raum darf man die linken Auswertungen auf zwei Koordinaten projizieren, wenn der volle Zweierkanal dabei erhalten bleibt; die erste Ausgabekomponente bleibt unverändert, daher erhält man genau das Bild des bisherigen Kerns. Das ist ein möglicher Anschluss an \(\langle n,2,m\rangle\), kein Nachweis, dass alle Restprofile solche Kerne haben.

**Nachgerechnet.** `node pruefer.cjs` im Anhang. Bei \(s=2,\delta=1\) vergleicht der Prüfer den Kantenfilter mit einer vollständigen Enumeration der beiden Hebungen. Bei \(s=3,\delta=2\) vergleicht er für alle 43.435 Defekträume den exakten Dimensionsfilter mit der Gleichheitsform. Die Stabilitätsschranke wird in denselben Fällen über vollständige Unterraumzählung kontrolliert.

