Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung des kombinatorischen Kerns von A₁₀ (Z7, Lemma D, Z6)

**hergeleitet (Prosa)** — Gegenstand ist `erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md`, im Folgenden K. Ergebnis vorweg: Z7 trägt einschließlich der Normierung von τ. Das Z7-Peeling trägt als notwendiger Filter bei fester h-Klassenpartition. Eine Aussage in K §1.7 ist zu schwach formuliert und wird korrigiert: Schon bei höchstens zwei aktiven Stellen ist der verlangte zweidimensionale Relationsraum ausgeschlossen. Bei nicht festgelegten Klassen ist das Peeling in der Form von K kein gültiger Filter. Ich gebe zwei gültige Ersatzformen an. Mit beiden fallen die vier Blätter aus K §4 weiterhin vollständig weg, und zwar für jede zulässige Ergänzung ihrer Klassenpartition. Damit ist der Vorbehalt aus K §4.1 für diese vier Blätter ausgeräumt, für andere Blätter nicht. Lemma D, die Schranke c ≥ 14 − n, der Θ-Rangschritt in Z6, der Zusatz dim K₀ ≤ 1 und die Regeln K1 bis K4 tragen. Mein eigenes Skript bestätigt die vier Blätter gegen K1 bis K3 und m_β ≤ 13 und reproduziert die Peeling-Runden aus K Anhang C.

## 0. Lesestand und Grenzen

**übernommen (Quelle)** — Gelesen wurden nur die Dateien, die der Auftrag `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a10-kern.md` nennt, dazu der Auftrag selbst und `CLAUDE.md`:

- `erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md` (ganz), kurz K
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md` §6 und §7, kurz F
- `erkundung/char2-allgemein/chatgpt-a10-pilot.md` §1 und §3, kurz G
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` §2 und §3, kurz U
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4, kurz AF

