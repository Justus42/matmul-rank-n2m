Außerhalb der Stufen, ungeprüft, kein Status.

# Teil 2 — G8: Filterbedingungen in Länge 62 §2

- **Lesestand:** `main`, Commit `127e4ea3b1c06f5a97aa0b94537d14dc80e5cc74`
- **Gelesene Abschnitte:** `erkundung/n2n/chatgpt-laenge-6m2-m10.md` §§1–2

## Urteil

**trägt**

## Erste Lücke

keine.

## Präzisierungen

1. **Herleitung von (B+).** Da der gemeinsame Kern von $f_1,f_2,f_3$ auf $U=Y/D$ null ist und $Z_2=Z_3=0$ gilt, ist $(B_2,B_3):N/D\to T_2\times T_3\subseteq T^2$ injektiv; dies liefert $\dim T_2+\dim T_3\ge j$ und $j\le 2\delta$, somit $\dim(T_2\cap T_3)=\dim T_2+\dim T_3-\delta\ge j-\delta$. Einsetzen von $\dim(T_2\cap T_3)\ge\max(0,j-\delta)$ in die Defektbilanz $2\rho-\delta-q=\sum_{i=2}^3(\rho-\dim T_i-\dim R_i)+\dim(T_2\cap T_3)+\dim(R_2\cap R_3)$ gibt $q\le 2\rho-\delta-\max(0,j-\delta)=2\rho-\max(\delta,j)$, also $l=\rho+q\le 3\rho-\max(\delta,j)$. Wegen $T_2\cap T_3\subseteq\ker C_2\cap\ker C_3=K_C$ folgt zugleich $\dim K_C\ge\max(0,j-\delta)$, also $t=\rho-\dim K_C\le\rho-\max(0,j-\delta)$. Alle Schritte sind rein lineare Algebra und gelten in jeder Charakteristik.
2. **Existenz zweier generischer Kombinationen bei der Bildgeradeninvarianz.** Bei $\delta=1$ folgt aus (Line) zunächst $T\subseteq K_C$, also $\operatorname{rk}(C_i)\le\rho-1$ für alle Kombinationen $\alpha C_2+\beta C_3$; die Annahme $q\ge 2\rho-3$ erzwingt wegen $q\le\operatorname{rk}(C_2)+\operatorname{rk}(C_3)$, dass mindestens ein $C_i$ Rang $\rho-1$ hat. Die beiden Bedingungen $\operatorname{rk}(\alpha C_2+\beta C_3)=\rho-1$ (Nichtverschwinden eines $(\rho-1)$-Minors) und $\alpha B_2+\beta B_3\ne 0$ (äquivalent zu $\operatorname{im}(\alpha B_2+\beta B_3)=T$, da $\dim T=1$) schließen auf $\mathbb{P}^1(F)$ höchstens $(\rho-1)+1=\rho$ Richtungen aus. Da $F=K(z)$ über jedem Grundkörper $K$ (auch endlichen und solchen der Charakteristik $2$) unendlich ist, existieren zwei $F$-linear unabhängige Paare $(\alpha_2,\beta_2),(\alpha_3,\beta_3)\in F^2$, die beide Bedingungen erfüllen.
3. **Invarianz unter dem Basiswechsel in $\operatorname{span}_F(x_2,x_3)$.** Der invertierbare $F$-lineare Basiswechsel $(x_2,x_3)\mapsto(\tilde x_2,\tilde x_3)$ lässt $x_0$ und $x_1$ und damit $f_1,I,N,D,P,Q',T,K_C,M_*$ sowie den Rückkehrspann $U_*=G_1(D)+G_2(D)+G_3(D)$ unverändert; wegen der $F$-Bilinearität von $f_x G_w=f_w G_x$ bleibt auch die Kopplung $\tilde f_i\tilde G_j=\tilde f_j\tilde G_i$ erhalten, und (MP) gilt für jede $F$-Linearkombination von $f_2,f_3$, also insbesondere $\tilde C_i\tilde A_i\tilde B_i=0$ für $i=2,3$.
4. **Invarianz von $T$ und Kopplungsschluss.** Mit $\ker\tilde C_i=T$ und $\operatorname{im}\tilde B_i=T$ folgt aus $\tilde C_i\tilde A_i\tilde B_i=0$ direkt $\tilde A_i(T)\subseteq T$, also $M_*=(N/D)\oplus T$, $\tilde f_i(M_*)\subseteq f_1(T)$ für $i=1,2,3$ und $f_1^{-1}(f_1(T))=M_*$. Die Kopplung liefert $\tilde f_i(G_1(D))=f_1(\tilde G_i(D))\subseteq I$ für $i=2,3$, somit $G_1(D)\subseteq M_*$, und dann $f_1(\tilde G_i(D))=\tilde f_i(G_1(D))\subseteq \tilde f_i(M_*)\subseteq f_1(T)$, somit $\tilde G_i(D)\subseteq M_*$. Insgesamt $U_*\subseteq M_*$, also $5\le p_*\le\dim M_*=j+1\le 2\delta+1=3$, Widerspruch (für $j=1$ und $j=2$ gleichermaßen, ohne Charakteristikvoraussetzung).
5. **Randfall $\rho=1$.** Selbst ohne die globale Untergrenze $\rho\ge 3$ bleibt die Implikation $\delta=1\land s\ge 2\Rightarrow q\le 2\rho-4$ gültig, weil für $\rho=1$ automatisch $C_2=C_3=0$ ($\operatorname{rk} C_i=0=\rho-1$), $K_C=T=P$ und $M_*=U$ gilt und der Beweis denselben Widerspruch $5\le p_*\le j+1\le 3$ liefert (der Fall tritt also gar nicht auf).
