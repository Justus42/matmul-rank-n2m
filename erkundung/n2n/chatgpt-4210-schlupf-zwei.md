Außerhalb der Stufen, ungeprüft, kein Status.

# 4210, Länge 62: Schlupf zwei — zehn Profile fallen durch die konstante Scheibenhülle

## 0. Ergebnis zuerst

**hergeleitet — TEILAUSSCHLUSS, relativ zu den benannten Beweiseingängen.** Über jedem Körper sind von den 24 Fünftupeln $(\rho,l,h,\delta,s)$ mit Yang-Schlupf $\upsilon=2$ weitere **10 vollständig ausgeschlossen**. Es verbleiben genau die folgenden 14 Fünftupel im bisherigen Zahlenfilter. Für jedes davon muss $\Delta=2$, $\eta_1=\eta_2=0$ gelten. Schreibe zusätzlich

$$\gamma=\dim(AD^\vee)-\dim D^\vee.$$

**hergeleitet.** Die Restliste, in der Reihenfolge des Auftrags. Die rechte Spalte gibt die noch nicht ausgeschlossenen Werte von $\gamma$ an; sie ist keine Realisierbarkeitsaussage.

| $(\rho,l,h,\delta,s)$ | möglicher $\gamma$ |
|---|---:|
| (4,6,10,1,4) | 0 |
| (4,7,11,1,4) | 0 |
| (4,8,12,1,4) | 0 |
| (4,8,12,2,2) | 0 |
| (4,8,12,2,3) | 0 |
| (5,9,13,1,3) | 0, 1 |
| (5,10,14,1,3) | 0 |
| (5,10,14,1,4) | 0 |
| (5,11,15,1,3) | 0 |
| (5,11,15,2,1) | 0 |
| (5,11,15,2,2) | 0 |
| (5,12,16,2,2) | 0 |
| (5,12,16,2,3) | 0 |
| (6,12,16,1,2) | 0, 1 |

**hergeleitet.** Die vollständig ausgeschlossenen zehn sind sämtliche sieben mit $\rho=3$ sowie die drei mit $\rho=4,l\ge9$: $(4,9,13,2,3)$, $(4,9,13,2,4)$ und $(4,10,14,2,4)$. Außerdem fällt für **jedes** der 24 Fünftupel der Fall $\gamma=2$ (also $AD^\vee=H^\vee$). Der Fall $\gamma=1$ ist bis auf zwei Fünftupel ausgeschlossen. In den verbleibenden Fällen mit $\gamma=0$ muss der konstante Anteil des Produktdualraums genau Kodimension zwei haben. Die neuen Schlüsse brauchen weder eine Veronese-Annahme noch eine Rechnersuche nach Verfahren.

**hergeleitet.** Der neue Hebel ist eine konstante zweidimensionale linke Scheibe $Z$, deren Produktdualraum nicht unbedingt konstant ist, aber eine kleine **konstante Hülle** besitzt. Für $q=\dim(R_z|_{Z\otimes Y})-10$ und den Hüllenzuwachs $\epsilon$ gilt

$$\boxed{q+\epsilon\ge5,\qquad 0\le l-q\le4\rho-20+4\epsilon,\qquad 0\le\epsilon\le\Delta-\gamma.}\tag{PZ+}$$

**hergeleitet.** Die erste beiden Ungleichungen gelten für jede konstante Zweierscheibe mit der angegebenen Hüllengröße. Die dritte gilt für eine geeignet gewählte Scheibe, wenn $\Delta\le2$. Der Beweis der dritten verwendet als neuen externen Eingang den linearen Kneser-Satz für komponentenweise Raumprodukte, Mirandola–Zémor, Theorem 3.3. Insbesondere kostet der Übergang von einer konstanten Scheibe ($\epsilon=0$) zu einer mit einer oder zwei zusätzlichen Hüllendimensionen genau im hergeleiteten Budget höchstens vier bzw. acht Dimensionen auf der rechten Seite von (PZ). Dies ist eine obere Schranke für den Verlust, keine Behauptung, er werde stets ausgeschöpft. Bei stabilem $D^\vee$ benutzen wir zusätzlich die strikte Wurzelschranke auf der konstanten Hülle des vollen Produktdualraums. Das schließt auch $(3,3,7,1,5)$ aus, das (PZ+) allein nicht erledigt.

**offen.** Die 14 Restprofile sind nur numerisch und strukturell nicht ausgeschlossen; kein Modell und keine echte Zerlegung konstruiert. Zusammen mit den bisherigen Ausschlussberichten würden 224 der 238 alten Fünftupel fallen, **vorbehaltlich** der noch ausstehenden Gegenlesung insbesondere von `chatgpt-4210-rho7.md` und der hier neuen Argumentation. Es wird nicht $R_K(\langle4,2,10\rangle)\ge63$ behauptet. Keine neue formale Prüfung. Zwei Ansätze, danach Abbruch.

