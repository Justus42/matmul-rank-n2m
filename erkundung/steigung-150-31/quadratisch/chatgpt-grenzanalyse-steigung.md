Außerhalb der Stufen, ungeprüft, kein Status.

# Grenzanalyse der Steigungsmethode

**hergeleitet (Prosa)** — Ergebnis: Die zusammengeführte homogene Rangbuchhaltung erreicht weiterhin 591/122 über jedem Körper und 606/125 bei 2 ≠ 0. Die schärferen Paarraumzeilen und Ω-/Y-Budgets schneiden die bisherigen optimalen Gesichter nicht vollständig ab. Für 39/8 ist die projizierte Rangschranke (9) bei 2 ≠ 0 ein quantitativ ausreichender nächster Schritt; ohne weitere Kontrolle des Diagonalkerns und des zweiten Fehlers ist sie in Charakteristik 2 deutlich weniger wirksam. Für 4,9 und 5 reicht selbst das vollständige Verschwinden einzelner bisher zentraler Größen in der untersuchten Relaxation nicht immer aus.

**übernommen (Quelle)** — Lesebasis: ausschließlich die im Auftrag genannten Dateien auf `main` des Repos `Justus42/matmul-rank-n2m`. Die folgenden Kurzbezeichnungen werden durchgehend verwendet; die Blob-IDs identifizieren die gelesenen Fassungen, keine behauptete gemeinsame Commit-ID:

| Kürzel | Datei | Blob-ID, soweit protokolliert |
|---|---|---|
| Auftrag | `erkundung/steigung-150-31/auftrag-chatgpt-grenzanalyse.md` | `7089afc6329fb5ad0d7f34d73fa882620ea7afe8` |
| P18 | `erkundung/steigung-150-31/quadratisch/chatgpt-abgleich-paket-18.md` | `06a3d543ac688e2b91a704f546b2735ba482d67b` |
| EV | `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` | `f92d914d7d2d170a8b269fb5bd724aad08f8aeca` |
| GR | `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` | main, §§0,4–6 |
| CC | `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` | `f6d3a792981934cba0f227ae0be8dda1a798f5d9` |
| R8 | `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` | `64f617eb9b4c6c0747fce8ac881ebd4b44239537` |
| AG | `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` | `e87a41eef078ec70724bd3b09b70373d48f54fb4` |
| BP | `erkundung/steigung-bauplan/bauplan.md` | `66099284f3a2f8eef9a8a08d4e322d772ab50f0b` |
| RP | `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` | `10ebea5591342bb266e09d2c31850e46e205096a` |

**offen** — Keine unabhängige Lean-Ausführung; Angaben über formale Sätze sind aus den zugelassenen Abgleichdateien übernommen. Insbesondere werden dort verlinkte Lean-Dateien nicht als selbst gelesen ausgegeben. Die LP-Zertifikate sind eigenständig rational geprüft, aber keine Existenznachweise für Tensorzerlegungen. Das Repo bleibt unverändert. „Alle Zeilen“ bedeutet hier die expliziten homogenen, universell verwendbaren skalaren Budgets und ihre unmittelbaren Projektionen im angegebenen Variablensystem, nicht sämtliche denkbaren linearen Konsequenzen oder eine vollständige Beschreibung aller möglichen Brent-Profile.

## 0. Rahmen und Notation

**übernommen (Quelle)** — Ein gemeinsamer generischer SC/FE-Rahmen über dem rationalen Funktionenkörper, bei Bedarf nach Konstantenkörpererweiterung. Es gelten $r=R_K(\langle3,2,m\rangle)$ für ein minimales Verfahren bzw. allgemeiner dessen Länge, $x=5r-24m$, $S=JP_1$, $C=K'P_1=K''$, $U=K'\cap F^\Omega$, $U_S=S\cap U$, $H=\{h\in J:a_1h,a_2h\in J\}$, $W=V_0=\{h\in H:a_1h,a_2h\in H\}$. $n=\dim H$, $s=\dim W$, $v=n-s$. $E=\ker(\psi|_H)$, $N=\dim E=n-B$, $T=W\cap E$, $t=\dim T$. $EE$ bezeichnet die Dimension des gemeinsamen Fehlerraums auf $E$ (nicht dessen Menge); $R$ den maximalen gerichteten Rang auf $E$, $\epsilon$ den Rang des ersten und $\sigma$ den Rang des zweiten Fehlers auf dessen Kern, $\nu$ den gerichteten Y-Rang. $L=\dim HP_2$. Die Richtung wird, wie in den Quellen, gut und für alle verwendeten Ränge gemeinsam gewählt.

**hergeleitet (Prosa)** — Wichtig für den Abgleich: $t$ ist nicht $t_\lambda$; letzteres ist ein projizierter Fehlerrang. $u=\dim U$, $u_S=\dim U_S$, $q=\dim P(F^\Omega)=\tau$ mit $P:F^r\to F^r/C$. R8 verwendet an einer Stelle $u=t_\lambda-d_Y$; dafür benutze ich hier $w=t_\lambda-d_Y$, das auch negativ sein darf. $p=t_W=\dim P(b_0W_\lambda)$, nicht der anderswo gleich benannte Abflachungsdefekt. $A$ in RP ist $S\cap L_0$ von Dimension $d$; $A_{\rm R8}=S\cap D_1$ ist der erste zulässige Paarraum, dessen projizierter Kern Dimension $d_\Omega$ hat. $D_S$ ist die Dimension des kleineren Paarraums, $a''_S$ die seines Delta-Kerns. $e_\Omega=\dim(EE|_\Omega)$, $\eta=\dim((EE|_\Omega)\cap Z_H)$, $q_Y$ der globale erste Y-Fehlerrang. Alle Dimensionsvariablen sind nichtnegativ; $d_Y=d-d_\Omega$. Die Variablen in den Tabellen und im Code sind Größen, keine Unterräume.

## 1. Vollständiger Zeilenabgleich im skalaren System

**übernommen (Quelle)** — Klassifikation: **F** = formaler Satz oder formal bereitgestellte Rechnung laut P18 und den von dort berichteten Paketständen; **P** = Prosa der zugelassenen Quellen (auch unmittelbare elementare Konsequenzen, sofern nicht als formaler Satz ausgewiesen); **C** = zusätzliche, nur bedingte Annahme bzw. stratumgebundene Aussage. `alle` bezeichnet charakteristikfrei, `odd` bedeutet $2\ne0$, nicht notwendigerweise endliche oder positive Charakteristik, `two` bedeutet $2=0$. Redundante Zeilen bleiben in der Liste, können im LP aber durch ihre stärkeren Ausgangszeilen ersetzt werden.

### 1.1 Defekte, Dimensionen und Grundbudgets

