Außerhalb der Stufen, ungeprüft, kein Status.

# E₁₁ über F₂: generische Normale, Fano-Filter und drei Farben

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Nur lesend, kein Lean und keine Suche nach einem vollständigen 54er. Die neuen Schlüsse sind Prosa zur Gegenlesung. Δ bezeichnet hier den Split-Flattening-Überschuss Δ_A, \(q_\Omega\) den im Repo mit \(q\) bezeichneten Quotientenrang, nicht die Körpergröße.

## Kurztabelle

Die Spalte „vorher“ setzt bereits Opus' binäres \(\delta_T=0\) und die älteren Gram-Ausschlüsse an. Die Zeilen zählen **Hilfstupel**, keine Verfahren. Geometriefilter ohne Koeffizientensuche sind nicht von der Zahl abgezogen.

| Zweig \((\Delta,u,d_\Omega,q_\Omega)\) | Lage vorher | Lage über F₂ nach diesem Durchgang | Begründung |
|---|---:|---|---|
| Δ≤1 | leer | unverändert | Gram-1 §§4–6 **übernommen**; 6 Tupel im ursprünglichen Opus-Filter **nachgerechnet** |
| (2,0,1,1) | 13 | 13; der Ω-Annullator sitzt auf höchstens zwei ursprünglichen Linksfaktoren | Fano-Kubiken und Momenttest, §2, **hergeleitet/nachgerechnet** |
| (2,1,0,1) | 17 | 13; derselbe Ω-Trägerfilter; fünf mögliche Y-Farbverteilungen | §1 entfernt 4; §§2–3 geben notwendige Geometrie, **hergeleitet/nachgerechnet** |
| (2,1,1,0) | 11 | 7; dieselben Y-Farben und punktweiser Farbfilter; kein Ω-Annullator dieses Typs | §1 entfernt 4; §3, **hergeleitet/nachgerechnet** |
| (3,1,1,1) | 125 | 121; Ω-Träger muss den Rangtest §2 erfüllen, außerdem lokaler Kreuzverhältnistest bei \(B=1,\nu=0\) | §1 entfernt 4; §§2,4, **hergeleitet/nachgerechnet** |
| (4,2,1,1) | 132 | 130; Farbverteilungen siehe §3, Ω-Momenttest bleibt notwendig | §1 entfernt 2; §§2–3, **hergeleitet/nachgerechnet** |
| Gesamt | 298 von Opus' 306 | **284** als numerische Obermenge | 14 weitere Tupel im generischen Rahmen fallen. E₁₁ bleibt offen; C₁₂ nicht weiter untersucht. |

**Kurzbefund.** Die Fano-Binarität greift bei E₁₁, aber das A₁₀-Endspiel mit zwei binären Relationen ist nicht übertragbar. Die hypothetische Zerlegung hat einen schmaleren geometrischen Suchraum, jedoch bleiben Defektfälle ohne Ausschluss, insbesondere bei \(k_H\le9\) und Δ=3,4.

## 0. Eingänge und freier Rahmen

