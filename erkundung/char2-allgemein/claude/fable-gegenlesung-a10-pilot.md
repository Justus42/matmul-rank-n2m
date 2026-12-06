Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung zu ChatGPTs Pilot-Ausschluss für A₁₀ bei 2 ≠ 0 und Plan der Überdeckung

**hergeleitet (Prosa)** — Ergebnis vorweg: Die sechs Kontrollpunkte zum Gegenstand tragen. Das Dreipunkt-Lemma in ChatGPTs Fassung, die Filter G1 bis G6 und die lokale Fallunterscheidung habe ich von Hand nachgerechnet. Die beiden C++-Programme laufen und geben die abgedruckte Ausgabe zeichengleich aus. Ein eigener Nachbau der Enumeration kommt auf dieselben Zahlen. Unter den übernommenen Eingängen aus AF und U ist der reguläre Dreipunkt-Pilot-Chart leer. Ich habe keine Stelle gefunden, an der ein Ergebnis zu ändern wäre.

**hergeleitet (Prosa)** — Vier Befunde aus dieser Gegenlesung:

1. Die Leere der Enumeration hängt an einer einzigen Folge von G1b und G2: Jede Ω-Stelle gehört zu höchstens einer h-Paarung. Die Schranken G7 und „höchstens fünf h-Paarungen“ folgen daraus und greifen in meinem Nachbau nie. Darf eine Stelle dagegen mehrfach gepaart werden, so haben 8 der 98 Typen ein Blatt (§6.4).
2. Der Schritt G6 hat keinen Spielraum. G5 liefert k ≤ 3, die Paarzählung braucht k ≥ 3. Die Konikrechnung G5c habe ich deshalb auf einem zweiten Weg und per Rechner kontrolliert; für G5b gibt es eine kürzere Begründung (§5).
3. Für die Überdeckung zerfallen die Filter in zwei Sorten. G1b, der Θ-Lift und G5 sind Aussagen über κ und die Ω-Geraden allein und gelten in jedem Chart mit unabhängigen κ-Komponenten (Z1, Z6). G2a und die Steigungssuche hängen daran, dass der Blockanteil jeder Stelle ein Vielfaches von P⊗φ_ω(P) ist. Das gilt bei vier Trägerpunkten weiterhin (Z3), die Wurzelpaare sind dann aber nicht mehr starr.
4. Der Pilot ist eine Zelle von vielen. Im Bereich der regulären Charts mit reinen Stellen bleiben nach einem Überschussbudget (Z5) höchstens 14 Y-Punkte und knapp sechzig Zahlentypen. Für Sonderpunkte, Geraden durch P_* und s_ω ≠ 0 fehlt je ein eigenes Argument (§7).

| Kontrollpunkt | Urteil | Anmerkung |
|---|---|---|
| 1: Dreipunkt-Lemma (§1) | trägt | Vorzeichen −s/t stimmt; die Kollinearität braucht D nicht, also s_ω = 0 bei jedem Dreipunktträger. |
| 2: G1 (§3.1) | trägt | G1a heißt: die drei Komponenten von κ sind linear unabhängig. Benutzt neun volle Zweierblöcke. |
| 3: G2 (§3.2) | trägt | Der Lift ist an jedem Punkt ≠ P_* wohldefiniert und sogar injektiv; dim H_P = d_P braucht das Dreipunkt-Lemma. |
| 4: G3, G4 (§3.3, §3.4) | trägt | Alle Zählungen nachgerechnet. |
| 5: G5, G6 (§3.5, §3.6) | trägt | G5c auf zwei Wegen und per Rechner; G5b auch elementar; G6 ohne Spielraum. |
| 6: Enumeration (§3.7 bis §3.9) | trägt | Lokale Fälle und Zuordnungen vollständig; Programme laufen, Ausgabe zeichengleich; eigener Nachbau stimmt überein. |
| 7: Überdeckung | Liste in §7.3 | Sieben Zusätze Z1 bis Z7, alle ohne Gegenlesung. |

