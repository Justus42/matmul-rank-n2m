Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von Satz I, Hüllensatz und Kerntermen (Pakete P1 und P2)

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus-gegenlesung-produktspann.md` (Auftragsnummer `opus-gegenlesung-produktspann`).

**Lesestand:** Der Auftrag kam mit Commit `faba52a` auf `main`. Der erste Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `5710d98` (Merge von Pull Request #1868). An diesem Stand habe ich gearbeitet.

**Gegenstand:** `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`, im Folgenden „Fable“. Gelesen habe ich §3 (Satz I mit Folgerung), §4 ((H1) bis (H5)), §6.1 ((K1) bis (K4), (K6) bis (K8)) und die Brücke zu Dots Paarzahl. (K5), §5 und §6.2 bis §9 lese ich nur dort mit, wo sie in diese Aussagen eingehen.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `opus-gegenlesung-produktspann/` selbst gerechnet. *übernommen (Quelle)*: aus der genannten Datei, hier nicht nachgerechnet. *vermutet*: nicht belegt.

---

## Kurztabelle

| Aussage | Urteil | Kern |
|---|---|---|
| Satz I, Teil g (dim S = Rang der Auswertung von V) | trägt | hergeleitet, an vier Verfahren und 42 Basen nachgerechnet |
| Satz I, Teil n (Prüfstelle 1) | trägt mit Präzisierung | H lässt sich ohne Normierung schreiben: φ(ρ_v(t)) ∈ ⟨ℓ_v(t)⟩. Die Form mit a₀ = 1 braucht die offene Bedingung ℓ_{v,0}(t) ≠ 0 für alle t. |
| Satz I, Teil s | trägt | dieselben Gleichungen eine Stufe weiter, linear in ℓ ⊗ ρ |
| Satz I, Teile h*, v, d + e | trägt | richtig an die übernommenen Identitäten angeschlossen |
| Satz I, Teil d (hängt von der Basis ab) | trägt | Gegenbeispiel nachgerechnet: im 65er d = 0 und d = 2, im 69er d von 1 bis 8 |
| Folgerung: vier Klassen; 13.2 und 13.3 sind eine Klasse | trägt mit Präzisierung | Gleiche Invarianten. Ein Spann mit θ ≥ 1 hat aber keine Basis mit Profil 13.2. „In zwei Basen gelesen“ gilt nur für θ = 0. |
| (H1) | trägt | – |
| (H2) Paare | trägt | Paarsumme = τ_{P⊗y} an 117 reinen Vektoren nachgerechnet |
| (H3) Hüllensatz | trägt | an 120 aufgefüllten Spannen nachgerechnet |
| (H4) Paarbasis (Prüfstelle 2) | trägt mit Präzisierung | Die Paare müssen über einer Basis von V aus reinen Vektoren gebildet werden. Sonst trägt der Zählschritt für dim C nicht. |
| (H5) | trägt mit Präzisierung | Satz 1′ der Quelle ist für r = 5m − 1 formuliert. V = ∏ D_c folgt für jedes r aus Satz 1 mit σ = 0 (hier hergeleitet). |
| (K1) | trägt | – |
| (K2) | trägt | – |
| (K3) | trägt | – |
| (K4) (Prüfstelle 3) | trägt | Zählung β + k₀ und Lage der gekreuzten Tensoren nachvollzogen |
| (K6) | trägt mit Präzisierung | bedingt auf (K5). „Höchstens π′ aktive Terme je linker Matrix“ gilt nur in einer Basis mit möglichst vielen inaktiven Termen. In Zufallsbasen verletzt (12 Fälle nachgerechnet). |
| (K7) | trägt | – |
| (K8) | trägt mit Präzisierung | gilt in der Paarbasis über einer reinen Basis von B. Wegen d = 1 in jeder Basis ist ρ_x = π′ − 1 in jeder solchen Basis. |
| Brücke: Dots Paarzahl ⇒ π′ ≤ 3 (Prüfstelle 6) | **Lücke** | Dots Schranke „22 Paare bei k = 40“ gilt nur für die Modulprofile. 13.3 ist in Dots Bezeichnung (ℓ, h, k) = (12, 9, 40), ein Nichtmodulprofil, und zwar in jeder Basis. Der Abgleich der Paarbegriffe selbst trägt: β ≥ Zahl der Paare in jeder Basis. |

**Gesamturteil.** P1 trägt. P2 trägt bis auf die Brücke, mit den Präzisierungen der Tabelle. Die Brücke π′ ≤ 3 hat eine Lücke. Damit fehlt dem Plan die Endlichkeit in π′ (Kurzantwort Nr. 4, §6.1, die Pakete P4 und P5).

---

## Teil 1: Urteile

### 1. Satz I

Es sei v ein Punkt von P¹ über einer großen Erweiterung, mit u₀u₁(u₀ + u₁) ≠ 0, und G eine äußere Basis von F³. Ich schreibe M_t = ℓ_v(t) ρ_v(t)ᵀ ∈ F³ ⊗ X.

**Teil g. Trägt (hergeleitet).** Fable rechnet ℓ_v ρ_vᵀ = λ₁z₁ + λ₂z₂ + λ₃z₃ mit λ = (u₀(u₀+u₁), u₁(u₀+u₁), u₀u₁). Das habe ich nachgerechnet: u₀u₁(ℓ₁ρ₂ᵀ + ℓ₂ρ₁ᵀ) = u₀u₁(z₁ + z₂ + z₃), denn z₃ = z₁ + z₂ + ℓ₁ρ₂ᵀ + ℓ₂ρ₁ᵀ. Also ist M_t das Bild von z(t) unter der Auswertung ev_v: V → E ⊗ F, und Spann{M_t} = ev_v(V). Ein Element Σ_i a_i Q y_i von S = JP₁ hat an der Stelle t den Eintrag ⟨M_t, Σ_i e_i ⊗ y_i⟩, bis auf den Faktor 1/ℓ_{v,0}(t) aus der Normierung. Also ist dim S der Zeilenrang der M_t, das heißt dim ev_v(V). Mit dim V = r − 3m folgt g = dim ker ev_v.

**Teil n. Trägt mit Präzisierung (hergeleitet; Prüfstelle 1).** Die Bedingung „ℓ_i(t)·ρ(t)y = ℓ₀(t)·ρ(t)y_i für i = 1, 2 und alle t“ ist gleichwertig zu „φ(ρ_v(t)) ∈ ⟨ℓ_v(t)⟩ für alle t“ mit φ = (y, y₁, y₂): X → F³. Das gilt aber nur, wenn ℓ_{v,0}(t) ≠ 0 für alle t ist. Normierungsfrei ist die Form mit den drei Minoren:

  ℓ_i(t) φ_j(ρ(t)) − ℓ_j(t) φ_i(ρ(t)) = 0 für 0 ≤ i < j ≤ 2.

Jede dieser Gleichungen ist ein lineares Funktional auf M_t. Sie verschwindet für alle t genau dann, wenn sie auf ev_v(V) verschwindet. Ein Wechsel der äußeren Basis ersetzt φ durch Gφ und ändert die Dimension nicht. Die Normierung a₀ = 1 und der äußere Basiswechsel ändern also nichts, **sofern** ℓ_{v,0}(t) ≠ 0 für alle t gilt. Das ist eine nichtleere offene Bedingung an (v, G). Im bewegten Rahmen ist sie Teil der Generizität. Sie sollte aber genannt werden.

Zwei Kleinigkeiten am Rand:
- n ist die Dimension von H = {Qy}, nicht die des Lösungsraums der Tripel. Beides stimmt überein, wenn Q injektiv ist. ker Q = {y : F³ ⊗ y ⊥ ev_v(V)} hängt ebenfalls nur von V ab. Satz I ist also in beiden Lesarten richtig.
- Fables Programm wählt G zufällig über GF(256) und kontrolliert ℓ_{v,0}(t) ≠ 0 nicht.

*Nachgerechnet* (`lauf_a.py`, eigene Arithmetik in GF(2⁸) mit dem Modul 0x11B): An 126 Paaren (v, G) in 42 Basen von vier Spannen stimmen drei Werte überein: n aus den zwei normierten Gleichungen, n aus den drei Minoren und n aus einer Basis von ev_v(V) allein. Bei 11 der 126 Paare war ein ℓ_{v,0}(t) null, ohne Folgen für n. Mit G = Eins hat jedes Paar eine solche Nullstelle, und n bleibt auch dort gleich. Die Präzisierung betrifft also die Herleitung, nicht die bekannten Daten.

**Teil s. Trägt (hergeleitet, nachgerechnet).** W verlangt zusätzlich y_{ij} mit ℓ_j(t)·ρ(t)y_i = ℓ₀(t)·ρ(t)y_{ij}. Auch das sind lineare Funktionale auf M_t. s aus den Tensoren und s aus ev_v(V) allein stimmen an allen 126 Paaren überein. Über F₂ ist ohnehin s = 0 (Lemma F, übernommen). Der Test ist deshalb schwach.

**Teile h\*, v, d + e. Trägt.** Die Teile sind richtig an die übernommenen Identitäten angeschlossen: h\* = ρ_J − 3n + s mit ρ_J = 3m − dim S, v = n − s, x = 5r − 24m = v + g + 2d + 2e + h\*. Die Identitäten selbst habe ich nicht nachgerechnet; das verlangt der Auftrag nicht.

**Teil d. Trägt (hergeleitet, nachgerechnet).** Die Herleitung von dim C = Rang{ℓ_v(t) ⊗ z(t)} habe ich nachvollzogen. Es ist K′ = {(ψ(z(t)))_t : ψ ∈ V*}: Ein Funktional ψ∘Π verschwindet auf τ(E), also ist Σ_t ψ(z(t)) C_t = 0, und beide Räume haben die Dimension r − 3m. Dann ist K′P₁ = {(Σ_i a_i(t) ψ_i(z(t)))_t}. Das ist bis auf die Diagonale 1/ℓ_{v,0} das Bild von F³ ⊗ V* unter der Paarung mit ℓ_v(t) ⊗ z(t). Die Basisabhängigkeit zeigt das Gegenbeispiel (`lauf_a.py`, eigene Basen):

| Spann | Basen | (v, g, h\*, n, s, d + e) | d |
|---|---:|---|---|
| Hopcroft–Kerr, m = 5 | 20 | (1, 0, 2, 1, 0, 1) | 0 |
| 65er, m = 13 | 12 | (3, 0, 4, 3, 0, 3) | 0 (einmal), 2 (elfmal) |
| 69er, m = 13 | 6 | (0, 0, 9, 0, 0, 12) | 1, 5, 5, 7, 8, 8 |
| 79er, m = 16 | 4 | (5, 0, 2, 5, 0, 2) | 0 |

Alle Basen eines Spanns haben dieselben Invarianten (Assert). Fables Werte (in der gegebenen Basis (3,0,0,3,4,3,0) beim 65er, d + e = 12 beim 69er) reproduziere ich unabhängig. Meine Programme benutzen keinen Code aus `fable-beweisarchitektur-m13/`. Die Eingabeverfahren lese ich selbst ein und kontrolliere sie mit allen 36m² Brent-Gleichungen.

**Folgerung (vier Klassen). Trägt mit Präzisierung.** Die Tabelle in Fables §3 ist richtig, und in I₄ hat jede Basis d = 1. Die Kurzantwort sagt: „13.2 und 13.3 sind dieselbe Klasse von Produktspannen, in zwei Basen gelesen.“ Das ist zu stark. Richtig ist nur: Beide Zeilen haben dieselben Invarianten. Nach (H5) hat ein Spann der Klasse I₂ mit θ ≥ 1 keine Basis mit d = 0, ein Spann mit θ = 0 hat eine. Fable zieht diesen Schluss in §5 selbst. Der Satz in der Kurzantwort sollte entsprechend lauten.

### 2. Farbhülle und Paarbasis

**(H1). Trägt.** V ⊆ ∏ D_c, also θ ≥ 0. Ist V = ∏ D_c, so liegt jeder reine Tensor ℓ_c ρ_cᵀ eines Spanners von D_c als Vektor im Kanal c in V. Umgekehrt: Wird V von reinen Vektoren aufgespannt, so ist V = ⊕_c (V ∩ Kanal c), und die Projektion auf c ist V ∩ Kanal c.

**(H2). Trägt (hergeleitet, nachgerechnet).** Ein Y-Produkt der Klasse c′ hat A = Pκᵀ mit κ(v_{c′}) = 0. B wird durch ρ_c = y und ρ_{c″} = 0 eindeutig festgelegt, weil Jv_c und Jv_{c″} eine Basis bilden. Gleiche Pfadvektoren zweier Produkte gibt es nur in dieser Form. Das habe ich nach Fällen hergeleitet (siehe §4): Zwei Ω-Produkte oder zwei Produkte derselben Klasse mit gleichem Pfadvektor sind gleich. `lauf_b.py` rechnet an allen 117 reinen Vektoren der fünf bekannten Spanne nach: Beide Glieder haben den Pfad (P ⊗ y)_c, und ihre Summe ist genau τ_{P⊗y}.

**(H3). Trägt (hergeleitet, nachgerechnet).** dim R̂ = dim V̂ + 3m = r + θ. R̂ wird aufgespannt von R (Rang-eins-Tensoren, enthält τ(E)) und den Paargliedern zu reinen Spannern der D_c. An allen 120 aufgefüllten Spannen in `lauf_b.py` hat Π⁻¹(V̂) Rang-eins-Erzeuger vom Rang genau r + θ.

**(H4). Trägt mit Präzisierung (hergeleitet; Prüfstelle 2).**
- *Erster Teil der Prüfstelle.* Beide Glieder eines Paars liefern für C denselben Vektor bis auf einen Skalar: ℓ_v = κ(v)P, also ℓ_v ⊗ z = κ(v) P ⊗ w. Das trägt.
- *Ω-Ergänzung.* Ein Y-Produkt der Klasse c′ in R hat den Pfad (P ⊗ x)_c + (P ⊗ y)_{c″}. Wegen V = ∏ D_c liegen beide Teile in V. Das Produkt ist die Summe der zwei Paarglieder derselben Klasse c′ (gleiches A, B addiert sich). Also liegt jedes Y-Produkt im Paarspann, und die Ergänzung besteht aus Ω-Stellen. Die Dimension des Paarspanns ist dim V + dim V₀: Das Bild unter Π ist V, und der Kernanteil ist τ(V₀), denn die gekreuzten Tensoren ℓ₁ρ₂ᵀ eines Paarglieds liegen in {0, P ⊗ y}. Es bleiben 3m − dim V₀ Ω-Stellen. Das trägt.
- *Präzisierung.* Der Schritt „also dim C ≤ dim V + (3m − dim V₀)“ braucht, dass die benutzten Paarglieder zu höchstens dim V verschiedenen reinen Vektoren gehören. Das gilt, wenn man die Paare über einer **Basis von V aus reinen Vektoren** bildet (beide Glieder je Basisvektor, dann Auswahl). Bei freier Wahl der Paarprodukte kann man mehr als dim V reine Vektoren benutzen. Das ist möglich, wenn reine Vektoren verschiedener Punkte abhängig sind. Dann gehen ihre C-Vektoren P ⊗ w über dim V hinaus, und der Zählschritt trägt nicht mehr. Ein Beispiel: P ⊗ y, P′ ⊗ y und (P + P′) ⊗ y in einem Kanal. Der dritte C-Vektor enthält P ⊗ (P′ ⊗ y) + P′ ⊗ (P ⊗ y) und liegt nicht im Spann der beiden anderen.
- *Nachgerechnet* (`lauf_b.py`). Mit der Präzisierung gilt an fünf bekannten Spannen: genau dim V + dim V₀ Paarprodukte, genau 3m − dim V₀ Ω-Stellen, (g, d) = (0, 0). Im 65er und im 69er gibt es einen reinen Vektor außerhalb der gewählten Basis mit neuem C-Vektor. Setzt man seine Paarglieder an den Anfang, bleibt d trotzdem 0, weil die Ω-Vektoren den Unterschied auffangen. Die Aussage (H4) ist also nicht verletzt, nur ihr Beweis braucht die genannte Wahl.

**(H5). Trägt mit Präzisierung (hergeleitet).**
- *θ = 0 ⇒ d = 0* folgt aus (H4). Das gilt auch ohne g = 0.
- *Basis mit g = d = 0 ⇒ |Ω| = 6m − r* ist übernommen (Rahmenbrücke). Der Anschluss stimmt für jedes r: Aus C = K′ ⊕ Z, Z ⊆ F^Ω, F^Ω ⊆ C und K′ ∩ F^Ω = 0 folgt F^Ω = Z, also |Ω| = ρ_J = 6m − r + g.
- *Straff ⇒ V = ∏ D_c.* Fable zitiert dafür Satz 1′ der Quelle, und der ist nur für r = 5m − 1 formuliert. Für jedes r folgt der Schluss aber aus Satz 1 mit σ₁ = σ₂ = σ₃ = 0. Aus |Y| = r − |Ω| = dim V + dim V₀ und Σ_c |Y_c| = 3 dim V − Σ_c dim D_c folgt mit Σ_c dim D_c = dim V₀ die Gleichung dim V = dim V₀ = Σ_c dim D_c, also θ = 0. Das ist eine Lücke im Zitat, nicht in der Sache.
- *Nachgerechnet* (`lauf_b.py`, 120 aufgefüllte Spanne, je fünf Basen). In allen Spannen mit g = 0 und θ ≥ 1 ist d ≥ 1 in jeder gezogenen Basis. In einem Spann mit g = 1, θ = 1 kommt d = 0 vor. Die Voraussetzung g = 0 in (H5) wird also gebraucht.

### 3. Kernterme

Fables Aussagen sind für r = 64, m = 13, g = 0, θ ≥ 1 formuliert. (K1) bis (K4), (K7) und (K8) benutzen die Zahlen nur über dim V = 25 und r − 2β = 14 + 2π′. Sie gelten wörtlich für jeden Produktspann mit g = 0. Deshalb kann man sie an aufgefüllten Spannen nachrechnen. `lauf_c.py` tut das an 138 Spannen der Länge 5m + 1 und 5m + 2 (m = 5, 6) mit g = 0 und θ ∈ {1, …, 4}, π′ ∈ {1, 2}, je drei Basen. Dabei laufen die Paare immer über einer reinen Basis von B.

**(K1). Trägt.** Eine Relation b₁ + b₂ + b₃ = 0 gibt den Vektor (b_c/λ_c)_c ∈ B ⊗ F ⊆ V ⊗ F im Kern der Auswertung, denn B ist ein Produkt. Nachgerechnet: dim B^E = β in allen 138 Spannen.

**(K2). Trägt.** Die 2β Paarglieder über einer reinen Basis von B haben das Bild B unter Π. Ihr Kernanteil ist τ(B^E) (gekreuzte Tensoren wie in (H4)), der nach (K1) die Dimension β hat. Also sind sie unabhängig. Nachgerechnet: unabhängig, τ(B^E) liegt im Spann, und es bleiben r − 2β Kernterme.

**(K3). Trägt.** Liegt der Pfad eines Y-Produkts in B, so liegen beide Kanalteile in B_c und damit, weil B ein Produkt in V ist, als einzelne Vektoren in V. Daraus folgt x ∈ W_{P,c}. Es kommt nicht darauf an, ob P ⊗ x „von P allein“ getragen wird. Das Y-Produkt ist dann die Summe zweier Paarglieder. Diese liegen im Spann aller Paarglieder zu B, und der hat dieselbe Dimension 2β wie der Spann der gewählten. Nachgerechnet: Jedes Rang-eins-Element von R vom Typ Y mit Pfad in B liegt im Paarspann.

**(K4). Trägt (hergeleitet; Prüfstelle 3).**
- *Zählung.* Der Spann aus den Paaren und den k₀ inaktiven Termen hat die Dimension 2β + k₀ und das Bild B unter Π. Sein Relationsraum hat also die Dimension β + k₀.
- *Gekreuzte Tensoren.* Für ein Paarglied sind ℓ₁ ∈ {0, P} und ρ₂ ∈ {0, y}. Also liegt ℓ₁ρ₂ᵀ in B^E. Die Paarrelationen haben genau B^E als N-Bild.
- *Schluss.* Jeder inaktive Term t gibt eine Relation e_t + (Paaranteil) mit N ≡ ℓ₁(t)ρ₂(t)ᵀ modulo B^E. N ist injektiv auf den Relationen, denn N ist bijektiv auf E bei dim = 3m (übernommen, (W1)). Also sind die Klassen modulo B^E unabhängig.
- *Nachgerechnet:* in allen 414 Basen.

**(K6). Trägt mit Präzisierung (hergeleitet, nachgerechnet).**
- *„Mindestens 1 + 2π′ aktive Kernterme“* ist (14 + 2π′) − 13 und hängt ganz an (K5). Das sollte dastehen.
- *„𝒴_A modulo dem inaktiven Teil hat höchstens Dimension π′“* trägt: Die Abbildung 𝒴_A → V/B hat den inaktiven Teil als Kern.
- *Präzisierung.* Daraus folgt nicht, dass in jeder Paarbasis höchstens π′ aktive Terme dieselbe linke Matrix haben. Zwei aktive Terme A ⊗ B₁, A ⊗ B₂ mit z(A, B₁) ≡ z(A, B₂) modulo B sind in einer Basis erlaubt. Richtig ist: In einer Basis mit möglichst vielen inaktiven Kerntermen gilt die Schranke. Sonst ersetzt man einen der beiden durch das inaktive Ω-Produkt A ⊗ (B₁ + B₂). Dieses Produkt ist vom Typ Ω, denn wäre A vom Typ Y, so läge es nach (K3) im Paarspann, gegen die Unabhängigkeit. So wächst k₀. In einer solchen Basis gilt dann „mindestens drei linke Matrizen“: (1 + 2π′)/π′ > 2. Für π′ = 1 macht Fable genau diesen Schritt in (A3). In (K6) fehlt er.
- *Nachgerechnet* (`lauf_c.py`): In Basen mit möglichst vielen inaktiven Termen ist die Schranke stets erfüllt. In zufällig ergänzten Paarbasen ist sie in 12 von 276 Basen verletzt.

**(K7). Trägt.** D_c = B_c + pr_c(W_def), also Σ_c dim D_c ≤ β + 3π′ und θ ≤ 2π′. Nachgerechnet in allen 138 Spannen.

**(K8). Trägt mit Präzisierung (hergeleitet, nachgerechnet).** In der Paarbasis über einer reinen Basis von B sind die β C-Vektoren der Paare (κP ⊗ w_i) linear unabhängig, weil die w_i in V unabhängig sind. Die Zählung β + 14 + 2π′ − ρ_x = 39 + d stimmt also mit ρ_x ≥ 0. Zwei Präzisierungen:
- Die Formel gilt in einer Paarbasis über einer reinen Basis von B, nicht in jeder Basis. Bei freier Paarwahl siehe (H4).
- d = 1 gilt in jeder Basis: Klasse I₂ hat d + e = 1, und (H5) schließt d = 0 bei θ ≥ 1 aus. Also ist ρ_x = π′ − 1 in **jeder** solchen Basis. ρ_x ist keine Größe, die man durch die Basiswahl auf null bringen kann (siehe Teil 2, Punkt 2).

*Nachgerechnet:* d ≤ π′ in allen 414 Basen. In den aufgefüllten Spannen war stets d = π′, also ρ_x = 0.

### 4. Die Brücke von Dots Paarzahl zu β (Prüfstelle 6)

**Der Abgleich der Paarbegriffe trägt (hergeleitet).** Es sei eine Rang-eins-Basis von R gegeben und darin p disjunkte Paare verschiedener Produkte mit gleichem Pfadvektor. Dots Paare sind solche: Seine Basiswechsel innerhalb gleicher linker Originalformen geben wieder eine Rang-eins-Basis von R, und die Summe zweier Paarglieder ist ein τ_N. Dann gilt β ≥ p:

1. *Gestalt.* Zwei verschiedene Produkte mit gleichem Pfad sind Y-Produkte verschiedener Klassen mit reinem Pfad (P ⊗ y)_c. Zwei Ω-Produkte mit gleichem Pfad stimmen überein: Bei ρ_c ≠ 0 für alle c sind die ℓ_c und ρ_c gleich. Bei ρ_c = 0 legen die zwei anderen Farben A und B fest. Ein Ω- und ein Y-Produkt können nicht gleich sein: Das Y-Produkt hat in zwei Kanälen denselben Punkt, das Ω-Produkt zwei verschiedene. Zwei Y-Produkte derselben Klasse mit gleichem Pfad sind gleich. Bei verschiedenen Klassen c′, c″ verschwindet der Pfad in beiden Kanälen c′ und c″, ist also rein im dritten.
2. *Unabhängigkeit.* Es seien w_i die p reinen Pfade, N_i ∈ E die zugehörigen reinen Tensoren und q = dim Spann{w_i}. Die 2p Produkte sind unabhängig. Ihr Spann hat das Π-Bild der Dimension q und einen Kernanteil der Dimension 2p − q. Dessen N-Bild liegt in Spann{N_i}, denn die gekreuzten Tensoren der Glieder liegen in {0, N_i}. Also ist 2p − q ≤ dim Spann{N_i} ≤ q, das heißt q ≥ p. Die w_i sind unabhängig und liegen in B, also β ≥ p.

**Die Zahl 22 gilt nicht für 13.3. Lücke (hergeleitet aus übernommenen Eingängen).** Dots Profile tragen die Namen (ℓ, h, n, k) mit ℓ = rk L, h = 13 − n und k = dim K″. Der Abgleich mit Fables Rahmenprofil geht so:
- `Fam3.finrank_J30_add_rank_L` (`lean/YangBounds/Fam3J30.lean`) gibt dim J³₀ + ℓ = 2m. Im Rahmen ist dim J³₀ = ρ_J = 3m − dim S = 6m − r + g. Also ist ℓ = r − 4m − g = 12 − g.
- k = dim C = 3m + g + d = 39 + g + d. Dots untere Schranke 51 − ℓ ist also 39 + g, und **k = 51 − ℓ (Modulgleichheit) gilt genau bei d = 0**.
- Dots n ist dim f₀(N) = dim H (`opus-gegenlesung-fanokette.md`, Punkt 1, übernommen), also Fables n.

| Zeile | (g, d, n) | Dots (ℓ, h, k) | bei Dot |
|---|---|---|---|
| 13.1 | (0, 0, 3) | (12, 10, 39) | Paarzwang k = 39 |
| 13.2 | (0, 0, 4) | (12, 9, 39) | Paarzwang k = 39 |
| **13.3** | **(0, 1, 4)** | **(12, 9, 40)** | **§2: Nichtmodulprofil** |
| 13.5 | (1, 0, 4) | (11, 9, 40) | §1: Modulprofil, mindestens 22 Paare |
| 13.7 | (1, 1, 5) | (11, 8, 41) | §2: Nichtmodulprofil |

Dot schreibt in `chatgpt-3213-ausnahmegerade-hankel.md` §1 ausdrücklich: „(ℓ,h,k) = (10,8,41), (11,8,40), (11,9,40) erfüllen noch k = 51 − ℓ. Also ist M = K″ ein Modul.“ Nur für diese drei leitet er „22 Paare bei k = 40, 19 bei k = 41“ her. Die Gegenlesung bestätigt das ebenso eingeschränkt („In den drei Modulprofilen“, `opus-gegenlesung-fanokette.md` Punkt 4). Für (12, 9, 40) gibt Dot in §2 nur einen Fall mit Ausnahmegerade an, aber keine Paarzahl. „Bei dim K″ = 40 hat ein binärer 64er mindestens 22 Paare“ ist also für 13.3 nicht belegt.

Durch Basiswahl lässt sich das nicht reparieren. Nach Satz I und (H5) hat ein Spann der Klasse I₂ mit θ ≥ 1 in **jeder** Basis d = 1, liegt also in jeder Basis im Nichtmodulprofil (12, 9, 40). Bis eine Paarzahl für dieses Profil vorliegt, gilt nur π′ = 25 − β ≥ 1. Eine obere Schranke für π′ habe ich nicht. Betroffen sind auch Fables Kurzantwort Nr. 4 („1 ≤ π′ ≤ 3“), die Endlichkeit der Tests in P4 und P5 und die Zeile „π′ ≤ 3“ in §9 (dort nicht Gegenstand).

---

## Teil 2: Was sich ergibt (vermutet)

1. **Eine Paarzahl für (12, 9, 40) aus Dots Fallunterscheidung (vermutet).** Dot §2 teilt das Nichtmodulprofil in drei Fälle:
   - (a) λ₁, λ₂ unabhängig: K″ ist doch ein Modul, aber ohne Gleichheit.
   - (b) Beide λ sind null: M₀ + Ke_t ist ein Modul.
   - (c) Rang eins: genau eine Ausnahmegerade.

   In (a) und (b) könnte Dots Kette aus §1 (K2, K3, ε = 2w − y) wieder 192 − 3k − y ≥ 22 Paare geben, wenn K2 und K3 nur den Modul und nicht die Gleichheit k = 51 − ℓ brauchen. Das ist an den Lean-Signaturen nachzusehen; `Fam3.k2` verlangt laut Gegenlesung `IsAModule (Kpp)`. Im Fall (c) liegen außerhalb des Ausnahmeblocks die Faserschritte vor. Mit Dots Schranken für die Zahl der Terme auf der Ausnahmegeraden (38, 25, 12 je Grad) sollte sich eine schwächere Paarzahl ergeben, also ein größeres, aber endliches π′. Vermutlich entspricht der Ausnahmeblock dem eindimensionalen A = S ∩ L₀ (dim A = d = 1) und in Fables Sprache dem aktiven Teil V/B. Ich habe das nicht ausgeführt.

2. **P5 und die Brücke sind dieselbe Frage (vermutet).** Wegen d = 1 in jeder Basis ist ρ_x = π′ − 1 in jeder Paarbasis (Teil 1, (K8)). „Erst versuchen: ρ_x = 0“ in P5 ist also kein Zwischenschritt, sondern gleichwertig zu π′ = 1, also β = 24. Die Abhängigkeiten unter den ℓ_v ⊗ z lassen sich nicht wegwählen. Beide Pakete verlangen eine untere Schranke für β, die Zahl der unabhängigen reinen Vektoren in V. Ich schlage vor, sie zu einem Paket „β ≥ 25 − j“ zusammenzulegen. Ein möglicher Hebel ist die Zählidentität r = 6m − |Ω| + σ/2 in einer Paarbasis. Sie gibt |Ω| = 14 + σ/2 ≤ 14 + 2π′, also σ ≤ 4π′. Eine untere Schranke für σ in π′, etwa aus σ₃ über die Y-Stellen der aktiven Kanäle, würde π′ beschränken.

3. **Invarianten statt Basen für die Tests (vermutet).** Zwei basisfreie Größen würden die Pakete P1, P3 und P4 robuster machen:
   - κ₀ = dim Spann(Paare ∪ inaktive Rang-eins-Elemente) − 2β ist eine Invariante von V. Sie ist das k₀ jeder Basis mit möglichst vielen inaktiven Termen (Austauschargument, Teil 1 (K6)). (K5) ist dann „κ₀ ≤ 13“. Die aktiven Terme einer solchen Basis haben genau 14 + 2π′ − κ₀ Elemente, höchstens π′ je linker Matrix. Der endliche Test in P4 sollte so formuliert sein und nicht mit „einer Basis“.
   - Für einen Lean-Baustein zu Satz I (P1) eignet sich die normierungsfreie Form von H: φ(ρ_v(t)) ∈ ⟨ℓ_v(t)⟩ über die drei Minoren, als Bedingung an ev_v(V). Sie braucht weder a₀ = 1 noch die offene Bedingung ℓ_{v,0}(t) ≠ 0.

---

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Programme** (`opus-gegenlesung-produktspann/`, Python 3, Standardbibliothek, eigener Code ohne Übernahme aus `fable-beweisarchitektur-m13/`; Aufruf `run.sh`, unter einer Minute):
- `eigen.py`: GF(2)-Echelon, Farben, Pfade, Produkte, τ_N, Laden mit voller Brent-Kontrolle, die 63 Räume 𝒴_A, Zufallsbasen, Rahmenränge über GF(2⁸) (Modul 0x11B) in drei Fassungen für n (normiert, Minoren, nur ev_v(V)).
- `paare.py`: W_{P,c}, reine Basis von B, die zwei Paarglieder, aufgefüllte Spanne.
- `lauf_a.py`: Satz I an vier Verfahren, 42 Basen, 126 Rahmenpunkten.
- `lauf_b.py`: (H2), (H3), (H4) mit und ohne reine Basis, (H5) an 120 aufgefüllten Spannen.
- `lauf_c.py`: (K1) bis (K4), (K6) bis (K8) an 138 aufgefüllten Spannen mit g = 0, θ ≥ 1, je drei Basen.
- Ausgaben: `lauf_a.txt`, `lauf_b.txt`, `lauf_c.txt`.

**Rechenblöcke.** Vier: `lauf_a.py` (9 s), `lauf_b.py` (27 s), `lauf_c.py` (14 s) und ein Gesamtlauf über `run.sh` (48 s). Dazu fünf Kurzaufrufe unter einer Sekunde: Ladekontrolle, ein Fehlstart von `lauf_a.py`, eine Fehlersuche in der Reduktion modulo V, ein Test danach, die Suche nach dem Lesestand.

**Gelesen.** `CLAUDE.md` (eingeblendet), der Auftrag, `PROTOKOLL.md` §§5 und 11.1 und die Gliederung. Fable ganz. `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0. `erkundung/a10-a12/fable-beweisarchitektur.md` §§1 bis 3 und 7. `chatgpt-3213-ausnahmegerade-hankel.md` ganz. `erkundung/moonshots/chatgpt-3213-binaer-14er-fanokern.md` §§1 bis 3. `opus-gegenlesung-fanokette.md` Kurztabelle, Punkte 1, 2 und 4. `versuche/V-M13-beweisarchitektur.md`. Die Signatur von `Fam3.finrank_J30_add_rank_L`. Die Programme `kern.py`, `spann.py`, `lauf5.py` und `lauf6.py` Fables habe ich gelesen, um Fables Konventionen zu verstehen, aber nicht ausgeführt oder übernommen. In zwei weiteren Berichten Dots habe ich nur nach „Paar“ gesucht.

**Nicht gelesen.** `STATUS.md` und `LOG.md`. Ein früher Befehl hat ihren Anfang und ihr Ende ausgegeben. Die Ausgabe ging in eine Datei, die ich nicht geöffnet habe. Ebenso `pruefvermerke/` und `archiv/`.

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet. Die Urteile anderer Leser kenne ich nur aus `opus-gegenlesung-fanokette.md` (Dots Kette, nicht Fables Bericht). Zu Fables Bericht habe ich kein anderes Urteil gesehen.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.

**Gescheiterte Ansätze.** Keine. Der Versuch, die Präzisierung in (H4) durch ein Gegenbeispiel mit d > 0 zu belegen, ergab an 65er und 69er weiter d = 0. Das steht in Teil 1 als Befund, nicht als Versuch.
