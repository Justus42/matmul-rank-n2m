> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 29.11.2026, 23:41
> - Batch: Auftrag openrouter:batch-1795991444-kdtSXZxrdgwBnLo3g2dk, abgegeben 29.11.2026, 23:30, fertig 29.11.2026, 23:39
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 86.904 · Ausgabe 27.121 (davon Denken 23.404) · gesamt 114.025
> - Kosten laut OpenRouter: 0,89 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**[bewiesen]** Für beliebige Länge sind sowohl \(e\le\delta\) als auch \(e\le2\delta\) falsch. Es gibt über \(\mathbb C\) für jedes \(m\ge1\) ein Verfahren mit (SC), (SN2), (FE) und
\[
                    r=6m,\qquad e=6m,\qquad \delta=2m.
\]
Eine universelle Schranke \(e\le c\delta+c'\) mit festem \(c'\) müsste also \(c\ge3\) haben. Für \(c\ge3\) habe ich weder einen Beweis noch eine Widerlegung. Das Lemma aus der ersten Antwort hält dagegen der Prüfung stand; sein Beweis gibt sogar \(\dim f_0(\widehat S)\le2e\).

## 1. Gegenbeispiel und bedingte Fassung

**[bewiesen]** Zunächst \(m=1\). Sei \(P(X)=X^6-X-1\), und seien die sechs Indizes \(t\) seine komplexen Nullstellen. Sie sind verschieden: Eine gemeinsame Nullstelle von \(P,P'\) müsste \(t^5=1/6\) und \(t=-6/5\) erfüllen. Setze
\[
 u(t)=(t^2,t,1)^{\mathsf T},\qquad v(t)=(t^3,1).
\]
Die sechs Einträge von \(u(X)v(X)\) sind genau die Monome der Grade \(0,\ldots,5\). Für eine Matrix \(A\in\mathbb C^{3\times2}\) sei \(\lambda_A\) das lineare Funktional auf diesen Polynomen, das jeden Eintrag von \(u(X)v(X)\) auf den entsprechenden Eintrag von \(A\) abbildet. Lagrange-Interpolation, eintragsweise angewandt, gibt
\[
 A=\sum_t \lambda_A\!\left(\frac{P(X)}{X-t}\right)
                  \frac{u(t)v(t)}{P'(t)}.
\]
Also erhält man ein Verfahren für \(AB\) mit \(\alpha_t(A)=\lambda_A(P(X)/(X-t))\), \(\beta_t(B)=v(t)B\), \(C_t=u(t)/P'(t)\).

**[bewiesen]** Die beiden Spalten der Koeffizientenmatrix von \(\alpha_t\) sind
\[
 a(t)=(1,t,t^2)^{\mathsf T},\qquad
 b(t)=(t^3,t^4,t^5-1)^{\mathsf T}.
\]
Das folgt durch Division von \(P\) durch \(X-t\), wobei die Koeffizienten der Grade \(5,4,3\) die erste Spalte liefern. Somit gelten (SC) und (FE), letzteres wegen der verschiedenen \(t\). Alle sechs Matrizen haben Rang zwei, denn \(b(t)-t^3a(t)=(0,0,-1)^{\mathsf T}\). Für \(B\ne0\) verschwindet \(v(t)B\) an höchstens drei der sechs Stellen. Auf mindestens drei verschiedenen Stellen sind \(1,t,t^2\) linear unabhängig als Auswertungsvektoren; damit gilt (SN2).

**[bewiesen]** Schreibe \(E_j\) für den Raum der Auswertungen von Polynomen vom Grad \(\le j\) an den sechs Stellen. Es ist \(K'=E_2\): Für \(\deg f\le4\) gilt \(\sum_t f(t)/P'(t)=0\) durch Vergleich des Koeffizienten von \(X^5\) in der Lagrange-Formel. Daher ist \(W(E_2)=0\); andererseits hat \(W\) wegen der Vandermonde-Spalten \(u(t)/P'(t)\) Rang drei. Nun ist
\[
             K''=E_2+X E_2+X^2 E_2=E_4 .
\]
Also ist \(e=12-6=6\) und \(\delta=5-3=2\).

**[bewiesen]** Für beliebiges \(m\) verwende dieses Verfahren getrennt für jede Ausgabespalte. Die \(\alpha_t\) werden identisch wiederholt, also bleibt (FE) erhalten. Bei nichtverschwindendem \(B\) prüft eine seiner nichtverschwindenden Spalten bereits (SN2). Sowohl \(W\) als auch die Koordinatenmultiplikationen wirken blockweise, sodass \(K'\) und \(K''\) direkte Summen der jeweiligen Einzelräume sind. Das beweist die eingangs angegebenen Zahlen. Das Beispiel beansprucht **nicht**, \(e\le2\delta\) für Verfahren kleinster Länge zu widerlegen.

**[bewiesen]** Eine allgemeine Fassung mit einem zusätzlichen Defekt ist folgende. Unter (SC), (FE) setze \(M=K[a_1,a_2]K'\) und \(\eta=\dim M-\dim K''\). Dann
\[
                         e\le2\delta+2\eta .
\]
In der Tat ist \(K^r=K''+b_0K'\subseteq M+b_0M\). Der Modul \(M\) zerfällt durch die polynomialen Faserindikatoren in seine Faseranteile \(M_\xi\). Auf jeder Faser folgt \(|T_\xi|\le2\dim M_\xi\), auf einer Rang-zwei-Faser sogar \(|T_\xi|=\dim M_\xi\), weil dort \(b_0\) nach (FE) konstant ist. Summieren gibt \(r-\dim M\le |Y|/2\). Mit \(e=2(r-3m)-|Y|\) folgt die Aussage. Im Beispiel ist sogar \(M=K^r\) und die Schranke exakt. Die unkontrollierte Größe bei diesem Zählbeweis ist also konkret die **Dimension, die nach \(K''\) noch bis zum Modulabschluss hinzukommt**.

**[aus den Dateien]** Benutzt sind hierfür `s8_familie_bauplan.md`, §1.3, 0-a, 0-b(ii), 0-d(i) (allgemeines \(m,r\)), und `s5_327_kette.md`, K-2, K-6 (allgemeine Interpolation und Modulzerlegung). Die Zählung entspricht `s7-01-uebertragbarkeit.md`, §4.2, hier auf \(M\) statt auf \(K''\) angewandt. Der Schluss, \(K''\) **selbst** sei ein Modul, steht im S8-Bauplan in Glied 6c nur für die Gleichheitsfamilie. Die sieben Rechnungen in `s7-07-einordnung-gegenbeispiel.md`, §3.2, sind keine allgemeine Voraussetzung.

## 2. Was die Zahlenungleichungen liefern

**[bewiesen]** Ich trenne die Rechnung unter einer hypothetischen reinen \(\delta\)-Schranke von der unbedingten Folgerung. Setze \(q=r-4m,\ l=\operatorname{rk}L,\ h=\operatorname{rk}H,\ n=m-h,\ s=\dim\widehat S\). Für die Rechnung mit **genau dem gefragten Lemma \(s\le3e\)** und einer Zusatzannahme \(e\le c\delta\), \(c\in\mathbb Z_{\ge1}\), setze \(T=3c\). Für \(m\ge2\) lautet das Ergebnis
\[
 \boxed{\displaystyle
 r\ \ge\ \max\left\{\left\lceil\frac{24m+2}{5}\right\rceil,\
                \left\lceil\frac{(24T-9)m+2T-4}{5T-2}\right\rceil\right\}.}
\]
Als Rangschranke setzt das voraus, dass die Zusatzannahme für die zu untersuchenden normalisierten Verfahren minimaler Länge verfügbar ist.

**[aus den Dateien]** Die verwendeten Zutaten sind S5, K-14 bis K-17 einschließlich (G), und S8, Glied 3b für (★), **nicht** 3c. Sie stehen für allgemeines \(m,r\) da. Die Reduktion auf Normalform für eine Rangschranke erfolgt nach Körpererweiterung (S5, K-8), ohne Nullformen bei minimaler Länge (K-9), mit S8, Glied 1a.

**[bewiesen]** Herleitung: Es genügt, \(r<5m\) zu untersuchen, da beide gerundeten Terme für \(m\ge2\) höchstens \(5m\) sind. Wegen \(l\le q\) und (G) gilt
\[
 l\ge 3m-n-2q,\qquad n\ge3(m-q)\ge3.
\]
Folglich gibt K-17 \(l\le2m-2n-2\), also \(n\le2q-m-2\). Mit der vorigen **unteren** Schranke für \(l\) gibt K-16
\[
 s\ge 3n-2m+l\ge 2n+m-2q .
\]
Andererseits ist nach (★) \(\delta\le n+3q-3m\). Somit
\[
 (3T+1)m\le(3T+2)q+(T-2)n
          \le(5T-2)q-(T-2)(m+2).
\]
Einsetzen von \(q=r-4m\) ergibt den zweiten Term. Der erste folgt bereits aus \(3(m-q)\le n\le2q-m-2\). **Für \(c=2\) ist also \((135m+8)/28\) die stärkere Rechnung**, nicht \((183m+12)/38\). Der Gewinn kommt daher, dass \(n\) bis zur Kombination mit (★) auf beiden Seiten erhalten bleibt.

**[bewiesen]** Zur Optimalität *für das numerische System*: Nimm \(r\) gleich der eingerahmten rechten Seite, \(u=5m-r\), und setze
\[
 h=2u+2,\quad l=4u+2,\quad n=m-2u-2,\quad
 s=\max(0,n-2),\quad \delta=m-5u-2,\quad e=\lceil s/3\rceil .
\]
Die Yang-Schranke gibt \(m\ge5u+2\), also \(l\le q,\ n,\delta\ge0\). (G) und (★) sind Gleichheiten, \(\Delta=2\), und K-16, K-17 sowie \(s>0\Rightarrow s+2\le n\) sind erfüllt. Die zweite gerundete Schranke ist gerade \(n-2\le T\delta\); also gilt auch \(e\le c\delta\). Das ist keine Behauptung der Realisierbarkeit. Für \(m=1\) ist der tatsächliche Rang sechs: Die sechs Matrizen des ersten Eingangs müssen durch die \(\alpha_t\) getrennt werden, und sechs Summanden genügen.

**[bewiesen]** Vergleichswerte; die drei mittleren Spalten sind **hypothetisch**, auch \(c=3\) ist nicht allgemein bewiesen:

| \(m\) | \(\lceil(24m+2)/5\rceil\) | \(c=1\) | \(c=2\) | \(c=3\) | \(5m\) |
|---:|---:|---:|---:|---:|---:|
| 8 | 39 | 39 | 39 | 39 | 40 |
| 12 | 58 | 59 | 59 | 59 | 60 |
| 13 | 63 | 64 | 63 | 63 | 65 |
| 60 | 289 | 291 | 290 | 290 | 300 |
| 100 | 481 | 485 | 483 | 482 | 500 |

**[bewiesen]** Mit der hier tatsächlich bewiesenen Fassung \(e\le2(\delta+\eta)\) und ohne weitere Kontrolle von \(\eta\) folgt aus diesen **Zahlenungleichungen allein** keine Verbesserung über Yang: Man kann in obigem Zahlentupel schon \(r=\lceil(24m+2)/5\rceil\) nehmen und \(\eta=r-(3m+\delta)\) setzen, entsprechend der trivialen Obergrenze \(\dim M\le r\). Dann gilt \(e=\lceil s/3\rceil\le2(r-3m)=2(\delta+\eta)\). Dies schließt zusätzliche *strukturelle* Ausschlüsse, etwa über Glied 6c der Gleichheitsfamilie, nicht aus.

## 3. Prüfung der vier Schritte

**[aus den Dateien]** Im Folgenden bezeichnen 0-a bis 0-d die allgemeinen Glieder von S8, §1.3. Ihre S5-Vorbilder K-21, K-22, K-25 sind im Wortlaut auf \(7/34\) zugeschnitten. Es wird weder die dortige Dimension von \(J^3_0\) noch \(K'=J+a_1J+a_2J\) benötigt.

1. **[bewiesen]** Setze \(b=b_0,\ p=\dim K'\). Die Abbildung \(K'^2\to K^Y\), \((u,t)\mapsto(bu-t)|_Y\), ist surjektiv: Nach 0-c(D) genügen als Erzeuger die Einschränkungen von \(K'\) und \(b_iJ\); letztere stimmen auf \(Y\) mit \(ba_iJ\) überein (0-a), und \(a_iJ\subseteq K'\) nach 0-c(A). Ihr Kern \(D\) hat Dimension \(2p-|Y|=e\) nach 0-b(ii) und der Rangzählung aus 0-a. Nur (SC).

2. **[bewiesen]** Dies ist die knappste Stelle: **\(\pi(ah)\) darf nur gebildet werden, weil \(ah\in J\)**. Setze \(a=a_1,\ c=c_1,\ D_N=f_0(N)\). Für \(h\in D_N\) liefert 0-b(iii) diese Inklusion. Dann sind
   \[
   u=\pi(ah)-a\pi(h)+ch=\kappa(ah)+(ch-a\kappa(h)),\qquad
   t=b\pi(ah)-b_1\pi(h)
   \]
   beide in \(K'\), durch 0-c(C′) bzw. 0-c(B). Die \(\kappa\)-Terme haben dieses Vorzeichen, weil \(bah=abh\). Aus \(b_1=ab+c\) folgt \(bu-t=c(\pi(h)+bh)\), auf \(Y\) also null. Damit ist \(F:h\mapsto(u,t)\) linear nach \(D\). Nur (SC).

3. **[bewiesen]** Schreibe \(G:D\to K^r,\ (u,t)\mapsto bu-t\). Für \(v\in V_0=f_0(\widehat S)\) liegen \(v,av\in D_N\) nach 0-b(iv). Direktes Einsetzen aus Schritt 2 gibt
   \[
   c^2v=(c\,\mathrm{pr}_1+aG)F(v)-GF(av).
   \]
   Das beweist die alte Dimensionsabschätzung und zugleich die Verbesserung: Die rechte Seite liegt in der Summe von **zwei** Bildern von \(D\), nicht notwendig drei. Die Beiträge \(c\,\mathrm{pr}_1F(v)\) und \(aGF(v)\) benutzen dasselbe \(F(v)\). Also \(\dim c^2V_0\le2e\). Nur (SC).

4. **[bewiesen]** Für \(h\in D_N\) liegt \((ah,-h,0)\in J^3_0\), und sein \(\Theta\)-Bild ist \(-ch\). Nach 0-d(ii) ist \(\Theta\) dort injektiv. Aus \(c^2h=0\) folgt punktweise \(ch=0\), also \(h=0\). Mithin \(\dim V_0=\dim c^2V_0\le2e\). Auch dieser Schritt braucht nur (SC), weder (FE) noch (SN2) noch einen Modulabschluss. Verwendet man diese **verschärfte** Lemmafassung in der bedingten Rechnung von Frage 2, ist dort \(T=2c\) statt \(3c\) zu setzen; die fehlende allgemeine Kontrolle von \(e\) durch \(\delta\) ersetzt das nicht.
