# Bericht S12-07: (E1) und Nebenfall |Y| = 29 in Lean

> Dieser Bericht setzt keinen Status und enthält kein Prüfurteil. Maßgeblich ist der Lauf in GitHub Actions auf `stufe12` mit dem Axiom-Bericht (Protokoll Abschnitt 5). Den Status setzt nur der Orchestrator.

- Auftrag: S12-07, Stufe 12, Runde 2, Punkt 3 des Tors, Auftrag C aus Abschnitt 15.2 von `lean/prosa/s12_328_bauplan.md`. Rolle: Formalisierer.
- Zweig: `claude/project-thread-urx127`, aus `stufe12` bei `cf4f875`. Pull Request an `stufe12`.
- Gelesen: `CLAUDE.md`; `PROTOKOLL.md` Abschnitt 3 (Stufe 6, Regeln „Aussagen ändern“ und „Lücken“; Stufe 12); `STATUS.md` (Abschnitt „Stand“); `LOG.md` (Einträge zur Stufe 12); Dateiliste von `versuche/` (keine Datei zu Stufe 12 oder zum Raum D); Bauplan Abschnitte 0 bis 6.3 (bis Schritt 5.8), 9, 15; `palomar/ANFORDERUNGEN.md` (Abschnitte A bis D, auszugsweise); in `lean/YangBounds/`: `Fam3K3.lean` ganz, die Satzköpfe von `Fam3K1.lean`, `Fam3K2.lean`, `Fam3Spaces.lean`, `Fam3Kpp.lean`, `Fam3Restfall.lean`, `Fam3Kern.lean`, `FamBasics.lean` (`scaled_basics_gen`), `FamBrent.lean` (`brent_groups_gen`), die Definitionen in `FamDefs.lean`, `K327Defs.lean`, `S8KppAnwendung.lean` (`f0N`), `S4BedingterAusschluss.lean` (`Kprime`, `Jspace`, `cVec`), `K327Decomp.lean` (`decomp_W_Theta_eq_zero`), `K327SatzG.lean` (`satzG_mem_Yset`, `satzG_finrank_kOn`); `lean/Axioms.lean`, `.github/scripts/lean_report.py`.
- Nicht gelesen: `erkundung/` (auch nicht `astra-erweiterung-4/`), `archiv/`, `pruefvermerke/`.
- Eingeblendet waren der Index des Projektgedächtnisses und drei Einzeleinträge (`lean-yang-bounds`, `git-regeln`, `lean-build-cloud`). Benutzt habe ich daraus nur den Hinweis, die Toolchain über die GitHub-Releases zu laden. Ins Gedächtnis geschrieben habe ich nichts.
- Keine Subagenten, kein Fremdmodell.

## 1. Ergebnis

| Satz | Datei | Wortlaut | Lokaler Axiom-Bericht |
|---|---|---|---|
| L-07 `YangBounds.R328.e1` | `lean/YangBounds/R328E1.lean` | wörtlich nach Bauplan 9.3 | `propext`, `Classical.choice`, `Quot.sound` |
| L-08 `YangBounds.R328.nebenfall_Y29` | `lean/YangBounds/R328E1.lean` | wörtlich nach Bauplan 9.3 | `propext`, `Classical.choice`, `Quot.sound` |

Kein `sorry`, kein eigenes Axiom, kein `native_decide`. Lokal gebaut mit Lean 4.36.0 und Mathlib `fc4f59e` (Cache von `cache.mathlib.org`), `lake build` des ganzen Projekts grün, `#print axioms` lokal wie in der Tabelle. Maßgeblich ist der Lauf in Actions (Nummern in der Meldung an den Orchestrator und im Pull Request).

**Wortlaut.** Beide Sätze stehen zeichengleich wie in Abschnitt 9.3 des Bauplans:

