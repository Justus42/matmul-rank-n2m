> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.3-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 18.12.2026, 19:13
> - Batch: Auftrag openrouter:batch-1797616050-F4JM3rmFZePRcO1LxuxL, abgegeben 18.12.2026, 18:47, fertig 18.12.2026, 18:50
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 17.173 · Ausgabe 18.797 (davon Denken 10.281) · gesamt 35.970
> - Kosten laut OpenRouter: 0,44 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

# Eine Schranke für die Einsparung durch projektive Konfigurationskerne

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| **Jede Einsparung von \(k\) Produkten gegenüber \(5m\) verlangt mindestens \(2k\) unabhängige, nicht auf Kegelschnitte lokalisierbare Richtungen im rechten Auswertungsraum.** | hergeleitet, §§1–3 | Unabhängiges Gegenlesen der Dimensionsrechnung. |
| Sind die rechten Auswertungen durch Teilräume erzeugt, deren linke Richtungen jeweils auf höchstens zwei projektiven Geraden liegen, so gilt \(r\ge 5m\). Die Geradenpaare dürfen von Teilraum zu Teilraum wechseln. | hergeleitet, §3 | Keiner innerhalb dieser Klasse. |
| Für Dreiecksnetze gibt es eine Schranke durch die Dimensionen der dreifachen Schnitte bestimmter Zeilenräume. Bei höchstens einer gemeinsamen Richtung pro Dreieck gilt \(r\ge 5m-T/2\), wobei \(T\) die Anzahl der Dreiecke ist. | hergeleitet, §4 | Abgleich der ausdrücklich formulierten Voraussetzungen mit den Kernkonstruktionen des Anhangs. |
| **Die Steigung \(54/11\) lässt sich nicht unterschreiten, solange die nicht lokalisierbare Dimension höchstens \(2m/11\) beträgt.** Insbesondere genügt es nicht, einen solchen Kern durch weitere lokal erzeugte Auswertungen zu vergrößern. | hergeleitet, §§3–5 | Bestimmung dieser Dimension für mögliche Nachfolger des 108-Term-Kerns. |
| Die Zahlen des Neun-Punkte-Netzes treffen die Dreiecksschranke genau: \(99\) Spalten, \(18\) Dreiecke, \(9\) eingesparte Produkte. | gerechnet, §5 | Die Zahlen allein implizieren nicht die erforderliche Dreiecksstruktur des rechten Auswertungsraums. |
| Eine Konstruktion unter \(54/11\) beziehungsweise unter \(79/16\) über \(\mathbb F_2\). | offen | Keine solche Konstruktion in diesem Bericht. |

**hergeleitet.** Ich verfolge die im Auftrag angebotene Alternative. Das Hindernis beruht auf dem Wachstum eines durch die linken projektiven Richtungen erzeugten Raums vom ersten zum zweiten Polynomgrad. Es gilt für beliebige exakte bilineare Algorithmen; die Spezialisierung auf Konfigurationskerne erfolgt erst anschließend.

**übernommen (Quelle: `eintragstext-pappus.md`, I.2–I.3).** Der bisherige obere Koeffizient \(54/11\) kommt aus einem Algorithmus mit \(486\) Produkten auf \(99\) Spalten. Sein Kern hat \(108\) Terme, \(18\) Dreiecksatome und \(27\) Umleitungspaare.

**offen.** Der Anhang enthält weder die Definition des gepaarten Systems noch die linearen Abbildungen seines Vervollständigungssatzes. Ich identifiziere deshalb die nachfolgend definierte Dreiecksklasse nicht ohne weitere Prüfung mit der gesamten Klasse aus `Kernsatz`.

---

## 1. Das Hindernis in koordinatenfreier Kurzform

**hergeleitet.** Sei eine exakte Zerlegung mit \(r\) Produkten gegeben. Schreibe

\[
k=5m-r.
\]

Zu der Zerlegung konstruiere ich einen \(m\)-dimensionalen Raum \(U\subseteq F^r\) sowie \(r\) projektive Punkte

\[
p_1,\ldots,p_r\in\mathbb P^2(F)
\]

über einem geeigneten Erweiterungskörper \(F\) von \(K\).

**hergeleitet.** Nach einer gemeinsamen projektiven Koordinatenwahl seien

\[
p_i=(1:x_i:y_i).
\]

Schreibe \(X=\operatorname{diag}(x_i)\) und \(Y=\operatorname{diag}(y_i)\). Die ersten drei Räume der zugehörigen Wachstumsfolge sind

\[
\begin{aligned}
H_0&=U,\\
H_1&=U+XU+YU,\\
H_2&=U+XU+YU+X^2U+XYU+Y^2U.
\end{aligned}
\]

