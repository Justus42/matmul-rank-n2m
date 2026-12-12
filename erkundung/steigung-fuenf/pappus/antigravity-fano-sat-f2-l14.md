Außerhalb der Stufen, ungeprüft, kein Status.

> Abgelegt vom Begleitchat. Quelle: Antigravity (Gemini 4 Neon), Lauf vom 12.12.2026 am Commit fd67cc27. Die Skripte und Zeugen (`sat_cegar3.py`, `search_model2_d16.py`, `check_*.py`, `model1_gf2_e2_ell14_best1_orbits.json`) liegen nur im Scratch-Verzeichnis von Antigravity, nicht im Repo; die Links unten zeigen dorthin. Die Befehlszeilen der Sitzung sind weggelassen.


# GF(2)-Fano-Suche per SAT: Kein Kern mit $e = 2$, $\ell = 14$, $x = \sigma = 0$

**Ergebnis (gerechnet, 12.12.2026).** Kein Treffer über $\mathbb{F}_2$ auf den 7 Punkten der Fano-Ebene mit $e = 2$, $\ell = 14$, $x = \sigma = 0$; daher kein Tensor-JSON für $\langle 3, 2, 13 \rangle$ mit 64 Produkten erzeugt.

- **Gewichtserzeugte G2-Klasse (Modell 1, $N_c = \mathrm{rowspace}(A|_{\Omega_c})$ mit $A \in \mathbb{F}_2^{2 \times 14}$):** **vollständig abgedeckt und als unerfüllbar (UNSAT) nachgewiesen**, unabhängig bestätigt durch zwei SAT-Solver (**CaDiCaL 1.9.5** und **Glucose 4.2**) in reiner Vollenumeration ohne CEGAR-Schnitte. Der bestmögliche Abstand in dieser Klasse ist exakt $(x, \sigma_{\text{actual}}) = (1, 1)$ ($\dim U = 38$ statt $39$), realisiert von genau **3 Isomorphie-Orbits** (588 symmetriegebrochene Lösungen), die alle (H) auf allen $2^{14}$ Teilmengen bestehen.
- **Allgemeinere fächererzeugte Kerne (Modell 2, $N_c \supsetneq M|_{\Omega_c}$ mit $\Delta = D - D^0$ zusätzlichen lokalen Fächerrelationen):**
  - **$\Delta = 1$ ($D^0 = 16$):** **vollständig abgedeckt — UNSAT** (bestätigt durch CaDiCaL 1.9.5 und Glucose 4.2).
  - **$\Delta = 2$ ($D^0 = 15$, ohne Nullgewichtsterme und ohne doppelte $(t, w)$-Paare):** **vollständig abgedeckt — kein Kern mit $x^0 = 0$**.
  - **Nicht abgedeckt:** allgemeine fächererzeugte Kerne mit $\Delta \ge 2$ samt Nullgewichtstermen ($k_0 \ge 1$) oder durch lokale Zusatzrelationen getrennten $(t, w)$-Duplikaten, $\Delta \ge 3$ ($D^0 \le 14$), nicht fächererzeugte Relationen ($N \supsetneq N_F$) sowie allgemeine bilineare Verfahren außerhalb des Kernansatzes.

Keine Repo-Änderung (`git status` sauber); sämtliche Skripte und Zeugen liegen im Scratch-Verzeichnis.

---

## 1. Lesestand

Repo `Justus42/matmul-rank-n2m`, Commit `fd67cc27d9eff6e5d9a80b0ebfb75924311fabbb` (nur lesend). Gelesen unter `erkundung/steigung-fuenf/pappus/`:
- [chatgpt-g2-klein.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/chatgpt-g2-klein.md)
- [chatgpt-pappus-g2-ausnahmechar.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/chatgpt-pappus-g2-ausnahmechar.md) (§4)
- [chatgpt-g2-core-gf2-best1.json](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/chatgpt-g2-core-gf2-best1.json) (alle Kenngrößen `[29, 35, 4, 67, 10, 1, 0]` und alle 11 Einträge von `local` exakt nachgerechnet)
- Ergänzend zur exakten Definition von $N_c, \tilde{N}_c, M, \tilde{M}$, Satz 7 und dem Ergänzungsschema: [chatgpt-pappus-g2.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/chatgpt-pappus-g2.md), [fable-dichte.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md) (§1), [fable-pappus-mechanismus.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-pappus-mechanismus.md) (§§1–4), [chatgpt-fano-g1-f2.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/chatgpt-fano-g1-f2.md), [chatgpt-pappus-m7.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/chatgpt-pappus-m7.md), [begleitchat-pruefung-json.py](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/begleitchat-pruefung-json.py).

