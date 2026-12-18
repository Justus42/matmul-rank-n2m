Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Außerhalb des Ausnahmeblocks sind mindestens \(57+16=73\) Terme nötig, unabhängig von \(u\) und \(\lvert I\rvert\) im reduzierten \(\Delta=1\)-Rand. | hergeleitet, Prosabeweis mit ungekürztem Brent an einem generischen Schnitt | Unabhängig gegenlesen: drei Dimensionen pro gewöhnlicher Klasse im Kern des Quotienten, nicht drei einzeln verschwindende Terme. |
| Bei Länge 92 folgt \(\lvert I\rvert\le19\), aber (Bü) verlangt schon für \(u=3\) mindestens 20. Damit fällt der **gesamte \(\Delta=1\)-Rand bei \(m=15\)**. | gerechnet, relativ zu den angegebenen Randdaten und (Bü) | Gegenlesung der Übertragung der Randdaten auf alle Blockgrößen; kein neuer Rangwert für \(m=15\), solange \(\Delta=0\) offen ist. |

# M3d: 16 zusätzliche Außenterme statt einer Fallunterscheidung

**übernommen (Quelle).** Lesestand: [Commit `ba233ceca0a40fa74025cd30a56de060bbea4a04` von main](https://github.com/Justus42/matmul-rank-n2m/commit/ba233ceca0a40fa74025cd30a56de060bbea4a04). Gelesen: [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/ba233ceca0a40fa74025cd30a56de060bbea4a04/erkundung/moonshots/auftrag-chatgpt-m3d-restfaelle.md), [M3c §2](https://github.com/Justus42/matmul-rank-n2m/blob/ba233ceca0a40fa74025cd30a56de060bbea4a04/erkundung/moonshots/chatgpt-m3c-kopplung.md), [M3b](https://github.com/Justus42/matmul-rank-n2m/blob/ba233ceca0a40fa74025cd30a56de060bbea4a04/erkundung/moonshots/chatgpt-m3b-rand-u4.md), [Brent außerhalb der Hülle](https://github.com/Justus42/matmul-rank-n2m/blob/ba233ceca0a40fa74025cd30a56de060bbea4a04/erkundung/moonshots/chatgpt-333-brent-ausserhalb-huelle.md) samt [Opus-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/ba233ceca0a40fa74025cd30a56de060bbea4a04/erkundung/moonshots/opus-gegenlesung-buendel-hulle.md), [Opus M3 §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/ba233ceca0a40fa74025cd30a56de060bbea4a04/erkundung/moonshots/opus-m3-rand-333.md).

**hergeleitet.** Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Keine Repo-Änderung, kein Lean, keine numerische Suche. Der Beweis verwendet die Randreduktion und ungekürztes Brent, nicht den Ausschluss der Einzelfälle in M3b oder M3c.

## 1. Randdaten

**übernommen (Quelle).** Für die hypothetische Länge \(r=92\) am \(\Delta=1\)-Rand von \(\langle3,3,15\rangle\) seien \(X\) und \(V\) dreidimensional, \(Y\) 15-dimensional. Es gibt einen Ausnahmeblock \(I\) und 19 disjunkte gewöhnliche Klassenblöcke \(I_\gamma\) außerhalb von \(I\). Jede gewöhnliche Ausgabeform \(\ell_\gamma\otimes\psi_\gamma\) ist auf ihrem Block getragen, ihre rohen linken Auswertungen liegen auf \(K\ell_\gamma\), und ihr roher rechter Spann enthält \(V^*\otimes K\psi_\gamma\), siehe Klassen-Brent und die Gegenlesung zu „Brent außerhalb der Hülle“, §2. Es wird nicht angenommen, dass diese Blöcke alle Außenterme enthalten.

**übernommen (Quelle).** Die rechten Faktoren der Terme in \(I\) liegen in \(V^*\otimes U^*\) mit \(\dim U^*=5\). Ihre linken Faktoren annullieren die konstante Gerade \(N\) im \(X\)-Faktor (Opus M3 §2). Zur letzteren Eigenschaft: Die generische Block-Nullrichtung annulliert den konstanten Blockausgaberaum \(H_0\); nach (C) ist dessen linker Annullator genau die Gerade \(N\). Also verschwinden die linken Blockauswertungen auf \(N\) für generisches \(p\) und wegen Linearität für alle \(p\). Die Eigenschaft gilt für alle im Rand betrachteten \(u\). Weiter gelten \(3\le u\le6\) und \(\lvert I\rvert\ge14+2u\) aus (Bü).

## 2. Der gemeinsame Quotient

**hergeleitet.** Setze \(D_{\mathrm{voll}}=\langle\ell_\gamma\otimes\psi_\gamma:1\le\gamma\le19\rangle\), \(W=N^\perp\otimes U^*\subset X^*\otimes Y^*\) und
\[
  \widehat Q=(X^*\otimes Y^*)/(D_{\mathrm{voll}}+W).
\]
Hier \(\dim D_{\mathrm{voll}}\le19\) und \(\dim W=2\cdot5=10\), also \(\dim\widehat Q\ge45-19-10=16\). Der Quotient ist konstant und enthält den ganzen Raum der noch zu liefernden Ausgaberichtungen; man wählt nicht elf Richtungen in einem Schnitt und fünf in einem anderen.

**hergeleitet.** Wähle **ein** generisches \(p\in V^*\), nötigenfalls über einem reinen Funktionenkörper. Schreibe \(Z_i(p)\) für die Zeile \(L_i(p)\otimes\beta_i\), mit der Umordnung in \((X^*\otimes Y^*)\otimes V^*\), danach projiziert auf \(\widehat Q\otimes V^*\). Für jede Ausgabeform \(\phi\) ergibt das ungekürzte Brent auf linken Eingaben \(x\otimes p\) die Gleichung
\[
  [\phi]\otimes p=\sum_i\phi(C_i) Z_i(p).
\]
Damit enthält der projizierte Zeilenspann \(\widehat Q\otimes Kp\), also mindestens 16 Dimensionen. Alle Blockzeilen aus \(I\) verschwinden, weil sie vor Projektion in \(W\otimes V^*\) liegen.

**hergeleitet.** Sei \(s_\gamma=\lvert I_\gamma\rvert\). Wegen \(L_i(p)\in K\ell_\gamma\) ist der unprojizierte Zeilenspann der Klasse höchstens \(s_\gamma\)-dimensional und enthält \((K\ell_\gamma\otimes K\psi_\gamma)\otimes V^*\), also drei Dimensionen. Tatsächlich sind bei generischem \(p\) die nichtnulligen linken Faktoren nur invertierbare Skalierungen der festen \(\ell_\gamma\); der rechte Spann enthält \(V^*\otimes K\psi_\gamma\). Nullterme kann eine minimale Zerlegung nicht enthalten; falls man aufgefüllt hat, braucht man Klassen-Brent nur auf den nichtnulligen Termen und die Schranke mit \(s_\gamma\) bleibt gültig. Der dreidimensionale Raum liegt im Projektionskern. Daher liefert die Klasse **höchstens \(s_\gamma-3\) Dimensionen**, auch bei \(s_\gamma>3\). Es werden keine drei Einzelterme entfernt; die drei Kernrichtungen dürfen Linearkombinationen der Klassenzeilen sein. Das ist der Unterschied zum 23er-Spezialbeweis.

**hergeleitet.** Außerhalb der Klassen und des Ausnahmeblocks liefert jeder Term höchstens eine Dimension. Somit
\[
  16\ \le\ \dim\widehat Q\ \le\
        \sum_{\gamma=1}^{19}(s_\gamma-3)
           +\bigl(r-\lvert I\rvert-\sum_{\gamma=1}^{19}s_\gamma\bigr)
      = r-\lvert I\rvert-57.
\]
Diese Rechnung setzt weder \(M,c,z\) noch die Beweglichkeit des Konduktors voraus, und sie ist in jeder Charakteristik gültig.

**hergeleitet.** In der Sprache der Rechtskürzung: Setze \(Y_0=(U^*)^\perp\), \(D\) gleich der Einschränkung von \(D_{\mathrm{voll}}\) auf \(X\otimes Y_0\), \(d=\dim D_{\mathrm{voll}}\) und \(\kappa=\dim(D_{\mathrm{voll}}\cap(X^*\otimes U^*))\). Der beschränkte Quotient \(Q=(X^*\otimes Y_0^*)/D\) hat Dimension \(30-d+\kappa\ge11+\kappa\). Der Kern von \(\widehat Q\to Q\) hat Dimension \(15-\dim(W+(D_{\mathrm{voll}}\cap(X^*\otimes U^*)))\ge5-\kappa\). Zusammen sind es mindestens 16. Die Aussage „mindestens fünf **zusätzlich**“ gilt wörtlich bei \(\kappa=0\); bei Überlappung kann der Zusatz kleiner sein, aber der rechts gekürzte Quotient wächst um dieselbe Zahl oder mehr. Es geht daher nichts in der Gesamtrechnung verloren.

## 3. Ganzzahlige Konsequenz

**gerechnet.** Bei \(r=92\) gilt \(\lvert I\rvert\le92-57-16=19\). Für \(u=3\) verlangt (Bü) \(14+2\cdot3=20\), also fallen sämtliche Größen 20 bis 23 und ebenso jede größere. Für \(u=4\) verlangt (Bü) \(14+2\cdot4=22\), also fällt insbesondere der noch offene 22er. Auch \(u=5,6\) fallen schon wegen \(14+2u\ge24\). Es verbleibt **kein** \(\Delta=1\)-Profil bei \(m=15\).

**offen.** Für \(\Delta=0\) liefert dieses Argument nicht denselben Überschuss. Dort geben 21 gewöhnliche Richtungen im entsprechenden Schnittquotienten allein nur \(45-21=24\) fehlende Dimensionen, gegenüber \(92-3\cdot21=29\) noch verfügbaren Termen. Ohne zusätzliche Einschränkung ist das kein Widerspruch. Der neue Beweis schließt den \(\Delta=1\)-Zweig, nicht den gesamten Rand \(m=15\).

