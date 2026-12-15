Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,15⟩: Ausschluss des letzten Profils bei Länge 92

## 0. Ergebnis

**hergeleitet — AUSSCHLUSS, relativ zu den benannten Beweiseingängen.** Das Profil

$$ (\rho,l,h,\delta,s)=(8,17,21,0,7) $$

ist über jedem Körper unmöglich. Zusammen mit der allgemeinen Untergrenze $6m+2$ und der Restliste der gegengelesenen Familie folgt

$$\boxed{R_K(\langle4,2,15\rangle)\ge93.}$$

Damit reicht die Familienuntergrenze $R_K(\langle4,2,m\rangle)\ge6m+3$ durchgehend für $m\ge15$. Die Werte $m=11,12,13,14$ werden hier nicht behandelt.

**hergeleitet.** Der entscheidende Hebel ist die Anwendung der Mehrkernschranke nicht auf den gesamten Rückkehrkern $D$, sondern auf dessen inneren Kern $D_0$. Die H-Kopplung erzwingt $\dim D_0\ge4$. Wegen $A b(D_0)\subseteq b(D)$ müsste dann gleichzeitig

$$9\le\dim A b(D_0)\le7$$

gelten. Das ist der ganze Ausschluss. Eine alternative Dimensionskontrolle verwendet die Gleichheit in (C+) und (Qshort): $\dim A b(D)=12$, aber $\dim A^2b(D_0)\ge13$ bei $A^2 b(D_0)\subseteq A b(D)$.

**hergeleitet.** Vor dem Ausschluss erzwingt die duale Scheibenhülle $\Delta=2$, $\gamma=0$, $\epsilon=2$, $\eta_1=\eta_2=0$; der Scheibenparameter $q$ kann im Zahlenfilter noch 7 oder 8 sein. Die Gleichheit in (C+) erzwingt $\dim U_*=5$ und für generische Richtungen $x$ die Inklusion $M_x\subset U_*$ mit $\dim M_x=3$. Die Quotientenrelation ist eindimensional und ihre beiden Projektionen sind unabhängige Geraden. Diese Struktur wird unten präzisiert. Der endgültige Widerspruch hängt jedoch nicht vom Dualzweig ab.

**offen.** Dies ist eine neue Prosa-Herleitung auf Basis der bestehenden Eingänge, keine unabhängige Gegenlesung, keine Lean-Formalisierung und kein neuer Projektstatus. Es wird keine exakte Rangbestimmung behauptet.

## 1. Lesestand und Eingänge

