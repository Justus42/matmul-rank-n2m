Außerhalb der Stufen, ungeprüft, kein Status.

# Meldepaket zu B-043 für drei Kataloge

Auftrag: `erkundung/katalog-export/auftrag-opus-meldung-b043.md`. Abgeschickt wurde nichts,
an fremden Repos wurde nichts geändert. Fremde Repos wurden nur lesend geklont, die Läufe ihrer
Prüfer fanden in Kopien im Arbeitsverzeichnis der Sitzung statt. Keine Fremdmodelle, keine
Subagenten.

## Gelesen und Lesestände

Gelesen: `CLAUDE.md`, der Auftrag, `erkundung/katalog-export/bericht.md`,
`erkundung/katalog-export/begleitchat-lesenotiz.md`,
`erkundung/chatgpt-katalogabgleich-ergebnisse.md`, `erkundung/chatgpt-definitionsabgleich-leaps.md`,
`lean/palomarPappus/formalization.yaml` (Beschreibung, Herkunftsabsatz), aus `PROTOKOLL.md` die
Abschnitte 5 und 9, aus `STATUS.md` den Stand und die Zeile B-043, dazu `baue.py` und die
Prüfsätze in `lean/YangBounds/PappusData13.lean`, `PappusData14.lean`, `PappusDyadic.lean`,
`PappusLift25.lean`. `LOG.md` (1,1 MB) habe ich nicht ganz gelesen, nur nach der Palomar-ID
durchsucht.

**Abweichung:** `STATUS.md` sagt bei B-043 noch „ID steht aus“. Der Auftrag, `README.md` und
`erkundung/begleitchat-uebergabe.md` nennen PALOMAR-2026-12-16-000056 v1. Die Meldetexte
verwenden diese ID. `STATUS.md` habe ich nicht geändert. Der Commit `0599b77` ist
`0599b77ac64d9c50a2ed6e82860221038c405ffc` (Merge von Pull Request 1104, 13.12.2026). Die
Lean-Dateien, die die Meldetexte nennen, liegen dort unter diesen Pfaden (geprüft über die
GitHub-API).

Fremde Stände, alle am 17.12.2026 abgerufen:

| Quelle | Stand |
|---|---|
| Leaps in Bounds, `daniel-munro/leaps-in-bounds` | `8c54c102b7c0d1c073725987d04f6acb4a871903` (16.12.2026) |
| MMC, `solven-eu/matmulcatalog` | `799a6601d63140ade55dc92b874e9770026f0ccf` (17.12.2026), `docs/catalog.json` |
| Lille, `sedoglavic/fmm_digest` | `292ac448da19ffbcaa4df8a9a425dc78834e2d5a` (16.12.2026), `fmm_sota.json` |
| Lille-Tensordateien, Spiegel `dronperminov/FastMatrixMultiplication` | `b764e5cabd3f215af00368b3f06a16319b82cae9`, nur `schemes/known/tensor/2x3x{5,13,16}_tensor.mpl` |

Die Seite fmm.univ-lille.fr war zunächst gesperrt. Nach Freigabe des Hosts durch Justus habe ich
die Hauptseite gelesen, angezeigte Version `38cceb4e4e4e2cffaabcea641dd7e3715c9eb311`. Sie führt
⟨2,3,m⟩ für alle m = 3 … 32 mit 5m Produkten, wie `fmm_sota.json`. Der Abschnitt Contact nennt
„Contact for this catalogue: Alexandre Sedoglavic (any feedback is welcome)“ mit einem Link auf
https://orcid.org/0000-0003-3225-8631. Eine Mailadresse oder einen Einreichweg nennt die Seite
nicht.

## 1. Prüfer von Leaps in Bounds

Prüfer: `scripts/verify_certificates.py --dry-run` am Stand `8c54c10`. Er ruft für die Familie
`matmul-rank` `matmul_rank_check_witness` auf. Dazu kam die CI-Prüfung
`scripts/check_certificates.py --allow-pending --new …`. Python 3.13, Pakete nach
`requirements.txt` von Leaps.

