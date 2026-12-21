Außerhalb der Stufen, ungeprüft, kein Status.

# Binärer 74er: Frobenius gegen den Koszul-Rang

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen; Lesestand main `ed41cd5bceabdf2b0c3707248b46895803b0a092`.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| \(2g\le d+e\); genauer \(0\le \dim(SP_1)-3m\le d+e-2g\). | hergeleitet | Binäre linke Originalfaktoren, bewegter Rahmen, DIM-Identitäten |
| 15.6, 15.12, 15.17 fallen. Übrig: 15.1, 15.2, 15.3, 15.9, 15.10. | hergeleitet / nachgerechnet | Die Restliste der Länge 74; kein exakter Rang |
| 13.7 fällt, 13.5 erhält einen kurzen Alternativausschluss; bei 14 fallen 14.5 und 14.9. | hergeleitet / nachgerechnet | Dieselbe Ungleichung, keine Annahme an die Fano-Paarstruktur |
| Vier weitere alte Fenster ausgeschlossen: 0.2, 2.8, 2.11, 2.4. | nachgerechnet | Nur die vier vorgegebenen Teiltensoren; 12 von 21 Fenster-Ausschlüssen zusammen mit dem Vorbericht |

## 1. Direktes Rangargument statt Normalen-Auswertung

**Übernommen.** `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §1.1–1.2: \(J\oplus a_1^2 J\oplus a_2^2 J\) ist direkt, mit \(\dim J=m\); daraus \(s=0\). Es genügt Binarität der ursprünglichen linken Faktoren. `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, (1), (3): \(S=JP_1\), \(a_0=1\), \(H=\{h\in J:a_1h,a_2h\in J\}\) mit \(\dim H=n\), \(\rho=\dim T=3m-\dim S\) für \(T=\ker(J\otimes P_1\to S)\). Die DIM-Identitäten ergeben bei \(s=0\), \(k=5m-r\):
\[
 n=3k+g+d+e,\quad \dim S=2m-k-g,\quad \rho=m+k+g
\]
(wie in `chatgpt-m18-f2-fortsetzung.md` §1). \(P_i\) meint im formalen Tensorprodukt homogene Polynome vor Auswertung; ausgewertete Grade sind durch \(a_0=1\) kompatibel.

**Hergeleitet (untere Schranke).** \(a_iJ\subset S\) für alle \(i\), daher \(a_i^2 J\subset SP_1\). Lemma F gibt \(3m\le\dim SP_1\). Diese Untergrenze braucht weder Fehlerfreiheit noch \(g=0\), im Unterschied zu vielen früheren Anwendungen des diagonalen Schritts.

**Hergeleitet (obere Schranke).** Die Multiplikation \(\mu:T\otimes P_1\longrightarrow J\otimes P_2\) liefert formal  \(3\rho\) mögliche Relationen der Auswertung \(J\otimes P_2\to SP_1\). Ihr Kern hat exakt Dimension \(n\). Schreibe ein Element als Matrix \((t_{ij})\) mit \(t_{ij}\in J\) und Spalten in \(T\). Das formale Produkt ist null genau dann, wenn die Diagonale null ist und \(t_{ij}=-t_{ji}\) (in Charakteristik zwei gleich). Setze \(h=t_{12}\). Die beiden Spaltenbedingungen mit Indizes 1 und 2 erzwingen \(t_{01}=a_2h,\ t_{02}=-a_1h\) bis zur gemeinsamen Vorzeichenkonvention. Die Spaltenbedingung mit Index 0 folgt durch Kommutativität. Genau \(h\in H\) gewährleistet, dass alle Einträge in \(J\) liegen. Hier wird keine Dimensionsschätzung für \(\Theta\) benutzt. Somit
\[
 \dim SP_1 \le 6m-3\rho+n=3m+d+e-2g.
\]

