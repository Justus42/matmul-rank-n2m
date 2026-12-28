Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Antigravitys H6-Strang bei 14.3 (AGU, AG2, AGRN, AG1, AGE)

Auftrag: `erkundung/char2-allgemein/auftrag-opus-gegenlesung-h6-antigravity.md` (Auftragsnummer `opus-gegenlesung-h6-antigravity`). Keine Subagenten, keine Fremdmodelle, nichts ins Projektgedächtnis geschrieben. Rechenläufe nur in einem Arbeitsordner außerhalb des Repos; im Repo ändert dieser Auftrag nur diese Datei.

Kennzeichnung: **[H]** hergeleitet (von mir nachvollzogen oder neu begründet), **[N]** nachgerechnet (mit Programm, von mir ausgeführt), **[Ü]** übernommen (Eingang, nicht von mir geprüft).

Kurznamen wie im Auftrag: AGU = `antigravity-14-3-h6-u-eins-zwei.md`, AG2 = `antigravity-14-3-h6-u-eins-zwei-rest.md`, AGRN = `antigravity-14-3-h6-rho-null.md`, AG1 = `antigravity-14-3-h6-n-eins.md`, AGE = `antigravity-14-3-h6-endrest.md`; H6 = `chatgpt-14-3-h6.md`, H5NB = `chatgpt-14-3-h5-nichtbinaer.md`, OBU = `opus-14-3-h6-budget.md`, OTZ = `erkundung/moonshots/claude/opus-theta-zwei-allgemein.md`.

## 0. Urteil in Kürze

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | AGU Hilfssatz 1, Hilfssatz 2 | **trägt mit Präzisierung** (HS 2: „6 genau bei `d ∈ J(A) ∖ {0}`“, nicht bei `d ∈ J(A)`). Nebenbefund außerhalb von (a): Satz 2 (2), (3) ist bei `u = 0` nicht repariert, siehe §1.4. |
| (b) | AG2 Satz P (P-a)–(P-e); Satz 3 Fall A: `n = (3,3,3)`, `m ∈ {9,10}` | Satz P: **trägt mit Präzisierung**; (P-c) ist nur gezeigt, wenn alle drei Labels in der Farbe besetzt sind. Programme wenden (P-c) schon bei zwei Labels an; die abgeschwächte Fassung ändert **keine** Zahl (§2.2). Satz 3 Fall A: **trägt**. |
| (c) | AGRN KMC-f (§2.2), UC1–UC3 | **trägt mit Präzisierung** (C₀ ist der wirkliche Raum `C ∩ N`, die Ungleichung wird über alle Kandidaten geprüft; die Monotonie gilt, weil `V_vis` nur aus den Referenzen gebildet wird). |
| (d) | AG1 Übertragung der gekoppelten Bildraumhebung | **trägt**: Parameter (`β = 25`, `|Ω| = 18`, eine Y-Referenz, Scherungsquotient, Brent-Bildspann) entsprechen H5NB §5 Zeile für Zeile; der H5NB-Rahmen selbst ist [Ü]. |
| (e) | AGE §2.1 Reinheitsprojektion, §3 D1, Anschluss an KM.1/KV | §2.1 **trägt** (sogar als Äquivalenz). §3 **trägt mit Präzisierung** (R ist der Spann der 69 Produkte; die „Korrektur“ der OTZ-Gewichte ist falsch, aber folgenlos; `verify_d1_h6.py` prüft D1 nicht wirklich). |
| (f) | Kodierung (Stichprobe) | Alle fünf `run.sh` laufen mit Rückgabecode 0 durch (§6). Geprüft: (P-c)-Abschwächung, `V_vis`-Quelle in KMC-f, Vollständigkeit der `U_C`-Aufzählung in `uc123_n2.cpp`, Gleichlauf `coupled_u1_n1.cpp` ↔ `plane.py`, τ- und Produktkodierung, OTZ-Gewichte. Kein Fehler, der ein Ergebnis ändert. |

Keine der Lücken ändert ein gemeldetes Register. Die eine echte Lücke (AGU Satz 2 (2), (3) bei `u = 0`) wird von keinem späteren Bericht benutzt.

## 1. (a) AGU: Hilfssätze 1 und 2

### 1.1 Hilfssatz 1

**[Ü]** (Q) aus H6 §1: `3(w_c + t_c) − β_c + j_c ≥ 17` (für alle `u`, denn `|Ω| = 17 + u` und `+u` steht auf beiden Seiten). `t_c ≤ δ_c` ist die t-Regel aus H6 §7 (`t ≤ 2 − dim Q_c ≤ δ_c`; in `gen.py` als `t in range(dc+1)`); AGU begründet sie nicht selbst, sondern nur `δ_c = 2 − dim K_c ≤ 2 − j_c`.

