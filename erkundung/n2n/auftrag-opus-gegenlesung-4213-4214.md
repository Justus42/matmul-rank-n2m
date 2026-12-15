Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung ⟨4,2,13⟩ und ⟨4,2,14⟩

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

- `erkundung/n2n/chatgpt-4214-rest.md`: Die beiden letzten Profile bei Länge 86 fallen, also R(⟨4,2,14⟩) ≥ 87.
- `erkundung/n2n/chatgpt-4213-rest.md`: Die vier letzten Profile bei Länge 80 fallen, also R(⟨4,2,13⟩) ≥ 81.

Beide übertragen die Konduktorkette aus `erkundung/n2n/chatgpt-4210-rest6-kopplung.md` (gegengelesen in `opus-gegenlesung-4210-rest6.md`) auf m = 13, 14 und gehen eine Stufe tiefer, bis E₄. Die Profile mit Schlupf 0 fallen über freie Rückkehr. 4213 hat dazu ein neues Argument für Schlupf 1 (§3.2, konstante Scheibe mit vollem Sternrang, (CS-Z)).

Prüfe:

1. **Zustände:** die Zahlen in 4214 §2.1 und 4213 §2 (t, q, ε, Δ, γ, η₁, η₂).
2. **KL, H′ und d_pair** in m-Form (4214 §2.2, 4213 §4.1).
3. **(DM) und (PW\*) in m-Form**, c = 1, E₁ = Z_x, E₀/E₁ ≅ U/U_C (4214 §§2.3–2.4, 4213 §§4.2–4.3).
4. **Iteration bis E₄:** gemeinsamer Kern null, das Rang-eins-Lemma in den Schritten 2 und 3, W2 mit Gleichheit (4214 §2.5, 4213 §4.4).
5. **K7 und Endwiderspruch:** K7 m-frei, der Koordinatenschluss bei dim E₂ = 7, bei 4213 Profil A der direkte Schluss bei dim E₂ = 6.
6. **4213 §3.2 (Profil D, Schlupf 1):** (CS-Z) bei γ = 0 und γ = 1, D(v) = N_v, Konstanz der vollen Rückkehr, Injektivität von T_v auch beim Fall u_t = 0.
7. **Freie Rückkehr** bei Schlupf 0 (4214 §3, 4213 §3.1).

## Form

Datei `erkundung/n2n/opus-gegenlesung-4213-4214.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil je Bericht und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
