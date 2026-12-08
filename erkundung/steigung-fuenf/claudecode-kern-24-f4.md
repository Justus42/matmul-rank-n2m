Außerhalb der Stufen, ungeprüft, kein Status.

# Der Kern m = 24, ℓ = 25 über F₄: Reduktion des Rahmenproblems

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-kern-24-f4.md`. Einzelne Claude-Code-Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle.

## Urteil

**hergeleitet (Prosa)** — Ob der Kern m = 24, ℓ = 25 (Kernindex 0) über F₄ einen Konik-Rahmen (i) bis (iii) trägt, entscheidet diese Rechnung nicht: Sie fand weder einen Widerspruch noch einen Rahmen. Die exakte Reduktion schließt jeden Rahmen aus, dessen Zeilen nur die drei F₂-rationalen y-Punkte benutzen, erzwingt f_y ≥ 8, 12, 8, 4, 4 Rahmenelemente an den fünf y-Punkten und führt das Problem auf eine SAT-Instanz mit 7,9 Millionen Variablen und 31,9 Millionen Klauseln, deren Daten bis auf einen Rest der Dimension 6 in vier gleichartige lokale Stücke der Dimension 22 zerfallen. Die Positivkontrolle gelingt nur eingeschränkt: Dieselbe Methode findet HK4 und HK5 über F₄, wenn die y-Punkte auf F₂ beschränkt sind (beim Kern ist das ausgeschlossen), scheitert aber an HK5 mit allen fünf y-Punkten in 25 Minuten, obwohl sie bei vorgegebenen Etiketten in 0,1 Sekunden löst; mit dieser Methode halte ich eine Entscheidung am Kern deshalb für aussichtslos (§6).

## 0. Quellen, Abgrenzung, Lizenz

**übernommen (Quelle)** — Gelesen: `CLAUDE.md`, `versuche/README.md` und `versuche/V-C1-kompression-zusammenlegen.md`, `erkundung/steigung-fuenf/claudecode-kern-24.md` (PR #768) mit den Skripten daneben (`claudecode-kern-24.py`, `claudecode-kern-24_lib.py`, `claudecode-kern-24-schritt3.py`, `claudecode-kern-24_f4.py`), `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` §1 und §3, `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-rang-zwei.md` §1 bis §3. Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben. Aus diesen Dateien wurde mir nichts eingeblendet.

**übernommen (Quelle)** — Aus `claudecode-kern-24.md` übernehme ich den Bau des Kerns (Kernindex 0 in `w0_m6_f2.txt`, Drehungen g_i, Anbaupaar A = [e₁ e₂], B^{(i)} = v_i e_{k₀}ᵀ) und die HK-Kontrollen m = 4, 5 (`load_hk`, `split_hk_f2` in `claudecode-kern-24-schritt3.py`). Die Skripte hier rufen diese Funktionen auf und verändern sie nicht. Aus Fable §1.3 bis §1.5 übernehme ich W_y, die Rahmenbedingungen (i) bis (iii), die Rückrichtung „Rahmen ⇒ Verfahren" und (KR).

**hergeleitet (Prosa)** — Neu geschrieben sind die lineare Algebra über F₄ (`_gf4.py`), die intrinsischen Rahmendaten mit Umrechnung in ein Verfahren und Brent-Prüfung über F₄ (`_rahmen.py`), die SAT-Kodierung (`_sat.py`) und die beiden Aufrufskripte (`_reduktion.py`, `_kontrolle.py`). Die Brent-Prüfung ist unabhängig vom SAT-Teil: Sie rechnet den vollen Tensor Σ_s α_s⊗β_s⊗γ_s der Größe 3·2·2·m·3·m aus und vergleicht ihn mit ⟨3,2,m⟩.

**übernommen (Quelle)** — Lizenz nach Protokoll 11.3: Der SAT-Löser ist CaDiCaL 1.9.5 (und zum Vergleich Kissat 4.0.4) aus dem Paket `python-sat` (MIT-Lizenz), per `pip` installiert und als externe Abhängigkeit aufgerufen. Nichts davon liegt im Repo, nichts ist kopiert.

## 1. Exakte Formulierung

**hergeleitet (Prosa)** — Koordinaten. S = span{C_t}, X = S^⊥ ⊂ K^{3×m}, d = dim X = 3m − ℓ. V = K²⊗X mit Koordinaten (a, b) ∈ K^{2d}; die Spalte x⊗B (Zeilen b₀, b₁ von B) ist v = (x b₀, x b₁). Die y-Kontraktion ist κ_y(a, b) = y₀a + y₁b. Dazu:
- reine Spalten zum Punkt x: P_x = {(x b₀, x b₁) : b_j ∈ E′_x}, E′_x = {b ∈ K^m : x bᵀ ∈ X}, also dim P_x = 2 e_x;
- W_y = span{A_t w_y y B_t} mit w_y = (y₁, y₀) (Charakteristik 2), Z_y = κ_y⁻¹(W_y) ⊂ V;
- reine Zeilen zum Punkt y: R_y = Z_y^⊥ ⊂ V^*, q_y = dim R_y = d − dim W_y.

**hergeleitet (Prosa)** — Äquivalenz. Ein Konik-Rahmen (i) bis (iii) ist genau eine Basis (c_s) von V mit c_s ∈ P_{x_s}, deren duale Basis (d_s) die Bedingung d_s ∈ R_{y_s} erfüllt. Begründung: (i) ist c_s ∈ P_{x_s}. Nach Fable (1.3) ist eine Zeile zum Punkt y auf V die Form d = (y₀c̄, y₁c̄) mit c̄ ⊥ W_y, und d(v) = c̄(κ_y v); das ist genau d ⊥ Z_y, also (ii). (iii) ist d_s(c_{s′}) = δ_{ss′}. Die Umrechnung in ein Verfahren (C aus c̄ durch Lift und Korrektur mit λ_u C_u nach Fable (1.3)) steht in `frame_to_terms`, die Probe in `brent_f4`.

**hergeleitet (Prosa)** — Gleichwertige Formen, die die Reduktion benutzt:
- (U) V = ⊕_y U_y mit U_y = span{c_s : y_s = y}. Jedes U_y wird von reinen Spalten aufgespannt, und Z_y ⊂ ⊕_{y′≠y} U_{y′}. Denn die d_s der Gruppe y verschwinden genau auf ⊕_{y′≠y} U_{y′}, und d_s ⊥ Z_y für alle s der Gruppe heißt Z_y ⊂ ⊕_{y′≠y} U_{y′}.
- (KR) ist das Bild von (U) unter κ_y: X_y = κ_y(⊕_{y′≠y} U_{y′}) ⊇ W_y, G_y = κ_y(U_y), f_y = dim U_y, Σ_y f_y = 94.
- Zerlegung der Eins: Id_V = Σ_{x,y} M_{xy} mit M_{xy} ∈ P_x⊗R_y und Σ rank M_{xy} = 94. Für jedes Etikett (y, x) ist daher die Zahl der Rahmenpaare höchstens rank(R_y × P_x) (Paarungsrang).

**hergeleitet (Prosa)** — Erzwungene Teile. Aus (U) folgt K_y := ∩_{y′≠y} Z_{y′} ⊂ U_y, denn K_y liegt in jedem ⊕_{y″≠y′} U_{y″} mit y′ ≠ y, und der Schnitt dieser Summen ist U_y. Also f_y ≥ dim K_y. Ist K_y ≠ 0, muss der Punkt y benutzt werden.

## 2. Reduktion mit Größen

### 2.1 Grunddaten

**hergeleitet (Prosa)** — Rohausgabe §9.1. Kern m = 24, ℓ = 25 über F₄:

| Größe | Wert |
|---|---|
| d = dim X, n = dim V | 47, 94 |
| x-Punkte von P²(F₄) mit P_x ≠ 0 | alle 21 |
| dim P_x | 001: 16, 110: 18; 010, 011, 100, 101: 14; die übrigen 15: 10 |
| y-Punkte 01, 10, 11, 12, 13 (2 = ω, 3 = ω²) | dim W_y = 21, 17, 21, 25, 25 |
| q_y = dim R_y | 26, 30, 26, 22, 22 (Summe 126) |
| Spann aller P_x, aller R_y | 94, 94 |
| Etiketten (y, x) | 105, davon 2 mit Paarungsrang 0; Summe der Paarungsränge 480 |

**hergeleitet (Prosa)** — Die Zahlen q_y sind die Schranken f_y ≤ q_y aus (KR) und stimmen mit `claudecode-kern-24.md` §3.2 überein (126 ≥ 94).

### 2.2 Schnitte der Z_y und erzwungene Teile

**hergeleitet (Prosa)** — dim Z_y = 68, 64, 68, 72, 72. Alle Paarschnitte (38 bis 50) werden von reinen Spalten aufgespannt. Unter den Dreierschnitten hat nur {01, 10, 11} (dim 12) vollen reinen Spann; die übrigen haben Dimension 16 bis 24 bei reinem Spann 0, 4 oder 8. Der Fünferschnitt ist 0. Je drei R_y bilden eine direkte Summe, je vier nicht.

**hergeleitet (Prosa)** — Die erzwungenen Teile haben dim K_y = 8, 12, 8, 4, 4 (y = 01, 10, 11, 12, 13), und keines enthält einen reinen Vektor. Folgerungen:
- Jeder Rahmen benutzt alle fünf y-Punkte, mit f_y ≥ 8, 12, 8, 4, 4.
- Insbesondere gibt es keinen Rahmen, dessen Zeilen nur die drei F₂-rationalen Punkte 01, 10, 11 benutzen: K_12 = K_13 ≠ 0. Das ist schärfer als die F₂-Aussage aus PR #768, weil hier die Spalten über F₄ frei sind.
- Eine Propagation über die K_y bringt nichts Neues: K_{y′} ⊂ Z_y für y ≠ y′ gilt schon nach Definition, und d_s ⊥ Z_{y_s} enthält deshalb d_s ⊥ K_{y′} für alle y′ ≠ y_s.
- Der Spielraum über die Zählung ist Σ_y (q_y − f_y) = 126 − 94 = 32 bei Σ_y dim K_y = 36.

### 2.3 Galois-Wirkung

**hergeleitet (Prosa)** — Kern, A_t, B_t, C_t sind über F₂ definiert. Der Frobenius φ: a ↦ a² bildet P_x auf P_{φ(x)} und R_y auf R_{φ(y)} ab (in der Rohausgabe geprüft: beides „True"). Er vertauscht y = 12 und 13 und permutiert die x-Punkte. Mit einem Rahmen ist sein Bild wieder ein Rahmen, deshalb darf man o. B. d. A. f_12 ≤ f_13 annehmen. Mehr gibt Galois hier nicht her: Ein Galois-invarianter Rahmen müsste f_12 = f_13 haben und hätte Paare (s, φ(s)), aber Invarianz ist nicht erzwungen.

### 2.4 Die vier gedrehten Sechserkerne und der angebaute Block

**hergeleitet (Prosa)** — X ∩ (Spaltengruppe i) hat für jede der vier Gruppen die Dimension 11 = dim W₀ des Sechserkerns. Setzt man V_i = K²⊗(X ∩ Gruppe i) (dim 22), so ist V_loc = ⊕_i V_i von der Dimension 88. Es bleibt ein Rest V/V_loc der Dimension 6 (dim X = 4·11 + 3). Die Strukturdaten zerfallen fast ganz:
- K_y = ⊕_i (K_y ∩ V_i) mit lokalen Dimensionen 2, 3, 2, 1, 1 je Gruppe.
- Z_y ∩ V_i hat die Dimension 16, 15, 16, 17, 17, in jeder Gruppe gleich.
- P_x ∩ V_loc = p_x − 2 für alle x außer 001; P_001 liegt ganz in V_loc. Modulo V_loc hat also jedes P_x höchstens die Dimension 2.
- Beim Sechserkern selbst (dim X = 12) sind die dim K_y ebenfalls 2, 3, 2, 1, 1.

**hergeleitet (Prosa)** — Einschränkungslemma. Sei ein Verfahren für ⟨3,2,24⟩ über F₄ mit genau diesen 25 Blöcken und 94 Rang-eins-Termen gegeben. Setzt man alle Spalten von B außerhalb der Gruppe i auf null und liest nur die Ausgabespalten der Gruppe i, entsteht ein Verfahren für ⟨3,2,6⟩. Die Blöcke der anderen Gruppen fallen weg. Der angebaute Block hat γ-Träger nur in den Zeilen k ∈ {1, 2, 3, 4, 19, 20, 21, 22}, also nur in den Gruppen 0 und 3 (Rohausgabe). In den Gruppen 1 und 2 bleiben deshalb die sechs Blöcke der Gruppe (mit B und C auf die Gruppe beschnitten) plus N_i Rang-eins-Terme; das sind die Terme, deren β und γ beide in der Gruppe nicht verschwinden, und ihr α = x yᵀ bleibt vom Rang eins. Nach der übernommenen Identität r + ℓ = 6m + Δ_A (Fable §0 nach Wegekarte §1.5) mit Δ_A ≥ 0 folgt N_i + 12 ≥ 36, also N_i ≥ 24. Gleichheit heißt Δ_A = 0, nach Fable (1.4) also: Der eingeschränkte Kern trägt einen Rahmen über F₄.

**hergeleitet (Prosa)** — Der eingeschränkte Kern ist fest bestimmt. Beim Kern m = 24 sind die C_t eindeutig (Lösungsraum der Dimension 0, Rohausgabe). Für jede Gruppe g sind (A_t, B_t|_g, C_t|_g), t in Gruppe g, exakte Kerne mit ℓ = 6 in Breite 6: Die Blockgleichungen gelten, dim X = 12, q_y = 7, 8, 7, 6, 6, wie beim Sechserkern. Beim Sechserkern selbst ist C_t dagegen nicht eindeutig: B_uNA_u = 0 für alle u hat die Lösung N = Φ ∉ span{C_t} (Rohausgabe). Ob der eingeschränkte Kern mit dem gedrehten Sechserkern bei λ = 0 übereinstimmt, habe ich nicht verglichen; für das Lemma ist das gleichgültig.

**offen** — Das Lemma gibt keinen Widerspruch. Ein Rang-eins-Term kann in mehreren Gruppen zugleich wirken oder in keiner (β-Träger in einer Gruppe, γ-Träger in einer anderen). Eine Summe der N_i ist deshalb nicht an 94 gebunden. Ob die eingeschränkten Kerne der Gruppen 1 und 2 über F₄ einen Rahmen tragen, habe ich nicht entschieden. Die Gruppen 0 und 3 enthalten zusätzlich den eingeschränkten angebauten Block (β vom Rang 1); dafür habe ich keine saubere Schranke hergeleitet.

### 2.5 Exakter Filter

**hergeleitet (Prosa)** — Den iterierten Biorthogonalitätsfilter (B) aus V-C1 vollständig über F₄ zu rechnen, lässt die Größe nicht zu: Es gibt Σ_x (4^{e_x} − 1)/3 = 136 185 reine Spalten bis auf Skalare, aber etwa 4^{26}/3 ≈ 1,5·10¹⁵ reine Zeilen allein zu y = 01. Nach `claudecode-kern-24.md` §3.2 hat der größte Fixpunkt von (B) ohnehin vollen Spann. Den Filter ersetzt hier die exakte lineare Reduktion aus §2.2 bis §2.4. Sie benutzt die Gruppierung nach y, die (B) nicht sieht.

## 3. Methode und Begründung

**hergeleitet (Prosa)** — Gewählt: SAT über F₂-Koordinaten. Kodierung (`_sat.py`):
- Jeder F₄-Eintrag von c_s und d_s sind zwei Boolesche Variablen (Real- und ω-Teil), dazu je s eine One-hot-Wahl von x_s, y_s und dem Etikett (y_s, x_s).
- Zugehörigkeit c_s ∈ P_{x_s} und d_s ∈ R_{y_s} über die reduzierte Stufenform von P_x bzw. R_y, bedingt auf das gewählte Etikett (lineare XOR-Ketten).
- Biorthogonalität d_s(c_t) = δ_{st}: n² F₄-Gleichungen, bilinear, über UND-Hilfsvariablen und XOR-Ketten.
- Symmetriebrechung: Etiketten aufsteigend sortiert; in jedem Etikett-Block sind die c_s die reduzierte Stufenbasis ihres Spanns (führender Eintrag 1, Nullen an den übrigen Leitpositionen des Blocks, Leitpositionen aufsteigend). Das ist zulässig, weil man innerhalb eines Blocks die c_s durch eine invertierbare Matrix und die d_s durch die inverse Transponierte ersetzen darf; die Zugehörigkeit bleibt erhalten.
- Kardinalitäten: |{s : y_s = y}| ≤ q_y, |{s : x_s = x}| ≤ 2e_x, Etikett (y, x) höchstens Paarungsrang-mal.

**hergeleitet (Prosa)** — Warum SAT und nicht die anderen Wege:
- Rückverfolgung mit Filter: Der Filter greift über F₄ nicht (§2.5), und die Zeilenräume sind zu groß zum Aufzählen.
- Lineares System mit Zusatzbedingungen: Die Bedingung ist bilinear (Spalten und duale Zeilen zugleich); linear wird sie erst nach Festlegen der U_y, und deren Wahl ist gerade das kombinatorische Problem.
- Gröbner über F₂-Koordinaten: Dieselben bilinearen Gleichungen in rund 2·2·94² ≈ 35 000 Unbekannten plus Etikettwahl; ohne Zerlegung keine Aussicht.
- SAT verbindet die diskrete Etikettwahl mit den F₂-linearen Bedingungen direkt, ist an HK prüfbar und liefert bei Erfolg ein Zertifikat, das unabhängig gegen Brent geprüft wird.

## 4. Ergebnis am Kern

**hergeleitet (Prosa)** — Die Instanz für den Kern über F₄ mit allen fünf y-Punkten hat 7 943 841 Variablen, 31 905 083 Klauseln und 88 018 827 Literale (gezählt ohne Aufbau, Rohausgabe §9.3). Ich habe sie nicht gelöst. Grund ist §5: Schon HK5 über F₄ mit allen fünf y-Punkten (96 946 Variablen, 418 131 Klauseln) findet mit CaDiCaL in 16,7 Minuten und mit Kissat in 25 Minuten keinen Rahmen. Die Kern-Instanz ist rund 76-mal so groß, und die Biorthogonalität wächst mit n³.

**hergeleitet (Prosa)** — Was entschieden ist:
- Kein Rahmen über F₄ mit Zeilen nur in den drei F₂-rationalen y-Punkten (§2.2).
- Jeder Rahmen hat f_y ≥ 8, 12, 8, 4, 4 und f_y ≤ 26, 30, 26, 22, 22, o. B. d. A. f_12 ≤ f_13.
- Das Problem zerfällt bis auf einen sechsdimensionalen Rest in vier gleichartige lokale Stücke der Dimension 22 (§2.4).

**offen** — Ob der Kern über F₄ einen Konik-Rahmen trägt, ist nicht entschieden. Ebenso offen ist, ob die eingeschränkten Kerne der Gruppen (§2.4) über F₄ einen tragen.

## 5. Positivkontrolle

**hergeleitet (Prosa)** — HK m = 5 und m = 4 über F₄, dieselbe Kodierung, Löser CaDiCaL und Kissat, Rohausgabe §9.2:

| Fall | n | y-Punkte | Variablen / Klauseln | Ergebnis | Zeit |
|---|---|---|---|---|---|
| HK4 | 16 | nur F₂ (01, 10, 11) | 49 698 / 208 645 | Rahmen, Brent über F₄ fehlerfrei | CaDiCaL 57,5 s; Kissat 65,2 s |
| HK5 | 20 | nur F₂ | 88 766 / 371 109 | Rahmen, Brent über F₄ fehlerfrei | Kissat 180,9 s; CaDiCaL ohne Ergebnis nach 15 min; MapleChrono ohne Ergebnis nach 3 min (abgebrochen) |
| HK4 | 16 | alle fünf | 55 190 / 239 275 | kein Ergebnis | Kissat 20,8 min |
| HK5 | 20 | alle fünf | 96 946 / 418 131 | kein Ergebnis | CaDiCaL 16,7 min; Kissat 25 min |
| HK5, Etiketten des bekannten Rahmens vorgegeben | 20 | alle fünf | 96 946 / 418 131 | Rahmen, Brent fehlerfrei | 0,1 s |
| HK5, nur y-Etiketten des bekannten Rahmens vorgegeben | 20 | alle fünf | 96 946 / 418 131 | kein Ergebnis | CaDiCaL rund 13 min |

**hergeleitet (Prosa)** — Reduktionsdaten HK5 über F₄ (Rohausgabe §9.1): dim X = 10, n = 20, q_y = 7, 7, 6, 5, 5, dim K_y = 2, 2, 1, 0, 0 ohne reine Vektoren. Anders als beim Kern ist bei HK5 ein Rahmen nur mit den F₂-Punkten nicht ausgeschlossen (K_12 = K_13 = 0), und der bekannte HK-Rahmen ist ein solcher.

**hergeleitet (Prosa)** — Wertung der Positivkontrolle:
- Die Kodierung ist richtig: Der bekannte HK5-Rahmen erfüllt sie (Belegung als Annahmen: erfüllbar in 0,0 s), und jeder gefundene Rahmen besteht die unabhängige Prüfung (Zugehörigkeit, Dualität, volle Brent-Gleichungen über F₄). Die gefundenen Rahmen liegen als Dateien `claudecode-kern-24-f4_rahmen-hk4-F2.txt` und `claudecode-kern-24-f4_rahmen-hk5-F2.txt` daneben. Der HK4-Rahmen benutzt echte F₄-Einträge (x-Punkt 123, drei Terme mit ω-Einträgen), der gefundene HK5-Rahmen ist F₂-rational.
- Die Forderung „dasselbe Verfahren muss bei HK5 über F₄ einen Rahmen finden" ist nur mit der Einschränkung auf die F₂-rationalen y-Punkte erfüllt. Das ist ein zulässiger Fall derselben Suche, denn ein Rahmen mit weniger y-Punkten ist ein Rahmen. Ohne diese Einschränkung findet die Suche bei HK5 in 25 Minuten nichts.
- Die Schwierigkeit liegt in der Etikettwahl: Mit den Etiketten des bekannten Rahmens löst der Löser in 0,1 s, mit den y-Etiketten allein nicht in 13 Minuten. Die bilineare Biorthogonalität ist bei festen Etiketten leicht, die Wahl der x-Punkte ist schwer.
- Beim Kern ist die Einschränkung auf F₂-Punkte nach §2.2 ausgeschlossen. Die Kontrolle zeigt also, dass die Methode für die volle Fünf-Punkte-Suche schon bei n = 20 zu schwach ist.

## 6. Was eine Entscheidung kosten würde

**hergeleitet (Prosa)** — Direkter Weg mit derselben Kodierung. Die Instanz (7,9 Mio. Variablen, 31,9 Mio. Klauseln, 88 Mio. Literale) passt in den Speicher eines Lösers (grob 2 bis 4 GB), der Aufbau ist kein Hindernis. Das Hindernis ist die Suche:
- Die Biorthogonalität wächst mit n³ (4·94³ ≈ 3,3 Mio. UND-Variablen), die Etikettwahl mit 105^94 vor Symmetriebrechung.
- An den Kontrollen scheitert die Fünf-Punkte-Suche schon bei n = 16 und n = 20 in 20 bis 25 Minuten (§5); für n = 94 gibt es keine belastbare Hochrechnung. Ich erwarte mit dieser Kodierung keinen Abschluss in Tagen und keinen in einem weiteren Block von 30 Minuten.
- §5 zeigt, wo die Arbeit liegt: in der Wahl der Etiketten (y_s, x_s). Bei festen Etiketten ist der Rest leicht. Eine Suche, die zuerst die Etiketten (oder die Räume U_y) mit linearen Notwendigkeitsbedingungen beschneidet und erst dann Spalten und Zeilen löst, wäre der naheliegende nächste Schritt.

**hergeleitet (Prosa)** — Was eine Entscheidung realistisch bräuchte (nicht begonnen, kein Folgelauf ohne Absprache):
- Fallaufteilung nach (KR): f_y mit 8, 12, 8, 4, 4 ≤ f_y ≤ 26, 30, 26, 22, 22, Σ f_y = 94, f_12 ≤ f_13 ergibt 24 749 Fälle (47 005 ohne Galois). Jeder Fall ist eine Instanz derselben Größe, nur mit festen Kardinalitäten; das verteilt die Arbeit, verkleinert sie aber nicht.
- Kleinere Kodierung: nur die Spalten c_s und die Gruppierung U_y als Unbekannte, die Bedingung Z_y ⊂ ⊕_{y′≠y} U_{y′} als Rangbedingung. Das spart die dualen Zeilen und den n³-Teil, die Bedingung wird aber nichtlinear in anderer Form.
- Lokal-global-Zerlegung nach §2.4: zuerst die vier eingeschränkten Sechserkerne (n = 24, je Instanz etwa 680 000 Klauseln, Größe wie HK5) entscheiden. Das gibt nach dem Einschränkungslemma nur N_i ≥ 24 oder N_i ≥ 25, also keine Entscheidung für den Kern, aber Kenntnis der lokalen Rahmen, auf die eine Suche über den Rest V/V_loc (dim 6) aufsetzen könnte, wenn man zusätzlich zeigt, dass ein Rahmen o. B. d. A. lokal gewählt werden kann. Das ist nicht gezeigt.

**offen** — Meine Einschätzung: Eine Entscheidung braucht zuerst eine strukturelle Aussage (etwa, dass ein Rahmen o. B. d. A. mit der Zerlegung V_loc ⊕ Rest verträglich ist, oder eine Rangschranke für die Zerlegung der Eins Id_V = Σ M_{xy}). Erst danach wird die Rechnung klein. Ohne sie ist die Kosten-Größenordnung nicht abschätzbar; ich würde keinen großen Rechenlauf empfehlen.

## 7. Aufruf, Laufzeit, Verbrauch

**hergeleitet (Prosa)** — Umgebung: Python 3.13.18, numpy 2.5.3, python-sat 1.9.dev26 (CaDiCaL 1.9.5, Kissat 4.0.4, MapleChrono), vier Kerne. Alle Aufrufe im Verzeichnis `erkundung/steigung-fuenf/`. Zeitgrenzen setzt `timeout` von außen. Ein abgelaufener Lauf schreibt nach der Kodierungszeile nichts mehr.

| Aufruf | Start | Laufzeit | Ergebnis |
|---|---|---|---|
| `python3 claudecode-kern-24-f4_reduktion.py all` | 20:21 | 2,7 s | §9.1 |
| `python3 claudecode-kern-24-f4_kontrolle.py count {hk4,hk5,six,k24} ALL`, `count {hk4,hk5} F2` | 20:21 | k24 11,6 s, sonst < 1 s | §9.3 |
| `python3 claudecode-kern-24-f4_kontrolle.py solve hk4 F2 kissat404` | 20:09:58 | 65,2 s | Rahmen |
| `python3 claudecode-kern-24-f4_kontrolle.py solve hk4 F2 cadical195` | 20:11:11 | 57,5 s | Rahmen (schreibt die HK4-Datei) |
| `timeout 870 python3 claudecode-kern-24-f4_kontrolle.py solve hk5 F2 kissat404` | 20:18:10 | 180,9 s | Rahmen (schreibt die HK5-Datei) |
| `timeout 870 python3 claudecode-kern-24-f4_kontrolle.py solve hk5 F2 maplechrono` | 20:18:10 | 3 min, von Hand beendet | – |
| `timeout 1500 python3 claudecode-kern-24-f4_kontrolle.py solve hk5 ALL kissat404` | 20:07:47 | 1500 s | Zeitgrenze |
| `timeout 1250 python3 claudecode-kern-24-f4_kontrolle.py solve hk4 ALL kissat404` | 20:12:12 | 1250 s | Zeitgrenze |
| `timeout 800 python3 claudecode-kern-24-f4_kontrolle.py known hk5` | 20:19:02 | (a) 0,0 s, (b) 0,1 s, (c) bis zur Zeitgrenze | §9.2 |
| HK5 alle fünf y-Punkte, CaDiCaL, Aufrufer aus dem Notizverzeichnis | 20:01:11 | 1000 s | Zeitgrenze |
| HK5 nur F₂, CaDiCaL, Aufrufer aus dem Notizverzeichnis | um 20:03 | 900 s | Zeitgrenze |

**hergeleitet (Prosa)** — Die beiden letzten Zeilen liefen mit kleinen Aufrufern außerhalb des Repos. Sie rufen dieselben Funktionen `FR.hk`, `SAT.build` (mit denselben y-Punkten) und `SAT.solve` mit CaDiCaL 1.9.5 auf wie `_kontrolle.py solve hk5 ALL` bzw. `solve hk5 F2`, also dieselbe Formel. Ihre Kodierungsgrößen stehen in §9.2.

**hergeleitet (Prosa)** — Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke: Block 1 von 19:34 bis 20:04 (Reduktion, Erkundung, Validierung der Kodierung am bekannten Rahmen, erste SAT-Läufe mit früheren Kodierungsständen), Block 2 von 20:04 bis 20:33 (alle Läufe dieser Tabelle außer den beiden Notizverzeichnis-Läufen, die um 20:01 und 20:03 begannen). Bis zu vier Prozesse liefen parallel. In Block 1 blieben mit einer früheren, dichteren Zugehörigkeitskodierung HK5 alle fünf Punkte (rund 12 min) und HK4 alle fünf Punkte (rund 7 min) ohne Ergebnis, HK4 nur F₂ fand einen Rahmen in 175 s. Diese Läufe sind nicht Teil der Rohausgabe. Nach 20:33 lief keine Rechnung mehr.

## 8. SHA-256 der Skripte

```
da54928c6361f3289315662828dcc326ef5e3c30b5ccdc352e932d941f87a657  claudecode-kern-24-f4_gf4.py
86833d4a3061717e5b262ee97fe3c9a855886d11baaf0abc557a09872b59ae0b  claudecode-kern-24-f4_rahmen.py
eaed2ab42897bc491091c2760b9e91ffbe9260e0eb358e252599b5c9c766c3a7  claudecode-kern-24-f4_sat.py
160b0d91e5458b46828410d2d7189ce74ffa961634b21d1fed6830ed3463b3c7  claudecode-kern-24-f4_reduktion.py
9ca66a9324dab6fe7b2ee9223e03031b508793f4e1f646a6776683b3af875d85  claudecode-kern-24-f4_kontrolle.py
d852c0a2c8e5d173e904ee7a7b74a885e0e86459b3e7b6a4b71677c8764e7969  claudecode-kern-24-f4_rahmen-hk4-F2.txt
8a6c0d239fed202ad83ac5737f9b812b8b27e7228d62e01e6fa1ee31eaa6c7a0  claudecode-kern-24-f4_rahmen-hk5-F2.txt
```

**übernommen (Quelle)** — Mitbenutzt und unverändert: `claudecode-kern-24.py`, `claudecode-kern-24_lib.py`, `claudecode-kern-24-schritt3.py` (PR #768) und `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`.

## 9. Rohausgabe

### 9.1 Reduktion (`_reduktion.py all`)

```
=== hk5: m=5, blocks=5, dim X=10, n=dim V=20
dim P_x {'001': 2, '010': 2, '011': 4, '012': 2, '013': 2, '100': 2, '101': 2, '102': 2, '103': 2, '110': 4, '111': 4, '112': 2, '113': 2, '120': 2, '121': 2, '122': 2, '123': 2, '130': 2, '131': 2, '132': 2, '133': 2}
dim W_y {'01': 3, '10': 3, '11': 4, '12': 5, '13': 5}
dim R_y {'01': 7, '10': 7, '11': 6, '12': 5, '13': 5} sum 30
span P 20 span R 20
e_x and w_xy:
 x 001 e_x 1 w_xy {'01': 0, '10': 1, '11': 0, '12': 0, '13': 0}
 x 010 e_x 1 w_xy {'01': 1, '10': 0, '11': 0, '12': 0, '13': 0}
 x 011 e_x 2 w_xy {'01': 0, '10': 0, '11': 2, '12': 0, '13': 0}
 x 012 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 013 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 100 e_x 1 w_xy {'01': 0, '10': 1, '11': 0, '12': 0, '13': 0}
 x 101 e_x 1 w_xy {'01': 0, '10': 1, '11': 0, '12': 0, '13': 0}
 x 102 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
 x 103 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
 x 110 e_x 2 w_xy {'01': 1, '10': 0, '11': 1, '12': 0, '13': 0}
 x 111 e_x 2 w_xy {'01': 1, '10': 0, '11': 1, '12': 0, '13': 0}
 x 112 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 113 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 120 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 121 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
 x 122 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 123 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 130 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 131 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
 x 132 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 133 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
