Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): E₁₁ und C₁₂ über F₂

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`.

## Lage

Über F₂ sind A₁₀, A₁₁ und A₁₂ nach deinen Berichten ausgeschlossen:
- `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md`, zweimal gegengelesen;
- `erkundung/a10-a12/codex-astra-a11-a12-f2.md`, noch nicht gegengelesen.

Nach `erkundung/a10-a12/opus-binaerer-schritt-m10-12.md` bleiben über F₂ nur noch zwei Profile:
- **E₁₁** (4,0,1,0,0,4,0) bei m = 11;
- **C₁₂** (4,0,1,0,1,4,0) bei m = 12.

Fallen beide, ist R_F₂(⟨3,2,m⟩) = 5m für m = 10, 11, 12.

Dot hat E₁₁ einen ersten Durchgang gegeben: `erkundung/a10-a12/chatgpt-e11-f2-fano-gram-filtern.md`, Prüfer im Ordner daneben. Ergebnis: Eine generische Normierung streicht 14 Hilfstupel, 284 bleiben. Neue Fano-Filter: Der Ω-Annullator sitzt auf wenigen Linksfaktoren, dazu kommen Y-Farbverteilungen und ein Kreuzverhältnistest. Sein Befund in §5: Dein Endspiel mit zwei binären Relationen überträgt sich nicht direkt, weil U zusätzliche Ω-Richtungen kostet und bei ℓ₀ > 0 die Y-Farbzerlegung unvollständig ist.

Weiteres Material:
- E₁₁: `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`; `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` (Δ_A ≤ 1 ausgeschlossen); `erkundung/char2-allgemein/chatgpt-b10-b11-deltaA-zwei-gram.md`.
- C₁₂: `erkundung/chatgpt-m12-defektreduktion.md`.

## Frage

Schließe E₁₁ und C₁₂ über F₂ aus, oder komme so nahe wie möglich.

Den Weg wählst du selbst. Dots Filter darfst du übernehmen, prüfe aber jede Herleitung, die du benutzt, und nenne sie als übernommen. Die Reihenfolge wählst du ebenfalls selbst; naheliegend ist E₁₁ zuerst, weil dort Vorarbeit liegt. Wenn sich ein gemeinsames Argument für beide Profile findet (beide haben n = 4), umso besser.

Wichtig:
- Positivkontrolle wie in deinen letzten Berichten.
- Ein Ablauf höchstens 30 Minuten.
- Wenn ein Profil an einer Stelle hängen bleibt, die du nicht überwindest, beschreibe genau den Restfall: welche Daten, welche Bedingungen, welcher Test fehlt.

## Lieferung

- Ein Bericht `erkundung/a10-a12/codex-astra-e11-c12-f2.md` mit einer vollständigen Liste der übernommenen Eingänge. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Programme mit `run.sh` und `run.log` in `erkundung/a10-a12/codex-astra-e11-c12-f2/`.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `codex-astra-e11-c12-f2`.
