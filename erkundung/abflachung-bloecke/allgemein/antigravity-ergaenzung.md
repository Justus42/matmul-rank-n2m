Außerhalb der Stufen, ungeprüft, kein Status.

# Ergänzungstest der Blockroute ($\Delta_A \in \{0, 1\}$, $m = 4..8$)

## Kurzfassung

**hergeleitet (Prosa)** — Dieser Bericht dokumentiert die vollständige Auswertung des in `erkundung/abflachung-bloecke/auftrag-antigravity-ergaenzung.md` beschriebenen Ergänzungstests für die Blockroute zur Schranke $\ell \le m + \Delta_A$ (äquivalent $r \ge 5m$ für $3 \times 2 \times m$-Matrizenmultiplikation). Alle Skripte und Rohausgaben liegen im Ordner `erkundung/abflachung-bloecke/allgemein/`.

**hergeleitet (Prosa)** — Die drei Hauptergebnisse lauten:
1. **Widerlegung einer allgemeinen oberen Schranke $< 6m + \Delta_A - 2\ell$ für $\Delta_A = 1, \ell = m + 2$:** Über $\mathbb{F}_5$ (vollständig über alle $31$ Punkte von $\mathbb{P}^2(\mathbb{F}_5)$ und alle $6$ Punkte von $\mathbb{P}^1(\mathbb{F}_5)$) sowie über $\mathbb{F}_{10007}$ existieren bereits bei $m = 4$ Kernsysteme mit **ausschließlich Rang-2-Matrizen $B_u$** (`rk1B = 0`), bei denen sowohl der zulässige augmentierte Spaltenspann $\mathcal{C}_{\mathrm{adm}}$ als auch der duale Zeilenspann $\mathcal{R}_{\mathrm{adm}}$ den **vollen Kernrang** $d_{\mathrm{req}} = 6m + 1 - 2\ell = 4m - 3$ annehmen (`13/13` auf beiden Seiten). Durch direkte Summe mit exakten Hopcroft–Kerr-Kernen entsteht daraus für $m = 4$ und **alle $m \ge 7$** über jedem Primkörper $\mathbb{F}_p$ ($p \ge 5$) eine unendliche Familie von `rk1B = 0`-Kernen mit $\dim \mathcal{C}_{\mathrm{adm}} = \dim \mathcal{R}_{\mathrm{adm}} = 6m + 1 - 2\ell$. Für $m = 5$ und $m = 6$ wird zudem $\dim \mathcal{C}_{\mathrm{adm}} = 4m - 3$ (`17/17`, `21/21`) auf irreduziblen Same-Anchor-Familien über $\mathbb{F}_{10007}$ (und bei $m = 5$ auch über $\mathbb{F}_5$) erreicht. Alle explizit geprüften Vollrang-Zeugen scheitern an den vollen Brent-Gleichungen (nichtverschwindende $(1,1)$-Kreuzblöcke und Spurdefekt).
2. **Scharfer Kleinkörper-Effekt und vollständige $\mathbb{F}_2$-Enumeration bei $m = 5$:** Über $\mathbb{F}_2$ wurde der Defekt-eins-Fall $\Delta_A = 1, \ell = 7$ bei $m = 5$ vollständig über alle $240$ exakten Bahnen enumeriert (`defekt_eins_m5_f2.py`, $354\,240$ Kerne, kein neuer Rang-2-$B$-Anker). Jeder einzelne Kern hat das Profil `(rk1B = 2, Kernspur = 0)` und erfüllt $\dim \mathcal{C}_{\mathrm{adm}} \le 14 < 17 = d_{\mathrm{req}}$. Über alle untersuchten $m = 4..8$ bleibt $\mathbb{F}_2$ bei $\dim \mathcal{C}_{\mathrm{adm}} \le 4m - 6 = d_{\mathrm{req}} - 3$, während $\mathbb{F}_3$ eine Zwischenstellung ($\le 4m - 4$) einnimmt. Der niedrige Spann über $\mathbb{F}_2$ ist ein Kleinkörper-Rationalitätsartefakt ($|\mathbb{P}^2(\mathbb{F}_2)| = 7$ gegenüber einem determinantal größeren Nullstellenort über $\overline{\mathbb{F}}_p$).
3. **Charakteristikfreie Struktursätze für allgemeines $m$ (mit gemeinsamem Preis für $\Delta_A$) und $\Delta_A = 0$-Suche:** Für alle $m$ und alle Körper $K$ werden fünf exakte Strukturaussagen hergeleitet: lineare Unabhängigkeit der $C_t$ ($\Delta_A \le 1$), gemeinsamer Rangverlust um $1$ bei fehlender $q \neq 0$-Zulässigkeit, Starrheit der Rang-1-$B_u$-Blöcke inklusive **Same-Anchor-Ausschlusssatz** (für alle $m, K$ gilt $\dim \mathcal{R}_{\mathrm{adm}} \le 6m - 2\ell < d_{\mathrm{req}}$ und globale Spur $= 2 \neq 1$), Verbot doppelter $(P, Q)$-Anker sowie der Direktsummen-Lift. Für $\Delta_A = 0, \ell = m + 1$ blieb jede Suche ($m = 6, 7, 8$ über $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$, inklusive vollständiger $m = 7$-Erweiterung aller $30$ bekannten $\dim W_0 = 11$-Kerne aus `w0_m6_f2.txt` über $\mathbb{F}_2$) ohne Treffer; alle $30$ Hopcroft–Kerr-Positivkontrollen ($m = 4..8, \Delta_A \in \{0, 1\}, K \in \{\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}\}$) treffen exakt den Sollrang $d_{\mathrm{req}}$.

---

## 1. Rahmen, Definitionen und Methodik

**übernommen (Quelle)** — Aus `erkundung/chatgpt-wegekarte-steigung-fuenf.md` (§1.5, §4.3, §6.3) und `erkundung/abflachung-bloecke/allgemein/antwort.md`: Sei ein Verfahren vom Rang $r$ für die $(3, 2, m)$-Matrizenmultiplikation in Abflachung $P = L R$ mit $P \in K^{6m \times 6m}$ regulär gegeben. Spaltet man die ersten Linearformen $\alpha_t \in K^{3 \times 2}$ nach ihrem Rang, so gilt $\sum_{t=1}^r \operatorname{rk}(\alpha_t) = r + \ell = 6m + \Delta_A$, wobei $\ell$ die Anzahl der Rang-2-Terme und $\Delta_A \ge 0$ der Abflachungsdefekt ist. Die Bedingung $r \ge 5m$ ist äquivalent zu $\ell \le m + \Delta_A$.

**übernommen (Quelle)** — Nach §6.3 der Wegekarte erweitert man $L \in K^{6m \times (6m + \Delta_A)}$ durch $V \in K^{\Delta_A \times (6m + \Delta_A)}$ und $R P^{-1} \in K^{(6m + \Delta_A) \times 6m}$ durch $U \in K^{(6m + \Delta_A) \times \Delta_A}$ zu zueinander inversen $(6m + \Delta_A) \times (6m + \Delta_A)$-Matrizen
$$\widehat{L} = \begin{pmatrix} L \\ V \end{pmatrix}, \qquad \widehat{R} = \begin{pmatrix} R P^{-1} & U \end{pmatrix}, \qquad \widehat{R}\,\widehat{L} = I_{6m + \Delta_A}, \qquad \widehat{L}\,\widehat{R} = I_{6m + \Delta_A}.$$
Schränkt man auf die $\ell$ Rang-2-Blöcke $\Omega = \{1, \dots, \ell\}$ mit Faktoren $(A_t, B_t, C_t)$ ($A_t \in K^{3 \times 2}$, $B_t \in K^{2 \times m}$, $C_t \in K^{m \times 3}$, $\operatorname{rk}(A_t) = 2$) sowie Korrekturblöcken $U_t \in K^{2 \times \Delta_A}$ (für $\Delta_A = 1$: Spaltenvektor $p_t \in K^2$) und $V_t \in K^{\Delta_A \times 2}$ (für $\Delta_A = 1$: Zeilenvektor $q_t^T \in K^{1 \times 2}$) ein, so lauten die reduzierten Kerngleichungen:
$$B_u C_t A_u + U_t V_u = \delta_{tu} I_2 \qquad (t, u \in \{1, \dots, \ell\}).$$

**hergeleitet (Prosa)** — Für ein festes Kernsystem $\mathcal{K} = (A_t, B_t, C_t, U_t, V_t)_{t=1}^\ell$ beschreibt jeder fehlende Rang-1-Term $s \notin \Omega$ eine augmentierte Spalte $(x_s \otimes \operatorname{vec}(B_s), q_s) \in K^{6m + \Delta_A}$ (mit $x_s \in K^3 \setminus \{0\}$, $B_s \in K^{2 \times m} \setminus \{0\}$, $q_s \in K^{\Delta_A}$) und eine augmentierte Dualzeile $(y_s \otimes \operatorname{vec}(C_s), p_s) \in K^{6m + \Delta_A}$ (mit $y_s \in K^2 \setminus \{0\}$, $C_s \in K^{m \times 3} \setminus \{0\}$, $p_s \in K^{\Delta_A}$), die den gemischten Orthogonalitätsgleichungen
$$B_s (C_t x_s) + U_t q_s = 0 \quad (t = 1, \dots, \ell), \qquad y_s^T (B_u C_s A_u) + p_s^T V_u = 0 \quad (u = 1, \dots, \ell)$$
genügen. Die Spalte heißt **zulässig**, wenn es mindestens eine solche Dualzeile $(y_s, C_s, p_s)$ mit nichtverschwindendem Diagonaleintrag $y_s^T B_s C_s x_s + p_s^T q_s \neq 0$ gibt; symmetrisch heißt eine Dualzeile **zulässig**, wenn sie mindestens eine gemischt-orthogonale Spalte nichtannullierend paart. Der von allen zulässigen augmentierten Spalten aufgespannte Unterraum wird mit $\mathcal{C}_{\mathrm{adm}} \subseteq \ker(\widehat{R}_\Omega) \subseteq K^{6m + \Delta_A}$ bezeichnet, der entsprechende Dualzeilenraum mit $\mathcal{R}_{\mathrm{adm}} \subseteq \ker(\widehat{L}_\Omega^T) \subseteq K^{6m + \Delta_A}$. Hinreichende lineare Notwendigkeitsbedingung aus der Invertierbarkeit von $\widehat{L}$ und $\widehat{R}$ ist
$$\dim \mathcal{C}_{\mathrm{adm}} \ge d_{\mathrm{req}} := 6m + \Delta_A - 2\ell, \qquad \dim \mathcal{R}_{\mathrm{adm}} \ge d_{\mathrm{req}}.$$
Weil $\widehat{R}_\Omega \widehat{L}_\Omega = I_{2\ell}$ vollen Rang $2\ell$ besitzt, gilt stets $\dim \ker(\widehat{R}_\Omega) = \dim \ker(\widehat{L}_\Omega^T) = d_{\mathrm{req}}$, sodass die notwendige Bedingung exakt zur Gleichheit $\dim \mathcal{C}_{\mathrm{adm}} = d_{\mathrm{req}}$ bzw. $\dim \mathcal{R}_{\mathrm{adm}} = d_{\mathrm{req}}$ wird.