## 1. Lesestand, Notation und Eingänge

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand [`fe875779b22bd2db30d13f52ae3f3e15aec4f5ce`](https://github.com/Justus42/matmul-rank-n2m/commit/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce), Merge #1241. Die Commit-Dateiliste führt `erkundung/n2n/auftrag-chatgpt-4210-schlupf-zwei.md` mit Neuanlage-Patch `@@ -0,0 +1,27 @@`; dies ist die Aufnahme auf main. Nur lesender Zugriff.

**übernommen (Quelle: Repo am fixierten Lesestand).** Gelesene Eingänge: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/n2n/auftrag-chatgpt-4210-schlupf-zwei.md), [Schlupf eins](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/n2n/chatgpt-4210-schlupf-eins.md) insbesondere §§1, 2.1, 3.1–3.6, [rho7](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/n2n/chatgpt-4210-rho7.md) insbesondere §§1–3, [Opus-Gegenlesung Schlupf eins](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/n2n/opus-gegenlesung-4210-schlupf-eins.md), Urteil und §§1–9, und [Moonshot 4210 §5](https://github.com/Justus42/matmul-rank-n2m/blob/fe875779b22bd2db30d13f52ae3f3e15aec4f5ce/erkundung/n2n/chatgpt-moonshot-4210.md). Die neue Gegenlesung urteilt „trägt“ für die Schlupf-eins-Reduktion auf zwei Restprofile. Die Beweise von rho7 waren nicht ihr Gegenstand. Ihre Gültigkeit ist für den hier neuen Ausschluss von zehn Schlupf-zwei-Profilen nicht erforderlich: Aus rho7 wird das Lemma (RP) benutzt und unten erneut bewiesen. Die alten Profilbedingungen werden wie im Auftrag übernommen. Die Zählung wird exakt nachgefahren (§4).

**übernommen (Quelle: Normalform in Schlupf eins §1, rho7 §1).** Nach Erweiterung der Konstanten zum algebraischen Abschluss $k$ arbeite über $F=k(z)$; Rang und Identitäten ändern sich dadurch nicht. Alle Räume werden in den ursprünglichen konstanten Basen von $X=F^4,Y=F^{10}$ betrachtet. Für 62 nichtnull Produkte schreibe $a_t(z)=A_t+z C_t\in X^*$, $b_t(z)=B_t+z J_t\in Y^*$, mit konstantem Ausgabekanal $W:F^{62}\to X\otimes Y$. Ein Nullterm wäre mit der bekannten unteren Schranke 62 unvereinbar. Die vier Brent-Gleichungen für die linear fortgesetzten Hadamard-Produkte lauten

$$W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.\tag{B4}$$

**übernommen (Quelle: dieselben Eingänge).** Die Punkte bezeichnen Ableitungen der Abbildungsmatrizen, nicht der übergebenen Argumente; insbesondere $W(CB)=I$. Die starke Normalisierung (SN) gilt nach Skalarerweiterung: $M_z(x\otimes y)=a(x)b(y)$ ist für nichtnull $x,y$ nichtnull, also ist $M_z(v,-)$ für jeden $v\ne0$ injektiv. Setze $R_z=(\ker M_z)^\perp=\operatorname{span}_F\{a_t(z)\otimes b_t(z)\}$, $P_z=\operatorname{im}M_z$, $\dim R_z=10+l$, $\dim\ker M_z=30-l$. Der konstante gemeinsame Anteil $R^c$ ist die $F$-Erweiterung der konstanten Formen in $R_z$ (nicht der $k(z^p)$-definierte Anteil in Charakteristik $p$).

**übernommen (Quelle: Schlupf eins §1, rho7 §1).** Für jeden Nichtnullvektor $v$ darf man auch ohne Einheitsnenner den intrinsischen Stern $F_x^v:y\mapsto M_z(x\otimes y)\bmod M_z(v\otimes Y)$ verwenden. Sein Rang ist höchstens der generische maximale Rang $\rho$, weil der Rang der beiden nebeneinandergestellten Produktmatrizen minus 10 diese Zahl angibt und die generische Wahl das Maximum liefert. Der gemeinsame Kern $D(v)$ hat Dimension mindestens $s$; bei einer generischen Richtung sind $D,s,\delta,h$ wie im Auftrag. Für die 24 Fünftupel gilt $3\le\rho\le6$, $\delta\ge1$, $l\le12$ und $h=l+4$. Die generische Sternschranke ist $3\rho+2\delta\le l+8$. Der Buchstabe $q$ bezeichnet nachstehend die Sternzahl auf einer Zweierscheibe, nicht den alten Zahlenfilterwert $l-\rho$.

**übernommen (Quelle: DS/SB in Moonshot §3 und Gegenlesung, Schlupf eins §2).** Wähle zunächst eine generische konstante Einheitsrichtung $x_0$, $u=a(x_0)$, $q_x=a(x)/u$, $A=q_X$ mit $1\in A$, $\mathcal B=b(Y)$, $P=A\mathcal B$, $\widehat W=W\operatorname{diag}(u)$, $\mathcal K=\ker\widehat W$. Dann

$$D^\vee=(A\mathcal K)^\perp,\quad H^\vee=\operatorname{row}(M_z\widehat W),\quad D^\vee\subset AD^\vee\subset H^\vee,$$
$$\dim H^\vee=10+l,\quad \Delta=\dim H^\vee-\dim D^\vee,\quad \Delta+\eta_1+\eta_2=2.\tag{SB}$$

**übernommen (Quelle: Punktklassenlemma, Schlupf eins §3.1).** Die Identifikation $R_z\to H^\vee$, $\phi\mapsto h^\vee=\phi\widehat W$, ist ein Isomorphismus, da $\widehat W$ surjektiv ist. Für das zugehörige Funktional gilt

$$\phi(x\otimes y)=\langle h^\vee,c_xb(y)\rangle=-\langle h^\vee,q_x\dot b(y)\rangle,\qquad c_x=\dot a(x)/u,\quad h^\vee\perp P.\tag{F}$$

**hergeleitet (unabhängige Schnitte als Konstanztest).** Sind $z,w$ unabhängig transzendent, und annulliert ein rational in $w$ definierter Funktionalraum alle Syzygien in der Scheibe bei $z$, so liegt er nach Vertauschung der Variablen in dem konstanten Anteil dieser Scheibe. Begründung: Man nimmt eine rationale Basis der Syzygien, multipliziert ihre Vektoren mit gemeinsamen Nennern, und vergleicht die Koeffizienten der Polynome in der unabhängigen Variablen. Der Annulator aller Koeffizientenvektoren ist ein konstanter Raum. Dieser Test benutzt keine Ableitung zur Erkennung von Konstantheit.

## 2. Ansatz 1 — Ausschluss der Fälle $\Delta=0,1$ mit den vorhandenen Werkzeugen

**übernommen (Quelle: Schlupf eins §2.1, Gegenlesung §1).** Ist $R_z$ konstant, liefern (FR-V) und (STR) für $V=X$ die beiden notwendigen Bedingungen $s\le2$ und $30-l<3(\rho-\delta)$, solange die Syzygie nichtnull ist. Die Argumentation benötigt nicht $\upsilon=0$ oder $\upsilon=1$, sondern die Konstanz und (B4).

**hergeleitet.** Bei den 24 Fünftupeln ist $30-l\ge18$, aber $3(\rho-\delta)\le15$. Also ist ein konstanter Produktdualraum unmöglich. Bei $\Delta=0$ gilt $D^\vee=H^\vee$ und $AH^\vee=H^\vee$. Der stabile Raum $H^\vee$ zerfällt nach Punktklassen; nichtnull Einzelklassensummanden sind statisch. Wie (KON) zeigt, wird $\ker M_z$ dann von den konstanten Ausgabefaktoren der bewegten linken Zeilen aufgespannt. Somit ist $R_z$ konstant. Alle drei Defektaufteilungen $(\Delta,\eta_1,\eta_2)=(0,2,0),(0,1,1),(0,0,2)$ fallen.

**übernommen (Quelle: Schlupf eins §3.1–3.2, Gegenlesung §§2–3).** Bei $\Delta=1$ und nichtkonstantem $R_z$ folgt eine konstante linke Zweierscheibe $Z$: Ist $D^\vee$ stabil, so liefert es einen konstanten Teil von Kodimension höchstens eins in $R_z$; eine originale Produktzeile ergänzt den Rest, und ihr konstanter linker Träger hat Dimension höchstens zwei. Ist auch $D^\vee$ nicht stabil, gilt $AD^\vee=H^\vee$; der Kommutationsschluss in §3.1 von Schlupf eins liefert eine Ausnahmefaser, deren Funktionale in einem konstanten linken Raum von Dimension höchstens zwei getragen sind. In beiden Fällen wählt man $Z$ im Annulator dieses Trägers. Ist $H^\vee$ stabil, gilt ohnehin (KON). Die Dualklassifikation in diesem Teil benutzt nur $\Delta\le1$, nicht die Gleichheit $\upsilon=1$; der alte Ausschluss der bewegten Ausnahmegerade aus Schlupf eins §3.3 wird hier nicht gebraucht.

**hergeleitet.** Schon die Existenz einer beliebigen konstanten Zweierscheibe genügt für den Ausschluss aller 24 Profile, selbst ohne die stärkere Gleichheit $R_z=R^c+G_z$: Setze $q=\dim(R_z|_{Z\otimes Y})-10$, $G_z=R_z\cap(Z^\perp\otimes Y^*)$. (FR-V) auf $Z$ erzwingt $q\ge5$, und $q\le\rho$ nach der intrinsischen Sternschranke. Die Variationsrechnung (PZ) liefert $l-q=\dim G_z\le4\rho-20$. Ihre Herleitung benötigt weder $\Delta=1$ noch $R_z=R^c+G_z$; siehe auch den unabhängigen Hüllenbeweis in §3.2 bei $\epsilon=0$. Daher bei $\rho\le4$ sofort Widerspruch; bei $\rho=5$ folgt $l\le q\le5$, doch alle gegebenen $\rho=5$-Profile haben $l\ge9$; bei $\rho=6$ folgt $l\le10$, doch das einzige $\rho=6$-Profil hat $l=12$. Dies schließt auch den Grenzfall $G_z=0$ ein, der allein noch kein $\rho\ge6$ ergeben würde.

**hergeleitet.** Damit fallen beide Defektaufteilungen $(1,1,0)$ und $(1,0,1)$. Die einzige verbleibende Defektaufteilung ist $(2,0,0)$. Wichtig: (PZ) verliert hier **keine** Dimension, solange die Scheibe konstant ist. Was bei $\Delta=2$ nicht mehr unmittelbar zur Verfügung steht, ist die Existenz einer konstanten Zweierscheibe. Ansatz 2 ersetzt sie durch eine Scheibe mit kleiner konstanter Hülle.

## 3. Ansatz 2 — Blockzerlegung und konstante Hüllen

### 3.1 Wurzelargument für eine konstante Hülle statt für den Produktdualraum selbst

**hergeleitet. Definition.** Sei $V\subset X$ ein beliebiger konstanter linker Raum der Dimension $n'\ge2$. Bezeichne mit $R_V(z)$ die Restriktion von $R_z$ auf $V\otimes Y$, mit $R_V^+$ die kleinste konstante Erweiterung davon, d.h. den über $F$ aufgespannten konstanten Raum aller Koeffizienten der eingeschränkten polynomialen Zeilen $(A_t+z C_t)|_V\otimes(B_t+zJ_t)$. Äquivalent ist $R_V^+$ der konstante Spann der Produktdualräume an allen Schnitten (es genügen hinreichend viele generische konstante Schnitte). Sei $\mathcal L_V^+=(R_V^+)^\perp$ in $V\otimes Y$ und $M_V^+$ die konstante Quotientenabbildung auf $(V\otimes Y)/\mathcal L_V^+$. Sie ist nicht als eine zusätzliche Brent-Zerlegung zu verstehen. Wegen $R_V(z)\subset R_V^+$ und (SN) ist $M_V^+(v,-)$ für jedes $v\ne0$ injektiv.

**hergeleitet. Lemma (FR-Hülle, ROOT-Hülle).** Setze $l_V^+=\dim R_V^+-10$. Sei $D_V^+(v)=\{y:M_V^+(V,y)\subset M_V^+(v,Y)\}$ und $\rho_V^+$ der maximale Rang des zugehörigen intrinsischen Sterns (generische konstante $v,x$ genügen). Dann ist für generisches konstantes $v\in V$ die konstante Rückkehr $V\otimes D_V^+(v)\to Y$ injektiv. Es gilt

$$n'\dim D_V^+(v)\le10,\qquad \dim\mathcal L_V^+=10(n'-1)-l_V^+\le(n'-1)\rho_V^+.\tag{RH}$$

**hergeleitet.** Für $n'\ge3$ und $\dim\mathcal L_V^+>0$ ist die zweite Ungleichung strikt. Der Beweis ist der alte (FR-V)/(ROOT-V)/(STR)-Beweis mit der folgenden expliziten Änderung: Man benutzt nur, dass die Produktzeilen in einem konstanten Raum liegen, nicht dass dieser Raum genau ihr Spann bei einem einzelnen Schnitt ist.

**hergeleitet. Beweis.** Weil die Zeilen in $R_V^+$ liegen, liegen auch ihre drei Koeffizienten einzeln darin. Die Formen $g_t=C_t|_V\otimes B_t\pmod {R_V^+}$ spannen $\mathcal L_V^{+*}$: Ein Tensor in $\mathcal L_V^+$, den alle $g_t$ annullieren, ist nach $W(CB)=I$ null. Aktiv heiße $g_t\ne0$. Ein aktiver Index hat projektiv bewegte linke Restriktion und projektiv bewegte rechte Zeile. Denn bei statischem linken oder rechten Pencil kann der gemeinsame nichtnull Skalar gekürzt werden, und die Koeffizienten der verbleibenden linearen Zeile liegen einzeln in $R_V^+$; dann ist $g_t=0$. Identisch auf $V$ verschwindende linke Zeilen sind ebenfalls inaktiv.

**hergeleitet.** Wähle $v$ generisch konstant mit $C_t(v)\ne0$ an allen aktiven Indizes. Setze $z_t=-A_t(v)/C_t(v)\in k$, $p_t=a_t(z_t)|_V\ne0$, $d_t=b_t(z_t)\ne0$. Koeffizientenvergleich in $R_V^+$ gibt $p_t\otimes d_t\in R_V^+$, $p_t(v)=0$ und $g_t=C_t|_V\otimes d_t\pmod{R_V^+}$. Die letzte Gleichheit benutzt $C_t|_V\otimes J_t\in R_V^+$. Setze $B_*=\operatorname{span}\{d_t:t\text{ aktiv}\}$, $b_*=\dim B_*$. Für generisches $x\in V$ mit $p_t(x)\ne0$ für alle aktiven $t$ liegen die $d_t$ in der Kontraktion von $R_{V,0}^+=\{r\in R_V^+:r(v,-)=0\}$ mit $x$, also im Bild des dualen Sterns. Folglich $B_*\subset D_V^+(v)^\perp$ und $b_*\le\rho_V^+$. Da die $g_t$ spannen, gilt $(V\otimes Y)^*=R_V^++V^*\otimes B_*$. Einschränkung auf $V\otimes D_V^+(v)$ liefert Surjektivität von $R_V^+$ auf dessen Dualraum. Äquivalent ist $\mathcal L_V^+\cap(V\otimes D_V^+(v))=0$. Da $M_V^+$ auf diesem Tensorraum durch die Rückkehr und die injektive Abbildung $M_V^+(v,-)$ faktorisiert, folgt die Injektivität der Rückkehr.

**hergeleitet.** Der Raum $R_*^+=R_V^+\cap(V^*\otimes B_*)$ hat Dimension mindestens $b_*$, weil die $p_t\otimes d_t$ unter einer generischen Kontraktion den ganzen $B_*$ erzeugen. Das ergibt $\dim\mathcal L_V^+=n'b_* -\dim R_*^+\le(n'-1)b_*$. Für Striktheit verfeinere die Wahl von $v$: Verschiedene feste zweidimensionale aktive Pencilebenen haben verschiedene Schnittgeraden mit $v^\perp$ (vermeide ihre endlich vielen gemeinsamen Geraden). Bei Gleichheit wäre $\dim R_*^+=b_*$, eine Basis bestünde aus $p_i\otimes d_i$ mit einer Basis $d_i$ von $B_*$. Der Koeffizientenvergleich bezüglich dieser Basis zeigt, dass sich $B_*$ als direkte Summe der Gruppen gleicher Wurzelgerade zerlegt, und jede aktive rechte Wurzelform in der zugehörigen Gruppe liegt. In einer Gruppe mit rechtem Raum $B_\ell$ liegen alle $g_t$ im Bild ihrer zweidimensionalen Pencilebene mal $B_\ell$ modulo $R_V^+$; die Wurzelgerade mal $B_\ell$ ist bereits in $R_V^+$. Also tragen die $g_t$ dieser Gruppe höchstens $\dim B_\ell$ Dimensionen bei. Summiert $\dim\mathcal L_V^+\le b_*$, was bei $n'\ge3$ und positiver Syzygiedimension der angenommenen Gleichheit widerspricht. Für $n'=2$ wird keine Striktheit beansprucht. □

