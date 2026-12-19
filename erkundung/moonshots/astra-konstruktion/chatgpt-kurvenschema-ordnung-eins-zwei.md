Außerhalb der Stufen, ungeprüft, kein Status.

# Kurvenschema: Ordnung eins und Ordnung zwei mit höchstens einer Blattrelation

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Ordnung eins: Bei \(np>n+p\) ist ein Schema mit höchstens \(n+p\) Blättern unmöglich. | hergeleitet, Prosabeweis | Unabhängig gegenlesen |
| Ordnung zwei: Bei höchstens einer Blattrelation ist der Rang der Koeffizientenabbildung höchstens \(N+1\), bei unabhängigen Blättern höchstens \(N\). | hergeleitet, Prosabeweis | Insbesondere die gemischten Fälle und Blätter außerhalb der Relation gegenlesen |
| Damit fallen in Ordnung zwei mit \(N=n+p\) und höchstens einer Relation insbesondere \((4,2)\) und \((3,3)\). | hergeleitet | \((3,2)\) liegt bei einer Relation genau am Dimensionsrand; zwei oder mehr Relationen bleiben offen. |
| Keine Untergrenze für den allgemeinen zweiten Rangterm. | offen | Andere Bauarten, höhere Ordnung und weitere Blattrelationen werden nicht erfasst. |

**Übernommen (Quelle):** Ausgangsmodell ist Fables Kurvenschema in [fable-zweiter-term.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/claude/fable-zweiter-term.md); die frühere numerische Suche ist in [opus-kurvenschema-32m.md](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/moonshots/astra-konstruktion/opus-kurvenschema-32m.md) dokumentiert. Die folgenden Ausschlüsse sind keine Folgerungen aus der Suche. Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

## 1. Konventionen

**Hergeleitet.** Wir arbeiten in Charakteristik null über \(F=K(t)\) mit \(\partial=d/dt\). Das Eingabesymbol \(A\) ist konstant unter der Ableitung, wird aber nach der Bildung aller Koeffizienten als \(np\)-dimensionale Variable über \(F\) aufgefasst. Ein Blatt hat Wertform \(x_c(A)\), linke Faktoren \(\alpha_{i,c}\in F^n\) und rechte Faktoren \(\beta_{j,c}\in F^p\). Die Operatoren stehen links in der Form \(\sum_i\partial^i\alpha_{i,c}\), rechts in der Form \(\sum_j\beta_{j,c}^{\top}\partial^j\). Schreibe \(M_{ij}=\sum_c x_c\,\alpha_{i,c}\beta_{j,c}^{\top}\). Im Folgenden stehen Vektorprodukte ohne Transpositionszeichen für äußere Produkte. Die Koeffizienten von positiven Potenzen von \(\partial\) müssen verschwinden; der Koeffizient zu \(\partial^0\) muss \(A\) ergeben oder nach einem invertierbaren äußeren Basiswechsel eine volle lineare Abbildung von Rang \(np\).

**Hergeleitet.** Sei \(E=\langle x_c\rangle_F\), \(r=\dim E\), \(R=\{\lambda\in F^N:\sum_c\lambda_c x_c=0\}\), \(k=N-r\). Ein Koeffiziententensor \(\sum_c x_c G_c=0\) bedeutet, dass jede Koordinatenzeile der \(G_c\) in \(R\) liegt. Blätter mit \(x_c=0\) kann man löschen; ebenso ganz unbenutzte Blätter. Ein Strich bezeichnet die Ableitung, ein Überstrich bei einem Vektor die Projektion nach einer angegebenen Faktorgeraden. „Modulo \(E\)“ projiziert nur die Koeffizientenformen auf der \(A\)-Seite. Die Endabbildung hat höchstens Rang \(r\) plus die Dimension eines räumlichen Trägers für ihren Anteil modulo \(E\).

