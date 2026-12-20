Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: E₁₁ über F₂, der letzte Datensatz

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` (Regeln 5, 6, 9, 11).

## Lage

Dein erster Durchgang zu E₁₁ über F₂ steht in `erkundung/a10-a12/chatgpt-e11-f2-fano-gram-filtern.md`. Astra hat darauf aufgebaut, in `erkundung/a10-a12/codex-astra-e11-c12-f2.md`, Programm im Ordner daneben. Nach seinem §§4–7 bleibt für E₁₁ nur noch

(k_H, L, u, d_Ω, q_Ω) = (11, 21, 1, 1, 1), mit 15 Ω- und 39 Y-Stellen, ℓ₀ = 1, dim S_Y = 20.

Dazu kommen:
- Der Annullator braucht vier bis sechs verschiedene ursprüngliche Linksfaktoren auf derselben Fano-Geraden.
- Der erste Fehler sitzt auf Y an genau einem Punkt.
- Die sieben D_P haben Dimensionssumme 20 und trivialen Schnitt.

Astra nennt in §7 den fehlenden Schritt: Die Zeilen auf dieser Geraden müssen gleichzeitig mit den übrigen Normalenzeilen und den farbigen Y-Pfaden realisiert werden. Er formuliert dazu einen exakten Resttest, gerechnet hat er ihn nicht.

Fällt E₁₁, bleibt bei m = 11 über F₂ kein Profil übrig. A₁₁ ist ausgeschlossen und gegengelesen.

## Frage (ein Ziel)

Schließe diesen Datensatz von E₁₁ über F₂ aus, oder zeige genau, welche Konfiguration auf der Fano-Geraden übrig bleibt.

Den Weg wählst du selbst: Geometrie der einen Geraden, Astras Resttest in einer endlichen Fassung, oder etwas anderes. C₁₂ ist nicht Teil dieses Auftrags.

**Abbruchregel:** Nach etwa einer Stunde ohne Ausschluss liefere den genauen Rest, also welche Belegungen der Geraden und welche Bedingungen offen bleiben, und hör dort auf.

## Lieferung

Ein Bericht als .md-Datei mit Kurztabelle oben. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen als ausführbarer Prüfer.