### 3.2 Quantifizierung des Verlusts in (PZ)

**hergeleitet.** Sei jetzt $Z\subset X$ eine konstante Zweierscheibe, nicht notwendig mit konstantem Produktdualraum. Setze

$$q=\dim R_Z(z)-10,\quad \epsilon=\dim R_Z^+-\dim R_Z(z)\ge0,\quad q^+=q+\epsilon.$$

**hergeleitet.** Für jedes unabhängige Paar $v,w\in Z$ ist der intrinsische Scheibenstern zu $v,w$ (für $R_Z(z)$) vom Rang $q$, weil seine beiden Produktbilder den gesamten Scheibenproduktraum aufspannen und $M_z(v,-)$ Rang zehn hat. Somit $q\le\rho$. Der Scheibenkern $N_v$ hat Dimension $10-q$. Dasselbe Argument für $R_Z^+$ liefert $\dim N_v^+=10-q^+$ mit $N_v^+=D_Z^+(v)\subset N_v$; die Inklusion folgt aus der Quotientenabbildung vom Hüllenproduktraum auf den tatsächlichen Produktraum. Nach (RH) mit $n'=2$ ist $2(10-q^+)\le10$, also $q+\epsilon\ge5$.

**hergeleitet.** Die konstante Hüllenrückkehr transportiert $N_v^+$ wie in der alten Scheibe: Wähle generisches konstantes $v$ mit $a_t(v)$ nicht identisch null für alle Zeilen mit $a_t|_Z\ne0$. Für $y\in N_v^+$ gilt $M_Z^+(x,y)=M_Z^+(v,E_y^+x)$, also in allen ursprünglichen polynomialen Zeilen $a_t(x)b_t(y)=a_t(v)b_t(E_y^+x)$. Kommutativität und Kürzen von $a_t(v)$ (nur wenn nicht das Nullpolynom) ergeben $a_t(x)b_t(E_y^+w)=a_t(w)b_t(E_y^+x)$ für alle $x,w\in Z$. Auf Zeilen mit $a_t|_Z=0$ verschwinden beide Seiten ohnehin. Für konstante Argumente ist diese Identität polynomial, daher gilt sie auch im Hüllenquotienten. Somit $E_y^+w\in N_w^+$. Die freie Rückkehr (RH) und die Gleichheit der Kerndimensionen geben $N_w^+=E_\cdot^+(w)$ für unabhängiges konstantes $w$. Zwei unabhängige konstante Richtungen liefern deshalb einen direkten Summenraum $Y_0^+=N_v^++N_w^+$ der Dimension $2(10-q-\epsilon)$.

