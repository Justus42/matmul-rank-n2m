> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 17:05
> - Batch: Auftrag claude:msgbatch_015Wc3Veprac3AQetN1xAaqn, abgegeben 11.12.2026, 16:19, fertig 11.12.2026, 16:22
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 135.949 · Ausgabe 19.558 (davon Denken 15.569)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,93 US-$ (Eingabe 135.949 × 4 $/M, Ausgabe inkl. Denken 19.558 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung N0+ und Steigung 354/73

Gelesen habe ich `CLAUDE.md`, PZ, die Lesenotiz, EV §1 und §4–5, UE §1, §2.2, §5.2 und §6 sowie GA §0–1 und Anhang A. RP, GR und CC lagen nicht bei; was nur dort steht, ist unten als „übernommen“ markiert. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

## Teil 1: der neue Schritt (PZ §2.2)

**1. Disjunktheit vor c₁: trägt.** — hergeleitet (Prosa)

- **Z_H:** Für h₁, h₂ ∈ H liegt j = (−a₁h₁ − a₂h₂, h₁, h₂) in J³, weil a_i·H ⊆ J. Es gilt σ(j) = 0, also j ∈ J³₀, und Θ(j) = c₁h₁ + c₂h₂ (UE §1.1, §6.2). Damit ist Z_H = c₁H + c₂H ⊆ Z = Θ(J³₀) ⊆ Θ(J³).
- **T7:** F^r = K′ ⊕ Θ(J³) gilt in jedem skalierten Rahmen, also auch im bewegten Rahmen über K(z), ohne Voraussetzung an die Charakteristik (übernommen, UE §1.1). Daraus folgt Z ∩ K′ = 0.
- **U_S ⊆ K′:** U_S = S ∩ U mit U = K′ ∩ F^Ω, also schon nach Definition. Zusätzlich gilt S = JP₁ ⊆ K′ nach den Brent-Gruppen.
- **Folgerung:** (c₁W + c₂W) ∩ U_S ⊆ Z ∩ K′ = 0, wegen W ⊆ H. Das sind dieselben Räume W, U_S, K′ wie in EV §5.
- **Koordinatenwechsel:** Der Wechsel auf zwei gute Richtungen (EV §5.1) ändert c₁H + c₂H als Raum nicht.
- **Anmerkung:** Die kombinierte c-Injektivität braucht dieser Punkt nicht. Sie geht erst in dim = 2s ein.

**2. Disjunktheit nach c₁: trägt.** — hergeleitet (Prosa)

- c₁ ist nach Wahl der guten Richtung an jeder Stelle von Ω ungleich null (EV §5.1). Multiplikation mit c₁ ist daher ein invertierbarer Diagonaloperator auf ganz F^Ω, nicht nur injektiv auf einzelnen Summanden.
- Alle beteiligten Räume liegen in F^Ω: c_i·W, weil c_i auf Y verschwindet, und U_S nach Definition.
- Ein auf dem Gesamtraum injektiver Operator vertauscht mit Schnitten: c₁A ∩ c₁B = c₁(A ∩ B).
- Also (c₁²W + c₁c₂W) ∩ c₁U_S = c₁·((c₁W + c₂W) ∩ U_S) = 0, und dim c₁U_S = u_S.

**3. Zählung in 𝒬: trägt, kein Doppelabzug.** — hergeleitet (Prosa); (15), (16), (18) übernommen (EV) und von mir an den Vorzeichen von (14) und an den Kosten (13) nachgerechnet.

- **Inklusion:** c₁U_S ist ausdrücklich Summand von X = 𝓜 + a₁𝓜 + c₁U_S, also c₁U_S ⊆ X ⊆ 𝒬.
- **Saubere Form des Abzugs:** Wegen (15) ist 𝒬 = (𝓜 + a₁𝓜 + c₂L₂ + c₁V₃ + c₂V₃) + c₁U_S. Der Quotient 𝒬 / c₁U_S hat daher Dimension höchstens 2(D_S − a″_S) + (ζ + ν) + 2ν.
- **Einbettung:** Nach Punkt 2 bildet c₁²W + c₁c₂W injektiv in diesen Quotienten ab.
- **Warum kein Doppelabzug:** u_S steht in (1) genau einmal, als obere Schranke für den einen Summanden c₁U_S. Genau dieser Unterraum wird herausgeteilt. Die Formulierung in PZ („direkte Summe der Dimension 2s + u_S in 𝒬, dann kürzen“) ist dazu gleichwertig.
- **Linke Seite:** dim(c₁²W + c₁c₂W) = 2s ist dieselbe Größe wie in EV (19). Sie folgt aus der Injektivität von (h,k) ↦ c₁h + c₂k auf W² und aus Punkt 2.

**4. Ergebnis: trägt.** — hergeleitet (Prosa)

- Aus Punkt 3 folgt 2s ≤ 2(D_S − a″_S) + ζ + 3ν.
- Mit ζ = D_S − B − R ergibt das 2s + B + R + 2a″_S ≤ 3D_S + 3ν, also N0+.
- Es kommt weder eine Division durch 2 noch eine Symmetrisierung vor. Neu gegenüber N0 ist nur T7.
- N0+ steht damit unter denselben Eingängen wie N0: S-Wertigkeit des ersten Fehlers (L2), Rang B + R des Paars auf H, Y-Rang ≤ ν in beiden Richtungen, Liftidentität. Diese Eingänge habe ich nicht neu geprüft.

## Teil 2: die übrigen Zeilen

**5. Herkunft der beiden Zeilen.**

*`eps-nu-us` (ε − ν ≤ u_S).* — Fundstelle übernommen, Herleitung hergeleitet (Prosa)

- **Fundstellen:** GA §1.3, Tabellenzeile „σ ≤ u_S, ε − ν ≤ u_S“, Art P/alle; EV §1, Tabellenzeile „ε−ν≤u_S“. Beide verweisen auf RP §3 (16), das nicht beilag.
- **Herleitung:** Das Bild des gerichteten ersten Fehlers liegt in S (L2, bewegter Rahmen, charakteristikfrei). Seine Y-Restriktion hat Rang ν. Der Kern liegt in S ∩ F^Ω = U_S und hat Dimension ε − ν.
- **Rahmen:** derselbe wie bei N0+, mit demselben Eingang L2.
- **Definitionsbereich:** Die beigefügten Dateien legen nicht einheitlich fest, ob ε und ν auf H oder auf H_λ gemessen werden. Für das Zertifikat ist das unschädlich. ε kommt dort nur in B + R ≤ ε + σ und in ε ≤ ν + u_S vor. Beide Zeilen gelten mit ε := Rang von u₁ auf H, gleich ob ν und σ auf H oder auf H_λ gemessen sind.

*`DS-u-us-ell0` (D_S ≤ u + u_S + ℓ₀).* — hergeleitet (Prosa); die Gleichung für ℓ₀ übernommen

- **Fundstellen:** EV §5.1, Gleichung (8); GA §1.3, Tabellenzeile „u+u_S+q_Y ≤ D_S ≤ u+u_S+ℓ₀“ mit dem Prosa-Absatz darunter.
- **Herleitung:** Die Abbildung (f,w) ↦ f_Y auf 𝒟_S hat genau den Kern U_S × U. Ihr Bild liegt in M_{Y,0}, und dim M_{Y,0} = ℓ₀.
- **Charakter:** reine lineare Algebra, charakteristikfrei, in jedem Rahmen gültig, also auch im Rahmen von N0+.
- **Eingang:** ℓ₀ = g + d_Ω + q − u (Zeile `ell0`, übernommen aus RP §3) steht schon im alten 63/13-Zertifikat.

**6. Zeilen aus GA §1.5: keine.** — hergeleitet (Prosa)

- **Abgleich der Liste in PZ §2.5:** EE-2R, B+R-eps-sig und nu+sig-g-2d stehen in GA §1.2. dO-d, q-g-d, us+nu-d-q, DS-u-d-q, R-aS, qY-ell0, eps-nu-us und DS-u-us-ell0 stehen in GA §1.3. L-n-5v, eO-EE und LPQ stehen in GA §1.4. Die Gleichungen stehen in §1.1 und §1.3.
- **Variablen:** t_λ, p und a_U kommen im Zertifikat nicht vor. Die t_λ-Zeilen, FP6a/b, FPall, global-pair und p ≤ t_λ fehlen im Code von PZ ganz.
- **RET-v:** Diese Zeile steht weder in GA (Tabellen und Anhang A) noch in EV. Sie lautet δ_T + B + 2·EE ≤ n + 4v + q_Y + 4R + 2ν. Zu §1.5 gehört sie nicht, und sie kommt schon im alten 63/13-Zertifikat vor (erster Ausgabeblock von PZ). Ihre Herleitung und ihre Charakteristikfreiheit konnte ich an den beigefügten Dateien nicht prüfen. — offen

## Randbefunde

- **Stichprobe am Zertifikat:** Keine Wiederholung der Nachrechnung. Die Spalten u_S, D_S, ε, u, ℓ₀, ν und a″_S, also alle, die die drei neuen Zeilen berühren, heben sich mit den Gewichten aus PZ §2.5 auf. Bei a″_S bleibt der Rest 5. — hergeleitet (Prosa)
- **Wegfall von ε ≤ g + 2d:** Das neue Zertifikat benutzt diese Zeile nicht mehr und auch nicht das alte N0. Aus der alten Kette bleiben vor allem ν + σ ≤ g + 2d, u_S + ν ≤ d + q, D_S ≤ u + d + q, LPQ mit Q12 und RET-v. — übernommen (GA, PZ)
- **Nicht geprüft:** die S-Wertigkeit im einheitlichen Rahmen (GR §0), ν + σ ≤ g + 2d (GR §4) und LPQ. Das sind Eingänge der 63/13-Kette, keine neuen. — offen

**Gesamturteil:** Nach meiner Lesung ist 354/73 charakteristikfrei gedeckt, unter den Eingängen der bisherigen 63/13-Kette einschließlich EV (13)–(18) und RET-v; der neue Schritt und die beiden Zusatzzeilen tragen, offen bleibt allein die mir nicht vorliegende Fundstelle von RET-v.
