> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-astra
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 02.12.2026, 13:23
> - Batch: Auftrag openrouter:batch-1796213120-qhiTPqyMPAiQETRvVkhd, abgegeben 02.12.2026, 13:05, fertig 02.12.2026, 13:15
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 46.749 · Ausgabe 13.078 (davon Denken 9.386) · gesamt 59.827
> - Kosten laut OpenRouter: 0,45 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

Außerhalb der Stufen, ungeprüft, kein Status.

**Ich würde zuerst den Verlust von E2 auf dem tatsächlichen quadratischen Relationsraum messen.** Dafür gibt es eine konkrete Rangfrage, deren positive Antwort die Steigung \(210/43>39/8\) ergäbe. Für beliebige Charakteristik sehe ich zwei prüfbare Ansätze: den Ergänzungsrang der Abflachung und die Zahl der im Scherparameter konstant fortsetzbaren **Einschritt**relationen. Keinen der drei fehlenden Rangsätze kann ich beweisen.

Im Folgenden steht **Ü** für `erkundung/steigung-150-31/uebergabe-chatgpt.md`. Alle Defekte einer Rechnung gehören zu **demselben generischen Rahmen**. Alle nachstehenden Herleitungen und Zielaussagen sind eigene, ungeprüfte Rechnungen; die numerischen Läufe der Dateien habe ich nicht wiederholt.

## 1. Wo die \(V_0\)-Methode endet

Die Steigung \(39/8\) entspricht \(x=5r-24m=3m/8\). **Selbst der hypothetische universelle Satz \(s=0\) käme mit DIM1–DIM3 allein nicht darüber.** Auf dieser Geraden lauten die Gleichungen
\[
 s=2g+3d+3e+h_*,\qquad
 n=\frac{3m}{8}+g+d+e,\qquad
 v=\frac{3m}{8}-g-2d-2e-h_*.
\]
Das Ausweichprofil gegen eine reine \(V_0\)-Schranke ist also
\[
 g=d=e=h_*=s=0,\qquad v=n=3m/8.
\]
Der ganze Defekt steckt in \(H/V_0\): Viele Relationen lassen **einen**, keine muss zwei aufeinanderfolgende Multiplikationsschritte zulassen. Das ist eine Schranke für die *Methode*, kein Beispiel eines Verfahrens. Die gegenwärtige Prosaschranke \(s\le3g+6d\) endet rechnerisch schon bei einem anderen Profil: Gleichheit in S2 bei \(x=6m/31\) verlangt \(v=g=e=h_*=0,\ d=3m/31\). [Ü §§1.2, 6.3, 7.]

**Gegen die gekoppelte Methode ist das reine \(v\)-Profil in Charakteristik \(\ne2\) bereits verloren.** Bei \(g=d=0\) verschwinden im generischen Rahmen die Fehler in Ü §§5.3–5.5, 8.2. Es müsste \(6n\le k-g\) gelten; am Profil wäre das \(18m/8\le15m/8\). Ein Gegenspieler muss also einen Teil des Budgets in positive \(g,d\) verschieben und damit Fehler auf \(H\) zulassen. Beispielsweise erfüllen, in Einheiten eines gemeinsamen Faktors,
\[
 (m,r,x)=(16,78,6),\qquad (g,d,e,h_*,v,s,n)=(0,2,0,0,2,6,8)
\]
alle drei DIM-Gleichungen. Auch die Zahlenabschätzungen L3b, L5, L6 und G2 geben hier keinen Widerspruch: etwa bei \(\varepsilon_\lambda=4,\ b_e=b_{N3}=4,\ r_e=0,\ \dim(V_0\cap H_e)=2\) verlangen sie unter anderem \(4\le8,\ 4\le4,\ 24\le30+q_{\rm err}\). Das ist nur ein Test der genannten Ungleichungen. Unkontrolliert ist nicht jeder Fehlerrang für sich, sondern **wie viel desselben Fehlers die linearen und quadratischen Relationen wirklich benötigen**. Auch \(p=\dim D\) und der Nichtenthaltensdefekt \(\tau\) werden durch DIM nicht bestimmt; Ü §3.1 gibt eine Schranke für \(p\) *mit* \(\tau\), keine Beseitigung von \(\tau\).