**Die acht Dateien in `leaps-yaml/`, unverändert:** Der Lader bricht ab, bevor ein Zeuge
geprüft wird. Grund: `submitted_by: '<github-username>'` ist kein GitHub-Name
(`submitted_by must be a GitHub username`).

**Dieselben acht Dateien, nur `submitted_by: Justus42` und `date: 2026-12-17` eingesetzt:**

| Datei | Prüfer von Leaps | Bemerkung |
|---|---|---|
| `matmul-rank-2-3-3-upper-15.yml` | ok | Name gleich einem vorhandenen Leaps-Zertifikat mit Wert 15 |
| `matmul-rank-2-3-4-upper-20.yml` | ok | ebenso, Wert 20 |
| `matmul-rank-2-3-5-upper-25.yml` | ok | ebenso, Wert 25 |
| `matmul-rank-2-3-13-upper-64.yml` | ok | Konstante außerhalb der Familie (siehe unten) |
| `matmul-rank-2-3-14-upper-69.yml` | ok | ebenso |
| `matmul-rank-2-3-15-upper-74.yml` | ok | ebenso |
| `matmul-rank-2-3-16-upper-79.yml` | ok | ebenso |
| `matmul-rank-2-3-25-upper-123.yml` | ok | ebenso |

Alle acht Zeugen bestehen also den Prüfer von Leaps. Gegenproben an
`matmul-rank-2-3-13-upper-64`: Mit einem verfälschten Koeffizienten meldet der Prüfer „The
coefficient of a_11 b_11 c_52 is -1/8, not 0“. Fehlt ein Summand, meldet er „The coefficient of
a_11 b_11 c_11 isn't 1“.

Die Dateien für m = 3, 4, 5 würden vorhandene Zertifikate von Leaps überschreiben. Sie
verbessern nichts und gehören nicht ins Paket.

**Die 20 Paketdateien `leaps/matmul-rank-2-3-{13…32}-upper-*.yml`:**
- `verify_certificates.py --dry-run` mit allen 20 IDs: 20 von 20 bestanden.
- `check_certificates.py --new` gegen die unveränderte Familie: 20 Fehler, je „outside its
  family's parameter_values in constants/families.yml, so the site doesn't list it“. Leaps führt
  ⟨2,3,p⟩ nur für p ≤ 6.
- Dasselbe mit `leaps/families-yml.patch`, der die Zeile ⟨2,3,·⟩ auf p ≤ 32 erweitert: keine
  Fehler, alle 20 „new bound: none recorded before“, Status „awaiting verification“.
- `sh scripts/build.sh check` mit Patch und den 20 Dateien: läuft durch (Exit 0).

Ob die Erweiterung der Familie die Darstellung der Seite stört, habe ich nicht geprüft. Die
Seite selbst (Jekyll) wurde nicht gebaut. Die Familie zeigt ein Raster mit den Spalten 2 bis 6.
Nach der Erweiterung hätten die Konstanten ⟨2,3,7⟩ bis ⟨2,3,12⟩ keine Schranke, weil Leaps für
sie keine Literatur führt.

**Bausteine über F₂(t), GF(2), GF(3):** Das Format lässt sie nicht zu. Leaps definiert den Rang
über ℂ (`constants/families.yml`, `formal/LeapsInBounds/Statements/MatMulRank.lean`). Der Prüfer
nimmt nur Koeffizienten der Form `[+-]?\d+(/\d+)?`, also ganze Zahlen und Brüche
(`scripts/certificates/families/matmul_rank.py`, `COEFFICIENT`). Ein Polynom in t oder eine
Restklasse ist dort kein Koeffizient. Auch `notes/matmul-rank.md` von Leaps sagt: Ein Verfahren
über 𝔽₂ beglaubigt erst nach einem Lift nach ℚ etwas. Das ist eine **Lücke**. Erzwungen habe ich
nichts. Für ℂ verliert die Meldung dadurch nichts: Über ℚ gilt bereits 5m − ⌊2m/25⌋, und das
ist für jedes m mindestens so gut wie 5m − ⌊m/16⌋, weil 2/25 > 1/16.

