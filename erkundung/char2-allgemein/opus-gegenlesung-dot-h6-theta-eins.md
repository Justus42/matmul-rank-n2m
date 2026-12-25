Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Ausschluss von H6 bei θ = 1 (und von π′ = 1 bei θ = 2) in Profil 14.3

Auftrag `auftrag-opus-gegenlesung-dot-h6-theta-eins.md`. Lesestand: `main` bei `be55542` (Merge von Pull Request #2097). Gegenstand sind zwei Berichte von Dot mit ihren Ordnern. Nicht Gegenstand ist H6 §7 (θ ≥ 2 bei π′ = 2).

Kurznamen (Pfade ohne Präfix unter `erkundung/char2-allgemein/`):
- **H6** = `chatgpt-14-3-h6.md`, Ordner `chatgpt-14-3-h6/`;
- **S16** = `chatgpt-14-3-h6-sechzehn.md`, Ordner `chatgpt-14-3-h6-sechzehn/`;
- **KD** = `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` (Sätze K und D, Lemma P), mit AG-KD = `erkundung/moonshots/claude/antigravity-gegenlesung-satz-k-d.md`;
- **GL-H5** = `opus-gegenlesung-dot-h5-theta-eins.md`; GP = `chatgpt-14-3-h5-gleichpunktig.md` (Satz E);
- theta, normalen, kappa, acht = `opus-14-3-theta.md`, `opus-14-3-normalen.md`, `opus-14-3-kappa.md`, `chatgpt-14-3-acht.md`;
- PD = `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei.md`.

Nach dem Auftrag gelten GL-H5 und AG-KD als gelesen. Ich lese die H5-Kette, Satz K und Satz D nicht neu gegen.

Belegarten:
- *hergeleitet*: eigene Herleitung in diesem Text;
- *nachgerechnet*: mit Dots `run.sh` (unverändert, aus Kopien im Scratchpad) oder mit den Skripten in Anhang A;
- *Code gelesen*: das Programm Zeile für Zeile gegen die Beschreibung im Bericht gelesen;
- *übernommen*: aus der genannten Datei, hier nicht neu abgesichert;
- *vermutet*: nicht belegt (nur in Teil 2).

Bezeichnungen wie bei Dot: A = F₂³, X = F₂¹⁴, E = A ⊗ X, ℰ: X → A ⊗ M, K = ker ℰ, B = ⊕ B_c, β = 27 − π′, D = V/B, δ_c, θ = Σδ_c − π′, W_c, Ŵ_c, w_c, t_c, u_c, κ_c, M_{c,p}, Z_{p,q}, n(p,q). Tupel (u, dΩ, qΩ), |Ω| = 15 + u + dΩ + qΩ.

---

## Urteil in Kürze

**Beide Ausschlüsse tragen** unter (IH_14) und den genannten Eingängen: H6 bei θ = 1 (beide Werte von π′) und π′ = 1 bei θ = 2. Voraussetzung ist, dass eine Lücke geschlossen wird. Sie lässt sich mit Dots eigenen Werkzeugen von Hand schließen (L1, Abschnitt 7.3).

- **L1 (H6 §6.3).** Im Tupel (0,1,1) bei π′ = 2 behauptet Dot, gleiche Nullfarben der beiden Y gäben δ = (2,2,0). Das ist falsch. Sie geben δ = (0,2,1), also θ = 1. Damit fehlt ein Fall: beide Y mit derselben Nullfarbe. Dots eigenes `arith.py` lässt diesen Labeltyp bei θ = 1 zu (Anhang A.1). Der Fall fällt mit (Q), Satz D und Satz E (Abschnitt 7.3). Das Ergebnis von H6 §6.3 bleibt nach der Schließung bestehen.

An sieben Stellen ist zu präzisieren (R1–R7). Keine davon ändert ein Ergebnis.

| Bericht | Tragender Schritt | Urteil | hier |
|---|---|---|---|
| H6 §1 | ΣW_c = X; Zahl aktiver Matrizen bzw. Produkte | trägt mit Präzisierung (R1) | 2.1 |
| H6 §1 | Tupelschnitte π′ = 1 und π′ = 2 | trägt | 2.2 |
| H6 §1 | Klassenbudget (Q), Wahl von j_c, Surjektivität und Gleichheitsfall | trägt | 2.3 |
| H6 §1 | Transversales Label an einem Punkt; bei β = w höchstens zwei Orte | trägt | 2.4 |
| H6 §2 | Binarität bei θ = 1, (P2) entbehrlich | trägt | 3.1 |
| H6 §2 | (N), Vergleichsarten, Satz E bei θ = 1, Gleichheitslage \|Ω\| = 16, (D) | trägt mit Präzisierung (R2) | 3.2 |
| H6 §3 | Fünf-Richtungen-Satz (`five.cpp`) | trägt (Code gelesen, Lauf wiederholt, Tupelzahl unabhängig nachgerechnet) | 4.1 |
| H6 §3.1 | Zwei Quellen mit Σ dim L_p ≤ 5 | trägt | 4.2 |
| H6 §3.2 | (S1) aus Gleichheit in (Q) | trägt | 4.3 |
| H6 §4 | π′ = 1, θ = 2: nur (1,1,0), keine Transversalität | trägt mit Präzisierung (R3) | 5.1 |
| H6 §4 | Binärschluss (T ≠ U, T = U) | trägt | 5.2 |
| H6 §4 | voll + billig + billig, Schluss über §3 | trägt mit Präzisierung (R4) | 5.3 |
| H6 §5.1 | (1,1,0) bei θ = 1 | trägt | 6.1 |
| H6 §5.2 | Reduktion von (0,1,0) auf zwei Restzeilen | trägt | 6.2 |
| H6 §6 Anfang | Farbtypen (1,1,1), (2,1,0) | trägt | 7.1 |
| H6 §6.1, §6.2 | Paket (0,1,0) bis auf zwei Restzeilen; (0,0,1) | trägt | 7.2 |
| H6 §6.3 | (0,1,1), θ = 1 | **trägt nicht ohne L1**; nach der Schließung in 7.3 trägt es | 7.3 |
| H6 §6.4 | (1,1,1), (2,1,1) | trägt | 7.4 |
| S16 §1 | Injektivität von (2), punktweise Sättigung, Umbasierung in einer Matrix | trägt | 8.1 |
| S16 §2 | Satz F (a = 4), Bahnvollständigkeit, Orbitgewicht | trägt (Code gelesen, Lauf wiederholt, Kontrollzahl unabhängig nachgerechnet) | 8.2 |
| S16 §3 | Skalarzyklus (4), sechs verschiedene Punkte, Übertragung der Ω-Basis | trägt | 8.3 |
| S16 §4 | Satz G | trägt mit Präzisierung (R5) | 9.1 |
| S16 §5 | Satz H | trägt mit Präzisierung (R6) (Code gelesen, Lauf wiederholt) | 9.2 |
| S16 §6 | gleichzeitige Label-Umbasierung, vier Lagen | trägt mit Präzisierung (R7) | 10 |

**Präzisierungen.**
- **R1 (H6 §1).** „Bei π′ = 1 mindestens drei verschiedene aktive Linksmatrizen, bei π′ = 2 mindestens fünf aktive Produkte“ folgt nicht aus der Bitunabhängigkeit allein. Die Zahl kommt aus K5 (κ₀ ≤ 14, also mindestens |Ω| − 14 aktive Ω) plus den a_Y aktiven Y. Bei π′ = 1 tragen alle aktiven Generatoren dieselbe Klasse (dim D = 1). Die Bitunabhängigkeit macht ihre Matrizen deshalb paarweise verschieden. Die Unabhängigkeit selbst braucht die Paarbasis mit maximalem inaktivem Rang, wie GL-H5 R2.
- **R2 (H6 §2).** „E gilt unverändert bei θ = 1, |Ω| > 16 und dim D_c ≤ 12.“ Das ist richtig, wenn man dazu sagt, dass auch Σ dim D_c = 28 unverändert ist: β + π′ + θ = 27 + 1. GP setzt das voraus. Bei θ = 2 gilt es nicht (29), und H6 benutzt E dort auch nicht.
- **R3 (H6 §4).** „Bei π′ = 1, θ = 2 gibt es nur (1,1,0).“ Ein Grund fehlt. Er lautet: dim D = 1, also δ_c ≤ 1, und θ = 2 verlangt δ = (1,1,1). Die eine aktive Y von (0,1,0) hätte in ihrer Nullfarbe Label null für die einzige Klasse, also δ = 0 in dieser Farbe.
- **R4 (H6 §4, Ende).** w = (9,8,8) wird nicht hergeleitet. In der vollen Farbe (β = 10) verlangt der Viererträger β − w ≥ 1 (GL-H5 Teil 2, Punkt 2). (Q) mit t = 0 gibt 3w − 10 ≥ 16, also w ≥ 9. Daraus folgt w = 9. Die Voraussetzung von §3.1, (β, w, t) = (10, 9, 0), ist damit erfüllt.
- **R5 (S16 §4).** „Die 12 Paarprodukte sind im ursprünglichen Paarspann.“ Die gewählten reinen Vertreter w_{c,p} sind im Allgemeinen keine Basispfade, denn in den Zeilen (7,11,8) und (11,7,7) ist β ≠ w. Das ist kein Problem: Die beiden Paarprodukte eines reinen Pfads hängen linear vom Tensor p ⊗ w ∈ A ⊗ X ab, etwa (p,0) ⊗ (w,w) und (p,p) ⊗ (w,0) in Farbe 0. Also liegen die Paarprodukte jedes Elements von B_c im Spann der Basis-Paarprodukte. Der Satz sollte das sagen.
- **R6 (S16 §5).** Die Unabhängigkeitsforderung schließt auch eine einzelne Komponente mit Residuum null aus. S16 sagt das mit „nichtleere Summe“. In 6.1 bei R = S und in kollinearer Lage (Rang null) ist genau dieser Fall der Widerspruch. Ich empfehle, ihn ausdrücklich zu nennen.
- **R7 (S16 §6.2–6.4).** Die Umbasierung zwischen Komponenten desselben Zyklus ändert keinen der 21 Räume. Die neuen Ω-Vektoren sind Kombinationen der wirklichen Ω derselben linken Matrix. Das sagt S16 §3. Auch die Labelparität und die Reinheit überträgt sich: Die Labels sind linear in der Koeffizientenrichtung, nach (I) und S16 §1. Die dritte Bedingung ist, dass die inaktiven Komponenten ihre reinen Vertreter am Punkt P der transversalen Farbe haben. Sie folgt daraus, dass ihre Richtungen im Kern der transversalen Linearform liegen. Dann ist b ∈ μ(W_{c,P}), und der transversale Kanal hat κ = 0. Die drei Punkte sind in S16 verstreut. Gesammelt an einer Stelle würden sie die Umbasierung lesbarer machen.

---

## Teil 1: Urteil

### 1. Eingänge

Übernommen und hier nicht neu gegengelesen: (IH_14) mit Lemma S (f₁ ≤ 1, f₂ ≤ 3, f_j ≤ 2j − 1, f₁₂ ≤ 22, f₁₃ ≤ 24); K5 (κ₀ ≤ 14); die Paket- und Paarbasisform aus theta §§1–3 und PD §2; Sätze K und D aus KD mit den Präzisierungen aus AG-KD; Lemma P (volle reine Relation kostet β − w ≥ 2); Sätze A, B, B′ und Kriterium (I) aus acht und normalen; Normalenrang 12 aus kappa §4.1; Satz E aus GP §3 in der Form von GL-H5 §9.2; die generische Ausrichtung ℰ(x + z y) ∥ p + z q (PD, Stelle zu Ω-Matrizen); der Viererträger (GL-H5 §7.1).

Dot benutzt diese Eingänge in H6 und S16 so, wie sie dort stehen. Ich habe keinen Eingang gefunden, der stärker benutzt wird, als er gilt. Die eine Ausnahme ist die Übertragung von E auf |Ω| = 17 (R2). Sie trägt.

### 2. H6 §1: Rahmen, Tupel, Klassenbudget

#### 2.1 Rechtsspann und aktive Generatoren

ΣW_c = X folgt aus β ≥ 25 > f₁₃ = 24 (hergeleitet). Ein Defekt mit nur einer einfachen nichtreinen Farbkomponente ist unmöglich, wie Dot sagt: Nach Abzug der reinen Teile bliebe ein reiner Pfad in V außerhalb von B. Zur Zahl aktiver Matrizen und Produkte siehe R1.

#### 2.2 Tupelschnitte

Hergeleitet. Ich habe Dots Bedingungen in `arith.py` (erster Teil) gegen die Herleitung gelesen:
- dim T = π′ − 1 − qΩ ≥ 0;
- a_Y ≥ 3 dim T, a_Y ≥ dim D_Y;
- in einer festen Nullfarbe sind die Klassen aktiver Y unabhängig. Der Grund ist die Isomorphie von Π auf Produkten derselben inneren Linksrichtung (PD §2).

Daraus folgt:
- **π′ = 1:** qΩ = 1 fällt (dim T < 0). (0,0,0) fällt, weil zwei Y in D_Y der Dimension eins wären. Übrig bleiben (0,1,0) mit einer Y und (1,1,0) ohne Y.
- **π′ = 2, qΩ = 0:** Nur das Paket (0,1,0) bleibt. (1,0,1) fällt an der Y-Injektion.
- **(0,0,1):** Die drei Y haben verschiedene Nullfarben. Zwei mit gleicher Nullfarbe c spannen D, dann wäre auch die dritte in c null, gegen die Unabhängigkeit in c. Das gibt δ = (1,1,1).

Alle Schnitte tragen.

#### 2.3 Klassenbudget (Q)

Hergeleitet. Der Y-Produktspann hat Ausgabeanteil E₀ der Dimension 2β + a_Y − (β + π′ − u) = 27 − dΩ − qΩ. Die Ω-Klassen bilden eine Basis von (E/E₀) ⊕ F₂^u. Die Farbe c sieht davon über die Kreuzkontraktion ℓ_d ⊗ ρ_c den Raum (A ⊗ Ŵ_c)/B_c. Dazu kommen u Ω-Referenzbits und j_c Bits für unsichtbare Y-Referenzen. Daraus folgt 3(w_c + t_c) − β_c + u + j_c ≥ |Ω|, und bei Gleichheit ist die Klassenabbildung ein Isomorphismus. Das ist die H5-Klassenformel (GL-H5 §2.3) in allgemeiner Schreibweise. Die Angaben zu j_c je Fall (Paket, drei Y, zwei Y mit verschiedenen Nullfarben, die eine Y bei π′ = 1) stimmen. Für den in L1 fehlenden Fall gilt j = (2, 0, 0) auf (Nullfarbe, Doppelfarbe, Einzelfarbe).

#### 2.4 Punktorte

Hergeleitet. Ein Label mit Bild ungleich null in Ŵ_c/W_c ist transvers. Hat es einfache Vertreter p ⊗ x und q ⊗ x′ mit p ≠ q, dann ist p ⊗ x̄ = q ⊗ x̄′ in A ⊗ (Ŵ_c/W_c), also x̄ = x̄′ = 0. Bei β_c = w_c zerlegen die reinen Basiswerte W_c direkt in Punktblöcke. Ein blockweiser Vergleich zweier Vertreter an P und R lässt nur P, R und P + R zu und erzwingt einen gemeinsamen Träger r ∈ W_{P+R}. Das gibt die Zweipunktschranke. Den Fall mit Rechtslücke eins (`geometry.py`, Maxima 4, 3, 2, 2, 2, 2) habe ich im Code gelesen und den Lauf wiederholt. Für s = 2 schließt f₁ ≤ 1 aus.

### 3. H6 §2: Binarität und Normalenpreise

#### 3.1 Binarität bei θ = 1

Hergeleitet, trägt. θ = 1 heißt: D ist in ⊕_c D_c/B_c durch eine einzige Paritätsbedingung beschrieben. Einzelfarbvektoren mit Parität null liegen in D, also verschwinden dort die gewichteten Keile. Daraus folgt (KW): σ τ_c mit Στ_c = 0. (P2) ist tatsächlich entbehrlich. Gilt ℓ ∧ σ = 0 für drei unabhängige binäre ℓ, dann ist σ = 0. Die Punkte mit τ_c = 1 liegen also für σ ≠ 0 in einer binären Ebene L. Jeder nicht ausgerichtete Erzeuger hat zwei linke Werte in L, bei Ω auch den dritten als Summe. Das ist (KL). Weiter gilt k_H ≥ 12 − u ≥ 10, also dim_F(F M_f) ≥ 4 und 3h ≤ 14, zusammen h = 4. Ich habe das gegen Satz K in KD (Teile A, B, C) gelesen. Es trägt für u ≤ 2.

#### 3.2 (N), Vergleichsarten, E, (D)

Hergeleitet bzw. nachgerechnet:
- **(N).** Σκ_c ≤ 3 + θ und u_c = Σ_p dim M_{c,p} − s_c wie in GP §2.1.
- **Vergleichsarten.** Die Klassifikation 63 kollinear / 504 Rang zwei aus den 256 affinen K-Relationen habe ich im Code gelesen (`geometry.py`) und den Lauf wiederholt.
- **Volle reine Relation und Vergleich.** Bei dim D_c ≤ 12 ist eine volle reine Relation mit jedem Labelvergleich unverträglich. Mit billigem Vergleich gilt 11 + 2 = 13 > 12. Mit vollem Vergleich zu anderem a gilt u_c > 12. Mit vollem Vergleich zu gleichem a entstehen zwei unabhängige K-Tensoren an den Endpunkten, also κ ≥ 2. Ich habe alle drei Fälle nachvollzogen.
- **Gleichheitslage.** Bei Σκ = 4 sind die Hüllen direkt. B′ gibt O ≤ 2 min(u_c + s_c). Bei |Ω| = 16 folgt u = (8,8,8) und s = 0. Die Hyperebenenform aus acht §4 gibt O ≤ 15.
- **(D).** Δ = β + ρ − 14 mit ρ = Σ⌊(β_c − w_c)/2⌋. Bei π′ = 2 und ρ = 0 gilt Δ = 11, also κ₀ ≤ 12 (Griesmer g(·, 9)). Bei π′ = 1 gilt Δ = 12, also κ₀ ≤ 14. Beide Zahlen habe ich nachgerechnet.

Zu E siehe R2.

### 4. H6 §3: der einseitige Fünf-Richtungen-Satz

#### 4.1 Die endliche Rechnung

Code gelesen, Lauf wiederholt. `five.cpp` zählt alle Tupel (L_p)_{p=1..7} von Teilräumen von M′ = F₂³ mit Σ dim L_p = 5. Für jedes Tupel setzt es T_r = T_r^max (`saturate` über den von L gestützten Normalenspann) und berechnet den Rang von ⟨n(p,r) ⊗ (L_p ∩ T_r)⟩. Das ist genau die Obermenge, die §3 beschreibt: (S1) erzwingt T_r ⊆ T_r^max. Der Spann ist monoton in L und in T. Daher reicht Σ = 5. Das Maximum ist 8 < 9.

Die Tupelzahl 730.541 = [x⁵](1 + 7x + 7x² + x³)⁷ habe ich unabhängig nachgerechnet (Anhang A.2). Die beiden Gegenproben habe ich gelesen und den Lauf wiederholt:
- ohne Sättigung der kleinen Farbe Rang 9;
- sechs Richtungen unter (S1) Rang 9.

#### 4.2 Die zwei Quellen (H6 §3.1)

Hergeleitet, trägt:
- **(10, 9, 0) mit vollem Vergleich.** Der Viererträger C enthält die sieben Rechte der vollen Relation. w = 9 verlangt dim C = 4 und fünf Zusatzrechte, unabhängig modulo C. Native und fremde Labelvertretung liegen nach reiner Korrektur in C. Weitere Fremdpunkte schließt dim D_c = 11 aus (§2). Nach ℰ und Mod-a liegen die Koeffizienten einer einfachen Ω-Komponente an p im L_p der Zusatzrechte an p. Daraus folgt Σ dim L_p ≤ 5.
- **(10, 8, 1) mit voller reiner Relation.** Sechs reine Tensoren über C, vier Zusatzrechte und die transversale Rechte geben wieder höchstens fünf.

#### 4.3 (S1) aus Gleichheit in (Q) (H6 §3.2)

Das ist der Schritt, den der Auftrag besonders nennt. Hergeleitet, trägt. Die Kette:
1. **Blockzerlegung.** Die kleine Farbe hat Ŵ_c = ⊕_r H_r, ausgerichtet. Im Fall β = w = 8 sind das die reinen Punktblöcke. Im Fall β = w = 7, t = 1 kommt die transversale Rechte als Block am nativen Punkt hinzu.
2. **Lage der Vertreter.** Jede einfache Ω-Komponente am Punkt p hat einen Vertreter p ⊗ x. Darin ist x der reine Teil im p-Block plus gegebenenfalls ein K-Korrektor. Der K-Korrektor liegt bei kollinear billigem Vergleich im Block des Summenpunkts und hat dort ℰ-Bild null. Die blockweise Normalenabbildung Ψ (im r-Block ℰ, Mod-a, Keil mit r) sieht also von der Ω genau n(p, r) ⊗ ᾱ im Block r = p. Das gilt für beide Fälle (a) und (b) von §3.2. Ich habe es für den kollinearen K-Vertreter und für den transversalen Vertreter am nativen Punkt einzeln geprüft.
3. **Gleichheitsfall.** Ψ ist auf B_c null und faktorisiert über (A ⊗ Ŵ_c)/B_c. Bei Gleichheit in (Q) ist die Klassenabbildung ein Isomorphismus. Die Ω-Urbilder erzeugen dann (A ⊗ Ŵ_c)/B_c ⊕ F₂^{u+j_c}. Die u Ω-Referenzen zieht man durch eine invertierbare Scherung ab. Die j_c unsichtbaren Y haben eigene Bits. Sichtbare Y sind Ψ-null, denn sie haben ihre Kreuzwerte am eigenen Punkt, und ein abgezogener Paarpartner bleibt im Y-Spann.
4. **Ergebnis.** Das Bild von Ψ wird von den n(p, r) ⊗ ᾱ_ω der Ω an r erzeugt. Das ist (S1). Die Ω sind auf beiden Seiten dieselben.

Damit sind die beiden Folgerungen aus §3 richtig: (10, 9, 0) oder (10, 8, 1) neben einer saturierten kleinen Farbe widerspricht Normalenrang 9 nach Projektion.

### 5. H6 §4: π′ = 1, θ = 2

#### 5.1 Nur (1,1,0), keine Transversalität

Mit R3 trägt der Schritt. Zwei transversale Farben fixieren zwei linke Punkte, also die ganze Matrix. Bei genau einer transversalen Farbe brauchen die beiden anderen drei Orte. Das kostet β − w ≥ 1 und mit (Q) β ≥ 10 je Farbe. Zusammen 7 + 10 + 10 = 27 > 26. Aus (Q) bleiben (8, 8, 10) und (8, 9, 9), beide nachgerechnet. Pro Punktpaar der zwei direkten Farben gibt es höchstens eine aktive Ω, und es werden drei oder vier Paare benutzt.

#### 5.2 Binärschluss

Hergeleitet, trägt. Ich bin die Fälle einzeln durchgegangen.

**T ≠ U, dritte Punkte spannen A.** Der dritte gewichtete Keil ist null. Die beiden anderen sind gleich, und ihre nicht ausgerichteten Punkte liegen in einer Ebene. Dann greift K wie in §2.

**T ≠ U, dritte Punkte kollinear.** Das vierte Summenpaar ist null, also gibt es einen gemeinsamen Punkt F.
- F ∈ ⟨T, U⟩: Alle aktiven Punkte liegen in einer Ebene, also K(A).
- Sonst gibt es drei dual unabhängige Ebenen. Jeder gewichtete Keil liegt auf seiner Normalengeraden, und die Summe ist null. Also sind alle drei null.

**T = U.** Die Ebenenlage gibt K. Sonst gilt:
- Die direkten Punktblöcke geben gemeinsame Träger r₀ ∈ W_{0,T} und r₁ ∈ W_{1,T}.
- Die generische Ausrichtung gibt γ₀ + zγ₁ = 0 und α₀ = α₁.
- Der kontrahierte Kreuzwert Z ist modulo U = ℰ(X) für alle aktiven Ω gleich.
- Auf τ(E) ist die Summe der aktiven Koeffizienten null. Also gilt Z(τ(E)) ⊆ U, daraus A ⊗ M_f ⊆ U für jedes f und U = A ⊗ M_bin.
- k_H ≥ 11 und 3 dim M_bin ≤ 14 geben dim M_bin = 4. Dann gibt K(B) Keilnull.

Die Zählungen 42/210/840/168 in `geometry.py` habe ich im Code gelesen. Sie prüfen auch die Voraussetzungen jeder Alternative. Lauf wiederholt.

#### 5.3 Abschluss

Hergeleitet, trägt mit R4:
- Drei billige Vergleiche kosten Σκ ≥ 6 > 5 = 3 + θ.
- Voll ist nur die Zehnerfarbe möglich, weil die anderen dim D ≤ 10 haben.
- Ein Rang-zwei-Vergleich neben einem zweiten billigen gibt κ ≥ 6.
- Es bleibt (β, w) = ((10,8,8), (9,8,8)) mit kollinear billigen kleinen Farben. Auf einer von ihnen ist (Q) exakt: 3 · 8 − 8 + 1 = 17 = |Ω|. §3 schließt aus.

### 6. H6 §5: π′ = 1, θ = 1

#### 6.1 (1,1,0)

Hergeleitet, trägt:
- Eine fixierte aktive Farbe lässt mit E höchstens zwei Matrizen zu, gebraucht werden drei. Also kollidieren beide aktiven Farben, t = 0 und β ≥ 8.
- Voll/voll: 10 + 10 + 8 > 26.
- Billig/billig: verschiedene k (gleiche verbietet f₁) oder ein Rang-zwei-Vergleich geben Σκ = 4. Die Injektivität gibt |Ω| ≤ 16 < 17.
- Voll/billig: (10,8,8), (9,8,8). Die billige Farbe ist kollinear, denn als Rang-zwei-Vergleich gäbe sie mit dem vollen Kanal O ≤ 12. (Q) ist exakt, also greift §3.

#### 6.2 (0,1,0): Reduktion auf zwei Restzeilen

Hergeleitet, trägt.

**Beide Kanäle nicht transvers.** Ist ein Kanal an einem Punkt fixiert, braucht der andere zwei Fremdpunkte. Das sind zwei billige Vergleiche mit κ_c = 4, denn volle schließt E aus. In dieser Kerngleichheit gilt mit β ≤ 10 u_c ≤ 7, also O ≤ 14. Also kollidieren beide Kanäle. Voll/billig fällt an §3 (3 · 8 − 8 = 16). Es bleibt billig/billig mit verschiedenen k. Daraus folgen u = (8,8,8), β = w = (9,9,8) und t = 0.

**Ein Kanal transvers.**
- Der andere hat drei Orte und κ = 4. Das gibt (7, 11, 8) und w = (7, 9 oder 10, 8).
- w ≤ 10, weil ℰ(W_c) im Diagonalbild von U_c liegt und dort Rang ≤ 8 hat.
- Die K-Tafel (504 nicht kollinear, 42 kollinear) habe ich im Code gelesen. Der kollineare Fall fällt am Hyperebenenpreis (O ≤ 15).
- Genau zwei aktive Ω, κ₀ = 14.

Die Resttafel ist vollständig.

### 7. H6 §6: π′ = 2, θ = 1

#### 7.1 Farbtypen

Hergeleitet, trägt. Σδ_c = 3 mit δ_c ≤ 2 gibt (1,1,1) oder (2,1,0) bis auf Reihenfolge.
- **(1,1,1):** Die Kerngeraden sind verschieden. Sonst entstünde eine Einzelfarbklasse mit einfachem Label.
- **(2,1,0):** Eine Klasse hat nur in der Doppelfarbe ein Label. Die beiden anderen Klassen haben dieselbe Einzelklasse und unabhängige Doppelfarb-Labels mit disjunkten einfachen Punktorten. Sonst wäre das Summenlabel einfach.

#### 7.2 §6.1 und §6.2

Hergeleitet, trägt.

**Paket (§6.1).**
- Drei billige Vergleiche kosten Kern 6 > 4.
- Zwei volle: 10 + 10 + 7 > 25.
- Voll + billig führt zu (10,8,7) und fällt an §3 (3 · 8 − 8 = 16).
- Zwei kollinear billige geben (9,9,7) mit R, S nicht kollinear zu P.
- Eine mehrfach billige Farbe gibt (11,7,7) mit drei Orten.

Die beiden Restzeilen und die Zahl der Schlüssel (vier bzw. fünf) stimmen.

**(0,0,1) (§6.2).**
- Drei verschiedene Außenpunkte: Jede Farbe hat einen Vergleich. Alle Kombinationen fallen an β, an Σκ oder an O ≤ 12.
- Zwei gleiche Punkte: Die Hyperebene am P gibt O ≤ 15.

#### 7.3 §6.3: die Lücke L1 und ihre Schließung

**Die Lücke.** Dot schreibt: „θ = 1 verlangt verschiedene Nullfarben (gleiche ergäben δ = (2,2,0)).“

Seien y₁, y₂ die Klassen der beiden Y. Sie bilden eine Basis von D = F₂². Haben beide die Nullfarbe c, so ist ker(D → D_c/B_c) = D, also δ_c = 0. In den anderen beiden Farben sind y₁ und y₂ beide nicht null, denn jede Y hat genau eine Nullfarbe. Für θ = 1 ist Σδ = 3, also δ = (0, 2, 1). In der Einzelfarbe e ist der Kern dann ⟨y₁ + y₂⟩, in der Doppelfarbe d ist er null. Das ist Typ (2,1,0) aus 7.1 mit:
- y₁ + y₂ als der Klasse, die nur in d ein Label hat;
- y₁ und y₂ als den beiden realisierten Klassen.

Der Fall ist mit θ = 1 verträglich. Dots eigene Labelregeln in `arith.py` lassen ihn zu. Mit dem Filter θ = 1 statt θ ≥ 2 erscheint der Typ „same Y null“ mit sechs Kerntripeln (Anhang A.1). In H6 wird der Fall nirgends behandelt. Auch §7 behandelt ihn nicht, denn dort ist θ ≥ 2.

**Die Schließung (hergeleitet).** Farben c (Nullfarbe), d (Doppelfarbe), e (Einzelfarbe). Y_i steht am Punkt P_i, linke Matrix mit c-Punkt 0 und d- und e-Punkt P_i. Ich benutze nur Werkzeuge aus H6 §§1–2.

1. **Punktorte.** Nach 7.1 haben die d-Labels ℓ₁, ℓ₂ disjunkte einfache Punktorte. P_i ist ein Ort von ℓ_i, also P₁ ≠ P₂. Das e-Label von y₁ und y₂ ist dasselbe. Es hat einfache Vertreter an P₁ und P₂. Nach 2.4 ist es nicht transvers, also t_e = 0. Weiter t_c = 0 wegen δ_c = 0, und t_d ≤ 2.
2. **(Q).** Mit j = (2, 0, 0) auf (c, d, e) folgt:
   - in c: 3w − β ≥ 15, also β_c ≥ 8;
   - in e: 3w − β ≥ 17, also β_e ≥ 9;
   - in d: 3(w + t) − β ≥ 17 mit t ≤ 2, also β_d ≥ 6.

   Wegen Σβ = 25 folgt β_d ≤ 8 und damit dim D_d ≤ 10, dazu β_e ≤ 11, also dim D_e ≤ 12. Die Budgetrechnung habe ich unabhängig nachgerechnet (Anhang A.3).
3. **ρ = 0.** Eine Farbe mit β − w ≥ 2 sprengt (Q):
   - in c gilt dann 2β ≥ 21, also β_c ≥ 11 und 11 + 9 + 6 > 25;
   - in e gilt 2β ≥ 23, also β_e ≥ 12 und 12 + 8 + 6 > 25;
   - in d gilt 2β + 3t ≥ 23 mit t ≤ 2, also β_d ≥ 9 > 8.

   (D) gibt dann Δ = 11 und κ₀ ≤ 12. Also gibt es **mindestens fünf aktive Ω**.
4. **t_d ≥ 1.** Mit β_d ≤ 8 und β_d ≥ w_d verlangt (Q) in d 3t_d ≥ 17 − 2w_d + (β_d − w_d) ≥ 1. Nun ist D_d = B_d + ⟨p₁ ⊗ x₁, p₂ ⊗ x₂⟩, mit den d-Komponenten der beiden Y. Hätten ℓ₁ und ℓ₂ beide einen zweiten einfachen Ort, so lägen x₁ und x₂ nach 2.4 in W_d. Dann wäre Ŵ_d = W_d, also t_d = 0. Folglich ist mindestens ein ℓ_i transvers, etwa ℓ₁, mit dem einzigen Ort P₁.
5. **Kapazität.** Satz E ist anwendbar: |Ω| = 17 > 16, Σ dim D_c = 28 (R2), und dim D_c ≤ 12 in d und e nach Schritt 2. Damit liegen die Orte des e-Labels in {P₁, P₂}, denn P₂ ist sein einziger möglicher Fremdpunkt. Die Orte von ℓ₂ liegen in {P₂, F₂}.

   Eine aktive Ω hat die Klasse y₁ oder y₂. Die Klasse y₁ + y₂ wäre nur in d nicht rein (2.1). Eine linke Matrix ist durch ihren d- und e-Punkt bestimmt. An der Matrix (P_i, P_i) steht Y_i, und eine Ω derselben Klasse wäre dort abhängig (Bitunabhängigkeit, R1). Daraus folgt:
   - Klasse y₁: höchstens (P₁, P₂), also eine Ω;
   - Klasse y₂: höchstens (P₂, P₁), (F₂, P₁), (F₂, P₂), also drei Ω.

   Zusammen sind das höchstens vier < 5. Widerspruch.

Damit ist der fehlende Fall ausgeschlossen. Dots Ergebnis „(0,1,1) bei θ = 1 ganz ausgeschlossen“ bleibt bestehen. Die Schließung braucht keinen neuen Eingang.

**Der Rest von §6.3 (verschiedene Nullfarben).** Hergeleitet, trägt.
- **P ≠ Q.** Billig in c₀ verbietet weitere Kollisionen. Voll in c₀ mit billig anderswo führt zu (10,8,7) und fällt an §3 (3 · 8 − 8 + 1 = 17). E lässt höchstens drei aktive Ω zu. Es gilt ρ = 0, also κ₀ ≤ 12 und mindestens fünf aktive Ω. Widerspruch.
- **P = Q.** Höchstens eine Kollision, ein Fremdpunkt, zwei aktive Ω. K5 verlangt drei.

#### 7.4 §6.4: (1,1,1) und (2,1,1)

Hergeleitet, trägt.

**Typ (2,1,0).**
- Beide Kanäle kollidieren, sonst gibt es nur vier Produkte.
- Die Doppelfarbe ist billig mit β ≥ 7. Billig/billig gibt O ≤ 16.
- Voll in der Einzelfarbe gibt bei u = 1 die Lage (10,7,8), (9,7,8), t = (0,1,0). Dort ist (Q) exakt: 3 · 8 − 7 + 1 = 18. §3 greift.

**Typ (1,1,1).**
- Höchstens eine Kollision. Die Ausnahme (10,8,7) mit billiger Y-Nullfarbe fällt an §3: 3 · 8 − 8 + 1 + 1 = 18.
- Die Kapazität ist fünf. ρ = 0 gibt mindestens sechs bzw. sieben aktive Ω.

Hier fehlt kein Fall wie in L1. Bei u = 1 gibt es nur eine Y, bei u = 2 keine.

### 8. S16 §§1–3: Sättigung, Satz F, Skalarzyklen

#### 8.1 Punktweise Sättigung (S16 §1)

Hergeleitet, trägt. Die Injektivität von (2) folgt aus (1) allein. Ein Nullvektor Σ n(p₀, p₁) ⊗ a_j an (c, p) wird über n(p, q) ↦ p² + q² + (p + q)² eine Summe in den direkten Räumen p² ⊗ M_{c',p}. In einer zweiten Farbe kommen die Punkte der Matrizen getrennt vor. Also ist jedes a_j = 0. Der Verweis auf A/B ist damit nicht nötig, aber unschädlich.

Daraus folgen Σ dim Z ≤ 16 und bei 16 Ω Gleichheit überall. Die wirklichen α bilden eine Basis jedes Z_{p,q}. Die Umbasierung innerhalb einer Matrix ist eine Basisoperation auf den Ω derselben linken Matrix. Sie ändert weder die Unabhängigkeit gegen den Paar- und Y-Spann noch die rohe Hebung.

#### 8.2 Satz F (S16 §2)

Code gelesen (`four.cpp`), Lauf wiederholt. Ich habe die sechs Vollständigkeitspunkte aus S16 §2 gegen den Code geprüft:
- `genD` erzeugt die 33 Dimensionstupel als GL₃-kanonische Vertreter.
- `genX` setzt die Stellen in der beschriebenen Reihenfolge. Für jede Stelle wählt es den kleinsten Unterraum jeder Bahn des Präfix-Stabilisators in GL₄ und schränkt den Stabilisator ein. Das ist eine korrekte Bahnaufzählung.
- Die Punktsymmetrie des Dimensionstupels wird nach jeder Umbenennung durch lexikographische GL₄-Minimierung des Präfixes geprüft (`canonical`).
- Das Orbitgewicht ist 3.386.880/|Stab| mit 3.386.880 = 168 · 20.160. Die Summe wird gegen [x⁸](1 + 15x + 35x² + 15x³ + x⁴)⁷ geprüft. Den Koeffizienten 12.739.322.771 habe ich unabhängig nachgerechnet (Anhang A.2). Damit ist die erste Farbe vollständig erfasst.
- Die zweite Farbe ist auf Unterräume der Maximalräume aus (3) beschränkt, disjunkt zu M_{0,q}. (3) ist eine notwendige Folge von (2), denn die dritte Farbe wird nur gelockert. Der Mutualitätsfilter mit dim T₁ + dim T₂ + dim T₃ − dim(T₁ ∩ T₂ ∩ T₃) = 2 dim M_{0,p} ist ebenfalls notwendig. Die einzige Relation der drei Normalen durch p ist ihre Summe. Er verlangt außerdem Rang 16.
- Die dritte Farbe ist auf Unterräume der Maximalräume für r beschränkt. `check` rechnet Rang 24, Normalenrang 12, O = 16 und alle lokalen Ränge 2 · dim direkt.
- Danach werden ν = 6, die Rekonstruktion aller 21 Räume, je zwei Punkte pro Farbe und die vier Kanten geprüft (assert).

Keine Beschneidung ist hinreichend statt notwendig. Die Ausgaben stimmen mit dem Bericht überein: 7.625 Vertreter, 6.973 bestehen, 3.781 Tripel, 3.510 saturiert, 3.510 zerlegt. Ebenso a = 2 (24/24) und a = 3 (274/274). Das Handlemma (ν ≤ 6; a unabhängige Werte mit ν = 6 erzwingen Diagonalform durch Zählung 6a = 6a) ist richtig.

Eine unabhängige Neuimplementierung der Aufzählung habe ich nicht geschrieben. Das Urteil „trägt“ für Satz F stützt sich also auf das Lesen des Codes, den wiederholten Lauf und die unabhängig nachgerechnete Kontrollzahl.

#### 8.3 Skalarzyklen und Ω-Basis (S16 §3)

Hergeleitet, trägt.
- Voller Normalenrang für eine feste Basisrichtung α verlangt je Farbe mindestens zwei Punkte. ν = 6 gibt genau zwei.
- Die vier Kombinationen haben höchstens zwei Summen. Daraus folgt d₀ = d₁ = d ∉ ⟨p, q⟩, und das ist (4). Die sechs Punkte sind verschieden.
- Die Übertragung auf die Ω: An jeder Matrix ist Z_{p,q} von den α der Basis aufgespannt, die dort liegen (Diagonalform). Die wirklichen Ω dieser Matrix bilden eine Basis von Z_{p,q}. Der Basiswechsel zu den Basisrichtungen ist also eine invertierbare Transformation der Ω derselben Matrix.

Den Rang 15 der 16 Skalarprodukte habe ich gelesen (`block.py`) und den Lauf wiederholt.

### 9. S16 §§4–5: Sätze G und H

#### 9.1 Satz G

Hergeleitet, trägt mit R5. Die Schritte:
1. K_p ∩ K_{p+d} = 0 folgt aus f₁ ≤ 1.
2. Die Summe der vier rohen Gleichungen zeigt, dass die beiden K-Korrekturen an jedem Punkt der K-Farbe gleich sind.
3. Nach Austausch w ↦ w + h erfüllen sechs Rechte vier Gleichungen vom Rang drei.
4. Die sechs Punkte in A haben Rang drei und denselben Relationenraum. Also gibt es L: A → X, das die sechs Punkte auf die sechs Rechten schickt.
5. Die gehobene 16er-Relation enthält vier Ω ≠ 0 aus vier verschiedenen Matrizen. Das widerspricht der Unabhängigkeit.

Die Prüfung der 45 Fälle in `block.py` habe ich gelesen.

#### 9.2 Satz H

Hergeleitet und Code gelesen, Lauf wiederholt. Trägt mit R6.
- Die (h, l)-Tafel folgt aus κ₀ = 2 und der Kernhülle ⟨P, R⟩ ⊗ k₀. Die gemeinsame Parität l₀ = l₁ folgt aus θ = 1 mit Label null in Farbe 2.
- Die Parametrisierung ρ(p) = p + λ(off p) nach Scherung ist legitim. Die Scherung hält K fest und ändert kein K-only-Residuum.
- (5) habe ich nachgerechnet: off(p) + off(q) + off(p + q) = p × q = n(p, q).
- T_K liegt im Paar- und Y-Spann. Die Y(P, P; k₀, k₁) entsteht aus der wirklichen Y nach Abzug der reinen Paarpartner am P.
- `block.py` baut genau kk = pair(Farbe 0, P + R, k₀) + pair(Farbe 1, P + S, k₁) + Y(P, P; k₀, k₁). Je Zyklus und λ löst es (5) eindeutig mit Labelgleichheit, prüft K-only und reduziert modulo kk.
- Die Normierung S ∈ {2, 3, 4} ist vollständig, denn der Stabilisator von P, R ist auf {4, …, 7} transitiv.
- Die Ausgaben (Rang 0, 0, 2 und Code 7 ohne Parität) stimmen.

### 10. S16 §6: Anwendung und gleichzeitige Umbasierung

Hergeleitet, trägt mit R7.

**§6.1, (9,9,8).** Vier Komponenten, alle ohne transversales Label, alle erfüllen H. Die Residuen haben Rang ≤ 2 < 4.

**§6.2, (7,11,8).**
- Die transversale Klasse hat genau zwei aktive Matrizen. Zwei verschiedene Matrizen an einem festen Farbpunkt bestimmen d und damit den Zyklus. Also tragen alle Richtungen mit Label ≠ 0 denselben Zyklus.
- Die Umbasierung innerhalb dieses Zyklus konzentriert das Label in einer Komponente.
- Die drei übrigen Komponenten haben Label null in der transversalen Farbe. Die anderen Labels sind nach Parität ebenfalls null. Also sind alle Ω dort rein.
- Satz G greift.

**§6.3, (9,9,7) Paket.**
- Die beiden transversalen Matrizen (R, R + P) und (S + P, S) an der Stelle (2, P) bestimmen den Zyklus mit d = R + S + P.
- Für die drei übrigen Komponenten gilt l₂ = 0 und l₀ = l₁.
- Satz H gibt 3 > 2.

**§6.4, (11,7,7).**
- Zwei transversale Labels liegen auf verschiedenen Zyklen, denn ein Zyklus hat sechs verschiedene Punkte und kann P nicht zweimal tragen.
- Zwei Komponenten bleiben rein. Satz G greift.

**Gesamt.** Die vier Restlagen aus H6 §§5.2 und 6.1 fallen. Zusammen mit 6.1, 7.2–7.4 und der Schließung von L1 ist H6 bei θ = 1 vollständig ausgeschlossen. Mit §5 ist auch π′ = 1 bei θ = 2 ausgeschlossen. Das gilt relativ zu (IH_14) und den Eingängen in Abschnitt 1, nicht als Status.

---

## Teil 2: Was sich ergibt

Alle drei Punkte sind **vermutet**.

1. **Satz F als Handsatz (zur Frage des Auftrags).** Vermutlich ja, und für jedes a. Die Daten a = 2, 3, 4 (24/24, 274/274, 3.510/3.510 zerlegt) sprechen dafür. Der Handbeweis von S16 §2 reduziert alles auf ein Existenzlemma: Es gibt a unabhängige Werte mit ν = 6. Ein Weg dahin:
   - Die Sättigung (2) an jeder Stelle (c, p) macht jedes F_{c,p} zu einem Isomorphismus.
   - Nimm einen Wert v ≠ 0, der in einem Z_{p,q} liegt und unter diesen Werten minimale Multiplizität ν(v) hat. Dann sollte die Sättigung von p^⊥ ⊗ v an (0, p) eine zweite Matrix (p, q′) mit derselben Komponente v erzwingen, ebenso an (1, q) und (2, p + q).
   - Das ist genau die Zyklusform (4). Die Werte mit ν = 6 wären dann die minimalen Träger.
   - Induktion über a durch Übergang zu M/⟨v⟩, wobei (1) und (2) in Farbe und Punkt erhalten bleiben.

   Die Schwierigkeit: Ein Mischwert v + v′ verschiedener Zyklen kann lokal minimal aussehen. Die Isomorphie an *allen* 21 Stellen sollte das aber ausschließen. Ein solcher Handsatz würde `four.cpp` als tragenden Beleg überflüssig machen.
2. **Rohkopplung über Skalarzyklen als allgemeines Werkzeug.** Die Sätze G und H brauchen nur:
   - die Gleichheit O = |Ω| im Punktpreis, damit S16 §1 und Satz F für a = dim M greifen;
   - die K-Lage der billigen Vergleiche.

   Nächste Frage: Tragen sie auch die θ ≥ 2-Reste von H6 §7, soweit dort Binarität wie in H6 §4 erzwungen werden kann? Und tragen sie andere Gleichheitslagen mit 16 Ω, etwa in H4 und H5? Der Residuenraum modulo T_K ist eine endliche Rechnung je K-Konfiguration. Dann würde sich der Schluss „Register notwendiger Masken“ durch „Rang des Residuenraums < Zahl der Komponenten“ ersetzen lassen.
3. **Ein Rangsatz hinter dem Fünf-Richtungen-Satz.** Mit `five.cpp`, Summe als Parameter (Anhang A.4), ergeben sich unter (S1) folgende Höchstränge des Normalenspanns:

   | Σ dim L_p | 3 | 4 | 5 | 6 |
   |---|---|---|---|---|
   | Höchstrang | 3 | 6 | 8 | 9 |

   Vermutet: Unter (S1) gilt Rang ≤ min(2 Σ dim L_p − 2, 9) für Σ ≥ 4. Ein Handbeweis davon sollte aus einem Zweierdefekt folgen: Die Sättigung jeder r-Seite verbraucht zwei Normalenrichtungen, die schon anderswo gezählt sind. Mit einem solchen Satz würde §3 ohne Programm tragen. Er gäbe auch eine Schranke für Quellen mit sechs Richtungen.

---

## Anhang A: eigene Nachrechnungen

Alle Läufe im Scratchpad, Repo unverändert. Dots Prüfer: `chatgpt-14-3-h6/run.sh` (Rückgabecode 0, rund 7 s) und `chatgpt-14-3-h6-sechzehn/run.sh` (Rückgabecode 0, rund 30 s), beide mit `PYTHONSAFEPATH=1` aus Kopien.

**A.1 Der fehlende Labeltyp.** Dots `arith.py` mit einer geänderten Zeile: `if theta!=1:continue` statt `if theta<2:continue`. Aus `chatgpt-14-3-h6/` gestartet. Ausgabe für u = 0:

```
higher theta, u 0 Omega 17
(1, (0, 1, 2), 'same Y null') {'aligned': 24, 'budget': 1320, 'cap_K5': 120, 'generic': 24, 'kernel triples': 6} ...
(1, (1, 1, 1), 'different Y null') {'aligned': 234, 'budget': 966, 'cap_K5': 552, 'generic': 234, 'kernel triples': 6} ...
```

Dots eigene Labelregeln lassen also bei θ = 1 beide Y mit gleicher Nullfarbe zu (δ = (0,1,2) sortiert). Das ist nur ein Beleg für die Existenz des Falls. Der Ausschluss steht in 7.3.

**A.2 Kontrollzahlen.**

```python
import numpy as np
def pw(c,e):
  r=[1]
  for _ in range(e): r=np.convolve(r,c).tolist()
  return r
print(pw([1,7,7,1],7)[5], pw([1,15,35,15,1],7)[8])   # 730541 12739322771
```

**A.3 Budget des Falls aus L1.**

```python
# pi'=2, (u,dO,qO)=(0,1,1), |Omega|=17, both Y with null colour c:
# delta=(0,2,1) on (c,d,e). (Q): 3(w+t)-beta >= 17-j, j=(2,0,0);
# t_c=0, t_e=0 (e-label at P1 and P2), t_d<=2; beta>=w; sum beta=25.
sol=[]
for bc in range(1,26):
  for bd in range(1,26-bc):
    be=25-bc-bd
    if be<1: continue
    def ok(b,j,tmax):
      return [(w,t) for w in range(1,b+1) for t in range(tmax+1) if 3*(w+t)-b>=17-j]
    oc,od,oe=ok(bc,2,0),ok(bd,0,2),ok(be,0,0)
    if oc and od and oe: sol.append(((bc,bd,be),oc,od,oe))
print("budgets",len(sol))                                   # 6
print("max beta_d",max(s[0][1] for s in sol))               # 8
print("any beta-w>=2", any(b-w>=2 for s in sol
      for b,opts in zip(s[0],s[1:]) for w,t in opts))       # False
print("t_d=0 possible", [s[0] for s in sol
      if any(t==0 for w,t in s[2])])                        # []
```

Das bestätigt die Schritte 2–4 in 7.3: β_d ≤ 8, ρ = 0 und t_d ≥ 1 in jedem zulässigen Budget.

**A.4 Fünf-Richtungen-Programm mit Summe als Parameter.** `five.cpp` unverändert bis auf `rec(1,D,L)` mit D aus der Kommandozeile und ohne die Schlussprüfung auf 730.541. Ergebnisse:

| D | Tupel | Höchstrang |
|---|---|---|
| 3 | 14.070 | 3 |
| 4 | 121.373 | 6 |
| 5 | 730.541 | 8 |
| 6 | 3.162.824 | 9 |

---

## Gelesen, Offenlegung, Verbrauch

- **Gelesen:**
  - `CLAUDE.md` und der Auftrag;
  - von `PROTOKOLL.md` die Gliederung sowie die Abschnitte 1, 2, 4 und 5; der Kopf von `STATUS.md`, das Ende von `LOG.md`, die Dateinamen in `versuche/` (kein Eintrag zu H6; `V-TZ-theta-zwei-kopplung.md` betrifft θ ≥ 2 und wurde nur im Kopf gelesen);
  - H6 ganz, S16 ganz, GL-H5 ganz;
  - theta §§1–7, normalen §§1–2.3, kappa §§1, 3, 4.1, acht §§2–4, KD §§0–2.3, PD §2 und die Stelle zur generischen Ausrichtung, GP Kopf, §2.1 und §3 (Satz E);
  - der Code: in `chatgpt-14-3-h6/` die Dateien `five.cpp`, `arith.py`, `geometry.py` und `run.sh`; in `chatgpt-14-3-h6-sechzehn/` die Dateien `four.cpp`, `block.py` und `run.sh`. Nicht gelesen: `low_budgets.py`, `keil_obstruction.py` (betreffen §7 bzw. Nebenrechnungen), `two.cpp`, `three.cpp` (nur deren Ausgaben).
- **Nachgerechnet:** die beiden `run.sh` aus Kopien im Scratchpad, Rückgabecode jeweils 0; dazu Anhang A.
- **Offenlegung:** Das Projektgedächtnis enthielt nichts zu diesem Auftrag. Ich habe nichts hineingeschrieben.
- **Verbrauch:** eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit rund 40 s für die beiden Prüfer, rund 1 min für Anhang A.
