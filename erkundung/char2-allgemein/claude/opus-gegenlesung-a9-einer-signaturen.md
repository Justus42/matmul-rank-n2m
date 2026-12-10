Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von `chatgpt-a9-einer-signaturen.md` (ein eigener E-Parameter)

| Kontrollpunkt | Urteil | Korrektur oder Ergänzung |
|---|---|---|
| 1. ES1 | trägt | γ_H≠β stimmt: Bei γ_H=β läge K₂(β) wegen M_P(β)=0 (TC4) allein auf P_β, und π₀ ist dort injektiv. Zählung bei β=u: Es gilt a=b=0. Konstante Ziele an A heißen f=3, also m(w)=4. Konstante Ziele an B heißen c=2, also m(v)=3. Beide Zentren haben daher nichtkonstante Ziele, und KK8 greift unverändert. Bei β=v ist A, bei β=w ist B aus demselben Grund nichtkonstant. Keine Korrektur. |
| 2. ES2 | trägt | Die u-Kernsperre braucht nur M_Y(u)k_Y=0 und eine Λ-Eigenbasis am Block Y. Beides gilt auch am gemischten Grad-2-Block C bzw. D. Die EI-Wurzeln einer Slotrichtung mit Komplement u sind am anderen Ende {a_i,v} bzw. {b_j,w}, beide ≠u (FE). Keine Korrektur. |
| 3. ES3, ES4 | trägt | β=w: a+c≤1, am A-Stern bleiben höchstens AB und ein A-Slot. Eine nichttriviale Zeile modulo Fk_A gibt Rang ≤1 gegen die A-Injektivität. β=v: Außerhalb E hat jeder Block mit k_P≠0 nur Λ-Richtungen, denn die H meiden K. Ein Block von K ohne Λ-Markierung liegt daher auf E und ist bei v null (TC4). Die A-Richtungen werden durch A^[2] annihiliert, die B-Slotrichtungen durch EI oder ES2. Der gemeinsame Annihilator von A^[2] und B^[2] ist F·ν_AB. Keine Korrektur. |
| 4. ES5 | trägt, mit Präzisierung | Die Fallteilung κ_P≠0 / κ_Q≠0 ist vollständig. Bei κ_P=0 sitzt die einzige nichtnullige κ-Komponente am Einerblock Q∈K. Der andere Restblock P ist ein Zweierblock und wird gemieden. Nach KK4 ist dann g_H=0 und d=3. Aus k_P∈Fd_L folgt K₂(v)∈Fw_L. **Präzisierung:** Dass P_v ein Zweierblock ist, steht nicht wörtlich in TC4. Es folgt aber, weil z_{E,P_v}≠0 ist und d_L eine von ν_E verschiedene Richtung hat. |
| 5. ES6 | trägt, mit Vereinfachung | Der Lagefilter liefert genau (2,1,1,0). (3,1,0,0) fällt, weil dort beide Ausnahmen B-Slots sind. Die Rückhebung in ⟨w_{L_A},w_{L_B}⟩ braucht nur, dass X_{P_v} von d_{L_A},d_{L_B} aufgespannt wird. Komplement u: Widerspruch zur u-Kernsperre, auch an C. Komplement w: trägt. **Vereinfachung:** Hier ist die Rückhebung entbehrlich. Am B-Stern sind nur AB und L_B aktiv, das gibt eine nichttriviale Zeile, also B-Rang ≤1. Statt KK1 genügt auch die A-Injektivität aus KK2. |
| 6. Reichweite | ja | Nichtskalares C in K₃ (2+1+0) ist für KK und ES schon erfasst. An C werden nur die Λ-Eigenbasis, die EI-Polynome je Richtung, die A^[2]-Annihilation der AC-Richtung und das Meiden durch H benutzt. Skalarität wird nur an A und B gebraucht. |

**hergeleitet (Prosa)** — Gesamturteil: In ES1–ES6 finde ich keinen mathematischen Fehler. Unter den übernommenen Eingängen tragen die Schlüsse. Diese Eingänge sind KK1–KK8, BM1–BM3, TC4, TK5′, RS und SE. Damit entfallen in K₂ und K₃ alle Einer-Signaturen (4), (5), (6) und in K₄−e(A) die dort zugelassenen (5), (6). Neu von mir sind die Präzisierung zu ES5, die Vereinfachung zu ES6 und die Antwort zu Punkt 6. Keine davon ändert ein Ergebnis. **gerechnet (Programm)** — Eine kombinatorische Aufzählung bestätigt die Fallteilung (§7). Eine Regelmaschine, die nur die Schlüsse aus ES und KK benutzt, führt jeden Zweig zum Widerspruch. Lässt man die Kontraktion, die u-Kernsperre, die KK4-Sperre oder d=3 weg, bleiben Fälle stehen. **offen** — ES hängt an KK, BM, TC4 und TK5′. Deren Gegenlesungen sind hier Eingang, nicht Gegenstand. Den Verweis in ES4 auf „Vollkollision in KR4“ habe ich nicht nachgeschlagen. KR steht nicht auf der Leseliste.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit `ae6dc52`. Gelesen nach der Leseliste des Auftrags `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-einer-signaturen.md`. Alle Pfade liegen unter `erkundung/char2-allgemein/claude/`, außer `CLAUDE.md`:

| Kürzel | Datei | Umfang |
|---|---|---|
| — | `CLAUDE.md` | ganz |
| ES | `chatgpt-a9-einer-signaturen.md` | ganz (Blob `bcc4b270`) |
| KK | `chatgpt-a9-kopplung-k.md` | ganz |
| OK | `opus-gegenlesung-a9-kopplung-k.md` | Kopftabelle, Anhang A |
| BM | `chatgpt-a9-bc1-drei-formen.md` | ganz, darin BM3 und die Zeugen |
| OB | `opus-gegenlesung-a9-bc1-drei-formen.md` | §3, Anhang A |
| TC | `chatgpt-a9-teilkollisionen.md` | TC4 und folgender Absatz |
| GT | `chatgpt-gegenlesung-a9-tk5-strich.md` | §2 |

**hergeleitet (Prosa)** — Offenlegung: Über die Leseliste hinaus habe ich gesehen:

- in OK das Gesamturteil unter der Kopftabelle und §0 (beim Ausgeben der ersten Zeilen), außerdem die Abschnittsüberschriften;
- in OB die Kopftabelle und das Gesamturteil, außerdem die Abschnittsüberschriften;
- in TC die Zeile mit der Zählkonvention (Suchtreffer für „TC4“) und den Absatz „TC4 zeigt zugleich …“, außerdem die Kurztabelle und den Schlussabsatz nach TC4;
- in GT die Abschnittsüberschriften;
- bei einer Verzeichnisauflistung die Dateinamen unter `erkundung/char2-allgemein/claude/`, darunter die Namen von `pruefung-*.md`.