## 2. Ziele

Alle drei Kataloge rechnen in Charakteristik 0. Maßgeblich ist für sie deshalb die Schranke
5m − ⌊2m/25⌋ über ℚ. Die Schranke 5m − ⌊m/16⌋ für jeden Körper ist dort nur über GF(2) stärker,
und GF(2) führt keiner der drei als eigenen Eintrag mit diesem Prüfweg.

| | Leaps in Bounds | Lille (fmm.univ-lille.fr) | MMC (`solven-eu/matmulcatalog`) |
|---|---|---|---|
| Gibt es das Ziel? | ja | ja | ja, aktiv (letzter Commit 17.12.2026), nimmt Beiträge an (`CONTRIBUTING.md`) |
| Format | YAML-Zertifikat, `kind: witness`, `format: matmul`, eine Zeile je Produkt: u (2×3); v (3×m); w (m×2), rationale Koeffizienten | Maple-Datei `{n}x{m}x{p}_tensor.mpl`: `Tensor:=TriadSet([Triad([U, V, W]), …])`, A·B = Σ trace(Uᵀ A) trace(Vᵀ B) Wᵀ | JSON je Verfahren, Layout „dense rows“, `n`, `m`, `u`, `v`, `w`, C spaltenweise; optional eine Indexdatei `matmulcatalog-index/1` |
| Körperangabe | ℂ (Familiendefinition); Zeuge muss rational sein | keine eigene Angabe gesehen; Dateien sind rational (ℚ) | `fields` wird aus den Koeffizienten bestimmt; die Annahmeprüfung verlangt die Identität über ℚ, F2/F3 nur, wenn die Reduktion modulo 2 bzw. 3 aufgeht |
| Weg | Pull Request an `daniel-munro/leaps-in-bounds` (Dateien unter `certificates/matmul-rank/`, dazu Änderung an `constants/families.yml`); Fragen zur Familie als GitHub Discussion | Mail an den Betreiber Alexandre Sedoglavic (Katalogseite, Abschnitt Contact: „any feedback is welcome“; die Seite nennt keine Mailadresse, nur seine ORCID) | Issue an `solven-eu/matmulcatalog` („One-off schemes“) mit verlinkten Dateien; alternativ Anbindung des Repos (Issue-Vorlage „Wire a scheme repository“) |
| Aktueller Stand ⟨2,3,m⟩ | Konstanten nur für m ≤ 6 (15, 20, 25, 30); ab m = 7 kein Eintrag | 5m für m = 3 … 32 (Seite und `fmm_sota.json`) | 5m für m = 3 … 32 (bester Rang je Format in `docs/catalog.json`) |
| Würde sich verbessern | m = 13 … 32 als neue Konstanten (bisher keine Schranke), nur zusammen mit der Familienerweiterung | m = 13 … 32: um 1 (m = 13 … 24), um 2 (m = 25 … 32) | m = 13 … 32: um 1 (m = 13 … 24), um 2 (m = 25 … 32) |

Einzelwerte, Stand wie oben:

| m | unser Wert über ℚ, 5m − ⌊2m/25⌋ | Ring | Lille | MMC | Leaps |
|---|---|---|---|---|---|
| 13 | 64 | ℤ[1/2] | 65 | 65 | – |
| 14 | 69 | ℤ[1/2] | 70 | 70 | – |
| 15 | 74 | ℤ[1/2] | 75 | 75 | – |
| 16 | 79 | ℤ[1/2] | 80 | 80 | – |
| 17 | 84 | ℤ[1/2] | 85 | 85 | – |
| 18 | 89 | ℤ[1/2] | 90 | 90 | – |
| 19 | 94 | ℤ[1/2] | 95 | 95 | – |
| 20 | 99 | ℤ[1/2] | 100 | 100 | – |
| 21 | 104 | ℤ[1/2] | 105 | 105 | – |
| 22 | 109 | ℤ[1/2] | 110 | 110 | – |
| 23 | 114 | ℤ[1/2] | 115 | 115 | – |
| 24 | 119 | ℤ[1/2] | 120 | 120 | – |
| 25 | 123 | ℤ[1/6] | 125 | 125 | – |
| 26 | 128 | ℤ[1/2] | 130 | 130 | – |
| 27 | 133 | ℤ[1/2] | 135 | 135 | – |
| 28 | 138 | ℤ[1/6] | 140 | 140 | – |
| 29 | 143 | ℤ[1/6] | 145 | 145 | – |
| 30 | 148 | ℤ[1/6] | 150 | 150 | – |
| 31 | 153 | ℤ[1/6] | 155 | 155 | – |
| 32 | 158 | ℤ[1/6] | 160 | 160 | – |

Für m = 3 … 12 liegen beide Formeln bei 5m, dort verbessert sich nichts. Über m = 32 hinaus
führen Lille und MMC dieses Format nicht. ⟨2,3,99⟩ (481 ≤ R ≤ 486, `rank_99_bounds`) ist in
keinem der drei Kataloge ein Format und nicht exportiert.

## 3. Inhalt des Pakets

| Pfad | Inhalt |
|---|---|
| `erzeuge.py` | erzeugt `leaps/*.yml`, `schemes/*` und `lille/*` aus `../bausteine/` mit den Rezepten aus `../baue.py` (Zweig `f25-z6`, also `upper_bound_floor25` für 2 ≠ 0 und 3 ≠ 0), prüft jede Datei vor dem Schreiben exakt; `--lies-mpl DATEI` prüft eine Lille-Tensordatei |
| `leaps/matmul-rank-2-3-{m}-upper-{r}.yml` | 20 Zertifikate für Leaps, m = 13 … 32, `submitted_by: Justus42`, `date: 2026-12-17`, `notes` mit Lean-Datei, Bezeichner, Satz, Palomar-ID, Commit und Herkunft |
| `leaps/families-yml.patch` | Änderung an `constants/families.yml` von Leaps: ⟨2,3,·⟩ von p ≤ 6 auf p ≤ 32 |
| `schemes/2x3x{m}_m{r}_Q.json` | 20 Verfahren im Layout von MMC (dense rows, C spaltenweise) |
| `schemes/matmulcatalog-index.json` | Indexdatei für MMC mit SHA-256 je Datei, Lizenz Apache-2.0 (wie `LICENSE` des Repos) |
| `lille/2x3x{m}_tensor.mpl` | dieselben 20 Verfahren im Maple-Layout der Lille-Tensordateien, mit der Prüfzeile am Ende |
| `texte/leaps-pull-request.md` | Titel und Text des Pull Requests an Leaps |
| `texte/mmc-issue.md` | Titel und Text des Issues an MMC |
| `texte/lille-mail.md` | Betreff und Text der Mail an Lille |

Alle drei Texte nennen PALOMAR-2026-12-16-000056 v1 und den Commit `0599b77…`. Sie sagen, dass
die Zerlegungen von KI-Systemen gefunden und in Lean geprüft wurden und kein menschlicher
Mathematiker beteiligt war. Dafür übernehmen sie den Satz aus `formalization.yaml` wörtlich:
„The research and the formalization were carried out by AI systems, coordinated by Justus
Jeserigk; no human wrote or reviewed the mathematical arguments or the Lean proofs.“ Dazu kommt
der Satz über ChatGPT, Codex und GPT Astra aus demselben Absatz.

