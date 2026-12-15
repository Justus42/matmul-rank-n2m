Außerhalb der Stufen, ungeprüft, kein Status.

# Antigravity-Lesung — Teil 9 (G21: von 14 auf sechs)

- **Lesestand (`main`):** `127e4ea3b1c06f5a97aa0b94537d14dc80e5cc74`
- **Gelesene Quelle:** `erkundung/n2n/chatgpt-4210-rest14.md` §§0–3
- **Geprüfte Aussage:** Über jedem Körper (Charakteristik 2 eingeschlossen) fallen 8 der 14 Restprofile vollständig, und bei $(5, 9, 13, 1, 3)$ fällt zusätzlich der Zweig $\gamma = 1$.

## Urteil

**trägt**

## Erste Lücke

keine

## Präzisierungen

1. **Reine Erzeugung von $R^c$ in (PURE) (§2.1):** Der Beweis vermeidet die unbewiesene Konstanz einzelner Punktklassensummanden $R_I^\vee$ sauber, indem er jeden Summanden in den konstanten Schnitt $R^c \cap (p_I \otimes Y^*) = p_I \otimes U_I$ (mit konstantem $U_I \subseteq Y_k^*$) einschließt; aus $\sum_I \dim R_I^\vee = \dim D^\vee = 8 + l = \dim R^c$ folgt $R^c = \sum_I (p_I \otimes U_I)$.
2. **Schnittkette und Drei-Geraden-Argument in (KT)/(EQ-KT) (§§2.3–2.4):** Im vollständigen bipartiten Graphen $K_{2,2}$ der vier vollen Basisrichtungen lässt sich jeder Dreierverband $\{U_i, U_j, U_k\}$ als gekreuzter Pfad der Länge 2 anordnen und mit dem vierten Kern fortsetzen, wobei jeder Schritt über die Teilraumungleichung $\dim(A / (A \cap U')) \le \dim(U / (U \cap U')) \le d$ höchstens $d$ kostet; im Gleichheitsfall $b = 3d$ sichern die unendlich vielen vollen konstanten Richtungen in $X_i$ (über $k = \overline{K}$) drei verschiedene generische Geraden in $S_i$ und damit $E_{L''} = E_L \cap E_{L'}$, also $R^c \cap (S_i \otimes Y^*) = S_i \otimes E_i$.
3. **Offene Menge $\mathcal O$ und Dominanz in (RATIO) (§2.5):** Die für (GEN-OUT) benötigte nichtleere Zariski-offene Menge $\mathcal O \subset \mathrm{Gr}(2, X)$ wird explizit durch $V \cap X_1 = V \cap X_2 = 0$, $V \not\subseteq \ker p_j$ ($1 \le j \le 7$) und $V \cap (\ker p_1 \cap \ker p_2) = 0$ beschrieben; über dem unendlichen Körper $F = k(z)$ existiert daher ein festes $w \in \ker a$ mit $p_j(w) \ne 0$ für alle $j$, sodass die Faser $\mathcal O_w = \{v \in X_F : a(v) \ne 0,\ \langle w, v \rangle \in \mathcal O\}$ nichtleer Zariski-offen ist und ganz $X_F$ aufspannt — die lineare Bilddimension $\le 2$ folgt somit unmittelbar ohne zusätzliche Körpererweiterung.
4. **Gemeinsame rechte Faser in (ALL-SAT)/(FIB) (§3.2):** Da $(L_1 \oplus L_2) \otimes E_{L_1, L_2}$ konstant und in $R_z$ enthalten ist, liegt der Raum in $R^c$; Schneiden mit $L_i \otimes Y^*$ ergibt $R^c \cap (L_i \otimes Y^*) = L_i \otimes E_{L_1, L_2}$ ($i = 1, 2$), was die Unabhängigkeit von $E_{L_1, L_2} = E_*$ von beiden Geraden und damit $R_{\mathrm{st}} \subseteq X^* \otimes E_*$ erzwingt.
5. **Charakteristik 2 und Relativität zu Eingängen und Filter:** Alle Beweisschritte sind vollständig charakteristikfrei (keine Division durch $2$, kein Ableitungs-Konstanztest); das Ergebnis gilt relativ zu den in §1 benannten Eingängen sowie zur Ausgangsliste der 14 Restprofile aus dem bisherigen Profilfilter.
