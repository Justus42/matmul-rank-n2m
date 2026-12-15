Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „425“, Etappe E3: Umnormierung, Transporter, Übertragung und Generizität

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-425-e3.md`. Die Vorlagen sind:
- `erkundung/chatgpt-425-geschlossene-beweisfassung.md`, im Folgenden „die Fassung“;
- `erkundung/n2n/opus-bestandsaufnahme-lean-425.md`, im Folgenden „die Bestandsaufnahme“;
- `erkundung/n2n/lean/paket-425/bericht-e1.md` und die Lean-Dateien `E425Profile.lean`, `E425End.lean`, im Folgenden „E1“.

## Lesestand

**Gelesen habe ich:**
- `CLAUDE.md` und den Auftrag;
- `bericht-e1.md` ganz;
- die Bestandsaufnahme ganz;
- die Fassung §§1–3 (Zeilen 1–148) und §§7–8 (ab Zeile 265), darin L1, (T), A1–A3, B1–B7, C1–C6 und die Bemerkung nach C6;
- `E425End.lean` und `E425Profile.lean` ganz;
- aus `paket-n4/N4Basis.lean`, `paket-rechteck/RectFamily.lean`, `paket-425/B425Lines.lean` und dem Hauptbaum (`YangN4Haupt.lean`, `YangN3Teil2.lean`) die benutzten Definitionen und Aussagen (`aform`, `avecsR`, `bmap`, `starMap`, `commonKer`, `J`, `Lq`, `Hq`, `SN1`, `SN2`, `QuadPolar`, `IsPolyFun`, `IsNonzeroPolyFun` samt Rechenregeln).

**Nicht gelesen habe ich:** die Fassung §§4–6 außer den Stellen, auf die §§2 und 7 verweisen; die übrigen Berichte unter `paket-425/`.

`versuche/` habe ich nach „425“, „4,2,5“, „Transporter“, „Umnormierung“ und „Basispunkt“ durchsucht, allerdings erst nach der Lean-Arbeit und nicht vorher, wie Regel 7 es verlangt. Die Treffer gehören zu Suchläufen der Stufen 2 und 4, nicht zu Lean, und betreffen diese Etappe nicht. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Alle vier Punkte des Ziels sind formalisiert: Umnormierung mit beweglichem Basispunkt, Transporter (T), Übertragung von s, ρ, l, h, A1-Struktur auf der offenen Menge und Generizität als Nichtverschwinden eines Polynoms (R3). Fertige Sätze haben kein `sorry` und benutzen nur Standardaxiome. Satz A und Satz C selbst sind nicht Teil der Etappe und nicht formalisiert.

Einen Fehler in der Prosa habe ich nicht gefunden; die Abbruchregel greift nicht. Die Abweichungen der Lean-Fassung von der Prosa stehen in §2.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `T425Rebase.lean` | 290 | Umnormierung `rebase alg S hS` (Basispunkt `S e₀`); Übertragung von (SN1), (SN2), (QuadPolar); Matrizen mit vorgegebenen ersten Spalten |
| `T425Transporter.lean` | 464 | Transporter `𝔐(V)` ohne Basispunkt; (T); `s = dim 𝔐(X)`; `l + m = dim P`; Verhalten unter Umnormierung; s und l an jedem zulässigen Basispunkt gleich |
| `T425Transfer.lean` | 417 | ρ und h durch s und l festgelegt; Übertragung von `SatzA425At`, `SatzC425At`; Neuwahl des Basispunkts (generisch, außerhalb eines Unterraums, beides); Schnittstelle für Satz A und Satz C |
| `T425Generic.lean` | 474 | δ als Dimension eines Produktspanns; A1-Struktur auf jeder Ebene durch einen zulässigen Punkt; Halbstetigkeit der Kerndimension als Polynom; R3 in Paar-Koordinaten `(x₀, x₁)` |
| `T425Dual.lean` | 599 | R3 in Geradenkoordinaten `(α, β)`, `P₂ = ker α ∩ ker β`; zulässiger Punkt auf `P₂`; A1-Struktur auf generischen Geraden von `ℙ(X*)` |

Alle Dateien liegen im Namensraum `YangBounds.T425` und importieren in der Kette `E425End → T425Rebase → T425Transporter → T425Transfer → T425Generic → T425Dual`. Die Bauliste `paket-425-module.txt` hat einen neuen Block „Etappe E3“ mit den fünf Zeilen. Vorhandene Zeilen und Dateien habe ich nicht geändert.

## 1. Die Schnittstelle

Bezeichnungen wie in E1: `alg : BilinearAlgorithm K 4 2 5 31` ist eine Normalform mit Basispunkt `e₀`, `a_t = aform alg t`, `s = finrank K (commonKer alg)`, `l = finrank K (range (Lq alg))`, `h = finrank K (range (Hq alg))`, `ρ` das Maximum von `finrank K (range (starMap alg x))`. „Zulässig“ heißt: `a(x₀)` hat keine Nullkoordinate. Wo nichts anderes steht, gelten die Sätze für beliebiges `d`, `m`, `r` (`BilinearAlgorithm K (d+1) 2 m r`).

### 1.1 Umnormierung (`T425Rebase.lean`)

- `rebase alg S hS` für `S : Matrix (Fin (d+1)) (Fin (d+1)) K` mit `hS : IsUnit S.det`: `α'_t(A) = α_t(S A)`, `β' = β`, `C'_t = S⁻¹ C_t`. Die neue Zerlegung hat dasselbe Format und dieselbe Länge (`rebase_alpha`, `rebase_beta`).
- `aform_rebase : aform (rebase alg S hS) t u = aform alg t (S *ᵥ u)`, also `a' = a ∘ S`. Der neue Basispunkt ist `S e₀`, die Ergänzung `S e₁, …, S e_d`. Dazu `bmap_rebase` (b bleibt) und `fv_rebase`.
- `sn1_rebase_iff : SN1 (rebase alg S hS) ↔ ∀ t, aform alg t (S *ᵥ Pi.single 0 1) ≠ 0`. (SN1) der neuen Form heißt genau, dass der neue Basispunkt zulässig ist.
- `sn2_rebase`, `quadPolar_rebase`: (SN2) und (QuadPolar) gehen bei jedem Basiswechsel mit (Bestandsaufnahme §3, Einschränkung 2).
- `exists_matrix_col0 : x₀ ≠ 0 → ∃ S, IsUnit S.det ∧ S *ᵥ e₀ = x₀` und `exists_matrix_col01` (unabhängiges Paar `(x₀, x₁)` als erste zwei Spalten).

