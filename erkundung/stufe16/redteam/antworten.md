Außerhalb der Stufen, ungeprüft, kein Status.

# Antworten auf die Red-Team-Runden der Stufe 16

**übernommen (Quelle)** — Lesestand war `redteam-lesestand` bei `b94cca5`. Abgelegt sind:

- Neon (Antigravity), Teil 1: `antigravity/neon-redteam-teil1.md`, Funde N1.1–N1.8, zu Frage 2 kein Fund;
- Fable (`claude-fable-5-2`, Batch, ~0,90 US-$): `claude/fable-redteam.md`, Funde Fa1.1–Fa1.13, Fa2.1–Fa2.4, Fa3.1–Fa3.15;
- Astra (`openai/gpt-6.3-astra`, Batch, 0,33 US-$): `openrouter/astra-redteam.md`, Funde F1–F47.

Neon Teil 2 (Frage 3): `antigravity/neon-redteam-teil2.md`, Funde N3.1–N3.9. Die Weitergabe bricht in N3.9 ab.

**hergeleitet (Prosa)** — Gesamtbild: Kein Leser hat einen Fehler in den neun Lean-Aussagen gefunden. Neon und Fable sagen ausdrücklich, dass keine Aussage leer, trivial oder missverständlich ist. Astras Funde zu den Aussagen betreffen Lesehinweise (F21–F27), keine Abweichung. Alle Korrekturen betreffen Eintragstext und YAML. Sie stehen in Fassung 3 von `erkundung/stufe16/eintragstext-pappus.md`, Abschnitt I. Die YAML zieht S16-06 nach. Challenge und Solution bleiben unverändert. So bleibt der Aussagen-Abgleich über die Prüfsumme `d4e7ece3…` gültig.

## Antworten nach Thema

Jede Fundnummer erscheint genau einmal. „Übernommen“ heißt: in Fassung 3 geändert. „Begründet“ heißt: nicht geändert, mit Grund.

