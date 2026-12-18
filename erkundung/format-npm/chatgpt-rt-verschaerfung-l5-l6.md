Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Auf dem Restprofil von L5 ist die Länge \((n+3)m+n-1\) unmöglich. Somit gilt dort \(R_K(\langle n,3,m\rangle)\ge(n+3)m+n\) über jedem Körper. | hergeleitet: linearer Prosabeweis relativ zu den angegebenen Eingängen | Unabhängige Gegenlesung der neuen Verschärfung. |
| Derselbe Beweis schließt das Restprofil von L6 aus, ohne den quadratischen Preis zu verwenden. | hergeleitet: derselbe lineare Beweis für \(a=p-1\ge3\) | Die Aussage für ganz L6 setzt voraus, dass die übernommene Reduktion aus Opus §3 dort alle Profile erfasst. |
| Die stärkere Blockschranke lautet \(a k_\nu\le d_\nu\) bei \(\rho=d<am\) und \(d_\nu\le d\). Für L5/L6 folgt \(\psi\le\lfloor j/a\rfloor\). | hergeleitet: zusätzliche unabhängige Koordinatennullen, dann Blocksumme | Kein Ausschluss von \(\langle3,3,15\rangle\) aus dieser Bilanz. |

# Verschärfung von (RT)/(RI): linearer Ausschluss von L5 und L6

