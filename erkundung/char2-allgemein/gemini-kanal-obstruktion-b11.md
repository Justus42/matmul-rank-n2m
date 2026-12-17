Außerhalb der Stufen, ungeprüft, kein Status.

# Ansatz 1: Universelle Kanal-Obstruktion, Analyse des $B_{11}$-Rests und Verallgemeinerung auf positive Defekte ($d \ge 1$)

**Stand:** 17. Dezember 2026. Arbeitsbericht aus der Gemini-App auf Basis des Forschungsdossiers vom 16.12.2026 (Lesestand `#1422`, `02d22491a3e438a583116fd5a039c7c160972179`) samt Anhängen E–M sowie des Nachtrags vom 17.12.2026 (Lesestand `#1437`, `8cf7d606ce34ada8e3c5b2a3a20a61d11ada452d`). Keine Repo-Änderung, kein Lean-Bau, kein Rechnerlauf, keine unabhängige Gegenlesung.

## 0. Gesamtüberblick und Hauptergebnisse

Ziel dieses Arbeitsstrangs ist ein gemeinsamer, übertragbarer Strukturhebel für die positiven Defektprofile ($d \ge 1$) im Dachziel $5R_K(\langle 3,2,m\rangle) \ge 24m+8$ (insbesondere $B_{11}, C_{11}, E_{11}$, die $m=12$-Profile $C$–$J$ sowie $M17a, M17c$).

**Zusammenfassung der Hauptergebnisse — hergeleitet (Prosa):**

1. **Widerlegung des Einkanalzwangs (Abschnitt 1):** Das Freier-Kanal-Lemma aus dem Nachtrag §2 ist als Implikation korrekt (sogar unter einer schwächeren $H$-lokalen Voraussetzung), aber **in sämtlichen freien Profilen mit** $d + h^* \le 2$ **strukturell leer**: Schon der reguläre, fehlerfreie Koszul-$\Omega$-Raum $Z_{\mathrm{Kos}} = \Theta(\Delta(H^3))$ erzwingt für jede freie Ergänzungspräsentation (FP)
   

   $$
   3(\dim G' - \dim D') + 2(\dim G'' - \dim D'') \le d + h^*
   $$

   
   (und unter der wörtlichen Voraussetzung des Nachtrags sogar $\le d - d_\Omega$). Folglich ist in $B_{11}$**-Rest,** $C_{11}, E_{11}, F_{12}, G_{12}, J_{12}, M17a$ **und** $M17c$ ein Einkanalzwang ($\dim D' = 1$) — und allgemeiner jede echte Kanalreduktion $D' \subsetneq G'$ — **mathematisch unmöglich**.

2. **Vollständige Struktur- und Differentialanalyse des** $B_{11}$**-Rests (**$u=1, k_H=8, L=12$**, Char. 2; Abschnitte 2–5):**

   * Alle drei Fehleroperatoren $D, E, B$ sind auf $hP_1$ spurfrei und faktorisieren über denselben zweidimensionalen Quotienten $H/K_D$; $f\vert{}_Y$ und $w\vert{}_Y$ sind auf dem einzelnen $Y$-Punkt $P_D = V(\alpha_1, \alpha_2)$ lokalisiert; $f\vert{}_\Omega, v\vert{}_\Omega$ sind linear unabhängig; die $2\times 3$-Hilbert-Burch-Struktur plus K35a zwingt $Q_{\mathrm{rel}}$ und $C_2$ in eine starre Aufspaltung am Schema $Z_0 = V(L_1, Q_{\mathrm{lin}})$.

   * Der Kegelschnitt $C_2(X)$ ist irreduzibel; $(D, E, B)$ und $(f, w, v)$ sind jeweils linear unabhängig; auf $Y$ gilt $C\vert{}_Y = K'\vert{}_Y$ mit $\vert{}Y_{P_D}\vert{} \ge 3$ und $\dim W_{P_D} \ge 2$.

   * Der quadratische Dreieckszeuge auf $K_2(K_D)$ liefert die scharfe Dichotomie **(D-diag)** vs. **(D-grad)**.

   * Im bewegten Rahmen über $F_0 = \overline{K}(z)$ gilt exakt $B(x_i) = \partial_z(E(x_i))$; $C_2(z; X) = C_2^{(0)}(X) + z C_2^{(1)}(X)$ ist ein **konstantes Büschel** teilerfremder Quadriken über $\overline{K}$, $Q_{\mathrm{rel}} \in \overline{K}[X]_2$ ist konstant und quadratfrei, und $I = \{\omega\in\Omega : h_\omega \neq 0\}$ zerfällt über die höchstens **drei** Wurzeln der kubischen Halbdiskriminante $\Delta_{\mathrm{hom}} = 0$ in feste Normalenebenen-Zweige (mindestens zwei besetzt).

   * **Negativer Befund (explizites Gegenmodell):** Ein explizites Zwei-Zweig-Gegenmodell über $\overline{\mathbb F_2}(z)$ beweist, dass $(D, E, B, C_2, \partial_z)$ samt Spurfreiheit und Rangtest $\operatorname{rk}(n_\omega\otimes a_\omega)_{\omega\in I} = 8$ den $B_{11}$-Rest allein **nicht** ausschließen.

   * **Neue globale Differentialkopplung:** In einer $\nabla_z$-konstanten Basis $(y_1, y_2)$ von $K_D$ gilt global $(\partial_z A)(a) y_1 + (\partial_z B)(a) y_2 = u_B(j(q)) = c_1(q) f + c_2(q) v$.

3. **Charakteristikfreie Verallgemeinerung und neue Ausschlüsse (Abschnitt 6):** Die Konstanzdarstellung von $U$ und $\mathscr D$, das Drei-Fehler-System $(F, G)$ samt $\nabla_z$-Invarianz von $K_{\mathrm{ef}}$ und die freie Modul-Syzygienschranke auf $(S\cap\mathcal L)^3 \xrightarrow{a^t} C$ gelten charakteristikfrei für beliebige skalierte bewegte $\langle 3,2,m\rangle$-Rahmen und schließen ohne Enumeration ganze Zweige aus:

   * $E_{11}$ **(alle Körper, beliebiges** $\Delta_A$**):** $k_H \in \{10, 11\}$ mit $\dim\mathcal L \le 1$ fällt komplett; bei $k_H = 11$ fallen $B \in \{3, 4\}$ für alle $u$ sowie $B = 2$ und $(B,R)=(1,1)$ für alle $u \le 1$.

   * $C_{11}$ **(alle Körper, insb. Char. 2):** der gesamte Zweig $\dim(S\cap\mathcal L) \le 2$ (inkl. $d_\Omega = 0$, $q = 0$, $U \not\subseteq S$) fällt komplett.

   * $J_{12}$ **(alle Körper):** der gesamte Zweig $\dim(S\cap\mathcal L) \le 2$ fällt komplett.

## 1. Rekonstruktion und universelle Obstruktion des Freier-Kanal-Lemmas

### 1.1 Eingänge und Spaltenraum-Dualität für $\beta_H$

**Übernommen (Quelle):** Gemeinsamer bewegter SC/FE-Rahmen über $F = k(z)$ für ein minimales Verfahren der Länge $r$ von $\langle 3,2,m\rangle$ (Dossier Anhang A.1 §1.1, §5.1; Nachtrag §2). Bezeichnungen: $a=(1,a_1,a_2)$, $b=(b_0,b_1,b_2)$, $c_i=b_i-a_i b_0$ ($c_0=0$), $J=\operatorname{im} Q$, $\pi(Q\xi)=p_\beta\xi$, $K'=\ker\Gamma$ ($\dim K'=r-3m$), $S=JP_1$ ($\dim S=r-3m-g$), $C=K'P_1$ ($\dim C=\dim K'+\rho_J+d$), $H=\{h\in J:a_1h,a_2h\in J\}$ ($\dim H=n$), $W=\{w\in H:a_1w,a_2w\in H\}$ ($\dim W=s$), $k_H=\dim HP_1$, $L=\dim HP_2$, $Z=\Theta(J^3_0)\subseteq C\cap F^\Omega$ ($\dim Z=\rho_J$, $Z\cap K'=0$), $U=K'\cap F^\Omega$ ($\dim U=u$), $\dim(C\cap F^\Omega)=u+\rho_J+d_\Omega$, $h^*=\rho_J-(3n-s)$.

Im Nachtrag §2 sind $A=F^3$, $U_{\mathrm{in}}=F^m$, $E_{\mathrm{out}}=A\otimes U_{\mathrm{in}}$, $M=\operatorname{span}\{w_t\}$ ($\dim M=r$) und $B=\nu(M)\subseteq E_{\mathrm{out}}^3$ ($\dim B=r-3m$), mit $\bar w_t=(a_t\otimes q_t,\, b_t\otimes q_t-a_t\otimes p_t,\, -b_t\otimes p_t)$. Zerlege $U_{\mathrm{in}}=U_H\oplus G'$ so, dass $q(U_H)=HP_1$ und $q(G')$ (im Folgenden ebenfalls $G'$) ein Komplement von $HP_1$ in $J$ bildet ($\dim G'=m-k_H=j$). Mit $\Pi:E_{\mathrm{out}}\to A\otimes U_H$ längs $E_{G'}=A\otimes G'$ gelten $d_{G'}=\dim(B\cap E_{G'}^3)=\dim K_{G'}-\delta_{G'}+\eta_{G'}$ und $\beta_H=\delta_{G'}+g-\eta_{G'}$.

**Lemma 1.1 (Spaltenraum-Dualität) — hergeleitet (Prosa).** Definiere den vom $H$-Block erzeugten Unterraum von $K'$ als

$$
W_H := HP_2 + \operatorname{span}\{\sigma_2(i,x),\; \sigma_3(i,x) : x\in HP_1,\; i\in\{0,1,2\}\} \subseteq K',
$$


wobei $\sigma_2(i,x) := a_i\pi(x)-b_i x \in K'$ und $\sigma_3(i,x) := b_i\pi(x) \in K'$. Dann gilt charakteristikfrei und **ohne Annahme einer freien Präsentation** exakt:

$$
\beta_H = \dim(W_H / HP_2).
$$

*Beweis.* Betrachte die $r\times(9m)$-Matrix $\bar W$ mit Zeilen $\bar w_t$. Alle Spalten liegen nach den Brent-Gruppen in $K'$. Da $\operatorname{rk}\bar W=\dim B=r-3m=\dim K'$, ist der Spaltenraum von $\bar W$ genau $K'$. Die Teilmatrix $\bar W_H$ aus den $U_H$-Spalten hat den Spaltenraum $W_H$ und den Zeilenraum $\Pi^3(B)\cong B/(B\cap E_{G'}^3)$, also $\dim W_H = \dim B - d_{G'}$.
Ferner ist $V_1=\operatorname{pr}_1(B)$ der Zeilenraum des ersten Blocks von $\bar W$ (dessen Spaltenraum $S$ ist), somit $\dim V_1=\dim S$ und $\dim\Pi(V_1)=\dim((HP_1)P_1)=L$. Daraus folgt $\dim K_{G'}=\dim\ker(\Pi|_{V_1})=\dim S - L$. Einsetzen in $d_{G'}=\dim K_{G'}-\delta_{G'}+\eta_{G'}$ ergibt

$$
\dim W_H = (\dim S + g) - \bigl((\dim S - L) - \delta_{G'} + \eta_{G'}\bigr) = L + \delta_{G'} + g - \eta_{G'} = L + \beta_H.
$$


Wegen $HP_2\subseteq W_H$ und $\dim HP_2=L$ folgt $\beta_H=\dim(W_H/HP_2)$. $\square$

### 1.2 Separate Prüfung der freien Ergänzungspräsentation

Wir prüfen für jede relevante Profilklasse, wann

$$
K' = HP_2 \oplus G' P_1 \oplus G'', \qquad C = HP_3 \oplus G' P_2 \oplus G'' P_1 \tag{FP}
$$


mit injektiven Auswertungen $G'\otimes\mathcal P_2 \xrightarrow{\sim} G'P_2$ und $G''\otimes\mathcal P_1 \xrightarrow{\sim} G''P_1$ (also $\dim G''=g$) tatsächlich gilt.

**Lemma 1.2 (Gültigkeit von (FP)) — hergeleitet (Prosa).**

1. **Alle Profile mit** $e=0$ **und** $h^*=0$ (betrifft $C_{11}, E_{11}, F_{12}, G_{12}, J_{12}, M17a, M17c$, charakteristikfrei): (FP) gilt automatisch.
   *Beweis.* Aus $h^*=0$ folgt $\dim\Delta(H^3)=3n-s=\rho_J=\dim J^3_0$, also $J^3_0=\Delta(H^3)\subseteq (HP_1)^3$. Damit enthält $J^3_0$ keine Relation mit nichtnulliger $G'$-Komponente, d. h. $S=HP_2\oplus G'P_1$ mit $G'\otimes\mathcal P_1\xrightarrow{\sim} G'P_1$ und $K'=S\oplus G''$.
   Nach dem Homologielemma (Anhang J §6.1) gilt $e = e_S + 3g - (\dim C - \dim JP_2)$ mit $e_S=e(J,S)\ge 0$ und $\dim C-\dim JP_2\le 3g$. Aus $e=0$ folgen gleichzeitig:

   * $e_S=0$, also $R_2(J)=\mathcal P_1 R_1(J)=\mathcal P_1 R_1(HP_1)\subseteq HP_1\otimes\mathcal P_2$; somit $JP_2=HP_3\oplus G'P_2$ mit $G'\otimes\mathcal P_2\xrightarrow{\sim} G'P_2$;

   * $\dim C-\dim JP_2=3g$, also $C=JP_2\oplus G''P_1$ mit $G''\otimes\mathcal P_1\xrightarrow{\sim} G''P_1$.

2. $B_{11}$**-Rest (**$m=11, g=0, d=1, e=0, h^*=1, n=4, s=1, u=1, k_H=8, L=12$**, Char. 2):** Unter Übernahme von Astra #1418 §5 (Anhang E.1, dort noch nicht unabhängig gegengelesen) gilt (FP) mit $\dim G'=3, G''=0, \dim HP_3=16$.
   *Beweis.* Im formalen Modul $M_j=\mathcal P_j h\oplus\mathcal P_{j-1}h'\oplus(\mathcal P_{j-2}\otimes G')$ haben die Auswertungen nach $J,S,C$ für $j=2,3,4$ die Kerndimensionen $1,4,9$ (Dimensionen $12\to 11$, $25\to 21$, $43\to 34$). Die einzige Grad-2-Relation $R_{\mathrm{lin}}: L_1 h'=Q_{\mathrm{lin}} h$ ist rein in $H$ mit teilerfremden $L_1, Q_{\mathrm{lin}}$, und im Astra-Rest ist auch die einzige neue Grad-3-Relation $R$ rein in $H$ (ihre $G'$-Einträge verschwinden nach Anhang E.1 §5). Ihre Vielfachen $\mathcal P_1 R_{\mathrm{lin}}\oplus FR$ (Dim. 4) und $\mathcal P_2 R_{\mathrm{lin}}\oplus \mathcal P_1 R$ (Dim. 9) füllen die gesamten Kerne und liegen rein im $H$-Anteil. Daher $S=HP_2\oplus G'P_1$ ($12+9=21$) und $C=HP_3\oplus G'P_2$ ($16+18=34$) mit freien $G'$-Multiplikationen.

