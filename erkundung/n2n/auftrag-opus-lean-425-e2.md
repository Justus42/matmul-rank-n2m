Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für ⟨4,2,5⟩, Etappe E2 (Satz C für 5-6b)

**Start erst, wenn Etappe E3 auf `main` liegt** (`erkundung/n2n/lean/paket-425/bericht-e3.md`); sie liefert die Neuwahl des Basispunkts. Fehlt sie, melde das und hör auf.

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/lean/paket-425/bericht-e1.md` (vor allem §1: die Hypothesen `SatzA425`, `SatzC425` und was ihre Beweise leisten müssen), `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` (§§1, 2, 3, 4) und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §7.3 (C1–C6) mit der Gegenlesung `erkundung/n2n/chatgpt-gegenlesung-q1-425.md` §5. Dazu `bericht-e3.md` und die Lean-Dateien unter `erkundung/n2n/lean/paket-425/` und `paket-n4/`.

**Ziel:** die Hypothese `SatzC425` aus `E425End.lean` beweisen (mindestens in der generischen Form, die der Endsatz braucht): dim D = 1, ρ = 3, l = 6, h = 9 bei Länge 31 führt zum Widerspruch. Den Weg der Fassung (C1–C6: (DK), (QS), voller Multiplikatorraum, Neuwahl des Basispunkts, Koszul-Differential, Minoren-Syzygie, Yangs Budget) darfst du abkürzen, wenn Lean es einfacher erlaubt. Setze das Ergebnis, wenn möglich, in den Endsatz ein, sodass `n425_rank_ge` nur noch `SatzA425` als Hypothese hat.

**Regeln:** Lean-Dateien in `erkundung/n2n/lean/paket-425/`, Bauliste `erkundung/n2n/lean/paket-425-module.txt` ergänzen (nur eigene Zeilen), Bau über `.github/workflows/erkundung-n2n.yml` (unverändert lassen). Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert. Vor dem Push `main` einmischen; bei Namenskonflikten mit anderen Etappen umbenennen statt doppeln.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-425/bericht-e2.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu Lean-Dateien und Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
