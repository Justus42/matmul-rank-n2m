Außerhalb der Stufen, ungeprüft, kein Status.

# Inzidenzen der Rang-eins-Terme mit den Kernräumen an HK-Verfahren

**übernommen (Quelle: eigene Rechnung)** — Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-hk-inzidenzen.md`. Skript: `erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py`. Gelesener Stand von `main`: Commit `7fcbf74fb6ab4c0c99b822ffae056471e393e8fe`.
- **Aufruf** aus der Wurzel des Repos: `python3 -I -B erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py`. Mit `--voll` kommen die Termtabellen und Auslöschungskomponenten aller Verfahren dazu.
- **Laufzeit:** 12,2 s für den Lauf im Anhang (Python 3.13). Ein Rechenblock, weit unter 30 Minuten.
- **Arithmetik:** exakt über ℚ (`fractions.Fraction`), nur Standardbibliothek. Zufällige φ, ψ für (L_u) mit Startwert 20261209, ganzzahlige Einträge in [−3, 3], drei Versuche je Kernindex.

## Auf einen Blick

**übernommen (Quelle: eigene Rechnung)** — Alle Schritte 1 bis 5 sind gelaufen, auch Schritt 4.
- An allen 24 Verfahren mit Δ_A = 0 und an 624 Rang-eins-Termen gilt **I_M = I_A ∩ I_B**. In den 16 Verfahren mit r = 5m gilt dazu I_B ⊆ I_A, also I_M = I_B, und |I_B| ∈ {1, 2}.
- Die Auslöschungen in (L_u) sind an diesen Daten **leer**: Jeder Term mit x_s ∉ im A_u oder b_s ∉ Zeilenraum B_u hat schon für sich M_{s,u} = 0.
- **Je Kernindex u tragen genau sechs Rang-eins-Terme** (n_u = 6 an allen 126 Kernindizes). (L_u) ist damit eine Zerlegung der Länge 6 des festen Tensors (P, Q) ↦ QP − tr(P) tr(Q) I₂. Die Länge 6 ist für diesen Tensor die kleinstmögliche (§4.2).
- Doppeletikett, Eigenvektor- und Diagonalform sowie π_{(i,k)} = π_{(k,i)} = Projektor auf Y_{ik} treffen an allen Verfahren mit Δ_A = 0 und b₂ = 0 ohne Ausnahme zu.
- Der HK5-Rahmen mit b₂ = 1 lässt sich aus der rationalen HK5-Datei nicht nachbauen. Ersatzweise gibt es drei rationale Varianten mit b₂ = 1. Dort ist die B-Auslöschung nicht mehr leer und umfasst genau das gemischte Termpaar.

## 1. Daten (Schritt 1)

**übernommen (Quelle: eigene Rechnung)** — Die Verfahren sind genau die aus `erkundung/claudecode-traeger-deltaA0.py`. Das Skript lädt dieses Modul und baut die Blöcke, Summen und Basiswechsel mit dessen Funktionen nach. Alle 29 erfüllen die Brent-Gleichungen exakt. Die gestörte Datei `hk45_perturbed.json` ist nicht aufgenommen.

| Klasse | Zahl | Verfahren |
|---|---|---|
| D0opt (Δ_A = 0, r = 5m) | 16 | HK5, HK6, HK7, HK8, s422e, nf5, nf7, hk45, hk3, hk5+hk3, s422e+hk3, hk5+hk5, hk5+s422e, hk7+hk3, hk5-bw, s422e-bw |
| D0sub (Δ_A = 0, r > 5m) | 8 | naiv (m = 5), strassen+4, schul-1, hk3+st, st+st, hk3+sb1, hk5+sb1, schul-8 |
| D+ (Δ_A > 0) | 5 | s422a, dual-321, hk5+dual, hk3+dual, s422a+hk3 |
| Δ_A = 0, r = 5m, b₂ = 1 (neu) | 3 | s422e-b2, HK7-b2, HK8-b2 |

**übernommen (Quelle: eigene Rechnung)** — Konventionen wie in der Begleitdatei §2 und bei Fable §5: A_t = α_t = u (3×2), B_t = β_t = v (2×m), C_t = γ_t = wᵀ (m×3).
- **Ω:** die Terme mit Rang A_t = 2.
- **Rang-eins-Terme:** A_s = x_s y_s. Ist B_s vom Rang eins, so schreibe ich B_s = u_s b_sᵀ.
- **Kopplung:** M_{s,u} = B_u C_s A_u.
- **Blockgleichungen:** B_u C_t A_u = δ_{tu} I₂ gelten an allen 24 Verfahren mit Δ_A = 0 und an den drei b₂-Varianten ohne Verletzung.

**übernommen (Quelle: eigene Rechnung)** — HK5-Rahmen mit Basiswechsel (`opus-gegenlesung-rang-zwei-spalten.md` §2.2). Dort ersetzt man c_s durch c_s + c_t für zwei Rahmenterme mit gleichem x und gleichem y, deren Summe der B Rang zwei hat. Rational lautet das:

  (x y) ⊗ B_s ⊗ C_s + (x y) ⊗ B_t ⊗ C_t = (x y) ⊗ (B_s + B_t) ⊗ C_s + (x y) ⊗ B_t ⊗ (C_t − C_s).

- **Rationale HK5-Datei:** Zwei Rang-eins-Terme mit gleichem x und gleichem y kommen nicht vor; jedes x tritt mit zwei verschiedenen y auf. Der Basiswechsel ist hier also nicht nachzubauen.
- **F₂-Datei:** Die HK5-Datei aus Opus' Rechnung (`claudecode-kern-24-f4_rahmen-hk5-F2.txt`) ist kein rationales Verfahren, wenn man ihre Einträge 0, 1 als ganze Zahlen liest: 158 von 900 Brent-Gleichungen sind verletzt. Diese Kontrolle steht nicht im Skript; ich habe sie einmal von Hand gerechnet.
- **Ersatz:** Bei HK6 und hk5+hk5 gibt es Paare mit gleichem (x, y), aber alle mit demselben B-Punkt; die Summe hat Rang eins, wie bei Opus' HK4. Bei s422e, HK7 und HK8 gibt es ein passendes Paar.
  - Die drei Varianten erfüllen die Brent-Gleichungen exakt und haben Δ_A = 0, r = 5m und Δ_B = 1. (V1) aus dem Trägerbericht trifft auf sie also nicht zu, und je zwei Eingabelinien tragen nur einen Term. Das passt zur Begleitdatei §9, nach der b₂ von der Rahmenbasis abhängt.
  - s422e-b2 hat m = 5 und ersetzt den HK5-Fall. Die Varianten mischen die Produkte (2, 13) bei s422e, (5, 14) bei HK7 und (2, 8) bei HK8.

## 2. Inzidenzen (Schritt 2)

**übernommen (Quelle: eigene Rechnung)** — Für jeden Rang-eins-Term s:
- I_A(s) = {u ∈ Ω : x_s ∈ im A_u},
- I_B(s) = {u : Zeilenraum B_s ⊆ Zeilenraum B_u},
- I_M(s) = {u : M_{s,u} ≠ 0}.

Die Tabelle gibt Einträge der Form a,b,c:Anzahl. Das heißt: so viele Terme haben |I_A| = a, |I_B| = b, |I_M| = c. Die letzte Spalte zählt die Terme mit I_M ⊆ I_A ∪ I_B.

| Verfahren | Klasse | m | ℓ | Δ_B | (|I_A|,|I_B|,|I_M|):Anzahl | I_M ⊆ I_A ∪ I_B |
|---|---|---|---|---|---|---|
| HK5 | D0opt | 5 | 5 | 0 | 1,1,1:10 2,2,2:6 3,2,2:4 | 20/20 |
| HK6 | D0opt | 6 | 6 | 0 | 2,1,1:12 4,2,2:12 | 24/24 |
| HK7 | D0opt | 7 | 7 | 0 | 1,1,1:6 2,1,1:2 2,2,2:2 3,1,1:4 3,2,2:6 4,1,1:2 4,2,2:6 | 28/28 |
| HK8 | D0opt | 8 | 8 | 0 | 1,1,1:2 2,1,1:6 3,1,1:6 3,2,2:2 4,2,2:10 5,1,1:2 5,2,2:4 | 32/32 |
| s422e | D0opt | 5 | 5 | 0 | 1,1,1:2 2,1,1:4 2,2,2:6 3,1,1:4 3,2,2:4 | 20/20 |
| nf5 | D0opt | 5 | 5 | 0 | wie HK5 | 20/20 |
| nf7 | D0opt | 7 | 7 | 0 | wie HK7 | 28/28 |
| hk45 | D0opt | 9 | 9 | 0 | 3,1,1:18 6,2,2:18 | 36/36 |
| hk3 | D0opt | 3 | 3 | 0 | 1,1,1:6 2,2,2:6 | 12/12 |
| hk5+hk3 | D0opt | 8 | 8 | 0 | 1,1,1:4 2,1,1:12 4,2,2:16 | 32/32 |
| s422e+hk3 | D0opt | 8 | 8 | 0 | 1,1,1:2 2,1,1:6 3,1,1:2 3,2,2:6 4,1,1:4 4,2,2:6 5,1,1:2 5,2,2:4 | 32/32 |
| hk5+hk5 | D0opt | 10 | 10 | 0 | 2,1,1:20 4,2,2:12 6,2,2:8 | 40/40 |
| hk5+s422e | D0opt | 10 | 10 | 0 | 1,1,1:2 2,1,1:8 2,2,2:2 4,1,1:6 4,2,2:8 5,1,1:4 5,2,2:10 | 40/40 |
| hk7+hk3 | D0opt | 10 | 10 | 0 | 1,1,1:4 2,1,1:8 3,1,1:4 3,2,2:2 4,1,1:2 4,2,2:6 5,1,1:2 5,2,2:6 6,2,2:6 | 40/40 |
| hk5-bw | D0opt | 5 | 5 | 0 | wie HK5 | 20/20 |
| s422e-bw | D0opt | 5 | 5 | 0 | wie s422e | 20/20 |
| naiv | D0sub | 5 | 0 | 0 | 0,0,0:30 | 30/30 |
| strassen+4 | D0sub | 2 | 1 | 0 | 0,1,0:4 1,1,1:6 | 10/10 |
| schul-1 | D0sub | 1 | 0 | 0 | 0,0,0:6 | 6/6 |
| hk3+st | D0sub | 5 | 4 | 0 | 1,1,1:4 2,1,0:4 2,1,1:4 2,2,2:2 3,1,1:4 3,2,2:4 | 22/22 |
| st+st | D0sub | 4 | 2 | 0 | 0,1,0:8 2,1,1:12 | 20/20 |
| hk3+sb1 | D0sub | 4 | 3 | 0 | 1,1,1:6 2,0,0:6 2,2,2:6 | 18/18 |
| hk5+sb1 | D0sub | 6 | 5 | 0 | 1,1,1:10 2,0,0:6 2,2,2:6 3,2,2:4 | 26/26 |
| schul-8 | D0sub | 8 | 0 | 0 | 0,0,0:48 | 48/48 |
| s422e-b2 | b₂ = 1 | 5 | 5 | 1 | 1,1,1:2 2,0,1:1 2,1,1:2 2,1,2:1 2,2,2:6 3,1,1:4 3,2,2:4 | 20/20 |
| HK7-b2 | b₂ = 1 | 7 | 7 | 1 | 1,1,1:6 2,1,1:2 2,2,2:2 3,1,1:4 3,2,2:6 4,0,2:1 4,1,1:2 4,2,2:4 4,2,4:1 | 28/28 |
| HK8-b2 | b₂ = 1 | 8 | 8 | 1 | 1,1,1:2 2,1,1:6 3,1,1:6 3,2,2:2 4,0,2:1 4,2,2:8 4,2,4:1 5,1,1:2 5,2,2:4 | 32/32 |

**übernommen (Quelle: eigene Rechnung)** — Zusammenhang der drei Mengen nach Klassen. Gezählt sind die Paare (s, u) nach dem Muster (u ∈ I_A, u ∈ I_B, M_{s,u} ≠ 0) mit 1 für ja.

| Klasse | Verfahren | Y-Terme | 000 | 001 | 010 | 100 | 101 | 111 | I_M = I_A ∩ I_B | I_B ⊆ I_A |
|---|---|---|---|---|---|---|---|---|---|---|
| D0opt | 16 | 444 | 2028 | 0 | 0 | 670 | 0 | 666 | 444 | 444 |
| D0sub | 8 | 180 | 152 | 0 | 16 | 64 | 0 | 90 | 180 | 164 |
| b₂ = 1 | 3 | 80 | 322 | 0 | 0 | 105 | 10 | 115 | 74 | 80 |
| D+ mit Δ_B = 0 | 3 | 44 | 142 | 0 | 6 | 42 | 0 | 66 | 44 | 38 |
| D+ mit Δ_B = 1 | 2 | 66 | 266 | 80 | 0 | 115 | 130 | 54 | 12 | 66 |

**übernommen (Quelle: eigene Rechnung)** — Einzelheiten:
- **D0opt:** Es kommen nur die Muster 000, 100 und 111 vor. Also ist M_{s,u} ≠ 0 genau dann, wenn b_s im Zeilenraum von B_u liegt, und dann liegt x_s auch in im A_u. Genau die Hälfte der Rang-eins-Terme hat |I_M| = 1, die andere |I_M| = 2: in jedem der 16 Verfahren 2m und 2m. Also ist Σ_s |I_M(s)| = 6m = 6ℓ.
- **D0sub:** Zusätzlich gibt es das Muster 010 (b_s im Zeilenraum von B_u, x_s nicht in im A_u, M = 0). Es tritt in strassen+4, hk3+st und st+st auf. I_M = I_A ∩ I_B gilt weiter an allen Termen.
- **Gestalt von M:** Wo M_{s,u} ≠ 0, hat M_{s,u} in allen 27 Verfahren mit Δ_A = 0 Rang eins und ist nicht nilpotent.
- **|I_A|:** I_A ist oft größer als I_B, bis |I_A| = 6 in hk45 und hk5+hk5. x_s liegt also auf mehr Ebenen im A_u, als Kopplungen M_{s,u} ≠ 0 bestehen. Das sind die 670 Paare mit Muster 100.

## 3. Doppeletikett und Diagonalform (Schritt 3)

**übernommen (Quelle: eigene Rechnung)** — Prüfungen:
- **Etikett:** Für Rang-eins-B_s ist i = [y_s], und k ist der benutzte Punkt y_k mit y_k u_s = 0.
- **Eigenvektor:** w_i ist Eigenvektor von M_{s,u}, wenn y_i M_{s,u} w_i = 0. Ebenso für w_k.
- **Projektor:** π_{(i,k)}(N) = Σ_{s:(i,k)} tr(C_s N) g_s mit g_s = (y_s u_s) x_s b_sᵀ, auf einer Basis von X.
- **Vergleichsraum:** Y_{ik} wird unabhängig davon als ∩_{j ∉ {i,k}} X_j berechnet, mit X_j = span{(y_j u_s) g_s : y_s ≠ y_j}.

| Klasse | Etikett gefunden, k ≠ i | w_i Eigenvektor | w_k Eigenvektor (diagonal) | π_{(i,k)} = π_{(k,i)}, idempotent, Bild = Y_{ik}, Σ P_e = Id_X, P_e P_f = 0 |
|---|---|---|---|---|
| D0opt (16) | alle 444 Terme | alle 3364 Paare (s,u) | alle 3364 | in allen 16 Verfahren, an jedem Punktpaar |
| D0sub (8) | alle 180 Terme | alle 322 Paare | alle 322 | in allen 8 Verfahren |
| b₂ = 1 (3) | alle Terme außer dem einen mit Rang-zwei-B_s | alle 552 | 527 von 552 | entfällt wegen des Rang-zwei-Terms |
| D+ (5) | 2 Terme von dual-321 ohne k | 847 von 901 | 795 von 901 (w_k allein: 849) | π_{(i,k)} = π_{(k,i)}, idempotent, Σ = Id, P_e P_f = 0 in vier Verfahren; Bild ≠ Y_{ik} an je einem Paar; dual-321 entfällt |

**übernommen (Quelle: eigene Rechnung)** — Die Paare von (V2): Die Rang-eins-Terme der D0opt-Verfahren liegen zu je zwei auf 2m Eingabelinien. In allen 16 Verfahren haben die beiden Terme einer Linie
- dasselbe x,
- die vertauschten Etiketten (i,k) und (k,i),
- dieselben Mengen I_A, I_B, I_M.
Für jedes Punktpaar e = {i, k} gilt n_{ik} = n_{ki} = dim Y_{ik}. Die Rang-eins-Basen der beiden Etiketten bestehen also termweise aus denselben g_s bis auf Skalare. Das entspricht Fables Satz „(V2) ist die Zusatzaussage, dass bei HK beide Basen übereinstimmen“ (§1) und trifft an allen 16 Verfahren zu. Die beiden Terme einer Linie unterscheiden sich in y_s und in u_s, nicht in x_s und b_s.

**übernommen (Quelle: eigene Rechnung)** — Bei b₂ = 1 bleibt w_i überall Eigenvektor. Diagonalität geht genau an den Paaren verloren, die zum gemischten Termpaar gehören:
- am Rang-zwei-Term selbst,
- am Partnerterm t (mit C_t − C_s) bei den Kernindizes u ∈ I_A(t) ∖ I_B(t), an denen M_{t,u} ≠ 0 neu entsteht: einer bei s422e-b2, je zwei bei HK7-b2 und HK8-b2.

## 4. (L_u) an echten Daten (Schritt 4)

### 4.1 Identität und Auslöschung

**übernommen (Quelle: eigene Rechnung)** — (L_u) ist an jedem Kernindex jedes Verfahrens mit Δ_A = 0 in allen Versuchen erfüllt: 3 × 126 Versuche an den 24 Verfahren, dazu 3 × 20 an den b₂-Varianten.

**übernommen (Quelle: eigene Rechnung)** — Die Auslöschungen habe ich als Tensoridentitäten nachgerechnet:
- **A:** Σ_{s ∉ I_A(u)} (ν_u x_s) · y_s ⊗ B_s ⊗ M_{s,u} = 0, mit ν_u A_u = 0. Das ist φ = η ν_u für alle η, ψ zugleich.
- **B:** Σ_{s ∉ I_B(u)} (x_s y_s) ⊗ B_s K_u ⊗ M_{s,u} = 0, mit K_u Basis von ker B_u. Das ist ψ = κ ζ mit B_u κ = 0.

Beitragende Terme sind die mit Faktor ≠ 0 und M_{s,u} ≠ 0. Ich gruppiere sie nach den Zusammenhangskomponenten des Matroids ihrer Vektoren. Eine Nullsumme mit lauter Koeffizienten eins zerfällt entlang dieser Komponenten.

| Klasse | Kernindizes | beitragende Terme, Auslöschung A | beitragende Terme, Auslöschung B |
|---|---|---|---|
| D0opt | 111 | keine, an allen 111 | keine, an allen 111 |
| D0sub | 15 | keine | keine |
| s422e-b2 | 5 | keine | an u = 14: genau die Produkte 2 und 13, eine Komponente |
| HK7-b2 | 7 | keine | an u = 19 und u = 22: genau 5 und 14 |
| HK8-b2 | 8 | keine | an u = 17 und u = 40: genau 2 und 8 |

**übernommen (Quelle: eigene Rechnung)** — Die Auslöschung ist bei b₂ = 0 also in keinem Fall eine echte Auslöschung. Jeder Term außerhalb der Kernräume verschwindet für sich, weil sein M_{s,u} null ist.
- **Bei b₂ = 1** sind es genau die beiden gemischten Terme. Sie haben dasselbe x und dasselbe y, aber verschiedene Eingabelinien und Etiketten. Es gilt M_{t,u} = −M_{s,u}.
- **Zusammengefasst** geben die beiden Terme wieder den einen ursprünglichen Term (x y) ⊗ B_s ⊗ C_s an diesem u. Die Auslöschung macht den Basiswechsel an dieser Stelle rückgängig.

### 4.2 Sechs Terme je Kernindex

**übernommen (Quelle: eigene Rechnung)** — Die Zahl n_u der Rang-eins-Terme mit M_{s,u} ≠ 0 ist an allen 126 Kernindizes der 24 Verfahren mit Δ_A = 0 gleich 6. Bei den b₂-Varianten ist n_u = 6 an 15 Indizes und 7 an den 5 Indizes mit Auslöschung B.

**hergeleitet (Prosa)** — Wo M_{s,u} = 0 für alle u ∉ I_A(s) ∩ I_B(s) gilt (an allen Daten mit b₂ = 0 der Fall), wird (L_u) eine Zerlegung eines festen Tensors.
- **A-Seite:** Für u ∈ I_A(s) ist x_s = A_u z_s mit eindeutigem z_s, also y_s φ x_s = y_s P z_s.
- **B-Seite:** Für u ∈ I_B(s) ist b_sᵀ = v_sᵀ B_u mit eindeutigem v_s, also tr(ψ B_s) = v_sᵀ Q u_s.
- **Surjektivität:** P = φA_u und Q = B_uψ durchlaufen ganz K^{2×2}, weil A_u und B_u Rang zwei haben.
- **Folgerung:** (L_u) sagt dann Σ_{s : M_{s,u} ≠ 0} (y_s P z_s)(v_sᵀ Q u_s) M_{s,u} = QP − tr(P) tr(Q) I₂ für alle P, Q. Das ist eine Zerlegung des Tensors T = ⟨2,2,2⟩ − tr ⊗ tr ⊗ I₂ in n_u Rang-eins-Tensoren.
- **Untere Schranke:** Mit R(⟨2,2,2⟩) = 7 folgt R(T) ≥ 6, also n_u ≥ 6.
- **An den Daten:** n_u = 6. Jede lokale Identität ist dort eine kürzeste Zerlegung von T.

**übernommen (Quelle: Winograd 1971, „On multiplication of 2×2 matrices“, Linear Algebra Appl. 4)** — R(⟨2,2,2⟩) = 7 über jedem Körper. Nicht nachgeprüft.

## 5. Gegenproben mit Δ_A > 0 (Schritt 5)

**übernommen (Quelle: eigene Rechnung)** — Die fünf D+-Verfahren:

| Verfahren | Δ_A, Δ_B | Blockgleichungen verletzt | I_M = I_A ∩ I_B | I_M ⊆ I_A ∪ I_B | n_u | (L_u) erfüllt / verletzt | Summe A = 0 / Summe B = 0 |
|---|---|---|---|---|---|---|---|
| s422a | 1, 1 | 24 von 64 | 0/27 | 10/27 | 9:3 10:1 20:2 23:2 | 12 / 12 | 4 von 8 / 4 von 8 |
| dual-321 | 2, 0 | 2 von 4 | 4/4 | 4/4 | 3:2 | 0 / 6 | 2 von 2 / 2 von 2 |
| hk5+dual | 2, 0 | 2 von 49 | 24/24 | 24/24 | 3:2 6:5 | 16 / 5 | 7 von 7 / 7 von 7 |
| hk3+dual | 2, 0 | 2 von 25 | 16/16 | 16/16 | 3:2 6:3 | 11 / 4 | 5 von 5 / 5 von 5 |
| s422a+hk3 | 1, 1 | 24 von 121 | 12/39 | 22/39 | 6:3 9:3 10:1 20:2 23:2 | 21 / 12 | 7 von 11 / 7 von 11 |

**übernommen (Quelle: eigene Rechnung)** — Einzelheiten:
- **s422a:** Hier treten die Muster 001 und 101 auf (M ≠ 0 trotz b_s ∉ Zeilenraum B_u). Auch rang-zwei- und nilpotente M_{s,u} kommen vor. An den Kernindizes mit gestörten Blockgleichungen ist n_u > 6, die Auslöschungen haben bis zu 23 beitragende Terme, und ihre Summen sind nicht null.
- **Die drei dual-Verfahren:** Sie behalten I_M = I_A ∩ I_B. An den beiden Kernindizes des dual-Blocks ist n_u = 3 < 6 und je eine Blockgleichung verletzt; nur dort ist (L_u) verletzt. Einzelne Zufallsversuche erfüllen (L_u) dort zufällig; eine Nachrechnung mit zehn Versuchen je Index (nicht im Skript) zeigt Verletzungen nur an diesen Indizes.
- **Projektortest:** Wo er läuft, ist π_{(i,k)} = π_{(k,i)} idempotent. An einem Paar ist aber n_{ik} ≠ n_{ki} und Bild π ≠ Y_{ik}.
- **Schranke n_u ≥ 6:** Sie setzt die Blockgleichungen voraus und gilt in D+ nicht.

## 6. Beobachtete Muster

**übernommen (Quelle: eigene Rechnung)** —
1. **Inzidenz:** Bei Δ_A = 0 ist I_M(s) = I_A(s) ∩ I_B(s) für jeden Rang-eins-Term (624 von 624). Bei r = 5m sogar I_M = I_B ⊆ I_A mit |I_B| ∈ {1, 2}, je zur Hälfte.
2. **Auslöschung termweise:** Bei b₂ = 0 hat (L_u) keine Auslöschung. Jeder Term außerhalb der Kernräume beider Seiten hat M_{s,u} = 0. Bei b₂ = 1 löschen sich genau die beiden gemischten Terme an ein oder zwei Kernindizes aus.
3. **Sechs je Kernindex:** n_u = 6 an allen 126 Kernindizes mit Δ_A = 0. (L_u) ist dort eine kürzeste Zerlegung von ⟨2,2,2⟩ − tr ⊗ tr ⊗ I₂, und Σ_s |I_M(s)| = 6ℓ.
4. **Doppeletikett:** Bei Δ_A = 0, b₂ = 0 hat jeder Term ein Etikett (i, k) mit k ≠ i. Alle M_{s,u} sind in (w_i, w_k) diagonal vom Rang ≤ 1, und π_{(i,k)} = π_{(k,i)} ist der Projektor auf Y_{ik}. Die (V2)-Paare sind genau die Paare (i,k), (k,i) mit gleichem g_s.
5. **Gegenproben:** Bei Δ_A > 0 bricht alles dort, wo die Blockgleichungen verletzt sind: n_u ∈ {3, 9, 10, 20, 23}, (L_u) und die Auslöschungen gelten dort nicht, und in s422a gilt I_M ⊆ I_A ∪ I_B nur für 10 von 27 Termen.

## 7. Einordnung und Grenzen

**hergeleitet (Prosa)** — Rechnung unter zwei Annahmen, beide nur an den Daten beobachtet. Sie zeigt, wie die Muster 1 und 3 zu einer Zählung werden könnten.
- **(I)** M_{s,u} = 0 für u ∉ I_A(s) ∩ I_B(s).
- **(II)** |I_M(s)| ≤ 2.

Unter (I) gilt n_u ≥ 6 für jedes u (§4.2), also Σ_s |I_M(s)| ≥ 6ℓ. Bei Δ_A = 0 gibt es r − ℓ = 6m − 2ℓ Rang-eins-Terme.
- **Mit (II):** 6ℓ ≤ 2(6m − 2ℓ), also ℓ ≤ 6m/5. Das ist schwächer als K₀.
- **Für K₀:** K₀ (ℓ ≤ m) folgt unter (I) genau dann aus dieser Zählung, wenn der Mittelwert von |I_M| höchstens 3/2 ist: 6ℓ ≤ (3/2)(6m − 2ℓ) ⇔ ℓ ≤ m.
- **HK:** Die HK-Verfahren erreichen den Mittelwert 3/2 genau, mit 2m Termen der Inzidenz 1 und 2m der Inzidenz 2.

Diese Zählung ist im Kern die Substitutionsmethode, die Fable §5 als bloßes Zählen einordnet. Neu wäre nur ein Grund für (I) und für den Mittelwert 3/2.

**offen** — Folgende Fragen bleiben:
- **(I):** Ob (I) aus den Blockgleichungen und der Rahmenbedingung folgt, habe ich nicht untersucht. Bei b₂ = 1 gilt (I) nicht termweise, aber nach Zusammenfassen des gemischten Paares wieder. Das spricht für eine Fassung auf Ebene der Unterraumrahmen statt der Termbasis.
- **Mittelwert 3/2:** Warum er bei HK genau erreicht wird, ist offen. Ebenso, ob ein exakter Kern mit ℓ > m (etwa der Kern 24) überhaupt Rahmen zulässt, für die (I) gilt.
- **Kern 24:** Für ihn liegt kein Rahmen vor; die Rechnung konnte dort nicht laufen.

**offen** — Grenzen der Daten:
- **Unabhängigkeit:** Von den 24 Verfahren mit Δ_A = 0 sind 13 gebaut (Blöcke, direkte Summen, Basiswechsel), und nf5, nf7, hk5-bw, s422e-bw sind basisäquivalent zu HK5, HK7 und s422e. Unabhängige D0opt-Quellen sind im Wesentlichen HK5 bis HK8 und s422e.
- **Rahmenpunkte:** Alle Rahmen benutzen zwei bis vier Punkte von P¹(ℚ); die D0opt-Verfahren drei oder vier.
- **HK5 mit b₂ = 1:** Der HK5-Rahmen mit b₂ = 1 selbst ist rational nicht nachgebaut, nur Ersatz an s422e, HK7 und HK8.
- **Zufall:** (L_u) ist mit Zufallswerten getestet. Die Auslöschungen sind dagegen exakt als Tensoridentitäten nachgerechnet.

## Lesebasis

**übernommen (Quelle: eigene Rechnung)** — Gelesen:
- `CLAUDE.md` und der Auftrag.
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` ganz.
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` ganz.
- `erkundung/steigung-fuenf/chatgpt-zweitmeinung-steigung.md` ganz.
- Aus `erkundung/claudecode-traeger-deltaA0.md` die Abschnitte bis §3 und die Übersicht der Rohausgabe.
- `erkundung/claudecode-traeger-deltaA0.py` ganz.
- Aus `erkundung/steigung-fuenf/opus-gegenlesung-rang-zwei-spalten.md` §2.1, §2.2 und Anhang A bis zur Funktion `step_mixed`.
- Von `claudecode-kern-24-f4_rahmen-hk5-F2.txt` nur Kopf und Terme.
- Unter `versuche/` die Dateinamen. Keine passt zu Inzidenzen an (L_u). Einen gescheiterten Ansatz lege ich nicht ab, weil der Auftrag nur Daten verlangt.

Aus dem Projektgedächtnis wurde nichts eingeblendet. Keine Subagenten, keine Fremdmodelle.

## Anhang: Rohausgabe

`python3 -I -B erkundung/steigung-fuenf/claudecode-hk-inzidenzen.py`, vollständig. Produktnummern zählen ab 1, Punkte sind primitive ganzzahlige Vertreter.

```
# 3x2x5-r25-hk71: kein Paar von Rahmentermen mit gleichem x, gleichem y und Rang zwei der Summe der B
# 3x2x6-r30-hk71: kein Paar von Rahmentermen mit gleichem x, gleichem y und Rang zwei der Summe der B
# hk5+hk5: kein Paar von Rahmentermen mit gleichem x, gleichem y und Rang zwei der Summe der B

