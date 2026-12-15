Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung Q1: Satz B bei ⟨4,2,5⟩

**Urteil: trägt.**

**[hergeleitet]** Q1 schließt bei Länge 31 die Profile 5-4b und 5-7 mit $\dim D=1$ über jedem Körper aus. Satz B (§7.2 der geschlossenen 425-Beweisfassung) ist damit vollständig entbehrlich: Sein zweiter Anwendungsfall 5-6b mit $\dim D=1$ wird unabhängig durch den bereits vorhandenen Satz C ausgeschlossen. Q1 allein behandelt diesen zweiten Fall nicht. Keine mathematische Reparatur von Q1 erforderlich; die Abbruchregel wird nicht ausgelöst.

## 1. Lesestand und Eingänge

**[übernommen (Quelle: GitHub, main)]** Repo `Justus42/matmul-rank-n2m`, lesend am 15.12.2026. Aufgelöster Main-Commit: [`3d71c1be859851fbbfdc6421691f5f6ff9f7816f`](https://github.com/Justus42/matmul-rank-n2m/commit/3d71c1be859851fbbfdc6421691f5f6ff9f7816f). Alle nachstehenden Dateien wurden an diesem fixierten Commit gelesen, nicht an wechselnden Branch-Ständen:

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/3d71c1be859851fbbfdc6421691f5f6ff9f7816f/erkundung/n2n/auftrag-chatgpt-gegenlesung-q1-425.md), Blob `b9e715f792f8df39a81e097d3c22d67fad4c4671`.
- [Opus-Bestandsaufnahme](https://github.com/Justus42/matmul-rank-n2m/blob/3d71c1be859851fbbfdc6421691f5f6ff9f7816f/erkundung/n2n/opus-bestandsaufnahme-lean-425.md#L165-L185), §2.4 (Q1), Blob `370ba30790ea7458d5d008324e22b578b4af4bbd`.
- [Geschlossene 425-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/3d71c1be859851fbbfdc6421691f5f6ff9f7816f/erkundung/chatgpt-425-geschlossene-beweisfassung.md), §§2–3, 7 sowie Fallbilanz §8, Blob `54db187a7918c9e9687abadb7b7c56429e03b42c`.
- [n4-Beweisfassung](https://github.com/Justus42/matmul-rank-n2m/blob/3d71c1be859851fbbfdc6421691f5f6ff9f7816f/erkundung/n2n/chatgpt-n4-beweisfassung.md), §§2–3 (ergänzend §6.1 zum Vergleich), Blob `e8e96827214fd00be3abf983934231fcebbe6e37`.

**[übernommen (Quelle: 425-Fassung §§2–3; n4-Fassung §§2.1–2.2)]** Sei $K$ beliebig, und es existiere hypothetisch eine Zerlegung mit $r=31$. Arbeite über $F=K(z)$ mit $z$ transzendent. Die Normalform liefert $X=F^4$, $Y=F^5$, $\Psi(x,y)=a(x)\odot b(y)$, $W:F^{31}\to F^{4\times5}$, $u=a(x_0)$ koordinatenweise invertierbar, $J=\Psi(x_0,Y)$ und $Q=\ker W/J$. Es gilt $\dim J=5$, $\dim\ker W=11$, $\dim Q=6$. Für eine Basis $(x_0,x_1,x_2,x_3)$ seien $F_i(y)=[\Psi(x_i,y)]$ für $i=1,2,3$, mit $F_1$ maximalrangig, $I=\operatorname{im}F_1$, $N=\ker F_1$, $D=\bigcap_i\ker F_i$, $s=\dim D$, $\rho=\dim I$ und $\delta=\dim(F_2(N)+F_3(N))$. $\delta$ wird in $Q$ gemessen, nicht modulo $I$.

**[hergeleitet]** Die Normalformen der beiden Fassungen stimmen in den benötigten Größen überein. Insbesondere bezieht sich $s$ hier auf den gemeinsamen Kern und nicht auf die anders benannte Ranggröße in B3 der 425-Fassung. Im gesamten Q1-Argument ist $s=1$, also hat $U=Y/D$ Dimension vier. Bezeichne die Quotientenabbildung mit $\pi:Y\to U$, die induzierten Abbildungen mit $f_i:U\to Q$ und ihre Kompositionen mit $Q\to Q/I$ mit $\bar f_i$. Dann $F_i=f_i\pi$, $\operatorname{im}f_1=I$ und $\bar f_1=0$. Das Faktorisieren über $D$ ändert weder die Einzelränge noch die Ränge von $L,H$ (die entsprechenden Quotientenabbildungen auf den Eingaberäumen sind surjektiv).

## 2. Sternabschätzung und Bestimmung von t

**[hergeleitet (Quelle: n4-Fassung §2.2; 425-Fassung §3)]** Setze

$$q=l-\rho=\dim(\operatorname{im}\bar f_2+\operatorname{im}\bar f_3),\quad M=\ker\bar f_2\cap\ker\bar f_3,$$

$$t=\operatorname{rk}(\bar f_3,-\bar f_2)=\dim U-\dim M.$$

Die Reihenfolge und das Vorzeichen der beiden Komponenten ändern den gestapelten Rang nicht. Die induzierte alternierende Augmentation ist

$$\widetilde H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3).$$

Ihr Sternbild $S_H=\widetilde H(U,U,0)$ projiziert in den letzten beiden Komponenten auf $I^2$. Der Kern dieser Projektion auf $S_H$ hat genau Dimension $\delta$: Er besteht aus $(f_2v_1+f_3v_2,0,0)$ mit $v_1,v_2\in\ker f_1=N/D$. Somit $\dim S_H=2\rho+\delta$.

**[hergeleitet]** Die Projektion $\Pi:Q^3\to(Q/I)^2$ auf die letzten beiden Komponenten modulo $I$ vernichtet $S_H$. Auf $\operatorname{im}\widetilde H$ hat $\Pi$ genau Rang $t$, denn $\Pi\widetilde H(v_1,v_2,v_3)=(\bar f_3v_3,-\bar f_2v_3)$. Rang-Nullität und die Inklusion des Sternbildes in den Projektionskern geben

$$h\ge2\rho+\delta+t.\tag{S_t}$$

Jede Einzelabbildung $\bar f_i$ für $i=2,3$ ist eine Projektion des gestapelten Operators (bis auf Vorzeichen), also $\operatorname{rk}\bar f_i\le t$. Folglich

$$q\le\operatorname{rk}\bar f_2+\operatorname{rk}\bar f_3\le2t.\tag{*}$$

Keine zusätzliche Gleichheitsannahme, kein Büschellemma und insbesondere kein (Tline) sind hierfür nötig. Die Vorzeichen bleiben auch in Charakteristik 2 gültig.

**[hergeleitet]** Die Anwendung auf die drei relevanten Profile ist reine ganzzahlige Dimensionsrechnung:

| Profil bei $s=1$ | $(\rho,l,h,\delta)$ | $q=l-\rho$ | $t\le h-2\rho-\delta$ | $t\ge\lceil q/2\rceil$ | Ergebnis |
|---|---|---:|---:|---:|---:|
| 5-4b | $(3,5,8,1)$ | 2 | 1 | 1 | $t=1$ |
| 5-7 | $(4,6,9,0)$ | 2 | 1 | 1 | $t=1$ |
| 5-6b | $(3,6,9,1)$ | 3 | 2 | 2 | $t=2$ |

**[hergeleitet]** Insbesondere erzwingt 5-4b $7+t\le8$ und $2\le2t$; 5-7 erzwingt $8+t\le9$ und $2\le2t$. Beide ergeben exakt die Q1-Hypothesen. Die Länge 31 geht über die Normalform, das Rangbudget und die daraus hergeleiteten Profile ein; $(S_t)$ und (*) selbst sind lineare Algebra.

## 3. Einzelränge, gemeinsamer Kern und Kopplung

**[hergeleitet]** Unter $q=2,t=1$ gilt $2=q\le\operatorname{rk}\bar f_2+\operatorname{rk}\bar f_3\le2$. Beide Einzelränge sind daher genau eins. Die Dimensionsformel für die Summe ihrer Bilder ergibt

$$\dim(\operatorname{im}\bar f_2\cap\operatorname{im}\bar f_3)=1+1-2=0.$$

Jeder Einzelkern hat Dimension $4-1=3$. Der gemeinsame Kern $M$ hat wegen $t=1$ ebenfalls Dimension drei. Da $M$ in beiden Einzelkernen liegt, gilt

$$\ker\bar f_2=\ker\bar f_3=M.$$

Dieser Schritt benutzt entscheidend den gestapelten Rang und nicht nur die Dimension der Bildsumme. Er trägt.

**[übernommen (Quelle: n4-Fassung §§3.1, 3.3)]** Für $y\in D$ existiert die eindeutige Rückkehrabbildung $E_y:X\to Y$ mit

$$\Psi(x_0,E_yx)=\Psi(x,y),\quad b(E_yx)=\mu_y\odot a(x),\quad\mu_y=b(y)\oslash u,$$

und $E_yx_0=y$. Sie hängt linear von $y$ ab. Für $y\ne0$ ist $E_y$ nach (SN) injektiv. Definiere $G_i(y)=\pi(E_yx_i)$ und $U_*=\sum_{i=1}^3G_i(D)\subseteq U$.

**[hergeleitet]** Die Kopplung folgt direkt aus der kommutativen koordinatenweisen Multiplikation:

$$f_iG_j(y)=F_i(E_yx_j)=[\mu_y\odot a(x_i)\odot a(x_j)]=f_jG_i(y).\tag C$$

Für $i=2,3$ folgt durch Quotientieren der Gleichung $f_iG_1=f_1G_i$ modulo $I$ die Identität $\bar f_iG_1=0$. Daher liegt $G_1(D)$ in $M$. Ferner gilt $\bar f_2G_3=\bar f_3G_2$; die beiden Seiten liegen in den disjunkten Einzelbildern und müssen deshalb beide null sein. Aus den gerade bewiesenen Kerngleichheiten folgt $G_3(D)\subseteq M$ und $G_2(D)\subseteq M$. Insgesamt

$$U_*\subseteq M.$$

**[hergeleitet]** Damit landen $f_2(U_*)$ und $f_3(U_*)$ in $I$, während $f_1(U_*)\subseteq I$ ohnehin gilt. Das liefert exakt die obere Schranke von Q1:

$$\dim\left(\sum_{i=1}^3 f_i(U_*)\right)\le\rho.\tag{Q1-oben}$$

Der Kopplungsschluss setzt beide nachgewiesenen Eigenschaften voraus: disjunkte Bilder **und** identische Kerne. Beide liegen vor. Kein Rückgriff auf (SN) über dem algebraischen Abschluss, Satz A, Satz B oder Satz C.

## 4. (Qmin) bei m = 5: eigenständige Prüfung des Übergangs

**[hergeleitet (Quelle: n4-Fassung §§3.1–3.3, 3.6)]** Fixiere $0\ne y\in D$, setze $E=E_y$, $\mu=\mu_y$. Wegen $s=1$ und $Ex_0=y$ ist $D=Fy\subset E(X)$. Da $E$ injektiv ist, hat $E(X)$ Dimension vier. Die Linearität in $y$ zeigt, dass $U_*$ von $\pi(Ex_1),\pi(Ex_2),\pi(Ex_3)$ erzeugt wird und gleich $\pi(E(X))$ ist. Es hat somit Dimension drei. In Q1 folgt sogar $U_*=M$, was aber nicht benötigt wird.

**[übernommen (Quelle: n4-Fassung §3.2, (QS))]** Die gewichtete Quadrikenabbildung $\operatorname{Sym}^2X\to F^{31}$, $xx'\mapsto\mu\odot a(x)\odot a(x')$, ist injektiv. Zur Reichweite: Die dortige Herleitung über (R) benutzt die Injektivität von $E$ (nicht dessen Surjektivität), die Rechtsinverse von $E^T$, und in Charakteristik 2 den Spann der aktiven Linearformen. Keine dieser Voraussetzungen verlangt $m\ge6$. Bei $m=5$ ist die benötigte Injektion $F^4\hookrightarrow F^5$ zulässig. Der Satz wird daher nicht aus der Überschrift der n4-Fassung auf $m=5$ extrapoliert; vielmehr gelten seine konkreten Beweiseingänge auch hier.

