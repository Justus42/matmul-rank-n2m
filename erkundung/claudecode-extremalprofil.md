Außerhalb der Stufen, ungeprüft, kein Status.

# Extremalprofil der Steigungszeilen (Claude Code)

Auftrag: `erkundung/auftrag-claudecode-extremalprofil.md`. Gelesen auf Commit `bc51de250437715c87f46343ae77107e3b01579d`.

## 0. Lesestand und Abweichungen

**übernommen (Quelle)** — Gelesen habe ich `CLAUDE.md`, den Auftrag und die Dateien der Leseliste. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht geöffnet. Keine Subagenten, keine Fremdmodelle. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

Drei Abweichungen:

1. Die Grenzanalyse liegt nicht unter `erkundung/quadratisch/`, sondern unter `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (im Folgenden GA). Ich habe diese Datei gelesen (§0 bis §5).
2. `fable-zweiv-lp.py` enthält das Modell nicht selbst. Es lädt den Python-Block aus `erkundung/char2-allgemein/chatgpt-zweiv.md`, Anhang A. Diesen Codeblock habe ich gelesen und lade ihn im Programm genauso. Den Prosateil von `chatgpt-zweiv.md` habe ich nicht gelesen.
3. PR #555 ist laut `lage-n2m.md` die Datei `antigravity-rangschranke.md` (AG). Ihre Zeilen übernehme ich nur in der Übersetzung von GA §1.5 und §1.6 und nicht aus AG selbst, weil AG nicht auf der Leseliste steht.

Es gab einen vorbereitenden Lauf, den ich abgebrochen habe, um den Kappentest (§6) einzufügen. Dazu kam ein vollständiger Lauf von 3 min 13 s. Die Rohausgabe in Anhang A stammt aus diesem Lauf.

## 1. Koordinaten

**übernommen (Quelle)**, GA §0, §1.1 und §1.3, Normierung m = 1:
- x = 5r − 24m, also r/m = (24 + x)/5.
- Δ_A = g + u + d_Ω + q = 2u + ℓ₀.
- |Ω| = ρ_J + u + d_Ω + q mit ρ_J = 3m − dim S und dim S = (9m + x)/5 − g.

**gerechnet (Programm)** — Daraus folgt |Ω| = (6m − x)/5 + Δ_A, also r + |Ω| = 6m + Δ_A. Das ist die Bilanz der Split-Abflachung aus Rahmen §2. |Ω| ist also das ℓ von Fable und der Begleitdatei, die Zahl der Rang-zwei-Terme. Es ist **nicht** die GA-Variable `ell` = g + d + q − u. Im Folgenden steht |Ω| für Fables ℓ.

## 2. Systeme und Zeilentabelle

**übernommen (Quelle)** — Drei Systeme:
- **FULL**: alle charakteristikfreien Zeilen des GA-Modells (`model('all')` aus `chatgpt-zweiv.md` Anhang A) plus RET-v. Nach `opus-kette-63-13.md` §4 gibt das 63/13.
- **CERT**: nur die Zeilen des kurzen Zertifikats Z63 plus RET-v (`opus-kette-63-13.md` §4, Anhang A).
- **odd**: `model('odd')` ohne RET-v (606/125). Es dient nur als Vergleich bei den hypothetischen Zeilen.

Alle Variablen sind nichtnegativ. Die Zeilen stehen in der Form des Programms. „x“ in einer Spalte heißt, dass die Zeile in diesem System enthalten ist. Die Herkunft jeder Zeile steht in GA §1 in der Tabelle des angegebenen Abschnitts, dort mit Primärquelle und Charakteristik. Alle Zeilen sind übernommen (Quelle), keine ist neu hergeleitet.

| Name | Zeile (m = 1) | Quelle | FULL | CERT | odd |
|---|---|---|---|---|---|
| `DIM1` | x -v -g -2d -2e -h = 0 | GA §1.1 (DIM1) | x | x | x |
| `DIM2` | 8x -10g -15d -15e -5h +5s = 3 | GA §1.1 (DIM2), rechte Seite 3m | x | x | x |
| `n=s+v` | -v +n -s = 0 | GA §1.1 (Definition v) | x | x | x |
| `ell0` | -g +u -dO -q +ell0 = 0 | GA §1.3 (ℓ₀ = g+d_Ω+q−u) | x | x | x |
| `ell` | -g -d +u -q +ell = 0 | GA §1.3 (ℓ = g+d+q−u) | x | x | x |
| `dT=0` | dT = 0 | GA §1.4 (δ_T = 0, odd) |  |  | x |
| `s-t-B` | s -t -B <= 0 | GA §1.2 (s ≤ t+B) | x |  | x |
| `2t-B-EE` | 2t -B -EE <= 0 | GA §1.2 | x |  | x |
| `2t-B-2nu` | 2t -B -2nu <= 0 | GA §1.2 | x |  | x |
| `2t-B-2R` | 2t -B -2R <= 0 | GA §1.2 | x |  | x |
| `EE-d` | -d +EE <= 0 | GA §1.2 (EE ≤ d) | x |  | x |
| `EE-2R` | -2R +EE <= 0 | GA §1.2 (EE ≤ 2R) | x | x | x |
| `R-EE` | R -EE <= 0 | GA §1.2 (R ≤ EE) | x |  | x |
| `B+R-eps-sig` | B +R -eps -sig <= 0 | GA §1.2 | x | x | x |
| `eps-g-2d` | -g -2d +eps <= 0 | GA §1.2 | x | x | x |
| `nu+sig-g-2d` | -g -2d +sig +nu <= 0 | GA §1.2 | x | x | x |
| `nu-eps` | -eps +nu <= 0 | GA §1.2 | x |  | x |
| `t-s` | -s +t <= 0 | GA §1.2 (t ≤ s) | x |  | x |
| `t+B-n` | -n +t +B <= 0 | GA §1.2 (t ≤ N) | x |  | x |
| `B+R-n` | -n +B +R <= 0 | GA §1.2 | x |  | x |
| `R-eps` | R -eps <= 0 | GA §1.2 | x |  | x |
| `R43` | s -t -4nu -3kap <= 0 | GA §1.2 (R43) | x |  | x |
| `kap-B` | -B +kap <= 0 | GA §1.2 | x |  | x |
| `B-2t-kap` | -2t +B -kap <= 0 | GA §1.2 | x |  | x |
| `kap+2t-B-EE` | 2t -B -EE +kap <= 0 | GA §1.2 | x |  | x |
| `s-3g-6d` | -3g -6d +s <= 0 | GA §1.1 | x |  | x |
| `s-2pair` | s -2eps -2sig <= 0 | GA §1.1 (s ≤ 2(ε+σ)) | x |  | x |
| `dO-d` | -d +dO <= 0 | GA §1.3 (d = d_Ω + d_Y) | x | x | x |
| `q-g-d` | -g -d +q <= 0 | GA §1.3 | x | x | x |
| `us-u` | -u +us <= 0 | GA §1.3 | x |  | x |
| `u-us-g` | -g +u -us <= 0 | GA §1.3 | x |  | x |
| `us+nu-d-q` | -d +nu -q +us <= 0 | GA §1.3 | x | x | x |
| `sig-us` | sig -us <= 0 | GA §1.3 | x |  | x |
| `eps-nu-us` | eps -nu -us <= 0 | GA §1.3 | x |  | x |
| `sig-d-p` | -d +sig -p <= 0 | GA §1.3 | x |  | x |
| `sig-dO-p` | sig -dO -p <= 0 | GA §1.3 | x |  | x |
| `p-q` | -q +p <= 0 | GA §1.3 | x |  | x |
| `p-sig` | -sig +p <= 0 | GA §1.3 | x |  | x |
| `aU-dO` | -dO +aU <= 0 | GA §1.3 | x |  | x |
| `aU-us` | -us +aU <= 0 | GA §1.3 | x |  | x |
| `d-aU-ell` | d -aU -ell <= 0 | GA §1.3 | x |  | x |
| `p+aU-us` | -us +p +aU <= 0 | GA §1.3 | x |  | x |
| `sig-p-aU` | sig -p -aU <= 0 | GA §1.3 | x |  | x |
| `eps+sig-DS` | eps +sig -DS <= 0 | GA §1.3 | x |  | x |
| `DS-u-us-ell0` | -u -us -ell0 +DS <= 0 | GA §1.3 | x |  | x |
| `DS-u-d-q` | -d -u -q +DS <= 0 | GA §1.3 | x | x | x |
| `u+us+qY-DS` | u +us -DS +qY <= 0 | GA §1.3 | x |  | x |
| `R-aS` | R -aS <= 0 | GA §1.3 | x | x | x |
| `aS-d` | -d +aS <= 0 | GA §1.3 | x |  | x |
| `N0` | 2s +B +R -3nu -us -3DS +2aS <= 0 | GA §1.3 (N0) | x | x | x |
| `nu-qY` | nu -qY <= 0 | GA §1.3 | x |  | x |
| `qY-ell0` | -ell0 +qY <= 0 | GA §1.3 | x | x | x |
| `Q20` | -h -4nu +qY <= 0 | GA §1.4 (Q20) | x |  | x |
| `Q24` | -v -h -2nu +qY <= 0 | GA §1.4 (Q24) | x |  | x |
| `L-n-5v` | -5v -n +L <= 0 | GA §1.4 (Q12) | x | x | x |
| `n-L` | n -L <= 0 | GA §1.4 (Q12) | x |  | x |
| `n-m` | -3x +5g +5d +5e -2n <= 0 | GA §1.1 (n ≤ m, nach DIM3) | x |  | x |
| `L-dimS` | -2x +4g +3d +3e -3n +L <= 0 | GA §1.4 (L ≤ dim S, nach DIM) | x |  | x |
| `eO-EE` | -EE +eO <= 0 | GA §1.4 | x | x | x |
| `eta-eO` | -eO +eta <= 0 | GA §1.4 | x |  | x |
| `eta-2nu` | -2nu +eta <= 0 | GA §1.4 | x |  | x |
| `EE-eO-2nu` | EE -2nu -eO <= 0 | GA §1.4 | x |  | x |
| `2t-B-eO` | 2t -B -eO <= 0 | GA §1.4 | x |  | x |
| `LPQ` | 6n -6B -dT -L -qY -3eO <= 0 | GA §1.4 (LPQ) | x | x | x |
| `new-kernel` | -h +6n +s -9B -L -3eta <= 0 | GA §1.4 | x |  | x |
| `dT-h-v-B` | -v -h -B +dT <= 0 | GA §1.4 (δ_T-Kappen, two) | x |  | x |
| `dT-2v-B` | -2v -B +dT <= 0 | GA §1.4 (δ_T-Kappen) | x |  | x |
| `dT-2N` | -2n +2B +dT <= 0 | GA §1.4 (δ_T-Kappen) | x |  | x |
| `dT-2(N-t)-B` | -2n +2t +B +dT <= 0 | GA §1.4 (δ_T-Kappen) | x |  | x |
| `tl-dO-g` | -g -dO +tl <= 0 | GA §1.5 (t_λ ≤ d_Ω+g) | x |  | x |
| `tl-q` | -q +tl <= 0 | GA §1.5 (t_λ ≤ q) | x |  | x |
| `eps-dO-tl` | eps -dO -tl <= 0 | GA §1.5 (ε ≤ d_Ω+t_λ) | x |  | x |
| `sig-eps+nu` | -eps +sig +nu <= 0 | GA §1.2 (L4, odd) |  |  | x |
| `p-tl` | -tl +p <= 0 | GA §1.5 (odd) |  |  | x |
| `global-pair` | eps +sig -2dO -2q +qY <= 0 | GA §1.5 (odd) |  |  | x |
| `FPall` | 6n -12dO -12q -L +5qY <= 0 | GA §1.5 (odd) |  |  | x |
| `FP6a` | -h +6n +2nu -12dO -L -12tl <= 0 | GA §1.5 FP6a (odd) |  |  | x |
| `FP6b` | -h +6n -4nu -12dO -L -6tl -6p <= 0 | GA §1.5 FP6b (odd) |  |  | x |
| `RET-v` | -4v -n +B -4R +2EE -2nu +dT -qY <= 0 | RET §3 (`chatgpt-diagonalkern-2.md`), Form aus `fable-zweiv-lp.py` und `opus-kette-63-13.md` Anhang A | x | x |  |

**offen** — Nicht aufgenommen, weil nicht eindeutig oder nicht linear in diesen Koordinaten:
- die Blockkappe aus FP3 (GA §1.5: „nicht gemeinsam linear“);
- R8 (7a), (7b) und (8) mit der vorzeichenfreien Größe w = t_λ − d_Y, die in GA nicht mit dem LP-Variablensatz verknüpft ist;
- Q23 und Q25 mit Δ_H und χ (GA §1.4, Zusatzdefekte ohne LP-Variable);
- die gewichteten Sammelzeilen C1, C7, C9, das gewichtete N2 und Q21 (laut GA Folgen der enthaltenen Zeilen);
- die affinen und stratumgebundenen Zeilen aus GA §1.6, mit Ausnahme der in §5 als Hypothese eingesetzten;
- DK und RET-c, die `fable-zweiv-lp.py` zusätzlich setzt. Für 63/13 reicht RET-v (Kontrolle in `opus-kette-63-13.md` Anhang B).

## 3. Optimum und Extremalprofil

**gerechnet (Programm)** — Ergebnisse:
- FULL: min x = 3/13, also **r/m = 63/13**.
- CERT: ebenfalls 63/13.
- Kontrollen: GA all ohne RET-v gibt 591/122, odd gibt 606/125. Der Primalvektor stimmt zeichengleich mit `opus-kette-63-13.md` Anhang B, Lauf „GA all, no extra“. Das Dual hat denselben Nenner 244, teilt aber R-aS und den Rest anders auf. Es ist ein anderes, gleichwertiges Zertifikat.

**gerechnet (Programm)** — Optimalseite von FULL:
- **Dimension 0**: Das Optimum ist ein einzelner Punkt, auch im vollen Raum der 32 LP-Variablen.
- Die Spannen in Anhang A haben überall min = max.
- Abbruchregel 1 greift nicht.

**gerechnet (Programm)** — Optimalseite von CERT:
- Dimension 6 im vollen Raum. Frei sind nur t, κ, η, t_λ, p und a_U, die in CERT keine Zeile binden.
- Projiziert auf (r, |Ω|, Δ_A) und auf alle Profilkoordinaten unten hat die Seite Dimension 0.

### Tabelle „Extremalprofil“ (m = 1; mal 26 ergibt ganze Zahlen)

| Größe | Wert | ×26 |
|---|---:|---:|
| r | 63/13 | 126 |
| \|Ω\| (Rang-zwei-Terme) | 21/13 | 42 |
| Δ_A | 6/13 | 12 |
| r − \|Ω\| | 42/13 | 84 |
| x | 3/13 | 6 |
| g, e, h*, v | 0 | 0 |
| u = u_S | 3/13 | 6 |
| d = d_Ω, d_Y | 3/26, 0 | 3, 0 |
| q | 3/26 | 3 |
| ℓ = ℓ₀ (GA) | 0 | 0 |
| n = s = L | 15/26 | 15 |
| t, N | 3/26 | 3 |
| B | 6/13 | 12 |
| R, EE, ν, a″_S, q_Y, e_Ω, η | 0 | 0 |
| ε = σ | 3/13 | 6 |
| δ_T | 3/26 | 3 |
| κ | 3/13 | 6 |
| D_S | 6/13 | 12 |
| t_λ = p = a_U | 3/26 | 3 |

**gerechnet (Programm)** — **Das Profil (r, ℓ, Δ_A) = (63, 27, 12)·m/13 bestätigt sich nicht.** Der einzige Optimalpunkt ist (63, 21, 6)·m/13. Dort gilt |Ω| = m + (4/3)·Δ_A, nicht m + (7/6)·Δ_A. Am Punkt (63, 27, 12)/13 liegt die Schranke des LP bei Δ_A = 12/13 bei r/m ≥ 2713/559 ≈ 4,8533 > 63/13. Dieser Punkt ist also unzulässig.

**gerechnet (Programm)** — Untere Hüllkurve r_min(Δ_A) von FULL, auf dem Bereich r ≤ 5m:

| Δ_A | r_min | \|Ω\|_max | (\|Ω\|_max − 1)/Δ_A |
|---|---|---|---|
| 0 | 44/9 | 10/9 | – |
| 2/27 | 263/54 | 65/54 | 11/4 |
| 1/12 | 409/84 | 17/14 | 18/7 |
| 3/8 | 543/112 | 171/112 | 59/42 |
| 141/346 | 1677/346 | 270/173 | 194/141 |
| **6/13** | **63/13** | **21/13** | **4/3** |
| 17/31 | 601/124 | 211/124 | 87/68 |
| 8/7 | 34/7 | 16/7 | 9/8 |
| 4 | 5 | 5 | 1 |

Zwischen den Knicken ist r_min linear (Anhang A). Die Lesart r ≥ 5m − Δ_A/6 gilt im LP **nicht**: Die Differenz r_min − (5 − Δ_A/6) wird bis −19/162 negativ. Bei CERT ist der Verlauf ähnlich: r_min(0) = 39/8, Minimum ebenfalls bei Δ_A = 6/13, Differenz bis −81/598. Bei Δ_A = 0 gibt FULL 44/9 und CERT 39/8.

## 4. Duales Zertifikat und aktive Zeilen

**gerechnet (Programm)** — FULL, Nenner 286. Man addiert die Gleichungen mit den Gewichten 110·DIM1 + 22·DIM2 + 80·(n=s+v) − 25·ell0 − 20·ell und zieht die folgenden Zeilen (LHS ≤ 0) ab:

| Zeile | Gewicht |
|---|---:|
| `q-g-d` | 105 |
| `B+R-eps-sig`, `eps-g-2d`, `nu+sig-g-2d` | je 85 |
| `DS-u-d-q`, `eO-EE` | je 60 |
| `u+us+qY-DS` | 40 |
| `R-aS` | 30 |
| `dO-d`, `DS-u-us-ell0` | je 25 |
| `EE-2R`, `L-n-5v`, `LPQ`, `RET-v` | je 20 |
| `N0` | 15 |

Als nichtnegativer Rest bleibt 10v + 10g + 550e + 220h* + 10R + 20ℓ. Es folgt 286x ≥ 66m, also x ≥ 3m/13. Die exakte Prüfung (c = Gᵀλ − Mᵀy + w, w ≥ 0, Primalwert = Dualwert) steht im Programm.

**gerechnet (Programm)** — CERT ergibt das Dual mit Nenner 78 aus RET §5 unverändert (Anhang A).

**gerechnet (Programm)** — In FULL sind am Optimum 44 Ungleichungen aktiv. Alle sind implizite Gleichungen der Optimalseite. Dazu kommen die Nullkoordinaten v, g, e, h*, R, EE, ν, ℓ₀, a″_S, q_Y, e_Ω, η und ℓ. Das Dual ist nicht eindeutig (die primale Ecke ist entartet). Deshalb weicht die Ableitung in §5 teils vom angegebenen Dualwert ab.

## 5. Hypothetische Zeilen aus PR #555 (AG, über GA)

**übernommen (Quelle)** — Übersetzung nach GA §1.5 und §1.6. Alle Zeilen stammen aus AG, sind laut `lage-n2m.md` nicht gegengelesen und haben laut GA die Art P/odd oder sind stratumgebunden. **Hypothese**: Ich setze sie hier auch in FULL ein, also auch für Charakteristik 2.
- `A1`: 3m + 2v + 19d_Y + 19e + 6h* + 2ν ≤ 10x + 5d_Ω (GA §1.5, AG §2.1, odd, allgemein).
- `S17`: 3m + 17d_Y + 17e + 4h* + 2ν ≤ 9x. Das ist die Zeile des Stratums d_Ω = 1 aus GA §1.6 ohne den affinen Summanden +6, also homogenisiert.
- `Stl`: t_λ ≤ v + h* (GA §1.6, Stratum d_Ω = 1).
- `dO=0`: Stratum d_Ω = 1 bzw. d_Ω = o(m), nach Normierung d_Ω = 0.
- `A4`: d_Ω = 0 ⇒ t_all = 0, mit t_λ ≤ t_all also t_λ = 0 (GA §1.5 und §1.6, AG A4).

`S17`, `Stl` und `A1` einzeln ohne `dO=0` sind stärker als die Quelle, weil sie die Zeilen über das Stratum hinaus setzen.

**gerechnet (Programm)** — Ergebnisse. dim gibt die Dimension der Optimalseite an, zuerst im vollen Raum, dann projiziert auf (r, |Ω|, Δ_A).

| Zusatz | FULL r/m | (r, \|Ω\|, Δ_A) am gefundenen Punkt | dim | odd r/m | dim |
|---|---|---|---|---|---|
| – | 63/13 | (63/13, 21/13, 6/13) | 0 / 0 | 606/125 | – |
| A1 | 606/125 | (606, 204, 60)/125 | 14 / 1 | 606/125 (unverändert) | 3 / 0 |
| S17 | 73/15 | (73/15, 9/5, 2/3) | 19 / 1 | 73/15 | 18 / 1 |
| Stl | 587/121 | (587, 183, 44)/121 | 2 / 0 | 267/55 | 4 / 0 |
| dO=0 | 301/62 | (301, 131, 60)/62 | 1 / 1 | 243/50 | 1 / 1 |
| A4 | 549/113 | (549, 189, 60)/113 | 1 / 0 | 161/33 | 7 / 1 |
| dO=0 + A1 (Stratum o(m)) | **243/50** | (243, 117, 60)/50 | 9 / 1 | 243/50 | 1 / 1 |
| dO=0 + S17 + Stl (Stratum d_Ω = 1) | **73/15** | (73/15, 5/3, 8/15) | 12 / 1 | 73/15 | 2 / 1 |
| dO=0 + A4 + A1 | 44/9 | (44/9, 256/225, 2/75) | 10 / 1 | 93/19 | 0 / 0 |
| alle fünf | 44/9 | (44/9, 41/30, 23/90) | 10 / 1 | 93/19 | 0 / 0 |
| A1 + S17 + Stl (ohne Stratum) | 73/15 | (73/15, 289/189, 374/945) | 19 / 1 | 73/15 | 18 / 1 |

**gerechnet (Programm)** — Lesart der Ergebnisse:
- Die Strata-Steigungen aus `lage-n2m.md` ergeben sich exakt: 243/50 aus d_Ω = 0 mit A1 und 73/15 aus d_Ω = 0 mit S17 und Stl. Beide gelten auch in FULL, wenn man die odd-Zeilen als Hypothese für Charakteristik 2 setzt.
- Im odd-System genügt für 243/50 schon d_Ω = 0. A1 bringt dort nichts zusätzlich.
- Eine Steigung über jedem Körper ergibt sich daraus nur, wenn die Zeilen auch bei 2 = 0 gelten und wenn das Stratum d_Ω = o(m) erzwungen wird. Die globale Zeile A1 allein hebt FULL auf 606/125, also genau auf den odd-Wert.
- Die hypothetischen Zeilen bewegen das Optimum. Abbruchregel 2 greift nicht.
- Mehrere hypothetische Optimalseiten haben Dimension über 2 im vollen Raum. In (r, |Ω|, Δ_A) haben sie höchstens Dimension 1: Der Wert von r ist fest, Δ_A ist es nicht. Die angegebenen Profile sind dann nur eine Ecke. Spannen habe ich für diese Läufe nicht gerechnet.

## 6. Test der Kappenlesart (Hypothese, keine Quellzeile)

**gerechnet (Programm)** — Zusatzzeile |Ω| ≤ m + c·Δ_A:

| c | FULL r/m | CERT r/m |
|---|---|---|
| 1 | 5 | 5 |
| 7/6 | 461/95 ≈ 4,8526 | 354/73 ≈ 4,8493 |
| 6/5 | 907/187 | 703/145 |
| 5/4 | 223/46 | 349/72 |
| 13/10 | 1042/215 | 1042/215 |
| 4/3 | 63/13 | 63/13 |
| 3/2 | 63/13 | 63/13 |

**gerechnet (Programm)** — Eine solche Kappe hebt das Optimum über 63/13, sobald c < 4/3 ist, nicht erst bei c < 7/6. Die Aussage der Begleitdatei §2 („erst bei c < 7/6“) und Fables Leitbeobachtung stimmen mit dem LP nicht überein. Am Optimum ist die Kappe genau mit c = 4/3 aktiv.

## 7. Ansatzstelle: Wirkung einer Verschärfung

**gerechnet (Programm)** — Ich verschärfe jeweils eine aktive Zeile a·z ≤ b zu a·z ≤ b − ε (m = 1, in der Skalierung der Tabelle in §2). Angegeben ist die rechtsseitige Ableitung dr/dε.
- Die Ableitung wurde aus zwei exakten Läufen mit ε = 10⁻⁴ und ε = 10⁻⁵ bestimmt. Beide geben überall denselben Quotienten („stable“).
- Da das Dual nicht eindeutig ist, ist das die größte Dualkomponente über die duale Optimalseite, nicht der Wert des einen Zertifikats in §4.
- Die Werte hängen von der Normierung der Zeile ab. Für den Vergleich von Zeilen mit verschiedenen Koeffizienten ist das zu beachten.

| Rang | Zeile (FULL) | dr/dε | Dual in §4 (×286) |
|---|---|---|---|
| 1 | `DS-u-d-q` (D_S ≤ u + d + q) | 5/26 | 60 |
| 1 | `dO-d` (d_Ω ≤ d) | 5/26 | 25 |
| 1 | `q-g-d` (q ≤ g + d) | 5/26 | 105 |
| 4 | `u+us+qY-DS` (u + u_S + q_Y ≤ D_S) | 11/65 | 40 |
| 5 | `nu-qY`, `us+nu-d-q` | 28/195 | 0 |
| 7 | `B+R-eps-sig`, `eps-g-2d`, `nu+sig-g-2d` (Q19-Teile), `eps-dO-tl`, `eps-nu-us`, `p+aU-us`, `sig-p-aU`, `sig-us`, `tl-dO-g`, `tl-q` | 9/130 | 85 bzw. 0 |
| 17 | `eO-EE` | 7/130 | 60 |
| 18 | `DS-u-us-ell0`, `qY-ell0`, `u-us-g` | 1/26 | 25 bzw. 0 |
| 21 | `EE-2R`, `R-aS` | 1/39 | 20, 30 |
| 23 | `L-n-5v`, `LPQ`, `RET-v`, `aU-dO`, `d-aU-ell`, `eps+sig-DS`, `p-q`, `sig-d-p`, `sig-dO-p`, `us-u` | 1/65 | 20, 20, 20, sonst 0 |
| 33 | `N0`, `Q24`, `R-EE`, `s-t-B`, `t+B-n` | 1/78 | 15 bzw. 0 |
| 38 | `EE-eO-2nu`, `eta-2nu` | 1/130 | 0 |
| 40 | `B-2t-kap`, `eta-eO`, `kap+2t-B-EE` | 1/156 | 0 |
| 43 | `Q20` | 1/195 | 0 |
| 44 | `n-L` | 1/390 | 0 |

**gerechnet (Programm)** — In CERT liegt `q-g-d` mit 7/78 vorn. Es folgen die drei Q19-Teile mit je 1/16, dann `eO-EE` mit 19/416, `DS-u-d-q`, `dO-d` und `qY-ell0` mit je 1/26 (Anhang A).

**offen** — Daraus ergibt sich als Liste der Ansatzstellen: Am meisten bringt eine Verschärfung der Paarraum- und Ω-Buchhaltung, also D_S ≤ u + d + q, q ≤ g + d und d_Ω ≤ d. Das Profil hat dort d_Y = 0, q = g + d und D_S = 2u. Danach folgt die untere D_S-Kappe u + u_S + q_Y ≤ D_S. Die Zeilen der Quadratik und von RET (LPQ, RET-v, L ≤ n + 5v) wirken mit 1/65 schwach. Ob sich eine dieser Zeilen verschärfen lässt, ist nicht Gegenstand dieser Rechnung.

## 8. Ergebnis in Kürze

**gerechnet (Programm)**
1. Das LP der 63/13-Zeilen (FULL) hat das eindeutige Optimum r/m = 63/13 im Profil (r, |Ω|, Δ_A) = (63, 21, 6)·m/13, mit g = e = h* = v = 0, d = d_Ω = q = 3m/26 und u = 3m/13. Die Optimalseite hat Dimension 0.
2. Fables Profil (63, 27, 12)/13 und die Kappe |Ω| ≤ m + (7/6)Δ_A sind keine Eigenschaft dieses LP. Die maßgebliche Kappe am Optimum hat c = 4/3. Jede Kappe mit c < 4/3 hebt den Wert.
3. Mit den AG-Zeilen als Hypothese ergeben sich 243/50 (d_Ω = o(m)) und 73/15 (d_Ω = 1) auch im charakteristikfreien System. Global gesetzt hebt A1 allein auf 606/125. Mit dem Stratum d_Ω = 0 und A4 steigt der Wert auf 44/9 in FULL und 93/19 in odd.
4. Die stärksten Hebel sind die Paarraum- und Ω-Zeilen D_S ≤ u + d + q, q ≤ g + d und d_Ω ≤ d.

## Anhang A. Programm und Rohausgabe

Programm: `erkundung/claudecode-extremalprofil.py` (SHA-256 `9aa594725479bfa4186d8b9857284cbafe85ddcbadb3965ab29a27daa2702a99`). Aufruf aus der Wurzel des Repos: `python3 -I -B erkundung/claudecode-extremalprofil.py`. Python 3.13.18, nur Standardbibliothek. Exakt rational (`fractions`), mit eigenem Simplexverfahren (Blandsche Regel). Jede Primal- und Duallösung wird exakt geprüft. Laufzeit 3m12.989s.

```text
python 3.13.18
source block sha256 cce210acb32745aedf0fd8c013d52a8a93ccd6b891384847572527e5f2e72fb7
variables x v g d e h n s t B R EE eps sig nu dT kap u dO q us ell0 DS aS L qY eO eta tl p aU ell

