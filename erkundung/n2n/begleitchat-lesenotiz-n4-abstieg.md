Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Abstieg und Zweikernbarriere bei ⟨4,2,m⟩ (ChatGPT, 14.12.2026)

Zu `erkundung/n2n/chatgpt-n4-abstieg.md` (Lesestand `43518b6`). Auftrag: `erkundung/n2n/auftrag-chatgpt-n4-abstieg.md`. Von Justus in den Begleitchat gegeben, unverändert abgelegt.

## Anspruch

**übernommen (ChatGPT, ungeprüft).**

- Teilfrage 1 (Abstieg um sechs Produkte) schließt nicht. Eine Ausgabesubstitution spart stets vier Produkte; die Eingabesubstitution um zwei weitere scheitert am Korrekturterm M(A g(B₀)), außer M = 0 oder g = 0.
- Teilfrage 2: Lemma (I1): Für unabhängige y₀, y₁ im gemeinsamen Kern D gilt dim(E_{y₀}(X) ∩ E_{y₁}(X)) ≤ 1. Daraus (P7): Jeder zweidimensionale Teilkern hat gemeinsamen Produktrang mindestens 7. Mit der Verkürzung (V) folgt (K5): dim D ≥ 2 erzwingt dim D ≤ m − 5. Bei δ = 0 schließt das ρ = 3 und ρ = 4 für alle m ≥ 6 aus; bei m = 6 und 7 fällt damit der ganze Zweig δ = 0.

## Was der Begleitchat nachgesehen hat

**hergeleitet (Prosa).**

- §2.1 nachgerechnet: (E) mit d = 0 ist ein Verfahren für ⟨4,2,m − 1⟩ mit r − 4 Termen. Das ist die übliche Ungleichung R(m) ≥ R(m − 1) + 4; (V_E) stimmt.
- (I1) Schritt für Schritt nachgerechnet: Kreuzmultiplikation, (QS) für y₀, Teilerfremdheit unabhängiger Linearformen in Sym X, λ₁ = λ₂, dann (SN). Keine Division durch eine möglicherweise verschwindende Koordinate, keine Division durch 2.
- Die Voraussetzung, dass (QS) nicht von m = 5 abhängt, an §4.3 der Gesamtfassung nachgesehen: Der Beweis braucht nur (R), die Injektivität von E_y (also eine Rechtsinverse von E_yᵀ) und in Charakteristik 2 den Spann der aktiven Formen. Die Zahl 31 im Kasten (QS) ist dort nur die Länge; (R) kommt aus den Brent-Gleichungen und gilt für jedes m. (QS) wird in §4.3 vor der Dreierkette (§5) und ohne sie bewiesen; kein Zirkel.
- (P7) aus 𝒜 ⊙ b(y) = b(E_y(X)) und der Injektivität von b nachgerechnet. (K5): dim 𝒜 ⊙ b(D′) ≥ 7 und ≤ dim ℬ′ = m − s + 2. Bei δ = 0, ρ = 4 ist dim ℬ′ = 6.
- Die Behauptung ρ ≤ m − 2 bei δ = 0 und m ≥ 6 nachgerechnet (3ρ ≤ m + 7).

**hergeleitet (Rechnung des Begleitchats).** Zahlenprofile (ρ, l, h, δ) bei Länge 6m + 1 nach (K5), ohne Realisierbarkeitsaussage:

| m | Profile | Rest vorher (Dossier) | Rest nach (K5) | davon δ = 0 |
|---|---|---|---|---|
| 5 | 9 | 3 | 3 | 1 (Profil 5-7, ρ = 4, dim D = 1) |
| 6 | 16 | 7 | 5 | 0 |
| 7 | 25 | 13 | 9 | 0 |
| 8 | 38 | 22 | 16 | 1 |
| 10 | 75 | 50 | 38 | 4 |
| 12 | 131 | 95 | 75 | 11 |

Der Rest liegt jetzt fast ganz im Zweig δ ≥ 1.

## Einschätzung

**hergeleitet (Prosa).** (I1) und (P7) sind kurz, und nach der Nachrechnung tragen sie. Dazu kommen zwei Nebenwirkungen:

1. **Vereinfachung der ⟨4,2,5⟩-Kette.** Bei m = 5 ist dim ℬ = 5 < 7. (P7) schließt dim D ≥ 2 also direkt aus. Damit fällt die ganze Dreierkette in §5 der Gesamtfassung (Kettenlemma, Eigenvektorausschluss, Spektralprojektionen) weg, weil sie nur (QS) braucht.
2. **Vermutlich auch für n ≥ 5.** Für X = Fⁿ gäbe dieselbe Rechnung dim ≥ 2n − 1 gegen dim ℬ′ = n + 1 in (9) der Rechteckdatei. Ob (QS) dort in derselben Form vorliegt, ist nicht nachgesehen. Wenn ja, könnte das die Lean-Pakete Quadrat und Rechteck deutlich kürzen. Für Stufe 17 ändert das nichts (zeichengleiche Portierung).

**offen.**

- Gegenlesung von §3 (I1, P7, K5) durch ein Nicht-ChatGPT-Modell.
- Verallgemeinerung von (I1) auf s-dimensionale Kerne: Eine Schranke dim(𝒜 ⊙ b(D)) ≥ f(s) mit f(s) > (3s + 7)/2 würde den Zweig δ = 0 für alle m ≥ 6 schließen. Die bloße Paarschranke reicht dafür nicht; nötig wäre die Linearität von y ↦ E_y.
- Zweig δ ≥ 1: Die Sätze A, B, C der Gesamtfassung auf allgemeines m heben.
- Der Abstieg um sechs Produkte ruht.
