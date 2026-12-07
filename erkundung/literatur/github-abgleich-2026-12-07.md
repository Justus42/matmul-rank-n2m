Außerhalb der Stufen, ungeprüft, kein Status.

# GitHub-Abgleich vor der nächsten Palomar-Einreichung (07.12.2026)

Anlass: Im Covering-Array-Projekt hat ChatGPT GitHub-Einträge gefunden, die Gemini Deep Research übersehen hatte. ChatGPT empfahl, für ⟨3,2,m⟩ einen gezielten GitHub-Abgleich zu machen. Gesucht werden sollen die Beweisbausteine der Steigung, nicht nur die Zahlen.

**übernommen (Quelle)** — Erster Abgleich von ChatGPT, von Justus im Chat übergeben:
- **Kein direkter Vorläufer** für das Stufe-14-Paket (Steigung 1647/340, Yang + 1 ab m = 12, jeweils über jedem Körper).
- **Nächstes externes Lean-Repo:** `fallnlove/mm325_proof` (Tsyganov u. a.), dieselbe Familie, aber nur R > 24m/5.
- **Methodisch nah:** `Oxelra-AI/Qiushi-Engine-Matmul-Research`. Dort erzwingt ein ausgeschöpftes Rangbudget Beziehungen zwischen den Faktoren. Der Satz betrifft aber ⟨3,3,3⟩ über F₂.
- **Warnhinweis:** `solven-eu/matmulcatalog` (`docs/LOWER_BOUNDS.md`) schreibt Hopcroft–Kerr für ⟨2,4,4⟩ die Untergrenze 26 zu. Im Original ist 26 die Obergrenze.

**hergeleitet (Prosa)** — Eigener Abgleich des Chats über die GitHub-Codesuche (REST, angemeldet). Gesucht wurde mit diesen Begriffen:
- die Zahlen „1647/340“, „402/83“, „24m+2“ und „24 * m + 2“;
- Ausdrücke wie „<3,2,m> lower bound“ und „rank_three_two“;
- Hopcroft–Kerr zusammen mit Lean;
- `matMulTensor` in Lean-Dateien;
- Brent-Gleichungen;
- Namen der Palomar-Organisation.

Treffer wurden flach geklont oder roh abgerufen und nur gelesen, nichts ausgeführt.

| Fundstelle | Inhalt | Bedeutung für uns |
|---|---|---|
| `Sergio280/lean-kronecker-tensor-rank` (Sergio Alejos Zapata, letzter Commit 10.10.2026; `KroneckerLean/RangoYang3.lean`, README) | Lean 4 mit Mathlib, ohne `sorry`. Formalisiert Yangs Schranken über jedem Körper, darunter `Rango.yang_teorema2_v2 : 24 * m + 2 ≤ 5 * R` für ⟨3,2,m⟩, m ≥ 1. Das README nennt dies „first machine-checked proof of the v2 bound“. Daneben Shitovs 7m ≤ 2R und Yang Theorem 1. Entstanden mit Hilfe von Claude. | **Im Repo bisher nirgends erwähnt.** Kein Vorläufer für 1647/340 oder Yang + 1. Es ist aber eine frühere, unabhängige Formalisierung von Yangs Schranke ⌈(24m+2)/5⌉, auf der unsere Kette aufbaut. Unser eigener Eintrag PALOMAR-2026-11-30-000043 sagt nur „which the development also formalises“, ohne Erstanspruch. Für künftige Einträge und `lit/` sollte die Quelle genannt werden. |
| `fallnlove/mm325_proof` | Lean-Beweis von R > 24m/5 (Tsyganov u. a.). | Im Projekt bekannt (frühere Abhängigkeit, in S5-03 entfernt). |
| `solven-eu/matmulcatalog` | Katalog, Fehlzuschreibung zu ⟨2,4,4⟩ (s. o.). | Im Projekt bekannt (S7-04). Für unsere Familie ohne neue Schranke. |
| `GasStationManager/VibeRegistry` (`overlay/palomar/PALOMAR-2026-11-30-000043.json`) | Spiegel unseres eigenen Palomar-Eintrags 24k + 11. | Kein fremder Fund. |
| `joshlf/pnp` (`PNP/MatrixMulTensorRankHK71Atlas.lean`, Commit 07.12.2026) | Lean-Atlas zu Strassen und Hopcroft–Kerr, R(⟨2,2,2⟩) = 7 über jedem Körper. | Anderes Format. |
| `thatnealpatel/proofs` (`Proofs/BilinearComplexity/…`) | Lean zu bilinearer Komplexität: Flattening, Winograd, ⟨3,3,3⟩-Kontraktionsprofile, Baur. | Anderes Format, nichts zu ⟨3,2,m⟩ gefunden. |
| `drakestapleton/omega-principia`, `drakestapleton/omega-fmm` | Lean-Dateien mit Flip-Graph-Identitäten über F₂ und ⟨2,3,3⟩ Rang 15. | Nichts zu ⟨3,2,m⟩. |
| `google-deepmind/formal-conjectures` (`FormalConjectures/Arxiv/0805.3777/TensorRank.lean`) | Formulierte Vermutungen zum Tensorrang (maximaler Rang). | Nicht unsere Familie. |

**offen** — Nicht abgedeckt:
- Release-Anhänge, Pull Requests und Issues fremder Repos;
- Zenodo;
- Zusatzdateien zu arXiv-Arbeiten;
- Repos außerhalb von GitHub.

Die Codesuche findet nur indizierte Standardzweige. Bausteinbegriffe wie Paarraum, Defekt oder gerichteter Rang sind zu allgemein für die Codesuche und wurden nur in Kombination mit Lean-Namen gesucht. Für 1647/340 und Yang + 1 ab m = 12 wurde kein Vorläufer gefunden. Das ist kein Beleg für Neuheit.

**hergeleitet (Prosa)** — Empfehlung für die Einreichung nach Stufe 14:
- In `lit/QUELLEN.md` und in den Metadaten des Eintrags `Sergio280/lean-kronecker-tensor-rank` als frühere Formalisierung von Yangs Schranke nennen.
- Keinen Erstanspruch auf die Formalisierung von Yangs Schranke erheben.
- Die Literaturwache der Stufe 14 (Tor, Punkt 5) kann diesen Fund übernehmen. Ob und wie, entscheidet Justus bzw. der Orchestrator.