| Zeile (Gleichungen als zwei Ungleichungen lesbar) | Herkunft | Art/Char. |
|---|---|---|
| $x=v+g+2d+2e+h^*$ (DIM1) | P18 §4, BP S-09, RP (3) | F/alle |
| $5s=3m-8x+10g+15d+15e+5h^*$ (DIM2) | ebenda | F/alle |
| $n=s+v$; $5n=3m-3x+5g+5d+5e$ (DIM3) | Definition bzw. Addition von DIM1/2 | F/P, alle |
| $v,g,d,e,h^*,x\ge0$ | BP S-08, P18 §4 | F/alle |
| $\dim K'=r-3m$, $\dim S=r-3m-g$, $\rho_J=3m-\dim S$, $\dim C=3m+g+d$ | BP S-07–09; RP (1) | F/P, alle |
| $h^*=\rho_J-3n+s$; $2n\le\rho_J$ | Koszul; $Z_H\subseteq Z$, RP §0 | F/P, alle |
| $0\le s\le n\le m$; $g+2d\le x$ | Definition, DIM1 | P/alle |
| $s\le 3g+6d$; $s\le2(\epsilon+\sigma)$ | RP §0(3) | P/alle |
| $s\le6\epsilon_{\rm gemeinsam}$, $\epsilon_{\rm gemeinsam}\le3(g+d)$ | BP S-13, S-16–20, ursprünglicher gemeinsamer Fehlerraum | P/odd (S-13 alle) |
| $\dim(P(c_1K')+P(c_2K'))\le2(d+g)$; $\dim\ker(P\circ b_0|_{K'})=g+d$ | BP S-10–13 | P/alle |

**hergeleitet (Prosa)** — Die ältere BP-Größe $\epsilon_{\rm gemeinsam}$ ist nicht die gerichtete $\epsilon$ aus RP. Für das gegenwärtige LP ist die daraus folgende Zeile $s\le18(g+d)$ schwächer als das schon enthaltene $s\le3g+6d$. Die dimensionsbezogenen Gleichungen werden durch Substitution eliminiert, insbesondere $\dim S=(9m+x)/5-g$.

### 1.2 E-, T- und Paar-Ränge

| Zeile | Herkunft | Art/Char. |
|---|---|---|
| $N=n-B\ge0$, $B+R\le n$, $t\le s,N$, $R\le\epsilon$ | RP §0, EV §1 | P/alle |
| $s\le t+B$ | P18 §4; RP (3) | F/alle |
| $2t\le B+EE\le B+d$; $2t\le B+2R$; $2t\le B+2\nu$ | RP (3), EV §1 | P/alle |
| $R\le EE\le\min(d,2R)$ | RP (3), P18 §4, Rang eines Büschels | F/P, alle |
| $B+R\le\epsilon+\sigma$ | GR §4, RP (3), EV §1 | P/alle |
| $\epsilon\le g+2d$, $\nu+\sigma\le g+2d$, $\nu\le\epsilon$ | GR §4, RP (3) | P/alle |
| $B+R+\nu\le2g+4d$ (Q19) | P18 §4; GR §4 | F/alle |
| $\sigma\le\epsilon-\nu$ (L4-Größenform) | R8 §A, AG; ältere Fehlerkopplung | P/odd |
| $s\le t+3\kappa+4\nu$ (R43) | P18 §4, GR | F/alle |
| $0\le\kappa\le B$, $\kappa+2t\le B+EE$, $B-2t\le\kappa$ | P18 §4, GR; Schnittdimension | F/P, alle |
| $s\le 3B+3EE-5t+4\nu$, $s\le t+3B+4\nu$ | R43 + obere κ-Kappen | P/alle |
| $6s\le8B+3EE+4\nu$; $3s\le8g+16d-2\nu-R$ | GR §5, Kombination der vorigen Zeilen | P/alle |
| $18m+35v+15g+160e+65h^*+20\nu+10R\le83x$ (C1) | GR §5, dieselbe Kombination mit DIM1/2 | P/alle |

**hergeleitet (Prosa)** — $R\le EE$ gilt wegen des gerichteten Bildes im gemeinsamen Fehlerraum. Die untere Kappe für κ folgt aus seiner Definition als Quotientendimension, da der Raum $c_1T+c_2T$ höchstens $2t$ Dimensionen beiträgt. Bei der oberen Kappe geht genau dieser Raum bereits in die Summe ein. Die stärkere L4-Größenform wird nicht stillschweigend in Charakteristik 2 eingesetzt. Q19 allein hat dagegen inzwischen eine charakteristikfreie Herleitung.

### 1.3 Ω-/Y- und kleinere Paarraum-Buchhaltung

| Zeile | Herkunft | Art/Char. |
|---|---|---|
| $d=d_\Omega+d_Y$, $q\le g+d$ | RP §3, R8 §A; P18 §4 | F/P, alle |
| $\ell_0=g+d_\Omega+q-u$, $\ell=g+d+q-u$ | RP §3(15) | P/alle |
| $|\Omega|=\rho_J+u+d_\Omega+q$, $\Delta_A=g+u+d_\Omega+q=2u+\ell_0$ | RP §3(14–16) | P/alle |
| $u-g\le u_S\le\min(u,d+q)$ | RP §3(14), P18 §4 | F/P, alle |
| $u+\nu\le g+d_\Omega+q$; schwächer $u+\nu\le g+d+q$ | RP §3, P18 §4 | P/F, alle |
| $u_S+\nu\le d+q$ | P18 §4 | F/alle |
| $\nu\le q_Y\le\ell_0$, $\epsilon+\sigma\le2u+\ell_0$ | RP §3(16) | P/alle |
| $\sigma\le u_S$, $\epsilon-\nu\le u_S$ | RP §3(16) | P/alle |
| $\sigma\le d+p$, $p\le q$ | RP §0(3) | P/alle |
| $a_U=\dim(A\cap U)\le u_S,d_\Omega$ | RP §3, R8 §A.1; erster Raum im projizierten Kern | P/alle |
| $d-a_U\le\ell$, $p\le u_S-a_U$ | RP §3(16) | P/alle |
| $\max(0,\sigma+a_U-u_S)\le\sigma-p\le a_U$ | RP §3(16) | P/alle |
| $\sigma\le d_\Omega+p$, $p\le\sigma$ | vorige Zeile + $a_U\le d_\Omega$ | P/alle |
| $a_b\le a_U+g$ | RP §3(16), $a_b$ dort definiert | P/alle |
| $\dim\mathcal L\le u_S+\ell_0$, $\epsilon\le\dim\mathcal L$ | RP §3(17), erster möglicher Fehlerraum | P/alle |
| $\epsilon+\sigma\le D_S$ | EV §5, P18 §4 | P/alle |
| $u+u_S+\nu\le D_S\le u+d+q$ | P18 §4, Paarraum-Satzköpfe | F/alle |
| $u+u_S+q_Y\le D_S\le u+u_S+\ell_0$ | EV §5.1, RP §3: erster Y-Projektionsraum | P/alle |
| $D_S\le g+u_S+d_\Omega+q$ | voriger Zeile + Definition ℓ₀, EV (8) | P/alle |
| $R\le a''_S\le d$; $\dim\mathcal M=D_S-a''_S$ | P18 §4, EV §5, Delta-Abbildung | F/P, alle |
| $2s+B+R+2a''_S\le3D_S+u_S+3\nu$ (N0) | EV §5, P18 §4 | F/alle |
| $2s+B+3R\le3g+4u_S+3d_\Omega+3q+3\nu$ | EV (20), Kombination der Dₛ-Kappe und N0 | P/alle |
| $2s+B+3R\le3g+4u_S+3d+3q+3\nu$ (N1) | P18 §4 | F/alle |
| $2s+B+3R\le3\Delta_A+u+3\nu$ | EV §5.5, schwächere Variante | P/alle |
| $15m+28v+131e+53h^*+13R\le68x$ | P18: gewichtetes N2, formal berichtete Fassung | F/alle |
| $27m+50v+235e+95h^*+25R+20\nu\le122x$ | P18 Anhang A, neues Dual | P/alle |

**hergeleitet (Prosa)** — Die Dₛ-Schranken sind miteinander verträglich. Auf dem Paarraum ist der Kern der ersten Y-Restriktion genau $U_S\times U$: Jede dortige erste Komponente gehört zu $S\cap F^\Omega$, die zweite ist gleich null auf Y und liegt in $K'$. Damit ist $D_S=u+u_S+\dim I_Y$, wobei $I_Y$ das zulässige erste Y-Bild bezeichnet. Dieses enthält den ersten globalen Fehler auf Y, dessen Rang $q_Y$ ist; andererseits $I_Y\subseteq M_{Y,0}$ von Dimension $\ell_0$. Dies liefert die stärkere untere Kappe, nicht bloß die gerichtete mit ν. Zusammen mit $D_S\le u+d+q$ ergibt sich sogar $u_S+q_Y\le d+q$. Die Prosa-Abrechnung in EV benutzt ferner $\zeta=D_S-B-R\ge0$ und $2s\le 2(D_S-a''_S)+u_S+\zeta+3\nu$; das ist genau N0 nach Einsetzen. Der Zwischenraum dort hat die Kappe $2(D_S-a''_S)+u_S+\zeta+\nu$. Die Varianten mit $u$ anstelle von $u_S$ bzw. dem größeren Paarraum sind schwächer; ihr Einsatz ändert das Optimum nicht.

### 1.4 Quadratik und Diagonalkern

| Zeile | Herkunft | Art/Char. |
|---|---|---|
| $n\le L\le\min(n+5v,\dim S)$ (Q12) | GR §5, RP §0 | P/alle |
| $q_Y\le h^*+4\nu$ (Q20); $q_Y\le h^*+2\nu+v$ (Q24) | GR §5.1 | P/alle |
| $0\le\eta\le e_\Omega\le EE\le\min(d,2R)$ | RP §0, §3 | P/alle |
| $\eta\le2\nu$, $EE-e_\Omega\le2\nu$ | Y-Kernargument unten | P/alle |
| $2t\le B+\min(e_\Omega,2\nu)$ | RP §3 | P/alle |
| $6(n-B)\le L+q_Y+3e_\Omega+\delta_T$ (LPQ) | RP §0(4), GR, CC | P/alle mit jeweiligem Verlust |
| $6(n-B)\le L+h^*+3B+3\eta-s$ | RP §0(4), neue Kernabrechnung | P/alle |
| $\delta_T=0$ | symmetrischer Zeuge GR, CC, RP §0 | P/odd |
| $0\le\delta_T\le\min(h^*+v+B,2v+B,2(n-B),2(n-B-t)+B)$ | GR §5.3, Kappen C2, RP §0(4) | P/two; mit δ=0 trivial odd |
| $\delta_T\le\dim D_H$, schärfer diagonal auf $E$ | RP §0(4), GR §5 | P/two |
| $6m+9v+5g+48e+17h^*+4\nu\le25x+2\delta_T$ | Q21 bzw. Q21₂: GR §5, CC | P/alle mit Verlustkonvention |
| $6m+11v+5g+56e+19h^*+6\nu+2R\le29x$ | GR C7 | P/two |
| $78m+125v+65g+720e+245h^*+60\nu\le373x$ | GR C9 | P/two |

**hergeleitet (Prosa)** — Die beiden zusätzlichen Y-Rangzeilen ergeben sich daraus, dass die Y-Projektion von EE Rang höchstens $2\nu$ hat. Ihr Kern liegt in $U$, dessen Schnitt mit $Z_H$ null ist. Nach Ω-Projektion kann die Überschneidung mit $Z_H$ daher höchstens die fehlenden $2\nu$ Dimensionen betragen; der Dimensionsverlust bei Ω-Projektion ist ebenfalls höchstens $2\nu$. Die CC-Variante $\delta_T\le h^*+v+B+\min(B,t_E)$ ist durch GR verschärft; sie ist keine zusätzliche Einschränkung gegenüber C2. GR unterscheidet den Kern der symmetrischen und der oberen Dreieckskonstruktion. Das LP setzt den Verlust für odd auf null entsprechend dem dort verfügbaren symmetrischen Zeugen; es identifiziert nicht ungeprüft die beiden Zeugen.

**übernommen (Quelle)** — R8 §B.6/B.7 notiert ergänzend $\dim HP_1=n+2v-\Delta_H$ und $L=n+5v-3\Delta_H-\chi$ mit nichtnegativen Zusatzdefekten. Bei $2\ne0$ erscheinen die verfeinerten Q23/Q25 in der Form

$$
6m+9v+5g+48e+17h^*+4\nu+6\Delta_H+2\chi\le25x,
$$
$$
6m+7v+5g+48e+17h^*+8\nu+6\Delta_H+2\chi\le25x.
$$

**hergeleitet (Prosa)** — Im aktuellen Variablensatz wird die zweite Hilfsstufe durch $n+5v-L=3\Delta_H+\chi$ projiziert; ihre beiden gewichteten Budgets sind direkte Folgen von LPQ mit Q20 beziehungsweise Q24, Q19 und DIM1–3. Die zusätzlichen Hilfsräume sind nicht frei realisierbar, doch die hier verwendete Projektion beansprucht nur notwendige Bedingungen. Insbesondere kann man am optimalen Punkt mit $v=0,L=n$ beide Zusatzdefekte null wählen. Die affine Wachstumsinformation über einen nichtverschwindenden Innenraum ist davon getrennt.

### 1.5 Gerichtete projizierte Ränge (R8 und AG)

| Zeile | Herkunft | Art/Char. |
|---|---|---|
| $\dim A_{\rm R8}=d_\Omega+q$; $\epsilon\le d_\Omega+t_\lambda$ | R8 §A.1–3 | P/alle |
| $t_\lambda\le d_C+g_\lambda\le d_\Omega+g$; $d_C\le d_\Omega$, $g_\lambda\le g$ | R8 (4c), AG | P/alle |
| $t_\lambda\le t_{\rm all}\le q$; $t_{\rm all}\le\kappa_p\le\operatorname{rk}M(z)$ | R8 FP1/FP2, AG | P/alle |
| $t_W=p\le t_\lambda$ | R8 §A.3, L4-Inklusion | P/odd |
| $\epsilon+\sigma+q_Y\le2(d_\Omega+t_{\rm all})$ | R8 §A.3, gemeinsamer erster Fehlerraum | P/odd |
| $6n-L\le12(d_\Omega+t_\lambda)+h^*-2\nu$ | R8 FP6a | P/odd |
| $6n-L\le12d_\Omega+6(t_\lambda+p)+h^*+4\nu$ | R8 FP6b | P/odd |
| $6n-L\le12d_\Omega+10t_\lambda+2p+h^*$ | R8 FP7, Kombination | P/odd |
| $6n-L\le12(d_\Omega+t_{\rm all})-5q_Y$ | R8 §A.3 | P/odd |
| $5s$ und $6n-\dim S$ jeweils höchstens die FP6/FP7-Rechtsseiten | R8, Q12 und DIM | P/odd |
| $3m+10g+3d+15e+4h^*+2\nu\le8x+12w$ | R8 (7a), AG §1 | P/odd |
| $9m+35g+30e+10\nu\le19x+30d+60w+5h^*$ | R8 (7b) | P/odd |
| $39m+135g+180e+35h^*+30\nu\le99x+180w$ | R8 (8) | P/odd |
| $6m+9v+5g+48e+17h^*+4\nu+24L_{\rm verl}\le25x$, $L_{\rm verl}\ge2d_Y$ | AG §1, $L_{\rm verl}=(g-g_\lambda)+(d-d_C)+(d-d_\Omega)$ | P/odd |
| $3m+2v+19d_Y+19e+6h^*+2\nu\le10x+5d_\Omega$ (A1) | AG §2.1 | P/odd |
| $\sum_B\delta_B\le d_\Omega$, $\sum_B\tau_B=q$, $t_{\rm all}\le\sum_B\min(\tau_B,\max(0,b_B-2)\delta_B)$ | R8 FP3, Stabilisatorblöcke | P/alle, letzte nicht gemeinsam linear |
| $t_{\rm all}\le q-\dim(F^\Omega/M^\infty)$, $\dim(F^\Omega/M^\infty)\le g$ | AG A4 | P/alle |

**hergeleitet (Prosa)** — Die letzte Blockkappe wird erst bei festen Blockgrößen zu einer Sammlung linearer Bedingungen. Sie liefert ohne eine weitere universelle Kappe für die Blockstruktur keine neue skalare Zeile. Ebenso lassen sich die nicht separat begrenzten $t_{\rm all},d_C,g_\lambda$ für das reine LP durch $q,d_\Omega,g$ nach oben ersetzen, und die globale Paar- bzw. FPall-Zeile mit $q$ einsetzen. Das Skript enthält diese Projektionen. Für die optimierten Profile mit $p=t_\lambda=q$ ist die Projektion genau an ihrer Obergrenze; es wird nicht behauptet, dass die zugehörigen Unterräume existieren. $L_{\rm verl}$ ist nicht $L=\dim HP_2$ und nicht die Zahl der Geraden in AG.

### 1.6 Bedingte homogene Aussagen und affine/stratumgebundene Bedingungen

| Bedingung/Zusatzzeile | Quelle, Einordnung |
|---|---|
| $(9):\ 4t_\lambda\le4d_Y+d+3g$ | R8/AG, C, offen im allgemeinen Rahmen |
| $(9'):\ 12(t_\lambda-d_Y)\le3d+10g+15e+4h^*+2\nu$ | AG §2, C, schwächere hinreichende Zeile für 39/8 im odd-Budget |
| $u\le d$ | hypothetischer Schnitt; C, kein allgemeiner Satz |
| $d=0\Rightarrow s=B=q=0$ und verschwindende Fehler unter FE | RP §0, stratumgebunden, alle |
| $g=0,u=2d,\nu=0\Rightarrow d_\Omega=q=d,\ell_0=0$ und $2s+B+3R\le14d$; bei $B+R=4d$ zusätzlich $s+R\le5d$ | EV §5.4, P im Stratum |
| $R=\nu=0,B=2t\Rightarrow s\le t$ | EV/GR, auch direkt aus R43 |
| $\nu=0\Rightarrow B\le2u-a_b,\ R\le a_b$ | RP §3(16), P im Stratum |
| $A\subseteq U\Rightarrow\eta=0,\ 2t\le B$; bei $R=1$ dann $e_\Omega=1$ | RP §3, P im Stratum |
| $R=d=1\Rightarrow d-a_U\le\ell_0$ | RP §3(16), affiner Kleinfall |
| $s>0\Rightarrow v\ge2$; $s\ge2\Rightarrow v\ge3$ | RP §0(3), K39b/Wachstum, affin |
| $N>0\Rightarrow\delta_T\le2N-1$; K1-Variante $2N-2$ unter Zusatzannahmen | GR §5, two, affin |
| $3n+1\le4B+5v+4\nu+h^*+3EE$ im betreffenden nichttrivialen Kernstratum | GR C11, affin |
| $d_\Omega=0\Rightarrow t_{\rm all}=0$ | AG A4; stratumgebunden |
| $d_\Omega=1\Rightarrow t_\lambda\le v+h^*$; $3m+17d_Y+17e+4h^*+2\nu\le9x+6$ | AG §2.1, letzteres odd, affine RHS; ersteres Geradenargument |
| $x\le3m/8$ und $D_{\rm verl}=d_\Omega+g-t_\lambda$ | AG §4: Subkegel-Bedingung, nicht für jedes Verfahren |
| $15d_Y+15e+4h^*+2\nu+12D_{\rm verl}\le9d_\Omega+2g$ | AG §4, aus (7a) im Subkegel, odd |
| $90d_\Omega+25g+5h^*\ge15m/8+30d_Y+30e+10\nu+60D_{\rm verl}$ | AG §4, aus (7b) im Subkegel, odd |

**hergeleitet (Prosa)** — Diese Stratum-Implikationen werden nicht als allgemeine Zeilen eingesetzt. Der d=0-Fall und die übrigen Homogenitätsbedingungen auf echten Profilen sind insbesondere keine Berechtigung, deren Folgerungen in den komplementären Strata zu verwenden. Die Wachstumssätze mit Kettentiefe bzw. Polynomgrad (R8 §B.7, BP) sind nicht sämtlich linear in der angefragten Liste. Der LP-Grenzpunkt darf trotz der affinen Ausschlüsse als rationaler Grenzpunkt auftreten; er ist gerade kein endliches, ganzzahliges Verfahren. Die zusätzlichen Stratumzeilen mit $\nu=0$ sind an den Grundoptima mit $a_b=0$ (alle/two) bzw. $a_b=R$ (odd) verträglich; die übrigen oben genannten einschlägigen Zeilen sind dort ebenfalls erfüllt, mit Ausnahme der explizit affinen Wachstums-/Kernschnitte. Die Rechnung ist somit kein Vollständigkeitsanspruch für das nichtlineare Stratumproblem.

**hergeleitet (Prosa) — Fazit 1:** Die neueren formalen Paarraumzeilen, die Prosa-Kernbudgets und die gerichteten Rangzeilen können im selben Rahmen bilanziert werden. Die charakteristikfreie Q19-Zeile ist von der nur bei $2\ne0$ verfügbaren L4-Zeile zu trennen. Die wichtigsten nichtlinearen Daten, die bei der Projektion verloren gehen, sind die gemeinsame Realisierbarkeit der Fehlerbilder, die Größen der Stabilisatorblöcke und die Tiefe/Multiplikationsstruktur der inneren Kette.

## 2. Exaktes LP, drei Charakteristikfälle

**hergeleitet (Prosa)** — Normierung $m=1$. Für $m>0$ ist das wegen der Homogenität zulässig; $r/m=(24+x)/5$. Die Eingabezeilen stehen im Anhang A vollständig. Die Implementierung nimmt auch die projizierten Ranggrößen $t_\lambda,p$ und die kleineren Paarraumgrößen auf. Das System `all` enthält die universellen Zeilen mit der allgemeinen Diagonalverlustkappe; `two` ist identisch, da es im betrachteten skalaren System keine weitere allgemein strengere Two-Zeile gibt. `odd` setzt den quadratischen Verlust auf null und enthält zusätzlich L4, $p\le t_\lambda$ und FP6/FPall. Die C7/C9-Zeilen sind durch Kombination der enthaltenen Zeilen redundant. Die schwächeren gewichteten P18-/GR-Zeilen werden nicht als unabhängige Restriktionen benötigt. SciPy wird nur für die Wahl primaler/dualer Stützen eingesetzt. Alle danach rekonstruierten Werte und Multiplikatoren sind exakt rational; sämtliche Ungleichungen, Gleichungen, Vorzeichen und Primal-Dual-Gleichheit werden algebraisch geprüft.

| System | $x/m$ | exakt $r/m$ | ungefähr |
|---|---:|---:|---:|
| alle Körper | $27/122$ | $591/122$ | 4,8442623 |
| $2\ne0$ | $6/25$ | $606/125$ | 4,848 |
| $2=0$ | $27/122$ | $591/122$ | 4,8442623 |

### 2.1 Optimale rationale Profile

**hergeleitet (Prosa)** — Eine optimale Ecke je System (nicht notwendig die einzige); die Zahlen sind mit dem angegebenen m multipliziert, nicht bereits durch m geteilt. Nicht aufgeführte LP-Größen sind null. Es handelt sich um die vom Skript zuletzt ausgegebenen Eckpunkte.

| Größe | all/two, $m=122$ | odd, $m=125$ |
|---|---:|---:|
| $r,x$ | 591, 27 | 606, 30 |
| $v,g,d,e,h^*$ | 0,3,12,0,0 | 0,0,15,0,0 |
| $n,s$ | 72,72 | 72,72 |
| $t,B,N$ | 18,54,18 | 15,57,15 |
| $R,EE,\epsilon,\sigma,\nu$ | 0,0,27,27,0 | 3,6,30,30,0 |
| $\kappa,\delta_T$ | 18,36 | 27,0 |
| $u,u_S,d_\Omega,q$ | 30,27,12,15 | 30,30,15,15 |
| $\ell_0,\ell,D_S,a''_S$ | 0,0,57,0 | 0,0,60,3 |
| $L,q_Y,e_\Omega,\eta$ | 72,0,0,0 | 72,0,6,0 |
| $t_\lambda,p,a_U$ | 15,15,12 | 15,15,15 |

**hergeleitet (Prosa)** — An beiden Ecken gelten die Defektidentitäten, $s=n$, $s=t+B$, Q19, $t+B=n$, $d_\Omega=d$, $q=g+d$, die maßgeblichen Paarraumgrenzen, N0, LPQ und $L=n+5v=n$. Im all/two-Profil ist zusätzlich der R43-Schnitt exakt eng und $\delta_T=2N$. Im odd-Profil sind die beiden FP6-Zeilen sowie die globale Paar-/FPall-Zeile eng. Eine vollständige Liste *jeder* engen Ungleichung in der verwendeten Koordinatendarstellung, einschließlich der redundanten Zeilen, gibt die Zeile `tight` im Rohprotokoll des jeweiligen Laufs an. Alle Gleichungen sowie die nichtnegativen Nullkoordinaten sind ebenfalls eng.

### 2.2 Ganzzahlige Dualzertifikate

**hergeleitet (Prosa)** — Ein kurzes, vom neuen LP unabhängiges all-Dual erhält man durch $100\mathrm{DIM1}+18\mathrm{DIM2}$ (in der LHS=RHS-Schreibweise des Skripts), abzüglich der folgenden nichtpositiven LHS mit den jeweiligen Multiplikatoren:

| Zeile (LHS ≤ 0) | Multiplikator |
|---|---:|
| $s-t-B$ | 50 |
| $EE-2R$ | 30 |
| $s-t-3\kappa-4\nu$ | 10 |
| $\kappa+2t-B-EE$ | 30 |
| $B+R-2g-4d+\nu$ | 65 |
| $q-g-d$ | 105 |
| $u_S+\nu-d-q$ | 60 |
| $2s+B+3R-3g-4u_S-3d-3q-3\nu$ | 15 |

**hergeleitet (Prosa)** — Nach Addition ergibt sich exakt

$$244x-100v-470e-190h^*-50R-40\nu\ge54m.$$

Nichtnegativität liefert $x\ge27m/122$. Das Dual aus dem tatsächlich erweiterten LP im Anhang verwendet statt N1 seine Ausgangszeilen N0 und die Dₛ-Kappe; es liefert denselben Zielfunktionswert, mit Nenner 244 und einer etwas anderen Aufteilung des nichtnegativen Restes.

**hergeleitet (Prosa)** — Für odd: $27\mathrm{DIM1}+6\mathrm{DIM2}+30(n-s-v=0)$ in der Skriptorientierung, wobei die gespeicherte DIM2 die linke Seite $5s+8x-10g-15d-15e-5h^*$ hat. Subtrahiere die folgenden LHS:

| Zeile (LHS ≤ 0) | Multiplikator |
|---|---:|
| $d_\Omega-d$ | 144 |
| $L-n-5v$ | 6 |
| $t_\lambda-d_\Omega-g$ | 72 |
| $p-t_\lambda$ | 12 |
| $6n-L-12d_\Omega-12t_\lambda-h^*+2\nu$ (FP6a) | 4 |
| $6n-L-12d_\Omega-6t_\lambda-6p-h^*-4\nu$ (FP6b) | 2 |

**hergeleitet (Prosa)** — Dies ergibt $75x-27v-15g-144e-51h^*\ge18m$, also $x\ge6m/25$. Alternativ gilt die bekannte stärkere gewichtete Q21-Form $25x\ge6m+9v+5g+48e+17h^*+4\nu$. Beide haben denselben Steigungswert, am angegebenen primalen Punkt sogar Gleichheit. Die primalen Profile zertifizieren die Optimalität der jeweiligen skalaren Relaxation, nicht die tatsächliche Ranguntergrenze als optimale Schranke der gesamten Methode im geometrischen Sinn.

**hergeleitet (Prosa) — Fazit 2:** Das lineare Kombinieren der verfügbaren globalen Budgets allein verbessert die beiden Steigungswerte nicht. Im verwendeten erweiterten Modell ist dies eine exakte Primal-Dual-Aussage. Nichtlineare Faser- und Ketteninformationen können das Ergebnis ändern; eine solche Änderung ist dann ein neuer mathematischer Schritt, nicht bloß ein anderes Dual desselben LP.

## 3. Warum die Grenzprofile künstlich sind

**hergeleitet (Prosa)** — Gemeinsamer Mechanismus: Die gesamte innere Kette ist im LP auf ihrer tiefsten ausgewiesenen Stufe konzentriert ($s=n$, also $v=0$). Die Koszul-Zählung verliert nichts ($h^*=0$), und auch $e=0$. Der Defekt $d$ wird vollständig auf Ω gebucht. Die Y-Budgets sind leer ($\ell_0=\ell=\nu=q_Y=0$). Auf Ω werden die verfügbaren Fehlerdimensionen und der Quotientenraum gleichzeitig vollständig ausgeschöpft. Das ist gerade die Situation, in der weder eine nochmalige Abschätzung der Summe einzelner Ränge noch die übliche nichtnegative Defektaddition etwas gewinnt.

**hergeleitet (Prosa)** — In all/two: $u-u_S=g=3$, $D_S=u+u_S=57$, aber $B+R=54$, also $\zeta=3$. Die Gleichheit in N0 lautet $2\cdot72+54=3\cdot57+27$. Zugleich $EE=R=0$, $N=t=18$, $B=3t$, $\kappa=t$ und $\delta_T=2N$. Die quadratische Abrechnung liest sich als $108=72+36$. Eine Verbesserung, die nur $\eta$ oder $q_Y$ verkleinert, ist hier wirkungslos. Das Ausschöpfen des Diagonalkerns ist dagegen ein offensichtlicher Angriffspunkt, sofern der Verlust proportional zu N statt nur um eine Konstante vermindert wird.

**hergeleitet (Prosa)** — In odd: $g=0$, $u=u_S=2d$, $D_S=4d$ und $B+R=4d$. Ferner $s+R=5d$, genau die Grenze des EV-Stratums. Die Gleichheit in LPQ lautet $6\cdot15=72+3\cdot6$, und $p=t_\lambda=q=d$. In diesem Modell kann der erste Fehler also auf den Quotienten genau so groß projizieren wie der zweite. Der Wert $R=3$ ist nur eine optimale Wahl; das optimale Gesicht enthält auch Punkte mit anderem R. Der projizierte Defekt wird jeweils mit maximaler Kapazität benutzt. (9) verlangt gerade das Gegenteil: im reinen d-Stratum $t_\lambda\le d/4$.

**übernommen (Quelle)** — Die affinen Wachstumsschnitte aus RP und GR schließen die beiden angezeigten Punkte für die jeweiligen positiven ganzzahligen m unmittelbar aus, weil $s>0$ bei $v=0$ nicht möglich ist. In two ist außerdem die Kappe $\delta_T\le2N-1$ verletzt. Das ist kein Widerspruch zur homogenen LP-Optimierung: Im normalisierten System kann eine konstante Lücke bei wachsendem m gegen null gehen. R8 §B.7 beschreibt ein polynomielles Kettenmodell mit $n$ von quadratischer, $v$ von linearer Größenordnung in der Kettentiefe. Dieses illustriert die Gefahr, ist aber keine Realisierung des vollständigen optimalen LP-Profils und keine Brent-Zerlegung.

### 3.1 Vergleich mit einem realen kleinen Verfahren

**übernommen (Quelle)** — AG enthält eine explizite HK-Konstruktion für $m=3$ mit Länge 15 und berechneten Koeffizienten. Ich habe die darin verwendeten linearen Formen übernommen und die Ausgabekoeffizienten unabhängig durch exakte rationale Linearalgebra bestimmt (Anhang B); danach habe ich die Defektdimensionen im bewegten Rahmen über $\mathbb Q(z)$ direkt ausgerechnet.

**hergeleitet (Prosa)** — Ergebnis: $\dim S=6$, $\dim C=9$, $\rho_J=3$, $n=s=v=g=d=e=0$, also $h^*=3$, $x=3$. Die vollständige Brent-Identität für die 15 Formen wird durch das Skript geprüft. Das ist hinsichtlich der DIM-Größen ein völlig anderes Profil als die LP-Optima: Beim HK-Baustein wird x im Koszul-Rest $h^*$ und nicht im Ω-Defekt bezahlt. Die expliziten Gleichungen liefern für dieses Verfahren über $\mathbb Q$ auch die Skalierungen durch disjunkte Wiederholung in der m-Richtung; unter gemeinsamer generischer Normierung addieren sich die Kerne, Bilder und Dimensionsdefekte blockweise. Somit bleibt $x/m=h^*/m=1$. Es wurde hier kein entsprechendes Charakteristik-2-Verfahren aus diesen konkreten Formen abgeleitet.

**offen** — Für das volle Profil eines angeblichen Verfahrens nahe der homogenen LP-Ecke gibt es in den zugelassenen Quellen keine Konstruktion. Auch das abstrakte Kettenmodell aus R8 und das aktive Beispiel aus AG §3 sind nicht mit einem solchen Verfahren gleichzusetzen. Der realisierbare HK-Punkt kann als Positivkontrolle dienen; das optimale LP-Profil ist eine notwendige skalare Konfiguration ohne nachgewiesene gleichzeitige Realisierbarkeit ihrer Rangbedingungen.

**hergeleitet (Prosa) — Fazit 3:** Die Ecken sind keine versteckten bekannten HK-Verfahren. Das wesentliche Hindernis ist ein asymptotischer Verlust der Proportionalität zwischen $n$ und $s$ bzw. zwischen $d$ und den maximalen projizierten Fehlern: Die Methode braucht eine *relative* Lücke in einem bislang saturierten Rangbudget, nicht bloß eine ganzzahlige Nichtgleichheit.

## 4. Zielwerte und minimale zusätzliche Bedingungen

**hergeleitet (Prosa)** — Ein Ziel $r/m\ge\rho$ entspricht $x/m\ge X=5\rho-24$. „Einfachste“ Zusatzzeile ist ohne Maß für Komplexität und ohne Normierung der Koeffizienten nicht eindeutig. Beispielsweise ist bereits $g+d+e\ge n$ nach DIM3 genau die umformulierte Zielschranke $x\ge m$. Eine solche Zeile beantwortet die Frage mathematisch nicht, solange es keine von der Zielbehauptung unabhängige Herleitung gibt. Ich bestimme daher scharfe Grenzkoeffizienten innerhalb dreier konkreter Einzeilenfamilien, einschließlich der beiden im Auftrag naheliegenden Defektkappen. Bei einer oberen Kappe ist die gesuchte schwächste hinreichende Annahme der **größte** zulässige Koeffizient; bei einer unteren Kappe der kleinste.

### 4.1 Die Kappen $s\le\alpha d$ und $u\le\beta d$

| Ziel | $X$ | größtes $\alpha$, alle / odd | größtes $\beta$, alle / odd |
|---|---:|---|---|
| 4,85 | $1/4$ | $23/5$ / $23/5$ | $89/75$ / $9/5$ |
| 4,875 | $3/8$ | $3$ / $3$ | $0$ / $1/5$ |
| 4,9 | $1/2$ | keines mit $\alpha\ge0$ | keines mit $\beta\ge0$ |
| 5 | $1$ | keines mit $\alpha\ge0$ | keines mit $\beta\ge0$ |

**hergeleitet (Prosa)** — Die ersten beiden Tabellenzeilen sind exakte LP-Rechnungen einschließlich zusätzlicher Zeile, nicht bloß Abschätzungen an der bisherigen Ecke. Das Skript kontrolliert jeweils, dass der neue Optimalwert X ist und der optimale Primalpunkt bei $d>0$ genau auf der Zusatzzeile liegt. Die bisherige optimale Ecke liegt unterhalb des Zielwertes und verletzt die Zusatzzeile. Jede positive Abschwächung des Koeffizienten erlaubt daher durch eine hinreichend kleine konvexe Mischung mit der bisherigen Ecke wieder einen Punkt unterhalb des Zielwertes. So ergibt sich die Schärfe innerhalb der gewählten Familien. Für $\beta=0$ ist die Relaxation identisch mit $u=0$; ein negativer Koeffizient wird hier nicht als natürliche Dimensionskappe betrachtet.

**hergeleitet (Prosa)** — Zum Vergleich der Grenzen, selbst bei vollständigem Verschwinden einer Größe:

| Hypothetische Einzeile | alle / two: optimales $r/m$ | odd: optimales $r/m$ |
|---|---:|---:|
| $u\le d$ | $723/149$ (≈4,85235) | $243/50$ (4,86) |
| $s=0$ | $161/33$ | $327/67$ |
| $u=0$ | $39/8$ | $551/113$ |
| $B=0$ | $44/9$ | $93/19$ |

**hergeleitet (Prosa)** — Damit ist 4,9 sogar im odd-System durch keine der drei jeweils isolierten Nullbedingungen gesichert; erst recht nicht 5. Die Zeile $u\le d$ hat zwar einen Effekt, ist aber quantitativ schwächer als 39/8. Der ältere Wert 228/47 aus der Auftragslage gehört zur schwächeren Relaxation in EV; nach Aufnahme der weiteren Budgets wird im all-LP der höhere Wert 723/149 erreicht. Die nullsetzenden Bedingungen können andere geometrische Konsequenzen haben, etwa $d=0$ in bestimmten Strata. Die Tabelle behandelt bewusst nur ihre lineare Wirkung; keine unbegründete Übertragung solcher Stratumfolgen.

### 4.2 Eine Einzeilenfamilie, die alle vier Ziele erreicht: $d\ge\gamma n$

**hergeleitet (Prosa)** — Diese Familie fordert, dass der Ω-/Y-Gesamtdefekt im Verhältnis zur ersten Kette ausreichend groß sein muss. Sie ist keine in den Quellen etablierte Eigenschaft. Aus DIM3 und DIM1 folgt für $0\le x<m$:

$$n\ge\frac35(m-x)+d,\qquad d\le\frac{x}{2}.$$

Also ist $n>0$ und $d/n\le 5x/(6m-x)$. Für ein gegebenes X im Bereich $0<X\le1$ genügt daher

$$d\ge\frac{5X}{6-X}\,n.$$

Für $x<m$ lässt sich die Ungleichung direkt nach $x/m\ge X$ auflösen; für $x\ge m$ ist das Ziel schon erreicht.

| Ziel $r/m$ | schwächster hinreichender $\gamma$ in dieser Familie | Zusatzzeile |
|---|---:|---|
| 4,85 | $5/23$ | $23d\ge5n$ |
| 4,875 | $1/3$ | $3d\ge n$ |
| 4,9 | $5/11$ | $11d\ge5n$ |
| 5 | $1$ | $d\ge n$ |

**hergeleitet (Prosa)** — Alle vier Werte sind scharf im erweiterten LP, auch odd. Zusätzlich zur rechnerischen Kontrolle gibt es eine einfache gemeinsame Schärfebegründung: Der odd-Optimalpunkt bei $x=6/25$ ist ein reines d-Profil ($g=v=e=h^*=0$); im Anhang A ist ein zweites zulässiges rein skalares d-Profil bei $x=1$ ausdrücklich geprüft. Auf der Strecke zwischen ihnen gilt $d=x/2$ und $n=3/5-x/10$ bei $m=1$. Für jedes der vier X liegt der entsprechende Punkt auf der angegebenen Zusatzzeile, und bei jedem geringeren γ gibt es auf der Strecke einen Punkt mit $x<X$, der die abgeschwächte Bedingung erfüllt. Da odd im all-System enthalten ist, gilt dieselbe Schärfe auch dort.

**offen** — Die Familie $d\ge\gamma n$ ist inhaltlich anspruchsvoll, besonders die letzten beiden Zeilen. Sie ist ein Benchmark für einen neuen Defekt-/Kettensatz, keine Vermutung mit bereits vorhandener empirischer Bestätigung. Sie könnte auch nur für hypothetische Gegenverfahren mit $x<Xm$ hergeleitet werden; das würde für die Zielschranke genügen. Die LP-Zertifikate allein entscheiden nicht, ob solche Kettenkapazitäten tatsächlich gelten.

### 4.3 Grenze durch reale Profile?

**hergeleitet (Prosa)** — Jede universell gültige zusätzliche lineare Bedingung muss den realen HK-Punkt aus §3.1 zulassen. Damit ist eine allgemeine Steigung größer als 5 ausgeschlossen. Aber dieser Punkt liegt genau bei 5, nicht unterhalb irgendeines der vier Ziele. Er ist mit $d\ge n$ sogar verträglich ($d=n=0$). Die zugelassenen Quellen enthalten keinen tatsächlich realisierten asymptotisch sub-5-Punkt, der 4,85, 4,875, 4,9 oder 5 in dieser Weise blockieren würde.

**hergeleitet (Prosa)** — Folglich kann aus den bestehenden Ecken kein logischer Unmöglichkeitssatz für *alle denkbaren* zusätzlichen Ungleichungen in diesen Größen folgen. Ein solcher Satz benötigte einen realen Profilpunkt unterhalb des Ziels oder einen Nachweis, dass er im abgeschlossenen konvexen Kegel der tatsächlichen Profile liegt. Beides liegt hier nicht vor. Neue Größen sind damit nicht logisch zwingend; sie erscheinen vielmehr als Mittel, eine nichttautologische neue lineare Restriktion auf die bisherigen Größen zu projizieren.

**hergeleitet (Prosa) — Fazit 4:** Bis 39/8 gibt es quantitativ überschaubare einzelne Defektkappen. Für 4,9 und 5 bietet $d\ge(5/11)n$ bzw. $d\ge n$ eine scharfe Zielmarke, aber keinen schon verfügbaren Weg. Keine der drei isolierten Nullbedingungen $s=0,u=0,B=0$ genügt im aktuellen LP; die Methode braucht für diese Ziele eine qualitativ stärkere Kopplung.

## 5. Die beiden nächsten Wege

### 5.1 Weg (b): projizierte Rangschranke (9)

**übernommen (Quelle)** — In R8 und AG sei in Rohkoordinaten $D=A_0+zB_0$, $L_\lambda=A_\lambda+zB_\lambda$, $\Delta_\lambda=A_0B_\lambda-A_\lambda B_0$, $\mathcal Q=\sum_i A_i(z)C_{\rm raw}$. Für $\mathcal F_\lambda=\{f:Df,L_\lambda f\in J_z\}$ wird der Rang $t_\lambda$ als Rang der Abbildung $f\mapsto B_0\Delta_\lambda f\bmod\mathcal Q$ betrachtet. In den skalierten Koordinaten entspricht er dem projizierten Fehler auf $H_\lambda$. Mit der separaten Zahl $w=t_\lambda-d_Y$ lautet die angestrebte Zeile

$$4t_\lambda\le4d_Y+d+3g\quad\Longleftrightarrow\quad4w\le d+3g.$$

**hergeleitet (Prosa)** — (7a) + dreifache (9) liefert direkt

$$8x\ge3m+g+15e+4h^*+2\nu.$$

Dieser Schluss verwendet die odd-Kern- und Fehlerabrechnung von (7a). Er ist für $2=0$ nicht automatisch verfügbar. Die schwächere, ebenfalls nur hypothetisch allgemein verfügbare Zeile (9') reicht im odd-Budget ebenfalls aus. Die exakte Rechnung gibt:

| Zusätzlich angenommen | alle/two: $r/m$ | odd: $r/m$ |
|---|---:|---:|
| (9) | $165/34$ | $39/8$ |
| $\delta_T\le N$ | $63/13$ | unverändert $606/125$ |
| $\delta_T=0$ | $606/125$ | unverändert $606/125$ |
| (9), $\delta_T\le N$ | $2976/613$ | $39/8$ |
| (9), $\delta_T=0$ | $996/205$ | $39/8$ |
| (9), $\delta_T=0$, $\sigma\le\epsilon-\nu$ | $39/8$ | $39/8$ |

**hergeleitet (Prosa)** — Insbesondere genügt in Charakteristik 2 nicht einmal die hypothetische vollständige Eliminierung des Diagonalverlusts zusammen mit (9), wenn die stärkere zweite Fehlerkappe fehlt. Dass im letzten Szenario 39/8 folgt, kann bereits aus LPQ, $EE\le2R$, $B+R\le\epsilon+\sigma$, Q20, Q12 und $\epsilon\le d_\Omega+t_\lambda$ mit der zusätzlichen L4-Größenform geschlossen werden. Die drei Zusatzbedingungen sind hier ausdrücklich hypothetisch für two.

**übernommen (Quelle)** — AG bringt mehrere echte Teilerfolge: Fälle mit $d_\Omega=0$; bei $d_\Omega=1$ die Geraden-/Blockauswertung und $t_\lambda\le v+h^*$; eine Analyse konstanter Syzygien und des Ranges $\kappa_p$; sowie eine Konstruktion eines aktiven Beispiels mit nichtverschwindendem $t_\lambda$ (AG §3). Das dortige Beispiel hat $m=15,r=151$, $d_\Omega=23,d_Y=9,g=64$ und $t_\lambda=t_{\rm all}=\kappa_p=q=1$. Es verstößt nicht gegen (9); es zeigt aber, dass die Projektion nicht in jedem Verfahren null ist. Ein pauschaler Nullsatz für die Projektion wäre somit kein sinnvoller nächster Auftrag.

**hergeleitet (Prosa)** — Die fehlende Schicht lässt sich exakt formulieren. Setze $D_{\rm verl}=d_\Omega+g-t_\lambda\ge0$. Dann ist (9) äquivalent zu

$$4D_{\rm verl}\ge3d_\Omega+g-5d_Y.$$

Am reinen d-Grenzprofil fordert dies $D_{\rm verl}\ge3d_\Omega/4$, nicht lediglich $d_\Omega/4$. Äquivalent ist dort $t_\lambda\le d_\Omega/4$. Die teilweise vertauschten Viertelanteile in der Diskussion von AG §5 müssen bei der Zielformulierung auseinandergehalten werden. Das fehlende Ergebnis ist also eine lineare Verlustschranke für Familien mit wachsendem $d_\Omega$, auch wenn die übrigen Defekte relativ klein sind. Der Beweis für $d_\Omega=1$ allein oder eine endliche Liste von Kleinprofilen schafft diesen relativen Verlust nicht.

**offen** — Konkretes Arbeitsziel für (b): die Stabilisatorblock-Abrechnung FP3 und die Abschätzung über $\kappa_p$ bei Blöcken mit höherem Defekt verzahnen. In den Geradenargumenten muss insbesondere die Rangkontrolle im Grad-0-Fall und die Zulässigkeit eines neuen Normierungsrahmens im Grad-1-Fall beachtet werden; eine nur auf Ω günstige Normierungszeile darf auf Y nicht die SC-Voraussetzungen zerstören. Das atomare Ziel $d=d_\Omega=1,g=d_Y=0\Rightarrow t_\lambda=0$ bleibt ein sinnvoller erster Test. Eine Suche über drei ausgewählte Körper oder die minimale Drei-Punkt-Blockkonfiguration allein würde keinen universellen Satz für sämtliche Blockgrößen und Körper liefern. Bei einem polynomialen Brent-System ist die Soll-Dimension von $\mathcal Q$ im skalierten Rahmen $3m+g+d$; die schematische Rangvorgabe in AG §5 ist vor einer Implementierung entsprechend zu präzisieren.

### 5.2 Weg (c): die nächste Koszul-Schicht

**hergeleitet (Prosa)** — Ich verwende für den Kandidaten dieselbe skalierte Multiplikation $a_0=1,a_1,a_2$ und führe keine neue Rahmenwahl ein. Sei $P_j$ der formale homogene Polynomraum vom Grad j in $X_0,X_1,X_2$, ausgewertet bei $(1,a_1,a_2)$. Definiere die inneren Kettenstufen

$$J_j=\{f\in J:P_j(a)f\subseteq J\}.$$

Dann sind $J_0=J$, $J_1=H$, $J_2=W$, $J_3=I$; schreibe $i=\dim I$. Wegen $a_0=1$ gilt $J_{j+1}\subseteq J_j$ und $a_k J_{j+1}\subseteq J_j$ für $k=0,1,2$. Die nächste lineare Koszul-Abbildung ist

$$\Delta_j:J_{j+1}^3\to\ker(J_j^3\xrightarrow{(1,a_1,a_2)}J_jP_1),$$
$$\Delta_j(f,g,k)=(a_1f+a_2g,-f+a_2k,-g-a_1k).$$

**hergeleitet (Prosa)** — Ihr Kern besteht genau aus $(a_2k,-a_1k,k)$ mit $k\in J_{j+2}$: Die zweite und dritte Komponente erzwingen diese Form, und die Voraussetzung $a_1k,a_2k\in J_{j+1}$ ist genau die nächste Kettenbedingung. Die erste Komponente verschwindet wegen der Kommutativität. Definiere den neuen Homologiedefekt $h_j$ als Kodimension des Bildes in der angegebenen Syzygienmenge. Dann gilt charakteristikfrei die Identität

$$h_j=3\dim J_j-\dim(J_jP_1)-3\dim J_{j+1}+\dim J_{j+2}\ge0.$$

Für $j=0$ ist das die bekannte Koszul-Zählung mit $h_0=h^*$. Für $j=1$ folgt die erste neue DIM-artige Zeile

$$\boxed{\dim HP_1=3n-3s+i-h_1=3v+i-h_1.}$$

**hergeleitet (Prosa)** — Der nächste, wirklich quadratische Raum ist $K_2(H)=\ker(H\otimes P_2\to HP_2)$ mit $\dim K_2(H)=6n-L$. Betrachte die lineare Abbildung

$$D_2:(W\otimes P_1)^3\longrightarrow K_2(H),$$
$$D_2(f_{01},f_{02},f_{12})=\sum_{0\le a<b\le2}(a_aX_b-a_bX_a)f_{ab}.$$

Hier sind $a,b$ Indizes, $a_0=1$. Die Koeffizienten landen in H, weil $a_jW\subseteq H$; nach Auswertung bei $(1,a_1,a_2)$ verschwindet das Polynom. Der Definitionsraum hat Dimension $9s$. Zwei Kernräume sind unmittelbar sichtbar:

1. $(X_2w,-X_1w,X_0w)$ mit $w\in W$, von Dimension s (formale Koszul-Relation).
2. $(a_2f,-a_1f,f)$ mit $f\in I\otimes P_1$, von Dimension $3i$ (ausgewertete Koszul-Relation).

**hergeleitet (Prosa)** — Beide sind tatsächlich im Kern durch Ausmultiplizieren; ihr Schnitt ist null: Die dritte Komponente würde $f=X_0w$ erzwingen, die erste dann $X_2w=a_2X_0w$. Da die X formal unabhängig sind, folgt $w=0$. Dies funktioniert auch bei $2=0$. Setze

$$k_2=\dim\ker D_2-s-3i\ge0,\qquad h_2=\dim K_2(H)-\dim\operatorname{im}D_2\ge0.$$

Aus der Rang-Nullität folgt die gesuchte zweite neue Kandidatenidentität

$$\boxed{L=6n-8s+3i+k_2-h_2.}$$

Äquivalent $6n-L=8s-3i-k_2+h_2$. Beide neuen Größen sind sauber definierte Defekte, nicht stillschweigend nullgesetzte Reste. Die Identität betrifft den gesamten quadratischen Syzygienraum von H; für LPQ auf E ist anschließend die Restriktion des Zeugen auf $E\otimes P_2$ separat zu bilanzieren. Die Identität darf daher nicht mit einer bereits verfügbaren kleineren Kernkappe verwechselt werden.

**hergeleitet (Prosa)** — Warum kann das weiterhelfen? In der bisherigen Rechnung kostet der Übergang $H\to HP_2$ nur den oberen Rang $n+5v$; die Aufspaltung des neuen Kernraums in formal sichtbare Relationen, ausgewertete Relationen und einen Rest wird nicht bepreist. Mit $i,h_1,k_2,h_2$ lassen sich nun der Kettenverlust $s-i$ sowie der tatsächliche quadratische Homologiedefekt voneinander trennen. Ein neuer Fehlerrangsatz könnte insbesondere den Rest $k_2$ mit der Projektion des ersten/zweiten Fehlers koppeln oder den Anteil der diagonalen quadratischen Syzygien in two relativ beschränken. Die neue Identität allein erzwingt dagegen keine bessere Steigung: Im rein skalaren Kettenlimit $s=n=i$ ist sie bei passenden Restgrößen mit $L=n$ vereinbar.

**offen** — In Charakteristik 2 ist eine systematische quadratische Zeugenkonstruktion mit Hasse-Ableitungen bzw. Koeffizienten von Grad 2 aussichtsreicher als eine Wiederholung der gewöhnlichen symmetrischen Ableitungsrechnung, in der der Faktor 2 verschwindet. Dazu muss gezeigt werden, welcher Teil des diagonalen Kerns bereits aus den beiden oben sichtbaren Koszul-Kernräumen stammt und welcher zusätzliche Rangbeitrag kontrolliert werden kann. Als quantitatives Zwischenziel ist $\delta_T\le N$ testbar (Steigung $63/13$ im aktuellen all-LP); $\delta_T=0$ allein führt nur auf 606/125. Für 39/8 über jedem Körper müsste auch der L4-Verlust oder eine alternative direkte Ersatzkopplung kontrolliert werden.

**hergeleitet (Prosa) — Fazit 5:** (b) besitzt schon eine präzise Zielfunktion, eine scharfe skalare Übersetzung und mehrere begrenzte strukturelle Teilerfolge. (c) liefert neue exakte Dimensionsidentitäten, braucht aber erst noch einen unabhängigen Rangzeugen bzw. ein neues Defektbudget. Die beiden Wege sind komplementär, insbesondere für Charakteristik 2.

## Anhang A. Vollständiges LP-Skript und Rohausgabe

**hergeleitet (Prosa)** — Ausgeführt mit Python, SymPy und SciPy. Alle Zeilen sind in der Form `LHS <= 0`, die Gleichungen in der Form `LHS = b*m` gespeichert (normiert $m=1$); `dO=d_Ω`, `dT=δ_T`, `h=h*`, `sig=σ`, `eps=ε`, `kap=κ`, `aS=a''_S`, `DS=D_S`, `tl=t_λ`. Die ungewöhnliche Codezeile `n-m` ist nach Substitution von DIM3 gerade $5(n-m)\le0$; ebenso `L-dimS` nach Substitution der Dimensionsgleichungen. Die ausgegebenen Dualzahlen bedeuten: Gleichungszeilen mit den angegebenen vorzeichenbehafteten ganzzahligen Gewichten addieren, Ungleichungszeilen mit den positiven Gewichten subtrahieren und den nichtnegativen Rest addieren. Das Ergebnis ist `dual denominator` mal die Zielfunktion; die rechte Seite ist exakt `dual denominator` mal der Optimalwert. Die vollständig aufgeführten engen Zeilen und die primalen rationalen Vektoren erlauben eine von HiGHS unabhängige Kontrolle.

```python
from sympy import Matrix, Rational as Q, ilcm
from scipy.optimize import linprog
V='x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 DS aS L qY eO eta tl p aU ell'.split()
def row(**kw):
    assert set(kw)<=set(V),kw
    return [Q(kw.get(k,0)) for k in V]
def model(char, extra=()):
    E=[]; A=[]
    def eq(name,b=0,**kw): E.append((name,row(**kw),Q(b)))
    def le(name,**kw): A.append((name,row(**kw),Q(0)))
    eq('DIM1',x=1,v=-1,g=-1,d=-2,e=-2,h=-1)
    eq('DIM2',3,s=5,x=8,g=-10,d=-15,e=-15,h=-5)
    eq('n=s+v',n=1,s=-1,v=-1)
    eq('ell0',ell0=1,g=-1,dO=-1,q=-1,u=1)
    eq('ell',ell=1,g=-1,d=-1,q=-1,u=1)
    le('s-t-B',s=1,t=-1,B=-1)
    le('2t-B-EE',t=2,B=-1,EE=-1)
    le('2t-B-2nu',t=2,B=-1,nu=-2)
    le('2t-B-2R',t=2,B=-1,R=-2)
    le('EE-d',EE=1,d=-1)
    le('EE-2R',EE=1,R=-2)
    le('R-EE',R=1,EE=-1)
    le('B+R-eps-sig',B=1,R=1,eps=-1,sig=-1)
    le('eps-g-2d',eps=1,g=-1,d=-2)
    le('nu+sig-g-2d',nu=1,sig=1,g=-1,d=-2)
    le('nu-eps',nu=1,eps=-1)
    le('t-s',t=1,s=-1)
    le('t+B-n',t=1,B=1,n=-1)
    le('B+R-n',B=1,R=1,n=-1)
    le('R-eps',R=1,eps=-1)
    le('R43',s=1,t=-1,kap=-3,nu=-4)
    le('kap-B',kap=1,B=-1)
    le('B-2t-kap',B=1,t=-2,kap=-1)
    le('kap+2t-B-EE',kap=1,t=2,B=-1,EE=-1)
    le('s-3g-6d',s=1,g=-3,d=-6)
    le('s-2pair',s=1,eps=-2,sig=-2)
    le('dO-d',dO=1,d=-1)
    le('q-g-d',q=1,g=-1,d=-1)
    le('us-u',us=1,u=-1)
    le('u-us-g',u=1,us=-1,g=-1)
    le('us+nu-d-q',us=1,nu=1,d=-1,q=-1)
    le('sig-us',sig=1,us=-1)
    le('eps-nu-us',eps=1,nu=-1,us=-1)
    le('sig-d-p',sig=1,d=-1,p=-1)
    le('sig-dO-p',sig=1,dO=-1,p=-1)
    le('p-q',p=1,q=-1)
    le('p-sig',p=1,sig=-1)
    le('aU-dO',aU=1,dO=-1)
    le('aU-us',aU=1,us=-1)
    le('d-aU-ell',d=1,aU=-1,ell=-1)
    le('p+aU-us',p=1,aU=1,us=-1)
    le('sig-p-aU',sig=1,p=-1,aU=-1)
    le('eps+sig-DS',eps=1,sig=1,DS=-1)
    le('DS-u-us-ell0',DS=1,u=-1,us=-1,ell0=-1)
    le('DS-u-d-q',DS=1,u=-1,d=-1,q=-1)
    le('u+us+qY-DS',u=1,us=1,qY=1,DS=-1)
    le('R-aS',R=1,aS=-1)
    le('aS-d',aS=1,d=-1)
    le('N0',s=2,B=1,R=1,aS=2,DS=-3,us=-1,nu=-3)
    le('nu-qY',nu=1,qY=-1)
    le('qY-ell0',qY=1,ell0=-1)
    le('Q20',qY=1,nu=-4,h=-1)
    le('Q24',qY=1,nu=-2,v=-1,h=-1)
    le('L-n-5v',L=1,n=-1,v=-5)
    le('n-L',n=1,L=-1)
    le('n-m',n=-2,x=-3,g=5,d=5,e=5)
    # dim S = (9m+x)/5-g = 3n-s? use m via DIM3: 9m=15n+9x-15g-15d-15e
    le('L-dimS',L=1,n=-3,x=-2,g=4,d=3,e=3)
    le('eO-EE',eO=1,EE=-1)
    le('eta-eO',eta=1,eO=-1)
    le('eta-2nu',eta=1,nu=-2)
    le('EE-eO-2nu',EE=1,eO=-1,nu=-2)
    le('2t-B-eO',t=2,B=-1,eO=-1)
    le('LPQ',n=6,B=-6,L=-1,qY=-1,eO=-3,dT=-1)
    le('new-kernel',n=6,B=-9,L=-1,h=-1,eta=-3,s=1)
    le('dT-h-v-B',dT=1,h=-1,v=-1,B=-1)
    le('dT-2v-B',dT=1,v=-2,B=-1)
    le('dT-2N',dT=1,n=-2,B=2)
    le('dT-2(N-t)-B',dT=1,n=-2,B=1,t=2)
    le('tl-dO-g',tl=1,dO=-1,g=-1)
    le('tl-q',tl=1,q=-1)
    le('eps-dO-tl',eps=1,dO=-1,tl=-1)
    if char=='odd':
        eq('dT=0',dT=1)
        le('sig-eps+nu',sig=1,eps=-1,nu=1)
        le('p-tl',p=1,tl=-1)
        le('global-pair',eps=1,sig=1,qY=1,dO=-2,q=-2)
        le('FPall',n=6,L=-1,dO=-12,q=-12,qY=5)
        le('FP6a',n=6,L=-1,dO=-12,tl=-12,h=-1,nu=2)
        le('FP6b',n=6,L=-1,dO=-12,tl=-6,p=-6,h=-1,nu=-4)
    for name,kw in extra: le(name,**kw)
    return E,A

def solve(char,extra=(),objective=None,verbose=True):
    E,A=model(char,extra); c=Matrix(row(x=1) if objective is None else row(**objective)); G=Matrix([r for _,r,_ in E]); H=Matrix([b for _,_,b in E]); M=Matrix([r for _,r,_ in A]); b=Matrix([b for _,_,b in A]);
    f=linprog(list(c),A_ub=M.tolist(),b_ub=list(b),A_eq=G.tolist(),b_eq=list(H),bounds=(0,None),method='highs')
    if not f.success: raise ValueError(f.message)
    # exact reconstruction of primal from nonzero support and active constraints
    J=[i for i,w in enumerate(f.x) if abs(w)>1e-8]; I=[i for i,w in enumerate(f.ineqlin.residual) if abs(w)<1e-8]
    K=G.col_join(M[I,:]); bb=H.col_join(b[I,:]); sol,pars=K[:,J].gauss_jordan_solve(bb); assert not pars
    z=Matrix.zeros(len(V),1)
    for i,w in zip(J,sol): z[i]=w
    assert G*z==H and all(w>=0 for w in z) and all(w>=0 for w in b-M*z)
    C=Matrix.hstack(G.T,-M.T,Matrix.eye(len(V)))
    weights=list(f.eqlin.marginals)+list(-f.ineqlin.marginals)+list(f.lower.marginals)
    J=[i for i,w in enumerate(weights) if abs(w)>1e-8]; sol,pars=C[:,J].gauss_jordan_solve(c); assert not pars
    w=Matrix.zeros(C.cols,1)
    for i,a in zip(J,sol): w[i]=a
    lam=w[:len(E),0]; y=w[len(E):len(E)+len(A),0]; rest=w[len(E)+len(A):,0]
    assert all(a>=0 for a in y) and all(a>=0 for a in rest) and C*w==c
    val=(c.T*z)[0]; assert (H.T*lam-b.T*y)[0]==val
    D=ilcm(*[a.q for a in w],1)
    if verbose:
        print(char, [name for name,_ in extra], 'objective=',val,'r/m=',(24+z[V.index('x')])/5)
        print('primal', {k:str(a) for k,a in zip(V,z) if a})
        print('tight', [name for (name,_,_),a in zip(A,b-M*z) if not a])
        print('dual denominator',D,'eq',{name:int(a*D) for (name,_,_),a in zip(E,lam) if a},'subtract',{name:int(a*D) for (name,_,_),a in zip(A,y) if a},'nonneg',{k:int(a*D) for k,a in zip(V,rest) if a})
    return val,z
if __name__=='__main__':
    for char in ['all','odd','two']:
        solve(char)
        solve(char,[('9',dict(tl=4,dO=4,d=-5,g=-3))])
        solve(char,[('u<=d',dict(u=1,d=-1))])
    for cap in [Q(1),Q(0)]:
        solve('all',[('diagonal cap',dict(dT=1,n=-cap,B=cap))])
    for p0 in [Q(1,4),Q(3,8),Q(1,2),Q(1)]:
        gamma=5*p0/(6-p0)
        for char in ['all','odd']:
            val,z=solve(char,[('d>=gamma*n',dict(n=gamma,d=-1))])
            assert val==p0
    # Thresholds in the two preferred families, plus their zero caps.
    for char,typ,a,target in [('all','u',Q(89,75),Q(1,4)),('all','u',Q(0),Q(3,8)),('odd','u',Q(9,5),Q(1,4)),('odd','u',Q(1,5),Q(3,8)),('all','s',Q(23,5),Q(1,4)),('all','s',Q(3),Q(3,8)),('odd','s',Q(23,5),Q(1,4)),('odd','s',Q(3),Q(3,8))]:
        val,z=solve(char,[(typ+' cap',{typ:1,'d':-a})]); assert val==target
        assert z[V.index('d')]>0 and z[V.index(typ)]==a*z[V.index('d')]
    for char in ['all','odd']:
        for typ in ['s','u','B']:
            solve(char,[(typ+'=0',{typ:1})])
    E,A=model('odd'); z=Matrix(row(x=1,d=Q(1,2),n=Q(1,2),s=Q(1,2),B=Q(1,2),eps=Q(1,4),sig=Q(1,4),kap=Q(1,2),u=Q(1,2),us=Q(1,2),dO=Q(1,2),q=Q(1,2),ell=Q(1,2),ell0=Q(1,2),DS=1,L=Q(1,2),aU=Q(1,4)))
    assert all(w>=0 for w in z)
    assert all((Matrix([r])*z)[0]==b for _,r,b in E)
    assert all((Matrix([r])*z)[0]<=b for _,r,b in A)
    print('pure d at x=1:',{k:str(a) for k,a in zip(V,z) if a})
    for cap in [Q(1),Q(0)]:
        solve('all',[('9',dict(tl=4,dO=4,d=-5,g=-3)),('diagonal cap',dict(dT=1,n=-cap,B=cap))])
    solve('all',[('9',dict(tl=4,dO=4,d=-5,g=-3)),('diagonal cap',dict(dT=1)),('L4-size',dict(sig=1,eps=-1,nu=1))])

```

**hergeleitet (Prosa)** — Ungekürzte Rohausgabe des ausgeführten Skripts:

```text
all [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -45} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'nu': 40, 'aS': 30}
all ['9'] objective= 9/34 r/m= 165/34
primal {'x': '9/34', 'd': '9/68', 'n': '39/68', 's': '39/68', 't': '39/272', 'B': '117/272', 'eps': '45/272', 'sig': '9/34', 'dT': '39/136', 'kap': '39/272', 'u': '9/34', 'dO': '9/68', 'q': '9/68', 'us': '9/34', 'DS': '9/17', 'L': '39/68', 'tl': '9/272', 'p': '9/68', 'aU': '9/68'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'eps-dO-tl', '9']
dual denominator 68 eq {'DIM1': 20, 'DIM2': 6} subtract {'s-t-B': 25, 'EE-2R': 15, 'B+R-eps-sig': 40, 'nu+sig-g-2d': 40, 'R43': 5, 'kap+2t-B-EE': 15, 'eps-dO-tl': 40, '9': 10} nonneg {'v': 20, 'g': 10, 'e': 130, 'h': 50, 'R': 10, 'nu': 20}
all ['u<=d'] objective= 39/149 r/m= 723/149
primal {'x': '39/149', 'd': '39/298', 'n': '171/298', 's': '171/298', 't': '57/298', 'B': '57/149', 'R': '3/298', 'EE': '3/149', 'eps': '39/149', 'sig': '39/298', 'nu': '39/298', 'dT': '57/149', 'u': '39/298', 'dO': '39/298', 'q': '39/298', 'us': '39/298', 'ell0': '39/298', 'DS': '117/298', 'aS': '3/298', 'L': '171/298', 'qY': '39/298', 'eO': '3/149', 'tl': '39/298', 'aU': '39/298', 'ell': '39/298'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'aU-dO', 'aU-us', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'dT-h-v-B', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'u<=d']
dual denominator 149 eq {'DIM1': 45, 'DIM2': 13, 'n=s+v': 65, 'ell0': -15} subtract {'EE-2R': 45, 'B+R-eps-sig': 90, 'eps-g-2d': 90, 'dO-d': 15, 'q-g-d': 15, 'us-u': 90, 'sig-us': 90, 'DS-u-us-ell0': 15, 'u+us+qY-DS': 15, 'L-n-5v': 15, 'eO-EE': 45, 'LPQ': 15, 'dT-h-v-B': 10, 'dT-2N': 5, 'u<=d': 75} nonneg {'v': 25, 'g': 55, 'e': 285, 'h': 100}
odd [] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 75 eq {'DIM1': 27, 'DIM2': 6, 'n=s+v': 30} subtract {'dO-d': 144, 'L-n-5v': 6, 'tl-dO-g': 72, 'p-tl': 12, 'FP6a': 4, 'FP6b': 2} nonneg {'v': 27, 'g': 15, 'e': 144, 'h': 51}
odd ['9'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '7/24', 'd': '1/24', 'n': '5/12', 's': '1/8', 't': '3/80', 'B': '5/48', 'eps': '5/96', 'sig': '5/96', 'kap': '7/240', 'u': '5/96', 'dO': '1/24', 'q': '1/96', 'us': '5/96', 'DS': '5/48', 'L': '15/8', 'tl': '1/96', 'p': '1/96', 'aU': '1/24'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', '9']
dual denominator 8 eq {'DIM2': 1, 'n=s+v': 5} subtract {'L-n-5v': 1, 'FP6a': 1, '9': 3} nonneg {'g': 1, 'e': 15, 'h': 4, 'nu': 2}
odd ['u<=d'] objective= 3/10 r/m= 243/50
primal {'x': '3/10', 'd': '3/20', 'n': '57/100', 's': '57/100', 't': '19/100', 'B': '19/50', 'R': '7/100', 'EE': '7/50', 'eps': '3/10', 'sig': '3/20', 'nu': '3/20', 'u': '3/20', 'dO': '3/20', 'q': '3/20', 'us': '3/20', 'ell0': '3/20', 'DS': '9/20', 'aS': '7/100', 'L': '57/100', 'qY': '3/20', 'eO': '7/50', 'tl': '3/20', 'p': '3/20', 'ell': '3/20'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'p-sig', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'u<=d']
dual denominator 60 eq {'DIM1': 12, 'DIM2': 6, 'n=s+v': 30, 'dT=0': -5} subtract {'EE-2R': 15, 'B+R-eps-sig': 30, 'dO-d': 12, 'q-g-d': 42, 'eps+sig-DS': 30, 'DS-u-d-q': 30, 'L-n-5v': 6, 'eO-EE': 15, 'LPQ': 5, 'FPall': 1, 'u<=d': 30} nonneg {'v': 12, 'g': 30, 'e': 114, 'h': 42}
two [] objective= 27/122 r/m= 591/122
primal {'x': '27/122', 'g': '3/122', 'd': '6/61', 'n': '36/61', 's': '36/61', 't': '9/61', 'B': '27/61', 'eps': '27/122', 'sig': '27/122', 'dT': '18/61', 'kap': '9/61', 'u': '15/61', 'dO': '6/61', 'q': '15/122', 'us': '27/122', 'DS': '57/122', 'L': '36/61', 'tl': '15/122', 'p': '15/122', 'aU': '6/61'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244 eq {'DIM1': 100, 'DIM2': 18, 'ell0': -45} subtract {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'N0': 15} nonneg {'v': 100, 'e': 470, 'h': 190, 'R': 20, 'nu': 40, 'aS': 30}
two ['9'] objective= 9/34 r/m= 165/34
primal {'x': '9/34', 'd': '9/68', 'n': '39/68', 's': '39/68', 't': '39/272', 'B': '117/272', 'eps': '45/272', 'sig': '9/34', 'dT': '39/136', 'kap': '39/272', 'u': '9/34', 'dO': '9/68', 'q': '9/68', 'us': '9/34', 'DS': '9/17', 'L': '39/68', 'tl': '9/272', 'p': '9/68', 'aU': '9/68'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'eps-dO-tl', '9']
dual denominator 68 eq {'DIM1': 20, 'DIM2': 6} subtract {'s-t-B': 25, 'EE-2R': 15, 'B+R-eps-sig': 40, 'nu+sig-g-2d': 40, 'R43': 5, 'kap+2t-B-EE': 15, 'eps-dO-tl': 40, '9': 10} nonneg {'v': 20, 'g': 10, 'e': 130, 'h': 50, 'R': 10, 'nu': 20}
two ['u<=d'] objective= 39/149 r/m= 723/149
primal {'x': '39/149', 'd': '39/298', 'n': '171/298', 's': '171/298', 't': '57/298', 'B': '57/149', 'R': '3/298', 'EE': '3/149', 'eps': '39/149', 'sig': '39/298', 'nu': '39/298', 'dT': '57/149', 'u': '39/298', 'dO': '39/298', 'q': '39/298', 'us': '39/298', 'ell0': '39/298', 'DS': '117/298', 'aS': '3/298', 'L': '171/298', 'qY': '39/298', 'eO': '3/149', 'tl': '39/298', 'aU': '39/298', 'ell': '39/298'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'aU-dO', 'aU-us', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'dT-h-v-B', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'u<=d']
dual denominator 149 eq {'DIM1': 45, 'DIM2': 13, 'n=s+v': 65, 'ell0': -15} subtract {'EE-2R': 45, 'B+R-eps-sig': 90, 'eps-g-2d': 90, 'dO-d': 15, 'q-g-d': 15, 'us-u': 90, 'sig-us': 90, 'DS-u-us-ell0': 15, 'u+us+qY-DS': 15, 'L-n-5v': 15, 'eO-EE': 45, 'LPQ': 15, 'dT-h-v-B': 10, 'dT-2N': 5, 'u<=d': 75} nonneg {'v': 25, 'g': 55, 'e': 285, 'h': 100}
all ['diagonal cap'] objective= 3/13 r/m= 63/13
primal {'x': '3/13', 'd': '3/26', 'n': '15/26', 's': '15/26', 't': '3/26', 'B': '6/13', 'eps': '3/13', 'sig': '3/13', 'dT': '3/26', 'kap': '3/13', 'u': '3/13', 'dO': '3/26', 'q': '3/26', 'us': '3/13', 'DS': '6/13', 'L': '15/26', 'tl': '3/26', 'p': '3/26', 'aU': '3/26'}
tight ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'diagonal cap']
dual denominator 78 eq {'DIM1': 30, 'DIM2': 6, 'n=s+v': 20, 'ell': -15} subtract {'EE-2R': 15, 'B+R-eps-sig': 20, 'eps-g-2d': 20, 'nu+sig-g-2d': 20, 'q-g-d': 35, 'DS-u-d-q': 20, 'u+us+qY-DS': 5, 'R-aS': 5, 'N0': 5, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'diagonal cap': 5} nonneg {'v': 25, 'e': 150, 'h': 60, 'nu': 5, 'aS': 5, 'ell': 15}
all ['diagonal cap'] objective= 6/25 r/m= 606/125
primal {'x': '6/25', 'd': '3/25', 'n': '72/125', 's': '72/125', 't': '3/25', 'B': '57/125', 'R': '3/125', 'EE': '6/125', 'eps': '6/25', 'sig': '6/25', 'kap': '27/125', 'u': '6/25', 'dO': '3/25', 'q': '3/25', 'us': '6/25', 'DS': '12/25', 'aS': '3/125', 'L': '72/125', 'eO': '6/125', 'tl': '3/25', 'p': '3/25', 'aU': '3/25'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'diagonal cap']
dual denominator 25 eq {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'ell0': -2} subtract {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 10, 'nu+sig-g-2d': 10, 'dO-d': 2, 'q-g-d': 4, 'eps+sig-DS': 2, 'DS-u-d-q': 2, 'qY-ell0': 2, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, 'diagonal cap': 2} nonneg {'v': 9, 'g': 3, 'e': 48, 'h': 19, 'nu': 10}
all ['d>=gamma*n'] objective= 1/4 r/m= 97/20
primal {'x': '1/4', 'd': '1/8', 'n': '23/40', 's': '23/40', 't': '23/120', 'B': '23/60', 'R': '23/1440', 'EE': '23/720', 'eps': '713/2880', 'sig': '437/2880', 'nu': '23/240', 'dT': '23/60', 'u': '437/2880', 'dO': '1/8', 'q': '353/2880', 'us': '437/2880', 'ell0': '23/240', 'DS': '115/288', 'aS': '23/1440', 'L': '23/40', 'qY': '23/240', 'eO': '23/720', 'tl': '353/2880', 'p': '353/2880', 'aU': '7/240', 'ell': '23/240'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'dT-h-v-B', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-q', 'eps-dO-tl', 'd>=gamma*n']
dual denominator 12 eq {'DIM1': 4, 'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 23} nonneg {'v': 9, 'g': 14, 'e': 23, 'h': 9}
odd ['d>=gamma*n'] objective= 1/4 r/m= 97/20
primal {'x': '1/4', 'd': '1/8', 'n': '23/40', 's': '23/40', 't': '73/480', 'B': '203/480', 'R': '77/1440', 'EE': '77/720', 'eps': '71/288', 'sig': '331/1440', 'nu': '1/60', 'kap': '19/160', 'u': '7/30', 'dO': '1/8', 'q': '1/8', 'us': '7/30', 'ell0': '1/60', 'DS': '29/60', 'aS': '77/1440', 'L': '23/40', 'qY': '1/60', 'eO': '77/720', 'tl': '35/288', 'p': '35/288', 'aU': '13/120', 'ell': '1/60'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'd-aU-ell', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'd>=gamma*n']
dual denominator 12 eq {'DIM1': 4, 'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 23} nonneg {'v': 9, 'g': 14, 'e': 23, 'h': 9}
all ['d>=gamma*n'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'd': '3/16', 'n': '9/16', 's': '9/16', 't': '171/1024', 'B': '405/1024', 'R': '9/1024', 'EE': '9/512', 'eps': '117/512', 'sig': '45/256', 'nu': '27/512', 'dT': '171/512', 'kap': '63/1024', 'u': '45/256', 'dO': '3/16', 'q': '21/512', 'us': '45/256', 'ell0': '27/512', 'DS': '207/512', 'aS': '9/1024', 'L': '9/16', 'qY': '27/512', 'eO': '9/512', 'tl': '21/512', 'p': '21/512', 'aU': '69/512', 'ell': '27/512'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'dT-2N', 'tl-q', 'eps-dO-tl', 'd>=gamma*n']
dual denominator 8 eq {'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 15} nonneg {'v': 5, 'g': 10, 'e': 15, 'h': 5}
odd ['d>=gamma*n'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'd': '3/16', 'n': '9/16', 's': '9/16', 't': '3/16', 'B': '3/8', 'R': '5/64', 'EE': '5/32', 'eps': '35/128', 'sig': '23/128', 'nu': '3/32', 'u': '23/128', 'dO': '3/16', 'q': '11/128', 'us': '23/128', 'ell0': '3/32', 'DS': '29/64', 'aS': '5/64', 'L': '9/16', 'qY': '3/32', 'eO': '5/32', 'tl': '11/128', 'p': '11/128', 'aU': '3/32', 'ell': '3/32'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'd>=gamma*n']
dual denominator 8 eq {'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 15} nonneg {'v': 5, 'g': 10, 'e': 15, 'h': 5}
all ['d>=gamma*n'] objective= 1/2 r/m= 49/10
primal {'x': '1/2', 'd': '1/4', 'n': '11/20', 's': '11/20', 't': '209/1280', 'B': '99/256', 'R': '11/1280', 'EE': '11/640', 'eps': '143/640', 'sig': '11/64', 'nu': '33/640', 'dT': '209/640', 'kap': '77/1280', 'u': '11/64', 'dO': '1/4', 'us': '11/64', 'ell0': '5/64', 'DS': '253/640', 'aS': '11/1280', 'L': '11/20', 'qY': '33/640', 'eO': '11/640', 'aU': '11/64', 'ell': '5/64'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'us-u', 'u-us-g', 'sig-us', 'eps-nu-us', 'p-q', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'dT-2N', 'tl-q', 'd>=gamma*n']
dual denominator 6 eq {'DIM1': -2, 'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 11} nonneg {'v': 3, 'g': 8, 'e': 11, 'h': 3}
odd ['d>=gamma*n'] objective= 1/2 r/m= 49/10
primal {'x': '1/2', 'd': '1/4', 'n': '11/20', 's': '11/20', 't': '11/60', 'B': '11/30', 'R': '11/144', 'EE': '11/72', 'eps': '77/288', 'sig': '253/1440', 'nu': '11/120', 'u': '253/1440', 'dO': '1/4', 'q': '5/288', 'us': '253/1440', 'ell0': '11/120', 'DS': '319/720', 'aS': '11/144', 'L': '11/20', 'qY': '11/120', 'eO': '11/72', 'tl': '5/288', 'p': '5/288', 'aU': '19/120', 'ell': '11/120'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'd>=gamma*n']
dual denominator 6 eq {'DIM1': -2, 'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 11} nonneg {'v': 3, 'g': 8, 'e': 11, 'h': 3}
all ['d>=gamma*n'] objective= 1 r/m= 5
primal {'x': '1', 'h': '1'}
tight ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 't+B-n', 'B+R-n', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'd>=gamma*n']
dual denominator 3 eq {'DIM1': -5, 'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 5} nonneg {'g': 5, 'e': 5}
odd ['d>=gamma*n'] objective= 1 r/m= 5
primal {'x': '1', 'h': '1'}
tight ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 't+B-n', 'B+R-n', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'd>=gamma*n']
dual denominator 3 eq {'DIM1': -5, 'DIM2': 1, 'n=s+v': 5} subtract {'d>=gamma*n': 5} nonneg {'g': 5, 'e': 5}
all ['u cap'] objective= 1/4 r/m= 97/20
primal {'x': '1/4', 'd': '1/8', 'n': '23/40', 's': '23/40', 't': '23/120', 'B': '23/60', 'R': '3/200', 'EE': '3/100', 'eps': '1/4', 'sig': '89/600', 'nu': '61/600', 'dT': '23/60', 'u': '89/600', 'dO': '1/8', 'q': '1/8', 'us': '89/600', 'ell0': '61/600', 'DS': '239/600', 'aS': '3/200', 'L': '23/40', 'qY': '61/600', 'eO': '3/100', 'tl': '1/8', 'p': '7/300', 'aU': '1/8', 'ell': '61/600'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'dT-h-v-B', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'u cap']
dual denominator 156 eq {'DIM1': 52, 'DIM2': 13, 'n=s+v': 65, 'ell0': -77} subtract {'EE-2R': 45, 'B+R-eps-sig': 90, 'eps-g-2d': 28, 'dO-d': 77, 'q-g-d': 77, 'us-u': 90, 'sig-us': 28, 'eps+sig-DS': 62, 'DS-u-us-ell0': 62, 'qY-ell0': 15, 'L-n-5v': 15, 'eO-EE': 45, 'LPQ': 15, 'dT-2v-B': 10, 'dT-2N': 5, 'u cap': 75} nonneg {'v': 22, 'e': 299, 'h': 117}
all ['u cap'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '7/24', 'd': '1/24', 'n': '5/12', 's': '1/8', 't': '1/24', 'B': '1/12', 'eps': '1/12', 'nu': '1/12', 'dT': '1/24', 'dO': '1/24', 'q': '1/24', 'ell0': '1/12', 'DS': '1/12', 'L': '15/8', 'qY': '1/12', 'tl': '1/24', 'ell': '1/12'}
tight ['s-t-B', '2t-B-EE', '2t-B-2R', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-sig', 'aU-us', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', '2t-B-eO', 'LPQ', 'new-kernel', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'u cap']
dual denominator 16 eq {'DIM2': 2, 'ell0': -5} subtract {'s-t-B': 10, '2t-B-2R': 5, 'B+R-eps-sig': 15, 'eps-g-2d': 10, 'dO-d': 5, 'q-g-d': 5, 'us-u': 15, 'sig-us': 10, 'eps+sig-DS': 5, 'DS-u-us-ell0': 5, 'u cap': 15} nonneg {'e': 30, 'h': 10, 'R': 5}
odd ['u cap'] objective= 1/4 r/m= 97/20
primal {'x': '1/4', 'd': '1/8', 'n': '23/40', 's': '23/40', 't': '3/20', 'B': '17/40', 'R': '1/20', 'EE': '1/10', 'eps': '1/4', 'sig': '9/40', 'nu': '1/40', 'kap': '1/8', 'u': '9/40', 'dO': '1/8', 'q': '1/8', 'us': '9/40', 'ell0': '1/40', 'DS': '19/40', 'aS': '1/20', 'L': '23/40', 'qY': '1/40', 'eO': '1/10', 'tl': '1/8', 'p': '1/8', 'aU': '1/10', 'ell': '1/40'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'u cap']
dual denominator 72 eq {'DIM1': 24, 'DIM2': 6, 'n=s+v': 30, 'dT=0': -5} subtract {'EE-2R': 15, 'B+R-eps-sig': 30, 'dO-d': 72, 'q-g-d': 12, 'us-u': 30, 'p+aU-us': 30, 'sig-p-aU': 30, 'L-n-5v': 6, 'eO-EE': 15, 'LPQ': 5, 'tl-dO-g': 30, 'eps-dO-tl': 30, 'FPall': 1, 'u cap': 30} nonneg {'v': 24, 'g': 42, 'e': 138, 'h': 54}
odd ['u cap'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '7/24', 'd': '1/24', 'n': '5/12', 's': '1/8', 't': '11/240', 'B': '11/120', 'eps': '1/12', 'sig': '1/120', 'nu': '3/40', 'u': '1/120', 'dO': '1/24', 'q': '1/24', 'us': '1/120', 'ell0': '3/40', 'DS': '11/120', 'L': '15/8', 'qY': '3/40', 'tl': '1/24', 'p': '1/120', 'ell': '3/40'}
tight ['2t-B-EE', '2t-B-2R', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-sig', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', '2t-B-eO', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'global-pair', 'FPall', 'u cap']
dual denominator 48 eq {'DIM2': 6, 'n=s+v': 30, 'dT=0': -5} subtract {'EE-2R': 15, 'B+R-eps-sig': 30, 'dO-d': 12, 'q-g-d': 42, 'eps+sig-DS': 30, 'DS-u-d-q': 30, 'L-n-5v': 6, 'eO-EE': 15, 'LPQ': 5, 'FPall': 1, 'u cap': 30} nonneg {'g': 18, 'e': 90, 'h': 30}
all ['s cap'] objective= 1/4 r/m= 97/20
primal {'x': '1/4', 'd': '1/8', 'n': '23/40', 's': '23/40', 't': '23/120', 'B': '23/60', 'R': '23/1440', 'EE': '23/720', 'eps': '713/2880', 'sig': '437/2880', 'nu': '23/240', 'dT': '23/60', 'u': '437/2880', 'dO': '1/8', 'q': '353/2880', 'us': '437/2880', 'ell0': '23/240', 'DS': '115/288', 'aS': '23/1440', 'L': '23/40', 'qY': '23/240', 'eO': '23/720', 'tl': '353/2880', 'p': '353/2880', 'aU': '7/240', 'ell': '23/240'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-q', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'new-kernel', 'dT-h-v-B', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-q', 'eps-dO-tl', 's cap']
dual denominator 12 eq {'DIM1': 4, 'DIM2': 1} subtract {'s cap': 5} nonneg {'v': 4, 'g': 14, 'e': 23, 'h': 9}
all ['s cap'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '25/72', 'd': '1/72', 'n': '7/18', 's': '1/24', 't': '1/40', 'B': '1/18', 'eps': '1/36', 'sig': '1/36', 'dT': '1/8', 'kap': '1/180', 'u': '1/36', 'dO': '1/72', 'q': '1/72', 'us': '1/36', 'DS': '1/18', 'L': '15/8', 'tl': '1/72', 'p': '1/72', 'aU': '1/72'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'new-kernel', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 's cap']
dual denominator 8 eq {'DIM2': 1} subtract {'s cap': 5} nonneg {'g': 10, 'e': 15, 'h': 5}
odd ['s cap'] objective= 1/4 r/m= 97/20
primal {'x': '1/4', 'd': '1/8', 'n': '23/40', 's': '23/40', 't': '73/480', 'B': '203/480', 'R': '77/1440', 'EE': '77/720', 'eps': '71/288', 'sig': '331/1440', 'nu': '1/60', 'kap': '19/160', 'u': '7/30', 'dO': '1/8', 'q': '1/8', 'us': '7/30', 'ell0': '1/60', 'DS': '29/60', 'aS': '77/1440', 'L': '23/40', 'qY': '1/60', 'eO': '77/720', 'tl': '35/288', 'p': '35/288', 'aU': '13/120', 'ell': '1/60'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'd-aU-ell', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'n-L', 'eO-EE', 'LPQ', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 's cap']
dual denominator 12 eq {'DIM1': 4, 'DIM2': 1} subtract {'s cap': 5} nonneg {'v': 4, 'g': 14, 'e': 23, 'h': 9}
odd ['s cap'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '1/3', 'd': '1/48', 'n': '19/48', 's': '1/16', 't': '3/80', 'B': '1/12', 'eps': '1/24', 'sig': '1/24', 'kap': '1/120', 'u': '1/24', 'dO': '1/48', 'q': '1/48', 'us': '1/24', 'DS': '1/12', 'L': '15/8', 'tl': '1/48', 'p': '1/48', 'aU': '1/48'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 's cap']
dual denominator 8 eq {'DIM2': 1} subtract {'s cap': 5} nonneg {'g': 10, 'e': 15, 'h': 5}
all ['s=0'] objective= 13/33 r/m= 161/33
primal {'x': '13/33', 'v': '37/99', 'd': '1/99', 'n': '37/99', 'B': '4/99', 'eps': '2/99', 'sig': '2/99', 'dT': '4/33', 'kap': '4/99', 'u': '2/99', 'dO': '1/99', 'q': '1/99', 'us': '2/99', 'DS': '4/99', 'L': '62/33', 'tl': '1/99', 'p': '1/99', 'aU': '1/99'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't-s', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'new-kernel', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 's=0']
dual denominator 99 eq {'DIM1': -15, 'DIM2': 13, 'n=s+v': 15} subtract {'B+R-eps-sig': 45, 'nu+sig-g-2d': 45, 'dO-d': 90, 'L-dimS': 5, 'eta-2nu': 15, 'new-kernel': 5, 'tl-dO-g': 45, 'eps-dO-tl': 45, 's=0': 45} nonneg {'g': 45, 'e': 180, 'h': 45, 'R': 45, 'nu': 15}
all ['u=0'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '7/24', 'd': '1/24', 'n': '5/12', 's': '1/8', 't': '1/24', 'B': '1/12', 'eps': '1/12', 'nu': '1/12', 'dT': '1/24', 'dO': '1/24', 'q': '1/24', 'ell0': '1/12', 'DS': '1/12', 'L': '15/8', 'qY': '1/12', 'tl': '1/24', 'ell': '1/12'}
tight ['s-t-B', '2t-B-EE', '2t-B-2R', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-sig', 'aU-us', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', '2t-B-eO', 'LPQ', 'new-kernel', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'u=0']
dual denominator 16 eq {'DIM2': 2, 'ell0': -5} subtract {'s-t-B': 10, '2t-B-2R': 5, 'B+R-eps-sig': 15, 'eps-g-2d': 10, 'dO-d': 5, 'q-g-d': 5, 'us-u': 15, 'sig-us': 10, 'eps+sig-DS': 5, 'DS-u-us-ell0': 5, 'u=0': 15} nonneg {'e': 30, 'h': 10, 'R': 5}
all ['B=0'] objective= 4/9 r/m= 44/9
primal {'x': '4/9', 'v': '1/3', 'h': '1/9', 'n': '1/3', 'dT': '1/9', 'L': '17/9'}
tight ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'new-kernel', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'B=0']
dual denominator 27 eq {'DIM1': -15, 'DIM2': 4, 'n=s+v': 15} subtract {'EE-d': 15, 'L-dimS': 5, 'eO-EE': 15, 'eta-eO': 15, 'new-kernel': 5, 'B=0': 45} nonneg {'g': 45, 'd': 30, 'e': 45}
odd ['s=0'] objective= 27/67 r/m= 327/67
primal {'x': '27/67', 'v': '25/67', 'd': '1/67', 'n': '25/67', 'B': '4/67', 'eps': '2/67', 'sig': '2/67', 'kap': '4/67', 'u': '2/67', 'dO': '1/67', 'q': '1/67', 'us': '2/67', 'DS': '4/67', 'L': '126/67', 'tl': '1/67', 'p': '1/67', 'aU': '1/67'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't-s', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 's=0']
dual denominator 67 eq {'DIM1': -15, 'DIM2': 9, 'n=s+v': 15} subtract {'dO-d': 120, 'L-dimS': 5, 'tl-dO-g': 60, 'FP6a': 5, 's=0': 30} nonneg {'g': 35, 'e': 120, 'h': 25, 'nu': 10}
odd ['u=0'] objective= 43/113 r/m= 551/113
primal {'x': '43/113', 'v': '33/113', 'd': '5/113', 'n': '47/113', 's': '14/113', 't': '5/113', 'B': '10/113', 'eps': '10/113', 'nu': '10/113', 'dO': '5/113', 'q': '5/113', 'ell0': '10/113', 'DS': '10/113', 'L': '212/113', 'qY': '10/113', 'tl': '5/113', 'ell': '10/113'}
tight ['2t-B-EE', '2t-B-2R', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'p-sig', 'aU-us', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', '2t-B-eO', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'global-pair', 'FPall', 'u=0']
dual denominator 1356 eq {'DIM1': -60, 'DIM2': 172, 'n=s+v': 860, 'dT=0': -75} subtract {'EE-2R': 225, 'B+R-eps-sig': 450, 'dO-d': 1260, 'q-g-d': 1260, 'us-u': 900, 'sig-us': 450, 'eps-nu-us': 450, 'nu-qY': 450, 'L-n-5v': 160, 'L-dimS': 20, 'eO-EE': 225, 'LPQ': 75, 'FPall': 105, 'u=0': 900} nonneg {'g': 480, 'e': 2520, 'h': 800}
odd ['B=0'] objective= 9/19 r/m= 93/19
primal {'x': '9/19', 'v': '6/19', 'h': '3/19', 'n': '6/19', 'L': '36/19'}
tight ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'B=0']
dual denominator 171 eq {'DIM1': -135, 'DIM2': 27, 'n=s+v': 135, 'dT=0': -40} subtract {'EE-d': 120, 'dO-d': 60, 'q-g-d': 75, 'DS-u-d-q': 15, 'u+us+qY-DS': 15, 'L-dimS': 45, 'eO-EE': 120, 'LPQ': 40, 'FPall': 5, 'B=0': 240} nonneg {'g': 240, 'e': 270, 'us': 15}
pure d at x=1: {'x': '1', 'd': '1/2', 'n': '1/2', 's': '1/2', 'B': '1/2', 'eps': '1/4', 'sig': '1/4', 'kap': '1/2', 'u': '1/2', 'dO': '1/2', 'q': '1/2', 'us': '1/2', 'ell0': '1/2', 'DS': '1', 'L': '1/2', 'aU': '1/4', 'ell': '1/2'}
all ['9', 'diagonal cap'] objective= 168/613 r/m= 2976/613
primal {'x': '168/613', 'd': '84/613', 'n': '351/613', 's': '351/613', 't': '117/613', 'B': '234/613', 'R': '39/613', 'EE': '78/613', 'eps': '105/613', 'sig': '168/613', 'dT': '117/613', 'kap': '78/613', 'u': '168/613', 'dO': '84/613', 'q': '84/613', 'us': '168/613', 'DS': '336/613', 'aS': '39/613', 'L': '351/613', 'eO': '78/613', 'tl': '21/613', 'p': '84/613', 'aU': '84/613'}
tight ['s-t-B', '2t-B-2nu', 'EE-2R', 'B+R-eps-sig', 'nu+sig-g-2d', 't+B-n', 'R43', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'new-kernel', 'eps-dO-tl', '9', 'diagonal cap']
dual denominator 613 eq {'DIM1': 165, 'DIM2': 56, 'n=s+v': 160} subtract {'s-t-B': 100, 'EE-2R': 180, 'B+R-eps-sig': 360, 'nu+sig-g-2d': 160, 'R43': 20, 'kap+2t-B-EE': 60, 'q-g-d': 200, 'sig-d-p': 200, 'p-q': 200, 'Q24': 40, 'L-n-5v': 40, 'eO-EE': 120, 'LPQ': 40, 'eps-dO-tl': 360, '9': 90, 'diagonal cap': 40} nonneg {'v': 85, 'g': 95, 'e': 1170, 'h': 405}
all ['9', 'diagonal cap'] objective= 12/41 r/m= 996/205
primal {'x': '12/41', 'd': '6/41', 'n': '117/205', 's': '117/205', 't': '117/820', 'B': '351/820', 'R': '39/820', 'EE': '39/410', 'eps': '15/82', 'sig': '12/41', 'kap': '117/820', 'u': '12/41', 'dO': '6/41', 'q': '6/41', 'us': '12/41', 'DS': '24/41', 'aS': '39/820', 'L': '117/205', 'eO': '39/410', 'tl': '3/82', 'p': '6/41', 'aU': '6/41'}
tight ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'eps-dO-tl', '9', 'diagonal cap']
dual denominator 41 eq {'DIM1': 9, 'DIM2': 4, 'n=s+v': 20} subtract {'EE-2R': 12, 'B+R-eps-sig': 24, 'nu+sig-g-2d': 24, 'Q24': 4, 'L-n-5v': 4, 'eO-EE': 12, 'LPQ': 4, 'eps-dO-tl': 24, '9': 6, 'diagonal cap': 4} nonneg {'v': 5, 'g': 7, 'e': 78, 'h': 25, 'nu': 16}
all ['9', 'diagonal cap', 'L4-size'] objective= 3/8 r/m= 39/8
primal {'x': '3/8', 'v': '7/24', 'd': '1/24', 'n': '5/12', 's': '1/8', 't': '3/80', 'B': '5/48', 'eps': '5/96', 'sig': '5/96', 'kap': '7/240', 'u': '5/96', 'dO': '1/24', 'q': '1/96', 'us': '5/96', 'DS': '5/48', 'L': '15/8', 'tl': '1/96', 'p': '1/96', 'aU': '1/24'}
tight ['EE-2R', 'R-EE', 'B+R-eps-sig', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-q', 'eps-dO-tl', '9', 'diagonal cap', 'L4-size']
dual denominator 8 eq {'DIM2': 1, 'n=s+v': 5} subtract {'EE-2R': 3, 'B+R-eps-sig': 6, 'Q20': 1, 'L-n-5v': 1, 'eO-EE': 3, 'LPQ': 1, 'eps-dO-tl': 12, '9': 3, 'diagonal cap': 1, 'L4-size': 6} nonneg {'g': 1, 'e': 15, 'h': 4, 'nu': 2}

```

## Anhang B. Rationale HK-Positivkontrolle

**hergeleitet (Prosa)** — Die linearen Formen der HK-Konstruktion aus AG werden in ihrer dortigen Koordinatenreihenfolge eingesetzt. Die Ausgabekoeffizienten werden neu bestimmt; anschließend werden die Brent-Gleichungen und die Ränge über dem rationalen Funktionenkörper exakt geprüft.

```python
from sympy import Matrix, symbols, Rational, eye, cancel

def transform_pair(pair_prods, M_A, idx_i, idx_j):
    det = M_A[0][0]*M_A[1][1] - M_A[0][1]*M_A[1][0]
    M_B = [[M_A[1][1]*det, -M_A[0][1]*det], [-M_A[1][0]*det, M_A[0][0]*det]]
    res = []
    for u4, v4 in pair_prods:
        u6, v6 = [0]*6, [0]*6
        for loc, glob in [(0, idx_i), (1, idx_j)]:
            u6[glob] += u4[loc]*M_A[0][0] + u4[2+loc]*M_A[0][1]
            u6[3+glob] += u4[loc]*M_A[1][0] + u4[2+loc]*M_A[1][1]
            v6[glob] += v4[loc]*M_B[0][0] + v4[2+loc]*M_B[1][0]
            v6[3+glob] += v4[loc]*M_B[0][1] + v4[2+loc]*M_B[1][1]
        res.append((u6,v6))
    return res
extra01=[([1,0,0,1],[0,1,1,0]),([-1,1,0,0],[1,1,0,0]),([0,0,1,-1],[0,0,1,1])]
prods=[([1,0,0,0,0,0],[1,0,0,-1,0,0]),([1,0,0,1,0,0],[0,0,0,1,0,0]),([0,1,0,0,1,0],[0,1,0,0,0,0]),([0,0,0,0,1,0],[0,-1,0,0,1,0]),([0,0,1,0,0,0],[0,0,1,0,0,0]),([0,0,0,0,0,1],[0,0,0,0,0,1])]+transform_pair(extra01,[[1,0],[0,1]],0,1)+transform_pair(extra01,[[1,0],[1,-1]],0,2)+transform_pair(extra01,[[-1,1],[0,1]],2,1)
T=Matrix([[a[i]*b[j] for a,b in prods] for i in range(6) for j in range(6)])
Y=Matrix([[int(i//3==j//3 and i%3==k//3 and j%3==k%3) for k in range(9)] for i in range(6) for j in range(6)])
try:
    G,pars=T.gauss_jordan_solve(Y)
    assert T*G==Y
    print('Brent valid', T.rank(),pars.shape)
except ValueError:
    print('Brent no solution');raise
z=symbols('z'); A=Matrix([a[:3] for a,b in prods]).T; B=Matrix([a[3:] for a,b in prods]).T; p=Matrix([b[:3] for a,b in prods]); q=Matrix([b[3:] for a,b in prods]); X=Matrix([[1,2,4],[0,1,0],[0,0,1]]); A=X*A;B=X*B; D=A+z*B; assert all(D[0,i]!=0 for i in range(15)); J=q-z*p; C=Matrix.hstack(*G.T.nullspace())
# polynomial matrices: exact rank over Q(z) via DomainMatrix
from sympy.polys.matrices import DomainMatrix
def rank(M):return DomainMatrix.from_Matrix(M).to_field().rank()
def ns(M):return DomainMatrix.from_Matrix(M).to_field().nullspace().to_Matrix().T
mult=lambda i,M:Matrix.diag(*list(D[i,:]))*M
S=Matrix.hstack(*[mult(i,J) for i in range(3)]); Q=Matrix.hstack(*[mult(i,C) for i in range(3)])
g=6-rank(S);rho=9-rank(S);d=rank(Q)-6-rho
# h in J, a_i h in J; solve D_i J H - D_0 J K_i=0
Z=Matrix.zeros(15,3); M=mult(1,J).row_join(-mult(0,J)).row_join(Z).col_join(mult(2,J).row_join(Z).row_join(-mult(0,J)))
n=9-rank(M);e=3*6-9+n-rank(Q)
print('HK profile m=3 r=15 dimS=',rank(S),'dimC=',rank(Q),'rho=',rho,'n=',n,'g=',g,'d=',d,'e=',e)

```

**hergeleitet (Prosa)** — Rohausgabe:

```text
Brent valid 15 (0, 9)
HK profile m=3 r=15 dimS= 6 dimC= 9 rho= 3 n= 0 g= 0 d= 0 e= 0
```

## Abschließende Empfehlung

**hergeleitet (Prosa)** — Zuerst Weg (b) bei $2\ne0$ verfolgen, weil schon die eine konkrete Zeile (9) exakt 39/8 liefert. Als Erfolgskriterium sollte ein relativer projizierter Rangverlust für wachsende Ω-Defekte gelten, insbesondere $3d_\Omega/4$ im reinen d-Stratum, nicht nur der Ausschluss eines atomaren Profils. Parallel Weg (c) mit den expliziten neuen Defekten $h_1,k_2,h_2$ und einer charakteristikfreien Zeugenrechnung vorbereiten. In Charakteristik 2 sollte der nächste Versuch sowohl eine proportionale Diagonalkernkappe als auch eine neue Kopplung des zweiten Fehlers anvisieren. Weitere bloße Umgewichtungen der bereits verfügbaren skalaren Zeilen sind angesichts der exakten Primal-Dual-Grenzen nicht prioritär.