labels (y,x): 105 with pairing rank 0: 15 sum of pairing ranks: 100
 Z cap ['01'] dim 13 pure span 13 | dim sum R 7
 Z cap ['10'] dim 13 pure span 13 | dim sum R 7
 Z cap ['11'] dim 14 pure span 14 | dim sum R 6
 Z cap ['12'] dim 15 pure span 15 | dim sum R 5
 Z cap ['13'] dim 15 pure span 15 | dim sum R 5
 Z cap ['01', '10'] dim 6 pure span 6 | dim sum R 14
 Z cap ['01', '11'] dim 7 pure span 7 | dim sum R 13
 Z cap ['01', '12'] dim 8 pure span 8 | dim sum R 12
 Z cap ['01', '13'] dim 8 pure span 8 | dim sum R 12
 Z cap ['10', '11'] dim 7 pure span 7 | dim sum R 13
 Z cap ['10', '12'] dim 8 pure span 8 | dim sum R 12
 Z cap ['10', '13'] dim 8 pure span 8 | dim sum R 12
 Z cap ['11', '12'] dim 9 pure span 9 | dim sum R 11
 Z cap ['11', '13'] dim 9 pure span 9 | dim sum R 11
 Z cap ['12', '13'] dim 10 pure span 10 | dim sum R 10
 Z cap ['01', '10', '11'] dim 0 pure span 0 | dim sum R 20
 Z cap ['01', '10', '12'] dim 1 pure span 0 | dim sum R 19
 Z cap ['01', '10', '13'] dim 1 pure span 0 | dim sum R 19
 Z cap ['01', '11', '12'] dim 2 pure span 0 | dim sum R 18
 Z cap ['01', '11', '13'] dim 2 pure span 0 | dim sum R 18
 Z cap ['01', '12', '13'] dim 3 pure span 0 | dim sum R 17
 Z cap ['10', '11', '12'] dim 2 pure span 0 | dim sum R 18
 Z cap ['10', '11', '13'] dim 2 pure span 0 | dim sum R 18
 Z cap ['10', '12', '13'] dim 3 pure span 0 | dim sum R 17
 Z cap ['11', '12', '13'] dim 4 pure span 0 | dim sum R 16
 Z cap ['01', '10', '11', '12'] dim 0 pure span 0 | dim sum R 20
 Z cap ['01', '10', '11', '13'] dim 0 pure span 0 | dim sum R 20
 Z cap ['01', '10', '12', '13'] dim 1 pure span 0 | dim sum R 19
 Z cap ['01', '11', '12', '13'] dim 2 pure span 0 | dim sum R 18
 Z cap ['10', '11', '12', '13'] dim 2 pure span 0 | dim sum R 18
 Z cap ['01', '10', '11', '12', '13'] dim 0 pure span 0 | dim sum R 20