Keine Datei aus der Sperrliste ist geöffnet: kein `pruefung-*.md`, keine Übergabe, nicht `erkundung/lage-n2m.md`. Auch `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `versuche/` und `archiv/` sind nicht geöffnet. Prüfurteile oder Zwischenstände wurden mir nicht eingeblendet. Die gesehenen Zusatzstellen sind kein mathematischer Eingang. Ausnahme ist der zweite TC-Absatz: Er bestätigt nur die Bildlage bei m(β)=4 und m(β)=5, die ES ohnehin benutzt.

**hergeleitet (Prosa)** — Verbrauch: kein Subagent, kein Fremdmodell, ein Rechenblock mit einem Programm. Laufzeit unter zwei Sekunden, Python 3.13 ohne Zusatzpakete. `bmcheck.py` ist unverändert aus OB Anhang A ausgeschnitten und dient als Bibliothek. Code in Anhang A, Rohausgabe in Anhang B.

**übernommen (Quelle)** — Bezeichnungen wie in ES §0 und KK §0. a,b,c,f zählen p_i=v, q_j=w, b_j=v, a_i=w. Es gilt m(u)=5−a−b, m(v)=1+a+c, m(w)=1+b+f. Eine Slotkante hat am Zentrum den Zielparameter, am anderen Außenende Y das Komplement und auf E die andere Zentrumswurzel. Das EI-Polynom ihrer Richtung an einer Markierung hat die Parameter der beiden anderen Markierungen als Wurzeln. γ_H ist der Defektparameter aus KK3 (dort β_H), β der eigene E-Parameter.

## 1. Kontrollpunkt 1: ES1

**hergeleitet (Prosa)** — γ_H≠β. KK3, erster Teil, braucht nur dim(X_E∩V∞)≤2 und ρ=3, nicht die Zahl der eigenen Markierungen. Also ist γ_H endlich, und K₂(γ_H)∈X_E∩V∞ ist nichtnullig. TC4 gibt im Einmarkierungsfall M_P(β)=0 an jedem nicht eigenen E-Block P. Grund: P ist ein Einerblock mit z_{E,P}≠0, und h_E(β) liegt allein an P_β. Wäre γ_H=β, so wäre K₂(β)=P_β²⊗g. Aus π₀K₂(β)=P_β⊗g=0 folgt g=0, gegen K₂≠0. Trägt.

**hergeleitet (Prosa)** — Zählung bei β=u. m(u)=5−a−b≥5 erzwingt a=b=0. Dann ist AB die einzige u-freie Kante, und (6) bei u ist unmöglich. A hat konstante Ziele genau dann, wenn alle a_i=w sind, also f=3. Dann wäre m(w)=1+0+3=4. B hat konstante Ziele genau dann, wenn beide b_j=v sind, also c=2. Dann wäre m(v)=1+0+2=3. Beides gäbe einen zweiten häufigen Wert. Also sind beide Zentren nichtkonstant. KK2 mit voller RE1 gibt k_A≠0 und k_B≠0. Weil M_A und M_B skalar sind, folgt γ_H∈r_A∩r_B={u}=β, ein Widerspruch zum vorigen Absatz. Das ist KK8 mit einem eigenen statt zwei eigenen Parametern.

**hergeleitet (Prosa)** — Bei β=v ist A nichtkonstant, sonst wäre m(w)=4+b. Daraus folgt γ_H∈{u,v}∖{v}={u}. Bei β=w ist B nichtkonstant, sonst wäre m(v)=3+a. Daraus folgt γ_H∈{u,w}∖{w}={u}. Das jeweils andere Zentrum darf konstant sein, und ES schließt es zu Recht nicht aus. Trägt.

## 2. Kontrollpunkt 2: ES2

**hergeleitet (Prosa)** — u-Sperre. Aus γ_H=u für alle H folgen K₂(u)∈X_E und h_H(u)∈X_E. M(u) wird auf RE1 angewandt. An einem Block Y außerhalb E bleibt dann Σ_Λ c_L F_{L,Y}(x) h_L(u)_Y=0. Für eine Slotkante L mit Komplement u ist F_{L,Y}=(x+u)/(u+b₀) nichtnullig, ebenso h_L(u)_Y in L-Richtung. Die anderen Richtungen an Y sind unabhängig. Also ist c_L=0. Das ist KK3 wörtlich.

**hergeleitet (Prosa)** — u-Kernsperre. Am Block Y außerhalb E gilt K₂(u)_Y=M_Y(u)k_Y=0. Schreibe k_Y=Σ α_L ν_L in der Λ-Eigenbasis an Y. Dann gilt Σ α_L e_L(u) ν_L=0, also α_L e_L(u)=0 für jede Richtung L. Für eine Slotkante L mit Komplement u hat e_L am Y-Ende die Wurzeln {a_i,v} (A-Slot) bzw. {b_j,w} (B-Slot). Wegen a_i∉{u,v}, b_j∉{u,w} und u≠v,w ist e_L(u)≠0, also α_L=0. Die andere Richtung am Block geht nicht ein. Am gemischten Grad-2-Block (C in K₃, C und D in K₄−e(A)) ist die andere Richtung eine Slotrichtung des anderen Zentrums mit eigenem EI-Polynom. Ein gemeinsames Wurzelpaar wird nicht gebraucht. Die EI-Wurzeln sind dort wirklich von u verschieden: Die Aufzählung prüft das für jede Slotkante mit Komplement u in jeder Form und Verteilung (Anhang B, „failed structural claims: 0“). Folgerung: M_Y(σ)k_Y hat für jedes σ keine L-Komponente. Trägt. **Charakteristik 2:** Faktoren (x+τ), verschiedene Normalenquadrate geben verschiedene Richtungen.

## 3. Kontrollpunkt 3: ES3 und ES4

**hergeleitet (Prosa)** — ES3, β=w. Es gilt m(v)=1+a+c≤2, also a+c≤1 und a≤1. Mindestens zwei A-Slots haben Komplement u und sind gesperrt. Am A-Stern bleiben AB und höchstens ein A-Slot, ihre Richtungen an A sind verschieden. Hat RE1 bei x formal ein k_A≠0, gibt die Konstante modulo Fk_A eine Zeile. Höchstens eine der beiden Richtungen liegt in Fk_A, also ist die Zeile nichttrivial. Bei k_A=0 gibt es zwei Zeilen. Die A-Restriktion von R_Δ hat damit Rang ≤1. KK2 verlangt Injektivität, also Rang d≥2. Widerspruch. Eine Bildlage an P_w wird nicht benutzt. Deshalb sind konstante Ziele an A und der unbelegte eigene Zweierblock mit erfasst. Trägt.

**hergeleitet (Prosa)** — ES4, β=v, Abzählung. Es gilt m(w)=1+b+f≤2, also b≤1. Die v-freien Kanten sind die A-Slots mit p_i=u und die B-Slots mit b_j≠v. Ihre Zahl ist 6−m(v)≤1. Wegen b≤1 hat mindestens ein B-Slot Komplement u und ist gesperrt.

**hergeleitet (Prosa)** — ES4, Kontraktion. Es gilt π₀K₂(v)=Σ_P P⊗K₂(v)'_P=0, wobei K₂(v)_P=P²⊗K₂(v)'_P. Kontrahiere den letzten Faktor mit A^[2]. Ich gehe alle Blöcke P mit K₂(v)_P≠0 durch:

- **E-Blöcke:** Nur P_v bleibt, die anderen sind bei v null (TC4).
- **A:** M_A(v)=0.
- **B:** bleibt als Term ⟨g'_B,A^[2]⟩B.
- **Anderes Ende eines A-Slots:** Der Block ist ein Blatt mit Richtung ν_{A_i}, oder C bzw. D mit Anteil in ν_{AC} bzw. ν_{AD}. Jede A-Slotrichtung annihiliert A^[2], denn ⟨ν_L,A^[2]⟩=n_L(A)²=0, weil A∈L.
- **Anderes Ende eines B-Slots mit b_j=v:** M_Y(v) tötet die Richtung (EI-Wurzel v).
- **Anderes Ende des einzigen v-freien B-Slots, falls sein Komplement u ist:** Der k_Y-Koeffizient ist nach ES2 null.

An einem gemischten Block zerfällt K₂(v)_C in die beiden Richtungen. Jede Richtung wird für sich nach der passenden Zeile behandelt.

**hergeleitet (Prosa)** — Zur Frage nach Blöcken von K ohne Λ-Markierung. Ein Block außerhalb E wird von Λ-Geraden, H oder gar nicht markiert. E markiert nur auf E. Wird ein Block auch von einem H markiert, so ist k dort null, denn H meidet K. Einerblöcke tragen ohnehin nur eine Richtung. Außerhalb E hat also jeder Block mit k_P≠0 nur Λ-Richtungen, und die Liste ist vollständig. Ein Block von K ohne Λ-Markierung kann nur auf E liegen, etwa Q in ES5. Er ist dann ein nicht eigener E-Block mit M_Q(v)=0. Übrig bleibt ⟨g'_B,A^[2]⟩B+⟨g,A^[2]⟩P_v=0. B liegt nicht auf E, also ist B≠P_v. Zwei verschiedene affine Punkte sind linear unabhängig, also ⟨g'_B,A^[2]⟩=0. Trägt.

**hergeleitet (Prosa)** — Annihilatorschluss. g'_B=(v+u)(v+w)k_B liegt in G_B⊆(B^[2])⊥ und nach eben auch in (A^[2])⊥. A^[2] und B^[2] sind unabhängig: Aus A_i²=B_i² mit A₀=B₀=1 folgt A=B, denn die Frobeniusabbildung ist injektiv. Ihr gemeinsamer Annihilator in F³ ist also eindimensional. ν_AB=n_AB^[2] liegt darin, weil n_AB(A)=n_AB(B)=0. Also gilt k_B∈Fν_AB, und das ist die AB-Markierungsrichtung an B. **gerechnet (Programm)** — Stichprobe über GF(2⁸) mit 20000 Punktpaaren: keine Abweichung (Anhang B, erste Zeile). **hergeleitet (Prosa)** — Danach gibt RE1 am B-Stern modulo Fν_AB eine Zeile, die nur den einzigen nicht gesperrten B-Slot enthält. Also ist er inaktiv. Alle reinen Relationen liegen auf dem A-Stern. Der letzte Teil von KK2 widerspricht dem, angewandt mit RS4 auf eine Relation mit höchstens zwei H. Trägt. Weder D_v als Bild noch d_v=0 wird gebraucht, auch nicht bei m(v)=6 mit unbelegtem Zweierblock.

## 4. Kontrollpunkt 4: ES5

**hergeleitet (Prosa)** — Lage. Der v-freie B-Slot L hat Komplement w. Dann gilt b=1 und f=0. Der andere B-Slot hat Komplement u und, wegen höchstens einer v-freien Kante, das Ziel v. Es folgen a=3 und m(v)=5. L markiert an P_v (TC4). **Präzisierung:** TC4 sagt nicht wörtlich, dass P_v ein Zweierblock ist. Es folgt so: h_E(v) ist nichtnullig und liegt allein an P_v, also z_{E,P_v}≠0 in ν_E-Richtung. d_L ist eine davon verschiedene Richtung, denn die Normalen sind verschieden. Also ist dim X_{P_v}=2, und mehr als zwei Dimensionen sind wegen G_P⊆(P^[2])⊥ nicht möglich. Die übrigen 8−2=6 E-Blöcke sind Einerblöcke. Die fünf Λ-Geraden außer L sitzen an fünf verschiedenen davon, der sechste ist Q. Also ist Q_E an P und Q je eindimensional.

**hergeleitet (Prosa)** — Fallteilung. Wegen κ≠0 gilt κ_P≠0 oder κ_Q≠0, und das ist vollständig.

- **κ_P≠0:** P ist ein Zweierblock und wird von jedem H gemieden. KK4 setzt d_c≡0 und sperrt die einzige Λ-Richtung L an P. Der andere B-Slot ist u-gesperrt, also liegen alle reinen Relationen auf dem A-Stern. Der letzte Teil von KK2 widerspricht dem.
- **κ_P=0:** Dann ist κ_Q≠0, also k_Q≠0 und Q∈K. Q wird von jedem H gemieden. Der zweite Restblock P ist ein von allen H gemiedener Zweierblock. Das ist wörtlich die Bedingung in KK4, letzter Satz, also g_H=0 für alle H und d=3 (RS3). Die Nullspalten stimmen.

**hergeleitet (Prosa)** — Rückhebung. Aus κ_P=0 folgt pr_P k∈Fd_L. Weil M blocktreu ist, gilt pr_E K₂(v)=M_P(v)pr_P k. Die anderen E-Blöcke sind bei v null. d_L ist Eigenrichtung von M_P(v) zum Eigenwert (v+b_L)(v+w)≠0. Also gilt pr_E K₂(v)∈F pr_E w_L. K₂(v) und w_L liegen in V∞, und pr_E ist dort injektiv. Also ist K₂(v)=θw_L mit θ≠0. Die B-Komponente ist dann θ(w_L)_B≠0 in L-Richtung, also k_B∈Fν_L. RE1 am B-Stern modulo Fν_L enthält nur noch c_AB, denn der andere B-Slot ist gesperrt. Also ist c_AB=0. B-Restriktionsrang ≤1<d−1=2, Widerspruch zu KK2. Trägt. Nebenbei: Am A-Stern bleiben dann drei A-Slots mit einer nichttrivialen Zeile, also Rang ≤2<3=d. Das ist ein zweiter, gleichwertiger Abschluss.

## 5. Kontrollpunkt 5: ES6

**hergeleitet (Prosa)** — Lagefilter. Aus m(v)=4, m(u)≤2, m(w)≤2 folgen a+c=3, a+b≥3 und b+f≤1. Die Lösungen sind (a,b,c,f)∈{(3,0,0,·),(3,1,0,0),(2,1,1,0)}. Bei c=0 meiden beide B-Slots v, beide Ausnahmen teilen B, und der Lagefilter verwirft das. (a,c)=(1,2) verlangt b≥2, gegen b≤1. Es bleibt genau (2,1,1,0), wie OB §3 samt Randbemerkung. Dann ist L_A der A-Slot mit Komplement u, und die anderen beiden A-Slots haben Komplement v. L_B ist der B-Slot mit b_j≠v. Die B-Komplemente sind einmal u und einmal w, wegen b=1. L_B kann jedes der beiden tragen. A ist nichtkonstant, weil f=0. ES1 gibt also γ_H=u, und ES2 gilt.

**hergeleitet (Prosa)** — Rückhebung. Nach TC4 tragen bei m=4 beide Ausnahmen den eigenen Zweierblock P_v, und X_{P_v}=Fd_{L_A}⊕Fd_{L_B}. Die übrigen E-Blöcke sind bei v null. Also gilt pr_E K₂(v)∈pr_E⟨w_{L_A},w_{L_B}⟩, und wegen der Injektivität von pr_E auf V∞ folgt K₂(v)∈⟨w_{L_A},w_{L_B}⟩. Dafür reicht der Spann, die Eigenbasis wird nicht gebraucht. An A gilt K₂(v)_A=0. w_{L_B} verschwindet an A, w_{L_A} nicht. Also fällt w_{L_A} weg, und K₂(v)=θw_{L_B} mit θ≠0. Trägt.

**hergeleitet (Prosa)** — Komplement von L_B gleich u. Am anderen Ende Y von L_B ist nach ES2 der L_B-Koeffizient von k_Y null. Dann hat auch K₂(v)_Y keine L_B-Komponente. θw_{L_B} hat dort aber eine nichtnullige. Widerspruch, auch wenn Y=C in K₃ ein gemischter Block ist. Der gemischte Fall kommt in der Aufzählung vor. In K₃ trifft die Rückhebung in 52 Verteilungen an C auf die u-Kernsperre, in K₄−e(A) in 104 an C oder D. Das sind Fälle aus ES6 und, im Zweig κ_P=0, aus ES4 (Anhang B).

**hergeleitet (Prosa)** — Komplement von L_B gleich w. Der andere B-Slot ist u-gesperrt, ebenso L_A. Mit k_B∈Fν_{L_B} gibt RE1 c_AB=0. Der B-Rang ist ≤1, also gibt es eine nichtnullige reine Relation mit B-Stern null, getragen von den zwei A-Slots mit Komplement v. KK1 verbietet das. Trägt. **Vereinfachung:** Auch ohne Rückhebung sind am B-Stern nur AB und L_B aktiv. Ihre Richtungen sind verschieden, also gibt es eine nichttriviale Zeile modulo Fk_B, und der B-Rang ist ≤1<d. Die Rückhebung legt nur zusätzlich c_AB=0 fest. Dann genügt statt KK1 auch die A-Injektivität aus KK2: Am A-Stern bleiben zwei A-Slots mit einer nichttrivialen Zeile, also Rang ≤1<d. Die Regelmaschine findet beide Wege (§7).

## 6. Kontrollpunkt 6: Reichweite

**hergeleitet (Prosa)** — Ja. KK §0 sagt ausdrücklich: „keine Annahme an die Skalarität von C,D“. An einem Grad-2-Knoten benutzt KK die beiden EI-Polynome getrennt. ES verwendet an C nur vier Dinge: dass die Λ-Richtungen ν_AC und ν_BC eine Eigenbasis bilden; die EI-Wurzeln je Richtung (ES2, ES4, ES6); die Annihilation ⟨ν_AC,A^[2]⟩=0 (ES4); und dass H den Zweierblock C meidet. Skalare Blöcke werden nur an A und B gebraucht: im lokalen Test von KK2, für γ_H∈r_X, für M_A(v)=0 und für das skalar invertierbare M_B(v). Die Zählformeln aus TC1 und der Lagefilter hängen nicht von C ab. Ein gemeinsames Wurzelpaar an C wäre nur in BM2 für zwei eigene Parameter von Belang und kommt hier nicht vor. Nichtskalares C in K₃ (2+1+0) ist also für KK und ES mit erfasst.

## 7. Rechenblock

**gerechnet (Programm)** — `es.py` (Anhang A) setzt auf der Slotaufzählung von `bmcheck.py` auf. Dafür nimmt es alle 6496 kanonischen TC1-Verteilungen mit genau einem häufigen Wert β, jeweils in jeder Form. Es behält die Verteilungen, die den TC4-Lagefilter (`placement_one`) bestehen. BM3 und der Lagefilter weichen in keiner Verteilung voneinander ab. Für jede Verteilung durchläuft das Programm jede zugelassene Gestalt des eigenen Blocks: bei m=6 Einer- oder Zweierblock, sonst Zweierblock. Dazu kommt jeder nichtleere κ-Träger auf Q_E. Dann macht es drei Dinge:

1. Es ordnet den Fall von ES zu und kontrolliert die Strukturaussagen des Falls. Das sind: beide Zentren nichtkonstant bei β=u; a≤1 bei β=w; b≤1, höchstens eine v-freie Kante und ein u-gesperrter B-Slot bei ES4/ES5; die Lage in ES5; (a,b,c,f)=(2,1,1,0), außen disjunkt und die Komplemente in ES6. Dazu kommen die EI-Wurzeln ≠u am anderen Ende jeder Slotkante mit Komplement u.
2. Es lässt eine Regelmaschine über alle Zweige laufen. Sie kennt nur die Regeln aus ES und KK: γ_H aus ES1, u-Sperre, u-Kernsperre, Kontraktion bei v mit generischer Liste der überlebenden Beiträge, KK4-Sperre, d=3 nach KK4, Rückhebung bei v, RE1 bei bekannter k_X-Richtung, Sternschranken aus KK2, KK1 und Büschel.
3. Es wiederholt Schritt 2 jeweils ohne eine Regel.

Ergebnisse:

- Jede (β,m) aus der ES-Tabelle tritt auf: u⁵, v⁴, v⁵, v⁶, w⁵, w⁶. Keine Strukturaussage schlägt fehl.
- Mit allen Regeln überlebt in keiner Form ein Zweig.
- Gegenprobe: Ohne die Kontraktion überleben 28 Verteilungen (ES4, m(v)=6, P_v Einerblock). Ohne die u-Kernsperre überleben 20 (ES4 mit v-freiem B-Slot mit Komplement u). Ohne KK4-Sperre bzw. ohne d=3 überleben je 20 (ES5). Ohne γ_H bzw. die u-Sperre überleben 388/368/348 bzw. 164/154/144.
- Ohne KK1 bzw. ohne Rückhebung überlebt nichts. Dort trägt jeweils ein zweiter Weg: die A-Injektivität bzw. die Kontraktion. Das entspricht der Vereinfachung zu ES6.

**gerechnet (Programm)** — Kontrolle zu K₄−e(A): `placement_one` enthält TC2 nicht und lässt daher 80 Verteilungen mit (4) bei v durch. Auch dort schließt die Regelmaschine. ES behandelt diese Fälle nicht, weil TC2 sie schon verwirft. Ich werte das nur als Hinweis, dass ES6 nicht von der Form abhängt.

**hergeleitet (Prosa)** — Reichweite der Rechnung: Sie ist Kombinatorik über Lagen und Fallzweige. Die algebraischen Einzelschritte sind die Prosa oben. Nur der Annihilatorschritt und die Unabhängigkeit von B und P_v sind numerisch über GF(2⁸) nachgerechnet.

## 8. Bilanz

**hergeleitet (Prosa)** — ES1–ES6 tragen. Die Präzisierung zu ES5 (Zweierblock P_v) und die Vereinfachung zu ES6 (Rückhebung bei Komplement w entbehrlich) ändern kein Ergebnis. Punkt 6: ja. **offen** — Eingänge, die hier nicht Gegenstand waren: KK1–KK8, BM1–BM3, TC4 (einschließlich des Quartikrangs C9/C10 für z_{E,P}≠0), TK5′, RS1–RS7 und SE. Ebenso die Aussage in ES §2, dass (6,4,0) ohne E nicht erfasst ist.

## Anhang A: Code

**gerechnet (Programm)** — Python 3.13, keine Zusatzpakete. Das Skript braucht zusätzlich `bmcheck.py` im selben Verzeichnis. Die Datei ist unverändert aus `opus-gegenlesung-a9-bc1-drei-formen.md`, Anhang A, ausgeschnitten (SHA-256 beginnt mit `b29c1992`). Weitere Dateien braucht das Skript nicht. `kk7.py` aus `opus-gegenlesung-a9-kopplung-k.md`, Anhang A, wird nicht importiert, diente aber als Vorlage für die Fallzuordnung und die Regelmaschine. Aufruf: `python3 es.py`. SHA-256 von `es.py` beginnt mit `f90a8da5`.

### `es.py`

```python
#!/usr/bin/env python3
"""Coverage of the single-own-parameter signatures ES1-ES6 in
chatgpt-a9-einer-signaturen.md, on top of the slot enumeration of
bmcheck.py (opus-gegenlesung-a9-bc1-drei-formen.md, Anhang A).

For every canonical TC1 slot distribution with exactly one frequent value
beta, every form, the TC4 position filter (bmcheck.placement_one) and BM3,
every admissible own block P_beta (one- or two-dimensional where the
file allows both) and every support of kappa on the quotient Q_E, the
script
  1. assigns the case of the file (ES1-u, ES3, ES4, ES5, ES6-u, ES6-w)
     and checks the structural claims stated for it;
  2. runs an abstract rule engine that uses only the rules the file
     states (defect value gamma_H, u-lock, u-kernel lock, contraction
     at v with A^[2], KK4 lock, lift at v, star bounds KK2, KK1, pencil)
     over all branches and reports any branch without contradiction;
  3. repeats 2 with one rule left out each (control: rules not vacuous).
Combinatorics only; the algebraic steps are the prose.  Plus a small
GF(2^8) check of the annihilator step of ES4."""
import itertools, random, sys
sys.path.insert(0, '.')
import bmcheck as M

