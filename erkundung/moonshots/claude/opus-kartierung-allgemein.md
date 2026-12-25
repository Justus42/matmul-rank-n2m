Außerhalb der Stufen, ungeprüft, kein Status.

# Karte der allgemeinen Werkzeuge über F₂ bei ⟨3,2,m⟩, m = 12 bis 15

- **Auftrag:** `erkundung/moonshots/auftrag-opus-kartierung-allgemein.md` (opus-kartierung-allgemein).
- **Autor:** Claude Code, eine Sitzung, keine Subagenten, keine Fremdmodelle.
- **Lesestand:** `main` bei `ea33f35bc04ac2fea6b8da987d65c5cacd6d337c` (Merge von #2087).
- **Gegenstand:** keine neue Mathematik, sondern eine Karte. Ich ordne die Werkzeuge, die bei den Profilen 13.3, 14.3, 14.8, 15.3, 15.9 und 15.10 entstanden sind, und frage, wo ein Parameter mehrere Zweige oder mehrere m zugleich schließen würde. Ich führe keinen Beweis aus und rechne nichts nach.

**Kennzeichnung meiner eigenen Aussagen.**
- **[Ü] übernommen:** Die Aussage steht so in der genannten Fundstelle. Ich habe sie nicht neu abgesichert.
- **[H] hergeleitet:** meine Lesart, Zuordnung oder Zählung aus den Fundstellen. Das ist Buchführung, kein neuer Beweis.
- **[V] vermutet:** nicht belegt. Dazu gehören alle Aufwandsschätzungen und alle Vorschläge für Verallgemeinerungen.

Eine Kennzeichnung am Anfang eines Absatzes, einer Liste oder einer Tafel gilt für das Ganze, bis eine andere kommt.

**Stand eines Werkzeugs (Spalte „Stand“).** Das ist der Stand in der Quelle, nicht mein Urteil:
- *Prosa*: in der Quelle von Hand hergeleitet;
- *+P*: dazu ein Programm oder Prüfer, vom Begleitchat nachgelaufen;
- *gel. (#n)*: gegengelesen in Pull Request n, mit dem genannten Urteil;
- *Lean-E*: als Lean-Paket unter `erkundung/char2-allgemein/lean/` gebaut, ohne Aussagen-Abgleich.

Nichts davon hat einen Status. Kein Mensch vom Fach hat eines der Werkzeuge gelesen.

**Grenzen dieser Karte [H].**
- Gelesen habe ich die Tafeln, Satzformulierungen und Voraussetzungen der im Auftrag genannten Berichte, die Präzisierungen der Gegenlesungen, `stand.yml` (Einträge zu m = 12 bis 15 und zu den Werkzeugen) und `lean-machbarkeit/opus-lean-sechzehner.md`. Die Beweise habe ich nur dort im Wortlaut gelesen, wo ich eine Geltungsfrage klären musste: Sätze A, B, C, D, das Ein-Normalen-Lemma, Lemma P und Satz Z, die labelkorrigierte Kontraktion.
- Die 13.3-Kette und die 14.8-Kette kenne ich nur aus den Tafeln und aus `stand.yml`. Ihre Zuordnung in §3 ist deshalb gröber.
- `versuche/` habe ich zu den Einträgen V-SE, V-VH, V-SZ und V-QPF gelesen. Die dort genannten Sackgassen stehen in §6 bei den betroffenen Hebeln.
- `PROTOKOLL.md` (Abschnitte 1 bis 6), `STATUS.md` (Kopf) und das Ende von `LOG.md` habe ich gelesen, wie `CLAUDE.md` es verlangt.

---

## 1. Tafel der Werkzeuge

**[H]** Die Tafel fasst den Katalog aus §2 zusammen. Die Spalte „m“ sagt, ob das Werkzeug in der Quelle an eine Breite gebunden ist: *frei* heißt, Aussage und Herleitung enthalten m nicht, *param.* heißt, m geht als Zahl ein, ohne dass die Herleitung an der Zahl hängt, *m = …* heißt, die Herleitung benutzt eine Eigenschaft dieser Breite. „bin.“ heißt binäre Auswertung ℰ oder binärer Rahmen ist Voraussetzung.

| Nr. | Werkzeug (Dubletten in Klammern) | Kern | m | θ, binär | Stand | Fundstelle |
|---|---|---|---|---|---|---|
| R1 | DIM | n = 3k + g + d + e (s = 0), m − 8k = h\* + 2g + 3(d + e) | frei | alle | Prosa | `char2-allgemein/chatgpt-steigung-39-8.md` §1 |
| R2 | Lemma F | s = 0 über F₂ (DH = V₀ = ⊥), drei direkte Frobenius-Quadratkanäle | frei | bin. | Lean-E | `a10-a12/opus-binaerer-schritt-m10-12.md` §1; `paket-lemma-f` |
| R3 | SK (Frobenius–Koszul) | 2g ≤ d + e | frei | bin. | gel. (#1865), Lean-E | `chatgpt-m15-frobenius-koszul.md`; `paket-sk` |
| R4 | Lemma S (Einsetzen) mit S1, S2, f₁ ≤ 1, f₂ ≤ 3 | dim V ∩ (F₂³ ⊗ U′)³ ≤ r − 3j − R₂(m − j) | frei, braucht (IH_m) | bin. | Prosa+P, Lean-E (`lemmaS`) | `a10-a12/fable-beweisarchitektur.md` §3 |
| R5 | Rahmenungleichungen | q ≤ g + d, ε ≤ g + 2d, σ ≤ d + p, B + R ≤ ε + σ, u_S ≤ d + q | frei | σ ≤ d + p in Char. 2 nur mit Hasse | Prosa, teils Lean-E | `chatgpt-restprofile-9-11.md` §0; `begleitchat-lesenotiz-m17.md` |
| R6 | Kubik-Lemma (Fano-Kubiken) | 3 dim W − dim I ≤ dim(S ∩ F^Ω) ≤ g + 2d | frei | bin. | gel. (Fable #1781), Lean-E | `chatgpt-m17-f2-abschluss.md` §2; `paket-kubik` |
| R7 | Kopplungspreis 44/9 | m ≥ 9k + 2g + d + 3e + ν + (g + d − q) | frei | bin. | gel. (#1977), Lean-E | `chatgpt-f2-kopplungspreis-44-9.md`; `paket-kopplungspreis` |
| R8 | Quadrikpreis (G3), Satz Q | ρ_H ≤ 1 bei k = 1, d + e ≤ 2 | frei | bin. | gel. (#1994, #2002) | `chatgpt-f2-architektur.md`, `chatgpt-quadrikpreis-allgemein.md` |
| R9 | Satz I, Lemma H, Paarzahl | Rahmenprofil bis auf d basisfrei; Kollisionstypen billig kollinear, Rang 2, voll | param. | θ ≥ 1 | gel. (#1870, #1896) | `3213-fanokern/fable-beweisarchitektur-m13.md`, `gegenlesung-paarzahl.md`; Lemma H: `opus-14-3-theta.md` §3 |
| R10 | Zweierblock-Preis (Ergänzungslemma mit Hopcroft–Kerr) | R(⟨2,2,n⟩) ≤ 4n − \|S\| + 2 dim Π(span S), dazu ⟨2,2,n⟩ ≥ ⌈7n/2⌉ | frei | bin. | Prosa+P; HK Literatur | `char2-allgemein/opus-14-3-h3.md` §2.1 |
| S1 | Schlupf S1–S4 | \|Ω\| = m + k + θ + σ₃; g = 0 ⇒ σ₁ ≥ θ + σ₃; θ = g = 0 ⇒ straffe Basis; k = 1, m ≤ 15 ⇒ g = 0 | frei (S4: m ≤ 15) | alle | gel. (Helium #2044) | `moonshots/claude/opus-sechzehner-schlupf.md` |
| S2 | Defektlemmata P1–P5, Lemma B | e_tot ≤ 1; sieben Restprofile; Raum B mit (B1)–(B4) | param., Suchen m = 13, 14, 15 | straff | gel. (#2044, #2045) | `opus-sechzehner-schlupf.md`, `opus-sechzehner-defekt.md`, `chatgpt-sechzehner-defekt-m15.md` |
| S3 | Satz G (Keim, Typenliste, Paare) | kein straffes punktdirektes 5m − 1 für m ≤ 15 | frei bis m = 15 | straff | gel. (#2044) | `fable-sechzehner-satz.md` §6, `opus-sechzehner-keimpaare.md` |
| S4 | Theta-Karte T1–T3 | θ + σ₃ = g + u + d_Ω + q; θ ≤ u + d_Ω + q; Klassen je m | frei (T3 je m) | θ ≥ 1 | in `antigravity-gegenlesung-straff.md` mitgelesen; `stand.yml`: nicht gegengelesen | `opus-sechzehner-theta-karte.md` |
| N | Normalensatz (Normalenpreis = Satz A = A\*) | Normalen spannen A\* ⊗ M ⇒ Σ_c u_c ≥ 6a; Gleichheit ⇔ direkt; unter Budget ≤ 6a alle 21 Hüllen direkt; je Farbe u_c ≥ 6, voll ⇒ 11, zwei voll ⇒ 15 | frei, param. in a = dim M | θ ≥ 1, bin. | A: gel. (#2076); A\*: Prosa+P | `chatgpt-14-3-acht.md` §2, `opus-14-3-normalen.md` §2.1, `chatgpt-13-3-pi-vier.md` §3 |
| B | Punktpreis (Satz B, B′, Hyperebenenform) | Σ_q dim Z_{p,q} ≤ 2 dim M_{c,p}; O ≤ 2 min_c(u_c + s_c); mit Hyperebene 2d_P − 1 | frei, param. in a | θ ≥ 1, bin. | B: gel. (#2076); B′: Prosa+P | `chatgpt-14-3-acht.md` §§3–4, `opus-14-3-normalen.md` §2.2 |
| I | Injektivität von α (Null-α-Schluss) | kein Ω-förmiger Vektor über K ⇒ α injektiv | param. | θ = 1, bin. | gel. (#2076, Dot §5) | `chatgpt-14-3-acht.md` §5, `opus-14-3-normalen.md` §2.3 |
| C | Äußerer Punktpreis (Satz C, Varianten i = 8 und x_out = 15) | κ_out ≤ i bzw. ≤ 10 | m = 14 (dim K = 2) | θ = 1, 2 (h = 4), bin. | gel. (#2082, #2086) | `chatgpt-14-3-ueberschuss.md` §3, `chatgpt-14-3-h4.md` §2 |
| K | Ebenensatz (labelkorrigierte Kontraktion = Binarität bei θ = 1 = gemeinsamer binärer Normalenpunkt) | alle aktiven Ω in binärer Ebene L ⇒ A ⊗ M_f = U, 3h ≤ dim U ≤ m | param. | θ ≥ 1, auch nichtbinär | §4 von H4: gel. (#2086); H5 §2: Prosa | `chatgpt-14-3-h4.md` §4, `chatgpt-14-3-h5.md` §2, `chatgpt-13-3-pi-vier-theta-zwei.md` §2 |
| D | Relationscodepreis (Geradenargument, Mindestgewicht 7 ⊂ Satz D mit Mindestgewicht 9, Griesmer) | gruppennulliger Relationscode der inaktiven Ω hat Mindestgewicht ≥ 9; Länge ≥ Σ⌈9/2^j⌉ | Satz D frei; Dimension param. | f₁ ≤ 1, K4; nicht bin. | MG 7: gel. (#2086); MG 9: Prosa+P | `chatgpt-14-3-h4.md` §6, `chatgpt-14-3-h5.md` §3 |
| E | Ein-Normalen-Lemma (Lemma E), dim K₀ ≤ 2 | bewegtes G kann nicht ganz auf einer Normalengeraden liegen | m = 15 (k_H = 15 = 3n) | Qp, generische Farbe | Prosa+P | `chatgpt-m15-k0-zwei.md` §§1–2, §6 |
| Z | Formenraum über U_r (Lemma P, Satz Z, Farbzerlegung, Satz R) | dim P = 29 − u; Formen ⊥ P werten in U_r aus; S(θ, n) ≥ 45 − dim(Y₀ + W₀) | m = 15 (Zahlen), Satz Z param. | reine Zeilen ℓ₀ = 0 | Prosa+P | `fable-m15-q-merkmal.md` §1, `opus-m15-qp-farben.md` §§1–2 |
| U | U_r-Kopplung (gemeinsames μ = Kopplungsmodell (Z) = Satz Z Punkt 2) | ein globaler Raum U_r = ker C_Ω an allen Punkten zugleich | param. | alle | 14.8: gel. (Helium #2073); kappa: Prosa+P | `opus-14-8-kopplung.md` §1, `opus-14-3-kappa.md` §4, `opus-14-3-acht.md` §3 |
| F | Büschel- und Frobenius-Werkzeuge der h\* ≤ 1-Profile | Frobenius-Raum ohne lineare Syzygie, Normalendecodierung, Sättigungssatz h ≤ 8, Syzygienpreis j(ℒ), Polarrang drei, torsionsfreier Frobeniusquotient, Rang-17-Hebel | meist param., Register je m | θ ≥ 1, h\* ≤ 1 | teils gel. (#2010, #2016, #2023) | `chatgpt-bueschel-*.md`, `chatgpt-14-8-*.md`, `chatgpt-m15-theta*.md` |
| X1 | V-h-Reduktion R1–R7 | μ-Abbildung, Koszul-Code, b ≥ 2k + 2l + σ₃ − e_tot, n − n₀ ≤ 3θ, h\* ≥ b − λ − τ | frei, auch in k | bin. | Prosa+P | `opus-vh-ersparnis-eins.md` |
| X2 | Netzwerkzeuge N1–N9 | Kernsatz, Netz, Submodularität, Gradidentität, Normalform h\* = 0, binärer Grenzwert, Sparblöcke, Paarungsformel | frei | bin. | Prosa+P | `fable-sechzehner-eins.md` |

**Dubletten, zusammengeführt [H].**
- **Normalenpreis, Satz A und A\*** sind drei Stärken derselben Aussage „die Normalen n(p, q) ⊗ α spannen A\* ⊗ M“. Je Farbe gibt sie u_c ≥ 6 (der Normalenpreis aus `chatgpt-13-3-pi-vier.md` §3), über alle Farben Σ u_c ≥ 6a (A\*), und unter dem Budget (A0) die volle Direktheit (A). Dazu gehört Dots Abschätzung u_c ≥ 6d + ⌈3(4 − d)/2⌉ für reine Punktrelationen (`chatgpt-14-3-h5.md` §3.1). Ich führe sie als ein Werkzeug N.
- **Satz B und Opus' B′** sind derselbe Injektivitätsschluss. B′ braucht nur die Direktheit der drei Farbhüllen. Die Hyperebenenform aus Dot §4 (2d_P − 1) ist B mit kleinerem Zielraum.
- **Mindestgewicht 7 und Satz D (Mindestgewicht 9)** sind dasselbe Geradenargument. MG 7 setzt rechte Direktheit (β = w) voraus und schließt Relationen mit ≤ 6 Stellen aus. Satz D braucht nur die Gruppengleichungen und schließt mit einer endlichen Tafel auch 7 und 8 Stellen aus. MG 7 ist damit überholt. Der Griesmer-Codepreis gehört zu beiden.
- **Labelkorrigierte Kontraktion, Binarität bei θ = 1 und der gemeinsame binäre Normalenpunkt** sind ein Satz: Liegen alle aktiven linken Werte in einer binären Ebene L, so ist die kontrahierte Ausgabe A ⊗ M_f ganz in U = ℰ(X). Bei 13.3 hieß der Satz „Paketgerade verlassen“, bei 14.3 H4 „Kreuzblock verschwindet“, bei H5 „θ = 1 erzwingt binäre ℰ“.
- **Kopplungsmodell (Z) bei 14.3, gemeinsames μ bei 14.8 und Satz Z Punkt 2 bei 15** sind dieselbe Beobachtung: U_r = ker C_Ω ist ein einziger Raum, und jede lokale Bedingung an einem Punkt muss mit demselben U_r verträglich sein.
- **Fables N2 und Opus' R1′** beschreiben beide die Transporter als lineare Syzygien des Netzes bzw. als Koszul-Code. **Fables N9 und Opus' τ in R5** sind dieselbe Paarung, N9 gibt ihr eine Formel.
- **Fables Aussage C und Opus' R2** sind dieselbe Zählung, R2 ohne Straffheit und mit Zusatzglied σ₃.

---

## 2. Katalog

**[Ü]** Wortlaut und Voraussetzungen nach der Fundstelle, gekürzt. **[H]** sind meine Bemerkungen zur Geltung.

### 2.1 Rahmen (R1–R10)

**R1 DIM.** [Ü] n = 3k + g + d + e mit s = 0 über F₂; m − 8k = h\* + 2g + 3(d + e); bei s = 0 gilt 8x − 3m = 10g + 15d + 15e + 5h\*. Daraus ⌈39m/8⌉ ≤ R₂ (`chatgpt-steigung-39-8.md`). [H] Frei in m, Grundlage aller Profillisten. In Lean steht `binary_slope` (39m ≤ 8r) im Paket `paket-kubik`.

**R2 Lemma F.** [Ü] Über F₂ ist s = 0, also DH = V₀ = ⊥; drei direkte Frobenius-Quadratkanäle (`a10-a12/opus-binaerer-schritt-m10-12.md` §1; Lean `paket-lemma-f`, 47 Sätze).

**R3 SK.** [Ü] 2g ≤ d + e für jede Breite und Länge (`chatgpt-m15-frobenius-koszul.md`, gel. #1865; Lean `sk_bound` in `paket-sk`). [H] Zusammen mit R1 folgt S4 (g = 0 bei k = 1, m ≤ 15). Ohne R3 gäbe es keine Lücke zwischen straffer Seite und θ ≥ 1.

**R4 Lemma S.** [Ü] Für U′ ⊆ X der Dimension j: dim(V ∩ (F₂³ ⊗ U′)³) ≤ r − 3j − R₂(⟨3,2,m − j⟩). Folgerung S1 im straffen Fall unter (IH_m): Σ_c dim(D_c ∩ F₂³ ⊗ U′) ≤ 2j − 1; S2: zu jedem u ≠ 0 höchstens ein (P, c) mit P uᵀ ∈ D_c. Daraus f₁ ≤ 1, f₂ ≤ 3, f₁₂ ≤ 22, f₁₃ ≤ 24 (`fable-beweisarchitektur.md` §3; übernommen in `chatgpt-14-3-h5.md` §1). [H] Frei in m, aber nur mit (IH_m). Bei m = 15 gibt Lemma S f₁ ≤ 1 direkt aus (IH_15) (Theta-Karte T9). Damit entfällt dort die Abhängigkeit von 14.3 und 14.8.

**R5 Rahmenungleichungen.** [Ü] q ≤ g + d, u_S = dim(S ∩ F^Ω) ≤ d + q, ε ≤ g + 2d, σ ≤ d + p, B + R ≤ ε + σ (`chatgpt-restprofile-9-11.md` §0; `begleitchat-lesenotiz-m17.md`). In Charakteristik 2 braucht σ ≤ d + p die zweite Hasse-Ableitung (`SlopeHasse.lean`), B + R ≤ ε + σ braucht c_λ ≠ 0 auf Ω. In Lean: `qOm_le`, `moving_direction_bound`.

**R6 Kubik-Lemma.** [Ü] 3 dim W − dim I ≤ dim(S ∩ F^Ω) ≤ g + 2d, aus den drei Fano-Kubiken F_ij = X_iX_j(X_i + X_j), die auf Y verschwinden (`chatgpt-m17-f2-abschluss.md` §2). Bei m = 17 schließt es M17a bis M17c auf einmal. [H] Das Lemma ist frei in m. Bei m = 12 bis 15 wirkt es als Filter der Restlisten (`chatgpt-f2-kubik-m12-15.md`). Das Muster „ein Lemma statt drei Hilfstupel“ ist das Vorbild für die Hebel in §6.

**R7 Kopplungspreis 44/9.** [Ü] m ≥ 9k + 2g + d + 3e + ν + (g + d − q), also 9R ≥ 44m + 1 (gel. #1977; Lean `lower_bound_slope_44_9_zmod_two`). [H] Für m ≤ 17 folgt k ≤ 1. Damit ist „Ersparnis eins“ der einzige Fall bei 12 bis 15.

**R8 Quadrikpreis.** [Ü] (G3): ρ_H ≤ 1 bei k = 1 und d + e ≤ 2; Satz Q: 7 dim K₂(H) ≤ 91D + 17u − 72ρ_H (gel. #1994, #2002). [H] Er streicht C₁₂ Nr. 6, 7 und k_H = 12, 13 bei 14.8 und 15.10.

**R9 Satz I, Lemma H, Paarzahl.** [Ü] Satz I: Das Rahmenprofil ist bis auf d basisfrei; 13.2 und 13.3 sind eine Klasse von Spannen. Lemma H: Eine billige kollineare Kollision gibt A′ ⊗ k ⊆ D_c ∩ A ⊗ K (Dimension 2), eine vom Rang 2 Dimension 4, eine volle u_c ≥ 11. Paarzahl: β ≥ 22 + u + d_Ω − 2q_Ω (bei 13). [H] Satz I und Lemma H sind frei in m. Die Paarzahl ist bei 14 und 15 mit anderen Konstanten übertragen.

**R10 Zweierblock-Preis.** [Ü] Ergänzungslemma: Für jede unabhängige Menge S von Produkten in W = L² ⊗ K′² mit dim K′ = n gilt R(⟨2,2,n⟩) ≤ 4n − \|S\| + 2 dim Π(span S) (`opus-14-3-h3.md` §2.1). Mit Hopcroft–Kerr R(⟨2,2,n⟩) ≥ ⌈7n/2⌉ (Literatur, als Eingang übernommen). [H] Frei in m. Der Eingang Hopcroft–Kerr über F₂ wird bei 13.3 (⟨2,2,9⟩ ≥ 31, Theta-Karte T5) und bei 14.3 H3a (⟨2,2,10⟩ ≥ 35) gebraucht. Er folgt nicht aus (IH_m).

### 2.2 Straffe Seite (S1–S4)

**S1 Schlupf.** [Ü] Für jedes binäre Verfahren mit unabhängigen Produkten: θ = (σ₁ + σ₂ − σ₃)/2, \|Ω\| = m + k + θ + σ₃, σ₂ = θ + g − e₀ ≤ θ + g. Bei g = 0 gilt in jeder Basis σ₁ ≥ θ + σ₃. Bei θ = g = 0 hat der Spann eine straffe Basis derselben Länge (S3). Bei k = 1, m ≤ 15 ist g = 0 (S4). Gegengelesen, trägt.

**S2 Defekt.** [Ü] P1: Ein zweidimensionaler Defektraum ohne linearen Defekt erzwingt r_c − w_c ≥ 4 (endliche Rechnung über F₂⁸). P2: unter (IH_m), straff, k = 1, m ≤ 16 ist e_tot ≤ 1. P3: Restprofile m = 13: eines, m = 14: eines, m = 15: fünf. Lemma B: im Einrelationenfall ein vierdimensionaler Raum ⟨T⟩ ⊕ {α_v} mit lokalen Bedingungen (B1)–(B4); Suchen B(13), B(14), B(15) ohne Überlebende. Dots Zweirelationentest erledigt die vier übrigen Profile bei 15. [H] P1 ist frei in m, P2 und P3 sind parametrisch, die drei Suchen sind je m eigene Rechnungen. Opus vermerkt selbst, dass in keiner Suche ein Knoten die sechs Defektpunkte aus (B3) erreicht (`opus-sechzehner-defekt.md` Nr. 5). Das ist die Stelle für Hebel H3 in §6.

**S3 Satz G.** [Ü] Unter (IH_m) gibt es kein straffes, punktdirektes binäres Verfahren der Länge 5m − 1 für m ≤ 15: 823 Typen, zwölf Typentripel, kleinster Gruppenrang 17, alle 351 Lagen mit Rang 17 scheitern am universellen Test. Positivkontrolle an den vier Sparblöcken. [H] Eine Typenliste und eine Paarsuche für alle m ≤ 15. Das ist das einheitlichste Stück der ganzen Kette.

**S4 Theta-Karte.** [Ü] T1: θ + σ₃ = g + u + d_Ω + q in jeder Rang-eins-Basis. T2: bei g = 0, θ ≥ 1 ist (u, d_Ω, q) = (0, 0, 0) unmöglich, θ ≤ u + d_Ω + q. T3: Die Klasse θ ≥ 1 bei k = 1 besteht aus 13.3; 14.3 und {14.7, 14.8}; 15.3 und {15.9, 15.10}. [H] T1 und T2 sind frei in m und sortieren die lokalen Tupel. T3 ist je m eine endliche Liste.

### 2.3 Normalen und Punktpreis (N, B, I)

**Gemeinsame Voraussetzung [Ü].** A = F₂³, M = F₂^a, binäre surjektive Auswertung ℰ: X → A ⊗ M, K = ker ℰ, jedes inaktive Ω hat ein gemeinsames α in seinen drei Farbwerten, und die Normalen n(p, q) ⊗ α der Ω spannen A\* ⊗ M. Bei 14.3 gilt a = 4, dim K = 2.

**N Normalensatz.** [Ü]
- *Normalenpreis* je Farbe: Rang der Normalen der Farbe c ≤ 2u_c − 9s_c, also u_c ≥ 6, s_c ≥ 1 ⇒ u_c ≥ 11, zwei unabhängige volle Koeffizienten ⇒ u_c ≥ 15 (`chatgpt-13-3-pi-vier.md` §3, `opus-14-3-normalen.md` E2).
- *A\**: Σ_c u_c ≥ 6a, und Gleichheit gilt genau dann, wenn U₀, U₁, U₂ direkt liegen. Bei θ = 1 und m = 14 ist das gleichwertig mit Σ_c κ_c = 4, κ_c = dim(D_c ∩ A ⊗ K) (`opus-14-3-normalen.md` §2.1).
- *Satz A*: Unter (A0) Σ_{c,R} dim M_{c,R} ≤ 6a ist S ⊗ M = ⊕_{c,R} R² ⊗ M_{c,R} (`chatgpt-14-3-acht.md` §2). Präzisierung der Gegenlesung #2076: (A0) ist eine Schranke an Σ dim M_{c,R}; der Übergang von u_c braucht s_c = 0, das bei u_c ≤ 10 aus dem Normalenpreis folgt.

[H] Satz A ist in a parametrisch und frei in m. Die Breite geht nur über die Direktheitsbedingung ein: Bei a = 4 heißt Direktheit Σκ = 2m − 25 + θ (`opus-14-3-normalen.md` §10). Bei 13 genügt eine billige kollineare Kollision, bei 14 braucht man vier Dimensionen K-Anteil, bei 15 sechs.

**B Punktpreis.** [Ü]
- *Satz B*: Unter A ist für jeden Punkt p einer Farbe die Abbildung ⊕_q Z_{p,q} → p^⊥ ⊗ M_{c,p} injektiv, also Σ_q dim Z_{p,q} ≤ 2 dim M_{c,p} und O ≤ 2 min_c Σ_R dim M_{c,R}.
- *Hyperebenenform*: Liegt M′_{P} als echte Hyperebene in M_{P}, so ist die Schranke an P gleich 2d_P − 1 (Dot §4).
- *B′*: Es genügt die Direktheit der drei Farbhüllen; dann O ≤ 2 min_c(u_c + s_c) ≤ 16 (`opus-14-3-normalen.md` §2.2).

[H] B zählt Ω-Stellen an einem festen Punkt gegen die Dimension der Punkthülle. Mit I (α injektiv) wird daraus \|Ω\| ≤ O ≤ 16 bei a = 4. Das ist der eigentliche Hebel: |Ω| = 15 + s bei 14.3, also fällt jedes Tupel mit s ≥ 2 unter Direktheit und Injektivität, mit Hyperebenen auch s = 1.

**I Injektivität von α.** [Ü] Gibt es keinen Ω-förmigen Vektor über K, so sind die α unabhängiger Ω mit fester linker Matrix unabhängig. Bei H3b folgt das aus der Lage der billigen Kernhüllen (`chatgpt-14-3-acht.md` §5; Kriterium (I) in `opus-14-3-normalen.md` §2.3).

### 2.4 Paketgerade und Ebenen (C, K)

**C Äußerer Punktpreis.** [Ü] Rahmen: L Paketgerade, f ∈ A\* mit ker f = L, W_{c,R} die ganzen reinen Punktrechten, I = ⊕_c Σ_{R ∈ L} R ⊗ W_{c,R}, i = dim I, x_out = Σ dim X_c. Die äußeren reinen Rechten spannen X, also x_out ≥ m; die Normalenprojektion gibt Δ(I) = L ⊗ M vom Rang 2a = 8. Bei 14.3, π′ = 4 folgt (i, o) ∈ {(9, 14), (8, 15)}.
- *Satz C*: Ist x_out = 14 und gilt (C1) i = 9 oder (C2) i = 8 mit Φ(T) ≠ 0 auf der Kerngeraden, so sind an jeder inneren Stelle die inneren Rechten der äußeren Ω unabhängig, also κ_out ≤ i (`chatgpt-14-3-ueberschuss.md` §3).
- Präzisierungen #2082: P1 (in (C1) wird die Direktheit der rohen Farbstücke gebraucht), P2 („genau eine Farbe“ entbehrlich), P3 (die Paketkollision vom Rang 2 bei i = 8 deckt nur `opus-14-3-normalen.md` §5 über A und B).
- *Varianten aus H4*: bei i = 8 ist Δ|I injektiv, also κ_out ≤ 8 auch ohne (C2); bei x_out = 15 höchstens zwei fehlerhafte Punktgruppen, κ_out ≤ 10 (`chatgpt-14-3-h4.md` §§2.1–2.2; gel. #2086).

[H] Satz C ist **an dim K = 2 gebunden**. Das äußere K-Lemma im Beweis benutzt, dass K = F₂² genau drei Nichtnullvektoren hat, und folgert daraus Matrixrang zwei. Bei m = 15 ist dim K ≥ 3 (`opus-14-3-normalen.md` §10), und der Schritt trägt so nicht. Die übrigen Teile (x_out ≥ m, Δ(I) = L ⊗ M, Kerndimension i − 2a) sind parametrisch. C setzt außerdem voraus, dass alle aktiven Ω in L liegen.

**K Ebenensatz.** [Ü] Liegen alle aktiven Ω mit ihren linken Werten in einer binären Ebene L, so hängt der kontrahierte Kreuzblock exakt linear von den Paketlabels ab (Gleichung (4.2) in `chatgpt-14-3-h4.md` §4), Labelnull trägt nichts bei, und es folgt A ⊗ M_f = U = ℰ(X), also 3h ≤ dim₂ U. Das gilt für jedes h, auch nichtbinär und auch bei σ ≠ 0. Präzisierung Q2 (#2086): Der Schluss braucht die Basiszusammensetzung, die Linearität des Labels und die Keilgleichung für jede Farbkomponente. In H5 §2 liefert dasselbe Argument bei θ = 1: Die aktiven Punkte haben einen gemeinsamen Annullator, der eine binäre Ebene ist, also 3h ≤ 14, mit k_H ≥ 11 folgt h = 4, und die binär unabhängigen Gewichte λ_c erzwingen σ = 0. Damit ist ℰ binär vom Rang 12.

[H] dim U ≤ dim X = m. Der Satz ist also parametrisch: 3h ≤ m. Bei 13 gab er „Paketgerade verlassen“, bei 14 h ≤ 4, bei 15 gäbe er h ≤ 5. Zusätzlich hängt die Folgerung „h = 4, binär“ an k_H ≥ 11, also an der Rahmenlage.

### 2.5 Relationscode (D)

**D Relationscodepreis.** [Ü]
- *Geradenargument*: Für jede nichtleere gruppennullige Relation T der inaktiven Ω hat jedes getroffene Fano-Linienaggregat R_N Rang zwei. T trifft mindestens sechs Geraden. Eingänge: f₁ ≤ 1 und K4, die Unabhängigkeit der Ausgabeklassen der inaktiven Ω modulo B^E (`chatgpt-14-3-h4.md` §6, gel. #2086 mit Q3).
- *Satz D*: Der Code der Teilmengen, deren rechte Summen in jeder Farb-Punkt-Gruppe null sind, hat Mindestgewicht ≥ 9 (endliche Tafel aller Linienmultimengen bis n = 8 unter GL₃(F₂)). Binarität von ℰ wird nicht gebraucht (`chatgpt-14-3-h5.md` §3).
- *Griesmer-Codepreis*: Ein binärer Code der Dimension b und des Mindestgewichts d hat Länge ≥ Σ_{j<b} ⌈d/2^j⌉.
- *Dimension*: Der Code hat bei m = 14 mindestens die Dimension κ₀ − (10 + H). H ist die Zahl der Farben, in denen eine volle reine Punktrelation nicht schon vom Budget ausgeschlossen ist. Ergebnis: H = 0 ⇒ κ₀ ≤ 11, H = 1 ⇒ κ₀ ≤ 12, H = 2 ⇒ κ₀ ≤ 14.
- Q3 (#2086): Mit Griesmer ist K5 (κ₀ ≤ 14) bei β = w überflüssig.

[H] Satz D ist **frei in m**. Er benutzt die Fano-Ebene, f₁ ≤ 1 und K4, sonst nichts. Parametrisch ist nur die Dimensionsschranke. Aus §3.1 von H5 lese ich sie allgemein als dim C ≥ κ₀ − (β + H − m): Die Rechtenpaare liegen in einem Raum der Dimension Σ w_c − m, und Σ_{c,R} dim W_{c,R} ≤ β + H. Bei m = 14, β = 24 gibt das 10 + H.

### 2.6 Quadrik, U_r und Formen (E, Z, U)

**E Ein-Normalen-Lemma.** [Ü] Unter k_H = 15, n = 5 und eindeutiger primitiver Quadrik Q gilt: Ist G ∈ V ⊗ F mit W_G(v) ≠ 0, so liegen nicht alle W_G(v)_t auf einer festen Normalengeraden. Beweis über X_F ≅ A_F ⊗ H(v)\* und das Quadrikbild F·Q des 16-dimensionalen Auswertungskerns. Folgerungen: dim K₀ ≤ 2 (u = 2); dim K₀ = 2 ⇒ h = 6; bei u = 3 enthält K₀ stets eine Ein-Normalen-Richtung, also kein h = 7 (`chatgpt-m15-k0-zwei.md` §§1–3, §6).

[H] Der Beweis benutzt m = 3n (dim X_F = 15 = 3 · 5) und dim 𝒦(v) = 3n + 1 mit primitivem Q. Ich lese keine weitere Bindung an 15. [V] Das Lemma gilt in jeder Lage mit k_H = m = 3n und eindeutiger primitiver Quadrik.

**Z Formenraum über U_r.** [Ü]
- *Lemma P*: In einer reinen Zeile (ℓ₀ = 0) hat der Spann P der Y-Labeltensoren die Dimension 29 − u.
- *Satz Z*: 𝒵 = P^⊥ ist binär von Dimension 16 + u; für Φ ∈ 𝒵 liegen die drei z-Koeffizienten von Ψ(Φ) in U_r; die C_t mit t ∈ Ω spannen 𝒵 auf, ihre Relationen sind genau U_r; 𝒦(v) ⊂ 𝒵 ⊗ F. Folgerung P1: B\* ≥ 29 − u (`fable-m15-q-merkmal.md` §§1.2–1.3).
- *Farbzerlegung*: P = ⊕_v P^(v) mit Σ_p dim N_p = 27, ∩_p N_p = 0.
- *Satz R*: Für jede Formklasse θ und jedes n gilt S(θ, n) ≥ 45 − dim(Y₀ + W₀) bei ε = 0 (`opus-m15-qp-farben.md` §§1–2).

[H] Satz Z Punkt 3 gibt dim 𝒵 = rank C_Ω = \|Ω\| − u. Die Zahlen 29 − u und 16 + u sind also 3m − \|Ω\| + u und \|Ω\| − u bei m = 15, \|Ω\| = 16 + 2u. Die Herleitung benutzt Reinheit, S = K′ und Lemma B. [V] In m-freier Form lautet Satz Z: „In einer reinen Zeile ist P = (span C_Ω)^⊥, und Formen ⊥ P werten in U_r aus.“ Damit wäre er an jedem Profil mit h\* ≤ 1 verfügbar.

**U U_r-Kopplung.** [Ü] Bei 14.8, h = 6, (2,2,2) mit eindimensionalem sichtbarem Schlüssel gilt U_r = ⟨z, μ⟩ mit einem unbekannten binären μ auf Ω, und μ ist an allen sieben Punkten derselbe. Daraus (K1) Rang[s z μ] = r_τ + 2 und (K2) dim⟨Pfad_p, z, μ⟩ ≤ h_p + 2 an jedem Punkt (`opus-14-8-kopplung.md` §1; Helium #2073: trägt). Bei 14.3 ist das Kopplungsmodell (Formel (Z), gemeinsame α, Normalenspann) dieselbe Art Bindung (`opus-14-3-kappa.md` §4, `opus-14-3-acht.md` §3).

[H] Das Prinzip „U_r ist global“ hat an drei Stellen Register geschlossen (14.3 H2 (a), 14.8 drei Resttafeln, 15.9 Qp über Satz Z). Es ist nirgends als eigener Satz formuliert.

### 2.7 Transporter und Netz (X1, X2)

**X1 V-h-Reduktion.** [Ü] R1: μ: Syz → K^Ω injektiv, Y = Σ μ_t(Y) C_t, 𝕄 = μ(Syz) hat Kodimension θ + σ₃ − g. R1′: Koszul-Code, h\* = dim 𝒦^⊥ − dim 𝕄^⊥. R2: b ≥ 2k + 2l + σ₃ − e_tot ohne Straffheit. R3: n − n₀ ≤ 3θ. R4: verdrehte Transporter existieren (⟨3,2,17⟩, Länge 85, k = 0). R5: h\* ≥ 2k + 2l + σ₃ − e_tot − λ − τ. R6: λ = τ = 0 und e_tot ≤ 2l + σ₃ ⇒ h\* ≥ 2, dann fallen E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10. V1 (τ = 0), V2 (λ = 0) vermutet, 335 Verfahren ohne Gegenbeispiel, keines in der Zielklasse (`opus-vh-ersparnis-eins.md`).

**X2 Netzwerkzeuge.** [Ü] N1 Kernsatz dim K(ℓ) ≥ n − k − g − s, über F₂ 2k + d + e; N2 Transporter sind die linearen Syzygien des Netzes; N4 Submodularität und κ ≤ κ_sub + κ_quot; N5 Gradidentität Σ(δ_i − 1) = h\* + k + g − τ; N6 Normalform bei h\* = 0; N7 binärer Grenzwert; N8 Sparblöcke (Keimträger j = 9, f = 17); N9 Paarungsformel Σ x_t γ_t N_t = s⁻¹(a₁ + s²a₂). V1′ vermutet (`fable-sechzehner-eins.md`).

[H] X1 und X2 sind die einzigen Werkzeuge, die weder an m noch an Straffheit noch an ein Profil gebunden sind. Nach `versuche/V-SE-sechzehner-eins.md` sind N1, N4 und Lemma S zusammen Zählaussagen und schließen kein Profil aus. Ein Ausschluss braucht eine Aussage über Grade oder über die Lage zu den Fano-Geraden.

### 2.8 Büschel- und Frobenius-Werkzeuge (F)

[Ü] Aus den Ketten zu 14.7, 14.8 und 15.9/15.10, nur nach den Tafeln:
- Frobenius-Relationsraum ohne lineare Syzygie für jedes ρ_H (`chatgpt-f2-kopplungspreis-44-9.md`, gel. #1977);
- Normalendecodierung, Koeffizientenspann, fester Rohsyzygienraum (`chatgpt-bueschel-14-7.md`, gel. #2010);
- Syzygienpreis j(ℒ) bei Kubikkern RP₂, Sättigungssatz h ≤ 8, Nullfarbensatz (`chatgpt-14-8-bueschel.md` und Folgeberichte, teils gel. #2016, #2023);
- bei m = 15, k_H = 14: dim HP₃ = 44 mit torsionsfreier Präsentation, Rang zwei von R ausgeschlossen; bei k_H = 15 Polarrang drei und Primitivität von Q; Rang-17-Hebel (`chatgpt-m15-theta.md` §§1–3);
- Quadratkanal am Fano-Punkt (`chatgpt-m15-theta-zwei.md`); torsionsfreier Frobeniusquotient M/P Q_R (`chatgpt-m15-theta-drei.md` §1).

[H] Diese Werkzeuge sind meist parametrisch formuliert, werden aber je m mit eigenen Präsentationen und Registern eingesetzt. Für die Karte zählen sie als halb allgemein.

---

## 3. Zuordnung der entschiedenen Zweige

**Legende der Spalte „Art“ [H].**
- **I**: reine Instanz eines allgemeinen Werkzeugs, dazu Einsetzen und Arithmetik;
- **I+Z**: Instanz plus eine fallspezifische Bilanz von Hand (Zählung von Dimensionen, Paaren, Schlüsseln);
- **R**: endliches Register, Suche oder SAT-Lauf für diesen Fall. Das ist die fallspezifische Arbeit.

Alle Ausschlüsse gelten relativ zu (IH_m) und den Eingängen der Fundstellen [Ü].

### 3.1 13.3 (θ ≥ 1, g = 0)

| Zweig | Werkzeuge | Art | Fallspezifisch | Fundstelle |
|---|---|---|---|---|
| π′ = 5 | N (Normalenpreis 28 > 26) | I | – | `chatgpt-13-3-pi-drei.md` |
| π′ = 4, θ = 1 | K („Paketgerade verlassen“), Paarzahl R9 | I+Z | Pfadbilanz 22 > 21 | `chatgpt-13-3-pi-vier.md` §§1–3 |
| π′ = 4, θ = 2, σ = 0, max β_c ≤ 8 | K (gemeinsamer Keilraum) | I+Z | Rangpreis 2h + max(⌈(12 − h)/2⌉, ⌈(j − 1)/3⌉) ≤ 17 | `chatgpt-13-3-pi-vier-theta-zwei.md` |
| π′ = 4, θ = 2, Rest | Fables Klassen 1–14, Schlüsselzählung, Querkanäle, Elf-Spalten-Normalform, D'Ambrosios Relationspreis | R | 3 955 Breitensignaturen, 262 143 Formen, DP über Fünferklassen | `fable-13-3-rest.md`, `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`, `chatgpt-13-3-klasse-dreizehn-schnitt.md` u. a. |
| π′ = 3, (0,0,1) | Lemma K (Klassenformel) + N | I+Z | 23 > 22 | `opus-13-3-pi-drei-quotient.md` |
| π′ = 3, (0,1,1) | exakter Relationsraum, R4 mit R₂(9) ≥ 45 | I+Z, teils R | Viererschnitt Pfaddimension 8 > 7, 66 Zeilen | `chatgpt-13-3-pi-drei-null-eins-eins*.md` |
| π′ = 3, (1,1,1) | Konstantenrang neun, gemeinsamer Annullator | R | 64 Bildformen | `chatgpt-13-3-pi-drei-eins-eins-eins.md` |
| π′ = 2 | κ₀-Tafeln, reiner Kernausschnitt | R | 123 bzw. 41 numerische Zeilen | `chatgpt-13-3-pi-zwei*.md` |
| π′ = 1 | κ₀-Tafeln | R | 52 + 35 Zeilen | `chatgpt-13-3-pi-eins*.md`, `chatgpt-13-3-kappa-zehn.md` |
| Eingänge | Satz P (f₁ ≤ 1 ohne 60), R10 (HK ⟨2,2,9⟩ ≥ 31) | I | – | `chatgpt-13-3-punktdirektheit.md`, Theta-Karte T5 |

[H] Bei 13.3 sind nur π′ = 5 und die Kollisionsbilanzen reine Instanzen. π′ = 1, 2 und der Kern von π′ = 4, θ = 2 sind Register. Die Werkzeuge N, B, C, D entstanden erst bei 14 und wurden auf 13 nicht zurückgetragen (`opus-14-3-normalen.md` §10: „A und B anwendbar, aber schwach“).

### 3.2 14.3

| Zweig | Werkzeuge | Art | Fallspezifisch | Fundstelle |
|---|---|---|---|---|
| θ = 0 | S1 (S3, Basistausch), straffe Seite über 14.2 | I | Typ 3000/4001 | `opus-gegenlesung-typ-3000-4001.md` |
| π′ = 3, (0,0,0), (1,0,1); π′ = 4, (1,0,1) | aus 13 wörtlich | I | – | `opus-14-3-theta.md` (D3) |
| π′ = 5, null oder eine billige Farbe, Rang-2-Typ | N, Lemma H | I+Z | 33, 30, 32 > 28; f₁-Verträglichkeit | `opus-14-3-theta.md` §§3–4 |
| H1 (π′ = 5, zwei oder drei billige kollineare; π′ = 4 (0,0,1); π′ = 3 (0,0,1) Q ≠ R) | Klassenformel, R4 an der Kernebene | I+Z | – | `opus-14-3-theta-zwei.md` |
| π′ = 3 (0,0,1), Q = R, voll + voll, voll + Rang 2 | N | I+Z | 26, 25 > 24 | `opus-14-3-theta.md` §6 |
| H2 (a) | U (Kopplungsmodell) | R | 14 Klassen der Farbe 2, SAT mit nachgeprüften Modellen | `opus-14-3-kappa.md` |
| H2 (b) | N (A), B, Hyperebenenform, I | I | O ≤ 14 < 16 | `chatgpt-14-3-acht.md` §4, `opus-14-3-normalen.md` §3 |
| π′ = 4 (0,1,1), θ = 1, „billig/voll“-Zeilen | N | I+Z | 24 > 23 | `opus-14-3-theta.md` §5 |
| H3b, voll c₀ / billig d | U (wie H2 (a)) | R | dieselben 14 Klassen | `opus-14-3-h3.md` §3.2 |
| H3b, billig / billig | N (A\*), B, I | I | O ≤ 16, 14, 12 < 17 | `chatgpt-14-3-acht.md` §5, `opus-14-3-normalen.md` §4 |
| Paketkollision vom Rang 2 (H3a, H3b) | N (A\*), B | I | Σκ = 4 erzwungen, O ≤ 16 < 17 | `opus-14-3-normalen.md` §5 |
| H3a kollinear, jeder Fall i = 9 | C (C1), R10 | I+Z | 25 + κ_out ≤ 34 < 35 | `chatgpt-14-3-ueberschuss.md` §4 |
| H3a voll, i = 8 | C (C2) | I+Z | voller Fano-Umlauf, 8 + 6 < 17 | `chatgpt-14-3-ueberschuss.md` §5 |
| H3a, κ_out ≤ 9 (alte Teilfälle) | R10 | I+Z | 33, 34 < 35 | `opus-14-3-h3.md` §2.2 |
| H4 innen, h = 4 | C (Variante i = 8 ohne (C2), x_out = 15), Schlüsselzählung | I+Z | κ_out ≤ 8 bzw. 10, innere Schlüssel ≤ 8 bzw. 6, 17 ≤ 16 | `chatgpt-14-3-h4.md` §§2–3 |
| H4 innen, h = 5, 6 | K | I | 3h ≤ 14 | `chatgpt-14-3-h4.md` §4 |
| H4 außen, σ = 0, β = (7,8,8) | K-Labeltest, D (MG 7, Griesmer κ₀ ≤ 11) | I+Z, teils R | Kapazität ≥ 6 aktive gegen ≤ 4 | `chatgpt-14-3-h4.md` §§6–7 |
| H5, Binarität bei θ = 1 | K | I | – | `chatgpt-14-3-h5.md` §2 |
| H5 (0,1,1), θ = 1, billige Kollision | D, gemeinsamer Klassen- und K-Test | R | vollständige K-Masken | `chatgpt-14-3-h5.md` §4 |
| H5 (1,1,1), θ = 1, verschiedene Kollisionspunkte | K, D, Klassen- und K-Test | R | alle Farbreihenfolgen | `chatgpt-14-3-h5.md` §6 |

[H] Bei 14.3 sind die meisten entschiedenen Zweige seit A, B, C und K reine Instanzen oder Instanzen mit einer Bilanz von Hand. Register sind noch H2 (a) und H3b voll/billig (beide über das Kopplungsmodell, also U) und die H5-Teilfälle. Das ist der deutlichste Gewinn der neuen Werkzeuge: Die Kette 14.3 ist kürzer und allgemeiner als die Kette 13.3.

### 3.3 14.8 (und 14.7)

| Zweig | Werkzeuge | Art | Fallspezifisch | Fundstelle |
|---|---|---|---|---|
| 14.7 (R1a–c, R2) | F (Relationslift, Rang-2-Produktraumtest, F₄-Spezialisierung, alternierender Kern) | R | Paarpreis ≤ 24, Quotiententest h = 6 | `chatgpt-bueschel-r2.md` (gel. #2010) |
| 14.8, Rang zwei der H-Relation | F (universelle F₄-Spannrechnung) | R | 16 Hilfstupel | `chatgpt-14-8-bueschel.md` |
| D = 2 (sechs Tupel) | F (Syzygienpreis j(ℒ) ≤ 0, 1, 3) | I+Z | – | ebenda |
| (2,1,1), (2,1,2), (2,1,3) | F, Graphpaare, Fano-Label-Lift, Rohsyzygienraum K₁, Mehrreferenzlift | R | 24, 23, 22 Graphpaare | ebenda, `chatgpt-14-8-rest.md`, `chatgpt-14-8-bloecke.md` |
| (1,2,1), (1,2,2), (1,2,3) | F, Y-Bilanz, 18er-Ausgabelift, Punktkostentest | R | – | `chatgpt-14-8-u-zwei.md` |
| (2,2,4), (2,2,3) | F (Sättigungssatz h ≤ 8, Nullfarbensatz), Siebener-Lift, Y-Fehlerbild | R | – | `chatgpt-14-8-d-vier*.md` |
| (2,2,1), (2,2,2), h = 7, D₃, c = 4 | volle binäre Modelle | R | 1 312 Masken | `opus-14-8-siebener.md` |
| dim V_sat = 8 | binäre Normalform | R | 11 276 Y-Tafeln, 328 Masken | `opus-14-8-sat8.md` |
| D₂-Klassen h = 7; h = 6 (2,2,1); 9 von 12 Tafeln (2,2,2) | gemeinsame Ω-Auswahl, Punktpreis d_p ≤ h_p + u | R | Suche `search.hpp` | `opus-14-8-d2.md` |
| h = 6, (2,2,2), drei Resttafeln | U (gemeinsames μ, (K1), (K2)) | I+Z, Restsuche R | 11 Zeugen fallen an einem Punkt | `opus-14-8-kopplung.md` |

[H] 14.8 ist fast ganz fallspezifisch. Allgemein sind darin nur F (Büschel) und am Schluss U. Opus' Lean-Schätzung setzt 14.8 deshalb wie C₁₂ an (17–30 Sitzungen). Offen als Eingänge bleiben DV §2, §6.3, §8.2 und `codex-14-8-schluss.md` §2 (Helium #2073).

### 3.4 15.9 und 15.10

[Ü] Die 51 Zeilen aus `chatgpt-m15-theta.md` §6: 15.9 hat neun, 15.10 hat 42. Nach den Folgeberichten bleiben 37 offen.

| Zeilen | Werkzeuge | Art | Fallspezifisch | Fundstelle |
|---|---|---|---|---|
| (1,0,1), (1,1,0) bei k_H = 15 in beiden Profilen (vier Zeilen) | F (Polarrang drei, Rang-17-Hebel) | I+Z | Normalendecodierung Rang eins statt zwei | `chatgpt-m15-theta.md` §3 |
| R3l (sechs Zeilen 15.10, k_H = 14, d = D = 2) | F (Quadratkanal am Fano-Punkt) | I+Z | – | `chatgpt-m15-theta-zwei.md` |
| R3h (3,1,2), (3,2,1) bei 15.10 | F (torsionsfreier Frobeniusquotient) | I+Z, Register | reine Fehler, höchstens eine erste Syzygie | `chatgpt-m15-theta-drei.md` §§2–5 |
| R3e (zwei Zeilen 15.9, k_H = 14) | F (zusätzlicher Kubikquotient) | I+Z, Register | – | `chatgpt-m15-theta-drei.md` §6 |
| 15.9 (2,1,1) Qp, dim K₀ = 2 | E, Zweinormalenfilter | I für h = 7; R für h = 6 | 17 640 und 346 608 Formklassen | `chatgpt-m15-k0-zwei.md` |
| 15.9 (2,1,1) Qp, dim K₀ = 1, 24 von 54 Modellen | Z (Lemma P, Satz Z, (Q3)) | R | Tafel mit B\* = 27 | `fable-m15-q-merkmal.md` §2 |
| 15.10 Qp u = 3, 162 von 228 Modellen | Z | R | – | `fable-m15-q-merkmal.md` §3 |

[H] Bei 15.9/15.10 ist bisher keine ganze Zeile durch ein Werkzeug gefallen, das außerhalb von 15 entstanden ist. Die entschiedenen Zeilen fallen an Eigenschaften des Rahmens bei 15 (Polarrang, Kubikquotienten). Die Qp-Arbeit benutzt E und Z, beide heute an 15 formuliert.

---

## 4. Offene Zweige: welches Werkzeug am nächsten ist

**[H]** Zu jedem offenen Zweig nenne ich die Hängestelle nach der Fundstelle und das Werkzeug, das ihr am nächsten kommt. „Am nächsten“ heißt: Seine Voraussetzungen sind bis auf eine benannte Bedingung erfüllt. Die Einschätzung, ob die fehlende Bedingung erreichbar ist, ist **[V]**.

| Zweig | Rest nach Fundstelle [Ü] | Nächstes Werkzeug [H] | Was fehlt [H] |
|---|---|---|---|
| 14.3 H4 außen, σ = 0 | gleiche Paketpunkte: β = (6,7,10), (7,7,9) mit voller Vergleichsrelation; verschiedene: Masken im Register | C | C verlangt alle aktiven Ω in L. Gebraucht wird ein Abzug je aktivem Ω außerhalb L. Dazu D für die Mindestzahl aktiver Ω. |
| 14.3 H4 außen, σ ≠ 0 | h ≤ 6, Keilkoeffizientenrang ≤ 2, fünf β-Tripel bei verschiedenen Punkten; 2 108 binäre und 1 040 nichtbinäre Masken | K und U | K liefert nur den Innenteil. Die Fundstelle nennt als Hängestelle die Kopplung der Rang-14-Auswertung der äußeren reinen Generatoren bei h = 5, 6. Das ist ein Fall für U. |
| 14.3 H5 (0,1,1), θ = 1, volle Kollision | acht Masken, β = (10,6,8) | N (A\*), B, I | Direktheit: Σκ = 4 ist mit einer vollen Kollision nicht erzwungen. Ein Satz B mit Direktheitsdefekt wäre nah. Läuft als Auftrag `chatgpt-14-3-h5-theta-eins`. |
| 14.3 H5 (1,1,1), θ = 1, gleiche Kollisionspunkte | 1 468 Masken, P ist Kollisionspunkt und liegt auf der Zusatzebene | B (Hyperebenenform am Punkt P), C | Punktpreis an einem Punkt mit zwei Rollen. [V] Die Hyperebenenform von B an P könnte die Masken stark kürzen. |
| 14.3 H5, θ = 2, 3 | Register notwendiger Masken: (0,1,1), θ = 2: binär 54 180 (eine volle Vergleichs- oder reine Punktrelation nötig), nichtbinär 6 540 mit h ≤ 6; (1,1,1), θ = 2 bzw. 3: binär 41 635 bzw. 14 330, nichtbinär 508 bzw. 26 162 | K (h ≤ 6), D | Binarität bei θ ≥ 2 nicht erzwungen. K braucht eine Ebene für alle aktiven Ω. |
| 14.3 H6 (π′ = 1, 2) | Binarität und Kollisionsstruktur nicht übertragen; bei s = 1 gibt B selbst mit Direktheit nur O ≤ 16 = \|Ω\| | B′ mit Hyperebenenform, D | Direktheit und Injektivität sind nicht erzwungen. Bei s = 1 fehlt genau eine Dimension: min_c(u_c + s_c) ≤ 7 oder eine Hyperebene. |
| 14.3 H7 (κ₀) | κ₀ ≤ 11 bei β = w (Q3), Satz D: H = 0, 1, 2 ⇒ 11, 12, 14 | D | Für H = 2 bleibt κ₀ ≤ 14 an K5 und damit an einem Astra-Datensatz bei (14, 15). |
| 15.9/15.10 Qp, sieben Zeilen | 15.9 (2,1,1): dim K₀ = 1, 30 Modelle (249 Paare in 103 Klassen bei c = 4, 1 623 in 649 bei c = 3); 15.10 u = 2: drei Zeilen; u = 3: 66 Modelle; u = 4: nicht bearbeitet | Z (Satz R), E | Satz R und die Regenbogenbedingung schneiden nur gemeinsam (V-QPF). Bei u = 4 gelten Lemma P und Satz Z laut Fable unverändert. |
| 15.10 Qm (13 Zeilen), 15.9 Qm (zwei Zeilen) | ℓ₀ > 0: gemeinsame Y-Restriktion von K₁ fehlt | Z | Z braucht Reinheit ℓ₀ = 0. [V] Eine Fassung von Lemma P mit ℓ₀ > 0 wäre der nächste Schritt. |
| Q1c (je zwei Zeilen) | D = 1, u = 0; binärer Quadrikstift; Sättigung des größeren reinen Quotienten fehlt | F (Rang-17-Hebel) | Der Hebel greift bei D = u = 1, hier ist u = 0. |
| R3h, acht Zeilen (D = 3 gemischt, D = 4) | D = 3: gemeinsamer Zeilenrang 15, fünf bzw. 14 Relationenmodelle; D = 4, u = 4: 24 Modelle | F (torsionsfreier Quotient), U | Simultane Bestimmung der ℒ-Bilder im Komplement. |
| 15.3 mit θ ≥ 1 (16 Tupel) | keine Prosa. Lemma S gibt f₁ ≤ 1 direkt (T9) | N, B, K, D; C nur nach Umbau | Direktheit braucht Σκ = 6 (statt 4). C hängt an dim K = 2, bei 15 ist dim K ≥ 3. K und D tragen so, wie sie formuliert sind. |

[H] Alle Profile mit h\* ≤ 1 (14.8 schon geschlossen, 15.9 und 15.10 offen) wären durch X1 (V-h) auf einmal erledigt, falls λ = τ = 0 und e_tot ≤ 2l + σ₃ in der Klasse gelten. Kein einzelnes Werkzeug der Tafel kommt den offenen Zeilen von 15.9 und 15.10 so nahe wie X1. Seine fehlenden Bedingungen sind aber nach zwei Anläufen (V-VH, V-SE) unbelegt.

---

## 5. Gerüst für den F₂-Eintrag: R₂(⟨3,2,m⟩) = 5m für m = 12 bis 15

**[H]** Skizze, wie ein Beweis aus den Werkzeugen aufgebaut wäre, wenn man auf Allgemeinheit setzt. Jeder Schritt nennt, ob er heute allgemein vorliegt (a), fallweise vorliegt (f) oder fehlt (–). Obere Schranke 5m nach Hopcroft–Kerr (übernommen).

1. **Induktion.** Behauptet wird `Step m` für 12 ≤ m ≤ 15: Unter (IH_m) gibt es kein binäres Verfahren der Länge 5m − 1. Daraus mit `no_saving_upto_from_twelve (M := 15)` aus `paket-f2-induktion` alle vier Werte [Ü `opus-lean-sechzehner.md` Punkt 6]. (a)
2. **Rahmen.** R1, R2, R3, R7: k = 1, s = 0, g = 0 (S4). R6 und R8 filtern die DIM-Zeilen. (a, großteils Lean-E)
3. **Weiche.** S1: θ = 0 gibt eine straffe Basis (S3), θ ≥ 1 die Klasse aus T3. (a)
4. **Straffe Seite.** e_tot = 0: Satz G mit einer Typenliste für alle m. e_tot ≥ 1: P1–P3 geben sieben Profile, Lemma B und Dots Zweirelationentest schließen sie. (a bis auf die drei Lemma-B-Suchen, die je m laufen, f)
5. **Klasse θ ≥ 1 mit h\* ≤ 1** (C₁₂; 14.7, 14.8; 15.9, 15.10). Allgemein über X1: R1–R5, dann λ = τ = 0 und die Defektbedingung. (–, vermutet) Heute fallweise über F, E, Z und U. (f, bei 15 offen)
6. **Klasse θ ≥ 1 mit h\* ≥ 2** (13.3, 14.3, 15.3). T1/T2 geben die Tupelliste. Je Tupel:
   - K: Binarität von ℰ bei θ = 1 und h ≤ ⌊m/3⌋, falls alle aktiven Ω in einer Ebene liegen; (a, param.)
   - N: Σu ≥ 6a; Direktheit, wenn Σκ = 2m − 25 + θ erreicht ist; (a)
   - B mit I: \|Ω\| ≤ O ≤ 2 min_c(u_c + s_c), mit Hyperebenen weniger; (a)
   - C an der Paketgeraden: κ_out ≤ i; (f, an dim K = 2 gebunden)
   - D mit Griesmer: κ₀-Schranke und Mindestzahl aktiver Ω; (a, Dimension param.)
   - R10 mit Hopcroft–Kerr für die Zweierblöcke; (a, HK als benannte Hypothese)
   - Restregister, wo keine dieser Bedingungen greift. (f; bei 14.3 H4 außen, H5, H6 und bei 15.3 offen)
7. **Eingänge außerhalb der Induktion.** Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31 und ⟨2,2,10⟩ ≥ 35 über F₂, R₂(9) ≥ 45 (B-045 über jeden Körper), R₂(1) = 6, R₂(2) = 11.

[H] In diesem Gerüst ist Schritt 5 der einzige Ort, an dem heute für 15 nichts Allgemeines bereitsteht. Schritt 6 ist bei 14 weitgehend allgemein, bei 13 allgemein möglich, aber heute als Register geführt, und bei 15 ungeschrieben.

---

## 6. Hebelliste

**[V]** Alle Einschätzungen dieses Abschnitts sind vermutet, auch die Ordnung. Lean-Sitzungen stammen, wo genannt, aus `lean-machbarkeit/opus-lean-sechzehner.md` [Ü], sonst sind es meine Schätzungen in derselben Einheit (500 bis 900 Lean-Zeilen). „Prosa“ meint den Aufwand für die Herleitung. Geordnet nach dem Verhältnis von Nutzen zu Aufwand, das Risiko steht daneben.

| Rang | Hebel | Nutzen: welche Zweige, welche m | Prosa | Lean | Risiko |
|---:|---|---|---|---|---|
| 1 | **H1 Ebenensatz K in m-Form.** Ein Satz: alle aktiven Ω in einer binären Ebene ⇒ A ⊗ M_f = U, 3h ≤ m; dazu die Binaritätsfolgerung bei θ = 1 mit k_H als Parameter. | 14.3 H4 innen und H5-Binarität schon heute; 15.3 Binarität bei θ = 1; 13.3 π′ = 4 („Paketgerade verlassen“) als Instanz; zwei bis drei m | klein: Umschrift vorhandener Herleitungen | 1–3 | gering; der Beweis enthält m nur über dim U ≤ dim X |
| 2 | **H2 Satz D mit Dimensionsparameter.** Satz D als Lemma über den gruppennulligen Code (frei in m), dazu dim C ≥ κ₀ − (β + H − m) und Griesmer. | 14.3 H4 außen (Mindestzahl aktiver Ω), H5, H7; 15.3 κ₀-Zeilen; [V] 13.3 π′ = 1, 2 als Ersatz für Teile der κ₀-Tafeln | klein: Satz D ist schon m-frei, nur die Dimension ist auszuschreiben | 2–4: endliche Fano-Tafel bis n = 8 wie G-3, Griesmer liegt in `paket-a12` | gering; die Tafel ist endlich und frei von m |
| 3 | **H3 Lemma B ohne Suche.** Handschluss „(B2) verhindert die sechs Defektpunkte aus (B3)“ statt der Suchen B(13), B(14), B(15). | straffe Seite bei 13, 14, 15 auf einmal; ersetzt B(15) mit 2,0·10⁸ T-Belegungen, das an der Grenze eines Actions-Jobs liegt | klein bis mittel: der Zählerstand „kein Knoten erreicht (B3)“ ist der Hinweis | einheitlich 2–4 statt fallweise 5–11 (D-4) | mittel; der Handschluss kann an einem Profil scheitern |
| 4 | **H4 Satz B mit Direktheitsdefekt.** Unter Σ_c u_c = 6a + δ eine Schranke O ≤ 2 min_c(u_c + s_c) + c·δ mit kleinem c, oder Direktheit eines Teils der Hüllen. | 14.3 H5 (0,1,1) voll, H4 außen (Σκ = 5 statt 4), H6 bei s = 1; 15.3 (Σκ = 6 nicht erzwungen); drei Zweige bei 14, Teile von 15 | mittel; ob die Form stimmt, ist offen. Opus fand 279 Erweiterungen des Achtermodells, die B halten (`opus-14-3-normalen.md` §11), das ist kein Beleg | 2–4 über θ-3 hinaus | mittel |
| 5 | **H5 Satz Z m-frei und ohne Reinheit.** Satz Z als „P = (span C_Ω)^⊥, Formen ⊥ P werten in U_r aus“, dazu eine Fassung von Lemma P mit ℓ₀ > 0. | 15.9/15.10 Qm (15 Zeilen) und Qp (sieben Zeilen); bei 14.8 als Kontrolle | mittel | 2–3 (θ-5) | mittel; ℓ₀ > 0 ist der Ort, an dem Dot die Kopplung vermisst |
| 6 | **H6 U_r-Kopplung als Satz.** Ein Lemma: Jede lokale Ausgabebedingung an einem Punkt muss mit demselben U_r = ker C_Ω verträglich sein; (K1), (K2) und Formel (Z) als Instanzen. | 14.3 H4 außen σ ≠ 0 (Hängestelle „Rang-14-Auswertung koppeln“); 15.x R3h und Qp; zurückwirkend kürzer 14.3 H2 (a) und 14.8 Resttafeln | mittel | 2–4 | mittel; als Filter sicher, als Ausschluss unbekannt |
| 7 | **H7 Satz C ohne „alle aktiven Ω in L“ und für dim K ≥ 3.** Abzug je aktivem Ω außerhalb L; Ersatz des äußeren K-Lemmas für K = F₂^k. | 14.3 H4 außen (beide σ-Zweige); 15.3 π′ = 4 und analoge Zeilen | mittel bis groß: das äußere K-Lemma benutzt genau drei Nichtnullvektoren | 3–5 | hoch |
| 8 | **H8 Ein-Normalen-Lemma für m = 3n allgemein und für u ≥ 3.** | 15.10 Qp mit u = 3, 4; jede künftige Lage mit k_H = m = 3n | klein für die Umschrift, mittel für u = 4 | 2–4 (θ-4) | gering, Nutzen eng |
| 9 | **H9 (V-h) vollständig.** λ = 0, τ = 0 und e_tot ≤ 2l + σ₃ in der Klasse k = 1, θ ≥ 1. | alle Profile mit h\* ≤ 1: C₁₂, 14.7, 14.8, 15.9, 15.10, also alle 37 offenen Zeilen bei 15 auf einmal; m = 12, 14, 15 | groß; zwei Anläufe gescheitert (V-VH, V-SE). Wiedereinstieg laut dort: Schranke für n − n₀ in der Klasse oder V1′ Gruppe für Gruppe | 7–15 (θ-6 und θ-7); spart netto 45–85 | hoch |
| 10 | **H10 Einheitlicher x.3-Satz.** 13.3, 14.3, 15.3 mit θ ≥ 1 aus N, B, K, C, D und R10, ohne Profilregister. Im Wesentlichen H1, H2, H4 und H7 zusammen. | drei Profile, drei m; macht 70 und 75 planbar | groß | 5–15 (θ-8); spart netto 30–70 | hoch, aber zerlegbar in H1, H2, H4, H7 |
| 11 | **H11 Hopcroft–Kerr für ⟨2,2,n⟩ über F₂ in Lean** statt als benannte Hypothese. | entfernt einen Literatureingang aus 13.3 und 14.3 H3a | Literatur vorhanden | unbekannt, nicht geschätzt | mittel |

**Begründung der Ordnung [V].**
- H1 und H2 kosten fast nur Umschrift. Beide Werkzeuge sind in ihrem Kern schon frei von m, nur ihre Folgerungen sind mit den Zahlen von 14 geschrieben. Sie treffen sofort die offenen Zweige bei 14 und das ungeschriebene 15.3.
- H3 schließt nichts Neues, spart aber den teuersten Lean-Schritt der straffen Seite und macht drei m einheitlich.
- H4, H5 und H6 sind echte Verallgemeinerungen mit offener Form. Jede trifft mehrere offene Zweige. Ihre Prosa kann scheitern.
- H7 ist nötig, damit C bei 15 überhaupt anwendbar wird, aber das äußere K-Lemma ist genau auf dim K = 2 zugeschnitten.
- H9 und H10 haben den größten absoluten Nutzen und ordnen sich nur wegen Aufwand und Risiko hinten ein. Nach `opus-lean-sechzehner.md` sind sie die beiden größten Lean-Hebel. H10 lässt sich über H1, H2, H4 und H7 schrittweise anlegen. H9 hat keinen solchen Zwischenweg.
- Ein Hinweis zur Reihenfolge, auch vermutet: H1 und H2 zuerst, weil H4 und H10 auf ihnen aufbauen und weil sie den neuen Auftrag zu 14.3 H5 und einen künftigen 15.3-Auftrag sofort entlasten.
