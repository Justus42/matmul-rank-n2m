> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 17:05
> - Batch: Auftrag claude:msgbatch_01HFC1tk83RjtLoxJLhmJfVP, abgegeben 11.12.2026, 15:45, fertig 11.12.2026, 15:51
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 110.531 · Ausgabe 53.103 (davon Denken 48.448)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,50 US-$ (Eingabe 110.531 × 4 $/M, Ausgabe inkl. Denken 53.103 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung der Strata-Ergebnisse aus PR #555 (AR)

Gelesen: `CLAUDE.md`, AR, GA und die Lesenotiz zum Extremalprofil. Die Astra- und R8-Eingänge kenne ich nur aus AR und GA. Die Skripte und das LP habe ich nicht ausgeführt und das LP-Programm aus PR #951 nicht gesehen; alle Rechnungen unten sind Handrechnungen. Aus dem Projektgedächtnis war nichts eingeblendet.

## Teil 1: Gegenlesung

### 1. Prüfung von Astra 3 — trägt mit Ergänzung

**hergeleitet (Prosa)** — Ohne Abweichung nachgerechnet habe ich:
- die vier Roh-Brent-Gleichungen, die Scherung, FE und T7;
- (2), (3), (4a), (4c) und (6) samt Δ·im p_β ⊆ Q und Δ·J_z ⊆ Q;
- die Elimination zu (7a), (7b) und (8);
- die Werte 39/8, 161/33 und 93/19, die L-Ungleichung (mit +48·d_Y) und beide hinreichenden Bedingungen.

Vier Ergänzungen sind nötig:

- **a_i·Z ⊆ K″ fehlt als eigener Schritt.** (4a) braucht es für die Invarianz von U ⊕ Z, (4c) für ℓ·(K′ ⊕ Z) ⊆ K″. Es folgt so: Für j in ker σ und v = D·Θ(j) ist A_i(z)·v = −Σ_k Δ_ki·q_z ξ_k, und das liegt wegen Δ·J_z ⊆ Q in Q.
- **„t_all = 0, also u = 0“ ist so kein Schluss.** B(E) = 0 heißt nur b_0·E ⊆ K″. Für das Verschwinden des ersten Fehlers braucht man ε ≤ d_Ω + t_λ. Diese Zeile steht in GA (dort aus R8 §A.1–3), in AR aber nicht.
- **(1) ist in AR übernommen, nicht hergeleitet.** Die Zeile passt aber zu GA: Aus LPQ mit δ_T = 0, e_Ω ≤ EE ≤ 2R, B + R ≤ ε + σ, L4, Q20 und ε ≤ d_Ω + t_λ folgt 6n − L ≤ 12(d_Ω + t_λ) + h* − 2ν.
- **Zeichen sind mehrfach belegt.** „u“ steht für den Fehler, für t_λ − d_Y und für dim U. „L“ steht für dim HP_2, für L_verl und für die Geradenzahl.

### 2. Stratum d_Ω = 1 — Lücke (im Beleg, kein gefundener Fehler)

**hergeleitet (Prosa)** — Die Arithmetik stimmt: (7a) + 11·(4c) + (G1) + DIM1 gibt 3m + 17d_Y + 17e + 4h* + 2ν ≤ 9x + 6·d_Ω, also r ≥ (73m − 2)/15.

D1a konnte ich rekonstruieren, aber nur unter einer Lesart, die AR nicht ausschreibt: N♯ = {n in M_Ω : a_1 n, a_2 n in M_Ω}, Blöcke als minimale Idempotente des Stabilisators von M_Ω. Dann gilt:
- U ⊕ Z ⊆ N♯ (mit der Ergänzung aus Punkt 1), also Σ δ_B ≤ d_Ω.
- Bei δ_B = 1 und R_B = 2 ist N♯_B invariant, weil a_1 und a_2 vertauschen. Der Beitrag ist null.
- Bei R_B = 1 stabilisiert ein a_μ den Raum M_B, ist also auf B konstant. Der Block liegt auf einer Geraden.

**offen** — (G1) ist in AR weder formuliert noch ausgeführt. „Hier nachvollzogen“ steht dort ohne Text.
- Aus der D_0-Formel lese ich die Gestalt t_λ ≤ (Geradenzahl)·(v + h*) zurück. Die Voraussetzungen kenne ich nicht.
- Ein numerischer Test bei d_Ω = 1 fehlt. Das Beispiel in AR §3 hat d_Ω = 23.
- „Unbedingt“ stimmt nicht: Über (7a) braucht das Ergebnis 2 ≠ 0.

Damit ist 73/15 bedingt auf (G1).

### 3. Stratum d_Ω = o(m) — trägt mit Ergänzung

**hergeleitet (Prosa)** — (7a) + 12·(4c) + 2·DIM1 gibt genau A1: 3m + 2v + 19d_Y + 19e + 6h* + 2ν ≤ 10x + 5d_Ω.

- **Charakteristik:** A1 braucht 2 ≠ 0. (4c) und DIM1 sind charakteristikfrei, (7a) nicht. In (1) stecken L4 (σ ≤ ε − ν) und der symmetrische Zeuge (δ_T = 0). „Charakteristikfrei im 2 ≠ 0-Budget“ ist daher falsch formuliert. GA führt A1 richtig als odd.
- **„Unbedingt“** gilt nur relativ zur übernommenen Zeile (1).
- **o(m) wird nicht gebraucht:** A1 ist linear in d_Ω (siehe Teil 2).

### 4. Zeile A1 und der Fall d_Ω = 0, t_λ = 0 — trägt mit Ergänzung

**hergeleitet (Prosa)** — A1 ist in AR hergeleitet, nicht angenommen. Die Zeile ist aber eine nichtnegative Kombination von Zeilen, die das odd-LP schon enthält. Deshalb gibt „A1 allein“ nur 606/125: Mit d_Ω ≤ d ≤ x/2 folgt 3m ≤ 12,5·x.

d_Ω = 0 ist eine Fallunterscheidung. Darin folgt t_λ = 0 charakteristikfrei aus (4a):
1. M_Ω = U ⊕ Z ist unter a_1, a_2 invariant.
2. b_0 ist auf Ω faserkonstant (FE), also ein Polynom in einer trennenden Form ℓ.
3. Damit ist b_0·Z ⊆ M_Ω ⊆ K″.

Die beiden Steigungen brauchen mehr als t_λ = 0, nämlich übernommene GA-Zeilen:
- **93/19 bei 2 ≠ 0:** ε ≤ d_Ω + t_λ = 0, dann L4 und die globale Paarzeile, also σ = ν = q_Y = B = 0. LPQ gibt 6n ≤ L ≤ dim S.
- **44/9 über jedem Körper:** Aus ε = 0 folgt R = η = 0 und B ≤ σ ≤ d_Ω + p ≤ q ≤ g + d. Die neue Kernabrechnung 6(n − B) ≤ L + h* + 3B + 3η − s gibt mit L ≤ dim S und DIM1/DIM3 die Zeile 27x ≥ 12m + 45(g + d + e − B) ≥ 12m.

Der Wert springt von 93/19 bei d_Ω = 0 auf 73/15 bei d_Ω = 1. Der Fall d_Ω = 0 ist also kein Hebel am Optimum, wo d_Ω = 3m/26 gilt.

### 5. Übersetzung in GA — trägt mit Ergänzung

**hergeleitet (Prosa)** — Die Zeilen in GA §1.5 und §1.6 stimmen mit AR überein: (4c), FP6a = (1), (7a), (7b), (8) mit w = t_λ − d_Y, L_verl, A1, A4 und die Subkegelzeilen. Die Subkegelzeilen habe ich nachgerechnet.

Die gemeldeten LP-Zahlen folgen von Hand aus diesen Zeilen: 243/50, 73/15, 606/125, 93/19 und 44/9. Der 63/13-Punkt verletzt A1, denn 10x + 5d_Ω = 75m/26 < 3m.

Drei Anmerkungen:
- **Vergleichsbasis:** Wer A1 oder die (G1)-Kombination zum charakteristikfreien LP legt, rechnet ein 2 ≠ 0-LP. Die Basis ist dann 606/125, nicht 63/13.
- **Herkunft:** ε ≤ d_Ω + t_λ stammt aus R8, nicht aus AR.
- **η in AR §5:** GA berichtigt zu Recht. Für 39/8 braucht man im reinen d-Profil t_λ ≤ d_Ω/4, nicht η = 1/4.

**offen** — Das LP-Programm aus PR #951 habe ich nicht gesehen. Ob es genau diese Zeilen verwendet, kann ich nicht sagen.

## Teil 2 (Skizze, wegen der Lücke in Punkt 2; hängt nur an Punkt 3)

Ergebnisart: **Herleitung**. Die Stelle, an der die Charakteristik eingeht, steht darunter.

**hergeleitet (Prosa)** — **Bei 2 ≠ 0 ist o(m) nirgends wesentlich.** Aus A1 folgt für d_Ω ≤ δ·m:

r/m ≥ 243/50 − δ/10.

Eingänge: (1) bzw. (7a) (übernommen, 2 ≠ 0), (4c) (nachgerechnet), DIM1. Mit d_Ω ≤ x/2 ergibt sich insgesamt r/m ≥ max(606/125, 243/50 − δ/10). Beide Werte treffen sich bei δ = 3/25.

- A1 schneidet das 63/13-Optimum ab, hebt aber nur auf den bekannten odd-Wert 606/125.
- Hält man d_Ω ≤ 3m/26 als Stratum fest, kommt 6303/1300 ≈ 4,8485 heraus.
- Mehr als 606/125 ohne Stratum gäbe genau eine offene Aussage: t_λ ≤ θ·d_Ω + g mit 7/12 ≤ θ < 1. Dann wäre x ≥ 6m/(13 + 12θ). Für θ = 1 ist das 606/125, für θ = 7/12 ist es 243/50.

**hergeleitet (Prosa)** — **In jeder Charakteristik gibt es eine bindende Zeile in d_Ω, aber mit dem Verlustterm δ_T.** Ersetzt man L4 durch ν + σ ≤ g + 2d und lässt δ_T stehen, liefert dieselbe Kette (LPQ, EE ≤ 2R, B + R ≤ ε + σ, Q20, ε ≤ d_Ω + t_λ ≤ 2d_Ω + g, L ≤ n + 5v, DIM1, DIM2):

(A1*) 3m + 2v + 7d_Y + 19e + 6h* + 2ν ≤ 10x + 5d_Ω + δ_T.

- A1* gilt mit Gleichheit am 63/13-Punkt (δ_T = N = 3m/26) und am 591/122-Punkt.
- Die Lücke zwischen 63/13 und 606/125 ist also genau δ_T. In Charakteristik 2 liegt der Hebel am Optimum bei δ_T, nicht bei d_Ω.
- Mit der groben Kappe δ_T ≤ 2v + B ≤ 2v + 4d_Ω + d_Y + 2g folgt 3m ≤ 12x + 5d_Ω, also r/m ≥ 97/20 − δ/12. Das liegt nur für δ < 3/65 über 63/13 und erreicht δ = 3/26 nicht.

**offen** — Eine proportionale Kappe für δ_T unterhalb von N, oder θ < 1 bei 2 ≠ 0.

**Gesamturteil:** Gedeckt ist, jeweils bedingt auf die aus Astra 3 und R8 übernommenen Zeilen, bei 2 ≠ 0 r/m ≥ max(606/125, 243/50 − δ/10) im Stratum d_Ω ≤ δ·m (Gewinn über 606/125 nur für δ < 3/25) und 93/19 bei d_Ω = 0, über jedem Körper 44/9 bei d_Ω = 0, dazu 73/15 bei d_Ω = 1 nur bedingt auf (G1); ohne Stratumannahme bleibt es bei 606/125 (2 ≠ 0) bzw. 63/13 (Charakteristik 2).
