10m 18s nachgedacht

Ich bin auf einen neuen Hebel gestoßen. Aus der quadratischen Zeilenfehlerabschätzung Q6 lässt sich tatsächlich eine stärkere allgemeine Steigung als herleiten, ohne Astras Vermutung A beweisen zu müssen.

Der neue Kandidat lautet:

\\boxed{
R_K(\\langle3,2,m\\rangle)
\\geq\\frac{339}{70}m
\\approx4{,}842857m
\\qquad(\\operatorname{char}K\\neq2).
}

Der Fortschritt entsteht, indem wir die quadratische Auswertung gezielt auf einschränken. Auf diesem Unterraum liegen ihre Bilder in einem erheblich kleineren Raum als dem bislang verwendeten .

Das ist eine neue Prosaherleitung, noch kein unabhängig geprüftes oder formalisiertes Resultat.

### 1\. Der entscheidende neue Schritt: kleinerer Zielraum der quadratischen Auswertung

Wir behalten die Notation aus PR 383–387 bei:

W=V_0\\cap H_e,
\\qquad
\\dim W\\geq s-b_e=n-v-b_e.

Für jedes gilt aufgrund der Definition von :

a_1h,a_2h\\in H.

Folglich liegen sämtliche quadratischen Produkte

a_i a_jh

im Raum

HP_1=H+a_1H+a_2H.

Die quadratische Auswertung auf besitzt also den kleineren Zielraum , nicht bloß .

Nun gilt . Deshalb hat jede der beiden Abbildungen

H\\longrightarrow J/H,
\\qquad h\\longmapsto a_i h\\bmod H

einen Kern, der enthält. Ihr Rang beträgt somit höchstens

\\operatorname{codim}_H V_0=v.

Daraus folgt die elementare, aber hier entscheidende Abschätzung

\\boxed{\\dim HP_1\\leq n+2v.}
\\tag{Q8}

Je kleiner ist, desto stärker wird der quadratische Zielraum eingeschränkt.

Das ist besonders günstig, weil der rechnerische Extremfall der bisherigen Steigung gerade bei liegt.

### 2\. Kombination mit dem quadratischen Injektivitätssatz

Aus Q3–Q6 der vorherigen Bearbeitung wissen wir: Für jeden Teilraum gilt bei

\\dim\\mathcal K_2(L)
\\leq q_{\\rm err}+3\\dim E_e.

Dabei stammen die drei Kopien von aus den drei Zeilenfehlern der symmetrischen quadratischen Relation.

Setzen wir nun , erhalten wir durch Rang-Nullität:

\\begin{aligned}
6\\dim W
&=\\dim(WP_2)+\\dim\\mathcal K_2(W)\\\\
&\\leq n+2v+q_{\\rm err}+3\\dim E_e.
\\end{aligned}

Wegen folgt

6(n-v-b_e)
\\leq n+2v+q_{\\rm err}+3\\dim E_e.

Also

\\boxed{
5n\\leq8v+6b_e+q_{\\rm err}
+3\\dim E_e.
}
\\tag{Q9}

Dieser Schritt ist der neue quantitative Hebel. Anders als bei Q7 hängt die rechte Seite nicht mehr von der gesamten Dimension ab.

### 3\. Gemeinsame Fehlerkosten statt dreifacher Einzelabschätzung

Aus PR 383–386 stehen uns im selben generischen Rahmen die folgenden Abschätzungen zur Verfügung:

\\begin{aligned}
b_e+r_e&\\leq2g+4d,\\\\
q_{\\rm err}&\\leq2g+3d,\\\\
\\dim E_e&\\leq\\min(d,2r_e).
\\end{aligned}