**übernommen (Quelle)** — `CLAUDE.md` verlangt sonst zuerst `PROTOKOLL.md`, `STATUS.md` und `LOG.md`. Der Auftrag und die Anweisung von Justus beschränken die Lektüre auf die oben genannten Dateien. Ich bin dem gefolgt. Nicht geöffnet wurden `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `PROTOKOLL.md` und `versuche/`. Keine Subagenten, keine Fremdmodelle. Mir wurden keine Prüfurteile oder Zwischenstände aus dem Projektgedächtnis eingeblendet.

**übernommen (Quelle)** — Die Eingänge AF (10), (13), (19), (21), (26), (28), (29), U (7), (9), (13) bis (17), (19), (20), das Dreipunkt-Lemma (G §1, P1 bis P3), G1a, G1b, G2, G2a, G3 und die Θ-Basis mit Koszulrang neun werden als gegeben benutzt und nicht neu hergeleitet. Wo ein Urteil unten an einem dieser Eingänge hängt, steht das dabei.

**hergeleitet (Prosa)** — Rechnungen: zwei eigene Python-Skripte (Anhang A und B, nur Standardbibliothek, ganze Zahlen) und ein unveränderter Nachlauf von `pilot.cpp` und `double.cpp` aus K Anhang A und B (Anhang C). Jeder Rechenblock lief unter einer Minute. `verify.py` aus K wurde nicht benutzt; die Blattdaten habe ich aus der Tabelle in K §4 abgeschrieben.

## 1. Kontrollpunkt 1 — Z7 (K §1.7)

### 1.1 Gemeinsamer Relationsraum der Dimension mindestens zwei

**hergeleitet (Prosa)** — Sei R_pair = {μ ∈ F^Ω : Σ μ_ω(q_ω, p_ω) = 0}, dim R_pair = 11 − u_Ω. Nach U (7) ist Bv_ω = (0, q_ω, −p_ω). Für μ ∈ R_pair ist daher B(Σ μ_ω v_ω) = 0, also Σ μ_ω v_ω ∈ D = ker B. Die lineare Abbildung R_pair → D, μ ↦ Σ μ_ω v_ω, hat einen Kern W der Dimension mindestens 11 − u_Ω − dim D. Nach U (9) ist u_Ω + dim D = 9, also dim W ≥ 2. Umgekehrt liegt jedes μ mit Σ μ_ω v_ω = 0 in R_pair, weil B dann (0, Σμq, −Σμp) = 0 liefert. Also ist

\[
 W=\{\mu\in F^\Omega:\textstyle\sum_\omega\mu_\omega v_\omega=0\},\qquad 2\le\dim W=11-\operatorname{rk}(v_\omega)\le 2+\dim D,
\]

**hergeleitet (Prosa)** — wobei die obere Schranke aus V∞ = span{v_ω} + D und dim V∞ = 9 folgt. W ist ein einziger Raum für alle Punkte P zugleich. Das ist die Form, die das Peeling braucht: Jede Folgerung μ_ω = 0 gilt dann für alle μ ∈ W, und die Runden dürfen aufeinander aufbauen. **Urteil: trägt.**

### 1.2 pr_P v_ω = τ_{ω,P} pr_P z_ω, Normierung

**hergeleitet (Prosa)** — Nach U §2.2 ist v_ω = (A_i − a_{ω,i}I)z_ω / c_{ω,i} mit c_{ω,i} = b_{ω,i} − a_{ω,i}b_{ω,0} ≠ 0 für ein i. A_i wirkt auf X_P als Skalar P_i, also pr_P v_ω = ((P_i − a_i)/c_i)·pr_P z_ω. Für einen Punkt P des Trägers liegt P auf L_ω (Voraussetzung: Träger auf der Geraden, im Dreipunktfall nach G §1.1 immer). Schreibe P = (sa + tb)/(s + tb₀) mit a₀ = 1. Die Normierung P₀ = 1 ist genau dann möglich, wenn s + tb₀ ≠ 0. Dann

\[
 P_i-a_i=\frac{sa_i+tb_i-(s+tb_0)a_i}{s+tb_0}=\frac{t\,c_i}{s+tb_0},\qquad
 \tau_{\omega,P}=\frac{t}{s+tb_0}=\frac{1}{b_0-\beta},\quad \beta=-\frac st .
\]

**hergeleitet (Prosa)** — t ≠ 0, weil [a] nach FE kein Y-Punkt ist (G §1.2). Also ist τ ≠ 0 und endlich. Das stimmt mit F §7.2 überein. Außerhalb des Trägers sind beide Seiten null. **Urteil: trägt**, einschließlich der Normierung.

**hergeleitet (Prosa)** — Präzisierung: τ hängt nicht vom Index i ab. Unter der Voraussetzung „Träger auf der Geraden“ ist v_ω daher eindeutig bestimmt und nicht nur modulo D. Im Haushalt D = Fk ändert die Wahl von i den Raum W also nicht. K §1.7 sagt nur „bei Wahl eines Index i“; die Unabhängigkeit ist eine kleine Ergänzung, keine Korrektur.

### 1.3 Projektion auf gemeinsame Eigengruppen

**hergeleitet (Prosa)** — An einem regulären Zweierblock, an dem T_P, N_P nicht beide skalar sind, ist X_P = E₁ ⊕ E₂ mit den beiden gemeinsamen Eigengeraden (F §6.1). Die Projektion π_g auf E_g längs der anderen Geraden ist linear und darf auf die Vektorgleichung Σ μ_ω τ_{ω,P} pr_P z_ω = 0 angewendet werden. Für reine Stellen ist pr_P z_ω = g_ω(1,0)·ζ(P, h_ω) mit g_ω(1,0) ≠ 0 (G §1.2), und ζ(P, h_ω) liegt nach (P3) in der Eigengeraden seiner Gruppe. Die Gleichung zerfällt daher in je eine Gleichung pro Gruppe. Am Skalarblock und am Einerblock gibt es nur eine Gruppe. **Urteil: trägt.** Benutzt werden Regularität (d_P ≤ 2, Lift injektiv) und Reinheit; für unreine Stellen (Chart h) gilt nur die Vektorgleichung, wie K §2.2 richtig vermerkt.

## 2. Kontrollpunkt 2 — Z7-Peeling

### 2.1 Notwendigkeit bei fester Klassenpartition

**hergeleitet (Prosa)** — Sei A die Menge der noch aktiven Stellen; für ω ∉ A sei μ_ω = 0 für alle μ ∈ W schon gezeigt. Fixiere eine Gruppe g an P mit Dimension d_g und fasse ihre aktiven Stellen nach projektiver h-Klasse c zusammen. Mit ζ(P, h_ω) = λ_ω ζ_c lautet die Gruppengleichung

\[
 \sum_c\Big(\sum_{\omega\in g\cap c\cap A}\mu_\omega\,\tau_{\omega,P}\,g_\omega(1,0)\,\lambda_\omega\Big)\zeta_c=0 .
\]

**hergeleitet (Prosa)** — Sind höchstens d_g Klassen vertreten, so sind die ζ_c linear unabhängig: Für d_g = 1 ist es ein Vektor ungleich null. Für d_g = 2 geben zwei verschiedene projektive h zwei verschiedene projektive ζ, weil h ↦ ζ(P, h) auf ker κ(P) linear und injektiv ist (G2), und zwei verschiedene Geraden im zweidimensionalen X_P sind unabhängig. Dann verschwindet jeder Klammerausdruck. Hat eine Klasse genau eine aktive Stelle, folgt μ_ω = 0 für alle μ ∈ W, weil τ, g(1,0) und λ nicht null sind. Die Werte von τ gehen nicht ein. **Urteil zur Unabhängigkeit und zum Wegfall von Einzelstellen: trägt**, unter der Voraussetzung, dass die Klassenpartition die wirkliche ist.

**hergeleitet (Prosa)** — **Korrektur** zu K §1.7, Satz „Bleiben weniger als zwei Stellen aktiv, ist der erforderliche Relationsraum der Dimension ≥2 ausgeschlossen; selbst bei zwei aktiven Stellen muss die tatsächliche Relation noch geprüft werden.“ Jedes v_ω ist ungleich null, denn auf dem Träger ist pr_P v_ω = τ pr_P z_ω ≠ 0. Liegt W in den Koeffizienten von A, so ist dim W ≤ |A| − rk{v_ω : ω ∈ A} ≤ |A| − 1. Korrigierte Fassung: *Bleiben höchstens zwei Stellen aktiv, ist dim W ≥ 2 ausgeschlossen. Erst ab drei aktiven Stellen ist die Relation weiter zu prüfen.* Die Korrektur verschärft den Filter; die Aussagen über die vier Blätter (aktive Restmenge leer) ändern sich nicht.

### 2.2 Nicht festgelegte h-Klassen

**hergeleitet (Prosa)** — K behandelt jede nicht erzwungene Klassengleichheit als Ungleichheit (K §2.1 K3, K Anhang C). Für den Kern K(n) ist das zulässig, weil freiwillige Gleichheiten dort nur Paarungskapazität kosten. Für das Peeling ist es nicht zulässig. Eine freiwillige Gleichsetzung zweier ungepaarter Stellen wirkt in zwei Richtungen. Sie kann eine Einzelklasse zu einer Zweierklasse machen; dann fällt ein Abbau weg. Sie kann an einem Skalarblock drei Klassen zu zweien machen; dann kommt ein Abbau hinzu. Das Peeling ist in der Klassenpartition also nicht monoton. **Urteil: In der Form von K bleibt das Peeling ohne festgelegte Klassen nicht gültig.** K selbst schränkt die Aussage auf feste Klassen ein („wenn die h-Klassen feststehen“) und nennt die Lücke in §4.1 als offen. Die Aussage in K ist damit richtig eingegrenzt, aber für eine Suche über alle Blätter nicht verwendbar.

**hergeleitet (Prosa)** — Zwei gültige Ersatzformen:

1. **Ergänzung aufzählen.** Durchlaufe alle zulässigen Ergänzungen der erzwungenen Paarungen. Zulässig heißt: jede Stelle in höchstens einer Zweierklasse (K3), keine zwei Stellen derselben Rohgruppe, keine zwei Stellen, die an einem Nichtskalarblock in verschiedenen Gruppen stehen (verschiedene Eigengeraden), und jede Skalargruppe behält mindestens zwei Klassen (K2). Ein Blatt ist durch Z7 erst ausgeschlossen, wenn das Peeling für jede Ergänzung höchstens zwei aktive Stellen übrig lässt.
2. **Klassenfreies Peeling.** Regel (i): Hat eine Gruppe genau eine aktive Stelle, fällt sie weg. Regel (ii): Hat eine Gruppe der Dimension zwei genau zwei aktive Stellen, die in keiner Ergänzung dieselbe Klasse haben können, fallen beide weg. „Keine Ergänzung“ ist sicher, wenn eine der beiden schon mit einer dritten Stelle gepaart ist oder die Gleichsetzung nach (1) unzulässig ist. Beide Regeln gelten für jede Ergänzung, also ist das Verfahren klassenunabhängig und monoton. Es ist schwächer als (1).

### 2.3 Was für die vier Blätter in K §4 folgt

**hergeleitet (Prosa)** — Bei den vier Blättern ist außer den h-Klassen nichts frei. Weitere Gleichsetzungen globaler Steigungsnamen sind unmöglich: Bei n = 11, 12, 13 trägt jede Zeile alle drei Namen 0, 1, 2. Bei n = 14 kommt jedes der sechs Paare aus {21, 23, 28, 30} in einer Zeile gemeinsam vor (21/28, 21/23, 23/28 in w = 0; 28/30, 23/30 in w = 2; 21/30 in w = 4). Die lokalen Gruppen sind damit durch die Wurzelpaare festgelegt.

**hergeleitet (Prosa)** — Rechnung Anhang A: Die Zahl der zulässigen Ergänzungen der Klassenpartition ist 4, 4, 4 und 1 für n = 11, 12, 13, 14. Bei n = 11 bis 13 sind 0, 5, 10 ungepaart, zulässig sind keine Zusatzpaarung oder genau eines der Paare {0,5}, {0,10}, {5,10}. Bei n = 14 bleibt nur w = 4 ungepaart. Für **jede** Ergänzung ist die aktive Restmenge leer. Das klassenfreie Peeling (Anhang B) leert ebenfalls alle vier Blätter, mit denselben Runden wie K. Folgerungen:

- Die vier konkreten Inzidenz- und Steigungsdaten sind keine Blätter von K(n) mit Z7, gleichgültig welche freiwilligen h-Gleichheiten man hinzunimmt. Der Vorbehalt aus K §4.1 ist für diese vier Blätter ausgeräumt.
- Die Existenzaussage „K(n) hat für n = 11 bis 14 ein Blatt“ bleibt bestehen; Z7 gehört nicht zu K(n).
- Für einen Satz „K(n) mit Z7 ist leer“ sind die vier Blätter keine Gegenbeispiele. Ob er gilt, ist offen, weil nur diese vier Blätter geprüft sind.
- Keine Aussage über geometrische Realisierbarkeit. Für n = 13, 14 hängt schon K(n) an der Zusatzannahme K₀ = 0.

## 3. Kontrollpunkt 3 — Lemma D (K §3.1)

**hergeleitet (Prosa)** — Eingänge. G1b: Bei K₀ = 0 und Geraden außerhalb P_* liegt kein h ≠ 0 in den U-Räumen dreier verschiedener Rohgeraden. G3/Z2: Jeder reguläre Zweierpunkt auf L liegt im Träger jeder Stelle auf L, denn h ∈ ker κ(P) nach AF (28), und ζ(P, h) ∈ V_P = X_P. Eingang für Einerpunkte: Markieren zwei Stellen einer Doppelgeraden denselben Einerpunkt P, so sind ζ(P, h₁), ζ(P, h₂) proportional, also h₁ ∼ h₂ wegen der Injektivität des Lifts. Das widerspricht G2. Z6 begrenzt die Zahl der weiteren Stellen, die A_L treffen, auf drei. Alle Eingänge sind korrekt zitiert.

**hergeleitet (Prosa)** — Schritt „Vereinigung“: c gemeinsame Zweierpunkte, zweimal 3 − c verschiedene Einerpunkte, 6 − c Punkte, Blockdimension 2c + (6 − 2c) = 6. Trägt.

**hergeleitet (Prosa)** — Schritt „zwei Doppelgeraden mit gemeinsamem Punkt P“: P ist regulär, also ist ker κ(P) zweidimensional und enthält U_L und U_{L′}. Daher U_L = U_{L′}. Das gilt auch, wenn P ein Einerpunkt ist, den je eine Stelle von L und L′ markiert. K erfasst diesen Fall mit „12 − d_P ≥ 10“. Für jeden markierten Punkt Q der Vereinigung ist ker κ(Q) = U_L. Eine dritte Gruppe durch Q hätte h ∈ U_L = U_{L′}, also drei Geraden für ein h, entgegen G1b. Die sieben übrigen Stellen brauchen 21 Inzidenzen bei einer Außenkapazität von 2(7 + d_P) ≤ 18. Trägt.

**hergeleitet (Prosa)** — Schritt a ≤ 1: Die Vereinigungen sind disjunkt, also 6a ≤ 19. Eine einfache Gruppe trifft die Vereinigungen zusammen höchstens einmal: in derselben Vereinigung wegen Z4, in zwei verschiedenen wegen G1b. Bei a = 3: zehn äußere Inzidenzen gegen Kapazität 2. Bei a = 2: vierzehn äußere Inzidenzen gegen Kapazität genau 14. Also trifft jede der sieben einfachen Stellen eine Doppelvereinigung, Z6 erlaubt aber höchstens 3 + 3. Trägt.

**hergeleitet (Prosa)** — Schritt a = 1: Äußere Dimension 13, Kapazität 26, also 27 − k ≤ 26 und k ≥ 1; Z6 gibt k ≤ 3. Die Stellen benutzen 27 − 2k ≥ 21 verschiedene äußere Paare (verschieden nach Z4). Mit b = n − 6 + c äußeren Punkten folgt binom(b, 2) ≥ 21, also b ≥ 7. Bei b = 7 ist k = 3, alle 21 Paare sind belegt, und es gibt sechs äußere Zweierpunkte und genau einen Einerpunkt (7 Punkte, Dimension 13). An jedem äußeren Punkt liegen sechs belegte Paare. Eine Stelle trägt dort höchstens zwei bei, also braucht jeder Punkt mindestens drei Stellen. Das verletzt e ≤ 2 am Einerpunkt. Daher b ≥ 8, das heißt c ≥ 14 − n. **Die Schranke c ≥ 14 − n trägt.**

**hergeleitet (Prosa)** — Zusammen mit 6 − 2c ≤ n₁ = 2n − 19 und c ≤ 3 ergeben sich die zulässigen Werte c = 3 (n = 11), c ∈ {2, 3} (n = 12), c ∈ {1, 2, 3} (n = 13), c ∈ {0, …, 3} (n = 14) und keiner für n = 10. Das ist genau die Schleife in `double.cpp` und die Tabelle in K §3.3. **Urteil Lemma D: trägt**, im regulären Dreipunktchart mit K₀ = 0 und ohne Rohgerade durch P_*. Für n = 13, 14 ist K₀ = 0 eine Zusatzannahme, weil G1a dort nicht von selbst gilt; K sagt das in §1.5.

## 4. Kontrollpunkt 4 — Z6, Θ-Rangschritt bei proportionalen M_i (K §1.6)

**hergeleitet (Prosa)** — Lage: K₀ = 0, L außerhalb P_*, dim U_L = 2, f_h = L·Q_h für h ∈ U_L, Q_h(P_*) = 0, Q_h ≠ 0. Für weitere Geraden L_j außerhalb P_* mit h_j ∈ U_L und κ|_{L_j}·h_j = 0 gilt Q_{h_j} = L_j M_j mit M_j(P_*) = 0. Sind alle M_j proportional zu M und gibt es zwei weitere Geraden, so sind deren h₁, h₂ projektiv verschieden (G1b), also eine Basis von U_L. Es folgt Q_h = M·L_h mit L_{sh₁+th₂} = sL₁ + tL₂, linear und injektiv in h. Jede weitere Gerade erfüllt L_j | M·L_{h_j}. L_j = M ist unmöglich, weil M(P_*) = 0 und L_j(P_*) ≠ 0. Also L_j ∼ L_{h_j}. Alle weiteren Geraden laufen durch Q = L₁ ∩ L₂, und Q ≠ P_*.

**hergeleitet (Prosa)** — Θ-Rangschritt: Für h ∈ U_L ist f_h(Q) = L(Q)M(Q)L_h(Q) = 0, also U_L ⊆ ker κ(Q). Weil Q ≠ P_*, ist ein ℓ_i(Q) ≠ 0, und G_Q(h) = F_i(Q)·h/ℓ_i(Q) ist auf ker κ(Q) wohldefiniert. Auswerten der binären Identität AF (13) bei Q zeigt G_{L_j}(Q) = G_Q(h_j). Wählt man Q als ersten Basispunkt von L_j und R_j als zweiten, so ist nach Z1/G2 die Θ-Klasse bis auf einen Faktor ungleich null gleich [R_j ⊗ (Q ⊗ h_j, G_Q(h_j))]. Sie hängt linear von R_j mod Q und linear von h_j ab. Die Abbildung ψ: F³/FQ → {n : n·Q = 0}, v ↦ Q × v, ist ein Isomorphismus, und die Normale n(h) von L_h ist linear in h. Mit R_j ≡ ψ⁻¹(n(h_j)) mod Q ist die Θ-Klasse daher gleich Φ(h_j ⊗ h_j) für eine lineare Abbildung Φ: U_L ⊗ U_L → E/V. Die Tensoren h ⊗ h spannen in U_L ⊗ U_L nur den dreidimensionalen symmetrischen Teil. Wegen der Unabhängigkeit der Θ-Klassen gibt es höchstens drei weitere Stellen. Q braucht weder Y-Punkt noch regulär zu sein. **Urteil zum Θ-Rangschritt: trägt.**

**hergeleitet (Prosa)** — Folgerung „höchstens drei weitere Stellen“: Im Fall b liegt auf jeder weiteren Geraden genau eine Stelle, weil L_h injektiv ist und G2 zwei Stellen mit gleichem h auf einer Geraden verbietet. Im Fall a (zwei nicht proportionale M_i) habe ich die Rechnung G5b/G5c nachvollzogen: Der Z-Koeffizient von Q_h ist sX + tY, der Rest saX² + (sb + tc)XY + tdY² muss durch sX + tY teilbar sein, Einsetzen von X = t, Y = −s gibt st((a − c)t + (d − b)s). Das Polynom ist nicht null, sonst wäre L₁ = L₂. Also höchstens drei Geraden. Trägt eine weitere Gerade L_i zwei Stellen, so ist U_{L_i} = U_L (beide gleich ker κ des Schnittpunkts, bzw. beide h in U_L), und jede dritte Gerade mit h ∈ U_L widerspräche G1b. Das ergibt dann zwei Stellen. **Urteil zur Folgerung: trägt.** Auch die Erweiterung „Schnittpunkt nicht notwendig regulär, sobald h ∈ U_L anderweitig feststeht“ trägt, weil Regularität nur benutzt wird, um h ∈ U_L zu gewinnen. Nicht übertragbar auf Geraden durch P_* (K §1.6 und §6 sagen das).

## 5. Kontrollpunkt 5 — Zusatz zu (g): dim K₀ ≤ 1 (K §2.2)

**hergeleitet (Prosa)** — Im regulären Dreipunktbereich ist κ ≠ 0, denn es gibt Punkte mit κ(P) ≠ 0. Damit ist dim K₀ = 3 ausgeschlossen. Sei dim K₀ = 2. An jedem regulären Punkt P ist ker κ(P) zweidimensional und enthält K₀, also ker κ(P) = K₀. Jede Stelle hat drei reguläre markierte Punkte auf ihrer Geraden, und nach AF (28) ist h_ω ∈ ker κ(P) für jeden Punkt P der Geraden. Also h_ω ∈ K₀ für alle ω. Der Koszulanteil der Θ-Matrix hat die Zeilen n_ω ⊗ h_ω (AF §2.3). Sie liegen in F³ ⊗ K₀, einem sechsdimensionalen Raum. Rang höchstens sechs widerspricht dem Koszulrang neun. **Urteil: trägt.**

**hergeleitet (Prosa)** — Zweite Aussage: Für h₀ ∈ K₀ ist X₂(F₁·h₀) = X₁(F₂·h₀). Weil X₁, X₂ teilerfremd sind, gibt es eine globale Linearform G mit F_i·h₀ = ℓ_i·G. Dann liegt v ⊗ (v ⊗ h₀, G(v)) für jedes v ∈ F³ in V (Bedingung AF (21)), und durch Polarisation ist [w ⊗ φ(v)] alternierend auf ganz F³. Auf jeder Rohgeraden ist G_L = G|_L, denn die binäre Ergänzung ist eindeutig, sobald eine Einschränkung ℓ_i|_L nicht null ist (auch für Geraden durch P_*). Die Θ-Klassen aller Stellen mit h ∼ h₀ liegen daher im Bild einer linearen Abbildung aus Λ²F³, also Rang höchstens drei. **Urteil: trägt.** Wie K sagt, ersetzt das die Klassenregel nicht; im Chart (g) kann eine Klasse drei Stellen haben.

## 6. Kontrollpunkt 6 — Modelltreue von K(n) (K §2.1)

**hergeleitet (Prosa)** — K1. Untere Schranke d_P ≤ e_P: Nach AF (26) spannen die projizierten Ω-z den Block X_P, und reine Stellen liefern je einen Vektor. Obere Schranke e_P ≤ 2d_P: G2a, weil die markierenden h nach Injektivität des Lifts einen d_P-dimensionalen Raum H_P aufspannen und der Lift (F³/FP) ⊗ H_P Dimension 2d_P hat. |A_L ∩ A_M| ≤ 1: verschiedene Geraden schneiden sich in einem Punkt. Doppelgruppe mit gleichen Zweierpunkten und disjunkten Einerpunkten: §3 oben. Notwendig.

**hergeleitet (Prosa)** — Anmerkung zum Code: `validate` in `pilot.cpp` und `double.cpp` verlangt an jedem Punkt Σ |Gruppe| ≤ 4 über alle Gruppen, deren Vereinigung den Punkt enthält. An einem Einerpunkt einer Doppelvereinigung zählt das beide Stellen, obwohl nur eine ihn markiert. Das ist trotzdem notwendig: Beide Geraden laufen durch den Punkt, und Z1 begrenzt die Zahl der Stellen mit Geraden durch einen regulären Punkt auf vier. Die Regel ist also Z1, nicht K1, und nicht zu stark.

**hergeleitet (Prosa)** — K2. Einerpunkt: eine Richtung, ein Wurzelpaar, höchstens zwei Stellen. Zweierpunkt: entweder T_P, N_P skalar und alle Wurzelpaare gleich, oder zwei Eigengeraden mit verschiedenen Eigenwertpaaren (T, N) und damit verschiedenen ungeordneten Wurzelpaaren (Summe und Produkt bestimmen das Paar). Auf einer Eigengeraden ist h projektiv eindeutig, also höchstens zwei Stellen (K3). Eine Skalargruppe braucht mindestens zwei Klassen, weil die ζ den zweidimensionalen Block aufspannen. Die drei Werte einer Stelle sind verschieden, weil verschiedene Punkte einer Geraden verschiedene Parameter −s/t haben. Notwendig.

**hergeleitet (Prosa)** — K3. Höchstens zwei Stellen je Klasse: G1b und G2, beide mit K₀ = 0 und ohne Gerade durch P_*. Jede Stelle in höchstens einer erzwungenen Paarung: Eine zweite Paarung gäbe drei Stellen einer Klasse oder zwei Stellen mit zwei gemeinsamen Punkten, also dieselbe Gerade. Notwendig.

**hergeleitet (Prosa)** — K4. Alle vier Implikationen folgen aus U_L = ker κ(P) an regulären Punkten von L, aus G1b und aus Z6. Die Regel „keine dritte Doppelgruppe trifft eine Gruppe einer erzwungenen Paarung“ gilt sogar dann, wenn der Treffpunkt nur von der Partnerstelle in einer Doppelgruppe markiert wird: h ∈ ker κ(P) gilt für jeden Punkt P der Geraden, markiert oder nicht. Notwendig.

**hergeleitet (Prosa)** — K5 ist abgeleitet. Die Übersetzung m_β = Σ dim g über die Gruppen mit β ∈ R_g ist richtig: Auf X_P ⊕ X_P hat die Begleitmatrix an einem Skalarblock die beiden Wurzeln je mit Vielfachheit zwei, an einem Nichtskalarblock trägt jede Eigengerade ihre beiden Wurzeln je einfach bei (AF (22), (23), U §2.4).

**hergeleitet (Prosa)** — Die Lockerungen von K(n) sind ausdrücklich: unmarkierte Einerpunkte auf Rohgeraden, unabhängige Steigungsnamen der beiden Stellen einer Doppelgeraden (sie haben verschiedene Rahmen), keine U-Ebenen-Geometrie, keine Realisierbarkeit. Lockerungen schwächen nur Ausschlüsse ab, die durch Leere entstehen, und machen sie nicht ungültig. **Urteil: trägt.** Ich habe keine Regel gefunden, die stärker als ihre Eingänge ist. Die Leere für n = 10 und die Doppelgeraden-Ausschlüsse hängen zusätzlich an der Vollständigkeit der Programme in K Anhang A, B und D. Die habe ich nicht Zeile für Zeile gelesen; der Nachlauf in Anhang C reproduziert die Ausgaben von `pilot.cpp` und `double.cpp`.

## 7. Kontrollpunkt 7 — eigene Nachprüfung der vier Blätter (K §4)

**hergeleitet (Prosa)** — Skript Anhang A, Daten aus der Tabelle in K §4 abgeschrieben, Nummerierung wie dort. Geprüft: elf Zeilen, n Punkte, n₁ = 2n − 19 Einerpunkte, Dimensionssumme 19, Inzidenzsumme 33; je Zeile drei verschiedene Punkte und drei verschiedene Steigungsnamen; zwei Zeilen teilen höchstens einen Punkt (alle Gruppen einfach); K1 an jedem Punkt; K2 an jedem Punkt, mit Gruppen aus den Wurzelpaaren; K3: erzwungene Paarungen disjunkt und höchstens fünf; jede Skalargruppe mit mindestens zwei Klassen; m_β ≤ 13 und Σ m_β = 38; 14 ≤ 2S + Zahl der Paarungen.

**hergeleitet (Prosa)** — Ergebnis: Alle vier Blätter bestehen K1 bis K3 und m_β ≤ 13. Die Paarungen, die Zahl der Skalarblöcke (7, 7, 6, 5) und die Multiplizitäten (13, 13, 12 bzw. 8, 13, 8, 9 für 21, 23, 28, 30) stimmen mit K §4 überein. Bei n = 11 ist P = 3 der einzige Nichtskalarblock, mit Gruppen {2, 6} (R = {0, 2}) und {10} (R = {1, 2}); bei n = 12, 13, 14 sind alle Zweierblöcke skalar. Das Peeling mit den erzwungenen Klassen ergibt genau die Runden aus K §4.1 und Anhang C. Dazu die Ergebnisse aus §2.3: Restmenge leer für jede zulässige Klassenergänzung und auch beim klassenfreien Peeling. **Urteil: trägt.**

**hergeleitet (Prosa)** — Zusatz, nicht verlangt: das exakte Spektralbudget U (13), (15), (17) auf den Multiplizitäten der Blätter. Bei n = 11, 12, 13 (m = 13, 13, 12) passen beide Haushalte: u_Ω = 9 mit δ = (4, 4, 3), ε = (1, 1, 3) und u_Ω = 8 mit δ = (4, 4, 4), ε = (1, 1, 0). Bei n = 14 (m = 8, 13, 8, 9) ist Σ δ ≤ 2 + 4 + 2 + 3 = 11 wegen m ≥ 3δ, also nur u_Ω = 9 möglich (δ = (2, 4, 2, 3), ε = (2, 1, 2, 0)). Das n = 14-Blatt fällt im Haushalt (8, 1) schon durch U (13). Die Schranke U (16) ist ohne Geometrie nicht prüfbar.

## 8. Offene Punkte

**offen** — Ob K(n) mit Z7 für n = 11 bis 14 leer ist, bleibt offen. Für eine solche Suche ist das Peeling in einer der Formen aus §2.2 zu verwenden, mit der Korrektur „höchstens zwei aktive Stellen genügen zum Ausschluss“.

**offen** — Die drei n = 13-Doppelgeraden-Teilfälle am Zeitlimit bleiben offen (auch im Nachlauf, Anhang C).

**offen** — `double.cpp` und `n14.cpp` habe ich nicht Zeile für Zeile auf Vollständigkeit gelesen; `n14.cpp` lief nicht.

**offen** — Die Eingänge aus AF und U sind übernommen, nicht nachgeprüft (§0).

## 9. Bilanz

| Kontrollpunkt | Urteil | betroffene Folgerungen |
|---|---|---|
| 1 — Z7: Relationsraum, τ, Projektion auf Eigengruppen | trägt; Präzisierung: v_ω hängt nicht von der Indexwahl ab | K §1.7, Z7-Zeile in K §2.2 |
| 2 — Z7-Peeling | trägt mit Korrektur. (a) Unabhängigkeit und Wegfall von Einzelstellen tragen bei fester Klassenpartition. Korrigierte Fassung: Höchstens zwei aktive Stellen schließen dim W ≥ 2 schon aus, weil dim W ≤ \|A\| − 1. (b) Bei nicht festgelegten Klassen in der Form von K nicht gültig; Ersatz: alle zulässigen Ergänzungen durchlaufen oder klassenfreies Peeling (§2.2). (c) Die vier Blätter fallen für jede zulässige Klassenergänzung weg. | K §1.7, §4.1, §5, §7, Schlussformulierung; Vorbehalt aus K §4.1 für die vier Blätter erledigt, nicht allgemein |
| 3 — Lemma D mit G1b, G3/Z2, Z6; c ≥ 14 − n | trägt (unter K₀ = 0, ohne Gerade durch P_*; für n = 13, 14 Zusatzannahme) | K §3.1, §3.3 (c-Bereiche), §2.1 Endlicher Satz für n = 10 |
| 4 — Z6: Θ-Rangschritt am gemeinsamen Punkt Q, höchstens drei weitere Stellen | trägt | K §1.6, K4, Lemma D (k ≤ 3, Fall a = 2) |
| 5 — dim K₀ ≤ 1 im regulären Dreipunktbereich | trägt | K §2.2, Chart (g) |
| 6 — Modelltreue von K1 bis K4 | trägt; die Punktregel Σ \|Gruppe\| ≤ 4 im Code ist Z1 und notwendig | Leere für n = 10, Doppelgeraden-Ausschlüsse (zusätzlich an der Vollständigkeit der Programme) |
| 7 — eigene Nachprüfung der vier Blätter | trägt; Zusatz: n = 14-Blatt nur im Haushalt (9, 0) mit U (13) verträglich | K §4, §4.1, Tabelle K §7 |

## Anhang A — Rechenblock 1: Prüfung der vier Blätter und Peeling über alle Klassenergänzungen

**hergeleitet (Prosa)** — Python 3, nur Standardbibliothek. Aufruf `python3 -I leafcheck.py`, Laufzeit unter einer Sekunde.

```python
# Independent check of the four leaves of chatgpt-a10-dreipunkt-kern.md, section 4.
# Data transcribed by hand from the table in section 4 (not from verify.py).
# Standard library only. Checks K1-K3, m_beta <= 13 and Z7 peeling,
# then repeats the peeling for every admissible extension of the h-class partition.
from itertools import combinations
from collections import defaultdict

