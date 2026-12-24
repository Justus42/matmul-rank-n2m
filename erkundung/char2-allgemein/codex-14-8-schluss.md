Außerhalb der Stufen, ungeprüft, kein Status.

# codex-14-8-schluss · Zusatzblöcke und Ausgaberelationen

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| $(2,2,2)$ offen | hergeleitet und nachgerechnet | Im Sechserraum bleiben gemeinsame Block- und Ausgabedaten. Im Siebenerraum fallen die Masken mit drei unabhängigen Rang-eins-Richtungen. |
| $(2,2,1)$ offen | hergeleitet und nachgerechnet | Im Sechserraum bleiben gemeinsame Block- und Ausgabedaten. Im Siebenerraum gilt zusätzlich $c=3$. Die Masken mit drei unabhängigen Rang-eins-Richtungen fallen. |
| Zwei lineare Zeilen bestimmen $H$ im Siebenerraum | hergeleitet | Beide Tupel mit $K_0=0$ und $\dim K_1\le 3$. |
| Die 1312 Sättigungsmasken mit drei unabhängigen Rang-eins-Richtungen sind ausgeschlossen | übernommen für die Maskenzahl, hergeleitet und nachgerechnet für den Ausschluss | $h=\dim V_{\rm sat}=7$ unter den unten genannten Eingängen. |

**Übernommen.** Lesestand ist der erste Commit auf der Hauptlinie von main mit der Auftragsdatei, dccb08477b3b145528d869912223eea22a87657d, Merge von #2032. Die Arbeiten betreffen Profil 14.8 eines hypothetischen 69ers für $\langle3,2,14\rangle$ über $\mathbf F_2$. [Lesestand](https://github.com/Justus42/matmul-rank-n2m/commit/dccb08477b3b145528d869912223eea22a87657d)

**Hergeleitet.** Ich begann mit $u=2$. Die Blockbilanz lässt dort zwei Zusatzblöcke zu, bei $u=1$ drei. Damit ist der Blocktest des vorherigen Auftrags bei $u=2$ direkter erweiterbar. Für beide Tupel liefen der gemeinsame Sechserlift, eine lokale Pfadrechnung und der projizierte Siebenerlift.

## 1. Eingänge

**Übernommen.** Aus «chatgpt-14-8-bueschel.md» samt Gegenlesung #2016 stammen $n=5$, der gemeinsame Zeilenrang $k_H=14$ und die einzige H-Zeilenrelation $R$ vom Rang drei generisch und bei der nichtbinären Farbe $\omega\in\mathbf F_4$. Die $3c$ Zeilen der konstanten Abbildungen $H_0$ sind unabhängig. Der rohe Frobenius-Relationslift stammt aus «chatgpt-bueschel-14-7.md» §2 und wird mit der hier gültigen H-Zeilenrelation verwendet. Die Koeffizienten von $\xi$ liegen in $U_r=\ker C_\Omega$, und $\xi\ne0$.

**Übernommen.** Aus «chatgpt-14-8-d-vier.md» §§1–3 und §8 stammen $K_0=0$, $j(U)=0$, $\dim K_1\le3$, $6\le h\le7$, die Sättigungsliste und die 47 linearen Sechsertafeln mit dem Vorfilter auf 27 Tafeln bei $u=1$. Der Sechserraum hat $c=4$ und einen linearen beweglichen Generator. Der Siebenerraum hat $3\le c\le4$. Aus «chatgpt-14-8-d-vier-rest.md» §§1 und 3 stammen die gemeinsame Ausgabequotientierung, die Blockformen und die Rang-eins-Daten der Siebenermasken. Aus «chatgpt-14-8-u-zwei.md» §3 stammen die rohe Normalendecodierung und die Koeffizientenform des Frobeniuspreises. Für beide D=4-Berichte lag am Lesestand keine Gegenlesung vor. Für die Sättigungsliste und das vorgelagerte Sechserregister stützt sich die Rechnung auf die vorhandenen Register am Lesestand.

