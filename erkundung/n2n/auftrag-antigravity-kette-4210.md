Außerhalb der Stufen, ungeprüft, kein Status.

# Aufträge an Antigravity (Gemini 4 Neon, Reasoning hoch): Lesung einzelner Glieder der Kette R(⟨4,2,10⟩) ≥ 63

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: aktueller `main`; nenne den Commit.

Diese Datei enthält neun Teile. **Ein Lauf bearbeitet die Teile, die Justus im Startsatz nennt, nacheinander** (Lauf A: Teile 1–4, Lauf B: Teile 5–9). Jeder Teil bekommt seine eigene Ergebnisdatei und ein eigenes Urteil; alle Dateien eines Laufs kommen in **einen** Pull Request. Beginne jeden Teil mit frischem Blick: Ein Urteil aus einem früheren Teil ist kein Eingang für den nächsten, außer der Teil nennt ihn ausdrücklich als gegeben.

## Für jeden Teil gleich

- **Frage:** Trägt die genannte Aussage über jedem Körper, Charakteristik 2 eingeschlossen? Wenn nicht: Wo ist die erste Lücke, und lässt sie sich reparieren?
- **Lies nur** die im Teil genannten Abschnitte. Die dort zitierten Eingänge darfst du als gegeben nehmen.
- **Lies nicht:** Dateien, deren Name mit `opus-gegenlesung`, `opus-kette`, `codex-astra` oder `begleitchat-` beginnt, und `erkundung/LANDKARTE.md`. Deine Lesung soll unabhängig sein.
- **Abbruchregel:** Ein Durchgang je Teil. Kein Lean-Build. Kleine Rechnungen erlaubt. Reicht die Zeit nicht für alle Teile, liefere die fertigen und nenne die übrigen im Pull Request.
- **Form:** Schreibe `erkundung/n2n/antigravity-kette-4210-teilN.md` (N = Nummer des Teils) selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main` (Titel ohne Urteil). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Urteil (trägt / trägt mit Reparatur / trägt nicht), dann die erste Lücke oder „keine“, dann höchstens fünf Präzisierungen. Keine anderen Dateien ändern.

## Teil 1 — G7: Büschelblockform und (Line)

`erkundung/n2n/chatgpt-n4-beweisfassung.md` §4.1 und `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md` §4.1 (Lemma 2). Aussage: (MP), (MPmix); bei δ = 1 gilt T ⊆ K_C, also t ≤ ρ − 1.

## Teil 2 — G8: Filterbedingungen in Länge 62 §2

`erkundung/n2n/chatgpt-laenge-6m2-m10.md` §§1–2. Aussagen: (B+) l ≤ 3ρ − max(δ, j) und t ≤ ρ − max(0, j − δ); Bildgeradeninvarianz: δ = 1 und s ≥ 2 ⇒ q ≤ 2ρ − 4.

## Teil 3 — G15: Dualspalt und Sättigung

`erkundung/n2n/chatgpt-moonshot-4210.md` §§2–3 und §§4.1, 4.3. Aussagen: (KW), (AK), (N), (DS) Dualspalt ≤ Yang-Schlupf, (SB), Punktklassenlemma, stabiles (ZS).

## Teil 4 — G16: Dualklassifikation bei Δ ≤ 1

`erkundung/n2n/chatgpt-moonshot-4210.md` §4.2 und `erkundung/n2n/chatgpt-4210-schlupf-eins.md` §3.1. Aussage: die Klassifikation des nichtstabilen Falls bei Δ ≤ 1.

## Teil 5 — G17: Yang-Schlupf 0

`erkundung/n2n/chatgpt-4210-gesaettigt.md` §§0–3. Aussage: Bei υ = 0 gibt es keine Zerlegung der Länge 62.

## Teil 6 — G18: Yang-Schlupf 1

`erkundung/n2n/chatgpt-4210-schlupf-eins.md` §§0–3 (§3.1 ist Teil 4, hier als gegeben). Aussage: Bei υ = 1 bleiben nur Δ = 1 mit (7,11,16,0,3) oder (7,12,17,0,3).

## Teil 7 — G19: die beiden ρ = 7-Profile

`erkundung/n2n/chatgpt-4210-rho7.md` §§0–3. Aussage: Beide Profile fallen.

## Teil 8 — G20: Yang-Schlupf 2

`erkundung/n2n/chatgpt-4210-schlupf-zwei.md` §§0–3. Aussage: Bei υ = 2 gilt Δ = 2 und η₁ = η₂ = 0; 10 von 24 Profilen fallen, 14 bleiben mit Angabe von γ. Der lineare Kneser-Satz (Mirandola–Zémor, arXiv:1501.06419, Thm. 3.3) ist gegeben.

## Teil 9 — G21: von 14 auf sechs

`erkundung/n2n/chatgpt-4210-rest14.md` §§0–3. Aussage: 8 der 14 Profile fallen, und bei (5,9,13,1,3) fällt der Zweig γ = 1.
