Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung der Frobenius-Koszul-Schranke

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `opus-gegenlesung-frobenius-koszul`.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md` (ChatGPT, Dot) mit Programmen unter `chatgpt-m15-frobenius-koszul/`. Kern ist §1: aus Lemma F die Untergrenze 3m ≤ dim SP₁, aus dem Kern der Multiplikation μ : T ⊗ P₁ → J ⊗ P₂ die Obergrenze dim SP₁ ≤ 6m − 3ρ + n = 3m + d + e − 2g, zusammen **2g ≤ d + e**. Nach §2 fallen damit 13.5, 13.7, 14.5, 14.9, 15.6, 15.12 und 15.17; bei m = 13 bliebe nur 13.3. §3 schließt vier weitere Fenster bei m = 15 aus.

Die Eingänge (`opus-binaerer-schritt-m10-12.md` §1.1–1.2, `chatgpt-restprofile-9-11.md` §0, Lemma F im Lean-Paket `paket-lemma-f`, die Profiltabelle in `chatgpt-f2-kubik-m12-15.md` §2) prüfst du an ihren Fundstellen nach, nicht deren eigene Herleitung.

## Teil 1: Urteil (zuerst und vollständig)

Für jeden Schritt: trägt, trägt mit Präzisierung, Lücke, falsch. Vor allem:
- die Kernbestimmung von μ: Hat der Kern höchstens Dimension n (für die Obergrenze nötig), und liegen alle Bilder wirklich im Kern von J ⊗ P₂ → SP₁?
- ob die Untergrenze 3m ≤ dim SP₁ ohne Fehlerfreiheit und ohne g = 0 gilt, wie behauptet;
- die DIM-Identitäten n = 3k + g + d + e, ρ = m + k + g bei s = 0 und die Einsetzung in die Profiltabelle (`profilecheck.py`);
- ob §3 (Fenster) nur übernommene Daten mit zwei neuen linearen Zählrestriktionen benutzt, und ob diese aus den genannten Quellen folgen.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte. Insbesondere: Ist die Schranke ein kleiner Lean-Gegenstand im Anschluss an `paket-lemma-f` und `paket-f2-rest`?

**Abbruchregel:** höchstens sechs Rechenblöcke.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-frobenius-koszul.md`, Gegenprüfer mit Ausgaben unter `opus-gegenlesung-frobenius-koszul/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
