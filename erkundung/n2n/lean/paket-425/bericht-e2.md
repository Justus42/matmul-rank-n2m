Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „425“, Etappe E2: Satz C für 5-6b

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-425-e2.md`. Die Vorlagen sind:
- `erkundung/chatgpt-425-geschlossene-beweisfassung.md`, im Folgenden „die Fassung“, vor allem §7.3 (C1–C6);
- `erkundung/n2n/chatgpt-gegenlesung-q1-425.md` §5, im Folgenden „Q1“;
- `erkundung/n2n/opus-bestandsaufnahme-lean-425.md`, im Folgenden „die Bestandsaufnahme“;
- `bericht-e1.md` und `bericht-e3.md` mit den zugehörigen Lean-Dateien, im Folgenden „E1“ und „E3“.

## Lesestand und Startbedingung

**Startbedingung.** E3 (`bericht-e3.md`, `T425*.lean`) liegt auf `main`. Der Zweig startet auf `main` bei `6119200` (Merge von #1236). Vor dem Push habe ich `main` noch einmal geholt. Dort lag inzwischen auch E4 (`A425.lean`, `bericht-e4.md`) bei `fe87577`. Ich habe `main` eingemischt; das Ergebnis steht in §4.

**Gelesen habe ich:**
- `CLAUDE.md` und den Auftrag;
- `bericht-e1.md` und `bericht-e3.md` ganz;
- die Fassung §§1–8, darin §7.3 ganz;
- Q1 §5 in Teilen;
- die Bestandsaufnahme §§1–3;
- `E425End.lean` ganz;
- `N4Quadric.lean` ganz (`QuadPolar`, `quadric_injective`);
- aus `T425Transporter.lean`, `T425Transfer.lean` und `T425Rebase.lean` die Signaturen und die Beweise, die ich benutze;
- aus `paket-n4/` und `paket-rechteck/` die Definitionen, die ich benutze: `skewSpace`, `skewExt`, `sumMap`, `Fq`, `Lq`, `Hq`, `J`, `π`, `SN1`, `SN2` (`YangN4Haupt`), `starMap`, `commonKer`, `avecsR`, `aform`, `bmap`, `psi_nonsing_R`.

Nach dem Einmischen von `main` habe ich aus `A425.lean` den Kopf und den Abschnitt `Final` gelesen und aus `bericht-e4.md` den Anfang.

**Nicht gelesen habe ich:** die Fassung §9, die B-Dateien `B425*.lean`, `Z425*.lean`, `T425Generic.lean` und `T425Dual.lean` über ihre Kopfzeilen hinaus. Der Beweisweg unten braucht sie nicht.

`versuche/` habe ich nach „425“, „Satz C“ und „Koszul“ durchsucht, allerdings erst nach der Lean-Arbeit und nicht vorher, wie Regel 7 es verlangt. Der einzige Treffer zur Koszul-Algebra ist `V-K1-koszul-kette-untere-schranke.md`. Er gehört zur Steigungsabrechnung für ⟨3,2,m⟩ und betrifft diese Etappe nicht. Die übrigen Treffer gehören zu Suchläufen der Stufen 2 und 4, nicht zu Lean. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Für die Hypothese `SatzC425` aus `E425End.lean` liegt jetzt ein Lean-Beweis vor, in der generischen Form und in der stärkeren Normalform-Form `SatzC425NF`. Beide Formen sind in den Endsatz eingesetzt:

```lean
theorem satzC425NF_holds : SatzC425NF.{u}
theorem satzC425_holds : SatzC425.{u}
theorem n425_rank_ge_of_satzA (hA : SatzA425.{u}) (K : Type u) [Field K] :
    32 ≤ tensorRank K 4 2 5