**[H]** Damit `2w_c ≥ 17 + (β_c − w_c) − (3t_c + j_c)` und `3t_c + j_c ≤ 3(2 − j_c) + j_c ≤ 6`.
- `ρ′_c = 1`: `β_c − w_c ≥ 2` (Lemma B) gibt `2w_c ≥ 13`, also `w_c ≥ 7`, `β_c ≥ 9`. Gleichheit `w_c = 7` verlangt `3t_c + j_c ≥ 5`, mit `t_c ≤ 2 − j_c` nur `t_c = 2, j_c = 0`. ✓
- `ρ′_c = 2`: `2w_c ≥ 15`, `w_c ≥ 8`, `β_c ≥ 12`. ✓
- `dim G′_c = β_c + ρ′_c`: `⊕_p W′_{c,p} → B_c` ist surjektiv (B_c von reinen Pfaden erzeugt), der Kern ist der Relationsraum der Dimension `ρ′_c`. ✓

Urteil: **trägt**, mit der Angabe, dass `t_c ≤ δ_c` übernommen ist.

### 1.2 Hilfssatz 2

**[H]** Der Raum der Tupel `(w_p)_{p ≠ 0}` mit `Σ_p p ⊗ w_p = 0` ist genau `{p ↦ d + Jp}` (`d ∈ X`, `J ∈ Hom(A, X)`): Dimension `4 · dim X` = Kern von `F₂⁷ ⊗ X → A ⊗ X`, und `Σ_p p = 0`, `Σ_p p ⊗ p = 0` über die sieben Punkte. `α ≠ 0`: `ℰ(w_p) = p ⊗ α ≠ 0` für alle sieben `p`. `α = 0`: Alle `w_p ∈ K`. Ist `J p₀ = 0` für ein `p₀ ≠ 0`, so sind die Werte auf den drei Paaren `{q, q + p₀}` gleich; nach `f₁ ≤ 1` sind sie null, und auf einer Gerade, die `p₀` nicht enthält, folgt `d = 0`, also die triviale Relation. Daher `rank J = 3`, und die Werte sind `(d + J(A)) ∖ {d}`. Eine Null tritt genau dann auf, wenn `d ∈ J(A)` **und `d ≠ 0`**. Für `d = 0` sind alle sieben Werte `Jp ≠ 0`.

Urteil: **trägt mit Präzisierung**: „`|P_c| = 6` genau bei `d ∈ J(A) ∖ {0}`“. Die Folgerung `|P_c| ≥ 6` und alle Anwendungen bleiben richtig.

### 1.3 Hilfssatz 3 (mitgelesen, weil Satz 2 und AG2 ihn benutzen)

**[H]** Bei `|P_c| = 6` sind die Nichtnullwerte `H ∖ {0, d}` mit `H = J(A) ⊂ K`, `dim H = 3`. Bei `k ≤ 4`: `dim(H₁ ∩ H₂) ≥ 2`, also mindestens drei gemeinsame Nichtnullwerte, und nach Wegnahme von `d₁, d₂` bleibt einer, gegen `f₁ ≤ 1` (über verschiedene Farben gelesen, wie in AGU §2 angegeben, [Ü]). **Trägt.**

### 1.4 Nebenbefund: AGU Satz 2 (2), (3) bei u = 0

**[H]** AG2 §2 korrigiert AGU Satz 2: Lemma S begrenzt `b_in = b′_in − ρ′_in`, nicht `b′_in`. AG2 repariert nur Satz 2 (1) und verweist für `ρ′ = 2` bei `u = 1, 2` auf T1. AGU beansprucht Satz 2 (2), (3) aber für **alle** `u ∈ {0, 1, 2}` (AGU §1, Zeilen 21–22). Bei `u = 0` bleibt dieselbe Lücke offen:
- (2) `ρ′ = 2, κ₀ = 15`: `dim J′ = 13`, `dim ker T = 2` gibt `b′_in − j = 13`. Neben `j = 14, b′_in = 27` ist `j = 13, b′_in = 26, ρ′_in = 2, b_in = 24 = f₁₃` mit Lemma S verträglich. Bei `ρ′ = (1,1,0)` gibt dann `dim L_c ≤ 15 − (10 − 1) = 6` gegen `dim L_c ≥ 5` keinen Widerspruch mehr.
- (3) Ebenso bei `κ₀ = 14` (`j = 13, b′_in = 26, b_in = 24`).

Folgen: keine, soweit ich sehe. AG1 und AGE rechnen bei `u = 0` mit den OBU-Schranken `κ₀ ≤ 12, 14, 15` (`need = 5, 3, 2`), nicht mit Satz 2. Die Zeilen in AGU §1 sollten auf `u ∈ {1, 2}` (über T1 bzw. AG2) eingeschränkt werden.

