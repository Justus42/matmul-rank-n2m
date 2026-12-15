Außerhalb der Stufen, ungeprüft, kein Status.

# Antigravity-Lesung — Teil 7 (G19: die beiden $\rho = 7$-Profile)

- **Lesestand (`main`):** `127e4ea3b1c06f5a97aa0b94537d14dc80e5cc74`
- **Gelesene Quelle:** `erkundung/n2n/chatgpt-4210-rho7.md` §§0–3
- **Geprüfte Aussage:** Beide $\rho = 7$-Restprofile $(7, 11, 16, 0, 3)$ und $(7, 12, 17, 0, 3)$ bei $\Delta = 1$ fallen über jedem Körper (Charakteristik 2 eingeschlossen).

## Urteil

**trägt**

## Erste Lücke

keine

## Präzisierungen

1. **Injektivität von $M^c(v, -)$ und $D^c(v) \subseteq N_v$ für alle $v \in Z_F \setminus \{0\}$ (§2.2, §3.4):** Obwohl $R^c \subseteq R_z$ (also $(R^c)^\perp \supseteq \mathcal L_z$) gilt, folgt die Injektivität von $M^c(v, -)$ für jedes $v \in Z_F \setminus \{0\}$ exakt aus $R^c|_{Z \otimes Y} = R_z|_{Z \otimes Y}$ (Z2) zusammen mit (SN): Da $v \otimes y \in Z_F \otimes Y_F$ liegt, gilt $v \otimes y \in (R^c)^\perp \iff v \otimes y \in \mathcal L_z \iff y = 0$; derselbe Schluss zeigt $D^c(v) \subseteq N_v$ und sichert die Unabhängigkeit der ersten zehn Spalten bei der Ausdehnung in §3.4.
2. **Lemma (RP) in beliebiger Charakteristik (§2.1):** Die Konstanz der Koeffizienten $\alpha_i \in k$ wird rein über fehlende endliche Pole im algebraisch abgeschlossenen $k$ und die $k$-Unabhängigkeit der führenden Koeffizienten bewiesen, ohne Ableitung oder Division durch die Charakteristik; die Existenz von $T$ folgt aus der $F$-Unabhängigkeit von $\{\tilde f_i\} \cup \{c_j\}$, und $\dot q_t \in J_c$ aus der Konstanz von $J_c$.
3. **Koszul-Schranke (K-B) ohne Nennerannahme (§3.1):** Die Abschätzung $\operatorname{rk} H_v \le h$ aus $\dim C = 30 + h$ und $\dim C_0 = 30$ stützt sich für $v \in Z \setminus \{0\}$ allein auf die Injektivität von $M_z(v, -)$ aus (SN) und benötigt keine Division durch $a_t(v)$; die Identifikation $(L_v / I)^* = R_z \cap (Z^\perp \otimes Y^*) = G_z$ liefert exakt $\operatorname{rk}(\Pi|_{\operatorname{im} H_v}) = \dim B_z = b$.
4. **Saubere Trennung von $K_v$ und $\mathcal L_z$ in §3.6:** Auf allen Zeilen mit $a_t|_Z \ne 0$ erzwingt (OUT) ($r_t(z) \in R^c$) die Relation (Rcv) und damit $(\dot a b)(\zeta)_t = 0$ für ganz $K_v = \ker T_v$, ohne dass $\zeta \in \mathcal L_z$ angenommen werden müsste; auf den übrigen Zeilen $a_t|_Z = 0$ faktorisiert $(\dot a b)(\zeta)_t$ wegen (IN) und $\dot a_t \in S = Z^\perp$ über $K_v \to X_F / Z_F$ (Dimension 2), im Widerspruch zur Injektivität von $(\dot a b)$ nach (B4) und $\dim K_v \ge 6$.
5. **Charakteristik 2 und Eingänge:** Alle Schritte (einschließlich (EXT), Rang-eins-Pencil-Lemma in §3.5 und (OUT)/(FACT2) in §3.6) sind vollständig charakteristikfrei; das Urteil gilt relativ zu den in §1 übernommenen Eingängen ((B4), (SN), Fallklassifikation 2a/2b mit konstanter zweidimensionaler Ausnahmeebene $S$ in Fall 2b, (Z2) mit $q \in \{5, 6\}$, freie Scheibenrückkehr (FR-V) sowie $\dim C = 30 + h$).