**Übernommen.** Mit $V=V_H$, $A=\mathbf F_2^3$, $X=\mathbf F_2^{14}$, $\ell_t(z)=A_tz$, $\rho_t(z)=B_t^\top J_2z$ und $K=\ker[C_t]_t$ sei
$$
W_{G,t}(z)=\ell_t(z)\times G\rho_t(z).
$$
Es gilt $W(V)\subset P_1(z)K_1$. Die Koeffizienten jedes $T\in K_1$ liegen komponentenweise in $K$. Auf $Y$ gilt $\ell_t(z)=p_t\kappa_t(z)$, und $T_t(z)$ ist durch $\kappa_t(z)$ teilbar. Die Beschränkung $T\mapsto(T_t/\kappa_t)_{t\in Y}$ hat Kern $P_1(z)K_0$. Auf $\Omega$ gilt $\operatorname{rk} A_t=2$. Die Graphpaare haben reinen Fehler null. Beim geraden Dreier sind die drei durch ihre $\kappa_t$ dividierten Fehler gleich. Die 23 reinen τ-Richtungen sind unabhängig. Für Graphpaare $P$, Dreier $C_3$ und Einzelblöcke $S_1$ gilt $P+C_3=23$, $C_3+S_1=4-u$. Die Y-Pfaddimension ist $27-u$, die Ω-Ausgabedimension 19.

## 2. Zwei rohe Kanäle im Siebenerraum

**Hergeleitet.** Schreibe $W_G=z_0T_{G,0}+z_1T_{G,1}$ mit $T_{G,i}\in K_1$. Kürze auf $Y$ die $\kappa_t$ und lasse je Block nur einen Vertreter stehen. Auf Graphpaaren sind beide Koeffizienten null, auf einem Dreier bestimmt der Vertreter alle drei Werte. Sei $D$ der feste binäre Spann der beiden Koeffizientenvektoren der so gekürzten $W_{G,Y}$ für alle $G\in V$. Wegen $K_0=0$ ist die rohe Hebung $D\to K_1$ eindeutig. Insbesondere $d_Y=\dim D\le3$. In einer Basis von $D$ ergibt sich eine lineare homogene Matrix $L(z)$ mit $d_Y$ Zeilen auf $V$. Die auf $Y$ gekürzten Zeilen erkennen $H(v)$ vollständig. Denn die Auswertung der gehobenen $T$-Basis bei $v$ bleibt auf $Y$ injektiv, da alle $\kappa_t(v)\ne0$. Das gilt auch bei $\omega$. Für $h=7$ hat $L$ daher Rang zwei generisch und bei $\omega$.

**Hergeleitet.** Angenommen $d_Y=3$. Die drei Zeilen sind über $\mathbf F_2$ als Polynomzeilen unabhängig, weil die Koeffizientenspalten $D$ aufspannen. Das Kreuzprodukt zweier rational unabhängiger Spalten von $L$ liefert eine homogene linke Relation vom Grad zwei. Nach Kürzung ihres ggT bleibt eine primitive Relation. Grad null würde die binäre Unabhängigkeit verletzen. Bei Grad eins kann ein konstanter Zeilenwechsel die Relation zu $(z_0,z_1,0)$ machen. Dann sind die ersten beiden Zeilen $z_1r,z_0r$ mit $r\ne0$ konstant. Also liegt $H(v)$ in der festen Hyperebene $\ker r$ von $V$, im Widerspruch zur Minimalität von $V$.