## 0. Lesestand und Grenzen

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, Stand `bc768b781ce5fceb73e7323e5d5e54d26a5a273e`. Gelesen nach Auftrag `erkundung/char2-allgemein/claude/auftrag-fable-gegenlesung-a10-pilot.md`:

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-a10-pilot.md`, ganz (der Gegenstand, kurz G; Blob `1cbdac436640e3d7774b11820c6b32db86b1cf14`). Nummern wie (P3), G1a, (G5c) meinen diese Datei.
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md` (kurz F), Text ganz, von den Anhängen nur die Prosa
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md`, ganz (kurz U)
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4 und §8 (kurz AF)

**offen** — Nicht geöffnet: die gesperrten Dateien, `versuche/` und alle weiteren Teile von AF. Deshalb weiß ich nicht, ob die Zusätze Z1 bis Z7 einen in `versuche/` abgelegten Ansatz berühren. AF §4.3 nennt die Primitivität von κ als Bedingung; ihre Herleitung steht außerhalb der gelesenen Abschnitte. Von G gehören §2, §4, §5 und Anhang C nicht zu den Kontrollpunkten. Ich habe sie gelesen, aber nicht nachgerechnet. Das Programm `pilot.py` aus Anhang C lief hier nicht, weil SymPy in der Rechenumgebung fehlt. Der Ausschluss in G §3 benutzt diese Teile nicht.

**übernommen (Quelle)** — Als gegeben verwendet und nicht neu hergeleitet: die binäre Gleichung AF (13), der Pfad AF (19), die Blockzerlegung AF (21) mit Blocktreue von T und N, die Spannbedingung AF (26), die lokalen Dimensionen AF (29), die Θ-Basis aus AF §3.1, FE, ferner U (19), (20) und die Geradenkapazität aus U §2.5. Den Paar-Rang u_Ω und das Spektralbudget aus U benutzt der Ausschluss in G §3 nicht.

**hergeleitet (Prosa)** — Rechnungen: drei Blöcke mit etwa 1, 216 und 227 Sekunden, jedes Programm einmal gelaufen (Anhänge A bis C). Ein erster Aufruf von Block 1 brach ab, bevor ein Programm startete, weil `/usr/bin/time` hier fehlt; die Zeiten stammen aus dem Zeitmesser der Shell. Kein Lean, keine Fremdmodelle, keine Subagenten. Aus dem Projektgedächtnis wurde nichts eingeblendet.

**übernommen (Quelle)** — Der Pilot nach F §6.3 und G §2: Jedes z_ω trägt auf genau drei Y-Punkten. Alle Y-Punkte sind regulär (P ≠ P_*, κ(P) ≠ 0). Keine Ω-Rohgerade läuft durch P_*. Es gibt zehn Y-Punkte, neun Zweierblöcke und einen Einerblock. Ich schreibe ζ(P, h) = P ⊗ (P⊗h, G_P(h)) für h ∈ ker κ(P) und U_L = {h : κ|_L·h = 0}.

## 1. Kontrollpunkt 1 — Dreipunkt-Lemma (G §1)

**hergeleitet (Prosa)** — (P1): Mit q = (a⊗h, x), p = (−b⊗h, y) ist sq − tp = ((sa + tb)⊗h, sx − ty) = φ(sa + tb), und nach AF (19), (20) gilt M(s, t)z = (sa + tb) ⊗ φ(sa + tb). Das stimmt.

**hergeleitet (Prosa)** — Träger und Kollinearität: Wegen der Blocktreue ist pr_P M(s, t)z = M_P(s, t)·pr_P z. Die drei Koeffizienten tragen also nur auf S_z. Kontraktion des H-Faktors mit θ, θ(h) = 1, und Weglassen der Ergänzung macht aus jedem Blockanteil ein Vielfaches von P⊗P und aus den Koeffizienten a⊗a, a⊗b + b⊗a, b⊗b. Diese drei sind in jeder Charakteristik unabhängig. Also |S_z| ≥ 3, und bei Gleichheit spannen die drei P_i⊗P_i denselben dreidimensionalen Teilraum von Λ⊗Λ. Kontraktion mit einer Linearform, die Λ annihiliert, gibt λ(P_i)P_i = 0, also P_i ∈ Λ. Die Klammer „(hier 2 ≠ 0)“ in G ist an dieser Stelle entbehrlich; gebraucht wird nur die Dimension drei.

**hergeleitet (Prosa)** — Fall D = Fk: Der Schluss benutzt D nicht. Liegen die drei Trägerpunkte auf L_ω, so ist A_{n_ω}z_ω = Σ_P (n_ω·P)·pr_P z_ω = 0, also s_ω k = 0 und s_ω = 0. Das präzisiert meinen Satz in F §6.3, vom Zweig u_Ω = 8 gehöre „der Teil mit allen s_ω = 0“ zum Piloten: Die Dreipunktbedingung erzwingt s_ω = 0 schon selbst. Der Pilot deckt beide Defekthaushalte ohne Zusatzbedingung ab.

**hergeleitet (Prosa)** — Blockanteile: FE gibt t_i ≠ 0, verschiedene Punkte geben s_jt_k − t_js_k ≠ 0. Die g_i sind die Lagrange-Quadriken zu den drei Punkten, also v⊗v = Σ g_i(v)·P_i⊗P_i. Aus dem H-Teil folgt h_i = g_i h, weil die P_i⊗P_i unabhängig sind. Der Ergänzungsteil G(v)v ist das Bild von v⊗v unter G⊗id und damit gleich Σ g_i G(P_i)P_i. Diese Gleichung allein legt die x_i nicht fest, weil drei Punkte einer Geraden abhängig sind. G schließt die Lücke richtig: An P_i ≠ P_* ist x_i durch h_i bestimmt, und AF (13) gibt x_i = g_i G(P_i). Höchstens ein Trägerpunkt ist P_*, sein x_i folgt aus der Summengleichung. Damit M_{P_i}(s, t)·pr_{P_i}z = g_i(s, t)ζ_i, bei (1, 0) folgt pr_{P_i}z = g_i(1, 0)ζ_i mit g_i(1, 0) ≠ 0, und Division gibt (P3).

**hergeleitet (Prosa)** — Vorzeichen: Auf ζ_i ist s² + stT + t²N = (s − (s_j/t_j)t)(s − (s_k/t_k)t). Mit β_j = −s_j/t_j also Tζ_i = (β_j + β_k)ζ_i und Nζ_i = β_jβ_kζ_i. Der Operator an einer Y-Stelle ist nach AF (22) β² − βT + N, auf ζ_i gleich (β − β_j)(β − β_k). Die Eigenwerte der Begleitmatrix sind β_j und β_k, nicht die positiven Quotienten. Das stimmt mit F (K4) überein.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 1: trägt.** Die Fassung gilt mit Vorzeichen, im Fall D = Fk und mit P_* als Trägerpunkt.

## 2. Kontrollpunkt 2 — G1 (G §3.1)

**hergeleitet (Prosa)** — G1a: Aus f_h = 0 folgt X₂(F₁·h) = X₁(F₂·h). Weil X₁ und X₂ teilerfremd sind, gibt es eine Linearform G_h mit F_i·h = ℓ_iG_h. Dann liegt ζ(P, h) für jeden Punkt P in V_P. An einem regulären Zweierblock ist X_P = V_P. Die neun Vektoren ζ(P, h) sind ungleich null und wegen der direkten Summe unabhängig. Sie liegen im Bild der linearen Abbildung P⊗P ↦ P ⊗ (P⊗h, G_h(P)) auf den symmetrischen Tensoren, und deren Raum hat Dimension sechs. Der Widerspruch 9 > 6 steht.

**hergeleitet (Prosa)** — Zwei Bemerkungen dazu. Erstens sagt G1a: Die drei kubischen Komponenten von κ sind linear unabhängig. Ich schreibe K₀ = {h : κ·h = 0} für den Raum der Abhängigkeiten; G1a heißt K₀ = 0. Zweitens zeigt das Argument allgemein: Zu h ∈ K₀, h ≠ 0, gibt es höchstens sechs Y-Punkte mit ζ(P, h) ∈ X_P. Im Piloten sind es neun, weil die neun Zweierblöcke voll sind. In anderen Charts steht diese Zahl nicht von selbst zur Verfügung (§7.1).

**hergeleitet (Prosa)** — G1b: Eine nichtnullige ternäre Kubik, die auf drei verschiedenen Geraden verschwindet, ist ein Vielfaches des Produkts der drei Geradengleichungen. Wegen κ(P_*) = 0 ist f_h(P_*) = 0, aber keine der drei Geraden enthält P_*. Das ist ein Widerspruch. Der Schluss gilt für beliebiges h und für beliebige drei verschiedene Geraden außerhalb von P_*, nicht nur für Ω-Geraden. Allgemein bleibt: Zu jedem h ∉ K₀ gibt es höchstens drei Geraden mit f_h|_L = 0, und höchstens zwei davon meiden P_*.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 2: trägt**, für G1a und für G1b.

## 3. Kontrollpunkt 3 — G2 (G §3.2)

**hergeleitet (Prosa)** — Linearität und Determinantenfaktor: Für v ∈ Λ_L liegt v⊗φ_L(v) in V. Polarisation, ohne Division durch zwei, gibt v⊗φ_L(w) + w⊗φ_L(v) ∈ V. Die Klasse [w⊗φ_L(v)] ist also bilinear und alternierend auf dem zweidimensionalen Λ_L und damit gleich det(v, w)·[b⊗φ_L(a)]. Die Θ-Klasse einer Stelle ist bis auf einen Faktor ungleich null durch die Gerade und h bestimmt, und man darf jeden Punkt P ∈ L als ersten Basisvektor nehmen.

**hergeleitet (Prosa)** — Wohldefiniertheit an einem Punkt: Für P ≠ P_* ist G_P(h) = F_i(P)·h/ℓ_i(P) auf ker κ(P) unabhängig von der Wahl des Index mit ℓ_i(P) ≠ 0, denn dort gilt ℓ₂(P)F₁(P)·h = ℓ₁(P)F₂(P)·h. Für eine Stelle mit P ∈ L_ω gibt AF (13) an der Stelle v = P zuerst κ(P)·h_ω = 0 und dann G_ω(P) = G_P(h_ω), also φ_ω(P) = φ_P(h_ω). Weil P⊗φ_P(h) in V liegt, ist Q̄⊗h ↦ [Q⊗φ_P(h)] auf (F³/FP) ⊗ ker κ(P) wohldefiniert und linear. Zusatz: Die Abbildung ist injektiv, denn ihr Koszulanteil ist (Q×P)⊗h, und Q̄ ↦ Q×P ist injektiv. Regularität von P wird für den Lift nicht gebraucht, nur P ≠ P_*.

**hergeleitet (Prosa)** — Kapazität: Im Piloten ist pr_P z_ω für jede Stelle, die P markiert, nach (P3) ein Vielfaches von ζ(P, h_ω), und für jede andere Stelle null. Nach AF (26) spannen diese Vektoren X_P. Weil h ↦ ζ(P, h) injektiv ist, folgt dim H_P = d_P. Die e_P Θ-Klassen liegen im Bild eines Raums der Dimension 2d_P und sind unabhängig, also e_P ≤ 2d_P. Die untere Schranke e_P ≥ d_P gilt, weil e_P Vektoren H_P spannen. Das ist (G2a). An dieser Stelle, und nur hier, geht das Dreipunkt-Lemma in G2 ein.

**hergeleitet (Prosa)** — h-Klassen: Zwei Stellen auf derselben Geraden außerhalb von P_* mit proportionalem h haben dieselbe Ergänzungsform bis auf den Faktor und damit proportionale Θ-Klassen. Das ist ausgeschlossen. Mit G1b gibt es je projektiver h-Klasse höchstens zwei Stellen, bei elf Stellen also höchstens fünf Klassen mit zwei Stellen.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 3: trägt.**

## 4. Kontrollpunkt 4 — G3, G4 (G §3.3, §3.4)

**hergeleitet (Prosa)** — G3, erster Teil: Für einen regulären Zweierpunkt P auf L liegt ζ(P, h) = P⊗φ_L(P) in V_P = X_P. Zugleich ist v ↦ v⊗φ_L(v) quadratisch, also P⊗φ_L(P) = Σ g_i(P)ζ_i mit ζ_i ∈ X_{P_i}. Wegen der direkten Summe ist P einer der drei markierten Punkte. Jede Rohgerade enthält genau die Zweierpunkte, die sie markiert. Zwei Stellen auf derselben Geraden markieren beide alle Zweierpunkte der Geraden. Sind das drei, so sind die Träger gleich. Sind es zwei, so ist der dritte Punkt beider Stellen ein Einerblock, und es gibt nur einen. Die Träger sind in beiden Fällen gleich.

**hergeleitet (Prosa)** — G3, zweiter Teil: Bei fester Gerade ist die Θ-Klasse linear in h ∈ U_L, und U_L liegt in der Ebene ker κ(P) eines markierten regulären Punkts. Also höchstens zwei Stellen je Gerade. Bei zwei Stellen sind die h unabhängig, dim U_L = 2, an jedem markierten Punkt ist d_P = 2 und U_L = ker κ(P). Jede weitere Stelle, die einen dieser Punkte markiert, hat ihr h in U_L. Das stimmt.

**hergeleitet (Prosa)** — G4: Teilen zwei doppelte Geraden L, L′ einen markierten Punkt, so ist U_L = U_{L′}. Eine dritte Gerade durch einen der fünf markierten Punkte hätte ihr h in diesem Raum, und f_h verschwände auf drei Geraden, entgegen G1b. Nach dem ersten Teil von G3 meiden die übrigen sieben Stellen diese fünf Zweierpunkte ganz. Sie brauchen 21 Inzidenzen an vier Zweierpunkten und dem Einerpunkt, die Kapazität ist 4·4 + 2 = 18. Also haben doppelte Geraden disjunkte Träger. Bei zwei doppelten Geraden markiert jede der sieben übrigen Geraden höchstens einen der sechs Trägerpunkte, also mindestens zwei der vier restlichen Punkte; sieben Geraden brauchen sieben verschiedene Paare, es gibt sechs. Bei drei doppelten Geraden markiert jede der fünf übrigen höchstens einen Zweierpunkt und den Einerpunkt, also höchstens zwei Punkte. Vier doppelte Geraden brauchen zwölf Zweierpunkte. Alle vier Zählungen stimmen.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 4: trägt.** Es bleibt höchstens eine doppelte Rohgerade.

## 5. Kontrollpunkt 5 — G5, G6 (G §3.5, §3.6)

**hergeleitet (Prosa)** — Ansatz von G5: Für h ∈ U = U_L ist f_h = L·Q_h mit einer Quadrik Q_h, linear in h. Aus L(P_*) ≠ 0 folgt Q_h(P_*) = 0, aus G1a folgt Q_h ≠ 0. Eine weitere Gerade L_i durch einen markierten Punkt von L hat h_i ∈ U, und f_{h_i} verschwindet auf L_i ≠ L. Also Q_{h_i} = L_iM_i mit M_i(P_*) = 0. Verschiedene weitere Geraden haben verschiedene projektive h_i, sonst griffe G1b. Das stimmt.

**hergeleitet (Prosa)** — G5c, erster Weg (wie G): In Koordinaten X = M₁, Y = M₂, Z ist P_* der Punkt X = Y = 0, und das Büschel lautet Q = Z(sX + tY) + saX² + (sb + tc)XY + tdY². Ein Z²-Term fehlt. Bei einer Zerlegung in zwei Linearformen hat also genau ein Faktor einen Z-Term, und der andere ist bis auf den Skalar sX + tY. Die binäre Quadrik muss durch sX + tY teilbar sein. Einsetzen von X = t, Y = −s gibt sat² − (sb + tc)st + tds² = st((a − c)t + (d − b)s). Das ist (G5c). Die Kubik ist nicht null, weil a = c und b = d die Gleichheit L₁ = L₂ bedeutete.

**hergeleitet (Prosa)** — G5c, zweiter Weg: Die Gram-Matrix von 2Q hat die Zeilen (2sa, sb + tc, s), (sb + tc, 2td, t), (s, t, 0). Ihre Determinante ist −2st((a − c)t + (d − b)s). Bei 2 ≠ 0 zerfällt Q genau an den Nullstellen dieser Determinante. Weil der Z-Term sX + tY nie verschwindet und Q(P_*) = 0 ist, läuft dann genau ein Faktor durch P_*. Die zulässigen Parameter sind also genau die Nullstellen von (G5c), darunter (1 : 0) und (0 : 1). Rechnerkontrolle (Anhang C, Teil C2): Über GF(13) stimmen in 3000 zufälligen Büscheln die durch Probieren gefundenen Zerlegungen, die Nullstellen von (G5c) und die Nullstellen der Determinante überein. Es gibt je zwei oder drei zulässige Parameter.

**hergeleitet (Prosa)** — G5b: Sind alle M_i proportional zu M, so ist Q_h = M·L_h mit h ↦ L_h linear und injektiv, und jede weitere Gerade ist L_{h_i}. Alle weiteren Geraden laufen durch Q = L₁ ∩ L₂ ≠ P_*. Die Begründung in G über den Θ-Rang stimmt: f_h(Q) = 0 für h ∈ U, der Lift an Q ist wohldefiniert, der zweite Geradenvektor hängt über v ↦ Q×v linear von h ab, und die Θ-Klassen sind ein lineares Bild von h⊗h aus dem dreidimensionalen Raum der symmetrischen Tensoren über U.

**hergeleitet (Prosa)** — Zusatz zu G5b, ohne Θ-Rang: Jede weitere Gerade läuft durch Q und durch einen markierten Punkt von L. Liegt Q nicht auf L, so ist sie durch diesen Punkt bestimmt, und es gibt drei markierte Punkte. Liegt Q auf L, so ist Q der gemeinsame markierte Punkt aller weiteren Geraden, und (G2a) lässt neben den zwei Stellen von L höchstens zwei zu. In beiden Fällen höchstens drei.

**hergeleitet (Prosa)** — G6: Neun einfache Geraden, davon k durch einen Trägerpunkt von L, mit k ≤ 3 nach G5. Die k Geraden benutzen je ein Paar der sieben äußeren Punkte, die übrigen je drei. Verschiedene Geraden benutzen verschiedene Paare. Also 27 − 2k ≤ 21 und k ≥ 3. Bei Gleichheit sind alle 21 Paare benutzt, an jedem äußeren Punkt gilt 2a_P + b_P = 6, und der Grad ist 3 + b_P/2 ≥ 3. Der Einerblock ist ein äußerer Punkt und hätte Grad mindestens drei statt höchstens zwei. Das stimmt. Der Schritt hat keinen Spielraum: Mit einer Schranke k ≤ 4 in G5 entstünde kein Widerspruch. Deshalb die doppelte Kontrolle von G5c.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 5: trägt.** Keine Rohgerade des Piloten ist mehrfach belegt.

## 6. Kontrollpunkt 6 — Vollständigkeit der Enumeration (G §3.7 bis §3.9)

### 6.1 Lokale Fälle

**hergeleitet (Prosa)** — An einem Zweierblock P spannen die Vektoren ζ(P, h_ω) der markierenden Stellen den Block und sind gemeinsame Eigenvektoren von T_P und N_P. Die beiden Operatoren sind also gemeinsam diagonalisierbar. Entweder sind beide Skalare; dann gehört zu jedem Vektor dasselbe Paar (T, N) = (β + γ, βγ), also dasselbe ungeordnete Wurzelpaar. Oder es gibt genau zwei gemeinsame Eigengeraden mit verschiedenen Paaren (T, N), also verschiedenen ungeordneten Wurzelpaaren. Ein gemeinsamer Eigenvektor außerhalb der beiden Geraden würde beide Operatoren zu Skalaren machen. Beide Geraden sind besetzt, weil die Vektoren den Block spannen. Stellen auf derselben Eigengeraden haben proportionales h, also sind es höchstens zwei. Am Einerblock gibt es eine Richtung, und bei Grad zwei haben beide Stellen dasselbe projektive h. Die Fallunterscheidung „Skalarblock oder genau zwei Gruppen“ ist vollständig.

### 6.2 Gleichheitszuordnungen (Anhang B von G)

**hergeleitet (Prosa)** — Ich habe den Code zeilenweise gelesen. Die 33 Slots sind die Steigungswerte der drei Punkte je Stelle. `pp(w, P)` gibt die beiden Slots der Stelle w außerhalb von P, also das Wurzelpaar an P. Für jeden Zweierblock läuft `step` den Skalarfall und alle Zerlegungen in zwei nichtleere Gruppen der Größe eins oder zwei durch; die Bedingung „Maske ungerade“ zählt jede ungeordnete Zerlegung einmal (bei Grad 2 eine, bei Grad 3 drei, bei Grad 4 drei). `equiv` setzt in jeder Gruppe das Paar jedes Mitglieds dem Paar des ersten gleich, in beiden Zuordnungen. Die Gleichheit zweier ungeordneter Paare hat genau diese zwei Zuordnungen, und die Zuordnungen zum ersten Mitglied bestimmen alle übrigen. `good` verwirft, sobald zwei Slots einer Stelle zusammenfallen oder die beiden Paare eines Nichtskalarblocks gleich werden. Beides lässt sich durch weitere Gleichsetzungen nicht rückgängig machen. Jeder wirkliche Rahmen des Piloten durchläuft also einen Zweig bis zu einem Blatt. Die Zuordnungen werden vollständig durchlaufen.

### 6.3 Inzidenztypen (Anhang A von G)

**hergeleitet (Prosa)** — Die Rekursion wählt für v = 1, …, 9 alle Dreiermengen mit kleinstem Punkt v als Menge disjunkter Paare größerer Punkte, in wachsender Reihenfolge des kleineren Endpunkts. Jede beschriftete Liste entsteht genau einmal. Die Grenzen für die Zahl k der Dreiermengen an v halten den Grad zwischen zwei und vier. Die drei Schranken in `step` sind notwendig: Jede noch fehlende Dreiermenge liegt in den Punkten ab v, braucht an jedem ihrer Punkte zwei freie Kanten und insgesamt drei, die in `freepairs` doppelt gezählt sind. Die Bahnen werden unter allen Permutationen der neun Punkte gebildet, die die Menge der Sternpaare erhalten. Das ist der volle Stabilisator des Sterns, und die Steigungssuche behandelt alle Zweierblöcke gleich.

### 6.4 Sind G7 und „höchstens fünf h-Paarungen“ notwendig?

**hergeleitet (Prosa)** — Beide sind richtige notwendige Bedingungen. Jede Paarung an einem Nichtskalarblock oder am Einerblock ist eine volle h-Klasse mit zwei Stellen auf zwei verschiedenen Geraden, die sich nur in diesem Punkt treffen. Also gehört jede Stelle zu höchstens einer Paarung, bei elf Stellen sind es höchstens fünf. Der Überschuss ist 33 − 19 = 14, ein Skalarblock trägt höchstens zwei bei, also 14 ≤ 5 + 2S und S ≥ 5.

**hergeleitet (Prosa)** — Als eigene Filter sind beide entbehrlich, weil sie aus der Regel „jede Stelle in höchstens einer Paarung“ folgen. Diese Regel steht im Code von G als Prüfung von `mate`. Befund aus meinem Nachbau (Anhang B, Läufe B0 bis B8, alle 98 Typen):

| Lauf | Änderung gegenüber G | Typen mit Blatt |
|---|---|---:|
| B0 | keine | 0 |
| B1 | ohne m ≤ 13 | 0 |
| B2 | dazu ohne G7 | 0 |
| B3, B4, B5 | dazu Paarungsgrenze 6, 7, keine | 0 |
| B6 | Grenze 5, aber eine Stelle darf mehrfach gepaart werden | 8 |
| B7 | Gruppen eines Nichtskalarblocks dürfen gleiche Paare haben | 0 |
| B8 | Gruppen beliebiger Größe an Nichtskalarblöcken | 0 |

**hergeleitet (Prosa)** — In B0 bis B5 ist die Knotenzahl gleich. G7, die Grenze fünf und m ≤ 13 schneiden also in meiner Suchreihenfolge keinen einzigen Zweig ab. Die Läufe B3 bis B5 sind als Lockerung leer, weil die Paarungsregel die Grenze fünf erzwingt. Aussagekräftig ist B6: Fällt die Paarungsregel, so bekommen 8 der 93 Typen mit Grad zwei am Einerblock ein Blatt. Die Leere ruht demnach auf vier Dingen: drei verschiedene Werte je Gerade, gleiche Wurzelpaare im Skalarblock und in jeder Gruppe, die lokale Fallunterscheidung, und höchstens zwei Stellen je h-Klasse. Das letzte kommt aus G1b und G2 und braucht, dass keine Rohgerade durch P_* läuft.

### 6.5 Läufe

**hergeleitet (Prosa)** — Block 1 (Anhang A): Beide Programme sind zeilengenau aus G entnommen und mit g++ 13.3.0 übersetzt. Die Ausgabe der drei Aufrufe ist bis auf die Zeitzeilen zeichengleich zur abgedruckten: 24 360 und 78 240 beschriftete Typen, 5 und 93 Bahnen, 28 840 und 93 029 Knoten, kein Blatt, mit und ohne m ≤ 13.

**hergeleitet (Prosa)** — Block 2 (Anhang B): Mein Nachbau in Python zählt dieselben 24 360 und 78 240 Typen mit denselben Gradverteilungen und findet 5 und 93 Bahnen; die Bahnlängen summieren sich zur Gesamtzahl. Die 98 Vertreter aus G liegen in 98 verschiedenen Bahnen. Die Steigungssuche in anderer Punktreihenfolge findet kein Blatt. Die Knotenzahlen sind andere als in G, weil die Reihenfolge der Punkte eine andere ist.

**hergeleitet (Prosa)** — Block 3 (Anhang C, Teil C1): Das Steigungsprogramm aus G, ohne m ≤ 13, auf allen 102 600 beschrifteten Typen aus meiner Liste, also ohne Bahnreduktion: kein Blatt. Die Leere hängt damit nicht an der Auswahl der Vertreter.

**hergeleitet (Prosa)** — **Urteil Kontrollpunkt 6: trägt.** Die lokalen Fälle und die Zuordnungen sind vollständig, die Schranken sind richtig und als eigene Filter entbehrlich, die Programme laufen mit der abgedruckten Ausgabe.

## 7. Kontrollpunkt 7 — Überdeckung

### 7.1 Was die Filter des Piloten jeweils benutzen

**hergeleitet (Prosa)** — Die Tabelle nennt zu jedem Schritt von G die Voraussetzung, an der er hängt, und seine Reichweite. „Voll“ heißt X_P = V_P. „Rein“ heißt: pr_P z_ω ist für jeden Y-Punkt ein Vielfaches von ζ(P, h_ω) und außerhalb von L_ω null.

| Schritt | hängt an | Reichweite |
|---|---|---|
| Dreipunkt-Lemma | Blocktreue, AF (13), FE | jeder Dreipunktträger, auch mit Sonderpunkten und auf Geraden durch P_* |
| G1a | sieben Y-Punkte mit ζ(P, h) ∈ X_P | Charts mit mindestens sieben vollen Blöcken; rein regulär: höchstens zwölf Y-Punkte |
| G1b | G1a; Geraden meiden P_* | allgemein nur: höchstens drei Geraden je h, höchstens zwei außerhalb von P_* |
| G2, Lift | P ≠ P_* | jeder Punkt der Ebene außer P_*, jede Ω-Gerade (Z1) |
| G2a | reine Stellen | Dreipunktträger immer; vier Trägerpunkte nach Z3 |
| G3, erster Teil | Blocktreue | allgemein (Z2) |
| G3, zweiter Teil | genau ein Einerblock | „höchstens dim U_L Stellen je Gerade“ gilt allgemein, gleiche Träger nicht |
| G4, G6 | die Zahlen neun und eins, Dreipunktträger | je Partition neu zu zählen |
| G5 | G1a; beteiligte Geraden meiden P_*; Schnittpunkt regulär | reine Ω-Geometrie (Z6) |
| Steigungssuche | starre Wurzelpaare (P3); zwei lokale Fälle; h-Klassen mit höchstens zwei Stellen | nur Dreipunktträger; lokale Fälle nur bei d_P ≤ 2; Klassenregel nur ohne Gerade durch P_* |

### 7.2 Zusätze

**offen** — Die Aussagen Z1 bis Z7 sind in dieser Gegenlesung entstanden. Jede ist unten hergeleitet, keine ist gegengelesen. Rechnerkontrollen gibt es nur zu Z3 (Rangzählung) und zu Z6 (über G5c).

**hergeleitet (Prosa)** — Z1, Θ-Schranke an einem beliebigen Punkt. Sei P ≠ P_* ein Punkt der Ebene, Y-Punkt oder nicht, und Ω_P die Menge der Stellen mit P ∈ L_ω. Dann liegt jedes h_ω, ω ∈ Ω_P, in ker κ(P), und

\[
 |\Omega_P|\le 2\dim\operatorname{span}\{h_\omega:\omega\in\Omega_P\}\le 2\dim\ker\kappa(P).
 \tag{Z1}
\]

**hergeleitet (Prosa)** — Das ist §3 ohne den Schritt dim H_P = d_P. Durch einen Punkt mit κ(P) ≠ 0 laufen also höchstens vier Stellen, durch einen Punkt mit κ(P) = 0 höchstens sechs. An P_* gilt die entsprechende Fassung mit den Paaren (h, x), F_j(P_*)·h = 0, anstelle von ker κ(P): höchstens 2·(4 − rk(F₁(P_*), F₂(P_*))) ≤ 8 Stellen. Z1 benutzt weder Träger noch D noch die Blockzerlegung.

**hergeleitet (Prosa)** — Z2, Mitgliedschaft. Sei P ein Y-Punkt auf L_ω mit P⊗φ_ω(P) ∈ X_P. Dann liegt P im Träger von z_ω. Denn P⊗φ_ω(P) liegt in span{z_ω, l_ω, n_ω}, dieser Raum liegt nach der Blocktreue in der Summe der Blöcke des Trägers, und der Vektor ist ungleich null. Insbesondere liegt jeder volle Block auf L_ω im Träger. Z2 gilt in beiden Defekthaushalten.

**hergeleitet (Prosa)** — Z3, Reinheit. Der Träger P₁, …, P_r von z_ω liege auf L = L_ω (das gilt bei D = 0 und bei s_ω = 0), alle P_i seien regulär, und dim U_L = 1. Sei e der Grad des größten gemeinsamen Teilers der binären Kubiken (κ·h′)|_L, h′ ∈ F³, also die Zahl der Nullstellen von κ auf L mit Vielfachheit. Dann ist e ≤ 2. Ist r ≤ 6 − e, so ist die Stelle rein: pr_{P_i}z_ω = w_i(1, 0)·ζ_i mit ζ_i = P_i⊗φ_ω(P_i), jedes ζ_i ist gemeinsamer Eigenvektor von T_{P_i} und N_{P_i}, und

\[
 M_{P_i}(s,t)\,\zeta_i=\frac{w_i(s,t)}{w_i(1,0)}\,\zeta_i,\qquad
 \sum_{i=1}^{r}w_i(s,t)\,q(P_i)=q(sa+tb)\ \text{ für alle binären Quadriken } q \text{ auf } \Lambda.
 \tag{Z3}
\]

**hergeleitet (Prosa)** — Insbesondere ist jede Stelle mit vier Trägerpunkten unter diesen Voraussetzungen rein. Herleitung: Schreibe den Blockanteil von M(s, t)z_ω als P_i⊗φ_{P_i}(h_i(s, t)) mit h_i(s, t) ∈ ker κ(P_i). Der H-Teil von (P1) lautet Σ P_i⊗P_i⊗h_i(s, t) = v⊗v⊗h. Wähle h′₁, h′₂ als Ergänzung von h zu einer Basis und c_k = (κ·h′_k)|_L. Dann ist ker κ(P_i) von h und c₂(P_i)h′₁ − c₁(P_i)h′₂ aufgespannt, also h_i = w_i h + m_i·(c₂(P_i)h′₁ − c₁(P_i)h′₂) mit binären Quadriken w_i, m_i. Modulo h bleibt Σ m_i c_k(P_i)·q(P_i) = 0 für k = 1, 2 und alle Quadriken q. Das Funktional Σ m_i·ev_{P_i} annihiliert also c₁Q₂ + c₂Q₂, und das ist der Raum aller Vielfachen des gemeinsamen Teilers vom Grad fünf, ein Raum der Dimension 6 − e. Auswertungen an r ≤ 6 − e Punkten außerhalb der gemeinsamen Nullstellen sind darauf unabhängig, also m_i = 0. Wäre e = 3, so wären c₁ und c₂ proportional und dim U_L ≥ 2. Rechnerkontrolle der Rangzählung in Anhang C, Teil C3: Der Rang ist min(r, 6 − e) in allen Fällen.

**hergeleitet (Prosa)** — Folgerung aus (Z3) für die Wurzelpaare. Bei r = 3 sind die w_i die Lagrange-Quadriken, und (Z3) ist (P3). Bei r = 4 bilden die Lösungen eine Familie mit drei freien Parametern: w_i = w_i⁰ + ρ_iμ mit einer beliebigen binären Quadrik μ, wobei ρ die eine Relation der vier Auswertungen auf den Quadriken ist. Die Wurzelpaare an den vier Punkten sind dann nicht mehr die Rahmenwerte der übrigen Punkte. Ich habe damals in F §4.3 nur vermerkt, die Eigenwerte seien „nicht mehr festgelegt“; (Z3) sagt, wie weit.

**hergeleitet (Prosa)** — Grenzen von Z3: Auf einer Geraden mit dim U_L = 2 liegen alle h_i(s, t) in U_L, aber nicht notwendig in Fh; bei r ≥ 4 sind dort unreine Anteile möglich. Dasselbe gilt für r > 6 − e. Für Stellen mit s_ω ≠ 0 liegt der Träger nicht auf der Geraden, und Z3 sagt nichts.

**hergeleitet (Prosa)** — Z4, Paarschranke. Verschiedene Ω-Geraden teilen höchstens einen Punkt. Für die verschiedenen Rohgeraden mit r_L Y-Punkten im Träger und n Y-Punkten insgesamt gilt Σ_L r_L(r_L − 1)/2 ≤ n(n − 1)/2. Bei elf einfachen Geraden mit Dreipunktträgern braucht man 33 Paare, also n ≥ 9.

**hergeleitet (Prosa)** — Z5, Überschussbudget. Voraussetzungen: alle Y-Punkte regulär, keine Ω-Gerade durch P_*, alle Stellen rein, K₀ = 0. Sei n die Zahl der Y-Punkte, n₂ = 19 − n die Zahl der Zweierblöcke, S die Zahl der Skalarblöcke unter ihnen und r_ω die Trägergröße. Dann

\[
 \sum_\omega r_\omega-19\ \le\ 5+2S\ \le\ 5+2n_2,\qquad\text{also}\qquad
 \sum_\omega (r_\omega-3)\le 29-2n,\quad S\ge5,\quad n\le14.
 \tag{Z5}
\]

**hergeleitet (Prosa)** — Herleitung wie G7, nur ohne die Zahl 33. An jedem Punkt spannen die ζ(P, h_ω) der markierenden Stellen den Block und sind gemeinsame Eigenvektoren. Am Einerblock und auf jeder Eigengeraden eines Nichtskalarblocks liegen Stellen einer h-Klasse, nach G1b höchstens zwei, und jede solche Paarung verbraucht eine von höchstens fünf Klassen. Ein Skalarblock hat nach Z1 höchstens vier Stellen. Die Summe der Überschüsse e_P − d_P ist Σ r_ω − 19. Für n = 10, 11, 12, 13, 14 ist Σ(r_ω − 3) höchstens 9, 7, 5, 3, 1. Für n ≤ 12 ist K₀ = 0 von selbst erfüllt, weil es dann mindestens sieben volle Zweierblöcke gibt.

**hergeleitet (Prosa)** — Z6, G5 als Aussage über Ω-Geraden. Sei K₀ = 0 und L eine Gerade außerhalb von P_* mit dim U_L = 2. Dann gibt es höchstens drei Ω-Stellen auf Geraden L_i ≠ L, die P_* meiden und L in einem Punkt mit κ ≠ 0 schneiden. Herleitung: Am Schnittpunkt R ist ker κ(R) = U_L, und nach Z1 liegt h_i darin. Von da an läuft die Rechnung von G5 wörtlich, mit G5c im ersten Fall und dem Θ-Rang im zweiten. Trägt eine der Geraden L_i selbst zwei Stellen, so ist U_{L_i} = U_L, und jede weitere Gerade mit h ∈ U_L widerspräche G1b; dann sind es zwei Stellen. Z6 benutzt keine Y-Daten.

**hergeleitet (Prosa)** — Z7, Relationsfilter aus dem Paar-Rang. Alle Träger mögen auf ihren Geraden liegen (D = 0 oder alle s_ω = 0). Der Raum der Relationen Σ μ_ω(q_ω, p_ω) = 0 hat Dimension 11 − u_Ω. Nach U (7) liegt Σ μ_ωv_ω in D, also gibt es in beiden Haushalten einen mindestens zweidimensionalen Raum von μ mit Σ μ_ωv_ω = 0. Blockweise ist pr_P v_ω = τ_{ω,P}·pr_P z_ω mit τ_{ω,P} = 1/(b_{ω,0} − β_{ω,P}) ≠ 0, wobei β_{ω,P} = −s/t der Rahmenwert von P ist. Also gilt an jedem Y-Punkt

\[
 \sum_{\omega:\,P\in S_{z_\omega}}\mu_\omega\,\tau_{\omega,P}\,\operatorname{pr}_Pz_\omega=0.
 \tag{Z7}
\]

**hergeleitet (Prosa)** — Zur Rechnung: v_ω = (A_i − a_{ω,i})z_ω/c_{ω,i}, und für P = (sa + tb)/(s + tb₀) ist P_i − a_i = tc_i/(s + tb₀). Bei reinen Stellen ist (Z7) eine lineare Relation zwischen den ζ(P, h_ω) der markierenden Stellen, mit Koeffizienten, die nichtnullige Vielfache der μ_ω sind. An einem Punkt ohne Überschuss (e_P = d_P) folgt μ_ω = 0 für alle seine Stellen. Jede Stelle im Träger einer Relation läuft also nur durch Punkte mit Überschuss, und davon braucht man einen zweidimensionalen Raum. Der Ausschluss in G benutzt u_Ω nirgends; Z7 ist die Stelle, an der der Paar-Rang in die Inzidenzsuche eingehen kann.

### 7.3 Liste der Charts mit Einschätzung

**hergeleitet (Prosa)** — Die fünf Familien des Auftrags, dazu drei, die er nicht nennt. Der Pilot ist die Zelle „Dreipunktträger, zehn reguläre Punkte, keine Gerade durch P_*“.

**hergeleitet (Prosa)** — (a) Träger mit vier oder mehr Punkten, sonst wie der Pilot.

- Überträgt sich: G1a, G1b, Z1, Z2, Z6. Nach Z2 enthält der Träger alle Zweierpunkte der Geraden; mit der Geradenkapazität aus U §2.5 hat er im Piloten höchstens fünf Punkte. Für einfache Geraden mit dim U_L = 1 und r ≤ 4 gilt Reinheit (Z3) und damit G2a und die lokale Fallunterscheidung.
- Überträgt sich nicht: (P3) und damit die Steigungssuche in ihrer jetzigen Form. Eine Stelle mit vier Trägerpunkten hat drei freie Parameter in den Wurzelpaaren. G4 und G6 sind neu zu zählen.
- Einschätzung: klein. Nach Z4 und Z5 gibt es neben dem Piloten sechs Trägerprofile mit einfachen Geraden (bis zu vier Viererträger, oder ein Fünferträger mit höchstens einem Viererträger). Die Steigungssuche läuft als Obermenge weiter, wenn man den Stellen mit r ≥ 4 freie Paarslots gibt. Ob sie dann noch leer ist, weiß ich nicht; das ist nicht gelaufen. Bleiben Typen übrig, so entstehen kleine Polynomsysteme in den μ-Parametern.

**hergeleitet (Prosa)** — (b) Andere Blockpartitionen, regulär, Dreipunktträger, keine Gerade durch P_*.

- Überträgt sich: Dreipunkt-Lemma, G1b, G2a, Z2, die lokalen Fälle und die Steigungssuche unverändert. G1a gilt bis zwölf Y-Punkte. Nach Z5 kommen nur n = 10 bis 14 in Frage, sobald K₀ = 0 feststeht.
- Überträgt sich nicht: der zweite Teil von G3. Bei mehreren Einerblöcken können zwei Stellen einer Geraden verschiedene Einerpunkte markieren. G4 und G6 hängen an den Zahlen neun und eins. Die Sternfixierung in Anhang A von G setzt genau einen Einerblock voraus.
- Einschätzung: mit einem verallgemeinerten Programm erreichbar. Doppelte Geraden gehören dann in die Enumeration, mit den Regeln U_L = ker κ(P) und Z6, statt in die Prosa. Die Zahl der Typen für n ≥ 11 kenne ich nicht.

**hergeleitet (Prosa)** — (c) Sonderpunkte κ(P) = 0 mit P ≠ P_*.

- Überträgt sich: das Dreipunkt-Lemma, Z1 in der Form e_P ≤ 2·dim H_P ≤ 6, Z2 für h_ω ∈ H_P. Bei d_P ≤ 2 bleibt die lokale Fallunterscheidung wie am regulären Punkt.
- Überträgt sich nicht: die Zählung in G1a (ein Block mit d_P < 3 ist nicht voll), die Gleichung U_L = ker κ(P) und damit der zweite Teil von G3, G5 und Z6 an solchen Punkten. Bei d_P = 3 gibt es drei lokale Fälle (ein Eigenraum, Ebene und Gerade, drei Geraden), und in einer Eigenebene liegt ein ganzes Büschel von h-Richtungen; die Klassenregel greift dort nicht.
- Einschätzung: mittel. Ist κ primitiv, so gibt es höchstens acht solche Punkte, weil drei Kubiken ohne gemeinsamen Faktor höchstens neun gemeinsame Nullstellen haben und P_* eine ist. Die Zahl der Blockpartitionen wächst stark (§7.5).

**hergeleitet (Prosa)** — (d) P_* als Y-Punkt.

- Überträgt sich: Das Dreipunkt-Lemma erlaubt P_* als Trägerpunkt. Z1 gilt in der Fassung für P_*.
- Überträgt sich nicht: der Lift G2 an P_* in der Form mit ker κ(P), die lokalen Fälle (Dimension bis vier, die Ergänzung x ist dort frei).
- Einschätzung: Liegen die Träger auf den Geraden, so braucht X_{P_*} nach AF (26) Stellen, deren Gerade durch P_* läuft. Der Chart ist dann ein Teil von (e) und nicht getrennt zu behandeln.

**hergeleitet (Prosa)** — (e) Rohgeraden durch P_*.

- Überträgt sich: das Dreipunkt-Lemma, der Lift an allen Punkten außer P_*, Z2, die lokalen Fälle an regulären Punkten.
- Überträgt sich nicht: G1b in der Form „höchstens zwei Stellen je h“. Eine dritte Gerade durch P_* ist möglich, eine h-Klasse kann drei Stellen haben, und eine Stelle kann zu zwei Paarungen gehören. Lauf B6 zeigt, dass die Enumeration des Piloten dann nicht mehr von selbst leer ist. G5 benutzt L(P_*) ≠ 0 und M(P_*) = 0 und gilt nicht für Geraden durch P_*.
- Einschätzung: klein bis mittel. Nach Z1 liegen höchstens acht Stellen auf Geraden durch P_*. Ist P_* kein Y-Punkt, so haben verschiedene solche Geraden disjunkte Träger.

**hergeleitet (Prosa)** — (f) s_ω ≠ 0, nur im Haushalt D = Fk. Sei K die Menge der Blöcke mit k_P ≠ 0.

- Bekannt: Für eine Stelle mit s_ω ≠ 0 ist K ∩ L_ω leer, und der Träger enthält K. Er hat mindestens vier Punkte, weil ein Dreipunktträger auf L_ω läge. Aus π₀k = 0 folgt Σ_{P∈K} P⊗κ_P = 0 für die H-Anteile κ_P von k_P; K enthält also drei kollineare Punkte oder mindestens vier Punkte.
- Überträgt sich: G1a nach der Zahl der vollen Blöcke, G1b, Z1, Z6, Z2.
- Überträgt sich nicht: Reinheit, G2a, Z5, Z7 und die Steigungssuche. An einem Block von K sind die Anteile aller Stellen mit s_ω ≠ 0 Vielfache des einen Vektors k_P und keine ζ(P, h_ω).
- Einschätzung: am wenigsten verstanden. Hier fehlt ein eigener Gedanke; die Filter des Piloten geben wenig her.

**hergeleitet (Prosa)** — Drei weitere Chartfamilien, die eine vollständige Überdeckung braucht:

- (g) K₀ ≠ 0, also abhängige κ-Komponenten. Möglich nur bei höchstens sechs Y-Punkten mit ζ(P, h) ∈ X_P, im rein regulären Bereich also ab 13 Y-Punkten. Ohne G1a fallen G1b, G5, Z5 und Z6 weg.
- (h) Unreine Stellen auf Geraden: dim U_L = 2 mit mindestens vier Trägerpunkten, oder r > 6 − e.
- (i) κ nicht primitiv. Dann kann eine ganze Gerade aus Sonderpunkten bestehen, mit U_L = F³ und bis zu drei Stellen. Ob das Profil das zulässt, steht in den gelesenen Abschnitten nicht.

### 7.4 Der nächstkleinere Chart

**hergeleitet (Prosa)** — Drei Nachbarn des Piloten ändern je eine Festlegung:

1. Pilot mit Rohgeraden durch P_*. Dieselbe Partition, dieselben Dreipunktträger, eine geometrische Koordinate weniger je solcher Geraden.
2. Pilot mit einem Viererträger. Dieselben 69 Koordinaten, eine Kollinearität mehr, drei Steigungsparameter mehr.
3. Elf reguläre Punkte (acht Zweierblöcke, drei Einerblöcke) mit Dreipunktträgern. 71 Koordinaten.

**offen** — Meine Wahl ist der erste. Er braucht die kleinste Änderung: dieselben Inzidenztypen, dieselben Programme, eine geänderte Paarungsregel (eine h-Klasse darf drei Stellen haben, wenn eine ihrer Geraden durch P_* läuft) und doppelte Geraden in der Enumeration, weil G5 und G6 für Geraden durch P_* neu herzuleiten wären. Er ist zugleich der erste Chart, bei dem nach B6 eine nichtleere Restliste zu erwarten ist. Das ist eine Abwägung, kein Ergebnis. Nach der Zahl der Koordinaten ist er der kleinste, nach dem Bedarf an neuer Mathematik liegt der dritte gleichauf.

**offen** — Sinnvoller als ein einzelner Nachbar ist die ganze Dreipunkt-Familie auf einmal: reguläre Punkte, Dreipunktträger, n = 10 bis 14, mit und ohne Geraden durch P_*, doppelte Geraden im Programm. In dieser Familie bleibt die Vorstufe rein kombinatorisch. Das wären etwa 25 Zahlentypen (fünf Partitionen, je null bis vier Geraden durch P_*). Danach käme (a) mit freien Paarslots.

### 7.5 Zahl der Charts

**offen** — Schätzung nach Zahlentypen, also ohne Inzidenztypen. Die Zahlen sind grob, und ich habe sie von Hand gezählt.

| Achse | Werte | Zahl |
|---|---|---:|
| Träger auf den Geraden oder Stellen mit s_ω ≠ 0 | zwei Fälle, der zweite nach der Zahl solcher Stellen | 2 bis 12 |
| Stellen auf Geraden durch P_* | 0 bis 8 | 9 |
| P_* als Y-Punkt | d = 0 bis 4 | 5 |
| Sonderpunkte ≠ P_* unter Y (κ primitiv) | 0 bis 8 Punkte, je d ∈ {1, 2, 3} | 165 |
| regulärer Rest | Zahl der Zweierblöcke | bis 10 |
| Trägergrößen | je Partition | einige bis einige Dutzend |

**offen** — Das gibt höchstens 5·165·10 = 8 250 Blockpartitionen und im Produkt eine Größenordnung von hunderttausend bis einer Million Zahlentypen. Einzeln ist das nicht abzuarbeiten. Im rein regulären Bereich mit reinen Stellen und einfachen Geraden lässt Z5 zusammen mit Z4 und der Geradenkapazität 7, 24, 18, 7 und 2 Trägerprofile für n = 10 bis 14, zusammen 58. Zu jedem Zahlentyp kommen die Inzidenztypen. Im Piloten sind es 98 Bahnen; für die anderen Typen kenne ich die Zahl nicht.

### 7.6 Gesichtspunkte, die viele Charts zugleich erledigen

**hergeleitet (Prosa)** — Erstens die Ω-Geometrie allein. G1b, Z1 und Z6 handeln nur von κ und den elf Geraden. Sie gelten in jedem Chart mit K₀ = 0, in beiden Haushalten, bei jedem Träger und jeder Partition. Zusammen sagen sie: höchstens vier Stellen durch einen Punkt mit κ ≠ 0, höchstens zwei Stellen je h außerhalb von P_*, und Geraden mit zweidimensionalem Kern sind fast isoliert. Eine Klassifikation der Ω-Konfigurationen nach diesen Regeln und dem Θ-Rang wäre eine gemeinsame Vorstufe für alle Charts.

**hergeleitet (Prosa)** — Zweitens das Überschussbudget Z5. Es erledigt im reinen regulären Bereich alle Partitionen mit mehr als 14 Punkten und beschränkt große Träger für alle Partitionen gleichzeitig.

**offen** — Drittens der Befund aus §6.4. Die Leere des Piloten braucht weder G7 noch das Spektralbudget noch die Ungleichheit der Gruppen, und sie übersteht Gruppen beliebiger Größe. Sie braucht nur die lokalen Gleichheiten und die Klassenregel. Das spricht dafür, dass es ein Prosa-Argument gibt, das nicht an der Partition hängt und die ganze Dreipunkt-Familie ohne Geraden durch P_* auf einmal trifft. Ich habe keines.

**offen** — Viertens der Relationsfilter Z7. Er ist in jedem Chart mit Trägern auf den Geraden gleich gebaut und bringt den Paar-Rang ins Spiel, den der Pilot-Ausschluss nicht benutzt. Wie stark er ist, weiß ich nicht; er ist nicht gelaufen. Am ehesten hilft er dort, wo die Steigungssuche nicht mehr leer ist, also in (e) und in (a).

**offen** — Kein gemeinsamer Gesichtspunkt in Sicht ist für (f), (g) und (h). Diese drei brauchen je einen eigenen Ansatz.

## 8. Offene Punkte

**offen** — Zusammenstellung:

- Die Eingänge aus AF und U sind nicht neu hergeleitet (§0). Der Ausschluss des Piloten ruht auf AF (13), (19), (21), (26), (29), der Θ-Basis und FE.
- Z1 bis Z7 brauchen eine Gegenlesung, vor allem Z3 und Z7.
- `versuche/` ist ungelesen.
- Von G sind §2, §4, §5 und Anhang C nicht nachgerechnet; `pilot.py` lief nicht.
- Die Obermenge mit freien Paarslots für (a), die Dreipunkt-Familie für andere Partitionen und der Chart mit Geraden durch P_* sind nicht gerechnet.
- Der Pilot schließt keinen der beiden Zweige (8, 1) und (9, 0) aus. Die Überdeckung in §7 ist ein Plan.

## Anhang A — Rechenblock 1: die beiden C++-Programme aus dem Gegenstand

**hergeleitet (Prosa)** — Die Programme sind die Zeilen 335 bis 408 und 416 bis 457 von `erkundung/char2-allgemein/chatgpt-a10-pilot.md`, unverändert (SHA-256 von `inc_final.cpp`: `beaeab41c10a9384119233c49cabe1928a75a38ae12837b43f00635620decc9e`, von `slopes_final.cpp`: `b44c5293fecf5a098bb0c70f4c96abf6a7694845d0b8ed412ac8861399f1c9b4`). Übersetzt mit `g++ -O3 -std=c++17`, g++ 13.3.0, x86_64. Aufrufe:

```text
TIMEFORMAT='elapsed=%R s'
time ./inc_final
time ./slopes_final incidence_reps.txt 1000000 1
time ./slopes_final incidence_reps.txt 1000000 0
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe. `incidence_reps.txt` hat 98 Zeilen (5 mit s = 1, 93 mit s = 2), `slope_samples.txt` ist leer. Ein Vergleich mit den Zeilen 463 bis 482 des Gegenstands ohne die Zeitzeilen ergibt keinen Unterschied.

