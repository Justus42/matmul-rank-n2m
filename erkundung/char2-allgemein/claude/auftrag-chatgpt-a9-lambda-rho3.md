Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: A₉ bei ρ = 3, minimale Λ-Relationen

Ergebnis als neue Datei `chatgpt-a9-lambda-rho3.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-rho3-ersatz.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Liegt `opus-gegenlesung-a9-rho3.md` dort noch nicht, lies sie am Commit `0aa3030aab655b146372014ba873824db061d98d`.

## Lage

**übernommen (Quelle)** —
- **Dein Bericht `chatgpt-a9-rho3-ersatz.md` (RE):** Ersatzapparat (RE5) bis (RE9) für ρ = 3; Ziel (RE11) am Fall (r, t, e) = (9, 1, 0) mit leerer Defektgerade.
- **Opus-Gegenlesung `opus-gegenlesung-a9-rho3.md`:** RE §§1–4 tragen. Aber:
  - (RE11) ist gleichwertig mit dim R ≤ 2, also mit dem Ausschluss des ganzen Falls, keine kleinere Teilaufgabe.
  - Bei r = 9 gilt dim(R ∩ F^Λ) ≥ 2; der Fall enthält zwingend reine Λ-Relationen, der Kompensationsteil ist dort nicht abgetrennt.
  - In FP §§1.2–1.4 benutzt nur der 𝒞-Schritt (§1.3) die Annahme ρ ≤ 2. Daraus bei ρ = 3: Eine minimale Relation mit Träger S ⊆ Λ hat unabhängige Fernvektoren, |S| ∈ {6, 8}, Nebenzielgraph K₄ oder K₅ ohne zwei disjunkte Kanten; an jedem Grad-drei-Knoten T_P, N_P skalar, M_P = (x + β₀)(x + γ_P)I, k_P ≠ 0 (FP5, FP6).
  - Für abhängige Fernvektoren bei s ≤ 6 verweist FP §1.4 auf G §2; das hat Opus nicht gelesen.

## Ein Ziel

**Zeige oder widerlege den Λ-Satz:** Bei ρ = 3 gibt es keine minimale Paarrelation mit Träger in Λ, unabhängigen Fernvektoren und Nebenzielgraph K₄ (s = 6) oder K₅ ohne zwei disjunkte Kanten (s = 8). Er ersetzt bei ρ = 3 den 𝒞-Schritt von FP §1.3 und gäbe r ≤ 7, also den Ausschluss von (9,1,0), (8,1,1) und (8,2,0). Zwei Teilfragen:

1. **Voraussetzung.** Trägt G §2 (Ausschluss abhängiger Fernvektoren bei s ≤ 6) auch bei ρ = 3, ohne Eingang, der ρ ≤ 2 braucht? Kurz, mit Stellenangabe.
2. **Der Satz.** Bei ρ = 3 fehlt der Widerspruch aus FP7 (K₂(β₀) ≠ 0 an den Zielpunkten). Was ersetzt ihn an den Zweierblöcken der Grad-drei-Knoten? Mögliche Ansatzpunkte: die Gleichheit der Eigenpolynome M_P = (x + β₀)(x + γ_P)I über alle Knoten, die Parameterzählung wie in FP §1.4 (Inzidenzen je Parameter), (RE5) bis (RE9) auf dem Träger S, Astras Quartiktest (I).

**Abbruchregel:** Trägt Teilfrage 1 nicht, höre dort auf und nenne die Lücke. Schließt Teilfrage 2 nicht, liefere den Zwischenstand und den kleinsten Teilgraphen (K₄ oder ein bestimmter K₅-Typ), an dem es scheitert, mit dem genau fehlenden Satz. Keine Profil-für-Profil-Arbeit, keine Rechnung; ein endliches System, das eine Rechnung entscheiden könnte, nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-rho3.md` (Übersicht, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` §0 bis §3
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9-hebel.md` §2 (G)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 und §3 (DQ)
- bei Bedarf: `erkundung/char2-allgemein/openrouter/astra-a9-rho3.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
