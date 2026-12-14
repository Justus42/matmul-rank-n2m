Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Mehrkernschranke bei ⟨4,2,m⟩ (ChatGPT) und Modellzoo der Musteranalyse (Fable), 14.12.2026

Zu `erkundung/n2n/chatgpt-n4-mehrkern.md` (Lesestand `15189db`, Auftrag `auftrag-chatgpt-mehrkern.md`) und §2.4 und §3 von `erkundung/fable-musteranalyse.md` (PR #1168). Beide Läufe arbeiteten unabhängig voneinander.

## Anspruch

**übernommen (ChatGPT, ungeprüft).**

- (P_s): dim(𝒜 ⊙ b(D)) ≥ s + 5 für jeden Kern der Dimension s ≥ 2. Beweis: Verkürzung im Produktraum V_D statt in ℬ, dann (P7).
- Schärfe: Ein Polynommodell (𝒜 = Auswertung von ⟨1, T², T⁴ + T, T⁵⟩, D = Polynome vom Grad < s, ℬ = Grad ≤ s + 4) erfüllt (SN), (S_y), Linearität und (QS) für jeden Multiplikator zugleich und hat genau s + 5. Aus diesen Eingängen allein folgt also nicht mehr als (P_s). Für tatsächliche Verfahren fehlt (R) mit dem Ausgabekanal W.

**übernommen (Fable, ungeprüft).** Ein Determinantenmodell hat bei s = 3 den Wert 8 (gerechnet). Vermutung („Zoo-Schranke“): ≥ 8 bei s = 3, ≥ 10 bei s = 4, über (3s + 7)/2 für alle s ≥ 4, allein aus (SN), (S_y) und (QS).

## Was der Begleitchat nachgesehen hat

**hergeleitet (Prosa).**

- Den Beweis von (P_s) nachgerechnet: π_Z ist auf U = b(D) surjektiv, wegen U ⊆ V_D also auch auf V_D. 𝒜 ⊙ b(D′) liegt im Kern von π_Z auf V_D, daher 7 ≤ dim V_D − (s − 2). Das trägt.
- Das Polynommodell nachgerechnet: die zehn Produkte in §3.3 (Grade 0, 1, 2, 4, 5, 6, 7, 8, 9, 10, Leitkoeffizient 1), die Gradschranke s + 9 < r und A₀·D₀ = P_{s+4} für s = 2, 3, 4.

**hergeleitet (Rechnung des Begleitchats).** Das Modell über F₁₀₀₀₇ mit r = 6m + 1 zufälligen Stellen, m = s + 5: dim(𝒜 ⊙ b(D)) = 7, 8, 9, 10, 11 für s = 2 bis 6; (QS)-Rang 10 für je 20 zufällige Multiplikatoren.

## Abgleich der beiden Läufe

**hergeleitet (Prosa).**

1. **s = 3:** Fables Modellwert 8 und (P_s) = 8 stimmen überein. Fables offene Frage, ob 7 vorkommt, ist beantwortet: nein, (P_s) schließt es aus. Fables Schritt 2 (dim ≥ 8 bei s = 3 zeigen) ist damit erledigt.
2. **s = 4:** Fables Zoo-Schranke „≥ 10“ ist **im abstrakten Rahmen widerlegt**: Das Polynommodell erfüllt alle Eingänge, die Fable nennt, und hat den Wert 9. Fables Zoo enthielt dieses Modell nicht. Damit ist auch Fables Schritt 1 (Zoo-Test) gegenstandslos.
3. **Was folgt:** (P_s) liefert für tatsächliche Verfahren nichts über (K5) hinaus, weil 𝒜 ⊙ b(D) ⊆ ℬ und dim ℬ = m. Weiter kommt man nur mit (R), den Brent-Gleichungen oder Yangs Gleichung (1).

## Neue Schnittstelle: die Gleichheitsfamilie ρ = 5

**hergeleitet (Prosa).** Bei δ = 0 ist s = m − ρ. Aus (P_s) und 𝒜 ⊙ b(D) ⊆ ℬ folgt m − ρ + 5 ≤ m, also ρ ≥ 5 (das ist (K5)). Bei ρ = 5 gilt Gleichheit, **𝒜 ⊙ b(D) = ℬ**, für jedes m ≥ 8. Fables Restprofil (m, ρ, δ) = (8, 5, 0) ist der kleinste Fall dieser Familie; Fables Normalform (X ⊗ D → Y surjektiv) gilt für die ganze Familie. Das Polynommodell realisiert genau diese Gleichheit (m = s + 5). Ein Widerspruch muss also aus (R) oder W kommen.

**hergeleitet (Rechnung des Begleitchats).** Zahl der Zahlenprofile mit δ = 0 nach (K5): bei m = 8 eines (ρ = 5), bei m = 9 zwei, bei m = 10 vier, bei m = 11 sieben, bei m = 12 elf. Bis m = 10 haben alle ρ = 5, ab m = 11 kommt ρ = 6 dazu.

## Zu Fables übrigen Befunden

**offen.** Nicht nachgesehen: die Graph-Buchführung m = 7V − E (§1.2, nach Fable nur für Punkt- und Dreiecksatome hergeleitet), die Vermutungen R(10) = 50, R(11) = 55, R(12) = 60 und die Trennung der Körpereffekte (§1.4; prüfbare Folge: 1626/335 auch über GF(4)). Die Formel 5 − 1/(14 − d̄) mit d̄ = 0, 1, 3 für 69/14, 64/13, 54/11 und d̄ = 7,2 für 165/34 ist arithmetisch richtig. Nach Fable liest ein Nicht-Claude-Modell; Fables Schritt 3 (Zwei-Atom-Kerne gegen Restprofile) bleibt als Kandidat.
