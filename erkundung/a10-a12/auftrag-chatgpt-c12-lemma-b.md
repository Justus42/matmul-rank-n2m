Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): C₁₂ über F₂, die Fälle „H nicht binär“ nach Lemma B

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als **eine .md-Datei** (Bericht), Programme als Anhang oder im Bericht.

## Lage

Opus hat für C₁₂ über F₂ einen gemeinsamen Hebel gefunden (`erkundung/a10-a12/opus-moonshot-c12.md`, ungegengelesen). Für die drei Reste mit u = 2 und dim 𝒟 = 5 (dort Nr. 3, 4, 6: (12,23); (11,21) ohne linearen Annullator; (11,20) ohne Annullator von U) gilt sein **Lemma B** (§3.1): G_T = c(T)·V₀ für alle binären T ∈ 𝒟₂, mit einer primitiven binären Vektorform V₀ vom Grad e ∈ {0, 1} und c vom Rang r. Der Kern K_uw = {h ∈ H : u(h) = w(h) = 0} ist über F₂ definiert, dim K_uw = 5 − r.

- **r = 1** (H binär) fällt in allen drei Resten (§3.3).
- **Offen** sind r = 2 und r = 3, also „H nicht über F₂ definiert“ (§3.4, §3.5):
  - **e = 1:** r = 2, dim K_uw = 3; lokal hat jede Stelle mit V₀,t ≠ 0 eine der vier Formen aus §3.2 (c).
  - **e = 0:** r ∈ {2, 3}; die Stellen mit ε_t = 1 haben ihre linke Gerade durch einen festen binären Punkt d, alle drei Geraden durch d kommen vor, und jedes Element von U wird von einem Produkt zweier Geradenformen durch d annulliert. Opus kennt kein Verbot solcher quadratischer Annullatoren für U ⊆ S.

Deine früheren Berichte `chatgpt-c12-f2-e11-hebel.md` (§§2–5) und die Reste bei Helium (`antigravity-c12-reste.md`) sind die Grundlage. Lemma B ist nicht gegengelesen; prüfe es mit, soweit du es benutzt.

## Frage

Lassen sich die Fälle r = 2 und r = 3 in den drei Resten ausschließen? Zum Beispiel über ein Verbot quadratischer Annullatoren für U ⊆ S (Fall e = 0) oder einen endlichen Test über die vier lokalen Formen (Fall e = 1).

**Abbruchregel:** höchstens zwei Ansätze. Gibt keiner einen Widerspruch, schreibe auf, was jeder erzwingt und wo er hängt, und höre auf. Auch ein einzelner geschlossener Fall (etwa nur e = 1) ist ein Ergebnis.

## Lieferung

Ein Bericht `chatgpt-c12-lemma-b.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Rechnungen mit Programm und Ausgabe, so dass man sie nachlaufen lassen kann. Keine Statuswörter außer „vermutet“.
