# S16-07: Kürzung der Metadaten des Pappus-Eintrags

Auftrag: `erkundung/stufe16/s16-07-auftrag-yaml-kuerzung.md` (main bei `3e59c19`). Eine Claude-Code-Sitzung. Keine Subagenten, keine Fremdmodell-Anfrage.

## Was geändert wurde

`lean/palomarPappus/formalization.yaml` ist durch `erkundung/stufe16/yaml-kuerzung/formalization.yaml` von `main` (`3e59c19`) ersetzt, Byte für Byte. SHA-256 der eingesetzten Datei: `8759d918ab5422693a0977d7e75e4dd4ce996bf3fa44fb4c238fa496f371cba0`, gleich dem Wert im Auftrag.

Die erste Fassung der Vorlage (SHA-256 `826442f3…b31b93`) wurde nicht eingesetzt. Auf Rückfrage hat der Begleitchat Auftrag und Vorlage in PR #1103 geändert.

## Prüfungen (PyYAML 6.0.3, alte Datei von `bebced2`)

1. **Länge von `project.description`:** 9912 Zeichen (vorher 14584). Nur ASCII-Zeichen, kein abschließender Zeilenumbruch. Der Auftrag nannte höchstens 9900 Zeichen. Auf Rückfrage hat der Begleitchat entschieden, dass Palomars Grenze von 10000 Zeichen gilt; die 9900 waren sein Puffer und entfallen. 9912 liegt unter 10000.
2. **Rollen:** Quelle 1 hat sieben Beitragende, die längste Rolle hat 196 Zeichen (ChatGPT, vorher 231). Die anderen Rollen haben 51 bis 151 Zeichen. Die Quellen 2 und 3 haben keine Beitragenden. Jede Rolle hat höchstens 200 Zeichen.
3. **Rest der Datei:** Ohne `project.description` und ohne die Rolle von Beitragendem 2 in Quelle 1 sind alte und neue Datei als Datenstruktur gleich. Die Rolle ist die einzige, die sich ändert:
   - alt: „Coefficient certificates for width 13, the binary certificates for widths 16 and 18 and the three certificates for width 25; coordinates from a ChatGPT report used in the formalized net realization; cross-reading of the entry text.“
   - neu: „Coefficient certificates for width 13, the binary certificates for widths 16 and 18 and the three for width 25; coordinates used in the formalized net realization; cross-reading of the entry text.“
4. **Sätze der neuen Beschreibung:** 73 Sätze, die Abschnittsüberschriften in Großbuchstaben mitgezählt. 71 kommen sinngemäß in Abschnitt I von `erkundung/stufe16/eintragstext-pappus.md` (main) vor. Kleine Abweichungen im Wortlaut ohne neuen Inhalt: „the verification record is given in review.notes“ statt „in the entry“, „Claude Fable 5.2“ statt „Claude Fable“ (die Version steht unter `sources`), der Dateipfad der Herkunftstabelle. Der Satz zu Näherungs- und kommutativen Zählungen lautet wie in I.4 „do not by themselves give exact bilinear algorithms of the same length“.

   Zwei Stellen stehen nicht in Abschnitt I, weil dort in I.4 der Platzhalter „[TO FILL: date and result of the final literature watch.]“ steht:
   - „As consulted on 13 December 2026, …“: Abschnitt I sagt „in December 2026“.
   - „Our final search on 13 December 2026 (these catalogues, arXiv to 11 December 2026, the Palomar registry, Zenodo, openai/math and a web search) found no earlier published exact bilinear algorithm for <3,2,m>, or any permutation of its dimensions, with fewer than 5m products, and no published lower bound by others with leading coefficient above 24/5 over every field.“

   Nach Entscheidung des Begleitchats sind beide Stellen gegen zwei andere Quellen zu prüfen. Sie sind dort gedeckt:
   - `lit/WACHE.md` (main), Eintrag „13.12.2026 (Stufe 16, Auftrag S16-06)“: Abfragen am 13.12.2026; Perminovs `docs/ranks.md` gelesen am 13.12.2026; cs.CC-Wochenliste bis 11.12.2026; Register Palomar, Zenodo, openai/math, Websuche. Die Zusatzfrage ergab kein fremdes exaktes bilineares Verfahren für ⟨3,2,m⟩ oder eine Permutation mit weniger als 5m Produkten. Die höchste fremde Steigung über jedem Körper bleibt 24/5.
   - Die eingereichte Beschreibung auf `bebced2` enthält beide Stellen ausführlicher („read 13 December 2026“ bei den Katalogen; „In our final literature search on 13 December 2026 (the catalogues above, arXiv up to the cs.CC listing of 11 December 2026, the Palomar registry, Zenodo, the openai/math repository and a general web search) …“).

   Keine neue Behauptung und keine neue Zahl gegenüber diesen Quellen.

## Diff

`git diff --stat bf93665` (Kopf von `stufe16`) zeigt vor dem Commit nur `lean/palomarPappus/formalization.yaml` (115 Einfügungen, 186 Löschungen). Mit dem Commit kommt dieser Bericht hinzu. Nach Entscheidung des Begleitchats ist der Diff gegen `bf93665` maßgeblich. Gegenüber `bebced2` zeigt er zusätzlich den Bericht von S16-06 (`lean/prosa/s16_06_schlusslauf.md`); das ist erwartet.

Keine anderen Dateien unter `lean/` oder `.github/` geändert, keine Lean-Dateien.
