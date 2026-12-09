> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 09.12.2026, 05:44
> - Batch: Auftrag openrouter:batch-1796774377-GnmJR1482sh3rQIOItB8, abgegeben 09.12.2026, 00:59, fertig 09.12.2026, 01:05
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 12.109 · Ausgabe 11.564 (davon Denken 8.741) · gesamt 23.673
> - Kosten laut OpenRouter: 0,28 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status.

**hergeleitet (Prosa)** — In Charakteristik zwei kann eine lineare Relation zwischen den Produkten \(A_uB_u\) einen festen zweidimensionalen Raum in *jeder* Paarsumme erzeugen, ohne dass \(\ell>m\) eingeht. Für die Sechserkerne lässt sich aus den Messdaten die Zugehörigkeit von \(T_6\) zur generischen Paarsumme herleiten; ob die feste Ebene tatsächlich aus einer solchen Relation stammt, bleibt offen. Ich grenze die fehlende Aussage auf den Rangabfall einer expliziten Matrix mit sechs Zeilen ein und breche vor der Frage nach Rang-zwei-Rahmenspalten ab.

**übernommen (Quelle)** — Ich verwende die Blockgleichungen und die Definitionen von \(X,W_0,W_y\) aus `begleitdatei-konik-rahmen.md` §3, das \(\Omega\)-Netz und den Hinweis \(I_2\in\mathfrak{sl}_2\) aus §6 sowie die Fragestellung aus §§7–8. Die Messwerte stammen aus `claudecode-paartest-sechserkerne.md` §§1–3 und der Rohausgabe §8. Dabei ist zwischen zwei Gleichheiten zu unterscheiden: Für **jeden einzelnen** Kern folgt aus Inklusion und Dimensionsgleichheit, dass sein Vollschnitt über \(\mathbb F_{16}\) und \(\mathbb F_{64}\) die Skalarerweiterung seines \(\mathbb F_4\)-Schnitts ist. Die koordinatenweise Gleichheit **zwischen verschiedenen** Kernindizes wird in der Rohausgabe nicht geprüft: `[s1]` gibt eine Basis für Index 0 aus, `[s2]` nur Dimensionen. Das folgende Argument benötigt diese zweite Gleichheit nicht.

### 1. Eine Relation, die alle Paarsummen zugleich trifft

**hergeleitet (Prosa)** — Setze \(E=K^\ell\) und fasse die Blockdaten in einer linearen Abbildung zusammen:
\[
 F:E\otimes\mathfrak{sl}_2\longrightarrow K^{3\times m},
 \qquad e_u\otimes M\longmapsto A_u M B_u .
\]
Ihr Bild ist \(W_0\); es liegt in \(X\), denn \(\operatorname{tr}(C_j A_u M B_u)=\delta_{ju}\operatorname{tr}M\). Für \(y=(a,b)\) gilt in **Charakteristik zwei** mit \(w_y=(b,a)^{\mathsf T}\)
\[
 N_y=w_y y=ab I_2+b^2 E_{12}+a^2 E_{21},\qquad
 W_y=F(E\otimes K N_y).
\]
Entscheidend ist nicht nur, dass \(I_2\) spurlos ist: Es liegt auf **keiner Sekante durch zwei verschiedene Konikpunkte**. Modulo \(K I_2\) haben \(N_{(a,b)}\) und \(N_{(c,d)}\) die Koordinaten \((b^2,a^2)\) und \((d^2,c^2)\); ihre Determinante ist \((ad-bc)^2\). Für jedes verschiedene Paar bilden also \(I_2,N_y,N_z\) eine Basis von \(\mathfrak{sl}_2\). Hier gibt es keine weitere Bedingung an \(|K|\).