**hergeleitet.** Die zentrale notwendige Bedingung lautet

\[
\boxed{
2k\le
\dim H_2-2\dim H_1+\dim H_0.
}
\tag{1}
\]

**hergeleitet.** Eine Einsparung verlangt also eine positive zweite Differenz der Dimensionsfolge. Genauer: Für jedes eingesparte Produkt muss der Dimensionszuwachs im zweiten Grad denjenigen im ersten Grad um zwei übertreffen.

**hergeleitet.** Für einen projektiven Kegelschnitt \(Q\), einschließlich reduzibler Kegelschnitte und Doppelgeraden, definiere

\[
U_Q=
\{u\in U:\ u_i=0\text{ für alle }p_i\notin Q\}.
\]

Setze

\[
U_{\mathrm{lok}}=\sum_Q U_Q,
\qquad
\tau=\dim(U/U_{\mathrm{lok}}).
\]

**hergeleitet.** Die zweite Hälfte des Arguments ergibt

\[
\boxed{
\dim H_2-2\dim H_1+\dim H_0
\le \tau.
}
\tag{2}
\]

**hergeleitet.** Zusammengenommen:

\[
\boxed{
r\ge 5m-\frac{\tau}{2}.
}
\tag{3}
\]

**hergeleitet.** Der entscheidende Punkt an (2) ist, dass nicht ein einziger Kegelschnitt die gesamte Konfiguration enthalten muss. Jeder Erzeuger des lokalen Unterraums darf seinen eigenen Kegelschnitt benutzen.

---

## 2. Herleitung der quadratischen Wachstumsschranke aus Brent

### 2.1 Normalisierung der Zerlegung

**hergeleitet.** Schreibe die Zerlegung als

\[
AB=\sum_{j=1}^r\alpha_j(A)\beta_j(B)C_j.
\]

Definiere die linearen Abbildungen

\[
\mathcal B(B)=(\beta_j(B))_{j=1}^r,
\qquad
W(c)=\sum_{j=1}^rc_jC_j
\]

sowie die Diagonalmatrizen

\[
D(A)=\operatorname{diag}_j(\alpha_j(A)).
\]

Dann lautet die vollständige Brent-Identität

\[
WD(A)\mathcal B(B)=AB.
\tag{4}
\]

**hergeleitet.** Für die untere Schranke dürfen wir die Skalare auf einen unendlichen Erweiterungskörper \(F\) erweitern. Die gegebene Zerlegung behält ihre Anzahl von Termen. Entferne zunächst Nullterme.

**hergeleitet.** Wähle Basen der beiden kleinen Faktoren so, dass \(D(E_{00})\) invertierbar ist. Dies ist möglich, weil für jeden nicht verschwindenden linken Faktor die Bedingung

\[
\alpha_j(vw^\top)\ne0
\]

eine nichtleere offene Bedingung an das Paar \((v,w)\) ist und nur endlich viele solche Bedingungen vorliegen.

**hergeleitet.** Durch Multiplikation der rechten Linearformen mit den Diagonaleinträgen von \(D(E_{00})\) und entsprechende Division der linken Linearformen erhalten wir die Normalisierung

\[
D(E_{00})=I.
\]

Setze

\[
\begin{array}{lll}
D(E_{00})=I,&D(E_{10})=X,&D(E_{20})=Y,\\
D(E_{01})=Z,&D(E_{11})=X',&D(E_{21})=Y'.
\end{array}
\]

**hergeleitet.** Alle sechs Matrizen sind diagonal. Insbesondere kommutieren sie miteinander.

**hergeleitet.** Schreibe für \(u\in F^m\)

\[
U(u)=\mathcal B
\begin{pmatrix}0\\u^\top\end{pmatrix},
\qquad
V(u)=\mathcal B
\begin{pmatrix}u^\top\\0\end{pmatrix}.
\]

Im Folgenden bezeichnet \(U\) auch das Bild der ersten dieser Abbildungen.

**hergeleitet.** Mit \(\iota_i(u)=e_i u^\top\) gibt (4) die Identitäten

\[
\begin{array}{lll}
WU=0,&WXU=0,&WYU=0,\\
WV=\iota_0,&WXV=\iota_1,&WYV=\iota_2,\\
WZU=\iota_0,&WX'U=\iota_1,&WY'U=\iota_2.
\end{array}
\tag{5}
\]

**hergeleitet.** Insbesondere ist \(U\) injektiv und \(W\) surjektiv. Daher gilt

\[
\dim U=m,
\qquad
\dim\ker W=r-3m=2m-k.
\tag{6}
\]

### 2.2 Der Raum der zusätzlichen Relationen

