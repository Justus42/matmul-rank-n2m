Außerhalb der Stufen, ungeprüft, kein Status.

# V-F133: Wege zu einem einheitlichen Schluss für den Rest von 13.3 (π′ = 4, θ = 2)

- **Ziel (übernommen aus dem Auftrag `erkundung/moonshots/3213-fanokern/auftrag-fable-13-3-rest.md`):** ein Schluss, der viele der 71 Zeilen bei π′ = 4, θ = 2 auf einmal trifft, besonders bei kleinem κ₀. Was trägt, steht in `erkundung/moonshots/3213-fanokern/fable-13-3-rest.md`. Hier stehen die Wege, die nicht tragen. Bezeichnungen wie dort.

## 1. Das transponierte Verfahren

- **Idee (hergeleitet):** Der Pfad (p ⊗ x, q ⊗ y, (p + q) ⊗ (x + y)) ist symmetrisch in links und rechts. Man liest dasselbe Verfahren als eines für ⟨13,2,3⟩ und zählt die Stellen mit rechtem Rang eins. Die Zählidentität r ≥ 2nm − |Ω| + θ gilt auch dort und gibt höchstens 48 solche Stellen, also höchstens sechs neben den 42 Paargliedern, und je Nullfarbe höchstens zwei.
- **Woran es scheiterte (hergeleitet):** Die Schranke ist von selbst erfüllt. Zwei Produkte mit rechtem Rang eins, gleicher rechter Nullfarbe und gleichem Label unterscheiden sich um Paarglieder. Über die 42 Paarglieder hinaus gibt es je Nullfarbe also ohnehin nur die zwei Dimensionen des Labelraums.
- **Was man daraus lernt:** Wegen f₁ = 1 trägt jede rechte Gerade höchstens einen Pfad. Die rechte Seite hat deshalb keine Punktstruktur, aus der sich zählen ließe. Brauchbar ist nur das Einsetzen links (Bericht §6.1).

## 2. Schlüsselzählung über Labels und Punkte allein

- **Idee (hergeleitet):** Ein aktives Ω braucht in jeder Farbe mit Label t ≠ 0 einen Vertreter von t an seinem Punkt. Ohne fremde Vertreter gibt es keinen einzigen Schlüssel. Man zählt, wie viele Schlüssel eine gegebene Zahl fremder Vertreter höchstens trägt, und beschränkt diese Zahl über das Einsetzen links: Die Schranke dim V_L ≤ 12, summiert über die sieben Geraden, lässt höchstens etwa acht fremde Vertreter zu.
- **Woran es scheiterte (hergeleitet):** Schon drei fremde Vertreter desselben Labels in drei Farben an drei Punkten tragen neun Schlüssel. Gebraucht werden acht. Die Zählung sieht die rechten Vektoren nicht.
- **Was man daraus lernt:** Eine Schranke für die Zahl aktiver Ω muss die rechten Räume benutzen. Das tut der Gradsatz der starren Farben (Bericht §3), aber nur dort, wo eine Farbe β = 5 hat.

## 3. Reinheit des Quotienten nach einem Paarvektor

- **Idee (hergeleitet, Fortsetzung von `V-M13-beweisarchitektur.md` Nr. 4):** Der Quotient nach einem reinen rechten Vektor y ist ein optimales 60er-Verfahren für m = 12 mit θ̄ = 3 − F(y). Wäre jedes optimale Verfahren rein, so läge jeder der 21 reinen rechten Vektoren in zwei weiteren Hüllenräumen mit unabhängigen Labels.
- **Woran es scheiterte (hergeleitet):** Die Reinheit optimaler Verfahren ist unbelegt. Die Rahmenzahlen widersprechen ihr nicht: Für optimale Verfahren ist n = g + d + e, und der Quotient hat n̄ = 3, was zu d̄ + ē = 3 passt. Eine Induktion über m scheitert daran, dass optimale Verfahren f₁ ≤ 2 haben und der Quotient nach einer Geraden mit f = 1 nicht optimal ist.
- **Was man daraus lernt:** Der Weg bleibt an eine Klassifikation optimaler Verfahren gebunden.

## 4. Die Vertauschung in der symmetrischen Projektion

