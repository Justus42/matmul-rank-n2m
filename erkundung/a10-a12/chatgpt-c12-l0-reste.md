Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: der vierte H-Kanal auf der Momentengeraden (Nr. 1)

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der transversale Anteil des vierten Fehlers auf der Momentengeraden setzt einen Rangabfall des q-Büschels voraus. | hergeleitet | Nr. 1; bei gleichem Projektionsbild konzentriert sich der Verlust im Dreierraum |
| Bei Ranggleichheit: Liegt der gemeinsame Nullpunkt der Fehlersyzygie nicht auf der Momentengeraden, verschwinden beide Erzeuger von \(\mathcal L\) auf allen Ω-Stellen dieser Geraden. | hergeleitet | Nr. 1, erster Fehler; keine Aussage über den zweiten Fehler |
| Der Rangabfall ist auf der Ebene des isolierten Büschels möglich: 42 Paarunterräume mit Rängen \((2,1)\), 462 mit \((3,2)\). | nachgerechnet | sämtliche Unterräume im Paarraum \(\mathbb F_2^3\oplus\mathbb F_2^3\); keine Hebungen zu Brent-Daten |
| Der gemeinsame Momentenvektor liefert zusätzlich **dieselbe** gewichtete Abhängigkeit der q- und p-Zeilen. Die Entscheidung für Nr. 1 folgt aus den hier ausgewerteten Bedingungen nicht. | hergeleitet | Träger des Momentenvektors; fehlender Schluss in §4 |

**Wahl (zwei Sätze).** Ich nehme Nr. 1: Wegen \(U=0\) und \(J=HP_1\) gibt es weder einen Liftspielraum auf Ω noch eine zusätzliche rechte Komplementkoordinate in \(J\). Zudem liegt der Momententräger auf einer einzigen binären Fano-Geraden, sodass sich der Normalanteil des vierten Kanals zunächst in nur drei rechten Koordinaten prüfen lässt.

## 1. Eingänge und Konvention

**Übernommen.** \((k_H,L,u,d_\Omega,q_\Omega)=(12,23,0,1,1)\), \(J=HP_1\), \(\dim H=4\), \(S=HP_2\), \(C=HP_3\) und \(\dim\mathcal L=2\): [Opus, Tabelle und §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/opus-moonshot-c12.md), [Astra §2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-e11-c12-f2.md). Bei Helium [§5.2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-c12-reste.md) liegen die Momentenstellen auf einer binären Geraden \(L_0=\mathbb P(V_0)\), \(V_0\subset\mathbf F_2^3\) zweidimensional. Der Träger von \(F\) umfasst 4–6 verschiedene geordnete Rahmen; die Menge \(I\) aller Ω-Stellen auf \(L_0\) hat höchstens sieben Stellen. Für \(Z=\Theta(T)\) gilt \(a_iF\in Z^\perp\); der Unterraum \(Z_4\subset Z\) wird von \((a\times b)_j h\) mit \(h\in H\) aufgespannt. Die Momentenidentität und Normalenskalierung stehen in Astra §§2 und 6 (für den C₁₂-Einsatz siehe Heliums Präzisierung vor §2 und §5.2). Den Buchstaben \(F\) verwende ich hier nur für den Momentenvektor, \(K\) für den Rahmenkörper.

**Übernommen.** Nach [Dot, singuläre Projektion, §4](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-singulaere-projektion.md) hat der gemeinsame Nullraum der beiden Fehler eine binäre Basis \(T_1,T_2,T_3:W\to\mathbf F_2^3\); ihre neun Koordinatenformen sind unabhängig. Für \(h\in H\) bedeutet \(T_h(q_t)=a_t h_t\), und \(p(h)_t=T_h(p_t)\); für ein Komplement \(h_4\) zum Nullraum ist \(T_4=T_{h_4}\) über \(K\) zugelassen. Der erste Fehler \(u(h_4)=a\times T_4(p)+(a\times b)h_4\) hat die Form \(D f_1+E f_2\) mit unabhängigen äußeren Kovektoren \(D,E\), \(f_1,f_2\) eine Basis von \(\mathcal L\). Das ist die Rang-zwei-Syzygie aus Helium §5.2; \(d=\{D=E=0\}\) und \(Q(d)=0\). Die Normalisierung der rechten Zeilen ist diejenige aus Helium §5.1, Schritt 5: \(q_t=\lambda_t^{-1}q_t^*\), \(p_t=\lambda_t p_t^*\), mit \(q_t^*,p_t^*\) aus zwei gemeinsamen, unabhängigen inneren Richtungen. In der ursprünglichen binären Basis kann man das q-Büschel, bis auf gemeinsame Umstellung und Skalierung, als \(q_t^*(z)=s_t+z t_t\) schreiben. \(W\) bezeichnet den 12-dimensionalen rechten **Zeilenraum vor Auswertung**. Der Buchstabe \(u\) im Tupel bezeichnet eine Dimension, nicht den Fehleroperator.

