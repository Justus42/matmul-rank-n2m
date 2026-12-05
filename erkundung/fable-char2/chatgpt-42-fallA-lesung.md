Außerhalb der Stufen, ungeprüft, kein Status.

# C42 — Lesung von (N3), (N4) und der Gleichwertigkeit in §3 (ChatGPT)

> Abgelegt vom Begleitchat. Text von Justus aus der ChatGPT-App kopiert, gelesener Main-SHA laut Antwort `cb6cc6b`. **Beim Kopieren sind die Inline-Formeln verloren gegangen** (Lücken wie „Fixiere einen Summandenindex , …“); nur abgesetzte Formeln sind erhalten. Eine Fassung mit Formeln liegt bei Justus.

Gelesener Main-SHA: `cb6cc6b97093a908bbc2056cb002620498ccd6bf`

Ausschließlich die beiden genannten Dateien gelesen. Die Prüfung erfolgt durch symbolische Herleitung, ohne numerische Experimente.

### 1\. Ergebnisübersicht

| Prüfgegenstand                                   | Befund                                                       |
| ------------------------------------------------ | ------------------------------------------------------------ |
| (N3), Koszul-Elemente                            | Korrekt, einschließlich der Indexführung                     |
| (N4), Relation                                   | Korrekt                                                      |
| (N5), Kubikenauswertung                          | Normierungsfaktor fehlt in der Formulierung                  |
| (S) ⇔ Brent in Gestalt (N6)                      | Korrekt                                                      |
| Rang 44 ⇔ Y-Vollständigkeit und Kubikenbedingung | Korrekt unter der ersten Rangbedingung von (S)               |
| §3, gleichwertige Operatorform                   | Präzisierungsbedarf bei der Unabhängigkeit der Eigenlösungen |

Die beiden zentralen Formeln (N3) und (N4) enthalten keinen Indexfehler. Auch die beiden Rangbedingungen in (S) erfassen gemeinsam die Brent-Gleichungen. Die Einzelheiten und notwendigen Präzisierungen folgen.

### 2\. Nachrechnung von (N3)

hergeleitet (Prosa). Fixiere einen Summandenindex , unterdrücke ihn in der Notation und schreibe die neun rechten Koordinaten als Paare , jeweils mit .

Nach (N2) gilt

q_{jk}=a_jh_k.

Die entsprechenden Koordinaten von seien . Für lauten die drei Abbildungen aus §2 der früheren Hasse-Antwort:

\\begin{aligned}
G_0(\\Xi)&=\\sum_{ijk}a_iq_{jk}\\Xi_{ijk},\\\\
G_1(\\Xi)&=\\sum_{ijk}(b_iq_{jk}-a_ip_{jk})\\Xi_{ijk},\\\\
G_2(\\Xi)&=\\sum_{ijk}b_ip_{jk}\\Xi_{ijk}.
\\end{aligned}
\\tag{1}

### 2.1 Koszul-Elemente

Für und festes setze

C_{ij;k}=(e_i\\otimes e_j-e_j\\otimes e_i)\\otimes e_k.

Direktes Einsetzen in (1) ergibt

G_0(C_{ij;k})
=(a_ia_j-a_ja_i)h_k=0,\\begin{aligned}
G_1(C_{ij;k})
={}&(b_ia_j-b_ja_i)h_k\\\\
&-a_ip_{jk}+a_jp_{ik},
\\end{aligned}
\\tag{2}

und

G_2(C_{ij;k})=b_ip_{jk}-b_jp_{ik}.
\\tag{3}

Insbesondere ist gleichwertig zu

a_i(p_{jk}+b_jh_k)
=a_j(p_{ik}+b_ih_k).

Wegen existiert für jedes ein Skalar mit

p_{jk}=-b_jh_k+a_ju_k.
\\tag{4}

Einsetzen in (3) liefert

G_2(C_{ij;k})
=(b_ia_j-b_ja_i)u_k.
\\tag{5}

### 2.2 Auswertung auf Ω und Y

