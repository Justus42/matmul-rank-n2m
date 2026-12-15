Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für Yang + 1 bei ⟨4,2,m⟩, Etappe 5 (m = 6 bis 9)

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann die Berichte unter `erkundung/n2n/lean/paket-n4/` (Etappen 1 bis 3, §1.4 von Etappe 1), die Lean-Dateien dort, als Vorlage `erkundung/n2n/chatgpt-n4-beweisfassung.md` §§3.5–3.6, 4.2–4.4, 5–6 mit der Gesamtlesung `erkundung/n2n/fable-gesamtlesung-n4.md`, und `erkundung/n2n/opus-bestandsaufnahme-lean-425.md` §§2.4 und 4.

**Ziel:** der Zweig m = 6 bis 9: (HK), (Qshort), (Qmin), (SI), (SS/SS6), (Tline), (Inv), die Fallbäume und die Bilanz; Endsatz: keine Zerlegung der Länge 6m + 1 für m = 6, 7, 8, 9. Baue (Qmin) zuerst und so allgemein, dass das künftige Paket für ⟨4,2,5⟩ es wiederverwenden kann (Bestandsaufnahme §2.4, §4: gebraucht bei m = 5 und dim D = 1). Die Etappe ist groß; schaffst du nicht alles, liefere (Qmin) und die ersten Glieder vollständig und schreib den Rest als Plan in den Bericht.

**Regeln:** Jede neue `.lean`-Datei beginnt mit der Zeile `module`, der Kommentar „-- Außerhalb der Stufen, ungeprüft, kein Status.“ steht dahinter. Bau über `.github/workflows/erkundung-n2n.yml` mit der Bauliste des Pakets; den Workflow nur so weit ändern, wie eine neue Bauliste es verlangt. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Was du nicht schaffst, bleibt draußen und steht im Bericht. Weicht die Lean-Fassung von der Prosa ab, beschreibe es. `main` unter `lean/` bleibt unverändert.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-n4/bericht-etappe-5.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu die Lean-Dateien und die Bauliste. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
