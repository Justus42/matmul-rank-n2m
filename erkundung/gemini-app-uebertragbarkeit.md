Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz: Einschätzung der Gemini-App zur Übertragbarkeit auf ⟨n,3,m⟩ und ⟨n,4,m⟩ (15.12.2026)

Antwort der Gemini-App, von Justus übergeben, unten unverändert. Laut Justus beruht sie auf dem Repo-Stand vom 14.12.2026 mittags. Abgelegt als Vergleich zu `erkundung/fable-innere-dimension-drei.md`.

**offen** — Nichts davon ist nachgerechnet. Die Literaturangaben (Bläser-Formel, ⟨3,3,3⟩ zwischen 21 und 23, ⟨4,4,4⟩ mit 47 über 𝔽₂) sind nicht geprüft. Einordnung in `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`.

---

## Antwort der Gemini-App (unverändert)

Die Übertragbarkeit spaltet sich scharf entlang der **drei Werkzeugsäulen** eures Repos – und nicht alles, was bei $\langle 3,2,m \rangle$ funktioniert hat, trägt bei innerer Dimension $3$ oder $4$.

Vorab ein Symmetrie-Check: Weil Tensorrang permutationsinvariant ist, fallen $\langle 2,3,m \rangle = \langle 3,2,m \rangle$ und $\langle 2,4,m \rangle = \langle 4,2,m \rangle$ bereits in eure bisherigen Familien, und $\langle 3,4,m \rangle$ gehört zur $k = 3$-Familie. Wirklich neu sind also **$\langle n,3,m \rangle$ ab $n, m \ge 3$** (Start bei $\langle 3,3,m \rangle$) und **$\langle n,4,m \rangle$ ab $n, m \ge 4$** (Start bei $\langle 4,4,m \rangle$).

| Werkzeugsäule aus `matmul-rank-n2m` | Übertragbarkeit auf $\langle n,3,m \rangle$ | Übertragbarkeit auf $\langle n,4,m \rangle$ | Engpass |
| --- | --- | --- | --- |
| **1. Yang/Bläser-Normalform + Büschel ($Z=0, CB=0, CAB=0$)** | **Hoch** | **Mittel bis hoch** | Profilzahl wächst mit $k$, Methode selbst bleibt intakt |
| **2. Moving-Frame / Hasse / Split-Flattening-LP** | **Gering** | **Sehr gering** | Rang-Dichotomie und zahme Büscheltheorie brechen weg |
| **3. Geometrische Obergrenzen (Pappus/Fano/G2, GKS)** | **Konzeptionell mittel, technisch schwer** | **Schwer** | Braucht höherdimensionale Inzidenz-Templates statt Geraden in $\mathbb{P}^2$ |
| **4. Endliche-Körper-Steigungen ($\mathbb{F}_q$-Spektral-/Produktschranken)** | **Hoch** | **Mittel** | Projektive Richtungszahl wächst von $q+1$ auf $q^2+q+1$ bzw. $q^3+\dots$ |

---

### 1. Was fast nahtlos überträgt: Die neue $\langle 4,2,m \rangle$-Büschelmethode

Euer stärkster Exportartikel ist nicht das komplexe $\langle 3,2,m \rangle$-LP, sondern die am 14. Dezember entwickelte **Büschel- und Kern-Maschinerie** aus $\langle 4,2,m \rangle$ und $n \ge 5$:

* **Unabhängigkeit von $k = 2$:** Sobald man über Bläsers bzw. Yangs Reduktion eine Familie linearer Abbildungen $F_x : Y \to Q$ mit beschränktem Maximalrang $\rho$ extrahiert, hängen die Kernbarrieren, der Schur-Komplement-Kalkül ($Z = 0, CB = 0, CAB = 0$, gemischte Koeffizienten) und die Klassifikation von Kompressionsräumen (Atkinson–Lloyd, Eisenbud–Harris, de Seguins Pazzis) **nicht** an $k = 2$.


* **Viel Luft bei den bekannten Untergrenzen:** Über allgemeinen Körpern stecken die klassischen Bläser-Schranken für rechteckige Formate $\langle l,k,m \rangle$ ($R \ge lk + km + l - k + m - 3$ über algebraisch abgeschlossenen Körpern) weit unter den wahren Rängen. Schon für $\langle 3,3,m \rangle$ (inklusive $\langle 3,3,3 \rangle$ mit $[21,23]$ über beliebigen Körpern und $\langle 3,3,4 \rangle$) lässt sich dieselbe Architektur aus Profilbilanz, Büschelgleichungen und Lean-4-Formalisierung direkt ansetzen.
* **Endliche Körper $\mathbb{F}_q$:** Auch eure Spektral- und Produktschranken für Steigungen über festem $\mathbb{F}_q$ übertragen sich prinzipiell sauber auf $k = 3$ und $k = 4$. Der Schubfach-Effekt wird quantitativ dünner (weil $\mathbb{P}^{k-1}(\mathbb{F}_q)$ größer ist als $\mathbb{P}^1(\mathbb{F}_q)$), bleibt aber für festes $q$ bei wachsendem $m$ wirksam.



---

### 2. Was bei $k \ge 3$ strukturell bricht: Moving Frame, Split-Flattening und Hasse-LP

Die Maschinerie, mit der ihr bei $\langle 3,2,m \rangle$ von $4{,}8$ auf $165/34$ bzw. $1626/335$ gekommen seid, nutzt zwei exklusive Geschenke der Zahl $2$:

