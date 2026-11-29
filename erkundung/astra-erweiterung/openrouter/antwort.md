> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 29.11.2026, 23:17
> - Batch: Auftrag openrouter:batch-1795989917-ZDO0SgfPHquY88ryo6x2, abgegeben 29.11.2026, 23:05, fertig 29.11.2026, 23:11
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 101.339 · Ausgabe 10.986 (davon Denken 7.270) · gesamt 112.325
> - Kosten laut OpenRouter: 0,63 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

## 1. Restfälle und erster Bruch

**[aus den Dateien]** Ich verwende Gliednummern aus `s8_familie_bauplan.md`, §§1.3–1.4. Die Zahlenannahmen von \((L_k)\) ersetze ich wie in der Frage; die drei Bedingungen (SC), (SN2), (FE) bleiben unverändert. Schreibe
\[
 l=\operatorname{rk}L,\quad h=\operatorname{rk}H,\quad n=\dim N,\quad
 s=\dim\widehat S,\quad p=\dim K',\quad d=\dim K''.
\]
Nach Glied 0 und K-14 bis K-17 gelten mit \(q=\dim Q\):
\[
\begin{gathered}
 q=r-4m,\quad p=r-3m,\quad n=m-h,\quad l\le q,\quad
 2m+h\le l+2q,\\
 \Delta=2h-l\ge\min(2,n),\qquad s\ge n-\Delta,\qquad
 s>0\ \Longrightarrow\ s+2\le n .
\end{gathered}
\]
Glieder 0-d und 3b geben \(3m\le d\le 3p-3m+n\).

### 1a. Vollständige Liste für die genannten Ungleichungen

**[bewiesen]** Für \(k\ge1\) ist die Liste wie folgt. Die Alternativen in der letzten Spalte von A sind **zwei** Zahlentupel.

| Fall | \(l\) | \(h\) | \(n\) | \(s\) | \(p\) | \(d\) |
|---|---:|---:|---:|---:|---:|---:|
| A | \(4k+2\) | \(2k+2\) | \(3k+1\) | \(3k-1\) | \(9k+6\) | \(15k+9\) oder \(15k+10\) |
| B | \(4k+3\) | \(2k+3\) | \(3k\) | \(3k-3\) | \(9k+6\) | \(15k+9\) |
| C | \(4k+3\) | \(2k+3\) | \(3k\) | \(3k-2\) | \(9k+6\) | \(15k+9\) |

**[bewiesen]** Rechnung: \(q=4k+3,\ p=9k+6\), und (G) wird zu \(h\le l-2k\). Daher \(h\le2k+3\), also \(n\ge3k\ge 3\). Somit
\[
 l+2\le2h\le2l-4k,\qquad 4k+2\le l\le4k+3.
\]
Für \(l=4k+2\) erzwingen die beiden Schranken \(h=2k+2\); für \(l=4k+3\) erzwingen sie wegen der Ganzzahligkeit \(h=2k+3\). Im ersten Fall ist \(\Delta=2\), also \(s=n-2\). Im zweiten ist \(\Delta=3\), also \(n-3\le s\le n-2\), einschließlich \(s=0\) bei \(k=1\). Schließlich ist
\[
 0\le d-3m\le 3p-6m+n=n-3k .
\]
Damit sind alle Möglichkeiten aufgezählt, und rückwärts erfüllt jede Tabellenzeile mit jedem angegebenen \(d\) die Ungleichungen.

**[bewiesen]** Für \(k=1\), in der Reihenfolge \((l,h,n,s,p,d)\), ergibt das durch Einsetzen:
\[
 (6,4,4,2,15,24),\quad (6,4,4,2,15,25),\quad
 (7,5,3,0,15,24),\quad (7,5,3,1,15,24).
\]
Das ist Zulässigkeit **für das Zahlensystem**, nicht Realisierbarkeit. Schon mit den allgemeinen Abbildungen des Bauplans entfällt die erste dieser vier Zeilen.

### 1b. Wo die Gleichheiten verloren gehen

**[bewiesen]** Glied 0 ist allgemein. Auch Glied 1 ist kein Hindernis: \(5(r-1)=24m-2<24m+2\), also schließt Yang nach Streichen einer Nullform die kürzere Länge aus; der übrige Rahmen ist nach Glied 1a längenunabhängig. **Als einheitlicher Beweis bricht der Weg erstmals bei Glied 2:** \(l=q\) folgt nicht mehr, und selbst unter \(l=q\) folgt \(s=n-2\) nicht mehr.

**[bewiesen]** Für die genauere, fallweise Diagnose setze \(D_N=f_0(N)\), \(V_0=f_0(\widehat S)\). Zwei Dimensionen unterscheiden hier die Glieder 3, 4 und 5:
\[
 \dim J^3_0=2m-l,\qquad \dim\delta(D_N^3)=3n-s.
\]
Denn die Syzygienabbildung auf \(J^3\) hat Bild \(J+a_1J+a_2J\) der Dimension \(m+l\) (modulo \(J\) ist ihr Bild gerade \(\operatorname{im} L\)). Der Kern von \(\delta|_{D_N^3}\) besteht nach der Formel für \(\delta\) genau aus den \((a_2g,-a_1g,g)\) mit \(g\in V_0\). Ferner liegt \(\delta(D_N^3)\) in \(J^3_0\), da \(a_iD_N\subseteq J\) und die Syzygiensumme null ist.