- **Idee (hergeleitet):** Unter einer binären, farbweise ausgerichteten Abbildung φ: X → A wird das Verfahren eines für ⟨3,2,3⟩ mit lauter symmetrischen Produkten. Der projizierte Spann ist unter der Vertauschung s stabil. Aus der Kohomologie von s sollte eine Zählung der Ω folgen, etwa über das Bild im Frobenius-Dreh W^{(2)}.
- **Woran es scheiterte (hergeleitet):** Die lange exakte Folge ist für jede Wahl der Daten erfüllt. Der einzige Inhalt ist, dass (1 + s) des Spanns alle alternierenden Matrizen enthält. Das ist die Alternierungsbedingung im Bericht §6.3. τ(N) liegt für symmetrisches N im Kern des Frobenius-Drehs, eine Schranke für die Zahl der Ω entsteht nicht.
- **Was man daraus lernt:** Die Bedingung beschränkt die Y-Seite (höchstens ein toter Punkt je Abbildung), nicht die aktiven Ω.

## 5. Mindestgröße von Relationen in der Farbhülle

- **Idee (hergeleitet):** In der Farbhülle sind alle 16 Ω inaktiv, und es gibt mindestens 4 − ν̂ Relationen unter ihnen (Bericht §6.2). Im straffen Fall hat jede Relation mindestens neun Stellen. Mit derselben Mindestgröße wären vier unabhängige Relationen unter 16 Ω unmöglich, und drei verlangten, dass alle sieben Relationen genau neun Stellen haben.
- **Woran es scheiterte (hergeleitet):** Der Beweis der Mindestgröße benutzt, dass die Klassen modulo V₀ unabhängig sind (jede Relation trifft sechs Geraden). In der Hülle sind 16 Klassen in einem Raum der Dimension 12 bis 14 abhängig. Außerdem ist Lemma S in der Hülle um zwei schwächer.
- **Was man daraus lernt:** Die Relationen der Hülle sind Ausgaben, die ohne Y-Produkt entstehen. Für eine Mindestgröße bräuchte man eine Aufzählung mit Labels; ich habe sie nicht begonnen.

## 6. Die Projektion auf ⟨2,2,13⟩ als Zählung

- **Idee (hergeleitet):** Projiziert man einen Punkt P weg, so entsteht ein Verfahren für ⟨2,2,13⟩ der Länge 51 − dim V_P. Hopcroft–Kerr gibt dim V_P ≤ 5, und die Zählidentität gibt mindestens 3 + Σ_c dim Ŵ_{P,c} − 2 rk_P Basis-Ω auf den vier Geraden, die P meiden.
- **Woran es scheiterte (hergeleitet):** Summiert über die sieben Punkte verlangt das 64 ≥ 46 plus Zuschläge. Es bleibt Luft von etwa 18. Eine Strukturaussage über fast optimale Verfahren für ⟨2,2,n⟩ mit ungeradem n habe ich nicht; dort gibt es wegen der Rundung in ⌈7n/2⌉ Spielraum.
- **Was man daraus lernt:** Die Schranken sind an den bekannten Verfahren scharf (nachgerechnet, `lauf1.py`), aber punktweise. Sie gehören in ein Register mit Punktzahlen, nicht in eine Summe.

## 7. Die Farbquotienten-Ungleichung jenseits der starren Farben

- **Idee (hergeleitet):** Satz U gilt für jede Farbe a. Für eine straffe Achterfarbe mit t = 0 sind die reinen Punkträume direkt, und man rechnet blockweise mit den inaktiven Ω.
- **Woran es scheiterte (hergeleitet):** Die aktiven Ω mit Label in der Farbe a verteilen sich auf mehrere reine Blöcke. Der Defekt Δ_a ist dann durch die Zahl aktiver Ω beschränkt, und heraus kommt κ₀ ≤ 2ŵ_c + β_b − 8. Das ist eine obere Schranke für κ₀ und schwächer als κ₀ ≤ 8.
- **Was man daraus lernt:** Satz U schneidet nur, wo Δ_a klein ist. Für die Klassen (5,5,11) mit w = 10, 11 und für die Gleichheitsfälle bei (5,8,8) und (5,6,10) habe ich von Hand keinen Widerspruch gefunden; dort bleibt eine endliche Aufzählung (Bericht §7, S1 und S2).

## 8. Vollsuche

- **Idee:** Die Brent-Gleichungen mit festen linken Faktoren sind bilinear in rechten Faktoren und Ausgaben; je Signaturklasse ein SAT-Problem.
- **Woran es scheiterte:** Nicht begonnen. Schon die Zahl der linken Konfigurationen je Klasse ist groß, und ein einzelnes System hat rund 4 000 Unbekannte. In zehn Rechenblöcken von je 30 Minuten ist das nicht zu leeren.
- **Was man daraus lernt:** Eine Aufzählung lohnt erst in einer Normalform, die die Rahmen festlegt. Die Slot-Normalform (Bericht §4.3) ist ein Kandidat.

- **Runde und Datum:** fable-13-3-rest, 22.12.2026.