**Hergeleitet.** Bei Grad zwei spannen die drei Einträge der primitiven Relation mindestens zwei Dimensionen auf. Bei Dimension zwei lassen sich zwei teilerfremde Quadriken und ein Nulleintrag wählen. Die zugehörigen beiden linearen Zeilen müssten null sein. Bei Dimension drei wird die Relation $(z_0^2,z_0z_1,z_1^2)$. Koeffizientenvergleich ergibt für die Zeilen $z_1r,z_0r+z_1s,z_0s$ mit konstanten $r,s$. Der generische Kern liegt in $\ker r\cap\ker s$, wieder im Widerspruch zur Minimalität von $V$. Somit $d_Y=2$ und
$$
W_G=L_1(G;z)T_1(z)+L_2(G;z)T_2(z),
\qquad H(v)=\ker\big(L_1(v),L_2(v)\big).
$$

**Hergeleitet.** Der Koeffizientenoperator $(L_0,L_1)$, mit $L(z)=z_0L_0+z_1L_1$, bildet $V/H_0$ injektiv nach $(\mathbf F_2^2)^2$ ab. Bei $c=3$ ist er ein Isomorphismus und die zwei beweglichen Generatoren können linear gewählt werden. Bei $c=4$ ist sein Bild eine Hyperebene. Schreibe ihre Gleichung als $f(a)+g(b)=0$. Die bewegliche Gerade besteht bei $v$ aus Paaren $(a,b)=(v_1w,v_0w)$ mit $(v_1 f+v_0g)(w)=0$. Sind $f,g$ abhängig, bewegt sich $w$ auf einer festen Geraden, sodass der Koeffizientenspann höchstens sechs ist. Bei $h=7,c=4$ sind sie daher unabhängig und die bewegliche Gerade hat einen quadratischen primitiven Erzeuger.

**Hergeleitet.** Für $u=1$ ist $c=4$ im Siebenerraum ausgeschlossen. Bei einer festen Frobenius-Geraden wähle den binären Erzeuger $\xi$. Der rohe Relationslift $M_j(v)=\sum_{t\in\Omega}\xi_t\ell_t(v)(C_t)_{j,*}$ liefert homogene lineare Transporter. Ihre nichttriviale Spurrelation kann wegen der unabhängigen konstanten Zeilen nicht ganz in $H_0$ liegen. Bei $c=4$ müsste somit ein linearer $M_j$ die bewegliche Quotientengerade erzeugen. Ihre Koeffizienten hätten Spann höchstens zwei in $V/H_0$, dessen Dimension drei ist. Derselbe Schluss gilt bei $u=2$, falls die Frobenius-Gerade fest ist.

## 3. Gemeinsames Ausgabekriterium und der Syzygientest

**Hergeleitet.** Quotientiere den Produktraum nach einer Hülle $Y'$, die alle tatsächlichen Y-Produkte enthält. Schreibe den Produktrest in Zielkoordinaten $s_t$ und Komplementkoordinaten. Hänge alle zusätzlich berechneten skalaren Rohrelationen an dieselbe Schlüsselzeile $z_t$ an. Jede Schlüsselspalte muss in $U_r$ liegen. Ein wirklicher Ω-Satz erfüllt in diesem Quotienten
$$
k=\dim\langle z_t\rangle\le u,\qquad
\dim\langle(s_t,z_t)\rangle = r_\tau+k .
$$
Hier ist $r_\tau$ die Dimension des Zielbildes modulo $Y'$. Denn die Zeilenkombinationen aus der Ausgabe annihilieren den Schlüssel und erzeugen das ganze Zielbild. Ein erzeugter Schlüsselraum hat eine Basis aus Kandidatenschlüsseln. Der Test lässt zu jedem solchen Raum alle Produkte mit Schlüssel darin zu.