K_y: {'01': 2, '10': 2, '11': 1, '12': 0, '13': 0} pure part: {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
Galois: Frob(P_x) = P_{x^2}: True  Frob(R_y) = R_{y^2}: True
=== six: m=6, blocks=6, dim X=12, n=dim V=24
dim P_x {'001': 6, '010': 4, '011': 4, '012': 4, '013': 4, '100': 2, '101': 4, '102': 2, '103': 2, '110': 4, '111': 2, '112': 2, '113': 2, '120': 2, '121': 2, '122': 2, '123': 2, '130': 2, '131': 2, '132': 2, '133': 2}
dim W_y {'01': 5, '10': 4, '11': 5, '12': 6, '13': 6}
dim R_y {'01': 7, '10': 8, '11': 7, '12': 6, '13': 6} sum 34
span P 24 span R 24
e_x and w_xy:
 x 001 e_x 3 w_xy {'01': 2, '10': 1, '11': 0, '12': 0, '13': 0}
 x 010 e_x 2 w_xy {'01': 2, '10': 0, '11': 0, '12': 0, '13': 0}
 x 011 e_x 2 w_xy {'01': 0, '10': 1, '11': 1, '12': 0, '13': 0}
 x 012 e_x 2 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 013 e_x 2 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 100 e_x 1 w_xy {'01': 0, '10': 1, '11': 0, '12': 0, '13': 0}
 x 101 e_x 2 w_xy {'01': 1, '10': 0, '11': 2, '12': 0, '13': 0}
 x 102 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 103 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 110 e_x 2 w_xy {'01': 0, '10': 0, '11': 2, '12': 0, '13': 0}
 x 111 e_x 1 w_xy {'01': 0, '10': 1, '11': 0, '12': 0, '13': 0}
 x 112 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 113 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 120 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 121 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 122 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
 x 123 e_x 1 w_xy {'01': 0, '10': 0, '11': 1, '12': 0, '13': 1}
 x 130 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 1}
 x 131 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 1, '13': 0}
 x 132 e_x 1 w_xy {'01': 0, '10': 0, '11': 1, '12': 1, '13': 0}
 x 133 e_x 1 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
