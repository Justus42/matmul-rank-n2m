Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Gegenlesung π′ = 4, Teil Struktur (Keil, Auswertungsträger, Elf-Spalten-Normalform)

**Auftragsnummer:** `gegenlesung-13-3-pi-vier-struktur`. **An:** Claude Code, Opus 5.5, Effort high. Eine einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Lies zuerst `CLAUDE.md` und `versuche/`. Höchstens vier Rechenblöcke zu je 30 Minuten.

**Ergebnis:** `erkundung/moonshots/3213-fanokern/gegenlesung-13-3-pi-vier-struktur.md` mit Programmen in `gegenlesung-13-3-pi-vier-struktur/`. Eigener Zweig, Pull Request an `main`. Der Titel ist die Auftragsnummer ohne Ziffern und Zahlwörter, ohne Urteil.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Nach vier Berichten von Dot (ChatGPT) ist das Register von Profil 13.3 bei π′ = 4 leer. Die Berichte sind nicht gegengelesen:

| Kürzel | Datei | Inhalt |
|---|---|---|
| K14 | `chatgpt-13-3-klasse-siebensiebensieben.md` | Fables Klasse 14 |
| E13 | `chatgpt-13-3-klassen-elf-bis-dreizehn.md` | Klassen 11, 12, Einengung von 13 |
| K13 | `chatgpt-13-3-klasse-dreizehn-schnitt.md` | Rest von Klasse 13 |
| F5 | `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md` | Klassen 1 bis 10 |

Gegengelesen und hier vorausgesetzt sind:
- Fables Klassenraum (`gegenlesung-fable-13-3-rest.md`);
- die Werkzeuge zu π′ = 4, darunter gemeinsamer Keil, Normalenpunkt, Binärzweig bei β_max ≤ 8 und Kontraktion (`gegenlesung-13-3-pi-vier-werkzeuge.md`).

Diese Gegenlesung prüft den **Strukturteil** der Kette. Er trägt die Ausschlüsse der Klassen 7, 9, 10, 13 und 14. Den Zählteil (lokale Labelmodelle, Schlüsselkapazität, Querkanäle) prüft eine parallele Sitzung (`auftrag-gegenlesung-13-3-pi-vier-zaehlung.md`); dessen Ergebnisse darfst du als Eingang behandeln.

## Zu prüfen

1. **Klasse 14** (K14 §§3–5): Die Schlüsselzählung bei t = 2. Im Muster (1,1,1) die Keilabbildung auf einer binären Normalengeraden, über den Querquotienten aus Fables Satz 1. Daraus σ = 0 und der Ausschluss.
2. **Normalenmodelle und gemeinsamer Träger** (E13 §3, F5 §3): Das Normalensystem besteht genau aus (0,0) und (P₁∧U, P₂∧U). Für Klasse 7 mit β_max = 9 der eigene Schluss auf σ ≠ 0 über Lemma S (f₁ ≤ 1).
3. **Direktheit der Farbhüllen** (K13 §1, F5 §5): Der Koeffizientenvergleich der binären Labeltupel in σ(t₀) + zσ(t₁) + (1+z)σ(t₂) = 0 über F = F₂(z). Daraus dim D′ ≥ 21 auf X/S.
4. **Drei Konstanten und ein beweglicher Generator** (K13 §2, F5 §4.1): binäre Urbilder φ₀, φ₁ und die F-Basis von H_v.
5. **Auswertungsträger** (K13 §3.1, F5 §4.2): K13 benutzt gemeinsame Paketwerte. F5 ersetzt das durch eine Spannrechnung über alle lokal möglichen Rollen. Prüfe, dass die Linearkombination unabhängig von h ist und für jede wirkliche Basis gilt. Prüfe außerdem die Ausrichtung der Ω-Endpunkte am Punkt U: in K13 mit nur Nulllabel, in F5 mit dem erweiterten Test für 48 Modelle mit Nichtnulllabel.
6. **Abhängigkeitsalternative** (K13 §3.2, F5 §5): die skalare Abbildung χ, die Surjektivität E/E_Y → A/⟨U⟩ und das Verschwinden aller Klassenbilder.
7. **Unabhängige Alternative** (K13 §4, F5 §6): die 18-Bit-Normalform, darunter die Normierung, mit der Konstanten und ψ addiert werden. Die exakte Rangformel dim L_η = 23 − h − r + g als Vorfilter. Das Argument, dass die Kreuzblöcke ganz A ⊗ Z (Rang 33) erreichen müssen, und die Behandlung der Y-Kreuzblöcke.
8. **Einerquotient** (K13 §5): genau ein reiner Tensor außerhalb des Inaktivenspanns, die Trägerbits und der gemeinsame Schlüsseltest.

## Unabhängige Nachrechnung

Schreibe **eigene** Programme, ohne Dots Code zu übernehmen:
- **(a)** Die 18-Bit-Normalform: alle 262 143 Formen. Den reinen Rang bestimmst du direkt aus Tensoren, nicht über die Formel (5). Den Kreuzspann rechnest du in beiden Fassungen, mit der strengen Ausrichtung am Punkt U (K13) und mit der gelockerten (F5). Vergleiche mit den Histogrammen in K13 §4.3 und F5 §6.
- **(b)** Für ein oder zwei der 148 Modelle aus F5 (`chatgpt-13-3-schluesselzaehlung-fuenferklassen/ref/models-stage1.jsonl`): Löse die Trägerbedingung (4) unabhängig.

## Form

- **Teil 1, Urteil (zuerst und vollständig):** je Prüfpunkt „trägt“, „trägt mit Präzisierung“ oder „Lücke“, mit Fundstelle. Am Ende ein Satz: welche Klassen fallen nach deiner Prüfung, unter Annahme des Zählteils.
- **Teil 2, Was sich ergibt:** höchstens drei vermutete Punkte, besonders dazu, ob der Bausatz auf π′ = 3 übertragbar ist. Keine ausgeführten Beweise.
- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Keine Statuswörter außer „vermutet“.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`. Gescheiterte Ansätze kommen nach `versuche/`.
