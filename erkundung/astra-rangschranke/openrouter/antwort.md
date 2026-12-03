> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 03.12.2026, 15:45
> - Batch: Auftrag openrouter:batch-1796306861-ViSnB2uo6E37ixBOBDBO, abgegeben 03.12.2026, 15:07, fertig 03.12.2026, 15:21
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 64.421 · Ausgabe 22.982 (davon Denken 16.798) · gesamt 87.403
> - Kosten laut OpenRouter: 0,72 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status.

## hergeleitet (Prosa) – Ergebnis

Ich erhalte eine Rangschranke für **mehrere Ausnahmeblöcke auf gemeinsam wenigen Geraden**. Entscheidend ist die Zahl der Geraden, nicht die Zahl der Blöcke oder der Fasern. Sind die zum projizierten Gesamtfehler beitragenden Blöcke durch \(L\ge1\) affine Geraden in der \(a\)-Ebene überdeckt, so gilt im selben generischen Rahmen
\[
\boxed{\quad t_\lambda\le L(v+h_*).\quad} \tag{G}
\]
Insbesondere ergibt sich für eine im Stratum feste Schranke \(L\)
\[
\boxed{\quad
\frac rm\ \ge\ \frac{24}{5}+\frac{6(1+2L)}{5(16+50L)}
=\frac{606}{125}+\frac{54}{125(16+50L)}.
\quad} \tag{S}
\]
Für \(L=1\) ist das \(267/55\), für \(L=2\) ist es \(1407/290\). Ist sogar \(4L(v+h_*)\le 4d_Y+d+3g\), folgt (9) und damit \(39/8\).

Die Voraussetzung \(\delta_B=1\) auf jedem nichtinvarianten Block liefert die Geraden **blockweise**, aber keine feste Schranke für \(L\). Deshalb ist (S) keine neue allgemeine Steigung. Das asymptotische Profil B.7 wird im Stratum mit festem \(L\) ausgeschlossen; das konkrete Profil B.6 nicht. Unten ergibt sich auch eine Mindestzahl von Geraden, die eine Realisierung von B.7 benötigen würde.

Ich arbeite durchgehend mit SC, FE, \(2\ne0\), \(\lambda=(1,T)\) generisch und bezüglich der Scherung konstant. Alle Fundstellen `chatgpt-*.md` liegen unter `erkundung/steigung-150-31/quadratisch/`; „Astra“ bezeichnet `erkundung/astra-lage-3/antwort.md`, „Übergabe“ die Datei `erkundung/steigung-150-31/uebergabe-chatgpt.md`.

## hergeleitet (Prosa) – D1a lokal: Welcher Block kann überhaupt beitragen?

Setze \(M=K''\cap F^\Omega\), \(N=U\oplus Z\). Für die FP3-Blöcke verwende ich
\[
M_B=\chi_BM,\qquad
N_B^\sharp=\{x\in M_B:a_1x,a_2x\in M_B\},\qquad
V_B=M_B/N_B^\sharp,\qquad W_B=F^B/M_B .
\]
Dann ist \(\dim V_B=\delta_B\) und \(\sum_B\delta_B\le d_\Omega\). **Nicht** benötigt wird eine Zerlegung von \(N\), \(J\) oder \(H\) durch die \(\chi_B\).

Nenne \(B\) *beitragend*, wenn \(b_0\chi_B Z\not\subset M_B\). Nach Astra (4a) kann man alle anderen Blockkomponenten für \(t_{\rm all}\) und \(t_\lambda\) weglassen. Definiere
\[
T_i:V_B\longrightarrow W_B,\quad [w]\longmapsto[a_iw],
\qquad C_i:J\longrightarrow V_B,\quad j\longmapsto[\chi_Bc_i j].
\]
Aus T17 folgt \(T_1C_2=T_2C_1\): Die Differenz vor Blockprojektion liegt in \(M\), also ihre Blockkomponente in \(M_B\).

Sei nun \(\delta_B=1\). Für einen Erzeuger \(\eta\) von \(V_B\) setze \(R_B=\dim\langle T_1\eta,T_2\eta\rangle\). Es gibt zwei Fälle:

* **\(R_B=2\).** Die Symmetrie erzwingt \(C_1=C_2=0\). Schreibe für \(x\in N_B^\sharp\) die Klassen \([a_i x]=\beta_i(x)\eta\). Kommutativität ergibt \(\beta_2(x)T_1\eta=\beta_1(x)T_2\eta\); also verschwinden beide \(\beta_i\). Damit ist \(N_B^\sharp\) unter beiden \(a_i\) invariant. FE und Interpolation liefern \(b_0\chi_B Z\subseteq N_B^\sharp\). **Dieser Block trägt nichts bei.**
* **\(R_B=1\).** Eine nichttriviale Richtung \(\mu_B\) erfüllt \(T_{\mu_B}=0\). Also stabilisiert \(a_{\mu_B}\) den Raum \(M_B\); durch Nullfortsetzung ist \(\chi_B a_{\mu_B}\) in der Stabilisatoralgebra von FP3. Folglich ist \(a_{\mu_B}=t_B\) konstant auf \(B\). **Alle \(a\)-Punkte von \(B\) liegen auf der Geraden \(a_{\mu_B}-t_B=0\).** Trägt der Block bei, hat er mindestens drei Fasern und \(b_0\) ist dort nicht affin in \(a\). Auch das lokale Rohbüschelargument FP5 gilt: Es benutzt nur den Rang zwei auf diesem Block und die Nichtaffinität von \(b_0|_B\), nicht die Einzigkeit des Blocks.

\(R_B=0\) ist bei \(\delta_B=1\) nach Definition von \(N_B^\sharp\) unmöglich. Bei \(\delta_B=0\) ist schon \(M_B\) invariant und der Beitrag null.