Auf sind linear unabhängig. Mindestens einer der Minoren in (5) ist daher ungleich null. Somit für jedes , und es folgt

\\boxed{p=-b\\otimes h.}

In Charakteristik zwei ist dies genau .

Auf gilt dagegen . Aus (4) folgt

p_{jk}=a_j(u_k-b_0h_k).

Mit erhält man

\\boxed{p=a\\otimes g.}

Befund zu (N3): Beide Formeln stimmen. Auch das von Fable ausdrücklich genannte Minuszeichen für allgemeine Charakteristik ist richtig.

### 3\. Nachrechnung von (N4)

hergeleitet (Prosa). Das zehnte Element von ist in der Basis aus (N2)

R=\\sum_{i=0}^2e_i\\otimes e_i\\otimes e_i.

Folglich reduzieren sich die drei Summen aus (1) auf

\\begin{aligned}
G_0(R)&=\\sum_i a_i^2h_i,\\\\
G_1(R)&=\\sum_i(b_ia_ih_i-a_ip_{ii}),\\\\
G_2(R)&=\\sum_i b_ip_{ii}.
\\end{aligned}
\\tag{6}

### 3.1 Auf Y

Hier ist und . Daher

\\begin{aligned}
G_0(R)&=\\langle a^{\[2\]},h\\rangle,\\\\
G_1(R)&=b_0\\langle a^{\[2\]},h\\rangle
-\\langle a^{\[2\]},g\\rangle,\\\\
G_2(R)&=b_0\\langle a^{\[2\]},g\\rangle.
\\end{aligned}

Das gemeinsame Verschwinden ist exakt gleichwertig zu

\\boxed{h,g\\in(a^{\[2\]})^\\perp.}

Insbesondere ist keine Division durch erforderlich. Der Fall ist eingeschlossen.

### 3.2 Auf Ω

In Charakteristik zwei gilt . Also

\\begin{aligned}
G_0(R)&=\\langle a^{\[2\]},h\\rangle,\\\\
G_1(R)&=0,\\\\
G_2(R)&=\\langle b^{\[2\]},h\\rangle.
\\end{aligned}
\\tag{7}

Da unabhängig sind, sind auch unabhängig: Ein nichtverschwindender Zweierminor bleibt nach dem Quadrieren ungleich null.

Ihr gemeinsamer Orthogonalraum ist eindimensional und wird von

(a\\times b)^{\[2\]}

erzeugt. Damit

\\boxed{h=\\lambda_\\omega(a\\times b)^{\[2\]}.}
\\tag{8}

Dabei ist . Andernfalls wären nach (N2) und (N3) sowohl als auch null, im Widerspruch zur dualen Familie in (N1).

Mit

a=(1,a_1,a_2),\\qquad b=(b_0,b_1,b_2)

gilt in Charakteristik zwei tatsächlich

a\\times b=(\\Delta,c_2,c_1).

Befund zu (N4): Die Frobenius-Bedingung ist korrekt. Die Herleitung benötigt weder einen perfekten Körper noch das Ziehen von Quadratwurzeln.

### 4\. Kubikenbedingung: Kontrolle von (N5)

hergeleitet (Prosa). Dieser Zwischenschritt ist für die Rangäquivalenz wesentlich.

Setze . Auf den Koszul-Elementen gilt

\\begin{aligned}
\\Theta(C_{ij;k})
&=(b_ia_j-b_ja_i)h_k\\\\
&=\\lambda_\\omega n_\\ell n_k^2,
\\end{aligned}
\\tag{9}

wobei der zu komplementäre Index ist. Vorzeichen spielen in Charakteristik zwei keine Rolle.

Die neun Koszul-Elemente ergeben somit die neun Kubiken .

Für gilt

\\Theta(R)
=\\lambda_\\omega\\sum_i a_ib_in_i^2.

Aus erhält man

\\begin{aligned}
\\sum_i a_ib_in_i^2
&=(a_1b_2+a_2b_1)n_1n_2\\\\
&=n_0n_1n_2.
\\end{aligned}

