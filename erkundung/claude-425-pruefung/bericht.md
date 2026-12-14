Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Kette für ⟨4,2,5⟩ mit 32 Produkten als Untergrenze

## 0. Auftrag, Lesestand, Arbeitsumfang

**Gegenstand.** Die Beweiskette für $R_K(\langle4,2,5\rangle)\ge32$ über jedem Körper. Yangs Satz 2 (in Lean: `lean/YangBounds/Statements.lean`, `yang_theorem_two`, hier als gegeben genommen) liefert $R\ge31$. Die Kette soll jede Zerlegung der Länge 31 ausschließen.

**Lesestand.** `main` bei Commit `30d7609e78220067fe7cbfe7b009eaf5b3a3386d`, gelesen am 14.12.2026. Ich habe gelesen:

- `CLAUDE.md`;
- vollständig: `erkundung/chatgpt-425-sternprofile.md`, `erkundung/chatgpt-425-dreierkette.md`, `erkundung/n2n/chatgpt-rechteck-dreierkette.md`, `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`, `erkundung/claude-425-teilsymmetrien.md`;
- `lean/YangBounds/Statements.lean`, nur die Aussage `yang_theorem_two` und ihre Folgerung für ⟨4,2,5⟩;
- Jason Yang, arXiv:2609.14393v3, im Quelltext vollständig (Satz 2, Normalisierung, Lemmas 6–15, Gl. (1)).