**Hergeleitet.** Für eine vorgegebene Basis des Schlüssels sei $i_t\in\mathbf F_2^k$ ihr Koordinatenvektor an Stelle $t$. Die Matrix mit Zeilen $i_t\otimes\ell_t(v)$ muss Rang $3k$ über $\mathbf F_2(v_1/v_0)$ haben. Ein Kernvektor liefert eine nichtnullige vektorielle Syzygie in $U_r^3$ und nach Rahmenskalierung in $U^3$. Nichtnulligkeit folgt aus dem tatsächlichen Spann der Schlüsselwerte. Das widerspricht $j(U)=0$. Der Test verwendet alle zugelassenen Kandidatenzeilen. Rangmangel dort schließt auch jede Teilmenge aus, deren Schlüssel den gewählten Raum aufspannen. Zusätzlich werden sichtbare Relationen mit Träger an nur einem Normalenpunkt anhand des übernommenen Verbots aus «chatgpt-14-8-d-vier.md» §3.1 verworfen.

**Nachgerechnet.** Die Matrixeinträge sind linear in $v_1/v_0$, und $3k\le6$. Der Rangtest für vollen Spaltenrang wertet daher bei einer Nullstelle des irreduziblen Polynoms $z^7+z+1$ aus. Ein nichtnulliger maximaler Minor hat Grad höchstens sechs und bleibt dort nichtnullig. Die Rechenprogramme verwenden dafür binäre Polynomreduktion und Gaußelimination.

## 4. Sechserraum mit konkreten Blockkosets

**Hergeleitet.** In jeder übernommenen Sechsertafel $X=\operatorname{ann}(T)\subset\mathbf F_2^{18}$ löst «linear.py» die Produktbedingungen direkt durch Koeffizientenvergleich. Für $G_0,G_1$ gilt $W_{G_0}=z_1T_*$, $W_{G_1}=z_0T_*$. Auf einem Zusatzblock am Punkt $p$ mit $\rho(z)=xz_0+yz_1$ ist der rohe Wert nach Kürzen von $\kappa$ gleich $d=p\times G_1x=p\times G_0y$. Die Kernfaser für $d=0$ besteht aus zwei frei wählbaren rechten Werten in $W_p^*=\{x:Gx\parallel p\text{ für alle }G\in V\}$. Daher genügt je $d\ne0$ ein rechtes Paar modulo $W_p^*\times W_p^*$. Für jeden Einzelblock werden alle drei $\kappa$ erzeugt. Ein Dreier bringt die beiden Kosets zu $z_0,z_1$, wenn sein reiner Vektor in $W_p^*$ gewählt werden kann. Seine dritte Klasse ist ihre Summe. Die volle reine Hülle absorbiert die reinen Verschiebungen. Der Test zählt Mengen verschiedener sichtbarer Blockdaten. Reine oder wiederholte Daten dürfen freie Blockplätze belegen, weil sie den Quotienten und den Fehlerrest nicht ändern.

**Hergeleitet.** In der gemeinsamen Schlüsselzeile liegen der Produktrest, der Normalenrest gegen eine Zielsektion, die Koeffizienten des rohen $\xi$-Polynoms und der $T_*$-Rest modulo den gewählten Y-Fehlerwerten. Das $\xi$-Polynom wird aus den vier komplementären Minoren des beweglichen Teils der Relationentafel bestimmt. Der Zieltest verwendet den wirklichen Zielrang des vergrößerten Quotienten. Bei 24 reinen Potentialrichtungen darf er deshalb 18 statt 19 sein.

**Hergeleitet.** Für den anschließenden Punktpreis wird am Punkt $p$ nach den vollen reinen Pfaden und den gewählten Zusatzpfaden an den anderen Punkten quotientiert. Für die wirklichen Ω-Kandidaten ist der gemeinsame Rang der lokalen Pfade und der sichtbaren Schlüssel höchstens $h_p+u$, da auch die übrigen Ausgaberelationen in $U_r$ liegen können. Dabei gilt
$$
\sum_p h_p=27-u,\qquad
h_p\le \dim W_p^*+b_p+\text{freie Blöcke an }p,
$$
mit $b_p$ der Zahl gewählter Zusatzblöcke am Punkt. Der Prüfer zählt die von Kandidaten erzeugten lokalen Unterräume nach Dimension. Eine notwendige Untergrenze kommt aus den erzwungenen Kandidatengruppen und aus dem Rang des Ziels samt Schlüssel auf dem Kern der lokalen Projektion. Sind mehr als 40 lokale Gruppen vorhanden und reicht der erzwungene Raum noch nicht, wird die Suche begrenzt. Dasselbe gilt bei mehr als 200 Zuständen einer nächsten Ebene. Dann wird nur die erreichte Untergrenze verwendet. Die Preisrechnung erlaubt verschiedene lokale Kandidatenmengen an verschiedenen Punkten.

