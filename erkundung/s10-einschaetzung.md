# S10-08: Einschätzung zum Lemma über V_0 und zu ⟨4,2,m⟩ (Stufe 10)

> **Hinweis vorab.** Das ist die Einschätzung, die `PROTOKOLL.md` Version 0.12, Abschnitt 3, Stufe 10, Absatz „Ergebnis“ verlangt. Sie ist eine Erkundung. Nichts in dieser Datei hat einen Status über **behauptet**, und diese Datei setzt keinen Status. Sie beweist nichts, rechnet nichts Neues und beginnt keinen Angriff. Alle mathematischen Aussagen aus den Berichten der Stufe sind Rechnungen von Subagenten ohne Prüfung nach Abschnitt 5. Nichts davon ist in Lean gebaut, kein Mensch vom Fach hat etwas davon gelesen, und nichts davon ist öffentlich als Ergebnis zu bezeichnen. Den Status setzt nur der Orchestrator.

- Auftrag: S10-08, Stufe 10, Runde 3. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-kgmlfe` (Basis `main` bei `6fdfd2a`).
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitte 1 bis 3 (Stufe 10 im Wortlaut) und 5; `STATUS.md`; `LOG.md` ab dem Eintrag vom 29.11.2026 „Zwei weitere Fremdmodell-Anfragen außerhalb der Stufen“; als Muster `erkundung/s7-einschaetzung.md`. Ganz die sieben Berichte `erkundung/s10-01-lemma-ungleichung.md`, `s10-02-literatur.md`, `s10-03-pruefbericht.md`, `s10-04-kurzer-weg.md`, `s10-05-n4-laenge-6m1.md`, `s10-06-n4-laenge-6m1.md`, `s10-07-rechnung.md`; aus `lit/WACHE.md` den letzten Eintrag (30.11.2026, S10-LW). Aus `lean/` nur die Zeilenzahlen der Dateien `lean/YangBounds/Fam*.lean` und `S8Kpp*.lean` (`wc -l`) und die Gliederung von `lean/prosa/s8_familie_bauplan.md`.
- Nicht gelesen: `erkundung/astra-erweiterung/`, `erkundung/gemini-frage/`, `archiv/`, `pruefvermerke/`, die Programme und Ausgaben unter `erkundung/s10-0x/`. Keine Aussage hier stützt sich auf ein Urteil eines Fremdmodells.
- Keine Subagenten, kein Fremdmodell, kein Abruf aus dem Netz, kein Lean-Bau, keine eigene Rechnung außer dem Zählen von Zeilen.
- Eingeblendet war der Index des Projektgedächtnisses und ungefragt die Einzeleinträge `lean-yang-bounds` und `yang-n3-teil2-lean` (Inhalt von Lean-Dateien aus Stufe 1, kein Urteil). Benutzt habe ich daraus nichts. Nichts ins Projektgedächtnis geschrieben.

**Kennzeichen.** Bei jeder Aussage steht, wie weit sie belegt ist:

- **[H: S10-xx]** von Hand nachgerechnet durch den genannten Subagenten, ohne Prüfer
- **[P]** zusätzlich vom Prüfer S10-03 Schritt für Schritt gelesen (betrifft nur die Niederschrift S10-01)
- **[R: S10-xx]** an Verfahren oder Zufallsbeispielen gegengerechnet; die Aussagekraft steht jeweils dabei
- **[2×]** von S10-05 und S10-06 unabhängig voneinander gleich gerechnet
- **[A]** nur angenommen, von keinem Subagenten hergeleitet
- **[L]** aus einem Lean-Satzkopf abgelesen (durch den genannten Bericht)
- **[E]** meine eigene Abwägung

---

## 1. Empfehlungen

### 1.1 Lean-Stufe zum Lemma und zum kurzen Weg (Fragen 1 und 2): **lohnt nicht**

Begründung in zwei Sätzen [E]: Der kurze Weg führt zu einer Aussage, die schon als Lean-Satz vorliegt (`MatMulRank.lower_bound_family`, B-036); er ersetzt etwa 500 von rund 2400 Zeilen des Familienbeweises durch zehn neue kleine Aussagen, bringt aber keine neue Schranke. Das Lemma für allgemeines n hat in dieser Stufe keine Anwendung gefunden, die eine neue Schranke ergibt: Für ⟨4,2,m⟩ schließt der Weg, der es benutzt, nach beiden unabhängigen Rechnungen keinen einzigen Restfall (Abschnitt 1.2).

Was die Empfehlung ändern würde, steht in Abschnitt 5.3.

### 1.2 Angriff auf eine untere Schranke für ⟨4,2,m⟩ über 6m + 1 hinaus (Frage 3): **lohnt nicht**

Begründung in zwei Sätzen [E]: Die Gegenprobe ist gescheitert. Für m = 4, wo Länge 25 nach B-034 unmöglich ist, führt der Weg über Z_2, Modulstabilität und das Lemma nach S10-05 und S10-06 übereinstimmend in **keinem** der vier Restfälle zum Widerspruch; in zwei davon ist schon sein erster Schritt (dim K″ = 4m) falsch, und für den zweiten Schritt (K″ unter a_1, a_2, a_3 abgeschlossen) gibt es in keinem Restfall ein Argument.

Die Schranke mit Z_2 selbst stimmt nach beiden Rechnungen, ist aber als Zahlenungleichung gleichwertig zu Yangs Ungleichung (2) und streicht keinen Restfall (Abschnitt 3.2).

### 1.3 Was beide Empfehlungen nicht sagen

- Sie sagen nichts darüber, ob Lemma (A) oder Ungleichung (B) falsch sind. Beide sind nach Niederschrift und Prüfer Schritt für Schritt nachvollzogen und an Daten ohne Verstoß (Abschnitt 2.1).
- Sie sagen nicht, dass R(⟨4,2,5⟩) = 31 möglich ist. Sie sagen nur, dass der in Stufe 10 untersuchte Weg dort nicht trägt.
- Über Wert und Reihenfolge entscheidet Justus. Stufe 10 beginnt keinen Angriff.

---

## 2. Frage 1: Lemma und Ungleichung, auch für allgemeines n

### 2.1 Antwort

**Wortlaut, wie die Niederschrift ihn ausschreibt** [S10-01 2.1, 3.1, 5.2]:

- **Lemma (A).** Für jedes Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K mit (SC) gilt dim V_0 ≤ 2e, mit V_0 = f_0(Ŝ) und e = Σ_t rk α_t − 6m. Stärker (Zusatz A-Z1): dim V_1 ≤ 2e für V_1 = {v ∈ J : a_1·v ∈ J, a_1²·v ∈ J}, und (A-Z2) dasselbe für jede Linearkombination ℓ = λ_1a_1 + λ_2a_2 ≠ 0.
- **Ungleichung (B).** Unter (SC) und (FE) gilt e ≤ 2δ + 2η mit δ = dim K″ − 3m und η = dim 𝒜·K′ − dim K″; gleichwertig 2r − |Y| ≤ 2·dim 𝒜·K′.
- **(A_n), (B_n).** Für ⟨n,2,m⟩ mit n ≥ 3 wörtlich mit e_n = Σ_t rk α_t − 2nm, δ_n = dim K″_n − nm und den Räumen aus S10-01 Abschnitt 5.1.

**Belegstufe:**

| Aussage | Hand | Prüfer | gegengerechnet | Lean |
|---|---|---|---|---|
| (A) für n = 3, Schritte A1 bis A9 | S10-01 | S10-03: jeder Schritt folgt | ja, siehe unten | fehlt (nur Zutaten) |
| A-Z1, A-Z2 | S10-01 | S10-03: folgt | ja | fehlt |
| (B) für n = 3, Schritte B1 bis B8 | S10-01 | S10-03: folgt | ja | fehlt (B1 und B3 als Zutaten vorhanden) |
| (A_n), (B_n), n ≥ 3 | S10-01 (Änderung je Schritt genannt) | S10-03: folgt mit den genannten Änderungen | n = 2, 3, 4 (Prüfer) | fehlt fast ganz |
| (A) bei e = 0 in der Fassung „\|Y\| = 2·dim K′ ⇒ V_0 = 0“ | S10-04 (N-1 bis N-8) | **nicht gelesen** | ja, mit Biss bei N-5 | fehlt |

Die Bedingungen: (A) braucht nur (SC); (B) braucht (SC) und (FE); (SN2) kommt in keinem Schritt vor [H: S10-01; P]. Keiner der Schritte braucht n ≥ 3; die Rechnungen gehen auch für n = 2 durch [H: S10-01; P].

**Was der Prüfer beanstandet** [S10-03, Abschnitt 5]:

- **Ein Fehler:** S10-01 Abschnitt 5.4 sagt, für n ≥ 4 fehle in Lean jedes Gegenstück der Schritte G1 bis G7, auch K′. Das trifft nicht zu: `YangN4Haupt.lean` enthält für `BilinearAlgorithm K (d + 1) 2 m r` die Sätze `G2`, `G3`, `φ_mem_ker`, `J_le_ker`, `finrank_J`, `G5`, `φ0_injective`, also Gegenstücke zu G3 (ii) und Teilen von G3 (i), (iii) und G5 (Befund 6). Der Fehler betrifft nur die Lean-Zuordnung, nicht die Mathematik. Die Niederschrift ist nicht berichtigt (Entscheidung des Orchestrators, Logbuch).
- **Ungenauigkeiten ohne Folgen für die Schritte:** G3 (i) folgt aus dem Beweis von G3 (v), nicht aus seinem Wortlaut (Befund 1); Lean-Zuordnung zu G2 unvollständig, die Gleichung steht in `W_ap` (Befund 2); G5 nennt Dimensionstreue statt Injektivität (Befund 3); `cVec alg 0 = 0` gilt nur unter (SC) (Befund 4); Voraussetzungen von `Fam.satzG_G0_G3_fam` unvollständig genannt (Befund 5); G7 ohne eigene Zeile (Befund 7); Namensgleichheit bei π (Befund 8).
- **Nicht nachsehbar:** das „andere e“ in `K327CaseE2*`, `K327CaseE3*` und `lean/prosa/s5_327_kette.md` und der Wortlaut von `S8.kappa` (Befund 9, nicht auf der Positivliste).

**Gegenrechnungen und ihre Aussagekraft:**

| Rechnung | Umfang | Ergebnis | Aussagekraft [E] |
|---|---|---|---|
| S10-01 6.2, über ℚ | 240 Zeilen: vier gespeicherte Verfahren, aufgespaltene, Standard- und Interpolationsverfahren | kein Verstoß; bei (B) Gleichheit an den Interpolationsverfahren | gering für (A): nirgends dim V_0 > 0, also nur 0 ≤ 2e; mittel für (B), weil Gleichheit vorkommt |
| S10-03 Anhang B, über GF(2), GF(3), GF(5), GF(7), eigene Programme ohne Kenntnis von S10-01 | etwa 17 450 Verfahren, n = 2, 3, 4, m = 1, 2, 3; davon 11 773 mit dim V_0 > 0 | kein Verstoß; größter Quotient dim V_0 / 2e = 1/8; Gleichheit in (A) nie | die einzige Rechnung mit V_0 ≠ 0; aber nur kleine m und künstlich gebaute Verfahren; (B) fast nur an Fällen mit V_0 = 0 |
| S10-04 5.2, über ℚ | 48 Zeilen an den Verfahren für ⟨3,2,5⟩, ⟨3,2,6⟩, ⟨3,2,7⟩ | N-3, N-4, N-7 erfüllt; u = s = 0 auf D_1 bei e = 0 erfüllt und in einer Zeile mit e = 4 verletzt | zeigt, dass der Schluss N-5 wirklich an e = 0 hängt; V_0 = 0 überall |
| S10-07, über ℚ | elf Verfahren (vier aus `verfahren/`, sieben aus S7-07), je 13 Basiswechsel | (A) und (B) ohne Verstoß; dim V_0 = 0 überall | gering: (A) nur als 0 ≤ 2e, (B) nur als e ≤ 2e (Abschnitt 5) |

**Antwort auf Frage 1** [E]: Nach der Niederschrift und dem Prüfer folgen Lemma (A) und Ungleichung (B) für n = 3 Schritt für Schritt, und mit den genannten Änderungen auch für jedes n ≥ 3. Das ist die Lesung eines Subagenten und eines Prüfers, beide aus derselben Modellfamilie, ohne Lean und ohne Menschen vom Fach. Die Gedanken selbst stammen nach S10-01 (Abschnitt „Herkunft der Gedanken“) aus der Prosa von GPT 6.2 Astra; der Prüfer hat diese Quelle nicht gesehen, die Prüfung betrifft also nur die Niederschrift. Die Gegenrechnungen haben keinen Verstoß gefunden; einen Fall, in dem (A) knapp wird, hat keine erzeugt.

### 2.2 Was in Lean vorliegt und was fehlt

Für n = 3 und beliebige m, r liegen die Grundlagen vor: Brent-Gruppen, (D), (C′), G3 (v), K^r = K″ + b_0·K′, Faserzerlegung eines 𝒜-Moduls (`Fam.scaled_basics_gen`, `Fam.brent_groups_gen`, `Fam.decomp_gen`, `K327.decomp_W_Theta_eq_zero`, `K327.fiber_decomposition`) [L: S10-01 2.4, 3.3; P]. Es fehlen: G6 (Σ_t rk α_t = 2r − |Y|), die Begriffe e, δ als Zahl, η, M = 𝒜·K′, D, Ψ, u(h), s(h), alle Schritte A1 bis A9 und B2, B4 bis B8. Für n ≥ 4 fehlt fast alles außer den Grundsätzen in `YangN4Haupt.lean` (Befund 6).

Zwei Namensfallen für einen späteren Bau [S10-01 Abschnitt 4; S10-03 Befunde 8, 9]: e heißt in den Dateien zu 3×2×7 eine andere Zahl (dim(w·P_2) − 3), und `Fam.delta` ist eine lineare Abbildung, nicht die Zahl δ.

### 2.3 Was das Lemma für allgemeines n bringen würde

- **Für n = 3 über die Familie hinaus:** Lemma (A) ist für beliebige m, r formuliert und braucht nur (SC). Es greift aber nur, wo V_0 ≠ 0 und e klein ist. S10-04 5.1 (3) sagt ausdrücklich, dass der Bericht für andere Restklassen oder Längen nichts sagt. Stufe 7 hatte festgestellt, dass außerhalb des Gleichheitsfalls Fälle mit Ŝ = 0 zugelassen sind, dann gibt es kein V_0 (`erkundung/s7-einschaetzung.md` Abschnitt 4 Punkt 4). In Stufe 10 hat niemand eine zweite Anwendung für n = 3 gerechnet. Die Gemini-Prosa nennt eine für m = 5k + 3; sie ist ungeprüft und hier nicht benutzt.
- **Für n = 4:** Der einzige untersuchte Gebrauch ist der Weg aus Frage 3. Dort gilt nach S10-05 4.4 [H: S10-05]: Aus (A_4) in der Fassung A-Z2 und (B_4) folgt dim V_1(ℓ) ≤ 4δ + 4η, unter (SN2) ist aber dim V_1(ℓ) ≤ m − 2. Ein Widerspruch ist also nur bei δ = η = 0 möglich. S10-06 6.3 kommt auf anderem Weg zum selben Punkt: In einem Verfahren mit (a), (b) und (FE) wäre (c) nach (A_4) und (B_4) falsch, der Weg schließt also nur, wenn (c) allein aus den Restfalldaten folgt, und das tut es nicht. Das allgemeine Lemma bringt für ⟨4,2,m⟩ damit nichts, solange (a) und (b) fehlen (Abschnitt 3).
- **Für n ≥ 5** hat Stufe 10 nichts gerechnet.

[E]: Das Lemma für allgemeines n ist als Aussage sauber und billig zu formulieren, hat aber in dieser Stufe keine Anwendung, die eine Schranke verbessert. Ein Lean-Beweis davon allein wäre ein Werkzeug ohne bekannten Abnehmer.

---

## 3. Frage 3: ⟨4,2,m⟩ bei Länge 6m + 1, m = 4 und 5

### 3.1 Die beiden Rechnungen

S10-05 und S10-06 haben unabhängig gerechnet; keiner hat den Bericht des anderen gesehen (beide legen das offen). Beide haben beim Suchen nach Definitionen einzelne Zeilen eines Urteils von Sol gesehen und das offengelegt; S10-06 hat außerdem den Logbucheintrag mit der Zusammenfassung der Sol-Antwort gelesen, weil der Auftrag das Logbuch nennt. Beide haben die Gemini-Auszüge `schritt-5.txt` bis `schritt-7.txt` nur für die Definitionen gelesen. Kein Prüfer hat einen der beiden Berichte gelesen.

### 3.2 Wo sie übereinstimmen [2×]

| Punkt | S10-05 | S10-06 | Belegstufe |
|---|---|---|---|
| Schranke mit Z_2 | dim K″ + 6·dim J ≤ 4·dim K′ + dim Z_2 folgt (S1 bis S6) | folgt (Z1 bis Z7) | [2×] Hand; [R] an 144 bzw. 36 Läufen |
| Voraussetzungen | nur J ⊆ K′, a_i·J ⊆ K′ (abstrakte Fassung) | nur (SC) (in Z1) und a_i·J ⊆ K′ | gleichwertig: S10-05 fasst abstrakt, S10-06 am Verfahren |
| dim Z_2 | = 3m − rk H, Z_2 = ker H | = 3m − rk H, Z_2 = f_0³(ker H) | [2×] Hand; [R] rk H aus Yangs ungeskalierter Form gleich |
| Untere Schranke | dim K″ ≥ dim K′ + 3m − rk L (T1 bis T5) | dim K″ ≥ r − m − rk L (Lemma U) | [2×], dieselbe Zahl |
| Zusammen | Fenster q − rk L ≤ δ ≤ 4r − 23m − rk H; nicht leer genau bei Yangs (2) | t + u = Spielraum in Yangs (2) | [2×]: **als Zahlenungleichung nichts über Yang hinaus, kein Restfall gestrichen** |
| „δ_1(Z_2)“ in der Fremdprosa | nicht wohldefiniert | nicht wohldefiniert | [2×] |
| Restfälle m = 4, r = 25 | (3;3,6), (3;4,7), (3;5,7), (3;5,8) | dieselben | [2×] Hand und je ein eigenes Programm; gleich B-008 und `s3-01` |
| Restfälle m = 5, r = 31 | sieben: (3;3,6), (3;4,7), (3;5,7), (3;5,8), (3;6,8), (3;6,9), (4;6,9) | dieselben | [2×]; gleich `s3-01`, `s3-02` |
| (a) allgemein | bei 6m + 1 immer dim Z_2 ≥ 2m − 4; (a) heißt rk H = m + 4 und erzwingt rk L = q | dasselbe | [2×] |
| (a) je Fall | ja nur in 4-4, 5-6, 5-7; offen (δ ∈ {0, 1}) in 4-3, 5-5; falsch in 4-1, 4-2, 5-1 bis 5-4 (δ ≥ 1 erzwungen) | dasselbe, mit dim K″ statt δ | [2×] |
| Lage bei δ = 0 | K′ = J·P_1, K″ = J·P_2 = K′ ⊕ Θ(J⁴_0), (b) ⟺ J·P_3 = J·P_2 | dasselbe (5.1) | [2×] |
| (b) | in keinem Fall entschieden; Mechanismus aus n = 3 trägt in 4-4, 5-7 nicht (Dimension) | in keinem Fall hergeleitet oder ausgeschlossen; Mechanismus trägt in allen drei (a)-Fällen nicht | [2×] im Ergebnis; Abweichung bei 5-6, siehe 3.3 |
| (c) hinreichend | ein ℓ ≠ 0 mit rk F_ℓ < m/2 | ein γ ≠ 0 mit rk F_γ ≤ (m − 1)/2 | [2×], für m = 4, 5 dieselbe Schwelle (≤ 1 bzw. ≤ 2) |
| (c) aus den Invarianten | in keinem Fall erzwungen | in keinem Fall hergeleitet oder ausgeschlossen | [2×] |
| Normalform (SC), (SN2), (FE) für n = 4 | nur angenommen | nur angenommen | [A] bei beiden; für n = 3 gibt es `frame`, für n = 4 kein Gegenstück |
| Verfahren `4x2x4-r26-s001` | (4;6,11), dim Z_2 = 1, δ = 1, η = 1, e = 0, Schranke mit Z_2 scharf | dim K″ = 17, rk L = 6, rk H = 11, ρ = 4, dim Z_2 = 1, η = 1, e = 0, Spielraum 0 | [2×] [R]; S10-07 rechnet dieselben Werte (δ = 1, η = 1, e = 0) ein drittes Mal |

### 3.3 Wo sie auseinandergehen oder verschieden benennen

Ich löse keine Abweichung auf; ich benenne sie.

1. **dim D_N in den Fällen mit (a), vor allem 5-6.** S10-05 gibt nur die Schranke dim D_N ≤ m − ρ (aus „N liegt im Kern jedes F_γ“), für 5-6 also ≤ 2, und lässt den Mechanismus aus n = 3 dort offen: möglich „nur bei dim D_N = 2 und dim δ_1(D_N⁶) ≥ 9“. S10-06 leitet eine schärfere Schranke her: D³ + Kos(D) ⊆ Z_2 mit dim(D³ + Kos(D)) ≥ 3·dim D + 1 für D ≠ 0, also 3·dim D + 1 ≤ 2m − 4 und **dim D ≤ 1 in allen drei (a)-Fällen**; damit hält S10-06 den Mechanismus auch in 5-6 für unmöglich (höchstens 6 gegen 9 Dimensionen). S10-06 stützt das zusätzlich auf Yangs Folgerung 7 und Lemma 9 (übernommen, nicht nachgerechnet). **Das ist die einzige inhaltliche Abweichung.** Sie ändert nichts an der Gegenprobe (5-6 ist ein Fall für m = 5) und nichts an der Empfehlung: In beiden Lesarten fehlt für (b) in 5-6 jedes Argument.
2. **dim D_N in den übrigen Fällen.** S10-05 nennt Obergrenzen (≤ 1 bei m = 4, ≤ 2 bei m = 5 außer 5-7), S10-06 genaue Werte aus Lemma 13′ (s = 0 erzwungen ⇒ dim N ≥ m − ρ): 1 in 4-1 bis 4-3, 2 in 5-1 bis 5-3 und 5-5, 0 bis 2 in 5-4, 1 in 5-7. Das widerspricht sich nicht.
3. **(c) in 4-4.** S10-05 gibt ein bedingtes „ja“: Die Struktur aus B-013 (Unterfall B, rk F_{γ*} = 1) gäbe dim V_1(ℓ*) ≥ 2, wenn sich die Generizitätswahl dort auf die (SC)-Form überträgt; das ist ausdrücklich nicht nachgerechnet [A]. S10-06 benutzt B-013 nicht und lässt (c) offen; es formt (c) bei D = span{w} um: Die eine lineare Beziehung zwischen den sechs Klassen [a_ia_kw] müsste ein Quadrat sein, und das ist nicht erzwungen. Kein Widerspruch, aber verschiedene Lage des offenen Punkts.
4. **Warum der Weg bei δ ≥ 1 endet.** S10-05 gibt ein allgemeines Argument (4.4): Unter (SN2) ist dim V_1(ℓ) ≤ m − 2, also kann dim V_1(ℓ) ≤ 4δ + 4η bei δ ≥ 1 nie widersprechen. S10-06 sagt nur, der Weg „endet bei (a)“, und rechnet für 4-1 „(B_4) gibt nur e ≤ 4 + 2η“. Im Ergebnis gleich; S10-05 begründet allgemeiner.
5. **Was S10-05 zusätzlich bemerkt.** In 4-4 folgt mit B-013, (A_4) und (B_4) bedingt e ≥ 1 und η ≥ 1; ein Beweis von (b) wäre dort also schon der ganze Ausschluss des Falls, kein leichterer Zwischenschritt (S10-05 Abschnitt 6).
6. **Bezeichnungen, ohne inhaltlichen Unterschied:**

| S10-05 | S10-06 |
|---|---|
| δ = dim K″ − 4m (Zahl), „Fenster“ für δ | Intervall für dim K″, Spielräume t und u |
| D_N | D |
| ℓ, D_ℓ, V_1(ℓ) | ℓ_γ, F_γ, V_1(γ) |
| Schritte S1 bis S6, „Schranke mit Z_2“ | Schritte Z1 bis Z7, „(★)_4“ |
| T1 bis T5, „Θ-Schranke“ | „Lemma U“ |
| Breite des Fensters = Spielraum in Yangs (1) | t + u = Spielraum in Yangs (2) |
| – | G8 (c_iJ, ω_ijJ ⊆ K″), G9 (K^r = K″ + b_0K′), Kos(D), D_2 |

Zu „(1)“ gegen „(2)“: Bei n = 4 ist q = r − 5m, also 3q − 3m = 3(r − 6m), und Yangs (1) und (2) sind dieselbe Ungleichung in zwei Schreibweisen. Beide Berichte sagen also dasselbe.

### 3.4 Gegenprobe m = 4 (Länge 25 ist nach B-034 unmöglich)

Der Auftrag verlangt: Der Weg muss in jedem Restfall zum Widerspruch führen; tut er das nicht, steht das als Befund im Bericht.

**Befund beider Rechnungen [2×]: Der Weg führt für m = 4 in keinem der vier Restfälle zum Widerspruch.**

| Restfall | S10-05 | S10-06 | wo der Weg hängt | womit B-034 den Fall schließt (nach S10-05, aus den Behauptungsdateien übernommen) |
|---|---|---|---|---|
| 4-1 (3;3,6) | nein; δ = 2 erzwungen | nein; dim K″ = 18 erzwungen | bei (a), Schritt falsch | Satz B, dann Satz C |
| 4-2 (3;4,7) | nein; δ = 1 erzwungen | nein; dim K″ = 17 erzwungen | bei (a), Schritt falsch | Satz B |
| 4-3 (3;5,7) | nein; δ ∈ {0, 1} offen | nein; dim K″ ∈ {16, 17} offen | bei (a), nicht entschieden; bei δ = 0 zusätzlich (b), (c) | Satz B |
| 4-4 (3;5,8) | nein, nur bedingt; (a) gilt, (b) offen, (c) bedingt | nein; (a) gilt, (b) und (c) offen | bei (b) | Satz C, Lemma P, Satz E, Satz F |

Für m = 5 hängt der Weg nach beiden Rechnungen an denselben Stellen: in 5-1 bis 5-4 bei (a) (δ ≥ 1 erzwungen, der Schritt ist dort falsch), in 5-5 bei (a) (offen), in 5-6 und 5-7 bei (b) und (c).

Aussagekraft [E]: Die Gegenprobe ist der stärkste Befund der Stufe. Zwei unabhängige Rechnungen kommen mit verschiedenen Begründungen zur selben Tabelle; sie stützen sich nur auf die Restfall-Ungleichungen, die beide selbst neu gezählt haben und die mit B-008 übereinstimmen, und auf die Schranke mit Z_2, die beide Schritt für Schritt hergeleitet haben. Dass der Weg bei m = 4 nichts schließt, was B-034 nicht schon mit ganz anderen Mitteln schließt, ist damit gut belegt, ohne Prüfer.

### 3.5 Rechnung an Verfahren für n = 4 und ihre Aussagekraft

S10-05 (144 Zeilen, 6 Verfahren und daraus gebaute, über 𝔽_p mit p = 2³¹ − 1) und S10-06 (36 Läufe, neun Verfahren, über GF(2³¹ − 1)) finden keinen Verstoß gegen eine der allgemeinen Identitäten und Ungleichungen aus ihren Abschnitten 2 [R]. Kein Verfahren hat die Länge 6m + 1 (für m = 4 gibt es keines, für m = 5 ist keines bekannt, die Suche ist gesperrt); überall ist D_N = 0 und V_1(ℓ) = 0. Die Rechnungen stützen also nur die Ungleichungen, die für jede Länge gelten, nicht die Aussagen über Restfälle. Über (b) und (c) sagen sie nichts.

---

## 4. Frage 2: Kurzer Weg für ⟨3,2,5k+2⟩

### 4.1 Antwort

**Der kurze Weg nach S10-04** [H: S10-04; kein Prüfer]: Der Restfall gibt dim V_0 = 3k − 2 ≥ 1. Der Zählteil von Satz G gibt |Y| = 18k + 8 = 2·dim K′, also e = 0. Das Lemma in der Fassung für e = 0 („|Y| = 2·dim K′ ⇒ V_0 = 0“, nur (SC), für beliebige m, r) gibt V_0 = 0. Widerspruch.

S10-04 findet keine Stelle, an der der Weg bricht, und kein Glied, das entfallen sollte und doch gebraucht wird. Das ist die Rechnung eines Subagenten; ein Prüfer hat sie nicht gelesen. Die Schritte N-1 bis N-8 sind aber eine Umformung von A1 bis A9, die der Prüfer in S10-01 gelesen hat; neu gegenüber S10-01 ist nur, dass bei e = 0 die Abbildung Ψ bijektiv ist und A6 dadurch zu c²·v = 0 wird (N-2, N-5, N-6).

### 4.2 Was der kurze Weg wirklich erspart

Der wichtigste Satz aus S10-04 [H: S10-04, 0 und 2.3]: **e = 0 kommt nicht aus dem Restfall.** Es kommt aus der Faserzählung von Satz G, und die braucht dim K″ = 3m (★), dass K″ ein 𝒜-Modul ist (KS′, GM) und (FE). Die ganze Strecke bis K″ bleibt also; nur der lokale Teil fällt weg.

| Glied aus `lean/prosa/s8_familie_bauplan.md` | im kurzen Weg |
|---|---|
| F-01 bis F-10, F-12 bis F-16, F-21 bis F-25 (20 Glieder) | gebraucht, unverändert (von F-16 nur \|Y\| = 18k + 8) |
| F-11 `Fam.V0_fam` | entfällt |
| F-17 `Fam.G4'_fam` | entfällt |
| F-18 `Fam.operators_fam` | entfällt |
| F-19 `Fam.local_fam` | entfällt |
| F-20 `Fam.kern_fam` | Wortlaut bleibt, neuer Beweis |

