Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Dreipunkt-Lemma und Pilot-Chart für A₁₀ bei 2 ≠ 0

Gegenlesung eines Fable-Zusatzes durch eine andere Modellfamilie, danach die Vorbereitung des ersten Rechentests. Ergebnis als neue Datei `chatgpt-a10-pilot.md`; Justus legt sie ab. Die Gröbner-Rechnung selbst führst du nicht aus, wenn sie nicht in wenigen Minuten endet. Gesucht ist ein lauffähiges Programm, das ein anderes Modell ausführen kann.

## Lage

**übernommen (Quelle)** — Deine Reduktion von A₁₀ bei 2 ≠ 0 (`chatgpt-a10-ungerade.md`) hat Fable gegengelesen (`claude/fable-gegenlesung-a10.md`): Alles trägt, es bleiben die Zweige (u_Ω, dim D) = (8, 1) und (9, 0). Fable schlägt in §4.3 und §6.3 einen viel kleineren Pilot-Chart vor, mit 54 statt 141 Koordinaten. Grundlage ist ein neues Dreipunkt-Lemma: Trägt z_ω auf genau drei Blöcken, so sind die Blockanteile gemeinsame Eigenvektoren von T_P und N_P, und die Y-Steigungen sind durch den Ω-Rahmen festgelegt.

## Kontrollpunkte

1. **Dreipunkt-Lemma (Fable §4.3):** Trägt es? Prüfe besonders das Vorzeichen der Eigenwertformel. Fable hat es nur an vier Strassen-Verfahren kontrolliert. Gilt es in beiden Zweigen, D = 0 und D = Fk?
2. **Pilot-Chart (Fable §6.3):**
   - Ist der reguläre Dreipunkt-Chart (neun Zweierblöcke, ein Einerblock) ein zulässiger Teilfall deines Chartproblems?
   - Stimmt die Zählung von 69 bzw. 54 Koordinaten?
   - Welche Bedingungen fallen durch das Lemma weg, welche bleiben?
3. **Vorstufe, ausführen:** Zähle die Inzidenz- und Steigungsmuster des Pilot-Charts rein kombinatorisch auf, mit allen notwendigen Filtern aus deiner Arbeit und aus Fables Gegenlesung. Wie viele Muster bleiben? Lass jedes Muster fallen, das schon kombinatorisch scheitert. Skript mit Rohausgabe.
4. **Pilot-System:**
   - Schreib für die verbleibenden Muster das Polynomsystem als lauffähiges Programm, bevorzugt für Singular oder Macaulay2, sonst für SymPy.
   - Dazu: Rabinowitsch-Variable, Eichung, Charts der Nichtnullbedingungen und die Ausgabe einer Einheitsdarstellung, falls die Gröbnerbasis 1 enthält.
   - Gib an, welche Laufzeit du erwartest und woran man einen Abbruch erkennt.
   - Ein leerer Pilot-Chart schließt keinen Zweig aus. Sag genau, welchen Teilfall er ausschließen würde.
5. **Kleiner Testlauf:** Wenn ein Muster klein genug ist, lass es laufen und lege die Rohausgabe bei.

## Lies

- `erkundung/char2-allgemein/chatgpt-a10-ungerade.md` (deine Arbeit)
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a10.md` (ganz, mit Anhängen)
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` §2 bis §4 und §8
- `versuche/V-Q2-kleinstfall-strassen-bloecke.md` (Fable nennt ihn als möglicherweise berührt)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur oder trägt nicht. Für 3 bis 5: erreicht, teilweise erreicht oder nicht erreicht.
- Programme mit Rohausgabe im Anhang. Das Pilot-Programm als eigener Codeblock, der sich unverändert ausführen lässt.
