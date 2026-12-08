Außerhalb der Stufen, ungeprüft, kein Status.

# Machbarkeitsprobe: Gröbner-Zertifikat zu A₉ in Charakteristik 2

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-groebner.md`. Skript: `claudecode-a9-groebner.py`. Eingabedateien für Singular und msolve sowie Kofaktoren liegen in `claudecode-a9-groebner-eingaben/`, beides im selben Ordner.

**hergeleitet (Prosa)** — Urteil in drei Sätzen. Ein Gröbner-Zertifikat für Fassung V oder für Fassung R als Ganzes ist mit Singular 4.3.2 und msolve 0.6.5 auf dieser Maschine nicht erreichbar. Schon die kleinste echte Teilfamilie von V (feste Blockzerlegung B* aus `claudecode-c4-blocksysteme.md` §3, eine einzige Ω-Gerade, freie Blockoperatoren: 70 Variablen, 35 Gleichungen vom Grad 7) schließt in keinem der beiden Programme innerhalb von 240 bis 300 s ab, ebenso wenig die von Hand eliminierte Paarfassung mit 19 Variablen. Erreichbar sind dagegen Teilfamilien, in denen Prosa-Folgerungen von R die Operatoren eliminieren und nur Geradenkarten mit zwei Variablen je Gerade übrig bleiben: Für B* ergibt sich so über dem algebraischen Abschluss von GF(2), dass höchstens sieben nichtdefekte und je D⁺ höchstens eine defekte Ω-Gerade möglich sind; drei der vier Kartenfälle haben Kofaktoren mit unabhängiger Nachrechnung, der vierte nur ein msolve-Ergebnis [1] ohne Kofaktoren.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Gelesen auf `main` bei `d8fa5ff3f2df8d5588e406c59942283ebe4c90e6` (Blob-SHA, Umfang):

| Datei | Blob-SHA | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc5291487757771160ca97a763d2e4501ffd` | ganz (eingeblendet) |
| `versuche/README.md`, Köpfe aller `versuche/V-*.md` | `c98707232e41f9e2475a1ca9b5ad47c3f6b0ca6e` (README) | Ziel, Idee, Scheitern |
| `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-groebner.md` | `fdd4aba9821822196ea223c8a03772b51cc41076` | ganz |
| `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` (AF) | `8ff42f23bb5a88fdf1d750a7d03d31bca3ee5eea` | §0–§3, §6, dazu §7–§8 beim Weiterlesen |
| `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` (SÄ) | `026c8970021446e595dd2b32d5dc31be536c565b` | §0, §5 |
| `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` (T3) | `6da6e91661a0e70affff86a9304754e5cbb36ccf` | §0, §2, §4 |
| `erkundung/char2-allgemein/claude/claudecode-c4-blocksysteme.md` (C4) | `dec740064db9822f56ca83476082fd9be4ae493b` | ganz |
| `erkundung/char2-allgemein/claude/claudecode-c4-blocksysteme.py` | `32370e3045df3cbea1912493064f00bf94d17566` | Kopf, Körper- und Blockfunktionen (Zeilen 1–260, 340–380) |
| `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (D) | `d4f2451e9edb890d0c46014a56a4eabbe23e25d6` | §0, §1 bis (C6), §6, §7 (bei Bedarf) |

**hergeleitet (Prosa)** — Offenlegung:

- Verzeichnislisten zeigten Namen von `pruefung-*.md`-Dateien, von `LOG.md` und `STATUS.md`. Eine Volltextsuche nach „Gröbner“ und „Nullstellensatz“ über `versuche/` und `erkundung/` gab nur Dateinamen aus, darunter `erkundung/begleitchat-uebergabe.md` und zwei `pruefung-*.md`. Keine dieser Dateien habe ich geöffnet; in `versuche/` gab es keinen Treffer.
- Nach den Rechnungen erschien auf `main` die neue Datei `versuche/V-C4-a9-koeffizientenspann.md` (Stand `8f5c4c2`). Ich habe sie gelesen. Sie legt die C₄-Route ab und betrifft den Gröbner-Ansatz nicht.
- Während der Arbeit schrieb Justus: „Nach der Machbarkeitsprobe an Fassung R hat Fassung V Vorrang; Fassung R deckt nur eins von 83 Spektralprofilen ab.“ Die Zahl 83 übernehme ich als Angabe von Justus, nicht aus einer gelesenen Quelle. Die Probe an R habe ich danach mit zwei kurzen Läufen abgeschlossen (R2d, R2e); der übrige Block 2 ging an V und an die Zertifikate.
- Kein Subagent, kein Fremdmodell. Kein Lean, keine Änderung außerhalb der drei gelieferten Pfade.

**hergeleitet (Prosa)** — Verbrauch: zwei Rechenblöcke, gemessen als Summe der Laufzeiten der Rechenprogramme.

- **Block 1**, ab 14:46 UTC, etwa 25 Minuten: E0, E1, R1, R2a, R2b, R2c, R2d, V1, V2.
- **Block 2**, ab 15:16 UTC, etwa 17 Minuten: V3, V5, V6, R2e, R3.
- Dazu kommen Installation und kurze Prüfläufe unter einer Sekunde.

Ein Folgelauf fand nicht statt.

## 1. Die beiden Systeme

### 1.1 Gemeinsamer Rahmen

**übernommen (Quelle)** — AF (1), (2), §1.2, §2.1 für m = 9: Profil (v,g,d,e,h*,n,s) = (3,0,0,0,1,3,0), r = 44, j = 0, t = 1, k_s = 17, |Ω| = 10, |Y| = 34. In Charakteristik 2 gilt L ∈ {17, 18}. Für A₉ ist L = 18 unmöglich, also L = 17 (AF §1.2): Es gibt genau eine reine Relation F₀ = (X₀², X₁², X₂²), und auf Ω ist h = λ n^[2] mit n = a × b. Ausgaberaum E_out = F³ ⊗ F⁹ (27-dimensional), 𝓥 = 𝒳^⊥ mit dim 𝓥 = 17. In den Koordinaten von C4: 𝓥 = ker(tr: Γ²F³ ⊗ F³ → F), 18 Koordinaten (sechs symmetrische Einträge mal drei) mit einer Spurbedingung.

**übernommen (Quelle)** — Normalform AF (10) in Charakteristik 2 (alle Vorzeichen +):

| Stelle | α | p | q |
|---|---|---|---|
| ω ∈ Ω | (a b), a₀ = 1, a×b ≠ 0 | b ⊗ h, h = λ n^[2] | a ⊗ h |
| t ∈ Y | (a, b₀a), a₀ = 1 | a ⊗ g | a ⊗ h, mit h·a^[2] = g·a^[2] = 0 (AF (14)) |

**hergeleitet (Prosa)** — Daraus die Pfadzeilen AF (18) in Charakteristik 2: Ω: z = a²⊗ν, l = (ab+ba)⊗ν, n^row = b²⊗ν mit ν = n^[2] und λ = 1. Y: z = a²⊗h, l = a²⊗(b₀h + g), n^row = b₀ a²⊗g. λ_L = 1 ist zulässig, weil eine gemeinsame Skalierung von p, q in den Ausgabevektor geht (AF §8, Eingabe B).

### 1.2 Fassung V (voll)

**hergeleitet (Prosa)** — Drei gleichwertige Schreibweisen; alle drei enthalten keine Profilreduktion.

**V-Brent (AF §2.1 mit Ausgabevektoren).**

| Teil | Variablen | Gleichungen | Grad | Fundstelle |
|---|---|---|---|---|
| Ω-Daten | 10 × (a: 2, b: 3, λ: 1) = 60 | – | – | AF (10) |
| Y-Daten | 34 × (a: 2, b₀: 1, h: 3, g: 3) = 306 | 68: h·a^[2] = 0, g·a^[2] = 0 | 3 | AF (14) |
| Ausgaben γ | 44 × 27 = 1188 | 108 × 27 = 2916 Brent-Gleichungen „𝒟 ⊆ span w_t“ | bis 8 | AF §2.4 nach (17) |
| Ungleichungen | 10 (λ ≠ 0), 10 Vektoren (a×b ≠ 0) | Hilfsvariablen u·λ − 1 und v·n − 1 | – | AF (10), (12) |

Zusammen sind das 1554 Variablen ohne Hilfsvariablen und 2984 Gleichungen. Die SC/FE-Ungleichungen (keine gemeinsame Ω/Y-Faser, AF §3.3 Punkt 3) sind **weggelassen**. Das schwächt das System, ein Zertifikat bliebe gültig.

**V-Rang (AF (16), (17)).** Ohne γ, mit denselben 366 Ω- und Y-Variablen. Bedingungen rk(w_t) = 44 (44 × 108) und rk(w̄_t) = 17 (44 × 81).

- rk w̄ ≤ 17 als Faktorisierung w̄ = C·U: 44·17 + 17·81 = 2125 Hilfsvariablen und 3564 bilineare Gleichungen.
- rk w = 44 als Linksinverse: 4752 Hilfsvariablen und 1936 Gleichungen. Die Minorenfassung hat (44 über 18)·(81 über 18) Gleichungen und kommt nicht in Frage.

Nach AF §2.4 genügt diese Fassung schon für die Existenz eines Verfahrens.

**V-Block (AF §3.3).** Die Blockform ersetzt die einzelnen Y-Summanden. Sie wird für jede Blockgestalt getrennt aufgestellt: b Zweierblöcke, 17 − 2b Einerblöcke, p = 17 − b Punkte.

| Teil | Variablen | Gleichungen (Grad) | Fundstelle |
|---|---|---|---|
| Ω-Geraden | 50 (a₁, a₂, b₀, b₁, b₂ je Gerade) | – | AF (10) |
| Punkte P = (1, x, y) | 2p | – | AF (21) |
| G_P | Zweierblock: G_P = (P^[2])^⊥ fest; Einerblock: 1 Kartenparameter | – | AF (21), SÄ §0 |
| Blockkoordinaten der Ω-Zeilen | 10 × 17 = 170 | 10 × 54 Rekonstruktionen von z, l, n^row (Grad 6), enthalten AF (24) | AF (24) |
| Operatoren T_P, N_P | 2·(4b + 17 − 2b) = 34 + 4b | – | AF (20), (24) |
| Eigenbasis der Begleitmatrix | 34 Eigenwerte β_s, 4b Kartenparameter für g_s | 34 + 4b Gleichungen M_P(β_s)g_s = 0 (Grad 4) | AF (22), (23), §8 letzter Absatz |
| Ungleichungen | direkte Summe (det 17×17), Θ-Basis = kubische Unisolvenz (det 10×10, Grad 60), n_L ≠ 0, Eigenbasis je Block, Punkte verschieden | je eine Hilfsvariable | AF §2.3, §3.3 Punkt 1–3 |

Für b = 7, die Gestalt von B*, sind das 50 + 20 + 3 + 170 + 62 + 34 + 28 = 367 Variablen ohne Hilfsvariablen und 540 + 62 = 602 Gleichungen. Die Blockgestalten b = 0, …, 8 und die Lage der Punkte sind getrennte Schichten. Die Rangbedingung (26) folgt nach AF §1.3 auch für A₉; sie ist eine Folgerung, kein Zusatz.

**offen** — In V nicht aufgenommen und darum Abschwächungen: SC/FE-Gleichheitsbedingungen an mehrfachen Fasern, der Ausschluss gemeinsamer Ω/Y-Fasern und die Normierungsfreiheit von b unter globaler Skalierung (b ↦ μb, T ↦ μT, N ↦ μ²N), die die Lösungsmenge um eine Dimension aufbläht. Nicht belegte Zusatzbedingungen habe ich nicht verwendet.

### 1.3 Fassung R (Rest)

**hergeleitet (Prosa)** — Fassung R ist V-Block mit b und der Verteilung der 34 Y-Stellen auf die Spektralklassen als fester kombinatorischer Schicht. Dazu kommen:

| Teil | Variablen | Gleichungen | Fundstelle |
|---|---|---|---|
| Spektralwerte | 11 statt 34 (Klasse statt Stelle), paarweise verschieden | 55 Ungleichungen | SÄ §5, C4 B2–B4 |
| Defektvektor k ∈ 𝓥 | 17 | π₀k = π₀Tk = π₀Nk = 0 (27), k ≠ 0 | D (C1), (C5); SÄ §0 (ker B = Fk) |
| ρ = 3 | 51 (Linksinverse zu (k, Tk, Nk)) | 9 | T3 (T10) |
| Defektkopplung | 10 Skalare s_L | A_{n_L}z_L = s_L k (170), mindestens ein s_L ≠ 0 | D (C6), (C13), (C21); C4 L1, L3, L4 |
| Satz A/B | g₁, g₂: 6; Υ: 27 | g₁(a_L) + g₂(b_L) = 0 (10); Υ_{a_L}ν_L = g₁(b_L)ν_L (30); g₁(P)T_P + g₂(P)N_P = Υ_P|G_P (51) | SÄ §0 (S0) |
| B1–B8, L1–L9 | – | B2–B6 und L5 legen die Schicht fest (Dreiecke, Viererklasse, Typ-III-Ecken); B7, B8, L2, L6 sind Ungleichungen; L7 und L8 folgen aus der Defektkopplung; L9 ist AF (26) | C4 §1.1, §1.2 |

**offen** — Nicht als Polynomgleichung aufgestellt, also weggelassen (Abschwächung): die Typen I–III mit Korangformen χ_β und (S3)–(S15), (S19), (S20), (T1)–(T7), (T11)–(T23). Sie brauchen die lokalen Normalformen aus SÄ §1, die ich nach dem Auftrag nicht gelesen habe. Mehrdeutig blieb mir, ob (S0) als Gleichung von Abbildungen G_P → F³ oder nur auf G_P zu lesen ist; ich zähle sie als 3·d_P Gleichungen je Block. Weil R so nur unvollständig aufgestellt ist, habe ich nach der Abbruchregel nicht mit dem vollen R gerechnet, sondern mit den Teilsystemen in §3.

## 2. Werkzeug

**hergeleitet (Prosa)** — Vorinstalliert war keines der Programme, auch SymPy nicht. Installiert habe ich über `apt-get install -y singular msolve` aus Ubuntu noble/universe:

- **Singular** 4.3.2 (Paket `1:4.3.2-p10+ds-1.1build1`): rechnet über GF(2) und über GF(4) als `(2,w)` mit `minpoly = w2+w+1`.
- **msolve** 0.6.5 (Paket `0.6.5-1build2`): nur Primkörper. GF(4) habe ich als GF(2)[w]/(w² + w + 1) mit w als zusätzlicher Variable kodiert. Die Nullstellenmenge über dem Abschluss bleibt gleich, und die 1 liegt genau dann im Ideal, wenn sie im GF(4)-Ideal liegt.
- Macaulay2 1.22 wäre verfügbar gewesen; ich habe es nicht installiert.

**hergeleitet (Prosa)** — Kontrollbeispiel (E0): Das Ideal (x + 1, x² + 1) ist in Charakteristik 2 gleich (x + 1), weil (x + 1)² = x² + 1 ist. In Charakteristik 0 und 3 ist es (1). Singular gibt `x+1`, `1`, `1`, msolve gibt `field characteristic: 2` und die Basis `[1*x^1+1]`. In GF(4) gibt (x + w)(x + w + 1) = x² + x + 1. Beide Programme rechnen also wirklich in Charakteristik 2.

## 3. Rechnungen

**hergeleitet (Prosa)** — Alle Teilfamilien enthalten das Blocksystem B* aus C4 §3.1 (sieben Zweierblöcke, drei Einerblöcke, Punkte über GF(4)). Mit festen Blöcken ist die Projektion auf die Blöcke eine feste GF(4)-Matrix (Linksinverse der 18 × 17-Basismatrix), also sind alle Blockkoordinaten polynomial in den Geradenvariablen. Variablenzahlen ohne die Konstante w.

### 3.1 Fassung V, Teilfamilien auf B*

| Lauf | Teilfamilie | Variablen / Gleichungen / max. Grad | Programm | Ergebnis |
|---|---|---|---|---|
| E1 | 1 Gerade, alle 62 Operatorvariablen frei, n ≠ 0 | 70 / 35 / 7 | Singular `std` | abgebrochen nach 300 s, RSS 235 MB |
| V1 | wie E1 | 71 / 36 / 7 | msolve F4, 4 Threads | abgebrochen nach 240 s |
| V2 | nur die (24)-Gleichungen der drei Einerblöcke (Abschwächung), k = 2 bzw. 3 Geraden, paarweise verschiedene Normalen | 25 / 15 / 7 bzw. 39 / 24 / 7 | Singular | abgebrochen nach 120 s bzw. 150 s |
| V3 | 1 Gerade, Operatoren fest: zufällige diagonalisierbare Wahl über GF(4) (Einerblock: T = β₁+β₂, N = β₁β₂; Zweierblock diagonal), drei Seeds | 70 / 97 / 7 | Singular | **1 im Ideal**, je unter 1 s |
| V5 | Operatoren der Einerblöcke von Hand eliminiert: Paarbedingungen x_L y_M − x_M y_L = 0 für T und N, k = 2, Zweierblöcke weggelassen | 19 / 9 / 12 | Singular; msolve | beide abgebrochen nach 300 s |
| V6 | wie V5, nur Einerblock 7 | 19 / 5 / 12 | Singular | abgebrochen nach 180 s |

**hergeleitet (Prosa)** — Lesart: V3 zeigt, dass für allgemeine feste Operatoren nicht einmal eine einzige Ω-Gerade zulässig ist. Mögliche Operatoren liegen also in einer sehr speziellen Teilmenge des 62-dimensionalen Operatorraums. Genau diese Menge müsste die Gröbner-Rechnung bestimmen, und daran scheitern E1, V1 und V2: positiv-dimensionale Ideale in vielen Variablen mit Koeffizientenpolynomen vom Grad 6. Auch nach der Elimination der Operatoren (V5, V6) bleiben Paarbedingungen vom Grad 12 in zehn Geradenvariablen, und schon zwei Geraden mit einem einzigen Einerblock schließen nicht ab. Der Rechenverlauf außer der Laufzeit ist für die Abbrüche nicht protokolliert (Singular ohne `prot`, msolve ohne Ausgabe vor dem Ende). Den größten erreichten Grad kenne ich deshalb nicht; das Speichermaximum lag bei 235 MB.

### 3.2 Fassung R, Teilfamilie B* mit Geradenkarten

**übernommen (Quelle)** — Benutzte Prosa-Folgerungen von R: D (C6) A_{n_L}z_L ∈ D = ker B; im Zweig u_Ω = 7 ist D = Fk (D (C1)). Weil T, N mit A_n vertauschen (D (C3)), folgt A_{n_L}U_L = s_L·D⁺ mit U_L = ⟨z_L, Tz_L, Nz_L⟩ und D⁺ = ⟨k, Tk, Nk⟩. Bei ρ = 3 (T3 (T10)) hat D⁺ die Dimension drei; das ist C4 L3 und L4. U_L hängt nur von der Geraden L ab (C4, Funktion `U_L`).

**hergeleitet (Prosa)** — Damit verschwinden Operatoren und Rahmen aus der Rechnung: Eine Gerade wird durch ihre Normale in zwei Karten beschrieben.

- Karte 1: n = (n₀, n₁, 1), a = (1, 0, n₀), b = (0, 1, n₁).
- Karte 2: n = (n₀, 1, 0), a = (1, n₀, 0), b = (0, 0, 1).

Die Ferngerade hat keinen affinen Punkt und ist nach L1 ausgeschlossen. M(L) = A_n U_L ist eine 17 × 3-Matrix polynomial in höchstens zwei Variablen.

| Lauf | Frage | Ergebnis über dem Abschluss von GF(2) | Zeit |
|---|---|---|---|
| R1 | nichtdefekte Geraden: M(L) = 0 | 0-dimensional, genau 7 Geraden, alle über GF(4): n = (1,0,1), (w,0,1), (w²,1,1), (w²,w²,1), (w²,w,1), (0,1,0), (1,1,0). Das sind genau die sieben Geraden mit mindestens drei markierten Blöcken aus C4 §3.4 (im Skriptlauf verglichen). Kubischer Rang 7 | 0,1 s |
| R2a | Geraden mit M(L) ⊆ D⁺₀ = M(L₀), L₀ = {y = 0} | genau 10 Geraden, alle über GF(4): die 7 aus R1, L₀, (1,1,1), (w,w,1). Die letzten beiden haben rk M = 1, sind also nicht defekt im Sinn von ρ = 3. Kubischer Rang aller zehn: 9 < 10 | 0,1 s |
| R2b | Ort rk M(L) ≤ 2 | Karte 1: sieben Büschel, genau die Geraden durch die sieben Zweierblockpunkte; Karte 2: alle vier GF(4)-Werte. Das passt zu C4 L2 (kein Zweierblock auf einer defekten Geraden) | 0,4 s |
| R2c | Paare L₁ ≠ L₂ mit rk M(L₁) = 3 und M(L₂) = M(L₁)X | Karten 12, 21, 22: nur Paare mit nichtdefektem L₂ (M(L₂) = 0); Karte 11 abgebrochen nach 400 s | 0,5 s; 400 s |
| R2d | wie R2c, zusätzlich rk M(L₂) = 3 | Karten 12, 21, 22: **1 im Ideal**; Karte 11 in Singular abgebrochen nach 300 s | 0,6 s; 300 s |
| R2e | Karte 11 von R2d mit msolve, dazu zwei Kontrollen | **Basis [1]** in 2,1 s. Kontrollen: R2d Karte 12 gibt in msolve ebenfalls [1]; R2c Karte 21 gibt in msolve dieselben fünf nichtdefekten L₂ wie Singular | 2,7 s |
| R3 | Kofaktoren (Singular `lift` über GF(2)[…, w]) und unabhängige Nachrechnung von Σ hᵢfᵢ = 1 in Python (eigene GF(2)-Polynomarithmetik) | Karten 12, 21, 22: Identität in Python bestätigt (507, 53, 12 Kofaktorterme). Karte 11: `lift` abgebrochen nach 240 s, **keine Kofaktoren** | 0,4 s; 240 s |

**hergeleitet (Prosa)** — Folgerung für B*: Zwei verschiedene defekte Geraden mit gemeinsamem D⁺ gibt es über keinem Körper der Charakteristik 2.

- Für die Kartenpaare 12, 21 und 22 trägt das ein Zertifikat mit nachgerechneter Identität.
- Für das Paar 11 trägt es nur das msolve-Ergebnis zusammen mit den beiden Kontrollen.

Also hat eine Vervollständigung von B* höchstens 7 + 1 = 8 verschiedene Ω-Geraden; zehn werden gebraucht. Das deckt sich mit C4 §3.4, gilt jetzt aber über dem algebraischen Abschluss statt nur über GF(16). Es braucht L7 nicht in der Markierungsfassung, sondern die Defektkopplung (C6) mit dim D = 1 und ρ = 3. Es betrifft nur das eine Blocksystem B* mit festen GF(4)-Punkten, keine Familie.

**offen** — Für Karte 11 fehlen Kofaktoren. Die Kodierung habe ich durch die Kontrollen kontrolliert: Das Umbenennen der Hilfsvariablen `c(1)` und `d(1)` für msolve ändert das Ergebnis nicht (beide Läufe geben [1]), und die beiden Fälle mit bekanntem Singular-Ergebnis stimmen überein. Ein Zertifikat im Sinn des Auftrags ist das noch nicht. Ein Versuch mit einem dritten Programm oder einer gradbeschränkten Nullstellensatz-Rechnung (Macaulay-Matrix) liegt nahe, weil msolve das Ideal so schnell schließt.

### 3.3 Was ein Zertifikat für Fassung R allein trägt

**übernommen (Quelle)** — Kette bis zum Profil, soweit aus den gelesenen Quellen ersichtlich. Jede Stufe ist Prosa und ungeprüft:

1. A₉-Profil (1) als letzter offener Fall für ⟨3,2,9⟩ bei Länge 44, Charakteristik 2. Herkunft `chatgpt-restprofile-9-11.md`, von mir nicht gelesen.
2. SC/FE-Rahmen, L = 17, Normalform (10), Blockform AF §3.3, Faserverbot (9) und (26) (AF §1.3).
3. Astra (A), (B) und der Ausschluss der vollständigen Inzidenz, also u_Ω ≤ 7; der Zweig u_Ω = 7 mit dim D = 1 (D §0, §1). **offen:** Wo u_Ω ≤ 6 behandelt wird, geht aus den gelesenen Quellen nicht hervor.
4. Satz A und B (g₁, g₂, Υ), (G2)–(G6) mit Σδ_β = 11 (SÄ §0); daraus die Spektralprofile, nach Justus 83, darunter 10 × (1,3) + 1 × (1,4).
5. Rang X₀ ∈ {1, 2}, Typ-III-Zwang (S18) (SÄ §3–§5).
6. ρ ∈ {1, 2, 3}; ρ = 1 und ρ = 2 fallen nach T3 §2.1 mit D §4; Rest ρ = 3 (T10).

**hergeleitet (Prosa)** — Ein Zertifikat für Fassung R schließt also nur das eine Profil im Zweig u_Ω = 7, ρ = 3. Es trägt nichts, solange die Stufen 1–6 und die übrigen Profile nicht geschlossen sind. Das hier erreichte Teilergebnis zu B* schließt noch weniger: ein einzelnes Blocksystem in dieser Schicht.

## 4. Einschätzung

**hergeleitet (Prosa)** — Fassung V: Mit freien Operatoren oder freien Punkten ist kein Lauf in Reichweite. Selbst die schwächsten echten Teilfamilien mit einem festen Blocksystem enden nach Minuten ohne Ergebnis. Die volle Fassung V liegt um Größenordnungen darüber: 367 Variablen in einer einzigen Blockschicht, 1554 in der Brent-Form. Ein längerer Lauf mit denselben Formulierungen hat nach meiner Schätzung keine Aussicht. Ein anderes Programm allein vermutlich auch nicht, denn msolve war bei V1 und V5 ebenfalls erfolglos.

**hergeleitet (Prosa)** — Was erreichbar war, beruhte immer auf einer Prosa-Folgerung, die die Operatoren linear eliminiert (A_{n_L}U_L ⊆ D⁺) und die Gerade auf eine Karte mit zwei Variablen bringt. Ein Weg für V wäre dieselbe Elimination mit dim D = 8 − u_Ω statt 1. Dann wären Teilräume D⁺ höherer Dimension als Unbekannte nötig (Graßmann-Karten), und die Rechnung wäre wieder eine Paar- oder Tripelrechnung in wenigen Geradenvariablen. Das ist ein Vorschlag, kein Ergebnis. msolve schloss das inkonsistente Paarsystem (R2e, 17 Variablen) in 2 s, an dem Singular nach 300 s noch rechnete. Für Systeme, die vermutlich (1) erzeugen, ist msolve also das bessere Werkzeug; Kofaktoren liefert es aber nicht.

**offen** — Kein Zertifikat für Fassung V oder für Fassung R. Keine Dimension und kein Punkt für ein Ideal ≠ (1) in V, weil kein V-Lauf abschloss. E2 und E3 (zwei und drei Geraden mit freien Operatoren) sind aufgestellt, aber nicht gerechnet, weil schon E1 abbrach.

## Anhang: Aufruf, Laufzeit, Rohausgabe, Prüfsummen

**hergeleitet (Prosa)** — Aufruf im Ordner `erkundung/char2-allgemein/claude/`: `python3 -I -B claudecode-a9-groebner.py [Experiment ...]`; ohne Argument laufen alle Experimente. Python 3.13.18, nur Standardbibliothek, Seed 20261208, dazu Singular 4.3.2 und msolve 0.6.5.

**hergeleitet (Prosa)** — Die Läufe fanden einzeln in dieser Reihenfolge statt: E0 und E1; R1; R2a; R2b; R2c; R2d; V1 und V2; V3 und V5; V6 und R2e (erste Fassung); R2e; R3. Ein Gesamtlauf aller Experimente würde etwa 45 Minuten dauern und hat nicht stattgefunden.

- Nach dem Lauf von E1 wurde die Gradangabe im Kopf der Singular-Dateien korrigiert (`maxdeg1` war ohne Bibliothek nicht definiert, Fehlermeldung unten). Die Eingabedateien von E1–E3 habe ich danach ohne Rechnung neu erzeugt. Die Gleichungen von E1 sind dieselben.
- `pair_text` bekam für R2d den Schalter `both_rank3`; bei `False` ist der erzeugte Text derselbe wie bei R2c.

Rohausgabe (gekürzt nur in den langen msolve-Basen der Kontrollen, markiert mit „…“):

```
== E0_control ==
Singular: finished 0.0 s
x+1
1
1
x2+x+1
msolve: finished 0.0 s
#field characteristic: 2 ... [1*x^1+1]:

