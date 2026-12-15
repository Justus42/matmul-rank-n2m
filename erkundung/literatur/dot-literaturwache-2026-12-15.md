Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz: Literaturwache von Dot (15.12.2026)

Von Justus übergeben, unten unverändert. Abgelegt vom Begleitchat. Die Links sind nicht nachgeprüft, die fremden Beweise nicht gelesen.

**Einordnung (Begleitchat):**
- **Peng und Wu** (GitHub `zxcipo753/all-field-matmul-lower-bounds`, 9.12.2026) benutzen nach Dot in einer Proposition zu ⟨3,4,4⟩ unseren Rang R(⟨4,2,4⟩) = 26 (B-034) als Baustein. Das ist die erste bekannte fremde mathematische Weiterverwendung eines unserer Einträge. Für kleinste Dimension 3 gehören Peng–Wu und Stapleton (`erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md`) künftig zur Pflichtlektüre.
- **Leaps** führt ⟨2,4,5⟩ über ℂ noch mit 31 bis 32. Unsere Lean-Untergrenze 32 (`n425_rank_ge_final`) schlösse diesen Eintrag über ℂ. Eine Meldung schreibt Justus (Regel 9), frühestens nach den Palomar-Einträgen.
- **Lille** führt ⟨2,3,16⟩ noch mit 80, unser B-043 gibt 79.
- **Eriksson** (AIRR) setzt das Polyeder aus unserem Repo voraus; seine Steigungen liegen unter unserem 165/34.
- Kein direkter Konkurrent für Yang + 1, ⟨4,2,5⟩, m = 9 bis 12 oder Pappus gefunden.

---

## Text von Dot (unverändert)

Ja, die breitere Suche hat einen Stapleton-ähnlichen Fund gebracht: Peng und Wu haben ein GitHub-Manuskript, das euren 424-Satz tatsächlich in einem Beweis verwendet. Einen neuen direkten Konkurrenten für Pappus, m=9–12, 425 oder die Yang+1-Familie habe ich dagegen nicht gefunden.
Der wichtigste Fund: [Peng und Wu, 9. Dezember](https://github.com/zxcipo753/all-field-matmul-lower-bounds) beanspruchen die Untergrenzen 26, 32 und 37 für ⟨3,3,4⟩, ⟨3,4,4⟩ und ⟨4,4,4⟩ über jedem Körper. Das ist eine andere Arbeit als ihr bisher bekannter F₂-Preprint. Die drei Hauptschranken beruhen auf Yang. Aber in einer [separaten Proposition zu ⟨3,4,4⟩](https://github.com/zxcipo753/all-field-matmul-lower-bounds/blob/46e9f514059d7604095c854c061963a5dc93d13/all-field-matmul-lower-bounds.tex#L477-L489) setzen sie euren Rang 26 statt Yangs 25 ein: Damit schrumpft die zulässige Belegung einer projektiven Linie von bis zu vier Produkttermen auf höchstens zwei. Das ist externe mathematische Weiterverwendung, nicht bloß eine Zitation oder ein Katalogeintrag. Es ist aber weder eine unabhängige Prüfung eures Beweises noch ein Ausschluss von Rang 32 bei ihnen.
Direkt in ⟨3,2,m⟩ bleibt [Eriksson](https://airr.science/papers/ARR-2026-2RB6E9VZMG86RT9Z/versions/v1/) der engste Treffer. Seine Steigungsverbesserungen setzen das aus eurem Repo übernommene Polyeder voraus; selbst die mit Zusatzhypothese genannte Steigung 606/125 liegt unter eurem [Lean-geprüften 165/34](https://github.com/Justus42/matmul-rank-n2m/blob/main/STATUS.md). Auf der Konstruktionsseite fand ich in Avivs Archiv, in Stapletons 71er-Liste und in den Katalogen keine alternative Pappus-Familie. Als Stichproben führt [Lille für m=16 noch 80](https://fmm.univ-lille.fr/2x3x16.html) statt eurer 79, und [Leaps führt für 425 über ℂ noch 31–32](https://leapsinbounds.org/constants/matmul-rank-2-4-5/).
Ich habe neben arXiv und Palomar auch GitHub-Repos und PRs, Zenodo/Interplane, AIRR, Hexagon und aiXiv durchsucht, mit vertauschten Formatdimensionen und nach Beweisbegriffen. Meine Empfehlung: Einreichungsreihenfolge nicht ändern. Für innere Breite 3 würde ich künftig Peng/Wu neben Stapleton als Pflichtlektüre nehmen. Ihre Arbeit zeigt schon konkret, welchen Nutzen eure exakten kleinen Ränge als Bausteine für andere Formate haben. Die neuen externen Beweise habe ich dabei nicht vollständig nachgeprüft.
