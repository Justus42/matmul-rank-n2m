Außerhalb der Stufen, ungeprüft, kein Status.

# Profile bei (m, x) = (17, 7): Liste, Ausschlüsse, Lagekarte

Bericht zu `erkundung/char2-allgemein/auftrag-opus-m17-defekt.md`. Claude Code (Opus 5.5), eine Sitzung, keine Fremdmodelle, keine Subagenten, keine Suche nach Verfahren.

**Lesestand.** Erster Commit auf `main` mit der Auftragsdatei: `f154466d03e9f34f688a5307fae29329598adf2d`. Gelesen habe ich auf dem Merge `bbe8f086c87a00dfcad284efa966da9c8cf2b909` (#1432). Dort sind die gelesenen Quelldateien unverändert.

**Gelesen:** `CLAUDE.md`, der Auftrag, die sieben im Auftrag genannten Quellen und `versuche/` (README sowie die Dateien zu Restprofilen, Parameterbüschel und Moduldefekt). Nicht gelesen: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/` und alle `pruefung-*`-Dateien.

**Offenlegung nach Regel 12.** Eingeblendet wurden mir nur die Dateinamen in `erkundung/char2-allgemein/` und `versuche/`, darunter `pruefung-restprofile-15-16.md` und `chatgpt-c16-char2-abschluss.md`. Ihren Inhalt habe ich nicht gelesen. Die Begleitchat-Lesenotiz habe ich ganz gelesen, nicht nur den Nachtrag vom 17.12.

## 0. Ergebnis in Kürze

- **Frage 1 (hergeleitet, Skript):** DIM1/DIM2 liefern bei (17, 7) 119 Profile.
  - **Jedes Profil mit d = 0 fällt**, nicht nur das A-Profil. Der Grund: n = 6 + g + d + e ≥ 6 > 17/3 verletzt die d = 0-Bilanz 3n ≤ m.
  - Geminis Aussage trifft also zu und gilt sogar allgemeiner.
  - Das A-Profil ist (6,0,0,0,1,6,0). Es fällt an 3n = 18 > 17 und unabhängig davon an 6n = 36 > dim S + h* = 33.
- **Nach K39, s ≤ 3g + 6d und den Wachstumsstufen** bleiben drei Profile:

  | Name | (v,g,d,e,h*,n,s) |
  |---|---|
  | M17a | (5,0,1,0,0,7,2) |
  | M17b | (4,0,1,0,1,7,3) |
  | M17c | (4,1,1,0,0,8,4) |

  Fünf Profile mit v = 3 fallen an Wachstumsargumenten. Eines davon, (3,2,1,0,0,9,6), fällt mit einem neuen Argument (§2.3).
- **Frage 2:**
  - M17b fällt bei 2 ≠ 0 (übernommene Filter).
  - In Charakteristik 2 fällt der Zweig w = 0 von M17b (übernommene C16-Diagonalschranke).
  - Offen bleiben der Zweig w = 1, B = 3, R = 0 von M17b, der genau dem offenen C16-Zweig §4.5 aus `chatgpt-restprofile-15-16.md` entspricht, sowie M17a und M17c in beiden Charakteristikklassen.
  - **R(⟨3,2,17⟩) = 84 ist hier nicht gezeigt.**
- **Frage 3:** Bei (22, 7) fällt bei 2 ≠ 0 jedes Profil an den übernommenen Filtern. In Charakteristik 2 bleiben drei Profile: zwei mit v = 3 und linearen Wachstumsketten, dazu das Gegenstück zu M17c.

## 1. Rahmen und Eingänge

**übernommen (Quellen, ungeprüft).** Bewegter skalierter Rahmen F = k(z) mit SC/FE, Notation wie in `chatgpt-restprofile.md` §0 und `chatgpt-restprofile-15-16.md` §0. Profile (v,g,d,e,h*,n,s).

**hergeleitet (Arithmetik).** Bei m = 17 und r = 83 gilt x = 5r − 24m = 7. Die Dimensionen:

| Größe | Wert |
|---|---|
| dim J | 17 |
| dim K′ | 32 |
| ρ = dim J³₀ | 19 + g |
| dim S | 32 − g |
| dim C | 51 + g + d |

Aus DIM1/DIM2 folgt allgemein

```
n = 3(m−x)/5 + g + d + e,      s = (3m−8x)/5 + 2g + 3d + 3e + h*,
```

also n = 6 + g + d + e und s = −1 + 2g + 3d + 3e + h*.

**Minimalität.** 83 ist die geprüfte Untergrenze (B-040). Ein Verfahren der Länge 83 ist also minimal, auch nach Körpererweiterung. Das ist die Voraussetzung für das Faserverbot (20) und das Sättigungslemma in `chatgpt-restprofile-9-11.md` §5. Die Zeilen w_t aus Lemma 1 des Quotientenangriffs sind dann unabhängig, und dim B = r − 3m = 32.

Eingänge. Status „ungeprüft“ heißt: in den Quellen nur Prosa oder Lean in der Erkundung, von mir nicht neu geprüft.

| Kürzel | Aussage | Quelle | Status |
|---|---|---|---|
| DIM | DIM1/DIM2 | alle Quellen, `SlopeDimensionsIntegrated.lean` | übernommen |
| K39 | s>0 ⇒ v≥2, s≥2 ⇒ v≥3 | restprofile §1 | übernommen, ungeprüft |
| P11 | d=0, FE ⇒ s=0, alle Fehler null | restprofile §1 | übernommen, ungeprüft |
| D0LIN | d=0 ⇒ HP₁ = H⊕a₁H⊕a₂H, also 3n ≤ m | m12-Defektreduktion §3; restprofile-9-11 (6) | übernommen, ungeprüft |
| D0QUAD | d=0 ⇒ 6n ≤ dim HP₂ + h* (charakteristikfrei) | 15-16 (16) | übernommen, ungeprüft |
| S3Y | s ≤ 3g+6d | restprofile (16)/(7) | übernommen, ungeprüft |
| SLOPE | gewichtete Zertifikate 558/165/626 mit Rest 67x−18m, 136x−36m, 23x−6m | m12-Defektreduktion §2.1 | übernommen, ungeprüft; bei m = 17 nie allein entscheidend |
| GROW | Innenraum I, (7), (10), (11), (12) | 15-16 §1 | übernommen, ungeprüft |
| AUX | Hilfsränge (q,p,ε,σ,ν,B,R,t,u,…) | restprofile (7),(12),(15),(16); 15-16 (4),(5),(16); 9-11 (3),(4),(6),(14)–(19), §5.1 | übernommen, ungeprüft |
| C16-Diag | bei (n,s) = (7,3): w=0 ⇒ dim D_H = 21 − L und L ≤ 18; w=1 ⇒ k ∈ {12,13}, dim D_H ≤ min(6, 24−L) | 15-16 (25)–(28) | übernommen, ungeprüft; nur n, s, w gehen ein, nicht m |
| (Qall), (K) | Restriktionslemma, Kopplungsbudget | Quotientenangriff §1, §6 | übernommen, ungeprüft |
| Kanal | β_H ≤ 3 dim D′ + dim D″ | b11-Mischrang §5.3 | übernommen, ungeprüft |

Kleinbreiten-Eingänge:

| Breite k | b(k) | Quelle und Status |
|---|---|---|
| 8 | 40 | B-038, geprüft |
| 9 | 45 | Lean in der Erkundung, ungeprüft |
| 10, 11 | 49, 54 | 5k − 1, nach dem Quotientenangriff §1 der derzeit zulässige Wert; als geprüfte Untergrenze übernommen |
| 12 bis 16 | ⌈(24k+7)/5⌉ = 59, 64, 69, 74, 79 | B-040, geprüft; 79 bei k = 16 auch B-043 |

## 2. Frage 1: Profilliste bei (17, 7)

Skript `opus-m17-defekt/profile_m17.py`, Rohausgabe `opus-m17-defekt/ausgabe.txt`. Die Aufzählung ist vollständig über alle ganzzahligen Defekttupel mit DIM1/DIM2. Sie sucht keine Brent-Zerlegungen.

### 2.1 d = 0: alle 69 Profile fallen

**hergeleitet.** Bei d = 0 gilt n = 3(m−x)/5 + g + e ≥ 3(m−x)/5. D0LIN verlangt 3n ≤ m, also 9(m−x)/5 ≤ m, das heißt **4m ≤ 9x**. Das gilt für jedes d = 0-Profil, auch bei g, e > 0. Bei (17, 7): 68 > 63.

**übernommen.** D0LIN stammt aus der m12-Defektreduktion §3. Der dortige Beweis gilt ausdrücklich auch bei g > 0.

**Prüfung der Aussage von Gemini (hergeleitet).** Gemini behauptet, dass es bei x ≤ 7 oberhalb von m = 12 kein A-Profil gibt, wegen 4m ≤ 9x und 5 | (m − x). Das stimmt.
- Bei (17, 7) wäre das A-Profil (6,0,0,0,1,6,0), denn h* = (8x − 3m)/5 = 1 und v = 6.
- **D0LIN** schließt es aus: 3n = 18 > 17.
- **Unabhängig davon D0QUAD:** 6n = 36 > dim HP₂ + h* ≤ dim S + h* = 33. Das gilt in jeder Charakteristik.
- Bei 2 ≠ 0 trägt auch die alte Schranke 6n ≤ dim S.

Das Ergebnis ist stärker als Geminis Aussage. Bei (17, 7) gibt es überhaupt kein zulässiges Profil mit d = 0. Viele fallen zusätzlich an P11.

### 2.2 d ≥ 1: K39 und S3Y

**hergeleitet (Skript).**
- Von den 50 Profilen mit d ≥ 1 fallen 42 an K39a/b und S3Y.
- Die Steigungszertifikate fallen an keinem Profil allein ins Gewicht. Jedes Profil, das sie streichen, fällt schon an K39 oder S3Y.
- Damit ist die Liste bei (17, 7) unabhängig von SLOPE. `ausgabe.txt` führt jedes der 119 Profile einzeln mit allen Gründen auf, getrennt nach Charakteristikklasse.

Es bleiben acht Profile:

```
(3,0,1,0,2,7,4) (3,0,1,1,0,8,5) (3,0,2,0,0,8,5) (3,1,1,0,1,8,5)
(3,2,1,0,0,9,6) (4,0,1,0,1,7,3) (4,1,1,0,0,8,4) (5,0,1,0,0,7,2)
```

### 2.3 Wachstum: fünf Profile mit v = 3 fallen

**übernommen (15-16 §1.3, §1.4, ungeprüft):**
- (3,0,1,0,2,7,4) hat (n,s,v) = (7,4,3). Nach (7) ist w ≥ 1, nach (11) dann dim H ≥ 8 > 7.
- (3,0,1,1,0,8,5), (3,0,2,0,0,8,5) und (3,1,1,0,1,8,5) haben (n,s,v) = (8,5,3). Nach (7) ist w ≥ 2, nach (12) dann dim H ≥ 9 > 8.

Beide Argumente hängen nur von (n,s,v) ab, nicht von m.

**hergeleitet (neu): (3,2,1,0,0,9,6) fällt charakteristikfrei.** Hier gilt (n,s,v) = (9,6,3).

1. *Dimensionen.* Nach 15-16 (7) gilt n + 3 ≤ k = dim HP₁ ≤ 3v + w, also 12 ≤ 9 + w und w ≥ 3. Nach dem Wachstumslemma (2) auf I gilt 6 = s ≥ w + 3, also w = 3. Weiter:
   - IP₁ ⊆ V₀ mit dim IP₁ ≥ 6 = s, also **V₀ = IP₁**.
   - V₀P₁ ⊆ H mit dim ≥ 9 = n, also **H = V₀P₁ = IP₂**.
   - k = 12, also **HP₁ = IP₃** mit dim 12.
2. *Innenraum von I ist null.* Angenommen 0 ≠ i ∈ I_in = {i ∈ I : a₁i, a₂i ∈ I}. Dann ist I = iP₁ und IP₂ = iP₃ hat Dimension 10, weil i ∈ V₀ kubisch unabhängig ist (15-16 (10)). Aber IP₂ = H hat Dimension 9. Also ist I_in = 0.
3. *Relationen.* Schreibe R_j(X) = ker(X ⊗ 𝒫_j → XP_j) mit formalem 𝒫_j. Der Kern von 𝒫₁ ⊗ R₁(X) → X ⊗ 𝒫₂ ist isomorph zu X_in. Formal sind das genau die Koszul-Tripel τ mit Σ_j τ_ij a_j = 0, und diese Bedingung erzwingt τ₁₂ ∈ X_in. Das gilt auch in Charakteristik 2. Daraus:
   - dim 𝒫₁R₁(I) = 3·3 − 0 = 9 = 18 − dim IP₂ = dim R₂(I), also **R₂(I) = 𝒫₁R₁(I)**.
   - dim 𝒫₁R₁(V₀) = 3·9 − dim I = 24 = 36 − dim V₀P₂ = 36 − 12 = dim R₂(V₀), also **R₂(V₀) = 𝒫₁R₁(V₀)**.
4. *Prolongation.* Das Lemma ist aus der m12-Defektreduktion §6.1 übernommen, den Beweis habe ich für diesen Fall nachvollzogen. Aus V₀ = IP₁ und R₂(V₀) = 𝒫₁R₁(V₀) folgt R₃(I) = 𝒫₁R₂(I) = 𝒫₂R₁(I), mit dim R₃(I) = 30 − dim IP₃ = **18**.
5. *Determinante.* R₁(I) ist dreidimensional. Die drei Relationen bilden die Spalten einer 3×3-Matrix F(X) linearer Formen. Jede Auswertungszeile ι(t) = (i₁(t), i₂(t), i₃(t)) erfüllt ι(t)F(a(t)) = 0, also auch det F(a(t)) ι(t) = 0 (Adjunkte). Ist det F ≠ 0, so annulliert die Kubik det F jedes i_k ∈ V₀, entgegen 15-16 (10). Also ist det F = 0 formal.

   Dann hat F einen nichtverschwindenden homogenen polynomialen Kernvektor vom Grad höchstens 2: bei Rang 2 das Kreuzprodukt zweier Zeilen, bei Rang 1 einen Vektor mit zwei Komponenten. Mit einem Monom auf Grad 2 gebracht, ist er ein Kernvektor von 𝒫₂³ → 𝒫₂R₁(I). Also gilt **dim 𝒫₂R₁(I) ≤ 17 < 18**. Widerspruch zu Schritt 4.

Eingänge: das Wachstumslemma (2), die kubische Unabhängigkeit auf V₀ (15-16 (10), laut 9-11 §0 in Paket 15), die Schranke (7) und das Prolongationslemma. Alle sind übernommen und ungeprüft. Der Schritt ist eine Abwandlung der m12-Defektreduktion §6.2, dort für W und H im Profil J₁₂.

### 2.4 Restliste nach allen skalaren Filtern

**hergeleitet (Skript, `ausgabe.txt`).** Spalten: w = dim I, k = dim HP₁, L = dim HP₂, Hilfsränge (B, R, ν, t). „Offen“ heißt: Es gibt ganzzahlige Hilfstupel, die alle codierten notwendigen Ungleichungen erfüllen.

| Profil | Charakteristik | Rest |
|---|---|---|
| M17a (5,0,1,0,0,7,2) | 2 | offen: w = 0, B ∈ {2,3}, ν ≤ 2, t ≤ 1. Bei B = 3 (dann R = 0) alle (k,L) ∈ {(12,17), (13,20), (14,23), (15,26)}; bei B = 2 nur (15,26), mit R = ν = 1 auch (14,23) |
| M17a | ≠ 2 | offen: (B,R,ν) ∈ {(2,1,1), (3,0,0), (3,0,1)}, k = 15; nur bei (3,0,1) auch k = 14 |
| M17b (4,0,1,0,1,7,3) | 2 | offen nur w = 1, B = 3, R = 0, ν ∈ {0,1}, t ∈ {0,1}. (k,L) ∈ {(12,17), (12,18), (13,20), (13,21)} |
| M17b | ≠ 2 | **fällt** (§3.1) |
| M17c (4,1,1,0,0,8,4) | 2 | offen: w ∈ {0,1}, B ∈ {4,5,6}. (k,L) ∈ {(11,13), (12,16), (13,19)} |
| M17c | ≠ 2 | offen: B ∈ {4,5,6}. (k,L) ∈ {(11,13), (12,16), (13,19)} |

Weil h* = 0 ist, gilt bei M17a und M17c L = 3k − ρ exakt (15-16 (8)).

**Kontrolle (hergeleitet, Skript).** `python3 profile_m17.py 16 6` reproduziert die Lage von 15-16:
- A16 und B16 fallen an Wachstum, D16 an D0LIN und D0QUAD.
- C16 bleibt in Charakteristik 2 mit B = 3, R = 0 offen.
- Bei 2 ≠ 0 fällt C16 durch das Sättigungslemma aus 9-11 §5.1. Das ist später als 15-16 und dort noch nicht eingerechnet.

## 3. Frage 2: Ausschlüsse

### 3.1 M17b bei 2 ≠ 0: fällt

**übernommen (Filter), hergeleitet (Anwendung).** Nach den Kernfiltern (restprofile (7), (12), (16), 15-16 (4), (5), (16), 9-11 (14)–(16)) bleiben bei 2 ≠ 0 nur (B,R,ν) = (3,1,0) und (4,0,0). Beide haben u = u_S = 2, B + R = 4 = 2u, ν = 0 und s = 3 > 0.

Genau diese Lage schließt das Sättigungslemma 9-11 §5.1 aus. Es braucht das Faserverbot (20), und das gilt wegen der Minimalität bei 83 (§1).

Der Zweig B = 3, R = 0 fällt schon am alten Budget: 24 = 6N ≤ L + q_Y ≤ 21 + 1, denn L ≤ 3k − ρ + h* ≤ 39 − 19 + 1 = 21 (k ≤ 13 nach 15-16 (25)/(27)). Dabei gilt q_Y ≤ ℓ₀ = d_Ω + q − u ≤ 2 − u ≤ 1, weil u ≥ u_S ≥ σ ≥ 1 ist (aus ε ≤ 2 und ε + σ ≥ B + R ≥ 3).

Offener Eingang: das Sättigungslemma ist ungeprüft.

### 3.2 M17b in Charakteristik 2

- **w = 0 fällt (übernommen: 15-16 (25), (26); hergeleitet: Anwendung).**
  - Für (n,s,w) = (7,3,0) folgt H = WP₁ mit zwei primitiven linearen Syzygien, Diagonalsurjektivität auf HP₂ und dim D_H = 21 − L. Die Herleitung in 15-16 §3.2 benutzt nur n, s und w.
  - Bei B = 3, R = 0 (e_Ω = 0) gibt das alte Budget 24 ≤ L + q_Y + δ_T ≤ L + 1 + (21 − L) = 22. Widerspruch.
  - Die Zweige B = 3, R = 1 und B = 4 fallen schon an den Filtern aus §3.1.
- **w = 1, B = 3, R = 0: offen.**
  - Das ist der Zweig aus 15-16 §4.5, mit h* = 1 statt 0.
  - Die Schritte (32)–(34) übertragen sich sinngemäß, denn die Kodimension von D_* in D_H bleibt ≤ q_Y ≤ 1. Daraus folgen G₂ ⊆ E, t = 1, und bei ν = 0 U = span(c₁²h₀, c₂²h₀), bei ν = 1 L = U ⊕ Y₀.
  - Diese Übertragung habe ich nicht Zeile für Zeile neu geprüft.
  - Der Widerspruch fehlt dort wie bei C16. **Hinweis:** C16 ist bei m = 16 mit B-040 (geprüft) erledigt. Der Weg dorthin steht vermutlich in Dateien, die nicht auf meiner Leseliste stehen. Ob er h* = 0 braucht, ist **offen**. Das ist der kürzeste mögliche Weg für M17b.

### 3.3 M17a und M17c: kein Ausschluss

**hergeleitet (Arithmetik, `kopplung_m17.py`, `kopplung-ausgabe.txt`).**

- **(Qall)** bei r = 83 (übernommen, Quotientenangriff §1). Für jeden j-dimensionalen rechten Quotienten G gilt:

  | j | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
  |---|---|---|---|---|---|---|---|---|---|
  | d_G ≤ | 1 | 3 | 5 | 7 | 9 | 11 | 13 | 14 | 16 |

  Insbesondere hat jede Linie G höchstens Störverlust 1. Das kommt aus R(16) = 79.
- **(K)** mit G = G₀ = ker χ (übernommen, Quotientenangriff §6) erzwingt β_H = δ + g − η ≥ b(k) − 3k − L:

  | Profil | k, L | β_H ≥ | dim G′ | 3 dim G′ + dim G″ |
  |---|---|---|---|---|
  | M17a | 12, 17 / 13, 20 / 14, 23 / 15, 26 | 6 / 5 / 4 / 3 | 5 / 4 / 3 / 2 | 15 / 12 / 9 / 6 |
  | M17c | 11, 13 / 12, 16 / 13, 19 | 8 / 7 / 6 | 6 / 5 / 4 | 19 / 16 / 13 |
  | M17b | 12, 17 / 12, 18 / 13, 20 / 13, 21 | 6 / 5 / 5 / 4 | 5 / 5 / 4 / 4 | (Kanal nicht anwendbar, h* = 1) |

- **Kanal-Lemma.** Für M17a und M17c gilt h* = e = 0, also die freie Präsentation S = S_H ⊕ G′P₁, C = C_H ⊕ G′P₂ ⊕ G″P₁. Das ist übernommen aus b11-Mischrang §5.2 und ungeprüft.
  - Das Kanal-Lemma gibt β_H ≤ 3 dim D′ + dim D″, sofern die Bedingungen (i) und (ii) für das Kanalpaar gelten.
  - **Rein zahlenmäßig entsteht kein Widerspruch**, denn 3 dim G′ + dim G″ übersteigt die geforderte Untergrenze in jeder Klasse (siehe `versuche/V-M17-kopplungszaehlung.md`).
  - Ein Widerspruch braucht eine *strukturelle* Kanalschranke:
    - **M17a, k = 15:** D_Ω = 0, das heißt C ∩ F^Ω ⊆ C_H und alle Syzygiefehler in S_H.
    - **M17a, k = 14:** dim D_Ω ≤ 1.
    - **M17c:** 3 dim D′ + dim D″ < 6, 7 oder 8.

  Das ist dieselbe offene Aufgabe wie bei B₁₁ (dim D_Ω ≤ 1). Hergeleitet habe ich sie hier nicht.

**offen.** Für M17a und M17c habe ich weder eine Sättigung noch eine Polynomnormalform (wie C₁₁ in 9-11 §6.2) erzwungen. Bei M17a ist W zweidimensional, dim WP₁ ∈ {5, 6}. Bei dim WP₁ = 5 gibt es eine Schnittrelation ℓ(a)h = ℓ′(a)h′ wie bei C₁₁. Die Lage ist aber breiter: n = 7, s = 2, j_H = 3n − k − 2s ∈ {2, …, 5}. Bei M17c gibt es w = 1 mit V₀ ⊇ h₀P₁ und H ⊇ h₀P₂, oder w = 0 mit dim V₀P₁ ∈ {7, 8}.

### 3.4 Passen die offenen Profile zu einem echten Verfahren?

**vermutet.** M17a und M17c erfüllen alle hier codierten notwendigen Bedingungen mit Spielraum in mehreren Hilfsrängen. M17a hat bei k = 15 nur zwei freie Ergänzungskanäle, ist also eng. M17c hat einen Komplementraum G″ ≠ 0, ähnlich J₁₂ und C₁₁.

Ein Vergleich mit bekannten Verfahren ist hier nicht möglich. Die Konstruktionen zu B-043 haben bei m = 17 die Länge 84, also x = 12, und liegen in einem anderen Profilbereich. Eine Messung wie der „Röntgen“-Auftrag an Pappus-64 und Pappus-79 könnte zeigen, ob echte (5m−1)-Verfahren bei kleinem x bevorzugt d = 1, g ≤ 1 und h* = 0 haben. Das würde M17a und M17c als realistische Kandidaten stützen.

## 4. Frage 3: (m, x) = (22, 7)

**hergeleitet (Skript, zweiter Teil von `ausgabe.txt`).**
- Es gibt 120 DIM-Profile. Alle 70 mit d = 0 fallen an D0LIN (88 > 63).
- Von den Profilen mit d ≥ 1 bleiben nach K39 und S3Y sechs:
  - (3,1,1,0,1,11,8) fällt **nur** an den Steigungszertifikaten (558 bzw. 165). Hier hängt der Ausschluss also an ungeprüften Lean-Zwischenbilanzen der Erkundung.
  - (4,0,1,0,1,10,6) fällt bei 2 ≠ 0 an SLOPE558 und in Charakteristik 2 an AUX.
  - (5,0,1,0,0,10,5) fällt in beiden Klassen an AUX.
- **Bei 2 ≠ 0** fallen auch die übrigen drei an AUX, und zwar schon an den Kernfiltern, ohne Sättigungslemma und ohne 9-11 (19). Bei (22, 7) ist also in Charakteristik ≠ 2 kein Profil offen. Das hängt nur an übernommenen, ungeprüften Filtern.
- **In Charakteristik 2** bleiben drei Profile offen:

  | Profil | w | (k, L) | Hilfsränge |
  |---|---|---|---|
  | (3,0,2,0,0,11,8) | 5 | (14, 17) | B ∈ {6,7,8} |
  | (3,2,1,0,0,12,9) | 6 | (15, 18) | B ∈ {7,8} |
  | (4,1,1,0,0,11,7) | 4 | (16, 22) | B = 6, R = ν = 0 |

**Einschätzung (vermutet):**
- Die beiden Profile mit v = 3 haben exakte Wachstumsketten mit Zuwachs 3: dim I, V₀, H, HP₁, HP₂ sind 5, 8, 11, 14, 17 bzw. 6, 9, 12, 15, 18.
- Das ist dieselbe Starrheit wie bei (3,2,1,0,0,9,6) in §2.3 (3, 6, 9, 12, 15). Konstanter Zuwachs 3 ist das Hilbertverhalten einer ebenen Kubik.
- Eine Verallgemeinerung von §2.3 dürfte zeigen, dass ein kubisches Polynom auf I verschwindet. Das widerspräche der kubischen Unabhängigkeit auf V₀. Dann fielen beide Profile.
- Das dritte Profil ist das Gegenstück zu M17c mit g = 1. Es hängt an derselben Kanalfrage.
- m = 22 ist also nicht schwerer als m = 17, bei 2 ≠ 0 sogar leichter. In Charakteristik 2 fehlt dasselbe Kanal-Werkzeug und zusätzlich ein Lemma über Ketten mit Zuwachs 3.

## 5. Lagekarte

| Profil | Charakteristik | Lage | Argument | Kennzeichnung |
|---|---|---|---|---|
| alle d = 0 (69) | alle | fällt | D0LIN: 4m ≤ 9x verletzt; A-Profil auch D0QUAD | übernommen (Eingang), hergeleitet (Anwendung) |
| 42 Profile mit d ≥ 1 | alle | fällt | K39a/b, S3Y | übernommen |
| (3,0,1,0,2,7,4) | alle | fällt | 15-16 (11) | übernommen |
| (3,0,1,1,0,8,5), (3,0,2,0,0,8,5), (3,1,1,0,1,8,5) | alle | fällt | 15-16 (12) | übernommen |
| (3,2,1,0,0,9,6) | alle | fällt | §2.3: lineare Kette mit Zuwachs 3, det F = 0, Prolongation | **hergeleitet (neu)** |
| M17b (4,0,1,0,1,7,3) | ≠ 2 | fällt | Kernfilter und Sättigungslemma 9-11 §5.1 | übernommen; Anwendung hergeleitet |
| M17b, w = 0 | 2 | fällt | C16-Diagonalschranke 15-16 (26) und altes Budget | übernommen; Anwendung hergeleitet |
| M17b, w = 1, B = 3, R = 0 | 2 | **offen** | Gegenstück zu C16 §4.5 | offen |
| M17a (5,0,1,0,0,7,2) | alle | **offen** | Kanalschranke fehlt | offen |
| M17c (4,1,1,0,0,8,4) | alle | **offen** | Kanalschranke fehlt | offen |

**Woran der Rest hängt:**
1. **M17b in Charakteristik 2:** am Abschluss des C16-Zweigs §4.5 mit h* = 1. Der nächste Schritt ist, den C16-Abschluss, der in B-040 steckt, auf h* = 1 zu übertragen. Dazu müsste jemand mit Leserecht die entsprechenden Dateien öffnen.
2. **M17a und M17c:** an einer oberen Schranke für den Mischrang (β_H) beziehungsweise an der Kanalspanne D_Ω von C ∩ F^Ω in C/HP₃. Das ist dieselbe Lücke wie bei B₁₁ und C₁₁. Ein allgemeines Lemma der Form „bei d = 1 und h* = e = 0 liegt C ∩ F^Ω modulo HP₃ in höchstens einem freien Kanal“ würde M17a (k ≥ 13) treffen. M17c und M17a mit k = 12 bräuchten mehr.
3. **Querschnitt:** Alle Eingänge außer B-038 und B-040 sind ungeprüfte Prosa oder Lean in der Erkundung. Ein Abschluss bei m = 17 erbte diese Abhängigkeiten.

**Rundenschätzung (vermutet):**
- M17b: eine bis zwei Runden, wenn der C16-Abschluss übertragbar ist, sonst drei.
- M17a und M17c: frühestens nach einem Kanal-Lemma, das auch B₁₁ und C₁₁ schließt. Ohne ein solches Werkzeug schätze ich vier bis sechs Runden, ohne Gegenlesung und Lean.
- Ein vollständiger Beweis von R(⟨3,2,17⟩) = 84 liegt damit nicht näher als die offenen Fälle bei m = 11 und 12.

## 6. Was ich nicht getan habe

- Keine Suche nach Verfahren und kein Konstruktionsversuch.
- Ich behaupte keinen Ausschluss von M17a, M17c oder des C16-artigen Zweigs von M17b.
- Die übernommenen Werkzeuge habe ich nicht neu geprüft, außer wo ein Schritt in §2.3 ausdrücklich nachgerechnet ist.
- Die Kopplungszählung habe ich nicht als Beweis benutzt. Der gescheiterte Versuch steht in `versuche/V-M17-kopplungszaehlung.md`.

## 7. Reproduktion

```
cd erkundung/char2-allgemein/opus-m17-defekt
python3 profile_m17.py          > ausgabe.txt          # (17,7) und (22,7)
python3 profile_m17.py 16 6                            # Kontrolle gegen 15-16
python3 kopplung_m17.py         > kopplung-ausgabe.txt
```

Python 3, nur Standardbibliothek. Laufzeit etwa eine Sekunde. Gezählt werden nur ganzzahlige Hilfstupel, keine Verfahren.
