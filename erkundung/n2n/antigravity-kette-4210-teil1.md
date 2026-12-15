Außerhalb der Stufen, ungeprüft, kein Status.

# Teil 1 — G7: Büschelblockform und (Line)

- **Lesestand:** `main`, Commit `127e4ea3b1c06f5a97aa0b94537d14dc80e5cc74`
- **Gelesene Abschnitte:** `erkundung/n2n/chatgpt-n4-beweisfassung.md` §4.1 und `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` §4.1 (Lemma 2)

## Urteil

**trägt**

## Erste Lücke

keine (unter der im Abschnitt ausdrücklich vorausgesetzten Unendlichkeit von $F$, die in der Tensorrangkette über jedem Grundkörper durch vorherigen Grundkörperwechsel in eine unendliche Erweiterung gleicher Charakteristik, etwa $F_0 \hookrightarrow F_0(x)$ oder $\overline{F_0}$, gerechtfertigt ist).

## Präzisierungen

1. **Endliche Körper benötigen den vorherigen Grundkörperwechsel.** Der Beweis von (MP) in §4.1 nutzt wesentlich „Da $F$ unendlich ist“, um vom Verschwinden aller $(\rho+1)$-Minoren von $f_1+\lambda g$ auf $F$ auf deren identisches Verschwinden in $F[\lambda]$ (und damit $\operatorname{rk}_{F(\lambda)}(f_1+\lambda g)\le\rho$) zu schließen. Ohne vorherige Erweiterung auf einen unendlichen Körper ist die reine Büschelaussage über endlichen Körpern falsch: Schon über $\mathbb{F}_2$ mit $\rho=2$, $f_1=\operatorname{diag}(1,1,0)$ und $f_2=f_3$ mit $A=\operatorname{diag}(1,0)$, $B=(0,1)^T$, $C=(0,1)$, $Z=0$ gilt $\operatorname{rk}(f_1+\lambda g)\le 2$ für alle $\lambda\in\mathbb{F}_2$, aber $CB=1\ne 0$ und $T\not\subseteq K_C$ (also fallen sowohl (MP) als auch (Line)); analog liefert $A$ mit Eigenwertmenge $\supseteq\mathbb{F}_q^\times$ und $Z=1$ für jedes $\mathbb{F}_q$ mit $\rho\ge q-1$ ein Gegenbeispiel zu $Z_g=0$. Für Tensorrang-Untergrenzen ist dies harmlos, weil $R_{F_0}\ge R_{F_0(x)}$ den Übergang zu einem unendlichen Körper gleicher Charakteristik vor der Wahl der maximalrangigen Scheibe $f_1$ erlaubt.
2. **Charakteristik 2 bei der Schurkomplement-Entwicklung.** Die Invertierbarkeit von $1_P+\lambda A_g$ über $F(\lambda)$ und $F[[\lambda]]$ folgt aus $\det(1_P+\lambda A_g)\equiv 1\pmod{\lambda}$ und der geometrischen Reihe $(1_P+\lambda A_g)^{-1}=\sum_{k\ge 0}(-\lambda)^k A_g^k$ ohne jede Division durch ganze Zahlen oder Ableitungen. Die Blockeliminations-Identität liefert $\operatorname{rk}_{F(\lambda)}(f_1+\lambda g)=\rho+\operatorname{rk}_{F(\lambda)}(S(\lambda))\le\rho$, also $S(\lambda)=0$ in $F[[\lambda]]$, woraus $Z_g=0$, $C_gB_g=0$, $C_gA_gB_g=0$ (und allgemein $C_gA_g^kB_g=0$ für alle $k\ge 0$) in jeder Charakteristik folgen.
3. **Charakteristik 2 bei (MPmix) und Lemma 2.** Aus $C_gB_g=0$ für $g=f_2$, $g=f_3$ und $g=f_2+f_3$ ergibt sich $(C_2+C_3)(B_2+B_3)-C_2B_2-C_3B_3=C_2B_3+C_3B_2=0$ ohne Division durch $2$. Im Beweis von Lemma 2 folgt bei $\delta=\dim T=1$ im Fall $B_2,B_3\ne 0$ direkt $\operatorname{im}B_2=\operatorname{im}B_3=T$, also $C_2(T)=C_3(T)=0$; im Fall $B_2\ne 0, B_3=0$ folgt $C_2(T)=0$ aus $C_2B_2=0$ und $C_3(T)=0$ aus $C_3B_2=-C_2B_3=0$ (symmetrisch für $B_2=0, B_3\ne 0$). Damit gilt $T\subseteq K_C$ und $t=\rho-\dim K_C\le\rho-1$ charakteristikunabhängig und ohne Nutzung von $j\in\{1,2\}$.
4. **Defektbilanz (Def) und Injektivität auf $N_U$.** Aus $Z_i=0$ folgen exakt $f_i(N_U)=T_i\subseteq I\simeq P$, $q=\dim(R_2+R_3)$ und $M=N_U\oplus K_C$ (also $t=\dim(U/M)=\rho-\dim K_C$), sowie aus $C_iB_i=0$ die Nichtnegativität $\epsilon_i=\rho-b_i^{\mathrm{rk}}-c_i^{\mathrm{rk}}=\dim(\ker C_i/T_i)\ge 0$ und die Identität $2\rho-\delta-q=\epsilon_2+\epsilon_3+e_T+e_R$. Ebenso folgt die Injektivität von $(B_2,B_3):N_U\to T^2$ unmittelbar aus $Z_2=Z_3=0$ und $\ker f_1\cap\ker f_2\cap\ker f_3=0$.