TABLE = {
 11: ("0:0,4:1,7:2|0:0,5:1,8:2|0:0,3:1,9:2|0:0,6:1,10:2|1:0,4:1,8:2|1:0,5:1,9:2|"
      "1:0,3:1,10:2|1:0,6:1,7:2|2:0,4:1,9:2|2:0,5:1,10:2|3:0,5:1,7:2", {2,6,8}),
 12: ("0:0,4:1,8:2|0:0,5:1,9:2|0:0,6:1,10:2|0:0,7:1,11:2|1:0,4:1,9:2|1:0,5:1,10:2|"
      "1:0,6:1,11:2|1:0,7:1,8:2|2:0,4:1,10:2|2:0,5:1,11:2|3:0,4:1,11:2", {2,3,6,7,9}),
 13: ("0:0,4:1,8:2|0:0,5:1,9:2|0:0,6:1,10:2|0:0,7:1,11:2|1:0,4:1,9:2|1:0,5:1,10:2|"
      "1:0,6:1,11:2|1:0,7:1,12:2|2:0,4:1,10:2|2:0,5:1,11:2|3:0,4:1,11:2", {2,3,6,7,8,9,12}),
 14: ("0:21,2:28,5:23|1:21,2:28,6:23|0:30,3:28,7:23|1:30,3:28,8:23|2:30,3:21,10:23|"
      "0:21,4:28,6:23|1:21,4:28,5:23|3:21,4:30,9:23|0:30,11:28,8:23|1:30,12:28,7:23|"
      "2:30,13:21,9:23", set(range(5,14))),
}

