Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: ein einheitlicher Hebel für Spektralklassen mit Korang zwei und drei bei A₉

Modell: `claude-fable-5-2` über die Bridge (`ask_claude`, Batch), Denkstufe high, Ausgabe bis 128.000 Tokens. Dateien aus dem Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Antwort als `claude/fable-a9-einheitlicher-hebel.md`.

## Prompt

Du arbeitest an einem Forschungsprojekt zur unteren Schranke für den Tensorrang von ⟨3,2,9⟩ in Charakteristik 2. Alle Dateien im Anhang sind ungeprüfte Prosa verschiedener Modelle. Nichts darin gilt als gegeben; wo du darauf aufbaust, nenne die Stelle.

**Lage.** Im offenen Fall A₉ (u_Ω = 7, dim D = 1) sind die Spektralprofile die Multimengen von Paaren (δ_β, m_β) mit Σδ = 11, Σm = 34, m_β ≥ 3δ_β und Schlupf Σ(m_β − 3δ_β) = 1 (`chatgpt-a9-profile.md`). Eine gesättigte Klasse (4,12) ist ausgeschlossen (`chatgpt-a9-korang-vier.md`, gegengelesen in `opus-gegenlesung-a9-korang-vier.md`): Dort liegt der ganze Ω-Lift K_β im Eigenraum E_β, jeder Ω-Pfad wird an genau einem Block lokalisiert, und das Bild von M(β) hat nur Rang fünf, zu wenig für zehn Geraden. Übrig sind 52 Profile. Für Klassen mit Korang drei und zwei gilt K_β ⊆ E_β nicht, und die Kapazitätsrechnung reicht nicht. Die Berichte `chatgpt-a9-korang-drei.md` und `chatgpt-a9-schlupftraeger.md` sammeln Bedingungen (KD1) bis (KD16) und (ST1) bis (ST9), schließen aber nichts aus und verzweigen in viele Teilfälle.

**Ein Ziel.** Finde ein Argument, das gesättigte Klassen mit Korang zwei oder drei einheitlich ausschließt, statt Teilfall für Teilfall. Oder zeige an einer lokal widerspruchsfreien Konfiguration, warum ein solches Zählargument nicht existieren kann, und benenne, welche zusätzliche globale Kopplung nötig wäre.

Zwei Teilfragen:

1. **Alle Klassen zugleich.** Jeder Ω-Pfad z_L hat für jeden Spektralwert β einen Zielpunkt P_L(β) = [βa_L + b_L] auf L, injektiv in β. Die 34 Y-Stellen verteilen sich auf die Klassen, die Fehlerräume Q_β = im M(β) ∩ V_∞ haben Dimension 8 − (m_β − δ_β), und die Korangräume H_β schneiden sich paarweise in null (KD14). Gibt eine Abrechnung über alle Klassen gemeinsam, also über alle β, alle zehn Geraden und die Blockzerlegung von V, einen Widerspruch, sobald eine gesättigte Klasse mit δ ≥ 2 vorkommt? Beachte, dass die Klassen mit δ = 1 im bearbeiteten Profil 10 × (1,3) + 1 × (1,4) eigene, noch offene Schwierigkeiten haben; das Ziel ist hier nur δ ≥ 2.
2. **Grenze.** Schließt Teilfrage 1 nicht: Was ist die kleinste globale Bedingung, die zu den vorhandenen hinzukommen müsste? Ist die lokale Kontrollfamilie in `chatgpt-a9-schlupftraeger.md` §1.5 ein Hinweis, dass die Brent-Ausgabegleichungen gebraucht werden?

**Abbruchregel.** Schließt Teilfrage 1 nicht in wenigen Schritten, liefere den Zwischenstand und Teilfrage 2. Kein Angriff auf das Profil 10 × (1,3) + 1 × (1,4) oder auf ρ = 3 selbst. Keine numerische Suche.

**Form.** Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Am Anfang ein Urteil in drei Sätzen. Charakteristik-2-Stellen markieren. Höchstens etwa 10 Seiten. **Beginne mit dem Schreiben der Antwort, bevor du lange nachdenkst, und schreibe einen Zwischenstand, wenn du merkst, dass ein Weg nicht schließt** – ein früherer Lauf hat das ganze Budget zum Denken verbraucht und keinen Text geliefert.

## Dateien

- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md`
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-drei.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-schlupftraeger.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md`
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md`
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md`

Zusammen etwa 225.000 Zeichen, unter der Grenze der Bridge von 400.000.