3. **Profile mit** $e=1$ **oder** $h^*\ge 1$ **außerhalb des** $B_{11}$**-Rests** ($C_{12}, D_{12}, E_{12}, H_{12}$): (FP) gilt dort im Allgemeinen **nicht** automatisch, da zusätzliche gemischte Relationen in $S$ oder $C$ die $G'$-Kanäle koppeln können. $\square$

### 1.3 Exakte Herleitung des Freier-Kanal-Lemmas (minimale Voraussetzungen)

Für $h\in H$ und $l\in\{1,2\}$ seien $u_l(h)=\pi(a_l h)-a_l\pi(h)+c_l h \in K'$ und $w_l(h)=b_0\pi(a_l h)-b_l\pi(h)\in K'$ die gerichteten ersten und zweiten Brent-Fehler. Definiere den rein $H$-erzeugten Unterraum von $C\cap F^\Omega$:

$$
T_H := \operatorname{span}\{ c_i h,\; a_l c_i h,\; c_i\pi(h),\; c_i\pi(a_l h) : h\in H,\; i,l\in\{1,2\} \} \subseteq C\cap F^\Omega.
$$

**Satz 1.3 (Freier-Kanal-Lemma, präzisierte Fassung) — hergeleitet (Prosa).** Es gelte (FP), und es seien $D'\subseteq G'$, $D''\subseteq G''$ Unterräume. Gelten:

* (K1) $u_l(H),\; w_l(H) \subseteq HP_2 \oplus D'P_1 \oplus D''$ für $l=1,2$, und

* (K2) $T_H \subseteq HP_3 \oplus D'P_2 \oplus D''P_1$ (insbesondere erfüllt unter der stärkeren Bedingung $C\cap F^\Omega \subseteq HP_3 \oplus D'P_2 \oplus D''P_1$ aus Nachtrag §2),

so gilt $W_H \subseteq HP_2 \oplus D'P_1 \oplus D''$ und folglich

$$
\beta_H \le 3\dim D' + \dim D''.
$$

*Beweis.* Für jedes $h\in H$ und $i,l\in\{1,2\}$ gelten elementar und charakteristikfrei die vier Identitäten:

$$
\begin{aligned}
a_i\sigma_2(0,h) - \sigma_2(i,h) &= c_i h, \tag{I1}\\
a_i\sigma_2(l,h) - \sigma_2(i,a_l h) &= a_l c_i h - a_i u_l(h), \tag{I2}\\
a_i\sigma_3(0,h) - \sigma_3(i,h) &= -c_i\pi(h), \tag{I3}\\
a_i\sigma_3(l,h) - \sigma_3(i,a_l h) &= -a_i w_l(h) - c_i\pi(a_l h). \tag{I4}
\end{aligned}
$$


Setze $M_K := HP_2\oplus D'P_1\oplus D'' \subseteq K'$ und $M_C := HP_3\oplus D'P_2\oplus D''P_1 \subseteq C$. Wegen (FP) gilt $K'\cap M_C = M_K$ sowie