## 2. Quotient und das Normalenkriterium

**Hergeleitet.** Sei \(N\) die nichtnullige binäre Normalform von \(V_0\). Für die drei fehlerfreien Kanäle gilt auf \(I\) nicht nur \(T_j(q_t)=a_t h_{j,t}\), sondern auch \(T_j(p_t)=b_t h_{j,t}\): Aus den beiden Null-Kreuzprodukten ist \(T_j(p_t)-b_t h_{j,t}\) parallel zu \(a_t\) und \(b_t\), also null. Da \(a_t,b_t\in(V_0)_K\), annullieren alle \(N T_j\) die beiden rechten Zeilen. Die invertierbare innere Rahmenwahl liefert dieselbe Annullierung für beide rohen binären Zeilen \(s_t,t_t\). Daher liegen alle diese Rohzeilen in
\[
W_0=\bigcap_{j=1}^3 \ker(NT_j).
\]
Die drei Normalformen sind unabhängig; auch die neun Koordinaten von \(T_1,T_2,T_3\) sind unabhängig. Folglich ist \(\dim W_0=9\), und
\[
B=\bigcap_{j=1}^3\ker T_j\subset W_0,\qquad
\dim B=3.
\]
Eine **beliebige binäre Ergänzung** \(W_0=A\oplus B\) allein genügt jedoch nicht: Die vierte Normalform \(NT_4\) braucht \(A\) nicht zu annullieren. Der folgende exakte Test verwendet daher zuerst die ungekürzten neun Koordinaten und zieht erst danach den Dreierquotienten.

Seien \(M\subset W_0\) der binäre Spann aller rohen \(s_t,t_t\) für \(t\in I\) und \(Q_I=\operatorname{span}_K\{s_t+z t_t:t\in I\}\). Weil \(N(a_t)=0\), liegt \(NT_4\) in \(Q_I^\perp\). Die vierte Normalform kann nur dann auf einer p-Zeile von \(I\) nichtnull sein, wenn \(Q_I\ne M_K\): Sind q- und p-Zeile annulliert, sind wegen der invertierbaren Rahmenwahl beide Rohzeilen annulliert. Umgekehrt bedeutet \(Q_I\ne M_K\) genau, dass es **auf der Ebene einer freien Normalform** eine Form gibt, die alle q-Zeilen annulliert und auf wenigstens einer p-Zeile nichtnull ist. Das ist noch keine Realisierbarkeit als \(NT_4\) in den vollen Fehlergleichungen.

Für den kleineren Test sei \(A_I=\operatorname{im}(Q_I\to W_{0,K}/B_K)\) und \(A_{\rm raw}=\operatorname{im}(M_K\to W_{0,K}/B_K)\). Gilt **zusätzlich \(A_I=A_{\rm raw}\)**, so ist
\[
 \dim M_K-\dim Q_I=\dim(M_K\cap B_K)-\dim(Q_I\cap B_K).
\]
Hier lebt der gesamte Rangverlust im Dreierraum. Dies ist ein Test auf **Kerne** der beiden Projektionen, nicht auf frei gewählte Projektionen einzelner Zeilen nach \(B\). Für gegebenes \(Q_I\) und \(M_K\) ist Gleichheit der beiden Kerne genau das Kriterium für \(Q_I=M_K\). Ohne Gleichheit der Bilder muss der Verlust in \(A_{\rm raw}/A_I\) mitgezählt werden; der Dreiertest allein ist dann nicht vollständig.

Die Wirkung dieses Rangkriteriums auf den Fehler folgt direkt: Modulo \(K N\) ist \(u(h_4)_t\) gleich \(a_t\times T_4(p_t)\bmod KN\), weil \(a_t\times b_t\in KN\). Für \(a_t\in V_0\setminus\{0\}\) ist dieser Rest genau dann null, wenn \(T_4(p_t)\in(V_0)_K\). Also verschwindet er bei \(Q_I=M_K\) auf ganz \(I\). Steht ferner \(N\notin\operatorname{span}_K(D,E)\), d. h. \(d\notin L_0\), so ist \(u(h_4)_t=0\) für jedes \(t\in I\) und damit \(f_1|_I=f_2|_I=0\). Bei \(d\in L_0\) darf ein Fehler entlang \(N\) bleiben; auch folgt aus dem Verschwinden des ersten Fehlers auf \(I\) nicht automatisch das des zweiten.