**hergeleitet.** Setze

\[
J=U+XU+YU=H_1,
\qquad
\dim J=m+s.
\]

Nach (5) gilt \(J\subseteq\ker W\).

**hergeleitet.** Betrachte die Abbildung

\[
G(u)=V(u)-ZU(u).
\]

Sie erfüllt \(WG=0\). Definiere

\[
E=\{u\in F^m:G(u)\in J\}.
\]

**hergeleitet.** Die induzierte Abbildung

\[
F^m\longrightarrow \ker W/J
\]

hat einen Zielraum der Dimension

\[
(2m-k)-(m+s)=m-k-s.
\]

Daraus folgt

\[
\boxed{\dim E\ge s+k.}
\tag{7}
\]

**hergeleitet.** Nun betrachte die Paare

\[
P=
\{(u,v)\in E^2:XU(u)+YU(v)\in U\}.
\]

Die Bedingung an das Paar liegt in \(J/U\), einem Raum der Dimension \(s\). Folglich

\[
\begin{aligned}
\dim P
&\ge 2\dim E-s\\
&\ge s+2k.
\end{aligned}
\tag{8}
\]

### 2.3 Die entscheidende Injektion

**hergeleitet.** Definiere

\[
\begin{aligned}
\Phi:P&\longrightarrow H_2/J,\\
(u,v)&\longmapsto XG(u)+YG(v)\pmod J.
\end{aligned}
\tag{9}
\]

Diese Abbildung ist wohldefiniert, weil \(G(u),G(v)\in J\).

**hergeleitet.** Ich zeige, dass \(\Phi\) injektiv ist. Sei dazu \((u,v)\in\ker\Phi\). Wegen \((u,v)\in P\) gibt es ein \(w\in F^m\) mit

\[
XU(u)+YU(v)=U(w).
\]

Mit der Kommutativität der Diagonalmatrizen erhalten wir

\[
\begin{aligned}
XG(u)+YG(v)
&=XV(u)+YV(v)\\
&\quad-Z\bigl(XU(u)+YU(v)\bigr)\\
&=XV(u)+YV(v)-ZU(w).
\end{aligned}
\]

**hergeleitet.** Die linke Seite liegt nach Voraussetzung in \(J\), wird also von \(W\) annulliert. Auf die rechte Seite angewandt liefert (5)

\[
0=\iota_1(u)+\iota_2(v)-\iota_0(w).
\]

Die drei Summanden stehen in verschiedenen Ausgabezeilen. Deshalb

\[
u=v=w=0.
\]

**hergeleitet.** Damit folgt aus (8) und (9)

\[
\dim(H_2/J)\ge s+2k.
\]

Wegen \(s=\dim H_1-\dim H_0\) ist dies genau

\[
\boxed{
\dim H_2-2\dim H_1+\dim H_0\ge2k.
}
\tag{10}
\]

**hergeleitet.** In dieser Herleitung wird weder die Minimalität der Zerlegung noch eine Charakteristikannahme benötigt. Insbesondere ist der Faktor zwei eine ganzzahlige Dimensionszählung, keine Division durch ein Körperelement.

---

## 3. Warum Kegelschnitte das zusätzliche Wachstum verhindern

### 3.1 Zwei generische Geraden

**hergeleitet.** Für diesen Abschnitt genügt ein beliebiger Raum \(U\subseteq F^r\) der Dimension \(m\) und ein beliebiges Paar von Diagonalmatrizen \(X,Y\). Die Brent-Identität wird erst wieder bei der Kombination mit (10) benötigt.

**hergeleitet.** Wähle zwei generische Skalare \(a,b\), nötigenfalls als algebraisch unabhängige Unbestimmte über \(F\), und setze

\[
L=X-aI,\qquad M=Y-bI.
\]

Wir können \(L\) und \(M\) als invertierbar annehmen.

**hergeleitet.** Betrachte den Unterraum

\[
N=LJ+MJ\subseteq H_2.
\]

Wegen der Kommutativität gilt

\[
LMU\subseteq LJ\cap MJ.
\]

Da \(LM\) invertierbar ist, hat dieser Schnitt mindestens Dimension \(m\).

**hergeleitet.** Also

\[
\boxed{\dim N\le2\dim J-m.}
\tag{11}
\]

**hergeleitet.** Andererseits gilt

\[
H_2=N+U.
\tag{12}
\]

Denn modulo \(N\) kann man auf Vektoren aus \(U\) jedes \(X\) durch \(aI\) und jedes \(Y\) durch \(bI\) ersetzen, auch bei Monomen zweiten Grades.

