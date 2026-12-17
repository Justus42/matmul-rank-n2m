Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Für \(m\ge34\) muss ein hypothetischer \(6m+2\)-Zeuge im großen Punktschnitt \(3\le g\le6\) und positiven Dualzuwachs \(\Delta\ge1\) haben. | hergeleitet, Prosa aus Fables (Bil), (K), (AS), A und B | Den positiven Dualzuwachs koppeln, statt die stabile Version von Lemma A anzuwenden. |
| Für jedes ungerade \(m\ge35\) bestehen mindestens zwei verschiedene **numerische** Restprofile mit \(g=3\) bzw. \(g=4\), \(\Delta=1\), \(j-m=(m-1)/2\), die hier spezialisierten Filter. | hergeleitet, symbolische Dimensionsrechnung; keine Brent-Modelle | Aus denselben Koeffizienten eine zusätzliche Rückkehr- oder Mehrschnittbedingung gewinnen. |
| Der verbleibende große Dualrang schaltet (DG) und (K-DG) ab; die zugelassene schnellere Rückkehrkette widerspricht (AS) nicht. | hergeleitet, strukturelles Hindernis dieses Durchgangs | Ein Mehrpunktschnitt bei \(\Delta>0\) oder eine Kopplung, die die zulässigen Kettenschichten wirklich verkleinert. |
| Kein gemeinsames einzelnes Gleichheitsprofil, kein Ausschluss aller Zerlegungen der Länge \(6m+2\), kein \(m_0\) für \(6m+3\). | offen; Abbruchregel angewandt | Keine Vollauflistung und kein weiterer Angriff in diesem Auftrag. |

# Machbarkeitsprobe: \(\langle3,3,m\rangle\ge6m+3\) über jedem Körper

