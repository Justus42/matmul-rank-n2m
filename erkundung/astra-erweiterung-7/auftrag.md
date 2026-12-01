# Auftrag: Zwei offene Fragen zur linearen Schranke für dim V₀

Fortsetzung zu `erkundung/astra-erweiterung-6/openrouter/antwort.md` (deine kubische Schranke) und `erkundung/astra-erweiterung-6/openrouter/hebel-sol.md` (Gegenbeispiel zur linearen Schranke und exakte Dimensionsgleichungen). Bezeichnungen und Hilfssätze: `lean/prosa/s12_328_bauplan.md`, `ergebnisse/schranke-familie-3.md` Abschnitt 3; der Kegelschnitt-Beweis: `erkundung/astra-erweiterung-5/openrouter/antwort.md`.

## Lage

Für ein Verfahren der Länge r für ⟨3,2,m⟩ mit (SC), (SN2), (FE): s := dim V₀, N := V₀·P₁, t := dim N − s, ε := Dimension eines Raums E mit u₁(D_N), u₂(D_N) ⊆ E, x := 5r − 24m. Nach `hebel-sol.md` gilt mit v := dim D_N − s, g := codim von J·P₁ in K′, d := dim K″ − dim K′ − dim J³₀ und zwei Schlupfgrößen e ≥ 0, h_* ≥ 0 exakt

x = v + g + 2d + 2e + h_*,   s = (3m − 8x)/5 + 2g + 3d + 3e + h_*,

und ε ≤ 3(g + d). Eine Schranke s ≤ C·(t + ε) für die relevanten Verfahren gäbe x ≥ c·m, also R(⟨3,2,m⟩) ≥ (24/5 + c′)·m. Das Gegenbeispiel in `hebel-sol.md` zeigt, dass diese Schranke aus den bisher benutzten Eigenschaften nicht folgt; es lebt aber in Charakteristik 2 und in Zerlegungen, deren Länge r viel größer ist als m.

## Frage 1: Charakteristik ungleich 2

Im Gegenbeispiel ist u_i = 0 nur wegen Charakteristik 2. Gilt über Körpern der Charakteristik ≠ 2 (oder wenigstens Charakteristik 0) eine Schranke s ≤ C·(t + ε)? Beweise sie, oder gib ein Gegenbeispiel in Charakteristik 0 mit s von größerer Ordnung als t + ε, oder nenne den genau fehlenden Satz. Ein Ergebnis nur für Charakteristik ≠ 2 wäre schon wertvoll.

## Frage 2: Verfahren nahe an Yangs Länge

Für r < 5m ist x < m, und alle Größen v, g, d, e, h_* sind durch x beschränkt, während s ≥ (3m − 8x)/5 groß ist. Das Gegenbeispiel ist davon weit entfernt. Welche zusätzliche Eigenschaft kurzer Verfahren erzwingt eine lineare Schranke, oder irgendeine Schranke, die x ≥ c·m liefert?

Von einem Chat hergeleitet, bitte prüfen, bevor du es benutzt: Mit e_D := dim D = 2·dim K′ − |Y| ist |Ω| = r − |Y| = 6m − r + e_D, dim J³₀ = 6m − r + g = 2s + 3v + h_*, also |Ω| = 2s + 3v + h_* − g + e_D; weiter s ≤ 2·e_D nach (K3) und e_D ≤ 2δ + 2η nach (B) mit δ = g + d. Der Raum Θ(δ(N³)) ⊆ K^Ω hat Dimension 2s + 3t. Bei kleinem x und kleinem e_D füllt er K^Ω also fast aus: V₀ der Dimension s lebt auf etwa 2s Stellen. Im Gegenbeispiel ist die Zahl der Stellen dagegen riesig gegenüber s.

Gesucht ist eines von dreien:
(a) ein Beweis einer Schranke für s, die zusammen mit den Gleichungen oben x ≥ c·m erzwingt, unter Zusatzannahmen, die für r < 5m von selbst gelten (etwa an |Ω|, e_D, h_*, oder an die Zahl der aktiven Fasern);
(b) eine abstrakte Konfiguration mit r = (24/5 + c)·m für kleines c > 0, die alle bisher bekannten Bedingungen erfüllt (Yangs Ungleichungen, (K1) bis (K3), (A), (B), (D1) bis (D4), Kegelschnitt- und kubische Schranke), und die Angabe, welche Eigenschaft eines echten Verfahrens sie verletzt; das zeigt, wo die Grenze der Methode liegt;
(c) der genaue fehlende Satz.

## Nebenfrage

Lässt sich die kubische Schranke auf eine quadratische s ≤ C·(t² + ε·t) verbessern? Das gäbe Yang plus eine Größe der Ordnung Wurzel aus m statt dritter Wurzel. Nur bearbeiten, wenn es wenig kostet.

## Regeln

- Jede Aussage mit [bewiesen], [Skizze] oder [Vermutung]. Bei [bewiesen] stehen alle Teilschritte da.
- Gegenprobe: Für die bekannten Verfahren der Länge 5m (dort V₀ = 0, x = m) darf nichts Widersprüchliches folgen.
- Ein klares „geht nicht, weil …“ ist mehr wert als ein lückenhafter Beweis.
- Antworte auf Deutsch, Formeln als einfacher Text. Höchstens etwa 2800 Wörter.