## 2. (b) AG2: Satz P und Satz 3

### 2.1 Satz P

**[H]** Rahmen: Für `K_c = {0}` hat jedes aktive Produkt mit Label `a` in Farbe `c` eine reine Komponente `ℓ ⊗ v ≡ u_{a,c} (mod B_c)`, mit `u_{a,c}` linear in `a` (Labelkorrektur durch die Referenzen, die selbst besetzt sind).
- **(P-a), (P-b):** Bild in `A ⊗ (Ŵ_c/W_c)` ist `q_a ⊗ v̄_a`, Rang eins, daher eindeutiger Punkt; bei `t_c = 1` ist `v̄_a = v̄`. Die Summenregel gibt `q₁ = q₂` bzw. `q₁ + q₂ + q₃ = 0`, und `q_a ≠ q_b` folgt aus `a + b ∉ Q_c`. **Trägt.**
- **(P-c):** Der Beweis setzt `q₁ ⊗ v̄₁ + q₂ ⊗ v̄₂ = q₃ ⊗ v̄₃` an. Das braucht, dass **Label 3 besetzt** ist (sonst ist `u_{3,c}` nicht rein). Sind nur zwei Labels `a, b` besetzt, so ist `q_a ⊗ v̄_a + q_b ⊗ v̄_b` mit `q_a ≠ q_b` und unabhängigen `v̄_a, v̄_b` ein zulässiges Bild vom Rang zwei. Lineares Gegenbeispiel: `D_c = B_c + ⟨q₁ ⊗ v₁, q₂ ⊗ v₂⟩` mit `q₁ ≠ q₂`, `v₁, v₂` unabhängig modulo `W_c`, Label 3 in Farbe `c` unbesetzt; dann `t_c = 2`, `Q_c = {0}`, `K_c = {0}`. Gezeigt ist also nur: **Sind alle drei Labels besetzt, so `q₁ = q₂ = q₃`.** **Präzisierung nötig.**
- **(P-d):** Zerlegung `(A ⊗ W_c)/B_c = ⊕_r (A/⟨r⟩) ⊗ W_{c,r}` bei `β_c = w_c` nachvollzogen. Damit `u_b ≡ p₁ ⊗ w_b` mit `w_b ∈ W_{c,p₁+p₂} ∖ {0}`, und `u_b ≡ q ⊗ s` mit `s ∈ W_c` (weil `b ∈ Q_c`). Projektion auf den Summanden `r = p₁ + p₂` gibt `q̄ = p̄₁ ≠ 0`. **Trägt.**
- **(P-e):** Isolierte `r_a` sind unmöglich, also `r₁ = r₂ = r₃`. Im Quotienten `A/⟨r⟩` ist die Aufteilung 2+1 unmöglich (`w₃ = 0`). **Trägt.**

### 2.2 Wirkung der (P-c)-Präzisierung auf die Programme

**[N]** `t1_satzp.cpp` wendet (P-c) als „alle besetzten Labels teilen einen Punkt“ an, in der Referenz-Vorprüfung (`max_active_satzp`) und im DFS (`check_satzp_rec`), also schon bei zwei Labels. `verify_u2_th4.py` tut es in `ref_ok` (`t[c] == 2 and r1[c] != r2[c]`). Ich habe beide Stellen auf die bewiesene Fassung abgeschwächt (nur wenn alle drei Labels besetzt sind) und neu gerechnet:
- `feed_t1_p.py 1 | t1_satzp` und `feed_t1_p.py 2 | t1_satzp`: Zusammenfassungen und Überlebendenlisten **byteweise gleich** zur Originalfassung (`20 952` bzw. `2 805` Überlebende), die Originalfassung gleich `ref/t1p_u1.txt`, `ref/t1p_u2.txt`.
- `verify_u2_th4.py` mit abgeschwächtem `ref_ok`: Ausgabe **byteweise gleich** `ref/u2_th4.txt` (`rho1_pure_max=6`, `rowB_surviving=0`).

Damit hängen die Register von AG2 (und alles, was darauf aufbaut) nicht an der unbewiesenen Zweilabel-Fassung. Die Programme sollten trotzdem auf die bewiesene Fassung umgestellt werden.

### 2.3 Satz 3, Fall A: `n = (3, 3, 3)`, `m ∈ {9, 10}`

