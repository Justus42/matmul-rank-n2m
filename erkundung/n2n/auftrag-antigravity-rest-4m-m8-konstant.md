Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Hydrogen, Reasoning hoch): zweiter Angriff, ⟨4,2,8⟩ mit konstantem R

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`.

## Ziel

Gegenstand sind die beiden Zustände mit Δ = 0 bei Länge 50, also mit konstantem Produktdualraum R. Beide haben ρ = 7, s = 1, j = 0 und h = l + 6. Schließe sie aus. Neue Ideen sind ausdrücklich erwünscht.

| Nr. | Profil (ρ,l,h,δ,s) | Restlage |
|---|---|---|
| 1 | (7,9,15,0,1) | Laut deinem Bericht `antigravity-rest-4m-m8.md` §2 und §6: t = 1, X* ⊗ β₀ ⊆ R₀, auf H₀ = ker β₀ kommutieren A₂ und A₃, für jeden gemeinsamen Eigenwert ist p(Z_w ⊗ H₀) = Q(Sym²Z_w ⊗ D′) (Dimension 12). Dazu aus A8-1 §§5–6: d ∈ {6,7}, T ∩ Y_* = D, Zeilen 34/16 oder 35/15, mindestens zehn statische Klassen, die auf Q10 wirken. |
| 2 | (7,10,16,0,1) | Aus A8-1 §6.4: d ∈ {5,6,7}, n_S = 36, n_M = n_aktiv = 14, alle statischen Klassen scharf, im M_z = ker W, t = 2. |

Bei Nr. 1 liegt der Gleichheitsfall l − ρ = 2t deines Lemmas (SPEC-t) vor. Bei Nr. 2 liegt er nicht vor (l − ρ = 3 < 4).

## Material

Alle Dateien liegen unter `erkundung/n2n/`.
- Dein Bericht `antigravity-rest-4m-m8.md`.
- `chatgpt-4m-paket-a8-1.md`, besonders §§3–6.
- `opus-gegenlesung-4m-m8.md`, Prüfpunkte 1 bis 3.
- `chatgpt-4m-paket-a9-1.md` §4: die Kommutationsschranke mit der Klein-Quadrik.
- `chatgpt-4210-gesaettigt.md` §§1–3.

Dein erster Bericht ist noch nicht gegengelesen. Nenne, was du daraus übernimmst.

## Regeln

Höchstens zwei Ansätze je Zustand. Eine Teilantwort ist zulässig. Kennzeichne jede Aussage als übernommen, hergeleitet oder offen. Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2.

Gescheiterte Ansätze legst du nach Regel 7 als eigene Datei unter `versuche/` ab, im selben Pull Request.

Keine Mails, keine Posts, keine Einreichung irgendwo.

## Form

Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-rest-4m-m8-konstant.md` ins Repo. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende steht eine Tabelle der Zustände, die danach noch offen sind. Arbeite auf einem eigenen Branch von `main` und öffne einen Pull Request an `main`, der Titel ohne Urteil. Ändere keine anderen Dateien, abgesehen von einer Datei unter `versuche/`.