**übernommen (Quelle: GitHub, main).** Fixierter Lesestand: [`1ed66bb3f3abc4f72534b23516f055138ee406bf`](https://github.com/Justus42/matmul-rank-n2m/commit/1ed66bb3f3abc4f72534b23516f055138ee406bf), Merge PR #1297 („Ablage Gegenlesung Familie 4m (#1295), Auftrag 4215“). Am 15.12.2026 wurde der Commit als Kopf von `main` abgefragt; die folgenden acht Dateien wurden anschließend auch ausdrücklich an diesem Commit abgerufen. Ausschließlich lesender Zugriff.

**übernommen (Quellen am Lesestand).**

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/auftrag-chatgpt-4215-letztes-profil.md).
- [Familie 4m einheitlich](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/chatgpt-familie-4m-einheitlich.md), §§1–3, 6: Normalform, (ZB), (C+), (SB), (PZ+_m), Restprofil.
- [Opus-Gegenlesung Familie](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/opus-gegenlesung-familie-4m.md), §§0, 3–6, 9: Reichweite und Restliste.
- [Schlupf zwei](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/chatgpt-4210-schlupf-zwei.md), §3; [Rest14](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/chatgpt-4210-rest14.md), §§1–2; [Rest6-Kopplung](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/chatgpt-4210-rest6-kopplung.md), §§1–2.6: Übertragbarkeit der Werkzeuge.
- [n4-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/chatgpt-n4-beweisfassung.md), §§3.2–3.5 und 4.2: (QS), (I1), (P7), (P_s), (Gdim), (HK), (Qshort), Relationsraum. Die entscheidenden Eingänge stehen hier bereits in dimensionsallgemeiner Form, obwohl der damalige Hauptsatz nur kleine m betrifft.
- [Opus Familie Yang+2](https://github.com/Justus42/matmul-rank-n2m/blob/1ed66bb3f3abc4f72534b23516f055138ee406bf/erkundung/n2n/opus-familie-4m-yang2.md), zur Reichweite der älteren Profilfilter.

**übernommen (Quelle: Familie §1, Beweisfassung §§2–3).** Wir arbeiten nach der üblichen rein transzendenten Erweiterung des Konstantenkörpers über $F=k(z)$; $X=F^4$, $Y=F^{15}$. Alle Produkte von Koordinatenräumen sind komponentenweise Produkte mit anschließender linearer Spannbildung. Nach Normierung mit der Einheit $u=a(x_0)$ heißen die Codes $A=q_X$ mit $q_x=a(x)/u$ und $B=b(Y)$. Es gilt $1\in A$, $\dim A=4$, $\dim B=15$, $P=AB\subseteq\mathcal K=\ker\widehat W$, $\dim\mathcal K=2m+2=32$. Die starke Normalisierung (SN) und die quadratische Separation (QS) werden als Beweiseingänge übernommen. Wir setzen keine Veronese-Normalform voraus.

**hergeleitet.** Mit $L=P/B$, $D=\{y\in Y:A b(y)\subseteq B\}$, $U=Y/D$, $V=X/Fx_0$ ergeben sich aus dem angenommenen Profil

$$\dim L=17,\quad \dim U=8,\quad\dim V=3,\quad\dim P=32,\quad P=\mathcal K.$$

Ferner $j=\dim U-\rho=0$, $q_0=l-\rho=9$, $\upsilon=l+6-h=2$, $\lambda=\dim(\mathcal K/P)=0$. Die Abbildungen $f_x:U\to L$ sind die Sterne $[y]\mapsto[q_xb(y)]$ für $x\in V$ (über beliebige Lifts nach $X$). Für generisches $x$ sind sie injektiv. Wähle eine generische Basis $x_1,x_2,x_3$ von $V$. Die Sternschranken $q_0\le2t$ und $h\ge2\rho+\delta+t$ erzwingen $t=5$.

**übernommen (Quelle: Opus-Gegenlesung Familie §9, m=15).** Dies ist das einzige Restfünftupel nach dem dort geprüften Familienfilter ohne Annahme $D_0=0$. Die vollständige Enumeration wird hier nicht erneut durchgeführt; der Auftrag ist der Ausschluss des angegebenen Restprofils.

## 2. Ansatz 1 — Duale Hülle: zulässige Zustände und Kreuztest

### 2.1 Die Zustandsbilanz

**übernommen (Quelle: Familie §§3.1–3.4, gegengelesen in Opus §§2–4).** Es gibt die dimensionsallgemeine Schlupfbilanz

$$\Delta+\eta_1+\eta_2=\upsilon,$$

wobei alle Summanden nichtnegativ sind. Mit $D^\vee=(A\mathcal K)^\perp$, $H^\vee\cong R_z$ und $\gamma=\dim AD^\vee-\dim D^\vee$ gilt $0\le\gamma\le\Delta$. Die Scheibenwahl liefert eine konstante Zweiebene $Z$ links. Für $q=\dim R_Z-m$ und den Hüllenzuwachs $\epsilon=\dim R_Z^+-\dim R_Z$ gilt

$$q\le\rho,\quad q+\epsilon\ge\lceil m/2\rceil,\quad l-q\le4\rho-2m+4\epsilon,\quad 0\le\epsilon\le\Delta-\gamma.$$

Hier ist $R_z$ der Produktdualraum; $R_Z$ seine Restriktion, $R_Z^+$ deren konstante Hülle. Alle diese Aussagen sind ohne Bedingung an den inneren Rückkehrkern gültig.

**hergeleitet.** Einsetzen ergibt $17-q\le2+4\epsilon$, $q\le8$. Mithin $9\le2+4\epsilon$, also $\epsilon\ge2$. Wegen $\Delta\le2$ folgt zwingend

$$\boxed{(\Delta,\gamma,\epsilon)=(2,0,2),\qquad\eta_1=\eta_2=0.}$$

Ferner $q\ge7$. Beide Werte $q=7,8$ erfüllen die genannten Zahlenbedingungen. Für $q=7$ ist die Schranke $l-q\le 4\rho-2m+4\epsilon=10$ eine Gleichheit; für $q=8$ ist sie um eins strikt. Dies sind notwendige, keine hinreichenden Zustände. Die Aussage zu $\epsilon$ betrifft die geeignet gewählte Scheibe, nicht willkürliche Scheiben mit beliebig bewegten Pencils.

**hergeleitet.** Da $\dim H^\vee=m+l=32$, hat $D^\vee$ Dimension 30. Außerdem $\dim A\mathcal K=92-30=62$ und $\dim AP/P=30=3l-h$. Weil $\lambda=0$, ist die zweite Multiplikationssättigung automatisch erfüllt. Der stabile Dualzweig $AD^\vee=D^\vee$ ist von $D_0$ zu unterscheiden.

### 2.2 Übertragung von Rest14: keine automatische Gleichheit in (KT)

**übernommen (Quelle: Schlupf zwei §3, Familie §3.4, Rest14 §§1–2.3).** Der stabile Dualraum liefert einen konstanten Teil des Produktdualraums von Dimension mindestens $\dim D^\vee$; der Block- und Zweitschnittbeweis beruht auf Punktklassen und ursprünglichen linearen Pencils, nicht auf $m=10$ oder $D_0=0$. Ergänzungszeilen können aus den ursprünglichen reinen Produktzeilen gewählt werden.

**hergeleitet.** Schreibe $R^c$ für den maximalen konstanten Unterraum (mit Skalarerweiterung nach $F$). Wäre seine Kodimension höchstens eins, ließe sich die gegebenenfalls einzige Ergänzungszeile durch eine konstante Zweierscheibe in ihrem linken Annulator töten. Auf dieser Scheibe wäre der Produktdualraum konstant, also $\epsilon=0$; die m-Fassung von (PZ+-a) verlangte $l\le5\rho-2m=10$, ein Widerspruch. Daher $\dim R^c=30$ und es gibt zwei originale Ergänzungszeilen modulo $R^c$.

**hergeleitet.** Für jede solche Wahl müssen die beiden linken Koeffizientenräume $S_1,S_2\subset k^4{}^*$ komplementäre Zweiebenen sein. Denn bei einem statischen linken Pencil lässt sich die andere Zeile auf einer Zweierscheibe töten; bei zwei nichtkomplementären Zweiebenen wähle $Z=S_1^\perp$, das wegen $S_1^\perp\cap S_2^\perp\ne0$ die andere linke Form statisch oder null macht. In beiden Fällen liefert (ENV) $\epsilon\le1$, während (PZ+-a) dann $l\le5\rho-2m+4=14$ verlangt. Das widerspricht $l=17$.

**hergeleitet.** Für jede konstante gekreuzte Zweierscheibe zwischen $S_2^\perp$ und $S_1^\perp$ sind beide eingeschränkten Ergänzungszeilen links statisch; wieder müssen $\epsilon=2$ und die beiden Ergänzungsdimensionen modulo dem konstanten Anteil erhalten sein. Die Restriktion von $R^c$ auf eine solche Scheibe besitzt somit Dimension höchstens $m+\rho-2=21$. Wie in Rest14 §2.3 wähle vier konstante Basisrichtungen, zwei aus jeder Achse, mit jeweils voller Kontraktion von $R^c$ nach $Y^*$ (das Argument über den bewegten Nullvektor einer Ergänzungsform und einen nicht identisch verschwindenden Minor ist dimensionsunabhängig). Ihre Auswertungskerne in $R^c$ haben Dimension $l-2=15$; bei einer gekreuzten Paarung ist die Schnittdimension mindestens $15-(\rho-2)=9$. Ein zusammenhängender Schnittweg über die vier Richtungen ergibt folglich

$$l-2\le3(\rho-2).$$

Dies ergibt hier nur $15\le18$. Anders als in den speziellen Rest14-Fällen herrscht keine Gleichheit. Die Rechteckzerlegung aus (EQ-KT), die anschließenden kleinen Rechtsquotientenargumente und SAT4 können daraus nicht abgeleitet werden. Der Kreuztest ist also kein Ausschluss des Profils.

**hergeleitet.** Damit endet Ansatz 1 mit dem einzigen Dualzustand $(2,0,2)$, ohne Widerspruch aus den genannten Scheiben- und Kreuzschranken allein. Die weitere Untersuchung einer bewegten Scheibenhülle ist nicht nötig, wenn Ansatz 2 trägt.

## 3. Ansatz 2 — Rückkehrkopplung und innere Mehrkernschranke

### 3.1 Gleichheit in (C+): was sie tatsächlich erzwingt

**übernommen (Quelle: Beweisfassung §§3.3–3.4, 4.2; Familie §2).** Für $y\in D$ sei $E_y:X\to Y$ durch $b(E_y x)=q_x b(y)$ definiert. Setze $G_i(y)=[E_y x_i]\in U$ und $U_*=\sum_iG_i(D)$. Dann gelten

$$ f_iG_j=f_jG_i,\qquad p_*:=\dim U_*=\dim A b(D)-s,\qquad p_*\ge5.$$

Die letzte Schranke folgt aus der Zweikernbarriere und der koordinatenweisen Verkürzung, nicht aus einer Injektivität der Abbildung $D\to U^3$.

**hergeleitet.** Für $I=f_1(U)$ sei $M_*=\ker\bar f_2\cap\ker\bar f_3$, wobei der Balken den Quotienten nach $I$ bezeichnet. Dann $\dim M_*=8-5=3$. Setze $T=U/M_*$ (Dimension 5), $c_i:T\to L/I$ für die induzierten Abbildungen und $g_i$ für die Projektionen der $G_i$ nach $T$. Aus der Kopplung folgt $g_1=0$ und $c_3g_2=c_2g_3$. Der Raum

$$\mathscr R=\{(v,w)\in T^2:c_3v=c_2w\}$$

hat Dimension $2t-q_0=10-9=1$, weil die beiden Bilder gemeinsam $L/I$ aufspannen. Die beiden Projektionen von $\mathscr R$ haben zusammen einen Bildspann der Dimension höchstens 2. Daher

$$p_*\le \dim M_*+2=5.$$

Mit der unteren Schranke folgt exakt

$$\boxed{p_*=5,\qquad \dim A b(D)=12,\qquad M_*\subset U_*.}$$

Dies reproduziert die tatsächliche, nicht nur mit $p=5$ abgeschwächte Gleichheit $2q_0=3t+\dim U-p_*$ in (C+).

**hergeleitet.** Die beiden Projektionen von $\mathscr R$ müssen nichtnull und als Geraden in $T$ voneinander verschieden sein; andernfalls hätte $U_*$ Dimension höchstens 4. Die Abbildung $D\to\mathscr R$, $y\mapsto(g_2(y),g_3(y))$ ist surjektiv (sonst läge $U_*$ ganz in $M_*$), hat also Rang eins. Schreiben wir $\mathscr R=F(v,w)$, dann existiert eine nichtnull Linearform $\ell$ auf $D$ mit $g_2(y)=\ell(y)v$, $g_3(y)=\ell(y)w$, wobei $v,w$ unabhängig sind. Der Kern dieser Linearform hat Dimension 6.

**hergeleitet.** Die Rechnung gilt nach Ersetzung von $x_1$ durch jede generische Richtung $x$ und Ergänzung zu einer generischen Basis. Somit liegt $M_x$ stets in demselben fünfdimensionalen $U_*$, hat Dimension 3 und $G_x(D)\subseteq M_x$. Insbesondere schneiden sich je zwei solche Dreiräume in $U_*$ mindestens in einer Geraden. Das ist eine echte Einschränkung der Variation, aber keine Behauptung, alle $M_x$ seien gleich. Es wird auch nicht behauptet, $G_x(D)=M_x$ gelte ohne weiteren Nachweis.

### 3.2 H-Kern zwingt einen großen inneren Rückkehrkern

**übernommen (Quelle: Beweisfassung §3.5, (HK); Rest6-Kopplung §2.5, (KR)/(KQ)).** Setze

$$D_0=\{y\in D:E_y(X)\subseteq D\}=\bigcap_i\ker G_i,\qquad d_0=\dim D_0.$$

Die Abbildung $\Gamma:D\to U^3$, $y\mapsto(G_3(y),-G_2(y),G_1(y))$ hat Kern $D_0$. Die Kopplung aus §3.1 impliziert $\operatorname{im}\Gamma\subseteq\ker H$, denn die drei Komponenten von $H\Gamma$ sind die alternierenden Differenzen $f_iG_j-f_jG_i$. Dieser Schluss ist in jeder Charakteristik gültig, auch wenn Minus und Plus zusammenfallen.

**hergeleitet.** Die Dimension des Koszul-Kerns ist hier

$$\dim\ker H=3\dim U-h=24-21=3.$$

Also

$$7-d_0=\operatorname{rk}\Gamma\le3,\qquad\boxed{d_0\ge4.}$$

Dieser Schritt ist genau die Konduktorkopplung auf der ursprünglichen Eingabeseite: mit $E_0=B$, $E_1=(B:A)=b(D)$ und $E_2=(E_1:A)=b(D_0)$ erhält man dieselbe Dimensionsbilanz für $E_1/E_2$. Es braucht nicht die in Rest6 eingeführte um eine Dimension erweiterte Eingabeseite $B_*=(P:A)$, keine gemeinsame Bildgerade und kein $j>0$. Insbesondere wird weder $B_*\ne B$ noch $B_*=B$ behauptet.

### 3.3 Ausschluss: die Mehrkernschranke auf D_0

**übernommen (Quelle: Beweisfassung §3.4, (I1)/(P7)).** Für jeden zweidimensionalen Unterraum $T'\subseteq D$ gilt $\dim A b(T')\ge7$. Hierzu ist keine Annahme über $D_0$ erforderlich. Die Schranke folgt aus der Vierdimensionalität der beiden Rückkehrbilder und der höchstens eindimensionalen Überschneidung. Letztere folgt aus der quadratischen Separation (QS) und der starken Normalisierung (SN). Die Beweise verwenden ausschließlich $\dim X=4$, die kommutative Koordinatenmultiplikation und die Rückkehreigenschaft der gewählten Vektoren in $D$.