**[H]** Schritt für Schritt nachvollzogen:
- `Σ_c dim L_c = 39 − 26 = 13` braucht `G′_in = G′` farbweise (`G′_in = ⊕ W′^{in}_{c,p}`). `L₀ ∩ L₁ ∩ L₂ = ker T`. `K_loc = (L₀,0) + (0,L₁) + diag(L₂)` hat Dimension `13 − 1 = 12`, und `dim ker Φ = 26 − 14` (j = 14), also `ker Φ = K_loc`. ✓
- `n_c(M) ≥ 3`: Durch zwei Punkte gehen höchstens fünf Fano-Geraden (Satz D: mindestens sechs). ✓ `dim L₂ ≤ 13 − 10 = 3` aus Hilfssatz 1. Gleichheit gibt `β₂ = 9, w₂ = 7, t₂ = 2, j₂ = 0`, `K₂ = {0}` (`δ₂ ≥ t₂ = 2`). ✓
- Schritt 4: Ein Punkt `p ∉ P₂(M)` kann keinen Index aus `supp(M)` tragen. Daher werden alle Punkte von `P₂ ∖ P₂(M)` (mindestens drei nach Hilfssatz 2) von `E_out` bedeckt, und `13 − m ≥ 3`. `|S₂| ≥ 2` gilt für jede Verteilung (auch wenn ein vierter `E_out`-Index auf einem Punkt von `P₂(M)` liegt, was das Programm nicht eigens aufführt; es ändert nichts). Die Konstruktion `r_α`, `(r_α, r_α) ∈ ker Φ = K_loc`, `(v_α)_i = α · r_i` auf `S₂` ist richtig, ebenso `e_c ≥ 2` und daraus `n = (3,3,3)`. ✓
- Schritt 5 **[N]**: `verify_rho1_k13.py` neu ausgeführt, byteweise gleich `ref/rho1_k13.txt` (`m = 9`: 0/720, `m = 10`: 0/2268 bestehen das rohe K4). Die Übertragung „lineare Abhängigkeit im universellen Quotienten bleibt in X erhalten“ geht in die richtige Richtung. K4 selbst ist [Ü].
- Kleinigkeit: In der Lemma-S-Liste von `ref/rho1_k13.txt` steht zusätzlich `(14, 26, 0, 26, 1)`. Bei `G′_in = G′` ist `ρ′_in = 1` erzwungen; die Zeile ist leer und schadet nicht.

Fall B (`j = 13`) über `Q_z`: Die Zerlegung `X = X_in ⊕ ⟨z⟩` gilt mit derselben Begründung auch bei `ρ′ = 1`. `verify_qz_s1.py` hängt nur an der Referenzlage. Mit K6 genügt „lösbar in ⟨z⟩“: Jedes Nicht-Referenz-Aktive muss die z-Komponente von (L) erfüllen. **Trägt.**

Urteil (b): Satz P **trägt mit Präzisierung** ((P-c) nur bei drei besetzten Labels, ohne Wirkung auf die Zahlen); Satz 3 Fall A **trägt**.

## 3. (c) AGRN: KMC-f und UC1–UC3

**[H]** KMC-f, Schritte 1–5:
1. (KMC) aus H5NB §4 [Ü].
2. `f ⊗ id` bildet `A ⊗ C₀` auf `C₀` ab. ✓
3. `a ⊗ x = u + d` mit `x ∈ f(U_C) ⊆ C₀`, `u ∈ U`, `d ∈ Δ_f ⊆ A ⊗ C`: `u ∈ U ∩ (A ⊗ C) = U_C`, und `d = a ⊗ x − u ∈ A ⊗ C₀`, weil `U_C ⊆ A ⊗ (C ∩ N)`. ✓
4. und 5. ✓; `dim U_C ≤ 3 r_max + 2` aus `v ≥ 4 − r_max`. ✓

**Präzisierung:** „für jeden Zwischenraum C₀“ ist zu stark formuliert. Bewiesen ist die Ungleichung für den wirklichen Raum `C₀ = C ∩ N` (und, wegen Schritt 3, für jedes `C₀ ⊇ C ∩ N`). Das Programm prüft alle `C₀` mit `V_vis + J ⊆ C₀ ⊆ C`, darunter den wirklichen. Als Ausschlusstest ist das richtig.

**Monotonie [H], [N]:** Der Test nur auf inklusionsmaximalen Auswahlen ist erlaubt, wenn auch die zulässigen `C₀` nicht von der Auswahl abhängen. Das habe ich im Code geprüft: `V_vis` kommt aus `vvis_refs(Sb, refs, n)` (ONB `kmc.py`), also **nur aus den Referenzen**, die sicher aktiv sind; `kmcf_n23.cpp` liest es je Maske, nicht je Auswahl. Damit wachsen nur `Δ`, `Δ_f`, `S_f`, und die Monotonie gilt. (OBU T4 mit gemischten Termen der Auswahl in `V_vis` war gerade deshalb nicht monoton; AGRN benutzt diese Fassung nicht.)

