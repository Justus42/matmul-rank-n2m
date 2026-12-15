Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „425“, Etappe E1: Gerüst für R_K(⟨4,2,5⟩) ≥ 32

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-425-e1.md`. Die Vorlagen sind:
- `erkundung/chatgpt-425-geschlossene-beweisfassung.md`, im Folgenden „die Fassung“;
- `erkundung/n2n/opus-bestandsaufnahme-lean-425.md`, im Folgenden „die Bestandsaufnahme“;
- `erkundung/n2n/chatgpt-gegenlesung-q1-425.md`, im Folgenden „die Gegenlesung Q1“.

## Lesestand und Startbedingung

**Startbedingung.** Der Auftrag beginnt erst, wenn (Qmin) aus Etappe 5 des Pakets n4 auf `main` liegt. Beim ersten Aufruf lag es nicht dort, und ich habe abgebrochen. Beim zweiten Aufruf hat Justus geschrieben, dass (Qmin) in `erkundung/n2n/lean/paket-n4/N4Short.lean` liegt (Etappe 5, Pull Request #1222) und auch für m = 5 gilt.

Zu diesem Zeitpunkt war #1222 noch nicht gemergt; `main` stand auf `82d2ea0`. Der Lauf von #1222 in Actions war grün, alle vier Pakete. Ich habe meinen Zweig deshalb auf den Kopf von #1222 gesetzt (Commit `c247d30`), nicht auf `main`. Mein Pull Request an `main` zeigt die Dateien von #1222 mit, bis #1222 gemergt ist. Danach bleiben nur meine Dateien im Diff. Von #1222 habe ich keine Datei geändert.

**Gelesen habe ich:**
- `CLAUDE.md` und den Auftrag;
- die Bestandsaufnahme ganz, die Gegenlesung Q1 ganz;
- die Fassung §§2–5 und §8;
- `paket-n4/bericht-etappe-5.md` ganz;
- `N4Short.lean` und `N4Small.lean` ganz;
- von `N4Basis`, `N4Quotient`, `N4Coupling`, `N4Barrier`, `N4Defect`, `N4Branch` die benutzten Aussagen;
- aus dem Hauptbaum `lean/YangBounds/` die Aussagen von `SN1`, `SN2`, `lemma14`, `Lq`, `Hq`, `finrank_Kbar` (`YangN4Haupt`), `removeZeroAlpha` (`YangN3Teil2`), `tensorRank`, `le_tensorRank_iff` (`Basic`) und `rank_four_two_five_ge` (`Statements`);
- von `paket-425` die Bauliste und die Kopfzeilen (Importe, Namensräume) der vorhandenen Dateien, damit keine Namen kollidieren.

**Nicht gelesen habe ich:**
- die Berichte der Etappen 1 bis 4 von n4;
- `paket-425/bericht-etappe-1.md` und `paket-425/bericht-bilinear.md`.

`versuche/` habe ich nach „425“ und „4,2,5“ durchsucht. Die Treffer gehören zu Suchläufen der Stufen 2 und 4, nicht zu Lean. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Alle Punkte des Auftrags sind formalisiert. Fertige Sätze haben kein `sorry` und benutzen nur Standardaxiome. Satz A und Satz C für 5-6b sind benannte Lean-Aussagen. Sie stehen als Hypothesen in der Endaussage, nicht als Axiome. Einen Fehler in der Prosa habe ich nicht gefunden; die Abbruchregel greift nicht.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `E425Profile.lean` | 218 | Profilliste bei m = 5 als Zahlenlemma; Profil einer Normalform für jede maximalrangige Ergänzung; t und q in 5-4b und 5-7; Q1 |
| `E425End.lean` | 269 | Hypothesen Satz A und Satz C (je zwei Stärken); die Profile unter ihren Voraussetzungen; Fallbilanz; Endsatz |

Bauliste: `erkundung/n2n/lean/paket-425-module.txt` hat zwei neue Blöcke hinter den vorhandenen:
1. die Abhängigkeiten aus paket-quadrat, paket-rechteck und paket-n4, in der Bauordnung von `paket-n4-module.txt`, unverändert;
2. die beiden neuen Dateien.

Den Workflow `.github/workflows/erkundung-n2n.yml` habe ich nicht geändert. Er baut den Matrixeintrag `paket-425` und reagiert auf `paket-425/**`, `paket-n4/**` und die Baulisten schon.

Der Endsatz:

```lean
theorem n425_rank_ge (hA : SatzA425.{u}) (hC : SatzC425.{u}) (K : Type u) [Field K] :
    32 ≤ tensorRank K 4 2 5
```

Ausgeschrieben: Gelten die Aussagen `SatzA425` und `SatzC425`, dann hat jede Zerlegung von ⟨4,2,5⟩ über jedem Körper mindestens 32 Terme (`n425_rank`). Dazu kommt die Fassung mit den stärkeren Hypothesen:

```lean
theorem n425_rank_ge_NF (hA : SatzA425NF.{u}) (hC : SatzC425NF.{u}) (K : Type u) [Field K] :
    32 ≤ tensorRank K 4 2 5
```

## 1. Die benannten Hypothesen

Das ist der Teil, den spätere Etappen beweisen müssen. Ich beschreibe ihn deshalb genau.

### 1.1 Die Größen

Alle Hypothesen beziehen sich auf eine Normalform `alg : BilinearAlgorithm F 4 2 5 31` über einem Körper F, wie im Paket n4:
- X = F⁴, Y = F⁵, Länge r = 31;
- der Basispunkt ist x₀ = e₀;
- J = Ψ(e₀, Y) ⊆ F³¹ (`J alg`);
- F_x : Y → F³¹/J ist `starMap alg x`, mit F_{e₀} = 0;
- `Fq alg i` = F_{e_{i+1}} für i = 0, 1, 2.

Die Größen in den Hypothesen sind:

| Zeichen | Lean | Bedeutung |
|---|---|---|
| s = dim D | `finrank F (commonKer alg)` | `commonKer alg` = ⋂_i ker Fq_i = ⋂_x ker F_x (`commonKer_eq_iInf_starMap`) |
| ρ = 3 | `IsGreatest (Set.range fun x => finrank F (LinearMap.range (starMap alg x))) 3` | max_x rk F_x = 3 |
| l | `finrank F (LinearMap.range (Lq alg))` | Yangs L = Fq₀ + Fq₁ + Fq₂ auf Y³ |
| h | `finrank F (LinearMap.range (Hq alg))` | Yangs H, die alternierende Erweiterung von L |

l und h sind in der Standardergänzung (e₁, e₂, e₃) definiert. Nach `range_sumMap_starFamily` und `finrank_skewExt_starFamily` (Etappe 2 von n4) haben sie in jeder Ergänzung von e₀ denselben Wert. s und ρ hängen von keiner Ergänzung ab.

**δ ist nicht Teil der Hypothesen.** δ hängt von der Ergänzung ab, und die Fassung misst es an einer generischen Richtung x₁. Die beiden Sätze `satzA425_profile` und `satzC425_profile` zeigen aber: Unter den Voraussetzungen der Hypothesen hat jede Ergänzung mit maximalem rk F_{w₁} genau die Werte der Fassung (§2.4).

### 1.2 Die Aussagen an einer Normalform

```lean
def SatzA425At (alg : BilinearAlgorithm K 4 2 5 31) : Prop :=
  finrank K (commonKer alg) = 0 →
    IsGreatest (Set.range fun x => finrank K (LinearMap.range (starMap alg x))) 3 →
    (finrank K (LinearMap.range (Lq alg)) = 5 ∧ finrank K (LinearMap.range (Hq alg)) = 8) ∨
      (finrank K (LinearMap.range (Lq alg)) = 6 ∧ finrank K (LinearMap.range (Hq alg)) = 9) →
    False

def SatzC425At (alg : BilinearAlgorithm K 4 2 5 31) : Prop :=
  finrank K (commonKer alg) = 1 →
    IsGreatest (Set.range fun x => finrank K (LinearMap.range (starMap alg x))) 3 →
    finrank K (LinearMap.range (Lq alg)) = 6 →
    finrank K (LinearMap.range (Hq alg)) = 9 →
    False
```

**Satz A** (Fassung §7.1, ρ = 3, δ = 1, D = 0) betrifft die Profile 5-4b = (3,5,8,1) und 5-6b = (3,6,9,1) mit dim D = 0.

**Satz C für 5-6b** (Fassung §7.3) betrifft nur das Profil 5-6b mit dim D = 1. Die Fassung beweist mehr, nämlich dim D ≥ 1 und l = 6, also auch 5-7. Gefordert ist hier nur der Fall, den Q1 offen lässt (Gegenlesung Q1, Tabelle in §5).

### 1.3 Zwei Stärken

**Generische Form** (die Hypothesen des Endsatzes):

```lean
def SatzA425 : Prop :=
  ∀ (K : Type u) [Field K] (alg : BilinearAlgorithm K 4 2 5 31), (∀ t, alg.alpha t ≠ 0) →
    SatzA425At (genAlgR alg)
def SatzC425 : Prop := -- ebenso mit SatzC425At
```

Gefordert ist die Aussage nur an der generischen Normalform `genAlgR alg` über `GField K 3`. Das ist der Körper der rationalen Funktionen in den Einträgen der generischen Matrizen S (4 × 4) und T (2 × 2) aus `RectGeneric`/`SquareGeneric`. Der Basispunkt x₀ = S e₀ ist dort der generische Punkt von X über K. Mehr braucht der Endsatz nicht. Ein Beweis darf alle Eigenschaften von `genAlgR` benutzen, also auch die Ableitung `Dg` und jeden Basiswechsel.

**Normalform-Form** (stärker):

```lean
def SatzA425NF : Prop :=
  ∀ (K : Type u) [Field K] [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31),
    SN1 alg → SN2 alg → QuadPolar alg → SatzA425At alg
def SatzC425NF : Prop := -- ebenso mit SatzC425At
```

Gefordert ist die Aussage an jeder Normalform mit (SN1), (SN2) und (QuadPolar) der Länge 31 über einem unendlichen Körper. `satzA425_of_NF` und `satzC425_of_NF` zeigen, dass sie die generische Form impliziert.

Es sind dieselben Voraussetzungen, die `n4_small_core` aus Etappe 5 bekommt. Wer A oder C an einer beliebigen Normalform beweist, ist damit fertig. Wer nur am generischen Punkt arbeiten kann, beweist die generische Form.

### 1.4 Was die Beweise der Hypothesen leisten müssen (Hinweise, keine Prüfung)

- **Länge genau 31.** Die Hypothesen gelten nur für r = 31. Satz C braucht das (C3: dim Q = 6 ≅ Sym² X̄). Kürzere Längen schließt der Endsatz mit Yangs Satz 2 aus (`rank_four_two_five_ge`, Hauptbaum). Alle anderen Glieder des Gerüsts gelten auch für r ≤ 31.
- **Basispunkt.** ρ und h sind am festen Basispunkt e₀ der Normalform gemessen. s und l sind nach der Bestandsaufnahme §3 basispunktfrei, in Lean ist das nicht gezeigt. Satz C braucht nach der Fassung §7.3 (C2) eine Neuwahl des Basispunkts außerhalb X′. Satz A braucht einen generischen Basispunkt (L1). Beides muss im Beweis der Hypothese geschehen, etwa durch die Umnormierung der Bestandsaufnahme §1.1 (Etappe E3), und die Voraussetzungen s, ρ, l, h müssen dabei übertragen werden.
- **δ und die Ergänzung.** Unter den Voraussetzungen von `SatzA425At` und `SatzC425At` gilt δ = 1 für jede maximalrangige Ergänzung (`satzA425_profile`, `satzC425_profile`). Eine generische Wahl von x₁ kann man also durch jede maximalrangige ersetzen, soweit es um δ geht.
- **Schlussform.** Beide Hypothesen enden auf `False`. Ein Beweis zeigt, dass es keine solche Normalform gibt. Für den Endsatz genügt das.

## 2. Profilliste und Profil einer Normalform (Fassung §3) — `E425Profile.lean`

| Lean | Aussage | Fassung |
|---|---|---|
| `profiles425` | die elf Zeilen (s, ρ, l, h, δ) der Tabelle: 5-1 bis 5-4a, 5-5 und 5-6a mit s = 2; 5-4b und 5-6b je mit s = 0 und s = 1; 5-7 mit s = 1 | Tabelle in §3 |
| `profile425_arith` | aus (Zahl), δ ≤ 2 dim N_U, (S_t), q ≤ 2t, l = ρ + q, h ≤ l + 3 und ρ ≥ 3 bei m = 5 folgt (s, ρ, l, h, δ) ∈ `profiles425` | „Enumeration“, Tabelle |
| `n425_profile` | für jede Ergänzung mit maximalem rk F_{w₁} einer Normalform mit (SN1), (SN2), r ≤ 31 liegt (dim D, rk f₁, rk Lq, rk Hq, δ) in der Liste; dazu (S_t), q ≤ 2t, l = ρ + q, dim U + s = 5, ρ + dim N_U = dim U | §3 |
| `tq_of_profile` | in 5-4b und 5-7: t = 1, q = 2 | Gegenlesung Q1 §2 |
| `isGreatest_starRank_of_max` | ρ = rk f₁ ist das Maximum der Sternränge | — |

**Herkunft der Ungleichungen in `n425_profile`:**
- (Zahl): `n4_count`, Etappe 2;
- h ≤ l + 3 (Yangs (1)): `n4_h_le_l_add_three`;
- (S_t), q ≤ 2t, l = ρ + q: `n4_star`;
- δ ≤ 2 dim N_U: `sCore_le_two_mul_finrank_ker`, Etappe 5;
- ρ ≥ 3: `lemma14` aus dem Hauptbaum mit `isGreatest_starRank_iff`.

Der Beweis von `profile425_arith` schränkt ρ, δ, l, h und s ein und schließt mit `interval_cases` und `omega`.

**Zahlenprobe (nur zur Orientierung, außerhalb von Lean).** Ein Python-Skript hat alle ganzzahligen Lösungen des Systems von `profile425_arith` aufgezählt. Es sind genau die elf Zeilen, mit (t, q) = (1, 2) in 5-4b (beide s) und 5-7 und (t, q) = (2, 3) in 5-6b (beide s).

Ein zweites Skript hat alle Ungleichungen aus `n4_small_arith` (Etappe 5) bei m = 5 eingesetzt: (HK), (SS/SS6), (SI), (Inv), (Tline), (BS), (P5), (Qmin) und die übrigen. Es bleiben genau die drei Fälle der Hypothesen übrig: 5-4b mit s = 0, 5-6b mit s = 0 und 5-6b mit s = 1. Die übrigen Werkzeuge des Pakets n4 ersetzen also weder Satz A noch Satz C. Das Skript ist kein Beweis. Es ist nicht Teil des Pakets.

## 3. Q1 (Bestandsaufnahme §2.4, Gegenlesung Q1 §§3–5) — `E425Profile.lean`

| Lean | Aussage |
|---|---|
| `q1_exclusion` | für jede Ergänzung w (Maximalität nicht nötig) einer Normalform mit (SN1), (SN2), (QuadPolar) bei m = 5: s ≥ 1 und q = 2t widersprechen sich |
| `q1_exclusion_two_one` | die Form der Prosa: s ≥ 1, t = 1, q = 2 widersprechen sich |

Der Beweis folgt der Prosa und benutzt nur vorhandene Glieder:
1. `n4_disjoint` (Etappe 5) gibt bei q = 2t: U_* ⊆ M und ∑_x f_x(U_*) ⊆ I = im f₁. Also ist dim ∑_x f_x(U_*) ≤ ρ. Darin stecken die disjunkten Bilder, ker f̄₂ = ker f̄₃ = M und die Kopplung (C).
2. `n4_quad_min` (Etappe 5) gibt bei s ≥ 1: 10 ≤ dim ∑_x f_x(U_*) + 5.
3. `n4_quotient_ranks` gibt dim U + s = 5, also ρ ≤ dim U ≤ 4.
4. Aus 5 ≤ dim ∑_x f_x(U_*) ≤ ρ ≤ 4 schließt `omega`.

## 4. Fallbilanz und Endsatz (Fassung §8 mit Q1) — `E425End.lean`

`n425_core` gilt für jede Normalform der Länge 31 mit (SN1), (SN2), (QuadPolar), an der `SatzA425At` und `SatzC425At` gelten. Der Beweis wählt eine Ergänzung mit maximalem rk F_{w₁} (`exists_maxRank_completion`), liest die Zeile aus `n425_profile` ab und unterscheidet:

| Profil | s | Fassung (nach Q1) | Lean |
|---|---:|---|---|
| 5-1, 5-2, 5-3, 5-4a, 5-5, 5-6a | 2 | §5 Dreierkette | `kernel_bound`: s + 6 ≤ m + 1 = 6 |
| 5-4b | 0 | §7.1 Satz A | `SatzA425At` |
| 5-4b | 1 | Q1 | `q1_exclusion` (t = 1, q = 2) |
| 5-6b | 0 | §7.1 Satz A | `SatzA425At` |
| 5-6b | 1 | §7.3 Satz C | `SatzC425At` |
| 5-7 | 1 | Q1 | `q1_exclusion` (t = 1, q = 2) |

Die übrigen Sätze in `E425End.lean`:

| Lean | Aussage |
|---|---|
| `satzA425_profile` | s = 0 ⇒ für jede maximalrangige Ergänzung: ρ = 3, δ = 1 und (l, h, t, q) = (5, 8, 1, 2) oder (6, 9, 2, 3) |
| `satzC425_profile` | s = 1, ρ = 3, l = 6 ⇒ h = 9, δ = 1, t = 2, q = 3 |
| `n425_gen` | mit `SatzA425`, `SatzC425`: keine Zerlegung der Länge 31 ohne Nullterme; Aufruf von `n425_core` an `genAlgR` mit `genSN1R`, `genSN2R`, `quadPolar_genAlgR` |
| `n425_rank` | mit `SatzA425`, `SatzC425`: jede Zerlegung über jedem Körper hat Länge ≥ 32 |
| `n425_rank_ge`, `n425_rank_ge_NF`, `n425_yang_plus_one` | dasselbe als Schranke für `tensorRank`; mit den Normalform-Hypothesen; in der Form (4 + 2)·5 + (4 − 3) + 1 |

**Spezialisierung der Normalform auf m = 5, Länge 31** (Punkt 1 des Auftrags). `n425_rank` geht so vor:
1. `removeZeroAlpha` entfernt die Terme mit α_t = 0. Die Länge sinkt dabei auf r′ ≤ r.
2. Yangs Satz 2 (`rank_four_two_five_ge` mit `tensorRank_le`) gibt 31 ≤ r′.
3. Aus r ≤ 31 folgt r′ = 31.
4. `n425_gen` arbeitet an der generischen Normalform `genAlgR` mit m = 5. Neu ist dabei nur das Einsetzen m = 5; alle Glieder aus den Paketen rechteck und n4 sind für beliebiges m formuliert.

## 5. Abweichungen von der Prosa

- **E1 dim D aus (Zahl).** Die Fassung bestimmt dim D über D = ker(N → Q²). Lean liest dim D aus (Zahl) und δ ≤ 2 dim N_U ab, wie in der Bestandsaufnahme §1.2 vorgeschlagen. Das Ergebnis ist dieselbe Tabelle.
- **E2 (S) aus (S_t).** Die Fassung benutzt (S): 2h ≥ 3ρ + l + 2δ. Lean benutzt (S_t), q ≤ 2t und l = ρ + q, woraus (S) folgt.
- **E3 Maximalrangig statt generisch.** Die Fassung wählt x₁ als generische Richtung maximalen Rangs. Lean nimmt irgendeine maximalrangige Ergänzung. Das ist die Stelle aus der Bestandsaufnahme §5, Punkt 2. Für Profilliste, (K5) und Q1 genügt das.
- **E4 (K5) statt Dreierkette.** Für s ≥ 2 benutzt Lean `kernel_bound` (Etappe 1 von n4, über (P_s) und die Zweikernbarriere), nicht die Dreierkette aus §5 der Fassung (Bestandsaufnahme §1.4). Der Auftrag nennt `n4_kernel_bound`. Das ist die Fassung von `kernel_bound` am generischen Punkt, mit derselben Aussage s + 5 ≤ m. Weil `n425_core` an einer beliebigen Normalform arbeitet, rufe ich `kernel_bound` direkt auf.
- **E5 Q1 allgemeiner.** Lean zeigt Q1 für jedes q = 2t und jede Ergänzung, nicht nur für q = 2, t = 1. (Qmin) wird als Ungleichung `n4_quad_min` benutzt (Etappe 5, Abweichung A2 dort).
- **E6 Satz C eingeschränkt.** Die Hypothese verlangt Satz C nur für 5-6b mit dim D = 1 (s = 1, ρ = 3, l = 6, h = 9), nicht für alle s ≥ 1 mit l = 6. So steht es im Auftrag. h = 9 folgt aus den anderen Voraussetzungen (`satzC425_profile`) und steht nur der Lesbarkeit halber dabei.
- **E7 Hypothesen ohne δ, mit festem Basispunkt.** Siehe §1.1 und §1.4.
- **E8 Länge.** Die Fassung schließt nur die Länge 31 aus und beruft sich für kürzere auf Yangs Satz 2. Lean macht es ebenso, mit dem Satz aus dem Hauptbaum.

## 6. Was fehlt

Nichts aus dem Ziel des Auftrags fehlt. Offen bleiben die Hypothesen selbst:
- Satz A (Etappen E3 bis E6 der Bestandsaufnahme, mit Satz Z und der bilinearen Schranke);
- Satz C für 5-6b (Etappe E2).

Aussagen- und Lösungsdatei sowie die Comparator-Konfiguration gehören zu Etappe E7 und sind nicht Teil dieses Auftrags.

## 7. Bau und Axiome

Gebaut habe ich lokal mit Lean v4.36.0 und dem Mathlib-Cache, wie der Workflow, mit der Bauliste `paket-425-module.txt`:
1. `erkundung_pakete.py stage`;
2. `lake build` für die 29 gelisteten Module: die 6 vorhandenen Dateien von paket-425, 21 Abhängigkeiten, 2 neue Dateien;
3. `sorry-check`;
4. `gen-axioms` und `axiom-report`.

Das Werkzeug `elan` konnte die Toolchain nicht von `release.lean-lang.org` laden, weil der Host in dieser Sitzung gesperrt ist. Ich habe dieselbe Toolchain v4.36.0 von den GitHub-Releases von `leanprover/lean4` geladen und mit `elan toolchain link` eingebunden.

Ergebnis:
- Bau erfolgreich, `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=857|nonstandard=0`, für `E425Profile` 42 und für `E425End` 28 Sätze einschließlich der Hilfssätze;
- keine Warnung aus den beiden neuen Dateien.

Die Kopien unter `lean/YangBounds/` habe ich danach entfernt; `lean/` ist unverändert. Ein Lauf in Actions startet mit dem Pull Request.

`#print axioms` am Ende der beiden Dateien:

| Satz | Axiome |
|---|---|
| `profile425_arith` | propext, Quot.sound |
| `tq_of_profile`, `n425_profile`, `isGreatest_starRank_of_max`, `q1_exclusion`, `q1_exclusion_two_one` | propext, Classical.choice, Quot.sound |
| `satzA425_of_NF`, `satzC425_of_NF`, `satzA425_profile`, `satzC425_profile` | propext, Classical.choice, Quot.sound |
| `n425_core`, `n425_gen`, `n425_rank`, `n425_rank_ge`, `n425_rank_ge_NF`, `n425_yang_plus_one` | propext, Classical.choice, Quot.sound |

Kein `sorry`, kein eigenes Axiom, kein `native_decide`, kein `decide`. Die Hypothesen `SatzA425`, `SatzC425`, `SatzA425NF` und `SatzC425NF` sind Definitionen vom Typ `Prop`. Sie erscheinen in den Sätzen als Voraussetzungen und nicht in den Axiomlisten.

## 8. Verbrauch

0 Subagenten, 0 Fremdmodell-Anfragen. Kein Rechenblock dauerte länger als 30 Minuten:
- Der längste Lauf war der erste Bau der Abhängigkeiten aus dem Hauptbaum und den Paketen.
- Die beiden neuen Dateien bauen in je etwa 3 Sekunden.
- Die Python-Zählungen liefen unter einer Minute.

Die Etappe kam auf 487 Zeilen Lean in zwei Dateien. Die Bestandsaufnahme §4 hatte 700 bis 1 000 geschätzt. Kürzer fiel sie aus, weil (Qmin), die Kopplung und die disjunkten Bilder aus Etappe 5 von n4 fertig vorlagen.
