Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lean für Yang + 1 bei ⟨4,2,m⟩, zweite Etappe

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

**Leseregel außerhalb der Stufen:** Regel 1 von `CLAUDE.md` gilt für dich wie die Ausnahme für Prüfer, also nur `CLAUDE.md` und die Leseliste unten, nicht `PROTOKOLL.md`, `STATUS.md`, `LOG.md`. Die Regeln 3 und 4 von `CLAUDE.md` gelten hier nicht. Im Übrigen gilt `CLAUDE.md` (Regeln 2, 5, 6, 7, 10, 11, 15).

**Leseliste:**

- `erkundung/n2n/lean/paket-n4/bericht-etappe-1.md`, besonders §1.3 und §1.4
- die Lean-Dateien in `erkundung/n2n/lean/paket-n4/` und die Bauliste `erkundung/n2n/lean/paket-n4-module.txt`
- die Pakete `paket-quadrat` und `paket-rechteck` mit ihren Berichten, soweit nötig
- Vorlage: `erkundung/n2n/chatgpt-n4-beweisfassung.md` §2.2 und §3.3, `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` §2 und §3

**Gesamtziel (über mehrere Etappen, unverändert):** R_K(⟨4,2,m⟩) ≥ 6m + 2 für jeden Körper K und jedes m ≥ 6 in Lean, im Stil der Pakete für n ≥ 5, später mit ihnen bündelbar. m = 4 ist abgeschlossen, m = 5 gehört nicht hierher.

**Diese Etappe (Etappe 2 deines eigenen Plans in §1.4):**

1. **Basiswahl in X mit festem x₀**, am generischen Punkt oder abstrakt nach der Normalisierung, mit der Invarianz von rk H unter Basiswechseln von X, die x₀ festhalten (Moonshot §3, zweiter Schritt). Das hast du in §1.3 Punkt 2 als den größten technischen Brocken bezeichnet. Fang damit an: Trägt es nicht, ändert sich der Zuschnitt aller folgenden Etappen, und das will ich früh wissen.
2. **Invarianz von l und h beim Übergang zu U = Y/D**, dazu U, die f_i, N_U, I, q, M und t (§2.2).
3. **(S_t)**, also h ≥ 2ρ + δ + t, und **(Zahl)**.
4. **Kopplung:** G_i, U_*, (C), (Gdim) und daraus **(P5)**, dim U_* ≥ 5 bei s ≥ 2.

Schaffst du nicht alles, ist das in Ordnung. Dann sind mir Punkt 1 und 2 wichtiger als 3 und 4; sag im Bericht, was fehlt und wie du es nach dem Gelernten zuschneiden würdest.

**Zusätzlich, klein:** Der Bericht der ersten Etappe nennt als Abweichung, dass du am generischen Punkt statt über K(z) rechnest. Sage in einem Abschnitt, ob die Lean-Aussagen von (I1), (P7), (P_s) und (K5) damit dieselben sind wie die der Prosa, oder was genau sich unterscheidet. Das ersetzt eine unabhängige Lesung von (I1) nicht, deckt aber den Abgleich ab.

**Regeln:** Weiter im Paket `erkundung/n2n/lean/paket-n4/`, Bauliste und Workflow wie gehabt; den Workflow nur so weit ändern, wie die neuen Dateien es verlangen. `main` unter `lean/` bleibt unverändert, ebenso `paket-quadrat` und `paket-rechteck`, soweit du sie nicht als Vorlage brauchst. Fertige Sätze ohne `sorry`, nur Standardaxiome (`#print axioms` im Bericht). Eine Aussage, die du nicht schaffst, bleibt draußen und steht im Bericht, nicht als `sorry` im Paket. Weicht die Lean-Fassung von der Prosa ab, beschreibe die Abweichung.

**Abbruchregel:** Eine Sitzung. Zeigt sich ein Fehler in der Prosa, aufhören und ihn genau beschreiben. Trägt die Basiswahl aus Punkt 1 nicht, ebenfalls aufhören und die Stelle benennen, statt sie zu umgehen.

**Form:** Bericht `erkundung/n2n/lean/paket-n4/bericht-etappe-2.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, dazu die Lean-Dateien, die Bauliste und eine etwaige Workflow-Änderung. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Rückfragen gehen an den Begleitchat, nicht an Justus.
