# m15-sk-eins — reproduzierbares Kurvenregister

Lesestand 709e2500f367e1cf82e4f16134095d3ec7f27e96. Quelltexte und
mathematische Herleitungen im begleitenden Markdown-Bericht. Keine Änderung
am GitHub-Repo, keine Kopien fremder Berichte. `SOURCES.gitblob` gibt deren
Git-Blob-IDs an. `input/liftiso.jsonl` ist das autorisierte numerische
Vorgängerregister (46 T-Tafeln / elf Vertreter); `tables.txt` enthält dieselben
elf Repräsentanten zeilenweise. `input.sha256` prüft sie vor jedem Lauf.

Start: `PYTHONSAFEPATH=1 sh run.sh` (C++17, g++, Python 3, sha256sum, cmp).
Sämtliche Rechnungen exakt binär bzw. in GF(4), GF(8), GF(16); kein Fremdsolver.
Zwei gleichzeitige rechenintensive Prozesse, Referenzen am Schluss.

- f4.cpp / aut.py / orbit.cpp: Spezialfarben-Raumatlas, Labelautomorphismen,
  vollständige Überdeckung. Die große generierte Datei f4.txt wird über
  ref/f4.sha256 verglichen.
- curve.cpp: L bzw. Q, polynomialer lokaler Faktorraum und 45 Zielrichtungen.
  Delta-Modus lässt den möglichen Relationsrangabfall bei GF(8)/GF(16) eigens zu.
- coarse.cpp: primitive Relation, gemeinsamer Rohsignaturraum, Q-Normalenkanal.
- blocks.cpp: tatsächliche Einzel-/Dreier-Ausnahmefarben gemeinsam.
- compress.py: explizite invertierbare Symmetrien innerhalb des erhaltenen
  Kurvenregisters; keine Behauptung minimaler Orbitzahl.
- probes.py: unabhängige GF(4)-Linearcombinationen, Atlaswechsel, reine Fano-Spannen,
  absichtlich falsche Wechsel und Punktmarken.

`Lblocks-rest.txt` / `Qblocks-rest.txt`: r P Q u code marks raw [choiceIndex tagIndex ...].
Nullbasierte T- und Auswahlindizes. P,Q haben je Label drei Koeffizientenbits.
Code 1 = ein exakter notwendiger S-Zeuge; 2 = Kappung; 3 = nur gröberer notwendiger
Test, vollständige S-Auswahl noch offen. Bei Blockkappe fehlen die Auswahlindices.
Keine Kappung wird als negativer Fall gewertet.
`compressed.jsonl`: vollständige erhaltene Kurven–u-Liste, gruppiert mit
expliziten binären Wechseln und Elternpfaden. Keine Faktorliste eines 74ers.
Referenzen enthalten alle wesentlichen Zwischenstufen, auch leere Delta-Register.

`continue.cpp` / `finalize.py`: zweite exakte Runde ausschließlich auf je einem
Vertreter der 1092 rein gekappten/groben Zwischenbahnen, mit vergrößerten Grenzen.
`ref/final-compressed.jsonl` ist die kleinste gelieferte Restliste: 495 Bahnen,
davon 308 mit einem gefundenen notwendigen Signaturraum, 187 weiterhin CAP
(alle L bei u=3). `ref/continuation.log` gibt die Tafel pro T und u an (Spalten
Resultat 0/1/2/3). `ref/continue.txt` dokumentiert jede der 1092 Entscheidungen.
