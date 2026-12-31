Außerhalb der Stufen, ungeprüft, kein Status.

# 14.8: Die Fälle b = j(U) im Register von Dots Reparatur

Auftrag: `opus-f2-14-8-b-gleich-j` (`erkundung/char2-allgemein/auftrag-opus-f2-14-8-b-gleich-j.md`). Lesestand: `main` bei `05f374c`. Prüferordner: `opus-f2-14-8-b-gleich-j/`. Alle Pfade liegen unter `erkundung/char2-allgemein/`, wenn nichts anderes dasteht.

Abkürzungen: LÜ = `chatgpt-f2-14-8-luecke.md` mit Ordner `chatgpt-f2-14-8-luecke/`; OGL = `opus-gegenlesung-14-8-luecke.md`; OGS = `opus-gegenlesung-eingaenge-siebzig.md`; DV = `chatgpt-14-8-d-vier.md`; DVR = `chatgpt-14-8-d-vier-rest.md`.

Kennzeichnung: **[H]** hergeleitet, Schritt für Schritt selbst nachvollzogen; **[N]** nachgerechnet, durch den Lauf im Prüferordner; **[Ü]** übernommen, mit Quelle; **[V]** vermutet.

| Satz | Voraussetzungen | Geltungsbereich | Belegart | offene Teile |
|---|---|---|---|---|
| S1: Normalform (32): W_G = L_G·T + P_G·k | u = 3, h = 7, dim V_sat = 7, r_Y = 1, b = j(U) = 1; LÜ §1.1 und §3.1 bis T_i − l_{G,i}T ∈ K₁^Ω | (2,2,3) | [H], Eingänge [Ü] | Gegenlesung |
| S2: Normalform (42): W_G = P_G·k₁ + Q_G·k₂ | u = 4, h = 7, dim V_sat = 7, b = j(U) = 2; LÜ §1.1, §3.1 (j(U) = 2), OGL (b1) | (2,2,4) | [H], Eingänge [Ü] | Gegenlesung |
| S3: Modus 42 im LÜ-Register: D₃ (alle drei Normalformen) und D₂ mit verschiedenen Außenpunkten (diff22, diff23) sind leer; D₂ mit gleichem Außenpunkt (same) hat 27 648 Überlebende des Schlüsseltests | S2; D₃-Normalformen DVR §3.1 [Ü], D₂-Normalformen DV §6.3 [Ü] | (2,2,4), h = 7, dim V_sat = 7 | [N] | keine im Register |
| S4: Modus 32 im LÜ-Register: D₃ leer; same 26 496, diff22 960, diff23 2048 Überlebende des Schlüsseltests | S1; dieselben Normalformen | (2,2,3), h = 7, dim V_sat = 7, r_Y = 1 | [N] | keine im Register |
| S5: Die Überlebenden fallen alle und nur an der b-Untergrenze, wenn man sie fälschlich auf b ≤ j(U) − 1 setzt | S3, S4 | beide Modi | [N] (Gegenprobe `strict-b`) | – |
| S6: Die Vermutung aus OGL Teil 2 Punkt 2 trifft in dieser Form nicht zu: Das LÜ-Register (`fullgen`/`full`/`key`) schließt die Fälle b = j(U) nicht aus | S3–S5 | – | [H] aus [N] | – |
| S7: Entbehrlich werden nur DV §6.1 (D₃ bei u = 4), der Teil „verschiedene Außenpunkte“ von DV §7.2, die D₃-Zeilen von DVR §6.1 und DVR §5.1 als Herleitung von (4) bei b = 1. Weiter nötig bleiben DV §§6.2, 7.1–7.3 für den gleichen Außenpunkt und DVR §§5.2–7 für die drei D₂-Modelle | S3, S4; die Ketten von DV und DVR selbst | h = 7, dim V_sat = 7 | [H] | Gegenlesung von DV §§6.2–7.3 und DVR §§5.2–7 bleibt nötig |
| S8: Kein Gegenmodell. Die Überlebenden sind Tafeln eines gelockerten notwendigen Tests, keine Verfahren | S3, S4 | – | [H], [N] (`witness.py`) | – |
| Hängestelle | – | – | – | Punktpreis (DV (8)) bzw. Farbauswahl (DVR §7) ins Register holen, §5 |