[L: S10-04 Abschnitt 3]. Nach meiner Zählung der Zeilen [E, `wc -l`]: `FamG4.lean` 88, `FamOperators.lean` 171, `FamLocal.lean` 244, zusammen 503 Zeilen, dazu der Satz `V0_fam` in `FamV0.lean` (197 Zeilen, die Datei bleibt wegen F-12 und Hilfssätzen). Alle `Fam*.lean` und `S8Kpp*.lean` zusammen haben 2429 Zeilen. Der kurze Weg spart also etwa ein Fünftel des Familienbeweises.

### 4.3 Was er kostet

Neu zu beweisen, alle fehlen in Lean [S10-04 4.1]:

| Nr. | Inhalt | Größe laut S10-04 |
|---|---|---|
| N-1 | Ψ : K′ × K′ → K^Y, (u, s) ↦ (b_0·u − s)\|_Y ist surjektiv (nur (SC)) | mittel, der einzige Schritt mit eigenem Gedanken |
| N-2 | bei \|Y\| = 2·dim K′ ist Ψ injektiv | klein |
| N-3 bis N-7 | u(h), s(h) ∈ K′; b_0·u − s = c_1·(π(h) + b_0·h); u = s = 0; c_1²·v = 0; c_1 injektiv auf D_1 | klein, Rechnungen mit `ring` über vorhandenen Sätzen |
| N-8 | V_0 = ⊥ bei \|Y\| = 2·dim K′ | klein |
| N-9 | in der Familie \|Y\| = 2·dim K′ | Einzeiler |
| N-10 | neuer Beweis von `kern_fam` | klein |

