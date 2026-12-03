Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu gemini-17 (Charakteristik 2, m = 9, Fall A: Zweig (V1), Rang neun)

Gegenstand: `gemini-17-char2-m9-rang-neun.md` (Gemini-App, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026. Die Python-Ausschnitte sind nicht wiederholt.

**Ergebnis der Lesung:**
- **Schritt 1** bestätigt Astras Schluss (`erkundung/astra-lage-4/schluss.md`, PR 423): W_P ∩ W_even = 0, T invertierbar, rk M = 9 im Zweig (V1).
- **Teilschritt 2a** ist sauber.
- **Schritt 2 bzw. 2b** wurden abgebrochen.
- Der Zweig (V1) mit rk M = 9 bleibt offen.

## Nachgerechnet

- **Schritt 1, Glied 3.** Gemini merkt an, dass neben M(w*)_ω = 0 auch N(w*)_ω = 0 gebraucht wird. Astra benutzt das: In `schluss.md` steht, dass alle drei Graphzeilen verschwinden, weil T und S₀ den Block erhalten. Geminis Gegenprobe (nur M = 0 ist mit rk Sym³ = 10 verträglich) zeigt, dass diese Stelle tragend ist.
- **Teilschritt 2a.**
  - im M = Λ·span{m(a)·n_i²} und im L = Λ·V9 mit V9 = span{n_k²n_j}; also rk M = 9 genau dann, wenn E(m, i) = Σ κ_ω m(a(ω)) n_i(ω)² = 0 für alle 18 Paare.
  - Die eine universelle Relation E(1, 0) + E(X², 1) + E(Y², 2) = 0 kommt aus dem Quadrat von nᵀa = 0. Sie entspricht der Relation R auf H.
  - Den Nachweis, dass es keine weitere universelle Relation gibt (17 unabhängige Bedingungen), nur gelesen.

## Hinweise

- **Der Vorschlag des Chats trägt nicht weit.** Der Chat hatte vorgeschlagen, rk M = 9 als reine Ω-Bedingung zu behandeln. Nach dem abgebrochenen Teilschritt 2b stehen etwa 40 Ω-Parameter (a₁, a₂, c₁, c₂ je Stelle) nur 17 Bedingungen gegenüber, bei einem Überschuss von etwa 33 Freiheitsgraden nach Symmetrien. Ein Ausschluss allein aus Ω-Daten ist daher nicht zu erwarten; die Y-Seite (Faserblöcke, (D), |Y_P| = 2d_P, T invertierbar) muss mitspielen.
- **Teilbefunde aus 2b, nur als Denkzusammenfassung belegt.** Bei der Normierung n₀ = 1 gelten die drei m = 1-Bedingungen automatisch. Das lineare System aus elf Gleichungen in zehn Unbekannten war in Zufallsläufen nicht lösbar. Bei Fano-artigen Konfigurationen hat κ Nullstellen.
- **Zum Zustand der Gemini-App.** Sie bricht bei diesem Strang wiederholt ab. Für die Fortsetzung eignen sich besser Werkzeuge mit Repo-Zugriff und längeren Rechenläufen (Codex oder Antigravity).