=== 3x2x5-r25-hk71  Klasse D0opt  m=5 r=25  l=|Omega|=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:10  2,2,2:6  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 20): I_M<=I_A|I_B:20  I_M<=I_A:20  I_M<=I_B:20  I_M<=I_A&I_B:20  I_A&I_B<=I_M:20  I_M=I_A|I_B:16  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:20  I_B<=I_A:20
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:70  1:30
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:5
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:66  100:4  111:30
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):3  (0,1)|(1,0):4  (1,-1)|(0,1):3  (1,-1)|(1,0):3  (1,0)|(0,1):4  (1,0)|(1,-1):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:10  Etiketten (i,k),(k,i):10  gleiche I_A,I_B,I_M:10  gleiches x:10
    Paare (s,u): 100; w_i Eigenvektor: 100; w_k Eigenvektor: 100; diagonal in (w_i,w_k): 100
    dim X = 10; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(0,1)(1,0): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(1,-1)(1,0): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 15, verletzt 0
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
      u=11: 0 Terme, Komponenten []
      u=16: 0 Terme, Komponenten []
      u=17: 0 Terme, Komponenten []
      u=22: 0 Terme, Komponenten []
      u=25: 0 Terme, Komponenten []
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
      u=11: 0 Terme, Komponenten []
      u=16: 0 Terme, Komponenten []
      u=17: 0 Terme, Komponenten []
      u=22: 0 Terme, Komponenten []
      u=25: 0 Terme, Komponenten []
  Termtabelle: s | x | y | u_s | b_s | Etikett | I_A | I_B | I_M  (Produktnummern ab 1)
      1 | (1,0,0) | (0,1) | (1,1) | (1,0,0,0,0) | (0,1)(1,-1) | [11, 25] | [11, 25] | [11, 25]
      2 | (1,0,0) | (1,-1) | (1,0) | (1,0,0,0,0) | (1,-1)(0,1) | [11, 25] | [11, 25] | [11, 25]
      3 | (0,1,0) | (1,-1) | (0,1) | (0,1,0,0,0) | (1,-1)(1,0) | [11, 16] | [11, 16] | [11, 16]
      4 | (0,1,0) | (1,0) | (1,1) | (0,1,0,0,0) | (1,0)(1,-1) | [11, 16] | [11, 16] | [11, 16]
      5 | (0,0,1) | (0,1) | (1,1) | (0,0,1,0,0) | (0,1)(1,-1) | [16, 17] | [16, 17] | [16, 17]
      6 | (0,0,1) | (1,-1) | (1,0) | (0,0,1,0,0) | (1,-1)(0,1) | [16, 17] | [16, 17] | [16, 17]
      7 | (1,1,0) | (1,-1) | (0,1) | (0,0,0,1,0) | (1,-1)(1,0) | [11, 17, 22] | [17, 22] | [17, 22]
      8 | (1,1,0) | (1,0) | (1,1) | (0,0,0,1,0) | (1,0)(1,-1) | [11, 17, 22] | [17, 22] | [17, 22]
      9 | (0,1,1) | (0,1) | (0,1) | (0,0,0,0,1) | (0,1)(1,0) | [16, 22, 25] | [22, 25] | [22, 25]
     10 | (0,1,1) | (1,0) | (1,0) | (0,0,0,0,1) | (1,0)(0,1) | [16, 22, 25] | [22, 25] | [22, 25]
     12 | (1,-1,0) | (0,1) | (0,1) | (1,1,0,0,0) | (0,1)(1,0) | [11] | [11] | [11]
     13 | (1,-1,0) | (1,0) | (1,0) | (1,1,0,0,0) | (1,0)(0,1) | [11] | [11] | [11]
     14 | (0,1,-1) | (0,1) | (0,1) | (0,1,-1,0,0) | (0,1)(1,0) | [16] | [16] | [16]
     15 | (0,1,-1) | (1,0) | (1,0) | (0,1,-1,0,0) | (1,0)(0,1) | [16] | [16] | [16]
     18 | (1,1,-1) | (0,1) | (0,1) | (0,0,1,1,0) | (0,1)(1,0) | [17] | [17] | [17]
     19 | (1,1,-1) | (1,0) | (1,0) | (0,0,1,1,0) | (1,0)(0,1) | [17] | [17] | [17]
     20 | (1,0,-1) | (0,1) | (1,1) | (0,0,0,1,-1) | (0,1)(1,-1) | [22] | [22] | [22]
     21 | (1,0,-1) | (1,-1) | (1,0) | (0,0,0,1,-1) | (1,-1)(0,1) | [22] | [22] | [22]
     23 | (1,-1,-1) | (1,-1) | (0,1) | (1,0,0,0,-1) | (1,-1)(1,0) | [25] | [25] | [25]
     24 | (1,-1,-1) | (1,0) | (1,1) | (1,0,0,0,-1) | (1,0)(1,-1) | [25] | [25] | [25]