Nicht gelesen habe ich `erkundung/s10-06-n4-laenge-6m1.md` und `erkundung/chatgpt-425-uebergabe.md`. Die Verweise darauf betreffen nur die Koszul-Bedingung (K) und die Zuordnung zu älteren Fallnamen. (K) leite ich in §1 selbst her. Für die Kette wird sie nicht gebraucht, weil die Dreierkette dieselben Profile ausschließt. Fables Abgleich mit „Transfer T“ (§6.4 der Teilsymmetrie-Datei) gehört ebenfalls nicht zur Kette und ist nicht gegengelesen. `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, Lesenotizen und andere Gegenlesungen habe ich nicht geöffnet. Projektgedächtnis wurde mir nicht eingeblendet.

**Arbeitsumfang.** Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfrage. Kein Rechenblock dauerte länger als 30 Minuten. Der längste war ein abgebrochener erster Lauf von `satz_z.py` mit etwa 7 Minuten: Die Zufallssuche über GF(7) fand keine Konfiguration mit (SN). Im zweiten Lauf habe ich die Körper vergrößert; er dauert unter einer Minute. Skripte und Ausgaben liegen neben diesem Bericht:

| Datei | Inhalt |
|---|---|
| `profile_enum.py`, `.out` | Profilaufzählung (§1) |
| `lib425.py` | Einlesen der Katalogdateien, exakte Brent-Prüfung, Formatwechsel, lineare Algebra mod p, Scheibe $a,b,W$ |
| `check_32.py`, `.out` | 32er-Verfahren: Abruf, exakte Prüfung, Körperbereich (§3a) |
| `slice_profile.py`, `.out` | Positivkontrolle an echten Verfahren (§3b) |
| `koszul_c.py`, `.out` | Koszul-Rang zu Satz C (§3c) |
| `satz_z.py`, `.out` | Stichproben zu Satz Z (§3c) |

Die Verfahrensdateien aus dem FMM-Katalog lade ich zur Laufzeit herunter und lege sie nicht im Repo ab. Ihre SHA-256-Summen stehen in den Ausgaben.

**Kurzurteil.** Ich habe keinen Fehler gefunden. Die Profilliste stimmt genau. Alle Teile tragen nach meiner Gegenlesung. Zwei Lücken sind reine Darstellungslücken und lassen sich mit je einem Absatz schließen (L1: Basispunkt, L2: Transversalität in (B2)). Einzelheiten stehen in §2, das Gesamturteil in §4.

## 1. Profilaufzählung (Teil 1)

**Eigene Herleitung der Bedingungen.** Seien $n=4$, $m=5$, $r=31$. Dann gilt $\dim U=\dim J=5$, $\dim\ker W=r-nm=11$ und $\dim Q=r-(n+1)m=6$. Yangs Lemma „kernel“ liefert Gl. (1):
$$(n-1)m+h\le l+(n-1)\dim Q\iff 15+h\le l+18\iff h\le l+3 .$$
Es braucht nur, dass $D(e_{0,0})$ invertierbar ist. In der Normalform der Repo-Dateien ($p=(1,z)$, $v=(-z,1)^T$, Basiswechsel mit $T=\begin{pmatrix}1&-z\\0&1\end{pmatrix}$) habe ich die Zuordnung nachgerechnet: $e_0^TT^{-1}=p$ und $T\binom{0}{y^T}=vy^T$.

Der Stern $w=0$ hat Bilddimension $2\rho+\delta$. Die Projektion von $H$ auf die letzten beiden Komponenten modulo $I$ ist $w\mapsto(\pi F_3w,-\pi F_2w)$. Ihr Rang $b$ ist mindestens $\max(\operatorname{rk}\pi F_2,\operatorname{rk}\pi F_3)\ge(l-\rho)/2$, und der Stern liegt in ihrem Kern. Das ergibt
$$h\ge2\rho+\delta+\lceil (l-\rho)/2\rceil\quad\Longrightarrow\quad 2h\ge3\rho+l+2\delta .\tag{S}$$
Weitere Bedingungen: Lemma 14 ($\rho\ge3$), Lemma 11 ($h\ge l$), Lemma 15 ($l\le3\rho$, Gleichheit nur bei $\rho=m$), die Dimensionsschranken $\rho\le l\le\dim Q$ sowie $h\le15$ und $\delta\le\min(2\dim N,l)$.

Für $D=\ker(N\to Q^2,\ u\mapsto(F_2u,F_3u))$ hat die gestapelte Abbildung den Rang $s$. Bei $\delta=0$ ist $s=0$, bei $\delta>0$ gilt $\max(1,\lceil\delta/2\rceil)\le s\le\min(\dim N,2\delta)$. Dann ist $\dim D=\dim N-s$.

**Ergebnis** (`profile_enum.out`). Die Aufzählung über einen großzügigen Kasten liefert genau 9 ganzzahlige Profile:

| ρ | l | h | δ | dim N | dim D (lineare Algebra) | nach (K) | nach Dreierkette (dim D ≤ 1) | Datei-Name |
|---:|---:|---:|---:|---:|---|---|---|---|
| 3 | 3 | 6 | 0 | 2 | 2 | 2 | – | 5-1 |
| 3 | 4 | 7 | 0 | 2 | 2 | 2 | – | 5-2 |
| 3 | 5 | 7 | 0 | 2 | 2 | 2 | – | 5-3 |
| 3 | 5 | 8 | 0 | 2 | 2 | 2 | – | 5-4a |
| 3 | 5 | 8 | 1 | 2 | 0, 1 | 0, 1 | 0, 1 | 5-4b |
| 3 | 6 | 8 | 0 | 2 | 2 | 2 | – | 5-5 |
| 3 | 6 | 9 | 0 | 2 | 2 | – | – | 5-6a |
| 3 | 6 | 9 | 1 | 2 | 0, 1 | 0, 1 | 0, 1 | 5-6b |
| 4 | 6 | 9 | 0 | 1 | 1 | 1 | 1 | 5-7 |

**Abgleich mit der Tabelle der Sternprofildatei (§3).** Es fehlt kein Profil, und es gibt kein überzähliges. Auch die Kerndimensionen stimmen. Lässt man die Bedingungen weg, die die Sternprofildatei nicht nennt (Lemma 11, Lemma 15, die Schranke für δ, die oberen Schranken für $h$), bleibt die Liste unverändert. Die Liste hängt also nur an (1), (S), $\rho\ge3$ und $\rho\le l\le6$.

**(K) nachgerechnet.** Für $w\in D$ ist $F_j(a_iw)=F_i(a_jw)$ mit $a_iw=E_wx_i$, denn $\Psi(x_j,E_wx_i)=\mu_w\odot a(x_i)\odot a(x_j)$ ist symmetrisch in $i,j$. Daher liegen die Koszul-Tupel $(a_3w,-a_2w,a_1w)$ in $\ker H$. Wären alle in $D^3$, so wäre $b(D)$ unter allen Diagonaloperatoren $a(x)\oslash a(x_0)$ stabil. Ein Eigenvektor stünde dann im Widerspruch zu (SN). Also ist $\dim\ker H\ge3d+1$, und (K) trägt. (K) schließt nur 5-6a aus, und das schließt auch die Dreierkette aus.

**Bemerkung zur Struktur.** Die Fallunterscheidung braucht die volle Liste nicht. Aus (1), (S) und $l\le6$ folgt $3\rho+2\delta\le l+6\le12$, also $\rho\in\{3,4\}$. Bei $\rho=4$ ist $l=6$ und $\delta=0$, also $D=N$ mit $\dim D=1$; das ist Satz C. Bei $\rho=3$ ist $\delta\le1$. Für $\delta=0$ ist $\dim D=2$; das erledigt die Dreierkette. Für $\delta=1$ ist $\dim D\le1$; das erledigt Satz A bzw. Satz B. Das ist genau Fables Fallbilanz §7.

## 2. Gegenlesung der Ausschlüsse (Teil 2)

### 2.1 Gemeinsame Eingänge

| Eingang | Urteil | Bemerkung |
|---|---|---|
| Normalform über $F=K(z)$, keine Nullfaktoren | trägt | Ein verschwindender Faktor ergäbe eine Zerlegung der Länge 30, gegen Yang. $a_t\equiv0$ hieße wegen der Transzendenz von $z$, dass $\alpha_t=0$. |
| (SN) über $F$ (Dreierkette §2.1, Rechteck §1.1) | trägt | Minorargument: ein homogenes Polynom über $K$, ausgewertet bei $(1,z)$. |
| (SN) über $\bar F$ (Fable §1) | trägt | Die Zeile $q=(0,1)$ erfüllt $qv=1$ ohne Wahl. Der Minor ist bei $(0,1)$ ungleich null, also als Polynom ungleich null, also auch bei $(1,z)$. Das Argument läuft für jeden Träger $I\subseteq\{1,\dots,31\}$. |
| Gl. (1) in dieser Normalform | trägt | Siehe §1. Yangs Beweis benutzt nur $D(e_{0,0})$ invertierbar, $f_0$ injektiv und die Brent-Identität. |
| Lemma 14 ($\rho\ge3$) | trägt | Benutzt Korollar 7 (SN) an derselben Stelle $p$. |
| Sternabschätzung (S) | trägt | Siehe §1. Dass Summe der Bilder und Rang der gestapelten Abbildung verschieden sind, wird beachtet. |
| (8), (R) | trägt | Vorzeichen nachgerechnet: $(\partial p)v=1$, $p(\partial v)=-1$. Abgeleitet wird nur für konstante $x$, die Fortsetzung ist bilinear. $\partial\mu_t=0$, wo $\mu_t=0$ in $F$ ist. An einem echten Verfahren mit $\dim D=1$ nachgerechnet (§3b). |
| (QS) (Rechteck §3.1, Fable §1) | trägt | Mit der oberen Dreiecksmatrix folgt $(Q+Q^T)E^T=0$. In Charakteristik 2 hilft die Additivität: die aktiven $A_t$ spannen $X^*$, weil $E$ injektiv ist. Das gilt auch für Formen $q$ mit Koeffizienten in $\bar F$, solange $\mu$ über $F$ liegt; Satz B (B4) braucht das. |

### 2.2 Bedeutung der Profilgrößen und Basispunkt: Lücke L1 (Darstellung)

**Befund.** In allen Dateien bedeutet δ dasselbe: die Dimension von $F_2(N)+F_3(N)=\sum_{x'}F_{x'}(N)$ in $Q$ selbst, nicht modulo $I$, für eine Richtung maximalen Rangs. Rechteckdatei, Sternprofildatei, Dreierkette und Fables $\delta_x$ stimmen darin überein. Die Sternprofildatei grenzt das alte δ aus S10-06 ausdrücklich davon ab. Verschieden ist aber, wo gemessen wird:

- Die Sternprofil- und die Dreierketten-Datei verlangen vom Basispunkt $x_0$ nur, dass $a(x_0)$ eine Einheit ist. Die Richtung maximalen Rangs ist irgendeine.
- Fable misst $\rho$ und $\delta_x$ an der *generischen* Ebene. Satz A (A1) und Satz B (B1) setzen „$\dim\mathfrak M(P_2)=m-\rho$ für generisches $P_2$“ und „$\delta=1$ generisch“ voraus. Satz C (C2) braucht $x_0\notin X'$ und begründet das mit „ein generisches $x_0$“.

**Was basispunktfrei ist.** $l=\dim\langle\Psi(X,Y)\rangle-5$ hängt nicht von $x_0$ ab, ebenso $\dim D=\dim\mathfrak M(X)$ (Lemma 2.1). $\operatorname{rk}F_x=\dim(\Psi(x_0,Y)+\Psi(x,Y))-5$ und $\delta_x$ hängen nur von der Ebene $\langle x_0,x\rangle$ ab. Bei festem $x_0$ ist $\rho(x_0)$ das Maximum über die Ebenen durch $x_0$. Das kann bei speziellem $x_0$ kleiner sein als der Wert der generischen Ebene, denn der Rang ist halbstetig. $h$ hängt von $x_0$ ab.

**Folge.** Die Ungleichungen (1), (S) und $\rho\ge3$ gelten für *jedes* zulässige $x_0$. Wendet man sie an einem speziellen $x_0$ an, beschreibt die erhaltene Profilzeile womöglich nicht die generische Ebene, und Satz A oder B wäre auf diese Zeile nicht anwendbar. Das ist kein Fehler, nur eine fehlende Festlegung. Kein Teil der Kette braucht einen speziellen Basispunkt.

**Reparatur (ein Absatz am Anfang der Fallbilanz).** „Wähle $x_0$ generisch. Die Bedingungen ‚$a(x_0)$ Einheit‘, ‚$\rho(x_0)$ gleich dem Wert der generischen Ebene‘ und ‚$x_0\notin X'$‘ sind offen und nicht leer, und $F$ ist unendlich. Dann gelten (1), (S) und Lemma 14 an $x_0$, und $\rho$, $\delta$ sind die Werte der generischen Ebene.“ Alternativ lässt sich robust unterscheiden:

- Hat *irgendeine* Richtung maximalen Rangs $\delta=0$, so ist $\dim D\ge2$ (Dreierkette).
- Sonst ist $\delta\ge1$ für alle Richtungen maximalen Rangs, und (S) an der generischen Richtung gibt $\delta_{\rm gen}=1$.

Satz C wählt seinen Basispunkt ohnehin selbst. Seine Voraussetzungen $l=6$ und $\dim D\ge1$ sind basispunktfrei, und Gl. (1) darf an jedem zulässigen $x_0\notin X'$ angewandt werden.

### 2.3 Dreierkette für n = 4, m = 5 (`chatgpt-425-dreierkette.md`)

**Urteil: trägt.** Geprüft habe ich der Reihe nach:

1. (SN) über $F$.
2. $E_y$ ist wohldefiniert und für $y\ne0$ injektiv; (S_y).
3. $\mathcal A\odot b(D)\subseteq b(Y)$. Das ist nur eine Inklusion; die Verkürzung ist bei $s=2$ leer.
4. $y_0$ hat auf $S_*$ vollen Träger. Das geht, weil $F$ unendlich ist und die Koordinatenformen auf $D$ nicht identisch verschwinden.
5. $X\to\mathcal C$ ist injektiv, über (SN) mit $y_0$.
6. $\dim(\mathcal C+M\mathcal C)\le5$, denn die Einschränkung auf $S_*$ verkleinert nur.
7. Kein Eigenvektor in $\mathcal C$, auch nicht zum Eigenwert 0.
8. Kettenlemma: Die Ränge sind höchstens 1, also $\dim\mathcal C_1\ge3$ und $\dim\mathcal C_2\ge2$.
9. $c,Mc,M^2c$ sind unabhängig. Die Spektralprojektion $P_\lambda(M)$ teilt nur durch Differenzen verschiedener Eigenwerte.
10. Quadrikenrelation (13) auf $S_*$; außerhalb von $S_*$ ist $\partial\mu_t=0$.
11. (14) mit der dualen Form $\ell$, auch in Charakteristik 2.

Gleichwertig: (13) ist eine Quadrik $q=A(\xi_0)A(\xi_2)-A(\xi_1)^2\ne0$ mit $\mu_tq(A_t)=0$ für alle $t$, und (QS) verbietet sie. Die Kette benutzt weder $l$ noch $h$ noch die Länge 31. Sie zeigt $\dim D\le1$ für *jede* Zerlegung von ⟨4,2,5⟩. Das ist mit allen Verfahren in §3b verträglich.

### 2.4 Fables Datei (`claude-425-teilsymmetrien.md`)

**Lemma 2.1 (Transporter ↔ Kerne): trägt.** Hin- und Rückrichtung sind nachgerechnet. Daraus folgt: $\dim D$ ist basispunktfrei, und $\dim\mathfrak M(P_2)=m-\rho$ für generisches $P_2$, mit $\rho$ als Wert der generischen Ebene (siehe L1).

**Lemma 2.2 (Linearität): trägt.** Die $f_i$ haben keinen gemeinsamen Faktor. Der Basisort hat dann Kodimension $\ge2$, und eine generische Gerade verfehlt ihn. Auf ihr ist $f$ der Morphismus der eingeschränkten Formen ohne gemeinsame Nullstelle, mit Grad $d$. Er stimmt auf einer dichten offenen Teilmenge mit dem linearen Isomorphismus überein, also überall, weil $\mathbb P^R$ separiert ist. Daraus folgt $d=1$. Das braucht $k$ algebraisch abgeschlossen; benutzt wird es über $\bar F$, und die lineare Abbildung $M$ liegt dann über $\bar F$. Das schadet nicht, weil Satz Z über $\bar F$ formuliert ist.

**Lemma 2.3 (Spur): trägt**, auch für proportionale Formen.

**Lemma 2.4 (Nullstellen bilinearer Abbildungen): trägt.** Der affine Segre-Kegel hat Dimension $p+q-1$. Sein Schnitt mit einem linearen Raum der Kodimension $\le N$ hat in 0 eine Komponente der Dimension $\ge p+q-1-N$. Das gilt in jeder Charakteristik.

**Satz Z: trägt.** Jede Anwendung von (SN) läuft über $\bar F$, und (SN) über $\bar F$ ist bewiesen (§2.1):

| Schritt | Anwendung von (SN) über $\bar F$ | Urteil |
|---|---|---|
| (Z0) | $\Psi(x,y')=0$ mit $x\ne0$ ⇒ $y'=0$; dann $\mu\odot a(X)=0$ ⇒ $\mu=0$, da alle $A_t\ne0$ | trägt |
| (Z1) | – (Zerlegung eindeutig, da $\vartheta\notin b(Y)$) | trägt |
| (Z2) | $a(x^*)\odot b(y_x)=0$, $x^*\ne0$ ⇒ $y_x=0$; danach $A_t=c_t\xi^*$ auf $T^*$ | trägt |
| (Z3) | – (Lemma 2.4 mit Zieldimension $m+1=k+n-2$; Ersetzen von $\vartheta$ durch $\nu\equiv\vartheta$ mod $b(Y)$ ändert $\tau$ nicht) | trägt |
| (Z4), $\xi'\parallel\xi^*$ | keine; Widerspruch zu (Z2), da $\tau(\mu'',\cdot)=0$ | trägt |
| (Z4), $\xi'\not\parallel\xi^*$ | $\Psi(x''',y'')=0$ mit $x'''\in\ker\xi'\cap\ker\xi^*\ne0$ (braucht $n\ge3$), $y''\ne0$ | trägt |
| (Z5) | über (Z4); im dritten Unterfall Trägervergleich auf $T^*$ | trägt |
| (Z6) | – (Lemma 2.4: $m\ge(k-1)+n-1=m+1$) | trägt |

Die Schärfe im Momentenmodell ist nachgerechnet, siehe §3c.

**Satz A: trägt.**

- (A1): Für generisches $P_2$ ist $\dim\mathfrak M(P_2)=2$, und $\varphi$ ist eine $2\times2$-Form mit trivialem Rechtskern, also nicht ausgeartet. $\xi\mapsto\mathfrak M(\ker\xi)$ ist auf $\mathbb P(P_2^\perp)$ für *jedes* $\xi\ne0$ eindimensional und projektiv linear.
- (A2): Die Zuordnung ist rational: $\ker\xi$ wird von den $\xi_je_i-\xi_ie_j$ aufgespannt, und der Kern einer polynomial abhängigen Matrix von generisch konstantem Rang wird durch Minoren gegeben. Die Inzidenz $\{\xi(x)=0\}\subseteq X^*\times X$ ist eine Quadrik vom Rang 8, also irreduzibel. Der Abschluss gilt daher für alle $\xi$.
- (A3): Die Injektivität benutzt $M(\xi')\in\mathfrak M(\ker\xi')$ für alle $\xi'$, und das liefert (A2).
- (A4): Lemma 2.3 und Satz Z mit $\dim\widehat{\mathfrak M}=4>3$.

Satz A benutzt außer (SN) und $A_t\ne0$ nichts von der Zerlegung.

**Satz B: trägt, mit Darstellungslücke L2 in (B2).**

- (B1): trägt. Die $2\times1$-Form ist nicht null, ihr Linkskern ist eine Gerade, also gibt es genau ein $\xi$ mit $\mathfrak M(\ker\xi)=\mathfrak M(P_2)$.
- (B2), **Lücke L2**: Der Satz „eine generische Gerade trifft [die reduzierte Fläche] in so vielen verschiedenen Punkten, wie ihr Grad angibt“ ist in Charakteristik $p$ nicht selbstverständlich und im Text nicht begründet. Die Aussage stimmt, aber sie braucht eine Begründung. Reparatur, wahlweise:
  - (a) Bertini für den glatten Ort, gültig in jeder Charakteristik (Hartshorne II.8.18, angewandt auf zwei generische Hyperebenen). Der singuläre Ort der Fläche hat Dimension $\le1$ und wird von einer generischen Geraden verfehlt.
  - (b) Ohne Gradbegriff: Zwei verschiedene zweidimensionale Komponenten trifft eine generische Gerade in verschiedenen Punkten. Bleibt eine irreduzible Fläche $V$, die keine Ebene ist, so ist die Sekantenabbildung $V\times V\dashrightarrow\operatorname{Gr}(2,4)$ dominant: Sonst lägen alle Sekanten in $V$, und $V$ wäre eine Ebene. Die Menge der Geraden mit $\ge2$ Schnittpunkten ist konstruierbar und dicht, enthält also eine offene dichte Menge.

  In beiden Fällen ist $\mathcal S_2$ eine Ebene $\Pi$. Dass $\dim\mathcal S\ge2$ ist, folgt daraus, dass generische Geraden $\mathcal S$ treffen; $\mathcal S=\mathbb P^3$ ist durch (B1) ausgeschlossen. „$\dim\mathfrak M(\ker\xi)=2$ für generisches $\xi\in\Pi$“ folgt aus (B1) über die Inzidenz (Gerade, Schnittpunkt) und Halbstetigkeit.
- (B3): trägt. $(P_2^\infty)^\perp$ ist für generisches $x_0$ eine generische Gerade von $\Pi$, und $s\le2$. $s\ge1$ folgt über einen Eigenvektor von $g$ über $\bar F$ und (SN) über $\bar F$; das braucht $x_\infty\notin\bar Fx_0$.
- (B4): trägt. Die Rangschranke „höchstens 1“ für $\mathcal B_{j-1}\to\mathcal B_{j-2}/\mathcal B_{j-1}$ folgt induktiv, denn nach dem vorigen Schritt ist $\dim\mathcal B_{j-2}/\mathcal B_{j-1}\le1$. Im Text steht das nur knapp. Fünf unabhängige Vektoren $w,\dots,g^4w$ liegen in $b(Y)$, also $b(Y)=w\odot\langle1,\dots,g^4\rangle$. Zehn Produkte vom Grad $\le8$ sind abhängig, die Quadrik $q\ne0$ verschwindet auf den aktiven $A_t$, und (QS) ist anwendbar (siehe §2.1: $q$ über $\bar F$, $\mu_D$ über $F$).
- (B5): trägt. Eine lineare Familie von Abbildungen vom Rang $\le1$ hat einen gemeinsamen Kern oder eine gemeinsame Bildgerade, über jedem Körper. Der gemeinsame Kern ist ausgeschlossen. Der Rechtskern der Paarung ist trivial, also ist sie nicht ausgeartet.
- (B6): trägt; Lemma 2.2 auf $\Pi\cong\mathbb P^2$, Injektivität wie in (A3).
- (B7): trägt. $\widehat{\mathfrak M}=M(x_\infty^\perp)\oplus F\mu_D$ hat Dimension 4, weil $\bar M$ injektiv ist. Die Inzidenz $\{(\xi,x)\in x_\infty^\perp\times X:\xi(x)=0\}$ ist eine Quadrik vom Rang 6, also irreduzibel. Lemma 2.3 mit $V'=x_\infty^\perp$, dann Satz Z.

**Satz C: trägt.**

- (C1): Der Isomorphismus $\operatorname{Sym}^2X\to\mathfrak Q$ ist gleichwertig mit (QS) für $\mu$; $\dim\mathfrak Q=10$.
- (C2): $l=6$ gibt $\dim P=11=\dim\ker W$, also $P=\ker W$ und $\dim X'=3$. $X'$ ist basispunktfrei, denn $\mu$ ist bis auf einen Skalar eindeutig, $EX$ ebenfalls, und $y'$ zählt nur modulo $EX$.
- (C3): Aus $x_0\notin X'$ folgen $J=\mu\odot a(x_0)\odot a(X)\oplus Fa(x_0)\odot\beta$ und $\ker W=\mathfrak Q\oplus Fa(x_0)\odot\beta$. Damit ist $Q\cong\operatorname{Sym}^2X/(x_0X)\cong\operatorname{Sym}^2(X/Fx_0)$ in jeder Charakteristik, mit $F_i(Ex)=\bar x_i\bar x$ und $F_i(y')=\bar q_i$. Das trägt.
- (C4): Der Koszul-Komplex zur regulären Folge $\bar x_1,\bar x_2,\bar x_3$ ist exakt, in Grad 3 ist das $1\to9\to18\to10$. Also hat die Abbildung Rang 8, der Kokern ist $\operatorname{Sym}^3$, und $h=8+\dim\langle M_{12},M_{13},M_{23}\rangle$. Das trägt; die Richtung $Ex_0\in D$ ist darin enthalten ($w$ mit Komponente in $x_0$ fällt weg).
- (C5): Laplace-Identität; im Polynomring ohne Nullteiler ist Rang 1 unmöglich, also $h\in\{8,10,11\}$. Trägt.
- (C6): $h\le l+3=9$ gibt $h=8$, dann $\bar x_i\mid\bar q_i$ (faktoriell), also $\bar q_i=\bar x_i\bar v$ und $y'-Ev\in D\setminus F\,Ex_0$. Das widerspricht der Dreierkette. Trägt.

Der Basispunkt ist so zu wählen, dass $x_0\notin X'$; das fällt unter L1. In §3c nachgerechnet.

### 2.5 Fallbilanz

**Urteil: trägt, mit der Festlegung aus L1.** Das ergibt die folgende Zuordnung:

| Zweig (generischer Basispunkt) | Ausschluss | Urteil |
|---|---|---|
| ρ = 3, δ = 0 (5-1, 5-2, 5-3, 5-4a, 5-5, 5-6a) ⇒ dim D = 2 | Dreierkette | trägt |
| ρ = 3, δ = 1, dim D = 0 (5-4b, 5-6b) | Satz A | trägt |
| ρ = 3, δ = 1, dim D = 1 (5-4b, 5-6b) | Satz B; bei 5-6b ($l=6$) auch Satz C | trägt (B mit L2) |
| ρ = 4 (5-7) ⇒ l = 6, δ = 0, dim D = 1 | Satz C | trägt |
| ρ = 5 | durch (1) und (S) unmöglich | trägt |
| Länge ≤ 30 | Yang Satz 2 | gegeben |

Weitere Lücken habe ich nicht gefunden. Die linearen Modelle A und B der Sternprofildatei (§4) habe ich nachgerechnet. Sie realisieren tatsächlich $(3,5,8,1)$ und $(3,6,9,1)$ mit $\dim D\in\{0,1\}$, sind aber, wie die Datei selbst sagt, keine Scheiben von Verfahren. Für die Kette spielen sie keine Rolle.

## 3. Rechenproben (Teil 3)

### 3a) Das 32er-Verfahren und sein Körperbereich

**Abruf.** arXiv:2506.13131 und `leapsinbounds.org` / `aiproofs.org` habe ich nicht benutzt; die beiden Seiten stehen nicht auf der Netzfreigabe dieser Sitzung. Stattdessen habe ich den FMM-Katalog der Universität Lille benutzt (`https://fmm.univ-lille.fr/2x4x5_tensor.mpl.bz2`, freigegeben). Er nennt als Quelle Novikov u. a. (AlphaEvolve, arXiv:2506.13131). Die Datei hat SHA-256 `f9cb044f…1707c3` (vollständig in `check_32.out`).

