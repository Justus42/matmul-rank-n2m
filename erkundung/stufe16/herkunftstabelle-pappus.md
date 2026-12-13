Außerhalb der Stufen, ungeprüft, kein Status.

# Herkunftstabelle für den Palomar-Eintrag zu den Pappus-Sätzen

Grundlage für den Absatz zur Herkunft im Endtext (Schritt 5 der Übergabe). Stand `main` bei `9375494`.

**übernommen (Quelle)** — Umfang: die 44 Lean-Dateien des Importabschlusses, den der Begleitchat für S16-01 bestimmt hat, und die 18 JSON-Zertifikate, die diese Dateien nennen. Maßgeblich bleibt der Abschluss aus dem Bericht zu S16-01 (Pull Request 1072). Weicht er ab, wird die Tabelle nachgezogen. Die neuen Dateien aus S16-01 (Aussagen-Datei, Lösungsdatei, Konfiguration) stammen von Claude Code.

**übernommen (Quelle)** — Verfahren: Für jede Datei habe ich über die GitHub-API den ersten Commit auf `main` gesucht, dazu den gemergten Pull Request. Das Modell steht im LOG oder im Zweignamen (`codex/…`, `claude/…`). Bei den JSON-Dateien steht es im Feld `origin.created_by`. Bis auf zwei Dateien hat jede Datei genau einen Commit. `PappusAsymptotic.lean` und `SlopePureReturn.lean` haben zwei, beide aus demselben Pull Request.

**offen** — Bei #1007 nennt das LOG kein Modell. Der Commit läuft unter Justus' Namen, ebenso bei #979, der vom Zweig `codex/pappus-rang` kommt. Deshalb steht dort „Codex (?)“. Justus bestätigt oder korrigiert.

## Lean-Dateien

| Datei | Paket | PR | Lean geschrieben von | Mathematische Vorlage laut PR oder LOG |
|---|---|---|---|---|
| `KernsatzAlgebra.lean` | `paket-kernsatz` | #1057 | Claude Code | Satz A von Fable |
| `KernsatzB.lean` | `paket-kernsatz` | #1061 | Claude Code | Satz B von Fable |
| `KernsatzEnd.lean` | `paket-kernsatz` | #1063 | Claude Code | Satz F und Netzfamilie von Fable |
| `KernsatzF.lean` | `paket-kernsatz` | #1063 | Claude Code | Satz F und Netzfamilie von Fable |
| `KernsatzNet.lean` | `paket-kernsatz` | #1063 | Claude Code | Satz F und Netzfamilie von Fable |
| `PappusAsymptotic.lean` | `paket-pappus` | #1037 | Codex |  |
| `PappusAsymptoticUpper.lean` | `paket-pappus` | #1043 | Claude Code |  |
| `PappusBinary16.lean` | `paket-pappus` | #997 | Codex |  |
| `PappusBinary18.lean` | `paket-pappus` | #1031 | Codex |  |
| `PappusCheck.lean` | `paket-pappus` | #979 | Codex |  |
| `PappusData13.lean` | `paket-pappus` | #1023 | Codex |  |
| `PappusData14.lean` | `paket-pappus` | #997 | Codex |  |
| `PappusData15.lean` | `paket-pappus` | #988 | Codex |  |
| `PappusData16.lean` | `paket-pappus` | #988 | Codex |  |
| `PappusData17.lean` | `paket-pappus` | #988 | Codex |  |
| `PappusData18.lean` | `paket-pappus` | #1031 | Codex |  |
| `PappusData25Poly.lean` | `paket-pappus` | #1034 | Codex |  |
| `PappusData25Q.lean` | `paket-pappus` | #1034 | Codex |  |
| `PappusData25Three.lean` | `paket-pappus` | #1034 | Codex |  |
| `PappusDyadic.lean` | `paket-pappus` | #979 | Codex |  |
| `PappusFloor.lean` | `paket-pappus` | #1007 | Codex (?) |  |
| `PappusFloor13.lean` | `paket-pappus` | #1023 | Codex |  |
| `PappusFloor16.lean` | `paket-pappus` | #1031 | Codex |  |
| `PappusFour.lean` | `paket-pappus` | #979 | Codex |  |
| `PappusHeadline.lean` | `paket-pappus` | #1047 | Claude Code |  |
| `PappusHopcroftKerr.lean` | `paket-pappus` | #1007 | Codex (?) |  |
| `PappusLift25.lean` | `paket-pappus` | #1034 | Codex |  |
| `PappusParameter.lean` | `paket-pappus` | #988 | Codex |  |
| `PappusPolynomial.lean` | `paket-pappus` | #988 | Codex |  |
| `PappusRank.lean` | `paket-pappus` | #979 | Codex |  |
| `PappusRank13.lean` | `paket-pappus` | #1023 | Codex |  |
| `PappusRank14.lean` | `paket-pappus` | #997 | Codex |  |
| `PappusThree.lean` | `paket-pappus` | #979 | Codex |  |
| `PappusThreeLarge.lean` | `paket-pappus` | #979 | Codex |  |
| `PappusThreeSmall.lean` | `paket-pappus` | #979 | Codex |  |
| `Slope165.lean` | `paket-165-34` | #1066 | Claude Code | Linearkombination aus Astras Durchsicht (`codex-durchsicht-einreichungsplan.md`) |
| `Slope558.lean` | `paket-558-115` | #1021 | Codex | Zeilen (7) und (11) aus der Astra-Herleitung |
| `Slope626.lean` | `paket-626-129` | #1042 | Codex |  |
| `SlopeBrentImage.lean` | `paket-558-115` | #1021 | Codex | Zeilen (7) und (11) aus der Astra-Herleitung |
| `SlopeBrentLift.lean` | `paket-558-115` | #1021 | Codex | Zeilen (7) und (11) aus der Astra-Herleitung |
| `SlopePairSpacePlus.lean` | `paket-354-73` | #955 | Claude Code |  |
| `SlopePureLift.lean` | `paket-626-129` | #1042 | Codex |  |
| `SlopePureReturn.lean` | `paket-626-129` | #1042 | Codex |  |
| `Upper3x2x9.lean` | `paket-8` | #407 | Codex |  |

