Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Stapleton + 2“, Teilfamilie (Claude Code, Opus 5.5)

## 0. Lesestand und Abgrenzung

- Lesestand: `0dc96c8ebe465925ffc2204741147298bdaf885c` auf `main` (Merge von Pull Request #1305). Das ist der erste Commit auf `main`, der `erkundung/format-npm/auftrag-opus-gegenlesung-stapleton-plus-zwei.md` enthält. Die Datei kam mit `965c337a8692139fb48776a52bdddff6d7aeb92f` hinzu. Der Gegenstand `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` stammt aus demselben Commit und ist dort unverändert.
- Gelesen habe ich `CLAUDE.md`, den Auftrag und den Bericht vollständig. Als Eingang habe ich `chatgpt-stapleton-plus-eins.md` §§3–7 (im Folgenden S1) und meine frühere Gegenlesung `opus-gegenlesung-stapleton-plus-eins.md` gelesen. Aus `chatgpt-literaturwache-stapleton-plus-eins.md` habe ich nur §2.4 (Landsberg-Formel) gelesen, um eine Zahl aus §6 nachzurechnen.
- Bewusst nicht gelesen habe ich `begleitchat-lesenotiz-stapleton-plus-eins.md` und `antigravity-lesung-stapleton-plus-eins.md`, damit ich nicht an ein fremdes Urteil gebunden lese. `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht geöffnet. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- Nicht Gegenstand: Neuheit und Literaturlage. §6 habe ich nur arithmetisch nachgerechnet. Die S1-Eingänge (1), (2), (4)–(10) und die gewichtete Quadrikeninjektivität aus S1 §5.1 nehme ich als gegengelesen. Sie gehen hier unverändert ein, denn keiner hängt von e ab, außer (4), (6) und (8), die e ausdrücklich enthalten.
- Ein Rechenblock von etwa zehn Minuten, siehe §6. Im Repo liegt davon nichts.

## 1. Gesamturteil

Ich habe jeden Schritt nachgerechnet, den die Teilfamilie braucht: Lemma (DG), (W), (G+), (P+), (Q-sub), (Q-out) und die Fallrechnung in §4.1 und §4.2. In den Prüfpunkten 1 bis 4 habe ich **keine Lücke gefunden**, die den Schluss bricht. Die Teilaussage

R(⟨n,p,m⟩) ≥ (n+p)m + n für m ≥ n ≥ 6, ⌊(n−1)/2⌋ + 3 ≤ p ≤ n, sowie für n = p = 5, m ≥ 5,

folgt nach meiner Lesung aus S1 und den in §§2–4 des Berichts hergeleiteten Aussagen, über jedem Körper.

Eine ganzzahlige Abzählung aller Profile mit genau den Filtern, die der Bericht herleitet, bestätigt das (§6.1). Dabei habe ich (W) und (P+) nicht als Filter eingesetzt, sondern nur ihre Quellen. Die profilfreien Paare (d, a) sind dann genau die Teilfamilie samt (4, 4). Am Rand a = d/2 + 1 bleibt genau das Profil (Rand) aus §5.1 übrig. (DG) und (Q-out) sind beide nötig: Ohne eines der beiden bleiben in jedem abgezählten Fall der Familie Profile übrig.

In §5 habe ich eine kleine Ungenauigkeit gefunden (§5 unten). Die Teilfamilie berührt sie nicht.

Dies ist eine einzelne Gegenlesung. Sie ersetzt keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status.

## 2. Prüfpunkt 1: Lemma (DG), §2.2

**Erste Lücke: keine.** Ich gehe die Teile in der Reihenfolge des Auftrags durch.

**Objekt und Orientierung.** R = (Ŵ*)⁻¹G liegt in (X⊗Y)* und hat genau Dimension j. Denn Ŵ* bildet (X⊗Y)* bijektiv auf 𝒦^⊥ ab, und G ⊂ 𝒦^⊥ (S1 §4.3). T(x): Y → F̄^j, y ↦ (r_ν(x⊗y))_ν ist eine j×m-Matrix, deren Einträge linear in x sind.

Die Orientierung ist die richtige. Die a-fache Vielfachheit sitzt in U = Y^a. Deshalb muss der Kern in Y liegen, damit die Faser (ker T(x))^{⊕a} entsteht. Ein Element (φ₁, …, φ_a) ∈ R^{⊕a} hat auf x⊗η = (x⊗y₁, …, x⊗y_a) den Wert Σ φ_i(x⊗y_i). Dieser Wert verschwindet, sobald T(x)y_i = 0 für alle i gilt. Proportionale y_i werden dabei nicht verlangt. In der umgekehrten Orientierung (Kern in X bei festem y) erhielte man nur die Faser P^{a−1} aus S1 (7).

**Kodimension.** dim ker T(x) ≥ v ist gleichwertig mit rk T(x) ≤ m − v =: k'. Die Varietät der j×m-Matrizen vom Rang ≤ k' ist irreduzibel und hat für 0 ≤ k' ≤ min(j, m) die Kodimension (j−k')(m−k') = (w+v)·v = c.

- k' ≥ 0 folgt aus v ≤ m.
- k' ≤ j folgt aus w + v ≥ 0.
- k' ≤ m folgt aus v ≥ 1.

Die Randfälle stimmen: c = 0 für w + v = 0 (ganzer Matrizenraum), und k' = 0 ist der Nullpunkt. Die Parametrisierung im Bericht gibt auf dem offenen Stratum die Dimension k'(j + m − k'). Das ist dasselbe.

**Urbildkegel bei nicht injektivem x ↦ T(x).** Der Schnitt des Graphen Γ (irreduzibel, Dimension d+1) mit X × D_{k'} (irreduzibel, Kodimension c) im affinen Raum X × Mat_{j,m} ist nicht leer, denn er enthält (0, 0). Nach dem affinen Dimensionssatz hat jede Komponente Dimension ≥ d + 1 − c. Er ist isomorph zum Urbild, und Injektivität wird nirgends gebraucht.

Für c ≤ d hat die Komponente durch 0 Dimension ≥ 1. Sie ist ein Kegel, denn die Skalierung mit F̄^× ist eine irreduzible Gruppe und erhält jede Komponente. Ihr projektives Bild Z' ⊂ Z_v hat also Dimension ≥ d − c. Erst hier wird c ≤ d gebraucht.

**Inzidenz und Vektorbündel.** Auf der reduzierten Komponente Z' ist der Rang von T(x) unterhalbstetig. Er nimmt also auf einer dichten offenen Teilmenge Z'° seinen generischen Wert r₀ ≤ m − v an. Dort ist ker T(x) ein Vektorbündel vom Rang m − r₀ ≥ v.

Die Inzidenz über Z'° ist das projektive Bündel P((ker)^{⊕a}). Es hat Dimension dim Z' + a(m − r₀) − 1 ≥ d − c + av − 1. Sein Abschluss liegt in der abgeschlossenen Inzidenz, denn die Bedingungen T(x)y_i = 0 sind abgeschlossen.

**Segre und (SN).** Die Segre-Abbildung P(X) × P(U) → P(X⊗U) ist eine abgeschlossene Einbettung. Das Bild V hat also dieselbe Dimension und besteht aus zerlegbaren Tensoren x⊗η mit x ≠ 0 und η ≠ 0 über F̄.

Es gilt dim row M = rk M = dim P = b + l. Damit ist B_* = b + l − aj genau die Kodimension von R^{⊕a} in row M. Eine gemeinsame Nullstelle der B_* Ergänzungsformen auf V wäre eine Nullstelle von ganz row M ⊗ F̄. Dann läge x⊗η in ker M ⊗ F̄, also q_x B_η = 0. Das schließt (SN) nach Skalarerweiterung aus, und S1 §3 sichert (SN) ausdrücklich nach jeder Erweiterung.

Der projektive Dimensionssatz gibt B_* ≥ dim V + 1 ≥ d − c + av. Durch Einsetzen folgt (DG):

l − aw ≥ d − v(w+v) + av ⟺ l ≥ d + (a−v)(w+v).

**Vergleich mit (7).** Für v = 1 und 0 ≤ w + 1 ≤ d ist (DG) dasselbe wie (G1): d + (a−1)(w+1) = d + a − 1 + (a−1)w. Für w ≤ 0 und v = 1 − w gibt (DG) l ≥ d + a + w − 1. Das ist für a ≥ 3 und w < 0 schärfer als (7), denn (a−1)w ≤ w. Der Bericht sagt das richtig.

**Bemerkung (nicht Teil der Prüfung).** Der Nullort von R^{⊕a} auf der Segre-Varietät ist genau die Vereinigung der Inzidenzen über alle v. (DG) über alle zulässigen v schöpft deshalb die Information aus R^{⊕a} ⊂ row M und (SN) aus, wenn die Strata die erwartete Dimension haben. Für generisches R ist das zu erwarten. Nachgerechnet habe ich es nicht. Weitere Ausschlüsse brauchen also Struktur von R, nicht eine bessere Zählung.

*Präzisierungen (keine Lücken):*

- Der Satz „Über einer dichten offenen Menge einer Komponente …“ sollte die Komponente Z' mit dim Z' ≥ d − c ausdrücklich festlegen und den generischen Rang r₀ ≤ m − v nennen.
- Dass die Komponente durch 0 positive Dimension hat, folgt erst aus c ≤ d. Der Bericht sagt „nichtleer“, gemeint ist „mit einer Komponente positiver Dimension“.
- dim R = j sollte mit dem Hinweis auf die Bijektivität von Ŵ* auf 𝒦^⊥ dastehen.

## 3. Prüfpunkt 2: (W), (G+), (P+), §2.3

**Erste Lücke: keine.**

**(W).** Aus h ≥ (d−1)ρ + δ + (d−2)q/2 ≥ (d−1)d folgt w ≥ h − d² ≥ −d. Bei w = −d sind alle Ungleichungen scharf. Wegen d ≥ 3 ist d − 2 > 0, also gelten ρ = d, δ = 0, q = 0 und h = d(d−1). Aus (1) folgt k = d. Wegen a ≥ 2 und m ≥ d+1 ist s = am − d ≥ d + 2 ≥ 2. Dann verlangt (10) k ≥ 2d − 1 > d, ein Widerspruch.

**Zweig.** Aus w ≥ d folgt l ≥ aw ≥ ad wegen B_* ≥ 0. Aus l < ad folgt also w ≤ d − 1.

**(G+).**

- Für 1 − d ≤ w ≤ 0 ist v = 1 − w ∈ [1, d]. Weiter ist w + v = 1 und c = 1 − w ≤ d. Gebraucht wird v ≤ m, und das gilt wegen m ≥ d + 1. Dann gibt (DG) l ≥ d + (a − 1 + w).
- Für 0 ≤ w ≤ d − 1 ist v = 1 und c = w + 1 ≤ d. Es gilt d + (a−1)(w+1) − (d + a + w − 1) = (a−2)w ≥ 0.

**(P+).** Ich setze l = d + u + q und w ≥ −d + (d−1)u + δ + (d−2)q/2 in l ≥ d + a + w − 1 ein. Das gibt (d−2)u + δ + (d−4)q/2 ≤ d − a + 1. Der q-Koeffizient ist für d = 4 null und für d = 3 negativ. §4 benutzt ihn nur für d ≥ 5 als positiv. Für d = 4 braucht §4.2 ihn nicht.

**(12+).** Es gilt a·d² − [a(d−1) − 1]·d = d(a+1). Zusammen mit l = ρ + q ist (12+) genau (2) mit (6) bei e = d. Die Grenze l ≤ m + d folgt aus P ⊂ 𝒦 mit dim 𝒦 = b + m + d.

*Präzisierung:* (G+) braucht nur m ≥ d. Die Bedingung m ≥ n wird erst über s > 0 und (W) wirksam.

## 4. Prüfpunkt 3: (Q-sub) und (Q-out), §3.1

**Erste Lücke: keine.**

**Quadrikeninjektivität auf D_R.** Für η ∈ D_R ∖ 0 gilt q_x q_{x'} B_η = u⁻¹ μ_η A_x A_{x'}. Dabei ist μ_η = B_η/u und u = A_{x₀} koordinatenweise ungleich null. Also ist 𝒜²B_η = u⁻¹ · {μ_η Q(A) : Q ∈ Sym²X}.

Die gewichtete Quadrikeninjektivität aus S1 §5.1 gilt genau für η ∈ D_R ∖ 0. Sie braucht die Rückkehrabbildung E_η, und die gibt es nur auf D_R. Sie gilt in jeder Charakteristik. Daraus folgt dim 𝒜²B_η = dim Sym²X = binom(n+1, 2) = Q_n. Die Multiplikation mit u⁻¹ ist eine invertierbare Diagonalabbildung.

**Verkürzung.** Wähle eine Koordinatenmenge S mit |S| = dim T − 1, auf der π_S|_{B(T)} den Rang |S| hat. B ist injektiv, also gilt dim B(T) = dim T. Der Kern von π_S auf B(T) ist eine Gerade B_η mit η ∈ T ∖ 0.

- Wegen 1 ∈ 𝒜 ist B(T) ⊂ 𝒜²B(T). Damit ist π_S auf 𝒜²B(T) surjektiv.
- Weil die Produkte koordinatenweise sind, verschwindet 𝒜²B_η auf S.

Also gilt dim 𝒜²B(T) ≥ (dim T − 1) + Q_n. Für dim T = 1 ist S leer. An keiner Stelle wird ein innerer Kern D₀ vorausgesetzt.

**Zielinklusion.** Auf D_R gilt 𝒜B(D_R) ⊂ B. Daraus folgt 𝒜²B(D_R) = 𝒜·𝒜B(D_R) ⊂ 𝒜B = P. Mehr sagt der Bericht nicht, insbesondere nicht die Inklusion in B. Mit dim P = b + l = k + s + l folgt für s > 0 die Ungleichung k + l ≥ Q_n − 1 = d(d+3)/2.

Die Rechnung in §6.2 bestätigt diese Unterscheidung. In allen Fällen mit s > 0 liegt 𝒜²B(D_R) in P, aber nicht in B.

*Präzisierung:* In §3.1 steht „Wähle dim T − 1 auf B(T) unabhängige Koordinatenzeilen“. Gemeint ist, dass die Einschränkung der Koordinatenprojektion auf B(T) den Rang dim T − 1 hat. So wie oben formuliert ist es eindeutig.

## 5. Prüfpunkt 4: Fallrechnung §4.1 und §4.2

**Erste Lücke: keine.**

**§4.1** (d ≥ 5, ⌊d/2⌋ + 2 ≤ a ≤ d, m ≥ d+1).

- Die Übersetzung stimmt: p = a + 1, n = d + 1, und ⌊(n−1)/2⌋ + 3 ≤ p ⟺ a ≥ ⌊d/2⌋ + 2. Also gilt a ≥ 4. Die Voraussetzungen von S1 (n ≥ 4, p ≥ 3, m ≥ 4, am ≥ d) sind erfüllt.
- Es gilt L − C = ad/2 > 0, und C = a(d−2)/2 − 1 ≥ 5. Damit folgt C(u+q) ≤ d(a+1).
- **6C − d(a+1) = (2a−1)d − 6a − 6.** Am Punkt (3, 5) ist der Wert 1. Die partiellen Differenzen sind 2a − 1 > 0 in d und 2d − 6 > 0 in a für d ≥ 4. Also ist der Ausdruck > 0. Daraus folgt u + q ≤ 5 und l ≤ d + 5 < 4d ≤ ad.
- Zusammen mit (W) liegt w in [1−d, d−1]. Damit gelten (G+) und (P+).
- **u = 0 aus (P+).** Es gilt D = d − a + 1 ≤ ⌈d/2⌉ − 1 < d/2. Es gilt d − 2 > D, denn das ist a > 3. Die übrigen Summanden in (P+) sind ≥ 0, weil d ≥ 5. Also ist u = 0.
- Aus (P+) folgt δ ≤ D.
- **s > 0.** Es gilt s ≥ a(d+1) − d − (d−1)(d−a+1) = d(2a−d−1) + 1. Wegen 2a ≥ 2⌊d/2⌋ + 4 ≥ d + 3 ist das ≥ 2d + 1.
- **Schranke für k + l.**
  - Es gilt k ≤ d + (d−1)δ und l = d + q.
  - Aus (P+) mit u = 0 folgt (d−1)δ + (d−1)(d−4)q/2 ≤ (d−1)D.
  - Mit (d−1)(d−4)/2 ≥ 2 ≥ 1 folgt k + l ≤ 2d + (d−1)D.
  - Wegen D < d/2 ist 2d + (d−1)D < 2d + d(d−1)/2 = d(d+3)/2.
  - Das widerspricht (Q-out).

**§4.2** (d = a = 4, also n = p = 5, m ≥ 5).

- (12+) lautet 11u + 4δ + 3q ≤ 20. Daraus folgt u + q ≤ 6 und l ≤ 10 < 16. (P+) lautet δ + 2u ≤ 1. Also gilt u = 0 und δ ≤ 1.
- Es gilt k ≤ 7 und s ≥ 20 − 7 = 13. Dann erzwingt (10) k ≥ 7, also k = 7 und δ = 1.
- (Q-out) verlangt 7 + 4 + q ≥ 14, also q ≥ 3.
- Mit h ≥ 3·4 + 1 + q folgt w ≥ q − 3 ≥ 0. Mit w ≤ ⌊l/4⌋ ≤ 2 folgt c = w + 1 ≤ 3 ≤ d. Damit ist (DG) mit v = 1 anwendbar.
- (DG) mit v = 1 gibt 4 + q ≥ 4 + 3(w+1) ≥ 4 + 3(q−2). Daraus folgt q ≤ 3, also q = 3, l = 7 und w = 0.
- **(DG) mit v = 2:**
  - Die Bedingungen sind erfüllt: v ≤ m, w + v = 2 ≥ 0 und c = 2·2 = 4 = d.
  - Die Kodimension ist (j − (m−2))·2 = 2·2 = 4. Z₂ ist also ein nichtleerer Ort der projektiven Dimension ≥ 0 in P⁴.
  - Die Faser hat Dimension ≥ 2·4 − 1 = 7.
  - (DG) gibt l ≥ 4 + (4−2)(0+2) = 8, ein Widerspruch zu l = 7.

**Schluss.** Eine Zerlegung der Länge (n+p)m + n − 1 mit nichtnullen Faktoren ist in beiden Bereichen ausgeschlossen. Kürzere Längen schließt S1 aus. Daraus folgt die Teilaussage. Alle Schritte sind Ungleichungen zwischen ganzen Dimensionen mit rationalen Koeffizienten. Im Körper wird nirgends geteilt, außer durch die koordinatenweise nichtnullen Einträge von u. Der Körper K ist beliebig, und F = K(z) ist unendlich.

*Präzisierung:* In §4.2 folgt q ≤ 5 schon aus 3q ≤ 16. Damit ist w ≤ ⌊9/4⌋ = 2 direkt sichtbar.

## 6. Rechnung (ein Block, etwa zehn Minuten)

### 6.1 Fallrechnung abgezählt

Ich habe alle ganzzahligen Profile (u, δ, q, k, h, w) bei e = d abgezählt. Die Filter waren die, die der Bericht herleitet:

- (12+);
- (1) mit δ ≤ min(ρ, (d−1)(k−ρ));
- l ≤ m + d;
- (10);
- (Q-out) bei s > 0;
- h zwischen der Sternschranke (2) und min(dl, binom(d,2)·k);
- w zwischen max(−m, h − d²) und ⌊l/a⌋;
- (7) bzw. l ≥ ad;
- (DG) für jedes zulässige v.

(W) und (P+) habe ich **nicht** als Filter eingesetzt. Abgezählt wurde für d = 3..13, a = 2..d und m = d+1..d+4.

- Profilfrei sind genau die Paare (d, a) mit d ≥ 5 und a ≥ ⌊d/2⌋ + 2 sowie (4, 4). Das ist die Teilfamilie, nicht mehr und nicht weniger.
- Am Rand d gerade, a = d/2 + 1 (d = 6, 8, 10, 12) bleibt für jedes m genau ein Profil. Es ist (u, δ, q, k, h, w) = (0, d/2, 0, d(d+1)/2, d² − d/2, −d/2), also (Rand) aus §5.1.
- Ohne (DG) bleiben etwa bei (d, a) = (5, 4), (5, 5), (6, 5), (4, 4) jeweils 16, 16, 37, 10 Profile. Ohne (Q-out) bleiben 10, 1, 10, 3. Beide Werkzeuge sind also nötig.

### 6.2 Lille-Verfahren

Ich habe Verfahren aus dem Lille-Katalog genommen: ⟨3,4,5;47⟩, ⟨4,4,4;48⟩, ⟨4,4,5;61⟩, ⟨4,5,5;76⟩, ⟨5,5,5;93⟩, ⟨4,5,6;90⟩, ⟨5,5,6;110⟩. Dazu kamen kleine Formate mit äußerem Kern: ⟨2,2,2;7⟩, ⟨2,2,3;11⟩, ⟨2,3,3;15⟩, ⟨2,2,4;14⟩, ⟨2,3,4;20⟩, ⟨3,3,4;29⟩. Jedes Verfahren lief in allen sechs Orientierungen.

Je Verfahren habe ich zuerst die Trilinearform Tr(ABC) bestätigt. Gerechnet wurde über F_P mit P = 2³¹ − 1 und zufälligen z_i an Stelle der transzendenten Variablen.

- **(5) und (DG).** In allen Fällen gilt R^{⊕a} ⊂ row M. In jedem Fall mit zulässigem v gilt B_* ≥ d − c + av.
  - Bei den großen Verfahren ist der Abstand groß (≥ 15), denn die Verfahren liegen weit über der Schranke.
  - Bei ⟨2,3,2;11⟩, ⟨2,3,3;15⟩ und ⟨4,3,2;20⟩ ist er 1 oder 2.
  - Beispiele: ⟨4,4,5⟩ mit j = 1, w = −4, B_* = 38; ⟨5,4,5⟩ mit j = 5, w = 0, B_* = 36, wo v = 1, 2 zulässig sind; ⟨4,3,3⟩ mit w = −2, wo v = 2, 3 zulässig sind.
- **(Q-sub), (Q-out) und Quadrikeninjektivität.** Bei allen großen Verfahren ist s = 0. Diese Werkzeuge ließen sich dort nicht prüfen. Bei den kleinen Formaten ist s = 1 bis 4. Dort gilt:
  - dim 𝒜²B_η = Q_n;
  - dim 𝒜²B(D_R) ≥ s + Q_n − 1, mit Gleichheit in allen Fällen;
  - 𝒜²B(D_R) ⊂ P, aber nicht ⊂ B;
  - k + l ≥ Q_n − 1.
- Die Lille-Dateien wurden am 15. Dezember 2026 abgerufen. Dateien und Skripte liegen nur im Scratchpad der Sitzung.

Die Rechnung prüft die Identitäten und Ungleichungen, nicht den Gleichheitsfall. Sie ersetzt die Prüfung des Beweises nicht.

## 7. Prüfpunkt 5: §5, nur auf Fehler gelesen

**Fehler, die die Teilfamilie berühren: keine.** Die Teilfamilie hängt nicht von §5 ab. §4 benutzt weder HK-gen, HK+, P-sub noch Q-inner.

**Ungenauigkeit in §5.3, Schritt 1.** Dort steht: „bei s = 1 gilt k ≥ d durch die injektive Rückkehr einer Linie“. Die injektive Rückkehr gibt dim 𝒜B(D_R) = n, also p_* = d. So wird es in Schritt 4 auch benutzt. k ≥ d folgt dagegen schon aus k ≥ ρ ≥ d nach (1). Die Aussage stimmt, nur die Begründung ist verrutscht.

**Nachgerechnet und richtig:**

- **§5.1:** u = 0. Es gilt s ≥ d + 1, und die Gleichheit erzwingt q = 0, δ = d/2 und k = d(d+1)/2, denn (d−1)(d−4)/2 > 1 für d ≥ 6. Weiter gilt w = −d/2 und h = d² − d/2. Zulässig für (DG) sind nur v ∈ {d/2, d/2+1}, denn v = d/2 + 2 gibt c = d + 4. Beide v geben nur l ≥ d. Die Abzählung in §6.1 bestätigt (Rand) als einziges Profil.
- **§5.2:**
  - Für d = 3 ist die Identifikation von 𝒞 mit H richtig: (c₁₂, c₁₃, c₂₃) = (u₃, −u₂, u₁), und die Blöcke stimmen bis auf Umordnung und ein Vorzeichen überein. Damit gilt s − d₀ ≤ 3k − h.
  - Die Schur-Folgerung T ⊂ I ist richtig.
  - Die Schranken q ≤ (d−1)t und t ≤ min(ρ, (d−1)q) sind richtig.
  - Bei δ = 1 gilt t ≤ ρ − 1: Die Menge {B_f ≠ 0} ist nichtleer, weil N ≠ 0. Die Bedingung C_f(T) = 0 ist linear in f.
  - Die Einbettung des Projektionskerns in symmetrische Matrizen mit Einträgen in T ist richtig. Auch in Charakteristik 2 wird nur Symmetrie verlangt.
- **§5.3, Beispielprofil d = 3, a = 2:** Alle genannten Filter einschließlich κ = min(12, 10) = 10 sind erfüllt. Die Schranke q ≤ 12 ist richtig.
- **§6, arithmetisch:**
  - Für ⟨5,5,10⟩ stimmen die Bläser-Werte 97 und 98.
  - Landsberg (k = 1) gibt 85, k ≥ 2 gibt weniger.
  - Die Substitutionsobergrenzen 96, 91, 92, 87, 87 stimmen.

**Nebenbefund zur Einordnung (nicht Prüfpunkt).** In der Familie ⟨n,n,m⟩ liegt die Landsberg-Schranke über ℂ mit k = 1 über 2nm + n, wenn n² − 4n > nm/2, also für n ≥ 9 und n ≤ m < 2n − 8. Für m = n gilt das ebenso für Bläsers quadratische Schranke. Beispiel ⟨9,9,9⟩: 171 gegen 176. Der Bericht nennt nur den quadratischen Fall. Die Teilaussage bleibt davon unberührt. Für die Frage, wo sie die beste bekannte Schranke ist, gehört der fast quadratische Bereich mit großem n dazu.

## 8. Empfehlung für eine spätere Prüfung

- (DG) ist die einzige neue geometrische Aussage. Ihr Beweis braucht dieselben Werkzeuge wie S1 (7), dazu die Irreduzibilität und Kodimension der Determinantenvarietät und ein Faserdimensionsargument.
- Für eine Lean-Fassung ist (DG) zusammen mit (7) der schwerste Teil. Q-sub, Q-out und die Fallrechnung in §4 sind lineare Algebra und ganzzahlige Arithmetik und lassen sich direkt formalisieren.
