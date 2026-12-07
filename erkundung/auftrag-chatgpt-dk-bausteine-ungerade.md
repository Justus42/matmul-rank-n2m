Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: die neuen Bausteine DK3 bis DK5 im ganzen LP

Ergebnis als neue Datei `chatgpt-dk-bausteine.md`; Justus legt sie unter `erkundung/` ab. Neuer Chat. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — `char2-allgemein/chatgpt-diagonalkern.md` (DK) enthält drei Bausteine, die nicht von Charakteristik 2 abhängen:
- **DK3:** dim O_Y = g + d_Ω + q − u = ℓ₀, für O_Y = {v₀ ∈ K′|_Y : b₀v₀ ∈ K′|_Y}.
- **DK4:** dim(H ∩ F^Ω) ≤ ℓ₀ + dim(ψ(H) ∩ U).
- **DK5:** dim(ψ(H) ∩ U) ≤ B − 3t + 3v + 3R + 6ν, und DK5′.
Opus hat sie gegengelesen (`char2-allgemein/opus-gegenlesung-diagonalkern.md`). DK benutzt sie nur für den Diagonalkern δ_T.

**übernommen (Quelle)** — Im GA-LP (`steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` Anhang A) liegt die Grenze bei 2 ≠ 0 bei 606/125. Über jedem Körper liegt sie mit DK bei 1347/278. Die Variablen dim(H ∩ F^Ω) und dim(ψ(H) ∩ U) kommen im GA-LP bisher nicht vor.

## Ziel

1. Führe dim(H ∩ F^Ω) und dim(ψ(H) ∩ U) als neue LP-Variablen ein, mit DK4 und DK5.
2. **Neue Kopplungen suchen:** Gibt es weitere Zeilen, die diese Größen an vorhandene Variablen koppeln, etwa an B, t, u, u_S, ε, σ, D_S, die Paarraumzeilen, N0 oder LPQ? Leite jede Zeile her, mit Angabe, ob sie charakteristikfrei ist. Typische Kandidaten:
   - ψ(H) ∩ U gegen U_S und den Paarraum;
   - H ∩ F^Ω gegen W und T.
3. **LP:** Rechne das LP `odd` und `all` mit den neuen Zeilen. Hebt sich 606/125 bei 2 ≠ 0 oder 1347/278 über jedem Körper? Code, Rohausgabe und rationales Zertifikat wie in GA Anhang A.
4. **Abbruch:** Eine Zeile, die im LP nichts bewirkt, ist trotzdem zu melden, mit der Ecke, die sie nicht abschneidet. Kein Gewinn ist ein gültiges Ergebnis.

## Lies

- `CLAUDE.md`, `versuche/README.md`
- `erkundung/char2-allgemein/chatgpt-diagonalkern.md` §1, §4, §5, Anhang A
- `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` (nach Merge von Pull Request 673)
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (ganz)
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.2, §2.1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: neue Steigung (für welche Charakteristik) oder kein Gewinn mit Begründung.