labels (y,x): 105 with pairing rank 0: 17 sum of pairing ranks: 117
 Z cap ['01'] dim 17 pure span 17 | dim sum R 7
 Z cap ['10'] dim 16 pure span 16 | dim sum R 8
 Z cap ['11'] dim 17 pure span 17 | dim sum R 7
 Z cap ['12'] dim 18 pure span 18 | dim sum R 6
 Z cap ['13'] dim 18 pure span 18 | dim sum R 6
 Z cap ['01', '10'] dim 9 pure span 9 | dim sum R 15
 Z cap ['01', '11'] dim 10 pure span 10 | dim sum R 14
 Z cap ['01', '12'] dim 11 pure span 11 | dim sum R 13
 Z cap ['01', '13'] dim 11 pure span 11 | dim sum R 13
 Z cap ['10', '11'] dim 9 pure span 9 | dim sum R 15
 Z cap ['10', '12'] dim 10 pure span 10 | dim sum R 14
 Z cap ['10', '13'] dim 10 pure span 10 | dim sum R 14
 Z cap ['11', '12'] dim 11 pure span 11 | dim sum R 13
 Z cap ['11', '13'] dim 11 pure span 11 | dim sum R 13
 Z cap ['12', '13'] dim 12 pure span 12 | dim sum R 12
 Z cap ['01', '10', '11'] dim 3 pure span 3 | dim sum R 21
 Z cap ['01', '10', '12'] dim 4 pure span 1 | dim sum R 20
 Z cap ['01', '10', '13'] dim 4 pure span 1 | dim sum R 20
 Z cap ['01', '11', '12'] dim 5 pure span 2 | dim sum R 19
 Z cap ['01', '11', '13'] dim 5 pure span 2 | dim sum R 19
 Z cap ['01', '12', '13'] dim 6 pure span 0 | dim sum R 18
 Z cap ['10', '11', '12'] dim 4 pure span 2 | dim sum R 20
 Z cap ['10', '11', '13'] dim 4 pure span 2 | dim sum R 20
 Z cap ['10', '12', '13'] dim 5 pure span 0 | dim sum R 19
 Z cap ['11', '12', '13'] dim 6 pure span 2 | dim sum R 18
 Z cap ['01', '10', '11', '12'] dim 1 pure span 0 | dim sum R 23
 Z cap ['01', '10', '11', '13'] dim 1 pure span 0 | dim sum R 23
 Z cap ['01', '10', '12', '13'] dim 2 pure span 0 | dim sum R 22
 Z cap ['01', '11', '12', '13'] dim 3 pure span 0 | dim sum R 21
 Z cap ['10', '11', '12', '13'] dim 2 pure span 0 | dim sum R 22
 Z cap ['01', '10', '11', '12', '13'] dim 0 pure span 0 | dim sum R 24
