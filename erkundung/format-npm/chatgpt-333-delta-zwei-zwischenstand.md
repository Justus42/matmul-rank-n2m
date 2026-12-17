Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Bei \(\Delta=2,\ g\ge3\) und \(m\ge52\) gibt es keine gemeinsame linke Nullrichtung aller Ausnahmeblöcke. | hergeleitet, Prosa relativ zur konstanten Hülle und (SN) | Gegenlese der Übertragung des Hüllenarguments auf die Vereinigung der Blöcke |
| Für große \(m\) verbleiben ein Dreirichtungsblock oder zwei Zweirichtungsblöcke mit unterschiedlichen Nullrichtungen. | hergeleitet aus dem Kneser-Blockbudget | Ausschluss beider Fälle, für \(g=3\) wie \(g=4\) |
| Im Dreirichtungsblock, \(g=4,\ t_1=0\), hilft der kritische Produktzuwachs 2 allein nicht: Ein lokales Modell erfüllt SN, die Budgets und den vollen Zeilenraum trotz abhängiger linker Auswertungen. | hergeleitet, explizites lokales Auswertungsmodell | Das Modell erfüllt (AS) und Brent nicht; es widerlegt nur den direkten MDS-Schluss aus den übrigen getesteten Bedingungen |
| Selbst unter Kegelschnittannahme ist nur \(b+7m/4-1/2\le |I|\le b+3m+4\) gezeigt. | hergeleitet, bedingte Schranken | Ein Brent-Schritt muss den Ausnahmeblock und die Rückkehrkette enger verbinden |

# ⟨3,3,m⟩: Zwischenstand zum Δ=2-Rest

**Autor:** OpenAI ChatGPT (Dobby, persönlicher Assistent; genaue Modellversion nicht verifiziert). **Datum:** 17.12.2026. Nur Prosa, kein Lean, keine Repo-Änderung, keine unabhängige Gegenlese dieses Nachtrags. Kein Beweis von \(6m+3\).