**Nachgerechnet.** Die Referenz «ref/linear.txt» nennt für jede Tafel den Zielrang, die Zahl der Blocksätze, die Schlüsselräume vor und nach dem generischen Syzygientest und die wirksamen Punktpreise.

| $u$ | Tafeln am Eingang | Blocksätze am Eingang | nach Ausgabelift und Syzygientest | nach Punktpreis | Tafeln am Ende |
|---:|---:|---:|---:|---:|---:|
| 2 | 47 | 7532 | 117 | 114 | 12 |
| 1 | 27 | 25916 | 1352 | 1263 | 27 |

**Nachgerechnet.** Der generische Syzygientest entfernt im Sechserregister keinen der 138 beziehungsweise 1352 Schlüsselräume, die seinen Eingang erreichen. In der Punktrechnung greifen die Suchgrenzen bei 113 beziehungsweise 1287 getesteten Schlüsselräumen für $u=2$ beziehungsweise $u=1$. Ihre Untergrenzen gehen in die Preistabelle ein.

## 5. Projektion des Siebenerraums auf Rang-eins-Abbildungen

**Übernommen.** Für $\dim V_{\rm sat}=7$ gibt es die Klassen mit zwei unabhängigen Rang-eins-Abbildungen am selben Punkt oder an zwei verschiedenen Punkten sowie die 1312 Masken mit drei unabhängigen Außenpunkten und drei unabhängigen Rechtsformen. Für $\dim V_{\rm sat}=8$ liefert die gemeinsame Rechtsform $\phi$ mindestens zwei unabhängige Außenvektoren in $V\cap(A\otimes\phi)$. Diese vier rechten Schnitte verwendet «projected.py».

**Hergeleitet.** Im Zweierschnitt trifft der Spann der Rang-eins-Abbildungen $H(v)$ und $H(\omega)$ trivial, denn jeder Nichtnulloperator darin hat Rang höchstens zwei. Ein solcher Operator in $H$ hätte eine Rang-eins-Zeilenrelation geliefert. Im Dreierschnitt ist der Schnitt eine Gerade mit drei nichtnulligen Koordinaten. Auch dort hat jeder Vektor mit einer Nullkoordinate Rang höchstens zwei. Somit hat die zweizeilige Polynomtafel aus §2 auf jedem Schnitt Rang zwei bei $\omega$. Im Dreierschnitt müssen alle Zweierminoren bei $\omega$ von null verschieden sein.

**Hergeleitet.** Der Generator zählt die binären Zweiräume in $D_{\rm Schnitt}^*\otimes P_1$ bis auf gemeinsamen inneren $\mathrm{GL}_2(\mathbf F_2)$-Wechsel. Für jede Tafel zählt er die auf den Schnitt projizierten rechten Paare eines Zusatzblocks an allen sieben Punkten modulo der maximalen projizierten reinen Hülle. Er lässt zu jedem Paar die drei Einzelblockarten und den Dreier zu. Die beiden Zeilen der Tafel bestimmen die projizierten $\Omega$-Produkte über $W_G=L_1(G)T_1+L_2(G)T_2$. Pro linker Rang-zwei-Matrix gibt es acht Möglichkeiten für jedes $T_{i,t}$, weil $\ell_t\cdot T_{i,t}=0$ drei unabhängige lineare Bedingungen auf sechs Bits ergibt. Wegen des rationalen Rangs zwei ist die Abbildung von diesen beiden rohen Werten auf die produzierten Fehler injektiv. Der Ausgabetest verwendet das projizierte Brent-Ziel und den gemeinsamen Schlüssel aus Produktkomplement und den beiden rohen $T_i$ modulo den gewählten Y-Werten. Ein Block, der im Schnitt rein erscheint, ist in der reinen Hülle enthalten. Wiederholte sichtbare Daten ändern den Test nicht.

