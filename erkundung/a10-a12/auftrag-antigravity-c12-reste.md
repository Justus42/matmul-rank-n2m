Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): C₁₂ über F₂, die Reste

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11). Lies `versuche/`, bevor du einen Ansatz beginnst.

## Lage

Über F₂ ist bei m = 12 nur noch das Profil C₁₂ (4,0,1,0,1,4,0) offen. Fällt es, gilt R_F₂(⟨3,2,12⟩) = 60.

Vorarbeiten:
- `erkundung/a10-a12/codex-astra-e11-c12-f2.md`: Einengung auf (k_H, L) ∈ {(11, 20), (11, 21), (12, 23)};
- `erkundung/a10-a12/opus-c12-resttest.md`: Der direkte Resttest ist nicht rechenbar, es braucht Struktur;
- `erkundung/a10-a12/chatgpt-c12-f2-e11-hebel.md`, Prüfer im Ordner daneben: der neueste Stand.

Dots Bericht nennt die Reste in der Kurztabelle und in §§3–5. Es sind:
- (11, 20), u = 1, (d_Ω, q_Ω) = (1,1): Die Zusatzquadrik nimmt die Fehlersyzygie auf (§3).
- (11, 21), u = 1, (1,1), mit f ∉ HP₂: Es bleibt die Gleichung D′Q_F + D𝓕_H + ℓQ_D = BR (§3).
- (11, 20) und (11, 21) mit u = 2: punktweiser binärer Zerfall, höchstens eine isolierte Rechtsform. Bei (11, 21) gilt dim 𝒟 = 5 und „15 gegen 15“ (§4).
- (12, 23): u = 0 mit d_Ω + q_Ω ∈ {1, 2}, u = 1 mit (1,1), dazu u = 2 (§5).

Zum Vergleich der Schluss bei E₁₁: `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md`.

## Aufgabe

Gehe die Reste der Reihe nach durch und schließe so viele wie möglich aus. Den Weg wählst du selbst. Mehrere Teilerfolge sind willkommen, auch wenn nicht alles fällt. Prüfe Dots Herleitungen, soweit du sie benutzt, und nenne sie als übernommen.

**Abbruchregel:** Bleibt ein Rest nach einem ernsthaften Versuch hängen, beschreibe genau, woran, und gehe zum nächsten.

## Lieferung

Schreibe den Bericht selbst als `erkundung/a10-a12/antigravity-c12-reste.md` ins Repo, mit einer Tabelle: Rest, Lage vorher, Lage nachher, Begründung. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen gehören als Skript dazu. Gescheiterte Ansätze legst du in `versuche/` ab. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `antigravity-c12-reste`.
