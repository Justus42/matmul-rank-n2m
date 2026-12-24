Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩ über F₂, die Klasse {15.9, 15.10}

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Bei m = 15 (Ziel 75) ist die straffe Seite nach den Sechzehner-Berichten ausgeschlossen (`erkundung/moonshots/claude/` und deine eigenen Defektprofile, alles nicht gegengelesen). Nach der Theta-Karte (`erkundung/moonshots/claude/opus-sechzehner-theta-karte.md`, T3 und T9) bleiben in der Klasse θ ≥ 1:
- 15.3 mit θ ≥ 1, 16 Tupel. Das ist nicht Ziel dieses Auftrags.
- **die Klasse {15.9, 15.10}**, 9 + 42 Tupel nach T4.

Unter (IH_15) gilt f₁ ≤ 1 direkt aus Lemma S. Die Abhängigkeit von 14.3 und 14.8 aus `erkundung/char2-allgemein/opus-m15-f2-lage.md` entfällt. Neue Werkzeuge stehen in der Theta-Karte:
- die Rahmenidentität T1, θ + σ₃ = g + u + d_Ω + q;
- T2: θ ≤ u + d_Ω + q.

Dazu deine 14.8-Werkzeuge, die bei m = 14 die Profile mit h ≤ 7 tragen (Sättigung, Nullfarbensatz, A₂-Keilfestigkeit). Die Lage bei m = 15 steht in `opus-m15-f2-lage.md`, die Restliste in `erkundung/char2-allgemein/chatgpt-f2-architektur.md` §1.1.

## Ziel

Ein Ziel: **die Klasse {15.9, 15.10} ausschließen.** Für jedes Tupel ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle. Eingänge: (IH_15) als Induktionsvoraussetzung, dazu die genannten Berichte. Die Werte R₂(m) = 5m für m ≥ 15 sind keine Eingänge.

**Abbruchregel:** Gibt es bei einem Tupel nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Einen Bericht `chatgpt-m15-theta.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich). Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit allen Programmen und einem POSIX-`run.sh`. Es endet auch mit gesetztem PYTHONSAFEPATH mit Rückgabecode 0, vergleicht gegen Referenzen und enthält Gegenproben (mindestens zwei verfälschte Filterstufen).
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