Folglich

\\boxed{\\Theta(R)=\\lambda_\\omega n_0n_1n_2.}
\\tag{10}

Zusammen sind dies sämtliche zehn kubischen Monome in drei Variablen.

Fehler 1 – §2, (N5): Fable lässt bei der Identifikation von mit der Kubikenauswertung den Faktor weg.

Exakt lautet die Auswertungsmatrix

\\operatorname{diag}(\\lambda_\\omega)\\,
\\operatorname{Eval}_{\\mathrm{Sym}^3}(n_\\omega).

Die Rangfolgerung bleibt unverändert, weil sämtliche sind. Die Aussage über die Interpolationskubiken muss jedoch entsprechend normiert werden. Alternativ ist vorher explizit zu setzen.

### 5\. Gleichwertigkeit von (S) und den Brent-Gleichungen

hergeleitet (Prosa). Dieser Schritt lässt sich direkt linearalgebraisch herleiten, ohne die Operatorform zu benutzen.

Setze

V=F^3\\otimes F^3\\otimes F^3,
\\qquad \\dim V=27.

Die Tensoren aus §3 liegen in . Definiere

W=\\operatorname{span}\\{w_t:t\\in\[44\]\\}.

Der für die Matrixmultiplikation benötigte Ausgaberaum ist der diagonale Unterraum

D=\\{(x,0,0,x):x\\in V\\}.

Er hat Dimension 27.

Die Brent-Gleichungen verlangen genau, dass für jeden der 27 Ausgabebasisvektoren der entsprechende diagonale Tensor durch eine Linearkombination der dargestellt werden kann. Die Koeffizienten dieser Darstellungen sind die Ausgabekoeffizienten .

Daher gilt

\\boxed{\\text{Brent-Gleichungen}\\iff D\\subseteq W.}
\\tag{11}

Betrachte nun die lineare Abbildung

P:V^4\\longrightarrow V^3,P(x_{00},x_{01},x_{10},x_{11})
=(x_{00}+x_{11},x_{01},x_{10}).

In Charakteristik zwei ist

\\ker P=D.

Rang–Nullität auf liefert

\\dim(W\\cap D)=\\dim W-\\dim P(W).
\\tag{12}

### 5.1 Hinrichtung: (S) ⇒ Brent

Die beiden Rangbedingungen aus (S) besagen

\\dim W=44,\\qquad \\dim P(W)=17.

Nach (12) folgt

\\dim(W\\cap D)=44-17=27=\\dim D.

Somit , und nach (11) existieren die benötigten Ausgabekoeffizienten.

### 5.2 Rückrichtung: Brent ⇒ (S)

Aus den Brent-Gleichungen folgt zunächst .

Für ein Verfahren der Länge 44 folgt aus der von Fable angeführten Yang-Untergrenze 44 zusätzlich die lineare Unabhängigkeit der 44 Summandentensoren : Andernfalls könnte man einen abhängigen Summanden durch Umverteilung seiner Ausgabekoeffizienten entfernen und erhielte ein kürzeres Verfahren.

Somit gilt . Wegen liefert (12)

\\dim P(W)=44-27=17.

Befund: Die Äquivalenz (S) ⇔ Brent in Gestalt (N6) ist richtig. Die Rückrichtung verwendet allerdings die Mindestlänge 44. Ohne diese Untergrenze wäre die Unabhängigkeit der Summanden eine zusätzliche Voraussetzung.

### 6\. Rang 44, Y-Vollständigkeit und Kubikenbedingung

hergeleitet (Prosa). Sei der in §2 definierte 17-dimensionale Unterraum von .

Genauer ist der Kern der Diagonalkontraktion auf dem Raum der in den ersten beiden Faktoren symmetrischen Tensoren. In Charakteristik zwei ist dabei die Realisierung durch invariante Tensoren beziehungsweise dividierte Potenzen wesentlich.

Sei

W_Y=\\operatorname{span}\\{w_t:t\\in Y\\}.