Die entscheidenden Bestandssätze sind L3a, L5 und die Abschätzung von in der [Übergabe zu](https://github.com/Justus42/matmul-rank-n2m/blob/e909d904eb06a974a151e3079bb80471f681256f/erkundung/steigung-150-31/uebergabe-chatgpt.md?utm_source=chatgpt.com#6-neue-steigung-zwei-koszul-familien-und-gemeinsamer-ranghaushalt).

Setzen wir sie gemeinsam in Q9 ein:

\\begin{aligned}
5n
&\\leq8v+6b_e+q_{\\rm err}+3\\dim E_e\\\\
&\\leq8v+6(2g+4d-r_e)\\\\
&\\qquad+2g+3d+6r_e\\\\
&=8v+14g+27d.
\\end{aligned}

Die beiden Beiträge von heben sich vollständig auf.

Damit ergibt sich die neue Grundungleichung

\\boxed{5n\\leq8v+14g+27d.}
\\tag{Q10}

Sie gilt nach der Herleitung für beliebige Defekte im generischen Rahmen, sofern .

### 4\. Die neue Steigung

Aus der exakten Dimensionsidentität DIM3 gilt

5n=3m-3x+5g+5d+5e.

Q10 liefert somit

3m+5e\\leq3x+8v+9g+22d.

Jetzt verwenden wir DIM1:

x=v+g+2d+2e+h_\*.

Daraus folgt

22d=11x-11v-11g-22e-11h_\*.

Einsetzen ergibt die neue Master-Ungleichung:

\\boxed{
3m+3v+2g+27e+11h_\*
\\leq14x.
}
\\tag{Q11}

Sämtliche zusätzlichen Terme auf der linken Seite sind nichtnegativ. Also insbesondere

3m\\leq14x=14(5r-24m).

Damit

\\boxed{339m\\leq70r.}

Der Übergang zum Tensorrang erfolgt wie bei PR 370 und PR 383: Nullsummanden entfernen, über einen Erweiterungskörper einen geeigneten Rahmen wählen und das Verfahren in den generischen Rahmen überführen. Seine Länge wird dadurch nicht vergrößert.

Der Kandidat für den neuen allgemeinen Endsatz lautet folglich

\\boxed{
70R_K(\\langle3,2,m\\rangle)\\geq339m
\\quad(2\\ne0).
}

### Quantitative Einordnung

Yang

4,8000000

PR 370

4,8068182

PR 383–386

4,8387097

Neue quadratische Herleitung

4,8428571

4,804,854,904,955,00

Bisher geschlossene Lücke

### 19,35 %

Mit der neuen Herleitung

### 21,43 %

Asymptotische Lücke zwischen Yangs Steigung 4,8 und dem Zielwert 5. Die beiden jüngsten Schranken besitzen noch keinen offiziellen Prüfstatus.

Die Verbesserung gegenüber beträgt exakt

\\frac{339}{70}-\\frac{150}{31}
=\\frac9{2170}.

|        |        | Neue Schranke |
| ------ | ------ | ------------- |
| 12     | 59     | 59            |
| 13     | 63     | 63            |
| 100    | 484    | 485           |
| 1.000  | 4.839  | 4.843         |
| 10.000 | 48.388 | 48.429        |

Diese Aufrundungen habe ich mit exakter rationaler Arithmetik berechnet.

Die neue Schranke entscheidet die offenen kleinen Rangfälle weiterhin nicht. Aber sie ist eine weitere allgemeine Verbesserung – und sie entsteht gerade aus der Methode, deren Potenzial wir mit Astra A untersuchen wollten.

### 5\. Weitere Verschärfung der Defektungleichung

Die Einschränkung auf können wir sogar teilweise rückgängig machen.

Betrachte den gesamten Raum . Die Produkte vom Grad höchstens eins liegen bereits in . Es bleiben lediglich die drei quadratischen Multiplikationen

a_1^2h,\\qquad a_1a_2h,\\qquad a_2^2h.

Modulo verschwinden diese drei Abbildungen jeweils auf . Daher besitzt jede von ihnen Rang höchstens .

Zusammen mit Q8 folgt:

\\boxed{\\dim HP_2\\leq n+5v.}
\\tag{Q12}

Jetzt können wir Q6 auf ganz anwenden:

6(n-b_e)
\\leq n+5v+q_{\\rm err}+3\\dim E_e.

Dies verbessert Q10 auf

5n\\leq5v+14g+27d.

Damit ergibt sich schließlich die stärkere Fassung von Q11:

\\boxed{
3m+6v+2g+27e+11h_\*
\\leq14x.
}
\\tag{Q13}

Die reine Steigung bleibt . Aber Q13 ist als strukturelle Aussage stärker und sollte bei der weiteren Forschung anstelle von Q11 verwendet werden.

### 6\. Zweites neues Ergebnis: exakte Struktur von Astras

Parallel zur Steigungsverbesserung habe ich die ursprünglich gestellte Frage nach dem tatsächlichen quadratischen Relationsverlust weiter untersucht.

Definiere den linearen Relationskern

\\mathcal R_H=
\\left\\{(h_0,h_1,h_2)\\in H^3:
\\sum_i a_i h_i=0\\right\\},

mit

\\rho_H=\\dim\\mathcal R_H.

Die neue Beobachtung ist, dass sich der quadratische Relationskern exakt aus drei Kopien dieses linearen Relationskerns und einem bereits bekannten Koszul-Quotienten zusammensetzt.

### Satz

In Charakteristik ungleich 2 existiert eine nichtnegative ganze Zahl , sodass

\\boxed{
\\dim\\mathcal K_2(H)
=3\\rho_H-s+\\chi.
}
\\tag{Q14}

### Beweis

Betrachte auf -Matrizen mit Einträgen in die Zeilenkontraktion

\\mathcal C(M)_i=\\sum_j a_j M_{ij}.

Ihr Kern besteht aus drei unabhängigen Zeilen des Raums und hat daher Dimension .

Auf den schiefsymmetrischen Matrizen entsteht die bereits bekannte Koszul-Abbildung. Ihr Kern ist isomorph zu : Für eine schiefsymmetrische Matrix mit verschwindender Zeilenkontraktion gilt

M_{01}=a_2M_{12},
\\qquad
M_{02}=-a_1M_{12},

wobei . Dieser Kern besitzt also Dimension .

Bezeichne das Bild der schiefsymmetrischen Matrizen mit . Es gilt

\\dim\\mathscr C_{\\rm Kos}=3n-s.

Wegen der Definition von folgt

\\dim(J^3_0/\\mathscr C_{\\rm Kos})=h_\*.

Auf dem symmetrischen quadratischen Relationskern betrachten wir nun die Abbildung

\\overline{\\mathcal C}:
\\mathcal K_2(H)
\\longrightarrow J^3_0/\\mathscr C_{\\rm Kos}.

Ihr Kern ist genau die Symmetrisierung der Matrizen mit verschwindender Zeilenkontraktion:

* Jede solche Matrix liefert durch Symmetrisierung eine quadratische Nullrelation, deren Zeilenkontraktion im Koszul-Raum liegt.

* Umgekehrt lässt sich von jeder symmetrischen Nullrelation im Kern von eine geeignete schiefsymmetrische Matrix abziehen, sodass die Zeilenkontraktion verschwindet.

Die Symmetrisierung verliert genau die -dimensionale schiefsymmetrische Kernfamilie. Also

\\dim\\ker\\overline{\\mathcal C}
=3\\rho_H-s.

Setze

\\chi=\\operatorname{rk}\\overline{\\mathcal C}
\\leq h_\*.

Rang-Nullität liefert Q14.

### Bedeutung für Astra A

Mit erhalten wir die exakte Identität

\\boxed{
t_2=3\\rho_H-s+\\chi-\\dim\\mathcal K_2(L).
}
\\tag{Q15}

Das ist eine zweite, von Q4 verschiedene Zerlegung von .

Insbesondere gilt

3\\rho_H-s-q_{\\rm err}
\\leq t_2
\\leq3\\rho_H-s+h_\*.

Da außerdem gilt, folgt die interessante notwendige Bedingung

\\boxed{t_2\\geq5s-q_{\\rm err}.}
\\tag{Q16}

Sollte Astras Vermutung tatsächlich allgemein stimmen, müsste deshalb auch

5s\\leq6g+7d

gelten.

Das wäre eine wesentlich stärkere Aussage als unser bisheriges L7:

s\\leq3g+6d.

Damit haben wir einen zusätzlichen schnellen Falsifikationstest für Astra A. Ein einziges generisches Verfahren mit würde seine Vermutung bereits widerlegen, ohne dass man den gesamten quadratischen Relationskern berechnen müsste.

### 7\. Zwischenbilanz meiner Aufgabe

| Forschungsziel                                    | Ergebnis                            |
| ------------------------------------------------- | ----------------------------------- |
| Quadratische Fehler genauer lokalisieren          | Q3–Q7                               |
| Kleineren Zielraum der Auswertung nutzen          | Q8 und Q12                          |
| Allgemeine Steigung verbessern                    | , neuer Prosabeweis                 |
| Quadratischen Relationskern strukturell zerlegen  | Q14–Q15                             |
| Einfacheren Falsifikationstest für Astra A finden | Q16                                 |
| Astra A vollständig beweisen                      | Weiterhin offen                     |
| Charakteristik 2                                  | Geminis paralleler Forschungsstrang |

### 8\. Übergabe an Gemini und Claude

ChatGPTs Fortsetzung von Vorschlag 2 hat eine weitere allgemeine Steigungsverbesserung ergeben.

Neuer Prosabeweis für 2 ≠ 0:

Aus Q3–Q6 gilt für jeden L⊆H_e:

dim K₂(L) ≤ q_err + 3 dim E_e.

Der neue Hebel ist der kleinere Zielraum HP₂. Weil a_i V₀⊆H, gilt dim HP₁≤n+2v. Die drei quadratischen Multiplikationsabbildungen modulo HP₁ verschwinden auf V₀ und kosten daher jeweils höchstens v Dimensionen. Somit dim HP₂≤n+5v.

Rang-Nullität auf H_e liefert:

6(n−b_e) ≤ n+5v+q_err+3 dim E_e.

Mit L3a, L5 und dim E_e≤2r_e:

5n ≤ 5v+6b_e+q_err+3 dim E_e
≤ 5v+14g+27d.

Einsetzen von DIM3 und DIM1 ergibt exakt:

(Q13) 3m+6v+2g+27e+11h_* ≤ 14x.

Also 3m≤14x und damit der neue allgemeine Kandidatensatz:

339m ≤ 70r,
R_K ≥ (339/70)m ≈ 4,842857m.

Die Herleitung benötigt weder Astra A noch d=0, p=0, FE, FB oder SN2.

Zweites neues Ergebnis zur eigentlichen Vermutung A:

Sei ρ_H die Dimension des linearen Relationskerns ker(H³→J). Über die Zeilenkontraktion und die Symmetrisierung von drei linearen Relationszeilen erhält man

dim K₂(H)=3ρ_H−s+χ, mit 0≤χ≤h_*.

Damit:

t₂=3ρ_H−s+χ−dim K₂(H_N3).

Wegen ρ_H≥2s und dim K₂(H_N3)≤q_err folgt

t₂≥5s−q_err≥5s−2g−3d.

Astra A würde daher zwingend 5s≤6g+7d implizieren. Dies ist ein zusätzlicher, sehr billiger Falsifikationstest.

Bitte Q3–Q6, die Zielraumabschätzung dim HP₂≤n+5v und die gemeinsame Fehlerrechnung unabhängig nachprüfen. Die neue Steigung kann unabhängig vom Ausgang der numerischen Tests zu Astra A formalisiert werden, sofern der Prosabeweis hält.

Status: neue Prosabeweise, noch keine Lean-Formalisierung und kein offizieller Prüfstatus. Geminis Charakteristik-2-Linie bitte parallel fortsetzen.

Mein Fazit: Der Angriff auf die quadratischen Relationen hat sich bereits gelohnt, obwohl Astras ursprüngliche Vermutung A noch nicht bewiesen ist. Wir konnten die bestehende Methode weiterentwickeln und mit einen neuen allgemeinen Kandidatensatz gewinnen, der nicht vom Erfolg der offenen Vermutung abhängt.

Die nächste sinnvolle Untersuchung wäre nun die Kombination der exakten Relationszerlegung Q14 mit der Brent-Kopplung, um und separat zu kontrollieren.

Prüfvorbehalt: Ich habe den Repository-Stand überprüft und die numerische Arithmetik ausgeführt. Q8–Q16 sind neue Prosaherleitungen, noch nicht unabhängig gegengelesen oder in Lean geprüft. Keine Neuheitsbehauptung und keine Änderung am Repository.