**Hergeleitet.** Zusammen folgt \(2g\le d+e\). Genauer ist die Dimension der formalen Grad-zwei-Relationen von \(J\), modulo der aus Grad eins erzeugten, höchstens \(d+e-2g\). Bei Gleichheit \(d+e=2g\) spannen die Frobenius-Quadrate ganz \(SP_1\), und sämtliche Grad-zwei-Relationen auf \(J\) werden von den linearen erzeugt. Die obere und untere Schranke gelten für denselben Raum \(SP_1\), nicht nur für \(C=K'P_1\).

## 2. Welche Profile fallen

**Übernommen:** die nummerierten Zeilen aus `erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md` §2 und die anschließend dokumentierten Ausschlüsse für \(m=13\). **Nachgerechnet** mit `profilecheck.py`:

| Breite | Ausschlüsse durch die neue Schranke | Rest (bei Übernahme der bisherigen Ausschlüsse) |
|---:|---|---|
| 13 | 13.5: \(39>37\); 13.7: \(39>38\) | nur 13.3 |
| 14 | 14.5: \(42>40\); 14.9: \(42>41\) | 14.1, 14.2, 14.3, 14.7, 14.8 |
| 15 | 15.6: \(45>43\); 15.12: \(45>44\); 15.17: \(45>42\) | 15.1, 15.2, 15.3, 15.9, 15.10 |

Das ist insbesondere ein kurzer Alternativweg zu 13.5: Er braucht weder den binären Abstieg von \(H\) noch die augmentierte Fano-Aufzählung. Bei \(m=19\) haben beide diskutierten Profile \(g=0\); die Schranke allein entfernt den dortigen Defekt-eins-Rest nicht.

## 3. Derselbe Profilstand liefert einen exakten Fenstertest

**Hergeleitet mit übernommenem Rahmeninput.** Für einen 74er ist \(\rho=16\) in allen fünf verbleibenden Profilen, da \(g=0\). Nach `erkundung/char2-allgemein/chatgpt-omega-defekt.md` und dem Kernbudget aus `chatgpt-restprofile-9-11.md` §3 (allgemeine Grad-eins-Dimensionsrechnung) ist
\[
 |\Omega|=\rho+u+d_\Omega+q_\Omega,\quad
 d_\Omega\le d,\quad q_\Omega\le g+d,\quad
 u\le g+d_\Omega+q_\Omega.
\]
Äquivalent lassen sich die für den Lauf benötigten Grenzen aus `opus-lean-rahmenbruecke.md`, K3/K4, lesen: \(6m\le r+|\Omega|\le6m+4g+4d\). Über \(F_2\) ist \(|\Omega|\) genau die Zahl der ursprünglichen linken Faktoren vom Matrixrang zwei. Damit ist \(16\le|\Omega|\le24\) zwingend. Für ein festes Fenster ist \(|\Omega|\) eine exakte affine Funktion seiner 31 Belegungszahlen, weil die übrigen Produkte feststehen. Der neue Filter im Fenster ist global: Er testet eine Eigenschaft des eingebetteten 74ers, nicht den Teiltensor isoliert.

**Übernommen:** Fensterdaten, Aufzählung aller linken Quotienten, Koszul-Untergrenzen und die Faktortests aus `erkundung/moonshots/3215-binaer/chatgpt-3215-fenster.md` §§1–3 und dem dortigen Ordner `fenster-pruefer/`. **Nachgerechnet:** Zwei zusätzliche lineare Zählrestriktionen für den Rang-zwei-Teil, danach ganzzahlige Vollaufzählung und unabhängiges Nachrechnen der Quotientenzeugen:

| Fenster | Belegungen vollständig | Dimensionsausschluss | Spannausschluss | skalarer Quotientenausschluss |
|---|---:|---:|---:|---:|
| 0.2 | 0 | – | – | – |
| 2.8 | 30 | 28 | 2 | 0 |
| 2.11 | 544 | 478 | 54 | 12 |
| 2.4 | 544 | 478 | 54 | 12 |

Alle vier fallen für ihre festen Starts. Sie sind zusätzlich zu den acht bereits vollständig erledigten Fenstern. Andere Suchläufe mit Zeit- oder Mengengrenze zählen nicht als Ausschluss. Für 2.10 scheitern die 520 **vollständig geschriebenen** früheren Zählerzeilen bereits an \(|\Omega|<16\); das ist keine vollständige Aufzählung dieses Fensters, da die alten Daten abgeschnitten waren und im neuen Zählraum zulässige Belegungen existieren. Es wurde kein 74er konstruiert.

**Reproduktion.** ZIP mit `run.sh`, Rohstarts, exakter Aufzählung, Quotientenzeugen und Ausgabe. Die Skripte `make.py`, `windows.py`, `exact.cpp`, `realize.py`, `checkcuts.py` und deren Abhängigkeiten sowie die s0/s2-Rohstarts sind aus dem genannten Repo-Ordner übernommen. `omegainput.py` ergänzt die beiden Zählerrestriktionen und `profilecheck.py` reproduziert die Tabelle in §2. Der Lauf prüft ausdrücklich die Vollständigkeit des Zählerraums und die Abdeckung sämtlicher Fälle nach dem Spanntest. Kein MILP-Negativresultat ist ein Eingang.

## 4. Grenze und nächster konkreter Rest

**Hergeleitet.** \(74\le R_{\mathbb F_2}(\langle3,2,15\rangle)\le75\) bleibt. Die beiden Null-Defekt-Zeilen 15.1/15.2 müssen immer noch über ihre gemeinsame straffe \(\Omega\)-Struktur behandelt werden; der Abstieg bis A₁₃ aus `opus-moonshot-a13-f2.md` erschöpft A₁₅ nicht. Bei den Zeilen 15.3/15.9 mit \(d=1\) ist \(g=0\), also \(S=K'\) und \(\dim SP_1=3m+1\): Dort ist der unnormierte Frobenius-Restoperator vom generischen Rang eins. Die zwei Fehlerkanäle im gemeinsamen rohen Quotienten bestimmen die nächste Reduktion. 15.10 hat \(d=2\) und bleibt separat. Keine dieser Einschränkungen wird als Ersatz für den vollständigen Brent-Test verwendet.

