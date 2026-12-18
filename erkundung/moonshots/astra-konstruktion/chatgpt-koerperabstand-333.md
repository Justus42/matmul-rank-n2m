Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Über jedem \(\mathbb F_q\) gilt \(R_{\mathbb F_q}(\langle3,3,m\rangle)\ge 6m+\lceil c(q)m\rceil\) für jedes \(m\ge1\), mit explizitem \(c(q)>0\) unten. | hergeleitet, relativ zu Fables (Bil), (L12), (MAC2), (AS) | Unabhängige Gegenlesung der Anwendung bei beliebigem Überschuss und der Dimensionszählung. |
| Über \(\mathbb F_2\) liefert die Rechnung \(c(2)=9/3959\). | gerechnet | Keine Optimalitätsaussage. |
| Über \(\overline{\mathbb F}_q\) bleibt die Grenzsteigung \(6\). | übernommen (Quelle): Astra plus B-044 | Die Kombination mit der neuen unteren Schranke liefert die gewünschte Trennung, vorbehaltlich der Gegenlesung. |
| Für \(\langle2,3,m\rangle\) entscheiden die aktuellen Intervalle die Körperfrage nicht. | offen | Eine echte Trennung der beiden Grenzen fehlt. |

# Positiver Körperabstand für ⟨3,3,m⟩

