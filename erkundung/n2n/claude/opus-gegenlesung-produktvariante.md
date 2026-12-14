Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Produktvariante der Steigungsschranke für ⟨n,2,m⟩ über endlichen Körpern

**Gegenstand.** Der Beweisvorschlag aus `erkundung/n2n/chatgpt-produktvariante.md` (im Folgenden „Produktvariante“, Gleichungsnummern von dort):

R_{F_q}(⟨n,2,m⟩) ≥ ⌈(n+2+ε)·m⌉ für m ≥ n ≥ 4, mit ε = (n−3)/((n−1)(q²+q)) für n ≥ 5 und ε = 2/(18(q²+q)−5) für n = 4.

Er stützt sich auf §§1, 2.2, 2.3 von `erkundung/n2n/chatgpt-spektralschranke-reichweite.md` („Reichweite“) und auf Jason Yang, arXiv:2609.14393v3 („Yang“).

**Kurzantwort.** Alle fünf Punkte tragen. Eine Lücke, die eine Reparatur verlangt, habe ich nicht gefunden. Es bleiben Präzisierungen (§7). Zwei davon betreffen eine Formalisierung unmittelbar. Erstens: Tragend ist die Injektivität der Diagonaloperatoren T_u auf J für die ursprünglichen Richtungen u. Ohne sie brechen die Ketten (10) und (16) im Spielzeugmodell (§8, Kontrolle 3). Die Produktvariante leitet diese Injektivität aber aus der starken Normalisierung (1) ab. Zweitens: Die Bedingung x₀ ∉ FU₀ in §2.1 wird nicht gebraucht. Die Rechnungen fanden in 92 Spielzeuginstanzen und 85 Läufen mit echten Verfahren keine Verletzung. Die Elimination ist für die benutzten Ungleichungen exakt. Diese Gegenlesung ist keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status.

| Punkt | Gegenstand | Ergebnis |
|---|---|---|
| 1 | (6)–(10): Produkt über ursprünglichen Richtungen eines dreidimensionalen U₀, Kosten je Schritt ≤ ρ (dasselbe ρ wie in (5)), q²+q Bedingungen | trägt |
| 2 | (13)–(15): Rückkehrkosten t+κ mit wechselndem Partner w, dim(I_u ∩ I_w) ≤ t, κ-dimensionaler Kern von F_w auf Y/D | trägt |
| 3 | (16): s−2 Bedingungen, Übergang V → J → F^r bei den letzten beiden Faktoren | trägt |
| 4 | §2.5: κ ≤ t über G und Σ | trägt |
| 5 | Elimination zu (18A+13)e, Konstanten und Tabellen | trägt |

## 0. Lesestand und Offenlegung