##### 0. Controls
=== GA all (control, no RET-v)
rows: 5 equations, 66 inequalities
optimum x/m = 27/122, r/m = 591/122 = 4.844262
primal (m=1): r=591/122, Omega=201/122, DeltaA=30/61, r-Omega=195/61, x=27/122, g=3/122, u=15/61, dO=6/61, dY=0, q=15/122, d=6/61, ell=0, ell0=0, e=0, h=0, v=0, n=36/61, s=36/61, t=9/61, B=27/61, N=9/61, R=0, EE=0, eps=27/122, sig=27/122, nu=0, dT=18/61, kap=9/61, us=27/122, DS=57/122, aS=0, L=36/61, qY=0, eO=0, eta=0, tl=15/122, p=15/122, aU=6/61
tight: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'tl-dO-g', 'tl-q', 'eps-dO-tl']
dual denominator 244
  eq   {'DIM1': 100, 'DIM2': 18, 'ell0': -45}
  le   {'s-t-B': 50, 'EE-2R': 30, 'B+R-eps-sig': 65, 'eps-g-2d': 65, 'nu+sig-g-2d': 65, 'R43': 10, 'kap+2t-B-EE': 30, 'dO-d': 45, 'q-g-d': 105, 'us+nu-d-q': 60, 'DS-u-us-ell0': 45, 'R-aS': 30, 'N0': 15}
  rest {'v': 100, 'e': 470, 'h': 190, 'R': 50, 'nu': 40}
