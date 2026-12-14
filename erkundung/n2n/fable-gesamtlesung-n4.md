Außerhalb der Stufen, ungeprüft, kein Status.

# Gesamtlesung der Beweisfassung zu ⟨4,2,m⟩, m = 6 bis 9

Leser: Claude Code nach `erkundung/n2n/auftrag-fable-gesamtlesung-n4.md`, eine Sitzung, 14.12.2026. Gelesen wurde `erkundung/n2n/chatgpt-n4-beweisfassung.md` am Lesestand `5932fc9fdd31417be71c04827335b164b39ea4ba`. Die Datei ist am Zweigfuß `f1bb8151edb5ccd674f28af5d4727bdbc32d84b6` zeichengleich.

## 1. Urteil

**[hergeleitet]** **trägt.** Ich habe die Fassung am Stück gelesen und jeden Schritt von §2 bis §6 selbst nachgerechnet. Ich finde keinen Fehler, der die Aussage $R_K(\langle4,2,m\rangle)\ge 6m+2$ für eines der vier $m$ kippt, und keine Stelle, an der die Kette eine Reparatur braucht. Die Abbruchregel greift nicht.

**[hergeleitet]** Drei Dinge schränken das Urteil ein, ohne es zu ändern:

1. Der externe Eingang „Yang, Satz 2“ hat in der Quelle eine kleine Unsauberkeit (Lemma 9 wird für algebraisch abgeschlossene Körper formuliert, aber ohne diese Annahme benutzt). Sie schließt sich in einer Zeile (Abschnitt 2.3 dieses Berichts). Für die vier $m$ lässt sich Satz 2 außerdem ganz durch Mittel der Fassung ersetzen (Abschnitt 6.3 dieses Berichts). Das ist eine Absicherung, keine Reparatur.
2. Die Fassung steht und fällt mit einer einzigen analytischen Stelle, der Rückkehridentität (R) und dem Quadrikenschluss (QS). Ich halte sie für richtig und habe sie zusätzlich an echten Zerlegungen symbolisch gegengerechnet (Abschnitt 6.1 dieses Berichts). Die Zweikernbarriere (I1) konnte ich so nicht gegenrechnen, weil keine der verfügbaren Zerlegungen $\dim D\ge2$ hat.
3. Dies ist wieder die Lesung eines einzelnen Modells in einer einzigen Sitzung. Sie ersetzt keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status.

## 2. Übernahme aus Yang

Verglichen mit der TeX-Quelle und der HTML-Fassung von arXiv:2609.14393v3 (Kopfzeile dort: 12 Oct 2026), nicht mit Repo-Berichten.

### 2.1 Normalform und $\dim Q$

**[übernommen (Yang, §2 und §4, Definitionen von $U$, $f_i$, $g$, $J$, $\ell$, $h$)]** Yang wechselt die Basis durch $\alpha'_r(A)=\alpha_r(S^{-1}AT)$, $\beta'_r(B)=\beta_r(T^{-1}B)$, $C'_r=S^{-1}C_r$, verlangt $D(e_{0,0})$ invertierbar und setzt $U$ gleich dem Raum der $2\times m$-Matrizen mit Nullzeile oben, $f_i(x)=D(e_{i,0})\mathcal B(x)$, $J=f_0(U)$. Er hält fest: $\dim\ker W=r-nm$ und $\dim(\ker W/J)=r-(n+1)m$.

**[hergeleitet]** Die Fassung benutzt $S_X=(x_0,\dots,x_3)$ in der Rolle von Yangs $S^{-1}$ und $S_2=\begin{pmatrix}1&-z\\0&1\end{pmatrix}$ in der Rolle von Yangs $T^{-1}$. Dann ist $e_{i,0}\mapsto x_i\,(e_1^TS_2^{-1})=x_ip$ mit $p=(1,z)$, und eine Matrix mit Nullzeile oben und unterer Zeile $y^T$ geht auf $S_2e_2y^T=vy^T$ mit $v=(-z,1)^T$. Also ist Yangs $f_i(u)$ genau $a(x_i)\odot b(y)=\Psi(x_i,y)$, Yangs $J$ ist $u\odot\mathcal B$, der Kern von $W$ bleibt gleich, und $D(e_{0,0})=\operatorname{diag}(u)$ ist invertierbar. Mit $n=4$ und $r=6m+1$ ist $\dim(\ker W/J)=r-5m=m+1$. Die Angabe $\dim Q=m+1$ stimmt.

