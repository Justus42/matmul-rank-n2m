Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: die duale Regel über mehrere Stabilisatorblöcke

Ergebnis als neue Datei `chatgpt-rangschranke-bloecke.md`; Justus legt sie unter `erkundung/steigung-150-31/quadratisch/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Der Weg zu 39/8 bei 2 ≠ 0 braucht die projizierte Rangschranke (9). Im reinen d-Stratum (g = d_Y = 0) heißt sie t_λ ≤ d_Ω/4. Es genügt auch die schwächere Form (9′), dort 12t_λ ≤ 3d_Ω + 15e + 4h* + 2ν (Wegekarte `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.3, §6.1). Bekannt sind nur t_λ ≤ d_Ω + g und die Blocksumme FP3 aus R8. Eine Abschätzung nur für kleine d_Ω genügt nicht. Gebraucht wird ein Verlust, der mit d_Ω mitwächst (Wegekarte §6.1, „großes Lemma“, und das Abbruchkriterium §7 Punkt 2).

**übernommen (Quelle)** — Deine beiden Atomtest-Berichte haben im Fall d_Ω = 1 zwei Werkzeuge geliefert:
- **Duale Regel (IT3):** Sind auf dem Träger einer Form l, die Q annulliert, die Rohzeilen A_r und B_r einer konstanten linken Richtung proportional, so ist lE_r = 0. Sie stammt aus der Minorenrelation und der Zerlegung F^r = C ⊕ B₀J ⊕ B₁J ⊕ B₂J (T7).
- **Lokalisierung (AT4, AT5):** Eine stabilisierende Richtung a_μ erlaubt, die duale Form auf einen Block und die Y-Fasern seiner Geraden zu beschränken.

Damit ist FP5-Grad 1 ausgeschlossen (IT4). Im Grad 0 gelten der volle Rohspann (IT7) und der Sieben-Faser-Test (AT7). Opus hat den Sieben-Faser-Test gegengelesen; eine Gegenlesung von IT3, IT4 und T7 läuft.

## Ziel

1. **Blockweise Zerlegung:**
   - Zerlege t_λ bei beliebigem d_Ω über die Stabilisatorblöcke (R8 B.3, FP3).
   - Zeige, wenn möglich, für jeden Block B eine Schranke t_λ(B) ≤ f(δ_B, Struktur von B), wobei die Summe über die Blöcke höchstens d_Ω/4 ergibt. Hilfsweise eine Summe, die (9′) erfüllt.
   - Prüfe dafür, wie weit IT3 und AT5 für Blöcke mit δ_B ≥ 2 tragen. Gibt es für jeden Block eine Normalform des linken Nullraums wie FP5? Schließt IT3 dort ganze Typen von Blöcken aus, wie Grad 1 bei δ_B = 1?
2. **Kleinste neue Fälle:** Behandle zuerst d_Ω = 2: zwei Blöcke mit δ = 1 oder ein Block mit δ = 2. Gilt dort t_λ = 0 oder wenigstens t_λ ≤ 1 (also 4t_λ ≤ 2d_Ω + 2)? Sag, welche Teilfälle offen bleiben.
3. **Entscheidend ist das Wachstum:** Wenn ein Blocktyp beliebig oft vorkommen kann und dabei pro Stück mehr als δ_B/4 zu t_λ beiträgt, ist (9) in dieser Form falsch oder braucht weitere Kopplung. Dann ist das Ergebnis eine genaue Beschreibung dieses Blocktyps, möglichst mit einem Gegenmodell, das die vollen Ausgabeidentitäten erfüllt.
4. **Prüfstein:**
   - Antigravitys Charakteristik-2-Profile (H_λ ≠ 0, t_λ = 0) müssen zulässig bleiben.
   - Das echte Verfahren mit t_λ = t_all = κ_p = τ = 1 aus AG §3 auch: Es schließt t_λ ≤ cτ mit c < 1 aus (`versuche/V-R9-relativer-rangverlust.md`).

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-R9-relativer-rangverlust.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-K1-koszul-kette-untere-schranke.md`
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.3, §5, §6.1, §7
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/opus-gegenlesung-atomtest.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.1 bis B.5, C.1 bis C.3
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` §2, §3, §4
- `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md` §2.5, §2.6
- bei Bedarf `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1, §5.1

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-iteration.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: (9) bzw. (9′) im reinen d-Stratum hergeleitet, für welche Blocktypen; Gegenmodell gefunden; oder offen mit genauer Restlücke.
- Jeder Schritt mit Angabe, welche Gleichung (Brent, FE, SC, Symmetrie, T7) er benutzt. Rechnungen mit Code und Rohausgabe im Anhang.
