Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für ⟨4,2,5⟩, Etappe E4 (Satz A)

**Start erst, wenn Etappe E3 auf `main` liegt** (`bericht-e3.md`). Liegt Etappe E5 (`bericht-e5.md`, Satz Z) noch nicht vor, nimm Satz Z als benannte Hypothese und beschreibe sie so, dass E5 sie erfüllt.

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/lean/paket-425/bericht-e1.md` (vor allem §1: die Hypothesen `SatzA425`, `SatzC425` und was ihre Beweise leisten müssen), `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` (§§1, 2, 3, 4) und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §§6 und 7.1 (Satz Z, A1–A4, Linearitätslemma). Dazu `bericht-e3.md`, gegebenenfalls `bericht-e5.md`, die B2-Dateien `B425*.lean` (Minoren, Teilbarkeit, Geraden; Unterbau für das polynomiale Linearitätslemma, Bestandsaufnahme §2.2) und die Lean-Dateien unter `paket-n4/`.

**Ziel:** die Hypothese `SatzA425` aus `E425End.lean` beweisen (mindestens in der generischen Form): dim D = 0, ρ = 3 und (l, h) = (5, 8) oder (6, 9) bei Länge 31 führt zum Widerspruch. Setze das Ergebnis, wenn möglich, in den Endsatz ein.

**Regeln:** Lean-Dateien in `erkundung/n2n/lean/paket-425/`, Bauliste `erkundung/n2n/lean/paket-425-module.txt` ergänzen (nur eigene Zeilen), Bau über `.github/workflows/erkundung-n2n.yml` (unverändert lassen). Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert. Vor dem Push `main` einmischen; bei Namenskonflikten mit anderen Etappen umbenennen statt doppeln.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-425/bericht-e4.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu Lean-Dateien und Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