**Ergebnis** (`check_32.py`):

- Format ⟨2,4,5⟩ mit 32 Produkten. Die exakte Brent-Prüfung über $\mathbb Q$ mit allen $8\cdot20\cdot10$ Koeffizientengleichungen ergibt keinen Defekt.
- Nach dem Formatwechsel zu ⟨4,2,5⟩ ($X=A^T$, $Y=C^T$, $Z=B^T$, $C_t=$ transponiertes $b_t$): ebenfalls kein Defekt.
- Koeffizienten: $\{0,\pm\tfrac12,\pm1,\pm2\}$, kgV der Nenner 2.
- **Körperbereich:** Die Identität gilt über $\mathbb Z[1/2]$, also über jedem Körper der Charakteristik $\ne2$. Modulo 3, 5, 7, 11 und 13 nachgerechnet: kein Defekt.
- **Charakteristik 2:** In der vorliegenden Form ist das Verfahren nicht definiert. In 28 der 32 Terme ist der 2-adische Gesamtgehalt $v_2(a)+v_2(b)+v_2(c)$ negativ, Umskalieren einzelner Terme hilft also nicht. Ob ein äquivalentes Verfahren über $\mathbb F_2$ existiert, habe ich nicht untersucht.
- **Folgerung, unter dem Vorbehalt der Kette:** $R_K(\langle4,2,5\rangle)=32$ für $\operatorname{char}K\ne2$. Für $\operatorname{char}K=2$ bleibt $32\le R_K\le34$: Die ganzzahligen Verfahren mit 34 Produkten aus §3b gelten über jedem Körper. Ein Hopcroft–Kerr-Verfahren mit 33 Produkten liegt im Katalog nicht als Datei vor und ist hier nicht geprüft.

