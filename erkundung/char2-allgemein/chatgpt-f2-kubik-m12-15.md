Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre Restprofile bei \(m=12,13,14,15\) nach den Fano-Kubiken

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen, [`main` bei `3cdd9ee`](https://github.com/Justus42/matmul-rank-n2m/commit/3cdd9eef7e7d93f7f3dc081f247b36806ec3a374).

| \(m\) | Kritische Länge | DIM allein → korrigierte Kubiken und \(3n\le m\) bei \(d=0\) → mit Repo-Abgleich | Ergebnis / Belegart |
|---:|---:|---:|---|
| 12 | 59 | \(112\to5\to1\) | C₁₂ allein. Ein einziger Ansatz unten: Rang-eins-Restbüschel; kein Gesamtausschluss. Nachgerechnet / übernommen / hergeleitet. |
| 13 | 64 | \(162\to7\to3\) | Drei ungesättigte Profile, **wenn** man Opus und Dots A₁₃-Abstieg übernimmt; fünf ohne diesen Eingang. Nachgerechnet / übernommen. |
| 14 | 69 | \(225\to10\to7\) | Sieben Profile. Nachgerechnet / übernommen. |
| 15 | 74 | \(305\to17\to8\) | Acht Profile, davon zwei mit \(d=0\). Nachgerechnet / übernommen. |

**Hergeleitet.** Auf dieser Linie folgt noch keiner der vier exakten binären Ränge. \(m=12\) ist der direkteste Fall: Es reicht, C₁₂ auszuschließen. Bei \(m=13,14,15\) bleibt mehr als ein numerisches Profil. Die Übernahme von B-040 und der Obergrenzen aus `erkundung/stand.yml` liefert die vier Intervalle \([59,60],[64,65],[69,70],[74,75]\).

## 1. Was genau gezählt wird

**Übernommen.** `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, §0, (1), (3), und `erkundung/steigung-150-31/uebergabe-chatgpt.md` §1.2: \(n=\dim H\), \(s=\dim W\), \(w=\dim I\), \(v=n-s\). Die Defekte \(g,d,e,h_*\) sind die DIM-Defekte; \(x=5r-24m\). Es gilt
\[
 x=v+g+2d+2e+h_*,\qquad 5s=3m-8x+10g+15d+15e+5h_*,
 \quad \dim S=r-3m-g,\quad \dim K''=3m+g+d.
\]
Alle Profilgrößen sind nichtnegative ganze Zahlen. Bei \(r=5m-1\) setzt das Programm \(x=m-5\) und eliminiert \(s=3-v+g+d+e\) und \(h_*=x-v-g-2d-2e\) direkt.

**Übernommen / hergeleitet.** Kubik-Lemma aus `erkundung/char2-allgemein/chatgpt-m17-f2-abschluss.md`, §2, mit Fables und Heliums Gegenlesungen im selben Ordner. Als Minimalwert von \(3s-w\) aus dem Wachstumsbudget verwende ich \(3s\) für \(s\le2\), \(8\) für \(s=3\), \(2s+3\) für \(s\ge4\). Bei \(w=1\) hat \(hP_1\) Dimension drei und liegt in \(W\); bei \(w\ge2\) gilt \(\dim IP_1\ge w+3\) und \(IP_1\subseteq W\) (K35a und Wachstum für \(H\)-Teilräume, `chatgpt-restprofile-9-11.md` §0; Helium `antigravity-gegenlesung-m17-eingaenge.md`, Punkt 4). Daher ist bei \(s=3\) der Wert \(w=1\) zulässig und der Filterwert \(8\), nicht \(9\). An den vier kritischen Längen ändert die Korrektur gegenüber Fables Zählung keine Zeile. Der zusätzliche Filter \(d=0\Rightarrow3n\le m\) stammt aus `chatgpt-restprofile-9-11.md`, §2 und dem dort übernommenen Null-Defekt-Rahmen. Für \(g>0\) stütze ich mich **auf diesen** Eingang, nicht auf Heliums kürzeren Weg für \(g=d=0\).

**Übernommen (Codes in der letzten Spalte).**
- **F:** Opus' Lemma F, `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md`, §§1.1–2.2. Im bewegten Rahmen gibt die Frobenius-Decodierung \(J\oplus a_1^2J\oplus a_2^2J\) direkt, daraus \(s=0\), \(2n\le m\) und der reine Diagonalkern verschwindet. Dieser Teil ist längenunabhängig. Er schließt damit auch die Typen B₁₀, B₁₁, C₁₁ und D₁₂–J₁₂ aus; diese Namen werden nicht auf größere \(m\) weitergereicht.
- **Q0:** Bei \(d=0\) ist der quadratische Kern auf \(H\) rein diagonal und über \(\mathbf F_2\) nach Lemma F null. Damit \(6n=\dim HP_2\le\dim S=2m-1-g\). Quellen: Opus §§1.3, 3.4; `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §2.1, `erkundung/chatgpt-m12-defektreduktion.md` §4.1. Das entfernt B₁₂ und die andere \(n=4\)-Zeile bei \(m=12\), ferner drei \(d=0,n=5\)-Zeilen bei \(m=15\). Der Schritt benötigt nicht die Klassifikation kleinerer Ränge. Bei \(m=14\) schneidet er in dieser Liste nichts ab.
- **A12:** `erkundung/a10-a12/codex-astra-a11-a12-f2.md` und `antigravity-gegenlesung-a11-a12.md`, Teil 2; alternativ Fables `fable-beweisarchitektur.md`, Satz 3 im angegebenen Bereich. Ein A-Profil bei \(m=14\) oder \(15\) ist damit **nicht** erledigt.
- **K39:** `erkundung/a10-a12/opus-moonshot-a13-f2.md` §4, plus `chatgpt-a13-restfall.md` §§1–2 für \((10,7,8),(1,0,0),b=1\). Nur die beiden Profile mit \(\dim K''=39\). Die Übersetzung in die Yang-Tabelle in `erkundung/moonshots/chatgpt-3213-binaer-14er-fanokern.md` §1 ist \((\ell,h,n,k)=(12-g,\,13-n,\,n,\,39+g+d)\). Insbesondere stammen die drei übrigen Zeilen aus den fünf ungesättigten Yang-Profilen; die zwei anderen sind schon durch \(3n\le m\) bei \(d=0\) entfernt. Die Ergebnisse zu lokalen Schnitten und zum Zweig 28/36 in `erkundung/moonshots/3213-fanokern/` schließen keine weitere ganze Zeile aus. Ohne Übernahme der beiden K39-Berichte kommen Zeilen 13.1 und 13.2 in die Liste zurück.
- **Rest:** Kein vollständiger Ausschluss aus den genannten Quellen. Die 74er-Fenster aus `erkundung/moonshots/3215-binaer/chatgpt-3215-fenster.md` sind Konstruktionstests in festen Starts, keine Profil-Ausschlüsse.

## 2. Die vier Listen

**Nachgerechnet.** Tupelreihenfolge \((v,g,d,e,h_*,n,s)\). Aufgeführt sind **alle** Zeilen nach korrigierten Kubiken und \(3n\le m\) bei \(d=0\). Die letzte Spalte wendet die eben genannten Eingänge an.

| ID | Tupel | \(\dim K''\) | Abgleich |
|---|---|---:|---|
| 12.1 | `(3,0,0,0,4,3,0)` | 36 | A12 |
| 12.2 | `(4,0,0,1,1,4,0)` | 36 | Q0 |
| 12.3 | `(4,0,1,0,1,4,0)` | 37 | Rest |
| 12.4 | `(4,1,0,0,2,4,0)` | 37 | Q0 |
| 12.5 | `(4,1,1,0,0,5,1)` | 38 | F (s>0) |
| 13.1 | `(3,0,0,0,5,3,0)` | 39 | K39 |
| 13.2 | `(4,0,0,1,2,4,0)` | 39 | K39 |
| 13.3 | `(4,0,1,0,2,4,0)` | 40 | Rest |
| 13.4 | `(4,0,2,0,0,5,1)` | 41 | F (s>0) |
| 13.5 | `(4,1,0,0,3,4,0)` | 40 | Rest |
| 13.6 | `(4,1,1,0,1,5,1)` | 41 | F (s>0) |
| 13.7 | `(5,1,1,0,0,5,0)` | 41 | Rest |
| 14.1 | `(3,0,0,0,6,3,0)` | 42 | Rest |
| 14.2 | `(4,0,0,1,3,4,0)` | 42 | Rest |
| 14.3 | `(4,0,1,0,3,4,0)` | 43 | Rest |
| 14.4 | `(4,0,2,0,1,5,1)` | 44 | F (s>0) |
| 14.5 | `(4,1,0,0,4,4,0)` | 43 | Rest |
| 14.6 | `(4,1,1,0,2,5,1)` | 44 | F (s>0) |
| 14.7 | `(5,0,1,1,0,5,0)` | 43 | Rest |
| 14.8 | `(5,0,2,0,0,5,0)` | 44 | Rest |
| 14.9 | `(5,1,1,0,1,5,0)` | 44 | Rest |
| 14.10 | `(5,2,1,0,0,6,1)` | 45 | F (s>0) |
| 15.1 | `(3,0,0,0,7,3,0)` | 45 | Rest |
| 15.2 | `(4,0,0,1,4,4,0)` | 45 | Rest |
| 15.3 | `(4,0,1,0,4,4,0)` | 46 | Rest |
| 15.4 | `(4,0,2,0,2,5,1)` | 47 | F (s>0) |
| 15.5 | `(4,0,3,0,0,6,2)` | 48 | F (s>0) |
| 15.6 | `(4,1,0,0,5,4,0)` | 46 | Rest |
| 15.7 | `(4,1,1,0,3,5,1)` | 47 | F (s>0) |
| 15.8 | `(5,0,0,2,1,5,0)` | 45 | Q0 |
| 15.9 | `(5,0,1,1,1,5,0)` | 46 | Rest |
| 15.10 | `(5,0,2,0,1,5,0)` | 47 | Rest |
| 15.11 | `(5,1,0,1,2,5,0)` | 46 | Q0 |
| 15.12 | `(5,1,1,0,2,5,0)` | 47 | Rest |
| 15.13 | `(5,1,1,1,0,6,1)` | 47 | F (s>0) |
| 15.14 | `(5,1,2,0,0,6,1)` | 48 | F (s>0) |
| 15.15 | `(5,2,0,0,3,5,0)` | 47 | Q0 |
| 15.16 | `(5,2,1,0,1,6,1)` | 48 | F (s>0) |
| 15.17 | `(6,2,1,0,0,6,0)` | 48 | Rest |

## 3. Ein Ansatz am kürzesten Rest: das rohe Frobenius-Restbüschel von C₁₂

**Übernommen.** Für C₁₂ gilt \(g=0,d=1\), also \(S=K'\) mit Dimension 23 und \(\dim C=37\), \(C=K''=SP_1\). Die drei verbleibenden \((k_H,L)=(11,20),(11,21),(12,23)\) stammen aus `erkundung/a10-a12/codex-astra-e11-c12-f2.md`. `opus-moonshot-c12.md` (Tabelle Nr. 1–8) gliedert die Reste: Für \((12,23)\) bleiben \(u=0,1,2\), für \((11,20),(11,21)\) jeweils \(u=1,2\); Nr. 4–6 unterscheiden weiter nach Annullatoren. Die beiden gestrichenen \(u=0\)-Fälle bei \((12,23)\) mit \(d_\Omega+q_\Omega=1\) stammen aus `antigravity-c12-reste.md` §5.1. In Nr. 3, 4, 6 (ohne die jeweiligen Annullatoren) schließt Opus den binären \(H\)-Fall aus; `chatgpt-c12-lemma-b.md` schließt zwei der fünf Bahnen bei \((e_{\rm B},r_{\rm B})=(1,2)\) aus, nicht die drei übrigen und nicht \(e_{\rm B}=0\). Das \(e_{\rm B}\) des Fehleroperators ist nicht das \(e\) von DIM1. Keine dieser Aussagen braucht den neuen Test unten.

**Hergeleitet.** Halte die ursprünglichen binären Ausgaben \(\Gamma\) und \(K=\ker\Gamma\subseteq\mathbf F_2^{59}\) fest. In den ursprünglichen äußeren Koordinaten seien für \(v=(u_0,u_1)\) die drei Stellenvektoren \(L_i(v)=(\alpha_t(e_i v^\mathsf T))_t\), und mit \(v^\perp=(u_1,u_0)\) sei \(Q_k(v)=(\beta_t(v^\perp e_k^\mathsf T))_t\). Das ist absichtlich **vor** der Normierung. Matrizendarstellungen:

- \(\mathcal M(v)\) hat als Spalten alle \(L_i(v)f\) für eine feste binäre Basis \(f\) von \(K\), insgesamt \(3\cdot23=69\) lineare Spalten.
- \(\mathcal D(v)\) hat als Spalten alle \(L_i(v)^2 Q_k(v)\), insgesamt \(3\cdot12=36\) kubische Spalten.
- \(\kappa(v)=u_0u_1(u_0+u_1)\), und
\[
 \mathcal E(v)=\kappa(v)\mathcal M(v)-\mathcal D(v)\Gamma\mathcal M(v).
\]

Die Spalten \(L_i(v)Q_k(v)\) liegen in \(K\) per Brent, weil \(v^\mathsf T v^\perp=0\). Also \(\operatorname{im}\mathcal D(v)\subseteq\operatorname{im}\mathcal M(v)\). Das gilt auch bei binärem \(v\). Bei nichtbinärem \(v\) gilt nach Opus' Frobenius-Rechnung \(\Gamma\mathcal D(v)=\kappa(v)I\) (passende Ordnung der Ausgabekoordinaten); dieselbe Identität gilt polynomial an jedem \(v\). Für generisches \(v\) ist \(\operatorname{im}\mathcal M(v)\) der unskalierte Raum \(C\): Ist der Normierer \(L_0'\), dann ist \(L_0' K'=K\) und \((L_0')^2 C=\sum_i L_i'(v)K=\operatorname{im}\mathcal M(v)\). Der Strich bezeichnet den gemeinsamen äußeren Basiswechsel; er ändert den Summenraum nicht. Daraus folgt generisch
\[
 \dim\operatorname{im}\mathcal M(v)=37,\qquad
 \dim(\operatorname{im}\mathcal M(v)\cap K)=1 .
\]
Tatsächlich ist bei \(\kappa\ne0\) die Abbildung \(y\mapsto y-\mathcal D(v)\Gamma(y)/\kappa\) auf \(\operatorname{im}\mathcal M(v)\) die Projektion auf diesen Schnitt. Damit **müssen sämtliche \(2\times2\)-Minoren von \(\mathcal E(v)\) identisch null sein**, und \(\mathcal E\) muss generisch Rang **genau eins** haben. Umgekehrt ist diese generische Rang-eins-Bedingung für gegebene binäre Brent-Daten mit \(g=0\) genau die Bedingung \(\dim C=37\), nicht der vollständige C₁₂-Test.

**Hergeleitet (zwei Auswertungsformen desselben Ansatzes).**
1. \(\mathcal E\) hat homogenen Grad vier, seine \(2\times2\)-Minoren Grad acht. **Neun verschiedene** nichtbinäre Projektivwerte \([1:z]\) in \(\mathbf F_{16}\) genügen daher, um für feste Daten den generischen Rang \(\le1\) exakt zu prüfen. Für Rang genau eins ist zusätzlich wenigstens ein Wert mit Rang eins nötig (auch hierfür reichen die neun Werte). Man muss nicht \(H\) über \(\mathbf F_2\) definieren oder einen zufälligen Spezialisierungspunkt als Beweis ausgeben.
2. An einer binären Richtung \(a\in\{(1,0),(0,1),(1,1)\}\) ist \(\mathcal E(a)=-\mathcal D(a)\Gamma\mathcal M(a)\). Mit \(D_a=\operatorname{rk}\mathcal D(a)\), \(G_a=\operatorname{im}\Gamma\mathcal M(a)\) folgt \(\dim G_a\le37-D_a\), weil \(\ker\mathcal D(a)\) Dimension \(36-D_a\) hat und das Bild von \(G_a\) unter \(\mathcal D(a)\) höchstens eindimensional ist. Je zwei verschiedene binäre Richtungen \(a,b\) liefern zusammen \(G_a+G_b=F^{36}\): \(\Gamma\mathcal M(v)\) ist linear in \(v\), also liegt das generische Bild im erweiterten Summenraum, und es ist wegen \(\Gamma\mathcal D(v)=\kappa I\) surjektiv. Damit
\[
 \boxed{D_a+D_b\le 38\quad (a\ne b).}
\]
Insbesondere dürfen nicht zwei binäre Richtungen jeweils Rang mindestens 20 haben. Falls alle drei \(D_a\ge19\) sind, müssen sie sämtlich 19 sein; die drei \(G_a\) sind dann 18-dimensional und paarweise komplementär.

**Nachgerechnet.** Die beiliegende `frobenius-kontrolle.py` prüft die Matrixidentitäten einschließlich \(\operatorname{rk}\mathcal E=\operatorname{rk}\mathcal M-3m\) bei \(\kappa\ne0\) an vier kleinen binären Brent-Datensätzen (naiv und redundant, \(m=1,2\)); die Zahlen im ZIP sind Kontrollen der Formeln, keine C₁₂-Zeugen.

**Hergeleitet (Abbruchstelle).** Aus \(g=0,d=1,n=4,s=0\) oder den übernommenen \((k_H,L,u)\)-Fällen habe ich keinen unteren Rangwert für ein Paar \(D_a,D_b\) erhalten, der \(38\) überschreitet. Die Profilränge von \(J,H,HP_1,HP_2\) gelten am generischen Rahmen, nicht an den drei binären Spezialisierungen: Dort verschwindet \(\kappa\), also versagt die Invertierbarkeit der Frobenius-Decodierung, selbst wenn man \(k_H=12\) kennt. Ebenso entscheidet „generisch Rang eins“ die Realisierung der Matrixspalten durch gemeinsame binäre Brent-Faktoren nicht. Der genaue Rest bleibt daher **C₁₂ mit den oben aufgeführten \((k_H,L,u)\)-Fällen und deren Annullator-/Lemma-B-Bedingungen**, zusätzlich mit diesem Büscheltest. Ich ziehe keinen Schluss \(R_{\mathbf F_2}=60\).

## 4. Reproduktion

**Nachgerechnet.** `chatgpt-f2-kubik-m12-15-pruefer.zip` enthält `restlisten.py`, Ausgabe `ausgabe.txt`, maschinenlesbare `restlisten.json` und die getrennte Büschelkontrolle mit Ausgabe. Aufrufe: `python3 restlisten.py` und `python3 frobenius-kontrolle.py` (Standardbibliothek, ohne `-O`). Die zweite Hälfte war ein einziger Ansatz, keine Verfahrenssuche.