Aus (N6) folgen

W_Y\\subseteq\\mathcal K^4,
\\qquad P(W)\\subseteq\\mathcal K^3.
\\tag{13}

Die zweite Inklusion gilt auch für Ω: Dort sind

\\begin{aligned}
\\bar w_{00}&=(a\\otimes b+b\\otimes a)\\otimes h,\\\\
\\bar w_{01}&=a\\otimes a\\otimes h,\\\\
\\bar w_{10}&=b\\otimes b\\otimes h.
\\end{aligned}

Der erste Tensor hat verschwindende Diagonale; die beiden anderen erfüllen nach (N4) die benötigte Diagonalkontraktion.

### 6.1 Der entscheidende Quotient

Definiere

Q:W\\longrightarrow V/\\mathcal K,
\\qquad Q(w)=\[w_{00}\].

Wegen (13) verschwinden unter alle Y-Summanden. Für einen Ω-Summanden gilt

Q(w_\\omega)=\[a_\\omega\\otimes b_\\omega\\otimes h_\\omega\].

Der Quotient hat Dimension zehn. Sein Dualraum ist gerade der aus (N2) bekannte Raum

\\mathcal K^\\perp
=\\operatorname{Alt}^2(F^3)\\otimes F^3
\\oplus FR,

unter der Koordinatenpaarung.

Die Paarung von mit den neun Koszul-Elementen und ergibt exakt die in (9) und (10) nachgerechneten zehn Kubikenwerte.

Daher gilt

\\boxed{
\\operatorname{rang}Q
=\\operatorname{rang}\\operatorname{Eval}_{\\mathrm{Sym}^3}(n_\\omega).
}
\\tag{14}

### 6.2 Hinrichtung

Es gelte (S), insbesondere und .

Nach §5 ist . Weil die Einschränkung von auf die natürliche Quotientenabbildung auf ist, folgt

\\operatorname{rang}Q=10.

Nach (14) gilt die volle Kubikenbedingung.

Außerdem

\\dim\\ker Q=44-10=34.

Die 34 Y-Summanden sind unabhängig und liegen sämtlich in . Somit

W_Y=\\ker Q,\\qquad \\dim W_Y=34.
\\tag{15}

Insbesondere enthält den gesamten diagonalen Unterraum

D(\\mathcal K)=\\{(x,0,0,x):x\\in\\mathcal K\\}.

### 6.3 Rückrichtung

Es gelte die Y-Vollständigkeit in der präzisen Form

\\dim W_Y=34

und zusätzlich die volle Kubikenbedingung

\\operatorname{rang}\\operatorname{Eval}_{\\mathrm{Sym}^3}(n_\\omega)=10.

Dann sind die zehn Ω-Summanden modulo , folglich auch modulo , unabhängig.

Zusammen mit den 34 unabhängigen Y-Summanden ergibt dies

\\boxed{\\dim W=44.}

Befund: Unter der ersten Rangbedingung von (S) gilt die gewünschte Äquivalenz exakt:

\\boxed{
\\begin{aligned}
\\operatorname{rang}(w_t)=44
\\iff{}&\\operatorname{rang}(w_t:t\\in Y)=34\\\\
&{}\\land\\operatorname{rang}\\operatorname{Eval}_{\\mathrm{Sym}^3}=10.
\\end{aligned}
}

Präzisierung 2 – §3, Rangäquivalenz: Die Hinrichtung benutzt wesentlich . Ohne diese Voraussetzung ist die hier hergeleitete Äquivalenz nicht begründet. Für (S) selbst ist die Voraussetzung vorhanden.

### 7\. Zusätzlicher Befund zur Operatorform in §3

hergeleitet (Prosa). Die behauptete Operatorform lässt sich teilweise unmittelbar aus (S) gewinnen.

Für einen Y-Summanden schreibe

x_t=a_t^{\\otimes2}\\otimes h_t,\\qquad
y_t=a_t^{\\otimes2}\\otimes g_t.

Dann gilt