(0.3s)
=== GA odd (control)
rows: 6 equations, 72 inequalities
optimum x/m = 6/25, r/m = 606/125 = 4.848000
primal (m=1): r=606/125, Omega=204/125, DeltaA=12/25, r-Omega=402/125, x=6/25, g=0, u=6/25, dO=3/25, dY=0, q=3/25, d=3/25, ell=0, ell0=0, e=0, h=0, v=0, n=72/125, s=72/125, t=3/25, B=57/125, N=3/25, R=3/125, EE=6/125, eps=6/25, sig=6/25, nu=0, dT=0, kap=33/125, us=6/25, DS=12/25, aS=3/125, L=72/125, qY=0, eO=6/125, eta=0, tl=3/25, p=3/25, aU=3/25
tight: ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 25
  eq   {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'dT=0': -2}
  le   {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 20, 'dO-d': 4, 'q-g-d': 4, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, 'sig-eps+nu': 10, 'global-pair': 2}
  rest {'v': 9, 'g': 5, 'e': 48, 'h': 19, 'nu': 10}
(0.3s)

##### 1. Main system
=== FULL = GA all + RET-v
rows: 5 equations, 67 inequalities
optimum x/m = 3/13, r/m = 63/13 = 4.846154
primal (m=1): r=63/13, Omega=21/13, DeltaA=6/13, r-Omega=42/13, x=3/13, g=0, u=3/13, dO=3/26, dY=0, q=3/26, d=3/26, ell=0, ell0=0, e=0, h=0, v=0, n=15/26, s=15/26, t=3/26, B=6/13, N=3/26, R=0, EE=0, eps=3/13, sig=3/13, nu=0, dT=3/26, kap=3/13, us=3/13, DS=6/13, aS=0, L=15/26, qY=0, eO=0, eta=0, tl=3/26, p=3/26, aU=3/26
tight: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v']
dual denominator 286
  eq   {'DIM1': 110, 'DIM2': 22, 'n=s+v': 80, 'ell0': -25, 'ell': -20}
  le   {'EE-2R': 20, 'B+R-eps-sig': 85, 'eps-g-2d': 85, 'nu+sig-g-2d': 85, 'dO-d': 25, 'q-g-d': 105, 'DS-u-us-ell0': 25, 'DS-u-d-q': 60, 'u+us+qY-DS': 40, 'R-aS': 30, 'N0': 15, 'L-n-5v': 20, 'eO-EE': 60, 'LPQ': 20, 'RET-v': 20}
  rest {'v': 10, 'g': 10, 'e': 550, 'h': 220, 'R': 10, 'ell': 20}
