Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung „13.3 ohne die 55 und die 60“

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Gegenstand

Zwei Dot-Berichte unter `erkundung/moonshots/3213-fanokern/` behaupten zusammen, dass die 13.3-Kette weder R_F₂(⟨3,2,11⟩) ≥ 55 noch R_F₂(⟨3,2,12⟩) ≥ 60 braucht. Sie stützt sich dann nur noch auf 59 und 54 über jedem Körper, die binären 45 und 50, Lemma S und die vorhandenen Fallbeweise für das Profil C₁₂.

1. `chatgpt-13-3-ohne-fuenfundfuenfzig.md` mit Prüfer unter `chatgpt-13-3-ohne-fuenfundfuenfzig/`. Er ist ein Atlas der Stellen, an denen die Kette diese Ränge nutzt. Er ersetzt die direkten Nutzungen der 55 und enthält den Summenrang-Satz S24.
2. `chatgpt-13-3-punktdirektheit.md`. Er enthält:
   - Satz P (der H-Raum vererbt sich bei einem Linienschnitt mit f(U) = 2);
   - den Schluss: der geerbte 59er gehört ausschließlich zum Profil C₁₂;
   - eine Abhängigkeitsprüfung der C₁₂-Fallbeweise unter `erkundung/a10-a12/`.

Beide sind ungeprüft und nicht gegengelesen. Wenn das trägt, hängt m = 13 nicht mehr an E₁₁ (11,21). Das ist die Aussage, die zu prüfen ist.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe vor allem:
- **Satz P (Punktdirektheit §1).**
  - Ist H_v^map isomorph zum H-Raum des bewegten Rahmens, also dim = n, und ist k_H richtig gelesen?
  - Gilt die Vererbung in beide Richtungen?
  - Hat der gewählte 59er wirklich die projizierte Auswertung (id⊗q)(S_v)?
- **§1.3 und §2.**
  - Ist der Quotient genau 59 lang und eine echte binäre Zerlegung?
  - Folgt aus DIM, Lemma F und 2g ≤ d+e bei n′ = 4 tatsächlich nur C₁₂?
  - Prüfe besonders den Ausschluss von B₁₂ (dim H′P₂ = 24 > 23).
- **§3 und §3.4, die Abhängigkeit der C₁₂-Fälle Nr. 1–8.**
  - Brauchen die tragenden Beweise wirklich weder die 55, noch die 60, noch die Nichtexistenz von E₁₁?
  - Folge in jedem Fall mindestens einem Rang-Eingang bis zur Quelle.
  - Prüfe die Ersetzungen: B4 → Punktsumme 18 (§3.2) und die Einsetzpreise mit Restbreite 2 und 9 (§3.3).
- **Atlas.**
  - PV §4 (54 + A₁₁ + |Ω| ≥ 14).
  - S24 (Rang F = 24).
  - Der 60er-Quotient in P3 §4.1 ohne die 60.
  - Lass `run.sh` des Atlas selbst laufen.

Lies die Gegenstände wörtlich. Sie zitieren Quellen mit Blob-IDs; vergleiche Stichproben mit dem Stand auf `main`. Rechne nur dort selbst, wo eine Aussage sonst nicht zu entscheiden ist. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.

Das Urteil je Prüfpunkt lautet: trägt, trägt mit Korrektur (welche) oder trägt nicht (warum). Am Ende steht ein Gesamturteil, ob die 13.3-Kette ohne die 55 und die 60 auskommt, und wenn nicht, welche Stelle fehlt.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Keine ausgeführten Beweise.

## Rahmen

- Abbruchregel: Rechenblöcke höchstens 30 Minuten, die ganze Gegenlesung höchstens vier Stunden. Ein Prüfpunkt, der bis dahin offen ist, bleibt offen und wird benannt.
- Lieferung: genau eine Datei `erkundung/moonshots/3213-fanokern/opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md`, dazu eigener Code und Ausgaben in einem gleichnamigen Ordner. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig von `main`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
