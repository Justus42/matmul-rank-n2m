Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zum Koeffizienten-Export (PR #1144, 14.12.2026)

Gelesen: `bericht.md` und die Zusammenfassung der Claude-Code-Sitzung (Opus).

**hergeleitet (Prosa):** Nachgerechnet mit eigenem Code, unabhängig von `pruefe.py`:
- alle acht YAML-Zeugen unter `leaps-yaml/` mit `begleitchat-gegenpruefung-leaps.py`, in der Konvention von Leaps, wie sie ChatGPT aus deren `MatMulRank.lean` abgeleitet hat (Σ u(i,j) v(j′,k) w(k′,i′) = δ). Alle Brent-Gleichungen erfüllt, Zeilenzahl gleich dem Wert;
- die Bausteine über GF(2) (m = 16 mit 79, m = 17 mit 84) und GF(3) (m = 25 mit 123) modulo p in der JSON-Konvention. Alle erfüllt.
- `pruefe.py` (25 Dateien) und `baue.py` (108 Zusammensetzungen) laufen durch, alles in Ordnung.

**übernommen (fmm.univ-lille.fr, Abruf 14.12.2026):** Die Einzelseiten von Lille führen ⟨2×3×13⟩ mit 65 und ⟨2×3×16⟩ mit 80. Unsere Zerlegungen haben 64 bzw. 79 Summanden.

**offen:** Leaps' eigener Prüfer ist nicht gelaufen. Die Bausteine über F₂(t) und die Zerlegungen für Körper mit GF(3) oder GF(4) ohne ℤ[1/2] haben kein Leaps-Format (Leaps ist über ℂ definiert; dort genügen die ℤ[1/2]-Zeugen). Gemeldet ist nichts; das entscheidet Justus nach der Palomar-Registrierung.
