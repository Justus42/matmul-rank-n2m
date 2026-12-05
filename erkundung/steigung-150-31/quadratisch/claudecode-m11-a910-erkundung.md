Außerhalb der Stufen, ungeprüft, kein Status.

# Rechnerische Erkundung von (A9.10) bei m = 11, Verteilung (11,14)

## §0. Lesestand und Ergebnis

**übernommen (Quelle)** — Lesestand: `main` bei `f3b7a05ad9b8861c8d7ad346967076e262c8d45c`. Gelesen: `erkundung/astra-lage-9/openrouter/astra-m11-nullueberschuss.md` (A9) §4, dazu §§0–3 zur Orientierung; unter `erkundung/steigung-150-31/quadratisch/` die Datei `chatgpt-36-m11-a910.md` (C36) ganz, `chatgpt-34-m11-quotient.md` (C34) §0, §1.1 und §3, `chatgpt-29-m11-zweites-tupel.md` (C29) §0, §1, §2.1–2.3 und §4. Nicht gelesen wurden die im Auftrag gesperrten Dateien. Kein Fremdmodell, kein Subagent, kein Lean.

**offen** — Ergebnis der Rechnung: In 660 zulässigen Instanzen aus elf Familien über GF(p), p = 2³¹ − 1, gilt stets $\mathcal D(U_H)=D_{\rm inv}$ und $\dim\mathcal D(U_H)\in\{12,15,16\}$. Damit ist in jeder Instanz $s\ge\dim\mathcal D\ge12$. Ein Fall mit $\dim\mathcal D\le11$ trat nicht auf, der Segre-Test für eine Überdeckung mit elf zerlegbaren Tensoren musste daher nie ausgeführt werden. Der Wert 12 wird genau in den Familien mit $\dim U_{\max}=4$ angenommen (Bezeichnung in §1.2); dort ist die Schranke ohne Reserve.

**hergeleitet (Prosa)** — Nebenbei ergeben sich drei kurze lineare Aussagen (§1.1, §1.2): eine Umformulierung der Multiplikatorbedingung durch Segre-Punkte, die Identität (36.4) aus C36 und die Schranke $\dim U_{\max}\le4$ aus der Bijektivität von $\mathcal L$, die auch die Unabhängigkeit der neun Normalenprodukte bereits enthält.

## §1. Teil 1: Konstruktion zulässiger Ω-Daten

### 1.1 Umformulierung der Bedingung $A_iU_H,B_iU_H\subseteq V$

**übernommen (Quelle)** — Voraussetzungen von (A9.10) nach A9 §4 und C36 §1: zwölf Paare $A^\omega,B^\omega\in F^3$, jeweils linear unabhängig; $V\subset F^{12}$, $\dim V=8$, mit bijektiver Rohpaarabbildung $\mathcal L(f_0,f_1,f_2)=(\sum_iA_if_i,\sum_iB_if_i)$ auf $V^3$; $U_H\subset F^{12}$, $\dim U_H=3$, mit $A_iU_H,B_iU_H\subseteq V$; die neun Vektoren $n_iu_l$ unabhängig, $n=A\times B$ stellenweise.

**hergeleitet (Prosa)** — Setze $K'=\operatorname{span}(A_0,A_1,A_2,B_0,B_1,B_2)\subseteq F^{12}$, $k=\dim K'$, und wähle Basen $\kappa_1,\dots,\kappa_k$ von $K'$ und $u_1,u_2,u_3$ von $U_H$. Die Bedingung $A_iU_H,B_iU_H\subseteq V$ ist gleichwertig mit $W:=K'U_H\subseteq V$, weil $V$ ein Unterraum ist. Der Raum $W$ ist das Bild von $K'\otimes U_H\to F^{12}$, $\kappa_j\otimes u_l\mapsto\kappa_ju_l$. Seine Matrix hat in Zeile $\omega$ den Vektor $\kappa^\omega\otimes u^\omega\in F^k\otimes F^3$, wobei $\kappa^\omega=(\kappa_j)_\omega$ und $u^\omega=(u_l)_\omega$. Also ist $\dim W$ die Dimension des Spanns der zwölf Segre-Punkte $\kappa^\omega\otimes u^\omega$. Zulässige Daten verlangen deshalb, dass diese zwölf Rang-eins-Tensoren höchstens acht Dimensionen aufspannen. Umgekehrt liefert jede solche Punktwahl mit einer Matrix $\Gamma\in F^{6\times k}$ vom Rang $k$, $(A^\omega,B^\omega)=\Gamma\kappa^\omega$, und jedem $V\supseteq W$ der Dimension acht die beiden ersten Voraussetzungsgruppen. Bijektivität und Normalenbedingung sind danach gesondert zu prüfen.