| Thema | Funde | Antwort |
|---|---|---|
| Probe „instantiates all nine theorems“ | N1.3, Fa1.10, F13 | Übernommen. I.5 nennt je Körper, welche Sätze mit erfüllten Hypothesen angewandt werden. Das entspricht Abschnitt 9 des Berichts zu S16-01. |
| Import-Sperre | N1.2, Fa1.11, F14 | Übernommen. Die Ausnahme `MatMulRank.Solution` für den Brückensatz steht jetzt ausdrücklich im Text. |
| Endcommit, Byte-Gleichheit, Verweis auf `s16_05_schlusslauf.md` verfrüht | N1.1, Fa1.3, F17 | Übernommen. I.5 setzt einen Platzhalter für den einen Schlusslauf auf dem Einreichungs-Commit (Entscheidung von Justus vom 13.12., 17:11). Die YAML verliert den Verweis auf `s16_05_schlusslauf.md`, und die Byte-Gleichheit wird erst auf dem Endcommit festgestellt (S16-06). |
| Kernprüfung, Axiome und Comparator aus den Quelldateien nicht ersichtlich | F15, F16, Fa1.12, F20 | Teils übernommen. I.5 sagt jetzt, dass diese Ergebnisse in den Actions-Läufen stehen und nicht aus den Quelldateien folgen, und nennt, dass die Challenge die Definitionen selbst enthält und die Solution sie importiert. Begründet: Die Einstufung „blocking“ bei F15 und F16 betrifft nur die Prüfbarkeit aus vier Dateien. Die Prüfung selbst leisten Comparator und NanoDa, bei Palomar erneut. Die Zahlen 372 und 196 (Fa1.12) bleiben in `review.notes` mit dem Satz aus S16-06, dass der Importabschluss der Solution in den 196 Modulen liegt. |
| Kataloge, „overlapping widths“, Breite 25 | N1.4, Fa1.4, Fa3.4, F29 | Übernommen. Die Verbesserung gilt bei 13–32 unter H_K und bei 16–32 über jedem Körper, bei 3–12 bleibt es 5m. Die Breite 25 liegt im Katalogbereich. Je Quelle steht der abgedeckte Bereich, der Satz über die Quellen ist schwächer gefasst. Zu den Ringen: Die Breiten 13–15 brauchen a ≠ 0, 1. |
| Literaturwache vorweggenommen, Abrufdaten | N1.5, Fa1.6, F28 | Übernommen. Der Ergebnissatz der Wache ist ein Platzhalter mit Datum und Ergebnis. Die Kataloge tragen „accessed December 2026“. Commit und Abrufdatum ergänzt S16-06 mit der Wache. |
| Hopcroft–Kerr: drei oder vier Zertifikate | N1.6, Fa1.5 | Übernommen. Lean nutzt die Breiten 3, 4 und 5, Breite 3 als Einschränkung des Sechser-Verfahrens. Die Zweitprüfung umfasst 3 bis 6. |
| „We give algorithms“ statt Existenz | N1.7, Fa1.7, F2 | Übernommen. „We prove that … exist“, dazu wo explizite Zertifikate stehen und dass Breite 99 aus dem Konstruktionssatz kommt. |
| Körperbedingung bei „exact ranks at 13 to 16“ | Fa1.1, F1 | Übernommen. Breite 16 über jedem Körper, 13–15 unter H_K. |
| Offene Fragen über GF(2) | Fa1.2, F39, F43 | Übernommen. Für 3 ≤ m ≤ 6 folgt 5m aus Satz 5, für 7 und 8 aus früheren Einträgen über jedem Körper (nachgesehen: `rank_three_two_seven_eq_35`, `rank_three_two_eight_eq_40`, nur `[Field K]`). Offen bleiben 9–15 über GF(2) und 9–12 unter H_K. |
| Hilfssätze als Bibliothek, nicht registriert, Namensraum | Fa1.8, F9, F11, F12 | Übernommen. I.3 sagt einleitend, dass die genannten Hilfssätze geprüft, aber nicht registriert sind, und nennt die vollen Namen. F12 (Kopfkommentar der Solution) bleibt ohne Änderung, weil die Solution unverändert bleibt. |
| Konstruktionssatz „general“, Koordinaten bei Breite 99 | Fa1.9, F8 | Übernommen. „Construction theorem … for a specified class of paired systems“; keine Koeffiziententabelle, aber explizite Koordinaten. |
| Entdeckungsgeschichte als Tatsache | Fa3.11, F7, F45 | Übernommen. „According to the project's research notes“; der Beweis hängt nicht davon ab. I.6 steht unter dem Vorbehalt „reported from the research log“. |
| Leere Menge auch für obere Schranken | Fa2.1, F21 | Übernommen in I.1: Die Menge der Längen ist nicht leer, und Satz 5 erzwingt positiven Rang. Die Challenge bleibt unverändert, ihr Kommentar nennt nur den Fall der unteren Schranken. |
| Sätze 7 und 8: untere Hälfte ohne H_K, Intervalle über jedem Körper | Fa2.2, F27, F40 | Übernommen in I.2. Eine Änderung der Sätze selbst würde den Aussagen-Abgleich aufheben. Die Aussagen sind richtig, nur enger als möglich. |
| Grenzwert: Abhängigkeit von K, leere Bedingungen, keine Schranke für einzelne m | Fa2.3, F4, F5, F6, F23 | Übernommen. „upper/lower bounds on the limit“ statt „limits“ (F5), L_K im Abstract, Hinweise in I.2. F23 (Quotient bei m = 0) steht in der Challenge und ist ohne Folgen. |
| „every m“, trivial bei m = 0, Vergleich mit 24m + 7 | Fa2.4, F3, F22 | Übernommen. „every natural number m (trivial at m = 0)“; Verbesserung gegenüber 24m + 7 erst ab m ≥ 27. |
| Herkunft der Untergrenzen, Satz 6 | Fa3.1, Fa3.2, F10, F34 | Übernommen. I.3 nennt Yangs Normalisierung über den früheren Eintrag, den Brückensatz und den Satz hinter Satz 6. I.6 nennt Astra und Codex für Satz 6. |
| Eriksson | N1.8, Fa3.3, F36 | Übernommen: Koeffizienten 223/46 (Charakteristik ≠ 2) und 606/125 (mit Zusatzannahme), Barrieren nur für jenes System, kein Ergebnis von dort benutzt. Die Zahlen stammen aus der ChatGPT-Gegenlesung, dort aus Erikssons v1. |
| Umfang und Unabhängigkeit der Prüfung durch Agenten | Fa3.5, F19 | Übernommen in I.5. Begründet, ohne Satz im Text: Fable und Astra lesen als Red-Team und sind zugleich als mathematische Mitwirkende genannt. Das Protokoll verlangt Leser ohne Herkunft, nicht Leser ohne jeden Bezug. Sie lasen ohne Vorgeschichte, und ihre Funde gingen gegen den Text. |
| Größe der Verbesserung | Fa3.6, F42 | Übernommen: Dezimalwerte in I.4, 54/11 < 123/25 in I.3. |
| 122 nicht neu, 481 neu; Breite 13 schon aus Satz 5 | Fa3.7, F41 | Übernommen in I.3. |
| „+1“ unklar | Fa3.8, F35 | Übernommen: „5·R_K(m) ≥ 24m + 7 for m ≥ 12, i.e. Yang's bound plus one“. |
| Zweitprüfung der JSON-Dateien und Lean-Listen | Fa3.9, F18 | Übernommen: Die Prüfung betrifft die JSON-Quellen. Der Abgleich zwischen JSON und Lean-Listen ist ausdrücklich als nicht gesondert geprüft genannt. |
| Interne Bezeichnungen | Fa3.10 | Übernommen: Sätze A, B, F und „Brent rows (7) and (11)“ sind aus dem öffentlichen Text gestrichen. „core“ wird in I.3 kurz erklärt. |
| Literaturangaben: Hopcroft–Kerr als Bericht, Preprints | Fa3.12, F30 | Übernommen in I.8. |
| Modellbezeichnungen | Fa3.13 | Für S16-06: in der YAML ein Bezeichner je Modell, einheitlich in `contributors`, `automation` und `review`. Gemini 4 Neon wird ergänzt. Für Codex und ChatGPT ist keine genauere Version belegt, sie bleiben bei Produktnamen. |
| Andere Modelle | Fa3.14, F32, F33 | Übernommen in I.4, mit Astras Wortlaut zu F32. F33 (nicht prüfbar) ist damit erledigt, weil der Text keine Längen aus jenen Arbeiten mehr nennt. |
| Permutationen des Formats | Fa3.15, F31 | Übernommen in I.1. |
| Nicht-kommutativ, Rechenmodell | F25 | Übernommen in I.1: Produkte je einer Linearform in A und in B, keine Produkte zweier Einträge derselben Matrix. |
| Länge r gegen Zahl der nicht verschwindenden Terme | F24 | Begründet: Der Rang ist das Minimum der Längen. Nullterme können ein Verfahren nur verlängern, das Minimum ändern sie nicht. Keine Änderung. |
| Instanz-Satz der Challenge zu weit | F26 | Begründet: Der Satz steht im Kopfkommentar der Challenge, die unverändert bleibt. Der Eintragstext sagt in I.1 genau „beyond the type-class assumption `[Field K]`“. |
| Originalität in `sources[0].note` | F37 | Für S16-06: Astras Wortlaut übernehmen (neue Konstruktionen, Konstruktionssatz und Untergrenzen 5 und 6 als eigene Arbeit, aufbauend auf den getrennt genannten früheren Ergebnissen). |
| Angaben zu früheren Einträgen nicht prüfbar | F38 | Begründet: Die Einträge sind bei Palomar registriert und über ihre IDs nachprüfbar. Keine Änderung. |
| Vollständigkeit der Modellliste, Rollen | F44, F46 | Übernommen: I.6 nennt die Red-Team-Modelle, Mitwirkende ohne Dateien verweisen auf das Forschungslog. |
| Berufsangabe des Projektleiters | F47 | Begründet: Justus will ausdrücklich, dass klar ist, dass kein menschlicher Mathematiker beteiligt war. Die Angabe in `automation.notes` bleibt. |
| Dateiname der Vorlage in der YAML | Fa1.13 | Für S16-06: Kopfkommentar nennt `erkundung/stufe16/eintragstext-pappus.md`, Fassung 3, und dass `project.description` Abstract und Abschnitte I.1–I.4 enthält. |

