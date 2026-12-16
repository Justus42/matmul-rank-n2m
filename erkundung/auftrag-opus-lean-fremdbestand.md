Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gibt es unsere fehlenden Lean-Bausteine schon anderswo?

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 10, 11, 15) und Abschnitt 11.3 von `PROTOKOLL.md` (Lizenzregel).

## Hintergrund

Die Machbarkeitsanalyse (`erkundung/opus-machbarkeit-plus-eins-paket.md`) nennt Bausteine, die in unserem Mathlib-Stand fehlen. Sie sind der Grund, warum ⟨4,4,5⟩ ≥ 44, Stapleton + 2 in Bereichen und ⟨5,2,5⟩ ≥ 39 nicht in ein bis drei Wochen in Lean gehen. Unser Stand ist Mathlib `fc4f59e…` (`lean/lakefile.toml`), Lean v4.36.0.

Inzwischen gibt es große fremde Lean-Bestände. Der wichtigste ist Google DeepMinds **Formal Papers** mit der Bibliothek **PaperLib**: eine Sammlung von Formalisierungen von Forschungsarbeiten, veröffentlicht Anfang Dezember 2026, auf Mathlib, TauCeti, cslib und cslib-frontier. **Achtung:** PaperLib führt „megatheorems“ als Axiome ein. Für uns zählt nur, was ausschließlich von `propext`, `Classical.choice` und `Quot.sound` abhängt; Palomar und der Comparator verlangen das.

## Gesucht

Für jeden Baustein: Gibt es ihn in einer dieser Quellen?
- neuere Mathlib seit unserem Stand;
- PaperLib und die Formal-Papers-Repositorien;
- LeanCamCombi (Kneser für Gruppen, Bakšys–Dillies);
- TauCeti, cslib;
- weitere, die du findest.

Wenn ja: genauer Name, Aussage, Abhängigkeit von Axiomen, Lizenz, Lean- und Mathlib-Version und Aufwand der Übernahme in unser Paket.

1. **Segre-Dimensionssatz** bzw. projektiver Dimensionssatz: Schnitt von Varietäten, Dimension der Segre-Varietät, Dimension determinantieller Varietäten. Gebraucht für (7), (KD) und (DG) und für ⟨4,4,5⟩ ≥ 44 (Machbarkeit §2.2, §2.3).
2. **Linearer Kneser-Satz:** Mirandola–Zémor, arXiv:1501.06419, Thm 3.3, Lemma 2.7. Dazu Hou–Leung–Xiang und Bachoc–Serra–Zémor. Gebraucht für (K-DG), Stapleton + 2 in Bereichen und ⟨4,2,m⟩.
3. **Hilbertfunktionen:** Macaulay-Schranke, Gotzmann-Persistenz. Gebraucht für MAC-K (Fable, `erkundung/radar/fable-schur-stabilitaet.md`) und (MAC2) (`erkundung/fable-333-plus-eins.md`).
4. **Kurven und Flächen** für ⟨5,2,5⟩, Zustand 71 (`erkundung/n2n/opus-gegenlesung-525-rest.md` §4):
   - Klassifikation der Varietäten minimalen Grades (Xambó 1981, Eisenbud–Harris);
   - Riemann–Roch auf Kurven, arithmetisches Geschlecht;
   - Gruson–Lazarsfeld–Peskine;
   - generische Flachheit und Offenheit geometrischer Integrität.
5. **Räume von Matrizen beschränkten Rangs** (Atkinson–Lloyd, Eisenbud–Harris).
6. **Unser eigenes Gebiet:** Sind Arbeiten zu unteren Schranken für Matrixmultiplikation in Formal Papers formalisiert? Etwa Bläser 1999/2003, Landsberg, Yang (arXiv:2609.14393), Stapleton, Peng–Wu, Nazarov. Wenn ja: Was steht dort, mit welchen Axiomen, und berührt es unsere Sätze (Vorwegnahme, Widerspruch, nutzbare Bausteine)?

## Ergebnis

Bericht `erkundung/opus-lean-fremdbestand.md` mit einer Tabelle:

| Baustein | Quelle | Name | nur Standardaxiome? | Lizenz | Version | Übernahmeaufwand |
|---|---|---|---|---|---|---|

Dazu eine Neuschätzung der Machbarkeit für ⟨4,4,5⟩ ≥ 44, (K-DG), ⟨3,3,m⟩ und ⟨5,2,5⟩ ≥ 39, falls Bausteine gefunden werden.

## Regeln

- Prüfe Axiome mit `#print axioms` an einem tatsächlichen Bau, wo möglich. Sonst lies die `formalization.yaml` bzw. die Quelle und markiere „nicht gebaut“.
- Übernimm keinen fremden Code ins Repo. Das hier ist nur eine Bestandsaufnahme. Für jede spätere Übernahme gilt die Lizenzregel 11.3.
- Keine Fremdmodelle, keine Subagenten.
- Rechenblöcke höchstens 30 Minuten. Ein Bau großer Bibliotheken ist nicht nötig, wenn ein Cache fehlt; dann genügt die Textsuche mit Markierung.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
