Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): straffe Kette bei ⟨3,2,13⟩ prüfen, dann 13.3 schließen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP. Dieser Auftrag ersetzt `auftrag-chatgpt-gegenlesung-straffe-kette.md`.

## Lage

Bei Länge 64 ist nur noch das Profil 13.3 offen; es bleibt 64 ≤ R_F₂(⟨3,2,13⟩) ≤ 65. Fables neue Beweisarchitektur (`erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`) zerlegt den Fall: Das Rahmenprofil ist bis auf d eine Größe des Produktspanns; 13.2 und 13.3 sind dieselbe Klasse. Der Zweig θ = 0 fällt mit der straffen Kette. Offen ist genau **g = 0, θ ≥ 1**: 25 − π′ Paare, 14 + 2π′ Kernterme, 1 ≤ π′ ≤ 3, höchstens 13 inaktive Kernterme (K5), bei π′ = 1 drei Typen von Zusammenstößen aktiver Terme (§6.2). Ihr Plan steht in §8 (P0 bis P7).

Die straffe Kette selbst ist nicht gegengelesen: Opus' `erkundung/a10-a12/opus-moonshot-a13-f2.md` §§1–2 und 4 (Astras Abstieg aus `codex-astra-a11-a12-f2.md` §§3–5, verlängert auf m ≤ 13, k ≤ 14), dazu dein Restfall `chatgpt-a13-restfall.md`. An ihr hängen 13.1, 13.2, der Zweig θ = 0 und (K5). Fables Sätze I, H1–H5 und K1–K8 (Pakete P1, P2) liest Opus parallel gegen; du darfst sie als übernommen benutzen.

## Teil 1: Urteil zur straffen Kette (zuerst und vollständig)

Für jeden Schritt von Opus' §§1–2 und 4: trägt, trägt mit Präzisierung, Lücke (genau benannt) oder falsch (mit Gegenbeispiel). Deinen eigenen Restfall prüfst du nur auf den richtigen Anschluss (deckt Opus' Fallliste mit ihm alle Fälle ab?). Danach ein Gesamturteil: Fallen 13.1 und 13.2?

**Findest du eine Lücke, schließe sie zuerst**, bevor du zu Teil 2 gehst. Kennzeichne die Schließung als eigene Arbeit; sie braucht später eine Gegenlesung durch einen anderen.

## Teil 2: 13.3 schließen

Ziel: Den Zweig g = 0, θ ≥ 1 bei Länge 64 ausschließen. Damit wäre R_F₂(⟨3,2,13⟩) = 65 in Prosa.

Den Weg wählst du. Naheliegend ist Fables Plan: P3 (Verschärfung von (K5) auf k₀ ≤ 12 und die Tabelle k₀ gegen π′), dann P4 (π′ = 1 als endlicher Test über der Fano-Ebene mit den drei Zusammenstoßtypen) und P5 (π′ = 2, 3, zuerst der Versuch ρ_x = 0). Deine Werkzeuge aus `chatgpt-typ-3000.md` und `chatgpt-typ-4001.md` (Schnittstabilität, S1, die Rang-12-Bedingungen über H₀) darfst du übertragen. Ein Kandidat für den Pfadraum V lässt sich mit Fables `fable-beweisarchitektur-m13/spann.py` darauf prüfen, ob er ein Verfahren ist.

Gelingt der Ausschluss nicht, schließe so viel wie möglich (etwa nur π′ = 1) und nenne den kleinsten Rest genau. Findest du einen binären 64er, ist das das Ergebnis: Liefere ihn als Faktorliste.

**Abbruchregel:** höchstens drei Stunden für beide Teile. Nicht an m = 14 oder 15 arbeiten.

## Lieferung

Ein Bericht `chatgpt-straffe-kette-13-3.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“. Teil 1 und Teil 2 klar getrennt. Jede Aussage als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) kennzeichnen. Programme mit `run.sh` und Ausgabe als ZIP. Keine Statuswörter außer „vermutet“.
