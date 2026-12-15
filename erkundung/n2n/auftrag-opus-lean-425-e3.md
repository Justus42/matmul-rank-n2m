Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für ⟨4,2,5⟩, Etappe E3 (Umnormierung und Transporter)

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/lean/paket-425/bericht-e1.md` (vor allem §1: die Hypothesen `SatzA425`, `SatzC425` und was ihre Beweise leisten müssen), `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` (§§1, 2, 3, 4) und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §§2 und 7 (L1, C2, Transporter (T)). Dazu die Lean-Dateien unter `erkundung/n2n/lean/paket-425/` und `paket-n4/` soweit nötig.

**Ziel:** die Werkzeuge, die Satz A und Satz C gemeinsam brauchen: der Basiswechsel mit beweglichem x₀ (die Pakete halten x₀ = e₀ fest) samt Übertragung der Größen s, ρ, l, h; der Transporter (T); die A1-Struktur auf der offenen Menge und die Generizität als Nichtverschwinden von Polynomen (R3, Bestandsaufnahme §3). Baue die Schnittstelle so, dass Satz C (Neuwahl des Basispunkts außerhalb X′, C2) und Satz A (generischer Basispunkt, L1) sie direkt benutzen können, und beschreibe sie im Bericht genau. Satz A und Satz C selbst gehören nicht zu diesem Auftrag.

**Regeln:** Lean-Dateien in `erkundung/n2n/lean/paket-425/`, Bauliste `erkundung/n2n/lean/paket-425-module.txt` ergänzen (nur eigene Zeilen), Bau über `.github/workflows/erkundung-n2n.yml` (unverändert lassen). Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert. Vor dem Push `main` einmischen; bei Namenskonflikten mit anderen Etappen umbenennen statt doppeln.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-425/bericht-e3.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu Lean-Dateien und Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
