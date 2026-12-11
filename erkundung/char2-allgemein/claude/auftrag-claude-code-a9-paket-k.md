Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket K zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 23–24, G7)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan, die Zeilen 23 und 24 der Abgleichstabelle und Zeile „K“ der Pakettabelle. Hinweise dort:
  - Über F(t) hat I + tT + t²N eine Determinante mit konstantem Term eins.
  - R und Cᵢ als Kerne konkreter Matrizen erweitern.
  - Beide Nullkoordinaten nach F zurückgeben, dann T k₀ ≠ 0 und die Unabhängigkeit zeigen.
  - Für Nr. 24 sind G0 auf den übrigen acht Geraden und die Injektivität von π₀ auf X P eigene Übergänge.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 23–24.
- `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3-v2.md`: die Wegdatei für ρ = 3, Fassung 2. Lies nur die Stellen zu ρk = 3 und D⁺ = ⟨k, Tk, Nk⟩.
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`: G7 in Prosa.
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a9-lean-bruecke.md` mit Lesenotiz `pruefung-fable-gegenlesung-a9-lean-bruecke.md`: die Gegenlesung zur Lean-Brücke, vor allem zu Nr. 19 und Nr. 24.
- die Pakete A bis J unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2,g,h,i,j}/`: Lean-Dateien und Berichte, vor allem die Hinweise für K in `bericht-a9-j.md` und `bericht-a9-i.md`.

## Ziel

Setze die Zeilen 23 und 24 des Bauplans in Lean um, auf A bis J aufbauend:

- **Nr. 23, G7 über F(t):** `exception_slice` für beide Ausnahmen Eᵢ und `deformed_relations` mit q′ = q + t·p und Dᵢ(L) = nᵢ(a + t·b). Dazu die Rückgabe über F, `exception_coords`, so wie der Bauplan sie nennt.
- **Nr. 24, G7 über F, `defect_orbit`:** Für c ∈ ker lSum mit c ≠ 0 gilt:
  - zSum c ≠ 0 und zSum c ∈ F·kP;
  - TP P kP = 0;
  - kP und NP P kP sind linear unabhängig;
  - T k₀ ≠ 0;
  - **ρk = 3**.

Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an A bis J an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere so, dass Paket L (eN = 2 und ρk = 3, Nr. 25–26) ohne Umbau anschließen kann.

**Bekanntes Risiko:** Der Bauplan nennt die Übergänge an Nr. 24 als offen. Gemeint sind G0 auf den übrigen acht Geraden und die Injektivität von π₀ auf X P. Prüfe zuerst, ob die Pakete H bis J diese Übergänge schon liefern. Fehlt ein Schritt auch in der Prosa, dann formuliere ihn als eigenen Satz. Lässt er sich nicht schließen, beschreibe ihn genau im Bericht: welche Aussage, welche Prosaquelle, warum sie nicht reicht. Das ist dann der wichtigste Befund des Pakets.

**Teilung erlaubt:** Nr. 23 und Nr. 24 in getrennten Dateien. Schließt Nr. 24 nicht, liefere Nr. 23 vollständig und von Nr. 24 alles Geschlossene ohne `sorry`.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-k/`, nämlich `.lean`-Dateien und `bericht-a9-k.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis J importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht J. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen, und zwar **am Ende der Datei**.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen;
  - welche Nummern der Wegdatei eingehen;
  - den Stand der beiden offenen Übergänge an Nr. 24;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für L.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an L oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-k/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur Deformation des Starrheitssatzes“. Lesenotiz und LOG schreibt der Begleitchat.
