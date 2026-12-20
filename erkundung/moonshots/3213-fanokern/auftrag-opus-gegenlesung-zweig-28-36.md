Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung der Kette im Zweig 28/36

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 14, 15). Auftragsnummer `opus-gegenlesung-zweig-28-36`.

## Gegenstand

Zwei Berichte von Neon (Antigravity) zum festen Fano-Zweig 28/36 eines hypothetischen binären 64ers für ⟨3,2,13⟩:
- `erkundung/moonshots/3213-fanokern/antigravity-ungesaettigte-profile.md`: Satz 1 (§2.1, d_j ≥ 5 + 2k_j) und Satz 1B (§2.3, Starrheit bei Schlupf 0). Nur diese beiden; Ansatz 2 (§3) ist nicht Gegenstand.
- `erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k5.md`: Satz 1C (§2.1) und Satz 2, dazu die Anwendung auf die Profile ID 5, 9, 12, 19, 23.

Behauptet wird zusammen: Alle 24 Profile mit K = 5 aus `zweig-28-36-pruefer/profile.csv` sind leer, dazu nach Satz 1 acht der 24 Profile mit K ≤ 4 (Satz 1 allein leert 27 der 48). Eingänge, die Neon übernimmt (`chatgpt-3213-zweig-28-36.md` §1, `chatgpt-3213-ausgabequotient.md`, `chatgpt-3213-rand25-normalzeilen.md`), sind nicht Gegenstand; prüfe aber, ob Neon sie richtig wiedergibt und nur benutzt, was dort steht.

Programme: `antigravity-ungesaettigte-profile/verify_28_36.py` und `antigravity-zweig-28-36-k5/verify_k5.py`. Sie rechnen Profilarithmetik und kleine Modelle nach, nicht die Herleitungen.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe jeden der vier Sätze Schritt für Schritt: trägt, trägt mit Präzisierung, oder Lücke (mit genauer Stelle und, wenn möglich, einem Gegenbeispiel). Besonders:
1. Satz 1, Schritt 2: die Surjektivität π_H(Z′_j) = G_j aus G = H ⊗ U und der Direktheit von G₁ ⊕ G₂ ⊕ G₃.
2. Satz 1, Schritt 4: die Abbildung Φ und die Abschätzung, die |I_j| herausfallen lässt.
3. Satz 1B: ob aus der Gleichheit in Satz 1 wirklich jede der Zerlegungen (Punkte 1–6) folgt, insbesondere N_Z = N₀ ⊕ N₁ ⊕ N₂.
4. Satz 1C: Surjektivität von b auf N₀ ⊕ N₁ ⊕ N₂ und der Schluss u_z = 0.
5. Satz 2 und die Rechnung 4 + 2k ≤ 5 + k in der Anwendung.
6. Ob die Profilarithmetik (welche ID von welchem Satz geleert wird) zu `profile.csv` passt. Rechne sie selbst nach.

Benenne, wo F₂ gebraucht wird, und ob das zu Neons Angaben passt.

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen (etwa für die 16 Profile mit K ≤ 4). Keine ausgeführten Beweise.

## Lieferung

Ein Bericht `erkundung/moonshots/3213-fanokern/opus-gegenlesung-zweig-28-36.md`, eventuelle Kontrollprogramme in `erkundung/moonshots/3213-fanokern/opus-gegenlesung-zweig-28-36/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