* **Verlust der binären Rang-Dichotomie:** Bei $k = 2$ hat jeder Faktor $A_t \in K^{n \times 2}$ exakt Rang $1$ oder $2$. Das erzwingt die saubere Zweiteilung in $Y$ und $\Omega$ samt einer einzigen Bilanz $r + \ell_A = 2nm + \Delta_A$. Bei $k = 3$ zerfallen die Terme in drei Rangschichten ($\operatorname{rk} A_t \in \{1, 2, 3\}$) mit $r + \ell_2 + 2\ell_3 = 3nm + \Delta_A$, bei $k = 4$ in vier. Zwischenränge (Rang $2$ in $K^{n \times 3}$) können Defekte aufnehmen, ohne vollwertige Rang-$3$-Terme zu sein, was das LP drastisch aufweicht.


* **Von zahmen Büscheln zu wilden Netzen:** Bei $k = 2$ lebt der bewegte Rahmen über einer einzigen Variablen $z$ ($E_i(z) = A_i + z B_i$, also $\mathbb{P}^1$). Matrizenbüschel sind darstellungstheoretisch *zahm* (vollständige Kronecker-Normalform, eine einzige Hasse-Ableitung $\partial_z$). Bei $k = 3$ wird daraus ein zweiparametriges **Netz** über $K(z_1, z_2)$ ($\mathbb{P}^2$), bei $k = 4$ ein dreiparametriges **Gewebe** ($\mathbb{P}^3$). Matrizennetze sind bereits für $k = 3$ darstellungstheoretisch *wild* – es gibt keine kompakte Kronecker-Klassifikation mehr, und das $\mathfrak{sl}_2$-Bündel wird durch das deutlich unhandlichere $\mathfrak{sl}_3$ (Dimension $8$ statt $3$) bzw. $\mathfrak{sl}_4$ (Dimension $15$) ersetzt.



Man kann natürlich eindimensionale Schnitte $z(t)$ in $\mathbb{P}^{k-1}$ legen, verliert dabei aber genau die globale Schärfe, die das LP bei $\langle 3,2,m \rangle$ über die Grenzrang-Decke gehoben hat.

---

### 3. Obergrenzen (Pappus/Fano/G2 und GKS): Was sich übertragen lässt und was nicht

* **Triviale Einbettung reicht nicht:** Man könnte $\langle 3,3,m \rangle$ als $\langle 3,2,m \rangle \oplus \langle 3,1,m \rangle$ zerlegen und eure neuen Verfahren einsetzen. Mit $54/11 \approx 4{,}909$ liefert das aber nur $\approx 7{,}91m$ – während schon bloße Blockwiederholung von Ladermans $\langle 3,3,3 \rangle$-Algorithmus ($23$ Produkte) auf $\frac{23}{3}m \approx 7{,}67m$ kommt (und bekannte Schemata für $\langle 3,3,m \rangle$ noch deutlich tiefer liegen).
* **Geometrische Generalisierung:** Der Grund, warum Pappus/Fano bei $\langle 3,2,m \rangle$ so direkt griff, war ein Dimensionszufall: Jeder Rang-$2$-Term in $K^{3 \times 2}$ hat eine Gerade in $\mathbb{P}^2$ als Bild, und die drei Richtungen $(1,0), (0,1), (1,1)$ auf $\mathbb{P}^1$ erzeugen drei kollineare Punkte. Für $k = 3$ müssen pro Rang-$3$-Term sechs statt zwei Kreuzterme $a_{ti} \otimes b_{tj}$ ($i \ne j$) in den Farbräumen getilgt werden.


* **Was sehr wohl übertragbar ist:** Das **Tanner-Code- / Fächerquotienten- und GKS-Prinzip** (einen lokalen Defekt über Inzidenz-Hebungsmatrizen und Gewichts-Flats zu testen, bevor man überhaupt den vollen Tensor baut) ist ein allgemeiner Bau- und Filterrahmen. Für $\langle 4,3,m \rangle$ wären die Grundobjekte z. B. Hyperebenen in $\mathbb{P}^3$ statt Geraden in $\mathbb{P}^2$ – das ist aber echte Grundlagenentwicklung, kein schneller Port.



---

### Praktische Einschätzung: $\langle n,3,m \rangle$ vs. $\langle n,4,m \rangle$

* **$\langle n,3,m \rangle$ (insbesondere $\langle 3,3,m \rangle$):** Lohnt sich **sehr** als nächster großer Schritt *nach* dem Abschluss von $\langle 4,2,m \rangle$ – aber gezielt mit **Säule 1** (Yang/Bläser-Normalform + Büschel $Z=0, CB=0, CAB=0$ + Kompressionsräume) für neue charakteristikfreie Untergrenzen. Schon Verbesserungen bei $\langle 3,3,3 \rangle$, $\langle 3,3,4 \rangle$ oder eine neue allgemeine Untergrenze für $\langle 3,3,m \rangle$ über jedem Körper haben deutlich höhere Sichtbarkeit in der Literatur als weitere Nachkommastellen bei $\langle 3,2,m \rangle$.
* **$\langle n,4,m \rangle$ (ab $\langle 4,4,4 \rangle$):** Würde ich vorerst zurückstellen. Zwischen den unteren Schranken und den bekannten oberen Schranken (z. B. $47$ über $\mathbb{F}_2$ für $\langle 4,4,4 \rangle$) klafft eine enorme Lücke, die Zahl der zu prüfenden Rangprofile explodiert gegenüber $k = 3$, und die wirklich interessanten $k = 4$-Ergebnisse liegen erst hinter einem sauberen Verständnis von $k = 3$.

Wenn ihr testen wollt, wie gut Säule 1 den Sprung von $k = 2$ auf $k = 3$ verkraftet, ist ein schmaler Pilot auf **$\langle 3,3,4 \rangle$** (oder direkt **$\langle 3,3,m \rangle$** analog zu eurer $\langle 4,2,m \rangle$-Kette) der sauberste Prüfstein mit minimalem Risiko.