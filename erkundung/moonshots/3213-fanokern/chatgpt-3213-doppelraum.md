Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer Dreizehner: zwei Eingangshälften, dieselben Ausgaberichtungen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesend, keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Ein gemeinsamer Rang-eins-Erzeugerraum lässt sich entlang jeder **tatsächlich benutzten** Ausgaberichtung kürzen; die beiden Restkopien bleiben dabei exakt. | hergeleitet | Lineare Algebra, beliebige Dimension |
| Hat der einseitige Raum Dimension höchstens drei, kann er nicht mehr unabhängige Ausgaberichtungen als seine eigene Dimension versorgen. | hergeleitet / nachgerechnet | Binäre, zweifach gekoppelte Gruppen mit exakter Normalzeile und voller Eingabefaser |
| **26 weitere Ausgabeprofile fallen: 137 → 111.** | nachgerechnet aus dem neuen Satz | Zweig 28/36; keine der 16 Breiten-/Kernzeilen fällt ganz |
| Der binäre 64er ist damit nicht widerlegt. | Geltungsbereich | Keine Aussage über die anderen Randlängen |

## 1. Übernommene Eingänge und der lokale Raum

**Übernommen.** `chatgpt-3213-ausgabequotient.md` §3 und `antigravity-ungesaettigte-profile.md` §1 liefern im Zweig 28/36: drei Außengruppen; \(Y=R_1\oplus R_2\oplus R_3\); \(Y_j=\bigoplus_{i\ne j}R_i\); \(G=\bigoplus G_j=H\otimes U\) mit \(\dim H=2,\dim U=t=5\); \(\dim G_j=g_j\); unabhängige Gruppenausgaben mit Normalraum \(N\otimes Y_j\). Die Innenterme verschwinden auf den Schnitten mit rechten Spalten in \(U\). Die Zählgrundlage sind die 137 Ausgabeprofile aus `antigravity-zweig-28-36-k4.md` §3.3, mit dessen Ausschlüssen als Eingängen. Alle Pfade liegen unter `erkundung/moonshots/3213-fanokern/`.

**Hergeleitet.** Fixiere eine Gruppe \(j\) und schreibe \(G_j\) jetzt als \(V\). Bezeichne die anderen Farben mit \(i,k\). Setze
\[
E_j=p_i(U)\oplus p_k(U),\qquad
M=\{\,H\to V,\quad h\mapsto\pi_j(h\otimes u):u\in U\,\}.
\]
\(\pi_j\) ist der Direktprojektor auf \(G_j\) in \(G\). \(M\subset H^*\otimes V\) spannt ausgangsseitig ganz \(V\), da \(G=H\otimes U\). Für \(u\in K_i\oplus K_k\) verschwindet die Abbildung, weil \(H\otimes K_i\subseteq G_i\) und \(H\otimes K_k\subseteq G_k\). Also
\[
\dim M\le b_j=t-K+k_j,\qquad K=\sum k_i.
\]

Auf \(p_i(U)\) und \(p_k(U)\) ist die innere Gruppenausgabe durch Brent festgelegt, denn die inneren Ausgaben der drei Gruppen sind direkt. Die beiden linken Auswertungen \(A_H\xi_i,A_H\xi_k\) sind unabhängig. Der Raum der inneren Abbildungen \(A_H\mapsto F_j(A_H,z)\) für \(z\in E_j\) ist daher **genau** \(M\oplus M\) in den getrennten linken Slots. Im Folgenden wird \(E_j=Y_j\) vorausgesetzt.

Setze \(Z=H^*\otimes V\). Für jeden Gruppenterm normalisiere die feste Farbe zu 1 und schreibe den Spaltenvektor \((h_s,a_s\otimes h_s,b_s\otimes h_s)\) in \(V\oplus Z\oplus Z\), mit \(h_s\) der inneren Ausgabe und \(a_s,b_s\in H^*\) den linken Teilformen. Sei \(W\) der Spann dieser Vektoren. Die erste Projektion ist surjektiv auf \(V\), und
\[
 W\cap(0\oplus Z\oplus Z)=0\oplus M\oplus M. \tag{1}
\]
Denn die Gruppenausgaben sind eine Basis. Eine Koeffizientenkombination mit \(\sum c_s h_s=0\) ist genau eine reine Normalzeilenausgabe. Für diese Kombination gibt es durch Brent im Normalzeilenschnitt ein \(z\in Y_j\) mit Koeffizienten \(c_s=\beta_s(z)\). In den zwei weiteren Slots erhält man die eben berechneten inneren Abbildungen, also \(M\oplus M\). Umgekehrt entstehen alle diese Abbildungen so. Hier werden die Normalzeilen nicht gleich null gesetzt: Sie identifizieren den **ganzen Kern** in (1).

