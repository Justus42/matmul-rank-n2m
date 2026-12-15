Außerhalb der Stufen, ungeprüft, kein Status.

# Unabhängige Gegenlesung der drei Kernschritte bei ⟨4,2,10⟩, Länge 62

Lesestand ist der erste Commit auf `main` mit dem Auftrag, [17d8913ff1e932c8bddda9dc0bddfe0b9f0c7e70](https://github.com/Justus42/matmul-rank-n2m/commit/17d8913ff1e932c8bddda9dc0bddfe0b9f0c7e70) (Merge von PR #1268). Ich verwende die Notation aus [Kopplung](chatgpt-4210-rest6-kopplung.md) §§1–3 und die Bilanz aus [Moonshot](chatgpt-moonshot-4210.md) §§2–3.

Die Urteile gelten für die in §1 vorausgesetzte Situation. Insbesondere ergibt (DS) bei $h=l+4$ zunächst $\Delta+\eta_1+\eta_2=2$. Erst $\Delta=2$ erzwingt beide Sättigungen. Die ersten beiden Schritte betreffen den Geradenfall aus §§2.1–2.2 bzw. §3.3. Für $j=1$ und $c=2$ geht §3.2 einen eigenen Weg.

## 1. (DM) in §2.3

**Urteil — trägt.** Keine Lücke gefunden. Entscheidend ist, dass beim Übergang von $A$ zu $M$ zwei verschiedene Quotienten auftreten.

Setze $R=\mathcal K/P$. Die Multiplikation $M\otimes R\to A\mathcal K/AP$ ist als Einschränkung des zweiten Isomorphismus in (SAT) injektiv. Ein Urbild in $M\otimes\mathcal K$ eines Elements von $M\mathcal K\cap AP$ verschwindet daher in $M\otimes R$. Der Kern dieser Projektion ist $M\otimes P$. Zusammen mit der unmittelbaren Rückinklusion folgt $M\mathcal K\cap AP=MP$. Damit erhält man die exakte Folge

$$
0\longrightarrow AP/MP\longrightarrow A\mathcal K/M\mathcal K
\longrightarrow (A/M)\otimes R\longrightarrow 0.
$$

Für den linken Term gilt $P\subset MP$, und $\Theta(L\oplus L\oplus0)=MP/P$. Also induziert $v\mapsto q_3\widetilde v\bmod MP$ eine Surjektion von $L$ auf $AP/MP$. Ihr Kern ist die Projektion von $\ker\Theta$ auf die dritte Komponente, denn die ersten beiden Komponenten dürfen beliebig ergänzt werden. Nach der ersten Sättigung ist dies genau

$$
\operatorname{pr}_3(\operatorname{im}\mathcal H)
=\{-f_1v_2-f_2v_3:v_2,v_3\in U\}=I_1+I_2.
$$

Zur Zahl in (DM) kann man (R3) direkt nachrechnen. Auf $U_C$ liefern zwei unabhängige Funktionale die ersten beiden Komponenten von $C^3$ über $v_1$ und die dritte über $v_2$ nach Korrektur der ersten. Damit hat $\mathcal H'$ Rang $h-3$. Für $p=\rho-1$ bestimmt $v_3$ jedes Kerntupel von $\mathcal H'$ eindeutig, da $f'_1$ injektiv ist. Bereits $f'_2v_3\in I'_1$ kostet $d_0$ Dimensionen. Also $2p+d_0\le h-3$. Umgekehrt müssen die beiden generischen Bilder modulo $I'_1$ zusammen $l-\rho$ Dimensionen aufspannen. Die Grenzen

$$
\lceil(l-\rho)/2\rceil\le d_0\le l-2\rho+3
$$

fallen in der Reihenfolge von §2.6 bei $1,2,2,3,3,3$ zusammen. Da $C\subset I_1\cap I_2$, ist $\dim(I_1+I_2)=\rho+d_0$. Die exakte Folge liefert somit auch bei $\lambda=0$

$$
d_M=(8+l)+(l-\rho-d_0)+(12-l)=17+\rho.
$$

## 2. (PW*), (E0), (E1) in §2.4

**Urteil — trägt.** Keine Lücke gefunden. Die Gleichheit der einzelnen Kerne lässt sich schon mit einer generischen Basis zeigen.

Für einen Lift $g$ eines Erzeugers von $C$ liefert $C^3\subset\ker\Theta$ einzeln $q_i g\in P$. Also $B+Fg\subset B_*=(P:A)\subset P$ und $c_*\ge1$. Aus $MB_*\subset\mathcal K$ folgt zugleich $M\mathcal N\subset B_*^\perp$. Die Paarung von $\mathcal K$ mit $B_*^\perp$ hat links Radikal $B_*$ und rechts Radikal $\mathcal N$. Auf den Quotienten ist sie perfekt. Der Wechsel $(v_1,v_2)\mapsto(v_2,-v_1)$ ist auch in Charakteristik zwei invertierbar. Die Kreuzpaarung ist daher perfekt und verschwindet auf den beiden Bildern, da beide Terme dieselbe Summe von Koordinatenprodukten ergeben.

Wegen $1\in M$ haben die gestapelten Abbildungen genau die angegebenen Konduktoren als Kerne. Der Rangvergleich lautet

$$
(10+c_*-z_M)+(40-d_M)\le 2(12-c_*).
$$

Für $x=x_1$ ist $Z_x\cap B$ das Urbild von $B_*/B$ unter $B\to L$ vom Rang $\rho$. Ferner injiziert $Z_x/(Z_x\cap B)$ in $B_*/B$. Mit (DM) folgt

$$
9-\rho+3c_*\le z_M\le\dim Z_x\le10-\rho+2c_*.
$$

Somit $c_*=1$, $E_0=B_*=B+Fg$ und alle Grenzen sind $n=12-\rho$. Wähle die Basis so generisch, dass dies für jedes der drei Paare gilt. Dazu genügt der Schnitt endlich vieler dichter offener Mengen im Basisraum über dem unendlichen Arbeitskörper. Für jedes Paar haben $Z_{x_i}$, $Z_{x_j}$ und ihr Schnitt Dimension $n$. Alle drei Räume $Z_{x_i}$ stimmen also überein. Ihr Schnitt ist wegen $A=\langle1,q_1,q_2,q_3\rangle$ genau $E_1=(E_0:A)$.

Nun hat $E_1\cap B$ Dimension $11-\rho$, da $E_0/B=C\subset I_1$. Also $E_0=B+E_1$. Für die Identifikation des Kerns gilt ausdrücklich

$$
b(y)\in E_1\iff f_i([y])\in C\ \text{für alle }i
\iff [y]\in U_C.
$$

Die letzte Äquivalenz benutzt die Schnittbeschreibung von $U_C$ in §2.2 bzw. (SL). Damit induziert $[y]\bmod U_C\mapsto b(y)+E_1$ den Isomorphismus $U'\to E_0/E_1$. Multiplikation mit $q_j$ liefert $q_jb(y)+E_0$ in $P/E_0=L/C$, also genau $f'_j$. Hierfür wird (SN) auf $B_*$ nicht benötigt.

## 3. (K7) in §2.8

**Urteil — trägt.** Keine Lücke gefunden. Als externen Eingang verwende ich den in §2.8 angegebenen linearen Kneser-Satz von Mirandola–Zémor (Thm. 3.3). Beide Anwendungen betreffen Quadrate von Codes mit vollem Träger, da sie die Eins enthalten.

Für $S=\operatorname{supp}b$ hat $A\to A_S$ Kern null nach (SN). Die Abbildung $t\mapsto bt$ mit Nullfortsetzung identifiziert $T=A_S^2$ mit $A^2b$. Wäre $\dim T\le6$, so hätte $H=\operatorname{St}(T)$ nach Kneser Dimension mindestens $2\cdot4-6=2$.

Die Blockzerlegung funktioniert sogar ohne generisches Trennelement. Fasse Koordinaten mit identischer Auswertung auf $H$ zu Klassen zusammen. Für jede feste Klasse $I$ und jede andere Klasse $J$ wähle $h\in H$ mit $h_I\ne h_J$, wobei die Indizes die Klassenwerte bezeichnen. Dann liegt $(h-h_J1)/(h_I-h_J)$ in $H$, ist eins auf $I$ und null auf $J$. Das Produkt dieser Elemente über alle $J\ne I$ ist $1_I$. Folglich ist $H$ genau der Raum der blockkonstanten Vektoren und es gibt mindestens zwei Blöcke.

Da $1_IT\subseteq T$, stimmt $1_IT$ mit der Nullfortsetzung der Restriktion $T|_I=A_I^2$ überein. Das rechtfertigt die direkte Summe auch dann, wenn $A_S$ selbst keine entsprechende Zerlegung besitzt. Jeder Stabilisator von $A_I^2$ stabilisiert nach Nullfortsetzung diese Summe und ist daher auf $I$ konstant. Kneser auf $I$ gibt

$$
2\dim A_I-1\le\dim A_I^2\le6,\qquad \dim A_I\le3.
$$

Für jede Blockvereinigung $R$ mit $\dim A_R<4$ gibt es ein $0\ne a\in A$, das auf $R$ verschwindet. Nach (SN) trifft der auf $R$ gestützte Teil von $A^2b$ daher $B$ nur in null. Er injiziert in $E_0/B$ und hat Dimension höchstens eins. Für $R=I$ folgt $\dim A_I^2=1$ wegen $1_I$, also auch $\dim A_I=1$. Für zwei verschiedene Blöcke gilt nun $\dim A_{I\cup J}\le2$, aber auf ihrer Vereinigung liegen zwei unabhängige Vektoren $b1_I,b1_J$ aus $A^2b$. Das widerspricht derselben Schranke. Somit $\dim A^2b\ge7$.

Die Anwendungen in §2.9 erfüllen $b\in B\setminus\{0\}$ und $A^2b\subseteq E_0$ durch die zweimalige Konduktorinklusion. Im Fall $n=7$ ist die Gleichheit $A^2b=E_1$ für **jedes** solche $b\in E_3\cap B$ entscheidend. Daher darf man zuerst eine auf $E_1$ nicht verschwindende Koordinate festlegen und erst dann $b$ im Kern dieser Auswertung wählen.

Für endliche Ausgangskörper erfolgen die generischen Wahlen wie in §1 nach Körpererweiterung. Eine vorhandene Zerlegung geht dabei mit, und die simultane Trägerbedingung aus §1 sichert (SN) auch dort. Keiner der drei Schritte verlangt eine Division durch zwei oder eine generische Basis über dem endlichen Ausgangskörper selbst.