### 3b) Positivkontrolle an echten Verfahren

Gerechnet wird exakt modulo $p=2^{31}-1$ an je zwei zufälligen Stellen $z$, mit zufälligem Basispunkt und zufälliger Basis. (SN) über $\bar F$ prüfe ich kombinatorisch: Es gibt kein $S$ mit $\operatorname{rk}A_S<4$ und $\operatorname{rk}B_{S^c}<5$, getestet an allen von den $A_t$ aufgespannten Hyperebenen. Die Verfahren sind:

- der 32er;
- das klassische Verfahren mit 40 Produkten;
- direkte Summen ganzzahliger Hopcroft–Kerr-Stücke aus dem Katalog:
  - 34 = ⟨4,2,2⟩(14) + ⟨4,2,3⟩(20);
  - 34b = ⟨4,2,1⟩(8) + ⟨4,2,4⟩(26);
  - 36 = ⟨2,2,5⟩(18) + ⟨2,2,5⟩(18).

Alle bestehen die exakte Brent-Prüfung.

| Verfahren | r | ρ | l | h | δ | dim N | dim D | dim Q | (1) | L11 | L14 | (S) | (K) | (8) | (SN) über $\bar F$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|---|
| 32 (AlphaEvolve) | 32 | 5 | 7 | 13 | 0 | 0 | 0 | 7 | ja, scharf ($h=l+6$) | ja | ja | ja | – | ja | ja (344 Ebenen) |
| 40 klassisch | 40 | 5 | 15 | 15 | 0 | 0 | 0 | 15 | ja | ja | ja | ja | – | ja | ja |
| 34 | 34 | 5 | 9 | 14 | 0 | 0 | 0 | 9 | ja | ja | ja | ja | – | ja | ja |
| 34b | 34 | 4 | 9 | 11 | 0 | 1 | 1 | 9 | ja | ja | ja | ja | ja | ja | ja |
| 36 | 36 | 5 | 11 | 15 | 0 | 0 | 0 | 11 | ja | ja | ja | ja | – | ja | ja |

