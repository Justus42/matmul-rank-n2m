Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Bei Länge \(7m+4\) und bei Länge \(8m+5\) bleibt je ein Zahlenprofil für jedes \(m\ge11\) mit (RT)/(RI) und der RT-Verschärfung verträglich. | hergeleitet: S1-, Block- und Kanalbilanzen mit expliziten Zeugen | Das gemeinsame Auftreten in einem echten Brent-Verfahren ist nicht gezeigt. |
| Neu möglich ist ein einziger Block mit voller linker Dimension \(n\), \(\Delta=n-1\) und rechtem Gesamtträger \(\psi=m\). Dann fordert (RI) nur \(B_*\ge0\). | hergeleitet: Block-/Konduktormodell, kein Tensorverfahren | Den vollen Block ausschließen oder seinen rechten Träger mit einer zusätzlichen Brent-Bedingung beschränken. |
| Die erlaubte Reserve wächst höchstens linear im Längenaufschlag. Der bislang erzwingbare lineare Mindestpreis in \(m\) verschwindet aber schon bei +1. | hergeleitet für die geprüfte Filterkette | Keine Aussage gegen eine bessere Steigung mit zusätzlichen Werkzeugen. |

# M1: Wo der RT/RI-Filter bei „plus drei“ stehen bleibt

