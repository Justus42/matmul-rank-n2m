Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,6⟩ und ⟨4,2,7⟩: Übertragung der gesättigten Muster auf die Gruppe SAT2 (Opus)

Auftrag: `erkundung/n2n/auftrag-opus-4m-m6-m7-sat2.md`.

## 0. Ergebnis

**hergeleitet (relativ zu den in §1 genannten Eingängen).** Alle 34 Zustände der Gruppe SAT2 fallen: 14 bei m = 6 (Länge 38), 20 bei m = 7 (Länge 44). In jedem Zustand gilt Δ = υ = 2, also tragen beide Sättigungen. Die Muster aus A8-3, A8-4, A9-3 und A9-4 übertragen sich, und zwar so:

| Muster | m = 6 | m = 7 |
|---|---|---|
| Kette, κ = 2, K7-Ende | (3,3,7,1,1): 3 Zustände, **Ende angepasst** (§4.1) | (3,3,7,1,2): 2 Zustände, wörtlich |
| KL, κ = 1, KQ gegen W2 | (3,4,8,1,1): 2; (4,7,11,1,0): 3, **n = 4 und s = 0 neu** (§4.2) | (3,4,8,1,2): 2; (4,7,11,1,1): 2 |
| KL, κ = 0, H′ injektiv, P5 | – | (3,5,9,1,2): 2 |
| SL (j = 1), Gerade und Ebene | (3,4,8,1,2): 2; (3,5,9,1,2): 2 | (3,5,9,1,3): 2; (4,7,11,1,2): 2; (4,8,12,1,2): 2 |
| Bildebene, δ = 2 | (3,5,9,2,0): 2 | (3,5,9,2,0): 2; (3,5,9,2,1): 2; (4,8,12,2,0): 2 |

Bei 28 Zuständen trägt das Argument wörtlich: Es kommen nur Zahlen vor, die in A8/A9 schon in derselben Rolle auftreten. An zwei Stellen trägt es nicht wörtlich. Dort schreibe ich den geänderten Schritt aus (§4):

1. **m = 6, (3,3,7,1,1), Kette [7, 5, 3].** Hier greift K7 am Kettenende nicht, wie es in A8/A9 steht. Der Grund: E₃ ist höchstens eine Gerade, und W2 darf bei d = 1 nicht angewandt werden. Der Endschritt „K7 mit Koordinate“ trägt aber eine Stufe höher, auf E₀ (Dimension 7) mit E₂ ∩ B (Dimension 2). Unabhängig davon passt die Kurzkettenbarriere aus A8-3 §6.2 genau, denn ihre Voraussetzungen dim E₁ = 5, dim E₂ = 3 sind hier erfüllt.
2. **m = 6, (4,7,11,1,0).** Die Kette beginnt mit n = dim E₁ = 4. Das ist kleiner als jeder Wert in A8/A9, dort ist n ≥ 5. Außerdem ist s = 0, was in A8/A9 bei keiner Kette vorkommt. Der Widerspruch zwischen KQ und W2 trägt trotzdem, denn W2 wird bei d = 3 angewandt, und kein Schritt benutzt s.

**Keinen Zustand verschiebe ich nach SAT2-open.** Die Gruppe SAT2-open der Vorsortierung bleibt unverändert (§6).

**offen.** Das ist keine Prüfung nach Abschnitt 5 des Protokolls und kein Ausschluss ganzer Profile. Bei (3,3,7,1,1) und (4,7,11,1,0) mit m = 6 gibt es außerdem Zustände mit Δ = 1. Sie gehören nicht zu SAT2 und sind hier nicht behandelt (§6).

## 1. Lesestand, Eingänge, Notation

