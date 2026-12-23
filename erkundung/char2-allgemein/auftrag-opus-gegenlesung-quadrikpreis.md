Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung von Dots allgemeinem H-Quadrikpreis (Satz Q)

**Erst verteilen, wenn `opus-gegenlesung-fable-randtyp` zurück ist.** Der Bericht baut auf Fables Rahmen (P1–P5) auf.

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md` (Dot) mit Prüfer im Ordner daneben. Lies auch deine eigene Gegenlesung `erkundung/moonshots/claude/opus-gegenlesung-fable-randtyp.md`. Behauptet ist über F₂:
- **Satz Q:** 7·dim K₂(H) ≤ 91D + 17u − 72ρ_H, für jede Breite, dazu die Form dim K₂(H) ≤ 3ρ_H + 24(g + d + q − ρ_H);
- daraus 619·R ≥ 3027·m (mit Fables Satz 1) und, ohne Fables Satz 1, 781·R ≥ 3819·m.

Die linearen Zertifikate hat der Begleitchat unabhängig nachgerechnet; sie stimmen (`begleitchat-lauf-quadrikpreis.txt`). Zu prüfen ist die Herleitung.

## Prüfpunkte

1. **§2:** der Paarraum 𝔻, die Kette (D), die rohen Fehler E, E′ mit (2), die Schranken χ ≤ 2(D − u) und (3), der Normalenraum W mit dim W = t.
2. **§2.3, §3.1:** die Wahl der dritten Richtung ℓ ohne neue Normalisierung, die Zerlegung (4) und die Injektivität T ↦ N·z_T nach der Basisänderung.
3. **§3.2–3.3:** die Preise (Q1), (Q1′) und (Q2), besonders die Dimension 6u des Grundraums modulo q₀U, die Identität (7) und der Preis 2t + η₀ für das Monom zz.
4. **§4–5:** dass Q und QP aus Q1, Q1′ und Q2 folgen und die Zeilen I1–I4 so gelten. Hängt 3819/781 wirklich nur an Satz Q und den Rahmeneingängen?

Den Prüfer laufen lassen.

**Abbruchregel:** höchstens sechs Rechenblöcke, je höchstens 30 Minuten. Trägt ein Schritt nicht, benenne die Lücke genau.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-quadrikpreis.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte.

Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-quadrikpreis`.