**Übernommen.** Restprofile §§0,3,5.1–5.2,6.3,9 liefern \(K'=S=JP_1\) der Dimension 21, \(C=SP_1\) der Dimension 34, \(H\) der Dimension vier, \(V_0=0\), \(Z=\Theta(J^3_0)\subset F^\Omega\), \(\dim Z=12\) und \(Z\cap S=0\). Damit ist \(Z=\sum_{i=0}^2n_iH\), wobei \(n=a\times b\) die stellenweise Normale ist: \(\Theta\circ\Delta\) liefert diese Darstellung, und wegen \(V_0=0\) hat sie bereits Rang zwölf. \(\Delta=u+d_\Omega+q_\Omega\), \(|\Omega|=12+\Delta\), \(|Y|=42-\Delta\) und \(\ell_0=d_\Omega+q_\Omega-u\). Insbesondere Δ≤4. Den Rang-1-Gram-Ausschluss und die expliziten Teilfilter aus Gram-2 §7 verwende ich nur in ihrer jeweiligen Reichweite. Opus §3.5 entfernt über F₂ den Diagonalverlust, nicht E₁₁ selbst. Die „60“ aus Gram-2 sind eine char-2-Zahl nur bei Δ=2; nach Kombination mit Opus bleiben dort 41 vor den neuen generischen Ausschlüssen.

**Hergeleitet.** Wir können die erste äußere Koordinate als generische Linearform \(\ell\) wählen, die auf keinem der sieben Fano-Punkte null ist. Nach Rückzug in die binären äußeren Koordinaten ist bei einer Ω-Stelle mit ursprünglichem Linksfaktor \(A_t\) die rohe erste Spalte \(A_tv\), mit generischer innerer Richtung \(v\), und \(\lambda_t=\ell(A_tv)\). Die Rohgerade ist der Spaltenraum von \(A_t\). Für die folgenden Aussagen über generische Identitäten kann man \(v=(1,z)^T\) und \(\ell=(1,x,y)\) verwenden; der bewegte SC/FE-Rahmen liefert dieselbe rationale Betrachtung nach einem invertierbaren Wechsel und nötigenfalls Konstantenerweiterung. Insbesondere bleiben Quotientenidentitäten solche über dem Funktionenkörper, nicht Aussagen bei zufälliger endlicher Spezialisierung.

**Hergeleitet.** Beim Wechsel des äußeren Normalisierers mit Quotient \(s_0=a'_0(a)\) gilt \(J'=J,\ H'=s_0H,\ V'_0=s_0^2V_0,\ S'=S/s_0,\ C'=C/s_0^2,\ Z'=Z/s_0\); äußere Koordinatenwechsel sind bei Tripeln mitzudenken. Für \(H'\) und \(V_0'\) folgt dies direkt aus \(P'_1=P_1/s_0\); für \(Z'\) aus der syzygienbasierten Definition von \(\Theta\). \(k_H,L,u,d_\Omega,q_\Omega\) bleiben gleich. Die einzelnen Fehlerränge \(B,R,\nu\) beanspruche ich **nicht** als invariant; sie werden im gewählten generischen Rahmen gemessen. Der Opus-Profilfilter ist dort erneut anwendbar, und \(n=4\) trennt E₁₁ von A₁₁.

## 1. Vierzehn Ausschlüsse durch die richtige generische Normierung

**Hergeleitet.** In den beiden gerichteten Koordinaten ist \(c=b+b_0a\) ein nichtnulliger Vektor des Schnitts von Rohgerade und \(\ker\ell\). Weil \(\ell\) keinen Fano-Punkt annulliert, haben verschiedene Rohgeraden verschiedene Schnittpunkte mit \(\ker\ell\). Also klassifiziert ein konstanter Quotient \(c_\mu/c_\lambda\) auf einem Träger den Träger in **einer** Fano-Rohgeraden. Das gilt nach Wahl zweier unabhängiger guter Richtungen; drei zusätzliche generische Parameter sind dafür nicht nötig. Ein nichtnulliger Vektor aus \(U\) auf einem solchen Träger widerspricht dem Annullatorverbot (25) bei \(k_H\ge10\).

* **Hergeleitet:** \(u=1,a_b=1,B=1,R=\nu=0\). Die beiden Fehler \(u_\lambda,w_\lambda\) liegen auf \(H\) in \(U\) (Restprofile (16) und §5.1), und \(b_0U\subset U\). Aus (2) folgt \(c_\lambda\mathcal B\subset U\), wegen Dimension eins und invertierbarem \(c_\lambda\) auf Ω sogar Gleichheit. Für zwei gute Richtungen ist \(U\) somit ratio-invariant und der Quotient auf seinem Träger konstant. Das oben genannte Annullatorverbot greift.
* **Übernommen und hergeleitet:** Bei \(u=2,B=3,R=1,\nu=0,k_H\ge10\) bleibt nach Restprofile §5.2 nur der Ein-Ratio-Fall auf \(\operatorname{supp}U\). Die neue Wahl des generischen Normalisierers übersetzt auch ihn direkt in eine Fano-Gerade. Wieder genügt (25); ein \(0\ne h\in V_0\) wird nicht gebraucht.

**Nachgerechnet.** Der erste Punkt entfernt 12 Tupel (je vier in den beiden \(u=1\)-Haushalten bei Δ=2 und im \(u=1\)-Haushalt bei Δ=3). Der zweite entfernt 2 bei Δ=4. Das sind Ausschlüsse von Fehlertupeln im **generischen** Rahmen, keine Behauptung über dieselben Fehlerränge in einem Spezialrahmen.

## 2. Die Fano-Kubik transportiert einen Ω-Annullator

**Hergeleitet.** \(ZP_1\subset C\): Für einen beliebigen äußeren Normalisierer ist \(Z'\subset C'\); die Skalierung aus §0 gibt \(s_0Z\subset C\). Die zulässigen Normalisierer spannen \(P_1\). Außerdem gilt über F₂ die zusätzliche Inklusion
\[
  \lambda^{-1} Z \ \subset\ C\cap F^\Omega .
\]
Zum Beweis darf man außen in den ursprünglichen binären Koordinaten rechnen und \(a_t=A_tv/\lambda_t\) als homogenen Vektor schreiben. Die drei Komponenten von \(a_t\times a_t^{[2]}\) verschwinden auf Y, weil dort \(A_tv\) proportional zu einem binären Punkt ist. Auf Ω sind sie dieselben Normalenkomponenten wie bei \(n=a\times b\), multipliziert mit \(\lambda_t^{-1}\) und einem gemeinsamen nichtnulligen Skalar: für binäre Spalten \(p,q\) ist
\[
 (s p+t q)\times(s p+t q)^{[2]}=st(s+t)(p\times q).
\]
Der gemeinsame äußere Rahmenwechsel wirkt nur durch eine invertierbare gemeinsame Matrix auf den Komponenten. Multiplikation der Kubiken mit \(H\) landet in \(HP_3\subset JP_2=C\). Hier folgt die Inklusion aus \(HP_1\subset J\), nicht aus einer fehlerfreien Brent-Pfadgleichung.

**Hergeleitet.** Für \(q_\Omega=1\) wähle \(0\ne f\in(C\cap F^\Omega)^\perp\) innerhalb \(F^\Omega\). Dann liegen in \(K_Z=Z^\perp\) auf Ω die vier Vektoren
\[
   f/\lambda,\qquad f,\qquad a_1 f,\qquad a_2 f ,
   \qquad \dim K_Z=\Delta .
\]
Sei \(I\) die Menge der **verschiedenen** ursprünglichen binären Rang-zwei-Linksfaktoren auf seinem Träger. Über dem Funktionenkörper hat die Spaltenmatrix \(P_I=((1,A_tv))_{t\in I}\) Rang ≤Δ. Mehr noch: Definiere die Momentmatrix mit Spalten \(N_t\otimes(1,A_tv)\), \(N_t\) die binäre Normale der Rohgeraden. Für jedes \(h\in H\) annihiliert sie den Vektor mit Gruppensummen \(\sum_{s:A_s=A_t}f_sh_s/\lambda_s^3\). Dies folgt durch Einsetzen der vier Vektoren oben in die Paarungen mit \(n_iH\). Ist die Spalte bei \(A_t\) nicht im Spann der übrigen, muss die zugehörige Gruppensumme für alle \(h\) null sein. Dann liegt die auf diese Gruppe eingeschränkte Version von \(f\) ebenfalls in \(K_Z\). In den disjunkten Gruppenkoordinaten ergibt sich ein zweiter Test: Die Zeilen von \(P_I\) und die Einheitsvektoren zu allen solchen unabhängigen Spalten müssen **zusammen** Rang höchstens Δ haben. Keine Annahme der Einfachbelegung.

**Nachgerechnet.** Bei Δ=2 sitzt \(I\) in einem linearen Zweiraum der homogenisierten Auswertungen \((1,A_tv)\). Von den 651 Zweiräumen mit mindestens zwei Linksfaktoren enthalten 609 genau zwei und 42 genau vier. In den Vierergruppen hat die Momentmatrix vollen Spaltenrang, auch für jedes Teilset. Bei drei oder vier Faktoren wären daher mindestens drei disjunkt unterstützte Vektoren in \(K_Z\), unmöglich. **Also höchstens zwei verschiedene ursprüngliche Linksfaktoren** in beiden \(q_\Omega=1\)-Haushalten bei Δ=2. Das ist keine Aussage „höchstens zwei Ω-Terme“. Bei genau zwei Faktoren spannen die beiden Gruppeneinschränkungen von \(f\) bereits \(K_Z\).

**Nachgerechnet.** Bei Δ=3 und \(|I|>3\) lässt der kombinierte Test nur die im Anhang gezählten Träger in 7 maximalen Sechser- oder 21 maximalen Zwölfergruppen zu; mögliche Größen sind 4, 5, 6, 8, 9, 10, 11, 12. Insbesondere gibt es keinen Siebenerträger dieses Annullators. Das ist eine Obermenge zulässiger **beschrifteter Faktormengen**. Die Matrixränge sind generisch exakt: \(v=(1,z)\), die Minoren der Momentmatrix haben Grad höchstens neun (drei konstante und neun höchstens lineare Zeilen), geprüft bei einem Element vom Grad zehn. Für Δ=4 ist der kombinierte Rangtest notwendig, aber keine entsprechende Abzählung behauptet.

## 3. Was von Astras drei Farben bleibt

**Hergeleitet.** Sei \(\mathcal V\subset F^3\otimes F^{11}\) der 21-dimensionale Zeilenraum der generischen Pfadwerte \(z_t=a_t\otimes q_t\), und \(\mathcal V_Y\) der Span der Y-Zeilen, Dimension \(21-u\). Die Auswertung des binären quadratischen Pfads in den drei ursprünglichen binären Argumenten definiert lineare Operatoren \(M_c:\mathcal V\to\mathcal V\): Die drei Koeffizientenmatrizen haben Spalten in \(K'=S\), und die generische Anfangsmatrix hat genau diesen Spaltenraum. Das folgt wie bei Astra direkt aus den drei Brent-Nebenbedingungen; die Rohform ist \((A_t v)\otimes(\beta_t^T J_2v)\) mit der Vertauschungsmatrix \(J_2\). Die drei binären Auswertungen bestimmen jeden quadratischen Pfad. Gemeinsame Rahmenwechsel und Normierung pro Stelle ändern daran nichts.

Für Farbe \(c\) spanne \(W_c\) aus den Y-Zeilen \(z_t\), deren binärer Linksfaktor beim Argument \(c\) null ist. Ihre \(\beta=b_0\)-Werte sind innerhalb der Farbe gleich. Die Zeilen \((z_t,\beta_t z_t)\) auf Y sind unabhängig, weil \(F^Y=S_Y+\beta S_Y\); damit ist \(\dim W_c=|Y_c|\). Für \(\ell_0=0\) bilden diese Paare eine Basis von \(\mathcal V_Y^2\). Definiere \(G_c=W_{c'}\cap W_{c''}\), wobei \(c',c''\) die anderen Farben sind. Auf \(G_c\) ist nur die Pfadauswertung bei \(c\) nicht null; sie ist ein festes nichtnulliges Vielfaches der Identität, da der generische Anfangswert durch Interpolation daraus folgt. Die Summe der drei Schnitte ist direkt. Zweimal die Summe der Dimensionen der W-Räume minus dreimal \(\dim\mathcal V_Y\) gibt die untere Schranke \(21-u\) für die Summe der Schnittdimensionen. Also \(\mathcal V_Y=\bigoplus_c G_c\), \(d_c=\dim G_c\), und \(|Y_c|=(21-u)-d_c\). Für \(\ell_0>0\) liefert dieselbe Rechnung nur mindestens \(21-u-2\ell_0\) reine Dimensionen.

**Hergeleitet.** Bei \(\ell_0=0\) ist der rechte Gram-Kern \(\mathscr D=U^2\) (Gram-2 (6)–(8)). Für festes Argument \(c\) und unabhängiges binäres Argument \(d\) betrachten wir die Ω-Vektoren \((A_t d)\otimes(\beta_t^TJ_2c)\). Paarung mit den tatsächlichen \(\gamma_\omega\) ergibt die Identitätsmatrix auf Ω plus eine Korrektur von Rang höchstens \(u\): In (8) kontrahiert man links mit \(c^TJ_2\) und rechts mit \(d\); nach Kontraktion der zwei Komponenten von \(U^2\) mit \(d\) liegen alle Korrekturzeilen in \(U\). Die Paarung mit \(\gamma_\omega\) kann auf \(\mathcal V\) nicht einfach als null behandelt werden. Für den generischen Pfadwert (gleiches Argument links und rechts) verschwindet nur der Identitätsterm. In der verbleibenden Korrektur liegen wieder alle Zeilen in \(U\). Das Bild von \(\mathcal V\) unter diesen Paarungen hat damit Rang höchstens \(u\). **Nach** Quotientieren modulo \(\mathcal V\) bleiben mindestens \(|\Omega|-2u=12\) unabhängige Klassen; der zweite Abzug ist nötig, wenn man nicht einen eigenen Verschränkungssatz nachweist.

Sei \(d_c+e_c=\dim M_c(\mathcal V)\); dann \(e_c\le u\). Der rechte Träger der Farbzeilen hat Dimension höchstens \(d_c+e_c\), da \(G_c\) von Y-Auswertungen reiner Farbe aufgespannt wird: Auf \(\mathcal V_Y\) ist \(M_c\) genau die Projektion auf \(G_c\) bis Skalar. Man kann somit zunächst \(d_c\) zerlegbare Zeilen aus Y wählen und anschließend \(e_c\) aus Ω. Der Quotient dieser Trägerrechnung hat Rang höchstens \(3(d_c+e_c)-(d_c+e_c)\). Daher \(d_c\ge6-u\).

**Nachgerechnet.** Bis auf Permutation sind damit möglich:
* \(u=1\): \(|Y_c|=(10,15,15),(11,14,15),(12,13,15),(12,14,14),(13,13,14)\).
* \(u=2\): \(|Y_c|=(8,15,15),(9,14,15),(10,13,15),(11,12,15),(10,14,14),(11,13,14),(12,12,14),(12,13,13)\).

**Hergeleitet.** Wenn zusätzlich \(d_\Omega=1\), ist \(S_Y\) unter den beiden a-Multiplikatoren invariant, weil \(C_Y=S_Y\). Die drei Farbschnitte zerlegen sich dann auch nach den sieben äußeren Punkten: Die beiden Pfadoperatoren auf Y respektieren die Blöcke, denn die Auflösung in \(S_Y+\beta S_Y\) ist bei \(\ell_0=0\) eindeutig und kommutiert mit a. Erreicht eine Farbe ihre eben genannte untere Grenze, muss sie \(e_c=u\) und vollen rechten Trägerrang \(d_c+u\) haben. Folglich sind die rechten Räume der Y-Punktblöcke dieser Farbe direkt und zusätzlich unabhängig von den rechten Vektoren der \(u\) ergänzenden Ω-Endpunkte. Ein zerlegbarer Endpunkt in diesem Farbspan kann nur in Blöcken **seines** Fano-Punkts liegen (sonst hätte seine äußere Richtung verschiedene unabhängige rechte Koeffizienten). Es gibt höchstens \(u\) ergänzende Endpunktrichtungen in dieser Farbe. Dieser verschärfte Test braucht sowohl \(d_\Omega=1\) als auch \(\ell_0=0\) und die Gleichheit im Farbbudget; insbesondere nicht jede Farbe erfüllt ihn.

## 4. Ein endlicher Kreuzverhältnistest für den nichtgesättigten Zweig

**Hergeleitet.** Sei \(u=1,\ \nu=0,\ B=1,\ a_b=0\), und \(f_U\) ein Erzeuger von U. Für einen Erzeuger \(\psi_0\) von \(\mathcal B\) gilt \(c_i\psi_0=f_U(A_i+B_i b_0)\) mit konstanten (stellenunabhängigen) Koeffizienten, da die beiden Richtungsfehler in \(U\) liegen. Sind die beiden linearen Formen in \((1,b_0)\) unabhängig, gilt auf \(\operatorname{supp}U\) ein Möbius-Zusammenhang zwischen der Richtung \([c_1:c_2]\) und \(b_0\). Dabei ist \(b_0\) generisch auf verschiedenen Rang-zwei-Linksfaktoren verschieden: Sonst wären \(\ell A_t\) und \(\ell A_{t'}\) für jede \(\ell\) proportional; zwei rangzweige lineare Abbildungen mit punktweise proportionalem Bild sind selbst proportional, wie die Auswertung auf zwei Urbildern unabhängiger Bilder und deren Summe zeigt. Über F₂ heißt das Gleichheit. Somit kommt höchstens ein Faktor je Rohgerade vor. Sind die zwei linearen Formen abhängig, liegt der Nichtnullträger von \(\psi_0\) auf genau einer Rohgeraden; außerhalb kann \(f_U\) nur bei **einem** zusätzlichen \(b_0\)-Wert und damit bei höchstens einem weiteren Linksfaktor vorkommen.

**Nachgerechnet.** Im Möbius-Fall prüfe die Kreuzverhältnisse in \(\ell=(1,x,y)\): Auf der einen Seite \([\ell p:\ell q]\) für die beiden ursprünglichen Spalten \(p,q\) (das ist \(b_0\) bis auf einen gemeinsamen Projektivwechsel); auf der anderen Seite der Schnitt der Rohgeraden mit \(\ker\ell\). Kreuzmultiplikation ergibt Polynome vom Grad höchstens sechs. Die Substitution \(x=T,\ y=T^7\) trennt alle vorkommenden Monome. Von \(\binom74 6^4\) beschrifteten Vierermengen auf vier verschiedenen Geraden passieren 210 den exakten Test; keine davon lässt sich auf fünf erweitern. Damit trägt U in diesem Zweig auf höchstens vier Rohgeraden, ohne dass hierin bereits ein Widerspruch liegt. Bei vier Faktoren haben 42 der 210 Mengen äußeren Auswertungsrang zwei. Diese 42 fallen zusätzlich bei (k_H≥10) nach (25), weil ihr ganzer Träger auf einer projektiven Geraden liegt. Das sind ausgeschlossene Faktormengen, keine weiteren abgezogenen Hilfstupel.

## 5. Stoppstelle

**Hergeleitet/Offen.** Astras A₁₀-Schritt gewinnt zwei **binäre** Relationen, indem er die Summe der Farbpfade nach Weglassen der äußeren Fano-Punkte in einen gemeinsamen rechten Raum summiert. Bei E₁₁ kostet \(U\) zusätzliche Ω-Richtungen und bei \(\ell_0>0\) ist nicht einmal die reine Y-Farbzerlegung vollständig. Für die neu identifizierten kleinen Annullatorträger fehlt ein Schritt, der ihre Gruppensummen mit den **tatsächlichen** Gram-Kernen oder mit einer Projektionsuntergrenze verkoppelt. Die Aufzählung zeigt ausdrücklich nur notwendige Trägermuster. Damit endet der erste Durchgang; C₁₂ wurde entsprechend der Abbruchregel nicht als Folgetest begonnen.

## Quellen

Lesestand [main, 77304460](https://github.com/Justus42/matmul-rank-n2m/tree/77304460cd5e7ab302c4842d84cf5ebde309e68f):
[CLAUDE.md](https://github.com/Justus42/matmul-rank-n2m/blob/77304460cd5e7ab302c4842d84cf5ebde309e68f/CLAUDE.md) Regeln 5, 6, 9, 11;
[Astra A₁₀](https://github.com/Justus42/matmul-rank-n2m/blob/77304460cd5e7ab302c4842d84cf5ebde309e68f/erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md) §§2–4;
[Opus binärer Schritt](https://github.com/Justus42/matmul-rank-n2m/blob/77304460cd5e7ab302c4842d84cf5ebde309e68f/erkundung/a10-a12/opus-binaerer-schritt-m10-12.md) §3.5 und Anhang A2;
[Restprofile](https://github.com/Justus42/matmul-rank-n2m/blob/77304460cd5e7ab302c4842d84cf5ebde309e68f/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md) §§0,3,5,6.3,9;
[Gram-1](https://github.com/Justus42/matmul-rank-n2m/blob/77304460cd5e7ab302c4842d84cf5ebde309e68f/erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md);
[Gram-2](https://github.com/Justus42/matmul-rank-n2m/blob/77304460cd5e7ab302c4842d84cf5ebde309e68f/erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md) §§2,7–8.

## Anhang: ausgeführter Python-Prüfer

Die numerischen Haushalte sind der Restprofile-Code mit Opus' binärem Filter und getrennten alten/neuen Ausschlüssen. Danach folgen unabhängige endliche Fano-Prüfungen. Kein Test behauptet, die vollen Brent-Gleichungen zu durchsuchen.

```python
from itertools import product
from collections import defaultdict

def profiles(m):
    r=5*m-1; x=5*r-24*m
    assert r == (24*m+6)//5  # ceil((24*m+2)/5) for m=9,10,11
    for v,g,d,e in product(range(x+1),repeat=4):
        h=x-v-g-2*d-2*e
        if h<0: continue
        z=3*m-8*x+10*g+15*d+15*e+5*h
        if z<0 or z%5: continue
        s=z//5; n=s+v
        if (s>0 and v<2) or (s>=2 and v<3): continue
        if d==0 and s>0 or s>3*g+6*d: continue
        yield v,g,d,e,h,n,s

def growth(m,pr):
    v,g,d,e,h,n,s=pr; S=2*m-1-g; rho=3*m-S
    # d=0 => u_i=psi=0, HP1 is direct (new linear-kernel test).
    # Every listed positive profile has s<=2, hence I=0.
    if n+3>3*v or (s and s>=3): return
    for k in range(n+3,min(m,3*v)+1):
        if d==0 and k!=3*n: continue
        if s==1 and k<8: continue  # hP2 cap h'P1 <= 1
        if s==2 and k!=9: continue # exact two-generator presentation
        for L in range(max(3*k-rho,10 if s else 6),
                       min(S,3*k-rho+h,n+5*v)+1):
            if s==2 and L!=14: continue
            yield k,L

def witnesses(m,pr,char,new,binary=False):
    v,g,d,e,h,n,s=pr; cap=g+2*d
    for k,L in growth(m,pr):
        # char=0 means every characteristic different from two.
        if new and d==0 and n==3 and char==2 and L<17: continue
        for q,p,eps,sig in product(range(g+d+1),range(g+d+1),
                                   range(cap+1),range(cap+1)):
            if d==0 and any((q,p,eps,sig)): continue
            if p>min(q,sig) or sig>d+p or s>2*(eps+sig): continue
            for nu,B,R,t in product(range(eps+1),range(n+1),
                                     range(min(eps,d)+1),range(s+1)):
                if B+R>min(n,eps+sig) or nu+sig>cap: continue
                if s>t+B or t>n-B: continue
                if 2*t>B+min(d,2*R,2*nu): continue
                if R==nu==0 and B==2*t and s>t: continue
                if char!=2 and sig>eps-nu: continue
                N=n-B
                # Generic directional closure: quotient of linear
                # relation space by V0^2 has dimension Lrel.
                Lrel=3*n-k-2*s
                if Lrel<0: continue
                extra=0 if Lrel<=2 else Lrel//2
                if new and eps+sig>B+R+h+extra: continue
                for u,us,aU,ab,eo,eta,dO in product(
                    range(g+d+q+1),range(d+q+1),range(d+1),
                    range(g+d+1),range(d+1),range(d+1),range(d+1)):
                    # us=dim(S cap U), ab=dim{x in U:b0*x in U}
                    if not max(0,u-g)<=us<=u: continue
                    if aU>min(d,us) or ab>u or ab>aU+g: continue
                    ell=g+d+q-u
                    ell0=g+dO+q-u if new else ell
                    if ell0<0 or d-aU>ell or nu>ell0: continue
                    if sig>us or eps-nu>us: continue
                    if p>us-aU: continue
                    if not max(0,sig+aU-us)<=sig-p<=aU: continue
                    if eo>min(d,2*R) or eta>eo: continue
                    if R==1 and aU==1 and eo!=1: continue
                    if aU==d and eta!=0: continue
                    if R==1 and d-aU>ell0: continue
                    if nu==0 and (B>2*u-ab or R>ab): continue
                    if 2*t>B+min(0 if aU==d else eo,2*nu): continue
                    if 6*N>L+h+3*B+3*eta-s: continue
                    qY=min(ell0,4*nu+h)
                    if nu>qY: continue
                    if eps+sig>2*u+ell0: continue
                    if new:
                        # linear E-syzygies inject into (EE|Omega) cap Z_H
                        if 3*N-eta>k: continue
                        j=max(0,3-B) if s==1 else 0
                        if j*(j-1)//2>eta: continue
                        # full U^2 pair saturation, W nonzero, minimality, FE
                        if s>0 and nu==0 and us==u and u in (1,2) and B+R==2*u:
                            continue
                        # D=c_lambda psi(H) is a line if u=1 and ab=1
                        if s>0 and nu==0 and u==1 and B==1 and ab==1:
                            continue
                        # s=0, g=0, k>=10: K' has no affine annihilator.
                        # Full line saturation or B=4 saturation is impossible.
                        if s==0 and n==4 and g==0 and k>=10 and nu==0 and us==u:
                            if (u==1 and B+R==2) or (u==2 and B==4 and R==0):
                                continue
                        # gradient on the two-generator polynomial module
                        if s==2 and (R==0 or aU==1):
                            Gmax=R+qY
                            if N>=3 and Gmax < (2 if char==2 else 3): continue
                            if char!=2 and N>=2 and Gmax<1: continue
                    delta=min(2*v+B,2*N,h+v+B) if char==2 else 0
                    if d==0: delta=min(delta,h)
                    if char==2 and new:
                        if s==1: delta=min(delta,3,16-L)
                        if s==2: delta=min(delta,3*n-L)
                        if s==0 and n==4 and k==11 and h==0:
                            delta=0 # one primitive linear relation
                    if binary: delta=0
                    if 6*N>L+qY+3*eo+delta: continue
                    yield (k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO)


from collections import Counter
pr=(4,0,1,0,0,4,0)
rows=list(witnesses(11,pr,2,True,True))
assert len(rows)==306
hist0=Counter((a[10]+a[2]+a[16],a[10],a[16],a[2]) for a in rows)
def excluded(a):
    k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO=a
    D=u+dO+q
    return D<=1 or (D==2 and B==2 and R==0 and (L<10 or (u==0 and k>=10)))
left=[a for a in rows if not excluded(a)]
print("Delta, u, dOmega, qOmega: Opus -> after older Gram exclusions")
def new_excluded(a):
    k,L,q,p,eps,sig,nu,B,R,t,u,us,aU,ab,eo,eta,dO=a
    if k<10 or nu: return False
    return (u==1 and ab==1 and (B,R)==(1,0)) or (u==2 and (B,R)==(3,1))
after=[a for a in left if not new_excluded(a)]
assert len(after)==284
print("New generic normalizer deletions",sorted(Counter((a[10]+a[2]+a[16],a[10],a[16],a[2]) for a in left if new_excluded(a)).items()))
hist=Counter((a[10]+a[2]+a[16],a[10],a[16],a[2]) for a in left)
for key in sorted(hist0):
    print(key,hist0[key],hist[key], sorted(Counter(a[0] for a in left if (a[10]+a[2]+a[16],a[10],a[16],a[2])==key).items()))
print("total",len(rows),len(left))
for u in (1,2):
    ds=[d for d in product(range(22),repeat=3)
        if tuple(sorted(d))==d and sum(d)==21-u and min(d)>=6-u]
    print("u",u,"pure colors",ds,"Y colors",[tuple(sorted(21-u-x for x in d)) for d in ds])

from itertools import combinations
# GF(2^10), t^10+t^3+1. All checked minors have degree <= 9.
# The powers of t visit the 1023 nonzero elements (checked below).
ex=[]; log={}
v0=1
for i in range(1023):
    assert v0 not in log
    ex.append(v0); log[v0]=i
    v0<<=1
    if v0&1024: v0^=1033
assert v0==1 and len(log)==1023
ex+=ex
def mul(x,y):
    return ex[log[x]+log[y]] if x and y else 0
inv={x:ex[1023-log[x]] for x in log}
def rk(vecs):
    base={}
    for vv in vecs:
        v=list(vv)
        for i in range(len(v)):
            x=v[i]
            if x:
                if i not in base:
                    base[i]=[mul(inv[x],y) for y in v]; break
                v=[y^mul(x,z) for y,z in zip(v,base[i])]
    return len(base)
def dot(a,b):
    return (a&b).bit_count()%2
AA=[(p,q) for p in range(1,8) for q in range(1,8) if p!=q]
P=[(1,)+tuple(((p>>i)&1)^(((q>>i)&1)<<1) for i in range(3)) for p,q in AA]
N=[next(n for n in range(1,8) if not dot(n,p) and not dot(n,q)) for p,q in AA]
C=[tuple(x if (n>>i)&1 else 0 for i in range(3) for x in v) for n,v in zip(N,P)]
def flats(depth):
    out=set()
    for I in combinations(range(42),depth):
        vs=[P[i] for i in I]
        if rk(vs)==depth:
            out.add(tuple(j for j in range(42) if rk(vs+[P[j]])==depth))
    return out
lines=flats(2)
print("lines sizes", sorted(Counter(map(len,lines)).items()))
for I in lines:
    if len(I)>2:
        assert len(I)==4 and len(set(N[i] for i in I))==4
        assert rk([C[i] for i in I])==4
print("large lines: full column rank")
planes=flats(3)
print("plane sizes", sorted(Counter(map(len,planes)).items()))
print("plane signatures (size,M-rank)", sorted(Counter((len(I),rk([C[i] for i in I])) for I in planes).items()))

# All smaller regular flats have independent M columns, making every group a coloop.
# Only deficient maximal planes can give a surviving support of more than 3 factors.
def e_coloop(I,j):
    return tuple(int(k==j) for k in range(len(I)))
def combined(I):
    rr=rk([C[i] for i in I])
    cols=[j for j in range(len(I)) if rk([C[i] for k,i in enumerate(I) if k!=j])<rr]
    p_rows=list(zip(*(P[i] for i in I)))
    return rk(p_rows+[e_coloop(I,j) for j in cols])
sup=set()
for I in planes:
    if rk([C[i] for i in I])==len(I): continue
    for d in range(4,len(I)+1):
        for J in combinations(I,d):
            if combined(J)<=3: sup.add(J)
print("Delta=3: allowed support sizes >3 under moment/coloop tests",sorted(Counter(map(len,sup)).items()))
print("Delta=3 by support size and distinct raw lines", sorted(Counter((len(I),len({N[i] for i in I})) for I in sup).items()))
for I in planes:
    if len(I)==12:
        first=Counter(N[i] for i in I)
        assert sorted(first.values())==[2]*6

# Polynomial cross ratios, x=T, y=T^7; bidegrees <=6.
def pmul(a,b):
    ans=0
    while b:
        if b&1: ans^=a
        a<<=1;b>>=1
    return ans
def ev_lin(a):
    return ((a&1) + ((a&2)<<0) + ((a&4)<<5))
def det(v,w):
    return pmul(v[0],w[1])^pmul(v[1],w[0])
def pp(*terms):
    out=1
    for a in terms: out=pmul(out,a)
    return out
S=[(ev_lin(a),ev_lin(b)) for a,b in AA]
T=[(((n>>1)&1)^((n&1)<<1),((n>>2)&1)^((n&1)<<7)) for n in N]
A=[i for i in range(42)]
DS={(i,j):det(S[i],S[j]) for i,j in combinations(A,2)}
DT={(i,j):det(T[i],T[j]) for i,j in combinations(A,2)}
def good4(J):
    i,j,k,l=J; a=(i,j); b=(k,l); c=(i,k); d=(j,l)
    return pp(DS[a],DS[b],DT[c],DT[d])==pp(DT[a],DT[b],DS[c],DS[d])
G={J for J in combinations(A,4) if len({N[i] for i in J})==4 and good4(J)}
print("cross-ratio 4-sets",len(G))
for d in range(5,8):
    G={J+(i,) for J in G for i in range(J[-1]+1,42)
       if len({N[j] for j in (*J,i)})==d and
       all(good4((*K,i)) for K in combinations(J,3))}
    print("cross-ratio",d,"sets",len(G))

good_sets={J for J in combinations(A,4) if len({N[i] for i in J})==4 and good4(J)}
print("cross-ratio 4-sets, projective span rank",sorted(Counter(rk([P[i][1:] for i in J]) for J in good_sets).items()))
```
