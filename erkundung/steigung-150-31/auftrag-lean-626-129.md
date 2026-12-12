Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Auftrag (Codex): Untergrenze 626/129 in Charakteristik 2

Repo: github.com/Justus42/matmul-rank-n2m, Ausgangsstand `main`.

## Lage

`erkundung/steigung-150-31/chatgpt-qy-rueckkehr-rand.md` leitet in Prosa her: In Charakteristik 2 gilt 129·R_K(⟨3,2,m⟩) ≥ 626·m. Grundlage ist Astras Weg zu 558/115 (`erkundung/steigung-150-31/astra-steigung-558-115.md`, formalisiert im Paket `erkundung/steigung-150-31/lean/paket-558-115/`, Satz `lower_bound_slope_558_115`). Die Herleitung ändert zwei Stellen. Erstens ersetzt sie in `Mret0_cost`/`ret0_v` (`SlopeQuadraticReturn.lean`) den Verlust q_Y durch p_Y = dim(im u_B ∩ V_Y), gestützt auf die Identität (19)/(20): Auf `Mret` ist der erste Fehler des Rückkehrtripels rein Y. Zweitens ersetzt sie Astras (10) durch (10′), mit einem Abzug von 2·p_Y im Liftquotienten nach (24)–(26). Die Kombination 3·(11′) + 2·(7) + (13′) mit den Identitäten (12) gibt S ≥ … + q_Y + 5p_Y, also q_Y ≤ S, und mit (R) folgt 129r ≥ 626m.

## Ziel

Neues Paket unter `erkundung/steigung-150-31/lean/` (z. B. `paket-626-129/`), Namensraum wie die vorhandenen Slope-Pakete:

    theorem lower_bound_slope_626_129 (K : Type u) [Field K] [CharP K 2] (m : ℕ) :
        626 * m ≤ 129 * tensorRank K 3 2 m

Den Weg wählst du. Die Herleitung im Bericht ist eine Vorlage, keine Vorgabe. Weicht dein Beweis an einer Stelle ab, beschreibe es im Bericht.

Wenn es gelingt, zusätzlich: `lower_bound_slope_626_129_all (K) [Field K] (m) : 626 * m ≤ 129 * tensorRank K 3 2 m` (Fallunterscheidung mit `lower_bound_slope_1626_335`, denn 1626·129 > 626·335).

## Bedingungen

Kein `sorry`, kein `native_decide`, nur Standardaxiome (`#print axioms` im Bericht und im Actions-Log). Actions grün, neue Module in `erkundung/steigung-150-31/lean/paket-a9-module.txt`. Nicht ändern: `lean/`, `lakefile.toml`, `lake-manifest.json`, `PROTOKOLL.md`, `CLAUDE.md`, `ergebnisse/`, `lit/` und vorhandene Paketdateien (außer der Modulliste). Brauchst du eine geänderte Fassung eines vorhandenen Lemmas, lege sie im neuen Paket unter neuem Namen an.

## Abbruchregel

Scheitert eine der beiden neuen Stellen formal, also (19)/(20) auf `Mret` oder die Faktorisierung (26) durch F/(F₀ + P_Y) mit dem Abzug 2·p_Y, dann höre dort auf. Liefere die genaue Stelle, das Gegenbeispiel oder das fehlende Zwischenlemma, und lass alles Fertige im Paket. Auch das ist ein brauchbares Ergebnis.

## Lieferung

Lean-Dateien und der Bericht `erkundung/steigung-150-31/lean/paket-626-129/bericht-626-129.md` (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“; wörtliche Satzköpfe, Axiomausgabe, Actions-Links, Abweichungen vom Prosaweg). Ein Pull Request an `main`. Titel gleich Commit-Betreff, ohne Ziffern, Zahlwörter und Urteile.
