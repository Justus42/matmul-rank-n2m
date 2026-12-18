Außerhalb der Stufen, ungeprüft, kein Status.

# M3b, Auftrag an ChatGPT (Dot): Rand ⟨3,3,15⟩, Δ = 1, u = 4 mit |I| = 23

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

**Ein Ziel.** Schließe den schärfsten Restfall aus deinem Bericht `erkundung/moonshots/chatgpt-333-brent-ausserhalb-huelle.md` (§3, §5 „offen“): u = 4, |I| = 23, also E = 12, ein Term über dem ausgeschlossenen Gleichheitsfall. Oder zeige, warum die Quotientenmethode dort nicht mehr greift.

**Lage:**
- dein Bericht (oben), besonders §§1–3;
- Opus' Teilmodell `erkundung/moonshots/opus-m3-rand-333.md` (§2 Polynomform, §4.1 Schärfe von (Bü), §4.3 gemischte Linksfaktoren);
- `erkundung/format-npm/chatgpt-333-unter-16.md`, `chatgpt-333-schwelle-16.md`, (MM) in `chatgpt-mehrschnitt-delta-eins.md`.

**Teilfragen:**
1. Bei E = 12: Welche Paare (M, c) lässt §2 noch zu, und welche erledigt das Argument aus §3 (Rechtsträger in Y₀*, dim 10) mit einem Zusatzterm?
2. Was erzwingt u = 4 (Kronecker-Typ (1,4) oder (2,3)) zusätzlich an der Bewegung des Ausnahmeraums, die nach deinem §4 zwingend ist?
3. Falls 1 und 2 nicht reichen: das kleinste Zahlenprofil, das alles übersteht.

**Erfolg** ist eines davon: u = 4 fällt ganz oder für |I| = 23; ein klar benannter überlebender Fall mit Zahlen.

**Nicht verfolgen:** Lean; Δ = 0; u = 3 (erst wenn u = 4 erledigt ist, und nur mit einem Absatz Ausblick).

**Abbruchregel:** Übersteht bei |I| = 23 ein Fall Teilfrage 1 und 2, benenne ihn und hör auf.

**Form:** Markdown-Datei `chatgpt-m3b-rand-u4.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst als Tabelle (Aussage, Belegart, fehlender Schritt); Absätze als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“; Lesestand und Autor (OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert).