**offen** — Zählheuristik, nicht hergeleitet: Der Schnitt eines allgemeinen $\mathbb P^7$ mit $\mathrm{Seg}(\mathbb P^{k-1}\times\mathbb P^2)\subset\mathbb P^{3k-1}$ hat erwartete Dimension $9-2k$. Für $k=2$ ist die Bedingung leer ($\dim W\le6$), für $k=3$ bleibt eine dreidimensionale Punktmenge, für $k=4$ eine Kurve, für $k=5,6$ erwartungsgemäß nichts. Daten mit $k\ge5$ entstehen nur aus besonderen $\mathbb P^7$, etwa aus rationalen Normkurven (Familien R unten). In der Rechnung ergibt sich für 30 zufällige Paare $(U_H,V)$ jedes Mal $\{a:aU_H\subseteq V\}=0$. Allgemeine Daten erfüllen die Multiplikatorbedingung also gar nicht; jede zulässige Instanz liegt in einer Sonderlage dieser Art.

### 1.2 Koszul-Tripel: (36.4), $\dim U_{\max}\le4$ und die Kerne $\ker\Theta_i$

**hergeleitet (Prosa)** — Indizes modulo 3, $n_i=A_{i+1}B_{i+2}-A_{i+2}B_{i+1}$. Setze $U_{\max}=\{x\in F^{12}:A_jx,B_jx\in V\ \forall j\}\supseteq U_H$. Für $x\in U_{\max}$ liegen die durch
$$(\tau_i(x))_i=0,\quad(\tau_i(x))_{i+1}=B_{i+2}x,\quad(\tau_i(x))_{i+2}=-B_{i+1}x;\qquad(\sigma_i(x))_i=0,\quad(\sigma_i(x))_{i+1}=-A_{i+2}x,\quad(\sigma_i(x))_{i+2}=A_{i+1}x$$
gegebenen Tripel $\tau_i(x),\sigma_i(x)$ in $V^3$, und wegen der Kommutativität der stellenweisen Produkte gilt $\mathcal L(\tau_i(x))=(n_ix,0)$, $\mathcal L(\sigma_i(x))=(0,n_ix)$. Also ist $\mathcal L^{-1}(n_ix,0)=\tau_i(x)$ und $\mathcal L^{-1}(0,n_ix)=\sigma_i(x)$.

**hergeleitet (Prosa)** — Mit $\Theta_j(w)=(P_jw,Q_jw)$ aus (36.3), also $D_{\rm inv}=\sum_j\operatorname{im}\Theta_j$, folgt für $u\in U_H$:
$$\Theta_{i+2}(n_iu)=(-B_{i+1}u,A_{i+1}u),\qquad \Theta_{i+1}(n_iu)=-(-B_{i+2}u,A_{i+2}u),\qquad \Theta_i(n_iu)=0 .$$
Jedes H-Paar aus (A9.9) liegt daher in $D_{\rm inv}$, und (36.4) $\mathcal D(U_H)=D_{\rm inv}$ gilt für alle Daten mit bijektivem $\mathcal L$ und $A_iU_H,B_iU_H\subseteq V$. Das Skript prüft diese drei Gleichungen in jeder Instanz einzeln (Zeile „Koszul ok“).

**hergeleitet (Prosa)** — Ist $\sum_in_ix_i=0$ mit $x_i\in U_{\max}$, so bildet $\mathcal L$ die Tripel $\sum_i\tau_i(x_i)$ und $\sum_i\sigma_i(x_i)$ auf null ab, beide sind also null. Stellenweise sagt das $B^\omega\times X^\omega=0$ und $A^\omega\times X^\omega=0$ für $X^\omega=(x_0,x_1,x_2)_\omega$. Da $A^\omega,B^\omega$ unabhängig sind, folgt $X^\omega=0$. Die Abbildung $U_{\max}^3\to F^{12}$, $(x_i)\mapsto\sum_in_ix_i$, ist daher injektiv. Folgerungen: $\dim U_{\max}\le4$, und die Unabhängigkeit der neun $n_iu_l$ folgt bereits aus der Bijektivität von $\mathcal L$ zusammen mit $U_H\subseteq U_{\max}$.