- Zweig `claude/compassionate-mccarthy-fgkxfd`, Stand gleich `main` @ `171de21e18e0f74cf74c82a088e343729d4df896` (Merge PR #1155).
- `CLAUDE.md` (Blob `bf4689e7f1a5`).
- Produktvariante: vollständig gelesen (Blob `8a318b4cb6bf`).
- Reichweite: §2.2 und §2.3 gründlich, §1.1 und §2.1 zum Abgleich der Notation (Blob `e596b5a2258721a4eb9c29af4e57101f6c298efc`, derselbe Blob wie im Lesestand der Produktvariante).
- `erkundung/n2n/claude/opus-gegenlesung-spektralschranke.md`: vollständig gelesen, samt Skripten im Anhang (Blob `5a75f3198978`). Die Hilfsroutinen aus `ff.py` habe ich für die Erweiterungskörper GF(p^k) neu gefasst (`gfq.py` unten). Die Prüflogik von Skript D (Kette, Kontrolllauf) habe ich übernommen und auf das Produkt umgestellt.
- Yang: PDF von arxiv.org/pdf/2609.14393v3 (SHA-256 `d556d15cdb8e684a6b3e8e53d2ee530e120bd5be9c48a2fd8dd15f6a01f1c010`), als Text extrahiert am 14.12.2026. Gelesen: Satz 2, Lemmata 6, 8, 9, 10 (mit Gl. (1), (2)), 11, 13, 14, 15 und §4.2.1.
- Echte Verfahren: die 17 JSON-Dateien unter `erkundung/katalog-export/bausteine/`, alle vom Format ⟨3,2,m⟩. Um das Format der Einträge zu verstehen, habe ich die ersten 80 Zeilen von `erkundung/katalog-export/pruefe.py` gelesen (Kopfkommentar, GF(2)[t]-Hilfsroutinen). Die Brent-Gleichungen prüfe ich in meinem Skript selbst.
- **Eingeblendet, nicht benutzt (Regel 12):**
  - Verzeichnisauflistungen von `erkundung/n2n/`, `erkundung/n2n/claude/`, `erkundung/katalog-export/` und `versuche/` zeigten Dateinamen, darunter Lesenotizen des Begleitchats (unter anderem zur Produktvariante und zur früheren Opus-Gegenlesung). Ich habe keine davon geöffnet.
  - `git log` zeigte den Betreff „Begleitchat legt die Produktvariante mit Lesenotiz ab“.
  - Die Produktvariante nennt im Lesestand eine Lesenotiz und einen „Vorschlag von Dot“. Die Reichweite nennt einen Eintrag aus `STATUS.md` (B-043) samt Status.
  - Nichts davon geht in die Punkte 1–5 ein.
- Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit der Skripte zusammen etwa 100 Sekunden.

## 1. Rahmen und Abgleich mit Yang

Notation wie in der Produktvariante: K = F_q, F = K(z), p = (1,z), v = (−z,1)ᵀ, a_t(x) = α_t(xp), B(y)_t = β_t(v yᵀ), f_x(y) = a(x) ⊙ B(y). Wegen pv = 0 gilt W f_x(y) = x(pv)yᵀ = 0. Für u ∈ Kⁿ ist a_t(u) = α_t(u e₀ᵀ) + z·α_t(u e₁ᵀ) = A_t(u) + z·C′_t(u) mit K-Linearformen A_t, C′_t. Nur an dieser Stelle geht die Endlichkeit des Grundkörpers ein.

Abgleich mit Yang (PDF-Text):
- Lemma 10 braucht für Gl. (1) nur D(e₀,₀) invertierbar, hier also a(x₀) voll getragen. Die starke Normalisierung wird in Lemma 10 nicht benutzt. (3) gilt deshalb für **jedes** voll getragene x₀.
- Lemma 11 ist eine reine Rangaussage über beliebige lineare Abbildungen. Die Sternform (4) ist lineare Algebra in einer Basis mit rk F₁ = ρ. Sie ist in der früheren Gegenlesung (§4 dort) nachgerechnet; ich habe die Herleitung hier erneut nachvollzogen.
- Lemma 15: Aus Direktheit der Bilder und Maximalrang folgert Yang N = ker F_i für alle i und dann mit F_j(u_i) = F_i(u_j) und im F_i ∩ im F_j = 0 die Rückkehr u_i ∈ N. Die Produktvariante quantifiziert genau diese beiden Schritte: im F_u ∩ im F_w = 0 wird zu (15), N = ker F_i zu κ ≤ t (§2.5). Yangs Abschluss über Lemma 9 (algebraisch abgeschlossen, Eigenvektor) wird durch das Annihilationsprodukt (8) ersetzt.
- Satz 2 wird für ε nicht gebraucht, nur für die Lesart von (5) als Defektbilanz (e = n−3+b).

Die starke Normalisierung (1) mit der festen Zeile p = (1,z) ist in der früheren Gegenlesung (§1 dort) nachvollzogen; ich habe das Argument hier erneut gelesen. Für die Skripte halte ich fest: Das Argument braucht von z nur, dass z keine Nullstelle eines Nichtnullpolynoms über K vom Grad ≤ n ist, denn der Minor ist homogen vom Grad n mit Koeffizienten in K. Deshalb darf ich in den Rechnungen F = K(z) durch einen endlichen Erweiterungskörper L = GF(p^k) mit [K(z):K] > n ersetzen (§8). Der ganze Beweis läuft dann wörtlich über L.

## 2. Punkt 1: annihilierendes Produkt (6)–(10)

**(6), (8).** U₀ = ⟨e₀,e₁,e₂⟩_K hat q²+q+1 projektive Richtungen. Für jede Koordinate t hat die K-lineare Abbildung U₀ → K², u ↦ (A_t(u), C′_t(u)), wegen 3 > 2 einen Kern ≠ 0. Ein Kernvektor ist bis auf einen Skalar aus K^* ein Repräsentant u ∈ 𝒰. Für ihn gilt a_t(u) = 0 als Element von F, nicht erst nach Spezialisierung von z. Damit verschwindet ∏_{u∈𝒰} a_t(u) für jedes t, also ∏ T_u = 0 auf ganz F^r. Die Nenner a_t(x₀) sind ≠ 0. Skript `p3_elimination.py` (a) prüft das erschöpfend für q = 2, 3, 4, 5: Über alle Paare (A, C) von Linearformen auf K³ gibt es keine Ausnahme. Für ein zweidimensionales U₀ gibt es dagegen Ausnahmen, nämlich 6 von 15, 48 von 80, 180 von 255 und 480 von 624 Paaren. Die Dimension drei ist also die kleinste, die trägt.

Benutzt wird nur, dass α_t bis auf einen Nichtnullfaktor K-rational ist. Eine Skalierung von α_t ändert das Nullstellenmuster von a(u) nicht. Das deckt sich mit dem Satz der Produktvariante über einen „festen Koeffizientenvorrat“.

**(9).** Für x = c₀x₀ + Σ_{i≥1} c_i x_i gilt f_x = c₀ f_{x₀} + Σ c_i f_{x_i}, modulo J also F_x = Σ_{i≥1} c_i F_i mit c_i ∈ F. Ferner {j ∈ J : T_x j ∈ J} = f_{x₀}(ker F_x), denn T_x f_{x₀}(y) = f_x(y). Die Kodimension ist rk F_x ≤ ρ, mit ρ wie in (2) als Maximum über F^{n−1}.

**Dasselbe ρ wie in (5).** ρ hängt nur von J = f_{x₀}(Y) ab, also nur von x₀, nicht von der Basisergänzung. (3) gilt für jedes voll getragene x₀ (§1). (4) gilt in jeder Ergänzung mit rk F₁ = ρ. (5), (9) und (10) sprechen also über dieselbe Zahl, und x₀ muss außer dem vollen Träger nichts erfüllen. Der generische Minorenübergang der Reichweite (§2.1 dort) entfällt tatsächlich.

**Kette.** V_i = {j ∈ V_{i−1} : P_i j ∈ J} ist das Urbild von f_{x₀}(ker F_{u_i}) unter der linearen Abbildung P_{i−1}|_{V_{i−1}} : V_{i−1} → J. Die Kodimension wächst je Schritt also um höchstens ρ. Induktiv ist P_i auf V_i injektiv mit Bild in J. Grund: T_{u_i} ist auf J injektiv, weil T_u f_{x₀}(y) = f_u(y) ≠ 0 für y ≠ 0 nach (1). Ist V_{s−1} ≠ 0, so ist P_{s−1}j ∈ J ∖ {0} und T_{u_s}P_{s−1}j ≠ 0, im Widerspruch zu (8). Also m ≤ (s−1)ρ = (q²+q)ρ.

**Zahl der Bedingungen.** Es sind genau s−1 = q²+q. Ein weiterer Faktor lässt sich hier nicht einsparen: Nach T_{u_{s−1}} liegt der Vektor nur in f_{u_{s−1}}(Y) ⊆ ker W, und auf ker W ist T_{u_s} nicht injektiv. Bei (16) ist das anders, weil dort schon der Startraum V unter allen T_u nach J geht (§4).

**Folgerung.** Mit (5) folgt (n−1)e ≥ (n−3)ρ ≥ (n−3)m/(q²+q), also ε wie behauptet. Die Kombination mit Yangs additiver Schranke als Maximum ist richtig.

**Rechnungen.**
- Spielzeugmodelle, `p1_spielzeug.py`: 92 Instanzen mit n = 3, 4, 5 und q = 2, 3. In allen gilt die Hypothese H (T_u auf J injektiv für alle u ∈ 𝒰). Jeder Kettenschritt kostet höchstens ρ, die Kette stirbt nach s−1 Bedingungen, und (10) gilt. Das größte beobachtete m/ρ ist 3,5 (Monome vom Grad ≤ 5 in zwei Diagonalen), bei s−1 = 6 bzw. 12.
- Echte Verfahren, `p2_katalog.py`: 85 Läufe, (8) und (10) überall erfüllt, größtes m/ρ = 1,5.
- Kontrolle 1 (U₀ zweidimensional, s = q+1): Das Produkt lässt 28 bis 60 von 90 Koordinaten stehen. In 3 von 8 Läufen überlebt die Kette ihre q Bedingungen.
- Kontrolle 2 (q²+q+1 zufällige Richtungen aus L statt aus K): Das Produkt annulliert keine Koordinate.

**Ergebnis Punkt 1: trägt.**

## 3. Punkt 2: Rückkehrkosten (13)–(15)

**Größen.** D = ∩_x ker F_x ist basisunabhängig. Für **jedes** w mit rk F_w = ρ gilt D ⊆ ker F_w und dim ker F_w = m−ρ. Also ist dim(ker F_w / D) = m−ρ−d = κ unabhängig vom Partner. κ = codim_N D für N = ker F₁ ist der Spezialfall w = x₁. Die Schranke κ ≤ 2δ (12) folgt, weil das Bild von N → Q², y ↦ (F₂y, F₃y), in F₂(N) × F₃(N) liegt.

**(13).** Für y ∈ D liegt f_x(y) in J, also ist E_x : D → Y wohldefiniert und linear. Aus f_{x₀}(E_x y) = f_x(y) = T_x f_{x₀}(y) folgt f_w(E_x y) = T_w T_x f_{x₀}(y). Das ist symmetrisch in x, w, weil Diagonaloperatoren kommutieren. E_x y muss nicht in D liegen; F_w ist auf ganz Y erklärt. **Stimmt.**

**Wahl des Partners.** Die γ ∈ F³ mit rk Σγ_iF_i = ρ bilden eine nichtleere Zariski-offene Menge (nicht alle ρ-Minoren verschwinden). Die Bedingung w ∉ ⟨x₀,u⟩ ist ebenfalls offen und nicht leer. F ist unendlich, also gibt es ein w mit beiden Eigenschaften. Der Partner liegt über F und gehört nicht zum Produkt (8). Für jedes u darf ein anderer Partner gewählt werden, weil t, κ und D nicht vom Partner abhängen.

**(15).** Mit x₀, u, w, v′ als Basis ist jedes F_x eine Kombination von F_u, F_w, F_{v′}, also I_u + I_w + I_{v′} = im L. Dann gilt l ≤ dim(I_u + I_w) + dim I_{v′} = dim I_u + dim I_w − dim(I_u ∩ I_w) + dim I_{v′} ≤ 3ρ − dim(I_u ∩ I_w). Das braucht nur rk ≤ ρ für alle drei, nicht die Maximalität von w. **Stimmt.**

**(14).** F_w(E_u y) liegt in I_w und ist nach (13) gleich F_u(E_w y) ∈ I_u. Also hat F_w ∘ E_u|_D Rang ≤ t. Sei φ : D → Y/D, y ↦ E_u y + D. Ihr Kern ist der Rückkehrraum {y ∈ D : E_u y ∈ D}. F_w induziert F̄_w : Y/D → Q mit dim ker F̄_w = κ (hier wird rk F_w = ρ gebraucht). Dann ist rk φ = rk(F̄_w ∘ φ) + dim(im φ ∩ ker F̄_w) ≤ t + κ. **Stimmt.**

Der Unterschied zur Paarroute der Reichweite liegt an der richtigen Stelle. Dort musste das feste Paar ohne x₁-Anteil in der Basis stehen; sonst ging die Inklusion F₁(E₂D+E₃D) ⊆ I₁ ∩ (I₂+I₃) verloren (frühere Gegenlesung, §3b). Hier wird F_w(E_u y) direkt mit dem Partner w gebildet, und es entsteht keine Basisbedingung an u.

**Rechnungen.**
- Spielzeugmodelle (n = 4 und das n = 3-Analogon mit zwei Abbildungen F₁, F₂, Beweis wörtlich gleich), 48 Instanzen mit d > 0: (13) gilt als Matrixidentität, dim(I_u ∩ I_w) ≤ t und rk F_wE_u ≤ dim(I_u ∩ I_w) gelten, (14) gilt für alle u ∈ 𝒰.
- In den n = 3-Monommodellen wird (14) mit Gleichheit angenommen (Rückkehrkosten = t+κ). Die Abschätzung ist dort scharf.
- Echte Verfahren, n = 3-Analogon: d bis 6, Rückkehrkosten bis 6 bei t+κ bis 15.

**Ergebnis Punkt 2: trägt.**

## 4. Punkt 3: Kette auf dem gemeinsamen Kern (16)

- V = f_{x₀}(D) ⊆ J. Für u ∈ 𝒰 gilt T_u V = f_u(D) ⊆ J, weil D ⊆ ker F_u.
- {v ∈ V : T_u v ∈ V} = f_{x₀}({y ∈ D : E_u y ∈ D}). Nach (14) ist die Kodimension ≤ t+κ.
- Die Kette W_i = {v ∈ W_{i−1} : P_i v ∈ V}, i = 1, …, s−2, ist wie in Punkt 1 je ein Urbild unter P_{i−1}|_{W_{i−1}} : W_{i−1} → V. Es gilt dim W_{s−2} ≥ d − (s−2)(t+κ).
- Übergang bei den letzten beiden Faktoren: Für 0 ≠ v ∈ W_{s−2} ist P_{s−2}v ∈ V ∖ {0}. T_{u_{s−1}} bildet V ohne Bedingung nach J ab und ist dort injektiv (V ⊆ J, Hypothese H). T_{u_s} ist auf J injektiv. Also P_s v ≠ 0, im Widerspruch zu (8).
- Damit d ≤ (s−2)(t+κ) = (q²+q−1)(t+κ). **Stimmt.**
- Randfälle: d = 0 ist trivial. t+κ = 0 erzwingt d = 0, also ρ = m. Das ist Yangs Lemma 15 im Gleichheitsfall.

Rechnungen: In allen Instanzen mit H und d > 0 (Spielzeug und echte n = 3-Analoga) kostet jeder Schritt höchstens t+κ, und die Kette auf D stirbt nach genau s−2 Bedingungen. Das größte beobachtete d/(t+κ) ist 3, bei s−2 = 5 bzw. 11.

**Kontrolle 3 (H verletzt).** Monommodelle vom Grad K ≥ s−1 = 6 über GF(2). Dort liegt ∏_{u′≠u} T_{u′} w in J und im Kern von T_u. Die Rechnung bestätigt, dass dieser Vektor nicht null ist, also H verletzt ist.
- Bei K = 6 und 7 überleben beide Ketten.
- Bei K = 9 (n = 3) und K = 8 (n = 4) ist J unter allen T_x invariant. Dann gilt ρ = 0 bei m = 41 bzw. 103, und (10) wie (16) sind verletzt.

Die Injektivität auf J ist also die tragende Hypothese. Die Produktvariante begründet sie mit (1).

**Ergebnis Punkt 3: trägt.**

## 5. Punkt 4: κ ≤ t (§2.5)

- G : Y → I₁ ⊕ I₂ ⊕ I₃ (externe Summe) hat Kern D, also rk G = m−d = ρ+κ.
- ΣG = F₁+F₂+F₃ = F_{x₁+x₂+x₃} ist ein Pencil-Mitglied, also rk(ΣG) ≤ ρ. Daraus folgt dim(im G ∩ ker Σ) = rk G − rk(ΣG) ≥ κ.
- Σ ist surjektiv auf im L, also dim ker Σ = Σ_i dim I_i − l ≤ 3ρ − l = t.
- Zusammen κ ≤ t. Nötig sind nur rk F₁ = ρ (für rk G = ρ+κ) und rk F₂, rk F₃ ≤ ρ. Es gibt keine Körper- oder Charakteristikannahme. **Stimmt.**

Für t = 0 ist das Yangs Schluss N = ker F_i. Rechnungen: κ ≤ t gilt in allen Instanzen. κ > 0 kommt in 28 Spielzeuginstanzen vor. Gleichheit κ = t > 0 tritt im n = 3-Analogon auf (t = κ = 1 und t = κ = 2), die Ungleichung ist dort also scharf. In den echten Verfahren ist überall κ = 0.

**Ergebnis Punkt 4: trägt.**

## 6. Punkt 5: Elimination und Tabellen

- (17): Aus l = 3ρ − t ≤ dim Q = m+e und ρ = m−d−κ folgt 2m ≤ e + t + 3d + 3κ. **Stimmt.**
- Mit (16), A = Q_q − 1: 2m ≤ e + 3A(t+κ) + t + 3κ.
- Mit κ ≤ t ist t + 3κ ≤ 2(t+κ). Daraus 2m ≤ e + (3A+2)(t+κ) ≤ (18A+13)e = (18Q_q−5)e nach (12). **Stimmt.**
- Exakte Optimierung (`p3_elimination.py` (b), Eckenaufzählung in Brüchen) unter t, κ, δ, d ≥ 0, t+2δ ≤ 6e, κ ≤ 2δ, κ ≤ t, d ≤ A(t+κ), 2m ≤ e+t+3d+3κ: Das Maximum von m/e ist genau (18Q_q−5)/2 für q = 2, 3, 4, 5, 7. Es wird bei t = κ = 3e, δ = 3e/2 angenommen; alle drei Strukturschranken sind dort zugleich scharf.
- Ohne κ ≤ t ergibt sich (18Q_q+1)/2 (bei t = 0, κ = 6e). Mit q³ statt A ergeben sich (18q³+19)/2 und mit κ ≤ t (18q³+13)/2, wie in der Produktvariante angegeben.
- Die Konstante ist für diese Ungleichungen exakt. Eine bessere verlangt neue Struktureingaben.
- Tabellen: Alle Einträge der Tabelle in §1.4 (zwölf Paare Produkt/Spektral) und der Tabelle in §2.5 (2/163, 2/109, 2/103; 2/505, 2/217, 2/211; 2/1171, 2/361, 2/355) stimmen. Der Faktor q²/(q+1) für n ≥ 5 stimmt (geprüft für n = 5…11, q = 2…5). 6 + 2/103 ≈ 6,019417 stimmt.
- Zur Einordnung, nicht als Einwand: Die neue Schranke übertrifft Yangs additive Schranke (n+2)m+n−3 erst ab m ≥ 52 (n = 4, q = 2), m ≥ 25 (n = 5), 31 (n = 6), 37 (n = 7), 43 (n = 8). Für q = 3, 4 liegen die Schwellen höher (`p3_elimination.py`, letzte Zeilen).

**Ergebnis Punkt 5: trägt.**

## 7. Präzisierungen (keine Reparatur nötig)

1. **Tragende Hypothese.** Benutzt wird von der starken Normalisierung nur: T_u ist auf J injektiv für u ∈ 𝒰 (in (10) und (16)), und E_x ist injektiv (nur für die Wohldefiniertheit). Kontrolle 3 zeigt, dass beide Ketten ohne diese Injektivität brechen. Eine Formalisierung sollte (1) mit p = (1,z) als eigenen Hilfssatz führen, mit der Voraussetzung, dass die α_t über K definiert sind.
2. **x₀ ∉ FU₀ ist entbehrlich.** Liegt ein u ∈ 𝒰 in Fx₀, so ist T_u ein Skalar und E_u ebenfalls. Die Rückkehrkosten sind dann 0, und der Partner braucht nur w ∉ ⟨x₀,u⟩. Die Bedingung schadet nicht; sie ist eine zusätzliche offene Bedingung.
3. **Maximalität des Partners.** In (15) reicht rk ≤ ρ für u, w, v′. rk F_w = ρ wird erst für dim ker F̄_w = κ gebraucht. Ein Partner mit kleinerem Rang gäbe nur t + κ + (ρ − rk F_w).
4. **m ≥ n.** Die Kette für ε benutzt m ≥ n nicht: (3), (4), (10), (11)–(19) gelten für jedes m. m ≥ n geht nur über Satz 2 und Lemma 14 in die Lesart von (5) als Bilanz ein. Ich behaupte damit nichts Neues; die Aussage (E) bleibt wie formuliert.
5. **Feldgröße.** q ist die Größe des Körpers, über dem die Zerlegung definiert ist. Für eine Zerlegung über F_{q^k} gilt die Rechnung mit q^k. Die Produktvariante sagt das in §1.3 selbst.
6. **(16) gegenüber (10).** Den zweiten freien Faktor gibt es in (16), weil schon der Startraum V unter **jedem** T_u nach J geht. In (10) gilt das für den Startraum J nicht. Die beiden Zählungen s−1 und s−2 sind also beide richtig und nicht austauschbar.

## 8. Rechenkontrollen

Alle Skripte stehen im Anhang. Sie brauchen nur Python 3 und numpy. Die Arithmetik in GF(p^k) ist eigene: Log-/Exp-Tabellen zu einem primitiven Polynom, Addition ziffernweise zur Basis p. Die Großkörper sind L = GF(2¹⁶) für q = 2 und q = 4 (GF(4) ⊂ GF(2¹⁶)), GF(3¹⁰) für q = 3 und GF(5⁷) für q = 5. z ist jeweils das primitive Element, vom Grad 16, 8, 10 bzw. 7 über K, also > n (§1).

ρ wird als Maximum über den Rang von F₁ und vier zufällige Pencil-Mitglieder bestimmt. Wegen |L| ≥ 59049 trifft das das generische Maximum mit überwältigender Wahrscheinlichkeit (Schwartz-Zippel). Ein Beweis ist das nicht; es ist eine Plausibilitätskontrolle.

| Skript | Inhalt | Ausgabe |
|---|---|---|
| `gfq.py` | GF(p^k), Rang, Kern, Spaltenraum, Schnitt, Lösen | Selbsttest: Körperaxiome, Inverse, Rang |
| `kern.py` | alle Größen und Prüfungen für ein Modell (a, B, optional W) | — |
| `p1_spielzeug.py` | Spielzeugmodelle R, M, O, MO; Kontrollen 1–3 | 92 Instanzen mit H, 0 verletzte Prüfungen; t > 0 in 60, κ > 0 in 28, d > 0 in 48 Instanzen (n ∈ {3,4}); Kontrollen wie in §§2, 4 |
| `p2_katalog.py` | 17 Bausteine ⟨3,2,m⟩; ⟨4,2,m⟩ und ⟨5,2,m⟩ als Zeilensumme mit ⟨1,2,m⟩; zufälliger Basiswechsel über K | 85 Läufe, Brent-Gleichungen erfüllt, 0 verletzte Prüfungen |
| `p3_elimination.py` | (8) erschöpfend; exakte Elimination; Tabellen; Schwellen | siehe §§2, 6 |

**Spielzeugmodelle.**
- Aufbau: a_t(x) = A_t·x + z·C_t·x mit zufälligen A_t, C_t über K und x₀ zufällig mit vollem Träger. J wird aus Diagonalen P_i = T_{b_i} zufälliger Richtungen gebaut.
- R: zufälliges J.
- M: Monome vom Grad ≤ K in den P_i, angewandt auf w. Das ergibt t > 0, d > 0, κ = 0.
- O: Gruppen (w, P_i w − λ_i v) mit gemeinsamer Bildgeraden v. Das ergibt κ > 0.
- MO: beides.
- Ohne W sind (3), (4), (11), (12) und (17) hier nicht testbar. Geprüft werden (8), (9), (10), (13)–(16) und κ ≤ t, κ ≤ (n−2)δ, κ = codim_N D.

**Echte Verfahren.** Für n = 3 sind t, κ, d und die Prüfungen (14), (16), κ ≤ t die n = 3-Analoga: dieselben Beweise mit zwei Abbildungen F₁, F₂, t = 2ρ − l. Die Aussagen der Produktvariante für n = 4 sind das nicht. Für die zusammengesetzten ⟨4,2,m⟩ und ⟨5,2,m⟩ ergibt sich in allen Läufen ρ = m und d = κ = δ = 0. Dort sind (14) und (16) nur trivial getestet; (3), (4), (5), (8)–(12) und (17) dagegen echt. Nicht triviale Tests von (14) und (16) liefern nur die Spielzeugmodelle und die n = 3-Analoga. Der Basiswechsel über K ändert keine der gemessenen Größen.

Auszug (n = 3; bei n = 4: ρ = m, d = 0, Prüfungen 20/20; bei n = 5: ρ = m, Prüfungen 8/8):

| Verfahren | q | r | e | ρ | l | h | t | κ | d | max. Rückkehrkosten |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 3x2x3-r15-z-hk3 | 2 | 15 | 0 | 2 | 3 | 2 | 1 | 0 | 1 | 1 |
| 3x2x3-r15-z-hk3 | 3 | 15 | 0 | 3 | 3 | 3 | 3 | 0 | 0 | 0 |
| 3x2x4-r20-z-hk4 | 2, 3 | 20 | 0 | 3 | 4 | 3 | 2 | 0 | 1 | 1 |
| 3x2x5-r25-z-hk5 | 2, 3 | 25 | 0 | 4 | 5 | 4 | 3 | 0 | 1 | 1 |
| 3x2x13-r64 (f2t / z2) | 4 / 3 | 64 | −1 | 10 | 12 | 10 | 8 | 0 | 3 | 3 |
| 3x2x14-r69 (f2t / z2) | 4 / 3 | 69 | −1 | 11 | 13 | 11 | 9 | 0 | 3 | 3 |
| 3x2x15-r74 (f2t / z2) | 4 / 3 | 74 | −1 | 12 | 14 | 12 | 10 | 0 | 3 | 3 |
| 3x2x16-r79 (f2t / z2) | 4 / 3 | 79 | −1 | 13 | 15 | 13 | 11 | 0 | 3 | 3 |
| 3x2x16-r79-gf2-binaryTerms16 | 2 | 79 | −1 | 11 | 15 | 11 | 7 | 0 | 5 | 5 |
| 3x2x17-r84-gf2-terms17 | 2 | 84 | −1 | 12 | 16 | 12 | 8 | 0 | 5 | 5 |
| 3x2x18-r89-gf2-binaryTerms18 | 2 | 89 | −1 | 13 | 17 | 13 | 9 | 0 | 5 | 5 |
| 3x2x25-r123 (f2t / gf3 / z6) | 4 / 3 / 5 | 123 | −2 | 19 | 23 | 19 | 15 | 0 | 6 | 6 |

Beispiele aus den zusammengesetzten Verfahren:

| Verfahren | q | n | r | e | ρ | l | h | t | (3): (n−1)e ≥ h−l | (11): t+2δ ≤ 6e |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| hk4 ⊕ ⟨1,2,4⟩ | 2 | 4 | 28 | 4 | 4 | 8 | 11 | 4 | 12 ≥ 3 | 4 ≤ 24 |
| binaryTerms16 ⊕ ⟨1,2,16⟩ | 2 | 4 | 111 | 15 | 16 | 31 | 43 | 17 | 45 ≥ 12 | 17 ≤ 90 |
| poly25 ⊕ ⟨1,2,25⟩ | 4 | 4 | 173 | 23 | 25 | 48 | 69 | 27 | 69 ≥ 21 | 27 ≤ 138 |
| binaryTerms16 ⊕ 2·⟨1,2,16⟩ | 2 | 5 | 143 | 31 | 16 | 47 | 91 | — | 124 ≥ 44 | (5): 124 ≥ 32 |

**Einschränkung.** Die echten Verfahren sind ⟨3,2,m⟩-Verfahren und daraus gebaute, nicht minimale ⟨4,2,m⟩- und ⟨5,2,m⟩-Verfahren. Ein Verfahren für n ≥ 4 nahe am Rang liegt unter `bausteine/` nicht vor. Die Rechnungen sind deshalb nur Plausibilitätskontrollen, wie im Auftrag vorgesehen.

Aufruf: alle Skripte des Anhangs in einen gemeinsamen Ordner legen und von dort aufrufen.

```bash
python3 gfq.py
python3 p1_spielzeug.py
python3 p2_katalog.py <repo>/erkundung/katalog-export/bausteine
python3 p3_elimination.py
```

## Anhang: Skripte und Ausgaben

### `gfq.py`

```python
# Finite field GF(p^k) with vectorised numpy arithmetic and linear algebra.
# Elements are ints 0..p^k-1 (base-p digits = coefficients of the generator's
# minimal polynomial basis 1, g, g^2, ...). The integers 0..p-1 are the prime field.
import numpy as np

class GF:
    def __init__(self, p, k):
        self.p, self.k, self.Q = p, k, p**k
        Q = self.Q
        self.pw = [p**i for i in range(k)]
        # search a primitive polynomial x^k + c_{k-1}x^{k-1} + ... + c_0
        for code in range(1, Q):
            c = [(code // p**i) % p for i in range(k)]
            if c[0] == 0:
                continue
            e = [1] + [0] * (k - 1); seq = []
            for _ in range(Q - 1):
                seq.append(sum(d * self.pw[i] for i, d in enumerate(e)))
                lead = e[-1]; e = [0] + e[:-1]
                e = [(e[i] - lead * c[i]) % p for i in range(k)]
                if e == [1] + [0] * (k - 1):
                    break
            if len(seq) == Q - 1:
                break
        self.exp = np.array(seq + seq, dtype=np.int64)
        self.log = np.full(Q, -1, dtype=np.int64)
        self.log[self.exp[:Q - 1]] = np.arange(Q - 1)
        self.g = int(self.exp[1])          # primitive element, degree k over GF(p)

    # --- scalar / elementwise arithmetic (broadcasting) ---
    def add(self, a, b):
        a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
        if self.p == 2:
            return a ^ b
        r = np.zeros(np.broadcast(a, b).shape, dtype=np.int64)
        for w in self.pw:
            r = r + (((a // w) % self.p + (b // w) % self.p) % self.p) * w
        return r
    def neg(self, a):
        a = np.asarray(a, dtype=np.int64)
        if self.p == 2:
            return a
        r = np.zeros(a.shape, dtype=np.int64)
        for w in self.pw:
            r = r + ((self.p - (a // w) % self.p) % self.p) * w
        return r
    def sub(self, a, b):
        return self.add(a, self.neg(b))
    def mul(self, a, b):
        a = np.asarray(a, dtype=np.int64); b = np.asarray(b, dtype=np.int64)
        r = self.exp[(self.log[a] % (self.Q - 1)) + (self.log[b] % (self.Q - 1))]
        return np.where((a == 0) | (b == 0), 0, r)
    def inv(self, a):
        a = np.asarray(a, dtype=np.int64)
        assert np.all(a != 0)
        return self.exp[(-self.log[a]) % (self.Q - 1)]
    def div(self, a, b):
        return self.mul(a, self.inv(b))
    def power(self, a, e):
        a = int(a)
        if a == 0:
            return 0 if e > 0 else 1
        return int(self.exp[(int(self.log[a]) * e) % (self.Q - 1)])
    def fromint(self, n):              # image of an integer in the prime field
        return int(n) % self.p
    def rand(self, rng, shape, nonzero=False):
        lo = 1 if nonzero else 0
        return rng.integers(lo, self.Q, shape).astype(np.int64)

    # --- matrices ---
    def matmul(self, A, B):
        A = np.atleast_2d(A); B = np.atleast_2d(B)
        R = np.zeros((A.shape[0], B.shape[1]), dtype=np.int64)
        for c in range(A.shape[1]):
            R = self.add(R, self.mul(A[:, c][:, None], B[c, :][None, :]))
        return R
    def diag_mul(self, dvec, M):       # diag(dvec) @ M
        return self.mul(np.asarray(dvec)[:, None], M)
    def rref(self, A):
        A = np.array(A, dtype=np.int64).copy()
        R, C = A.shape; piv = []; r = 0
        for c in range(C):
            if r == R:
                break
            nz = np.nonzero(A[r:, c])[0]
            if len(nz) == 0:
                continue
            i = r + nz[0]
            if i != r:
                A[[r, i]] = A[[i, r]]
            A[r] = self.mul(A[r], self.inv(A[r, c]))
            col = A[:, c].copy(); col[r] = 0
            rows = np.nonzero(col)[0]
            if len(rows):
                A[rows] = self.sub(A[rows], self.mul(col[rows][:, None], A[r][None, :]))
            piv.append(c); r += 1
        return A[:r], piv
    def rank(self, A):
        A = np.atleast_2d(A)
        if A.size == 0:
            return 0
        return len(self.rref(A)[1])
    def colspace(self, A):             # basis of the column space, as columns
        A = np.atleast_2d(A)
        if A.shape[1] == 0:
            return np.zeros((A.shape[0], 0), dtype=np.int64)
        R, _ = self.rref(A.T)
        return R.T.copy()
    def nullspace(self, A):            # basis of {x : A x = 0}, as columns
        A = np.atleast_2d(np.array(A, dtype=np.int64)); C = A.shape[1]
        if A.shape[0] == 0:
            return np.eye(C, dtype=np.int64)
        R, piv = self.rref(A)
        free = [c for c in range(C) if c not in piv]
        N = np.zeros((C, len(free)), dtype=np.int64)
        for j, f in enumerate(free):
            N[f, j] = 1
            for i, c in enumerate(piv):
                N[c, j] = self.neg(R[i, f])
        return N
    def dim_sum(self, *Ms):
        Ms = [M for M in Ms if M.shape[1] > 0]
        return self.rank(np.hstack(Ms)) if Ms else 0
    def intersect(self, A, B):         # column spaces
        if A.shape[1] == 0 or B.shape[1] == 0:
            return np.zeros((A.shape[0], 0), dtype=np.int64)
        N = self.nullspace(np.hstack([A, self.neg(B)]))
        return self.colspace(self.matmul(A, N[:A.shape[1]]))
    def solve(self, A, Bm):            # X with A X = Bm, A of full column rank, Bm in col(A)
        R, piv = self.rref(np.hstack([A, Bm]))
        n = A.shape[1]
        assert piv[:n] == list(range(n)) and all(c < n for c in piv), 'not in column space'
        return R[:n, n:]
    def inverse(self, M):
        n = M.shape[0]
        R, piv = self.rref(np.hstack([M, np.eye(n, dtype=np.int64)]))
        assert piv[:n] == list(range(n))
        return R[:, n:]

if __name__ == '__main__':          # self-test: field axioms, inverses, rank/nullspace
    rng = np.random.default_rng(0)
    for p, k in [(2, 16), (3, 10), (5, 7), (2, 4)]:
        F = GF(p, k)
        a, b, c = F.rand(rng, 2000), F.rand(rng, 2000), F.rand(rng, 2000)
        ok = np.array_equal(F.mul(a, F.add(b, c)), F.add(F.mul(a, b), F.mul(a, c)))
        ok &= np.array_equal(F.mul(F.mul(a, b), c), F.mul(a, F.mul(b, c)))
        ok &= np.array_equal(F.add(F.add(a, b), c), F.add(a, F.add(b, c)))
        nz = a[a != 0]; ok &= bool(np.all(F.mul(nz, F.inv(nz)) == 1))
        ok &= bool(np.all(F.add(a, F.neg(a)) == 0))
        pf = np.arange(p); ok &= set(F.mul(pf[:, None], pf[None, :]).ravel().tolist()) <= set(range(p))
        M = F.rand(rng, (30, 30)); ok &= np.array_equal(F.matmul(M, F.inverse(M)), np.eye(30, dtype=np.int64))
        A = F.matmul(F.rand(rng, (40, 7)), F.rand(rng, (7, 25))); ok &= F.rank(A) == 7
        N = F.nullspace(A); ok &= N.shape[1] == 18 and not F.matmul(A, N).any()
        print('GF(%d^%d): self-test %s' % (p, k, 'ok' if ok else 'FAILED'))
```

### `kern.py`

```python
# Common core: quantities of the product variant for a model
#   a(x) = Ma x  (r x n over L, rows = A_t + z C_t with A_t, C_t over the small field K),
#   B(y) = Mb y  (r x m over L),  f_x(y) = a(x) * B(y) coordinatewise,
#   optional output map Wm (n*m x r) for genuine decompositions.
# Works over L = GF(p^k) as the large field "F"; K = subfield given by its list of elements.
import itertools
import numpy as np

def directions(F, Kel, n, dim=3):
    """one representative of every projective direction of span(e_0..e_{dim-1}) in K^n"""
    reps = []
    for c in itertools.product(Kel, repeat=dim):
        if any(c):
            first = next(x for x in c if x)
            if first == 1:
                reps.append(np.array(list(c) + [0] * (n - dim), dtype=np.int64))
    return reps

class Model:
    def __init__(self, F, Kel, q, n, Ma, Mb, Wm=None, rng=None, x0=None):
        self.F, self.Kel, self.q, self.n = F, Kel, q, n
        self.Ma, self.Mb, self.Wm = Ma, Mb, Wm
        self.r, self.m = Mb.shape
        self.rng = rng if rng is not None else np.random.default_rng(0)
        assert all(Ma[t].any() for t in range(self.r)), 'a zero left form'
        self.x0 = x0 if x0 is not None else self.fully_supported()
        self.ax0 = self.a(self.x0)
        assert np.all(self.ax0 != 0)
        self.J = F.diag_mul(self.ax0, Mb)
        assert F.rank(self.J) == self.m, 'f_{x0} not injective'
        self.Pi = F.nullspace(self.J.T).T          # rows annihilate J: F^r -> F^r / J

    def a(self, x):
        return self.F.matmul(self.Ma, np.asarray(x)[:, None])[:, 0]
    def fully_supported(self):
        while True:
            x = self.F.rand(self.rng, self.n)
            if np.all(self.a(x) != 0) and (self.n < 4 or x[3:].any()):
                return x
    def Fx(self, x):                                 # F_x = f_x mod J as (r-m) x m matrix
        return self.F.matmul(self.Pi, self.F.diag_mul(self.a(x), self.Mb))
    def T(self, x):                                  # diagonal of T_x
        return self.F.div(self.a(x), self.ax0)

    def basis(self):
        """x0, x1..x_{n-1} with rk F_{x1} = rho (max over the pencil, sampled generically)"""
        F = self.F
        while True:
            xs = [self.x0] + [F.rand(self.rng, self.n) for _ in range(self.n - 1)]
            if F.rank(np.array(xs)) < self.n:
                continue
            Fs = [self.Fx(x) for x in xs[1:]]
            rks = [F.rank(M) for M in Fs]
            gen = max(F.rank(self.Fx(F.rand(self.rng, self.n))) for _ in range(4))
            rho = max(gen, max(rks))
            if rks[0] == rho:
                self.xs, self.Fs, self.rho = xs, Fs, rho
                return

    def skew_aug_rank(self):
        F = self.F; Fs = self.Fs; d = len(Fs); Qd = Fs[0].shape[0]; cols = []
        for i in range(d):
            for j in range(i + 1, d):
                for a in range(self.m):
                    out = np.zeros((d, Qd), dtype=np.int64)
                    out[i] = Fs[j][:, a]; out[j] = F.neg(Fs[i][:, a])
                    cols.append(out.reshape(-1))
        return F.rank(np.array(cols).T) if cols else 0

    def analyse(self, U0dim=3, orders=2, with_E=True, kontrolle_richtungen=None):
        F, n, m, q = self.F, self.n, self.m, self.q
        self.basis()
        rho, Fs = self.rho, self.Fs
        res = dict(n=n, m=m, r=self.r, q=q, rho=rho)
        chk = {}
        l = F.dim_sum(*Fs); res['l'] = l
        N = F.nullspace(Fs[0])
        delta = F.dim_sum(*[F.matmul(M, N) for M in Fs[1:]]) if n >= 3 else 0
        res['delta'] = delta
        # ---- product (8) over the original K-directions ----
        U = kontrolle_richtungen if kontrolle_richtungen is not None else directions(F, self.Kel, n, U0dim)
        s = len(U); res['s'] = s
        A = np.array([self.a(u) for u in U])          # s x r
        prod = np.ones(self.r, dtype=np.int64)
        for row in A:
            prod = F.mul(prod, row)
        res['prod_nonzero_coords'] = int(np.count_nonzero(prod))
        if kontrolle_richtungen is None and U0dim == 3:
            chk['(8) prod T_u = 0'] = not prod.any()
        # hypothesis used: T_u injective on J  (<=> f_u injective)
        H = all(F.rank(F.diag_mul(self.a(u), self.Mb)) == m for u in U)
        res['H'] = H
        # ---- chain (9)-(10) ----
        worst_step = 0; final = []
        for o in range(orders):
            perm = list(range(s)) if o == 0 else list(self.rng.permutation(s))
            Yb = np.eye(m, dtype=np.int64); g = self.ax0.copy(); dims = [m]
            for i in range(s - 1):
                g = F.mul(g, self.T(U[perm[i]]))                 # P_i f_{x0}(y) = g * Mb y
                C = F.matmul(self.Pi, F.diag_mul(g, F.matmul(self.Mb, Yb)))
                Nn = F.nullspace(C)
                Yb = F.matmul(Yb, Nn) if Nn.shape[1] else np.zeros((m, 0), dtype=np.int64)
                dims.append(Yb.shape[1]); worst_step = max(worst_step, dims[-2] - dims[-1])
                if Yb.shape[1] == 0:
                    break
            final.append(dims[-1])
        res['chain_final_dim'] = final; res['max_step_cost'] = worst_step
        chk['(9) step cost <= rho'] = worst_step <= rho
        chk['(10) m <= (s-1) rho'] = m <= (s - 1) * rho
        chk['chain dies after s-1 conditions'] = all(f == 0 for f in final)
        # ---- genuine decomposition: e, Lemma 10 (3), star (4) ----
        if self.Wm is not None:
            e = self.r - (n + 2) * m; res['e'] = e
            h = self.skew_aug_rank(); res['h'] = h
            chk['(3) (n-1)e >= h-l'] = (n - 1) * e >= h - l
            chk['(4) star'] = 2 * (h - l) >= 2 * (n - 3) * rho + 2 * delta + (n - 5) * (l - rho)
            if n >= 5:
                chk['(5) (n-1)e >= (n-3)rho'] = (n - 1) * e >= (n - 3) * rho
        # ---- common kernel quantities (n = 3 analogue and n = 4) ----
        if n in (3, 4) and with_E:
            nb = n - 1
            t = nb * rho - l
            D = F.nullspace(np.vstack(Fs)); d = D.shape[1]
            kappa = m - rho - d
            res.update(t=t, d=d, kappa=kappa)
            chk['kappa = codim_N D'] = kappa == N.shape[1] - d
            chk['kappa <= (n-2) delta'] = kappa <= (n - 2) * delta
            chk['kappa <= t'] = kappa <= t
            if self.Wm is not None and n == 4:
                e = res['e']
                chk['(11) t+2delta <= 6e'] = t + 2 * delta <= 6 * e
                chk['(12) t+kappa <= 6e'] = t + kappa <= 6 * e
                chk['(17) 2m <= e+t+3d+3kappa'] = 2 * m <= e + t + 3 * d + 3 * kappa
            # (13), (14), (15) for every original direction u, partner w of maximal rank
            costs = []; ok13 = ok15 = okE = True
            if d > 0:
                def E(x):
                    return F.solve(self.J, F.diag_mul(self.a(x), F.matmul(self.Mb, D)))
                while True:
                    w = F.rand(self.rng, n)
                    Fw = self.Fx(w)
                    if F.rank(Fw) == rho:
                        break
                Ew = E(w); Iw = F.colspace(Fw)
                for u in U:
                    Eu = E(u)
                    costs.append(F.dim_sum(Eu, D) - d)
                    Fu = self.Fx(u)
                    ok13 &= np.array_equal(F.matmul(Fw, Eu), F.matmul(Fu, Ew))
                    ov = F.intersect(F.colspace(Fu), Iw).shape[1]
                    ok15 &= ov <= t
                    okE &= F.rank(F.matmul(Fw, Eu)) <= ov
            res['max_return_cost'] = max(costs) if costs else 0
            chk['(13) F_w E_u = F_u E_w'] = ok13
            chk['(15) dim(I_u cap I_w) <= t'] = ok15
            chk['rk F_w E_u <= overlap'] = okE
            chk['(14) return cost <= t+kappa'] = all(c <= t + kappa for c in costs)
            # (16): chain on V = f_{x0}(D), s-2 return conditions, then two free factors
            fin16 = []; worst16 = 0
            if d > 0:
                Vm = F.matmul(self.J, D)
                PiV = F.nullspace(Vm.T).T
                for o in range(orders):
                    perm = list(range(s)) if o == 0 else list(self.rng.permutation(s))
                    Cb = np.eye(d, dtype=np.int64); g = self.ax0.copy(); dims = [d]
                    for i in range(s - 2):
                        g = F.mul(g, self.T(U[perm[i]]))
                        C = F.matmul(PiV, F.diag_mul(g, F.matmul(self.Mb, F.matmul(D, Cb))))
                        Nn = F.nullspace(C)
                        Cb = F.matmul(Cb, Nn) if Nn.shape[1] else np.zeros((d, 0), dtype=np.int64)
                        dims.append(Cb.shape[1]); worst16 = max(worst16, dims[-2] - dims[-1])
                        if Cb.shape[1] == 0:
                            break
                    fin16.append(dims[-1])
            res['chain16_final'] = fin16
            chk['(16) step cost <= t+kappa'] = worst16 <= t + kappa
            chk['(16) d <= (s-2)(t+kappa)'] = d <= (s - 2) * (t + kappa)
            chk['(16) chain on D dies after s-2 conditions'] = all(f == 0 for f in fin16)
        return res, chk
```

### `p1_spielzeug.py`

```python
# Toy models for (8)-(10), (13)-(16) and kappa <= t (no output map W).
# a(x) = Ma x with rows A_t + z C_t (A_t, C_t over K = GF(q), z = primitive element of L);
# J = f_{x0}(Y) is built from the diagonals P_i = T_{b_i} of random directions b_i over L.
# Families: R random J; M monomials of degree <= K in P_1..P_{n-1} applied to w;
#           O overlap groups (w, P_i w - lambda_i v) forcing a common image line (kappa > 0);
#           MO both.  Hypothesis H (used by the proof): T_u injective on J for all u in the product.
# Controls: U_0 two-dimensional (s = q+1); directions over L instead of K; H violated.
import sys, itertools
import numpy as np
sys.path.insert(0, '.')
from gfq import GF
from kern import Model, directions

def toy(F, Kel, q, n, r, fam, par, rng):
    while True:
        A = np.array(Kel)[rng.integers(0, q, (r, n))]
        C = np.array(Kel)[rng.integers(0, q, (r, n))]
        Ma = F.add(A, F.mul(F.g, C))
        if all(Ma[t].any() for t in range(r)):
            break
    x0 = None
    while x0 is None:
        x = F.rand(rng, n)
        ax = F.matmul(Ma, x[:, None])[:, 0]
        if np.all(ax != 0):
            x0 = x
    ax0 = ax
    P = [F.div(F.matmul(Ma, F.rand(rng, n)[:, None])[:, 0], ax0) for _ in range(n - 1)]
    cols = []
    K = par.get('K', -1)
    for _ in range(par.get('nw', 1) if K >= 0 else 0):
        w = F.rand(rng, r)
        for alpha in itertools.product(range(K + 1), repeat=n - 1):
            if sum(alpha) <= K:
                v = w.copy()
                for i, e in enumerate(alpha):
                    for _ in range(e):
                        v = F.mul(P[i], v)
                cols.append(v)
    for _ in range(par.get('G', 0)):
        v = F.rand(rng, r)
        for _ in range(par.get('c', 2)):
            w = F.rand(rng, r); cols.append(w)
            for i in range(n - 1):
                cols.append(F.sub(F.mul(P[i], w), F.mul(F.rand(rng, 1)[0], v)))
    for _ in range(par.get('noise', 0)):
        cols.append(F.rand(rng, r))
    Jm = F.colspace(np.array(cols).T)
    Mb = F.diag_mul(F.inv(ax0), Jm)
    return Model(F, Kel, q, n, Ma, Mb, rng=rng, x0=x0)

def main():
    rng = np.random.default_rng(14)
    fields = {2: (GF(2, 16), [0, 1]), 3: (GF(3, 10), [0, 1, 2])}
    fams = []
    for n in (3, 4, 5):
        fams += [('R', n, dict(noise=6))]
        fams += [('M', n, dict(K=K, nw=nw)) for K in (1, 2, 3) for nw in (1, 2)]
        if n <= 4:
            fams += [('M', n, dict(K=4, nw=1)), ('M', n, dict(K=5, nw=1))]
        fams += [('O', n, dict(G=G, c=c)) for G in (1, 2) for c in (2, 3)]
        fams += [('MO', n, dict(K=K, nw=1, G=1, c=2)) for K in (1, 2, 3)]
    total = {'H': 0, 'notH': 0, 'viol_H': 0}
    kappa_pos = t_pos = d_pos = 0
    rows = []
    for q in (2, 3):
        F, Kel = fields[q]
        for (fam, n, par) in fams:
            r = int(rng.integers(70, 110)) if n < 5 else int(rng.integers(90, 130))
            M = toy(F, Kel, q, n, r, fam, par, rng)
            res, chk = M.analyse(orders=2)
            bad = [k for k, v in chk.items() if not v]
            if res['H']:
                total['H'] += 1; total['viol_H'] += len(bad) > 0
                if n in (3, 4):
                    kappa_pos += res['kappa'] > 0; t_pos += res['t'] > 0; d_pos += res['d'] > 0
            else:
                total['notH'] += 1
            keys = ['m', 'rho', 's', 'max_step_cost', 'chain_final_dim', 't', 'kappa', 'd', 'delta',
                    'max_return_cost', 'chain16_final']
            print('q=%d n=%d %-3s %-24s H=%-5s' % (q, n, fam, par, res['H']),
                  {k: res[k] for k in keys if k in res}, 'OK' if not bad else 'FAILS: ' + ', '.join(bad))
    print('instances with H:', total['H'], ' with a failed check:', total['viol_H'],
          ' instances without H:', total['notH'])
    print('among n in {3,4} with H: t>0 in', t_pos, ', kappa>0 in', kappa_pos, ', d>0 in', d_pos)

    print('\n--- control 1: U_0 two-dimensional (s = q+1) ---')
    for q in (2, 3):
        F, Kel = fields[q]
        for (fam, n, par) in [('M', 4, dict(K=1, nw=1)), ('M', 4, dict(K=2, nw=1)), ('M', 3, dict(K=2, nw=2)),
                              ('MO', 4, dict(K=2, nw=1, G=1, c=2))]:
            M = toy(F, Kel, q, n, 90, fam, par, rng)
            res, chk = M.analyse(U0dim=2, orders=1, with_E=False)
            print('q=%d n=%d %s %s: s=%d, coords not annihilated by the product: %d of %d, m=%d, rho=%d,'
                  ' m <= (s-1)rho: %s, chain final dim: %s' % (q, n, fam, par, res['s'], res['prod_nonzero_coords'],
                  M.r, res['m'], res['rho'], res['m'] <= (res['s'] - 1) * res['rho'], res['chain_final_dim']))
    print('\n--- control 2: q^2+q+1 random directions over L instead of K ---')
    for q in (2, 3):
        F, Kel = fields[q]
        M = toy(F, Kel, q, 4, 90, 'M', dict(K=2, nw=1), rng)
        U = [F.rand(rng, 4) for _ in range(q * q + q + 1)]
        res, chk = M.analyse(orders=1, with_E=False, kontrolle_richtungen=U)
        print('q=%d: coords not annihilated: %d of %d, chain final dim %s (m=%d, rho=%d)' % (
            q, res['prod_nonzero_coords'], M.r, res['chain_final_dim'], res['m'], res['rho']))
    print('\n--- control 3: hypothesis H violated (monomial degree K >= s-1), q = 2 ---')
    F, Kel = fields[2]
    for n, K in [(3, 4), (3, 5), (3, 6), (3, 7), (3, 9), (4, 5), (4, 6), (4, 8)]:
        M = toy(F, Kel, 2, n, 140, 'M', dict(K=K, nw=1), rng)
        res, chk = M.analyse(orders=1)
        bad = [k for k, v in chk.items() if not v]
        print('n=%d K=%d H=%s' % (n, K, res['H']), {k: res[k] for k in ('m', 'rho', 's', 'chain_final_dim', 't',
              'kappa', 'd', 'chain16_final') if k in res}, 'OK' if not bad else 'FAILS: ' + ', '.join(bad))

if __name__ == '__main__':
    main()
```

### `p2_katalog.py`

```python
# Genuine decompositions from erkundung/katalog-export/bausteine/ (all of format <3,2,m>) and
# decompositions of <4,2,m>, <5,2,m> built from them as row direct sums with the trivial
# <1,2,m> (2m terms), optionally after a random change of basis over K.
# Over L = GF(p^k) with z = primitive element (degree k > n over K): Brent check, then
# rho, l, h, delta, e, t, kappa, d and the checks (3), (4), (5), (8)-(10), (11)-(17), kappa <= t.
# Plausibility only: for n = 3 the quantities t, kappa, d and (14), (16), kappa <= t are the
# n = 3 analogues (same proofs with two maps F_1, F_2), not the n = 4 statements.
import sys, json, re, os
import numpy as np
sys.path.insert(0, '.')
from gfq import GF
from kern import Model

BAUSTEINE = sys.argv[1] if len(sys.argv) > 1 else 'erkundung/katalog-export/bausteine'

class Ctx:
    def __init__(self, p, k, q):
        self.F = GF(p, k); self.p, self.q = p, q
        if q == p:
            self.Kel = list(range(p)); self.t = None
        elif (p, q) == (2, 4):
            om = int(self.F.exp[(self.F.Q - 1) // 3])          # GF(4) = {0, 1, om, om^2} inside L
            self.Kel = [0, 1, om, self.F.mul(om, om).item()]; self.t = om
        else:
            raise ValueError

def poly_eval(F, s, tval):
    s = s.strip().strip('()')
    acc = 0
    for mono in s.split('+'):
        mono = mono.strip()
        if mono == '0':
            continue
        if mono == '1':
            v = 1
        elif mono == 't':
            v = tval
        else:
            e = int(re.fullmatch(r't\^(\d+)', mono).group(1)); v = F.power(tval, e)
        acc = int(F.add(acc, v))
    return acc

def entry(ctx, s):
    F = ctx.F; s = s.strip()
    if 't' in s:
        num, den = (s.split('/', 1) + ['1'])[:2] if '/' in s else (s, '1')
        a, b = poly_eval(F, num, ctx.t), poly_eval(F, den, ctx.t)
        return int(F.div(a, b))
    if '/' in s:
        a, b = s.split('/'); return int(F.div(F.fromint(int(a)), F.fromint(int(b))))
    return F.fromint(int(s))

def load(ctx, path):
    d = json.load(open(path)); n, two, m = d['format']
    terms = []
    for tm in d['summanden']:
        terms.append(tuple(np.array([[entry(ctx, x) for x in row] for row in tm[key]], dtype=np.int64)
                           for key in 'uvw'))
    return n, m, terms

def trivial_rows(n_off, n_tot, m):          # <1,2,m> placed in row n_off of <n_tot,2,m>
    T = []
    for j in range(2):
        for l in range(m):
            U = np.zeros((n_tot, 2), dtype=np.int64); U[n_off, j] = 1
            V = np.zeros((2, m), dtype=np.int64); V[j, l] = 1
            W = np.zeros((n_tot, m), dtype=np.int64); W[n_off, l] = 1
            T.append((U, V, W))
    return T

def pad(terms, n_tot):
    out = []
    for U, V, W in terms:
        U2 = np.zeros((n_tot, 2), dtype=np.int64); U2[:U.shape[0]] = U
        W2 = np.zeros((n_tot, W.shape[1]), dtype=np.int64); W2[:W.shape[0]] = W
        out.append((U2, V, W2))
    return out

def rand_gl(ctx, rng, k):
    F = ctx.F
    while True:
        M = np.array(ctx.Kel)[rng.integers(0, ctx.q, (k, k))]
        if F.rank(M) == k:
            return M

def basis_change(ctx, terms, rng, n, m):
    F = ctx.F
    S, T, R = rand_gl(ctx, rng, n), rand_gl(ctx, rng, 2), rand_gl(ctx, rng, m)
    Si, Ti, Ri = F.inverse(S), F.inverse(T), F.inverse(R)
    out = []
    for U, V, W in terms:
        out.append((F.matmul(F.matmul(S.T, U), T.T), F.matmul(F.matmul(Ti.T, V), R.T),
                    F.matmul(F.matmul(Si, W), Ri)))
    return out

def brent_ok(F, terms, n, m):
    # sum_t U[i,j] V[j',l] W[i',l'] = [i=i'][j=j'][l=l']
    r = len(terms)
    Uf = np.array([U.reshape(-1) for U, _, _ in terms])      # r x 2n
    Vf = np.array([V.reshape(-1) for _, V, _ in terms])      # r x 2m
    Wf = np.array([W.reshape(-1) for _, _, W in terms])      # r x nm
    UV = np.array([F.mul(Uf[t][:, None], Vf[t][None, :]).reshape(-1) for t in range(r)])
    T = F.matmul(UV.T, Wf)                                    # (2n*2m) x nm
    T = T.reshape(n, 2, 2, m, n, m)
    ok = True
    for i in range(n):
        for j in range(2):
            for jj in range(2):
                for l in range(m):
                    blk = T[i, j, jj, l]
                    want = np.zeros((n, m), dtype=np.int64)
                    if j == jj:
                        want[i, l] = 1
                    ok &= np.array_equal(blk, want)
    return ok

def model_from_terms(ctx, terms, n, m, rng):
    F = ctx.F; z = F.g
    Ma = np.array([F.add(U[:, 0], F.mul(z, U[:, 1])) for U, _, _ in terms])         # a_t(x)
    Mb = np.array([F.sub(V[1], F.mul(z, V[0])) for _, V, _ in terms])                # B(y)_t
    Wm = np.array([W.reshape(-1) for _, _, W in terms]).T                             # nm x r
    assert F.rank(Wm) == n * m, 'W not surjective'
    x = F.rand(rng, n)
    assert not F.matmul(Wm, F.diag_mul(F.matmul(Ma, x[:, None])[:, 0], Mb)).any(), 'W f_x != 0'
    return Model(F, ctx.Kel, ctx.q, n, Ma, Mb, Wm=Wm, rng=rng)

def run(ctx, name, terms, n, m, rng, tag):
    F = ctx.F
    ok = brent_ok(F, terms, n, m)
    M = model_from_terms(ctx, terms, n, m, rng)
    res, chk = M.analyse(orders=2)
    assert res['H'], 'strong normalisation (injectivity of T_u on J) fails'
    chk['Brent'] = ok
    bad = [k for k, v in chk.items() if not v]
    keys = ['r', 'e', 'rho', 'l', 'h', 'delta', 's', 'max_step_cost', 't', 'kappa', 'd', 'max_return_cost']
    print('%-38s q=%d n=%d m=%2d %-7s' % (name, ctx.q, n, m, tag), {k: res[k] for k in keys if k in res},
          'checks: %d, failed: %s' % (len(chk), bad if bad else 'none'))
    return res, bad

def main():
    rng = np.random.default_rng(2026)
    ctxs = {}
    def ctx(p, k, q):
        if (p, k, q) not in ctxs:
            ctxs[(p, k, q)] = Ctx(p, k, q)
        return ctxs[(p, k, q)]
    plan = []   # (file, list of (p,k,q))
    for f in sorted(os.listdir(BAUSTEINE)):
        if not f.endswith('.json'):
            continue
        ring = json.load(open(os.path.join(BAUSTEINE, f)))['ring']
        fields = {'Z': [(2, 16, 2), (3, 10, 3)], 'GF(2)': [(2, 16, 2)], 'F2(t)': [(2, 16, 4)],
                  'GF(3)': [(3, 10, 3)], 'Z[1/2]': [(3, 10, 3)], 'Z[1/6]': [(5, 7, 5)]}[ring]
        plan.append((f, fields))
    nfail = 0; nrun = 0; ratio = []
    for f, fields in plan:
        for (p, k, q) in fields:
            c = ctx(p, k, q)
            n3, m, terms = load(c, os.path.join(BAUSTEINE, f))
            variants = [('<3,2,m>', 3, terms)]
            t4 = pad(terms, 4) + trivial_rows(3, 4, m)
            variants.append(('<4,2,m>', 4, t4))
            if m <= 16:
                t5 = pad(terms, 5) + trivial_rows(3, 5, m) + trivial_rows(4, 5, m)
                variants.append(('<5,2,m>', 5, t5))
            for (lab, n, tt) in variants:
                for tag in ('', 'basis'):
                    if tag and (n == 5 or m > 16):
                        continue
                    tt2 = basis_change(c, tt, rng, n, m) if tag else tt
                    res, bad = run(c, f.replace('.json', '') + ' ' + lab, tt2, n, m, rng, tag)
                    nrun += 1; nfail += len(bad) > 0
                    ratio.append(res['m'] / max(res['rho'], 1))
    print('runs:', nrun, ' runs with a failed check:', nfail, ' max m/rho:', round(max(ratio), 3))

if __name__ == '__main__':
    main()
```

### `p3_elimination.py`

```python
# (a) exhaustive check of the annihilation (8): for every pair of K-linear forms (A, C) on U_0 = K^3
#     some projective direction u has A(u) = C(u) = 0; for U_0 = K^2 this fails (control).
# (b) exact optimum of the n = 4 elimination under the derived inequalities (vertex enumeration).
# (c) epsilon tables, comparisons, crossover with Yang's additive bound.
import sys, itertools
from fractions import Fraction as Fr
sys.path.insert(0, '.')
from gfq import GF

def directions(F, dim):
    reps = []
    for c in itertools.product(range(F.Q), repeat=dim):
        if any(c) and next(x for x in c if x) == 1:
            reps.append(c)
    return reps

def ann_check(q, dim):
    p = 2 if q in (2, 4) else q
    F = GF(p, {2: 1, 3: 1, 4: 2, 5: 1}[q])
    U = directions(F, dim)
    def ev(f, u):
        acc = 0
        for a, b in zip(f, u):
            acc = int(F.add(acc, F.mul(a, b)))
        return acc
    forms = list(itertools.product(range(q), repeat=dim))
    bad = 0
    for A in forms:
        for C in forms:
            if not any(A) and not any(C):
                continue
            if not any(ev(A, u) == 0 and ev(C, u) == 0 for u in U):
                bad += 1
    return len(U), bad, len(forms) ** 2 - 1

for q in (2, 3, 4, 5):
    s3, bad3, tot = ann_check(q, 3)
    s2, bad2, tot2 = ann_check(q, 2)
    print('q=%d: dim U0=3: s=%d (q^2+q+1=%d), coordinate types not annihilated: %d of %d;'
          '  dim U0=2: s=%d, not annihilated: %d of %d' % (q, s3, q * q + q + 1, bad3, tot, s2, bad2, tot2))

# ---- (b) exact LP by vertex enumeration -----------------------------------------------
def solve3(M, b):
    M = [list(map(Fr, r)) + [Fr(x)] for r, x in zip(M, b)]
    n = 3
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        for i in range(n):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]
                M[i] = [a - f * b2 for a, b2 in zip(M[i], M[c])]
    return [M[i][n] / M[i][i] for i in range(n)]

def lp_max(A, use_kappa_le_t, e=Fr(1)):
    # variables (t, kappa, delta); d = A (t + kappa) at the optimum (objective increasing in d)
    # constraints as rows g.x <= h
    cons = [((-1, 0, 0), 0), ((0, -1, 0), 0), ((0, 0, -1), 0), ((1, 0, 2), 6 * e), ((0, 1, -2), 0)]
    if use_kappa_le_t:
        cons.append(((-1, 1, 0), 0))
    best = None
    for tri in itertools.combinations(cons, 3):
        x = solve3([g for g, _ in tri], [h for _, h in tri])
        if x is None or any(sum(Fr(gi) * xi for gi, xi in zip(g, x)) > h for g, h in cons):
            continue
        t, k, dl = x
        d = A * (t + k)
        m = (e + t + 3 * d + 3 * k) / 2
        if best is None or m > best[0]:
            best = (m, t, k, dl, d)
    return best

print()
for q in (2, 3, 4, 5, 7):
    Qq = q * q + q; A = Qq - 1
    m1 = lp_max(A, True); m0 = lp_max(A, False)
    ms = lp_max(q ** 3, False); msk = lp_max(q ** 3, True)
    print('q=%d: product with kappa<=t: max m/e = %s = (18Q-5)/2: %s  [t=%s kappa=%s delta=%s d=%s];'
          ' product without: %s = (18Q+1)/2: %s; spectral: %s = (18q^3+19)/2: %s; spectral with kappa<=t: %s = (18q^3+13)/2: %s'
          % (q, m1[0], m1[0] == Fr(18 * Qq - 5, 2), m1[1], m1[2], m1[3], m1[4],
             m0[0], m0[0] == Fr(18 * Qq + 1, 2), ms[0], ms[0] == Fr(18 * q ** 3 + 19, 2),
             msk[0], msk[0] == Fr(18 * q ** 3 + 13, 2)))

# ---- (c) tables ---------------------------------------------------------------------------
def eps_prod(n, q):
    Qq = q * q + q
    return Fr(2, 18 * Qq - 5) if n == 4 else Fr(n - 3, (n - 1) * Qq)
def eps_spec(n, q):
    return Fr(2, 18 * q ** 3 + 19) if n == 4 else Fr(n - 3, (n - 1) * q ** 3)
print('\nn  q  product   spectral  ratio')
for n in range(4, 9):
    for q in (2, 3, 4):
        print(n, q, eps_prod(n, q), eps_spec(n, q), eps_prod(n, q) / eps_spec(n, q))
print('n=4 direct exchange (18Q+1):', [str(Fr(2, 18 * (q * q + q) + 1)) for q in (2, 3, 4)])
print('slope over F_2, n=4:', float(6 + eps_prod(4, 2)))
print('n>=5 ratio = q^2/(q+1):', all(eps_prod(n, q) / eps_spec(n, q) == Fr(q * q, q + 1) for n in range(5, 12) for q in (2, 3, 4, 5)))
print('first m with ceil((n+2+eps)m) > (n+2)m+n-3 (Yang, additive):')
for n in range(4, 9):
    out = []
    for q in (2, 3, 4):
        m = n
        while -(-((n + 2 + eps_prod(n, q)) * m).numerator // ((n + 2 + eps_prod(n, q)) * m).denominator) <= (n + 2) * m + n - 3:
            m += 1
        out.append(m)
    print(' n=%d: q=2,3,4 -> m >= %s' % (n, out))
```

### Ausgaben

`python3 gfq.py`:

```text
GF(2^16): self-test ok
GF(3^10): self-test ok
GF(5^7): self-test ok
GF(2^4): self-test ok
```

`python3 p1_spielzeug.py`:

```text
q=2 n=3 R   {'noise': 6}             H=True  {'m': 6, 'rho': 6, 's': 7, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 0, 'kappa': 0, 'd': 0, 'delta': 0, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=3 M   {'K': 1, 'nw': 1}        H=True  {'m': 3, 'rho': 2, 's': 7, 'max_step_cost': 2, 'chain_final_dim': [0, 0], 't': 1, 'kappa': 0, 'd': 1, 'delta': 0, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=2 n=3 M   {'K': 1, 'nw': 2}        H=True  {'m': 6, 'rho': 4, 's': 7, 'max_step_cost': 4, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 0, 'd': 2, 'delta': 0, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=2 n=3 M   {'K': 2, 'nw': 1}        H=True  {'m': 6, 'rho': 3, 's': 7, 'max_step_cost': 3, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 0, 'd': 3, 'delta': 0, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=2 n=3 M   {'K': 2, 'nw': 2}        H=True  {'m': 12, 'rho': 6, 's': 7, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 0, 'd': 6, 'delta': 0, 'max_return_cost': 4, 'chain16_final': [0, 0]} OK
q=2 n=3 M   {'K': 3, 'nw': 1}        H=True  {'m': 10, 'rho': 4, 's': 7, 'max_step_cost': 4, 'chain_final_dim': [0, 0], 't': 3, 'kappa': 0, 'd': 6, 'delta': 0, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=2 n=3 M   {'K': 3, 'nw': 2}        H=True  {'m': 20, 'rho': 8, 's': 7, 'max_step_cost': 8, 'chain_final_dim': [0, 0], 't': 6, 'kappa': 0, 'd': 12, 'delta': 0, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=2 n=3 M   {'K': 4, 'nw': 1}        H=True  {'m': 15, 'rho': 5, 's': 7, 'max_step_cost': 5, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 0, 'd': 10, 'delta': 0, 'max_return_cost': 4, 'chain16_final': [0, 0]} OK
q=2 n=3 M   {'K': 5, 'nw': 1}        H=True  {'m': 21, 'rho': 6, 's': 7, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 5, 'kappa': 0, 'd': 15, 'delta': 0, 'max_return_cost': 5, 'chain16_final': [0, 0]} OK
q=2 n=3 O   {'G': 1, 'c': 2}         H=True  {'m': 6, 'rho': 5, 's': 7, 'max_step_cost': 5, 'chain_final_dim': [0, 0], 't': 1, 'kappa': 1, 'd': 0, 'delta': 1, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=3 O   {'G': 1, 'c': 3}         H=True  {'m': 9, 'rho': 7, 's': 7, 'max_step_cost': 7, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 1, 'd': 1, 'delta': 1, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=2 n=3 O   {'G': 2, 'c': 2}         H=True  {'m': 12, 'rho': 10, 's': 7, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 2, 'd': 0, 'delta': 2, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=3 O   {'G': 2, 'c': 3}         H=True  {'m': 18, 'rho': 14, 's': 7, 'max_step_cost': 14, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 2, 'd': 2, 'delta': 2, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=2 n=3 MO  {'K': 1, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 9, 'rho': 7, 's': 7, 'max_step_cost': 7, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 1, 'd': 1, 'delta': 1, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=2 n=3 MO  {'K': 2, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 12, 'rho': 8, 's': 7, 'max_step_cost': 8, 'chain_final_dim': [0, 0], 't': 3, 'kappa': 1, 'd': 3, 'delta': 1, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=2 n=3 MO  {'K': 3, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 16, 'rho': 9, 's': 7, 'max_step_cost': 9, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 1, 'd': 6, 'delta': 1, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=2 n=4 R   {'noise': 6}             H=True  {'m': 6, 'rho': 6, 's': 7, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 0, 'kappa': 0, 'd': 0, 'delta': 0, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=4 M   {'K': 1, 'nw': 1}        H=True  {'m': 4, 'rho': 3, 's': 7, 'max_step_cost': 3, 'chain_final_dim': [0, 0], 't': 3, 'kappa': 0, 'd': 1, 'delta': 0, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=2 n=4 M   {'K': 1, 'nw': 2}        H=True  {'m': 8, 'rho': 6, 's': 7, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 6, 'kappa': 0, 'd': 2, 'delta': 0, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=2 n=4 M   {'K': 2, 'nw': 1}        H=True  {'m': 10, 'rho': 6, 's': 7, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 8, 'kappa': 0, 'd': 4, 'delta': 0, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=2 n=4 M   {'K': 2, 'nw': 2}        H=True  {'m': 20, 'rho': 12, 's': 7, 'max_step_cost': 12, 'chain_final_dim': [0, 0], 't': 16, 'kappa': 0, 'd': 8, 'delta': 0, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=2 n=4 M   {'K': 3, 'nw': 1}        H=True  {'m': 20, 'rho': 10, 's': 7, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 15, 'kappa': 0, 'd': 10, 'delta': 0, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=2 n=4 M   {'K': 3, 'nw': 2}        H=True  {'m': 40, 'rho': 20, 's': 7, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 't': 30, 'kappa': 0, 'd': 20, 'delta': 0, 'max_return_cost': 12, 'chain16_final': [0, 0]} OK
q=2 n=4 M   {'K': 4, 'nw': 1}        H=True  {'m': 35, 'rho': 15, 's': 7, 'max_step_cost': 15, 'chain_final_dim': [0, 0], 't': 24, 'kappa': 0, 'd': 20, 'delta': 0, 'max_return_cost': 10, 'chain16_final': [0, 0]} OK
q=2 n=4 M   {'K': 5, 'nw': 1}        H=True  {'m': 56, 'rho': 21, 's': 7, 'max_step_cost': 21, 'chain_final_dim': [0, 0], 't': 35, 'kappa': 0, 'd': 35, 'delta': 0, 'max_return_cost': 15, 'chain16_final': [0, 0]} OK
q=2 n=4 O   {'G': 1, 'c': 2}         H=True  {'m': 8, 'rho': 7, 's': 7, 'max_step_cost': 7, 'chain_final_dim': [0, 0], 't': 5, 'kappa': 1, 'd': 0, 'delta': 1, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=4 O   {'G': 1, 'c': 3}         H=True  {'m': 12, 'rho': 10, 's': 7, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 8, 'kappa': 2, 'd': 0, 'delta': 1, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=4 O   {'G': 2, 'c': 2}         H=True  {'m': 16, 'rho': 14, 's': 7, 'max_step_cost': 14, 'chain_final_dim': [0, 0], 't': 10, 'kappa': 2, 'd': 0, 'delta': 2, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=4 O   {'G': 2, 'c': 3}         H=True  {'m': 24, 'rho': 20, 's': 7, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 't': 16, 'kappa': 4, 'd': 0, 'delta': 2, 'max_return_cost': 0, 'chain16_final': []} OK
q=2 n=4 MO  {'K': 1, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 12, 'rho': 10, 's': 7, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 8, 'kappa': 1, 'd': 1, 'delta': 1, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=2 n=4 MO  {'K': 2, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 18, 'rho': 13, 's': 7, 'max_step_cost': 13, 'chain_final_dim': [0, 0], 't': 13, 'kappa': 1, 'd': 4, 'delta': 1, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=2 n=4 MO  {'K': 3, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 28, 'rho': 17, 's': 7, 'max_step_cost': 17, 'chain_final_dim': [0, 0], 't': 20, 'kappa': 1, 'd': 10, 'delta': 1, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=2 n=5 R   {'noise': 6}             H=True  {'m': 6, 'rho': 6, 's': 7, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=2 n=5 M   {'K': 1, 'nw': 1}        H=True  {'m': 5, 'rho': 4, 's': 7, 'max_step_cost': 4, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=2 n=5 M   {'K': 1, 'nw': 2}        H=True  {'m': 10, 'rho': 8, 's': 7, 'max_step_cost': 8, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=2 n=5 M   {'K': 2, 'nw': 1}        H=True  {'m': 15, 'rho': 10, 's': 7, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=2 n=5 M   {'K': 2, 'nw': 2}        H=True  {'m': 30, 'rho': 20, 's': 7, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=2 n=5 M   {'K': 3, 'nw': 1}        H=True  {'m': 35, 'rho': 20, 's': 7, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=2 n=5 M   {'K': 3, 'nw': 2}        H=True  {'m': 70, 'rho': 32, 's': 7, 'max_step_cost': 32, 'chain_final_dim': [0, 0], 'delta': 24} OK
q=2 n=5 O   {'G': 1, 'c': 2}         H=True  {'m': 10, 'rho': 9, 's': 7, 'max_step_cost': 9, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=2 n=5 O   {'G': 1, 'c': 3}         H=True  {'m': 15, 'rho': 13, 's': 7, 'max_step_cost': 13, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=2 n=5 O   {'G': 2, 'c': 2}         H=True  {'m': 20, 'rho': 18, 's': 7, 'max_step_cost': 18, 'chain_final_dim': [0, 0], 'delta': 2} OK
q=2 n=5 O   {'G': 2, 'c': 3}         H=True  {'m': 30, 'rho': 26, 's': 7, 'max_step_cost': 26, 'chain_final_dim': [0, 0], 'delta': 2} OK
q=2 n=5 MO  {'K': 1, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 15, 'rho': 13, 's': 7, 'max_step_cost': 13, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=2 n=5 MO  {'K': 2, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 25, 'rho': 19, 's': 7, 'max_step_cost': 19, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=2 n=5 MO  {'K': 3, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 45, 'rho': 29, 's': 7, 'max_step_cost': 29, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=3 n=3 R   {'noise': 6}             H=True  {'m': 6, 'rho': 6, 's': 13, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 0, 'kappa': 0, 'd': 0, 'delta': 0, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=3 M   {'K': 1, 'nw': 1}        H=True  {'m': 3, 'rho': 2, 's': 13, 'max_step_cost': 2, 'chain_final_dim': [0, 0], 't': 1, 'kappa': 0, 'd': 1, 'delta': 0, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=3 n=3 M   {'K': 1, 'nw': 2}        H=True  {'m': 6, 'rho': 4, 's': 13, 'max_step_cost': 4, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 0, 'd': 2, 'delta': 0, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=3 n=3 M   {'K': 2, 'nw': 1}        H=True  {'m': 6, 'rho': 3, 's': 13, 'max_step_cost': 3, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 0, 'd': 3, 'delta': 0, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=3 n=3 M   {'K': 2, 'nw': 2}        H=True  {'m': 12, 'rho': 6, 's': 13, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 0, 'd': 6, 'delta': 0, 'max_return_cost': 4, 'chain16_final': [0, 0]} OK
q=3 n=3 M   {'K': 3, 'nw': 1}        H=True  {'m': 10, 'rho': 4, 's': 13, 'max_step_cost': 4, 'chain_final_dim': [0, 0], 't': 3, 'kappa': 0, 'd': 6, 'delta': 0, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=3 n=3 M   {'K': 3, 'nw': 2}        H=True  {'m': 20, 'rho': 8, 's': 13, 'max_step_cost': 8, 'chain_final_dim': [0, 0], 't': 6, 'kappa': 0, 'd': 12, 'delta': 0, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=3 n=3 M   {'K': 4, 'nw': 1}        H=True  {'m': 15, 'rho': 5, 's': 13, 'max_step_cost': 5, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 0, 'd': 10, 'delta': 0, 'max_return_cost': 4, 'chain16_final': [0, 0]} OK
q=3 n=3 M   {'K': 5, 'nw': 1}        H=True  {'m': 21, 'rho': 6, 's': 13, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 5, 'kappa': 0, 'd': 15, 'delta': 0, 'max_return_cost': 5, 'chain16_final': [0, 0]} OK
q=3 n=3 O   {'G': 1, 'c': 2}         H=True  {'m': 6, 'rho': 5, 's': 13, 'max_step_cost': 5, 'chain_final_dim': [0, 0], 't': 1, 'kappa': 1, 'd': 0, 'delta': 1, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=3 O   {'G': 1, 'c': 3}         H=True  {'m': 9, 'rho': 7, 's': 13, 'max_step_cost': 7, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 1, 'd': 1, 'delta': 1, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=3 n=3 O   {'G': 2, 'c': 2}         H=True  {'m': 12, 'rho': 10, 's': 13, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 2, 'd': 0, 'delta': 2, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=3 O   {'G': 2, 'c': 3}         H=True  {'m': 18, 'rho': 14, 's': 13, 'max_step_cost': 14, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 2, 'd': 2, 'delta': 2, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=3 n=3 MO  {'K': 1, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 9, 'rho': 7, 's': 13, 'max_step_cost': 7, 'chain_final_dim': [0, 0], 't': 2, 'kappa': 1, 'd': 1, 'delta': 1, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=3 n=3 MO  {'K': 2, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 12, 'rho': 8, 's': 13, 'max_step_cost': 8, 'chain_final_dim': [0, 0], 't': 3, 'kappa': 1, 'd': 3, 'delta': 1, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=3 n=3 MO  {'K': 3, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 16, 'rho': 9, 's': 13, 'max_step_cost': 9, 'chain_final_dim': [0, 0], 't': 4, 'kappa': 1, 'd': 6, 'delta': 1, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=3 n=4 R   {'noise': 6}             H=True  {'m': 6, 'rho': 6, 's': 13, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 0, 'kappa': 0, 'd': 0, 'delta': 0, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=4 M   {'K': 1, 'nw': 1}        H=True  {'m': 4, 'rho': 3, 's': 13, 'max_step_cost': 3, 'chain_final_dim': [0, 0], 't': 3, 'kappa': 0, 'd': 1, 'delta': 0, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=3 n=4 M   {'K': 1, 'nw': 2}        H=True  {'m': 8, 'rho': 6, 's': 13, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 6, 'kappa': 0, 'd': 2, 'delta': 0, 'max_return_cost': 2, 'chain16_final': [0, 0]} OK
q=3 n=4 M   {'K': 2, 'nw': 1}        H=True  {'m': 10, 'rho': 6, 's': 13, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 't': 8, 'kappa': 0, 'd': 4, 'delta': 0, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=3 n=4 M   {'K': 2, 'nw': 2}        H=True  {'m': 20, 'rho': 12, 's': 13, 'max_step_cost': 12, 'chain_final_dim': [0, 0], 't': 16, 'kappa': 0, 'd': 8, 'delta': 0, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=3 n=4 M   {'K': 3, 'nw': 1}        H=True  {'m': 20, 'rho': 10, 's': 13, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 15, 'kappa': 0, 'd': 10, 'delta': 0, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=3 n=4 M   {'K': 3, 'nw': 2}        H=True  {'m': 40, 'rho': 20, 's': 13, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 't': 30, 'kappa': 0, 'd': 20, 'delta': 0, 'max_return_cost': 12, 'chain16_final': [0, 0]} OK
q=3 n=4 M   {'K': 4, 'nw': 1}        H=True  {'m': 35, 'rho': 15, 's': 13, 'max_step_cost': 15, 'chain_final_dim': [0, 0], 't': 24, 'kappa': 0, 'd': 20, 'delta': 0, 'max_return_cost': 10, 'chain16_final': [0, 0]} OK
q=3 n=4 M   {'K': 5, 'nw': 1}        H=True  {'m': 56, 'rho': 21, 's': 13, 'max_step_cost': 21, 'chain_final_dim': [0, 0], 't': 35, 'kappa': 0, 'd': 35, 'delta': 0, 'max_return_cost': 15, 'chain16_final': [0, 0]} OK
q=3 n=4 O   {'G': 1, 'c': 2}         H=True  {'m': 8, 'rho': 7, 's': 13, 'max_step_cost': 7, 'chain_final_dim': [0, 0], 't': 5, 'kappa': 1, 'd': 0, 'delta': 1, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=4 O   {'G': 1, 'c': 3}         H=True  {'m': 12, 'rho': 10, 's': 13, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 8, 'kappa': 2, 'd': 0, 'delta': 1, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=4 O   {'G': 2, 'c': 2}         H=True  {'m': 16, 'rho': 14, 's': 13, 'max_step_cost': 14, 'chain_final_dim': [0, 0], 't': 10, 'kappa': 2, 'd': 0, 'delta': 2, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=4 O   {'G': 2, 'c': 3}         H=True  {'m': 24, 'rho': 20, 's': 13, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 't': 16, 'kappa': 4, 'd': 0, 'delta': 2, 'max_return_cost': 0, 'chain16_final': []} OK
q=3 n=4 MO  {'K': 1, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 12, 'rho': 10, 's': 13, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 't': 8, 'kappa': 1, 'd': 1, 'delta': 1, 'max_return_cost': 1, 'chain16_final': [0, 0]} OK
q=3 n=4 MO  {'K': 2, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 18, 'rho': 13, 's': 13, 'max_step_cost': 13, 'chain_final_dim': [0, 0], 't': 13, 'kappa': 1, 'd': 4, 'delta': 1, 'max_return_cost': 3, 'chain16_final': [0, 0]} OK
q=3 n=4 MO  {'K': 3, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 28, 'rho': 17, 's': 13, 'max_step_cost': 17, 'chain_final_dim': [0, 0], 't': 20, 'kappa': 1, 'd': 10, 'delta': 1, 'max_return_cost': 6, 'chain16_final': [0, 0]} OK
q=3 n=5 R   {'noise': 6}             H=True  {'m': 6, 'rho': 6, 's': 13, 'max_step_cost': 6, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=3 n=5 M   {'K': 1, 'nw': 1}        H=True  {'m': 5, 'rho': 4, 's': 13, 'max_step_cost': 4, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=3 n=5 M   {'K': 1, 'nw': 2}        H=True  {'m': 10, 'rho': 8, 's': 13, 'max_step_cost': 8, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=3 n=5 M   {'K': 2, 'nw': 1}        H=True  {'m': 15, 'rho': 10, 's': 13, 'max_step_cost': 10, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=3 n=5 M   {'K': 2, 'nw': 2}        H=True  {'m': 30, 'rho': 20, 's': 13, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=3 n=5 M   {'K': 3, 'nw': 1}        H=True  {'m': 35, 'rho': 20, 's': 13, 'max_step_cost': 20, 'chain_final_dim': [0, 0], 'delta': 0} OK
q=3 n=5 M   {'K': 3, 'nw': 2}        H=True  {'m': 70, 'rho': 25, 's': 13, 'max_step_cost': 25, 'chain_final_dim': [0, 0], 'delta': 25} OK
q=3 n=5 O   {'G': 1, 'c': 2}         H=True  {'m': 10, 'rho': 9, 's': 13, 'max_step_cost': 9, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=3 n=5 O   {'G': 1, 'c': 3}         H=True  {'m': 15, 'rho': 13, 's': 13, 'max_step_cost': 13, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=3 n=5 O   {'G': 2, 'c': 2}         H=True  {'m': 20, 'rho': 18, 's': 13, 'max_step_cost': 18, 'chain_final_dim': [0, 0], 'delta': 2} OK
q=3 n=5 O   {'G': 2, 'c': 3}         H=True  {'m': 30, 'rho': 26, 's': 13, 'max_step_cost': 26, 'chain_final_dim': [0, 0], 'delta': 2} OK
q=3 n=5 MO  {'K': 1, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 15, 'rho': 13, 's': 13, 'max_step_cost': 13, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=3 n=5 MO  {'K': 2, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 25, 'rho': 19, 's': 13, 'max_step_cost': 19, 'chain_final_dim': [0, 0], 'delta': 1} OK
q=3 n=5 MO  {'K': 3, 'nw': 1, 'G': 1, 'c': 2} H=True  {'m': 45, 'rho': 29, 's': 13, 'max_step_cost': 29, 'chain_final_dim': [0, 0], 'delta': 1} OK
instances with H: 92  with a failed check: 0  instances without H: 0
among n in {3,4} with H: t>0 in 60 , kappa>0 in 28 , d>0 in 48

--- control 1: U_0 two-dimensional (s = q+1) ---
q=2 n=4 M {'K': 1, 'nw': 1}: s=3, coords not annihilated by the product: 38 of 90, m=4, rho=3, m <= (s-1)rho: True, chain final dim: [0]
q=2 n=4 M {'K': 2, 'nw': 1}: s=3, coords not annihilated by the product: 28 of 90, m=10, rho=6, m <= (s-1)rho: True, chain final dim: [1]
q=2 n=3 M {'K': 2, 'nw': 2}: s=3, coords not annihilated by the product: 41 of 90, m=12, rho=6, m <= (s-1)rho: True, chain final dim: [2]
q=2 n=4 MO {'K': 2, 'nw': 1, 'G': 1, 'c': 2}: s=3, coords not annihilated by the product: 35 of 90, m=18, rho=13, m <= (s-1)rho: True, chain final dim: [1]
q=3 n=4 M {'K': 1, 'nw': 1}: s=4, coords not annihilated by the product: 48 of 90, m=4, rho=3, m <= (s-1)rho: True, chain final dim: [0]
q=3 n=4 M {'K': 2, 'nw': 1}: s=4, coords not annihilated by the product: 54 of 90, m=10, rho=6, m <= (s-1)rho: True, chain final dim: [0]
q=3 n=3 M {'K': 2, 'nw': 2}: s=4, coords not annihilated by the product: 59 of 90, m=12, rho=6, m <= (s-1)rho: True, chain final dim: [0]
q=3 n=4 MO {'K': 2, 'nw': 1, 'G': 1, 'c': 2}: s=4, coords not annihilated by the product: 60 of 90, m=18, rho=13, m <= (s-1)rho: True, chain final dim: [0]

--- control 2: q^2+q+1 random directions over L instead of K ---
q=2: coords not annihilated: 90 of 90, chain final dim [0] (m=10, rho=6)
q=3: coords not annihilated: 90 of 90, chain final dim [0] (m=10, rho=6)

--- control 3: hypothesis H violated (monomial degree K >= s-1), q = 2 ---
n=3 K=4 H=True {'m': 15, 'rho': 5, 's': 7, 'chain_final_dim': [0], 't': 4, 'kappa': 0, 'd': 10, 'chain16_final': [0]} OK
n=3 K=5 H=True {'m': 21, 'rho': 6, 's': 7, 'chain_final_dim': [0], 't': 5, 'kappa': 0, 'd': 15, 'chain16_final': [0]} OK
n=3 K=6 H=False {'m': 28, 'rho': 7, 's': 7, 'chain_final_dim': [7], 't': 7, 'kappa': 0, 'd': 21, 'chain16_final': [1]} FAILS: chain dies after s-1 conditions, (16) chain on D dies after s-2 conditions
n=3 K=7 H=False {'m': 35, 'rho': 7, 's': 7, 'chain_final_dim': [14], 't': 7, 'kappa': 0, 'd': 28, 'chain16_final': [8]} FAILS: chain dies after s-1 conditions, (16) chain on D dies after s-2 conditions
n=3 K=9 H=False {'m': 41, 'rho': 0, 's': 7, 'chain_final_dim': [41], 't': 0, 'kappa': 0, 'd': 41, 'chain16_final': [41]} FAILS: (10) m <= (s-1) rho, chain dies after s-1 conditions, (16) d <= (s-2)(t+kappa), (16) chain on D dies after s-2 conditions
n=4 K=5 H=True {'m': 56, 'rho': 21, 's': 7, 'chain_final_dim': [0], 't': 35, 'kappa': 0, 'd': 35, 'chain16_final': [0]} OK
n=4 K=6 H=False {'m': 84, 'rho': 18, 's': 7, 'chain_final_dim': [11], 't': 36, 'kappa': 10, 'd': 56, 'chain16_final': [1]} FAILS: chain dies after s-1 conditions, (16) chain on D dies after s-2 conditions
n=4 K=8 H=False {'m': 103, 'rho': 0, 's': 7, 'chain_final_dim': [103], 't': 0, 'kappa': 0, 'd': 103, 'chain16_final': [103]} FAILS: (10) m <= (s-1) rho, chain dies after s-1 conditions, (16) d <= (s-2)(t+kappa), (16) chain on D dies after s-2 conditions
```

`python3 p2_katalog.py …/bausteine`:

```text
3x2x13-r64-f2t-terms13 <3,2,m>         q=4 n=3 m=13         {'r': 64, 'e': -1, 'rho': 10, 'l': 12, 'h': 10, 'delta': 0, 's': 21, 'max_step_cost': 10, 't': 8, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x13-r64-f2t-terms13 <3,2,m>         q=4 n=3 m=13 basis   {'r': 64, 'e': -1, 'rho': 10, 'l': 12, 'h': 10, 'delta': 0, 's': 21, 'max_step_cost': 10, 't': 8, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x13-r64-f2t-terms13 <4,2,m>         q=4 n=4 m=13         {'r': 90, 'e': 12, 'rho': 13, 'l': 25, 'h': 36, 'delta': 0, 's': 21, 'max_step_cost': 13, 't': 14, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x13-r64-f2t-terms13 <4,2,m>         q=4 n=4 m=13 basis   {'r': 90, 'e': 12, 'rho': 13, 'l': 25, 'h': 36, 'delta': 0, 's': 21, 'max_step_cost': 13, 't': 14, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x13-r64-f2t-terms13 <5,2,m>         q=4 n=5 m=13         {'r': 116, 'e': 25, 'rho': 13, 'l': 38, 'h': 75, 'delta': 0, 's': 21, 'max_step_cost': 13} checks: 8, failed: none
3x2x13-r64-z2-q13 <3,2,m>              q=3 n=3 m=13         {'r': 64, 'e': -1, 'rho': 10, 'l': 12, 'h': 10, 'delta': 0, 's': 13, 'max_step_cost': 10, 't': 8, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x13-r64-z2-q13 <3,2,m>              q=3 n=3 m=13 basis   {'r': 64, 'e': -1, 'rho': 10, 'l': 12, 'h': 10, 'delta': 0, 's': 13, 'max_step_cost': 10, 't': 8, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x13-r64-z2-q13 <4,2,m>              q=3 n=4 m=13         {'r': 90, 'e': 12, 'rho': 13, 'l': 25, 'h': 36, 'delta': 0, 's': 13, 'max_step_cost': 13, 't': 14, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x13-r64-z2-q13 <4,2,m>              q=3 n=4 m=13 basis   {'r': 90, 'e': 12, 'rho': 13, 'l': 25, 'h': 36, 'delta': 0, 's': 13, 'max_step_cost': 13, 't': 14, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x13-r64-z2-q13 <5,2,m>              q=3 n=5 m=13         {'r': 116, 'e': 25, 'rho': 13, 'l': 38, 'h': 75, 'delta': 0, 's': 13, 'max_step_cost': 13} checks: 8, failed: none
3x2x14-r69-f2t-terms14 <3,2,m>         q=4 n=3 m=14         {'r': 69, 'e': -1, 'rho': 11, 'l': 13, 'h': 11, 'delta': 0, 's': 21, 'max_step_cost': 11, 't': 9, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x14-r69-f2t-terms14 <3,2,m>         q=4 n=3 m=14 basis   {'r': 69, 'e': -1, 'rho': 11, 'l': 13, 'h': 11, 'delta': 0, 's': 21, 'max_step_cost': 11, 't': 9, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x14-r69-f2t-terms14 <4,2,m>         q=4 n=4 m=14         {'r': 97, 'e': 13, 'rho': 14, 'l': 27, 'h': 39, 'delta': 0, 's': 21, 'max_step_cost': 14, 't': 15, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x14-r69-f2t-terms14 <4,2,m>         q=4 n=4 m=14 basis   {'r': 97, 'e': 13, 'rho': 14, 'l': 27, 'h': 39, 'delta': 0, 's': 21, 'max_step_cost': 14, 't': 15, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x14-r69-f2t-terms14 <5,2,m>         q=4 n=5 m=14         {'r': 125, 'e': 27, 'rho': 14, 'l': 41, 'h': 81, 'delta': 0, 's': 21, 'max_step_cost': 14} checks: 8, failed: none
3x2x14-r69-z2-q14 <3,2,m>              q=3 n=3 m=14         {'r': 69, 'e': -1, 'rho': 11, 'l': 13, 'h': 11, 'delta': 0, 's': 13, 'max_step_cost': 11, 't': 9, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x14-r69-z2-q14 <3,2,m>              q=3 n=3 m=14 basis   {'r': 69, 'e': -1, 'rho': 11, 'l': 13, 'h': 11, 'delta': 0, 's': 13, 'max_step_cost': 11, 't': 9, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x14-r69-z2-q14 <4,2,m>              q=3 n=4 m=14         {'r': 97, 'e': 13, 'rho': 14, 'l': 27, 'h': 39, 'delta': 0, 's': 13, 'max_step_cost': 14, 't': 15, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x14-r69-z2-q14 <4,2,m>              q=3 n=4 m=14 basis   {'r': 97, 'e': 13, 'rho': 14, 'l': 27, 'h': 39, 'delta': 0, 's': 13, 'max_step_cost': 14, 't': 15, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x14-r69-z2-q14 <5,2,m>              q=3 n=5 m=14         {'r': 125, 'e': 27, 'rho': 14, 'l': 41, 'h': 81, 'delta': 0, 's': 13, 'max_step_cost': 14} checks: 8, failed: none
3x2x15-r74-f2t-terms15 <3,2,m>         q=4 n=3 m=15         {'r': 74, 'e': -1, 'rho': 12, 'l': 14, 'h': 12, 'delta': 0, 's': 21, 'max_step_cost': 12, 't': 10, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x15-r74-f2t-terms15 <3,2,m>         q=4 n=3 m=15 basis   {'r': 74, 'e': -1, 'rho': 12, 'l': 14, 'h': 12, 'delta': 0, 's': 21, 'max_step_cost': 12, 't': 10, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x15-r74-f2t-terms15 <4,2,m>         q=4 n=4 m=15         {'r': 104, 'e': 14, 'rho': 15, 'l': 29, 'h': 42, 'delta': 0, 's': 21, 'max_step_cost': 15, 't': 16, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x15-r74-f2t-terms15 <4,2,m>         q=4 n=4 m=15 basis   {'r': 104, 'e': 14, 'rho': 15, 'l': 29, 'h': 42, 'delta': 0, 's': 21, 'max_step_cost': 15, 't': 16, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x15-r74-f2t-terms15 <5,2,m>         q=4 n=5 m=15         {'r': 134, 'e': 29, 'rho': 15, 'l': 44, 'h': 87, 'delta': 0, 's': 21, 'max_step_cost': 15} checks: 8, failed: none
3x2x15-r74-z2-q15 <3,2,m>              q=3 n=3 m=15         {'r': 74, 'e': -1, 'rho': 12, 'l': 14, 'h': 12, 'delta': 0, 's': 13, 'max_step_cost': 12, 't': 10, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x15-r74-z2-q15 <3,2,m>              q=3 n=3 m=15 basis   {'r': 74, 'e': -1, 'rho': 12, 'l': 14, 'h': 12, 'delta': 0, 's': 13, 'max_step_cost': 12, 't': 10, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x15-r74-z2-q15 <4,2,m>              q=3 n=4 m=15         {'r': 104, 'e': 14, 'rho': 15, 'l': 29, 'h': 42, 'delta': 0, 's': 13, 'max_step_cost': 15, 't': 16, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x15-r74-z2-q15 <4,2,m>              q=3 n=4 m=15 basis   {'r': 104, 'e': 14, 'rho': 15, 'l': 29, 'h': 42, 'delta': 0, 's': 13, 'max_step_cost': 15, 't': 16, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x15-r74-z2-q15 <5,2,m>              q=3 n=5 m=15         {'r': 134, 'e': 29, 'rho': 15, 'l': 44, 'h': 87, 'delta': 0, 's': 13, 'max_step_cost': 15} checks: 8, failed: none
3x2x16-r79-f2t-terms16 <3,2,m>         q=4 n=3 m=16         {'r': 79, 'e': -1, 'rho': 13, 'l': 15, 'h': 13, 'delta': 0, 's': 21, 'max_step_cost': 13, 't': 11, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x16-r79-f2t-terms16 <3,2,m>         q=4 n=3 m=16 basis   {'r': 79, 'e': -1, 'rho': 13, 'l': 15, 'h': 13, 'delta': 0, 's': 21, 'max_step_cost': 13, 't': 11, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x16-r79-f2t-terms16 <4,2,m>         q=4 n=4 m=16         {'r': 111, 'e': 15, 'rho': 16, 'l': 31, 'h': 45, 'delta': 0, 's': 21, 'max_step_cost': 16, 't': 17, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x16-r79-f2t-terms16 <4,2,m>         q=4 n=4 m=16 basis   {'r': 111, 'e': 15, 'rho': 16, 'l': 31, 'h': 45, 'delta': 0, 's': 21, 'max_step_cost': 16, 't': 17, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x16-r79-f2t-terms16 <5,2,m>         q=4 n=5 m=16         {'r': 143, 'e': 31, 'rho': 16, 'l': 47, 'h': 93, 'delta': 0, 's': 21, 'max_step_cost': 16} checks: 8, failed: none
3x2x16-r79-gf2-binaryTerms16 <3,2,m>   q=2 n=3 m=16         {'r': 79, 'e': -1, 'rho': 11, 'l': 15, 'h': 11, 'delta': 0, 's': 7, 'max_step_cost': 11, 't': 7, 'kappa': 0, 'd': 5, 'max_return_cost': 5} checks: 17, failed: none
3x2x16-r79-gf2-binaryTerms16 <3,2,m>   q=2 n=3 m=16 basis   {'r': 79, 'e': -1, 'rho': 11, 'l': 15, 'h': 11, 'delta': 0, 's': 7, 'max_step_cost': 11, 't': 7, 'kappa': 0, 'd': 5, 'max_return_cost': 5} checks: 17, failed: none
3x2x16-r79-gf2-binaryTerms16 <4,2,m>   q=2 n=4 m=16         {'r': 111, 'e': 15, 'rho': 16, 'l': 31, 'h': 43, 'delta': 0, 's': 7, 'max_step_cost': 16, 't': 17, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x16-r79-gf2-binaryTerms16 <4,2,m>   q=2 n=4 m=16 basis   {'r': 111, 'e': 15, 'rho': 16, 'l': 31, 'h': 43, 'delta': 0, 's': 7, 'max_step_cost': 16, 't': 17, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x16-r79-gf2-binaryTerms16 <5,2,m>   q=2 n=5 m=16         {'r': 143, 'e': 31, 'rho': 16, 'l': 47, 'h': 91, 'delta': 0, 's': 7, 'max_step_cost': 16} checks: 8, failed: none
3x2x16-r79-z2-q16 <3,2,m>              q=3 n=3 m=16         {'r': 79, 'e': -1, 'rho': 13, 'l': 15, 'h': 13, 'delta': 0, 's': 13, 'max_step_cost': 13, 't': 11, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x16-r79-z2-q16 <3,2,m>              q=3 n=3 m=16 basis   {'r': 79, 'e': -1, 'rho': 13, 'l': 15, 'h': 13, 'delta': 0, 's': 13, 'max_step_cost': 13, 't': 11, 'kappa': 0, 'd': 3, 'max_return_cost': 3} checks: 17, failed: none
3x2x16-r79-z2-q16 <4,2,m>              q=3 n=4 m=16         {'r': 111, 'e': 15, 'rho': 16, 'l': 31, 'h': 45, 'delta': 0, 's': 13, 'max_step_cost': 16, 't': 17, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x16-r79-z2-q16 <4,2,m>              q=3 n=4 m=16 basis   {'r': 111, 'e': 15, 'rho': 16, 'l': 31, 'h': 45, 'delta': 0, 's': 13, 'max_step_cost': 16, 't': 17, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x16-r79-z2-q16 <5,2,m>              q=3 n=5 m=16         {'r': 143, 'e': 31, 'rho': 16, 'l': 47, 'h': 93, 'delta': 0, 's': 13, 'max_step_cost': 16} checks: 8, failed: none
3x2x17-r84-gf2-terms17 <3,2,m>         q=2 n=3 m=17         {'r': 84, 'e': -1, 'rho': 12, 'l': 16, 'h': 12, 'delta': 0, 's': 7, 'max_step_cost': 12, 't': 8, 'kappa': 0, 'd': 5, 'max_return_cost': 5} checks: 17, failed: none
3x2x17-r84-gf2-terms17 <4,2,m>         q=2 n=4 m=17         {'r': 118, 'e': 16, 'rho': 17, 'l': 33, 'h': 46, 'delta': 0, 's': 7, 'max_step_cost': 17, 't': 18, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x18-r89-gf2-binaryTerms18 <3,2,m>   q=2 n=3 m=18         {'r': 89, 'e': -1, 'rho': 13, 'l': 17, 'h': 13, 'delta': 0, 's': 7, 'max_step_cost': 13, 't': 9, 'kappa': 0, 'd': 5, 'max_return_cost': 5} checks: 17, failed: none
3x2x18-r89-gf2-binaryTerms18 <4,2,m>   q=2 n=4 m=18         {'r': 125, 'e': 17, 'rho': 18, 'l': 35, 'h': 49, 'delta': 0, 's': 7, 'max_step_cost': 18, 't': 19, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x25-r123-f2t-poly25 <3,2,m>         q=4 n=3 m=25         {'r': 123, 'e': -2, 'rho': 19, 'l': 23, 'h': 19, 'delta': 0, 's': 21, 'max_step_cost': 19, 't': 15, 'kappa': 0, 'd': 6, 'max_return_cost': 6} checks: 17, failed: none
3x2x25-r123-f2t-poly25 <4,2,m>         q=4 n=4 m=25         {'r': 173, 'e': 23, 'rho': 25, 'l': 48, 'h': 69, 'delta': 0, 's': 21, 'max_step_cost': 25, 't': 27, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x25-r123-gf3-gf3_25 <3,2,m>         q=3 n=3 m=25         {'r': 123, 'e': -2, 'rho': 19, 'l': 23, 'h': 19, 'delta': 0, 's': 13, 'max_step_cost': 19, 't': 15, 'kappa': 0, 'd': 6, 'max_return_cost': 6} checks: 17, failed: none
3x2x25-r123-gf3-gf3_25 <4,2,m>         q=3 n=4 m=25         {'r': 173, 'e': 23, 'rho': 25, 'l': 48, 'h': 69, 'delta': 0, 's': 13, 'max_step_cost': 25, 't': 27, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x25-r123-z6-q25 <3,2,m>             q=5 n=3 m=25         {'r': 123, 'e': -2, 'rho': 19, 'l': 23, 'h': 19, 'delta': 0, 's': 31, 'max_step_cost': 19, 't': 15, 'kappa': 0, 'd': 6, 'max_return_cost': 6} checks: 17, failed: none
3x2x25-r123-z6-q25 <4,2,m>             q=5 n=4 m=25         {'r': 173, 'e': 23, 'rho': 25, 'l': 48, 'h': 69, 'delta': 0, 's': 31, 'max_step_cost': 25, 't': 27, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x3-r15-z-hk3 <3,2,m>                q=2 n=3 m= 3         {'r': 15, 'e': 0, 'rho': 2, 'l': 3, 'h': 2, 'delta': 0, 's': 7, 'max_step_cost': 2, 't': 1, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x3-r15-z-hk3 <3,2,m>                q=2 n=3 m= 3 basis   {'r': 15, 'e': 0, 'rho': 2, 'l': 3, 'h': 2, 'delta': 0, 's': 7, 'max_step_cost': 2, 't': 1, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x3-r15-z-hk3 <4,2,m>                q=2 n=4 m= 3         {'r': 21, 'e': 3, 'rho': 3, 'l': 6, 'h': 8, 'delta': 0, 's': 7, 'max_step_cost': 3, 't': 3, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x3-r15-z-hk3 <4,2,m>                q=2 n=4 m= 3 basis   {'r': 21, 'e': 3, 'rho': 3, 'l': 6, 'h': 8, 'delta': 0, 's': 7, 'max_step_cost': 3, 't': 3, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x3-r15-z-hk3 <5,2,m>                q=2 n=5 m= 3         {'r': 27, 'e': 6, 'rho': 3, 'l': 9, 'h': 17, 'delta': 0, 's': 7, 'max_step_cost': 3} checks: 8, failed: none
3x2x3-r15-z-hk3 <3,2,m>                q=3 n=3 m= 3         {'r': 15, 'e': 0, 'rho': 3, 'l': 3, 'h': 3, 'delta': 0, 's': 13, 'max_step_cost': 3, 't': 3, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 17, failed: none
3x2x3-r15-z-hk3 <3,2,m>                q=3 n=3 m= 3 basis   {'r': 15, 'e': 0, 'rho': 3, 'l': 3, 'h': 3, 'delta': 0, 's': 13, 'max_step_cost': 3, 't': 3, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 17, failed: none
3x2x3-r15-z-hk3 <4,2,m>                q=3 n=4 m= 3         {'r': 21, 'e': 3, 'rho': 3, 'l': 6, 'h': 9, 'delta': 0, 's': 13, 'max_step_cost': 3, 't': 3, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x3-r15-z-hk3 <4,2,m>                q=3 n=4 m= 3 basis   {'r': 21, 'e': 3, 'rho': 3, 'l': 6, 'h': 9, 'delta': 0, 's': 13, 'max_step_cost': 3, 't': 3, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x3-r15-z-hk3 <5,2,m>                q=3 n=5 m= 3         {'r': 27, 'e': 6, 'rho': 3, 'l': 9, 'h': 18, 'delta': 0, 's': 13, 'max_step_cost': 3} checks: 8, failed: none
3x2x4-r20-z-hk4 <3,2,m>                q=2 n=3 m= 4         {'r': 20, 'e': 0, 'rho': 3, 'l': 4, 'h': 3, 'delta': 0, 's': 7, 'max_step_cost': 3, 't': 2, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x4-r20-z-hk4 <3,2,m>                q=2 n=3 m= 4 basis   {'r': 20, 'e': 0, 'rho': 3, 'l': 4, 'h': 3, 'delta': 0, 's': 7, 'max_step_cost': 3, 't': 2, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x4-r20-z-hk4 <4,2,m>                q=2 n=4 m= 4         {'r': 28, 'e': 4, 'rho': 4, 'l': 8, 'h': 11, 'delta': 0, 's': 7, 'max_step_cost': 4, 't': 4, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x4-r20-z-hk4 <4,2,m>                q=2 n=4 m= 4 basis   {'r': 28, 'e': 4, 'rho': 4, 'l': 8, 'h': 11, 'delta': 0, 's': 7, 'max_step_cost': 4, 't': 4, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x4-r20-z-hk4 <5,2,m>                q=2 n=5 m= 4         {'r': 36, 'e': 8, 'rho': 4, 'l': 12, 'h': 23, 'delta': 0, 's': 7, 'max_step_cost': 4} checks: 8, failed: none
3x2x4-r20-z-hk4 <3,2,m>                q=3 n=3 m= 4         {'r': 20, 'e': 0, 'rho': 3, 'l': 4, 'h': 3, 'delta': 0, 's': 13, 'max_step_cost': 3, 't': 2, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x4-r20-z-hk4 <3,2,m>                q=3 n=3 m= 4 basis   {'r': 20, 'e': 0, 'rho': 3, 'l': 4, 'h': 3, 'delta': 0, 's': 13, 'max_step_cost': 3, 't': 2, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x4-r20-z-hk4 <4,2,m>                q=3 n=4 m= 4         {'r': 28, 'e': 4, 'rho': 4, 'l': 8, 'h': 11, 'delta': 0, 's': 13, 'max_step_cost': 4, 't': 4, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x4-r20-z-hk4 <4,2,m>                q=3 n=4 m= 4 basis   {'r': 28, 'e': 4, 'rho': 4, 'l': 8, 'h': 11, 'delta': 0, 's': 13, 'max_step_cost': 4, 't': 4, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x4-r20-z-hk4 <5,2,m>                q=3 n=5 m= 4         {'r': 36, 'e': 8, 'rho': 4, 'l': 12, 'h': 23, 'delta': 0, 's': 13, 'max_step_cost': 4} checks: 8, failed: none
3x2x5-r25-z-hk5 <3,2,m>                q=2 n=3 m= 5         {'r': 25, 'e': 0, 'rho': 4, 'l': 5, 'h': 4, 'delta': 0, 's': 7, 'max_step_cost': 4, 't': 3, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x5-r25-z-hk5 <3,2,m>                q=2 n=3 m= 5 basis   {'r': 25, 'e': 0, 'rho': 4, 'l': 5, 'h': 4, 'delta': 0, 's': 7, 'max_step_cost': 4, 't': 3, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x5-r25-z-hk5 <4,2,m>                q=2 n=4 m= 5         {'r': 35, 'e': 5, 'rho': 5, 'l': 10, 'h': 14, 'delta': 0, 's': 7, 'max_step_cost': 5, 't': 5, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x5-r25-z-hk5 <4,2,m>                q=2 n=4 m= 5 basis   {'r': 35, 'e': 5, 'rho': 5, 'l': 10, 'h': 14, 'delta': 0, 's': 7, 'max_step_cost': 5, 't': 5, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x5-r25-z-hk5 <5,2,m>                q=2 n=5 m= 5         {'r': 45, 'e': 10, 'rho': 5, 'l': 15, 'h': 29, 'delta': 0, 's': 7, 'max_step_cost': 5} checks: 8, failed: none
3x2x5-r25-z-hk5 <3,2,m>                q=3 n=3 m= 5         {'r': 25, 'e': 0, 'rho': 4, 'l': 5, 'h': 4, 'delta': 0, 's': 13, 'max_step_cost': 4, 't': 3, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x5-r25-z-hk5 <3,2,m>                q=3 n=3 m= 5 basis   {'r': 25, 'e': 0, 'rho': 4, 'l': 5, 'h': 4, 'delta': 0, 's': 13, 'max_step_cost': 4, 't': 3, 'kappa': 0, 'd': 1, 'max_return_cost': 1} checks: 17, failed: none
3x2x5-r25-z-hk5 <4,2,m>                q=3 n=4 m= 5         {'r': 35, 'e': 5, 'rho': 5, 'l': 10, 'h': 14, 'delta': 0, 's': 13, 'max_step_cost': 5, 't': 5, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x5-r25-z-hk5 <4,2,m>                q=3 n=4 m= 5 basis   {'r': 35, 'e': 5, 'rho': 5, 'l': 10, 'h': 14, 'delta': 0, 's': 13, 'max_step_cost': 5, 't': 5, 'kappa': 0, 'd': 0, 'max_return_cost': 0} checks: 20, failed: none
3x2x5-r25-z-hk5 <5,2,m>                q=3 n=5 m= 5         {'r': 45, 'e': 10, 'rho': 5, 'l': 15, 'h': 29, 'delta': 0, 's': 13, 'max_step_cost': 5} checks: 8, failed: none
runs: 85  runs with a failed check: 0  max m/rho: 1.5
```

`python3 p3_elimination.py`:

```text
q=2: dim U0=3: s=7 (q^2+q+1=7), coordinate types not annihilated: 0 of 63;  dim U0=2: s=3, not annihilated: 6 of 15
q=3: dim U0=3: s=13 (q^2+q+1=13), coordinate types not annihilated: 0 of 728;  dim U0=2: s=4, not annihilated: 48 of 80
q=4: dim U0=3: s=21 (q^2+q+1=21), coordinate types not annihilated: 0 of 4095;  dim U0=2: s=5, not annihilated: 180 of 255
q=5: dim U0=3: s=31 (q^2+q+1=31), coordinate types not annihilated: 0 of 15624;  dim U0=2: s=6, not annihilated: 480 of 624

q=2: product with kappa<=t: max m/e = 103/2 = (18Q-5)/2: True  [t=3 kappa=3 delta=3/2 d=30]; product without: 109/2 = (18Q+1)/2: True; spectral: 163/2 = (18q^3+19)/2: True; spectral with kappa<=t: 157/2 = (18q^3+13)/2: True
q=3: product with kappa<=t: max m/e = 211/2 = (18Q-5)/2: True  [t=3 kappa=3 delta=3/2 d=66]; product without: 217/2 = (18Q+1)/2: True; spectral: 505/2 = (18q^3+19)/2: True; spectral with kappa<=t: 499/2 = (18q^3+13)/2: True
q=4: product with kappa<=t: max m/e = 355/2 = (18Q-5)/2: True  [t=3 kappa=3 delta=3/2 d=114]; product without: 361/2 = (18Q+1)/2: True; spectral: 1171/2 = (18q^3+19)/2: True; spectral with kappa<=t: 1165/2 = (18q^3+13)/2: True
q=5: product with kappa<=t: max m/e = 535/2 = (18Q-5)/2: True  [t=3 kappa=3 delta=3/2 d=174]; product without: 541/2 = (18Q+1)/2: True; spectral: 2269/2 = (18q^3+19)/2: True; spectral with kappa<=t: 2263/2 = (18q^3+13)/2: True
q=7: product with kappa<=t: max m/e = 1003/2 = (18Q-5)/2: True  [t=3 kappa=3 delta=3/2 d=330]; product without: 1009/2 = (18Q+1)/2: True; spectral: 6193/2 = (18q^3+19)/2: True; spectral with kappa<=t: 6187/2 = (18q^3+13)/2: True

n  q  product   spectral  ratio
4 2 2/103 2/163 163/103
4 3 2/211 2/505 505/211
4 4 2/355 2/1171 1171/355
5 2 1/12 1/16 4/3
5 3 1/24 1/54 9/4
5 4 1/40 1/128 16/5
6 2 1/10 3/40 4/3
6 3 1/20 1/45 9/4
6 4 3/100 3/320 16/5
7 2 1/9 1/12 4/3
7 3 1/18 2/81 9/4
7 4 1/30 1/96 16/5
8 2 5/42 5/56 4/3
8 3 5/84 5/189 9/4
8 4 1/28 5/448 16/5
n=4 direct exchange (18Q+1): ['2/109', '2/217', '2/361']
slope over F_2, n=4: 6.019417475728155
n>=5 ratio = q^2/(q+1): True
first m with ceil((n+2+eps)m) > (n+2)m+n-3 (Yang, additive):
 n=4: q=2,3,4 -> m >= [52, 106, 178]
 n=5: q=2,3,4 -> m >= [25, 49, 81]
 n=6: q=2,3,4 -> m >= [31, 61, 101]
 n=7: q=2,3,4 -> m >= [37, 73, 121]
 n=8: q=2,3,4 -> m >= [43, 85, 141]
```