```lean
theorem e1 {m r : ℕ} (alg : BilinearAlgorithm K 3 2 m r) (hs : Scaled alg)
    (hY : (Yset alg).card + 1 = 2 * finrank K (Kprime alg)) :
    finrank K (V0 alg) ≤ 1

theorem nebenfall_Y29 (alg : BilinearAlgorithm K 3 2 8 39) (hs : Scaled alg)
    (h2 : YangN3Teil3.SN2 alg) (hf : FiberProp alg) (hY : (Yset alg).card = 29) : False
```

Kein Wortlaut geändert. Keine Lücke gefunden: Jeder Schritt von Abschnitt 5.2 und 5.3 des Bauplans ging in Lean durch, wie er dasteht.

## 2. Aufbau der Datei

Die Sätze nennen nur vorhandene Definitionen. Was der Beweis aus (D1) bis (D4) braucht, steht als `private` Hilfssätze in der Datei (Bauart von `Fam3.k3`). `R328Defs.lean` und `R328D.lean` werden nicht importiert; importiert werden nur `Fam3K1`, `Fam3K2`, `Fam3K3`, `Fam3Spaces`, `Fam3Kpp`.

| Hilfssatz (privat) | Inhalt | Bauplan |
|---|---|---|
| `lv`, `cl` | ℓ_λ = λ_1a_1 + λ_2a_2, c_λ = λ_1c_1 + λ_2c_2 | 1.3 |
| `lv_mul_mem_J`, `V0_mem` | für h ∈ D_N ist ℓh ∈ J; für v ∈ V_0 sind v und ℓv in D_N | (D2.1), (D3.1) |
| `exists_piT` | eine lineare Abbildung P : K^r → K^r, die auf J mit π (`Fam3.piJ`) übereinstimmt | – (Technik) |
| `c_on_Y` | t ∈ Y genau dann, wenn c_1(t) = c_2(t) = 0 | (T1) |
| `d1_aux` | D := {(u, s) ∈ K′ × K′ : b_0u − s verschwindet auf Y} hat dim D + |Y| = 2·dim K′ | (D1), Schritte (6.1), (6.2) von `Fam3.k3` |
| `u_mem`, `s_mem` | u, s ∈ K′ für h ∈ J mit ℓh ∈ J | (D2.2), (D2.3) |
| `G_eq` | b_0u − s = c·(π(h) + b_0h) | (D2.4) |
| `d3_eq` | c²h = c·u + ℓ·G(F(h)) − G(F(ℓh)) | (D3.1) |
| `d4_aux` | λ ≠ 0, h ∈ J, ℓh ∈ J, c²h = 0 ⇒ h = 0 | (D4.1), (D4.2) |

**Technik zu π.** `Fam3.piJ` ist nur auf dem Unterraum J erklärt. Statt mit Elementen von J zu rechnen, nimmt der Beweis eine lineare Fortsetzung P = piJ ∘ g, wobei g eine Linksinverse der Inklusion J → K^r ist (`LinearMap.exists_leftInverse_of_injective`). Nur die Werte von P auf J gehen in die Aussagen ein (Hilfssätze `u_mem`, `s_mem` setzen h ∈ J und ℓh ∈ J voraus). Die Gleichungen (D2.4) und (D3.1) werden damit reine Ringrechnungen in K^r mit P(h), P(ℓh), P(ℓℓh) als Unbestimmten; sie brauchen weder (SC) noch eine Voraussetzung an h.

## 3. Beweis von `e1` (Bauplan 5.2)

Aus `d1_aux` und der Voraussetzung folgt dim D = 1. Für λ ∈ K² schreibe F_λ(h) = (u, s) wie im Bauplan. Zwei allgemeine Schritte:

