Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: C₁₂ über F₂ mit dem E₁₁-Hebel

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` (Regeln 5, 6, 9, 11).

## Lage

Über F₂ ist bei m = 12 nur noch das Profil C₁₂ (4,0,1,0,1,4,0) offen. A₁₂ ist ausgeschlossen und gegengelesen. Bei m = 11 hast du mit `erkundung/a10-a12/chatgpt-e11-f2-letzter-datensatz.md` den letzten E₁₁-Datensatz geschlossen. Dein Weg dort:
1. die lineare H-Relation;
2. die erste Fehlersyzygie;
3. drei binäre Rechtsformen;
4. die Projektion auf ⟨2,2,3⟩.

Zu C₁₂ liegt vor:
- **Astras Einengung** (`erkundung/a10-a12/codex-astra-e11-c12-f2.md`): k = 10 fällt; es bleiben (k_H, L) ∈ {(11, 20), (11, 21), (12, 23)}. Bei (11, 20) liegt die dreizehnte Syzygie auf HP₁, bei (11, 21) hat sie eine Komplementkomponente, bei (12, 23) gilt J = HP₁ mit einer quadratischen H-Relation.
- **Opus' Prüfung des Resttests** (`erkundung/a10-a12/opus-c12-resttest.md`): Astras Resttest ist korrekt, aber er ist das volle Problem und nicht rechenbar. Opus empfiehlt zuerst ein Strukturlemma, das die rechten Y-Zeilen an den Fano-Punkten in feste binäre Räume legt, nach dem Muster deines E₁₁-Ausschlusses, und danach eine kleine Projektion. Am nächsten liegt der Zweig u = 2 (|Ω| = 17, d_Ω = q_Ω = 1).
- **Weiteres Material:** `erkundung/chatgpt-m12-defektreduktion.md`.

## Frage (ein Ziel)

Trägt dein E₁₁-Hebel bei C₁₂? Schließe C₁₂ über F₂ aus, oder zeige genau, an welcher Stelle der Übertrag bricht.

Die Reihenfolge der Zweige wählst du selbst. Naheliegend ist u = 2 zuerst.

**Abbruchregel:** Nach etwa einer Stunde ohne vollständigen Ausschluss liefere die Tabelle der Zweige mit dem genauen Rest und hör dort auf.

## Lieferung

Ein Bericht als .md-Datei mit Kurztabelle oben. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen als ausführbarer Prüfer.