```

Der Endsatz hat damit nur noch `SatzA425` als Hypothese, wie der Auftrag es verlangt.

Weil E4 inzwischen auf `main` liegt und `SatzA425` liefert (`A425.satzA425`), habe ich die beiden Hälften zusätzlich in einer kurzen Datei zusammengesetzt. Dieser Satz hat keine Hypothese mehr:

```lean
theorem n425_rank_ge_final (K : Type u) [Field K] : 32 ≤ tensorRank K 4 2 5
```

Er hängt an E4 genauso wie an dieser Etappe. Beide sind ungeprüft.

Fertige Sätze haben kein `sorry` und benutzen nur Standardaxiome. Einen Fehler in der Prosa habe ich nicht gefunden; die Abbruchregel greift nicht.

Der Beweis geht den Weg C1–C6 der Fassung, aber abgekürzt (§2). Er braucht keine Untergrenze h = 8 + dim⟨M⟩, nur h ≥ 10. Der Widerspruch kommt aus h = 9, und das liefert E3 am neuen Basispunkt.

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `C425Koszul.lean` | 366 | Polynomalgebra zu C4–C6: Koszul-Abbildung, Rang des Koszul-Teils, Minoren, Teilbarkeit |
| `C425Satz.lean` | 644 | Rückkehrabbildung, Quadrikenraum, ψ, C1–C6 am guten Basispunkt, X′ ≠ X, Satz C, Endsatz mit Satz A als Hypothese |
| `C425End.lean` | 46 | Endsatz ohne Hypothese (mit E4) |

Alle drei Dateien liegen im Namensraum `YangBounds.C425`. `C425Koszul.lean` importiert nur Mathlib. `C425Satz.lean` importiert `T425Transfer` und `C425Koszul`, `C425End.lean` dann `A425` und `C425Satz`. Die Bauliste `paket-425-module.txt` hat am Ende einen neuen Block „Etappe E2“ mit diesen drei Zeilen. Vorhandene Zeilen und Dateien habe ich nicht geändert, den Workflow auch nicht.

## 1. Der Beweis

Bezeichnungen wie in E3: `alg : BilinearAlgorithm K 4 2 5 r` ist eine Normalform mit Basispunkt e₀. Weiter sind:
- u = a(e₀) (`uvec`);
- 𝓑 = b(Y) (`Bsp`);
- J = u ⊙ 𝓑;
- 𝔐(X) = {μ : μ ⊙ a(X) ⊆ 𝓑} (`transp alg ⊤`).

D ist der gemeinsame Kern der F_i (`commonKer`), und nach E3 ist dim D = dim 𝔐(X) (`finrank_commonKer_eq`). Die Bezeichnungen der Polynome: X̄ = ⟨x̄₁, x̄₂, x̄₃⟩, und `MvPolynomial (Fin 3) K` hat die Variablen `X 0`, `X 1`, `X 2` für x̄₁, x̄₂, x̄₃. ℓ(w) = Σ w_k X_k (`lin`).

**Schritt 1: Rückkehrabbildung** (`retE`, prose §4.1). Zu μ ∈ 𝔐(X) gibt es genau eine lineare Abbildung E : X → Y mit b(E x) = μ ⊙ a(x). Für μ ≠ 0 ist E injektiv (`retE_injective`, aus (SN)), und E e₀ liegt in D (`retE_single_zero_mem`). Ist y′ ∉ E X, so ist Y = E X ⊕ F y′ (`exists_decomp`).

**Schritt 2: ψ** (`psi`, C3). Für ein Polynom p setze ich ψ(p) = [μ ⊙ p(a)] in F^r/J. Dabei ist p(a) die Auswertung an den Vektoren a(e₁), a(e₂), a(e₃) (`evA`, `psi0`). Dann gilt:
- F_i(E(ι w)) = ψ(X_i · ℓ(w)) für den Lift ι : F³ → X, w ↦ (0, w) (`Fq_retE`);
- ψ ist auf Sym² X̄ injektiv, wenn u ⊙ b(y′) ∉ 𝔔(μ) gilt (`psi_utPoly_injective`). Dabei ist 𝔔(μ) = ⟨μ ⊙ a(x) ⊙ a(x′)⟩ (`quadSp`). Der Beweis: Liegt μ ⊙ p(a) in J = u ⊙ 𝓑, so zerlege ich das Urbild mit Schritt 1 in E X ⊕ F y′. Der Anteil von y′ muss verschwinden, sonst läge u ⊙ b(y′) in 𝔔(μ). Dann folgt aus (QuadPolar) (`quadric_injective`) und μ ≠ 0, dass p = 0 ist. Sym² X̄ ist dabei der Raum der quadratischen Formen in X_0, X_1, X_2 (`utPoly`, sechs Koeffizienten).
- ψ(Sym² X̄) ⊆ im L (`range_psi_utPoly_le`). Bei dim im L ≤ 6 folgt Gleichheit (Dimension 6).

**Schritt 3: C1–C6 am guten Basispunkt** (`ten_le_finrank_Hq`). Vorausgesetzt sind (SN1), (SN2), (QuadPolar), dim D ≤ 1, l ≤ 6, μ ∈ 𝔐(X) mit μ ≠ 0, y′ ∉ E X und u ⊙ b(y′) ∉ 𝔔(μ). Die Behauptung ist h = rk H ≥ 10.

Wegen im ψ = im L gibt es Quadriken q_j ∈ Sym² X̄ mit F_j(y′) = ψ(q_j). Auf dem Teilraum ι(F³) ⊕ F y′ von Y ist H dann gleich ψ³ ∘ kosz q (`Hq_modelIn`). Dabei ist `kosz q` die Koszul-Abbildung
(F³ × F)³ → (Polynome)³ mit den Termen X_j · ℓ(w) + a · q_j.
ψ³ ist auf dem Bild injektiv, weil alle Terme in Sym² X̄ liegen. Aus h ≤ 9 folgt also rk kosz q ≤ 9.

Jetzt kommt die Algebra (`exists_lin_of_finrank_kosz_le` in `C425Koszul.lean`):
- Der reine Koszul-Teil (a = 0) hat Rang 8: Sein Kern ist die Gerade der trivialen Syzygie (`eight_le_finrank_kosz_inclW`).
- Er liegt im Kern von π_X : (p_i) ↦ Σ X_i p_i (`piX_kosz_inclW`).
- Also hat π_X ∘ kosz q höchstens Rang 1 (`finrank_add_le_of_comp_eq_zero`).
- Die drei Minoren X_i q_j − X_j q_i liegen im Bild von π_X ∘ kosz q (`minor_mem_range`). Liegen sie auf einer Geraden ⟨c⟩, so gibt die Syzygie X₂ m₀₁ − X₁ m₀₂ + X₀ m₁₂ = 0 die Gleichung (γ₀₁ X₂ − γ₀₂ X₁ + γ₁₂ X₀) · c = 0. Weil der Polynomring nullteilerfrei ist, verschwinden alle Minoren (`minors_eq_zero_of_finrank_le_one`).
- Aus X₀ q₁ = X₁ q₀ und X₀ q₂ = X₂ q₀ folgt q_i = X_i · v mit linearem v = ℓ(w) (`exists_lin_of_minors`, X₀ ist prim).

Mit q_i = X_i ℓ(w) ist F_i(y′ − E ι w) = 0 für alle i. Also liegt y′ − E ι w in D. Es ist linear unabhängig von E e₀, weil y′ ∉ E X gilt. Damit ist dim D ≥ 2, im Widerspruch zu dim D ≤ 1.

**Schritt 4: X′ ≠ X** (`xPrime_ne_top`, C2). Setze X′ = {x : a(x) ⊙ b(y′) ∈ 𝔔(μ)} (`xPrime`). Wäre X′ = X, so lägen alle a(x) ⊙ b(y) in 𝔔(μ), mit Schritt 1 für y = E x′ + c y′. Der Raum dieser Produkte (`prodAll`) hat nach E3 die Dimension l + 5 = 11 (`finrank_Lq_add`). Dagegen ist dim 𝔔(μ) ≤ 10, weil 𝔔(μ) von den zehn Produkten μ ⊙ a(e_i) ⊙ a(e_j) mit i ≤ j aufgespannt wird (`finrank_quadSp_le`).

**Schritt 5: Satz C** (`satzC425NF_holds`). Ich benutze die Schnittstelle `satzC425NF_of_rebase_not_mem` aus E3. Sie verlangt für jede Normalform mit (SN1), (SN2), (QuadPolar), s = 1, l = 6 einen echten Teilraum V von X mit folgender Eigenschaft: An jedem Basispunkt S e₀ ∉ V mit (SN1) entsteht ein Widerspruch.

Zu einer solchen Normalform wähle ich μ ≠ 0 in 𝔐(X), das wegen dim 𝔐(X) = s = 1 existiert. Dann wähle ich y′ ∉ E X; das existiert, weil dim E X = 4 < 5. Als V nehme ich X′ (Schritt 4). Am neuen Basispunkt gilt:
- s = 1, ρ = 3, l = 6 und h = 9 (`satzC425_premises_rebase`);
- μ bleibt ein voller Multiplikator (`transp_top_rebase`);
- y′ liegt nicht in E X;
- u′ ⊙ b(y′) liegt nicht in 𝔔(μ), weil S e₀ ∉ X′ und der Quadrikenraum der neuen Form in 𝔔(μ) liegt.

Schritt 3 gibt dort h ≥ 10, im Widerspruch zu h = 9.

**Schritt 6: Einsetzen.** `satzC425_holds := satzC425_of_NF satzC425NF_holds`. Weiter gilt `n425_rank_ge_of_satzA hA K := n425_rank_ge hA satzC425_holds K`, ebenso in der Normalform-Form (`n425_rank_ge_of_satzA_NF`). In `C425End.lean` steht `n425_rank_ge_final K := A425.n425_rank_ge_of_C satzC425_holds K`, dazu die Fassung für ein einzelnes Verfahren (`n425_rank_final`) und die Form „Yang plus eins“ (`n425_yang_plus_one_final`).

## 2. Abweichungen von der Prosa

1. **Untergrenze statt Formel für h.** Die Fassung §7.3 rechnet h = 8 + dim⟨M⟩ aus und führt das mit Yangs (1) zum Widerspruch. Ich zeige nur h ≥ 10 am guten Basispunkt (Schritt 3). Den Widerspruch liefert h = 9 aus den E3-Prämissen (`satzC425_premises_rebase`). Yangs (1) brauche ich nicht.
2. **Keine volle Identifikation Q ≅ Sym² X̄.** Ich zeige nur, dass ψ auf Sym² X̄ injektiv ist und sein Bild in im L liegt. Bei l ≤ 6 folgt im ψ = im L. Mehr braucht Schritt 3 nicht.
3. **Koszul-Algebra elementar.** Statt der Exaktheit des Koszul-Komplexes benutze ich drei Dinge: den Rang 8 des reinen Koszul-Teils, die Syzygie der Minoren und die Primalität von X₀. Den Kern des Koszul-Teils bestimme ich durch Auswertung an 0/1-Punkten statt durch Koeffizientenvergleich.
4. **Satz C nur für 5-6b.** Wie in E1 ist `SatzC425` nur der Fall, den Q1 offenlässt (s = 1, ρ = 3, l = 6, h = 9). Schritt 3 selbst verlangt nur dim D ≤ 1 und l ≤ 6.
5. **Neuer Endsatz in eigener Datei.** Der Auftrag wünscht, dass `n425_rank_ge` nur noch `SatzA425` als Hypothese hat. `E425End.lean` kann `C425Satz.lean` nicht importieren, ohne einen Importzyklus zu erzeugen, und gehört nicht zu dieser Etappe. Deshalb steht der Endsatz als `n425_rank_ge_of_satzA` in `C425Satz.lean`. `n425_rank_ge` in `E425End.lean` ist unverändert.
6. **Zusatz über den Auftrag hinaus.** `C425End.lean` setzt E4 und E2 zusammen (§4). Der Auftrag nennt das nicht, weil E4 bei seiner Abfassung noch nicht auf `main` lag.

## 3. Was fehlt

Für die Etappe nichts. `SatzA425` war hier Hypothese; E4 liefert dafür einen eigenen Lean-Beweis (`A425.satzA425`), den ich nur in `C425End.lean` benutze und nicht geprüft habe.

## 4. Bau, Axiome, Einmischen von `main`

**Einmischen.** Beim Einmischen von `main` (`fe87577`) gab es einen Konflikt in `paket-425-module.txt`: E4 und E2 hatten je einen Block ans Ende gesetzt. Ich habe beide Blöcke behalten, E4 zuerst. Namenskonflikte gibt es nicht. E4 liegt in `YangBounds.A425`, diese Etappe in `YangBounds.C425`, und die Dateinamen sind verschieden.

**Bau.** Gebaut habe ich lokal mit den Schritten des Workflows `erkundung-n2n.yml` für `paket-425`, mit Lean v4.36.0 und dem gepinnten Mathlib-Stand aus dem Cache:
1. `stage`;
2. `lake build` der 40 Module der Liste;
3. `sorry-check`;
4. `gen-axioms`, dann `lake env lean`;
5. `axiom-report`.

Ergebnis:
- Bau erfolgreich, ohne Warnungen in den neuen Dateien;
- `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=1272|nonstandard=0`.

Die Kopien unter `lean/YangBounds/` habe ich danach wieder entfernt; `lean/` ist unverändert. Den Lauf in Actions stößt der Pull Request an.

**`#print axioms`** (aus dem Axiomenbericht, Auswahl):

| Satz | Axiome |
|---|---|
| `C425.exists_lin_of_finrank_kosz_le` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.psi_utPoly_injective` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.ten_le_finrank_Hq` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.xPrime_ne_top` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.satzC425NF_holds` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.satzC425_holds` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.n425_rank_ge_of_satzA` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.n425_rank_ge_of_satzA_NF` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.n425_rank_final` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.n425_rank_ge_final` | `propext`, `Classical.choice`, `Quot.sound` |
| `C425.n425_yang_plus_one_final` | `propext`, `Classical.choice`, `Quot.sound` |

Kein `sorry`, kein eigenes Axiom, kein `native_decide`. `decide` kommt einmal vor, in `exists_pair`, für eine Aussage über `Fin 4` und `Fin 10`.

## 5. Verbrauch

- eine Sitzung;
- keine Subagenten;
- keine Fremdmodell-Anfragen;
- kein Rechenblock über 30 Minuten (der längste war der Vollbau, rund 2 Minuten mit Cache).
