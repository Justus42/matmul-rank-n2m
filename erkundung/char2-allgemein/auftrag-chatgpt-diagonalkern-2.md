Außerhalb der Stufen, ungeprüft, kein Status.

# Folgeauftrag an ChatGPT: Diagonalkern, zweite Stufe

Ergebnis als neue Datei `chatgpt-diagonalkern-2.md`; Justus legt sie unter `erkundung/char2-allgemein/` ab. Am besten im selben Chat wie `chatgpt-diagonalkern.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Dein Bericht `chatgpt-diagonalkern.md` (DK) gibt δ_T ≤ L + ℓ₀ − 3t + 3v + 6R + 7ν und im GA-LP 1347/278 über jedem Körper. Opus hat gegengelesen (`opus-gegenlesung-diagonalkern.md`, sobald gemerged):
- Die Zeile trägt.
- Das zweite Argument in DK §1 hat eine Lücke: Beim Anwenden von π fehlt der Term ℓ·π(h). Opus ersetzt es durch K35a über F und ein Trägerargument.
- Damit ist K35a über F ein ausdrücklicher Eingang von §2.1 und §3.1.

**übernommen (Quelle)** — Deine eigene Restlücke (DK §7): An der neuen LP-Ecke (Skala m = 278) gilt R = ν = v = ℓ₀ = 0, δ_T = 54, N = 36. Der erlaubte w-Rang ist B − 3t = 18. Wegen L = n müsste w(𝒟₀) ganz in H liegen. Es fehlt eine Aussage über w(𝒟₀) ∩ H bzw. dessen injektives Bild in ψ(H) ∩ U.

## Ziel

1. **Korrektur übernehmen:** Prüfe Opus' Korrektur zu DK §1 (Trägerargument mit K35a über F). Gib an, ob DK §2.1 und §3.1 damit vollständig sind. Nenne, wo K35a über F herkommt und ob es in Charakteristik 2 gilt.
2. **Nächste Stufe:** Leite, wenn möglich, eine der Zielkappen her, in dieser Reihenfolge:
   - δ_T ≤ N oder δ_T ≤ d (63/13);
   - eine Zeile mit kleinerem Koeffizienten als 3/2·N an der neuen Ecke;
   - eine zusätzliche extensive Zeile, die die Ecke aus DK §5 abschneidet.
   Ansatz nach DK §7: Werte w(𝒟₀) ∩ H mit κ aus §1, dem Hasse-Lift DK1 und den drei tiefen ψ-Bildern aus DK5 gemeinsam aus. Gibt es eine Hasse-Ordnung vier oder einen zweiten Lift, der w(𝒟₀) ∩ H weiter einschränkt?
3. **Gegenprobe:** Wenn die Ecke aus DK §5 sich nicht abschneiden lässt, beschreibe ein lokales Modell im Grenzregime mit w(𝒟₀) ⊂ H. Prüfe es wie in DK §8 an den vollen Brent-Ausgaben.
4. **LP:** wie in DK Anhang A, mit Code, Rohausgabe und rationalem Zertifikat.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-K1-koszul-kette-untere-schranke.md`
- `erkundung/char2-allgemein/chatgpt-diagonalkern.md` (ganz)
- `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` (ganz; liegt nach dem Merge von Pull Request 673 auf `main`)
- `erkundung/char2-allgemein/chatgpt-kernungleichung.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1.4, §2, Anhang A
- bei Bedarf `erkundung/steigung-150-31/lean/bauplan-k52-m9.md` (Fundstellen zu K35a)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: neue Kappe und Steigung, Gegenmodell oder offen mit Restlücke.
- Charakteristik-2-Stellen ausdrücklich markieren. Rechnungen mit Code und Rohausgabe im Anhang.
