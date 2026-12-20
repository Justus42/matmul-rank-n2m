# Auftrag S18-02 (Stufe 18): Literaturwache, an ChatGPT in einem eigenen Chat

Auftraggeber: Begleitchat, Koordination in Stufe 18. Grundlage: `PROTOKOLL.md` Version 0.22, Abschnitt 3 „Stufe 18“ („Literaturwache“, „Abbruchregel 3“) und Abschnitt 7. Ein Ziel. Ergebnis als **eine .md-Datei**.

## Gegenstand

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich lesbar). Stufe 18 will diesen Satz einreichen: **R(⟨3,2,9⟩) = 45 über jedem Körper**, also tensorRank K 3 2 9 = 45 für jeden Körper K. Die Obergrenze 45 ist Hopcroft–Kerr. Neu wäre die untere Schranke 45 über jedem Körper.

## Fragen

1. **Zusatzfrage der Stufe:** Ist R(⟨3,2,9⟩) = 45 oder eine untere Schranke R(⟨3,2,9⟩) ≥ 45 irgendwo bekannt, über einem bestimmten Körper oder über allen? Nenne zu jedem Fund die Aussage, den Körper und die Quelle. Mindestens nachzusehen:
   - Yang, arXiv:2609.14393 (neueste Fassung; dort 44 ≤ R);
   - Hopcroft und Kerr (1971) zur Obergrenze;
   - Bläser (1999, 2003) und Folgerungen daraus für ⟨3,2,m⟩;
   - Ergebnisse über endlichen Körpern, besonders 𝔽₂ (Wang, arXiv:2603.07280; Sun; Peng und Wu; Tomar);
   - Palomar (palomar-registry.org): alle Einträge zum Tensorrang von Matrixmultiplikation, auch unsere eigenen (PALOMAR-2026-12-16-000056, PALOMAR-2026-12-19-000180).
2. **Die Punkte aus Abschnitt 7 des Protokolls:**
   - neue Fassungen von arXiv:2609.14393 und arXiv:2609.22054;
   - neue Commits im Repo fallnlove/mm325_proof;
   - neue arXiv-Arbeiten zu „tensor rank“, „matrix multiplication“, „lower bound“ in cs.CC seit dem letzten Eintrag in `lit/WACHE.md`;
   - im Repo github.com/openai/math: neue Commits, neue Familien in `CONTENTS.md`, neue Verzeichnisse in `preprints/`;
   - Palomar wie oben.

Sieh jede Quelle direkt nach. „Nicht gefunden“ ist nur mit genannter Suche ein Befund.

**Abbruchregel 3:** Findest du eine fremde Arbeit, die R(⟨3,2,9⟩) ≥ 45 über jedem Körper beweist, schreibe das als erste Zeile des Berichts und höre auf.

**Abbruchregel für dich:** Nach der Zusatzfrage und den Punkten aus Abschnitt 7 bist du fertig. Keine Bewertung unseres Beweises, keine weiteren Formate.

## Lieferung

Ein Bericht `s18-02-literaturwache.md` mit Datum, einer Tabelle (Quelle, Aussage, Körper, Verhältnis zu R(⟨3,2,9⟩) = 45) und den Punkten aus Abschnitt 7 einzeln, je mit Link und Stand (Fassung, Commit oder Datum). Statuswörter nur „vermutet“. Attribution im Kopf: „OpenAI ChatGPT (genaue Modellversion nicht verifiziert)“.