**Ausgabe von `erzeuge.py`** (Laufzeit etwa 2 s; die drei Zahlen am Zeilenende sind die
verletzten Gleichungen in der Konvention von Leaps, wie MMC die Datei liest, und in der
zurückgelesenen Lille-Datei):

```
== <2,3,m>, m = 13 .. 32: Leaps certificate, matmulcatalog scheme, Lille tensor file
   (exact checks: Leaps convention / as matmulcatalog reads it / Lille file read back)
  2x3x13_m64_Q.json      rank  64 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13                          violated 0 / 0 / 0
  2x3x14_m69_Q.json      rank  69 = 5m - floor(2m/25)  ring Z[1/2]   blocks q14                          violated 0 / 0 / 0
  2x3x15_m74_Q.json      rank  74 = 5m - floor(2m/25)  ring Z[1/2]   blocks q15                          violated 0 / 0 / 0
  2x3x16_m79_Q.json      rank  79 = 5m - floor(2m/25)  ring Z[1/2]   blocks q16                          violated 0 / 0 / 0
  2x3x17_m84_Q.json      rank  84 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk4                      violated 0 / 0 / 0
  2x3x18_m89_Q.json      rank  89 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk5                      violated 0 / 0 / 0
  2x3x19_m94_Q.json      rank  94 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk3+hk3                  violated 0 / 0 / 0
  2x3x20_m99_Q.json      rank  99 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk3+hk4                  violated 0 / 0 / 0
  2x3x21_m104_Q.json     rank 104 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk3+hk5                  violated 0 / 0 / 0
  2x3x22_m109_Q.json     rank 109 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk3+hk3+hk3              violated 0 / 0 / 0
  2x3x23_m114_Q.json     rank 114 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk3+hk3+hk4              violated 0 / 0 / 0
  2x3x24_m119_Q.json     rank 119 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+hk3+hk3+hk5              violated 0 / 0 / 0
  2x3x25_m123_Q.json     rank 123 = 5m - floor(2m/25)  ring Z[1/6]   blocks q25                          violated 0 / 0 / 0
  2x3x26_m128_Q.json     rank 128 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+q13                      violated 0 / 0 / 0
  2x3x27_m133_Q.json     rank 133 = 5m - floor(2m/25)  ring Z[1/2]   blocks q13+q14                      violated 0 / 0 / 0
  2x3x28_m138_Q.json     rank 138 = 5m - floor(2m/25)  ring Z[1/6]   blocks q25+hk3                      violated 0 / 0 / 0
  2x3x29_m143_Q.json     rank 143 = 5m - floor(2m/25)  ring Z[1/6]   blocks q25+hk4                      violated 0 / 0 / 0
  2x3x30_m148_Q.json     rank 148 = 5m - floor(2m/25)  ring Z[1/6]   blocks q25+hk5                      violated 0 / 0 / 0
  2x3x31_m153_Q.json     rank 153 = 5m - floor(2m/25)  ring Z[1/6]   blocks q25+hk3+hk3                  violated 0 / 0 / 0
  2x3x32_m158_Q.json     rank 158 = 5m - floor(2m/25)  ring Z[1/6]   blocks q25+hk3+hk4                  violated 0 / 0 / 0
all OK
```

Konventionen und Gegenproben:
- **Lille:** Der Leser von `erzeuge.py --lies-mpl` liest die echten Lille-Dateien
  `2x3x5_tensor.mpl` (25 Produkte), `2x3x13_tensor.mpl` (65) und `2x3x16_tensor.mpl` (80) aus
  dem Spiegel. Alle drei erfüllen die Gleichungen in derselben Konvention. Die Konvention der
  erzeugten Dateien stimmt also mit der von Lille überein. Wird in der erzeugten Datei für
  m = 13 eine Zahl verändert (8 → 7 im ersten U), meldet der Leser 54 verletzte Gleichungen und
  endet mit Exit 1.
