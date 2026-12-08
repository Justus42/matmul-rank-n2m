Außerhalb der Stufen, ungeprüft, kein Status.

# Übergabe für ein frisches Chatfenster: Vorbereitung von Stufe 15 (Stand 08.12.2026)

Für den Chat, der Stufe 15 vorbereitet. Maßgeblich bleiben `PROTOKOLL.md`, `CLAUDE.md` und `LOG.md`. Für Rolle und Regeln des Begleitchats gilt `erkundung/begleitchat-uebergabe.md`.

## Rahmen

- Stufe 14 ist auf `main` (PR #676, Merge-Commit `bc7d252`). Alle vier Läufe sind grün: Lean-Bau 516, Comparator 99, Zweitlauf B-016 30 und Zweitlauf 149.
- Geprüfte Ergebnisse: B-039 (402/83), B-040 (Yang + 1 ab m = 12), B-041 (1647/340).
- Ziel von Stufe 15 nach Absprache mit Justus vom 07./08.12.2026: **63/13 über jedem Körper in Lean.** Prosa: GA-LP plus Rückkehrzeile RET-v (`char2-allgemein/chatgpt-diagonalkern-2.md`), von Opus gegengelesen (`opus-gegenlesung-ret.md`).
- 606/125 und 1392/287 sind nicht erreicht. Die Linie ist abgelegt (`versuche/V-Z2-kappe-zwei-v.md`).
- Einreichung bei Palomar erst nach Stufe 15. Das CA-Projekt hat eingereicht (Stand 08.12.2026), jetzt ist n2m dran. **Entscheidung von Justus (08.12.2026):** Der Palomar-Eintrag steht für sich und ist nicht an einen Zenodo-Artikel gekoppelt; ein Artikel kommt ggf. erst viel später, gebündelt mit anderen Ergebnissen. In den Metadaten ist `Sergio280/lean-kronecker-tensor-rank` zu nennen (`literatur/github-abgleich-2026-12-07.md`).

## Bestandsaufnahme (`char2-allgemein/opus-kette-63-13.md`, PR #704)

- Das kurze Zertifikat (78x ≥ 18m + 5v + 150e + 60h* + 5a″_S + 5ℓ) braucht nur die Zeilen in der Tabelle dort. Nachgerechnet; die Gleichung für ℓ ist entbehrlich.
- **Alle GA-Zeilen des Zertifikats stehen in Lean auf `main`.** K35a steht als `degree_one_independent` (`SlopeGrowth.lean`), über RatFunc k, für jeden Körper.
- Rahmenlemmata:
  - Br und T7: `brent_groups_gen`, `decomp_gen`.
  - T-17′: `moving_second_brent_range'`.
  - DK3 wird nicht gebraucht.
- **Für 2 ≠ 0** lässt sich 63/13 aus vorhandenen Sätzen zusammensetzen.
- **Für 2 = 0 fehlt die Rückkehrkette** aus RET §2 und §3: der konstante fehlerfreie Eingaberaum mit Hasse-Lift, ∇-Stabilität H1, KJ, die Quadrat-Rückkehr und die Fehlerkappe (21). Opus schätzt grob 2500 bis 4000 Lean-Zeilen in vier bis sechs Lean-Aufträgen.
- Kleine Umbauten:
  - R ist in Lean der Rang einer festen guten Richtung l = (1, t) (`GoodDirection`). RET (21) braucht t ≠ 0, also eine Variante von `exists_good_direction`.
  - `triangle_witness` beschränkt in Charakteristik 2 nur D_E statt 𝒟. Die Fehlerbedingungen stehen im Beweis schon.

## Vorschlag für den Ablauf

1. Lean-Erkundung in `erkundung/` mit Claude Code, wie bei den Paketen vor Stufe 13 und 14:
   - Paket A: Zusammensetzen für 2 ≠ 0 und die beiden Umbauten.
   - Pakete B bis E: die Rückkehrkette in Charakteristik 2, Schritt für Schritt nach RET §2 und §3.
   - Jedes Paket baut lokal ohne `sorry`. `lean-project.yml` baut nur `lean/`; in Actions übersetzt werden die Dateien erst bei der Portierung (Lesenotiz zu Paket 20).
2. Danach den Protokollentwurf für Stufe 15 schreiben, als Portierung der fertigen Dateien in den Hauptbaum mit Endsatz 63/13. Das Protokoll beschließt Justus.
3. Fremdmodell nur nach Abschnitt 5.5. Kostenpflichtige Anfragen nur nach Freigabe der konkreten Anfrage.

## Stand der Vorbereitung (08.12.2026)

- Auftrag für Paket A: `steigung-150-31/auftrag-lean-paket-20-zusammenbau.md`.
- Bauplan für die Pakete B bis E mit drei Vereinfachungen für Lean: `char2-allgemein/bauplan-rueckkehrkette.md`.
- Reihenfolge nach Absprache mit Justus: erst Paket A, dann B als Machbarkeitsprobe.
- Paket 20 liegt vor (PR #711, Lesenotiz `steigung-150-31/lean/pruefung-paket-20.md`): Zertifikat `weighted_Z63` mit δ als Parameter, Endsatz bei 2 ≠ 0, gute Richtung mit t ≠ 0, `triangle_witness'` mit 𝒟′. Für 2 = 0 fehlt nur noch dim 𝒟′ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν, das Ziel der Pakete B bis E.
- Paket B als Lean-Paket 21 beauftragt: `steigung-150-31/auftrag-lean-paket-21-konstante-eingaben.md`. Gegenlesung des Bauplans §1 und §2 durch ChatGPT liegt vor (`char2-allgemein/chatgpt-gegenlesung-bauplan.md`, Lesenotiz `pruefung-chatgpt-gegenlesung-bauplan.md`): beide tragen; (B1) ist die Schnittstelle für Paket 21, (B3) bis (B5) die Vorlage für Paket C.
- Paket 21 liegt vor (PR #716, Lesenotiz `steigung-150-31/lean/pruefung-paket-21.md`): konstantes System statt G₀, f^♯ ∈ 𝒟₀, w(f) ∈ 𝒬₀, ∇ punktweise. Probe bestanden.
- Paket C als Lean-Paket 22 beauftragt: `steigung-150-31/auftrag-lean-paket-22-quotient.md`. KJ darf Annahme bleiben, wenn es nicht schließt.
- Paket 22 liegt vor (PR #718, Lesenotiz `steigung-150-31/lean/pruefung-paket-22.md`): (9), T, (11), (12), H2 und KJ ohne Annahme.
- Paket D als Lean-Paket 23 beauftragt: `steigung-150-31/auftrag-lean-paket-23-rueckkehr.md`. Ziel 0 stimmt v und q_Y der Prosa mit `v M` und `qY M` des Zertifikats ab; schließt das nicht, bricht das Paket ab.
- Paket 23 liegt vor (PR #720, Lesenotiz `steigung-150-31/lean/pruefung-paket-23.md`): Abstimmung ohne Lücke, (15) bis (19), RET0, `ret0_v`.
- Paket E als Lean-Paket 24 beauftragt: `steigung-150-31/auftrag-lean-paket-24-endsatz.md`: (20) für 𝒟′, Zählung, (21), RET-v, Endsätze über jedem Körper, Kopierliste für die Portierung.
- **Paket 24 liegt vor** (PR #722, Lesenotiz `steigung-150-31/lean/pruefung-paket-24.md`): `slope_63_13_moving`, `slope_63_13_algorithm_length`, `lower_bound_slope_63_13` über jedem Körper, ohne offene Annahme. Sechs Dateien zur Portierung in Bau-Reihenfolge: `SlopeSixtyThree`, `SlopeSixtyThreeCharTwo` (Paket 20), `SlopeConstantInputs` (21), `SlopeQuotientKappa` (22), `SlopeQuadraticReturn` (23), `SlopeSixtyThreeFinal` (24). Die Lean-Erkundung ist damit abgeschlossen; als Nächstes kommt Schritt 2 des Ablaufs, der Protokollentwurf.
- **Protokollentwurf liegt vor:** `erkundung/stufe15-protokollentwurf.md`, mit fünf offenen Entscheidungen in Abschnitt 4. Beschließen kann nur Justus.
- **Version 0.17 vorbereitet:** Pull Request des Begleitchats mit `PROTOKOLL.md` und `CLAUDE.md`, auf Freigabe von Justus vom 08.12.2026. Stufe 15 als Bündel aus Yang + 1 ab m = 12 und 63/13; Ausgangsstand `main` bei `2b69539`. Nach dem Merge folgt die Startnachricht von Justus.
- **Entscheidung von Justus (08.12.2026):** In die Einreichung kommt nur, was über jedem Körper gilt, also auch in Charakteristik 2. Der Zusatz 2070/427 bei 2 ≠ 0 aus Paket 20 entfällt.

## Arbeitsweise mit Justus

- Er muss diese Woche mit der Claude-Kapazität sparsam sein.
  - Kurze Antworten.
  - Rechnungen nur nachrechnen, wenn sie billig sind.
  - Aufträge möglichst klein.
- ChatGPT-Aufträge: ein Ziel, höchstens zwei Teilfragen, Abbruchregel.
- Antigravity ist nahe an der Kapazitätsgrenze, Claude Code ist vorzuziehen.

## Parallel offen

- A₉, u_Ω = 7: Opus-Gegenlesung von `claude/chatgpt-a9-typ3.md` liegt vor (PR #707, Lesenotiz `claude/pruefung-opus-gegenlesung-a9-typ3.md`). Gegenbeispielsuche zu C₄ liegt vor (PR #712, Lesenotiz `claude/pruefung-claudecode-c4-blocksysteme.md`): Route über C₄ trägt nicht.
- Weitere offene Punkte stehen in `begleitchat-uebergabe.md` unter „Ausstehend“.
