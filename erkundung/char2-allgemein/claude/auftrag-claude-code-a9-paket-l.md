Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket L zum Starrheitssatz für ⟨3,2,9⟩ (Wegdatei Nr. 25–28, Doppel-Ausnahme-Geometrie)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`: der Bauplan, die Zeilen 25 bis 28 der Abgleichstabelle und Zeile „L“ der Pakettabelle. Hinweise dort:
  - Markierungsspann, affine Punkte auf Eᵢ und den Fall n(Q) = 0 explizit mitführen.
  - Der gemischte Koeffizient identifiziert die äußere Blocksumme mit F³.
- `erkundung/char2-allgemein/claude/3578b6e8-chatgpt-a9-wegdatei-starrheit.md`: die Wegdatei, Nr. 25–28 und die Nummern, auf die sie verweisen (7–10, 16, 17, 24).
- `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`: die Prosa zu G7/G8, soweit Nr. 25–28 sie benutzen.
- `erkundung/char2-allgemein/claude/fable-gegenlesung-a9-lean-bruecke.md` mit Lesenotiz `pruefung-fable-gegenlesung-a9-lean-bruecke.md`: die Stellen zu Nr. 25–28, falls vorhanden.
- die Pakete A bis K unter `erkundung/steigung-150-31/lean/paket-a9-{a,b,c,d,e,f2,g,h,i,j,k}/`: Lean-Dateien und Berichte. Vor allem „Hinweise für Paket L“ in `paket-a9-k/bericht-a9-k.md`; L importiert `YangBounds.RigidOrbitK`.

## Ziel

Setze die Zeilen 25 bis 28 des Bauplans in Lean um, auf A bis K aufbauend:

- **Nr. 25, doppelter Schnitt (eN = 2):**
  - `exception_planes`: XL E₁ ⊓ XL E₂ = X P, dim (XL E₁ ⊔ XL E₂) = 14, dim outside = 3.
  - `exception_proj (i)`: ker (π nᵢ) = XL Eᵢ und `projFromInfinity i` bijektiv.
- **Nr. 26, Leitpunkte:**
  - `marks_on_each` für reguläre Geraden.
  - `lead_outside`: nᵢ (a L) ≠ 0 für L außerhalb der Ausnahmen.
  - Dazu die beiden Ausschlüsse aus dem Bauplan (Λ, defekte Gerade).
- **Nr. 27, gemischter Koeffizient:** `mixed_projection`: crossCoeff surjektiv, sein Kern gleich XL E₁ ⊔ XL E₂, und die direkte Zerlegung mit B₀ = F³.
- **Nr. 28, Außenblöcke und Zählung:** `outer_blocks`:
  - outer.card = 3;
  - dim X Q = 1 und Q ∈ support k₀ für Q ∈ outer;
  - Markierung jeder regulären Geraden durch einen Außenpunkt;
  - regular.card ≤ 3 und 5 ≤ defective.card.

Die Satzköpfe im Bauplan sind Entwürfe ohne Lean-Lauf. Passe sie an A bis K an und schreibe jede Abweichung in den Bericht. Schwäche keine Aussage ab, ohne das zu begründen. Exportiere so, dass Paket M (Nr. 29–30, Koordinatenkubiken) ohne Umbau anschließen kann, vor allem die Daten zu outer, regular und defective und die Linearformen n(P).

**Bekannte Stellen mit Risiko:**

- Der Fall n(Q) = 0 bei einer defekten Geraden durch Q mit kQ = 0 (Nr. 28).
- Der Transport der Unisolvenz durch eine invertierbare Auswertungsmatrix.
- Die Kubik n(P)n(Q)ℓ₀(n) über einem Wurzelkörper.

Fehlt ein Schritt auch in der Prosa, dann formuliere ihn als eigenen Satz. Lässt er sich nicht schließen, beschreibe ihn genau im Bericht: welche Aussage, welche Prosaquelle, warum sie nicht reicht. Das ist dann der wichtigste Befund des Pakets.

**Teilung erlaubt:** Nr. 25–27 und Nr. 28 in getrennten Dateien. Schließt Nr. 28 nicht, liefere 25–27 vollständig und von 28 alles Geschlossene ohne `sorry`.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-a9-l/`, nämlich `.lean`-Dateien und `bericht-a9-l.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Die Pakete A bis K importierst du, du änderst sie nicht.
- **Bau:** wie in Bericht K. Die Abhängigkeiten kopierst du nur für die Läufe nach `lean/YangBounds/` und entfernst sie danach wieder. Unter `lean/` bleibt nichts zurück. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Ergänze in `erkundung/steigung-150-31/lean/paket-a9-module.txt` nur deine eigenen Zeilen, und zwar **am Ende der Datei**.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen und Abweichungen;
  - welche Nummern der Wegdatei eingehen;
  - den Stand der Risikostellen;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - Hinweise für M.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt ein Kopf nicht, liefere alles, was ohne `sorry` baut. Den offenen Kopf beschreibst du im Bericht: Kopf, Stand, genaue Stelle, vermuteter Weg.
- Keine Arbeit an M oder später.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-a9-l/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur Geometrie der beiden Ausnahmen“. Lesenotiz und LOG schreibt der Begleitchat.
