Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für Satz B2 bei ⟨4,2,5⟩ nach der Lemma-Liste

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/opus-gegenlesung-425-b2-minoren.md` (vor allem §§1–5 und die Lemma-Liste in §7), `erkundung/dot-vorschlag-425-b2.md` und `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §7.2. Für Aufbau, Bau und Stil: `erkundung/n2n/lean/paket-n4-module.txt` (falls vorhanden, sonst die Bauliste des Pakets n4), die Berichte unter `erkundung/n2n/lean/paket-n4/` und `.github/workflows/erkundung-n2n.yml`.

**Ziel:** Satz B2 als in sich geschlossene algebraische Aussage in Lean, mit den Eingängen von außerhalb als Hypothesen: B1 (einschließlich δ = 1 und 𝔐(X) = kμ_D), die polynomiale Fassung der Generizität (R3) und die Struktur der Matrix aus Lemma 5 der Liste. Schlussaussagen wie in Lemma 12 und 13: Es gibt x_∞ ≠ 0, sodass alle 30er-Minoren auf x_∞^⊥ verschwinden und ein 29er-Minor dort nicht identisch verschwindet.

Den Zuschnitt wählst du. Die Lemma-Liste ist ein Vorschlag, keine Pflicht; weicht die Lean-Fassung ab, beschreibe es. Was Mathlib schon hat (Resultanten, ggT in `MvPolynomial`, Minoren), benutze; was fehlt, formuliere klein.

**Regeln:** Neues Paket `erkundung/n2n/lean/paket-425/` mit eigener Bauliste, gebaut über `.github/workflows/erkundung-n2n.yml`; den Workflow nur so weit ändern, dass er die neue Bauliste mitbaut. Jede `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter (die Palomar-Regel im Workflow `lean-project.yml` prüft jede `.lean`-Datei des Repos). Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. `main` unter `lean/` bleibt unverändert.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-425/bericht-etappe-1.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu Lean-Dateien, Bauliste und Workflow-Änderung. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
