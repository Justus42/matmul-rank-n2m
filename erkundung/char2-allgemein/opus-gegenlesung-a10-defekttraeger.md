Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „A₁₀, Defektträger“ (Claude Code, Opus)

Gegenstand: `erkundung/char2-allgemein/chatgpt-a10-defekttraeger.md` (im Folgenden DT). Auftrag: `erkundung/char2-allgemein/auftrag-opus-gegenlesung-a10-defekttraeger.md`.

## 0. Urteil zuerst, je Zeile der Tabelle in DT §5

Ich habe keinen Fehler gefunden, der einen der Ausschlüsse der Tabelle kippt. Die Abbruchregel kam deshalb nicht zur Anwendung. Die Urteile sind Leserurteile im Sinn des Auftrags. Sie setzen keinen Status.

| Zeile in DT §5 | Leserurteil | Tragende Stellen |
|---|---|---|
| Nichtinzidenz mit r=4 | trägt | (D1), (D2); §1–§2 unten |
| r=5, K nicht ein kollinearer Dreierdefekt | trägt | (D2), (D3), Korollar §3.1 |
| r=5, K Dreierdefekt, k keine gemeinsame T,N-Eigenlinie | trägt | §3.2 (D5), Satz §3.3; §3–§4 unten |
| r=5, $k_D\ne0$, mindestens drei solche Stellen oder zwei gewöhnliche | trägt | §3.4; §5 unten |
| Kollinearer K mit mindestens vier Punkten und weniger als $\lvert K\rvert+2$ Trägerpunkten | trägt | (D3) |
| Nichtkollinearer K und r≤5 | trägt | (D2) mit d=3 |
| Dreierdefekt, austauschbare Linien, $L_D$ keine Rohgerade, höchstens zwei aktive Schnittpunkte | trägt, mit zwei übernommenen Eingängen und einer Kartenanmerkung | §4, (D6), AF §3.3, AF (9), (26); §6 unten |
| Derselbe Dreierdefekt, genau drei aktive Schnittpunkte | Reduktion korrekt; DT zählt sie zu Recht nicht als Ausschluss | §6 unten |
| Übrige Fünfpunktträger; r≥6; inzidente Charts | als offen ausgewiesen. Dem stimme ich zu. Die Schärfe von (D3) bei t=2 ist numerisch bestätigt (§7). | — |

Zu den vier Prüfpunkten aus DT §5: (i) trägt, (ii) trägt, (iii) trägt, (iv) trägt in der in DT angegebenen Reichweite. Die Einschränkung in (iv) hängt an AF §3.3 und betrifft nicht die Mathematik von DT selbst (§6).

## 1. Lesestand und Eingänge

**übernommen (Quelle: git).** Lesestand ist der erste Commit auf `main`, der die Auftragsdatei enthält: `69c327eb3faceb4a2572340234a99ac2e75bcd0e`. Gelesen habe ich vom späteren Kopf `49c7ea5e6f354e6403be5f8c05f1c579399d9716`. DT und die unten genannten Eingangsdateien sind zwischen beiden Commits unverändert, ebenso zwischen dem DT-Lesestand `82d2ea04` und `69c327eb` (geprüft mit `git diff`).

