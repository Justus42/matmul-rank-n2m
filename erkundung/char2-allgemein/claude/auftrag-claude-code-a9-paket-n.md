Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket N zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 31, Torusschranke ohne Bézout)

Repo: github.com/Justus42/matmul-rank-n2m, Basis: main.

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/chatgpt-a9-nr31-ohne-bezout.md`: der Weg ohne Bézout. §1 enthält die Herleitung (Karte, Elimination ohne Division, reguläre Fasern, singuläre Faser), §2 die Baufolge N1 bis N8. Die API-Namen dort sind nicht gegen die gepinnte Mathlib geprüft. N8 ist für eine vermutete Schnittstelle geschrieben, nicht für die tatsächliche.
- `erkundung/char2-allgemein/claude/pruefung-chatgpt-a9-nr31-ohne-bezout.md`: welche Identitäten nachgerechnet sind und welche nicht. Die Fallunterscheidung und Zählung in §1.3 und §1.4 sind nicht nachgerechnet.
- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: Zeile 31 der Abgleichstabelle und Zeile „N“ der Pakettabelle. Der dort genannte Weg über Bézout bzw. Rangvergleich im Grad zehn wird hier **nicht** genommen.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: Nr. 31 und die Nummern, auf die sie verweist (28, 29).
- `erkundung/steigung-150-31/lean/paket-a9-m/`: `RigidCubicsM.lean`, `RigidQuadricM.lean` und `bericht-a9-m.md`, vor allem „Hinweise für Paket N“. N importiert `YangBounds.RigidQuadricM`.
- Die Pakete A bis L unter `erkundung/steigung-150-31/lean/paket-a9-*/`, nur soweit du sie brauchst.

## Ziel

Setze Nr. 31 der Wegdatei auf dem Weg ohne Bézout in Lean um, aufbauend auf A bis M:

- **Skalarer Kern (N1–N7):** Über einem beliebigen Körper K mit `[CharP K 2]` haben die Kubiken f₁ + f₂ und f₁ + f₃ höchstens drei gemeinsame Nullstellen im Torus x₀x₁x₂ ≠ 0, gezählt als paarweise nicht proportionale Vertreter. Voraussetzung ist die Nichtnullbedingung aus der Unabhängigkeit der Linearformen. Weg: univariate Elimination, reguläre Fasern, singuläre Faser mit höchstens zwei Punkten. Kein algebraischer Abschluss, keine Teilerfremdheit, kein `field_simp` mit möglicherweise nulligem Nenner.
- **Adapter `torus_bound` (N8):** Formuliere ihn allgemein über K mit `CubicData m μ Lf nrm Om exc reg dfc` und `LinearIndependent K Lf`, an der tatsächlichen Schnittstelle aus M. Projektive Gleichheit über Vertreter wie in M (`v = c • w`), ohne Quotiententypen, es sei denn, das ist deutlich einfacher. Die Nichtnullbedingung leitest du über die Determinante oder den Rückfallweg aus §2 ab.
- **Anschluss:** Die defekten Normalen x_t = `rootCrd μ (nrm t)` liegen im Torus (`CubicData.crd_ne_zero`). Alle drei fᵢ haben dort denselben Wert c ≠ 0 (`def_val`, `fCub_defective`), also verschwinden f₁ + f₂ und f₁ + f₃ in Charakteristik zwei. Die x_t sind paarweise nicht proportional (`rootCrd_normal_nonprop`), und es gibt mindestens fünf davon (`card_dfc`). Daraus folgt der Widerspruch 5 ≤ 3.
- **Endpunkt im Rahmen:** Aus `hA : CaseA alg M` und `hf : DiagWitness M f` folgt `False`. Den Namen wählst du, etwa `caseA_contradiction`. Er stützt sich auf `outer_cubics_independent_exists`, sodass Paket O nur noch die Quantoren und die Charakteristik-Instanzen zusammensetzt. Fehlt dafür ein Eingang, der nicht aus A bis M kommt, beschreibe ihn genau im Bericht.

Die Prosa in §1.3 und §1.4 ist nicht gegengelesen. Lean ist hier die erste unabhängige Kontrolle. Fehlt ein Schritt auch in der Prosa, formuliere ihn als eigenen Satz. Lässt er sich nicht schließen, beschreibe ihn genau im Bericht: welche Aussage, welche Prosaquelle, warum sie nicht reicht. Das ist dann der wichtigste Befund des Pakets.

**Teilung erlaubt:** skalarer Kern und Adapter in getrennten Dateien. Schließt der Endpunkt nicht, liefere alles Geschlossene ohne `sorry`.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-n/`, nämlich `.lean`-Dateien und `bericht-a9-n.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). A bis M importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht M. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen, und zwar **am Ende der Datei**.
- **Anforderungen:** Dateikopf wie A bis M (`module` / `public import` / `@[expose] public section`). Kein `sorry`, kein `native_decide`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen von N1–N8;
  - welche Nummern der Wegdatei eingehen;
  - welche Schritte aus §1.3 und §1.4 sich als lückenlos erwiesen haben und welche ergänzt werden mussten;
  - die Build-Tabelle mit SHA-256;
  - die Axiomausgabe;
  - Hinweise für Paket O.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an O oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-n/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur Torusschranke ohne Bézout“. Lesenotiz und LOG schreibt der Begleitchat.