$$
\frac{C}{HP_3+K'+M_C} \cong \left(\frac{G'}{D'}\otimes\frac{\mathcal P_2}{\mathcal P_1}\right) \oplus \left(\frac{G''}{D''}\otimes\frac{\mathcal P_1}{\mathcal P_0}\right). \tag{Q}
$$


Schreibe $x=\sigma_2(0,h) = x_H + x' + x''$ mit $x_H\in HP_2, x'\in G'P_1, x''\in G''$. Nach (I1) und (K2) liegt $a_i x$ für $i=1,2$ in $K'+M_C$. Aus (Q) folgt $a_i\bar x''=0$ in $(G''/D'')\otimes(\mathcal P_1/\mathcal P_0)$, also $x''\in D''$, sowie $a_i\bar x'=0$ in $(G'/D')\otimes(\mathcal P_2/\mathcal P_1)$. Schreibt man $\bar x'=\bar g_0+a_1\bar g_1+a_2\bar g_2$, erzwingt die Unabhängigkeit von $a_1^2, a_1a_2$ in $\mathcal P_2/\mathcal P_1$ sofort $\bar g_1=\bar g_2=0$. Also $x' = g_0 + x'_D$ mit $g_0\in G', x'_D\in D'P_1$.

Aus (I1) und (K2) folgt dann $\sigma_2(l,h) \equiv a_l g_0 \pmod{M_C}$ (sogar $\bmod M_K$). Einsetzen in (I2) liefert mit (K1) und (K2): $a_i a_l g_0 \in K' + M_C$. In (Q) ergibt dies $a_i a_l \bar g_0 = 0$ in $(G'/D')\otimes(\mathcal P_2/\mathcal P_1)$, also $g_0\in D'$. Damit liegen $\sigma_2(0,h)$, $\sigma_2(i,h)$ (via (I1)) und $\sigma_2(i,a_l h)$ (via (I2)) sämtlich in $K'\cap M_C = M_K$. Zudem gilt $\sigma_2(0,a_l h)=\sigma_2(l,h)+u_l(h)\in M_K$.

Genau derselbe zweistufige Schluss mit (I3) und (I4) auf $y=\sigma_3(0,h)$ (nebst $\sigma_3(0,a_l h)=\sigma_3(l,h)+w_l(h)$) liefert $\sigma_3(i,x)\in M_K$ für alle $x\in HP_1$. Also $W_H\subseteq M_K$, und Lemma 1.1 gibt $\beta_H\le\dim(M_K/HP_2)=3\dim D'+\dim D''$. $\square$

### 1.4 Die universelle Kanal-Obstruktion (Widerlegung des Einkanalzwangs)

**Satz 1.4 (Universelle Kanal-Obstruktion) — hergeleitet (Prosa).** Es gelte die freie Ergänzungspräsentation (FP). Für beliebige Unterräume $D'\subseteq G'$ und $D''\subseteq G''$ gelten charakteristikfrei:

1. **(Obstruktion gegen die wörtliche Nachtrag-Voraussetzung):** Gilt $C\cap F^\Omega \subseteq HP_3\oplus D'P_2\oplus D''P_1$, so ist
   

   $$
   3(\dim G' - \dim D') + 2(\dim G'' - \dim D'') \le d - d_\Omega.
   $$

2. **(Obstruktion gegen die bloße Konklusion** $W_H \subseteq HP_2\oplus D'P_1\oplus D''$ **— und erst recht gegen (K1)+(K2)):** Gilt $W_H \subseteq HP_2\oplus D'P_1\oplus D''$, so ist
   

   $$
   3(\dim G' - \dim D') + 2(\dim G'' - \dim D'') \le d + h^*.
   $$

3. **(Unbedingte untere Schranke für** $\beta_H$ **ohne jede Kanalannahme):**
   

   $$
   2\beta_H \ge 3\dim G' + 2\dim G'' - (d + h^*).
   $$

*Beweis.* Definiere $W(D',D'') := K' + (HP_3\oplus D'P_2\oplus D''P_1) = HP_3 \oplus (G'P_1 + D'P_2) \oplus (G'' + D''P_1) \subseteq C$. Nach (Q) gilt

$$
\dim\frac{C}{W(D',D'')} = 3(\dim G' - \dim D') + 2(\dim G'' - \dim D''). \tag{Codim}
$$

*Zu 1:* Es gilt $K' + (C\cap F^\Omega) \subseteq W(D',D'') \subseteq C$. Aus $\dim C = \dim K' + \rho_J + d$, $\dim(C\cap F^\Omega) = u + \rho_J + d_\Omega$ und $\dim(K'\cap(C\cap F^\Omega))=\dim U=u$ folgt $\dim(C/(K'+(C\cap F^\Omega)))=d-d_\Omega$. Vergleich mit (Codim) liefert 1.

*Zu 2:* Betrachte den Koszul-$\Omega$-Raum $Z_{\mathrm{Kos}} := \Theta(\Delta(H^3)) \subseteq Z$. Für jedes $(f,g,k)\in H^3$ gilt $\Theta(\Delta(f,g,k)) = -c_1 f - c_2 g + (a_2 c_1 - a_1 c_2) k$. Nach (I1) gelten $c_i h = a_i\sigma_2(0,h)-\sigma_2(i,h)\in W_H P_1$ ($i=1,2$), und darüber hinaus gilt $a_1\sigma_2(2,k) - a_2\sigma_2(1,k) = (a_2 c_1 - a_1 c_2) k \in W_H P_1$. Daher gilt **unbedingt**

$$
Z_{\mathrm{Kos}} \subseteq W_H P_1. \tag{Kos}
$$


Aus $W_H\subseteq HP_2\oplus D'P_1\oplus D''$ folgt $K'+Z_{\mathrm{Kos}}\subseteq W(D',D'')\subseteq C$. Wegen $Z_{\mathrm{Kos}}\subseteq Z$, $Z\cap K'=0$ und $\dim Z_{\mathrm{Kos}}=3n-s=\rho_J-h^*$ gilt $\dim(C/(K'+Z_{\mathrm{Kos}}))=d+h^*$. Vergleich mit (Codim) ergibt 2.

*Zu 3:* Wähle ein Komplement $V_W$ von $HP_2$ in $W_H$ ($\dim V_W=\beta_H$, Lemma 1.1). Da $V_W\subseteq K'$, wird $(W_H P_1 + HP_3 + K')/(HP_3+K')$ allein von $a_1 V_W + a_2 V_W$ erzeugt, hat also Dimension $\le 2\beta_H$. Andererseits folgt aus (Kos) die Inklusion $K'+Z_{\mathrm{Kos}} \subseteq W_H P_1 + HP_3 + K' \subseteq C$, also

$$
2\beta_H \ge \dim\frac{C}{HP_3+K'} - \dim\frac{C}{K'+Z_{\mathrm{Kos}}} = \bigl(3\dim G' + 2\dim G''\bigr) - (d + h^*). \quad \square
$$

### 1.5 Auswertung auf alle offenen $d \ge 1$-Profile

| Profil | $(g,d,e,h^*)$ | $\dim G'$ | $\dim G''$ | $d+h^*$ | Erzwungene Kanäle nach Satz 1.4(2) | Untere Schranke $\beta_H$ nach Satz 1.4(3) | Vergleich Nachtrag-Ziel | 
| ----- | ----- | ----- | ----- | ----- | ----- | ----- | ----- | 
| $B_{11}$**-Rest** ($k=8,L=12$) | $(0,1,0,1)$ | $3$ | $0$ | $2$ | $D'=G'$ **(alle 3)** | $\ge 4$ | reprod. $\delta\ge 4$; Einkanalzwang unmöglich | 
| $C_{11}$ ($k=9,L=14$) | $(1,1,0,0)$ | $2$ | $1$ | $1$ | $D'=G',\; D''=G''$ | $\ge 4$ | jede Kanalreduktion unmöglich | 
| $E_{11}$ ($k=7..10$) | $(0,1,0,0)$ | $4..1$ | $0$ | $1$ | $D'=G'$ | $\ge 6,4,3,1$ | jede Kanalreduktion unmöglich | 
| $F_{12}$ ($k=8,9$) | $(0,2,0,0)$ | $4,3$ | $0$ | $2$ | $D'=G'$ | $\ge 5,4$ | jede Kanalreduktion unmöglich | 
| $G_{12}$ ($k=8..11$) | $(1,1,0,0)$ | $4..1$ | $1$ | $1$ | $D'=G',\; D''=G''$ | $\ge 7,5,4,2$ | jede Kanalreduktion unmöglich | 
| $J_{12}$ ($k=10,L=15$) | $(2,1,0,0)$ | $2$ | $2$ | $1$ | $D'=G',\; D''=G''$ | $\ge 5$ | jede Kanalreduktion unmöglich | 
| $M17a$ ($k=12..15$) | $(0,1,0,0)$ | $5..2$ | $0$ | $1$ | $D'=G'$ | $\ge 7,6,4,3$ | verschärft $k=12,13$; Einkanalzwang unmöglich | 
| $M17c$ ($k=11..13$) | $(1,1,0,0)$ | $6..4$ | $1$ | $1$ | $D'=G',\; D''=G''$ | $\ge 10,8,7$ | verschärft alle $k$; $\dim D'\le 1$ unmöglich | 

## 2. Prüfstein $B_{11}$-Rest: Spuridentitäten, Einpunkt-Trägersperre und Hilbert-Burch-Struktur

**Übernommen (Quelle):** Gemeinsamer bewegter SC/FE-Rahmen über dem algebraischen Abschluss $F$ in Charakteristik 2 für den $B_{11}$-Rest ($m=11, r=54$, $(v,g,d,e,h^*,n,s)=(3,0,1,0,1,4,1)$, $u=1, k_H=8, L=12$) nach Restprofile §§0, 3, 6.1 und Astra #1418 §§1–5 (dort noch nicht unabhängig gegengelesen):

* $W = Fh$ ($h\neq 0$), $H = hP_1 \oplus Fh'$, $S = K' = JP_1$ ($\dim S = 21$), $\dim C = 34$, $U = S\cap F^\Omega = Fv$ ($v\neq 0$).

* $\mathscr D = \{(f',w')\in S^2 : w'\vert{}_Y = b_0 f'\vert{}_Y\}$ mit $\dim\mathcal L = \dim(\operatorname{pr}_1\mathscr D) = 2$, Basis $\mathcal L = Ff \oplus Fv$ für $(f,w)\in\mathscr D$ mit $f\vert{}_Y \neq 0$, also $\mathscr D = F(f,w)\oplus F(v,0)\oplus F(0,v)$ ($\dim\mathscr D = 3$).

* Kein Nichtnullvektor in $U = Fv$ besitzt einen linearen Annullator ($D(a)v = 0 \implies D = 0$ für $D\in\mathcal P_1$).

* Für $x\in H$ lauten Astras Drei-Fehler-Abbildungen $F(x) = a\times\pi(ax) + n x = f D(x) + v E(x)$ und $G(x) = b\times\pi(ax) = w D(x) + v B(x)$ mit linearen Abbildungen $D, E, B : H\to F^3$, $\operatorname{rk} D = 2$, $(a+zb)^t(F(x)+zG(x)) = 0$, $\sum_{i=0}^2 F_i(a_i h) = 0$ sowie $\operatorname{rk}(n_\omega\otimes a_\omega)_{\omega\in I} = 8$ auf $I = \{\omega\in\Omega : h_\omega \neq 0\}$.

### 2.1 Zweite Spuridentität und gemeinsame Faktorisierung über $H/K_D$

**Lemma 2.1 (Spuren, Kern und kanonische Koordinaten) — hergeleitet (Prosa).** Im $B_{11}$-Rest gelten:

1. Zusätzlich zu $\sum_{i=0}^2 F_i(a_i h) = 0$ gilt in Charakteristik 2 identisch $\sum_{i=0}^2 G_i(a_i h) = 0$.

2. Alle drei eingeschränkten Endomorphismen $D|_{hP_1}, E|_{hP_1}, B|_{hP_1}$ (in der Basis $a_0 h, a_1 h, a_2 h$) sind spurfrei:
   

   $$
   \operatorname{tr}(D|_{hP_1}) = \operatorname{tr}(E|_{hP_1}) = \operatorname{tr}(B|_{hP_1}) = 0.
   $$

3. Für $K_D := \ker D \subset H$ gilt $\dim K_D = 2$, $\dim(K_D \cap hP_1) = 1$ und
   

   $$
   K_D = \ker F = \ker(F, G) \subseteq \ker E \cap \ker B \cap \ker\psi.
   $$

   
   Insbesondere faktorisieren **alle drei** Fehleroperatoren $D, E, B$ über denselben zweidimensionalen Quotienten $H/K_D$.

4. Nach einer homogenen $GL_3(F)$-Koordinatentransformation $a' = g a$, $b' = g b$ (ohne neue affine Normierung) und einer Eichung $h' \mapsto h' + L'(a)h$ gelten $K_D = \operatorname{span}(a'_0 h, h')$ und $H = K_D \oplus F(a'_1 h) \oplus F(a'_2 h)$. Für die kanonische Quotientenbasis $x_1 = a'_1 h, x_2 = a'_2 h$ verschwinden die $0$-ten Spalten von $D, E, B$ auf $hP_1$, und ihre Diagonaleinträge erfüllen
   

   $$
   d_{11} = d_{22}, \qquad e_{11} = e_{22}, \qquad b_{11} = b_{22}.
   $$

*Beweis.*
*Zu 1:* Mit $P_{ij} := \pi(a_i a_j h) = P_{ji}$ tritt in $\sum_i G_i(a_i h)$ jeder der drei Terme $b_0 P_{12}, b_1 P_{02}, b_2 P_{01}$ genau zweimal auf und hebt sich in Char. 2 weg.
*Zu 2:* Einsetzen von $F(x) = f D(x) + v E(x)$ in $\sum_i F_i(a_i h) = 0$ liefert wegen der Unabhängigkeit von $f, v$ sofort $\operatorname{tr}(D|_{hP_1}) = \operatorname{tr}(E|_{hP_1}) = 0$; Einsetzen in $0 = \sum_i G_i(a_i h) = w \operatorname{tr}(D|_{hP_1}) + v \operatorname{tr}(B|_{hP_1})$ ergibt $\operatorname{tr}(B|_{hP_1}) = 0$.
*Zu 3:* Für $x \in K_D$ folgt aus $a^t F(x) = 0$ zunächst $v(a^t E(x)) = 0 \implies E(x) = 0 \implies F(x) = 0$; dann aus $a^t G(x) + b^t F(x) = 0$ ebenso $B(x) = 0 \implies G(x) = 0$; aus Astra (6) ($G(x) = n\psi(x)$) folgt $\psi(x) = 0$. Wäre $\dim(K_D \cap hP_1) \ge 2$, lieferten zwei unabhängige $L(a)h, M(a)h \in K_D \cap hP_1$ die nichtnullige Syzygie $j_i = l_i M(a)h + m_i L(a)h \in K_D$; nach Astra (5) gilt $\psi(a_i j_i) = c_i j_i$ auf $\Omega$, sodass Summieren $0 = \Theta(j)$ ergäbe, Widerspruch. Daher $\dim(K_D\cap hP_1) = 1$.
*Zu 4:* Unter $a' = ga, b' = gb$ gilt $F'(x) = (\det g) g^{-t} F(x)$ und $G'(x) = (\det g) g^{-t} G(x)$, sodass $M'_{ij} = (\det g)((g^t)^{-1} M g^t)_{ij}$ die Spurfreiheit erhält. Wähle $g$ so, dass $a'_0 h$ die Linie $K_D\cap hP_1$ erzeugt, und eiche $h'$ in $K_D$ hinein. $\square$

### 2.2 Einpunkt-Trägersperre und Lokalisation von $f|_Y$

Setze in kanonischen homogenen Koordinaten $\alpha_i(X) := X^t D(x_i)$, $\beta_i(X) := X^t E(x_i)$, $\gamma_i(X) := X^t B(x_i)$ ($i=1,2$) und $P_D := V(\alpha_1, \alpha_2) \in \mathbb P^2$. Die $\mathcal P$-lineare Einbettung $\iota(A h + B h' + \eta) = (A L_1 + B Q_{\mathrm{lin}}, \eta)$ bildet $\bar M_j := M_j / (\mathcal P_{j-2} R_{\mathrm{lin}})$ injektiv in $N_j := \mathcal P_{j+1} \oplus (\mathcal P_{j-2}\otimes G')$ ab, mit eindeutigem Generator $R \in \bar M_3$ für $\ker(\bar M_3 \to S) = FR$ und $\ker(\bar M_4 \to C) = \mathcal P_1 R$.

**Lemma 2.2 (Einpunkt-Trägersperre und** $Y$**-Lokalisation) — hergeleitet (Prosa).**

1. Für keinen Punkt $P\in\mathbb P^2$ existiert ein Nichtnullvektor $x\in S$, dessen gesamter $a$-Träger auf $Y\cup\Omega$ in $\{t : [a_t] = P\}$ liegt.

2. Es gelten $\operatorname{supp}(f|_Y) \subseteq Y_{P_D}$ und $\operatorname{supp}(w|_Y) \subseteq Y_{P_D}$. Da $f|_Y \neq 0$, ist $P_D$ ein tatsächlicher $Y$-Punkt (und nach FE kein $a$-Punkt von $\Omega$).

3. $f|_\Omega$ und $v|_\Omega$ sind linear unabhängig in $F^\Omega$.

*Beweis.*
*Zu 1:* Seien $D_1, D_2 \in \mathcal P_1$ unabhängig mit $D_1(P) = D_2(P) = 0$. Für einen Vertreter $\tilde x\in \bar M_3$ folgt $D_i \tilde x = \mu_i R$ ($\mu_i\in\mathcal P_1$), also $D_2\mu_1 = D_1\mu_2$ in $N_5$. Wegen $\gcd(D_1, D_2) = 1$ gilt $\mu_i = c D_i$, also $\tilde x = c R$ und $x = 0$.
*Zu 2:* Auf $Y$ reduziert sich $a^t F(x_i) = 0$ wegen $v|_Y = 0$ zu $f_y \alpha_i(a_y) = 0$, also $[a_y] = P_D$ für $f_y \neq 0$; wegen $w|_Y = b_0 f|_Y$ gilt dasselbe für $w|_Y$.
*Zu 3:* Gälte $f|_\Omega = c v|_\Omega$, wäre $f + c v \in S\setminus\{0\}$ ausschließlich auf dem einzelnen $a$-Punkt $P_D$ getragen, entgegen Teil 1. $\square$

### 2.3 Hilbert-Burch-Struktur und K35a-Aufspaltung am Schema $Z_0$

Für Vertreter $\tilde f, \tilde v \in \bar M_3$ heben sich $\alpha_i(a) f + \beta_i(a) v = 0$ in $\bar M_4$ eindeutig zu

$$
\alpha_i \tilde f + \beta_i \tilde v = \lambda_i R \qquad (\lambda_i \in \mathcal P_1,\; i=1,2). \tag{1}
$$


Definiere $N_{\mathrm{HB}} := \begin{pmatrix}\alpha_1 & \beta_1 & \lambda_1 \\ \alpha_2 & \beta_2 & \lambda_2\end{pmatrix}$ mit den $2\times 2$-Minoren $C_2 := \alpha_1\beta_2 + \alpha_2\beta_1$, $\Lambda_2 := \alpha_1\lambda_2 + \alpha_2\lambda_1$, $\Phi_2 := \beta_1\lambda_2 + \beta_2\lambda_1 \in \mathcal P_2$.

**Satz 2.3 (Hilbert-Burch-Faktorisierung und K35a-Aufspaltung) — hergeleitet (Prosa).**

1. Es ist $C_2 \neq 0$ und $\gcd(C_2, \Lambda_2) = 1$. In $N_3 = \mathcal P_4 \oplus (\mathcal P_1\otimes G')$ verschwinden sämtliche $G'$-Komponenten von $\tilde f, \tilde v, R$, und es existiert ein eindeutiges $Q_{\mathrm{rel}} \in \mathcal P_2\setminus\{0\}$ mit
   

   $$
   \tilde f = (\Phi_2 Q_{\mathrm{rel}},\, 0), \qquad \tilde v = (\Lambda_2 Q_{\mathrm{rel}},\, 0), \qquad R = (C_2 Q_{\mathrm{rel}},\, 0).
   $$

   
   Insbesondere liegen $f, v$ in $HP_2$, die Quadriken $\Phi_2, \Lambda_2, C_2$ sind linear unabhängig in $\mathcal P_2$, und global gelten $C_2(a) f = C_2(a) v = 0$.

2. Für das Ideal $I_0 := (L_1, Q_{\mathrm{lin}})$ des Schemas $Z_0 = V(L_1, Q_{\mathrm{lin}})$ gilt $Q_{\mathrm{rel}} \notin I_0$ und $C_2 \notin I_0$.

3. Über dem algebraischen Abschluss $F$ tritt exakt eine der beiden Lagen auf $L_1 = 0$ ein:

   * **(Fall Z-red):** $Z_0 = \{P_1, P_2\}$ ($P_1 \neq P_2$), $Q_{\mathrm{rel}}(P_1) = 0 \neq Q_{\mathrm{rel}}(P_2)$ und $\Phi_2(P_2) = \Lambda_2(P_2) = C_2(P_2) = 0 \neq C_2(P_1)$.

   * **(Fall Z-dop):** $Z_0 = 2P_0$ längs $L_1 = 0$; $Q_{\mathrm{rel}}\vert{}_{L_1=0}$ und $C_2\vert{}_{L_1=0}$ verschwinden bei $P_0$ zur Ordnung genau $1$, und $\Phi_2(P_0) = \Lambda_2(P_0) = C_2(P_0) = 0$.
     In beiden Fällen existiert ein ausgezeichneter Punkt $P_* \in Z_0$ mit $\operatorname{rk} N_{\mathrm{HB}}(P_*) \le 1$.

*Beweis.*
*Zu 1:* Wäre $C_2 = 0$, folgte $\beta_i = c\alpha_i$, also $F(x) = (f+cv)D(x)$ und wegen $P_D \notin a(\Omega)$ sofort $(f+cv)|_\Omega = 0$, entgegen Lemma 2.2(3). Elimination aus (1) liefert $C_2\tilde v = \Lambda_2 R$ und $C_2\tilde f = \Phi_2 R$ in $N_5$. Mit $g = \gcd(C_2, \Lambda_2)$, $C_2 = g\tilde C$ folgt $\tilde C \mid R$; $\deg\tilde C = 0$ gäbe $v = 0$, $\deg\tilde C = 1$ gäbe den linearen Annullator $\tilde C(a) v = 0$. Also $\deg\tilde C = 2$, d. h. $\gcd(C_2, \Lambda_2) = 1$ und $C_2 \mid R$ komponentenweise in $N_3$. Die $G'$-Komponenten von $R$ (Grad $1 < 2$) verschwinden daher sämtlich, und es folgen $R = (C_2 Q_{\mathrm{rel}}, 0)$, $\tilde v = (\Lambda_2 Q_{\mathrm{rel}}, 0)$, $\tilde f = (\Phi_2 Q_{\mathrm{rel}}, 0)$.
*Zu 2:* Wegen $\iota(H) = (I_0)_2$ widerspricht sowohl $Q_{\mathrm{rel}} \in (I_0)_2$ (ergäbe $C_2(a) h_* = 0$) als auch $C_2 \in (I_0)_2$ (ergäbe $Q_{\mathrm{rel}}(a) h_C = 0$) der quadratischen Monomunabhängigkeit K35a auf $H$.
*Zu 3:* Folgt unmittelbar aus $\Phi_2 Q_{\mathrm{rel}}, \Lambda_2 Q_{\mathrm{rel}}, C_2 Q_{\mathrm{rel}} \in (I_0)_4$ und Teil 2. $\square$

## 3. Irreduzibilität von $C_2$, Parametrisierung und Nichtdegeneriertheit

Auf $I = \{\omega\in\Omega : h_\omega \neq 0\}$ gilt $v_\omega \neq 0$ (Astra #1418 §3) und $[a_\omega] \neq P_D$ (Lemma 2.2(2)). Setze $\tau(\omega) := f_\omega/v_\omega$ und $\sigma(\omega) := w_\omega/v_\omega$.

**Satz 2.4 (Irreduzibilität von** $C_2$**) — hergeleitet (Prosa).** Im $B_{11}$-Rest ist $C_2(X) = \alpha_1\beta_2 + \alpha_2\beta_1$ über $F$ irreduzibel.

*Beweis.* Angenommen, $C_2$ zerfällt über $F$. Da $\alpha_1, \alpha_2$ unabhängig sind, gilt $\dim\operatorname{span}(\alpha_1, \alpha_2, \beta_1, \beta_2) \in \{2, 3\}$.

* **Fall 1 (**$\dim = 2$**):** $\beta_i = \sum_j p_{ij}\alpha_j$. Auf $I$ zwingt $(\tau(\omega)I_2 + P)(\alpha_1(a_\omega), \alpha_2(a_\omega))^t = 0$ wegen $[a_\omega] \neq P_D$ die Gleichung $\det(\tau(\omega)I_2 + P) = 0$, also höchstens zwei Werte $\tau_1, \tau_2$ für $\tau(\omega)$. Auf jedem $I_{\tau_0} = \{\omega\in I : \tau(\omega) = \tau_0\}$ hat $\tau_0 I_2 + P$ Rang $1$ (sonst $C_2 = 0$), also liegen alle $a_\omega$ in $u_0^\perp$ für eine feste Richtung $u_0 \neq 0$, und es gibt $x_* \in H\setminus K_D$ mit $F(x_*)_\omega = 0$. Mit $V_0 = \operatorname{span}(D(x_*), B(x_*))$ ($\dim V_0 \in \{1, 2\}$): Bei $\dim V_0 = 2$ ist $n_\omega \in V_0$, also $n_\omega\otimes a_\omega \in (V_0\otimes u_0^\perp)\cap\ker(\operatorname{tr})$ (Dim. $3$); bei $\dim V_0 = 1$ gilt $n_\omega \parallel D(x_*)$ außer bei einem einzigen konstanten Wert $\sigma_0$, der nach Astra §2 höchstens eine weitere Normale liefert (Dim. $\le 2+1 = 3$). Insgesamt $\operatorname{rk}(n_\omega\otimes a_\omega)_{\omega\in I} \le 3+3 = 6 < 8$, entgegen Astra (1).

* **Fall 2 (**$\dim = 3$**):** Nach Basiswechsel in $H/K_D$ gilt $\beta_1 = p_{11}\alpha_1 + p_{12}\alpha_2$, $\beta_2 = p_{21}\alpha_1 + p_{22}\alpha_2 + \eta$ ($\eta \notin \operatorname{span}(\alpha_1, \alpha_2)$). Zerfallen von $C_2$ erzwingt $p_{12} = 0$, also $E_1 = p_{11} D_1$ und $C_2 = \alpha_1 L_2$ ($\alpha_1, L_2$ unabhängig). Auf $I_2 = \{\tau \neq p_{11}\}$ gilt $a_\omega \in D_1^\perp$, also $n_\omega\otimes a_\omega \in U_2 := (F^3\otimes D_1^\perp)\cap\ker(\operatorname{tr})$ (Dim. $5$). Auf $I_1 = \{\tau = p_{11}\}$ gilt $F(x_1)_\omega = 0$ und $a_\omega \in L_2^\perp$. Setze $V_1 = \operatorname{span}(D_1, B_1)$ und $F Q_0 = D_1^\perp \cap L_2^\perp$: Bei $\dim V_1 = 2$ liegt $D_1\otimes Q_0$ im Schnitt $U_1 \cap U_2$, also $\dim(U_1+U_2) \le 3+5-1 = 7 < 8$; bei $\dim V_1 = 1$ liefert $n_\omega \parallel D_1$ den Tensor $D_1\otimes Q_0 \in U_2$, und der eine Ausnahmewert $\sigma_1$ trägt höchstens $2$ bei, also wieder Rang $\le 5+2 = 7 < 8$.

Widerspruch in allen Fällen. $\square$

**Korollar 2.5 — hergeleitet (Prosa).** Im $B_{11}$-Rest gelten:

1. Für jedes $\tau\in F$ sind $\tau D_1 + E_1$ und $\tau D_2 + E_2$ unabhängig; $A(\tau) := (\tau D_1 + E_1) \times (\tau D_2 + E_2)$ liefert einen Isomorphismus $\mathbb P^1(F) \xrightarrow{\sim} C_2$ mit $A(\infty) = P_D$.

2. Für jedes $\omega\in I$ gilt $[a_\omega] = [A(\tau(\omega))] \in C_2\setminus\{P_D\}$; $[a_\omega]$ bestimmt $\tau(\omega)$ eindeutig.

3. Die drei Abbildungen $D, E, B \in \operatorname{Hom}(H/K_D, F^3)$ sind linear unabhängig.

4. Die drei Vektoren $f, w, v \in S$ sind linear unabhängig; insbesondere gilt $|Y_{P_D}| \ge 2$.

*Beweis.* (1)–(2) folgen direkt aus Satz 2.4. Für (3): Wäre $B = c_1 D$, ergäbe $b_\omega^t G = 0$ sofort $[b_\omega] = P_D$, also $n_\omega \in P_D^\perp$ und Rang $\le 6 < 8$. Wäre $B = c_1 D + c_2 E$ ($c_2 \neq 0$), läge $[b_\omega] = [A(\tilde\tau)]$ auf $C_2$, und $b_\omega^t F + a_\omega^t G = 0$ zwänge die drei verschiedenen Punkte $[A(\tau)], [A(\tilde\tau)], [A(\infty)]$ von $C_2$ auf eine Gerade — unmöglich. Für (4): Wäre $w = c_1 f + c_2 v$, lieferte $\tilde G = G + c_1 F = v\tilde B$ ($\tilde B \neq 0$ nach (3)) sowohl bei $\operatorname{rk}\tilde B = 2$ (feste Richtung $[\tilde b_\omega]$) als auch bei $\operatorname{rk}\tilde B = 1$ ($n_\omega$ in fester Ebene) erneut Rang $\le 6 < 8$. $\square$

## 4. Quadratischer Dreieckszeuge auf $K_D$ und exakte $Y$-Faserzerlegung

**Lemma 2.6 (**$Y$**-Invarianz und globale Modulidentitäten) — hergeleitet (Prosa).** Im $B_{11}$-Rest gelten:

1. $d_\Omega = 1$, $q = 1$, $\ell_0 = 1$, $|\Omega| = 15$, $|Y| = 39$ sowie $C|_Y = K'|_Y$. Damit zerfällt $W_Y := K'|_Y$ direkt über die $Y$-Punkte als $W_Y = \bigoplus_{P\in a(Y)} W_P$ mit $|Y_P| = 2\dim W_P$ ($P\neq P_D$) und $|Y_{P_D}| = 2\dim W_{P_D} - 1 \ge 3$ ($\dim W_{P_D} \ge 2$).

2. $J \cap F^\Omega = 0$.

3. Global auf $Y \cup \Omega$ gelten:
   

   $$
   L_1(a)\, f = \Phi_2(a) Q_{\mathrm{rel}}(a)\, h, \qquad L_1(a)\, v = \Lambda_2(a) Q_{\mathrm{rel}}(a)\, h, \qquad C_2(a) Q_{\mathrm{rel}}(a)\, h = 0. \tag{Mod-G}
   $$

   
   Dabei ist $Q_{\mathrm{rel}}(a) h|_Y \neq 0$, und jeder Punkt $[a_y]$ ($y\in Y$) mit $Q_{\mathrm{rel}}(a_y) h_y \neq 0$ liegt im höchstens 4-punktigen Schnitt $V(C_2, \Lambda_2)$.

*Beweis.* (1) folgt aus $2 = \dim\mathcal L \le d_\Omega + q \le 2$, $\dim(C|_Y) = 34 - 14 = 20 = \dim(K'|_Y)$ und $M_{Y,0} = F(f|_Y) \subseteq W_{P_D}$. (2) folgt aus K35a (ein Nichtnullvektor in $J\cap F^\Omega$ hätte $\dim(xP_1) \le \dim U = 1$). (3) folgt aus Multiplikation von $x = A(a)h + B(a)h'$ mit $L_1(a)$ und Einsetzen von $L_1(a) h' = Q_{\mathrm{lin}}(a) h$. $\square$

**Lemma 2.7 (Fehlender linearer Kern auf** $K_D$**) — hergeleitet (Prosa).**

1. Für jedes $x \in K_D$ und $i \in \{0, 1, 2\}$ gelten $\pi(a_i x)|_\Omega = b_i x|_\Omega$ und $\pi(a_i x)|_Y = a_i \pi(x)|_Y$.

2. Es gilt $K_1(K_D) := \ker(K_D \otimes \mathcal P_1 \to K_D P_1) = 0$.

3. Insbesondere gilt $X_0 \nmid Q_{\mathrm{lin}}$ und damit $\gcd(X_0 L_1, Q_{\mathrm{lin}}) = 1$.

*Beweis.* (1) folgt aus Astra (5) und $GL_3(F)$-Äquivarianz; (2) folgt aus $0 = \pi(a^t j)|_\Omega = \Theta(j)$ für $j \in K_1(K_D)$; (3) folgt aus (2), da $Q_{\mathrm{lin}} = X_0 M_1$ eine nichtnullige Relation in $K_1(K_D)$ lieferte. $\square$

Für jedes $q = (A, B) \in K_2(K_D) := \ker(K_D\otimes\mathcal P_2 \to K_D P_2)$ sei $T_q$ die zugehörige obere Dreiecksmatrix über $K_D$ ($a^t T_q a = 0$), $j(q) := T_q a \in J^3_0$ und $G_{\mathrm{tri}}(q) := (T_q + T_q^t) a \in J^3_0$.

**Lemma 2.8 (Dreieckszeuge, Gradient und Injektivität auf** $K_2(K_D)$**) — hergeleitet (Prosa).** Für jedes $q = (A, B) \in K_2(K_D)$ gelten in Charakteristik 2:

1. $G_{\mathrm{tri}}(q)_i = (\partial_i A)(a)(a_0 h) + (\partial_i B)(a) h'$ ($i = 0, 1, 2$).

2. $u_B(j(q))|_\Omega = \Theta(G_{\mathrm{tri}}(q))$, $u_B(j(q))|_Y = A(a)\pi(a_0 h)|_Y + B(a)\pi(h')|_Y$ und $w_B(j(q))|_\Omega = b^t T_q b|_\Omega$.

3. Mit $u_B(j(q)) = c_1(q) f + c_2(q) v \in \mathcal L$ sind äquivalent: $G_{\mathrm{tri}}(q) = 0 \iff u_B(j(q)) = 0 \iff c_1(q) = 0 \iff T_q \text{ diagonal} \iff \nabla A = \nabla B = 0$.

4. Ist $q \neq 0$ und $G_{\mathrm{tri}}(q) = 0$, so gilt $w_B(j(q)) = \mu v$ mit $\mu \neq 0$.

5. Die Brent-Paarabbildung $q \mapsto (u_B(j(q)), w_B(j(q)))$ ist auf $K_2(K_D)$ injektiv; $\dim K_2(K_D) \in \{1, 2\}$ und $\dim\ker(G_{\mathrm{tri}}|_{K_2(K_D)}) \le 1$.

*Beweis.* (1)–(3) folgen aus Lemma 2.7(1)–(2), Lemma 2.2(3) und $Z\cap S = 0$. In (4) lieferte $\mu = 0$ ein Diagonaltripel $x \in K_D^3$ mit $a^{[2]}\cdot x = b^{[2]}\cdot x = 0$ auf $\Omega$; wegen $\dim K_D = 2$ gibt es eine Abhängigkeit $\sum \rho_i^2 x_{ii} = 0$, die auf einer Nichtnullkomponente $x_{jj}$ zu $\Theta(a\times(\rho x_{jj})) = 0$ und damit zu einem linearen Annullator entgegen K35a führt. (5) folgt aus (3)–(4) und $\ker(\mathcal P_2\otimes K_D \to \mathcal P_4) = F q_{\mathrm{rel}}$ mit $q_{\mathrm{rel}} := (Q_{\mathrm{lin}}, X_0 L_1)$. $\square$

**Satz 2.9 (Dreieckszeugen-Dichotomie im** $B_{11}$**-Rest) — hergeleitet (Prosa).** Für $q_{\mathrm{rel}} = (Q_{\mathrm{lin}}, X_0 L_1) \in K_2(K_D)$ tritt exakt eine der beiden Lagen ein:

* **Fall (D-diag):** $G_{\mathrm{tri}}(q_{\mathrm{rel}}) = 0$**.** Äquivalent zu $L_1 \parallel X_0$ und $Q_{\mathrm{lin}} = M_1^2$ ($M_1 \nparallel X_0$; Normierung $L_1 = X_0, Q_{\mathrm{lin}} = M_1^2$). Dann liegt Fall **Z-dop** mit $P_* = [m]$, $m := e_0\times M_1$, vor, und es gilt global ($\mu \in F^\times$):
  

  $$
  \mu\, a_0 v = (m \cdot n)^2 h, \qquad \mu\, \Lambda_2(a_\omega) Q_{\mathrm{rel}}(a_\omega) = (m \cdot n_\omega)^2 \quad (\forall \omega\in I). \tag{D-diag}
  $$

* **Fall (D-grad):** $G_{\mathrm{tri}}(q_{\mathrm{rel}}) \neq 0$**.** Äquivalent dazu, dass $X_0 L_1 Q_{\mathrm{lin}}$ kein Quadrat ist. Dann gilt $u_B(j(q_{\mathrm{rel}})) = c_1 f + c_2 v$ ($c_1 \neq 0$) und
  

  $$
  (c_1 f + c_2 v)|_\Omega = \Theta\bigl(G_{\mathrm{tri}}(q_{\mathrm{rel}})\bigr), \qquad \bigl(c_1 \Phi_2(a_\omega) + c_2 \Lambda_2(a_\omega)\bigr) Q_{\mathrm{rel}}(a_\omega) = b_\omega \cdot \nabla(X_0 L_1 Q_{\mathrm{lin}})(a_\omega) \quad (\forall \omega\in I). \tag{D-grad}
  $$

  
  Gilt überdies $\dim K_2(K_D) = 2$, so existiert $q_0 = (\ell_r^2, \ell_s^2) \in \ker(G_{\mathrm{tri}}|_{K_2(K_D)})$ mit unabhängigen $\ell_r, \ell_s$, $m := \ell_r\times\ell_s \neq 0$, $\mu \in F^\times$ und global $\mu \ell_s(a)^2 v = (m\cdot n)^2 (a_0 h)$. $\square$

## 5. $\partial_z$-Differentialanalyse im bewegten Rahmen, Drei-Wurzel-Satz und Gegenmodell

Für sämtliche Ableitungen arbeiten wir im ursprünglichen bewegten SC/FE-Rahmen über $F_0 := \overline{K}(z)$ (Char. 2, $\partial_z^2 = 0$, $K_2 := \ker\partial_z = \overline{K}(z^2)$). Es gelten $u = A_0 + z B_0$, $\partial_z u = u b_0$, $\partial_z a_i = c_i$, $\partial_z b_i = b_0 b_i$, $\partial_z c_i = 0$ und $\partial_z n = 0$.

### 5.1 Konstante Basis von $U, \mathscr D$ und $\nabla_z$-Invarianz von $K_D$

**Lemma 2.10 (Konstante Basis von** $U$ **und** $\mathscr D$**) — hergeleitet (Prosa).** Mit $D_z(x) := \partial_z x + b_0 x = u^{-1}\partial_z(u x)$ gilt $D_z^2 = 0$ und $D_z(K') \subseteq K'$. Es existieren konstante $v_0 \in \overline{K}^\Omega\cap\ker\Gamma_0$ ($v_0 \neq 0$) und $(f_0, w_0) \in (\ker\Gamma_0)^2$ mit $A_0 w_0|_Y = B_0 f_0|_Y$, sodass $v := v_0/u$, $w := w_0/u$, $f := (f_0 + z w_0)/u$ eine Basis von $U, \mathcal L, \mathscr D$ liefern mit $D_z(v) = D_z(w) = 0$, $D_z(f) = w$ sowie auf $I$:

$$
\tau(\omega) = \tau_0(\omega) + z\,\sigma(\omega) \qquad \text{mit } \tau_0(\omega), \sigma(\omega) \in \overline{K}. \quad \square
$$

**Lemma 2.11 (Invarianz von** $K_D$ **unter** $\nabla_z$**) — hergeleitet (Prosa).** Auf $J$ erfüllt $\nabla_z(x) := \partial_z x + \pi(x)$ die Identitäten $\nabla_z(q_z(\xi)) = q_z(\partial_z\xi) \in J$, $\nabla_z^2 = 0$, $\nabla_z(a_i x) = a_i\nabla_z(x) + u_i(x)$ ($x\in H$) und $\nabla_z(K_D) \subseteq K_D$. Folglich besitzt $K_D$ eine $F_0$-Basis $y_1, y_2 \in K_D$ mit $\nabla_z(y_1) = \nabla_z(y_2) = 0$ (über $K_2^m$ via RREF von $q_z^{-1}(K_D)$). $\square$

### 5.2 Die Identität $B = \partial_z E$, Konstanz von $Q_{\mathrm{rel}}$ und Drei-Wurzel-Satz

**Satz 2.12 (Identität** $B = \partial_z E$ **und** $K_2$**-System auf** $I$**) — hergeleitet (Prosa).**

1. Der $Y$-Punkt $P_D$ liegt in $\mathbb P^2(\overline{K})$. Für eine konstante Basis $d_1, d_2 \in \overline{K}^3$ von $P_D^\perp$ und Urbilder $x_1, x_2 \in H$ mit $D(x_i) = d_i$ gilt für $e_i := E(x_i)$ exakt:
   

   $$
   B(x_i) = \partial_z e_i \qquad (i = 1, 2). \tag{B=dE}
   $$

2. Mit $e_i = e_i^{(0)} + z e_i^{(1)}$ ($e_i^{(0)}, e_i^{(1)} \in K_2^3$) ist $C_2^{(1)}(X) = \partial_z C_2(z; X) \neq 0$, und für alle $\omega \in I$ gilt mit $p_i(\omega) = \tau_0(\omega) d_i + e_i^{(0)}$, $q_i(\omega) = \sigma(\omega) d_i + e_i^{(1)}$:
   

   $$
   B_\omega^t q_i(\omega) = 0, \qquad A_\omega^t p_i(\omega) = 0, \qquad B_\omega^t p_i(\omega) + A_\omega^t q_i(\omega) = 0 \qquad (i=1,2), \tag{K2-Sys}
   $$

   
   insbesondere $C_2^{(1)}(B_\omega) = 0$.

*Beweis.* Anwenden von $D_z$ auf $a^t F(x_i) = 0$ ergibt $0 = a^t(D_z(F(x_i)) + G(x_i)) = a^t(\partial_z e_i + B(x_i)) v$, woraus mangels linearem Annullator von $v$ sofort (B=dE) folgt. $C_2^{(1)} \neq 0$ folgt aus Korollar 2.5(3); (K2-Sys) ist der Koeffizientenvergleich in $\{1, z\}$ von Astra (4). $\square$

**Satz 2.13 (Konstanz und Quadratfreiheit von** $Q_{\mathrm{rel}}$**) — hergeleitet (Prosa).** Für $z_C := C_2(z; a) h \in HP_1 \setminus\{0\}$ gilt $z_C|_\Omega = 0$, und für $Y_C := \{P\in a(Y) : (z_C)|_{Y_P} \neq 0\} \subseteq \mathbb P^2(\overline{K})$ gilt $\ker(\operatorname{ev}_{Y_C} : \mathcal P_2 \to F_0^{Y_C}) = F_0 Q_{\mathrm{rel}}$. Folglich gilt $|Y_C| \ge 5$, $Q_{\mathrm{rel}}$ ist nach Skalierung konstant in $z$ ($Q_{\mathrm{rel}} \in \overline{K}[X]_2$) und quadratfrei, und $C_2 Q_{\mathrm{rel}}$ ist geometrisch quadratfrei. $\square$

**Satz 2.14 (Konstanz von** $C_2(z; X)$ **und** $B$**) — hergeleitet (Prosa).** Im $B_{11}$-Rest liegen $e_1^{(0)}, e_2^{(0)}, e_1^{(1)}, e_2^{(1)}$ sämtlich in $\overline{K}^3$. Insbesondere ist $B(x_i) \in \overline{K}^3$ konstant, $e_i(z) = e_i^{(0)} + z e_i^{(1)}$ linear in $z$, und $C_2^{(0)}, C_2^{(1)} \in \overline{K}[X]_2$ sind konstante, teilerfremde Quadriken über $\overline{K}$.

*Beweis.* Jede homogene Lösung $(u_0, u_1) \in \overline{K}^6$ des $\overline{K}$-linearen Systems (K2-Sys) liefert $u(z) = u_0 + z u_1$ mit $a_\omega^t u(z) = 0$ für alle $\omega \in I$. Wäre $(u_0, u_1) \neq 0$, läge $(n_\omega\otimes a_\omega)_{\omega\in I}$ in $(F_0^3\otimes u(z)^\perp)\cap\ker(\operatorname{tr})$ der Dimension $5 < 8$, entgegen Astra (1). Daher ist die Lösung in $K_2^6$ eindeutig und liegt bereits in $\overline{K}^6$. $\square$

**Satz 2.15 (Drei-Wurzel-Zerlegung von** $I$**) — hergeleitet (Prosa).** Sei $\Delta_{\mathrm{hom}}(z_0, z_1) \in \overline{K}[z_0, z_1]_3\setminus\{0\}$ die kubische Halbdiskriminante des konstanten Büschels $z_0 C_2^{(0)} + z_1 C_2^{(1)}$.

1. Für jedes $\omega \in I$ existiert eine eindeutige Nullstelle $\zeta(\omega) = [\rho_0(\omega):\rho_1(\omega)] \in \mathbb P^1(\overline{K})$ von $\Delta_{\mathrm{hom}} = 0$ mit $A(\tau_0(\omega) + z\sigma(\omega)) = (\rho_0(\omega) + z\rho_1(\omega))(A_\omega + z B_\omega)$.

2. Über jedem der höchstens **drei** Zweige (einer pro regulärer Wurzel, bis zu zwei bei einer Doppelwurzel) liegen die Normalen $n_\omega^{(0)} = A_\omega\times B_\omega$ in einer festen 2D-Ebene $\operatorname{span}(v_\zeta, u_\zeta)$, und der Zweig trägt höchstens $4$ zum Rang von $(n_\omega\otimes a_\omega)_{\omega\in I}$ bei.

3. Folglich müssen **mindestens zwei** verschiedene Zweige durch $I$ besetzt sein. $\square$

### 5.3 Explizites Gegenmodell und globale $\partial_z$-Kopplung auf $K_2(K_D)$

**Satz 2.16 (Gegenmodell mit Rang** $8$ **aus zwei Zweigen) — hergeleitet (Prosa, explizit nachgerechnet).** Über $\overline{\mathbb F_2}(z)$ erfüllen $d_1 = (1,0,0)^t$, $d_2 = (0,1,0)^t$, $e_1(z) = (0, z, 1)^t$, $e_2(z) = (1, 0, z)^t$ ($\Delta(z) = 1 + z^3$, Wurzeln $\zeta \in \{1, \omega, \omega^2\}$) zusammen mit $\tau_0 = \zeta^2 + \zeta\sigma$, $A(\zeta,\sigma) = (\sigma+\zeta, \zeta^2, 1+\zeta\sigma^2)^t$ und $B(\zeta,\sigma) = (1, \sigma, \sigma^2)^t$ ($\sigma^2+\zeta\sigma+\zeta^2 \neq 0$) sämtliche Gleichungen von (K2-Sys), Astra (4), die Spurfreiheit (mit $M_D = \begin{pmatrix}1 & 0 & 0 \\ 0 & 1 & 0\end{pmatrix}$) und erreichen bereits auf zwei Zweigen ($\zeta \in \{1, \omega\}$, je vier $\sigma$) den vollen Rang $\operatorname{rk}(n\otimes a) = 8$. *(Kein Brent-Verfahren; beweist, dass* $(D, E, B, C_2, \partial_z)$ *+ Rang* $8$ *allein keinen Widerspruch erzeugen.)* $\square$

**Satz 2.17 (**$\partial_z$**-Kopplung auf dem Dreieckszeugen) — hergeleitet (Prosa).** In der $\nabla_z$-konstanten Basis $(y_1, y_2)$ von $K_D$ (Lemma 2.11) gilt für jedes $q = (A, B) \in K_2(K_D)$ global auf $Y\cup\Omega$:

$$
(\partial_z A)(a)\, y_1 + (\partial_z B)(a)\, y_2 = u_B(j(q)) = c_1(q)\, f + c_2(q)\, v. \tag{$\star\star$}
$$


Insbesondere liegt im Fall **(D-grad)** der Nichtnullvektor $c_1(q) f + c_2(q) v$ in $K_D P_2$, d. h. $(c_1\Phi_2 + c_2\Lambda_2) Q_{\mathrm{rel}} \in (\ell_0 L_1, Q_{\mathrm{lin}})_4$; im Fall **(D-diag)** sind nach Skalierung $A, B \in K_2[X]_2$ und $\mu \in K_2^\times$. $\square$

## 6. Charakteristikfreie Verallgemeinerung auf alle positiven Defekte ($d \ge 1$)

### 6.1 Allgemeine Differential- und Fehlerwerkzeuge

**Satz 3.1 (Konstanzdarstellung von** $U$ **und** $\mathscr D$ **— charakteristikfrei) — hergeleitet (Prosa).** In jedem skalierten bewegten $\langle 3,2,m\rangle$-Rahmen über $F_0 = \overline{K}(z)$ liefern $U_0 := \ker\Gamma_0 \cap \overline{K}^\Omega$ und $\mathscr D_0 := \{(\tilde f_0, \tilde w_0) \in (\ker\Gamma_0)^2 : A_0 \tilde w_0|_Y = B_0 \tilde f_0|_Y\}$ die $F_0$-Isomorphismen $U_0\otimes_{\overline{K}} F_0 \xrightarrow{\sim} U$ ($v_0 \mapsto v_0/u$) und $\mathscr D_0\otimes_{\overline{K}} F_0 \xrightarrow{\sim} \mathscr D$ ($(\tilde f_0, \tilde w_0) \mapsto ((\tilde f_0 + z\tilde w_0)/u, \tilde w_0/u)$), mit $D_z(v_r) = 0$, $D_z(w_s) = 0$ und $D_z(f_s) = w_s$. $\square$

**Satz 3.2 (Charakteristikfreies Drei-Fehler-System,** $\nabla_z$**-Invarianz und** $\partial_z$**-Dreieckszeuge) — hergeleitet (Prosa).** Für $x \in H$ setze $F(x) := a\times\pi(a x) + n x$, $G(x) := b\times\pi(a x)$ und $K_{\mathrm{ef}} := \ker(F|_H) \cap \ker(\psi|_H)$. In jeder Charakteristik gelten:

1. $(F_k(x), G_k(x)) = (u_B(j^{(k)}(x)), w_B(j^{(k)}(x))) \in \mathscr D$, $(a+tb)^t(F(x)+tG(x)) = 0$, $a^t(D_z(F(x)) - G(x)) = 0$, $\sum_k F_k(a_k h) = \sum_k G_k(a_k h) = 0$ ($h\in W$) sowie $G(x) = -n\psi(x) \in U^3$ für $x \in \ker F$.

2. $K_1(K_{\mathrm{ef}}) = 0$ und $\nabla_z(K_{\mathrm{ef}}) \subseteq K_{\mathrm{ef}}$; somit besitzt $K_{\mathrm{ef}}$ eine $\nabla_z$-konstante Basis $y_1,\dots,y_\kappa$.

3. Für jedes $q = (A_\alpha) \in K_2(K_{\mathrm{ef}})$ gilt global $\sum_\alpha (\partial_z A_\alpha)(a) y_\alpha = u_B(j(q)) \in K_{\mathrm{ef}} P_2 \cap \mathcal L$ mit $\operatorname{im}(u_B\circ j)\cap U = 0$ (bei $2\neq 0$ ist $u_B\circ j$ injektiv). $\square$

### 6.2 Freie Modul-Syzygienschranke und neue Ausschlüsse ($E_{11}, C_{11}, J_{12}$)

**Satz 3.3 (Freie Modul-Syzygienschranke — charakteristikfrei) — hergeleitet (Prosa).**

1. In jedem Profil mit freier Ergänzungspräsentation (FP) gilt $\ker((K')^3 \xrightarrow{a^t} C) \subseteq S^3$, insbesondere $F(H) \subseteq (S\cap\mathcal L)^3$ und $G(\ker F) \subseteq U_S^3$.

2. **(**$E_{11}$**, alle Körper, beliebiges** $\Delta_A$**):** Unter Übernahme des gegengelesenen Annullatorverbots für $k_H \in \{10, 11\}$ (Anhang I.1 §5.1, I.2) sind vollständig **ausgeschlossen**:

   * $k_H \in \{10, 11\}$ mit $\dim\mathcal L \le 1$ (alle $\Delta_A \le 1$ sowie alle $\Delta_A = 2$ mit $u=1, \ell_0=0$);

   * $k_H = 11$ mit $B \in \{3, 4\}$ (alle $u$) sowie $B = 2$ oder $(B,R)=(1,1)$ für alle $u \le 1$ (alle $\Delta_A \le 3$);

   * bei $k_H = 10, \dim\mathcal L = 2$ gelten entweder dieselben Ausschlüsse oder $\mathcal L \subseteq HP_2$ mit $C_2(a)\mathcal L = 0$ ($C_2 \in \mathcal P_2\setminus\{0\}$).

3. **(**$C_{11}$**, alle Körper, insb. Char. 2):** Der gesamte Zweig $\dim(S\cap\mathcal L) \le 2$ ist **ausgeschlossen**; zwingend gelten $d_\Omega = 1$, $q = 1$, $U \subseteq S$ ($u = u_S \in \{0, 1, 2\}$) und $\dim(S\cap\mathcal L) = 3$.

4. **(**$J_{12}$**, alle Körper):** Der gesamte Zweig $\dim(S\cap\mathcal L) \le 2$ ist **ausgeschlossen**; zwingend gilt $\dim(S\cap\mathcal L) \ge 3$. $\square$

### 6.3 Gesamt-Übertragungsmatrix und offene Reststellen

| Profilklasse | Gilt (FP)? | Kanal-Obstruktion (Satz 1.4) | Wirkung der neuen Werkzeuge | Verbleibende Engstelle | 
| ----- | ----- | ----- | ----- | ----- | 
| $B_{11}$**-Rest** ($u=1,k=8,L=12$, Char. 2) | Ja (unter Astra §5) | Einkanalzwang unmöglich ($D'=G'$) | $C_2$ irreduzibel, konstant-linear in $z$ ($B=\partial_z E$); $Q_{\mathrm{rel}}$ konstant & quadratfrei; Drei-Wurzel-Satz; $\partial_z$-Kopplung auf $K_2(K_D)$; Gegenmodell zeigt Rang 8 allein reicht nicht | Kopplung der 4 fehlenden $\Theta$-Dimensionen ($12-8$) mit dem Drei-Wurzel-Katalog & $V(C_2^{(0)}, C_2^{(1)})$ | 
| $E_{11}$ ($g=0,d=1$, alle Körper) | Ja | $D'=G'$ erzwungen | **Neu:** $k_H\in\{10,11\}, \dim\mathcal L\le 1$ komplett aus; $k_H=11$: $B\in\{3,4\}$ aus, für $u\le 1$ auch $B=2, (1,1)$ aus; $k_H=10$: Reduktion auf $\mathcal L\subseteq HP_2$ mit $C_2(a)\mathcal L=0$ | $k_H\le 9$; $k_H=10, \mathcal L\subseteq HP_2$; $k_H=11$ Rest $(B,R)\in\{(0,1),(1,0)\}$ bzw. $u=2$ | 
| $C_{11}$ ($g=1,d=1$, Char. 2) | Ja | $D'=G', D''=G''$ | **Neu:** ganzer Zweig $\dim(S\cap\mathcal L)\le 2$ (inkl. $d_\Omega=0, q=0, U\not\subseteq S$) komplett aus | $\dim(S\cap\mathcal L) = 3$ | 
| $J_{12}$ ($g=2,d=1$, alle Körper) | Ja | $D'=G', D''=G''$ | **Neu:** ganzer Zweig $\dim(S\cap\mathcal L)\le 2$ komplett aus; 3 Spuridentitäten auf $W = hP_1$ | $\dim(S\cap\mathcal L) \ge 3$ | 
| $M17a$ ($g=0,d=1$, alle Körper) | Ja | $D'=G'$ erzwungen; verschärft $\beta_H$ | $\dim\mathcal L \le 2$; Satz 3.1–3.2 greifen direkt; bei $\ell_0=u=1$ gilt $B=\partial_z E$ | Lineare $H$-Relationsmatrix für $n=7, s=2$ | 
| $M17c, G_{12}, F_{12}$ ($e=h^*=0$) | Ja | keine Kanalreduktion möglich | Satz 3.1–3.2 + $F(H)\subseteq(S\cap\mathcal L)^3$; bei $M17c$ verschärft Satz 1.4(3) $\beta_H$ auf $10,8,7$ | $\dim(S\cap\mathcal L) \ge 3$ (bzw. $\le 4$ bei $F_{12}$) | 
| $C_{12}, D_{12}, E_{12}, H_{12}$ ($e+h^*\ge 1$) | i. A. nein | nicht direkt anwendbar | Satz 3.1–3.2 gelten dennoch allgemein | Mögliche gemischte Relationen mit $G'$ | 