Ein Hindernis, das S10-04 nennt: Lean erklärt π und κ in Koordinaten y ∈ K^m (`piv`, `kappa`, `jv`); N-3 bis N-7 müssen deshalb Koordinaten y, y′ mitführen (Abweichung 4 in S10-01). Nicht nachgesehen hat S10-04, ob `gm_mem_f0N` in `FamGM.lean` mittelbar an `V0_fam` hängt (nur Textsuche ohne Treffer, S10-04 Abschnitt 6).

Der Weg über Ungleichung (B) statt über F-16 wäre länger: Er braucht G6 und (B), die beide in Lean fehlen, und dieselben Glieder bis F-15 [H: S10-04 5.1 (2)].

### 4.4 Gegenprobe k = 1

S10-04 5.2 [L, H: S10-04]: Mit den Lean-Werten des Wegs zu 3×2×7 (dim K′ = 13, |Y| = 26, dim Ŝ = 1) ist e = 0 und dim V_0 = 1. Der Vektor w aus `K327.vector_w` liegt in V_0 ⊆ V_1 und ist ≠ 0; genau ihn verbietet das Lemma bei e = 0. Beide Wege stoßen also beim selben Gegenstand auf den Widerspruch. Aussagekraft [E]: Weil es nach B-035 kein solches Verfahren gibt, vergleicht diese Gegenprobe nur Zahlen und Wortlaute; sie kann nicht zeigen, dass ein Schritt an einem echten Verfahren gilt. Die Rechnung an 48 Zeilen (Abschnitt 2.1) hat Biss nur bei N-5.

