# Auftrag: Der Fall dim(V₀·P₁) = dim V₀ + 3

Fortsetzung zu `erkundung/astra-erweiterung-5/openrouter/antwort.md` (dein Beweis, im Folgenden „Kegelschnitt-Beweis“) und der Wegprüfung `erkundung/astra-erweiterung-5/openrouter/wegpruefung-sol.md`. Hilfssätze und Bezeichnungen: `lean/prosa/s12_328_bauplan.md`, `ergebnisse/schranke-familie-3.md` Abschnitt 3; die Lage des ersten Auftrags: `erkundung/astra-erweiterung-5/auftrag.md`.

## Stand (ungeprüfte Prosa, bitte selbst nachprüfen, soweit du es benutzt)

Der Kegelschnitt-Beweis lässt sich nach einer weiteren Analyse so verallgemeinern: Für ein Verfahren für ⟨3,2,m⟩ beliebiger Länge r mit (SC), (SN2), (FE), s := dim V₀ ≥ 1, N₁ := V₀·P₁ = V₀ + a₁V₀ + a₂V₀ und dim N₁ = s + 2 gilt s ≤ 3ε, sobald u₁(D_N), u₂(D_N) in einem Raum der Dimension ≤ ε liegen. Dabei wird Z₁ := Θ(δ(N₁³)) benutzt (dim Z₁ = 3·dim N₁ − s = 2s + 6, weil {h ∈ N₁ : a₁h, a₂h ∈ N₁} = V₀), und dim D_N = s + 2 wird nicht gebraucht. Für rk L = q (also K′ = J·P₁) ist ε ≤ δ + 2d mit δ := dim K″ − 3m und d := dim K″ − dim K′ − dim J³₀.

Damit bleiben für große k in allen Restklassen nur vier Restfälle offen, alle bei Länge r = ⌈(24m+2)/5⌉, alle mit d = 1, und alle nur im Teilfall Δ := dim N₁ − (s + 2) ≥ 1. Angegeben ist (rk L, rk H, dim D_N, dim V₀):

- m = 5k, r = 24k + 1, q = 4k + 1, dim K′ = 9k + 1: (4k+1, 2k+2, 3k−2, 3k−5), δ = 1. Hier Δ ≤ 1.
- m = 5k + 1, r = 24k + 6, q = 4k + 2, dim K′ = 9k + 3:
  - (4k+1, 2k+2, 3k−1, 3k−4), δ = 2 (rk L = q − 1). Hier Δ ≤ 1.
  - (4k+2, 2k+3, 3k−2, 3k−5), δ = 1. Hier Δ ≤ 1.
  - (4k+2, 2k+3, 3k−2, 3k−6), δ = 1. Hier Δ ≤ 2.

Wo die Übertragung bei Δ = 1 nach dieser Analyse hakt: (i) Für einen Unterraum V′ ⊆ V₀ gibt (T15) nur dim(V′·P₁) ≥ dim V′ + 2; damit folgt für den Einschränkungsrang von N₁ nur ≤ d′ + Δ statt ≤ d′, und weder Rang eins je aktiver Faser noch Rang t auf t Fasern folgen wie bisher. (ii) Statt der 2×2-Determinante zweier Relationen bräuchte man eine Kurve dritten Grades; eine 3×3-Determinante kann identisch verschwinden. (iii) Für eine Kubik Q liegt Q(a)·V₀ nicht mehr in J, die zweifache π-Formel reicht nicht.

## Die Frage

(a) Beweise für Δ = 1 (und wenn möglich Δ = 2) eine Schranke s ≤ C(ε, Δ) mit einer von k unabhängigen Konstanten, unter den Voraussetzungen oben (plus, wenn nötig, den Dimensionen der vier Restfälle, (FB), unendlichem oder algebraisch abgeschlossenem Körper). Naheliegende Ansätze, keiner davon geprüft: die Struktur von Räumen mit dim(V·P₁) = dim V + 3 (Punkte auf einer ebenen Kubik oder auf Kegelschnitt plus Zusatz; V₀ enthält einen großen Unterraum mit Zuwachs genau 2); Übergang zu V₁ := {v ∈ V₀ : a₁v, a₂v ∈ V₀}, falls dieser groß ist; Zählung über dim Z₁ = 3·dim N₁ − s = 2s + 6 + 3Δ gegen den Rang auf guten Fasern.

(b) Oder gib eine abstrakte Konfiguration an, die alle benutzten Voraussetzungen erfüllt, Δ = 1 hat und s beliebig groß bei festem ε zulässt, und sage, welche Eigenschaft eines echten Verfahrens sie verletzt.

(c) Wenn weder (a) noch (b) gelingt: der genaue fehlende Satz, so eng wie möglich.

Bestätige oder widerlege außerdem in einem Absatz die oben behauptete Verallgemeinerung für Δ = 0 mit N₁ statt D_N.

## Regeln

- Jede Aussage mit [bewiesen], [Skizze] oder [Vermutung]. Bei [bewiesen] stehen alle Teilschritte da.
- Gegenprobe: Für die bekannten Verfahren der Länge 5m (dort V₀ = 0) darf nichts Widersprüchliches folgen.
- Ein klares „geht nicht, weil …“ ist mehr wert als ein lückenhafter Beweis.
- Antworte auf Deutsch, Formeln als einfacher Text. Höchstens etwa 2500 Wörter.
