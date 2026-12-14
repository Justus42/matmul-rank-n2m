Außerhalb der Stufen, ungeprüft, kein Status.

# Dossier: Yang + 1 für ⟨4,2,m⟩, also R_K(⟨4,2,m⟩) ≥ 6m + 2

Dossier des Begleitchats vom 14.12.2026. Es fasst zusammen, was im Repo zur Frage liegt, und setzt keinen Status. Maßgeblich bleiben die genannten Dateien.

## 1. Frage

**hergeleitet (Prosa).** Gilt R_K(⟨4,2,m⟩) ≥ 6m + 2 für alle m ≥ 4 über jedem Körper? Yangs Satz 2 (arXiv:2609.14393v3) gibt 6m + 1 = (n+2)m + n − 3 bei n = 4. Zu zeigen wäre also: Es gibt kein Verfahren der Länge 6m + 1. Für n ≥ 5 liegt die entsprechende Aussage als Lean in der Erkundung vor (`erkundung/n2n/lean/paket-rechteck/`, Strang 5 der Landkarte); n = 4 fehlt dort.

## 2. Bekannte Punkte

| m | 6m + 2 | Untergrenze | Marke | Obergrenze |
|---|---|---|---|---|
| 4 | 26 | 26 | geprüft (B-034) | 26 |
| 5 | 32 | 32 | nur Prosa, Teile gegengelesen (`erkundung/chatgpt-425-geschlossene-beweisfassung.md`) | 32 bei 2 ≠ 0, 33 in Charakteristik 2 (laut Literaturwache) |
| m ≥ 6 | 6m + 2 | 6m + 1 (Yang) | übernommen (Yang) | ⌈13m/2⌉ (Hopcroft–Kerr) |

**hergeleitet (Prosa).** Beide bekannten Punkte liegen genau auf 6m + 2. Die Lücke zu Hopcroft–Kerr wächst wie m/2.

## 3. Was bisher daran gescheitert ist

- **übernommen (`erkundung/s10-einschaetzung.md`, §1.2, 30.11.2026).** Stufe 10 empfahl „lohnt nicht“. Grund: Der damalige Weg über Z₂, Modulstabilität und das Lemma über V₀ streicht bei m = 4 keinen der vier Restfälle, obwohl Länge 25 dort nach B-034 unmöglich ist. Die Schranke mit Z₂ ist als Zahlenungleichung gleichwertig zu Yangs Ungleichung (2). Dieser Weg ist überholt: Seitdem gibt es die Sternabschätzung (S), die Dreierkette, die Rückkehridentität (R), den Quadrikenschluss (QS) und die Sätze Z, A, B, C aus der ⟨4,2,5⟩-Arbeit.
- **übernommen (`erkundung/chatgpt-n4-dreierkette-reichweite.md`).** Die Dreierkette braucht bei n = 4 einen gemeinsamen Kern D mit dim D ≥ m − 3 (allgemeiner: einen zweidimensionalen Teilkern mit gemeinsamem Produktrang höchstens fünf). Die bloße Bedingung dim D ≥ 2 reicht nur bei m = 5. Zahlenzeuge bei m = 6: (ρ, l, h, δ) = (4, 6, 9, 0) mit dim D = 2 < 3.

## 4. Profilrechnung für allgemeines m

**hergeleitet (Rechnung des Begleitchats).** Bei Länge 6m + 1 gilt dim Q = m + 1. Die Profilbedingungen der ⟨4,2,5⟩-Fassung (§3) lauten dann allgemein

- (1) h ≤ l + 3 (Yangs Gleichung (1)),
- (S) 2h ≥ 3ρ + l + 2δ,
- 3 ≤ ρ ≤ l ≤ m + 1, dim N = m − ρ, δ ≤ 2·dim N.

