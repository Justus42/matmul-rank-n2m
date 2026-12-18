> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 18.12.2026, 21:47
> - Batch: Auftrag claude:msgbatch_01HVcqz72EVmAGqG9Mg1UGTx, abgegeben 18.12.2026, 20:56, fertig 18.12.2026, 21:06
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 56.973 · Ausgabe 114.740 (davon Denken 107.004)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~2,52 US-$ (Eingabe 56.973 × 4 $/M, Ausgabe inkl. Denken 114.740 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, kein Status.

# Ceva-Punkte im Dreiecks- und Umleitungskern: Die Ecktransversalen sind einfarbig, die Schranke 54/11 bleibt

**Ergebnis.** Einen Kandidaten unter 54/11 liefere ich nicht. Ich liefere das Hindernis: Die drei Ecktransversalen eines Atoms verbinden je zwei Sterne derselben Farbe, also kann keine von ihnen einen Kernterm mit zwei alten Sternen des Atoms tragen. Die Kapazität 3q_v tritt deshalb nie auf, und in Astras Klasse (§4.1 mit Bedingung 5) gilt 11r ≥ 54m auch mit Ceva-Punkten. Ich habe nichts mit Programmen gerechnet; „gerechnet“ heißt hier von Hand.

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| In jedem Dreiecksatom haben Ecke X und gegenüberliegender Seitenpunkt A dieselbe Farbe (ebenso Y, B und Z, C). | hergeleitet, §1; am F108-Beispiel von Hand gerechnet | Gegenlesung; Dot kann es für alle 18 Atome ablesen. |
| Lemma (19) gilt in Astras Klasse ohne die Zusatzbedingung „kein Ceva-Punkt“. Die korrekte Schranke mit Ceva-Punkten ist 22r ≥ 108m + 30σ + 15h + 2b, also 54/11. Der Wert 93/19 entfällt. | hergeleitet, §2, relativ zur Gegenlesung von (22) | Keiner innerhalb der Klasse. |
| Bedingung 5 folgt aus der Vervollständigung mit zwei Produkten je Sternrichtung. Auch mit verallgemeinerten „Büschelfarben“ trägt keine Ecktransversale einen Term mit X und A. | hergeleitet, §3 | Gegenlesung der Klassifikation der Atomfärbungen. |
| Eine zweite Farbe am selben Punkt hilft nicht: Sie macht den Ceva-Term zum Ausnahmeterm (ein alter, zwei zusätzliche Sterne), und Überlappung e geht mit +8e in die Schranke ein. | hergeleitet, §4.1 | Die zweite Hälfte gilt nur für gewöhnliche Umleitungen. |
| Menelaus-Geraden (A, B, C kollinear, vierte reine Seite) helfen nicht: Ihre Zahl ist höchstens σ. | hergeleitet, §4.2 | Gegenlesung. |
| Zweite Rangschranke rk Λ_w ≤ 9T + 2d. Schlupffreie Kerne der Klasse haben genau m = 11T/2, n = 6T, d = 3T/2. | hergeleitet, §5 | Gegenlesung; Rangtest am F108 (§6). |
| Fenster: 11k + 15σ + 7,5h + b ≤ m ≤ 11k + 16σ + 9h + 2b. | hergeleitet, §5.3 | Gegenlesung; Abgleich mit den Kernen bei 13 bis 16 und 25. |
| Ein Kern unter 54/11. | offen | Verlangt einen Umbau außerhalb der Klasse, §6. |

---

## 1. Das Farblemma

**übernommen (Anhang 2, §4.1).** Die drei Sterne eines Terms haben verschiedene Farben, und die Farbe hängt nur vom Stern ab.

**hergeleitet.** Sei ein Atom mit Ecken X, Y, Z und Seitenpunkten A auf YZ, B auf XZ, C auf XY gegeben.
- Die Seite XY ist ein reiner Term, also col(X) ≠ col(Y). Ebenso für die anderen Eckenpaare. Die drei Ecken tragen daher alle drei Farben.
- Die Seite YZ enthält Y, Z, A mit drei verschiedenen Farben. Also ist col(A) die dritte Farbe, und das ist col(X).
- Ebenso col(B) = col(Y) und col(C) = col(Z).

Die Ecktransversalen XA, YB, ZC verbinden also je zwei gleichfarbige Sterne. Ein Term mit den alten Sternen X und A verletzt Bedingung 5.

**gerechnet (von Hand, Beispiel aus Anhang 2, §7.1).** Seiten (A₀,B₀,C₀), (A₀,B₁,C₁), (A₁,B₀,C₁). Ecken sind A₀, B₀, C₁. Die gegenüberliegenden Seitenpunkte sind A₁, B₁, C₀. Jedes Paar liegt in derselben Farbklasse.

## 2. Folge für (19) und die Schranke

**hergeleitet.** Sei v ein Umleitungsstern der Farbe κ und t ein Atom.
- Ein Term an v mit t-Komponente hat nach den Bedingungen 3 bis 5 zwei alte Sterne aus P_t, je einen von jeder der beiden anderen Farben.
- P_t enthält genau zwei Sterne je Farbe.
- Zwei verschiedene Geraden durch p_v teilen keinen alten Punkt.

Also gibt es je Paar (v, t) höchstens zwei Geraden, gleichgültig wo p_v liegt. Das ist Dots Zählung aus Anhang 4, §1; sie braucht keine Fallunterscheidung über die Lage von p_v.

**hergeleitet.** Die Lücke in Astras Beweis von (19) ist echt: Es gibt neun Verbindungsgeraden, nicht sechs. Die Aussage (19) gilt in der Klasse trotzdem, weil die drei übersehenen Geraden einfarbige Paare tragen. Die Paare verschiedener Farbe, die nicht auf einer Seite liegen, sind genau (A,B), (B,C), (A,C). Das bestätigt auch den ergänzten Schritt zu (22): Ist L keine Seite von t, dann ist das alte Paar die beiden Seitenpunkte der Farben ≠ κ.

**hergeleitet.** Mit Ceva-Punkten gilt in der Klasse also weiter 11r ≥ 54m. Die Rechnung mit 3q_v und 93/19 setzt Terme voraus, die es in der Bauart nicht gibt.

**hergeleitet (kleine Schärfung).** Alle λ_i an einem Stern v verschwinden auf p_v. Das Ziel von Λ an v ist also p_v^⊥ ⊗ D_v^* und hat Dimension 2 dim D_v. In (23) steht deshalb 2b statt 3b, und (34) wird zu 22r ≥ 108m + 30σ + 15h + 2b.

## 3. Warum Bedingung 5 nicht wegfallen kann

**hergeleitet; Tabelle U1, U2, V1, V2 aus Anhang 3 von Hand abgeglichen.** Schreibt man einen Term als 2×2-Matrix mit Einträgen in K³ ⊗ (K^m)^*, dann gilt

Term_i − (g_i⊗ρ_i)⊗I = g_i⊗s_i⊗M₀ + h_i⊗(−ρ_i)⊗M₁ + (g_i+h_i)⊗(ρ_i−s_i)⊗M₂

mit M₀ = [[0,1],[0,−1]], M₁ = [[0,0],[−1,−1]], M₂ = [[0,0],[0,−1]].
- Die beiden Produkte der Farbe k spannen genau ⟨I, M_k⟩ auf.
- Der Algorithmus ist deshalb genau dann korrekt, wenn die Spannbedingung (3) gilt. Brent-Gleichungen kommen nicht gesondert hinzu.
- „Farbe“ ist die Algebra ⟨I, M_k⟩ am Stern. Zwei Produkte je Richtung reichen nur, wenn alle Terme an dieser Richtung dieselbe Algebra verlangen.

**hergeleitet (Büschelfarben).** Die Linkseigenvektoren von M₀, M₁, M₂ sind {e₂, e₁+e₂}, {e₁, e₁+e₂}, {e₁, e₂}.
- Allgemein parametrisiert ein Term seine Gerade durch u ↦ [A_i u] und wählt drei Parameterpunkte u₁, u₂, u₃ in ℙ¹(K).
- Der Stern bei A_i u₁ braucht die Algebra mit Linkseigenvektoren u₂, u₃. Seine Farbe ist also das ungeordnete Paar {u₂, u₃}.
- Die Standardbauart benutzt nur drei Parameterpunkte. Mit mehr Punkten (|K| groß genug) gibt es mehr Farben.
- Vervollständigung für einen Stern (p, {u,u′}) und Richtung d, mit Dualbasis (u*, u′*): Produkt 1 hat links p·u*ᵀ und rechts u·dᵀ, Produkt 2 hat links p·u′*ᵀ und rechts u′·dᵀ. Für die drei Standardfarben ist das die Tabelle aus Anhang 3.

**hergeleitet (Klassifikation der Atomfärbungen).** Die Seiten haben Parametertripel τ_A, τ_B, τ_C. Die Farbe von X liegt in τ_B ∩ τ_C, entsprechend für Y und Z. Es bleiben zwei Fälle:
- Alle drei Tripel sind gleich. Das ist die Standardfärbung mit Farbe(X) = Farbe(A).
- Die Tripel sind drei der vier Dreier einer Vierermenge {1,2,3,4}. Dann ist X:{1,4}, Y:{2,4}, Z:{3,4}, A:{2,3}, B:{1,3}, C:{1,2}, also Farbe(X) ∩ Farbe(A) = ∅.

Ein Term durch X und A bräuchte zwei Farben mit genau einem gemeinsamen Parameterpunkt. Das tritt in keinem Fall ein. Die Zählung aus §2 (höchstens zwei Geraden je (v, t)) gilt in beiden Fällen, also bleibt 54/11 auch mit Büschelfarben.

**hergeleitet (mehrfarbige Punkte).** Trägt ein Punkt dieselbe Richtung d in zwei Farben, dann ist der nötige Raum dreidimensional und kostet drei Produkte; bei drei Farben vier. Mit e als Zahl der so eingesparten Produkte ist r = n + 2j − e, die Spannbedingung verlangt n + j − e ≥ 3m, und

T = 2k + h + e + 3σ.

Überlappung wirkt wie Schlupf und senkt die Einsparung.

## 4. Zwei naheliegende Umwege

### 4.1 Zweitfarbe am Seitenpunkt

**hergeleitet.** Man kann an den Punkt A einen zweiten Sternindex A′ anderer Farbe legen. Dann gilt:
- A′ ist ein zusätzlicher Stern mit eigenem Relationsraum. Der Term (X, A′, p) hat einen alten und zwei zusätzliche Sterne, ist also Astras Ausnahmetyp (§8.4).
- Dass A′ auf dem Punkt A liegt, spielt keine Rolle mehr. Die Ceva-Lage geht in die Rechnung nicht ein.
- In der Drei-Farben-Bauart trägt ein einfarbiger Stern am Ceva-Punkt höchstens zwei der drei Ecktransversalen. Die dritte hat an der Ecke seine eigene Farbe.
- Für gewöhnliche Umleitungen mit Überlappung wird die Schranke 22r ≥ 108m + 30σ + 15h + 2b + 8e.

**hergeleitet (Reichweite von Dots Befund über F108 hinaus).** Seien v, v′ zwei Umleitungssterne verschiedener Farbe mit q = 1, je zwei gewöhnlichen Termen und demselben Gewicht auf genau zwei Atomen t, t′.
- Die Injektivität von Λ verlangt an jedem Stern: Eine Gerade ist die Nichtseite von t zur Sternfarbe und Seite von t′, die andere umgekehrt.
- Für zwei Farben zugleich folgt: Die Seitenpunkte von t sind die Ecken von t′ und umgekehrt.
- Dann läge X_t auf der Geraden B_tC_t. Das widerspricht der Nichtentartung.

Auf fertige Zwei-Atom-Umleitungspaare lässt sich also in keinem Netz ein Ausnahmeterm setzen. Offen bleiben Gewichte mit drei oder mehr Atomen und zusätzliche Sterne ohne volles gewöhnliches Paar.

### 4.2 Menelaus-Geraden

**hergeleitet.** Farblich erlaubt ist die Gerade durch A, B, C, falls die drei kollinear sind. Das Atom wird dann ein vollständiges Vierseit mit vier reinen Termen. Sei T₄ die Zahl solcher Atome. Die Rechnung aus §5 gibt

2n − 3h ≤ 9T − T₄ + 2d + 2b, also **T₄ ≤ σ**.

Grund: Im Vierseit liegt jedes verschiedenfarbige Punktpaar auf einer Seite. Das Atom hat keine Nichtseite und trägt keinen Transport. Jedes Vierseit-Atom kostet mindestens eine Einheit σ, und σ geht dreifach in T = 2k + h + 3σ ein. Mit (34) folgt 22r ≥ 108m + 28σ + 15h + 2b.

## 5. Eine zweite Rangschranke und die Starrheit der Klasse

### 5.1 Transportzerlegung

**hergeleitet.** Für Atom t und Farbe κ sei N_t^κ die Gerade durch die beiden Seitenpunkte der Farben ≠ κ. Nach §2 ist sie die einzige Nichtseite, auf der ein Stern der Farbe κ einen Term mit t-Komponente tragen kann.

Für die Gruppe aller Umleitungen an v auf L setze y_v = Σ c_{iv} w_i und y_a = Σ c_{ia} w_i, beide in W_{v,L}. Sei P das Bild der reinen Terme. Modulo P ist das Bild der Gruppe:
- an v: λ_L ⊗ y_v;
- für Atome mit L als Seite: −(y_v)_t λ_L am dritten Seitenpunkt;
- für Atome mit L = N_t^κ: (y_a)_t λ_L am einen Seitenpunkt und −(y_a + y_v)_t λ_L am anderen.

Der Anteil mit y_v = 0 liegt im Spann der Vektoren τ_{t,κ} = λ_{N_t^κ} ⊗ (δ_{(a_t,t)} − δ_{(b_t,t)}). Davon gibt es 3T. Λ_w ist auf den reinen Termen injektiv, also dim P = 6T. Damit:

**rk Λ_w ≤ 6T + Σ dim W_{v,L} + 3T ≤ 9T + 2d**, zusätzlich zu Astras 6T + 4d.

**gerechnet.** Am 486er: 9·18 + 2·27 = 216 = 6·18 + 4·27. Beide Schranken sind dort scharf, passend zum gemessenen Rang 216.

### 5.2 Starrheit

**hergeleitet.** Die reinen Transporte (c_{iv} = 0, Koeffizienten +1 und −1 an den alten Sternen) bilden einen Raum der Dimension n − 3T. Sie müssen modulo P injektiv in den τ-Spann gehen. Mit Schlupf heißt das

n − 3T ≤ 3T + 2b + 3h.

Bei σ = h = b = 0 ist n − 3T = d + 3T/2. Astras (25) gibt d ≥ 3T/2, die Transportschranke gibt d ≤ 3T/2. Also

**d = 3T/2, n = 6T, m = 11T/2, r = 27T.**

Schlupffreie Kerne der Klasse haben genau die Steigung 54/11. Der 486er ist ein Vertreter der einzigen schlupffreien Parameterfamilie.

**hergeleitet.** T = 2 schlupffrei (m = 11, r = 54) ist geometrisch unmöglich. Jede Verteilung der sechs Umleitungen verlangt, dass zwei verschiedene Geraden an einem Stern beide gleich N_t^κ sind, oder führt auf den Widerspruch aus §4.1.

### 5.3 Fenster mit Schlupf

**hergeleitet.** Aus (34) und der Transportschranke, mit T = 2k + h + 3σ:

11k + 15σ + 7,5h + b ≤ m ≤ 11k + 16σ + 9h + 2b.

**gerechnet.**

| (m, k) | m − 11k | zulässiger Schlupf |
|---|---|---|
| (99, 9) | 0 | σ = h = b = 0 |
| (98, 9) | −1 | keiner; deckt sich mit Astra §8.3 |
| (21, 2) | −1 | keiner |
| (13, 1) | 2 | σ = h = 0, b ∈ {1, 2} |
| (25, 2) | 3 | σ = h = 0, b ∈ {2, 3} |
| (12, 1) | 1 | σ = h = 0, b = 1 |

**offen.** Ob die zertifizierten Kerne bei 13 bis 16 und 25 zur Klasse gehören, weiß ich nicht. Wenn ja, sagt das Fenster ihre Werte von T und b voraus.

## 6. Nächster Umbau und Daten für Dot

**hergeleitet.** Innerhalb der Klasse bringen Ceva-Punkte, Menelaus-Geraden, Büschelfarben an Dreiecksatomen, Zweitfarben und mehrdimensionale Gewichte nichts. Schlupffrei sind die Bilanzen fest: n = 3T + (d + 3T/2) und m = d + 4T. Unter 54/11 heißt d < 3T/2, also mehr als zwei nichtreine Terme je zusätzlicher Gewichtsdimension.

**offen. Zwei Stellen bleiben:**
1. **Nichtreine Terme mit zwei oder drei zusätzlichen Sternen.** Sie brauchen zusätzliche Sterne verschiedener Farbe auf einer gemeinsamen Geraden, deren Gewichtsräume sich schneiden. Nach §4.1 geht das nur mit Gewichten auf mindestens drei Atomen oder mit Sternen ohne volles gewöhnliches Paar. Eine Kapazitätsschranke für diese Klasse habe ich nicht.
2. **Atome, die keine Dreiecke sind, mit Büschelfarben.** Die Farben nach §3 lassen Konfigurationen zu, die keine Drei-Färbung haben, etwa die Desargues-Konfiguration (Punkte als Paare, Geraden als Tripel aus fünf Parameterpunkten, |K| ≥ 4). Ob das dichter wird, ist nicht untersucht.

**hergeleitet (allgemeines Kriterium für die Suche).** Die Daten sind: Terme mit A_i und Parametertripel, Sterne mit Punkt und Farbe, ein Relationsraum D ⊂ Kⁿ der Dimension T. Schlupffrei muss gelten:
- Σ_v dim D|_{I_v} = n + 3T/2;
- Λ ist injektiv (gleichwertig zu (3)).

Dann ist m = n − T/2 und r = 5m − T/2. Das Ziel ist n < 6T. Kleinste Fälle: T = 4 mit 17 ≤ m ≤ 21; T = 6 mit 22 ≤ m ≤ 32. Die unteren Grenzen kommen aus 5r ≥ 24m + 7.

**Lineare Tests am F108 (Dot):**
- **Farblemma:** Für alle 18 Atome liegen Ecke und gegenüberliegender Seitenpunkt in derselben Farbklasse.
- **Transport:** Die 54 Vektoren τ_{t,κ} sind modulo P unabhängig (Rang 54), und die 54 reinen Transporte treffen genau diesen Raum. Der Rest des Bildes hat Rang 54 = 2d.
- **Fenster:** Für die Kerne bei 13 bis 16 und 25 die Werte T, d, b, σ, h bestimmen und mit §5.3 vergleichen.

## 7. Abbruch

**hergeleitet.** Das Hindernis ist benannt. Die erhöhte Kapazität lässt sich nicht ausschöpfen, weil sie in der Bauart nicht entsteht. Für Kerne mit Ceva-Punkten bleibt 54/11 die Schranke, schlupffrei sogar als Gleichheit.

**offen.** Eine Aussage über R_K(m) außerhalb der Klasse folgt daraus nicht. Die Herleitungen in §§3 bis 5 sind nicht gegengelesen.

---

## Nachrechnung (Begleitchat)

**gerechnet (von Hand).**
- **Farblemma §1:** Die Seite YZ trägt drei verschiedene Farben, nämlich die von Y, Z und A. Die Ecken tragen alle drei Farben. Also ist col(A) = col(X). Das stimmt.
- **Zweite Rangschranke §5.1 am 486er:** 9T + 2d = 162 + 54 = 216 = 6T + 4d = rk Λ (Opus, `opus-gegenlesung-kapazitaet.md`). Das stimmt.
- **Fenster §5.3:** Die Zeile (98, 9) gibt m − 11k = −1. Das stimmt mit Astra §8.3 überein.

Die Klassifikation der Büschelfarben (§3), die Transportzerlegung (§5.1) und die Starrheit (§5.2) sind nicht gegengelesen. Kosten laut Bridge-Schätzung etwa 2,52 US-$.