An beiden Stellen $z$ kommen dieselben Werte heraus. Das Profil des 32ers, $(\rho,l,h)=(5,7,13)$ mit $D=0$, stimmt mit Fables Rechenkontrolle 3 überein.

**(R) und (QS) bei 34b** ($\dim D=1$): Für $y\in D(z)$ als rationale Funktion habe ich $\partial\mu$ exakt über dualen Zahlen $\mathbb F_p[\varepsilon]/(\varepsilon^2)$ berechnet. (R) gilt auf allen 16 Basispaaren, $\operatorname{rk}E=4$ und $\dim\mu\odot\operatorname{Sym}^2(a)=10$; es gibt also keine Quadrik durch die aktiven Punkte, wie (QS) verlangt. Kein Verfahren hat $\dim D\ge2$, wie es die Dreierkette für jede Länge verlangt. Keines hat das Profil $\rho=3$, $\delta=1$ der Sätze A und B; diese beiden Sätze lassen sich an echten Daten also weder stützen noch erschüttern. Das deckt sich mit Fables Befund.

### 3c) Satz C und Satz Z

**Koszul-Rang** (`koszul_c.py`, unabhängig von Fables Anhang: Stapelverfahren in numpy, eigene Indizierung, mit $D$-Richtung, Domäne 15, Ziel 18):