**übernommen (Quelle).** Lesestand: [main, 003bef5f72056831e94b6997fe5e2e32d223c33a](https://github.com/Justus42/matmul-rank-n2m/commit/003bef5f72056831e94b6997fe5e2e32d223c33a). [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/moonshots/auftrag-chatgpt-m1-plus-drei.md), [S1 §§3–5](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/format-npm/chatgpt-stapleton-plus-eins.md), [S2 §§1–3, 5](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/format-npm/chatgpt-stapleton-plus-zwei.md), [(KZ)](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/format-npm/fable-delta-positiv.md), [Opus' Restlisten und Kanaltest](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/format-npm/opus-ch-luecken.md), [Fable §§2, 5](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/format-npm/fable-critical-pairs.md), [RT-Verschärfung](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/format-npm/chatgpt-rt-verschaerfung-l5-l6.md), [Neon, Punkt 1](https://github.com/Justus42/matmul-rank-n2m/blob/003bef5f72056831e94b6997fe5e2e32d223c33a/erkundung/format-npm/antigravity-gegenlesung-buendel-1218.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Die beiden untenstehenden Zeugen reichen für die Abbruchregel. Kein Lean, keine Vollabzählung, keine Repo-Änderung.

## 1. Was sich an der Länge ändert

**hergeleitet.** Schreibe \(r=(n+p)m+e\), \(d=n-1,\ a=p-1=2\), \(w=j-m\). Statt \(e=d\) ist jetzt \(e=d+1\). (S1 2) bleibt unverändert: \(h\ge(d-1)\rho+\delta+(d-2)q/2\), bei \(d=3\) schärfer \(h\ge2\rho+\delta+t\) mit \(q\le2t\). Die Untergrenze für den Dualrang in (S1 4) lautet \(j\ge\dim D^\vee\ge m-de+h\); sie sinkt also um \(d\). Der richtig fortgeschriebene Schlupf ist \(\sigma_w=w-h+de\), und \(\Delta\le\sigma_w\). Außerdem steigt die Obergrenze \(l\le m+e\) um eins.

**hergeleitet.** (S1 5) bleibt \(R^{\oplus2}\subseteq\operatorname{row}M\), also \(B_*=l-2w\). Das Masterbudget \(2h-l\le 2de\) wächst um \(2d\). In (S1 12) steht damit \((2d-3)\rho+2\delta+(d-3)q\le2de\), statt rechter Seite \(2d^2\) nun \(2d^2+2d\). (KZ) und (BLOCK) ändern ihre Form nicht: \(2d-\rho\le\iota\le B_*\), \(0\le\kappa_{\rm KZ}\le d\iota\), und \(\sum_\nu(d_\nu-1)\le\Delta\). Nur der zulässige \(\Delta\)-Spielraum ist größer. Die alten Restlisten dürfen daher nicht unverändert weitergefiltert werden.

## 2. Zwei stabile Zeugen

| Format / Länge | \((\rho,\delta,q,l,k,h,w)\) | \((\sigma_w,\Delta,B_*,j)\) | Bereich / Belegart |
|---|---|---|---|
| \(\langle4,3,m\rangle,\ 7m+4\) | \((3,2,4,7,7,10,1)\) | \((3,3,5,m+1)\) | \(m\ge11\), hergeleitet |
| \(\langle5,3,m\rangle,\ 8m+5\) | \((4,2,2,6,8,16,0)\) | \((4,4,6,m)\) | \(m\ge11\), hergeleitet |

**hergeleitet.** Im ersten Profil ist \(t=2,\ h=6+2+2=10\) und \(j-\Delta=m-2=m-12+10\). Im zweiten ist als Schur-Zahl \(t=1\) zulässig (\(2\le3t\)); \(h=12+2+2=16\) und \(j-\Delta=m-4=m-20+16\). Beide erfüllen S1 (1): \(\rho\le k\le\rho+(d-1)\delta\), \(\delta\le(d-1)(k-\rho)\). Es gelten \(2h-l=13,26\le24,40\) sowie (S1 12) mit linken Seiten \(13,26\). Der Segre-Test (7) verlangt \(w+B_*\ge d+1\); tatsächlich \(6\ge4,\ 6\ge5\). \(k\ge2d-1\) und \(k+l\ge\binom{n+1}{2}-1\) ergeben \(7\ge5,\ 8\ge7\) und \(14\ge9,\ 14\ge14\). In (DG) genügt es, \(v=1,2\) zu prüfen (für \(v\ge3\) ist der Zuschlag nichtpositiv); verlangt werden höchstens fünf in beiden Formaten. (K-DG) in seiner anwendbaren Form mit \(\Delta<d\) erzwingt hier nichts. Die S1-§7-Gleichheitsfälle \(k=2d-1\) treten nicht ein.

**hergeleitet.** Auch die Zusatztests des Opus-Budgets liefern keinen Widerspruch. In (HK+)/(P-sub)/(Q-inner) setze \(s=2m-k,\ x=s-d_0=k,\ p_*=k\). Die Obergrenze für \(x\) aus (HK+) ist im ersten Fall \(\min(7-2+\min(8,6),21-10)=11\), im zweiten \(8-1+\min(12,12)=19\). Damit gelten \(2d-1\le x\), \(p_*\le d x\) und \(\binom{n+1}{2}-1\le x+p_*\); \(d_0=2m-2k\) ist für \(m\ge11\) mindestens zwei. Damit ist der Nachweis ganzzahlig, ohne eine Liste einzelner Breiten.

**hergeleitet.** In beiden Profilen setze \(\dim P^1=\dim P^2=m+5\) und \(\rho_1=\rho_2=d\). Die Überlappung \(\iota=10-l\) ist \(3,4\), genau \(d\); sie liegt unter \(B_*=5,6\), und \(\rho=2d-\iota=d\) ist mit (KZ) verträglich. Die Obergrenze \(j+B_*\) für \(\dim P^i\) ist in beiden Fällen \(m+6\). Wähle im ersten Profil \(s^1=s^2=m-5\), im zweiten \(s^1=s^2=m-9\). Beide Kanalwerte sind für \(m\ge11\) mindestens zwei und erfüllen (KZ-Q): \(s^i\le m-2d+1\) und \(s^i\le m+5-\binom{n+1}{2}+1\). Die Differenz \(s-s^1-s^2=3,10\) ist höchstens \(d\iota=9,16\). Anders als bei Neons altem \(u=3\)-Rand ist \(B_*\ne0\); die Kanäle müssen sich daher nicht zerlegen oder isomorph sein. Tatsächlich haben beide neuen Zeugen sogar \(u=\rho-d=0\): **Die neue Engstelle ist nicht hoher Rückkehrrang, sondern der volle Block.**

## 3. Warum sogar die RT-Verschärfung den vollen Block nicht sieht

**hergeleitet.** Das Blockbudget erlaubt in beiden Fällen genau die Wahl „ein Block \(I\) mit \(d_I=d+1=n\), \(j_I=j\)“. Dieser Block braucht \(\Delta=d\), im alten Zahlenrahmen der zugrunde liegenden Zeugen war dieser Schlupf nicht verfügbar. Auf \(I\) gibt es dann keinen nichtnulligen \(x\) mit \(q_x|_I=0\). Fables Versuch, auf kleinere Teilmengen von \(I\) auszuweichen, müsste dort tatsächlich Ausgabeformen mit kleinerem Träger finden. Der Dimensionswert \(j_I\ge n\) erzwingt solche Formen nicht. Das folgende Modell präzisiert diese Grenze auch für die Fassung von (RT) für **beliebige** Koordinatenmengen.

**hergeleitet.** Arbeite über einem unendlichen Körper und wähle \(r\) verschiedene Auswertungspunkte, deren \(n\)-te Potenzen ebenfalls verschieden sind. Setze \(\mathcal A=\langle1,z,\dots,z^{n-1}\rangle\) als Auswertungsraum. Auf \(I\) der Länge \(j+d\) sei \(H_I\) der Auswertungsraum der Polynome vom Grad \(<j\). Sein Konduktor bezüglich \(\mathcal A_I\) besteht genau aus den Polynomen vom Grad \(<j-d\): Wegen \(1\in\mathcal A_I\) liegt jeder Kandidat bereits in \(H_I\), und Multiplikation mit \(z^d\) erreicht höchstens Grad \(j+d-1<|I|\), sodass die Auswertung den Gradtest nicht verfälscht. Das Produkt des Konduktors mit \(\mathcal A_I\) ist wieder \(H_I\). Der Stabilisator dieses Codes besteht nur aus Skalaren: Ein Stabilisatorelement liegt wegen der Multiplikation mit \(1\) in \(H_I\). Hat es Grad \(g\in[1,j-1]\), so bringt Multiplikation mit \(z^{j-g}\in H_I\) ein Polynom vom Grad genau \(j<|I|\) hervor, ein Widerspruch.

**hergeleitet.** Auch die übrigen Koordinaten lassen sich in diesem **dualen** Modell ergänzen. Auf \(I^c\) wähle \(H_{\rm out}\) orthogonal zu den Auswertungen \(1,z^n,\ldots,z^{(3m+e-d-1)n}\). Es sind \(3m+e-d=3m+1\) unabhängige Prüfzeilen (Vandermonde in \(z^n\)); in beiden Zeugen hat \(H_I\oplus H_{\rm out}\) Dimension \(nm\). Der Konduktor auf \(I^c\) ist null: Multipliziert man die Prüfzeilen mit \(\mathcal A\), erhält man alle aufeinanderfolgenden Grade von null bis \(n(3m+1)-1\), also ausreichend viele, um den gesamten Koordinatenraum auf \(I^c\) aufzuspannen. Für \(\mathcal K^\perp=H_I\oplus H_{\rm out}\) ergeben sich daher \(G=H_I\), \(j-\dim D^\vee=d\), und genau der gewünschte volle aktive Block. Jede nichtnullige Form in \(\mathcal K^\perp\) braucht mehr als \(d\) Koordinaten: auf \(I\) wegen Mindestgewicht \(d+1\), auf \(I^c\) wegen linearer Unabhängigkeit von je höchstens \(3m+1\) Prüfspalten.

**hergeleitet.** Jede Koordinatenmenge \(J_0\) mit linker Dimension \(c\le d\) hat durch Vandermonde genau \(|J_0|=c\). Sie trägt also keine Ausgabeform, und ihre rechte Projektionsdimension beträgt höchstens \(c\). Somit sind \(2k(J_0)=0\) und \(r_{J_0}\le c=\rho-d+c\) mit **allen** lokalen RT-Tests verträglich. Eine Identifikation des Ausgabeduals mit \(\mathcal K^\perp\) kann den \(j\)-dimensionalen Raum \(G\) auf einen Raum mit vollem rechten Träger schicken: \(j\ge m\), also können dort die \(m\) Formen \(x^*\otimes y_i^*\) für festes \(x^*\ne0\) enthalten sein. Dann \(\psi=m\), und (RI) verlangt \(0\le B_*\). Dies demonstriert die lokale Filterbarriere. Es ist **kein** gemeinsames Modell aller S1-Abbildungen und insbesondere kein Beleg für (S1 5) als tatsächliche Zeilenrauminklusion oder für ein Brent-Verfahren; die Verträglichkeit der Zahlen mit den aus (5) gezogenen Budgets ist §2, nicht diese Modellkonstruktion.

## 4. Reserve und Abbruch

**hergeleitet.** Für \(e=d+1+K\) mit \(K\ge0\) folgt aus \(w\ge h-de\) und (S1 2)
\[
B_* \le 2de+l-2h
 \le 2de-(2d-3)\rho-2\delta-(d-3)q
 \le 5d+2dK.
\]
Genauer gilt \(B_*+2\Delta\le2de+l-2h\). Wäre \(\psi\) gleichmäßig beschränkt, verlangte (RI) für \(2(m-\psi)\ge d\) den linear wachsenden Preis \(2m-2\psi+d\). Doch \(\psi=m\) bleibt im Filter schon bei \(K=0\) möglich. Für die hier geprüften Ungleichungen bleiben dieselben Zahlen bei weiter erhöhtem \(e\) zulässig: Der Längenspielraum in (4), (6), (12) und \(l\le m+e\) wird nur größer, \(\Delta\) darf auf seinem bisherigen Wert bleiben. Man erhält so insbesondere **keinen** Beleg für eine Länge mit \(K\) proportional zu \(m\). Aus dem linearen Preis auf den gutartigen Profilen darf man keine allkörperliche Steigung ablesen.

**offen.** Für „plus drei“ müsste ein neuer Brent-Schritt entweder volle linke Blöcke bei \(\Delta=d\) verbieten oder ihren großen rechten Träger und die Kanalüberlappung gemeinsam beschränken. Der erste Durchgang liefert die verlangten überlebenden Profile, daher endet der Auftrag hier. Es wird keine neue Rangschranke behauptet.

