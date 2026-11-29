# Ein Lemma mit Beweis, zur Prüfung

Der folgende Text stammt von dritter Seite und ist ungeprüft. Bezeichnungen wie in `lean/prosa/s5_327_kette.md` (Abschnitte 1 und 5) und `lean/prosa/s8_familie_bauplan.md` (Abschnitte 1.1 und 1.3; dort stehen (SC), a_i, b_i, c_i, J, K′, f_0(N), V_0 = f_0(Ŝ), δ, Θ, J³_0 und die Glieder 0-a bis 0-e). Im Text ist D_N := f_0(N), p := dim K′, Y := {t : rk α_t = 1}.

**Erstes neues Lemma.** Für jeden Körper \(K\), alle \(m\ge1,r\ge0\) und jedes Verfahren \(V\) der Länge \(r\) für \(\langle3,2,m\rangle\) mit (SC) gilt
\[
 \dim f_0(\widehat S)\ \le\ 3\bigl(2\dim K'-|Y|\bigr).
\]
Hier ist \(Y=\{t:\operatorname{rk}\alpha_t=1\}\); weder (SN2) noch (FE) wird vorausgesetzt.

**Beweis des Lemmas.**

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
