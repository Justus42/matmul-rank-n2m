Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an GPT 6.2 Astra (Codex): A₉ in Charakteristik 2, Zweig u_Ω = 7 mit ρ = 3

Modell: GPT 6.2 Astra über Codex, höchste Denkstufe. Ergebnisdatei: `erkundung/char2-allgemein/openrouter/astra-a9-rho3.md`, als Pull Request an `main`. Gleiche Frage wie `auftrag-fable-a9-rho3.md`; dieser Lauf hat keinen Text geliefert.

## Leseliste (nur diese Dateien)

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (ChatGPT, Hauptgrundlage)
- `erkundung/char2-allgemein/gegenlesung-b10-a9-claude.md`, nur §2 (Gegenlesung von Claude Code zu dieser Datei, mit Korrekturen)
- `erkundung/char2-allgemein/openrouter/astra-a-familie.md` (dein eigener früherer Text: Rangtest (A), (B), Inzidenzausschluss)
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`, §0, §1.3, §2 und §3 (Blocksystem, Begleitmatrix, Rangbedingung (26))

## Lage

Für A₉, also (3,0,0,0,1,3,0) bei m = 9 in Charakteristik 2, gilt u_Ω ≤ 7. Bei u_Ω = 7 ist D = Fk. Die ChatGPT-Datei unterscheidet nach ρ = dim⟨k, Tk, Nk⟩. Claude Code hat sie gegengelesen; alle Schritte tragen, mit kleinen Korrekturen. Zwei davon sind hier wichtig:
- **(C18):** Das Argument, dass Q kein Y-Blockpunkt ist, gilt nur bei ρ = 2.
- **Nebenbefund, nur über GF(8) gerechnet:** Vier Zweierblöcke an kollinearen Punkten spannen in Charakteristik 2 nur sieben Dimensionen.

## Frage

Bearbeite nur den Fall **ρ = 3 mit nicht kollinearem Träger K**. Hier gilt |K| ≥ 5, es gibt keine gemeinsame Nullstelle der Vektorquadrik (C14), und keine defekte Gerade hat eine Markierung. Die lokale Zählung lässt formal d_L = 0 zu (§6 der ChatGPT-Datei).

Schließe den Fall aus, oder benenne genau die Bedingung, die zum Ausschluss fehlt. Kandidaten aus §6 der ChatGPT-Datei:
- die globale Bedingung (C21) mit demselben Tripel (k_P, T_P k_P, N_P k_P) und demselben Faktor s_ω/n_ω(P) auf allen Blöcken von K;
- die Rangbedingung (26): Die z_ω-Projektionen spannen jedes X_P auf; ein Block außerhalb aller Rohgeraden ist ein Einerblock in K;
- die Eigenbasis aus §3.2 und §3.3 der A-Familie mit den quartischen Projektionen aus (C10).

Ein Ausschluss nur durch Markierungszählung genügt nicht. Prüfe die Schritte, auf die du dich stützt, selbst. Gibt es keinen Widerspruch, nenne die kleinste offene Teilfrage und, wenn möglich, eine exakte endliche Rechnung über GF(4) oder GF(8), die sie entscheidet. Führe solche Rechnungen aus, soweit Codex das erlaubt.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Deutsch, Notation wie in den Quellen. Skripte mit Code und Rohausgabe.
- Am Ende eine Bilanz: ausgeschlossen, offen, welche Schritte eine Gegenlesung brauchen.
- Commit-Betreff und PR-Titel ohne Ziffern, Zahlwörter und Urteil. Nur die Ergebnisdatei ändern.
