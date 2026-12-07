Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPTs Wegekarte zur Steigung 5

Gegenstand: `chatgpt-wegekarte-steigung-fuenf.md` (ChatGPT, Auftrag `auftrag-chatgpt-wegekarte-steigung-fuenf.md`, Lesestand `main` bei `6e60df4`, SHA-256 der Datei beginnt mit `c658f6d67b5b7423`). Von Justus übergeben, unverändert abgelegt.

## Kernaussagen

**übernommen (Quelle)** — ChatGPT meldet:
1. **Z1, Z2 und Z3 sind äquivalent** (§4.2). R_K(m) ist subadditiv in m. Ein einziges Verfahren mit r_k < 5k drückt die Steigung für alle m unter 5. Damit ist „Steigung 5“ dasselbe wie R_K(⟨3,2,m⟩) = 5m für alle m ≥ 3, also die Hopcroft–Kerr-Vermutung für p = 3.
2. **Defizit-Brücke** (§4.3): D = n − g − d − e = 3(5m − r) = 3(ℓ − m − Δ_A). Jedes Ziel ist eine Schranke an D: 39/8 ⇔ D ≤ x, Steigung 5 ⇔ D ≤ 0.
3. **Grenzen** (§2, Tabelle):
   - Art (a), echte Barrieren: Grenzrang-Decke 14/3 über ℂ, Abflachungen höchstens 3, Koszul-Abflachungen auf dem ersten Faktor höchstens 4, Split-Abflachung als bloße Rangsumme höchstens 3. Dazu die widerlegten Teilaussagen: dim W₀ ≥ 2ℓ, η ≤ d (V-M3), t_λ ≤ cτ mit c < 1 (V-R9).
   - Art (b), Grenzen der heutigen linearen Programme: 591/122 und 606/125; mit (9) 39/8 bzw. 165/34.
   - Art (c), fehlender Fortschritt ohne bekannte Grenze: exakte Substitution mit neuer Kopplung, die Blockroute mit Gram-Korrektur, die Koszul-Kette und die Strukturinduktion.
4. **Wichtig für (9)** (§3.5, §6.1): Gesucht ist kein Faktor < 1 vor d_Y, wie der Deep-Research-Bericht nahelegt, sondern ein Verlust relativ zu d_Ω. Im reinen d-Stratum ist d_Y = 0, und es braucht t_λ ≤ d_Ω/4.
5. **k₂ = 0 nachgerechnet** (§1.4): Dann gilt L = n + 5v − 3(s − i) − h₂. Eingesetzt in die quadratische Abrechnung ergibt das eine neue Zeile 25x + 2δ_T ≥ 6m + 9v + 5g + 48e + 17h* + 4ν + 6(s − i) + 2h₂ (§6.2). Im homogenen LP bringt sie allein nichts, weil i = s und h₂ = 0 zulässig bleiben.
6. **Blockroute quantitativ** (§6.3): Eine Kappe ℓ ≤ m + cΔ_A ergibt über Δ_A ≤ 4x die Steigungen 4,85 / 39/8 / 4,9 / 5 bei c = 23/20 / 13/12 / 21/20 / 1. Ein notwendiger Ergänzungstest mit der augmentierten Gram-Matrix ist angegeben.
7. **Rangfolge für Steigung 5:** zuerst Substitution mit tieferer Ketten- und Fehlerkopplung, dann die Blockroute, dann (9), dann die Strukturinduktion. Für den nächsten Arbeitszyklus: Stufe 14 sichern, 39/8 bei 2 ≠ 0 als messbares Ziel, Blockstrang mit Ergänzungstest, k₂ = 0 einbauen, m = 9 bis 11 nach Übertragbarkeit priorisieren.

## Nachrechnung durch den Chat

**hergeleitet (Prosa)** — Nachgerechnet:
- **Äquivalenz Z1–Z3:** Die Subadditivität gilt, weil zwei Verfahren für die Spaltengruppen dieselbe A-Matrix benutzen dürfen. Aus r_k = 5k − a folgt limsup R/m ≤ 5 − a/k. Umgekehrt erzwingt Z2 auf einer unbeschränkten Teilfolge R(k) ≥ 5k für alle k ≥ 3. Das stimmt.
- **D:** Aus 5n = 3m − 3x + 5g + 5d + 5e folgt D = 3(m − x)/5. Mit x = 5r − 24m wird m − x = 5(5m − r), also D = 3(5m − r). Mit r + ℓ = 6m + Δ_A folgt D = 3(ℓ − m − Δ_A). Die Äquivalenz 39/8 ⇔ D ≤ x stimmt.
- **k₂ = 0:** Aus L = 6n − 8s + 3i + k₂ − h₂ folgt mit v = n − s die angegebene Form.
- **Blockkappen-Tabelle:** Aus 5m − r = (m − x)/5 ≤ 4(c − 1)x folgt r/m ≥ (5 + 96(c − 1))/(1 + 20(c − 1)). Alle vier Zeilen sind exakt nachgerechnet. Die Abschätzung Δ_A ≤ 4x setzt ℓ₀ ≥ 0 und q ≤ g + d voraus; beides steht in der Grenzanalyse.
- **Grenzrang:** Die Rechnung deckt sich mit `literatur/gemini-deep-research-barrieren-notiz.md`. ChatGPT ergänzt richtig: Die Decke gilt über ℂ, also für jede Methode, die über allen Körpern gilt. Für Charakteristik 2 allein folgt sie nicht ohne die Originaldegenerationen.

**hergeleitet (Prosa)** — Einordnung:
- **Der wichtigste neue Punkt ist 1.** Ein „schwächeres“ asymptotisches Ziel als die volle Gleichheit R = 5m gibt es nicht. Steigung 5 ist die Hopcroft–Kerr-Vermutung für 3×2 mal 2×m, ein seit 1971 offenes Problem. Kleinere Ziele sind nur Steigungen unter 5 (39/8, 4,9), feste Zuschläge auf Yang oder endlich viele exakte Werte. Künftige Aufträge sollten das so formulieren.
- **Punkt 2 ist eine nützliche gemeinsame Sprache.** Substitution, Blockzählung und Fernziel messen dieselbe Größe D.
- **Punkt 4 korrigiert den Deep-Research-Bericht an der entscheidenden Stelle.** Die Lesenotiz zu Antigravitys Kurzverfahren und die Grenzanalyse sehen es genauso.

**hergeleitet (Prosa)** — Kleinigkeiten:
- B-039 ist seit dem Merge von `stufe13` (PR #629, `adff120`) auf `main`; ChatGPT las vorher.
- Die gemeldete Unstimmigkeit in der Registrierungsangabe zu B-037 hat der Chat nicht verfolgt.
- ChatGPT legt offen, dass es mehrere Quellen nur in Teilen gelesen hat (Anhang A).

**offen** — Nicht nachgerechnet:
- die Verbesserung von Q21 in §6.2 im Einzelnen;
- die Primalpunkte in §2.1 über die Gleichheitszeilen hinaus;
- der Ergänzungstest in §6.3.

Die Rangfolge ist eine Forschungsentscheidung von ChatGPT, kein Befund.
