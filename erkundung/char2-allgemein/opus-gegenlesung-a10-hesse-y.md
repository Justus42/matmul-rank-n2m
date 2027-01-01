Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dot, A₁₀ bei L = 18 – Hesse-Rest (Sätze O, T, I, D3, C, Q4, Test R)

[Ü] Leser: Claude Code (Opus) nach [Auftrag](auftrag-opus-gegenlesung-a10-hesse-y.md), 01.01.2027. Kein Lean, keine Fremdmodelle, keine Subagenten. Drei Rechenblöcke, jeder unter einer Minute. Lesestand `main` bei `1623d26c74609a3b78d7b7a4a56be92978b74945` (Merge #2252). Dots Lesestand ist `3efaceab` (#2250). Die Eingangsdateien habe ich in der Fassung meines Lesestands gelesen.

[Ü] Gelesen: [Dots Bericht](chatgpt-a10-hesse-y.md) vollständig, dazu `run.sh`, `uniform.py`, `point_cert.py` und die Referenzen im Ordner [chatgpt-a10-hesse-y/](chatgpt-a10-hesse-y/). `points.py`, `u8.py` und `point_test.py` habe ich laufen lassen, aber nur überflogen. Aus den Eingängen:
- U §§2.1–2.5 und §3.1, also (4)–(20);
- AF §§3.1–3.2 ((18)–(21)) und §§4.1–4.2 ((28), (29));
- die Defektträger-Datei §§3.1–3.2 ((D1)–(D5));
- die Landkarte, nur Tabelle §1 und §6.1, für die Reichweite C18-8/9;
- meine [Gegenlesung von BH](opus-gegenlesung-a10-basisstellen.md) (#2248) und die Tabelle meiner [Gegenlesung der Defektträger-Datei](opus-gegenlesung-a10-defekttraeger.md).

AL habe ich nicht erneut gelesen. Dot benutzt daraus nichts, was über AF und U hinausgeht. Die Profilreduktion gehört nicht zum Auftrag.

[Ü] Offenlegung nach Regel 12: Am Ende von `LOG.md` steht die Notiz des Begleitchats zu dieser Lieferung (Nachlauf Rückgabecode 0, 22 s, gleich) und die Vergabe dieses Auftrags. Ein inhaltliches Urteil zu den Sätzen steht dort nicht.

Kennzeichnung: [H] hergeleitet (von mir), [N] nachgerechnet (Programm), [Ü] übernommen, [V] vermutet.

## Teil 1: Urteil

### 0. Übersicht

[H] Ich habe keinen Fehler gefunden, der eine Aussage kippt. Wo „mit Präzisierung“ steht, fehlt im Text ein Zwischenschritt, oder eine Zählung ist so nicht schlüssig, wird aber mit einer anderen Zählung richtig. Ich ergänze jeweils den Schritt (§§1–8).

| Gegenstand | Urteil | Kurzbegründung |
|---|---|---|
| Notation, (1), V₀ und V̄ (Dot §0) | **trägt** | (1) folgt aus U (19), (20) und der Blocktreue. V₀ ⊆ 𝒱 wegen der Eichung F_i·h₀ = 0. Der Kern des Weglassens des h₀-Teils ist genau V₀, also dim V̄ = 13. |
| Satz O, Zertifikat über ℤ[w], Ausnahme F₄ | **trägt** | Zwölf maximale Masken, Normen nur mit 2 und 3, F₄ direkt. Die Maskenerhaltung in char ≠ 3 schließt auch zusammenfallende Geraden aus (§1). Unabhängig nachgerechnet in acht Körpern, in zufälligen Koordinaten und für jeden Punkt der Ebene. |
| Satz T: drei reine Kernrichtungen, nichtkonkurrentes Dreieck | **trägt mit Präzisierung** | Die Zählung „genau drei“ steht nicht im Text. Aus dem Θ-Rang 11 folgt e + p = 3 und die Unabhängigkeit der drei Normalen (§2.1). |
| Satz T, Schranke (2) und (T) | **trägt** | O_P bildet auf V̄ ab und enthält die reinen Räume der Seiten, die P meiden. pr_P(O_P) ⊆ D_P^+ nach (1). |
| Satz I, einschließlich Koinzidenzausschluss und Zählung 24 → 20 | **trägt** | An jeder Basisstelle liegen drei echte Geraden verschiedener Richtung. Nur gleichgerichtete Paare teilen einen Block, höchstens vier. |
| Satz D3, §§4.1–4.4 | **trägt** | Reinheit außerhalb C, Koinzidenzausschluss an den zwei Basisstellen der Sondergeraden, zwei Punkte auf L′. |
| Satz D3, §4.5, Fall „C keine Seite“ | **trägt** | 26 − b − s − c ≥ 20. Die Zählung ist blockweise und schlüssig. |
| Satz D3, §4.5, Fall „C Seite“ | **trägt mit Präzisierung** | Erstens ist hier zwingend b = 3. Zweitens folgen die „3 reinen Dimensionen auf C“ nicht blockweise, denn auf C können mehr als drei Blöcke liegen. Richtig ist dim ⊕_{P∈C} X_P ≥ dim ρ(⊕_{P∈C} X_P) + 3 ≥ 6 + 3. Das Ergebnis 27 − b − s ≥ 21 bleibt (§4.6). |
| Satz C | **trägt mit Präzisierung** | Der Dreipunktfall (zwei markierte Richtungen) ist knapp begründet. Ausgeschrieben in §5. |
| Satz Q4 | **trägt mit Präzisierung** | 30 Viererkappen stimmen (70 − 40). Auch bei r_H = 1 liegt P_* nicht in K, das steht nicht im Text. |
| Test R, Zertifikat für das u = 8-Modell | **trägt** | (R) folgt aus (1). Das Nullstellensatz-Zertifikat wird durch Polynommultiplikation direkt bestätigt. Es gilt nur für die festen Daten, wie Dot sagt. |
| Resttafel §7 | **trägt** | Jede Zeile „fällt“ ist durch O, T, I, D3 oder (D1) gedeckt. Die offenen Zeilen stimmen mit der Reichweite der Sätze überein. |

[N] `run.sh` (in einer Kopie des Ordners, `PYTHONSAFEPATH=1 sh run.sh`): Rückgabecode 0, Laufzeit 10,1 s. Alle 15 SHA-256-Einträge OK, alle fünf Referenzen bytegleich (`uniform`, `points`, `u8`, `point_test`, `point_cert`), Ausgabe „All references identical.“

[N] Eigene Kontrollen (Anhang): `omit_rank.py` 6,8 s, `cert_spot.py` 0,1 s, ohne Abweichung.

### Woher „dim D ≤ 1“ kommt

[Ü/H] U (9) gibt u_Ω = 9 − dim D. U (15) gibt 3u_Ω ≥ 22, also u_Ω ≥ 8 und dim D ≤ 1. In (15) gehen ein:
- (13): Σδ_β = 20 − u_Ω;
- (14): m_β ≥ 3δ_β, aus der echten Brent-Identität;
- |Y| = 38.

(9) stützt sich auf (4), S^(1) = J, und auf (8). Diese Herleitung ist in U für 2 ≠ 0 geführt (U8, U9). Für char 2 (C18-8, C18-9) ist sie nach der Landkarte §6.1 ein Transferkandidat und nicht abgeglichen.

[H] In Dots Sätzen geht dim D ≤ 1 nur über die Form (1) ein, also D = Fk bzw. D = 0. Die Herleitung von (1) aus U (19) ist charakteristikfrei: A_n z ∈ D, ohne Division.

[H] Alle Aussagen für char 2 sind daher relativ zum Transfer von U (9), (15) und der Blockzerlegung 𝒱 = ⊕X_P. Dot sagt das in §0 selbst. In der Tabelle von Dots Kopf stehen aber „alle char ≠ 3“ (D3) und „auch char 2“ (O). Für O ist das unbedingt richtig, denn O ist eine reine Rangaussage über die Hesse-Pfade. Für T, I, D3, C und Q4 gilt es nur relativ zu diesem Eingang.

## 1. Satz O

[H] **Rahmen.** 𝒱 = 𝒳^⊥ (AF §3.1). Das sind die symmetrischen Tensoren in A⊗A⊗H ⊕ A⊗G₀ mit den zwei gemischten Bedingungen μ_j(P⊗(P⊗h,x)) = F_j(P)·h − ℓ_j(P)x, also Dimension 18 + 3 − 2 = 19. Nach der Eichung F_j·h₀ = 0 verschwinden beide μ_j auf Sym²(A)⊗h₀, also V₀ ⊆ 𝒱. Der Kern des Weglassens des h₀-Teils ist 𝒱 ∩ (A⊗A⊗h₀ ⊕ 0) = V₀. V̄ ist der 13-dimensionale Raum der symmetrischen Tensoren in A⊗A⊗(H/h₀) ⊕ A⊗G₀ unter den zwei Bedingungen. Sie sind unabhängig, weil ihre G₀-Teile ℓ₁, ℓ₂ es sind.

Ein Rang 13 der Pfadzeilen heißt daher Gleichheit mit V̄. Eine Eichung F_i ↦ F_i + ℓ_iB mit B·h₀ = 0 wirkt als lineare Abbildung a⊗c⊗h ↦ a⊗c⊗h + a⊗B(c)h auf dem ganzen Raum und ändert keine Ränge.

[H] **Normalform.** Dots F₁, F₂ erfüllen X₂F₁ − X₁F₂ = (f, g) mit (x,y,z) = (X₁, X₀, X₂ − X₀). Ich habe beide Komponenten von Hand nachgerechnet. Auf x + uy + vz = 0 ist f = 3uv·xyz, also verschwindet f − 3uv·g. Die vier Richtungen (0:1), (1:−3), (1:−3w), (1:−3w²) sind in char ≠ 3 paarweise verschieden, in char 2 sind es (0:1), (1:1), (1:w), (1:w²).

Die Basis a = (−u₁,u₀,0), b = (−u₂,0,u₀) ist zulässig, weil u₀ ∈ {1, −1, u−v} eine Norm aus {1, 3} hat. Aus ℓ₁(a) = ℓ₂(b) = u₀ und ℓ₁(b) = ℓ₂(a) = 0 folgen x = F₁(a)h′ und y = −F₂(b)h′ nach Skalierung von h mit u₀, wie Dot schreibt.

[H] **Masken.** Ein Punkt liegt auf 0, 1, 2 oder 3 der acht Geraden. Die zwölf maximalen Masken sind die acht Basisstellen (je drei Geraden) und die vier Zweifachstellen (je zwei gleichgerichtete Geraden). Der Off-Spann ist monoton, also genügen diese zwölf.

Dot begründet die Erhaltung der Masken in char p ≠ 3 mit den 48 nichtverschwindenden Tripeldeterminanten. Das schließt auch aus, dass zwei Geraden mod p zusammenfallen: Dann verschwänden alle Tripel, die sie enthalten, auch solche, die in char 0 nicht null sind. Das fehlt im Text, folgt aber aus demselben Befund. Der Normschluss ist richtig: Ist p kein Teiler von N(α), so ist α unter jedem Homomorphismus ℤ[w] → F mit char F = p ungleich null. Für die Masken mit 2 | N prüft `uniform.py` den Rang in ℤ[w]/2 = F₄. Das deckt jede Erweiterung ab.

[N] **Eigene Kontrolle** `omit_rank.py`, unabhängig von Dots Koordinaten und Formeln:
- Das Hesse-Büschel wird mit einer zufälligen projektiven Abbildung bewegt.
- ℓ₁, ℓ₂ sind eine zufällige Basis der Linearformen durch P_*, die H′-Basis wird zufällig gemischt.
- F₁, F₂ entstehen als Lösung des linearen Systems ℓ₂F₁ − ℓ₁F₂ = κ.
- Die echten Geraden werden über alle Geraden des Körpers aus dem 6×5-System von AF §4.2 bestimmt.
- Jede Pfadzeile muss die Koszul- und die beiden gemischten Bedingungen erfüllen.
- Der Off-P-Rang wird für **jeden Punkt** von P²(F_q) gerechnet, nicht nur für die Masken.

Ergebnis für F₄, F₁₆, F₆₄, F₇, F₁₃, F₁₉, F₂₅ und F₃₁, je zwei Zufallskoordinaten:
- 8 echte Geraden, keine durch P_*, lokaler Lösungsraum je 2-dimensional (⟨h′, h₀⟩);
- Gesamtrang 13;
- Off-P-Rang 13 an allen Punkten;
- Punktverteilung nach Zahl der Geraden: 8 Dreifach- und 4 Zweifachstellen in jedem Körper.

Dieselbe Rechnung bestätigt die Inzidenzfakten, die T, I und D3 benutzen (§3, §4).

## 2. Satz T

### 2.1 Drei reine Kernrichtungen, nichtkonkurrentes Dreieck

[H] Dots Text sagt „genau drei zusätzliche unabhängige Kernrichtungen“ ohne die Zählung. Sie lautet so.

Gruppiere die elf Ω-Stellen nach Rohgeraden. Auf einer Geraden L mit fester Basis (a,b) ist die Θ-Zeile linear in h: n⊗h ist linear, und x, y, B(b,a)·h sind linear in h, weil G eindeutig ist. Ein Basiswechsel multipliziert die Zeile mit der Determinante. Nach der Eichung hat eine Stelle mit h = h₀ die Werte x = y = 0 und θ = 0, ihre Zeile ist (n_L⊗h₀, 0, 0).

- Eine echte Gerade L_i hat den lokalen Raum ⟨h′_i, h₀⟩. Ihre Zeilen liegen in ⟨r_i, n_i⊗h₀⟩, also trägt sie höchstens zwei unabhängige Stellen. (BH (H1): höchstens eine Richtung mod K₀ je Rohgerade.)
- Eine nicht echte Gerade trägt nur h ∈ K₀, also höchstens eine Stelle (Zeile n_L⊗h₀). Das gilt auch für die Sondergeraden durch P_*, weil bei r = 2 ker F₁(P_*) ∩ ker F₂(P_*) = K₀ ist.

Modulo E₀ = K³⊗h₀ hat jede echte Gruppe Rang ≤ 1. Aus Rang 11 folgt: Alle acht echten Geraden tragen Stellen, und E₀ liegt im Zeilenraum. Seien e die echten Gruppen mit zwei Stellen und p die reinen Gruppen. Dann ist 8 + e + p = 11, also e + p = 3.

Der Zeilenraum wird von acht Zeilen r_i (eine je echter Gerade) und den drei Vektoren n_{E_j}⊗h₀ erzeugt: bei Doppelbelegung als Differenz, sonst als die reine Zeile selbst. Elf Erzeugende eines 11-dimensionalen Raums sind unabhängig. Also sind n_{E₁}, n_{E₂}, n_{E₃} unabhängig: drei verschiedene, nicht konkurrente Geraden.

[H] **Reine Pfadräume.** Der Pfadraum einer Stelle ist das Bild von Sym²(L) unter P² ↦ P⊗Q_h(P) mit Q_h(P) = (P⊗h, G_h(P)), und die Abbildung ist linear in h. Das folgt aus AF (19): (sa+tb)⊗(sq−tp) = s²z + st·l + t²n^row. Bei Doppelbelegung mit h₂ = c·h₁ + d·h₀, d ≠ 0, ist Φ_{h₀} = (Φ_{h₂} − c·Φ_{h₁})/d. Wegen G_{h₀} = 0 ist das Bild Sym²(E)⊗h₀ mit Ergänzung null. Die Basiswahl ändert das Bild nicht.

Die drei Räume Sym²(E_j) spannen Sym²(A) für nichtkonkurrente E_j, auch in char 2: In Koordinaten mit E_j = {X_j = 0} liefern sie alle sechs Monome.

### 2.2 Schranke (2) und (T)

[H] O_P enthält die Pfadräume aller Stellen, deren Rohgerade P meidet. Für die echten unter ihnen ist das Bild in V̄ das feste C̄_i: Bei h = c·h′ + d·h₀ mit c ≠ 0 ist Φ_h ≡ c·Φ_{h′} mod V₀. Nach O ist O_P → V̄ surjektiv. Dazu kommt O_P ∩ V₀ ⊇ Σ_{j: P∉E_j} Sym²(E_j)⊗h₀, der Reihe nach von Dimension 6, 5 und 3. Das ergibt (2).

Nach (1) liegt pr_P(C_ω) in D_P^+ für jede Stelle mit P ∉ L_ω, und D_P^+ ⊆ X_P wegen der Blocktreue. Da pr_P: 𝒱 → X_P surjektiv ist, gilt dim X_P − dim pr_P(O_P) ≤ 19 − dim O_P. Das ist (T).

## 3. Satz I

[H] Im zweiten Fall annulliert ρ∘pr_P den Raum O_P, also dim ρ(X_P) ≤ 0, 1, 3 in den drei Lagen, auch für P ∈ K. Jede Stelle auf einer echten Geraden L hat ρ(C_ω) = Sym²(L)⊗h′_L, und die Anteile abseits L_ω verschwinden unter ρ.

Ist L keine Seite, trifft L das Dreieck in höchstens drei Punkten. Sym²(L) braucht drei verschiedene, also keine Ecke. Die eindeutige Entwicklung in der Basis P_j² erzwingt den Anteil P_j²⊗h′_L an jedem der drei Punkte.

[H] **Koinzidenz.** [N] bestätigt: Jede der acht Basisstellen liegt auf genau drei echten Geraden mit drei verschiedenen Richtungen und auf einer Sondergeraden. Ist L eine Seite, so gilt an jeder ihrer drei Basisstellen B mit den beiden anderen echten Geraden M₁, M₂:
- Keine von ihnen ist Seite: Beide brauchen B. Ist B eine Ecke, laufen sie durch eine Ecke. Sonst ist der Block 1-dimensional, es werden aber zwei Richtungen gebraucht.
- Genau eine ist Seite: Dann ist B eine Ecke, und die andere läuft hindurch.
- Beide sind Seiten: Dann gehen drei Seiten durch B, also wären sie konkurrent.

Also ist an jeder der drei Basisstellen eine der zwei übrigen Seiten beteiligt. Eine Gerade ≠ L trifft L nur einmal, zwei Seiten reichen für drei Stellen nicht. Der Schluss trägt.

[H] **24 → 20.** Jede der acht Geraden hat drei Nicht-Ecken-Punkte mit dim ρ(X_P) ≤ 1 und fester Richtung h′_L. Zwei Geraden können einen Punkt nur bei gleicher Richtung teilen. Das sind die vier Klassenpaare, je mit einem Schnittpunkt. Drei Geraden durch einen Punkt gibt es nur an Basisstellen, und dort sind die Richtungen verschieden. Also gibt es mindestens 24 − 4 = 20 verschiedene Punkte mit ρ(X_P) ≠ 0, und Σ d_P ≥ 20 > 19.

[H] **Reichweite.** D = 0 fällt unter den ersten Fall, denn (1) mit k = 0 setzt alle Anteile abseits der Geraden null. Das deckt U9 und, relativ zum Transfer, C18-9 ganz.

## 4. Satz D3

### 4.1 Kollinearität und Richtung (Dot §4.1)

[H] Das ist (D1) und DT §3.2 für k′ ∈ {k, Tk, Nk}: Alle liegen in ker π₀ mit Träger in K, wegen D = ker B und der Blocktreue. Ist h(k′) ∈ K₀, verlangt die Interpolation ℓ_i|_C·G ≡ 0, also G = 0 und k′ = 0. Das deckt auch Tk = 0 ab.

Ist eine H′-Richtung ≠ 0, so gilt F_i|_C·h = ℓ_i|_C·G auf ganz C. Liegt P_* auf C, gibt die Auswertung dort F_i(P_*)·h = 0, also h ∈ K₀ (r = 2). Also ist C eine der acht gewöhnlichen Geraden. Nach BH §5.4 sind die Geraden, die ein Büschelmitglied teilen, genau die zwölf AG(2,3)-Geraden. Die Richtung ist dann die eindeutige Klasse h_c der Geraden C.

### 4.2 Reinheit außerhalb C (Dot §4.2)

[H] Sei L eine Fremdgerade, die keine Seite ist. Der Pfad von L hat H′-Teil σ⊗h′_i mit σ ∈ Sym²(L). Seine Anteile, nach Punkten sortiert:
- an den P_j ∉ C: c_j·P_j²⊗(h′_i + a_j·h_c);
- an einem P_j ∈ C: P_j²⊗η_j;
- an K-Punkten abseits L: Vielfache von P²⊗h_c mit P ∈ C;
- anderswo: null nach (T).

Die h′_i-Koordinaten der drei Anteile sind die Koordinaten von σ in der Basis P_j², laufen also über ganz F³. Die h_c-Koordinate ergibt Σ_{P_j∉C} a_j·c_j·P_j² ∈ Sym²(C). Ein Einheitsvektor c und die Kontraktion mit einer Form, die C annulliert, geben a_j = 0, auch in char 2.

Die Zusatzreinheit an einem Schnittpunkt in K stimmt: Dann ist s = 0 für alle Stellen auf L, der Pfad sitzt auf L allein, und die Entwicklung ist eindeutig.

### 4.3 Koinzidenzausschluss (Dot §4.3)

[H/N] Die Klasse von C ist ein Dreieck des Büschels: C, L′ und die Sondergerade S_C. Es zerlegt die neun Basispunkte, also liegen auf S_C genau P_* und zwei Basisstellen B₁, B₂ außerhalb C ∪ L′. Durch B_k laufen drei echte Geraden, alle Fremdgeraden, denn die Gerade durch B_k und P_* ist S_C selbst. Keine Fremdgerade enthält B₁ und B₂, denn B₁B₂ = S_C. Also wird jede der sechs genau einmal getroffen. [N] bestätigt beides in allen acht Körpern.

Die Dreifallunterscheidung an B_k ist dieselbe wie in Satz I. Dort wird die Reinheit aus §4.2 benutzt (B_k ∉ C). Die Begründung für L′ ist richtig: Ihre drei Basisstellen liegen außerhalb C, an jeder liegen L′, eine Sondergerade einer anderen Klasse und zwei Fremdgeraden.

### 4.4 Zwei Punkte auf L′ (Dot §4.4)

[H] Die Anteile auf C liegen in Sym²(C), also ist die Summe der Anteile auf C gleich σ − (Anteile auf L′∖C), und das liegt in Sym²(C) ∩ Sym²(L′) = F·Q², mit Q = L′ ∩ C. Auf L′∖C sind also mindestens zwei Punkte mit h_c-Anteil nötig. Sie liegen auf dem Dreieck (sonst X_P = 0, da P ∉ K).

Dot sagt nicht ausdrücklich, dass einer davon eine Ecke R sein darf, denn L′ braucht keine drei Dreieckspunkte. Das schadet nicht: An R zählt §4.5 die reine Dimension zusätzlich zur ρ-Dimension, und d_R ≥ dim ρ(X_R) + dim(X_R ∩ ker ρ).

### 4.5 Fall „C keine Seite“

[H] Ecken abseits C: R²⊗h₀ liegt in beiden reinen Seitenräumen durch R. Die Anteile abseits E_a und abseits E_b liegen nach (1) in K. Also sitzt außerhalb K nur ein Anteil bei R. Er ist ≠ 0, weil R² ∉ Sym²(C), und sein ρ-Teil ist 0, weil R²⊗η ∈ Sym²(C)⊗H′ nur mit η = 0 geht. Das ist eine blockweise reine Dimension an R, unabhängig von der ρ-Dimension.

Fremdgeraden treffen C in Basisstellen. Eine davon zählt genau dann, wenn sie auf dem Dreieck liegt, daher 2b. Gleichgerichtete Fremdpaare gibt es drei, also s ≤ 3. Auf C ist Σ dim ρ(X_P) ≥ b + b_K + (3 − b_K). Das ist blockweise richtig: An B ∈ K sind nach §4.2 beide Fremdrichtungen rein, und an den übrigen K-Punkten ist ρ(k′_P) ≠ 0. Bei c = 1 ist die Ecke auf C keine Basisstelle, sonst liefen Fremdgeraden durch eine Ecke. Also b ≤ 1.

Alle Zählposten sitzen an paarweise verschiedenen Punkten oder sind ρ- und reine Anteile desselben Blocks. Damit dim 𝒱 ≥ 26 − b − s − c ≥ 20. Trägt.

### 4.6 Fall „C Seite“ – Präzisierung

[H] **(a)** Ist C eine Seite, trifft jede Fremdgerade (keine Seite) C in einer Basisstelle. Die liegt auf dem Dreieck, ist also einer ihrer drei Punkte. Daher ist **b = 3 zwingend**. Dots allgemeines b schadet nicht.

[H] **(b)** Dot zählt auf C „b + 3 projizierte“ und „3 reine Dimensionen“ getrennt. Blockweise ist das nicht begründet. C⁰_C = Sym²(C)⊗h₀ liegt in U := ⊕_{P∈C} X_P und hat ρ = 0 als **Summe**. Auf C können aber mehr als drei Blöcke liegen, auf einer Seite ist jeder Punkt Dreieckspunkt, und dann sind die P² abhängig. Die Einzelanteile müssen nicht ρ-frei sein.

Richtig ist mit ρ_Σ = Σ_P ρ∘pr_P auf U:

  dim U = dim ρ_Σ(U) + dim ker(ρ_Σ|_U) ≥ dim ρ_Σ(U) + 3.

Ferner ρ_Σ(U) = Sym²(C)⊗H′:
- Die drei K-Punkte liefern P²⊗h_c, zusammen Sym²(C)⊗h_c.
- Die drei Basisstellen von C liefern je einen Anteil B²⊗η_B mit η_B ∉ F·h_c. Den braucht jede der beiden Fremdgeraden dort, denn modulo h_c ist ihr Anteil ≠ 0.

Also dim U ≥ 6 + 3 = 9. Das ist genau Dots Zahl b + 3 + 3 bei b = 3. Mit der einen Ecke abseits C und den zwei Punkten auf L′ folgt wie bei Dot dim 𝒱 ≥ (18 − 6 − s) + 9 + 2 + 1 = 24 − s ≥ 21. Die Aussage trägt, die Zählung auf C ist so zu lesen.

[H] **Nachsatz zu Dots Erweiterung auf größeres K.** Der Schlusssatz von §4.5 („gilt auch für größere K auf C …“) setzt voraus, dass C eine gewöhnliche Gerade der Klasse h_c ist. Das steht als „dieser gewöhnlichen Geraden“ im Text. Ohne diese Annahme folgt es für |K| ≥ 4 nicht aus §4.1, denn die Interpolation über die eindeutige Relation fehlt dann.

## 5. Satz C

[H] Sei L ≠ C eine echte Gerade, keine Seite. Modulo Sym²(C)⊗H′ verschwinden alle Anteile abseits L (sie liegen in K ⊂ C) und alle abseits des Dreiecks. Der Quotient Sym²(L)/F(L∩C)² ist 2-dimensional. Zwei Unterfälle:

- **Zwei Dreieckspunkte abseits C.** Ihre Quadrate sind eine Basis des Quotienten. Die Entwicklung erzwingt genau die Richtung h′_L an beiden, gleich welche Blockdimension vorliegt, auch an einer Ecke.
- **Drei Punkte abseits C**, also keine Ecke und d ≤ 1. Sei Γ ⊆ F³ der Raum der Koeffizienten (c_j), die der Pfadraum durchläuft. Γ bildet surjektiv auf den 2-dimensionalen Quotienten ab. Modulo h′_L gilt Σ_j c_j·t_j·P̄_j² = 0 für alle c ∈ Γ, mit t_j ≠ 0 genau an den nicht h′_L-gerichteten Punkten.
  - Bei einem solchen Punkt ist c_j = 0 auf Γ, die anderen zwei tragen h′_L.
  - Bei zweien verschwinden beide c_j, und Γ wäre höchstens 1-dimensional im Bild.
  - Bei dreien liegt Γ im 1-dimensionalen Kern.

  Die letzten beiden Fälle sind Widersprüche, also mindestens zwei Punkte mit genau h′_L. Das ist Dots Argument, ausgeschrieben.

[H] **Zählung.** An Nicht-Ecken abseits C sind die Blöcke 1-dimensional (P ∉ K), es teilen nur Klassenpaare: höchstens vier, bzw. drei, wenn C echt ist. An einer Ecke R abseits C mit drei verschiedenen Markierungen ist dim ρ(X_R) ≥ 2, und die reine Dimension aus §4.5 gibt d_R ≥ 3. Das braucht nur K ⊂ C und R ∉ C, beides gilt. Mit |K| Blöcken auf C folgt 2n − 4 + |K| ≤ 19, also |K| ≤ 7 bzw. ≤ 8. Trägt.

## 6. Satz Q4

[H] Die Relation ist eindeutig mit allen λ_P ≠ 0, weil keine drei Punkte kollinear sind. Aus Σ P⊗h_P = 0 folgt (h_P) ∈ F·λ⊗H.

- **r_H = 2:** An jedem P ∈ K enthalten die h-Teile von X_P zwei Richtungen mod K₀. Also κ(P) = 0, und P ≠ P_*, weil dort h ∈ K₀. Die Zahl 30 stimmt: 70 Vierermengen aus acht Punkten, davon 8 · 5 = 40 mit einer Dreiergeraden. Zwei Dreiergeraden bräuchten fünf Punkte. Kollinear in P² heißt hier kollinear in AG(2,3), denn durch zwei Basisstellen geht eine der zwölf Geraden.
- **r_H = 1, h_c keine Klassenrichtung:** S_K = ⟨P²⟩ hat als Annihilator unter der vollkommenen Paarung Quadrikformen ↔ symmetrische Tensoren (⟨q, Q⊗Q⟩ = q(Q), charakteristikfrei) das Kegelschnittbüschel durch K. Dessen Grundort sind genau die vier Punkte. Also liegt Q² ∈ S_K nur für Q ∈ K. Das ersetzt Sym²(C) in §4.2 wörtlich. Der Koinzidenzausschluss nutzt eine Basisstelle der Seite außerhalb K, die es gibt, weil höchstens zwei K-Punkte auf einer Geraden liegen. Die Zählung 24 − 3b stimmt.

[H] **Präzisierung.** Auch bei r_H = 1 ist P_* ∉ K, denn λ_{P_*} ≠ 0 würde an P_* ein h ∉ K₀ verlangen. Dot sagt das nur für r_H = 2. Für die Zählung „vier H′-Blöcke auf K“ wird es gebraucht.

## 7. Test R und das u = 8-Zertifikat

[H] Für P ∈ K und P ∉ L_ω gibt (1) z_{ω,P} = u_ω·k_P, l_{ω,P} = u_ω·T_Pk_P und n_{ω,P} = u_ω·N_Pk_P. Eine Relation unter den Pfadvektoren der Stellen in J, projiziert auf X_P und mit ψ ausgewertet, gibt (R). Eine Relation unter einer Teilmenge (den acht echten Pfaden) ist eine Relation unter J, also dürfen die reinen u weggelassen werden.

Die acht echten Pfade im Modell spannen 13 Dimensionen, 24 − 13 = 11 Relationen. Das ist die 11×8-Matrix.

[H] `point_cert.py`: Achtminoren haben Gesamtgrad ≤ 8. Die Interpolation auf dem 9×9-Gitter ist exakt. Die Darstellung 1 = Σ m_i·Minor_i wird durch Ausmultiplizieren bestätigt. Damit gibt es über dem Abschluss von F₁₃ keine gemeinsame Nullstelle, und der Spaltenrang ist überall 8.

[N] Stichprobe `cert_spot.py`: 400 zufällige (τ,ν) ∈ F₁₆₉², minimaler Spaltenrang 8.

[H] Der Modellschluss in Dot §6 [H] stimmt: Hätten alle acht echten Stellen s = 0, so wäre pr_P auf dem 13-dimensionalen Off-P-Spann null (O). Dieser Spann ist ein Komplement zu V₀, also X_P = pr_P(V₀) für alle P und ρ(𝒱) = 0. Widerspruch. Alles gilt nur für die festen Daten, wie Dot sagt.

## 8. Resttafel

[H] Die Zeilen „fällt“ in Dots §7:
- char 3: BH;
- D = 0: I;
- alle s = 0: I, erster Fall;
- H′-reine Defektprojektion: I, zweiter Fall;
- |K| ≤ 2: (D1);
- |K| = 3: D3, denn nach (D1) ist K kollinear.

Die offenen Zeilen decken sich mit der Reichweite von C und Q4. Eine Lücke in der Tafel finde ich nicht. Dots Kopfurteil („ohne Nichtinzidenz vollständig ausgeschlossen, kleinster Nichtinzidenzdefekt ebenfalls“) ist durch I und D3 gedeckt, relativ zu den Eingängen.

**Offen vom Zweig K₀ ≠ 0 bei L = 18 nach dieser Gegenlesung:** nur die Hesse-Normalform (char ≠ 3) mit dim D = 1 (U8, in char 2 C18-8 relativ zum Transfer von U (9), (15) und 𝒱 = ⊕X_P), einem Defektträger |K| ≥ 4 und ρ(k), ρ(Tk), ρ(Nk) nicht alle null. Das sind:
- kollineares K mit 4 ≤ |K| ≤ 7 (bzw. 8), wenn keine echte Gerade Seite ist, sonst ohne Schranke;
- der Viererbogen mit r_H = 2 (30 Lagen) oder r_H = 1 (Klassenrichtung, oder mindestens zwei K-Basisstellen auf dem Dreieck);
- vier Punkte mit drei kollinearen;
- jedes größere nichtkollineare K.

## Teil 2: Was sich ergibt

1. [V] **Q4 schärfer mit den reinen Ecken.** Das Eckargument aus §4.5 braucht nur R ∉ K und R² ∉ S_K. Beim Viererbogen ist das nach §6 für jedes R ∉ K erfüllt. Echte Geraden meiden Ecken, und Ecken sind keine Basisstellen. Also käme zu Dots 24 − 3b für jede Ecke außerhalb K eine reine Dimension hinzu: dim 𝒱 ≥ 27 − 3b − c_K, mit c_K der Zahl der Ecken in K und b + c_K ≤ 4. Dann blieben im Fall r_H = 1 außerhalb der Klassenrichtungen nur b ≥ 3, oder b = 2 mit beiden übrigen K-Punkten als Ecken. Ich habe das nicht ausgeführt.
2. [V] **char 2 hängt an einem schmalen Eingang.** O ist unbedingt. T, I und D3 benutzen aus U nur dim D ≤ 1 in der Form (1) und die Blockzerlegung 𝒱 = ⊕X_P mit blocktreuen T, N. Ein gezielter Abgleich von U (4), (9), (13)–(15) für 2 = 0 würde D = 0 und |K| ≤ 3 auch für C18-8 und C18-9 unbedingt machen. Dafür wäre kein Abgleich der ganzen Transferkette nötig.
3. [V] **Die Zählung auf C über die Summenabbildung.** Die Präzisierung in §4.6 (dim U ≥ dim ρ_Σ(U) + dim(U ∩ ker ρ_Σ)) ist die natürliche Form für alle kollinearen Fälle. Für kollineares |K| ≥ 4 mit C als Seite liefert sie auf C mindestens 3 + dim ρ_Σ(U) statt nur |K|. Damit könnte die Schranke aus Satz C in diesem Unterfall kleiner werden. Nicht ausgeführt.

## Anhang: eigene Kontrollskripte

[N] Reines Python 3.13.18 ohne Fremdpakete, aufgerufen mit `python3 -I`. `cert_spot.py` importiert `point_test.py` aus Dots Ordner (Pfad als Argument) und `omit_rank.py` aus dem eigenen Verzeichnis. SHA-256:
- `omit_rank.py` `699874cb349e2f5b0d10691bbe92971e32e1f9f5f8c035acc10d3ef471a5c14b`
- `cert_spot.py` `65b7bea07d3225bb655a58d74e8605221aaf2bca8e29af650ccb8d9776c72357`

Ausgabe:

```text
GF(4) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:1 (min off-rank 13), 1:8 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(4) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:1 (min off-rank 13), 1:8 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(16) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:157 (min off-rank 13), 1:104 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(16) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:157 (min off-rank 13), 1:104 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(7) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:13 (min off-rank 13), 1:32 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(7) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:13 (min off-rank 13), 1:32 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(13) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:91 (min off-rank 13), 1:80 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(13) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:91 (min off-rank 13), 1:80 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(19) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:241 (min off-rank 13), 1:128 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(19) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:241 (min off-rank 13), 1:128 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(25) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:463 (min off-rank 13), 1:176 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(25) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:463 (min off-rank 13), 1:176 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(31) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:757 (min off-rank 13), 1:224 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(31) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:757 (min off-rank 13), 1:224 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(64) seed 1: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:3661 (min off-rank 13), 1:488 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
GF(64) seed 2: 8 genuine lines, none through P*, local spaces 2-dim; total quotient rank 13; points by #lines through them: 0:3661 (min off-rank 13), 1:488 (min off-rank 13), 2:4 (min off-rank 13), 3:8 (min off-rank 13); incidence facts ok
F169 random (tau,nu): 400 min column rank of 11x8 matrix: 8
```

### `omit_rank.py`

```python
#!/usr/bin/env python3
"""Independent check of Dot's Satz O (omission rank) and of the Hesse incidence
facts used in Satz T, I, D3.  Own field arithmetic, own coordinates:
the Hesse pencil is moved by a random projective map, ell_1, ell_2 are a random
basis of the linear forms through the base point P*, the H-basis of the pencil
is mixed randomly, and F_1, F_2 are obtained by solving ell_2 F_1 - ell_1 F_2 = kappa
as a linear system (gauge F_i.h0 = 0).  For EVERY point P of P^2(GF(q)) the
paths of the genuine lines not through P must span the 13-dim quotient."""
import itertools, random, sys

class GF:
    def __init__(s, p, k, mod):
        s.p, s.k, s.q = p, k, p**k
        s.mod = mod
        s.els = list(range(s.q))
        s.mt = [[s._mul(a, b) for b in s.els] for a in s.els]
        s.at = [[s._add(a, b) for b in s.els] for a in s.els]
        s.ng = [s.num([(-x) % p for x in s.vec(a)]) for a in s.els]
        s.inv = [None] + [next(b for b in s.els if s.mt[a][b] == 1) for a in s.els[1:]]
    def vec(s, a): return [(a // s.p**i) % s.p for i in range(s.k)]
    def num(s, v): return sum(c * s.p**i for i, c in enumerate(v))
    def _add(s, a, b): return s.num([(x + y) % s.p for x, y in zip(s.vec(a), s.vec(b))])
    def _mul(s, a, b):
        va, vb = s.vec(a), s.vec(b); r = [0] * (2 * s.k)
        for i, x in enumerate(va):
            for j, y in enumerate(vb): r[i + j] = (r[i + j] + x * y) % s.p
        for d in range(2 * s.k - 1, s.k - 1, -1):
            c = r[d]
            if c:
                r[d] = 0
                for i, m in enumerate(s.mod[:s.k]): r[d - s.k + i] = (r[d - s.k + i] - c * m) % s.p
        return s.num(r[:s.k])
    def add(s, a, b): return s.at[a][b]
    def mul(s, a, b): return s.mt[a][b]
    def neg(s, a): return s.ng[a]
    def sub(s, a, b): return s.at[a][s.ng[b]]

def dot(K, u, v):
    r = 0
    for x, y in zip(u, v): r = K.add(r, K.mul(x, y))
    return r

def rref(K, rows, n):
    R = [list(r) for r in rows]; piv = []
    for j in range(n):
        k = len(piv); h = next((i for i in range(k, len(R)) if R[i][j]), None)
        if h is None: continue
        R[k], R[h] = R[h], R[k]; iv = K.inv[R[k][j]]; R[k] = [K.mul(x, iv) for x in R[k]]
        for i in range(len(R)):
            if i != k and R[i][j]:
                c = R[i][j]; R[i] = [K.sub(x, K.mul(c, y)) for x, y in zip(R[i], R[k])]
        piv.append(j)
    return R[:len(piv)], piv

def rank(K, rows):
    return len(rref(K, rows, len(rows[0]))[1]) if rows else 0

def kernel(K, rows, n):
    R, piv = rref(K, rows, n); B = []
    for j in range(n):
        if j in piv: continue
        z = [0] * n; z[j] = 1
        for i, k in enumerate(piv): z[k] = K.neg(R[i][j])
        B.append(z)
    return B

def solve(K, rows, rhs, n):
    """one particular solution of rows x = rhs"""
    R, piv = rref(K, [r + [b] for r, b in zip(rows, rhs)], n + 1)
    assert n not in piv, 'inconsistent'
    x = [0] * n
    for i, k in enumerate(piv): x[k] = R[i][n]
    return x

# polynomials: dict exponent-tuple -> coeff
def padd(K, P, Q):
    R = dict(P)
    for e, c in Q.items(): R[e] = K.add(R.get(e, 0), c)
    return {e: c for e, c in R.items() if c}
def pmul(K, P, Q):
    R = {}
    for e1, c1 in P.items():
        for e2, c2 in Q.items():
            e = tuple(x + y for x, y in zip(e1, e2)); R[e] = K.add(R.get(e, 0), K.mul(c1, c2))
    return {e: c for e, c in R.items() if c}
def pscal(K, c, P): return {e: K.mul(c, v) for e, v in P.items() if K.mul(c, v)}
def lin(K, c): return {tuple(int(i == j) for j in range(3)): c[i] for i in range(3) if c[i]}
def peval(K, P, X):
    r = 0
    for e, c in P.items():
        t = c
        for xi, ei in zip(X, e):
            for _ in range(ei): t = K.mul(t, xi)
        r = K.add(r, t)
    return r
def monos(d): return [e for e in itertools.product(range(d + 1), repeat=3) if sum(e) == d]

def projpts(K):
    for i in range(3):
        for t in itertools.product(K.els, repeat=2 - i): yield [0] * i + [1] + list(t)
def normalize(K, v):
    i = next(i for i in range(3) if v[i]); c = K.inv[v[i]]; return tuple(K.mul(c, x) for x in v)

def run(K, seed):
    rng = random.Random(seed)
    w = next(x for x in K.els if K.add(K.add(K.mul(x, x), x), 1) == 0)
    # Hesse in (x,y,z): f = x^3+y^3+z^3, g = xyz, P* = (0:1:-1)
    # random projective map X -> g X; new pencil kappa'(X) = kappa(gX)
    while True:
        G = [[rng.choice(K.els) for _ in range(3)] for _ in range(3)]
        if rank(K, G) == 3: break
    lx = [lin(K, G[r]) for r in range(3)]      # x,y,z as linear forms in new X
    cube = lambda P: pmul(K, P, pmul(K, P, P))
    f = padd(K, padd(K, cube(lx[0]), cube(lx[1])), cube(lx[2]))
    g = pmul(K, lx[0], pmul(K, lx[1], lx[2]))
    # random mixing of H' basis
    while True:
        M = [[rng.choice(K.els) for _ in range(2)] for _ in range(2)]
        if rank(K, M) == 2: break
    kap = [padd(K, pscal(K, M[c][0], f), pscal(K, M[c][1], g)) for c in range(2)]
    # P* in new coordinates: G X = (0,1,-1)
    Pst = solve(K, G, [0, 1, K.neg(1)], 3)
    for c in range(2): assert peval(K, kap[c], Pst) == 0
    # random ell_1, ell_2: basis of forms vanishing at P*
    ann = kernel(K, [Pst], 3)
    while True:
        C = [[rng.choice(K.els) for _ in range(2)] for _ in range(2)]
        if rank(K, C) == 2: break
    ell = [[K.add(K.mul(C[i][0], ann[0][j]), K.mul(C[i][1], ann[1][j])) for j in range(3)] for i in range(2)]
    # solve ell2*F1 - ell1*F2 = kap (H'-components only; h0-component of F is 0)
    m2, m3 = monos(2), monos(3)
    F = [[None, None], [None, None]]  # F[i][c]
    for c in range(2):
        rows = []; rhs = []
        for e3 in m3:
            row = []
            for i in range(2):
                sgn = 1 if i == 0 else K.neg(1)
                other = ell[1] if i == 0 else ell[0]
                for e2 in m2:
                    v = 0
                    for j in range(3):
                        if other[j] and tuple(e2[t] + (t == j) for t in range(3)) == e3:
                            v = K.add(v, other[j])
                    row.append(K.mul(sgn, v))
            rows.append(row); rhs.append(kap[c].get(e3, 0))
        sol = solve(K, rows, rhs, 12)
        for i in range(2): F[i][c] = {e: sol[6 * i + k] for k, e in enumerate(m2) if sol[6 * i + k]}
    def Fval(i, X):  # H-valued, 3 comps, last (h0) = 0
        return [peval(K, F[i][0], X), peval(K, F[i][1], X), 0]
    def Fpol(i, a, b):
        s = [K.add(x, y) for x, y in zip(a, b)]
        return [K.sub(K.sub(u, v), t) for u, v, t in zip(Fval(i, s), Fval(i, a), Fval(i, b))]
    # local solutions on every line
    lines = {}
    for n0 in projpts(K):
        a, b = kernel(K, [n0], 3)
        eqs = []
        for i in range(2):
            la, lb = dot(K, ell[i], a), dot(K, ell[i], b)
            eqs += [Fval(i, a) + [K.neg(la), 0],
                    Fpol(i, a, b) + [K.neg(lb), la],
                    Fval(i, b) + [0, lb]]
        ker = kernel(K, eqs, 5)
        gen = [v for v in ker if v[0] or v[1]]
        if gen: lines[tuple(n0)] = (a, b, gen, len(ker))
    through = [n for n in lines if dot(K, n, Pst) == 0]
    assert len(lines) == 8 and not through, (len(lines), len(through))
    assert all(v[3] == 2 for v in lines.values())   # local space = <h', h0>
    # path rows in A (x) (A (x) H + G0): index (i,k,c) -> 9i+3k+c, G0 part 27+i
    def pathrows(a, b, sol):
        h = sol[:3]; x, y = sol[3], sol[4]
        q = [K.mul(ai, hc) for ai in a for hc in h] + [x]           # A(x)H + G0, 10 comps
        p = [K.neg(K.mul(bi, hc)) for bi in b for hc in h] + [y]
        def tens(u, v):  # u in A, v in 10-space -> 30 coords
            out = [0] * 30
            for i in range(3):
                for k in range(9): out[9 * i + k] = K.mul(u[i], v[k])
                out[27 + i] = K.mul(u[i], v[9])
            return out
        z = tens(a, q)
        l = [K.sub(u, v) for u, v in zip(tens(b, q), tens(a, p))]
        nr = [K.neg(u) for u in tens(b, p)]
        return [z, l, nr]
    # lifted bilinear forms for the mixed conditions
    def beta(i, c, r, s):
        e = [0, 0, 0]; e[r] += 1; e[s] += 1; e = tuple(e)
        if r > s: return 0
        return F[i][c].get(e, 0) if c < 2 else 0
    def conds_ok(v):
        for r in range(3):
            for s in range(3):
                for c in range(3):
                    if v[9 * r + 3 * s + c] != v[9 * s + 3 * r + c]: return False
        for i in range(2):
            t = 0
            for r in range(3):
                for s in range(3):
                    for c in range(3): t = K.add(t, K.mul(beta(i, c, r, s), v[9 * r + 3 * s + c]))
                t = K.sub(t, K.mul(ell[i][r], v[27 + r]))
            if t: return False
        return True
    red = lambda v: [v[9 * r + 3 * s + c] for r in range(3) for s in range(3) for c in range(2)] + v[27:]
    P_rows = {}
    for n, (a, b, gen, _) in lines.items():
        rows = pathrows(a, b, gen[0])
        assert all(conds_ok(v) for v in rows)
        # also the h0 solution on this line gives pure paths Sym^2(L) (x) h0 with zero G0
        h0sol = [0, 0, 1, 0, 0]
        assert all(conds_ok(v) for v in pathrows(a, b, h0sol))
        P_rows[n] = [red(v) for v in rows]
    allrows = sum(P_rows.values(), [])
    assert rank(K, allrows) == 13
    # every point of the plane
    masks = {}
    worst = 99
    for P in projpts(K):
        on = tuple(sorted(n for n in lines if dot(K, n, P) == 0))
        off = sum((P_rows[n] for n in lines if n not in on), [])
        r = rank(K, off)
        worst = min(worst, r)
        masks.setdefault(len(on), [0, 13])
        masks[len(on)][0] += 1; masks[len(on)][1] = min(masks[len(on)][1], r)
    # incidence facts used in T, I, D3
    basepts = [normalize(K, P) for P in projpts(K)
               if all(peval(K, kap[c], P) == 0 for c in range(2)) and normalize(K, P) != normalize(K, Pst)]
    assert len(basepts) == 8
    dirs = {}
    for n, (a, b, gen, _) in lines.items():
        h = gen[0][:2]; dirs[n] = normalize(K, h + [0])[:2] if h[0] or h[1] else None
    for B in basepts:
        thr = [n for n in lines if dot(K, n, B) == 0]
        assert len(thr) == 3 and len({dirs[n] for n in thr}) == 3
    cls = {}
    for n in lines: cls.setdefault(dirs[n], []).append(n)
    assert len(cls) == 4 and all(len(v) == 2 for v in cls.values())
    for d, (n1, n2) in cls.items():
        X = normalize(K, kernel(K, [list(n1), list(n2)], 3)[0])
        assert X not in basepts and X != normalize(K, Pst)
        b1 = {B for B in basepts if dot(K, n1, B) == 0}; b2 = {B for B in basepts if dot(K, n2, B) == 0}
        rest = set(basepts) - b1 - b2
        assert not (b1 & b2) and len(rest) == 2
        # the two remaining base points lie with P* on one (special) line
        assert rank(K, [list(Pst)] + [list(B) for B in rest]) == 2
        # at each of them: three genuine lines, all of other classes
        for B in rest:
            thr = [n for n in lines if dot(K, n, B) == 0]
            assert len(thr) == 3 and all(dirs[n] != d for n in thr)
    print(f'GF({K.q}) seed {seed}: 8 genuine lines, none through P*, local spaces 2-dim; '
          f'total quotient rank 13; points by #lines through them: '
          + ', '.join(f'{k}:{v[0]} (min off-rank {v[1]})' for k, v in sorted(masks.items()))
          + f'; incidence facts ok')
    assert worst == 13

if __name__ == '__main__':
    fields = [GF(2, 2, [1, 1, 1]), GF(2, 4, [1, 1, 0, 0, 1]), GF(7, 1, [0]), GF(13, 1, [0]),
              GF(19, 1, [0]), GF(5, 2, [2, 0, 1]), GF(31, 1, [0]), GF(2, 6, [1, 1, 0, 0, 0, 0, 1])]
    for K in fields:
        for seed in (1, 2):
            run(K, seed)
```

### `cert_spot.py`

```python
import sys, random
sys.path.insert(0, sys.argv[1]); sys.path.insert(1, '.')
from point_test import C, p, rankker
from omit_rank import GF, rank
assert p == 13
R = sum(C[:8], [])
_, rel = rankker(list(map(list, zip(*R))), 24, p)
assert len(rel) == 11
K = GF(13, 2, [2, 0, 1])          # x^2+2, irreducible over F13
rng = random.Random(5); low = 8; n = 0
for _ in range(400):
    t, v = rng.randrange(169), rng.randrange(169)
    M = [[K.add(K.add(r[3*i] % 13, K.mul(t, r[3*i+1] % 13)), K.mul(v, r[3*i+2] % 13)) for i in range(8)] for r in rel]
    low = min(low, rank(K, M)); n += 1
print('F169 random (tau,nu):', n, 'min column rank of 11x8 matrix:', low)
```