implicit equalities of the optimal face: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v']
coordinates fixed to 0 on the optimal face: ['v', 'g', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'aS', 'qY', 'eO', 'eta', 'ell']
dimension of the optimal face (all 32 LP variables): 0
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 0
ranges on the optimal face (min .. max):
  r=63/13..63/13, Omega=21/13..21/13, DeltaA=6/13..6/13, r-Omega=42/13..42/13, x=3/13..3/13, g=0..0, u=3/13..3/13, dO=3/26..3/26, dY=0..0, q=3/26..3/26, d=3/26..3/26, ell=0..0, ell0=0..0, e=0..0, h=0..0, v=0..0, n=15/26..15/26, s=15/26..15/26, t=3/26..3/26, B=6/13..6/13, N=3/26..3/26, R=0..0, EE=0..0, eps=3/13..3/13, sig=3/13..3/13, nu=0..0, dT=3/26..3/26, kap=3/13..3/13, us=3/13..3/13, DS=6/13..6/13, aS=0..0, L=15/26..15/26, qY=0..0, eO=0..0, eta=0..0, tl=3/26..3/26, p=3/26..3/26, aU=3/26..3/26
sensitivity: tighten one row  a.z <= b  to  a.z <= b - eps (m=1); dr/deps = (dx/deps)/5
  row            dual y     dx/deps      dr/deps      check eps   
  DS-u-d-q       30/143     25/26        5/26         stable      
  dO-d           25/286     25/26        5/26         stable      
  q-g-d          105/286    25/26        5/26         stable      
  u+us+qY-DS     20/143     11/13        11/65        stable      
  nu-qY          0          28/39        28/195       stable      
  us+nu-d-q      0          28/39        28/195       stable      
  B+R-eps-sig    85/286     9/26         9/130        stable      
  eps-dO-tl      0          9/26         9/130        stable      
  eps-g-2d       85/286     9/26         9/130        stable      
  eps-nu-us      0          9/26         9/130        stable      
  nu+sig-g-2d    85/286     9/26         9/130        stable      
  p+aU-us        0          9/26         9/130        stable      
  sig-p-aU       0          9/26         9/130        stable      
  sig-us         0          9/26         9/130        stable      
  tl-dO-g        0          9/26         9/130        stable      
  tl-q           0          9/26         9/130        stable      
  eO-EE          30/143     7/26         7/130        stable      
  DS-u-us-ell0   25/286     5/26         1/26         stable      
  qY-ell0        0          5/26         1/26         stable      
  u-us-g         0          5/26         1/26         stable      
  EE-2R          10/143     5/39         1/39         stable      
  R-aS           15/143     5/39         1/39         stable      
  L-n-5v         10/143     1/13         1/65         stable      
  LPQ            10/143     1/13         1/65         stable      
  RET-v          10/143     1/13         1/65         stable      
  aU-dO          0          1/13         1/65         stable      
  d-aU-ell       0          1/13         1/65         stable      
  eps+sig-DS     0          1/13         1/65         stable      
  p-q            0          1/13         1/65         stable      
  sig-d-p        0          1/13         1/65         stable      
  sig-dO-p       0          1/13         1/65         stable      
  us-u           0          1/13         1/65         stable      
  N0             15/286     5/78         1/78         stable      
  Q24            0          5/78         1/78         stable      
  R-EE           0          5/78         1/78         stable      
  s-t-B          0          5/78         1/78         stable      
  t+B-n          0          5/78         1/78         stable      
  EE-eO-2nu      0          1/26         1/130        stable      
  eta-2nu        0          1/26         1/130        stable      
  B-2t-kap       0          5/156        1/156        stable      
  eta-eO         0          5/156        1/156        stable      
  kap+2t-B-EE    0          5/156        1/156        stable      
  Q20            0          1/39         1/195        stable      
  n-L            0          1/78         1/390        stable      
(74.9s)
--- lower envelope of r over DeltaA (x <= m, i.e. r <= 5m) for FULL = GA all + RET-v
  DeltaA     x_min      r_min      Omega_max  (Omega_max-1)/DeltaA
  0          4/9        44/9       10/9       -         
  2/27       19/54      263/54     65/54      11/4      
  1/12       29/84      409/84     17/14      18/7      
  3/8        27/112     543/112    171/112    59/42     
  141/346    81/346     1677/346   270/173    194/141   
  6/13       3/13       63/13      21/13      4/3       
  17/31      29/124     601/124    211/124    87/68     
  8/7        2/7        34/7       16/7       9/8       
  4          1          5          5          1         
  on [0, 2/27]: r_min = 44/9 + (-1/4)*DeltaA
  on [2/27, 1/12]: r_min = 205/42 + (-1/7)*DeltaA
  on [1/12, 3/8]: r_min = 39/8 + (-1/14)*DeltaA
  on [3/8, 141/346]: r_min = 681/140 + (-3/70)*DeltaA
  on [141/346, 6/13]: r_min = 131/27 + (-1/81)*DeltaA
  on [6/13, 17/31]: r_min = 339/70 + (1/140)*DeltaA
  on [17/31, 8/7]: r_min = 208/43 + (3/172)*DeltaA
  on [8/7, 4]: r_min = 24/5 + (1/20)*DeltaA
  min over breakpoints of r_min - (5 - DeltaA/6) = -19/162

