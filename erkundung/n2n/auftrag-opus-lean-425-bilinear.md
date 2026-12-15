Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für die bilineare Schranke (⟨4,2,5⟩, Etappe E6)

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` §§1.5, 2.3 und 4 und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §6.

**Ziel:** Über einem algebraisch abgeschlossenen Körper k: Ist β : k^p × k^q → k^N bilinear mit N ≤ p + q − 2, dann gibt es u ≠ 0 und w ≠ 0 mit β(u, w) = 0. Gebraucht für die Formate 3 × 4 → 5 und 4 × 4 → 6 in Satz Z. Die Bestandsaufnahme skizziert einen Weg über den Ring des Segre-Kegels, eine explizite Primidealkette, den Höhensatz und Jacobson. Das ist ein Vorschlag; wähle den Weg, der in Mathlib am gepinnten Stand trägt. Reicht es nur für die beiden Formate, ist das auch ein Ergebnis.

Dies ist das größte Risiko des Plans für ⟨4,2,5⟩. Ein sauber beschriebenes Scheitern (welche Mathlib-API fehlt, wo genau) ist ein brauchbares Ergebnis.

**Regeln:** Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Bau über `.github/workflows/erkundung-n2n.yml` mit der Bauliste des Pakets; den Workflow nur so weit ändern, wie eine neue Bauliste es verlangt. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Lean-Dateien im Paket `erkundung/n2n/lean/paket-425/` (lege es an, falls es noch nicht existiert; sonst eigene Datei dort und Bauliste ergänzen), Bericht `erkundung/n2n/lean/paket-425/bericht-bilinear.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
