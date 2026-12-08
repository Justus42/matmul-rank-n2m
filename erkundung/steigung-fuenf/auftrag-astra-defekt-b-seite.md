Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Astra: Lässt sich der Defekt auf der B-Seite parken?

Modell: `openai/gpt-6.2-astra` über die Bridge (`ask_openrouter`, `batch: true`). Dateien aus dem Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Antwort als `erkundung/steigung-fuenf/openrouter/astra-defekt-b-seite.md`. Bezahlt; nur nach Freigabe der konkreten Anfrage durch Justus. Parallel: Fable zur Beweisrichtung (`auftrag-fable-gemeinsame-groesse.md`); dieser Auftrag nimmt bewusst die Gegenseite.

## Prompt

Du arbeitest an unteren Schranken für den Tensorrang R_K(⟨3,2,m⟩). Lies zuerst `begleitdatei-konik-rahmen.md`, besonders §7 und §8. Alles dort ist ungeprüfte Prosa verschiedener Modelle; nenne jede Stelle, auf der du aufbaust.

**Ein Ziel.** Prüfe von der Gegenseite, ob bei Δ_A = 0 der Überschuss ℓ − m dauerhaft durch Rang-zwei-B-Spalten (b₂ = Δ_B > 0) bezahlt werden kann, ohne dass eine Größe aus A- und B-Seite zugleich ihn sieht. Liefere das stärkste Argument für eine der beiden Seiten: einen Mechanismus, der Rahmen mit ℓ > m und b₂ > 0 zulässt, oder ein Hindernis.

Zwei Teilfragen:

1. **Struktur von T₆.** Alle dreißig exakten F₂-Sechserkerne haben denselben Schnitt J_Y der Dimension 2 über F₄, F₁₆, F₆₄, und zwar einen schon über F₂ definierten Raum T₆; HK-Kerne haben J_Y = 0. Erkläre T₆ aus den Blockgleichungen B_u C_t A_u = δ_{tu} I₂ und dem Ω-Netz: Welche Eigenschaft eines Kerns erzwingt J_Y ≠ 0, und ist sie mit ℓ > m verbunden oder unabhängig davon?
2. **Parken auf der B-Seite.** Nur wenn Teilfrage 1 eine Antwort gibt: Kann ein Rahmen mit [A, B] ≠ 0 (Rang-zwei-B_s) den Schnitt T₆ je Kopie mit wenigen Spalten auffangen, so dass auf direkten Summen von Kopien b₂ linear mit der Kopienzahl wächst, ℓ − m aber auch? Oder hindert die B-seitige Bilanz (ℓ_B = ℓ + b₂) das, sobald man die B-Seite selbst als Kern plus Rahmen liest?

**Abbruchregel.** Schließt Teilfrage 1 nicht, liefere den Zwischenstand und die genau fehlende Aussage. Keine numerische Suche, keine Kleinfall-Listen, keine Wiederholung der Wege aus Begleitdatei §5. Eine endliche Rechnung, die dein Argument prüfen könnte, nur genau aufschreiben.

**Form.** Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Am Anfang ein Urteil in drei Sätzen. Charakteristik 2 und |K| markieren, wo sie eingehen. Höchstens etwa 8 Seiten.

## Dateien

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- `erkundung/steigung-fuenf/claudecode-paartest-sechserkerne.md` (Messungen zu T₆)