**Hergeleitet.** Ein rationaler äußerer Basiswechsel ist erlaubt: Transformiere \(W,V\) durch äußere Multiplikation und schreibe sie wieder in der angegebenen Normalform. Das ändert die Zielabbildung nur invertierbar und erhöht die Operatorordnung nicht. Gemeinsame führende Faktorgeraden werden so zu konstanten Vektoren \(a,b\). Wird auch eine zweite Richtung im jeweiligen Quotienten gebraucht, wähle gleichzeitig eine konstante Hebung dafür. Die bei der Rücknormalisierung auftretenden Ableitungen des Basiswechsels auf den führenden Vektoren verschwinden, wenn deren Bilder konstant gewählt sind; insbesondere ändern sie die verwendeten Nebenfaktoren modulo \(a,b\) nicht. Blattweise darf man sämtliche \(\alpha\) mit einem Skalar und sämtliche \(\beta\) invers skalieren: Jeder Leibnizterm hängt vom unveränderten Produkt \(x_c\alpha_{i,c}\beta_{j,c}^{\top}\) ab.

## 2. Ordnung eins

**Hergeleitet.** Die Gleichungen sind \(M_{11}=0,\ M_{10}+M_{01}=0,\ A=M_{00}+M_{10}'\). Setze \(B_c=\alpha_{1,c}\beta_{1,c}\), \(U_c=\alpha_{1,c}\beta_{0,c}\), \(V_c=\alpha_{0,c}\beta_{1,c}\), \(C_c=U_c+V_c\). Die Koordinatenzeilen von \(B\) und \(C\) liegen in \(R\). Für die Ableitungsrichtung modulo \(E\) genügt es, die Abbildung \(y\mapsto\sum_c y_cU_c\) auf \(R^\perp\) zu untersuchen: Ableiten jeder Relation \(\sum \lambda_c x_c=0\) ergibt \(\sum\lambda_c x'_c=0\bmod E\). Generell liefern \(E+E'\) höchstens \(2r\) Richtungen, weil die Ableitungen einer Basis von \(E\) modulo \(E\) den zusätzlichen Raum aufspannen.

**Hergeleitet.** Für \(k\le2\) hat die Abbildung auf \(R^\perp\) höchstens Rang \(k\). Falls \(B=0\), ist für jedes Blatt \(U_c=C_c\) oder \(U_c=0\), da einer der beiden führenden Faktoren null ist. Dies gibt Rang \(\le k\). Falls \(k=1\) und \(B\ne0\), schreibe \(B_c=\lambda_c ab,\ C_c=\lambda_c M\). Auf dem Träger von \(\lambda\) normiere \(\alpha_1=a,\beta_1=\lambda_c b\); modulo der rechten Geraden \(b\) ist \(U_c\) proportional zu \(\lambda_c\). Außerhalb ist \(U_c=0\). Daher bleibt auf \(R^\perp\) nur \(Fab\). Derselbe Schluss gilt gruppenweise, wenn \(k=2\), der \(B\)-Spann zwei Rang-eins-Strahlen besitzt und keine weiteren: Die beiden Gruppenkoordinaten von \(B\) bilden dann eine Basis von \(R\) mit disjunkten Trägern, und auf jeder Gruppe gilt der eben geführte Beweis.

**Hergeleitet.** Hat der zweidimensionale \(B\)-Spann mindestens drei Rang-eins-Strahlen, ist jede quadratische Minore auf dem ganzen Stift null (drei projektive Nullstellen). Er besitzt somit einen gemeinsamen linken oder rechten Faktor: Zwei nichtproportionale Rang-eins-Matrizen mit unabhängigen Faktoren auf beiden Seiten hätten eine Summe vom Rang zwei. Beim gemeinsamen linken Faktor normiere \(\alpha_1=a,\beta_1=b_c\) auf den aktiven Blättern. Koordinaten von \(b_c\) füllen \(R\), also ist \(C_c\) linear in \(b_c\); Blätter mit \(B_c=0\) haben \(C_c=U_c=0\). Modulo \(a\) ist \(C_c=\bar\alpha_{0,c}b_c\). Komponentenweise auf dem zweidimensionalen \(b_c\)-Raum ist dies eine lineare Abbildung mit mindestens drei Eigenrichtungen, also ein Skalar. Folglich ist \(\bar\alpha_{0,c}\) konstant. Auf \(R^\perp\) hat man \(U=-V\), und \(V\) liegt dort nach Wegfall seines konstanten Quotientenanteils in \(a\otimes\langle b_c\rangle\), Dimension zwei. Gemeinsamer rechter Faktor: transponieren und \(U,V\) tauschen.

**Hergeleitet.** Bleibt bei \(k=2\) ein eindimensionaler \(B\)-Spann. Schreibe \(B_c=\lambda_c ab,\ C_c=\lambda_c M+\mu_c N_1\) für eine Basis \(\lambda,\mu\) von \(R\). Ist \(\mu_c/\lambda_c\) auf dem aktiven Träger konstant, ziehe das Vielfache von \(\lambda\) ab; dann ist die erste Gruppe der Einkanal-Fall und die inaktive liefert höchstens eine Richtung. Andernfalls erzwingen zwei verschiedene Quotienten, dass \(M,N_1\in a\otimes F^p+F^n\otimes b\). Wenn auf einem inaktiven Blatt \(\mu_c\ne0\) ist, hat \(N_1\) Rang höchstens eins; daher liegt \(N_1\) in einer der beiden Faktorflächen. Auf \(R^\perp\) stammt \(U\bmod a\) nur von inaktiven Blättern mit \(U=C\), also aus \(F(N_1\bmod a)\); \(U\bmod b=-V\bmod b\) stammt nur von inaktiven Blättern mit \(V=C\), also aus \(F(N_1\bmod b)\). Einer der Quotienten ist null, der gemeinsame Kern ist \(Fab\). Gibt es kein inaktives Blatt mit \(\mu_c\ne0\), verschwinden beide Quotienten. Das beendet den Rang-zwei-Fall.

**Hergeleitet.** Bei \(k\le2\) folgt \(\operatorname{rk} A\le r+k=N\). Bei \(k\ge3\) und \(N\le n+p\) folgt \(\operatorname{rk} A\le2r\le2(n+p-3)<np\) für \(n,p\ge2,\ np>n+p\). Damit ist Ordnung eins in diesem Bereich ausgeschlossen.

## 3. Ordnung zwei: Gleichungen und unabhängige Blätter

**Hergeleitet.** Leibniz und Elimination der höheren Koeffizienten geben der Reihe nach
\[
M_{22}=0,\quad M_{21}+M_{12}=0,\quad
M_{21}'+M_{20}+M_{11}+M_{02}=0,\quad
M_{20}'-M_{02}'+M_{10}+M_{01}=0,\quad
A=M_{20}''+M_{10}'+M_{00}.
\]
Zur Vorzeichenkontrolle: Der rohe Koeffizient zu \(\partial\) ist \(M_{21}''+2M_{20}'+M_{11}'+M_{10}+M_{01}\). Die dritte Gleichung liefert die vierte. Falls \(k=0\), verschwindet jedes führende Produkt einzeln: erst Gesamtordnung vier, dann drei, dann zwei, dann eins. Denn pro Blatt ist das Produkt der beiden jeweils höchsten nichtnull Faktoren eindeutig. Es bleibt nur der Wertanteil, Rang \(\le N\).

**Hergeleitet.** Sei nun \(k=1\), \(\lambda\) die Relation und \(S=\{c:\lambda_c\ne0\}\). Die Blätter außerhalb \(S\) sind einzeln unabhängige Wertformen, und \(E=E_S\oplus\langle x_c:c\notin S\rangle\). Wenn dort die wahre Gesamtordnung höchstens zwei ist, heißen die Typen \(\mathrm A=(2,0),\ \mathrm B=(1,1),\ \mathrm C=(0,2)\), daneben \(\mathrm D\) für Gesamtordnung \(\le1\). Bei Typ B mit führendem Produkt \(\ne0\) proportional zu \(H=ab\) liegt \(M_{10}\) links in \(a\), \(M_{01}\) rechts in \(b\) (jeweils blattweise). Bei Typ A ist \(M_{01}=0\), bei Typ C \(M_{10}=0\); bei Typ D ist höchstens einer dieser beiden Summanden nichtnull. Diese Beobachtung wird unten für die Außenkoordinaten verwendet.

## 4. Ordnung vier kommt blattweise vor

**Hergeleitet.** \(M_{22}=0\) erzwingt auf \(S\) das führende Produkt \(\lambda_c H\); es ist außerhalb \(S\) null. Auf \(S\) normiere \(\alpha_2=a,\ \beta_2=\lambda_c b\). Die Gleichung zu \(\partial^3\) ergibt \(\alpha_1=a_1+\eta_c a,\ \beta_1=\lambda_c(b_1-\eta_c b)\). Tatsächlich ist \(\alpha_1 b+a\beta_1/\lambda_c\) konstant; die Mehrdeutigkeit in seiner Zerlegung ist genau die \(H\)-Komponente. Wähle die Hebungen \(a_1,b_1\) in konstantem äußeren Rahmen. Schreibe \(J=ab_1,\ K_1=a_1b,\ Z=a_1b_1,\ g=\sum_S\lambda_c\eta_c x_c,\ T=\sum_S\lambda_c\eta_c^2x_c\). Dann \(M_{21}=-Hg\); außerhalb \(S\) ist die wahre Ordnung höchstens zwei.

**Hergeleitet.** Die Gleichung zu \(\partial^2\) gibt \(g'\in E\). Schreibe \(g'=g'_S+e_{\mathrm A}+e_{\mathrm B}+e_{\mathrm C}\) mit Außenanteilen nach Typ; bei D ist der Koeffizient null. Das führende Außenprodukt der Ordnung zwei ist \(H\) mal der jeweilige Koeffizient von \(g'\). Setze \(F_0=\sum_S x_c\beta_{0,c},\ G_0=\sum_S\lambda_c x_c\alpha_{0,c}\). Projektion der Gleichung zu \(\partial^2\) nach den Faktorgeraden ergibt \(F_0=-b_1g+bf,\ G_0=a_1g+ah\); der \(H\)-Anteil ergibt \(f+h=T+g'_S\). Mit \(f_*=f+e_{\mathrm A}, h_*=h+e_{\mathrm C}\) gilt daher
\[
M_{20}=-Jg+Hf_*,\qquad M_{02}=K_1g+Hh_*,\qquad f_*+h_*=T+g'-e_{\mathrm B}.
\]

**Hergeleitet.** Die Gleichung zu \(\partial\) ergibt \(C_1:=M_{10}+M_{01}=(J+K_1)g'-H(f_*-h_*)'\), also \((f_*-h_*)'\in E\). Modulo der linken Geraden \(a\) liefert \(M_{10}\) auf \(S\) den Ausdruck \(-Zg+K_1 f\); außen kommt nur \(K_1e_{\mathrm A}\) hinzu, nach der Typenregel aus §3 und \(C_1\). Modulo der rechten Geraden \(b\) ist auf \(S\) der Anteil von \(M_{01}\) gleich \(Zg+Jh\). Somit liefert \(M_{10}\) dort \(-Zg+J(g'_S-h)=-Zg+J(f-T)\). Außen liefert \(M_{10}\bmod b\) den Anteil \(J(e_{\mathrm A}+e_{\mathrm B})\): bei A ist dieser Ausdruck null, weil \(M_{10}\) rechts bereits in \(b\) liegt und \(C_1=M_{10}\); bei B folgt er aus \(M_{01}\bmod b=0\); C trägt nichts bei. Typ D trägt zu beiden Projektionen nichts bei, weil \(C_1\) dort ein Vielfaches von \(H\) ist. Zusammen:
\[
M_{10}\equiv -Zg+(J+K_1)f_*-J(T-e_{\mathrm B})\pmod{H}.
\]

**Hergeleitet.** Für die Zielabbildung folgt nach Ableitung außerhalb \(E\): Der Anteil \(-Zg'\) verschwindet. Die Gleichungen \((f_*-h_*)'\in E\) und \(f_*+h_*=T+g'-e_{\mathrm B}\) geben \((T-e_{\mathrm B})'+g''\equiv2f_*'\bmod E\). Addiert man \(M_{20}''\), bleiben nur \(H\) und \(K_1-J\). Also Rang \(\le r+2=N+1\).

## 5. Gemischter Fall: Ordnung vier verschwindet blattweise, Ordnung drei nicht

**Hergeleitet.** Das führende Produkt der Ordnung drei auf \(S\) ist wieder \(\lambda_cH\). Die beiden möglichen Typen sind \(\mathrm L=(2,1)\) und \(\mathrm R=(1,2)\). Nach Normierung: L hat \(\alpha_2=a,\beta_1=\lambda_c b,\alpha_1=t_c,\beta_0=\lambda_c f_c\); R hat \(\alpha_1=a,\beta_2=\lambda_c b,\alpha_0=t_c,\beta_1=\lambda_c u_c\). Setze \(g=\sum_{\mathrm L}\lambda_c x_c=-\sum_{\mathrm R}\lambda_c x_c\); daher \(M_{21}=Hg\), und die Gleichung zu \(\partial^2\) gibt \(g'\in E\). Beide Typen müssen in diesem eigentlichen Mischfall vorkommen. Falls einer fehlt, ist \(g=0\); dieselben Rechnungen unten gelten dann mit der leeren Summe. Außerhalb \(S\) ist der führende Term der Ordnung zwei \(-k_cH\), wobei \(k_c\) die jeweilige Koordinate von \(g'\) ist. Setze \(g'_{\mathrm A},g'_{\mathrm B},g'_{\mathrm C}\) für die drei Außenanteile von \(g'\); D hat null Koordinate.

**Hergeleitet.** Projiziere die Gleichung zu \(\partial^2\) zuerst links modulo \(a\), dann separat rechts modulo \(b\). Man erhält
\[
\sum_S\lambda_c x_c\,\bar t_c=0,\qquad
\sum_{\mathrm L}\lambda_c x_c\,\bar f_c+
\sum_{\mathrm R}\lambda_c x_c\,\bar u_c=0.
\]
Da die Relation eindeutig ist und auf \(S\) kein \(\lambda_c\) null ist, sind \(\bar t_c=\bar d\) und \(\bar f_c=\bar u_c=\bar e\) jeweils **gemeinsam auf ganz \(S\)**. Wähle konstante Hebungen \(d,e\), auch wenn einer der Quotienten null ist. Damit ist der zuvor offene Nullproduktfall enthalten: Ist \(\bar d\otimes\bar e=0\), so verschwindet einer dieser gemeinsamen Faktoren auf derselben Seite für alle Blätter, nicht auf wechselnden Seiten. Notiere \(t_c=d+v_ca,\ f_c=e+w_cb,\ u_c=e+w_cb\) (jeweils auf dem zutreffenden Typ), \(J=ae,\ K_1=db,\ Z=de\).

**Hergeleitet.** Definiere \(f=\sum_{\mathrm L}\lambda_c x_c w_c-g'_{\mathrm A}\), \(l=\sum_{\mathrm R}\lambda_c x_c v_c-g'_{\mathrm C}\). Dann
\[
M_{20}=Jg+Hf,\quad M_{02}=-K_1g+Hl,\quad
C_1=-(J+K_1)g'-H(f-l)'.
\]
Insbesondere \((f-l)'\in E\). Modulo \(a\) kommt \(M_{10}\) auf \(S\) nur von L und ergibt \(Zg+K_1\sum_{\mathrm L}\lambda_c x_c w_c\). Außen gibt nur A den Anteil \(-K_1g'_{\mathrm A}\) aus \(C_1\). Modulo \(b\) rechnen wir über \(M_{10}=C_1-M_{01}\): \(M_{01}\) kommt auf \(S\) nur von R und liefert \(-Zg+J\sum_{\mathrm R}\lambda_c x_c v_c\); außen kommt nur \(-Jg'_{\mathrm C}\) hinzu. Typ D verschwindet in beiden Quotienten wieder, weil sein \(C_1\) in \(H\) liegt. Damit
\[
M_{10}\equiv Zg+K_1 f-J(g'+l)\pmod H.
\]
Diese Rechnung nutzt keine Nichtnullannahme für \(d,e\) und funktioniert auch, wenn L oder R leer ist.

**Hergeleitet.** In \(M_{20}''+M_{10}'\) kürzt sich \(Jg''\) exakt weg; \(Zg'\) liegt bereits auf der Koeffizientenseite in \(E\). Da \(f'\equiv l'\bmod E\), bleiben außerhalb \(E\) nur \(H\) und \(K_1-J\). Dies schließt insbesondere den letzten Nullprodukt-Mischfall. Rang \(\le N+1\).

## 6. Auch Ordnung drei verschwindet blattweise

**Hergeleitet.** Falls das führende Produkt der Ordnung zwei nicht überall null ist, ist es auf \(S\) gleich \(\lambda_cH\); außerhalb \(S\) ist die Ordnung höchstens eins. Auf \(S\) gelten die Typen A, B, C aus §3. Mit \(g_T=\sum_{\text{Typ }T}\lambda_c x_c\) erhält man \(g_{\mathrm A}+g_{\mathrm B}+g_{\mathrm C}=0,\ M_{20}=Hg_{\mathrm A},\ M_{02}=Hg_{\mathrm C}\) und \((g_{\mathrm A}-g_{\mathrm C})'\in E\). Pro Blatt bedeutet \(M_{10}+M_{01}\), nach Projektion modulo \(H\), dass die Summe der beiden räumlichen Beiträge gleich \(\lambda_c N_1\bmod H\) ist, für ein gemeinsames \(N_1\); außerhalb \(S\) ist der projizierte Beitrag null. Das folgt direkt aus der Gleichung zu \(\partial\), da deren Ableitungsanteil räumlich in \(H\) liegt.

**Hergeleitet.** A erzwingt für \(N_1\bmod H\) die rechte Faktorfläche von \(b\), C die linke von \(a\). Bei B sind die zwei Summanden in diesen beiden Flächen getrennt modulo \(H\). Gibt es A und C, verschwindet \(M_{10}\bmod H\). Gibt es A, aber nicht C, ist \(M_{10}\bmod H=N_1g_{\mathrm A}\bmod H\) und \(g_{\mathrm A}'\in E\); gibt es C, aber nicht A, ist \(M_{10}\bmod H=N_1g_{\mathrm B}=-N_1g_{\mathrm C}\bmod H\) und \(g_{\mathrm C}'\in E\). Gibt es nur B, summiert sich dessen gemeinsamer linker Quotientenanteil mit \(\sum_S\lambda_c x_c=0\) weg. Kein Außenblatt trägt etwas modulo \(H\) bei. Also bleibt jenseits \(E\) allein \(H\). Verschwindet auch jeder führende Term der Ordnung zwei, ist jedes Blatt in Wahrheit höchstens von Gesamtordnung eins und §2 gilt.

## 7. Gegenleseauftrag und Grenzen

**Offen.** Bitte insbesondere §4 nach Typ A/B/C und §5 mit Außenkoordinaten nachrechnen. Die Prüfstelle in §5 ist die Gleichheit der **beiden** Quotienten-Nebenfaktoren über den gesamten Relationsträger, nicht bloß die Gleichheit ihrer äußeren Produkte. Für \((4,2)\) ist \(N=6\) und \(N+1=7<8\), für \((3,3)\) ist \(N=6\) und \(7<9\). Für \((3,2)\) ist \(N+1=6=np\): Die Abzählung schließt genau diesen Rand nicht aus. Bei zwei Relationen liefert die Gleichung zu \(\partial^2\) in §5 nicht mehr gemeinsame Nebenfaktoren; das ist die konkrete Grenze der Methode. Das alles ist ein Ausschluss für Fables Operatoransatz, keine allgemeine Rang- oder Grenzranguntergrenze; kein Lean und keine Prioritätsbehauptung.