### 1.2 Transporter und (T) (`T425Transporter.lean`)

- `transp alg V = 𝔐(V) = {μ : ∀ x ∈ V, μ * aLin alg x ∈ Bsp alg}` mit `Bsp alg = range (bmap alg) = 𝓑`. Die Definition benutzt keinen Basispunkt. Dazu `transp_anti`, `mem_transp_span`, `transp_sup` (`𝔐(V + V') = 𝔐(V) ∩ 𝔐(V')`).
- `prodSpan alg V = ⟨μ ⊙ a(x) : μ ∈ 𝔐(V), x ∈ X⟩` und `prodAll alg = P = ⟨a(x) ⊙ b(y)⟩`.
- **(T)** `transp_eq_map (h1 : SN1 alg) (hV : e₀ ∈ V) : transp alg V = (kerV alg V).map (divU alg)` mit `kerV alg V = ⋂_{x ∈ V} ker F_x` und `divU y = b(y) ⊘ u`, `u = a(e₀)`. Folgerungen:
  - `finrank_transp_eq : dim 𝔐(V) = dim ⋂_{x∈V} ker F_x`;
  - `finrank_commonKer_eq : s = dim 𝔐(X)`;
  - `finrank_transp_pair : dim 𝔐(⟨e₀, x⟩) + rk F_x = m`.