== E1_one_line ==
E1_one_line: k=1 lines, variables 70, generators 35
  status: TIMEOUT after 300 s, wall 300.1 s, max RSS of children so far 235 MB
  ? `maxdeg1` is not defined   (header line only; std was still running at the timeout)

== R1_nondefect_lines ==
 chart 1: variables 2, generators 51
  time_s 0   dim 0  vdim 5
  n0*n1+(w+1)*n1, n1^3+(w+1)*n0^2+(w)*n0+1, n0^3+1
  component 1: n1,n0+1           component 2: n1,n0+(w)
  component 3: n1+1,n0+(w+1)     component 4: n1+(w+1),n0+(w+1)
  component 5: n1+(w),n0+(w+1)
 chart 2: variables 1, generators 51
  dim 0  vdim 2   n0^2+n0   component 1: n0   component 2: n0+1

== R2a_lines_in_Dplus0 ==
 D+_0 = A_n0 U_L0 over GF(4): annihilator dimension 14 (so dim D+_0 = 3)
 chart 1: variables 2, generators 42   dim 0  vdim 8
  components: (n1,n0) (n1,n0+1) (n1,n0+w) (n1+w+1,n0+w+1) (n1+1,n0+1)
              (n1+1,n0+w+1) (n1+w,n0+w+1) (n1+w,n0+w)
 chart 2: dim 0  vdim 2   components: n0, n0+1
 [Python] cubic rank nondefect 7, all ten 9; rank A_n U_L: 0 for the seven R1 lines,
          3 for (0,0,1), 1 for (1,1,1) and (w,w,1)

