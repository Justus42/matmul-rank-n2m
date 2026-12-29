Außerhalb der Stufen, ungeprüft, kein Status.

# Trägt die Frobenius-Sättigung in (V-h)?

Auftragsnummer: `opus-vh-frobenius` ([Auftrag](auftrag-opus-vh-frobenius.md)). Lesestand: `main` bei e0aa30d (Merge #2209). Programme: [opus-vh-frobenius/](opus-vh-frobenius/), Start mit `sh run.sh`.

Kennzeichnung: **[H]** hier hergeleitet, ohne fremde Prüfung. **[N]** nachgerechnet mit einem Programm des Ordners. **[Ü]** übernommen, mit Quelle. **[V]** vermutet. R₂(14) und R₂(15) sind keine Eingänge.

## Ergebnistafel

| Nr. | Aussage | Geltung | Art |
|---|---|---|---|
| E1 | **Frobenius-Kern für Transporter.** Mit σ(f) = f² auf K = F₂(s) gilt: n = n₀ ⟺ M_{s²} ⊆ M_s ⟺ M_s ⊆ M_{s²}. Der Abstieg aus FS (reduzierte Zeilenstufenform, r² = r) überträgt sich wörtlich. | jedes binäre ⟨3,2,m⟩-Verfahren | [H] §1 |
| E2 | **Preis von n = n₀.** Bei k = 1, g = 0 gilt 3n₀ ≤ m und 3n₀ ≤ m + 1 − e₀. Also folgt aus n = n₀ schon h* ≥ max(1, e₀). | Klasse k = 1, g = 0 | [Ü] Astra §4 (erste Schranke), [H] §2 (zweite) |
| E3 | **Folgerung.** In E₁₁, C₁₂, 14.7, 14.8 und 15.9 ist jedes Verfahren verdreht. In 15.10 ist es verdreht, außer bei (a, u) = (3, 2) oder a = 4, und bei e₀ ≥ 2 in jedem Fall. In diesen Fällen ist die Frobenius-Invarianz gleichwertig mit der Nichtexistenz des Profils. Sie lässt sich also nicht als Eigenschaft von (V-h) „direkt“ voraussetzen. | die sechs Profile | [Ü] Astra §4 mit Gegenlesung #2191 (k); [H] §2 (Teil e₀) |
| E4 | **Binäre Lesart von FS.** Für U₀ = F(X) (konstante Transporter) gelten reine Erzeugung, voller Spann und Sättigung. Der Grund ist U₀ = A ⊗ H₀. FS ist dort leer (ell = l = 0) und sieht die Verdrehung nicht. | Klasse k = 1, g = 0 | [H] §3.1 mit [Ü] Astra §§4–5 |
| E5 | **Generische Lesart von FS.** Für U_s = ℰ_s(X) ⊂ A_K ⊗ M_s* gelten reine Erzeugung und voller Spann. Die Sättigung ist gleichwertig mit Kos^⊥ = D(s) + A ⊗ ker ℰ_s und gilt bei h* = 0 von selbst. **Es fehlt die Binarität der Punkte.** Statt FS (F) erhält man Sq(Z)(ℓ(s)) = Z(ℓ(s²)). Das verschiebt die Frage nach s², die Invarianz wäre wieder E1. | Klasse k = 1, g = 0 | [H] §3.2 |
| E6 | **Gegenmodell T5.** m = 5, zehn Stellen, dim V = 2m − 1, g = 0, θ ≥ 1, rechte Werte spannen X, n = 2, dim Kos = 3n, 3n = m + 1, h* = 0, k_H = m, ρ_H = 1. Der Raum U_s ist rein, voll und gesättigt, aber n₀ = 0 und M_{s²} ≠ M_s. | Spielmodell ohne Brent | [N] §4 |
| E7 | **Ergänzend.** T3 (m = 3, h* = 1, gesättigt, verdreht). Der echte Zeuge R4 aus OV (m = 17, k = 0) ist gesättigt, hat U₀ = A ⊗ H₀ und ist verdreht (M_{s²} ≠ M_s). Positivkontrollen: 79er und HK (m = 7) sind unverdreht und Frobenius-invariant. | wie angegeben | [N] §4 |
| E8 | **Hängestelle.** Gezeigt werden müsste M_s ⊆ M_{s²}, und zwar global aus Brent zusammen mit k = 1. Keine der drei FS-Voraussetzungen liefert das. R4 zeigt, dass Brent allein nicht reicht. T5 zeigt, dass die lokale Lineare Algebra nicht reicht. | – | [H]/[N] §5 |

**Gesamt.** FS greift in (V-h) nicht so, dass n = n₀ folgt. Von den drei genannten Voraussetzungen fehlt keine. Es fehlt eine vierte, die in FS stillschweigend mitläuft: **die erzeugenden reinen Tensoren haben binäre Punkte**. In (V-h) haben die Punkte der Transporterbedingung die Form p + s q. Der Frobenius-Kern selbst (E1) überträgt sich. Seine Eingangsbedingung ist aber die gesuchte Aussage. In fünf der sechs Profile, und in 15.10 außerhalb eines kleinen Rests, ist sie sogar gleichwertig mit dem Ausschluss des Profils (E3). Die Vermutung der Landkarte (`opus-werkzeug-transfer.md` §4.3, Rang 4) trägt in dieser Form nicht. Der Grund ist nicht eine fehlende Sättigung. Der Raum ist gesättigt, aber nicht binär.

## 0. Eingänge und Notation

[Ü] Notation nach Astra (`../moonshots/astra-verdrehung.md` §1) und OV (`../moonshots/claude/opus-vh-ersparnis-eins.md` §0). Über F₂ sei A = F₂³ und X = F₂^m. Eine Stelle hat linke Spalten p, q und rechte Werte u, v. Die Farbpaare sind (p, u), (q, v) und (p + q, u + v). Für K = F₂(s) sei ℓ(s) = p + s q und ρ(s) = u + s v. Weiter sei D(s) = ⟨ℓ ⊗ ρ⟩ und S(s) = D(s)^⊥.

- M_s ist der Raum der Transporter, also der G : X_K → A_K mit (G ρ(s)) × ℓ(s) = 0 an jeder Stelle. Es gilt n = dim M_s.
- M₀ ist der binäre Raum der Transporter für alle drei Farben. Es gilt n₀ = dim M₀ und M₀ ⊗ K ⊆ M_s (OV 4.1).
- Kos(s) = ⟨[w]_× G⟩ ⊆ S(s), dim Kos = 3n (Lemma F/DIM). Es gilt h* = dim S − 3n.
- Bei k = 1, g = 0 gilt dim D(s) = 2m − 1, also 3n = m + 1 − h*.
- V₀ = Σ D_c ist die binäre Hülle, dim V₀ = 2m − k − g + e₀ (OV 2.5, e₀ ist dort so definiert).
- ℰ_s : X_K → A_K ⊗ M_s* ist die Auswertung x ↦ (G ↦ Gx). Ihr Kern hat die Dimension m − k_H mit k_H = 3n − ρ_H. Nach Astra §1 gilt ρ_H ≤ 1.
- F : X → A ⊗ H₀ (H₀ = F₂^{n₀}) fasst die konstanten Transporter zusammen (Astra §5).

[Ü] Satz FS (`chatgpt-f2-x-drei-sieben.md` §3.1) in der Fassung der Gegenlesung #2205 (`antigravity-gegenlesung-x-drei-sechs-sieben.md` (f), Schritte 1–7). Für den Vergleich wichtig ist Schritt 3: Für Z ∈ L verschwindet die Diagonalhebung auf jedem Erzeuger P ⊗ P ⊗ μ, **weil p_i² = p_i in F₂**. Daraus folgt (F) Sq(Z) ∈ A*·L. Schritt 4–5: W(t²) ⊆ W(t), gleiche Dimension, eindeutige reduzierte Zeilenstufenform, r² = r ⇒ r ∈ F₂.

[Ü] Die sechs Profile (k, g, d, e, h*, n): E₁₁ = (1,0,1,0,0,4), C₁₂ = (1,0,1,0,1,4), 14.7 = (1,0,1,1,0,5), 14.8 = (1,0,2,0,0,5), 15.9 = (1,0,1,1,1,5), 15.10 = (1,0,2,0,1,5), alle in der Klasse θ ≥ 1 (OV §0).

## 1. Der Frobenius-Kern für den Transporterraum

**Satz 1 [H].** Sei σ : K → K, f ↦ f² = f(s²), und M_{s²} der Transporterraum zur Farbe s². Dann sind gleichwertig:

1. n = n₀,
2. M_s = M₀ ⊗ K,
3. M_{s²} ⊆ M_s,
4. M_s ⊆ M_{s²}.

*Herleitung.* (1) ⟺ (2) gilt wegen M₀ ⊗ K ⊆ M_s. Aus (2) folgen (3) und (4), denn ein konstanter Transporter ist Transporter für jede Farbe.

Die Gleichungen von M_s haben Koeffizienten in F₂[s]. Wendet man σ koeffizientenweise an, entstehen die Gleichungen von M_{s²}. σ ist ein injektiver Körperhomomorphismus und erhält deshalb Ränge. Also gilt dim M_{s²} = n, und aus (3) oder (4) folgt M_{s²} = M_s. Sei R die eindeutige reduzierte Zeilenstufenbasis von M_s. Gauß-Elimination vertauscht mit σ, also ist σ(R) die reduzierte Zeilenstufenbasis von M_{s²} = M_s. Aus der Eindeutigkeit folgt σ(R) = R, also r² = r für jeden Eintrag und damit r ∈ F₂. Die Zeilen von R sind binäre Transporter zur generischen Farbe.

Für binäres G gilt

  (G(u + s v)) × (p + s q) = Gu × p + s (Gu × q + Gv × p) + s² Gv × q.

Das ist eine quadratische Form in (1, s), und sie verschwindet genau dann, wenn ihre drei Koeffizienten verschwinden. Das sind genau die Bedingungen der Farben 1, 2 und 3 (die dritte ist die Summe aller drei Koeffizienten). Also liegt R in M₀, und es folgt n ≤ n₀. ∎

[H] Der letzte Schritt ist das Gegenstück zu „Sq(Z)(P) = Z(P) auf binären P“ in FS. Eine quadratische Form in zwei Variablen über F₂ ist durch ihre Werte an den drei binären Punkten bestimmt. Der Abstieg selbst überträgt sich also. Die Eingangsbedingung (3) oder (4) muss aber anderswo herkommen. Satz 1 ist Astras Aussage „j = 0 genau bei n = n₀“ in Frobenius-Form (`astra-verdrehung.md` §2).

## 2. Was n = n₀ in der Klasse kostet

**Satz 2.** Bei k = 1, g = 0 gilt

  (a) 3n₀ ≤ m  [Ü Astra §4 letzter Absatz und §5, gegengelesen in `antigravity-gegenlesung-x-drei-zwei.md` (k) und (l): die 3n₀ Zeilen der konstanten Transporter sind unabhängig, F ist surjektiv],
  (b) 3n₀ ≤ m + 1 − e₀  [H].

*Herleitung von (b).* Für G ∈ M₀ und jeden binären Farbtensor ℓ_c ⊗ ρ_c gilt ⟨[w]_× G, ℓ_c ⊗ ρ_c⟩ = det(ℓ_c, w, G ρ_c) = 0, weil G ρ_c ∥ ℓ_c. Also liegt Kos₀ = ⟨[w]_× G : G ∈ M₀⟩ in V₀^⊥. Nach Lemma F ist dim Kos₀ = 3n₀ (Einschränkung der Unabhängigkeit auf M₀ ⊗ K ⊆ M_s). Daraus folgt 3n₀ ≤ 3m − dim V₀ = m + k + g − e₀. ∎

**Folgerung [H].** Mit 3n = m + 1 − h* gilt

  3(n − n₀) ≥ max(1, e₀) − h*.

- Bei h* = 0 (E₁₁, 14.7, 14.8) ist **jedes** Verfahren verdreht, n − n₀ ≥ 1. Das steht schon bei Astra (§4, „Damit entfällt h* = 0 ohne Verdrehung“).
- [Ü] Bei C₁₂ und 15.9 (h* = 1, d = 1, also a ≤ 2) schließt Astra-zwei §5 (a ≥ 3 bei 6n₀ > 2m − 1) den unverdrehten Fall ebenfalls aus. Unverdreht bleibt nur 15.10 mit (a, u) = (3, 2) oder a = 4 (Astra §4, Gegenlesung #2191 (k)).
- [H] Neu ist: Bei h* = 1 ist jedes Verfahren mit e₀ ≥ 2 verdreht. Das verkleinert den unverdrehten Rest von 15.10 auf e₀ ≤ 1.
- Zusammen mit OV R3 (n − n₀ ≤ 3θ) liegt die Verdrehung in diesen Fällen zwischen 1 und 3θ.

**Folgerung für die Frage des Auftrags [H].** Nach Satz 1 ist die Frobenius-Invarianz von M_s gleichwertig mit n = n₀. Nach Satz 2 und Astra §4 schließt n = n₀ fünf der sechs Profile ganz aus und 15.10 bis auf den Rest (a, u) = (3, 2) oder a = 4 mit e₀ ≤ 1. In E₁₁, C₁₂, 14.7, 14.8 und 15.9 heißt „Frobenius-Invarianz gilt“ also dasselbe wie „das Profil existiert nicht“.

Die Annahme der Landkarte „In (V-h) gibt es keine Verdrehung, also gilt die Frobenius-Invarianz vielleicht direkt“ kehrt das um. Gibt es ein Verfahren des Profils, so ist es verdreht. Die Invarianz kann nur das Ende eines Widerspruchsbeweises sein, nicht sein Eingang. Nur in diesem Rest von 15.10 ist n = n₀ mit allen bekannten Zählungen verträglich. Für ihn bleibt der Frobenius-Weg formal offen. Er braucht dann aber wieder (3) oder (4) aus Satz 1.

## 3. Die Voraussetzungen von FS in (V-h)

FS spricht über einen Raum U ⊂ A ⊗ N. In (V-h) gibt es zwei natürliche Kandidaten.

| Voraussetzung | binäre Lesart U₀ = F(X) ⊂ A ⊗ H₀ | generische Lesart U_s = ℰ_s(X) ⊂ A_K ⊗ M_s* |
|---|---|---|
| reine Erzeugung | gilt [H]: F(U_c) = P_c ⊗ η auf Ω, P ⊗ h auf Y (Astra §5) | gilt [H] über K: ℰ_s(ρ_i) = ℓ_i ⊗ γ_i, die ρ_i spannen X_K (Astra-zwei §5 [Ü]) |
| voller Koeffizientenspann | gilt [H/Ü]: die η spannen H₀ (Astra §5 Schritt 1) | gilt [H]: sonst gäbe es G ≠ 0 mit G ρ_i = 0 für alle i, also G = 0 |
| Sättigung S_U = ker Keil | gilt [H], trivial: U₀ = A ⊗ H₀ | ⟺ Kos^⊥ = D(s) + A ⊗ ker ℰ_s [H]; bei h* = 0 von selbst |
| **binäre Punkte** (in FS stillschweigend) | gilt | **fehlt**: ℓ = p + s q |
| Ergebnis | FS gilt und ist leer | FS-Schritt (F) bricht |

### 3.1 Binäre Lesart: FS ist leer

[H] F ist surjektiv (Satz 2 (a)), also ist U₀ = A ⊗ H₀. Dann gilt M_P = H₀ für jeden Punkt P. S_U ist der ganze symmetrische Teil von A ⊗ A ⊗ H₀, also gleich dem Keilkern. Weiter gilt L = Ann U₀ = 0 und V_U = Λ²A ⊗ H₀, also T = 0. Damit ist ell = l = s_L = 0. FS liefert D_N^U ≥ 0.

U₀ sieht nur M₀. Über n − n₀ kann es nichts aussagen. [N] Bei R4, beim 79er und bei HK gilt rang F = 3n₀ (§4).

### 3.2 Generische Lesart: die Sättigung gilt, die Binarität fehlt

[H] **Sättigungskriterium.** Für Y ∈ A_K ⊗ X_K hat (1 ⊗ ℰ_s)(Y) zum Transporter G die Komponente Y Gᵀ ∈ A ⊗ A. Sie liegt im Keilkern genau dann, wenn Y Gᵀ symmetrisch ist. Das ist gleichwertig mit ⟨Y, [w]_× G⟩ = 0 für alle w. Also ist das Urbild des Keilkerns Kos^⊥. Der Kern von 1 ⊗ ℰ_s ist A ⊗ ker ℰ_s. Die Quadrate der Erzeuger ℓ_i ⊗ ℓ_i ⊗ γ_i sind die Bilder der ℓ_i ⊗ ρ_i, spannen also (1 ⊗ ℰ_s)(D(s)) auf. Die stellenweise Sättigung (und mit ihr S_U = ker Keil) ist daher gleichwertig mit

  Kos(s)^⊥ = D(s) + A ⊗ ker ℰ_s.

Bei h* = 0 gilt 3n = m + 1 und ρ_H ≤ 1, also k_H = m, ρ_H = 1 und ker ℰ_s = 0. Das Kriterium wird zu Kos = S, also zu h* = 0. In E₁₁, 14.7 und 14.8 ist die Sättigung also **automatisch erfüllt**. Bei h* = 1 hängt sie davon ab, ob A ⊗ ker ℰ_s die eine fehlende Richtung füllt (ρ_H = 1). Bei ρ_H = 0 gilt sie nicht.

[H] **Wo FS bricht.** FS gewinnt (F) daraus, dass die Diagonalhebung D(Z) von Z ∈ L jeden Erzeuger P ⊗ P ⊗ μ annulliert. Das gilt, weil Sq(Z)(P) = Σ p_i² Z_i = Z(P). Für ℓ = p + s q ist ℓ_i² = p_i + s² q_i, also

  Sq(Z)(ℓ(s)) = Z(ℓ(s²)).

Die Diagonalhebung annulliert deshalb die Erzeuger ℓ(s²) ⊗ ℓ(s²) ⊗ γ zur Farbe s², nicht die eigenen. Um (F) zu bekommen, müssten die reinen Tensoren zur Farbe s² in U_s liegen. Das ist M_{s²}-Information, also Bedingung (3) oder (4) aus Satz 1. Der Schluss läuft im Kreis.

Selbst bei Erfolg spräche FS hier über die Hilfsvariable t (den generischen Punkt von A), nicht über die Farbe s. Seine Aussage wäre „W(t) ist über K konstant“. Das berührt n − n₀ nicht. Über K ist Sq außerdem nicht K-linear.

[H] Dieselbe Art Bruchstelle steht schon im binären Frobenius-Schritt bei m = 10 bis 12 (`../a10-a12/opus-binaerer-schritt-m10-12.md` §4): Dort verlangt λ² = α(x^{[2]}(v^{[2]})ᵀ) Koeffizienten mit c² = c. Hier verlangt FS Punkte mit p_i² = p_i, und der bewegte Punkt p + s q hat sie nicht.

[H] Damit sind die drei im Auftrag genannten Voraussetzungen in (V-h) entweder trivial erfüllt (binäre Lesart) oder erfüllt bzw. kontrollierbar (generische Lesart). **Die Bruchstelle ist die binäre Lage der Erzeuger.** Sie fehlt genau dort, wo die Verdrehung lebt.

## 4. Gegenmodelle

Programm `pruefe.py`. Jede generische Größe wird an einem zufälligen Punkt s₀ ∈ GF(2⁶⁴) ausgewertet. Das Modul x⁶⁴ + x⁴ + x³ + x + 1 ist nach dem Rabin-Test irreduzibel [N]. Exakt werden die Werte durch zwei Schranken:

- n liegt zwischen dem K-Rang der exakt (binär) bestimmten Polynomtransporter vom Grad ≤ d und der Nullität bei s₀.
- dim D(s) liegt zwischen dem Rang bei s₀ und dim V.
- dim Kos liegt zwischen dem Rang bei s₀ und 3n.

In allen Fällen unten fallen die Schranken zusammen („generic values exact: True“). Die Polynomtransporter prüft eine zweite, unabhängig geschriebene Funktion durch Ausmultiplizieren über F₂[s]. Die Frobenius-Abweichung zählt die Stellen, an denen ein Transporter G ∈ M_s die Bedingung zur Farbe s₀² verletzt. Ein Wert ≠ 0 zeigt G ∉ M_{s²}.

### 4.1 T5: rein, voll, gesättigt, verdreht [N]

Zehn Stellen bei m = 5 (`daten.py`):

| Größe | Wert | (V-h)-Gegenstück |
|---|---|---|
| dim V, g | 9 = 2m − 1, 0 | k = 1, g = 0 |
| θ | 11 | θ ≥ 1 |
| Spann der rechten Werte | 5 = m | Brent |
| n, dim Kos | 2, 6 = 3n | Lemma F |
| h* | 0, also 3n = m + 1 | wie E₁₁, 14.7, 14.8 |
| k_H, ρ_H | 5 = m, 1 | ρ_H ≤ 1 |
| Sättigung über K | ja | §3.2 |
| n₀ | 0 | verdreht |
| Frobenius-Abweichung | 8 und 10 Stellen; dim(M(s₀) + M(s₀²)) = 4 > n | M_{s²} ≠ M_s |

**Was T5 nicht hat.** T5 ist ein Spielmodell. Es fehlen die Brent-Identität, die Unabhängigkeit von Produkten, a ≥ 2, die Schranke θ ≤ u + d_Ω + q (θ = 11 ist viel zu groß) und der Ausschluss von Rang-eins-Matrizen in S(s) (nicht getestet). Wie Dots Spielmodelle in VII §2 zeigt T5 nur, dass die Größen, die FS benutzt (reine Erzeugung, Spann, Sättigung, Dimensionen), zusammen mit der Zahlenlage von (V-h) die Binarität nicht erzwingen. Das Modell ist kein Gegenbeispiel zu (V-h).

**Abweichung vom Auftrag.** Der Auftrag erwartete einen *nicht sättigenden* Raum. Ein solcher wäre hier irreführend, denn bei h* = 0 ist die Sättigung in der generischen Lesart erfüllt (§3.2). T5 ist deshalb ein **sättigender, aber nicht binärer** Raum. Genau an dieser Stelle bricht der Schluss.

### 4.2 Weitere Fälle [N]

| Fall | m | k | θ | e₀ | n | n₀ | h* | gesättigt (K) | rang F = 3n₀ | Frobenius-Abweichung |
|---|---|---|---|---|---|---|---|---|---|---|
| T3 (Spiel) | 3 | 1 | 7 | 3 | 1 | 0 | 1 | ja (ρ_H = 1) | – | 2 Stellen |
| R4, Zeuge aus OV | 17 | 0 | 1 | 1 | 3 | 1 | 8 | ja | ja | 2, 0, 2 Stellen; dim(M(s₀) + M(s₀²)) = 5 > 3 |
| 79er (Kontrolle) | 16 | 1 | 0 | 0 | 5 | 5 | 2 | ja | ja | 0; dim = 5 = n |
| HK m = 7 (Kontrolle) | 7 | 0 | 0 | 0 | 1 | 1 | 4 | ja | ja | 0; dim = 1 = n |

- R4 ist ein echtes binäres Verfahren. Beide Lesarten von FS sind dort erfüllt (U₀ = A ⊗ H₀, U_s gesättigt), und trotzdem gilt M_{s²} ≠ M_s. Die Brent-Identität allein erzwingt die Frobenius-Invarianz also nicht. Eine Herleitung muss k = 1 oder Minimalität benutzen. Das passt zu OV §5.1.
- [N] Die Ungleichung 3n₀ ≤ m + k + g − e₀ und Kos₀ ⊆ V₀^⊥ gelten in allen fünf Fällen. Bei T5 gilt Gleichheit (0 ≤ 0).
- [V] Die stellenweise Sättigung über K gilt in allen drei echten Verfahren, auch bei h* > 0. Ob sie für jedes Brent-Verfahren gilt, habe ich nicht untersucht. Für die Frage hier ist das ohne Belang.

### 4.3 Gegenproben [N]

`gegenproben.py` verlangt, dass jede der folgenden Verfälschungen erkannt wird:

- G1: ein gekipptes Bit in T5 zerstört die verdrehten Transporter.
- G2: das reduzible Modul x⁶⁴ + 1 fällt im Rabin-Test durch.
- G3: der Frobenius-Test gegen die Farbe s₀ selbst (statt s₀²) meldet keine Abweichung; der Test schlägt also nicht grundlos an.
- G4: ein zusätzlicher binärer Nicht-Transporter verletzt Kos₀ ⊆ V₀^⊥.
- G5: die Behauptung „Sättigung erzwingt n = n₀“ wird an T5 widerlegt.

## 5. Drei Ansätze und Hängestelle

Nach der Abbruchregel: drei Ansätze, keiner führt zu n = n₀.

1. **FS auf den konstanten Teil U₀ = F(X).** Alle Voraussetzungen gelten, aber U₀ = A ⊗ H₀ macht FS leer. Der Raum sieht nur M₀. (§3.1)
2. **FS auf das generische Bild U_s.** Reine Erzeugung, voller Spann und, bei h* = 0, auch die Sättigung gelten. (F) bricht, weil die Punkte nicht binär sind: Sq(Z)(ℓ(s)) = Z(ℓ(s²)). T5 zeigt, dass sich das nicht durch eine weitere lokale Bedingung reparieren lässt, die FS schon benutzt. (§3.2, §4.1)
3. **Frobenius-Kern direkt auf M_s.** Der Abstieg trägt (Satz 1). Seine Eingangsbedingung M_{s²} ⊆ M_s ist aber gleichwertig mit n = n₀. Bei h* = 0 ist sie nach Satz 2 gleichwertig mit der Nichtexistenz des Profils. Brent allein liefert sie nicht (R4). (§§1–2)

**Hängestelle [H].** Gezeigt werden müsste M_s ⊆ M_{s²}, also: Jeder Transporter zur Farbe s ist auch einer zur Farbe s². Gleichwertig ist Astras j = 0. Dafür braucht man ein globales Argument aus Brent und k = 1 (Ersparnis), das kein Werkzeug von FS liefert.

Wegen Satz 2 und Astra §4 ist das in E₁₁, C₁₂, 14.7, 14.8 und 15.9 kein Zwischenschritt, sondern der ganze Ausschluss. Für diese fünf Profile ist die Richtung „Verdrehung ⇒ h* ≥ 2“ (Astras Fragestellung) die natürliche, nicht „n = n₀“. Nur für den Rest von 15.10 ((a, u) = (3, 2) oder a = 4, e₀ ≤ 1) bleibt n = n₀ als Zwischenziel sinnvoll. Ein Frobenius-Ansatz müsste dort zeigen, wie die Brent-Identität D(s) und D(s²) koppelt. Es gilt D(s) = π_s(V) mit den Gewichten (1 + s, s + s², s), und D(s²) ist das Bild unter den quadrierten Gewichten. Diese Kopplung habe ich nicht weiter verfolgt.

Gescheiterte Ansätze: `versuche/V-VHF-opus-vh-frobenius.md`.

## 6. Programme

Ordner `opus-vh-frobenius/`, POSIX-`run.sh`, nur Python-Standardbibliothek, unter einer Sekunde, Rückgabecode 0 bei Übereinstimmung mit `ref/ausgabe.txt`.

- `gf.py`: exakte lineare Algebra über F₂ (Bitmasken) und GF(2⁶⁴), Rabin-Test.
- `rahmen.py`: Rahmengrößen einer Stellenliste: V, D_c, V₀, θ, g, e₀, Transporter bei s₀, konstante Transporter, Polynomtransporter (exakt über F₂), Kos, h*, k_H, ker ℰ, Sättigungskriterium, rang F, Frobenius-Abweichung.
- `daten.py`: T3, T5 und Lader für R4, 79er, HK aus dem Repo.
- `pruefe.py`: §4.1 und §4.2.
- `gegenproben.py`: G1–G5.
- `suche.py`: die zeitbegrenzte Zufallssuche, die T3 und T5 fand. Sie läuft nicht in `run.sh` und muss bei einem neuen Lauf nicht dieselben Modelle liefern. Ansatz: G(s) = G₀ + s G₁ wählen, alle Stellen aufzählen, auf denen G ein Transporter ist, und Teilmengen mit der Zahlenlage von (V-h) ziehen.

## 7. Verbrauch und Offenlegung

- Eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke unter fünf Minuten (Suche), die Prüfung unter einer Sekunde.
- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (§§1–2, 5, 8, 11.1), Kopf von `STATUS.md`, Ende von `LOG.md`, der Auftrag, `chatgpt-f2-x-drei-sieben.md` (§§1–3.1), `antigravity-gegenlesung-x-drei-sechs-sieben.md` (Teil 1), `astra-verdrehung.md` mit Auftrag, die Gegenlesung dazu in `antigravity-gegenlesung-x-drei-zwei.md` (j)–(l), `astra-sechzehner-zwei.md`, `opus-vh-ersparnis-eins.md` (§§0–9), `opus-werkzeug-transfer.md`, `versuche/V-AV-astra-verdrehung.md` und `versuche/V-VH-ersparnis-eins.md`.
- Nur überflogen (Kopf, Stichwortsuche): der KM-Bericht `opus-theta-zwei-allgemein.md`, `lage-n2m.md` und `opus-binaerer-schritt-m10-12.md` §4. Keine Aussage hier hängt an ihnen. Die Profilparameter stammen aus OV §0.
- Benutzter Code aus dem Repo: keiner. Der Zeuge `zeuge-verdreht.json`, der 79er und HK werden nur als Daten geladen.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- Alle Aussagen [H] sind behauptet, alle [V] vermutet im Sinn des Protokolls.