```text
orbits=5 s=1 doubled=0 orbit=000 weight=1 count=24360
example (double first if doubled=1): (1,3,4) (1,5,6) (2,3,5) (2,4,7) (2,6,8) (3,6,7) (3,8,9) (4,5,8) (4,6,9) (5,7,9)
TOTAL s=1 doubled=0 count=24360
  deg2,3,4=0,4,5 count=21840
  deg2,3,4=1,2,6 count=2520
orbits=93 s=2 doubled=0 orbit=000 weight=1 count=78240
example (double first if doubled=1): (1,5,6) (2,3,5) (2,4,7) (2,6,8) (3,6,7) (3,8,9) (4,5,8) (4,6,9) (5,7,9)
TOTAL s=2 doubled=0 count=78240
  deg2,3,4=0,5,4 count=49440
  deg2,3,4=1,3,5 count=27840
  deg2,3,4=2,1,6 count=960
elapsed=0.302 s
m<=13 filter=1
s=1 doubled=0 incidence=5 nodes=28840 equality_leaves=0
s=2 doubled=0 incidence=93 nodes=93029 equality_leaves=0
elapsed=0.155 s
m<=13 filter=0
s=1 doubled=0 incidence=5 nodes=28840 equality_leaves=0
s=2 doubled=0 incidence=93 nodes=93029 equality_leaves=0
elapsed=0.155 s
```