== R2b_rank_locus ==
 chart 1: minors 680  dim 1
  components: n0+n1+(w), n0+(w+1)*n1+(w), n0+(w)*n1+1, n0+n1+1, n0+(w), n0+(w+1), n0+1
 chart 2: dim 0  vdim 8  components: n0+(w+1), n0+(w), n0, n0+1

== R2c_pairs_same_Dplus ==
 charts L1:1 L2:1   TIMEOUT after 400 s
 charts L1:1 L2:2   nvars 13 ngens 52 time_s 0  is_one 0  components: n0b+1 | n0b
 charts L1:2 L2:1   nvars 13 ngens 52 time_s 0  is_one 0
  components: (n1b+w,n0b+w+1) (n1b+w+1,n0b+w+1) (n1b+1,n0b+w+1) (n1b,n0b+w) (n1b,n0b+1)
 charts L1:2 L2:2   nvars 13 ngens 44 time_s 0  is_one 0  components: n0b+1 | n0b

== R2d_defect_pairs ==
 charts L1:1 L2:1   TIMEOUT after 300 s
 charts L1:1 L2:2   nvars 14  ngens 53  time_s 0  is_one 1  dim -1
 charts L1:2 L2:1   nvars 14  ngens 53  time_s 0  is_one 1  dim -1
 charts L1:2 L2:2   nvars 14  ngens 45  time_s 0  is_one 1  dim -1