**hergeleitet (Prosa)** — Zur exakten Berechnung von $\dim R_0(S)$ (der Raum der $x$-Spalten mit $q = 0$, d.h. $B_s (C_t x) = 0$ für alle $t$), $\dim \mathcal{C}_{\mathrm{all}}$ (alle gemischt-orthogonalen augmentierten Spalten ohne Zulässigkeitsfilter), $\dim \mathcal{C}_{\mathrm{adm}}$ und $\dim \mathcal{R}_{\mathrm{adm}}$ wurde die gemeinsame Engine `span_engine.py` implementiert:
- Für kleine Primkörper ($p \le 7$, d.h. $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5$) werden **alle** projektiven Punkte $x \in \mathbb{P}^2(\mathbb{F}_p)$ und $y \in \mathbb{P}^1(\mathbb{F}_p)$ vollständig ohne Heuristik durchlaufen.
- Für große Primkörper ($p = 10007$) bestimmt `span_engine.py` den exakten determinantal definierten Nullstellenort $\{x \in \mathbb{P}^2(\mathbb{F}_p) : \operatorname{rk} M(x) < m\}$ (und bei $\Delta_A = 1$ den augmentierten Rangabfallort) mittels homogener bivariater Interpolation, Sylvester-Resultanten, Cantor–Zassenhaus-Faktorisierung und monischer $\gcd$-Quotienten-Resultanten (für isolierte Nullstellen außerhalb einer gemeinsamen eindimensionalen Kurvenkomponente, wichtig bei direkten Summen). Alle Vollrang-Zeugen werden zusätzlich durch `verify_explicit_full_rank_witness` mit einer explizit konstruierten Basis aus $d_{\mathrm{req}}$ linear unabhängigen Spalten (und Dualzeilen) direkt gegen sämtliche Gleichungen geprüft.

---

## 2. Tabelle der Spanndimensionen je $(K, m, \Delta_A, \ell)$

**hergeleitet (Prosa)** — Die folgende Gesamttabelle fasst sämtliche berechneten Spanndimensionen zusammen: zuerst die Positivkontrollen aus echten Hopcroft–Kerr-Verfahren (`positivkontrollen.py`, $\Delta_A \in \{0, 1\}, \ell = m \le m + \Delta_A$), danach die nicht-HK71-Kerne bei $\Delta_A = 0, \ell = m$ sowie die $\Delta_A = 0, \ell = m + 1$-Suchen (`suche_delta0.py`), und schließlich alle Familien bei $\Delta_A = 1, \ell = m + 2$ (`defekt_eins_m5_f2.py`, `suche_delta1.py` sowie Referenz `ergaenzung_m4_f2.txt`). Dabei bezeichnet `rk1B` die Anzahl der Kernblöcke mit $\operatorname{rk}(B_u) = 1$, `hqa` bzw. `hpa` zeigt an, ob eine zulässige Spalte mit $q \neq 0$ bzw. eine zulässige Dualzeile mit $p \neq 0$ existiert.

### 2.1 Positivkontrollen und $\Delta_A = 0$ ($\ell = m$ und $\ell = m + 1$)

| $K$ | $m$ | $\Delta_A$ | $\ell$ | Quelle / Familie | $n$ | $\dim R_0$ | $\dim \mathcal{C}_{\mathrm{all}}$ | $\dim \mathcal{C}_{\mathrm{adm}}$ | $d_{\mathrm{req}}$ | Bemerkung |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $4$ | $0$ | $4$ | HK71 ($r=20$, Positivkontrolle) | $3$ | $8$ | $16$ | **$16$** | $16$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $4$ | $1$ | $4$ | HK71-split ($r=21$, Positivkontrolle) | $3$ | $8$ | $17$ | **$17$** | $17$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $5$ | $0$ | $5$ | HK71 ($r=25$, Positivkontrolle) | $3$ | $10$ | $20$ | **$20$** | $20$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $5$ | $1$ | $5$ | HK71-split ($r=26$, Positivkontrolle) | $3$ | $10$ | $21$ | **$21$** | $21$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $6$ | $0$ | $6$ | HK71 ($r=30$, Positivkontrolle) | $3$ | $12$ | $24$ | **$24$** | $24$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $6$ | $1$ | $6$ | HK71-split ($r=31$, Positivkontrolle) | $3$ | $12$ | $25$ | **$25$** | $25$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $7$ | $0$ | $7$ | HK71 ($r=35$, Positivkontrolle) | $3$ | $14$ | $28$ | **$28$** | $28$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $7$ | $1$ | $7$ | HK71-split ($r=36$, Positivkontrolle) | $3$ | $14$ | $29$ | **$29$** | $29$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $8$ | $0$ | $8$ | HK71 ($r=40$, Positivkontrolle) | $3$ | $16$ | $32$ | **$32$** | $32$ | exakt erfüllt |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $8$ | $1$ | $8$ | HK71-split ($r=41$, Positivkontrolle) | $3$ | $16$ | $33$ | **$33$** | $33$ | exakt erfüllt |
| $\mathbb{F}_2$ | $6$ | $0$ | $6$ | Alle $\dim W_0 = 11$-Kerne (`w0_m6_f2.txt`) | $30$ | $12$ | $24$ | **$24$** | $24$ | trotz $\dim W_0 = 11$ voller Spann |
| $\mathbb{F}_3, \mathbb{F}_{10007}$ | $6$ | $0$ | $6$ | Nicht-HK71 Beam-Kerne ($\dim W_0 = 12$) | $6$ | $12$ | $24$ | **$24$** | $24$ | voller Spann |
| $\mathbb{F}_3$ | $7$ | $0$ | $7$ | Nicht-HK71 Beam-Kerne ($\dim W_0 = 14$) | $2$ | $14$ | $28$ | **$28$** | $28$ | voller Spann |
| $\mathbb{F}_{10007}$ | $8$ | $0$ | $8$ | Nicht-HK71 Beam-Kern ($\dim W_0 = 16$) | $1$ | $16$ | $32$ | **$32$** | $32$ | voller Spann |
| $\mathbb{F}_2$ | $4, 5$ | $0$ | $5, 6$ | Vollständige Suche (`allgemein/antwort.md`) | $0$ | — | — | — | $14, 18$ | keine Kerne (übernommen) |
| $\mathbb{F}_2$ | $7$ | $0$ | $8$ | Erschöpfende Erweiterung der $30$ $\dim W_0 = 11$-Kerne | $0$ | — | — | — | $26$ | $23\,040$ Stufe-7 ($\dim F_7=20$), $0$ Stufe-8 |
| $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$ | $6, 7, 8$ | $0$ | $m+1$ | Low-$\dim F$-Beam-Suche (`suche_delta0.py`) | $0$ | — | — | — | $4m-2$ | $0$ Treffer in allen $8$ Paaren |

### 2.2 Defekt eins ($\Delta_A = 1$, $\ell = m + 2$, Sollrang $d_{\mathrm{req}} = 6m + 1 - 2\ell = 4m - 3$)