## Anhang B — Rechenblock 2: eigener Nachbau mit Schaltern

**hergeleitet (Prosa)** — Teil A zählt die beschrifteten Inzidenztypen mit eigener Rekursion und eigenen, schwächeren Schranken, bildet die Bahnen unter dem Stabilisator des Sterns, vergleicht mit den 98 Vertretern aus Block 1 und schreibt alle 102 600 Typen im Eingabeformat des Steigungsprogramms von G (für Block 3). Teil B ist eine eigene Steigungssuche in der Punktreihenfolge 0, 1, …, 9 mit Schaltern: `pairlimit` (Grenze für die Zahl der Paarungen), `g7` (S ≥ 5), `mate` (jede Stelle in höchstens einer Paarung), `uneq` (verschiedene Paare der beiden Gruppen), `grp2` (Gruppengröße höchstens zwei), `m13`. Bei den Läufen B3 bis B8 bricht die Suche je Typ am ersten Blatt ab. Python 3.13.18, Standardbibliothek, nur ganze Zahlen, ein Lauf, 216 Sekunden. Aufruf: `python3 block2.py incidence_reps.txt alle_typen.txt`.

```python
# Block 2. Independent re-implementation of the pilot enumeration (incidence types and slope search)
# with switches for the individual filters. Standard library only, integers only.
# Usage: python3 block2.py <path to incidence_reps.txt of the report's program> <output file for all labelled types>
import sys, time
from itertools import combinations, permutations

T0 = time.time()

# ---------------------------------------------------------------- Part A: incidence types
# Points 0..9; point 0 is the one-dimensional block, points 1..9 the two-dimensional blocks.
# Star of point 0 fixed as {0,1,2} (s=1) or {0,1,2},{0,3,4} (s=2).
# Remaining 11-s triples inside 1..9, any two triples share at most one point,
# pairs of the star are blocked, every point 1..9 lies on 2, 3 or 4 triples.

def enum_incidence(s):
    star_pairs = [(1, 2), (3, 4)][:s]
    target = 11 - s
    deg = [0] * 10
    used = set()
    for a, b in star_pairs:
        deg[a] += 1
        deg[b] += 1
        used.add((a, b))
    out = []
    chosen = []

    def matchings(v, cand, k, start, acc):
        # choose k candidate pairs, pairwise disjoint, in increasing position
        if k == 0:
            yield list(acc)
            return
        for idx in range(start, len(cand)):
            i, j = cand[idx]
            if any(i in p or j in p for p in acc):
                continue
            acc.append((i, j))
            yield from matchings(v, cand, k - 1, idx + 1, acc)
            acc.pop()

    def rec(v):
        r = target - len(chosen)
        if v == 10:
            if r == 0:
                out.append(tuple(sorted(chosen)))
            return
        need = sum(max(0, 2 - deg[i]) for i in range(v, 10))
        room = sum(4 - deg[i] for i in range(v, 10))
        if 3 * r < need or 3 * r > room:
            return
        cand = [(i, j) for i in range(v + 1, 10) for j in range(i + 1, 10)
                if deg[i] < 4 and deg[j] < 4
                and (v, i) not in used and (v, j) not in used and (i, j) not in used]
        for k in range(max(0, 2 - deg[v]), min(4 - deg[v], r) + 1):
            for m in matchings(v, cand, k, 0, []):
                for i, j in m:
                    used.update(((v, i), (v, j), (i, j)))
                    deg[v] += 1; deg[i] += 1; deg[j] += 1
                    chosen.append((v, i, j))
                rec(v + 1)
                for i, j in m:
                    used.difference_update(((v, i), (v, j), (i, j)))
                    deg[v] -= 1; deg[i] -= 1; deg[j] -= 1
                    chosen.pop()

    rec(1)
    return out


def star_group(s):
    # all permutations of 1..9 that map the set of star pairs to itself
    star = [frozenset(p) for p in [(1, 2), (3, 4)][:s]]
    G = []
    for p in permutations(range(1, 10)):
        m = (0,) + p  # m[i] = image of i
        if all(frozenset((m[a], m[b])) in star for a, b in [(1, 2), (3, 4)][:s]):
            G.append(m)
    return G


def act(m, cfg):
    return tuple(sorted(tuple(sorted((m[a], m[b], m[c]))) for a, b, c in cfg))


all_types = {}
reps = {}
orbit_of = {}
for s in (1, 2):
    L = enum_incidence(s)
    assert len(L) == len(set(L))
    all_types[s] = L
    hist = {}
    for cfg in L:
        d = [0] * 10
        for a, b in [(1, 2), (3, 4)][:s]:
            d[a] += 1; d[b] += 1
        for t in cfg:
            for x in t:
                d[x] += 1
        key = tuple(sum(1 for i in range(1, 10) if d[i] == e) for e in (2, 3, 4))
        hist[key] = hist.get(key, 0) + 1
    G = star_group(s)
    S = set(L)
    seen = set()
    R = []
    sizes = []
    for cfg in sorted(L):
        if cfg in seen:
            continue
        orb = {act(m, cfg) for m in G}
        assert orb <= S
        seen |= orb
        for c in orb:
            orbit_of[(s, c)] = (s, len(R))
        R.append(cfg)
        sizes.append(len(orb))
    assert sum(sizes) == len(L) and all(len(G) % z == 0 for z in sizes)
    reps[s] = R
    print(f"A: s={s} labelled={len(L)} group={len(G)} orbits={len(R)} "
          f"orbit sizes sum={sum(sizes)} degree histogram (deg2,deg3,deg4)={sorted(hist.items())}")

# comparison with the representatives written by the report's program
hit = set()
nrep = 0
with open(sys.argv[1]) as f:
    for line in f:
        v = list(map(int, line.split()))
        s, nd, rest = v[0], v[1], v[2:]
        assert nd == 0
        cfg = tuple(sorted(tuple(sorted(rest[i:i + 3])) for i in range(0, len(rest), 3)))
        assert (s, cfg) in orbit_of, "representative of the report is not a valid type"
        hit.add(orbit_of[(s, cfg)])
        nrep += 1
print(f"A: report file has {nrep} representatives, they meet {len(hit)} distinct orbits of "
      f"{len(reps[1]) + len(reps[2])}")

# all labelled types in the input format of the report's slope program (used in block 3)
with open(sys.argv[2], "w") as f:
    for s in (1, 2):
        for cfg in all_types[s]:
            f.write(f"{s} 0 " + " ".join(str(x) for t in cfg for x in t) + "\n")
print(f"A: wrote {len(all_types[1]) + len(all_types[2])} labelled types, time so far {time.time() - T0:.1f} s")

# ---------------------------------------------------------------- Part B: slope search with switches


class Cap(Exception):
    pass


def slope_search(tri, opt, cap):
    # tri: 11 triples on points 0..9, point 0 = one-dimensional block.
    # slot 3w+k = slope value of point tri[w][k] in the frame of place w.
    at = [[w for w in range(11) if P in tri[w]] for P in range(10)]
    order = list(range(10))  # point 0 first, then by label (the report sorts by degree)
    groups = []   # (pair of slots, multiplicity of the eigen-direction)
    uneq = []     # pairs of slot pairs that must differ as unordered pairs
    mated = [0] * 11
    stat = {"nodes": 0, "leaves": 0}

    def pair(w, P):
        return tuple(3 * w + k for k in range(3) if tri[w][k] != P)

    def ok(cls):
        for w in range(11):
            a, b, c = cls[3 * w], cls[3 * w + 1], cls[3 * w + 2]
            if a == b or a == c or b == c:
                return False
        if opt["uneq"]:
            for A, B in uneq:
                if {cls[A[0]], cls[A[1]]} == {cls[B[0]], cls[B[1]]}:
                    return False
        if opt["m13"]:
            mult = {}
            for pr, d in groups:
                for x in pr:
                    mult[cls[x]] = mult.get(cls[x], 0) + d
            if max(mult.values(), default=0) > 13:
                return False
        return True

    def join(cls, x, y):
        cx, cy = cls[x], cls[y]
        if cx == cy:
            return cls
        return [cx if c == cy else c for c in cls]

    def step(z, cls, ns, nm):
        stat["nodes"] += 1
        if opt["g7"] and ns + sum(1 for P in order[z:] if P != 0) < 5:
            return
        if z == 10:
            stat["leaves"] += 1
            if stat["leaves"] >= cap:
                raise Cap()
            return
        P = order[z]
        a = at[P]
        if P == 0:
            options = [([a], False)]
        else:
            options = [([a], True)]
            k = len(a)
            for mask in range(1, (1 << k) - 1, 2):
                b = [a[j] for j in range(k) if mask >> j & 1]
                c = [a[j] for j in range(k) if not mask >> j & 1]
                if opt["grp2"] and (len(b) > 2 or len(c) > 2):
                    continue
                options.append(([b, c], False))
        for gs, scalar in options:
            members = []
            nm2 = nm
            if not scalar:
                nm2 = nm + sum(len(g) - 1 for g in gs)
                if opt["pairlimit"] is not None and nm2 > opt["pairlimit"]:
                    continue
                members = [w for g in gs if len(g) >= 2 for w in g]
                if opt["mate"] and any(mated[w] for w in members):
                    continue
            for w in members:
                mated[w] += 1
            for g in gs:
                groups.append((pair(g[0], P), 2 if scalar else 1))
            if len(gs) == 2:
                uneq.append((pair(gs[0][0], P), pair(gs[1][0], P)))

            def eq(gi, j, cls):
                if gi == len(gs):
                    if ok(cls):
                        step(z + 1, cls, ns + (1 if scalar else 0), nm2)
                    return
                g = gs[gi]
                if j == len(g):
                    eq(gi + 1, 1, cls)
                    return
                A = pair(g[0], P)
                B = pair(g[j], P)
                for flip in (0, 1):
                    c2 = join(join(cls, A[0], B[flip]), A[1], B[1 - flip])
                    if ok(c2):
                        eq(gi, j + 1, c2)

            eq(0, 1, cls)
            if len(gs) == 2:
                uneq.pop()
            for g in gs:
                groups.pop()
            for w in members:
                mated[w] -= 1

    try:
        step(0, list(range(33)), 0, 0)
    except Cap:
        pass
    return stat["nodes"], stat["leaves"]


def full(s, cfg):
    return [(0, 1, 2), (0, 3, 4)][:s] + list(cfg)


BASE = {"pairlimit": 5, "g7": True, "mate": True, "uneq": True, "grp2": True, "m13": True}
RUNS = [
    ("B0 all filters of the report", {}, 10**9),
    ("B1 without m<=13", {"m13": False}, 10**9),
    ("B2 without G7 and without m<=13", {"m13": False, "g7": False}, 10**9),
    ("B3 pairing limit 6 (instead of 5), without G7, m<=13", {"m13": False, "g7": False, "pairlimit": 6}, 1),
    ("B4 pairing limit 7, without G7, m<=13", {"m13": False, "g7": False, "pairlimit": 7}, 1),
    ("B5 no pairing limit, without G7, m<=13", {"m13": False, "g7": False, "pairlimit": None}, 1),
    ("B6 limit 5, places may be paired more than once", {"m13": False, "g7": False, "mate": False}, 1),
    ("B7 limit 5, non-scalar groups need not differ", {"m13": False, "g7": False, "uneq": False}, 1),
    ("B8 limit 5 on the excess, groups of any size at non-scalar blocks", {"m13": False, "g7": False, "grp2": False}, 1),
]
for name, change, cap in RUNS:
    opt = dict(BASE)
    opt.update(change)
    t1 = time.time()
    res = []
    for s in (1, 2):
        nodes = leaves = alive = 0
        for cfg in reps[s]:
            n, l = slope_search(full(s, cfg), opt, cap)
            nodes += n
            leaves += l
            alive += 1 if l else 0
        res.append(f"s={s}: types={len(reps[s])} nodes={nodes} types with a leaf={alive}"
                   + (f" leaves={leaves}" if cap > 1 else ""))
    print(f"{name}: " + "; ".join(res) + f"; {time.time() - t1:.1f} s", flush=True)
print(f"total time {time.time() - T0:.1f} s")
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe. Bei den Läufen mit Abbruch am ersten Blatt ist die Knotenzahl für Typen mit Blatt nur die bis zum Abbruch.

```text
A: s=1 labelled=24360 group=10080 orbits=5 orbit sizes sum=24360 degree histogram (deg2,deg3,deg4)=[((0, 4, 5), 21840), ((1, 2, 6), 2520)]
A: s=2 labelled=78240 group=960 orbits=93 orbit sizes sum=78240 degree histogram (deg2,deg3,deg4)=[((0, 5, 4), 49440), ((1, 3, 5), 27840), ((2, 1, 6), 960)]
A: report file has 98 representatives, they meet 98 distinct orbits of 98
A: wrote 102600 labelled types, time so far 32.9 s
B0 all filters of the report: s=1: types=5 nodes=77158 types with a leaf=0 leaves=0; s=2: types=93 nodes=73739 types with a leaf=0 leaves=0; 4.4 s
B1 without m<=13: s=1: types=5 nodes=77158 types with a leaf=0 leaves=0; s=2: types=93 nodes=73739 types with a leaf=0 leaves=0; 3.8 s
B2 without G7 and without m<=13: s=1: types=5 nodes=77158 types with a leaf=0 leaves=0; s=2: types=93 nodes=73739 types with a leaf=0 leaves=0; 3.7 s
B3 pairing limit 6 (instead of 5), without G7, m<=13: s=1: types=5 nodes=77158 types with a leaf=0; s=2: types=93 nodes=73739 types with a leaf=0; 4.1 s
B4 pairing limit 7, without G7, m<=13: s=1: types=5 nodes=77158 types with a leaf=0; s=2: types=93 nodes=73739 types with a leaf=0; 3.9 s
B5 no pairing limit, without G7, m<=13: s=1: types=5 nodes=77158 types with a leaf=0; s=2: types=93 nodes=73739 types with a leaf=0; 4.0 s
B6 limit 5, places may be paired more than once: s=1: types=5 nodes=906165 types with a leaf=0; s=2: types=93 nodes=4488306 types with a leaf=8; 135.1 s
B7 limit 5, non-scalar groups need not differ: s=1: types=5 nodes=77158 types with a leaf=0; s=2: types=93 nodes=77335 types with a leaf=0; 3.3 s
B8 limit 5 on the excess, groups of any size at non-scalar blocks: s=1: types=5 nodes=445846 types with a leaf=0; s=2: types=93 nodes=387131 types with a leaf=0; 20.8 s
total time 216.0 s
```

## Anhang C — Rechenblock 3: alle beschrifteten Typen, Konikbüschel, Rangzählung

**hergeleitet (Prosa)** — Teil C1 ruft das Steigungsprogramm aus G auf der Datei `alle_typen.txt` aus Block 2 auf (102 600 Zeilen, SHA-256 `d88da42eedeeaceb1ee68d5aca307a22d63c8f46cb752f00a8cbf7faf6fd4efa`; die Datei liegt nicht im Repository, Block 2 erzeugt sie neu). Teil C2 vergleicht für das Büschel aus (G5b) drei Mengen von Parametern über GF(13). Teil C3 kontrolliert die Rangzählung hinter Z3 über GF(101). C2 und C3 sind Kontrollen der Rechnung an zufälligen Daten, kein Rahmen und kein Verfahren. Standardbibliothek, fester Startwert, ein Lauf, zusammen 227 Sekunden. Aufrufe: `python3 block3.py` und `./slopes_final alle_typen.txt 1000000 0`.

```python
# Block 3, parts C2 and C3. Standard library only, exact arithmetic over GF(p), fixed seed.
# C2: the conic pencil of G5b/G5c.  C3: the rank count behind the purity statement (Z3).
import random
from itertools import product