**UC1–UC3 bei n = 2, dim J = 1 [H]:** UC1 folgt aus Schritt 3 mit `C₀ = C`. UC2, `C ⊆ N` und UC3 sind die H5NB-§4.1-Bausteine, deren Herleitung nicht an `dim C = 2` hängt [Ü für den Rahmen]. `uc123_n2.cpp` nimmt nur Typen mit `dim(V_vis mod J) = 3`, also `C₀ = C`. Die Begründung „`kmcf_n23` lässt nichts anderes durch“ ist durch `ref/kmcf_n2.txt` (`by_dJ = (0, 2772, 0)`) gedeckt.

**Vollständigkeit der U_C-Aufzählung [H]:** Ich habe `exists_uc123_dim3` gelesen. `W = f₀(U_C)` läuft über alle Unterräume von `C`; `U_C ⊆ H = A ⊗ W + ker f₀ ⊗ C` ist richtig; die Schranken für `dK₀` (`A ⊗ W ⊆ U_C + (Δ_{f₀} ∩ H)`, modulares Gesetz) und für `dQ` sind notwendig; `U = K₀ ⊕ π(U)` mit `π(U) ⊆ span(comp)` erfasst jedes `U ⊇ K₀` in `H`. Der Sonderfall `dW = 2, dim Δ_{f₀} = 1` (`U_C ⊆ A ⊗ W`, Dimension 5) folgt aus `6 ≤ dim(U_C + Δ_{f₀}) ≤ 6`. Keine Lücke gefunden.

**[N]** `run.sh` von AGRN: Rückgabecode 0, `1 min 47,6 s`, alle Referenzen byteweise gleich.

Urteil (c): **trägt mit Präzisierung** (Lesart von C₀).

## 4. (d) AG1: gekoppelte Bildraumhebung für H6

**[H]** Ich habe `coupled_u1_n1.cpp` (`normal_check_h`, Hauptschleife) Zeile für Zeile gegen `chatgpt-14-3-h5-nichtbinaer/src/plane.py` (`normal_check`, `Yspan`, `product`) gelegt:
- **β = 25:** `pure-price` verlangt `≥ 25 − 3k` statt `24 − 3k`. Begründung: `B^E` ist direkt von Dimension `β = 25`, `(id ⊗ ℰ)(B^E) ⊆ span{p ⊗ p ⊗ ν : p ⊗ ν ∈ U}` wegen Ausrichtung, Kern `B^E ∩ A ⊗ K` von Dimension `≤ 3k`. `pure-width` aus `Σ W_c = X` (`β ≥ 25 > f₁₃`, H6 §1). ✓
- **|Ω| = 18:** `omega = 18 = 17 + u` wie in `plane.py`. ✓ Der Zusatztest `rank(wd) ≤ 17 + u − 3(h − d)` aus `plane()` und der Test `normal-one` aus `plane.py` fehlen in AG1. Das lockert nur. ✓
- **Y-Referenz:** In H6 bei `u = 1` gibt es genau eine aktive Y (`a_Y = 2π′ − u − dΩ − qΩ = 1`), die Referenz. `placeY` und die Lösung der beiden sichtbaren Keilgleichungen sind wörtlich `Yspan`. ✓
- **Scherungsquotient [H]:** `U` ist durch `U_C` und eine lineare Abbildung `λ: N/C → S_L` bestimmt. Die Gruppe der Automorphismen von `N`, die `C` punktweise festlassen (Scherungen ⋊ `GL(N/C)`), lässt alle Daten fest (`Δ_f`, `N_b`, Y-Keile liegen in `A ⊗ C`; reine Bilder und τ sind äquivariant). Bis auf diese Gruppe ist `λ` durch sein Bild `T` bestimmt. Die Hebung „Basis von `T` heben, übrige Richtungen auf null“ ist also vollständig, mit `t ≤ min(v, dim S_L/Sch)`. ✓
- **Brent-Bildspann:** Produktkodierung `(p,q) ⊗ (x,y) ↦ (p⊗x | p⊗y | q⊗x | q⊗y)` und `τ(a ⊗ x) = (a,0)⊗(0,x) + (0,a)⊗(x,0)` (Blöcke 1 und 2) stimmen mit `plane.py` und OTZ §1 überein. Die Familien (reine Bilder in allen drei Farben, Y affin, inaktive Ω über `P_p ∩ P_q`, aktive Ω affin über `vs_k`) sind dieselben, und zwar maximal. Eine Obermenge der wirklichen Produkte macht den Test nur schwächer. ✓
- **Muster:** `k ≤ 3 = 2 + u`, `v ∈ {3, 4}`, `F`-Rang `≥ 2` bei `v = 3` (OBU: `3 − u`). ✓ `LIMIT` zählt als überlebend. ✓