== V1_msolve_one_line ==
  msolve file V1_msolve_one_line.ms: variables 71, generators 36
  msolve: status TIMEOUT after 240 s

== V2_oneblocks ==
 k=2: variables 25, generators 15   TIMEOUT after 120 s   nvars 25 ngens 15 maxdeg 7
 k=3: variables 39, generators 24   TIMEOUT after 150 s   nvars 39 ngens 24 maxdeg 7

== V3_fixed_operators ==
 trial 0: finished 0.6 s  nvars 70 ngens 97 maxdeg 7  is_one 1  dim -1  memory_kB 26768
 trial 1: finished 0.4 s  is_one 1  dim -1  memory_kB 16528
 trial 2: finished 0.4 s  is_one 1  dim -1  memory_kB 14422

== V5_pairs_eliminated ==
 k=2: variables 19, generators 9   Singular TIMEOUT after 300 s  (nvars 19 ngens 9 maxdeg 12)
  msolve file V5_pairs_k2_msolve.ms: variables 20, generators 10   msolve TIMEOUT after 300 s

== V6_pairs_one_block ==
 k=2, block 7 only: variables 19, generators 5   Singular TIMEOUT after 180 s

== R2e_c11_msolve ==
  R2e_c11 (charts 11, L2 rank 3: True): msolve finished 2.1 s
  #variable order: n0a, n1a, n0b, n1b, x0, ..., x8, cc_1, e1, e2, dd_1, w
  #length of basis: 1 element   [1]:
  R2e_control_c12 (charts 12, L2 rank 3: True): msolve finished 0.0 s   [1]:
  R2e_control_R2c_c21 (charts 21, L2 rank 3: False): msolve finished 0.0 s
  #length of basis: 14 elements  [1*x8^1, ..., 1*x0^1, 1*w^2+1*w^1+1,
   1*n0b^1*n1b^1+1*n1b^1*w^1+1*n1b^1, 1*n1b^3+1*n0b^2*w^1+1*n0b^2+1*n0b^1*w^1+1,
   1*n0b^3+1, 1*n0a^4*cc_1^1+1*n0a^1*cc_1^1+1]:

== R3_certificates ==
  R3_cert_c12 lift: finished 0.4 s; singular_check 1
  R3_cert_c12 independent Python check: sum h_i f_i == 1 : True  (generators 54, cofactor terms 507)
  R3_cert_c21 lift: finished 0.0 s; singular_check 1
  R3_cert_c21 independent Python check: sum h_i f_i == 1 : True  (generators 54, cofactor terms 53)
  R3_cert_c22 lift: finished 0.0 s; singular_check 1
  R3_cert_c22 independent Python check: sum h_i f_i == 1 : True  (generators 52, cofactor terms 12)
  R3_cert_c11 (charts 11): msolve finished 2.1 s
  R3_cert_c11 lift: TIMEOUT after 240 s

[Python, no Singular] c4 lines >=3 marked == R1 lines: identical lists of 7 normals
```

**hergeleitet (Prosa)** — SHA-256:

| Datei | SHA-256 |
|---|---|
| `claudecode-a9-groebner.py` | `88204db5289cf2f5529ecc09a0d54b01746ef5251d832a4112292a082b4f3ec6` |
| `E0_control.ms` | `811af98768cc0e4e522b87a59e4bbcb2102d10b2028c3616936937cb3f17820b` |
| `E0_control.sing` | `fd032c3af27b282a740d1780784b009469bb9bfca2fe2b08e3627e5a6fdf527a` |
| `E1_one_line.sing` | `9737e374ebf8de6f17856d672064b313c0d593d581dde52b711c3e2de5a34800` |
| `E2_two_lines.sing` | `0640d26a5fa171cfa32373c54d622b9ca0e0ccc15ca255b982916784a4a291bd` |
| `E3_three_lines.sing` | `d4e743c300ef598dd57cba5a8b8e0535648b3ab57f7dd16bcaa5aa2c8b970df0` |
| `R1_nondefect_chart1.sing` | `810ffe993b4d774b5d0db93180e11e1e384030d77088d26b68dafbf219a8d271` |
| `R1_nondefect_chart2.sing` | `4ab921b7867608af645cfed5d5f60d01b6349445ce2ff1ec23abe13fe6378cce` |
| `R2a_Dplus0_chart1.sing` | `551aad86e50315661fb2e4c29be1e24b3133dd79b54ed522fb71d41d4ce9f12a` |
| `R2a_Dplus0_chart2.sing` | `59a41cf037ecf3d9916fc153872d16368a0cbc43a643b05b7cbe5df963412e40` |
| `R2b_rank_locus_chart1.sing` | `0fd31b17c7bdce8fc79ce8c009458fc5cec2fc61f31ecf37b2bfc334d5cac740` |
| `R2b_rank_locus_chart2.sing` | `bffee9cb1611f47e7e6baa0e020b770216eea5451bd7708350f8835428069cb9` |
| `R2c_pairs_c11.sing` | `f9f2594af82fd8e031f70ff872f579c5c2fd03c7a6882c49c8332ef386d03d25` |
| `R2c_pairs_c12.sing` | `04d29ce101c1402ffb8e5df3017188a7c4113720db565644029cf96f81fadecd` |
| `R2c_pairs_c21.sing` | `136735ddb1e1a82b19feac8f1f66b8a190be4e7af602eb06d86515dd955ead3c` |
| `R2c_pairs_c22.sing` | `e4cb1d00e484dac5a9fd57475fef634d6a15378a3ee4c9b72ba3ea589698c6dc` |
| `R2d_defect_pairs_c11.sing` | `ae82527468dc0fa90ed004f0827a6d4d65265b20e01aa5ccab884c0d97aada7b` |
| `R2d_defect_pairs_c12.sing` | `502b7db807839c0074ae8c3f88c1499bd3a7658e1ff2f6d10bab6626f0c37e2e` |
| `R2d_defect_pairs_c21.sing` | `b9fb3cc8903710942b6a95506822bfd09f0c49184ffce37f053c2bcca7b3ebba` |
| `R2d_defect_pairs_c22.sing` | `7bf90294739c91683da78c1a1ea92ed2adea42d5274a971383643863609c9945` |
| `R2e_c11.ms` | `966a9d7c983142f79358622d2ba293607aab66f4bdd27ccf5434215b2bc97891` |
| `R2e_c11_write.sing` | `7ccaac71311a476d1fd45cd0140df51a99cdb20319ca9c271fa837d0a958aa84` |
| `R2e_control_R2c_c21.ms` | `c2e73660eec0ed138b2954bb750bde0b2dd0309cec7e7fe5f17c61ffa99773d1` |
| `R2e_control_R2c_c21_write.sing` | `45ae31923a21f1a532b3ce1d13ec8615af32d3388f7fc8d7b6806900c6e08564` |
| `R2e_control_c12.ms` | `97dee61d3087d02c169e9eaeddebea4ad7d5430672f0e02adf878ddd792afcef` |
| `R2e_control_c12_write.sing` | `00073b2d609e86bdc6b8dc009229465a80e8eb9047bbffc930b14b6b25347c1d` |
| `R3_cert_c11.ms` | `966a9d7c983142f79358622d2ba293607aab66f4bdd27ccf5434215b2bc97891` |
| `R3_cert_c11_lift.sing` | `c9a2694003094f7555102d91cb91ce16bab75394a52712a63e1f358e8ea26c62` |
| `R3_cert_c11_write.sing` | `b6cb6b9a8786a86d44015fce9b5d0ed7efd27bd48b1892f668f1f2fcc673aae8` |
| `R3_cert_c12.ms` | `97dee61d3087d02c169e9eaeddebea4ad7d5430672f0e02adf878ddd792afcef` |
| `R3_cert_c12_kofaktoren.txt` | `44c0428f16809fb456d1ebf4e018a3f730348a7dbc2c3184a6b613cc27d50d67` |
| `R3_cert_c12_lift.sing` | `4a7d82ebcb359477efbf68502cd5875ff8404f151aab2c8f2c9ed9c62b455a0c` |
| `R3_cert_c12_write.sing` | `f4d4612e1bbecf426209ccef06d43fa75e3e294a3d157a1e8e656ac35ec22c84` |
| `R3_cert_c21.ms` | `c34c78988bd46655422d037b59214affffe311b4f307a73fdcb1c7ea70e2d7df` |
| `R3_cert_c21_kofaktoren.txt` | `4a9adb9ae8e2a2f25720eb1e7d9bb81bd3cd1c57105323e5a19dcee3c497153d` |
| `R3_cert_c21_lift.sing` | `9e23deceebbced8980b377d94a54039a0374f2b716b65ea306031127cea0fcbe` |
| `R3_cert_c21_write.sing` | `56c99896efaf26ae9409d31fc77c01f8bedc2ed98afa40020d2d8fb03e47cb63` |
| `R3_cert_c22.ms` | `915d588a4cb7128ddcbbffd8fce39197c5c4517ef37565afbad66e58d2d43bf9` |
| `R3_cert_c22_kofaktoren.txt` | `ea8ceb7b7a89064a7bf076bd9e3d9d0312ba1ae63d025f5a95f54b4e842f6cf4` |
| `R3_cert_c22_lift.sing` | `733bc5763a408831bf7d3040556820ae968cb5613ff21f1f234f859806f6c6c7` |
| `R3_cert_c22_write.sing` | `0f17b99b6cfb7d3b7a2ac26387d216467dbcbd80316a55a01e8ad3b436a44a56` |
| `V1_msolve_one_line.ms` | `5c44003d0e5bc8a561222cfdc4df90054a202251396bbc24a51483e7f1b184e9` |
| `V1_msolve_one_line_write.sing` | `b82475edf9e95f305fec4839191a97ab96cf5f57faedd5472d2126947fb51a88` |
| `V2_oneblocks_k2.sing` | `42b70be93def43896a10cdf32cd0f59febb41d8eaba716fcb7ad6b0351a9c447` |
| `V2_oneblocks_k3.sing` | `c21aa4a8a6b483f089904bfc615b0a23a481495545a84d92e9da2b6feddbb799` |
| `V3_fixed_operators_0.sing` | `0918f97d2f764cb98396e633b575a949356f9ae39aa661b299398754d7a52fb8` |
| `V3_fixed_operators_1.sing` | `d9723ff32f6a440de7e16fbb0918cc067c1dfc55e117a5938766a0f5d68ba78a` |
| `V3_fixed_operators_2.sing` | `33a470eb505811cc1d1af40f610cd2f4028238552e67a4ea69b8d58b2ba00239` |
| `V5_pairs_k2.sing` | `ce39e798bc49bd033ea4120135a5992c75ddd6a04860a0a48c5f8d94257c17c6` |
| `V5_pairs_k2_msolve.ms` | `5b3435d1952c920dd11f8d2b1cc5d0bb47057625555c38753f9881508143049a` |
| `V5_pairs_k2_msolve_write.sing` | `34a5155d06f30db032149cb3d175041593429648aa0a6829978767b8c92eb1fa` |
| `V6_pairs_one_block.sing` | `48c768c51e2752c929a6c8a94d6738b63994827ce25dde6caaf5832f8e014bf8` |

**hergeleitet (Prosa)** — `R2e_c11.ms` und `R3_cert_c11.ms` sind gleich, ebenso `R2e_control_c12.ms` und `R3_cert_c12.ms`. Die Kofaktordateien enthalten je Zeile den Kofaktor zum gleichnamigen Erzeuger in der `.ms`-Datei, in derselben Reihenfolge, über GF(2)[Variablen, w].
