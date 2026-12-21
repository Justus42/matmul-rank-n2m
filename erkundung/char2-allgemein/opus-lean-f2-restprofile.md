Außerhalb der Stufen, ungeprüft, kein Status.

# Binäre Restprofile für m = 10 bis 15 in Lean, dazu die Reduktion von A₁₀

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-lean-f2-restprofile.md`, Auftragsnummer `opus-lean-f2-restprofile`.

**Lesestand:** Der erste Commit auf `main` mit dem Auftrag ist `f2449313bfea0c068d3bd5a63b28867f4d8759b7`. Gearbeitet habe ich am Stand `a8c97f5` (Merge von #1814, der diesen Commit enthält).

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Drei Rechenblöcke, jeder unter 30 Minuten:
1. Toolchain und Mathlib-Cache holen, dann `paket-kubik` mit allen Hauptbaum-Abhängigkeiten bauen;
2. das neue Modul bauen;
3. die Modulliste des neuen Pakets so bauen wie der Workflow, mit `sorry-check`, `gen-axioms` und `axiom-report`.

**Belegarten.**
- *hergeleitet*: eigener Beweis, in Lean ausgeführt.
- *nachgerechnet*: eine fremde Rechnung, die ich in Lean nachgebaut habe.
- *übernommen (Fundstelle)*: ein Lean-Satz aus dem Hauptbaum oder aus meinen Paketen `paket-lemma-f` und `paket-kubik`, den ich benutze und nicht neu geprüft habe; oder eine Prosaaussage, die ich nur zitiere.

Alle Aussagen unten sind behauptet. Geprüft ist nichts. Der Lauf in GitHub Actions läuft mit dem Pull Request an.

**Gelesen:**
- `CLAUDE.md` und die Liste unter `versuche/`, darunter `V-A10-F-defektfreiheit.md`;
- meine Berichte `opus-lean-lemma-f.md` und `opus-lean-m17.md` mit den Paketen;
- `chatgpt-f2-kubik-m12-15.md` (Dots Restlisten);
- `chatgpt-restprofile-9-11.md` §1 (Profilnamen bei m = 9, 10, 11);
- `erkundung/a10-a12/fable-beweisarchitektur.md` §§1–7 und §9.1;
- die Zeilen `a10-f2-ausschluss`, `a-profile-straff-f2`, `e11-f2-ausschluss` in `erkundung/stand.yml`;
- im Hauptbaum `SlopeDimensions.lean`.

Nur überflogen oder nach Profilnamen durchsucht habe ich: `opus-binaerer-schritt-m10-12.md`, `chatgpt-m10-12-quotientenangriff.md` und `codex-astra-a11-a12-f2.md` §2. Nicht gelesen habe ich `codex-astra-a10-f2-aufzaehlung.md`, `chatgpt-e11-f2-letzter-datensatz.md` und `antigravity-gegenlesung-beweisarchitektur.md`. Für Ziel 1 brauche ich sie nicht. Ziel 2 habe ich vor ihrem Einsatz abgebrochen (§5).

## Kurzantwort

1. **Ziel 1 steht** (hergeleitet).
   - `binary_rest_profile`: Es sei 10 ≤ m ≤ 15, und das Verfahren sei binär, in Charakteristik 2 und von der Länge 5m − 1. Dann hat sein bewegter Rahmen dieselbe Länge, und das Profil (v, g, d, e, h*, n, s) liegt in einer ausdrücklich angegebenen Liste.
   - Die Listen haben 1, 2, 2, 5, 7 und 8 Einträge für m = 10, …, 15.
   - Die sechs Einzelsätze `binary_rest_profile_ten` bis `…_fifteen` schreiben die Liste im Satz aus.
   - Gebraucht werden nur Lemma F (s = 0), DIM1/DIM2, die Nichtnegativität und `six_n_le_S`. Das Kubik-Lemma und 3n ≤ m werden nicht gebraucht. Yangs Schranke wird auch nicht gebraucht, denn `binary_slope` schließt die kürzeren Rahmen aus.
2. **Abgleich** (§3).
   - Für m = 13, 14 und 15 stimmen die Listen zeilengleich mit Dots Zeilen ohne „F (s>0)“ überein, wenn man Dots Prosa-Eingänge K39 und A12 nicht anwendet.
   - Für m = 10, 11, 12 bleiben genau A₁₀; A₁₁ und E₁₁; A₁₂ und C₁₂.
   - Ich habe eine Abweichung in Dots Text gefunden, aber keine in Dots Liste: Bei m = 15 haben drei der acht Zeilen d = 0, nicht zwei.
3. **Nebenergebnis** (hergeleitet): Für m ≤ 9 ist die Liste leer.
   - `binary_length_ge_five_mul`: Jedes binäre Verfahren in Charakteristik 2 für ⟨3,2,m⟩ mit m ≤ 9 hat Länge mindestens 5m.
   - `binary_nine_rank_zmod_two`: `45 ≤ tensorRank (ZMod 2) 3 2 9`. Das geht ohne B-045. B-045 gilt über jedem Körper und ist stärker.
4. **Ziel 2 schließt nicht.** Ich habe nach der Abbruchregel abgebrochen.
   - In Lean steht die Reduktion `binary_ten_rank_zmod_two_of_no_A10`: `50 ≤ tensorRank (ZMod 2) 3 2 10`, unter der einzigen Voraussetzung, dass kein bewegter Rahmen der Länge 49 das Profil A₁₀ hat.
   - Das offene Ziel ist genau diese Voraussetzung (§5). Der Ansatz liegt in `versuche/V-A10-LEAN-f2-restprofile.md`.

## 1. Paket und Build

| Datei | Inhalt |
|---|---|
| `lean/paket-f2-rest/BinaryRestProfiles.lean` | `restProfiles`, `binary_rest_profile`, sechs Einzelsätze, `binary_length_ge_five_mul`, `binary_nine_rank_zmod_two`, `binary_ten_length_of_no_A10`, `binary_ten_rank_zmod_two_of_no_A10` |

Der Pfad liegt unter `erkundung/char2-allgemein/`.

- **Modulliste:** `erkundung/char2-allgemein/lean/paket-f2-rest-module.txt`, in Bauordnung. Sie führt zuerst die drei unveränderten Dateien aus `paket-lemma-f/` und `paket-kubik/BinaryKubik.lean` auf, dann die neue Datei. `BinarySeventeen.lean` wird nicht gebraucht.
- **Workflow:** In `.github/workflows/erkundung-n2n.yml` ist genau ein Matrixeintrag dazugekommen: `paket-f2-rest` mit `listdir: char2-allgemein/lean`. Dazu kommen die zwei Pfade `paket-f2-rest-module.txt` und `paket-f2-rest/**`, je einmal unter `pull_request` und unter `push`. Sonst ist nichts geändert.
- **Unter `lean/`, in `paket-lemma-f/` und in `paket-kubik/`** ist nichts geändert. Die Dateien lagen nur für den Build in `lean/YangBounds/` und wurden danach entfernt.

**Build-Ergebnis** (lokal, Lean 4.36.0, Mathlib wie `lean/lake-manifest.json`, Schritte des Workflows mit `.github/scripts/erkundung_pakete.py` nachgestellt):
- `Build completed successfully (5429 jobs)`;
- `SORRY-COUNT|0`;
- `AXIOM-SUMMARY|theorems=287|nonstandard=0`;
- keine Warnung in den fünf Modulen der Liste.

Maßgeblich ist der Lauf in Actions (Protokoll §5.1). Die Toolchain kam wieder von den GitHub-Releases, weil `release.lean-lang.org` hier gesperrt ist. Am Repo ändert das nichts.

Prüfsummen (sha256) der gebauten Fassung:
- `paket-f2-rest/BinaryRestProfiles.lean`: `72bca3463cc98f13b3cd76d13db0510cafe9b52df2cc08c162fca40997e15876`
- `paket-f2-rest-module.txt`: `95720b535835c867d1d3ff043f091c602bd509c97a6c723a93b3cc474d9e2ed9`

## 2. Sätze im Wortlaut und Achsenliste

`#print axioms` (über `gen-axioms`) gibt für jeden Satz unten wörtlich `[propext, Classical.choice, Quot.sound]` aus. Für die Gleichungslemmata von `restProfiles` gibt es keine Axiome aus.

Namensraum `YangBounds.Slope.Binary`. Die Profilgrößen `v M`, `g M`, `d M`, `e M`, `hStar M`, `n M`, `s M` stammen aus dem Hauptbaum (`SlopeDimensions.lean`). Die Tupelreihenfolge (v, g, d, e, h*, n, s) ist die von Dot und von `chatgpt-restprofile-9-11.md`.

```lean
def restProfiles : ℕ → List (ℤ × ℤ × ℤ × ℤ × ℤ × ℤ × ℤ)   -- Tabelle in §3, sonst []

theorem binary_rest_profile {K : Type u} [Field K] (hTwo : (2 : K) = 0) {m r : ℕ}
    (hm10 : 10 ≤ m) (hm15 : m ≤ 15) (hr : r + 1 = 5 * m)
    (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 m r)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 m r),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) ∈ restProfiles m

theorem binary_rest_profile_ten {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (alg0 : BilinearAlgorithm K 3 2 10 49) (hbin : BinaryCoeffs alg0) :
    ∃ (alg : BilinearAlgorithm (RatFunc K) 3 2 10 49)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 10 49),
      BinaryFrame alg ∧ Moves alg M ∧ Scaled M ∧ FiberProp M ∧
        (v M, g M, d M, e M, hStar M, n M, s M) = (3, 0, 0, 0, 2, 3, 0)
```

Die Einzelsätze für m = 11 bis 15 haben dieselbe Gestalt: Länge 5m − 1 im Typ, Schluss `… ∈ [Liste]`, die Liste wörtlich wie in §3. Ihre Namen sind `binary_rest_profile_eleven`, `_twelve`, `_thirteen`, `_fourteen` und `_fifteen`.

```lean
theorem binary_length_ge_five_mul {K : Type u} [Field K] (hTwo : (2 : K) = 0) {m r : ℕ}
    (hm9 : m ≤ 9) (alg0 : BilinearAlgorithm K 3 2 m r) (hbin : BinaryCoeffs alg0) :
    5 * m ≤ r
theorem binary_nine_rank_zmod_two : 45 ≤ YangBounds.tensorRank (ZMod 2) 3 2 9

theorem binary_ten_length_of_no_A10 {K : Type u} [Field K] (hTwo : (2 : K) = 0)
    (hA : ∀ (alg : BilinearAlgorithm (RatFunc K) 3 2 10 49)
      (M : BilinearAlgorithm (RatFunc (RatFunc K)) 3 2 10 49),
      BinaryFrame alg → Moves alg M → Scaled M → FiberProp M →
        (v M, g M, d M, e M, hStar M, n M, s M) ≠ (3, 0, 0, 0, 2, 3, 0))
    {r : ℕ} (alg0 : BilinearAlgorithm K 3 2 10 r) (hbin : BinaryCoeffs alg0) : 50 ≤ r
theorem binary_ten_rank_zmod_two_of_no_A10
    (hA : ∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 10 49)
      (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 10 49),
      BinaryFrame alg → Moves alg M → Scaled M → FiberProp M →
        (v M, g M, d M, e M, hStar M, n M, s M) ≠ (3, 0, 0, 0, 2, 3, 0)) :
    50 ≤ YangBounds.tensorRank (ZMod 2) 3 2 10
```

**Der Beweis** (hergeleitet).

*Übernommene Eingänge:*
- `binary_moving_frame` (`paket-lemma-f`) gibt einen bewegten Rahmen M der Länge r′ ≤ r;
- `binary_s_eq_zero` (`paket-kubik`) gibt s = 0;
- aus dem Hauptbaum `slope_dimension_identities`, `koszul_defects_nonneg` und `decomp_finrank_Kprime`;
- `six_n_le_S` mit `frobWitness_of_moves` (`paket-lemma-f`) gibt 6n ≤ dim S bei d = 0.

*Arithmetik* im privaten Lemma `rest_arith`, mit `omega`. Mit x = 5r′ − 24m und s = 0 lauten die beiden Identitäten x = n + g + 2d + 2e + h* und 0 = 3m − 8x + 10g + 15d + 15e + 5h*.
- Aus r′ ≤ 5m − 1 und m ≤ 15 folgt r′ = 5m − 1. Bei r′ ≤ 5m − 2 wäre 8x ≤ 8m − 80 < 3m.
- Dann ist x = m − 5. Es folgt n = 3 + g + d + e und h* = m − 8 − 2g − 3d − 3e.
- Mit dim S = r′ − 3m − g = 2m − 1 − g wird 6n ≤ dim S bei d = 0 zu 7g + 6e ≤ 2m − 19.

*Aufzählung* im privaten Lemma `rest_list`: Aus h* ≥ 0 folgen g ≤ 3, d ≤ 2 und e ≤ 2. Dann `interval_cases` über m, g, d, e. Jeder Fall wird mit `omega` verworfen oder mit `simp [restProfiles]` als Listeneintrag erkannt.

*m ≤ 9* (`small_arith`): Aus 8x ≥ 3m und x ≤ m − 5 folgen m ∈ {8, 9}, d = 0 und n = 3. Dann gibt `six_n_le_S` 18 ≤ 15 bzw. 18 ≤ 17. Für m ≤ 7 widerspricht schon 8x ≥ 3m.

*A₁₀-Reduktion:* `binary_slope` gibt 390 ≤ 8r, also r ≥ 49. Bei r = 49 liefert `binary_rest_profile_ten` das Profil A₁₀, und `hA` widerspricht.

## 3. Die Restlisten

Tupel (v, g, d, e, h*, n, s). In allen Zeilen ist s = 0 und v = n. Die Länge ist 5m − 1, also 49, 54, 59, 64, 69, 74. Dot nennt die Längen ab m = 12 „kritisch“. „Dot“ ist die Zeilen-ID in `chatgpt-f2-kubik-m12-15.md` §2.

| m | Lean-Liste (Zeile in `restProfiles`) | Name / Dot-ID | d = 0? |
|---:|---|---|:---:|
| 10 | (3,0,0,0,2,3,0) | A₁₀ | ja |
| 11 | (3,0,0,0,3,3,0) | A₁₁ | ja |
| 11 | (4,0,1,0,0,4,0) | E₁₁ | nein |
| 12 | (3,0,0,0,4,3,0) | A₁₂ = 12.1 | ja |
| 12 | (4,0,1,0,1,4,0) | C₁₂ = 12.3 | nein |
| 13 | (3,0,0,0,5,3,0) | 13.1 | ja |
| 13 | (4,0,0,1,2,4,0) | 13.2 | ja |
| 13 | (4,0,1,0,2,4,0) | 13.3 | nein |
| 13 | (4,1,0,0,3,4,0) | 13.5 | ja |
| 13 | (5,1,1,0,0,5,0) | 13.7 | nein |
| 14 | (3,0,0,0,6,3,0) | 14.1 | ja |
| 14 | (4,0,0,1,3,4,0) | 14.2 | ja |
| 14 | (4,0,1,0,3,4,0) | 14.3 | nein |
| 14 | (4,1,0,0,4,4,0) | 14.5 | ja |
| 14 | (5,0,1,1,0,5,0) | 14.7 | nein |
| 14 | (5,0,2,0,0,5,0) | 14.8 | nein |
| 14 | (5,1,1,0,1,5,0) | 14.9 | nein |
| 15 | (3,0,0,0,7,3,0) | 15.1 | ja |
| 15 | (4,0,0,1,4,4,0) | 15.2 | ja |
| 15 | (4,0,1,0,4,4,0) | 15.3 | nein |
| 15 | (4,1,0,0,5,4,0) | 15.6 | ja |
| 15 | (5,0,1,1,1,5,0) | 15.9 | nein |
| 15 | (5,0,2,0,1,5,0) | 15.10 | nein |
| 15 | (5,1,1,0,2,5,0) | 15.12 | nein |
| 15 | (6,2,1,0,0,6,0) | 15.17 | nein |

Lean beweist nur die Inklusion: Jedes Profil liegt in der Liste. Dass jede Zeile die Arithmetik erfüllt, habe ich von Hand nachgesehen. Ob es zu einer Zeile ein Verfahren gibt, sagt der Satz nicht.

## 4. Abgleich mit Dot und mit der Prosa

**Dots Restlisten** (`chatgpt-f2-kubik-m12-15.md` §2), nachgerechnet:

| m | Dot: alle Zeilen | Dot: ohne „F (s>0)“ | Dot: nach allen Eingängen | Lean |
|---:|---:|---:|---|---|
| 12 | 5 | 4 (12.1–12.4) | C₁₂ allein (12.1 durch A12, 12.2 und 12.4 durch Q0) | 12.1, 12.3 |
| 13 | 7 | 5 | 3 mit K39, 5 ohne | 13.1, 13.2, 13.3, 13.5, 13.7 (die fünf) |
| 14 | 10 | 7 | 7 | dieselben sieben |
| 15 | 17 | 11 | 8 (15.8, 15.11, 15.15 durch Q0) | dieselben acht |

- **Gleiche Zeilen.** Wendet man Dots Codes F (s = 0) und Q0 (6n ≤ dim S bei d = 0) an, bleiben genau die Lean-Listen. Das sind genau die zwei Eingänge, die Lean benutzt: `binary_s_eq_zero` und `six_n_le_S`. Dot benutzt dazu das Kubik-Lemma und 3n ≤ m. Beides ist nach s = 0 und Q0 überflüssig, denn 6n ≤ 2m − 1 − g ist schärfer als 3n ≤ m.
- **Abweichung 1, nur im Text.** Dots Kopftabelle sagt bei m = 15 „Acht Profile, davon zwei mit d = 0“. In Dots eigener Liste haben drei der acht Rest-Zeilen d = 0: 15.1, 15.2 und 15.6. Die Lean-Liste hat dieselben drei.
- **Abweichung 2, nur Umfang.** Bei m = 12 schließt Dot 12.1 (A₁₂) über die Prosa-Eingänge A12 (Astra, Fable Satz 3) aus. Bei m = 13 schließt Dot 13.1 und 13.2 über K39 aus. Lean benutzt beide Eingänge nicht und behält die Zeilen. Dot sagt selbst: „fünf ohne diesen Eingang“.
- **Dots Zwischenzahlen** 112, 162, 225, 305 („DIM allein“) und 5, 7, 10, 17 habe ich nicht nachgerechnet. Die Endlisten hängen nicht von ihnen ab.

**Prosa für m = 10, 11, 12** (übernommen: Namen aus `chatgpt-restprofile-9-11.md` §1 und `opus-binaerer-schritt-m10-12.md` Tabelle; hergeleitet: der Ausschluss in Lean).

| Profil | Tupel | Lean | Grund in Lean |
|---|---|---|---|
| A₁₀ | (3,0,0,0,2,3,0) | bleibt | 6n = 18 ≤ dim S = 19 |
| B₁₀ | (3,0,1,0,0,4,1) | fällt | s = 1 |
| C₁₀ | (4,1,0,0,0,4,0) | fällt | 24 > dim S = 18 |
| A₁₁ | (3,0,0,0,3,3,0) | bleibt | 18 ≤ 21 |
| B₁₁, C₁₁ | s = 1, 2 | fallen | s > 0 |
| D₁₁ | (4,0,0,1,0,4,0) | fällt | 24 > 21 |
| E₁₁ | (4,0,1,0,0,4,0) | bleibt | d = 1, kein Q0 |
| F₁₁ | (4,1,0,0,1,4,0) | fällt | 24 > 20 |
| A₁₂ | (3,0,0,0,4,3,0) | bleibt | 18 ≤ 23 |
| B₁₂ | (4,0,0,1,1,4,0) | fällt | 24 > 23 |
| (4,1,0,0,2,4,0) bei m = 12 | | fällt | 24 > 22 |
| (5,2,0,0,0,5,0) bei m = 12 | | fällt | 30 > 21 |
| C₁₂ | (4,0,1,0,1,4,0) | bleibt | d = 1 |

- Das stimmt mit `opus-binaerer-schritt-m10-12.md` überein („Es bleiben A₁₀; A₁₁ und E₁₁; A₁₂ und C₁₂“). Es stimmt auch mit Fables Tabelle in §7 von `fable-beweisarchitektur.md` überein. Dort fallen D₁₁ und B₁₂ über Satz 3 (straff), hier schon über `six_n_le_S`.
- **Bei m = 9** sagt `chatgpt-restprofile-9-11.md` §2: A₉ fällt in Charakteristik ≠ 2 über L = 18 > dim S = 17. Fable §7 sagt: „Mit L = 18 ≤ 2m − 1 fiele so A₉.“ In Lean fällt A₉ binär in Charakteristik 2 genau so, mit `six_n_le_S` als L ≥ 6n. Daraus folgt `binary_nine_rank_zmod_two`.

## 5. Ziel 2: A₁₀, Stand und offenes Ziel

**Erreicht** (hergeleitet): `binary_ten_rank_zmod_two_of_no_A10`, oben im Wortlaut. Alles außer dem einen Profil A₁₀ ist in Lean erledigt.

**Offenes Ziel**, als Lean-Aussage:

```lean
∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 10 49)
  (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 10 49),
  BinaryFrame alg → Moves alg M → Scaled M → FiberProp M →
    (v M, g M, d M, e M, hStar M, n M, s M) ≠ (3, 0, 0, 0, 2, 3, 0)
```

Mit diesem Satz folgt `50 ≤ tensorRank (ZMod 2) 3 2 10` sofort aus `binary_ten_rank_zmod_two_of_no_A10`.

**Woran es hängt.** Ich habe Fables straffen Weg gewählt (`fable-beweisarchitektur.md` §§1–6, Kette K3–K8 in §9.1). Er braucht:
- **K3**, die Rahmenbrücke: g = d = 0 ⇒ |Ω| = 11, übertragen auf das binäre Ausgangsverfahren;
- **K4**, das Wörterbuch über F₂ mit Zählidentität und straffer Gestalt;
- **K5**, das Einsetzen;
- **K6**, die Punktdirektheit;
- **K7**, die Relationen;
- **K8**, die Aufzählung der Relationen mit höchstens acht Stellen über der Fano-Ebene.

Fable schätzt das für m = 10 auf 6–11 Sitzungen. Das passt nicht in die acht Rechenblöcke. Ich habe K3–K8 nicht begonnen und nach drei Blöcken abgebrochen, statt eine halbe Rahmenbrücke ohne Anschluss zu liefern.

**Ein Eingang ist jetzt da** (hergeleitet). K5 braucht R_{F₂}(⟨3,2,k⟩) ≥ 5k für k < 10. Für binäre Verfahren in Charakteristik 2 gibt das jetzt `binary_length_ge_five_mul`. Die Einschränkung eines F₂-Verfahrens auf ⟨3,2,m − j⟩ bleibt über F₂. Für m = 10 braucht der Weg also B-045 nicht, anders als die Bedingung in `stand.yml` (`a-profile-straff-f2`) sagt.

**Exakter Rang einer kleineren Breite:** Der Weg braucht ihn nur in K5, und dort genügt die untere Schranke 5k aus diesem Paket. Die Obergrenze R ≤ 50 (B-043) ist übernommen und nicht in Lean nachgesehen.

Der Ansatz liegt in `versuche/V-A10-LEAN-f2-restprofile.md`.

## 6. Abgleich-Notiz (gewöhnliche Sprache)

Die Definitionen `BilinearAlgorithm`, `tensorRank`, `BinaryCoeffs`, `BinaryFrame`, `Moves`, `Scaled` und `FiberProp` sind dieselben wie in `opus-lean-m17.md` §6.

| Satz | In gewöhnlicher Sprache |
|---|---|
| `binary_rest_profile` | Hat ein Verfahren für 3×2 mal 2×m (10 ≤ m ≤ 15) mit 5m − 1 Multiplikationen über einem Körper der Charakteristik 2 linke Formen mit Koeffizienten 0 und 1, so hat sein bewegter Rahmen dieselbe Länge, und sein Profil ist eines der Tupel in der Tabelle von §3. |
| `binary_rest_profile_ten` … `_fifteen` | Dasselbe für ein festes m, mit der Liste im Satz ausgeschrieben. |
| `binary_length_ge_five_mul` | Für m ≤ 9 braucht ein solches Verfahren mindestens 5m Multiplikationen. |
| `binary_nine_rank_zmod_two` | Über F₂ ist der bilineare Rang von ⟨3,2,9⟩ mindestens 45. |
| `binary_ten_length_of_no_A10` | Wenn kein bewegter Rahmen der Länge 49 das Profil A₁₀ hat, braucht jedes solche Verfahren für m = 10 mindestens 50 Multiplikationen. |
| `binary_ten_rank_zmod_two_of_no_A10` | Unter derselben Annahme über F₂ ist der bilineare Rang von ⟨3,2,10⟩ über F₂ mindestens 50. |

**Worauf ein Abgleich achten sollte:**
- Die Profilsätze sprechen über den bewegten Rahmen M, nicht über das Ausgangsverfahren. Die Tupelgrößen sind die Hauptbaum-Definitionen in `SlopeDimensions.lean`.
- Die Länge 5m − 1 steht im Typ von M. Der Satz sagt also auch, dass der Rahmen nicht kürzer ist.
- Die A₁₀-Sätze sind bedingte Aussagen. Ohne Beweis der Annahme sagen sie über R_{F₂}(⟨3,2,10⟩) nur, dass der Fall A₁₀ der einzige offene ist.
