Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Sätze A–D

**übernommen (Quelle)** — Gelesener Commit: `508b0cc0781dd7a33e5f7b7960ccdbc4ef3ecfc1`.

Lesebasis: [fable-eine-relation.md, §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/508b0cc0781dd7a33e5f7b7960ccdbc4ef3ecfc1/erkundung/steigung-fuenf/pappus/claude/fable-eine-relation.md). Ergänzend die Definitionen der Fächer, Satz 7, die Klasse 𝔐 und das frühere Paarlemma.

## 0. Ergebnis

| Satz | Urteil | Befund |
|---|---|---|
| A – Monotonie | trägt | Stützengleichheit und Quotienteninjektion korrekt |
| B – Schnittbudget | trägt | Unter der vorausgesetzten Normierung $\sigma_f(\Omega)=0$ |
| C – Kollapslemma | trägt mit Reparatur | Paarformel benötigt unabhängige Spalten; Additivität korrekt |
| D – Keimlemma | trägt mit Reparatur | Kleine Fälle unvollständig genannt, Fall $(4,3,2)$ zu knapp begründet |

**hergeleitet (Prosa)** — Die Abbruchregel bei Satz A greift nicht. Der zentrale Monotoniesatz ist korrekt. Ich finde auch keinen grundsätzlichen Einwand gegen das Keimlemma, wohl aber reparaturbedürftige Stellen in dessen Beweis.

## 1. Satz A – Monotonie von $x$

**Urteil: trägt.**

**übernommen (Quelle)** — Der Fächerraum $N_c$ besteht aus Relationen zwischen Eckzeilen an einem festen farbigen Punkt $c$. Jeder Term besitzt drei Eckelemente und einen vierten Erzeuger zur Ergänzung von $W_t$.

**hergeleitet (Prosa)** — Entscheidend ist, dass die Fächer als formale Relationen betrachtet werden, also als Koeffizientenvektoren im Raum $K^{4\ell}$, nicht als Elemente des Zielraums der Erzeuger.

Jede der drei Eckkoordinaten eines Terms gehört genau einem farbigen Punkt. Verschiedene Fächerräume benutzen daher disjunkte formale Koordinaten, selbst wenn ihre geometrischen Träger gemeinsame Terme besitzen.

Insbesondere können sich Beiträge verschiedener Fächerräume außerhalb von $\Omega'$ nicht gegenseitig aufheben.

Für die kanonische Einbettung durch Nullfortsetzung gilt deshalb tatsächlich