**übernommen (Quelle: Repo).** Diese Eingänge habe ich gelesen:
- AF = `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, §§0–3.4: (2), (6), (9), (10), (13), (17)–(27).
- U = `erkundung/char2-allgemein/chatgpt-a10-ungerade.md`, §1, §§2.1–2.3 und §3.1: (3), (5), (8), (9), (19), (20).
- CL = `erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`, §§1.2, 1.3 und 4.3. Daraus stammen die Definition von Chart F und die Begriffe „Sondergerade“ und „gewöhnlich“, also Rohgeraden durch $P_*$ und nicht durch $P_*$.

GO (`claude/chatgpt-globale-operatorstarrheit.md`) habe ich nicht geöffnet, weil die geprüften Abschnitte DT §§3–4 keinen GO-Eingang benutzen. DT §2 (Ansatz 1, statischer Rahmen) liegt außerhalb der Prüfpunkte. Ich habe ihn nicht geprüft.

**übernommen (Quelle: AF, U), nicht nachgeprüft.** Diese Eingänge übernehme ich ungeprüft:
- die Zerlegung $\mathcal V=\bigoplus_P X_P$ mit $X_P\subseteq\mathcal V_P$;
- die Blocktreue von $T$ und $N$;
- $h_\omega\ne0$ auf Ω, also $j=1$;
- die Θ-Basisbedingung;
- die binäre Identität AF (13);
- die Einpunktsperre AF (9) und ihre Folge AF (26);
- die Rekonstruktion AF §3.3 samt der dort behaupteten Profilränge.

Nachgerechnet habe ich nur, was DT daraus ableitet.

**hergeleitet.** Ein Hilfsschritt, den DT stillschweigend benutzt: $\mathcal V_P\subseteq\mathcal V$ für jeden Punkt $P$, nicht nur für Y-Punkte. Die Paarung des Relationslifts aus AF §2.2 mit $P\otimes(P\otimes h,x)$ ergibt genau $\ell_j(P)x-F_j(P)\cdot h$. Die Koszul-Syzygien annullieren $P\otimes P\otimes h$ ohnehin. Damit liegt die virtuelle Punktabbildung $v_D(P)$ aus DT §§3.2 und 4 für jedes $P\in L_D$ in $\mathcal V$, und ebenso $v\otimes\eta_h(v)$ in DT §3.4.

## 2. Prüfpunkt (i): Kontraktionsrang, DT §3.1

**hergeleitet.** Zuerst (D1). Aus $\pi_0k=0$ und $P_0=1$ folgen $\sum_K P\otimes h_P=0$ und $\sum_K x_P=0$. Der Unabhängigkeitsschluss ist richtig: Bei unabhängigen Punkten verschwinden alle $h_P$. Dann folgt $\ell_1(P)x_P=\ell_2(P)x_P=0$, also $x_P=0$ außer bei $P=P_*$, und die Summenbedingung tötet auch diesen Rest. Daraus folgen $|K|\ge3$ und, bei $|K|=3$, die Kollinearität.

**hergeleitet.** Die Trägerzerlegung folgt aus U (20): $n(P)z_{\omega,P}=s_\omega k_P$ mit $s_\omega\ne0$. Daraus ergeben sich $K\cap L_\omega=\emptyset$, $\operatorname{supp}z_\omega\setminus L_\omega=K$ und $r_\omega=k_c+t_\omega$.

**hergeleitet.** Zu den Blockprojektionen der drei Störzeilen, dem eigentlichen Prüfpunkt. Wegen der Blocktreue liegen $l_\omega=Tz_\omega$ und $n^{\rm row}_\omega=Nz_\omega$ blockweise in $X_P\subseteq\mathcal V_P$, mit Träger in $\operatorname{supp}z_\omega$. Jede Blockkomponente jeder der drei Zeilen hat also die Form $P\otimes(P\otimes h^{(j)}_P,\ast)$. Kontrahiert man den H-Faktor mit $\varphi$, $\varphi(h_\omega)=1$, so wird daraus $\varphi(h^{(j)}_P)\,P\otimes P$. Die Richtungen $h^{(j)}_P$ dürfen dabei von Zeile zu Zeile verschieden sein. Das Argument braucht nur, dass jeder Blockbeitrag ein Vielfaches desselben $P\otimes P$ ist, und das gilt für alle drei Zeilen. Die drei Bilder sind nach (D4) $a\otimes a$, $a\otimes b+b\otimes a$ und $b\otimes b$. Ich habe sie aus $q=(a\otimes h,x)$, $p=(-b\otimes h,y)$ und AF (18) neu ausgerechnet. Die Vorzeichen stimmen.

**hergeleitet.** Die Kontraktion $c_n$ des ersten Faktors annulliert die drei Bilder und jeden Beitrag $P\otimes P$ mit $P\in L_\omega$. Also liegt der K-Anteil jeder Zeile einzeln in $\ker(c_n|_{S_K})$. Der Spann der drei unabhängigen Bilder ist demnach in $\operatorname{span}\{P\otimes P:P\in L_\omega\cap\operatorname{supp}\}+\ker(c_n|_{S_K})$ enthalten. Wegen $c_n(P\otimes P)=n(P)P$ mit $n(P)\ne0$ auf K hat $c_n|_{S_K}$ den Rang d. Damit gelten $3\le t_\omega+k_c-d$, also (D2), und im kollinearen Fall $\dim S_K\le3$ mit d=2, also (D3).

**hergeleitet.** Das Korollar trägt: r=4 widerspricht d≥2. Für r=5 folgt d=2 und dann $k_c=3$, $t_\omega=2$.

## 3. Prüfpunkt (ii): binärer Ergänzungsanteil, DT §3.2

**hergeleitet.** Bei drei verschiedenen Punkten auf einer Geraden sind alle $\lambda_i\ne0$. Aus $\sum P_i\otimes h_{P_i}=0$ folgt $h_{P_i}=\lambda_ih_D$, und $h_D\ne0$ gilt mit demselben Schluss wie in (D1). Die Auswertung $G\mapsto(G(P_i))_i$ bildet die Linearformen auf dem Geradenraum injektiv auf die Ebene $\{v:\sum\lambda_iv_i=0\}$ ab. Die Werte $x_{P_i}/\lambda_i$ liegen genau dann in dieser Ebene, wenn $\sum x_{P_i}=0$. Also ist $G_D$ existent und eindeutig. Eine binäre Quadrik mit drei verschiedenen Nullstellen verschwindet, und zwar in jeder Charakteristik. Daraus folgen die Identität auf ganz $L_D$ und $L_D\mid\kappa\cdot h_D$, falls $\kappa\cdot h_D\ne0$.

**hergeleitet.** Zur Eindeutigkeit von $G'$ zu $h'$, dem Kern von Prüfpunkt (ii). $\ell_1$ und $\ell_2$ sind unabhängig und können daher nicht beide auf einem zweidimensionalen Unterraum verschwinden. Aus $F_j|_{L_D}h'=\ell_j|_{L_D}G'$ ist $G'$ deshalb durch Kürzen bestimmt. Gleichwertig und einfacher: $k'-ck$ liegt in $\ker\pi_0$, hat Träger in K und H-Anteil null, ist also null. Auf $Tk$ und $Nk$ ist das anwendbar, denn $\pi_0Tk=\pi_0Nk=0$ folgt aus der Definition von $D_{\rm op}$, und der Träger liegt wegen der Blocktreue in K.

**hergeleitet.** Zu (D5). Die Abbildung $\iota:u\otimes v\mapsto u\otimes(v\otimes h',G'(v))$ ist linear auf $V_D\otimes V_D$. Ihre Einschränkung auf die symmetrischen Tensoren setzt $v_D$ fort, ohne Division durch zwei. Bei $h'\ne0$ ist sie injektiv. $w(k')=\iota\bigl(s\sum_i\frac{\lambda_i}{n(P_i)}P_i\otimes P_i\bigr)$, und $\pi_nw(k')=s\,\pi_0k'=0$. Der Kern von $c_n$ auf dem binären symmetrischen Quadrat ist $F\,Q\otimes Q$. Damit gilt (D5), und zwar einschließlich des Ergänzungsanteils, weil $\iota$ den ganzen Vektor festlegt. Der Koeffizient $\mu$ ist ungleich null; die symbolische Rechnung in §7 ergibt ihn explizit.

## 4. Prüfpunkt (iii): Q-Koeffizientenvergleich, DT §3.3

**hergeleitet.** Der Träger ist $K\cup\{U,V\}$ mit $U,V\in L_\omega$. Nach (D5) ist der K-Anteil jeder der drei Zeilen gleich $\mu_{k'}\,Q\otimes(Q\otimes h_{k'},G_{k'}(Q))$ für $k'=k,Tk,Nk$. Alle Terme der drei H-Gleichungen liegen in $\mathrm{Sym}^2(L_\omega)\otimes H_c$, denn $Q\in L_\omega$. Für $Q\in\{U,V\}$ hätten die drei Bilder höchstens Dimension 2, ein Widerspruch. Also bilden $Q\otimes Q$, $U\otimes U$ und $V\otimes V$ eine Basis. Das Koordinatenfunktional $\psi$ zu $Q\otimes Q$ liefert:
- $\psi(a\otimes a)h_\omega=\mu_kh_D$ mit $\mu_k\ne0$, also $Fh_\omega=Fh_D$;
- $\psi(a\otimes b+b\otimes a)h_\omega=\mu_{Tk}h_{Tk}$, also $h_{Tk}\in Fh_D$;
- entsprechend $h_{Nk}\in Fh_D$.

Mit §3 folgt $Tk,Nk\in Fk$. Der Satz trägt.

**hergeleitet.** Der Zusatz in DT §3.3 trägt ebenfalls. Ein eindimensionaler Defektblock genügt für die Eigenlinie: $T$ ist dort skalar, also $h_{Tk}=\tau h_D$. Auch die Eigenwertbemerkung stimmt. Die Einschränkung der diagonalisierbaren Begleitmatrix auf den invarianten Raum $(Fk_P)^2$ ist diagonalisierbar. Eine 2×2-Begleitmatrix ist zyklisch und deshalb nur bei verschiedenen Nullstellen diagonalisierbar. Diese Bemerkung trägt keinen Tabellenausschluss.

## 5. DT §3.4: Kubikbudget (Tabellenzeile 4)

**hergeleitet.** Aus AF (13) folgt $\kappa\cdot h_\omega|_{L_\omega}=\ell_2\ell_1G-\ell_1\ell_2G=0$. Alle Fünfpunktstellen haben $h_\omega\in Fh_D$. Ihre Rohgeraden sind von $L_D$ verschieden, weil $K\subset L_D$ und $K\cap L_\omega=\emptyset$. Bei $k_D\ne0$ gibt es deshalb höchstens zwei verschiedene Rohgeraden.

**hergeleitet.** Das Lemma „eine H-Richtung je Gerade, höchstens eine Stelle“ trägt. Setze $G(a)=x$ und $G(b)=-y$. Dann gilt $G(sa+tb)=sx-ty$, und damit $q=\eta_h(a)$ und $p=-\eta_h(b)$. Wegen §1 liegt $v\otimes\eta_h(v)$ in $\mathcal V$. Die Bilinearform $(v,w)\mapsto[v\otimes\eta_h(w)]$ ist also alternierend und auf dem zweidimensionalen Raum ein Vielfaches der Determinante. Zwei Stellen mit gleicher Gerade und proportionalem h hätten proportionale Klassen $[b\otimes q]$, entgegen der Θ-Basis.

**hergeleitet.** Zu „höchstens eine gewöhnliche“. $k_D(P_*)=0$ gilt immer. Ist $L_D$ gewöhnlich, so kann $k_D$ nicht das Produkt dreier gewöhnlicher Faktoren sein. Ist $L_D$ eine Sondergerade, so folgt $F_i(P_*)h_D=0$, also Ordnung ≥2 bei $P_*$. Das Produkt $L_D\cdot L_1\cdot L_2$ mit gewöhnlichen $L_1,L_2$ hätte dort aber Ordnung 1. Die Zeile trägt in der angegebenen Form mit der Voraussetzung $k_D\ne0$.

## 6. Prüfpunkt (iv): Austausch und Einpunkt-Sperre, DT §4 (Tabellenzeilen 7 und 8)

**hergeleitet.** Austauschlemma. Bei eindimensionalen Defektblöcken ist $T$ auf $C_D$ skalar, nach §4 oben angewandt auf jeden der drei Blöcke. Weil $k_{P_i}=\lambda_iv_D(P_i)$ gilt, ist $\iota(\mathrm{Sym}^2V_D)=C_D$. Je drei verschiedene Punkte $Q_j\in L_D$ liefern eine Basis $v_D(Q_j)$, die in $\mathcal V_{Q_j}$ liegt (§1) und von $T$ und $N$ erhalten wird. Ein mit einem Komplementblock verschmolzener Block ist direkt, weil $C_D\cap C_{\rm rest}=0$. Er ist invariant, und seine Begleitmatrix ist eine Blocksumme zweier diagonalisierbarer Matrizen. Damit sind die Daten von AF §3.3, Punkte 1 bis 3, erfüllt. Ω-Daten, $\mathcal V$, $T$ und $N$ bleiben unverändert. Zur Klammerbemerkung „gemeinsames invariantes Komplement genügt“: Auch sie trägt. Die k-Linien sind dann je Block invariant, und die Skalare stimmen wegen §3 überein: aus $h_{Tk}\lambda_i=\tau_i\lambda_ih_D$ folgt $\tau_i=\tau$.

**hergeleitet.** Zu (D6). Bei inzidenten Stellen gilt $n(P)z_{\omega,P}=0$, bei nichtinzidenten ist der Anteil außerhalb von $L_\omega$ genau $w(k)\in C_D$. Die Restprojektion jedes $z_\omega$ liegt also auf $L_\omega$, und $\pi_n$ annulliert sie. Wegen $\pi_nz_\omega=n(a)q=0$ folgt $\pi_nc_\omega=0$. Auf $C_D$ ist $\pi_n\circ\iota=(\mathrm{id}\otimes\eta_{h_D})\circ c_n$ mit injektivem $\eta_{h_D}$, und der Kern ist $F\,Q\otimes Q$. (D6) trägt, auch für inzidente Stellen.

**hergeleitet.** Zu $|\mathcal Q|\ge3$. Es gelte $|\mathcal Q|\le2$. Wähle $R\in L_D$ außerhalb von $\mathcal Q$, verschieden von allen Komplementpunkten und von allen a-Punkten auf Ω; das sind nur endlich viele Ausschlusspunkte. Nach (D6) verschwinden alle Ω-Projektionen auf den neuen Block $Fv_D(R)$. Das Funktional, das auf $v_D(R)$ nicht null ist und sonst überall null, liefert im ausgetauschten Verfahren einen Vektor in $S$. Er ist auf Ω null, auf Y nur in der Faser $R$ getragen und nicht null, denn die Y-z des R-Blocks spannen $Fv_D(R)$. Das widerspricht AF (9) beziehungsweise (26) für das ausgetauschte Verfahren. Im ursprünglichen Verfahren allein ergäbe dasselbe Funktional nur einen Vektor mit Träger auf den drei Fasern $P_1,P_2,P_3$, und dagegen hilft (9) nicht. Der Austausch ist also wirklich nötig. DT benutzt ihn richtig.

**übernommen (Quelle: AF §3.3), nicht nachgeprüft.** Der Widerspruch braucht AF (9) im *ausgetauschten* Verfahren. (9) beruht auf AF (6), und (6) beruht auf den Dimensionen AF (2). Dass das rekonstruierte Verfahren diese Profilränge hat, behauptet AF §3.3 im letzten Absatz; ich habe es nicht nachgeprüft. Die Relationsmatrix $\mathscr R$ ist dieselbe. Damit gilt auch die rationale Spaltenunabhängigkeit aus AF §1.3 weiter.

**offen (Anmerkung, kein Fehler).** Ein aktiver Schnittpunkt $Q\in\mathcal Q$ kann in der Karte $X_0$ im Unendlichen liegen. Die Normierung $P_0=1$ aus AF §3.2 ist dann für den neuen Y-Punkt nicht erfüllbar. DT erledigt das mit einem Satz („nach Körpererweiterung … endlich normiert“). Gemeint sein muss ein Kartenwechsel *vor* dem Austausch: eine generische Linearform, die an den endlich vielen beteiligten Punkten nicht verschwindet, wie in U §2.1. Das ist zulässig, weil $L_\omega$, $L_D$, $\mathcal Q$ und die Faseraussage (9) kartenunabhängig sind. Ausgeschrieben ist es in DT nicht. Ebenso kann ein $Q\in\mathcal Q$ mit einem Ω-a-Punkt zusammenfallen. Für den Widerspruch ist das unerheblich, weil nur die Faser von $R$ gebraucht wird und $R$ frei gewählt ist. DT sagt das sinngemäß.

**hergeleitet.** Zu $|\mathcal Q|=3$ (Zeile 8). Nach dem Austausch liegen alle C-Anteile an $L_D\cap L_\omega\in L_\omega$, also gilt überall $A_{n_\omega}z_\omega=0$. $D_{\rm op}$ bleibt eindimensional. Es ist eine Reduktion, kein Ausschluss, und DT zählt sie auch so.

**hergeleitet.** Zum bedingten weiteren Ausschluss in DT §4, der kein eigener Tabelleneintrag ist. Ist $c_\omega=0$, so tragen höchstens zwei Punktquadrate die drei Bilder, ein Widerspruch. Ist $c_\omega\ne0$, so folgt wie in §3.3 $h_\omega\in Fh_D$. Der $C_D$-Anteil von $l_\omega$ und $n^{\rm row}_\omega$ liegt mit demselben $\pi_n$-Schluss ebenfalls in $Fv_D(Q)$. Drei verschiedene Schnittpunkte ergeben drei verschiedene Rohgeraden, zusammen mit $L_D$ also vier Faktoren der Kubik $k_D\ne0$. Der Schluss trägt. Die Zusatzbedingung „kein Restanteil am Schnittpunkt“ wird gebraucht, wie DT sagt.

## 7. Kontrollrechnung

**hergeleitet (Rechnung, Python/sympy, ein Block, Laufzeit unter einer Minute).** Die Skripte sind nicht abgelegt, weil nur diese Datei geliefert wird. Inhalt:
1. Symbolisch, mit Punkten $P_i=(1,t_i)$ auf der Geraden und Normale $(n_0,n_1)$: $\sum_i\frac{\lambda_i}{n(P_i)}P_iP_i^{T}=\mu\,QQ^{T}$ mit $\mu=-\frac{(t_1-t_2)(t_1-t_3)(t_2-t_3)}{\prod_i(n_0+n_1t_i)}\ne0$. Der Kern von $c_n$ auf dem binären Quadrat ist genau $F\,Q\otimes Q$.
2. Zufallsbeispiel über ℚ. Konstruiert sind Quadriken $F_1,F_2$ mit der binären Identität auf $L_D$ für vorgegebene $h_D,G_D$, mit $\ell_i=X_i$. Dazu drei Defektpunkte und eine zufällige Normale. Ergebnis: der volle Vektor $w(k)$ mit H- *und* Ergänzungsanteil ist proportional zu $v_D(Q)$. Das bestätigt (D5) einschließlich Prüfpunkt (ii).
3. Zufallsbeispiel zu (D3) mit kollinearem Dreier-K, Kerndimension 1. Bei $t_\omega=1$ sind die drei Bilder nicht darstellbar, bei $t_\omega=2$ schon. Die Schranke ist also scharf, und die offene Fünfpunktzeile ist nicht schon aus Rangsgründen leer.

Die Rechnungen sind Plausibilitätskontrollen, keine Beweise. Die Beweise stehen in §§2–6.

## 8. Offenlegung

**offen.** Diese Gegenlesung hat keine weiteren Lücken. Die übernommenen AF- und U-Eingänge (§1) sind hier nicht gegengelesen. Tabellenzeile 7 hängt zusätzlich an der Profilaussage von AF §3.3 für das ausgetauschte Verfahren. Mir wurden keine Prüfurteile oder Zwischenstände eingeblendet. Ich habe weder ein Fremdmodell angefragt noch Dateien außer dieser geändert.
