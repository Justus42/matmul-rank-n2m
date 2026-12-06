Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Kernmodell mit Relationsfilter Z7 für die Dreipunkt-Familie von A₁₀

Ergebnis als neue Datei `chatgpt-a10-z7-kern.md`; Justus legt sie ab.

## Lage

**übernommen (Quelle)** — Deine Arbeit `chatgpt-a10-dreipunkt-kern.md` zeigt:
- Das Kernmodell K(n) ist für n = 11 bis 14 nicht leer. Du hast je ein Blatt angegeben.
- Der Relationsfilter Z7 schließt diese vier Blätter durch Trägerabbau wieder aus (§1.7, §4.1, Anhang C).
- Offen ist, ob K(n) zusammen mit Z7 für alle n leer ist. Dafür müssen freiwillige zusätzliche h-Gleichheiten mitbedacht werden (§4.1, „offen“).
- Drei Doppelgeraden-Teilfälle für n = 13 endeten am Zeitlimit von fünf Sekunden (§3.3).

Im Begleitchat liefen deine Programme mit derselben Ausgabe. Eine Gegenlesung von Z7, Lemma D und Z6 durch ein anderes Modell läuft parallel. Setze diese Schritte hier als gegeben voraus und kennzeichne sie als übernommen.

## Aufgaben

1. **Z7 in kombinatorischer Form.** Formuliere die stärkste rein kombinatorische notwendige Bedingung, die aus Z7 folgt. Das Peeling aus §1.7 ist die Mindestfassung. Prüfe, ob die lokale Rangzählung aus §5 die Bedingung verschärft: Skalarblöcke mit drei aktiven Richtungen erzwingen proportionale Funktionale, ein gemeinsamer Relationsraum der Dimension mindestens zwei wird verlangt. Begründe jede Regel und trenne sie von Vermutungen.
2. **Vollständige Suche K(n) + Z7 für n = 11 bis 14.**
   - **Umfang:** alle Inzidenz- und Gleichheitsblätter, nicht nur das erste. Einfache Rohgeraden und die nach Lemma D möglichen Doppelgeraden gehören dazu.
   - **Freiwillige h-Gleichheiten:** Für jedes Blatt alle zulässigen zusätzlichen h-Gleichheiten. Eine Klasse hat höchstens zwei Stellen, nie zwei auf derselben Rohgeraden, und die übrigen Regeln aus K3 und K4 gelten weiter. Danach der Filter aus Aufgabe 1.
   - **Laufzeit:** Symmetriereduktion ist erwünscht. Jeder Lauf höchstens 30 Minuten. Ein Zeitlimit ist kein Ausschluss; gib die offenen Zweige genau an.
   - **Überlebt ein Blatt,** gib es vollständig an: Inzidenzen, Wurzelpaare, h-Klassen und Restträger. Es ist dann ein Kandidat für eine geometrische Prüfung, keine Realisierung.
3. **Die drei offenen n = 13-Teilfälle** ((c, k) = (2, 3), (3, 2), (3, 3)) im Modell K(13) ohne Z7 zu Ende rechnen, mit einer Laufzeitgrenze, die zum Abschluss reicht.
4. **K₀ bei n = 13 und 14.** Lässt sich K₀ = 0 dort herleiten? Wenn nicht: Welche Regeln von K(n) fallen bei dim K₀ = 1 weg (§2.2, Zusatz zu (g))?
5. **Bilanz.** Ist die reguläre Dreipunkt-Familie ohne Rohgeraden durch P_* unter Z7 leer, teilweise leer oder nicht leer? Welche Eingänge trägt das Urteil?

## Lies

- `erkundung/char2-allgemein/chatgpt-a10-dreipunkt-kern.md` (deine Arbeit, ganz)
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a10-pilot.md` §6 und §7
- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` §2 und §3 (U (7), (9), (17))

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Skripte vollständig mit Rohausgabe im Anhang.
- Am Ende der Kernsatz mit Z7 in eigenständiger Form, ohne Projektnotation, sodass ein anderes Modell ihn ohne die übrigen Dateien angreifen kann.

## Nachtrag nach der Opus-Gegenlesung

**übernommen (Quelle)** — `claude/opus-gegenlesung-a10-kern.md` §2 trägt Z7 und korrigiert das Peeling an zwei Stellen:
- Schon bei höchstens zwei aktiven Stellen ist ein Relationsraum der Dimension mindestens zwei ausgeschlossen, denn jedes v_ω ist ungleich null. Erst ab drei aktiven Stellen bleibt etwas zu prüfen.
- Mit nicht festgelegten h-Klassen ist das Peeling nicht monoton. Gültig sind nur zwei Formen: alle zulässigen Klassenergänzungen durchlaufen, oder das klassenfreie Peeling aus Opus §2.2.

Verwende in Aufgabe 2 eine dieser beiden Formen mit der Schwelle „höchstens zwei aktive Stellen“. Lies dazu Opus §2.
