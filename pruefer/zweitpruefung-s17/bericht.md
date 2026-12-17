# S17-02: zweites Prüfprogramm für die Zerlegung von ⟨2,4,5⟩ mit 32 Produkten

Auftrag: `erkundung/stufe17/s17-02-auftrag-zweitpruefer.md`. Programm: `pruefer/zweitpruefung-s17/pruefe.py` (Python 3, nur Standardbibliothek, exakte Arithmetik mit `fractions.Fraction`, keine Gleitkommazahlen).

Dieser Bericht vergibt keinen Status. Den Status setzt Justus.

## Gelesene Dateien und Offenlegung

Gelesen habe ich nur:
- `CLAUDE.md` (auch als Systemeinblendung der Sitzung);
- `PROTOKOLL.md`, nur Abschnitt 5 (Zeilen 904 bis 958);
- `erkundung/n2n/lean/paket-425-obergrenze/scheme-2x4x5-r32.json` auf `main`;
- `lean/YangBounds/Upper4x2x5.lean` auf `stufe17` (Commit `553a14acf5a6f9a1bea5871896decc2cbe0183bf`), nur die Zeilen 83 bis 190, als Daten;
- den Auftrag selbst.

Andere Prüfer, Generatoren, Berichte, `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht geöffnet. Spuren: Die Git-Ausgaben beim Abruf zeigten nur Commit-Betreffe von `main` („Portierung eingegangen, Pruefungen vergeben“, „Anfrage an Sol vorbereitet“); ein Urteil zu dieser Zerlegung kam darin nicht vor. Eingeblendete Prüfurteile aus dem Projektgedächtnis gab es nicht.

## Aufruf

Aus der Wurzel des Repos, nach `git fetch origin stufe17`:

```bash
python3 pruefer/zweitpruefung-s17/pruefe.py
```

Gleichwertig mit expliziten Vorgaben:

```bash
python3 pruefer/zweitpruefung-s17/pruefe.py --json erkundung/n2n/lean/paket-425-obergrenze/scheme-2x4x5-r32.json --lean-ref origin/stufe17
```

Die Lean-Datei liest das Programm mit `git show origin/stufe17:lean/YangBounds/Upper4x2x5.lean` und verwendet davon nur die Zeilen 83 bis 190. Mit `--lean-file PFAD` kann man stattdessen eine Datei angeben. Rückgabewert 0 genau dann, wenn alle Prüfungen bestehen; 2 bei abweichendem SHA-256.

Umgebung: Python 3.13.18, Linux. Laufzeit: 0,16 s (vom Programm gemessen), etwa 0,2 s Wanduhr.

## Ergebnisse

### 1. SHA-256

| Datei | SHA-256 |
|---|---|
| `scheme-2x4x5-r32.json` (berechnet) | `0cf6a9cb56216e221938bde7a1be8e52a8453339a0ccbfd902c22c9734f7d0fa` |
| erwartet laut Auftrag | `0cf6a9cb56216e221938bde7a1be8e52a8453339a0ccbfd902c22c9734f7d0fa` |

Stimmt überein. Die Datei auf `main` (`9d2daaa`) und bei `8cf7d60` hat denselben Hash (zusätzlich mit `git show 8cf7d60:… | sha256sum` nachgesehen).

Zur Nachvollziehbarkeit gibt das Programm auch den SHA-256 der gelesenen Lean-Zeilen 83 bis 190 aus (Zeilen mit `\n` verbunden, ohne abschließenden Zeilenumbruch): `63ad3c3c618ca2bfcdf3aa4c3b837f9da93de61539d1f9d0c473e423e3f7b5de`.

### 2. Zahlbereich

- Alle 1216 Koeffizienten (32 · (8 + 20 + 10)) sind Zeichenketten der Form `p` oder `p/q` und werden exakt als Brüche gelesen.
- Vorkommende Nenner: 1 und 2. Größter Nenner: **2**.
- Alle Nenner sind Potenzen von 2: die Koeffizienten liegen in **ℤ[1/2]**.

### 3. Brent-Gleichungen (JSON-Konvention)

- `format` = [2, 4, 5], `rank` = 32 = Zahl der Terme. Das Feld `convention` stimmt wörtlich mit der Konvention überein, die das Programm umsetzt.
- Konvention: tr(XYZ) = Σ_t ⟨U_t,X⟩⟨V_t,Y⟩⟨W_t,Z⟩ mit X 2×4, Y 4×5, Z 5×2, ⟨M,N⟩ = Σ M[a][b]·N[a][b]. Da tr(XYZ) = Σ X[i][j]·Y[j][k]·Z[k][i], lauten die Gleichungen
  Σ_t U_t[i][j] · V_t[j'][k] · W_t[k'][i'] = [j = j'] · [k = k'] · [i = i']
  für alle i, i' ∈ {0,1}, j, j' ∈ {0..3}, k, k' ∈ {0..4}.
- Geprüfte Gleichungen: **1600** (8 · 20 · 10). Verletzt: **0**.

Gültigkeit: Die Gleichungen gelten exakt über ℚ. Da alle Koeffizienten in ℤ[1/2] liegen, gelten sie schon im Ring ℤ[1/2] und damit über jedem kommutativen Ring, in dem 2 invertierbar ist, insbesondere über **jedem Körper der Charakteristik ≠ 2**. Über Körpern der Charakteristik 2 sagt diese Prüfung nichts.

### 4. Die Lean-Tabellen als Daten

- Gelesen: `def u`, `def v`, `def w` aus den Zeilen 83 bis 190. Das Programm prüft die drei Doc-Kommentare und Signaturen wörtlich, entfernt die Zeilenkommentare `-- product r`, lässt nur die Zeichen `![]0-9,-` und Leerraum zu und liest dann die Tabellen. Formen: u 32×4×2, v 32×2×5, w 32×4×5, alle Einträge ganzzahlig.
- Gelesene Bedeutung laut Doc-Kommentaren: a_r = Σ u r i j · A i j (A 4×2), b_r = Σ v r p q · B p q (B 2×5), C s t = Σ_r w r s t · a_r · b_r / 8 („not transposed“, also C 4×5 mit Index s für die Zeile, t für die Spalte).
- Prüfung: Für jeden der 20 Einträge C s t wird Σ_r w r s t · a_r · b_r / 8 als Polynom in den 80 Unbestimmten A i j, B p q ausmultipliziert (über ℚ mit `Fraction`) und mit (A·B) s t = Σ_k A s k · B k t verglichen. Da a_r · b_r bilinear ist, kommen nur Monome A i j · B p q vor; geprüft werden alle 8 · 10 davon je Eintrag.
- Geprüfte Gleichungen (Monomkoeffizienten): **1600** (20 · 80). Verletzt: **0**.

Gültigkeit: Die Tabellen sind ganzzahlig, die Identität lautet in ganzzahliger Form Σ_r w r s t · u r i j · v r p q = 8 · [i = s] · [j = p] · [q = t]. Sie gilt also über jedem kommutativen Ring, in dem 8 (gleichwertig 2) invertierbar ist, insbesondere über **jedem Körper der Charakteristik ≠ 2**. Über Körpern der Charakteristik 2 sagt diese Prüfung nichts.

### 5. Zusammenhang Lean ↔ JSON

Übersetzung der Konventionen: tr(XYZ) = tr((XYZ)ᵀ) = tr(Zᵀ Yᵀ Xᵀ) = tr(Xᵀ Zᵀ Yᵀ). Mit A = Xᵀ (4×2) und B = Zᵀ (2×5) ist das Σ_{s,t} (A·B)[s][t] · Y[s][t]. Daraus:

| JSON | Lean | Begründung |
|---|---|---|
| ⟨U_t, X⟩ = Σ U_t[j][i] · A[i][j] | u_r ∼ U_tᵀ (4×2) | A = Xᵀ |
| ⟨W_t, Z⟩ = Σ W_t[q][p] · B[p][q] | v_r ∼ W_tᵀ (2×5) | B = Zᵀ |
| ⟨V_t, Y⟩ gepaart mit C = A·B | w_r ∼ V_t (4×5, nicht transponiert) | Ausgabepaarung Σ C[s][t]·Y[s][t] |

Ein Lean-Produkt r beschreibt denselben Term wie JSON-Term t genau dann, wenn u_r = α·U_tᵀ, v_r = β·W_tᵀ, w_r = γ·V_t mit α·β·γ / 8 = 1.

Ergebnis:
- Jedes der 32 Lean-Produkte hat genau einen passenden JSON-Term; die Zuordnung ist eine Bijektion, und zwar die **Identität** (Lean-Produkt r ↔ JSON-Term r für r = 1..32).
- Skalierungen (α, β, γ): (2, 2, 2) bei 28 Produkten (1–4, 6–9, 11–27, 29, 31, 32); (2, 1, 4) bei den Produkten 5, 10, 28, 30. In allen Fällen α·β·γ = 8.
- Gegenprobe auf Tensorebene: Der aus den Lean-Tabellen gebildete Tensor Σ_r u ⊗ v ⊗ w / 8 stimmt nach der obigen Übersetzung in allen 1600 Einträgen mit Σ_t U_tᵀ ⊗ W_tᵀ ⊗ V_t überein (0 Abweichungen).

Die Lean-Tabellen beschreiben nach dieser Prüfung dieselben 32 Produkte wie die JSON-Datei, nach Transposition ⟨2,4,5⟩ → ⟨4,2,5⟩ und Skalierung jedes Faktors mit einer Zweierpotenz.

## Selbsttest des Programms

Nicht Teil des Aufrufs, einmal von Hand ausgeführt, um zu sehen, dass das Programm Fehler erkennt:
- ein JSON-Koeffizient um 1/2 verändert: 8 Brent-Gleichungen verletzt;
- ein Eintrag von `w` um 1 verändert: 25 Monomgleichungen verletzt, keine Bijektion mehr, 25 Tensorabweichungen;
- Produkte 1 und 2 in allen drei Lean-Tabellen vertauscht: Bijektion wird als Vertauschung gefunden, Tensor unverändert.

## Grenzen

- Die Prüfung gilt nur für Körper (Ringe), in denen 2 invertierbar ist. Charakteristik 2 ist nicht abgedeckt.
- Punkt 4 prüft die Tabellen als Daten nach ihren Doc-Kommentaren. Ob der Lean-Rest der Datei diese Tabellen in derselben Bedeutung verwendet, habe ich nicht gelesen und nicht geprüft.
- Das Programm ist das zweite Prüfprogramm nach 5.2. Es stammt aus einer Sitzung ohne Einsicht in andere Prüfer oder Generatoren.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen; Rechenzeit unter einer Sekunde.