random.seed(20261206)

# ---------------------------------------------------------------- C2
# Pencil Q_(s:t) = s*X*(Z+aX+bY) + t*Y*(Z+cX+dY), base point P* = (X,Y,Z) = (0,0,1).
# F : parameters with a factorisation (Z+alpha X+beta Y)*(sX+tY), found by trying all alpha, beta
# R : roots of s*t*((a-c)*t+(d-b)*s), the cubic (G5c)
# Dz: zeros of the determinant of the Gram matrix of Q (second derivation in the text)
p = 13
params = [(1, t) for t in range(p)] + [(0, 1)]
sizes = {}
trials = 0
while trials < 3000:
    a, b, c, d = (random.randrange(p) for _ in range(4))
    if (a, b) == (c, d):
        continue
    trials += 1
    F, R, Dz = set(), set(), set()
    for s, t in params:
        if any((s * al - s * a) % p == 0 and (s * be + t * al - s * b - t * c) % p == 0
               and (t * be - t * d) % p == 0 for al, be in product(range(p), repeat=2)):
            F.add((s, t))
        if (s * t * ((a - c) * t + (d - b) * s)) % p == 0:
            R.add((s, t))
        m = [[2 * s * a, s * b + t * c, s], [s * b + t * c, 2 * t * d, t], [s, t, 0]]
        det = (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
               - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
               + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))
        if det % p == 0:
            Dz.add((s, t))
    assert F == R == Dz and (1, 0) in F and (0, 1) in F and len(F) <= 3
    sizes[len(F)] = sizes.get(len(F), 0) + 1
