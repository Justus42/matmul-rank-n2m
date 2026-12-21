Außerhalb der Stufen, ungeprüft, kein Status.

# opus-c12-nr7-a1 · C₁₂ Nr. 7: Lücke A1 und die IIa-Modelle

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-c12-nr7-a1.md](auftrag-opus-c12-nr7-a1.md) (Auftragsnummer `opus-c12-nr7-a1`). **Lesestand:** `02f8ed7ce911cfbd46ae71361481baec9bfdafef`, der erste Commit auf `main` mit der Auftragsdatei. **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen, kein Lean, sieben Rechenblöcke (jeder unter zwei Minuten).

**Belegarten.** *übernommen*: aus der genannten Quelldatei, dort nicht von mir geprüft. *hergeleitet*: eigene Herleitung hier. *nachgerechnet*: eigene Programme unter [`opus-c12-nr7-a1/`](opus-c12-nr7-a1/) mit gespeicherten Ausgaben. Alles hier ist ungeprüft. Meine eigenen Schlüsse sind höchstens **vermutet**.

**Gelesen:** `CLAUDE.md`, der Auftrag, [`V-C12-nr7-rang3-h0-t5.md`](../../versuche/V-C12-nr7-rang3-h0-t5.md), meine Gegenlesung [`opus-gegenlesung-c12-nr7-nr8.md`](opus-gegenlesung-c12-nr7-nr8.md), die Helium-Berichte [`antigravity-c12-nr7-nr8.md`](antigravity-c12-nr7-nr8.md) und [`antigravity-c12-nr7-unterfaelle.md`](antigravity-c12-nr7-unterfaelle.md) (§0–§1.1). Für die Eingänge habe ich außerdem gelesen: [`chatgpt-c12-f2-e11-hebel.md`](chatgpt-c12-f2-e11-hebel.md) §1, §3, [`chatgpt-c12-restfaelle.md`](chatgpt-c12-restfaelle.md) §3, [`codex-astra-e11-c12-f2.md`](codex-astra-e11-c12-f2.md) §3–§6 und [`opus-moonshot-c12.md`](opus-moonshot-c12.md) §1–§3.

---

## Kurzfassung

| Gegenstand | Ergebnis | Belegart |
|---|---|---|
| **Lücke A1** (Nr. 8 und Nr. 7) | **schließt.** Jede Quadrik, die `g₀` bzw. `j₀` annulliert, liegt in `E·P₁`. Dann ist `μ = 0`, und `U_F` ohne linearen Annullator gibt `q = 0`. Die Rahmenzählung allein reicht dafür nicht. | hergeleitet aus übernommenen formalen Budgets (§1.2), Hilfsrechnung nachgerechnet (§1.3) |
| **IIa-Normalformen** | **Teilweise bestätigt, aber unvollständig.** Für `r₄ = Y₂` und `r₄ = Y₀+Y₂` ergibt sich je genau eine Bahn, nämlich Heliums `IIa-1` und `IIa-2`. Dazu kommt **ein drittes Modell `IIa-3`** mit `r₄ = Y₀+Y₁+Y₂ = E′+Y₀`, das Helium nicht aufgezählt hat. | nachgerechnet (§2.1) |
| **`IIa-1` und `IIa-2`, TRIPLE und SINGLE** | **fallen** am Projektionstest `(Y₀+Y₁, j₀)` bzw. `(Y₁, j₀)`, ganz ohne Lift. | hergeleitet und nachgerechnet (§2.2), vermutet |
| **`IIa-3`** | **offen.** Es besteht den κ-Test und alle Projektionstests, die ich ohne Lift solide formulieren kann. | nachgerechnet (§2.3) |

Der volle zwölfdimensionale Lift war für `IIa-1`/`IIa-2` nicht nötig. Für `IIa-3` habe ich ihn nicht gebaut (§3).

---

## 1. Lücke A1

### 1.1 Die Frage

