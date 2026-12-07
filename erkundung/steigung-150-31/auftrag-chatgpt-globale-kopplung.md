Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: globaler Preis der aktiven Blöcke

Ergebnis als neue Datei `chatgpt-globale-kopplung.md`; Justus legt sie unter `erkundung/steigung-150-31/quadratisch/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Dein Bericht `quadratisch/chatgpt-rangschranke-bloecke.md` hat im reinen d-Stratum (g = d_Y = 0) diese Aussagen geliefert:
- Die summierbare Zeile t_λ ≤ Σ_B f_B ≤ d_Ω (BL9).
- Die Rechteckregel BL5 und die Lokalisierung BL4.
- Den Wegfall bewegter Blöcke.
- Die lokalen Trägertests BL6 bis BL8.

Offen bleibt der Viertelverlust. Ein aktiver kollinearer Block ist eine feste Roh-Ebene mit mindestens sieben passenden Fasern, ein nichtkollinearer braucht vollen Rohspann 6. Viele aktive feste Ebenen mit f_B = δ_B = 1 sind lokal nicht ausgeschlossen.

**übernommen (Quelle)** — Die Kopienfamilie aus §6.1 zeigt: Ein rein lokaler Preis t_B ≤ δ_B/4 ist falsch. Sie liegt aber außerhalb des reinen Stratums (g = 64k, d_Y = 9k) und verletzt (9) nicht. Der entscheidende Satz ist nach deinem §7 eine der beiden Formen:
- (i) 4·rk(F_{λ,B})_B ≤ d_Ω,
- (ii) 12·rk(F_{λ,B})_B ≤ 3d_Ω + 15e + 4h* + 2ν, jeweils bei g = d_Y = 0.

**übernommen (Quelle)** — Antigravity sucht parallel gezielt eine lange Grad-0-Gerade im Profil d = d_Ω = 1, g = d_Y = 0 (Auftrag `auftrag-antigravity-ausnahmegerade.md`). Ein solches Verfahren mit t_λ = 1 würde (i) dort widerlegen.

## Ziel

1. **Ergebnis der Suche einbeziehen:** Liegt auf `main` die Datei `quadratisch/antigravity-ausnahmegerade.md`, lies sie zuerst ganz.
   - **Fall A:** Sie enthält ein Verfahren im reinen Stratum mit t_λ ≥ 1. Dann prüfe, ob es sich wie in deinem §6.1 fasergetrennt kopieren lässt, ohne g oder d_Y zu erzeugen. Prüfe außerdem, ob (ii) für die Kopien gilt, also ob jede Kopie genug e, h* oder ν mitbringt. Ziel ist dann (ii) allein, oder ein Gegenmodell auch zu (ii).
   - **Fall B:** Die Datei fehlt oder findet nichts. Dann gilt Punkt 2 für (i) und (ii).
2. **Globale Kopplung:** Leite (i) oder (ii) her oder nenne die genaue Stelle, an der es scheitert. Zwei Wege:
   - **Ressourcen zählen:** Jeder aktive Block braucht Trägerressourcen: sieben passende Fasern auf seiner festen Ebene (BL6), Y-Kopplung nach IT14 bzw. BL7, vollen Rohspann bei Nichtkollinearität. Können sich zwei aktive Blöcke diese Ressourcen teilen?
     - Wenn nicht, lassen sich die getrennten Ressourcen dann auf e, h*, ν oder auf den Rang r abwälzen, so dass (ii) folgt?
     - Wenn doch, beschreibe die kleinste geteilte Konfiguration.
   - **Gemeinsame Liftkarten:** Schätze den Rang der gemeinsamen Y-Liftkarten aller aktiven Blöcke ab, wie in deinem §7 vorgeschlagen. Nimm dabei keine Unabhängigkeit der Projektionen an (§5.1).
3. **Kleinster Prüffall:** zwei aktive feste Ebenen mit je δ_B = 1, also d_Ω = 2 (dein §5.4, offener Teilfall). Gilt dort t_λ ≤ 1? Wenn nicht, gib ein Modell an, das die vollen Brent-Identitäten erfüllt, oder zeige, warum lokale Modelle nicht ausreichen.
4. **Prüfsteine:**
   - Die vier Charakteristik-2-Profile (#3, #6, #8, #16) bleiben zulässig.
   - Die AG-Kopienfamilie aus deinem §6.1 bleibt zulässig.
   - Im Fall A alle Verfahren aus Antigravitys Bericht, mit ihren Größen g, d_Ω, d_Y, t_λ.
5. **Abbruch:** Ein weiterer Ausschluss einzelner Blocktypen ist kein Ergebnis im Sinne dieses Auftrags. Gelingt weder (i) noch (ii) noch ein Gegenmodell, dann ist das Ergebnis eine genaue Restlücke. Dazu gehört die kleinste Konfiguration aktiver Blöcke, für die keine gemeinsame Abschätzung vorliegt.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-R9-relativer-rangverlust.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-K1-koszul-kette-untere-schranke.md`
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.3, §5, §6.1, §7 und die Größenliste (e, h*, ν, Q19, N0/N1)
- `erkundung/steigung-150-31/quadratisch/chatgpt-rangschranke-bloecke.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` §4 bis §6
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.3 bis B.5, C.1 bis C.3
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` §2, §3
- falls vorhanden `erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade.md` und die dort genannten Skripte

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil, eines von vier:
  - (i) hergeleitet;
  - (ii) hergeleitet;
  - Gegenmodell zu (i) oder (ii) im reinen Stratum;
  - offen, mit genauer Restlücke.
  - Dazu: Fall A oder B.
- Jeder Schritt nennt die benutzte Gleichung (Brent, FE, SC, Symmetrie, T7, IT3, BL-Nummer). Rechnungen mit Code und Rohausgabe im Anhang.
