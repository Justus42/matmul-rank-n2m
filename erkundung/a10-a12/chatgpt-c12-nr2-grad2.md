Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ Nr. 2 über F₂: Einzel- und Dreieratom in Grad zwei

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Repo nur gelesen.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Der Gradfilter aus Nr. 1 lässt sich auf \(u=1\) erweitern: Man behält die beiden rohen Fehler **und dieselbe binäre U-Koordinate** in beiden. | hergeleitet | C₁₂ Nr. 2, Grad zwei |
| Einzelatom: 2 774 lokal realisierbare Koeffiziententupel, 212 bestehen den alleinigen U-Trägertest; kein Tupel besteht alle drei Trägertests. | nachgerechnet | Vollständige notwendige lokale Aufzählung |
| Dreieratom: 3 556 lokal realisierbare Tupel, 1 072 bestehen den alleinigen U-Trägertest; kein Tupel besteht alle sieben Trägertests. | nachgerechnet | Vollständige notwendige lokale Aufzählung |
| Beide Grad-zwei-Fälle von Nr. 2 widersprechen den Rahmeneingängen. Zusammen mit den früheren Grad-eins-Ausschlüssen bleibt in Nr. 2 kein Atomfall. Moment und H-Kanalbudget werden nicht benötigt. | hergeleitet / übernommen | Nur Nr. 2; keine Aussage über den Gesamtrang |

## 1. Eingänge und zwingende Grad-zwei-Normalform

**Übernommen.** Opus Nr. 2 hat \((k_H,L,u,d_\Omega,q_\Omega)=(12,23,1,1,1)\), 43 Rang-eins-Stellen \(Y\) und 16 Rang-zwei-Stellen \(\Omega\); die Rahmendimensionen sind \(\dim H=4\), \(J=HP_1\), \(S=HP_2=\ker\Gamma\), \(C=HP_3\). Quellen: [Opus, Tabelle und §3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/opus-moonshot-c12.md), [Astra §§1–2, 6](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/codex-astra-e11-c12-f2.md), [E₁₁-Hebel, Fall \(k_H=12\)](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-f2-e11-hebel.md). Der physische Ausgabekern \(S\) ist binär definiert; \(U=\ker(S\to S_Y)\) ist eine binär definierte Gerade. Der [Y-Atom-Bericht §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-restfaelle.md) gibt die binäre Zerlegung in gute Paare und genau ein Einzel- oder Dreieratom am Punkt \(P\), die drei binären fehlerfreien Abbildungen \(H_0\) und den primitiven Generator des vierten Kanals modulo \(H_0\) aus einem binären Linearstift. Sein Grad ist 1 oder 2. Die Grad-eins-Ausschlüsse sind [Einzelatom §§1–3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-gemeinsamer-lift.md), [Dreieratom §2](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-atomreste.md); [Helium A2a/A2b und L1–L3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-gegenlesung-c12-lift-atome.md).

**Übernommen / hergeleitet.** Wir benötigen das volle Nichtannullator-Lemma für \(S\), nicht nur für \(U\). Im Fall \(k_H=12\) sind die formalen Kerne in Grad zwei und drei \(\langle Q\rangle\) bzw. \(P_1Q\), und \(Q\) hat keinen gemeinsamen Linearformfaktor (E₁₁-Hebel, genannter Abschnitt). Hat ein durch \(F\in H\otimes P_2\) repräsentiertes \(s\in S\) einen linearen Annullator \(E\ne0\), so gilt formal \(EF=LQ\). Reduktion mod \(E\) erzwingt \(E\mid L\), sonst teilte \(E\) jede Komponente von \(Q\); folglich repräsentiert \(F\) null. Insbesondere spannen für **jede** nichtnullige \(s\in S\) die äußeren a-Richtungen auf ihrem Träger den ganzen Dreierraum über \(K=\mathbf F_2(z)\).

**Hergeleitet.** Schreibe \(\alpha,\beta\) für die beiden rohen linken binären Spalten, \(A=\alpha+z\beta\), \(Q_{\rm roh}=Q_0+zQ_1\) für das rohe rechte Büschel, und \(T(z)=T_0+zT_1+z^2T_2\) für einen binären polynomialen Repräsentanten der primitiven vierten Klasse. Im gemeinsamen physischen Rahmen ist \(a=A/\lambda,\ b=\beta/\lambda,\ q=\lambda Q_{\rm roh},\ p=\lambda Q_1\), wie im [Nr.-1-Bericht §1](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/chatgpt-c12-nr1-rest.md). Aus \(T(q)=a h\) folgt \(T(Q_{\rm roh})=A\widehat h\), mit \(\widehat h=h/\lambda^2\). Setze \(e=T(Q_1)+\beta\widehat h\) und verwende die Fehlertripel aus E₁₁-Hebel §1:
\[
  R:=u(T)+z w(T)=\alpha\times e,\qquad
  W:=w(T)=\beta\times e,\qquad R,W\in S^3. \tag{1}
\]
Hier bezeichnet \(u(T)\) den Fehler, nicht die Dimension \(u\). Auf \(\Omega\) sind \(\alpha,\beta\) unabhängig. Aus einem konstanten binären Kovektor mit Werten \(1,0\) an \(\alpha,\beta\) folgt, dass \(\widehat h\) ein Polynom ist; wegen \(\deg(A\widehat h)\le3\) hat es Grad höchstens zwei. Vergleich des Koeffizienten von \(z^3\) liefert \(T_2(Q_1)=\beta\widehat h_2\), sodass \(e=e_0+ze_1\) Grad höchstens eins hat. Dies ist die Rechnung aus [Helium A3](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/a10-a12/antigravity-gegenlesung-c12-lift-atome.md), hier für **beide** Rohfehler benutzt.

