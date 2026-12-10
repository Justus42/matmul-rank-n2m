Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Landkarte der Tripel mit r ≤ 5

Ergebnis als neue Datei `chatgpt-a9-landkarte-r5.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-vn6.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Bei A₉ (Charakteristik 2, ρ = 3) bleiben nach RS zwanzig Tripel mit r ≤ 6. (6,3,1) ist ausgeschlossen (KK, ES, DB, alle gegengelesen), (6,4,0) bis auf VN6. Die übrigen Tripel haben r ≤ 5, also einen mindestens zweidimensionalen äußeren Quotienten (h = 7 − r ≥ 2). Für r ≤ 3 fehlt der Konsistenzsatz RS7. Die Werkzeuge der letzten Tage:
- Büschelfilter KK1 (bis drei aktive Defekte),
- Restriktions- und Zieltest KK2/DB4,
- gemeinsame Auswertung über E (KK3, ES1, DB5) oder ohne E bei einem Doppelpunkt (VN4),
- u-Kernsperre ES2,
- Achsenwahl DB6,
- Transfer auf jede Gerade VN1–VN3.

## Ein Ziel

**Ordne die Tripel mit r ≤ 5 danach, welche dieser Werkzeuge sich übertragen und wo genau sie brechen, und schlage den kleinsten sinnvollen Einstieg vor.** Keine neuen Beweise, nur Landkarte und Begründung.

1. **Werkzeugtabelle.** Für jede Gruppe aus der RS-Tabelle (nach e und r-Bereich): Welche Werkzeuge gelten wörtlich, welche brauchen eine Verallgemeinerung (etwa KK1 für vier und mehr aktive Defekte, gemeinsame Auswertung bei h ≥ 2), welche fallen weg?
2. **Einstieg.** Welches Tripel oder welcher einheitliche Satz für eine ganze Gruppe ist der kleinste nächste Schritt? Formuliere den fehlenden Satz genau, so dass er ein einzelner Auftrag werden kann.

**Abbruchregel:** Liefere die Tabelle auch dann, wenn Teilfrage 2 keinen klaren Einstieg ergibt; nenne dann die zwei besten Kandidaten mit ihren fehlenden Sätzen. Keine Herleitungen über eine halbe Seite je Punkt, keine Rechnung, keine Profilarbeit.

**Leitlinie:** Markiere bei jedem Werkzeug, ob es an die A₉-Zahlen gebunden ist (Charakteristik 2, u_Ω = 7, dim V = 17, zehn kubisch unisolvente Normalen), und welche gemeinsame Bedingung es benutzt.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-kopplung-k.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-einer-signaturen.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-k3-drei-blaetter.md` (§2)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-vier-null.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-vn6.md` (§2)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“, „gelöst“ und „beweisen“ nicht verwenden.
- Am Anfang die Werkzeugtabelle: Gruppe, Werkzeug, gilt / braucht Verallgemeinerung / fällt weg, Grund.
- Höchstens etwa 3 Seiten.
