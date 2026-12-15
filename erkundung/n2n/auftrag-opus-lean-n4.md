Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für Yang + 1 bei ⟨4,2,m⟩, erste Etappe

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15), dann `erkundung/n2n/lean/paket-quadrat-module.txt`, die Berichte `erkundung/n2n/lean/paket-quadrat/bericht-etappe-*.md` und die Lean-Dateien der Pakete `paket-quadrat` und `paket-rechteck` soweit nötig. Mathematische Vorlage: `erkundung/n2n/chatgpt-n4-beweisfassung.md` (m = 6 bis 9) und `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` (m ≥ 10), gelesen von Fable in `erkundung/n2n/fable-gesamtlesung-n4.md` und `erkundung/n2n/gegenlesung-n4-alle-m.md`.

**Gesamtziel (über mehrere Etappen):** R_K(⟨4,2,m⟩) ≥ 6m + 2 für jeden Körper K und jedes m ≥ 6 in Lean, im Stil der Pakete für n ≥ 5, sodass es später mit ihnen zu „Yang + 1 für alle m ≥ n ≥ 4“ gebündelt werden kann. m = 4 ist geprüft (B-034), m = 5 ist ein eigenes Teilprojekt und gehört nicht hierher.

**Diese Etappe:**

1. Bestandsaufnahme: Was aus `paket-quadrat` und `paket-rechteck` (Normalform, Yangs Gleichung (1), Rückkehridentität, Quadrikenschluss) lässt sich für n = 4 wiederverwenden, was fehlt? Etappenplan für den Rest mit grober Größe je Etappe.
2. Formalisiere die Zweikernbarriere (I1) und die Mehrkernschranke (P_s), dim(𝒜 ⊙ b(D)) ≥ s + 5 für s ≥ 2. An ihnen hängt jeder Zweig für n = 4, und (P5) hat keinen Spielraum. Wenn (I1) auf der Rückkehridentität aufbaut, die noch nicht formalisiert ist, gehört deren Formalisierung dazu.

**Regeln:** Neues Paket `erkundung/n2n/lean/paket-n4/`, Bauliste `erkundung/n2n/lean/paket-n4-module.txt`, gebaut über `.github/workflows/erkundung-n2n.yml` wie `paket-quadrat`; den Workflow nur so weit ändern, dass er die neue Bauliste mitbaut. `main` unter `lean/` bleibt unverändert. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Eine Aussage, die du nicht schaffst, bleibt draußen und steht im Bericht, nicht als `sorry` im Paket. Weicht die Lean-Fassung von der Prosa ab, beschreibe die Abweichung.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben.

**Form:** Bericht `erkundung/n2n/lean/paket-n4/bericht-etappe-1.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu die Lean-Dateien, die Bauliste und die Workflow-Änderung. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
