Außerhalb der Stufen, ungeprüft, kein Status.

# Binäres M17a: Gemeinsamer Fehlerkern bei u = 2

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main, c713fdaf](https://github.com/Justus42/matmul-rank-n2m/commit/c713fdaf2dc9ffd7198277d6ec7f830b3a50b590). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Die sechs Tupel \((B,R,a_b)=(3,0,0)\) fallen. | Hergeleitet | Binäres M17a bei \((k,L)=(15,26),\,u=2,\,w=0\), mit den Eingängen in §1. |
| Dieselbe Kopplung schließt auch die sechs Tupel \((2,1,1)\) aus. | Hergeleitet | Derselbe Teilzweig. Das gemeinsame Lemma ist \(B+R\le 2\). |
| Es bleiben acht Tupel: vier mit \((2,0,0)\), vier mit \((2,0,1)\). | Nachgerechnet | Von den 20 Tupeln nach dem Normalenträger-Filter; \(u<2\) nicht behandelt. |

Der neue Schritt ist eine Identität für den **zweiten** Fehler einer gemischten Koszul-Syzygie. Sie bindet im gemeinsamen Kern der ersten Fehler auch die dritte Normalkomponente an \(U\). Die bloße Größe von \(U+b_0 U\) wird nicht verwendet.

## 1. Übernommene Eingänge und Notation

**Übernommen:**
- `erkundung/char2-allgemein/opus-m17-defekt.md`, M17a und §3.3, sowie `erkundung/char2-allgemein/opus-m17-defekt/profile_m17.py`: Teilprofil \(s=\dim W=2,\ I=0,\ g=d-1=h^*=0\), Hilfstupel im Feldzweig \(2=0\).
- `erkundung/char2-allgemein/chatgpt-m17a-fano-kanaele.md` §1 und `erkundung/char2-allgemein/chatgpt-m17a-normalentraeger.md` §§1–4: \(q=d_\Omega=1,\ |\Omega|=23,\ S=K'\) und \(U=K'\cap F^\Omega\), \(\dim U=2\). Der Mischraum \(D_\Omega=G'\) und seine Kanaldimension werden im neuen Beweis nicht gebraucht. Die sieben projektiven Normalenrichtungen sind im generischen Rahmen die Bilder der binären Normalen. Für zwei unabhängige gute Richtungen \(\lambda,\mu\) ist \(c_\lambda\) auf \(\Omega\) invertierbar und \(r_c=c_\mu/c_\lambda\) unterscheidet die Normalenklassen. \(b_0\) ist hier der Stellenmultiplikator, \(a_b=\dim\{f\in U:b_0f\in U\}\le1\).
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, (1), (2), (14)–(17), (20), (22), und `erkundung/char2-allgemein/chatgpt-c16.md`, Trägerlemmata L1/L3: gerichtete und allgemeine Brent-Fehler, Injektivität der kombinierten \(c_\lambda,c_\mu\)-Abbildung auf \(H^2\), lineare Unabhängigkeit der drei Multiplikate eines Nichtnullvektors aus \(J\), und FE (die \(b\)-Koordinaten sind auf jeder \(\Omega\)-Faser eines \(a\)-Punkts konstant). \(\Theta\) ist auf den linearen Syzygien injektiv, und \(\ker(\Delta|_{W^3})\) wird durch \(I\) parametrisiert.

**Hergeleitet aus diesen Eingängen:** \(\ell_0=g+d_\Omega+q-u=0\). Damit liegen für jede Syzygie \(j\in J_0^3\) beide Brent-Fehler in \(U\): Auf \(Y\) ist der zweite Fehler \(b_0\) mal der erste, und (15) lässt kein solches nichtnulliges \(Y\)-Paar zu. Insbesondere liegen die gerichteten \(u_\lambda(h),w_\lambda(h)\) für \(h\in H\) in \(U\). Mit \(\mathcal B=\psi(H)\), \(E=\ker(\psi|_H)\), \(B=\dim\mathcal B\), \(R=\operatorname{rk}(u_\lambda|_E)\) für generisches \(\lambda\), gelten
\[
 c_\lambda\psi(h)=b_0u_\lambda(h)-w_\lambda(h),\qquad
 c_\lambda h=a_\lambda\psi(h)+u_\lambda(h)-\psi(a_\lambda h)\quad(h\in W)
\tag{1}
\]
auf \(\Omega\). Die zweite Identität zeigt mit der ersten, dass \(W|_\Omega\) auf \(\operatorname{supp}U\) getragen ist. Die drei Normalenmultiplikate von \(W\) spannen einen **sechsdimensionalen** Raum: Das ist \(\operatorname{im}(\Theta\Delta|_{W^3})\), da \(I=0\).

**Hergeleitet, zur Anwendung von L1:** Liegt der \(\Omega\)-Träger eines \(0\ne h\in W\) bis auf eine Normalenklasse auf einer affinen Geraden \(L(a)=0\), so annulliert \((c_\mu-r_0c_\lambda)L(a)h\) den Träger, mit \(r_0\) dem Quotientenwert der Restklasse. Weil \(L(a)h\in H\) und die kombinierte \(c\)-Abbildung injektiv ist, folgt \(L(a)h=0\), entgegen der linearen Unabhängigkeit. Bei leerem Rest genügt \(c_\lambda L(a)h=0\). Damit gilt L1 auch dann, wenn manche Klassen nur auf einem Teil ihrer Stellen belegt sind.

## 2. Die ersten Richtungsfehler müssen denselben Kern haben

**Hergeleitet.** Für eine gute Richtung \(\lambda\) setze
\[
 M_\lambda:U\longrightarrow F^\Omega/U,\qquad f\longmapsto a_\lambda f+U.
\]
Für unabhängige \(\lambda,\mu\) und jedes \(h\in H\) gilt
\[
 a_\lambda u_\mu(h)-a_\mu u_\lambda(h)\in U.
\tag{2}
\]
Das ist der erste Fehler der Syzygie mit den beiden Nichtnullkomponenten \(a_\mu h,-a_\lambda h\), bis auf das Vorzeichen. Beide Komponenten liegen in \(J\), weil \(h\in H\); der Fehler liegt in \(U\) nach §1.

Angenommen, \(\ker(u_1|_H)\cap\ker(u_2|_H)\) ist echt kleiner als der Kern einer generischen einzelnen Richtung. Dann gibt es für generische \(\lambda\) ein \(h\in H\) mit \(u_\lambda(h)=0\), aber \(u_\mu(h)\ne0\) für eine unabhängige Richtung \(\mu\). Somit hat \(M_\lambda\) einen Kernvektor und Rang höchstens eins. Das gilt fürs ganze Büschel, weil die Zweierminoren in \(\lambda\) Polynome sind. Für eine trennende gute Richtung ist \(M_\lambda\ne0\): Sonst wäre \(U\) unter \(a_\lambda\) und durch FE/Interpolation auch unter \(b_0\) invariant, entgegen \(a_b<2\).

Ein lineares Büschel zweier Abbildungen von Rang höchstens eins hat einen gemeinsamen Kernvektor oder ein gemeinsames eindimensionales Bild. Denn bei zwei Rang-eins-Abbildungen mit unabhängigen Bildvektoren und unabhängigen Linearformen hätte ihre Summe Rang zwei. Eine Nullabbildung ist eingeschlossen. Beide Alternativen sind hier unmöglich:

- **Gemeinsamer Kernvektor \(f\ne0\):** \(f,a_1 f,a_2 f\in U\). Wähle eine trennende Richtung \(a=a_\lambda\). Wären \(f,af\) abhängig, so wäre \(f\) auf einer einzelnen \(a\)-Faser getragen, entgegen (20) aus dem übernommenen Bericht. Also \(U=\langle f,af\rangle\); die Abhängigkeit der drei Multiplikate liefert eine Gerade, die ganz \(\operatorname{supp}U\) trägt. L1 widerspricht \(W\ne0\).
- **Gemeinsames Bild:** \(\dim(U+a_1 U+a_2 U)\le3\). Für eine trennende Richtung \(a=a_\lambda\) wähle \(0\ne f\in\ker M_\lambda\). Wieder \(U=\langle f,af\rangle\). Ferner sind \(f,af,a^2f\) unabhängig, sonst wäre \(M_\lambda=0\). Für \(a'=a_\mu\) gibt es daher Polynome \(P,Q\) vom Grad höchstens zwei mit \(a'f=P(a)f,\ aa'f=Q(a)f\). Bei mindestens vier \(a\)-Werten auf \(\operatorname{supp}f\) gilt \(XP-Q=0\) und damit \(\deg P\le1\); wieder trägt eine Gerade ganz \(U\). Bei höchstens drei \(a\)-Werten trägt eine Gerade alle bis auf höchstens eine \(a\)-Faser. Auf dieser Restfaser ist nach FE auch das Normalenverhältnis konstant. L1 schließt beide Möglichkeiten aus.

Somit gilt für jede gute generische Richtung
\[
 K:=\ker(u_1|_H)\cap\ker(u_2|_H)=\ker(u_\lambda|_H).
\tag{3}
\]
Dieser Teil verwendet weder \(B=3\) noch \(R=0\).

## 3. Im gemeinsamen Kern verschwindet auch \(\psi\)

**Hergeleitet (die dritte Normalkomponente).** Angenommen, \(h\in K\) habe \(x=\psi(h)\ne0\). Aus (1) folgen \(c_\lambda x,c_\mu x\in U\). Für die gemischte Koszul-Syzygie \(j=(0,a_\mu h,-a_\lambda h)\) in den \(\lambda,\mu\)-Koordinaten liegt auch der **zweite** Fehler
\[
 w_{\rm Brent}(j)=b_\lambda\pi(a_\mu h)-b_\mu\pi(a_\lambda h)
\]
in \(U\). Weil \(h\in K\), gilt \(\pi(a_i h)=a_i\pi(h)-c_i h\) für beide Richtungen. Durch Einsetzen, in Charakteristik zwei, erhält man auf \(\Omega\)
\[
 w_{\rm Brent}(j)=N_0 x,\qquad N_0=a_\lambda c_\mu-a_\mu c_\lambda .
\tag{4}
\]
Die drei Multiplikatoren \(N_0,c_\lambda,c_\mu\) sind, bis auf Vorzeichen und Reihenfolge, die drei Komponenten der Normalen im gewählten Rahmen. Also liegen alle drei Multiplikate von \(x\) in \(U\).

**Hergeleitet (mehr als eine Normalenklasse).** Liegt \(x\) auf mindestens zwei Normalenklassen, haben die drei Multiplikate zusammen Rang zwei: mindestens zwei durch die verschiedenen projektiven Normalen auf dem Träger, höchstens zwei wegen \(U\). Damit spannen sie \(U\) auf, und alle Normalen auf seinem Träger liegen in einem festen zweidimensionalen Richtungsraum. Wegen (1) gilt das auch für den \(\Omega\)-Träger von \(W\). Dann ist die Spanne der Normalenmultiplikate von \(W\) höchstens vierdimensional (zwei Multiplikatoren mal \(\dim W=2\)), entgegen den sechs Dimensionen aus §1.

**Hergeleitet (genau eine Normalenklasse).** Sei \(P_0\) die einzige Klasse auf \(\operatorname{supp}x\). Der Nichtnullvektor \(c_\lambda x\in U\) verschwindet außerhalb \(P_0\). Also hat \(U\) außerhalb \(P_0\) höchstens eindimensionales **Restriktionsbild**. Ist es null, so ist auch \(W|_\Omega\) auf \(P_0\) getragen, wiederum unmöglich. Andernfalls schreibe dieses Bild als \(Ff\). Es gibt zwei Möglichkeiten.

1. Für ein \(h'\in H\) sind die beiden auf das Komplement von \(P_0\) eingeschränkten ersten Fehler \(\alpha f,\beta f\) nicht beide null. Nach (2) gilt dort \((\beta a_\lambda-\alpha a_\mu)f\in Ff\). Somit liegt \(\operatorname{supp}f\) auf einer nichttrivialen affinen Geraden. Weil \(\operatorname{supp}W|_\Omega\subseteq\operatorname{supp}U\), ist \(P_0\) der einzige mögliche Rest. Das ist genau L1.
2. Alle ersten Fehler verschwinden außerhalb \(P_0\). Nach (1) liegen dort sowohl \(c_\lambda\mathcal B\) als auch \(c_\mu\mathcal B\) in \(Ff\). Ist das Bild von \(c_\lambda\mathcal B\) null, verschwinden dort auch alle \(\psi(h)\) und dann alle \(h\in W\) nach der Liftidentität. Ist es nicht null, ist es die ganze Gerade \(Ff\), und \(r_c f\in Ff\). Dann ist \(f\) auf **einer** weiteren Normalenklasse getragen. Die Liftidentität zeigt auch in diesem Fall, dass \(W\) außerhalb \(P_0\) nur dort tragen kann: Sie enthält außerhalb \(P_0\) keinen ersten Fehler. Insgesamt liefern höchstens zwei Normalenklassen höchstens vier Dimensionen, nicht sechs.

Also ist \(K\subseteq E\).

## 4. Abrechnung und verbleibende Form

**Hergeleitet:** Aus (3), \(K\subseteq E\) und \(\operatorname{im}(u_\lambda|_H)\subset U\) folgt
\[
 B+R=(\dim H-\dim E)+(\dim E-\dim K)
       =\dim H-\dim K\le2 .
\]
Das schließt \((3,0,0)\) und \((2,1,1)\) aus. Auf den verbleibenden Gruppen \((2,0,0)\) und \((2,0,1)\) ist \(K=E\), und jeder gute generische erste Richtungsfehler induziert einen Isomorphismus \(H/E\to U\). Für zwei unabhängige gute Richtungen ist daher \(u_\mu=T u_\lambda\) mit \(T\in\mathrm{GL}(U)\). Die gemischte Gleichung verlangt dann \((a_\lambda T-a_\mu\,\mathrm{id})(U)\subseteq U\), wobei \(a_\lambda,a_\mu\) links als Stellenmultiplikatoren wirken. Der Beweis über einen gemeinsamen Fehlerkern mit Nichtnull-\(\psi\) trifft diese beiden Gruppen nicht: Es gibt dort gerade keinen solchen Vektor. Hier wird abgebrochen, ohne Aussage über die Realisierbarkeit dieser acht Tupel oder über \(u<2\).

**Nachgerechnet:** Aus der unveränderten Opus-Routine kommen 56 Tupel in der \((w,k,L)\)-Zelle, darunter 26 mit \(u=2\). Nach dem alten Filter bleiben 20, nach \(B+R\le2\) noch acht. Die Rohausgabe steht im ZIP. Der zusätzliche Koordinatentest prüft (4) auf allen 16.384 Belegungen der sieben Skalare über \(\mathbb F_4\); er prüft nur Vorzeichen und Terme, nicht die Verallgemeinerung auf den generischen Rahmen oder die Brent-Realisierbarkeit.

**Anhang:** `chatgpt-m17a-rest-pruefer.zip` enthält `pruefer.py`, die übernommene `profile_m17.py` und `ausgabe.txt`. Aufruf nach dem Entpacken: `python3 pruefer.py` (nur Standardbibliothek).