**[hergeleitet]** Schreibe

$$\mathfrak Q_y=\langle \mu\odot a(x_i)\odot a(x_j):0\le i\le j\le3\rangle_F.$$

Nach (QS) hat dieser Raum Dimension $\binom{4+1}{2}=10$. Er liegt in $\ker W$, denn seine Erzeuger sind $\Psi(x_i,Ex_j)$ und $W\Psi=0$. Für die Quotientenprojektion $p_Q:\ker W\to Q$ mit Kern $J$ verschwinden die vier Erzeuger mit einem Faktor $a(x_0)$: Sie sind $\Psi(x_0,Ex_j)\in J$, für $j=0,1,2,3$. Die sechs übrigen Produkte haben Klassen $f_i(\pi(Ex_j))$ für $1\le i\le j\le3$. Wegen (C) sind die Klassen mit vertauschten Indizes gleich. Da die drei $\pi(Ex_j)$ den Raum $U_*$ erzeugen, gilt in beiden Richtungen die Gleichheit

$$p_Q(\mathfrak Q_y)=\sum_{i=1}^3 f_i(U_*).$$

**[hergeleitet]** Rang-Nullität auf $\mathfrak Q_y$ liefert somit genau

$$\dim\sum_{i=1}^3 f_i(U_*)=10-\dim(\mathfrak Q_y\cap J)\ge10-\dim J=10-5=5.\tag{Qmin}$$

