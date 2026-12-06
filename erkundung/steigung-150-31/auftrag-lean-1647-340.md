Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 18, linearer Schnitt (N1) und Steigung 1647/340

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. Neuer Ordner `erkundung/steigung-150-31/lean/paket-18/`.

## Stand

**übernommen (Quelle)** — Paket 17 enthält `lower_bound_slope_402_83`: 402·m ≤ 83·R_K(⟨3,2,m⟩) über jedem Körper. ChatGPT hat in Prosa einen neuen linearen Schnitt hergeleitet (`quadratisch/chatgpt-ecke-deltaA-vier.md` §5):

- (N0): 2s + B + R + 2a″_S ≤ 3D_S + u_S + 3ν
- (N1): 2s + B + 3R ≤ 3g + 4u_S + 3d_Ω + 3q + 3ν

Mit der Kette von Paket 17 folgt daraus 1647m ≤ 340r, über das ganzzahlige Zertifikat (23) in §5.5. Antigravity hat das gegengelesen (`quadratisch/antigravity-gegenlesung-ecke.md`): alle Kontrollpunkte tragen.

## Ziele, in dieser Reihenfolge

1. **Bestandsaufnahme.** Welche Größen gibt es schon in Lean (Pakete 13 bis 17), welche fehlen?
   - Gemeint sind U, U_S, u, u_S, d_Ω, q, ℓ₀, 𝒟, 𝒟_S, D_S, δ, 𝓜, a″_S.
   - Welche der Zeilen aus §1 der Prosa liegen schon als Sätze vor: d_Ω ≤ d, q ≤ g + d, u + ν ≤ g + d_Ω + q, u_S ≤ u, u_S ≤ d + q?
   - Was fehlt, ist eigene Arbeit; definiere es nach §1 und §5.1 der Prosa.
2. **(N1) im bewegten Rahmen**, nach §5.1 bis §5.3:
   - der Paarraum 𝒟_S und seine Dimensionskappe (8);
   - die gemischte Koszul-Identität (10), (14);
   - die Hebekosten (13);
   - der Lift (17), (18);
   - die Dimensionsrechnung (19).

   Für (13) genügt als zweite Richtung eine Koordinatenrichtung, die von der guten Richtung unabhängig ist. Die dritte Bedingung von `GoodDirection` liefert dann die Y-Rangschranke auf H; siehe die Lesenotiz `quadratisch/pruefung-antigravity-gegenlesung-ecke.md`. Ein Koordinatenwechsel ist nicht nötig.
3. **Steigung im bewegten Rahmen:** die gewichtete Form (N2), 15m + 28v + 131e + 53h* + 13R ≤ 68x, über das Zertifikat (23). Daraus 1647m ≤ 340r.
4. **Satz über jedem Körper** mit der Rangbrücke von Paket 17: 1647·m ≤ 340·R_K(⟨3,2,m⟩). Challenge- und Solution-Datei nach dem Muster von Paket 17, Aussagen-Abgleich mit `cmp`, Probe über `ZMod 2` und `ZMod 3`.

Gelingt ein Ziel nicht, liefere die erreichten Sätze und beschreibe genau, wo es hängt. Trägt ein Prosa-Schritt nicht, ist das ein Befund und wird berichtet, nicht umgangen.

## Lies

- `CLAUDE.md`, `versuche/`
- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` §0, §1, §4, §5
- `erkundung/steigung-150-31/quadratisch/antigravity-gegenlesung-ecke.md` §2, §3, Anhang C
- `erkundung/steigung-150-31/lean/paket-17/` (alles) und `paket-14/bericht-14.md` (Kopierliste, Build)
- Bei Bedarf die Lean-Dateien der Pakete 13 bis 16 und `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, §3 (Herkunft der Ω-/Y-Budgets)

Nicht öffnen: Dateien `pruefung-*.md` außer der oben genannten, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 17 nicht ändern.
- Build wie Paket 17. `#print axioms` für jeden neuen Hauptsatz (nur `propext`, `Classical.choice`, `Quot.sound`).
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.
- Höchstens drei Blöcke zu je 30 Minuten. Nach jedem erreichten Ziel committen und pushen.

## Lieferung

- Lean-Dateien in `paket-18/` (Englisch).
- `bericht-18.md` auf Deutsch, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Inhalt: Sätze mit Datei und Zeile, Build-Befehl und Ausgabe, Axiome, SHA-256, Ergebnis von `cmp`.
- Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