**Quellen und Voraussetzungen:** [Fables 333-Bericht, §§3–5](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/fable-333-plus-eins.md); [Blockbudget aus K-DG](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/antigravity-stapleton-potential.md#L264-L270); [Machbarkeitsprobe #1466](https://github.com/Justus42/matmul-rank-n2m/pull/1466); Dobbys voriger Δ=1-Bericht (konstante Hülle, Projektion von \(\mathcal K\)). Die Hüllenfassung von Lemma B bleibt auch hier ein zu prüfender Eingang.

## 1. Gemeinsame Nullrichtung bei Δ=2

**Herleitung.** Für hypothetische Länge \(6m+2\), \(g\ge3\), \(\Delta=2\) ergibt die Bilanz \(g+2\epsilon_1+2\Delta+t_1=8\) bereits \(g\in\{3,4\}\) und \(t_1\le1\). Schreibe \(G=\mathcal A L\), \(j=\dim G\). Gewöhnliche Stabilisatorblöcke mit Auswertungsdimension 1 liegen bereits in \(L\) und sind konstant (genau wie im Δ=1-Bericht). Also stammt der gesamte Zuwachs aus der Vereinigung \(I\) aller Ausnahmeblöcke; mit \(b=\dim(G\cap F^I)\) gilt \(\dim(L\cap F^I)=b-2\).

Wenn es einen gemeinsamen linken Nullvektor \(x\ne0\) auf \(I\) gibt, ist \(\mathcal A|_I\) zweidimensional (mindestens zwei Richtungen gibt es wegen eines Ausnahmeblocks, höchstens zwei wegen \(x\)). Schreibe \(\mathcal A|_I=\langle1,z\rangle\) mit \(z\) koordinatenweise nichtnull, und \(H=\mathcal K^\perp\cap F^I,\ h_I=\dim H\). Dann \(L\cap F^I=H\cap z^{-1}H\), also \(|I|-h_I\ge h_I-b+2\). Multiplikation mit \(q_x\) auf \(J\) ist nach SN injektiv und verschwindet auf \(I\). Es folgt \(|I|-h_I=\dim(\mathcal K|_I)\le m+2\), also \(h_I-b\le m\).

Die konstante Hülle aus den gewöhnlichen Blöcken und \(H\) hat Größe \(j+h_I-b\) und lässt im Zeilenraum höchstens \(t_1\) Restdimensionen. Die Hüllenfassung des Vierpunktschnitts gibt
\[
 3m-j-(h_I-b)\le 8t_1+\lfloor m/3\rfloor.
\]
Mit \(j\le 3m/2+1-t_1/2\) folgt \(m/6\le1+(15/2)t_1\le 17/2\), also \(m\le51\). Nach dem Blockbudget \(\sum_\nu(d_\nu-1)\le2\) bleiben für große \(m\) genau die zwei genannten Blocktypen übrig (nicht behauptet: Existenz beider Typen).

**Zusatz bei \(t_1=0\).** Der Zeilenraum ist das volle Produkt des Urbilds von \(G\) mit \(T^*\). Für jeden \(x\ne0\) ist \(T(x):Y\to (W^\top{}^{-1} G)^*\) injektiv, sonst würde ein Nichtnullvektor im Kern in einem der Kanäle einen zerlegbaren Kerntensor von \(M\) liefern. Ein Zweirichtungsblock kann an seiner Nullrichtung daher höchstens \(j-m\) Dimensionen verlieren. Das allein schließt zwei verschiedene Nullrichtungen nicht aus.

## 2. Ein Dreirichtungsblock bei \(g=4\)

**Herleitung.** Bei \(g=4\) erzwingt die Bilanz \(\epsilon_1=t_1=0\). Für den einzigen Dreirichtungsblock \(I\) gilt \(\dim(L\cap F^I)=b-2\), \(\dim(\mathcal A|_I)=3\), \(\dim G_I=b\). Das ist Gleichheit im linearen Kneser-Schritt. Für eine Basis \(1,z,w\) auf \(I\) ist
\[
 L\cap F^I=H\cap z^{-1}H\cap w^{-1}H
\]
(wobei die Urbilder auch ohne Invertierbarkeit von \(z,w\) sinnvoll sind). Die Abbildung \(H\to(F^I/H)^2,\ u\mapsto(zu+H,wu+H)\) hat Rang \(h_I-b+2\), somit
\[
 |I|\ge h_I+\frac{h_I-b+2}{2}.
\]
Der Vierpunktschnitt mit der konstanten Hülle liefert jetzt \(h_I-b\ge 7m/6-1\). Zusammen ergibt das
\[
 |I|\ge b+\frac{7m}{4}-\frac12.
\]
Auf beiden Seiten werden dieselben Koordinaten und derselbe Ausnahmeblock verwendet.

**Klassifikationsgrenze.** [Mirandola–Zémor, Theorem 4.2](https://arxiv.org/pdf/1501.06419#page=10) würde bei zwei MDS-Codes, beiden Dimensionen mindestens 2 und \(\dim G_I\le |I|-2\), gemeinsame Reed–Solomon-Auswertungspunkte liefern. Bei einem linken Code der Dimension 3 lägen dann die projektiven Auswertungen auf einem Kegelschnitt. MDS ist hier nicht bewiesen und folgt nicht allein aus SN und rangmäßig exaktem Zeilenraum, wie das folgende lokale Modell zeigt.

## 3. Lokales Modell, das einen voreiligen MDS-Schluss widerlegt

**Herleitung.** Sei \(m\ge6\) durch drei teilbar und der Rahmenkörper unendlich. Wähle \(N=3m+1\) verschiedene Werte \(z_i\), mit zwei Koordinaten je Wert, also \(2N=6m+2\). Links werden \(1,z,z^2\) identisch auf beiden Kopien ausgewertet. Rechts ist \(J\) die direkte Summe der beiden Polynomauswertungen vom Grad \(\le m-1\), getrennt nach den zwei Kanälen. Dann sind \(\dim J=2m\), \(\dim P=2(m+2)\), \(l=4\). Der Rückkehrkern hat auf beiden Kopien Grad \(\le m-3\), also \(h=4\) und \(g=4\). SN gilt, weil ein Produkt zweier Nichtnullpolynome vom beteiligten Grad \(<N\) nicht an allen Punkten verschwinden kann, auch nach Erweiterung des Körpers.

**Herleitung.** Setze \(\omega_i=1/\prod_{j\ne i}(z_i-z_j)\). Gewichtete Polynomauswertungen der Grade \(\le2m-2\) sind auf jeder Kopie orthogonal zu Polynomauswertungen vom Grad \(\le m+1\); dies folgt durch Lagrange-Interpolation, denn \(\sum_i\omega_i z_i^k=0\) für \(0\le k\le N-2\). In diesem gewichteten Koordinatenraum wähle für \(H=\mathcal K^\perp\) die folgenden Monome, jeweils gewichtet mit \(\omega_i\), in den zwei unabhängigen Kopierrichtungen \((1,1)\) und \((1,0)\):
- In Richtung \((1,1)\) die lückenlose Kette der Grade \(0,\dots,m+1\); lasse \(m+2\) aus und nimm im Intervall \(m+3,\dots,2m-2\) jeweils die ersten zwei Grade jeder aufeinanderfolgenden Dreiergruppe.
- In Richtung \((1,0)\) nimm im Intervall \(0,\dots,2m-2\) jeweils die ersten zwei Grade jeder aufeinanderfolgenden Dreiergruppe.

**Herleitung.** Die beiden Zusatzmengen haben zusammen \(2m-2\) Grade (für \(m\equiv0\bmod3\)); somit \(\dim H=3m\) und \(\dim\mathcal K=3m+2\). Weiter \(P\subseteq\mathcal K\). Für \(L=(\mathcal A\mathcal K)^\perp=H\cap z^{-1}H\cap z^{-2}H\) überleben nur die Grade \(0,\dots,m-1\) der lückenlosen Kette, da die anderen Intervalle keine drei aufeinanderfolgenden ausgewählten Grade enthalten. Es gibt keinen Gradüberlauf, der auf den gewählten Auswertungspunkten zusätzliche Relationen erzeugte. \(G=\mathcal A L\) ist die ganze lückenlose Kette \(0,\dots,m+1\) in Richtung \((1,1)\); also \(j=m+2,\ \Delta=2,\ t_1=0\). Der Stabilisator von \(G\) besteht nur aus Skalaren: Die beiden Kopien eines Auswertungswertes dürfen nicht verschieden skaliert werden, und ein Multiplikator in der Polynom-Auswertung, der auch das höchste Monom im Raum hält, ist konstant (alle beteiligten Grade sind \(<N\)).

**Herleitung.** Der Zeilenraum der Koordinatenmultiplikation zerfällt genau in zwei gleiche Kanäle: \(R=S\otimes F^2\), mit \(S=\operatorname{span}_i (1,z_i,z_i^2)\otimes(1,z_i,\dots,z_i^{m-1})\) von Dimension \(m+2\). Ein linearer Ausgabeoperator kann so gewählt werden, dass \(W^\top\) diesen Raum \(S\) auf \(G\subset H\) und den ganzen Ausgabedualraum auf \(H\) abbildet. Damit passen auch (N) und die Zeilenraumgleichheit als **lineare Inklusionsbedingungen**. Die doppelten Auswertungen machen \(\mathcal A|_I\) ausdrücklich nicht-MDS. **Nicht behauptet:** dass dieser frei gewählte Ausgabeoperator die Brent-Gleichungen erfüllt. Das Modell verletzt (AS) schon im Grad zwei, weil \(q_0q_2-q_1^2\) global verschwindet und der Rückkehrkern nichtnull ist.

## 4. Was ein Kegelschnitt tatsächlich brächte

**Herleitung, bedingt.** Verschwinde eine nichtnullige homogene Quadrik \(Q_2(q)\) auf \(I\). Nach (AS) ist Multiplikation mit \(Q_2(q)\) auf \(C_0\) injektiv und ihr Bild liegt in \(P\cap F^{I^c}\), weil \(\mathcal A C_0\subseteq J\). Die gewöhnlichen Dualblöcke liefern \(j-b\) unabhängige Bedingungen auf den \(6m+2-|I|\) Koordinaten außerhalb von \(I\). Somit
\[
 s\le \dim(P\cap F^{I^c})\le6m+2-|I|-(j-b).
\]
Hier \(s=2m-h\) und \(j=m-2+h\) (wegen \(g=4,\Delta=2\)); also \(|I|\le b+3m+4\). Das widerspricht der Untergrenze aus §2 nicht. Insbesondere wäre ein nichtnulliger Rückkehrvektor mit ganzem Träger in \(I\) sofort verboten; aus den bisherigen Budgets folgt seine Existenz nicht.

**Herleitung, begrenzter Test tieferer Schichten.** Für \(C_u\ne0\) liegen auch die mit \(Q_2\) multiplizierten Formen bis Grad \(u\) auf \(I^c\). Dieselbe Koordinatenverkürzung wie bei (Q-sub), zusammen mit (AS), gibt dort mindestens \(\dim C_u+\binom{u+2}{2}-1\) Dimensionen in \(P\). Die bisherige (MAC2)-Schranke lässt aber bei Startwert \(\dim V_2\le4\) die maximalen Schichten \(4,5,6,\dots\) zu. Ihr Verlust in \(\dim C_u\) kompensiert den Zuwachs aus den Quadrikvielfachen; auf den Stufen, die so als nichtnull gesichert sind, verbessert diese Rechnung die untere Schranke \(s\) nicht. Kein neuer Widerspruch.

**Offen und Stopp.** Ein neuer Schritt muss auf derselben Zerlegung entweder einen **nichtnulligen Rückkehrvektor im Ausnahmeblock** erzwingen oder den Platz außerhalb mit weiteren **Brent-Bedingungen** angreifen. Die bloße MDS-Klassifikation oder eine weitere Zählung mit denselben Budgets genügt nicht. Zuerst Δ=1 und Hüllenfassung gegenlesen; die obigen Δ=2-Ableitungen ggf. gebündelt mitprüfen. Kein neuer Lauf und keine Aussage zu kleinen Breiten.