| $K$ | $m$ | $\Delta_A$ | $\ell$ | Familie / Konstruktion | `rk1B` | $n$ | $\dim R_0$ | $\dim \mathcal{C}_{\mathrm{all}}$ | $\dim \mathcal{C}_{\mathrm{adm}}$ | $\dim \mathcal{R}_{\mathrm{adm}}$ | $d_{\mathrm{req}}$ | `hqa`/`hpa` |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathbb{F}_2$ | $4$ | $1$ | $6$ | **Vollständig** (`ergaenzung_m4_f2.txt`, Max) | $2$ | $3\,168$ | $5$ | $10$ | $10$ | $9$ | $13$ | $0 / 0$ |
| $\mathbb{F}_3$ | $4$ | $1$ | $6$ | Alle $\operatorname{rk}(B_u) = 2$ (Char-3-Anker) | $0$ | $10+$ | $5$ | $10$ | $10$ | $11$ | $13$ | $0 / 1$ |
| $\mathbb{F}_3$ | $4$ | $1$ | $6$ | 4-Zyklus (Same-Anchor) | $2$ | $66$ | $6$ | $12$ | $12$ | $9$ | $13$ | $0 / 0$ |
| $\mathbb{F}_5$ | $4$ | $1$ | $6$ | **2-Param.-Familie `alle_rkB2`** (erschöpfend!) | $0$ | $7$ | $6$ | $13$ | **$13$** | **$13$** | $13$ | **$1 / 1$** |
| $\mathbb{F}_{10007}$ | $4$ | $1$ | $6$ | **2-Param.-Familie `alle_rkB2`** | $0$ | $1$ | $6$ | $13$ | **$13$** | **$13$** | $13$ | **$1 / 1$** |
| $\mathbb{F}_{10007}$ | $4$ | $1$ | $6$ | 4-Zyklus (Same-Anchor) | $2$ | $25$ | $6$ | $13$ | **$13$** | $12$ | $13$ | $1 / 0$ |
| $\mathbb{F}_2$ | $5$ | $1$ | $7$ | **Vollständig** (`defekt_eins_m5_f2.py`, Max) | $2$ | $354\,240$ | $7$ | $14$ | $14$ | — | $17$ | $0 / 0$ |
| $\mathbb{F}_2$ | $5$ | $1$ | $7$ | Orbit-24 Stichprobe (`suche_delta1.py`) | $2$ | $2$ | $6$ | $12$ | $12$ | $11$ | $17$ | $0 / 0$ |
| $\mathbb{F}_3$ | $5$ | $1$ | $7$ | Orbit-24 $\mathbb{Z}$-Lift (Same-Anchor) | $2$ | $56$ | $6$ | $14$ | $14$ | $16$ | $17$ | $1 / 0$ |
| $\mathbb{F}_5$ | $5$ | $1$ | $7$ | **Orbit-24 $\mathbb{Z}$-Lift** (Same-Anchor) | $2$ | $59$ | $8$ | $17$ | **$17$** | $16$ | $17$ | $1 / 0$ |
| $\mathbb{F}_{10007}$ | $5$ | $1$ | $7$ | **Orbit-24 $\mathbb{Z}$-Lift** (Same-Anchor) | $2$ | $15$ | $8$ | $17$ | **$17$** | $16$ | $17$ | $1 / 0$ |
| $\mathbb{F}_2$ | $6$ | $1$ | $8$ | Aus $30$ $\dim W_0 = 11$-Kernen (Same-Anchor) | $2$ | $7$ | $9$ | $18$ | $18$ | $16$ | $21$ | $0 / 0$ |
| $\mathbb{F}_3$ | $6$ | $1$ | $8$ | 6-Zyklus (Same-Anchor) | $2$ | $15$ | $9$ | $18$ | $18$ | $18$ | $21$ | $0 / 0$ |
| $\mathbb{F}_5$ | $6$ | $1$ | $8$ | 6-Zyklus (Same-Anchor) | $2$ | $34$ | $9$ | $20$ | $20$ | $20$ | $21$ | $1 / 0$ |
| $\mathbb{F}_{10007}$ | $6$ | $1$ | $8$ | **6-Zyklus** (Same-Anchor) | $2$ | $15$ | $10$ | $21$ | **$21$** | $20$ | $21$ | $1 / 0$ |
| $\mathbb{F}_2$ | $7$ | $1$ | $9$ | Direkte Summe $4 \oplus 3$ (Same-Anchor) | $2$ | $1$ | $11$ | $22$ | $22$ | $20$ | $25$ | $0 / 0$ |
| $\mathbb{F}_3$ | $7$ | $1$ | $9$ | Direkte Summe $4 \oplus 3$ (Same-Anchor) | $2$ | $1$ | $12$ | $24$ | $24$ | $21$ | $25$ | $0 / 0$ |
| $\mathbb{F}_3$ | $7$ | $1$ | $9$ | Direkte Summe $4_{\mathrm{rk2}} \oplus 3$ | $0$ | $1$ | $11$ | $22$ | $22$ | $23$ | $25$ | $0 / 1$ |
| $\mathbb{F}_5$ | $7$ | $1$ | $9$ | **Direkte Summe $4_{\mathrm{rk2}} \oplus 3$** | $0$ | $1$ | $12$ | $25$ | **$25$** | **$25$** | $25$ | **$1 / 1$** |
| $\mathbb{F}_{10007}$ | $7$ | $1$ | $9$ | Direkte Summe $4 \oplus 3$ (Same-Anchor) | $2$ | $1$ | $12$ | $25$ | **$25$** | $24$ | $25$ | $1 / 0$ |
| $\mathbb{F}_{10007}$ | $7$ | $1$ | $9$ | **Direkte Summe $4_{\mathrm{rk2}} \oplus 3$** | $0$ | $1$ | $12$ | $25$ | **$25$** | **$25$** | $25$ | **$1 / 1$** |
| $\mathbb{F}_2$ | $8$ | $1$ | $10$ | Direkte Summe $4 \oplus 4$ (Same-Anchor) | $2$ | $1$ | $13$ | $26$ | $26$ | $23$ | $29$ | $0 / 0$ |
| $\mathbb{F}_3$ | $8$ | $1$ | $10$ | Direkte Summe $4 \oplus 4$ (Same-Anchor) | $2$ | $1$ | $14$ | $28$ | $28$ | $25$ | $29$ | $0 / 0$ |
| $\mathbb{F}_3$ | $8$ | $1$ | $10$ | Direkte Summe $4_{\mathrm{rk2}} \oplus 4$ | $0$ | $1$ | $13$ | $26$ | $26$ | $27$ | $29$ | $0 / 1$ |
| $\mathbb{F}_5$ | $8$ | $1$ | $10$ | **Direkte Summe $4_{\mathrm{rk2}} \oplus 4$** | $0$ | $1$ | $14$ | $29$ | **$29$** | **$29$** | $29$ | **$1 / 1$** |
| $\mathbb{F}_{10007}$ | $8$ | $1$ | $10$ | **Direkte Summe $4_{\mathrm{rk2}} \oplus 4$** | $0$ | $1$ | $14$ | $29$ | **$29$** | **$29$** | $29$ | **$1 / 1$** |
| $\mathbb{F}_{10007}$ | $8$ | $1$ | $10$ | 8-Zyklus (Same-Anchor) | $2$ | $15$ | $14$ | $29$ | **$29$** | $28$ | $29$ | $1 / 0$ |
| $\mathbb{F}_3$ | $8$ | $1$ | $10$ | 2 verschiedene Rang-1-Anker | $2$ | $3$ | $11$ | $27$ | $27$ | $27$ | $29$ | $1 / 1$ |
| $\mathbb{F}_{10007}$ | $8$ | $1$ | $10$ | **2 verschiedene Rang-1-Anker** | $2$ | $1$ | $14$ | $29$ | **$29$** | **$29$** | $29$ | **$1 / 1$** |

**hergeleitet (Prosa)** — Bemerkung zur vollständigen Enumeration $m = 5, \mathbb{F}_2, \Delta_A = 1, \ell = 7$ (`defekt_eins_m5_f2.py`): Über alle $240$ exakten $m = 5$-Bahnen existiert kein einziger neuer Rang-2-$B$-Anker; genau $60$ Bahnen besitzen einen eindeutigen Rang-1-$B$-Anker. Dies liefert alle $354\,240$ Defekt-eins-Kerne, ausnahmslos mit Profil `(rk1B = 2, Kernspur = 0)`. Die exakte Verteilung von $\dim \mathcal{C}_{\mathrm{adm}}$ ist $\{7: 5\,760,\; 8: 38\,160,\; 9: 8\,640,\; 10: 25\,200,\; 11: 34\,560,\; 12: 86\,400,\; 14: 155\,520\}$, also $\max \dim \mathcal{C}_{\mathrm{adm}} = 14 < 17$. Zusammen mit dem unten hergeleiteten Verbot doppelter $(P, Q)$-Anker (Satz 3.5) schließt dies $\Delta_A = 1, \ell = 7$ über $\mathbb{F}_2$ für alle Kerne mit $\dim \langle p_t \rangle = 2$ vollständig aus.

---

## 3. Musteranalyse (Ziel 2)

**hergeleitet (Prosa)** — Die Daten in Abschnitt 2 zeigen ein scharf zweigeteiltes Bild für die Abhängigkeit von $\dim \mathcal{C}_{\mathrm{adm}}$ und $\dim \mathcal{R}_{\mathrm{adm}}$ von $(K, m, \Delta_A, \ell)$:

- **Triviale lineare Obergrenze (alle $K, m, \Delta_A, \ell$):**
  $$\dim \mathcal{C}_{\mathrm{adm}} \le \dim \ker(\widehat{R}_\Omega) = 6m + \Delta_A - 2\ell, \qquad \dim \mathcal{R}_{\mathrm{adm}} \le \dim \ker(\widehat{L}_\Omega^T) = 6m + \Delta_A - 2\ell.$$
- **Positivkontrollen ($\Delta_A \in \{0, 1\}, \ell = m$):** Für alle $m = 4..8$ und alle Körper $K \in \{\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}\}$ gilt Gleichheit $\dim \mathcal{C}_{\mathrm{adm}} = 4m + \Delta_A = 6m + \Delta_A - 2\ell$. Selbst die $30$ $\dim W_0 = 11$-Kerne bei $m = 6, \Delta_A = 0, \mathbb{F}_2$ haben $\dim R_0(S) = 12$ und vollen Spann $\dim \mathcal{C}_{\mathrm{adm}} = 24$.
- **$\Delta_A = 1, \ell = m + 2$ über großen Körpern ($|K| \ge 5$, insb. $\mathbb{F}_5$ und $\mathbb{F}_{10007}$):** Die Zielvorgabe einer allgemeinen oberen Schranke **echt unter** $6m + 1 - 2\ell = 4m - 3$ gilt **nicht**. Stattdessen wird der volle Umgebungsrang
  $$\max \dim \mathcal{C}_{\mathrm{adm}} = 6m + 1 - 2\ell = 4m - 3$$
  bereits für alle $m \in \{4, 5, 6, 7, 8\}$ (und durch direkte Summe für jedes $m \ge 4$) erreicht; für $m = 4$ und jedes $m \ge 7$ wird sogar **gleichzeitig** auf beiden Seiten
  $$\dim \mathcal{C}_{\mathrm{adm}} = \dim \mathcal{R}_{\mathrm{adm}} = 6m + 1 - 2\ell = 4m - 3$$
  bei `rk1B = 0` erreicht. Bei Same-Anchor-Kernen (`rk1B = 2`, gleicher Anker $(Kv, P_0)$) trifft exakt das Paar $(\dim \mathcal{C}_{\mathrm{adm}}, \dim \mathcal{R}_{\mathrm{adm}}) = (4m - 3,\; 4m - 4)$.
- **$\Delta_A = 1, \ell = m + 2$ über kleinen Körpern ($\mathbb{F}_2, \mathbb{F}_3$):**
  - Über $\mathbb{F}_2$ gilt für alle vollständig enumerierten ($m = 4, 5$) und getesteten ($m = 6, 7, 8$) Kerne die scharfe empirische Formel
    $$\max_{\mathbb{F}_2} \dim \mathcal{C}_{\mathrm{adm}} = 4m - 6 = (6m + 1 - 2\ell) - 3 \qquad (10, 14, 18, 22, 26),$$
    wobei am Maximum stets `hqa = 0` und $\dim R_0(S) = 2m - 3$ vorliegt.
  - Über $\mathbb{F}_3$ gilt in den untersuchten Familien
    $$\max_{\mathbb{F}_3} \dim \mathcal{C}_{\mathrm{adm}} \le 4m - 4 = (6m + 1 - 2\ell) - 1 \qquad (12, 14\text{ [Zeilen }16\text{]}, 18, 24, 28).$$

**hergeleitet (Prosa)** — **Ursache des Kleinkörper-Abfalls:** Für $m = 4, \ell = 6$ definiert die Rangabfallbedingung $\operatorname{rk} M(x) < 4$ der $6 \times 4$-Matrix $M(x) = [C_t x]_{t=1}^6$ in $\mathbb{P}^2(\overline{K})$ eine projektive determinantal definierte Nullstellenmenge, die nach Thom–Porteous generisch aus $\binom{6}{3}$ bzw. dem Schnitt von Quadriken/Kubiken mindestens $\sim 9$ projektiven Punkten besteht. Über $\mathbb{F}_{10007}$ liegen tatsächlich genügend viele dieser Punkte rational in $\mathbb{P}^2(\mathbb{F}_p)$ (und bereits über $\mathbb{F}_5$ stehen $|\mathbb{P}^2(\mathbb{F}_5)| = 31$ Punkte zur Verfügung, genug für $\dim R_0 = 6$ plus mindestens einen Punkt mit $q \neq 0$, insgesamt $2 \cdot 6 + 1 = 13$). Über $\mathbb{F}_2$ besitzt $\mathbb{P}^2(\mathbb{F}_2)$ dagegen insgesamt nur $7$ Punkte — zu wenige, um die nicht-rationalen determinantal-Punkte von $\overline{\mathbb{F}}_2$ zu realisieren. Das im `allgemein/antwort.md` bei $m = 4, \mathbb{F}_2$ beobachtete Scheitern am Spaltenspann (`10 < 13`) ist daher kein charakteristikunabhängiges Phänomen des linearen Ergänzungstests, sondern ein spezifischer $\mathbb{F}_2$-Effekt (bzw. bei Same-Anchor-Kernen ein Effekt der dualen Zeilenseite, siehe Satz 3.4).