**hergeleitet (Verkürzung auf einem beliebigen Teilraum des Rückkehrkerns).** Für jeden Unterraum $T'\subseteq D$ mit Dimension $a\ge2$ folgt

$$\boxed{\dim A b(T')\ge a+5.}\tag{P-sub}$$

Beweis: Wähle $a-2$ unabhängige Koordinatenfunktionale auf $b(T')$, was möglich ist, weil $b$ injektiv ist. Die zugehörige Koordinatenprojektion hat auf $b(T')$ Rang $a-2$ und einen zweidimensionalen Kern $b(T'')$ mit $T''\subseteq T'$. Da $1\in A$, ist die Projektion auch auf $A b(T')$ surjektiv in $F^{a-2}$. Alle Produkte mit $b(T'')$ verschwinden auf diesen Koordinaten und liegen folglich in ihrem Kern. Nach (P7) hat dieser Kern Dimension mindestens 7. Die Dimensionsformel ergibt $\dim A b(T')\ge(a-2)+7=a+5$. Das ist die vorhandene Mehrkernmethode, lediglich mit beliebigem Unterraum $T'$ statt dem ganzen $D$. □

**hergeleitet.** Aus der Definition von $D_0$ folgt die Inklusion

$$A b(D_0)\subseteq b(D).$$

Nach §3.2 ist $d_0\ge4$, also insbesondere $d_0\ge2$. Wir dürfen (P-sub) auf $D_0\subseteq D$ anwenden und erhalten

$$\underbrace{7}_{\dim b(D)}\ \ge\ \dim A b(D_0)\ \ge\ d_0+5\ \ge\ 9.$$

Widerspruch. □

**hergeleitet.** Sogar die bloße Existenz von drei unabhängigen Vektoren in $D_0$ hätte hier bereits genügt: $\dim A b(D_0)\ge8>7$. Der alte allgemeine Schluss $s-d_0\le3\dim U-h$ darf also mit der verschärften inneren Schranke $d_0\le s-5$ für $d_0\ge2$ verbunden werden. Es ist nicht erforderlich, den inneren Kern künstlich gleich null zu setzen. In unserem Profil erzwingen die zwei Eingänge $d_0\ge4$ und $d_0\le2$.

### 3.4 Konsistenzkontrolle innerhalb desselben Ansatzes: Qshort

**übernommen (Quelle: Beweisfassung §3.5, (Qshort)).** Falls $d_0>0$, gilt die dimensionsallgemeine Verkürzung

$$\dim A^2 b(D_0)\ge d_0+9,$$

wobei $A^2$ der Spann der paarweisen Produkte von Elementen aus $A$ ist. Der Beweis verkürzt $b(D_0)$ auf $d_0-1$ unabhängigen Koordinaten und verwendet auf der verbleibenden nichtnullen Linie die zehn unabhängigen gewichteten Quadriken aus (QS). Die Abschätzung ist nicht auf $m=10$ begrenzt. Ebenso gilt die Inklusion $A^2 b(D_0)\subseteq A b(D)$, da $A b(D_0)\subseteq b(D)$.

**hergeleitet.** Die Gleichheit (C+) aus §3.1 und die H-Kopplung aus §3.2 ergeben

$$12=\dim A b(D)\ge \dim A^2 b(D_0)\ge d_0+9\ge13,$$

wieder ein Widerspruch. Entscheidend ist, nicht nur die äußere Schranke $\dim A^2 b(D_0)\le m=15$ zu verwenden. Die schärfere, bereits in der Beweisfassung vorhandene Inklusion und die hier erzwungene Dimension 12 erledigen den Fall.

**hergeleitet.** Beide Kontrollen sind Varianten desselben Rückkehr-/Konduktoransatzes; die erste benötigt nicht einmal die Gleichheit in (C+) (abgesehen von der allgemeinen Einordnung des Restprofils), die zweite nutzt sie aus. Sie sind keine voneinander unabhängigen Prüfungen, da beide auf der quadratischen Separation und der Rückkehrkopplung beruhen.

## 4. Reichweite der Werkzeuge und Abschluss

**hergeleitet (Transferbilanz).**

| Werkzeug | m-frei in der benutzten Form? | Ergebnis bei m=15 |
|---|---|---|
| (SB), (ENV), (PZ+_m) aus Schlupf zwei / Familie | Ja, bei $\dim X=4$, $e=2$, ohne $D_0=0$ | nur $(\Delta,\gamma,\epsilon)=(2,0,2)$ |
| Gekreuzte Scheiben / (KT) aus Rest14 | Ja nach Ersatz von 10 durch m in den Dimensionen; Voraussetzungen in §2.2 hergeleitet | $15\le18$, kein Widerspruch, kein Gleichheitsrechteck |
| Gemeinsame Bildgerade aus Rest6 §§2.1–2.4 | Nicht auf dieses Profil anwendbar, weil dort $\delta=1$, $j=1$ oder 2; hier beide null | nicht benutzt |
| Allgemeine Rückkehrkopplung (KR)/(KQ) aus Rest6 bzw. (HK) | Ja; auf $B$, $b(D)$, $b(D_0)$ direkt, ohne vergrößerten Code | $d_0\ge4$ |
| (P7), Verkürzung (P-sub) | Ja für jeden Teilraum des echten Rückkehrkerns mit Dimension mindestens 2 | $d_0+5\le s=7$, Widerspruch |
| (Qshort), innere Inklusion | Ja bei $d_0>0$ | $13\le12$, Widerspruch |
| Veronese-Brücke G11/G12, Ausschluss $D_0=0$ als Reduktion | Nein als unveränderter m=10-Schluss; Gleichheit mit zehn Quadriken ist hier nicht gegeben | nicht benutzt |

**hergeleitet (Schluss).** Das Restprofil ist ausgeschlossen. Unter den gegengelesenen Familien-Eingängen bleibt bei $m=15$ keine Zerlegung der Länge 92. Mit der übernommenen Untergrenze 92 folgt $R_K(\langle4,2,15\rangle)\ge93$ für jeden Körper $K$. Mit dem bisherigen Familiensatz ergibt sich die Schwelle 15 statt 16.

**offen (Prüfpflicht).** Für eine Gegenlesung sind vor allem die folgenden Punkte zu kontrollieren:

1. Die unveränderte Reichweite der beiden Eingänge (I1)/(P7) und (HK) in der normalisierten Scheibe bei $m=15$; die Vorbeweise sind symbolisch und nicht an die ursprünglichen kleinen m gebunden.
2. Die erneute Anwendung der koordinatenweisen Verkürzung auf $b(D_0)$ (nicht auf einen beliebigen erweiterten Konduktor außerhalb des echten Eingabecodes). Die Inklusion $A b(D_0)\subseteq b(D)$ folgt direkt aus der Definition.
3. Die Zusammensetzung mit der vollständigen Restliste der Opus-Gegenlesung §9 und der allgemeinen Untergrenze $6m+2$. Der vorliegende Bericht überprüft diese beiden bereits dokumentierten Eingänge nicht unabhängig erneut.
4. Die ergänzenden Strukturschlüsse zu $M_x$ und zur dualen Hülle sind nützlich, aber für den kurzen Ausschluss in §3.2–3.3 entbehrlich. Ein Fehler dort würde diesen Ausschluss nicht berühren.

**hergeleitet (Abbruch).** Zwei Ansätze, danach Ende: duale Scheibenhülle/Kreuztest und gekoppelte innere Rückkehr. Keine Programmsuche, keine Enumeration, kein Lean-Lauf. Die Arithmetik ist vollständig ausgeschrieben. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung. Kein Statuswechsel.
