Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: gemeinsamer Kern der A₉-Restliste

Ergebnis als neue Datei `chatgpt-a9-restliste-kern.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat der Wegdatei (`chatgpt-a9-wegdatei-rho3-v2.md`), sonst in einem neuen Chat. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — `chatgpt-a9-uomega-budget.md` leitet unter dem Rahmen der Brücke u_Ω ≥ 7 her, ohne den Markierungsausschluss. Zusammen mit D ≠ 0 bleibt u_Ω = 7, dim D = 1. Die Zeile „u_Ω ≤ 6“ der Restliste in der Wegdatei §2 ist damit in Prosa bedingt erledigt. Übrig sind die übrigen Zeilen der Restliste: VN6 (mit und ohne D), (5,4,1) mit b = 1 und b = 2 samt MH4, e = 1 mit r ≤ 4, e = 0 mit r ≤ 5, RS7 bei r ≤ 3. Mehrere Zeilen nennen als fehlende Aussage etwas Ähnliches, etwa einen Konsistenz- oder Trennsatz für mehrere aktive H. Ein früherer Stand sagt, alle offenen Zweige liefen auf ein gekoppeltes Interpolationsproblem hinaus.

## Ein Ziel

**Finde die fehlende Aussage, die die meisten Zeilen der Restliste zugleich schließen würde, und formuliere sie als präzisen Satz (Voraussetzungen, Schluss) im Rahmen der Brücke. Kein Beweis.**

1. **Zuordnung.** Für jede offene Zeile der Restliste: Welche einzelne Aussage fehlt genau, in einem Satz? Gruppiere die Zeilen nach gleicher oder gleichwertiger fehlender Aussage. Prüfe dabei, ob die Gleichungen u_Ω = 8 − dim D, Σ_β δ_β = 18 − u_Ω und der Schlupf Σ_β (m_β − 3δ_β) = 3u_Ω − 20 = 1 aus `chatgpt-a9-uomega-budget.md` in einer Zeile schon stillschweigend benutzt oder dort noch ungenutzt sind.
2. **Kernsatz.** Wähle die Gruppe mit den meisten Zeilen. Formuliere die fehlende Aussage als einen Satz, so knapp, dass ein anderer Agent ihn isoliert angehen kann, und nenne die kleinste Testinstanz, an der man ihn rechnerisch prüfen könnte.

**Abbruchregel:** Lässt sich eine Zeile keiner Gruppe zuordnen, markiere sie „eigenständig“ und gehe weiter. Findest du keine Gruppe mit mindestens zwei Zeilen, liefere nur die Zuordnung. Keine Beweisversuche, keine Rechnungen, kein Lean.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3-v2.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-uomega-budget.md` (§1.3–§2)
- aus den Quellen in der Spalte „Quelle“ der Restliste nur die Absätze, die die jeweilige offene Stelle benennen

Nicht öffnen: `pruefung-*.md`, `notiz-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Eine Tabelle Zeile → fehlende Aussage → Gruppe, danach der Kernsatz. Höchstens etwa 3 Seiten.