=== 3x2x6-r30-hk71  Klasse D0opt  m=6 r=30  l=|Omega|=6 |Y|=24  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1296
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 36
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  2,1,1:12  4,2,2:12
    Beziehungen (Zahl der Terme mit Eigenschaft, von 24): I_M<=I_A|I_B:24  I_M<=I_A:24  I_M<=I_B:24  I_M<=I_A&I_B:24  I_A&I_B<=I_M:24  I_M=I_A|I_B:0  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:24  I_B<=I_A:24
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:108  1:36
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:6
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:72  100:36  111:36
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):4  (0,1)|(1,0):4  (1,-1)|(0,1):4  (1,-1)|(1,0):4  (1,0)|(0,1):4  (1,0)|(1,-1):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:12  Etiketten (i,k),(k,i):12  gleiche I_A,I_B,I_M:12  gleiches x:12
    Paare (s,u): 144; w_i Eigenvektor: 144; w_k Eigenvektor: 144; diagonal in (w_i,w_k): 144
    dim X = 12; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(0,1)(1,0): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(1,-1)(1,0): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 18, verletzt 0
    Ausloeschung A: Summe = 0 bei 6 von 6 Kernindizes; Zahl der beitragenden Terme je u: 0:6
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 6 von 6 Kernindizes; Zahl der beitragenden Terme je u: 0:6
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== 3x2x7-r35-hk71  Klasse D0opt  m=7 r=35  l=|Omega|=7 |Y|=28  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1764
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 49
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:6  2,1,1:2  2,2,2:2  3,1,1:4  3,2,2:6  4,1,1:2  4,2,2:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 28): I_M<=I_A|I_B:28  I_M<=I_A:28  I_M<=I_B:28  I_M<=I_A&I_B:28  I_A&I_B<=I_M:28  I_M=I_A|I_B:8  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:28  I_B<=I_A:28
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:154  1:42
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:7
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:120  100:34  111:42
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):4  (0,1)|(1,0):6  (1,-1)|(0,1):4  (1,-1)|(1,0):4  (1,0)|(0,1):6  (1,0)|(1,-1):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:14  Etiketten (i,k),(k,i):14  gleiche I_A,I_B,I_M:14  gleiches x:14
    Paare (s,u): 196; w_i Eigenvektor: 196; w_k Eigenvektor: 196; diagonal in (w_i,w_k): 196
    dim X = 14; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(0,1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(1,-1)(1,0): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 21, verletzt 0
    Ausloeschung A: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:7
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:7
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== 3x2x8-r40-hk71  Klasse D0opt  m=8 r=40  l=|Omega|=8 |Y|=32  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 64
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,1,1:6  3,1,1:6  3,2,2:2  4,2,2:10  5,1,1:2  5,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 32): I_M<=I_A|I_B:32  I_M<=I_A:32  I_M<=I_B:32  I_M<=I_A&I_B:32  I_A&I_B<=I_M:32  I_M=I_A|I_B:2  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:32  I_B<=I_A:32
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:208  1:48
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:8
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:148  100:60  111:48
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):4  (0,1)|(1,0):8  (1,-1)|(0,1):4  (1,-1)|(1,0):4  (1,0)|(0,1):8  (1,0)|(1,-1):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:16  Etiketten (i,k),(k,i):16  gleiche I_A,I_B,I_M:16  gleiches x:16
    Paare (s,u): 256; w_i Eigenvektor: 256; w_k Eigenvektor: 256; diagonal in (w_i,w_k): 256
    dim X = 16; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(0,1)(1,0): n_ik=8 n_ki=8 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=8 dim Y_ik=8 Bild=Y_ik:True dim<g_s:(i,k)>=8 dim<g_s:(k,i)>=8
    e=(1,-1)(1,0): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 24, verletzt 0
    Ausloeschung A: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:8
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:8
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== 3x2x5-r25-s422e  Klasse D0opt  m=5 r=25  l=|Omega|=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
    benutzte y-Punkte: (0,1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,1,1:4  2,2,2:6  3,1,1:4  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 20): I_M<=I_A|I_B:20  I_M<=I_A:20  I_M<=I_B:20  I_M<=I_A&I_B:20  I_A&I_B<=I_M:20  I_M=I_A|I_B:8  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:20  I_B<=I_A:20
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:70  1:30
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:5
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:54  100:16  111:30
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):4  (0,1)|(1,1):3  (1,0)|(0,1):4  (1,0)|(1,1):3  (1,1)|(0,1):3  (1,1)|(1,0):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:10  Etiketten (i,k),(k,i):10  gleiche I_A,I_B,I_M:10  gleiches x:10
    Paare (s,u): 100; w_i Eigenvektor: 100; w_k Eigenvektor: 100; diagonal in (w_i,w_k): 100
    dim X = 10; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,0): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(0,1)(1,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(1,0)(1,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 15, verletzt 0
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== 3x2x7-r35-s422a  Klasse D+  m=7 r=35  l=|Omega|=8 |Y|=27  Delta_A=1 Delta_B=1  Brent verletzt 0 von 1764
    benutzte y-Punkte: (0,1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 24 von 64
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  0,0,2:1  4,0,2:3  4,0,3:2  4,0,4:3  4,0,5:2  4,0,7:1  4,0,8:1  4,1,3:2  4,1,5:5  4,1,6:3  4,2,3:1  4,2,6:2  4,2,8:1
    Beziehungen (Zahl der Terme mit Eigenschaft, von 27): I_M<=I_A|I_B:10  I_M<=I_A:10  I_M<=I_B:0  I_M<=I_A&I_B:0  I_A&I_B<=I_M:27  I_M=I_A|I_B:3  I_A&I_B=0:13  I_M=I_AxorI_B:3  I_M=I_A&I_B:0  I_B<=I_A:27
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:93  1:103  1n:4  2:16
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 9:3  10:1  20:2  23:2
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:72  001:40  100:21  101:65  111:18
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):6  (0,1)|(1,1):4  (1,0)|(0,1):5  (1,0)|(1,1):4  (1,1)|(0,1):4  (1,1)|(1,0):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung1:14  Belegung2:5  Belegung3:1  Etiketten (i,k),(k,i):5  gleiche I_A,I_B,I_M:4  gleiches x:5
    Paare (s,u): 216; w_i Eigenvektor: 192; w_k Eigenvektor: 192; diagonal in (w_i,w_k): 168
    dim X = 13; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,0): n_ik=6 n_ki=5 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=5 dim Y_ik=6 Bild=Y_ik:False dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=5
    e=(0,1)(1,1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(1,0)(1,1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 12, verletzt 12
    Ausloeschung A: Summe = 0 bei 4 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:4  9:2  11:2
      Komponentengroessen: 1:36  2:2
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): (1, 1, False, 1, 1, 1):16  (1, 1, True, 1, 1, 1):20  (2, 1, False, 1, 1, 2):2
    Ausloeschung B: Summe = 0 bei 4 von 8 Kernindizes; Zahl der beitragenden Terme je u: 5:1  6:2  7:1  18:2  22:1  23:1
      Komponentengroessen: 1:81  2:9  3:2
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): (1, 1, False, 1, 1, 1):38  (1, 1, True, 1, 1, 1):43  (2, 2, False, 1, 1, 1):6  (2, 2, True, 1, 1, 1):3  (3, 3, False, 1, 1, 1):2

=== 3x2x5-r25-nf-hk71  Klasse D0opt  m=5 r=25  l=|Omega|=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
    benutzte y-Punkte: (7,-11) (14,59) (28,37)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:10  2,2,2:6  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 20): I_M<=I_A|I_B:20  I_M<=I_A:20  I_M<=I_B:20  I_M<=I_A&I_B:20  I_A&I_B<=I_M:20  I_M=I_A|I_B:16  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:20  I_B<=I_A:20
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:70  1:30
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:5
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:66  100:4  111:30
  Schritt 3: Etiketten (i,k): Anzahl  (14,59)|(28,37):3  (14,59)|(7,-11):3  (28,37)|(14,59):3  (28,37)|(7,-11):4  (7,-11)|(14,59):3  (7,-11)|(28,37):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:10  Etiketten (i,k),(k,i):10  gleiche I_A,I_B,I_M:10  gleiches x:10
    Paare (s,u): 100; w_i Eigenvektor: 100; w_k Eigenvektor: 100; diagonal in (w_i,w_k): 100
    dim X = 10; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(7,-11)(14,59): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(7,-11)(28,37): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(14,59)(28,37): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 15, verletzt 0
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== 3x2x7-r35-nf-hk71  Klasse D0opt  m=7 r=35  l=|Omega|=7 |Y|=28  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1764
    benutzte y-Punkte: (7,-11) (14,59) (28,37)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 49
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:6  2,1,1:2  2,2,2:2  3,1,1:4  3,2,2:6  4,1,1:2  4,2,2:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 28): I_M<=I_A|I_B:28  I_M<=I_A:28  I_M<=I_B:28  I_M<=I_A&I_B:28  I_A&I_B<=I_M:28  I_M=I_A|I_B:8  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:28  I_B<=I_A:28
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:154  1:42
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:7
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:120  100:34  111:42
  Schritt 3: Etiketten (i,k): Anzahl  (14,59)|(28,37):4  (14,59)|(7,-11):4  (28,37)|(14,59):4  (28,37)|(7,-11):6  (7,-11)|(14,59):4  (7,-11)|(28,37):6   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:14  Etiketten (i,k),(k,i):14  gleiche I_A,I_B,I_M:14  gleiches x:14
    Paare (s,u): 196; w_i Eigenvektor: 196; w_k Eigenvektor: 196; diagonal in (w_i,w_k): 196
    dim X = 14; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(7,-11)(14,59): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(7,-11)(28,37): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(14,59)(28,37): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 21, verletzt 0
    Ausloeschung A: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:7
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:7
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk45  Klasse D0opt  m=9 r=45  l=|Omega|=9 |Y|=36  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2916
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 81
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  3,1,1:18  6,2,2:18
    Beziehungen (Zahl der Terme mit Eigenschaft, von 36): I_M<=I_A|I_B:36  I_M<=I_A:36  I_M<=I_B:36  I_M<=I_A&I_B:36  I_A&I_B<=I_M:36  I_M=I_A|I_B:0  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:36  I_B<=I_A:36
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:270  1:54
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:9
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:162  100:108  111:54
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):6  (0,1)|(1,0):6  (1,-1)|(0,1):6  (1,-1)|(1,0):6  (1,0)|(0,1):6  (1,0)|(1,-1):6   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:18  Etiketten (i,k),(k,i):18  gleiche I_A,I_B,I_M:18  gleiches x:18
    Paare (s,u): 324; w_i Eigenvektor: 324; w_k Eigenvektor: 324; diagonal in (w_i,w_k): 324
    dim X = 18; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(0,1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(1,-1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 27, verletzt 0
    Ausloeschung A: Summe = 0 bei 9 von 9 Kernindizes; Zahl der beitragenden Terme je u: 0:9
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 9 von 9 Kernindizes; Zahl der beitragenden Terme je u: 0:9
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== 3x2x5-r30-naiv  Klasse D0sub  m=5 r=30  l=|Omega|=0 |Y|=30  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
    benutzte y-Punkte: (0,1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 0
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  0,0,0:30
    Beziehungen (Zahl der Terme mit Eigenschaft, von 30): I_M<=I_A|I_B:30  I_M<=I_A:30  I_M<=I_B:30  I_M<=I_A&I_B:30  I_A&I_B<=I_M:30  I_M=I_A|I_B:30  I_A&I_B=0:30  I_M=I_AxorI_B:30  I_M=I_A&I_B:30  I_B<=I_A:30
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):15  (1,0)|(0,1):15   k=i: 0
    Eingabelinien der Y-Terme: Belegung6:5
    Paare (s,u): 0; w_i Eigenvektor: 0; w_k Eigenvektor: 0; diagonal in (w_i,w_k): 0
    dim X = 15; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,0): n_ik=15 n_ki=15 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=15 dim Y_ik=15 Bild=Y_ik:True dim<g_s:(i,k)>=15 dim<g_s:(k,i)>=15
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 0, verletzt 0
    Ausloeschung A: Summe = 0 bei 0 von 0 Kernindizes; Zahl der beitragenden Terme je u: 
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 0 von 0 Kernindizes; Zahl der beitragenden Terme je u: 
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk3  Klasse D0opt  m=3 r=15  l=|Omega|=3 |Y|=12  Delta_A=0 Delta_B=0  Brent verletzt 0 von 324
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 9
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:6  2,2,2:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 12): I_M<=I_A|I_B:12  I_M<=I_A:12  I_M<=I_B:12  I_M<=I_A&I_B:12  I_A&I_B<=I_M:12  I_M=I_A|I_B:12  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:12  I_B<=I_A:12
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:18  1:18
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:3
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:18  111:18
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):2  (0,1)|(1,0):2  (1,-1)|(0,1):2  (1,-1)|(1,0):2  (1,0)|(0,1):2  (1,0)|(1,-1):2   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:6  Etiketten (i,k),(k,i):6  gleiche I_A,I_B,I_M:6  gleiches x:6
    Paare (s,u): 36; w_i Eigenvektor: 36; w_k Eigenvektor: 36; diagonal in (w_i,w_k): 36
    dim X = 6; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(0,1)(1,0): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(1,-1)(1,0): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 9, verletzt 0
    Ausloeschung A: Summe = 0 bei 3 von 3 Kernindizes; Zahl der beitragenden Terme je u: 0:3
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 3 von 3 Kernindizes; Zahl der beitragenden Terme je u: 0:3
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== strassen+4  Klasse D0sub  m=2 r=11  l=|Omega|=1 |Y|=10  Delta_A=0 Delta_B=0  Brent verletzt 0 von 144
    benutzte y-Punkte: (0,1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 1
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  0,1,0:4  1,1,1:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 10): I_M<=I_A|I_B:10  I_M<=I_A:10  I_M<=I_B:10  I_M<=I_A&I_B:10  I_A&I_B<=I_M:10  I_M=I_A|I_B:6  I_A&I_B=0:4  I_M=I_AxorI_B:0  I_M=I_A&I_B:10  I_B<=I_A:6
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:4  1:6
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:1
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 010:4  111:6
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):3  (0,1)|(1,1):1  (1,0)|(0,1):3  (1,0)|(1,1):1  (1,1)|(0,1):1  (1,1)|(1,0):1   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:1  Belegung4:2  Etiketten (i,k),(k,i):1  gleiche I_A,I_B,I_M:1  gleiches x:1
    Paare (s,u): 10; w_i Eigenvektor: 10; w_k Eigenvektor: 10; diagonal in (w_i,w_k): 10
    dim X = 5; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,0): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(0,1)(1,1): n_ik=1 n_ki=1 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=1 dim Y_ik=1 Bild=Y_ik:True dim<g_s:(i,k)>=1 dim<g_s:(k,i)>=1
    e=(1,0)(1,1): n_ik=1 n_ki=1 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=1 dim Y_ik=1 Bild=Y_ik:True dim<g_s:(i,k)>=1 dim<g_s:(k,i)>=1
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 3, verletzt 0
    Ausloeschung A: Summe = 0 bei 1 von 1 Kernindizes; Zahl der beitragenden Terme je u: 0:1
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 1 von 1 Kernindizes; Zahl der beitragenden Terme je u: 0:1
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== schul-1  Klasse D0sub  m=1 r=6  l=|Omega|=0 |Y|=6  Delta_A=0 Delta_B=0  Brent verletzt 0 von 36
    benutzte y-Punkte: (0,1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 0
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  0,0,0:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 6): I_M<=I_A|I_B:6  I_M<=I_A:6  I_M<=I_B:6  I_M<=I_A&I_B:6  I_A&I_B<=I_M:6  I_M=I_A|I_B:6  I_A&I_B=0:6  I_M=I_AxorI_B:6  I_M=I_A&I_B:6  I_B<=I_A:6
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):3  (1,0)|(0,1):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung6:1
    Paare (s,u): 0; w_i Eigenvektor: 0; w_k Eigenvektor: 0; diagonal in (w_i,w_k): 0
    dim X = 3; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,0): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 0, verletzt 0
    Ausloeschung A: Summe = 0 bei 0 von 0 Kernindizes; Zahl der beitragenden Terme je u: 
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 0 von 0 Kernindizes; Zahl der beitragenden Terme je u: 
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== dual-321  Klasse D+  m=1 r=6  l=|Omega|=2 |Y|=4  Delta_A=2 Delta_B=0  Brent verletzt 0 von 36
    benutzte y-Punkte: (0,1) (1,-1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 2 von 4
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,2,1:2  2,2,2:2
    Beziehungen (Zahl der Terme mit Eigenschaft, von 4): I_M<=I_A|I_B:4  I_M<=I_A:4  I_M<=I_B:4  I_M<=I_A&I_B:4  I_A&I_B<=I_M:4  I_M=I_A|I_B:2  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:4  I_B<=I_A:2
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:2  1:4  1n:2
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 3:2
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 010:2  111:6
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):1  (0,1)|-:2  (1,-1)|(0,1):1   k=i: 0
    Eingabelinien der Y-Terme: Belegung4:1
    Paare (s,u): 8; w_i Eigenvektor: 6; w_k Eigenvektor: 4; diagonal in (w_i,w_k): 2
    Projektortest: entfaellt (Term ohne Punktpaar-Etikett)
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 0, verletzt 6
    Ausloeschung A: Summe = 0 bei 2 von 2 Kernindizes; Zahl der beitragenden Terme je u: 0:2
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 2 von 2 Kernindizes; Zahl der beitragenden Terme je u: 0:2
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk3+st  Klasse D0sub  m=5 r=26  l=|Omega|=4 |Y|=22  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
    benutzte y-Punkte: (0,1) (1,-1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 16
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:4  2,1,0:4  2,1,1:4  2,2,2:2  3,1,1:4  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 22): I_M<=I_A|I_B:22  I_M<=I_A:22  I_M<=I_B:22  I_M<=I_A&I_B:22  I_A&I_B<=I_M:22  I_M=I_A|I_B:6  I_A&I_B=0:4  I_M=I_AxorI_B:0  I_M=I_A&I_B:22  I_B<=I_A:18
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:64  1:24
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:4
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:36  010:4  100:24  111:24
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):2  (0,1)|(1,0):5  (0,1)|(1,1):1  (1,-1)|(0,1):2  (1,-1)|(1,0):2  (1,0)|(0,1):5  (1,0)|(1,-1):2  (1,0)|(1,1):1  (1,1)|(0,1):1  (1,1)|(1,0):1   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:7  Belegung4:2  Etiketten (i,k),(k,i):7  gleiche I_A,I_B,I_M:7  gleiches x:7
    Paare (s,u): 88; w_i Eigenvektor: 88; w_k Eigenvektor: 88; diagonal in (w_i,w_k): 88
    dim X = 11; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(0,1)(1,0): n_ik=5 n_ki=5 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=5 dim Y_ik=5 Bild=Y_ik:True dim<g_s:(i,k)>=5 dim<g_s:(k,i)>=5
    e=(0,1)(1,1): n_ik=1 n_ki=1 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=1 dim Y_ik=1 Bild=Y_ik:True dim<g_s:(i,k)>=1 dim<g_s:(k,i)>=1
    e=(1,-1)(1,0): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(1,-1)(1,1): n_ik=0 n_ki=0 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=0 dim Y_ik=0 Bild=Y_ik:True dim<g_s:(i,k)>=0 dim<g_s:(k,i)>=0
    e=(1,0)(1,1): n_ik=1 n_ki=1 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=1 dim Y_ik=1 Bild=Y_ik:True dim<g_s:(i,k)>=1 dim<g_s:(k,i)>=1
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 12, verletzt 0
    Ausloeschung A: Summe = 0 bei 4 von 4 Kernindizes; Zahl der beitragenden Terme je u: 0:4
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 4 von 4 Kernindizes; Zahl der beitragenden Terme je u: 0:4
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== st+st  Klasse D0sub  m=4 r=22  l=|Omega|=2 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 576
    benutzte y-Punkte: (0,1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 4
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  0,1,0:8  2,1,1:12
    Beziehungen (Zahl der Terme mit Eigenschaft, von 20): I_M<=I_A|I_B:20  I_M<=I_A:20  I_M<=I_B:20  I_M<=I_A&I_B:20  I_A&I_B<=I_M:20  I_M=I_A|I_B:0  I_A&I_B=0:8  I_M=I_AxorI_B:0  I_M=I_A&I_B:20  I_B<=I_A:12
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:28  1:12
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:2
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:8  010:8  100:12  111:12
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):6  (0,1)|(1,1):2  (1,0)|(0,1):6  (1,0)|(1,1):2  (1,1)|(0,1):2  (1,1)|(1,0):2   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:2  Belegung4:4  Etiketten (i,k),(k,i):2  gleiche I_A,I_B,I_M:2  gleiches x:2
    Paare (s,u): 40; w_i Eigenvektor: 40; w_k Eigenvektor: 40; diagonal in (w_i,w_k): 40
    dim X = 10; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(0,1)(1,1): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(1,0)(1,1): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 6, verletzt 0
    Ausloeschung A: Summe = 0 bei 2 von 2 Kernindizes; Zahl der beitragenden Terme je u: 0:2
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 2 von 2 Kernindizes; Zahl der beitragenden Terme je u: 0:2
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk3+sb1  Klasse D0sub  m=4 r=21  l=|Omega|=3 |Y|=18  Delta_A=0 Delta_B=0  Brent verletzt 0 von 576
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 9
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:6  2,0,0:6  2,2,2:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 18): I_M<=I_A|I_B:18  I_M<=I_A:18  I_M<=I_B:18  I_M<=I_A&I_B:18  I_A&I_B<=I_M:18  I_M=I_A|I_B:12  I_A&I_B=0:6  I_M=I_AxorI_B:0  I_M=I_A&I_B:18  I_B<=I_A:18
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:36  1:18
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:3
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:24  100:12  111:18
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):2  (0,1)|(1,0):5  (1,-1)|(0,1):2  (1,-1)|(1,0):2  (1,0)|(0,1):5  (1,0)|(1,-1):2   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:6  Belegung6:1  Etiketten (i,k),(k,i):6  gleiche I_A,I_B,I_M:6  gleiches x:6
    Paare (s,u): 54; w_i Eigenvektor: 54; w_k Eigenvektor: 54; diagonal in (w_i,w_k): 54
    dim X = 9; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(0,1)(1,0): n_ik=5 n_ki=5 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=5 dim Y_ik=5 Bild=Y_ik:True dim<g_s:(i,k)>=5 dim<g_s:(k,i)>=5
    e=(1,-1)(1,0): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 9, verletzt 0
    Ausloeschung A: Summe = 0 bei 3 von 3 Kernindizes; Zahl der beitragenden Terme je u: 0:3
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 3 von 3 Kernindizes; Zahl der beitragenden Terme je u: 0:3
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk5+hk3  Klasse D0opt  m=8 r=40  l=|Omega|=8 |Y|=32  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 64
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:4  2,1,1:12  4,2,2:16
    Beziehungen (Zahl der Terme mit Eigenschaft, von 32): I_M<=I_A|I_B:32  I_M<=I_A:32  I_M<=I_B:32  I_M<=I_A&I_B:32  I_A&I_B<=I_M:32  I_M=I_A|I_B:4  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:32  I_B<=I_A:32
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:208  1:48
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:8
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:164  100:44  111:48
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):5  (0,1)|(1,0):6  (1,-1)|(0,1):5  (1,-1)|(1,0):5  (1,0)|(0,1):6  (1,0)|(1,-1):5   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:16  Etiketten (i,k),(k,i):16  gleiche I_A,I_B,I_M:16  gleiches x:16
    Paare (s,u): 256; w_i Eigenvektor: 256; w_k Eigenvektor: 256; diagonal in (w_i,w_k): 256
    dim X = 16; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=5 n_ki=5 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=5 dim Y_ik=5 Bild=Y_ik:True dim<g_s:(i,k)>=5 dim<g_s:(k,i)>=5
    e=(0,1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(1,-1)(1,0): n_ik=5 n_ki=5 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=5 dim Y_ik=5 Bild=Y_ik:True dim<g_s:(i,k)>=5 dim<g_s:(k,i)>=5
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 24, verletzt 0
    Ausloeschung A: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:8
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:8
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== s422e+hk3  Klasse D0opt  m=8 r=40  l=|Omega|=8 |Y|=32  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
    benutzte y-Punkte: (0,1) (1,-1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 64
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,1,1:6  3,1,1:2  3,2,2:6  4,1,1:4  4,2,2:6  5,1,1:2  5,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 32): I_M<=I_A|I_B:32  I_M<=I_A:32  I_M<=I_B:32  I_M<=I_A&I_B:32  I_A&I_B<=I_M:32  I_M=I_A|I_B:2  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:32  I_B<=I_A:32
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:208  1:48
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:8
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:148  100:60  111:48
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):2  (0,1)|(1,0):6  (0,1)|(1,1):3  (1,-1)|(0,1):2  (1,-1)|(1,0):2  (1,0)|(0,1):6  (1,0)|(1,-1):2  (1,0)|(1,1):3  (1,1)|(0,1):3  (1,1)|(1,0):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:16  Etiketten (i,k),(k,i):16  gleiche I_A,I_B,I_M:16  gleiches x:16
    Paare (s,u): 256; w_i Eigenvektor: 256; w_k Eigenvektor: 256; diagonal in (w_i,w_k): 256
    dim X = 16; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(0,1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(0,1)(1,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(1,-1)(1,0): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(1,-1)(1,1): n_ik=0 n_ki=0 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=0 dim Y_ik=0 Bild=Y_ik:True dim<g_s:(i,k)>=0 dim<g_s:(k,i)>=0
    e=(1,0)(1,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 24, verletzt 0
    Ausloeschung A: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:8
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:8
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk5+sb1  Klasse D0sub  m=6 r=31  l=|Omega|=5 |Y|=26  Delta_A=0 Delta_B=0  Brent verletzt 0 von 1296
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:10  2,0,0:6  2,2,2:6  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 26): I_M<=I_A|I_B:26  I_M<=I_A:26  I_M<=I_B:26  I_M<=I_A&I_B:26  I_A&I_B<=I_M:26  I_M=I_A|I_B:16  I_A&I_B=0:6  I_M=I_AxorI_B:0  I_M=I_A&I_B:26  I_B<=I_A:26
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:100  1:30
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:5
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:84  100:16  111:30
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):3  (0,1)|(1,0):7  (1,-1)|(0,1):3  (1,-1)|(1,0):3  (1,0)|(0,1):7  (1,0)|(1,-1):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:10  Belegung6:1  Etiketten (i,k),(k,i):10  gleiche I_A,I_B,I_M:10  gleiches x:10
    Paare (s,u): 130; w_i Eigenvektor: 130; w_k Eigenvektor: 130; diagonal in (w_i,w_k): 130
    dim X = 13; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(0,1)(1,0): n_ik=7 n_ki=7 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=7 dim Y_ik=7 Bild=Y_ik:True dim<g_s:(i,k)>=7 dim<g_s:(k,i)>=7
    e=(1,-1)(1,0): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 15, verletzt 0
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk5+dual  Klasse D+  m=6 r=31  l=|Omega|=7 |Y|=24  Delta_A=2 Delta_B=0  Brent verletzt 0 von 1296
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 2 von 49
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:6  2,1,1:4  2,2,1:2  3,2,2:6  4,2,2:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 24): I_M<=I_A|I_B:24  I_M<=I_A:24  I_M<=I_B:24  I_M<=I_A&I_B:24  I_A&I_B<=I_M:24  I_M=I_A|I_B:6  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:24  I_B<=I_A:22
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:132  1:34  1n:2
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 3:2  6:5
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:106  010:2  100:24  111:36
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):4  (0,1)|(1,0):6  (1,-1)|(0,1):4  (1,-1)|(1,0):3  (1,0)|(0,1):4  (1,0)|(1,-1):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:10  Belegung4:1  Etiketten (i,k),(k,i):10  gleiche I_A,I_B,I_M:10  gleiches x:10
    Paare (s,u): 168; w_i Eigenvektor: 166; w_k Eigenvektor: 168; diagonal in (w_i,w_k): 166
    dim X = 11; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(0,1)(1,0): n_ik=6 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=6 Bild=Y_ik:False dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=4
    e=(1,-1)(1,0): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 16, verletzt 5
    Ausloeschung A: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:7
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:7
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk3+dual  Klasse D+  m=4 r=21  l=|Omega|=5 |Y|=16  Delta_A=2 Delta_B=0  Brent verletzt 0 von 576
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 2 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,1,1:4  2,2,1:2  3,2,2:4  4,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 16): I_M<=I_A|I_B:16  I_M<=I_A:16  I_M<=I_B:16  I_M<=I_A&I_B:16  I_A&I_B<=I_M:16  I_M=I_A|I_B:2  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:16  I_B<=I_A:14
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:56  1:22  1n:2
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 3:2  6:3
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:36  010:2  100:18  111:24
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):3  (0,1)|(1,0):4  (1,-1)|(0,1):3  (1,-1)|(1,0):2  (1,0)|(0,1):2  (1,0)|(1,-1):2   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:6  Belegung4:1  Etiketten (i,k),(k,i):6  gleiche I_A,I_B,I_M:6  gleiches x:6
    Paare (s,u): 80; w_i Eigenvektor: 78; w_k Eigenvektor: 80; diagonal in (w_i,w_k): 78
    dim X = 7; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(0,1)(1,0): n_ik=4 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=4 Bild=Y_ik:False dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=2
    e=(1,-1)(1,0): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 11, verletzt 4
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== schul-8  Klasse D0sub  m=8 r=48  l=|Omega|=0 |Y|=48  Delta_A=0 Delta_B=0  Brent verletzt 0 von 2304
    benutzte y-Punkte: (0,1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 0
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  0,0,0:48
    Beziehungen (Zahl der Terme mit Eigenschaft, von 48): I_M<=I_A|I_B:48  I_M<=I_A:48  I_M<=I_B:48  I_M<=I_A&I_B:48  I_A&I_B<=I_M:48  I_M=I_A|I_B:48  I_A&I_B=0:48  I_M=I_AxorI_B:48  I_M=I_A&I_B:48  I_B<=I_A:48
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):24  (1,0)|(0,1):24   k=i: 0
    Eingabelinien der Y-Terme: Belegung6:8
    Paare (s,u): 0; w_i Eigenvektor: 0; w_k Eigenvektor: 0; diagonal in (w_i,w_k): 0
    dim X = 24; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,0): n_ik=24 n_ki=24 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=24 dim Y_ik=24 Bild=Y_ik:True dim<g_s:(i,k)>=24 dim<g_s:(k,i)>=24
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 0, verletzt 0
    Ausloeschung A: Summe = 0 bei 0 von 0 Kernindizes; Zahl der beitragenden Terme je u: 
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 0 von 0 Kernindizes; Zahl der beitragenden Terme je u: 
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk5+hk5  Klasse D0opt  m=10 r=50  l=|Omega|=10 |Y|=40  Delta_A=0 Delta_B=0  Brent verletzt 0 von 3600
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 100
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  2,1,1:20  4,2,2:12  6,2,2:8
    Beziehungen (Zahl der Terme mit Eigenschaft, von 40): I_M<=I_A|I_B:40  I_M<=I_A:40  I_M<=I_B:40  I_M<=I_A&I_B:40  I_A&I_B<=I_M:40  I_M=I_A|I_B:0  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:40  I_B<=I_A:40
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:340  1:60
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:10
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:264  100:76  111:60
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):6  (0,1)|(1,0):8  (1,-1)|(0,1):6  (1,-1)|(1,0):6  (1,0)|(0,1):8  (1,0)|(1,-1):6   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:20  Etiketten (i,k),(k,i):20  gleiche I_A,I_B,I_M:20  gleiches x:20
    Paare (s,u): 400; w_i Eigenvektor: 400; w_k Eigenvektor: 400; diagonal in (w_i,w_k): 400
    dim X = 20; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(0,1)(1,0): n_ik=8 n_ki=8 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=8 dim Y_ik=8 Bild=Y_ik:True dim<g_s:(i,k)>=8 dim<g_s:(k,i)>=8
    e=(1,-1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 30, verletzt 0
    Ausloeschung A: Summe = 0 bei 10 von 10 Kernindizes; Zahl der beitragenden Terme je u: 0:10
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 10 von 10 Kernindizes; Zahl der beitragenden Terme je u: 0:10
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk5+s422e  Klasse D0opt  m=10 r=50  l=|Omega|=10 |Y|=40  Delta_A=0 Delta_B=0  Brent verletzt 0 von 3600
    benutzte y-Punkte: (0,1) (1,-1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 100
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,1,1:8  2,2,2:2  4,1,1:6  4,2,2:8  5,1,1:4  5,2,2:10
    Beziehungen (Zahl der Terme mit Eigenschaft, von 40): I_M<=I_A|I_B:40  I_M<=I_A:40  I_M<=I_B:40  I_M<=I_A&I_B:40  I_A&I_B<=I_M:40  I_M=I_A|I_B:4  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:40  I_B<=I_A:40
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:340  1:60
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:10
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:252  100:88  111:60
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):3  (0,1)|(1,0):8  (0,1)|(1,1):3  (1,-1)|(0,1):3  (1,-1)|(1,0):3  (1,0)|(0,1):8  (1,0)|(1,-1):3  (1,0)|(1,1):3  (1,1)|(0,1):3  (1,1)|(1,0):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:20  Etiketten (i,k),(k,i):20  gleiche I_A,I_B,I_M:20  gleiches x:20
    Paare (s,u): 400; w_i Eigenvektor: 400; w_k Eigenvektor: 400; diagonal in (w_i,w_k): 400
    dim X = 20; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(0,1)(1,0): n_ik=8 n_ki=8 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=8 dim Y_ik=8 Bild=Y_ik:True dim<g_s:(i,k)>=8 dim<g_s:(k,i)>=8
    e=(0,1)(1,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(1,-1)(1,0): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(1,-1)(1,1): n_ik=0 n_ki=0 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=0 dim Y_ik=0 Bild=Y_ik:True dim<g_s:(i,k)>=0 dim<g_s:(k,i)>=0
    e=(1,0)(1,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 30, verletzt 0
    Ausloeschung A: Summe = 0 bei 10 von 10 Kernindizes; Zahl der beitragenden Terme je u: 0:10
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 10 von 10 Kernindizes; Zahl der beitragenden Terme je u: 0:10
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== hk7+hk3  Klasse D0opt  m=10 r=50  l=|Omega|=10 |Y|=40  Delta_A=0 Delta_B=0  Brent verletzt 0 von 3600
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 100
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:4  2,1,1:8  3,1,1:4  3,2,2:2  4,1,1:2  4,2,2:6  5,1,1:2  5,2,2:6  6,2,2:6
    Beziehungen (Zahl der Terme mit Eigenschaft, von 40): I_M<=I_A|I_B:40  I_M<=I_A:40  I_M<=I_B:40  I_M<=I_A&I_B:40  I_A&I_B<=I_M:40  I_M=I_A|I_B:4  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:40  I_B<=I_A:40
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:340  1:60
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:10
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:254  100:86  111:60
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):6  (0,1)|(1,0):8  (1,-1)|(0,1):6  (1,-1)|(1,0):6  (1,0)|(0,1):8  (1,0)|(1,-1):6   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:20  Etiketten (i,k),(k,i):20  gleiche I_A,I_B,I_M:20  gleiches x:20
    Paare (s,u): 400; w_i Eigenvektor: 400; w_k Eigenvektor: 400; diagonal in (w_i,w_k): 400
    dim X = 20; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
    e=(0,1)(1,0): n_ik=8 n_ki=8 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=8 dim Y_ik=8 Bild=Y_ik:True dim<g_s:(i,k)>=8 dim<g_s:(k,i)>=8
    e=(1,-1)(1,0): n_ik=6 n_ki=6 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=6 dim Y_ik=6 Bild=Y_ik:True dim<g_s:(i,k)>=6 dim<g_s:(k,i)>=6
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 30, verletzt 0
    Ausloeschung A: Summe = 0 bei 10 von 10 Kernindizes; Zahl der beitragenden Terme je u: 0:10
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 10 von 10 Kernindizes; Zahl der beitragenden Terme je u: 0:10
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== s422a+hk3  Klasse D+  m=10 r=50  l=|Omega|=11 |Y|=39  Delta_A=1 Delta_B=1  Brent verletzt 0 von 3600
    benutzte y-Punkte: (0,1) (1,-1) (1,0) (1,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 24 von 121
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,0,2:1  1,1,1:2  3,1,1:2  4,0,5:1  4,1,5:1  4,1,6:2  5,0,5:1  5,1,1:2  5,1,3:2  5,1,5:3  5,2,6:2  6,0,2:3  6,0,3:2  6,0,4:3  6,0,7:1  6,0,8:1  6,1,5:1  6,1,6:1  6,2,2:6  6,2,3:1  6,2,8:1
    Beziehungen (Zahl der Terme mit Eigenschaft, von 39): I_M<=I_A|I_B:22  I_M<=I_A:22  I_M<=I_B:12  I_M<=I_A&I_B:12  I_A&I_B<=I_M:39  I_M=I_A|I_B:2  I_A&I_B=0:13  I_M=I_AxorI_B:0  I_M=I_A&I_B:12  I_B<=I_A:39
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:288  1:121  1n:4  2:16
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:3  9:3  10:1  20:2  23:2
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:194  001:40  100:94  101:65  111:36
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):2  (0,1)|(1,0):8  (0,1)|(1,1):4  (1,-1)|(0,1):2  (1,-1)|(1,0):2  (1,0)|(0,1):7  (1,0)|(1,-1):2  (1,0)|(1,1):4  (1,1)|(0,1):4  (1,1)|(1,0):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung1:14  Belegung2:11  Belegung3:1  Etiketten (i,k),(k,i):11  gleiche I_A,I_B,I_M:10  gleiches x:11
    Paare (s,u): 429; w_i Eigenvektor: 405; w_k Eigenvektor: 405; diagonal in (w_i,w_k): 381
    dim X = 19; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(0,1)(1,-1): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(0,1)(1,0): n_ik=8 n_ki=7 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=7 dim Y_ik=8 Bild=Y_ik:False dim<g_s:(i,k)>=8 dim<g_s:(k,i)>=7
    e=(0,1)(1,1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(1,-1)(1,0): n_ik=2 n_ki=2 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=2 dim Y_ik=2 Bild=Y_ik:True dim<g_s:(i,k)>=2 dim<g_s:(k,i)>=2
    e=(1,-1)(1,1): n_ik=0 n_ki=0 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=0 dim Y_ik=0 Bild=Y_ik:True dim<g_s:(i,k)>=0 dim<g_s:(k,i)>=0
    e=(1,0)(1,1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 21, verletzt 12
    Ausloeschung A: Summe = 0 bei 7 von 11 Kernindizes; Zahl der beitragenden Terme je u: 0:7  9:2  11:2
      Komponentengroessen: 1:36  2:2
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): (1, 1, False, 1, 1, 1):16  (1, 1, True, 1, 1, 1):20  (2, 1, False, 1, 1, 2):2
    Ausloeschung B: Summe = 0 bei 7 von 11 Kernindizes; Zahl der beitragenden Terme je u: 0:3  5:1  6:2  7:1  18:2  22:1  23:1
      Komponentengroessen: 1:81  2:9  3:2
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): (1, 1, False, 1, 1, 1):38  (1, 1, True, 1, 1, 1):43  (2, 2, False, 1, 1, 1):6  (2, 2, True, 1, 1, 1):3  (3, 3, False, 1, 1, 1):2

=== hk5-bw  Klasse D0opt  m=5 r=25  l=|Omega|=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
    benutzte y-Punkte: (1,0) (1,1) (2,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:10  2,2,2:6  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 20): I_M<=I_A|I_B:20  I_M<=I_A:20  I_M<=I_B:20  I_M<=I_A&I_B:20  I_A&I_B<=I_M:20  I_M=I_A|I_B:16  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:20  I_B<=I_A:20
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:70  1:30
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:5
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:66  100:4  111:30
  Schritt 3: Etiketten (i,k): Anzahl  (1,0)|(1,1):3  (1,0)|(2,1):3  (1,1)|(1,0):3  (1,1)|(2,1):4  (2,1)|(1,0):3  (2,1)|(1,1):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:10  Etiketten (i,k),(k,i):10  gleiche I_A,I_B,I_M:10  gleiches x:10
    Paare (s,u): 100; w_i Eigenvektor: 100; w_k Eigenvektor: 100; diagonal in (w_i,w_k): 100
    dim X = 10; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(1,0)(1,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(1,0)(2,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(1,1)(2,1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 15, verletzt 0
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== s422e-bw  Klasse D0opt  m=5 r=25  l=|Omega|=5 |Y|=20  Delta_A=0 Delta_B=0  Brent verletzt 0 von 900
    benutzte y-Punkte: (1,0) (1,1) (2,1)   Rang-zwei-B_s: 0   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,1,1:4  2,2,2:6  3,1,1:4  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 20): I_M<=I_A|I_B:20  I_M<=I_A:20  I_M<=I_B:20  I_M<=I_A&I_B:20  I_A&I_B<=I_M:20  I_M=I_A|I_B:8  I_A&I_B=0:0  I_M=I_AxorI_B:0  I_M=I_A&I_B:20  I_B<=I_A:20
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:70  1:30
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:5
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:54  100:16  111:30
  Schritt 3: Etiketten (i,k): Anzahl  (1,0)|(1,1):4  (1,0)|(2,1):3  (1,1)|(1,0):4  (1,1)|(2,1):3  (2,1)|(1,0):3  (2,1)|(1,1):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung2:10  Etiketten (i,k),(k,i):10  gleiche I_A,I_B,I_M:10  gleiches x:10
    Paare (s,u): 100; w_i Eigenvektor: 100; w_k Eigenvektor: 100; diagonal in (w_i,w_k): 100
    dim X = 10; Summe der P_e = Id_X: True; P_e P_f = 0 (e != f): True
    e=(1,0)(1,1): n_ik=4 n_ki=4 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=4 dim Y_ik=4 Bild=Y_ik:True dim<g_s:(i,k)>=4 dim<g_s:(k,i)>=4
    e=(1,0)(2,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
    e=(1,1)(2,1): n_ik=3 n_ki=3 pi_ik=pi_ki:True Bild in X:True idempotent:True dim Bild=3 dim Y_ik=3 Bild=Y_ik:True dim<g_s:(i,k)>=3 dim<g_s:(k,i)>=3
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 15, verletzt 0
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 

=== 3x2x5-r25-s422e-b2  Klasse D0opt  m=5 r=25  l=|Omega|=5 |Y|=20  Delta_A=0 Delta_B=1  Brent verletzt 0 von 900
    Basiswechsel im Rahmen: c_2 := c_2 + c_13 (Produktnummern ab 1)
    benutzte y-Punkte: (0,1) (1,0) (1,1)   Rang-zwei-B_s: 1   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 25
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,0,1:1  2,1,1:2  2,1,2:1  2,2,2:6  3,1,1:4  3,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 20): I_M<=I_A|I_B:20  I_M<=I_A:20  I_M<=I_B:18  I_M<=I_A&I_B:18  I_A&I_B<=I_M:20  I_M=I_A|I_B:9  I_A&I_B=0:1  I_M=I_AxorI_B:0  I_M=I_A&I_B:18  I_B<=I_A:20
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:69  1:31
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:4  7:1
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:54  100:15  101:2  111:29
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,0):4  (0,1)|(1,1):2  (0,1)|B2:1  (1,0)|(0,1):4  (1,0)|(1,1):3  (1,1)|(0,1):3  (1,1)|(1,0):3   k=i: 0
    Eingabelinien der Y-Terme: Belegung1:2  Belegung2:9  Etiketten (i,k),(k,i):9  gleiche I_A,I_B,I_M:8  gleiches x:9
    Paare (s,u): 100; w_i Eigenvektor: 100; w_k Eigenvektor: 94; diagonal in (w_i,w_k): 94
    Projektortest: entfaellt (Term ohne Punktpaar-Etikett)
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 15, verletzt 0
    Ausloeschung A: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:5
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
      u=5: 0 Terme, Komponenten []
      u=14: 0 Terme, Komponenten []
      u=16: 0 Terme, Komponenten []
      u=19: 0 Terme, Komponenten []
      u=25: 0 Terme, Komponenten []
    Ausloeschung B: Summe = 0 bei 5 von 5 Kernindizes; Zahl der beitragenden Terme je u: 0:4  2:1
      Komponentengroessen: 2:1
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): (2, 2, False, 2, 1, 1):1
      u=5: 0 Terme, Komponenten []
      u=14: 2 Terme, Komponenten [[2, 13]]
      u=16: 0 Terme, Komponenten []
      u=19: 0 Terme, Komponenten []
      u=25: 0 Terme, Komponenten []
  Termtabelle: s | x | y | u_s | b_s | Etikett | I_A | I_B | I_M  (Produktnummern ab 1)
      1 | (0,1,0) | (1,1) | (1,0) | (1,1,1,1,1) | (1,1)(0,1) | [14, 25] | [14] | [14]
      2 | (0,1,0) | (0,1) | rk2 | rk2 | (0,1)B2 | [14, 25] | [] | [14]
      3 | (1,1,1) | (0,1) | (0,1) | (0,1,0,0,1) | (0,1)(1,0) | [14, 16, 19] | [16] | [16]
      4 | (0,1,1) | (1,0) | (1,-1) | (0,0,1,0,0) | (1,0)(1,1) | [16, 25] | [16, 25] | [16, 25]
      6 | (1,0,0) | (0,1) | (1,-1) | (0,1,1,0,1) | (0,1)(1,1) | [5, 16] | [5, 16] | [5, 16]
      7 | (0,1,0) | (1,0) | (1,0) | (1,0,0,0,1) | (1,0)(0,1) | [14, 25] | [25] | [25]
      8 | (1,0,0) | (1,1) | (1,0) | (0,1,1,0,1) | (1,1)(0,1) | [5, 16] | [5, 16] | [5, 16]
      9 | (0,0,1) | (0,1) | (1,-1) | (1,0,1,0,1) | (0,1)(1,1) | [5, 19, 25] | [19, 25] | [19, 25]
     10 | (1,1,1) | (1,0) | (1,0) | (0,1,1,1,1) | (1,0)(0,1) | [14, 16, 19] | [14, 19] | [14, 19]
     11 | (0,0,1) | (1,1) | (1,0) | (1,0,1,0,1) | (1,1)(0,1) | [5, 19, 25] | [19, 25] | [19, 25]
     12 | (1,0,1) | (1,0) | (1,-1) | (1,0,0,0,0) | (1,0)(1,1) | [5, 14] | [5, 14] | [5, 14]
     13 | (0,1,0) | (0,1) | (0,1) | (1,0,0,0,1) | (0,1)(1,0) | [14, 25] | [25] | [14, 25]
     15 | (0,1,1) | (1,1) | (0,1) | (0,0,1,0,0) | (1,1)(1,0) | [16, 25] | [16, 25] | [16, 25]
     17 | (1,1,0) | (1,0) | (1,-1) | (1,-1,0,-1,0) | (1,0)(1,1) | [19] | [19] | [19]
     18 | (1,0,1) | (1,1) | (0,1) | (1,0,0,0,0) | (1,1)(1,0) | [5, 14] | [5, 14] | [5, 14]
     20 | (0,0,1) | (0,1) | (0,1) | (1,1,1,0,1) | (0,1)(1,0) | [5, 19, 25] | [5] | [5]
     21 | (0,0,1) | (1,0) | (1,0) | (1,1,1,0,1) | (1,0)(0,1) | [5, 19, 25] | [5] | [5]
     22 | (1,1,1) | (0,1) | (0,1) | (0,1,1,1,1) | (0,1)(1,0) | [14, 16, 19] | [14, 19] | [14, 19]
     23 | (1,1,0) | (1,1) | (0,1) | (1,-1,0,-1,0) | (1,1)(1,0) | [19] | [19] | [19]
     24 | (1,1,1) | (1,0) | (1,0) | (0,1,0,0,1) | (1,0)(0,1) | [14, 16, 19] | [16] | [16]

=== 3x2x7-r35-hk71-b2  Klasse D0opt  m=7 r=35  l=|Omega|=7 |Y|=28  Delta_A=0 Delta_B=1  Brent verletzt 0 von 1764
    Basiswechsel im Rahmen: c_5 := c_5 + c_14 (Produktnummern ab 1)
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 1   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 49
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:6  2,1,1:2  2,2,2:2  3,1,1:4  3,2,2:6  4,0,2:1  4,1,1:2  4,2,2:4  4,2,4:1
    Beziehungen (Zahl der Terme mit Eigenschaft, von 28): I_M<=I_A|I_B:28  I_M<=I_A:28  I_M<=I_B:26  I_M<=I_A&I_B:26  I_A&I_B<=I_M:28  I_M=I_A|I_B:9  I_A&I_B=0:1  I_M=I_AxorI_B:0  I_M=I_A&I_B:26  I_B<=I_A:28
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:152  1:44
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:5  7:2
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:120  100:32  101:4  111:40
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):3  (0,1)|(1,0):6  (0,1)|B2:1  (1,-1)|(0,1):4  (1,-1)|(1,0):4  (1,0)|(0,1):6  (1,0)|(1,-1):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung1:2  Belegung2:13  Etiketten (i,k),(k,i):13  gleiche I_A,I_B,I_M:12  gleiches x:13
    Paare (s,u): 196; w_i Eigenvektor: 196; w_k Eigenvektor: 187; diagonal in (w_i,w_k): 187
    Projektortest: entfaellt (Term ohne Punktpaar-Etikett)
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 21, verletzt 0
    Ausloeschung A: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:7
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 7 von 7 Kernindizes; Zahl der beitragenden Terme je u: 0:5  2:2
      Komponentengroessen: 2:2
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): (2, 2, False, 2, 1, 1):2

