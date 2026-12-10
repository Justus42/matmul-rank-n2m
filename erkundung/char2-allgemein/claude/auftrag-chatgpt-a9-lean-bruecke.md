Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Brücke vom Lean-Profil zum geometrischen A₉-Rahmen

Ergebnis als neue Datei `chatgpt-a9-lean-bruecke.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-lean-inventur.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Deine Inventur zeigt: Lean trägt den Rahmen bis zum Profil A₉ (`nine_short_profile_any`) und reduziert R(⟨3,2,9⟩) ≥ 45 auf NoCaseA (`rank_3_2_9_of_noCaseA`). Die Prosa arbeitet dagegen in einem geometrischen Rahmen (V mit dim 17 = ker tr, X_P = P² ⊗ G_P, zehn kubisch unisolvente Normalen n_L, Rohpfade λ(xa+b)² ⊗ n^[2], Defektgleichung A_n z = s k, D = Fk, ρ = 3). Für diesen Übergang gibt es keinen Lean-Satz. Woher die Defektgleichung kommt, ist ungeklärt.

## Ein Ziel

**Erstelle ein Wörterbuch Lean ↔ Prosa und leite den Übergang her, soweit er aus Lean-Aussagen folgt.**

1. **Wörterbuch.** Für jedes Objekt der Prosa (V, V∞, X_P, G_P, n_L, ν_L, Ω-Stellen z_L, h_L(x), T, N, M(x), B, k, D⁺, K, A_n, π₀, u_Ω): das Lean-Gegenstück (Name, Datei, Zeile), oder „keins“. Löse die Namensfallen auf (ρ, D, V).
2. **Herleitung.** Welche Prosa-Eingänge folgen direkt aus den Lean-Sätzen der Inventur, gegebenenfalls in wenigen Zeilen Prosa? Insbesondere: Woher kommt A_n z_H = s_H k, und folgt sie aus Lean-Größen? Wo bleibt eine echte Lücke?

**Abbruchregel:** Höchstens eine Zeile je Objekt im Wörterbuch; Herleitungen nur für Schritte, die in höchstens einer halben Seite gehen. Keine neue Lean-Datei, kein Lean-Lauf.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-lean-inventur.md` (ganz)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` (§1, §2)
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` (§0, §2, §3)
- `erkundung/steigung-150-31/lean/paket-11/NineShortAnyChar.lean`
- Lean-Dateien unter `lean/YangBounds/` nach Bedarf

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Wörterbuch als Tabelle am Anfang. Höchstens etwa 5 Seiten.
