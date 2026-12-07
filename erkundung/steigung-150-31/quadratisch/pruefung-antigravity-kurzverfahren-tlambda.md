Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Antigravity zu kurzen Verfahren mit t_λ > 0 und zum reinen d-Stratum

Gegenstand: `antigravity-kurzverfahren-tlambda.md` mit den Skripten `antigravity-kurzverfahren-kompakt.py` und `antigravity-kurzverfahren-flips.py` (Antigravity, Gemini 4 Neon, PR #622, Auftrag `../auftrag-antigravity-kurzverfahren-tlambda.md`).

**übernommen (Quelle)** — Antigravity meldet:
- **490 voll geprüfte Verfahren** über Q(z) und sechs endlichen Körpern, dazu 1008 gescreente Flip-Zustände. Keine Verletzung von (9), (9′), 4t_λ ≤ d_Ω im reinen d-Stratum, der Koszul-Identitäten (k₂ = 0 überall) und der Kontrollzeilen.
- **Verdichtung bei t_λ ≥ 1:** Der Abstand S₉ = (4d_Y + d + 3g) − 4t_λ sinkt von 256 auf 26. Bestes Verfahren: m = 4, r = 29, g = 8, d_Ω = 6, d_Y = 0, t_λ = 1, Quotient 4t_λ/(4d_Y + d + 3g) = 13,3 %, geprüft auch über Q(z). Werkzeuge: apolare Kegelschnitte auf den Blöcken B und C, ein ganzzahliger Drei-Schritt-Flip, der d_Y je Schulbuchspalte um eins senkt (S₉ −3 je Spalte).
- **Alle Verfahren mit t_λ ≥ 1 liegen über 19m/3** (bestes r/m = 7,20). Unterhalb fehlt ein Konstruktionsprinzip.
- **Reines d-Stratum (g = d_Y = 0) mit H_λ ≠ 0:** bei ungerader Charakteristik kein Treffer; in Charakteristik 2 186 Verfahren (166 spaltengekoppelt), alle mit t_λ = 0. Darunter Fables kleinster Testfall d = d_Ω = 1, g = d_Y = 0, etwa m = 6, r = 31 mit n = 0 und dim H_λ = 1.
- **Zwei Hindernisse bei ungerader Charakteristik:** eine Dimensionsschranke 3n ≤ ρ_J = 6m − r + g und ein Split-Vererbungslemma (nichtproportionale α- und β-Splits erzeugen aus H_λ = 0 nie H_λ ≠ 0).

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- **Skripte:** Beide Skripte habe ich in einem eigenen Ordner mit `python3 -I -B` ausgeführt, zusammen mit den drei `antigravity-empirie-*.py`. Laufzeit 30 s bzw. 39 s. Die Ausgaben sind zeilengleich mit den Rohausgaben in §6 (75 bzw. 95 Zeilen), abgesehen von den Zeitangaben. Beide melden „Violations: (9)=0, (9')=0, Koszul=0, Controls=0“.
- **ρ_J:** Aus (1) der Restprofile, dim S = r − 3m − g, folgt ρ_J = 6m − r + g, wie angegeben.

**hergeleitet (Prosa)** — Einwände:
1. **Die Dimensionsschranke ist zu knapp formuliert.** Aus h* = ρ_J − 3n + s ≥ 0 folgt nur 3n − s ≤ ρ_J, nicht 3n ≤ ρ_J. Der Schluss „ρ_J ≤ 2 ⇒ n = 0“ hält trotzdem: Bei s = 0 ist er direkt. Bei s > 0 gilt v ≥ 2, also 3n − s = 2n + v ≥ 2s + 6 > 2.
2. **Die Dimensionsschranke betrifft n = dim H, nicht dim H_λ.** Sie erklärt das Fehlen von H_λ ≠ 0 bei ungerader Charakteristik nicht. Antigravitys eigenes Profil #6 hat n = 0 und dim H_λ = 1. Als Erklärung bleibt nur das Split-Vererbungslemma, und das deckt nur Splits ab, keine Flips mit Reduktion.
3. **Die Null bei ungerader Charakteristik ist schwacher Beleg.** In allen vierzehn Wanderungen über F₃ und F₅ blieb die Länge auf dem Startwert (`min_r` = `init` in der Rohausgabe). Die Suche hat die Umgebung von HK- und Strassen-Summen also kaum verlassen.
4. **Für (9) selbst ist der entscheidende Bereich weiter ungetestet.** Bei 2 ≠ 0 gibt es kein Verfahren mit t_λ ≥ 1 unter 19m/3 und keines mit H_λ ≠ 0 im reinen d-Stratum. Die Treffer im reinen d-Stratum liegen alle in Charakteristik 2, wo (9) nicht gebraucht wird.

**hergeleitet (Prosa)** — Was trotzdem neu ist:
- **Der Abstand S₉ lässt sich bei t_λ ≥ 1 um eine Größenordnung drücken.** Der Quotient bleibt aber bei etwa 13 %, weit unter der Grenze von 100 %, ab der (9) verletzt wäre.
- **Charakteristik 2:** Fables kleinster Testfall ist dort mit H_λ ≠ 0 echt realisiert. Ein Beweisansatz „d = d_Ω = 1, g = d_Y = 0 ⇒ H_λ = 0“ kann deshalb nicht charakteristikfrei sein; er müsste 2 ≠ 0 benutzen. Für t_λ = 0 ist das kein Gegenbeispiel.
- Der Drei-Schritt-Flip, der d_Y auf null setzt, ist ein Werkzeug für künftige Suchen.

**offen** — Nicht nachgeprüft: das Split-Vererbungslemma im Einzelnen (hängt an der Definition von J_z), die Strukturformel in §2.1, die Apolaritätsrechnungen und die Kopplungsprüfung `column_components`. Gegenlesung des Lemmas durch ein anderes Modell steht aus. Die Ergebnisse gehören in die Wegekarte (`erkundung/auftrag-chatgpt-wegekarte-steigung-fuenf.md`) zum Weg über (9).
