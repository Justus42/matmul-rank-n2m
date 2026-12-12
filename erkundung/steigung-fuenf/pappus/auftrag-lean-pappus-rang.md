Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (oder Codex): Lean-Zertifikat für die exakten Ränge 74 und 79

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle.

## Voraussetzung

Der Codex-Auftrag `pappus/auftrag-codex-pappus-koerper.md`, Aufgabe 1, ist gemergt. Die JSON-Dateien `3x2x15-r74-gf3.json` und `3x2x16-r79-gf3.json` liegen also unter `erkundung/steigung-fuenf/pappus/`. Bis dahin gilt `3x2x16-r79-pappus.json` (GF(3), m = 16).

## Leseliste

- `erkundung/steigung-fuenf/pappus/begleitchat-gegenpruefung-pappus.md` (Feldkonvention: Z[k][l] = Σ_t w_t[k][l]·⟨u_t, X⟩·⟨v_t, Y⟩).
- `lean/MatMulRank/Definitions.lean`: `BilinearAlgorithm`, `tensorRank`.
- `lean/MatMulRank/YangPlusOneBundle.lean`: `yang_plus_one_from_twelve` (Claim A).
- `ergebnisse/schranken-32m.md`: §1 und §2 zur Einordnung.
- Paketaufbau und Build wie in `erkundung/steigung-150-31/lean/paket-354-73/` und dem Workflow für `paket-a9-module.txt`.

## Ziel

1. **Pflicht:** Für K = `ZMod 3`:
   - `BilinearAlgorithm (ZMod 3) 3 2 15 74` und `BilinearAlgorithm (ZMod 3) 3 2 16 79`, aus den JSON-Daten erzeugt;
   - die Korrektheit durch Rechnung im Kernel: `decide` oder eine reflexive Prüfung auf `Fin`/`ZMod`-Ebene, **ohne `native_decide`**;
   - daraus mit `tensorRank_le` und `yang_plus_one_from_twelve`:

     `tensorRank (ZMod 3) 3 2 15 = 74` und `tensorRank (ZMod 3) 3 2 16 = 79`.
2. **Erwünscht:** Übertragung auf jeden Körper K mit `CharP K 3`, über `ZMod.castHom` (Algorithmus entlang eines Ringhomomorphismus transportieren). Dann gilt `tensorRank K 3 2 15 = 74` und `tensorRank K 3 2 16 = 79` für alle solchen K.
3. **Optional (nach Ziel 4):** Dasselbe für Körper der Charakteristik 2 mit einem ω, ω² + ω + 1 = 0, aus den GF(4)-Dateien. Ein Weg: ein konkretes Modell von F₄ mit entscheidbarer Gleichheit und ein Ringhomomorphismus nach K.

4. **Neu (12.12.2026, nach PR #974):** Charakteristik ≠ 2 aus `3x2x15-r74-q.json`. Die Nenner sind nur 1, 2, 4, 8.
   - Vorschlag: Jeden Term mit Zweierpotenzen so umskalieren, dass u_t, v_t, w_t ganzzahlig sind. Mit dem Hauptnenner 2^E wird die Identität zu einer ganzzahligen Identität Σ_t 2^{E−e_t}·u_t⊗v_t⊗w_t = 2^E·T. Diese lässt sich über ℤ (oder `ZMod N` mit großem ungeradem N plus Schranke) ohne `native_decide` prüfen.
   - Dann über `Int.castRingHom` in jeden Körper K mit `(2 : K) ≠ 0` übertragen und durch 2^E teilen.
   - Ziel: `tensorRank K 3 2 15 = 74` für jeden Körper K mit `ringChar K ≠ 2`, mit `yang_plus_one_from_twelve`.
   - Reihenfolge: nach Ziel 1, vor Ziel 3.

**Hinweis zur Rechnung:** Die Identität besteht aus 3·2·2·m·3·m Koeffizienten (8.100 bzw. 9.216), jeder eine Summe über r Terme. Ist `decide` zu langsam, prüfe die Identität auf Matrixeinheitenpaaren als Liste von `Fin 3`-Werten mit einem eigenen entscheidbaren Prädikat und beweise einmal allgemein, dass dieses Prädikat die Korrektheit liefert.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-pappus/`, nämlich `.lean`-Dateien und `bericht-pappus.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Bestehende Pakete änderst du nicht.
- **Bau:** wie bei den bisherigen Paketen. Abhängigkeiten nur für die Läufe nach `lean/` kopieren und danach entfernen. `lakefile.toml`, `lake-manifest.json` und Workflows bleiben unverändert.
- **Modulliste:** Neue Zeilen nur am Ende von `erkundung/steigung-150-31/lean/paket-a9-module.txt`.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt nur `propext`, `Classical.choice` und `Quot.sound`. Lean-Code englisch.
- **Bericht:** Er enthält:
  - die Satzköpfe;
  - die Herkunft der Daten mit SHA-256 der JSON;
  - die Build-Tabelle mit Laufzeiten;
  - die Axiomausgabe.

## Grenzen und Abgabe

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt Ziel 2 oder 3 nicht, liefere Ziel 1 vollständig und beschreibe den Rest.
- Öffne einen Pull Request an `main` nur mit den Dateien unter `paket-pappus/` und deinen Zeilen in der Modulliste. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Zertifikat für die Pappus-Verfahren“. Danach endet die Sitzung. Actions beobachtest du nicht.
