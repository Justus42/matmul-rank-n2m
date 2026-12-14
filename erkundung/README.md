# Erkundung: Inhaltsverzeichnis

Alles in diesem Ordner ist ungeprüft und hat keinen Status. Maßgeblich ist nur die Prüfung nach Abschnitt 5 von `PROTOKOLL.md`. Einzelheiten zu jedem Eintrag stehen im Logbuch (`LOG.md`, bei abgeschlossenen Stufen unter `archiv/`).

Neue Ordner bitte hier mit einer Zeile ergänzen.

**Überblick nach Forschungssträngen:** [`LANDKARTE.md`](LANDKARTE.md) (Frage, bester Stand mit Marke, maßgebliche Dateien, offene Punkte und Sackgassen je Strang).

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
| `lage-n2m.md` | Lagebild der Fälle von ⟨3,2,m⟩ außerhalb der Stufen (wird überschrieben, nicht fortgeschrieben) | Begleitchat | Übersicht, verweist auf die Dateien |
| `begleitchat-uebergabe.md` | Übergabe für den nächsten Verlauf des Begleitchats | Begleitchat | wird überschrieben |
| `steigung-150-31/` | bewegter Rahmen, Restlisten, Lean-Pakete 1 bis 16 (`lean/paket-N/`): m = 9 bei 2 ≠ 0, Steigungen 198/41 und 150/31, Yang + 1 für m ≥ 12 | Claude Code, ChatGPT, Astra | Lean ohne `sorry` außerhalb der Stufen, nicht nach Abschnitt 5 geprüft; Paket 16 in Arbeit (PR #531) |
| `astra-lage/` bis `astra-lage-10/` | Aufträge und Antworten von GPT 6.2 Astra und Kontrollen dazu (Rangschranken, Faserprojektion, Restprofile, kubische Restrelation, rk ρ bei m = 11) | Bridge, Claude Code | Prosa |
| `astra-rangschranke/` | frühe Rangschranke von Astra | Bridge | Prosa |
| `abflachung-bloecke/` | Spurdualität und Abflachungsdefekt | ChatGPT | Prosa |
| `defektprofile/`, `k35-test/` | Messläufe zu Defektprofilen, K35 und Defekt-Tupeln | Claude Code | Rechnung |
| `fable-char2/` | Claude Fable zu Charakteristik 2 (K52, Fall A, Normalform N1–N6), Lesungen C41 und C42 durch ChatGPT | Console, ChatGPT | Prosa |
| `fable-m11/`, `sol-m11/`, `sol-m11-zwei/` | m = 11: rk ρ (Fable, mit nachgerechneter Instanz), Blockrechnungen (Sol) | Console, Bridge | Prosa |
| `char2-fallA/` | Fall A in Charakteristik 2: Schnittzahl-Argument, lokale Rechnersuche (`suche/`, darin `hk45.json`) | ChatGPT, Claude Code | Schnittzahlweg trägt nicht, Suche ohne Fund |
| `char2-allgemein/` | Charakteristik 2 allgemein und Restprofile m = 9 bis 11: Bestandsaufnahme, Kernungleichung, Restprofile, C16, A-Familie, E₁₁, Lesenotizen, Lean-Aufträge; `openrouter/` mit Astra | ChatGPT, Claude Code, Antigravity, Bridge | Prosa; Lesenotizen `pruefung-*.md` |
| `spaltenlemma/` | Fernschuss Spaltenlemma für 5m | ChatGPT | direkter Weg trägt nicht |
| `formal-papers/` | Durchsicht von DeepMind „Formal Papers“ | Antigravity | keine einschlägige Vorarbeit |
| `radar/` | Wochenradar der Forschung, Methodentransfer aus neueren Arbeiten | ChatGPT, Antigravity | Bericht |
| `literatur/` | Literaturprüfung (Nachprüfung, Nazarov-Lesung, Gemini-Notizen) | Chat, ChatGPT, Gemini | keine Vorwegnahme gefunden |
| `palomar-metadaten/` | Antwort von GPT 6.2 Sol zu Metadaten für ein Register | Bridge | keine Einreichung (CLAUDE.md Regel 9) |
| `LANDKARTE.md` | Übersicht nach Forschungssträngen | Claude Code | Übersicht, verweist auf die Dateien |
| `steigung-fuenf/` | Steigung 5 für ⟨3,2,m⟩: Konik-Rahmen, Split-Abflachung, Moonshots; Unterordner `pappus/` mit Pappus-Verfahren, Zertifikaten F27, F40, F108, dichten Blöcken und der Flip-Graph-Suche über GF(2) (`f2-flipgraph/`) | ChatGPT, Fable, Codex, Claude Code, Gemini | Prosa und Rechnung; Lesenotizen `pruefung-*.md` und `begleitchat-lesenotiz-*.md` |
| `n2n/` | ⟨n,2,m⟩ für n ≥ 4: Yang + 1 für Quadrat (Lean in `lean/paket-quadrat/`) und Rechteck, ⟨5,2,5⟩, Spektral- und Produktschranke über endlichen Körpern, Literaturwache; Gegenlesungen von Opus in `claude/` | ChatGPT, Claude Code | Prosa; Paket Quadrat Lean ohne `sorry`, nicht nach Abschnitt 5 geprüft |
| `katalog-export/` | Koeffizienten-Export der Verfahren für ⟨3,2,m⟩: Bausteine als JSON, Zeugen im Format von Leaps in Bounds, Prüf- und Bauprogramme | Claude Code, PR #1144 | Rechnung, vom Begleitchat nachgerechnet; nichts gemeldet |
| `diagnose/` | Träger-Rang-Diagnose an vorhandenen Verfahren über GF(2) und GF(3) | Claude Code, PR #1153 | Rechnung |
| `stufe16/` | Begleitmaterial zur Stufe 16: Aufträge S16-01 bis S16-08, Eintragstext, Herkunftstabelle, Red-Team, Hopcroft–Kerr-Zertifikate, Kürzung und Korrektur der Palomar-Metadaten | Begleitchat, Antigravity, Fable, Bridge | Material; der Status steht nur in B-043 |
| `claude/` | Fable zur lohnendsten Forschungsrichtung (Auftrag `auftrag-forschungsrichtung.md`) | Fable | Prosa |
| `claude-425-pruefung/` | Opus-Prüfung der Kette zu ⟨4,2,5⟩ mit Skripten (Profilaufzählung, Satz Z, Koszul-Rang) | Claude Code, PR #1137 | Bericht |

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