## 3. Gemeinsame Gewichte und isolierter Rechentest

**Hergeleitet.** Für \(t\in\operatorname{supp}F\) gilt \((a_t\times b_t)=\kappa\lambda_t^{-2}N\) mit gemeinsamem \(\kappa\ne0\) (Astra §2; alle rohen binären Rahmen haben auf \(L_0\) dieselbe nichtnullige Normale). Für jede Koordinate \(a_i\) und jedes \(h\in H\) folgt aus \(a_i F\perp Z_4\)
\[
 \sum_{t\in\operatorname{supp}F} F_t\lambda_t^{-2}a_{ti}h_t=0.
\]
Da die \(a_i h\) ganz \(J\) aufspannen, gilt dies für die Auswertung **jeder** rechten Koordinate an den q-Zeilen. Durch den Wechsel zur p-Auswertung derselben rechten Koordinaten gilt daher mit **denselben** \(c_t=F_t\lambda_t^{-2}\):
\[
 \sum_t c_t q_t=0,\qquad \sum_t c_t p_t=0.
\]
Äquivalent ist die gemeinsame Nullrelation der gestapelten Spalten \((\lambda_t^{-1}q_t^*,\lambda_t p_t^*)\). Das ist eine weitere notwendige Bedingung für die Kopplung der vierten Werte. Sie behauptet weder zwei unabhängige Relationen noch eine binäre Relation.

**Nachgerechnet.** Der ZIP-Prüfer zählt die 2825 Unterräume des binären Paarraums \(\mathbf F_2^3\oplus\mathbf F_2^3\) auf. Für jedes Paar \((s,t)\) ist die zugehörige Spalte \(s+zt\); der Rang wird durch alle Minoren exakt in \(\mathbf F_2[z]\) geprüft. Dies ist eine Kontrolle des **isolierten binären** Dreikoordinaten-Büschels, etwa bei vorliegendem gemeinsamen binären Dreiermodell. Die Kerne in §2 müssen nicht selbst aus einem solchen binären Paarraum kommen: Die Linearkombinationen, die den Bildanteil töten, sind im Allgemeinen verschieden und über \(K\). Die Tabelle darf daher **nicht** als vollständige Aufzählung der Nr.-1-Daten oder selbst ihrer projizierten Kerne verwendet werden.

| Rang beider Rohzeilen zusammen | q-Rang | Zahl |
|---:|---:|---:|
| 0 | 0 | 1 |
| 1 | 1 | 28 |
| 2 | 1 | 42 |
| 2 | 2 | 336 |
| 3 | 2 | 462 |
| 3 | 3 | 1956 |

**Hergeleitet.** Bei Roh-Rang zwei und q-Rang eins sind alle von null verschiedenen Paare gleich: Ein primitiver Erzeuger der rationalen Spaltengeraden hat Grad eins (ein konstanter Erzeuger widerspräche Roh-Rang zwei); jeder Polynomfaktor vor diesem Erzeuger ist daher konstant. Bei Roh-Rang drei und q-Rang zwei geben die Kreuzprodukte zweier unabhängiger Spalten einen primitiven Normalenvektor vom Grad eins oder zwei nach Kürzung; Grad null widerspräche Roh-Rang drei. **Nachgerechnet:** Der Prüfer enthält für beide Grade einen Zeugen. Weder diese Beispiele noch die Tabelle prüfen die gestapelte Momentenrelation oder die Lage der Syzygie.

## 4. Wo der Ansatz hängt

**Hergeleitet.** Der genaue verbleibende Test hat zwei Teile, beide für **Nr. 1**: Erstens muss die gestapelte Momentenrelation zusammen mit den drei fehlerfreien Kanälen und den Y-Pfaden den Rangverlust entweder verhindern oder seinen Annullator so festlegen, dass er nicht mit \(u(h_4)=D f_1+E f_2\) vereinbar ist. Zweitens reicht auch bei Ranggleichheit die Aussage \(f_1|_I=f_2|_I=0\) nur außerhalb \(d\in L_0\) und nur auf \(I\). Es fehlt ein Nachweis, dass diese lokale Einschränkung (oder der Normalrest bei \(d\in L_0\)) mit \(Q(d)=0\), dem Y-Träger von \(\mathcal L\) und den vollen Brent-Gleichungen unvereinbar ist. Insbesondere wäre es falsch, aus neun binären Koordinaten die Binarität oder das Verschwinden des vierten Generators zu folgern. Nr. 1 ist damit nicht ausgeschlossen. Kein anderer Rest wurde bearbeitet.

**Nachrechnung:** ZIP entpacken und `python3 pruefer.py` ausführen; erwartete Ausgabe in `ausgabe.txt`.
