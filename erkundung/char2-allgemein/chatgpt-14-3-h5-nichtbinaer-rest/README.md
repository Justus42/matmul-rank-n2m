# H5, nichtbinäre θ=2-Reste
`PYTHONSAFEPATH=1 sh run.sh` (POSIX sh, Python 3, Standardbibliothek, cmp, sha256sum).
Der Lauf arbeitet in einem temporären Verzeichnis; Eingaben und Referenzen werden nicht überschrieben.
Höchstens zwei laufende Rechenprozesse. Keine Netzverbindung, keine Lean-Installation nötig.

- input/: die beiden vorhandenen Eingangsregister, unverändert.
- src/check.py, common.py, uone.py, plane.py: eigene Prüfer aus H5NB, Blob-identisch.
- src/rest_first.py: isolierter erster Roh-/Bildfilter für u=1.
- src/rest.py: gemeinsamer Haupttest, inklusive aller sieben Kontraktionen.
- src/length.py, pilot.py: begrenzter tatsächlicher Aktiv-/Inaktiv-Längenpilot. Ein LIMIT bleibt immer im Endregister.
- src/independent.py: direkte Signaturaufzählung, affiner Kernel-Eichtest, f1-Gegenprobe und absichtlich verfälschte Variante.
- ref/: Referenzregister, Vergleiche, vollständiger Replay und Laufzeit.
- ref/summary.out: vollständige Indexdifferenzen und Reststatistik. Alle Indizes sind nullbasiert im ursprünglichen H5NB-Eingangsregister.
- ref/pilot-u*.jsonl: finale Restregister; die letzten Markierungen sind PASS, LIMIT bzw. NOT-ENUMERATED. Kein PASS bezeichnet eine vollständige Zerlegung.

Vollständiger Referenzlauf: 306,3 s (5 min 6 s), Code 0.