##### 2. Certificate system
=== CERT = certificate rows of Z63 + RET-v
rows: 5 equations, 15 inequalities
optimum x/m = 3/13, r/m = 63/13 = 4.846154
primal (m=1): r=63/13, Omega=21/13, DeltaA=6/13, r-Omega=42/13, x=3/13, g=0, u=3/13, dO=3/26, dY=0, q=3/26, d=3/26, ell=0, ell0=0, e=0, h=0, v=0, n=15/26, s=15/26, t=0, B=6/13, N=3/26, R=0, EE=0, eps=3/13, sig=3/13, nu=0, dT=3/26, kap=0, us=3/13, DS=6/13, aS=0, L=15/26, qY=0, eO=0, eta=0, tl=0, p=0, aU=0
tight: ['EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'dO-d', 'q-g-d', 'us+nu-d-q', 'DS-u-d-q', 'R-aS', 'N0', 'qY-ell0', 'L-n-5v', 'eO-EE', 'LPQ', 'RET-v']
dual denominator 78
  eq   {'DIM1': 30, 'DIM2': 6, 'n=s+v': 20, 'ell0': -10, 'ell': -5}
  le   {'EE-2R': 5, 'B+R-eps-sig': 20, 'eps-g-2d': 20, 'nu+sig-g-2d': 20, 'dO-d': 10, 'q-g-d': 35, 'us+nu-d-q': 5, 'DS-u-d-q': 15, 'R-aS': 5, 'N0': 5, 'qY-ell0': 10, 'L-n-5v': 5, 'eO-EE': 15, 'LPQ': 5, 'RET-v': 5}
  rest {'v': 5, 'e': 150, 'h': 60, 'aS': 5, 'ell': 5}
implicit equalities of the optimal face: ['EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'dO-d', 'q-g-d', 'us+nu-d-q', 'DS-u-d-q', 'R-aS', 'N0', 'qY-ell0', 'L-n-5v', 'eO-EE', 'LPQ', 'RET-v']
coordinates fixed to 0 on the optimal face: ['v', 'g', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'aS', 'qY', 'eO', 'ell']
dimension of the optimal face (all 32 LP variables): 6
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 0
ranges on the optimal face (min .. max):
  r=63/13..63/13, Omega=21/13..21/13, DeltaA=6/13..6/13, r-Omega=42/13..42/13, x=3/13..3/13, g=0..0, u=3/13..3/13, dO=3/26..3/26, dY=0..0, q=3/26..3/26, d=3/26..3/26, ell=0..0, ell0=0..0, e=0..0, h=0..0, v=0..0, n=15/26..15/26, s=15/26..15/26, t=0..inf, B=6/13..6/13, N=3/26..3/26, R=0..0, EE=0..0, eps=3/13..3/13, sig=3/13..3/13, nu=0..0, dT=3/26..3/26, kap=0..inf, us=3/13..3/13, DS=6/13..6/13, aS=0..0, L=15/26..15/26, qY=0..0, eO=0..0, eta=0..inf, tl=0..inf, p=0..inf, aU=0..inf
sensitivity: tighten one row  a.z <= b  to  a.z <= b - eps (m=1); dr/deps = (dx/deps)/5
  row            dual y     dx/deps      dr/deps      check eps   
  q-g-d          35/78      35/78        7/78         stable      
  B+R-eps-sig    10/39      5/16         1/16         stable      
  eps-g-2d       10/39      5/16         1/16         stable      
  nu+sig-g-2d    10/39      5/16         1/16         stable      
  eO-EE          5/26       95/416       19/416       stable      
  DS-u-d-q       5/26       5/26         1/26         stable      
  dO-d           5/39       5/26         1/26         stable      
  qY-ell0        5/39       5/26         1/26         stable      
  R-aS           5/78       5/39         1/39         stable      
  EE-2R          5/78       5/52         1/52         stable      
  L-n-5v         5/78       15/208       3/208        stable      
  LPQ            5/78       15/208       3/208        stable      
  RET-v          5/78       15/208       3/208        stable      
  N0             5/78       5/78         1/78         stable      
  us+nu-d-q      5/78       5/78         1/78         stable      
(1.4s)
--- lower envelope of r over DeltaA (x <= m, i.e. r <= 5m) for CERT = certificate rows of Z63 + RET-v
  DeltaA     x_min      r_min      Omega_max  (Omega_max-1)/DeltaA
  0          3/8        39/8       9/8        -         
  15/299     84/299     1452/299   357/299    58/15     
  5/54       7/27       131/27     67/54      13/5      
  60/527     132/527    2556/527   666/527    139/60    
  60/349     84/349     1692/349   462/349    113/60    
  6/13       3/13       63/13      21/13      4/3       
  1          1/4        97/20      43/20      23/20     
  4          1          5          5          1         
  on [0, 15/299]: r_min = 39/8 + (-3/8)*DeltaA
  on [15/299, 5/54]: r_min = 666/137 + (-14/137)*DeltaA
  on [5/54, 60/527]: r_min = 588/121 + (-10/121)*DeltaA
  on [60/527, 60/349]: r_min = 432/89 + (-3/89)*DeltaA
  on [60/349, 6/13]: r_min = 354/73 + (-1/146)*DeltaA
  on [6/13, 1]: r_min = 339/70 + (1/140)*DeltaA
  on [1, 4]: r_min = 24/5 + (1/20)*DeltaA
  min over breakpoints of r_min - (5 - DeltaA/6) = -81/598

##### 3. Hypothetical rows (AG via GA), on FULL and on GA odd
=== FULL = GA all + RET-v + A1
rows: 5 equations, 68 inequalities
optimum x/m = 6/25, r/m = 606/125 = 4.848000
primal (m=1): r=606/125, Omega=204/125, DeltaA=12/25, r-Omega=402/125, x=6/25, g=0, u=6/25, dO=3/25, dY=0, q=3/25, d=3/25, ell=0, ell0=0, e=0, h=0, v=0, n=72/125, s=72/125, t=3/25, B=57/125, N=3/25, R=3/125, EE=3/125, eps=6/25, sig=6/25, nu=0, dT=21/125, kap=6/25, us=6/25, DS=12/25, aS=3/125, L=72/125, qY=0, eO=3/125, eta=0, tl=3/25, p=3/25, aU=3/25
tight: ['s-t-B', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v', 'H:A1']
dual denominator 25
  eq   {'DIM1': 5}
  le   {'dO-d': 48, 'H:A1': 2}
  rest {'v': 9, 'g': 5, 'e': 48, 'h': 17, 'nu': 4}
implicit equalities of the optimal face: ['s-t-B', 't+B-n', 'dO-d', 'us-u', 'u-us-g', 'nu-qY', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'H:A1']
coordinates fixed to 0 on the optimal face: ['v', 'g', 'e', 'h', 'nu', 'qY', 'eta']
dimension of the optimal face (all 32 LP variables): 14
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 2
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 5
(5.5s)
=== FULL = GA all + RET-v + S17
rows: 5 equations, 68 inequalities
optimum x/m = 1/3, r/m = 73/15 = 4.866667
primal (m=1): r=73/15, Omega=9/5, DeltaA=2/3, r-Omega=46/15, x=1/3, g=0, u=1/3, dO=1/6, dY=0, q=1/6, d=1/6, ell=0, ell0=0, e=0, h=0, v=0, n=17/30, s=17/30, t=17/90, B=17/45, N=17/90, R=119/1080, EE=17/135, eps=1/3, sig=1/3, nu=0, dT=17/45, kap=17/135, us=1/3, DS=2/3, aS=1/6, L=17/30, qY=0, eO=17/135, eta=0, tl=1/6, p=1/6, aU=1/6
tight: ['s-t-B', '2t-B-2nu', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'R43', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'aS-d', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'new-kernel', 'dT-h-v-B', 'dT-2v-B', 'dT-2N', 'dT-2(N-t)-B', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v', 'H:S17']
dual denominator 9
  eq   {}
  le   {'dO-d': 17, 'H:S17': 1}
  rest {'e': 17, 'h': 4, 'nu': 2}
implicit equalities of the optimal face: ['dO-d', 'nu-qY', 'Q20', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'H:S17']
coordinates fixed to 0 on the optimal face: ['e', 'h', 'nu', 'qY', 'eta']
dimension of the optimal face (all 32 LP variables): 19
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 4
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 7
(4.5s)
=== FULL = GA all + RET-v + Stl
rows: 5 equations, 68 inequalities
optimum x/m = 31/121, r/m = 587/121 = 4.851240
primal (m=1): r=587/121, Omega=183/121, DeltaA=4/11, r-Omega=404/121, x=31/121, g=0, u=2/11, dO=1/11, dY=0, q=1/11, d=1/11, ell=0, ell0=0, e=0, h=0, v=9/121, n=65/121, s=56/121, t=14/121, B=42/121, N=23/121, R=0, EE=0, eps=20/121, sig=2/11, nu=0, dT=46/121, kap=14/121, us=2/11, DS=4/11, aS=0, L=92/121, qY=0, eO=0, eta=0, tl=9/121, p=1/11, aU=1/11
tight: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'eps-dO-tl', 'H:Stl']
dual denominator 726
  eq   {'DIM1': 230, 'DIM2': 62, 'ell0': -150}
  le   {'s-t-B': 175, 'EE-2R': 105, 'B+R-eps-sig': 230, 'nu+sig-g-2d': 230, 'R43': 35, 'kap+2t-B-EE': 105, 'dO-d': 380, 'q-g-d': 350, 'us+nu-d-q': 200, 'DS-u-us-ell0': 150, 'N0': 50, 'eps-dO-tl': 230, 'H:Stl': 230}
  rest {'g': 120, 'e': 1390, 'h': 310, 'R': 70, 'nu': 140, 'aS': 100}
implicit equalities of the optimal face: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'eps-dO-tl', 'H:Stl']
coordinates fixed to 0 on the optimal face: ['g', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'aS', 'qY', 'eO', 'eta', 'ell']
dimension of the optimal face (all 32 LP variables): 2
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 1
(5.7s)
=== FULL = GA all + RET-v + dO=0
rows: 6 equations, 67 inequalities
optimum x/m = 17/62, r/m = 301/62 = 4.854839
primal (m=1): r=301/62, Omega=131/62, DeltaA=30/31, r-Omega=85/31, x=17/62, g=15/62, u=15/31, dO=0, dY=0, q=15/62, d=0, ell=0, ell0=0, e=0, h=0, v=1/31, n=21/31, s=20/31, t=5/31, B=15/31, N=6/31, R=0, EE=0, eps=15/62, sig=15/62, nu=0, dT=10/31, kap=5/31, us=15/62, DS=45/62, aS=0, L=26/31, qY=0, eO=0, eta=0, tl=15/62, p=15/62, aU=0
tight: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v']
dual denominator 372
  eq   {'DIM1': 100, 'DIM2': 34, 'n=s+v': 80, 'H:dO=0': -440}
  le   {'s-t-B': 75, 'EE-d': 65, 'B+R-eps-sig': 220, 'nu+sig-g-2d': 180, 'R43': 15, 'kap+2t-B-EE': 45, 'q-g-d': 40, 'sig-us': 40, 'DS-u-d-q': 40, 'u+us+qY-DS': 40, 'L-n-5v': 20, 'eO-EE': 60, 'LPQ': 20, 'tl-dO-g': 220, 'eps-dO-tl': 220, 'RET-v': 20}
  rest {'d': 205, 'e': 710, 'h': 270, 'R': 140, 'nu': 80}
implicit equalities of the optimal face: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v']
coordinates fixed to 0 on the optimal face: ['d', 'e', 'h', 'R', 'EE', 'nu', 'dO', 'aS', 'qY', 'eO', 'eta', 'aU']
dimension of the optimal face (all 32 LP variables): 1
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 1
(3.5s)
=== FULL = GA all + RET-v + A4
rows: 6 equations, 67 inequalities
optimum x/m = 33/113, r/m = 549/113 = 4.858407
primal (m=1): r=549/113, Omega=189/113, DeltaA=60/113, r-Omega=360/113, x=33/113, g=0, u=30/113, dO=15/113, dY=0, q=15/113, d=15/113, ell=0, ell0=0, e=0, h=0, v=3/113, n=63/113, s=60/113, t=15/113, B=45/113, N=18/113, R=0, EE=0, eps=15/113, sig=30/113, nu=0, dT=30/113, kap=15/113, us=30/113, DS=60/113, aS=15/113, L=78/113, qY=0, eO=0, eta=0, tl=0, p=15/113, aU=15/113
tight: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'aS-d', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'eps-dO-tl', 'RET-v']
dual denominator 678
  eq   {'DIM1': 150, 'DIM2': 66, 'n=s+v': 120, 'ell0': -60, 'H:A4': -430}
  le   {'s-t-B': 175, 'EE-2R': 135, 'B+R-eps-sig': 430, 'nu+sig-g-2d': 370, 'R43': 35, 'kap+2t-B-EE': 105, 'dO-d': 490, 'q-g-d': 60, 'us-u': 60, 'sig-us': 60, 'DS-u-us-ell0': 60, 'u+us+qY-DS': 60, 'L-n-5v': 30, 'eO-EE': 90, 'LPQ': 30, 'eps-dO-tl': 430, 'RET-v': 30}
  rest {'g': 320, 'e': 1290, 'h': 480, 'R': 40, 'nu': 170}
implicit equalities of the optimal face: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'eps-dO-tl', 'RET-v']
coordinates fixed to 0 on the optimal face: ['g', 'e', 'h', 'R', 'EE', 'nu', 'ell0', 'qY', 'eO', 'eta', 'tl', 'ell']
dimension of the optimal face (all 32 LP variables): 1
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 0
(3.0s)
=== FULL = GA all + RET-v + dO=0 + A1
rows: 6 equations, 68 inequalities
optimum x/m = 3/10, r/m = 243/50 = 4.860000
primal (m=1): r=243/50, Omega=117/50, DeltaA=6/5, r-Omega=63/25, x=3/10, g=3/10, u=3/5, dO=0, dY=0, q=3/10, d=0, ell=0, ell0=0, e=0, h=0, v=0, n=18/25, s=18/25, t=3/25, B=3/5, N=3/25, R=0, EE=0, eps=3/10, sig=3/10, nu=0, dT=3/25, kap=9/25, us=3/10, DS=9/10, aS=0, L=18/25, qY=0, eO=0, eta=0, tl=3/10, p=3/10, aU=0
tight: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'RET-v', 'H:A1']
dual denominator 10
  eq   {'H:dO=0': -24}
  le   {'H:A1': 1}
  rest {'v': 2, 'd': 19, 'e': 19, 'h': 6, 'nu': 2}
