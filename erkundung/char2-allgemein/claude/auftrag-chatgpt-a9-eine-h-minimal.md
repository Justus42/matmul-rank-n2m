Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: eine Defektgerade in der Minimallage von (5,4,1)

Ergebnis als neue Datei `chatgpt-a9-eine-h-minimal.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-ep5.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — EP2 und EP4 sind von Gemini gegengelesen. Claude Code hat dein System ED4 umgesetzt (`claudecode-a9-ed4.md`). Für eine einzige H ist nach Zählung eine Familie der Dimension 14 zu erwarten. Gefunden wurde in rund 3,5·10⁷ Kandidaten über GF(2⁴) bis GF(2⁸) keine einzige Lage. Wo die Blattbedingungen erfüllbar schienen, verschwand stets der u-Anteil am Zweierblock X. Das kann ein Modellfehler sein oder eine Identität.

## Ein Ziel

**Entscheide, ob schon eine einzige Defektgerade H mit Schritt 4 von ED4 in der Minimallage unverträglich ist.** Gemeint sind Z_H = Σ_P K_P/n_H(P) = A ⊗ ν_H und T_out Z_H = B ⊗ ν_H, mit den Blattbedingungen, a ≠ b und den gemeinsamen θ-Werten.

1. **Identität.** Folgt aus diesen Bedingungen, dass die Komponente von Z_H am X verschwindet oder eine andere Komponente, die nicht null sein darf? Gib die Herleitung oder den Grund, warum nicht.
2. **Folgerung.** Nur wenn Teilfrage 1 trägt: Ist die Minimallage damit ausgeschlossen, und für welche weiteren Lagen von (5,4,1) gilt dasselbe Argument?

**Abbruchregel:** Trägt Teilfrage 1 nicht, nenne einen expliziten Kandidaten für eine Lage mit einer H (symbolisch, keine Feldsuche) oder den genauen Grund, warum es keinen einfachen gibt. Keine Rechnung, keine Profilarbeit.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-ep5.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-endpunkte.md` (EP2, EP4)
- `erkundung/char2-allgemein/claude/claudecode-a9-ed4.md` (Tabelle und Befunde, ohne Code)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **hergeleitet (Prosa)**, **übernommen (Quelle)**, **offen**. Nicht „bewiesen“, „gelöst“, „beweisen“. Tabelle am Anfang. Charakteristik 2 markieren. Höchstens etwa 3 Seiten.