**Übernommen** (Gegenlesung A1, Bericht 1 §1.2.1):
- `ℒ = ⟨X₀g₀, X₁g₀⟩` in Nr. 8 bzw. `⟨Y₀j₀, Y₁j₀⟩` in Nr. 7.
- Jedes `u ∈ ℒ³` hat die Form `u_i = m_i(a) g₀` mit `m_i ∈ ⟨X₀, X₁⟩_K`.
- Es gilt `a · u = q(a) g₀` mit `q = Σ X_i m_i`.

**Hergeleitet, nachgerechnet in [`a1_formal.txt`](opus-c12-nr7-a1/a1_formal.txt) (1).**
- Die Abbildung `(m_i) ↦ q` hat Rang 5. Ihr Bild ist `⟨X₀², X₀X₁, X₁², X₀X₂, X₁X₂⟩`, ihr Kern ist `K·(X₁, X₀, 0)`.
- Die Eindeutigkeit „`a · u = 0 ⇒ u ∈ K (X₁, X₀, 0) g₀`“ ist also gleichwertig zu: **Aus `q g₀ = 0` folgt `q = 0`.**

### 1.2 Der Schluss

**Übernommen.**
- (Ü1) Bericht 1 §0: `U_F = Q_F(a) · h` mit `Q_F = R(X^[2])`. `U_F` hat keinen linearen Annullator, auch nicht über `K̄`.
- (Ü2) `chatgpt-c12-f2-e11-hebel.md` §3, Fall `L = 21` (Nr. 8): `dim C = 37`, `dim HP₃ = 34`. Die Abbildung `x ↦ x g` liefert `C/HP₃ ≅ P₂/(D P₁)`.
- (Ü3) Dort, Fall `L = 20` (Nr. 7): `C = HP₃ ⊕ gP₂` mit `dim HP₃ = 31`. Die formalen H-Kerne sind `P₁R + KQ` in Grad 2 und `P₂R + P₁Q` in Grad 3.
- (Ü4) Bericht 1 §2.1, aus `chatgpt-c12-restfaelle.md` §2: In einer angepassten H-Basis ist `R = (X, Y, Z, 0)` und `Q₄ = E E′` (bis auf einen Skalar). Weiter gilt `E = X + Y`, `E′ = X + Y + Z`, `U_F = E j₀` und `j₀ ∈ HP₁`.

**Hergeleitet, Nr. 8.**
1. Es gilt `g₀ ∈ J \ HP₁` (Bericht 1 §1.3.1). Daher hat `x ↦ x g₀ mod HP₃` dieselbe Klasse wie `x ↦ x g` bis auf einen Skalar ungleich null, also nach (Ü2) den Kern `D P₁ = X₀ P₁`. Den Kern bestimmt die Dimension: `3 = 6 − 3`.
2. Aus `q g₀ = 0` folgt deshalb `q ∈ X₀ P₁`, also `q = X₀ ℓ`. Insbesondere verschwinden die Koeffizienten von `X₁X₂` und `X₁²` (nachgerechnet: (2) in `a1_formal.txt`).
3. Dann ist `ℓ · U_F = ℓ X₀ g₀ = 0`, und (Ü1) ergibt `ℓ = 0`. Also ist `q = 0`.

**Hergeleitet, Nr. 7.**
1. Schreibe `j₀ = J(a) · h` mit `J ∈ H ⊗ P₁`, bestimmt bis auf `K R`.
2. Aus `U_F = E j₀` und (Ü1) folgt `E J = Q_F + ℓ′ R + c Q` mit `ℓ′ ∈ P₁`, `c ∈ K` (Kern in Grad 2, (Ü3)).
3. Die vierte Komponente gibt `E J₄ = c E E′`, also `J₄ = c E′`.
4. **`c ≠ 0`:** Bei `c = 0` müsste `E | R_i (R_i + ℓ′)` für `R_i = X, Y, Z` gelten. Da `E` keinen der Faktoren `X, Y, Z` teilt, wäre `ℓ′ ≡ X ≡ Y ≡ Z mod E`. Das gilt nicht, denn `Z ≢ X mod E`. Nachgerechnet als unlösbares System über `F₂(ζ)`: (3) in `a1_formal.txt`.
5. Aus `q j₀ = 0` folgt `q J ∈ P₂R + P₁Q` (Kern in Grad 3, (Ü3)), also `q J = B R + L Q`.
6. Die vierte Komponente (`R₄ = 0`) gibt `c q E′ = L E E′`, also `c q = L E` und damit **`E | q`**.
7. Mit `E = Y₀` ist `q = Y₀ ℓ`. Wie bei Nr. 8 folgt `ℓ U_F = 0` und daraus `q = 0`.

