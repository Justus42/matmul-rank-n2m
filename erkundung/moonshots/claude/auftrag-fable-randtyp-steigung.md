Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): über F₂ über die Steigung 44/9 hinaus

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`.

## Lage

Über F₂ gilt jetzt 9·R(⟨3,2,m⟩) ≥ 44m für jedes m. Das hat Dot hergeleitet (`erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`), Opus hat es gegengelesen (#1977, `opus-gegenlesung-kopplungspreis.md`). Der Schlüssel ist ρ_H ≤ u_S ≤ d + q ≤ g + 2d, das Glied, das in deinem Bericht `erkundung/moonshots/claude/fable-ersparnis-und-steigung.md` noch fehlte. Die obere Seite über F₂ ist 79/16.

Nach Dot §6 und Opus' Teil 2 Punkt 3 ist 44/9 asymptotisch nur durch **einen** Randtyp gebunden: g = e = 0, d = 1, ρ_H = 1, n = 3k + 1, k_H = m, h* = k − 1, d_Ω = q = 1, u ∈ {1, 2}. Bei d = 0 gibt der Null-Defekt-Satz schon m ≥ 9,5k. Verwandt ist das Profil 14.7 bei m = 14 (eindeutige Relation R, eine zusätzliche Kubikrelation T, Resttafel R1a–c, R2), siehe `chatgpt-14-7-ziel-b.md` und `opus-gegenlesung-frobenius-ziel-b.md`. Mit derselben Kette hat Dot außerdem R_F₂(⟨3,2,19⟩) = 94 behauptet (`chatgpt-m19-f2-kopplungspreis-abschluss.md`, nicht gegengelesen).

## Ziel

Eine Untergrenze für die Steigung über F₂ **echt über 44/9**. Der naheliegende Weg ist ein Preis im Randtyp, der mit k wächst. Ebenso willkommen ist ein begründetes Hindernis, das zeigt, warum diese Technik bei 44/9 stehen bleibt. Den Weg wählst du.

Schreibe keine neuen Profillisten für einzelne m. Gefragt ist eine Aussage für alle großen m.

**Abbruchregel:** höchstens zwölf Rechenblöcke, je höchstens 30 Minuten. Steht dann nichts, liefere den genauesten Zwischenstand und den nächsten Schritt. Lege gescheiterte Wege in `versuche/` ab.

## Lieferung

- Ein Bericht `erkundung/moonshots/claude/fable-randtyp-steigung.md` mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Programme mit `run.sh` in einen Ordner daneben.
- Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `fable-randtyp-steigung`.