**hergeleitet.** Präziser gilt für jedes Polynom \(q\) vom Gesamtgrad höchstens zwei und jedes \(u\in U\)

\[
q(X,Y)u\equiv q(a,b)u\pmod N.
\tag{13}
\]

### 3.2 Lokale Erzeuger verschwinden im Quotienten

**hergeleitet.** Sei \(u\in U_Q\), wobei der projektive Kegelschnitt \(Q\) in unserer affinen Karte durch ein nicht verschwindendes Polynom \(q(x,y)\) vom Grad höchstens zwei gegeben ist.

Nach der Definition von \(U_Q\) gilt

\[
q(X,Y)u=0.
\]

**hergeleitet.** Mit (13) folgt

\[
q(a,b)u\in N.
\]

Die generische Wahl von \(a,b\) stellt sicher, dass \(q(a,b)\ne0\). Folglich

\[
u\in N.
\]

**hergeleitet.** Dies gilt gleichzeitig für alle über dem ursprünglichen Erweiterungskörper definierten Kegelschnitte. Alternativ genügt es, endlich viele lokale Erzeuger des Raums \(U_{\mathrm{lok}}\) auszuwählen und deren endlich viele Kegelschnitte zu berücksichtigen.

Damit

\[
U_{\mathrm{lok}}\subseteq U\cap N.
\tag{14}
\]

**hergeleitet.** Nach (11), (12) und (14) ergibt sich

\[
\begin{aligned}
\dim H_2
&=\dim N+\dim U-\dim(U\cap N)\\
&\le 2\dim J-m+m-\dim U_{\mathrm{lok}}\\
&=2\dim J-m+\tau.
\end{aligned}
\]

Also

\[
\boxed{\dim H_2-2\dim H_1+m\le\tau.}
\tag{15}
\]

### 3.3 Die Schranke für beliebige Algorithmen

**hergeleitet.** Die Kombination von (10) und (15) liefert den angekündigten Satz.

> **hergeleitet — Kegelschnitt-Hindernis.**  
> Für jede exakte bilineare Zerlegung von \(\langle3,2,m\rangle\) mit \(r\) Termen und für jede zulässige Normalisierung aus §2 gilt
> \[
> \boxed{
> 2(5m-r)\le
> \dim\left(U\Big/\sum_Q U_Q\right).
> }
> \tag{16}
> \]
> Die Summe läuft über die projektiven Kegelschnitte der normalisierten linken Punktekonfiguration.

**hergeleitet.** Daraus ergeben sich unmittelbar drei für die Konstruktion relevante Spezialfälle.

| Struktur des rechten Auswertungsraums | Konsequenz |
|---|---:|
| \(U\) wird von Auswertungsvektoren erzeugt, die jeweils auf einem Kegelschnitt getragen sind. | \(r\ge5m\) |
| \(U\) wird modulo \(d\) Dimensionen von solchen Vektoren erzeugt. | \(r\ge5m-\lfloor d/2\rfloor\) |
| Mindestens \(9m/11\) Dimensionen von \(U\) sind so erzeugbar. | \(r\ge54m/11\) |

**hergeleitet.** Ein Geradenpaar ist ein Kegelschnitt. Insbesondere können beliebig viele lokale Teilräume, die jeweils auf einem eigenen Geradenpaar leben, gemeinsam keine Einsparung erzeugen, solange sie den gesamten Raum \(U\) aufspannen.

**hergeleitet.** Dies ist stärker als die Aussage, dass eine globale Konfiguration auf zwei Geraden keine Einsparung gestattet. Die Vereinigung aller verwendeten Geradenpaare darf eine beliebig große projektive Konfiguration sein.

### 3.4 Eine rein incidence-theoretische Variante

**hergeleitet.** Stelle die linken Linearformen durch Matrizen \(A_j\in F^{3\times2}\) dar:

\[
\alpha_j(A)=\operatorname{tr}(A_j^\top A).
\]

Für die in §2 gewählte erste innere Richtung \(x\in F^2\) ist der zugehörige projektive Punkt vor der abschließenden Koordinatenwahl

\[
p_j=[A_jx].
\]

**hergeleitet.** Hat \(A_j\) Rang eins, ist dieser Punkt unabhängig von der generischen Wahl von \(x\). Hat \(A_j\) Rang zwei, bewegt er sich auf der projektiven Geraden

\[
\mathbb P(\operatorname{im}A_j).
\]

**hergeleitet.** Sei nun ein rechter Auswertungsvektor nur auf Termen getragen, deren linke Bildräume jeweils in einer von zwei festen projektiven Geraden liegen. Dann ist dieser Vektor für jede zulässige Wahl von \(x\) kegelschnittlokal.