- `transp_rebase : transp (rebase alg S hS) V = transp alg (V.map S)`. Dazu `prodSpan_rebase` und `prodAll_rebase` (P bleibt gleich).
- **Übertragung von s und l:** `finrank_commonKer_rebase` und `finrank_Lq_rebase`, jeweils unter (SN1) an beiden Basispunkten. Für l geht der Weg über `finrank_Lq_add : l + m = dim P` (Fassung §3, `dim P = 5 + l`).
- `finrank_transp_line : dim 𝔐(K x) = m` für zulässiges `x`.
- `ker_mulQ`, `starMap_eq_mulQ`: `v ↦ [u ⊙ v]` identifiziert `F^r/𝓑` mit `Q = F^r/J`, und `F_x(y)` ist die Klasse von `(b(y) ⊘ u) ⊙ a(x)`.

### 1.3 ρ und h folgen aus s und l (`T425Transfer.lean`, Abschnitt Premises)

Nur s und l sind basispunktfrei. ρ und h sind es nicht. Bei Länge 31 legt die Profilliste aus E1 sie aber fest:

- `satzA425_premises`: Unter (SN1) und (SN2) folgt aus `s = 0`, dass `ρ = 3` und `(l, h) ∈ {(5,8), (6,9)}` (aus `satzA425_profile`). Also gilt `satzA425At_iff : SatzA425At alg ↔ (s = 0 → False)`.
- `satzC425_premises`: Unter (SN1), (SN2) und (QuadPolar) folgt aus `s = 1` und `l = 6`, dass `ρ = 3` und `h = 9`. Die Profilliste lässt 5-6b und 5-7 übrig, Q1 schließt 5-7 aus. Also gilt `satzC425At_iff : SatzC425At alg ↔ (s = 1 → l = 6 → False)`.
- `satzA425_premises_rebase`, `satzC425_premises_rebase`: Die vollen Voraussetzungen von `SatzA425At` bzw. `SatzC425At` (einschließlich ρ und h) gelten an jedem zulässigen neuen Basispunkt, sobald sie an `e₀` gelten. Für A braucht man dazu nur (SN1) und (SN2) an beiden Basispunkten, für C zusätzlich (QuadPolar) an `e₀`; (QuadPolar) am neuen Basispunkt folgt aus `quadPolar_rebase`.
- `satzA425At_of_rebase`, `satzC425At_of_rebase`: Gilt die Hypothese am neuen Basispunkt, dann auch an `e₀`.

### 1.4 Neuwahl des Basispunkts: L1 und C2 (`T425Transfer.lean`, Abschnitte Choice und Interface)

Über einem unendlichen Körper (`[Infinite K]`) und mit (SN1):

- `exists_admissible`: Zu jedem `g` mit `IsNonzeroPolyFun g` gibt es ein zulässiges `x₀` mit `g x₀ ≠ 0` und `x₀ 0 ≠ 0`.
- `exists_admissible_not_mem`: Zu jedem echten Unterraum `V ≠ ⊤` gibt es ein zulässiges `x₀ ∉ V`.
- `exists_poly_not_mem`: Zu `g` und `V ≠ ⊤` gibt es ein `g'` mit `IsNonzeroPolyFun g'` und `g' x ≠ 0 → g x ≠ 0 ∧ x ∉ V`. Das verbindet die generische Wahl aus L1 mit der Wahl außerhalb von `X′` aus C2.
- `exists_rebase`, `exists_rebase_not_mem`: das zugehörige `S` mit `g(S e₀) ≠ 0` bzw. `S e₀ ∉ V`, und `rebase alg S hS` hat (SN1), (SN2), (QuadPolar). `exists_rebase_pair` gibt dasselbe für ein Paar: `S e₀ = x₀`, `S e₁ = x₁`.

**Für Satz A (L1).** Abschnitt Interface, Voraussetzungen `[Infinite K]`, `SN1 alg`, `SN2 alg`, `QuadPolar alg`:

```lean
theorem satzA425At_of_forall_rebase {g : (Fin 4 → K) → K} (hg : IsNonzeroPolyFun g)
    (h : ∀ S (hS : IsUnit S.det), g (S *ᵥ Pi.single 0 1) ≠ 0 →
      SN1 (rebase alg S hS) → SN2 (rebase alg S hS) → QuadPolar (rebase alg S hS) →
        SatzA425At (rebase alg S hS)) :
    SatzA425At alg
```

