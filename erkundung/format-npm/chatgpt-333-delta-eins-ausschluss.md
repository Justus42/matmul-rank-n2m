Außerhalb der Stufen, ungeprüft, kein Status.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Im 333-Punktschnitt bei \(r=6m+2\), \(g\ge3\), \(\Delta=1\) gilt \(m\le147\). | hergeleitet, Prosabeweis relativ zu (SN), (Bil), (N), dem Blocklemma und dem Vierpunktschnitt | Gegenlese der konstanten Hülle, der Blockdimension und der gemeinsamen Projektion aus \(\mathcal K\) |
| Für \(m\ge148\) reduziert sich ein hypothetischer \(6m+2\)-Zeuge auf \(\Delta=2,\ g\in\{3,4\}\). | hergeleitet unter den Eingängen der Machbarkeitsprobe | Einen Block mit drei Richtungen oder zwei Ausnahmeblöcke im selben Quotienten behandeln |
| Kein Beweis von \(6m+3\). | offen | Den gesamten \(\Delta=2\)-Zweig ausschließen |

# ⟨3,3,m⟩: Ausschluss des Dualzuwachses Δ=1 ab m=148

**Autor:** OpenAI ChatGPT (Dobby, persönlicher Assistent; genaue Modellversion nicht verifiziert).  
**Datum:** 17.12.2026. **Status:** neuer Prosabeweisvorschlag. Kein Lean, keine Repo-Änderung, keine unabhängige Gegenlese des neuen Arguments.

## 1. Eingänge und Notation

