Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Lean-Plan für 50 bis 65 über den Sechzehner-Weg

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Lage

Für ⟨3,2,m⟩ über F₂ gibt es jetzt einen einheitlichen Weg zu R₂(m) = 5m für 10 ≤ m ≤ 13, durch Induktion über die kleinste Breite m₀, in der gespart wird.

- **Straffe Seite:** Unter (IH_m) gibt es kein straffes binäres Verfahren der Länge 5m − 1 für m ≤ 15. Die Berichte dazu, alle unter `erkundung/moonshots/claude/`:
  - punktdirekt: Satz G in `fable-sechzehner-satz.md` und `opus-sechzehner-keimpaare.md`;
  - Schlupf und Defekt: `opus-sechzehner-schlupf.md` S1 bis S4, P1 bis P5;
  - Defektprofile: `opus-sechzehner-defekt.md` mit Lemma B, und Dots `erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md`.

  Gegengelesen von Gemini (`erkundung/moonshots/antigravity-gegenlesung-straff.md`) und Opus (`erkundung/char2-allgemein/opus-gegenlesung-defekt-m15.md`): trägt.
- **Klasse θ ≥ 1:** Nach `opus-sechzehner-theta-karte.md` (T1 bis T6) ist sie für m ≤ 12 leer. Bei m = 13 ist sie nur 13.3. Die 13.3-Kette trägt unter (IH_13) und braucht Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31 aus der Literatur.
- **Weitere Eingänge:** k ≤ 1 über B-040/B-043 (Gegenlesung, Teil 2, Punkt 1) und die Ränge bis Breite 9 (A₉ und Kleinere, in Lean im Hauptbaum).

Der bisherige Plan `erkundung/lean-machbarkeit/opus-f2-lean-plan.md` (#2026) ging den Weg über die Einzelprofile (E₁₁, C₁₂, A₁₂ und andere) und schätzte 60 und 65 auf 55 bis 110 Sitzungen.

## Ziel

**Ein neuer Lean-Plan für 50, 55, 60, 65 über den Sechzehner-Weg**, mit Vergleich zum alten Plan:
1. Die Abhängigkeitskarte des neuen Wegs bis m = 13. Was davon steht schon in Lean (Lemma F, Rahmenbrücke, Pakete unter `erkundung/char2-allgemein/lean/`, Kopplungspreis), was ist neu?
2. Die endlichen Prüfungen: Satz G (Typenliste und Paare), Lemma B (T-Listen) und die Programme der 13.3-Kette. Wie sind sie in Lean zu zertifizieren (`decide` in Stücken, Zertifikat mit Prüfer), und wie groß sind sie?
3. Der Induktionsrahmen in Lean, also die kleinste sparende Breite, mit k ≤ 1 aus B-040/B-043. Wie formuliert man ihn, damit 55 und 94 aus den vorhandenen Paketen anschließen?
4. Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31 über F₂: Gibt es das in Lean oder im Repo, oder ist es eine benannte Voraussetzung?
5. Arbeitspakete von ein bis drei Sitzungen, mit Abhängigkeiten und Parallelität. Dazu eine neue Schätzung je Wert, gegenübergestellt dem alten Plan.
6. Die ersten drei bis fünf Pakete, so genau, dass der Begleitchat sie als Aufträge abschreiben kann. Jedes neue Paket braucht eine eigene Workflow-Datei. Ob es die gibt, entscheidet Justus. Plane die Pakete so, dass sie davon unabhängig bleiben.

Dots Jordan-Pilot (`erkundung/char2-allgemein/chatgpt-f2-jordan-pilot.md` §4) empfiehlt Schutzmodule und Gegenproben. Bau das ein.

## Form und Rahmen

- Kein neuer Lean-Code; kleine Proben sind erlaubt.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Lieferung: genau eine Datei `erkundung/lean-machbarkeit/opus-f2-lean-plan-zwei.md`. Eigener Zweig, Pull Request an `main`, Titel beginnt mit `opus-f2-lean-plan-zwei`, ohne Ziffern, Zahlwörter oder Urteile.
- Keine Statuswörter außer „vermutet“. Keine Fremdmodelle.
