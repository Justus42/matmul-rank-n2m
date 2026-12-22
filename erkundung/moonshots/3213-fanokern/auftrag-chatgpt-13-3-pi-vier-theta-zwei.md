Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3 bei π′ = 4, θ = 2 schließen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien unter `erkundung/moonshots/3213-fanokern/`. Opus hat den Kern deines Berichts `chatgpt-13-3-pi-drei.md` gegengelesen (`gegenlesung-13-3-pi-drei-kern.md`): §§2–4 tragen mit Präzisierungen P1 bis P6, π′ = 5 fällt, die Einschränkungen für π′ = 3 und 4 tragen; Dreierpakete sind die Dreierblöcke, c = t = π′ − 1 − q_Ω. Nach deinem Bericht `chatgpt-13-3-pi-vier.md` (nicht gegengelesen) fällt bei π′ = 4 auch θ = 1 (22 > 21 reine Pfaddimensionen); bei θ = 2 bleiben 73 numerische Zeilen. Als fehlendes Werkzeug nennst du dort (§5) eine gemeinsame Bedingung für die äußeren aktiven Ω, weil bei θ = 2 zwei Keilrichtungen σ₁, σ₂ statt einer auftreten.

Genau dazu Opus' Teil 2 Punkt 1 (vermutet, nicht ausgeführt): Bei L = 0 ist D_c/B_c ≅ T für jede Farbe. Die realisierten Tupel (a, a, 0), (a, 0, a), (0, a, a) für jedes a ∈ T geben λ₀w₀F₀ = λ₁w₁F₁ = λ₂w₂F₂ =: σ als **lineare Abbildung T → Λ²A_F ⊗ H***. Er erwartet, dass der Annullator- und Binärschluss aus deinem §3.2, auf jedes σ(a) ≠ 0 angewandt, H binär macht; danach greift der Normalenpreis farbweise.

## Ziel

**π′ = 4 bei θ = 2 ausschließen**, also die 73 Zeilen aus `chatgpt-13-3-pi-vier/ref/rest.jsonl`. Den Weg wählst du; Opus' Punkt ist ein Vorschlag. Lass den Rest vom Programm ausrechnen, nicht von Hand streichen.

**Abbruchregel:** höchstens drei Stunden. Nicht an π′ = 3 und nicht an m = 14 oder 15 arbeiten. Gelingt der Ausschluss nicht ganz, nenne die kleinsten offenen Zeilen und das fehlende Werkzeug genau. Gilt dein Werkzeug auch für π′ = 3 mit L = 0, sag das in einem Satz, ohne es dort auszuführen. Findest du einen binären 64er, liefere ihn als Faktorliste.

## Lieferung

Ein Bericht `chatgpt-13-3-pi-vier-theta-zwei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP; nenne die Laufzeit des vollen Laufs. `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`. Keine Statuswörter außer „vermutet“.