**Nachgerechnet.** Die Zahlen sind zulässige verschiedene Blocksätze des jeweiligen projizierten Modells. Der Ausgangsfilter verlangt, dass die sichtbaren Y-Profile beide Zeilen tatsächlich sehen. Innerer Basiswechsel ist berücksichtigt. Weitere äußere Äquivalenzen bleiben möglich.

| Rechter Schnitt | $u=2$, vor → nach | $u=1$, vor → nach |
|---|---:|---:|
| Gemeinsame Rechtsform aus $\dim V_{\rm sat}=8$ | 424 → 24 | 3832 → 81 |
| Zwei Rechtsformen am selben Punkt | 12096 → 1242 | 387072 → 11772 |
| Zwei Rechtsformen an verschiedenen Punkten | 4352 → 808 | 108400 → 10491 |
| Drei unabhängige Rang-eins-Richtungen | 962 → 0 | 4998 → 0 |

**Hergeleitet und nachgerechnet.** Die letzte Zeile schließt alle 1312 übernommenen Masken der Dreierklasse für beide Tupel aus. Jede dieser Masken führt im rechten Schnitt zu einer der getesteten Tafeln und zu einem der getesteten Blocksätze. Die Tabelle lässt drei projizierte Klassen offen.

## 6. Hängestellen und Reproduktion

**Hergeleitet.** Für $u=2$ bleibt bei $h=6$ die simultane Wahl der Pfadspannen an den sieben Punkten und des gemeinsamen Ω-Satzes. Die lokale Dimensionsbedingung allein kann verschiedene Ω-Kandidatenmengen verwenden. Bei $h=7$ müssen die verbleibenden projizierten Zweizeilentafeln zu den beiden Zeilen auf allen sieben Generatoren gehoben werden. Dabei müssen die 19 ursprünglichen Zielrichtungen, die Normalendaten und $\xi$ im selben zweidimensionalen $U_r$ realisiert werden. Für $c=4$ muss die Frobenius-Gerade beweglich sein.

**Hergeleitet.** Für $u=1$ liegt die Hängestelle im Sechserraum bei der gemeinsamen Pfadwahl mit drei Zusatzblöcken und der tatsächlichen einen Ausgaberelation. Bei $h=7$ sind nach §2 nur die zwei linear beweglichen Richtungen neben drei Konstanten zulässig. Die verbleibenden Projektionen müssen zu einem vollständigen Büschel dieser Art ergänzt werden. Dann ist dieselbe feste binäre Frobenius-Gerade zusammen mit den unprojizierten Pfaden und Ausgaben zu realisieren. Damit bleibt die gemeinsame Realisierung für beide Tupel offen.

**Nachgerechnet.** «data/h6-orbits.tsv» ist zeichengleich mit «chatgpt-14-8-d-vier/register/h6-u1-punktpreis.tsv» am Lesestand. SHA-256 032cd30a8e372e6598a875a59e5b1987083441f160e6ed41b9de76f19f2acf05. Alle Programme des Ordners laufen eigenständig mit Python und einem C++17-Compiler. «run.sh» vergleicht beide Ausgaben mit «ref/». Reproduktionslauf mit «PYTHONSAFEPATH=1 sh run.sh», Rückgabecode 0. Laufzeit 3 min 28,7 s. Die Rechenblöcke blieben unter 30 Minuten.