\\bar w_t=(y_t+b_0(t)x_t,\\;x_t,\\;b_0(t)y_t).

Wegen spannen die vierten Komponenten ganz auf. Also spannen bereits die ganz auf.

Da , ist der Graph zweier eindeutig bestimmter Endomorphismen :

P(W)=\\{(L^\*x,x,N^\*x):x\\in\\mathcal K\\}.

Damit

L^\*x_t=y_t+b_0(t)x_t,
\\qquad N^\*x_t=b_0(t)y_t.

Elimination von liefert genau

\\boxed{
\\bigl(b_0(t)^2I+b_0(t)L^\*+N^\*\\bigr)x_t=0.
}
\\tag{16}

Fables quadratisches Eigenproblem ist also richtig.

### Die Unabhängigkeitsbedingung

Unter dieser Graphendarstellung entsprechen die 34 Y-Summanden den 34 Vektoren

(x_t,b_0(t)x_t)\\in\\mathcal K\\oplus\\mathcal K.

Y-Vollständigkeit verlangt, dass diese Vektoren eine Basis bilden.

Fehler 3 – §3, Absatz „Gleichwertig in Operatorform“: Die Formulierung „je verschiedene Lösungen“ reicht als lokale lineare Unabhängigkeitsbedingung nicht aus.

Das lässt sich bereits symbolisch an einem zweidimensionalen Raum über sehen. Setze

T=\\begin{pmatrix}1&0\\\\0&0\\end{pmatrix},
\\qquad N=0.

Das Eigenproblem

(b^2I+bT+N)h=0

hat vier verschiedene projektive Lösungspaare:

(0,e_1),\\quad(0,e_2),\\quad
(0,e_1+e_2),\\quad(1,e_1).

Die zugehörigen Vektoren sind jedoch abhängig: Die ersten drei summieren sich zu null.

Die korrekte lokale Anforderung bei einer direkten Zerlegung lautet daher

\\boxed{
\\{(h_t,b_0(t)h_t):t\\text{ in Faser }P\\}
\\text{ ist eine Basis von }X_P\\oplus X_P.
}

Alternativ wäre die Unabhängigkeit aus weiteren Voraussetzungen herzuleiten.

offen. Das Beispiel widerlegt nicht das gesamte gekoppelte Operatorensystem mit seinen zusätzlichen Ω-Bedingungen. Es zeigt, dass die lokale Forderung nach verschiedenen Lösungen allein den benötigten Rang nicht garantiert. Die von Fable aus anderen Dateien übernommene direkte Faserzerlegung wurde hier entsprechend der Lesebeschränkung nicht unabhängig geprüft.

### 8\. Abschließende Fehlerliste

| Stelle                          | Fehler oder notwendige Präzisierung                    | Auswirkung                                               |
| ------------------------------- | ------------------------------------------------------ | -------------------------------------------------------- |
| §2, (N3)                        | Kein Fehler                                            | Formel trägt                                             |
| §2, (N4)                        | Kein Fehler                                            | Formel trägt                                             |
| §2, (N5)                        | Faktor bei der Kubikenauswertung fehlt                 | Rang unverändert; Interpolation normieren                |
| §3, (S)                         | Rückrichtung verwendet Yang-Untergrenze 44             | Äquivalenz trägt                                         |
| §3, Rang 44 und Kubiken         | Hinrichtung benötigt Rang 17 der projizierten Tensoren | In (S) vorhanden                                         |
| §3, Operatorform, Eigenprobleme | Verschiedene Lösungspaare garantieren keine Basis      | Unabhängigkeitsbedingung ergänzen oder separat herleiten |

Gesamtbefund der verlangten Lesung: (N3), (N4) und das tensorielle Rangsystem (S) tragen. Der zentrale Äquivalenzschritt lässt sich vollständig über Rang–Nullität und den Quotienten rechtfertigen. Der substantielle Präzisierungsbedarf betrifft die anschließend behauptete gleichwertige Operatorform, nicht das tensorielle System (S) selbst.
