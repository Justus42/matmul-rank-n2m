Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket B (`erkundung/steigung-150-31/lean/paket-a9-b/`, PR #931)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code und die Dateiliste des PR. Den Lean-Code habe ich nicht gelesen.

**übernommen (Quelle)** — Neue Datei `RigidWitnessB.lean` (577 Zeilen) mit `bericht-a9-b.md`. Die Modulliste ist um zwei Zeilen ergänzt, Paket A bleibt unverändert.

- **Nr. 5, `eval_spaces`:** Das Bild von ev₂ ist S, der Kern hat Dimension 1, `evOneToJ` ist bijektiv und das Bild von ev₃ ist K″. Dazu kommt `J_basis_of_H_basis`.
- **Nr. 6, `diagonal_witness`:** Gilt unter `[CharP k 2]`. Die Struktur `DiagWitness` ist für Paket C zugeschnitten. Zusätzlich gibt es `ker_eq` und die Fassung aus dem Bauplan als `diagonal_witness_spec`.
- **Prüfung:** 23 neue Sätze, kein `sorry`, nur die Standardaxiome. Lokal gebaut.
- **Abweichungen:** getrennte Abbildungen `ev1`, `ev2`, `ev3`; der Name `sqVec`; die Schreibweise `t ∈ Om M`. Keine Aussage ist abgeschwächt.

**offen** — Paket C muss noch zeigen, dass der Skalar c (λ) auf Ω nicht null ist. Der Bauplan führt das in Nr. 7 (`∀ L, λ L ≠ 0`). Die beiden Actions-Läufe des PR liefen beim Schreiben dieser Notiz noch. Bitte erst mergen, wenn beide grün sind.