**Ergebnis (hergeleitet, unter Ü1–Ü4).** In Nr. 8 und Nr. 7 ist jedes `u ∈ ℒ³` mit `a · u = 0` ein `K`-Vielfaches von `(X₁, X₀, 0) g₀`. Damit gelten `dim H₀ = 3`, `φ` und `s (A × T₅(Q)) = t V₀` ohne den Vorbehalt A1. Der Punkt `P₀` wird dafür nicht gebraucht.

### 1.3 Warum die Rahmenzählung allein nicht reicht (nachgerechnet, gescheiterter Weg)

Mein Vorschlag in der Gegenlesung, Teil 2, Punkt 3, war: alle Kegelschnitte `Y₀ℓ + μY₁Y₂` gegen die 24 Farbrahmen aufzählen.
- [`a1_kegelschnitt.py`](opus-c12-nr7-a1/a1_kegelschnitt.py) sucht alle abgeschlossenen Rahmenmengen, auf denen eine solche Quadrik mit `μ ≠ 0` über `F₂(ζ)` verschwindet. Ausgabe in [`a1_kegelschnitt.txt`](opus-c12-nr7-a1/a1_kegelschnitt.txt).
- Es gibt **612** maximale Mengen mit beiden Farben: 552 mit drei, 32 mit vier, 16 mit sieben und 12 mit acht Rahmen.
- Ohne Kenntnis der Rahmen auf `supp(U)` schließt dieser Weg also nicht.
- Typ-0-Stellen (`Y₀(A) = 0`, `j₀ ≠ 0`) würden `μ = 0` sofort erzwingen (hergeleitet). Ihr Vorkommen ist aber nicht gesichert.

Der Weg ist in `versuche/` abgelegt.

---

## 2. Unterfall IIa

### 2.1 Normalformen, unabhängig nachgerechnet

**Hergeleitet (Bedingungen).** Die Bezeichnungen sind die aus Bericht 1 §2.2 und Bericht 2 §1.1:
- `L′ = (p, 0)` und `R′ = (s + ζ p, r₄)` mit `r₄ = (a₀, a₁, 1)`;
- `E′ = Y₁ + Y₂`. Das Lemma `E ∩ E′ = Q₂` habe ich in der Gegenlesung (B1) nachvollzogen.

Notwendig sind:
- (N1) `rk R′ = 3`.
- (N2) `f · L′` ist ein Vielfaches ungleich null von `E′`, wobei `⟨f⟩ = F₀`.
- (N3) An `Q₂, R₁, R₂` gilt `L′(P) ∈ K R′(P)`. Das sind volle Punkte, und `j₀` verschwindet dort auf Y.
- (N4) An `P₀, Q₁` gilt `L′(P) ∉ K R′(P)`, denn dort ist `j₀ ≠ 0` auf Y. Bericht 2 benutzt das bei `P₀` in der Form „`(s₂, s₃)(P₀) ≠ 0`“.

Als Symmetrien bleiben `GL₃(F₂)` auf `(h₁, h₂, h₃)` und der Schift `T₅ ↦ T₅ + β·T`, der `s_j ↦ s_j + β_j r₄` bewirkt. Die äußere Symmetrie `M` aus Bericht 2 benutze ich nicht: Sie vertauscht `Y₂` und `Y₀+Y₂` und hält `Y₀+Y₁+Y₂` fest.

**Nachgerechnet** ([`iia_normalformen.py`](opus-c12-nr7-a1/iia_normalformen.py), [`iia_normalformen.txt`](opus-c12-nr7-a1/iia_normalformen.txt)). Das Programm zählt alle `2¹⁸` Paare `(p, s)` je `r₄` mit exakter Linearalgebra über `F₂(ζ)` auf:

| `r₄` | Lösungen | Bahnen | Vertreter (Index umgestellt wie bei Helium) |
|---|---:|---:|---|
| `Y₂` | 1344 | 1 | `p = (E′, 0, 0)`, `s = (0, Y₀, Y₁)`: Heliums **`IIa-1`** |
| `Y₀+Y₂` | 1344 | 1 | `p = (E′, 0, 0)`, `s = (0, Y₁, Y₂)`. Heliums **`IIa-2`** `s = (0, Y₀, Y₁)` liegt in derselben Bahn ([`iia_rahmen.txt`](opus-c12-nr7-a1/iia_rahmen.txt) (a)). |
| **`Y₀+Y₁+Y₂`** | 1344 | 1 | `p = (E′, 0, 0)`, `s = (0, Y₁, Y₂)`: **neu, hier `IIa-3`** |
| `Y₁+Y₂ = E′` | 4032 | 3 | IIb, nicht Gegenstand dieses Auftrags (§4) |

- Helium zählt in `verify_reductions.py` nur `r₄ ∈ {Y₂, Y₀+Y₂}` auf. Bericht 2 §1.1 begründet das mit „nach `Y₁ ↦ Y₁ + Y₀`“.
- Dieser Wechsel erhält `E′ = Y₁ + Y₂` aber nicht. Die einzige äußere Symmetrie, die `E, P₀, Q₁, E′` festhält, ist `M`, und sie fixiert `Y₀+Y₁+Y₂` (hergeleitet).
- Der Ausschluss von `r₄ = E′ + Y₀` in Bericht 1 §2.2.3 („drei nichtkollineare Nullstellen von `p`“) galt für `P₀ ∈ {E′ = 0}`. Diesen Fall hat das Lemma `E ∩ E′ = Q₂` bereits beseitigt.
- Bei `E′ = Y₁+Y₂` hat `p` nur die zwei Nullstellen `R₁, R₂`.

Daten von `IIa-3` (nachgerechnet, `iia_rahmen.txt` (a)):
- `f = (1, ζ, ζ, 0)`, `f · L′ = E′`;
- `R′(P₀) = (ζ, 1, 0, 1)`: Hier ist `r₄(P₀) = 1`, anders als in `IIa-1`/`IIa-2`.

### 2.2 `IIa-1` und `IIa-2` fallen am Projektionstest `(L, j₀)`

**Hergeleitet (der Test).**
- `C₁₂` ist `⟨3,2,12⟩`. Ein Produkt ist `A_t ⊗ Q_t ⊗ γ_t` mit `A_t` der Größe 3×2 und `Q_t` der Größe 12×2.
- Kontrahiert man `⟨3,2,12⟩` mit einer Außenform `L ≠ 0` auf dem Dreierindex und einer Rechtsform `r ≠ 0` auf dem Zwölferindex, so erhält man `I₂ ⊗ Z` mit `Z ≠ 0` im dritten Raum.
- Für ein `ψ` mit `ψ(Z) = 1` folgt `Σ_t ψ(γ_t) L(A_t) ⊗ r(Q_t) = I₂`.
- Also muss der `F₂`-Spann der Rang-eins-Matrizen `L(A_t) ⊗ r(Q_t)` eine invertierbare Matrix enthalten.
- Eine globale innere Basiswahl ersetzt `I₂` durch eine andere invertierbare Matrix. Der Test hängt davon nicht ab.