EDGES = M.EDGES
ASTAR = ['AB', 'A1', 'A2', 'A3']
BSTAR = ['AB', 'B1', 'B2']
ASLOT = ['A1', 'A2', 'A3']
BSLOT = ['B1', 'B2']
RX = {'A': M.rA, 'B': M.rB}


def nodes(form, e):
    return M.FORMS[form][e]


def other_end(form, e):
    a, y = nodes(form, e)
    return y


def param_at(P, form, e, N):
    """parameter of line e at its outer marking N"""
    if e == 'AB':
        return P[e][N]
    c, y = nodes(form, e)
    return P[e][c[0]] if N == c else P[e]['Y']


def ei_roots(P, form, e, N):
    """roots of the eigenpolynomial of the e-direction at outer node N:
    the parameters of e at its two other markings"""
    allp = {'E': P[e]['E']}
    for n in nodes(form, e):
        allp[n] = param_at(P, form, e, n)
    return {t for k, t in allp.items() if k != N}


def dists():
    newpool = ['n1', 'n2', 'n3', 'n4', 'n5']
    Aopts = [(p, t) for p in ('u', 'v') for t in ['w'] + newpool]
    Bopts = [(q, t) for q in ('u', 'w') for t in ['v'] + newpool]
    seen = set()
    out = []
    for combo in itertools.product(Aopts, Aopts, Aopts, Bopts, Bopts):
        slots = dict(zip(['A1', 'A2', 'A3', 'B1', 'B2'], combo))
        ren, nxt, o = {}, 0, {}
        for e in ['A1', 'A2', 'A3', 'B1', 'B2']:
            p, t = slots[e]
            if t.startswith('n'):
                if t not in ren:
                    ren[t] = newpool[nxt]; nxt += 1
                t = ren[t]
            o[e] = (p, t)
        c = tuple(sorted(o.items()))
        if c in seen:
            continue
        seen.add(c)
        out.append(dict(c))
    return out