**[hergeleitet]** Yangs $h$ für $n=4$ nimmt eine schiefe $3\times3$-Matrix $c$ mit Nulldiagonale und bildet $(\ell(c_{1,:}),\ell(c_{2,:}),\ell(c_{3,:}))$. Mit $c_{12}=v_1$, $c_{13}=v_2$, $c_{23}=v_3$ ergibt das $(F_2v_1+F_3v_2,\ -F_1v_1+F_3v_3,\ -F_1v_2-F_2v_3)$. Das ist die Abbildung $H$ der Fassung, Vorzeichen eingeschlossen. $L$ stimmt ebenfalls.

### 2.2 Gleichung (1)

**[übernommen (Yang, Lemma 10 und Gleichung (1))]** Gleichung (1) lautet im Original $(n-1)\dim U+\operatorname{rk}H\le\operatorname{rk}L+(n-1)\dim(\ker W/J)$. Für $n=4$, $\dim U=m$, $\dim Q=m+1$ ist das $3m+h\le l+3(m+1)$, also $h\le l+3$. Die Fassung gibt sie richtig wieder.

**[hergeleitet]** Ich habe den Beweis von Lemma 10 Zeile für Zeile nachgerechnet. Er braucht nur: $D(e_{0,0})$ invertierbar, die Zerlegungsidentität, $g(U)\subseteq\ker W$ und das Wegfallen der $h$-Terme in $\sum_i D(e_{i,0})h(c)_i$. Dieses Wegfallen folgt aus $c_{ji}=-c_{ij}$, $c_{ii}=0$ und der Kommutativität der Diagonalmatrizen; es gilt in jeder Charakteristik. Der Beweis braucht weder die starke Normalisierung noch einen unendlichen oder abgeschlossenen Körper. (1) gilt also in der Normalform der Fassung über $F=K(z)$, so wie behauptet.

### 2.3 Satz 2 für $m\ge n=4$

**[übernommen (Yang, Satz 2, Abstract und Einleitung)]** Satz 2 lautet $R(\langle n,2,m\rangle)\ge(n+2)m+(n-3)$ für $m\ge n\ge4$; Abstract und Einleitung beanspruchen ihn für beliebige Körper. Für $n=4$ ist das $6m+1$. Die Fassung zitiert richtig. Die Nummern stimmen ebenfalls: Lemma 6 ist die starke Normalisierung, Lemma 14 ist $\rho\ge n-1$.

**[hergeleitet]** Den Fall $n=4$ habe ich im Original nachvollzogen. $r\ge6m$ folgt aus Gleichung (2) und Lemma 11 (schiefe Augmentation, $\operatorname{rk}H\ge\operatorname{rk}L$ bei $d=3$). $r=6m$ wird durch Lemma 13 und Lemma 15 ausgeschlossen. Das Ergebnis hält. Zwei Stellen der Quelle sind unsauber:

- Lemma 9 ist „für $\mathbb F$ algebraisch abgeschlossen“ formuliert. Yangs Vorabannahme ist aber nur „$\mathbb F$ unendlich, sonst algebraischer Abschluss“. Für unendliche, nicht abgeschlossene Körper fehlt im Text ein Satz. Er lässt sich auf zwei Arten ergänzen: Man geht von Anfang an zum algebraischen Abschluss über (der Rang kann dabei nur sinken, also überträgt sich jede Untergrenze nach unten), oder man bemerkt, dass $P=D(e_{i,0})D(e_{0,0})^{-1}$ diagonal ist und deshalb auf jedem invarianten Teilraum über $\mathbb F$ selbst diagonalisierbar bleibt.
- Im Beweis von Lemma 13 ist die erste Komponente von $H(c)$ für $c\in\Gamma$ nicht null, anders als dort geschrieben, und $\underline H$ ist so, wie es dasteht, nicht wohldefiniert. Die Aussage stimmt trotzdem. Für $n=4$ ist sie genau die Ungleichung (S) der Fassung ohne den Summanden $2\delta$, und die Herleitung der Fassung über $(S_t)$ ist sauber.

**[hergeleitet]** Die Fassung benutzt Satz 2 nur an zwei Stellen: um $r=6m+1$ anzunehmen und um Nullterme auszuschließen. Beides ist durch das Obige gedeckt.

## 3. Lesung der Kette