**hergeleitet.** Setze $G_z=R_z\cap(Z^\perp\otimes Y^*)$, $g=\dim G_z=l-q$. Für $x\in X$ schreibe $B_x=\{r(x,-):r\in G_z\}$. Für festes $v\in Z$ betrachte auf $R_{z,0}^v=\{r\in R_z:r(v,-)=0\}$ die Kontraktionen $T_x(r)=r(x,-)$. Sie sind die dualen vollen Sterne, also vom Rang höchstens $\rho$. Für $w\in Z$ unabhängig von $v$ ist $\operatorname{rk}T_w=q$, sein Bild $N_v^\perp$, und $G_z\subset\ker T_w$. (VAR) aus Schlupf eins §3.2 gibt $\operatorname{rk}(\ker T_w\xrightarrow{T_x}Y^*/N_v^\perp)\le\rho-q$. Zur Erinnerung: In Blockform $T_w=\operatorname{diag}(I_q,0)$ hat der Schur-Komplementblock von $T_w+tT_x$ nach Division durch $t$ und Auswertung bei null Rang höchstens $\rho-q$. Er ist gerade die angegebene Quotientenabbildung. Daher $\dim B_x|_{N_v}\le\rho-q$, erst recht $\dim B_x|_{N_v^+}\le\rho-q$.

**hergeleitet.** Anwendung an den beiden konstanten Richtungen, deren Hüllenkerne die direkte Summe $Y_0^+$ bilden, liefert

$$\dim B_x\le (10-\dim Y_0^+)+2(\rho-q)=2\rho-10+2\epsilon.$$

**hergeleitet.** Die Auswertung auf zwei Ergänzungsrichtungen von $Z$ bettet $G_z$ in die direkte Summe ihrer $B_x$ ein, denn $G_z$ annulliert $Z$. Damit

$$\boxed{q+\epsilon\ge5,\qquad l-q\le4\rho-20+4\epsilon.}\tag{PZ+-a}$$

**hergeleitet.** Diese Herleitung ist unabhängig von der Defektaufteilung. Sie setzt auch nicht voraus, dass $R_z$ modulo dem Annulator der Scheibe konstant ist, oder dass $G_z$ selbst konstant ist. Entscheidend ist die **freie Rückkehr auf der konstanten Hülle**, nicht eine freie Rückkehr auf dem eventuell bewegten tatsächlichen Scheibenkern. Im Fall $\epsilon=0$ ist dies exakt (PZ). Im Gegensatz zum alten (PZ) muss $g=0$ zugelassen werden; die Rechnung und der Ausschluss bei $\epsilon=0$ in Ansatz 1 sind auch dann gültig.

### 3.3 Blockzerlegung des diagonalen Produkts $AD^\vee$