def own_structures(m):
    """(dimension of P_beta, quotient blocks).  'Pb' = own block, 'Q*' =
    non-own one-blocks without Lambda."""
    if m == 6:
        return [(1, ['Pb', 'Q']), (2, ['Pb2'])]
    if m == 5:
        return [(2, ['Pb', 'Q'])]
    return [(2, ['Q1', 'Q2'])]


ALL = frozenset({'gamma', 'ulock', 'kern', 'contract', 'kk4', 'd3', 'lift',
                 're1', 'star', 'kk1', 'pencil'})


def engine(form, P, beta, m, exc, use=ALL, log=None):
    """Return list of surviving branches (empty = every branch contradicts)."""
    tA = {P[e]['A'] for e in ASTAR}
    tB = {P[e]['B'] for e in BSTAR}
    nonconst = {'A': len(tA) > 1, 'B': len(tB) > 1}
    survivors = []
    for dim, qblocks in own_structures(m):
        if qblocks == ['Pb2']:
            supports = [('Pb2',)]
        else:
            supports = [s for k in (1, 2) for s in itertools.combinations(qblocks, k)]
        for supp in supports:
            contra = []
            # defect value gamma_H (ES1)
            gam_u = False
            if 'gamma' in use:
                allowed = None
                for X in 'AB':
                    if nonconst[X]:
                        allowed = set(RX[X]) if allowed is None else allowed & RX[X]
                if allowed is not None:
                    allowed.discard(beta)
                    if not allowed:
                        contra.append('gamma: no admissible defect value')
                    elif allowed == {'u'}:
                        gam_u = True
            # quotient dimension d
            if qblocks == ['Pb2']:
                d = 3 if 'd3' in use else 2
            elif len(supp) == 1:
                oth = [q for q in qblocks if q not in supp][0]
                d = 3 if ('d3' in use and oth == 'Pb' and dim == 2) else 2
            else:
                d = 2
            zero = set()
            if gam_u and 'ulock' in use:
                zero |= {e for e in ASLOT + BSLOT if P[e]['Y'] == 'u'}
            kern = gam_u and 'kern' in use

            def kern_zero(e, N):
                # coefficient of k_N on the e-direction vanishes (ES2)
                return kern and N not in ('A', 'B') and 'u' not in ei_roots(P, form, e, N)
            # KK4 lock at own two-block with kappa != 0
            if 'kk4' in use and 'Pb' in supp and dim == 2:
                zero |= set(exc)
            kdir = {'A': None, 'B': None}
            mixed_kern = False
            if beta == 'v':
                # contraction of pi_0 K2(v) with A^[2] (ES4): survivors must sit at B
                if 'contract' in use:
                    surv = []
                    for e in EDGES:
                        if 'A' in nodes(form, e):
                            continue                         # n_e(A)^2 = 0
                        for N in nodes(form, e):
                            if 'v' in ei_roots(P, form, e, N):
                                continue                     # M_N(v) kills it
                            if kern_zero(e, N):
                                continue
                            surv.append((N, e))
                    if all(N == 'B' for N, e in surv):
                        kdir['B'] = 'AB'
                # lift at v (ES5 with kappa_P = 0, ES6)
                if 'lift' in use and ((m == 5 and 'Pb' not in supp) or m == 4):
                    R = [e for e in exc if 'A' not in nodes(form, e)]
                    if not R:
                        contra.append('lift: K2(v)=0')
                    elif len(R) == 1:
                        L = R[0]
                        N = other_end(form, L) if L != 'AB' else None
                        if N is not None and kern_zero(L, N):
                            contra.append('lift vs u-kernel lock')
                            if N in ('C', 'D'):
                                mixed_kern = True
                        if 'B' in nodes(form, L):
                            if kdir['B'] not in (None, L):
                                contra.append('k_B two directions')
                            kdir['B'] = L

            # RE1 at a centre with k_X on a known line L: the single row
            # modulo k_X kills a single remaining active line (ES4-ES6)
            if 're1' in use:
                for Xc, star in (('A', ASTAR), ('B', BSTAR)):
                    L = kdir[Xc]
                    if L is not None:
                        rest = [e for e in star if e not in zero and e != L]
                        if len(rest) == 1:
                            zero.add(rest[0])

            def star_ub(Xc, star):
                Nn = [e for e in star if e not in zero]
                L = kdir[Xc]
                if L is not None:
                    c = 1 if [e for e in Nn if e != L] else 0
                else:
                    c = 1 if len(Nn) >= 2 else 0
                return len(Nn) - c
            if 'star' in use:
                ubA = star_ub('A', ASTAR)
                ubB = star_ub('B', BSTAR)
                if ubA < d:
                    contra.append(f'A-star rank<={ubA}<d={d}')
                if ubB < d - 1:
                    contra.append(f'B-star rank<={ubB}<d-1={d-1}')
                if 'kk1' in use and ubB < d:
                    rest = [e for e in ASLOT if e not in zero]
                    if len(rest) <= 2:
                        contra.append('B-kernel on <=2 A-slots (KK1)')
            nzL = [e for e in EDGES if e not in zero]
            if 'pencil' in use:
                if all(e in ASTAR for e in nzL):
                    contra.append('all Lambda through A (pencil)')
                if all(e in BSTAR for e in nzL):
                    contra.append('all Lambda through B (pencil)')
            if log is not None:
                log.append((dim, supp, d, contra, mixed_kern))
            if not contra:
                survivors.append(dict(dim=dim, supp=supp, d=d, zero=sorted(zero), kdir=kdir))
    return survivors