Nicht von mir geprüft [Ü]: der H5NB-§5-Rahmen selbst (dass die maximale Bildfamilie τ(A ⊗ U) enthalten muss, die binäre Behandlung von `U ⊆ A ⊗ N`, UC2/UC3). AG1 überträgt ihn richtig. Ob er selbst trägt, ist eine Frage an H5NB.

**[N]** `run.sh` von AG1: Rückgabecode 0, `4 min 10,6 s`, alle Referenzen byteweise gleich.

Urteil (d): **trägt**.

## 5. (e) AGE: Reinheitsprojektion, D1, Anschluss an OTZ

### 5.1 Reinheitsprojektion §2.1

**[H]** Für `ν = c + ν′` (`c ∈ C`, `ν′` im Komplement) liegt `p ⊗ ν` genau dann in `U`, wenn `λ(ν̄)(p) ∈ (p ⊗ C + U_C)/U_C`, also `λ(ν̄) ∈ R_p`. `R_p` ist ein Unterraum und scherungsinvariant. Mit `V_p := λ⁻¹(T ∩ R_p) ⊇ ker λ` ist `π(pure(U)) = Σ_p p ⊗ V_p`. Anwenden von `id ⊗ λ` zeigt: `Σ_p p ⊗ V_p = A ⊗ (N/C)` gilt **genau dann**, wenn `Σ_p p ⊗ (T ∩ R_p) = A ⊗ T`. Rückrichtung: `A ⊗ ker λ ⊆ Σ p ⊗ V_p`. Die Bedingung ist also notwendig und hinreichend für `pure-width` modulo `U_C`; `T ≤ S_pure_all` ist eine notwendige Folge. Dass AGE die falsche Abkürzung „`U_C` rein“ verworfen hat, ist richtig: `pure(U) = U` verlangt nicht `pure(U_C) = U_C`. **Trägt.**

### 5.2 D1 §3

**[H]** Schritte 1–4 nachvollzogen:
1. `V = B + ⟨Π(b_{Y₁}), Π(b_{Y₂})⟩` und alle Farbkomponenten einer Y am Punkt `P` haben linken Faktor `P` oder `0`. ✓
2. `W_out = X`: Für jedes Produkt `b ∈ 𝔅` liegt `Π(b)_c` in `D_c`, und `f(D_c) = f(B_c)`. Die vier Fälle stimmen. `π(τ(a ⊗ z)) = (1,0)⊗(0,z̄) + (0,1)⊗(z̄,0)` stimmt. **Präzisierung:** Der Schluss `π(R) = 0` braucht, dass `R` der **Spann von 𝔅** ist und dass `τ(E) ⊆ R` die Brent-Bedingung (R1) aus OTZ §1 ist. Liest man `R = Π⁻¹(V)` wie in H6 §1, so ist `τ(E) ⊆ R` trivial, und `π(R) = 0` folgt erst aus `R = span 𝔅`. Das ist wieder (R1), denn `dim span 𝔅 ≤ 69 = 27 + 42`. In beiden Lesarten trägt der Schritt, aber der Eingang ist (R1), nicht die Definition von `R`.
3. Ausrichtung reiner Pfade über die Linearität der Keilsumme auf `R` und `H_v` (OTZ §1). Das ist richtig und für **jeden** reinen Pfad in `B_c` sogar kürzer als OBU Lemma A. ✓
4. `f(B_c)` wird von den `w` mit `r ⊗ w` reiner Pfad, `f(r) = 1` aufgespannt. `ℰ(w) = r ⊗ α_w ∈ A ⊗ f(U)`, also `U ⊆ A ⊗ f(U)` und `f(U) = N`. KM.1 aus OTZ §2.3 ist wörtlich `A ⊗ M_f ⊆ U + Δ_f` mit `M_f = φ_f(X) = f(U)`. Schnitt mit `A ⊗ C` nach dem modularen Gesetz (`Δ_f ⊆ A ⊗ C`). ✓

Anschluss an die Programme [H]: OTZ bildet `Δ_f` aus **allen** nicht ausgerichteten Ω mit `⟨p, q⟩ ⊄ ker f`. Im Code wird es aus den Schlüsseln der maximalen Auswahl gebildet. Das ist eine Obermenge der wirklichen aktiven Schlüssel. Inaktive Ω sind ausgerichtet (`N_b = 0`) und tragen nichts bei. Größeres `Δ_f` macht D1 schwächer. ✓ Die `u = 1`-Bemerkung (`P ∈ ⟨Q₀, Q₁⟩`) folgt mit demselben Beweis, weil die Ω-Referenz die zweite Basisklasse von `D` liefert. ✓

