Außerhalb der Stufen, ungeprüft, kein Status.

# Zweiter Restangriff: ⟨4,2,9⟩ und ⟨4,2,8⟩ bei ρ ≥ 6, Δ = 1

Auftrag: `erkundung/n2n/auftrag-opus-rest-4m-runde2.md`.

## 0. Ergebnis

**hergeleitet (relativ zu den Eingängen in §1.2).** Das neue Werkzeug ist das **Scheibenlemma SJ** (§3). Es kombiniert (SPEC-t) im Gleichheitsfall l − ρ = 2t mit der Konstanz von R_z|_{Z⊗Y} aus CS-Z. Für jede generische konstante Zweierscheibe Π folgt K_Π ⊆ J₀, also t ≤ dim J₀ = 2q − m. Damit fallen:

- **A. m = 9, Länge 56:** (7,11,16,0,2) bei **q = 5**, beide γ. Offen bleibt nur noch q = 6, beide γ.
- **B. m = 8, Länge 50:**
  - (6,8,13,0,2): **q = 4** fällt. Offen bleibt q = 5, γ = 0.
  - (6,10,15,1,0) und (6,10,15,1,1): **q = 4** fällt. Offen bleibt q = 5.

In diesen beiden Profilen erzwingt SJ bei q = 5 zusätzlich X*⊗J₀ ⊆ R^c (§5.3).

Die übrigen Zustände bleiben offen, nur mit zusätzlicher Struktur (Tabelle §7). Die Übertragung von HH9/GL/KZ auf m = 8 trägt für (6,10,15,1,s) nicht (§5.4). Keine der beiden Untergrenzen R(⟨4,2,9⟩) ≥ 57 und R(⟨4,2,8⟩) ≥ 51 folgt.

## 1. Lesestand, Eingänge

### 1.1 Lesestand

