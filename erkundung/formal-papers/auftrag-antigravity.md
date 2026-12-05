Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Durchsicht von Google DeepMind „Formal Papers“

Modell: **Gemini 4 Neon**, Reasoning: **hoch**. Nur lesen und berichten; keine Lean-Builds nötig, keine Änderungen an fremden Repos, keine Issues oder Kommentare dort.

## Hintergrund

Google DeepMind hat Anfang Dezember 2026 „Formal Papers“ veröffentlicht: KI-erzeugte Lean-4-Formalisierungen von rund 28 000 Arbeiten, organisiert in Repos nach Zeitraum (`google-deepmind/formal-papers` und Begleit-Repos), auf Basis der Bibliothek PaperLib. Unbewiesene Literaturzitate stehen dort als `@[megatheorem]`-Axiome; je Arbeit gibt es eine `formalization.yaml`, ein README mit Zuordnung der Sätze und „Formalization Notes“.

Unser Projekt (dieses Repo, `README.md` und `lit/QUELLEN.md`) beweist untere Schranken für den Tensorrang von ⟨3,2,m⟩ und ⟨4,2,4⟩ in Lean 4.36.0 mit eigener Definition `tensorRank` (`lean/MatMulRank/Definitions.lean`).

## Aufgaben

1. **Suche** in den Formal-Papers-Repos nach Formalisierungen dieser Arbeiten (Titel, arXiv-Nummer, DOI): Hopcroft–Kerr 1971 (⟨2,2,n⟩ ≥ ⌈7n/2⌉, ⟨2,3,3⟩), Bläser 1999 und 2003, Jason Yang (untere Schranke für ⟨3,2,m⟩), Tsyganov–Parkina–Samsonov–Rakhuba (arXiv:2609.22054), Alekseyev, Burichenko, Chengu Wang (arXiv:2603.07280), „The rank of 3x3 matrix multiplication over F2 is 23“ (arXiv:2610.11823), sowie alle weiteren Arbeiten zu Tensorrang oder bilinearer Komplexität von Matrixmultiplikation. Nenne für jeden Treffer Repo, Pfad und Commit.
2. **Für jeden Treffer:** Welche Sätze sind formalisiert, sind sie frei von `sorry`, welche `megatheorem`-Axiome hängen daran (`#print axioms` bzw. `formalization.yaml`), was steht in den „Formalization Notes“ (insbesondere: Fehler, Lücken oder Widerlegungen)?
3. **Definitionen:** Wie ist dort Tensorrang bzw. bilineare Komplexität definiert (Körper beliebig, Charakteristik)? Passt das zu unserer Definition in `lean/MatMulRank/Definitions.lean`, oder wäre eine Brücke nötig?
4. **Nutzen für uns:** Gibt es (a) Hilfssätze, die wir statt eigener Beweise nutzen könnten (Lizenz Apache 2.0, unsere Lizenzregel steht in `PROTOKOLL.md` Abschnitt 11.3), (b) eine formalisierte Fassung des Hopcroft–Kerr-Arguments für ⟨2,2,n⟩, die als Vorlage für ein Spaltenlemma ⟨3,2,m+1⟩ gegenüber ⟨3,2,m⟩ dienen könnte, (c) Notizen, die Ergebnisse betreffen, auf die wir uns stützen (Yang, Tsyganov et al., Hopcroft–Kerr)?

## Form und Lieferung

- Bericht `erkundung/formal-papers/bericht-antigravity.md`, Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“; jeder Absatz mit der Marke „übernommen (Quelle)“ (mit Repo, Pfad, Commit), „hergeleitet (Prosa)“ oder „offen“. Nie „bewiesen“ oder „gelöst“.
- Keine Treffer ist ein gültiges Ergebnis; dann die Suchwege nennen.
- Ein Zweig und ein Pull Request an `main` dieses Repos. Falls Antigravity nicht pushen kann: Bericht als Datei an Justus.
- Nicht ändern: alles außer der Berichtsdatei.