**hergeleitet.** Damit lässt sich die einfachste Form des Hindernisses bereits vor einer konkreten Parametrisierung der Punkte testen. Man benötigt lediglich die Geradenzuordnung der linken Faktoren und die Trägerstruktur der rechten Auswertungen.

---

## 4. Spezialisierung auf Dreiecksnetze

### 4.1 Die relevante Größe eines Dreiecks

**hergeleitet.** Betrachte ein Dreieck aus drei projektiven Geraden

\[
\ell_1,\ell_2,\ell_3.
\]

Sei \(D\subseteq U\) ein Teilraum, dessen Vektoren sämtlich auf Termen mit

\[
p_j\in\ell_1\cup\ell_2\cup\ell_3
\]

getragen sind.

**hergeleitet.** Definiere die exklusiven Seitenmengen

\[
S_i=
\left\{
j:p_j\in\ell_i,\ 
p_j\notin\bigcup_{h\ne i}\ell_h
\right\}.
\]

Punkte an den Ecken gehören damit zu keiner exklusiven Seitenmenge.

**hergeleitet.** Bezeichne mit

\[
\rho_i:D\longrightarrow F^{S_i}
\]

die jeweilige Koordinatenprojektion.

**hergeleitet.** Jeder Vektor aus \(\ker\rho_i\) ist auf den beiden anderen Geraden getragen. Deshalb

\[
\ker\rho_1+\ker\rho_2+\ker\rho_3
\subseteq D\cap U_{\mathrm{lok}}.
\tag{17}
\]

**hergeleitet.** Der mögliche Beitrag dieses Dreiecks zur nicht lokalen Dimension ist folglich höchstens

\[
c(D)=
\dim\frac{D}
{\ker\rho_1+\ker\rho_2+\ker\rho_3}.
\tag{18}
\]

**hergeleitet.** Durch Dualisieren erhält man die praktisch günstigere Formel

\[
\boxed{
c(D)=
\dim\left(
\operatorname{im}\rho_1^*
\cap
\operatorname{im}\rho_2^*
\cap
\operatorname{im}\rho_3^*
\right).
}
\tag{19}
\]

**hergeleitet.** Die drei Bilder in (19) sind gewöhnliche Zeilenräume von drei Matrizen. Die Größe \(c(D)\) lässt sich daher ausschließlich durch lineare Algebra bestimmen.

### 4.2 Eine Schranke für ein ganzes Netz

**hergeleitet.** Angenommen, der rechte Auswertungsraum des vollständigen Algorithmus lässt sich schreiben als

\[
U=D_0+\sum_{t=1}^T D_t,
\tag{20}
\]

wobei \(D_0\subseteq U_{\mathrm{lok}}\) und jedes \(D_t\) auf einem eigenen Dreieck getragen ist. Die Summe muss nicht direkt sein.

**hergeleitet.** Sei \(c_t=c(D_t)\). Aus (17)–(20) folgt

\[
\tau\le\sum_{t=1}^T c_t.
\]

Zusammen mit (16) ergibt das

\[
\boxed{
r\ge5m-
\left\lfloor
\frac12\sum_{t=1}^T c_t
\right\rfloor.
}
\tag{21}
\]

**hergeleitet.** Damit sind drei Fälle unterscheidbar:

| Dreiecksstruktur | Folgerung |
|---|---:|
| Kein gemeinsamer Zeilenraum aller drei exklusiven Seiten, also \(c_t=0\) für jedes \(t\). | \(r\ge5m\) |
| Höchstens eine gemeinsame Richtung pro Dreieck. | \(r\ge5m-\lfloor T/2\rfloor\) |
| Höchstens \(c\) gemeinsame Richtungen pro Dreieck. | \(r\ge5m-\lfloor cT/2\rfloor\) |

**hergeleitet.** Insbesondere ist die bloße Existenz vieler Dreiecke oder vieler Inzidenzen kein ausreichendes Dichtemaß. Für diese Schranke zählt, wie viele gemeinsame lineare Richtungen auf allen drei exklusiven Seiten tatsächlich vorhanden sind.

**hergeleitet.** Auch paarweise große Schnitte der drei Zeilenräume genügen nicht. Die rechte Seite von (19) verwendet den dreifachen Schnitt.

### 4.3 Die Schwelle \(54/11\)

**hergeleitet.** Für die Dreiecksklasse (20) ergibt sich aus (21) die notwendige Bedingung

\[
r<\frac{54}{11}m
\quad\Longrightarrow\quad
\boxed{
\sum_{t=1}^T c_t>\frac{2m}{11}.
}
\tag{22}
\]

**hergeleitet.** Im Spezialfall \(c_t\le1\) fordert dies