K_y: {'01': 2, '10': 3, '11': 2, '12': 1, '13': 1} pure part: {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
Galois: Frob(P_x) = P_{x^2}: True  Frob(R_y) = R_{y^2}: True
six-core: solutions N of B_u N A_u = 0 for all u: 1 ; N in span(C_t): [False]
[[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 0, 0], [0, 0, 0]]
=== k24: m=24, blocks=25, dim X=47, n=dim V=94
dim P_x {'001': 16, '010': 14, '011': 14, '012': 10, '013': 10, '100': 14, '101': 14, '102': 10, '103': 10, '110': 18, '111': 10, '112': 10, '113': 10, '120': 10, '121': 10, '122': 10, '123': 10, '130': 10, '131': 10, '132': 10, '133': 10}
dim W_y {'01': 21, '10': 17, '11': 21, '12': 25, '13': 25}
dim R_y {'01': 26, '10': 30, '11': 26, '12': 22, '13': 22} sum 126
span P 94 span R 94
e_x and w_xy:
 x 001 e_x 8 w_xy {'01': 8, '10': 0, '11': 0, '12': 0, '13': 0}
 x 010 e_x 7 w_xy {'01': 4, '10': 5, '11': 0, '12': 0, '13': 0}
 x 011 e_x 7 w_xy {'01': 0, '10': 2, '11': 6, '12': 0, '13': 0}
 x 012 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 4, '13': 0}
 x 013 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 4}
 x 100 e_x 7 w_xy {'01': 5, '10': 4, '11': 0, '12': 0, '13': 0}
 x 101 e_x 7 w_xy {'01': 1, '10': 2, '11': 6, '12': 0, '13': 0}
 x 102 e_x 5 w_xy {'01': 1, '10': 0, '11': 0, '12': 4, '13': 0}
 x 103 e_x 5 w_xy {'01': 1, '10': 0, '11': 0, '12': 0, '13': 4}
 x 110 e_x 9 w_xy {'01': 4, '10': 0, '11': 9, '12': 0, '13': 0}
 x 111 e_x 5 w_xy {'01': 0, '10': 4, '11': 0, '12': 0, '13': 0}
 x 112 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 4}
 x 113 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 4, '13': 0}
 x 120 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 2, '13': 3}
 x 121 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 2}
 x 122 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 2, '13': 0}
 x 123 e_x 5 w_xy {'01': 0, '10': 0, '11': 4, '12': 2, '13': 2}
 x 130 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 3, '13': 2}
 x 131 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 2, '13': 0}
 x 132 e_x 5 w_xy {'01': 0, '10': 0, '11': 4, '12': 2, '13': 2}
 x 133 e_x 5 w_xy {'01': 0, '10': 0, '11': 0, '12': 0, '13': 2}
