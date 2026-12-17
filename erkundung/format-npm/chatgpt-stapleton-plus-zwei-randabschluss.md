Außerhalb der Stufen, ungeprüft, kein Status.

# Stapleton + 2: Ausschluss des Randprofils durch Gleichheit im Dualbudget

**Autor:** OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).  
**Datum:** 17.12.2026. **Belegart:** neuer Prosabeweisvorschlag relativ zu den unten benannten Eingängen. Kein Lean, keine Repo-Änderung, keine unabhängige Gegenlese dieses Ausschlusses.

## 1. Aussage und Eingänge

Der [Stapleton-+2-Entwurf, §5.1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md#L327-L333) lässt an der angrenzenden Schwelle \(n=2t+1,\ p=t+2,\ m\ge n,\ t\ge3\) genau ein äußeres Restprofil. Der Vorschlag schließt dieses ganze Profil aus. Zusammen mit den übernommenen Ausschlüssen ergäbe sich in diesem Bereich über jedem Körper \(R_K(\langle n,p,m\rangle)\ge(n+p)m+n\), insbesondere \(R_K(\langle7,5,m\rangle)\ge12m+7\) für \(m\ge7\).

**Quellen und Beweisstatus:**
- S1 ist der [Stapleton-+1-Entwurf, §§3 und 4.3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/chatgpt-stapleton-plus-eins.md#L216-L269). Benutzt werden die normalisierte Brent-Identität, (SN), die dortige Konstruktion des Dualraums, (4) und \(R^{\oplus a}\subseteq\operatorname{row}M\).
- S2 ist der verlinkte Stapleton-+2-Entwurf, §§1 und 5.1, dessen ursprünglicher Lesestand dort mit \(\texttt{fd41949fc6487404c5564b9aac3fbd6d3ffb2025}\) angegeben ist. Die Vollständigkeit des äußeren Restprofils wird übernommen.
- Der [Zwischenbericht zur Dualrückkehr und seine Gegenlese in #1458](https://github.com/Justus42/matmul-rank-n2m/pull/1458) liefern das Rangabfallprofil als schnelle Schlussroute. Unten steht zusätzlich der direkte Inzidenzschluss, der nicht von der Rückkehrkopplung (K) oder dem Kettenbeweis abhängt.

Notation: \(a=p-1=t+1\), \(d=n-1=2t\), \(\dim X=n,\ \dim Y=m,\ U=Y^a\). Das Konstantglied der hypothetischen Zerlegungslänge \((n+p)m+e\) heißt hier **\(e=d\)**; es ist **nicht** der Rang eines einzelnen dualen Zeugen, der im Zwischenbericht ebenfalls \(e\) hieß. Schreibe \(\mathcal K=\ker\widehat W\), \(P=\mathcal A B\), \(M(x\otimes\eta)=q_x B_\eta\), \(\mathcal A=q_X\), \(q_{x_0}=1\). Alle Koordinatenprodukte sind Hadamard-Produkte, anschließend linear aufgespannt. Der Dualraum ist nach S1 tatsächlich
\[
D^\vee=(\mathcal A\mathcal K)^\perp,\qquad
G=\mathcal A D^\vee,\qquad
j=\dim G,\qquad R=(\widehat W^*)^{-1}(G)\subset (X\otimes Y)^*.
\]
Diese Identifikation, nicht nur die abstrakte Existenz eines \(j\)-dimensionalen Dualraums, wird im Beweis gebraucht.

## 2. Gleichheit erzwingt einen Rang-eins-Zeugen (hergeleitet)

S1 (4) liefert
\[
j\ \ge\ \dim D^\vee\ \ge\ m-de+h.
\]
Im Restprofil von S2 §5.1 gelten \(e=d\), \(h=d^2-d/2\), \(j=m-d/2=m-t\). Beide Enden der Kette sind also \(m-t\). Da \(1\in\mathcal A\), ist \(D^\vee\subseteq G\), und aus der Dimensionsgleichheit folgt
\[
D^\vee=G,\qquad q_xD^\vee\subseteq D^\vee\quad(x\in X).
\]
Hier ist \(D^\vee\ne0\), denn \(j=m-t>0\).

Wähle \(\mu\in D^\vee\setminus\{0\}\) mit kleinstmöglicher Trägergröße. Für jedes \(x\in X\) ist \(q_x\) auf \(\operatorname{supp}\mu\) konstant: Andernfalls wäre \(q_x\mu-q_x(i)\mu\), für ein \(i\) im Träger, ein Nichtnullvektor in \(D^\vee\) mit kleinerem Träger. Schreibe \(\lambda(x)=q_x(i)\) für ein festes \(i\) in diesem Träger. Das ist eine Linearform und \(\lambda(x_0)=1\).

Weil \(\widehat W\) surjektiv ist, definiert \(\mu\in G\subseteq\mathcal K^\perp\) einen eindeutig bestimmten Nichtnullzeugen \(r\in R\) mit \(\widehat W^*r=\mu\). Sei \(D_y\) die Liste der rechten Koeffizienten von \(v_0y^T\) aus S1 §4.3. Dort gilt \(\widehat W(q_xD_y)=x\otimes y\). Folglich
\[
r(x,y)=\langle\mu,q_xD_y\rangle
      =\lambda(x)\langle\mu,D_y\rangle .
\]
Da \(r\ne0\), ist auch \(y\mapsto\langle\mu,D_y\rangle\) nicht null. Das ist ein **Rang-eins-Zeuge im selben \(R\)**.

## 3. Widerspruch aus dem Dualrest (hergeleitet)

Schreibe \(T(x):Y\to R^*\), \(T(x)(y)(r')=r'(x,y)\). Für jedes \([x]\in\mathbb P(\ker\lambda)\) ist \(r\) eine nichtnullige linke Nullrichtung von \(T(x)\). Daher liegt \(\mathbb P(\ker\lambda)\) im Rangabfallort \(Z=\{[x]:\operatorname{rk}T(x)<j\}\). Die Hyperebene hat Dimension \(n-2=2t-1\), während die Gegenlese des Dualrangprofils \(\dim Z=t-1\) gibt. Für \(t\ge3\) ist das unmöglich.

**Direktrechnung ohne Verwendung des früheren Resultats über \(Z\):** Über jedem \([x]\) der Hyperebene hat \(T(x)\) einen Kern der Dimension mindestens \(m-(j-1)=t+1\). Die Inzidenz der zerlegbaren Tensoren \([x\otimes\eta]\) mit \(\eta\in(\ker T(x))^a\) hat daher Dimension mindestens
\[
(2t-1)+a(t+1)-1.
\]
Hier kann man über eine dichte offene Teilmenge der Hyperebene mit konstantem Rang das projektive Bündel nehmen und seinen Abschluss in der abgeschlossenen Inzidenz bilden. Die Segre-Abbildung ist eine Einbettung. Auf dem ganzen Bild verschwinden die Formen \(R^{\oplus a}\). Der Zeilenraum von \(M\) hat nach Ergänzung von \(R^{\oplus a}\) noch genau
\[
B_*=\dim P-aj=l-a(j-m)=2t+(t+1)t=t(t+3)
\]
weitere Linearformen. Der projektive Dimensionssatz und (SN) fordern aber mindestens \((2t-1)+a(t+1)=t(t+4)\) solcher Formen: Sonst hätten sie im projektiven Bild einen gemeinsamen Nullpunkt und \(M\) einen nichtnulligen zerlegbaren Kerntensor. Die Lücke beträgt \(t\). Das schließt das Restprofil aus.

Die Rechnung ist charakteristikfrei, sofern S1/S2 in der angegebenen Reichweite gelten. Der algebraische Abschluss wird nur für den projektiven Dimensionssatz verwendet. Weder ein Modell über endlichen Körpern noch eine Ableitung über dem algebraischen Abschluss wird gebraucht.

## 4. Gegenlese und Stopp

| Prüfpunkt | Belegart | Genau zu prüfen |
|---|---|---|
| S2s \(j\) in §5.1 ist \(\dim(\mathcal A D^\vee)\) aus S1 §4.3 | Übernommener Anschluss | Kein stiller Austausch oder Vergrößern des Dualraums; \(e=d\), \(j=m-t\), \(h=d^2-t\) gleichzeitig im selben Rahmen |
| Invarianz und Rang-eins-Zeuge | Neuer Prosabeweis, §2 | Trägerminimalität und normalisierte Brent-Identität für \(\widehat W\) |
| Widerspruch | Neuer Anschluss, §3 | Entweder gegengelesenes \(\dim Z=t-1\) oder direkte Inzidenzrechnung; (SN) nach Skalarerweiterung |
| Familiensatz | Folgerung relativ zu S1/S2 | Erst nach Gegenlese Status ändern; weder allgemeines Stapleton+2 noch die ganze Familie \(p=3\) beanspruchen |

Der längere Auswertungscode-Angriff auf den Rang-5-Spezialfall wird bis zu dieser kurzen Anschlussprüfung geparkt.