=== 3x2x8-r40-hk71-b2  Klasse D0opt  m=8 r=40  l=|Omega|=8 |Y|=32  Delta_A=0 Delta_B=1  Brent verletzt 0 von 2304
    Basiswechsel im Rahmen: c_2 := c_2 + c_8 (Produktnummern ab 1)
    benutzte y-Punkte: (0,1) (1,-1) (1,0)   Rang-zwei-B_s: 1   Blockgleichungen B_u C_t A_u = delta I verletzt: 0 von 64
  Schritt 2: (|I_A|,|I_B|,|I_M|): Anzahl  1,1,1:2  2,1,1:6  3,1,1:6  3,2,2:2  4,0,2:1  4,2,2:8  4,2,4:1  5,1,1:2  5,2,2:4
    Beziehungen (Zahl der Terme mit Eigenschaft, von 32): I_M<=I_A|I_B:32  I_M<=I_A:32  I_M<=I_B:30  I_M<=I_A&I_B:30  I_A&I_B<=I_M:32  I_M=I_A|I_B:3  I_A&I_B=0:1  I_M=I_AxorI_B:0  I_M=I_A&I_B:30  I_B<=I_A:32
    Rang von M_{s,u} ueber alle (s,u) (n = nilpotent): 0:206  1:50
    Zahl n_u der Terme mit M_{s,u} != 0 je Kernindex u: 6:6  7:2
    Paare (s,u) nach (u in I_A, u in I_B, M!=0): 000:148  100:58  101:4  111:46
  Schritt 3: Etiketten (i,k): Anzahl  (0,1)|(1,-1):4  (0,1)|(1,0):8  (1,-1)|(0,1):3  (1,-1)|(1,0):4  (1,-1)|B2:1  (1,0)|(0,1):8  (1,0)|(1,-1):4   k=i: 0
    Eingabelinien der Y-Terme: Belegung1:2  Belegung2:15  Etiketten (i,k),(k,i):15  gleiche I_A,I_B,I_M:14  gleiches x:15
    Paare (s,u): 256; w_i Eigenvektor: 256; w_k Eigenvektor: 246; diagonal in (w_i,w_k): 246
    Projektortest: entfaellt (Term ohne Punktpaar-Etikett)
  Schritt 4: (L_u) mit zufaelligen phi, psi: erfuellt 24, verletzt 0
    Ausloeschung A: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:8
      Komponentengroessen: 
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): 
    Ausloeschung B: Summe = 0 bei 8 von 8 Kernindizes; Zahl der beitragenden Terme je u: 0:6  2:2
      Komponentengroessen: 2:2
      Komponenten (Groesse, Eingabelinien, ganze Linien, Etiketten, y-Punkte, x-Punkte): (2, 2, False, 2, 1, 1):2

