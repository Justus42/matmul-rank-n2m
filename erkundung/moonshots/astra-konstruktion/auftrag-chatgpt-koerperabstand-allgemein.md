Außerhalb der Stufen, kein Status.

# Auftrag an ChatGPT (Dot): Körperabstand für allgemeines n

**Repo:** github.com/Justus42/matmul-rank-n2m, main (nur lesen). Ergebnis als Markdown-Bericht (.md-Datei) auf Deutsch, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen.

**Lies:** `erkundung/n2n/chatgpt-koerperabstand-52m-f2.md` (dein Bericht: R_{F₂}(⟨5,2,m⟩) ≥ ⌈441m/62⌉), `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §6, `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-astra-konstruktion.md` §4, `erkundung/n2n/chatgpt-produktvariante.md` (Spektralschranke n + 2 + (n−3)/((n−1)(q²+q))).

**Ein Ziel.** Übertrage die Buchung auf ρ auf allgemeines n: eine untere Steigung n + 2 + c_n(q) über F_q mit möglichst großem c_n(q) für jedes n ≥ 5, und, falls möglich, für n = 4. Über unendlichen Körpern ist die Steigung genau n + 2 (Astras Konstruktion). Jede positive Konstante ist also ein Körperabstand.

**Teilfragen.**
1. Welche Ungleichung zwischen rk H, rk L und ρ gilt für allgemeines n (Yang Lemma 13 mit korrigiertem Sternraum)? Welcher Zuschlag folgt, und wo fällt rk L nicht mehr heraus?
2. Gilt der Abstand bei n = 4?
3. Trägt er über R(n,p,m) ≥ R(n,p−1,m) + m auf alle p ≥ 2? Das Argument steht in `erkundung/moonshots/astra-konstruktion/chatgpt-literaturwache-konstruktion.md` §4.2.

**Abbruch.** Sobald für allgemeines n ein Zuschlag hergeleitet oder ein klar benanntes Hindernis gefunden ist. Kein Lean, keine Repo-Änderung.
