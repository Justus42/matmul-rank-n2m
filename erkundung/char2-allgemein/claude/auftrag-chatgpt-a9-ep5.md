Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Rang der Steigungsdifferenzen (EP5)

Ergebnis als neue Datei `chatgpt-a9-ep5.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-endpunkte.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Dein EK3 ist von Gemini gegengelesen und trägt; EP1–EP4 werden parallel gegengelesen. Offen ist EP5 in der kleinsten (5,4,1)-Lage: rang D_* ≤ 1 mit Zeilen in Fg ist notwendig, D_j(P) = s_j/n_{H_j}(P) · [l_j(P) + n_E(P)/(α_{H_j} θ_P)].

## Ein Ziel

**Zeige rang D_* ≥ 2 oder eine Zeile von D_* außerhalb Fg.**

1. **Struktur von D_j.** Schreibe D_j(P) als Funktion des Punktes P (Linearformen l_j, n_E, n_{H_j}, Wert θ_P). Welche Punkte haben denselben θ (die drei Blätter, die Punkte am X)? Gibt es schon zwischen zwei Punkten mit gleichem θ eine Differenz, die nicht in Fg liegt?
2. **Rang.** Nur wenn Teilfrage 1 nicht direkt schließt: Kann rang D_* ≤ 1 mit Zeilen in Fg bei kubisch unisolventen Normalen, verschiedenen Punkten und g aus EP2 überhaupt gelten? Beachte, dass g selbst von den Paarzeilen abhängt.

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere die explizite Form von D_* als kleinstes Rechensystem (Unbekannte, Normierungen, Bedingung), so dass es über kleinen Körpern geprüft werden kann, und beginne Teilfrage 2 nur mit klarem Ansatz. Keine anderen Lagen, keine Profilarbeit.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-endpunkte.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-ein-e-kopplung.md` (EK3, EK4)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (RS1, RS3–RS5)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`, `claudecode-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Marken **hergeleitet (Prosa)**, **übernommen (Quelle)**, **offen**. Nicht „bewiesen“, „gelöst“, „beweisen“.
- Tabelle am Anfang: Schritt, Schluss ja/nein, gebrauchte Bedingung.
- Charakteristik 2 markieren. Höchstens etwa 3 Seiten.
