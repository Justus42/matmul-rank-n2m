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

## Nachtrag: Deep Research zu Quellen außerhalb von arXiv (`gemini-literatur-nicht-arxiv.pdf`)

Der Bericht stammt von Gemini Deep Research und ist auf den 05.12.2026 datiert. Der Chat hat ihn gelesen, die Einzelangaben aber nicht geprüft.

- **Was durchsucht wurde und mit welchem Ergebnis:**
  - Palomar über die Such-API, auch ältere Einträge.
  - GitHub-Repositorien und Kataloge.
  - ResearchGate, Zenodo und HAL.
  - Russische Zeitschriften (Math-Net, Diskretnaya Matematika, Vestnik MGU, Matematicheskie Zametki).
  - Chinesische Zeitschriften, ohne CNKI-Volltexte.
  - CCC, STOC, FOCS und ISSAC 2025–2026.
  - Mathfell, IsItSolved, Hexagon, ECCC und Blogs.

  Ergebnis: Es gibt keinen Fund zu exakten Rängen für m = 9 bis 13, keine Steigung über 24/5 und keine Schranke in Charakteristik 2 für m ≥ 7.
- **Was zwar gefunden wurde, aber schwächer ist:**
  - Grenzrang-Schranken über ℂ: Landsberg–Ottaviani mit etwa 18m/5 und Conner–Harper–Landsberg für m = 2, 3.
  - Historische Vorläufer: Lafon–Winograd und Takche 1984.
  - Donahue, Palomar 12-04-000034: klassische Schranken neu formalisiert.
- **Eine Arbeit konnte nicht im Volltext geprüft werden:** V. P. Burichenko, „Truncated matrices of size 4×2n and applications to fast matrix multiplication“, Diskretnaya Matematika 37(3) (2025) 6–49, doi:10.4213/dm1857. Der Titel deutet auf ⟨4,2,n⟩ hin, nicht auf ⟨3,2,m⟩. Sie könnte für den eigenen Eintrag ⟨4,2,4⟩ = 26 relevant sein.

## Nachtrag: Burichenko 2025 (dm1857) gelesen

Das russische Original hat Justus über ChatGPT beschafft. Es ist wegen des Urheberrechts nicht abgelegt. Der Chat hat die Hauptaussagen gelesen.

- **Theorem 1.** Für den Raum L der blockskalaren abgeschnittenen 4×2n-Matrizen X(A,0,A), A ∈ M_{2,n}, gilt r(2) = 7, r(3) = 11, r(4) = 14 und r(n) ≥ 3n+2 für n ≥ 5. Der Rang wird bezüglich zerlegbarer abgeschnittener Matrizen gemessen. Der Beweis setzt einen unendlichen Körper voraus, die unteren Schranken übertragen sich auf endliche Körper (Bemerkung 1).
- **Bezug.** Es gilt r_K(m,2,p) ≥ r(m,p). Hier ist m = 2, das Ergebnis betrifft also ⟨2,2,n⟩ und liefert r_K(2,2,n) ≥ 3n+2. Das ist schwächer als die bekannten Schranken (Alekseyev, Shitov 7n/2). Weder ⟨3,2,m⟩ noch ⟨4,2,n⟩ sind betroffen. Die Vermutung im Deep-Research-Bericht, es gehe um ⟨4,2,n⟩, trifft nicht zu.
- **Zweck nach dem Autor.** Die Arbeit ist eine Methodenstudie zur „Methode der abgeschnittenen Matrizen“ (aus Burichenko 2024, r(3,3) ≥ 15) mit Blick auf ⟨2,2,5⟩. Schon r(2,3) bereitet nach dem Autor unerwartete Schwierigkeiten.
- **Einordnung des Chats.** Keine Projektaussage ist berührt. Die Methode arbeitet ohne Bedingung an die Charakteristik, ist aber bisher nur für sehr kleine Formate durchgeführt. Ein Nutzen für m = 9 in Charakteristik 2 ist nicht erkennbar.
