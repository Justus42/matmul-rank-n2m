Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): A₁₀, A₁₁ und m = 12 auf Herz und Nieren

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/a10-a12/opus-bestandsaufnahme-a10-a12.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Änderung außerhalb dieser Datei, keine Subagenten, keine Fremdmodell-Anfragen (sie kosten Justus Geld). Rechenblöcke höchstens 30 Minuten je Block.

**Nimm dir Zeit.** Das ist keine Gegenlesung eines einzelnen Berichts. Es ist eine gründliche Bestandsaufnahme mit eigener Einschätzung. Gründlichkeit geht vor Tempo.

## Die Frage

Für ⟨3,2,m⟩ über jedem Körper gilt 49 ≤ R ≤ 50 bei m = 10, 54 ≤ R ≤ 55 bei m = 11 und 59 ≤ R ≤ 60 bei m = 12 (Rangtabelle in `erkundung/stand.yml`, Einträge `r-3210`, `r-3211`, `r-3212`; Strang „3“). Die exakten Werte für m = 3–9 und 13–16 sind bekannt, teils mit Körperbedingung. Offen ist jeweils, ob eine Zerlegung der kürzeren Länge existiert: A₁₀ (Länge 49), A₁₁ (54), m = 12 (59). Zu A₁₀ und A₁₁ gibt es seit Wochen Teilausschlüsse in Prosa, Restprofile, Flip-Graph-Suchen und Gegenlesungen, aber keinen Abschluss.

Wie weit ist der Weg zu einem exakten Wert bei m = 10, 11 oder 12, und auf welcher Seite (Untergrenze 50/55/60 beweisen oder Zerlegung 49/54/59 finden)?

## Was du lesen sollst

Beginne mit `erkundung/stand.yml` (Strang „3“, die drei Rangzeilen, zugehörige Ergebnis- und Auftragseinträge), `STATUS.md` und `README.md`. Danach die Arbeitsstände, vor allem:
- `erkundung/char2-allgemein/` (A₁₀-Kette: Landkarte, Defektträger, Dreipunktkern, Frobenius, Querstellen; auch Unterordner `claude/` und `codex-astra-a10-a11/`);
- `erkundung/astra-lage-5/` bis `erkundung/astra-lage-10/` (m = 10 Fall 1 und 2, m = 11 Restprofile, Nullüberschuss, Kegelschnitt);
- `erkundung/fable-m11/`, `erkundung/sol-m11/`, `erkundung/sol-m11-zwei/`;
- `erkundung/flipgraph-m10/` (Suchprotokolle, Startpunkte über F₂);
- `erkundung/steigung-150-31/quadratisch/` und die Lean-Pakete, soweit sie A₁₀ bis A₁₂ betreffen;
- `versuche/` (gescheiterte Ansätze mit Grund).

Zum Vergleich der Methoden: die heute gegengelesene Kette zum binären ⟨3,2,13⟩ unter `erkundung/moonshots/3213-fanokern/` (Profilbilanz nach Yang, Paarzwang, Ausnahmegerade; Gegenlesung `opus-gegenlesung-fanokette.md`) und die Lean-Familie hinter B-036, B-037 und B-040 unter `lean/YangBounds/`.

## Was der Bericht enthalten soll

1. **Lagebild je m (10, 11, 12):** Was ist bewiesen (Lean, gegengelesen, nur Prosa)? Welche Fälle oder Profile sind ausgeschlossen, welche offen? Wo liegen die bisherigen Gegenlesungen mit Lücken? Eine Tabelle je m.
2. **Ehrliche Distanz:** Wie viele offene Fälle bleiben, und wie schwer sind sie? Gibt es einen Fall, an dem alle Wege bisher hängen?
3. **Untere Seite oder obere Seite?** Was spricht dafür, dass 49/54/59 existieren, was dagegen? Berücksichtige die Flip-Graph-Ergebnisse, die Körperabhängigkeit (F₂ gegen |K| ≥ 3) und die bekannten Konstruktionen (Pappus-64er, Spaltenschnitte, Hopcroft–Kerr).
4. **Werkzeuge und Methoden:** Welche wurden angewandt, mit welchem Ergebnis? Welche wurden noch **nicht** ausprobiert? Denke mindestens an:
   - die Übertragung der Profilbilanz aus dem ⟨3,2,13⟩-Paket (K1–K3, J30, Kpp) auf Länge 49/54/59;
   - Wangs Substitutionsmethode mit Klassen linker Unterräume (Tomar–Rousseau–Rudich, arXiv:2612.19539: 2.825 Unterräume, 31 Klassen beim 3×2-Raum);
   - SAT/SMT oder Gröbner-Basen über F₂ für kleine Teilprobleme;
   - Symmetriereduktion und Orbit-Klassifikation der Zerlegungen;
   - Grenzrang- und Flattening-Argumente;
   - Lean als Suchhilfe (Restfälle als `decide`-Probleme).

   Bewerte jede Methode kurz: Passt sie, was kostet sie, was könnte sie schließen?
5. **Eigene kleine Proben**, wo billig: Zählungen nachprüfen, ein kleines Teilproblem rechnen. Programme in den Anhang.
6. **Empfehlung:** Welches m zuerst, auf welcher Seite, mit welchem Werkzeug, mit welchem Agenten (Dot/ChatGPT, Opus, Fable, Antigravity)? Und welche Zwischenschritte lohnen sich auch ohne vollen Abschluss? Sage auch ehrlich, wenn du A₁₀ bis A₁₂ derzeit für aussichtslos hältst.

## Form

Markdown auf Deutsch, Kurztabelle oben (je m: bewiesen / offen / Distanz / bester nächster Schritt). Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Jede übernommene Aussage mit Dateipfad. Autorzeile „Claude Code (Opus)“. Keine Statuswörter, nichts als „bewiesen“ bezeichnen, was nur Prosa ist.
