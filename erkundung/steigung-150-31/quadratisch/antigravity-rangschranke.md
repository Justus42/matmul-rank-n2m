Außerhalb der Stufen, ungeprüft, kein Status.

# Erkundung: Rangschranke (9) und Steigung 39/8 bei 2 ≠ 0

Modell: **Gemini 4 Neon** (Antigravity). Grundlage sind ausschließlich die im Auftrag genannten Dateien: `CLAUDE.md`, `erkundung/begleitchat-einstieg.md`, `erkundung/astra-lage-3/antwort.md` (im Folgenden „Astra 3“), `erkundung/astra-rangschranke/openrouter/antwort.md` („Astra-Rangschranke“), `erkundung/astra-rangschranke/pruefung.md`, `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` („ChatGPT 8“) und `erkundung/steigung-150-31/quadratisch/chatgpt-2-606-125.md` („ChatGPT 2“).

---

## Überblick und Hauptergebnisse

**offen – Status von (9).** Die allgemeine Rangschranke (9),
\[
 4\,\operatorname{rk}(f\mapsto B_0\Delta f\bmod\mathcal Q) \le 4d_Y+d+3g
 \qquad\Longleftrightarrow\qquad
 4(t_\lambda - d_Y) \le d + 3g,
\]
wird hier weder allgemein hergeleitet noch durch ein echtes Bilinearverfahren widerlegt. Die allgemeine Steigung ohne Zusatzannahme über die genutzten linearen Budgets bleibt $606/125 = 4{,}848$.

**hergeleitet (Prosa) – Neue Teilergebnisse dieser Erkundung.**

1. **Prüfung von Astra 3 (insbesondere (6), (7), (8)):** In den Herleitungen von (2), (3), (4a), (4c), (6), (7), (8), der $L$-Ungleichung und den beiden hinreichenden Bedingungen $2d_\Omega+g\le d$ sowie $8d_\Omega+g\le 5d$ findet sich kein algebraischer Fehler. Für (6) ist eine Vorzeichenkonvention für $u_\lambda$ festzuhalten, die den Rang $t_\lambda$ nicht verändert. Für die Elimination zu (7) und (8) sowie die $d_\Omega=0$-Schranke $93/19$ liefert Skript 1 eine exakte rationale Kontrolle über $\mathbb Q$.
2. **Neues unbedingtes Stratum-Ergebnis für $d_\Omega=1$ ohne Geradenhypothese:** Im gesamten Stratum $d_\Omega=1$ (beliebige $g,d_Y,v,e,h_*$, ohne Zusatzannahme an $L$) erzwingen D1a und (G1) unbedingt $t_\lambda\le v+h_*$. Kombiniert mit (4c), (7a) und DIM1 folgt exakt
   \[
    3m + 17d_Y + 17e + 4h_* + 2\nu \le 9x + 6,
    \qquad
    r \ge \frac{73m - 2}{15}
   \]
   (asymptotische Steigung **$73/15 \approx 4{,}8667$**, schärfer als $267/55 \approx 4{,}8545$ aus Astra-Rangschranke und scharf im zugehörigen LP). Zudem gilt (9) bei $d_\Omega=1$ automatisch, sobald $4(v+h_*)\le 5d_Y+1+3g$.
3. **Neues unbedingtes Ergebnis für $d_\Omega=o(m)$ ohne Geraden- oder $\delta_B=1$-Annahme:** Allein aus (7a), (4c) und DIM1 folgt charakteristikfrei im $2\ne0$-Budget
   \[
    3m + 2v + 19d_Y + 19e + 6h_* + 2\nu \le 10x + 5d_\Omega,
   \]
   also für jede Folge mit $d_\Omega=o(m)$ die asymptotische Steigung **$243/50 = 4{,}86$**.
