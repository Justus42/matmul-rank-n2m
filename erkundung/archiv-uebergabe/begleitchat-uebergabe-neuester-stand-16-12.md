Außerhalb der Stufen, ungeprüft, kein Status.

# Archiv: Abschnitt „Neuester Stand (16.12.2026, 22:30)“ der Übergabe, unverändert

## Neuester Stand (16.12.2026, 22:30) – zuerst lesen

Alles steht außerhalb der Stufen und ist ungeprüft, soweit keine B-Nummer dabei ist. Status setzt nur Justus.
- **LOG:** Letzter Teil ist der **628.**, der nächste der **629.**
- **Stand der Stränge:** `erkundung/LANDKARTE.md`.
- **Dashboard:** `erkundung/stand.yml`.
- **Plan für den nächsten Palomar-Eintrag:** `erkundung/stufe17-protokollentwurf.md`. Maßgeblich ist der Nachtrag von 22:30, der die früheren Nachträge ersetzt, soweit sie widersprechen.

### Entscheidungen von Justus

- **Palomar:**
  - B-043 (Pappus) ist registriert als PALOMAR-2026-12-16-000056 v1, B-037 als PALOMAR-2026-12-03-000060.
  - Das Repo ist für eine neue Einreichung frei.
  - #1205 (YAML-Berichtigung) ist geparkt und nur für eine Version 2 nötig.
  - Einreichen tut nur Justus (Regel 9).
- **Zwei getrennte Einträge** (16.12., mit Dot):
  - **Stufe 17, „plus eins für ganze Familien“:**
    - Yang + 1 (⟨n,2,m⟩, m ≥ n ≥ 4);
    - Stapleton + 1;
    - ⟨3,3,m⟩ ≥ 6m + 2 ab m = 5, mit m ≤ 4 aus der Literatur mit Quelle;
    - die Schärfe 26 (⟨4,2,4⟩) und 32 (⟨4,2,5⟩, Gleichheit nur bei 2 ≠ 0).
    
    Nicht dabei sind A₉ bis A₁₁, m = 12, Stapleton + 2, 6m + 3 und ⟨5,2,5⟩.
  - **Späterer zweiter Eintrag, kleine ⟨3,2,m⟩:** „Wie lange sind fünf Produkte pro Spalte unvermeidbar?“ Das ist das Gegenstück zu Pappus.
    - Kern: A₉ (R = 45, Lean vorhanden), dazu A₁₀ und A₁₁.
    - Bonus: m = 12. Damit wäre der Knick über Körpern mit ≥ 3 Elementen exakt bei 13, denn 13–15 sind dort 5m − 1, geprüft (B-043).
    - A₉ wird nicht unbegrenzt zurückgehalten.
- **Einfrieren von Stufe 17:** wenn Lean-Etappe 4b steht. Danach in dieser Reihenfolge:
  1. Aufräumrunde (Opus);
  2. Prüfung des ganzen Einreichungs-Commits: jede `.lean`-Datei im Repo mit `module`-Kopf und höchstens 10 000 Zeilen;
  3. Start der Stufe 17. `PROTOKOLL.md` ändert sich nur auf ausdrückliche Anweisung von Justus.
- **README:** Nach dem nächsten Palomar-Eintrag wird sie von Grund auf neu geschrieben. Die jetzige Fassung ist #1404.
- **Geparkt:** die Idee eines zweiten Repos und ⟨4,2,5⟩ in Charakteristik 2 (32 ≤ R ≤ 33, Dot-Pilot #1417).
- **Budget:**
  - ChatGPT/Codex: noch 35 % für die Woche bis etwa 22.12. Stufe 17 hat Vorrang (Dot für Literaturwache und Aussagen-Abgleich).
  - Bridge-Guthaben: fast leer. Fable läuft über die Claude-App, jede bezahlte Anfrage einzeln freigeben.
- **A₁₀:** Astra Runde 2 ist abgelegt, nicht gestartet: `erkundung/char2-allgemein/auftrag-codex-astra-a10-runde2.md`. Start nach dem Wochenwechsel. Danach gilt Dots Budgetregel: Weiter nur, wenn ein ganzer Restzweig fällt oder ein Lemma mehrere Fälle zugleich erfasst.

### Stand in Stichpunkten

- **Yang + 1:** Lean in der Erkundung (#1246, `yang_plus_one_all`).
- **Stapleton + 1** ((n + p)m + n − 1, 4 ≤ n ≤ m, p ≥ 3): Lean (#1390, `stapleton_plus_one_all`).
- **⟨3,3,m⟩ ≥ 6m + 2 über jedem Körper:**
  - m ≥ 7: Lean (#1409, `MatMulRank.three_three_plus_one`, Comparator-Konfiguration liegt bei). Prosa von Fable (#1392), gegengelesen von Neon (#1396).
  - m = 5, 6: Prosa von Astra (#1412), Neon „trägt“ (#1415). Lean-Etappe 4 (#1419) ist bedingt auf `RowsDichotomy`; Etappe 4b ist vergeben.
  - m ≤ 4: Literatur. m = 1, 2 klassisch (9, 15), m = 3 Ivanov (21), m = 4 Peng–Wu (26).
- **Schärfe:** ⟨4,2,4⟩ = 26 über jedem Körper. ⟨4,2,5⟩ = 32 bei 2 ≠ 0; in Charakteristik 2 gilt 32 ≤ R ≤ 33.
- **⟨3,2,m⟩:**
  - m = 9: R = 45 in Lean.
  - m = 10, 11: offen. Astra Runde 1 (#1418, nicht gegengelesen): B₁₀ fällt, A₁₀ teilweise, B₁₁ eingeengt. Astras Schätzung: 3–5 Runden für m = 10.
  - m = 12: 59 ≤ R ≤ 60.
- **Weitere Ergebnisse außerhalb beider Einträge:**
  - Stapleton + 2 / ⟨4,4,5⟩ ≥ 44: Opus #1370, Sol #1385 „trägt mit Reparatur“.
  - ⟨5,2,5⟩ ≥ 39: gegengelesen, #1381.
  - ⟨4,2,m⟩, Obergrenzen über jedem Körper: #1386.
  - Grenzverschiebung, 365 von 391 Formaten: #1394.
  - Lean-Fremdbestand: #1399.

### Offene Aufträge

- `erkundung/format-npm/auftrag-opus-lean-333-etappe4b.md` (Claude Code, Opus 5.5): `RowsDichotomy` und Endsatz `three_three_plus_one_ge_five`.
- `erkundung/char2-allgemein/auftrag-codex-astra-a10-runde2.md`: abgelegt, nach dem Wochenwechsel.

### Nächste Schritte (Vorschlag)

1. Etappe 4b ablegen. Sind mehrere Läufe nötig, weitere Läufe mit derselben Datei.
2. Einfrieren, dann Aufräumrunde, Commit-Prüfung und Start der Stufe 17 nach dem Entwurf.
3. Nach dem Wochenwechsel: Astra A₁₀, Runde 2.

### Hinweis zur Form

In den Titeln von #1413 bis #1421 standen zum Teil Ziffern („A10/A11“, „425“, „333“), entgegen der Regel oben. Künftig wieder ohne Ziffern.