**[hergeleitet]** §2.1. Surjektivität von $W$, $\dim\ker W=2m+1$ und (SN) stimmen. Der Minor in (SN) ist ein homogenes Polynom über $K$ in den zwei Koordinaten von $p'$; ein homogenes Polynom ungleich null bleibt nach Einsetzen von $(1,z)$ ungleich null. Das gilt über jeder Erweiterung von $F$ und für beliebiges $B$, nicht nur für Rang eins.

**[hergeleitet]** §2.2. $\dim S_H=2\rho+\delta$, Rang $t$ von $\Pi$ auf dem Bild von $\widetilde H$, also $(S_t)$; daraus (S) und (Zahl). $\rho\ge3$ wie in Yangs Lemma 14. Alles nachgerechnet.

**[hergeleitet]** §3.1. Die Identitäten (8) sind die Zerlegungsidentität mit $(\partial p)v=1$ und $p(\partial v)=-1$. Die Ableitung von $(S_y)$ benutzt nur die Produktregel in $F^r$ und dass die Matrizen von $a$, $b$ Einträge in $K[z]$ haben. (R) folgt für konstantes $x$ und dann durch Bilinearität für alle $x,x'$. Beide Seiten von (R) sind symmetrisch in $x,x'$, wie es sein muss.

**[hergeleitet]** §3.2. Der Schluss von $\mu_jq_0(a_j)=0$ auf $(\partial\mu_j)q_0(a_j)=0$ ist richtig, weil das Nullelement Ableitung null hat. $W$ und (R) geben $(Q_0+Q_0^T)E^T=0$; $E$ ist injektiv, $4\le m$, also $Q_0+Q_0^T=0$. In Charakteristik 2 bleibt der Diagonalteil; er ist additiv und $\lambda^2$-homogen, sein Nullstellenraum ist ein $F$-Teilraum und enthält die aktiven $a_j$, die $X^*$ aufspannen. (QS) gilt mit voller Dimension 10 in jeder Charakteristik.

**[hergeleitet]** §3.3 bis §3.6. (C), (Gdim), (I1), (P7), $(P_s)$, (K5), (HK), (Qshort), (Qmin) nachgerechnet. Bei (I1) ist die Faktorisierung in $\operatorname{Sym}X$ richtig angewandt. Bei (Qmin) ist das Bild von $\mathfrak Q_y$ in $Q$ wegen der Symmetrie (C) wirklich $\sum_if_i(U_*)$. Eine Folge, die die Fassung nicht ausspricht: Wegen (Qshort) ist $D_0=0$ für alle $m\le9$.

**[hergeleitet]** §4. (MP) über das Schurkomplement, (MPmix), die Defektbilanz (Def), (BS), $\delta\le2$, (SS/SS6), (Tline), (Inv), der Basiswechsel und (SI) nachgerechnet. Bei (SI) ist $\dim(\operatorname{im}\widetilde H\cap\ker\Pi)=h-t$, sodass die Gleichheit in $(S_t)$ tatsächlich $S_H=\operatorname{im}\widetilde H\cap\ker\Pi$ erzwingt.

**[hergeleitet]** §5 und §6. Jede Zahlenangabe nachgerechnet; siehe den nächsten Abschnitt.

## 4. Vollständigkeit des Fallbaums

**[hergeleitet]** Der Fallbaum ist vollständig. Kein Tripel $(\rho,\delta,\dim D)$ fällt zwischen die Zweige. Ich habe ihn auf zwei Wegen kontrolliert.

**[hergeleitet]** Erstens von Hand. Nach (D1) ist $\delta\le1$. Aus (Zahl) folgt $3\rho+2\delta\le m+7$, und $s$ liegt bei $\delta=0$ auf $m-\rho$, bei $\delta=1$ in $\{m-\rho-2,\,m-\rho-1\}$ (wegen $1\le\dim N_U\le2$). Das gibt:

| $m$ | $\delta$ | $\rho$ | $s$ | erledigt durch |
|---:|---:|---:|---|---|
| 6 | 0 | 3, 4 | 3, 2 | (K5) |
| 6 | 1 | 3 | 1 | §6.1 |
| 6 | 1 | 3 | 2 | (K5) |
| 7 | 0 | 3, 4 | 4, 3 | (K5) |
| 7 | 1 | 3 | 2 | §5.2, Paar (3,1) |
| 7 | 1 | 3 | 3 | (K5) |
| 7 | 1 | 4 | 1 | §6.2 |
| 7 | 1 | 4 | 2 | §5.2, Paar (4,1), über $l\le m+1$ |
| 8 | 0 | 3, 4 | 5, 4 | (K5) |
| 8 | 0 | 5 | 3 | §5.1, Kernargument |
| 8 | 1 | 3 | 3 | §5.2, Paar (3,1) |
| 8 | 1 | 3 | 4 | (K5) |
| 8 | 1 | 4 | 2 | §5.3, Paar (4,1) |
| 8 | 1 | 4 | 3 | §5.2, Paar (4,1), über $l\le m+1$ |
| 9 | 0 | 3, 4 | 6, 5 | (K5) |
| 9 | 0 | 5 | 4 | §5.1, (HK) und (Qshort) |
| 9 | 1 | 3 | 4 | §5.2, Paar (3,1) |
| 9 | 1 | 3 | 5 | (K5) |
| 9 | 1 | 4 | 3 | §5.3, Paar (4,1) |
| 9 | 1 | 4 | 4 | §5.2, Paar (4,1), über (HK) und (Qshort) |

Der Fall $s=0$ kommt nicht vor: Er verlangt $\rho\ge m-2\delta$, mit (Zahl) also $2m\le7+4\delta$, was für $m\ge6$ und $\delta\le1$ falsch ist.

**[hergeleitet]** Zweitens mechanisch. Ein kleines Programm zählt für jedes der vier $m$ alle ganzzahligen Tupel $(\rho,\delta,s,l,t,h)$ auf, die die Grundschranken erfüllen ($3\le\rho\le l\le m+1$, $0\le\dim N_U\le2\delta$, $\lceil q/2\rceil\le t\le\rho$, $2\rho+\delta+t\le h\le l+3$, $h\le3\dim U$), und ordnet jedes einem benannten Zweig der Fassung zu. Es bleibt bei keinem $m$ ein Tupel übrig. Die Aufzählung ist feiner als die Tabelle der Fassung, weil sie $t$ mitführt.

**[hergeleitet]** Beobachtung zum Ganzen: Für die vier $m$ werden die Teilzweige $(3,2)$, $(5,1)$, $(6,0)$ in §5.3 nach (Zahl) und (D1) gar nicht mehr erreicht. Sie sind richtig, aber entbehrlich. Tragend sind (K5), §5.1 für $m=8,9$, §5.2 mit beiden Paaren, §5.3 mit dem Paar $(4,1)$, §5.4 und §6.1, §6.2.

## 5. Stillschweigende Annahmen

**[hergeleitet]** Ich habe jede Stelle gesammelt, an der gewählt wird, und geschaut, ob die Wahl später noch gilt.

- $z$ transzendent: gebraucht für (SN) und für $a_j,b_j\ne0$. Wird nie geändert.
- $x_0$: gebraucht wird nur, dass $u=a(x_0)$ koordinatenweise invertierbar ist. $J$, $Q$, $D$, $E_y$ hängen von $x_0$ ab; $x_0$ wird nie geändert.
- $x_1$: gebraucht wird nur der Maximalrang, und zwar in (MP). Die Zusatzforderung „generisch“ und der Satz über das Kernbündel in §2.1 werden nirgends benutzt. Der Text würde ohne sie genauso tragen. $x_1$ wird nie geändert.
- Komplemente $P$, $Q'$ in §4.1: beliebig. $M=N_U\oplus K_C$ und $T$ sind von der Wahl unabhängig.
- Koordinatenwahl bei den Verkürzungen in §3.4 und §3.5: nur Existenz.
- Basiswechsel $x_3\mapsto x_2+\lambda x_3$ in §4.3, nach möglichem Tausch von 2 und 3: Erhalten bleiben $x_0$, $x_1$, $D$, $N_U$, die Blockzerlegung, $T$, $\delta$, $K_C$, $M$, $t$, $q$, $U_*$ und $\sum_if_i(U_*)$. Nicht erhalten bleiben die einzelnen Blöcke mit Index 3, die einzelnen $G_3$, $R_3$ und die Defekte $\epsilon_3$, $e_R$. Nach dem Wechsel benutzt die Fassung nur (Tline) und (Inv); deren Voraussetzungen ($\delta=1$, $\dim N_U=2$, (MP), (C)) gelten in jeder Basis mit festem $x_0,x_1$, und ihre Schlüsse betreffen nur erhaltene Größen. Die Zahlenprofile werden jeweils vor dem Wechsel bestimmt. (R), (QS) und (Qmin) sind basisfrei. Hier bricht nichts.
- Charakteristik: (QS) behandelt den Diagonalteil eigens. Die schiefe Augmentation hat Nulldiagonale. Wo „disjunkte Bilder“ das einzelne Verschwinden erzwingen ((MPmix) in §5.4, (SI), §3.3), spielt das Vorzeichen keine Rolle. Das Schurkomplement in §4.1 teilt nicht durch 2.
- Unendlicher Körper: Alle Büschel- und Generizitätsargumente laufen über $F=K(z)$. Über $K$ selbst wird nichts gewählt.