Auch die \(g\)-Aussage von D1a hat eine summierbare Form:
\[
\sum_{\delta_B=1,\ R_B=2}(1+\tau_B)
+\sum_{\delta_B=0}\tau_B\ \le\ g .
\]
Auf den Blöcken der ersten Summe liegt \(\chi_B c_\lambda J\) in \(N_B^\sharp\), auf denen der zweiten in \(M_B\). Die jeweiligen Räume sind faserinvariant; Multiplikation mit \(1/c_\lambda\) auf \(B\) und anschließend mit den \(a_i,b_i\) zeigt, dass sie auch die Restriktionen von \(S\) und \(\Theta(J^3)\) enthalten. Projiziert man T7 **gleichzeitig** in die direkte Summe der entsprechenden Quotienten von \(F^B\), bleibt zur Erzeugung nur ein Komplement von \(S\) in \(K'\). Das kostet einmal \(g\).

Für \(\delta_B>1\) scheitert der Geradenschluss genau an der eindimensionalen Zwischenstufe. Schon \(T_1(x,y)=x e_1,\ T_2(x,y)=y e_2\) und \(C_1(j)=(p(j),0),\ C_2(j)=(0,q(j))\) erfüllen die Symmetrie, ohne dass irgendein nichttriviales \(T_\mu\) verschwindet. Das ist ein Test der linearen Folgerung, kein Brent-Verfahren.

**Fundstellen:** `chatgpt-12-d1-vier-luecken.md`, D1a; `chatgpt-8-rangschranke.md`, FP3–FP5; Astra (3), (4a); Übergabe §1.1, T7/T17.

## hergeleitet (Prosa) – Richtungsabschluss mit Rest und Herleitung von (G)

Schreibe \(D_\ell(A)=\{x\in A:\ell x\in A\}\), \(\ell=a_\lambda\). Die für mehrere Blöcke nützliche Aussage ist **kein exakter Abschluss**, sondern
\[
\begin{aligned}
\dim D_\ell(J)/H &\le h_*+\dim D_\ell(H)/V_0,\\
\dim D_\ell(K')/J &\le e+\dim D_\ell(J)/H .
\end{aligned} \tag{K}
\]
Zur ersten Zeile bilde man \(x\in D_\ell(J)\) mittels \((-\ell x,x,0)\) in den Syzygienraum modulo den Koszul-Familien auf \(H\) ab, in der formalen Basis \(1,\ell,\ell_\perp\). Der Quotient hat Dimension \(h_*\). Im Kern liefert die Koszul-Darstellung \(x=y+\ell_\perp w\) bis auf Vorzeichen, mit \(y,w\in H\), \(\ell w\in H\). Modulo \(H\) kostet das höchstens \(\dim D_\ell(H)/V_0\), denn \(\ell_\perp V_0\subset H\). Die zweite Zeile folgt mit \(K',J,H\) statt \(J,H,V_0\); die Kodimension des Koszul-Bildes ist hier \(3k-\dim K''-(3m-n)=e\).

Insbesondere überträgt sich der exakte Abschluss bei \(e=h_*=0\), **wenn** \(D_\ell(H)=V_0\) hergeleitet ist. Der Büscheltest R3 für Letzteres ist dimensionsunabhängig; die ihn in `chatgpt-14` erzwingenden Zahlen sind es nicht. Insbesondere folgt aus \(\delta_B=1\) nichts über den generischen Rang des Büschels \(H/V_0\to HP_1/H\).

Für die Rangabschätzung ist gerade der in (K) verbleibende Term nützlich. Sei \(\Gamma\) eine affine Gerade, gegeben durch die nichtnullige Linearform \(P=a_\mu-t\). Für \(y\in D_\ell(H)\) gilt
\[
Py\in J,\qquad \ell Py=P(\ell y)\in J .
\]
Also liegt \(P D_\ell(H)\) in \(H_\lambda=D_\ell(J)\). Die Multiplikation mit \(P\) ist dort auf dem Quellraum injektiv nach K35a. Ihr Bild verschwindet auf **allen** Blöcken auf \(\Gamma\). Nach der gerichteten Projektionsformel von Astra, \(h\mapsto P_{K''}(b_0c_\lambda h)\), liegt es daher im Kern der zu diesen Blöcken gehörenden Ausgabekomponente. Deren Rang ist höchstens
\[
\dim H_\lambda-\dim D_\ell(H)
\ \le\ \dim H-\dim V_0+h_*
\ =\ v+h_* . \tag{G1}
\]
Das ist der Grund, den Rest \(\dim D_\ell(H)/V_0\) in (K) nicht vorzeitig durch \(v\) abzuschätzen: **Er kürzt sich heraus.** Für \(L\) Geraden ordne man jeden beitragenden Block einer überdeckenden Geraden zu und addiere die Rangobergrenzen der Ausgabekomponenten. Das ergibt (G). Es werden weder \(H_\lambda\) blockweise zerlegt noch verschiedene Normierungszeilen verwendet.

Eine Variante liefert ein Kriterium für **(9) selbst**. Überdecke nur einen Teil der beitragenden Blöcke durch \(L\) Geraden; sei \(\mathcal R\) die Menge der übrigen beitragenden Blöcke. Dann gilt
\[
t_\lambda\le L(v+h_*)+g_\lambda+\sum_{B\in\mathcal R}\delta_B. \tag{G2}
\]
Für den Rest projiziere man den Beweis von (4c) in \(\bigoplus_{B\in\mathcal R} W_B\). Der Anteil von \(\kappa(H_\lambda)\) modulo \(S\) kostet einmal \(g_\lambda\). Auf \(S\) gilt \(P_{K''}(c_\lambda a_i j)=P_{K''}(\ell c_i j)\); auf jedem Restblock faktorisiert die rechte Multiplikation modulo \(M_B\) über \(M_B/N_B^\sharp\). Bei leerem Rest entfällt auch \(g_\lambda\). Ist das Vierfache dieser Obergrenze höchstens \(4d_Y+d+3g\), gilt (9) im betreffenden Stratum. Insbesondere muss man einen Block mit großem \(\delta_B\), der auf einer schon gezählten Geraden liegt, nicht nochmals mit \(\delta_B\) bezahlen.

**Fundstellen:** `chatgpt-14-m16-abschluss-m10-kopplung.md`, §§2.2–3; `chatgpt-15-m10-m11-fehlerkerne.md`, A2.1/B1/B2; `chatgpt-4-kette.md`, K35a; Astra (4c), (6); `chatgpt-8-rangschranke.md`, A.2/FP3.

## hergeleitet (Prosa) – Was von (A-K), der Diagonalisierung und A15.2 bleibt

**1. (A-K) wird eine Unterraumaussage.** Für unabhängige Richtungen \(\lambda,\mu\) setze \(D=u_\lambda(H)\), \(V=u_\mu(\ker(u_\lambda|_H))\). Aus der dritten Koszul-Familie folgt ohne Rangannahme
\[
\ell V\subset E,\qquad a_\mu D\subset E+\ell u_\mu(H).
\]
Ist \(V=u_\mu(H)\subset D\), so folgt \(VP_1\subset E\). Im alten Geradenfall mit \(u_\mu(H)\subset Fv_0\) erzwingt Nichtfaktorisierung bereits \(V=u_\mu(H)=Fv_0\); zusammen mit \(v_0\in D\) ist das genau der benötigte Schluss. Bei höherem Rang erzwingt Nichtfaktorisierung nur \(V\ne0\). Außerdem liefert \(T_{\mu_B}=0\) auf *einem* Block keine Richtung mit \(B(u_{\mu_B}(H))=0\) auf den übrigen Blöcken. Selbst \(VP_1\subset E\) ist ohne Kontrolle von \(\dim E\) noch kein Widerspruch zu K35a.

**Fundstellen:** `chatgpt-13-m16-m10-restfaelle.md`, A2 (A-K); `chatgpt-2-606-125.md`, Q20; `chatgpt-15-m10-m11-fehlerkerne.md`, B2.

**2. Die Multiplikator-Diagonalisierung verallgemeinert sich in beliebiger Dimension, aber nur mit der richtigen Sättigung.** Angenommen, auf \(H\) gilt \(u_\mu=A u_\lambda\), und \(D=u_\lambda(H)=E\). Dann ist \(C=\ker(u_\lambda|_H)\) der gemeinsame erste Fehlerkern auf \(H\). Gleichzeitige Ableitung in den ursprünglichen Koordinaten, *danach* Kombination mit \(\lambda,\mu\), gibt auf \(C\)
\[
w_\mu=A w_\lambda,\qquad w_i=-c_i\psi.
\]
Es folgt \(Aw=(c_\mu/c_\lambda)w\) auf \(W_H=w_\lambda(C)\). Ist \(W_H=E\), stabilisieren sowohl \(f=c_\mu/c_\lambda\) als auch \(a_\mu-\ell f\) den Raum \(E\), letzteres nach der dritten Koszul-Familie. Die beiden diagonalen Multiplikatoren haben über \(F\) eine gemeinsame Eigenbasis auf \(E\). Zu jedem Eigenvektor \(e_j\) gehört damit ein \(p_j=e_j/c_\lambda\) aus einer Basis von \(\psi(C)\), das von einer nichtnulligen affinen Linearform \(l_j(a)\) annulliert wird.

Allgemeiner gilt auf jedem gemeinsamen ersten Fehlerkern \(C\), für \(p=\dim\psi(C)\),
\[
6\dim C-\dim CP_2
\ \le\ \dim\mathcal K_2(C)
\ \le\ q_Y+6p-k, \tag{Q}
\]
wenn es \(k\) unabhängige Vektoren \(p_j\in\psi(C)\) mit solchen linearen Annullatoren gibt. Denn die drei \(\Omega\)-Zeilen des Q17-Zeugen faktorisieren durch die Zeilenkontraktion auf \(\operatorname{Sym}_3(\psi(C))\); die \(k\) Matrizen \(p_j l_jl_j^{\mathsf t}\) liegen unabhängig in deren Kern. Im gesättigten Fall gilt also \(k=p\). Bei \(W_H\subsetneq E\) kennt man \(A=f\) nur auf \(W_H\); nicht einmal \(A(W_H)\subset W_H\) folgt allgemein. Die Gleichung \(t_W=t_\lambda\) ist keine Ersatzhypothese für diese Stabilität oder für die Faktorisierung.

**Fundstellen:** `chatgpt-14-m16-abschluss-m10-kopplung.md`, §1; `chatgpt-15-m10-m11-fehlerkerne.md`, A2/A2.2; Übergabe D2*, L4; `chatgpt-2-606-125.md`, Q17.

**3. A15.2 ist ein globales Kettenlemma, kein Blocklemma.** Es lässt sich sogar ohne \(n=4\) und ohne \(\dim E\le2\) formulieren: **Ist \(s>0\), so können die beiden ersten Fehler auf ganz \(H\) nicht über ein gemeinsames Funktional vom Rang eins faktorisieren**, mit \(u_\lambda=\alpha p\ne0,\ u_\mu=\alpha q\) für die generische und eine unabhängige Richtung. Hier ist wichtig, dass es um die Fehler *vor* der Projektion geht.

Zur Herleitung wähle \(0\ne h_0\in V_0\), setze \(C=\ker\alpha\). Die gemeinsame Ableitung gibt \(\dim\psi(C)\le1\). Die folgende Beobachtung ersetzt die kleine Umgebungsdimension aus A15.2: Es kann keine zwei unabhängigen \(x=h_0f,y=h_0g\) in \(C\cap H_e\cap h_0P_1\) geben. Wähle nämlich eine Linearform \(L\) mit \(0\ne h_0L\in C\), etwa \(L=f\). Die formale quadratische Relation \(L(gx-fy)\) ist nichtnull. Ihre Q17-Zeilenfehler verschwinden, und ihre symmetrische Zeilenkontraktion ist
\[
\tfrac12 h_0 L\,\big(f(a)g_{\rm vec}-g(a)f_{\rm vec}\big).
\]
Dies ist eine Linearkombination der drei Koszul-Familien auf \(h_0L\in C\); ihr erster Fehler verschwindet sogar global. Das widerspricht Q17. Da \(\dim(C\cap h_0P_1)\ge2\), folgt insbesondere \(\psi(C)\ne0\).

Somit gilt wie in A15.2 \(\psi(C)=F(p/c_\lambda)\), \(p\) ist auf \(\Omega\) getragen und \(q=(c_\mu/c_\lambda)p\). Zur Kontrolle der beiden verbleibenden Schritte:

* Sind \(p,q\) unabhängig, würde \(\alpha(h_0)=0\) nach dem Kommutator (A15.1) ganz \(h_0P_1\subset C\) geben. Dann hätte schon \(\ker\psi\) dort mindestens Dimension zwei, entgegen der Beobachtung. Für \(\alpha(h_0)\ne0\) ziehe von \(\ell,a_\mu\) Konstanten ab, sodass \(x=h_0 f,y=h_0 g\) in \(C\) liegen. (A15.1) gibt \(gp=fq\). Auf \(\operatorname{supp}p\) folgt aus der \(\psi\)-Identität \(\psi(y)=(c_\mu/c_\lambda)\psi(x)\). Der Quotient ist dort nicht konstant, während beide \(\psi\)-Werte in \(F(p/c_\lambda)\) liegen. Also verschwinden beide, derselbe Widerspruch.
* Sind \(p,q\) proportional, wähle formal \(\mu\) mit \(q=0\). Auf \(\operatorname{supp}p\) gilt \(c_\mu=0\). Bei \(\alpha(h_0)=0\) liefert (A15.1) auch \(a_\mu h_0\in C\), also ist \(c_\mu h_0=a_\mu\psi(h_0)-\psi(a_\mu h_0)\) auf \(\operatorname{supp}p\) getragen und dort null, entgegen der Koszul-Injektivität aus L6. Sonst liefert (A15.1) eine Form \(L=a_\mu-t\) mit \(Lp=0,\ x=h_0L\in C\). Nun ist \(\psi(x)=L\psi(h_0)-c_\mu h_0\) auf \(\operatorname{supp}p\) null und daher null. Für ein unabhängiges \(y=h_0g\in C\) hat die Relation \(yL^2-xLg\) verschwindende Zeilenfehler, weil \(L\psi(y)=0=\psi(x)\). Ihre Zeilenkontraktion ist eine Koszul-Kombination auf \(x\in C\). Wieder widerspricht dies Q17.

Das Lemma lässt sich **nicht** auf \(\chi_B H\) anwenden, nur weil ein projizierter Blockbeitrag Rang eins hat. Weder ist \(\chi_B H\) ein Kettenraum in \(J\), noch folgt aus einem Funktional für \([b_0c_\lambda h]_B\) ein gemeinsames Funktional für \(u_1,u_2\).

**Fundstellen:** `chatgpt-15-m10-m11-fehlerkerne.md`, A1.1–A1.3, (A15.1)/(A15.2); `chatgpt-13-m16-m10-restfaelle.md`, A0, Q17-Zeilenformel; Übergabe D2*, L4/L6.

## hergeleitet (Prosa) – Rationale Steigungsrechnung und Gegenprofile

Für (S) setze \(u=t_\lambda-d_Y\). Gleichzeitig gelten \(u\le d+g\) nach (4c) und \(u\le L(v+h_*)\) nach (G). Mit
\[
q=\frac{3}{4(1+2L)}
\]
setze man das gewichtete Budget \(u\le(1-q)(d+g)+qL(v+h_*)\) in die erste Zeile von (7) ein. Verdopplung und \(2d=x-v-g-2e-h_*\) geben
\[
\begin{aligned}
6m
&+(9-12q-24qL)v+(5+12q)g+(48-24q)e\\
&+(17-12q-24qL)h_*+4\nu
\ \le\ (25-12q)x.
\end{aligned}
\]
Der \(v\)-Koeffizient ist null, der \(h_*\)-Koeffizient acht. Damit \(x/m\ge 6/(25-12q)\); \(5r=24m+x\) gibt genau (S). Für das stärkere Kriterium (9) erhält man stattdessen direkt
\[
3m+g+15e+4h_*+2\nu\le8x,\qquad
r/m\ge (24+3/8)/5=39/8 .
\]
Wegen der Rangidentifikation (6) sind (9) und \(4(t_\lambda-d_Y)\le d+3g\) im hier verwendeten Rahmen dieselbe Aussage.

* **B.6 wird nicht ausgeschlossen.** D1a liefert eine Gerade; (G1) verlangt \(1=t_\lambda\le v+h_*=3\). Der konkrete Haushalt hat \(\varepsilon=2\), fällt also nicht unter das gemeinsame Rang-eins-Verbot. Mit \(\omega=0\) gibt es auch keine gesättigte Multiplikatorbasis. Numerisch ist \(49/10>39/8>267/55\); eine Längenschranke ist hier vom Ausschluss des *Rangprofils* zu unterscheiden.
* **B.7 wird für jedes feste \(L\) asymptotisch ausgeschlossen.** Mit dem Profilparameter \(D\) gilt \(h_*=0,\ v=D+1,\ t_\lambda=d\) und exakt \(24d\ge5D(D+1)/2+3D\). Folglich müsste
\[
L\ \ge\ \left\lceil\frac d{D+1}\right\rceil
\ \ge\ \left\lceil\frac{5D}{48}+\frac{D}{8(D+1)}\right\rceil .
\]
Die benötigte Geradenzahl wächst also mindestens linear in der Kettentiefe. Das ist ein geometrischer Ausschluss, nicht bloß der Vergleich zweier Grenzsteigungen. **Ohne Geradenhypothese** enthält B.7 keine Blockdaten, die dieser Forderung widersprechen. Insbesondere schließt das Resultat B.7 nicht schon unter „alle \(\delta_B=1\)“ aus.

**Fundstellen:** Astra (4c), (6)–(9); Übergabe DIM1; `chatgpt-8-rangschranke.md`, B.6/B.7 und C.1; `chatgpt-15-m10-m11-fehlerkerne.md`, A2/A3.

## offen – Kleinste fehlende Aussage

Für **(9)** fehlt eine gemeinsame Rangbelastung der nicht durch (G1) erfassten Blockbilder. Lokale stabilisierende Richtungen sind vorhanden, aber im Allgemeinen verschieden. Weder \(E\) noch der gemeinsame Fehlerkern zerfallen mit \(M\); deshalb darf man die globalen Ausschlüsse aus (A-K), (Q) oder A15.2 nicht für jeden Block einzeln zählen.

Für **irgendeine feste allgemeine Verbesserung** ist erheblich weniger nötig. Das lässt sich ohne Wahl einer Geradenzahl genau am kritischen Profil formulieren. Setze
\[
D_{\rm verl}=d_\Omega+g-t_\lambda\ge0.
\]
Die erste Zeile von (7) und DIM1 liefern ohne Zusatzannahme
\[
6m+9v+5g+48e+17h_*+4\nu+48d_Y+24D_{\rm verl}\le25x .
\]
Es genügt also die folgende einzelne Trennungsaussage: **Es gibt keine Folge mit \(d>0\), auf der**
\[
\frac{v+g+e+h_*+\nu+d_Y+D_{\rm verl}}{d}\ \longrightarrow\ 0 .
\]
Tatsächlich gäbe das eine uniforme positive Untergrenze für diesen Quotienten; wegen \(x=v+g+2d+2e+h_*\) wäre dann auch der Zusatzterm links ein fester positiver Anteil von \(x\). Für (9) selbst bräuchte man dagegen \(4D_{\rm verl}\ge 3d+g-8d_Y\).

(G) liefert die schwächere Trennung bei beschränkter Geradenzahl. **Die kleinste verbleibende geometrische Lücke auf der \(\delta_B=1\)-Route** ist damit der Fall vieler verschiedener beitragender Geraden bei zugleich \(v+h_*=o(d)\): Es fehlt eine proportionale Einbuße im *gemeinsamen* gerichteten Rang oder eine proportionale Belastung eines der übrigen Defekte. Für Blöcke mit \(\delta_B>1\) fehlt zusätzlich ein Ersatz für den lokalen Geradenschluss. Keine dieser beiden Aussagen folgt hier aus den skalaren Budgets.
