Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots Gruppenpreis mit MRD-Zertifikat

Auftragsnummer: `opus-gegenlesung-sechzehner-mrd`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Keine Subagenten, keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.

## Gegenstand

Dot (ChatGPT) behauptet den Sechzehner-Satz für alle straffen punktdirekten binären Verfahren, m ≥ 16k + 17l, ohne K₄-Annahme und ohne Sonderfälle. Der Schlüssel ist der Gruppenpreis S + ΔΩ ≥ 10b über ein festes MRD-Zertifikat. Die Berichte in der Reihenfolge ihrer Entstehung, jeweils mit Prüferordner:

1. `erkundung/char2-allgemein/chatgpt-sechzehner-fano-k4.md`: Satz NK (§1), K4-Familie (§2), Vervollständigung und der echte 109er (§3).
2. `erkundung/char2-allgemein/chatgpt-sechzehner-normalsyndrom.md`: Sechs Normalen (§1), Satz ND mit Klassenfilter CF0 (§2), SY (§3).
3. `erkundung/char2-allgemein/chatgpt-sechzehner-fano-mrd.md`: Acht-Syndrom (§2), MRD-Raum (§3), endliches Zertifikat (§4), Folgerungen GD und ST16Δ (§5).

Die Prüfer sind vom Begleitchat nachgelaufen und stimmen (`begleitchat-lauf-sechzehner-dot.txt`). Eingänge: Fable `erkundung/moonshots/claude/fable-sechzehner-satz.md` §4 (Gruppenrangbilanz, b ≥ 2k + 2l, ρ ≤ m + 2k + l) und `erkundung/a10-a12/fable-beweisarchitektur.md` §§2–5.

## Ziel

Trägt die Kette bis m ≥ 16k + 17l im straffen punktdirekten Fall, und trägt die allgemeine Bilanz ST16Δ? Prüfe vor allem:

- **ND und CF0:** Folgt γ = γ′ an jeder Stelle wirklich nur aus der Klassenunabhängigkeit? Ist die Abbildung Z/Z₀ → Defektraum wohldefiniert und injektiv?
- **Acht-Syndrom (§2):**
  - Stimmt der Kern von σ(r_B) mit (1, P) ⊗ C_c überein?
  - Folgt die Form (4) mit der Injektivität C → Λ⁶?
  - Gilt dim C ≥ 13b − S?
- **Übertragung auf beliebiges b (§§3–4):**
  - Bildet jede echte Abbildung T: Λ* → K die Räume U_e wirklich in E_e ab?
  - Folgt T(Λ*) ⊆ ⋂ (E_n + E_n′) aus U_n + U_n′ = Λ*?
  - Sind die zurückgezogenen drei Normalenlösungen echte Lösungen im Sinn von ND, sodass CF0 auf sie anwendbar ist?
  - Prüfe auch, ob irgendwo ein universelles Maximalmodell stillschweigend als wirklich gesetzt wird.
- **Zertifikat:** Baue die Rangrechnung (12, 189, 339, 3, abschließender Nullschnitt) in eigenem Code nach, ohne Dots Programme zu übernehmen.
- **Bilanz (§5):**
  - Prüfe GD für abhängige Klassen.
  - Prüfe die Ungleichungen b ≥ 2k + σ₂ + σ₃ + 2l − ΔΩ und ρ ≤ m + 2k + l + σ₁ + σ₂ + σ₃.
  - Prüfe, ob die Zählung zu Fables Definitionen passt.

Sag am Ende, was ein tragender Satz für die F₂-Geschichte bedeutet (`erkundung/weg-siebzig.md`, `erkundung/lage-fuenfundsiebzig.md`): Welche Zweige der 70 und der 75 fallen damit weg, und was bleibt, solange σ₁ und ΔΩ offen sind?

## Form

Bericht `erkundung/char2-allgemein/opus-gegenlesung-sechzehner-mrd.md` mit eigenen Programmen in einem gleichnamigen Ordner (`run.sh`, `SHA256SUMS`). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

- **Teil 1, Urteil zuerst und vollständig:** je Satz und Abschnitt „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“, mit Begründung.
- **Teil 2, Was sich ergibt:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.

Keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben. Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
