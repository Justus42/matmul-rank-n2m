Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: N0+ bei Neon, in Lean (PR #955) und in den LP-Systemen

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: Neons Antwort, ChatGPTs LP-Antwort (`chatgpt-lp-n0plus.md`), die Rückmeldung von Claude Code zu PR #955 und dort den Kopf des Endsatzes.

## Neon

**übernommen (Quelle)** — `neon-gegenlesung-n0plus.md`: Alle drei Schritte tragen, kein Doppelabzug, charakteristikfrei. Damit ist N0+ außer von Fable auch außerhalb der Claude-Familie gegengelesen, nämlich von Gemini.

## Lean (PR #955)

**übernommen (Quelle)** — Neue Datei `paket-354-73/SlopePairSpacePlus.lean` (492 Zeilen, 11 Sätze, ohne `sorry`, nur Standardaxiome) mit Bericht und Zertifikatsskript:

- `N0plus_moving` (über T7 = `decomp_gen`)
- `eps_le_nu_add_uS`
- `dS_le_u_add_uS_add_ell`: mit ℓ statt ℓ₀. Das ist die schwächere Form, aber das Zertifikat bleibt bei 354/73.
- `bE_add_rE_le_eps_add_sig`: eine einzelne Fassung von B + R ≤ ε + σ, die bisher nur zusammen mit ε ≤ g + 2d vorlag.
- `weighted_Z354`
- `lower_bound_slope_354_73`: 354·m ≤ 73·tensorRank K 3 2 m über jedem Körper, auf demselben Weg wie 63/13 für 2 ≠ 0 und 2 = 0.

Der Workflow hat zwei Pfadzeilen statt einer bekommen, nämlich `pull_request` und `push`. Das ist begründet.

**hergeleitet (Prosa)** — Beide Actions-Läufe des PR sind grün. In `SlopePairSpacePlus.lean` kommen `sorry`, `admit`, `axiom` und `native_decide` nicht vor. Der Endsatz lautet wörtlich `354 * m ≤ 73 * YangBounds.tensorRank K 3 2 m`. Damit steht die Steigung 354/73 ≈ 4,8493 als ungeprüfte Erkundung in Lean, über jedem Körper. Sie liegt über 63/13 (Hauptbaum) und über 606/125.

Nicht gemacht ist die Aufnahme in den Hauptbaum `lean/` mit einer Aussagen-Datei und einem Bündel wie `MatMulRank/SolutionBundle6313.lean`, also mit dem Abgleich gegen die Challenge-Formulierung. Das wäre Sache einer Stufe oder einer Abnahme nach Abschnitt 5. Den Rahmen dafür entscheidet Justus.

## LP-Systeme (ChatGPT)

**übernommen (Quelle)**

- **2 ≠ 0:** N0+ hebt 606/125 auf **1722/355 ≈ 4,8507**. A1, (1)/(7a) und die übrigen §1.5-Zeilen ändern das Optimum nicht.
- **Charakteristik 2:** Mit RET-v bleibt es bei 354/73. A1\* bringt nichts. Ohne RET-v ergibt sich 1110/229.

Alle Zertifikate sind exakt rational geprüft.

**hergeleitet (Prosa)** — ChatGPT behandelt RET-v als offenen Eingang. RET-v gehört aber zur 63/13-Kette in Lean (`ret_v` in `SlopeSixtyThreeFinal.lean`). Damit ist 354/73 in jeder Charakteristik gedeckt, und PR #955 bestätigt das in Lean. Der Wert 1722/355 bei 2 ≠ 0 braucht zusätzlich die odd-Zeilen der Grenzanalyse (etwa `sig-eps+nu`, `Q21`, `Q23-proj` und `Q25-proj`). Ob diese in Lean vorliegen, habe ich nicht geprüft. Für 1722/355 wäre ein zweites, kleines Lean-Paket nötig, das das Dualzertifikat aus ChatGPTs zweitem Ausgabeblock auf die Lean-Namen umstellt.

## Offen

**offen** — Drei Punkte:

- 1722/355 bei 2 ≠ 0 in Lean;
- die Aufnahme von 354/73 in den Hauptbaum;
- eine Gegenlesung der Lean-Aussage gegen die Challenge-Formulierung.