**hergeleitet (Prosa)** — Setze $U^{(i)}=\{x:A_jx,B_jx\in V\ \forall j\ne i\}\supseteq U_{\max}$. Hat $n_i$ keine Nullkoordinate, so ist $\ker\Theta_i=n_iU^{(i)}$. Für $x\in U^{(i)}$ liegt $\tau_i(x)$ schon in $V^3$, weil seine $i$-te Komponente null ist, und ebenso $\sigma_i(x)$; daraus folgt die Inklusion „⊇“. Umgekehrt: Ist $w\in\ker\Theta_i$, so haben $g=\mathcal L^{-1}(w,0)$ und $h=\mathcal L^{-1}(0,w)$ verschwindende $i$-te Komponente. Die Gleichung $B_{i+1}g_{i+1}+B_{i+2}g_{i+2}=0$ erzwingt stellenweise $(g_{i+1},g_{i+2})=y(B_{i+2},-B_{i+1})$. Ebenso ist $(h_{i+1},h_{i+2})=z(-A_{i+2},A_{i+1})$, und es gilt $w=n_iy=n_iz$. Daraus folgt $y=z=w/n_i\in U^{(i)}$. Also ist $\operatorname{rk}\Theta_i=12-\dim U^{(i)}\le12-\dim U_{\max}$.

### 1.3 Familien und Prüfung

**hergeleitet (Prosa)** — Erzwingung, für alle Familien gleich (Funktion `build`): zuerst die zwölf Punkte $(\kappa^\omega,u^\omega)$, daraus $U_H$ (Spalten $u_l$) und $W=K'U_H$. Ist $\dim W>8$, wird verworfen. Sonst ist $V=W$ plus zufällige Ergänzung bis Dimension acht, und $A_i,B_i$ ergeben sich aus $\Gamma\kappa$ mit zufälligem $\Gamma$ vom Rang $k$. Danach prüft `check` jede Voraussetzung ausdrücklich in dieser Reihenfolge: $n^\omega\ne0$ an allen zwölf Stellen, $\dim V=8$, $\dim U_H=3$, Lösbarkeit von $A_iu_l,B_iu_l$ in einer Basis von $V$ (18 Proben), Rang neun der $n_iu_l$, Invertierbarkeit der $24\times24$-Matrix von $\mathcal L$. Gemeldet wird die erste verletzte Bedingung.

**offen** — Die Familien (Erzeugung der Punkte):

| Familie | $k$ | Punktwahl |
|---|---|---|
| G2 | 2 | $\kappa^\omega,u^\omega$ beliebig |
| G3a | 3 | eine zufällige Bilinearrelation $\kappa^TMu=0$; $u^\omega=(M^T\kappa^\omega)\times r$ |
| G3b | 3 | zwei Relationen; $u^\omega=(M_1^T\kappa^\omega)\times(M_2^T\kappa^\omega)$ |
| G4 | 4 | vier Relationen $\kappa^TM_ju=0$; $u$ auf einer Zufallsgeraden als GF(p)-Nullstelle der Quartik $\det[M_1u,\dots,M_4u]$ (Cantor–Zassenhaus), $\kappa$ aus dem Linkskern |
| R$dek$ | $k$ | $t_\omega$ zufällig, $\kappa^\omega=\mu_\omega\cdot$(Werte eines zufälligen $k$-dimensionalen Teilraums von $F[t]_{\le d}$), $u^\omega=\lambda_\omega\cdot$(Werte eines zufälligen dreidimensionalen Teilraums von $F[t]_{\le e}$), $d+e\le7$, Gewichte $\mu_\omega,\lambda_\omega$ zufällig |
| S6a, S6b | 6 | Stellen in Gruppen gemeinsamer Richtung $\kappa_g$ (bis auf Gewicht), $u^\omega$ in einem festen $r_g$-dimensionalen Teilraum, $\sum r_g\le8$ |

**offen** — Was scheitert: R344 und R253 (90 von 90 Versuchen) verletzen die Bijektivität. In Vorversuchen hatten diese Kurvenmodelle $\dim U_{\max}=5$ bzw. $6$, was nach §1.2 mit Bijektivität unverträglich ist. S6a und S6b (90 von 90) verletzen schon die Unabhängigkeit der neun $n_iu_l$. Gruppen gleicher Richtung, die die Segre-Bedingung billig erfüllen, sind in diesen Stichproben also unzulässig. In Vorversuchen mit $k=2,\dots,6$ und neun Gruppenmustern war es ebenso; diese Vorversuche sind nicht Teil des Skripts. Die übrigen elf Familien liefern in jedem Versuch zulässige Daten. Eine Klassifikation aller zulässigen Daten ist das nicht. Weitere Sonderlagen, etwa nicht rationale Kurven, andere Konfigurationen für $k=5,6$ oder Stellen mit $u^\omega=0$, sind höchstens am Rand erfasst.

