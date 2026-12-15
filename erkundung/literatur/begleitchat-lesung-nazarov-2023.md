Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung Nazarov 2023 durch den Begleitchat (15.12.2026)

**Quelle:** А. А. Назаров, „О нижней оценке билинейной сложности умножения матриц над конечным полем“, Вестн. Моск. ун-та, Сер. 15, 2023, № 4, С. 41–53, DOI 10.55959/MSU/0137-0782-15-2023-47-4-41-53; englisch: Moscow Univ. Comput. Math. Cybern. 47(4), 218–231, DOI 10.3103/S0278641923040155. Justus hat das russische PDF beschafft; der Begleitchat hat es vollständig gelesen. Das PDF liegt nicht im Repo, weil es urheberrechtlich geschützt ist.

## Satz (übernommen, Abschnitt 2 und 4 der Arbeit)

Über 𝔽_K gilt für die Multiplikation von n×s mit s×m, 2 ≤ n ≤ s:

R ≥ (n + s − 1)·(1 + 1/(f(K,n,s) − 1))·m

mit f = (K^s − 1)²/(K^s − 2K + 1) für s = n ≥ 3; f = (K^{s−1} − 1)(K^s − 1)/(K^{s−1} − K^{s−n}) für s > n ≥ 3; f = K^s + 3 für s = n = 2; f = K^s + 1 für s > n = 2. Per Dualität gilt das für jede Reihenfolge der Formate. Der Autor schreibt, der Satz verbessere Bläsers (n + s − 1)m + n + s − 3 für großes m.

**Methode (übernommen):** Ein Mittelungsargument über die Bahnen eines festen Unterraums L* unter GL × GL (Lemmata 3, 5). Dazu kommt Lemma 7: Liegen k der linken Faktoren in einem Unterraum dieses Typs, dann gilt d ≥ (n + s − 1)m + k. Die Grundsteigung ist also Bläsers n + s − 1. Der Zuschlag hängt von der Körpergröße ab und geht mit 1/K^s gegen null.

## Einsetzen in unsere Formate (hergeleitet, exakt nachgerechnet)

| Format | K = 2 | K = 3 | Unsere Vergleichsgröße |
|---|---|---|---|
| ⟨3,3,m⟩ (n = s = 3) | 245/44 ≈ 5,568 | 1690/327 ≈ 5,168 | Stapleton 6, Satz F über 𝔽₂ 2097/349 ≈ 6,009 |
| ⟨3,2,m⟩ (Formate 2 und 3) | 9/2 = 4,5 | 112/27 ≈ 4,148 | Yang 24/5 = 4,8; unser 165/34 ≈ 4,853 |
| ⟨4,2,m⟩ | 85/16 ≈ 5,313 | ≈ 5,062 | Yang 6 |
| ⟨5,2,m⟩ | 99/16 ≈ 6,188 | ≈ 6,025 | Yang 7 |

Bei ⟨n,2,m⟩ ist die Steigung (n + 1)(1 + 1/K^n). Sie liegt für jedes n und K unter n + 2. Bei ⟨3,3,m⟩ ist f wachsend in K, das Maximum liegt also bei K = 2 mit 245/44 < 6.

## Folgerung

Nazarov 2023 nimmt **Satz F nicht vorweg** und berührt keine Schranke des Projekts zu ⟨n,2,m⟩: Seine Steigungen liegen überall unter Stapletons 6 bzw. unter Yangs n + 2. Damit ist der offene Vorbehalt der Literaturwache `chatgpt-literaturwache-satz-f.md` §4 erledigt. Die Literaturwache bleibt ein einzelner Durchgang ohne Vollständigkeitsanspruch. Die Arbeit gehört wie JáJá–Takche in die Vorgeschichte: Für ⟨3,3,m⟩ über endlichen Körpern gab es vor Stapleton Steigungen unter 6, die von der Körpergröße abhängen.
