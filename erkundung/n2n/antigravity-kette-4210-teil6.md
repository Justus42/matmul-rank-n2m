Außerhalb der Stufen, ungeprüft, kein Status.

# Antigravity-Lesung — Teil 6 (G18: Yang-Schlupf 1)

- **Lesestand (`main`):** `127e4ea3b1c06f5a97aa0b94537d14dc80e5cc74`
- **Gelesene Quelle:** `erkundung/n2n/chatgpt-4210-schlupf-eins.md` §§0–3 (§3.1 / Teil 4 als gegeben)
- **Geprüfte Aussage:** Bei $\upsilon = 1$ bleiben über jedem Körper (Charakteristik 2 eingeschlossen) nur $\Delta = 1$ mit $(\rho, l, h, \delta, s) = (7, 11, 16, 0, 3)$ oder $(7, 12, 17, 0, 3)$.

## Urteil

**trägt**

## Erste Lücke

keine

## Präzisierungen

1. **Unabhängigkeit vom alten 238er-Filter und von $D_0 = 0$:** Die Reduktion auf $(7, 11, 16, 0, 3)$ und $(7, 12, 17, 0, 3)$ benötigt nicht den vollständigen ganzzahligen Filter aus §5 (und damit auch nicht $D_0 = 0$), sondern folgt bereits allein aus den vier Grundungleichungen (ST) zusammen mit (PZ) und §3.5: (ST) erzwingt $\rho \le 7$, bei $\rho = 7$ direkt $\delta = 0, s = 3, l \in \{11, 12\}$, und bei $\rho = 6$ wegen $l \le 5\rho - 20 = 10$ nur $l = 10$ (in §3.5 ohne Rückgriff auf $\delta, s$ ausgeschlossen) sowie $l \in \{8, 9\}$ mit $\delta = 0, s = 4$.
2. **Rangvariation (VAR) über $F(t)$:** Da $F = k(z)$ unendlich ist, stimmt der maximale Rang von $[M_z(v, -) \mid M_z(v' + t x, -)]$ über $F(t)$ mit dem Maximum über $F$ ($\le \rho + 10$) überein; die Auswertung von $S(t)/t = D' - t C'(I_q + t A')^{-1} B'$ bei $t = 0$ erfolgt im lokalen Ring $F[t]_{(t)}$ und gilt über jedem Körper.
3. **Transport von $D_Z(v)$ bzw. $D_V(v)$ bei verschwindenden linken Zeilen:** Die Kommutationsidentität $a_t(x) b_t(E_y w) = a_t(w) b_t(E_y x)$ in §3.2 und §3.3 gilt koordinatenweise auch für Indizes $t$ mit $a_t|_Z \equiv 0$ (bzw. $a_t|_V \equiv 0$), weil dort beide Seiten identisch null sind; für die übrigen Indizes ist $a_t(v) \ne 0$ bei generischer Wahl von $v$.
4. **Randfälle beim Rang-eins-Pencil in Fall 2b (§3.5):** Im Beweis der Konstanz von $F \gamma_z$ sind auch die Randfälle $B_t = 0$ oder $J_t = 0$ miterfasst, da dann $b_t(z)$ bis auf einen Skalar eine konstante Rang-eins-Matrix in $Z^* \otimes F \gamma_z$ wäre und $F \gamma_z$ sofort konstant erzwänge.
5. **Charakteristik 2 und Eingänge:** Alle Argumente (einschließlich Lemma 2.1, (FR-lokal), dem Hilfslemma bei $q = 5$ mit Auswertung an $w_1, w_2, w_1 + w_2$ sowie der Konstruktion $T = I_Z \otimes T_D$) sind vollständig charakteristikfrei; das Urteil gilt relativ zu den übernommenen Eingängen ((B4), (SN), (ST), (SB) und dem hier als gegeben vorausgesetzten §3.1 / Teil 4).