- GF(2), alle $2^{18}$ Wahlen von $(\bar q_1,\bar q_2,\bar q_3)$: Rang 8 in 8 Fällen, 10 in 3528, 11 in 258608. Das stimmt mit Fables Zahlen überein.
- GF(3), erschöpfend mit $\bar q_3=0$ ($3^{12}$ Fälle): nur die Ränge 8, 10 und 11.
- GF(3), GF(5), GF(7), GF(101): je 40000 Zufallswahlen bei drei Dichten, dazu je 40000 Wahlen nahe dem Ort $\bar q_i=\bar x_i\bar v$ (über GF(3), GF(5), GF(7)). Es kommen nur die Ränge 8, 10 und 11 vor.
- In allen Proben gilt $h=8+\operatorname{rk}\langle M_{12},M_{13},M_{23}\rangle$. Für $p\le7$ gilt Rang 8 genau dann, wenn $\bar q_i=\bar x_i\bar v$; das ist mit Durchprobieren aller $\bar v$ geprüft.

Rang 9 trat nie auf.

**Satz Z** (`satz_z.py`): Für festes $\vartheta$ ist der größte zulässige Raum der lineare Raum $T(\vartheta)=\{\mu:\mu\odot a(e_i)\in b(Y)+F\vartheta\ \forall i\}$. Ich durchlaufe *alle* Klassen $\vartheta\in\mathbb F_p^r/b(Y)$ bis auf Skalare. $\dim T(\vartheta)$ ändert sich bei Körpererweiterung nicht, also ist jedes rationale $\vartheta$ ein echter Test. Modelle: Momentenkurven und Zufallskonfigurationen mit (SN) über dem Abschluss, kombinatorisch geprüft, sowie Mischformen. Satz Z benutzt von der Zerlegung nur (SN) und $A_t\ne0$; diese Modelle sind also zulässig.

