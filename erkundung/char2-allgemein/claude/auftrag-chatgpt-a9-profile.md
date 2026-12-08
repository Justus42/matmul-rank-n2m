Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: alle Spektralprofile von A₉ in Charakteristik 2 filtern

Ergebnis als neue Datei `chatgpt-a9-profile.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat der Forschungsanalyse `erkundung/chatgpt-forschungsanalyse-m9-11.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- Für A₉ bei u_Ω = 7 gelten in Charakteristik 2 Σ_β δ_β = 11, m_β ≥ 3δ_β und Σ_β (m_β − 3δ_β) = 1 bei 34 Y-Stellen (`chatgpt-a9-saettigung.md` §0, (G2) bis (G6) der Gegenlesung), dazu dim D = 1.
- Bearbeitet ist bisher nur das Profil 10 × (1,3) + 1 × (1,4), geschrieben als (δ_β, m_β). Dort sind der skalare Υ-Fall und die Defektränge ρ = 1 und 2 in Prosa ausgeschlossen, offen ist ρ = 3 (`chatgpt-a9-saettigung.md` §3 bis §5, `chatgpt-a9-typ3.md`).
- Die übrigen Profile sind nicht behandelt.
- Die Forschungsanalyse (`erkundung/chatgpt-forschungsanalyse-m9-11.md` §4) schlägt zwei Filter vor: das Eigenwertbudget des Defektraums (§4.1) und den Produktrangfilter für gesättigte Klassen (§4.2). Beide sind ungeprüft.

## Ein Ziel

**Alle Spektralprofile von A₉ aufzählen und mit den beiden Filtern so weit wie möglich auf das Profil 10 × (1,3) + 1 × (1,4) zurückführen oder ausschließen.** Zwei Teilfragen:

1. **Filter für A₉ herleiten und anwenden.**
   - Leite §4.1 und §4.2 eigens für A₉ her, mit u_Ω = 7 und dim D = 1 aus den Quellen oben. Die Übertragung auf A₁₀ und A₁₁ gehört nicht dazu. Markiere jede Stelle, an der Charakteristik 2 eingeht.
   - Zähle dann alle Profile auf: Multimengen von Paaren (δ_β, m_β) mit Σδ = 11, Σm = 34, m_β ≥ 3δ_β und Schlupf 1.
   - Gib zu jedem Profil an, ob es ein Filter ausschließt und welcher, oder ob es übrig bleibt.
2. **Übrige Profile.** Lässt sich jedes übrig gebliebene Profil mit vorhandenen Ergebnissen auf 10 × (1,3) + 1 × (1,4) zurückführen oder ausschließen? Vorhandene Ergebnisse sind Satz C, die Sättigungsnormalform (S1) bis (S20), (T8)/(T9) und die Kubik (F12). Nenne für jedes übrig bleibende Profil die genau fehlende Aussage.

**Abbruchregel:** Kein neuer Angriff auf das Profil 10 × (1,3) + 1 × (1,4) selbst. Trägt einer der beiden Filter für A₉ nicht, sag das mit der Stelle, lass ihn weg und rechne mit dem anderen. Ist die Liste nach Teilfrage 1 länger als etwa 20 Profile, liefere sie und bearbeite in Teilfrage 2 nur die fünf mit dem kleinsten größten Korang.

## Lies

- `CLAUDE.md`
- `erkundung/chatgpt-forschungsanalyse-m9-11.md` §3 und §4
- `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` §0 bis §3
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-saettigung.md`: Urteile und Korrekturen
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` §4
- `erkundung/char2-allgemein/claude/chatgpt-a9-typ3.md` §2.1
- bei Bedarf `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Die Profilliste als Tabelle: Profil, Filter, Ergebnis, Fundstelle.
- Höchstens etwa 8 Seiten. Kleine Aufzählungsprogramme sind erlaubt; dann Programm und Ausgabe in einen Anhang.
