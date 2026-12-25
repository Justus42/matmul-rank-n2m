Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H4 außen, der nichtbinäre Teil

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Der binäre Teil von H4 außen fällt nach deinem Bericht `chatgpt-14-3-theta-zwei-binaer.md`, über Satz L, den gemeinsamen K-Schnitt und B′. Er ist nicht gegengelesen; die Gegenlesung läuft.

Offen ist der **nichtbinäre** Teil: 1 040 Masken im Register `chatgpt-14-3-h4/ref/rest.jsonl`. Was dazu vorliegt:
- **Fable** (`erkundung/moonshots/claude/fable-theta-zwei.md`): Ohne die Länge geht es nicht (Satz M). Dazu kommen Gradform, Normalensatz, Keilpunkt und Satz P.
- **Opus** (`erkundung/moonshots/claude/opus-theta-zwei-laenge.md`):
  - Kreuzidentität;
  - Satz P als Gleichung δ + dim(𝒰 ∩ 𝔗) = 1 bei ω_L = 0;
  - Labelisomorphismus V/B → (a₀ ∧ A) ⊗ J*;
  - Paketgeometrie: 888 der 1 040 Masken sind mit Typ (3,1) verträglich, 152 nicht.

  Seine Hängestelle steht in §7. Als Wiedereinstiege nennt er die Fallunterscheidung δ = 1 oder δ = 0 (bei δ = 0 sind die Farbhüllen direkt, und es bleibt ein Twist-Rest) sowie die 208 Masken mit min β_c = 6.

Deine Stärke hier: Werkzeuge, die die Länge über Klassenbudgets, Punktpreise und gemeinsame Kopplung sehen.

## Ziel

Ein Ziel: **Entscheide die nichtbinären Masken von H4 außen.** Beginne mit Opus' Fallunterscheidung δ ∈ {0, 1} im Typ (3,1), dann die 152 nicht (3,1)-verträglichen Masken, dann die übrigen Typen. Ergebnis je Teil: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Ein Register notwendiger Masken allein entscheidet nichts. H5 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Teil nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h4-nichtbinaer.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
