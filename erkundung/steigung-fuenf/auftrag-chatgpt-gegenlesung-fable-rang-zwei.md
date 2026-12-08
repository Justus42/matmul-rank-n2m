Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gegenlesung von `fable-rang-zwei-kosten.md`

Ergebnis als neue Datei `chatgpt-gegenlesung-fable-rang-zwei.md`; Justus legt sie unter `erkundung/steigung-fuenf/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Zweck

Fable (ein Claude-Modell) schlägt für Steigung 5 einen Kandidatensatz vor und baut ein Hindernis. Ein Rechenauftrag an Claude Code prüft das Hindernis parallel. Diese Gegenlesung prüft die Prosa.

## Ein Ziel

Gegenlesen, nicht weiterentwickeln. Fünf Kontrollpunkte in `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md`:

1. **§1.1 bis §1.4:** Stimmt die Äquivalenz „Verfahren mit Δ_A = 0 ⇔ exakter Kern plus Konik-Rahmen (i) bis (iii)“? Besonders die Zeilenaussage (1.3) und die Rückrichtung in (1.4).
2. **§1.5, (KR):** Folgt X = X_y ⊕ G_y mit W_y ⊆ X_y aus (ii), (iii)?
3. **§1.6:** die Kennzeichnung des Zeilenspanns über die Kronecker-Form von Λ_y.
4. **§3.1, §3.2:** Anbau-Lemma und Konstruktion m = 24, ℓ = 25. Gilt T ∩ F = 0 genau dann, wenn die vier G_i unabhängig sind, und liefert die explizite Wahl das? Ist die Folgerung „Blockgleichungen ⇒ ℓ ≤ m ist in Charakteristik 2 falsch, mit linearer Lücke“ belegt?
5. **§2 und §4:** die Schwelle c < 7/6 für eine Steigung über 63/13 und Lemma 4.1 (Teilbarkeit der m-Minoren durch ∏ν_t).

**Abbruchregel:** Kein Beweisversuch für den Kandidatensatz, keine Rechnung über eine kleine Kontrolle hinaus. Kannst du einen Punkt nicht entscheiden, nenne den fehlenden Schritt und gehe weiter.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` (ganz)
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.5, §4.2, §6.3
- `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` §1, §4
- `versuche/V-C1-kompression-zusammenlegen.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Tabelle: Kontrollpunkt, Urteil, Korrektur oder fehlender Satz.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