def parse(s):
    return [[tuple(map(int, x.split(':'))) for x in row.split(',')] for row in s.split('|')]

def local_structure(rows, ones):
    """Return dict P -> (d, groups) with groups = list of (rootpair, stellen); raise on K1/K2 failure."""
    at = defaultdict(list)
    for w, row in enumerate(rows):
        for p, b in row:
            root = frozenset(c for q, c in row if q != p)
            at[p].append((w, root))
    loc = {}
    for p in sorted(at):
        d = 1 if p in ones else 2
        e = len(at[p])
        assert d <= e <= 2 * d, ("K1 degree", p, e)
        roots = defaultdict(list)
        for w, r in at[p]:
            roots[r].append(w)
        if len(roots) == 1:
            (r, ws), = roots.items()
            groups = [(r, tuple(ws), d)]          # Einerpunkt or scalar Zweierpunkt
        else:
            assert d == 2 and len(roots) == 2, ("K2 local cases", p, dict(roots))
            groups = [(r, tuple(ws), 1) for r, ws in roots.items()]
            for r, ws, _ in groups:
                assert len(ws) <= 2, ("K2 group size", p)
        loc[p] = (d, groups)
    return loc

def forced_pairs(loc):
    pairs = []
    for d, groups in loc.values():
        for r, ws, dg in groups:
            if dg == 1 and len(ws) == 2:
                pairs.append(tuple(sorted(ws)))
    return pairs