## 2. Drei Richtungen, nach Aussicht geordnet

### 1. E2 nur den Verlust auf echten quadratischen Nullrelationen berechnen lassen

**Erste Zielaussage (\(2\ne0\), offen).** Für \(L\subset H=D_N\) setze
\[
 \mathcal K_2(L)=
 \ker\!\left(L^{\,6}\longrightarrow S,\quad
 (h_{ij})_{0\le i\le j\le2}\longmapsto\sum_{i\le j}a_i a_jh_{ij}\right).
\]
Das Bild liegt in \(S=JP_1\), weil \(a_jH\subset J\). Mit dem N3-Raum aus Ü §2.3 teste man
\[
 \boxed{\ t_2:=\dim\mathcal K_2(H)-\dim\mathcal K_2(H_{N3})
                 \ \le\ 4(g+d).\ } \tag{A}
\]
Die Größe links ist der Rang der Projektion **der Nullrelationen** nach \((H/H_{N3})^6\). Die bisherige Rechnung bezahlt pauschal bis zu \(6b_{N3}\), als würden alle sechs Koeffizientenplätze unabhängig zum Verlust beitragen. (A) fordert keine entsprechend starke Schranke für \(b_{N3}\) selbst.

**Ertrag.** Der Beweis von G2 gibt \(\dim\mathcal K_2(H_{N3})\le q_{\rm err}\), nicht bloß die abschließende Dimensionsungleichung. Mit L3a und (A) folgt
\[
 6n\le k-g+t_2+q_{\rm err}\le k-g+6g+7d .
\]
Hier ist \(k=(9m+x)/5\). DIM3 und dann DIM1 liefern
\[
 9m+5g+30e\le19x+5d\le\tfrac{43}{2}x,\qquad
 \boxed{r\ge\tfrac{210}{43}m}.
\]
Die Wahl der Vier hat einen rechnerischen Grund: Mit \(5(g+d)\) anstelle von \(4(g+d)\) erlaubt dieselbe Rechnung im reinen \(d\)-Fall noch \(9m\le24x\), also gerade die alte Grenze. Eine strukturelle Begründung der Vier fehlt. [Ü §§1.2, 2.3 (G2), 5.3 (L3a), 8.2; `erkundung/defektklassifikation/brent-kopplung/pruefnotiz.md`, „Vom Chat nachgesehen“, zum Nullfehlerfall.]

**Schneller Gegenversuch.** Auf einem Verfahren mit positivem Defekt die sechs Produktmatrizen einmal auf \(H\), einmal auf \(H_{N3}\) bilden. Zwei Nullitäten genügen. Ein generisch bestätigtes \(t_2>4(g+d)\) widerlegt (A), auch bei einem langen Verfahren. Für die Suche zuerst Rahmen mit \(6b_{N3}>4(g+d)\) auswählen; außerhalb davon ist der Test tautologisch positiv. Die bisherigen 60 Stichproben testen L1–L7, nicht (A). [`erkundung/steigung-150-31/test/antwort.md`, „Vergleiche über alle Seeds“.]

### 2. Tomars Korrektur: den Spann ergänzbarer Rang-eins-Spalten testen

**Erste Zielaussage (körperunabhängig, offen).** Schreibe \(N=6m+p\), \(\widetilde R=R\Pi^{-1}\) und im vollständigen Verfahren
\[
 I_N-\widetilde R L=P Q^{\mathsf T},\qquad
 \widehat L=\begin{bmatrix}L\\ Q^{\mathsf T}\end{bmatrix},\qquad
 \widehat R=[\,\widetilde R\ \ P\,].
\]
Beide Zusatzfaktoren haben \(p\) Spalten; \(\widehat R\widehat L=I_N\). Fixiere zunächst nur einen korrigierten Rang-zwei-Kern, also die \(\ell\) Blockpaare mit \(\widehat R_\Omega\widehat L_\Omega=I_{2\ell}\). Bilde den Spann \(T\) aller möglichen angehobenen Rang-eins-Spalten \((x\otimes B,\eta)\), die