| Modell | (n, m, r, p) | max dim $T(\vartheta)$, $\vartheta\in b(Y)$ [Schranke $m-n+1$] | max dim $T(\vartheta)$ [Schranke $m-n+2$] |
|---|---|---|---|
| Momentenkurve | (4,5,8,11), (4,5,9,11), (4,5,9,13), (4,5,10,11) | 2 [2] | 3 [3] |
| Momentenkurve | (3,4,7,7) | 2 [2] | 3 [3] |
| Momentenkurve | (3,5,8,11), (4,6,10,11) | 3 [3] | 4 [4] |
| Zufall mit (SN), 4 Proben | (4,5,9,11) | 0 [2] | 1 [3] |
| Zufall mit (SN), 4 Proben | (3,4,7,11) | 0 [2] | 1 bzw. 2 [3] |
| Momenten-A, Zufalls-B, 3 Proben | (4,5,9,11) | 0 [2] | 1 [3] |
| Zufalls-A, Momenten-B, 3 Proben | (4,5,9,11) | 0 [2] | 1 [3] |

In keinem Modell mit (SN) wird eine der beiden Schranken überschritten. Im Momentenmodell werden beide genau erreicht; das ist Fables Schärfeaussage. Für $(4,5,8,13)$ fand die Zufallssuche in 4000 Versuchen keine Konfiguration mit (SN), daher gibt es dort keine Probe. Die Stichproben sind nur eine Plausibilitätskontrolle: Zufallskonfigurationen liegen weit unter der Schranke, und die extremen Fälle, die Satz Z ausschließt, sind gerade die strukturierten.