**offen** — Für $\mathbb{F}_3$ ($m = 4..8$) ist offen, ob es dort außerhalb der getesteten Familien Kerne mit $\dim \mathcal{C}_{\mathrm{adm}} = 4m - 3$ gibt; für $\mathbb{F}_2$ ($m \ge 6$) ist offen, ob die beobachtete Kappe $4m - 6$ für alle möglichen Defekt-eins-Kerne gilt.

---

## 4. Strukturelle Herleitungen für allgemeines $m$ (Ziel 3)

**hergeleitet (Prosa)** — Im Folgenden werden die exakten algebraischen Aussagen für beliebiges $m$ und beliebigen Körper $K$ begründet. Alle Argumente im Defekt-eins-Fall behandeln die Störung $\Delta_A = 1$ als **gemeinsame** Rang-1-Bedingung und summieren den Defekt niemals einzeln über gemischte Blöcke auf.

### Satz 4.1 (Lineare Unabhängigkeit der $C_t$ und exakter Kernrang für $\Delta_A \le 1$)

**hergeleitet (Prosa)** — Sei $\mathcal{K} = (A_t, B_t, C_t, U_t, V_t)_{t=1}^\ell$ ein Kernsystem mit $\Delta_A \le 1$ und $B_u C_t A_u + U_t V_u = \delta_{tu} I_2$ für alle $t, u \in \{1, \dots, \ell\}$. Dann sind $C_1, \dots, C_\ell \in K^{m \times 3}$ linear unabhängig, also $\dim S = \ell$ für $S := \operatorname{span}(C_1, \dots, C_\ell)$. Zudem gilt $\dim \ker(\widehat{R}_\Omega) = \dim \ker(\widehat{L}_\Omega^T) = 6m + \Delta_A - 2\ell$ und $\dim(\ker(\widehat{R}_\Omega) \cap \{q = 0\}) = 2(3m - \ell) = 6m - 2\ell$.

**hergeleitet (Prosa)** — *Begründung:* Sei $\sum_{t=1}^\ell \lambda_t C_t = 0$ mit $\lambda_t \in K$. Multiplikation von links mit $B_u$ und von rechts mit $A_u$ liefert
$$0 = \sum_{t=1}^\ell \lambda_t B_u C_t A_u = \lambda_u I_2 - \Big(\sum_{t=1}^\ell \lambda_t U_t\Big) V_u.$$
Da $U_t \in K^{2 \times \Delta_A}$ und $V_u \in K^{\Delta_A \times 2}$ mit $\Delta_A \le 1$ gilt, hat die rechte Matrix $\big(\sum_t \lambda_t U_t\big) V_u$ höchstens Rang $1$. Eine Skalarmatrix $\lambda_u I_2$ hat aber für $\lambda_u \neq 0$ den Rang $2$. Folglich ist $\lambda_u = 0$ für alle $u = 1, \dots, \ell$. Der Durchschnitt $\ker(\widehat{R}_\Omega) \cap \{q = 0\}$ besteht aus allen Paaren von $m \times 3$-Funktionalen auf $S^\perp \oplus S^\perp$, hat also exakt Dimension $2(3m - \dim S) = 6m - 2\ell$. Da $\widehat{R}_\Omega \widehat{L}_\Omega = I_{2\ell}$, hat $\widehat{R}_\Omega$ vollen Zeilenrang $2\ell$ in $K^{6m + \Delta_A}$, was $\dim \ker(\widehat{R}_\Omega) = 6m + \Delta_A - 2\ell$ ergibt.

### Satz 4.2 (Exakter Fall $\Delta_A = 0$ und warum $\dim S = m + 1$ allein nicht genügt)

**hergeleitet (Prosa)** — Für $\Delta_A = 0$ entkoppeln sich die beiden Zeilen von $B_s \in K^{2 \times m}$ vollständig: eine Spalte $(x, B_s)$ liegt genau dann in $\ker(\widehat{R}_\Omega)$, wenn beide Zeilen von $B_s$ im Linkskern von $M(x) = [C_t x]_{t=1}^\ell \in K^{\ell \times m}$ liegen. Mit dem gemeinsamen Spaltenraum
$$R_0(S) := \operatorname{span}\{ x \otimes b \in K^{3m} : x \in K^3 \setminus \{0\},\; b \in K^m,\; b^T C_t x = 0\;\forall t = 1, \dots, \ell \}$$
gilt daher stets
$$\dim \mathcal{C}_{\mathrm{adm}} \le \dim \mathcal{C}_{\mathrm{all}} = 2 \dim R_0(S) \le 2(3m - \ell) = 6m - 2\ell.$$
Eine echte Unterschreitung von $d_{\mathrm{req}} = 6m - 2\ell$ bei $\Delta_A = 0$ ist demnach genau gleichwertig zu $\dim R_0(S) < 3m - \ell$.

**hergeleitet (Prosa)** — *Warum $\dim S = m + 1$ allein über $\overline{K}$ keine Unterschreitung erzwingt:* Betrachtet man einen generischen $(m + 1)$-dimensionalen Unterraum $S \subset K^{m \times 3}$ (ohne die Blockgleichungen $B_u C_t A_u = \delta_{tu} I_2$), so hat die Auswertungsmatrix $M(x) \in K^{(m+1) \times m}$ einen Rangabfall $\operatorname{rk} M(x) < m$ genau dort, wo alle $(m \times m)$-Minoren verschwinden. Nach der Thom–Porteous-Formel für ein generisches lineares System von $(m+1) \times m$-Matrizen auf $\mathbb{P}^2$ ist dieser Nullstellenort nulldimensional vom Grad $\binom{m+1}{2} = \frac{m(m+1)}{2}$. Für jedes $m \ge 3$ gilt $\binom{m+1}{2} \ge 2m - 1 = 3m - (m + 1)$ (z. B. $m = 4: 10 \ge 7$; $m = 5: 15 \ge 9$), sodass generische $(m+1)$-Unterräume $S$ durchaus volles $\dim R_0(S) = 2m - 1$ und damit volles $2 \dim R_0(S) = 4m - 2$ zulassen. Eine allgemeine Begründung für $\Delta_A = 0, \ell = m + 1$ muss daher zwingend die **nichtlinearen Blockgleichungen** $B_u C_t A_u = \delta_{tu} I_2$ selbst ausnutzen (die bereits die Existenz eines solchen Kernsystems zu verbieten scheinen, vgl. `suche_delta0.py`, wo kein einziges $\Delta_A = 0, \ell = m + 1$-Kernsystem gefunden wurde).

### Satz 4.3 (Gemeinsamer Preis bei $\Delta_A = 1$: Verlust bei fehlender $q \neq 0$-Zulässigkeit)

**hergeleitet (Prosa)** — Sei $\Delta_A = 1$ und $\mathcal{K}$ ein beliebiges Kernsystem der Länge $\ell$ über beliebigem Körper $K$. Sei $\pi_q : \ker(\widehat{R}_\Omega) \to K$ die Projektion auf die letzte Koordinate $q$. Da $\dim(\ker(\widehat{R}_\Omega) \cap \{q = 0\}) = 6m - 2\ell = d_{\mathrm{req}} - 1$ (Satz 4.1), ist $\mathcal{C}_{\mathrm{adm}} \cap \{q = 0\} \subseteq R_0(S) \oplus R_0(S)$ und es gilt stets:
$$\dim \mathcal{C}_{\mathrm{adm}} \le 2 \dim R_0(S) + \mathbf{1}_{\{\exists (x, B, q) \in \mathcal{C}_{\mathrm{adm}} :\, q \neq 0\}} \le 6m - 2\ell + \mathbf{1}_{\{\text{hqa}=1\}}.$$
Insbesondere fällt $\dim \mathcal{C}_{\mathrm{adm}}$ **gemeinsam für alle $\ell$ Blöcke zusammen** um mindestens $1$ unter $d_{\mathrm{req}}$, sobald keine einzige zulässige Spalte mit $q \neq 0$ existiert (und symmetrisch für $\mathcal{R}_{\mathrm{adm}}$, sobald `hpa = 0` gilt). Dies ist ein gemeinsamer Preis der Größe $1$ für die gesamte Störung $\Delta_A = 1$.

### Satz 4.4 (Starrheit der Rang-1-$B_u$-Blöcke und Same-Anchor-Ausschlusssatz — alle $m$, alle $K$)

**hergeleitet (Prosa)** — Sei $\Delta_A = 1$, $U_t = p_t \in K^2$, $V_u = q_u^T \in K^{1 \times 2}$ und $\mathcal{K}$ ein beliebiges Kernsystem über beliebigem Körper $K$ für beliebiges $m$.
1. **Starrheit pro Rang-1-Block:** Hat ein Kernblock $u \in \{1, \dots, \ell\}$ die Eigenschaft $\operatorname{rk}(B_u) = 1$, so sei $w_u \in K^2 \setminus \{0\}$ mit $w_u^T B_u = 0$. Linksmultiplikation von $B_u C_t A_u = \delta_{tu} I_2 - p_t q_u^T$ mit $w_u^T$ ergibt:
   - für $t = u$: $0 = w_u^T - (w_u^T p_u) q_u^T$, also ist $q_u \neq 0$, $w_u \in K^\times q_u$, folglich **$q_u^T B_u = 0$** und **$q_u^T p_u = 1$**;
   - für $t \neq u$: $0 = -(q_u^T p_t) q_u^T$, folglich **$q_u^T p_t = 0$** für alle $t \neq u$.