def case_of(form, P, beta, m, exc):
    if beta == 'u':
        return 'ES1-u'
    if beta == 'w':
        return 'ES3'
    if m == 4:
        LB = [e for e in exc if e in BSLOT]
        return 'ES6-' + (P[LB[0]]['Y'] if LB else '?')
    if any(e in BSLOT and P[e]['Y'] == 'w' for e in exc):
        return 'ES5'
    return 'ES4'


def claims_of(form, P, slots, beta, m, exc, case):
    bad = []

    def claim(c, t):
        if not c:
            bad.append(t)
    (a, b, c, f), _ = M.tc1(slots)
    tA = {P[e]['A'] for e in ASTAR}
    tB = {P[e]['B'] for e in BSTAR}
    # u-kernel lock premise (ES2): a slot with complement u has EI roots != u
    # at its other end, also at a mixed degree-2 block
    for e in ASLOT + BSLOT:
        if P[e]['Y'] == 'u':
            claim('u' not in ei_roots(P, form, e, other_end(form, e)), 'EI roots avoid u')
    if beta == 'u':
        claim(m == 5 and exc == ['AB'], 'beta=u: m=5, only AB avoids u')
        claim(len(tA) > 1 and len(tB) > 1, 'beta=u: both centres non-constant')
    if beta == 'v':
        claim(len(tA) > 1, 'beta=v: A non-constant')
    if beta == 'w':
        claim(len(tB) > 1, 'beta=w: B non-constant')
        claim(a <= 1, 'beta=w: a<=1')
        claim(m in (5, 6), 'beta=w: m in 5,6')
    if case in ('ES4', 'ES5'):
        claim(b <= 1, 'beta=v: b<=1')
        claim(len(exc) <= 1, 'at most one v-free edge')
        claim(any(P[e]['Y'] == 'u' for e in BSLOT), 'one B-slot u-locked')
    if case == 'ES5':
        L = exc[0]
        o = [e for e in BSLOT if e != L][0]
        claim(m == 5 and b == 1 and a == 3, 'ES5: m(v)=5, b=1, a=3')
        claim(P[o]['Y'] == 'u' and P[o]['B'] == 'v', 'ES5: other B-slot complement u, target v')
    if case.startswith('ES6'):
        claim((a, b, c, f) == (2, 1, 1, 0), 'ES6: (a,b,c,f)=(2,1,1,0)')
        LA = [e for e in exc if e in ASLOT]
        LB = [e for e in exc if e in BSLOT]
        claim(len(LA) == 1 and len(LB) == 1, 'ES6: one v-free edge per star')
        if len(LA) == 1 and len(LB) == 1:
            claim(not (set(nodes(form, LA[0])) & set(nodes(form, LB[0]))), 'ES6: outer-disjoint')
            claim(P[LA[0]]['Y'] == 'u', 'ES6: L_A complement u')
            claim(all(P[e]['Y'] == 'v' for e in ASLOT if e != LA[0]), 'ES6: other A-slots complement v')
            claim(sorted(P[e]['Y'] for e in BSLOT) == ['u', 'w'], 'ES6: B complements u,w')

    return bad