### 4.5 Abwägung [E]

- **Für einen Lean-Bau spricht:** Er wäre klein. Acht der zehn neuen Aussagen gelten für beliebige m, r und brauchen nur (SC). Sie gäben Lemma (A) im Fall e = 0 als wiederverwendbares Werkzeug. Der lokale Teil (F-18, F-19), der in Stufe 8 der aufwendigste war, würde entbehrlich.
- **Dagegen spricht:** Die Zielaussage ist schon ein Lean-Satz, bei Palomar eingereicht (dritter Eintrag, Commit `34e45d2`, noch nicht registriert; Logbuch). Ein zweiter Beweis ändert keine Schranke und keinen Eintrag; ein Umbau von `FamKern.lean` würde den eingereichten Stand berühren, was die Stufe ohnehin ausschließt und Justus für den dritten Eintrag ausgeschlossen hat. Als eigene Dateien neben dem Bestand gebaut, wäre er ein Beleg für die Niederschrift S10-01, mehr nicht.
- **Allgemeines n:** bringt nach Abschnitt 2.3 für ⟨4,2,m⟩ nichts, solange (a) und (b) fehlen.

Deshalb „lohnt nicht“ (Abschnitt 1.1).

---

## 5. Fragen 4 und 5

### 5.1 Frage 4: Rechnung an den gespeicherten Verfahren

