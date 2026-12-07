Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Antigravitys Ergänzungstest der Blockroute

Gegenstand: `antigravity-ergaenzung.md` mit den Skripten im selben Ordner (Antigravity, Gemini 4 Neon, PR #646, Auftrag `../auftrag-antigravity-ergaenzung.md`, SHA-256 des Berichts beginnt mit `34b3aef7e7dae2b2`).

**übernommen (Quelle)** — Antigravity meldet:
- **Der lineare Ergänzungstest der Wegekarte (§6.3) schließt bei Δ_A = 1 nichts aus.** Es gibt Kernsysteme mit ℓ = m + 2 und nur Rang-2-Matrizen B_u (rk1B = 0), bei denen beide zulässigen Spanne die volle Sollzahl 6m + Δ_A − 2ℓ = 4m − 3 erreichen.
  - Belegt bei m = 4 über F₅ (vollständig über P²(F₅) und P¹(F₅)) und über F₁₀₀₀₇.
  - Durch direkte Summe mit exakten HK-Kernen für m = 4 und jedes m ≥ 7 über F_p mit p ≥ 5 (Satz 4.6).
  - Bei m = 5 und 6 ebenfalls (Spaltenspann).
- **Brent-Prüfung:** Keiner der fünf Vollrang-Zeugen ist ein Verfahren. Etwa die Hälfte der (1,1)-Kreuzblöcke ist ungleich null, und die Spurbedingung ist verletzt.
- **Kleine Körper:** Über F₂ bleibt der Spaltenspann bei höchstens 4m − 6, über F₃ bei höchstens 4m − 4. Bei m = 5 über F₂ sind alle 354 240 Defekt-eins-Kerne enumeriert, der Spann ist höchstens 14 < 17.
- **Δ_A = 0, ℓ = m + 1:** In keiner Suche (m = 6, 7, 8 über F₂, F₃, F₁₀₀₀₇, vollständige m = 7-Erweiterung der 30 Kerne mit dim W₀ = 11) fand sich überhaupt ein Kernsystem.
- **Struktursätze für allgemeines m, über jedem Körper:**
  - 4.1: Die C_t sind linear unabhängig, wenn Δ_A ≤ 1.
  - 4.2: Bei Δ_A = 0 ist der Test genau dim R₀(S) < 3m − ℓ.
  - 4.3: gemeinsamer Preis 1, wenn keine zulässige Spalte mit q ≠ 0 existiert.
  - 4.4: Bei Δ_A = 1 gibt es höchstens zwei Blöcke mit Rang-1-B_u. Sind es zwei mit demselben Anker, ist keine Ergänzung möglich (Spur 2 ≠ 1).
  - 4.5: Verbot doppelter (P, Q)-Anker.
- **Diagnose (§4.7):** Der Test fordert die beiden Spanne einzeln. Er verlangt weder eine biorthogonale Auswahl von Spalten und Dualzeilen noch die globale Spur und die Syzygien.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- **Skripte:** `positivkontrollen.py` und `suche_delta1.py` habe ich in Claude Science in einem eigenen Ordner neu ausgeführt (mit `-I -B`, `verfahren/` von `main` beigelegt). Die Ausgaben sind zeilengleich mit den beiliegenden Rohausgaben (36 bzw. 38 Zeilen, null Abweichungen, Laufzeit 2 s bzw. 25 s).
- **Satz 4.1 und Satz 4.4 Teil 1 und 2** habe ich nachgelesen. Sie sind schlüssig: Multiplikation der Blockgleichungen mit B_u von links und A_u von rechts bzw. mit dem Linkskern w_u.
- **`defekt_eins_m5_f2.py` und `suche_delta0.py`** habe ich nicht ausgeführt (je über 5 Minuten).

**hergeleitet (Prosa)** — Ein Punkt, der den Befund schärfer macht, als der Bericht ihn fasst:
- Bei m = 4, 7 und 8 ist der exakte Rang über jedem Körper bekannt: R = 20 (Yang mit HK), 35 (B-035) und 40 (B-038).
- Ein Verfahren mit ℓ = m + 2 bei Δ_A = 1 hätte r = 6m + Δ_A − ℓ = 5m − 1 und widerspräche diesen Werten. Antigravitys Vollrang-Zeugen bei m = 4, 7, 8 lassen sich also sicher nicht ergänzen, ganz ohne Brent-Prüfung.
- Der lineare Ergänzungstest besteht trotzdem. Damit ist er als alleiniges Kriterium widerlegt, nach der Wegekarte eine Grenze der Art (a) für dieses Werkzeug. Das betrifft nur den Test, nicht das Ziel ℓ ≤ m + Δ_A.
- Antigravitys Brent-„Nein“ prüft nur die jeweils gewählte Basis. Für sich zeigt es nicht, dass keine andere biorthogonale Auswahl existiert. Das folgt aber aus den bekannten Rängen: bei m = 4, 7, 8 wie eben, bei m = 5 und 6 aus Yangs Schranke ⌈(24m + 2)/5⌉, die dort 25 = 5m und 30 = 5m ergibt. Alle Zeugen des Berichts sind damit sicher nicht ergänzbar.

**hergeleitet (Prosa)** — Folgerung für die Blockroute:
- Ein brauchbarer Test muss die biorthogonale Auswahl selbst prüfen, also ein bilineares Gleichungssystem in den Rang-1-Spalten und Dualzeilen samt Spur und Syzygien, nicht nur zwei Dimensionen.
- Weil m = 4 die Antwort kennt (nicht ergänzbar), ist der m = 4-Zeuge über F₅ ein idealer Prüfstein: Ein neuer Test muss ihn ausschließen.
- Satz 4.4 ist ein echter charakteristikfreier Baustein (höchstens zwei Rang-1-Blöcke bei Δ_A = 1, Ausschluss bei gleichem Anker). Er sollte in jede Fortsetzung eingehen.
- Bei Δ_A = 0 fehlt weiter jedes Kernsystem mit ℓ = m + 1. Das stützt ℓ ≤ m dort, beweist es aber nicht.

**offen** — Nicht nachgeprüft: Satz 4.2 (Thom–Porteous-Teil), 4.3, 4.4 Teil 3, 4.5, 4.6 im Einzelnen und die Enumerationen bei F₂. Eine Gegenlesung lohnt nur für Satz 4.4, falls jemand darauf aufbaut.