Die Richtung der letzten Ungleichung stimmt. Die vier Produkte in $J$ begründen nicht, dass der Schnitt *genau* vierdimensional sein muss; das wird auch nicht behauptet. Möglich als reine Dimensionswerte sind Schnittdimension vier oder fünf. Es braucht weder $\mathfrak Q_y\subseteq J$ noch $\mathfrak Q_y+J=\ker W$, noch eine Wahl von $x_0$ außerhalb des in Satz C verwendeten Raums $X'$. Die Rechnung ist charakteristikfrei, sobald (QS) vorliegt. Damit trägt die Anwendung auf $m=5$ ohne Reparatur.

## 5. Widerspruch und genaue Reichweite

**[hergeleitet]** Aus (Q1-oben) und (Qmin) folgt

$$5\le\dim\sum_i f_i(U_*)\le\rho\le\dim U=4,$$

also ein Widerspruch. Speziell ergibt 5-4b die unmögliche Schranke $5\le3$ und 5-7 die unmögliche Schranke $5\le4$. Damit ist Q1 als Ausschluss beider Profile vollständig.

**[hergeleitet]** Bei 5-6b mit $s=1$ gilt hingegen $q=3,t=2$ (siehe §2). Die Q1-Hypothese $q=2,t=1$ fehlt; insbesondere lassen sich aus diesen Zahlen nicht die in §3 benötigten disjunkten Rang-1-Bilder und identischen Kerne folgern. Das ist keine Lücke des vorgeschlagenen Ersatzes, denn Opus beschränkt Q1 ausdrücklich auf die beiden anderen Profile. Es wird hier kein neuer Ausschluss für 5-6b gesucht.