implicit equalities of the optimal face: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'sig-d-p', 'sig-dO-p', 'p-sig', 'aU-dO', 'sig-p-aU', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'H:A1']
coordinates fixed to 0 on the optimal face: ['v', 'd', 'e', 'h', 'R', 'EE', 'nu', 'dO', 'aS', 'qY', 'eO', 'eta', 'aU']
dimension of the optimal face (all 32 LP variables): 9
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 2
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 4
(4.3s)
=== FULL = GA all + RET-v + dO=0 + S17 + Stl
rows: 6 equations, 69 inequalities
optimum x/m = 1/3, r/m = 73/15 = 4.866667
primal (m=1): r=73/15, Omega=5/3, DeltaA=8/15, r-Omega=16/5, x=1/3, g=8/45, u=8/45, dO=0, dY=0, q=8/45, d=0, ell=8/45, ell0=8/45, e=0, h=0, v=7/45, n=26/45, s=19/45, t=26/225, B=1/3, N=11/45, R=0, EE=0, eps=7/45, sig=8/45, nu=0, dT=22/45, kap=23/225, us=8/45, DS=16/45, aS=0, L=44/45, qY=0, eO=0, eta=0, tl=7/45, p=8/45, aU=0
tight: ['EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-h-v-B', 'dT-2N', 'eps-dO-tl', 'H:S17', 'H:Stl']
dual denominator 9
  eq   {'H:dO=0': -17}
  le   {'H:S17': 1}
  rest {'d': 17, 'e': 17, 'h': 4, 'nu': 2}
implicit equalities of the optimal face: ['EE-d', 'EE-2R', 'R-EE', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'sig-d-p', 'sig-dO-p', 'p-sig', 'aU-dO', 'sig-p-aU', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'H:S17']
coordinates fixed to 0 on the optimal face: ['d', 'e', 'h', 'R', 'EE', 'nu', 'dO', 'aS', 'qY', 'eO', 'eta', 'aU']
dimension of the optimal face (all 32 LP variables): 12
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 3
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 5
(4.9s)
=== FULL = GA all + RET-v + dO=0 + A4 + A1
rows: 7 equations, 68 inequalities
optimum x/m = 4/9, r/m = 44/9 = 4.888889
primal (m=1): r=44/9, Omega=256/225, DeltaA=2/75, r-Omega=844/225, x=4/9, g=0, u=1/75, dO=0, dY=1/75, q=1/75, d=1/75, ell=1/75, ell0=0, e=0, h=4/45, v=74/225, n=26/75, s=4/225, t=1/225, B=1/75, N=1/3, R=0, EE=0, eps=0, sig=1/75, nu=0, dT=97/225, kap=1/225, us=1/75, DS=2/75, aS=1/75, L=17/9, qY=0, eO=0, eta=0, tl=0, p=1/75, aU=0
tight: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu-eps', 'R-eps', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'q-g-d', 'us-u', 'u-us-g', 'sig-us', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'u+us+qY-DS', 'aS-d', 'nu-qY', 'qY-ell0', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'new-kernel', 'dT-h-v-B', 'tl-dO-g', 'eps-dO-tl', 'H:A1']
dual denominator 27
  eq   {'DIM1': -15, 'DIM2': 4, 'n=s+v': 15, 'H:dO=0': -90, 'H:A4': -45}
  le   {'EE-2R': 15, 'B+R-eps-sig': 45, 'q-g-d': 45, 'sig-dO-p': 45, 'p-q': 45, 'L-dimS': 5, 'eO-EE': 15, 'eta-eO': 15, 'new-kernel': 5, 'eps-dO-tl': 45}
  rest {'e': 45, 'R': 15}
implicit equalities of the optimal face: ['EE-2R', 'R-EE', 'B+R-eps-sig', 'nu-eps', 'R-eps', 'B-2t-kap', 'kap+2t-B-EE', 'q-g-d', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'sig-p-aU', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'new-kernel', 'eps-dO-tl']
coordinates fixed to 0 on the optimal face: ['e', 'R', 'EE', 'eps', 'nu', 'dO', 'eO', 'eta', 'tl', 'aU']
dimension of the optimal face (all 32 LP variables): 10
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 4
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 5
(4.0s)
=== FULL = GA all + RET-v + dO=0 + A4 + A1 + S17 + Stl
rows: 7 equations, 70 inequalities
optimum x/m = 4/9, r/m = 44/9 = 4.888889
primal (m=1): r=44/9, Omega=41/30, DeltaA=23/90, r-Omega=317/90, x=4/9, g=1/18, u=1/10, dO=0, dY=2/45, q=1/10, d=2/45, ell=1/10, ell0=1/18, e=0, h=0, v=3/10, n=13/30, s=2/15, t=1/30, B=1/10, N=1/3, R=0, EE=0, eps=0, sig=1/10, nu=0, dT=2/5, kap=1/30, us=1/10, DS=1/5, aS=2/45, L=11/6, qY=0, eO=0, eta=0, tl=0, p=1/10, aU=0
tight: ['s-t-B', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'nu-eps', 'R-eps', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'q-g-d', 'us-u', 'sig-us', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'u+us+qY-DS', 'aS-d', 'nu-qY', 'Q20', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'new-kernel', 'dT-h-v-B', 'eps-dO-tl', 'H:A1']
dual denominator 27
  eq   {'DIM1': -15, 'DIM2': 4, 'n=s+v': 15, 'H:dO=0': -90, 'H:A4': -45}
  le   {'EE-2R': 15, 'B+R-eps-sig': 45, 'q-g-d': 45, 'sig-dO-p': 45, 'p-q': 45, 'L-dimS': 5, 'eO-EE': 15, 'eta-eO': 15, 'new-kernel': 5, 'eps-dO-tl': 45}
  rest {'e': 45, 'R': 15}
implicit equalities of the optimal face: ['EE-2R', 'R-EE', 'B+R-eps-sig', 'nu-eps', 'R-eps', 'B-2t-kap', 'kap+2t-B-EE', 'q-g-d', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'sig-p-aU', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'new-kernel', 'eps-dO-tl']
coordinates fixed to 0 on the optimal face: ['e', 'R', 'EE', 'eps', 'nu', 'dO', 'eO', 'eta', 'tl', 'aU']
dimension of the optimal face (all 32 LP variables): 10
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 4
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 5
(4.0s)
=== FULL = GA all + RET-v + A1 + S17 + Stl
rows: 5 equations, 70 inequalities
optimum x/m = 1/3, r/m = 73/15 = 4.866667
primal (m=1): r=73/15, Omega=289/189, DeltaA=374/945, r-Omega=3154/945, x=1/3, g=0, u=187/945, dO=59/405, dY=0, q=148/2835, d=59/405, ell=0, ell0=0, e=0, h=0, v=17/405, n=221/405, s=68/135, t=17/135, B=17/45, N=68/405, R=0, EE=0, eps=76/405, sig=187/945, nu=0, dT=136/405, kap=17/135, us=187/945, DS=374/945, aS=0, L=272/405, qY=0, eO=0, eta=0, tl=17/405, p=148/2835, aU=59/405
tight: ['s-t-B', 'EE-2R', 'R-EE', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'dT-2N', 'eps-dO-tl', 'RET-v', 'H:S17', 'H:Stl']
dual denominator 9
  eq   {}
  le   {'dO-d': 17, 'H:S17': 1}
  rest {'e': 17, 'h': 4, 'nu': 2}