$$
\begin{aligned}
\mathrm{Fan}\cap K^{4\ell'}
&=\bigoplus_c\left(N_c\cap K^{\Omega_c\cap\Omega'}\right)\\
&=\bigoplus_c N'_c\\
&=\mathrm{Fan}'.
\end{aligned}
$$

Die Abbildung

$$
\mathrm{Rel}'/\mathrm{Fan}'\longrightarrow\mathrm{Rel}/\mathrm{Fan}
$$

hat somit trivialen Kern.

Daraus folgt unmittelbar

$$\boxed{x(\Omega')\le x(\Omega).}$$

**hergeleitet (Prosa)** — Auch die Möglichkeit, dass beim Übergang zum Teilkern der Zeilenraum neu als Quotient aufgebaut wird, verursacht hier kein Problem: Die verkürzten Fächerrelationen bleiben gültige Relationen des ursprünglichen Zeilenraums. Eine zusätzliche Identifikation von Fächerklassen entsteht dadurch nicht.

**Erster fehlerhafter Schritt:** keiner.

Die von Fable behauptete Stützengleichheit ist gerade wegen der disjunkten formalen Eckkoordinaten korrekt.

## 2. Satz B – Schnittbudget

**Urteil: trägt.**

**übernommen (Quelle)** — In der Klasse 𝔐 gilt

$$N_c=M|_{\Omega_c}.$$

Die Wörter in $N_c$ werden durch Linearformen auf dem lokalen Spaltenraum $V_c$ beschrieben.

**hergeleitet (Prosa)** — Die Verkürzung auf $\Omega\setminus T$ entspricht exakt der Forderung, dass die betreffende Linearform auf $V_c^T$ verschwindet. Daher ist der lokale Dimensionsverlust $\dim V_c^T$.

Analog ist der Verlust im globalen Gewichtsraum der Rang der Spalten aus $T$.

Beide Dimensionsformeln tragen:

$$D'=D-\rho(T),\qquad e'=e-\operatorname{rk}(T).$$

Einsetzen in die Definition von $\sigma_f$ liefert allgemein

$$\boxed{\sigma_f(\Omega\setminus T)=\sigma_f(\Omega)+b(T).}$$

Für die betrachteten dichten Kandidaten mit $\sigma_f(\Omega)=0$ ist dies genau Fables Formel.

Zusammen mit Satz A ergibt sich für einen Block

$$s(\Omega\setminus T)=b(T).$$

**hergeleitet (Prosa)** — Eine wichtige Präzisierung des Geltungsbereichs: Die Klasse 𝔐 allein impliziert noch nicht $\sigma_f(\Omega)=0$. Diese Normierung muss ausdrücklich vorausgesetzt werden. Ohne sie gelten weder die angegebene Budgetgleichheit noch $b(\Omega)=0$ allgemein.

**Erster fehlerhafter Schritt:** im beabsichtigten normierten Rahmen keiner. Außerhalb dieses Rahmens wäre die erste Gleichsetzung von $\sigma_f(\Omega\setminus T)$ und $b(T)$ nicht gerechtfertigt.

## 3. Satz C – Kollapslemma

**Urteil: trägt mit Reparatur.**

### 3.1 Tripelformel

**hergeleitet (Prosa)** — Die Tripelformel trägt. Fable setzt hier ausdrücklich voraus, dass die Spalten der betrachteten Terme unabhängig sind.

Damit ist der Übergang von den Koeffizienten $\lambda_{t,c}$ zu

$$w_c=\sum_t\lambda_{t,c}a_t$$

injektiv. Die Punktbedingungen nach dem Schnitt sind tatsächlich äquivalent zu

$$w_c\in W\cap V_c^T.$$

Die Summenbedingung auf den Termen entspricht wegen der Spaltenunabhängigkeit genau

$$\sum_{c\in\tau}w_c=0.$$

Es geht dabei um Schlupfformen, die vollständig auf den angegebenen Termen getragen sind. In diesem Sinn ist die Dimensionsbeschreibung exakt.

### 3.2 Paarformel

**hergeleitet (Prosa)** — Hier liegt der erste unvollständige Schritt von Satz C.

Fable behauptet den exakten Verlust

$$\dim(W_\Gamma\cap V_c^T\cap V_d^T),$$

ohne wie beim Tripel die Unabhängigkeit der Spalten auf $\Gamma$ vorauszusetzen.

Bei abhängigen Spalten ist der Übergang von den Termkoeffizienten zu ihrem gewichteten Summenvektor nicht injektiv. Sein Kern liefert zusätzliche lokale Schlupfformen, die in Fables Formel nicht enthalten sind.

Die vollständige Dimensionsbeschreibung lautet, nach der üblichen Normierung der Geradenkoordinaten,

$$
\begin{aligned}
L_\Gamma={}&|\Gamma|-\dim W_\Gamma\\
&+\dim(W_\Gamma\cap V_c^T\cap V_d^T).
\end{aligned}
$$

Fables Ausdruck ist also stets eine Untergrenze für den lokalen Verlust, aber nicht ohne Weiteres dessen exakter Wert.

**Reparatur:** Entweder die Unabhängigkeit der Spalten ausdrücklich voraussetzen oder die Formel als Untergrenze formulieren.

Bei einem tatsächlichen Block folgt die benötigte Unabhängigkeit bereits aus dem früheren Paarlemma. Für die Untersuchung von Kandidaten mit $x>0$ darf man sie jedoch nicht stillschweigend übernehmen.

### 3.3 Additivität der lokalen Verluste

**hergeleitet (Prosa)** — Dieser Teil trägt vollständig.

Seien $L_1,\ldots,L_j$ die lokalen Schlupfformräume zu termdisjunkten Tripeln und Paaren. Sie liegen sämtlich im globalen Schlupfformraum des Teilkerns.

Da ihre Termträger disjunkt sind, ist die Summe direkt:

$$L_1+\cdots+L_j=L_1\oplus\cdots\oplus L_j.$$

Folglich gilt

$$s(\Omega\setminus T)\ge\sum_i\dim L_i.$$

Dass zwei lokale Räume gemeinsame farbige Punkte benutzen können, schadet nicht. Ausschlaggebend sind ihre Termkoordinaten und nicht die Punktmengen.

Mit den Sätzen A und B folgt im normierten Rahmen sogar unmittelbar die von Fable benötigte Konsequenz:

$$\boxed{x(\Omega)\ge\sum_i\dim L_i-b(T).}$$

**Erster fehlerhafter Schritt:** die als exakte Gleichheit formulierte Paarformel ohne Unabhängigkeitsvoraussetzung.

Die Additivität ist dagegen nicht reparaturbedürftig.

## 4. Satz D – Keimlemma

**Urteil: trägt mit Reparatur.**

### 4.1 Ausgangsbedingungen

**hergeleitet (Prosa)** — Aus Reinheit, einem Gewicht und Budget 1 folgen die im Beweis verwendeten Punktzahlen:

$$p=\ell'+1.$$

Jeder farbige Punkt muss mindestens zwei Terme und mindestens zwei verschiedene Geraden tragen.

Wegen $x=0$ und Budget 1 ist der Schlupfformraum eindimensional. Zwei unabhängige lokale Schlupfformen sind daher ausgeschlossen.

Für die Argumentation mit verschiedenen Termpaaren sollte ausdrücklich festgehalten werden, dass alle Gewichtsspalten des betrachteten Teilkerns ungleich null sind. Das folgt hier aus den Voraussetzungen: Ein Term mit Nullspalte würde für sich bereits zwei Schlupfformen liefern.

Damit sind die lokalen Schlupfformen verschiedener Paare unabhängig, sobald ihre Zweierträger verschieden sind. Hierfür genügt bereits die Verschiedenheit der Träger; vollständige Termdisjunktheit ist bei zwei solchen eindimensionalen Räumen nicht erforderlich.

### 4.2 Vollständigkeit der Punktverteilungen

**hergeleitet (Prosa)** — Bis auf Farbvertauschung gilt für die drei Punktzahlen

$$p_1+p_2+p_3=\ell'+1,\qquad 1\le p_i\le\lfloor\ell'/2\rfloor.$$

Damit erhält man vollständig:

| $\ell'$ | Mögliche Punktverteilungen | Befund |
|---:|---|---|
| 1 | keine | ausgeschlossen |
| 2 | $(1,1,1)$ | ausgeschlossen |
| 3 | keine | ausgeschlossen |
| 4 | $(2,2,1)$ | ausgeschlossen |
| 5 | $(2,2,2)$ | ausgeschlossen |
| 6 | $(3,3,1),(3,2,2)$ | ausgeschlossen |
| 7 | $(3,3,2)$ | ausgeschlossen |
| 8 | $(4,4,1),(4,3,2),(3,3,3)$ | nur letzter Fall bleibt |

Fable nennt insbesondere den Fall $\ell'=2$ mit $(1,1,1)$ nicht. Auch die Unmöglichkeit der Verteilungen bei $\ell'=1,3$ wird nicht ausdrücklich behandelt.

Das ist eine formale Unvollständigkeit, aber kein Gegenbeispiel.

### 4.3 Prüfung der Ausschlüsse

**hergeleitet (Prosa)** — Die Fälle mit einer einzigen Ecke in einer Farbe sind ausgeschlossen: Jeder Punkt einer anderen Farbe liegt dann zusammen mit dieser festen Ecke stets auf derselben geometrischen Geraden. Das widerspricht der Forderung nach zwei verschiedenen Geraden.

Damit sind auch die von Fable nicht eigens behandelten kleinen Fälle erledigt.

Für die übrigen Fälle:

| Verteilung | Gegenlesung |
|---|---|
| $(2,2,2)$ | Trägt. Ein Grad-3-Punkt erzwingt zwei verschiedene Paare. |
| $(3,2,2)$ | Trägt. Die Grad-2-Punkte haben Diagonal- oder Gegendiagonaltyp. Zwei gleiche Typen erzwingen zwei Paare. |
| $(3,3,2)$ | Trägt. Grad-3-Zeile und Grad-3-Spalte liefern verschiedene Paare, sofern kein Doppeltripel vorliegt. |
| $(4,3,2)$ | Reparaturbedürftig. Der Verweis „auf dieselbe Art“ reicht als Begründung nicht aus. |

### 4.4 Der kritische Fall $(4,3,2)$

**hergeleitet (Prosa)** — Fables Ausschluss ist an dieser Stelle zu knapp, aber die verwendete kombinatorische Argumentation lässt sich vervollständigen.

Alle vier Punkte der ersten Farbe haben Grad genau zwei. An jedem müssen die beiden Terme verschiedene Punkte der dritten Farbe benutzen; andernfalls lägen sie auf derselben Geraden.

Somit tragen beide Punkte der dritten Farbe jeweils vier Terme. Diese vier Terme verteilen sich jeweils auf nur drei Punkte der zweiten Farbe.

Bei jedem der beiden Punkte der dritten Farbe muss daher ein Termpaar mit gemeinsamem Punkt der zweiten Farbe vorkommen.

Die beiden resultierenden Paare sind termdisjunkt, da sie verschiedene Punkte der dritten Farbe besitzen. Ihre Schlupfformen sind unabhängig. Das widerspricht Budget 1 und $x=0$.

**hergeleitet (Prosa)** — Damit bleibt für acht Terme tatsächlich nur

$$(3,3,3).$$

Der Satz behauptet lediglich diese notwendige Punktverteilung, nicht, dass jede Anordnung auf neun Punkten einen zulässigen Keim ergibt. In dieser Hinsicht ist seine Aussage angemessen begrenzt.

**Erster fehlerhafter Schritt:** Die pauschale Behandlung von $\ell'\le4$ allein anhand der Verteilung $(2,2,1)$. Der erste substantiell zu ergänzende Ausschluss ist anschließend der Fall $(4,3,2)$.

## 5. Schlussbewertung für Fable

**hergeleitet (Prosa)** — Die logische Hauptkette bleibt nach den angegebenen Reparaturen erhalten:

- **A – Teilkern-Monotonie:** trägt.
- **B – Exaktes Schnittbudget:** bei formaler Normierung auf null.
- **C – Lokale Kollapsverluste:** Paarformel präzisieren; Additivität gesichert.
- **D – Mindestens acht Keimterme:** Fallunterscheidung vervollständigen.

**offen** — Weiterhin unbeantwortet bleibt, ob jeder hinreichend kleine Kandidat einen solchen reinen Ein-Gewichts-Teilkern mit Budget 1 enthalten muss. Die Gegenlesung liefert insbesondere keine allgemeine Schranke $\ell\ge14$.

**Gesamturteil:** Kein struktureller Einbruch der Argumentation. Satz A ist belastbar, die Additivität in Satz C ist korrekt, und Satz D lässt sich innerhalb des vorhandenen Beweisansatzes vervollständigen. Die wichtigste Korrektur betrifft die exakte Paarformel bei abhängigen Spalten.

Keine numerische Rechnung, keine Kernsuche, keine Lean-Arbeit, keine Repository-Änderung.
