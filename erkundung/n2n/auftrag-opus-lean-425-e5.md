Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für ⟨4,2,5⟩, Etappe E5 (Satz Z, algebraischer Teil)

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/lean/paket-425/bericht-e1.md` (vor allem §1: die Hypothesen `SatzA425`, `SatzC425` und was ihre Beweise leisten müssen), `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` (§§1, 2, 3, 4) und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §6 (Satz Z, Z1–Z6, Hilfslemmata). Dazu `erkundung/n2n/lean/paket-425/Bilinear425.lean` mit `bericht-bilinear.md` (die bilineare Schranke über algebraisch abgeschlossenem Körper liegt fertig vor).

**Ziel:** Satz Z in der Fassung, die Satz A braucht: Spurlemma, Z1–Z6 über F, der Übergang zum algebraischen Abschluss für die bilineare Schranke und der Abstieg der Nullteiler (Bestandsaufnahme §§1.5, 2.1, 2.3). Die bilineare Schranke selbst benutzt du aus `Bilinear425.lean`. Formuliere die Schlussaussage so, dass Etappe E4 (Satz A) sie direkt einsetzen kann, und beschreibe sie im Bericht genau.

**Regeln:** Lean-Dateien in `erkundung/n2n/lean/paket-425/`, Bauliste `erkundung/n2n/lean/paket-425-module.txt` ergänzen (nur eigene Zeilen), Bau über `.github/workflows/erkundung-n2n.yml` (unverändert lassen). Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert. Vor dem Push `main` einmischen; bei Namenskonflikten mit anderen Etappen umbenennen statt doppeln.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-425/bericht-e5.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu Lean-Dateien und Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
