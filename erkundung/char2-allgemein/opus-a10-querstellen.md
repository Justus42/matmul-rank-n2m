Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei L = 17: Querstellen im Dreipunktzweig (G2)

**Übernommen (Auftrag).** Autor: Claude Code (Opus), nach dem [Auftrag](auftrag-opus-a10-querstellen.md), den Justus am 17.12.2026 in dieser Sitzung erteilt hat. Keine Fremdmodelle, keine Subagenten, kein Lean. Zwei Rechenblöcke, jeder unter 30 Minuten. Skripte und Ausgaben stehen im Anhang.

**Übernommen (git).** Lesestand ist `d371877e5ad96344ee62575551225531d19c5b15` (Merge #1471). Das ist der erste Commit auf `main`, der die Auftragsdatei enthält (`git log --first-parent`). Im Seitenzweig kam sie mit `4e9ed919540e966c75528d95c1322105febce76f` hinzu. Der Zweig dieses Berichts geht von `979c6ddd3643704b816119dea251a9b80ac4d5d4` (Merge #1473) ab. Gelesen habe ich `CLAUDE.md`, den Kopf von `PROTOKOLL.md`, aus `versuche/` die beiden Dateien zu A₁₀ (V-A10-A11, V-A10-Q4) und vollständig [Opus, I₁](opus-a10-i1.md) (I1). Nach Bedarf habe ich [Opus, Dreipunktzweig](opus-a10-dreipunkt-q4.md) (OQ) §§1–7 und aus [Astra #1418](codex-astra-a10-a11.md) (Astra) §1 und §§6–7 gelesen. `STATUS.md` und `LOG.md` habe ich nicht gelesen, der Auftrag braucht sie nicht. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## 0. Ergebnis

**Hergeleitet.** (G2) gilt im Teilfall T1, sobald (G1) gilt. Genauer: Unter (G1) gibt es in T1 überhaupt keine Querstelle (Satz 3, §8). Zusammen mit I1 Satz 2 folgt: Unter (G1) ist T1 unmöglich, mit und ohne inzidente Stellen. Damit ist I₁ unter (G1) im ganzen Teilfall T1 leer erfüllt. Der Beweis besteht aus Prosa und drei erschöpfenden Gerüstprüfungen. Prosa sind die Hilfssätze in §3, die Schranke von höchstens zwei Querstellen und die Fälle „Querstelle auf E“ und „zwei Querstellen, eine davon auf E“. Die Gerüstprüfungen behandeln „eine Querstelle neben E“ (466 Lagen) und „zwei Querstellen neben E“ (168 Lagen). Den Fall „Querstelle auf E“ prüfen sie zusätzlich nach (735 Lagen). Keine der Lagen ist erfüllbar. Der Ansatz aus dem Auftrag trägt also: Querkosten, Budget, Lemma Q und Marken reichen. Als Werkzeug kommt eine Kubikschranke hinzu (Lemma K). Die Lagen werden dabei schon durch die Marken ausgeschlossen. Die neue Transversalregel (Lemma T) ist eine Folgerung aus Astra (11) und für den Ausschluss nicht nötig (§9).

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| Lemma T (Transversalregel): Die Queranteile einer Querstelle heben sich in Klassen von mindestens sechs Punkten auf, getrennt nach Marken (§3.1) | Prosa aus Astra (11) und Lemma E | Astra (11) gegenlesen |
| Lemma K: Durch einen Punkt gehen höchstens fünf der elf Stellengeraden, durch zwei Punkte zusammen höchstens acht (§3.2) | Prosa aus Kubikrang 10 | Kubikrang (AF) gegenlesen |
| Lemma B: Blöcke abseits aller Querstellengeraden haben unter (G1) die Form aus I1 §4, Nr. 1–5, auch ohne (G2) (§3.3) | Prosa, Lesart von I1 §4 | – |
| Lemma P: Punkte auf einer Querstellengeraden: Dimension, aktive Geraden, Diagonalisierbarkeit (§3.4) | Prosa | – |
| Höchstens zwei Querstellen (§4) | übernommen (Astra §7.3), Lesart für T1 | Astra §7.3 gegenlesen |
| Fall B: Keine Querstelle auf E (§5) | Prosa; Rechnung B als Kontrolle (735 Lagen, keine erfüllbar) | – |
| Fall C: Keine zwei Querstellen (§6) | Prosa (mit einer auf E); Prosa zur Reduktion und Rechnung C (168 Lagen, keine erfüllbar, neben E) | – |
| Fall A: Keine einzelne Querstelle neben E (§7) | Prosa zur Reduktion, Rechnung A (466 Lagen, keine erfüllbar) | – |
| Satz 3: Unter (G1) hat T1 keine Querstelle, (G2) gilt dort also (§8) | Prosa und Rechnungen A, B, C (erschöpfend über die Gerüste) | (G1) |
| Unter (G1) ist T1 unmöglich, I₁ ist dort leer erfüllt (§8) | Satz 3 mit I1 Satz 2 | (G1) |
| Gegenmodell mit Inzidenz, Lemma Q, Budget und Marken bei einer Querstelle | gibt es unter (G1) nicht (Satz 3) | – |
| Ohne Marken gibt es Gerüste: 9 Lagen in Fall A, 2 in Fall C (§9) | Rechnung (Ablation) | – |
| T1 ohne (G1) | offen | **erster nicht ableitbarer Schritt: (G1)**, „an keinem Sonderpunkt von L₀ liegt ein Block“ |

**Hergeleitet.** Kein Ausschluss von A₁₀ und keine neue Ranggrenze. Der Bericht schließt eine Teillage des Dreipunktzweigs, unter der Bedingung (G1). (G1), Träger mit 4 oder 5 Punkten und A₁₁ habe ich nicht bearbeitet, wie der Auftrag es verlangt.

**Hergeleitet (Abbruchregel).** (G2) ist unter (G1) aufgegangen. Die Abbruchregel greift deshalb nicht. Ein Gegenmodell mit einer Querstelle gibt es unter (G1) nach Satz 3 nicht. Was ohne die Marken übrig bleibt, steht in §9.

## 1. Eingänge

**Übernommen (I1 §§1–4).** Schreibweise, Teilfall T1, Punktarten (P₁, P₂, P₃ mit d_i; Q-, Z- und Außenpunkte), E-Stelle, N- und I-Geraden, die Regeln (G1) und (G2), Lemma A, Lemma Q (Spann-Fassung von Q13), Lemma L₀, Rangregel, Dreiecksregel, K-Regel und Gleichmarkenregel. Aus OQ §6 Lemma E, das Rang-eins-Kriterium, Lemma Z und die Marken im Teilfall: an Q_ω die Marke {σ₁, σ₂}, an R_ω die Marke {w, σ₂}, an S_ω die Marke {w, σ₁}, mit w = σ^ω(Q_ω) ∉ {σ₁, σ₂}.

**Übernommen (Astra §7).** Regel 2, FE, die Querkosten (11) mit ihrer Begründung in §7.2 und die Schritte von §7.3, „höchstens eine Ausnahme bei Geradenlage“. Aus Astra §6: Jede Stelle, deren Träger auf ihrer Geraden liegt, hat mindestens drei Trägerpunkte. Das Argument kontrahiert mit einem Funktional, das h_ω auf eins schickt. Es braucht keine Annahme über Queranteile.

**Übernommen (OQ §1).** Die Kubikauswertung an den elf Normalen hat Rang 10.

**Hergeleitet (Lesart, wie I1 §1).** Eine inzidente Stelle hat ihren Träger auf ihrer Geraden: Aus A_{n_ω}z_ω = s_ω k = 0 folgt n_ω(P)·pr_P z_ω = 0 für alle P. Für P ∉ L_ω verschwindet also pr_P z_ω, nach Lemma A dann der ganze Anteil. Astra (11) und die Begründung in Astra §7.2 arbeiten nur auf der Geraden der Stelle. Sie gelten deshalb in T1 für jede Querstelle.

## 2. Festlegungen

**Hergeleitet (Festlegung).** Wie in I1 §2 ist eine **Querstelle** eine inzidente Stelle mit einem Anteil, der nicht vom ν-Typ ist. Ihre Gerade heißt **Quergerade**. Eine **Quergerade** L′ trägt nach Astra (11) mindestens sechs Blockpunkte mit Queranteil, und es gilt d_{L′} := Σ_{P∈L′} d_P ≥ 8. **Kreuzgeraden** sind die Geraden der übrigen Stellen außer der E-Stelle (N- und I-Geraden). Ein Punkt **trägt** eine Gerade, wenn deren Stelle an ihm einen nichtverschwindenden Anteil hat. Die **Richtung** eines Rang-eins-Anteils ist die Richtung h seines ρ-Bilds P⊗P⊗h.

**Hergeleitet (Folgen von (G1), ohne (G2)).** Unter (G1) gilt:

1. Auf L₀ liegt keine Stelle. Eine nichtinzidente Stelle auf L₀ hätte Blöcke R, S ∉ supp k auf L₀. Nach Lemma L₀ wäre dort d ≤ dim D = 0. Eine inzidente Stelle auf L₀ braucht drei Trägerpunkte auf L₀ (Astra §6). Es gibt aber höchstens einen Block auf L₀ (I1 §3.3). Beides gilt auch für Querstellen.
2. Die elf Stellen liegen auf elf verschiedenen Geraden (Regel 2 und Nr. 1).
3. ρ ist auf jedem Block injektiv, und es gilt d_P ≤ 2 (I1 §3.3: außerhalb von L₀ ist dim 𝒱_P = 2; der einzige mögliche Block auf L₀ ist B ∈ supp k mit d_B = 1).
4. Verschiedene Rang-eins-Anteile von Nicht-Querstellen an einem Punkt P haben paarweise verschiedene Richtungen. Ausnahmen sind nur: An P_i haben die E-Stelle und k die Richtung h_E. An einem Q-Punkt haben alle aktiven Anteile die Richtung von ρu_Q. Grund: Zu jeder Richtung h ∈ (P^[2])^⊥ gibt es genau eine Gerade M durch P mit h_M ∝ h, denn n ↦ n^[2] ist auf Punkten injektiv und jede Richtung ist ein Quadrat (F algebraisch abgeschlossen).

## 3. Hilfssätze

### 3.1 Lemma T: Transversalregel

**Hergeleitet.** Sei ω′ eine Querstelle auf L′. Wähle Koordinaten mit L′ = {X₂ = 0} und transformiere die Frobeniusbasis dual dazu, wie in Astra §7.2. Dann ist h_{ω′} ∝ e₂. Für P = (r, s, 0) ∈ L′ gilt (P^[2])^⊥ = span(e₂, τ_P) mit τ_P = (s², r², 0). Für jeden Block P auf L′ schreibe

    ρ pr_P ζ_{ω′}(v) = P⊗P⊗(A_P(v)·e₂ + B_P(v)·τ_P)

mit binären Quadriken A_P, B_P in v = sa′ + tb′. Die Summe über P ∈ L′ ist v⊗v⊗e₂. Der Anteil in span(e₀, e₁) des letzten Faktors gibt Σ_P B_P(v)·P⊗P⊗τ_P = 0. Die Einträge von P⊗P⊗τ_P sind die Quartikmonome r⁴, r³s, r²s², rs³, s⁴, jedes an festen Stellen. Also gilt Σ_P B_P(v)·q(P) = 0 mit q(P) = (r⁴, r³s, r²s², rs³, s⁴). Je fünf Vektoren q(P) zu verschiedenen Punkten sind unabhängig (Vandermonde). Daraus folgt für jede Linearform λ auf den binären Quadriken: Der Vektor (λ(B_P))_P ist null oder hat mindestens sechs Einträge ungleich null. Das ist Astra (11), nur feiner gelesen.

**Hergeleitet (Marken).** X_P besitze eine Basis aus gemeinsamen Eigenvektoren w_j von T und N mit den Marken m_j. Ist pr_P z′ = Σ α_j w_j, so gilt wie im Beweis von Lemma E

    pr_P ζ_{ω′}(sa′ + tb′) = Σ_j α_j·g_{m_j}(s, t)·w_j,   g_{{x,y}} := s² + (x+y)st + xyt².

Also liegt B_P im Spann der g_{m_j}. Trägt P nur eine Marke m (d_P = 1, oder T und N sind auf X_P skalar), so gilt B_P ∈ F·g_m. Verschiedene Marken geben nichtproportionale Quadriken.

**Hergeleitet (Lemma T).** Sei 𝒩 = {P ∈ L′ : B_P ≠ 0}.

1. |𝒩| ≥ 6.
2. Für jede Quadrik g ≠ 0 ist #{P ∈ 𝒩 : B_P ∉ F·g} gleich null oder mindestens sechs.
3. Die A_P spannen alle binären Quadriken auf. Insbesondere gibt es drei Punkte mit paarweise nichtproportionalen A_P ≠ 0.

Beweis. (1) Weil ω′ eine Querstelle ist, gilt B_P ≠ 0 für ein P. Für ein λ mit λ(B_P) ≠ 0 hat (λ(B_Q))_Q mindestens sechs Einträge ungleich null. (2) Die Linearformen mit λ(g) = 0 bilden einen zweidimensionalen Raum. Für B_P ∉ F·g ist λ(B_P) = 0 darin eine echte Teilbedingung. Ein allgemeines λ verschwindet daher genau an den P mit B_P ∈ F·g, und (λ(B_P))_P hat den Träger {P ∈ 𝒩 : B_P ∉ F·g}. (3) Kontraktion mit e₂ gibt Σ_P A_P(v)·P⊗P = v⊗v. Lägen alle A_P in einer Ebene, so verschwände eine Linearform λ ≠ 0 auf ihr. Dann wäre 0 = λ(s²)a′⊗a′ + λ(st)(a′⊗b′ + b′⊗a′) + λ(t²)b′⊗b′, ein Widerspruch. ∎

**Hergeleitet (Queranteil an Einerblöcken).** Sei d_P = 1 und P ∈ L′. Ist an P eine Gerade M ≠ L′ einer Nicht-Querstelle aktiv, so hat X_P die Richtung h_M. Es gilt h_M ∉ F·e₂, weil M ≠ L′. Ist ω′ an P aktiv, so gilt dann B_P ≠ 0. Dasselbe gilt an P_i, mit der Richtung h_E und E ≠ L′, und an einem Q-Punkt mit einer aktiven I-Geraden. An einem Q-Punkt, an dem nur N-Geraden aktiv sind, kann die Richtung von ρu_Q gleich h_{L′} sein. Dort lege ich nichts fest.

### 3.2 Lemma K: Kubikschranken

**Hergeleitet.** Gehen k der elf Stellengeraden durch einen Punkt A, so liegen ihre Normalen auf der dualen Geraden A^⊥. Die Kubiken, die auf A^⊥ verschwinden, sind A^⊥·(Quadriken), ein sechsdimensionaler Raum. Die k Auswertungen haben also Rang höchstens 4. Der Gesamtrang ist dann höchstens 4 + (11 − k). Aus Rang 10 folgt k ≤ 5. Für zwei Punkte A, B verschwinden die Kubiken A^⊥B^⊥·(Linearformen), ein dreidimensionaler Raum. Es folgt Rang höchstens 7 + (11 − k), also k ≤ 8. Astra §7.3 benutzt die zweite Schranke bei neun Geraden. „Geht durch“ meint hier die Geometrie: Die E-Stelle geht durch jeden Punkt von E, eine Quergerade durch jeden ihrer Punkte, auch wenn die Stelle dort nicht aktiv ist.

### 3.3 Lemma B: Blöcke abseits der Quergeraden

**Hergeleitet (Lesart von I1 §4, Nr. 1–5).** Liegt ein Blockpunkt P auf keiner Quergeraden, so sind alle an P aktiven Anteile Rang-eins-Anteile von Nicht-Querstellen. Inzidente Stellen haben ihren Träger auf ihrer Geraden (§1). Die Beweise von I1 §4, Nr. 1–5 benutzen (G2) nur an dieser Stelle. Unter (G1) gilt also auch ohne (G2):

- Außenpunkt (nicht auf E): d = 2, mindestens drei aktive Geraden, T und N skalar, eine Marke.
- Z-Punkt: d = 2, mindestens drei aktive Geraden (die E-Stelle zählt mit), skalar.
- Q-Punkt: d = 1, Marke {σ₁, σ₂}, mindestens eine N-Gerade, höchstens eine I-Gerade, die E-Stelle ist nicht aktiv, mindestens zwei aktive Geraden.
- P_i mit d_i = 1: keine Kreuzgerade aktiv.
- P_i mit d_i = 2: mindestens zwei aktive I-Geraden, skalar mit der Marke {σ₁, σ₂}.

### 3.4 Lemma P: Punkte auf einer Quergeraden

**Hergeleitet.** Sei P ein Blockpunkt auf genau einer Quergeraden L′. Lemma Q mit η = L′ gibt X_P = D_P + span(Anteile der Nicht-Querstellen an P). Also gilt:

1. d_P ≤ (Zahl der verschiedenen Richtungen an P, einschließlich D_P).
2. Ist d_P = 1 und P ∉ supp k, so ist an P genau eine Richtung aktiv. Lemma Q mit η gleich einer dort aktiven Kreuzgeraden verlangt dann, dass ω′ an P aktiv ist.
3. X_P wird von gemeinsamen Eigenvektoren aufgespannt (Rang-eins-Anteile nach Lemma E und k). T und N sind also auf X_P diagonalisierbar, und Lemma T ist anwendbar. Bei drei Richtungen ist der Block nach Lemma Z skalar. Bei zwei Richtungen mit gleicher Marke ist er ebenfalls skalar.

Liegt P auf zwei Quergeraden (dem Schnittpunkt X), so gibt Lemma Q keine Schranke dieser Art. Dort lege ich nur d_X ≤ 2 fest und lasse die Marken frei.

## 4. Höchstens zwei Querstellen

**Übernommen (Astra §7.3) mit Lesart.** Drei Quergeraden sind unmöglich. Gehen sie durch einen Punkt, so ist ihre Blockdimension zusammen mindestens 24 − 2·2 = 20 > 19 (d ≤ 2 nach §2 Nr. 3). Bilden sie ein Dreieck, so haben die drei Räume ρX_L zusammen mindestens Dimension 18, aber dim ρ𝒱 = 17. Beide Argumente benutzen nur dim ρX_L ≥ 8 je Quergerade und die Lage der Blöcke auf den Geraden. Sie gelten deshalb in T1 unter (G1). Vier und mehr Quergeraden enthalten drei.

## 5. Fall B: eine Querstelle auf E

**Hergeleitet.** Die E-Stelle sei die einzige Querstelle (zwei Querstellen behandelt §6). Dann gilt d_E ≥ 8. Alle Blockpunkte außerhalb von E liegen auf keiner Quergeraden. Nach Lemma B sind es also Außenpunkte mit d = 2. Mit p Außenpunkten gilt d_E + 2p = 19, also p ≤ 5. Die zehn Kreuzgeraden haben je mindestens drei Trägerpunkte, davon höchstens einen auf E. Jede hat also mindestens zwei Außenpunkte, und verschiedene Geraden benutzen verschiedene Paare. Aus C(p, 2) ≥ 10 folgt p = 5 und d_E = 9. Damit sind alle zehn Paare benutzt, und jede Kreuzgerade hat genau zwei Außenpunkte und genau einen Punkt e auf E. Jeder Außenpunkt liegt auf vier Geraden.

**Hergeleitet (Marken).** Jeder Außenpunkt ist skalar mit der Marke m_o (Lemma B). Jede Kreuzgerade {e, o, o′} ist eine Dreipunktgerade. Nach der Dreiecksregel sind m_o und m_{o′} verschieden und schneiden sich in genau einem Element. Fünf paarweise verschiedene Zweiermengen, die sich paarweise in genau einem Element schneiden, haben ein gemeinsames Element a. Ohne gemeinsames Element gibt es höchstens drei solcher Mengen ({a,b}, {a,c}, {b,c}). Schreibe m_o = {a, x_o} mit paarweise verschiedenen x_o. Die Dreiecksregel verbietet ein Element, das in allen drei Marken liegt. Also ist a ∉ m(L, e), und es folgt m(L, e) = {x_o, x_{o′}}. Zwei Kreuzgeraden durch denselben Punkt e haben disjunkte Außenpaare, also verschiedene Marken an e.

**Hergeleitet (Zählung).** Für einen Punkt e auf E sei c(e) die Zahl der Kreuzgeraden, die e trägt.

- P_i mit d = 1: c = 0 (Lemma B; die E-Stelle ist hier die Querstelle, ihr Anteil liegt in F k_{P_i}).
- P_i mit d = 2: c ≤ 1. Bei zwei Kreuzgeraden hätte X_{P_i} drei paarweise unabhängige Eigenvektoren (Richtungen h_E, h_M, h_{M′}), wäre also skalar mit der Marke {σ₁, σ₂}. Die beiden Kreuzgeraden haben aber verschiedene Marken.
- Andere Punkte mit d = 1: c ≤ 1, denn zwei Kreuzgeraden hätten verschiedene Marken an einem Einerblock.
- Andere Punkte mit d = 2: c ≤ 2, denn ihre Außenpaare sind disjunkt und es gibt nur fünf Außenpunkte.

Also gilt c(e) ≤ d_e − [e ∈ supp k], und es folgt 10 = Σ_e c(e) ≤ d_E − 3 = 6. Widerspruch. ∎

**Hergeleitet (Rechnung B).** Die Gerüstprüfung bestätigt das: 735 Lagen, keine erfüllbar (§10).

## 6. Fall C: zwei Querstellen

**Hergeleitet (eine davon auf E).** Seien L′ und E die Quergeraden. Dann gilt d_{L′∪E} ≥ 16 − 2 = 14, außerhalb bleiben höchstens 5 Dimensionen. Punkte außerhalb von L′ ∪ E sind Außenpunkte mit d = 2 (Lemma B), es gibt also höchstens zwei. Jede der neun anderen Stellen hat mindestens drei Trägerpunkte, davon höchstens einen auf L′ und einen auf E. Alle neun Geraden gehen also durch einen von höchstens zwei Punkten, entgegen Lemma K. ∎

**Hergeleitet (beide neben E: Reduktion).** Seien L′, L″ ≠ E die Quergeraden und X = L′ ∩ L″. Außerhalb von L′ ∪ L″ bleiben w = 19 − (d_{L′} + d_{L″} − d_X) ≤ 3 + d_X ≤ 5 Dimensionen. E trägt mindestens vier Blockpunkte (P₁, P₂, P₃ und einen Q-Punkt). Höchstens zwei davon liegen auf L′ ∪ L″, also mindestens zwei außerhalb. Außenpunkte außerhalb von L′ ∪ L″ haben d = 2, es gibt also höchstens einen. Nenne einen Punkt außerhalb **tragend**, wenn er Kreuzgeraden tragen kann: Außenpunkte, Q-Punkte, Z-Punkte und P_i mit d = 2 (Lemma B). Jede Kreuzgerade hat mindestens drei Trägerpunkte, davon höchstens einen auf L′ und einen auf L″ (durch X nur X selbst). Sie hat also einen Trägerpunkt außerhalb, und der ist tragend. Die E-Stelle geht durch jeden Punkt von E. Angenommen, es gibt höchstens zwei tragende Punkte außerhalb. Liegt einer davon auf E, so gehen alle neun Geraden außer L′, L″ durch diese höchstens zwei Punkte, entgegen Lemma K. Liegt keiner auf E, so ist es höchstens der eine Außenpunkt. Er müsste alle mindestens acht Kreuzgeraden tragen, nach Lemma K höchstens fünf. Also gibt es mindestens drei tragende Punkte außerhalb.

**Hergeleitet (Rechnung C).** Die Aufzählung aller Lagen mit diesen Bedingungen (höchstens ein Außenpunkt, mindestens drei tragende Punkte außerhalb, d_{L′}, d_{L″} ≥ 8, je mindestens sechs Punkte, Budget 19) ergibt 168 Lagen. Bei allen ist X ein Block mit d_X ∈ {1, 2}, außerhalb von E oder gleich einem P_i mit d = 2. Die Gerüstprüfung findet keine erfüllbare Lage. ∎

## 7. Fall A: eine Querstelle neben E

**Hergeleitet (Reduktion).** Sei L′ ≠ E die einzige Quergerade. Außerhalb von L′ liegen Punkte von E und p Außenpunkte mit d = 2 (Lemma B). Mindestens zwei der P_i liegen nicht auf L′, also gilt 2p ≤ 19 − 8 − 2 = 9 und p ≤ 4. Es gibt mindestens neun Kreuzgeraden. Jede hat mindestens drei Trägerpunkte, davon höchstens einen auf L′ und einen auf E. Jede hat also einen Außenpunkt. Bei p = 0 ist das unmöglich. Bei p = 1 gehen alle Kreuzgeraden durch denselben Außenpunkt o. Jede hat dann genau drei Trägerpunkte: o, einen Punkt auf L′ und einen tragenden Punkt e auf E ∖ L′ (Q-Punkt, Z-Punkt oder P_i mit d = 2, Lemma B). Zwei Geraden durch o teilen keinen weiteren Punkt, die e sind also paarweise verschieden. Das sind mindestens neun tragende Punkte auf E ∖ L′. Jeder kostet mindestens eine Dimension. Dazu kommen die mindestens zwei P_i außerhalb von L′. Ist ein solches P_i tragend, so hat es d = 2 und kostet eine Dimension mehr. Sonst ist es ein weiterer Punkt mit d ≥ 1. Zusammen sind das mindestens 9 + 2 = 11 Dimensionen auf E ∖ L′. Es stehen aber nur 19 − d_{L′} − 2p ≤ 9 zur Verfügung. Also gilt p ∈ {2, 3, 4}. Mit Lemma K folgt p ≥ 2 auch direkt aus 5p ≥ 9.

**Hergeleitet (Rechnung A).** Die Aufzählung aller Lagen mit p ∈ {2, 3, 4} (Art und Dimension des Punkts E ∩ L′, Dimensionen der P_i, Anzahlen der Q- und Z-Punkte, Einer- und Zweierblöcke auf L′, d_{L′} ≥ 8, mindestens sechs Punkte auf L′, Budget 19) ergibt 466 Lagen. Die Gerüstprüfung findet keine erfüllbare Lage. ∎

## 8. Satz 3

**Hergeleitet.** Satz 3. In A₁₀ (Charakteristik 2, L = 17, j = 1, u_Ω = 8, D_op = Fk) gibt es im Teilfall T1 unter (G1) keine Querstelle. Insbesondere gilt (G2) dort.

Beweis. Nach §4 gibt es höchstens zwei Querstellen. Eine Querstelle allein liegt auf E (§5) oder neben E (§7). Zwei Querstellen behandelt §6. Alle Fälle sind unmöglich. ∎

**Hergeleitet (Folgerung).** Unter (G1) ist T1 unmöglich: Satz 3 gibt (G2), und I1 Satz 2 schließt T1 unter (G1) und (G2) aus. Damit gilt I₁ unter (G1) im Teilfall T1 leer.

**Hergeleitet (Reichweite).** Benutzt werden: die Y-Zerlegung mit Σ d_P = 19 und die Blockoperatoren aller elf Stellen (Lemma A, E, Z), Lemma Q an allen Blöcken, Regel 2, FE, Lemma D über I1, die Marken im Teilfall aus OQ §6, Astra (11) und §7.3 sowie der Kubikrang 10 in Lemma K. Die Θ-Basis und Q4 werden nicht benutzt.

## 9. Rolle der einzelnen Regeln

**Hergeleitet (Ablation).** Ich habe die Gerüstprüfungen der Fälle A und C mit abgeschalteten Regelgruppen wiederholt. Die Lagenmengen bleiben dabei gleich. Die Reduktionen aus §6 und §7 benutzen Lemma K, sie sind in allen Läufen gleich.

| Lauf | Fall A (466 Lagen) | Fall C (168 Lagen) |
|---|---|---|
| alle Regeln | 0 erfüllbar | 0 erfüllbar |
| ohne Marken (und ohne Lemma T) | 9 erfüllbar | 2 erfüllbar |
| ohne Lemma T | 0 erfüllbar | 0 erfüllbar |
| ohne Lemma K im Löser | 0 erfüllbar | 0 erfüllbar |

**Hergeleitet.** Das Hindernis liegt also wie in I1 §8 in den Marken. Die Transversalregel ist für den Ausschluss nicht nötig. Lemma K braucht der Löser ebenfalls nicht. Es geht aber in die Reduktionen von §6 ein (eine Quergerade auf E; mindestens drei tragende Punkte). Die Reduktion in §7 kommt ohne Lemma K aus. Ich führe sie trotzdem, weil sie Astra (11) mit den Marken verbindet und für A₁₁ oder für Lagen ohne (G1) nützen könnte. Die 9 Gerüste von Fall A ohne Marken haben alle E ∩ L′ = P_i und p = 3. Ein Beispiel (Anhang C):

    E-Stelle {P₀, P₁, Y}; L′ trägt {Y, y₀, …, y₄};
    I {Q₁, O₂, Y₀}, I {Q₂, O₁, Y₀}, N {Q₀, O₀, Y₀}, I {O₀, O₂, y₄}, N {Q₂, O₂, y₃},
    N {Q₂, O₀, y₂}, I {O₀, O₁, y₁}, N {Q₁, O₀, y₀}, I {Q₀, O₁, O₂}.

Hier trägt die E-Stelle nur Punkte mit der Marke {σ₁, σ₂}. Das verletzt die Rangregel. Die beiden Gerüste von Fall C ohne Marken haben denselben Fehler.

## 10. Rechnung

**Hergeleitet.** Python 3.13.18, z3 5.5.0, im Notizordner der Sitzung, nicht im Repo. Die Skripte stehen in Anhang A und B.

- **Modell** (`quermodell.py`). Eine Lage legt die Blockpunkte fest: Art (P, Q, Z, Außenpunkt, Punkt einer Quergeraden), Dimension, Lage auf E und auf den Quergeraden. Der Löser wählt die übrigen Geraden als Trägermengen, die E-Stelle, die Träger der Querstellen und alle Marken. Kodiert sind: Geometrie (zwei Geraden teilen höchstens einen Punkt; eine Gerade ≠ E, L′ trifft E und L′ je einmal), Trägergrößen (inzident mindestens drei, N-Gerade genau {Q, R, S}), Lemma Q je Punkt und je aktiver Gerade, Richtungszählung und Dimension (§2 Nr. 3–4), Lemma K, die Marken (Lemma E, Lemma Z, Dreiecksregel, mindestens drei Marken je Gerade, {σ₁, σ₂} an P_i und Q) und Lemma T mit der e₂-Bedingung aus Lemma T (3). Wo das Modell nichts ableiten kann (Schnittpunkt zweier Quergeraden, Mischklassen in Lemma T), lässt es die Größen frei. Die Gerüstprüfung ist eine Kontrolle des Gerüsts, kein Beleg für die algebraischen Schritte in §§2–3.
- **Kontrolle des Modells.** Ohne Querstelle, ohne Marken und ohne Lemma K reproduziert das Modell I1 Rechnung A: 128 Lagen, davon genau die 12 erfüllbar, die I1 §8 auflistet.
- **Rechnung A** (Fall A): 466 Lagen, alle unerfüllbar, längste Einzelprüfung wenige Sekunden.
- **Rechnung B** (Fall B, Kontrolle): Ein erster Lauf mit engeren Bereichen (b_Q ≤ 9) prüfte 543 Lagen. Der zweite Lauf über alle Bereiche umfasst 735 Lagen: 642 im ersten Rechenblock, 15 Restlagen im zweiten Block (`rest.py`), die übrigen 78 deckt der erste Lauf ab. Alle sind unerfüllbar.
- **Rechnung C** (Fall C): 168 Lagen, alle unerfüllbar.
- **Ablation** wie in §9.

Jede Einzelprüfung hatte eine Zeitgrenze von 60 bis 120 Sekunden. Keine Prüfung endete mit „unknown“. Einen Lauf des Modells mit Marken ohne Querstelle (Kontrolle gegen I1 Satz 2) brach ich nach 57 von 128 Lagen ab, weil einzelne Lagen bis zu 71 Sekunden brauchten. Die 57 untersuchten Lagen waren alle unerfüllbar, wie nach I1 Satz 2 zu erwarten. Für diesen Bericht trägt der Lauf nichts.

## 11. Was offen bleibt

**Offen.** (G1) aus I1 §6. Erst damit ist T1 ganz entschieden. Ohne (G1) fallen §2 Nr. 1–3 weg: An Sonderpunkten gilt nur d ≤ 3, ρ hat dort einen Kern, und Lemma E greift nur bei Rang-eins-Anteilen.

**Offen.** Die Eingänge Q12 (S_η = 0), Q13, Regel 2, FE, Astra (11) und §7.3 sowie der Kubikrang 10 sind nicht gegengelesen. Satz 3 hängt über Lemma Q an Q12, über Lemma K am Kubikrang und über §4 an Astra §7.3.

**Offen.** Träger mit 4 oder 5 Punkten und A₁₁ habe ich nicht bearbeitet.

**Hergeleitet (Ablage).** Einen gescheiterten Ansatz gibt es nicht. Der Auftrag beschränkt die Änderungen auf diese Datei, daher lege ich unter `versuche/` nichts ab.

## 12. Verbrauch

**Übernommen (Sitzung).** Keine Fremdmodell-Anfrage, keine Subagenten, kein Lean. Zwei Rechenblöcke, jeder unter 30 Minuten, bis zu vier Prozesse parallel. Nichts aus dem Projektgedächtnis eingeblendet, nichts dorthin geschrieben.

## Anhang A. Modell

**Hergeleitet (Programmcode).** `quermodell.py`, unverändert aus dem Notizordner.

```python
"""Exhaustive skeleton check: T1 (A10, L=17, char 2) under (G1) with one or two
transversal stations ("Querstellen").

A configuration fixes the block points (kind, dimension, membership in E and in
the Querstelle lines).  The solver chooses the remaining station lines (cross
lines, optional E-station), the supports of the Querstellen and all marks.

Constraint families (see report, section 3):
  geometry   two lines share <= 1 point; a line != E meets E once, a line != L meets L once
  supports   incident non-transversal station: >= 3 support points;
             nonincident station (N-line): exactly {Q, R, S}, Q a Q-point, R, S off E
  Lemma Q    per point and per active line eta: D_P + span(other anteile) = X_P
  dims       distinct rank-one directions are independent; d <= 2 everywhere (G1)
  Kubik      at most 5 station lines through a point, at most 8 through two points
  marks      eigen-marks, Lemma Z, triangle rule (3-point lines), >= 3 marks (longer lines),
             K-points {s1,s2}
  TR         transversal rule for each Querstelle (Astra (11) refined by marks)
  E3         the e3-parts of a Querstelle carry >= 3 distinct quadric classes
"""
import itertools
from z3 import (Solver, Bool, Int, Or, And, Not, If, Sum, Implies, sat, unsat,
                BoolVal, Distinct, AtMost, AtLeast, PbEq)

BIG = 1000


def mk(a, b):
    return (a, b)


def build(pts, nquer, quer_is_E=False, marks=True, kub=True, tr=True, timeout_ms=None):
    """pts: list of dicts with keys name, d, kind ('P','Q','Z','O','L'), onE, geo (set of quer idx)."""
    n = len(pts)
    s = Solver()
    if timeout_ms:
        s.set("timeout", timeout_ms)
    nslots = 11 - nquer
    x = [[Bool("x_%d_%d" % (l, i)) for i in range(n)] for l in range(nslots)]
    used = [Bool("u_%d" % l) for l in range(nslots)]
    isN = [Bool("N_%d" % l) for l in range(nslots)]
    eSt = Bool("eSt")
    Eidx = [i for i in range(n) if pts[i]["onE"]]
    xe = {}
    for i in Eidx:
        if pts[i]["kind"] in ("P", "Z") and not quer_is_E:
            xe[i] = Bool("xe_%d" % i)
    if quer_is_E:
        s.add(Not(eSt))
    qpts = [[i for i in range(n) if q in pts[i]["geo"]] for q in range(nquer)]
    act = [{i: Bool("a_%d_%d" % (q, i)) for i in qpts[q]} for q in range(nquer)]

    def cnt(bs):
        return Sum([If(b, 1, 0) for b in bs]) if bs else 0

    # --- lines -------------------------------------------------------------
    s.add(cnt(used) == nslots - If(eSt, 1, 0))
    for l in range(nslots):
        s.add(Implies(used[l], cnt(x[l]) >= 3))
        s.add(Implies(Not(used[l]), And([Not(v) for v in x[l]] + [Not(isN[l])])))
        s.add(cnt([x[l][i] for i in Eidx]) <= 1)
        for q in range(nquer):
            s.add(cnt([x[l][i] for i in qpts[q]]) <= 1)
        # N-line: exactly Q, R, S
        Qidx = [i for i in range(n) if pts[i]["kind"] == "Q"]
        s.add(Implies(isN[l], And(cnt(x[l]) == 3, cnt([x[l][i] for i in Qidx]) == 1)))
        for i in range(n):
            if pts[i]["kind"] == "P" and pts[i]["d"] == 1:
                s.add(Not(x[l][i]))          # I-lines inactive, N-lines never through P_i
    # symmetry breaking between line slots
    keys = [Sum([If(x[l][i], 2 ** i, 0) for i in range(n)]) for l in range(nslots)]
    for l in range(nslots - 1):
        s.add(Implies(used[l + 1], And(used[l], keys[l] > keys[l + 1])))
    for l in range(nslots):
        for m in range(l + 1, nslots):
            s.add(cnt([And(x[l][i], x[m][i]) for i in range(n)]) <= 1)
    s.add(cnt(isN) >= 1)
    # E-station
    if xe:
        s.add(Implies(eSt, cnt(list(xe.values())) >= 3))
        s.add(Implies(Not(eSt), And([Not(v) for v in xe.values()])))
    else:
        s.add(Not(eSt))
    # Querstellen: >= 6 support points (stronger form via TR below)
    for q in range(nquer):
        s.add(cnt(list(act[q].values())) >= 6)

    # --- points: directions and Lemma Q -------------------------------------
    cross = [cnt([x[l][i] for l in range(nslots)]) for i in range(n)]
    crossI = [cnt([And(x[l][i], Not(isN[l])) for l in range(nslots)]) for i in range(n)]
    crossN = [cnt([And(x[l][i], isN[l]) for l in range(nslots)]) for i in range(n)]
    delta = []
    for i, P in enumerate(pts):
        k = P["kind"]
        if k == "P":
            dl = 1 + cross[i]
        elif k == "Q":
            dl = If(cross[i] >= 1, 1, 0)
        elif k == "Z":
            dl = cross[i] + (If(xe[i], 1, 0) if i in xe else 0)
        else:
            dl = cross[i]
        delta.append(dl)
    for i, P in enumerate(pts):
        k, d = P["kind"], P["d"]
        nq = cnt([act[q][i] for q in range(nquer) if i in act[q]])
        if d == 1:
            s.add(delta[i] <= 1)
        s.add(Implies(nq <= 1, delta[i] >= d))
        if k in ("O", "L"):
            s.add(Implies(And(nq == 0, cross[i] >= 1), delta[i] >= d + 1))
            s.add(Implies(nq == 0, cross[i] >= 1))
        elif k == "Z":
            s.add(Implies(nq == 0, delta[i] >= d + 1))
        elif k == "P":
            s.add(Implies(And(nq == 0, cross[i] >= 1), cross[i] >= d))
        elif k == "Q":
            s.add(crossN[i] >= 1)
            s.add(crossI[i] <= 1)
            s.add(Implies(nq == 0, cross[i] >= 2))
    # Querstelle support lies on its own line only (act defined only there)

    # --- Kubikrang -----------------------------------------------------------
    if kub:
        thr = []
        for i, P in enumerate(pts):
            t = cross[i] + (If(eSt, 1, 0) if P["onE"] else 0) + len(P["geo"])
            if quer_is_E and P["onE"]:
                t = cross[i] + len(P["geo"])
            thr.append(t)
            s.add(t <= 5)
        for i in range(n):
            for j in range(i + 1, n):
                com = cnt([And(x[l][i], x[l][j]) for l in range(nslots)])
                com = com + (If(eSt, 1, 0) if (pts[i]["onE"] and pts[j]["onE"] and not quer_is_E) else 0)
                com = com + len(pts[i]["geo"] & pts[j]["geo"])
                s.add(thr[i] + thr[j] - com <= 8)

    info = dict(x=x, used=used, isN=isN, eSt=eSt, xe=xe, act=act, n=n, nslots=nslots)
    if not marks:
        return s, info

    # --- marks ---------------------------------------------------------------
    def mvar(name):
        a, b = Int(name + "a"), Int(name + "b")
        s.add(0 <= a, a <= b)
        return (a, b)

    def meq(A, B):
        return And(A[0] == B[0], A[1] == B[1])

    K01 = (0, 1)
    m = [[mvar("m_%d_%d" % (l, i)) for i in range(n)] for l in range(nslots)]
    me = {i: mvar("me_%d" % i) for i in xe}
    pm = [mvar("pm_%d" % i) for i in range(n)]
    sc = [Bool("sc_%d" % i) for i in range(n)]
    code = [pm[i][0] * BIG + pm[i][1] for i in range(n)]
    for i, P in enumerate(pts):
        k, d = P["kind"], P["d"]
        if k in ("P", "Q"):
            s.add(meq(pm[i], K01))
        if i in me and k == "P":
            s.add(Implies(xe[i], meq(me[i], K01)))
        if d == 1:
            s.add(sc[i])
        s.add(Implies(delta[i] >= 3, sc[i]))
        for l in range(nslots):
            s.add(Implies(And(sc[i], x[l][i]), meq(m[l][i], pm[i])))
        if i in me:
            s.add(Implies(And(sc[i], xe[i]), meq(me[i], pm[i])))
        # delta == 2 and not scalar: two incidences with different marks
        srcs = [(x[l][i], m[l][i]) for l in range(nslots)]
        if i in me:
            srcs.append((xe[i], me[i]))
        if k == "P":
            srcs.append((BoolVal(True), K01))
        diff = [And(a1, a2, Not(meq(M1, M2))) for (a1, M1), (a2, M2) in itertools.combinations(srcs, 2)]
        s.add(Implies(And(delta[i] == 2, Not(sc[i])), Or(diff) if diff else BoolVal(False)))

    def line_rules(xs, ms, tag, active):
        # xs: list of (point idx, Bool), ms: dict idx -> mark
        X, Y, Z = Int(tag + "X"), Int(tag + "Y"), Int(tag + "Z")
        size = cnt([b for _, b in xs])
        s.add(Implies(active, Distinct(X, Y, Z)))
        opts = lambda M: Or(And(M[0] == Y, M[1] == Z), And(M[0] == Z, M[1] == Y),
                            And(M[0] == X, M[1] == Z), And(M[0] == Z, M[1] == X),
                            And(M[0] == X, M[1] == Y), And(M[0] == Y, M[1] == X))
        for i, b in xs:
            s.add(Implies(And(active, size == 3, b), And(opts(ms[i]), ms[i][0] < ms[i][1])))
        for (i, b), (j, c) in itertools.combinations(xs, 2):
            s.add(Implies(And(active, size == 3, b, c), Not(meq(ms[i], ms[j]))))
        # >= 3 distinct marks (all lengths): three witnesses
        sel = [[Bool("%sw%d_%d" % (tag, t, i)) for i, _ in xs] for t in range(3)]
        for t in range(3):
            s.add(Implies(active, PbEq([(v, 1) for v in sel[t]], 1)))
            for (i, b), v in zip(xs, sel[t]):
                s.add(Implies(v, b))
        for t1, t2 in itertools.combinations(range(3), 2):
            for (i, _), v1 in zip(xs, sel[t1]):
                for (j, _), v2 in zip(xs, sel[t2]):
                    s.add(Implies(And(v1, v2), Not(meq(ms[i], ms[j]))))

    for l in range(nslots):
        line_rules([(i, x[l][i]) for i in range(n)], {i: m[l][i] for i in range(n)}, "L%d" % l, used[l])
    if xe:
        line_rules([(i, xe[i]) for i in xe], me, "E", eSt)

    # --- Querstelle rules ----------------------------------------------------
    if tr:
        for q in range(nquer):
            Q = qpts[q]
            tN = {i: Bool("tN_%d_%d" % (q, i)) for i in Q}
            eN = {i: Bool("eN_%d_%d" % (q, i)) for i in Q}
            lab = {i: Int("lab_%d_%d" % (q, i)) for i in Q}
            elab = {i: Int("elab_%d_%d" % (q, i)) for i in Q}
            for i in Q:
                P = pts[i]
                k, d = P["kind"], P["d"]
                a = act[q][i]
                s.add(Implies(tN[i], a), Implies(eN[i], a), Implies(a, Or(tN[i], eN[i])))
                s.add(Implies(sc[i], And(lab[i] == code[i], elab[i] == code[i])))
                if d == 1:
                    if k == "P":
                        if quer_is_E:
                            s.add(Not(tN[i]))
                        else:
                            s.add(Implies(a, tN[i]))
                    elif k == "Q":
                        if quer_is_E:
                            s.add(Implies(a, tN[i]))
                        else:
                            s.add(Implies(And(a, crossI[i] >= 1), tN[i]))
                    else:
                        nonq = cross[i] + (If(xe[i], 1, 0) if i in xe else 0)
                        s.add(Implies(And(a, nonq >= 1), tN[i]))
            # at d=1 points with only Querstellen active: at most one non-transversal
            # (handled jointly below)
            s.add(cnt(list(tN.values())) >= 6)
            for r in Q:
                c = cnt([And(tN[i], lab[i] != lab[r]) for i in Q])
                s.add(Implies(tN[r], Or(c == 0, c >= 6)))
            tri = [And(eN[i], eN[j], eN[k], elab[i] != elab[j], elab[i] != elab[k], elab[j] != elab[k])
                   for i, j, k in itertools.combinations(Q, 3)]
            s.add(Or(tri))
            info.setdefault("tN", []).append(tN)
        if nquer == 2:
            for i, P in enumerate(pts):
                if len(P["geo"]) == 2 and P["d"] == 1:
                    a0, a1 = act[0][i], act[1][i]
                    t0, t1 = info["tN"][0][i], info["tN"][1][i]
                    s.add(Not(And(a0, Not(t0), a1, Not(t1))))
    info.update(m=m, me=me, pm=pm, sc=sc)
    return s, info


def show(s, info, pts):
    M = s.model()
    out = []
    for l in range(info["nslots"]):
        if M.evaluate(info["used"][l]):
            sup = [pts[i]["name"] for i in range(info["n"]) if M.evaluate(info["x"][l][i])]
            out.append(("N" if M.evaluate(info["isN"][l]) else "I", sup))
    if M.evaluate(info["eSt"]):
        out.append(("E", [pts[i]["name"] for i in info["xe"] if M.evaluate(info["xe"][i])]))
    for q, a in enumerate(info["act"]):
        out.append(("Quer%d" % q, [pts[i]["name"] for i in a if M.evaluate(a[i])]))
    return out
```

## Anhang B. Lagen und Läufe

**Hergeleitet (Programmcode).** `konfig.py` erzeugt die Lagen, `lauf.py` prüft einen Anteil davon, `rest.py` prüft die Lagen von Fall B, die in den angegebenen Ausgaben fehlen.

```python
# konfig.py
"""Enumeration of point configurations for the cases of the report."""
import itertools

def P(name, d, kind, onE, geo=()):
    return dict(name=name, d=d, kind=kind, onE=onE, geo=set(geo))

def base_E(nP_d, bQ, bZ, p, geo_of=None):
    pts = []
    for j, d in enumerate(nP_d):
        pts.append(P("P%d" % j, d, "P", True))
    pts += [P("Q%d" % j, 1, "Q", True) for j in range(bQ)]
    pts += [P("Z%d" % j, 2, "Z", True) for j in range(bZ)]
    pts += [P("O%d" % j, 2, "O", False) for j in range(p)]
    return pts

def case0():
    """no Querstelle (validation against Rechnung A of opus-a10-i1)."""
    for nP_d in [(1,1,1),(1,1,2),(1,2,2),(2,2,2)]:
        for bQ in range(1, 20):
            for bZ in range(0, 10):
                rest = 19 - sum(nP_d) - bQ - 2*bZ
                if rest < 0 or rest % 2: continue
                yield ("0", nP_d, bQ, bZ, rest//2), base_E(nP_d, bQ, bZ, rest//2), 0

YK = [None, ("P",1), ("P",2), ("Q",1), ("Z",1), ("Z",2)]

def caseA():
    """one Querstelle L' != E."""
    for Y in YK:
        nP = 3 - (1 if Y and Y[0] == "P" else 0)
        dY = Y[1] if Y else 0
        for x2 in range(nP + 1):
            Pd = tuple([1]*(nP-x2) + [2]*x2)
            for bQ in range(0, 12):
                if bQ == 0 and not (Y and Y[0] == "Q"): continue
                for bZ in range(0, 6):
                    for p in range(0, 6):
                        off = sum(Pd) + bQ + 2*bZ + 2*p
                        rest = 19 - off - dY
                        if rest < 0: continue
                        for n2 in range(rest//2 + 1):
                            n1 = rest - 2*n2
                            npts = (1 if Y else 0) + n1 + n2
                            if dY + n1 + 2*n2 < 8 or npts < 6: continue
                            pts = base_E(Pd, bQ, bZ, p)
                            if Y:
                                pts.append(P("Y", Y[1], Y[0], True, (0,)))
                            pts += [P("y%d" % j, 1, "L", False, (0,)) for j in range(n1)]
                            pts += [P("Y%d" % j, 2, "L", False, (0,)) for j in range(n2)]
                            yield ("A", Y, Pd, bQ, bZ, p, n1, n2), pts, 1

def caseB():
    """one Querstelle on E (the E-station)."""
    for Pd in [(1,1,1),(1,1,2),(1,2,2),(2,2,2)]:
        for bQ in range(1, 17):
            for z1 in range(0, 17):
                for z2 in range(0, 9):
                    for p in range(0, 6):
                        tot = sum(Pd) + bQ + z1 + 2*z2 + 2*p
                        dE = sum(Pd) + bQ + z1 + 2*z2
                        if tot != 19 or dE < 8 or 3 + bQ + z1 + z2 < 6: continue
                        pts = [P("P%d" % j, d, "P", True, (0,)) for j, d in enumerate(Pd)]
                        pts += [P("Q%d" % j, 1, "Q", True, (0,)) for j in range(bQ)]
                        pts += [P("z%d" % j, 1, "Z", True, (0,)) for j in range(z1)]
                        pts += [P("Z%d" % j, 2, "Z", True, (0,)) for j in range(z2)]
                        pts += [P("O%d" % j, 2, "O", False) for j in range(p)]
                        yield ("B", Pd, bQ, z1, z2, p), pts, 1

def caseC():
    """two Querstellen L' (0), L'' (1), neither equal to E."""
    XK = [None, ("L",1), ("L",2), ("P",1), ("P",2), ("Q",1), ("Z",1), ("Z",2)]
    YK2 = [None, ("P",1), ("P",2), ("Q",1), ("Z",1), ("Z",2)]
    def side_opts():
        for Y in YK2:
            for n1 in range(0, 12):
                for n2 in range(0, 6):
                    yield Y, n1, n2
    for X in XK:
        Xon = X is not None and X[0] != "L"
        dX = X[1] if X else 0
        sides = [(None, a, b) for a in range(12) for b in range(6)] if Xon else list(side_opts())
        for s1 in sides:
            for s2 in sides:
                if s1 < s2 if (s1[0] is not None and s2[0] is not None) else False:
                    pass
                key1 = (str(s1[0]), s1[1], s1[2]); key2 = (str(s2[0]), s2[1], s2[2])
                if key1 < key2: continue          # symmetry L' <-> L''
                (Y1, a1, b1), (Y2, a2, b2) = s1, s2
                dL1 = dX + (Y1[1] if Y1 else 0) + a1 + 2*b1
                dL2 = dX + (Y2[1] if Y2 else 0) + a2 + 2*b2
                np1 = (1 if X else 0) + (1 if Y1 else 0) + a1 + b1
                np2 = (1 if X else 0) + (1 if Y2 else 0) + a2 + b2
                if dL1 < 8 or dL2 < 8 or np1 < 6 or np2 < 6: continue
                inner = dL1 + dL2 - dX
                if inner > 19: continue
                nPin = sum(1 for Z in (X if Xon else None, Y1, Y2) if Z and Z[0] == "P")
                if nPin > 3: continue
                hasQ = any(Z and Z[0] == "Q" for Z in (X if Xon else None, Y1, Y2))
                nP = 3 - nPin
                for x2 in range(nP + 1):
                    Pd = tuple([1]*(nP-x2) + [2]*x2)
                    for bQ in range(0, 6):
                        if bQ == 0 and not hasQ: continue
                        for bZ in range(0, 3):
                            for p in range(0, 3):
                                if inner + sum(Pd) + bQ + 2*bZ + 2*p != 19: continue
                                pts = base_E(Pd, bQ, bZ, p)
                                if X:
                                    pts.append(P("X", X[1], X[0], Xon, (0, 1)))
                                if Y1: pts.append(P("Ya", Y1[1], Y1[0], True, (0,)))
                                if Y2: pts.append(P("Yb", Y2[1], Y2[0], True, (1,)))
                                pts += [P("a%d" % j, 1, "L", False, (0,)) for j in range(a1)]
                                pts += [P("A%d" % j, 2, "L", False, (0,)) for j in range(b1)]
                                pts += [P("b%d" % j, 1, "L", False, (1,)) for j in range(a2)]
                                pts += [P("B%d" % j, 2, "L", False, (1,)) for j in range(b2)]
                                yield ("C", X, Y1, a1, b1, Y2, a2, b2, Pd, bQ, bZ, p), pts, 2
```

```python
# lauf.py
import sys, time, json
import konfig, quermodell
from z3 import sat, unsat
case = sys.argv[1]; marks = sys.argv[2] == "m"; kub = sys.argv[3] == "k"
part, nparts = int(sys.argv[4]), int(sys.argv[5])
tmo = int(sys.argv[6]) if len(sys.argv) > 6 else 0
trf = (sys.argv[7] != "notr") if len(sys.argv) > 7 else True
gen = {"0": konfig.case0, "A": konfig.caseA, "B": konfig.caseB, "C": konfig.caseC}[case]
def keepC(k):
    _, X, Y1, a1, b1, Y2, a2, b2, Pd, bQ, bZ, p = k
    return p <= 1 and p + sum(1 for d in Pd if d == 2) + bQ + bZ >= 3
t0 = time.time()
for idx, (key, pts, nq) in enumerate(gen()):
    if idx % nparts != part: continue
    if case == "A" and not (2 <= key[5] <= 4): continue
    if case == "C" and not keepC(key): continue
    t1 = time.time()
    s, info = quermodell.build(pts, nq, quer_is_E=(case == "B"), marks=marks, kub=kub, tr=trf,
                               timeout_ms=tmo * 1000 if tmo else None)
    r = s.check()
    line = "%s %s %.1fs" % (key, r, time.time() - t1)
    if r == sat:
        line += " " + str(quermodell.show(s, info, pts))
    print(line, flush=True)
print("done", round(time.time() - t0), flush=True)
```

```python
# rest.py
"""Run the configurations of a case that are not yet in the given output files."""
import sys, time, ast
import konfig, quermodell
from z3 import sat
case = sys.argv[1]; files = sys.argv[2:]
done = set()
for f in files:
    for line in open(f):
        if line.startswith("("):
            key = ast.literal_eval(line[:line.index(")") + 1] if False else line.split(" unsat")[0].split(" sat")[0])
            done.add(key)
gen = {"B": konfig.caseB}[case]
t0 = time.time(); n = 0
for key, pts, nq in gen():
    if key in done: continue
    n += 1
    s, info = quermodell.build(pts, nq, quer_is_E=(case == "B"), timeout_ms=120000)
    r = s.check()
    print(key, r, "%.1fs" % (time.time() - t0), flush=True)
print("rest", n, "done", round(time.time() - t0), flush=True)
```

## Anhang C. Ausgaben

**Hergeleitet (Zählung der Ausgabedateien).** Eine Zeile je Ausgabedatei: Zahl der Lagen, unerfüllbar, erfüllbar, unknown, längste Einzelprüfung in Sekunden. `c0n` ist die Kontrolle gegen I1 Rechnung A (ohne Querstelle, ohne Marken, ohne Lemma K). `cBm` ist der erste Lauf von Fall B, `cBfull` und `cBrest` sind der zweite. `c0m` (abgebrochener Kontrolllauf mit Marken) ist nicht aufgeführt: 57 Lagen, alle unerfüllbar.

| Datei | Lagen | unerfüllbar | erfüllbar | unknown | max. s |
|---|---|---|---|---|---|
| c0n_0 | 32 | 26 | 6 | 0 | 19.1 |
| c0n_1 | 32 | 26 | 6 | 0 | 16.2 |
| c0n_2 | 32 | 32 | 0 | 0 | 16.7 |
| c0n_3 | 32 | 32 | 0 | 0 | 19.9 |
| cAm_0 | 118 | 118 | 0 | 0 | 6.3 |
| cAm_1 | 117 | 117 | 0 | 0 | 7.6 |
| cAm_2 | 115 | 115 | 0 | 0 | 7.1 |
| cAm_3 | 116 | 116 | 0 | 0 | 6.9 |
| cBm_0 | 272 | 272 | 0 | 0 | 22.9 |
| cBm_1 | 271 | 271 | 0 | 0 | 75.6 |
| cBfull | 642 | 642 | 0 | 0 | 19.1 |
| cBrest | 15 | 15 | 0 | 0 | 24.2 |
| cCm_0 | 87 | 87 | 0 | 0 | 3.4 |
| cCm_1 | 81 | 81 | 0 | 0 | 3.2 |
| cA_nomarks | 466 | 457 | 9 | 0 | 2.1 |
| cA_notr | 466 | 466 | 0 | 0 | 12.2 |
| cA_nokub | 466 | 466 | 0 | 0 | 2.4 |
| cC_nomarks | 168 | 166 | 2 | 0 | 0.8 |
| cC_notr | 168 | 168 | 0 | 0 | 2.5 |
| cC_nokub | 168 | 168 | 0 | 0 | 3 |

**Hergeleitet (Ausgabe).** Die erfüllbaren Gerüste der Läufe ohne Marken, wörtlich. Das Beispiel in §9 ist die erste Zeile.

```
('A', ('P', 1), (1, 1), 3, 0, 3, 5, 1) sat 0.4s [('I', ['Q1', 'O2', 'Y0']), ('I', ['Q2', 'O1', 'Y0']), ('N', ['Q0', 'O0', 'Y0']), ('I', ['O0', 'O2', 'y4']), ('N', ['Q2', 'O2', 'y3']), ('N', ['Q2', 'O0', 'y2']), ('I', ['O0', 'O1', 'y1']), ('N', ['Q1', 'O0', 'y0']), ('I', ['Q0', 'O1', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'y3', 'y4'])]
('A', ('P', 1), (1, 1), 3, 0, 3, 3, 2) sat 0.3s [('I', ['Q0', 'O2', 'Y1']), ('N', ['Q1', 'O1', 'Y1']), ('N', ['Q1', 'O2', 'Y0']), ('N', ['Q2', 'O1', 'Y0']), ('N', ['Q0', 'O0', 'Y0']), ('I', ['O0', 'O1', 'y2']), ('N', ['Q0', 'O1', 'y1']), ('I', ['O1', 'O2', 'y0']), ('I', ['Q2', 'O0', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'Y0', 'Y1'])]
('A', ('P', 1), (1, 2), 2, 0, 3, 5, 1) sat 0.3s [('N', ['Q1', 'O2', 'Y0']), ('N', ['Q0', 'O1', 'Y0']), ('I', ['P1', 'O0', 'Y0']), ('I', ['Q1', 'O1', 'y4']), ('I', ['P1', 'O2', 'y3']), ('I', ['O0', 'O1', 'y2']), ('I', ['P1', 'O1', 'y1']), ('N', ['Q1', 'O0', 'y0']), ('I', ['Q0', 'O0', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'y3', 'y4'])]
('A', ('P', 1), (1, 2), 2, 0, 3, 3, 2) sat 0.3s [('N', ['Q1', 'O2', 'Y1']), ('I', ['P1', 'O1', 'Y1']), ('N', ['Q0', 'O0', 'Y1']), ('I', ['Q1', 'O1', 'Y0']), ('I', ['P1', 'O0', 'Y0']), ('I', ['P1', 'O2', 'y2']), ('I', ['O0', 'O1', 'y1']), ('N', ['Q1', 'O0', 'y0']), ('I', ['Q0', 'O1', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'Y0', 'Y1'])]
('A', ('P', 1), (2, 2), 1, 0, 3, 5, 1) sat 0.3s [('N', ['Q0', 'O2', 'Y0']), ('I', ['P1', 'O1', 'Y0']), ('I', ['P0', 'O0', 'Y0']), ('N', ['Q0', 'O1', 'y4']), ('I', ['P1', 'O2', 'y3']), ('N', ['Q0', 'O0', 'y2']), ('I', ['O0', 'O2', 'y1']), ('I', ['P1', 'O0', 'y0']), ('I', ['P0', 'O1', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'y3', 'y4', 'Y0'])]
('A', ('P', 1), (2, 2), 1, 0, 3, 3, 2) sat 0.3s [('I', ['P0', 'O2', 'Y1']), ('I', ['O0', 'O1', 'Y1']), ('I', ['P1', 'O2', 'Y0']), ('I', ['P0', 'O1', 'Y0']), ('N', ['Q0', 'O0', 'Y0']), ('I', ['P1', 'O0', 'y2']), ('I', ['O0', 'O2', 'y1']), ('I', ['P0', 'O0', 'y0']), ('I', ['Q0', 'O1', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'Y0', 'Y1'])]
('A', ('P', 2), (1, 1), 3, 0, 3, 4, 1) sat 0.4s [('I', ['Q0', 'O2', 'Y0']), ('N', ['Q1', 'O1', 'Y0']), ('N', ['Q2', 'O0', 'Y0']), ('N', ['Q0', 'O0', 'y3']), ('I', ['Q1', 'O2', 'y2']), ('I', ['O0', 'O2', 'y1']), ('N', ['Q0', 'O1', 'y0']), ('I', ['O0', 'O1', 'Y']), ('I', ['Q2', 'O1', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'y3', 'Y0'])]
('A', ('P', 2), (1, 2), 2, 0, 3, 4, 1) sat 0.3s [('I', ['P1', 'O2', 'Y0']), ('I', ['Q1', 'O1', 'Y0']), ('N', ['Q0', 'O0', 'Y0']), ('I', ['P1', 'O1', 'y3']), ('I', ['O1', 'O2', 'y2']), ('I', ['Q0', 'O2', 'y1']), ('N', ['Q0', 'O1', 'y0']), ('I', ['O0', 'O1', 'Y']), ('N', ['Q1', 'O0', 'O2']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'y3', 'Y0'])]
('A', ('P', 2), (2, 2), 1, 0, 3, 4, 1) sat 0.3s [('I', ['P1', 'O2', 'Y0']), ('I', ['P0', 'O1', 'Y0']), ('N', ['Q0', 'O0', 'Y0']), ('I', ['O1', 'O2', 'y3']), ('N', ['Q0', 'O1', 'y2']), ('I', ['Q0', 'O2', 'y1']), ('I', ['P0', 'O2', 'y0']), ('I', ['O0', 'O2', 'Y']), ('I', ['P1', 'O0', 'O1']), ('E', ['P0', 'P1', 'Y']), ('Quer0', ['Y', 'y0', 'y1', 'y2', 'y3', 'Y0'])]
('C', ('L', 1), ('P', 1), 2, 2, ('P', 1), 2, 2, (1,), 3, 0, 0) sat 0.3s [('N', ['Q1', 'A1', 'B1']), ('I', ['Q2', 'A0', 'B1']), ('N', ['Q0', 'a0', 'B1']), ('N', ['Q2', 'A1', 'B0']), ('N', ['Q0', 'A0', 'B0']), ('N', ['Q1', 'a1', 'B0']), ('I', ['Q0', 'A1', 'b1']), ('I', ['Q1', 'A0', 'b0']), ('E', ['P0', 'Ya', 'Yb']), ('Quer0', ['X', 'Ya', 'a0', 'a1', 'A0', 'A1']), ('Quer1', ['X', 'Yb', 'b0', 'b1', 'B0', 'B1'])]
('C', ('L', 1), ('P', 1), 2, 2, ('P', 1), 2, 2, (2,), 2, 0, 0) sat 0.4s [('I', ['P0', 'A1', 'B1']), ('N', ['Q0', 'A0', 'B1']), ('N', ['Q1', 'a1', 'B1']), ('N', ['Q1', 'A1', 'B0']), ('I', ['P0', 'A0', 'B0']), ('I', ['Q0', 'a0', 'B0']), ('I', ['Q1', 'A0', 'b1']), ('N', ['Q0', 'A1', 'b0']), ('E', ['P0', 'Ya', 'Yb']), ('Quer0', ['X', 'Ya', 'a0', 'a1', 'A0', 'A1']), ('Quer1', ['X', 'Yb', 'b0', 'b1', 'B0', 'B1'])]
```
