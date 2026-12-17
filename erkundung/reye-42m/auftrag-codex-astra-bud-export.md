Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): Bud-Export der Satz-A-Verfahren

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15).

## Ausgangslage

Perminov (arXiv:2606.02480v2, §§2.5–2.6 und §3.3) baut mit dem „Serendipitous Product“ größere Verfahren aus kleinen: Teilen Produkte eines Verfahrens paarweise einen Faktor („Buds“, etwa 24⟨1,1,2⟩ + 3⟨1,1,1⟩ beim 51er für ⟨2,4,8⟩), so spart das Produkt mit einem kleinen Verfahren Multiplikationen; so wird ⟨4,8,8⟩ von 204 auf 180 gedrückt.

Unsere Satz-A-Verfahren haben eine Paarstruktur: zu jeder Rang-1-Basismatrix zwei Produkte. Dot hat am 45er gezeigt, dass die beiden Produkte eines Paares den Anteil X_j* der dualen Basis teilen, die vollständigen Ausgabematrizen aber um einen Korrekturterm verschieden sind (`erkundung/reye-42m/chatgpt-katalog-45er.md` §2). Ob das Buds im Sinne Perminovs sind, ist offen.

## Lies

- Perminov, arXiv:2606.02480v2, §§2.5–2.6 und §3.3
- `erkundung/reye-42m/chatgpt-katalog-45er.md` §2
- `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3.md` §§2, 6 (Satz A_n)
- Verfahren: `erkundung/steigung-fuenf/pappus/claude/fable-pappus-p3/reye_4x2x14_r89_q.json`, `erkundung/reye-42m/codex-astra-reye-127/reye_4x2x17_r108_q.json` und die Reye-Verfahren dort, die ⟨3,2,m⟩-Bausteine unter `erkundung/katalog-export/bausteine/`
- Gemini-Ideen: `erkundung/reye-42m/gemini-ideen.md`, Abschnitt zum Serendipitous Product

## Aufgabe

Finde heraus, ob die Paarstruktur unserer Satz-A-Verfahren für Perminovs Serendipitous Product nutzbar ist, und ob das irgendwo einen Wert unter dem Katalog gibt. Den Weg wählst du. Naheliegende Schritte, keiner ist Pflicht:

- die Bud-Struktur der Verfahren genau bestimmen, auch nach Äquivalenztransformationen (Sandwiching, Umordnen der Paare);
- das Serendipitous Product mit kleinen Verfahren wie ⟨2,2,1:4⟩ auf Zielformate anwenden, etwa ⟨4,4,14⟩, ⟨4,8,14⟩, ⟨3,6,16⟩, und die Werte mit dem Lille-Katalog und Perminovs `docs/ranks.md` vergleichen;
- prüfen, ob sich die Paare so umbauen lassen, dass sie echte Buds werden, ohne die Länge zu erhöhen.

Ein Fund zählt nur als ausgeschriebenes Verfahren mit null verletzten Brent-Gleichungen, geprüft mit einem eigenen Prüfer, der nur die Datei liest. Nenne die Charakteristiken, für die es gilt.

## Rahmen

- Rechnen erwünscht, in Blöcken zu je höchstens 30 Minuten, höchstens vier. Kein Lean.
- Hast du kein Netz, nenne die Katalogwerte, die du gebraucht hättest, statt sie zu raten.
- Gescheiterte Wege kommen in einen eigenen Abschnitt.
- Keine fremden Dateien ändern.

## Form

Schreibe `erkundung/reye-42m/codex-astra-bud-export.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main`. Der Titel enthält kein Urteil und keine Zahlen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen, jede markiert als „hergeleitet“, „übernommen (Quelle)“, „vermutet“, „Rechnung“ oder „offen“. Programme und Verfahrensdateien unter `erkundung/reye-42m/codex-astra-bud-export/` in denselben Pull Request.
