# B23-Kern, m=15

`PYTHONSAFEPATH=1 sh run.sh` (POSIX, ausschließlich Python 3 Standardbibliothek
und SHA256-Vergleich; kein Internet). Das Paket bearbeitet die 81 Kernzeilen.
Maximal zwei Prozesse gleichzeitig, gemessen 477 Sekunden Wandzeit, Code 0.
Die Eingabedateien stammen aus dem Lesestand fed08b25f9aa0a08239189084e9f7652292eac95.
Die drei ursprünglichen Modelle, 81 Zeilen, Git-Blob-SHAs und SHA256 sind
unter data/ angegeben; keine fremden Berichte enthalten.

Programmfolge:
- extend.py: Transporter und universelle volle K1-Projektion.
- fullblocks.py: sämtliche echten Ausnahme-W-Basen und Einzel-/Dreierfarben.
- dedup.py: lokale, auch für den letzten Preis gültige Duplikatprüfung.
- dual.py: gemeinsame Kern-Farbmasken mit vollständigem Signaturraum.
- paired3.py: ein gemeinsames freies Label, Verlustbudget und Fano-Summenbit.
- saturation.py: volle lokale Farboberraumspannen (sauberer Punkt).
- extra.py: eigene Ausnahme-Koordinaten je Punkt im selben gemeinsamen Farbtest.
- endu2.py: zusätzlicher unabhängig fortgesetzter u=2-Restlauf.
- summary.py, probes.py: exakte Registerabdeckung, Endregister, Gegenproben.

Die älteren eigenen Grundroutinen diag.py, endom.py, corefinal.py,
coreorbit.py und lin.py werden nur importiert. Die endgültige Erzeugung
nutzt keinerlei fremde Berichte oder externe Programme.

Die Zwischenregister bezeichnen positive notwendige Obermodelle oder
CAPs; sie sind keine Faktorlisten. Kein CAP verbleibt am Ende.
Die Datei rest.jsonl ist leer. Der Bericht enthält die bedingten
Eingänge und die vollständige Herleitung der neuen Farbenbedingungen.
