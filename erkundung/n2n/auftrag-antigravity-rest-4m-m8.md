Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Hydrogen, Reasoning hoch): Angriff auf den Rest bei ⟨4,2,8⟩, Länge 50

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand ist der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`.

## Ziel

Bei ⟨4,2,8⟩ bleiben nach vier Paketberichten und einer Gegenlesung neun Zustände offen. Schließe so viele wie möglich aus. Gelingt das für alle, folgt R(⟨4,2,8⟩) ≥ 51 = 6m + 3, und das ist Yang + 2, also exakt. Neue Ideen sind ausdrücklich erwünscht. Du darfst auch einen anderen Weg wählen als den, den die Berichte vorzeichnen.

Die Tabelle stammt aus `opus-gegenlesung-4m-m8.md` §4. Nr. 1 und 2 haben Δ = 0, also R_z konstant. Alle übrigen haben Δ = 1 und nichtkonstantes R_z.

| Nr. | Profil (ρ,l,h,δ,s) | Restlage |
|---|---|---|
| 1 | (7,9,15,0,1) | d ∈ {6,7}, T ∩ Y_* = D; Zeilen 34/16 oder 35/15; mindestens zehn statische Klassen, die auf Q10 wirken (A8-1 §§5–6) |
| 2 | (7,10,16,0,1) | d ∈ {5,6,7}; n_S = 36, n_M = n_aktiv = 14, alle statischen Klassen scharf, im M_z = ker W (A8-1 §6.4) |
| 3 | (5,7,12,1,1) | nur q = 5, g = 2, e = 2, ρ⁺ = 7, dim S = 2, B_z = J₀, dim D(v) = 1 (A8-2 §6.2) |
| 4 | (5,5,10,0,3) | nur q = 4, γ = 0, g = 1, e = 2; die Ergänzungszeile ist beidseitig bewegt, ihre rechten Koeffizienten haben auf jedem N_v Rang 2 (A8-2 §6.3) |
| 5 | (6,8,13,0,2) | dim S = 2, q ∈ {4,5,6}, t = 1, dim Ab(D) = 7 (A8-2 §7) |
| 6 | (6,9,14,0,2) | dim S = 2, q ∈ {4,5,6}, t = 2, Teilkern genau eindimensional |
| 7 | (6,10,15,0,2) | t = 3; bei q = 4 nur b_* = 3 mit konstantem B_z |
| 8 | (6,10,15,1,0) | q ∈ {4,5,6}, t = 2, s = 0 |
| 9 | (6,10,15,1,1) | q ∈ {4,5,6}, t = 2, s = 1 |

## Material

Alle Dateien liegen unter `erkundung/n2n/`.
- Die Berichte `chatgpt-4m-paket-a8-1.md` bis `-a8-4.md` und die Gegenlesung `opus-gegenlesung-4m-m8.md`.
- Die Werkzeugquellen, die dort genannt sind: `chatgpt-familie-4m-einheitlich.md`, `chatgpt-4210-gesaettigt.md`, `chatgpt-4211-rest.md` und `chatgpt-4212-rest.md`, außerdem `chatgpt-4m-paket-a9-1.md` und `-a9-2.md`.

## Regeln

Arbeite in Teilschritten. Bearbeite zuerst Nr. 1 und 2 (konstantes R), dann Nr. 3 und 4, zuletzt Nr. 5 bis 9.

Höchstens zwei Ansätze je Zustand; eine Teilantwort ist ausdrücklich zulässig. Kennzeichne jede Aussage als übernommen, hergeleitet oder offen. Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2.

Keine Mails, keine Posts, keine Einreichung irgendwo.

## Form

Schreibe deinen Bericht selbst als Datei `erkundung/n2n/antigravity-rest-4m-m8.md` ins Repo. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende steht eine Tabelle der Zustände, die danach noch offen sind.

Lege einen eigenen Branch von `main` an und öffne einen Pull Request an `main`. Der Titel enthält kein Urteil. Ändere keine anderen Dateien.