labels (y,x): 105 with pairing rank 0: 2 sum of pairing ranks: 480
 Z cap ['01'] dim 68 pure span 68 | dim sum R 26
 Z cap ['10'] dim 64 pure span 64 | dim sum R 30
 Z cap ['11'] dim 68 pure span 68 | dim sum R 26
 Z cap ['12'] dim 72 pure span 72 | dim sum R 22
 Z cap ['13'] dim 72 pure span 72 | dim sum R 22
 Z cap ['01', '10'] dim 38 pure span 38 | dim sum R 56
 Z cap ['01', '11'] dim 42 pure span 42 | dim sum R 52
 Z cap ['01', '12'] dim 46 pure span 46 | dim sum R 48
 Z cap ['01', '13'] dim 46 pure span 46 | dim sum R 48
 Z cap ['10', '11'] dim 38 pure span 38 | dim sum R 56
 Z cap ['10', '12'] dim 42 pure span 42 | dim sum R 52
 Z cap ['10', '13'] dim 42 pure span 42 | dim sum R 52
 Z cap ['11', '12'] dim 46 pure span 46 | dim sum R 48
 Z cap ['11', '13'] dim 46 pure span 46 | dim sum R 48
 Z cap ['12', '13'] dim 50 pure span 50 | dim sum R 44
 Z cap ['01', '10', '11'] dim 12 pure span 12 | dim sum R 82
 Z cap ['01', '10', '12'] dim 16 pure span 4 | dim sum R 78
 Z cap ['01', '10', '13'] dim 16 pure span 4 | dim sum R 78
 Z cap ['01', '11', '12'] dim 20 pure span 8 | dim sum R 74
 Z cap ['01', '11', '13'] dim 20 pure span 8 | dim sum R 74
 Z cap ['01', '12', '13'] dim 24 pure span 0 | dim sum R 70
 Z cap ['10', '11', '12'] dim 16 pure span 8 | dim sum R 78
 Z cap ['10', '11', '13'] dim 16 pure span 8 | dim sum R 78
 Z cap ['10', '12', '13'] dim 20 pure span 0 | dim sum R 74
 Z cap ['11', '12', '13'] dim 24 pure span 8 | dim sum R 70
 Z cap ['01', '10', '11', '12'] dim 4 pure span 0 | dim sum R 90
 Z cap ['01', '10', '11', '13'] dim 4 pure span 0 | dim sum R 90
 Z cap ['01', '10', '12', '13'] dim 8 pure span 0 | dim sum R 86
 Z cap ['01', '11', '12', '13'] dim 12 pure span 0 | dim sum R 82
 Z cap ['10', '11', '12', '13'] dim 8 pure span 0 | dim sum R 86
 Z cap ['01', '10', '11', '12', '13'] dim 0 pure span 0 | dim sum R 94