**Antwort** [R: S10-07]: An elf Verfahren (vier aus `verfahren/`, sieben aus S7-07), exakt über ℚ, je 13 Basiswechsel: (A) und (B) ohne Verstoß; dim V_0 = 0 überall. **Muster für n = 3** (zehn Verfahren, alle der Länge 5m, m = 3 bis 13): dim J·P_d = m, 2m, 3m + e, 3m + e, …; dim K′·P_d = 2m, 3m + e, …; J·P_1 = K′; δ = e, η = 0; K″ = K′ ⊕ K^Ω. e = 0 genau bei den Verfahren mit Profil 4m/m; die vier abweichenden Verfahren aus S7-07 haben e = δ ∈ {1, 2}. Für n = 4 liegt nur ein Verfahren vor (`4x2x4-r26-s001`: e = 0, δ = 1, η = 1, K″ kein 𝒜-Modul); dort kein Muster.

**Aussagekraft** [E]: Das Muster gilt nur für Länge 5m. δ = e folgt bei r = 5m aus K″ = K′ ⊕ K^Ω durch Zählen [H: S10-07 5.2], die Zerlegung selbst und η = 0 sind nur gerechnet. Weil V_0 = 0 und δ = e, prüfen die Zahlen (A) nur als 0 ≤ 2e und (B) nur als e ≤ 2e; keines der beiden wird knapp. Für die Restfälle (Länge 24k + 10 bei n = 3, 6m + 1 bei n = 4) sagt die Rechnung nichts. Für Frage 3 bestätigt sie die Werte des 26er Verfahrens ein drittes Mal.