Die Form über alle Normalformen:

```lean
theorem satzA425NF_of_rebase_poly
    (hA : ∀ (K : Type u) [Field K] [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31),
      SN1 alg → SN2 alg → QuadPolar alg → finrank K (commonKer alg) = 0 →
        ∃ g, IsNonzeroPolyFun g ∧
          ∀ S (hS : IsUnit S.det), g (S *ᵥ Pi.single 0 1) ≠ 0 → SN1 (rebase alg S hS) → False) :
    SatzA425NF.{u}
```

Mit `satzA425_of_NF` aus E1 folgt daraus `SatzA425`. Ein Beweis von Satz A braucht also nur die folgenden Schritte:
- Er arbeitet an `alg` mit `s = 0`.
- Er wählt ein Polynom `g`, das die nötigen generischen Bedingungen an den Basispunkt zusammenfasst.
- Er führt an `rebase alg S hS` zum Widerspruch. Die Voraussetzungen dort liefern `satzA425_premises_rebase`, `sn2_rebase` und `quadPolar_rebase`.

**Für Satz C (C2).** Ebenso:

- `satzC425At_of_forall_rebase` (generischer Basispunkt);
- `satzC425At_of_forall_rebase_not_mem (hV : V ≠ ⊤)` (Basispunkt außerhalb `V`);
- `satzC425At_of_forall_rebase_poly_not_mem (hg) (hV)` (beides zugleich, so wie C2 es verlangt: „generisch außerhalb `X′` und weiterhin mit `a(x₀)` invertierbar“).

Die Form über alle Normalformen:

```lean
theorem satzC425NF_of_rebase_not_mem
    (hC : ∀ (K : Type u) [Field K] [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31),
      SN1 alg → SN2 alg → QuadPolar alg → finrank K (commonKer alg) = 1 →
        finrank K (LinearMap.range (Lq alg)) = 6 →
        ∃ V : Submodule K (Fin 4 → K), V ≠ ⊤ ∧
          ∀ S (hS : IsUnit S.det), S *ᵥ Pi.single 0 1 ∉ V → SN1 (rebase alg S hS) → False) :
    SatzC425NF.{u}
```

Hier ist `V` der Raum `X′` aus C2, gebildet an der gegebenen Normalform `alg`. Der Beweis von C1–C6 läuft dann an `rebase alg S hS`. Die Voraussetzungen dort (`s = 1`, `l = 6`, `ρ = 3`, `h = 9`, (SN2), (QuadPolar)) liefern `satzC425_premises_rebase`, `sn2_rebase` und `quadPolar_rebase`. Bei der Übertragung von `X′` hilft `transp_rebase`: Der Transporter `𝔐(X)` und damit `μ`, `EX` und `𝔔` der neuen Form sind die der alten (`transp_top_rebase`). Braucht Satz C zusätzlich eine generische Bedingung, nimmt man `satzC425At_of_forall_rebase_poly_not_mem` für jede Normalform einzeln. Eine Fassung über alle Normalformen mit `g` und `V` zugleich habe ich nicht gebaut; sie folgt aus diesem Satz wie `satzC425NF_of_rebase_not_mem` aus `exists_rebase_not_mem` (vier Zeilen).

### 1.5 A1-Struktur auf der offenen Menge (`T425Generic.lean`)

Bei Länge 31, mit (SN1), (SN2) und `s = 0`:

- `sCore_std_eq`: Das δ der Pakete (`sCore`) an der Ergänzung `e₁` ist `dim (prodSpan ⟨e₀, e₁⟩ mod 𝓑)`.
- `a1_open (x₀ x₁) (hx₀ : x₀ zulässig) (hind : ![x₀, x₁] unabhängig)`:
  `2 ≤ dim 𝔐(⟨x₀, x₁⟩)`, und aus `dim 𝔐(⟨x₀, x₁⟩) = 2` folgt `dim (prodSpan ⟨x₀, x₁⟩ mod 𝓑) = 1`.
