Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Dots Minorenargument für B2, Gegenlesung durch Opus (#1211, 15.12.2026)

Gelesen: `erkundung/opus-gegenlesung-425-b2-minoren.md` §7 (Lemma-Liste) und die Rückmeldung im Chat.

**übernommen (Opus):** Urteil „trägt mit Reparatur“. Dots Kern stimmt in jeder Charakteristik: Auf einer generischen Geraden geben die konstanten Zeilen der festen Zweiebene Rang 29, die Spalte zu μ_D verschwindet, die andere ist θ mal einer Linearform λ, also erzeugen die 30er-Minoren (λ). Reparaturen: (1) Die Koordinatencharts geben nicht dasselbe Minorenideal, sondern dasselbe bis auf Potenzen der Chartkoordinate; einfacher ist eine chartfreie Matrix aus allen sechs Erzeugern ξ_j e_i − ξ_i e_j der Hyperebene (156 Zeilen). (2) Für den ggT auf der generischen Geraden braucht die untere Schranke ein eigenes Lemma (teilerfremde Polynome bleiben auf einer generischen Geraden teilerfremd), rein polynomial über eine Resultante. Für B3 („Transporter auf Π generisch genau zweidimensional“) braucht es zusätzlich die 29er-Minoren. Spielzeugmodell über ℚ und GF(2) bestätigt beides. Ungeprüft: dass die Generizität aus B1 als Nichtverschwinden von Polynomen auf den Geradenkoordinaten formuliert werden kann (Beweisfassung §§2–3, „R3“).

**Einordnung:** Damit ist B2 ohne Tangentialräume und Transversalität fassbar, und es gibt eine Lemma-Liste (13 Punkte) für einen Lean-Auftrag. Für ⟨4,2,5⟩ in Lean bleiben Satz Z, Satz A und R3 zu klären; laut Beweisfassung §8 benutzen auch Z und A algebraische Geometrie über dem algebraischen Abschluss.

Aufträge: `erkundung/n2n/auftrag-opus-lean-425-b2.md`, `erkundung/n2n/auftrag-opus-bestandsaufnahme-lean-425.md`; dazu für n = 4 ab m = 6 `erkundung/n2n/auftrag-opus-lean-n4-etappe3.md`.

## Nachtrag 15.12.2026, 10:50 Uhr: Bestandsaufnahme (#1214) und Etappe 3 für n = 4 (#1213)

**übernommen (Opus, #1214):** ⟨4,2,5⟩ ≥ 32 in Lean: etwa 7 bis 10 Sitzungen (6 000 bis 9 000 Zeilen), ein Drittel liegt schon in den Paketen rechteck und n4. Größtes Risiko: die bilineare Schranke in Satz Z (Formate 3 × 4 → 5, 4 × 4 → 6), keine Abkürzung über binäre Formen; Skizze über Segre-Kegel, Höhensatz und Jacobson. Satz B (und damit B2) entfällt über ein neues Argument Q1 für 5-4b und 5-7 mit dim D = 1; Satz C bleibt für 5-6b. R3 gilt: 1 + 31 Polynome. Etappenplan E1 bis E7.

**Nachgerechnet (Q1, von Hand):** Bei (3,5,8,1) und (4,6,9,0) mit s = 1 gibt (S_t) mit q = 2 und q ≤ 2t genau t = 1; dann haben beide f̄ᵢ Rang 1 mit unabhängigen Bildern und Kern M; die Kopplung legt alle Gᵢ(D) in M, also Σ fᵢ(U_*) ⊆ I mit Dimension ρ ≤ 4, gegen (Qmin) ≥ 10 − 5 = 5. Keine Lücke gesehen. Gegenlesung durch ChatGPT vor dem Bau beauftragt.

**übernommen (Opus, #1213):** n = 4, Etappe 3 in Lean: (MP), (MPmix), (Def), (BS), δ ≤ 2 und δ ≤ 1, ohne `sorry`, nur Standardaxiome; Actions grün.

**Einordnung:** Für das Bündel „Yang + 1 für alle m ≥ n ≥ 4“ fehlen damit n = 4 Etappen 4 bis 6 (etwa 2 000 bis 3 000 Zeilen) und ⟨4,2,5⟩ (7 bis 10 Sitzungen). Bei paralleler Arbeit ist das eher eine Woche als ein Monat, mit dem Risiko in der bilinearen Schranke. Das B2-Paket bleibt nützlich (Unterbau für Satz A).

## Nachtrag 15.12.2026, 11 Uhr: Gegenlesung von Q1 durch ChatGPT

**übernommen (ChatGPT, `erkundung/n2n/chatgpt-gegenlesung-q1-425.md`):** trägt, ohne Reparatur. Q1 schließt 5-4b und 5-7 mit dim D = 1 über jedem Körper aus; (Qmin) bei m = 5 eigenständig nachgeprüft (die Beweiseingänge von (QS) verlangen nicht m ≥ 6). Satz B ist entbehrlich; 5-6b mit dim D = 1 bleibt bei Satz C, der Satz B nicht voraussetzt. Neue Abdeckung: A für D = 0, Q1 für 5-4b und 5-7 mit s = 1, C für 5-6b mit s = 1, §5 für s = 2. Redaktionell: In Opus §2.4 kommt t auch bei m = 6 schon aus (S_t), nicht aus (Tline).

**Folge:** Für ⟨4,2,5⟩ in Lean entfallen Satz B und B2. Das B2-Paket bleibt Unterbau für Satz A (Linearitätslemma). Auftrag für das Gerüst E1: `erkundung/n2n/auftrag-opus-lean-425-e1.md` (Start nach (Qmin) aus n = 4, Etappe 5).
