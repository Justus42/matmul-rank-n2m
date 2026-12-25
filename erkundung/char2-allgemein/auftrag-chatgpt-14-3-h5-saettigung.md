Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H5 bei θ = 2, der gesättigte Inaktivraum

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h5-nichtbinaer-rest.md` (nicht gegengelesen) hat von den nichtbinären H5-Resten bei θ = 2 weitere 298 Masken ausgeschlossen. Es bleiben 967, alle mit h = 5 und n = r = 1. Die Register stehen in `chatgpt-14-3-h5-nichtbinaer-rest/ref/`:
- `pilot-u1-0.jsonl`: u = 1, 31 Masken mit je einem Auswahlzweig, 7 aktive Ω, κ₀ = 11; 11 mit k = 0, 20 mit k = 1.
- `pilot-u0-1.jsonl`: u = 0, P = Q, 816 Masken, nur k = 0. 2 832 der 3 264 Zweige haben κ₀ = 11.
- `pilot-u0-0.jsonl`: u = 0, P ≠ Q, 120 Masken, k = 0 und 1.

Dein neuer Satz in §5: Bei κ₀ = 11 erzeugen die inaktiven Gruppentupel den ganzen Kern J (Dimension 10), und bei Σw_c = 23 haben die Rechtspaare genau Rang 9. Damit gibt es genau eine Gruppenrelation, mit Gewicht 9, 10 oder 11. Bisher hat der Längenpilot das nur als Oberraumtest benutzt, mit Suchgrenzen.

Dein Vorschlag (§6): ein **vollständiger Inaktivtest mit den exakten Zielrängen 10 und 9**, als Teilraum von J statt als Liste nacheinander gewählter Ω. Dazu die Fano-Linienbelegung der einen Gruppenrelation bis auf Symmetrie sammeln und erst dann Rechte und Normalen rekonstruieren.

## Ziel

Ein Ziel: **Entscheide die gesättigten Zweige (κ₀ = 11) mit dem exakten Inaktivtest.** Zuerst die 31 Masken bei u = 1, dann die gesättigten Zweige bei u = 0, P = Q (k = 0), dann, wo es trägt, P ≠ Q. Ergebnis je Register: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Die k = 1-Modelle dürfen nicht durch einen k = 0-Lift ausgeschlossen werden. Aus einer Suchgrenze folgt kein Ausschluss. H4 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Register nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h5-saettigung.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