- `a1_plane (P₂) (hP : finrank P₂ = 2) (x₀ ∈ P₂ zulässig)`: dasselbe für jede Ebene durch einen zulässigen Punkt.

Das ist Schritt 1 der Bestandsaufnahme §3. Der Beweis normiert auf `x₀` um (`exists_rebase_pair`), benutzt an der neuen Form die Profilzählung aus E1 (`satzA425_profile`, (Zahl)) und bringt das Ergebnis mit `transp_rebase` und `prodSpan_rebase` zurück. Die Maximalität von ρ und eine generische Wahl werden nicht benutzt.

### 1.6 Generizität als Nichtverschwinden eines Polynoms, R3 (`T425Generic.lean`, `T425Dual.lean`)

- `exists_poly_finrank_ker_le` (Halbstetigkeit): Für eine Familie `T z : V →ₗ W` mit endlichdimensionalem `V` und polynomialen Einträgen (`∀ v f, IsPolyFun (fun z => f (T z v))`) und einen Punkt `z₀` gibt es `G` mit `IsPolyFun G`, `G z₀ ≠ 0` und `dim ker T z ≤ dim ker T z₀`, wo `G z ≠ 0`. `G` ist eine Determinante, eingeschränkt auf ein Komplement des Kerns bei `z₀` und abgebildet auf das Bild.
- **Paar-Koordinaten** `z ∈ K^{2×4}`, `pt z 0 = x₀`, `pt z 1 = x₁` (Ebene `⟨x₀, x₁⟩`):
  - `exists_poly_good (hr : r = 31) (hs : s = 0)`: Es gibt `G` mit `IsNonzeroPolyFun G`, so dass für `G z ≠ 0` der Punkt `x₀` zulässig ist, `x₀, x₁` unabhängig sind und `dim 𝔐(⟨x₀, x₁⟩) = 2` gilt.
  - `a1_of_poly` fügt hinzu: `dim (prodSpan mod 𝓑) = 1`.
- **Geradenkoordinaten** `z = (α, β) ∈ K^{2×4}`, `P₂ = plane α β = ker α ∩ ker β` (Bestandsaufnahme §3 Schritt 2, Geraden `ℙ(P₂^⊥)` von `ℙ(X*)` wie in A1–A3):
  - `exists_poly_good_dual (hr) (hs)`: Es gibt `G` mit `IsNonzeroPolyFun G`, so dass für `G z ≠ 0` gilt: `α, β` sind unabhängig, `dim P₂ = 2`, kein `a_t` verschwindet auf `P₂`, und `dim 𝔐(P₂) ≤ 2`.
  - `exists_admissible_mem_plane [Infinite K]`: Dann enthält `P₂` einen zulässigen Punkt.
  - `a1_of_poly_dual [Infinite K] (hr) (hs)`: Für `G z ≠ 0` gilt zusätzlich `∃ x₀ ∈ P₂` zulässig, `dim 𝔐(P₂) = 2` und `dim (prodSpan P₂ mod 𝓑) = 1`.
  - Hilfsmittel: `finrank_plane`, `exists_dual_pair`, `proj_mem_plane`, `dualMap`, `finrank_ker_dualMap`, `three_le_finrank_ker_dualMap`, `admMap`, `exists_mem_plane_aform_ne_zero`, `isPolyFun_of_affine`, `IsPolyFun.finset_prod`.

Beide `G` sind Polynomfunktionen im Sinn von `YangN3Teil2.IsPolyFun` (Auswertung eines `MvPolynomial`). Mehrere Bedingungen fasst man wie in der Bestandsaufnahme durch Produkte zusammen (`IsNonzeroPolyFun.mul`, `.prod`, über unendlichem `K`).

## 2. Abweichungen von der Prosa

