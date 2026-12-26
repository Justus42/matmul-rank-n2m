# Nachtangriff 14.3 H5 θ=2 — ungesättigte Restzweige

`PYTHONSAFEPATH=1 sh run.sh` (POSIX sh, Python 3, C++17, cmp, sha256sum). Ein Rechenprozess gleichzeitig; keine Netzzugriffe, kein Lean. Im temporären Arbeitsverzeichnis werden alle Referenzregister neu erzeugt und byteweise verglichen. Der absichtlich falsche Scalar-Kontrolllauf muss Code 1 liefern, der Gesamtlauf Code 0.

Die Eingaben sind die zwei Endregister aus dem unmittelbar vorangehenden Bericht `chatgpt-14-3-h5-saettigung.md`. Sie sind noch nicht gegengelesen; exakte Eingabeprüfsummen in `ref/input.sha256`.

- `relations.cpp`, `relation9.py`, `relation10.py`: rohe Orientierungen des einzigen Gruppenworts und vollständige Koeffizienten-/Rohkernel-Lifts.
- `relation_control.py`: alternative direkte Prüfung aller 54 Modelle und aller gruppierten Teilmengen.
- `scalar.py`, `triple.py`: gemeinsame lineare Scalar-Bedingung; `scalar_control.cpp` komplett unabhängige native Bitaufzählung und Matrixproduktkodierung, mit absichtlich verfälschter Gegenprobe.
- `slots.py`: vollständiger Cliquen-/Dreiertest des zweidimensionalen fehlenden Relationsraums.
- `defect.py`, `defect_direct.py`, `rank10.py`, `length10.py`, `extra.py`, `ranklo_fast.py`: Farb-Koeffizientenpreis und lokalisierte fehlende Slotmuster; vollständige Inaktivabdeckung im Rang-zehn-Zweig.
- `rawlo.py`, `rawlofast.py`: gemeinsamer roher Label-/Aktivtest, inklusive k=1-Hebung, beim niedrigen Inaktivrang.
- `u8.py`, `u8raw.py`, `u8joint.py`, `inact8.py`: gemeinsames kanonisches Fünferbild für die letzten vier Zweige; 70 tatsächliche U-Prüfungen und sechs letzte gemeinsame rohe Aktivprüfungen, alle einzeln aufgeführt.
- `map_control.py`: wirklicher lower graph, der ohne Farb-Koeffizientenpreis die aktiven Einzelwerte erlaubt und mit diesem Preis nicht.
- `qrel_input.py`, `qrel.cpp`: unabhängiger zusätzlicher Breite-3/4-Quotienten-Oberraumtest für alle 918 gebündelten κ₀=10-Relationsträgerfälle; nicht in der Hauptausschlusskette nötig.
- `final_night.py`: Endabgleich jeder Originalzeile und jedes Zweigs; `ref/final-night.jsonl` ist das (leere) Endregister.

Übernommene eigene Helfer `check.py`, `common.py`, `uone.py`, `plane.py`, `rest.py`, `saturation.py`, `quotient.py`, `length.py`, `lengthlo.py` enthalten auch Funktionen aus früheren Untersuchungen. Keine fremden Berichtstexte. `repo-blobs.txt` dokumentiert den vorangehenden Lesestand und die Herkunft der Eingangsregister.

PASS in einem Zwischenregister bedeutet nur, dass notwendige Bedingungen bestanden werden. Kein Suchlimit wird zum Ausschluss gezählt. Alle Ausschlüsse unter den im Bericht bezeichneten Eingängen.

Vollständiger Referenzlauf: 386,62 Sekunden, Code 0, ein Rechenprozess.