**übernommen (Quelle).** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand auf main: 58ce236cbe04b5d06f8b739aac8e9ce8d912e094. Auftrag: [Körperabstand 333](https://github.com/Justus42/matmul-rank-n2m/blob/58ce236cbe04b5d06f8b739aac8e9ce8d912e094/erkundung/moonshots/astra-konstruktion/auftrag-chatgpt-koerperabstand-333.md). Eingänge: [Fable, 333 plus eins, §§1, 3, 4](https://github.com/Justus42/matmul-rank-n2m/blob/58ce236cbe04b5d06f8b739aac8e9ce8d912e094/erkundung/fable-333-plus-eins.md); [Gesamtdarstellung, R21](https://github.com/Justus42/matmul-rank-n2m/blob/58ce236cbe04b5d06f8b739aac8e9ce8d912e094/erkundung/story/opus-gesamtdarstellung-plus-zwei.md); zum Vergleich [Vierer-Zweig](https://github.com/Justus42/matmul-rank-n2m/blob/58ce236cbe04b5d06f8b739aac8e9ce8d912e094/erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-allgemein.md) und [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/58ce236cbe04b5d06f8b739aac8e9ce8d912e094/erkundung/moonshots/astra-konstruktion/opus-gegenlesung-koerperabstand.md). Kein Lean, keine Änderung im Repo.

## 1. Endliche linke Richtungen verkürzen die Rückkehrkette

**übernommen (Quelle).** Fables Rahmen (§1): \(K=\mathbb F_q\), \(F=K(z_1,z_2)\), \(p=(1,z_1,z_2)\), \(T=p^\perp\). Die Rechtsseite des Schnitts ist \(U=T\otimes F^m\) von Dimension \(2m\). Für eine Zerlegung mit \(r=6m+e\) Produkten (Nullterme gestrichen) sei \(a(x)_t=L_t(p)(x)\) mit \(L_t\) über \(K\). Wähle eine \(F\)-Basis \(x_0,x_1,x_2\) des linken Dreierraums so, dass \(u=a(x_0)\) keine Nullkoordinate hat. Das geschieht über dem unendlichen Funktionenkörper, nicht durch Auswahl eines rationalen \(K\)-Punkts. Schreibe \(q_i=a(x_i)/u\), \(J=u\odot b(U)\), \(P=\langle 1,q_1,q_2\rangle J\), \(l=\dim(P/J)\). Die Rückkehrkette ist \(C_{-1}=J\) und \(C_k=\{v\in J:q_1^\alpha q_2^\beta v\in J\text{ für }\alpha+\beta\le k+1\}\) für \(k\ge0\). Setze \(s=\dim C_0\), \(h=2m-s\), \(g=2h-l\).

**hergeleitet.** Setze \(M_q=(q^9-1)/(q-1)\) und wähle \(N=N(q)\) minimal mit \(\binom{N+2}{2}>M_q\). Die \(r\) linken Koeffizientenmatrizen sind \(3\times3\)-Matrizen über \(K\); bis auf \(K^\times\)-Skalierung gibt es höchstens \(M_q\) von null verschiedene Richtungen. Damit gibt es höchstens \(M_q\) verschiedene projektive Punkte \([a(x_0)_t:a(x_1)_t:a(x_2)_t]\) über \(F\): gleiche Richtung vor dem Schnitt bleibt gleiche Richtung danach. Der Basiswechsel über \(F\) erzeugt dabei keine zusätzlichen Klassen.

**hergeleitet.** Aus der Dimension der homogenen Formen vom Grad \(N\) in drei Variablen folgt ein nichtnulltes \(\Pi\in F[X_0,X_1,X_2]_N\), das an sämtlichen diesen Punkten verschwindet. Es genügt, je Klasse eine lineare Auswertungsbedingung zu stellen. Homogenität macht die Wahl des Repräsentanten unerheblich. Insbesondere gilt koordinatenweise \(\Pi(a(x_0),a(x_1),a(x_2))=0\). Fables (AS), §4.3, schließt bei \(0\ne v=u\odot b(\eta)\in C_k\) jede solche nichtnullte homogene Relation auf dem Träger von \(b(\eta)\) vom Grad \(1\) bis \(k+2\) aus. Setze \(k=N-2\). Dann folgert man
\[
C_{N-2}=0.
\]
Entscheidend ist der feste Grad \(N(q)\), unabhängig von \(m\) und \(r\). Die Koeffizienten von \(\Pi\) dürfen rationale Funktionen sein: (AS) berücksichtigt die Koeffizientenableitung und behandelt reine Charakteristikpotenzen per Skalarabstieg.

## 2. Die kurze Kette kostet linear viele Produkte

**übernommen (Quelle).** In Fables §§1, 3, 4 gilt \(l\le m+e\) und (Bil) impliziert \(0\le g\le 4e\). Für \(j\ge2\) sei \(V_j=C_{j-2}/C_{j-1}\). (L12) gibt \(\dim V_2\le g\). (MAC2) gibt für \(j\ge1\) die Ungleichung \(\dim V_{j+1}\le\dim V_j+\lfloor\dim V_j/(j+1)\rfloor\). Diese Aussagen werden dort vor der Spezialisierung auf \(e=1\) bewiesen. Hier wird gerade nicht die nur für \(g\le2\) formulierte Folgerung (K) benutzt.

**hergeleitet.** Aus (MAC2) folgt induktiv \(\dim V_j\le (j+1)g/3\) für alle \(j\ge2\). Da \(C_{N-2}=0\), teleskopiert die ganze Kette:
\[
s=\sum_{j=2}^{N-1}\dim V_j
\le \frac{(N-2)(N+3)}6\, g .
\]
Setze \(A_q=(N-2)(N+3)/6\), ohne Rundung dieses Faktors. Aus \(s=2m-h\), \(2h=l+g\) und \(l\le m+e\) folgt zugleich \(2s\ge 3m-e-g\). Also
\[
3m\le e+(2A_q+1)g\le (8A_q+5)e .
\]
Damit gilt die gewünschte Schranke schon ohne additiven Verlust:
\[
R_{\mathbb F_q}(\langle3,3,m\rangle)\ge
6m+\left\lceil\frac{3m}{8A_q+5}\right\rceil,\qquad
c(q)=\frac{3}{8A_q+5}>0 .
\]

**gerechnet.** Für \(q=2\) ist \(M_2=511\), \(\binom{32}{2}=496\), \(\binom{33}{2}=528\), also \(N=31\). Dann \(A_2=29\cdot34/6=493/3\) und \(3/(8A_2+5)=9/3959\). Somit liefert diese konkrete Formel \(R_{\mathbb F_2}(\langle3,3,m\rangle)\ge6m+\lceil9m/3959\rceil\). Die Konstante ist nicht optimiert; allgemein ist der explizite Zuschlag von der Größenordnung \(q^{-8}\) für \(q\to\infty\).

## 3. Was die Trennung trägt

**hergeleitet.** Nicht Yangs Dreier-Sternrechnung: Diese liefert im \((3,3)\)-Rahmen wegen des Vorzeichens in der Hauptungleichung kein kleines Rangprofil. Auch nicht der additive Satz \(6m+2\) an sich. Der übertragbare Teil des Vierer-Wegs ist die endliche Menge linker Faktoren. Bei \((3,3)\) wird sie aber anders verbucht: erst als homogene Relation, dann über (AS) als Obergrenze für die Tiefe der Rückkehrkette. (MAC2) und die Bilanz setzen diese Tiefe in einen linearen Preis um. Die endliche Arithmetik bleibt nach dem generischen Schnitt als Anzahl der Klassen sichtbar.

**übernommen (Quelle).** Die unendliche Grenzsteigung \(6\) für \((3,3)\) kommt aus Astras [Konstruktion §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/58ce236cbe04b5d06f8b739aac8e9ce8d912e094/erkundung/moonshots/openrouter/astra-steigung-n2m.md) und B-044 (Gesamtdarstellung R21); damit insbesondere \(L_{\overline{\mathbb F}_q}=6\). Die Existenz des Grenzwerts über \(\mathbb F_q\) folgt aus der Subadditivität in \(m\) durch nebeneinandergesetzte Spaltenblöcke. Nach dem neuen Argument gilt \(L_{\mathbb F_q}\ge 6+c(q)>L_{\overline{\mathbb F}_q}\).

**offen.** Für \(\langle2,3,m\rangle\) überlappen die im Auftrag genannten Intervalle. Die für die obige Rechnung entscheidende Bilanz bindet den Rückkehrdefekt an \(r-6m\) im Dreierformat; es wurde keine analoge Bilanz am unbekannten Grenzwert des Pappus-Formats geprüft. Abbruch nach dem ersten Ansatz mit positivem Zuschlag für \((3,3)\).
