Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Gegenlesung π′ = 4, Teil Zählung (lokale Labelmodelle und Schlüsselkapazität)

**Auftragsnummer:** `gegenlesung-13-3-pi-vier-zaehlung`. **An:** Claude Code, Opus 5.5, Effort high. Eine einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Lies zuerst `CLAUDE.md` und `versuche/`. Höchstens vier Rechenblöcke zu je 30 Minuten.

**Ergebnis:** `erkundung/moonshots/3213-fanokern/gegenlesung-13-3-pi-vier-zaehlung.md` mit Programmen in `gegenlesung-13-3-pi-vier-zaehlung/`. Eigener Zweig, Pull Request an `main`. Der Titel ist die Auftragsnummer ohne Ziffern und Zahlwörter, ohne Urteil.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Nach vier Berichten von Dot (ChatGPT) ist das Register von Profil 13.3 bei π′ = 4 leer. Die Berichte sind nicht gegengelesen:

| Kürzel | Datei | Inhalt |
|---|---|---|
| K14 | `chatgpt-13-3-klasse-siebensiebensieben.md` | Fables Klasse 14 |
| E13 | `chatgpt-13-3-klassen-elf-bis-dreizehn.md` | Klassen 11, 12, Einengung von 13 |
| K13 | `chatgpt-13-3-klasse-dreizehn-schnitt.md` | Rest von Klasse 13 |
| F5 | `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md` | Klassen 1 bis 10 |

Gegengelesen und hier vorausgesetzt sind:
- Fables Klassenraum und Klassentabelle (`fable-13-3-rest.md`, gegengelesen in `gegenlesung-fable-13-3-rest.md`);
- die Werkzeuge zu π′ = 4 (`gegenlesung-13-3-pi-vier-werkzeuge.md`).

Diese Gegenlesung prüft den **Zählteil** der Kette. Er allein trägt die Ausschlüsse der Klassen 1 bis 6, 8, 11 und 12 sowie die Vorfilter vor den Strukturargumenten. Den Strukturteil (Keil, Auswertungsträger, Elf-Spalten-Normalform) prüft eine parallele Sitzung (`auftrag-gegenlesung-13-3-pi-vier-struktur.md`).

## Zu prüfen

1. **Label-Direktheit** (E13 §1.1, F5 §0): Bei t = 2 erzwingt ein einfacher Vertreter t_i = 0 oder P = P_i. Gilt das auch für die starre Fünferfarbe und für (7,6), (8,6)? Sind alle lokal erlaubten Labels wirklich vorhanden?
2. **Lokales Modell mit einer, zwei oder drei Rechtsrelationen** (K14 §2, E13 §§1.2–1.3, F5 §1): Normalform, die Bedingungen (D1)/(D2) bzw. (1)/(2) und der DP mit Maskenschnitt. Prüfe besonders:
   - Ist die Zustandsidentifikation korrekt?
   - Ist die Erweiterung auf eine zusätzliche reine Relation vollständig, also (11,10,0), (10,9,0), (9,8,1), (8,7,1)?
   - Stimmt die Einschränkung auf d = β − w ∈ {0, 1}?
3. **Labelunabhängigkeit bei fester Linksmatrix** (E13 §4.1, F5 §0): das Austauschargument mit maximalem κ₀ und die daraus folgende Kapazität C(K_all) ≥ 16 − κ₀ ≥ 8.
4. **Querkanäle und Außengeradensatz** (E13 §4.2, F5 §2): Schranke μ_c = max(0, 16 + β_c − 3w_c), Quotientenkoordinaten bei t = 0, 1, 2, Lockerung bei gleichen Paketpunkten.
5. **Farbreihenfolge und Registerzuordnung:** Deckt die kanonische Reihenfolge mit Rückpermutation wirklich jede geordnete Signatur? Fehlt kein t-Muster aus Fables Tabelle?

## Unabhängige Nachrechnung

Schreibe **eigene** Programme, ohne Dots Code zu übernehmen. Sie sollen für jede der 14 Klassen und jedes t-Muster die lokalen Punkt-/Labelmengen berechnen, und zwar direkt durch Aufzählung von Tensorbasen oder einen eigenen DP. Daraus sollen sie die großzügige Schlüsselmenge K_all, die Kapazität C und den Quer-/Außentest bestimmen.

Vergleiche mit F5 §2 (Tabelle der Modellzahlen, max. C, C ≥ 8, nach Quer-/Außentest) und E13 §§2–3. Abweichungen in Modellzahlen sind nur dann ein Befund, wenn sie das Ergebnis „bleibt“/„fällt“ einer Klasse ändern; dann aber ausdrücklich.

## Form

- **Teil 1, Urteil (zuerst und vollständig):** je Prüfpunkt „trägt“, „trägt mit Präzisierung“ oder „Lücke“, mit Fundstelle. Am Ende ein Satz: welche Klassen fallen nach deiner Prüfung allein durch den Zählteil.
- **Teil 2, Was sich ergibt:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.
- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Keine Statuswörter außer „vermutet“.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`. Gescheiterte Ansätze kommen nach `versuche/`.
