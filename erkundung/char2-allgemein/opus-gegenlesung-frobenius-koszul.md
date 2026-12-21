Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Frobenius gegen den Koszul-Rang (Schranke 2g ≤ d + e)

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/char2-allgemein/auftrag-opus-gegenlesung-frobenius-koszul.md`, Auftragsnummer `opus-gegenlesung-frobenius-koszul`. **Lesestand:** `main` bei `adc4fdc281dd4b663abe6fa1e90f5fffea033d25`, dem ersten Commit mit dem Auftrag. Gearbeitet habe ich an `d2f39dda6d05fe76f16c3c007ec2d33c9a98e197`. Alle unten genannten Dateien sind zwischen beiden Ständen unverändert (`git diff`, leer). Keine Subagenten, keine Fremdmodell-Anfragen. Vier Rechenblöcke, jeder unter fünf Minuten (Anhang).

**Gegenstand.** `erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` (Dot) mit dem Ordner `chatgpt-m15-frobenius-koszul/`.

**Belegarten.** *hergeleitet* heißt: eigene Herleitung in diesem Text. *nachgerechnet* heißt: fremde Herleitung oder Zählung selbst nachvollzogen oder neu ausgeführt. *übernommen (Quelle)* heißt: mit Fundstelle, nicht nachgeprüft. „Lean“ heißt: ein Satz im Quelltext unter `erkundung/`, Fundstelle angegeben. Gebaut habe ich nichts.

**Gelesen.** `CLAUDE.md`, der Auftrag, der Gegenstand mit allen Programmen. Die Eingänge an ihren Fundstellen: `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` §1.1–§2.2, `chatgpt-restprofile-9-11.md` §0 und §3 (14), `chatgpt-f2-kubik-m12-15.md` §1–§2, `chatgpt-m18-f2-fortsetzung.md` §1 (nur die DIM-Zeile), `chatgpt-omega-defekt.md` §0 und (1), `opus-lean-rahmenbruecke.md` (K3, K4), `erkundung/moonshots/3215-binaer/chatgpt-3215-fenster.md` (Kopf) und `fenster-pruefer/README.md`. Lean: `lean/paket-lemma-f/BinaryLemmaF.lean` (`diag_injective`), `BinaryFrameBridge.lean` (Satzköpfe, `frobWitness_of_moves`), `lean/paket-f2-rest/BinaryRestProfiles.lean` (`binary_rest_profile`). Unter `versuche/` gibt es nichts zu diesem Ansatz.

## Teil 1: Urteil

### Übersicht

| Nr. | Schritt (Gegenstand) | Urteil | Belegart |
|---|---|---|---|
| 1 | Eingang: J ⊕ a₁²J ⊕ a₂²J direkt, dim J = m, s = 0 (§1, „Übernommen“) | trägt mit Präzisierung (Fundstelle) | nachgerechnet an der Fundstelle |
| 2 | Untergrenze 3m ≤ dim SP₁ | trägt | hergeleitet |
| 3 | Bilder von μ im Kern der Auswertung J ⊗ P₂ → SP₁ | trägt | hergeleitet, nachgerechnet (Skript) |
| 4 | dim ker μ = n, exakt | trägt | hergeleitet, nachgerechnet (Skript) |
| 5 | Obergrenze dim SP₁ ≤ 6m − 3ρ + n | trägt | hergeleitet |
| 6 | DIM-Identitäten n = 3k + g + d + e, dim S = 2m − k − g, ρ = m + k + g bei s = 0 | trägt | hergeleitet aus DIM1/DIM2, nachgerechnet (Skript) |
| 7 | 2g ≤ d + e und die Verfeinerung 0 ≤ dim SP₁ − 3m ≤ d + e − 2g; der Gleichheitsfall | trägt | hergeleitet |
| 8 | Einsetzung in die Profiltabelle, `profilecheck.py` | trägt mit Präzisierung („Alternativausschluss“ für 13.5; Rest bei m = 13 hängt an K39) | nachgerechnet (eigenes Skript) |
| 9 | §3: nur übernommene Fensterdaten und zwei neue lineare Zählrestriktionen | trägt | nachgerechnet (Dateivergleich) |
| 10 | §3: die Restriktionen 16 ≤ \|Ω\| ≤ 24 folgen aus den Quellen | trägt mit Präzisierung (eine Teilungleichung steht so nicht in der Quelle; Ergebnis bleibt) | nachgerechnet an den Fundstellen |
| 11 | §3: Kodierung und vollständige Aufzählung der vier Fenster | trägt | nachgerechnet (Neulauf und unabhängiger Löser) |

Keine Lücke, nichts falsch. Die Kernbestimmung von μ ist richtig, und zwar charakteristikfrei.

### 1. Eingang: der direkte Frobenius-Summand

**Nachgerechnet an der Fundstelle.** Die Direktheit von J ⊕ a₁²J ⊕ a₂²J ist Lemma F (`opus-binaerer-schritt-m10-12.md` §1.1). Sie steht dort als (F4) in §1.3 und nicht, wie der Gegenstand zitiert, in §1.1–1.2. Im bewegten Rahmen braucht sie κ ≠ 0. Das ist §2.2 derselben Datei. Lean: `diag_injective` in `BinaryLemmaF.lean` (Zeuge `FrobWitness`), im bewegten Rahmen über `frobWitness_of_moves` (`BinaryFrameBridge.lean`, Z. 209). Dazu kommen dim J = m (`S8.finrank_Jspace`, dort zitiert) und s = 0 (F2, Lean `binary_V0_eq_bot`).

**Präzisierung.** Die Fundstelle ist §1.1–§2.2 (Lemma F, F4, κ ≠ 0), nicht §1.1–1.2. An der Sache ändert das nichts. Voraussetzungen sind: Charakteristik 2, ursprüngliche α_t über F₂, SC (a₀ = 1, keine Nullform) und der bewegte Rahmen. β_t und C_t dürfen beliebig sein.

### 2. Untergrenze 3m ≤ dim SP₁

**Hergeleitet.** S = JP₁ = J + a₁J + a₂J enthält a_iJ. Also enthält SP₁ = S + a₁S + a₂S die Räume J, a₁²J und a₂²J. Nach Lemma F ist ihre Summe direkt, mit Dimension 3m.

Benutzt werden nur Lemma F, dim J = m und a₀ = 1. Fehlerfreiheit (FE), g = 0, d = 0 oder eine Profilannahme gehen nicht ein. Die Behauptung „ohne Fehlerfreiheit und ohne g = 0“ **trägt**.

### 3. und 4. Die Kernbestimmung von μ

Bezeichnungen wie im Gegenstand und in `chatgpt-restprofile-9-11.md` §0. J ⊂ F^r hat die Dimension m. Die formalen Räume sind J ⊗ P₁ = J³ (Dimension 3m) und J ⊗ P₂ = J⁶ mit den Monomen X_iX_j, i ≤ j (Dimension 6m). Die Auswertung ist ev₁(j₀, j₁, j₂) = Σ a_i j_i mit dem Bild S. T = ker ev₁ ist J³₀ aus (1) der Quelle, ρ = dim T = 3m − dim S. Die Auswertung ev₂: J ⊗ P₂ → F^r schickt (j_{ij}) auf Σ a_i a_j j_{ij} und hat das Bild JP₂ = SP₁.

**Hergeleitet (Schritt 3, Bilder im Kern).** μ(t ⊗ X_i) = Σ_k t_k X_iX_k. Dann ist ev₂(μ(t ⊗ X_i)) = a_i · Σ_k a_k t_k = a_i · ev₁(t) = 0, denn die Produkte sind koordinatenweise und kommutativ. Also gilt im μ ⊆ ker ev₂.

**Hergeleitet (Schritt 4, Kern von μ).** Ein Element von T ⊗ P₁ ist Σ_i t_i ⊗ X_i mit t_i = (t_{i0}, t_{i1}, t_{i2}) ∈ T. Sein Bild ist Σ_{i,k} t_{ik} X_iX_k. Der Koeffizient von X_i² ist t_{ii}, der von X_iX_k (i < k) ist t_{ik} + t_{ki}. Das Bild ist also genau dann null, wenn die Matrix (t_{ik}) alternierend ist. Das gilt in jeder Charakteristik, auch in Charakteristik 2, denn die Diagonale wird gesondert verlangt. Schreibe x = t₀₁, y = t₀₂, h = t₁₂. Die Zeilen müssen in T liegen:

- Zeile 1, (−x, 0, h): −x + a₂h = 0, also x = a₂h.
- Zeile 2, (−y, −h, 0): −y − a₁h = 0, also y = −a₁h.
- Zeile 0, (0, x, y): a₁a₂h − a₂a₁h = 0, gilt immer.

Alle Einträge liegen in J genau dann, wenn h, a₁h, a₂h ∈ J, also h ∈ H. Umgekehrt gibt jedes h ∈ H so ein Element. Also ist ker μ ≅ H, und dim ker μ = n gilt **exakt**. Eine Schranke für Θ oder ein anderer Brent-Eingang wird nicht gebraucht.

**Nachgerechnet (Skript `kern_mu.py`).** 120 Zufallsinstanzen über GF(2), GF(3) und GF(5), mit r ≤ 21 und m ≤ 11, teils mit eingepflanztem H ≠ 0. In jeder Instanz gilt im μ ⊆ ker ev₂, dim ker μ = dim H und dim JP₂ ≤ 6m − 3ρ + n. Die Gleichung ker μ ≅ H ist reine lineare Algebra und hängt nicht von Brent ab. Deshalb ist ein Test an beliebigen (J, a₁, a₂) aussagekräftig.

### 5. Obergrenze

**Hergeleitet.** dim SP₁ = 6m − dim ker ev₂ ≤ 6m − dim im μ = 6m − (3ρ − n). Die Obergrenze **trägt**.

### 6. DIM-Identitäten

**Hergeleitet.** Aus (1) und (3) der Quelle (`chatgpt-restprofile-9-11.md` §0; Lean `slope_dimension_identities`, wie in `binary_rest_profile` benutzt). Setze k = 5m − r, also x = 5r − 24m = m − 5k. Mit s = 0 und v = n gilt:

- dim S = r − 3m − g = 2m − k − g, also ρ = 3m − dim S = m + k + g;
- DIM2 mit s = 0 ergibt 5h* = 3m − 8x + 10g + 15d + 15e − 0, also h* = m − 8k − 2g − 3d − 3e;
- DIM1 ergibt n = x − g − 2d − 2e − h* = 3k + g + d + e.

Kontrolle: h* = ρ − 3n + s stimmt mit diesen Werten. Eingesetzt gilt 6m − 3ρ + n = 3m + d + e − 2g. **Nachgerechnet** in `profile_dim.py` (Asserts für jede Lösung bei m = 13, 14, 15).

### 7. Die Ungleichung und ihre Verfeinerung

**Hergeleitet.** Aus Schritt 2 und 5 folgt 3m ≤ dim SP₁ ≤ 3m + d + e − 2g, also 2g ≤ d + e. Beide Schranken betreffen denselben Raum SP₁. Die Dimension von ker ev₂ / im μ ist 3m + d + e − 2g − dim SP₁, also höchstens d + e − 2g. Im Fall d + e = 2g ist SP₁ = J ⊕ a₁²J ⊕ a₂²J, und ker ev₂ = im μ. Die drei Aussagen des Gegenstands **tragen**.

Gültigkeitsbereich: Charakteristik 2 mit binären ursprünglichen Linksfaktoren, bewegter Rahmen, beliebige Länge r. Die Ungleichung braucht kein m ≤ 15 und kein r = 5m − 1. Erst die Einsetzung braucht k = 5m − r.

### 8. Profiltabelle und `profilecheck.py`

**Nachgerechnet.** `profilecheck.py` codiert 18 Zeilen als (m, g, d, e, n) mit k = 1. Ich habe sie gegen `chatgpt-f2-kubik-m12-15.md` §2 abgelesen: Alle Tupel stimmen. Die Obergrenzen sind 13.5: 37, 13.7: 38, 14.5: 40, 14.9: 41, 15.6: 43, 15.12: 44, 15.17: 42. Sie stimmen mit der Tabelle des Gegenstands.

Das eigene Skript `profile_dim.py` zählt ohne die Kubik-Tabelle alle DIM-Profile mit s = 0 bei r = 5m − 1 auf. Es vergleicht sie mit den Zeilen der Quelle und prüft dim K″ = 3m + g + d für jede s = 0-Zeile. Unter den Rest-Zeilen fallen genau 13.5, 13.7, 14.5, 14.9, 15.6, 15.12 und 15.17. Es bleiben 13.3; 14.1, 14.2, 14.3, 14.7, 14.8; 15.1, 15.2, 15.3, 15.9, 15.10. Die Ausgabe steht in `opus-gegenlesung-frobenius-koszul/profile_dim-ausgabe.txt`.

**Präzisierungen.**
- **13.5.** In der zitierten Tabelle ist 13.5 eine Rest-Zeile, nicht schon ausgeschlossen. Der Kopf des Gegenstands spricht von einem „kurzen Alternativausschluss“. Das ist nur richtig, wenn man einen Ausschluss außerhalb der zitierten Tabelle mitzählt, etwa den binären Abstieg von H, den §2 erwähnt. Gegenüber der zitierten Quelle ist es ein neuer Ausschluss.
- **„Bei m = 13 bleibt nur 13.3.“** Das gilt nur, wenn man die K39-Ausschlüsse von 13.1 und 13.2 übernimmt (`chatgpt-f2-kubik-m12-15.md` §1, Code K39). Beide überleben die neue Schranke (Obergrenze 39 und 40, Untergrenze 39). Der Gegenstand sagt „bei Übernahme der bisherigen Ausschlüsse“. Das ist richtig, sollte aber an dieser Stelle K39 nennen.

### 9. bis 11. Der Fenstertest in §3

**Nachgerechnet (Schritt 9, nur übernommene Daten).** `make.py`, `windows.py`, `exact.cpp`, `realize.py`, `checkcuts.py`, `shared.py`, `cut.py`, `kill.py`, `local.py`, `s0.json`, `s2.json` und ihre `.5sol`- und `.cuts`-Dateien sind byteweise gleich mit `erkundung/moonshots/3215-binaer/fenster-pruefer/` (`cmp`). Neu sind nur `omegainput.py` (die zwei Zählrestriktionen) und `profilecheck.py`. `omegainput.py` hängt an jedes Fenstersystem genau zwei Zeilen an: die Rang-zwei-Belegungen im Fenster sind mindestens 16 − old, und die Rang-eins-Belegungen sind mindestens target − 24 + old. Zusammen mit der Summenbedingung = target, die `exact.cpp` immer setzt, heißt das 16 ≤ old + (Rang-zwei-Belegungen im Fenster) ≤ 24. Hier ist old die Zahl der Rang-zwei-Linksfaktoren außerhalb des Fensters. Das ist genau die behauptete exakte affine Funktion von \|Ω\|. Weitere Änderungen gibt es nicht.

**Nachgerechnet an den Fundstellen (Schritt 10, Herkunft der Restriktionen).** Ω = {t : c(t) ≠ 0} ist die Menge der Terme, deren Linksfaktor als 3×2-Matrix Rang zwei hat (`chatgpt-omega-defekt.md` §0). Der Rang ist invariant unter Basiswechsel und Skalierung. Lean K3 hat dafür ausdrücklich „Invarianz von Ω unter Rahmenwechsel, Rückübertragung auf F₂“ (`opus-lean-rahmenbruecke.md`, `RBFrame.lean`).

- **Untergrenze.** K4 (Lean `RBCount.lean`, `six_mul_le`) sagt 6m ≤ \|Ω\| + r, bei m = 15, r = 74 also \|Ω\| ≥ 16. Gleichwertig nach (14) in `chatgpt-restprofile-9-11.md` §3: \|Ω\| = ρ + u + d_Ω + q ≥ ρ = 16 bei g = 0.
- **Obergrenze.** K3 sagt \|Ω\| + r ≤ 6m + 4g + 4d, also \|Ω\| ≤ 16 + 4g + 4d. Mit g = 0 und d ≤ 2 in allen fünf Restprofilen folgt \|Ω\| ≤ 24.

**Präzisierung.** Die Ungleichung u ≤ g + d_Ω + q_Ω aus §3 des Gegenstands steht so nicht an der Fundstelle. (14) der Quelle gibt u − g ≤ u_S ≤ d + q, also u ≤ g + d + q. Damit erhält man \|Ω\| ≤ ρ + g + 2d + 2q ≤ ρ + 3g + 4d, mit q ≤ g + d aus `chatgpt-omega-defekt.md` (1). Bei g = 0 gibt das wieder 16 + 4d ≤ 24. Das Ergebnis trägt also, und über K3/K4 steht es ohnehin sauber in den Quellen. Außerdem ist die Überschrift von §3 der Quelle „für d = 1“. Die Formel (14) selbst ist dort aber allgemein hergeleitet.

**Nachgerechnet (Schritt 11, Kodierung und Vollständigkeit).**
- `run.sh` habe ich in einer frischen Kopie neu ausgeführt. Exit-Code 0, und die Ausgabe ist zeichengleich mit `ausgabe.txt`. Alle vier `exact`-Läufe melden `complete 1`.
- Die zwölf skalaren Quotientenzeugen je Fenster 2.11 und 2.4 stehen in `*.kill`. Ich habe sie mit `kill.py` von Grund auf neu erzeugt. Sie sind byteweise gleich, und `checkcuts.py` rechnet sie nach (jeweils 12).
- Mit eigenem Rang-zwei-Test und dem Löser OR-Tools CP-SAT (nicht `exact.cpp`) habe ich alle Lösungen der vier Systeme aufgezählt (`omega_cpsat.py`). Ergebnis: 0.2 unlösbar; 2.8 genau 30 Lösungen; 2.11 und 2.4 je genau 544. Die Lösungsmengen sind gleich mit denen von `exact.cpp`. old ist 8 (s0-Fenster) bzw. 10 (s2-Fenster), und jedes Fenster hat 18 Rang-zwei-Werte unter seinen 31 Linksfaktoren. Die Ausgabe steht in `omega_cpsat-ausgabe.txt`.

Die nachfolgenden Tests (Dimension, Spann, Quotient in `realize.py` und `checkcuts.py`) sind übernommen und unverändert. Ihre Richtigkeit gehört nicht zu diesem Auftrag. Die vier Ausschlüsse gelten nur für die festen Starts s0 und s2, wie der Gegenstand selbst sagt.

### Bedingtheit im Ganzen

§1 ist für sich vollständig (Eingänge: Lemma F, κ ≠ 0 im bewegten Rahmen, DIM1/DIM2). Diese Eingänge sind als Lean-Sätze unter `erkundung/` vorhanden, aber ungeprüft. Die Zahl der Restprofile in §2 hängt außerdem an den übernommenen Ausschlüssen (F, Q0, K39, Kubik-Lemma). §3 hängt an K3/K4 und an den übernommenen Fenstertests. Siehe aber Teil 2, Punkt 1: Für die Restriktion \|Ω\| ≤ 24 braucht man weniger, als §3 angibt.

## Teil 2: Was sich ergibt (vermutet)

1. **Bei m ≤ 15 erzwingt die Schranke allein g = 0, ohne Kubik-, Q0- und K39-Ausschlüsse.** Bei r = 5m − 1 und s = 0 gilt h* = m − 8 − 2g − 3d − 3e ≥ 0. Ein Profil mit g ≥ 1 braucht nach der neuen Schranke d + e ≥ 2, also m ≥ 8 + 2 + 6 = 16. `profile_dim.py` bestätigt das: Bei m = 13 bis 15 fällt jedes DIM-Profil mit s = 0 und g ≥ 1. Dazu gehören die Q0-Zeilen 15.11 und 15.15 und sieben Tupel, die die Kubik-Tabelle gar nicht führt. Außerdem gilt d ≤ 2 bei m = 15, denn 3d ≤ m − 8. Die Restriktion 16 ≤ \|Ω\| ≤ 24 in §3 folgt dann schon aus Lemma F, DIM, der neuen Schranke und K3/K4, ohne die übrigen übernommenen Profilausschlüsse. Ab m = 16 lässt die Schranke Profile mit g ≥ 1 zu.

2. **Ja, die Schranke ist ein kleiner Lean-Gegenstand.** Sie schließt an `paket-lemma-f` und `paket-f2-rest` an. Bausteine:
   - eine lineare Abbildung μ: (Fin 3 → J30 M) → (Fin 6 → Jspace M);
   - eine lineare Äquivalenz ker μ ≃ f0N M über h ↦ (die alternierende Matrix aus Schritt 4);
   - im μ ≤ ker ev₂ und range ev₂ = subP1 M (subP1 M (Jspace M));
   - Rang-Nullität, `finrank_Jspace` und dim J30 = 3m − dim S (Quelle (1), in Lean `YangN3Teil3.finrank_map_add_finrank_inf_ker` oder Ähnliches);
   - für die Untergrenze `diag_injective`, als Einbettung von Jspace³ in den Raum zweiten Grades.

   Zusammen mit `rest_arith` würde das die Profilliste `restProfiles` bei m = 13 bis 15 um die sieben Zeilen kürzen. Nach meiner Schätzung sind das einige hundert Zeilen ohne neue Mathematik. Am meisten Arbeit macht vermutlich die Darstellung von J ⊗ P₂ als Fin 6 → Jspace und die Gleichheit des Auswertungsbilds mit SP₁.

3. **Der Gleichheitsfall bei 15.1 (und 14.1) ist ein struktureller Hebel.** Dort ist d = e = g = 0, die Ober- und die Untergrenze fallen auf 3m zusammen. Es folgt SP₁ = J ⊕ a₁²J ⊕ a₂²J, und jede formale Grad-zwei-Relation auf J kommt aus T. Bei g = 0 ist S = K′, also auch C = K″ = J ⊕ a₁²J ⊕ a₂²J. Das ist eine genaue Beschreibung von K″ durch Frobenius-Quadrate. Vielleicht liefert sie für 15.1 und 15.2 die fehlende Kopplung an die straffe Ω-Struktur aus §4 des Gegenstands. Bei 15.2 ist der Abstand höchstens e − 2g = 1. Nicht untersucht.

## Anhang: Rechenblöcke und Dateien

Alle Programme und Ausgaben liegen unter `erkundung/char2-allgemein/opus-gegenlesung-frobenius-koszul/`. Python 3.13, g++ (C++17), OR-Tools 9.15.

| Block | Inhalt | Dauer | Ausgabe |
|---|---|---|---|
| 1 | `run.sh` in einer Kopie. Der erste Lauf scheiterte an meinem eigenen Fehler: Ich hatte die `*.kill`-Eingaben gelöscht, weil `wc -l` sie als leer zeigte. Sie sind einzeilige JSON-Dateien ohne Zeilenende. | unter 1 min | — |
| 2 | `run.sh` vollständig neu (Exit 0, Ausgabe gleich `ausgabe.txt`); `kill.py 2.11 2.4` von Grund auf, dann `checkcuts.py` | unter 1 min | `lauf-ausgabe.txt` |
| 3 | `kern_mu.py` (Kern von μ, 120 Instanzen); `profile_dim.py` (DIM-Aufzählung, Abgleich mit der Kubik-Tabelle) | unter 1 min | `kern_mu-ausgabe.txt`, `profile_dim-ausgabe.txt` |
| 4 | `omega_cpsat.py` (eigene Ω-Zählung, Aufzählung mit CP-SAT) | 18 s | `omega_cpsat-ausgabe.txt` |

Reproduktion: `python3 kern_mu.py`; `python3 profile_dim.py` (liest `../chatgpt-f2-kubik-m12-15.md`). Für `omega_cpsat.py`: zuerst `run.sh` in einer Kopie von `chatgpt-m15-frobenius-koszul/` ausführen, dann in dieser Kopie `python3 <Pfad>/omega_cpsat.py` aufrufen.
