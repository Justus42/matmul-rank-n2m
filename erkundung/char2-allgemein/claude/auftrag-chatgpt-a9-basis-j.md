Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Basis a_i h_l von J bei A₉

Ergebnis als neue Datei `chatgpt-a9-basis-j.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat der Brücke (`chatgpt-a9-lean-bruecke.md`), sonst neu. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — `codex-a9-rahmen-lean.md` belegt den Rahmen der Brücke mit Lean-Satzköpfen bis auf eine Stelle: Lean liefert a_i h ∈ J für h ∈ H (`a_mul_H_mem_J`), dim J = 9 (`basics_finrank_Jspace`) und dim H = 3, aber nicht, dass die neun Produkte a_i h_l (i = 0, 1, 2; h_l Basis von H) linear unabhängig sind, also J = HP₁ mit Basis a_i h_l (Brücke §2.2 (i)).

## Ein Ziel

**Leite die lineare Unabhängigkeit der neun Produkte a_i h_l her, nur aus Aussagen, die `codex-a9-rahmen-lean.md` als belegt führt, oder benenne genau die zusätzliche Aussage, die fehlt.**

1. Prüfe zuerst, ob Brücke §2.2 (i) schon ein Argument enthält, und welche seiner Eingänge Lean-belegt sind.
2. Schließe die Lücke oder grenze sie auf eine einzelne Aussage ein, die sich als Lean-Satz formulieren lässt (Satzkopf in Prosa genügt).

**Abbruchregel:** Gelingt Schritt 2 nicht in etwa einer Seite, liefere die eingegrenzte fehlende Aussage und höre auf. Kein Lean-Code, keine Rechnung.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/codex-a9-rahmen-lean.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lean-bruecke.md` (§1, §2.1, §2.2)

Nicht öffnen: `pruefung-*.md`, `notiz-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Höchstens etwa 2 Seiten.