**hergeleitet (Prosa)** — Schreibe \(D_u=A_uB_u\) und betrachte den Relationsraum
\[
 H=\{h\in E:\ \textstyle\sum_u h_uD_u=0\}.
\]
Für \(h\in H\) und beliebiges \(M\in\mathfrak{sl}_2\) entwickle \(M\) in der eben angegebenen Basis. Nach Anwendung von \(F(h\otimes-)\) verschwindet der \(I_2\)-Anteil. Die beiden übrigen Anteile liegen in \(W_y\) und \(W_z\). Damit erhält man den **vom Punktepaar unabhängigen Unterraum**
\[
 T^{\rm rel}:=F(H\otimes\mathfrak{sl}_2)
   =F(H\otimes K E_{12})+F(H\otimes K E_{21})
   \ \subseteq\ J_Y
\]
für jede Punktmenge \(Y\) mit mindestens zwei Punkten. Das ist eine hinreichende Kerneigenschaft für \(J_Y\ne0\): Eine Relation der Produkte \(A_uB_u\) darf nach Einschub von \(E_{12}\) oder \(E_{21}\) nicht mehr verschwinden. Eine einzige Relation, deren zwei Einschübe unabhängige Bilder haben, reicht für eine Ebene. Weder die Zahl \(m\) als Vergleichswert für \(\ell\) noch ein Rahmen kommt in diesem Schluss vor.

**hergeleitet (Prosa)** — Die Relation lässt sich direkt am \(\Omega\)-Netz lesen. Sei \(\ker\nu_u=\operatorname{im}A_u\). Für \(j\ne u\) verschwindet \(D_u C_j\) auf dieser Ebene, also ist \(D_u C_j=v_{uj}\nu_u\) mit \(v_{uj}\in\operatorname{im}A_u\). Dagegen ist \(D_j C_j\) die Projektion auf \(\operatorname{im}A_j\), also \(D_j C_j=I_3-k_j\nu_j\) mit \(\nu_j(k_j)=1\). An der \(j\)-ten Netzspalte gilt folglich
\[
 \Big(\sum_u h_uD_u\Big) C_j x
 =h_j x-h_j k_j\nu_j(x)+\sum_{u\ne j}h_u v_{uj}\nu_u(x).
\]
Gesucht ist eine Aufhebung mit **denselben** Koeffizienten \(h_u\) an allen Netzspalten. Spannen die Bilder der \(C_j\) nicht ganz \(K^m\) auf, muss die Relation zusätzlich auf einem Komplement gelten. Die Minorenteilbarkeit aus Begleitdatei §6 zeichnet die Ebenen \(\nu_u=0\) aus, liefert aber keinen solchen Koeffizientenvektor. Auch die Einschübe darf man nicht aus den Minoren ablesen: \(A_u\mapsto A_u g_u,\ B_u\mapsto g_u^{-1}B_u\) lässt Produkte, Netz und Blockgleichungen unverändert und konjugiert die eingesetzte Matrix \(M\) blockweise.

**hergeleitet (Prosa)** — Daraus ergibt sich eine kurze endliche Prüfung **über \(\mathbb F_2\) allein**. Bilde die drei Matrizen \(D_I,D_+,D_-\) mit \(u\)-ter Spalte \(\operatorname{vec}(A_u M B_u)\) für \(M=I_2,E_{12},E_{21}\), und sei \(L\) eine Basismatrix von \(\ker D_I\). Zu prüfen ist
\[
                  \operatorname{rang}[\,D_+L\mid D_-L\,]=2. \tag{1}
\]
Trifft (1) für einen der gemessenen Kerne zu, ist sein \(T_6\) durch \(T^{\rm rel}\) identifiziert: Die Inklusion oben liefert zwei Dimensionen von unten, der gemessene Vollschnitt über \(\mathbb F_4\) zwei von oben. Mehr noch: Über **jedem** \(K\supseteq\mathbb F_4\) wäre der Vollschnitt dann genau die Skalarerweiterung dieser Ebene. Neue Sekanten können die obere Schranke nur senken und den Relationsraum nicht entfernen. Für beliebige *benutzte* Punktmengen folgt die Inklusion, nicht notwendig die Gleichheit.

### 2. Was auch ohne die Relationshypothese folgt