**Kurzfassung.** Beide Normalformen lassen sich ohne die alten Lücken herleiten (§1). Rechnet man sie mit Dots Programmen durch (§2), fallen nur D₃ und, bei u = 4, die D₂-Modelle mit verschiedenen Außenpunkten. Bei gleichem Außenpunkt (beide Modi) und bei verschiedenen Außenpunkten (Modus 32) bestehen Tafeln den Zielspann- und den Schlüsseltest. In LÜ fielen die entsprechenden Räume allein an der b-Untergrenze (OGL G-B). Bei b = j(U) ist diese Untergrenze genau die erlaubte Gleichheit, also kein Widerspruch (§3). Die alten Berichte schließen ihre Überlebenden erst mit dem Punktpreis aus, der die Ausgabeseite und die wirklichen 23 Graphpaare benutzt. Das Register kennt diese Information nicht. DV §§6.1–7.3 und DVR §§5.2–7 können deshalb nicht als Ganzes entfallen.

---

## 0. Eingänge

**[Ü]** wie in LÜ §0 und OGL, insbesondere:

- LÜ §1.1 mit OGL (b1): P₁K₀ ⊂ K₁^Ω und dim K₁^Ω ≤ j(U) + b. Dabei ist K₁^Ω := {T ∈ K₁ : T_Y = 0} (OGS §1.1). Bei u = 4 gilt W(V) ⊂ P₁K₁^Ω (OGL (b1), Schritte 1–3).
- LÜ §3.1 bis zur Zerlegung T_i − l_{G,i}T mit Y-Teil null (OGL (e), „(31)“). Diese Herleitung benutzt b nicht.
- LÜ §3.1, j(U) = 2 bei u = 4, h = 7, dim V_sat = 7 (OGL (e)). Dort ist P6 als Eingang geführt: die Identifikation normierter und roher Syzygien.
- j(U) ≤ 1 bei u = 3 (D §3.3, über DV §1.1).
- U_r = K ∩ F₂^Ω: Elemente von K₀ liegen ganz auf Ω (DV §1.1, Definition).
- H(ω) hat Dimension fünf und enthält keinen Operator vom Rang ≤ 2 (LÜ §3.2, OGL (e)).
- Die Modelle: D₂-Normalformen DV §6.3 (AGL gegengelesen), die sieben D₂-Resttafeln (LÜ `normalcheck.py`), D₃-Normalformen DVR §3.1 (nur Eingang, OGL Schlusszeile).
- Programme: `fullgen.py`, `full.cpp`, `key.cpp`, `refine.py` und Hilfsmodule aus `chatgpt-f2-14-8-luecke/`, von OGL gegengelesen. Ich benutze Kopien mit den Abweichungen aus §2.1.

