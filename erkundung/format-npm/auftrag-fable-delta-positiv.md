Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: ein Werkzeug für wachsenden Dualraum (Δ > 0)

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich). Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 11, 15).

**Worum es geht:** Mehrere Stränge des Projekts beweisen Untergrenzen für R_K(⟨n,p,m⟩) über jedem Körper mit derselben Normalform. Dazu gehören:
- der Dualraum D^∨ bzw. L;
- seine Hülle G = 𝒜L unter den linken Auswertungen;
- der Dualzuwachs Δ = dim G − dim D^∨;
- die Rückkehrkette.

Solange Δ = 0 ist, ist der Dualraum unter allen Auswertungen invariant. Dann zerfällt er in Blöcke und liefert Rang-eins-Zeugen, und genau das schließt Profile aus (Lemma (KD)). Mit der Kneser-Blockzerlegung reicht das bis Δ ≤ d − 1 bei kleinem Dualrang (K-DG). Darüber hinaus fehlt ein Werkzeug. An dieser Stelle hängen zwei Stränge:

1. **⟨3,3,m⟩ ≥ 6m + 3 über jedem Körper.**
   - Die Machbarkeitsprobe (`erkundung/format-npm/chatgpt-333-plus-zwei-machbarkeit.md`) schließt Δ = 0 ab m ≥ 34 aus.
   - Δ = 1 fällt ab m ≥ 148 über eine konstante Hülle (`erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md`).
   - Δ = 2 ist nur teilweise erledigt (`erkundung/format-npm/chatgpt-333-delta-zwei-zwischenstand.md`). Dort steht auch ein lokales Modell, das einen voreiligen MDS-Schluss widerlegt.
   - Alles ist nur Prosa und nicht gegengelesen. Die Hüllenfassung von Lemma B ist der heikelste Eingang.
2. **(K-DG) jenseits seiner Bedingungen** (`erkundung/format-npm/antigravity-stapleton-potential.md` §2.1): großer Dualrang w, Δ ≥ 1, kleines m unterhalb von m₀.

Grundlagen: `erkundung/fable-333-plus-eins.md` (⟨3,3,m⟩ ≥ 6m + 2) sowie S1 und S2 (`erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, `chatgpt-stapleton-plus-zwei.md`).

**Aufgabe, bewusst offen:** Finde ein Argument, das Δ > 0 beherrscht. Wie, bleibt dir überlassen. Möglichkeiten wären:
- ein Mehrpunktschnitt mit wachsendem Dualraum;
- eine Kopplung von Dualzuwachs und Rückkehrkette an denselben Koeffizienten;
- etwas ganz anderes.

Prüfstein ist, ob das Werkzeug mindestens eines davon leistet:
- den Δ = 2-Rest bei ⟨3,3,m⟩ und Länge 6m + 2 für großes m schließen, und damit 6m + 3 ab einem expliziten m₀ (relativ zu den Eingängen oben);
- die Bedingungen von (K-DG) sichtbar lockern, zum Beispiel m₀ senken oder den p-Bereich erweitern.

Gibt das Werkzeug sogar eine Steigung über n + p, sag es. Verfolgen musst du das nicht.

**Wenn es nicht aufgeht:** Benenne möglichst genau, warum. Was fehlt strukturell? Gibt es ein Gegenmodell zu den Bedingungen, die du benutzt hast? Ein klar begründetes Nein ist ein brauchbares Ergebnis.

**Grenzen:** Kein Lean, keine Fremdmodelle, keine Subagenten. Kleine Kontrollrechnungen sind erlaubt.

**Form:**
- Ergebnisdatei `erkundung/format-npm/fable-delta-positiv.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`. Läuft der Auftrag in der Claude-App ohne Repo-Zugriff, liefere die Datei als Download.
