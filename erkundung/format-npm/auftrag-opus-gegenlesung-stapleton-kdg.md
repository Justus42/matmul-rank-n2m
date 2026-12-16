Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung (KD) und (K-DG), Stapleton + 2 und + 3, ⟨4,4,5⟩ ≥ 44

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/format-npm/antigravity-stapleton-potential.md` (Antigravity, Neon) behauptet, nur in Prosa:

1. **(KD)**, elementar: Stapleton + 2, also R(⟨n,p,m⟩) ≥ (n+p)m + n, gilt für p ≥ ⌊(n−1)/2⌋ + 2 und alle m ≥ n ≥ 5.
2. **(K-DG)**, über den linearen Kneser-Satz (Mirandola–Zémor, Thm. 3.3): Stapleton + 2 gilt für alle p ≥ 4, n ≥ 5 ab m ≥ m₀(n,p) und für p = 3 ab n ≥ 7, jeweils über jedem Körper.
3. Insbesondere gilt **R(⟨4,4,5⟩) ≥ 44** über jedem Körper (zusammen mit `chatgpt-stapleton-plus-eins.md` §7.3).
4. **Stapleton + 3** gilt in einer Teilfamilie nahe p = n, etwa R(⟨6,6,m⟩) ≥ 12m + 7 für m ≥ 8.

Der Bericht stützt sich auf `chatgpt-stapleton-plus-zwei.md` (DG, Q-out), auf deine Gegenlesung `opus-gegenlesung-stapleton-plus-zwei.md` und auf `chatgpt-stapleton-plus-eins.md`.

## Prüfe

1. **(KD):** jeden Schritt, besonders die Verschiebung der p-Schranke um eins gegenüber der Teilfamilie.
2. **(K-DG):** die Kopplung der Stabilisator-Blockzerlegung mit der Segre-Inzidenz; die Ungleichung σ_w ≥ d − l/a; die Formel für m₀(n,p); den Wortlaut des Kneser-Satzes gegen seine Anwendung.
3. **⟨4,4,5⟩ ≥ 44:** die Herleitung. Gleiche die Zahl außerdem mit der besten bekannten Untergrenze für ⟨4,4,5⟩ ab: Was steht im Lille-Katalog, bei Peng–Wu oder in anderer Literatur? Wäre 44 neu, gleich oder schwächer? Nenne nur Quellen, die du wirklich einsehen kannst.
4. **Stapleton + 3:** die Teilfamilie und ein Beispiel durchgerechnet.
5. **Gegenmodell in `versuche/V-NPM-kneser-rest-gross-j.md`:** Zeigt es wirklich, dass die Grenze l ≥ ad für diese Werkzeugfamilie nicht zu überwinden ist?

## Form

Datei `erkundung/format-npm/opus-gegenlesung-stapleton-kdg.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Darin ein Gesamturteil und je Prüfpunkt ein Urteil mit der ersten Lücke, falls nötig mit Reparatur. Rechnen ist erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
