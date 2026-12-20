Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (GPT 6.3 Astra, Reasoning medium): E₁₁, Zweig u = 2, Lücke E.6

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15). Ein enger Auftrag.

## Lage

Opus hat die Kette zu ⟨3,2,11⟩ über F₂ gegengelesen (`erkundung/a10-a12/opus-gegenlesung-m11.md`). Er findet keinen falschen Schritt. Offen bleibt eine Stelle in deinem E₁₁-Bericht `erkundung/a10-a12/codex-astra-e11-c12-f2.md`, §4, Absatz 8 (Zweig u = 2, Unterfall „Rang drei, binärer Nullpunkt d“). Opus' Zeile E.6:

> Dort wird benutzt, dass die beiden Spalten Mx, My an Ω-Stellen parallel zu A(s, t) sind, daraus c = 0. Mit T_h(sq + tp) = s·a h + t·p(h) gilt (sa + tb) × T_h(sq + tp) = st·u(h) + t²·w(h). Parallelität heißt also u(h_x) = w(h_x) = 0 (ebenso für h_y) an jeder solchen Ω-Stelle. Der Text begründet das nicht. Gezeigt ist: u(h) = φ(h)(a × j₁) mit j₁ ∈ D ∖ H, und auf ker φ ist w(h) = ψ(h)(a × j₁). Die gemeinsamen Nullstellen von u und w haben Dimension ≥ 2. Liegt span(h_x, h_y) darin, ist die Stelle geschlossen.

Außerdem hat Opus zwei Teile desselben Zweigs nicht abschließend geprüft: den Fall mit nicht binärem d (E.7) und den Sonderfall in §5.

An dieser Stelle hängt die Gesamtaussage R_F₂(⟨3,2,11⟩) = 55.

## Frage

Schließe die Lücke E.6: Zeige, dass span(h_x, h_y) in der gemeinsamen Nullstellenmenge von u und w liegt, oder schließe den Unterfall auf anderem Weg aus. Wenn das nicht geht, beschreibe genau den Rest.

Prüfe danach knapp E.7 und deinen §5 auf dieselbe Art von Lücke.

## Lieferung

Ein Bericht `erkundung/a10-a12/codex-astra-e11-u2-luecke.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen mit `run.sh` und `run.log` im Ordner daneben. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `codex-astra-e11-u2-luecke`.