**Hergeleitet (die Beiträge für `r = j₀`, `L(Q₁) = 0`).**
- *Y:* `j₀` trägt auf Y nur bei `P₀` und `Q₁` (übernommen). Bei `Q₁` ist `L(A_t) = L(Q₁) ℓ_c = 0`. Auf den guten Paaren bei `P₀` ist `j₀ = 0` (übernommen, Bericht 1 §1.1.4).
- Es bleibt das Defektatom bei `P₀` mit `j₀(Q) = m` und `m = s` aus der Normierung in Bericht 1 §1.2.5 und §2.1.3. Dieselbe Normierung steckt in der `T₅`-Bedingung `s (A × T₅) = t V₀`, und sie ist jetzt ohne den Vorbehalt A1 gültig.
- Das Defektatom trägt also nur `x ⊗ s` bei, mit `x ∈ span{ℓ_c}`. Bei TRIPLE ist das ganz `F₂²`.
- *Ω:* Beiträge kommen nur von Stellen mit `j₀(Q) ≠ 0`. Das sind `supp(U)` (Farbe 1: `j₀(Q) = t`, Farbe 2: `j₀(Q) = s`) und Typ-0-Stellen.

**Hergeleitet (die Farbe-1-Rahmen).**
- In IIa ist `j₀ = E′(a) h₁` als Vektor. Auf Ω folgt daraus `j₀(Q_t) = E′(A_t) h_{1,t}` mit `h_{1,t} ∈ F₂` (Bericht 1 §1.2.3).
- Auf Farbe 1 ist daher `E′(A) = t`. Außerdem gilt dort `r₄(A) = s + t` (κ-Test, Gegenlesung A2).
- `IIa-1` (`r₄ = Y₂`): `Y₂(A) = s + t`, also `Y₁(A) = s` und `(Y₀+Y₁)(A) = 0`.
- `IIa-2` (`r₄ = Y₀+Y₂`): `Y₂(A) = t`, also `Y₁(A) = 0`.

**Nachgerechnet.** [`iia_rahmen_h0.py`](opus-c12-nr7-a1/iia_rahmen_h0.py) und [`iia_projektion.py`](opus-c12-nr7-a1/iia_projektion.py) zählen alle zulässigen Ω-Stellen auf:
- alle 42 Rahmen;
- alle `h ∈ F₂³`;
- alle `T₅`-Lösungen;
- `r₄·T₅(Q) = Σ s_j(A) h_j`;
- `U_F = S² + ζ j₀² + r₄(a)² h′ = κ E(a) j₀` mit einem gemeinsamen `κ`, dabei als Gegenprobe `R′(a)·h = 0` per `assert`.

Ergebnis:
- In `IIa-1` und `IIa-2` ist `κ = 1 + ζ` der einzige Wert, und es gibt **keine Typ-0-Stellen**.
- Farbe 1 hat genau einen Rahmen, `111|001` in `IIa-1` und `100|001` in `IIa-2`, mit `Y₁(A) = s` bzw. `0` wie hergeleitet.
- Für `L = Y₀+Y₁` (`IIa-1`) bzw. `L = Y₁` (`IIa-2`) liegt jeder Beitrag in `{x ⊗ s}`. Dieser Raum enthält keine invertierbare Matrix. Der Test fällt für TRIPLE und für jedes SINGLE-`ℓ_{t₀}` ([`iia_projektion.txt`](opus-c12-nr7-a1/iia_projektion.txt)).

**Folgerung (vermutet).** `IIa-1` und `IIa-2` fallen ganz, also TRIPLE wie SINGLE. Der Schluss braucht keinen `W₀`-Lift und keinen der ungeklärten Filter aus der Gegenlesung (B4.3). Er stützt sich auf:
- die Übernahmen aus Bericht 1: `T₅`-Normierung mit `m = s`, `h_{j,t} ∈ F₂`, `j₀ = 0` auf den guten Paaren bei `P₀`, Träger von `j₀` auf Y;
- die IIa-Normalform `p = (E′, 0, 0)`;
- die κ-Formel aus der Gegenlesung.

### 2.3 `IIa-3` bleibt offen

**Nachgerechnet** ([`iia_rahmen_h0.txt`](opus-c12-nr7-a1/iia_rahmen_h0.txt), [`iia_projektion.txt`](opus-c12-nr7-a1/iia_projektion.txt)):
- `κ = 1 + ζ`.
- Farbe 1 hat zwei Rahmen (`100|001`, `111|001`, also `Y₁(A) ∈ {0, s}`), Farbe 2 vier.
- Es gibt zwei Typ-0-Rahmen mit `j₀(Q) ∈ {t, s+t}`.
- Der Projektionstest `(L, j₀)` hält für alle `L ∈ {Y₀, Y₁, Y₀+Y₁}`, für TRIPLE und SINGLE.

