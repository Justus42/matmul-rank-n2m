Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Astra: Konik-Rahmen auf Blocksummen, von der Gegenseite

Modell: `openai/gpt-6.2-astra` über die Bridge (`ask_openrouter`, `batch: true`). Dateien aus dem Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Antwort als `erkundung/steigung-fuenf/openrouter/astra-biorthogonalitaet.md`. Bezahlt; nur nach Freigabe der konkreten Anfrage durch Justus. Parallel läuft ein Fable-Auftrag zur Beweisrichtung (`auftrag-fable-biorthogonalitaet.md`); dieser Auftrag nimmt bewusst die Gegenseite.

## Prompt

Du arbeitest an einem Forschungsprojekt zu unteren Schranken für den Tensorrang R_K(⟨3,2,m⟩). Die Begleitdatei `begleitdatei-konik-rahmen.md` fasst Problem, Begriffe und gescheiterte Wege zusammen; lies sie zuerst. Alles ist ungeprüfte Prosa verschiedener Modelle; nenne jede Stelle, auf der du aufbaust.

**Lage.** Kandidat K₀ sagt: Trägt ein exakter Blockkern einen Konik-Rahmen, so gilt ℓ ≤ m. Ein Gegenbeispiel über einem Körper K wäre ein Verfahren der Länge < 5m für ⟨3,2,m⟩ über K. Der Kern m = 24, ℓ = 25 (vier Sechserkerne plus ein Rang-zwei-Paar) erfüllt alle Blockgleichungen. Über F₂ trägt er keinen Rahmen, über F₄ ist es offen. Die Lokalisierung von Rahmen auf direkten Summen fehlt am Lemma (LR).

**Ein Ziel.** Prüfe K₀ von der Gegenseite: Gibt es einen Grund, warum ein Rahmen auf einer Blocksumme mit ℓ > m über einem hinreichend großen Körper existieren könnte? Oder gibt es eine Invariante, die das verhindert? Liefere das stärkste Argument für eine der beiden Seiten.

Zwei Teilfragen:

1. **(LR) für exakte Blockkerne.** Kann ein Rahmen auf einer direkten Summe zweier exakter Blockkerne durch gemischte Paare weniger kosten als zwei lokale Rahmen? Gesucht ist ein Gegenbeispiel-Prinzip, also ein Mechanismus wie bei Shitovs Gegenbeispiel zur Direktsummen-Vermutung, der hier greifen könnte. Oder ein Grund, warum die Blockgleichungen (B_u C_t A_u = δ_{tu} I₂) und die Konikbindung (ii) das verhindern.
2. **Der Kern m = 24, ℓ = 25.** Nur wenn Teilfrage 1 ein Prinzip liefert: Was müsste ein Rahmen auf diesem Kern über F₄ oder einem größeren Körper leisten, insbesondere am angebauten Rang-zwei-Paar und am Rest der Dimension 6? Gibt es einen Grund, warum er bei wachsendem |K| eher existiert oder eher nicht?

**Abbruchregel.** Schließt Teilfrage 1 nicht, liefere den Zwischenstand und die genau fehlende Aussage. Keine numerische Suche, keine Kleinfall-Listen, keine Wiederholung der Wege aus Begleitdatei §5. Eine endliche Rechnung, die dein Argument prüfen könnte, nur genau aufschreiben.

**Form.** Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Am Anfang ein Urteil in drei Sätzen. Charakteristik 2 und |K| markieren, wo sie eingehen. Höchstens etwa 8 Seiten.

## Dateien

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md`
- `erkundung/steigung-fuenf/claudecode-kern-24-f4.md`
- `erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md`