implicit equalities of the optimal face: ['dO-d', 'nu-qY', 'Q20', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'H:S17']
coordinates fixed to 0 on the optimal face: ['e', 'h', 'nu', 'qY', 'eta']
dimension of the optimal face (all 32 LP variables): 19
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 4
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 7
(6.9s)
=== GA odd (control) + A1
rows: 6 equations, 73 inequalities
optimum x/m = 6/25, r/m = 606/125 = 4.848000
primal (m=1): r=606/125, Omega=204/125, DeltaA=12/25, r-Omega=402/125, x=6/25, g=0, u=6/25, dO=3/25, dY=0, q=3/25, d=3/25, ell=0, ell0=0, e=0, h=0, v=0, n=72/125, s=72/125, t=3/25, B=57/125, N=3/25, R=3/125, EE=6/125, eps=6/25, sig=6/25, nu=0, dT=0, kap=33/125, us=6/25, DS=12/25, aS=3/125, L=72/125, qY=0, eO=6/125, eta=0, tl=3/25, p=3/25, aU=3/25
tight: ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:A1']
dual denominator 25
  eq   {'DIM1': 9, 'DIM2': 2, 'n=s+v': 10, 'dT=0': -2}
  le   {'EE-2R': 6, 'B+R-eps-sig': 12, 'eps-g-2d': 20, 'dO-d': 4, 'q-g-d': 4, 'L-n-5v': 2, 'eO-EE': 6, 'LPQ': 2, 'sig-eps+nu': 10, 'global-pair': 2}
  rest {'v': 9, 'g': 5, 'e': 48, 'h': 19, 'nu': 10}
implicit equalities of the optimal face: ['s-t-B', 'EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:A1']
coordinates fixed to 0 on the optimal face: ['v', 'g', 'e', 'h', 'nu', 'dT', 'ell0', 'qY', 'eta', 'ell']
dimension of the optimal face (all 32 LP variables): 3
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 1
(5.9s)
=== GA odd (control) + S17
rows: 6 equations, 73 inequalities
optimum x/m = 1/3, r/m = 73/15 = 4.866667
primal (m=1): r=73/15, Omega=9/5, DeltaA=2/3, r-Omega=46/15, x=1/3, g=0, u=1/3, dO=1/6, dY=0, q=1/6, d=1/6, ell=0, ell0=0, e=0, h=0, v=0, n=17/30, s=17/30, t=8/45, B=7/18, N=8/45, R=1/6, EE=1/6, eps=1/3, sig=1/3, nu=0, dT=0, kap=1/5, us=1/3, DS=2/3, aS=1/6, L=17/30, qY=0, eO=1/6, eta=0, tl=1/6, p=1/6, aU=1/6
tight: ['s-t-B', 'EE-d', 'R-EE', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'H:S17']
dual denominator 9
  eq   {}
  le   {'dO-d': 17, 'H:S17': 1}
  rest {'e': 17, 'h': 4, 'nu': 2}
implicit equalities of the optimal face: ['dO-d', 'nu-qY', 'Q20', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'H:S17']
coordinates fixed to 0 on the optimal face: ['e', 'h', 'nu', 'dT', 'qY', 'eta']
dimension of the optimal face (all 32 LP variables): 18
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 4
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 6
(6.2s)
=== GA odd (control) + Stl
rows: 6 equations, 73 inequalities
optimum x/m = 3/11, r/m = 267/55 = 4.854545
primal (m=1): r=267/55, Omega=83/55, DeltaA=4/11, r-Omega=184/55, x=3/11, g=0, u=2/11, dO=1/11, dY=0, q=1/11, d=1/11, ell=0, ell0=0, e=0, h=0, v=1/11, n=29/55, s=24/55, t=36/275, B=4/11, N=9/55, R=0, EE=0, eps=2/11, sig=2/11, nu=0, dT=0, kap=28/275, us=2/11, DS=4/11, aS=1/55, L=54/55, qY=0, eO=0, eta=0, tl=1/11, p=1/11, aU=1/11
tight: ['EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:Stl']
dual denominator 11
  eq   {'DIM1': 3, 'DIM2': 1, 'n=s+v': 5, 'dT=0': -1}
  le   {'EE-2R': 3, 'B+R-eps-sig': 6, 'eps-g-2d': 7, 'dO-d': 5, 'q-g-d': 2, 'L-n-5v': 1, 'eO-EE': 3, 'LPQ': 1, 'eps-dO-tl': 3, 'sig-eps+nu': 5, 'global-pair': 1, 'H:Stl': 3}
  rest {'g': 4, 'e': 21, 'h': 5, 'nu': 5}