K_y: {'01': 8, '10': 12, '11': 8, '12': 4, '13': 4} pure part: {'01': 0, '10': 0, '11': 0, '12': 0, '13': 0}
Galois: Frob(P_x) = P_{x^2}: True  Frob(R_y) = R_{y^2}: True
group 0 dim X cap group 11
group 1 dim X cap group 11
group 2 dim X cap group 11
group 3 dim X cap group 11
dim V_loc = sum V_i 88
 y 01 K_y 8 K_y cap V_i [2, 2, 2, 2] | Z_y cap V_i [16, 16, 16, 16]
 y 10 K_y 12 K_y cap V_i [3, 3, 3, 3] | Z_y cap V_i [15, 15, 15, 15]
 y 11 K_y 8 K_y cap V_i [2, 2, 2, 2] | Z_y cap V_i [16, 16, 16, 16]
 y 12 K_y 4 K_y cap V_i [1, 1, 1, 1] | Z_y cap V_i [17, 17, 17, 17]
 y 13 K_y 4 K_y cap V_i [1, 1, 1, 1] | Z_y cap V_i [17, 17, 17, 17]
 x 001 P_x 16 P_x cap V_i [4, 4, 4, 4] P_x cap V_loc 16
 x 010 P_x 14 P_x cap V_i [2, 2, 4, 4] P_x cap V_loc 12
 x 011 P_x 14 P_x cap V_i [4, 4, 2, 2] P_x cap V_loc 12
 x 012 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 013 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 100 P_x 14 P_x cap V_i [4, 4, 2, 2] P_x cap V_loc 12
 x 101 P_x 14 P_x cap V_i [2, 2, 4, 4] P_x cap V_loc 12
 x 102 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 103 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 110 P_x 18 P_x cap V_i [4, 4, 4, 4] P_x cap V_loc 16
 x 111 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 112 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 113 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 120 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 121 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 122 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 123 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 130 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 131 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 132 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
 x 133 P_x 10 P_x cap V_i [2, 2, 2, 2] P_x cap V_loc 8
