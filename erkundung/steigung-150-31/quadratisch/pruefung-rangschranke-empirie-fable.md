Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Rangschranke (9) – Empirie durch Antigravity und Herleitungsversuch durch Fable

Gegenstand:
- `antigravity-empirie-rangschranke.md` mit drei Skripten (Antigravity, Auftrag `auftrag-antigravity-empirie-rangschranke.md`, PR #610);
- `fable-rangschranke.md` und `versuche/V-R9-relativer-rangverlust.md` (Fable in Claude Code, Auftrag `auftrag-fable-rangschranke.md`, PR #611).

## Antigravity

**übernommen (Quelle)** — Antigravity hat 163 voll Brent-geprüfte Verfahren untersucht, 122 bei 2 ≠ 0 und 41 in Charakteristik 2. Befunde:

1. **Keine Verletzung:** weder bei (9) noch bei (9′) noch bei t_λ ≤ d_Ω/4 im reinen d-Stratum, auch nicht bei den Kontrollzeilen und den beiden Koszul-Identitäten der Grenzanalyse.
2. **t_λ > 0 ist selten:** Nur 18 Verfahren haben t_λ > 0. Alle sind stark redundant (r ≈ 10m). Überall ist p = t_W = 0.
3. **Längenschranke (§2.2):** Aus dim S ≤ 3m − dim H_λ folgt g ≥ r − 6m + dim H_λ. Daraus folgt (9) automatisch für r ≥ 19m/3.
4. **k₂ ≡ 0 (§3.2):** Charakteristikfrei gilt k₂ = 0. Die zweite Koszul-Identität verschärft sich damit zu L = 6n − 8s + 3i − h₂.
5. **HK in Charakteristik 2:** Dieselben HK-Formen lösen Brent auch in Charakteristik 2. Das Defektprofil verschiebt sich dort von h* = 3 nach (n, v, e, L) = (1, 1, 1, 6), bei unverändertem x = 3.

**hergeleitet (Prosa)** — Nachlauf durch den Chat:
- **Skripte:** Beide Hauptskripte habe ich hier ausgeführt. `antigravity-empirie-testlauf.py` (108 Verfahren) und `antigravity-empirie-suche-rangschranke.py` (55 Verfahren) liefern zeilengleich die abgedruckte Ausgabe, abgesehen von Zeitangaben.
- **Rechnung zu k₂ ≡ 0:** Ich habe sie Zeile für Zeile nachgerechnet und sie trägt. Aus den sechs Koeffizientengleichungen folgen c₀₁,₀ = a₂g₀ und c₀₂,₀ = −a₁g₀. Danach liegen g₀, g₁ und g₂ in I und u in W. Die angegebene Zerlegung reproduziert alle neun Koeffizienten. Ein Faktor 2 tritt nicht auf. Offen bleibt, ob der „sichtbare“ Kern genau so definiert ist wie k₂ in der Grenzanalyse §5.2. Danach sieht es aus, nachgelesen habe ich es nicht.
- **Längenschranke:** Die Rechnung habe ich nachvollzogen. Die Eingänge dim(J + a_λJ) = 2m − dim H_λ und t_λ ≤ dim H_λ habe ich nicht nachgeprüft.
- **Einordnung:** Die Längenschranke heißt zugleich, dass alle 18 Verfahren mit t_λ > 0 im Bereich liegen, in dem (9) ohnehin gilt. Die Empirie stützt (9) dort nicht, wo es darauf ankommt (r < 19m/3). Antigravity sagt das selbst.

## Fable

**übernommen (Quelle)** — Fable urteilt: **Teil A nicht erreicht.** Weder (9) noch eine schwächere lineare Form über 606/125 ließ sich herleiten. Erreicht hat Fable Folgendes:
- **Umformulierung:** t_λ und t_all als Ränge einer zweiten Fundamentalform. Im reinen d-Stratum ist t_λ der Rang einer Komposition H_λ → S/J → V_d → W_d.
- **Erster Test** (d = d_Ω = 1, g = d_Y = 0): Normalform mit zwei Linearformen φ und ψ. Offen bleibt die Proportionalitätsaussage zwischen beiden.
- **LP-Landkarte:**
  - Jedes c < 1 in t_λ − d_Y ≤ c·d + β·g liegt bei 2 ≠ 0 über 606/125.
  - Für 39/8 braucht es β = 3/4; mit β = 1 endet es bei 243/50.
  - t_λ ≤ c·τ scheidet aus, weil das Beispiel für m = 15 die Werte t_λ = τ = 1 hat.
- **Charakteristik 2:**
  - (9) und Fables Teilschritte sind mit Hasse-Ableitungen charakteristikfrei.
  - (9) allein gibt 165/34.
  - Mit (9) ist die Fehlerkopplung σ ≤ ε − ν mehr wert als δ_T = 0 (258/53 gegen 996/205).
- **Stichprobe:** In 18 000 Zuständen aus Flip-Wanderungen für m = 3 ist überall H_λ = 0.

**hergeleitet (Prosa)** — Nachlauf durch den Chat:
- **LP-Läufe:** `lp_runs.py` und `lp_runs_b.py` liefern zeichengleich die abgedruckte Ausgabe, mit dem LP-Modul aus Grenzanalyse Anhang A (Zeilen 411–556 auf `main`). Das schließt die Referenzwerte 606/125, 591/122, 39/8 und 165/34 ein.
- **Gegenprobe und Flip-Wanderungen:** `block1.py` (Gegenprobe) gibt dieselbe Ausgabe bis auf die Laufzeit. `flips.py` mit den angegebenen Argumenten gibt dieselbe Ausgabe ohne jede Abweichung.
- **Querbezug:** Fables Wert t_λ = τ = 1 am Beispiel für m = 15 stimmt mit Antigravitys Zeile `Active(3,2,15)` überein (q = 1, tL = 1).

**offen** — Nicht nachgeprüft habe ich §2.1 bis §2.5, darunter die Wohldefiniertheit von T_i und C, das Vorzeichen in (P1) und die Symmetrie in §2.4. Ebenso offen ist die Identität in §5.3 und ihr Abgleich mit L4 aus `astra-rangschranke/`.

## Zusammen

**hergeleitet (Prosa)** — Beide Berichte zeigen in dieselbe Richtung: (9) ist weder hergeleitet noch an einem Verfahren getestet, bei dem es etwas aussagt. Ein echtes Verfahren mit H_λ ≠ 0 unterhalb von 19m/3 kennt keiner der beiden. Neu und unabhängig brauchbar sind k₂ ≡ 0, die Längenschranke und die LP-Landkarte. Eine Gegenlesung durch eine andere Modellfamilie steht für alle drei Texte aus, für Fables §2 durch eine andere als Claude.
