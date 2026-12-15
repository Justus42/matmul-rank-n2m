Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für ⟨4,2,5⟩ ≥ 32, Etappe E1 (Gerüst)

**Start erst, wenn (Qmin) aus der n = 4-Etappe 5 auf `main` liegt** (`erkundung/n2n/lean/paket-n4/bericht-etappe-5.md`). Fehlt (Qmin) dort, melde das und hör auf, statt es ein zweites Mal zu bauen.

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` (§§1, 2.4, 4), `erkundung/n2n/chatgpt-gegenlesung-q1-425.md` (Q1 trägt; Fallabdeckung in §5), `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §§2–5 und 8, die Berichte und Lean-Dateien unter `erkundung/n2n/lean/paket-n4/` und, falls vorhanden, unter `erkundung/n2n/lean/paket-425/`.

**Ziel:** das Gerüst des Beweises von R_K(⟨4,2,5⟩) ≥ 32 über jedem Körper in Lean: Spezialisierung der Normalform auf m = 5 (Länge 31), Profilaufzählung, die Profile mit dim D ≥ 2 über `n4_kernel_bound`, (Qmin) aus dem Paket n4, Q1 für 5-4b = (3,5,8,1) und 5-7 = (4,6,9,0) mit dim D = 1, und der Endschluss mit „Satz A“ (Profile 5-4b und 5-6b mit D = 0) und „Satz C für 5-6b = (3,6,9,1) mit dim D = 1“ als benannte Hypothesen. Die Hypothesen sind als Lean-Aussagen so zu formulieren, wie spätere Etappen sie beweisen müssen; beschreibe sie im Bericht genau.

**Regeln:** Paket `erkundung/n2n/lean/paket-425/` (anlegen, falls es fehlt; sonst ergänzen), eigene Bauliste, Bau über `.github/workflows/erkundung-n2n.yml`; den Workflow nur so weit ändern, wie eine neue Bauliste es verlangt. Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht); die benannten Hypothesen sind Hypothesen der Endaussage, keine Axiome. Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-425/bericht-e1.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu Lean-Dateien und Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
