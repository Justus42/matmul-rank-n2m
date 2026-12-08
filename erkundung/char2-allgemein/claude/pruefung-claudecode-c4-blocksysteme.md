Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claudecode-c4-blocksysteme.md` (Pull Request 712)

Bericht von Claude Code (Opus 5.5), Auftrag `auftrag-claudecode-c4-blocksysteme.md`. Gelesen auf dem Zweig `claude/beautiful-albattani-vgd8b4`: §1.3, §1.4, Anhang, dazu die Zusammenfassung im Chat.

## Nachrechnung

**hergeleitet (Prosa)** — Das Skript (SHA-256 `6fac32df35cf1a1e…`, wie im Bericht) lief unverändert mit `python3 -I -B`, nur Standardbibliothek, in 51 s. Die Ausgabe stimmt mit der Rohausgabe überein bis auf fünf Zeilen mit Laufzeiten.

## Ergebnis

**übernommen (Quelle)** —
1. **Gegenbeispiel:** Ein Blocksystem über GF(4) mit sieben Zweier- und drei Einerblöcken erfüllt alle eindeutig ablesbaren Bedingungen an die Blockzerlegung und hat dim C₄ = 6. Doppelt gerechnet, über die Koeffizienten und über die Werte über GF(16).
2. **Was ihm fehlt:** Es lässt sich nicht zu zehn Ω-Geraden ergänzen (kubischer Rang 8 statt 10). Es ist starr.
3. **Befund zur Fassung (§1.3):** Mit den vollen Geradendaten gilt dim C₄ ≤ 6 von selbst. Dann ist „zulässig ⇒ dim C₄ ≥ 7“ gleichbedeutend mit dem vollen Ausschluss.
4. **Ablesung:** Vier Punkte blieben offen (§1.4), darunter, ob zwei Klassen dasselbe Dreieck haben dürfen; benutzt wurde die stärkere Fassung.

## Einordnung

**hergeleitet (Prosa)** — Die geometrische Fassung aus `opus-gegenlesung-a9-typ3.md` §5 trägt nicht. Mit den reinen Blockbedingungen ist sie falsch, mit den vollen Geradendaten ist sie nichts anderes als das Ziel selbst. Ein brauchbarer Satz müsste dazwischen liegen; das Gegenbeispiel zeigt, dass die Ergänzbarkeit zu zehn Ω-Geraden (kubische Unisolvenz) der Hebel ist, nicht C₄.

**offen** — Ob die Route über C₄ als Versuch abgelegt wird, entscheidet Justus. Das Profil 10 × (1,3) + 1 × (1,4) bleibt offen.