**übernommen (Quelle: externer Satz, neu in dieser Runde).** Diego Mirandola und Gilles Zémor, *Critical pairs for the Product Singleton Bound*, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2), Theorem 3.3, S. 7–9 ([PDF](https://arxiv.org/pdf/1501.06419v2)). Für nichtnull lineare Räume $U,V\subset F^N$ mit komponentenweiser Multiplikation gilt der lineare Kneser-Satz

$$\dim(UV)\ge\dim U+\dim V-\dim\operatorname{Stab}(UV),\qquad \operatorname{Stab}(L)=\{a\in F^N:aL\subset L\}.$$

**übernommen (Quelle: ebenda, Theorem 3.3 und sein Beweis).** Der Satz gilt über beliebigen Körpern, auch dem hier unendlichen $F=k(z)$ in jeder Charakteristik. Es handelt sich um den Satz für die gespaltene Koordinatenalgebra, nicht um den Satz für eine Körpererweiterung. Der Wortlaut wurde an der Originalquelle überprüft; sein Beweis wird hier nicht erneut geführt. Dies ist der einzige neue externe mathematische Eingang. Keine Literatur- oder Verfahrenssuche über weitere Matrixmultiplikationsformate.

**hergeleitet.** Setze $T=AD^\vee$, $\gamma=\dim T-\dim D^\vee$, $d=\dim H^\vee-\dim T=\Delta-\gamma$. Es gilt $0\le\gamma\le\Delta$. Entferne nur für die folgende Blockrechnung die Koordinaten, auf denen $D^\vee$ identisch null ist: Wegen $1\in A$ haben $D^\vee$ und $T$ denselben Träger. Auf diesem Träger ist die Stabilizer-Algebra von $T$ eine unital gespaltene Unteralgebra der Koordinatenalgebra. Sie besteht aus den Funktionen, die auf den Teilen einer Partition konstant sind. Beweis: Äquivalenz der Koordinatenwerte für alle Algebraelemente definiert die Partition. Ein generisches Element der Algebra trennt die Klassen, da $F$ unendlich ist. Interpolation erzeugt ihre Indikatorvektoren. Diese Indikatoren projizieren $T$ auf seine Summanden $T_I$ auf den Blöcken $I$; also $T=\bigoplus_I T_I$.

**hergeleitet.** Sei $D_I$ die Projektion von $D^\vee$ auf Block $I$ und $A_I=A|_I$. Dann $T_I=A_I D_I$ (Projektion und komponentenweises Produkt kommutieren). Achtung: Wir behaupten nicht, dass die einzelnen Projektionen von $D^\vee$ in $D^\vee$ liegen. Sie spannen lediglich die Räume $D_I$, deren Dimensionssumme mindestens $\dim D^\vee$ ist. Der Stabilizer von $T_I$ innerhalb seiner Koordinatenalgebra hat Dimension eins: Ein weiterer trennender Algebraelement auf $I$, ergänzt durch null außerhalb $I$, würde die gewählte Partition des Stabilizers von $T$ verfeinern. Kneser liefert deshalb $\dim T_I-\dim D_I\ge\dim A_I-1$. Summation gibt

$$\boxed{\sum_I(\dim A_I-1)\le\dim T-\dim D^\vee=\gamma.}\tag{BLOCK}$$

**hergeleitet.** Schreibe $V_{I,z}=\operatorname{span}_F\{a_t(z):t\in I\}\subset X^*$. Da Normierung jede Zeile nur durch eine Einheit skaliert, ist $\dim V_{I,z}=\dim A_I$. Bei $\Delta\le2$ gibt (BLOCK) folgende vollständige Budgetalternativen: alle Blöcke von linker Dimension eins; ein Block von Dimension zwei; zwei solche Blöcke; oder ein Block von Dimension drei. Bei letzteren beiden ist mindestens $\gamma=2$. Die Menge der Indizes jedes Blocks bleibt beim Ersetzen von $z$ durch eine unabhängige Variable $w$ dieselbe: Alle Bedingungen für die Stabilizer-Algebra sind lineare Gleichungen über $F$, und Körperumbenennung erhält die Gleichheit von Koordinaten für jedes Algebraelement. Damit sind die Träger beim Zweitschnittvergleich fest. Einzelne Blöcke können große Dualdimension haben; ihre **linke** Dimension, nicht ihre Zahl von Produkten, wird hier kontrolliert.

### 3.4 Konstanter linker Träger und statische Restriktionen auf einer Zweierscheibe

**hergeleitet. Lemma (RP links; Nachvollzug von rho7 §2.1).** Für einen Block $I$ sei $S_I$ der $k$-definierte konstante Teil von $V_{I,z}$, als $F$-Raum aufgefasst. Alle Funktionale $\phi$ mit $h^\vee=\phi\widehat W\in H^\vee$ getragen auf $I$ liegen in $S_I\otimes Y^*$. Es genügt, dass $I$ eine feste Indexmenge ist; weder $\gamma=1$ noch ein stabiler rechter Rahmen wird verlangt.

**hergeleitet. Beweis.** Allgemein: Für lineare Pencils $p_t(z)$ in einem konstanten Raum von Formen, mit generischem Spann $J_z$ und konstantem Teil $J_c$, existiert ein $F$-linearer Operator $L$ auf dem Argumentraum mit $\dot p_t-p_tL\in J_c$ für alle $t$. Gehe zum konstanten Quotienten modulo $J_c$ über. Das Bild von $J_z$ enthält dort keinen nichtnull konstanten Vektor, weil ein konstanter Vertreter eines solchen Vektors bereits in $J_z$ läge. Wähle aus den projizierten Zeilen eine $F$-Basis $f_i(z)$. Ihre führenden Koeffizienten sind unabhängig: Sonst lieferte eine konstante Linearkombination einen nichtnull konstanten Vektor. Ebenso sind die $f_i(z_0)$ an jeder endlichen Stelle $z_0\in k$ unabhängig: Sonst lieferten eine konstante Kombination und Division durch $z-z_0$ einen nichtnull konstanten Vektor. Hier wird die Erweiterung zum algebraischen Abschluss benutzt. Die rationalen Koeffizienten jeder weiteren projizierten linearen Zeile bezüglich dieser Basis können daher keinen endlichen Pol haben, sind also polynomial. Unabhängigkeit der führenden Koeffizienten und Grad höchstens eins erzwingen konstante Koeffizienten. Hebe die Basis zu Originalzeilen an, ergänze um eine konstante Basis von $J_c$, und definiere $L$ dual so, dass die gehobenen Basiszeilen auf ihre Ableitungen und die konstanten Basiszeilen auf null abgebildet werden. Die Differenz für jede Zeile liegt in $J_c$. Keine Annahme der Separabilität und keine Folgerung von verschwindender Ableitung auf Konstantheit.

**hergeleitet.** Wende dieses Lemma auf $a_t$, $t\in I$, an. Nach (F) verschwindet für auf $I$ getragenes $h^\vee$ der Anteil $\langle h^\vee,q_{Lx}b(y)\rangle$, weil $h^\vee\perp P$. Es bleibt nur der Anteil von $(\dot a_t-a_tL)/u_t$, dessen linke Formen in $S_I$ liegen. Damit $\phi\in S_I\otimes Y^*$. □

**hergeleitet. Lemma (statische Restriktion genügt).** Sei $Z$ ein konstanter linker Raum, und seien alle ursprünglichen linken Pencils auf $I$ nach Restriktion auf $Z$ entweder null oder projektiv statisch (sie müssen nicht auf ganz $X$ statisch sein). Dann liegen die Restriktionen auf $Z\otimes Y$ aller zu auf $I$ getragenen $h^\vee$ gehörigen Funktionale im **konstanten Anteil** von $R_Z(z)$. Beweis: Sei $\zeta\in\ker M_z\cap(Z\otimes Y)$. Auf den Indizes in $I$ verschwindet $(\dot a(z)b(z))(\zeta)$, weil $\dot a_t|_Z$ proportional zu $a_t|_Z$ ist oder beide null sind. Nach (B4) gilt $\zeta=W(\dot a(z)b(z))(\zeta)$. Für ein auf $I$ getragenes $h_w^\vee=\phi_w\widehat W_w$ an unabhängigem Schnitt $w$ folgt daher

$$\phi_w(\zeta)=\phi_w W(\dot a(z)b(z))(\zeta)=0,$$

**hergeleitet.** denn die Zeile $\phi_w W=h_w^\vee\operatorname{diag}(u(w)^{-1})$ hat ebenfalls Träger in $I$. Der Konstanztest aus §1 liefert die Behauptung. Hier ist die Konstanz von $W$ wesentlich. Bei $Z$ konstant werden keine richtungsabhängigen Argumente differenziert. Für $\phi_w\widehat W_w$ muss nicht auf der Scheibe normiert werden. □

**hergeleitet.** Sei $R_T(z)\subset R_z$ der zu $T=AD^\vee$ gehörige Funktionalraum. Die Blockzerlegung von $T$ zerlegt ihn in die zu $T_I$ gehörigen Funktionale. Wir konstruieren jetzt eine konstante Zweierscheibe $Z$ so, dass sämtliche Restriktionen von $R_T(z)$ auf $Z\otimes Y$ im konstanten Anteil von $R_Z(z)$ liegen. Zugleich sollen die $d$ zusätzlichen Generatoren von $R_z/R_T(z)$ auf $Z$ links statisch oder null sein. Dazu wähle für eine Ergänzungsbasis von $R_z/R_T(z)$ tatsächliche originale Produktzeilen $r_{t_j}(z)=a_{t_j}(z)\otimes b_{t_j}(z)$, $1\le j\le d$. Diese existieren, weil alle originalen Zeilen $R_z$ aufspannen. Die linken Koeffizientenebenen dieser Generatoren sind fest und haben Dimension höchstens zwei.

**hergeleitet.** Für einen Block mit $\dim V_{I,z}=1$ gilt: Ist $S_I=0$, so wären nach (RP links) alle seine Funktionale null, im Widerspruch zu $T_I\ne0$. Also ist seine linke Gerade konstant; alle seine Restriktionen sind statisch. Solche Blöcke kosten keine Wahlbedingung. Für einen Block mit $\dim V_{I,z}=2$ gibt es zwei Möglichkeiten. Ist die Ebene konstant, genügt es, dass $Z$ ihren Annulator (eine feste Zweierscheibe) in mindestens einer Geraden trifft; dann ist die Restriktion der Ebene auf $Z$ höchstens eindimensional und alle Zeilen sind dort statisch. Ist die Ebene nicht konstant, so ist $\dim S_I\le1$; wähle $Z\subset S_I^\perp$. Dann verschwinden nach (RP links) alle Funktionale des Blocks auf $Z$. Auch wenn $S_I=0$ ist, ist diese Bedingung harmlos. Beide Alternativen sind je eine Wahlbedingung vom Budget eins.

**hergeleitet.** Für einen Block mit $\dim V_{I,z}=3$ ist nach (BLOCK) das ganze Budget zwei verbraucht: $\gamma=\Delta=2$, keine weitere nichttriviale Bedingung und keine ergänzende Zeile. Ist der Dreiraum konstant, wähle $Z$, das seine Annulatorgerade enthält; alle Zeilen sind dann auf $Z$ statisch. Ist er nicht konstant, gilt $\dim S_I\le2$ und man wählt $Z\subset S_I^\perp$; die Blockfunktionale verschwinden auf $Z$. Diese Wahl ist stets möglich.

**hergeleitet.** Jede ergänzende Originalzeile mit zweidimensionaler fester Koeffizientenebene kostet eine Wahlbedingung vom Budget eins: Wähle $Z$, das deren Annulator (eine feste Ebene) in mindestens einer Geraden trifft. Dann ist ihre Restriktion statisch oder null. Bei eindimensionaler Koeffizientenebene ist keine Bedingung nötig. Nach (BLOCK) und $\gamma+d=\Delta\le2$ sind außerhalb des gerade behandelten Dreiraumfalls höchstens zwei Bedingungen vom Budget eins gleichzeitig zu erfüllen. Das ist elementar möglich in einem vierdimensionalen Raum: Zwei Bedingungen „$Z$ liegt in einer festen Hyperebene“ erlauben eine Ebene in ihrem mindestens zweidimensionalen Schnitt; bei einer solchen Bedingung und einer Bedingung „$Z$ trifft eine feste Ebene“ wähle eine Gerade im nichtnull Schnitt und ergänze in der Hyperebene; bei zwei Treffbedingungen wähle je eine Gerade in den beiden festen Ebenen und spanne sie auf (bei gleicher Ebene kann man zwei unabhängige Geraden in ihr wählen). Alle Wahlen erfolgen über dem Konstantenkörper $k$. Damit ist der Scheibenbau vollständig.

**hergeleitet.** Nach (RP links) bzw. dem statischen Restriktionslemma liegen alle $R_T(z)|_{Z\otimes Y}$ im konstanten Anteil $C_Z$ von $R_Z(z)$. Nach der Wahl der übrigen Zeilen gilt daher

$$R_Z(z)=C_Z+\operatorname{span}_F\{p_j\otimes (B_{t_j}+zJ_{t_j}):1\le j\le d,\ a_{t_j}|_Z\ne0\},$$

**hergeleitet.** wobei jedes $p_j\in Z_k^*$ konstant ist. Denn für statische eingeschränkte Zeilen kann der jeweilige nichtnull lineare Skalar des linken Pencils gekürzt werden. Das erzeugt keinen neuen Produktdualraum; es verändert nur den Erzeuger der betreffenden Linie. Nullrestriktionen werden nicht mitgezählt. Sei $d_Z=\dim R_Z(z)-\dim C_Z\le d$. Wähle $d_Z$ dieser linear-polynomialen Zeilen, die modulo $C_Z$ eine $F$-Basis bilden. Die kleinste konstante Hülle modulo $C_Z$ ist im Spann ihrer konstanten und linearen Koeffizienten enthalten, also von Dimension höchstens $2d_Z$. Begründung: Diese Koeffizienten und $C_Z$ spannen bereits einen konstanten Raum, der alle ausgewählten Zeilen und damit ganz $R_Z(z)$ enthält. Somit

$$\epsilon=\dim R_Z^+-\dim R_Z(z)\le d_Z\le d=\Delta-\gamma.\tag{ENV}$$

**hergeleitet.** Zusammen mit §3.2 beweist dies (PZ+) vollständig. Kein regulärer Rahmenwechsel über $k(z)$ wird als konstant angenommen; die Konstanz wird nur für die Hülle aus den Koeffizienten tatsächlich hergestellt. Alle charakteristikabhängigen Fragen des Polarguments sind durch die Erweiterung von $k$ zum algebraischen Abschluss und die Verwendung von Koeffizientenvergleich statt eines Differentiations-Konstanzkriteriums abgedeckt.

### 3.5 Anwendung auf $\Delta=2$: Ausschluss von $\gamma=2$ und Reduktion bei $\gamma=1$

**hergeleitet.** Nach Ansatz 1 bleibt $\Delta=2$. Für $\gamma=2$ ist $\epsilon=0$ nach (ENV), also ist die Zweierscheibe konstant, und der Widerspruch aus §2 greift für sämtliche 24 Fünftupel. Damit ist der ganze Fall $AD^\vee=H^\vee$ ausgeschlossen, selbst wenn die zwei Dimensionen Wachstum auf zwei verschiedene Ausnahmeebenen verteilt sind. Es war nicht nötig, einen gemeinsamen zweidimensionalen Annulator beider Ausnahmeebenen zu finden. Die statischen Restriktionen an verschiedenen linken Richtungen genügen.

**hergeleitet.** Bei $\gamma=1$ gilt $\epsilon\le1$. Da $\epsilon=0$ bereits widerspricht, muss $\epsilon=1$ sein. Aus (PZ+) folgt $q\ge4$ und

$$l\le q+4\rho-16\le5\rho-16.$$

**hergeleitet.** Für $\rho=3$ ist schon $q\ge4$ unmöglich; bei $\rho=4$ folgt $l\le4$, unvereinbar mit den gegebenen Profilen; bei $\rho=5$ folgt $l\le9$, und damit bleibt nur $(5,9,13,1,3)$. Hier muss $q=5$ sein (also Nullverlust im (VAR)-Schritt); $q^+=6$ und $\dim Y_0^+=8$. Darüber hinaus $\dim G_z=4$, und nach der Abschätzung aus §3.2 annulliert jeder $B_x$ wegen $\rho=q$ den konstanten Raum $Y_0^+$. Folglich

$$G_z=Z^\perp\otimes(Y_0^+)^\perp,\tag{SAT4}$$

**hergeleitet.** da die rechte Seite Dimension vier hat. Der **Kern der Scheibenrestriktion** ist hier also konstant, nicht aber notwendigerweise deren Bild. Das ist eine weitere notwendige Bedingung für diesen Restzweig. Bei $\rho=6,l=12$ folgt $q\in\{4,5,6\}$; auch dieses eine Fünftupel wird nicht ausgeschlossen. Für den gesamten Fall $\gamma=1$ bleiben nur die zwei in §0 benannten Profile.

### 3.6 Stabiler Fall $\gamma=0$: Hülle auf ganz $X$ und vollständiger Ausschluss von $\rho=3$

**hergeleitet.** Bei $\gamma=0$ ist $AD^\vee=D^\vee$, also ist $D^\vee$ stabil. Die zugehörigen Funktionale liegen nach der Einzelklassenzerlegung und dem Zweitschnittargument in $R^c$; ihre Dimension ist $10+l-2$. Also $\dim R_z-\dim R^c\le2$. Wenn die Kodimension null oder eins wäre, ließe sich wie in Ansatz 1 eine konstante Zweierscheibe wählen (bei eins einen Originalerzeuger wählen und seine konstante linke Koeffizientenebene annullieren). Folglich

$$\dim R_z-\dim R^c=2,\qquad R_z=R^c+F r_1(z)+F r_2(z),\quad r_i=a_i(z)\otimes b_i(z)\ \text{original}.\tag{C2}$$

**hergeleitet.** Auf ganz $X$ haben die beiden originalen Ergänzungszeilen Grad höchstens zwei. Ihre jeweils drei Koeffizienten spannen modulo $R^c$ höchstens sechs konstante Dimensionen. Also ist für die volle konstante Hülle $R_X^+$ der Zuwachs

$$0\le E=\dim R_X^+-\dim R_z\le4.$$

**hergeleitet.** Der Sternrang auf der Hülle erfüllt $\rho_X^+\le\rho+E$: Für beliebige $v,x$ wächst der Rang der Produktabbildung auf $\langle v,x\rangle\otimes Y$ um höchstens $E$ (Einschränkung der $E$ zusätzlichen dualen Dimensionen); der Rang auf $v\otimes Y$ ist in beiden Fällen zehn. Daher liefert (RH) mit Striktheit auf ganz $X$

$$\boxed{30-l-E<3(\rho+E),\qquad 0\le E\le4.}\tag{RH-X}$$

**hergeleitet.** Die Syzygiedimension der Hülle ist positiv, denn $30-l-E\ge14$. Es darf deshalb die strikte Fassung benutzt werden. Diese Rechnung ist keine Anwendung der alten (STR) auf den nichtkonstanten $R_z$; angewendet wird (RH) auf den tatsächlich konstanten Hüllenquotienten. Für $\rho=3,l\le5$ folgt schon $30-l-4\ge21=3(3+4)$, Widerspruch. Insbesondere fällt $(3,3,7,1,5)$; für dieses Profil genügte sogar die nichtstrikte Wurzelschranke.

**hergeleitet.** Auf der passend gewählten Zweierscheibe gibt (PZ+) bei $\gamma=0$ den Zuwachs $\epsilon\le2$. Für $\rho=3$ muss $q=3,\epsilon=2$ gelten, denn $q\le\rho$ und $q+\epsilon\ge5$. Dann $l-q\le0$, also $l=3$. Das ist soeben durch (RH-X) ausgeschlossen worden. Für $\rho=4$ folgt $l\le q+4\le8$. Damit fallen die drei Fünftupel mit $\rho=4,l=9,10$ auch im letzten Defektzweig. Für $\rho=5$ und $\rho=6$ ergeben die reinen Zählbedingungen noch keinen vollständigen weiteren Ausschluss. Der genaue Rest ist §0 bzw. §4.

### 3.7 Zusätzliche Struktur und Abbruchpunkt

**hergeleitet.** In (C2) können für die Profile mit $\rho=4$ oder mit $\rho=5,l\ge10$ die beiden ursprünglichen linken Koeffizientenebenen $S_1=\langle A_1,C_1\rangle$, $S_2=\langle A_2,C_2\rangle$ nicht eine gemeinsame Gerade besitzen und keine kann eindimensional sein. Denn in diesen Fällen lässt sich eine konstante Zweierscheibe wählen, welche die erste geeignete Generatorzeile ganz annulliert und die andere links statisch oder null macht: Sind beide Ebenen zweidimensional und überlappen, wähle $Z=S_1^\perp$; die Restriktion von $S_2$ hat Rang höchstens eins. Ist eine Ebene eindimensional, annulliere die andere (bei zwei Geraden annulliere ihre Summe). Dann wäre $\epsilon\le1$, und (PZ+) würde $l\le5\rho-16$ ergeben, im Widerspruch zu den genannten Profilen. Also müssen in diesen Restfällen **für jede Wahl** der beiden originalen Ergänzungszeilen modulo $R^c$ die linken Pencilebenen zweidimensional und komplementär sein. Insbesondere sind beide linke Pencils echt bewegt. Das ist stärker als die bloße Kodimension-zwei-Aussage.

**hergeleitet.** Bei den drei verbliebenen $\rho=4,l=8$-Profilen gilt für jede Scheibe, die nach §3.4 aus (C2) gebaut wird, zwingend $q=4,\epsilon=2$ (aus $q\le4$ und $l-q\le4$). Daher ist $q^+=6$, $\dim Y_0^+=8$, $\rho-q=0$ und $\dim G_z=4$. Genau wie in (SAT4) folgt $G_z=Z^\perp\otimes(Y_0^+)^\perp$ und somit Konstanz von $G_z$. Im $\rho=4,l\in\{6,7\}$-Zweig sind nur $(q,\epsilon)=(3,2),(4,2)$ möglich. Diese Gleichheitsbedingungen sind ein Ansatzpunkt für eine spätere Prüfung, aber keine Behauptung der Konstanz des ganzen $R_z$.

**offen.** (FR-lokal) und (FR-proj) aus den Vorarbeiten verlangen eine konstante Rückkehr modulo einem festen Produktdualraum, dessen Restriktion auf die gewählte Scheibe die tatsächliche Restriktion ist. Im Restzweig mit $\epsilon>0$ ist genau diese Gleichheit nicht bewiesen: $R_Z(z)\subsetneq R_Z^+$ ist möglich, und $N_v^+$ ist nur ein Teilraum des tatsächlichen Scheibenkerns. Auch wenn $G_z$ in (SAT4) konstant ist, folgt nicht $R_z=R^c+G_z$; der variable Teil kann gerade in der Restriktion auf $Z$ sitzen. Es wäre unzulässig, dann (FR-proj) wie im rho7-Beweis anzuwenden. (RP) kontrolliert den konstanten Träger einzelner Blöcke; es macht einen beliebigen komplementären Erzeuger von $H^\vee/T$ nicht zu einem auf einem solchen Block getragenen Funktional. (EXT) kann auf Auswertungsräume mit exakt maximaler Dimensionsbilanz angewandt werden, erzwingt hier aber ohne weiteren Konstanzbeweis keinen vollen konstanten Rückkehrraum. Diese Lücke ist der genaue Abbruchpunkt. Die beiden komplementären bewegten Pencilebenen in (C2) und die Fälle (SAT4) sind die engsten neuen strukturellen Prüfaufträge. Die volle Ausnutzung von $\eta_1=\eta_2=0$ im Restfall steht aus.

**offen.** Es wurden zwei Ansätze verfolgt: erstens Ausschluss kleinerer Dualdefekte mit dem vorhandenen Werkzeugkasten; zweitens Blockzerlegung und konstante Hüllen, mit neuem (PZ+) und (RH-X). Die Abbruchregel ist erreicht. Keine dritte Methode und keine Rechnersuche nach Verfahren.

## 4. Exakter Abgleich des Zahlenfilters

**hergeleitet.** Folgender Rechenblock reproduziert den alten Filter aus Moonshot §5 und testet nur die in diesem Bericht bewiesenen ganzzahligen Bedingungen. Er zählt Fünftupel, keine Realisierungen und keine Brent-Zerlegungen. Die alte Variable $q_0=l-\rho$ wird vom neuen Scheibenrang $q$ unterschieden. Im Fall $\gamma=0$ wird (RH-X) für $E\le4$ getestet. Die Existenzquantifizierung über $q,\epsilon,E$ behauptet nicht, dass die Parameter unabhängig realisierbar sind; sie ist nur ein notwendiger Filter.

```python
from collections import Counter
P=[]
for rho in range(3,9):
 for delta in range(4):
  for k in range(5,11):
   s=10-k;j=k-rho;p=5 if s>=2 else 3 if s==1 else 0
   if not (delta<=2*j and j<=2*delta):continue
   for l in range(rho,min(12,3*rho-max(delta,j))+1):
    q0=l-rho
    if delta==1 and s>=2 and q0>2*rho-4:continue
    for h in range(2*rho+delta,min(l+6,3*k,4*k-10)+1):
     ts=[t for t in range(rho-max(0,j-delta)+1)
         if q0<=2*t and h>=2*rho+delta+t
         and 2*q0<=3*t+k-p and p<=3*(k-t)
         and (delta!=1 or t<=rho-1)]
     if ts:P.append((rho,l,h,delta,s))
P2=sorted(p for p in P if p[1]+6-p[2]==2)
print('all',len(P),'slack',sorted(Counter(l+6-h for r,l,h,d,s in P).items()))
R={g:[] for g in range(3)}
for g in range(3):
 for p in P2:
  rho,l,h,delta,s=p
  if not any(q+e>=5 and 0<=l-q<=4*rho-20+4*e
             for e in range(3-g) for q in range(rho+1)):
   continue
  if g==0 and not any(30-l-E<3*(rho+E) for E in range(5)):
   continue
  R[g].append(p)
 print('gamma',g,'remain',len(R[g]),R[g])
rem=sorted(set().union(*map(set,R.values())))
print('excluded',len(P2)-len(rem),sorted(set(P2)-set(rem)))
print('remaining',len(rem))
```

**hergeleitet.** Unveränderte Rohausgabe (Python 3, exakte Ganzzahlarithmetik):

```text
all 238 slack [(0, 139), (1, 75), (2, 24)]
gamma 0 remain 14 [(4, 6, 10, 1, 4), (4, 7, 11, 1, 4), (4, 8, 12, 1, 4), (4, 8, 12, 2, 2), (4, 8, 12, 2, 3), (5, 9, 13, 1, 3), (5, 10, 14, 1, 3), (5, 10, 14, 1, 4), (5, 11, 15, 1, 3), (5, 11, 15, 2, 1), (5, 11, 15, 2, 2), (5, 12, 16, 2, 2), (5, 12, 16, 2, 3), (6, 12, 16, 1, 2)]
gamma 1 remain 2 [(5, 9, 13, 1, 3), (6, 12, 16, 1, 2)]
gamma 2 remain 0 []
excluded 10 [(3, 3, 7, 1, 5), (3, 4, 8, 1, 5), (3, 5, 9, 1, 5), (3, 5, 9, 2, 3), (3, 5, 9, 2, 4), (3, 6, 10, 2, 4), (3, 6, 10, 2, 5), (4, 9, 13, 2, 3), (4, 9, 13, 2, 4), (4, 10, 14, 2, 4)]
remaining 14
```

## 5. Prüfpflicht für die Gegenlesung

**offen.** Vor einem Statuswechsel sind insbesondere folgende Stellen unabhängig zu prüfen:

**hergeleitet (Prüfpunkt 1).** §2: Reichweite von (FR-V)/(STR), Dualklassifikation bei $\Delta=1$ unabhängig von $\upsilon$ und Anwendung von (PZ) auch bei $G_z=0$. Die vorliegende Rechnung benutzt nicht den Schlupf-eins-Ausschluss der bewegten Ausnahmegerade, der auf speziellen Profilbedingungen beruhte.

**hergeleitet (Prüfpunkt 2).** §3.1: Übertragung des Wurzelarguments auf den konstanten **Hüllen**quotienten; insbesondere der Koeffizientenvergleich, die volle Spannung der $g_t$ auf der kleineren Syzygie, die Injektivität der Rückkehr und die Striktheit. Prüfen, dass weder (SN) noch $W(CB)=I$ für eine fiktive neue Zerlegung vorausgesetzt werden, sondern aus der echten ursprünglichen Zerlegung stammen.

**hergeleitet (Prüfpunkt 3).** §3.2: Transport der Hüllenkerne als konstante Räume, Kürzen nur bei nicht identisch verschwindendem linkem Pencil, und Anwendung von (VAR) zunächst auf den tatsächlichen Scheibenkern, erst danach auf den darin enthaltenen Hüllenkern. Prüfen der Dimension $2(10-q-\epsilon)$ und der Budgetzahl $4\epsilon$.

**hergeleitet (Prüfpunkt 4).** §§3.3–3.4: (BLOCK), insbesondere Kneser Theorem 3.3 für die gespaltene Koordinatenalgebra, Stabilizer auf dem Träger, fehlende Notwendigkeit der Zerlegung von $D^\vee$ selbst, und Invarianz der Blockindexmengen beim unabhängigen Schnitt. Danach den (RP)-Beweis für den konstanten linken Teil und den statischen Restriktionsschluss auf einer konstanten Zweierscheibe prüfen. Zentral ist, dass $R_T|Z$ in den konstanten Anteil von $R_Z(z)$ fällt, nicht dass die ursprünglichen Produktzeilen eines Blocks in $R_T$ liegen müssten.

**hergeleitet (Prüfpunkt 5).** §3.4 (ENV): Vollständigkeit des Scheibenbaus bei Budget zwei, vor allem zwei Treffbedingungen bei komplementären Ebenen; Wahl der zusätzlichen Generatoren unter den originalen Zeilen; Kürzen ihrer statischen linken Faktoren auf der Scheibe; Dimensionszählung modulo dem konstanten Anteil. Prüfen, dass auch in Charakteristik zwei kein problematischer Differentiations-Konstanzschluss benutzt wird.

**hergeleitet (Prüfpunkt 6).** §§3.5–3.7: Voller Hüllenzuwachs $E\le4$ und $\rho_X^+\le\rho+E$; strikte Wurzelschranke; Ausschluss der zehn Fünftupel; Zusatzstruktur (C2), komplementäre Pencilebenen und (SAT4). Gerade die Konstanz von $G_z$ bei positiver Hüllendifferenz darf nicht als Konstanz von $R_z$ gelesen werden. Der Anhang ist rein ganzzahlig; die Vollständigkeit des alten Filters wird nicht neu bewiesen.

**offen.** Der Bericht ist außerhalb der Stufen, ungeprüft, kein Status. Kein eigener Lean-Build, keine unabhängige Gegenlesung der neuen Hüllenargumente. Der lineare Kneser-Satz wurde als neuer externer Eingang übernommen; seine Anwendung auf den diagonalen Dualraum ist hier hergeleitet. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
