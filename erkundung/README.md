# Erkundung: Inhaltsverzeichnis

Alles in diesem Ordner ist ungeprüft und hat keinen Status. Maßgeblich ist nur die Prüfung nach Abschnitt 5 von `PROTOKOLL.md`. Einzelheiten zu jedem Eintrag stehen im Logbuch (`LOG.md`, bei abgeschlossenen Stufen unter `archiv/`).

Neue Ordner bitte hier mit einer Zeile ergänzen.

## Außerhalb der Stufen (Chat außerhalb des Projekts, Fremdmodelle, Codex)

| Ordner | Gegenstand | Herkunft | Stand |
|---|---|---|---|
| `astra-erweiterung/` | zweiter Auftrag an ein Fremdmodell: der Überschuss | Bridge | Prosa, gilt nicht als gegeben (CLAUDE.md) |
| `astra-erweiterung-3/` | Vermutung zum Fall δ = 0 | Bridge | Prosa, gilt nicht als gegeben (CLAUDE.md) |
| `astra-erweiterung-4/` | letzter Restfall für ⟨3,2,8⟩, Antwort von Sol und Nachrechnung | Bridge | Grundlage von Stufe 12; Prosa selbst gilt nicht als gegeben |
| `astra-erweiterung-5/` | Wegprüfung eines Prosa-Beweises | Bridge, PR 352 | Prosa |
| `astra-erweiterung-6/` | lineare Schranke für dim V₀, Frage nach der Steigung (`hebel-sol.md`) | Bridge, PR 353 | Prosa |
| `astra-erweiterung-7/` | Prosa-Beweis R(⟨3,2,m⟩) ≥ (24/5 + 3/440)·m bei 2 ≠ 0 (`antwort.md`), Wegprüfung durch Sol | Bridge, PR 354 | Prosa; Lean-Fassung siehe `steigung-bauplan/` |
| `gemini-frage/` | Prüfdatei und Frage an Gemini | Bridge | Prosa, gilt nicht als gegeben (CLAUDE.md) |
| `m3-vermutung/` | Restfälle nach Stufe 12, Vermutung (M3) des Chats | Chat, PR 351 | Vermutung hat sich als falsch erwiesen |
| `gleichungstest/` | Zahlenprobe der Dimensionsgleichungen | Codex, PR 355 | wenig aussagekräftig (überall V₀ = 0) |
| `steigung-bauplan/` | Bauplan der Lean-Fassung der Steigung, S-01 bis S-25 in Paketen A bis F | Codex, PR 356 | in Arbeit |
| `steigung-bauplan/paket-a/` | S-01 bis S-04, darunter eine Derivation auf `RatFunc` | Codex, PR 360 | Lean ohne `sorry`, nicht im Projekt gebaut |
| `steigung-bauplan/paket-d/` | S-07, S-10 bis S-13, Fehlerraum dim E ≤ 3(g+d) | Codex, PR 358 | Lean ohne `sorry`, nicht im Projekt gebaut |
| `defektklassifikation/` | Defekttupel für ⟨3,2,12⟩ bei Länge 59 und ⟨3,2,13⟩ bei Länge 64, Fälle mit d = 0, Büschel-Hilfssatz; Unterordner `brent-kopplung/` mit (E2) | ChatGPT, Gemini, PR 362, 363 und folgende | Tupelarbeit ruht; (E2) soll nach Lean |

## Aufträge der Stufen

Dateien und Ordner mit Präfix `sN-` gehören zu Aufträgen der Stufe N (Auftragsnummer im Namen). Ordner enthalten die Skripte und Ausgaben zur gleichnamigen Datei.

| Stufe | Inhalt |
|---|---|
| 3 | Restfälle zu ⟨4,2,5⟩ und ⟨3,2,7⟩, Übertragung, unabhängige Sucher, Einschätzungen |
| 7 | Übertragbarkeit, Restfall m = 12, Gegenproben, Literatur, Zählung, Kern nach (K2), Einschätzung |
| 8 | Nachrechnung zu (K2), Aussagen-Abgleich, Wegprüfung |
| 10 | Lemma-Ungleichung, Literatur, Prüfbericht, kurzer Weg, Länge 6m−1 bei n = 4, Rechnung, Einschätzung |
| 11 | Nachrechnung, Restklassen, Abgleich, Wegprüfung |
| 12 | Gegenprobe, Abgleich, Wegprüfung |

Ordner `sN-abgleich/` und `sN-wegpruefung/` enthalten Antworten von Fremdmodellen über die Bridge.
