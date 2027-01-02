Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Gruppenpreis mit MRD-Zertifikat

Auftragsnummer `opus-gegenlesung-sechzehner-mrd` (`erkundung/char2-allgemein/auftrag-opus-gegenlesung-sechzehner-mrd.md`). Claude Code (Opus). Lesestand: `main` bei `672051471e353b556f3060c4203c3a9ac469733b` (Merge #2278). Keine Subagenten, keine Fremdmodelle, kein Lean-Lauf.

**Gegenstand.** Dots drei Berichte in der Reihenfolge ihrer Entstehung: `chatgpt-sechzehner-fano-k4.md` (kurz K4), `chatgpt-sechzehner-normalsyndrom.md` (NS), `chatgpt-sechzehner-fano-mrd.md` (MRD). Eingänge: `erkundung/moonshots/claude/fable-sechzehner-satz.md` §§3–4 und `erkundung/a10-a12/fable-beweisarchitektur.md` §§1–5.

**Belegarten.** *hergeleitet*: von mir von Hand nachvollzogen oder neu hergeleitet. *nachgerechnet*: mit meinen eigenen Programmen im Ordner `opus-gegenlesung-sechzehner-mrd/`. Dots Programme habe ich nicht gelesen und nicht benutzt, nur seine Eingabedateien `s0.json` und `k4-actual.json` (siehe Offenlegung). *übernommen*: aus der genannten Datei, nicht nachvollzogen. *vermutet*: ohne Beleg.

---

## Teil 1: Urteil

### 1.0 Gesamturteil

**Die Kette trägt bis m ≥ 16k + 17l im straffen punktdirekten Fall, mit Präzisierungen. Die allgemeine Bilanz ST16Δ trägt ebenfalls.**

- Jeder Schritt von Sechs-Normalen über ND mit CF0, das Acht-Syndrom, die MRD-Reduktion und das Zertifikat bis zum Gruppenpreis GP (S + ΔΩ ≥ 10b) ist hergeleitet.
- Die Rechnungen sind in eigenem Code nachgerechnet. Alle Zahlen des Zertifikats stimmen: 16, 13, 6, 12, 189, 339, 39 = 36 + 3, 3 und der abschließende Nullschnitt.
- Ein universelles Maximalmodell wird nirgends als wirklich gesetzt. Vom festen Modell auf das wirkliche Verfahren gehen nur lineare Bedingungen an die Abbildung T. Sie stammen aus zurückgezogenen Lösungen, die nach ND echte Normalenlösungen sind.
- Die Gegenproben verhalten sich, wie sie müssen:
  - Ohne H-Einschränkung und mit einem vierdimensionalen H schließt das Zertifikat nicht. Täte es das, widerspräche es dem 79er.
  - Unter allen 1395 dreidimensionalen H ⊆ F₂⁶ schließt das Zertifikat für genau die 48 MRD-Unterräume.
  - An fünf echten Verfahren (zweimal 79, 84, 89 und 109) gelten GP, ND, CF0, dim C ≥ 13b − S, dim C_H ≥ 10b − S und die Injektivität von C_H in den Defektraum. Am 79er und am 109er gilt GP mit Gleichheit.

Die Präzisierungen ändern keine Aussage. Sie betreffen Annahmen, die Dot nicht ausschreibt, und Stellen, an denen seine Beschreibung knapp ist (1.2 bis 1.6).

### 1.1 Urteile je Satz und Abschnitt

| Bericht, Stelle | Aussage | Urteil |
|---|---|---|
| K4 §0 | Gruppenrangidentität ρ = S − b für volles Λ | trägt |
| K4 §1 | Satz NK | trägt |
| K4 §2.2 | Viererkreis-Zerlegung, (1) Σ dim B_i ≤ b + s, (2) M_ij ∩ W_c = B_j^c | trägt |
| K4 §§2.3–2.4 | universelles Atom, Transfer ξ ≥ s | trägt mit Präzisierung |
| K4 §2.5 | S + ξ ≥ 10b in der K4-Familie; m ≥ 16k + 17l dort | trägt mit Präzisierung |
| K4 §3.1 | Satz Vervollständigung (VC) | trägt mit Präzisierung |
| K4 §3.2 | der echte 109er | trägt (Brent und alle Kennzahlen nachgerechnet) |
| K4 §3.3, §§4–5 | Farbprojektoren, Suchen, G3/GR | nicht Gegenstand, nicht nachgesehen |
| NS §1 | sechs Normalen | trägt |
| NS §2 | Satz ND mit CF0 | trägt mit Präzisierung |
| NS §3 | SY, 24×33-Syndrom, s ≤ Δ, S + Δ ≥ 10b | trägt |
| NS §4 | CF (feste Zentralfarben) | trägt |
| NS §5 | KP | nicht im Einzelnen nachgesehen; durch GP überholt |
| MRD §1 | Sechs Normalen, ND, CF0 | trägt |
| MRD §2 | Acht-Syndrom, Form (4), Injektivität C → Λ⁶, dim C ≥ 13b − S | trägt mit Präzisierung |
| MRD §3 | MRD-Unterraum, (5), Reduktion von (6) auf (7) | trägt |
| MRD §4 | endliches Zertifikat, GP | trägt mit Präzisierung |
| MRD §5 | Sechzehner-Satz im straffen punktdirekten Fall | trägt |
| MRD §5 | GD für abhängige Klassen | trägt mit Präzisierung |
| MRD §5 | b ≥ 2k + σ₂ + σ₃ + 2l − ΔΩ, ρ ≤ m + 2k + l + σ₁ + σ₂ + σ₃, ST16Δ | trägt; die Zählung passt zu Fable |
| MRD §5 | Kontrolltafel 79, 109 | trägt (nachgerechnet) |

### 1.2 Bericht K4

**§0, Gruppenrangidentität (trägt, hergeleitet).**
- Quelle ist ⊕_B Bild(Λ → F₂^B), von Dimension S. Sie bildet auf die Gleichungen in den 2o formalen rechten Werten ab.
- Ein Kernelement hat an jeder Stelle drei gleiche Koeffizienten. Die gemeinsame Liste erfüllt jede Boxgleichung, liegt also im **vollen** Λ. Also ist der Kern b-dimensional.
- Nachgerechnet: ρ = S − b an allen fünf Verfahren (18, 18, 19, 18, 26).

**§1, NK (trägt, hergeleitet).**
- G_s ist ein Funktional auf E/V₀, das dual zur unabhängigen Klassenbasis ist.
- Für t ≠ s verschwindet G_s R_t(Q) auf der ganzen Ebene von L_t, liegt also in K n_t. Für t = s liegt G_s R_s(P) in P^⊥ \ K n_s.
- Angewandt auf die Boxidentität Σ_t R_t(P) ⊗ f_t = 0 folgt P^⊥ ⊗ f_s im Spann der n ⊗ U_{P,c,n}.
- Die Dualform („die drei Annullatoren summieren direkt“) und die Dimensionsformel habe ich nachgerechnet.
- Gebraucht wird nur die Klassenunabhängigkeit, für jeden Teilraum Λ′.

**§2.2 (trägt, hergeleitet).**
- Dass B_j ⊆ M_ij gilt und die drei M_ij direkt summieren, folgt aus NK an der vollen Box (Q_i, 1).
- Injektivität der Projektionen C → B_i, (1) und (2) folgen wie angegeben.

**§§2.3–2.4 (trägt mit Präzisierung).**
- Die Gewichtung „mit den Basisvektoren u_k des Bildes“ ist richtig. Für λ ∈ W_c gilt λ|_{Ω_e} = Σ_k φ_k(λ) u_k, also Σ_t λ_t x_t(P) = Σ_k φ_k(λ) X_k(P) mit X_k = Σ_t u_{k,t} x_t. Die formalen Stellen haben damit die Koeffizientenfunktionale φ_k, und diese bilden eine Basis von (B_j^c)^⊥.
- Die Injektivität von Ψ folgt wie angegeben:
  - Die Atomklassen sind eine Basis des Atomquotienten.
  - Ihre Bilder sind unabhängig.
  - Dazu kommt die Rechtecknullheit.
- ξ ≥ s folgt, weil (V⊗Ψ) die Farbräume des Atoms injektiv in die wirklichen D_c abbildet.
- **Präzisierung:** Die Kennzahlen des universellen Atoms und seiner s-fachen Kopie habe ich nicht selbst aufgebaut (übernommen). Nachgerechnet habe ich sie nur am echten 109er (m = 22): Farbränge (15, 12, 16), dim V₀ = 42, Klassenrang 24, kein Rechteck V ⊗ x in V₀.
- Für die Kette ist §2.4 entbehrlich. NS §3 zeigt s ≤ ΔΩ unabhängig davon, und MRD ersetzt beide.

**§2.5 (trägt mit Präzisierung).**
- S = 11b − Σ dim B_i stimmt: Zentral ist U = Λ*, an den Außenpunkten ist Farbe 0 leer.
- Zusammen mit (1) und (3) folgt S + ξ ≥ 10b.
- **Präzisierung:** Der Schluss auf m ≥ 16k + 17l in der K4-Familie braucht Straffheit und Punktdirektheit. Dann ist ξ = 0 und ΔΩ = 0, und die Aussage ist ein Sonderfall von GP.

**§3.1 Satz VC (trägt mit Präzisierung).**
- Der Y-Spann hat in Π-Koordinaten das Bild D₁ × D₂ × D₃ und enthält τ_N für N ∈ V₀.
- Jedes zulässige Ω-Produkt hat ein Pfadtupel in D₁ × D₂ × D₃. Nach Abzug eines Y-Anteils ist es τ_N mit [N] gleich seiner Klasse.
- Sind alle Klassen erreicht, so enthält der Spann alle τ_N. Dann liefert eine Basis des Spanns ein Verfahren der Länge Σ dim D_c + 3m.
- **Präzisierung:** Dass die Differenz der beiden einfarbigen Y-Produkte zu P ⊗ x genau τ_{P⊗x} ist, steht nur als Satz da. Ich habe es nicht allgemein ausgeschrieben. Der echte 109er bestätigt die Konstruktion an einem Fall.
- VC ist eine Konstruktion (obere Schranke), kein Kriterium für untere Schranken. Das sagt Dot selbst.

**§3.2, der echte 109er (trägt, nachgerechnet).**
- Brent-Identität exakt, r = 109, m = 22, k = 1, |Ω| = 24.
- (σ₁, σ₂, σ₃) = (0, 1, 1), ΔΩ = 1, b = 3, S = 29, ρ = 26, l = 0.
- Neu gegenüber dem Bericht: ΔΩ = 1 ist ganz Farbüberlappung der Ω-Pfade. Der Punktdefekt je Farbe ist e_tot = 0.
- Den Rang der drei Paarproduktfamilien habe ich nicht nachgerechnet.

### 1.3 Bericht NS und die Lemmata in MRD §1

**Sechs Normalen (trägt, hergeleitet und nachgerechnet).**
- Eine Gerade mit R_n(P) = 0 an einem Punkt hat die Klassensumme [Q ⊗ R_n(P)] = 0. Daher ist eine Normalengruppe entweder ganz aktiv oder ganz leer.
- Fehlen zwei Normalen, so fehlt die dritte durch ihren Schnittpunkt P. Die vier Geraden außerhalb P schneiden sich paarweise in den sechs Punkten ≠ P. Also sind alle vier aktiv oder keine.
- Das lineare R ist konsistent; die vier Kreisgleichungen habe ich ausgerechnet.
- Es gilt Σ_Q Q ⊗ R(Q) = 0 für lineares R, weil Σ_Q Q_i Q_j gerade ist. Daher ist die Form alternierend.
- Die vier Normalen außerhalb P summieren zu null (für P = 4: 4 + 5 + 6 + 7 = 0).
- Nachgerechnet: U_n + U_n′ = Λ* für alle 21 Paare an allen fünf Verfahren.

**ND mit CF0 (trägt mit Präzisierung, hergeleitet und nachgerechnet).** Antworten auf die Fragen des Auftrags:

- **Folgt γ = γ′ an jeder Stelle nur aus der Klassenunabhängigkeit?** Ja.
  - Mit v := g₂ + γP₂ gilt g₀ = v + αP₀, g₁ = v + βP₁ + (γ+γ′)P₂, g₂ = v + γP₂.
  - Damit ist Σ_c g_c ⊗ x_c = v ⊗ (x₀+x₁+x₂) + (Pfade) + (γ+γ′)·P₂ ⊗ x₁, und P₂ ⊗ x₁ vertritt die Klasse [t].
  - Die Gesamtsumme Σ_B Σ_{t∈B} g_B(f_t) ⊗ x_{c,t} ist null. Das gilt schon deshalb, weil Σ_{t∈B} f_t ⊗ x_{c,t} = 0 in U_B ⊗ X ist.
  - Klassenunabhängigkeit gibt also γ_t = γ′_t einzeln. Defektfreiheit, Straffheit oder Punktdirektheit werden dabei nicht benutzt.
- **Ist Z/Z₀ → Defektraum wohldefiniert und injektiv?** Ja.
  - Die Zerlegung g_c(f_t) = v_t + a_{c,t} P_c ist eindeutig, denn die drei Punkte sind paarweise verschieden. Sie hängt linear von g ab.
  - Σ_B P_B ⊗ d_B = Σ_t Σ_c (g_c − v_t) ⊗ x_c = 0, also liegt d im Defektraum.
  - Auf Z₀ ist d = 0, denn Σ_{t∈B} a_B(f_t) x_{c,t} = (a_B ⊗ id)(0).
  - Ist d = 0, so liegen die Koordinatenlisten von v_t im **vollen** Λ. Also ist v_t = v(f_t) global, und g_B − v ist auf U_B punktparallel.
  - dim Z₀ = S + 3b, denn der Schnitt der beiden Anteile ist null.
- **Präzisierungen:**
  1. ND braucht das volle Λ der betrachteten Stellenmenge. Die Klassen müssen nur für die Stellen dieser Menge unabhängig sein. V₀ darf der ganze Pfadraum bleiben, mit Pfaden außerhalb der Menge und auf Y. Das braucht GD.
  2. MRD §1 begründet die verschwindende Summe damit, dass „jedes g_B von einer linearen Abbildung auf Λ* eingeschränkt werden kann“. Das ist unnötig: Die Identität gilt schon in U_B ⊗ X.
  3. Auch mit abhängigen Klassen gilt eine Fassung von ND. Die Abbildung g ↦ (γ_t + γ′_t)_t landet im Raum der Klassenrelationen (Dimension σ₁). Also gilt dim Z − S − 3b ≤ ΔΩ + σ₁ (hergeleitet; für Teil 2).
- Nachgerechnet an allen fünf Verfahren:
  - dim Z − S − 3b = 0, 0, 0, 0 und 1 (109er), jeweils ≤ ΔΩ.
  - CF0 gilt für jede Basislösung von Z an jeder Stelle.

**SY (trägt, nachgerechnet und hergeleitet).**
- Das 24×33-Syndrom: Rang 19, Kokern 5, Kern = 3 globale + 11 punktparallele Richtungen.
- Meine r_e stimmen bitgenau mit Dots Hextafel überein.
- Alle acht Syndrome sind gleich und nicht null. Jede Differenz liegt im Bild von L, kein einzelnes r_e.
- Den Injektivitätsschritt habe ich hergeleitet. Auf i → j ist die erste Komponente in A_i, die zweite in B_j. Daraus folgen b_j ∈ A_i und a_i ∈ B_j für alle i ≠ j, und A_i ∩ A_j = 0, weil U_n = Λ* für n ≠ n₀.

**CF (trägt, hergeleitet).**
- Zwei gleiche Zentralfarben: Die doppelte Farbe ist an jedem Außenpunkt nur auf einer Normale möglich. Nach NK ist ihre Box dort leer. Dann ist die Normale durch den andersfarbigen Zentralpunkt leer, gegen die Sechs-Normalen-Eigenschaft.
- Drei verschiedene: Σ_e dim U_e = S_out, und dim Z − dim Z₀ ≥ 3b.

**KP:** durch GP überholt, nicht im Einzelnen nachgesehen.

### 1.4 Bericht MRD, §§2–4

**Acht-Syndrom (trägt mit Präzisierung, nachgerechnet).** Antworten auf die Fragen des Auftrags:

- **L:** 84 × 63, Rang 39, Kokern 45. Der Kern (Dimension 24) ist genau global + punktparallel. Damit ist das Urbild in §3 bis auf Z₀ eindeutig.
- **Stimmt der Kern von σ(r_B) mit (1, P) ⊗ C_c überein?** Ja. Die 21 Syndrome haben Rang 8. Ihr Kern (Dimension 13) ist als Unterraum von F₂²¹ gleich dem Kern von B ↦ (1, P_B) ⊗ C_c. Verglichen sind die Räume, nicht nur die Dimensionen.
- **Folgt die Form (4) mit der Injektivität C → Λ⁶?**
  - Ja. Der Kern von P ↦ (1, P) auf den sieben Punkten besteht aus den Linearformen P ↦ P·z (nachgerechnet, und von Hand: vier Einsen je Nichtnull-Form). Tensoriert mit Λ ergibt das (4).
  - Die Injektivität folgt, weil bei z = 0 die drei a_(P,c) gleich sind und in ⋂_c M_(P,c) = (Σ_c U_(P,c))^⊥ = 0 liegen.
  - Für (5) wird die Injektivität nicht gebraucht.
- **Gilt dim C ≥ 13b − S?** Ja. C ist der Kern einer Abbildung von ⊕M_B (Dimension 21b − S) in einen Raum der Dimension 8b.
  - Nachgerechnet an den echten Verfahren: dim C = 6, 6, 6, 6, 10 bei den Schranken 6, 6, 5, 6, 10.
  - Beide Beschreibungen von C (über den Kokern von L und über (1, P) ⊗ C_c) liefern denselben Raum.
- **Präzisierungen:**
  1. Dots Beschreibung von r_B ist knapp, lässt sich aber eindeutig lesen:
     - Der Block eines Rahmens hat Bit 0 = Zeile (e, 1) und Bit 1 = Zeile (e, 2).
     - Die inzidenten Rahmen stehen in der globalen Reihenfolge. Bit i der Maske 0x16 bzw. 0x15 gilt für den i-ten davon.
     - So gelesen kommen alle Zahlen heraus.
  2. Die „optionale“ Linienmaske ist für die Kette wesentlich, nicht beliebig. Ohne sie hat der Code K nur Dimension 7 statt 16. Die Syndromschranke wird dann viel schwächer.
  3. Für die Herleitung, dass g in Z liegt, ist die Wahl von r_B gleichgültig. Es genügt, dass r_B nur auf den sechs Rahmen von B sitzt (nachgerechnet).

**MRD-Reduktion §3 (trägt, hergeleitet).**
- H = ⟨17, 34, 28⟩ ist der Graph von x ↦ θx über F₈. Die Bits 0–2 sind z₀ an P = 1, 2, 4, die Bits 3–5 sind z₁. Alle sieben Nichtnull-Elemente haben Rang 2 (nachgerechnet).
- (5) ist eine reine Kodimensionszählung.
- Für a ∈ C_H liegt Σ r_B ⊗ a_B im Bild von L ⊗ id_Λ. Die projizierte Lösung liegt in Z: Die Zeilen eines Rahmens e berühren nur seine drei Boxen, und a_B ∈ M_B verschwindet auf U_e ⊆ U_B.
- Aus d(a) = 0 folgt nach ND g ∈ Z₀. Subtrahiert man v und eine Fortsetzung von P_B a′_B (beide in ker L ⊗ Λ), so gilt h′_B ∈ V ⊗ M_B, und (7) bleibt erhalten.

**Zertifikat §4 (trägt mit Präzisierung).** Antworten auf die Fragen des Auftrags:

- **Bildet jedes echte T die Räume U_e in E_e ab?**
  - Ja, wenn T mit h′ gebildet ist, also nach der Subtraktion aus §3.
  - Für f ∈ U_e ⊆ U_B verschwinden h′_B(f) und f(a_B) an den drei Boxen von e.
  - Die Darstellung modulo P_B in den zwei gewählten Spalten ist zulässig, weil L auf der P_B-Richtung verschwindet.
  - T(f) liegt in K, weil die Gleichung (7) nach Anwenden von f skalar gilt. Es liegt in K_H, weil z(a) ∈ H ⊗ Λ.
- **Folgt T(Λ*) ⊆ ⋂ (E_n + E_n′) aus U_n + U_n′ = Λ*?** Ja. U_n = Σ_{e auf n} U_e, also T(U_n) ⊆ E_n.
- **Sind die zurückgezogenen Lösungen echte Lösungen im Sinn von ND?** Ja.
  - Es gilt U_B = Σ_{e∋B} U_e, denn jede Stelle der Box B hat genau eine Orientierung mit B. Also ist T(U_B) ⊆ W_B, und g_B^(i) ∘ T ist auf U_B definiert.
  - Die Normalengleichungen gelten auf U_e, weil T(U_e) ⊆ E_e und g^(i) sie auf E_e erfüllt. Also liegt der Rückzug in Z, und CF0 gilt an jeder Stelle.
  - γ + γ′ hängt nicht von den Vertretern modulo P_B ab. Eine Änderung von g₂ um P₂ ändert γ und γ′ zugleich, eine Änderung von g₀ oder g₁ ändert α bzw. β. Die Rechnung mit zwei Koordinaten je Box ist daher zulässig.
  - Globale Lösungen liefern γ = γ′ von selbst. Die Wahl der drei Ergänzungen ist also gleichgültig. Ich habe den Schnitt zur Kontrolle auch mit allen 39 Lösungen gerechnet: gleiches Ergebnis.
- **Wird ein universelles Maximalmodell stillschweigend als wirklich gesetzt?** Nein.
  - Vom festen Modell werden nur übertragen: die Flächen E_e als Zielräume, die Paarschnitte und die Bedingungen γ = γ′ auf T(f_t).
  - Dass das 39-dimensionale Lösungssystem von einem Verfahren stammt, wird nirgends benutzt.
  - Die Pruningschritte gelten für **jede** lineare Abbildung mit T(U_e) ⊆ E_e und U_n + U_n′ = Λ*.
- **Präzisierung:**
  - In §4.1 entsteht T erst aus der Annahme d(a) = 0 und aus h′, nicht aus einem beliebigen Urbild h. Bei Dot steht das in §3, §4.1 sagt es nicht noch einmal.
  - Für ein beliebiges h gilt T(U_e) ⊆ E_e nicht.

**Nachbau (nachgerechnet, `zertifikat.py`).**

| Größe | Dot | eigen |
|---|---:|---:|
| rang L, Kokern | 39, 45 | 39, 45 |
| Rang der 21 Syndrome, Kern | 8, 13 | 8, 13 |
| dim K, dim K_H | 16, – | 16, 13 |
| dim E_e (alle 42) | 6 | 6 |
| nach Paarschnitt: Zielraum | 12 | 12 |
| Σ dim W_B | 189 | 189 |
| Variablen, Gleichungen, Rang | 378, –, 339 | 378, 504, 339 |
| Lösungen = global + Ergänzung | 39 = 36 + 3 | 39 = 36 + 3 |
| dim E_e nach CF0 | 3 | 3 |
| abschließender Paarschnitt | 0 | 0 |

### 1.5 Gegenproben (nachgerechnet, `gegenproben.py`, `h_realdaten.py`)

- **Ohne H-Einschränkung** schließt das Zertifikat nicht (Endraum 15, stabil über drei Runden). **Mit H = ⟨17, 34, 28, 1⟩** (Dimension 4) ebenso nicht (Endraum 12).
  - Das muss so sein. Mit dim H = 4 gäbe (5) dim C_H ≥ 11b − S, am 79er also ≥ 2 bei ΔΩ = 0.
  - Ein Schließen dort wäre ein Widerspruch. Die Probe zeigt, dass mein Nachbau nicht „zu stark“ rechnet.
- **Dots eigene Gegenproben:**
  - H = ⟨1⟩ (Rang eins) endet bei Dimension 4, wie bei Dot.
  - H = ⟨17⟩ schließt mit 7 zusätzlichen Normalenlösungen, wie bei Dot.
- **Alle 1395 dreidimensionalen H ⊆ F₂⁶:** Das Zertifikat schließt für genau die 48 MRD-Unterräume (alle Nichtnull-Elemente vom Rang 2) und für keinen der 1347 übrigen.
  - Die Wahl von H ist also nicht beliebig. Bei diesem festen r_B ist die MRD-Eigenschaft genau die Bedingung, unter der der Schluss gelingt.
- **Echte Verfahren gegen alle H:** Bei 883 der 1395 H ist an mindestens einem der fünf Verfahren dim C_H > ΔΩ oder die Defektabbildung nicht injektiv.
  - Für diese H darf das Zertifikat nicht schließen, und es schließt für keines.
  - H = ⟨17, 34, 28⟩ gehört nicht dazu.
  - Die Probe hätte einen Fehler in der Herleitung aus §3 an echten Daten sichtbar machen können. Sie zeigt keinen.
- **Echte Verfahren, H = ⟨17, 34, 28⟩:**
  - dim C_H = 0, 0, 0, 0, 1 bei den Schranken 10b − S = 0, 0, −1, 0, 1.
  - Die Defektabbildung ist injektiv. Beim 109er hat sie Rang 1 = ΔΩ.
  - Nachgerechnet ist die ganze Kette aus §3 an echten Daten: Urbild, Rückzug auf die Stellen, Zerlegung nach CF0, d im Defektraum.

### 1.6 Bilanz (MRD §5)

**GD (trägt mit Präzisierung, hergeleitet).**
- Eine Teilmenge I mit |I| = o − σ₁ und unabhängigen Klassen gibt es, weil die Ω-Klassen E/V₀ erzeugen (Fable W3).
- Λ_I ist der volle Relationsraum von I, mit dim Λ_I ≥ b − σ₁. Die Gruppengleichungen von Λ_I sind solche von Λ, also ρ ≥ ρ_I. Aus G_B^I ⊆ G_B folgt Δ_I ≤ ΔΩ.
- **Präzisierung:** GP muss auf I mit dem **ganzen** V₀ angewandt werden. Das ist zulässig, weil Sechs-Normalen, ND und CF0 nur die Klassenunabhängigkeit der Stellen von I in E/V₀ benutzen (1.3, Präzisierung 1).

**Die beiden Ungleichungen (tragen, hergeleitet).**
- *V₀ → V ⊗ (X/X′) ist surjektiv.* Die Klassen erzeugen E/V₀ und haben Vertreter in V ⊗ X′. Also gilt dim DΩ ≤ dim V₀ − 3l = 3m − o + σ₁ − 3l.
- Σ dim G_B = dim DΩ + ΔΩ: Das Bild von ⊕G_B → E ist DΩ.
- *Untere Schranke für b.* Λ = ker φ, und das Bild von φ liegt im Kern der Summation nach X′ (Dimension Σ dim G_B − w). Mit o = m + k + (σ₁+σ₂+σ₃)/2 folgt b ≥ 2k + σ₂ + σ₃ + 2l − ΔΩ.
- *Obere Schranke für ρ.* Die Matrix der echten rechten Werte hat Spalten im Lösungsraum der ρ Gleichungen, also w ≤ 2o − ρ. Das ergibt ρ ≤ m + 2k + l + σ₁ + σ₂ + σ₃.
- Zusammen mit GD folgt ST16Δ. Die Umformung habe ich Zeile für Zeile nachgerechnet.
- Nachgerechnet an allen fünf Verfahren:
  - beide Ungleichungen;
  - die Identität 2r = 12m − 2o + σ₁ + σ₂ + σ₃;
  - ST16Δ: rechte Seite 16, 16, 16, 16, 22 bei m = 16, 17, 18, 16, 22. Gleichheit gilt an beiden 79ern und am 109er.

**Passt die Zählung zu Fables Definitionen?** Ja.
- σ₁, σ₂ und σ₃ sind wörtlich die aus Fables Satz 1, mit V_path = V = Span der z(t). Sie setzen unabhängige Produkte voraus (W1), wie Dot sagt.
- k = 5m − r, l = m − dim X′ und Λ = ker φ sind Fables Definitionen (Lemma R1, §5), ρ ist Fables Gruppenrang (§4).
- Fables Defektgröße e_tot ist nicht ΔΩ. Es gilt ΔΩ = e_tot + ε_Ω mit dem Farbüberlappungsteil ε_Ω = dim ker(⊕_c DΩ_c → E) ≤ σ₂. Im straffen Fall ist ε_Ω = 0, also ΔΩ = e_tot, und Fables Bilanz b ≥ 2k + 2l − e_tot ist der straffe Sonderfall von Dots Schranke für b.
- „Im straffen Fall ist Punktdirektheit gleichwertig zu ΔΩ = 0“ stimmt, weil V₀ dort direkt ist.

### 1.7 Was ein tragender Satz für die F₂-Geschichte bedeutet

Aus ST16Δ mit k = 1 folgt für jedes binäre Verfahren der Länge 5m − 1 (hergeleitet):

  10(σ₁ + ΔΩ) ≥ (16 − m) + 17l + 8(σ₂ + σ₃),

- für den 69er (m = 14) also 10(σ₁ + ΔΩ) ≥ 2 + 17l + 8(σ₂+σ₃);
- für den 74er (m = 15) also 10(σ₁ + ΔΩ) ≥ 1 + 17l + 8(σ₂+σ₃).

Jeder 69er und jeder 74er hat demnach σ₁ + ΔΩ ≥ 1. Dafür braucht es keinen Rang kleinerer Formate, also weder (IH₁₄) bzw. (IH₁₅) noch die 55, 60, 65, noch Hopcroft–Kerr.

**Was wegfällt.**
- **Straffer Zweig** (14.1, 14.2, 14.3 bei θ = 0; 15.1, 15.2, 15.3 bei θ = 0): In einer straffen Basis ist σ = 0 und ΔΩ = e_tot. Also gilt e_tot ≥ 1 (bei l ≥ 1 sogar e_tot ≥ 2).
  - Der ganze punktdirekte Teil des straffen Zweigs fällt ohne Induktionsannahme.
  - Der straffe Zweig war schon geschlossen: beim 70er über B1–B3, beim 75er über den Sechzehner-Weg mit (IH₁₅) und den zweiten Weg (`weg-siebzig.md` §1.1, `lage-fuenfundsiebzig.md` §1). Neu ist ein zweiter Weg für seinen punktdirekten Teil, der ohne Rangeingänge auskommt.
  - Für den straffen Teil mit Punktdefekt (e_tot ≥ 1) bleiben die bisherigen Wege nötig.
- **Klasse θ ≥ 1** (14.3 bei θ ≥ 1, 14.7, 14.8; 15.3 bei θ ≥ 1, 15.9, 15.10): Nach der Theta-Karte (`moonshots/claude/opus-sechzehner-theta-karte.md`, S2 bei g = 0, übernommen, dort [ger]) hat jede Basis σ₁ ≥ θ + σ₃ ≥ 1. **Kein θ ≥ 1-Zweig fällt damit als Ganzes.**
  - ST16Δ gibt dort nur eine Nebenbedingung. Mit s := |Ω| − m − 1 (beim 69er s = u + d_Ω + q nach der Theta-Karte) ist σ₁ + σ₂ + σ₃ = 2s, und die Bilanz wird zu
    18σ₁ + 10ΔΩ ≥ (16 − m) + 16s + 17l.
  - Bei ΔΩ = 0 und l = 0 heißt das σ₁ ≥ s für s ≤ 9: Mindestens die Hälfte der Fehlmasse σ muss Klassendefekt sein.
  - Ob Register-Zeilen diese Bedingung verletzen, lässt sich aus den Registern nicht ablesen, denn sie führen σ₁ und ΔΩ nicht.

**Was bleibt, solange σ₁ und ΔΩ offen sind.**
- Beim 70er der ganze Baum B4–B41 unverändert (`weg-siebzig.md` §§1.1–1.3), dazu für den straffen Teil mit Punktdefekt B1–B3 auf den bisherigen Eingängen.
- Beim 75er die ganze offene Liste aus `lage-fuenfundsiebzig.md` §2: 15.3 bei θ = 1 Rest 2 (273 ausgerichtete und 484 verdrehte Paletten), 15.3 bei θ ≥ 2 und 34 der 51 Zeilen von {15.9, 15.10}.
- Das Hindernis ist genau der Term −10σ₁ in ST16Δ, der in der Klasse θ ≥ 1 immer mindestens −10 beträgt. Beim straffen Rest kommt der Term −10e_tot hinzu.
- Der Farbüberlappungsteil ε_Ω von ΔΩ kostet netto nur 2, weil ihm +8σ₂ gegenübersteht. Nach ε_Ω ≤ σ₂ gilt:
  m ≥ 16k + 17l + 8σ₃ + 8(σ₂ − ε_Ω) − 2ε_Ω − 10(σ₁ + e_tot).
  Am 109er gilt hier Gleichheit (ε_Ω = σ₂ = σ₃ = 1, e_tot = σ₁ = 0).

---

## Teil 2: Was sich ergibt

1. **(vermutet) Der Preis 9σ₁ in GD ist ein Artefakt des Weglassens.**
   - GD wirft σ₁ Stellen weg und verliert dabei bis zu 9σ₁.
   - Hergeleitet ist nur: Bei abhängigen Klassen liegt γ + γ′ im σ₁-dimensionalen Raum der Klassenrelationen, also gilt dim Z − S − 3b ≤ ΔΩ + σ₁ (1.3, Präzisierung 3).
   - Vermutet: Dasselbe lässt sich ins Zertifikat tragen. Dazu gehören CF0 für die drei Rückzüge modulo der Klassenrelationen und eine entsprechend gelockerte Sechs-Normalen-Eigenschaft. So käme ein Preis der Form ρ ≥ 9b − cσ₁ − ΔΩ mit c deutlich unter 9 heraus.
   - Weil in der ganzen Klasse θ ≥ 1 σ₁ ≥ 1 gilt, ist das der Hebel für die offenen Zweige der 70 und der 75.
2. **(vermutet) Den Punktdefekt vom Farbdefekt trennen.**
   - Das Bild von C_H liegt im Defektraum ker(⊕G_B → E) = (Punktdefekt je Farbe) + (Farbüberlappung).
   - Die nächste Frage: Verschwindet die Projektion des Bildes von C_H auf den Punktdefektteil, oder ist sie durch etwas anderes beschränkt als e_tot?
   - Wenn ja, ginge e_tot nur noch über die Schranke für b ein, nicht mehr in den Preis für ρ (im straffen Fall Koeffizient 9 statt 10). Am 109er liegt der ganze Defekt im Farbteil. Die straffen Sparblöcke haben keinen Defekt. Belege für Punktdefekte fehlen also ganz.
   - Ein echtes Verfahren mit e_tot ≥ 1 als Gegenprobe wäre der erste Test.
3. **(vermutet) Lean-Weg für den straffen punktdirekten Teil ohne Induktion.**
   - Das Zertifikat ist eine feste Rechnung über F₂ ohne Breitenvariable (504 × 378, dazu die Paarschnitte).
   - Die übrigen Schritte (Sechs-Normalen, ND, CF0, Pullback) sind lineare Algebra über allgemeinem Λ.
   - Das könnte der kürzeste Lean-Weg zu „kein straffes punktdirektes binäres Verfahren mit m < 16k + 17l“ für alle k sein, ohne (IH_m).
   - In den Lean-Wegen der 70 und 75 würde es den straffen Zweig auf seinen Punktdefektteil verkürzen.

---

## Programme

Ordner `opus-gegenlesung-sechzehner-mrd/`, nur Python 3 mit Standardbibliothek, exakte Arithmetik über F₂ (Bitmasken). Alles selbst geschrieben.

| Datei | Inhalt | Laufzeit |
|---|---|---|
| `gf2.py` | Rang, Kern, Schnitt, Koordinaten über F₂ | – |
| `fano.py` | Punkte, Normalen, 42 geordnete Rahmen, 21 Boxen | – |
| `zertifikat.py` | L, r_B, Syndrom, Form (4), H, K, E_e, Paarschnitt, Normalensystem, CF0-Schnitt | ~1 s |
| `syndrom24.py` | 24×33-Syndrom aus NS §3.1, Abgleich mit Dots Hextafel | < 1 s |
| `verfahren.py` | fünf echte Verfahren: Brent, σ, ΔΩ = e_tot + ε_Ω, Λ, S, ρ, Sechs-Normalen, Bilanz, ND, CF0, C, C_H, Defektabbildung | ~1 s |
| `gegenproben.py` | H ohne Einschränkung, dim 4, ⟨1⟩, ⟨17⟩, ohne Linienmaske; alle 1395 H | ~23 min |
| `h_realdaten.py` | alle 1395 H gegen die echten Verfahren | ~14 min |

`run.sh` rechnet die drei schnellen Programme und vergleicht mit `referenz.txt`. `run.sh voll` rechnet zusätzlich die beiden langen (je ein Rechenblock unter 30 Minuten) und vergleicht mit `referenz-voll.txt`. Eingaben (nur gelesen):
- `erkundung/steigung-fuenf/pappus/3x2x16-r79-gf2.json`, `3x2x17-r84-gf2.json`, `3x2x18-r89-gf2.json`;
- aus Dots Ordner `chatgpt-sechzehner-fano-mrd/` die Dateien `s0.json` (79er) und `k4-actual.json` (109er; Kodierung: A-Bit 2i+j, B-Bit mj+k, C-Bit mi+k, am Brent-Test erkannt).

## Offenlegung

- Gelesen: `CLAUDE.md`, Abschnitt 5 und die Gliederung von `PROTOKOLL.md`, der Kopf von `STATUS.md` und das Ende von `LOG.md`. Das Ende des Logbuchs enthält die Zusammenfassung des Begleitchats zu Dots drei Berichten, ohne Urteil.
- Gelesen ist außerdem der Anfang von `begleitchat-lauf-sechzehner-dot.txt` mit Ausgaben von Dots Prüfern (Gale-Zahlen, K4-Kennzahlen). Die Zahlen des MRD-Zertifikats standen ohnehin im Bericht.
- Von Dots Prüferordnern habe ich nur die Dateilisten und die beiden JSON-Eingaben gesehen, keinen Programmtext.
- Für den Abschnitt 1.7 habe ich `weg-siebzig.md` §1, `lage-fuenfundsiebzig.md` §§1–4 und Ausschnitte der Theta-Karte gelesen.
- Dot ist ein Modell von OpenAI. Eine Gegenlesung durch dieselbe Modellfamilie liegt hier nicht vor.