**hergeleitet (Prosa)** — Es lässt sich genauer angeben, wo eine andere Erklärung nötig wäre, falls (1) zu kleinen Rang hat. Setze \(\mathcal R=\ker F\). Beim Sechserkern ist \(\dim\mathcal R=18-11=7\) nach dem Messwert für \(W_0\). Jede Sekante hat eine eindeutig normierte Gleichung \(q(I_2)=1\); schreibe \(q(E_{12})=s,\ q(E_{21})=t\). Ihre Konikpunkte sind die Nullstellen von
\[
                  q(N_{(a,b)})=s b^2+ab+t a^2 .
\]
Der Mischterm garantiert verschiedene Nullstellen über dem algebraischen Abschluss. Über \(K\) muss die Form zusätzlich zerfallen. Sei \(\rho_{s,t}=1_E\otimes q\) und \(M(s,t)\) die \(6\times7\)-Matrix von \(\rho_{s,t}|_{\mathcal R}\) in einer festen Basis von \(\mathcal R\). Ihre Einträge sind affin-linear. Für \(\xi=F(\widetilde\xi)\) gilt an einem zerfallenden Parameter exakt
\[
 \xi\in W_y+W_z
 \quad\Longleftrightarrow\quad
 \rho_{s,t}\widetilde\xi\in\operatorname{im}M(s,t). \tag{2}
\]
Denn rechts lässt sich der Lift um eine Relation so ändern, dass er in \(E\otimes\ker q=E\otimes\langle N_y,N_z\rangle\) liegt.

**hergeleitet (Prosa)** — Der \(\mathbb F_4\)-Vollschnitt eines \(\mathbb F_2\)-Kerns ist Frobenius-stabil, da Frobenius die Paare permutiert. Wähle also für jeden Kern zwei \(\mathbb F_2\)-Basisvektoren seines Schnitts und für jeden davon einen \(\mathbb F_2\)-Lift \(\widetilde\xi\). Sei \(r_*\) der Rang von \(M(s,t)\) über \(\mathbb F_2(s,t)\). Dann gilt (2) für jede dieser beiden Richtungen **auf dem ganzen Ort mit Rang \(r_*\)**, soweit der Parameter ein rationales Punktepaar beschreibt. Hier geht die **Körpergröße** substanziell ein: Jeder \((r_*+1)\)-Minor von \([M(s,t)\mid\rho_{s,t}\widetilde\xi]\), sofern vorhanden, hat Grad höchstens sechs. Nach der \(\mathbb F_{16}\)-Messung verschwindet er an allen dort zerfallenden Parametern. Für festes \(s\) sind das mindestens acht Werte von \(t\), denn die Zerfallsbedingung lautet \(\operatorname{Tr}_{\mathbb F_{16}/\mathbb F_2}(st)=0\). Interpolation zuerst in \(t\), dann an den sechzehn Werten von \(s\), macht den Minor zum Nullpolynom. Ist \(r_*=6\), ist die Behauptung am Ort vollen Rangs ohnehin unmittelbar. Eine neue Sekante über einem größeren Körper könnte \(T_6\) somit **nur an einem Rangabfall von \(M\)** verkleinern.

**offen** — Die fehlende strukturelle Aussage ist, warum die beiden Richtungen **auch bei Rangabfall** im Bild bleiben. (1) wäre eine hinreichende Antwort aus den Blockdaten; weder \(D_I\) noch sein Relationsraum stehen in den angehängten Rohausgaben. Falls (1) nicht greift, lautet die verbleibende Aussage für Persistenz über allen Erweiterungen exakt: Für jeden der zwei Lifts und jedes \(0\le k<r_*\) sollen die \((k+1)\)-Minoren der erweiterten Matrix auf dem Nullort der \((k+1)\)-Minoren von \(M\) verschwinden. Das ist endlich durch Zugehörigkeit zum Radikal des jeweiligen Minorenideals über \(\overline{\mathbb F}_2\) prüfbar; dort zerfällt jede der normierten Formen. Keine dieser Rechnungen wurde hier ausgeführt.

**offen** — Vom Überschuss ist der gemessene Effekt in einem präzisen Sinn getrennt: Bei gleichem \(\ell-m=0\) haben die Sechserkerne und die HK-Kontrollen verschiedene Vollschnitte (`claudecode-paartest-sechserkerne.md` §§2–3). Das macht den Vollschnitt nicht zu einer Funktion des Überschusses; es macht ihn aber auch nicht zu einem Mechanismus, der einen Rahmen mit Überschuss trägt. Ohne Identifikation des tatsächlich wirksamen Kernmechanismus ziehe ich nach der Abbruchregel keinen Schluss über das Parken auf der B-Seite.