- **MMC:** Die Datei für m = 13, so gelesen, wie MMC sie liest, hat 0 verletzte Gleichungen.
  Mit einem verfälschten Eintrag in w sind es 38. Liest man C zeilenweise statt spaltenweise,
  sind es 144. Den Java-Prüfer von MMC (`VerifyOneScheme`, `ImportContributedSchemes`) habe ich
  nicht laufen lassen: Der Maven-Build wurde in der Sitzung nicht zugelassen.
- **Leaps:** wie in Abschnitt 1, mit dem Prüfer von Leaps selbst.

## 4. Was Justus zum Abschicken tun muss

Alle Links in den Texten zeigen auf `main` dieses Repos. Sie gelten erst nach dem Merge dieses
Pull Requests.

1. **Leaps:** `daniel-munro/leaps-in-bounds` forken. Die 20 Dateien aus `leaps/` nach
   `certificates/matmul-rank/` kopieren. Im Fork `git apply families-yml.patch` ausführen. Das
   Datum ist der Tag der Einreichung in UTC; neu erzeugen mit
   `python3 erzeuge.py --datum JJJJ-MM-TT`. Danach den Pull Request mit Titel und Text aus
   `texte/leaps-pull-request.md` öffnen. Für einen Erstbeitrag startet die CI von Leaps erst
   nach Freigabe durch einen Maintainer. Wer lieber erst fragt, ob die Familie erweitert werden
   soll, stellt den ersten Absatz des Textes als GitHub Discussion ein.
2. **MMC:** Ein Issue an `solven-eu/matmulcatalog` mit Titel und Text aus `texte/mmc-issue.md`
   öffnen. Die Dateien sind verlinkt, ein Anhang ist nicht nötig.
3. **Lille:** Die Mail aus `texte/lille-mail.md` an Alexandre Sedoglavic schicken. Seine
   Mailadresse steht nicht auf der Katalogseite. Sie muss über die Universität Lille bzw. CRIStAL
   oder sein ORCID-Profil gesucht werden; das habe ich nicht getan. Die Dateien sind verlinkt.
   Wer sie anhängen will, packt den Ordner `lille/`.

## Offene Punkte

1. Die Mailadresse für Lille steht nicht auf der Katalogseite (siehe oben).
2. Die Seite von Leaps habe ich mit erweiterter Familie nicht gebaut. Ob der Maintainer die
   Familie erweitert und bis wohin, entscheidet er.
3. Die unteren Schranken (R(⟨3,2,16⟩) = 79 über jedem Körper, 64/69/74 über Körpern mit
   mindestens drei Elementen) sind nicht gemeldet. Für Leaps bräuchten sie ein
   Lean-Zertifikat mit einer Challenge in der Form von Leaps, beglaubigt über Palomar wie bei
   ⟨2,4,4⟩. Das gibt es nicht. Lille und MMC führen keine unteren Schranken als Einträge;
   MMC hat `docs/LOWER_BOUNDS.md`, das habe ich nicht gelesen.
4. Die Verfahren über GF(2) allein (`binaryTerms16`, `terms17`, `binaryTerms18`) und über
   F₂(t) sind in keinem der drei Formate meldbar (siehe Abschnitt 1). Die Texte an MMC und
   Lille bieten die GF(2)-Verfahren auf Nachfrage an.
5. Die zusammengesetzten Verfahren (m ≠ 13, 14, 15, 16, 25) stehen nicht als Tabelle in Lean.
   Lean beweist die Schranke über `rank_add_columns`. Die Tabellen prüfen nur `erzeuge.py` und
   der Prüfer von Leaps. Die `notes` der Leaps-Zertifikate sagen das. Die Texte an MMC und Lille
   nennen die Blöcke.
6. Die Meldetexte behaupten keine Priorität, nur den Abstand zum Katalogstand des 16. bzw.
   17.12.2026.
