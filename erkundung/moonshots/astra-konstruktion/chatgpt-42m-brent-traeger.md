Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,m⟩ über endlichen Körpern: Brent-Träger und gemeinsame Rückkehrschnitte

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Ungekürztes Brent erzwingt auf einem gemeinsamen Träger \(S\) die Ungleichung \(|S|\ge 5\dim B+\ell(B)\). | Hergeleitet | Unabhängig gegenlesen. |
| \(k\) unabhängige 34-dimensionale Momentenblöcke auf zusammen \(35k\) privaten Koordinaten benötigen gemeinsam mindestens \(27k\) Außenrang. | Hergeleitet | Eine entsprechende Zerlegung aus einer echten kurzen Zerlegung erzwingen. |
| Die bekannten Rückkehrkosten und der gemeinsame Trägertest \(|S|\ge5\dim B\) allein senken den Körperzuschlag nicht: Ein explizites Kürzungsmodell erfüllt sogar alle Schnittuntergrenzen gleichzeitig. | Hergeleitet / gerechnet, Modell der Dimensions- und Trägerbedingungen | Keine vollständige Brent-Zerlegung, kein Modell für alle Operatoridentitäten. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Basis: [Körperabstand allgemein, §3](https://github.com/Justus42/matmul-rank-n2m/blob/8a14512284c31d9388c370782c572a0fa480a329/erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-allgemein.md), in der bereits gelesenen Fassung mit Lesestand 8a14512284c31d9388c370782c572a0fa480a329, und die anschließenden Chat-Rechnungen. Kein Lean, keine Repo-Änderung.

## 1. Was ungekürztes Brent bezahlt

**Hergeleitet.** Sei \(F=\mathbb F_q(z)\), \(Y=F^m\), \(u=(1,z)\), \(y=(-z,1)^T\). Im normalisierten Schnitt ist \(f_v(b)_j=(v^TA_ju^T)\beta_j(yb^T)\). Wähle \(v_0\) mit allen linken Faktoren im Schnitt ungleich null. Sei \(B\le Y\), \(d_B=\dim B\), \(S=\operatorname{supp}f_{v_0}(B)\), und \(\ell(B)=\dim\sum_v f_v(B)-d_B\). Außerhalb \(S\) verschwindet dann schon \(\beta_j(yb^T)\) für alle \(b\in B\). Der Span aller \(f_v(B)\) liegt im Kern der Ausgabekarte \(W|_{F^S}\). Wähle nun eine innere Zeile \(u'\) mit \(u'y=1\). Brent gibt mit derselben rechten Eingabe die Ausgabe \(v b^T\); sie spannt \(F^4\otimes B\) auf. Alle beteiligten Termkoordinaten liegen weiter in \(S\). Rang-Nullität gibt \(|S|\ge 4d_B+d_B+\ell(B)\).

**Hergeleitet.** Sind \(k\) rechte Eingaberäume von Dimension 34 unabhängig und ist die Vereinigung ihrer privaten Koordinaten \(S\) von Größe \(35k\), wende den Test auf den Kern der Außenprojektion ihres direkten Summenraums an. Der Kern hat höchstens Dimension \(7k\), der Außenrang ist daher mindestens \(27k\). Für die Aussage je Block (mindestens 27) muss der Block außerhalb seines privaten Trägers nur in den gemeinsamen Außenraum ausweichen, nicht in private Koordinaten anderer Blöcke. Unter dieser Voraussetzung ist die Mehrfachzählung höchstens die Summe der jeweiligen Außenränge minus \(27k\). Bei genau 27 pro Block sind die Außenräume unabhängig.

## 2. Der Test an sämtlichen Rückkehrschnitten

**Übernommen (Quelle).** Setze \(N=q^2+q+1\), \(e=r-6m\), \(d=\dim D\), \(t=3\rho-l\), \(\kappa=m-\rho-d\), \(c=t/2+\kappa\). Ein Rückkehrschritt kostet höchstens \(c\); zwei letzte Faktoren sind kostenfrei. Für jede geordnete Auswahl von \(j\le N-2\) Richtungen hat der nach \(j\) Schritten zurückgekehrte Raum in \(f_{v_0}(D)\) Dimension mindestens \(d-jc\): Die Rückkehrbedingungen kosten je höchstens \(c\), und die Multiplikatoren sind auf den Zwischenräumen injektiv. Sein Träger liegt außerhalb aller Koordinaten, die einer der \(j\) Faktoren annulliert. Der bekannte Test verwendet \(d\le (N-2)c\), \(t+\kappa\le6e\), \(\kappa\le t\), \(l\le m+e\).

**Hergeleitet.** Um aus dem bloßen Zählen von Rückkehrdimensionen und Trägern mehr zu holen, müssten diese Ungleichungen am extremalen Zahlenrand mit dem Test aus §1 unverträglich sein. Als Gegenmodell für genau diese Informationen nimm \(e>0\) als Vielfaches von 4 und setze
\[
m=(27N-28)e/4,\quad t=\kappa=3e,\quad c=9e/2,\quad d=(N-2)c.
\]
Dann ist \(\rho=(9N-4)e/4\), \(l=m+e\), und der bisherige Zuschlag \(4/(27(q^2+q)-1)\) wird genau getroffen. Auch die einzelne gemittelte Untergrenze \(\rho\ge m/(q^2+1)\) ist erfüllt.

**Hergeleitet.** Lege \(N\) disjunkte Gruppen mit je \(7c\) Termkoordinaten an. Dafür reichen die vorhandenen \(r\) Plätze: \(r-7Nc=(18N-82)e/2\ge0\), da \(N\ge7\). Wähle verschiedene \(\alpha_1,\dots,\alpha_N\in F\) und nimm den Raum
\[
D_{\rm test}=\{(x_i)_{i=1}^N\in(F^c)^N:\ \sum_i x_i=\sum_i\alpha_i x_i=0\}.
\]
Wiederhole jede einzelne skalare Koordinate siebenmal in der zugehörigen Gruppe. Für jeden Satz von \(j\) gestrichenen Gruppen dient als Rückkehrraum die Kürzung, in der diese \(j\) Gruppen null sind. Die beiden Paritätsgleichungen haben auf mindestens zwei verbliebenen Gruppen Rang \(2c\), weil die entsprechenden \(\alpha_i\) verschieden sind. Die Dimension ist also exakt \((N-j-2)c=d-jc\). Die Räume sind unabhängig von der Reihenfolge, verschachteln sich bei weiteren Streichungen und verschwinden bei nur noch zwei Gruppen.

**Hergeleitet.** Jeder Unterraum \(H\) und damit auch jede Summe von solchen Kürzungen erfüllt \(|\operatorname{supp}H|\ge7\dim H\): Vor der Wiederholung hat \(H\) mindestens \(\dim H\) aktive Skalarkoordinaten, und jede erscheint siebenmal. Der gemeinsame bloße Brent-Preis \(5\dim H\) widerspricht also nicht einmal einer kompatiblen Realisierung aller Träger und Dimensionsuntergrenzen gleichzeitig. Das ist kein Modell der Diagonaloperatoren oder der vollständigen Brent-Gleichungen; insbesondere legt es \(\ell(H)\) nicht fest und behauptet nicht, alle stärkeren Schnittränge zu realisieren.

**Offen.** Für einen Fortschritt müsste man aus den echten Diagonalabbildungen beispielsweise eine größere Summe von Rückkehrräumen innerhalb derselben Koordinaten erzwingen oder den Zusatz \(\ell(H)\) dort unabhängig von den bisherigen Rangbilanzen von unten abschätzen. Die Einzeluntergrenzen, die Trägereinschlüsse und das Zusammenzählen der Kürzungen allein liefern das nicht. Gemäß Abbruchregel hier Stopp: kein besserer Zuschlag behauptet.