## 4. Gesamturteil

**Profilliste:** Sie stimmt. Die 9 Profile und die Kerndimensionen der Sternprofildatei sind genau die, die (1), (S), Lemma 14 und die Dimensionsschranken zulassen. Kein Befund.

**Ausschlüsse:** Die Dreierkette ($\dim D\ge2$), Satz Z, Satz A, Satz B und Satz C tragen nach meiner Gegenlesung. Einen Fehler mit Gegenbeispiel habe ich nicht gefunden. Es bleiben zwei Lücken:

- **L1 (Darstellung, alle Dateien):** Die Festlegung „$x_0$ generisch“ fehlt in der Sternprofil- und der Dreierketten-Datei. Sie wird aber gebraucht, damit $\rho$ und $\delta$ der Profiltabelle die Werte der generischen Ebene sind, auf die Satz A und B sich beziehen, und damit $x_0\notin X'$ in Satz C gilt. Reparatur: ein Absatz, siehe §2.2. Er geht, weil (1), (S) und Lemma 14 für jedes zulässige $x_0$ gelten.
- **L2 (Darstellung, Satz B (B2)):** Die Transversalität einer generischen Geraden mit einer reduzierten Fläche in Charakteristik $p$ ist nicht begründet. Reparatur: Bertini für den glatten Ort (gilt in jeder Charakteristik) oder das Sekantenargument, siehe §2.4.

**Rechenproben:** Alles passt. Am 32er gelten (1) (scharf), (S), (SN) und (8); an einem Verfahren mit $\dim D=1$ gelten (R) und (QS). Kein Verfahren hat $\dim D\ge2$. Der Koszul-Rang nimmt nur die Werte 8, 10 und 11 an. Satz Z wird in den Stichproben nicht verletzt, und im Momentenmodell wird seine Schranke erreicht.

**Zur Kette insgesamt:** Mit den Reparaturen L1 und L2 schließt die Kette nach meiner Gegenlesung jede Zerlegung der Länge 31 von ⟨4,2,5⟩ über jedem Körper aus. Zusammen mit Yangs Satz 2 ergäbe das $R_K(\langle4,2,5\rangle)\ge32$ für jeden Körper $K$. Mit dem 32er-Verfahren folgt Gleichheit für $\operatorname{char}K\ne2$; für $\operatorname{char}K=2$ ist $32\le R_K\le34$ belegt. Das ist eine Gegenlesung durch ein Modell ohne Status, keine Prüfung nach dem Protokoll. Formalisiert ist nichts außer Yangs Satz 2. Die schwierigsten Stellen für eine weitere unabhängige Prüfung sind meiner Einschätzung nach Lemma 2.2 und seine Anwendung in (A2)/(B6), (B2) mit L2 und (C3).