implicit equalities of the optimal face: ['EE-2R', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:Stl']
coordinates fixed to 0 on the optimal face: ['g', 'e', 'h', 'nu', 'dT', 'ell0', 'qY', 'eta', 'ell']
dimension of the optimal face (all 32 LP variables): 4
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 1
(10.3s)
=== GA odd (control) + dO=0
rows: 7 equations, 72 inequalities
optimum x/m = 3/10, r/m = 243/50 = 4.860000
primal (m=1): r=243/50, Omega=51/25, DeltaA=9/10, r-Omega=141/50, x=3/10, g=3/10, u=3/10, dO=0, dY=0, q=3/10, d=0, ell=3/10, ell0=3/10, e=0, h=0, v=0, n=18/25, s=18/25, t=3/25, B=3/5, N=3/25, R=0, EE=0, eps=3/10, sig=3/10, nu=0, dT=0, kap=9/25, us=3/10, DS=3/5, aS=0, L=18/25, qY=0, eO=0, eta=0, tl=3/10, p=3/10, aU=0
tight: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 10
  eq   {'DIM1': 2, 'DIM2': 1, 'n=s+v': 5, 'dT=0': -1, 'H:dO=0': -24}
  le   {'EE-2R': 3, 'B+R-eps-sig': 6, 'Q20': 1, 'L-n-5v': 1, 'eO-EE': 3, 'LPQ': 1, 'tl-dO-g': 12, 'eps-dO-tl': 12, 'sig-eps+nu': 6}
  rest {'v': 2, 'd': 19, 'e': 19, 'h': 6, 'nu': 2}
implicit equalities of the optimal face: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
coordinates fixed to 0 on the optimal face: ['v', 'd', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'dO', 'aS', 'qY', 'eO', 'eta', 'aU']
dimension of the optimal face (all 32 LP variables): 1
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 1
(5.4s)
=== GA odd (control) + A4
rows: 7 equations, 72 inequalities
optimum x/m = 13/33, r/m = 161/33 = 4.878788
primal (m=1): r=161/33, Omega=11/9, DeltaA=10/99, r-Omega=362/99, x=13/33, g=0, u=5/99, dO=5/99, dY=0, q=0, d=5/99, ell=0, ell0=0, e=0, h=0, v=29/99, n=41/99, s=4/33, t=13/330, B=19/198, N=7/22, R=1/198, EE=1/99, eps=5/99, sig=5/99, nu=0, dT=0, kap=3/110, us=5/99, DS=10/99, aS=1/198, L=62/33, qY=0, eO=1/99, eta=0, tl=0, p=0, aU=5/99
tight: ['EE-2R', 'B+R-eps-sig', 'R43', 'kap+2t-B-EE', 'dO-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'N0', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b']
dual denominator 99
  eq   {'DIM1': -15, 'DIM2': 13, 'n=s+v': 65, 'dT=0': -15, 'H:A4': -180}
  le   {'EE-2R': 45, 'B+R-eps-sig': 90, 'dO-d': 180, 'Q20': 15, 'L-n-5v': 10, 'L-dimS': 5, 'eO-EE': 45, 'LPQ': 15, 'eps-dO-tl': 180, 'sig-eps+nu': 90}
  rest {'g': 135, 'e': 180, 'h': 35, 'nu': 30}
implicit equalities of the optimal face: ['EE-2R', 'B+R-eps-sig', 'dO-d', 'us-u', 'u-us-g', 'sig-d-p', 'sig-dO-p', 'aU-dO', 'sig-p-aU', 'nu-qY', 'Q20', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'FP6a', 'FP6b']
coordinates fixed to 0 on the optimal face: ['g', 'e', 'h', 'nu', 'dT', 'qY', 'eta', 'tl', 'p']
dimension of the optimal face (all 32 LP variables): 7
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 2
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 3
(7.4s)
=== GA odd (control) + dO=0 + A1
rows: 7 equations, 73 inequalities
optimum x/m = 3/10, r/m = 243/50 = 4.860000
primal (m=1): r=243/50, Omega=117/50, DeltaA=6/5, r-Omega=63/25, x=3/10, g=3/10, u=3/5, dO=0, dY=0, q=3/10, d=0, ell=0, ell0=0, e=0, h=0, v=0, n=18/25, s=18/25, t=3/25, B=3/5, N=3/25, R=0, EE=0, eps=3/10, sig=3/10, nu=0, dT=0, kap=9/25, us=3/10, DS=9/10, aS=0, L=18/25, qY=0, eO=0, eta=0, tl=3/10, p=3/10, aU=0
tight: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'qY-ell0', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:A1']
dual denominator 10
  eq   {'DIM1': 2, 'DIM2': 1, 'n=s+v': 5, 'dT=0': -1, 'H:dO=0': -24}
  le   {'EE-2R': 3, 'B+R-eps-sig': 6, 'Q20': 1, 'L-n-5v': 1, 'eO-EE': 3, 'LPQ': 1, 'tl-dO-g': 12, 'eps-dO-tl': 12, 'sig-eps+nu': 6}
  rest {'v': 2, 'd': 19, 'e': 19, 'h': 6, 'nu': 2}
implicit equalities of the optimal face: ['s-t-B', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 't+B-n', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'Q24', 'L-n-5v', 'n-L', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:A1']
coordinates fixed to 0 on the optimal face: ['v', 'd', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'dO', 'aS', 'qY', 'eO', 'eta', 'aU']
dimension of the optimal face (all 32 LP variables): 1
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 1
(3.2s)
=== GA odd (control) + dO=0 + S17 + Stl
rows: 7 equations, 74 inequalities
optimum x/m = 1/3, r/m = 73/15 = 4.866667
primal (m=1): r=73/15, Omega=49/30, DeltaA=1/2, r-Omega=97/30, x=1/3, g=1/6, u=1/6, dO=0, dY=0, q=1/6, d=0, ell=1/6, ell0=1/6, e=0, h=0, v=1/6, n=17/30, s=2/5, t=3/25, B=1/3, N=7/30, R=0, EE=0, eps=1/6, sig=1/6, nu=0, dT=0, kap=7/75, us=1/6, DS=1/3, aS=0, L=7/5, qY=0, eO=0, eta=0, tl=1/6, p=1/6, aU=0
tight: ['EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'R43', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:S17', 'H:Stl']
dual denominator 9
  eq   {'H:dO=0': -17}
  le   {'H:S17': 1}
  rest {'d': 17, 'e': 17, 'h': 4, 'nu': 2}
implicit equalities of the optimal face: ['EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'B-2t-kap', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'p+aU-us', 'sig-p-aU', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'Q20', 'L-n-5v', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall', 'FP6a', 'FP6b', 'H:S17', 'H:Stl']
coordinates fixed to 0 on the optimal face: ['d', 'e', 'h', 'R', 'EE', 'nu', 'dT', 'dO', 'aS', 'qY', 'eO', 'eta', 'aU']
dimension of the optimal face (all 32 LP variables): 2
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 1
(4.5s)
=== GA odd (control) + dO=0 + A4 + A1
rows: 8 equations, 73 inequalities
optimum x/m = 9/19, r/m = 93/19 = 4.894737
primal (m=1): r=93/19, Omega=21/19, DeltaA=0, r-Omega=72/19, x=9/19, g=0, u=0, dO=0, dY=0, q=0, d=0, ell=0, ell0=0, e=0, h=3/19, v=6/19, n=6/19, s=0, t=0, B=0, N=6/19, R=0, EE=0, eps=0, sig=0, nu=0, dT=0, kap=0, us=0, DS=0, aS=0, L=36/19, qY=0, eO=0, eta=0, tl=0, p=0, aU=0
tight: ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall']
dual denominator 19
  eq   {'DIM1': -15, 'DIM2': 3, 'n=s+v': 15, 'dT=0': -5, 'H:dO=0': -60, 'H:A4': -50}
  le   {'EE-2R': 15, 'B+R-eps-sig': 30, 'q-g-d': 10, 'L-dimS': 5, 'eO-EE': 15, 'LPQ': 5, 'eps-dO-tl': 50, 'sig-eps+nu': 25, 'global-pair': 5}
  rest {'g': 25, 'd': 20, 'e': 30, 'nu': 25}
implicit equalities of the optimal face: ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall']
coordinates fixed to 0 on the optimal face: ['g', 'd', 'e', 's', 't', 'B', 'R', 'EE', 'eps', 'sig', 'nu', 'dT', 'kap', 'u', 'dO', 'q', 'us', 'ell0', 'DS', 'aS', 'qY', 'eO', 'eta', 'tl', 'p', 'aU', 'ell']
dimension of the optimal face (all 32 LP variables): 0
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 0
(3.5s)
=== GA odd (control) + dO=0 + A4 + A1 + S17 + Stl
rows: 8 equations, 75 inequalities
optimum x/m = 9/19, r/m = 93/19 = 4.894737
primal (m=1): r=93/19, Omega=21/19, DeltaA=0, r-Omega=72/19, x=9/19, g=0, u=0, dO=0, dY=0, q=0, d=0, ell=0, ell0=0, e=0, h=3/19, v=6/19, n=6/19, s=0, t=0, B=0, N=6/19, R=0, EE=0, eps=0, sig=0, nu=0, dT=0, kap=0, us=0, DS=0, aS=0, L=36/19, qY=0, eO=0, eta=0, tl=0, p=0, aU=0
tight: ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall']
dual denominator 19
  eq   {'DIM1': -15, 'DIM2': 3, 'n=s+v': 15, 'dT=0': -5, 'H:dO=0': -60, 'H:A4': -60}
  le   {'EE-2R': 15, 'B+R-eps-sig': 30, 'q-g-d': 5, 'DS-u-d-q': 5, 'u+us+qY-DS': 5, 'L-dimS': 5, 'eO-EE': 15, 'LPQ': 5, 'eps-dO-tl': 60, 'sig-eps+nu': 30}
  rest {'g': 30, 'd': 20, 'e': 30, 'nu': 30, 'us': 5}
implicit equalities of the optimal face: ['s-t-B', '2t-B-EE', '2t-B-2nu', '2t-B-2R', 'EE-d', 'EE-2R', 'R-EE', 'B+R-eps-sig', 'eps-g-2d', 'nu+sig-g-2d', 'nu-eps', 't-s', 'R-eps', 'R43', 'kap-B', 'B-2t-kap', 'kap+2t-B-EE', 's-3g-6d', 's-2pair', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'p-sig', 'aU-dO', 'aU-us', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'N0', 'nu-qY', 'qY-ell0', 'L-n-5v', 'L-dimS', 'eO-EE', 'eta-eO', 'eta-2nu', 'EE-eO-2nu', '2t-B-eO', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'FPall']
coordinates fixed to 0 on the optimal face: ['g', 'd', 'e', 's', 't', 'B', 'R', 'EE', 'eps', 'sig', 'nu', 'dT', 'kap', 'u', 'dO', 'q', 'us', 'ell0', 'DS', 'aS', 'qY', 'eO', 'eta', 'tl', 'p', 'aU', 'ell']
dimension of the optimal face (all 32 LP variables): 0
  dimension of its projection to (r, |Omega|, DeltaA): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v): 0
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 0
(2.9s)
=== GA odd (control) + A1 + S17 + Stl
rows: 6 equations, 75 inequalities
optimum x/m = 1/3, r/m = 73/15 = 4.866667
primal (m=1): r=73/15, Omega=71/45, DeltaA=4/9, r-Omega=148/45, x=1/3, g=0, u=2/9, dO=1/9, dY=0, q=1/9, d=1/9, ell=0, ell0=0, e=0, h=0, v=1/9, n=23/45, s=2/5, t=5/36, B=5/18, N=7/30, R=1/9, EE=1/9, eps=2/9, sig=2/9, nu=0, dT=0, kap=1/9, us=2/9, DS=4/9, aS=1/9, L=16/15, qY=0, eO=1/9, eta=0, tl=1/9, p=1/9, aU=1/9
tight: ['2t-B-2nu', 'EE-d', 'R-EE', 'eps-g-2d', 'nu+sig-g-2d', 'kap+2t-B-EE', 'dO-d', 'q-g-d', 'us-u', 'u-us-g', 'us+nu-d-q', 'sig-us', 'eps-nu-us', 'sig-d-p', 'sig-dO-p', 'p-q', 'aU-dO', 'd-aU-ell', 'p+aU-us', 'sig-p-aU', 'eps+sig-DS', 'DS-u-us-ell0', 'DS-u-d-q', 'u+us+qY-DS', 'R-aS', 'aS-d', 'nu-qY', 'qY-ell0', 'Q20', 'L-n-5v', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'LPQ', 'tl-dO-g', 'tl-q', 'eps-dO-tl', 'sig-eps+nu', 'p-tl', 'global-pair', 'H:S17', 'H:Stl']
dual denominator 9
  eq   {}
  le   {'dO-d': 17, 'H:S17': 1}
  rest {'e': 17, 'h': 4, 'nu': 2}
implicit equalities of the optimal face: ['dO-d', 'nu-qY', 'Q20', 'eO-EE', 'eta-2nu', 'EE-eO-2nu', 'H:S17']
coordinates fixed to 0 on the optimal face: ['e', 'h', 'nu', 'dT', 'qY', 'eta']
dimension of the optimal face (all 32 LP variables): 18
  dimension of its projection to (r, |Omega|, DeltaA): 1
  dimension of its projection to (g, u, dO, q, d, e, h, v): 4
  dimension of its projection to (g, u, dO, q, d, e, h, v, n, s, B, R, nu, dT): 6
(9.9s)

##### 4. Test of the reading |Omega| <= m + c*DeltaA (hypothesis, not a source row)
FULL = GA all + RET-v + cap c=1                    r/m = 5            DeltaA = 22/47    |Omega| = 69/47
FULL = GA all + RET-v + cap c=7/6                  r/m = 461/95       DeltaA = 84/95    |Omega| = 193/95
FULL = GA all + RET-v + cap c=6/5                  r/m = 907/187      DeltaA = 140/187  |Omega| = 355/187
FULL = GA all + RET-v + cap c=5/4                  r/m = 223/46       DeltaA = 14/23    |Omega| = 81/46
FULL = GA all + RET-v + cap c=13/10                r/m = 1042/215     DeltaA = 22/43    |Omega| = 358/215
FULL = GA all + RET-v + cap c=4/3                  r/m = 63/13        DeltaA = 6/13     |Omega| = 21/13
FULL = GA all + RET-v + cap c=3/2                  r/m = 63/13        DeltaA = 6/13     |Omega| = 21/13
CERT = certificate rows of Z63 + RET-v + cap c=1   r/m = 5            DeltaA = 0        |Omega| = 1
CERT = certificate rows of Z63 + RET-v + cap c=7/6 r/m = 354/73       DeltaA = 66/73    |Omega| = 150/73
CERT = certificate rows of Z63 + RET-v + cap c=6/5 r/m = 703/145      DeltaA = 22/29    |Omega| = 277/145
CERT = certificate rows of Z63 + RET-v + cap c=5/4 r/m = 349/72       DeltaA = 11/18    |Omega| = 127/72
CERT = certificate rows of Z63 + RET-v + cap c=13/10 r/m = 1042/215     DeltaA = 22/43    |Omega| = 358/215
CERT = certificate rows of Z63 + RET-v + cap c=4/3 r/m = 63/13        DeltaA = 6/13     |Omega| = 21/13
CERT = certificate rows of Z63 + RET-v + cap c=3/2 r/m = 63/13        DeltaA = 6/13     |Omega| = 21/13
```