=== Uebersicht: Name | Klasse | m | r | l | Delta_B | (|I_A|,|I_B|,|I_M|): Anzahl | I_M<=I_A|I_B | I_M=I_A|I_B
  3x2x5-r25-hk71 | D0opt | 5 | 25 | 5 | 0 | 1,1,1:10 2,2,2:6 3,2,2:4 | 20/20 | 16/20
  3x2x6-r30-hk71 | D0opt | 6 | 30 | 6 | 0 | 2,1,1:12 4,2,2:12 | 24/24 | 0/24
  3x2x7-r35-hk71 | D0opt | 7 | 35 | 7 | 0 | 1,1,1:6 2,1,1:2 2,2,2:2 3,1,1:4 3,2,2:6 4,1,1:2 4,2,2:6 | 28/28 | 8/28
  3x2x8-r40-hk71 | D0opt | 8 | 40 | 8 | 0 | 1,1,1:2 2,1,1:6 3,1,1:6 3,2,2:2 4,2,2:10 5,1,1:2 5,2,2:4 | 32/32 | 2/32
  3x2x5-r25-s422e | D0opt | 5 | 25 | 5 | 0 | 1,1,1:2 2,1,1:4 2,2,2:6 3,1,1:4 3,2,2:4 | 20/20 | 8/20
  3x2x7-r35-s422a | D+ | 7 | 35 | 8 | 1 | 0,0,2:1 4,0,2:3 4,0,3:2 4,0,4:3 4,0,5:2 4,0,7:1 4,0,8:1 4,1,3:2 4,1,5:5 4,1,6:3 4,2,3:1 4,2,6:2 4,2,8:1 | 10/27 | 3/27
  3x2x5-r25-nf-hk71 | D0opt | 5 | 25 | 5 | 0 | 1,1,1:10 2,2,2:6 3,2,2:4 | 20/20 | 16/20
  3x2x7-r35-nf-hk71 | D0opt | 7 | 35 | 7 | 0 | 1,1,1:6 2,1,1:2 2,2,2:2 3,1,1:4 3,2,2:6 4,1,1:2 4,2,2:6 | 28/28 | 8/28
  hk45 | D0opt | 9 | 45 | 9 | 0 | 3,1,1:18 6,2,2:18 | 36/36 | 0/36
  3x2x5-r30-naiv | D0sub | 5 | 30 | 0 | 0 | 0,0,0:30 | 30/30 | 30/30
  hk3 | D0opt | 3 | 15 | 3 | 0 | 1,1,1:6 2,2,2:6 | 12/12 | 12/12
  strassen+4 | D0sub | 2 | 11 | 1 | 0 | 0,1,0:4 1,1,1:6 | 10/10 | 6/10
  schul-1 | D0sub | 1 | 6 | 0 | 0 | 0,0,0:6 | 6/6 | 6/6
  dual-321 | D+ | 1 | 6 | 2 | 0 | 1,2,1:2 2,2,2:2 | 4/4 | 2/4
  hk3+st | D0sub | 5 | 26 | 4 | 0 | 1,1,1:4 2,1,0:4 2,1,1:4 2,2,2:2 3,1,1:4 3,2,2:4 | 22/22 | 6/22
  st+st | D0sub | 4 | 22 | 2 | 0 | 0,1,0:8 2,1,1:12 | 20/20 | 0/20
  hk3+sb1 | D0sub | 4 | 21 | 3 | 0 | 1,1,1:6 2,0,0:6 2,2,2:6 | 18/18 | 12/18
  hk5+hk3 | D0opt | 8 | 40 | 8 | 0 | 1,1,1:4 2,1,1:12 4,2,2:16 | 32/32 | 4/32
  s422e+hk3 | D0opt | 8 | 40 | 8 | 0 | 1,1,1:2 2,1,1:6 3,1,1:2 3,2,2:6 4,1,1:4 4,2,2:6 5,1,1:2 5,2,2:4 | 32/32 | 2/32
  hk5+sb1 | D0sub | 6 | 31 | 5 | 0 | 1,1,1:10 2,0,0:6 2,2,2:6 3,2,2:4 | 26/26 | 16/26
  hk5+dual | D+ | 6 | 31 | 7 | 0 | 1,1,1:6 2,1,1:4 2,2,1:2 3,2,2:6 4,2,2:6 | 24/24 | 6/24
  hk3+dual | D+ | 4 | 21 | 5 | 0 | 1,1,1:2 2,1,1:4 2,2,1:2 3,2,2:4 4,2,2:4 | 16/16 | 2/16
  schul-8 | D0sub | 8 | 48 | 0 | 0 | 0,0,0:48 | 48/48 | 48/48
  hk5+hk5 | D0opt | 10 | 50 | 10 | 0 | 2,1,1:20 4,2,2:12 6,2,2:8 | 40/40 | 0/40
  hk5+s422e | D0opt | 10 | 50 | 10 | 0 | 1,1,1:2 2,1,1:8 2,2,2:2 4,1,1:6 4,2,2:8 5,1,1:4 5,2,2:10 | 40/40 | 4/40
  hk7+hk3 | D0opt | 10 | 50 | 10 | 0 | 1,1,1:4 2,1,1:8 3,1,1:4 3,2,2:2 4,1,1:2 4,2,2:6 5,1,1:2 5,2,2:6 6,2,2:6 | 40/40 | 4/40
  s422a+hk3 | D+ | 10 | 50 | 11 | 1 | 1,0,2:1 1,1,1:2 3,1,1:2 4,0,5:1 4,1,5:1 4,1,6:2 5,0,5:1 5,1,1:2 5,1,3:2 5,1,5:3 5,2,6:2 6,0,2:3 6,0,3:2 6,0,4:3 6,0,7:1 6,0,8:1 6,1,5:1 6,1,6:1 6,2,2:6 6,2,3:1 6,2,8:1 | 22/39 | 2/39
  hk5-bw | D0opt | 5 | 25 | 5 | 0 | 1,1,1:10 2,2,2:6 3,2,2:4 | 20/20 | 16/20
  s422e-bw | D0opt | 5 | 25 | 5 | 0 | 1,1,1:2 2,1,1:4 2,2,2:6 3,1,1:4 3,2,2:4 | 20/20 | 8/20
  3x2x5-r25-s422e-b2 | D0opt | 5 | 25 | 5 | 1 | 1,1,1:2 2,0,1:1 2,1,1:2 2,1,2:1 2,2,2:6 3,1,1:4 3,2,2:4 | 20/20 | 9/20
  3x2x7-r35-hk71-b2 | D0opt | 7 | 35 | 7 | 1 | 1,1,1:6 2,1,1:2 2,2,2:2 3,1,1:4 3,2,2:6 4,0,2:1 4,1,1:2 4,2,2:4 4,2,4:1 | 28/28 | 9/28
  3x2x8-r40-hk71-b2 | D0opt | 8 | 40 | 8 | 1 | 1,1,1:2 2,1,1:6 3,1,1:6 3,2,2:2 4,0,2:1 4,2,2:8 4,2,4:1 5,1,1:2 5,2,2:4 | 32/32 | 3/32