print(f"C2: p={p} trials={trials} F=R=Dz in all trials; number of admissible parameters -> count: {sorted(sizes.items())}")

# ---------------------------------------------------------------- C3
# Binary cubics c1, c2 with gcd of degree e, r distinct points of P^1(GF(p)) outside the common roots.
# Matrix with rows (k, quadric monomial q) and columns i: c_k(P_i)*q(P_i).
# Claim used in the text: rank = min(r, 6-e), i.e. only the zero solution for r <= 6-e.
p = 101


def rank(M):
    M = [[x % p for x in r] for r in M]
    k = 0
    for j in range(len(M[0])):
        i = next((i for i in range(k, len(M)) if M[i][j]), None)
        if i is None:
            continue
        M[i], M[k] = M[k], M[i]
        v = pow(M[k][j], -1, p)
        M[k] = [x * v % p for x in M[k]]
        for i in range(len(M)):
            if i != k and M[i][j]:
                f = M[i][j]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[k])]
        k += 1
        if k == len(M):
            break
    return k


def mul(f, g):  # binary forms as coefficient lists, f[i] = coefficient of s^(deg-i) t^i
    h = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            h[i + j] = (h[i + j] + x * y) % p
    return h


def ev(f, P):
    s, t = P
    n = len(f) - 1
    return sum(x * pow(s, n - i, p) * pow(t, i, p) for i, x in enumerate(f)) % p


