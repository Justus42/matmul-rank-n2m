Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): A₁₀ bei L = 17, gemischte Lagen im Dreipunktzweig (I₁)

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Rahmen:** A₁₀, ⟨3,2,10⟩, Länge 49, Charakteristik 2, L = 17, j = 1, u_Ω = 8, D_op = Fk, echter Nichtinzidenzfall.

**Teilfall T1** (wie in `erkundung/char2-allgemein/opus-a10-dreipunkt-q4.md` §2):
- voller Dreipunktträger auf E ≠ L₀;
- jede nichtinzidente Stelle ist klein, mit eindimensionalem projiziertem Schnittblock;
- τ ≠ 0.

**Ausgangslage, ungeprüft:** Opus hat in §7 gezeigt, dass T1 unmöglich ist, wenn alle elf Stellen nichtinzident sind und auf verschiedenen Rohgeraden liegen (Satz 1, über Eigenmarken). Opus bricht bei dieser Implikation ab:

> I₁: Im Teilfall T1 ist jede der elf Stellen nichtinzident.

**Frage:** Lässt sich I₁ beweisen, oder gemischte Lagen aus nichtinzidenten Teilfallstellen und inzidenten Stellen direkt ausschließen? Benutze die globalen Bedingungen, die Opus' lokales Gegenmodell (§8, Rechnung C) verletzt:
- die volle Y-Zerlegung mit Σ d_P = 19 und den Blockoperatoren für alle elf Stellen;
- Q13 an jedem Block;
- die Θ-Basis aus elf Klassen (Kubikrang 10).

Zu lesen: `opus-a10-dreipunkt-q4.md` (§§2–8 und 10), dazu nach Bedarf die dort genannten Eingänge. Lemma D und das Eigenmarken-Lemma dürfen benutzt werden.

**Abbruchregel:** Lässt sich I₁ nicht ableiten, hörst du auf. Benenne den ersten nicht ableitbaren Schritt. Gib ein kleines Gegenmodell an, das zusätzlich Q13 und das Budget von 19 Blockdimensionen erfüllt, oder sage, warum du keines findest. Bearbeite nicht die Träger mit 4 oder 5 Punkten und nicht A₁₁.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht). Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt. Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