\[
T>\frac{2m}{11}
\qquad\Longleftrightarrow\qquad
\frac mT<\frac{11}{2}.
\tag{23}
\]

**hergeleitet.** Somit kommt eine Familie dieser Klasse mit durchschnittlich mindestens \(5{,}5\) Ausgabespalten pro Dreieck nicht unter \(54/11\).

**hergeleitet.** Eine solche Familie kann beliebig wachsen, ihre projektive Grundkonfiguration kann immer dichter werden und ihre Realisierung kann über einem beliebig großen Körper erfolgen. Solange (20), \(c_t\le1\) und \(m/T\ge11/2\) bestehen bleiben, ändert das die Schranke nicht.

---

## 5. Einordnung der bekannten Einsparungsblöcke

### 5.1 Notwendige nicht lokale Dimension

**übernommen (Quelle: `eintragstext-pappus.md`, I.2–I.3).** Für die folgenden Breiten sind Algorithmen mit den angegebenen Termzahlen im Anhang beschrieben.

**gerechnet.** Anwendung von (16) auf diese Termzahlen ergibt:

| Breite \(m\) | Produkte \(r\) | Einsparung \(k=5m-r\) | Notwendig: \(\tau\ge2k\) | Mindestanteil \(\tau/m\) |
|---:|---:|---:|---:|---:|
| 13 | 64 | 1 | 2 | \(15{,}38\,\%\) |
| 14 | 69 | 1 | 2 | \(14{,}29\,\%\) |
| 15 | 74 | 1 | 2 | \(13{,}33\,\%\) |
| 16 | 79 | 1 | 2 | \(12{,}50\,\%\) |
| 25 | 123 | 2 | 4 | \(16{,}00\,\%\) |
| 99 | 486 | 9 | 18 | \(18{,}18\,\%\) |

**hergeleitet.** Insbesondere muss der Algorithmus auf \(99\) Spalten mindestens \(18\) nicht lokalisierbare Dimensionen besitzen. Diese Aussage benötigt keine Annahme über seinen Aufbau aus Dreiecken.

### 5.2 Warum die Zahl 18 auffällt

**übernommen (Quelle: `eintragstext-pappus.md`, I.3, Width 99).** Der verwendete Kern besitzt genau \(18\) Dreiecksatome.

**gerechnet.** Für \(m=99\) und \(T=18\) ergibt die Schranke für eine gemeinsame Richtung pro Dreieck

\[
5m-\frac T2
=
495-9
=
486.
\]

Außerdem gilt

\[
\frac mT=\frac{99}{18}=\frac{11}{2}.
\]

**hergeleitet.** Falls sich der vervollständigte Algorithmus in der Form (20) mit \(c_t\le1\) darstellen lässt, sind sämtliche Ungleichungen

\[
18=2k
\le
\dim H_2-2\dim H_1+m
\le
\tau
\le
\sum_{t=1}^{18}c_t
\le18
\tag{24}
\]

Gleichheiten.

**hergeleitet.** In diesem Fall müsste insbesondere jedes einzelne Dreieck genau eine gemeinsame nicht lokale Richtung tragen, und diese \(18\) Richtungen müssten auch nach dem Zusammenfügen des Netzes modulo \(U_{\mathrm{lok}}\) unabhängig bleiben.

**offen.** Ob diese Voraussetzungen im konkreten gepaarten System erfüllt sind, lässt sich aus der Beschreibung der \(18\) Dreiecke und \(27\) Umleitungspaare allein nicht entscheiden. Insbesondere darf man die \(108\) Kernterme nicht mit dem rechten Auswertungsraum des vervollständigten Algorithmus verwechseln.

### 5.3 Welche nächste Verbesserung welche Dimension verlangen würde

**gerechnet.** Die folgende Tabelle enthält jeweils die größte ganzzahlige Produktzahl strikt unter \(54m/11\) und die nach (16) erforderliche Dimension.

| Breite \(m\) | Ziel \(r<54m/11\) | Erforderliches \(k\) | Erforderliches \(\tau\) |
|---:|---:|---:|---:|
| 21 | 103 | 2 | 4 |
| 25 | 122 | 3 | 6 |
| 32 | 157 | 3 | 6 |
| 43 | 211 | 4 | 8 |
| 54 | 265 | 5 | 10 |
| 65 | 319 | 6 | 12 |
| 76 | 373 | 7 | 14 |
| 87 | 427 | 8 | 16 |
| 98 | 481 | 9 | 18 |
| 99 | 485 | 10 | 20 |

**hergeleitet.** Für eine Verbesserung bei unveränderter Breite \(99\) reichen \(18\) nicht lokale Richtungen grundsätzlich nicht aus. Es sind mindestens \(20\) nötig.