def classes_from(pairs):
    h = list(range(11))
    for a, b in pairs:
        h[b] = h[a]
    return h

def scalar_ok(loc, h):
    # every group of dimension 2 needs at least two distinct h classes
    return all(len({h[w] for w in ws}) >= 2 for d, gs in loc.values() for r, ws, dg in gs if dg == 2)

def peel(loc, h):
    active = set(range(11)); rounds = []
    while True:
        kill = set()
        for d, groups in loc.values():
            for r, ws, dg in groups:
                byc = defaultdict(list)
                for w in ws:
                    if w in active:
                        byc[h[w]].append(w)
                if len(byc) <= dg:            # directions of the active classes independent
                    for c, mem in byc.items():
                        if len(mem) == 1:
                            kill.add(mem[0])
        if not kill:
            return rounds, active
        rounds.append(sorted(kill)); active -= kill

def admissible_merge(loc, a, b):
    # a,b both unpaired; may they share an h class?
    for d, groups in loc.values():
        ga = [i for i, (r, ws, dg) in enumerate(groups) if a in ws]
        gb = [i for i, (r, ws, dg) in enumerate(groups) if b in ws]
        if ga and gb:
            if d == 1:
                return False          # would already be a forced pair
            if ga != gb:
                return False          # different eigenlines -> different h
            if groups[ga[0]][2] == 1:
                return False          # same 1-dim group -> already forced
    return True

