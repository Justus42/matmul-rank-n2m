Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung Astra, Reste ⟨4,2,8⟩ und ⟨4,2,9⟩

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Der Bericht `erkundung/n2n/codex-astra-rest-4m.md` (Codex, Astra 6.3) behauptet in sehr knapper Prosa, dass alle sieben offenen Zustände fallen: bei m = 9 der Zustand (7,11,16,0,2) mit q = 6, bei m = 8 der Zustand (7,10,16,0,1) und fünf Zustände mit ρ = 6. Träfe das zu, wäre R(⟨4,2,m⟩) ≥ 6m + 3 auch für m = 8 und m = 9 hergeleitet. Prüfe streng und schreibe jede knappe Stelle aus.

1. **§2.1, Lemma zur bewegten Zusatzzeile:**
   - die Symmetrie M(w, E_x y) = M(x, E_w y) auf allen Zeilen, auch an Zeilen mit a_t(v) = 0;
   - die Aussage, dass jede Originalzeile modulo R^c ein konstantes Vielfaches λ_t der Zusatzzeile ist, und W λ = 0;
   - die Zerlegung (2) an der Nullstelle von u;
   - der Schluss, dass alle Q_t gleich sind;
   - (3) und der Schluss dim ker E ≤ 2 über B4, auch in Charakteristik 2.
2. **§2.2:** Gelten die Voraussetzungen von §2.1 in allen vier Fällen (l, q) = (8,5), (9,4), (9,5), (10,5)? Zu prüfen sind dim T = 3, dim S = 2, unabhängige B und J sowie der Paarrang m − s. Für q = 4 sagt der Bericht, D^c(v) sei ein echter Teilraum von N_v; prüfe, ob das reicht.
3. **§3:** das Argument bei dim S = 1 (FR auf V = S^⊥, 3d ≤ dim H). Bei dim S = 2 die Fälle γ = 1 und γ = 0, dazu der Anstieg des Paarrangs auf 7 über den Siebenerminor.
4. **§4.1, Zähllemma:** die geometrische Aussage über Schnittpunkte auf einer projektiven Geraden und die beiden Schranken g ≤ d und g ≤ 2d.
5. **§4.2:** e ≤ 2 auch bei γ = 1; P = R⁺|_{X⊗H}; g = 14 − e; die Fallunterscheidung d = 4, 5, 6.
6. **§5:**
   - die rationale Faserabbildung ℙ(X*) ⇢ ℙ(Y*) und ihr Grad ≤ 1;
   - die Alternative zwischen fester Gerade und linearem T;
   - dim P_T = 4r − binom(r, 2);
   - der Skalar auf Y_* sowie die drei Endzählungen 12 < 14, 13 > 6 und 10 < 14.
7. Die Programme unter `erkundung/n2n/codex-astra-rest-4m/`: Führe sie aus und prüfe, was sie wirklich testen.

Die Eingänge, die Astra aus den Restberichten übernimmt, sind inzwischen gegengelesen (`antigravity-gegenlesung-opus-rest-4m.md`, `opus-gegenlesung-antigravity-rest-4m.md`). Prüfe, ob Astra sie so verwendet, wie sie dort stehen.

Eine zweite Lesung durch Antigravity läuft unabhängig. Lies sie nicht.

## Form

Datei `erkundung/n2n/opus-gegenlesung-astra-rest-4m.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Gesamturteil; je Prüfpunkt ein Urteil und die erste Lücke, mit Reparatur, falls nötig; am Ende eine Tabelle der Zustände, die nach deiner Lesung noch offen sind. Rechnen ist erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