Die Verfahren von Perminov (MIT, Commit `f70078cd`) wurden außerhalb des Repos geholt und mit beiden Prüfprogrammen unter `pruefer/` angenommen; ins Repo kamen nur Namen, Prüfsummen und Invarianten [S10-07 3.2].

### 5.2 Frage 5: Literatur

**Antwort** [S10-02]:

- Hilbert-Funktionen kommen bei unteren Schranken für Matrixmultiplikation nur für den **Grenzrang über ℂ** vor (border apolarity; Conner, Harper, Landsberg: R̲(⟨2,2,3⟩) = 10, R̲(⟨2,3,3⟩) = 14). Koszul nur als **Koszul-Abflachungen**, ebenfalls Grenzrang; für ⟨4,2,m⟩ geben sie etwa 5m/2. Koszul-Homologie oder Betti-Tabellen bei Rangschranken für Matrixmultiplikations-Formate: **nicht gefunden**. Eine Hilbert-Funktion einer Filtrierung J ⊆ J·P_1 ⊆ J·P_2 ⊆ … in keiner gelesenen Arbeit.
- **Yang v3 zu n = 4:** nur Satz 2 (R(⟨4,2,m⟩) ≥ 6m + 1 für m ≥ 4) mit dem Schluss in Abschnitt 4.2.1 aus (2), Lemma 11, 13 und 15; keine Restfälle, nichts über Länge 6m + 1 oder darüber. Beobachtung von S10-02 (eigene Lesart): Der Schluss für n = 4 benutzt Lemma 14 nicht.
- Lücken: Semantic Scholar viermal 429; ECCC nicht abgefragt (in der Wache „Empty reply“ ohne gesetzte Kennung, kein Versuch mit anderer); Verlagsseiten und Lehrbücher nicht gesichtet. „Nicht gefunden“ heißt also nicht „nicht vorhanden“.