## 2. Kürzung an gemeinsam benutzten Richtungen

**Hergeleitet.** Eine Richtung \(h\ne0\) heißt aktiv, wenn \(W\) einen Vektor \((h,a\otimes h,b\otimes h)\) enthält. Die aktiven \(h\) spannen \(V\), weil die Originalerzeuger \(W\) aufspannen. Sei \(L\le V\) von aktiven Richtungen erzeugt. Kürzt man \(V\) in allen drei Slots nach \(L\), erfüllt das Bild von \(W\) wieder (1), jetzt mit dem Bild von \(M\). In der Tat: Hat ein Vektor von \(W\) erste Komponente in \(L\), kann man eine Linearkombination aktiver Rang-eins-Hebungen mit derselben ersten Komponente abziehen. Alle drei Komponenten dieser Hebungen liegen über \(L\), ihr Bild verschwindet daher insgesamt. Der Rest liegt im ursprünglichen Kern (1). Die andere Inklusion folgt durch Abbildung dieses Kerns. **Ein beliebiger Quotient nach einer nicht als aktiv belegten Richtung darf nicht verwendet werden**: Er kann zusätzliche erste Nullkomponenten erzeugen und den Test verfälschen.

Sei \(R\) der Spann der Rang-eins-Matrizen in \(M\). Zwei Erzeuger mit demselben \(h\) unterscheiden sich in \(0\oplus R\oplus R\). Also braucht man mindestens
\[
g+2(\dim M-\dim R)
\]
aktive Richtungen, wobei \(g=\dim V\). Gibt es **keine** aktive Richtung im Ausgabespann von \(R\), sind nicht einmal solche Differenzen möglich, und man braucht \(g+2\dim M\) verschiedene aktive Richtungen. Diese Grenzen betreffen dieselben Richtungen in beiden Slots, nicht zwei getrennte Rangsummen.

## 3. Warum kleine einseitige Räume nicht genügen

**Hergeleitet, \(g=2\).** Für \(\dim M=1\) und vollen Ausgabespann hat der Erzeuger von \(M\) Rang zwei. Dann ist \(R=0\); vier nötige aktive Richtungen passen nicht in die drei binären Möglichkeiten. \(\dim M=0\) ist nicht ausgangskonzis.

**Hergeleitet / nachgerechnet, \(g=3\).** Der Prüfer enumeriert alle Unterräume von \(H^*\otimes\mathbb F_2^3\) bis auf \(\mathrm{GL}(H)\times\mathrm{GL}(V)\). Nur der volle Ausgabespann wird betrachtet. Hier ist (1) **genau dann** realisierbar, wenn \(M\) von Rang-eins-Matrizen erzeugt wird. Zur Vollständigkeit des Tests: Jedes \(W\) mit (1) ist durch zwei lineare Hebungen \(V\to Z/M\) parametrisiert. Für jedes \(h\ne0\) bestimmt man, ob beide Werte Rang-eins-Repräsentanten der Form \(a\otimes h\) zulassen. Je aktivem \(h\) genügt ein gemeinsamer Erzeuger; hinzu kommen genau die Differenzen aus \(M\cap(H^*\otimes h)\) in beiden Slots. Nur die Differenzen **aktiver** \(h\) werden hinzugefügt. Der Rangtest prüft exakt, ob ihr Spann \(g+2\dim M\) erreicht. Wenn \(R=M\), liefern die Nullhebungen sofort einen Zeugen. Es folgen insbesondere \(\dim M\ge3\) und der Ausschluss aller zwei- und dreidimensionalen nicht rang-eins-erzeugten Typen bei \(g=3\).

