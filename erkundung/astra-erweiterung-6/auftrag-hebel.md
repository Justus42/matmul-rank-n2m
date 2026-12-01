# Auftrag: Lineare Schranke für dim V₀ und die Steigung über 24/5

Bezeichnungen und Hilfssätze wie in `lean/prosa/s12_328_bauplan.md` und `ergebnisse/schranke-familie-3.md` Abschnitt 3. Vorarbeiten (Prosa, je von einem zweiten Modell Schritt für Schritt gegengelesen, nicht in Lean): `erkundung/astra-erweiterung-5/openrouter/antwort.md` (Kegelschnitt-Beweis) und `erkundung/astra-erweiterung-6/openrouter/antwort.md` (allgemeine Schranke) mit `wegpruefung-sol.md`.

## Lage

Sei ein Verfahren der Länge r für ⟨3,2,m⟩ über einem unendlichen Körper gegeben, mit (SC), (SN2), (FE). Setze s := dim V₀, N := V₀·P₁ = V₀ + a₁V₀ + a₂V₀, t := dim N − s (für s ≥ 1 ist t ≥ 2 nach (T15)), und sei E ein Raum mit u₁(D_N), u₂(D_N) ⊆ E und dim E ≤ ε, wobei u_i(h) = π(a_i h) − a_i π(h) + c_i h.

Bekannt:
1. Für t = 2 und s ≥ 4: s ≤ 3ε (Kegelschnitt-Beweis). Für s = 1 gibt es eine Ausnahme.
2. Allgemein: s ≤ (5t + ε)·B + t²(t − 1) mit B = t(t+1)/2. Diese Schranke ist kubisch in t.
3. ε ≤ δ + 2d + 2g mit δ := dim K″ − 3m, d := dim K″ − dim K′ − dim J³₀, g := codim von J·P₁ in K′.
4. Aus Yangs Ungleichungen (I1) bis (I5), mit x := 5r − 24m (Yangs Satz sagt x ≥ 2), von einem Chat nachgerechnet, bitte prüfen:
   - 39m − 8r ≤ s, das heißt s ≥ (3m − 8x)/5;
   - dim D_N − s ≤ x, also t ≤ x;
   - q − rk L ≤ x − 2 und d ≤ (x − 2)/2, also δ, d, g und damit ε von der Größenordnung x.

Folge: Eine Schranke s ≤ Φ(t, ε) erzwingt (3m − 8x)/5 ≤ Φ(O(x), O(x)). Mit der kubischen Schranke aus 2 gibt das nur x ≥ c·m^(1/3). **Eine lineare Schranke s ≤ C·(t + ε) gäbe x ≥ c·m, also eine untere Schranke R(⟨3,2,m⟩) ≥ (24/5 + c′)·m mit c′ > 0.** Das wäre die erste Verbesserung der Steigung.

## Die Frage

(a) Beweise s ≤ C·(t + ε) mit einer absoluten Konstanten C, für alle t ≥ 2, oder wenigstens eine Schranke von kleinerer Ordnung als t³ (etwa C·t·(t + ε) oder C·t² + C·ε). Woher die Kubik im bisherigen Beweis kommt: dim(W·P_{t−1}) ≤ t·B; die Forderung P_t·h ⊆ V₀ kostet 2t·B; die Fehlerterme liegen in E·P_{t−1} (ε·B); singuläre Punkte t²(t−1). Mögliche Ansätze, keiner geprüft: nur die einfache Produktregel entlang geeigneter Linearformen statt einer Iteration bis Grad t; die Zählung des Kegelschnitt-Beweises verallgemeinern (dim Θ(δ(N³)) = 2s + 3t gegen den Rang auf „guten“ Fasern plus Ausnahmen); die Struktur von Räumen mit kleinem Zuwachs dim(V·P₁) − dim V = t ausnutzen (Hilbert-Funktion von Punkten auf einer Kurve vom Grad t).

(b) Oder zeige, dass es in dieser Abstraktion nicht geht: eine Konfiguration (Vektoren a_i, b_i, Räume J, V₀, eine lineare Abbildung π mit den benutzten Eigenschaften), in der s von der Ordnung t² oder t³ ist bei kleinem ε, und sage, welche Eigenschaft eines echten Verfahrens sie verletzt.

(c) Wenn weder (a) noch (b) gelingt: der beste Exponent, den du beweisen kannst, und der genaue fehlende Satz für die lineare Schranke.

(d) Prüfe die vier Aussagen unter „Bekannt, 4.“ und nenne die schärfsten Konstanten. Welche Steigung ergäbe sich aus einer linearen Schranke mit Konstante C?

## Regeln

- Jede Aussage mit [bewiesen], [Skizze] oder [Vermutung]. Bei [bewiesen] stehen alle Teilschritte da.
- Gegenprobe: Für die bekannten Verfahren der Länge 5m (dort V₀ = 0, x = m) darf nichts Widersprüchliches folgen.
- Ein klares „geht nicht, weil …“ ist mehr wert als ein lückenhafter Beweis.
- Antworte auf Deutsch, Formeln als einfacher Text. Höchstens etwa 2500 Wörter.
