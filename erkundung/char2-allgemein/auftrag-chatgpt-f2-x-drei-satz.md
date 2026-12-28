Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ein einheitlicher x.3-Satz über F₂ (θ ≥ 1, h* ≥ 2) für 13.3, 14.3 und 15.3

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Warum dieser Auftrag

Die letzten Runden haben Restregister Fall für Fall verkleinert, bei 14.3 H6 und bei m = 15. Das kommt voran, macht Lean aber immer teurer. Opus schätzt in `erkundung/lean-machbarkeit/opus-lean-sechzehner.md` §§3–4 für 60 bis 75 etwa 130 bis 250 Lean-Sitzungen, wenn es Profil für Profil weitergeht. Zu 15.3 mit θ ≥ 1 gibt es dort keine Prosa; dein Restatlas (`chatgpt-m15-sk-eins.md` Teil 1) bestätigt das.

Ein einheitlicher x.3-Satz (Bausteine θ-3 und θ-8 dort) würde 13.3, 14.3 und 15.3 zugleich erledigen. Er würde 70 und 75 erst planbar machen und netto etwa 30 bis 70 Sitzungen sparen. Gesucht ist Struktur, keine weitere Registerarbeit.

## Ziel

Ein Ziel: **Formuliere und beweise einen Satz, der die Klasse θ ≥ 1 mit h* ≥ 2 für die x.3-Profile einheitlich ausschließt.** Er soll in m formuliert sein (m ≤ 15 genügt), mit (IH_m) als einziger Rangannahme.

Erlaubte Bauweise:
- lineare Algebra über F₂ und F₂(v);
- endliche Restrechnungen, die nicht von m abhängen und zusammen klein bleiben (Größenordnung unter 10⁷ Grundschritten);
- keine Profilregister der Größe 10⁵ und mehr.

Gelingt das nicht ganz, gilt in dieser Reihenfolge:
1. ein einheitlicher Satz für einen klar umrissenen Teil der Klasse, mit genauer Angabe, was übrig bleibt, und zwar als **Strukturbedingung**, nicht als Register;
2. sonst die genaue Stelle, an der jeder einheitliche Ansatz bricht, möglichst mit einem kleinen Gegenmodell wie Astras Zeuge in `erkundung/moonshots/astra-sechzehner-zwei.md`.

## Ausgangsmaterial (Auswahl, keine Pflichtlektüre)

- Dots Sätze A und B (Normalendirektheit, Punktpreis): `chatgpt-14-3-acht.md` §§2–3.
- Opus: Direktheit und Normalenzweige `opus-14-3-normalen.md` §10, Kopplung über U_r `opus-14-8-kopplung.md`, Theta-Karte `erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`.
- Gegengelesene allgemeine Werkzeuge:
  - Rohrelationssatz `chatgpt-f2-rohrelationssatz.md` (Opus #2160);
  - Mehrkanal- und Polsätze `chatgpt-defektquotient-mehrkanal.md`, `chatgpt-f2-transporterbuedel-pole.md` (Opus #2165);
  - Lemma S `erkundung/a10-a12/fable-beweisarchitektur.md` §3.
- Nicht gegengelesene neuere Werkzeuge, die vielleicht verallgemeinern:
  - Spur-Diagonal-Obstruktion `chatgpt-m15-b23-diagonal.md`;
  - Farbquotient und EK′ `chatgpt-m15-b23-kern.md`;
  - Satz Q `opus-14-3-h6-gleichheit.md` §4.
- Die Fallregister zu 14.3 H3–H7 und m = 15 zeigen, welche Lagen überhaupt auftreten. Sie sind kein Eingang für den Beweis.

Eingänge: (IH_m). R₂(14) und R₂(15) sind keine Eingänge. Kennzeichne Schlüsse, die an nicht gegengelesenen Berichten hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-satz.md` als Datei, mit einer Tafel am Anfang: Satz, Voraussetzungen, Geltungsbereich, offene Teile. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt: ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
