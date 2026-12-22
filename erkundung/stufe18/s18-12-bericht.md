# Bericht S18-12: Herkunftskennzeichnung von Hopcroft–Kerr und Lacelle

Auftrag: `erkundung/stufe18/s18-12-auftrag-herkunftskennzeichnung.md` auf `main` (Stand `621a627d`). Stufe 18, Auftrag des Begleitchats vom 22.12.2026. Bearbeitet am 22.12.2026 von Claude Code (Opus 5.5), Ausgangsstand `stufe18` bei `926ced2d968c4b397ff9df83f121dc69e89b48f6`.

Pull Request: [Justus42/matmul-rank-n2m#1935](https://github.com/Justus42/matmul-rank-n2m/pull/1935) an `stufe18`, Zweig `claude/s18-12-herkunft-17979523338230`.

## Änderung

Geändert ist nur `lean/palomarRankNine/formalization.yaml`, Commit `371f8cc296eb0fd083968bd0f201090a7cb06e2f`. Diff gegen `926ced2d`:

```diff
diff --git a/lean/palomarRankNine/formalization.yaml b/lean/palomarRankNine/formalization.yaml
index fd6162a7..5fe6d356 100644
--- a/lean/palomarRankNine/formalization.yaml
+++ b/lean/palomarRankNine/formalization.yaml
@@ -231,7 +231,7 @@ sources:
     type: paper
     id: "doi:10.1137/0120004"
     location: "SIAM J. Appl. Math. 20(1) (1971), 30-36; technical report TR 69-44, Cornell University (1969)"
-    relationship: background
+    relationship: other
     note: >-
       R(<a,2,b>) <= ceil((3ab + max(a,b))/2), independently of the field, which is 45 at
       (a,b) = (3,9); the technical report of 1969 conjectures optimality. Source of the
@@ -251,7 +251,7 @@ sources:
     type: paper
     id: "arXiv:2606.13408"
     location: "version 3 of 14 August 2026; Section 7.1(i), building blocks in Section 7.1 (i) to (v)"
-    relationship: background
+    relationship: other
     note: >-
       Reproduces the construction of Hopcroft and Kerr. The three diagonal methods of
       Section 7.1(i), two products each, are taken verbatim into the data file
```

Die `note`-Felder beider Einträge sind unverändert. Yang und die übrigen acht Quellen tragen weiter `relationship: background`. Der Bericht selbst ist der zweite Commit im Pull Request.

## Geprüfte Stellen

Gesucht habe ich im Stand `926ced2d` nach `background`, `relationship`, „Hintergrund" und nach den Namen Hopcroft, Kerr und Lacelle.

| Stelle | Gibt die Kennzeichnung `background` der beiden Quellen wieder? | Ergebnis |
|---|---|---|
| `lean/palomarRankNine/formalization.yaml`, `sources[2].relationship` (Hopcroft–Kerr) und `sources[3].relationship` (Lacelle) | ja | geändert auf `other` |
| dieselbe Datei, Kopfkommentar Zeilen 1–36 | nein; er nennt Lacelle als eigene Quelle, aber kein `relationship` | unverändert |
| dieselbe Datei, `project.description` (Abstract, METHODS, RELATION TO PREVIOUS WORK) | nein; Herkunft nur als Text, deckt sich mit den `note`-Feldern | unverändert |
| dieselbe Datei, `sources[0]` (original-proof), Notiz | nein; „identified separately below" | unverändert |
| dieselbe Datei, `automation`, `review.notes` | nein; kein `relationship` und kein „background" | unverändert |
| `lean/palomarRankNine/OVERVIEW.md` | nein | unverändert |
| `erkundung/stufe18/eintragstext-a9-fassung4.md`, Teil I und die Änderungsliste „Fassung 4" | nein; Z. 169 sagt nur „Dort steht Lacelle als eigene Quelle" | unverändert |
| `erkundung/stufe18/eintragstext-a9-fassung3.md` | nein | unverändert |
| `erkundung/stufe18/redteam/antworten.md` und die drei Lesungen unter `erkundung/stufe18/redteam/` | nein | unverändert |
| `erkundung/stufe18/chatgpt-s18-literaturwache-nachtrag.md`, `lit/WACHE.md` | nein | unverändert |
| `lean/prosa/s18_01_portierung.md`, `s18_06_schlusslauf.md`, `s18_abhaengigkeiten.md` | nein | unverändert |
| `lean/prosa/s18_11_palomar_nacharbeit.md`, Z. 189 (YAML-Auszug), Z. 208 („Wahl von `relationship: background`"), Z. 339–348 (Ausgabe des Prüfskripts) | ja | unverändert: Bericht von S18-11, historisches Protokoll |
| `verfahren/3x2x6-r30-hk71.json`, `lean/YangBounds/Upper3x2x6.lean`, `Upper3x2x9.lean`, `lean/MatMulRank/ChallengeRankNine.lean`, `SolutionRankNine.lean`, `README.md` | nein | unverändert |
| `palomar/ANFORDERUNGEN.md`, P-38 und P-39 | nein; erlaubt bei der Alternative „Original" für jede Quelle `background` oder `other` | unverändert |

Damit widerspricht nach der Änderung keine eingereichte Stelle der YAML, außer dem Bericht von S18-11. Dieser bleibt als historisches Protokoll stehen.

## YAML und Schema

1. **Strukturvergleich alt gegen neu** (PyYAML 6.0.3, `safe_load`, rekursiver Vergleich von Schlüsseln in Reihenfolge, Typen, Listenlängen und Werten). Ergebnis: genau zwei Abweichungen, beide Werte vom Typ `str`:
   ```
   ('.sources[2].relationship', 'value', 'background', 'other')
   ('.sources[3].relationship', 'value', 'background', 'other')
   Zahl der Abweichungen: 2
   ```
   Gleiche Schlüssel, gleiche Typen, gleiche Listenlängen; die `note`-Felder sind zeichengleich.
2. **Prüfskript aus S18-11** (`pruefe_yaml.py`, wörtlich aus `lean/prosa/s18_11_palomar_nacharbeit.md`, Pflichtfelder nach P-29 bis P-41). Auf der neuen Datei: `ALLES BESTANDEN`. Auszug:
   ```
   Größe Bytes: 40642 (Grenze 262144) True
   ok   eine Abbildung oben, ohne doppelte Schlüssel und Merge-Schlüssel
   ok   version: v0.4
   ok   project.description (9983 Zeichen)
   ok   source 'The tensor rank of 3x2 by 2x9 matrix multiplicatio': relationship=other, type=original-proof
   ok   source 'New lower bounds on tensor rank of (n,2,m) matrix ': relationship=background, type=paper
   ok   source 'On minimizing the number of multiplications necess': relationship=other, type=paper
   ok   source 'A catalog of fast matrix multiplication algorithms': relationship=other, type=paper
   ok   source 'Lower bounds for the multiplicative complexity of ': relationship=background, type=paper
   ...
   ok   Herkunft eindeutig: Alternative original
   ok   keine Quelle formalizes/adapts/independently-proves
   ALLES BESTANDEN
   ```
   Die Herkunftsalternative „Original" nach P-39 gilt weiter: Die einzige Quelle mit `type: original-proof` hat `relationship: other`, alle Quellen haben `background` oder `other`.

## Actions

Alle Läufe prüfen den Commit `371f8cc296eb0fd083968bd0f201090a7cb06e2f`. Die vier Läufe mit `workflow_dispatch` liefen auf dem Zweig des Pull Requests, der Lauf `pull_request` auf dessen Merge-Commit mit `stufe18`. Der Bericht selbst ändert keine Datei, auf die ein Workflow reagiert.

| Workflow | Lauf | Anlass | Ergebnis |
|---|---|---|---|
| Lean build (lean-project) | 51092319364 | workflow_dispatch | success (Job 157765312768) |
| Lean build (lean-project) | 51092384981 | pull_request | success (Job 157765532377) |
| Comparator | 51092323994 | workflow_dispatch | success (vier Jobs: frühere Paare, Paare der Stufen 16, 17 und 18) |
| Second run B-016 (zweitlauf-b016) | 51092328537 | workflow_dispatch | success (Job 157765346081) |
| Second run (zweitlauf) | 51092334045 | workflow_dispatch, `ref` = obiger Commit | success (Job 157765373155) |

## Offen und für den Begleitchat

- **Zweig.** Die Sitzung war für den Zweig `claude/nice-galileo-7b4n9i` eingerichtet. Er stand auf `main` (`621a627d`) und ist kein Vorfahr von `stufe18`. Ihn auf `stufe18` zu setzen, hätte einen Force-Push verlangt. Deshalb liegt die Arbeit auf dem neuen Zweig `claude/s18-12-herkunft-17979523338230`.
- **Kopfkommentar und `automation`.** Der Kopfkommentar der YAML zählt die Aufträge auf, die die Datei geändert haben („revised by task S18-11 …"), und `automation.methods[0].tool_setup` nennt „later revisions of this file (S18-10, S18-11)". S18-12 fehlt in beiden. Das widerspricht der YAML nicht; der Auftrag erlaubt nur Änderungen an widersprechenden Stellen. Ich habe beides deshalb nicht ergänzt.
- **Läufe auf `stufe18`.** Alle fünf Läufe oben sind grün. Sie liefen auf dem Zweig dieses Pull Requests. Nach dem Merge startet der Push auf `stufe18` die Workflows erneut. Den Merge gibt nur Justus frei. Diese Läufe stehen daher noch aus.