2. **Höchstens zwei Rang-1-$B_u$-Blöcke und universelle Kernspur $2$:** Gibt es $k$ Indizes $u_1, \dots, u_k$ mit $\operatorname{rk}(B_{u_j}) = 1$, so bilden $q_{u_1}, \dots, q_{u_k} \in K^2$ eine duale Familie zu $p_{u_1}, \dots, p_{u_k} \in K^2$ ($q_{u_i}^T p_{u_j} = \delta_{ij}$). Daher gilt zwingend **$k \le 2$**. Im Fall $k = 2$ bilden $(p_{u_1}, p_{u_2})$ eine Basis von $K^2$ und $(q_{u_1}, q_{u_2})$ die zugehörige Dualbasis; für alle übrigen $t \notin \{u_1, u_2\}$ erzwingt $q_{u_1}^T p_t = q_{u_2}^T p_t = 0$ sofort **$p_t = 0$** (die restlichen $\ell - 2$ Blöcke erfüllen also die streng exakten Gleichungen $B_u C_t A_u = \delta_{tu} I_2$). Außerdem beträgt die Kernspur universell
   $$\sum_{t=1}^\ell q_t^T p_t = q_{u_1}^T p_{u_1} + q_{u_2}^T p_{u_2} + \sum_{t \notin \{u_1, u_2\}} q_t^T \cdot 0 = 1 + 1 = 2 \neq 1$$
   über **jedem** Körper $K$ (auch in Charakteristik $2$, dort $2 \equiv 0 \neq 1$!).
3. **Same-Anchor-Ausschlusssatz:** Gilt $k = 2$ und besitzen die beiden Rang-1-Blöcke $u_1, u_2$ denselben Zeilenraum-Anker $K v$ ($B_{u_j} = \alpha_j v^T$ mit $\alpha_j \in K^2 \setminus \{0\}$, $v \in K^m \setminus \{0\}$) und dieselbe Ebene $P_0 = \operatorname{im}(A_{u_1}) = \operatorname{im}(A_{u_2}) \subseteq K^3$, so gilt für **jede** gemischt-orthogonale Dualzeile $(y, C, p) \in \mathcal{R}(y)$:
   $$p = 0 \qquad \text{und} \qquad v^T C A_0 = 0.$$
   Folglich gilt für **alle $m \ge 3$ und alle Körper $K$**:
   - **Dualer Spann fällt echt ab:** $\dim \mathcal{R}_{\mathrm{adm}} \le 6m - 2\ell = d_{\mathrm{req}} - 1 < d_{\mathrm{req}}$ (`hpa = 0`).
   - **Keine Brent-Vervollständigung möglich:** Da $p_s = 0$ für jede ergänzende Rang-1-Zeile gilt, bleibt die Gesamtspur $\sum_{t=1}^{\ell} q_t^T p_t + \sum_{s} q_s p_s = 2 + 0 = 2 \neq 1$, im Widerspruch zu $\operatorname{tr}(\widehat{L}\,\widehat{R} - L R P^{-1}) = \operatorname{tr}(U V) = \Delta_A = 1$.

**hergeleitet (Prosa)** — *Begründung von Teil 3:* Nach Teil 1 gilt $q_{u_j}^T B_{u_j} = 0$, also $q_{u_j}^T \alpha_j = 0$ ($j = 1, 2$). Da $(q_{u_1}, q_{u_2})$ eine Basis von $K^2$ ist, sind auch $(\alpha_1, \alpha_2)$ linear unabhängig (Basis von $K^2$). Für eine beliebige Dualzeile $(y, C, p)$ lauten die gemischten Gleichungen bei $u_1$ und $u_2$:
$$(y^T \alpha_j)(v^T C A_{u_j}) + p \, q_{u_j}^T = 0 \qquad (j = 1, 2).$$
Wegen $P_0 = \operatorname{im}(A_{u_1}) = \operatorname{im}(A_{u_2})$ existiert $G \in \mathrm{GL}_2(K)$ mit $A_{u_2} = A_{u_1} G$. Da $y \neq 0$ und $(\alpha_1, \alpha_2)$ eine Basis von $K^2$ ist, ist mindestens einer der Skalare $y^T \alpha_j$ ungleich Null. Aus der obigen Gleichung folgt zunächst:
- Wenn $y^T \alpha_1 = 0$, so $p\, q_{u_1}^T = 0 \implies p = 0$, und mit $y^T \alpha_2 \neq 0$ folgt $v^T C A_{u_2} = 0$, also $v^T C A_0 = 0$.
- Wenn beide $y^T \alpha_1 \neq 0$ und $y^T \alpha_2 \neq 0$, liefert Multiplikation der ersten Gleichung von rechts mit $G$ und Vergleich mit der zweiten:
  $$p \Big(\frac{1}{y^T \alpha_1} q_{u_1}^T G - \frac{1}{y^T \alpha_2} q_{u_2}^T\Big) = 0.$$
  Um auszuschließen, dass $q_{u_1}^T G$ kollinear zu $q_{u_2}^T$ ist, wertet man die Kerngleichungen für $C_{u_1}$ und $C_{u_2}$ aus:
  $$\alpha_1 (v^T C_{u_1} A_{u_1}) = I_2 - p_{u_1} q_{u_1}^T, \qquad \alpha_2 (v^T C_{u_1} A_{u_1} G) = - p_{u_1} q_{u_2}^T.$$
  Da $\operatorname{rk}(I_2 - p_{u_1} q_{u_1}^T) = 1$ mit Bild $\ker(q_{u_1}^T) = K \alpha_1$ und Kern $K p_{u_1}$ gilt, folgt aus $q_{u_2}^T p_{u_1} = 0$, dass $v^T C_{u_1} A_{u_1} = \gamma_1 q_{u_2}^T$ mit $\gamma_1 \neq 0$. Einsetzen in die zweite Gleichung gibt $\alpha_2 \gamma_1 (q_{u_2}^T G) = - p_{u_1} q_{u_2}^T$. Weil sowohl $K \alpha_2$ als auch $K p_{u_1}$ der eindimensionale Raum $\ker(q_{u_2}^T) \subseteq K^2$ sind, folgt $q_{u_2}^T G \in K^\times q_{u_2}^T$. Symmetrisch liefert $C_{u_2}$ die Beziehung $q_{u_1}^T G \in K^\times q_{u_1}^T$. Damit sind $q_{u_1}^T G$ und $q_{u_2}^T$ stets linear unabhängig; der Klammerausdruck verschwindet niemals, und es folgt zwingend $p = 0$ sowie $v^T C A_0 = 0$ für jede gemischt-orthogonale Dualzeile.

**hergeleitet (Prosa)** — *Tragweite von Satz 4.4:*
- Alle $3\,168$ Kerne bei $m = 4, \mathbb{F}_2$ und alle $354\,240$ Kerne bei $m = 5, \mathbb{F}_2$ sind Same-Anchor-Kerne und werden damit durch Satz 4.4 auf einen Schlag **ohne Spaltenspann-Rechnung** ausgeschlossen.
- Die Daten in Tabelle 2.2 bestätigen die Schärfe von Satz 4.4 genau: über $\mathbb{F}_{10007}$ erreichen Same-Anchor-Kerne bei $m = 4, 5, 6, 7, 8$ zwar den vollen Spaltenspann $\dim \mathcal{C}_{\mathrm{adm}} = 4m - 3$, aber ihr dualer Zeilenspann erreicht exakt $\dim \mathcal{R}_{\mathrm{adm}} = 4m - 4 = d_{\mathrm{req}} - 1$ mit `hpa = 0`.
- Sobald die beiden Rang-1-Anker jedoch **verschieden** gewählt werden (`m8_F10007_2verschAnker`), oder sobald **gar kein** Rang-1-$B_u$-Block existiert (`m4_F5_alle_rkB2`, `m4_F10007_alle_rkB2`, `m7/m8_summe_4rk2+*`), greift Satz 4.4 nicht mehr — und tatsächlich springen **beide** Spanns auf den vollen Kernrang $d_{\mathrm{req}}$ (`hqa = 1, hpa = 1`).

### Satz 4.5 (Verbot doppelter $(P, Q)$-Anker bei der Erweiterung exakter Basen, $\Delta_A = 1$)

**hergeleitet (Prosa)** — Sei $\mathcal{K}$ ein $\Delta_A = 1$-Kernsystem der Länge $\ell = m + 2$ mit $\dim \operatorname{span}(p_1, \dots, p_\ell) = 2$. Wählt man zwei Indizes $u_1, u_2$ mit linear unabhängigen $p_{u_1}, p_{u_2}$ und eliminiert $C_{u_1}, C_{u_2}$ aus den übrigen $m$ Matrizen $C_t$ durch $C_t^{\mathrm{ex}} := C_t - \lambda_{t,1} C_{u_1} - \lambda_{t,2} C_{u_2}$ (wobei $p_t = \lambda_{t,1} p_{u_1} + \lambda_{t,2} p_{u_2}$), so bilden $(A_t, B_t, C_t^{\mathrm{ex}})_{t \notin \{u_1, u_2\}}$ ein streng exaktes Kernsystem der Länge $m$. Keiner der beiden Anker $u \in \{u_1, u_2\}$ mit $\operatorname{rk}(B_u) = 2$ kann dabei dasselbe Paar $(P_u, Q_u) = (\operatorname{im}(A_u), \operatorname{im}(B_u^T))$ besitzen wie einer der $m$ exakten Basisblöcke $t_0 \notin \{u_1, u_2\}$.