**[übernommen (Quelle: 425-Fassung §§7.1–7.3 und §8)]** Satz B behandelt 5-4b und 5-6b jeweils im Zweig $s=1$. Satz C hat als Voraussetzungen bei Länge 31 $s\ge1$ und $l=6$; der Schluss von §7.3 benennt 5-6b mit $s=1$ ausdrücklich als unabhängig von Satz B ausgeschlossen. Die beiden Nullkernzweige werden in §7.1 von Satz A erfasst.

**[hergeleitet]** Satz C setzt Satz B nicht voraus. Seine Schritte C1–C6 verwenden (DK), (QS), den basispunktfreien vollen Multiplikatorraum, die Neuwahl des Basispunktes (bei der $l$ und $s$ erhalten bleiben), das Koszul-Differential, die Minoren-Syzygie und Yangs Rangbudget (1). Sie leiten einen zweiten unabhängigen Kernvektor her. Kein Ergebnis aus B1–B7 wird dafür benutzt. In 5-6b sind $l=6$ und $s=1$ vor Anwendung von C gegeben. Der Weg über C bleibt nach Entfernen von B unverändert verfügbar.

**[hergeleitet]** Die neue Abdeckung aller Zweige, in denen A, B oder C ursprünglich zum Einsatz kommen, lautet:

