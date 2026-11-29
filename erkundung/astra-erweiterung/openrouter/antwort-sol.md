> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 29.11.2026, 23:37
> - Batch: Auftrag openrouter:batch-1795991446-kpR03VK4piRo294zF7sB, abgegeben 29.11.2026, 23:30, fertig 29.11.2026, 23:31
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 65.018 · Ausgabe 1.692 (davon Denken 395) · gesamt 66.710
> - Kosten laut OpenRouter: 0,07 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**Ich finde in den vier Schritten keine Stelle, an der die Folgerung nicht gilt.** Der Beweis braucht neben den Brent-Gleichungen des Verfahrens nur (SC), nicht (SN2), (FE) oder die Zahlen des Restfalls. Einige Begründungen sind knapp; insbesondere muss \(\pi\) wie in K-22 gelesen werden.

**Schritt 1 – „Die Abbildung \((u,t)\mapsto(b_0u-t)|_Y\) ist surjektiv.“** Das folgt. Nach Brent (D) ist \(K^r=K'+\sum_{i=0}^2 b_iJ\). An jedem Index in \(Y\) ist die zweite Spalte der Koeffizientenmatrix ein Vielfaches der ersten. Weil deren erster Eintrag nach (SC) gleich \(1\) ist, ist der Faktor \(b_0\). Also gilt \(b_i j|_Y=(b_0(a_i j))|_Y\), wobei \(a_i j\in K'\) nach (A). Durch Einschränken der Brent-Zerlegung erhält man daher
\[
K^Y=K'|_Y+(b_0K')|_Y.
\]
Das ist genau das Bild der angegebenen Abbildung: Das Minuszeichen ändert den Unterraum \(K'|_Y\) nicht. Da \(D\) ihr Kern ist, folgt \(\dim D=2p-|Y|\). Auch der letzte Satz stimmt: \(p=r-3m\) nach 0-b(ii), und wegen (SC) haben alle \(\alpha_t\) Rang \(1\) oder \(2\). Somit ist \(\sum_t\operatorname{rk}\alpha_t=2r-|Y|\).

**Schritt 2 – „Für \(h\in D_N\) ist \(ah\in J\)“ und „Beide liegen in \(K'\)“.** Der erste Satz folgt aus 0-b(iii); auch \(h\in J\). Damit sind beide Argumente von \(\pi\) in dessen Definitionsbereich. Gemeint ist die lineare Abbildung
\[
\pi:J\longrightarrow K^r,\qquad \pi\Bigl(\sum_k y_kq_k\Bigr)=\sum_k y_kp_k,
\qquad \kappa(j)=\pi(j)-b_0j.
\]
Sie ist wegen der linearen Unabhängigkeit der \(q_k\) wohldefiniert. \(\pi\) ist hier keine Projektion nach \(K'\); vielmehr liegt \(\kappa(j)\) nach (C) mit \(i=0\) und \(a_0=1\) in \(K'\). In der Formel für \(u(h)\) heben sich beim Einsetzen von \(\pi(j)=b_0j+\kappa(j)\) die beiden Terme \(b_0ah\) auf. Es bleibt \(\kappa(ah)+(ch-a\kappa(h))\), und beide Summanden liegen nach 0-c in \(K'\). Für \(t(h)\) liegen \(b_0\pi(ah)\) und \(b_1\pi(h)\) einzeln nach (B) in \(K'\).

Auch die anschließende Identität stimmt: \(bu(h)-t(h)=(b_1-ab)\pi(h)+bch=c(\pi(h)+bh)\). Da \(c|_Y=0\), gehört das Paar zu \(D\). Der Raum \(E\) ist ein lineares Bild von \(D\), also \(\dim E\le e\).

**Schritt 3 – „Beide \(v,av\) [gehören] zu \(D_N\)“, Identität und Dimensionszählung.** Die doppelte Zugehörigkeit folgt direkt aus 0-b(iv); insbesondere wird keine Invarianz von ganz \(D_N\) unter \(a\) behauptet. Setzt man \(u(v)\) in die rechte Seite der Identität ein, kürzen sich die \(\pi\)-Terme paarweise. Die übrigen Terme sind \(c^2v-cbav+acbv=c^2v\), da punktweise multipliziert wird. Schritt 2 liefert für \(h=av\) und \(h=v\) die Beiträge in \(E\) bzw. \(aE\); \(cu(v)\) liegt in \(c\,\mathrm{pr}_1D\). Jeder der drei Räume ist ein lineares Bild von \(D\) und hat daher Dimension höchstens \(e\). Die Summe muss nicht direkt sein.

**Schritt 4 – „Multiplikation mit \(c\) ist auf \(D_N\) injektiv“.** Für \(h\in D_N\) liegen \(ah,-h,0\) in \(J\), und die definierende Relation für \(J^3_0\) ist \(ah-a_1h=0\). Das \(\Theta\)-Bild ist \((b_0a-b_1)h=-ch\). Die verwendete Injektivität ist 0-d(ii), die aus Brent (D) folgt; die bedingte Dimensionsformel in 0-d(iii) wird nicht gebraucht. Also folgt aus \(ch=0\) tatsächlich \(h=0\). Über einem Körper gilt koordinatenweise \(c_t^2h_t=0\) genau dann, wenn \(c_th_t=0\); somit ist auch die Multiplikation mit \(c^2\) auf \(V_0\subseteq D_N\) injektiv.

**Zu den Voraussetzungen:** Die Definitionen sind in den Beilagen vorhanden. Aus K-22 wird die Bedeutung von \(\pi,\kappa\) übernommen, nicht der dortige Rahmen \(m=7,r=34\). Die benötigten Brent-Aussagen und Raumbeschreibungen stehen in 0-a bis 0-d für allgemeine \(m,r\); weder die Restfallzählung noch eine Fasereigenschaft geht ein.
