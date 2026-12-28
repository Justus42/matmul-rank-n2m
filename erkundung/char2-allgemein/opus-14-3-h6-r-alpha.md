Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei 14.3, u = 0, ρ′ = 1: Reparatur von stage_bc13.py und der Fall (12, 1, 12) über die Kernform mit r_α

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-r-alpha.md` (Auftragsnummer `opus-14-3-h6-r-alpha`). Programme und Referenzen: `erkundung/char2-allgemein/opus-14-3-h6-r-alpha/`. Gescheiterter Ansatz: `versuche/V-OH6RA-h6-r-alpha.md`.

Kennzeichnung: **[H]** hergeleitet, **[N]** nachgerechnet (mit Programm), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang. Jeder Ausschluss gilt relativ zu den Eingängen in §2.

Kurznamen (alle unter `erkundung/char2-allgemein/`):

- OUNb = `opus-14-3-h6-u-null-gesaettigt-b.md` (κ₀ = 13, `stage_bc13.py`)
- OPR = `opus-14-3-h6-punktrelation.md` (§6.1: erste Nachrechnung der K4-Fälle von OUNb)
- AGG = `antigravity-gegenlesung-h6-opus.md` (Gegenlesung des u = 0-Strangs, §(8) b und Teil 2 Punkt 3)
- OGL = `opus-14-3-h6-gleichheit.md` (Lemma E, Lemma K)
- ORR = `opus-14-3-h6-rho-eins-rest.md` (Lemma Z, Lemma G, Fallliste)
- OSL = `opus-14-3-h6-slot.md` (Restregister mit 102 Zeilen)
- OST = `opus-14-3-h6-saettigt.md` (Satz 1, Stufe A)
- AGU = `antigravity-14-3-h6-u-eins-zwei.md` (Hilfssätze 1 und 2), OGA = `opus-gegenlesung-h6-antigravity.md`

## 1. Ergebnis

| Teil | Ergebnis | Art | hängt an |
|---|---|---|---|
| **Reparatur von `stage_bc13.py`** (§3) | Kopie mit kanonischer Reduktion modulo K und Punktrelation je Farbe. Neu gerechnet: s = 0, m = 9, 10 und s = 1, m = 9, 10, 11. **Kein Modell, wie vorher.** Alle Zähler sind gleich bis auf einen: Die alte Klasse „Relation, aber K4 verletzt“ (28 045 Kandidaten) gehört ganz zu „keine Punktrelation in einer Farbe“. Kein Kandidat hat eine Punktrelation in einer Farbe. Der Ausschluss von κ₀ = 13 braucht in Stufe B/C damit kein K4 mehr. | [N] | wie OUNb §4 |
| **Lemma F** (§4.3) | Bei k = 1 in Fall I gilt j + e ≤ 14 und κ₀ ≥ j + e − 2. Das schließt **13 Zeilen** des Restregisters, darunter vier Zeilen mit bestandenem Satz Q bei j = 12, 13. | [H] | AGU Hilfssatz 1 und 2, Satz D, ORR Lemma G |
| **(12, 1, 12)** (§4.4) | **Ausgeschlossen.** Mit K = K_loc (e = 0) hat kein Inaktivmodell eine Punktrelation in einer Farbe. Rechnung über alle Träger, in zwei Umsetzungen, und ohne die Filter aus Hilfssatz 1 und 2 noch einmal über m = 9, …, 12. | [H], [N] | OGL Lemma E, ORR Lemma G, Satz D, Stufe A |
| r_α-Werkzeug bei r ≥ 1 (§4.2, §4.5) | Kernform K = K_loc ⊕ ⟨r_α⟩ (OGL Lemma K) als Inaktivmodell. **(12, 1, 1, I, 13) und (11, 1, 1, I, 12) ausgeschlossen**: Keine Wahl der Mengen S_P gibt dim K/K_loc = r und zugleich w_P ≠ 0 an sechs Punkten. | [H], [N] | dazu OGL Lemma K |
| **Restregister** (§5) | 86 statt 102 offene Zeilen. **Bei r = 0 ist keine Zeile mehr offen.** Alle Zeilen mit k = 1 in Fall I sind geschlossen. | [H], [N] | wie oben |
| Bestehende j = 12/13-Konfigurationen (§5) | Von den 14 Zeilen, in denen Satz Q besteht, fallen 7. Offen bleiben die drei Zeilen mit k = 0 in Fall I und die vier Zeilen in Fall II. | [H], [N] | – |

## 2. Eingänge

Rahmen wie in ORR §2 und OGL §2: u = 0, ρ′ = 1, A = F₂³, X = F₂¹⁴, dim G′ = 26, Kern von G′ → B gleich ⟨w⟩, die Punktrelation in einer Farbe c (ohne Einschränkung c = 0). [Ü]

- (E1) **Lemma S** mit f_j = 2j − 1 (j ≤ 11), f₁₂ = 22, f₁₃ = 24, f₁₄ = 27 (FBA §3, `opus-14-3-kappa.md` E6). [Ü]
- (E2) **ORR Lemma G** (1)–(3): Σ_c dim L_c = 2κ₀ − j + k − e, b′_in = j + rank T + e, dim B_in = b′_in − [Fall I], e ≥ r in Fall I. Dazu die Fallliste von ORR und das Restregister von OSL. [Ü; AGG: Lemma G „trägt mit Präzisierung“]
- (E3) **OGL Lemma E (5):** dim K/K_loc = e. Bei slackS = 0 ist e = e_min, also e = r in Fall I. [Ü; AGG (7): „trägt“]
- (E4) **OGL Lemma K:** In Fall I mit slackS = 0 ist K = K_loc ⊕ ⟨(r_α, 0) : α ∈ A*⟩, r_α = Σ_P α(P)·1_{S_P}, w_P = Σ_{i∈S_P} a_i. [Ü, eigener Vorbericht; Lemma K steht in OGL §7, das AGG nicht ausdrücklich gegengelesen hat. Den Beweis habe ich für diesen Bericht noch einmal gelesen: (1) ist Θ(r_α, 0) = Σ_P α(P) w_P = 0, (3) folgt aus (2) und Lemma E (5).]
- (E5) **AGU Hilfssatz 1:** Trägt Farbe c die Punktrelation, so ist dim G′_c ≥ 10. **AGU Hilfssatz 2:** w_P ≠ 0 an mindestens sechs Punkten. [Ü; OGA (a): „trägt mit Präzisierung“]
- (E6) **Satz D:** ker T hat Mindestgewicht 9, M trifft mindestens sechs Geraden. Daraus n_c(M) ≥ 3 in jeder Farbe (OST §3.1: durch zwei Punkte gehen höchstens fünf Geraden). [Ü]
- (E7) **Stufe A** (OST §3.2, unverändert in OUNb): die Träger von M mit Gewicht m, jede getroffene Gruppe mindestens zweimal, roher K4, Σ_c n_c ≤ Grenze. [Ü] Roher K4 ist nach OST notwendig, weil der wirkliche Rechtsraum ein Quotient des Formalraums ist.
- (E8) **K4** und **f₁ ≤ 1** (H6 §1, OUNb §2), insbesondere kein Nullwert eines Inaktiven. [Ü] Die Direktheit von B^E folgt aus OST Satz 1 mit 42 = 25 + κ₀ + (17 − κ₀). [Ü; AGG (2): Satz 1 „trägt mit Präzisierung“]

**Was die Ausschlüsse wirklich benutzen.** Kein Ausschluss in diesem Bericht erreicht die Prüfungen K4, Direktheit oder f₁ in Stufe B/C (§3, §4.4, §4.5). Gebraucht werden (E1)–(E7), K4 nur über Stufe A und das Verbot von Nullwerten. Für (12, 1, 12) entfallen auch (E4) und (E5) (§4.4, Lauf ohne Filter).

## 3. Teil 1: Reparatur von stage_bc13.py

### 3.1 Die beiden Mängel

**[H]** (Befund aus AGG §(8) b und OPR §6.1, hier am Code nachgelesen.)

1. `Rank.red` (Zeilen 40–46 von `stage_bc13.py`) bricht ab, sobald das höchste Bit kein Pivot ist. Auch nach `full_reduce` ist `K.red` deshalb keine Normalform modulo K. Danach wird mit diesen Vertretern ohne K weitergerechnet, die Ränge der Gruppen und von B_in können also zu groß ausfallen.
2. Zeile 110 prüft `R.r != bprime - RHO`, also nur den Gesamtrang von B_in^E. Gemeint ist die Punktrelation einer Farbe: B = B₀ × B₁ × B₂ ist die äußere direkte Summe (AGG zu OUNb Lemma R (2)). Eine Relation zwischen verschiedenen Farben ist keine Punktrelation, sondern eine Verletzung der Direktheit von B^E.

### 3.2 Die Korrektur

**[H]** `src/stage_bc13_fix.py` ist eine Kopie mit drei Änderungen:

- `nf`: Normalform modulo dem voll reduzierten K. Jedes Pivotbit wird mit seinem Pivotvektor gelöscht. Weil der voll reduzierte Pivotvektor kein anderes Pivotbit enthält, ist das die Projektion auf die Nicht-Pivot-Koordinaten längs K, also linear und kanonisch.
- Relation je Farbe: ρ = Σ_c (b′_c − rank_c) mit den Rängen der Tensoren P⊗v je Farbe. Verlangt ist ρ = 1. Ist zusätzlich B_in^E nicht direkt, zählt der Kandidat als `nondirect`.
- `PARTS`/`PART` teilt die Ergänzungen auf, `BUGGY=1` stellt das alte Verhalten wieder her, `CAP` setzt die Schranke aus Hilfssatz 1 (Standard 3 + s wie in OUNb).

Die alten Dateien unter `opus-14-3-h6-u-null-gesaettigt-b/` sind unverändert.

### 3.3 Ergebnisse

**[N]** Referenzen `ref/fix_*.err` und `ref/full_fix_*.err`:

| s | m | Kandidaten | alt: keine Relation | alt: „Relation, K4 verletzt“ | **neu: keine Punktrelation in einer Farbe** | neu: Modelle |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 9 | 939 906 | 939 792 | 114 | **939 906** | 0 |
| 0 | 10 | 472 003 | 471 781 | 222 | **472 003** | 0 |
| 1 | 9 | 6 467 589 | 6 324 865 | 1 950 | **6 326 815** | 0 |
| 1 | 10 | 8 125 696 | 7 868 690 | 20 094 | **7 888 784** | 0 |
| 1 | 11 | 2 752 920 | 2 669 989 | 5 665 | **2 675 654** | 0 |
| Summe | | 18 758 114 | | 28 045 | | **0** |

Alle übrigen Zähler (Ergänzungen, `nocolour`, `colourcap`, ker T zu groß, Nullwert) sind **genau gleich**. s = 1, m = 10 lief in zwei Hälften, die Summen stimmen mit den alten Zahlen überein.

**[H]+[N] Folgerung.**
- Das Ergebnis von OUNb §4.4 ändert sich nicht: Bei ρ′ = 1, κ₀ = 13, u = 0 gibt es kein Inaktivmodell mit genau einer Punktrelation, weder bei j = 14 noch bei j = 13.
- Die Begründung wird einfacher: Kein Kandidat hat überhaupt eine Punktrelation in einer Farbe. K4 und die Direktheit von B^E prüft die Stufe B/C dafür nicht mehr. Die 28 045 alten „K4-Fälle“ sind alle Kandidaten ohne Punktrelation in einer Farbe. Für 2 286 davon hatte OPR §6.1 das schon gezeigt, jetzt gilt es für alle.
- Der Ausschluss hängt weiter an Hilfssatz 1 und 2 (Filter), Satz D, Stufe A und Lemma S, wie in OUNb.

### 3.4 Gegenproben zu Teil 1

**[N]** (in `run.sh`):
1. **Regression:** Mit `BUGGY=1` gibt die Kopie die alte Statistik `m13_0_9.err` von OUNb byteweise wieder.
2. **Wiedergabe von OST:** Mit NIN = 12, RHO = 0, SUML = 11 gibt die korrigierte Kopie wie das Original 17 236 und 14 631 Modelle (m = 9, 10). Die Korrektur ändert dort also nichts.
3. **Zweite Umsetzung:** `ralpha.py` (§4.2, eigene Basisklasse, eigene Normalform) mit NIN = 13, R = 0 findet bei s = 0, m = 9 und m = 10 und bei s = 1, m = 11 ebenfalls kein Modell. Die Zahl der Kandidaten ohne Punktrelation in einer Farbe stimmt überein (bei `ralpha.py` aufgeteilt in `locrel` und `relc0`, siehe §4.2). In `run.sh` steht davon s = 0, m = 9, die anderen beiden mit Referenz in `README.md`.

## 4. Teil 2: (12, 1, 12) und die Kernform mit r_α

### 4.1 Ansatz 1: r_α bei r = 0 allein

**[H]** Bei r = 0 ist ker r̄ = A*, jedes R_α liegt in Im T und jedes (r_α, 0) in K_loc (OGL Lemma K (2)). Die Zerlegung R_α = T(ι_α) ist dann genau ORR Lemma Z (4), (7), also die Zerlegung (E6) mit Spalten c_i ∈ A. Ohne Quotienten (V₀ = 0) liest ORR Satz 4/5 diese Spalten schon in allen drei Farben, mit Lemma T′ = Lemma T. (12, 1, 12) besteht dort. **Kein Fortschritt** (`versuche/V-OH6RA-h6-r-alpha.md`).

Was fehlt: Die Spalten kennen nur Teilräume von A. Die Punktrelation muss aber in A⊗X_in modulo K gelten. Das sieht erst ein Modell von X_in.

### 4.2 Ansatz 2: Die Kernform als Inaktivmodell

**[H] Satz M.** Sei eine Lage im Fall (κ₀, 1, r, I, j) mit slackS = 0. Dann gibt es

- κ₀ orientierte Geraden ℓ_i = (p_i, q_i, p_i + q_i),
- lokale Codes L_c = ⊕_P L_{c,P} ohne Wort vom Gewicht 1, Σ_c dim L_c = Tot = 2κ₀ − j + 1 − r, mit ⟨M⟩ = L₀ ∩ L₁ ∩ L₂ und M vom Gewicht m ≥ 9,
- eine Relationsfarbe c und Mengen S_P ⊂ (c, P),

sodass mit F = F₂^{2κ₀}, K_loc = (L₀,0) + (0,L₁) + diag(L₂) und K = K_loc + ⟨r_α : α ∈ A*⟩ (r_α in die Farbe-c-Koordinaten gesetzt) gilt:

1. dim K_loc = Tot − 1 und dim K/K_loc = r, also dim F/K = j;
2. X_in ≅ F/K mit a_i, b_i als Bilder der Basisvektoren;
3. kein Inaktivwert ist null in F/K, und die Gruppenränge sind n_{c,P} − dim L_{c,P};
4. die Tensoren P⊗v (v aus einer Basis jedes Gruppenraums) haben **genau eine Relation je Farbe**, und zwar in Farbe c;
5. w_P = Σ_{i∈S_P} (Farbe-c-Wert von i) ist an mindestens sechs Punkten ≠ 0;
6. Filter: Farbe c hat mindestens sechs Inaktivgruppen, und dim L_c ≤ Cap := 16 − j + 1 − r.

*Beweis.*
- Θ: F → X_in ist surjektiv mit Kern K (OGL Lemma E (5)). In Fall I liegt jedes w_P in W^in_{c,P}, also gibt es S_P mit w_P = Σ_{i∈S_P} (Farbe-c-Wert von i). Mit slackS = 0 ist dann K = K_loc ⊕ ⟨r_α⟩ und dim K/K_loc = e = r (OGL Lemma K (3), Lemma E (1); OGL formuliert Lemma K für c = 0, die anderen Farben folgen durch Vertauschen der Farben). Das gibt (1) und (2). Bei r = 0 ist K = K_loc.
- Σ_c dim L_c = Tot und dim ker T = 1 sind ORR Lemma G (1) mit e = r und k = 1. Die Gruppenränge in (3) sind die Definition von L_{c,P}, b′_in = 3κ₀ − Tot. Kein Nullwert folgt aus K4 (E8).
- (4): ρ′ = 1, und in Fall I liegt w in G′_in, also dim B_in = b′_in − 1 (Lemma G (2)). Die Relation liegt in einer Farbe, weil B die äußere direkte Summe der B_c ist.
- (5): Hilfssatz 2. (6): In Fall I liegt jedes w_P in W^in_{c,P}. Ein Punkt mit w_P ≠ 0 hat also Inaktive in (c, P), das gibt sechs Gruppen. Die Schranke für dim L_c ist Lemma F (i) unten.
- M, m ≥ 9 und die Träger: Satz D und Stufe A (E6, E7). ∎

**[N] Programm** `src/ralpha.py`. Es läuft über die Träger aus Stufe A und ergänzt sie wie OUNb um κ₀ − m Geraden (bis auf den Stabilisator des Trägers). Die Codes enthalten die Gruppenwörter von M, die übrigen Tot − Σ_c n_c(M) Dimensionen werden auf alle Gruppen verteilt. Zu jedem Kandidaten und jeder zulässigen Relationsfarbe c:
- Bei r = 0: K = K_loc, dann die Prüfungen (3), (4), Direktheit, K4, f₁.
- Bei r ≥ 1: alle S = (S_P), je S_P ein Vertreter von F₂^{(c,P)}/L_{c,P}. Dann r_α modulo K_loc (linear in S), die Bedingungen dim K/K_loc = r und (5), danach dieselben Prüfungen.

Die Statistik zählt die erste verletzte Bedingung: `kerT`, `dimX`, `zero`, `locrel` (mehr lokale Relationen als L, also Gruppenränge falsch), `relc0` (keine Punktrelation in einer Farbe), `rdim` (dim K/K_loc ≠ r), `wpts` (weniger als sechs Punkte mit w_P ≠ 0), `nondirect`, `K4`, `f1`.

**[H] Vollständigkeit.**
- Die Ergänzungen und die Codes werden wie in OUNb aufgezählt: Jeder Code L_{c,P} ⊇ ⟨M-Wort⟩ ohne Gewicht-1-Wort entsteht, indem man seine Wörter in fester Reihenfolge nimmt und jedes aufnimmt, das den Spann vergrößert. Das ist ein Pfad der Rekursion in `ext_codes`.
- Ein S_P ist nur modulo L_{c,P} bestimmt. Ein anderer Vertreter ändert r_α um ein Element von (L_c eingebettet) ⊂ K_loc, also weder K noch w_P.
- Die Bahnenreduktion (Träger unter GL₃ × S₃, Ergänzungen unter dem Stabilisator) ist zulässig, weil alle Bedingungen unter beiden Gruppen invariant sind. Die Relationsfarbe läuft deshalb über alle drei Farben.
- Bei r ≥ 1 werden nur Mengen S geprüft, nicht zusätzlich die Lagen mit K = K_loc. Das ist richtig, denn Lemma K verlangt dim K/K_loc = r.
- Kandidaten, deren wirkliche lokale Relationen größer als L sind (`locrel`), sind keine Lage mit diesem L. Die Lage mit dem größeren L wird an anderer Stelle aufgezählt, wenn sie Tot einhält, sonst gibt es sie nicht.

### 4.3 Lemma F

**[H] Lemma F.** Sei eine Lage im Fall (κ₀, k, r, Fall, j) mit k = 1, ρ′ = 1 in Farbe c, und e wie in ORR Lemma G. Dann gilt

  (i) dim L_c ≤ 16 − j + 1 − e, also j + e ≤ 14;
  (ii) in Fall I zusätzlich κ₀ ≥ m + 6 − dim L_c ≥ 15 − (17 − j − e), also κ₀ ≥ j + e − 2.

In Fall I ist e ≥ r. Bei slackS = 0 ist e = r.

*Beweis.*
- (i) G′_c ∩ G′_in = ⊕_P W^in_{c,P} hat die Dimension Σ_P (n_{c,P} − dim L_{c,P}) = κ₀ − dim L_c. G′_c/(G′_c ∩ G′_in) bettet sich in G′/G′_in ein, und das hat die Dimension 26 − b′_in. Mit b′_in = j + (κ₀ − 1) + e (Lemma G (1)) folgt dim G′_c ≤ κ₀ − dim L_c + 27 − j − κ₀ − e. Hilfssatz 1 gibt dim G′_c ≥ 10, also dim L_c ≤ 17 − j − e. Andererseits liegen die n_c(M) Gruppenwörter von M in L_c, haben getrennte Träger und sind daher unabhängig. Mit n_c(M) ≥ 3 (E6) folgt 3 ≤ 17 − j − e.
- (ii) Nach Hilfssatz 2 ist w_P ≠ 0 an mindestens sechs Punkten, und in Fall I hat jede solche Gruppe (c, P) Inaktive. Die Trägerinaktiven von M liegen in Farbe c in genau den n_c(M) ≤ dim L_c Gruppen von M. Also haben mindestens 6 − dim L_c dieser Gruppen nur Inaktive außerhalb des Trägers, und κ₀ − m ≥ 6 − dim L_c. Mit m ≥ 9 und (i) folgt die Behauptung. ∎

**[H]** Lemma F braucht slackS = 0 nicht. Bei slackS > 0 ist e nur größer, die Schranken werden schärfer. In Fall II hilft (i) nicht (dort ist e ≥ 0, und j ≤ 14 erfüllt j + e ≤ 14 bei e = 0), und (ii) fehlt, weil w_P im Slotteil liegen kann.

**[H]** Für die drei Zeilen mit k = 1 in Fall I, die Lemma F übrig lässt, gibt (ii) die Trägergrößen: m ≤ κ₀ − 6 + Cap, also m ∈ {9, 10, 11} bei (12, 1, 0, I, 12) (Cap = 5), m = 9 bei (12, 1, 1, I, 13) (Cap = 3) und m = 9 bei (11, 1, 1, I, 12) (Cap = 4).

ORR §9 hatte Hilfssatz 1 nicht benutzt und für (12, 1, 12) die Schranke 5 nicht geprüft. Die Verbindung mit n_c(M) ≥ 3 und Hilfssatz 2 ist neu.

### 4.4 (12, 1, 12)

Lage: κ₀ = 12, k = 1, r = 0, Fall I, j = 12, also Tot = 13, e = 0, K = K_loc, Cap = 5, m ∈ {9, 10, 11}.

**[N]** `ralpha.py` mit NIN = 12, R = 0, J = 12 (Referenzen `ref/k12_r0_*.err`) und als zweite Umsetzung `stage_bc13_fix.py` mit NIN = 12, SUML = 13, CAP = 5, s = 2 (`ref/k12_bc_*.err`):

| m | Ergänzungen ohne Farbe / mit Farbe | Kandidaten | ker T zu groß | Nullwert | `locrel` | keine Punktrelation in einer Farbe | **Modelle** |
|---:|---|---:|---:|---:|---:|---:|---:|
| 9 | 1 474 / 820 | 57 446 | 201 | 966 | 3 824 | 52 455 | **0** |
| 10 | 1 763 / 327 (806 über Cap) | 39 140 | 57 | 854 | 1 650 | 36 579 | **0** |
| 11 | 669 / 0 | 0 | – | – | – | – | **0** |

`stage_bc13_fix.py` prüft `locrel` nicht und zählt diese Kandidaten unter „keine Punktrelation“: 56 279 bei m = 9 und 38 229 bei m = 10. Das ist genau `locrel` + `relc0` von `ralpha.py`. Die übrigen Zähler sind gleich.

**[H]+[N] Folgerung.** In (12, 1, 12) hat kein Inaktivmodell eine Punktrelation in einer Farbe. Nach Satz M ist **(12, 1, 0, I, 12) ausgeschlossen**, relativ zu (E1)–(E7). K4 geht nur über Stufe A und das Nullwertverbot ein, f₁ und die Slots gar nicht.

**[N] Ohne Filter** (`NOFILTER=1`, also ohne Hilfssatz 1 und 2 in Stufe B/C). Ohne Lemma F (ii) braucht man alle Träger m = 9, …, 12. Stufe A mit Σ_c n_c ≤ 13 gibt bei m = 9, 10, 11 byteweise die Träger von OST (1, 4, 21 Klassen) und bei m = 12 neu 90 Klassen (OST: 87 mit Σ n_c ≤ 11; Datei `ref/A12_13.txt`, 28 781 697 Blätter, 75 117 mit rohem K4).

| m | Kandidaten | ker T zu groß | Nullwert | `locrel` | keine Punktrelation in einer Farbe | **Modelle** |
|---:|---:|---:|---:|---:|---:|---:|
| 9 | 703 056 | 1 883 | 10 846 | 53 993 | 636 334 | **0** |
| 10 | 938 088 | 1 279 | 15 664 | 53 347 | 867 798 | **0** |
| 11 | 559 362 | 550 | 8 195 | 28 911 | 521 706 | **0** |
| 12 | 148 195 | 93 | 1 569 | 6 980 | 139 553 | **0** |

**[H]+[N] Folgerung.** Der Ausschluss von (12, 1, 12) braucht Hilfssatz 1 und 2 **nicht**. Er hängt an OGL Lemma E (5) (K = K_loc), ORR Lemma G (Tot = 13, Fall I), Satz D und Stufe A (roher K4, Σ_c n_c ≤ Tot) und am Nullwertverbot. m = 12 steht in `run.sh`, m = 9, 10, 11 ohne Filter mit Referenz in `README.md`.

### 4.5 Die Zeilen mit r = 1

**[N]** `ralpha.py` mit R = 1 (Referenzen `ref/k12_r1_*.err`, `ref/k11_r1_*.err`):

| Zeile | Tot, Cap | m | Kandidaten | Farbwahlen | S mit dim K/K_loc ≠ 1 | S mit w_P ≠ 0 an < 6 Punkten | geprüft | **Modelle** |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| (12, 1, 1, I, 13) | 11, 3 | 9 | 2 294 | 2 401 | 64 827 | 1 164 485 | 0 | **0** |
| (11, 1, 1, I, 12) | 10, 4 | 9 | 21 | 21 | 63 | 2 625 | 0 | **0** |

Bei m = 10 gibt es in beiden Zeilen keine Ergänzung mit zulässiger Farbe (`nocolour`, wie Lemma F (ii) verlangt).

**[H]+[N] Folgerung.** **(12, 1, 1, I, 13) und (11, 1, 1, I, 12) sind ausgeschlossen**, relativ zu (E1)–(E7) und OGL Lemma K. Keine Wahl der Mengen S_P erfüllt zugleich dim K/K_loc = 1 (Lemma K (3)) und Hilfssatz 2.

### 4.6 Gegenproben zu Teil 2

**[N]** (in `run.sh`):
1. **Positivkontrolle** (`control.py`, dasselbe Beispiel wie OPR `lemma_check.py`): sieben Inaktive, je eines an jedem Punkt in Farbe 0, keine lokale Relation, K = ⟨r_α⟩ mit S_P = {das Mitglied von (0, P)}. Die Prüfung findet **genau eine Punktrelation, in Farbe 0** (Ausgabe `[1, 0, 0]`). Ohne die r_α in K findet sie keine. Die Relationsprüfung erkennt also echte Punktrelationen.
2. **Verfälschte Bedingung (a): keine Punktrelation verlangt** (`NOREL=1`) bei (12, 1, 0, I, 12), m = 9. Dann bestehen **313 Modelle** alle übrigen Prüfungen (Direktheit, K4, f₁). Ausgeschlossen wird also durch die Punktrelation, nicht durch die anderen Prüfungen.
3. **Verfälschte Bedingung (b): dim K/K_loc frei** (`RFREE=1`) bei (11, 1, 1, I, 12). Dann erreichen 63 Wahlen von S die Prüfung, jede mit einer echten Punktrelation in Farbe c, und jede verletzt K4. Die Aufzählung der S erzeugt also echte Relationen. Ausgeschlossen wird durch Lemma K (3).
4. **Zwei Umsetzungen** von (12, 1, 0, I, 12) (`ralpha.py` und `stage_bc13_fix.py`) stimmen bei m = 9, 10 überein (§4.4).
5. **Stufe A** mit Σ_c n_c ≤ 13 gibt bei m = 9, 10 byteweise die Träger von OST. Bei m = 11 habe ich das außerhalb von `run.sh` geprüft (21 Klassen, gleich `A11.txt`). m = 12 (90 Klassen, etwa 20 min) liegt als `ref/A12_13.txt` bei. `run.sh` prüft nur ihre SHA-256-Summe.
6. **Verfälschte Referenz** wird abgelehnt. `SHA256SUMS` über Quellen und Referenzen.

## 5. Neues Restregister

**[N]** `src/register.py` liest das Register von OSL und die Läufe von §4.4, §4.5. Ausgabe `ref/register.txt`. Geschlossen werden 16 Zeilen:

| κ₀ | k | r | Fall | j | slackS | vorher | jetzt |
|---:|---:|---:|---|---:|---:|---|---|
| 9 | 1 | 2 | I | 11 | 1 | keine Gleichheit | Lemma F (κ₀ < 11) |
| 9 | 1 | 2 | I | 12 | 1 | keine Gleichheit | Lemma F (κ₀ < 12) |
| 9 | 1 | 3 | I | 12 | 0 | **Satz Q besteht** | Lemma F (Cap 2) |
| 9 | 1 | 3 | I | 13 | 1 | keine Gleichheit | Lemma F (Cap 1) |
| 9 | 1 | 3 | I | 14 | 3 | keine Gleichheit | Lemma F (Cap 0) |
| 10 | 1 | 2 | I | 12 | 0 | **Satz Q besteht** | Lemma F (κ₀ < 12) |
| 10 | 1 | 2 | I | 13 | 1 | keine Gleichheit | Lemma F (Cap 2) |
| 10 | 1 | 2 | I | 14 | 3 | keine Gleichheit | Lemma F (Cap 1) |
| 10 | 1 | 3 | I | 13 | 0 | **Satz Q besteht** | Lemma F (Cap 1) |
| 10 | 1 | 3 | I | 14 | 2 | keine Gleichheit | Lemma F (Cap 0) |
| 11 | 1 | 1 | I | 12 | 0 | **Satz Q besteht** | Inaktivmodelle mit r_α (§4.5) |
| 11 | 1 | 2 | I | 13 | 0 | **Satz Q besteht** | Lemma F (Cap 2) |
| 11 | 1 | 2 | I | 14 | 2 | keine Gleichheit | Lemma F (Cap 1) |
| **12** | **1** | **0** | **I** | **12** | 0 | **Satz Q besteht** | **Inaktivmodelle mit K = K_loc (§4.4)** |
| 12 | 1 | 1 | I | 13 | 0 | **Satz Q besteht** | Inaktivmodelle mit r_α (§4.5) |
| 12 | 1 | 1 | I | 14 | 2 | keine Gleichheit | Lemma F (Cap 2) |

Offen bleiben **86 Zeilen**: 0 mit r = 0, 6 mit r = 1, 26 mit r = 2, 54 mit r = 3. Nach Art:

| Art | offene Zeilen |
|---|---:|
| k = 1, Fall I | 0 |
| k = 1, Fall II | 29 |
| k = 0, Fall I | 7 |
| k = 0, Fall II | 50 |

**Die bestehenden j = 12/13-Konfigurationen** (Zeilen mit slackS = 0, in denen Satz Q besteht, OSL §5): 14 Zeilen. Geschlossen sind 7 (in der Tabelle fett markiert „Satz Q besteht“). Offen bleiben:
- k = 0, Fall I: (8, 0, 3, I, 12), (9, 0, 3, I, 13), (10, 0, 2, I, 13). Satz M gilt dort mit k = 0, aber ohne M gibt es keine Träger aus Stufe A. Die freie Aufzählung von κ₀ Geraden mit Codes und Mengen S habe ich nicht versucht. Lemma F braucht n_c(M) ≥ 3 und greift nicht.
- Fall II: (10, 0, 2, II, 12), (11, 1, 1, II, 12), (11, 1, 2, II, 12), (12, 1, 1, II, 13). r_α ist dort nicht definiert (OGL §7), und Lemma F (ii) fehlt.

## 6. Genaue Stelle

- **r = 0 ist geschlossen**, relativ zu den Eingängen in §2. Mit OSL fällt damit bei u = 0, ρ′ = 1 jede Lage mit r = 0.
- Offen bei r ≥ 1: Fall II (79 Zeilen) und k = 0 in Fall I (7 Zeilen). Für k = 0 fehlt ein Ersatz für die Träger von M. Gebraucht würde eine Aufzählung der κ₀ Geraden nach der Relationsfarbe allein: Lemma F (i) mit dim L_c ≤ 17 − j − e gibt dort dim L_c ≤ 1 (bei (10, 0, 2, I, 13), (8, 0, 3, I, 12)) bzw. 0 (bei (9, 0, 3, I, 13)), wenn man die Rechnung mit k = 0 wiederholt (16 − j + k − e). **[V]** Ich vermute, dass das mit Hilfssatz 2 und Lemma K (3) eine kleine Aufzählung ergibt. Geprüft habe ich es nicht.
- **[V] Nebenbeobachtung:** Bei r = 1 scheiterte jede Wahl von S an dim K/K_loc = 1, bevor eine Relation geprüft wurde. Das deutet darauf hin, dass r = 1 in Fall I allgemein schwer zu erfüllen ist. Ein Beweis fehlt.

## 7. Grenzen

- **Teil 1** ist eine Nachrechnung mit derselben Aufzählung wie OUNb. Sie hängt an denselben Eingängen (Hilfssatz 1 und 2, Satz D, Stufe A, Lemma S). Neu ist nur, dass die Relation richtig gezählt wird.
- **Teil 2** ist eine vollständige Aufzählung, kein Beweis von Hand. Die Vollständigkeit hängt an Satz M (also OGL Lemma E und K, ORR Lemma G), an Stufe A und an der Kodierung, die ich aus OUNb übernommen und in `ralpha.py` neu geschrieben habe.
- **Filter:** Lemma F und §4.5 benutzen Hilfssatz 1 und 2. (12, 1, 12) ist zusätzlich ohne Filter gerechnet (§4.4).
- **Lemma K** (OGL §7) ist nicht gegengelesen. Er geht nur in §4.5 ein, nicht in (12, 1, 12).
- **Prüfumfang:** `run.sh` rechnet Teil 2 ganz nach, von Teil 1 s = 0 ganz, s = 1, m = 11 ganz und s = 1, m = 9, 10 als Stichprobe (jede achte Ergänzung). Die vollen Läufe s = 1, m = 9, 10 stehen mit Referenz in `README.md`.
- **Abbruchregel:** Teil 2 hatte zwei Ansätze, der zweite trug.

## 8. Reproduktion

**[N]** `sh run.sh` im Programmordner. Benötigt g++, python3 (nur Standardbibliothek, Aufruf mit `-I -B`), cmp, grep, sed, awk und sha256sum. Höchstens zwei Prozesse laufen gleichzeitig. Geschrieben wird nur in ein Verzeichnis von `mktemp -d`. Gelesen werden die Träger aus `../opus-14-3-h6-saettigt/ref/`, die alte Statistik aus `../opus-14-3-h6-u-null-gesaettigt-b/ref/` und das Register aus `../opus-14-3-h6-slot/ref/`.

Ablauf: SHA256SUMS; Stufe A bei m = 9, 10; Regression mit `BUGGY=1`; die korrigierten Läufe von Teil 1; die Wiedergabe von OST; die Inaktivmodelle von §4.4 und §4.5 in zwei Umsetzungen; Positivkontrolle; zwei verfälschte Bedingungen; verfälschte Referenz; Restregister.

**[N]** Probelauf unter `sh` (dash) mit `taskset -c 0,1`: Rückgabecode 0, alle 52 Prüfungen bestanden, 18 min 51 s Wandzeit.

## 9. Offenlegung und Verbrauch

- **Gelesen:** `CLAUDE.md`, der Auftrag, `versuche/V-OH6SL-h6-slot.md`, `versuche/README.md`, OSL ganz, aus AGG §(8) und Teil 2 sowie die Urteilsübersicht, aus OUNb §§1–2.1 und §4 mit `stage_bc13.py`, `run.sh` und den Referenzen, OGL ganz, ORR §§1–8, aus OST §§3–4, aus OPR §6.1 mit `inactive.py`, `k13_reanalyse.py` und der Positivkontrolle von `lemma_check.py`, aus AGU Hilfssatz 1 und 2, aus OGA die Zeilen zu Hilfssatz 1.
  - `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen. Der Auftrag liegt außerhalb der Stufen.
- **Projektgedächtnis:** nichts geschrieben. Eingeblendet wurde nichts.
- **Verbrauch:** keine Subagenten, keine Fremdmodelle.
- **Rechenzeit:** etwa 4 Kernstunden.
  - Teil 1: die fünf korrigierten Läufe (s = 1, m = 10 in zwei Hälften), je 2–15 min, und ein Regressionslauf.
  - Teil 2: Inaktivmodelle mit und ohne Filter (je unter 10 min), Stufe A bei m = 11 und 12 (etwa 4 bzw. 20 min), die zweite Umsetzung bei κ₀ = 13 (s = 0, m = 9, 10; s = 1, m = 11; je unter 15 min).
  - Zwei Läufe von `run.sh` (einer zum Erzeugen der Referenzen, abgebrochen nach den Rechenschritten, einer als Probelauf).
  - Jeder Rechenblock lag unter 30 Minuten.
