Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (S-2): die Schnittaussage (HH) für zwei Scherwerte

Ergebnis als neue Datei `chatgpt-s-hh.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Neuer Chat. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Ein zweiter Chat arbeitet gleichzeitig an der Zeilenfassung (K5); lies dessen Ergebnis nicht.

## Lage

**übernommen (Quelle)** — Charakteristik 2, generische erste linke Zeile, erlaubt nach `fable-zweiv-2.md` §2. Schritt S gäbe über die gegengelesene Reduktion 2t ≤ N + 2R, im GA-LP 1392/287 über jedem Körper.

**übernommen (Quelle)** — Nach `fable-zweiv-2.md`:
- §6.3 (K4): S folgt aus (HH): q_u⁻¹(H) ∩ q_{u′}⁻¹(H′) = G_{0,x} ⊗ K für generisches x. (HH) gäbe außerdem 2n − N₀ ≤ m.
- (HH) gilt in allen gerechneten Modellen nach Zeilenwechsel und ist in `Tri` im eigenen Rahmen verletzt.
- Für η im Schnitt mit q_u η = Dχ und q_{u′} η = D′χ′ ist η ∈ G₀ genau dann, wenn χ = χ′. Fehlend ist γ = 0 (§8 Punkt 2).
- `fable-zweiv.md` §3.3 (FE, gegengelesen): E(z) ∩ H(z′) = G₀ ⊗ K. (HH) ist die Verallgemeinerung von E auf H.
- §8 hält für möglich, dass S für generische Zeilen nicht gilt (Schichtmodell), die Zeile 2t₀ ≤ N₀ aber schon.

## Ein Ziel

Entscheide (HH) im generischen Rahmen. Zwei Teilfragen:

1. **Herleitung von γ = 0:** Verallgemeinere den Beweis von FE (`fable-zweiv.md` §3.3) von E auf H. Benutze die Rekonstruktion FN der Lifts aus h/D und die Generizität der Zeile (§6). Wo genau braucht FE die Bedingung ψ = 0, und was ersetzt sie auf H?
2. **Schichtmodell:** Wenn die Herleitung nicht schließt, prüfe die Skizze aus §8 (Koeffizienten von X_x^{e−j} Y_x^j). Verletzt sie (HH), und welche Bedingungen müsste sie erfüllen, um den rohen Brent-Test (FB) zu bestehen? Rechnungen nur symbolisch oder als kurze Kontrolle mit Code und Rohausgabe.

**Abbruchregel:** Liefere den Zwischenstand mit dem genau fehlenden Satz, sobald Teilfrage 1 nicht schließt und Teilfrage 2 keine klare Antwort gibt.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/fable-zweiv-2.md` §2, §4, §6, §8
- `erkundung/char2-allgemein/claude/fable-zweiv.md` §1, §3
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-zweiv.md` §3

Nicht öffnen: Dateien `pruefung-*.md`, `chatgpt-s-zeilen.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Höchstens etwa 10 Seiten. Charakteristik-2-Stellen markieren.