def annihilator_check(trials=20000):
    rnd = random.Random(20261210)
    bad = 0
    for _ in range(trials):
        A = [1, rnd.randrange(256), rnd.randrange(256)]
        B = [1, rnd.randrange(256), rnd.randrange(256)]
        if A == B:
            continue
        sq = lambda v: [M.mul(x, x) for x in v]
        n = [M.mul(A[1], B[2]) ^ M.mul(A[2], B[1]),
             M.mul(A[2], B[0]) ^ M.mul(A[0], B[2]),
             M.mul(A[0], B[1]) ^ M.mul(A[1], B[0])]
        nu = sq(n)
        def dot(x, y):
            r = 0
            for p, q in zip(x, y):
                r ^= M.mul(p, q)
            return r
        ok = (M.rank([sq(A), sq(B)]) == 2 and dot(nu, sq(A)) == 0
              and dot(nu, sq(B)) == 0 and any(nu))
        # P_v != B independent as affine points
        Pv = [1, rnd.randrange(256), rnd.randrange(256)]
        if Pv != B:
            ok = ok and M.rank([B, Pv]) == 2
        bad += not ok
    return bad


def main():
    print('== ES4 annihilator: (A^[2],B^[2]) independent, common annihilator = F (AxB)^[2];'
          ' B, P_v independent; GF(2^8), mismatches:', annihilator_check())
    D = dists()
    print('canonical distributions:', len(D))
    variants = [('all rules', ALL)] + [(f'without {r}', ALL - {r}) for r in sorted(ALL)]
    for form in M.FORMS:
        cases, bad, nconf = {}, [], 0
        surv = {n: 0 for n, _ in variants}
        ex = {}
        filt = {'TC4 fails': 0, 'BM3 != TC4': 0}
        bm = {}
        mixed = 0
        reasons = {}
        for slots in D:
            P = M.params(slots); mm = M.freq(P)
            hot = sorted(t for t in mm if mm[t] >= 3)
            if len(hot) != 1:
                continue
            beta = hot[0]; m = mm[beta]
            exc, ok = M.placement_one(form, P, beta)
            if ok != M.bm3(form, P, beta):
                filt['BM3 != TC4'] += 1
            if not ok:
                filt['TC4 fails'] += 1
                continue
            bm[(beta, m)] = bm.get((beta, m), 0) + 1
            nconf += 1
            case = case_of(form, P, beta, m, exc)
            cases.setdefault(case, set()).add((beta, m))
            cl = claims_of(form, P, slots, beta, m, exc, case)
            if cl:
                bad.append((slots, case, cl))
            if case.startswith('ES6') and form == 'K4eA':
                filt['ES6 in K4eA (TC2 excludes, not in placement_one)'] = \
                    filt.get('ES6 in K4eA (TC2 excludes, not in placement_one)', 0) + 1
            log = []
            for name, use in variants:
                s = engine(form, P, beta, m, exc, use, log=log if name == 'all rules' else None)
                if s:
                    surv[name] += 1
                    ex.setdefault(name, (case, slots, s[0]))
            mixed += any(x[4] for x in log)
            for x in log:
                key = (case, x[3][0] if x[3] else 'NONE')
                reasons[key] = reasons.get(key, 0) + 1
        print(f'== {form}: single-value distributions passing TC4/BM3: {nconf}; filter: {filt}')
        print(f'   (beta, m) passing: {dict(sorted(bm.items()))}')
        for c in sorted(cases):
            print(f'   {c}: (beta,m) {sorted(cases[c])}')
        print(f'   failed structural claims: {len(bad)}')
        for b_ in bad[:4]:
            print('     ', b_)
        print(f'   configurations where lift meets u-kernel lock at a degree-2 node: {mixed}')
        print('   first contradiction per (case, branch):', dict(sorted(reasons.items())))
        for name, _ in variants:
            line = f'   engine [{name}]: distributions with a surviving branch: {surv[name]}'
            if name in ex:
                c, sl, br = ex[name]
                line += f'  e.g. {c} slots={sl} branch={br}'
            print(line)