**Zwei Mängel ohne Wirkung auf Ergebnisse:**
- **Die „Korrektur“ der OTZ-Gewichte ist falsch.** AGE §3 schreibt, die richtigen Gewichte seien `λ = (z + z², 1 + z, z)`, „nicht `(1 + z, z + z², z)` wie in OTZ §1“. Die Bedingung `ε₀ + ε₁ + ε₂ = 0` ist symmetrisch in `λ₀, λ₁`, also erfüllen beide Reihenfolgen sie. **[N]** Über `GF(256)` nachgerechnet, mit der Reduktion `0x11b` wie in `verify_d1_h6.py`: Mit OTZs Reihenfolge ist `ε₀ + ε₁ + ε₂ = 0` für alle 254 Werte `z ∉ {0, 1}`. OTZ §1 ist also nicht falsch.
- **`verify_d1_h6.py` ist kein Nachweis von D1.** `test_pure_alignment` prüft nur Identitäten, die nach Konstruktion gelten (τ-Blöcke heben sich auf, `λ₀ · x = 0 ⟺ x = 0`). `test_wout_identity` prüft die Vierfallunterscheidung mit Wahrheitswerten. Das „Gegenmodell“ ist ein Spielmodell mit `X = F₂²` und kein Modell der Lage. D1 trägt durch die Prosa (oben nachvollzogen), nicht durch das Programm. Die Kennzeichnung „[H], [N]“ in AGE §1 Zeile „Teil 2“ sollte „[H]“ heißen.

Urteil (e): §2.1 **trägt**; §3 **trägt mit Präzisierung** ((R1) als Eingang benennen, Gewichtsbemerkung streichen, [N] für D1 zurücknehmen).

## 6. (f) Kodierung: was ich geprüft habe

**[N]** Alle Läufe auf zwei Kernen (`taskset -c 0,1`), jedes `run.sh` unverändert aus dem Repo:

| Ordner | Rückgabecode | Wandzeit |
|---|---:|---|
| `antigravity-14-3-h6-rho-null/` (AGRN) | 0 | 1 min 47,6 s |
| `antigravity-14-3-h6-n-eins/` (AG1) | 0 | 4 min 10,6 s |
| `antigravity-14-3-h6-endrest/` (AGE) | 0 | 3 min 38,0 s |
| `antigravity-14-3-h6-u-eins-zwei-rest/` (AG2) | 0 | 2 min 23,3 s |
| `antigravity-14-3-h6-u-eins-zwei/` (AGU, ohne `FULL=1`) | 0 | 7 min 22,2 s |

Gezielte Stichproben:
1. **(P-c) abgeschwächt** in `t1_satzp.cpp` (beide Stellen) und `verify_u2_th4.py` (`ref_ok`): keine Zahl ändert sich (§2.2).
2. **`verify_rho1_k13.py`** neu: byteweise gleich `ref/rho1_k13.txt`.
3. **KMC-f-Monotonie:** `V_vis` stammt nur aus den Referenzen (`vvis_refs`), §3.
4. **`uc123_n2.cpp`:** Vollständigkeit der `U_C`-Aufzählung gelesen (§3), `assert(skipped_big == 0)` vorhanden.
5. **Brent-Bildspann (`coupled_u1_n1.cpp`):** Gleichlauf mit `plane.py`, Produkt- und τ-Kodierung, Parameter `25 − 3k` und `omega = 18`, Hebung über `qbasis` mit `t ≤ min(v, dim)`, `LIMIT` zählt als überlebend (§4). AGE benutzt dieselbe Funktion für `u = 0` (zwei Y-Referenzen); diese Fassung habe ich nur über `run.sh` geprüft, nicht Zeile für Zeile.
6. **OTZ-Gewichte** über `GF(256)` (§5.2).

Nicht geprüft: die vollen `37 396`-Modell-Läufe von AGU (`FULL=1`), die AGE-Läufe mit `max_exam = 50 000` außerhalb von `run.sh`, die Inaktivmodelle aus OST.

Zur Hauptlast: Der Brent-Bildspann ist in AG1 und AGE der einzige Test, der `θ = 3, n = 1` (AG1) und `(2,3,3)`/`(1,4,1)` (AGE) leert; die Gegenproben `--no-brent` zeigen das. Seine Kodierung ist richtig übertragen. Ob er als notwendige Bedingung gilt, entscheidet H5NB §5 (siehe §7, Punkt 3).

## 7. Teil 2: Was sich ergibt (vermutet)