- **[bewiesen] A:** Schon die **Folgerung zu Glied 2**, \(K'=J+a_1J+a_2J\), ist falsch: Die rechte Seite hat Kodimension eins in \(K'\). Auch **3c ist falsch**, nicht bloß unbewiesen. Denn beide obigen Syzygiendimensionen sind \(6k+4\); Glied 5 gilt also dennoch. Nach 0-e ist \(\Theta\delta(h)\) eine Summe von Produkten \(-\omega_{ij}h_{ij}\), nach 0-d also in \(K''\). Wegen Injektivität und Disjunktheit modulo \(K'\) folgt
  \[
  d\ge p+6k+4=3m+1.
  \]
  Zusammen mit (★) bleibt für ein Verfahren in A **nur \(d=3m+1\)**.
- **[bewiesen] B:** \(l=q\) und 3c tragen. Der erste verlorene Schluss aus den Restfallzahlen ist **4a**: Bei \(s>0\) liefert K-13 nur \(\dim(V_0P_1)\ge s+2=n-1\), nicht \(n\). Bei \(k=1\) ist 4a sogar unmöglich: \(V_0=0\), aber \(\dim D_N=3\). Glied 5 dagegen trägt unabhängig von 4a, denn \(2m-l=3n-s=6k+3\).
- **[bewiesen] C:** \(l=q\), 3c und 4a tragen: \(s=n-2>0\), und \(V_0P_1\subseteq D_N\) hat nach K-13 Dimension mindestens \(s+2=n\). Auch 4b folgt wie bisher aus \(a_iV_0\subseteq D_N,\ a_iD_N\subseteq J\). Der erste strukturelle Bruch ist **Glied 5 selbst**:
  \[
  \dim \delta(D_N^3)=6k+2<6k+3=\dim J^3_0.
  \]
  Es fehlt genau eine Syzygie. Eine Verbesserung der Abschätzung für \(d\) repariert das nicht: \(d=3m\) steht hier schon fest.

**[bewiesen]** Damit ist auch eine Aussage in `s7-01-uebertragbarkeit.md`, §1 Nr. 6 und §4.4, zu berichtigen: Nicht nur im Gleichheitsfall erzwingen die Ungleichungen \(\widehat S\ne0\). Hier ist für **jedes \(k\ge2\)** bereits der kleinste Tabellenwert \(3k-3>0\). Das Beispiel \(8/39\) mit \(s=0\) lässt sich in diesem Punkt nicht auf die Restklasse übertragen.

## 2. Ersatz für den vollständigen Ausschluss?

**[vermutet]** Für den Ausschluss von \(8/39\) sehe ich keinen vollständigen Weg. Insbesondere sehe ich weder, wie im Fall B ein lokaler Widerspruch **ohne** Vektor aus \(V_0\) entstehen soll, noch wie in C die zusätzliche Syzygie unter \(\Theta\) kontrolliert werden kann. Ich würde kein Ersatzlemma behaupten, das alle drei Fälle erledigt.

**[bewiesen]** Ein Teilergebnis liefert jedoch das Rangprofil-Lemma in der Antwort auf Frage 3 unten: Es schließt **B für \(k\ge2\)** und **A für \(k\ge3\)** aus. Hier die Anwendung. In A und B gilt, wie eben berechnet, Glied 5, und
\[
 K''=K'\oplus\Theta\delta(D_N^3)
\]
durch Inklusion und Dimensionsgleichheit. Dieser Raum ist unter \(a_1,a_2\) stabil: \(a_iK'\subseteq K''\), und bei \(a_i\Theta\delta(h)\) haben die Produkte mit \(\omega_{jl}\) nun Faktoren \(a_i h_{jl}\in J\); also greift wieder 0-d. Nach Faserzerlegung (K-6) und \(K^r=K''+b_0K'\) hat jede Faser der Größe \(t\) einen Anteil von Dimension mindestens \(t/2\) an \(K''\); auf \(\Omega\)-Fasern sogar von Dimension \(t\), weil dort \(b_0\) nach (FE) konstant ist. Summieren ergibt \(|Y|\ge2(r-d)\). Für \(e:=2p-|Y|\) folgt \(e\le 2(d-3m)\). In B ist also \(e=0\), in A ist \(e\le2\). Das unten bewiesene \(s\le3e\) widerspricht in B dem Wert \(3k-3\) für \(k\ge2\), in A dem Wert \(3k-1\) für \(k\ge3\). Für \(k=1\) ergibt sich keiner dieser Widersprüche.

## 3. Eine andere Erweiterung: untere Schranke mit Rangprofil

**[bewiesen] Zielaussage.** Für jeden Körper \(K\), jedes \(m\ge1\), jedes \(r\) und jedes Verfahren für \(\langle3,2,m\rangle\) der Länge \(r\) über \(K\) gilt mit \(e=\sum_t\operatorname{rk}\alpha_t-6m\):
\[
                         \boxed{\,8r+3e\ \ge\ 39m\,}.
\]
Insbesondere hat ein Verfahren, das die Rangsumme \(6m\) sättigt, Länge mindestens \(\lceil39m/8\rceil\). Dies ist **keine** unbedingte Schranke \(R_K\ge39m/8\). Der Vorteil gegenüber einem Angriff auf \(8/39\) ist, dass man weder Modulabschluss von \(K''\) noch eine vollständige Beschreibung der Syzygien braucht.

**[bewiesen] Erstes neues Lemma.** Für jeden Körper \(K\), alle \(m\ge1,r\ge0\) und jedes Verfahren \(V\) der Länge \(r\) für \(\langle3,2,m\rangle\) mit (SC) gilt
\[
 \dim f_0(\widehat S)\ \le\ 3\bigl(2\dim K'-|Y|\bigr).
\]
Hier ist \(Y=\{t:\operatorname{rk}\alpha_t=1\}\); weder (SN2) noch (FE) wird vorausgesetzt.

**[bewiesen] Beweis des Lemmas.**

1. Betrachte den Raum
   \[
   D=\{(u,t)\in K'\times K':(b_0u-t)|_Y=0\}.
   \]
   Er hat Dimension \(e=2p-|Y|\): Die Abbildung \((u,t)\mapsto(b_0u-t)|_Y\) ist surjektiv. Denn nach Brent (D) spannen \(K'\) und die \(b_iJ\) ganz \(K^r\) auf, und auf \(Y\) gilt \(b_i j=b_0 a_i j\) mit \(a_i j\in K'\). Unter (SC) ist zudem \(2p-|Y|=\sum_t\operatorname{rk}\alpha_t-6m\), da die Ränge eins oder zwei sind.

2. Setze \(a=a_1,\ c=c_1,\ b=b_0\). Für \(h\in D_N\) ist \(ah\in J\); definiere
   \[
   u(h)=\pi(ah)-a\pi(h)+ch,\qquad t(h)=b\pi(ah)-b_1\pi(h).
   \]
   Beide liegen in \(K'\): Für \(u\) benutze \(u(h)=\kappa(ah)+(ch-a\kappa(h))\) und (C′), für \(t\) Brent (B). Aus \(b_1=ab+c\) folgt
   \[
   b u(h)-t(h)=c(\pi(h)+bh).
   \]
   Rechts steht auf \(Y\) null; also gehört das Paar zu \(D\). Insbesondere liegt \(c(\pi(h)+bh)\) im festen Raum \(E=\{bu-t:(u,t)\in D\}\) der Dimension höchstens \(e\).

3. Für \(v\in V_0\) gehören **beide** \(v,av\) zu \(D_N\). Daher liefert die Identität
   \[
   c^2v=c\,u(v)-c(\pi(av)+bav)+a\,c(\pi(v)+bv)
   \]
   die Inklusion \(c^2 V_0\subseteq c\,\mathrm{pr}_1 D+E+aE\). Die rechte Seite hat Dimension höchstens \(3e\).

4. Multiplikation mit \(c\) ist auf \(D_N\) injektiv: Für \(h\in D_N\) liegt \((ah,-h,0)\) in \(J^3_0\) und hat \(\Theta\)-Bild \(-ch\). Ist \(ch=0\), liefert die Injektivität aus 0-d also \(h=0\). Punktweise über einem Körper hat \(c^2\) denselben Multiplikationskern wie \(c\). Somit \(\dim V_0=\dim c^2V_0\le3e\).

**[bewiesen] Folgerung für die Zielaussage.** Im normalisierten Fall mit (SN2) geben K-16 und (G)
\[
 s\ge m-3h+l\ge 7m-2l-6q\ge 7m-8q=39m-8r .
\]
Da \(f_0\) injektiv ist, gibt das Lemma \(s\le3e\). Für ein beliebiges Verfahren streiche Nullformen, erweitere auf einen unendlichen Körper und normalisiere nach K-8, K-10 bis K-12. Die Rangsumme bleibt dabei erhalten (invertible Basiswechsel und Skalierung); die Länge kann nur beim Streichen sinken. Damit folgt die behauptete Ungleichung auch für die ursprüngliche Länge.

**[bewiesen] Konkrete Gegenprobe.** An einem beliebigen skalierten Verfahren kann man durch Gauß-Elimination \(D_N=J\cap a_1^{-1}J\cap a_2^{-1}J\) und \(V_0=D_N\cap a_1^{-1}D_N\cap a_2^{-1}D_N\) berechnen. Ein Ergebnis \(\dim V_0>3(2r-6m-|Y|)\) bei bestätigten Brent-Gleichungen würde dem neuen Lemma direkt widersprechen. Dafür ist kein Verfahren im unbekannten Restfall erforderlich.