4. **Schwächere hinreichende Bedingung (9') für $39/8$:** Für $r/m\ge 39/8$ genügt aus (7a) bereits
   \[
    12(t_\lambda - d_Y) \le 3d + 10g + 15e + 4h_* + 2\nu, \tag{9'}
   \]
   echt schwächer als (9), sobald $g+e+h_*+\nu>0$.
5. **Struktur von (6): Konstant-Syzygien, $M_\Omega^\infty$-Trennung und Rahmenabhängigkeit:**
   - Jede in $z$ konstante Syzygie $\xi_i\in F_0^m$ hat konstantes $v=D\Theta(j)\in F_0^r$ und liegt im Kern von $B_0\cdot\bmod\mathcal Q$ (charakteristikfrei); gerichtet folgt $t_\lambda\le \dim_F\tilde Z_\lambda - \dim_{F_0}(\tilde Z_\lambda\cap F_0^r)\le \kappa_p$.
   - Mit $M_\Omega^\infty = \bigoplus_B M_B^\infty$ gilt $t_\lambda\le t_{\rm all}\le \dim(M_\Omega^\infty/M_\Omega) = \tau - \dim(F^\Omega/M_\Omega^\infty)$ und $\dim(F^\Omega/M_\Omega^\infty)\le g$.
   - Im Grad-1-Fall von FP5 gilt im generischen Rahmen $B_0 v\equiv u_2(\gamma v)\pmod{\mathcal Q_B}$, während im Spezialrahmen ($u_2=0$) $B_0 v\equiv 0$ gilt; das präzisiert die Rahmenabhängigkeit in ChatGPT 8, §B.4.1.
6. **Erstes echtes Bilinearverfahren mit $t_\lambda > 0$:** Skript 2 konstruiert ein gültiges, generisch gerahmtes Bilinearverfahren für $\langle 3,2,15\rangle$ der Länge $r=151$ über $\mathbb F_5$ (geprüft mit Rahmen in $\mathbb F_{5^4}=\mathbb F_5[X]/(X^4+X^2+2)$ sowie über $\mathbb F_{101}$ und $\mathbb F_{1000000007}$) mit **$t_\lambda = t_{\rm all} = \kappa_p = \tau = 1$** und $d_\Omega=23, d_Y=9, g=64$. Dieses Verfahren liegt im durch $8d_\Omega+g\le 5d$ *nicht* abgedeckten Bereich ($248>160$), erfüllt (9) aber deutlich ($-32\le 224$) und zeigt, dass ChatGPTs konstantes Büschel $\kappa_p$ (FP2) bei $t_\lambda>0$ scharf sein kann. Zugleich erklärt die Konstruktion, warum reine HK-Summen und entkoppelte Nulltensorblöcke bisher stets $t_\lambda=0$ lieferten.
7. **Exakte Profilabdeckung und kleinste offene Teilaussage:** Exakte Abzählung für $r=5m-1$ ($m=9,\dots,12$) und für die Sub-$39/8$-Lücke ($m\le 35$) sowie exakte Polytopgrenzen im Kegel $x\le 3/8$. Das eindeutig kleinste offene Sub-$39/8$-Profil ist **$(m,r)=(15,73)$** mit $(v,g,d,d_\Omega,d_Y,e,h_*,n,s)=(3,0,1,1,0,0,0,7,4)$ und erzwungenem $t_\lambda=1$. Am kleinsten atomaren Fall $(d,d_\Omega,d_Y,g)=(1,1,0,0)$ wird die Minimalblock-Geometrie ($b_B=3$, $\delta_B=1$, $U_B=0$, $M_B=\langle z_0,a_1z_0\rangle$) auf ein endliches Entscheidungsproblem reduziert.

---

## 1. Unabhängige Prüfung der verwendeten Schritte aus Astra 3

**übernommen (Quelle) – Rahmen und Roh-Brent-Gleichungen.** Ausgangspunkt ist eine gültige Bilinearzerlegung der Länge $r$ für $\langle 3,2,m\rangle$ über einem Grundkörper $F_0$ mit $\operatorname{char}F_0\ne 2$ (ohne Nullsummanden $\alpha_t=0$), mit Faktoren $\alpha_t\in F_0^{3\times 2}$ (Spalten $A_t,B_t\in F_0^3$, also Vektoren $A_i,B_i\in F_0^r$), $\beta_t\in F_0^{2\times m}$ (Zeilen $p_\beta^{\mathsf t}, q^{\mathsf t}$, also Abbildungen $p_\beta,q:F_0^m\to F_0^r$) und Ausgabematrizen $\gamma_t\in F_0^{3\times m}$ mit Ausgabeabbildung $W_{\rm out}:F_0^r\to F_0^{3\times m}$ und Kern $C=K'_{\rm roh}=\ker W_{\rm out}$ der Dimension $k=r-3m$ (Astra 3, „Rahmen und Wahl des Ansatzes“ sowie „Eine einzelne Matrix für $t_\lambda$“; ChatGPT 8, §B.1).

**hergeleitet (Prosa) – Prüfung der Roh-Brent-Identitäten und der Faserreinheit (FE).** Die Matrixmultiplikation $\langle 3,2,m\rangle$ entspricht in den vier Blöcken für alle $i\in\{0,1,2\}$ und $\xi\in F_0^m$ den vier Roh-Brent-Gleichungen
\[
 W_{\rm out}(A_i p_\beta\xi)=e_i\otimes\xi,\quad
 W_{\rm out}(A_i q\xi)=0,\quad
 W_{\rm out}(B_i p_\beta\xi)=0,\quad
 W_{\rm out}(B_i q\xi)=e_i\otimes\xi.
\]
Mit der generischen Scherung $A_i(z)=A_i+zB_i$ und $q_z=q-zp_\beta$ über $F=F_0(z)$ (nach generischem konstantem Zeilenwechsel $G\in\mathrm{GL}_3$, sodass $D=A_0(z)$ nirgends null ist) folgen unmittelbar für alle $i\in\{0,1,2\}$ und $\xi\in F^m$:
\[
 B_i p_\beta\xi\in C,\qquad
 B_i q_z\xi - A_i(z)p_\beta\xi = (B_iq\xi - A_ip_\beta\xi) - 2z B_i p_\beta\xi\in C,\qquad
 A_i(z)q_z\xi\in C,
\]
sowie $W_{\rm out}(B_i q_z\xi)=e_i\otimes\xi$. Insbesondere ist $q_z:F^m\to F^r$ injektiv ($\dim J_z=m$).
Im skalierten Rahmen setzt man $a_i=D^{-1}A_i(z)$, $b_i=D^{-1}B_i$, $c_i=b_i-a_i b_0$, $K'=D^{-1}C$, $K''=K'P_1=D^{-2}\mathcal Q$ mit $\mathcal Q=\sum_{i=0}^2 A_i(z)C$, $J=J_z=\operatorname{im} q_z$ und $\pi(q_z\xi)=p_\beta\xi$. Dann liegen $a_i J\subseteq K'$, $b_i\pi(J)\subseteq K'$, $b_ih-a_i\pi(h)\in K'$ (also insbesondere $\kappa(h)=\pi(h)-b_0 h\in K'$) und $c_i=D^{-2}(A_0(z)B_i-A_i(z)B_0)=D^{-2}(A_0B_i-A_iB_0)=D^{-2}\Delta_{0i}$ ist bis auf $D^{-2}$ unabhängig von $z$.
Auch FE folgt direkt aus der transzendenten Scherung: Auf $\Omega$ ($\operatorname{rk}\alpha_t=2$) sind $A_t,B_t$ linear unabhängig, sodass die projektive Gerade $z\mapsto[A_t+zB_t]\in\mathbb P^2$ nicht konstant ist; auf $Y$ ($\operatorname{rk}\alpha_t=1$) ist $[A_t+zB_t]$ konstant. Daher können $Y$- und $\Omega$-Stellen nicht dieselbe $a$-Faser teilen, und $a_t(z)=a_s(z)$ für $s,t\in\Omega$ erzwingt $(A_t,B_t)=\lambda(A_s,B_s)$ mit $\lambda\in F_0^*$, also $b_{i,t}=b_{i,s}$. Die Faserreinheit und Faserkonstanz von $b_i|_\Omega$ sind damit unmittelbar bestätigt.

**hergeleitet (Prosa) – Prüfung von T7, (2), (3), (4a) und (4c).**
- *T7-Zerlegung:* Für $j=(q_z\xi_0,q_z\xi_1,q_z\xi_2)\in J^3$ gilt $W_{\rm out}(D\Theta(j))=W_{\rm out}(\sum_i B_i q_z\xi_i)=\sum_i e_i\otimes\xi_i$. Da $\ker W_{\rm out}=DK'$, ist $\Theta:J^3\to F^r$ injektiv, $K'\cap\Theta(J^3)=0$, und aus $\dim K'+\dim\Theta(J^3)=(r-3m)+3m=r$ folgt $F^r=K'\oplus\Theta(J^3)$. Daher ist $\Xi(k'+\Theta(j))=\sigma(j)$ wohldefiniert mit $\ker\Xi=K'\oplus Z$. Auf $Y$ gilt $b_i=b_0 a_i$, also $\Theta(j)|_Y=b_0\sigma(j)|_Y$, woraus $Z\subseteq F^\Omega$ und $K'\cap Z=0$ folgen. Global gilt $\Theta(j)-b_0\sigma(j)=\sum_{i=1}^2 c_i j_i\in K''$, da $c_i j_i=(b_i j_i-a_i\pi(j_i))+a_i(\pi(j_i)-b_0 j_i)\in K'+a_i K'\subseteq K''$. Das ergibt $P=B\Xi$.
- *Bildidentitäten (2) und Zerlegung (3):* Für $v=k'+\Theta(j)\in F^\Omega$ gilt $0=k'|_Y+b_0\sigma(j)|_Y$, also $\sigma(j)\in S\cap D_1=A$; umgekehrt liefert $u=\sigma(j)\in A$ mit Partner $w\in K'$ den Vektor $v=\Theta(j)-w\in F^\Omega$ mit $\Xi(v)=u$. Wegen $\ker(\Xi|_{F^\Omega})=(K'\oplus Z)\cap F^\Omega=U\oplus Z\subseteq F^\Omega\cap K''$ folgt $\Xi(F^\Omega\cap K'')=A\cap L_0$, also $d_\Omega=\dim(A\cap L_0)=\dim(F^\Omega\cap K'')-\dim(U\oplus Z)$ und $\dim A=d_\Omega+\tau$. Die surjektive Restriktion $K''/(K'\oplus Z)\to K''|_Y/K'|_Y$ hat Kern $((F^\Omega\cap K'')+K'+Z)/(K'\oplus Z)\cong (F^\Omega\cap K'')/(U\oplus Z)$, sodass $d=d_\Omega+d_Y$. Kein Fehler gefunden.
- *Projektionsformel (4a):* Für $j\in\ker\sigma$ gilt $u(j)=\sum_i a_i\pi(j_i)-\Theta(j)\in K'$, also $b_0 u(j)=\sum_i a_i(b_0\pi(j_i))-b_0\Theta(j)$. Da $b_0\pi(J)\subseteq K'$, liegt der erste Summand in $K''$, somit $B(u(j))=-P(b_0\Theta(j))$ und $B(E)=P(b_0 Z)$ in jeder Charakteristik. Bei $d_\Omega=0$ ist $M_\Omega=U\oplus Z$ unter $a_1,a_2$ invariant; Interpolation von $b_0|_\Omega$ in einer trennenden Linearform $\ell$ liefert $b_0 Z\subseteq M_\Omega$, also $t_{\rm all}=0$ und $u=0$. Kein Fehler gefunden.
- *Gerichtete Projektion (4c):* Für $h\in H_\lambda$ und $j=(-\ell h,\lambda_1 h,\lambda_2 h)\in\ker\sigma$ (mit $\lambda=(1,T)$) liefert $u_\lambda(h)=\pi(\ell h)-\ell\pi(h)+c_\lambda h$ (bzw. mit global umgekehrtem Vorzeichen, je nach Konvention für $u_\lambda$, was den Rang $t_\lambda$ nicht ändert):
  \[
   b_0 u_\lambda(h) = b_0\pi(\ell h) - \ell(b_0\pi(h)) + b_0 c_\lambda h \equiv b_0 c_\lambda h \pmod{K''}.
  \]
  Mit $\kappa(h)=\pi(h)-b_0 h\in K'$ gilt $-c_\lambda\kappa(h)=-c_\lambda\pi(h)+b_0 c_\lambda h$, und $c_\lambda\pi(h)=b_\lambda\pi(h)-\ell b_0\pi(h)\in K'+\ell K'\subseteq K''$, also $B(u_\lambda(h))=P(b_0 c_\lambda h)=-P(c_\lambda\kappa(h))$. Auf $S=J+a_1J+a_2J$ verschwindet $P(c_\lambda J)$, und für $i\in\{1,2\}, j\in J$ gilt
  \[
   (a_i c_\lambda - \ell c_i)j = (a_i b_\lambda - \ell b_i)j = a_i(b_\lambda j - \ell\pi(j)) - \ell(b_i j - a_i\pi(j)) \in a_i K' + \ell K' \subseteq K'',
  \]
  also $P(c_\lambda S)\subseteq P(\ell(c_1J+c_2J))$. Wegen $\ell(K'\oplus Z)\subseteq K''$ faktorisiert $P\circ\ell$ über das Bild von $c_1J+c_2J$ in $M_\Omega/(U\oplus Z)$, das Dimension $d_C\le d_\Omega$ hat. Modulo $S$ trägt $\kappa(H_\lambda)$ höchstens $g_\lambda\le g$ Dimensionen bei. Somit $t_\lambda\le d_C+g_\lambda\le d_\Omega+g$ charakteristikfrei. Kein Fehler gefunden.

**hergeleitet (Prosa) – Detailprüfung der Matrixidentifikation (6).** In Astra 3 lautet (6): $D=A_0+zB_0$, $L=A_\lambda+zB_\lambda$, $\Delta=A_0B_\lambda-A_\lambda B_0$, $\mathcal F_\lambda=\{f\in F^r: Df,Lf\in J_z\}$ und $\Phi_\lambda:\mathcal F_\lambda\to F^r/\mathcal Q$, $f\mapsto B_0\Delta f\bmod\mathcal Q$.
1. *Definitionsraum:* Da $D$ im skalierten Rahmen nirgends null ist, definiert $f\mapsto h=Df$ einen Isomorphismus $\mathcal F_\lambda\xrightarrow{\sim} H_\lambda=\{h\in J_z:\ell h\in J_z\}$, weil $\ell h=(D^{-1}L)(Df)=Lf$.
2. *Zielraum und $D$-Potenzen:* Multiplikation mit $D^2$ ist ein Automorphismus von $F^r$ mit $D^2 K''=\mathcal Q$, induziert also $F^r/K''\xrightarrow{\sim} F^r/\mathcal Q$. Wegen $b_0=D^{-1}B_0$, $c_\lambda=D^{-2}(DB_\lambda-LB_0)=D^{-2}\Delta$ und $h=Df$ gilt exakt
   \[
    D^2(b_0 c_\lambda h) = D^2(D^{-1}B_0)(D^{-2}\Delta)(Df) = B_0\Delta f.
   \]
   Damit ist $\operatorname{rk}\Phi_\lambda = \dim P(b_0 c_\lambda H_\lambda) = \dim B(u_\lambda(H_\lambda)) = t_\lambda$ exakt verifiziert (einschließlich des Abgleichs im Skript 2 über $\mathbb F_{5^4}$, wo beide Seiten exakt $1$ liefern).
3. *Zusatzaussagen in Astra 3 zu (6):* Wegen $\Delta=DB_\lambda-LB_0$ gilt für jedes $\xi\in F^m$:
   \[
    \Delta p_\beta\xi = D(B_\lambda p_\beta\xi) - L(B_0 p_\beta\xi)\in DC+LC\subseteq\mathcal Q,
   \]
   \[
    \Delta q_z\xi = D(B_\lambda q_z\xi - Lp_\beta\xi) - L(B_0 q_z\xi - Dp_\beta\xi)\in DC+LC\subseteq\mathcal Q.
   \]
   Beide Inklusionen $\Delta\operatorname{im}p_\beta\subseteq\mathcal Q$ und $\Delta J_z\subseteq\mathcal Q$ stimmen exakt und charakteristikfrei. *Hinweis:* Bei der Identifikation von (6) wird lediglich die Vorzeichenkonvention für $u_\lambda$ benötigt (vgl. oben); der Rang $t_\lambda$ ist vorzeicheninvariant.

**übernommen (Quelle) – Ungleichungen (1) und (5) sowie (Q17)–(Q25).** Die Kopplung $6n-\dim HP_2\le 12(d_\Omega+t_\lambda)+h_*-2\nu$ und deren beide Folgerungen (1), nämlich $6n\le \dim S+12(d_\Omega+t_\lambda)+h_*-2\nu$ und $5s\le 12(d_\Omega+t_\lambda)+h_*-2\nu$, beruhen bei $2\ne 0$ auf Q12, Q17–Q20 (ChatGPT 2) sowie L4/L5 und den Dimensionen DIM1 ($x=v+g+2d+2e+h_*$) und DIM3 ($5n=3m-3x+5(g+d+e)$) mit $x=5r-24m$, $k=r-3m$, $\dim S=k-g$. Die Schritte Q17–Q21 wurden in ChatGPT 2 nachvollzogen (Q17 nutzt $2\ne 0$ über $u(j)=-2\Theta(j)\in K'\cap Z=0$, Q18/Q19/Q20 koppeln $\omega_\lambda\le\varepsilon_\lambda-\nu$ mit $q_Y\le 4\nu+h_*$), und die Zusammensetzung in (1)/(5) ist durch ChatGPT 8, §A.3 geprüft.

**hergeleitet (Prosa) – Prüfung der Elimination zu (7), (8), der $L$-Ungleichung und der Steigungstabelle.**
Aus $s=n-v$, DIM1 und DIM3 folgt exakt
\[
 5s = 5n - 5v = 3m - 3x + 5(g+d+e) - 5(x-g-2d-2e-h_*) = 3m - 8x + 10g + 15d + 15e + 5h_*.
\]
Mit $d_\Omega+t_\lambda = d+u$ ($u=t_\lambda-d_Y$) ergibt Einsetzen in $5s\le 12(d+u)+h_*-2\nu$ exakt die erste Zeile von (7):
\[
 3m + 10g + 3d + 15e + 4h_* + 2\nu \le 8x + 12u. \tag{7a}
\]
Multiplikation von $6n\le (k-g)+12(d+u)+h_*-2\nu$ mit $5$ und Einsetzen von $5k=9m+x$ sowie $30n=18m-18x+30g+30d+30e$ ergibt exakt die zweite Zeile von (7):
\[
 9m + 35g + 30e + 10\nu \le 19x + 30d + 60u + 5h_*. \tag{7b}
\]
Die Kombination $10\cdot\text{(7a)}+\text{(7b)}$ beseitigt $d$ exakt und liefert (8):
\[
 39m + 135g + 180e + 35h_* + 30\nu \le 99x + 180u. \tag{8}
\]
Daraus folgen alle Zeilen von Astras Tabelle:
- $4u\le d+3g$ (d. h. (9)) eingesetzt in (7a) ergibt $3m+g+15e+4h_*+2\nu\le 8x$, also $x\ge \tfrac38 m$ und $r=\tfrac{24m+x}{5}\ge \tfrac{39}{8}m$.
- $u\le 0$ ($t_\lambda\le d_Y$) in (8) ergibt $39m\le 99x$, also $x\ge \tfrac{13}{33}m$ und $r\ge \tfrac{161}{33}m$.
- Bei $d_\Omega=0$ erzwingt (4a) zusammen mit L4 ($2\ne 0$) $u=0$ und $w=0$, also $6n=\dim HP_2\le \dim S=k-g$ (sowie $5s\le 0\Rightarrow s=0$). Multiplikation von $6n\le k-g$ mit $5$ liefert $9m+35g+30d+30e\le 19x$, also $r\ge \tfrac{93}{19}m$.
- Einsetzen von $d_\Omega+t_\lambda\le d_\Omega+d_C+g_\lambda=2d+g-L$ mit $L=(g-g_\lambda)+(d-d_C)+(d-d_\Omega)\ge 2d_Y$ in (7a) plus Verdopplung und Elimination von $d$ über DIM1 liefert exakt $6m+9v+5g+48e+17h_*+4\nu+24L\le 25x$, insbesondere $+48d_Y$ links.
- Die beiden hinreichenden Defektbedingungen aus (4c) stimmen exakt: $d_\Omega+g\le d_Y\iff 2d_\Omega+g\le d$ impliziert $u\le 0$ ($161/33$); $4(d_\Omega+g-d_Y)\le d+3g\iff 3d_\Omega+g\le 5d_Y\iff 8d_\Omega+g\le 5d$ impliziert (9) ($39/8$).

Alle Koeffizienten wurden zusätzlich in Skript 1 über $\mathbb Q$ verifiziert.

---

## 2. Neue algebraische Einsichten zu (6), (9) und den Strata

### 2.1 Abschwächung (9') und unbedingte Schranken für $d_\Omega = o(m)$ und $d_\Omega = 1$

**hergeleitet (Prosa) – Schwächere Zielbedingung (9').** Um aus (7a) direkt $3m\le 8x$ (und damit $r/m\ge 39/8$) abzuleiten, wird (9) gar nicht in voller Schärfe benötigt. In (7a) $+ 3\cdot\text{(9)}$ bleibt links der positive Überschuss $g+15e+4h_*+2\nu$ stehen. Bereits die echt schwächere Bedingung
\[
 12(t_\lambda - d_Y) \le 3d + 10g + 15e + 4h_* + 2\nu \tag{9'}
\]
ergibt aus (7a) unmittelbar $3m\le 8x$, also $r/m\ge 39/8$. Über (4c) ($t_\lambda\le d_C+g_\lambda\le d_\Omega+g$) ist (9') daher automatisch erfüllt, sobald
\[
 15d_Y + 15e + 4h_* + 2\nu + 12(d_\Omega-d_C) + 12(g-g_\lambda) \ge 9d_\Omega + 2g.
\]

**hergeleitet (Prosa) – Unbedingte Schranke für $d_\Omega=o(m)$ ohne Geradenannahme.** Addiert man zu (7a) das Zwölffache von $t_\lambda\le d_\Omega+g$ (aus (4c)) sowie das Doppelte von DIM1 ($2v+2g+4d_\Omega+4d_Y+4e+2h_*=2x$), so heben sich $t_\lambda$ und $g$ exakt heraus:
\[
 \boxed{\quad 3m + 2v + 19d_Y + 19e + 6h_* + 2\nu \le 10x + 5d_\Omega. \quad} \tag{A1}
\]
Diese Ungleichung gilt unbedingt für alle generisch gerahmten Verfahren bei $2\ne 0$, ohne Annahme über Geraden oder Blockkodimensionen $\delta_B$. Insbesondere erzwingt jede Folge mit $d_\Omega=o(m)$ unabhängig vom Verhalten von $g$ oder $d_Y$ die Steigung $x/m\ge 3/10$, also
\[
 \frac{r}{m} \ge \frac{243}{50} = 4{,}86.
\]

**hergeleitet (Prosa) – Neues unbedingtes Stratum-Resultat für $d_\Omega=1$ (Steigung $73/15$).** Sei $d_\Omega=1$ (mit beliebigen $g,d_Y,v,e,h_*$).
1. *Unbedingtes $L\le 1$:* Da $\sum_B \delta_B\le d_\Omega=1$ (ChatGPT 8, §B.3), gibt es höchstens einen Stabilisatorblock $B$ mit $\delta_B=1$; alle anderen Blöcke haben $\delta_{B'}=0$ und tragen nach (4a) nichts zu $t_{\rm all}$ bei. Nach der lokalen D1a-Analyse (Astra-Rangschranke, „D1a lokal“; im Fall $d_\Omega=1$ auch ChatGPT 8, §B.4) gilt auf diesem einzelnen Block entweder $R_B=2$ (dann ist $N_B^\sharp$ unter $a_1,a_2$ invariant und der Beitrag null) oder $R_B=1$ (dann stabilisiert eine nichttriviale Richtung $a_\mu$ den Raum $M_B$, sodass alle $a$-Punkte von $B$ auf *einer* affinen Geraden liegen). Folglich ist $L\le 1$ im Stratum $d_\Omega=1$ **unbedingt** erfüllt.
2. *Anwendung von (G1):* Nach Astra-Rangschranke (K) und (G1) (geprüft in `astra-rangschranke/pruefung.md` und hier nachvollzogen) folgt daraus unbedingt
   \[
    t_\lambda \le v + h_*.
   \]
   Insbesondere gilt (9) im Stratum $d_\Omega=1$ bereits automatisch, sobald $4(v+h_*)\le 5d_Y+1+3g$.
3. *Exakte endliche Ungleichung:* Kombiniert man im Stratum $d_\Omega=1$ (also $d=1+d_Y$) die Ungleichung (7a) mit dem Elffachen von $t_\lambda\le 1+g$ (aus (4c)), dem Einfachen von $t_\lambda\le v+h_*$ (aus (G1)) und dem Einfachen von DIM1 ($v+g+2+2d_Y+2e+h_*=x$), so kürzen sich $t_\lambda$, $v$ und $g$ exakt heraus (verifiziert in Skript 1):
   \[
    \boxed{\quad 3m + 17d_Y + 17e + 4h_* + 2\nu \le 9x + 6,
    \qquad r \ge \frac{73m - 2}{15}. \quad} \tag{A2}
   \]
   Die asymptotische Steigung im gesamten Stratum $d_\Omega=1$ steigt damit unbedingt von $267/55\approx 4{,}8545$ (aus (S) bei $L=1$, wo $d$ proportional zu $x$ belassen wurde) auf **$73/15\approx 4{,}8667$**. Der zugehörige LP-Punkt (normiert $m=1$) mit $x=1/3$, $v=g=t_\lambda=1/6$, $d_Y=e=h_*=\nu=0$ erfüllt (7a) und Q23 mit Gleichheit sowie (7b) strikt ($89/6<98/6$); (A2) ist in den genutzten linearen Budgets scharf.

*Einordnung zur Grenze des Geradenarguments:* Für festes $d_\Omega=D_0\ge 2$ würde eine analoge Rechnung nur unter der Zusatzannahme $\delta_B\le 1$ (für alle beitragenden Blöcke, woraus $L\le D_0$ folgt) funktionieren und die Steigung $(24+3/(8+2D_0/(D_0+1)))/5$ liefern ($681/140$ für $D_0=2$, fallend gegen $243/50$ für $D_0\to\infty$). Sobald $d_\Omega$ linear in $m$ wächst, greift (A2) nicht mehr; das entspricht genau dem Befund in `astra-rangschranke/`.

---

### 2.2 Konstant-Syzygien, $M_\Omega^\infty$-Trennung und Rahmenabhängigkeit von FP5

**hergeleitet (Prosa) – Verschwinden auf $z$-konstanten Syzygien (charakteristikfrei).** Sei $j=(q_z\xi_0,q_z\xi_1,q_z\xi_2)\in\ker\sigma$ eine Syzygie mit *in $z$ konstanten* Koeffizientenvektoren $\xi_0,\xi_1,\xi_2\in F_0^m$. Koeffizientenvergleich in $\sum_{i=0}^2 (A_i+zB_i)(q-zp_\beta)\xi_i=0$ nach $z^0,z^1,z^2$ liefert
\[
 \sum_i A_i q\xi_i=0,\qquad
 \sum_i B_i q\xi_i = \sum_i A_i p_\beta\xi_i,\qquad
 \sum_i B_i p_\beta\xi_i=0.
\]
Damit ist $v:=D\Theta(j)=\sum_i B_i(q-zp_\beta)\xi_i = \sum_i B_i q\xi_i = \sum_i A_i p_\beta\xi_i \in F_0^r$ unabhängig von $z$ (also $\dot v=0$). Direkt ohne Ableitung folgt mit $A_i=A_i(z)-zB_i$:
\[
 B_0 v = \sum_{i=0}^2 A_i(B_0 p_\beta\xi_i)
       = \sum_{i=0}^2 A_i(z)(B_0 p_\beta\xi_i) - z B_0\underbrace{\sum_{i=0}^2 B_i p_\beta\xi_i}_{=0}
       \in \mathcal Q,
\]
da $B_0 p_\beta\xi_i\in C$ nach der dritten Roh-Brent-Gleichung. (Dies stimmt mit ChatGPT 8, (FP1): $P_{\rm raw}(B_0 v)=-P_{\rm raw}(D\dot v)=0$ überein.)
Insbesondere folgt für den gerichteten Bildraum $\tilde Z_\lambda := \Delta\mathcal F_\lambda\subseteq\tilde Z$: Da $B_0\cdot\bmod\mathcal Q$ über $F$ linear ist und auf $(\tilde Z_\lambda\cap F_0^r)\otimes_{F_0}F$ verschwindet, gilt
\[
 t_\lambda \le \dim_F \tilde Z_\lambda - \dim_{F_0}(\tilde Z_\lambda\cap F_0^r)
           \le \dim_F \tilde Z - \dim_{F_0}(\tilde Z\cap F_0^r)
           \le \kappa_p. \tag{A3}
\]
Dies erklärt unmittelbar, warum reine Hopcroft–Kerr-Verfahren wie $\mathrm{HK}(3,2,3)$ ($r=15$) und beliebige Einschränkungen ihrer Syzygien (etwa durch Hinzufügen aufhebender Paare, die $\tilde Z$ lediglich mit Hyperebenen schneiden) niemals $t_{\rm all}>0$ erzeugen können: In Skript 1 wird über $\mathbb Q[z]$ direkt bestätigt, dass alle drei Syzygien von $\mathrm{HK}(3,2,3)$ konstant in $z$ sind ($\dot v=0$).

**hergeleitet (Prosa) – $M_\Omega^\infty$-Trennung des $g$-Anteils (charakteristikfrei).** Für jeden Stabilisatorblock $B\subseteq\Omega$ sei $M_B^\infty := \sum_{j\ge 0}\ell_B^j M_B\subseteq F^B$ der kleinste unter der trennenden Linearform $\ell_B$ (und damit unter allen $a$-Faserfunktionen) invariante Oberraum von $M_B$, und $M_\Omega^\infty := \bigoplus_B M_B^\infty$. Da $c_\lambda$ auf $\Omega$ nirgends null ist und $a_i/c_\lambda, b_i/c_\lambda$ nach FE auf $a$-Fasern konstant sind, folgt aus $\chi_B c_\lambda J\subseteq M_B\subseteq M_B^\infty$ unmittelbar $\chi_B S\subseteq M_B^\infty$ und $\chi_B\Theta(J^3)\subseteq M_B^\infty$. Projektion der Zerlegung T7 ($F^r=K'\oplus\Theta(J^3)$) auf $\bigoplus_B(F^B/M_B^\infty)$ annulliert $S\oplus\Theta(J^3)$, sodass
\[
 \sum_B \dim(F^B/M_B^\infty) \le \dim(K'/S) = g.
\]
Zugleich gilt $Z_B\subseteq M_B\subseteq M_B^\infty$ und $b_0|_B$ ist faserkonstant, also $b_0 Z_B\subseteq M_B^\infty$. Aus (4a) folgt daher
\[
 t_\lambda \le t_{\rm all} \le \dim(M_\Omega^\infty/M_\Omega) = \tau - \dim(F^\Omega/M_\Omega^\infty),
 \qquad \dim(F^\Omega/M_\Omega^\infty)\le g. \tag{A4}
\]
Diese Zerlegung verallgemeinert die summierbare $g$-Aussage aus Astra-Rangschranke (dort für $\delta_B\in\{0,1\}$) auf beliebige Blockkodimensionen $\delta_B$ und zeigt direkt, dass der $g$-bedingte Anteil $\dim(F^\Omega/M_\Omega^\infty)$ von $\tau$ niemals zu $t_{\rm all}$ beiträgt (insbesondere erklärt sie, warum bei $d_\Omega=0$ auch für $g>5d$ stets $t_{\rm all}=0$ gilt, obwohl $8d_\Omega+g\le 5d$ dort versagt).

**hergeleitet (Prosa) – Präzisierung der Rahmenabhängigkeit in FP5 Grad 1.** Im Grad-1-Fall von ChatGPT 8, §B.4.1 (linker Nullvektor $\rho(z)=(1,z,0)^{\mathsf t}$ auf $B$) haben die transformierten Zeilen auf $B$ die Gestalt $e_0(z)=-z\alpha$, $e_1(z)=\alpha$, $e_2(z)=\beta+z\gamma$ mit $B_0^{\rm tr}=-\alpha$, $B_1^{\rm tr}=0$, $B_2^{\rm tr}=\gamma$. Sowohl $\mathcal Q$ als auch $\tilde Z$ sind unter konstantem Zeilenwechsel $G\in\mathrm{GL}_3(F_0)$ invariant, und für jedes $v\in\tilde Z$ gilt $A_i(z)v\in T_0\subseteq\mathcal Q$, auf $B$ also insbesondere $\alpha v\in\mathcal Q_B$ und $(\beta+z\gamma)v\in\mathcal Q_B$. In einem generischen Rahmen $D=u_0 e_0(z)+u_1 e_1(z)+u_2 e_2(z)$ lautet die normierte $B_0$-Komponente $B_0=-u_0\alpha+u_2\gamma$, sodass
\[
 B_0 v = -u_0(\alpha v) + u_2(\gamma v) \equiv u_2(\gamma v) \pmod{\mathcal Q_B}.
\]
Im Spezialrahmen ($u_2=0$) verschwindet $B_0 v\bmod\mathcal Q_B$ identisch ($t_{\rm all}^{\rm spez}=0$), während im generischen Rahmen ($u_2\ne 0$) genau das Bild von $\gamma\tilde Z_B$ modulo $\mathcal Q_B$ über $t_{\rm all}$ entscheidet. Das bestätigt und präzisiert ChatGPTs Hinweis in §B.4.1, dass der Rahmenwechsel im Grad-1-Fall (9) im ursprünglichen generischen Rahmen nicht herleitet.

---

## 3. Erstes echtes Bilinearverfahren mit $t_\lambda > 0$ (und Ursache früherer Nullmessungen)

**hergeleitet (Prosa) – Warum entkoppelte Nulltensorblöcke nicht ausreichen.** Um ein echtes Bilinearverfahren mit $t_\lambda>0$ zu konstruieren, genügt es nach Abschnitt 2.2 nicht, reine HK-Summen zu stören. Auch das Anhängen eines entkoppelten Nulltensorblocks $B$ ($\sum_{t\in B}\alpha_t\otimes\beta_t\otimes\gamma_t=0$) an ein Verfahren mit nicht-konstantem $f(z)\in\mathcal F_\lambda$ erzeugt selbst bei großem $\tau_B>0$ noch $t_\lambda=0$: Auf einem reinen Nulltensorblock annulliert $W_{\rm out}|_B$ *alle* Produkte $A_i p_j, A_i q_j, B_i p_j, B_i q_j$ (nicht nur die echten Brent-Kombinationen $B_i p_j$, $A_i(z)q_z$ und $B_i q_z - A_i(z)p_j$). Insbesondere liegt $A_i p_j|_B$ zusätzlich in $C_B$, was bei polynomialem $f(z)$ die Größe $B_0\Delta f|_B$ in $A_0(z)C_B+A_1(z)C_B$ zurückdrückt.

**hergeleitet (Prosa) – Konstruktion eines echten Verfahrens mit $t_\lambda=1>0$ über $\mathbb F_5$.** Um die zusätzliche Inklusion $A_i p_j|_B\in C_B$ zu vermeiden, muss der kollineare Rang-2-Block $B$ einen *aktiven* Teil des Matrixmultiplikationstensors $\langle 3,2,m\rangle$ berechnen:
1. *Aktiver kollinearer Block $B$ ($s=37$ Summanden):* Auf den Zeilen $\{0,1\}$ (Zeile $2$ identisch null, also kollinear vom FP5-Grad 0) wähle man $37$ paarweise projektiv verschiedene invertierbare $2\times 2$-Matrizen $\alpha_t=\begin{pmatrix}a_{0,t}&b_{0,t}\\a_{1,t}&b_{1,t}\\0&0\end{pmatrix}$ über $\mathbb F_5$ sowie zufällige $u_t,w_t,p_{0,t}^{\rm frei},p_{1,t}^{\rm frei}\in\mathbb F_5^*$. Auf den sechs Spalten $0,\dots,5$ von $\beta_t$ erzwingt man die exakt $z$-lineare Relation $A_i(z)(u+zw)=q_z(e_i+ze_{i+3})$ ($i=0,1$) durch
   \[
    p_{i,t}=p_{i,t}^{\rm frei},\quad
    q_{i,t}=A_{i,t}u_t,\quad
    p_{i+3,t}=-B_{i,t}w_t,\quad
    q_{i+3,t}=p_{i,t}^{\rm frei}+A_{i,t}w_t+B_{i,t}u_t
   \]
   (Spalten $2,5$ null auf $B$). Die $32\times 37$-Matrix $M_B$ der Produkte $\alpha_t\otimes\beta_t$ auf $\{0,1\}\times\{0,1,3,4\}$ hat Rang $28$ und Kern-Dimension $9$. Lineares Lösen ergibt Ausgabematrizen auf $B$, die exakt den Subtensor $\langle 2,2,4\rangle$ auf den Zeilen $\{0,1\}$ und Spalten $\{0,1,3,4\}$ realisieren; die $9$ unabhängigen Kernvektoren von $M_B$ werden als identische Zeilen $0$ und $1$ auf $m_{\rm SB}=9$ zusätzliche Schulbuch-Spalten $6,\dots,14$ gelegt (sodass $W_{\rm out}|_B$ exakt den $20$-dimensionalen echten Brent-Kern $C_B$ besitzt und $\dim(A_0(z)C_B+A_1(z)C_B)=36<37$, also $\tau_B=1$).
2. *Komplementärblock ($60$ Summanden) und Schulbuch-Spalten ($54$ Summanden):* Ein Komplementärblock aus $60$ Summanden (mit derselben globalen $H$-Relation $A_i(z)(u+zw)=q_z(e_i+ze_{i+3})$ für alle $i=0,1,2$) realisiert exakt die Differenz $\langle 3,2,6\rangle-\langle 2,2,4\rangle$; $9$ Schulbuch-Spalten ($6\cdot 9=54$ Rang-1-Summanden) vervollständigen zu einer gültigen Bilinearzerlegung für $\langle 3,2,15\rangle$ der Länge $r=37+60+54=151$ über $\mathbb F_5$.
3. *Befund (Skript 2):* Im generischen Rahmen über $\mathbb F_{5^4}=\mathbb F_5[X]/(X^4+X^2+2)$ (sowie identisch über $\mathbb F_{101}$ und $\mathbb F_{1000000007}$) sind alle Brent-Gleichungen und FE exakt erfüllt ($52$ verschiedene $\Omega$-Fasern), und es ergeben sich:
   \[
    m=15,\quad r=151,\quad |\Omega|=52,\quad |Y|=99,\quad
    g=64,\quad d=32\ (d_\Omega=23,\ d_Y=9),
   \]
   \[
    d_C=9,\quad g_\lambda=1,\quad \tau=1,\quad
    \dim H_\lambda=1,\quad \varepsilon_\lambda=1,\quad \nu=1,\quad
    \mathbf{t_\lambda = t_{\rm all} = \kappa_p = 1}.
   \]
   *Bedeutung:* Dies ist ein echtes Bilinearverfahren mit $t_\lambda>0$. Es liegt im durch $8d_\Omega+g\le 5d$ **nicht** abgedeckten Bereich ($8\cdot 23+64=248>160=5\cdot 32$), erfüllt (9) aber klar ($4(1-9)=-32\le 32+192=224$) – und sogar die verfeinerte $(d_C,g_\lambda)$-Schranke ($4(9+1)=40\le 260$). Zugleich erreicht ChatGPTs konstantes Büschel $\kappa_p=1$ ($\dim L_p=16,\ \dim L_c=15$) exakt den wahren Wert $t_\lambda=1$. *Grenze der Konstruktion:* Weil jeder auf die Schulbuch-Spalten ausgelagerte Kernvektor zur gleichzeitigen Kopplung beider Zeilen $0,1$ exakt $+1$ zu $d_Y$ kostet (während eine zeilengetrennte Auslagerung mit $d_Y=0$ immer $\dim C_0+\dim C_1=s+20>s$ und damit $\tau_B=0$ erzwingt), lässt sich diese nichtminimale Konstruktion nicht naiv zu einer Verletzung von (9) verformen.

---

## 4. Profilabdeckung durch $2d_\Omega+g\le d$, $8d_\Omega+g\le 5d$ und kleinste offene Teilaussage

**hergeleitet (Prosa) – Exakte Abdeckung der Profilklassen.** Für alle generisch gerahmten Verfahren bei $2\ne 0$ zerfällt der Defektraum $(v,g,d_\Omega,d_Y,e,h_*,\nu)$ wie folgt:

| Stratum / Profilbedingung | Abdeckung von (9) bzw. Steigung | Quelle / Herleitung |
| --- | --- | --- |
| $d_\Omega = 0$ (beliebiges $g, d_Y$) | $t_{\rm all}=t_\lambda=0$, (9) gilt; Steigung **$93/19 \approx 4{,}8947$** | Astra 3 (4a), geprüft in §1 |
| $d_C+g_\lambda\le d_Y$, insb. $2d_\Omega+g\le d$ | $t_\lambda\le d_Y$, (9) gilt; Steigung **$161/33 \approx 4{,}8788$** | Astra 3 (4c)+(8), geprüft in §1 |
| $4(d_C+g_\lambda)\le 5d_Y+d_\Omega+3g$, insb. $8d_\Omega+g\le 5d$ | (9) gilt; Steigung **$39/8 = 4{,}875$** | Astra 3 (4c)+(7a), geprüft in §1 |
| $12(d_C+g_\lambda-d_Y)\le 3d+10g+15e+4h_*+2\nu$ | (9') gilt direkt; Steigung **$39/8 = 4{,}875$** | Neu (§2.1, Skript 1) |
| $d_\Omega = 1$ (beliebiges $g, d_Y$) | $t_\lambda\le v+h_*$ unbedingt; exakt $r\ge (73m-2)/15$ (**$73/15\approx 4{,}8667$**); (9) gilt bei $4(v+h_*)\le 5d_Y+1+3g$ | Neu (§2.1, D1a+(G1), Skript 1) |
| $d_\Omega = o(m)$ (beliebiges $g, d_Y, \delta_B$) | $3m+2v+19d_Y+19e+6h_*+2\nu\le 10x+5d_\Omega$; asymptotisch **$243/50 = 4{,}86$** | Neu (§2.1, Skript 1) |
| **Verbleibend offen für $39/8$:** $d_\Omega\ge 1$, $8d_\Omega+g>5d$ und (9') verletzt | nur $606/125$ allgemein; bedingt (S) bei festem $L$ | offen |

**hergeleitet (Prosa) – Exakte Polytopgrenzen des offenen Sub-$39/8$-Kegels.** Normiert auf $m=1$ muss jedes hypothetische Profil mit $x\le 3/8$ (also $r/m\le 39/8$) und $D_{\rm verl}=d_\Omega+g-t_\lambda\ge 0$ gleichzeitig (7a) und (7b) erfüllen. Einsetzen von $8x\le 3$ liefert (Skript 1):
1. Aus (7a): $15d_Y + 15e + 4h_* + 2\nu + 12D_{\rm verl} \le 9d_\Omega + 2g$. Bei $g=0$ erzwingt das insbesondere:
   \[
    \frac{d_Y}{d_\Omega} \le \frac{3}{5}\ \Big(\text{also }\frac{d_Y}{d}\le\frac{3}{8}\Big),\qquad
    \frac{e}{d_\Omega} \le \frac{3}{5},\qquad
    \frac{D_{\rm verl}}{d_\Omega} \le \frac{3}{4}\ \Big(\text{also }t_\lambda \ge \frac{1}{4}d_\Omega\Big),
   \]
   sowie absolut $d_Y, e \le \tfrac{9}{128}m$, $h_*\le \tfrac{27}{136}m$, $D_{\rm verl}\le \tfrac{9}{64}m$.
2. Aus (7b): $90d_\Omega + 25g + 5h_* \ge \tfrac{15}{8}m + 30d_Y + 30e + 10\nu + 60D_{\rm verl}$. Insbesondere ist bei $g=h_*=0$ ein linear wachsender $\Omega$-Defekt erzwungen:
   \[
    d_\Omega \ge \frac{1}{48}m, \qquad v \le \frac{1}{3}m.
   \]
   (Auf Astras Gleichheitspunkt $x=3/8,\ d_\Omega=1/24,\ t_\lambda=1/96,\ D_{\rm verl}=1/32$ herrscht hier exakt Gleichheit $90/24-60/32=15/8$.)

**hergeleitet (Prosa) – Ganzzahlige Profilabzählung für $r=5m-1$ und die Sub-$39/8$-Lücke.** Skript 1 zählt alle ganzzahligen Defekttupel $(v,g,d_\Omega,d_Y,e,h_*,n,s)$ ab, die mit DIM1–DIM3, Q23 (mit $+48d_Y$), K39, (7a)/(7b) und $d_\Omega=0\Rightarrow (s=0,\ 9m+35g+30d+30e\le 19x)$ verträglich sind:
- *Kritische Länge $r=5m-1$:*
  - $m=9,\ r=44$: **0** zulässige Profile.
  - $m=10,\ r=49$: **2** Profile – einmal $d_\Omega=0$ (Profil $A_{10}$: $(3,0,0,0,2)$), einmal **offen**: ChatGPTs Profil **B.6** $(v,g,d,e,h_*)=(3,0,1,0,0)$, $(d_\Omega,d_Y)=(1,0)$, $n=4,s=1$.
  - $m=11,\ r=54$: **4** Profile – einmal $d_\Omega=0$ ($A_{11}$), **3 offen**, alle mit $(d_\Omega,d_Y)=(1,0)$: $(3,1,1,0,0)$, $(4,0,1,0,0)$ und $(3,0,1,0,1)$.
  - $m=12,\ r=59$: **9** Profile – einmal $d_\Omega=0$, einmal durch $2d_\Omega+g\le d$ gedeckt, **7** für (9) offen (davon **1** durch (9') für $39/8$ gedeckt, **6** auch für (9') offen).
- *Sub-$39/8$-Lücke ($\tfrac{606}{125}m\le r<\tfrac{39}{8}m$) für $m\le 35$:*
  - Für $m\le 14$ gibt es **0** zulässige ganzzahlige Profile (auch $m=7,r=34$ und $m=14,r=68$ haben 0 Profile).
  - Für $m\le 35$ ergeben sich insgesamt **86** Profile; **8** davon (z. B. $(23,112)$ mit $g=3,d_\Omega=1,v=3$ und $(29,141)$ mit $g=4,d_\Omega=1,v=3$) werden unbedingt durch unseren neuen Filter $d_\Omega=1\Rightarrow t_\lambda\le v+h_*$ ausgeschlossen; **78** verbleiben (davon $75$ mit $d_Y=0$ und $3$ mit $d_Y=1$).
  - Das **eindeutig kleinste offene Sub-$39/8$-Profil** ist:
    \[
     (m,r) = (15,73),\quad x=5,\quad
     (v,g,d,e,h_*,n,s) = (3,0,1,0,0,7,4),\quad
     (d_\Omega,d_Y) = (1,0),\quad t_\lambda = 1.
    \]
    Hier ist $t_\lambda=1$ exakt erzwungen (sowohl untere Schranke aus (7a) als auch obere aus (4c) gleich $1$), und $r/m=73/15$ trifft exakt die asymptotische Schranke (A2) für $d_\Omega=1$.

---

## 5. Kleinste offene Teilaussage und exakte endliche Entscheidungsrechnung

**offen – Zweistufige Benennung der kleinsten offenen Teilaussage.**
1. **Atomare (einzeldefekt-minimale) Teilaussage für (9):**
   > *Gilt bei $2\ne 0$ für jede generisch gerahmte Bilinearzerlegung von $\langle 3,2,m\rangle$ mit $(d,d_\Omega,d_Y,g)=(1,1,0,0)$ stets $t_\lambda=0$?*
   In diesem Stratum ist (9) ($4t_\lambda\le 1$) exakt äquivalent zu $t_\lambda=0$. Es umfasst sowohl das einzige offene Profil B.6 bei $(m,r)=(10,49)$ als auch das eindeutig kleinste offene Sub-$39/8$-Profil bei $(m,r)=(15,73)$. Nach FP4/FP5 und (A4) erzwingt ein hypothetisches Gegenbeispiel mit $t_\lambda=1$ exakt einen einzigen kollinearen Stabilisatorblock $B\subseteq\Omega$ mit $\delta_B=1$, $b_B\ge 3$ verschiedenen $a$-Fasern, nicht-affinem $b_0|_B$, $M_B^\infty=F^B$, $\tau_{B'}=0$ auf allen $B'\ne B$ und primitivem linken Nullvektor $\rho(z)$ von Grad $0$ oder $1$.
2. **Asymptotische Teilaussage für die allgemeine Steigung $39/8$:**
   > *Existiert eine Konstante $\eta>0$ (für $39/8$ genau $\eta=1/4$ bei $g=d_Y=0$), sodass für jede Folge generisch gerahmter Zerlegungen mit $2\ne 0$, $d_\Omega\ge m/48$ und $(v+g+e+h_*+\nu+d_Y)/d_\Omega\to 0$ (also im reinen $d_\Omega$-Regime mit $L=\Omega(d_\Omega/(v+h_*))\to\infty$ oder Blöcken mit $\delta_B\ge 2$) stets $D_{\rm verl}=d_\Omega+g-t_\lambda\ge \eta d_\Omega$ gilt?*
   Schon jedes feste $\eta>0$ würde eine allgemeine Steigung echt über $606/125$ liefern (Astra-Rangschranke, „offen“); für $39/8$ benötigt man (9') bzw. $D_{\rm verl}\ge \tfrac34 d_\Omega$ bei $g=d_Y=e=h_*=\nu=0$.

**hergeleitet (Prosa) – Reduktion des minimalen Blocks ($b_B=3$) und exakte endliche Entscheidungsrechnung.** Für die atomare Teilaussage bei $(d,d_\Omega,d_Y,g)=(1,1,0,0)$ und kleinstmöglicher Faserzahl $b_B=3$ mit einfachem Träger $|B|=3$ (je eine Stelle pro Faser) sind alle Blockdimensionen eindeutig erzwungen: Aus $\tau_B\ge 1$ folgt $\dim M_B\le 2$, aus $\delta_B=1$ folgt $\dim N_B^\sharp=\dim M_B-1\le 1$, und aus $0\ne Z_B\subseteq N_B^\sharp$ folgt
\[
 \dim N_B^\sharp = 1,\quad
 \dim M_B = 2,\quad
 \tau_B = 1,\quad
 U_B = 0,\quad
 Z_B = N_B^\sharp = F\cdot z_0,\quad
 M_B = \langle z_0, a_1 z_0\rangle.
\]
Dabei verschwindet $z_0$ an keiner der drei Stellen (sonst wäre $b_0|_B$ auf dem Träger von $z_0$ affin in $a_1$, also $b_0 z_0\in M_B$). Wegen $U_B=0$ sind die drei Ausgabematrizen $\gamma_1,\gamma_2,\gamma_3$ auf $B$ linear unabhängig, und für den zweiten Fehler gilt automatisch $W_\lambda|_B=0$ (also $t_{W,B}=0$).

**offen – Konkrete endliche Rechnung zur Entscheidung der atomaren Teilaussage.**
1. *Lokaler 3-Faser-Büscheltest (FP5 Grad 0 und Grad 1) über $\mathbb F_3, \mathbb F_5, \mathbb Q$:* Parametrisiere den 3-Punkt-Block $B=\{1,2,3\}$ in den beiden Normalformen von FP5:
   - *Grad 0:* $\alpha_t=\begin{pmatrix}a_{0,t}&b_{0,t}\\a_{1,t}&b_{1,t}\\0&0\end{pmatrix}$ ($t=1,2,3$) mit $a_{0,t}b_{1,t}-a_{1,t}b_{0,t}\ne 0$, paarweise verschiedenen Verhältnissen $(a_{1,t}+zb_{1,t})/(a_{0,t}+zb_{0,t})$ und nicht-affinem $b_0|_B$;
   - *Grad 1:* $\alpha_t=\begin{pmatrix}0&-\alpha_t\\ \alpha_t&0\\ \beta_t&\gamma_t\end{pmatrix}$ ($t=1,2,3$, nach Normierung $\alpha_t=1$) mit paarweise verschiedenen $(\beta_t,\gamma_t)$ und nicht-affiner Abhängigkeit von $b_0|_B$ im generischen Rahmen $G$.
   Erzwinge auf $B$ das gerichtete Element $f\in\mathcal F_\lambda$ ($Df, Lf\in J_z$), sodass $z_0=D^{-1}(\Delta f)|_B$ nirgends null ist, $c_i J|_B\subseteq M_B=\langle z_0, a_1 z_0\rangle$ für alle $j\in J$ und $K'|_B$ kompatibel mit $U_B=0$ und $g=0$ ($K'=S$) ist.
2. *Vollständiges endliches Eliminationssystem am kleinsten offenen Profil:* Für $(m,r)=(10,49)$ (B.6, $k=19, \dim S=19, \dim Z=11, \dim K''=31, n=4, s=1$) bzw. $(m,r)=(15,73)$ ($k=28, \dim S=28, \dim Z=17, \dim K''=46, n=7, s=4$) entscheidet das folgende endliche polynomielle Gleichungs- und Rangsystem über $\mathbb F_3$, $\mathbb F_5$ oder $\mathbb Q$:
   - Variablen: $(\alpha_t,\beta_t,\gamma_t)_{t=1}^r$ mit $\alpha_1,\alpha_2,\alpha_3$ in FP5-Normalform (Grad 0 oder Grad 1), und $B$ als einziger Block mit $\delta_B=1$;
   - Gleichungen: alle $12m\cdot 3m$ Roh-Brent-Gleichungen $\sum_t \alpha_t\otimes\beta_t\otimes\gamma_t=\langle 3,2,m\rangle$;
   - Rangbedingungen (als Verschwinden bzw. Nichtverschwinden von Minoren über $F_0(z)$, nach Gradabschätzung prüfbar an endlich vielen $z$-Werten): $\operatorname{rk}(\sum_i A_i(z)q_z)=r-3m$ ($g=0$), $\operatorname{rk}\mathcal Q=3m+1+r-3m+\dots$ ($d=1$), $\operatorname{rk}(\mathcal Q|_Y)=\operatorname{rk}(C|_Y)$ ($d_Y=0$), $\dim H_\lambda\ge 1$ und $\operatorname{rk}(\mathcal Q + B_0\Delta\mathcal F_\lambda)=\operatorname{rk}\mathcal Q+1$ ($t_\lambda=1$).
   Im Profil $(10,49)$ lässt sich zusätzlich die in ChatGPT 8, §B.6 verzeichnete kleine Umgebungsstruktur ($n=4, s=1, v=3, \dim H_\lambda=4, \varepsilon_\lambda=2, \nu=1, \omega_\lambda=0$) fixieren, was die Variable $H$ auf eine $4$-dimensionale Basis (mit $V_0=\langle h_0\rangle$ und $h_0 P_1\subseteq H$) festlegt. Ein Nachweis der Unlösbarkeit dieses Systems für Grad 0 und Grad 1 (z. B. über Gröbner-Basis / Buchberger-Elimination an der reduzierten $H$- und $B$-Kopplung über $\mathbb F_3,\mathbb F_5,\mathbb Q$) entscheidet die atomare Teilaussage direkt; umgekehrt liefert jede Lösung ein echtes Gegenbeispiel zu (9).

---

## 6. Exakte Rechnungen (Code und Rohausgabe)

Alle Skripte laufen ohne externe Bibliotheken mit `python3 -I -B`.

### 6.1 Skript 1: Exakte rationale Zertifikate ($\mathbb Q$), Profilabzählung ($\mathbb Z$) und $\mathrm{HK}(3,2,3)$ ($\mathbb Q$)

```python
"""
Skript 1: Exakte rationale Zertifikate (Q), Profilabzaehlung (Z) und
Konstant-Syzygie-Probe an HK(3,2,3) (Q).
Aufruf: python3 -I -B rational_audit_and_profiles.py
"""
from fractions import Fraction as F

print("=== 1. Exakte Pruefung der Elimination (1) -> (7), (8), (9'), d_Om=o(m), d_Om=1 ===")
VNAMES = ("m", "x", "v", "g", "d_Om", "d_Y", "e", "h*", "nu", "t", "1")
eq_7a = [3, -8, 0, 10,  3, 15, 15,  4,  2, -12, 0]
eq_7b = [9, -19, 0, 35, -30, 30, 30, -5, 10, -60, 0]
dim1  = [0, -1, 1,  1,  2,  2,  2,  1,  0,   0, 0]  # = 0
b_4c  = [0,  0, 0, -1, -1,  0,  0,  0,  0,   1, 0]  # t - d_Om - g <= 0
b_g1  = [0,  0,-1,  0,  0,  0,  0, -1,  0,   1, 0]  # t - v - h* <= 0 (bei d_Om = 1)

def comb_vec(*pairs):
    return [sum(c * v[i] for c, v in pairs) for i in range(len(VNAMES))]

def fmt_ineq(vec):
    lhs, rhs = [], []
    for c, name in zip(vec, VNAMES):
        if c > 0: lhs.append(f"{c}*{name}" if name != "1" else f"{c}")
        elif c < 0: rhs.append(f"{-c}*{name}" if name != "1" else f"{-c}")
    return " + ".join(lhs) + " <= " + " + ".join(rhs)

eq_8 = comb_vec((10, eq_7a), (1, eq_7b))
print("(8)  = 10*(7a) + (7b):       ", fmt_ineq(eq_8))
assert eq_8 == [39, -99, 0, 135, 0, 180, 180, 35, 30, -180, 0]

b_9 = [0, 0, 0, -3, -1, -5, 0, 0, 0, 4, 0]
res_9 = comb_vec((1, eq_7a), (3, b_9))
print("(7a) + 3*(9):                ", fmt_ineq(res_9))
assert res_9 == [3, -8, 0, 1, 0, 0, 15, 4, 2, 0, 0]

res_dom_o = comb_vec((1, eq_7a), (12, b_4c), (2, dim1))
print("(7a) + 12*(4c) + 2*DIM1:     ", fmt_ineq(res_dom_o))
assert res_dom_o == [3, -10, 2, 0, -5, 19, 19, 6, 2, 0, 0]
print("  => bei d_Om = o(m): x/m >= 3/10, r/m >= 243/50 =", F(243, 50), f"= {float(F(243,50)):.6f}")

res_dom1 = comb_vec((1, eq_7a), (11, b_4c), (1, b_g1), (1, dim1))
print("d_Om=1: (7a)+11*(4c)+(G1)+DIM1:", fmt_ineq(res_dom1))
assert res_dom1 == [3, -9, 0, 0, -6, 17, 17, 4, 2, 0, 0]
print("  => bei d_Om = 1 exakt: 3m + 17*d_Y + 17*e + 4*h* + 2*nu <= 9x + 6, r >= (73m - 2)/15")
x0, v0, g0, t0 = F(1, 3), F(1, 6), F(1, 6), F(1, 6)
assert x0 == v0 + g0
assert 3 + 10*g0 == 8*x0 + 12*t0
assert 9 + 35*g0 <= 19*x0 + 60*t0
assert 6 + 9*v0 + 5*g0 == 25*x0
print(f"  Scharfer LP-Punkt: x={x0}, v=g=t={v0}, r/m={(24+x0)/5} = {float((24+x0)/5):.6f}")

print("\n=== 2. Exakte Polytopgrenzen im ungedeckten Bereich x <= 3/8 (m = 1) ===")
print("Bei g = 0, x <= 3/8:")
for name, coef, cx in [("d_Y", 15, 2), ("e", 15, 2), ("h*", 4, 1), ("nu", 2, 0), ("D_verl", 12, 0)]:
    print(f"  max({name}/d_Om) = {F(9, coef)},  max({name}/m) = {F(3, 8) / (F(2*coef, 9) + cx)}")
print(f"  min(d_Om/m) bei g = h* = 0 (aus (7b)): {F(15, 8*90)} (= 1/48), max(v/m) = {F(3,8)-F(2,48)} (= 1/3)")

print("\n=== 3. Profilabzaehlung: kritisch r = 5m - 1 (m = 9..12) und Sub-(39/8)-Luecke (m <= 35) ===")
def enum_profiles(m, r):
    x = 5 * r - 24 * m
    k = r - 3 * m
    slack = 25 * x - 6 * m
    if slack < 0: return []
    out = []
    for e in range(min(x // 2, slack // 48) + 1):
        for h in range(min(x - 2*e, (slack - 48*e) // 17) + 1):
            for v in range(min(x - 2*e - h, (slack - 48*e - 17*h) // 9) + 1):
                for g in range(min(x - 2*e - h - v, (slack - 48*e - 17*h - 9*v) // 5) + 1):
                    rem = x - v - g - 2*e - h
                    if rem < 0 or rem % 2: continue
                    d = rem // 2
                    num_5n = 3*m - 3*x + 5*(g+d+e)
                    if num_5n < 0 or num_5n % 5: continue
                    n = num_5n // 5
                    s = n - v
                    if s < 0 or (s >= 1 and v < 2) or (s >= 2 and v < 3) or k - g < 0: continue
                    max_dY = min(d, (slack - 48*e - 17*h - 9*v - 5*g) // 48)
                    for d_Y in range(max_dY + 1):
                        d_Om = d - d_Y
                        if d_Om == 0:
                            if s != 0 or 9*m + 35*g + 30*d + 30*e > 19*x: continue
                        u_max = d_Om + g - d_Y
                        if 3*m + 10*g + 3*d + 15*e + 4*h > 8*x + 12*u_max: continue
                        if 9*m + 35*g + 30*e > 19*x + 30*d + 60*u_max + 5*h: continue
                        t_min = max(0, d_Y + (3*m + 10*g + 3*d + 15*e + 4*h - 8*x + 11) // 12)
                        if t_min > d_Om + g: continue
                        out.append({
                            "m": m, "r": r, "x": x, "n": n, "s": s, "v": v,
                            "g": g, "d": d, "d_Om": d_Om, "d_Y": d_Y, "e": e, "h": h,
                            "t_min": t_min, "t_max": d_Om + g,
                            "dOm0": d_Om == 0, "c161": 2*d_Om + g <= d,
                            "c8d": 8*d_Om + g <= 5*d,
                            "c9p": 12*(d_Om + g - d_Y) <= 3*d + 10*g + 15*e + 4*h,
                            "excl_dOm1_G1": (d_Om == 1 and t_min > v + h),
                        })
    return out

for m in [9, 10, 11, 12]:
    r = 5 * m - 1
    ps = enum_profiles(m, r)
    n0 = sum(p["dOm0"] for p in ps)
    n161 = sum((not p["dOm0"]) and p["c161"] for p in ps)
    n8d = sum((not p["dOm0"]) and (not p["c161"]) and p["c8d"] for p in ps)
    unc = [p for p in ps if (not p["dOm0"]) and (not p["c8d"])]
    unc_9p = [p for p in unc if not p["c9p"]]
    print(f"m={m:2d}, r={r:2d} (x={5*r-24*m}): gesamt={len(ps)}, d_Om=0:{n0}, 2d_Om+g<=d:{n161}, 8d_Om+g<=5d:{n8d}, offen(9):{len(unc)}, offen(9'):{len(unc_9p)}")
    if m <= 11:
        for p in ps:
            tag = "d_Om=0" if p["dOm0"] else ("offen" if not p["c8d"] else "gedeckt")
            print(f"   [{tag:7s}] (v,g,d,e,h*)=({p['v']},{p['g']},{p['d']},{p['e']},{p['h']}), (d_Om,d_Y)=({p['d_Om']},{p['d_Y']}), n={p['n']}, s={p['s']}")

tot_sub = excl_g1 = 0
rem_sub = []
for m in range(1, 36):
    r_min = (606 * m + 124) // 125
    r_max = (39 * m - 1) // 8
    for r in range(r_min, r_max + 1):
        for p in enum_profiles(m, r):
            tot_sub += 1
            if p["excl_dOm1_G1"]:
                excl_g1 += 1
            else:
                rem_sub.append(p)
print(f"Sub-(39/8) fuer m <= 35: gesamt={tot_sub}, ausgeschlossen durch (d_Om=1 => t<=v+h*): {excl_g1}, verbleibend={len(rem_sub)}")
print("Kleinste verbleibende Sub-(39/8)-Profile:")
for p in rem_sub[:6]:
    print(f"  m={p['m']}, r={p['r']} (r/m={F(p['r'],p['m'])}), (v,g,d,e,h*)=({p['v']},{p['g']},{p['d']},{p['e']},{p['h']}), (d_Om,d_Y)=({p['d_Om']},{p['d_Y']}), n={p['n']}, s={p['s']}, t_lam in [{p['t_min']},{p['t_max']}]")

print("\n=== 4. Exakte Probe ueber Q: HK(3,2,3) (r=15) und Konstant-Syzygien ===")
def transform_pair(pair_prods, M_A, idx_i, idx_j):
    det = M_A[0][0]*M_A[1][1] - M_A[0][1]*M_A[1][0]
    M_B = [[M_A[1][1]*det, -M_A[0][1]*det], [-M_A[1][0]*det, M_A[0][0]*det]]
    res = []
    for u4, v4 in pair_prods:
        u6, v6 = [0]*6, [0]*6
        for loc, glob in [(0, idx_i), (1, idx_j)]:
            u6[glob]   += u4[loc]*M_A[0][0] + u4[2+loc]*M_A[0][1]
            u6[3+glob] += u4[loc]*M_A[1][0] + u4[2+loc]*M_A[1][1]
            v6[glob]   += v4[loc]*M_B[0][0] + v4[2+loc]*M_B[1][0]
            v6[3+glob] += v4[loc]*M_B[0][1] + v4[2+loc]*M_B[1][1]
        res.append((u6, v6))
    return res

extra01 = [([1,0,0,1],[0,1,1,0]), ([-1,1,0,0],[1,1,0,0]), ([0,0,1,-1],[0,0,1,1])]
prods = [
    ([1,0,0,0,0,0],[1,0,0,-1,0,0]), ([1,0,0,1,0,0],[0,0,0,1,0,0]),
    ([0,1,0,0,1,0],[0,1,0,0,0,0]),  ([0,0,0,0,1,0],[0,-1,0,0,1,0]),
    ([0,0,1,0,0,0],[0,0,1,0,0,0]),  ([0,0,0,0,0,1],[0,0,0,0,0,1]),
] + transform_pair(extra01, [[1,0],[0,1]], 0, 1) \
  + transform_pair(extra01, [[1,0],[1,-1]], 0, 2) \
  + transform_pair(extra01, [[-1,1],[0,1]], 2, 1)

A_hk = [[prods[t][0][i] for t in range(15)] for i in range(3)]
B_hk = [[prods[t][0][3+i] for t in range(15)] for i in range(3)]
p_hk = [[prods[t][1][j] for t in range(15)] for j in range(3)]
q_hk = [[prods[t][1][3+j] for t in range(15)] for j in range(3)]
for (i1, i2) in [(0, 1), (0, 2), (1, 2)]:
    c0 = [A_hk[i1][t]*q_hk[i2][t] + A_hk[i2][t]*q_hk[i1][t] for t in range(15)]
    c1 = [B_hk[i1][t]*q_hk[i2][t] - A_hk[i1][t]*p_hk[i2][t] + B_hk[i2][t]*q_hk[i1][t] - A_hk[i2][t]*p_hk[i1][t] for t in range(15)]
    c2 = [-B_hk[i1][t]*p_hk[i2][t] - B_hk[i2][t]*p_hk[i1][t] for t in range(15)]
    assert all(x == 0 for x in c0 + c1 + c2)
    v_const = [B_hk[i1][t]*q_hk[i2][t] + B_hk[i2][t]*q_hk[i1][t] for t in range(15)]
    v_z1    = [-B_hk[i1][t]*p_hk[i2][t] - B_hk[i2][t]*p_hk[i1][t] for t in range(15)]
    assert all(x == 0 for x in v_z1)
    nz = [t for t in range(15) if v_const[t] != 0]
    print(f"  HK(3,2,3) Syzygie ({i1},{i2}): exakt z-unabhaengig ueber Q[z], dv/dz = 0, Traeger(v) = {nz}")
```

**Rohausgabe von Skript 1:**

```text
=== 1. Exakte Pruefung der Elimination (1) -> (7), (8), (9'), d_Om=o(m), d_Om=1 ===
(8)  = 10*(7a) + (7b):        39*m + 135*g + 180*d_Y + 180*e + 35*h* + 30*nu <= 99*x + 180*t
(7a) + 3*(9):                 3*m + 1*g + 15*e + 4*h* + 2*nu <= 8*x
(7a) + 12*(4c) + 2*DIM1:      3*m + 2*v + 19*d_Y + 19*e + 6*h* + 2*nu <= 10*x + 5*d_Om
  => bei d_Om = o(m): x/m >= 3/10, r/m >= 243/50 = 243/50 = 4.860000
d_Om=1: (7a)+11*(4c)+(G1)+DIM1: 3*m + 17*d_Y + 17*e + 4*h* + 2*nu <= 9*x + 6*d_Om
  => bei d_Om = 1 exakt: 3m + 17*d_Y + 17*e + 4*h* + 2*nu <= 9x + 6, r >= (73m - 2)/15
  Scharfer LP-Punkt: x=1/3, v=g=t=1/6, r/m=73/15 = 4.866667

=== 2. Exakte Polytopgrenzen im ungedeckten Bereich x <= 3/8 (m = 1) ===
Bei g = 0, x <= 3/8:
  max(d_Y/d_Om) = 3/5,  max(d_Y/m) = 9/128
  max(e/d_Om) = 3/5,  max(e/m) = 9/128
  max(h*/d_Om) = 9/4,  max(h*/m) = 27/136
  max(nu/d_Om) = 9/2,  max(nu/m) = 27/32
  max(D_verl/d_Om) = 3/4,  max(D_verl/m) = 9/64
  min(d_Om/m) bei g = h* = 0 (aus (7b)): 1/48 (= 1/48), max(v/m) = 1/3 (= 1/3)

=== 3. Profilabzaehlung: kritisch r = 5m - 1 (m = 9..12) und Sub-(39/8)-Luecke (m <= 35) ===
m= 9, r=44 (x=4): gesamt=0, d_Om=0:0, 2d_Om+g<=d:0, 8d_Om+g<=5d:0, offen(9):0, offen(9'):0
m=10, r=49 (x=5): gesamt=2, d_Om=0:1, 2d_Om+g<=d:0, 8d_Om+g<=5d:0, offen(9):1, offen(9'):1
   [offen  ] (v,g,d,e,h*)=(3,0,1,0,0), (d_Om,d_Y)=(1,0), n=4, s=1
   [d_Om=0 ] (v,g,d,e,h*)=(3,0,0,0,2), (d_Om,d_Y)=(0,0), n=3, s=0
m=11, r=54 (x=6): gesamt=4, d_Om=0:1, 2d_Om+g<=d:0, 8d_Om+g<=5d:0, offen(9):3, offen(9'):3
   [offen  ] (v,g,d,e,h*)=(3,1,1,0,0), (d_Om,d_Y)=(1,0), n=5, s=2
   [offen  ] (v,g,d,e,h*)=(4,0,1,0,0), (d_Om,d_Y)=(1,0), n=4, s=0
   [offen  ] (v,g,d,e,h*)=(3,0,1,0,1), (d_Om,d_Y)=(1,0), n=4, s=1
   [d_Om=0 ] (v,g,d,e,h*)=(3,0,0,0,3), (d_Om,d_Y)=(0,0), n=3, s=0
m=12, r=59 (x=7): gesamt=9, d_Om=0:1, 2d_Om+g<=d:1, 8d_Om+g<=5d:0, offen(9):7, offen(9'):6
Sub-(39/8) fuer m <= 35: gesamt=86, ausgeschlossen durch (d_Om=1 => t<=v+h*): 8, verbleibend=78
Kleinste verbleibende Sub-(39/8)-Profile:
  m=15, r=73 (r/m=73/15), (v,g,d,e,h*)=(3,0,1,0,0), (d_Om,d_Y)=(1,0), n=7, s=4, t_lam in [1,1]
  m=22, r=107 (r/m=107/22), (v,g,d,e,h*)=(3,0,2,0,0), (d_Om,d_Y)=(2,0), n=11, s=8, t_lam in [2,2]
  m=22, r=107 (r/m=107/22), (v,g,d,e,h*)=(3,2,1,0,0), (d_Om,d_Y)=(1,0), n=12, s=9, t_lam in [3,3]
  m=22, r=107 (r/m=107/22), (v,g,d,e,h*)=(4,1,1,0,0), (d_Om,d_Y)=(1,0), n=11, s=7, t_lam in [2,2]
  m=23, r=112 (r/m=112/23), (v,g,d,e,h*)=(3,1,2,0,0), (d_Om,d_Y)=(2,0), n=12, s=9, t_lam in [2,3]
  m=23, r=112 (r/m=112/23), (v,g,d,e,h*)=(4,0,2,0,0), (d_Om,d_Y)=(2,0), n=11, s=7, t_lam in [1,2]

=== 4. Exakte Probe ueber Q: HK(3,2,3) (r=15) und Konstant-Syzygien ===
  HK(3,2,3) Syzygie (0,1): exakt z-unabhaengig ueber Q[z], dv/dz = 0, Traeger(v) = [6]
  HK(3,2,3) Syzygie (0,2): exakt z-unabhaengig ueber Q[z], dv/dz = 0, Traeger(v) = [9]
  HK(3,2,3) Syzygie (1,2): exakt z-unabhaengig ueber Q[z], dv/dz = 0, Traeger(v) = [12]
```

### 6.2 Skript 2: Echtes Bilinearverfahren mit $t_\lambda = 1$ über $\mathbb F_5 / \mathbb F_{5^4}$, $\mathbb F_{101}$ und $\mathbb F_{1000000007}$

```python
"""
Skript 2: Explizite Bilinearzerlegung fuer <3,2,15> (Laenge r = 151) mit t_lambda = 1 > 0
ueber F_5 (generischer Rahmen in F_{5^4} = F_5[X]/(X^4 + X^2 + 2))
sowie Gegenprobe ueber F_101 und F_1000000007 (inkl. kappa_p, d_C, g_lambda, nu).
Aufruf: python3 -I -B f5_tlam_positive.py
"""
import random

class F5_4:
    __slots__ = ("c",)
    def __init__(self, c):
        self.c = (c % 5, 0, 0, 0) if isinstance(c, int) else (c[0]%5, c[1]%5, c[2]%5, c[3]%5)
    def __bool__(self): return any(self.c)
    def __eq__(self, o): return self.c == o.c
    def __neg__(self): return F5_4((-self.c[0], -self.c[1], -self.c[2], -self.c[3]))
    def __add__(self, o): return F5_4((self.c[0]+o.c[0], self.c[1]+o.c[1], self.c[2]+o.c[2], self.c[3]+o.c[3]))
    def __sub__(self, o): return F5_4((self.c[0]-o.c[0], self.c[1]-o.c[1], self.c[2]-o.c[2], self.c[3]-o.c[3]))
    def __mul__(self, o):
        a, b = self.c, o.c
        res = [0]*7
        for i in range(4):
            if a[i]:
                for j in range(4): res[i+j] += a[i]*b[j]
        for deg in (6, 5, 4):
            coef = res[deg] % 5
            if coef:
                res[deg - 2] = (res[deg - 2] - coef) % 5
                res[deg - 4] = (res[deg - 4] - 2 * coef) % 5
        return F5_4((res[0], res[1], res[2], res[3]))
    def pow(self, e):
        r, b = ONE, self
        while e > 0:
            if e & 1: r = r * b
            b = b * b; e >>= 1
        return r

ZERO, ONE = F5_4(0), F5_4(1)
INV_F54 = {
    (c0,c1,c2,c3): F5_4((c0,c1,c2,c3)).pow(623)
    for c0 in range(5) for c1 in range(5) for c2 in range(5) for c3 in range(5)
    if (c0 or c1 or c2 or c3)
}

def modinv(a, p): return pow(a % p, p - 2, p)

def rref_mod(mat, p):
    if not mat or not mat[0]: return [], []
    rows = [[x % p for x in r] for r in mat]
    nr, nc = len(rows), len(rows[0])
    pivs, r = [], 0
    for c in range(nc):
        piv = next((i for i in range(r, nr) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = modinv(rows[r][c], p)
        rr = [(x * inv) % p for x in rows[r]]
        rows[r] = rr
        for i in range(nr):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [(rows[i][j] - f * rr[j]) % p for j in range(nc)]
        pivs.append(c); r += 1
        if r == nr: break
    return rows[:r], pivs

def nullspace_mod(mat, p):
    rows, pivs = rref_mod(mat, p)
    nc = len(mat[0])
    pset = set(pivs)
    out = []
    for fc in range(nc):
        if fc in pset: continue
        v = [0]*nc; v[fc] = 1
        for i, pc in enumerate(pivs): v[pc] = (-rows[i][fc]) % p
        out.append(v)
    return out

def solve_mod(A, B, p):
    nr, nc, nrhs = len(A), len(A[0]), len(B[0])
    aug = [[A[r][c]%p for c in range(nc)] + [B[r][k]%p for k in range(nrhs)] for r in range(nr)]
    rows, pivs = rref_mod(aug, p)
    for pc in pivs:
        if pc >= nc: return None
    X = [[0]*nrhs for _ in range(nc)]
    for i, pc in enumerate(pivs):
        for k in range(nrhs): X[pc][k] = rows[i][nc + k]
    return X

def rref_f54(mat):
    if not mat or not mat[0]: return [], []
    rows = [list(r) for r in mat]
    nr, nc = len(rows), len(rows[0])
    pivs, r = [], 0
    for c in range(nc):
        piv = next((i for i in range(r, nr) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = INV_F54[rows[r][c].c]
        rr = [x * inv for x in rows[r]]
        rows[r] = rr
        for i in range(nr):
            if i != r and rows[i][c]:
                f = rows[i][c]
                rows[i] = [rows[i][j] - f * rr[j] for j in range(nc)]
        pivs.append(c); r += 1
        if r == nr: break
    return rows[:r], pivs

def nullspace_f54(mat):
    rows, pivs = rref_f54(mat)
    nc = len(mat[0])
    pset = set(pivs)
    out = []
    for fc in range(nc):
        if fc in pset: continue
        v = [ZERO]*nc; v[fc] = ONE
        for i, pc in enumerate(pivs): v[pc] = -rows[i][fc]
        out.append(v)
    return out

def check_brent_mod(m, alphas, betas, gammas, p):
    r = len(alphas)
    for i in range(3):
        for l1 in range(2):
            for l2 in range(2):
                for j in range(m):
                    acc = [[0]*m for _ in range(3)]
                    for t in range(r):
                        ab = (alphas[t][i][l1] * betas[t][l2][j]) % p
                        if ab:
                            gt = gammas[t]
                            for i2 in range(3):
                                for j2 in range(m):
                                    if gt[i2][j2]:
                                        acc[i2][j2] = (acc[i2][j2] + ab * gt[i2][j2]) % p
                    for i2 in range(3):
                        for j2 in range(m):
                            if acc[i2][j2] != (1 if (l1 == l2 and i == i2 and j == j2) else 0):
                                return False
    return True

def build_alg(p, seed=1, s=37):
    rng = random.Random(seed)
    B_alphas, B_betas_6, seen = [], [], set()
    while len(B_alphas) < s:
        a0, b0, a1, b1 = [rng.randrange(1, p) for _ in range(4)]
        if (a0*b1 - a1*b0) % p == 0: continue
        inv0 = modinv(a0, p)
        key = ((b0*inv0)%p, (a1*inv0)%p, (b1*inv0)%p)
        if key in seen: continue
        seen.add(key)
        u, w, pf0, pf1 = [rng.randrange(1, p) for _ in range(4)]
        al = [[a0, b0], [a1, b1], [0, 0]]
        be = [[0]*6 for _ in range(2)]
        for ii, pf in [(0, pf0), (1, pf1)]:
            Ai, Bi = al[ii][0], al[ii][1]
            be[0][ii]   = pf % p
            be[1][ii]   = (Ai * u) % p
            be[0][ii+3] = (-Bi * w) % p
            be[1][ii+3] = (pf + Ai * w + Bi * u) % p
        B_alphas.append(al); B_betas_6.append(be)

    cols_4 = [0, 1, 3, 4]
    M_B, RHS_B = [], []
    for i in range(2):
        for l1 in range(2):
            for l2 in range(2):
                for idx_c, j in enumerate(cols_4):
                    M_B.append([(B_alphas[t][i][l1] * B_betas_6[t][l2][j]) % p for t in range(s)])
                    RHS_B.append([1 if (l1 == l2 and k == i*4 + idx_c) else 0 for k in range(8)])
    ns_MB = nullspace_mod(M_B, p)
    X_B = solve_mod(M_B, RHS_B, p)
    assert X_B is not None
    m_sb = len(ns_MB)
    m_tot = 6 + m_sb

    r_comp = 60
    C_alphas, C_betas_6 = [], []
    for t in range(r_comp):
        if t < 15:
            while True:
                a = [[rng.randrange(0, p) for _ in range(2)] for _ in range(3)]
                if len(rref_mod(a, p)[1]) == 2: break
        else:
            while True:
                v = [rng.randrange(0, p) for _ in range(3)]
                wv = [rng.randrange(0, p) for _ in range(2)]
                if any(v) and any(wv):
                    a = [[(v[i]*wv[l])%p for l in range(2)] for i in range(3)]
                    break
        u, w = rng.randrange(1, p), rng.randrange(1, p)
        pf = [rng.randrange(0, p) for _ in range(3)]
        b = [[0]*6 for _ in range(2)]
        for i in range(3):
            Ai, Bi = a[i][0], a[i][1]
            b[0][i]   = pf[i] % p
            b[1][i]   = (Ai * u) % p
            b[0][i+3] = (-Bi * w) % p
            b[1][i+3] = (pf[i] + Ai * w + Bi * u) % p
        C_alphas.append(a); C_betas_6.append(b)

    M_C, RHS_C = [], []
    for i in range(3):
        for l1 in range(2):
            for l2 in range(2):
                for j in range(6):
                    M_C.append([(C_alphas[t][i][l1] * C_betas_6[t][l2][j]) % p for t in range(r_comp)])
                    RHS_C.append([1 if (l1 == l2 and not (i in (0,1) and j in cols_4) and k == i*6 + j) else 0 for k in range(18)])
    X_C = solve_mod(M_C, RHS_C, p)
    assert X_C is not None

    alphas, betas, gammas = [], [], []
    for t in range(s):
        alphas.append(B_alphas[t])
        betas.append([[B_betas_6[t][l][j] if j < 6 else 0 for j in range(m_tot)] for l in range(2)])
        ng = [[0]*m_tot for _ in range(3)]
        for i in range(2):
            for idx_c, j in enumerate(cols_4): ng[i][j] = X_B[t][i*4 + idx_c]
        for k in range(m_sb):
            ng[0][6 + k] = ns_MB[k][t]; ng[1][6 + k] = ns_MB[k][t]
        gammas.append(ng)
    for t in range(r_comp):
        alphas.append(C_alphas[t])
        betas.append([[C_betas_6[t][l][j] if j < 6 else 0 for j in range(m_tot)] for l in range(2)])
        gammas.append([[X_C[t][i*6 + j] if j < 6 else 0 for j in range(m_tot)] for i in range(3)])
    for i in range(3):
        for j in range(m_sb):
            for l in range(2):
                alphas.append([[1 if (ii==i and ll==l) else 0 for ll in range(2)] for ii in range(3)])
                betas.append([[1 if (ll==l and jj==6+j) else 0 for jj in range(m_tot)] for ll in range(2)])
                gammas.append([[1 if (ii==i and jj==6+j) else 0 for jj in range(m_tot)] for ii in range(3)])
    assert check_brent_mod(m_tot, alphas, betas, gammas, p)
    return m_tot, alphas, betas, gammas

# --- Teil A: Exakte Messung ueber F_5 (Rahmen in F_{5^4}) ---
m5, A5, B5, G5 = build_alg(5, seed=1, s=37)
r5 = len(A5)
rng = random.Random(101)
def rand_f54(): return F5_4((rng.randrange(5), rng.randrange(5), rng.randrange(5), rng.randrange(5)))
z5, T5 = F5_4((0, 1, 0, 0)), F5_4((1, 2, 1, 3))
while True:
    Gf = [[rand_f54() for _ in range(3)] for _ in range(3)]
    if len(rref_f54(Gf)[1]) != 3: continue
    tA = [[[sum((Gf[i][k]*F5_4(A5[t][k][l]) for k in range(3)), ZERO) for l in range(2)] for i in range(3)] for t in range(r5)]
    D5 = [tA[t][0][0] + z5*tA[t][0][1] for t in range(r5)]
    if all(bool(x) for x in D5): break
aug = [Gf[i] + [ONE if i==j else ZERO for j in range(3)] for i in range(3)]
aug_r, _ = rref_f54(aug)
Gf_inv = [row[3:] for row in aug_r]
tG = [[[sum((Gf_inv[k][i]*F5_4(G5[t][k][j]) for k in range(3)), ZERO) for j in range(m5)] for i in range(3)] for t in range(r5)]

Om5 = [t for t in range(r5) if len(rref_mod(A5[t], 5)[1]) == 2]
Y5  = [t for t in range(r5) if len(rref_mod(A5[t], 5)[1]) == 1]
Af = [[tA[t][i][0] for t in range(r5)] for i in range(3)]
Bf = [[tA[t][i][1] for t in range(r5)] for i in range(3)]
Azf = [[Af[i][t] + z5*Bf[i][t] for t in range(r5)] for i in range(3)]
Dinv = [INV_F54[x.c] for x in Azf[0]]
af = [[Azf[i][t]*Dinv[t] for t in range(r5)] for i in range(3)]
bf = [[Bf[i][t]*Dinv[t] for t in range(r5)] for i in range(3)]
cf = [[bf[i][t] - af[i][t]*bf[0][t] for t in range(r5)] for i in range(3)]
ellf = [af[1][t] + T5*af[2][t] for t in range(r5)]
clamf = [cf[1][t] + T5*cf[2][t] for t in range(r5)]
Alamf = [Af[1][t] + T5*Af[2][t] for t in range(r5)]
Blamf = [Bf[1][t] + T5*Bf[2][t] for t in range(r5)]
Deltaf = [Af[0][t]*Blamf[t] - Alamf[t]*Bf[0][t] for t in range(r5)]

fib_Om = {}
for t in Om5:
    k_ = (af[1][t].c, af[2][t].c)
    assert fib_Om.setdefault(k_, bf[0][t].c) == bf[0][t].c
assert set(fib_Om).isdisjoint({(af[1][t].c, af[2][t].c) for t in Y5})

Wout = [[tG[t][i][j] for t in range(r5)] for i in range(3) for j in range(m5)]
Cf = nullspace_f54(Wout)
k5 = len(Cf)
Qf, _ = rref_f54([[Azf[i][t]*c[t] for t in range(r5)] for i in range(3) for c in Cf])
dim_Kpp5 = len(Qf)
pcol = [[F5_4(B5[t][0][j]) for t in range(r5)] for j in range(m5)]
qcol = [[F5_4(B5[t][1][j]) for t in range(r5)] for j in range(m5)]
qzcol = [[qcol[j][t] - z5*pcol[j][t] for t in range(r5)] for j in range(m5)]
DSf, _ = rref_f54([[Azf[i][t]*qzcol[j][t] for t in range(r5)] for i in range(3) for j in range(m5)])
dim_S5 = len(DSf)
g5 = k5 - dim_S5
dim_Z5 = 3*m5 - dim_S5
d5 = dim_Kpp5 - (k5 + dim_Z5)
d_Y5 = len(rref_f54([[q[t] for t in Y5] for q in Qf])[1]) - len(rref_f54([[c[t] for t in Y5] for c in Cf])[1])
d_Om5 = d5 - d_Y5
tau5 = len(rref_f54(Qf + [[ONE if t==om else ZERO for t in range(r5)] for om in Om5])[1]) - dim_Kpp5

syz_m = [[Azf[i][t]*qzcol[j][t] for i in range(3) for j in range(m5)] for t in range(r5)]
syz_ns = nullspace_f54(syz_m)
assert len(syz_ns) == dim_Z5
Z_raw = []
for sv in syz_ns:
    v = [ZERO]*r5
    for i in range(3):
        for j in range(m5):
            if sv[i*m5+j]: v = [v[t] + sv[i*m5+j]*Bf[i][t]*qzcol[j][t] for t in range(r5)]
    Z_raw.append(v)
t_all5 = len(rref_f54(Qf + [[Bf[0][t]*v[t] for t in range(r5)] for v in Z_raw])[1]) - dim_Kpp5

dom_m = [[ellf[t]*qzcol[j][t] for j in range(m5)] + [-qzcol[j][t] for j in range(m5)] for t in range(r5)]
dom_ns = nullspace_f54(dom_m)
raw_img, sc_img, ul_list = [], [], []
for vec in dom_ns:
    h, pih, pilh = [ZERO]*r5, [ZERO]*r5, [ZERO]*r5
    for j in range(m5):
        if vec[j]:
            h = [h[t] + vec[j]*qzcol[j][t] for t in range(r5)]
            pih = [pih[t] + vec[j]*pcol[j][t] for t in range(r5)]
        if vec[m5+j]:
            pilh = [pilh[t] + vec[m5+j]*pcol[j][t] for t in range(r5)]
    ul = [pilh[t] - ellf[t]*pih[t] + clamf[t]*h[t] for t in range(r5)]
    ul_list.append(ul)
    sc_img.append([Azf[0][t]*Azf[0][t]*bf[0][t]*ul[t] for t in range(r5)])
    raw_img.append([Bf[0][t]*Deltaf[t]*h[t]*Dinv[t] for t in range(r5)])
t_lam5_raw = len(rref_f54(Qf + raw_img)[1]) - dim_Kpp5
t_lam5_sc  = len(rref_f54(Qf + sc_img)[1]) - dim_Kpp5
assert t_lam5_raw == t_lam5_sc
eps5 = len(rref_f54(ul_list)[1])
nu5 = len(rref_f54([[v[t] for t in Y5] for v in ul_list])[1])

print("=== Teil A: Exakte Bilinearzerlegung ueber F_5 (Rahmen in F_{5^4}) ===")
print(f"m={m5}, r={r5}, |Omega|={len(Om5)} ({len(fib_Om)} Fasern), |Y|={len(Y5)}, FE geprueft")
print(f"k={k5}, dim_S={dim_S5}, dim_Z={dim_Z5}, dim_K''={dim_Kpp5}, g={g5}, d={d5}, d_Om={d_Om5}, d_Y={d_Y5}, tau={tau5}")
print(f"dim H_lam={len(dom_ns)}, eps_lam={eps5}, nu={nu5}, t_all={t_all5}, t_lam(roh (6))={t_lam5_raw}, t_lam(skaliert)={t_lam5_sc}")
print(f"8*d_Om + g = {8*d_Om5 + g5} > 5*d = {5*d5} | (9): 4*(t_lam - d_Y) = {4*(t_lam5_raw - d_Y5)} <= d + 3*g = {d5 + 3*g5}")

print("\n=== Teil B: Gegenprobe ueber F_101 und F_1000000007 (mit d_C, g_lam, kappa_p) ===")
for p in [101, 1000000007]:
    m, al, be, ga = build_alg(p, seed=2026, s=37)
    r = len(al)
    rng2 = random.Random(19)
    while True:
        G = [[rng2.randrange(1, p) for _ in range(3)] for _ in range(3)]
        if len(rref_mod(G, p)[1]) == 3: break
    Gi = solve_mod(G, [[1 if i==j else 0 for j in range(3)] for i in range(3)], p)
    tA = [[[sum(G[i][k]*al[t][k][l] for k in range(3))%p for l in range(2)] for i in range(3)] for t in range(r)]
    tG = [[[sum(Gi[k][i]*ga[t][k][j] for k in range(3))%p for j in range(m)] for i in range(3)] for t in range(r)]
    z, T = rng2.randrange(2, p), rng2.randrange(2, p)
    Om = [t for t in range(r) if len(rref_mod(al[t], p)[1]) == 2]
    Y  = [t for t in range(r) if len(rref_mod(al[t], p)[1]) == 1]
    A = [[tA[t][i][0] for t in range(r)] for i in range(3)]
    B = [[tA[t][i][1] for t in range(r)] for i in range(3)]
    Az = [[(A[i][t] + z*B[i][t])%p for t in range(r)] for i in range(3)]
    D = Az[0]; assert all(D)
    Di = [modinv(x, p) for x in D]
    a_ = [[(Az[i][t]*Di[t])%p for t in range(r)] for i in range(3)]
    b_ = [[(B[i][t]*Di[t])%p for t in range(r)] for i in range(3)]
    ell = [(a_[1][t] + T*a_[2][t])%p for t in range(r)]
    Al = [(A[1][t] + T*A[2][t])%p for t in range(r)]
    Bl = [(B[1][t] + T*B[2][t])%p for t in range(r)]
    Del = [(A[0][t]*Bl[t] - Al[t]*B[0][t])%p for t in range(r)]
    Wout = [[tG[t][i][j] for t in range(r)] for i in range(3) for j in range(m)]
    Cb = nullspace_mod(Wout, p); k = len(Cb)
    Qb, _ = rref_mod([[(Az[i][t]*c[t])%p for t in range(r)] for i in range(3) for c in Cb], p)
    dim_Kpp = len(Qb)
    pc = [[be[t][0][j] for t in range(r)] for j in range(m)]
    qc = [[be[t][1][j] for t in range(r)] for j in range(m)]
    qzc = [[(qc[j][t] - z*pc[j][t])%p for t in range(r)] for j in range(m)]
    DSb, _ = rref_mod([[(Az[i][t]*qzc[j][t])%p for t in range(r)] for i in range(3) for j in range(m)], p)
    dim_S = len(DSb); g = k - dim_S; dim_Z = 3*m - dim_S; d = dim_Kpp - k - dim_Z
    d_Y = len(rref_mod([[q[t] for t in Y] for q in Qb], p)[1]) - len(rref_mod([[c[t] for t in Y] for c in Cb], p)[1])
    d_Om = d - d_Y
    tau = len(rref_mod(Qb + [[1 if t==om else 0 for t in range(r)] for om in Om], p)[1]) - dim_Kpp
    syz_m = [[(Az[i][t]*qzc[j][t])%p for i in range(3) for j in range(m)] for t in range(r)]
    syz_ns = nullspace_mod(syz_m, p)
    Z_raw = []
    for sv in syz_ns:
        v = [0]*r
        for i in range(3):
            for j in range(m):
                if sv[i*m+j]: v = [(v[t] + sv[i*m+j]*B[i][t]*qzc[j][t])%p for t in range(r)]
        Z_raw.append(v)
    t_all = len(rref_mod(Qb + [[(B[0][t]*v[t])%p for t in range(r)] for v in Z_raw], p)[1]) - dim_Kpp
    DC_DZ, _ = rref_mod([[(D[t]*c[t])%p for t in range(r)] for c in Cb] + [[(D[t]*v[t])%p for t in range(r)] for v in Z_raw], p)
    Del01 = [(A[0][t]*B[1][t] - A[1][t]*B[0][t])%p for t in range(r)]
    Del02 = [(A[0][t]*B[2][t] - A[2][t]*B[0][t])%p for t in range(r)]
    d_C = len(rref_mod(DC_DZ + [[(D_ij[t]*qzc[j][t])%p for t in range(r)] for D_ij in (Del01, Del02) for j in range(m)], p)[1]) - len(DC_DZ)
    dom_m = [[(ell[t]*qzc[j][t])%p for j in range(m)] + [(-qzc[j][t])%p for j in range(m)] for t in range(r)]
    dom_ns = nullspace_mod(dom_m, p)
    raw_img, Dkap = [], []
    for vec in dom_ns:
        h, pih = [0]*r, [0]*r
        for j in range(m):
            if vec[j]:
                h = [(h[t] + vec[j]*qzc[j][t])%p for t in range(r)]
                pih = [(pih[t] + vec[j]*pc[j][t])%p for t in range(r)]
        raw_img.append([(B[0][t]*Del[t]*h[t]*Di[t])%p for t in range(r)])
        Dkap.append([(D[t]*pih[t] - B[0][t]*h[t])%p for t in range(r)])
    t_lam = len(rref_mod(Qb + raw_img, p)[1]) - dim_Kpp
    g_lam = len(rref_mod(DSb + Dkap, p)[1]) - dim_S
    T0_g = []
    for i in range(3):
        for j in range(i+1, 3):
            Dij = [(A[i][t]*B[j][t] - A[j][t]*B[i][t])%p for t in range(r)]
            for col in pc + qc: T0_g.append([(Dij[t]*col[t])%p for t in Om])
    T0b, _ = rref_mod(T0_g, p)
    annT0 = nullspace_mod(T0b, p)
    Mz = [[(ar[idx]*Az[i][Om[idx]])%p for idx in range(len(Om))] for i in range(3) for ar in annT0]
    M0 = [[(ar[idx]*A[i][Om[idx]])%p for idx in range(len(Om))] for i in range(3) for ar in annT0]
    M1 = [[(ar[idx]*B[i][Om[idx]])%p for idx in range(len(Om))] for i in range(3) for ar in annT0]
    Lp, Lc = nullspace_mod(Mz, p), nullspace_mod(M0 + M1, p)
    kappa_p = len(Lp) - len(Lc)
    print(f"F_{p}: m={m}, r={r}, g={g}, g_lam={g_lam}, d={d} (d_Om={d_Om}, d_Y={d_Y}), d_C={d_C}, tau={tau}, t_all={t_all}, t_lam={t_lam}, kappa_p={kappa_p} (dim Lp={len(Lp)}, dim Lc={len(Lc)})")
```

**Rohausgabe von Skript 2:**

```text
=== Teil A: Exakte Bilinearzerlegung ueber F_5 (Rahmen in F_{5^4}) ===
m=15, r=151, |Omega|=52 (52 Fasern), |Y|=99, FE geprueft
k=106, dim_S=42, dim_Z=3, dim_K''=141, g=64, d=32, d_Om=23, d_Y=9, tau=1
dim H_lam=1, eps_lam=1, nu=1, t_all=1, t_lam(roh (6))=1, t_lam(skaliert)=1
8*d_Om + g = 248 > 5*d = 160 | (9): 4*(t_lam - d_Y) = -32 <= d + 3*g = 224

=== Teil B: Gegenprobe ueber F_101 und F_1000000007 (mit d_C, g_lam, kappa_p) ===
F_101: m=15, r=151, g=64, g_lam=1, d=32 (d_Om=23, d_Y=9), d_C=9, tau=1, t_all=1, t_lam=1, kappa_p=1 (dim Lp=16, dim Lc=15)
F_1000000007: m=15, r=151, g=64, g_lam=1, d=32 (d_Om=23, d_Y=9), d_C=9, tau=1, t_all=1, t_lam=1, kappa_p=1 (dim Lp=16, dim Lc=15)
```

---

## 7. Bilanz

### Erreicht

- **Unabhängige Prüfung von Astra 3:** Die Roh-Brent-Herleitung von T7, (2), (3), (4a), (4c), der Identifikation (6) (samt $\Delta\operatorname{im}p_\beta,\Delta J_z\subseteq\mathcal Q$) und der Elimination zu (7), (8), $93/19$ ($d_\Omega=0$), der $L$-Ungleichung sowie den beiden hinreichenden Bedingungen $2d_\Omega+g\le d$ und $8d_\Omega+g\le 5d$ wurde Schritt für Schritt nachgerechnet und (für den linearen Teil) exakt über $\mathbb Q$ bestätigt.
- **Neue unbedingte Stratum-Schranken ohne Geradenhypothese:**
  - $d_\Omega=1$-Stratum: exakt $3m+17d_Y+17e+4h_*+2\nu\le 9x+6$, also $r\ge (73m-2)/15$ (**$73/15\approx 4{,}8667$**; schließt bereits $8$ der $86$ Sub-$39/8$-Profile für $m\le 35$ unbedingt aus).
  - $d_\Omega=o(m)$-Stratum: exakt $3m+2v+19d_Y+19e+6h_*+2\nu\le 10x+5d_\Omega$ (asymptotisch **$243/50=4{,}86$**).
  - Abgeschwächte hinreichende Bedingung (9') für $39/8$.
- **Strukturelle Klärungen:** Charakteristikfreies Verschwinden von $B_0\cdot\bmod\mathcal Q$ auf $z$-konstanten Syzygien (A3), $M_\Omega^\infty$-Trennung des $g$-Anteils (A4) und explizite Formel $B_0 v\equiv u_2(\gamma v)\pmod{\mathcal Q_B}$ für die Rahmenabhängigkeit im Grad-1-Fall von FP5.
- **Erstes echtes Bilinearverfahren mit $t_\lambda=1>0$:** Explizite, über $\mathbb F_5$ ($\mathbb F_{5^4}$), $\mathbb F_{101}$ und $\mathbb F_{1000000007}$ geprüfte Zerlegung für $\langle 3,2,15\rangle$ ($r=151$) im ungedeckten Bereich $8d_\Omega+g>5d$, mit scharfem $\kappa_p=t_{\rm all}=t_\lambda=\tau=1$.
- **Exakte Profilkartierung:** Vollständige Abzählung für $r=5m-1$ ($m=9,\dots,12$) und die Sub-$39/8$-Lücke ($m\le 35$) samt exakten Polytopgrenzen und Identifikation des eindeutig kleinsten offenen Sub-$39/8$-Profils $(15,73)$.

### Offen

- **Rangschranke (9) im Allgemeinen** und damit eine neue unbedingte Steigung über $606/125$ hinaus.
- **Atomare Teilaussage:** Ob bei $(d,d_\Omega,d_Y,g)=(1,1,0,0)$ und $2\ne 0$ stets $t_\lambda=0$ gilt (insbesondere für B.6 bei $(10,49)$ und $(15,73)$).
- **Asymptotischer Kern:** Kontrolle von $D_{\rm verl}=d_\Omega+g-t_\lambda$ im reinen $d_\Omega$-Regime ($d_\Omega\ge m/48$, $d_Y/d_\Omega<3/5$, $e/d_\Omega<3/5$) bei beliebig vielen beitragenden Geraden oder Blöcken mit $\delta_B\ge 2$.
- **Messung von $t_W$ bei $t_\lambda>0$:** In unserem $t_\lambda=1$-Beispiel ist $\dim H_\lambda=\varepsilon_\lambda=1$, also $\ker(u_\lambda|_{H_\lambda})=0$ und trivial $t_W=0$. Ein echtes Bilinearverfahren mit $\dim H_\lambda\ge 2$, $t_\lambda\ge 1$ und $\ker(u_\lambda|_{H_\lambda})\ne 0$ (zum Test von ChatGPT 8, §C.3: $t_W\le\alpha t_\lambda$) bleibt offen.

### Was eine Gegenlesung braucht

- Unabhängige Prüfung (durch eine andere Modellfamilie als Gemini) der Herleitung von (A1) und (A2) – insbesondere des Übergangs $d_\Omega=1 \Rightarrow L\le 1 \Rightarrow t_\lambda\le v+h_*$ über D1a und (G1) ohne Zusatzannahme an $g$ oder $d_Y$.
- Gegenlesung der $M_\Omega^\infty$-Zerlegung (A4) und des Konstant-Syzygien-Lemmas (A3) sowie der Grad-1-Formel $B_0 v\equiv u_2(\gamma v)\pmod{\mathcal Q_B}$.
- Nachlauf der beiden Skripte (Skript 1 über $\mathbb Q/\mathbb Z$ und Skript 2 über $\mathbb F_5/\mathbb F_{5^4}$ sowie $\mathbb F_{101},\mathbb F_{1000000007}$) und unabhängige Kontrolle der vollständigen Brent-Prüfung im $t_\lambda=1$-Beispiel.
- Prüfung der Minimalblock-Reduktion ($b_B=3 \Rightarrow U_B=0,\ M_B=\langle z_0,a_1z_0\rangle$) und der darauf aufgebauten endlichen Entscheidungsrechnung für $(d,d_\Omega,d_Y,g)=(1,1,0,0)$.
