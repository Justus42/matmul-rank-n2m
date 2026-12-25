Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩ über F₂, Qp-Zeilen mit dim K₀ = 2

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei den sieben Qp-Zeilen von {15.9, 15.10} (k_H = 15) ist bisher nur der Fall dim K₀ = 1 registriert:
- `chatgpt-m15-theta-vier.md`: der reine Sechserraum, 228 Modelle.
- `fable-m15-q-merkmal.md`: Lemma P, Satz Z, bei u = 2 noch 30 Modelle, bei u = 3 noch 66.

Den Fall **dim K₀ ≥ 2 (H3)** hat noch niemand gebaut. Nach `chatgpt-m15-theta-vier.md` §5 H3 gilt:
- W_G = k₁p¹_G + k₂p²_G mit zwei Normalenfeldern, auf Ω also zwei unabhängige χ-Koordinaten.
- Das Register hat h = 7 und dim T = 6.
- Betroffen sind 15.9 (2,1,1), 15.10 (3,1,2), (3,2,1) und (4,2,2).
- Die Schranken dim K₀ ≤ 2, 3, 4 sind dort nur vermutet.

Lemma P und Satz Z aus Fables Bericht gelten nach dessen §4 auch bei dim K₀ ≥ 2. Deine Register und Prüfer aus `chatgpt-m15-theta-drei` und `chatgpt-m15-theta-vier/` sind ein guter Ausgangspunkt.

## Ziel

Ein Ziel: **Registriere den Fall dim K₀ = 2 bei k_H = 15 für 15.9 (2,1,1) und entscheide die Zeile in diesem Fall.**

- Leite zuerst die Schranke dim K₀ ≤ 2 für diese Zeile her. Sie ist bisher nur vermutet.
- Danach das Register mit den Filtern aus theta-vier §1.1, angepasst an zwei Normalenfelder.
- Dann der Zielspanntest, der gemeinsame Normalenpreis und, wenn möglich, Fables Formenklassen.
- Ergebnis: ausgeschlossen, oder offen mit der genauen Modellliste.
- Bleibt Zeit, dieselbe Rechnung für dim K₀ = 2 bei 15.10 (3,1,2) und (3,2,1).
- Eingänge: (IH_15) und die genannten Berichte. R₂(15) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-m15-k0-zwei.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