| Profil | $s$ | Bisher (§§7–8) | Nach Q1 |
|---|---:|---|---|
| 5-4b | 0 | A | A |
| 5-4b | 1 | B | Q1 |
| 5-6b | 0 | A | A |
| 5-6b | 1 | B, auch C | C |
| 5-7 | 1 | C | Q1 |

Die sechs übrigen Zahlenprofile haben $s=2$ und bleiben wie bisher durch §5 der 425-Fassung ausgeschlossen. Satz B kann also aus der Beweiskette gestrichen werden, einschließlich seines spezifischen Schritts B2. Satz A und Satz Z sind dadurch nicht entbehrlich, und auch Satz C bleibt in diesem Ersatzplan für 5-6b notwendig. Die Aussage $R_K(\langle4,2,5\rangle)\ge32$ bleibt relativ zu den übrigen Eingängen unverändert.

## 6. Redaktionelle Beobachtung und Prüfgrenze

**[hergeleitet]** Ein rein redaktioneller Nebensatz in Opus §2.4 ist ungenau: Dort heißt es im Vergleich mit der n4-Fassung §6.1, bei $m=6$ komme $t$ aus (Tline). Tatsächlich leitet deren erster Profilabsatz $t=1$ ausdrücklich aus $q=2\le2t$ und $h=8\ge7+t$ ab, also bereits aus $(S_t)$ und (*). (Tline) wird dort im gemeinsamen Eingang für weitere Schritte erwähnt. Dies betrifft weder die Gültigkeit von Q1 noch seine Anwendung; es ist keine Reparatur des Beweises.

**[hergeleitet]** Für die Formalisierung genügt ein Q1-Lemma mit den Hypothesen $m=5,s=1,t=1,q=2$ im vorhandenen Normalform-/Rückkehrkontext einschließlich (QS). Der Ausschluss verwendet nur $(S_t)$, die Einzelrangabschätzung und elementare Dimensionsformeln, (C) und (Qmin). Algebraischer Abschluss oder die Transversalität aus B2 werden für Q1 nicht benötigt. Dies ist eine Abhängigkeitsfeststellung, kein Lean-Nachweis.

**[offen]** Der Auftrag prüft die neue Verknüpfung Q1 relativ zu den angegebenen Beweiseingängen und die Fallabdeckung, nicht Yangs externe Beweise, die gesamte alte Beweiskette oder die Implementierung und aktuellen Signaturen der Lean-Lemmata. Kein Lean-Lauf, keine numerische Suche, keine neue Formalisierung. Die kleinen Rangrechnungen sind oben vollständig symbolisch wiedergegeben; es gab keinen Rechencode und keine maschinelle Rohausgabe. Kein Fehler gefunden, der die Abbruchregel auslöst. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung und keine Statusänderung.