=== Zusammenfassung nach Klasse: Zahl der Verfahren; Paare (s,u) nach (u in I_A, u in I_B, M!=0); Terme mit I_M = I_A & I_B, I_B <= I_A, I_M <= I_A | I_B; Verteilung von n_u
  D+: 3 Verfahren, 44 Y-Terme; Paare 000:142  010:6  100:42  111:66; I_M=I_A&I_B 44, I_B<=I_A 38, I_M<=I_A|I_B 44; n_u: 3:6 6:8
  D+,Delta_B>0: 2 Verfahren, 66 Y-Terme; Paare 000:266  001:80  100:115  101:130  111:54; I_M=I_A&I_B 12, I_B<=I_A 66, I_M<=I_A|I_B 32; n_u: 6:3 9:6 10:2 20:4 23:4
  D0opt: 16 Verfahren, 444 Y-Terme; Paare 000:2028  100:670  111:666; I_M=I_A&I_B 444, I_B<=I_A 444, I_M<=I_A|I_B 444; n_u: 6:111
  D0opt,Delta_B>0: 3 Verfahren, 80 Y-Terme; Paare 000:322  100:105  101:10  111:115; I_M=I_A&I_B 74, I_B<=I_A 80, I_M<=I_A|I_B 80; n_u: 6:15 7:5
  D0sub: 8 Verfahren, 180 Y-Terme; Paare 000:152  010:16  100:64  111:90; I_M=I_A&I_B 180, I_B<=I_A 164, I_M<=I_A|I_B 180; n_u: 6:15
Laufzeit: 12.2 s
```
