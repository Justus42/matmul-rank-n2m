Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Qp-Kette bei ⟨3,2,15⟩ (dim K₀ = 1, ε = 0, u = 2 und u = 3)

Claude Code (Opus 5.5), 25.12.2026. Auftrag: `erkundung/char2-allgemein/auftrag-opus-gegenlesung-m15-qp.md`. Lesestand: `main` bei `aecd3f5` (Merge #2101).

Kennzeichnungen wie in den gelesenen Berichten: **hergeleitet** (hier ausgeschrieben), **nachgerechnet** (Lauf in diesem Auftrag), **übernommen** (mit Fundstelle, hier nicht nachgeprüft), **vermutet**. Kein Satz dieses Berichts hat einen Status. Fremdmodelle: keine.

## Kurzurteil

Der Ausschluss der Qp-Zeilen 15.9 (2,1,1), 15.10 (2,2,0) und 15.10 (3,2,1) im Zweig dim K₀ = 1 **trägt mit Präzisierungen**, relativ zu den übernommenen Eingängen in §0.3 und zu (IH₁₅). Keinen tragenden Schritt der vier Berichte habe ich als „trägt nicht“ eingestuft. Die Präzisierungen schließen Begründungslücken im Text. Keine verlangt eine neue Rechnung, und keine ändert eine Zahl.

| Bericht | Gegenstand | Urteil |
|---|---|---|
| `fable-m15-q-merkmal.md` | Lemma B, Lemma P, P1/P2, Satz Z, Formklassen, 24 (u = 2) und 162 (u = 3) gefallene Modelle | trägt mit Präzisierung (P-1 bis P-4) |
| `opus-m15-qp-farben.md` §§1–3 | Graphpaar- und Farbzerlegung, Γ, Satz R | trägt mit Präzisierung (O-1, O-2) |
| `chatgpt-m15-qp-rest.md` | RP, gemeinsame Hebung, ZP, 30 Modelle bei u = 2 | trägt mit Präzisierung (Q-1, Q-2) |
| `chatgpt-m15-u-drei.md` | Farbzerlegung u = 3, RP₃, ZP₃, KS, Kodimension zwei, Symmetrie, dritte Referenz, 66 Modelle | trägt mit Präzisierung (D-1 bis D-3) |

Am empfindlichsten ist die Tafel T = (16,512,32768) bei u = 3 (24 Modelle, u-drei §6). Ihr Ausschluss hängt am straffen Teilrangpreis rem = 0. Lockert man ihn auf rem = 1, findet die Suche ein Blatt (nachgerechnet, §3.4). Damit ist die Vollständigkeit der Kodimension-zwei-Normalform in u-drei §4.2 tragend. Ich habe sie ausgeschrieben, sie trägt (§3.3).

Die Kette ist an keiner Stelle mehr als ihre Eingänge. Was sie wörtlich übernimmt, steht in §0.3.

## 0. Gelesenes, Läufe, Offenlegung

### 0.1 Gelesen

- `CLAUDE.md` und der Auftrag.
- Die vier Berichte vollständig: `fable-m15-q-merkmal.md`, `opus-m15-qp-farben.md`, `chatgpt-m15-qp-rest.md`, `chatgpt-m15-u-drei.md`.
- Vorgelagert, nur an den benutzten Stellen:
  - `chatgpt-m15-theta.md` §0 (Rahmen, D = dim ℒ, ℓ₀ = D − u) und §§5.1, 5.3 (Y-Zählung, 𝔤);
  - `steigung-150-31/uebergabe-chatgpt.md` §1 (skalierter Rahmen);
  - `moonshots/3213-fanokern/gegenlesung-paarzahl.md` §§1–4 (GP, D₄-Zerlegung, „gleiche Pfade“).
- `versuche/V-QM-q-merkmal-m15.md`.
- Code:
  - `fable-m15-q-merkmal/src/qmerk.cpp` vollständig;
  - `chatgpt-m15-qp-rest/src/qp.cpp` vollständig;
  - aus `chatgpt-m15-u-drei/`: `src/rank1.cpp` und `src/u3.cpp` (Suche und Hauptprogramm), `src/p2.cpp` (Normalform und Rangformeln), `check/raw.py` vollständig.
- Die Ablagen `begleitchat-lauf-m15-qp-rest.txt` und `begleitchat-lauf-m15-u-drei.txt`.

### 0.2 Offenlegung

`PROTOKOLL.md` und `LOG.md` habe ich nicht gelesen, denn der Auftrag liegt außerhalb der Stufen. Von `STATUS.md` ist mir beim Öffnen die Kopfzeile mit der Änderungsliste eingeblendet worden, weiter nichts. Sie nennt keine Urteile zu diesen Berichten. Die Begleitchat-Ablagen nennen nur Rückgabecodes und Laufzeiten. Ich habe keine eigenen früheren Urteile zu dieser Kette. `opus-m15-qp-farben.md` stammt von einer anderen Opus-Sitzung. Ich habe ihn wie einen fremden Text gelesen.

### 0.3 Was die Kette wörtlich übernimmt (nicht Gegenstand, hier nicht nachgeprüft)

1. **Rahmen** (theta §0): S = K′ (g = 0), dim K = 29, D = dim ℒ mit ℒ = {f ∈ S : b₀f_Y ∈ S_Y}, |Ω| = 16 + u + D, ℓ₀ = D − u. Qp-Zeile heißt D = u.
2. **Y-Zählung** (theta §5.1 mit GP §4): y = 58 − u − D, P_b + T_b = B, T_b + S_b = ε. Dazu die D₄-Zerlegung in Graphpaare, Dreier und Einzelblöcke nach binärem Basiswechsel innerhalb gleicher linker Faktoren.
3. **Sechserraummodell** (theta-drei §§3–4, theta-vier §§1–4):
   - Bei dim K₀ = 1 ist X ≅ X′ = T^⊥ ⊂ A ⊗ V*.
   - Die Grundgleichungen ℓ_t(z) × G_g ρ_t(z) = χ_t N_t p_g(z) gelten mit binärem χ_t.
   - Das Register der 228 Modelle in 11 Tafeln ist vollständig.
4. **Minimalität:** Die 74 Produkte A_t ⊗ B_t sind linear unabhängig. Das folgt aus der Minimalität eines hypothetischen 74ers bei der übernommenen Untergrenze (theta §0).
5. Für die Zeile 15.10 (2,2,0) als Ganzes zusätzlich: dim K₀ = 1 ist dort erzwungen (Fable §2.3, übernommen). Für den Zweig dim K₀ = 1 selbst wird das nicht gebraucht.

### 0.4 Nachläufe (nachgerechnet)

Alle vier `run.sh` sind in diesem Auftrag neu gelaufen, unverändert, aus einem anderen Arbeitsverzeichnis. Die Ergebnisse stehen in §3.5. Zusätzlich lief ein Lockerungstest an `rank1.cpp`, nur in einer Kopie außerhalb des Repos (§3.4).

## 1. Fable: `fable-m15-q-merkmal.md`

### 1.1 Lemma B — trägt

**Hergeleitet (nachvollzogen).** Die Zielrichtungen sind τ(w) = w ⊗ I. Das Funktional Φ(a₀,b₁) liest den Block (0,1) ab, Φ(a₁,b₀) den Block (1,0), und Φ(a₀,b₀) + Φ(a₁,b₁) gibt auf τ(w) den Wert 2Φ(w) = 0. Brent liefert Σ_t β(A_t ⊗ B_t)C_t = β(τ(·)) = 0, also liegt (β(A_t ⊗ B_t))_t in K. Der z-Koeffizientenvergleich von Φ(z₀a₀ + z₁a₁, z₁b₀ + z₀b₁) stimmt.

Der Zusatz „K ist das Bild von 𝔅 ⊗ P₂(z)*“ braucht die lineare Unabhängigkeit der Produkte (§0.3 Punkt 4). Sonst wäre λ ∈ K nicht notwendig von der Form β(A_t ⊗ B_t). Der Bericht nennt die Voraussetzung nicht. Sie ist übernommen.

### 1.2 Lemma P — trägt mit Präzisierung (P-1)

**Schritt 2** (dim P ≤ 29 − u bei 𝔤 = 0) trägt. Ein Φ mit Φ(p_t, ρ_t(v)) = 0 hat Φ(p_t, ρ_t(z)) = det(v,z)·g_t. Nach Lemma B liegen die Koeffizienten von z₀² und z₁² auf Y in K|_Y ⊗ F, das sind v₁κ₀g und v₀κ₁g. Bei generischem v sind v₀, v₁ ≠ 0, also liegt g in 𝔤 ⊗ F.

**Schritt 1** benutzt S = K′, um K|_Y ⊗ F als volles Bild zu bekommen.

**P-1 (Präzisierung, hergeleitet).** Lemma P lässt sich ohne die Surjektivität aus S = K′ führen.
- **≤:** Nach Lemma B liegt das Bild von Φ ↦ (κ_t(v)Φ(p_t, ρ_t(v)))_t in K|_Y ⊗ F. Sein Rang ist dim_F span{p_t ⊗ ρ_t(v)}, und dieser Spann ist nach Schritt 2 gleich P ⊗ F. Also gilt dim P ≤ 29 − u.
- **≥:** Die (0,0)-Komponente jedes Y-Produkts liegt in P, also gilt Ziel ∩ Y-Spann ⊂ τ(P). Außerdem ist dim(Ziel ∩ Y-Spann) = u + y − 29 = 29 − D (Folgerung P2, Zählung). Also gilt dim P ≥ 29 − D = 29 − u.

Gebraucht werden damit nur Lemma B, y = 58 − u − D und 𝔤 = 0.

Dieselbe Rechnung zeigt allgemein dim 𝔤 ≥ D − u. Die benötigte Richtung dim 𝔤 ≤ D − u (bei D = u also 𝔤 = 0) hängt an der Definition dim ℒ = D. Fables Übersetzungsabsatz ist nur eine Skizze. Ausgeschrieben lautet er so:
- Mit S = ΛK, Λ = diag(1/(κ(v)L(p))) auf Y und b₀ = κ(w)/κ(v) auf Y wird ℒ = {Λk : κ(w)k_Y/κ(v) ∈ K|_Y ⊗ F}.
- Die Abbildung Λk ↦ g = k_Y/κ(v) hat den Kern U.
- Sie ist surjektiv auf {g : κ(v)g, κ(w)g ∈ K|_Y ⊗ F} = 𝔤 ⊗ F, denn v und w sind unabhängig.

Also gilt dim 𝔤 = D − u, relativ zum Rahmen in §0.3 Punkt 1.

### 1.3 Folgerungen P1, P2 und Satz Z — tragen

- **P1** (b_s = p ⊗ η_s auf Y, P ⊂ P*, B* ≥ 29 − u): Die Gestalt ist übernommen (§0.3 Punkt 3), der Rest trägt.
- **P2:** trägt. Die Gleichheit Ziel ∩ Y-Spann = τ(P) folgt aus der Inklusion und der Dimensionsgleichheit.
- **Satz Z:**
  - Punkt 1 folgt aus Lemma P.
  - Punkt 2: Für Φ ⊥ P verschwindet Ψ(Φ) auf Y, und nach Lemma B liegt es in K, also in U_r.
  - Punkt 3: Brent mit w ∈ P und τ(P) ⊂ Y-Spann. Die Unabhängigkeit der Produkte gibt C_t(w) = 0 für t ∈ Ω. Der Rang |Ω| − u = 16 + u ist gleich dim 𝒵.
  - Punkt 4 ist Schritt 2 von Lemma P.

  Alles nachvollzogen.

### 1.4 Formklassen (§1.4) — trägt mit Präzisierung (P-2)

**Hergeleitet (nachvollzogen):**
- Der Kern von 𝔅 → Sym²A* ⊗ V/P₁T ist genau das Bild der alternierenden Formen. In Charakteristik 2 ist eine Bilinearform genau dann alternierend, wenn ihre Quadrik verschwindet.
- Der Kern von A ⊗ V → 𝔅 besteht aus den Koszul-Syzygien. Daraus folgen dim Λ = 18 − σ, dim P₁T = 9 − σ und dim 𝒵/Λ = u + σ − 2.
- Für Φ mit Quadrik q ist Φ(p, p ⊗ η) = η(q(p)). Ob Φ ⊥ P gilt, hängt also nur von der Klasse von q ab, das ist (Q1).

**P-2.** Lemma T und die Folgerungen T1 und T2, soweit sie Q selbst betreffen (Q ≡ α q₉ mit α ≠ 0, „konstante binäre Quadrik“), sind **für den Ausschluss nicht tragend**. Der Test braucht nur zwei Dinge:
- 𝒵/Λ ist der Raum der Quadrikklassen, die P annullieren, und hat die Dimension u + σ − 2;
- Satz Z, Punkt 2.

Q kommt im Test nicht vor. Ich habe Lemma T deshalb nicht im Einzelnen geprüft.

Ein Satz, der im Bericht nur nebenbei steht, trägt dagegen sehr wohl: Ψ(c × G_g) = χ(c·N)p_g(z). Mit Lemma B und den Grundgleichungen folgt daraus direkt, dass jede K₀-Zeile t ↦ χ_t(s·N_t) in K liegt, sobald ein p_g ≠ 0 ist. Sie verschwindet auf Y, liegt also in U_r. Damit ist „U_r ⊇ Spann der K₀-Zeilen“ eine interne Folge und kein weiterer Eingang. Das brauchen §2.1 und u-drei.

Das Programm berechnet σ und bricht ab, wenn u + σ − 2 ≠ 1 ist (`qmerk.cpp`, „forms … not handled“). Die Zahl der neuen Formen wird also nicht vorausgesetzt.

### 1.5 Typformeln (§1.5) — trägt

Der Test in `qmerk.cpp` benutzt die Formeln aus §1.5 nicht. Er löst die Grundgleichungen je linkem Typ direkt (`typeBase`) und liest die drei z-Koeffizienten von Φ(ℓ, ρ) als Signatur ab (`FormTest::run`). Gebraucht werden die Formeln nur in den unabhängigen Proben (`check/verify.py`, `u-drei/check/raw.py`) und bei der Labelablesung in `rank1.cpp`, die jedes Produkt aus der Formel neu aufbaut und sonst abbricht. V6 gleicht die Formeln an 315 linken Faktoren ab.

Zur Vollständigkeit von n: Hebungen derselben Klasse unterscheiden sich um c × G_g, das verschiebt n um c·p_g. Das Programm durchläuft alle n ∈ A ⊗ P₂ modulo e_j (64 Werte) bzw. alle 512. Das ist eine Obermenge aller Hebungen.

### 1.6 U_r bei u = 2, σ = 1 (§2.1) — trägt

**Hergeleitet (nachvollzogen).**
- Aus e_j φ(ρ_t(z)) × ℓ_t(z) = χ_t N_t p_λ(z) folgt f_t = 0 auf den χ = 0-Stellen und auf den Y-Stellen mit p_t ≠ e_j. Dort ist ℓ_t(z) × e_j ein von null verschiedenes Polynom.
- Brent, mit φ kontrahiert und modulo e_j genommen, ergibt die angegebene Identität mit (z₀y₁ + z₁y₀) ā_φ(w).
- Ist p_λ = g², so steht links eine symmetrische Form vom Rang ≤ 1 und rechts eine alternierende vom Rang 2, ein Widerspruch.
- Bei p_λ = g₁g₂ mit verschiedenen Faktoren gilt z₀y₁ + z₁y₀ = g₁(z)g₂(y) + g₂(z)g₁(y). Die beiden Summanden sind unabhängig, also gilt Σ_Klasse C_t ā′_t = ā_φ(w) für jede Klasse.
- Aus N_t = ā′_t × e_j folgt, dass die K₀-Zeilen den Rang 2 haben.
- Mit §1.4 ist U_r dann gleich dem Spann der K₀-Zeilen.

### 1.7 Formklassen-Normalform (§2.2) — trägt mit Präzisierung (P-3)

**B* = 29 − u:** P = P*, und die Klasse ist erzwungen. Das Programm verlangt, dass genau eine Klasse außerhalb von P₁T den ganzen Raum P* annulliert (`extra.size() == 1`, sonst Abbruch).

**B* = 30 − u (Hyperebene):**

- **P-3a.** Der Bericht schreibt „die Klassen q₉ entsprechen den Funktionalen θ mit Kern P“, nennt aber die Voraussetzung nicht: Keine Klasse ≠ 0 darf ganz P* annullieren. Gleichwertig ist B* + dim P₁T = 36, dann ist q ↦ θ_q eine Bijektion von Sym²A* ⊗ V/P₁T auf (P*)*. Das Programm prüft genau das und bricht sonst ab („class space not a hyperplane register“). In den drei aufgezählten Tafeln ist es erfüllt, denn sonst gäbe es keine Ausgabe. Der Text sollte es sagen.
- **ν = r′ + 1** ist genau die Bedingung, dass ker θ von reinen Tensoren erzeugt wird (hergeleitet: dim Σ_p p² ⊗ ker θ_p = 28 + dim I − ν − dim ∩ ker θ_p). Das tatsächliche P = Σ_p p² ⊗ N_p ist von dieser Art.
- **Symmetrie:** Die Gruppe (GL der konstanten freien Labels, bei c = 3 dazu die Verschiebung des freien beweglichen Labels um konstante) wirkt auf V und fixiert T_Σ punktweise. Sie erhält T, und weil p auf den konstanten Labels verschwindet, auch p. Sie bildet also Zerlegungen auf Zerlegungen ab. Das Programm prüft die Voraussetzungen (`ThetaEnum::ok`).
- **P-3b, Vollständigkeit (hergeleitet).** Gegenprobe C ist ein echter Vollständigkeitsbeweis, wenn die Vertreter paarweise in verschiedenen Bahnen liegen. Das gilt: Träger, Muster μ(h_p) und Extraanteile sind Bahninvarianten, und je Kombination gibt es genau einen Vertreter. Ihre Bahnen sind also disjunkt. Die Summe ihrer Längen ist gleich der unabhängigen Gesamtzählung (`bruteCount`), also überdecken sie alles. Die Bahnlänge ist die Zahl der Tupel mit gegebenem Muster. Das setzt voraus, dass der Stabilisator von μ transitiv auf diese Tupel wirkt, was durch Basisergänzung folgt (wie in §3.3 unten). Im Bericht fehlt dieses Argument, die Rechnung trägt es.

### 1.8 Ergebnisse §2.3 und §3 — tragen (nachgerechnet)

Die 24 Modelle der u = 2-Tafel mit B* = 27 und 162 der 228 Modelle bei u = 3 fallen am gemeinsamen n. Gegenprobe B zeigt, dass der Ausschluss am gemeinsamen n hängt. V1 ist eine Positivprobe (Nullform, P₁T-Formen und alternierende Formen bestehen für das vorhergesagte n). Sie hat nach `versuche/V-QM` §5 einen echten Fehler der ersten Fassung gefunden. Neulauf in §3.5.

Zur Zählung bei u = 2: Die 174 Modelle ohne Rang-eins-Transporter fallen am Ebenentest (übernommen, in Modus `base` nachgerechnet). Bei u = 2 liegt χN wegen U_r ⊇ K₀-Spann in einer Ebene. Zusammen mit den 24 hier und den 30 aus qp-rest sind damit alle 228 Modelle bei u = 2 erfasst.

## 2. Opus: `opus-m15-qp-farben.md` §§1–3

### 2.1 §1.1 ε und Ziel — trägt

Die Auswertung an den drei binären Farben ist ein Isomorphismus P₂(z) → F₂³. Die Komponenten von ε sind deshalb genau die Funktionale aus Lemma B, und es gilt ker ε = Ziel.

### 2.2 §1.2 Graphpaare und P = ⊕P^(v) — trägt mit Präzisierung (O-1)

Die Lesart „gleiche Pfade ⇒ e_t = e_t′ in K*“ trägt. Nach GP §4 (Zeile „Graphpaar ⇒ gleiche Pfade“) ist die Darstellung (W; E₁,E₂,E₃) mit W = K|_{Y_P} blockdiagonal. Auf einem (1;1,1)-Block ist die Projektion von W auf die beiden Koordinaten der Spann von (1,1). Also hat jedes k ∈ K an t und t′ denselben Wert. Die weiteren Schritte habe ich nachvollzogen:
- e_t lebt auf zwei Farben;
- e_t = π_v(p² ⊗ ξ) mit η_t = κ_{c′}ξ;
- die Paarsumme ist τ(p² ⊗ ξ), weil die Determinante zweier verschiedener binärer Formen 1 ist;
- die Unabhängigkeit der 27 Bilder, P = ⊕_v P^(v), N_p = ⊕_v N_p^(v), ∩_p N_p = 0, Σ_p dim N_p = 27, Σ injektiv auf E_Y, Schlupf = dim ∩_p Np(θ)_p.

**O-1 (Präzisierung):**
- **(a)** ξ ≠ 0 wird ohne Grund gesetzt. Grund: Wäre e_t = 0, so läge A_t ⊗ B_t in Ziel. Als 6×30-Matrix hat aber ein Produkt den Rang 1 und τ(w) den Rang 2·rk w.
- **(b)** Der binäre Basiswechsel innerhalb gleicher linker Faktoren ersetzt die Zerlegung durch eine andere 74er-Zerlegung. Sie hat dieselben Ω-Terme, dieselben linken Y-Faktoren und dieselben Labelspanne. Alle Eingänge gelten für sie. Das sollte gesagt werden, denn sonst ist nicht klar, dass Lemma P und die Sechserraumgestalt nach dem Wechsel weiter gelten.

### 2.3 §1.3 Ω-Stellen und P0(θ,n) — trägt

- E/E_Y ≅ U_r*, und das Bild von e_t ist Γ(χ_tN_t). Γ ist auf der Ebene injektiv, denn s·N = 0 für alle s erzwingt N = 0.
- P0 enthält die s0 aller Ω-Typen, auch der Typen außerhalb der Ebene, bei denen χ = 0 erzwungen ist (im Code `S0O`), sowie die Γ-nullen Kombinationen der χ = 1-Vertreter.
- Jedes tatsächliche χ = 1-Produkt ist rep + (Element von s0 desselben Typs), denn der Formwert ist dort χ·n·N, also für alle Produkte eines Typs gleich.

### 2.4 §2 Satz R — trägt

**Hergeleitet (nachgezählt).** Es gilt 45 = dim(𝒴 + P0) − dim ε(𝒴 + P0) = 27 + dim W₀ − dim(𝒴 ∩ P0) + dim(E_Y ∩ 𝔈). Weiter:
- 27 + dim W₀ − dim(𝒴 ∩ P0) ≤ dim(Ziel ∩ 𝒴 + Ziel ∩ P0) ≤ dim(Y₀ + W₀);
- dim(E_Y ∩ 𝔈) = dim Σ(E_Y ∩ 𝔈) ≤ S, wegen E_Y ⊂ P³ und Σ injektiv.

Die Vergleiche gegen Fables Register und die Strukturproben Z und PSI sind im Neulauf bestanden (§3.5). §4 (heuristische Suche) und §5 (ε > 0) tragen für den Ausschluss nichts bei.

**O-2.** Die Notiz „Y₀ ⊇ P“ ist in qp-rest zu „Y₀ = P“ geschärft. Beides ist richtig, nur die Gleichheit wird in RP benutzt.

## 3. Dot: `chatgpt-m15-qp-rest.md` und `chatgpt-m15-u-drei.md`

### 3.1 qp-rest — trägt mit Präzisierung (Q-1, Q-2)

**RP (§2) — notwendig, trägt.** Die Abbildung f: (E_Y + 𝔈)/𝔈 → P/S, e ↦ Σe + S,
- ist wohldefiniert, denn E_Y ∩ 𝔈 ⊂ 𝔈 ∩ P³ und Σ(𝔈 ∩ P³) = S;
- ist surjektiv, denn ΣE_Y = P (Farbzerlegung);
- hat einen Kern der Dimension ≤ rmax − (27 − dim S) = rem, nach Satz R.

Für jeden Teilraum A′ ≤ E_Y ist r(A′) − b(A′) die Dimension des Kerns der Einschränkung. Die Slots π_v(p² ⊗ η_{p,v}) mit η_{p,v} ∈ N_p^(v) liegen einzeln in π_vP^(v) ⊂ E_Y. Also gilt RP für jeden Spann erzwungener Slots.

**Gemeinsame Hebung (§3.1) — trägt.**
- Je Typ genügt ein tatsächliches Produkt o_τ, denn Differenzen gleicher Typen liegen in s0.
- In der festen Typreihenfolge ist der erste benutzte Typ die Referenz α und der erste mit unabhängiger Normale die Referenz β.
- Alle anderen Typen liefern Γ-null-Kombinationen. Ihre Normalen liegen in der Ebene, also gibt es nur die Fälle N = N_α, N_β, N_α + N_β.

Im Code (`qp.cpp`, `dfs`) habe ich die drei Fälle der Kombination nachgelesen. Sie stimmen. Typen, die die Zerlegung nicht benutzt, dürfen ausgelassen werden. Die affinen Räume werden vollständig erzeugt (2^dim s0).

**Darstellungen und Direktheit (§3.2) — trägt mit Präzisierung (Q-1).**
- Zwei Punktdarstellungen desselben reinen Vektors unterscheiden sich um ein gemeinsames δ ∈ I. Die wahre Darstellung ist unter den 2^s.
- Die beiden Direktheitsbedingungen sind notwendig. Der Bericht sagt aber nicht, warum.

**Q-1, Begründung (hergeleitet):**
- Jeder erzwungene Slot an (p,v) liegt in p² ⊗ N_p^(v), und diese Räume sind direkt. Also gilt C_p = ⊕_v C_{p,v}, und ein w ∈ p² ⊗ N_p^(v) ∩ C_p liegt in C_{p,v} ⊂ C_v.
- Wegen P = ⊕_p p² ⊗ N_p ist C ∩ (p² ⊗ N_p) = C_p. Ein w ∉ C_p erhöht also den Rang von C.
- Beide Bedingungen gelten in jedem Zustand, der aus wahren Slots besteht. Deshalb ist auch der abschließende Regenbogen-Obertest (`rainbowBound`) eine zulässige notwendige Bedingung. Er wird aber nie erreicht.

**ZP (§4) — notwendig, trägt.**
- ψ ist auf {b : ε(b) ∈ P³} wohldefiniert, denn Hebungen unterscheiden sich in Y_max ∩ Ziel = τ(P).
- Für x = y + ω ∈ Ziel mit y ∈ 𝒴 ist ψ(ω) = τ⁻¹(x) mod P. Ziel/τ(P) (Dimension 18) wird also von ψ der Ω-Anteile erzeugt.
- Jeder Ω-Anteil zerfällt in χ = 0-Produkte, Differenzen gleicher Typen (beide in Q_all) und Γ-null-Kombinationen der o_τ.
- ZP-teil: Jeder noch offene Nichtreferenztyp trägt höchstens eine Richtung bei.

Im Code geprüft:
- `rem = rmax − baseR` mit rmax = dim(Y₀ + W₀) − 18 und baseR = 27 − dim S;
- der Zielrang 18;
- der Abzug `missing = left − (r0 == 0) − (r1 == 0)`;
- die Prüfung `er.rk − ss.rk > rem` auf Restklassen modulo 𝔈 bzw. S, also auf die richtigen Quotientenränge.

**Q-2 (Beleggrenze).** Die Gegenproben in §5.2 zeigen nur, dass der Test empfindlich ist: Lockert man ihn, gibt es Blätter. Ein Fehler, der den Test zu streng macht (etwa ein zu kleines rem), würde sie ebenfalls bestehen. Die Vollrechnung wird unabhängig nur an sechs Paaren nachgerechnet, und dort ist die Formhebung aus C++ ein Eingang. Ich habe die Schwellen und Formeln im Code gegen die Herleitung gelesen und keinen Fehler gefunden. Eine unabhängige Vollaufzählung gibt es nicht.

### 3.2 u-drei §§1–3 — trägt

- **§1.1:** Mit u = D = 3 sind y = 52, B = 26 (d = 2, q = 1) und ε = 0. Opus' Paarargument benutzt u nicht. Die Farbzerlegung trägt mit derselben Präzisierung O-1.
- **§1.2 RP₃:** trägt. Die Zählung 45 = 26 + dim W₀ − dim(𝒴 ∩ P₀) + dim(E_Y ∩ E₀) habe ich nachvollzogen. Für jedes S₀ ⊇ Σ(E₀ ∩ P³) ist die Abbildung (E_Y + E₀)/E₀ → (P + S₀)/S₀ wohldefiniert und surjektiv, mit Kerndimension ≤ D₀ − 45 + dim(P ∩ S₀). Verlangt ist nur, dass P₀ die Ω-Anteile der Zielelemente enthält, nicht die Kenntnis von U_r.
- **§1.3 ZP₃:** trägt, für jeden reinen Oberraum B ⊇ P mit Zielrang 45 − dim B. Auch wenn Γ₀ nur ein Quotient des wahren Merkmals ist, bleibt das eine gültige Lockerung. Die echten Γ-null-Kombinationen sind insbesondere Γ₀-null.
- **§2 (zwölf σ = 0-Modelle):** trägt.
  - U_r ist der Spann der drei K₀-Zeilen, denn U_r ⊇ K₀-Spann nach §1.4 oben, die Ebenentests fallen alle aus, und u = 3.
  - Γ ist injektiv, also liegt jedes χ = 0-Produkt in E_Y.
  - Code `u3.cpp`: drei Referenzen, Zielrang 19, rmax = dim(Y₀ + W₀) − 19, baseR = 26 − dim S, n über alle 512 Werte. Bei B* = 26 ist die Klasse erzwungen, mit P = P*.
- **§3 Signatur KS (24 Modelle, B* = 27):** trägt, und das Argument ist bemerkenswert sauber.
  - Die lineare Abbildung (χN, ε mod (P*)³) auf dem Produktspann verschwindet auf Ziel: ε = 0 dort, und χN wegen K₀ ⊂ U_r ⊂ K.
  - Sie verschwindet auch auf 𝒴, denn Y-Stellen haben χN = 0 und ε(𝒴) ⊂ (P*)³.
  - Also faktorisiert sie durch 𝓡/(Ziel + 𝒴), und das hat die Dimension u = 3.
  - Dafür braucht man weder P noch die Formen noch die unbekannte Zeile f.

  `check/raw.py` habe ich vollständig gelesen. Es läuft über alle 2¹² Teilmengen der zwölf χ = 1-Typen in der Ebene. Es verlangt Normalenrang 2 und Signaturrang ≤ 3 und prüft, ob die Zielreste modulo R* = Y_max(P*) + Spann aller χ = 0-Produkte (auch außerhalb der Ebene) im Spann der Vertreter liegen. Die Signatur je Typ ist eindeutig (Assertion).

### 3.3 u-drei §§4–5 Kodimension zwei und Symmetrie — trägt mit Präzisierung (D-1)

**§4.1 P₀⁰:** trägt. Weil die Formbedingungen weggelassen sind, ist P₀⁰ ein Oberraum. Die Wahl der kanonischen Vertreter spielt keine Rolle. Im Code ist das t = 0, also θ = 0, q = 0 (die partikuläre Lösung von `solveAffine` mit freien Variablen 0), Φ = 0 und n = 0. Damit ist jede χ = 1-Lösung zulässig.

**§4.2 Normalform, Vollständigkeit (hergeleitet, nachvollzogen).**
- Ein reines P der Kodimension 2 ist ker θ mit surjektivem θ: P* → F₂², und P = Σ_p p² ⊗ ker θ_p.
- Ein Tupel (θ_p) steigt genau dann zu P* ab, wenn Σ_p θ_p|_I = 0 ist, denn P* ≅ (⊕L_p)/{(δ,…,δ)}.
- Aus dim P = Σ dim L_p − m − dim I + r folgt r = m − 2. Der Rang der Familie (θ_p|_I) ist der Rang der h_j, weil die Bildvektoren je Punkt unabhängig sind.
- Der Relationenraum der h_j hat also die Dimension 2 und enthält R₀ und R₁, ist also gleich ⟨R₀,R₁⟩. Damit sind die h_j das Bild der Einheitsvektoren unter einer Injektion ι: F₂^m/⟨R₀,R₁⟩ → I*.

**D-1, Transitivität (hergeleitet, im Bericht nur als „Basisergänzung“).**
- Bei c = 3 ist die Gruppe der Stabilisator eines Funktionals μ ≠ 0 auf I*, also GL₃(ker μ) ⋉ Verschiebungen.
- Zwei Injektionen ι, ι′ mit μ∘ι = μ∘ι′ = f sind konjugiert:
  - Ist f ≠ 0, so ergänze im ι und im ι′ jeweils durch Vektoren aus ker μ zu einer Basis.
  - Ist f = 0, so ergänze innerhalb von ker μ und dann um einen Vektor mit μ = 1.
  - In beiden Fällen erhält die Abbildung zwischen den Basen μ.
- Bei r = 4 ist f ≠ 0 erzwungen.
- Die Gruppe fixiert T_Σ punktweise und erhält p, ist also eine Modellsymmetrie. Sie kann die Extrarichtungen um Elemente von I verschieben. Das ist unschädlich, weil alle 2^{r_p} Extrawerte aufgezählt werden.

Im Code (`p2.cpp`) habe ich nachgelesen:
- `rec` (m ≤ 6, Bildwahlen 0, drei Rang-eins-Bilder, Rang zwei mit fester Basis);
- `caseG` (Rang der Relationen = 2, Quotientenkoordinaten, Musterkonstruktion, Ausschluss von f = 0 bei r = 4);
- `extraRec` (alle Extrawerte);
- `finish` (exakter lokaler Rang, θ surjektiv).

Die Zählung in `check/normalform.py` reproduziert 283 721 und 3 543 099 Einträge auf anderem Weg.

**§4.3 Rangformeln:** Die drei Formeln für D, S und S_cap habe ich nachgerechnet (Rang-Nullität auf ker θ³ bzw. P ∩ W₀ = ker(θ|W₀ ∩ P*)). R₃ ist eine unbedingte notwendige Bedingung. Bei c = 4 fällt jeder Eintrag. Bei c = 3 bleibt nur (D, S, S_cap) = (30, 15, 15). Damit gilt rem = 30 − 45 + 15 = 0 für **jedes** zulässige P. Das ist der Kern von RP-strikt und trägt.

**§5 innere Symmetrie:** trägt. Über F₂ ist det J = 1 für jedes J ∈ GL₂. Deshalb bleiben die Zielform z₀y₁ + z₁y₀ und N = a × b erhalten, und die Farben werden permutiert. Die T-Tafel, X′, die L_p und P* bleiben fest, nur p_G geht in p_G∘J über. Der Abgleich der rohen Produktmengen einschließlich χ in `check/normalform.py` prüft auch die Ebene mit.

### 3.4 u-drei §6 dritte Referenz — trägt mit Präzisierung (D-2, D-3)

**§6.1 (hergeleitet, nachvollzogen).**
- Γ₀: E/E_Y ≅ U_r* → (K₀-Spann)* ist surjektiv mit eindimensionalem Kern.
- Jede Γ₀-null-Kombination g hat in E/E_Y das Bild 0 oder das eine Element ≠ 0 des Kerns.
- Die drei Zweige im Code (`rank1.cpp`, `dfs`) decken das vollständig ab:
  - ε(g) ∈ E_Y;
  - ε(g + g*) ∈ E_Y bei vorhandenem g*;
  - g wird g*.
- χ = 0-Produkte werden zu Recht **nicht** in E_Y verlangt, denn f darf dort ≠ 0 sein.
- Im Zielpreis werden ψ(g*) und bei g + g* zusätzlich ψ(g) mitgeführt. Das ist eine Obermenge des wahren Spanns. Je Typ kommt höchstens eine neue Richtung hinzu, die Schranke `missing` bleibt also gültig.
- Ein Blatt zählt ohne weiteren Test als Rest. Das ist konservativ.

**§6.2 GL₃-Präfixnormierung (hergeleitet).** Für jede Folge c₁, …, c_k in F₂³ gibt es ein g ∈ GL₃, das die Stellen, an denen der Rang wächst, auf e₁, e₂, e₃ abbildet. Alle anderen c_i landen dann im Spann der bisherigen Einheiten. Die Gruppe ist eine Modellsymmetrie: T benutzt keine konstanten Labels, und p verschwindet auf ihnen, also erhält sie auch die Koeffizientenfunktionale p⁰, p¹, p² in den χ = 1-Formeln. Sie lässt E₀⁰, W₀, S₀, P*, die Typen samt Optionsmengen und deren Reihenfolge fest. Die Normierung betrifft die ganze Vertreterfolge in DFS-Reihenfolge, wie der Bericht sagt.

**D-2 (nachgerechnet, Lockerungstest).** `rank1.cpp` hat keine eigene Gegenprobe, und nichts rechnet seine Suche unabhängig nach. Ich habe eine Kopie außerhalb des Repos an Familie 124 laufen lassen (Kappe 2 000 000 Knoten):

| Variante | Ergebnis |
|---|---|
| unverändert (rem = 0, Schranken 26/15/11) | OUT, 172 341 Knoten, 0 Blätter, gleich der Referenz |
| rem = 1, sonst unverändert | **REST**, 276 195 Knoten, 1 Blatt |
| rem = 2, ohne die Schranken 26/15/11 | Knotenkappe erreicht, bis dahin kein Blatt (ohne Aussage) |

Der Ausschluss der 24 Modelle hängt also genau am straffen Preis rem = 0. Die dritte Zeile zeigt nur, dass die gelockerte Suche ohne Kappen nicht in der Laufzeit endet. Sie ist kein Befund. Dieser hängt an der Vollständigkeit der Normalform in §4.2 und an der Rangtafel in §4.3 für **jedes** reine P der Kodimension zwei. Beides trägt nach §3.3.

**D-3 (Beleggrenze).** Wie bei Q-2 gibt es für die Suche in `rank1.cpp` (und für die von `u3.cpp` außerhalb von fünf Stichproben) keine unabhängige Zweitimplementierung. Schwellen und Formeln habe ich gegen die Herleitung gelesen und keinen Fehler gefunden:
- rem = 0;
- C ≤ 26, dim(C ∩ S₀) = `all.rk − ss.rk` ≤ 15, dim(C′ mod E₀⁰) ≤ 11;
- Zielrang 17, k = 2.

Auch die Vorprüfung mit den vollen Farbkomponenten in `forceEach` (v = 0) ist notwendig. Es gilt C = ⊕_v C_v, also liegt e_v ∈ P^(v) ∩ C schon in C_v.

### 3.5 Nachläufe (nachgerechnet)

| Prüfer | Rückgabecode | Wandzeit hier | Schlusszeile |
|---|---|---|---|
| `fable-m15-q-merkmal/run.sh` | 0 | 164 s | ALL CHECKS PASSED |
| `opus-m15-qp-farben/run.sh` | 0 | 448 s | ALL CHECKS PASSED |
| `chatgpt-m15-qp-rest/run.sh` | 0 | 356 s | all comparisons passed |
| `chatgpt-m15-u-drei/run.sh` | 0 | 490 s | all comparisons passed; „66/66 models; no remaining model under inputs“ |

Gelaufen auf vier Kernen, wobei jeder Prüfer höchstens zwei Prozesse startet, mit unveränderten Skripten und einem anderen TMPDIR.

Einzelzeilen, die ich gegen die Berichte abgeglichen habe:
- **qp-rest:** 40 446 Paare, 12 259 510 Knoten, kein Blatt. Die sechs Rohfaktor-Proben enden OUT. Die Gegenproben [4] und [5] enden REST mit einem Blatt, wie verlangt.
- **u-drei:**
  - 67 686 Paare bei σ = 0 ohne Rest.
  - Normalform:
    - c = 4: 283 721 Einträge, keiner besteht R₃.
    - c = 3: 3 543 099 Einträge, davon 3 524 883 mit (D, S, S_cap) = (30, 15, 15).
  - Die vier c = 3-Vertreter enden in `rank1` mit „OUT 172341 0 …“.
  - Die GL₃-Normierungskontrolle zeigt einen eindeutigen Vertreter bei 512 Folgen und 168 Abbildungen.
  - Die falsch gesetzten Schwellen [7] und [8] werden erkannt.

## 4. Gesamturteil Teil 1

**Trägt der Ausschluss der Qp-Zeilen bei dim K₀ = 1 und ε = 0 für u = 2 und u = 3 unter (IH₁₅)? Ja, mit Präzisierungen.** Die Kette:

- **u = 2** (15.9 (2,1,1) im Zweig dim K₀ = 1, 15.10 (2,2,0)):
  - 174 Modelle fallen am Ebenentest (übernommen, nachgerechnet);
  - 24 bei Fable §2.3;
  - 30 bei qp-rest (über Opus' Satz R und Register).
- **u = 3** (15.10 (3,2,1)):
  - 162 Modelle fallen bei Fable §3;
  - 12 bei u-drei §2;
  - 24 bei u-drei §3 (KS);
  - 6 bei u-drei §4 (R₃);
  - 24 bei u-drei §6 (RP-strikt).

Die Präzisierungen P-1 bis P-3, O-1, Q-1 und D-1 sind Begründungen, die im Text fehlen und sich schließen lassen. Ich habe sie oben ausgeschrieben. Q-2, D-2 und D-3 beschreiben Beleggrenzen der Rechnung und keine Lücken: Die Suchen sind ausgeschrieben, ihr Code stimmt nach meiner Lesung mit der Herleitung überein, aber es gibt keine unabhängige Vollaufzählung.

Nicht Gegenstand und nicht geprüft sind die Eingänge in §0.3, darunter die Vollständigkeit des 228er-Registers, die Grundgleichungen des Sechserraums und die D₄-Zerlegung. Ebenfalls nicht Gegenstand sind 15.9 (2,1,1) bei dim K₀ = 2, die ε > 0-Zeilen und u = 4.

## 5. Teil 2: Was sich ergibt (vermutet)

1. **KS ohne Farbzerlegung, für ε > 0 und u = 4.** Die Signaturschranke aus u-drei §3 braucht nur E_Y ⊂ (P*)³ und K₀ ⊂ U_r. Die erste Bedingung gilt im Sechserraum für jede Y-Stelle, auch für Dreier und Einzelblöcke. Ersetzt man in R* den Graphpaarspann Y_max(P*) durch den universellen Spann aller Y-Typprodukte, so wird daraus ein farbfreier Test rank(s_τ: τ ∈ J) ≤ u mit Zielspanntest. Er könnte bei 15.10 (2,0,2) und (2,1,1), wo Opus' Farbzerlegung fehlt, und bei u = 4 schneiden. Ob er dort etwas wegschneidet, ist offen.
2. **Positivprobe für die Suchausschlüsse.** Die Gegenproben von qp-rest und u-drei zeigen nur Empfindlichkeit. Eine echte Positivprobe wäre ein künstlich konsistenter Zustand, den die Suche nicht verwerfen darf, wie Fables V1 für den Formtest. Man könnte etwa eine Färbung, Referenzen und g-Kombinationen aus einer beliebigen Zerlegung eines kleineren reinen Falls übernehmen, falls es dort einen gibt. Billiger und fast so gut wäre eine unabhängige Zweitimplementierung der Suche in `rank1.cpp`: vier Läufe mit je etwa 172 000 Knoten.
3. **RP-strikt als Werkzeug.** Bei u-drei §6 hat erst die Gleichheitslage D + S = 45 für alle reinen P den universellen Rest 2 auf 0 gebracht. Für den Zweig dim K₀ = 2 (H3) wäre die nächste Frage: Gibt eine Kodimension-d-Normalform (u-drei §9, vermutet) dort ebenfalls eine Gleichheitslage, die den Teilrangpreis straff macht, bevor man Formklassen einzeln aufzählt?

## 6. Verbrauch

Subagenten 0, Fremdmodell-Anfragen 0. Rechenzeit:
- vier Nachläufe, zusammen etwa 24 Minuten Wandzeit;
- Lockerungstest: drei Läufe, der längste bis zur Knotenkappe, jeder unter 30 Minuten.

Geändert wurde nur diese Datei.
