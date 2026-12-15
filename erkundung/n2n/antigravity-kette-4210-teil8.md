Außerhalb der Stufen, ungeprüft, kein Status.

# Antigravity-Lesung — Teil 8 (G20: Yang-Schlupf 2)

- **Lesestand (`main`):** `127e4ea3b1c06f5a97aa0b94537d14dc80e5cc74`
- **Gelesene Quelle:** `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` §§0–3 (linearer Kneser-Satz, Mirandola–Zémor, arXiv:1501.06419, Thm. 3.3 als gegeben)
- **Geprüfte Aussage:** Bei $\upsilon = 2$ gelten über jedem Körper (Charakteristik 2 eingeschlossen) $\Delta = 2$ und $\eta_1 = \eta_2 = 0$; 10 der 24 Profile fallen, und genau die 14 angegebenen Profile verbleiben mit den genannten möglichen Werten von $\gamma$.

## Urteil

**trägt**

## Erste Lücke

keine

## Präzisierungen

1. **Voraussetzungen der Kneser-Blockzerlegung (§3.3):** Wegen $\dim H^\vee = 10 + l \ge 13$ und $\Delta \le 2$ gilt $\dim D^\vee \ge 11 > 0$; auf dem gemeinsamen Träger $\Omega$ von $D^\vee$ und $T = A D^\vee$ gilt daher für jeden Stabilizer-Block $I$ sowohl $D_I \ne 0$ als auch $1_I \in A_I \ne 0$ ($\dim A_I \ge 1$), sodass Mirandola–Zémor Theorem 3.3 anwendbar ist und die vier Budgetalternativen für $\sum_I (\dim A_I - 1) \le \gamma \le 2$ erschöpfend sind.
2. **Transport der Hüllenkerne über $k[z]$ (§3.2):** Der Übergang $E_y^+ w \in N_w^+$ ist zirkelfrei und exakt: Für konstante $x, w \in Z_k$ und konstantes $y \in N_{v,k}^+$ ist der Tensor $\tau = x \otimes E_y^+ w - w \otimes E_y^+ x$ konstant, sodass das Verschwinden von $(a_t(z)|_Z \otimes b_t(z))(\tau)$ in $k[z]$ das Verschwinden aller drei Koeffizientenformen auf $\tau$ erzwingt und damit $\tau \in (R_Z^+)^\perp = \mathcal L_Z^+$ liefert.
3. **Gradreduktion in (ENV) (§3.4):** Dass der Hüllenzuwachs auf der Scheibe $\epsilon \le d_Z \le d = \Delta - \gamma$ statt $2 d_Z$ erfüllt, beruht entscheidend darauf, dass jede der $d$ ergänzenden Originalzeilen auf $Z$ links statisch (oder null) ist: Durch Kürzen des linken linearen Skalars entsteht der lineare Erzeuger $p_j \otimes (B_{t_j} + z J_{t_j})$ mit nur zwei konstanten Koeffizientenvektoren.
4. **Dreiraumblock und Scheibenbau im $k^4$ (§3.4):** Bei einem konstanten Block mit $\dim V_{I,z} = 3$ genügt tatsächlich jede Zweierscheibe $Z \supset S_I^\perp$, da dann $\dim(S_I|_Z) \le 2 - 1 = 1$ gilt und alle Blockzeilen auf $Z$ statisch werden; ebenso sind sämtliche Paare von höchstens zwei Budget-1-Bedingungen im $k^4$ (zwei Hyperebenen, Hyperebene + Ebene, zwei Ebenen) elementar über $k$ lösbar.
5. **Charakteristik 2, Zählkontrolle und Eingänge:** Alle Argumente (Konstanztest über unabhängige Transzendente $z, w$, (RH), (RP links), statisches Restriktionslemma, (RH-X)) sind vollständig charakteristikfrei und meiden jede Ableitung als Konstanzkriterium; die Profilreduktion (10 ausgeschlossen, 14 verbleibend, $\gamma = 2$ leer, $\gamma = 1$ nur $(5,9,13,1,3)$ und $(6,12,16,1,2)$) wurde rechnerisch verifiziert. Das Urteil gilt relativ zu den in §1 genannten Eingängen und Mirandola–Zémor Theorem 3.3.
