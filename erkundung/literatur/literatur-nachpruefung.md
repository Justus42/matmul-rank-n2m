Außerhalb der Stufen, ungeprüft, kein Status.

# Nachprüfung der offenen Literaturpunkte (Chat, 05.12.2026)

Anlass ist der Gemini-Bericht `gemini-literatur-32m.pdf` und seine nicht geprüften Quellen. Gesucht wurde vor jeder weiteren Einreichung nach einer Arbeit, die eine der Projektaussagen zu ⟨3,2,m⟩ vorwegnimmt oder ihr widerspricht. Gemeint sind m = 7, 8, die Familien 5k+2 und 5k+3, m = 9 bis 11 sowie die Steigung über 4,8. Die Suche war nicht erschöpfend.

## Geprüft und ohne Treffer

| Quelle | Ergebnis |
|---|---|
| arXiv, Suche nach Abstract-Stichworten (Hopcroft–Kerr; tensor rank + lower bound; bilinear complexity; Lean), Einträge seit August 2026 | Zu ⟨3,2,m⟩ gibt es nur Yang (2609.14393, letzte Version v3 vom 12.10.2026) und Tsyganov et al. (2609.22054, nur v1). Kein neuerer Preprint zu ⟨3,2,m⟩, keine Steigung über 4,8. Die übrigen Treffer betreffen ⟨3,3,3⟩ oder Additionszahlen. |
| OpenAI, „The matrix multiplication exponent is nine fourths“ (24.11.2026, github.com/openai/math, Preprint ohne unabhängige Prüfung) | Corollary 1.3 gibt für T_{a,b,c} die Schranke max{ab, bc, ca, (abc)^{3/4}} für den geometrischen Grenzrang. Für ⟨3,2,m⟩ sind das 3m. Kein Einfluss. |
| Landsberg, arXiv:1206.1530 | Die Rechteckschranken gelten nur für ⟨n,n,m⟩, nicht für ⟨3,2,m⟩. |
| Burichenko 2024, DOI 10.4213/dm1804 | Aufgelöst. Der Titel nennt 3×2 mal 2×3, also nur m = 3. |
| Shitov 2026, DOI 10.13140/RG.2.2.29432.61441 | Aufgelöst. Nach Yangs Literaturliste betrifft er ⟨2,2,m⟩. |
| Ja'Ja'–Takche 1985 (10.1016/0020-0190(85)90016-X), Alekseyev 1985 (10.1016/0196-6774(85)90019-7), Bläser 1999 (10.1007/s000370050028), Hopcroft–Kerr 1971 (10.1137/0120004) | DOIs aufgelöst, keine Rückziehung bei Crossref. Inhalt laut Sekundärquellen: ⌈105m/23⌉ nur über F₂, m = 2, 4m+2, 5m. |
| D'Ambrosio, Zenodo | Beide DOIs lösen auf. Der Bericht nennt …176, arXiv:2609.06725 zitiert …175. Wahrscheinlich Version und Konzept. Betrifft nur F₂ und ⟨2,3,4⟩. |
| Palomar, Feed `recent.json` (Einträge etwa 03.12. bis 05.12.2026) | Zu Matrixmultiplikation nur der eigene Eintrag 000060 und Donahue 12-04-000034 (Bläser-Schranke ⟨n,n,n⟩, quadratisch). Ältere Einträge sind über den Feed nicht erfasst. |

## Offen

- **Nazarov 2023 – erledigt (Russisches Original gelesen):** Вестник МГУ, Сер. 15, 2023, № 4, S. 41–53, DOI 10.55959/MSU/0137–0782–15–2023–47–4–41–53 (englisch 10.3103/S0278641923040155). Den Volltext hat Justus über ChatGPT beschafft. Er ist nicht im Repo abgelegt (Urheberrecht).
  - **Theorem:** Für s ≥ n ≥ 2 über F_K gilt d ≥ (n+s−1)(1 + 1/(f−1))·m. Für s > n = 2 ist f = K^s + 1, die Schranke also (s+1)(1 + K^{−s})·m.
  - **Für ⟨2,3,m⟩** (n = 2, s = 3) ergibt das 4(1 + K^{−3})·m: über F₂ 4,5·m, über F₃ etwa 4,15·m, darüber weniger.
  - **Andere Anordnungen** mit m als fester Dimension geben höchstens etwa 3m.
  - **Ergebnis:** Die Schranke liegt unter 24/5 und sogar unter Ja'Ja'–Takche (105/23 ≈ 4,565 über F₂). Sie berührt keine Projektaussage.
- **Ältere Palomar-Einträge und Nicht-arXiv-Quellen** (ResearchGate, Zenodo, russische Zeitschriften): nicht systematisch durchsucht.

## Nachtrag: Lesung von Nazarov durch ChatGPT (`chatgpt-nazarov-lesung.md`)

Der Chat hat die Lesung nachgerechnet:

- **Die Zahlen stimmen.**
  - Schranke ⌈4m(1+q⁻³)⌉; über F₂ ergibt das 41, 45, 50, 68, 72, 90 für m = 9, 10, 11, 15, 16, 20.
  - Lemma 4 lautet für n = 2, s = 3 bei beiden Typen r ≥ 4m + k.
  - Die Unterräume L* = {(a b c; −c 0 0)} und L@ = {(b c 0; a −b −c)} stimmen mit den Basen V*, V@ aus dem Artikel überein.
  - Rangverteilung über F₂: Gesamtraum 21/42, L* 3/4, L@ 1/6.
  - Unterraumzahlen von F₂⁶: 63, 651, 1395, zusammen 2825.
- **Die Einordnung als „kein Ausschluss für m = 9“ ist richtig.** Bei paarweise verschiedenen Koeffizientenmatrizen liegen höchstens 7 in einem solchen Unterraum, also k ≤ 7 < 8.
- **Einschränkungen, die die Lesung zu schwach betont:**
  1. Der Ansatz zählt über einem festen endlichen Körper. Untere Schranken über F₂ übertragen sich nicht auf F₄ oder auf algebraisch abgeschlossene Körper, denn es gilt nur R_E ≤ R_K für E ⊇ K. Ein Ausschluss über F₂ ergäbe also höchstens R_{F₂}(⟨3,2,9⟩) = 45, nicht Charakteristik 2 allgemein. Das Projektziel „jeder Körper“ erreicht er nicht.
  2. Die vorgeschlagene Erweiterung, alle Unterräume L mit Restriktionsschranke ρ_m(L) durchzugehen, ist im Kern Wangs automatisiertes Verfahren (arXiv:2603.07280: Restriktionsklassen bis auf Symmetrie, Substitution). Sie ist also kein neuer Ansatz. Bisher ist sie nur für kleine Formate durchgerechnet.
- **Folgerung des Chats:** Kein neuer Strang. Der Weg in Charakteristik 2 über den algebraischen Abschluss bleibt der Hauptweg. Ein F₂-Strang à la Wang wäre ein Nebenergebnis, kein Ersatz.