**hergeleitet (Prosa)** — *Begründung:* Angenommen, für einen Anker $u \in \{u_1, u_2\}$ und einen Basisblock $t_0 \notin \{u_1, u_2\}$ mit $\operatorname{rk}(B_u) = \operatorname{rk}(B_{t_0}) = 2$ gälte $(P_u, Q_u) = (P_{t_0}, Q_{t_0})$, also $A_u = A_{t_0} G$ und $B_u = H B_{t_0}$ mit $G, H \in \mathrm{GL}_2(K)$. Dann liefert die Kerngleichung bei $s = u$:
$$I_2 - p_u q_u^T = B_u C_u A_u = H B_{t_0} C_u A_{t_0} G = -(H p_u)(q_{t_0}^T G).$$
Da die rechte Seite höchstens Rang $1$ hat, gilt $\operatorname{rk}(I_2 - p_u q_u^T) = 1$, also $q_u^T p_u = 1$ und $(I_2 - p_u q_u^T) p_u = 0$. Daraus folgt $(H p_u)(q_{t_0}^T G p_u) = 0$; wegen $H \in \mathrm{GL}_2(K)$ und $p_u \neq 0$ ist $H p_u \neq 0$, also zwingend $q_{t_0}^T G p_u = 0$. Setzt man nun den zweiten Anker $u' \in \{u_1, u_2\} \setminus \{u\}$ (es gilt $u' \notin \{u, t_0\}$) in die Gleichung $B_u C_{u'} A_u = H B_{t_0} C_{u'} A_{t_0} G$ ein, so erhält man
$$-p_{u'} q_u^T = -(H p_{u'})(q_{t_0}^T G).$$
Rechtsmultiplikation mit $p_u$ ergibt $-p_{u'} \cdot (q_u^T p_u) = -(H p_{u'}) \cdot (q_{t_0}^T G p_u)$, also $-p_{u'} \cdot 1 = 0$, im Widerspruch zur linearen Unabhängigkeit von $(p_{u_1}, p_{u_2})$. (Damit ist auch ein Paar zweier identischer Rang-2-$B$-Anker $u_1, u_2$ abgedeckt, denn für ein solches Paar müsste $B_{u_1} C_t^{\mathrm{ex}} A_{u_1} = 0$ für alle $m$ Basisblöcke gelten, also wäre $(P_{u_1}, Q_{u_1})$ bereits ein neuer Rang-2-$B$-Anker der exakten Basis. Da `defekt_eins_m5_f2.py` für alle $240$ exakten $m = 5$-Bahnen über $\mathbb{F}_2$ genau $0$ neue Rang-2-$B$-Anker findet, ist die Vollständigkeit der Enumeration aller $354\,240$ Kerne bei $m = 5, \mathbb{F}_2$ vollständig gesichert.)

### Satz 4.6 (Unendliche Vollrang-Familie mit `rk1B = 0` für $m = 4$ und alle $m \ge 7$ über $\mathbb{F}_p, p \ge 5$)

**hergeleitet (Prosa)** — Für jeden Primkörper $K = \mathbb{F}_p$ mit $p \ge 5$ (und generisch über $\mathbb{Q}$) sowie für $m = 4$ und **jedes** $m \ge 7$ existiert ein $\Delta_A = 1, \ell = m + 2$-Kernsystem $\mathcal{K}_m$ mit ausschließlich Rang-2-Matrizen $B_u$ (`rk1B = 0`), das den vollen Kernrang auf **beiden** Seiten erreicht:
$$\dim \mathcal{C}_{\mathrm{adm}}(\mathcal{K}_m) = \dim \mathcal{R}_{\mathrm{adm}}(\mathcal{K}_m) = 6m + 1 - 2\ell = 4m - 3.$$

**hergeleitet (Prosa)** — *Begründung:*
1. **Basisbaustein $m_1 = 4, \ell_1 = 6$ (`build_m4_all_rk2_family` in `suche_delta1.py`):** Auf dem exakten Orbit-0-Kern $(A^{\mathrm{ex}}_u, B^{\mathrm{ex}}_u, C^{\mathrm{ex}}_u)_{u=1}^4$ existieren über jedem $\mathbb{F}_p$ ($p \ge 5$) die beiden $1$-parametrigen Rang-2-$B$-Ankerfamilien ($t \notin \{0, 1\}$, $s \neq 0$):
   $$A^{(1)}(t) = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ t & t \end{pmatrix},\; B^{(1)}(t) = \begin{pmatrix} 1 & 0 & \frac{t}{t-1} & 0 \\ 0 & 1 & 0 & \frac{t}{t-1} \end{pmatrix}; \qquad A^{(2)}(s) = \begin{pmatrix} 1 & 0 \\ s & 0 \\ 0 & 1 \end{pmatrix},\; B^{(2)}(s) = \begin{pmatrix} 1 & -s & 0 & 0 \\ 0 & 0 & 1 & -s \end{pmatrix}.$$
   Für alle $u \in \{1..4\}$ liegen die $2 \times 2$-Matrizen $B^{(j)} C^{\mathrm{ex}}_u A^{(j)}$ jeweils in einem eindimensionalen Skalarvielfachen-Raum einer regulären Matrix $M^{(j)}_0$, sodass die Lösung des linearen Systems für $(C_0, C_1)$ und die anschließende Rahmenanpassung $(A_u, B_u) \mapsto (A_u H_u^{-1}, H_u B_u)$ ein echtes $\Delta_A = 1, \ell = 6$-Kernsystem mit allen sechs $\operatorname{rk}(B_u) = 2$ liefert. Für $p = 5$ (vollständige Auswertung über alle $31$ Punkte von $\mathbb{P}^2(\mathbb{F}_5)$ und $6$ Punkte von $\mathbb{P}^1(\mathbb{F}_5)$) und für $p = 10007$ wurden explizite $13$-elementige Basen zulässiger Spalten und zulässiger Dualzeilen verifiziert (`13/13` auf beiden Seiten).
2. **Direktsummen-Additivität:** Sei $\mathcal{K}_1$ ein $\Delta_A = 1$-Kern der Breite $m_1, \ell_1 = m_1 + 2$ und $\mathcal{K}_2$ ein exakter $\Delta_A = 0$-Kern der Breite $m_2 \ge 3, \ell_2 = m_2$ aus einem echten Hopcroft–Kerr-Verfahren des Rangs $5 m_2$. Bildet man die Block-Direktsumme $\mathcal{K} = \mathcal{K}_1 \oplus \mathcal{K}_2$ der Breite $m = m_1 + m_2$ und Länge $\ell = \ell_1 + \ell_2 = m + 2$ (mit $U_t^{(2)} = 0, V_u^{(2)} = 0$), so bleibt $\Delta_A = 1$ erhalten und alle Blöcke behalten $\operatorname{rk}(B_u) = 2$. Jede zulässige Spalte $(x, B^{(1)}, q)$ von $\mathcal{K}_1$ (mit Dualzeile $(y, C^{(1)}, p)$) bettet durch Nullauffüllung im $m_2$-Block als zulässige Spalte $(x, [B^{(1)} \mid 0], q)$ von $\mathcal{K}$ ein; jede zulässige Spalte $(x, B^{(2)}, 0)$ von $\mathcal{K}_2$ (mit Dualzeile $(y, C^{(2)}, 0)$) bettet durch Nullauffüllung im $m_1$-Block als zulässige Spalte $(x, [0 \mid B^{(2)}], 0)$ von $\mathcal{K}$ ein (da $q = 0$ bzw. $p = 0$ die Terme $U_t^{(1)} q$ und $p V_u^{(1)}$ annulliert). Weil beide Einbettungen in disjunkten Koordinatenblöcken von $K^{6m_1} \oplus K^{6m_2} \oplus K$ liegen, folgt:
   $$\dim \mathcal{C}_{\mathrm{adm}}(\mathcal{K}_1 \oplus \mathcal{K}_2) \ge \dim \mathcal{C}_{\mathrm{adm}}(\mathcal{K}_1) + \dim \mathcal{C}_{\mathrm{adm}}(\mathcal{K}_2),$$
   und symmetrisch für $\mathcal{R}_{\mathrm{adm}}$.
3. **Alle $m \ge 7$:** Jedes $m_2 \ge 3$ lässt sich als nichtnegative ganzzahlige Kombination aus $\{3, 4, 5\}$ schreiben; für $m_2 \in \{3, 4, 5\}$ liefert das über $\mathbb{Z}$ definierte Hopcroft–Kerr-Verfahren ein exaktes Kernsystem mit $\dim \mathcal{C}_{\mathrm{adm}}(\mathcal{K}_2) = \dim \mathcal{R}_{\mathrm{adm}}(\mathcal{K}_2) = 4 m_2$ über jedem Körper $K$ (wegen $\widehat{R} \widehat{L} = I_{6m_2}$). Mit $m_1 = 4$ folgt für jedes $m = 4 + m_2 \ge 7$:
   $$\dim \mathcal{C}_{\mathrm{adm}}(\mathcal{K}_m) \ge 13 + 4(m - 4) = 4m - 3 = d_{\mathrm{req}}, \qquad \dim \mathcal{R}_{\mathrm{adm}}(\mathcal{K}_m) \ge 13 + 4(m - 4) = 4m - 3 = d_{\mathrm{req}},$$
   und mit Satz 4.1 steht Gleichheit auf beiden Seiten.

### 4.7 Diagnose: Warum der lineare Ergänzungstest allein bei $\Delta_A = 1$ nicht ausreicht

**hergeleitet (Prosa)** — Die Vollrang-Zeugen aus Satz 4.6 und Tabelle 2.2 zeigen präzise, welche Information der lineare Ergänzungstest aus §6.3 der Wegekarte verwirft:
1. **Fehlende $(1,1)$-Kreuzorthogonalität:** Der Test fordert zu jeder Spalte $s$ nur **irgendeine** individuelle Dualzeile $(y_s, C_s, p_s)$ mit $y_s^T B_s C_s x_s + p_s q_s = 1$, erzwingt aber nicht die paarweise Orthogonalität $y_s^T B_{s'} C_s x_{s'} + p_s q_{s'} = 0$ für $s \neq s'$. Bei allen geprüften Vollrang-Zeugen sind rund die Hälfte aller $(1,1)$-Kreuzblöcke ungleich Null (`82/156`, `78/156`, `66/156`, `136/272`, `409/812`).
2. **Fehlende globale Spur- und Syzygie-Kopplung:** Die vollständige Invertierbarkeit $\widehat{L} \widehat{R} = I_{6m+1}$ erzwingt zusätzlich die globale Spurbedingung $\sum_{t \in \Omega} q_t^T p_t + \sum_{s \notin \Omega} q_s p_s = 1$ sowie die globalen Syzygien $L p = 0$ und $q^T R = 0$ (für `m4_F5_alle_rkB2` wurde sogar zufällig die Summe $4 + 2 \equiv 1 \pmod 5$ getroffen, und dennoch scheitert das System an den $(1,1)$-Kreuzblöcken).
3. **Verlust der bilinear-algebraischen Kopplung im Rang-1-Rest:** Der Test betrachtet den linearen Spann aller zulässigen Spalten $(x_s \otimes B_s, q_s)$, anstatt zu fragen, ob eine $d_{\mathrm{req}}$-elementige **biorthogonale** Teilmenge aus Rang-1-Spalten und Rang-1-Dualzeilen existiert.

**offen** — Es bleibt offen, ob eine Verschärfung des Tests um (a) die globale Spur-/Syzygiebedingung oder (b) eine quadratische / biorthogonale Bündelung im Rang-1-Komplement oder (c) direkte Ausnutzung der Blockgleichungen bei $\Delta_A = 0$ (wo bislang gar keine $\ell = m + 1$-Kerne gefunden wurden) zu einer allgemeinen Schranke für $\ell \le m + \Delta_A$ führt.

---

## 5. Gegenbeispiel- und Brent-Prüfung (Ziel 4)

**hergeleitet (Prosa)** — Es wurde **kein** vollständiges Brent-Verfahren mit $\ell > m + \Delta_A$ (also $r < 5m$) gefunden. Jede in Abschnitt 2 gefundene Verletzung der erhofften Spann-Obergrenze ($\dim \mathcal{C}_{\mathrm{adm}} = d_{\mathrm{req}}$ bzw. $\dim \mathcal{R}_{\mathrm{adm}} = d_{\mathrm{req}}$) wurde mittels `verify_explicit_full_rank_witness` in `suche_delta1.py` explizit gegen alle gemischten Gleichungen, die Diagonaleinträge, die globale Spurbedingung und alle $d_{\mathrm{req}}(d_{\mathrm{req}} - 1)$ Kreuzblöcke der vollen Brent-Gleichungen geprüft:

| Zeuge | $m$ | $K$ | `rk1B` | Verifizierte Basis | Kernspur + R1-Spur (Soll $1$) | Nichtnull $(1,1)$-Kreuzblöcke | Brent-Verfahren? |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `m=4 F_5 alle-rkB2` | $4$ | $\mathbb{F}_5$ | $0$ | $13/13$ Spalten & $13/13$ Dualzeilen | $4 + 2 \equiv 1 \pmod 5$ | $82 / 156$ | **Nein** |
| `m=4 F_10007 alle-rkB2` | $4$ | $\mathbb{F}_{10007}$ | $0$ | $13/13$ Spalten & $13/13$ Dualzeilen | $4714 + 5856 \equiv 563$ | $78 / 156$ | **Nein** |
| `m=4 F_10007 4-Zyklus` | $4$ | $\mathbb{F}_{10007}$ | $2$ | $13/13$ Spalten | $2 + 0 = 2$ | $66 / 156$ | **Nein** |
| `m=5 F_10007 Orbit24-Lift` | $5$ | $\mathbb{F}_{10007}$ | $2$ | $17/17$ Spalten | $2 + 0 = 2$ | $136 / 272$ | **Nein** |
| `m=8 F_10007 2-versch-Anker` | $8$ | $\mathbb{F}_{10007}$ | $2$ | $29/29$ Spalten & $29/29$ Dualzeilen | $2 + 0 = 2$ | $409 / 812$ | **Nein** |

---

## 6. Skripte, Reproduzierbarkeit und Rohausgaben

**hergeleitet (Prosa)** — Alle Berechnungen liegen als reproduzierbare Python-Skripte unter `erkundung/abflachung-bloecke/allgemein/` vor:
- `span_engine.py`: Gemeinsame Engine für exakte Arithmetik über $\mathbb{F}_p$, Kernverifikation, Extraktion aus Brent-Verfahren, vollständige $\mathbb{P}^2/\mathbb{P}^1$-Enumeration ($p \le 7$), determinantal-resultantenbasierte Nullstellensuche ($p > 7$) inkl. $\gcd$-Quotienten-Resultante sowie Berechnung von $\dim R_0$, $\dim \mathcal{C}_{\mathrm{all}}$, $\dim \mathcal{C}_{\mathrm{adm}}$ und $\dim \mathcal{R}_{\mathrm{adm}}$.
- `positivkontrollen.py` $\to$ `positivkontrollen_ausgabe.txt` ($11{,}33\text{ s}$): Alle $30$ HK71- und HK71-split-Positivkontrollen ($m = 4..8, \Delta_A \in \{0, 1\}, K \in \{\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}\}$) sowie alle $30$ $\dim W_0 = 11$-Kerne aus `w0_m6_f2.txt`.
- `suche_delta0.py` $\to$ `suche_delta0_ausgabe.txt` ($336{,}81\text{ s}$): Vollständige $m = 7$-Erweiterung der $30$ $\dim W_0 = 11$-Kerne über $\mathbb{F}_2$, Low-$\dim F$-Beam-Suchen für $\Delta_A = 0, \ell = m + 1$ ($m = 6, 7, 8$; $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_{10007}$) sowie Spanns nicht-HK71-exakter Kerne.
- `defekt_eins_m5_f2.py` $\to$ `ergaenzung_m5_f2.txt` ($546{,}83\text{ s}$): Vollständige Enumeration aller $354\,240$ Defekt-eins-Kerne bei $m = 5, \mathbb{F}_2, \Delta_A = 1, \ell = 7$ über alle $240$ exakten Bahnen.
- `suche_delta1.py` $\to$ `suche_delta1_ausgabe.txt` ($86{,}73\text{ s}$): Konstruktion, Auswertung und explizite Zeugen-/Brent-Prüfung aller $\Delta_A = 1, \ell = m + 2$-Familien ($m = 4..8$; $\mathbb{F}_2, \mathbb{F}_3, \mathbb{F}_5, \mathbb{F}_{10007}$), inklusive der universellen $2$-parametrigen `alle_rkB2`-Familie, der irreduziblen Zyklen/Lifts, der direkten Summen und der 2-verschiedene-Anker-Konstruktion bei $m = 8$.

**hergeleitet (Prosa)** — Aufruf der Skripte aus dem Repo-Wurzelverzeichnis:
```bash
python3 -u -I -B erkundung/abflachung-bloecke/allgemein/positivkontrollen.py
python3 -u -I -B erkundung/abflachung-bloecke/allgemein/suche_delta0.py
python3 -u -I -B erkundung/abflachung-bloecke/allgemein/defekt_eins_m5_f2.py
python3 -u -I -B erkundung/abflachung-bloecke/allgemein/suche_delta1.py
```

### 6.1 Rohausgabe `positivkontrollen_ausgabe.txt`

```text
=== POSITIVKONTROLLEN: Echte Hopcroft-Kerr-Verfahren (Delta_A = 0 und Delta_A = 1) ===
Verfahren             m K       Delta ell dim_R0 dim_col dim_adm  req Status
HK71                  4 F_2         0   4      8      16      16   16     OK
HK71                  4 F_3         0   4      8      16      16   16     OK
HK71                  4 F_10007     0   4      8      16      16   16     OK
HK71-split            4 F_2         1   4      8      17      17   17     OK
HK71-split            4 F_3         1   4      8      17      17   17     OK
HK71-split            4 F_10007     1   4      8      17      17   17     OK
HK71                  5 F_2         0   5     10      20      20   20     OK
HK71                  5 F_3         0   5     10      20      20   20     OK
HK71                  5 F_10007     0   5     10      20      20   20     OK
HK71-split            5 F_2         1   5     10      21      21   21     OK
HK71-split            5 F_3         1   5     10      21      21   21     OK
HK71-split            5 F_10007     1   5     10      21      21   21     OK
HK71                  6 F_2         0   6     12      24      24   24     OK
HK71                  6 F_3         0   6     12      24      24   24     OK
HK71                  6 F_10007     0   6     12      24      24   24     OK
HK71-split            6 F_2         1   6     12      25      25   25     OK
HK71-split            6 F_3         1   6     12      25      25   25     OK
HK71-split            6 F_10007     1   6     12      25      25   25     OK
HK71                  7 F_2         0   7     14      28      28   28     OK
HK71                  7 F_3         0   7     14      28      28   28     OK
HK71                  7 F_10007     0   7     14      28      28   28     OK
HK71-split            7 F_2         1   7     14      29      29   29     OK
HK71-split            7 F_3         1   7     14      29      29   29     OK
HK71-split            7 F_10007     1   7     14      29      29   29     OK
HK71                  8 F_2         0   8     16      32      32   32     OK
HK71                  8 F_3         0   8     16      32      32   32     OK
HK71                  8 F_10007     0   8     16      32      32   32     OK
HK71-split            8 F_2         1   8     16      33      33   33     OK
HK71-split            8 F_3         1   8     16      33      33   33     OK
HK71-split            8 F_10007     1   8     16      33      33   33     OK

=== ZUSATZKONTROLLE: Alle 30 exakten dim W_0 = 11 Kerne (m=6, Delta_A=0, ell=6, F_2) ===
Anzahl Kerne: 30, (dim_R0, dim_col, dim_adm): {(12, 24, 24): 30} (req=24)
Laufzeit: 11.33 s
```

### 6.2 Rohausgabe `suche_delta0_ausgabe.txt`

```text
=== TEIL 1: Erschoepfende m=7-Erweiterung aller 30 dim W_0=11 Kerne (m=6, F_2) ===
  Fortschritt m=7 F_2: 10/30 Kerne, ext7(<=20)=7680, stufe8_filter=0, treffer=0 (65.7s)
  Fortschritt m=7 F_2: 20/30 Kerne, ext7(<=20)=15360, stufe8_filter=0, treffer=0 (127.2s)
  Fortschritt m=7 F_2: 30/30 Kerne, ext7(<=20)=23040, stufe8_filter=0, treffer=0 (198.2s)
[m=7, F_2] Alle 30 dim W_0=11 Kerne (dim F=17) -> Stufe 7 (dim F<=20): 23040 vertraeglich ({20: 23040}); Stufe 8 nach C_8-Filter getestet: 0, Treffer ell=8: 0 (198.22s)

=== TEIL 2: Low-dim-F Beam-Suche nach Delta_A=0, ell=m+1 (m=6,7,8; F_2, F_3, F_10007) ===
[Beam Delta=0] m=6, F_3    : max_ell=6/7, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 9, 5: 11, 6: 12}, hits(ell=m+1)=0 (8.41s)
[Beam Delta=0] m=6, F_10007: max_ell=6/7, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 9, 5: 11, 6: 12}, hits(ell=m+1)=0 (13.18s)
[Beam Delta=0] m=7, F_2    : max_ell=6/8, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 9, 5: 11, 6: 12}, hits(ell=m+1)=0 (10.20s)
[Beam Delta=0] m=7, F_3    : max_ell=7/8, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 9, 5: 11, 6: 12, 7: 14}, hits(ell=m+1)=0 (14.44s)
[Beam Delta=0] m=7, F_10007: max_ell=6/8, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 8, 5: 11, 6: 13}, hits(ell=m+1)=0 (23.64s)
[Beam Delta=0] m=8, F_2    : max_ell=7/9, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 8, 5: 11, 6: 13, 7: 14}, hits(ell=m+1)=0 (17.29s)
[Beam Delta=0] m=8, F_3    : max_ell=7/9, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 9, 5: 11, 6: 12, 7: 15}, hits(ell=m+1)=0 (17.47s)
[Beam Delta=0] m=8, F_10007: max_ell=8/9, min_dim_W0_by_stage={1: 3, 2: 5, 3: 6, 4: 8, 5: 11, 6: 13, 7: 14, 8: 16}, hits(ell=m+1)=0 (22.83s)

=== TEIL 3: Ergaenzungsspann fuer nicht-HK71 exakte Kerne (Delta_A=0, ell=m) ===
  m=6, F_3    : (dim_W0, dim_R0, dim_col, dim_adm, req) = [(12, 12, 24, 24, 24), (12, 12, 24, 24, 24), (12, 12, 24, 24, 24)]
  m=6, F_10007: (dim_W0, dim_R0, dim_col, dim_adm, req) = [(12, 12, 24, 24, 24), (12, 12, 24, 24, 24), (12, 12, 24, 24, 24)]
  m=7, F_3    : (dim_W0, dim_R0, dim_col, dim_adm, req) = [(14, 14, 28, 28, 28), (14, 14, 28, 28, 28)]
  m=8, F_10007: (dim_W0, dim_R0, dim_col, dim_adm, req) = [(16, 16, 32, 32, 32)]
Gesamtlaufzeit: 336.81 s
```

### 6.3 Rohausgabe `ergaenzung_m5_f2.txt`

```text
=== VOLLSTAENDIGE ENUMERATION m=5, F_2, Delta_A=1, ell=7 (req=17) ===
Exakte Bahnen: 240; neue Rang-2-B-Anker: 0; Bahnen mit Rang-1-B-Anker: 60
Kerne gesamt: 354240
Profile (Anzahl Rang-1-B, Kernspur q^T p): {(2, 0): 354240}
dim_col Histogramm: {8: 7920, 9: 14400, 10: 55440, 11: 34560, 12: 86400, 14: 155520}
dim_adm Histogramm: {7: 5760, 8: 38160, 9: 8640, 10: 25200, 11: 34560, 12: 86400, 14: 155520}
MAX dim_adm = 14 / req = 17
Detail (dim_R0, dim_col, dim_adm, has_q_col, has_q_adm): Kerne:
  (3, 9, 7, True, True): 5760
  (4, 8, 8, False, False): 7920
  (4, 9, 9, True, True): 8640
  (4, 10, 8, True, False): 30240
  (5, 10, 10, False, False): 25200
  (5, 11, 11, True, True): 34560
  (6, 12, 12, False, False): 86400
  (7, 14, 14, False, False): 155520
Laufzeit: 546.83 s
```

### 6.4 Rohausgabe `suche_delta1_ausgabe.txt`

```text
=== DELTA_A = 1, ell = m + 2 ERGAENZUNGSSPANNE (m = 4..8; F_2, F_3, F_5, F_10007) ===
m4_F2_vollst_max (3168 Kerne)        m=4 F_2     ell= 6 rk1B=2 n=3168    | R0= 5 col=10 col_adm=10 row_adm= 9 / req=13 (hqa=0, hpa=0)
m4_F3_alle_rkB2 (rk1B=0)             m=4 F_3     ell= 6 rk1B=0 n=10+     | R0= 5 col=10 col_adm=10 row_adm=11 / req=13 (hqa=0, hpa=1)
m4_F3_4zyklus (rk1B=2)               m=4 F_3     ell= 6 rk1B=2 n=66      | R0= 6 col=12 col_adm=12 row_adm= 9 / req=13 (hqa=0, hpa=0)
m4_F5_alle_rkB2 (rk1B=0)             m=4 F_5     ell= 6 rk1B=0 n=7       | R0= 6 col=13 col_adm=13 row_adm=13 / req=13 (hqa=1, hpa=1)
  [Expliziter Zeuge m=4 F_5 alle-rkB2] 13/13 unabhaengige zulaessige Spalten+Zeilen direkt verifiziert; Kernspur=4, Rang-1-Spur=2, Summe=1 (Soll 1); nichtnull (1,1)-Kreuzbloecke=82/156 -> KEIN Brent-Verfahren.
  [Expliziter Dual-Zeuge m=4 F_5 alle-rkB2] 13/13 unabhaengige zulaessige DUALZEILEN direkt verifiziert (p_s != 0 vorhanden: True).
m4_F10007_alle_rkB2 (rk1B=0)         m=4 F_10007 ell= 6 rk1B=0 n=1       | R0= 6 col=13 col_adm=13 row_adm=13 / req=13 (hqa=1, hpa=1)
  [Expliziter Zeuge m=4 F_10007 alle-rkB2] 13/13 unabhaengige zulaessige Spalten+Zeilen direkt verifiziert; Kernspur=4714, Rang-1-Spur=5856, Summe=563 (Soll 1); nichtnull (1,1)-Kreuzbloecke=78/156 -> KEIN Brent-Verfahren.
  [Expliziter Dual-Zeuge m=4 F_10007 alle-rkB2] 13/13 unabhaengige zulaessige DUALZEILEN direkt verifiziert (p_s != 0 vorhanden: True).
m4_F10007_4zyklus (rk1B=2)           m=4 F_10007 ell= 6 rk1B=2 n=25      | R0= 6 col=13 col_adm=13 row_adm=12 / req=13 (hqa=1, hpa=0)
  [Expliziter Zeuge m=4 F_10007 4-Zyklus] 13/13 unabhaengige zulaessige Spalten+Zeilen direkt verifiziert; Kernspur=2, Rang-1-Spur=0, Summe=2 (Soll 1); nichtnull (1,1)-Kreuzbloecke=66/156 -> KEIN Brent-Verfahren.
m5_F2_Orbit24 (vollst. 354240->14)   m=5 F_2     ell= 7 rk1B=2 n=2       | R0= 6 col=12 col_adm=12 row_adm=11 / req=17 (hqa=0, hpa=0)
m5_F3_Orbit24_Zlift (rk1B=2)         m=5 F_3     ell= 7 rk1B=2 n=56      | R0= 6 col=14 col_adm=14 row_adm=16 / req=17 (hqa=1, hpa=0)
m5_F5_Orbit24_Zlift (rk1B=2)         m=5 F_5     ell= 7 rk1B=2 n=59      | R0= 8 col=17 col_adm=17 row_adm=16 / req=17 (hqa=1, hpa=0)
m5_F10007_Orbit24_Zlift (rk1B=2)     m=5 F_10007 ell= 7 rk1B=2 n=15      | R0= 8 col=17 col_adm=17 row_adm=16 / req=17 (hqa=1, hpa=0)
  [Expliziter Zeuge m=5 F_10007 Orbit24-Lift] 17/17 unabhaengige zulaessige Spalten+Zeilen direkt verifiziert; Kernspur=2, Rang-1-Spur=0, Summe=2 (Soll 1); nichtnull (1,1)-Kreuzbloecke=136/272 -> KEIN Brent-Verfahren.
m6_F2_aus_dimW0_11 (rk1B=2)          m=6 F_2     ell= 8 rk1B=2 n=7       | R0= 9 col=18 col_adm=18 row_adm=16 / req=21 (hqa=0, hpa=0)
m6_F3_6zyklus (rk1B=2)               m=6 F_3     ell= 8 rk1B=2 n=15      | R0= 9 col=18 col_adm=18 row_adm=18 / req=21 (hqa=0, hpa=0)
m6_F5_6zyklus (rk1B=2)               m=6 F_5     ell= 8 rk1B=2 n=34      | R0= 9 col=20 col_adm=20 row_adm=20 / req=21 (hqa=1, hpa=0)
m6_F10007_6zyklus (rk1B=2)           m=6 F_10007 ell= 8 rk1B=2 n=15      | R0=10 col=21 col_adm=21 row_adm=20 / req=21 (hqa=1, hpa=0)
m7_F2_summe_4+3 (rk1B=2)             m=7 F_2     ell= 9 rk1B=2 n=1       | R0=11 col=22 col_adm=22 row_adm=20 / req=25 (hqa=0, hpa=0)
m7_F3_summe_4+3 (rk1B=2)             m=7 F_3     ell= 9 rk1B=2 n=1       | R0=12 col=24 col_adm=24 row_adm=21 / req=25 (hqa=0, hpa=0)
m7_F3_summe_4rk2+3 (rk1B=0)          m=7 F_3     ell= 9 rk1B=0 n=1       | R0=11 col=22 col_adm=22 row_adm=23 / req=25 (hqa=0, hpa=1)
m7_F5_summe_4rk2+3 (rk1B=0)          m=7 F_5     ell= 9 rk1B=0 n=1       | R0=12 col=25 col_adm=25 row_adm=25 / req=25 (hqa=1, hpa=1)
m7_F10007_summe_4+3 (rk1B=2)         m=7 F_10007 ell= 9 rk1B=2 n=1       | R0=12 col=25 col_adm=25 row_adm=24 / req=25 (hqa=1, hpa=0)
m7_F10007_summe_4rk2+3 (rk1B=0)      m=7 F_10007 ell= 9 rk1B=0 n=1       | R0=12 col=25 col_adm=25 row_adm=25 / req=25 (hqa=1, hpa=1)
m8_F2_summe_4+4 (rk1B=2)             m=8 F_2     ell=10 rk1B=2 n=1       | R0=13 col=26 col_adm=26 row_adm=23 / req=29 (hqa=0, hpa=0)
m8_F3_summe_4+4 (rk1B=2)             m=8 F_3     ell=10 rk1B=2 n=1       | R0=14 col=28 col_adm=28 row_adm=25 / req=29 (hqa=0, hpa=0)
m8_F3_summe_4rk2+4 (rk1B=0)          m=8 F_3     ell=10 rk1B=0 n=1       | R0=13 col=26 col_adm=26 row_adm=27 / req=29 (hqa=0, hpa=1)
m8_F5_summe_4rk2+4 (rk1B=0)          m=8 F_5     ell=10 rk1B=0 n=1       | R0=14 col=29 col_adm=29 row_adm=29 / req=29 (hqa=1, hpa=1)
m8_F10007_summe_4rk2+4 (rk1B=0)      m=8 F_10007 ell=10 rk1B=0 n=1       | R0=14 col=29 col_adm=29 row_adm=29 / req=29 (hqa=1, hpa=1)
m8_F10007_8zyklus (rk1B=2)           m=8 F_10007 ell=10 rk1B=2 n=15      | R0=14 col=29 col_adm=29 row_adm=28 / req=29 (hqa=1, hpa=0)
m8_F3_2verschAnker (rk1B=2)          m=8 F_3     ell=10 rk1B=2 n=3       | R0=11 col=27 col_adm=27 row_adm=27 / req=29 (hqa=1, hpa=1)
m8_F10007_2verschAnker (rk1B=2)      m=8 F_10007 ell=10 rk1B=2 n=1       | R0=14 col=29 col_adm=29 row_adm=29 / req=29 (hqa=1, hpa=1)
  [Expliziter Zeuge m=8 F_10007 2-versch-Anker] 29/29 unabhaengige zulaessige Spalten+Zeilen direkt verifiziert; Kernspur=2, Rang-1-Spur=0, Summe=2 (Soll 1); nichtnull (1,1)-Kreuzbloecke=409/812 -> KEIN Brent-Verfahren.
  [Expliziter Dual-Zeuge m=8 F_10007 2-versch-Anker] 29/29 unabhaengige zulaessige DUALZEILEN direkt verifiziert (p_s != 0 vorhanden: True).
Gesamtlaufzeit: 86.73 s
```