**Hergeleitet.** Auf \(Y\) sind die beiden rohen Fehler auf guten Paaren null. Am Atom schreibe \((\alpha,\beta)=(cP,dP)\) und \(G=P\times T(Q_1)\). Beim Dreier ist \(G\) auf allen drei Plätzen gleich: Die jeweiligen rechten Rohdifferenzen werden von \(T\) in die Punktrichtung geschickt (Y-Atom-Bericht §1). Gleichung (1) gibt dort \((R,W)=(cG,dG)\), da der \(\beta\widehat h\)-Teil beim Kreuzen mit \(P\) verschwindet. Das rohe Paar der **transversalen rechten** Werte am Atom ist \((zG,G)\), weil \(T(Q_{\rm roh})\parallel P\). Die feste binäre Abbildung von \(\mathscr D_{\rm rel}/H_0\) auf dieses Paar ist injektiv: Null am Atom ergänzt die bereits verlangten Querbedingungen auf allen anderen Y-Rohzeilen, also liegt die Abbildung in \(H_0\). Dies ist derselbe Kernbegriff wie im Y-Atom-Bericht §1, hier mit nur einem Atom.

**Hergeleitet.** Es folgt \(\deg G\le1\). Seine beiden Koeffizienten sind binär und müssen unabhängig sein. Wäre nämlich \(G=\kappa(z)v\) für eine feste binäre Richtung \(v\) (oder null), liefert eine feste binäre Linksinverse für die injektive Querwertabbildung \(T\bmod H_0=\kappa(z)(T'_0+zT'_1)\) (oder null). Das widerspricht einem primitiven Kanal vom Grad zwei. Nach einem äußeren binären Basiswechsel ist daher \(P=e_3,\ G=e_1+z e_2\): Das Kreuzprodukt transformiert als Kovektor und die beiden Koeffizienten bilden eine Basis des Annullators von \(P\). Bei einem Einzelatom darf zuvor die innere Basis so gewählt werden, dass seine Farbe \((1,0)\) ist. Dieser Wechsel transformiert den homogenen linearen Stift; Primitivität und Grad bleiben erhalten, weil der invertierbare binäre Wechsel keine gemeinsame homogene Nullstelle einführt. Beim Dreier treten auf \(Y\) die Farben \(10,01,11\) auf.

## 2. Warum der Gradfilter mit einer U-Richtung trotzdem schließt

**Hergeleitet.** Nenne \(v_*\) den nichtnulligen binären Erzeuger von \(U\). Hebe beim Einzelatom dessen Koordinatenvektor auf \(Y\) zu einem binären \(g\in S\). Beim Dreier hebe die beiden unabhängigen binären Farbmasken \(c,d\) der Dreier-Summen-Null-Ebene, außerhalb des Atoms null, zu \(g_1,g_2\in S\). Die Hebungen existieren binär, weil die Einschränkungsmatrix binär ist. Beim Einzelatom verwende die Schreibweise \(g_1=g,\,g_2=0\). Komponentengenau folgt aus dem Y-Fehler und \(U=\ker(S\to S_Y)\)
\[
 R=g_1 G+v_* D,\qquad W=g_2 G+v_* E
 \tag{2}
\]
für zwei Vektoren \(D,E\in K^3\) (Produkt einer Stellenmaske mit einem Dreiervektor). Insbesondere ist der Koeffizient von \(v_*\) an einer Stelle in beiden Fehlern **dasselbe Bit**. An einer Stelle mit \(v_*=1\) ist nach (1) sowohl \(R\) als auch \(W\) polynomial vom Grad höchstens eins, und \(G\) ist es ebenfalls. Deshalb sind \(D=D_0+zD_1,\ E=E_0+zE_1\) in \(\mathbf F_2[z]^3\) vom Grad höchstens eins. Die Rechnung zählt alle \(8^4=4096\) Rohkoeffiziententupel; sie setzt weder eine besondere Hebung noch ein Normalisieren durch voneinander getrennte Skalare voraus.