**übernommen (Quelle):** Auftrag [Machbarkeitsprobe 333](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/auftrag-chatgpt-333-plus-zwei-machbarkeit.md), Lesestand: [`c012ce4f9ebac582e8850025a13d1c21fb872e5f`](https://github.com/Justus42/matmul-rank-n2m/commit/c012ce4f9ebac582e8850025a13d1c21fb872e5f) (`main`, Abruf am 17.12.2026). **Autor:** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Reine Prosa und symbolische Rechnung, kein Lean, keine Repo-Änderung. Keine Prüfung kleiner Breiten oder einer Steigung oberhalb 6.

**übernommen (Quelle):** [Fable 333](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/fable-333-plus-eins.md), §§3–6, [Antigravity-Gegenlese](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/antigravity-gegenlesung-333.md), [S1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/chatgpt-stapleton-plus-eins.md), §§3–5, [S2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md), §§2–3 und §5.2, [KD/K-DG](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/antigravity-stapleton-potential.md), §2.1. Die allgemeine S1-Ausschlusskette für \(n\ge4\), die daraus abgeleiteten S2-Profilfilter (W)/(P+) und die Schlupfkette (K-DG-Kette) für \(d\ge4\) werden **nicht** als Aussagen für \(n=3\) übernommen. Benutzt werden nur die elementaren Budgets und Einzellemmata, wo ihre jeweilige Herleitung bei \(n=3\) noch gilt.

## 1. Gemeinsame Notation und gültige Budgets

**übernommen (Quelle):** Im 333-Punktschnitt ist \(a=2,\ d_{\mathrm{links}}=2,\ e=2\), \(J\) der rechte normalisierte Eingaberaum mit \(\dim J=2m\), \(P=\mathcal A J\), \(l=\dim(P/J)\le m+2\). Fables \(h=\dim J-\dim C_0\) ist S1s \(k\); bei zwei Multiplikationsrichtungen ist es auch der Rang der Sternabbildung (das einzige Paar stapelt die zwei Rückkehrabbildungen). Setze \(s=\dim C_0=2m-h\), \(g=2h-l\), \(D=\dim L\) für Fables unteren Dualraum \(L\), \(j=\dim(\mathcal A L)\), \(\Delta=j-D\), \(w=j-m\). Damit wird Fables \(d\) für die Dualdimension ausdrücklich nicht mit S1s \(d_{\mathrm{links}}\) verwechselt.

**übernommen (Quelle):** Fables (Bil) lautet nun
\[
 g+2\epsilon_1+2\Delta+t_1=8,\qquad
 D=m-4+h+\epsilon_1,\qquad
 t_1=2m+l-2j,
\]
mit nichtnegativen ganzen Größen. Für die Schichten \(V_i\) der Rückkehrkette gelten \(\dim V_2\le g\), (MAC2) und (AS): \(C_u\ne0\Rightarrow\binom{u+3}{2}\le2m\). Für \(\Delta=0\) liefern Lemma A/B einen konstanten Dualraum der Dimension \(D\) und
\[
 3m-D\le8t_1+\lfloor m/3\rfloor.
\]
Diese letzte Anwendung nutzt mehrere Schnitte derselben hypothetischen Zerlegung, nicht nur den generischen Punktschnitt.

## 2. Zwei Ausschlüsse für große Breiten

**hergeleitet (dünne Rückkehr).** Für \(g\le2\) ergibt (MAC2) wie bei Fable \(\dim C_u\ge s-ug\). Aus \(2h=l+g\le m+4\) folgt \(s\ge(3m-4)/2\). Mit \(u=\lfloor m/2\rfloor\) ist \(\dim C_u\ge(m-4)/2>0\). Zugleich ist für \(m\ge7\)
\[
 \binom{\lfloor m/2\rfloor+3}{2}\ge\frac{(m+5)(m+3)}8>2m.
\]
Das widerspricht (AS). Dieser Schritt betrachtet keine Sonderfälle kleiner Breite.

**hergeleitet (stabiler Dualraum).** Bei \(\Delta=0\) gilt \(t_1=8-g-2\epsilon_1\) und \(h\le(m+2+g)/2\). Also
\[
 D+8t_1\le \tfrac32m+61-\tfrac{15}{2}g-15\epsilon_1.
\]
Lemma B und \(\lfloor m/3\rfloor\le m/3\) implizieren
\[
 \tfrac76m\le61-\tfrac{15}{2}g-15\epsilon_1.
\]
Weil \(g\ge3\), ist rechts höchstens \(77/2\); daher \(m\le33\). Somit für \(m\ge34\): \(\Delta\ge1\); aus (Bil) folgen \(3\le g\le6\) und \(\Delta\le2\). Das ist eine gemeinsame Eingrenzung, **kein** einzelnes Restprofil.

## 3. Warum die verbliebenen Werkzeuge nicht schließen

**hergeleitet (S1).** Der Koeffizient \(a(d_{\rm links}-2)/2-1\) von \(q=l-\rho\) ist \(-1\). (S1-12) gibt bei \(e=2\) lediglich \(\rho+2\delta-q\le8\); der Zuwachs in \(\rho\) kann also durch \(q\) kompensiert werden. Insbesondere gibt es daraus keine obere Schranke für \(h\) unabhängig von \(m\). HK muss bei \(d_{\rm links}=2\) mit der tatsächlichen Kopplungsabbildung benutzt werden; der Sonderausdruck \(3k-h_{\rm Stern}\) für \(d_{\rm links}=3\) wird nicht eingesetzt.

**hergeleitet (S2 und KD/K-DG).** (Q-sub) und (Q-out) verwenden in diesem Format gewichtete Quadriken der Dimension \(Q_3=6\), die auch Fables (AS) liefert; insbesondere fordert (Q-out) \(h+l\ge5\) bei \(s>0\). (KD) betrifft \(\Delta=0\), bereits oben erledigt. Der originale (K-DG)-Schnitt erfordert \(\Delta\le1\) und \(w<2-\Delta\); bei \(\Delta=1\) also \(w<1\). Dann ist seine untere Schranke für \(l\) ohnehin höchstens 2. (DG) braucht ein \(v\ge1\) mit \(0\le w+v\) und \(v(w+v)\le2\); bei \(w\ge2\) existiert keines. Die mehrzeilige Skalarschranke (G1) aus S1 benötigt hier denselben kleinen-\(w\)-Bereich.

**hergeleitet (zwei Zeugen nur für die Dimensionsbedingungen).** Sei \(m\ge35\) ungerade. Setze \(h=\rho=(m+5)/2,\ \delta=0,\ s=2m-h=(3m-5)/2\). Wähle **entweder** \(g=3,\ l=m+2\) **oder** \(g=4,\ l=m+1\). In beiden Fällen setze \(q=l-\rho=h-g,\ \epsilon_1=0,\ \Delta=1,\ D=m-4+h,\ j=D+1,\ t_1=6-g\). Alle Bilanzgrößen sind zulässig; \(w=(m-1)/2\) schaltet beide Dualfilter ab. Die S1-Hauptungleichung wird zu \(g\le8\); \(h+l\ge5\) ist nicht bindend. In S2-HK+ ist der gestapelte Quotenrang gleich \(q\), weil es außer \(f_1\) nur einen weiteren Quotientenschnitt gibt. Das liefert die Schranke \(s-\dim C_1\le h-q=g\); die stärkere Primärseite wird im nächsten Absatz geprüft. Bei \(s-\dim C_1=3\) ist ein Rückkehr-Summenzuwachs 4 mit P-sub, Q-inner und HK-gen numerisch vereinbar: \(3\le4\le\min(h,6)\), \(\dim C_1=s-3\) und \(\dim C_1+5=s+2\le s+4\). Es wird keine Auswertungsmatrix und kein Satz über die Realisierbarkeit dieser Parameter behauptet.

**hergeleitet (Kette gleichzeitig mit dem Dualbudget).** Wähle als Dimensionsfolge
\[
  \dim C_u=\max\{0,\ s+3-\tbinom{u+3}{2}\}\qquad(u\ge0).
\]
Das gibt \(\dim C_0=s\), \(\dim V_2=3\) und darauf Schichten \(3,4,5,\dots\) bis zur letzten eventuell gekürzten Schicht und dann null. Damit sind \(\dim V_2\le g\) und (MAC2) für beide Profile erfüllt (die ungekürzte Folge sättigt die Schranke ab \(V_2\)). Ist \(C_u\ne0\), dann \(\binom{u+3}{2}<s+3=(3m+1)/2\le2m\), also auch die Dimensionserfordernis von (AS). Das ist ausdrücklich nur eine simultane **numerische** Belegung der genannten Bedingungen, kein Gegenmodell zur vollen Brent-Struktur.

**offen (Abbruch).** Der erste Durchgang lässt mindestens diese zwei großen, nichtstationären numerischen Möglichkeiten auf derselben unbeschränkten Menge von Breiten übrig. Aus den geprüften notwendigen Bedingungen folgt weder ein gemeinsames einzelnes Restprofil noch dessen Ausschluss. Der genaue fehlende Anschluss ist, den **um eine Dimension wachsenden Dualraum** und die **mit 3 beginnende, weiter anwachsende Kette** an denselben Koeffizienten zu koppeln. Lemma B verwendet einen konstanten Dualraum aus Lemma A; für diese Belegungen liefert \(\Delta=1\) diesen Eingang nicht. Hier Stopp gemäß Auftrag: keine Aussage über weitere Profile, keine kleinen Breiten, kein Lean, keine Steigung.