1. **[V] AG2s `r_α`-Konstruktion für Hängestelle (b) in `opus-14-3-h6-rho-eins-rest.md` §9.** AG2 Satz 3 Schritt 4 erzeugt aus einer Punktrelation `Σ p ⊗ w_p = 0` für jede Form `α` den Vektor `(r_α, r_α) ∈ ker Φ`. Bei `ker Φ = K_loc` (Dimensionszählung `13 − dim ker T = 26 − j`) liefert das Elemente von `L₀ ∩ L₁` mit vorgeschriebenen Koordinaten auf Einzelindizes. Hängestelle (b) sucht in Fall I gerade ein Element von `K ∖ K_loc` bzw. eine Aussage über `R_{α₀}` mit `α₀ ∉ ker r̄`. Die Dimensionszählung `dim K_loc = Σ dim L_c − dim ker T` gegen `dim ker Φ = 2κ₀ − j` sagt, wann `K = K_loc` erzwungen ist. Dann trägt AG2s Argument unverändert, und die Einzelindex-Bedingung `|S₂| ≥ 2` könnte die Fälle `r = 0` mit `j = 14` erledigen.
2. **[V] Hilfssätze 2 und 3 für die Gleichheitsfälle von Lemma S (Hängestelle (a)).** In den offenen Fällen mit `slackS = 0` ist `B_in` extremal (`b = f_j`). Hilfssatz 2 sagt: Eine Punktrelation belegt mindestens sechs Punktgruppen einer Farbe mit Nichtnullwerten, bei `α = 0` auf einer affinen Ebene `H ∖ {0, d}` in `K`. Hilfssatz 3 verbietet zwei solche in verschiedenen Farben bei `k ≤ 4`. Wenn die extremalen Räume reiner Tensoren für `f_j = 2j − 1` punktdirekt sind (jede Gruppe höchstens zwei Dimensionen, wenige Punkte), widerspricht das sechs belegten Gruppen. Der nächste Schritt wäre, die Herleitung von `f_j` in `opus-14-3-kappa.md` auf eine Struktur der Gleichheitsfälle zu lesen.
3. **[V] Nächste Frage: H5NB §5 gegenlesen.** Mit (d) und (e) liegt die Hauptlast von AG1 und AGE nicht mehr bei der Übertragung, sondern beim H5NB-§5-Rahmen: dass die maximale Bildfamilie `τ(A ⊗ U)` enthalten muss, wenn `U` als binärer Teilraum von `A ⊗ N` behandelt wird, mit `ℰ` über `F = F₂(z)`. Eine eigene Gegenlesung dieses Rahmens würde AG1, AGE und die `u = 0`-Ergebnisse zugleich absichern. Daneben lohnt bei `u = 0` mit verschiedenen Y-Punkten ein Lauf von `verify_qz_s1.py` für `s_* = 1, j = 13`. AGU hat nur gleiche Y-Punkte gerechnet (`0/126`), und die Zeilen mit `j = 13` in `opus-14-3-h6-rho-eins-rest.md` §9 haben genau einen fehlenden reinen Pfad.

## 8. Offenlegung und Verbrauch

- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 5 und 11.1, Gliederung), `STATUS.md` (Anfang), `LOG.md` (Ende), der Auftrag; AGU, AG2, AGRN, AG1, AGE vollständig; OBU vollständig; H6 §1 und §7; H5NB §4 und §5; OTZ §§1–2; `opus-14-3-h6-rho-eins-rest.md` §9. Programme: `t1_satzp.cpp`, `verify_u2_th4.py`, `verify_rho1_k13.py` (nur ausgeführt), `kmcf_n23.cpp`, `uc123_n2.cpp`, ONB `kmc.py` (Ausschnitt), `coupled_u1_n1.cpp`, H5NB `plane.py` (Ausschnitt), `verify_d1_h6.py`, `gen.py` (Ausschnitt).
- Nicht gelesen: OST, ONB-Bericht, OHR, OPR, die u = 0-Programme von AG1 und AGE im Einzelnen.
- Eingeblendete Prüfurteile oder Projektgedächtnis: keine. Die LOG-Einträge zu den PRs #2166 bis #2175 nennen nur Inhalte, keine Urteile; der Auftrag nennt AGU bis AGE „nicht gegengelesen“.
- Keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit: fünf `run.sh` und die Abschwächungsläufe, jeder Einzellauf unter 30 Minuten, zusammen etwa 22 Minuten Wandzeit auf zwei Kernen.
- Rechenläufe im Arbeitsordner der Sitzung, nicht im Repo; die abgeschwächten Programmfassungen sind nicht abgelegt. Sie entstehen aus den Originalen durch zwei Ersetzungen in `t1_satzp.cpp` (Zweig `tc == 2 && qpop == 1` im DFS und in der Referenz-Vorprüfung: Vergleich nur bei `q[1] && q[2] && q[3]`) und eine in `verify_u2_th4.py` (Zeile `if t[c] == 2 and r1[c] != r2[c]: return False` entfernt).