**hergeleitet.** Autor: OpenAI ChatGPT. Lesestand: [main bei 1278bf14c2327ddaa2ca90cff3fba4947153a573](https://github.com/Justus42/matmul-rank-n2m/tree/1278bf14c2327ddaa2ca90cff3fba4947153a573). Kein Lean, keine Änderung am Repo. Es handelt sich um einen zweiten Weg zum bekannten Prosaausschluss des Schwellenrands, nicht um eine neue Rangschranke.

## Eingänge und Notation

**übernommen (Quelle).** [Opus, Lückenkarte §1 und analytische Reduktion §3](https://github.com/Justus42/matmul-rank-n2m/blob/1278bf14c2327ddaa2ca90cff3fba4947153a573/erkundung/format-npm/opus-plus-zwei-ueberall.md): L5 ist \(n\ge7,\ p=3,\ n\le m<m_0(n,3)\); L6 ist \(n\ge7,\ 4\le p\le\lfloor(n-1)/2\rfloor+1,\ n\le m<m_0(n,p)\). Die Schwellen \(m_0\) stehen in §1. Setze \(d=n-1,\ a=p-1\). Bei der hypothetischen Länge \(r=(n+p)m+d\) ist der verbliebene Fall \((u,q,l,s)=(0,0,d,0)\), insbesondere \(\rho=l=d\). Die kürzeren Längen schließt nach Opus bereits S1 aus. Im Restprofil gilt \(\delta\ge a\), wobei \(\delta\) die Dimension des gemeinsamen Zielraums der Rückkehrfehler ist. Die Reduktion selbst wird hier nicht neu bewiesen.

**übernommen (Quelle).** [Fable §§1, 2.2 und 5.1–5.3](https://github.com/Justus42/matmul-rank-n2m/blob/1278bf14c2327ddaa2ca90cff3fba4947153a573/erkundung/format-npm/fable-critical-pairs.md) und [S1 §§3, 4.3](https://github.com/Justus42/matmul-rank-n2m/blob/1278bf14c2327ddaa2ca90cff3fba4947153a573/erkundung/format-npm/chatgpt-stapleton-plus-eins.md): Über \(F=K(z_1,\ldots,z_a)\) sind \(X=F^n,\ Y=F^m\) und \(U=T\otimes Y\) mit \(\dim T=a\). Der rechte Koordinatenraum \(B=B(U)\) hat Dimension \(b=am\), weil die rechte Auswertung injektiv ist. Die normalisierte linke Auswertung \(x\mapsto q_x\) ist linear, \(P=\mathcal A B\), \(l=\dim(P/B)\), und \(\rho=\max_{x\ne0}\operatorname{rk}F_x\) für \(F_x(\eta)=q_x B_\eta\bmod B\). Für eine Koordinatenmenge \(I\) seien \(r_I=\dim\operatorname{pr}_I B\) und \(k(I)\) die Dimension des rechten Trägers aller konstanten Ausgabeformen mit Träger in \(I\). Rechter Träger bedeutet den Spann der Kontraktionen auf \(Y\). Fables (RT) liefert \(a k(I)\le r_I\) für ein \(I\), auf dem ein \(q_x\) mit \(x\ne0\) verschwindet, und dann \(r_I\le\operatorname{rk}F_x\le\rho\). Dabei nutzt die erste Schranke Brent, die zweite die starke Normalisierung (SN).

**übernommen (Quelle).** In Fables Notation ist \(G=\mathcal A D^\vee\) mit \(j=\dim G=m+w\) und \(\Delta=j-\dim D^\vee\). Die nichtleeren Stabilisatorblöcke sind \(I_\nu\), \(G_\nu=G\cap F^{I_\nu}\ne0\), \(j_\nu=\dim G_\nu\), \(d_\nu=\dim(\mathcal A|_{I_\nu})\). Es gelten \(G=\bigoplus_\nu G_\nu\) und \(\sum_\nu(d_\nu-1)\le\Delta\) nach (BLOCK). Unter der normalisierten Ausgabe-Dualabbildung entspricht \(G\) dem Raum \(R\); jeder Blockteil \(R_\nu\) besteht aus Ausgabeformen mit Träger in \(I_\nu\). Sei \(\psi\) die Dimension des rechten Trägers von \(R\). Fables (RI) lautet
\[
B_*=l-aw\ \ge\ a(m-\psi)+\min\{d,a(m-\psi)\}.
\]
Der Beweis benutzt S1 (5), also die Einbettung des Dualraums mit allen \(a\) Kanälen in den Zeilenraum der Produktabbildung, und (SN).

**hergeleitet.** Im Restprofil gilt \(b=am>d=\rho=l\). Aus dem Sternbudget S1 (2), \(h\ge d(d-1)+\delta\), und S1 (4), \(j\ge m-d^2+h\), folgt \(j\ge m-d+\delta\ge1+\delta>0\). [S2 §2.3, (G+)](https://github.com/Justus42/matmul-rank-n2m/blob/1278bf14c2327ddaa2ca90cff3fba4947153a573/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md) gilt hier: \(2\le a\le d,\ m\ge d+1,\ l=d<ad\). Es gibt \(l\ge d+a+w-1\), mithin \(w\le1-a\le-1\). Schließlich ist nach S1 (4) bzw. [der Definition von \(\sigma_w\) in (K-DG)](https://github.com/Justus42/matmul-rank-n2m/blob/1278bf14c2327ddaa2ca90cff3fba4947153a573/erkundung/format-npm/antigravity-stapleton-potential.md) \(\Delta\le\sigma_w=w-h+d^2\le w+d-\delta<d\). Insbesondere sind \(j>0,\ w\le-1,\ \Delta\le d-1\) im ganzen reduzierten Fall belegt.

## 1. Freie Nullbedingungen: verstärktes (RT)

**hergeleitet.** Sei \(I\) eine beliebige Koordinatenmenge, für die die linke Auswertung \(x\mapsto q_x|_I\) den Rang \(c\le d\) hat. Setze \(t=\min(d-c,b-r_I)\). Die Einschränkungen aller Koordinatenfunktionale auf \(B\) spannen \(B^*\). Daher gibt es \(t\) Koordinaten außerhalb von \(I\), deren Funktionale auf \(B\) modulo dem Spann der Funktionale aus \(I\) unabhängig sind. Fügt man sie zu \(I\) hinzu, entsteht \(I'\) mit \(r_{I'}=r_I+t\). Links erhöhen die neuen Koordinaten den Rang um höchstens \(t\); also ist der Rang auf \(I'\) höchstens \(c+t\le d<n\). Es gibt folglich ein \(x\ne0\) mit \(q_x|_{I'}=0\). (RT), §5.1, liefert
\[
\rho\ \ge\ \operatorname{rk}F_x\ \ge\ r_{I'}=\min\{b,r_I+d-c\}.
\]
Bei \(b>\rho\) kann das Minimum nicht \(b\) sein. Damit ist \(r_I\le\rho-d+c\); aus (RT) für \(I\) folgt \(a k(I)\le r_I\) (ein passendes \(x\) ist dasselbe wie für \(I'\)). Für \(I=I_\nu\) ist \(c=d_\nu\); unter \(\rho=d<b=am\) erhält man daher für \(d_\nu\le d\)
\[
\boxed{a k_\nu\le d_\nu,\qquad k_\nu:=k(I_\nu).}
\]
Die zusätzlichen Koordinaten werden nach Unabhängigkeit auf \(B\) gewählt. Links ist für sie nur die obere Rangschranke nötig, keine Unabhängigkeit.

## 2. Blocksumme: \(\psi\le\lfloor j/a\rfloor\)

**hergeleitet.** Wäre \(d_\nu=n=d+1\), so würde dieser eine Block nach (BLOCK) mindestens \(d_\nu-1=d\) zum Gesamtbudget \(\Delta\) beitragen. Das widerspricht \(\Delta\le d-1\). Damit ist Schritt 1 auf jeden Block anwendbar, auch wenn \(D^\vee\) nicht konstant ist.

**hergeleitet.** Für jeden Block gibt es \(v\in D^\vee\), dessen Einschränkung auf \(I_\nu\) keine Nullkoordinate hat: Per Definition ist \(G\) auf jeder Koordinate des Blocks aktiv. Da \(G=\mathcal A D^\vee\), kann auf keiner dieser Koordinaten ganz \(D^\vee\) null sein. Über dem unendlichen Funktionenkörper \(F\) lässt sich die endliche Vereinigung der entsprechenden echten Koordinatenhyperebenen in \(D^\vee\) vermeiden. Der Stabilisatorprojektor auf \(I_\nu\) schickt \(q_x v\in G\) nach \(G_\nu\); die dortigen Vektoren sind \((q_x|_{I_\nu})(v|_{I_\nu})\). Weil die Multiplikation mit \(v|_{I_\nu}\) invertierbar ist, spannen sie einen \(d_\nu\)-dimensionalen Raum in \(G_\nu\). Also \(j_\nu\ge d_\nu\). Das braucht weder MDS noch die Annahme \(\Delta=0\).

**hergeleitet.** Die Ausgabe-Normalisierung multipliziert die Auswertungen der Formen mit einer invertierbaren Diagonale und ändert daher ihre Träger nicht. Der rechte Träger von \(R_\nu\) liegt somit im skalarerweiterten rechten Träger der konstanten Ausgabeformen auf \(I_\nu\): Die Bedingungen für Träger in \(I_\nu\) sind lineare Gleichungen über \(K\), und das Bild der Kontraktionen wächst unter Skalarerweiterung nur durch dieselbe Erweiterung. Da \(R\) die Summe seiner Blockteile ist,
\[
a\psi\le a\sum_\nu k_\nu\le\sum_\nu d_\nu
\le\sum_\nu j_\nu=j .
\]
Alle Dimensionen sind ganze Zahlen, also \(\psi\le\lfloor j/a\rfloor\).

## 3. Ganzzahliger Widerspruch

**hergeleitet.** Setze \(b'=a(m-\psi)\). Wegen \(a\ge2,\ m\ge d+1,\ w\le-1\) liefert die vorige Schranke
\[
b'\ \ge\ a\bigl(m-\lfloor j/a\rfloor\bigr)
\ \ge\ am-j=(a-1)m-w\ \ge\ d+2.
\]
Also ist der Minimumterm in (RI) genau \(d\). Mit \(l=d\) folgt
\[
d-aw=B_*\ \ge\ b'+d\ \ge\ am-j+d.
\]
Nach Abziehen von \(d\) und Einsetzen von \(j=m+w\) ist \(-aw\ge(a-1)m-w\), also \((a-1)(m+w)\le0\). Da \(a-1\) eine positive ganze Zahl ist, folgt \(j\le0\), im Widerspruch zu \(j\ge 1+\delta\). Keine Rundung kann den Widerspruch abschwächen: Er tritt bereits bei der schwächeren Schranke \(a\psi\le j\) ein. Der Ausschluss verwendet weder (Q) noch eine Ableitung oder einen quadratischen Preis.

## Reichweite

**hergeleitet.** Für L5 schließt die Rechnung das von Opus §3 reduzierte Profil für den ganzen in §1 genannten Bereich aus. Für L6 läuft die Rechnung für jedes \(a\ge3\) unverändert, sobald die hypothetische Zerlegung in das von Opus §3 genannte Profil mit \(\rho=l=d\) fällt. **Der Satz für ganz L6 bleibt relativ zur Vollständigkeit dieser L6-Reduktion.** Insbesondere ist hier nur das letzte Glied linear ersetzt; die Reduktion und alle ihre Eingänge werden nicht durch diesen Bericht neu bewiesen.

**übernommen (Quelle).** Bei \(\langle3,3,15\rangle\) beschreibt [Fable §6](https://github.com/Justus42/matmul-rank-n2m/blob/1278bf14c2327ddaa2ca90cff3fba4947153a573/erkundung/format-npm/fable-critical-pairs.md#6-333m-unter-16) beide noch diskutierten Ränder mit \(d=2,\ l=17\), nicht \(l=d\). Außerdem steht die kleine Rückkehrschranke \(\rho=d\) dort nicht zur Verfügung. Selbst wenn \(b>\rho\) ist, ergibt Schritt 1 im Allgemeinen nur \(a k_\nu\le d_\nu+(\rho-d)\), nicht \(a k_\nu\le d_\nu\). Zudem geht \(l\ne d\) direkt in \(B_*=l-aw\) ein; die Schlussrechnung kürzt sich dort nicht zu \(j\le0\).

**offen.** Bitte insbesondere die Erweiterung \(I\subseteq I'\) und den Übergang von Blockträgern zu \(\psi\) gegenlesen. Kein neuer Kleinformatfall und kein Statuswechsel.