def matchings(items, allowed):
    if not items:
        yield []; return
    a, rest = items[0], items[1:]
    yield from ([m for m in matchings(rest, allowed)])          # a stays single
    for b in rest:
        if allowed(a, b):
            r2 = [x for x in rest if x != b]
            for m in matchings(r2, allowed):
                yield [(a, b)] + m

for n, (s, ones) in TABLE.items():
    rows = parse(s)
    pts = sorted({p for row in rows for p, b in row})
    assert len(rows) == 11 and pts == list(range(n)) and len(ones) == 2 * n - 19
    assert all(len({p for p, b in r}) == 3 and len({b for p, b in r}) == 3 for r in rows)
    assert all(len({p for p, b in r} & {p for p, b in t}) <= 1 for r, t in combinations(rows, 2))
    assert sum(1 if p in ones else 2 for p in pts) == 19 and sum(len(r) for r in rows) == 33
    loc = local_structure(rows, ones)
    pairs = forced_pairs(loc)
    used = [w for pr in pairs for w in pr]
    assert len(used) == len(set(used)) and len(pairs) <= 5, "K3 matching"
    h = classes_from(pairs)
    assert scalar_ok(loc, h), "K2 scalar group with one class"
    S = sum(1 for d, gs in loc.values() if d == 2 and len(gs) == 1)
    mult = defaultdict(int)
    for d, gs in loc.values():
        for r, ws, dg in gs:
            for b in r:
                mult[b] += dg
    assert sum(mult.values()) == 38 and max(mult.values()) <= 13
    excess = 33 - 19
    print(f"n={n}: K1,K2,K3 ok; S={S}; forced pairs={sorted(pairs)}; "
          f"m_beta={dict(sorted(mult.items()))}; 14<=2S+pairs: {excess <= 2*S + len(pairs)}")
    for p, (d, gs) in loc.items():
        print(f"   P={p} d={d} " + "; ".join(f"R={sorted(r)} W={list(ws)} dim={dg}" for r, ws, dg in gs))
    rounds, act = peel(loc, h)
    print(f"   peeling (forced classes only): rounds={rounds} remaining={sorted(act)}")
    single = sorted(set(range(11)) - set(used))
    allowed = lambda a, b: admissible_merge(loc, a, b)
    total = surv = 0
    for extra in matchings(single, allowed):
        hh = classes_from(pairs + extra)
        if not scalar_ok(loc, hh):
            continue
        total += 1
        rounds, act = peel(loc, hh)
        tag = "SURVIVES (|A|>=3)" if len(act) >= 3 else "excluded"
        if len(act) >= 3:
            surv += 1
        print(f"   extra merges {extra}: rounds={rounds} remaining={sorted(act)} -> {tag}")
    print(f"   admissible class partitions: {total}, surviving peeling: {surv}")
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe.

