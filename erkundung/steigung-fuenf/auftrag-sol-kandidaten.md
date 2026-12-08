Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Sol: Kandidaten für die gesuchte Größe, in der Breite

Modell: `openai/gpt-6.2-sol` über die Bridge (`ask_openrouter`, `batch: true`). Dateien aus dem Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Antwort als `erkundung/steigung-fuenf/openrouter/sol-kandidaten.md`. Bezahlt; nur nach Freigabe der konkreten Anfrage durch Justus. Parallel: Fable (Beweisrichtung) und Astra (Gegenseite); dieser Auftrag sucht in der Breite und in der Literatur.

## Prompt

Du arbeitest an unteren Schranken für den Tensorrang R_K(⟨3,2,m⟩). Lies zuerst `begleitdatei-konik-rahmen.md`, besonders §5, §7 und §8. Alles dort ist ungeprüfte Prosa verschiedener Modelle.

**Ein Ziel.** Liste Kandidaten für die Größe Φ aus §8 und siebe sie. Gesucht sind Ideen, keine Beweise.

Zwei Teilfragen:

1. **Kandidatenliste.** Nenne sechs bis zehn Kandidaten, aus der Literatur zu unteren Rangschranken (etwa Substitutionsmethode, Koszul-Abflachungen, Apolarität, Klassifikation optimaler Verfahren für kleine Formate, Arbeiten zu ⟨2,2,n⟩ und ⟨3,2,m⟩) oder aus der Struktur in §7 (Paarsummen, Begleitoperator T, Kommutator [A, B], B-seitige Konikschar). Prüfe jeden gegen vier Filter: (a) null bei HK-Verfahren, (b) wächst mit ℓ − m, (c) nicht grenzrangfest, (d) nicht nur von Summenräumen abhängig. Gib je Kandidat eine Zeile Definition, das Urteil je Filter (erfüllt, verletzt, unklar) mit einem Satz Begründung, und eine endliche Rechnung, die den unklaren Filter an HK5 oder am Sechserkern entscheiden würde.
2. **Quelle zu Hopcroft–Kerr über F₂.** Ein Modell erinnert sich, dass Hopcroft und Kerr (1971) für ⟨3,2,m⟩ über F₂ die untere Schranke 5m zeigen. Stimmt das? Nenne genau, was die Arbeit für p×2 mal 2×n über F₂ beweist, mit Satznummer, und ob das Argument körperunabhängig ist. Weißt du es nicht sicher, schreibe das; erfinde keine Zitate.

**Abbruchregel.** Bei Teilfrage 1 lieber weniger Kandidaten mit ehrlichem „unklar“ als mehr mit geratenen Urteilen. Keine Wiederholung der Wege aus Begleitdatei §5.

**Form.** Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Kandidaten als Tabelle. Höchstens etwa 5 Seiten.

## Dateien

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
