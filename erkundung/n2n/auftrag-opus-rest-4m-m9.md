Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Angriff auf den Rest bei ⟨4,2,9⟩, Länge 56

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`.

## Ziel

Schließe die fünf offenen Zustände aus. Wenn das nicht gelingt, verkleinere sie. Gelingt beides, folgt R(⟨4,2,9⟩) ≥ 57. Diesmal bist du Angreifer, nicht Leser. Neue Ideen sind ausdrücklich erwünscht. Du darfst auch einen anderen Weg wählen als den, den die Berichte vorzeichnen.

Alle offenen Zustände haben υ = 1, Δ = 1, η₁ = η₂ = 0 und nichtkonstantes R_z. Die Tabelle stammt aus deiner Gegenlesung `opus-gegenlesung-4m-m9.md` §11:

| Profil (ρ,l,h,δ,s) | offen | was vorliegt |
|---|---|---|
| (6,10,15,1,1) | q = 5, 6; γ = 0, 1 | q = 5: B_z = J(T), dim 3, G_z ist Hyperebene in S_Z ⊗ B_z; q = 6: B_z ⊆ J₀, dim J₀ = 3, g = 4 |
| (6,10,15,1,2) | ebenso | dazu RK+ mit t = 2 nur scharf (7 ≥ 7) |
| (6,11,16,1,1) | q = 6; γ = 0, 1 | G_z ⊆ S_Z ⊗ J₀, Dimension 5 in 6 |
| (6,11,16,1,2) | ebenso | t = 3, e = 1 |
| (7,11,16,0,2) | q = 5, 6 (γ = 0, 1); q = 7 nur γ = 1 | q = 7: konstanter Zweikern am transportierten Anker; offen nur d = rk Q_D ≤ 17 |

## Material

- Berichte: `chatgpt-4m-paket-a9-1.md` bis `-a9-4.md`, `chatgpt-4m-paket-a8-2.md` (dort HH und QZ, von dir in `opus-gegenlesung-4m-m8.md` gelesen).
- Ältere Werkzeuge: Familie, 4210–4215 mit ihren Gegenlesungen.

Mögliche Hebel, nicht verbindlich:
- die konstante Hülle (HULL/HH) auch im Zweig γ = 1;
- QZ auf der Scheibe bei q < ρ;
- der Ankertransport bei j > 0, soweit er sich retten lässt;
- eine Kopplung von Hyperebene und Hülle bei q = 5;
- bei (7,11,16,0,2) mit q = 7, γ = 1: eine Untergrenze für d aus dem Ausnahmeblock.

## Regeln

Höchstens zwei Ansätze je Zustand. Eine Teilantwort ist ausdrücklich zulässig. Kennzeichne jede Aussage als übernommen, hergeleitet oder offen. Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2. Gescheiterte Ansätze legst du nach Regel 7 unter `versuche/` ab; das ist dann eine zweite Datei im selben PR. Rechnen ist erlaubt, je Block höchstens 30 Minuten.

## Form

Bericht `erkundung/n2n/opus-rest-4m-m9.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende eine Tabelle der Zustände, die danach noch offen sind. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