**[hergeleitet]** Ich habe keine Stelle gefunden, an der eine dieser Wahlen später stillschweigend verletzt wird.

## 6. Schwächster Schritt und Absicherung

### 6.1 Was am meisten trägt

**[hergeleitet]** Die tragende Einzelstelle ist (R) mit (QS). An ihr hängen alle drei Kernbarrieren: (K5) über (I1), (Qshort) und (Qmin). An drei Stellen wird die volle Dimension 10 mit Spielraum eins gebraucht: bei $m=9$ in §5.1 ($d+9\le m$ scheitert an $10>9$), bei $m=7$ in §6.2 ($2<3$) und bei $m=6$ im Profil $(3,5,8,1)$ in §6.1 ($3<4$). In Charakteristik 2 hängt das am Diagonalargument. $m=7$ ist insgesamt die engste Linie: genau ein Restprofil, Gleichheit in $(S_t)$ als Voraussetzung für (SI), dann (Qmin) mit Spielraum eins.

**[hergeleitet]** Gegenprobe an echten Zerlegungen. Die Beweise von $(S_y)$, (R) und (QS) hängen weder von $r$ noch von $n=4$ ab. Ich habe sie deshalb symbolisch über $\mathbb Q(z)$, $\mathbb F_2(z)$ und $\mathbb F_3(z)$ an Zerlegungen gerechnet, bei denen $D\ne0$ ist:

| Zerlegung | Körper | $\dim D$ | $(S_y)$, (R) | Rang der gewichteten Quadriken |
|---|---|---:|---|---|
| Strassen ⟨2,2,2⟩, $r=7$ | $\mathbb Q(z)$, $\mathbb F_2(z)$ | 1 | gelten | 3 von 3 |
| Strassen plus vier Einzelprodukte, ⟨2,2,3⟩, $r=11$ | $\mathbb Q(z)$, $\mathbb F_2(z)$ | 1 | gelten | 3 von 3 |
| `verfahren/3x2x5-r25-hk71.json` | alle drei | 1 | gelten | 6 von 6 |
| `verfahren/3x2x7-r35-hk71.json` | alle drei | 1 | gelten | 6 von 6 |
| `verfahren/3x2x8-r40-hk71.json` | alle drei | 1 | gelten | 6 von 6 |

Bei `verfahren/3x2x6-r30-hk71.json` und `verfahren/4x2x4-r26-s001.json` ist $D=0$; dort gibt es nichts zu rechnen.

**[offen]** Grenzen dieser Gegenprobe: Sie deckt nur $n=2,3$ und nur $\dim D=1$. Für $n=4$ kenne ich keine Zerlegung mit $D\ne0$. (I1) braucht $\dim D\ge2$ und ließ sich deshalb an keinem Beispiel rechnen; dort stützt sich mein Urteil allein auf das Nachrechnen des Beweises. Die Programme liegen nur im Arbeitsverzeichnis der Sitzung, weil der Auftrag genau eine Datei verlangt. Ich liefere sie auf Wunsch nach.

**[hergeleitet]** Gegenprobe der Normalform. An `verfahren/4x2x4-r26-s001.json` ($m=4$, $r=26$) habe ich die Größen aus §2 nach Einsetzen eines zufälligen $z$ in $\mathbb F_p$, $p=2^{31}-1$, ausgerechnet: $\dim Q=6=r-5m$, $\rho=4$, $l=6$, $h=11$, $\delta=0$, $t=3$, $s=0$. Yangs Gleichung (1) lautet dort $3m+h=23\le24=l+3\dim Q$. $(S_t)$ gilt mit Gleichheit, $11=2\rho+\delta+t$. (S), (BS) und die Schranken für $s$ gelten. Das zeigt nichts über $m=6$ bis $9$, bestätigt aber, dass $H$, $L$, $J$ und $Q$ in der Fassung so gebaut sind wie bei Yang.