1. **ρ und h werden nicht als basispunktfrei übertragen, sondern aus s und l zurückgewonnen.** Die Fassung (C2 und Bemerkung nach C6) transportiert nur `l` und `dim D`. Die Hypothesen `SatzA425At`, `SatzC425At` aus E1 haben aber auch ρ und h als Voraussetzungen. Ich zeige, dass diese bei Länge 31 durch s und l festliegen: für A über die Profilliste, für C über die Profilliste und Q1 (`satzA425At_iff`, `satzC425At_iff`). Das deckt sich mit der Aussage der Fassung, dass „weder ein alter ρ- noch ein alter h-Wert erhalten bleiben muss“. Es geht aber einen anderen Weg: Die Werte bleiben erhalten, weil sie erzwungen sind.
2. **R3 ohne Spannvektoren, Minoren und Plücker-Koordinaten.** Die Bestandsaufnahme §3 Schritt 2 spannt `P₂` durch die Kontraktionen von `α ∧ β` auf und schreibt die Bedingungen als 29er-Minor und als 31 Plücker-Koordinaten von `α ∧ β ∧ A_t`. Hier kommen beide Bedingungen aus der Halbstetigkeit `exists_poly_finrank_ker_le`, angewandt auf zwei in `(α, β)` lineare Familien:
   - `dualMap z : (μ, c₁, c₂) ↦ ([μ ⊙ a(e_i)] + α_i c₁ + β_i c₂)_i ∈ (F^r/𝓑)⁴`. Für unabhängige `α, β` hat der Kern die Dimension von `𝔐(P₂)` (`finrank_ker_dualMap`), für abhängige ist er mindestens dreidimensional (`three_le_finrank_ker_dualMap`).
   - `admMap z t : (c₀, c₁, c₂) ↦ c₀ α + c₁ β + c₂ a_t`. Diese Abbildung ist injektiv genau dann, wenn `α, β, a_t` unabhängig sind; dann verschwindet `a_t` nicht auf `P₂`.

   Der Zeuge ist derselbe wie in der Bestandsaufnahme: `P₂ = ⟨e₀, w⟩` mit maximalrangigem `w` (`exists_maxRank_completion` aus E1), in Koordinaten einer passenden Basis (`exists_witness_dual`). Die Polynome sind nicht ausgeschrieben, nur ihre Existenz ist formalisiert.
3. **Die R2-Bedingung (Resultante) gehört nicht dazu.** Die Bestandsaufnahme nimmt sie in das Produkt der Polynome auf. Sie gehört zu Satz B bzw. B2 und ist nicht Teil dieses Auftrags.
4. **A1-Struktur nur für s = 0.** `a1_open`, `a1_plane` und R3 sind für den Zweig `D = 0` (Satz A) gebaut. Für B1 (`s = 1`, Profil 5-4b) gilt Schritt 1 nach der Bestandsaufnahme ebenso. Da Satz B nach Q1 entfällt (E1), habe ich das nicht formalisiert.
5. **Die Inzidenzmenge der Paare `(x₀, P₂)` (L1: „beide Projektionen sind dominant“) wird nicht gebraucht.** Die A1-Struktur gilt auf jeder Ebene durch einen zulässigen Punkt, nicht nur generisch (Bestandsaufnahme §3 Schritt 1). Die generische Wahl reduziert sich daher auf das Nichtverschwinden eines Polynoms in den Ebenen- bzw. Geradenkoordinaten.
6. **Körper.** Die Fassung arbeitet in §§6–7.2 über `k = F̄`. Die Sätze hier gelten über jedem Körper, die Neuwahl über jedem unendlichen Körper. E1 wendet die Hypothesen über `GField K 3` an, und das ist unendlich.

## 3. Was fehlt

- Satz A und Satz C selbst (nicht Teil des Auftrags).
- Die explizite Gestalt der Polynome von R3 (Minor, Plücker-Koordinaten, Kontraktionen). Die Halbstetigkeit gibt nur ihre Existenz. Braucht ein späterer Schritt eine bestimmte Form, etwa den Grad oder die rationale Abbildung `[ξ] ↦ 𝔐(ker ξ)` aus A2, muss er sie selbst bauen.
- Die rationale Abbildung `[ξ] ↦ 𝔐(ker ξ)` (A2–A3). Vorhanden sind nur ihre Voraussetzungen: `dim 𝔐(P₂) = 2` und Produktspann eine Gerade auf generischen Geraden (`a1_of_poly_dual`), sowie (T) für Hyperebenen `V ∋ e₀`.
- Die Fassung von `satzC425NF_of_rebase_not_mem` mit Polynom und Unterraum zugleich (siehe §1.4).
- Die A1-Struktur für `s = 1` (siehe §2, Punkt 4).