## Neon, Teil 2

| Fund | Antwort |
|---|---|
| N3.1 Neuheitsanspruch, endliche Tabellen | Teils übernommen: In I.4 steht jetzt, dass die Tabellen endlich sind und uns jenseits davon nur Hopcroft–Kerr bekannt ist. Bibliografie zu AlphaTensor steht in I.8, Abrufdaten setzt S16-06. Begründet: Den Prioritätssatz „We are not aware …“ lassen wir stehen. Er ist als Kenntnisstand formuliert und behauptet keine Vollständigkeit. |
| N3.2 Unabhängigkeit von Prüfer und Python-Programm | Übernommen. I.5 nennt beim Python-Programm die Herkunft aus einer Claude-Code-Sitzung (Opus 5.5). Beim Prüfer stand es schon in Fassung 3. |
| N3.3 Beweis von 1626/335, Reste der Subadditivität | Übernommen. I.3 erklärt, wie die Reste 1 und 2 modulo 16 über die Blöcke der Breiten 17 und 18 laufen und wie Satz 4 aus den Basisbreiten folgt. Zu 1626/335 nennt I.3 den importierten Satz, der 2 ≠ 0 braucht. Mehr Einzelheiten zum Beweis gehören nicht in den Eintragstext. |
| N3.4 Zuordnung der Beiträge, Modellversionen | Teils übernommen: Satz 6 ist Astra und Codex zugeordnet, Einheitlichkeit der Bezeichner in der YAML macht S16-06. Begründet: Wer die Konstruktionen für 13–18 und 25 gefunden hat, belegt die Herkunftstabelle nur auf Dateiebene. Der Text verweist dafür auf das Forschungslog statt etwas zu behaupten. |
| N3.5 Jargon, Abdeckung kleiner Körper | Übernommen: „core“ ist in I.3 erklärt, und die Abdeckung jedes Körpers mit drittem Element über Zertifikate über ℚ, 𝔽₂(t) und kleinen Primkörpern ist genannt. |
| N3.6 „according to the project's account“, Autorenfeld | Übernommen. Die distanzierende Formel ist weg. Der Text sagt jetzt „no human wrote or reviewed the mathematical arguments or the Lean proofs“ und nennt in I.6 den Sinn der Nennung als Autor. |
| N3.7 Offene Fragen unter H_K für m < 13 | Schon in Fassung 3 erledigt: offen sind 9–12 unter H_K, 3–8 sind entschieden. |
| N3.8 Untere Endpunkte über jedem Körper, Abstract | Übernommen: Abstract nennt, dass die unteren Endpunkte über jedem Körper gelten, und den Grenzwert L_K je Körper (schon Fassung 3). |
| N3.9 „+1“ | Schon in Fassung 3 erledigt (Fa3.8, F35). |