**Hergeleitet.** Für eine Ω-Stelle schreibe \((c,d,h)=(g_1(t),g_2(t),v_*(t))\), hier \(h\) ein Bit, kein H-Kanal. Ihre notwendige lokale Bedingung ist
\[
  (cG+hD,\ dG+hE)
    =(\alpha\times(e_0+ze_1),\ \beta\times(e_0+ze_1)).
 \tag{3}
\]
Versucht werden sämtliche 42 geordneten binären Rahmen und alle erlaubten Labels: \((c,d)\in\{00,10\}\) beim Einzelatom, alle vier Paare beim Dreier, in beiden Fällen \(h\in\{0,1\}\). Es gibt **keine** Annahme über Anzahlen oder Gruppierung der wirklichen Ω-Terme. Für jedes Tupel wird jede nach (3) erlaubte Stelle bei den Trägertests zugelassen. Wenn selbst diese Obermenge nur Rang zwei oder weniger hat, kann der wirkliche Träger nicht Rang drei erreichen.

**Hergeleitet.** Beim Einzelatom sind \(g_1,v_*\) unabhängig, beim Dreier \(g_1,g_2,v_*\), weil die Atommasken auf \(Y\) unabhängig sind und \(v_*\) dort null ist. Für jeden nichtnulligen binären Koeffizientenvektor \(m\) dieser Masken müssen die \(A=\alpha+z\beta\) aller erlaubten Labels mit \(m\cdot(c,d,h)=1\) den Rang drei erreichen, beim Atom ergänzt um \(P\), falls die Kombination auf \(Y\) nichtnull ist. Die drei Einzeltests betreffen \(g_1,v_*,g_1+v_*\); die sieben Dreiertests alle sieben nichtnulligen Kombinationen. Damit testen wir bewusst nicht nur die alte gemischte Signatur modulo \(G\) oder nur den Träger von \(U\).

**Nachgerechnet.** 'Lokal realisierbar' zählt Tupel mit wenigstens einem erlaubten Rahmen bei \(h=1\); ohne einen solchen Rahmen wäre \(v_*=0\). Das Histogramm zeigt, dass selbst bei Freigabe sämtlicher Rahmen kein Tupel alle Bedingungen erfüllt:

| Atom | Tupel mit erlaubtem \(h=1\) | Bestehen nur den Test für \(v_*\) (allein geprüft) | Histogramm: Anzahl bestandener Tests → Zahl der Tupel | Bestehen alle |
|---|---:|---:|---|---:|
| Einzel | 2 774 | 212 | 0→2 418; 1→162; 2→194 | 0 von 2 774 |
| Dreier | 3 556 | 1 072 | 0→900; 1→1 584; 2→108; 4→964 | 0 von 3 556 |

**Hergeleitet.** Der Widerspruch liegt schon in (1)–(3) und dem Trägerrang. Der erweiterte q/H-Moment und der Rang der binären H-Kanäle aus Nr. 1 werden deshalb nicht als Ausschluss benutzt. Insbesondere wäre das alte **exakte** Budget \(\operatorname{rk}(Z_4|_I)=|I|-3\) nicht ohne Zusatzargument zu übernehmen: Nr. 2 hat 16 statt 15 Ω-Stellen bei weiterhin zwölf unabhängigen Normalenspalten, also vier statt drei Dimensionen im linken Annullator von \(Z_4|_\Omega\). Weder ein zusätzlicher p-Moment noch eine Gleichsetzung unterschiedlicher Rohgewichte wird angenommen.

## 3. Reproduktion

**Nachgerechnet.** `local.py` erzeugt zu jedem Rahmen und jedem der 64 Paare \((e_0,e_1)\) die vier Koeffizienten von (3) und prüft den Trägerrang mit Determinanten in \(\mathbf F_2[z]\). `verify.py` geht unabhängig über alle 4096 Tupel. Für jeden der beiden Koeffizienten prüft es die drei Gleichungen \(\alpha\cdot R=\beta\cdot W=\beta\cdot R+\alpha\cdot W=0\). Die drei Bedingungen sind für unabhängige \(\alpha,\beta\) unabhängig; ihr dreidimensionaler Lösungsraum ist genau das Bild von \(e\mapsto(\alpha\times e,\beta\times e)\), dessen Kern null ist. Danach misst der zweite Prüfer den Trägerrang über \(\mathbf F_{16}=\mathbf F_2[z]/(z^4+z+1)\). Kein nichtnulliger Dreierminor der A-Matrix kann dort verschwinden, da er Grad höchstens drei hat. Der Prüfer testet die Körperarithmetik auf Invertierbarkeit aller Nichtnullwerte. Beide Rechnungen liefern dieselbe Anzahl zulässiger Koeffiziententupel, dieselben Trägerurteile pro Tupel und keinen Überlebenden. Im ZIP: `run.sh`, beide Skripte und `ausgabe.txt`. Keine Änderung am Repo.

