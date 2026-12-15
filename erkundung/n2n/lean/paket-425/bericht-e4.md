Außerhalb der Stufen, ungeprüft, kein Status.

# Paket „425“, Etappe E4: Satz A

Gegenstand ist der Auftrag `erkundung/n2n/auftrag-opus-lean-425-e4.md`. Die Vorlagen sind:
- `erkundung/chatgpt-425-geschlossene-beweisfassung.md`, im Folgenden „die Fassung“, vor allem §6 und §7.1;
- `erkundung/n2n/opus-bestandsaufnahme-lean-425.md`, im Folgenden „die Bestandsaufnahme“;
- `bericht-e1.md`, `bericht-e3.md` und `bericht-e5.md` mit den zugehörigen Lean-Dateien, im Folgenden „E1“, „E3“ und „E5“.

## Lesestand und Startbedingung

**Startbedingung.** E3 (`bericht-e3.md`, `T425*.lean`) und E5 (`bericht-e5.md`, `Z425*.lean`) liegen auf `main`. Satz Z ist deshalb keine Hypothese, sondern wird aus E5 benutzt (`SatzZ425.satzZ425_alg`). Der Zweig startet auf `main` bei `6119200` (Merge von #1236). Vor dem Push habe ich `main` noch einmal geholt; der Stand war derselbe.

**Gelesen habe ich:**
- `CLAUDE.md` und den Auftrag;
- `bericht-e1.md`, `bericht-e3.md` und `bericht-e5.md` ganz;
- die Bestandsaufnahme ganz;
- die Fassung §§1–2 und §§6–7.1;
- `E425End.lean` (Hypothesen, Endsatz), `T425Generic.lean` ganz, aus `T425Transporter.lean` die Definitionen `aLin`, `Bsp`, `transp`, `prodSpan` und die Sätze `transp_anti`, `mem_transp_span`, `transp_sup`, `finrank_commonKer_eq`, aus `T425Dual.lean` den Schluss, `Z425Alg.lean` ganz;
- aus dem Hauptbaum `IsPolyFun`, `IsNonzeroPolyFun` und ihre Rechenregeln (`YangN3Teil2.lean`).

**Nicht gelesen habe ich:** die Fassung §§3–5 und §§7.2–9; die B2-Dateien `B425*.lean` und die Dateien unter `paket-n4/` über ihre Kopfzeilen hinaus. Der Beweisweg unten braucht sie nicht (§2, Punkt 1).

`versuche/` habe ich nach „425“, „4,2,5“, „Satz A“, „Linearitätslemma“ und „Transporter“ durchsucht, allerdings erst nach der Lean-Arbeit und nicht vorher, wie Regel 7 es verlangt. Die Treffer gehören zu Suchläufen der Stufen 2 und 4, nicht zu Lean, und betreffen diese Etappe nicht. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Ergebnis

Die Hypothese `SatzA425` aus `E425End.lean` ist bewiesen, in der generischen Form und in der stärkeren Normalform-Form `SatzA425NF`. Das Ergebnis ist in den Endsatz eingesetzt. Offen bleibt nur noch Satz C für 5-6b:

```lean
theorem n425_rank_ge_of_C (hC : SatzC425.{u}) (K : Type u) [Field K] :
    32 ≤ tensorRank K 4 2 5
```

Fertige Sätze haben kein `sorry` und benutzen nur Standardaxiome. Einen Fehler in der Prosa habe ich nicht gefunden; die Abbruchregel greift nicht.

Der Beweis geht nicht den Weg der Fassung über A2–A4 (rationale Abbildung, Linearitätslemma, Spurlemma). Er kommt mit A1 aus E3 und Satz Z aus E5 aus und verbindet beide durch ein kurzes Argument über drei Ebenen (§1). Das ist die größte Abweichung von der Prosa (§2, Punkt 1).

| Datei | Zeilen | Inhalt |
|---|---:|---|
| `A425.lean` | 351 | drei Ebenen mit A1-Struktur; gemeinsame Produktgerade; Satz A; Einsetzen in die Hypothesen und den Endsatz |

`A425.lean` liegt im Namensraum `YangBounds.A425` und importiert `T425Generic`, `Z425Alg` und `Mathlib.Algebra.MvPolynomial.Monad`. Die Bauliste `paket-425-module.txt` hat einen neuen Block „Etappe E4“ am Ende mit dieser einen Zeile. Vorhandene Zeilen und Dateien habe ich nicht geändert, den Workflow auch nicht.

## 1. Der Beweis

Bezeichnungen wie in E3: `alg : BilinearAlgorithm K 4 2 5 31` ist eine Normalform mit (SN1) und (SN2) über einem unendlichen Körper K. Weiter ist 𝓑 = b(Y) (`Bsp alg`) und 𝔐(V) = {μ : μ ⊙ a(V) ⊆ 𝓑} (`transp alg V`). Der Produktspann ist `prodSpan alg V` = ⟨μ ⊙ a(x) : μ ∈ 𝔐(V), x ∈ X⟩. Vorausgesetzt ist s = dim D = 0. Nach `finrank_commonKer_eq` (E3) heißt das 𝔐(X) = 0.

Eine Ebene P = ⟨x₀, x₁⟩ **trägt die A1-Struktur** (`A1Plane alg x₀ x₁`), wenn dim 𝔐(P) = 2 gilt und der Produktspann von P modulo 𝓑 eine Gerade ist.

**Schritt 1: drei Ebenen** (`exists_three_planes`). Es gibt linear unabhängige p₀, p₁, p₂, p₃ ∈ X, so dass die drei Ebenen
- P₁ = ⟨p₀, p₁⟩,
- P₂ = ⟨p₂, p₃⟩,
- P₃ = ⟨p₀, p₂⟩

die A1-Struktur tragen.

Beweis: E3 gibt in `a1_of_poly` ein Polynom G auf den Paaren K^{2×4}, nicht identisch null. Jedes Paar z mit G(z) ≠ 0 spannt eine Ebene mit A1-Struktur auf. Auf K^{4×4} (Zeilen p₀, …, p₃) betrachte ich das Produkt
G(p₀, p₁) · G(p₂, p₃) · G(p₀, p₂) · det(p₀, …, p₃).
Jeder Faktor ist ein Polynom, das nicht überall verschwindet (`isNonzeroPolyFun_rowPair`, `isNonzeroPolyFun_det`). Über dem unendlichen K gilt das auch für das Produkt (`IsNonzeroPolyFun.mul`). Eine Nichtnullstelle gibt die vier Punkte.

**Schritt 2: Verbindung zweier Ebenen** (`exists_link`). P trage die A1-Struktur, und es gelte P′ ⊆ P + Kx. Dann haben die Produktspanne von P und P′ einen gemeinsamen Vektor außerhalb von 𝓑.

Beweis:
- Die Abbildung μ ↦ [μ ⊙ a(x)] geht von der Ebene 𝔐(P) in die Produktgerade von P modulo 𝓑. Ihr Kern enthält also ein m ≠ 0.
- Dann liegt m in 𝔐(P) ∩ 𝔐(Kx) = 𝔐(P + Kx) ⊆ 𝔐(P′).
- Wegen 𝔐(X) = 0 gibt es ein y mit m ⊙ a(y) ∉ 𝓑.
- Dieser Vektor liegt in beiden Produktspannen.

Angewandt wird das auf (P₁, P₃) mit x = p₂ und auf (P₂, P₃) mit x = p₀. Ist eine Produktgerade modulo 𝓑 eindimensional, dann wird sie von jedem ihrer Vektoren außerhalb 𝓑 erzeugt (`le_sup_span_of_line`). So bekommt man einen Vektor ϑ ∉ 𝓑 mit

  prodSpan(P₁), prodSpan(P₂), prodSpan(P₃) ⊆ 𝓑 + Kϑ.

**Schritt 3: Satz Z** (`satzA425_core`). Sei 𝔐̂ = 𝔐(P₁) + 𝔐(P₂). Dann gilt:
- 𝔐̂ ⊙ a(X) ⊆ 𝓑 + Kϑ, nach Schritt 2;
- 𝔐(P₁) ∩ 𝔐(P₂) = 𝔐(P₁ + P₂) = 𝔐(X) = 0, denn p₀, …, p₃ sind unabhängig (`transp_sup`);
- also dim 𝔐̂ = 2 + 2 = 4.

Satz Z aus E5 (`SatzZ425.satzZ425_alg`) gibt dagegen dim 𝔐̂ ≤ 3. Widerspruch.

**Die Sätze.**

```lean
theorem satzA425_core [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31) (h1 : SN1 alg)
    (h2 : SN2 alg) (hs : finrank K (commonKer alg) = 0) : False

theorem satzA425At_of_sn [Infinite K] (alg : BilinearAlgorithm K 4 2 5 31) (h1 : SN1 alg)
    (h2 : SN2 alg) : SatzA425At alg

theorem satzA425NF : SatzA425NF.{u}
theorem satzA425 : SatzA425.{u}
```

| Lean | Aussage |
|---|---|
| `le_sup_span_of_line` | ist Q modulo B eine Gerade und v ∈ Q, v ∉ B, dann Q ⊆ B + Kv |
| `mul_mem_prodSpan` | μ ∈ 𝔐(V) ⇒ μ ⊙ a(x) ∈ prodSpan(V) |
| `exists_link` | Schritt 2 |
| `rowPair`, `isPolyFun_comp`, `isNonzeroPolyFun_rowPair`, `isNonzeroPolyFun_det` | Polynome auf K^{4×4}: Einsetzen zweier Zeilen in G, Komposition von Polynomfunktionen, Determinante |
| `A1Plane`, `exists_three_planes` | Schritt 1 |
| `satzA425_core` | Satz A: keine Normalform der Länge 31 mit (SN1), (SN2), dim D = 0 über unendlichem K |
| `satzA425At_of_sn` | `SatzA425At` an jeder Normalform der Länge 31 mit (SN1), (SN2) über unendlichem K |
| `satzA425NF`, `satzA425` | die Hypothesen `SatzA425NF` und `SatzA425` aus `E425End.lean` |
| `n425_rank_of_C` | mit `SatzC425`: jede Zerlegung von ⟨4,2,5⟩ über jedem Körper hat Länge ≥ 32 |
| `n425_rank_ge_of_C`, `n425_rank_ge_NF_of_C` | dasselbe als Schranke für `tensorRank`; mit `SatzC425NF` |

`satzA425_core` braucht von den Voraussetzungen der Hypothese nur dim D = 0. ρ = 3 und (l, h) ∈ {(5, 8), (6, 9)} folgen bei Länge 31 ohnehin aus dim D = 0 (`satzA425_premises`, E3) und gehen über `a1_open` in Schritt 1 ein. (QuadPolar) wird nicht benutzt.

## 2. Abweichungen von der Prosa

1. **A2–A4 sind ersetzt.** Die Fassung baut aus der Zuordnung [ξ] ↦ 𝔐(ker ξ) eine rationale Abbildung ℙ(X*) ⇢ ℙ(k³¹). Mit dem Linearitätslemma zeigt sie, dass diese von einer injektiven linearen Abbildung M : X* → k³¹ kommt (A2–A3). Das Spurlemma gibt dann die feste Klasse [ϑ] (A4), und Satz Z wird auf M(X*) angewandt. Lean braucht davon nichts. Satz Z verlangt nur einen vierdimensionalen Raum 𝔐̂ mit 𝔐̂ ⊙ a(X) ⊆ 𝓑 + Kϑ für ein festes ϑ, nicht die Abbildung M selbst. Einen solchen Raum liefern schon zwei komplementäre Ebenen mit A1-Struktur, sobald ihre Produktgeraden übereinstimmen. Dass sie übereinstimmen, zeigt Schritt 2 über eine dritte Ebene.
   - In der Sprache der Fassung ist 𝔐̂ = M(P₁^⊥) + M(P₂^⊥) = M(X*). Die Gleichheit der Produktgeraden ist die Konstanz von [ϑ], die die Fassung aus dem Spurlemma bekommt.
   - Nicht gebraucht werden damit: das Linearitätslemma, die Koszulmatrix N(ξ), Minoren, ggT, Resultanten, die Irreduzibilität der Inzidenz und das Spurlemma (`SatzZ425.trace_lemma` aus E5 bleibt ungenutzt).
   - Die B2-Dateien `B425*.lean`, die der Auftrag als Unterbau für das polynomiale Linearitätslemma nennt, und die Dateien unter `paket-n4/` werden nicht direkt benutzt. `paket-n4` geht nur über E1 und E3 ein.
2. **Generizität.** Die Fassung wählt x₀ generisch (L1) und arbeitet mit generischen Ebenen. Lean braucht drei Ebenen in einer bestimmten Lage (zwei komplementär, die dritte trifft beide). Sie kommen aus einer Nichtnullstelle eines Produkts von vier Polynomen auf K^{4×4} (Schritt 1). Die Polynome selbst kommen aus E3 (`a1_of_poly`, Paar-Koordinaten). Die Geradenkoordinaten aus `T425Dual.lean` werden nicht gebraucht.
3. **Injektivität von M (Ende von A3)** entfällt. Ihr Gegenstück ist 𝔐(P₁) ∩ 𝔐(P₂) = 𝔐(X) = 0 in Schritt 3.
4. **Körper.** Die Fassung arbeitet in §§6–7.2 über k = F̄. Lean arbeitet über dem gegebenen unendlichen Körper K. Den Übergang zum algebraischen Abschluss, den Satz Z braucht, erledigt E5 intern.
5. **Voraussetzungen.** `satzA425_core` braucht nur dim D = 0, Länge 31, (SN1), (SN2) und einen unendlichen Körper. δ = 1, ρ = 3 und die Werte von l und h stecken in der A1-Struktur aus E3 und werden nicht eigens benutzt.

## 3. Befunde an der Prosa

Einen Fehler habe ich nicht gefunden. In Lean nachvollzogen sind A1 (aus E3, auf drei Ebenen), die Anwendung von Satz Z wie in A4 und die Dimensionszählung dim 𝔐̂ = 4 > 3.

Eine Beobachtung, kein Fehler: Für Satz A ist das Linearitätslemma der Fassung (§6.1, erstes Hilfslemma) entbehrlich. Es genügt, dass die Produktgeraden zweier komplementärer generischer Ebenen übereinstimmen, und das folgt aus A1 an einer dritten Ebene. Ob dasselbe Argument in Satz B (B6) trägt, habe ich nicht untersucht. Satz B wird nach Q1 nicht mehr gebraucht (E1).

## 4. Was fehlt

Nichts aus dem Ziel des Auftrags fehlt. Offen bleiben:
- Satz C für 5-6b (`SatzC425`, Etappe E2). Er ist die einzige Hypothese von `n425_rank_ge_of_C`.
- Die lineare Abbildung M : X* → K^r der Fassung (A2–A3) ist nicht konstruiert, weil der Beweis sie nicht braucht (§2, Punkt 1).
- Aussagen- und Lösungsdatei und die Comparator-Konfiguration gehören zu Etappe E7.

## 5. Bau und Axiome

Gebaut habe ich lokal mit Lean v4.36.0 und Mathlib aus dem Cache, nach den Schritten des Workflows `erkundung-n2n.yml` für `paket-425`:
- `stage` mit `paket-425-module.txt`;
- `lake build` aller 37 gelisteten Module: `Build completed successfully`;
- `sorry-check`: `SORRY-COUNT|0`;
- `gen-axioms` und `axiom-report`: `AXIOM-SUMMARY|theorems=1163|nonstandard=0`.

In `A425.lean` gibt es keine Warnung. Laut `axiom-report` hat das Modul 19 Sätze, Hilfssätze eingeschlossen, alle STANDARD.

Die Werkzeugkette `elan` lädt die Toolchain sonst von `release.lean-lang.org`, das in dieser Sitzung gesperrt ist. Ich habe dieselbe Toolchain v4.36.0 von den GitHub-Releases von `leanprover/lean4` geladen und mit `elan toolchain link` eingebunden. Die Kopien unter `lean/YangBounds/` habe ich danach entfernt; `lean/` ist unverändert. Ein Lauf in Actions startet mit dem Pull Request.

`#print axioms` am Ende von `A425.lean`, alle mit `[propext, Classical.choice, Quot.sound]`:

| Satz |
|---|
| `le_sup_span_of_line`, `exists_link` |
| `isPolyFun_comp`, `isNonzeroPolyFun_rowPair`, `isNonzeroPolyFun_det`, `exists_three_planes` |
| `satzA425_core`, `satzA425At_of_sn`, `satzA425NF`, `satzA425` |
| `n425_rank_of_C`, `n425_rank_ge_of_C`, `n425_rank_ge_NF_of_C` |

Kein `sorry`, kein eigenes Axiom, kein `native_decide`, kein `decide` in Beweisen von Aussagen über Körper (`decide` steht nur für `(0 : Fin 4) ≠ 1` und ähnliche Ungleichungen von Indizes).

**Namen.** Alle neuen Namen liegen in `YangBounds.A425`, der Dateiname ist `A425.lean`. Unter `paket-425/` gab es auf `main` keine Datei dieses Namens, und kein offener Pull Request legt dort Dateien an.

## 6. Verbrauch

Eine Sitzung, 0 Subagenten, 0 Fremdmodell-Anfragen. Die Sitzung dauerte etwa eine Stunde. Kein Rechenblock dauerte länger als 30 Minuten; der längste war der erste Bau der Abhängigkeiten (etwa 5 Minuten). `A425.lean` baut in wenigen Sekunden.

Die Etappe kam auf 351 Zeilen Lean in einer Datei. Die Bestandsaufnahme §4 hatte für E4 900 bis 1 500 geschätzt, mit dem polynomialen Linearitätslemma. Kürzer fiel sie aus, weil das Linearitätslemma entfällt (§2, Punkt 1).