1. von \(\widehat R_\Omega\) annulliert werden und
2. eine angehobene Rang-eins-Zeile \((y^{\mathsf T}\otimes C,\xi^{\mathsf T})\) besitzen, die \(\widehat L_\Omega\) annulliert und auf der eigenen Spalte den Wert eins hat.

Die Tensorprodukte stehen in der Indexordnung der Abflachung; \(\eta,\xi\in K^p\). Mein erster Test wäre die **hinreichende**, potentiell leichter widerlegbare Aussage
\[
 \boxed{\quad \ell>m+p,\quad 2\ell\le N
       \quad\Longrightarrow\quad \dim T<N-2\ell.\quad} \tag{B}
\]
Sie kontrolliert den **Ergänzungsrang**, nicht nochmals den Rang von \(I-\widetilde R L\). Genau diese Unterscheidung ist nötig: Der isolierte Sechserkern bei \(m=4,p=1\) verletzt \(\ell\le m+p\) bereits, besteht aber den Ergänzungstest nicht. Auch \(\dim W_0\ge2\ell\) ist als Ersatz falsch. [`erkundung/abflachung-bloecke/allgemein/antwort.md`, §§A „Gegenbeispiel zur Dimensionsschranke“, B „Ergänzung zu einer vollständigen Abflachung“; zum exakten Fall bis \(m=5\): `erkundung/abflachung-bloecke/m5/beweis.md`, §§1–4.]

**Wo Brent eingreift.** Im vollständigen Verfahren ist \(\iota(\operatorname{im}Q)=D\). Ist eine Basis von \(D\) gewählt, so sind durch GEM-2 auf \(Z\) die Werte von \(-\mathcal E_{0,\bullet}^{\mathsf T}\) bereits durch das Paar \((u,Q(j))\) vorgeschrieben (hier ist \(Q(j)\) der zweite Brent-Fehler, nicht der Matrixfaktor). Ferner hat \(\mathcal E_{1,\bullet}\) exakt Rang \(p-g\). Man darf also nicht für jeden fremden Block eine eigene Rang-\(p\)-Korrektur wählen. Scheitert (B) für nackte Kerne, wäre zuerst zu prüfen, ob der Zeuge diese **gemeinsamen** Zeilen- und Bildbedingungen erfüllt. Die Gram-Form selbst ist laut `erkundung/abflachung-bloecke/literatur/einordnung.md`, „Vom Chat nachgesehen“, bekanntes Werkzeug; die Brent-Identifikationen stehen in Ü §§2.1–2.2. Keine eigene Literaturprüfung.

**Ertrag und Gegenversuch.** Eine vollständige Ergänzung liefert \(N-2\ell\) unabhängige Spalten in \(T\). Somit gäbe (B) \(\ell\le m+p\). Die exakte Übersetzung in DIM1 ist
\[
 x=v+g+2d+2e+h_*=m-5(\ell-m-p),
\]
denn \(r=6m+p-\ell\). Also \(x\ge m\), d. h. **Steigung \(5\)**; ein additiver Zuschlag \(C\) auf der Blockseite ergäbe \(r\ge5m-C\). Zur Widerlegung von **(B)** genügt schon ein Kern oberhalb \(m+p\), für den die zugelassenen Spalten den ganzen Kern von \(\widehat R_\Omega\) aufspannen. Er braucht kein Verfahren zu sein. Der vorhandene binäre Test bei \(p=1\) lässt sich genau mit diesem Abbruchkriterium verwenden; bei \(m=4,\ell=6\) fand er höchstens zehn statt der nötigen dreizehn Dimensionen. [Dieselbe Datei, §B.]

### 3. Zweiter Scherwert auf einer Einschrittrelation statt dritter Ableitung auf \(V_0\)