### 6.2 Empfohlene Absicherung von (QS)

**[offen]** Wenn je formalisiert wird, dann in der Reihenfolge (8), (R), (QS), (I1), $(P_s)$; das ist der kürzeste Weg zu den Stellen, an denen alles hängt. Unabhängig davon lohnt eine zweite Handlesung nur von §3.1, §3.2 und dem ersten Absatz von §3.4 durch jemanden, der weder Neon noch ich ist. Beides ist nicht Teil dieses Auftrags.

### 6.3 Satz 2 lässt sich für die vier $m$ ersetzen

**[hergeleitet]** Die zweite schwache Stelle ist die Abhängigkeit von einem Vorabdruck. Sie lässt sich für $m=6,\dots,9$ auf Gleichung (1) allein verkleinern. Angenommen, es gibt eine Zerlegung der Länge $r\le6m$; Nullterme werden gestrichen. Der Aufbau von §2.1 hängt nicht von $r$ ab, es ist $\dim Q=r-5m=m+\kappa$ mit $\kappa\le0$. Yangs (1) gibt $h\le l+3\kappa$. (S) und (BS) hängen nicht von $r$ ab und geben $3\rho+l+2\delta\le2h$ und $l\le3\rho-\delta$. Zusammen: $3\delta\le6\kappa$. Also $\kappa=0$, $\delta=0$, $l=3\rho$. Mit $\rho\ge3$ und $l\le\dim Q=m$ folgt $m\ge9$; das erledigt $m=6,7,8$. Bei $m=9$ ist $\rho=3$, wegen $\delta=0$ ist $s=m-\rho=6$, und (K5) verlangt $s\le4$. Widerspruch.

**[offen]** Diese Herleitung stammt von mir und ist von niemandem gegengelesen. Nimmt man sie auf, braucht die Fassung aus Yang nur noch Gleichung (1); deren Beweis ist kurz und ließe sich als Anhang ausschreiben.

## 7. Kleinigkeiten ohne Folgen

**[hergeleitet]**

- §2.1: Der Satz über das Vektorbündel und die generische Konstanz von $\delta$ kann entfallen (siehe Abschnitt 5 dieses Berichts).
- §2.2: Der Hinweis, die starke Normalisierung sei für die Identifikation mit Yang gesichert, ist richtig, wird für (1) aber nicht gebraucht.
- §5.1: Die Ungleichung $d\ge s-3$ aus (HK) steht vor der Fallunterscheidung, wird aber nur bei $m=9$ benutzt.
- §9 und die Quellenzuordnung habe ich nicht nachgeschlagen. Ob die Einzelberichte und Gegenlesungen das enthalten, was die Tabelle ihnen zuschreibt, ist nicht Gegenstand dieser Lesung.

## 8. Was ich gelesen habe

**[übernommen (Auftrag)]** `CLAUDE.md`; `erkundung/n2n/chatgpt-n4-beweisfassung.md` vollständig; `erkundung/n2n/auftrag-fable-gesamtlesung-n4.md`. Nachgeschlagen: `verfahren/README.md` (Dateiformat) und die fünf Verfahrensdateien `3x2x5-r25-hk71.json`, `3x2x6-r30-hk71.json`, `3x2x7-r35-hk71.json`, `3x2x8-r40-hk71.json`, `4x2x4-r26-s001.json` als Rechenmaterial für Abschnitt 6. Extern: Jason Yang, arXiv:2609.14393v3, TeX-Quelle und HTML, abgerufen am 14.12.2026.

**[übernommen (Auftrag)]** Nicht gelesen: die Einzelberichte, die Gegenlesungen von Neon, die Lesenotizen, `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, `versuche/`. Die Fassung selbst nennt in §8 und §9 die Urteile der früheren Gegenlesungen; die habe ich dort gesehen. Ein Projektgedächtnis mit Urteilen oder Zwischenständen wurde mir nicht eingeblendet.

**[offen]** Kein Lean, keine neuen Ausschlüsse für $m\ge10$, keine Statusänderung, keine Kontaktaufnahme, keine Änderung an anderen Dateien.
