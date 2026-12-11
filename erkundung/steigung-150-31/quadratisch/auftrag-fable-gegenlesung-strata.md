Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: Gegenlesung der Strata-Ergebnisse aus PR #555 (Antigravity)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die beigefügten Dateien, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht. Die Bridge legt deine Antwort ab.

## Beigefügt

- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` (kurz AR): Gemini 4 Neon in Antigravity, nicht gegengelesen. Das ist der Prüfgegenstand.
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (kurz GA): die Zeilen und ihre Übersetzung in Profilkoordinaten.
- `erkundung/pruefung-claudecode-extremalprofil.md`: Ergebnis des exakten LP (PR #951).

## Warum jetzt

**übernommen (Quelle)** — Das exakte LP aller charakteristikfreien Zeilen gibt 63/13. Der einzige Optimalpunkt ist (r, Rang-zwei-Terme, Δ_A) = (63, 21, 6)·m/13 mit d = d_Ω = q = 3m/26. Nimmt man die Strata-Zeilen aus AR als Hypothese hinzu, gilt:

- Sie reproduzieren 73/15 (d_Ω = 1) und 243/50 (d_Ω = o(m)).
- Die Zeile A1 allein gibt 606/125.
- Mit d_Ω = 0 und t_λ = 0 ergibt sich 44/9 (über jedem Körper) bzw. 93/19 (bei 2 ≠ 0).

Trägt AR, dann ist das der größte Hebel über 63/13, den wir kennen.

## Teil 1: Gegenlesung

Gib je Punkt ein Urteil: **trägt**, **trägt mit Ergänzung** oder **Lücke**, mit höchstens zehn Zeilen.

1. **Prüfung von Astra 3 in AR (Hauptergebnis 1):** Stimmen (2), (3), (4a), (4c), (6), (7), (8), die L-Ungleichung und die beiden hinreichenden Bedingungen? Ihre Eingänge aus den Astra-Dateien kennst du nur aus AR. Prüfe, ob AR sie richtig wiedergibt und richtig verwendet.
2. **Stratum d_Ω = 1 (Hauptergebnis 2):** D1a und (G1) ⇒ t_λ ≤ v + h_*. Daraus mit (4c), (7a) und DIM1 3m + 17d_Y + 17e + 4h_* + 2ν ≤ 9x + 6, also r ≥ (73m − 2)/15.
3. **Stratum d_Ω = o(m) (Hauptergebnis 3):** die Herleitung aus (7a), (4c) und DIM1. Welche Charakteristik wird gebraucht (das „2 ≠ 0-Budget“)?
4. **Die Zeile A1 und der Fall d_Ω = 0, t_λ = 0:** Ist das in AR hergeleitet oder nur angenommen? Woraus folgt t_λ = 0?
5. **Übersetzung in GA:** Passen die LP-Zeilen, mit denen das Extremalprofil gerechnet hat, zu AR?

## Teil 2: ein Ziel

**Lässt sich die Bedingung d_Ω = o(m) durch d_Ω ≤ δ·m mit ausgewiesenem Verlust in der Steigung ersetzen?** Gesucht ist eine Zeile in d_Ω, die am LP-Optimum (d_Ω = 3m/26) bindet und es über 63/13 hebt. Liefere eines von drei Ergebnissen:

- **Herleitung:** eine Herleitung in Prosa mit allen Eingängen;
- **Bedingt:** eine bedingte Herleitung mit genau einer offenen Aussage;
- **Stelle:** die Stelle, an der o(m) wesentlich ist.

## Form

- Höchstens vier Seiten, Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Nie „bewiesen“.
- Formeln als Klartext.
- Am Ende eine Zeile Gesamturteil: Welche Steigung über 63/13 ist nach deiner Lesung gedeckt, und unter welchen Bedingungen (Charakteristik, Stratum)?

**Abbruchregel:** Teil 1 kommt zuerst und vollständig. Findest du in Punkt 2 oder 3 eine Lücke, gib Teil 2 nur als Skizze. Plane das Denken so, dass Text übrig bleibt, und schreibe spätestens bei der Hälfte des Budgets.