**Hergeleitet / nachgerechnet, \(g=4,\ \dim M\le3\).** Eine aktive Richtung muss nach Kürzung den \(g=3\)-Test bestehen, also muss das Bild von \(M\) in \(H^*\otimes(V/\langle h\rangle)\) rang-eins-erzeugt sein. Der Prüfer enumeriert die originalen Unterräume in Dimension acht, dedupliziert über den vollständigen Spann, und testet dieses Kriterium für alle 15 Richtungen. Bei \(\dim M=2\) überlebt kein Raum die Richtungszahl und Spannbedingung. Bei Dimension drei überleben zunächst 17.640 ausgangskonzise Unterräume. In **jedem** dieser Räume gilt \(\dim R=2\), der Ausgabespann von \(R\) hat Dimension zwei, und keine zulässige Richtung liegt darin; der Prüfer bestätigt höchstens neun zulässige Richtungen. Damit bräuchte man zehn tatsächlich aktive Richtungen, hat aber höchstens neun.

**Hergeleitet, Erklärung der Neun.** Für einen solchen letzten Raum schreibe \(M=R\oplus\langle T\rangle\) und \(V=V_R\oplus T(H)\); die Summe ist direkt, da \(\dim V=4\), \(\dim V_R=2\) und \(\dim T(H)\le2\). Eine Richtung \(h=r+T(v)\) außerhalb \(V_R\), \(v\ne0\), kann nur dann zulässig sein, wenn \(r\in R(v)=\{Q(v):Q\in R\}\): Im Quotienten muss mindestens ein \(T+Q\) Rang eins haben, sonst erzeugen die reinen \(R\)-Bilder den Quotienten nicht. Eine solche Rang-eins-Senkung braucht \((T+Q)(v)=h\). Die zwei unabhängigen Rang-eins-Erzeuger von \(R\) haben entweder dieselbe Linksform oder zwei verschiedene. Die drei möglichen nichtnulligen \(v\) geben im ersten Fall Größen \(1,4,4\), im zweiten \(2,2,4\). Richtungen in \(V_R\) können nicht zulässig sein, da sie in der Projektion keinen \(T+Q\) im Rang senken. Damit ist das Maximum \(9\).

**Hergeleitet, beliebiges \(g\).** Ist \(\dim M=d\le3\), aber \(g>d\), kürze an aktiven Richtungen bis auf Ausgabedimension \(d+1\). Der Bildraum von \(M\) wird nicht größer. Für \(d=1,2,3\) scheitert die Kürzung an den Fällen \(g=2,3,4\); \(d=0\) ist trivial. Im Dreifarbenmodell folgt daher bei voller Eingabefaser und \(b_j=t-K+k_j\le3\):
\[
\boxed{g_j\le b_j.}
\]

## 4. Wirkung bei m = 13 und Grenze

**Nachgerechnet.** Vollständige Faser ist die Gleichheit \(d_j=\dim Y_j=2t-K+k_j\). Dies und \(b_j\le3\) sind im Prüfer mit den übernommenen Vorfiltern verzahnt:

| Breiten-/Kern-ID | Ausgabeprofile vorher | danach |
|---:|---:|---:|
| 40 | 15 | 9 |
| 42 | 9 | 5 |
| 44 | 14 | 11 |
| 45 | 15 | 12 |
| 46 | 16 | 10 |
| 47 | 16 | 12 |
| übrige zehn IDs | 67 | 67 |
| **Summe** | **137** | **111** |

Kein voller Breiten-/Kernfall fällt. Bei vorhandenen Restspalten \(Y_j/E_j\) ist der Kern in (1) größer als der bekannte Teil \(M\oplus M\). Ohne Kontrolle dieses zusätzlichen Raums trägt der neue Ausschluss dort nicht. Der nächste konkrete Test ist deshalb **eine einzige Restspalte**: Sie kann dem Kern höchstens eine Richtung hinzufügen. Zu prüfen ist, ob deren beide Komponenten gleichzeitig die fehlenden Rang-eins-Erzeuger liefern können, wenn sie zugleich in den gekoppelten Normalzeilenschnitten der anderen Gruppen vorkommen. Für \(b_j\ge4\) ist hier ebenfalls keine Schranke \(g_j\le b_j\) gezeigt.

Reproduktion: `node pruefer.cjs` im Anhang. Der Prüfer unterscheidet den exakten lokalen Lift-Test (\(g=3\)), die notwendige Richtungsprüfung (\(g=4\)) und reine Profilarithmetik. Die Vierdimensionalen, die den notwendigen Vorfilter erreichen, werden **nicht** als positive Lift-Zeugen gezählt.

