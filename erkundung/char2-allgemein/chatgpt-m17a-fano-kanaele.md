Außerhalb der Stufen, ungeprüft, kein Status.

# M17a über F₂, (k,L)=(15,26): Die Fano-Binarität erzwingt beide Ω-Kanäle

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **\(D_\Omega=G'\) und \(\dim D_\Omega=2\).** | Hergeleitet | Jeder tatsächliche binäre 83er in diesem Teilfall, unter den übernommenen SC/FE- und Präsentationslemmata. |
| \(S_Y=C_Y\) und beide zerfallen direkt in die sieben Fano-Blöcke. Der mögliche Fehlerträger auf \(Y\) sitzt in höchstens \(2-u\) Blöcken. | Hergeleitet | Derselbe Teilfall. \(u=\dim(S\cap F^\Omega)\in\{0,1,2\}\). |
| Die Projektion der Ω-Normalen \(Z\) in \(C/C_H\) hat Rang mindestens \(5+\gamma\), mit \(\gamma\) der gemeinsamen Dualdimension der H-Fano-Blöcke. | Hergeleitet | Derselbe Teilfall, keine zusätzliche Bedingung an binäre Komplementwahl. |
| Der mit \(D_\Omega=0\) geplante Kanalausschluss kann hier nicht funktionieren. | Hergeleitet | Weder Ausschluss des Profils noch Konstruktion eines 83ers. |

## 1. Eingänge und lokaler Blockraum

**Übernommen:** [Opus, M17a und §3.3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/opus-m17-defekt.md), [Hilfsdimensionen](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/opus-m17-defekt/profile_m17.py), [9–11, (14)–(17)](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-restprofile-9-11.md) und [Mischrang, §§5.2–5.4](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/chatgpt-b11-mischrang-folgeangriff.md). Im hypothetischen 83er sei \(S=K'\) (weil \(g=0\)), \(\dim S=32,\dim C=52\), \(S_H=HP_2\), \(C_H=HP_3\) und \(J=HP_1\oplus G'\) mit \(G'\) zweidimensional. Die Präsentationen \(S=S_H\oplus G'P_1\) und \(C=C_H\oplus G'P_2\) sind frei. Die Normalen \(Z=\Theta(J^3_0)\) haben Dimension 19, liegen in \(C\cap F^\Omega\) und sind disjunkt von \(U=S\cap F^\Omega\).

**Nachgerechnet:** Die Opus-Routine lässt bei \((w,k,L)=(0,15,26)\) 56 Hilfstupel zu. Alle haben \(q=d_\Omega=1\) und \(u_S=u\). Das sind Hilfstupel, keine Realisierungen.

**Hergeleitet:** Aus (14) folgt \(|\Omega|=21+u\), also \(\dim C_Y=\dim C-(|\Omega|-q)=32-u=\dim S_Y\). Daher \(C_Y=S_Y\). Weil \(C=SP_1\), ist dieser gemeinsame Raum auf \(Y\) unter den beiden Koordinatenmultiplikatoren invariant. Die linken Rang-eins-Faktoren auf \(Y\) liegen in sieben Fano-Richtungen. Im generischen Rahmen sind die sieben verschiedenen projektiven Punkte nach der Normierung \(a_0=1\) paarweise unterscheidbar. Interpolation in *einer* trennenden Linearkombination der Koordinatenmultiplikatoren liefert die sieben Blockprojektoren auf \(S_Y\). Insbesondere
\[
S_Y=C_Y=\bigoplus_P J_P,\qquad J_P=J|_{Y_P}.
\]
Denn Multiplikatoren sind auf \(Y_P\) skalare Multiplikation, und \(1\) gehört zu \(P_1\). Abwesende Punkte bekommen den Nullblock. Da auch \(b_0\) diagonal ist, zerfällt \(M_{Y,0}=\{f\in S_Y:b_0 f\in S_Y\}\) in diese Blöcke. Nach (15) hat er Dimension \(2-u\). Also sitzen sämtliche erlaubten ersten Fehleranteile auf \(Y\) in höchstens zwei, einem oder keinem Fano-Block (\(u=0,1,2\)); dasselbe für die daran gekoppelten zweiten Fehleranteile.

## 2. Der exakte Test für die zwei Ergänzungskanäle

**Hergeleitet:** Schreibe \(G=G'\), \(H_P=H|_{Y_P}\), \(K_P=\ker(G\to J_P/H_P)\), und \(b=\sum_P\dim(G/K_P)\). Die sieben \(K_P\) sind Räume über dem Rahmenkörper, nicht a priori über F₂. Auf den sieben nichtnulligen binären Vektoren \(P\) hat die homogene Formauswertung die Ränge \(3,6,7\) in Graden 1,2,3. Denn die Auswertungen sind die der sieben nichtkonstanten quadratfreien Booleschen Monome; bis Grad 2 fehlen genau das kubische Monom bzw. die ungerade Gesamtparität. Die generische Rahmenänderung zieht man in die Polynomkoeffizienten; die Normierung am Punkt multipliziert die Auswertung mit einem nichtverschwindenden Skalar in der jeweiligen Potenz. Solche Skalarfaktoren ändern \(K_P\) nicht.

Somit \((C_H)_Y=\oplus_P H_P\). Modulo dieses direkte Blockbild hat \(C_Y\) den Rang \(b\). Die freie quadratische Präsentation sagt genau, dass die Paritätsnull-Tupel \((z_P)_P\) in \(G^7\) alle Klassen in \(\oplus_P G/K_P\) treffen. Folglich \(\sum_P K_P=G\): Zum Ausgleichen einer beliebig vorgegebenen Summe muss diese Summe durch Änderungen in den \(K_P\) darstellbar sein. Außerdem gilt exakt, nach Identifikation einer Quadrik mit ihren sieben Auswertungswerten,
\[
\operatorname{im}(C\cap F^\Omega\to C/C_H)
 \simeq \left\{(z_P): z_P\in K_P,\ \sum_Pz_P=0\right\}.
\]
In der Rückrichtung korrigiert man das verbleibende \(H_P\)-Bild mit dem vollen kubischen Blockbild. Aus der Dimensionsformel ergibt sich \(12-b\). Der von den Quadrikkoeffizienten erzeugte Kanalraum \(D_\Omega\) ist gleich der Spanne aller Komponenten dieser Tupel: Die Auswertungsmatrix für Quadriken hat Rang sechs, sodass Koeffizienten und Auswertungswerte einander linear aufspannen.

**Warum ein Kanal nicht genügt.** Aus \(S_Y=C_Y\) folgt zugleich, dass bereits die **lineare** Auswertung \(G\otimes P_1\to\bigoplus_P G/K_P\) surjektiv ist. Für jeden nichtnulligen Funktional \(f\in G^*\) können daher die Stellen mit \(f(K_P)=0\) ihre \(f\)-Werte unabhängig annehmen, müssen aber eine lineare Fano-Auswertung bilden (bis auf die festen Punktskalare). Diese Stellen sind linear unabhängig; es sind höchstens drei.

- Falls \(D_\Omega=0\), ist die Additionsabbildung auf \(\oplus K_P\) injektiv. Da sie auf \(G\) surjiziert, wären \(\sum\dim K_P=2\) und \(b=12\), im Widerspruch zur linearen Surjektion aus sechs Koordinaten.
- Falls \(D_\Omega=D\) eine Gerade wäre, lägen sämtliche Beziehungen in \(\oplus(K_P\cap D)\). Die Summe der \(K_P\cap D\) ist genau \(D\): \(D\) wird per Definition von Komponenten der nichtnulligen Beziehungen erzeugt. Nach Quotientieren induziert die Addition damit einen **Isomorphismus**
\[
\bigoplus_P K_P/(K_P\cap D)\ \longrightarrow\ G/D.
\]
Also liegt bei genau einem Punkt \(K_P\) nicht in \(D\). Ein \(f\) mit \(\ker f=D\) müsste folglich auf den anderen sechs Punkten unabhängige Werte liefern, statt auf höchstens drei. Widerspruch.

Damit ist \(D_\Omega=G\). Dieses Argument nimmt keine Binarität von \(G\) oder \(K_P\) an. Es nutzt die binären **linken** Punkte.

## 3. Konsequenz für die tatsächlichen Normalen, nicht bloß für eine Rangzählung

**Hergeleitet:** Sei \(\gamma=\dim\bigcap_P\operatorname{im}(H_P^*\to H^*)\). Dieselbe quadratische Paritätsbeschreibung zeigt, dass \((S_H)_Y\) Kodimension \(\gamma\) in \(\oplus H_P\) hat: Eine Linearform auf dem direkten Blockraum annulliert alle quadratischen H-Produkte genau dann, wenn die sieben auf \(H\) zurückgezogenen und skalierten Funktionale gleich sind. Daher hat die Abbildung
\[
 S/S_H\to S_Y/(S_H)_Y
\]
Zielrang \(b+\gamma\). Ihr Kern ist die Projektion von \(U\), mit Dimension \(6-b-\gamma\). Aus \(d_\Omega=1\) folgt \(C\cap F^\Omega=Z+U+Fz\) für ein \(z\). Nach Abzug von \(C_H\) hat dieser Raum Dimension \(12-b\), also
\[
\operatorname{rk}(Z\to C/C_H)\ \ge\ (12-b)-(6-b-\gamma)-1=5+\gamma.
\]
Dabei ist \(Z=\Theta\Delta(H^3)\), weil \(h^*=0\). Das ist nun der konkrete Ort für einen direkten Brent-Angriff: Die Normalauswertung selbst müsste entgegen dieser Mindestzahl in weniger als \(5+\gamma\) unabhängigen Quadriken landen. Alternativ bleibt ein direkter Nachweis von \(\beta_H\le2\), ohne die beiden Kanäle gemeinsam zu löschen.

**Nachgerechnet, separate Plausibilitätskontrolle:** Der Anhang prüft die Fano-Ränge und die endliche Spezialisierung, in der alle sieben \(K_P\) im binären Zweiraum gewählt werden: 18.285 von \(5^7\) Tabellen erfüllen den linearen Surjektionstest, und jede hat vollen Beziehungskanalrang zwei. Das ist nur ein Gegencheck; der Beweis oben gilt auch für nichtbinäre \(K_P\). Etwa an den drei Koordinatenpunkten \(K_P=0\) und an den anderen vier \(K_P=G\) erfüllt den lokalen Surjektionstest, ist aber keine Brent-Realisierung.

**Entscheidung:** Die vorgeschlagene Abkürzung \(D_\Omega=0\) nicht weiter verfolgen; sie ist in diesem Teilfall unmöglich, solange die übernommenen Eingänge gelten. M17a bleibt möglich. Der präzisere nächste Ansatz ist die Projektion der **echten** \(\Theta\Delta\)-Normalen, mit dem Fehlerträger auf höchstens \(2-u\) Fano-Punkten als Zusatzinformation.
