# Prüfer H5 nichtbinär (10e6231f63aeb09b2fb7caa60ff1f83f22397d96)

Ausführung: `sh run.sh`. POSIX-sh, Python 3 (Standardbibliothek), sha256sum, cmp. Keine Installationen. PYTHONSAFEPATH wird auf 1 gesetzt. Höchstens zwei Prozesse gleichzeitig.

- input/: die drei originalen H5-Eingangsregister. Originalindizes nullbasiert.
- src/check.py: Schlüsselauswahl, affiner Relationspreis, Koeffizientenwachstum und notwendige Mehrebenenränge u=0.
- src/common.py: gemeinsame untere Rechtsgraphen und Verdrehungsschnitt u=0.
- src/uone.py: alle formalen Koeffizientenrelationstypen, sichtbare Koeffizienten und KMC, gemeinsamer Sechsraum und lineare Signaturprüfung u=1.
- src/plane.py: begrenzter gemeinsamer Bildraumtest, Normalenspann und Bild-Brent-Inklusion. Nur min(beta)=6 bei u=0, alle theta=2-Zeilen bei u=1. LIMIT und NOT-ENUMERATED werden **behalten**. PASS ist nur ein Bildraum, keine Zerlegung.
- src/independent.py: eigenständige affine Kernelzählung, zwei reale theta=3-Gegenproben und absichtlich verfälschte Mehrebenenbedingungen.
- ref/: Referenztexte, Prüfsummen, beide vollständigen Restregister. run.sh erzeugt work/ neu.
- Die Restregister enthalten Originalzeilennummer, ursprüngliche Maskenzeile, tatsächliche Schlüsselauswahl, Kern- und Koeffizientenmodell und Status des Bildraumtests. Abhängigkeiten siehe Bericht.

Der Prüfer zeigt notwendige Unvereinbarkeit unter den übernommenen mathematischen Eingängen; er formalisiert diese nicht in Lean. Kein fremder Bericht liegt bei.

Zusatz: `sh run_short.sh` (ebenfalls PYTHONSAFEPATH-sicher) regeneriert den u=1-Schlüsseltest und prüft in theta3_short.py das viel kleinere Zertifikat für θ=3: nur die einfache Defizitungleichung für n≥2 und 40 Ebenengeometrien im Sechsraum für n=1. Unabhängige direkte Mengenprüfung, kein gemeinsamer Signaturlöser. Ausgabe und Zeit in ref/theta3-short.out und ref/short-run.time.
