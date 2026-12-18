Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Lean-Schätzung für Astras Konstruktion und den Grenzwert n + p

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/astra-konstruktion/opus-lean-schaetzung-konstruktion.md`, und öffne einen Pull Request an `main`. Der Titel nennt Gegenstand, keine Zahlen und keine Urteile. Keine Subagenten. Ändere nichts unter `lean/`.

**Ziel.** Eine belastbare Schätzung, was eine Formalisierung kostet und wie die Aussage in Lean aussehen soll:
(K) R(⟨n,p,N_d⟩) ≤ n·N_d + p·N_{d+1} über jedem unendlichen Körper, N_d = dim P_d in np Variablen;
(G) lim R(⟨n,p,m⟩)/m = n + p über jedem unendlichen Körper für min(n,p) ≥ 2, max(n,p) ≥ 4 sowie für (3,3). Die Untergrenzen kommen aus den Lean-Sätzen von B-044 auf Zweig `stufe17`.

**Lies:**
- `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §§1–2, `erkundung/moonshots/astra-konstruktion/begleitchat-pruefung.md`, `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-astra-konstruktion.md` (Anhang A zeigt die Zerlegung explizit);
- `lean/MatMulRank/Definitions.lean` und eine vorhandene obere Konstruktion als Stilvorlage, etwa `lean/YangBounds/Upper4x2x5.lean` auf `stufe17`;
- auf `stufe17`: `lean/palomarPlusOne/OVERVIEW.md`, `lean/palomarPlusOne/formalization.yaml`, `lean/comparatorPlusOne.json` (welche Endsätze B-044 genau hat, mit welchen Körper- und Größenvoraussetzungen).

**Fragen:**
1. **Aussagen.** Entwirf die Lean-Signaturen für (K) und (G), ohne Beweis. Wie wird „lim“ am besten formuliert (z. B. Tendsto oder ε-Form)? Reichen die B-044-Endsätze samt Symmetrien der drei Dimensionen für alle Paare in (G)? Existieren Symmetrie- und Subadditivitätslemmata (Spaltenblöcke) schon im Repo? Was fehlt?
2. **Mathlib-Bestand.** Was gibt es für homogene Polynome (Grad-d-Teil, Monombasis, finrank = Binomialkoeffizient), formale Ableitungen (`MvPolynomial.pderiv`, Produktregel), das Verschwinden von Polynomen über unendlichen Körpern (`MvPolynomial.funext`) und für Punktmengen, deren Auswertungen den Dualraum aufspannen? Nenne Lemmanamen, wo du sie im Quelltext findest; sonst „nicht gefunden“. Ein Mathlib-Bau ist nicht verlangt.
3. **Weg.** Schlage den kürzesten Beweisweg vor. Prüfe insbesondere, ob man Binomialformeln und Interpolation umgehen kann, etwa durch eine abstrakte Rangschranke für die Multiplikation P_1 × P_e → P_{e+1} oder durch Rang ≤ dim über Dualbasis aus Auswertungen.
4. **Schätzung.** Zeilen je Baustein (Spanne) und kritischer Pfad, verglichen mit vorhandenen Dateien ähnlicher Art. Getrennt: (K) allein, (G) zusätzlich, optional die Körperschwelle q ≥ d + 1 über F_q.

**Abbruch.** Wenn die vier Fragen beantwortet sind, oder nach einer Arbeitszeit, die einer Rechenblock-Grenze von 30 Minuten pro Teilschritt entspricht. Unklares als „offen“ ausweisen.

**Form.** Markdown auf Deutsch, Belegarten hergeleitet / übernommen (Quelle) / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
