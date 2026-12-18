Außerhalb der Stufen, kein Status.

# Auftrag an ChatGPT (Dot): Körperabstand bei ⟨3,3,m⟩ und ⟨2,3,m⟩

**Repo:** github.com/Justus42/matmul-rank-n2m, main (nur lesen). Ergebnis als Markdown-Bericht (.md-Datei) auf Deutsch, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen.

**Lage.** Über unendlichen Körpern ist lim R(⟨n,p,m⟩)/m = n + p für max(n,p) ≥ 4, min(n,p) ≥ 2 (Astra plus Yang plus Substitution) und für (3,3) (mit B-044, 6m + 2). Über F_q liegt die Steigung für max(n,p) ≥ 4 echt darüber (`chatgpt-koerperabstand-allgemein.md`, gegengelesen in `opus-gegenlesung-koerperabstand.md`). Für (3,3) fehlt ein solcher Abstand, ebenso für (2,3). Für (2,2) gibt es keinen, die Steigung ist dort nach Shitov körperunabhängig 7/2.

**Ein Ziel.** Zeige R_{F_q}(⟨3,3,m⟩) ≥ (6 + c(q))m − O(1) mit c(q) > 0. Damit wäre die Trennung für alle Paare mit Grenzwert n + p vollständig. Wenn das nicht geht: Benenne das Hindernis genau. Fehlt der Normalisierungsschritt, weil Yangs Ungleichung für n = 3 nicht greift? Fehlt die Rückkehrrechnung? Oder liegt es an der Untergrenze 6m aus B-044?

**Lies:** `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-allgemein.md` (dein Vierer-Zweig), `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-koerperabstand.md`, `erkundung/story/opus-gesamtdarstellung-plus-zwei.md` (Weg zu 6m + 2 bei ⟨3,3,m⟩), dazu nach Bedarf die dort genannten Berichte zu ⟨3,3,m⟩.

**Nebenfrage (nur wenn schnell).** Gibt es für ⟨2,3,m⟩ über F₂ einen Hinweis, ob die Steigung vom Körper abhängt? Gegenwärtig gilt 165/34 ≤ L ≤ 79/16 über jedem Körper und L ≤ 54/11 bei |K| ≥ 3.

**Abbruch.** Nach einem Abstand für (3,3) oder einem klar benannten Hindernis; höchstens zwei Ansätze. Kein Lean, keine Repo-Änderung.
