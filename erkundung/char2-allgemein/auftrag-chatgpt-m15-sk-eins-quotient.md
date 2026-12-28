Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, s_k = 1 – gemeinsamer Quotiententest auf T0, T1, T2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-m15-sk-eins.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) entfernt den echten Einpunktfall bei Nr. 23. Bei h = 7, j(ℒ) = 2, m′ = 15, B* = 25, s_k = 1 bleiben 495 Kurven-Oberbahnen in `chatgpt-m15-sk-eins/ref/final-compressed.jsonl`:
- 308 mit einem positiven notwendigen Signaturzeugen;
- 187 nur wegen einer Kappe (alle L3, Nr. 23).

Alle Reste von Nr. 14 und 20 und alle Q-Kurven von Nr. 23 liegen auf T0, T1, T2. Diese drei Tafeln zerfallen binär in den Spurkern der Breite acht und einen Zusatzraum der Breite sieben (§5.1).

Deine Hängestelle: Es fehlt der gemeinsame Quotientensatz aus §4.2, also eine vollständige S-Liste, die lokalen Graph- und Dreierfarbflächen auf L_p/I und EK′ mit einer gemeinsamen Liftabbildung am selben Ω-Register.

## Ziel

Ein Ziel: **Leere die 495 Bahnen**, oder liefere ein kleineres Restregister mit genauer Stelle. Reihenfolge:
1. Nr. 14 und 20 auf T0–T2 mit dem Quotiententest aus §4.2;
2. die Q-Kurven von Nr. 23;
3. die 187 gekappten L3-Bahnen, zuerst durch Vervollständigen der S-Aufzählung.

Prüfe vorher, ob der Zerfall der drei Tafeln eine Projektionsobstruktion wie im Diagonalzweig zulässt. Kappungen bleiben offen und zählen nicht als Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15. R₂(15) ist kein Eingang. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-m15-sk-eins-quotient.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
