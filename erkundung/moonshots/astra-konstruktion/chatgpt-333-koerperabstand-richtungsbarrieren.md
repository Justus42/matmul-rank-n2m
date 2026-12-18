Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,3,m⟩ über F_q: Grenzen des Richtungsansatzes nach der Dickson-Verschärfung

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Der rational spezialisierte Frobeniusabschluss trägt im ersten Jet nicht als allgemeine Identität. | Hergeleitet, expliziter Gegenvektor | Termabhängige Auslöschung in der Brent-Bilanz wäre ein neuer Beweisschritt. |
| Sind höchstens \(H\) linke Matrizen vom Rang mindestens zwei, liefert der generische Abschluss \(3m-2H\le [8(q-1)(q+4)/6+5]e\), \(e=r-6m\). | Hergeleitet relativ zu (AS), (L12), (MAC2), (Bil) | Keine allgemeine obere Schranke \(H\le m\). |
| Auch exakte Verfahren mit Termrate höchstens \(6+24/(q-2)\) können ausschließlich invertierbare linke Matrizen verwenden (\(q\ge4\), geeignete Blockbreiten). | Hergeleitet relativ zu Astras Produktregel-Interpolation | Kein Beispiel mit Überschussrate \(O(q^{-2})\). |
| Die globale Liste linker Richtungen kann asymptotisch ohne Rangkosten vollständig sein. Auch der Träger **eines** tiefen Rückkehrvektors kann bei derselben Termrate den ganzen invertierbaren Orbit tragen, sofern der Ausgangsvektor existiert. | Hergeleitet, echte Brent-Direktsummen | Kein Existenzbeweis tiefer Rückkehrvektoren bei kleinen Zuschlägen. |
| Ein tiefer Rückkehrvektor erzwingt auf seinem Termträger zusätzlich zur Polynomdimension eine lineare Ausgabekapazität. | Hergeleitet, noch nicht gegengelesen | Überlappungen der so erzwungenen Ausgaberäume kontrollieren. |

**Übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Basis: die Fable-Lemmata aus \(\langle3,3,m\rangle\) plus eins und die [Gegenlesungen #1596](https://github.com/Justus42/matmul-rank-n2m/pull/1596), [#1597](https://github.com/Justus42/matmul-rank-n2m/pull/1597), Bezugsstand des dort geprüften 333-Berichts: ccee1cef49aae39eef43681f5bc7c69cfab4f437. Für die Oberseite: [Astra #1578, §§1–2 und Verallgemeinerung auf p](https://github.com/Justus42/matmul-rank-n2m/pull/1578). Der separate Bericht chatgpt-koerperabstand-333-dickson.md enthält die Herleitung des verbesserten Zuschlags und den Minimalgrad für die universelle Punktmenge. Keine Repo-Änderung, kein Lean, keine externe Gegenlesung dieses Nachtrags.

## 1. Rationaler Schnitt und Linksrang

**Hergeleitet.** Setze \(F=\mathbb F_q(z_1,z_2)\), \(p=(1,z_1,z_2)^T\). Die universelle niedrige Relation an einem rationalen Punkt, \(X_0^qX_1-X_0X_1^q\), ist keine Identität des ersten Jets: Eine linke Matrix vom Rang zwei liefert am Weg \(p(t)=(1,t,0)^T\) den Punkt \(w(t)=(1,t,0)^T\). Der Ausdruck ist \(t-t^q\), also null modulo \(t\), aber nicht modulo \(t^2\). (AS) setzt dagegen voraus, dass die Relation auf dem betreffenden Koordinatenträger über dem Funktionenkörper verschwindet, und nutzt das Verschwinden ihrer Ableitung. Der Test schließt nur den bedingungslosen Jet-Transfer dieser Relation aus, nicht eine mögliche Auslöschung durch andere Terme einer echten kurzen Zerlegung.

**Hergeleitet.** Hat eine linke Koeffizientenmatrix \(A\) Rang eins über \(\mathbb F_q\), ist \([Ap]\) ein rationaler Punkt. Die Relation vom Grad \(q+1\) verschwindet dort auch am generischen Schnitt. Bezeichne mit \(H\) die Anzahl der Terme vom Linksrang mindestens zwei. Dann ist die Projektion von \(C_{q-1}\) auf diese Terme injektiv: Ein nichtnullter Vektor im Projektionskern hätte eine Relation vom Grad \(q+1=(q-1)+2\) auf seinem Träger, im Widerspruch zu (AS). Ein über \(F\) gewählter Basiswechsel wird durch lineare Substitution in der Relation berücksichtigt.

**Hergeleitet / gerechnet.** Also gilt \(\dim C_{q-1}\le H\). Die Fable-Schranke \(\dim V_j\le(j+1)g/3\), \(j\ge2\), gibt \(s=\dim C_0\le H+A_q g\) mit \(A_q=\sum_{j=2}^q (j+1)/3=(q-1)(q+4)/6\). Aus \(3m\le e+g+2s\) und \(g\le4e\) folgt \(3m-2H\le(8A_q+5)e\). Insbesondere ergäbe \(H\le m\) eine Untergrenze der Ordnung \(q^{-2}\) für den Zuschlag. Das ist bedingt.

## 2. Exaktes Interpolationsmodell mit ausschließlich hohen Linksrängen

**Hergeleitet.** Sei \(q\ge4\), \(d=q-3\) und \(m=\binom{d+8}{8}\). Zur Auswertung homogener Polynome in neun Variablen bis Grad \(d+1\) genügen Punkte in \(GL_3(\mathbb F_q)\). Wäre \(P\ne0\) in diesem Grad auf \(GL_3\) identisch null, wäre \(P\det\) auf allen \(3\times3\)-Matrizen null. Das Produkt ist formal nicht null und hat in jeder Variablen Grad höchstens \(d+2=q-1\). Ein solches Polynom kann auf dem ganzen Gitter \(\mathbb F_q^9\) nicht verschwinden (iterierte univariate Nullstellenschranke). Daher existieren Interpolationsbasen allein aus invertierbaren Punkten, getrennt für Grad \(d\) und \(d+1\).

**Hergeleitet / gerechnet.** In Astras Produktregel-Verfahren ist die linke Koeffizientenmatrix genau der jeweilige Auswertungspunkt. Alle nichtnullten Terme haben somit Linksrang drei. Die Termzahl ist höchstens \(3m+3\binom{d+9}{8}=(6+24/(q-2))m\); Wiederholung gilt für Vielfache der Blockbreite. Damit lässt sich \(H\le m\) nicht schon aus einem asymptotisch kleinen Zuschlag für wachsendes \(q\) ableiten. Das Beispiel lässt offen, ob eine verletzbare Schranke gezielt im Bereich \(e/m\ll q^{-1}\) existiert.

## 3. Globale Sättigung und tiefer Träger

**Hergeleitet.** Für jedes feste \(q\) kann man an eine Zerlegung einen Stapel von Breite-eins-Blöcken anhängen, um alle projektiven linken Richtungen einzufügen. Für eine beliebig vorgeschriebene nichtnullte Linearform \(\alpha\) auf den \(3\times3\)-Matrizen ergänze \(\alpha\) zu einer Basis \(\alpha_i\) mit Dualmatrizen \(M_i\). Die Ausgabe \(Ab=\sum_i\alpha_i(A)M_i b\) ist ein exaktes Verfahren mit höchstens 27 Produkten, nach Rang-eins-Zerlegung der linearen Karten \(b\mapsto M_i b\). Die vorgeschriebene Form kommt in mindestens einem nichtnullten Term vor. Für festes \(q\) kostet das Auffüllen aller Klassen nur \(O_q(1)\) Spalten und Terme, ohne Einfluss auf eine Grenzsteigung. Nach (AS) ist \(C_0=0\) in jedem Breite-eins-Block (\(3>2m=2\)), und die \(C_k\) spalten nach solchen Spaltendirektsummen auf. Die angehängten Richtungen liegen daher auf keinem tiefen Rückkehrträger.

**Hergeleitet.** Auch für einen tiefen Rückkehrträger gibt es eine Sättigung. Dazu ist die Normalisierung unwesentlich: Sei \(\mathcal L=\{a(x):x\in F^3\}\), sei \(u=a(x_0)\) koordinatenweise nichtnull, und sei \(Z_j=\{z:\mathcal L^j z\subseteq b(U)\}\), mit koordinatenweisen Produkten. Aus der Definition folgt \(C_k=u^{k+2}Z_{k+1}\): Die Anforderungen an alle homogenen Produkte der Länge \(k+1\) implizieren die Bedingungen kürzerer Länge durch Auffüllen mit \(u\). Daher hängen Existenz und Träger der entsprechenden Vektoren nicht von \(u\) ab.

**Hergeleitet.** Hat \(0\ne v\in C_k\) für \(k\ge q^2+q-1\) nur linke Matrizen mit Rang höchstens zwei auf seinem Träger, dann annulliert ihn das Produkt der \(q^2+q+1\) rationalen Geradengleichungen. Für jede singuläre Matrix gibt es nämlich einen rationalen linken Nullvektor. Der Grad ist höchstens \(k+2\), im Widerspruch zu (AS). Also gibt es einen invertierbaren Faktor \(A_*\) auf seinem Träger.

**Hergeleitet.** Ersetze in einer Kopie des Verfahrens den linken Input durch \(P^T A\) und korrigiere den Output durch \(P^{-T}\), für \(P\in GL_3(\mathbb F_q)\). Das transformiert \(A_j\) zu \(P A_j\), lässt aber den Raum \(\mathcal L\) (Umparametrisierung von \(x\)) und alle rechten Faktoren unverändert. Damit bleiben, mit der intrinsischen Form \(Z_j\), Tiefe und Trägerindizes erhalten. Nimm die Spaltendirektsumme solcher Kopien. Die Termrate bleibt exakt dieselbe, und die Summe der entsprechenden Rückkehrvektoren trägt den ganzen Orbit \([A p]\) der invertierbaren Matrizen. Die Dickson-Notiz zeigt für diesen Orbit den Minimalgrad \(q^4-q^2\). Wenn also ein solcher tiefer Vektor existiert, kann ein universeller Abschluss allein aus der **Menge** linker Richtungen auf einem Träger keine Relation von Grad \(O(q)\) erzwingen. Das Argument entscheidet nicht, ob eine echte kurze Zerlegung diese Tiefe erreicht.

## 4. Ein quantitativer Prüfpunkt für einen späteren Anlauf

**Hergeleitet.** Für \(0\ne v\in C_k\) sei \(S=\operatorname{supp}v\), \(M=\binom{k+3}{2}\), \(M'=\binom{k+4}{2}\). Die Auswertung homogener Formen vom Grad \(k+1\) auf \(v\) liefert einen \(M\)-dimensionalen Raum in \(J\), der Auswertungsspan vom Grad \(k+2\) liegt in \(P=\mathcal A J\subseteq\ker W\) und hat Dimension \(M'\). Beide Injektivitäten folgen aus (AS). Der erste Raum entspricht unter \(u\,b\) einem \(M\)-dimensionalen Raum \(E\le U=Y\oplus Y\) mit allen rechten Termwerten außerhalb \(S\) null. Mit (E2) enthält das Bild von \(W|_{F^S}\) alle \(x\otimes\pi_i(E)\) für \(i=1,2\). Weil \((\pi_1,\pi_2)\) auf \(E\) injektiv ist, hat \(\pi_1(E)+\pi_2(E)\) Dimension mindestens \(\lceil M/2\rceil\). Rang-Nullität gibt
\[
 |S|\ \ge\ M' + 3\lceil M/2\rceil.
\]

**Offen.** Diesen Preis kann man nicht ohne Weiteres für mehrere Vektoren addieren. Dazu müsste man die gemeinsamen Ausgaberäume und die Überlappung ihrer Träger kontrollieren. Das ist eine mögliche präzise Frage für später. Der jetzige Angriff liefert **keinen neuen unbedingten Exponenten** und ist hier beendet.