if __name__ == '__main__':
    main()
```

## Anhang B: Rohausgabe

### `python3 es.py` (Laufzeit unter zwei Sekunden)

```
== ES4 annihilator: (A^[2],B^[2]) independent, common annihilator = F (AxB)^[2]; B, P_v independent; GF(2^8), mismatches: 0
canonical distributions: 6496
== K2: single-value distributions passing TC4/BM3: 388; filter: {'TC4 fails': 848, 'BM3 != TC4': 0}
   (beta, m) passing: {('u', 5): 100, ('v', 4): 120, ('v', 5): 108, ('v', 6): 18, ('w', 5): 36, ('w', 6): 6}
   ES1-u: (beta,m) [('u', 5)]
   ES3: (beta,m) [('w', 5), ('w', 6)]
   ES4: (beta,m) [('v', 5), ('v', 6)]
   ES5: (beta,m) [('v', 5)]
   ES6-u: (beta,m) [('v', 4)]
   ES6-w: (beta,m) [('v', 4)]
   failed structural claims: 0
   configurations where lift meets u-kernel lock at a degree-2 node: 0
   first contradiction per (case, branch): {('ES1-u', 'gamma: no admissible defect value'): 300, ('ES3', 'A-star rank<=1<d=2'): 90, ('ES3', 'A-star rank<=1<d=3'): 42, ('ES4', 'B-kernel on <=2 A-slots (KK1)'): 48, ('ES4', 'B-star rank<=1<d-1=2'): 18, ('ES4', 'all Lambda through A (pencil)'): 182, ('ES4', 'lift vs u-kernel lock'): 64, ('ES4', 'lift: K2(v)=0'): 24, ('ES5', 'A-star rank<=2<d=3'): 20, ('ES5', 'all Lambda through A (pencil)'): 40, ('ES6-u', 'lift vs u-kernel lock'): 180, ('ES6-w', 'A-star rank<=1<d=2'): 180}
   engine [all rules]: distributions with a surviving branch: 0
   engine [without contract]: distributions with a surviving branch: 28  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without d3]: distributions with a surviving branch: 20  e.g. ES5 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'n2')} branch={'dim': 2, 'supp': ('Q',), 'd': 2, 'zero': ['AB', 'B1'], 'kdir': {'A': None, 'B': 'B2'}}
   engine [without gamma]: distributions with a surviving branch: 388  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': [], 'kdir': {'A': None, 'B': None}}
   engine [without kern]: distributions with a surviving branch: 20  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'n2'), 'B2': ('w', 'v')} branch={'dim': 2, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without kk1]: distributions with a surviving branch: 0
   engine [without kk4]: distributions with a surviving branch: 20  e.g. ES5 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'n2')} branch={'dim': 2, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without lift]: distributions with a surviving branch: 0
   engine [without pencil]: distributions with a surviving branch: 102  e.g. ES4 slots={'A1': ('v', 'w'), 'A2': ('v', 'n1'), 'A3': ('v', 'n1'), 'B1': ('u', 'v'), 'B2': ('u', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1', 'B2'], 'kdir': {'A': None, 'B': 'AB'}}
   engine [without re1]: distributions with a surviving branch: 28  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': 'AB'}}
   engine [without star]: distributions with a surviving branch: 122  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['A1', 'A2'], 'kdir': {'A': None, 'B': None}}
   engine [without ulock]: distributions with a surviving branch: 164  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': [], 'kdir': {'A': None, 'B': None}}
== K3: single-value distributions passing TC4/BM3: 368; filter: {'TC4 fails': 868, 'BM3 != TC4': 0}
   (beta, m) passing: {('u', 5): 100, ('v', 4): 100, ('v', 5): 108, ('v', 6): 18, ('w', 5): 36, ('w', 6): 6}
   ES1-u: (beta,m) [('u', 5)]
   ES3: (beta,m) [('w', 5), ('w', 6)]
   ES4: (beta,m) [('v', 5), ('v', 6)]
   ES5: (beta,m) [('v', 5)]
   ES6-u: (beta,m) [('v', 4)]
   ES6-w: (beta,m) [('v', 4)]
   failed structural claims: 0
   configurations where lift meets u-kernel lock at a degree-2 node: 52
   first contradiction per (case, branch): {('ES1-u', 'gamma: no admissible defect value'): 300, ('ES3', 'A-star rank<=1<d=2'): 90, ('ES3', 'A-star rank<=1<d=3'): 42, ('ES4', 'B-kernel on <=2 A-slots (KK1)'): 48, ('ES4', 'B-star rank<=1<d-1=2'): 18, ('ES4', 'all Lambda through A (pencil)'): 182, ('ES4', 'lift vs u-kernel lock'): 64, ('ES4', 'lift: K2(v)=0'): 24, ('ES5', 'A-star rank<=2<d=3'): 20, ('ES5', 'all Lambda through A (pencil)'): 40, ('ES6-u', 'lift vs u-kernel lock'): 150, ('ES6-w', 'A-star rank<=1<d=2'): 150}
   engine [all rules]: distributions with a surviving branch: 0
   engine [without contract]: distributions with a surviving branch: 28  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without d3]: distributions with a surviving branch: 20  e.g. ES5 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'n2')} branch={'dim': 2, 'supp': ('Q',), 'd': 2, 'zero': ['AB', 'B1'], 'kdir': {'A': None, 'B': 'B2'}}
   engine [without gamma]: distributions with a surviving branch: 368  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': [], 'kdir': {'A': None, 'B': None}}
   engine [without kern]: distributions with a surviving branch: 20  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'n2'), 'B2': ('w', 'v')} branch={'dim': 2, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without kk1]: distributions with a surviving branch: 0
   engine [without kk4]: distributions with a surviving branch: 20  e.g. ES5 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'n2')} branch={'dim': 2, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without lift]: distributions with a surviving branch: 0
   engine [without pencil]: distributions with a surviving branch: 102  e.g. ES4 slots={'A1': ('v', 'w'), 'A2': ('v', 'n1'), 'A3': ('v', 'n1'), 'B1': ('u', 'v'), 'B2': ('u', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1', 'B2'], 'kdir': {'A': None, 'B': 'AB'}}
   engine [without re1]: distributions with a surviving branch: 28  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': 'AB'}}
   engine [without star]: distributions with a surviving branch: 112  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['A1', 'A2'], 'kdir': {'A': None, 'B': None}}
   engine [without ulock]: distributions with a surviving branch: 154  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': [], 'kdir': {'A': None, 'B': None}}
== K4eA: single-value distributions passing TC4/BM3: 348; filter: {'TC4 fails': 888, 'BM3 != TC4': 0, 'ES6 in K4eA (TC2 excludes, not in placement_one)': 80}
   (beta, m) passing: {('u', 5): 100, ('v', 4): 80, ('v', 5): 108, ('v', 6): 18, ('w', 5): 36, ('w', 6): 6}
   ES1-u: (beta,m) [('u', 5)]
   ES3: (beta,m) [('w', 5), ('w', 6)]
   ES4: (beta,m) [('v', 5), ('v', 6)]
   ES5: (beta,m) [('v', 5)]
   ES6-u: (beta,m) [('v', 4)]
   ES6-w: (beta,m) [('v', 4)]
   failed structural claims: 0
   configurations where lift meets u-kernel lock at a degree-2 node: 104
   first contradiction per (case, branch): {('ES1-u', 'gamma: no admissible defect value'): 300, ('ES3', 'A-star rank<=1<d=2'): 90, ('ES3', 'A-star rank<=1<d=3'): 42, ('ES4', 'B-kernel on <=2 A-slots (KK1)'): 48, ('ES4', 'B-star rank<=1<d-1=2'): 18, ('ES4', 'all Lambda through A (pencil)'): 182, ('ES4', 'lift vs u-kernel lock'): 64, ('ES4', 'lift: K2(v)=0'): 24, ('ES5', 'A-star rank<=2<d=3'): 20, ('ES5', 'all Lambda through A (pencil)'): 40, ('ES6-u', 'lift vs u-kernel lock'): 120, ('ES6-w', 'A-star rank<=1<d=2'): 120}
   engine [all rules]: distributions with a surviving branch: 0
   engine [without contract]: distributions with a surviving branch: 28  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without d3]: distributions with a surviving branch: 20  e.g. ES5 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'n2')} branch={'dim': 2, 'supp': ('Q',), 'd': 2, 'zero': ['AB', 'B1'], 'kdir': {'A': None, 'B': 'B2'}}
   engine [without gamma]: distributions with a surviving branch: 348  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': [], 'kdir': {'A': None, 'B': None}}
   engine [without kern]: distributions with a surviving branch: 20  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'n2'), 'B2': ('w', 'v')} branch={'dim': 2, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without kk1]: distributions with a surviving branch: 0
   engine [without kk4]: distributions with a surviving branch: 20  e.g. ES5 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'n2')} branch={'dim': 2, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': None}}
   engine [without lift]: distributions with a surviving branch: 0
   engine [without pencil]: distributions with a surviving branch: 102  e.g. ES4 slots={'A1': ('v', 'w'), 'A2': ('v', 'n1'), 'A3': ('v', 'n1'), 'B1': ('u', 'v'), 'B2': ('u', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1', 'B2'], 'kdir': {'A': None, 'B': 'AB'}}
   engine [without re1]: distributions with a surviving branch: 28  e.g. ES4 slots={'A1': ('v', 'n1'), 'A2': ('v', 'n1'), 'A3': ('v', 'n2'), 'B1': ('u', 'v'), 'B2': ('w', 'v')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['B1'], 'kdir': {'A': None, 'B': 'AB'}}
   engine [without star]: distributions with a surviving branch: 102  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': ['A1', 'A2'], 'kdir': {'A': None, 'B': None}}
   engine [without ulock]: distributions with a surviving branch: 144  e.g. ES3 slots={'A1': ('u', 'w'), 'A2': ('u', 'w'), 'A3': ('v', 'w'), 'B1': ('w', 'n1'), 'B2': ('w', 'n1')} branch={'dim': 1, 'supp': ('Pb',), 'd': 2, 'zero': [], 'kdir': {'A': None, 'B': None}}
```