## §2. Teil 2: Messung

**offen** — Lauf:

```
Befehl:   python3 -I -B claudecode-m11-a910-erkundung.py
Ordner:   erkundung/steigung-150-31/quadratisch/
Exitcode: 0
sha256:   bdad4c8924e7a0ac88cf3c6fbc30b69292e1d7ecae2460c6bea134ad569fe8d0  claudecode-m11-a910-erkundung.py
Laufzeit: etwa 12 s (Python 3.13); gesamte Rechenzeit der Erkundung samt Vorversuchen unter 5 min
```

**offen** — Rohausgabe, gekürzt: je Familie auf eine Zeile zusammengezogen, „...“ steht für die ausgelassenen Spalten `dim U^(i)` und `rk Theta_i`, und die Kontrollzeilen sind in jeder zulässigen Familie gleich und nur einmal wiedergegeben:

```
p = 2147483647
zufaellige (U_H, V): dim{a : a U_H in V} -> {0: 30}
G2   k=2 allgemein          zulaessig 60: dim W=6 dim U_max=4 dim U^(i)=(4, 4, 4) rk Theta_i=(8, 8, 8) dim D_inv=12 dim D=12 : 60
G3a  k=3, eine Relation     zulaessig 60: dim W=8 dim U_max=3 dim U^(i)=(3, 3, 3) rk Theta_i=(9, 9, 9) dim D_inv=15 dim D=15 : 60
G3b  k=3, zwei Relationen   zulaessig 60: dim W=7 dim U_max=3 dim U^(i)=(3, 3, 3) rk Theta_i=(9, 9, 9) dim D_inv=15 dim D=15 : 60
G4   k=4, vier Relationen   zulaessig 60: dim W=8 dim U_max=3 dim U^(i)=(3, 3, 3) rk Theta_i=(9, 9, 9) dim D_inv=16 dim D=16 : 60
R526 Kurve d=5 e=2 k=6      zulaessig 60: dim W=8 dim U_max=3 ... dim D_inv=16 dim D=16 : 60
R525 Kurve d=5 e=2 k=5      zulaessig 60: dim W=8 dim U_max=3 ... dim D_inv=16 dim D=16 : 60
R435 Kurve d=4 e=3 k=5      zulaessig 60: dim W=8 dim U_max=4 ... rk Theta_i=(8, 8, 8) dim D_inv=12 dim D=12 : 60
R425 Kurve d=4 e=2 k=5      zulaessig 60: dim W=7 dim U_max=3 ... dim D_inv=16 dim D=16 : 60
R434 Kurve d=4 e=3 k=4      zulaessig 60: dim W=8 dim U_max=4 ... rk Theta_i=(8, 8, 8) dim D_inv=12 dim D=12 : 60
R324 Kurve d=3 e=2 k=4      zulaessig 60: dim W=6 dim U_max=3 ... dim D_inv=16 dim D=16 : 60
R344 Kurve d=3 e=4 k=4      Versuche: {'L nicht bijektiv': 90}
R253 Kurve d=2 e=5 k=3      Versuche: {'L nicht bijektiv': 90}
R162 Kurve d=1 e=6 k=2      zulaessig 60: dim W=6 dim U_max=4 ... rk Theta_i=(8, 8, 8) dim D_inv=12 dim D=12 : 60
S6a  k=6, Gruppen 4+4+4, Raenge 3+3+2                  Versuche: {'n_i u_l abhaengig': 90}
S6b  k=6, Gruppen 4+4, Raenge 2+2, vier Einzelstellen  Versuche: {'n_i u_l abhaengig': 90}
  Kontrollen (jede zulaessige Familie): {'rk Theta_i = 12 - dim U^(i)': 60, '(36.4)': 60, 'Koszul ok': 60, 'n*U_max voll': 60}
Verteilung dim D(U_H) ueber alle zulaessigen Instanzen: {12: 240, 15: 120, 16: 300}
Instanzen mit dim D(U_H) <= 11: 0
```