```text
n=11: K1,K2,K3 ok; S=7; forced pairs=[(1, 4), (2, 6), (3, 7), (8, 9)]; m_beta={0: 13, 1: 13, 2: 12}; 14<=2S+pairs: True
   P=0 d=2 R=[1, 2] W=[0, 1, 2, 3] dim=2
   P=1 d=2 R=[1, 2] W=[4, 5, 6, 7] dim=2
   P=2 d=1 R=[1, 2] W=[8, 9] dim=1
   P=3 d=2 R=[0, 2] W=[2, 6] dim=1; R=[1, 2] W=[10] dim=1
   P=4 d=2 R=[0, 2] W=[0, 4, 8] dim=2
   P=5 d=2 R=[0, 2] W=[1, 5, 9, 10] dim=2
   P=6 d=1 R=[0, 2] W=[3, 7] dim=1
   P=7 d=2 R=[0, 1] W=[0, 7, 10] dim=2
   P=8 d=1 R=[0, 1] W=[1, 4] dim=1
   P=9 d=2 R=[0, 1] W=[2, 5, 8] dim=2
   P=10 d=2 R=[0, 1] W=[3, 6, 9] dim=2
   peeling (forced classes only): rounds=[[10], [0, 7], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[]
   extra merges []: rounds=[[10], [0, 7], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(5, 10)]: rounds=[[10], [0, 7], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(0, 5)]: rounds=[[10], [0, 7], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(0, 10)]: rounds=[[7, 10], [0, 3], [1, 2, 4, 6, 8, 9], [5]] remaining=[] -> excluded
   admissible class partitions: 4, surviving peeling: 0
n=12: K1,K2,K3 ok; S=7; forced pairs=[(1, 4), (2, 6), (3, 7), (8, 9)]; m_beta={0: 13, 1: 13, 2: 12}; 14<=2S+pairs: True
   P=0 d=2 R=[1, 2] W=[0, 1, 2, 3] dim=2
   P=1 d=2 R=[1, 2] W=[4, 5, 6, 7] dim=2
   P=2 d=1 R=[1, 2] W=[8, 9] dim=1
   P=3 d=1 R=[1, 2] W=[10] dim=1
   P=4 d=2 R=[0, 2] W=[0, 4, 8, 10] dim=2
   P=5 d=2 R=[0, 2] W=[1, 5, 9] dim=2
   P=6 d=1 R=[0, 2] W=[2, 6] dim=1
   P=7 d=1 R=[0, 2] W=[3, 7] dim=1
   P=8 d=2 R=[0, 1] W=[0, 7] dim=2
   P=9 d=1 R=[0, 1] W=[1, 4] dim=1
   P=10 d=2 R=[0, 1] W=[2, 5, 8] dim=2
   P=11 d=2 R=[0, 1] W=[3, 6, 9, 10] dim=2
   peeling (forced classes only): rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[]
   extra merges []: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(5, 10)]: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(0, 5)]: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(0, 10)]: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   admissible class partitions: 4, surviving peeling: 0
n=13: K1,K2,K3 ok; S=6; forced pairs=[(1, 4), (2, 6), (3, 7), (8, 9)]; m_beta={0: 13, 1: 13, 2: 12}; 14<=2S+pairs: True
   P=0 d=2 R=[1, 2] W=[0, 1, 2, 3] dim=2
   P=1 d=2 R=[1, 2] W=[4, 5, 6, 7] dim=2
   P=2 d=1 R=[1, 2] W=[8, 9] dim=1
   P=3 d=1 R=[1, 2] W=[10] dim=1
   P=4 d=2 R=[0, 2] W=[0, 4, 8, 10] dim=2
   P=5 d=2 R=[0, 2] W=[1, 5, 9] dim=2
   P=6 d=1 R=[0, 2] W=[2, 6] dim=1
   P=7 d=1 R=[0, 2] W=[3, 7] dim=1
   P=8 d=1 R=[0, 1] W=[0] dim=1
   P=9 d=1 R=[0, 1] W=[1, 4] dim=1
   P=10 d=2 R=[0, 1] W=[2, 5, 8] dim=2
   P=11 d=2 R=[0, 1] W=[3, 6, 9, 10] dim=2
   P=12 d=1 R=[0, 1] W=[7] dim=1
   peeling (forced classes only): rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[]
   extra merges []: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(5, 10)]: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(0, 5)]: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   extra merges [(0, 10)]: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[] -> excluded
   admissible class partitions: 4, surviving peeling: 0
n=14: K1,K2,K3 ok; S=5; forced pairs=[(0, 6), (1, 5), (2, 9), (3, 8), (7, 10)]; m_beta={21: 8, 23: 13, 28: 8, 30: 9}; 14<=2S+pairs: True
   P=0 d=2 R=[23, 28] W=[0, 2, 5, 8] dim=2
   P=1 d=2 R=[23, 28] W=[1, 3, 6, 9] dim=2
   P=2 d=2 R=[21, 23] W=[0, 1, 4, 10] dim=2
   P=3 d=2 R=[23, 30] W=[2, 3, 4, 7] dim=2
   P=4 d=2 R=[21, 23] W=[5, 6, 7] dim=2
   P=5 d=1 R=[21, 28] W=[0, 6] dim=1
   P=6 d=1 R=[21, 28] W=[1, 5] dim=1
   P=7 d=1 R=[28, 30] W=[2, 9] dim=1
   P=8 d=1 R=[28, 30] W=[3, 8] dim=1
   P=9 d=1 R=[21, 30] W=[7, 10] dim=1
   P=10 d=1 R=[21, 30] W=[4] dim=1
   P=11 d=1 R=[23, 30] W=[8] dim=1
   P=12 d=1 R=[23, 30] W=[9] dim=1
   P=13 d=1 R=[23, 30] W=[10] dim=1
   peeling (forced classes only): rounds=[[4, 8, 9, 10], [0, 1, 2, 3, 7], [5, 6]] remaining=[]
   extra merges []: rounds=[[4, 8, 9, 10], [0, 1, 2, 3, 7], [5, 6]] remaining=[] -> excluded
   admissible class partitions: 1, surviving peeling: 0
```