**Erste Zielaussage (körperunabhängig, offen).** Verwende die unskalierten Polynome aus Ü §5. Für \(q_z\xi\in H\) seien \(\eta_1,\eta_2\) die eindeutigen Fortsetzungen mit \(q_z\eta_i=a_iq_z\xi\). Der Raum dieser Tupel hat Dimension \(n\). Setze
\[
 R_i(X)=A_0(X)q_X\eta_i-A_i(X)q_X\xi .
\]
Sei \(f\) die Dimension des Teilraums, auf dem **mit denselben Koeffizienten** beide \(R_i(X)\) identisch null sind. Teste
\[
 \boxed{n-f\le g+d.} \tag{C}
\]
Das misst den Verlust beim Fortsetzen **eines** Schritts auf das ganze Büschel, auch wenn \(V_0=0\). Eine gewöhnliche dritte \(X\)-Ableitung bringt bei festgehaltenem Tupel nichts: \(R_i\) hat Grad höchstens zwei. Totales Ableiten differenziert dagegen auch die unbekannten Koeffizienten und liefert nicht ohne weiteren Rangsatz eine zusätzliche Nullbedingung. Ein zweiter unabhängiger Wert \(w\) gibt einen exakten Test: Neben \(R_i(z)=0\) sind \(R_i'(z)=R_i(w)=0\) äquivalent zu \(R_i\equiv0\), auch in Charakteristik zwei. Das ist **noch kein Beweis** für (C). Der ältere Zweirahmenvergleich auf \(V_0\) kontrolliert eine Zweierkette und lässt einen Verlust über \(\ker F_0\); er liefert (C) nicht. [`erkundung/astra-erweiterung-7/openrouter/antwort.md`, §§1, 2, 4.]

**Ertrag.** Auf dem \(f\)-Raum verschwinden beide Brent-Paare \(F_i\): Der erste Fehler ist bis auf den invertierbaren Faktor die erste Ableitung, der zweite der **Koeffizient von \(X^2\)**, ohne Division durch zwei. Aus D2* folgt auf \(\Omega\) erst \(\pi(h)=-b_0h\), dann \(\pi(a_i h)=-b_i h\). Die lineare N3-Auswertung ist dort anwendbar: Auf eine Relation \(\sum a_i h_i=0\) angewandt gibt \(\pi\) auf \(\Omega\) die Gleichung \(\Theta(h)=0\); auf \(Y\) folgt sie aus \(b_i=b_0a_i\). Injektivität von \(\Theta\) zeigt \(3f\le m\). [Ü §§1.1, 2.2–2.3, 5.4, dort die ausmultiplizierte Formel für \(R_\lambda\).] Mit (C) und DIM3 folgt
\[
 3(n-g-d)\le m,\qquad 4m+15e\le9x,\qquad
 \boxed{r\ge\tfrac{44}{9}m}.
\]

**Schneller Gegenversuch.** Für \(f\) braucht man weder Ableitungssoftware noch den Schnitt zweier separat gewählter Basen: Die drei Koeffizienten jedes der beiden \(R_i\) bilden ein einziges konstantes lineares System in \((\xi,\eta_1,\eta_2)\). Seine Nullität ist \(f\). Daneben \(n,g,d\) im generischen Rahmen bestimmen. Schon ein Beispiel mit \(n-f>g+d\) verwirft (C). Besonders informativ wäre ein Test in Charakteristik zwei bei kleinen \(g+d\); ein bloßer Vergleich zweier unabhängig fortgesetzter Tupel testet die Aussage nicht.

**Charakteristik zwei und Priorität.** (A) benutzt den quadratischen Symmetrieschritt von E2 und trägt in dieser Form **nicht** in Charakteristik zwei. (B) und die Implikation **(C) ⇒ \(44/9\)** sind charakteristikfrei; offen sind jeweils die eingerahmten Rangsätze. Für den nächsten Versuch würde ich in ungerader Charakteristik \(t_2\), in Charakteristik zwei \(n-f\) messen. Beide Tests können die jeweilige Richtung an einem bekannten, auch nicht minimalen Verfahren verwerfen, bevor man eine allgemeine Beweiskette darauf aufbaut.