## Zertifikate (JSON)

| Datei | PR | erzeugt von |
|---|---|---|
| `3x2x13-r64-f2t-g2-readable.json` | #1013 | ChatGPT |
| `3x2x13-r64-q-from3.json` | #1011 | ChatGPT |
| `3x2x14-r69-f2t-m7.json` | #990 | Codex |
| `3x2x14-r69-q-m7.json` | #990 | Codex |
| `3x2x15-r74-f2t.json` | #982 | Codex |
| `3x2x15-r74-gf3.json` | #974 | Codex |
| `3x2x15-r74-gf4.json` | #974 | Codex |
| `3x2x15-r74-q.json` | #974 | Codex |
| `3x2x16-r79-f2t.json` | #982 | Codex |
| `3x2x16-r79-gf2.json` | #995 | ChatGPT |
| `3x2x16-r79-gf3.json` | #974 | Codex |
| `3x2x16-r79-gf4.json` | #974 | Codex |
| `3x2x16-r79-q.json` | #977 | Codex |
| `3x2x17-r84-gf2.json` | #985 | Codex |
| `3x2x18-r89-gf2.json` | #1029 | ChatGPT |
| `3x2x25-r123-f2t-f27.json` | #1030 | ChatGPT (kein Feld `origin`; Bericht `chatgpt-f27-char2.md`) |
| `3x2x25-r123-gf3-f27.json` | #1032 | ChatGPT (kein Feld `origin`; Bericht `chatgpt-f27-char3.md`) |
| `3x2x25-r123-q-f27.json` | #1030 | ChatGPT |

## Zusammenfassung für den Endtext

**hergeleitet (Prosa)** — Lean-Dateien:

- Codex hat die Zertifikats- und Schrankendateien der Pappus-Kette geschrieben (#979 bis #1042) und die Hopcroft–Kerr-Konstruktion für ⟨3,2,9⟩ (#407).
- Claude Code hat den Kernsatz (#1057, #1061, #1063), die Paarraumzeile (#955), die obere Asymptotik (#1043), die Schlusssätze (#1047) und die Untergrenze 165/34 (#1066) geschrieben.

**hergeleitet (Prosa)** — Zertifikate: Codex hat die Verfahren für m = 14, 15 und 16 sowie für m = 17 erzeugt. ChatGPT hat die Verfahren für m = 13, die binären Verfahren für m = 16 und m = 18 und die F27-Verfahren für m = 25 erzeugt.

**hergeleitet (Prosa)** — Eine mathematische Vorlage nennen ausdrücklich nur fünf Pull Requests:

- Fable (Sätze A, B, F des Kernsatzes);
- Astra (Brent-Zeilen (7) und (11), Linearkombination für 165/34).

**offen** — Für den Endtext fehlt noch die Herkunft der Prosa-Vorlagen der übrigen Pakete, etwa Pappus-Mechanismus, Fano-Kerne und F27/F108. Sie steht in den Lesenotizen unter `erkundung/steigung-fuenf/pappus/`. Ich ziehe sie nach, wenn der Endtext geschrieben wird.

**übernommen (Quelle)** — Kein menschlicher Mathematiker war beteiligt. Justus hat koordiniert und gemergt.
