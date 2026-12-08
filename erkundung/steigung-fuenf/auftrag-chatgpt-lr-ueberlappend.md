Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: (LR) bei überlappenden Relationen

Ergebnis als neue Datei `chatgpt-lr-ueberlappend.md`; Justus legt sie unter `erkundung/steigung-fuenf/` ab. Am besten im Chat von `chatgpt-rahmen-lokalisierung.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- **Dein Bericht `chatgpt-rahmen-lokalisierung.md`:** Die Lokalisierung von Konik-Rahmen auf Blocksummen fehlt am Lemma (LR). Unveränderte Projektion verliert (KR) und (iii).
- **Astra `openrouter/astra-biorthogonalitaet.md`:**
  - Ein Rahmen ist gleichwertig zu F = Σ_λ α_λ ⊗ H_λ mit Σ rk H_λ = n (§1). Gemessen wird in den Originalfaktoren, neue Etiketten sind erlaubt.
  - Auf einer echten Blocksumme bilden die gemischten Terme kreuzsummenfreie Pakete, Σ_s α_s ⊗ z_s = 0.
  - Ein Paket, dessen α-Liste nur eine unabhängige Relation hat, lässt sich ohne Mehrkosten lokalisieren (§4).
  - Offen sind Pakete mit mehreren überlappenden Relationen.
  - Bei Kopien eines Kerns kann Mischung nur mit nichtkommutativer, irreduzibler Koeffizientenalgebra etwas gewinnen (§2, §3).
- **Literatur `literatur/chatgpt-direktsummen.md`:** Bei regulären Büscheln gibt es im exakten Budget keine Ersparnis durch Mischen. Grund: Eine blockdiagonale Matrix ist genau dann diagonalisierbar, wenn beide Blöcke es sind.
- **Hinweis aus der Gemini-App, ungeprüft, nicht im Repo:**
  - Wähle einen unbenutzten Punkt z = ∞ (nötigenfalls über einer quadratischen Erweiterung). Dann sei (KR) gleichwertig dazu, dass T := Σ_y λ_y Π_y auf V = X ⊕ X diagonalisierbar ist, mit T = [[0, A], [I, B]].
  - Weiter gelte rahmenunabhängig B(A_t E₁₂ B_t) = A_t(E₂₂ − E₁₁)B_t und A(A_t E₁₂ B_t) = A_t E₂₁ B_t für alle t ∈ Ω.
  - Ist das richtig, so ist ein Rahmen die Eigenbasis eines Endomorphismus, der auf W₀ durch den Kern festgelegt ist.

## Ein Ziel

**Zeige (LR) auch für Pakete mit mehreren überlappenden Relationen, oder liefere ein Gegenbeispiel-Prinzip.** Zwei Teilfragen:

1. **Überlappende Pakete:** Gelingt Astras Reparatur aus §4 für ein kreuzsummenfreies Paket, dessen α-Liste zwei oder mehr unabhängige Relationen hat? Benutze dafür die exakten Kerne, also die Blockgleichungen B_u C_t A_u = δ_{tu} I₂ in jedem Summanden. Mögliche Werkzeuge: Induktion über die Zahl der Relationen, die Endomorphismus-Fassung aus dem Gemini-Hinweis, falls du sie bestätigen kannst, oder die Büschel-Analogie. Wenn nicht allgemein: Wie viele Relationen gehen, und wo bricht es?
2. **Gemini-Hinweis prüfen:** Nur wenn Teilfrage 1 die Endomorphismus-Fassung braucht. Stimmen die Gleichwertigkeit mit der Diagonalisierbarkeit von T und die beiden rahmenunabhängigen Identitäten? Erhält T die Summanden einer Blocksumme?

**Abbruchregel:** Schließt Teilfrage 1 nicht, liefere den Zwischenstand, den kleinsten Pakettyp, an dem die Reparatur scheitert (Zahl der Terme und Relationen), und den genau fehlenden Satz. Keine Rechnung; ein endliches System nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/steigung-fuenf/openrouter/astra-biorthogonalitaet.md` (ganz)
- `erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md` §1, §2, §4
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- bei Bedarf: `erkundung/literatur/chatgpt-direktsummen.md` §1.2, §2.3; `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` §1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Stellen markieren, die von der Charakteristik oder von |K| abhängen.
- Höchstens etwa 8 Seiten.