**hergeleitet.** Eine andere Möglichkeit wäre, die neun Einsparungen auf \(98\) statt \(99\) Spalten unterzubringen. Dann änderte sich die hier geforderte Mindestdimension von \(18\) nicht.

**gerechnet.** Eine solche Konstruktion hätte

\[
\frac{481}{98}
=
4{,}908163\ldots
<
4{,}909090\ldots
=
\frac{54}{11}.
\]

**offen.** Die Dimensionsrechnung liefert diese Verkürzung nicht. Sie zeigt lediglich, dass sie im Gegensatz zur Verbesserung \(486\to485\) bei unveränderter Breite keine zusätzliche nicht lokale Dimension erzwingen würde.

---

## 6. Prüfvorschrift für vorhandene oder neue Koeffizientenzertifikate

**hergeleitet.** Für eine konkrete Zerlegung kann die stärkere, vor der Kegelschnittabschätzung liegende Größe

\[
\delta_2=\dim H_2-2\dim H_1+m
\]

mit drei gewöhnlichen Rangberechnungen bestimmt werden. Dafür muss man keine Kegelschnitte aufzählen.

### 6.1 Prüfung ohne affine Division

**hergeleitet.** Seien \(A_j\) die \(3\times2\)-Koeffizientenmatrizen der linken Faktoren und \(B_j\) die \(2\times m\)-Koeffizientenmatrizen der rechten Faktoren.

Arbeite über \(K(t)\) und setze

\[
x=\begin{pmatrix}1\\t\end{pmatrix},
\qquad
y=\begin{pmatrix}-t\\1\end{pmatrix}.
\]

Für jeden Term definiere

\[
a_j=A_jx\in K(t)^3,
\qquad
b_j=y^\top B_j\in K(t)^{1\times m}.
\]

**hergeleitet.** Bilde die Matrizen

\[
\begin{aligned}
M_0[j,:]&=b_j,\\
M_1[j,:]&=a_j^\top\otimes b_j,\\
M_2[j,:]&=
\bigl(
a_{j0}^2,\,
a_{j0}a_{j1},\,
a_{j0}a_{j2},\,
a_{j1}^2,\,
a_{j1}a_{j2},\,
a_{j2}^2
\bigr)\otimes b_j.
\end{aligned}
\tag{25}
\]

**hergeleitet.** Ihre Ränge sind die Dimensionen der drei Räume aus §1. Eine generische Basiswahl der drei Ausgabezeilen verändert die aufgespannten Monomräume nicht; die anschließende Normalisierung multipliziert die Zeilen lediglich mit invertierbaren Skalaren.

**hergeleitet.** Damit lautet der Test

\[
\boxed{
2(5m-r)
\le
\operatorname{rk}M_2
-2\operatorname{rk}M_1
+\operatorname{rk}M_0.
}
\tag{26}
\]

**hergeleitet.** Für eine vollständige Zerlegung gilt zusätzlich \(\operatorname{rk}M_0=m\).

### 6.2 Pseudocode

**hergeleitet.** Die folgende Prüfvorschrift verwendet exakte rationale Funktionen. `kron` bezeichnet das Kroneckerprodukt zweier Zeilenvektoren.

```python
def quadratic_growth(A, B, K):
    # A[j]: 3 x 2, B[j]: 2 x m
    # Rechnung im rationalen Funktionenkörper K(t)

    F = RationalFunctionField(K, "t")
    t = F.gen()

    x = vector(F, [1, t])
    y = vector(F, [-t, 1])

    rows0 = []
    rows1 = []
    rows2 = []

    for Aj, Bj in zip(A, B):
        a = Aj.change_ring(F) * x
        b = y * Bj.change_ring(F)

        q = vector(F, [
            a[0] * a[0],
            a[0] * a[1],
            a[0] * a[2],
            a[1] * a[1],
            a[1] * a[2],
            a[2] * a[2],
        ])

        rows0.append(b)
        rows1.append(kron(a, b))
        rows2.append(kron(q, b))

    h0 = matrix(F, rows0).rank()
    h1 = matrix(F, rows1).rank()
    h2 = matrix(F, rows2).rank()

    m = B[0].ncols()
    r = len(A)

    delta2 = h2 - 2*h1 + h0

    return {
        "h0": h0,
        "h1": h1,
        "h2": h2,
        "delta2": delta2,
        "saving": 5*m - r,
        "slack": delta2 - 2*(5*m - r),
    }
```