Bei δ = 0 ist D = N, also dim D = m − ρ. Die Schnittstelle der Dreierkette (dim D ≥ m − 3) ist also genau bei ρ = 3, δ = 0 erfüllt. Zählung der Zahlenprofile (ρ, l, h, δ), ohne Realisierbarkeitsaussage:

| m | Profile | davon ρ = 3, δ = 0 (Dreierkette) | Rest | größtes ρ |
|---|---|---|---|---|
| 5 | 9 | 6 | 3 | 4 |
| 6 | 16 | 9 | 7 | 4 |
| 7 | 25 | 12 | 13 | 4 |
| 8 | 38 | 16 | 22 | 5 |
| 10 | 75 | 25 | 50 | 5 |
| 12 | 131 | 36 | 95 | 6 |

**hergeleitet (Rechnung).** Probe: Bei m = 5 ist der Rest genau {(3,5,8,1), (3,6,9,1), (4,6,9,0)}, also die Profile 5-4b, 5-6b und 5-7. Die Gesamtfassung schließt sie mit den Sätzen A, B und C aus; die übrigen sechs fallen mit der Dreierkette. Das stimmt mit §8 der Gesamtfassung überein. Bei m = 6 kommen (3,7,9,1), (3,7,10,1), (3,7,10,2) und (4,7,10,0) dazu.

**hergeleitet (Prosa).** Der Rest wächst etwa quadratisch in m. Ein Ausschluss Profil für Profil wie bei m = 5 trägt deshalb nicht. Gebraucht wird ein Argument, das für alle m gleich funktioniert. Zum Vergleich: Die Zählung mit dem Skript aus Stufe 10 (`erkundung/s10-06/restfaelle.py`, andere Größen) ergibt 4, 7, 11, 16 und 19 Fälle für m = 4 bis 8.

## 5. Mögliche Wege

**offen.**

1. **Abstieg in m.** Wenn jedes Verfahren der Länge 6m + 1 für ⟨4,2,m⟩ (m ≥ 6) ein Verfahren der Länge höchstens 6(m − 1) + 1 für ⟨4,2,m − 1⟩ ergibt, folgt die Aussage für alle m ≥ 5 aus R(⟨4,2,5⟩) ≥ 32 allein. Gebraucht wird also: eine Spalte von B kostet mindestens sechs Produkte. Die Obergrenzen (26, 32, 39, 46, …) widersprechen dem nicht. Ob die Strukturgrößen aus §4 so einen Abstieg tragen (etwa über eine Spalte, die mit dem gemeinsamen Kern verträglich ist), ist ungeklärt.
2. **Andere Schnittstelle der Dreierkette.** Für ρ ≥ 4 einen zweidimensionalen Teilkern mit gemeinsamem Produktrang höchstens fünf erzwingen (`chatgpt-n4-dreierkette-reichweite.md`, §4).
3. **Gruppenweise Sätze.** A, B, C und Z auf ganze Familien des Rests heben (δ ≥ 1 bei ρ = 3; ρ ≥ 4 bei δ = 0).

Weg 1 wäre der eleganteste, weil er ein einzelnes Lemma braucht und die ⟨4,2,5⟩-Arbeit als Anker nutzt. Er hängt aber daran, dass 32 bei m = 5 trägt, und dafür fehlt noch die Gegenlesung der Gesamtfassung durch ein Nicht-ChatGPT-Modell (Landkarte, Strang 6).

## 6. Maßgebliche Dateien

- `erkundung/chatgpt-425-geschlossene-beweisfassung.md` (§§2 bis 5 und 8)
- `erkundung/chatgpt-n4-dreierkette-reichweite.md`
- `erkundung/n2n/chatgpt-rechteck-dreierkette.md` (§§1.3, 2, 3.2 bis 3.4)
- `erkundung/s10-06-n4-laenge-6m1.md` und `erkundung/s10-einschaetzung.md` (§§1.2, 3)
- `lean/prosa/yang_n4.md`
- Yang, arXiv:2609.14393v3, Satz 2 und Gleichung (1)