**Allgemeiner Projektionstest** ([`iia_projektion_allg.py`](opus-c12-nr7-a1/iia_projektion_allg.py), [`iia_projektion_allg.txt`](opus-c12-nr7-a1/iia_projektion_allg.txt)). Er läuft über alle binären Rechtsformen `r = Σ c_j·T_j + c₅·T₅`.
- Den Y-Träger von `r` schätze ich konservativ ab: `r` verschwindet an `P` nur, wenn `(c·P) ∈ K R′(P)`. An den Ausnahmen genügt `K R′(P) + K e₁`. An `P₀` und `Q₁` gelten Zusatzbedingungen wegen `T₄`.
- Auf Ω werden alle zulässigen Stellen gezählt (106 bzw. 112).
- Nur drei echte Paare `(L, r)` haben einen Y-Träger auf einer Geraden. **Keines verletzt den Test**, in keinem der drei Modelle.
- Der erste Lauf meldete eine Verletzung. Sie kam von der Nullform `r₄·T₅ + Σ s_j T_j` (der `T₅`-Relation), die nun ausgelassen wird.

Ohne Lift finde ich für `IIa-3` keinen notwendigen Test, der es verwirft.

---

## 3. Was fehlt

1. **`IIa-3`** (`r₄ = Y₀+Y₁+Y₂`, `p = (E′, 0, 0)`, `s = (0, Y₁, Y₂)`).
   - Entscheiden würde ein gemeinsamer Lift wie in Bericht 2, aber mit `r₄(P₀) = 1`. Damit ändern sich die Struktur am Defektatom und die `Σ₅`-Analyse.
   - `check_ii.cpp` und `check_ii_exact.cpp` sind fest auf `r₄(P₀) = 0` geschrieben (etwa `good_cond`) und lassen sich nicht einfach umstellen.
   - Ein Lift, der nur notwendige Filter benutzt, ist der nächste Schritt. Er müsste den κ-Test und den Projektionstest `(L, j₀)` mit `m = s` enthalten.
2. Die übernommenen formalen Budgets (Ü2), (Ü3) tragen den Schluss von A1. Eine Prüfung sollte sie zuerst ansehen.

## 4. Nebenbefund außerhalb des Auftrags (nicht verfolgt)

`iia_normalformen.txt` findet für `r₄ = E′` (IIb) unter N1–N4 **drei** Bahnen. Eine davon hat `p = (E′, 0, 0)` mit `p|_{E′} = 0`, also `rk(p|_{E′}) = 0`. Bericht 2 §1.1 begründet `rk(p|_{E′}) = 2` mit `rk R = 3`. Das trägt für diese Bahn nicht, denn dort ist `R′(P) = (s(P), 0)` auf `E′`. Ob die Bahn an den Rahmenbedingungen scheitert, habe ich nicht geprüft: „Kein anderer C₁₂-Rest“.

## 5. Programme

Python 3, nur Standardbibliothek, im Verzeichnis [`opus-c12-nr7-a1/`](opus-c12-nr7-a1/). Jedes Programm schreibt die gleichnamige `.txt`.

```bash
python3 -I a1_kegelschnitt.py      # Block 1, etwa 11 s
python3 -I iia_normalformen.py     # Block 2, etwa 65 s
python3 -I iia_rahmen.py           # Block 3
python3 -I a1_formal.py            # Block 4
python3 -I iia_rahmen_h0.py        # Block 4
python3 -I iia_projektion.py       # Block 5
python3 -I iia_projektion_allg.py  # Blöcke 6 und 7 (zweiter Lauf nach Korrektur der Nullform)
```

`f2z.py` enthält die Arithmetik über `F₂(ζ)` (Brüche, Rang, Linkskern). Die Programme fügen ihr eigenes Verzeichnis selbst zum Suchpfad hinzu. `t5_values` und `hprime` sind aus meinem `gegenpruefer.py` (Gegenlesung) übernommen.
