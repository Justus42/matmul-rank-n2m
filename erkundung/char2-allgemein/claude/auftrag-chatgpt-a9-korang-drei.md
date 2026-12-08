Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Spektralklassen mit Korang drei bei A₉

Ergebnis als neue Datei `chatgpt-a9-korang-drei.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-korang-vier.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- Die gesättigte Klasse (4,12) ist ausgeschlossen (`chatgpt-a9-korang-vier.md`), von Opus gegengelesen (`opus-gegenlesung-a9-korang-vier.md`): alle Punkte tragen. Das Argument hängt allein an K_β ⊆ E_β.
- Übrig sind 52 Spektralprofile. 35 davon enthalten eine Klasse mit Korang drei, gesättigt (3,9) oder als Schlupfträger (3,10); 30 enthalten eine gesättigte Klasse (3,9) (Zählung des Begleitchats).
- Bei δ = 3 gilt K_β ⊆ E_β nicht von selbst. Nach (A2) ist dim(K_β ∩ E_β) = m_β − δ_β, also 6 bei (3,9) und 7 bei (3,10), bei dim K_β = 8.
- Die Kapazitätsrechnung aus (KV10) allein reicht nicht: Das Bild von M(β) hat Rang 17 − 9 = 8 bei (3,9), und b₁ + 2b₂ = 8 erlaubt bis zu 16 Geraden.

## Vorschlag des Begleitchats (ungeprüft, zu prüfen)

**hergeleitet (Prosa)** — Setze Q_β = M(β)K_β. Dann ist dim Q_β = 8 − (m_β − δ_β), also 2 bei (3,9), 1 bei (3,10) und 0 bei (4,12). Die Identitäten (KV5) und die Lift-Gleichungen benutzen δ nicht. Für jede Ω-Gerade L mit h_L = M(β)z_L folgt daher

  ((β + b_{L,0})(A_i − a_{L,i}I) + c_{L,i}I) h_L ∈ Q_β  (i = 1, 2).

Der Operator links wirkt auf dem Block X_P als Skalar und verschwindet für beide i nur bei P = P_L(β) = (βa_L + b_L)/(β + b_{L,0}), falls β + b_{L,0} ≠ 0. An jedem anderen Block liegt die Komponente von h_L also in der Projektion von Q_β. Kurz: **h_L ist bis auf einen Fehler aus einem festen Raum der Dimension 8 − (m_β − δ_β) am Punkt P_L(β) lokalisiert.** Bei (4,12) ist das (KV8).

**hergeleitet (Prosa)** — Zweiter möglicher Hebel: P_L(β) hängt als Möbius-Transformation injektiv von β ab. Verschiedene Klassen markieren auf derselben Geraden also verschiedene Y-Punkte. Das verbindet die Lokalisierung mit der Markierungsrechnung in `chatgpt-a9-uomega7-defektgerade.md` §2 bis §6.

## Ein Ziel

**Klassen mit Korang drei ausschließen, oder genau benennen, was dafür fehlt.** Zwei Teilfragen:

1. **Lokalisierung modulo Q_β.** Prüfe den Vorschlag oben und berichtige ihn, wo nötig, auch den Fall β + b_{L,0} = 0. Was folgt daraus für eine Klasse (3,9) und für den Schlupfträger (3,10)? Wie viele der zehn Geraden sind dann wirklich lokalisiert, und was erzwingt die feste Fehlerdimension für die Lage der übrigen?
2. **Kopplung über mehrere Klassen.** Ein Profil mit einer Klasse vom Korang drei hat weitere Klassen, deren Koränge zusammen 8 ergeben. Reicht die Lokalisierung aus Teilfrage 1 zusammen mit den Markierungen der anderen Klassen auf denselben Geraden und der Kapazität der 34 Y-Stellen für einen Widerspruch?

**Abbruchregel:** Schließt Teilfrage 1 nichts Brauchbares auf, liefere den berichtigten Vorschlag und höre auf. Schließt Teilfrage 2 nicht, liefere den genau fehlenden Satz. Keine Klassen mit Korang zwei, kein Angriff auf das Profil 10 × (1,3) + 1 × (1,4) oder auf ρ = 3 selbst. Bemerke nur kurz, ob sich das Ergebnis erkennbar auf Korang zwei übertragen ließe.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` und `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-korang-vier.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-profile.md` §1 bis §4
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §0 bis §6
- bei Bedarf `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-profile.md` und `erkundung/char2-allgemein/claude/chatgpt-a9-saettigung.md` §0

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten.
