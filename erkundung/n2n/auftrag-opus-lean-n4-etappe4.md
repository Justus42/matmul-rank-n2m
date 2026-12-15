Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für Yang + 1 bei ⟨4,2,m⟩, Etappe 4 (m ≥ 10)

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann die Berichte `erkundung/n2n/lean/paket-n4/bericht-etappe-1.md` (§1.4), `bericht-etappe-2.md` (§8) und `bericht-etappe-3.md`, die Lean-Dateien unter `erkundung/n2n/lean/paket-n4/` und als Vorlage `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` §§2–4 mit der Gegenlesung `erkundung/n2n/gegenlesung-n4-alle-m.md`.

**Ziel:** der Zweig m ≥ 10: Lemma 1 ((SSk), (SSj)), δ = 0 über die Richtungsvariation (drei maximalrangige Richtungen, die mit x₀ eine Basis bilden), δ = 1 über (Line), (Sat), den Basiswechsel x₃ ↦ x₂ + λx₃ und (Inv); Endsatz: keine Zerlegung der Länge 6m + 1 für m ≥ 10, also R ≥ 6m + 2. Den Zuschnitt wählst du.

**Regeln:** Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Bau über `.github/workflows/erkundung-n2n.yml` mit der Bauliste des Pakets; den Workflow nur so weit ändern, wie eine neue Bauliste es verlangt. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-n4/bericht-etappe-4.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu die Lean-Dateien und die Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