**Literaturwache vom 30.11.2026** [`lit/WACHE.md`, S10-LW]: Keine neue Fassung von 2609.14393 oder 2609.22054, keine neue Arbeit in cs.CC seit dem Stichtag, nichts zu B-034, B-035, B-036, zum Lemma über V_0 oder zu ⟨4,2,m⟩ über 6m + 1 hinaus. FMM-Lille führt ⟨2×4×5⟩ mit 32 (AlphaEvolve 2025), eins über 31. Der zweite Eintrag bei Palomar steht als `registered` in den Daten des Registers; der dritte war um 00:38 UTC dort nicht zu sehen. www.palomar-registry.org gesperrt (403), ECCC nicht gesichtet. Abbruchregel 3 nicht berührt, soweit die erreichbaren Quellen reichen.

### 5.3 Was eine der Empfehlungen ändern würde [E]

- **Zu 1.1:** eine zweite Anwendung von Lemma (A), die eine neue Schranke ergibt, etwa für ⟨3,2,m⟩ in einer anderen Restklasse oder Länge, von einem Subagenten gerechnet und vom Prüfer gelesen. Dann wäre das natürliche erste Glied N-1 aus S10-04 (Ψ surjektiv, nur (SC), beliebige m, r), danach N-2 bis N-8 als Lemma bei e = 0 oder A1 bis A9 als Lemma (A).
- **Zu 1.2:** ein Argument für (b), also J·P_3 = J·P_2, in einem der Fälle 4-4, 5-6, 5-7, das die Elemente von Θ(J⁴_0) außerhalb von Θ(D³ + H(D³)) erfasst. Beide Berichte sagen, dass es dafür keinen Ansatz gibt, und S10-05 bemerkt, dass ein solches Argument in 4-4 schon den ganzen Fall schlösse. Ohne das bleibt für m = 5 ein Weg über die drei Fälle mit (a) offen, aber die vier Fälle 5-1 bis 5-4 brauchten ein ganz anderes Werkzeug, so wie B-034 für m = 4 die Sätze B und C braucht.