---

## 2. Exakte SAT-Kodierung der lokalen Rangbedingungen (Modell 1)

Bei $e = 2$, $\ell = 14$, $x = \sigma = 0$ erzwingt Satz 7:
$$D = \ell + \frac{3e}{2} = 17, \quad \tilde{D} = 2D = 34, \quad \tilde{e} = 3e = 6, \quad m = 2\ell - D + e = 13.$$

In **Modell 1** ist $N_c = \mathrm{rowspace}(A|_{\Omega_c})$ für eine Gewichtsmatrix $A \in \mathbb{F}_2^{2 \times 14}$ vom Rang 2 auf den 42 geordneten kollinearen Fano-Tripeln $(a, b, a \oplus b)$ ($a, b \in \mathbb{F}_2^3 \setminus \{0\}$, $a \ne b$). Jeder Term trägt eine Gewichtsspalte $w_t \in \mathbb{F}_2^2$.

### Verlustfreie Reduktionen für $e = 2, \ell = 14, D = 17, x = \sigma = 0$

1. **Keine Nullspalte ($w_t \ne (0,0)$):** Streichen eines Nullgewichtsterms liefert $|\Omega'| = 13$, $D(\Omega') = 17$, $e(\Omega') = 2$, im Widerspruch zu (H): $2 \cdot 17 = 34 > 2 \cdot 13 + 3 \cdot 2 = 32$. Damit bleiben nur die 3 Nichtnullgewichte $w \in \{(1,0), (0,1), (1,1)\}$.
2. **Theorem 1 (keine identischen Paare $(t, w)$):** Zwei Terme $t_1, t_2$ mit gleichem Tripel und gleichem Gewicht haben in jedem $N_c$ identische Koeffizienten und dieselbe Gerade $\eta$; $\lambda_{t_1} = \lambda_{t_2} \in \{(1,1,0), (1,0,1)\}$ (sonst 0) liefert zwei unabhängige Schlupfformen in $U^\perp$, Widerspruch zu $\sigma = x = 0$. Der gesamte Raum ist daher durch **126 Boolesche Variablen** $x_{t, w}$ ($42 \times 3$) vollständig parametrisiert.
3. **Theorem 2 (höchstens 2 Gewichte je Tripel):** Trägt dasselbe Tripel alle drei Gewichte $(1,0), (0,1), (1,1)$ ($t_1, t_2, t_3$), gilt $n_{t_1} + n_{t_2} + n_{t_3} = 0 \pmod 2$ für jedes $n \in N_c$; $\lambda_{t_1} = \lambda_{t_2} = \lambda_{t_3} \in \{(1,1,0), (1,0,1)\}$ (sonst 0) liefert erneut $\dim U^\perp \ge 2$.
4. **Exakte lokale Bedingung $\dim \tilde{N}_c = 2 r_c$:** An jedem der 21 gefärbten Punkte $c = (i, p)$ liegen 3 Fano-Geraden $L \in \{0,1,2\}$ (mit je 2 orientierten Tripeln) und 3 Gewichte $w \in \{0,1,2\}$. Sei $b_{c,L,w} \in \{0,1\}$ die Belegung der Zelle $(L,w)$:
   - Für $r_c = 1$ (genau ein Gewicht belegt): $\dim \tilde{N}_c = 2 \iff$ mindestens 2 der 3 Geraden sind belegt.
   - Für $r_c = 2$ (mindestens zwei Gewichte belegt): $\dim \tilde{N}_c = \mathrm{rk}_{\mathbb{F}_2}\{u_L v_w^T : b_{c,L,w} = 1\} = 4 \iff$ für jede der **15** von null verschiedenen Matrizen $M \in \mathbb{F}_2^{2 \times 2}$ existiert eine belegte Zelle $(L,w)$ mit $u_L^T M v_w = 1$ (exakt 15 Klauseln je gefärbtem Punkt).
5. **Einzelgewichts-(H)-Bedingung:** Für $C = S_w$ ($k_w = |S_w| \ge 1$) gilt $D(\Omega \setminus S_w) = 17 - p_w$ ($p_w = \sum_c u_{c,w}$) und $e(\Omega \setminus S_w) \le 1$; (H) ergibt exakt $p_w \ge k_w + 2$.
6. **Theorem 3 (kein Gewicht-1-Vektor $e_t \in \tilde{M}$):** Für $x = 0$ gilt $\tilde{M} = A * G$. Kein $f_{z_0, z_1} \in A * G$ hat Hamming-Gewicht 1 auf $\Omega$ für $D \ge 16$ (sowohl analytisch bewiesen als auch ohne Symmetriebrechung direkt per SAT auf beiden $GL(3,2) \times GL(2,2)$-Orbits von $(z_0, z_1) \ne (0,0)$ als `SAT=False` verifiziert). Die Bedingung $e_t \notin \tilde{N}_{c_0} \cap \tilde{N}_{c_1} \cap \tilde{N}_{c_2}$ ist direkt exakt in SAT kodiert.
7. **Verlustfreie Symmetriebrechung:** $D_0 \ge D_1 \ge D_2$ ($S_3$-Farbpermutation) und $k_0 \ge k_1 \ge k_2$ ($GL(2,2)$-Gewichtspermutation), kodiert über einen exakt bidirektionalen unären Zähler ([`build_exact_unary_counter`](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/sat_cegar3.py#L196-L234), erschöpfend für $n=1\dots 7$ auf allen $2^n$ Eingaben unit-getestet).

---

## 3. Positivkontrollen und Suchergebnisse

### Positivkontrollen (Nachweis, dass die Kodierung gültige $x = \sigma = 0$-Kerne findet)
- **F1-Test ($\ell = 17, D = 20$):** Der bekannte F1-Kern aus [fable-dichte.md](file:///home/antigravity/Justus42/matmul-rank-n2m/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md) §5 erfüllt **sämtliche** SAT-Klauseln (inkl. Theoreme 1–3 und $p_w \ge k_w + 2$): `True`.
- **End-to-End-Fund ($\ell = 17, D = 20$):** [sat_cegar3.py](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/sat_cegar3.py) findet für $(\ell = 17, D = 20)$ ab Kaltstart in **2,74 s** (114 CEGAR-Iterationen) selbstständig einen Treffer mit `(ell, D, Dtilde, e, etilde, x, sigma_formal) = (17, 20, 40, 2, 6, 0, 0)`.

### Hauptläufe für das Ziel ($\ell = 14, e = 2, x = \sigma = 0$)

| Klasse | SAT-Kodierung / Skript | Solver | Ergebnis | Zeit |
|---|---|---|---|---:|
| **Modell 1** ($\Delta = 0$, $D = 17$) | CEGAR-SAT ([sat_cegar3.py](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/sat_cegar3.py)) | CaDiCaL 1.9.5 | **UNSAT** (294 Iter., $\min x = 1$) | 37,48 s |
| **Modell 1** ($\Delta = 0$, $D = 17$) | Reine Vollenumeration, **ohne CEGAR** | CaDiCaL 1.9.5 | **exakt 588 Modelle**, alle $(e,\tilde{e},x)=(2,7,1)$ | 20,97 s |
| **Modell 1** ($\Delta = 0$, $D = 17$) | Reine Vollenumeration, **ohne CEGAR** ([check_model2_d15.py](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/check_model2_d15.py)) | Glucose 4.2 | **exakt 588 Modelle**, alle $(e,\tilde{e},x)=(2,7,1)$ | 70,37 s |
| Theorem-3-Verifikation ($D = 17, 16, 15$) | Direkter SAT-Test beider $(z_0,z_1)$-Orbits, ohne Symmetriebrechung | CaDiCaL 1.9.5 | **UNSAT** auf allen 6 Instanzen | < 2 s je |
| **Modell 2, $\Delta = 1$** ($D^0 = 16$) | Exakte Reduktion Satz 4 + Satz 5 ([search_model2_d16.py](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/search_model2_d16.py)) | CaDiCaL 1.9.5 | **rein UNSAT** (0 Iter.) | 21,55 s |
| **Modell 2, $\Delta = 1$** ($D^0 = 16$) | Unabhängige Gegenprüfung | Glucose 4.2 | **rein UNSAT** (0 Iter.) | 43,21 s |
| **Modell 2, $\Delta = 2$** ($D^0 = 15$, $k_0=0$, versch. $(t,w)$, ohne Thm. 2) | Exakte Reduktion Satz 4 ([check_delta2_and_orbits.py](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/check_delta2_and_orbits.py)) | CaDiCaL 1.9.5 | **UNSAT** (1142 CEGAR-Iter., null $x^0=0$-Kerne) | 38,96 s |

### Klassifikation der 588 Modell-1-Lösungen (bester Abstand $x = 1$)
Alle 588 symmetriegebrochenen Modelle von Modell 1 zerfallen unter $GL(3,2) \times S_3 \times S_3$ in **genau 3 Orbits** (Größen 168, 336, 84 in der symmetriegebrochenen Menge), gespeichert in [model1_gf2_e2_ell14_best1_orbits.json](file:///home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/c73c85e2-06d7-47bc-a021-012deddf8561/scratch/model1_gf2_e2_ell14_best1_orbits.json):
- Profil durchgehend $(k_0, k_1, k_2) = (6, 4, 4)$, $(D_0, D_1, D_2) = (6, 6, 5)$, 10 verschiedene Fano-Tripel (davon 4 doppelt belegt mit den Gewichten $(0,1)$ und $(1,1)$).
- Direkte Quotientenprüfung (`block()`): durchgehend $m = 13$, $D_{\text{actual}} = 17$, $e_{\text{actual}} = 2$, Farbränge $P = (8, 8, 9)$, $\dim W = 25$, $\dim U = 38$ (Rangdefekt 1 gegenüber 39), $\sigma_{\text{actual}} = 1$, minimaler rechter Termrang $2$.
- Vollständige (H)-Prüfung aller $2^{14} = 16384$ Teilmengen: bestanden für alle 3 Orbits (`H_min_slack = 0`).

---

## 4. Reduktion auf Modell 2 (allgemeine lokale Fächerräume) und exakte Abdeckungsgrenze

Für einen beliebigen fächererzeugten Kern $(\Omega, \{N_c\})$ mit $e = \dim M = 2$, $\ell = 14$, $D = 17$, $x = \sigma = 0$ gilt (Reduktion in Abschnitt 3):
- **Satz 4:** Ersetzt man jedes $N_c$ durch $N_c^0 := M|_{\Omega_c} \subseteq N_c$ (Weglassen aller $\Delta = D - D^0$ lokalen Zusatzrelationen), so bleibt $M^0 = M$ ($e^0 = 2$), wegen $2(\dim N_c^0 + \Delta_c) = \dim \tilde{N}_c \le \dim \tilde{N}_c^0 + 2\Delta_c$ folgt $\dim \tilde{N}_c^0 = 2 \dim N_c^0$ für jedes $c$, und $6 = \dim(M * G) \le \dim \tilde{M}^0 \le \dim \tilde{M} = 6$ liefert **$x^0 = 0$**.
- **Satz 5:** Nimmt ein Term $t_0$ höchstens in einer Farbe an Fächerrelationen teil, liefert $\lambda_{t_0}$ (0 in dieser Farbe, 1 in den anderen beiden; sonst 0) eine nichttriviale Schlupfform in $U^\perp$. Daher muss jeder Nullgewichtsterm ($w_{t_0} = (0,0)$) in mindestens zwei Farben in Zusatzrelationen liegen; insbesondere gilt $k_0 = 0$ für $\Delta = 1$ (und ebenso gelten Theoreme 1 und 2 noch für $\Delta = 1$).

**Genaue Abdeckungsbilanz:**
- **Vollständig abgedeckt (bewiesen kein Treffer):**
  1. Alle gewichtserzeugten G2-Kerne über $\mathbb{F}_2$ mit $e = 2, \ell = 14$ ($\Delta = 0$, exakte Suchklasse der Lesebasis).
  2. Alle allgemeinen fächererzeugten Kerne mit $\Delta = 1$ ($D^0 = 16$, beliebige Zusatzrelation $n^* \in \mathbb{F}_2^{\Omega_c} \setminus M|_{\Omega_c}$).
  3. Alle allgemeinen fächererzeugten Kerne mit $\Delta = 2$ ($D^0 = 15$) ohne Nullgewichtsterme und ohne wiederholte identische $(t, w)$-Paare.
- **Nicht abgedeckt (keine Ausschlussbehauptung):**
  1. Allgemeine fächererzeugte Kerne mit $\Delta \ge 2$ und Nullgewichtstermen ($k_0 \ge 1$) oder mit $(t, w)$-Duplikaten, die durch Zusatzrelationen in mindestens zwei Farben getrennt werden, sowie $\Delta \ge 3$ ($D^0 \le 14$).
  2. Kerne mit nicht fächererzeugten rechten Relationen ($N \supsetneq N_F$) oder allgemeine bilineare $\langle 3, 2, 13 \rangle$-Verfahren über $\mathbb{F}_2$.

**Abbruch:** Vor Ablauf des 45-Minuten-Limits (Gesamtlaufzeit ~33 Minuten) nach vollständigem Abschluss von Modell 1, $\Delta = 1$ und $\Delta = 2$ ($k_0 = 0$) sowie doppelter Solver-Gegenprüfung beendet.