**übernommen (Quelle):** [Fable 333, §§1, 3 und 5](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/fable-333-plus-eins.md) samt [Gegenlese](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/antigravity-gegenlesung-333.md), [S1, §3 für (SN)](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/chatgpt-stapleton-plus-eins.md#L216-L233) und [K-DG, nur die Blockzerlegung und das BLOCK-Budget](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/format-npm/antigravity-stapleton-potential.md#L264-L270). Der Basisbericht [#1466](https://github.com/Justus42/matmul-rank-n2m/pull/1466) schließt für \(m\ge34\) die übrigen Zweige bis auf \(3\le g\le6\), \(\Delta\in\{1,2\}\) aus. Die Schlupfkette (K-DG-Kette) für linke Projektivdimension mindestens vier wird hier **nicht** benutzt.

**übernommen (Quelle):** \(F=K(z_1,z_2)\) ist der Körper des generischen Punktschnitts, \(X=F^3,\ Y=F^m\) und \(W\) ist der konstante Ausgabeoperator mit \(\mathcal K=\ker W\). Bei Länge \(6m+2\) gilt \(\dim\mathcal K=3m+2\). \(\mathcal A=q_X\) ist der normalisierte linke Auswertungsraum mit \(1\in\mathcal A\), \(J\) der rechte normalisierte Eingaberaum der Dimension \(2m\), \(P=\mathcal A J\subseteq\mathcal K\), \(l=\dim(P/J)\le m+2\). (SN) besagt insbesondere, dass Multiplikation mit \(q_x\) auf \(J\) für jedes \(x\ne0\) injektiv ist. Produkte von Koordinatenräumen sind komponentenweise Produkte mit anschließender Spannbildung.

**übernommen (Quelle):** Setze \(L=(\mathcal A\mathcal K)^\perp,\ G=\mathcal A L,\ j=\dim G,\ \Delta=j-\dim L\). Über \(W^\top\) liegt \(G\) in der von Fable mit \(S\) bezeichneten Dualseite. Aus (N)/(Z2) enthält der generische Zeilenraum \(R\) ein Produkt des Urbilds von \(G\) mit dem gesamten zweidimensionalen Faktor \(T^*\). Setze \(t_1=2m+l-2j\). Für \(e=2\) gilt
\[
 g+2\epsilon_1+2\Delta+t_1=8,\qquad \epsilon_1\ge0.
\]
Unter \(g\ge3,\ \Delta=1\) folgt \(0\le t_1\le3\).

## 2. Ein Ausnahmeblock und eine konstante Hülle

**hergeleitet (Blockbudget).** Der Stabilisator von \(G\) zerlegt seinen Träger in disjunkte Blöcke \(I_\nu\) und \(G=\bigoplus_\nu G_\nu\). Schreibe \(L_\nu^{\rm pr}\) für die Projektion von \(L\) auf \(I_\nu\), \(\mathcal A_\nu=\mathcal A|_{I_\nu}\) und \(d_\nu=\dim\mathcal A_\nu\). Der allgemeine Kneser-Schritt in K-DG gibt
\[
 \sum_\nu(d_\nu-1)\le\sum_\nu(\dim G_\nu-\dim L_\nu^{\rm pr})
 \le\Delta=1 .
\]
Wenn auf allen Blöcken \(d_\nu=1\) gälte, wäre jeder \(G_\nu\) in \(L\): Seine Elemente liegen in \(\mathcal K^\perp\), sind im jeweiligen Block getragen und werden von jeder \(q_x\)-Multiplikation nur skaliert. Das gäbe \(G=L\). Also gibt es genau einen Ausnahmeblock \(I\) mit \(d_I=2\). Beide gezeigten Ungleichungen sind Gleichheiten; insbesondere ist \(L=\bigoplus_\nu L_\nu^{\rm pr}\), weil die direkte Summe der Projektionen keine größere Dimension als \(L\) mehr hat. Schreibe \(b=\dim G_I\); dann \(\dim(L\cap F^I)=b-1\).

**hergeleitet (Konstanz der Hülle).** Auf einem gewöhnlichen Block \(I_\nu\) mit \(d_\nu=1\) gilt \(G_\nu=\mathcal K^\perp\cap F^{I_\nu}\): Die Vorwärtsinklusion ist klar, die Rückwärtsinklusion folgt wie eben durch Skalierung auf dem Block und anschließende Zugehörigkeit zu \(L\). Weil \(W\) konstante Einträge hat, ist dieser Raum aus \(K\) skalarerweitert. Für den Ausnahmeblock sei
\[
 H=\mathcal K^\perp\cap F^I,\qquad h_I=\dim H .
\]
Auch \(H\) ist aus \(K\) skalarerweitert, muss aber nicht in \(G\) liegen. Ersetze in der direkten Summe nur \(G_I\) durch \(H\). Das mit \(W^\top\) identifizierte Urbild ist eine konstante Hülle \(S_0\) des generischen Dualraums, mit
\[
 \dim S_0=j+h_I-b.
\]
Dabei ist kein \(S_0\otimes F\subseteq S\) behauptet.

## 3. Vierpunktschnitt für eine Hülle (hergeleitet)

**hergeleitet.** Für Lemma B genügt als Eingang, dass der Zeilenraum \(R\) nach Projektion auf \(Q\otimes T^*\) höchstens Rang \(t_1\) hat, wobei \(Q=(X_K\otimes Y_K)^*/S_0\). Denn erst danach werden die Minoren zu den vier Schnitten spezialisiert und die spurfreien Anteile abgeschätzt. In diesem Fall gilt die Rangschranke: Die Projektion tötet bereits das Produkt des Urbilds von \(G\) mit \(T^*\), also mindestens \(2j\) Dimensionen in \(R\). Die weiteren Schritte von Lemma B gelten in diesem konstanten Quotienten unverändert, auch wenn \(S_0\otimes F\) größer als der im Zeilenraum vorhandene Dualraum ist. Somit
\[
 3m-\dim S_0\le8t_1+\lfloor m/3\rfloor.
\]
Mit \(j=(2m+l-t_1)/2\le3m/2+1-t_1/2\) und \(t_1\le3\) ergibt sich
\[
 h_I-b\ \ge\ 3m-j-8t_1-\lfloor m/3\rfloor
          \ \ge\ \frac{7m}{6}-\frac{47}{2}. \tag{unten}
\]

## 4. Dieselbe Hüllenlücke ist nach oben beschränkt (hergeleitet)

**hergeleitet (lokales Zweierbüschel).** Da \(\dim\mathcal A_I=2\) und \(1\in\mathcal A_I\), wähle eine Basis \(1,z\) auf \(I\), mit \(z\) koordinatenweise nichtnull (verschiebe \(z\) um eine passende Konstante in \(F\)). Für einen auf \(I\) getragenen Vektor ist Zugehörigkeit zu \(L\) äquivalent zu Zugehörigkeit zu \(H\) sowohl vor als auch nach Multiplikation mit \(z\): Das testet genau die Orthogonalität gegen alle \(\mathcal A\mathcal K\). Also
\[
 \dim(H\cap z^{-1}H)=b-1.
\]
Die beiden Räume haben Dimension \(h_I\) und liegen in \(F^I\). Daher
\[
 |I|-h_I\ge h_I-b+1. \tag{Büschel}
\]

**hergeleitet (SN im selben Block).** Die Auswertung \(X\to\mathcal A_I\) hat Rang zwei und deshalb eine nichtnullige Nullrichtung \(x\in X\). Sie darf über \(F\) liegen; eine konstante Nullrichtung wird nicht benötigt. Der Raum \(q_xJ\subseteq\mathcal K\) verschwindet auf \(I\) und hat nach (SN) Dimension \(2m\). Somit hat die Projektion von \(\mathcal K\) auf \(I\) Rang höchstens \((3m+2)-2m=m+2\). Dieser Rang ist exakt \(|I|-h_I\), da \(H\) der Annullator der projizierten \(\mathcal K\) auf \(I\) ist. Zusammen mit (Büschel) folgt
\[
 h_I-b\le m+1. \tag{oben}
\]

**hergeleitet (Schluss).** (unten) und (oben) implizieren \(m/6\le49/2\), also \(m\le147\). Das schließt ab \(m=148\) **beide** Fälle der Nullrichtung aus, fest wie beweglich. Die längeren Argumente, die zwischen diesen Fällen unterscheiden, sind für diesen Schluss nicht nötig. Die frühere Auswertungsfolge mit vielen ausgelassenen Potenzen war nur ein Gegenmodell zur lokalen Blockrechnung; sie berücksichtigt nicht diese zusätzliche Beschränkung über \(q_xJ\).

## 5. Zur Gegenlese und zum nächsten Angriff

**offen (Gegenlese):** (i) Die Sättigung des Blockbudgets bei \(\Delta=1\) und die genaue Gleichheit \(L\cap F^I=H\cap z^{-1}H\); (ii) die Modifikation von Lemma B, insbesondere die Spezialisierung der Minoren für die konstante Hülle; (iii) die Injektivität von \(q_x\) für die über \(F\) gewählte Block-Nullrichtung, und die richtige Identifikation ihrer Projektion mit dem Annullator von \(H\). Zahlenrechnung danach: \(t_1\le3\) und Schwelle \(148\).

**offen (Δ=2):** Für \(m\ge148\) gilt aus dem bisherigen Stand \(\Delta=2,\ g\in\{3,4\}\) und \(t_1\le1\). Besonders \(g=4\) erzwingt \(t_1=\epsilon_1=0\). Ein Block mit drei Auswertungsrichtungen braucht keine linke Nullrichtung; bei zwei Zweierblöcken können ihre Nullrichtungen verschieden sein. Das obige Projektionsargument darf daher nicht auf ihre Vereinigung übertragen werden. Geeigneter nächster Prüfpunkt nach der Gegenlese: zuerst \(t_1=0\) ausnutzen und die vollständige Zeilenraumgleichheit an denselben Ausnahmeblöcken verfolgen. Der vorliegende Bericht hält hier an.