**hergeleitet.** Die Prüfung ist eine notwendige Bedingung, kein Ersatz für die Brent-Gleichungen. Insbesondere impliziert ein nichtnegativer Wert von `slack` noch keine Vervollständigung der beiden Eingabefaktoren durch geeignete Ausgabefaktoren.

**hergeleitet.** Über positiven Charakteristiken, einschließlich Charakteristik zwei, müssen die sechs quadratischen Monome in (25) genau in dieser Form benutzt werden. Eine Darstellung über polarisierte quadratische Formen mit verdoppelten Mischtermen wäre hier ungeeignet.

**offen.** Die Koeffizienten der Zertifikate liegen in den beiden Anhängen nicht vor. Daher sind die tatsächlichen Werte von \(\delta_2\) für die bekannten Blöcke hier nicht ausgerechnet.

---

## 7. Nebenfrage: Was ändert sich über \(\mathbb F_2\)?

**hergeleitet.** Das Hindernis (16) gilt unverändert über \(\mathbb F_2\). Der Übergang zu \(K(t)\) dient nur der Untersuchung einer bereits über \(K\) vorhandenen Zerlegung und ist keine Erweiterung des erlaubten Koeffizientenkörpers für die Konstruktion.

**gerechnet.** Eine Verbesserung gegenüber der binären Steigung \(79/16\) verlangt

\[
r<\frac{79}{16}m
\quad\Longrightarrow\quad
5m-r>\frac{m}{16}.
\]

Folglich ist notwendig

\[
\boxed{\tau>\frac m8.}
\tag{27}
\]

**hergeleitet.** Für ein binäres Dreiecksnetz entsprechend §4 mit höchstens einer gemeinsamen Richtung pro Dreieck wäre daher

\[
T>\frac m8
\]

notwendig.

**hergeleitet.** Die Zahl der projektiven Punkte in der Fano-Ebene allein liefert jedoch keine Schranke dieser Form für sämtliche binären Algorithmen. Die linken Faktoren vom Matrixrang zwei erzeugen nach der generischen inneren Auswertung bewegliche Punkte auf projektiven Geraden über \(\mathbb F_2(t)\); sie sind nicht auf die sieben konstanten Punkte der Fano-Ebene beschränkt.

**offen.** Ein genereller Nachteil von \(\mathbb F_2\) gegenüber größeren Körpern folgt daraus nicht. Insbesondere wäre es unzulässig, die beweglichen linken Punkte bei einer Inzidenzzählung einfach durch die sieben rationalen Fano-Punkte zu ersetzen.

---

## 8. Ergebnis und Abbruchpunkt

**hergeleitet.** Das identifizierte Hindernis für Konfigurationskerne ist die Schranke

\[
\boxed{
2(5m-r)
\ \le\
\underbrace{\dim H_2-2\dim H_1+m}_{\text{quadratisches Mehrwachstum}}
\ \le\
\underbrace{\dim(U/U_{\mathrm{lok}})}_{\text{nicht kegelschnittlokale Dimension}}.
}
\]

**hergeleitet.** Für die weitere Suche hat das drei konkrete Konsequenzen:

1. **Lokale Vergrößerung allein genügt nicht.** Werden zusätzliche rechte Auswertungsrichtungen ausschließlich auf Geradenpaaren oder allgemein auf Kegelschnitten erzeugt, können sie die für eine bessere Steigung erforderliche nicht lokale Dimension nicht selbst bereitstellen.

2. **Bei Dreieckskopplungen zählt der dreifache Schnitt.** Für die in §4 präzisierte Klasse verlangt eine Verbesserung gegenüber \(54/11\) eine Gesamtdimension der dreifachen Seitenraumschnitte von mehr als \(2m/11\).

3. **Der nächste Test am Neun-Punkte-Netz ist eine Gleichheitsprüfung.** Für den vollständigen Algorithmus sind die drei Ränge aus (25) zu bestimmen. Ergibt sich \(\delta_2=18\), dann besitzt dieser Algorithmus beim quadratischen Mehrwachstum keinerlei Reserve für eine zehnte Einsparung.

**offen.** Eine universelle Schranke \(L_K\ge54/11\) folgt daraus nicht. Ebenso wenig liegt hier eine neue obere Schranke vor. Die Reichweite des Hindernisses für die vorhandenen gepaarten Systeme hängt von der Struktur ihrer rechten Auswertungsräume ab.

**hergeleitet.** Damit ist der alternative Abbruchpunkt des Auftrags erreicht: eine explizite, aus der vollständigen Brent-Identität abgeleitete Schranke, die eine präzise Klasse lokal erzeugter Konfigurationsnetze an der Steigung \(54/11\) hindert und zugleich eine notwendige quantitative Bedingung für jeden darüber hinausgehenden Entwurf angibt.