**übernommen (Git).** Der erste Commit auf `main` (erste Elternlinie), der die Auftragsdatei enthält, ist `6012fc8a24d910fb35499fdb94be3a37ded7d0e6` (Merge #1323). Sein erster Elter enthält die Datei nicht. Angelegt wurde sie in `7eabd11`. An diesem Stand habe ich alle Quellen gelesen. Der Arbeitszweig ist davon abgezweigt.

### 1.2 Eingänge

**übernommen, nicht neu geprüft:**

- Grundlagen wie in meinem ersten Restbericht `opus-rest-4m-m9.md` §1.2: Normalform, SN, B4, CS-Z, VAR9/VZ, DC9, FR-konstant, RP, 4210 Schlupf eins.
- Aus A9-2 §3.2 (m = 9) und A8-2 §3 (m = 8), jeweils als übernommen gekennzeichnet: SLICE/freie Scheibenrückkehr. Für eine konstante CS-Scheibe Z ⊂ X ist N_v konstant, dim N_v = m − q. Die Räume N_v, v ∈ Z, spannen Y₀ ≅ Z⊗D_q auf, mit **dim Y₀ = 2(m − q)** und **dim J₀ = 2q − m**. Bei m = 8, q = 4 heißt das Y₀ = Y und J₀ = 0 (A8-2, Zeile „q = 4 … Y₀ = Y, J₀ = 0“).
- **Aus dem eigenen Bericht** `opus-rest-4m-m9.md` (noch nicht gegengelesen): HH9, GL, KZ, AG9 und die Restlage §5.5/§7. Ich benutze nur die Restlage und in §5.4 die Beweisgedanken von HH9 und GL.
- **Aus** `antigravity-rest-4m-m8.md` (noch nicht gegengelesen): die Restlagen §6, Lemma 1 (SPEC-t), geprüft in §2, und die t-Werte der Profile. Lemma 2 und 3 benutze ich nicht.

Unter `versuche/` habe ich `V-R4M9-schlupf-eins-rho7.md` gelesen; zur Familie ⟨4,2,m⟩ gibt es sonst nichts.

**Notation** wie im ersten Bericht. Für eine Zweierscheibe Π ⊂ X ist G_Π := R_z ∩ (Π^⊥⊗Y*). Weiter ist H_Π := {y ∈ Y : p(X,y) ⊆ p(Π,Y)} und K_Π := H_Π^⊥ ⊆ Y*.

## 2. Prüfung von (SPEC-t)

Ich habe Lemma 1 aus `antigravity-rest-4m-m8.md` nachgerechnet. Der Text spricht von m = 8; alle Schritte gelten wörtlich für jedes m.

**Teil (1), hergeleitet (nachgerechnet).** Es gilt l − ρ ≤ 2t, denn f̄₂ und f̄₃ faktorisieren über U/M_*, und ihre Bilder spannen L/I auf. Weiter gilt h ≥ 2ρ + δ + t. Kos(0,U,U) hat Dimension 2ρ + δ und liegt in L ⊕ I ⊕ I. Modulo diesem Raum hat Kos(U,0,0) das Bild (0, f̄₃u, −f̄₂u), und dessen Rang ist t. Die Summe ist direkt, denn Kos(0,U,U) liegt in L⊕I⊕I. Also ist die Ungleichung korrekt. Vorzeichen spielen keine Rolle, also gilt sie auch in Charakteristik 2.

**Teil (2) an generischen Ebenen, hergeleitet (nachgerechnet; das ist der Teil, den ich benutze).** Wähle eine generische Basis x₀, …, x₃ und setze Π = span(x₀,x₁). Dann ist H_Π = π^{-1}(M_*). Die Bedingungen f̄₂(y) = f̄₃(y) = 0 heißen nämlich p(x₂,y), p(x₃,y) ∈ p(Π,Y). Also gilt codim H_Π = t.

Ein φ ∈ G_Π annulliert ker M und Π⊗Y, also nach X⊗H_Π ⊆ Π⊗Y + ker M auch X⊗H_Π. Damit gilt

G_Π ⊆ Π^⊥ ⊗ K_Π,  dim K_Π = t,  dim G_Π = (m + l) − (m + ρ) = l − ρ.

Ist l − ρ = 2t, so folgt **G_Π = Π^⊥⊗K_Π**.

„Generisch“ heißt hier: außerhalb einer echten Zariski-abgeschlossenen, über F definierten Teilmenge. Verlangt werden Paarrang ρ von Π und Koszul-Rang h. Dazu kommen die generischen Werte von δ und von t; beide sind Maxima von Rangfunktionen, also offene Bedingungen. Weil k unendlich ist, gibt es **konstante** solche Basen. Man darf zusätzlich Π ∩ Z = 0 verlangen.

**Teil (2) für jede Ebene.** Der Schritt von generischen zu allen Ebenen trägt. Die Inzidenz {(W,K) : dim(R ∩ W⊗K) ≥ l − ρ} ist abgeschlossen, denn sie ist eine Rangbedingung an die Einschränkung W⊗K → (ker M)*. Gr(t, Y*) ist vollständig, also ist die erste Projektion abgeschlossen. Ihr Bild enthält eine dichte Menge, also ganz Gr(2, X*). Das gilt über jedem algebraisch abgeschlossenen Körper. **Einschränkung:** An speziellen Ebenen ist K nur über F̄ gegeben und nicht eindeutig. Ich benutze diesen Teil nicht.

**Teil (3).** Er stimmt im Gleichheitsfall. Der Abstieg nach F ist korrekt, weil B_z über F definiert ist.

**Werte von t, hergeleitet aus Teil (1).** Es gilt l − ρ ≤ 2t ≤ 2(h − 2ρ − δ).

- (7,11,16,0,2): t = 2. Gleichheitsfall.
- (6,10,15,1,s): t = 2. Gleichheitsfall.
- (6,8,13,0,2): t = 1. Gleichheitsfall.
- (6,9,14,0,2): t = 2, kein Gleichheitsfall, l − ρ = 3.
- (6,10,15,0,2): t ∈ {2,3}. Gleichheit nur bei t = 2.

## 3. Das Scheibenlemma SJ

**Aussage (hergeleitet).** Es gelte CS-Z mit der konstanten Scheibe Z und dem Rang q, außerdem l − ρ = 2t. Dann gilt für jede generische konstante Zweierscheibe Π:

K_Π ⊆ J₀.  Insbesondere t ≤ dim J₀ = 2q − m.   (SJ)

**Beweis.**

(a) Nach §2 gilt Π^⊥⊗K_Π = G_Π ⊆ R_z.

(b) Sei Q := R_z|_{Z⊗Y} das Bild von R_z in (Z⊗Y)*. Nach CS-Z ist R_z = R^c + G_z mit G_z ⊆ S_Z⊗Y*. G_z verschwindet auf Z⊗Y, also ist Q = R^c|_{Z⊗Y} konstant. Wegen R_z = (ker M)^⊥ ist Q zugleich der Annullator von 𝓛_Z := ker M ∩ (Z⊗Y) in (Z⊗Y)*.

(c) Wegen Π ∩ Z = 0 ist die Einschränkung Π^⊥ → Z* ein Isomorphismus; ihr Kern ist (Π + Z)^⊥ = 0. Aus (a) folgt also Z*⊗K_Π ⊆ Q.

(d) Wähle eine Basis v, w von Z. Für β ∈ Y* gilt Z*⊗β ⊆ Q genau dann, wenn β(y₁) = β(y₂) = 0 für jedes ξ = v⊗y₁ + w⊗y₂ ∈ 𝓛_Z. Aus Mξ = 0 folgt p(w,y₂) = −p(v,y₁) ∈ p(v,Y) und p(v,y₁) ∈ p(w,Y). Also gilt y₂ ∈ N_v und y₁ ∈ N_w; das ist der Scheibenkern in der Fassung von A8-2. Umgekehrt ergänzt sich jedes y₂ ∈ N_v zu einem solchen ξ, ebenso jedes y₁ ∈ N_w. Damit ist die Menge der Komponenten von 𝓛_Z gleich N_v + N_w = Y₀, und {β : Z*⊗β ⊆ Q} = Y₀^⊥ = J₀.

Aus (c) und (d) folgt K_Π ⊆ J₀. Weil dim K_Π = t, gilt t ≤ dim J₀. □

Alle Schritte sind lineare Algebra ohne Division durch 2, also gilt SJ in jeder Charakteristik. Die Dimensionsangabe dim Y₀ = 2(m − q) ist übernommen; nur sie geht über §2 und CS-Z hinaus. Für die Ausschlüsse in §4 und §5 braucht man nur dim J₀ ≤ 2q − m, also dim(N_v + N_w) ≥ 2(m − q). Das ist die Aussage N_v ∩ N_w = 0 aus der freien Scheibenrückkehr.

**Folgerung PR (hergeleitet).** Gilt X*⊗J ⊆ R_z für einen Teilraum J ⊆ Y*, so ist 2 dim J ≤ l − ρ.

Beweis: Setze H = J^⊥. Dann liegt ker M in X⊗H. Für generisches v ist

L/L_H ≅ (X⊗Y)/(X⊗H + v⊗Y) ≅ (X/Fv)⊗(Y/H),  mit L_H = (p(X⊗H) + p(v,Y))/p(v,Y),

also dim L_H = l − 3 dim J. Der Stern f_x bildet modulo L_H durch y ↦ x̄⊗ȳ ab, mit Kern H. Daher gilt f_x(Y) ∩ L_H = f_x(H) und

ρ = dim J + rk(f_x|_H) ≤ dim J + l − 3 dim J. □

Gleichheit erzwingt, dass f_x|_H für generisches x surjektiv auf L_H ist.

## 4. A: (7,11,16,0,2) bei ⟨4,2,9⟩

**q = 5, hergeleitet.** Es ist t = 2, aber dim J₀ = 2·5 − 9 = 1. Das widerspricht SJ. Kein Schritt hängt von γ oder dim S ab. **q = 5 fällt.**

**q = 6, hergeleitet (Struktur).** Es ist dim J₀ = 3. SJ gibt K_Π ∈ Gr(2, J₀) für jede generische konstante Ebene Π, mit Π^⊥⊗K_Π ⊆ R_z. Die Folgerung PR zeigt: Es gibt keinen dreidimensionalen Raum J mit X*⊗J ⊆ R_z, denn 6 > 4. Insbesondere ist X*⊗J₀ ⊄ R_z. Zwei Fälle:

- (i) K_Π = K ist für generische Π derselbe Raum. Dann ist X*⊗K ⊆ R_z, weil die Räume Π^⊥ zusammen X* aufspannen. Das ist der Gleichheitsfall von PR mit dim K = 2. Mit H = K^⊥ ⊇ Y₀ und D(v) ⊆ H ist f_x|_H : H/D(v) → L_H eine Bijektion zwischen Räumen der Dimension 5. Die Koszul-Bilanz h = 16 = 6 + rk Kos_H zwingt Kos_H auf Rang 10. Für A_i = f₁^{-1} f_i auf H/D(v) folgt [A₂, A₃] = 0. Kos_H bezeichnet die Koszul-Abbildung auf (H/D)³; der äußere Anteil auf (Y/H)³ ist injektiv vom Rang 6.
- (ii) K_Π hängt von Π ab. Dann spannen die K_Π ganz J₀ auf, aber X*⊗J₀ ⊄ R_z.

**offen.** Für keinen der beiden Fälle habe ich einen Widerspruch gefunden. Der Rest aus `opus-rest-4m-m9.md` §5.5 gilt hier zusätzlich: ρ⁺ ≥ 8, die Bedingungen über dim S und γ, und dim G^c ≥ 4 im Fall ρ⁺ = ρ + e.

## 5. B: ⟨4,2,8⟩

### 5.1 (6,8,13,0,2), Nr. 5

**hergeleitet.** Es ist t = 1 und l − ρ = 2 = 2t.

- **q = 4:** J₀ = 0, aber dim K_Π = 1. Das widerspricht SJ. **q = 4 fällt.**
- **q = 5:** dim J₀ = 2. SJ gibt für jede generische konstante Π eine Gerade K_Π ⊆ J₀ mit Π^⊥⊗K_Π ⊆ R_z.

  Ist K_Π für generische Π konstant gleich K, so gilt X*⊗K ⊆ R^c. Wegen 2 = l − ρ ist das der Gleichheitsfall von PR. Weiter gilt dann K ⊆ J₀ ∩ B^c, und Antigravitys β_S muss gleich K sein (`antigravity-rest-4m-m8.md` §4 Nr. 5).

**offen:** q = 5, γ = 0.

### 5.2 (6,9,14,0,2), Nr. 6

**hergeleitet (nur Struktur).** Hier ist t = 2 und l − ρ = 3, kein Gleichheitsfall. Schritt (c) von SJ gilt trotzdem für das Bild von G_Π, also dim(Q ∩ Z*⊗K_Π) ≥ 3.

Bei q = 4 ist Y₀ = Y = Z⊗D_q. Q ist dann der Raum der in den beiden Z-Faktoren symmetrischen Tensoren in Z*⊗Z*⊗D_q*; der Annullator der Antisymmetrisierungen hat in jeder Charakteristik diese Form. Mit einer Basis e₁, e₂ von Z und der Abbildung K² → D_q*, (κ₁,κ₂) ↦ κ₁(e₂) − κ₂(e₁), heißt die Bedingung: Diese Abbildung hat Rang ≤ 1. Daraus folgt K_Π = Z*⊗ℓ_Π für eine Gerade ℓ_Π ⊆ D_q*. Das passt zu Antigravitys B^c = Z*⊗T^c und liefert keinen Widerspruch.

Diese Herleitung braucht die Identifikation 𝓛_Z ≅ Λ²Z⊗D_q aus der freien Scheibenrückkehr; das ist ein Prüfpunkt.

**offen:** q ∈ {4, 5}, γ = 0.

### 5.3 (6,10,15,1,0) und (6,10,15,1,1), Nr. 8 und 9

**hergeleitet.** Es ist t = 2 und l − ρ = 4 = 2t.

- **q = 4:** J₀ = 0. Das widerspricht SJ. **q = 4 fällt**, in beiden Profilen, beiden γ und jedem dim S.
- **q = 5:** dim J₀ = 2 = t, also K_Π = J₀ für jede generische konstante Π. Weil die Räume Π^⊥ zusammen X* aufspannen, gilt

  X*⊗J₀ ⊆ R_z, also X*⊗J₀ ⊆ R^c und S_Z⊗J₀ ⊆ G^c.

  Das ist der Gleichheitsfall von PR (2·2 = 4): f_x|_{Y₀} ist für generisches x surjektiv auf L_{Y₀}, das Dimension 4 hat. Antigravitys Alternative K ≠ J₀ in §4, Ansatz 2, entfällt damit.

  Im Zweig γ = 0 folgt G^c = S_Z⊗J₀, denn dim G^c = g − 1 = 4. Damit ist G_z = S_Z⊗J₀ + F r_* mit einer bewegten Produktzeile.

**offen:** q = 5 in beiden Profilen.

### 5.4 Übertragung von HH9, GL und KZ auf m = 8

**hergeleitet.** Der Prüfauftrag aus dem Auftrag für (6,10,15,1,s):

- **HH:** Die Rechnung aus A8-2 §5.1 gibt (8 − d) + 3(8 − ρ⁺) ≤ 8, also ρ⁺ ≥ 6. Bei ρ⁺ = 6 liefert der Gleichheitsschluss aus HH9 Teil 3, mit 8 statt 9, einen konstanten Zweikern in D(v), also s ≥ 2. Für s ≤ 1 folgt ρ⁺ ≥ 7 und damit e ≥ 1. Bei m = 9 war die Lage anders: Dort gab ρ⁺ = 7 den Zweikern, und e ≤ 1 erzwang ρ⁺ = 7. Bei m = 8, ρ = 6 ist ρ⁺ = 6 der einzige Wert mit Zweikern, und den schließt schon e ≥ 1 aus.
- **GL:** Der Beweis hängt nicht von m ab. Bei ρ⁺ = ρ + e folgt dim G^c ≥ 4. Bei q = 5 ist das nach §5.3 ohnehin erfüllt, denn G^c ⊇ S_Z⊗J₀. Ein Widerspruch entsteht nicht.
- **KZ:** Das Lemma braucht einen konstanten Zweikern am generischen Anker, also s ≥ 2. Bei s ∈ {0,1} greift es nicht.

Bei m = 9 hat dieser Weg (6,10,15,1,s) über s ≥ 2 und e ≤ 1 geschlossen. Bei m = 8 und s ≤ 1 trägt er nicht. Abgelegt in `versuche/V-R4M-runde2-scheibe.md`.

### 5.5 (6,10,15,0,2), Nr. 7

**offen, unverändert.** Bei q = 5 ist dim J₀ = 2. SJ greift nur, wenn t = 2 ist; dann gälte K_Π = J₀, also X*⊗J₀ ⊆ R^c. Das ist verträglich mit Antigravitys G^c = S⊗J₀. Ob t = 2 oder t = 3 vorliegt, habe ich nicht entschieden. Antigravity gibt t = 3 an, ohne Begründung im Text.

## 6. Rechnen

Kein Rechenblock. Keine Subagenten, keine Fremdmodell-Anfragen.

## 7. Zustände, die danach noch offen sind

| m | Profil (ρ,l,h,δ,s) | offen | Struktur nach diesem Bericht |
|---|---|---|---|
| 9 | (7,11,16,0,2) | q = 6; γ = 0, 1 | K_Π ∈ Gr(2, J₀) mit Π^⊥⊗K_Π ⊆ R_z für generische Π. Entweder X*⊗K ⊆ R_z mit kommutierenden A₂, A₃ auf H/D(v), oder K_Π bewegt und X*⊗J₀ ⊄ R_z. Dazu §5.5 aus `opus-rest-4m-m9.md`. |
| 8 | (6,8,13,0,2) | q = 5, γ = 0 | Geraden K_Π ⊆ J₀ mit Π^⊥⊗K_Π ⊆ R_z; Antigravity-Restlage |
| 8 | (6,9,14,0,2) | q = 4, 5; γ = 0 | bei q = 4: K_Π = Z*⊗ℓ_Π; Antigravity-Restlage |
| 8 | (6,10,15,0,2) | q = 5, γ = 0 | Antigravity-Restlage (G^c = S⊗J₀, b_* = 3, e = 2) |
| 8 | (6,10,15,1,0) | q = 5 | X*⊗J₀ ⊆ R^c, Gleichheitsfall PR |
| 8 | (6,10,15,1,1) | q = 5 | X*⊗J₀ ⊆ R^c, Gleichheitsfall PR |

Neu geschlossen, relativ zu den Eingängen:

- m = 9: (7,11,16,0,2) bei q = 5.
- m = 8: (6,8,13,0,2) bei q = 4.
- m = 8: (6,10,15,1,0) und (6,10,15,1,1) bei q = 4.

## 8. Prüfpflicht

1. §3 (d): Die Komponenten von 𝓛_Z spannen genau Y₀ auf, und dim Y₀ = 2(m − q). Übernommen aus SLICE; nötig ist nur N_v ∩ N_w = 0.
2. §2: Die generische Basis lässt sich konstant und mit Π ∩ Z = 0 wählen, und codim H_Π ist genau t.
3. §3, Folgerung PR: die Zerlegung L/L_H ≅ (X/Fv)⊗(Y/H) und f_x(Y) ∩ L_H = f_x(H).
4. §4 (i): die Koszul-Zerlegung h = 6 + rk Kos_H.
5. §5.2: die Symmetrieform von Q bei q = 4.

Je Zustand höchstens zwei Ansätze: SJ/PR, dazu für Nr. 8/9 die Übertragung von HH/GL/KZ. Keine Realisierbarkeitsbehauptung, kein Statuswechsel.

## Verbrauch

Keine Subagenten, keine Fremdmodell-Anfragen, kein Rechenblock. Gelesen: `CLAUDE.md`, der Auftrag, `versuche/V-R4M9-schlupf-eins-rho7.md`, `antigravity-rest-4m-m8.md`, `opus-rest-4m-m9.md`, A9-2 §3 und A8-2 §3. `STATUS.md`, `LOG.md` und `pruefvermerke/` habe ich nicht gelesen. Prüfurteile aus dem Projektgedächtnis waren nicht eingeblendet.
