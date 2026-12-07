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

**übernommen (Quelle)** — Antigravity hat im Profil d = d_Ω = 1, g = d_Y = 0 gezielt nach einer langen Grad-0-Geraden gesucht (`quadratisch/antigravity-ausnahmegerade.md`). Das Ergebnis ist eine Nullmessung: Alle geprüften Verfahren haben t_λ = 0, auch in Charakteristik 2 bei dim H_λ bis 3. Drei Befunde sind für dich wichtig:
- **Träger statt Gerade:** Rang 7 der Matrix (AT) auf der ganzen Geraden reicht nicht. Entscheidend ist der Rang auf dem Träger E(L) der dualen Form. In den Familien `4Om+…` fällt er auf 4.
- **Kleinster lokal aktiver Kern:** Drei einfache Ω-Fasern und sechs einfache Y-Fasern bestehen alle lokalen Tests. Mit fünf Y-Fasern gilt IT14 = 5, aber IT13 (dim G(S) = 4 < 5) scheitert.
- **Erhaltungsrechnung (§5, Prosa):** Der Kern hat drei Summanden Überschuss gegenüber der Schulbuchrate. Jede ausgabedisjunkte Ergänzung, die diesen Überschuss wieder einspart, erzeugt neue Ω-Defekte. Die Vollendungen landen bei d_Ω = 5 (t_all = 1, t_λ = 0) oder bei g = 42, d_Ω = 20 (t_λ = 1).

## Ziel

1. **Globale Kopplung:** Leite (i) oder (ii) her oder nenne die genaue Stelle, an der es scheitert. Drei Wege:
   - **Überschuss (neu, aus Antigravity §5):** Verallgemeinere die Erhaltungsrechnung. Zeige, wenn möglich: Jeder Block mit t_B ≥ 1 erzwingt einen festen Summandenüberschuss. Im reinen Stratum (r ≤ 6m − ρ_J) muss der Rest diesen Überschuss einsparen, und jede Einsparung kostet Ω-Defekt. Gilt das auch für Ergänzungen, die mit dem Block Ausgaben teilen? Genau diese hat Antigravity nicht konstruiert.
   - **Ressourcen zählen:** Jeder aktive Block braucht Trägerressourcen: sieben passende Fasern auf dem Träger E(L) (BL6, Antigravitys L_AT), Y-Kopplung nach IT13/IT14 bzw. BL7, vollen Rohspann bei Nichtkollinearität. Können sich zwei aktive Blöcke diese Ressourcen teilen?
     - Wenn nicht: Lassen sich die getrennten Ressourcen auf e, h*, ν oder r abwälzen, so dass (ii) folgt?
     - Wenn doch: Beschreibe die kleinste geteilte Konfiguration.
   - **Gemeinsame Liftkarten:** Schätze den Rang der gemeinsamen Y-Liftkarten aller aktiven Blöcke ab, wie in deinem §7 vorgeschlagen. Nimm dabei keine Unabhängigkeit der Projektionen an (§5.1).
2. **Charakteristik 2 gleichrangig:** Gesucht ist vorrangig eine Aussage über jedem Körper.
   - Führe jeden Schritt charakteristikfrei. Wo ein Faktor 2 gebraucht wird, sag es und gib, wenn möglich, den Ersatz (Hasse-Ableitung, IT3, zweite Anwendung wie in BL5).
   - **Verwertung:** Die Verwertung von (9) über (7a) zu 39/8 gilt nur bei 2 ≠ 0 (Wegekarte §5). Rechne aus, welche Steigung (i) oder (ii) bei 2 = 0 zusammen mit den charakteristikfreien Zeilen liefert (Q19, R43, N0/N1, das Dual zu 591/122). Gibt es eine charakteristikfreie Zeile, die (7a) ersetzt? Gib das LP mit Code und Ausgabe an.
3. **Kleinster Prüffall:** zwei aktive feste Ebenen mit je δ_B = 1, also d_Ω = 2 (dein §5.4, offener Teilfall). Gilt dort t_λ ≤ 1? Wenn nicht, gib ein Modell an, das die vollen Brent-Identitäten erfüllt, oder zeige, warum lokale Modelle nicht ausreichen.
4. **Prüfsteine:**
   - Die vier Charakteristik-2-Profile (#3, #6, #8, #16) bleiben zulässig.
   - Antigravitys Charakteristik-2-Familie `4Om+k·HK` (d_Ω = 1, g = d_Y = 0, dim H_λ = k bis 3, t_λ = 0) bleibt zulässig.
   - Die AG-Kopienfamilie aus deinem §6.1 bleibt zulässig.
   - `Active_3Om6Y_Comp` (m = 8, r = 87, g = 42, d_Ω = 20, d_Y = 0, t_λ = 1) erfüllt (9). Prüfe, ob eine neue Aussage es auch tut.
5. **Abbruch:** Ein weiterer Ausschluss einzelner Blocktypen ist kein Ergebnis im Sinne dieses Auftrags. Gelingt weder (i) noch (ii) noch ein Gegenmodell, dann ist das Ergebnis eine genaue Restlücke. Dazu gehört die kleinste Konfiguration aktiver Blöcke, für die keine gemeinsame Abschätzung vorliegt.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-R9-relativer-rangverlust.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-K1-koszul-kette-untere-schranke.md`
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.3, §5, §6.1, §7 und die Größenliste (e, h*, ν, Q19, R43, N0/N1, Dual zu 591/122)
- `erkundung/steigung-150-31/quadratisch/chatgpt-rangschranke-bloecke.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade.md` (ganz), Skripte bei Bedarf
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-iteration.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` §4 bis §6
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.3 bis B.5, C.1 bis C.3
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` §2, §3
- bei Bedarf `erkundung/char2-allgemein/bestandsaufnahme.md`

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil, eines von vier, getrennt für 2 ≠ 0 und 2 = 0:
  - (i) hergeleitet;
  - (ii) hergeleitet;
  - Gegenmodell zu (i) oder (ii) im reinen Stratum;
  - offen, mit genauer Restlücke.
  - Dazu die Steigung, die jeweils folgt.
- Jeder Schritt nennt die benutzte Gleichung (Brent, FE, SC, Symmetrie, T7, IT3, BL-Nummer). Rechnungen mit Code und Rohausgabe im Anhang.
