Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Ergänzungstest der Blockroute

Modell: Gemini 4 Neon, Reasoning hoch. Bis zu sechs Rechenblöcke zu je höchstens 30 Minuten. Keine Fremdmodelle.

Ergebnisdatei `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` mit Skripten im selben Ordner, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Spaltet man die erste Linearform eines Verfahrens nach Matrixrang, gilt Σ_t rk α_t = r + ℓ = 6m + Δ_A. Dabei ist ℓ die Zahl der Rang-zwei-Formen und Δ_A der Abflachungsdefekt. Die Ungleichung

**ℓ ≤ m + Δ_A**

ist genau gleichwertig zu r ≥ 5m (Wegekarte `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.5, §4.3). Eine schwächere Kappe ℓ ≤ m + cΔ_A gäbe 39/8 bei c = 13/12 und 4,9 bei c = 21/20 (§6.3).

**übernommen (Quelle)** — Stand (`allgemein/antwort.md`):
- Die Forderung dim W₀ ≥ 2ℓ ist durch ein Gegenbeispiel bei m = ℓ = 6 über F₂ widerlegt; das Ziel ℓ ≤ m ist davon nicht berührt.
- Beim Defekt eins (Teil B) gibt es für m = 4 über F₂ Kerne, die die reduzierten Blockgleichungen erfüllen, sich aber nicht durch die nötigen Rang-eins-Spalten zu einem Verfahren ergänzen lassen.
- Die Wegekarte (§6.3) macht daraus einen allgemeinen notwendigen Test. Mit P = LR, Γ = RP⁻¹L und dem Komplement Π = UV vom Rang Δ_A sind (L; V) und (RP⁻¹ | U) zueinander invers. Für ein festes System von Rang-zwei-Kernen muss der Raum zulässiger augmentierter Rang-eins-Spalten mit dualen Zeilen mindestens 6m + Δ_A − 2ℓ Dimensionen haben.

## Ziel

1. **Rechnung:**
   - Bestimme für Δ_A = 0 und Δ_A = 1, für m = 4 bis 8 über F₂, F₃ und einem großen Primkörper die Dimension dieses zulässigen Spanns. Rechne für Rang-zwei-Kernsysteme mit ℓ = m + Δ_A + 1, also eins über der Zielgrenze.
   - Nimm dazu echte Kerne aus vollständigen oder zufälligen Suchen und als Positivkontrolle die Blocksysteme echter Hopcroft–Kerr-Verfahren (dort ℓ ≤ m + Δ_A).
   - Prüfe jede Verletzung der Bedingung mit den vollen Brent-Gleichungen.
2. **Muster:** Gib eine Formel oder Schranke für den Spann in Abhängigkeit von m, ℓ und Δ_A an, die die Zahlen trifft. Ziel ist eine obere Schranke, die bei ℓ > m + Δ_A echt unter 6m + Δ_A − 2ℓ fällt.
3. **Herleitung:** Versuche diese Schranke für allgemeines m zu begründen, zuerst bei Δ_A = 0 und dann bei Δ_A = 1. Die Wegekarte warnt: Eine Schranke, die die Korrektur Δ_A in jedem gemischten Block einzeln zählt, reicht asymptotisch nicht. Verlangt ist ein gemeinsamer Preis.
4. **Gegenbeispiel:** Ein vollständiges, Brent-geprüftes Verfahren mit ℓ > m + Δ_A wäre ein Verfahren mit r < 5m. Prüfe es dann in zwei Körpern und lege alle Daten offen.

**offen** — Bleibt eine Verletzung aus, ist das kein Beweis. Ein Ergebnis nur für feste kleine m ist ein Kleinfallresultat.

## Lies

- `CLAUDE.md`, `versuche/README.md`
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.5, §3.4, §4.3, §6.3
- `erkundung/abflachung-bloecke/antwort.md`
- `erkundung/abflachung-bloecke/allgemein/antwort.md` mit den Skripten im selben Ordner
- `erkundung/abflachung-bloecke/literatur/einordnung.md`
- `erkundung/radar/methodentransfer-antigravity.md` §2

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Tabelle der Spanndimensionen je (Körper, m, Δ_A, ℓ), mit Positivkontrollen.
- Skripte im Ordner, Rohausgaben im Bericht.