rows k with C_last[k] != 0: [1, 2, 3, 4, 19, 20, 21, 22]
['C_t fuer l = 25 geloest, Loesungsraum je t hat Dimension 0 (0 = eindeutig)']
restricted kernel of group 0 : block equations True dim X 12 q_y [7, 8, 7, 6, 6] | blocks of other groups with C rows in this group: [12, 24]
restricted kernel of group 1 : block equations True dim X 12 q_y [7, 8, 7, 6, 6] | blocks of other groups with C rows in this group: [18]
restricted kernel of group 2 : block equations True dim X 12 q_y [7, 8, 7, 6, 6] | blocks of other groups with C rows in this group: [0]
restricted kernel of group 3 : block equations True dim X 12 q_y [7, 8, 7, 6, 6] | blocks of other groups with C rows in this group: [6, 24]
runtime 2.7s
```

### 9.2 SAT-Läufe

```
== solve hk4 F2 kissat404
hk4 F2 n 16 encoding {'vars': 49698, 'clauses': 208645, 'labels': 63} 0.2s
solver kissat404 result True 65.2s
check (cols pure, rows pure, dual): (True, True, True)
terms 20 Brent over F_4: True wrong coefficients: 0
y-distribution {'01': 6, '10': 6, '11': 4}
x-distribution {'001': 2, '011': 2, '100': 2, '101': 1, '110': 3, '010': 2, '111': 2, '123': 1, '132': 1}
written claudecode-kern-24-f4_rahmen-hk4-F2.txt
== solve hk4 F2 cadical195
hk4 F2 n 16 encoding {'vars': 49698, 'clauses': 208645, 'labels': 63} 0.1s
solver cadical195 result True 57.5s
check (cols pure, rows pure, dual): (True, True, True)
terms 20 Brent over F_4: True wrong coefficients: 0
y-distribution {'01': 6, '10': 6, '11': 4}
x-distribution {'001': 2, '011': 3, '100': 2, '110': 3, '123': 1, '010': 2, '101': 1, '111': 2}
written claudecode-kern-24-f4_rahmen-hk4-F2.txt
== solve hk5 F2 kissat404
hk5 F2 n 20 encoding {'vars': 88766, 'clauses': 371109, 'labels': 63} 0.2s
solver kissat404 result True 180.9s
check (cols pure, rows pure, dual): (True, True, True)
terms 25 Brent over F_4: True wrong coefficients: 0
y-distribution {'01': 7, '10': 7, '11': 6}
x-distribution {'001': 2, '011': 4, '100': 2, '101': 2, '110': 4, '111': 4, '010': 2}
written claudecode-kern-24-f4_rahmen-hk5-F2.txt
== solve hk5 F2 maplechrono (von Hand beendet)
hk5 F2 n 20 encoding {'vars': 88766, 'clauses': 371109, 'labels': 63} 0.2s
== solve hk5 ALL kissat404 (Zeitgrenze 1500 s)
hk5 ALL n 20 encoding {'vars': 96946, 'clauses': 418131, 'labels': 105} 0.3s
== solve hk4 ALL kissat404 (Zeitgrenze 1250 s)
hk4 ALL n 16 encoding {'vars': 55190, 'clauses': 239275, 'labels': 105} 0.2s
== known hk5 (Zeitgrenze 800 s, Teil (c) ohne Ergebnis)
hk5 known frame, canonical form: check (True, True, True) Brent (True, 0)
labels of the known frame (y, x): {'01/001': 1, '01/011': 2, '01/100': 1, '01/101': 1, '01/110': 1, '01/111': 1, '10/010': 1, '10/011': 2, '10/110': 2, '10/111': 2, '11/001': 1, '11/010': 1, '11/100': 1, '11/101': 1, '11/110': 1, '11/111': 1}
encoding (all five y-points) {'vars': 96946, 'clauses': 418131, 'labels': 105}
(a) full assignment satisfiable: True 0.0s
(b) labels only satisfiable: True 0.1s
   found frame: check (True, True, True) Brent (True, 0)
== HK5 alle fünf y-Punkte, CaDiCaL, Notizverzeichnis-Aufrufer (Zeitgrenze 1000 s)
hk5 encoding {'vars': 96946, 'clauses': 418131, 'labels': 105} 0.3s
== HK5 nur F2, CaDiCaL, Notizverzeichnis-Aufrufer (Zeitgrenze 900 s)
{'vars': 88766, 'clauses': 371109, 'labels': 63}
```

### 9.3 Größe der Kodierung (`_kontrolle.py count`)

```
hk4 ALL n 16 labels 105 variables 55190 clauses 239275 literals 651248 0.1s
hk5 ALL n 20 labels 105 variables 96946 clauses 418131 literals 1141746 0.1s
six ALL n 24 labels 105 variables 159321 clauses 680591 literals 1864824 0.2s
k24 ALL n 94 labels 105 variables 7943841 clauses 31905083 literals 88018827 11.6s
hk4 F2 n 16 labels 63 variables 49698 clauses 208645 literals 566756 0.1s
hk5 F2 n 20 labels 63 variables 88766 clauses 371109 literals 1010274 0.1s
```
