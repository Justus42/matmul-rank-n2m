Außerhalb der Stufen, ungeprüft, kein Status.

# Katalog-Export der Pappus-Zerlegungen von ⟨3,2,m⟩

Auftrag außerhalb der Stufen: die Rang-eins-Zerlegungen, auf denen die Obergrenzen in
`lean/MatMulRank/ChallengePappus.lean` beruhen, als ausgeschriebene Koeffiziententabellen.
Gelesen wurden `CLAUDE.md`, `lean/MatMulRank/ChallengePappus.lean`,
`lean/MatMulRank/SolutionPappus.lean`, die Dateien `lean/YangBounds/Pappus*.lean` und das
README der Zertifikate von Leaps in Bounds (`certificates/README.md`, Abschnitt
`matmul-rank-{n}-{m}-{p}` und Dateiformat). Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`,
`pruefvermerke/`, `archiv/`, `versuche/`. Beim Suchen nach Dateinamen
(`git ls-files | grep`) erschienen die Namen der Quell-JSON-Dateien unter
`erkundung/steigung-fuenf/pappus/`. Ihr Inhalt wurde nicht gelesen und nicht verwendet.
Ins Projektgedächtnis wurde nichts geschrieben, und außer `CLAUDE.md` wurde mir nichts
eingeblendet.

## Inhalt des Verzeichnisses

| Datei | Zweck |
|---|---|
| `bausteine/*.json` | eine Datei je Grundbaustein (17 Dateien) |
| `leaps-yaml/*.yml` | Zeugen im Format von Leaps in Bounds für die Bausteine über ℤ, ℤ[1/2], ℤ[1/6] (8 Dateien), nicht eingereicht |
| `dekodiere.py` | erzeugt beide Verzeichnisse aus den Lean-Dateien (zusätzlich zum Auftrag, damit der Export nachvollziehbar bleibt) |
| `pruefe.py` | prüft JSON- und YAML-Dateien gegen die Brent-Gleichungen, exakt |
| `baue.py` | setzt für m = 13 … 30 die Zerlegungen nach den Rezepten der Lean-Beweise zusammen und prüft sie mit `pruefe.py` |

Alle drei Skripte brauchen nur die Standardbibliothek von Python 3.8 oder neuer
(`pow(x, -1, p)`). Aufruf jeweils im Verzeichnis selbst: `python3 dekodiere.py`,
`python3 pruefe.py`, `python3 baue.py [--ausgabe DIR]`. Ohne `--ausgabe` schreibt `baue.py` in
ein neues temporäres Verzeichnis. Die zusammengesetzten Dateien sind nicht committet.

## Format der JSON-Dateien

JSON lässt keine Kommentarzeile zu. Die erste Zeile jeder Datei lautet deshalb
`{"hinweis": "Außerhalb der Stufen, ungeprüft, kein Status.",`. Danach folgen diese Felder:
`format` = `[3, 2, m]`, `rang`, `ring`, `gueltig_fuer`, `konvention`, `quelle` (Lean-Datei,
Bezeichner, Kodierung, Skala) und `summanden`. Jeder Summand steht auf einer Zeile und besteht
aus `u` (3×2), `v` (2×m) und `w` (3×m), jeweils als Liste von Zeilen. Alle Koeffizienten sind
Strings.

Die Konvention ist die von `MatMulRank.BilinearAlgorithm`: für alle A (3×2) und B (2×m) gilt

  A · B = Σ_t ⟨u_t, A⟩ · ⟨v_t, B⟩ · w_t,  mit ⟨u, A⟩ = Σ_ij u[i][j] A[i][j].

`w_t` ist die Matrix `coeff t`, also die Lage im Ergebnis und nicht transponiert. Ausgeschrieben
sind das die 36 m² Brent-Gleichungen Σ_t u_t[i][j] v_t[j'][l] w_t[i'][l'] = [i=i'][j=j'][l=l'].

Schreibweise der Koeffizienten:
- ℤ, ℤ[1/2], ℤ[1/6]: ganze Zahlen oder gekürzte Brüche, z. B. `-3/16`.
- GF(2), GF(3): `0`, `1` bzw. `0`, `1`, `2`.
- F₂(t): Polynom in `t` mit absteigenden Exponenten, z. B. `t^5+t^4+t^3+t^2`, oder gekürzter
  Bruch `P/(Q)` bzw. `(P)/(Q)`, z. B. `1/(t^5+t)`. Die Nenner sind ausmultipliziert.
  `pruefe.py` stellt fest, dass jeder Nenner die Form t^a (t+1)^b hat. Die Zerlegung lässt sich
  daher in jedem Körper der Charakteristik 2 an jeder Stelle t ∉ {0, 1} auswerten.

## Dekodierung

Jeder Lean-Baustein ist eine `List Term` aus Tripeln `(U, V, W)` natürlicher Zahlen. Die Ziffern
werden in einer Basis b gelesen, die niedrigste zuerst, an den Stellen `i*2+j` (u), `k*m+l` (v)
und `p*m+q` (w) (`PappusCheck.check`). Jede Ziffer wird mit dem `read` der jeweiligen
`Arithmetic` gelesen. `MatMulRank.Pappus.algorithm` setzt `alpha = form u`, `beta = form v` und
`coeff = w / d`, wobei d der Skalenfaktor der `Sound`-Instanz ist. Der Export übernimmt genau das:
u und v sind die gelesenen Ziffern, w ist die gelesene Ziffer geteilt durch d. Gesucht oder neu
gerechnet wurde nichts. Bei jedem Baustein liegt oberhalb der 6, 2m bzw. 3m Ziffern keine weitere
Ziffer ≠ 0 (Ausgabe von `dekodiere.py`, letzte Spalte). Die GF(2)-Bausteine werden in Lean als
Polynome bei t = 0 ausgewertet. Alle ihre Ziffern sind 0 oder 1. `dekodiere.py` bricht sonst ab.

| JSON-Datei (`bausteine/`) | Lean-Datei | Bezeichner | Kodierung, Skala d | Ring | gültig für | Verwendung in `SolutionPappus` |
|---|---|---|---|---|---|---|
| `3x2x3-r15-z-hk3` | `PappusHopcroftKerr.lean` | `hk3` (private) | `intOps`, Basis 5, d = 1 | ℤ | jeder Körper | `hopcroft_kerr` → `upper_floor16`, `upper_floor25` |
| `3x2x4-r20-z-hk4` | `PappusHopcroftKerr.lean` | `hk4` (private) | wie oben | ℤ | jeder Körper | wie oben |
| `3x2x5-r25-z-hk5` | `PappusHopcroftKerr.lean` | `hk5` (private) | wie oben | ℤ | jeder Körper | wie oben |
| `3x2x13-r64-z2-q13` | `PappusData13.lean` | `q13` | `qOps13`, Basis 256, d = 16 | ℤ[1/2] | 2 ≠ 0 | `ranks_13_to_15` (R(13)), `upper_floor16`, `upper_floor25` |
| `3x2x13-r64-f2t-terms13` | `PappusData13.lean` | `terms13` | `polyOps denom13`, d = t²(t+1)⁴ = t⁶+t² | F₂(t) | Char. 2, t ∉ {0,1} | wie oben |
| `3x2x14-r69-z2-q14` | `PappusData14.lean` | `q14` | `qOps`, d = 8 | ℤ[1/2] | Char. ≠ 2 | `ranks_13_to_15` (R(14)), `upper_floor16`, `upper_floor25` |
| `3x2x14-r69-f2t-terms14` | `PappusData14.lean` | `terms14` | `polyOps denom`, d = t³(t+1)² = t⁵+t³ | F₂(t) | Char. 2, t ∉ {0,1} | wie oben |
| `3x2x15-r74-z2-q15` | `PappusDyadic.lean` | `q15` | `qOps`, d = 8 | ℤ[1/2] | Char. ≠ 2 | `ranks_13_to_15` (R(15)), `upper_floor16`, `upper_floor25` |
| `3x2x15-r74-f2t-terms15` | `PappusData15.lean` | `terms15` | `polyOps denom`, d = t⁵+t³ | F₂(t) | Char. 2, t ∉ {0,1} | wie oben |
| `3x2x16-r79-z2-q16` | `PappusDyadic.lean` | `q16` | `qOps`, d = 8 | ℤ[1/2] | Char. ≠ 2 | `rank_16`, `upper_floor25` |
| `3x2x16-r79-f2t-terms16` | `PappusData16.lean` | `terms16` | `polyOps denom`, d = t⁵+t³ | F₂(t) | Char. 2, t ∉ {0,1} | `upper_floor25` (über `ranks_of_third`) |
| `3x2x16-r79-gf2-binaryTerms16` | `PappusBinary16.lean` | `binaryTerms16` | `polyOps [1]` bei t = 0, d = 1 | GF(2) | Char. 2 | `rank_16`, `upper_floor16` |
| `3x2x17-r84-gf2-terms17` | `PappusData17.lean` | `terms17` | `polyOps [1]` bei t = 0, d = 1 | GF(2) | Char. 2 | `upper_floor16` (`rank17_upper`) |
| `3x2x18-r89-gf2-binaryTerms18` | `PappusData18.lean` (Prüfung in `PappusBinary18.lean`) | `binaryTerms18` | `polyOps [1]` bei t = 0, d = 1 | GF(2) | Char. 2 | `upper_floor16` (`rank18_upper_char2`) |
| `3x2x25-r123-z6-q25` | `PappusData25Q.lean` (Prüfung in `PappusLift25.lean`) | `q25` | `qOps25`, Basis 256, d = 6 | ℤ[1/6] | 2 ≠ 0 und 3 ≠ 0 | `rank_25_bounds` (obere Hälfte), `upper_floor25` |
| `3x2x25-r123-f2t-poly25` | `PappusData25Poly.lean` (Prüfung in `PappusLift25.lean`) | `poly25` | `polyOps denom25`, d = t²(t+1)² = t⁴+t² | F₂(t) | Char. 2, t ∉ {0,1} | wie oben |
| `3x2x25-r123-gf3-gf3_25` | `PappusData25Three.lean` (Prüfung in `PappusLift25.lean`) | `gf3_25` | `gf3Ops`, Basis 3, d = 1 | GF(3) | Char. 3 | wie oben |

Zu den Kodierungen:
- `qOps`: gerade Ziffer c ↦ c/2, ungerade c ↦ −(c div 2) − 1.
- `intOps`: Ziffern 0, 1, 2, 3, 4 ↦ 0, 1, 2, −2, −1.
- `polyOps`: Ziffer = Polynom über GF(2), Bit i = Koeffizient von tⁱ.

Die Ringangaben stützen sich auf die vorkommenden Nenner:
- `q13`: Nenner 1, 2, 4, 8, 16.
- `q14`, `q15`, `q16`: Nenner 1, 2, 4, 8.
- `q25`: Nenner 1, 2, 3, 6.
- Hopcroft–Kerr: nur ganze Zahlen.

`pruefe.py` zählt Einträge außerhalb des angegebenen Rings. Bei allen Bausteinen ist diese Zahl 0.

Die Fallunterscheidungen der Lean-Beweise nach dem Körper:
- `rank13_of_third`: 2 = 0 oder nicht.
- `rank14_of_third`, `ranks_of_third`, `rank16`: `ringChar K = 2` oder nicht.
- `rank25_upper_of_third`: 2 = 0, dann 3 = 0, sonst ℚ-Zweig.

`baue.py` folgt genau diesen Zweigen.

## Ausgabe von `dekodiere.py`

```
3x2x3-r15-z-hk3                  hk3                      r= 15  Ziffern über der Matrixgröße: 0
3x2x4-r20-z-hk4                  hk4                      r= 20  Ziffern über der Matrixgröße: 0
3x2x5-r25-z-hk5                  hk5                      r= 25  Ziffern über der Matrixgröße: 0
3x2x13-r64-z2-q13                q13                      r= 64  Ziffern über der Matrixgröße: 0
3x2x13-r64-f2t-terms13           terms13                  r= 64  Ziffern über der Matrixgröße: 0
3x2x14-r69-z2-q14                q14                      r= 69  Ziffern über der Matrixgröße: 0
3x2x14-r69-f2t-terms14           terms14                  r= 69  Ziffern über der Matrixgröße: 0
3x2x15-r74-z2-q15                q15                      r= 74  Ziffern über der Matrixgröße: 0
3x2x15-r74-f2t-terms15           terms15                  r= 74  Ziffern über der Matrixgröße: 0
3x2x16-r79-z2-q16                q16                      r= 79  Ziffern über der Matrixgröße: 0
3x2x16-r79-f2t-terms16           terms16                  r= 79  Ziffern über der Matrixgröße: 0
3x2x16-r79-gf2-binaryTerms16     binaryTerms16            r= 79  Ziffern über der Matrixgröße: 0
3x2x17-r84-gf2-terms17           terms17                  r= 84  Ziffern über der Matrixgröße: 0
3x2x18-r89-gf2-binaryTerms18     binaryTerms18            r= 89  Ziffern über der Matrixgröße: 0
3x2x25-r123-z6-q25               q25                      r=123  Ziffern über der Matrixgröße: 0
3x2x25-r123-f2t-poly25           poly25                   r=123  Ziffern über der Matrixgröße: 0
3x2x25-r123-gf3-gf3_25           gf3_25                   r=123  Ziffern über der Matrixgröße: 0
```

## Ausgabe von `pruefe.py`

Ohne Argumente prüft `pruefe.py` `bausteine/` und `leaps-yaml/`. Laufzeit etwa 0,3 s.

```
3x2x13-r64-f2t-terms13.json          <3,2,13> Ring F2(t)   Summanden  64 (Rang-Feld  64)  Brent-Gleichungen   6084, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x13-r64-z2-q13.json               <3,2,13> Ring Z[1/2]  Summanden  64 (Rang-Feld  64)  Brent-Gleichungen   6084, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x14-r69-f2t-terms14.json          <3,2,14> Ring F2(t)   Summanden  69 (Rang-Feld  69)  Brent-Gleichungen   7056, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x14-r69-z2-q14.json               <3,2,14> Ring Z[1/2]  Summanden  69 (Rang-Feld  69)  Brent-Gleichungen   7056, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x15-r74-f2t-terms15.json          <3,2,15> Ring F2(t)   Summanden  74 (Rang-Feld  74)  Brent-Gleichungen   8100, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x15-r74-z2-q15.json               <3,2,15> Ring Z[1/2]  Summanden  74 (Rang-Feld  74)  Brent-Gleichungen   8100, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x16-r79-f2t-terms16.json          <3,2,16> Ring F2(t)   Summanden  79 (Rang-Feld  79)  Brent-Gleichungen   9216, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x16-r79-gf2-binaryTerms16.json    <3,2,16> Ring GF(2)   Summanden  79 (Rang-Feld  79)  Brent-Gleichungen   9216, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x16-r79-z2-q16.json               <3,2,16> Ring Z[1/2]  Summanden  79 (Rang-Feld  79)  Brent-Gleichungen   9216, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x17-r84-gf2-terms17.json          <3,2,17> Ring GF(2)   Summanden  84 (Rang-Feld  84)  Brent-Gleichungen  10404, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x18-r89-gf2-binaryTerms18.json    <3,2,18> Ring GF(2)   Summanden  89 (Rang-Feld  89)  Brent-Gleichungen  11664, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x25-r123-f2t-poly25.json          <3,2,25> Ring F2(t)   Summanden 123 (Rang-Feld 123)  Brent-Gleichungen  22500, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x25-r123-gf3-gf3_25.json          <3,2,25> Ring GF(3)   Summanden 123 (Rang-Feld 123)  Brent-Gleichungen  22500, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x25-r123-z6-q25.json              <3,2,25> Ring Z[1/6]  Summanden 123 (Rang-Feld 123)  Brent-Gleichungen  22500, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x3-r15-z-hk3.json                 <3,2,3> Ring Z       Summanden  15 (Rang-Feld  15)  Brent-Gleichungen    324, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x4-r20-z-hk4.json                 <3,2,4> Ring Z       Summanden  20 (Rang-Feld  20)  Brent-Gleichungen    576, verletzt 0, Einträge außerhalb des Rings 0  -> OK
3x2x5-r25-z-hk5.json                 <3,2,5> Ring Z       Summanden  25 (Rang-Feld  25)  Brent-Gleichungen    900, verletzt 0, Einträge außerhalb des Rings 0  -> OK
matmul-rank-2-3-13-upper-64.yml      matmul-rank-2-3-13  Zeilen  64 (value  64)  Brent-Gleichungen   6084, verletzt 0  -> OK
matmul-rank-2-3-14-upper-69.yml      matmul-rank-2-3-14  Zeilen  69 (value  69)  Brent-Gleichungen   7056, verletzt 0  -> OK
matmul-rank-2-3-15-upper-74.yml      matmul-rank-2-3-15  Zeilen  74 (value  74)  Brent-Gleichungen   8100, verletzt 0  -> OK
matmul-rank-2-3-16-upper-79.yml      matmul-rank-2-3-16  Zeilen  79 (value  79)  Brent-Gleichungen   9216, verletzt 0  -> OK
matmul-rank-2-3-25-upper-123.yml     matmul-rank-2-3-25  Zeilen 123 (value 123)  Brent-Gleichungen  22500, verletzt 0  -> OK
matmul-rank-2-3-3-upper-15.yml       matmul-rank-2-3-3  Zeilen  15 (value  15)  Brent-Gleichungen    324, verletzt 0  -> OK
matmul-rank-2-3-4-upper-20.yml       matmul-rank-2-3-4  Zeilen  20 (value  20)  Brent-Gleichungen    576, verletzt 0  -> OK
matmul-rank-2-3-5-upper-25.yml       matmul-rank-2-3-5  Zeilen  25 (value  25)  Brent-Gleichungen    900, verletzt 0  -> OK
Gesamt: alle OK (25 Dateien)
```

Gegenproben: Je eine verfälschte Stelle in u, v oder w eines Summanden und das Weglassen eines
Summanden wurden in `q13`, `terms13`, `binaryTerms16` und `gf3_25` ausprobiert. In allen 16
Fällen meldet `pruefe.py` FEHLER mit verletzten Gleichungen. Diese Proben sind nicht als Datei
abgelegt.

## Ausgabe von `baue.py`

`baue.py` kennt sechs Varianten, eine je Körperzweig der Lean-Beweise:

- `f16-gf2`: Zweig von `upper_bound_floor16` für Körper ohne Element außer 0 und 1.
  - m < 16: Hopcroft–Kerr
  - m = 16, 17, 18: `binaryTerms16`, `terms17`, `binaryTerms18`
  - m ≥ 19: 16 + (m − 16)
- `f16-z2`, `f16-f2t`: Zweig mit drittem Element. Lean führt ihn über `upper_bound_floor13`.
  - m < 13: Hopcroft–Kerr
  - m = 13, 14, 15: ein Baustein
  - m ≥ 16: 13 + (m − 13)
- `f25-z6`, `f25-gf3`, `f25-f2t`: `upper_bound_floor25`.
  - m < 13: Hopcroft–Kerr
  - m = 13 … 16: ein Baustein
  - m = 17 … 24: 13 + Hopcroft–Kerr(m − 13)
  - m = 25: ein Baustein
  - m = 26: 13 + 13
  - m = 27: 13 + 14
  - m ≥ 28: 25 + (m − 25)
- Hopcroft–Kerr: m = 3, 4, 5 sind `hk3`, `hk4`, `hk5`; für m ≥ 6 gilt 3 + (m − 3).

Ein Block der Breite mᵢ belegt aufeinanderfolgende Spalten von B und C, wie in
`rank_add_columns`. Der linke Block steht vorn. Die Bausteine werden mit den Ringabbildungen der
Lean-Beweise in den Zielring gebracht: ℤ → GF(2), ℤ[1/2] → GF(3) mit 1/2 = 2, GF(2) ⊂ F₂(t).
Laufzeit etwa 3 s.

```
== f16-gf2: 5m - floor(m/16), Körper ohne drittes Element (GF(2)-Zweig), Ring GF(2)
  m=13  Schranke  65  Summanden  65  <=     Bausteine hk3+hk3+hk3+hk4                    Prüfung: OK
  m=14  Schranke  70  Summanden  70  <=     Bausteine hk3+hk3+hk3+hk5                    Prüfung: OK
  m=15  Schranke  75  Summanden  75  <=     Bausteine hk3+hk3+hk3+hk3+hk3                Prüfung: OK
  m=16  Schranke  79  Summanden  79  <=     Bausteine binaryTerms16                      Prüfung: OK
  m=17  Schranke  84  Summanden  84  <=     Bausteine terms17                            Prüfung: OK
  m=18  Schranke  89  Summanden  89  <=     Bausteine binaryTerms18                      Prüfung: OK
  m=19  Schranke  94  Summanden  94  <=     Bausteine binaryTerms16+hk3                  Prüfung: OK
  m=20  Schranke  99  Summanden  99  <=     Bausteine binaryTerms16+hk4                  Prüfung: OK
  m=21  Schranke 104  Summanden 104  <=     Bausteine binaryTerms16+hk5                  Prüfung: OK
  m=22  Schranke 109  Summanden 109  <=     Bausteine binaryTerms16+hk3+hk3              Prüfung: OK
  m=23  Schranke 114  Summanden 114  <=     Bausteine binaryTerms16+hk3+hk4              Prüfung: OK
  m=24  Schranke 119  Summanden 119  <=     Bausteine binaryTerms16+hk3+hk5              Prüfung: OK
  m=25  Schranke 124  Summanden 124  <=     Bausteine binaryTerms16+hk3+hk3+hk3          Prüfung: OK
  m=26  Schranke 129  Summanden 129  <=     Bausteine binaryTerms16+hk3+hk3+hk4          Prüfung: OK
  m=27  Schranke 134  Summanden 134  <=     Bausteine binaryTerms16+hk3+hk3+hk5          Prüfung: OK
  m=28  Schranke 139  Summanden 139  <=     Bausteine binaryTerms16+hk3+hk3+hk3+hk3      Prüfung: OK
  m=29  Schranke 144  Summanden 144  <=     Bausteine binaryTerms16+hk3+hk3+hk3+hk4      Prüfung: OK
  m=30  Schranke 149  Summanden 149  <=     Bausteine binaryTerms16+hk3+hk3+hk3+hk5      Prüfung: OK
== f16-z2: 5m - floor(m/16) über upper_bound_floor13, Charakteristik ≠ 2, Ring Z[1/2]
  m=13  Schranke  65  Summanden  64  <=     Bausteine q13                                Prüfung: OK
  m=14  Schranke  70  Summanden  69  <=     Bausteine q14                                Prüfung: OK
  m=15  Schranke  75  Summanden  74  <=     Bausteine q15                                Prüfung: OK
  m=16  Schranke  79  Summanden  79  <=     Bausteine q13+hk3                            Prüfung: OK
  m=17  Schranke  84  Summanden  84  <=     Bausteine q13+hk4                            Prüfung: OK
  m=18  Schranke  89  Summanden  89  <=     Bausteine q13+hk5                            Prüfung: OK
  m=19  Schranke  94  Summanden  94  <=     Bausteine q13+hk3+hk3                        Prüfung: OK
  m=20  Schranke  99  Summanden  99  <=     Bausteine q13+hk3+hk4                        Prüfung: OK
  m=21  Schranke 104  Summanden 104  <=     Bausteine q13+hk3+hk5                        Prüfung: OK
  m=22  Schranke 109  Summanden 109  <=     Bausteine q13+hk3+hk3+hk3                    Prüfung: OK
  m=23  Schranke 114  Summanden 114  <=     Bausteine q13+hk3+hk3+hk4                    Prüfung: OK
  m=24  Schranke 119  Summanden 119  <=     Bausteine q13+hk3+hk3+hk5                    Prüfung: OK
  m=25  Schranke 124  Summanden 124  <=     Bausteine q13+hk3+hk3+hk3+hk3                Prüfung: OK
  m=26  Schranke 129  Summanden 128  <=     Bausteine q13+q13                            Prüfung: OK
  m=27  Schranke 134  Summanden 133  <=     Bausteine q13+q14                            Prüfung: OK
  m=28  Schranke 139  Summanden 138  <=     Bausteine q13+q15                            Prüfung: OK
  m=29  Schranke 144  Summanden 143  <=     Bausteine q13+q13+hk3                        Prüfung: OK
  m=30  Schranke 149  Summanden 148  <=     Bausteine q13+q13+hk4                        Prüfung: OK
== f16-f2t: 5m - floor(m/16) über upper_bound_floor13, Charakteristik 2, t ∉ {0,1}, Ring F2(t)
  m=13  Schranke  65  Summanden  64  <=     Bausteine terms13                            Prüfung: OK
  m=14  Schranke  70  Summanden  69  <=     Bausteine terms14                            Prüfung: OK
  m=15  Schranke  75  Summanden  74  <=     Bausteine terms15                            Prüfung: OK
  m=16  Schranke  79  Summanden  79  <=     Bausteine terms13+hk3                        Prüfung: OK
  m=17  Schranke  84  Summanden  84  <=     Bausteine terms13+hk4                        Prüfung: OK
  m=18  Schranke  89  Summanden  89  <=     Bausteine terms13+hk5                        Prüfung: OK
  m=19  Schranke  94  Summanden  94  <=     Bausteine terms13+hk3+hk3                    Prüfung: OK
  m=20  Schranke  99  Summanden  99  <=     Bausteine terms13+hk3+hk4                    Prüfung: OK
  m=21  Schranke 104  Summanden 104  <=     Bausteine terms13+hk3+hk5                    Prüfung: OK
  m=22  Schranke 109  Summanden 109  <=     Bausteine terms13+hk3+hk3+hk3                Prüfung: OK
  m=23  Schranke 114  Summanden 114  <=     Bausteine terms13+hk3+hk3+hk4                Prüfung: OK
  m=24  Schranke 119  Summanden 119  <=     Bausteine terms13+hk3+hk3+hk5                Prüfung: OK
  m=25  Schranke 124  Summanden 124  <=     Bausteine terms13+hk3+hk3+hk3+hk3            Prüfung: OK
  m=26  Schranke 129  Summanden 128  <=     Bausteine terms13+terms13                    Prüfung: OK
  m=27  Schranke 134  Summanden 133  <=     Bausteine terms13+terms14                    Prüfung: OK
  m=28  Schranke 139  Summanden 138  <=     Bausteine terms13+terms15                    Prüfung: OK
  m=29  Schranke 144  Summanden 143  <=     Bausteine terms13+terms13+hk3                Prüfung: OK
  m=30  Schranke 149  Summanden 148  <=     Bausteine terms13+terms13+hk4                Prüfung: OK
== f25-z6: 5m - floor(2m/25), Charakteristik ≠ 2, 3, Ring Z[1/6]
  m=13  Schranke  64  Summanden  64  <=     Bausteine q13                                Prüfung: OK
  m=14  Schranke  69  Summanden  69  <=     Bausteine q14                                Prüfung: OK
  m=15  Schranke  74  Summanden  74  <=     Bausteine q15                                Prüfung: OK
  m=16  Schranke  79  Summanden  79  <=     Bausteine q16                                Prüfung: OK
  m=17  Schranke  84  Summanden  84  <=     Bausteine q13+hk4                            Prüfung: OK
  m=18  Schranke  89  Summanden  89  <=     Bausteine q13+hk5                            Prüfung: OK
  m=19  Schranke  94  Summanden  94  <=     Bausteine q13+hk3+hk3                        Prüfung: OK
  m=20  Schranke  99  Summanden  99  <=     Bausteine q13+hk3+hk4                        Prüfung: OK
  m=21  Schranke 104  Summanden 104  <=     Bausteine q13+hk3+hk5                        Prüfung: OK
  m=22  Schranke 109  Summanden 109  <=     Bausteine q13+hk3+hk3+hk3                    Prüfung: OK
  m=23  Schranke 114  Summanden 114  <=     Bausteine q13+hk3+hk3+hk4                    Prüfung: OK
  m=24  Schranke 119  Summanden 119  <=     Bausteine q13+hk3+hk3+hk5                    Prüfung: OK
  m=25  Schranke 123  Summanden 123  <=     Bausteine q25                                Prüfung: OK
  m=26  Schranke 128  Summanden 128  <=     Bausteine q13+q13                            Prüfung: OK
  m=27  Schranke 133  Summanden 133  <=     Bausteine q13+q14                            Prüfung: OK
  m=28  Schranke 138  Summanden 138  <=     Bausteine q25+hk3                            Prüfung: OK
  m=29  Schranke 143  Summanden 143  <=     Bausteine q25+hk4                            Prüfung: OK
  m=30  Schranke 148  Summanden 148  <=     Bausteine q25+hk5                            Prüfung: OK
== f25-gf3: 5m - floor(2m/25), Charakteristik 3, Ring GF(3)
  m=13  Schranke  64  Summanden  64  <=     Bausteine q13                                Prüfung: OK
  m=14  Schranke  69  Summanden  69  <=     Bausteine q14                                Prüfung: OK
  m=15  Schranke  74  Summanden  74  <=     Bausteine q15                                Prüfung: OK
  m=16  Schranke  79  Summanden  79  <=     Bausteine q16                                Prüfung: OK
  m=17  Schranke  84  Summanden  84  <=     Bausteine q13+hk4                            Prüfung: OK
  m=18  Schranke  89  Summanden  89  <=     Bausteine q13+hk5                            Prüfung: OK
  m=19  Schranke  94  Summanden  94  <=     Bausteine q13+hk3+hk3                        Prüfung: OK
  m=20  Schranke  99  Summanden  99  <=     Bausteine q13+hk3+hk4                        Prüfung: OK
  m=21  Schranke 104  Summanden 104  <=     Bausteine q13+hk3+hk5                        Prüfung: OK
  m=22  Schranke 109  Summanden 109  <=     Bausteine q13+hk3+hk3+hk3                    Prüfung: OK
  m=23  Schranke 114  Summanden 114  <=     Bausteine q13+hk3+hk3+hk4                    Prüfung: OK
  m=24  Schranke 119  Summanden 119  <=     Bausteine q13+hk3+hk3+hk5                    Prüfung: OK
  m=25  Schranke 123  Summanden 123  <=     Bausteine gf3_25                             Prüfung: OK
  m=26  Schranke 128  Summanden 128  <=     Bausteine q13+q13                            Prüfung: OK
  m=27  Schranke 133  Summanden 133  <=     Bausteine q13+q14                            Prüfung: OK
  m=28  Schranke 138  Summanden 138  <=     Bausteine gf3_25+hk3                         Prüfung: OK
  m=29  Schranke 143  Summanden 143  <=     Bausteine gf3_25+hk4                         Prüfung: OK
  m=30  Schranke 148  Summanden 148  <=     Bausteine gf3_25+hk5                         Prüfung: OK
== f25-f2t: 5m - floor(2m/25), Charakteristik 2, t ∉ {0,1}, Ring F2(t)
  m=13  Schranke  64  Summanden  64  <=     Bausteine terms13                            Prüfung: OK
  m=14  Schranke  69  Summanden  69  <=     Bausteine terms14                            Prüfung: OK
  m=15  Schranke  74  Summanden  74  <=     Bausteine terms15                            Prüfung: OK
  m=16  Schranke  79  Summanden  79  <=     Bausteine terms16                            Prüfung: OK
  m=17  Schranke  84  Summanden  84  <=     Bausteine terms13+hk4                        Prüfung: OK
  m=18  Schranke  89  Summanden  89  <=     Bausteine terms13+hk5                        Prüfung: OK
  m=19  Schranke  94  Summanden  94  <=     Bausteine terms13+hk3+hk3                    Prüfung: OK
  m=20  Schranke  99  Summanden  99  <=     Bausteine terms13+hk3+hk4                    Prüfung: OK
  m=21  Schranke 104  Summanden 104  <=     Bausteine terms13+hk3+hk5                    Prüfung: OK
  m=22  Schranke 109  Summanden 109  <=     Bausteine terms13+hk3+hk3+hk3                Prüfung: OK
  m=23  Schranke 114  Summanden 114  <=     Bausteine terms13+hk3+hk3+hk4                Prüfung: OK
  m=24  Schranke 119  Summanden 119  <=     Bausteine terms13+hk3+hk3+hk5                Prüfung: OK
  m=25  Schranke 123  Summanden 123  <=     Bausteine poly25                             Prüfung: OK
  m=26  Schranke 128  Summanden 128  <=     Bausteine terms13+terms13                    Prüfung: OK
  m=27  Schranke 133  Summanden 133  <=     Bausteine terms13+terms14                    Prüfung: OK
  m=28  Schranke 138  Summanden 138  <=     Bausteine poly25+hk3                         Prüfung: OK
  m=29  Schranke 143  Summanden 143  <=     Bausteine poly25+hk4                         Prüfung: OK
  m=30  Schranke 148  Summanden 148  <=     Bausteine poly25+hk5                         Prüfung: OK
Ausgabe: <temporäres Verzeichnis>
Gesamt: alle OK
```

In den Zweigen `f16-z2` und `f16-f2t` liefert das Rezept von Lean 5m − ⌊m/13⌋ Summanden. Das
liegt für m = 13, 14, 15 und 26 … 30 um eins unter 5m − ⌊m/16⌋. Genau 5m − ⌊m/16⌋ Summanden
entstehen im GF(2)-Zweig. Für 5m − ⌊2m/25⌋ trifft das Rezept die Schranke in allen drei Zweigen
genau.

## Zeugen im Format von Leaps in Bounds

`leaps-yaml/` enthält die Bausteine über ℤ, ℤ[1/2] und ℤ[1/6]:
`matmul-rank-2-3-m-upper-r.yml` für (m, r) = (3, 15), (4, 20), (5, 25), (13, 64), (14, 69),
(15, 74), (16, 79) und (25, 123).

Das Format folgt `certificates/README.md`: `constant`, `bound: upper`, `value`,
`kind: witness`, `witness.format: matmul`, `witness.data` mit einer Zeile je Summand. Eine Zeile
enthält u (n×m), v (m×p) und w (p×n), jeweils zeilenweise, durch `;` getrennt. Die Brüche sind
als `a/b` geschrieben. `submitted_by` und `date` sind Platzhalter (`'<github-username>'`,
`'<yyyy-mm-dd>'`). `notes` nennt Lean-Datei und Bezeichner und vermerkt, dass die Herkunft der
Konstruktion vor einer Einreichung anzugeben ist. Die erste Zeile ist der Kommentar
`# Außerhalb der Stufen, ungeprüft, kein Status.`. Eingereicht wurde nichts.

**Umrechnung von ⟨3,2,m⟩ auf ⟨2,3,m⟩.** Leaps schreibt ⟨n,m,p⟩ = Σ a_ij ⊗ b_jk ⊗ c_ki. Der
Eintrag (i,k) von AB erhält das Produkt mal w_ki. Für das Tripel (U, V, W) eines Summanden in der
Konvention der JSON-Dateien (U 3×2, V 2×m, W 3×m) lautet der Leaps-Zeuge für ⟨2,3,m⟩

  (u, v, w) = (Uᵀ, W, Vᵀ),  mit Uᵀ 2×3, W 3×m, Vᵀ m×2.

Begründung: Σ_t Uᵀ[a][b] W[b'][c] Vᵀ[c'][a'] = Σ_t U[b][a] V[a'][c'] W[b'][c] =
[a=a'][b=b'][c=c'] nach den Brent-Gleichungen der JSON-Datei.

Der Auftrag spricht von einer zyklischen Vertauschung. Das trifft nur teilweise zu. In
Spurschreibweise hat ⟨3,2,m⟩ die Faktoren (U, V, Wᵀ) mit Wᵀ m×3. Eine zyklische Vertauschung
allein ergibt ⟨2,m,3⟩ oder ⟨m,3,2⟩. Zu ⟨2,3,m⟩ führt erst die Transpositionssymmetrie
(x, y, z) ↦ (zᵀ, yᵀ, xᵀ), also ⟨3,m,2⟩, gefolgt von einer zyklischen Vertauschung. Zusammen
ergibt das die Formel oben. Leaps führt Konstanten nur mit n ≤ m ≤ p, daher `matmul-rank-2-3-m`.

`pruefe.py` prüft die YAML-Dateien in dieser Spurkonvention mit eigenem Code. Zur Probe der
Konvention lief das Strassen-Beispiel aus dem README durch: es besteht. Mit transponiertem w
fällt es durch (8 verletzte Gleichungen). PyYAML 6.0.3 liest alle acht Dateien.

## Offene Punkte

1. **Nicht exportierte Zerlegungen aus `Pappus*.lean`.** `gf3_15` und `gf3_16`
   (`PappusThreeSmall.lean`, `PappusThreeLarge.lean`) sowie `gf4_15` und `gf4_16`
   (`PappusFour.lean`) dienen nur `rank15_zmod`, `rank16_three` und `rank15_four`/`rank16_four`
   in `PappusRank.lean`. Keiner der Sätze in `SolutionPappus` verwendet sie. Mit `gf3Ops`
   wären `gf3_15` und `gf3_16` sofort exportierbar. Für `gf4_*` bräuchte `pruefe.py`
   GF(4)-Arithmetik.
2. **`rank_99_bounds`** (obere Hälfte über `Kernsatz.tensorRank_3_2_99_le`) gehört nicht zu
   den fünf genannten Sätzen und ist nicht exportiert.
3. **Untere Schranken.** Die unteren Hälften von `ranks_13_to_15`, `rank_16` und
   `rank_25_bounds` kommen aus `yang_plus_one_from_twelve` bzw. `lower_all`. Sie sind keine
   Zerlegungen und gehören nicht zu diesem Export.
4. **Abgleich mit den Quell-JSON-Dateien.** Die Lean-Kommentare nennen Quelldateien, z. B.
   `3x2x13-r64-q-from3.json` und `3x2x14-r69-f2t-m7.json`. Diese lagen außerhalb meiner
   Leseliste und wurden nicht verglichen. Der Export enthält die skalierte Form aus Lean: u und v
   ohne Nenner, w trägt 1/d. Er kann sich von jenen Dateien durch Umskalieren der
   Rang-eins-Summanden unterscheiden.
5. **Leaps.** Die eigene Prüfung der YAML-Dateien setzt die Konvention aus dem README um. Der
   Prüfer von Leaps (`scripts/verify_certificates.py`) lief nicht. Nicht geprüft habe ich auch,
   welche Schranken Leaps für `matmul-rank-2-3-m` bereits führt und ob ein Zeuge dort etwas
   Neues wäre. Zerlegungen, die nur in Charakteristik 2 oder 3 gelten, nimmt Leaps laut README
   nicht an. Das Leaps-Format kennt keine Herkunftsangabe der Konstruktion, `notes` lässt sie
   offen. Nach Regel 9 von `CLAUDE.md` reicht kein Agent ein.
6. **Reihenfolge der Blöcke in `baue.py`.** Wo der Lean-Beweis `rank_add_columns K a b` nutzt,
   steht der Block der Breite a vorn. Wie `YangBounds.tensorRank_le_add_columns` die Spalten
   anordnet, habe ich nicht nachgelesen. Für die Gültigkeit spielt die Reihenfolge keine Rolle.
7. **Sprache der Skripte.** Kommentare und Docstrings sind englisch. Die Bildschirmausgaben und
   die JSON-Schlüssel sind deutsch, passend zur Sprache des Repos. Wenn das Repo englische
   Programmausgaben verlangt, ist das eine kleine Anpassung.