**Gelesen:** `CLAUDE.md`; Auftrag; LÜ ganz; OGL ganz; DV §§0–7; DVR §§5–7; OGS §1.1 und Tafel; `erkundung/weg-siebzig.md` §3 (Ausschnitt). Quelltexte in `chatgpt-f2-14-8-luecke/`: `fullgen.py`, `full.cpp`, `key.cpp`, `base.hpp`, `refine.py`, `mu.py`, `field.py`, `witness.py`, `run.sh`; `chatgpt-14-8-d-vier/h7/point.cpp` zur Abgrenzung. `versuche/`: die Einträge zu 14.8 (V-VH148*). `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.

## 1. Normalformen

### 1.1 Gleichheitslemma

**[H] Lemma A.** Ist b = j(U), so gilt K₁^Ω = P₁K₀.

*Beweis.* Für eine Basis k₁, …, k_b von K₀ sind die 2b Elemente z₀k_i, z₁k_i unabhängig, denn sie haben getrennte Koeffizienten. Also dim P₁K₀ = 2b. Nach den Eingängen gilt P₁K₀ ⊂ K₁^Ω und dim K₁^Ω ≤ j(U) + b = 2b. ∎

Das steht schon in OGS §1.1 („Was sich retten lässt“). Ich habe es nachvollzogen.

### 1.2 Modus 32: u = 3, b = j(U) = 1, h = 7, dim V_sat = 7, r_Y = 1

**[H]** Schreibe W_G = z₀T₀ + z₁T₁ mit T_i ∈ K₁. LÜ §3.1 liefert für r_Y = 1 eine feste Richtung d ≠ 0 und ein festes T ∈ K₁ mit T_Y = κd am Zusatzblock und null auf den reinen Paaren. Ferner gilt T_i − l_{G,i}T ∈ K₁^Ω, mit binären Skalaren l_{G,i} (Eingang, §0). Nach Lemma A ist K₁^Ω = P₁k für den Erzeuger k von K₀. Also T_i = l_{G,i}T + m_{G,i}(z)k mit binären Linearformen m_{G,i}, und

```
(32)  W_G = L_G(z)·T(z) + P_G(z)·k,    L_G = l_{G,0}z₀ + l_{G,1}z₁,  P_G = z₀m_{G,0} + z₁m_{G,1} ∈ P₂.
```

Das ist DVRs (4). Hergeleitet ist es hier nur aus Lemma A und dem b-freien Teil von LÜ §3.1; DVR §5.1 wird nicht gebraucht.

- *Eindeutigkeit.* L_G ist durch den Y-Teil bestimmt, weil T_Y ≠ 0 und k_Y = 0. Bei festem T ist dann P_G·k = W_G − L_G T bestimmt, also P_G, weil k ≠ 0. G ↦ (L_G, P_G) ist binär linear.
- *Freiheit.* T′ ∈ K₁ hat genau dann denselben Y-Teil wie T, wenn T′ − T ∈ K₁^Ω = P₁k, also T′ = T + ℓk mit binärem ℓ ∈ P₁. Dann wird P_G zu P_G + ℓL_G. Das ist die Normierung von Modus 41.
- *Lokale Werte.* An einer Ω-Stelle mit Rang-zwei-A_t: T_t ist einer der acht lokalen Werte mit ℓ_t·T_t = 0 (LÜ §1.1, OGL G-D). k_t ∈ ⟨N_t⟩, denn a₀·k_t = a₁·k_t = 0.
- *Minoren bei ω.* T(v) und k sind an jedem v mit κ(v) ≠ 0 unabhängig, insbesondere generisch und bei ω (T_Y = κd, k_Y = 0). Also ist W_G(ω) = 0 genau dann, wenn L_G(ω) = P_G(ω) = 0. Weil H(ω) keinen Operator vom Rang ≤ 2 enthält, muss det(L, P) auf den Rang-eins-Spalten bei ω für jedes nötige Paar ungleich null sein: bei D₂ das eine Paar, bei D₃ alle drei. Das prüft `ok()` in `fullgen.py`.
- *Schlüssel.* (T mod ⟨dz₀, dz₁⟩, k) an jeder Ω-Stelle. Jede Schlüsselkoordinate ist ein Funktional, das auf dem Y-Teil verschwindet; ihre Spalten liegen in U_r (wie Modus 31, OGL (f)). dim Z ≤ u = 3.
- *Lokale Schranken.* sichtbares b ≤ 1, sichtbares j ≤ j(U) ≤ 1, Normalenverbot (DV §3.1).

**[H] Die übrigen Lagen bei u = 3, b = 1.** r_Y = 0: W(V) ⊂ P₁K₁^Ω = P₂k hat generischen Auswertungsrang ≤ 1 < h − 5 = 2. r_Y = 2: DVR §4 [Ü], unabhängig von K₁ (OGS A17). Sättigung acht bei b = 1: DV §3.2–3.3, wo die Inklusion nach Lemma A gilt (OGL (b2), P1). Diese drei Stellen gehören nicht zum Auftrag; ich nenne sie nur, damit klar ist, dass Modus 32 der einzige Fall bei h = 7, dim V_sat = 7 ist.

### 1.3 Modus 42: u = 4, b = j(U) = 2, h = 7, dim V_sat = 7

**[H]** Nach LÜ §3.1 ist j(U) = 2 [Ü]; b < 2 ist LÜ (Modi 40, 41). Bei b = 2 gilt nach Lemma A K₁^Ω = P₁K₀. Bei u = 4 gilt W(V) ⊂ P₁K₁^Ω (§0). Also W_G ∈ P₁·P₁K₀ = P₂ ⊗ K₀. Mit einer binären Basis k₁, k₂ von K₀:

```
(42)  W_G = P_G(z)·k₁ + Q_G(z)·k₂,    P_G, Q_G ∈ P₂, binär linear in G.
```

Das ist DVs Ansatz in §7.1. Hergeleitet ist er hier ohne DV §4, das auf der Lücke A2 stand.

- *Eindeutigkeit.* k₁, k₂ sind binär unabhängig, also auch über jeder Körpererweiterung. Daher sind P_G, Q_G eindeutig.
- *Freiheit.* Basiswechsel von K₀: GL₂(F₂) wirkt auf (P, Q). `fullgen.py` behält je Bahn den lexikographisch kleinsten Vertreter auf den Rang-eins-Spalten. Die Menge der Ω-Zeilen ist unter diesem Wechsel invariant, denn k₁, k₂ laufen beide über {0, N}.
- *Lokale Werte.* k_{i,t} = χ_{i,t}N_t auf Ω. Auf Y ist k_i = 0 (U_r, §0), und W_{G,Y} = 0 (alle Y reine Graphpaare, DV §1.2 [Ü]).
- *Minoren bei ω.* W_G(ω) = 0 genau dann, wenn P_G(ω) = Q_G(ω) = 0. Mit H(ω) wie oben: det(P, Q) ≠ 0 bei ω auf den nötigen Paaren der Rang-eins-Spalten.
- *Schlüssel.* (k₁,t, k₂,t), sechs Bits. Die Spalten liegen in U_r. dim Z ≤ u = 4.
- *Lokale Schranken.* sichtbares b ≤ 2, sichtbares j ≤ 2, Normalenverbot.

**[H] Zweiter Kanal sichtbar.** In beiden Modi ist k ≠ 0 bzw. k₂ ≠ 0 ein Element von U_r³, also an einer Ω-Stelle nichtnull. Die Bedingung „mindestens ein Schlüssel mit sichtbarem zweitem Kanal“ in `key.cpp` (`k>>6`) bleibt daher richtig.

## 2. Rechnung

### 2.1 Abweichungen der Kopien von Dots Programmen

Dots Programme bleiben unverändert. Im Ordner `opus-f2-14-8-b-gleich-j/` liegen Kopien. `mu.py`, `field.py`, `sat8.py` und `phi.py` sind wörtlich kopiert; die beiden letzten braucht `fullgen.py` nur für `models()` und `solve_cols`/`ker`. Die Abweichungen:

- **`fullgen.py`**
  - Neue Modi 32 und 42. Breiten: erster Kanal `lw` Bits (2 linear, 3 quadratisch), zweiter Kanal `hw` Bits.
  - Modus 32 nimmt die Signaturen (p, d, b, L) von Modus 31 (Zusatzblock, innere GL₂-Normierung von L) und den zweiten Kanal von Modus 41 (P quadratisch, k ∈ {0, N}, Normierung P ~ P + ℓL).
  - Modus 42: beide Kanäle quadratisch, k₁, k₂ ∈ {0, N}; GL₂(F₂)-Normierung wie in §1.3; kein Zusatzblock.
  - Codes `l | m<<lw`, Komplement im Raum der Breite `lw+hw`, Kanalwerte mit `pm2` für quadratische Kanäle.
  - Voreinstellung der Modi jetzt 32 und 42. Für 31, 40, 41 ist der Code bitgleich wirksam (Regression §2.3).
- **`base.hpp`, `full.cpp`:** Felder für bis zu 16 Komplementwerte statt 8 (`array<V,16>`, `assert(k<=16)`). Nötig, weil Modus 42 auf D₂ einen Komplementraum der Dimension 6 − 2 = 4 hat.
- **`key.cpp`:**
  - Schranken je Modus: b ≤ 0, 0, 1, 1, 2 und j ≤ 1, 2, 2, 1, 2 für die Modi 31, 40, 41, 32, 42; u = 3 für 31 und 32, sonst 4.
  - Neuer Schalter `strict-b` (Gegenprobe): b ≤ j(U) − 1 in den Modi 32 und 42.
  - Die Schalter `no-b`, `no-j`, `no-n` schalten je eine lokale Bedingung ab; `run.sh` benutzt sie nicht. Dots Mutante `weak-b` ist jetzt auf Modus 32 gestellt und wird ebenfalls nicht benutzt.
- **`refine.py`:** Kanaltrennung über `lw`; der h-Test benutzt fünf Koeffizienten (Determinanten vom Grad 4 in Modus 42); Y-Reduktion des Schlüssels auch in Modus 32.
- **`witness.py`:** aus Dots `witness.py`; Tafel und Schlüsselraum werden aus der ersten PASS-Zeile jedes Modus in `key.out` gelesen.

### 2.2 Ergebnisse [N]

`fullgen.py 32 42`: 258 projizierte Karten (Metadaten ebenso 258).

| Modell | Modus 32: Karten / Ergänzungsprüfungen / volle Treffer | Modus 42: Karten / Ergänzungsprüfungen / volle Treffer |
|---|---:|---:|
| same | 78 / 163 577 856 / 26 496 | 21 / 1 409 286 144 / 27 648 |
| diff22 | 39 / 20 447 232 / 1984 | 9 / 150 994 944 / 0 |
| diff23 | 39 / 40 894 464 / 5120 | 9 / 301 989 888 / 0 |
| D3-3 | 15 / 30 720 / 0 | 6 / 196 608 / 0 |
| D3-2-3 | 15 / 30 720 / 0 | 6 / 0 / 0 |
| D3-2-7 | 15 / 30 720 / 0 | 6 / 0 / 0 |

Bei D3-2-3 und D3-2-7 in Modus 42 hat keine Karte genug Zeilen für den Zielrang; `full` überspringt sie vor der Ergänzung. `refine.py`: alle 61 248 Treffer bestehen auch den Spezialfarb- und h-Test (dort nur Diagnose, wie in LÜ).

Schlüsselsuche `key` auf allen 61 248 Treffern:

| Modell / Modus | Tafeln | Überlebende | Suchzustände |
|---|---:|---:|---:|
| same 32 | 26 496 | 26 496 | 145 864 |
| diff22 32 | 1984 | 960 | 32 672 |
| diff23 32 | 5120 | 2048 | 193 920 |
| same 42 | 27 648 | 27 648 | 138 240 |

### 2.3 Gegenproben [N]

- **Regression.** Die angepassten Programme, mit den Modi 31, 40, 41 aufgerufen, geben `fullgen`, `full0`, `full1`, `refine` und `key` aus Dots Referenzen zeichengleich wieder. `run.sh` vergleicht direkt mit `chatgpt-f2-14-8-luecke/ref/`. Die Kopien verändern Dots Rechnung also nicht.
- **Absichtlich verfälschte Bedingung `strict-b`.** Man verlangt in den Modi 32 und 42 sichtbares b ≤ j(U) − 1, also die Schranke eines Falls b < j(U). Dann überlebt keine Tafel. In der Statistik scheitern genau 26 496, 960, 2048 und 27 648 Räume an b, keiner an j oder am Normalenverbot. Der Test unterscheidet also die beiden Fallannahmen, und die Überlebenden aus §2.2 hängen allein an b.
- **Unabhängiger wörtlicher Lift (`witness.py`).** Für die erste überlebende Tafel jedes Modus baut das Programm die affinen Lösungsräume aus einer wörtlichen Gleichungsmatrix neu auf, ohne den C++-Lift. Es findet alle 42 Ziele im Produktspann (Rang 115), 19 aktive Ω-Zeilentypen, Schlüsseldimension 3 bzw. 4 und sichtbares b = 1 bzw. 2. Die Überlebenden sind also kein Rechenfehler von `full`/`key`.

### 2.4 Abgleich mit den alten Registern [Ü], qualitativ

DV §7.2: verschiedene Außenpunkte ohne Treffer, gleicher Außenpunkt mit 108 Tafeln nach dem Produktspanntest. DVR §6.1: D₃ ohne Treffer, D₂ mit 4992, 704 und 1280 Tafeln im universellen Spann. Das Muster stimmt mit §2.2 überein: In beiden Registern fallen dieselben Modelle, und dieselben bleiben stehen. Die Zahlen sind nicht vergleichbar, weil die Register verschieden normieren (DV: P, Q auf allen sieben Erzeugern, RHS nach (7) null; hier: Kanalwerte nur auf den Rang-eins-Spalten, alle RHS, alle Komplementwerte). Eine Zuordnung der Tafeln habe ich nicht gerechnet.

## 3. Warum das Register hier nicht trennt

**[H]** In LÜ fallen alle 4224 Schlüsselräume mit Zielspann an der sichtbaren b-Untergrenze (OGL G-B). Diese Untergrenze ist ein Widerspruch zu b = 0 bzw. b = 1, also zu b < j(U). Bei b = j(U) ist sie die Fallannahme selbst. Die beiden übrigen lokalen Bedingungen (j und Normalenverbot) haben schon in LÜ nichts entschieden.

Das Register prüft im Kern: Liegen die 42 Ziele im Spann der Produkte, die zu einem Schlüsselraum Z mit dim Z ≤ u passen, modulo W₀? W₀ enthält dabei *alle* reinen Y-Produkte. Die alten Berichte brauchten darüber hinaus zwei Dinge, die nur über die Ausgabeseite zugänglich sind:

1. DV §7.3 (8): Im Punktquotienten nach den reinen Pfaden der anderen Fano-Punkte gilt dim span(v_{p,t}, k_t) ≤ h_p + 4. Dabei ist h_p die Zahl der *wirklichen* Graphpaare am Punkt p, und Σ h_p = 23. Dieser Preis tötet alle 108 Tafeln am Punkt 7.
2. DVR §7: derselbe Punktpreis und die Farbauswahl der wirklichen Paarräume. Sie töten die letzten acht Vertreter.

Beides benutzt C_Ω vom Rang 19, die 19er-Retraktion s und die Verteilung der wirklichen 23 Paare auf die Punkte. Der Produktspanntest ersetzt die wirklichen Y-Produkte durch ihre volle Hülle. Er kann deshalb keinen Preis je Punkt messen.

**[H] Folgerung (S6, S7).**

- Die Vermutung „fallen beide in `fullgen`/`full`/`key`“ (OGL Teil 2 Punkt 2) trifft nach §2.2 nicht zu.
- Entbehrlich werden, relativ zu den Eingängen aus §0:
  - DV §6.1 (D₃ bei u = 4): ersetzt durch Modus 42 auf den drei D₃-Normalformen. Das tauscht DV §3.1 und die Normalität der Ω-Fehler gegen DVR §3.1. DVR §3.1 ist ohnehin Eingang von LÜ.
  - der Teil „verschiedene Außenpunkte“ von DV §7.2;
  - die D₃-Zeilen der Tafel in DVR §6.1;
  - DVR §5.1 als Herleitung von (4) bei b = 1: ersetzt durch §1.2 (Lemma A).
- Weiter nötig:
  - Für (2,2,4) bei gleichem Außenpunkt: DV §6.2 (vier sichtbare Koordinaten spannen U_r; §7.3 benutzt das), §7.1–7.2 (das Register der 108 Tafeln) und §7.3 (19er-Lift und Punktpreis).
  - Für (2,2,3) auf allen drei D₂-Modellen: DVR §§5.2–7.
- Meine Überlebenden habe ich nicht auf die Tafeln von DV oder DVR abgebildet. Ich behaupte also nicht, dass DV §7.3 oder DVR §7 sie abdecken. Die alten Ketten stehen auf ihren eigenen Registern, und diese sind weiterhin ungelesen (DV §§6.1–7.3) bzw. nur als Gang gelesen (DVR §§5.2–7).

## 4. Gegenmodell?

**[H]** Nein. Eine überlebende Tafel ist ein Modell eines *notwendigen* gelockerten Tests:
- Die Y-Produkte sind durch ihre volle reine Hülle ersetzt. Es gibt keine Auswahl von 23 Graphpaaren (u = 4) bzw. 23 Paaren und einem Zusatzblock (u = 3).
- Die Ω-Stellen sind durch die Hülle aller zum Schlüsselraum passenden Kandidaten ersetzt. Gefunden sind 19 aktive Zeilentypen, nicht 23 bzw. 22 Stellen.
- Es gibt keine Ausgabematrix C mit Rang 19 auf Ω und keine 69er-Faktorliste.

Die Voraussetzungen von 14.8, an denen ein Gegenmodell zu prüfen wäre, sind damit gar nicht erst berührt. `witness.py` bestätigt nur den gelockerten Test. Ein Gegenmodell zu 14.8 melde ich nicht.

## 5. Hängestelle und Ansätze

1. **Ansatz 1: Modi 32 und 42 im unveränderten Register** (§2). Ergebnis: Teilerfolg (D₃; bei u = 4 auch diff22, diff23). Gleicher Außenpunkt und, bei u = 3, alle D₂-Modelle bleiben stehen.
2. **Ansatz 2: Diagnose der trennenden Bedingung** (`strict-b`, §2.3). Ergebnis: Das Register trennt nur über die b-Untergrenze. Bei b = j(U) gibt es im Register nichts, was die Überlebenden ausschließen könnte, ohne neue Information einzuführen.
3. **Ansatz 3 (nicht ausgeführt):** einen Punktpreis nach DV (8) als neue Stufe hinter `key` bauen. Dazu müssten die 19er-Retraktion, die Pfadabbildung je Fano-Punkt und die Budgets h_p ≤ dim B_p, Σ h_p = 23 ins Register geholt und (8) selbst hergeleitet werden. Das ist kein Nachrechnen mit dem LÜ-Register mehr, sondern ein neuer Programmtyp mit eigener Herleitung. Er gehört deshalb in einen eigenen Auftrag. Ich höre hier auf.

**Hängestelle (benannt, abgelegt unter `versuche/V-BJ148-opus-f2-14-8-b-gleich-j.md`).** Bei b = j(U) liefert die sichtbare K₀-Untergrenze keinen Widerspruch mehr. Der Produktspann- und Schlüsseltest des LÜ-Registers lässt dann bei gleichem Außenpunkt (beide Modi) und auf allen D₂-Modellen (u = 3) Tafeln stehen. Was sie trennt, ist der Punktpreis der Y-Pfade (DV (8), DVR §7), also Ausgabe- und Paarinformation, die das Register nicht trägt.

**[V]** Ein Punktpreis als zusätzliche Stufe hinter `key` würde die Überlebenden beider Modi ausschließen. Dann hinge h = 7 an einem Programmtyp „Register + Punktpreis“. Grund für die Vermutung: In DV und DVR fallen die entsprechenden Register-Überlebenden genau daran. Nicht geprüft.

## 6. Reproduktion

`sh opus-f2-14-8-b-gleich-j/run.sh` (POSIX, `set -eu`, kein pipefail; `PYTHONSAFEPATH=1` wird gesetzt; höchstens zwei einzelthreadige Prozesse gleichzeitig). Ablauf:
1. `SHA256SUMS` prüfen.
2. Regression der Modi 31/40/41 gegen Dots Referenzen.
3. Modi 32/42 mit `fullgen`, zweimal `full`, `refine`, `key`.
4. Gegenprobe `strict-b`; dann `witness.py`.

Die Regression vergleicht zeichengleich mit `chatgpt-f2-14-8-luecke/ref/*.txt`. Die neuen Ausgaben werden mit `ref/*.txt` verglichen. Bei den drei großen (`full0`, `full1`, `key`) steht in der Referenz statt der vollen Datei:
- alle Zeilen außer den PASS-Zeilen, wörtlich;
- Zahl und sha256 der PASS-Zeilen.

So bleibt `ref/` klein, und der Vergleich bleibt vollständig. Bei Abweichung bricht das Skript ab. Rückgabecode 0. Die Schlusszeile nennt die Zahl der Register-Überlebenden; sie sind das erwartete Ergebnis, kein Abbruchgrund.

**[N] Gemessen** (Python 3, g++, vier Kerne, davon zwei benutzt; Aufruf außerhalb des Repos): Rückgabecode 0, 15 min 20 s Wanduhr (26 min 35 s CPU). Alle zwölf Vergleiche „identisch“, fünf davon mit Dots Referenz. Schlusszeile: „Register-Ueberlebende: Modus 32 29504, Modus 42 27648“. Davon entfallen etwa 11 min auf die beiden `full`-Läufe der neuen Modi. Erzeugt wurden die Referenzen in einem eigenen Lauf mit `MAKEREF=1` (15 min 47 s).

## Verbrauch und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen.
- Rechenblöcke: Entwicklungslauf von `full` 11 min (zwei Kerne), Referenzlauf von `run.sh` 15 min 47 s, Prüflauf 15 min 20 s, kleinere Läufe unter 2 min. Kein Block über 30 Minuten.
- Eingeblendet war nichts, was ein Prüfurteil vorwegnimmt.
- Diese Datei ändert weder `stand.yml` noch einen Status.
