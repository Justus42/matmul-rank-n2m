Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Literaturwache ⟨2,4,m⟩ (ChatGPT) und Gegenlesung der kleinen Kerne (Neon), 14.12.2026

Zu `erkundung/n2n/chatgpt-literaturwache-n4.md` (Lesestand `812e67d`) und PR #1179 (`erkundung/n2n/antigravity-gegenlesung-kleine-kerne.md`).

## Gegenlesung der kleinen Kerne

**übernommen (Neon, laut PR #1179).** Alle vier Punkte „trägt“: (Qmin), die vier Profile bei m = 6 mit Basiswechsel, (SI) und das Profil bei m = 7, der Kettenschluss für m = 6 und 7.

## Literaturwache

**übernommen (ChatGPT, Recherche).**

- Beste gefundene Untergrenzen: Yang v3 (Satz 2), 37, 43, 49, 55 für ⟨2,4,m⟩, m = 6 bis 9, über jedem Körper; Bläser (5m + 3) und ältere Schranken liegen darunter. Leaps in Bounds führt für ⟨2,4,6⟩ 37 (Yang) und 39. Keine Arbeit mit 38, 44, 50 oder 56 gefunden, auch keine körperabhängige.
- Beste Verfahren: 39 (Hopcroft–Kerr, nach Kauers–Moosbauer 2023 charakteristikunabhängig), 45 und 51 (AlphaEvolve, über ℤ), 58 (26 + 32, über ℤ[1/2]); in Charakteristik 2 für m = 9 jedenfalls 59.
- Grenzen der Suche: kein vollständiger Zitationsgraph; die Leaps-Seiten für m = 7 bis 9 waren nicht abrufbar.

**hergeleitet (Prosa).** Die Literaturintervalle sind [37, 39], [43, 45], [49, 51], [55, 58] (Char. 2: [55, 59]). Die Zielmarken der Kette liegen jeweils genau eins über Yang und unter jeder bekannten Obergrenze. Kein Gegenbeleg, kein Vorrang gefunden.

## Stand der Kette für ⟨4,2,m⟩, m = 6 bis 9

**hergeleitet (Prosa).** Jedes Glied ist von ChatGPT geschrieben, vom Begleitchat nachgerechnet und von Neon gegengelesen; die zwei Beiträge des Begleitchats (Büschelschranke δ ≤ 2, Kettenschlüsse) sind von ChatGPT bzw. Neon gegengelesen. Die Glieder:

| Glied | Datei | Gegenlesung |
|---|---|---|
| Normalform, (S_y), (R), (QS), (1), (S) | `chatgpt-425-geschlossene-beweisfassung.md` §§2 bis 4 | Neon (PR #1167, #1171) |
| Zweikernbarriere (I1, P7, K5) | `chatgpt-n4-abstieg.md` §3 | Neon (#1167) |
| Mehrkernschranke (P_s) | `chatgpt-n4-mehrkern.md` §2 | Neon (#1177) |
| Gleichheitsfamilie ρ = 5, δ = 0 | `chatgpt-n4-gleichheitsfamilie.md` | Neon (#1171) |
| Gleichheitsfall dim D = m − 5, δ ≥ 1 | `chatgpt-n4-gleichheitsfall-delta.md` | Neon (#1173) |
| Fast-Gleichheit dim D = m − 6; Büschelschranke δ ≤ 2 | `chatgpt-n4-fastgleichheit.md`; Lesenotiz | Neon (#1175), ChatGPT |
| δ = 2 ausgeschlossen | `chatgpt-n4-delta-zwei.md` | Neon (#1177) |
| Kettenschluss m = 8, 9 | `begleitchat-lesenotiz-n4-delta-zwei.md` | Neon (#1177) |
| kleine Kerne m = 6, 7; Kettenschluss | `chatgpt-n4-kleine-kerne.md`; Lesenotiz | Neon (#1179) |

Alle Gegenlesungen stammen von einem einzigen Fremdmodell (Neon). Eine zweite unabhängige Lesung der ganzen Kette am Stück fehlt; ebenso eine zusammenhängende Beweisfassung und eine Formalisierung.

## Nächste Schritte

**offen.**

1. Zusammenhängende Beweisfassung in einer Datei (ChatGPT, Auftrag liegt vor).
2. Danach eine Lesung der ganzen Fassung am Stück durch ein Modell, das bisher nicht beteiligt war (Vorschlag: Fable oder Astra, nach Freigabe).
3. Entscheidung von Justus über Lean und über einen Eintrag.
4. Fortsetzung ab m = 10 (wenige Profile mit δ = 1).
