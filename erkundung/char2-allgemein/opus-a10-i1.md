Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei L = 17: gemischte Lagen im Dreipunktzweig (I₁)

**Übernommen (Auftrag).** Autor: Claude Code (Opus), nach dem [Auftrag](auftrag-chatgpt-a10-i1.md), den Justus am 17.12.2026 in dieser Sitzung erteilt hat. Keine Fremdmodelle, keine Subagenten, kein Lean. Die Rechenblöcke dauerten jeweils höchstens 30 Minuten. Skripte und Ausgaben stehen im Anhang.

**Übernommen (git).** Lesestand: `f27b15b67e4ddd57e8560438abe5d6ca84cb6898` (Merge #1463). Die Auftragsdatei kam mit `b1f86c02b0b1abb01ff8d3b207249bb291728098` hinzu. Gelesen habe ich `CLAUDE.md`, den Kopf von `PROTOKOLL.md` und `STATUS.md`, das Ende von `LOG.md` und aus `versuche/` die beiden Dateien zu A₁₀ (V-A10-A11, V-A10-Q4). Vollständig gelesen habe ich [Opus, Dreipunktzweig](opus-a10-dreipunkt-q4.md) (OQ), [Dot, Wurzeltest](chatgpt-a10-frobenius-dreipunkt-wurzeltest.md) und [Gegenlesung](opus-gegenlesung-a10-frobenius.md). Nach Bedarf gelesen habe ich [A-Familie](chatgpt-a-familie-9-11.md) (AF) §§0, 2–3 und 6–7, aus [Operatorstarrheit II](claude/chatgpt-globale-operatorstarrheit.md) (GO) §§1–3 und aus [Astra #1418](codex-astra-a10-a11.md) (Astra) §7. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

**Übernommen (Hinweis von Justus).** Mein Randabschluss bei Stapleton + 2 ist ein zweiter Beweis von Antigravitys Lemma (KD) (`erkundung/format-npm/antigravity-stapleton-potential.md` §2.1, gegengelesen in #1370 und #1385). Er erschließt kein neues Gebiet. Den Angriff über den Auswertungscode verfolge ich nicht weiter. In diesem Bericht kommt beides nicht mehr vor.

## 0. Ergebnis

**Hergeleitet.** I₁ ist nicht vollständig abgeleitet. Gemischte Lagen sind jedoch in einem großen Teil des Teilfalls T1 ausgeschlossen, und zwar direkt, ohne Umweg über I₁. Gelten die Regeln (G1) und (G2) aus §2, so ist T1 unmöglich, gleich ob inzidente Stellen vorkommen oder nicht (Satz 2, §5). I₁ gilt dort also leer. Der Beweis benutzt die Y-Zerlegung mit Σ d_P = 19, die Blockoperatoren aller elf Stellen und Q13 an jedem Block. Die Θ-Basis und der Kubikrang 10 werden nicht gebraucht. Das Argument kommt wie bei OQ Satz 1 aus den Eigenmarken. Neu ist eine Spann-Fassung von Q13 (Lemma Q). Sie verlangt an Zweierblöcken drei markierende Geraden statt zwei. Der erste nicht ableitbare Schritt ist (G2): Keine inzidente Stelle hat einen Queranteil. Daneben bleibt (G1) offen: An den Sonderpunkten von L₀ liegt kein Block. Ein Gegenmodell habe ich nicht gefunden (§7).

| Aussage | Belegart | fehlender Schritt |
|---|---|---|
| Lemma A: Der Anteil einer Stelle an P verschwindet genau dann, wenn pr_P z_ω = 0 ist. Ein aktiver Rang-eins-Anteil hat stets g₁ ≠ 0 (§3.1) | Prosa | – |
| Nichtinzidente Stellen meiden supp k, also Q_ω ∉ {P₁, P₂, P₃} (§3.1) | Prosa | – |
| Lemma Q (Spann-Fassung von Q13): Für jede Gerade η durch P spannen die Anteile der Stellen auf Geraden ≠ η zusammen mit D_P den Block X_P (§3.2) | Prosa nach dem Beweis von GO Q13 | Eingang Q12 (S_η = 0) gegenlesen |
| Lemma L₀: Ist P ∈ L₀ kein Sonderpunkt, so liegen alle Stellen durch P auf einer Geraden, und es gilt d_P ≤ dim D_P (§3.3) | Prosa | – |
| Rangregel: Eine inzidente Stelle ohne Queranteil hat mindestens drei Trägerblöcke mit drei verschiedenen Marken (bei skalaren Blöcken). Bei genau drei Trägerblöcken sind die Marken Lagrange-Paare {y,z}, {x,z}, {x,y} (§3.4) | Prosa | – |
| K-Regel: Auf einer Dreipunktgeraden durch einen Block mit Marke {σ₁,σ₂} haben die beiden anderen die Marken {σ₁,w} und {σ₂,w} mit demselben w (§3.4) | Prosa | – |
| Blockklassifikation unter (G1) und (G2): Außenblöcke und Z-Blöcke haben Dimension 2, mindestens drei Geraden und sind skalar. Q-Blöcke haben Dimension 1. P_i mit d = 2 ist skalar mit Marke {σ₁,σ₂}. Keine Stelle liegt auf L₀ (§4) | Prosa | (G1), (G2) |
| Satz 2: Unter (G1) und (G2) ist T1 unmöglich, auch mit inzidenten Stellen (§5) | Prosa, Rechnung A (erschöpfend über die Gerüste) | (G1), (G2) |
| Gerüste, die nur Inzidenz, Q13 und Budget erfüllen, gibt es (12 Lagen). Erst die Marken schließen sie aus (§8) | Rechnung A | – |
| I₁ im ganzen Teilfall T1 | offen | **erster nicht ableitbarer Schritt: (G2)**, „keine inzidente Stelle hat einen Queranteil“. Daneben (G1) |
| Gegenmodell mit Q13 und Budget | nicht gefunden | Unter (G1) und (G2) gibt es keines (Satz 2). Jedes Gegenmodell braucht eine Querstelle oder einen Block an einem Sonderpunkt von L₀. Die Gerüstsuche mit einer Querstelle (Rechnung B) fand im kleinen durchsuchten Bereich keines. Sie ist nicht erschöpfend (§7) |

**Hergeleitet.** Kein Ausschluss von A₁₀, keine neue Ranggrenze. Satz 2 schließt eine Teillage des Dreipunktzweigs, die OQ Satz 1 umfasst. Die Träger mit 4 oder 5 Punkten und A₁₁ habe ich nicht bearbeitet.

## 1. Eingänge

**Übernommen (OQ §§1–6).** Schreibweise, Teilfall T1 mit (V1), (V3), (V4), Lemma D, die Wurzelwerte σ₁ ≠ σ₂ von f = s² + τst + ηt², das Eigenmarken-Lemma (Lemma E), das Rang-eins-Kriterium, Lemma Z (2×2-Starrheit) und die Marken im Teilfall. Für eine nichtinzidente Stelle ω hat der Schnittblock die Form X_{Q_ω} = F u_Q mit T = τ und N = η, also die Marke {σ₁, σ₂}, und es gilt ρ u_Q ∝ Q²⊗(μ_ω h_ω + s_ω c_ω h_E) mit μ_ω ≠ 0. An R_ω hat sie einen Rang-eins-Anteil mit der Marke {σ^ω(Q_ω), σ₂}, an S_ω mit der Marke {σ^ω(Q_ω), σ₁}. Dabei ist σ^ω(Q_ω) ∉ {σ₁, σ₂}. An P_i liegt ihr Anteil in F k_{P_i}. Andere Blöcke berührt sie nicht.

**Übernommen (GO §3).** S_η = 0 für jede Gerade η (Q12) und der Beweis von Q13: Ein Funktional f_P auf X_P mit f_P(D_P) = 0, auf die anderen Blöcke durch null fortgesetzt, liefert eine Auswertung mit Y-Träger bei P. Verschwindet es auf den Anteilen aller Stellen durch P, deren Gerade ≠ η ist, so liegt der a-Träger dieser Auswertung auf η. Aus S_η = 0 folgt dann f_P = 0. Für P ∉ L_ω gilt z_{ω,P} ∈ D_P.

**Übernommen (Astra §7).** Regel 2: Zwei Stellen auf derselben Geraden L ≠ L₀ gibt es nicht. FE: Kein a_ω ist ein Blockpunkt. Querkosten nach (11): Hat bei einer inzidenten Stelle ein Pfadanteil nach ρ eine Komponente quer zu h_ω, so braucht die Aufhebung der Queranteile mindestens sechs Punkte, und für ihre Gerade L′ gilt dim ρX_{L′} ≥ 8. Auf L₀ gibt es höchstens vier Punkte mit F₂(P) ∈ F·P^[2] (§7.3).

**Hergeleitet (Lesart).** Die Begründung von (11) arbeitet nur auf der Geraden der Stelle. Sie setzt keine Geradenlage der anderen Stellen voraus und gilt deshalb auch in T1 für jede inzidente Stelle.

**Übernommen (AF §§2–3).** 𝒱_P = {P⊗(P⊗h, x) : P^[2]·h = 0, F₂(P)·h = ℓ(P)x}. Für P ∉ L₀ ist ρ auf 𝒱_P injektiv und dim 𝒱_P ≤ 2. Längs jeder Stelle gilt die binäre Relation F₂(v)·h_ω = ℓ(v)G_ω(v) auf ⟨L_ω⟩. Die Operatoren T, N erhalten jeden Block, und es gilt T_P pr_P z_ω = pr_P Tz_ω, ebenso für N (AF (24)). Es gibt elf Ω-Stellen, mindestens eine davon ist nichtinzident (echter Nichtinzidenzfall).

## 2. Schreibweise und die beiden Regeln

**Hergeleitet (Festlegung).** Der Anteil einer Stelle ω am Block P ist v ↦ pr_P ζ_ω(v). Er ist eine binäre Quadrik mit Werten in X_P. ω heißt **aktiv** an P, wenn dieser Anteil nicht ganz in D_P = pr_P(Fk) liegt. Ein Anteil heißt **vom ν-Typ**, wenn ρ pr_P ζ_ω(v) für alle v in F·P⊗P⊗h_ω liegt. Ist ρ auf X_P injektiv, so ist ein Anteil vom ν-Typ ein Rang-eins-Anteil g_P(v)·w_P. Eine inzidente Stelle heißt **Querstelle**, wenn sie an einem Block einen Anteil hat, der nicht vom ν-Typ ist. Ein Punkt P ∈ L₀ heißt **Sonderpunkt**, wenn F₂(P) ∈ F·P^[2] ist.

**Hergeleitet (Festlegung).** Die beiden Regeln:

- (G1) An keinem Sonderpunkt von L₀ liegt ein Block.
- (G2) Keine inzidente Stelle ist eine Querstelle.

**Hergeleitet (Festlegung).** Punktarten bei T1: P₁, P₂, P₃ (Träger von k, d_i := d_{P_i}). Q-Punkte sind die Schnittpunkte Q_ω = L_ω ∩ E nichtinzidenter Stellen, b_Q ihre Zahl. Z-Punkte sind die übrigen Blockpunkte auf E, b_Z ihre Zahl. Außenpunkte sind die Blockpunkte außerhalb von E, p ihre Zahl. Die **E-Stelle** ist eine inzidente Stelle auf E selbst. Wegen E ≠ L₀ und Regel 2 gibt es höchstens eine. N-Geraden tragen nichtinzidente Stellen, I-Geraden inzidente Stellen ≠ E.

## 3. Lemmas

### 3.1 Aktivität und Defektträger

**Hergeleitet (Lemma A).** Ist pr_P z_ω = 0, so gilt pr_P Tz_ω = T_P pr_P z_ω = 0 und ebenso pr_P Nz_ω = 0. Der ganze Anteil verschwindet dann. Hat ein aktiver Anteil die Form g(v)·w mit g = g₁s² + g₂st + g₃t², so ist g₁ ≠ 0. Lemma E ist also auf jeden aktiven Rang-eins-Anteil anwendbar. Der Anteil ist dann gemeinsamer Eigenvektor von T und N, mit dem Wurzelpaar von g als Marke. Ist der Block skalar mit Eigenwerten (t_P, n_P), so gilt g ∝ s² + t_P st + n_P t². Die Quadrik ist dann durch die Marke des Blocks bis auf einen Skalar festgelegt.

**Hergeleitet.** Eine nichtinzidente Stelle trifft supp k nicht. Wäre P_i ∈ L_ω, so wirkte A_{n_ω} auf X_{P_i} als n_ω(P_i) = 0. Dann wäre pr_{P_i}(A_{n_ω} z_ω) = 0 ≠ s_ω k_{P_i}. Also gilt Q_ω ∉ {P₁, P₂, P₃}, und die Punktarten aus §2 sind disjunkt.

### 3.2 Lemma Q: Q13 als Spannbedingung

**Hergeleitet.** Lemma Q. Sei P ein Blockpunkt und η eine Gerade durch P. Dann gilt

    X_P = D_P + span{pr_P ζ_ω(v) : P ∈ L_ω, L_ω ≠ η, v ∈ ⟨L_ω⟩}.

Beweis. Wäre die rechte Seite ein echter Teilraum, so gäbe es ein f_P ≠ 0, das auf ihr verschwindet. Nach dem Beweis von GO Q13 (§1) liegt der a-Träger der Auswertung seiner Nullfortsetzung auf η. Stellen mit P ∉ L_ω tragen nur Anteile in D_P. Stellen mit P ∈ L_ω ≠ η verschwinden nach Wahl von f_P. Für Stellen mit P ∈ L_ω gilt L_ω ≠ η genau dann, wenn a_ω ∉ η, denn a_ω ≠ P nach FE. Wegen S_η = 0 ist die Auswertung null. Weil die Y-Stellen 𝒱 aufspannen, folgt f_P = 0. ∎

**Hergeleitet (Folgerung).** GO zählt in Q13 Stellen statt Dimensionen. Das ist nur richtig, wenn jede Stelle höchstens eine Dimension beiträgt. Sind alle an P aktiven Stellen vom Rang eins, so trägt jede Gerade durch P höchstens eine Dimension modulo D_P bei. Stellen auf verschiedenen Geraden mit ρ-Bildern P⊗P⊗h_ω sind unabhängig, weil n ↦ n^[2] auf Punkten injektiv ist. Dann gilt: Mit r aktiven Geraden (modulo D_P) ist d_P − dim D_P ≤ r − 1. Insbesondere braucht ein Zweierblock außerhalb von supp k mindestens **drei** aktive Geraden. Ein Einerblock außerhalb von supp k braucht mindestens zwei. Dann aber haben zwei Anteile vom ν-Typ unabhängige ρ-Bilder in einem eindimensionalen Block, ein Widerspruch. OQ §7 und Dot zählen dort zwei Geraden. Die Spann-Fassung ist schärfer und entspricht Regel 1 bei Astra §7.1.

### 3.3 Lemma L₀

**Hergeleitet.** Sei P ∈ L₀ kein Sonderpunkt und ω eine Stelle mit P ∈ L_ω. Es gilt P^[2]·h_ω = (P·n_ω)² = 0. Die binäre Relation bei v = P gibt F₂(P)·h_ω = ℓ(P)G_ω(P) = 0. Weil F₂(P) und P^[2] unabhängig sind, ist h_ω bis auf einen Skalar festgelegt. Damit ist auch n_ω festgelegt, denn n ↦ n^[2] ist auf Punkten injektiv. Alle Stellen durch P liegen also auf einer Geraden M_P. Lemma Q mit η = M_P ergibt d_P ≤ dim D_P.

**Hergeleitet (Folgerung).** Sei B = E ∩ L₀. Ist B kein Sonderpunkt, so gilt φ_E(B) = 0 nach Lemma D. Also erfüllt ν_E beide Gleichungen, und es ist M_B = E. Ein Block an B liegt dann in supp k mit d_B = 1, und nur die E-Stelle ist dort aktiv. Ein Q-Punkt ist nie B, denn eine nichtinzidente Gerade durch B wäre E. Unter (G1) gilt: Auf L₀ liegt höchstens ein Block, und zwar B ∈ supp k mit d_B = 1. Dort ist ρ injektiv, denn ρ k_B ≠ 0.

### 3.4 Rangregel und K-Regel

**Hergeleitet (Rangregel).** Sei ω eine inzidente Stelle ohne Queranteil. Ihr **Träger** sind die Blöcke, an denen ihr Anteil nicht verschwindet. Alle diese Blöcke seien ρ-injektiv. Schreibe ρ pr_P ζ_ω(v) = g_P(v)·P⊗P⊗h_ω. Die Summe über die Blöcke ist ρζ_ω(v) = v⊗v⊗h_ω. Für v = sa + tb gilt

    Σ_P g_P(s,t)·P⊗P = s²·a⊗a + st·(a⊗b + b⊗a) + t²·b⊗b.

Die drei Tensoren rechts sind unabhängig. Also spannen die g_P alle binären Quadriken auf. Der Träger hat mindestens drei Blöcke. Ist jeder Block des Trägers skalar oder eindimensional, so ist g_P nach §3.1 durch die Marke von P festgelegt. Dann trägt der Träger **mindestens drei verschiedene Marken**. Bei einem Träger aus genau drei Blöcken P_j sind die P_j⊗P_j unabhängig. Einsetzen von v = P_k gibt g_j(P_k) = δ_{jk}. Also ist g_j die Lagrange-Quadrik mit Nullstellen an den beiden anderen Punkten. Sie ist ungleich null bei a, nach FE. Mit den Parametern x, y, z der drei Punkte im Rahmen von ω sind die Marken {y,z}, {x,z} und {x,y}. Die drei Marken sind also paarweise verschieden und schneiden sich paarweise in genau einem Element, alle drei aber in keinem (**Dreiecksregel**). Für eine nichtinzidente Stelle nenne ich Q, R, S ihren Träger. Ihre Anteile an den P_i liegen in D und zählen nicht mit. Für ihren Träger gilt dieselbe Form nach OQ §6.

**Hergeleitet (K-Regel).** Hat ein Punkt einer Dreipunktgeraden die Marke {σ₁, σ₂}, so haben die beiden anderen nach der Dreiecksregel die Marken {σ₂, w} und {σ₁, w}. Dabei ist w ∉ {σ₁, σ₂} der Parameter des ersten Punktes. Nenne eine Marke vom **Typ 1**, wenn sie σ₁ enthält und σ₂ nicht, und vom **Typ 2** im umgekehrten Fall. Eine solche Gerade verbindet dann einen Punkt vom Typ 1 mit einem vom Typ 2, und beide Marken haben dasselbe zweite Element w.

**Hergeleitet (Gleichmarkenregel).** Eine Stelle mit dreipunktigem Träger (Dreipunktgerade) hat keine zwei Trägerblöcke mit derselben Marke. Eine Stelle mit vier oder mehr Trägerblöcken trägt mindestens drei verschiedene Marken.

## 4. Blockklassifikation unter (G1) und (G2)

**Hergeleitet.** Es gelte T1 mit (G1) und (G2).

1. *Außenpunkte.* Ein Außenpunkt liegt nicht auf L₀, nach Lemma L₀ und (G1). Also ist ρ dort injektiv und d ≤ 2. Jede an ihm aktive Stelle ist inzident oder hat ihn als R oder S. Ihr Anteil ist dann vom ν-Typ und hat Rang eins. Nach §3.2 ist d = 1 unmöglich. Also gilt d = 2, und es gibt mindestens drei aktive Geraden. Deren Anteile sind paarweise unabhängige gemeinsame Eigenvektoren. Nach Lemma Z sind T und N auf dem Block skalar. Der Block hat eine einzige Marke.
2. *Q-Punkte.* Es gilt Q ∉ L₀ (§3.3). Nach (V3) ist dim ρX_Q = 1, also d_Q = 1 mit der Marke {σ₁, σ₂}. Eine I-Gerade durch Q hat dort einen Anteil vom ν-Typ, also ρ-Bild in F·Q⊗Q⊗h_M. Dieses muss zu ρu_Q proportional sein. Das legt h_M fest, also gibt es höchstens eine I-Gerade durch Q. Die E-Stelle ist an Q nicht aktiv, denn h_E ist nicht proportional zu μh_ω + sch_E, weil μ ≠ 0 und L_ω ≠ E. Nach Lemma Q hat Q mindestens zwei aktive Geraden, darunter mindestens eine N-Gerade.
3. *P_i mit d_i = 1.* Es ist X_{P_i} = F k_{P_i} mit ρ-Bild in Richtung h_E. Eine I-Gerade hätte dort ein ρ-Bild in Richtung h_M ≠ h_E, ist dort also nicht aktiv. Nur die E-Stelle kann an P_i einen Anteil haben (in D_P).
4. *P_i mit d_i = 2.* Es gilt P_i ∉ L₀ (§3.3). Anteile der E-Stelle und der nichtinzidenten Stellen liegen in F k_{P_i} = D_{P_i}. Lemma Q verlangt also mindestens eine I-Gerade für η = E. Für η gleich dieser Geraden verlangt es eine zweite. Mit k_{P_i} und den Anteilen zweier I-Geraden gibt es drei paarweise unabhängige gemeinsame Eigenvektoren (h_E, h_{M₁}, h_{M₂}). Nach Lemma Z ist der Block skalar mit der Marke {σ₁, σ₂} von k. Ich nenne solche Punkte und die Q-Punkte **K-Punkte**.
5. *Z-Punkte.* Wie bei 1: d = 2, mindestens drei aktive Geraden (I-Geraden und die E-Stelle), skalar.
6. *Keine Stelle auf L₀.* Eine nichtinzidente Stelle auf L₀ hätte R, S auf L₀, also Außenblöcke auf L₀. Eine inzidente Stelle auf L₀ bräuchte nach der Rangregel drei Trägerblöcke auf L₀, es gibt aber höchstens einen. Nach Regel 2 liegen die elf Stellen also auf elf verschiedenen Geraden.
7. *Die E-Stelle.* Ihr Träger liegt in den P_i und den Z-Punkten. Alle P_i haben die Marke {σ₁, σ₂} (bei d_i = 1 über k, bei d_i = 2 nach 4). Nach der Rangregel braucht sie also mindestens zwei Z-Punkte mit verschiedenen Marken: b_Z ≥ 2.
8. *Budget.* Mit x := #{i : d_i = 2} gilt Σ d_P = 3 + x + b_Q + 2b_Z + 2p = 19, also

       x + b_Q + 2b_Z + 2p = 16,   b_Q ≥ 1.   (B)

**Hergeleitet (Inzidenz).** Jede Gerade ≠ E enthält mindestens zwei Außenpunkte. N-Geraden enthalten R und S. I-Geraden haben mindestens drei Trägerblöcke, davon höchstens einen auf E (an P_i mit d_i = 1 verschwindet ihr Anteil nach §4.3). Zwei Geraden teilen höchstens einen Punkt. Also benutzen verschiedene Geraden ≠ E verschiedene Paare von Außenpunkten. Durch einen Punkt e ∈ E gehen höchstens ⌊p/2⌋ Geraden ≠ E. Nur K-Punkte und Z-Punkte liegen auf Geraden ≠ E.

## 5. Satz 2

**Hergeleitet.** Satz 2. In A₁₀ (Charakteristik 2, L = 17, j = 1, u_Ω = 8, D_op = Fk) gibt es keinen Fall von T1, in dem (G1) und (G2) gelten. Inzidente Stellen sind dabei zugelassen. Insbesondere gilt I₁ in diesem Bereich leer, und gemischte Lagen sind dort ausgeschlossen.

Beweis. Sei k_L die Zahl der Außenpunkte auf der Geraden L. Die Geraden ≠ E sind mindestens zehn, und es gilt Σ_{L≠E} C(k_L, 2) ≤ C(p, 2).

*p ≤ 4:* C(4,2) = 6 < 10.

*p ≥ 8:* (B) ergibt b_Q ≤ 0.

*p = 5:* C(5,2) = 10. Also gibt es genau zehn Geraden ≠ E, und die E-Stelle existiert. Jede Gerade ≠ E hat k_L = 2 und deshalb einen Punkt auf E. Nach §4.7 gilt b_Z ≥ 2. Mit (B) folgt b_Z = 2 und x + b_Q = 2. Es gibt höchstens vier Punkte auf E, die Geraden ≠ E tragen, je höchstens ⌊5/2⌋ = 2. Das sind höchstens 8 < 10 Geraden.

*p = 6:* (B) ergibt x + b_Q + 2b_Z = 4, also b_Z ≤ 1. Nach §4.7 gibt es keine E-Stelle, und alle elf Geraden sind ≠ E. Sei a die Zahl der Geraden mit k_L = 2. Jede andere Gerade hat k_L ≥ 3. Also gilt a + 3(11 − a) ≤ 15, das heißt a ≥ 9. Jede Gerade mit k_L = 2 hat genau drei Trägerblöcke, einen davon auf E.
- *b_Z = 0:* Alle Punkte auf E mit Geraden ≠ E sind K-Punkte. Die mindestens neun Geraden mit k_L = 2 sind Dreipunktgeraden durch K-Punkte. Nach der K-Regel verbinden sie einen Außenpunkt vom Typ 1 mit einem vom Typ 2. Die Marke eines Außenpunkts ist eindeutig (§4.1), also auch sein Typ. Ein bipartiter Graph auf sechs Ecken mit mindestens neun Kanten ist K₃,₃. Also ist a = 9. Die zwei übrigen Geraden haben k_L ≥ 3, und alle Paare ihrer Außenpunkte sind unbenutzt. Die unbenutzten Paare sind die sechs Paare gleichen Typs. Sie bilden zwei disjunkte Dreiecke. Also ist die Menge der Außenpunkte jeder der beiden Geraden eines dieser Dreiecke, und eine Gerade enthält die drei Punkte vom Typ 1. Längs der Kanten von K₃,₃ ist w nach der K-Regel gleich, und K₃,₃ ist zusammenhängend. Also haben alle drei Punkte vom Typ 1 dieselbe Marke {σ₁, w}. Hat die Gerade nur diese drei Trägerblöcke, so widerspricht das der Gleichmarkenregel. Hat sie zusätzlich einen K-Punkt, so trägt sie nur die zwei Marken {σ₁,σ₂} und {σ₁,w}, wieder ein Widerspruch.
- *b_Z = 1:* Dann gilt x + b_Q = 2. Es gibt drei Punkte auf E mit Geraden ≠ E (Z und zwei K-Punkte), je höchstens drei. Also ist a = 9, und jeder dieser Punkte trägt ein perfektes Matching der sechs Außenpunkte. Die übrigen zwei Geraden haben je k_L ≥ 3 und finden nur noch sechs Paare. Also gilt k_L = 3, und alle 15 Paare sind benutzt. Jede der elf Geraden ist damit eine Dreipunktgerade. Die Vereinigung der beiden K-Matchings ist ein Kreis C₆, abwechselnd vom Typ 1 und vom Typ 2. Längs C₆ ist w gleich, also haben zwei Punkte vom Typ 1 dieselbe Marke. Ihr Paar liegt auf einer Dreipunktgeraden. Das widerspricht der Gleichmarkenregel.

*p = 7:* (B) ergibt b_Z = 0 und x + b_Q = 2. Es gibt also zwei K-Punkte und keine E-Stelle. Mit a + 3(11 − a) ≤ 21 folgt a ≥ 6. Jeder K-Punkt trägt höchstens ⌊7/2⌋ = 3 Geraden, also ist a = 6. Die übrigen fünf Geraden haben k_L ≥ 3 und finden noch 15 Paare. Also gilt k_L = 3, und alle 21 Paare sind benutzt. Ein K-Punkt mit drei Geraden kann keine weitere Gerade mit zwei Außenpunkten tragen. Also sind alle elf Geraden Dreipunktgeraden. Die beiden K-Matchings haben zusammen sechs Kanten auf sieben Ecken. Eine Zusammenhangskomponente hat also mindestens drei Ecken. Längs ihr gilt die K-Regel. Zwei Ecken im Abstand 2 sind vom selben Typ und haben dieselbe Marke {σ_i, w}. Ihr Paar liegt auf einer Dreipunktgeraden. Das widerspricht der Gleichmarkenregel. ∎

**Hergeleitet (Reichweite).** Der Beweis benutzt: die Y-Zerlegung mit Σ d_P = 19 und die Blockoperatoren aller elf Stellen (Lemma A, Lemma E, Lemma Z), Q13 in der Spann-Fassung (Lemma Q) an allen Blöcken, Regel 2, FE, Lemma D sowie die Marken im Teilfall aus OQ §6. Die Θ-Basis, Kubikrang 10 und Q4 benutzt er nicht. OQ Satz 1 ist der Spezialfall ohne inzidente Stellen. Der offene Punkt aus OQ §10 (doppelt belegte Gerade L₀) entfällt unter (G1) und (G2) nach §4.6.

**Hergeleitet (Rechnung A).** Die Gerüstprüfung `geruest.py` (Anhang) kodiert die Punktarten aus §4, die Inzidenzregeln, die Grade aus Lemma Q, die Dreiecksregel und die Rangregel als SAT-Problem in z3. Sie geht alle Tupel (d₁, d₂, d₃, b_Q, b_Z, p) mit (B) durch, bis auf Vertauschung der P_i, also 128 Lagen. Ergebnis: Mit Marken ist keine Lage erfüllbar. Ohne Marken sind 12 Lagen erfüllbar (§8). 16 Markensymbole genügen: Freie Marken gibt es nur an Außenpunkten und Z-Punkten. Nach (B) mit b_Q ≥ 1 gilt p + b_Z ≤ 7, und mit σ₁, σ₂ kommen höchstens 2·7 + 2 = 16 verschiedene Werte vor. Die Rechnung ist eine Kontrolle des Gerüsts, kein Beleg für die algebraischen Schritte in §§3–4.

## 6. Abbruch: der erste nicht ableitbare Schritt

**Offen.** Der erste Schritt, den ich nicht ableiten kann, ist

    (G2): Im Teilfall T1 hat keine inzidente Stelle einen Queranteil.

Was fehlt: Eine Querstelle ω′ auf L′ hat Anteile, die nicht vom ν-Typ sind. Für L′ liefert die Rangregel deshalb weder die Mindestzahl verschiedener Marken noch die Dreiecksregel. An einem Punkt von L′ kann ein Einerblock neben einer einzigen ν-Geraden bestehen, denn der Queranteil kann deren Richtung h_M treffen. Damit entfallen §4.1 und der Typenschluss aus §5 für die Punkte von L′. Was bleibt (übernommen, Astra (11)): L′ hat mindestens sechs Trägerblöcke, und es gilt dim ρX_{L′} ≥ 8. Astra §§7.3–7.4 schließen Ausnahmen nur in der Geradenlage aus. Ihre Zählung benutzt, dass jede Stelle auf ihrer Geraden lebt. Die nichtinzidenten Stellen von T1 haben aber Anteile an P_i, außerhalb ihrer Geraden, und das Budget verteilt sich anders. Eine Übertragung dieser Zählung auf T1 habe ich nicht gefunden.

**Offen.** Daneben ist (G1) nicht abgeleitet. An einem Sonderpunkt P ∈ L₀ gilt d_P ≤ 3. ρ hat dort den Kern {P⊗(0,x)}, und die Stellen durch P liegen nicht mehr auf einer Geraden. Lemma E und die Rangregel greifen dort nur, wenn die Anteile Rang eins haben. Das habe ich nicht gezeigt. Es gibt höchstens vier Sonderpunkte (Astra §7.3).

**Hergeleitet.** Nach der Abbruchregel höre ich hier auf.

## 7. Gegenmodell

**Hergeleitet.** Ein Gegenmodell zu I₁, das Q13 und das Budget erfüllt, habe ich nicht gefunden. Die Gründe:

1. Unter (G1) und (G2) gibt es keines, nach Satz 2. Jedes Gegenmodell muss also eine Querstelle oder einen Block an einem Sonderpunkt von L₀ enthalten. Beide Lagen verlangen eine innere Algebra (Queranteile mit Quartik-Aufhebung über mindestens sechs Punkte, oder Blöcke der Dimension bis 3 mit Ergänzungskern), die ich nicht gebaut habe.
2. OQs Gegenmodell (OQ §8, Rechnung C) hat nur zwei Stellen. Es verletzt Q13 an R, S, X₁ und X₂. Eine Fortsetzung zu elf Stellen ohne Querstelle und ohne Block an einem Sonderpunkt ist nach Satz 2 unmöglich.
3. Rechnung B (`quer.py`, Anhang) sucht Gerüste mit genau einer Querstelle L′ und dim X_{L′} ≥ 8 mit mindestens sechs Punkten auf L′. Sie benutzt dieselben Regeln wie Rechnung A für alle anderen Stellen, ohne Markenbedingung auf L′. An Einerblöcken auf L′ ist genau eine ν-Gerade erlaubt, an Zweierblöcken auf L′ sind es mindestens zwei. Ergebnis: 206 Lagen geprüft, keine erfüllbar. Durchsucht sind nur Querstellen mit genau fünf Außenpunkten auf L′ und einem Blockpunkt auf E. Bei höchstens zwei Einerblöcken unter den fünf ist der Bereich vollständig, bei drei Einerblöcken teilweise. Dann griff die Zeitgrenze. Die Suche ist nicht erschöpfend: Sie behandelt nur eine Querstelle und beschränkte Bereiche (bis acht Punkte auf L′, b_Q ≤ 5, b_Z ≤ 2, höchstens vier Außenpunkte außerhalb von L′). Ein Gerüst wäre ohnehin erst ein Kandidat, kein Modell.

**Hergeleitet (gescheiterter Ansatz).** Von Hand habe ich ein Gerüst mit einer Querstelle L′ gebaut. Zwei Punkte außerhalb von L′ sind dabei Perspektivitätszentren, und drei Außenpunkte liegen auf einer Geraden M. Es erfüllt Inzidenz, Q13 und das Budget. Es scheitert an den Marken: Die drei Außenpunkte auf M erhalten über die K-Regel dieselbe Marke, entgegen der Gleichmarkenregel. Der Auftrag beschränkt die Änderungen auf diese Datei, daher lege ich unter `versuche/` nichts ab.

## 8. Rolle der Marken

**Hergeleitet (Rechnung A ohne Marken).** Ohne die Markenbedingungen (nur Inzidenz, Grade aus Lemma Q und Budget) sind diese Lagen erfüllbar:

| (d₁,d₂,d₃) | (b_Q, b_Z, p) |
|---|---|
| (1,1,1) | (2,0,7), (2,1,6), (4,0,6), (4,1,5) |
| (1,1,2) | (1,0,7), (1,1,6), (3,0,6), (3,1,5) |
| (1,2,2) | (2,0,6), (2,1,5) |
| (2,2,2) | (1,0,6), (1,1,5) |

Das Hindernis liegt also wie in OQ Rechnung B in den Operatoren T, N, nicht in der Inzidenz. Die Lagen mit p = 5 sind nur erfüllbar, weil die Prüfung ohne Marken die E-Stelle nicht verlangt. Mit der Rangregel braucht die E-Stelle b_Z ≥ 2.

## 9. Was offen bleibt

**Offen.** (G2) und (G1) aus §6. Erst damit ist I₁ im ganzen Teilfall T1 entschieden.

**Offen.** Die Θ-Basis und der Kubikrang 10 sind in Satz 2 nicht benutzt. Für den Ausschluss einer Querstelle könnten sie nötig werden, so wie Astra §7.3 den Kubikrang bei zwei Ausnahmen braucht.

**Offen.** Die Eingänge Q12 (S_η = 0), der Beweis von Q13, Regel 2, FE und Astra (11) sind nicht gegengelesen. Satz 2 hängt an Q12 über Lemma Q.

**Offen.** Träger mit 4 oder 5 Punkten und A₁₁ habe ich nicht bearbeitet. Das schließt der Auftrag aus.

## 10. Rechnung

**Hergeleitet.** Python 3.13.18, z3 5.5.0, im Notizordner der Sitzung, nicht im Repo.

- Rechnung A: `geruest.py <d₁d₂d₃>`, vier Läufe für 111, 112, 122 und 222. Der erste Lauf über alle Tupel nacheinander wurde vor der 30-Minuten-Grenze abgebrochen, nachdem 111 vollständig war. Die drei anderen Tupel liefen danach parallel, jeweils in wenigen Minuten. Ausgabe je Lage: Erfüllbarkeit ohne Marken, dann mit Marken. Summe: 128 Lagen, mit Marken 0 erfüllbar.
- Rechnung B: `quer.py`, ein Lauf. Das Skript prüft nach jeder Lage eine eigene Grenze von 1500 s, der Lauf selbst war auf 1600 s begrenzt. Die äußere Grenze griff mitten in der Lage (q, u, e_{L′}) = (5, 3, P). Geprüft sind 206 Lagen, alle unerfüllbar (Aufteilung nach Art des E-Punkts auf L′ in Anhang C). Querstellen mit sechs bis acht Außenpunkten auf L′ sind nicht erreicht.

## 11. Verbrauch

**Übernommen (Sitzung).** Keine Fremdmodell-Anfrage, keine Subagenten, kein Lean. Rechenblöcke je höchstens 30 Minuten. Nichts aus dem Projektgedächtnis eingeblendet, nichts dorthin geschrieben.

## Anhang A – `geruest.py`

```python
"""Exhaustive check of the combinatorial core of Satz 2 (regime G).

Abstract skeleton: off-E points (d=2, scalar mark), E-points P1..P3 (d in {1,2}),
Q-points (d=1, mark {s1,s2}), Z-points (d=2, scalar mark), eleven station lines.
Constraints C1-C11 as in the report.  Output: satisfiable configurations (expected: none).
"""
import itertools, sys
from z3 import Solver, Bool, Int, Or, And, Not, If, Sum, Implies, sat, Distinct, BoolVal

S1, S2 = 0, 1          # symbols sigma_1, sigma_2
K = 16                 # number of mark symbols

def configs():
    dsel = tuple(int(c) for c in sys.argv[1]) if len(sys.argv) > 1 else None
    for d in itertools.product((1, 2), repeat=3):
        if dsel is not None and d != dsel:
            continue
        for bQ in range(1, 20):
            for bZ in range(0, 10):
                rest = 19 - sum(d) - bQ - 2 * bZ
                if rest < 0 or rest % 2:
                    continue
                yield d, bQ, bZ, rest // 2

def solve(d, bQ, bZ, p, with_marks=True):
    off = [("x", i) for i in range(p)]
    Pk = [("P", i) for i in range(3)]
    Qs = [("Q", i) for i in range(bQ)]
    Zs = [("Z", i) for i in range(bZ)]
    usableE = Qs + Zs + [Pk[i] for i in range(3) if d[i] == 2]
    # candidate lines: (kind, frozenset of active points)
    cands = []
    for r in range(2, p + 1):
        for S in itertools.combinations(off, r):
            if r >= 3:
                cands.append(("I", frozenset(S)))
            for e in usableE:
                cands.append(("I", frozenset(S) | {e}))
                if e[0] == "Q" and r == 2:
                    cands.append(("N", frozenset(S) | {e}))
    Eusable = Pk + Zs          # E-station may be active at P_i (any d) and Z
    for r in range(3, len(Eusable) + 1):
        for S in itertools.combinations(Eusable, r):
            cands.append(("E", frozenset(S)))
    sel = [Bool("l%d" % i) for i in range(len(cands))]
    s = Solver()
    s.add(Sum([If(b, 1, 0) for b in sel]) == 11)
    s.add(Sum([If(b, 1, 0) for b, c in zip(sel, cands) if c[0] == "E"]) <= 1)
    pts = off + Pk + Qs + Zs
    # C7: two selected lines share at most one active point
    for a, b in itertools.combinations(pts, 2):
        ls = [x for x, c in zip(sel, cands) if a in c[1] and b in c[1]]
        if len(ls) > 1:
            s.add(Sum([If(x, 1, 0) for x in ls]) <= 1)
    def deg(P, kinds=("I", "N", "E")):
        return Sum([If(x, 1, 0) for x, c in zip(sel, cands) if P in c[1] and c[0] in kinds])
    for x in off:
        s.add(deg(x) >= 3)                       # C1
    for q in Qs:                                 # C2
        s.add(deg(q, ("N",)) >= 1, deg(q, ("I",)) <= 1, deg(q) >= 2)
    for z in Zs:
        s.add(deg(z) >= 3)                       # C3
    for i in range(3):                           # C4
        if d[i] == 2:
            s.add(deg(Pk[i], ("I", "N")) >= 2)
    if not with_marks:
        return s.check() == sat
    # marks
    mk = {}
    for P in off + Zs:
        lo, hi = Int("lo_%s%d" % P), Int("hi_%s%d" % P)
        s.add(0 <= lo, lo <= hi, hi < K)
        mk[P] = (lo, hi)
    for P in Qs + Pk:
        mk[P] = (S1, S2)
    def eqset(A, B):
        return And(A[0] == B[0], A[1] == B[1])
    def inter(A, B):
        return Sum([If(a == b, 1, 0) for a in A for b in B])
    for x, c in zip(sel, cands):
        P = sorted(c[1])
        if len(P) == 3:
            A, B, C = (mk[t] for t in P)
            cons = [A[0] < A[1], B[0] < B[1], C[0] < C[1],
                    inter(A, B) == 1, inter(A, C) == 1, inter(B, C) == 1]
            for a in A:
                cons.append(Not(And(Or(a == B[0], a == B[1]), Or(a == C[0], a == C[1]))))
            s.add(Implies(x, And(cons)))
        else:                                    # rank lemma: >= 3 distinct marks
            tri = [And(Not(eqset(mk[a], mk[b])), Not(eqset(mk[a], mk[c_])), Not(eqset(mk[b], mk[c_])))
                   for a, b, c_ in itertools.combinations(P, 3)]
            s.add(Implies(x, Or(tri)))
    r = s.check()
    if r == sat:
        m = s.model()
        return [c for x, c in zip(sel, cands) if m.evaluate(x)]
    return None

if __name__ == "__main__":
    found = 0
    for d, bQ, bZ, p in configs():
        ok_inc = solve(d, bQ, bZ, p, with_marks=False)
        res = solve(d, bQ, bZ, p) if ok_inc else None
        print("d=%s bQ=%d bZ=%d p=%d  incidence+Q13: %s  with marks: %s"
              % (d, bQ, bZ, p, ok_inc, "SAT" if res else "UNSAT"), flush=True)
        if res:
            found += 1
            print("   ", res)
    print("satisfiable configurations:", found)
```

## Anhang B – `quer.py`

```python
"""Search for a skeleton with one incident transversal station ("Querstelle") L'.

Not exhaustive: looks for a SATISFIABLE skeleton (counter-skeleton) under the
counting and mark rules that hold for nu-type lines.  L' itself carries no mark
constraint (its components need not be of Lagrange type).
"""
import itertools, sys, time
from z3 import Solver, Bool, Int, Or, And, Not, If, Sum, Implies, sat

S1, S2, K = 0, 1, 16

def build(q, u, eL, d, bQ, bZ, poff):
    """q off-E points on L' (first u of dimension 1), eL: kind of E-point of L'
    ('none','P','Q','Z','W'), d: dims of P1..P3, bQ, bZ, poff off-E points off L'."""
    onL = [("y", i) for i in range(q)]
    off = [("x", i) for i in range(poff)]
    Pk = [("P", i) for i in range(3)]
    Qs = [("Q", i) for i in range(bQ)]
    Zs = [("Z", i) for i in range(bZ)]
    Ws = [("W", 0)] if eL == "W" else []
    eLp = {"none": None, "P": Pk[0], "Q": Qs[0] if Qs else None, "Z": Zs[0] if Zs else None,
           "W": ("W", 0)}[eL]
    if eL != "none" and eLp is None:
        return None
    if eL == "P" and d[0] != 1:
        return None
    dim = {}
    for i, y in enumerate(onL):
        dim[y] = 1 if i < u else 2
    for x in off: dim[x] = 2
    for i, P in enumerate(Pk): dim[P] = d[i]
    for Q in Qs: dim[Q] = 1
    for Z in Zs: dim[Z] = 2
    for W in Ws: dim[W] = 1
    if sum(dim.values()) != 19:
        return None
    Lset = frozenset(onL + ([eLp] if eLp else []))
    if sum(dim[t] for t in Lset) < 8 or len(Lset) < 6:
        return None
    offE = onL + off
    usableE = Qs + Zs + Ws + [Pk[i] for i in range(3) if d[i] == 2]
    cands = []
    for r in range(2, len(offE) + 1):
        for S in itertools.combinations(offE, r):
            if sum(1 for t in S if t[0] == "y") > 1:
                continue                      # meets L' at most once
            if r >= 3:
                cands.append(("I", frozenset(S)))
            for e in usableE:
                if e == eLp and any(t[0] == "y" for t in S):
                    continue
                cands.append(("I", frozenset(S) | {e}))
                if e[0] == "Q" and r == 2:
                    cands.append(("N", frozenset(S) | {e}))
    Eus = Pk + Zs + Ws
    for r in range(3, len(Eus) + 1):
        for S in itertools.combinations(Eus, r):
            cands.append(("E", frozenset(S)))
    sel = [Bool("l%d" % i) for i in range(len(cands))]
    s = Solver()
    s.add(Sum([If(b, 1, 0) for b in sel]) == 10)
    s.add(Sum([If(b, 1, 0) for b, c in zip(sel, cands) if c[0] == "E"]) <= 1)
    pts = offE + Pk + Qs + Zs + Ws
    for a, b in itertools.combinations(pts, 2):
        ls = [x for x, c in zip(sel, cands) if a in c[1] and b in c[1]]
        if a in Lset and b in Lset:
            for x in ls: s.add(Not(x))
        elif len(ls) > 1:
            s.add(Sum([If(x, 1, 0) for x in ls]) <= 1)
    def deg(P, kinds=("I", "N", "E")):
        return Sum([If(x, 1, 0) for x, c in zip(sel, cands) if P in c[1] and c[0] in kinds])
    nu = ("I", "E")                           # nu-type kinds (N is nu-type off Q too)
    for y in onL:
        if dim[y] == 1:
            s.add(deg(y) == 1)                # exactly one nu-line besides L'
        else:
            s.add(deg(y) >= 2)
    for x in off:
        s.add(deg(x) >= 3)
    for Q in Qs:
        s.add(deg(Q, ("N",)) >= 1, deg(Q, ("I",)) <= 1)
        s.add(deg(Q) + (1 if Q in Lset else 0) >= 2)
    for Z in Zs:
        s.add(deg(Z) + (1 if Z in Lset else 0) >= 3)
    for W in Ws:
        s.add(deg(W) == 1)
    for i in range(3):
        if d[i] == 2:
            s.add(deg(Pk[i], ("I", "N")) >= 2)
    # marks per incidence
    mk = {}
    for i, (x, c) in enumerate(zip(sel, cands)):
        for P in c[1]:
            if P[0] in ("Q", "P"):
                mk[(i, P)] = (S1, S2)
            else:
                lo, hi = Int("lo%d_%s%d" % (i, P[0], P[1])), Int("hi%d_%s%d" % (i, P[0], P[1]))
                s.add(0 <= lo, lo <= hi, hi < K)
                mk[(i, P)] = (lo, hi)
    def eqm(A, B): return And(A[0] == B[0], A[1] == B[1])
    def inter(A, B): return Sum([If(a == b, 1, 0) for a in A for b in B])
    # scalar points: all nu-line marks equal when >= 3 nu-lines (off-L' points and Z always)
    for P in pts:
        if P[0] in ("Q", "P"):
            continue
        inc = [i for i, c in enumerate(cands) if P in c[1]]
        for i, j in itertools.combinations(inc, 2):
            scal = deg(P) >= 3
            s.add(Implies(And(sel[i], sel[j], scal), eqm(mk[(i, P)], mk[(j, P)])))
    for i, (x, c) in enumerate(zip(sel, cands)):
        P = sorted(c[1])
        M = [mk[(i, t)] for t in P]
        if len(P) == 3:
            A, B, C = M
            cons = [A[0] < A[1], B[0] < B[1], C[0] < C[1],
                    inter(A, B) == 1, inter(A, C) == 1, inter(B, C) == 1]
            for a in A:
                cons.append(Not(And(Or(a == B[0], a == B[1]), Or(a == C[0], a == C[1]))))
            s.add(Implies(x, And(cons)))
        else:
            tri = [And(Not(eqm(A, B)), Not(eqm(A, C)), Not(eqm(B, C)))
                   for A, B, C in itertools.combinations(M, 3)]
            s.add(Implies(x, Or(tri)))
    return s, sel, cands, mk, Lset, dim

if __name__ == "__main__":
    t0 = time.time()
    tried = 0
    for q in range(5, 9):
        for u in range(0, q + 1):
            for eL in ("none", "P", "Q", "Z", "W"):
                for d in ((1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2)):
                    for bQ in range(1, 6):
                        for bZ in range(0, 3):
                            for poff in range(0, 5):
                                r = build(q, u, eL, d, bQ, bZ, poff)
                                if r is None:
                                    continue
                                s, sel, cands, mk, Lset, dim = r
                                tried += 1
                                res = s.check()
                                print(q, u, eL, d, bQ, bZ, poff, res, round(time.time() - t0), flush=True)
                                if res == sat:
                                    m = s.model()
                                    print("L' =", sorted(Lset))
                                    print("dims", dim)
                                    for i, (x, c) in enumerate(zip(sel, cands)):
                                        if m.evaluate(x):
                                            print(c[0], sorted(c[1]),
                                                  [(t, m.evaluate(mk[(i, t)][0]) if not isinstance(mk[(i, t)][0], int) else mk[(i, t)][0],
                                                    m.evaluate(mk[(i, t)][1]) if not isinstance(mk[(i, t)][1], int) else mk[(i, t)][1])
                                                   for t in sorted(c[1])])
                                    sys.exit(0)
                                if time.time() - t0 > 1500:
                                    print("time limit, tried", tried); sys.exit(0)
    print("no skeleton found, tried", tried)
```

## Anhang C – Ausgaben

**Hergeleitet.** Rechnung A, alle vier Läufe (Zeilen „d=… incidence+Q13: … with marks: …“):

```text
d=(1, 1, 1) bQ=2 bZ=0 p=7  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 1) bQ=2 bZ=1 p=6  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 1) bQ=2 bZ=2 p=5  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=2 bZ=3 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=2 bZ=4 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=2 bZ=5 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=2 bZ=6 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=2 bZ=7 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=4 bZ=0 p=6  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 1) bQ=4 bZ=1 p=5  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 1) bQ=4 bZ=2 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=4 bZ=3 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=4 bZ=4 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=4 bZ=5 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=4 bZ=6 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=6 bZ=0 p=5  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=6 bZ=1 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=6 bZ=2 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=6 bZ=3 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=6 bZ=4 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=6 bZ=5 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=8 bZ=0 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=8 bZ=1 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=8 bZ=2 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=8 bZ=3 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=8 bZ=4 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=10 bZ=0 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=10 bZ=1 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=10 bZ=2 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=10 bZ=3 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=12 bZ=0 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=12 bZ=1 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=12 bZ=2 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=14 bZ=0 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=14 bZ=1 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 1) bQ=16 bZ=0 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=0 p=7  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=1 p=6  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=2 p=5  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=3 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=4 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=5 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=6 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=1 bZ=7 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=3 bZ=0 p=6  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 2) bQ=3 bZ=1 p=5  incidence+Q13: True  with marks: UNSAT
d=(1, 1, 2) bQ=3 bZ=2 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=3 bZ=3 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=3 bZ=4 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=3 bZ=5 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=3 bZ=6 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=5 bZ=0 p=5  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=5 bZ=1 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=5 bZ=2 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=5 bZ=3 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=5 bZ=4 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=5 bZ=5 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=7 bZ=0 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=7 bZ=1 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=7 bZ=2 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=7 bZ=3 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=7 bZ=4 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=9 bZ=0 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=9 bZ=1 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=9 bZ=2 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=9 bZ=3 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=11 bZ=0 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=11 bZ=1 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=11 bZ=2 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=13 bZ=0 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=13 bZ=1 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 1, 2) bQ=15 bZ=0 p=0  incidence+Q13: False  with marks: UNSAT
satisfiable configurations: 0
d=(1, 2, 2) bQ=2 bZ=0 p=6  incidence+Q13: True  with marks: UNSAT
d=(1, 2, 2) bQ=2 bZ=1 p=5  incidence+Q13: True  with marks: UNSAT
d=(1, 2, 2) bQ=2 bZ=2 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=2 bZ=3 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=2 bZ=4 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=2 bZ=5 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=2 bZ=6 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=4 bZ=0 p=5  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=4 bZ=1 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=4 bZ=2 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=4 bZ=3 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=4 bZ=4 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=4 bZ=5 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=6 bZ=0 p=4  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=6 bZ=1 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=6 bZ=2 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=6 bZ=3 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=6 bZ=4 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=8 bZ=0 p=3  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=8 bZ=1 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=8 bZ=2 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=8 bZ=3 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=10 bZ=0 p=2  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=10 bZ=1 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=10 bZ=2 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=12 bZ=0 p=1  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=12 bZ=1 p=0  incidence+Q13: False  with marks: UNSAT
d=(1, 2, 2) bQ=14 bZ=0 p=0  incidence+Q13: False  with marks: UNSAT
satisfiable configurations: 0
d=(2, 2, 2) bQ=1 bZ=0 p=6  incidence+Q13: True  with marks: UNSAT
d=(2, 2, 2) bQ=1 bZ=1 p=5  incidence+Q13: True  with marks: UNSAT
d=(2, 2, 2) bQ=1 bZ=2 p=4  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=1 bZ=3 p=3  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=1 bZ=4 p=2  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=1 bZ=5 p=1  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=1 bZ=6 p=0  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=3 bZ=0 p=5  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=3 bZ=1 p=4  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=3 bZ=2 p=3  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=3 bZ=3 p=2  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=3 bZ=4 p=1  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=3 bZ=5 p=0  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=5 bZ=0 p=4  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=5 bZ=1 p=3  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=5 bZ=2 p=2  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=5 bZ=3 p=1  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=5 bZ=4 p=0  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=7 bZ=0 p=3  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=7 bZ=1 p=2  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=7 bZ=2 p=1  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=7 bZ=3 p=0  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=9 bZ=0 p=2  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=9 bZ=1 p=1  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=9 bZ=2 p=0  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=11 bZ=0 p=1  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=11 bZ=1 p=0  incidence+Q13: False  with marks: UNSAT
d=(2, 2, 2) bQ=13 bZ=0 p=0  incidence+Q13: False  with marks: UNSAT
satisfiable configurations: 0
```

**Hergeleitet.** Rechnung B, abgearbeitete Lagen nach Anzahl q der Außenpunkte auf L′, Zahl u der Einerblöcke darunter und Art des Blockpunkts von L′ auf E (P: ein P_i mit d = 1; Q: ein Q-Punkt; Z: ein Z-Punkt; W: ein Einerblock auf E, der außer L′ genau eine Gerade trägt). Die Art „kein Punkt auf E“ kommt bei q = 5 nicht vor, weil L′ mindestens sechs Trägerblöcke braucht:

| q | u | E-Punkt auf L′ | Lagen | Ergebnis |
|---|---|---|---|---|
| 5 | 0 | P | 14 | unsat |
| 5 | 0 | Q | 17 | unsat |
| 5 | 0 | W | 13 | unsat |
| 5 | 0 | Z | 8 | unsat |
| 5 | 1 | P | 19 | unsat |
| 5 | 1 | Q | 22 | unsat |
| 5 | 1 | W | 17 | unsat |
| 5 | 1 | Z | 12 | unsat |
| 5 | 2 | P | 19 | unsat |
| 5 | 2 | Q | 25 | unsat |
| 5 | 2 | W | 22 | unsat |
| 5 | 2 | Z | 15 | unsat |
| 5 | 3 | P | 3 | unsat |

