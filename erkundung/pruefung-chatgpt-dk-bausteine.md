Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zu den DK-Bausteinen im ganzen LP

Gegenstand: `chatgpt-dk-bausteine.md` (ChatGPT, Auftrag `auftrag-chatgpt-dk-bausteine-ungerade.md`, Lesestand `main` bei `46ce862`, SHA-256 der Datei beginnt mit `d472a83c2faec51a`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Urteil von ChatGPT: **kein Steigungsgewinn.** Mit den neuen Variablen α = dim(H ∩ F^Ω), β = dim(ψ(H) ∩ U) und allen neuen Zeilen bleiben die Optima bei 606/125 (`odd`) und 1347/278 (`all`, `two`). Strukturell neu sind:
- **Vorzeichen:** DK4 benutzt in Charakteristik 2, dass π + b₀ = π − b₀. Bei 2 ≠ 0 gilt stattdessen α + β ≤ ℓ₀ + B, wegen Γψ(h) = 2e₀ ⊗ ξ.
- **Neue charakteristikfreie Budgets:**
  - 2α ≤ u + ℓ₀;
  - α ≤ d_Ω + q;
  - α + t ≤ n + ℓ₀;
  - zwei Paarraumzeilen.
- **DK5 schärfer:** Mit getrennten Definitionsräumen gilt β + 3t ≤ B + v + R + 3ν, charakteristikfrei. Das ist schärfer als DK5 und DK5′.
- **Fünf Bilder bei 2 ≠ 0:** Zusammen mit den Quadratbildern ψ(a_i²h) und dem Ω-Kernbild gilt α + β + 5t ≤ B + ℓ₀ + 3v + 3R + 5ν. Diese Zeile schneidet die alte ungerade Ecke ab und erzwingt auf dem ganzen alten optimalen Gesicht R = α = β = 0. Das Gesicht bleibt aber nicht leer, Punkt `po`.
- **Ecken:** Zwei überlebende Punkte `pa` und `po` mit allen Schlupfwerten dokumentieren den Abbruch.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- **Skript aus Anhang A** in Claude Science neu ausgeführt: Die Ausgabe ist identisch mit Anhang B, alle rationalen Prüfungen laufen durch.
- **Überholt für Charakteristik 2:** Der Bericht rechnet mit DK-a bis DK-d. Die inzwischen vorliegende Zeile RET-v (`char2-allgemein/chatgpt-diagonalkern-2.md`) hebt `all` auf 63/13. Die neuen Bausteine wurden nicht zusammen mit RET-v gerechnet. Ob sie dann etwas bewirken, ist offen.

**hergeleitet (Prosa)** — Einordnung:
- **Kein Gewinn,** aber das ungerade Gleichheitsgesicht ist jetzt eng beschrieben: R = α = β = 0, t = 12m/125, B = 5t, s = n, ε = σ = 30m/125.
- **Nächste Frage** im Ungeraden ist laut Bericht eine sechste unabhängige Bildfamilie. Ohne konkreten Mechanismus lohnt das keine weitere Runde.
- **Der Vorzeichenbefund zu DK4** betrifft nur die Übertragung auf 2 ≠ 0. DK selbst arbeitet in Charakteristik 2 und ist davon nicht berührt.

**offen** — Nicht im Einzelnen nachgelesen:
- die Fünfbilder-Unabhängigkeit (§3.2);
- die Paarraumzeilen (10) bis (13);
- die Vorzeichenrechnung (4).