**übernommen (Git).** Die Auftragsdatei kam mit `bf0debbd5534e1b6cbe3de8a6397f2b0b6cfe1ed` ins Repo („Eintrag Neon-Lesung und Vorsortierung; Auftraege m = 6, 7“). Der erste Commit auf der ersten Elternlinie von `main`, der sie enthält, ist `ebfd77d1dc667b065d3607f30b0732baaf0480ea` (Merge #1342). Das ist mein Lesestand, und der Arbeitszweig geht von ihm ab.

**übernommen (gelesen).**

- `CLAUDE.md`;
- die Vorsortierung `opus-vorsortierung-4m-m6-m7.md` ganz, dazu ihre Ausgabe `opus-vorsortierung-4m-m6-m7/ausgabe.txt` mit den Zeilen der 16 SAT2-Profile;
- `opus-restlisten-4m-klein.md`, §§0–1, 3–6;
- A8-3 (`chatgpt-4m-paket-a8-3.md`) ganz;
- A8-4 (`chatgpt-4m-paket-a8-4.md`) ganz;
- A9-3 (`chatgpt-4m-paket-a9-3.md`), §§2–7;
- A9-4 (`chatgpt-4m-paket-a9-4.md`), §§3–4;
- `chatgpt-n4-beweisfassung.md`, §§3.3–3.4 (I1, P7, P_s);
- die Gliederungen von `chatgpt-4212-rest.md`, `chatgpt-4210-rest6-kopplung.md` und `opus-gegenlesung-4210-rest6.md`;
- `opus-gegenlesung-4m-m8.md`, §0 und die Stellen zu A8-3 und A8-4;
- `opus-gegenlesung-4m-m9.md`, die Übersicht und die Stellen zu A9-3 und A9-4.

Unter `versuche/` habe ich die Dateinamen durchgesehen. Keiner betrifft gesättigte Zustände mit Schlupf 2; die vorhandenen `V-R4M*` gehören zu Δ ≤ 1. Prüfvermerke habe ich nicht gelesen. Aus dem Projektgedächtnis war nichts eingeblendet.

**übernommen (Eingänge, nicht neu hergeleitet).** Folgendes übernehme ich ohne eigene Herleitung:

- die Normalform über F = k(z), (SN) und die Brent-Gleichungen B4;
- die Familienzählung mit SB, Lemma 2 und PZ+;
- die Zustandslisten der Vorsortierung;
- KL, H′, R3, DM, PW, UP, KQ, W, W2, K7 und SL (4212 §4, Rest6);
- die Bildebene mit Blocklemma (4212 §5);
- P5 bzw. P_s (n4-Beweisfassung §3.4);
- den linearen Kneser-Satz in der Form von Rest6 §2.8.

Die vier Pakete A8-3, A8-4, A9-3 und A9-4 sind in `opus-gegenlesung-4m-m8.md` und `opus-gegenlesung-4m-m9.md` gegengelesen. Dort heißt es „trägt“; das gilt auch für die Kurzkettenbarriere (A8-3 §6.2, Prüfpunkt 8 der m = 8-Gegenlesung). Ein Prüfvermerk nach Abschnitt 5 des Protokolls ist das nicht.

**Notation** wie in A8-3 und A9-3: Profil (ρ, l, h, δ, s), j = m − s − ρ, υ = l + 6 − h, κ = 3ρ − h, λ = m + 2 − l. Zustand (Δ, γ, ε) wie in der Vorsortierung. r = 6m + 2, dim 𝒦 = 2m + 2, dim 𝒩 = 4m, dim P = m + l, dim D^∨ = m + l − 2 (bei Δ = 2). Konduktoren: E₀ = (P : A), E_{i+1} = (E_i : A), c = dim E₀ − m, n = dim E₁.

## 2. Die m-allgemeine Form der benutzten Schritte

**hergeleitet (Nachrechnung der Pakete mit m als Parameter).** Ich gehe die Schritte der Pakete einzeln durch. In jedem kommt m nur als Dimension vor. Keiner braucht m ≥ 8 oder einen festen Wert von m. Die Pakete selbst sagen das auch, bei K7 (A9-3 §4.3), bei P5 (A9-3 §5) und bei KL (A9-3 §3).

### 2.1 Sättigung

Bei Δ = υ = 2 ist η₁ = η₂ = 0. Daraus folgt

  AP/P ≅ L³/im H,  A ⊗ (𝒦/P) ≅ A𝒦/AP.  (SAT)

Das gilt für jedes γ, also für alle Zustände (2, γ, ε) eines Profils gemeinsam (A8-3 §2, A9-3 §2, A8-4 §2). Deshalb behandeln die Tabellen in §3 alle Δ = 2-Zustände eines Profils mit einem einzigen Ansatz.

### 2.2 Konduktorbilanz bei einer gemeinsamen Bildgeraden (KL mit j = 2, SL-Gerade)

Quelle: A8-3 §§3.1–3.3, A9-3 §§3–4.1, 4212 §§4.1–4.2.

- **H′.** C³ ⊆ im H. Daraus rk H′ = h − 3 und dim ker H′ = κ = 3ρ − h.
- **R3.** ⌈(l − ρ)/2⌉ ≤ d_pair ≤ l − 2ρ + 3 (mit h = l + 4).
- **DM_m.** Aus SAT folgt d_M = r − dim M𝒦 mit dim M𝒦 = dim P + dim MP/P + 3λ und dim MP/P = 2l − h + ρ + d_pair. Damit

  d_M = (m + l − 2) + λ + (l − ρ − d_pair) = 2m + l − ρ − d_pair.

  Ist R3 scharf, gilt d_M = 2m + ρ − 3.
- **PW_m.** Es ist dim 𝒦/E₀ = dim E₀^⊥/𝒩 = m + 2 − c, und es folgt (m + c − z_M) + (4m − d_M) ≤ 2(m + 2 − c), also

  d_M + z_M ≥ 3m − 4 + 3c.
- **UP_m.** z_M ≤ dim Z_x ≤ m − ρ + 2c.

Zusammen ergibt das 2m + ρ − 3 + m − ρ + 2c ≥ 3m − 4 + 3c, also c ≤ 1. Mit c ≥ 1 folgt c = 1, und überall gilt Gleichheit:

  dim E₀ = m + 1,  n = dim E₁ = m − ρ + 2,  dim(E₁ ∩ B) = n − 1 = s + dim U_C.

Hier ist dim U_C = 3 bei j = 2 und 2 bei SL mit c′ = 1. Die Zahl d_M + n = 3m − 1 ist das m-Gegenstück zu „d_M + n = 23“ in A8-3 §3.3.

### 2.3 Kettenschritte

Quelle: A8-3 §4, A9-3 §§4.2–4.3, Rest6 §§2.5–2.8.

- **KQ.** dim E_i − dim E_{i+1} ≤ dim 𝒮_i. Dabei ist dim 𝒮₁ = κ, und dim 𝒮_i ≤ dim V_i, sobald ein Stern auf V_i injektiv ist.
- **W2.** Ist d = dim E_{i+1} ≥ 2, so gilt dim E_i ≥ d + 2. Bei Gleichheit ist dim(E_{i+1} ∩ B) = d − 1 und AE_{i+1} = E_i. W2 braucht nur dim A = 4, (SN) auf B und codim_{E₀} B = 1.
- **K7.** Ist 0 ≠ b ∈ B mit A²b ⊆ E₀, so gilt dim A²b ≥ 7. Der Beweis braucht nur dim A = 4, Kneser und (SN).
- **κ = 1.** KQ gibt dim E₂ ≥ n − 1. Ist n − 1 ≥ 2, gibt W2 dim E₂ ≤ n − 2. Das ist ein Widerspruch, sobald n ≥ 3.
- **κ = 2.** dim E₂ = n − 2 (W2 bei n − 2 ≥ 2). Auf V₂ ist ein Stern injektiv, und KQ gibt dim E₃ ≥ n − 4. W2 bei n − 4 ≥ 2 gibt dim E₃ = n − 4. Das Ende kommt über K7.

### 2.4 KL bzw. SL mit ker H′ = 0 und P5

Quelle: A8-3 §§3.1, 5; A9-3 §§3, 5, 6.

Ist ker H′ = 0, so liegen alle G_i(D) in U_C. Dann gilt p_* ≤ dim U_C ≤ 3, und P5 verlangt p_* ≥ 5 bei s ≥ 2. Bei der SL-Ebene (c′ = 2) ist ker H′ = 0, sobald ⌈(l − ρ)/2⌉ ≥ ρ − 2. Die zulässigen c′ bestimmt die Ungleichung l − ρ ≤ 2(ρ − c′).

### 2.5 Bildebene (δ = 2, j ≥ 3, l = 3ρ − 4, h = 3ρ)

Quelle: A8-4 §3, A9-4 §§3–4, 4212 §5.

- **Blockform.** dim N = j und dim U_C = j + 2. Die Quotientensterne gehen von U/U_C (Dimension ρ − 2) nach L/C (Dimension l − 2). H′ ist injektiv, und C³ ⊆ im H.
- **Paarzuwachs und DM_m.** d_pair = ρ − 2 und dim MP/P = 2l − h + 2ρ − 2. Daraus

  d_M = 2m + l − 2ρ + 2 = 2m + ρ − 2.
- **c = 2.** Aus PW_m und UP_m folgt c ≤ 2. Wegen C ⊆ E₀/B ist c ≥ 2, also c = 2.
- **Konduktoren.** dim E₀ = m + 2, dim E₁ = m − ρ + 4 und dim(E₁ ∩ B) = m − ρ + 2. Also hat E₁ ∩ B Kodimension 2 in E₁.
- **Widerspruch.** E₁ ist A-invariant (INV). Das Blocklemma liefert einen SN-Widerspruch, sobald dim E₁ ≥ 3.

## 3. Tabellen je Zustand

**hergeleitet (Zahlen aus dem Skript im Anhang, von Hand gegen §2 nachgerechnet).** Die Spalte „Zustände“ zählt die Zustände (2, γ, ε) aus `ausgabe.txt`. „Zwilling“ nennt den Fall in A8/A9 mit denselben Zahlen in derselben Rolle. Das Ergebnis heißt „fällt“, relativ zu den Eingängen aus §1.

### 3.1 m = 6 (r = 38, dim 𝒦 = 14, dim 𝒩 = 24): 14 Zustände

**Ketten und KL/SL-Geraden** (c = 1, dim E₀ = 7):

| Profil | Zustände | j | κ | λ | dim U′, dim L′ | R3 unten = oben = d_pair | DM: dim D^∨ + λ + (l − ρ − d_pair) = d_M | PW; UP | n; dim(E₁∩B) | Kette und Endwiderspruch | Quelle; Zwilling | Ergebnis |
|---|---|---:|---:|---:|---|---:|---|---|---|---|---|---|
| (3,3,7,1,1) | (2,0,2), (2,1,1), (2,2,0) | 2 | 2 | 5 | 2, 2 | 0 | 7 + 5 + 0 = 12 | 12 + z ≥ 14 + 3c; z ≤ 3 + 2c | 5; 4 | [7, 5, 3], dim(E₂∩B) = 2. K7 auf E₀: A²b = E₀ für alle 0 ≠ b ∈ E₂∩B, Koordinate gibt Widerspruch (§4.1) | A8-3 §§3–4 (Nr. 1, d_pair = 0), A9-3 §4.3 (Nr. 3); **Ende angepasst**; zusätzlich A8-3 §6.2 | fällt |
| (3,4,8,1,1) | (2,0,2), (2,1,1) | 2 | 1 | 4 | 2, 3 | 1 | 8 + 4 + 0 = 12 | wie oben | 5; 4 | KQ: dim E₂ ≥ 4; W2: dim E₂ ≤ 3 | A8-3 §4, κ = 1; Zwilling A8-3 Nr. 5 (n = 5) | fällt |
| (3,4,8,1,2), SL c′ = 1 | (2,0,2), (2,1,1) | 1 | 1 | 4 | 2, 3 | 1 | 8 + 4 + 0 = 12 | wie oben | 5; 4 | KQ: dim E₂ ≥ 4; W2: dim E₂ ≤ 3 | A8-3 §5 (Gerade), A9-3 §6.1; Zwilling A8-3 Nr. 11 | fällt (Zweig) |
| (4,7,11,1,0) | (2,0,2), (2,1,1), (2,2,0) | 2 | 1 | 1 | 3, 6 | 2 | 11 + 1 + 1 = 13 | 13 + z ≥ 14 + 3c; z ≤ 2 + 2c | 4; 3 | KQ: dim E₂ ≥ 3; W2 (d = 3): dim E₂ ≤ 2 | A8-3 §4, κ = 1; **n = 4, s = 0 neu** (§4.2) | fällt |

**KL/SL mit ker H′ = 0 und P5:**

| Profil, Zweig | Zustände | dim U′ | rk H′ | 3·dim U′ | ⌈(l − ρ)/2⌉ ≥ ρ − c′ | dim U_C | s | Endwiderspruch | Quelle; Zwilling | Ergebnis |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| (3,4,8,1,2), SL c′ = 2 | (2,0,2), (2,1,1) | 1 | – | – | 1 ≥ 1 | 3 | 2 | ker H′ = 0, p_* ≤ 3 < 5 | A8-3 §5 (Ebene), Zwilling A8-3 Nr. 8 (dim U′ = 1) | fällt (Zweig) |
| (3,5,9,1,2), SL c′ = 1 | (2,0,2), (2,1,1) | 2 | 6 | 6 | – | 2 | 2 | ker H′ = 0, p_* ≤ 2 < 5 | A8-3 §5, A9-3 §6.1 (κ = 0, wie Nr. 12) | fällt (Zweig) |
| (3,5,9,1,2), SL c′ = 2 | (2,0,2), (2,1,1) | 1 | – | – | 1 ≥ 1 | 3 | 2 | ker H′ = 0, p_* ≤ 3 < 5 | A8-3 §5 (Ebene), Zwilling A8-3 Nr. 8 | fällt (Zweig) |

Bei SL ist c′ ∈ {1, 2} erschöpfend. Bei (3,4,8,1,2) gilt l − ρ = 1 ≤ 2(3 − c′), bei (3,5,9,1,2) gilt 2 ≤ 2(3 − c′). In beiden Fällen ist c′ = 3 ausgeschlossen. Beide Profile fallen also ganz in ihren Δ = 2-Zuständen.

**Bildebene:**

| Profil | Zustände | j | dim U, N, U_C | dim L₀ = 2(ρ − 2) | U/U_C, L/C | λ | d_pair | dim P, dim MP/P, dim M𝒦 | d_M | PW; UP | c | dim E₀, E₁, E₁∩B | Endwiderspruch | Quelle; Zwilling | Ergebnis |
|---|---|---:|---|---:|---|---:|---:|---|---:|---|---:|---|---|---|---|
| (3,5,9,2,0) | (2,0,2), (2,1,1) | 3 | 6, 3, 5 | 2 | 1, 3 | 3 | 1 | 11, 5, 25 | 13 | 13 + z ≥ 14 + 3c; z ≤ 3 + 2c | 2 | 8, 7, 5 | INV, Blocklemma (dim E₁ = 7 ≥ 3, Kodimension 2) | A8-4 §3; Zwilling A8-4 Nr. 2 (ρ = 3, j = 3), s = 0 wie A8-4 Nr. 3 | fällt |

### 3.2 m = 7 (r = 44, dim 𝒦 = 16, dim 𝒩 = 28): 20 Zustände

**Ketten und KL/SL-Geraden** (c = 1, dim E₀ = 8):

| Profil | Zustände | j | κ | λ | dim U′, dim L′ | R3 = d_pair | DM: dim D^∨ + λ + (l − ρ − d_pair) = d_M | PW; UP | n; dim(E₁∩B) | Kette und Endwiderspruch | Quelle; Zwilling | Ergebnis |
|---|---|---:|---:|---:|---|---:|---|---|---|---|---|---|
| (3,3,7,1,2) | (2,0,2), (2,1,1) | 2 | 2 | 6 | 2, 2 | 0 | 8 + 6 + 0 = 14 | 14 + z ≥ 17 + 3c; z ≤ 4 + 2c | 6; 5 | [8, 6, 4, 2], dim(E₃∩B) = 1. A²b ⊆ E₁ (dim 6) < 7, Widerspruch zu K7 | A8-3 §4 (Nr. 3), A9-3 §4.3 (Nr. 5): gleiche Kette 6, 4, 2 | fällt |
| (3,4,8,1,2) | (2,0,2), (2,1,1) | 2 | 1 | 5 | 2, 3 | 1 | 9 + 5 + 0 = 14 | wie oben | 6; 5 | KQ: dim E₂ ≥ 5; W2: dim E₂ ≤ 4 | A8-3 §4; Zwilling A8-3 Nr. 4, A9-3 Nr. 6 (n = 6) | fällt |
| (4,7,11,1,1) | (2,0,2), (2,1,1) | 2 | 1 | 2 | 3, 6 | 2 | 12 + 2 + 1 = 15 | 15 + z ≥ 17 + 3c; z ≤ 3 + 2c | 5; 4 | KQ: dim E₂ ≥ 4; W2: dim E₂ ≤ 3 | A8-3 §4; Zwilling A8-3 Nr. 5 (n = 5) | fällt |
| (4,7,11,1,2), SL c′ = 1 | (2,0,2), (2,1,1) | 1 | 1 | 2 | 3, 6 | 2 | 12 + 2 + 1 = 15 | wie vorige Zeile | 5; 4 | KQ: dim E₂ ≥ 4; W2: dim E₂ ≤ 3 | A8-3 §5 (Gerade); Zwilling A8-3 Nr. 11 | fällt (Zweig) |

**KL/SL mit ker H′ = 0 und P5:**

| Profil, Zweig | Zustände | dim U′ | rk H′ | 3·dim U′ | ⌈(l − ρ)/2⌉ ≥ ρ − c′ | dim U_C | s | Endwiderspruch | Quelle; Zwilling | Ergebnis |
|---|---|---:|---:|---:|---|---:|---:|---|---|---|
| (3,5,9,1,2), KL | (2,0,2), (2,1,1) | 2 | 6 | 6 | – | 3 | 2 | ker H′ = 0, p_* ≤ 3 < 5 | A8-3 §3.1 (Nr. 6, gleiches ρ, l, h), A9-3 §3 (Nr. 7) | fällt |
| (3,5,9,1,3), SL c′ = 1 | (2,0,2), (2,1,1) | 2 | 6 | 6 | – | 2 | 3 | p_* ≤ 2 < 5 | A8-3 §5, A9-3 §6.1 | fällt (Zweig) |
| (3,5,9,1,3), SL c′ = 2 | (2,0,2), (2,1,1) | 1 | – | – | 1 ≥ 1 | 3 | 3 | p_* ≤ 3 < 5 | A8-3 §5; Zwilling A8-3 Nr. 8 | fällt (Zweig) |
| (4,7,11,1,2), SL c′ = 2 | (2,0,2), (2,1,1) | 2 | – | – | 2 ≥ 2 | 3 | 2 | p_* ≤ 3 < 5 | A9-3 §6.2; Zwilling A9-3 Nr. 10 (dim U′ = 2, ⌈3/2⌉ = 2) | fällt (Zweig) |
| (4,8,12,1,2), SL c′ = 1 | (2,0,2), (2,1,1) | 3 | 9 | 9 | – | 2 | 2 | p_* ≤ 2 < 5 | A8-3 §5; Zwilling A8-3 Nr. 10 (gleiches ρ, l, h, dort s = 3) | fällt (Zweig) |
| (4,8,12,1,2), SL c′ = 2 | (2,0,2), (2,1,1) | 2 | – | – | 2 ≥ 2 | 3 | 2 | p_* ≤ 3 < 5 | A8-3 §5; Zwilling A8-3 Nr. 10 (Ebene) | fällt (Zweig) |

Auch hier ist c′ ∈ {1, 2} erschöpfend. Bei (3,5,9,1,3) gilt 2 ≤ 2(3 − c′), bei (4,7,11,1,2) gilt 3 ≤ 2(4 − c′), bei (4,8,12,1,2) gilt 4 ≤ 2(4 − c′). In allen drei Fällen ist c′ = 3 ausgeschlossen. P5 verlangt s ≥ 2, und das gilt in jeder Zeile: s = 2 oder 3.

**Bildebene:**

| Profil | Zustände | j | dim U, N, U_C | dim L₀ | U/U_C, L/C | λ | d_pair | dim P, dim MP/P, dim M𝒦 | d_M | PW; UP | c | dim E₀, E₁, E₁∩B | Endwiderspruch | Quelle; Zwilling | Ergebnis |
|---|---|---:|---|---:|---|---:|---:|---|---:|---|---:|---|---|---|---|
| (3,5,9,2,0) | (2,0,2), (2,1,1) | 4 | 7, 4, 6 | 2 | 1, 3 | 4 | 1 | 12, 5, 29 | 15 | 15 + z ≥ 17 + 3c; z ≤ 4 + 2c | 2 | 9, 8, 6 | INV, Blocklemma | A8-4 §3; Zwilling A8-4 Nr. 1 (ρ = 3, j = 4), s = 0 wie A8-4 Nr. 3 | fällt |
| (3,5,9,2,1) | (2,0,2), (2,1,1) | 3 | 6, 3, 5 | 2 | 1, 3 | 4 | 1 | 12, 5, 29 | 15 | wie oben | 2 | 9, 8, 6 | INV, Blocklemma | A8-4 §3; Zwilling A8-4 Nr. 2 (j = 3) | fällt |
| (4,8,12,2,0) | (2,0,2), (2,1,1) | 3 | 7, 3, 5 | 4 | 2, 6 | 1 | 2 | 15, 10, 28 | 16 | 16 + z ≥ 17 + 3c; z ≤ 3 + 2c | 2 | 9, 7, 5 | INV, Blocklemma | A8-4 §3 (Nr. 3–4, Rangblock 2), A9-4 §§3–4 | fällt |

Für alle vier Bildebenenprofile (m = 6 und 7) gelten die Voraussetzungen der Konstruktion: j ≥ 3, l = 3ρ − 4 und h = 3ρ. Der Rangblock ρ − 2 ist 1 bzw. 2, wie in A8-4 und A9-4. Die Fälle s = 0 sind in A8-4 Nr. 3 und A9-4 §3.2 ausdrücklich abgedeckt.

## 4. Wo das Argument nicht wörtlich trägt

### 4.1 m = 6, (3,3,7,1,1): Kette [7, 5, 3], Ende auf E₀

**hergeleitet (Kettenanfang, wörtlich).** Aus §2.2 folgen c = 1, dim E₀ = 7, n = 5 und dim(E₁ ∩ B) = 4. Wegen κ = 2 gibt KQ dim E₂ ≥ 3. W2 bei d = 3 gibt dim E₂ ≤ 3, also dim E₂ = 3, dim(E₂ ∩ B) = 2 und AE₂ = E₁.

**hergeleitet (wo der wörtliche Schluss abbricht).** In A8-3 (Nr. 1, 3) und A9-3 (Nr. 1, 3, 5) geht die Kette weiter, bis der letzte Schnitt E_k ∩ B nicht null ist, und K7 greift auf E_{k−2}. Hier gibt KQ nur dim E₃ ≥ n − 4 = 1, und W2 ist bei d = 1 nicht zulässig (A8-3 §6.2, fettgedruckter Satz). Es kommt noch hinzu: E₃ ∩ B = 0, denn für 0 ≠ b ∈ E₃ ∩ B wäre Ab ⊆ E₂ mit dim Ab = 4 > 3. Ein K7-Ende auf E₁ mit E₃ ∩ B gibt es also nicht. Bei dieser Kettenlänge greift K7 in der wörtlichen Form nicht.

**hergeleitet (Ersatz: K7 und Koordinate, eine Stufe höher).** Sei 0 ≠ b ∈ E₂ ∩ B. Dann ist Ab ⊆ E₁ und A²b ⊆ AE₁ ⊆ E₀. Die Voraussetzungen von K7 gelten: b ∈ B, A²b ⊆ E₀ und codim_{E₀} B = 1. Also ist dim A²b ≥ 7 = dim E₀, das heißt A²b = E₀. Das gilt für jedes 0 ≠ b ∈ E₂ ∩ B.

Wähle eine Koordinate k, an der E₀ nicht identisch verschwindet. Das ist möglich, weil B ⊆ E₀ und B ≠ 0. Das Auswertungsfunktional an k hat auf dem zweidimensionalen E₂ ∩ B einen Kern ungleich null. Wähle darin 0 ≠ b mit b_k = 0. Dann verschwindet jedes Element von A²b an k, weil die Multiplikation koordinatenweise ist. Das widerspricht A²b = E₀.

Es ist derselbe Schluss wie in A8-3 §4 (Nr. 1: E₁ der Dimension 7 mit E₃ ∩ B der Dimension 2) und A9-3 §4.3 (Nr. 3). Nur das Paar (E₁, E₃ ∩ B) wird durch (E₀, E₂ ∩ B) ersetzt. Für die Inklusion braucht man nur AE₁ ⊆ E₀, und das gilt nach Definition von E₁. W2 wird in diesem Schritt nicht benutzt. Für dim(E₂ ∩ B) ≥ 2 reicht sogar KQ allein: dim E₂ ≥ 3, und B hat Kodimension 1 in E₀.

**hergeleitet (zweiter, unabhängiger Weg).** Die Kurzkettenbarriere aus A8-3 §6.2 verlangt:

- dim A = 4, 1 ∈ A, (SN);
- B ⊂ E₀ mit dim E₀/B = 1;
- dim E₁ = 5, dim E₂ = 3, dim(E₂ ∩ B) = 2, AE₂ = E₁;
- E₃ ≠ 0.

Alle Bedingungen außer der letzten stehen oben. Zur letzten: Nach W ist dim A(E₁ ∩ B) ≥ 4 + 3 = 7 = dim E₀, also AE₁ = E₀, und die Bildsumme auf V₂ = E₁/E₂ hat Dimension dim E₀/E₁ = 2. Der gemeinsame Kern ist null. Nach der Rang-eins-Alternative (A8-3 §4, A9-3 §4.2) gibt es also einen injektiven Stern auf V₂, und KQ gibt dim E₃ ≥ 1. Die Barriere liefert dann den Widerspruch. Die Vorsortierung (§2.3, Zeile „Kurzkettenbarriere“) sagt, die Barriere passe nur zu den Dimensionen 5 und 3. Das ist genau dieser Fall.

**Ergebnis.** Die drei Zustände (2,0,2), (2,1,1) und (2,2,0) fallen. Sie bleiben in SAT2 und werden nicht verschoben.

### 4.2 m = 6, (4,7,11,1,0): n = 4 und s = 0

**hergeleitet.** Hier ist R3 scharf: ⌈3/2⌉ = 2 = l − 2ρ + 3. Daraus folgen d_pair = 2, d_M = 13, c = 1 und n = 4. dim(E₁ ∩ B) = 3 ist das Urbild von U_C unter B → U; wegen s = 0 ist B ≅ U.

Wegen κ = 1 gibt KQ dim E₂ ≥ 3. Dann ist dim(E₂ ∩ B) ≥ 2, und W gibt dim A(E₂ ∩ B) ≥ 5. Aber A(E₂ ∩ B) liegt in E₁, und dim E₁ = 4. Widerspruch.

**Wo die Zahlen neu sind.** n = 4 kommt in A8-3 und A9-3 nicht vor, dort ist das kleinste n gleich 5. Der Schluss braucht nur n − 1 ≥ 2, damit W2 zulässig ist; die Restlisten nennen „n ≥ 3“. s = 0 kommt in keiner Kette der Pakete vor. Ich habe nachgesehen, wo s eingehen könnte:

- in KL (U = Y/D, hier U = Y; die Injektivität in V* ⊗ L folgt aus dem gemeinsamen Kern null),
- in R3, DM, PW und UP (s kommt nur in dim(E₁ ∩ B) = s + 3 vor),
- in KQ und W2.

Nirgends wird s ≥ 1 gebraucht. P5 wird nicht benutzt.

**Ergebnis.** Die drei Zustände fallen. Keine Verschiebung.

### 4.3 Kleinere Randfälle, die schon in A8/A9 vorkommen

- **d_pair = 0** (ρ = l = 3) bei (3,3,7,1,1) mit m = 6 und (3,3,7,1,2) mit m = 7. AP/MP ist null, und DM lautet dim D^∨ + λ + 0. Abgedeckt in A8-3 §3.2 (Nr. 1) und A9-3 §4.1 (Randfall Nr. 1).
- **SL-Ebene mit dim U′ = 1** bei m = 6 (3,4,8,1,2) und (3,5,9,1,2) sowie bei m = 7 (3,5,9,1,3). Abgedeckt in A8-3 §5 (Nr. 8).
- **Bildebene mit Rangblock 1** (ρ = 3) und **s = 0**. Abgedeckt in A8-4 §§3.1–3.4 und A9-4 §3.2.
- **K7 bei m = 6 auf E₀ = 7.** Das ist genau die Gleichheitslage von K7 und braucht deshalb den Koordinatenschritt (§4.1).

## 5. Was dieser Bericht nicht prüft

**offen.**

1. Die Zustandslisten (Δ, γ, ε) und die Zugehörigkeit zu SAT2 übernehme ich aus der Vorsortierung. Ich habe nicht neu gezählt, ob Δ = 2 bei diesen Profilen die einzigen Zustände mit υ = 2 und Sättigung sind.
2. Die Eingänge aus §1 habe ich nicht neu hergeleitet. Ich habe nur nachgesehen, ob sie ein bestimmtes m oder s ≥ 1 benutzen. Das tun sie nicht, außer P5 (s ≥ 2), und dort ist s ≥ 2 in jeder benutzten Zeile erfüllt.
3. Die beiden Stellen in §4.1 und §4.2 sind neu ausgeschrieben und von niemandem gegengelesen. Besonders zu prüfen:
   - in §4.1 die Inklusion A²b ⊆ E₀ für b ∈ E₂ ∩ B und die Anwendung von K7 im Gleichheitsfall dim E₀ = 7;
   - in §4.2, dass kein Schritt der Kette s ≥ 1 braucht.

## 6. Zustände, die offen bleiben

**hergeleitet.** Aus SAT2 bleibt kein Zustand offen. Ich verschiebe keinen Zustand nach SAT2-open. Die Gruppe SAT2-open der Vorsortierung (§4.4 dort) bleibt, wie sie ist:

- δ = 0, j = 0: bei m = 6 (4,5,9,0,2), (4,6,10,0,2), (5,7,11,0,1), (5,8,12,0,1); bei m = 7 (5,8,12,0,2), (5,9,13,0,2);
- κ = 0 mit s ≤ 1: bei m = 6 (3,5,9,1,1), (4,8,12,1,0), (4,8,12,1,1); bei m = 7 (4,8,12,1,1);
- Kette ohne K7-Ende: bei m = 6 (4,6,10,1,0), (4,6,10,1,1), (4,7,11,1,1); bei m = 7 (4,6,10,1,1), (5,9,13,1,0), (5,9,13,1,1);
- δ = 2 mit j ≤ 2: bei m = 6 (3,5,9,2,1), (4,8,12,2,0), (4,8,12,2,1); bei m = 7 (4,8,12,2,1).

Diese Gruppe gehört nicht zu diesem Auftrag. Zwei Hinweise aus der Übertragung, ohne Ausführung:

- Bei m = 6 hat jede Kette dim E₀ = 7. Das Ende „K7 und Koordinate auf E₀“ aus §4.1 braucht nur dim(E₂ ∩ B) ≥ 2. Bei den Ketten [7, 4, 2] (Vorsortierung: m = 6, (4,6,10,1,·) und (4,7,11,1,1) mit SL) ist dim E₂ nach KQ mindestens 2, also dim(E₂ ∩ B) ≥ 1. Das reicht für den Koordinatenschritt nicht. Ich habe es nicht weiter verfolgt.
- Bei m = 7 hat die Kette [8, 5, 3] die Dimensionen dim E₁ = 5, dim E₂ = 3. Das sind die Voraussetzungen der Kurzkettenbarriere (A8-3 §6.2), wenn außerdem dim(E₂ ∩ B) = 2, AE₂ = E₁ und E₃ ≠ 0 gelten. Ob das bei (4,6,10,1,1) und (5,9,13,1,s) zutrifft, habe ich nicht geprüft.

**Außerhalb von SAT2, nicht behandelt.** In den SAT2-Profilen gibt es Zustände mit Δ = 1. Sie gehören nicht zu SAT2:

- m = 6, (3,3,7,1,1), Δ = 1: fällt nach der Vorsortierung in Pass 1 durch CT;
- m = 6, (4,7,11,1,0), Δ = 1: fällt nach der Vorsortierung erst in Pass 2 durch VAR1 (angepasst, nicht gegengelesen).

Ein Profil fällt erst ganz, wenn auch diese Zustände fallen.

## 7. Verbrauch und Abgrenzung

**übernommen (Arbeitsumgebung).** Keine Subagenten, keine Fremdmodell-Anfragen. Ein Rechenblock unter einer Sekunde: das Skript im Anhang. Ich habe es nicht ins Repo gelegt, weil der Auftrag nur diese eine Datei erlaubt. Geändert wurde nur dieser Bericht. `versuche/` bleibt unverändert, weil kein Ansatz gescheitert ist.

## Anhang: Rechenskript

Aufruf: `python3 -I sat2.py`. Es prüft die Zahlen aus §§2–3 und bricht bei einer Abweichung von den Formeln d_M = 2m + ρ − 3 (Kette) bzw. d_M = 2m + ρ − 2 (Bildebene) mit einem Fehler ab.

```python
# Integer bookkeeping for the SAT2 group (m = 6, 7), Delta = upsilon = 2.
# Formulas are the m-general forms of A8-3 sec. 3-5, A9-3 sec. 3-6, A8-4 sec. 3, A9-4 sec. 3-4.
import math
P = {6: [((3,3,7,1,1),3),((3,4,8,1,1),2),((3,4,8,1,2),2),((3,5,9,1,2),2),((3,5,9,2,0),2),((4,7,11,1,0),3)],
     7: [((3,3,7,1,2),2),((3,4,8,1,2),2),((3,5,9,1,2),2),((3,5,9,1,3),2),((3,5,9,2,0),2),((3,5,9,2,1),2),
         ((4,7,11,1,1),2),((4,7,11,1,2),2),((4,8,12,1,2),2),((4,8,12,2,0),2)]}
def W2ok(d): return d >= 2
def chain(m, rho, l, h, s, dimUC, kappa):
    # conductor balance for a common line C (c = 1)
    r = 6*m+2; lam = m+2-l
    lo, hi = math.ceil((l-rho)/2), l-2*rho+3
    out = dict(lam=lam, R3=(lo,hi), sharp=(lo==hi))
    if lo != hi: return out
    dp = lo
    dimP = m+l; AP_P = 3*l-h; MP_P = 2*l-h+rho+dp
    dimMK = dimP+MP_P+3*lam; dM = r-dimMK
    assert dM == 2*m+rho-3
    # PW: dM+zM >= 3m-4+3c ; UP: zM <= m-rho+2c
    cmax = (dM + (m-rho)) - (3*m-4)   # from dM+m-rho+2c >= 3m-4+3c
    n = m-rho+2
    out.update(dpair=dp, dimDv=m+l-2, AP_MP=l-rho-dp, dM=dM, cmax=cmax, E0=m+1, n=n,
               E1B=n-1, E1B_check=s+dimUC, PW=f"{dM}+z>={3*m-4}+3c", UP=f"z<={m-rho}+2c")
    E = [m+1, n]; EB = [None, n-1]
    if kappa == 1:
        lowE2 = n-1
        out['end'] = f"KQ: dim E2>={lowE2}; W2 (d={lowE2}>=2: {W2ok(lowE2)}): dim E2<={n-2}"
    elif kappa == 2:
        E2 = n-2; assert W2ok(E2)
        E += [E2]; EB += [E2-1]
        # V2 dim 2, image sum >= (n-1+3)-n = 2 -> injective direction
        E3low = n-4
        if E3low >= 2:
            E += [E3low]; EB += [E3low-1]
            out['end'] = f"chain {E}, E3∩B={E3low-1}; A^2 b in E1 (dim {n}) " + ("<7: K7" if n<7 else "=7: K7+coordinate")
        else:
            out['end'] = f"chain {E}, E2∩B={E2-1}, E3>={E3low}; A^2 b in E0 (dim {m+1}) " + ("<7: K7" if m+1<7 else ("=7: K7+coordinate" if E2-1>=2 else "?"))
    out['chain']=E
    return out
def plane(m, rho, l, h, s):
    r = 6*m+2; lam = m+2-l; j = m-s-rho
    dp = rho-2; dimP=m+l; MP_P = 2*l-h+2*rho-2
    dM = r-(dimP+MP_P+3*lam); assert dM == 2*m+rho-2
    cmax = dM + (m-rho) - (3*m-4)
    return dict(j=j, dimU=m-s, N=j, UC=j+2, L0=l-rho, Uq=rho-2, Lq=l-2, lam=lam, dpair=dp,
                dimP=dimP, MP_P=MP_P, dimMK=dimP+MP_P+3*lam, dM=dM, cmax=cmax, E0=m+2, E1=m-rho+4, E1B=m-rho+2)
for m in (6,7):
    print("==== m =", m, " r =", 6*m+2, " dim K =", 2*m+2, " dim N =", 4*m)
    for (rho,l,h,d,s),ns in P[m]:
        j=m-s-rho; ups=l+6-h; kap=3*rho-h
        print((rho,l,h,d,s), f"states={ns} j={j} ups={ups} kappa={kap} l-rho={l-rho}")
        if d==2:
            assert j>=3 and l==3*rho-4 and h==3*rho
            print("   plane:", plane(m,rho,l,h,s))
        elif j==2:
            if kap==0:
                print(f"   KL kappa=0: dim U'={rho-1}, rk H'={h-3}, 3dimU'={3*(rho-1)}, s={s}, P5 needs s>=2: {s>=2}")
            else:
                print("   KL:", chain(m,rho,l,h,s,3,kap))
        elif j==1:
            for c in range(1,rho+1):
                if not (l-rho <= 2*(rho-c)): continue
                if c==1:
                    if kap==0:
                        print(f"   SL c'=1 kappa=0: dim U'={rho-1}, rk H'={h-3}, ker=0:{h-3==3*(rho-1)}, p*<=2, s={s}")
                    else:
                        print("   SL c'=1:", chain(m,rho,l,h,s,2,kap))
                else:
                    print(f"   SL c'={c}: dim U'={rho-c}, dim L'={l-c}, ceil((l-rho)/2)={math.ceil((l-rho)/2)} >= {rho-c}: {math.ceil((l-rho)/2)>=rho-c}, s={s}>=2: {s>=2}")
```

Die Ausgabe bestätigt jede Zahl der Tabellen in §3: R3 ist in allen Ketten- und Geradenzeilen scharf, cmax = 1 bei den Ketten und 2 bei der Bildebene, und die SL-Bedingungen sind erfüllt.
