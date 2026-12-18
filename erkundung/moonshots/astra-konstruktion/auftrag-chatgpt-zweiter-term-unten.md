Außerhalb der Stufen, kein Status.

# Auftrag an ChatGPT (Dot), Moonshot: wächst R(⟨n,p,m⟩) − (n+p)m?

**Repo:** github.com/Justus42/matmul-rank-n2m, main (nur lesen). Ergebnis als Markdown-Bericht (.md-Datei) auf Deutsch, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen.

**Lage.** Über unendlichen Körpern gilt R(⟨n,p,m⟩) ≤ (n+p)m + O(m^{1−1/(np−1)}) (Astra, `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §§1–2). Von unten wissen wir (n+p)m + n − 1 (B-044; Weg in `erkundung/story/opus-gesamtdarstellung-plus-zwei.md`), mit dem Weg „plus zwei“ (n+p)m + n. Der Moonshot M1 (`erkundung/moonshots/chatgpt-m1-plus-drei.md`) fand bei + 1 keinen linearen Preis mehr. In Charakteristik ℓ > 0 ist der Grenzrang höchstens (n+p)m + O(1) (`erkundung/moonshots/astra-konstruktion/chatgpt-literaturwache-konstruktion.md` §3.2). Ein Beweis für Wachstum muss dort also den Rang selbst treffen, nicht den Grenzrang.

**Ein Ziel.** Zeige für ein festes Paar, am liebsten (4,2) oder (3,3), dass R(⟨n,p,m⟩) − (n+p)m mit m unbeschränkt wächst, etwa wie log m oder wie eine Potenz von m. Erlaubt sind ein beliebiger Körper oder nur unendliche Körper. Alternativ: benenne ein klares Hindernis, etwa eine Familie mit (n+p)m + O(1), oder zeige, warum unsere Werkzeuge (Profile, Restlisten, Schnitte) bei konstantem Zuschlag stehen bleiben müssen.

**Abbruch.** Nach einem Ergebnis oder einem klar benannten Hindernis; höchstens zwei Ansätze ausarbeiten, den Rest als offen notieren. Kein Lean, keine Repo-Änderung.