- `hFD`: Für h ∈ D_N liegt F_λ(h) in D ((D2): `u_mem`, `s_mem`, `G_eq` und c = 0 auf Y).
- `hkey`: Ist λ ≠ 0, v ∈ V_0, F_λ(v) = 0 und G(F_λ(ℓv)) = 0, dann v = 0 ((D3) mit `d3_eq`, dann (D4) mit `d4_aux`).
- `hbound`: Gilt für ein λ ≠ 0 die Voraussetzung „F_λ(v) = 0 ⇒ G(F_λ(ℓv)) = 0“ für alle v ∈ V_0, dann ist v ↦ F_λ(v) eine injektive lineare Abbildung V_0 → D, also dim V_0 ≤ dim D = 1.

Fall A (G verschwindet auf D): λ = (1, 0); F_λ(ℓv) ∈ D nach `hFD` (ℓv ∈ D_N), also G(F_λ(ℓv)) = 0.

Fall B (G(d)(z) ≠ 0 für ein d ∈ D): z ∉ Y, weil G(d) auf Y verschwindet; also (c_1(z), c_2(z)) ≠ (0, 0) und λ := (c_2(z), −c_1(z)) ≠ 0 mit c_λ(z) = 0. Für h ∈ D_N ist F_λ(h) = μ·d (`finrank_eq_one_iff_of_ne_zero'`), und an der Stelle z gibt `G_eq` μ·G(d)(z) = 0, also μ = 0. Damit ist F_λ(ℓv) = 0 für v ∈ V_0, und `hbound` greift.

Gegenüber dem Bauplan ist nur die Ordnung anders: Im Fall B schließt der Bauplan V_0 = 0, die Datei schließt über dieselbe Injektivität dim V_0 ≤ 1. Das ist schwächer als V_0 = 0, reicht aber für den Wortlaut und spart einen zweiten Abschluss.

## 4. Beweis von `nebenfall_Y29` (Bauplan 5.3, (N1.1))

Aus Stufe 11 mit k = 1: `Fam3.spaces_fam3 1` (dim K′ = 15, Fall 1 oder Fall 2), `Fam3.kpp_fam3 1` (dim K″ = dim K′ + dim J³_0), `Fam3.k1` Teil 4 (K″ ist ein 𝒜-Modul) und `Fam3.k2` (78 ≤ 2·dim K″ + |Y|).

- Fall 1: dim V_0 = 2 und |Y| + 1 = 30 = 2·dim K′; `e1` gibt dim V_0 ≤ 1. Widerspruch.
- Fall 2: dim J³_0 = 9, dim K″ = 24, und 78 ≤ 48 + 29 ist falsch.

Lean-Hinweis: Die Sätze der Stufe 11 sind für Verfahren der Länge 24k + 15 für ⟨3,2,5k+3⟩ formuliert. Mit k = 1 nimmt Lean das Verfahren für ⟨3,2,8⟩ der Länge 39 ohne Umwandlung an; damit `omega` die Größen als dieselben erkennt, stehen die gebrauchten Gleichungen noch einmal mit dem Typ für 8 und 39 da (`hKp'`, `hkpp'`, `hV'`, `hJ'`).

## 5. Weitere Dateien

- `lean/Axioms.lean`: eine Zeile `public import YangBounds.R328E1` und ein eigener Block mit `#print axioms` für beide Sätze.
- `.github/scripts/lean_report.py`: zwei Zeilen in `MAIN_THEOREMS` (L-07, L-08), damit der Axiom-Bericht in Actions beide Sätze einzeln ausweist. Die Liste `SKELETON_328` kommt nach Bauplan 15.2 Punkt 5 erst mit dem Gerüst.

Sonst ist keine Datei geändert.

## 6. Hinweise ohne Urteil

- Die Gegenprobe mit dem Rechner hat nach Angabe des Orchestrators (D3) an keinem Vektor geprüft. In dieser Datei ist (D3) eine Ringidentität in K^r (`d3_eq`), von Lean ohne Voraussetzung an h nachgerechnet. Daraus folgt nichts über den Status.
- (D4) wird hier nur für h ∈ J mit ℓh ∈ J gebraucht und bewiesen, nicht für ganz D_N als Satz; der Satz L-04 ist Sache von Auftrag A.