def coprime(f, g):  # no common root over the algebraic closure <=> Sylvester matrix has full rank
    n, m = len(f) - 1, len(g) - 1
    S = [[0] * i + f + [0] * (m - 1 - i) for i in range(m)] + [[0] * i + g + [0] * (n - 1 - i) for i in range(n)]
    return rank(S) == n + m


pts = [(1, t) for t in range(p)] + [(0, 1)]
table = {}
for e in (0, 1, 2):
    for r in range(3, 9):
        n = 0
        while n < 200:
            g = [1] if e == 0 else [random.randrange(p) for _ in range(e + 1)]
            c1p = [random.randrange(p) for _ in range(4 - e)]
            c2p = [random.randrange(p) for _ in range(4 - e)]
            if not any(g) or g[0] == 0 or not coprime(c1p, c2p):
                continue
            c1, c2 = mul(g, c1p), mul(g, c2p)
            good = [P for P in pts if ev(g, P)]
            P = random.sample(good, r)
            M = [[ev(ck, Q) * ev(q, Q) % p for Q in P] for ck in (c1, c2) for q in ([1, 0, 0], [0, 1, 0], [0, 0, 1])]
            rk = rank(M)
            assert rk == min(r, 6 - e)
            table[(e, r)] = r - rk
            n += 1
print("C3: p=101, 200 trials per case, rank = min(r, 6-e) in all trials")
for e in (0, 1, 2):
    print(f"C3: e={e}: dimension of the solution space for r=3..8: {[table[(e, r)] for r in range(3, 9)]}")
```

**hergeleitet (Prosa)** — Vollständige Rohausgabe beider Aufrufe:

```text
C2: p=13 trials=3000 F=R=Dz in all trials; number of admissible parameters -> count: [(2, 434), (3, 2566)]
C3: p=101, 200 trials per case, rank = min(r, 6-e) in all trials
C3: e=0: dimension of the solution space for r=3..8: [0, 0, 0, 0, 1, 2]
C3: e=1: dimension of the solution space for r=3..8: [0, 0, 0, 1, 2, 3]
C3: e=2: dimension of the solution space for r=3..8: [0, 0, 1, 2, 3, 4]
elapsed=1.102 s
m<=13 filter=0
s=1 doubled=0 incidence=24360 nodes=112383600 equality_leaves=0
s=2 doubled=0 incidence=78240 nodes=69540880 equality_leaves=0
elapsed=225.802 s
```
