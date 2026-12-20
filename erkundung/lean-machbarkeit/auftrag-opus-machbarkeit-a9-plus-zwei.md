Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Lean-Machbarkeit für A₉ und Stapleton + 2

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/lean-machbarkeit/opus-machbarkeit-a9-plus-zwei.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Änderung unter `lean/`, keine Portierung, keine Subagenten, keine Fremdmodell-Anfragen.

**Ziel.** Nur eine Machbarkeits- und Aufwandsschätzung für zwei mögliche nächste Palomar-Einreichungen. Du schreibst keinen neuen Lean-Code.

**A. R(⟨3,2,9⟩) = 45 über jedem Körper.**
- Quelle: `erkundung/steigung-150-31/lean/paket-a9-o/RankNineAllO.lean` mit `bericht-a9-o.md`.
- Fragen:
  - Welche Dateien aus `erkundung/` und aus `lean/` braucht der Satz (Importkette)?
  - Baut das Paket heute gegen den Stand von `lean/` auf `main`? Darfst du lokal bauen, dann tu es. Sonst schätze anhand der Imports.
  - Gibt es `sorry`, zusätzliche Axiome oder Annahmen an die Charakteristik?
  - Was müsste zeichengleich portiert und was neu geschrieben werden (Aussagen-Datei, Lösungsdatei, Comparator-Konfiguration) nach dem Muster der Stufen 16 und 17?
  - Grobe Aufwandsschätzung in Sitzungen.

**B. Stapleton + 2: R(⟨n,p,m⟩) ≥ (n+p)m + n für n ≥ 4, p ≥ 3, m ≥ n, über jedem Körper.**
- Quelle: `erkundung/story/chatgpt-dg-aufrufe.md` (gegengelesen von Opus in PR 1572 und Neon in PR 1573). Vorhandenes Werkzeug: die Lean-Familie aus Stufe 17 (B-044, `lean/palomarPlusOne/` und die dort importierten Dateien).
- Fragen:
  - Welche Schritte des Prosabeweises sind durch vorhandene Lean-Sätze schon abgedeckt, welche fehlen?
  - Wo liegt der größte Formalisierungsaufwand?
  - Lohnt sich das als eigene Einreichung, oder eher als Ergänzung zu B-044?
  - Grobe Aufwandsschätzung in Sitzungen.

**Form.** Markdown auf Deutsch, Kurztabelle oben (Gegenstand, Machbar?, Aufwand, größtes Risiko), Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
