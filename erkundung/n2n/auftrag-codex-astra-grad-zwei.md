Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra 6.3, medium): Polynommodell bei Grad 2 entscheiden

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: aktueller `main`; nenne den Commit im Bericht.

**Lies nur:**
- `erkundung/fable-grundfragen.md` §3.6 und §3.7 (Modell und die gesuchte fehlende Bedingung)
- `erkundung/n2n/chatgpt-zweite-familie.md` (Grad 1: das Modell ergänzt sich zu echten Zerlegungen, mit Prüfprogramm)
- `erkundung/n2n/chatgpt-grad-zwei.md` (Grad 2: Lemma 1, Satz 2, (Q4), (Q4+), der exakte Test (Exact62) in §5)
- `erkundung/n2n/antigravity-gegenlesung-grad-zwei.md` (Gegenlesung; reparierte Fassung von (V))
- `erkundung/n2n/chatgpt-grad-zwei-vierte-gleichung.md` (vierte Gleichung: (E4), (RE4), (S4), (Z2))
- `erkundung/n2n/antigravity-gegenlesung-vierte-gleichung.md` (Gegenlesung von §4 und §5 der vierten Gleichung)
- `erkundung/n2n/begleitchat-lesenotiz-grad-zwei.md`
- vorhandene Programme unter `erkundung/grundfragen-programme/`, soweit nützlich
Nicht lesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`.

**Ziel:** Lässt sich Fables Polynommodell für n = 4, Grad D = 2 (m = 10, Länge 62) zu einer echten Zerlegung von ⟨4,2,10⟩ ergänzen, oder nicht? Zwei Runden Prosa haben nur notwendige Bedingungen gebracht; es fehlt nach ChatGPTs eigener Einschätzung ein Argument über die Produkte mit A statt mit C. Den Weg wählst du selbst, Rechnung und Beweis dürfen sich abwechseln. Ein Vorschlag:
1. Aufwärmfall n = 3, D = 2 (⟨3,2,6⟩, Länge 30) nach Fables Tabelle: ergänzt sich das Modell dort? Mit dem exakten linearen Test (Exact) aus §5 des Grad-2-Berichts in der Form für n = 3, über ℚ oder einem genannten Primkörper. Das zeigt, wie eine Lösung oder die Hürde bei Grad 2 aussieht.
2. n = 4, D = 2: strukturierte Kandidaten, die die bekannten notwendigen Bedingungen erfüllen, mit (Exact62) exakt testen.
3. Das Ergebnis in eine Aussage umsetzen: eine Zerlegung oder eine benannte, beweisbare Bedingung, an der es scheitert.

**Was als Fund gilt:** Nur eine Zerlegung mit expliziten Faktoren, exakt über ℚ (oder einem genannten Körper) an allen Basispaaren der Matrixmultiplikation geprüft, mit Prüfprogramm im PR. Ohne diese Prüfung ist nichts gefunden.

**Regeln:**
- Neue Dateien nur unter `erkundung/n2n/grad-zwei-astra/` (Bericht `bericht.md`, Programme, gegebenenfalls Faktoren als JSON). Sonst nichts im Repo ändern.
- Keine allgemeine Flip-Graph- oder SAT-Suche über beliebige Zerlegungen (im Projekt gesperrt); Suche nur innerhalb des Modells und seiner Struktur.
- Rechenblöcke höchstens 30 Minuten, insgesamt höchstens zwei.
- Bericht auf Deutsch, Code englisch. Erste Zeile des Berichts „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst. Absätze markiert als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“; nie „bewiesen“ oder „gelöst“.
- Keine Kontaktaufnahme, keine Einreichung, keine Pull Requests an fremde Repos.

**Abbruchregel:** Nach zwei Rechenblöcken oder wenn Schritt 1 eine klare Hürde zeigt, die Schritt 2 offensichtlich ebenfalls trifft: Zwischenstand berichten und aufhören.

**Form:** Eigener Zweig von `main`, Pull Request an `main`, Titel ohne Ziffern und ohne Urteil. Im PR-Text: Ergebnis in drei Sätzen und die Laufzeiten der Rechenblöcke.
