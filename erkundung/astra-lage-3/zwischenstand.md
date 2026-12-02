Außerhalb der Stufen, ungeprüft, kein Status.

# Kurze Kronecker-Blöcke in Charakteristik zwei

[Prosabeweis] Sei $t=\dim H_\lambda$ im generischen Scherrahmen. Zum quadratischen gerichteten Relationspolynom mit konstanten Matrizen $C_0,C_1,C_2$ gehört das lineare Büschel $(C_0+yC_2)|_{\ker C_1}$, $y=z^2$. Seine Nullität ist $t-\varepsilon_\lambda$. Ein rechter Minimalindex $j$ verbraucht $j$ Rangdimensionen. Für die Blockzahlen $N_j$, $b=2N_1+N_2$, $\omega=\sum_{j>0}N_j$ und $\rho=\operatorname{rk}C_1$ folgt
\[
3\omega\le 2m-\rho-t+\varepsilon_\lambda+b .
\]
Es gilt $\rho\ge t$. Denn $C_1$ enthält den Block $B_0q-A_0p$, dessen Kern unter $q_z$ den Raum $H_\lambda$ trivial schneidet. Dort würde $\pi(h)=b_0h$ den Vektor $c_\lambda h$ zugleich nach $K'$ und $Z$ legen. Die Koszul-Syzygie und die Injektivität von $\Theta$ geben $h=0$. [Büschel und Notation](../steigung-150-31/quadratisch/gemini-5-kronecker.md)

[Herleitung mit Lücke] Mit L6, $2s\le3(\varepsilon_\lambda+\omega)$, $t\ge n$, L3b und DIM2/3 ergibt sich $2m+10g+40e+10h_*\le22x+5b$. Der fehlende Satz $b\le x$ gäbe $r\ge130m/27$. Ist $D_j$ die Dimension der polynomiellen Lösungen von Grad höchstens $j$, so ist $b=D_2-3D_0$. Es genügen zwei konstante Koeffizientenmatrizen.

[Rechnung] Vier vollständige Auswertungsverfahren über $\mathbb F_2$ liefern im Rohbüschel der ersten beiden Zeilen jeweils einen positiven Minimalindex von 1 bis 4. Der Lauf vergleicht alle Brent-Koeffizienten und berechnet die Nullitäten bis Grad vier. Die Eingabespalten sind die geraden und ungeraden Koeffizienten von $(A_i+zB_i)\sum_{k=0}^{2j}z^k h_k$ mit $h_k$ den Lagenindikatoren. Der generische Kern ist eindimensional. Dafür gibt die polynomielle Lösung mit Koeffizienten $(1,y,\ldots,y^j)$ auf den Eingabezeilen 0 bzw. 1 die Untergrenze, die Nullität bei $y=0$ die Obergrenze. Hier sind $\varepsilon=0,\ \omega=1$ in dieser Richtung. Die Gradschranke wird für die ersten drei Indizes scharf. Wegen ihrer Länge liefern diese Beispiele keine Evidenz für $b\le x$. Aufruf aus der Repositorywurzel mit `python3 -I -B erkundung/astra-lage-3/blockgrade.py`. [Skript](blockgrade.py) · [Ausgabe](blockgrade.txt)

K35 behandelt das Polynomwachstum der Kette bereits. Der Restfall bei $m=9$ ist für $\operatorname{char}K\ne2$ durch den vorliegenden Prosabeweis erledigt. K52 erklärt dort das Verschwinden der Fehler bei $d=0$ auch für $g>0$. Die Rechnung zu positiven Minimalindizes betrifft Charakteristik zwei. [K35](../steigung-150-31/quadratisch/chatgpt-4-kette.md) · [Restfall](../steigung-150-31/quadratisch/pruefung-m9-restfall.md) · [K52](../steigung-150-31/quadratisch/pruefung-k52.md)