**hergeleitet (Prosa)** — Lesehilfe: `W=` ist hier die Liste der Stellen einer Gruppe, nicht der Relationsraum. „SURVIVES“ würde mindestens drei aktive Stellen bedeuten (Korrektur §2.1); es kommt nicht vor.

## Anhang B — Rechenblock 2: klassenfreies Peeling

**hergeleitet (Prosa)** — Benutzt die Funktionen aus Anhang A. Aufruf `python3 -I peel_classfree.py leafcheck.py`, Laufzeit unter einer Sekunde. Regel (ii) ist konservativ: Sie behandelt zwei ungepaarte Stellen als möglicherweise gleich, sobald `admissible_merge` es erlaubt, auch wenn K2 die Gleichsetzung an einem Skalarblock mit nur diesen zwei Stellen verböte.

```python
# Class-independent variant of the Z7 peeling (valid for every admissible completion of the
# h-class partition). Reuses the parsing and local structure of leafcheck.py.
import importlib.util, sys, io, contextlib
spec = importlib.util.spec_from_file_location("lc", sys.argv[1])
lc = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(lc)

def peel_free(loc, pairs):
    mate = {}
    for a, b in pairs:
        mate[a] = b; mate[b] = a
    def surely_distinct(a, b):
        if mate.get(a) == b: return False
        if a in mate or b in mate: return True      # one class already full
        return not lc.admissible_merge(loc, a, b)
    active = set(range(11)); rounds = []
    while True:
        kill = set()
        for d, groups in loc.values():
            for r, ws, dg in groups:
                z = [w for w in ws if w in active]
                if len(z) == 1:
                    kill.add(z[0])                   # single vector, any classes
                elif dg == 2 and len(z) == 2 and surely_distinct(*z):
                    kill.update(z)                   # two independent directions
        if not kill:
            return rounds, active
        rounds.append(sorted(kill)); active -= kill

for n, (s, ones) in lc.TABLE.items():
    loc = lc.local_structure(lc.parse(s), ones)
    rounds, act = peel_free(loc, lc.forced_pairs(loc))
    print(f"n={n} class-free peeling: rounds={rounds} remaining={sorted(act)}")
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe.

```text
n=11 class-free peeling: rounds=[[10], [0, 7], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[]
n=12 class-free peeling: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[]
n=13 class-free peeling: rounds=[[0, 7, 10], [3, 4, 8], [1, 2, 5, 6, 9]] remaining=[]
n=14 class-free peeling: rounds=[[4, 8, 9, 10], [0, 1, 2, 3, 7], [5, 6]] remaining=[]
```

## Anhang C — Rechenblock 3: Nachlauf von `pilot.cpp` und `double.cpp` aus K

**hergeleitet (Prosa)** — Die beiden ersten C++-Blöcke aus K wurden unverändert aus der Datei extrahiert und mit g++ 13.3.0 übersetzt: `g++ -O3 -std=c++17 pilot.cpp -o pilot`, ebenso `double.cpp`; Aufrufe `./pilot`, `./double 11`, `./double 12`, `./double 13`. Das ist keine unabhängige Rechnung, nur eine Kontrolle der abgedruckten Ausgaben. Alle Zeilen stimmen zeichengleich mit K überein, außer den Zählern `outside`, `assembled` und `local_nodes` in den drei Zeilen mit `TIME LIMIT`; diese hängen von der Rechnergeschwindigkeit ab. Die Zeitlimit-Fälle bleiben Zeitlimit-Fälle.

```text
s=1 labeled=24360 reps=5 nodes=28840 leaves=0
s=2 labeled=78240 reps=93 nodes=93029 leaves=0

real	0m0.421s
user	0m0.410s
sys	0m0.008s
n=11 c=3 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=11 c=3 k=2 pair_reps=11 visited=11 outside=0 assembled=0 local_nodes=0 result=empty
n=11 c=3 k=3 pair_reps=39 visited=39 outside=304 assembled=3744 local_nodes=1551120 result=empty
n=12 c=2 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=12 c=2 k=2 pair_reps=11 visited=11 outside=0 assembled=0 local_nodes=0 result=empty
n=12 c=2 k=3 pair_reps=39 visited=39 outside=304 assembled=9216 local_nodes=2245024 result=empty
n=12 c=3 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=12 c=3 k=2 pair_reps=12 visited=12 outside=6648 assembled=53136 local_nodes=368784 result=empty
n=12 c=3 k=3 pair_reps=46 visited=46 outside=84538 assembled=966348 local_nodes=3035292 result=empty
n=13 c=1 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=13 c=1 k=2 pair_reps=11 visited=11 outside=0 assembled=0 local_nodes=0 result=empty
n=13 c=1 k=3 pair_reps=39 visited=39 outside=304 assembled=19520 local_nodes=2427456 result=empty
n=13 c=2 k=1 pair_reps=3 visited=3 outside=0 assembled=0 local_nodes=0 result=empty
n=13 c=2 k=2 pair_reps=12 visited=12 outside=6648 assembled=88608 local_nodes=1351104 result=empty
n=13 c=2 k=3 pair_reps=46 visited=5 outside=55914 assembled=1476096 local_nodes=25389956 result=TIME LIMIT
n=13 c=3 k=1 pair_reps=3 visited=3 outside=36360 assembled=109080 local_nodes=734184 result=empty
n=13 c=3 k=2 pair_reps=11 visited=3 outside=567295 assembled=3772928 local_nodes=15674672 result=TIME LIMIT
n=13 c=3 k=3 pair_reps=40 visited=2 outside=666283 assembled=3997696 local_nodes=14394424 result=TIME LIMIT
```