**offen** — (a) In allen 660 Instanzen gilt (36.4), passend zu §1.2. Die Werte sind $\dim D_{\rm inv}=\dim\mathcal D(U_H)=12$ (240 Instanzen: G2, R435, R434, R162), 15 (120: G3a, G3b) und 16 (300: G4, R526, R525, R425, R324). Innerhalb jeder Familie war der Wert konstant. Beobachtet wurde außerdem stets $U^{(i)}=U_{\max}$ (gleiche Dimension) und damit $\operatorname{rk}\Theta_i=12-\dim U_{\max}$. Bei $\dim U_{\max}=4$ ergab sich immer genau 12, bei $\dim U_{\max}=3$ immer 15 oder 16.

**offen** — (b) Die untere Schranke ist $s\ge\dim\mathcal D(U_H)\ge12$ in jeder Instanz. Zusätzlich ist $s\le16$ trivial, denn $F^2\otimes V$ hat eine Basis aus 16 zerlegbaren Tensoren; bei $\dim\mathcal D=16$ ist daher $s=16$. Für $\dim\mathcal D\in\{12,15\}$ wurde der genaue Wert von $s$ nicht bestimmt, für (A9.10) ist er unerheblich. Der Fall $\dim\mathcal D\le11$ trat nicht auf. Das Skript würde ihn melden und mit Exitcode 1 enden; einen Segre- oder Kronecker-Test enthält es nicht, weil kein Anwendungsfall vorlag.

## §3. Teil 3: Einschätzung

**offen** — In allen 660 zulässigen Instanzen aus elf Familien ist $\dim\mathcal D(U_H)=\dim D_{\rm inv}\in\{12,15,16\}$, also $s\ge12$. Für die untersuchten Familien ist (A9.10) damit plausibel wahr; ein Kandidat für ein Gegenbeispiel trat nicht auf. Die Schranke ist dabei scharf: Bei $\dim U_{\max}=4$ (G2, R435, R434, R162) ist $\dim\mathcal D$ genau 12, ohne Reserve. Ein Gegenbeispiel müsste daher in einer Sonderlage liegen, in der sich die drei Bilder $\operatorname{im}\Theta_i$ noch stärker überlappen, und solche Lagen decken meine Stichproben nicht ab. Zulässige Daten sind ohnehin selbst Sonderlagen (§1.1), so dass „allgemeine zulässige Daten“ keine einzelne Komponente bezeichnet. Wegen (36.4) und $s\ge\dim\mathcal D$ genügt für (A9.10) die rein lineare Aussage **$\dim D_{\rm inv}\ge12$ für alle Daten mit bijektivem $\mathcal L$ und $\dim U_{\max}\ge3$**, gleichwertig $\dim\operatorname{Ann}(D_{\rm inv})\le4$ in $V^*\oplus V^*$; diese Aussage müsste als Nächstes hergeleitet werden. Die Messung legt eine feinere Form nahe: $U^{(i)}=U_{\max}$, und die Überlappung der drei Bilder $\operatorname{im}\Theta_i$ (je vom Rang $12-\dim U_{\max}$ nach §1.2) ist so klein, dass ihre Summe mindestens 12 erreicht. Für $(11,14)$ hieße eine solche Herleitung: $D_{\rm inv}\subseteq W_I$ mit $\dim W_I\le11$ aus (36.2) wäre verletzt, und die ungeteilte Verteilung entfiele unter den Eingängen von A9 und C34, sogar ohne die Rang-eins-Überdeckung. Bis dahin folgt aus dem Befund kein Ausschluss von $(11,14)$; A9, C34 und C36 sind zudem selbst ungeprüft.

## §4. Rahmen

**übernommen (Quelle)** — Bezeichnungen (36.1), (36.3), (36.4) aus C36 §§1, 3; (A9.8)–(A9.10) aus A9 §4; (36.2) aus C36 §1; H-Werte und Koszul-Bedingung aus C29 §2.3 und A9 §4; $t=8$ und bijektive Paarabbildung aus C29 §4 und C34 §1.1.

**offen** — Alle Rechnungen sind exakt über GF(p), p = 2³¹ − 1, nicht über ℚ. Ein Rang über GF(p) für Daten, die modulo p erzeugt sind, ist ein Befund über diesen Körper. Wegen der Größe von p und der Zufallswahl ist er ein Anhaltspunkt für das generische Verhalten der jeweiligen Familie, aber keine Aussage über ℚ. Feste Startwerte: 20261205 für den Vortest, 1000 + Familienindex für die Familien.