## 4. Bau und Axiome

Lokal gebaut habe ich mit Lean 4.36.0 und dem gepinnten Mathlib, nach den Schritten des Workflows `erkundung-n2n.yml` für `paket-425`:
- `stage` mit `paket-425-module.txt`;
- `lake build` aller 34 Module: `Build completed successfully`;
- `sorry-check`: `SORRY-COUNT|0`;
- `gen-axioms` und `axiom-report`: `AXIOM-SUMMARY|theorems=1063|nonstandard=0`.

In den fünf neuen Dateien gibt es keine Warnung. Die Kopien unter `lean/YangBounds/` habe ich danach entfernt; `lean/` ist unverändert. Einen Lauf in Actions gibt es erst mit dem Pull Request.

`#print axioms` steht am Ende jeder Datei, für 63 Sätze. Alle 63 hängen genau von `[propext, Classical.choice, Quot.sound]` ab:

| Datei | Sätze mit `#print axioms` |
|---|---|
| `T425Rebase` | `rebase`, `aform_rebase`, `fv_rebase`, `sn1_iff`, `sn1_rebase_iff`, `sn2_rebase`, `quadPolar_rebase`, `exists_matrix_col0`, `exists_matrix_col01` |
| `T425Transporter` | `transp_sup`, `transp_rebase`, `transp_top_rebase`, `prodSpan_rebase`, `prodAll_rebase`, `transp_eq_map`, `finrank_transp_eq`, `finrank_commonKer_eq`, `finrank_transp_pair`, `finrank_commonKer_rebase`, `finrank_Lq_add`, `finrank_Lq_rebase`, `finrank_transp_line`, `ker_mulQ`, `starMap_eq_mulQ` |
| `T425Transfer` | `satzA425_premises`, `satzA425At_iff`, `satzC425_premises`, `satzC425At_iff`, `satzA425At_of_rebase`, `satzC425At_of_rebase`, `satzA425_premises_rebase`, `satzC425_premises_rebase`, `exists_admissible`, `exists_admissible_not_mem`, `exists_rebase`, `exists_rebase_not_mem`, `exists_rebase_pair`, `satzA425At_of_forall_rebase`, `satzC425At_of_forall_rebase`, `satzC425At_of_forall_rebase_not_mem`, `exists_poly_not_mem`, `satzC425At_of_forall_rebase_poly_not_mem`, `satzC425NF_of_rebase_not_mem`, `satzA425NF_of_rebase_poly` |
| `T425Generic` | `finrank_map_eq_of_ker`, `sCore_std_eq`, `a1_base`, `a1_open`, `a1_plane`, `exists_poly_finrank_ker_le`, `ker_pairMap`, `isPolyFun_pairMap`, `exists_poly_good`, `a1_of_poly` |
| `T425Dual` | `pairL_surjective`, `finrank_plane`, `finrank_ker_dualMap`, `three_le_finrank_ker_dualMap`, `exists_mem_plane_aform_ne_zero`, `exists_witness_dual`, `exists_poly_good_dual`, `exists_admissible_mem_plane`, `a1_of_poly_dual` |

Laut `axiom-report` haben die fünf Module zusammen 206 Sätze (27, 74, 27, 34, 44), Hilfssätze eingeschlossen; alle sind STANDARD. Kein eigenes Axiom, kein `native_decide`.

**Namen.** Alle neuen Namen liegen in `YangBounds.T425`, die Dateinamen beginnen mit `T425`. Vor dem Push habe ich `main` eingemischt (Stand `2195f7f`). Unter `paket-425/` gab es dort keine neuen Dateien, also keinen Namenskonflikt.

## 5. Verbrauch

Eine Sitzung, 0 Subagenten, 0 Fremdmodell-Anfragen. Kein Rechenblock über 30 Minuten; der längste war ein vollständiger Bau mit allen Abhängigkeiten.
