Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-30 (Rohsteigungsbudget für (3,0,0,0,3,3,0) bei m = 11)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-30-m11-rohsteigungen.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), SHA-256 `6a179f843cc1a72580853582c25536e8ec5ad2d24d9cb028a77af348ec631662`. Laut Datei gelesen am main-Stand `9e9065a`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen, teils nur überblicksweise. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Teilen kein Fehler gefunden. Laut Text ist kein Haushalt ausgeschlossen.
- Astras Budget überträgt sich bei ε_C = 0 exakt.
- Bei ε_C = 1 korrigiert Sol die Übertragung über eine nichtinvariante Kette der Länge l ≥ 1.
- Die Hypothese des Chats (Überschuss 6, 3, 0) gilt damit nur bei ε_C = 0. Das ist ein Fehler im Auftrag, nicht im Text.

## Nachgerechnet

- (30.1): Der rechte Eingaberaum hat Dimension 22, der Kern der Einschränkung auf Ω Dimension h_R = 22 − t.
- (30.11): Überschuss 42 − 3(22 − t − l) = 3t − 24 + 3l.
- (30.12): s_Y ≤ (22 − t − l) + (3t − 24 + 3l) = 2t − 2 + 2l. Bei l = 0 sind das 18, 16 und 14 Rohsteigungen für t = 10, 9, 8. Ab 19, 17 bzw. 15 Rohsteigungen ist der Haushalt also ausgeschlossen.
- (30.21): die Summe von (30.16) über die Gruppen, mit Σk_θ = 14 bei t = 8.
- Bei ε_C = 1 passen die Minoren nicht mehr wie bei m = 10 zusammen: Die komplementären Minoren gehören dann zu verschiedenen Grassmann-Dimensionen. Sol hat das zu Recht als Grenze der Übertragung benannt.

## Nur gelesen, nicht nachgerechnet

- (30.2), (30.3) und (30.5).
- (30.6)–(30.10): ε_C als Stabilitätsdefekt des rechten Ω-Kerns unter β, und die Kette.
- (30.14)–(30.20): Ausgabespanne gesättigter Gruppen, Kapazitäten und der Überlappungsfilter.
- (30.22) und die Kopplung mit der Paarabbildung bei t = 8.

## Anmerkung

Die vereinbarte Stoppregel aus Teil 70 greift: Diese Runde hat keinen Haushalt zu Fall gebracht. Der Vorschlag ist, den d = 0-Typ (m = 10 Fall 1 und dieses Tupel) vorerst zu parken. Laut Text ist der aussichtsreichste Ansatz für später die Kopplung des Überlappungsfilters (30.19) mit der gemischten Relationsmatrix aus C29, besonders im Nullüberschusszweig t = 8, ε_C = 0.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Abgelegt unverändert, wie von Justus übergeben.