---

## 6. Offene Punkte und Grenzen der Stufe

- **Prüfer:** Nur die Niederschrift S10-01 hat ein Prüfer gelesen, gegen dreizehn Lean-Dateien der Positivliste. S10-04, S10-05, S10-06 und S10-07 hat kein Prüfer gelesen. Bei Frage 3 ersetzt die Übereinstimmung zweier unabhängiger Rechnungen keinen Prüfer, ist aber das Verfahren, das Justus für diese Frage vorgegeben hat.
- **Was der Prüfer nicht nachsehen konnte:** `S8KppDimBound.lean` (Wortlaut von `S8.kappa`), `K327CaseE2*`, `K327CaseE3*`, `lean/prosa/s5_327_kette.md` (das „andere e“), die Quellen der Niederschrift in `erkundung/astra-erweiterung/`, die Gegenprobe von S10-01 und `verfahren/`; Lean nicht gebaut [S10-03 Abschnitt 7].
- **Lean:** In Stufe 10 ist nichts in Lean gebaut, auch nicht unter `erkundung/`.
- **Fremdprosa:** S10-01 hat seine Gedanken nach eigener Angabe aus der Astra-Prosa (`antwort.md`, `antwort-2.md`). S10-04 hat einzelne Stellen daraus und aus `antwort-sol.md` mit `grep` gelesen und nichts übernommen. S10-05 und S10-06 haben die Gemini-Auszüge für Definitionen gelesen und je einige Zeilen eines Sol-Urteils gesehen. Alle haben das offengelegt. Diese Einschätzung stützt keine Aussage auf ein Urteil eines Fremdmodells.
- **Annahme für n = 4:** Dass eine Normalform mit (SC), (SN2) und (FE) zugleich existiert, hat niemand hergeleitet [A: S10-05, S10-06]. Ohne (FE) entfällt (B_4).
- **Keine Verfahren der kritischen Längen:** Für Länge 24k + 10 (n = 3) und 6m + 1 (n = 4) gibt es keine Verfahren zum Rechnen; alle Gegenrechnungen an Verfahren betreffen andere Längen.
- **Lemma (A) nie knapp:** In keiner Rechnung der Stufe wurde Gleichheit dim V_0 = 2e erreicht; der größte gesehene Quotient war 1/8 [R: S10-03].
- **Protokoll:** Der Satz zu Frage 1 bricht ab („Ein Prüfer liest die Niederschrift gegen“); der Orchestrator hat ihn als „gegen die genannten Lean-Dateien“ gelesen (STATUS Punkt 20, Logbuch).
- **Nicht erreichbar:** Semantic Scholar (429), ECCC, www.palomar-registry.org, zwei arXiv-Adressen mit Versionsnummer (ohne Version erreichbar).
- **Ablage unter `versuche/`:** S10-05 schlägt vor, den Befund der Gegenprobe dort als gescheiterten Ansatz abzulegen; das entscheidet der Orchestrator.

---

## 7. Dateien und Verbrauch

- `erkundung/s10-einschaetzung.md` (diese Datei)
- Subagenten: keine. Fremdmodell-Anfragen: keine. Keine Rechnung außer `wc -l` über Lean-Dateien. Dauer: aus den Git-Zeitstempeln des Zweigs.
