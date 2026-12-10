Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Gleichheit der vier Pfadräume bei VN6

Ergebnis als neue Datei `chatgpt-a9-vn6-pfadraeume.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-vn6.md`, sonst neu. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — Bei A₉ in Charakteristik 2 ist der Fall (6,4,0), VN6, mit leerer gemeinsamer Markierungsmenge offen. Für jede der vier leeren defekten Geraden H sei U_H = Γ²(ker n_H) ⊗ Fν_H. Die gemeinsamen Defektpfade erzwingen A_{n_H}U_H = im K für alle vier H, mit rk K = 3. Astra hat an der reduzierten Instanz VQ3 gerechnet (`codex-astra-a9-kernsatz-vq3.md`). Über GF(8) erfüllt keine Konfiguration VQ2. In einer GF(16)-Stichprobe erfüllen 126 Konfigurationen VQ2, die Vereinigung der vier Räume A_{n_H}U_H hat dort aber Rang 6 bis 8, nie 3. Symbolisch ist auf einer Karte eine offene Teilmenge ausgeschlossen. Die Liftabbildung war dabei nicht der Engpass.

## Ein Ziel

**Zeige für VN6 mit leerer gemeinsamer Markierungsmenge, dass die vier Räume A_{n_H}U_H nicht alle gleich einem dreidimensionalen Raum sein können, oder grenze die Konfigurationen genau ein, in denen sie es sind.**

1. **Struktur.** Beschreibe A_{n_H}U_H in den Blockkoordinaten (A_f wirkt auf X_P durch f(P)) und mit den Transferskalaren aus `chatgpt-a9-vn6.md` §1.1–§1.2. Was bedeutet A_{n_H}U_H = A_{n_{H′}}U_{H′} für zwei leere H, H′ als Bedingung an Normalen und Blockpunkte?
2. **Vier gleichzeitig.** Folgere aus den Bedingungen für alle Paare unter den vier H und den VQ2-Gleichungen einen Widerspruch, oder benenne die Restkonfigurationen als explizite Bedingung, etwa eine besondere Lage der Normalen.

**Abbruchregel:** Gelingt Schritt 2 nicht, liefere Schritt 1 und die genaue Paarbedingung und höre auf. Keine Rechnungen über endlichen Körpern, kein Lean. Die Zahlen von Astra sind nur Plausibilitätsprüfung, kein Beweisbaustein.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-vn6.md` (ganz)
- `erkundung/char2-allgemein/claude/codex-astra-a9-kernsatz-vq3.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lean-bruecke.md` (§1, §2.4, §2.5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-wegdatei-rho3-v2.md` (§2, Zeilen zu VN6)

Nicht öffnen: `pruefung-*.md`, `notiz-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **übernommen (Quelle)**, **hergeleitet (Prosa)**, **offen**. Nicht „bewiesen“, „gelöst“. Höchstens etwa 4 Seiten.
