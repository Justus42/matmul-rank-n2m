Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: ⟨4,2,10⟩, Länge 62, die sechs Restprofile mit Ideen von Peng–Wu

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, nur lesen). Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn.

## Lies

- `erkundung/n2n/chatgpt-4210-rest14.md` (dein letzter Bericht), besonders §0, §2.6 und §4 „Nächster gezielter Angriff“
- `erkundung/n2n/chatgpt-moonshot-4210.md` §§2–4 ((N), (DS), D^∨ und H^∨)
- Peng und Wu, „all-field matmul lower bounds“, https://github.com/zxcipo753/all-field-matmul-lower-bounds (Datei `all-field-matmul-lower-bounds.tex`, §2 „Normalized algorithms and the two conductors“ und §7; Lizenz CC BY 4.0). Ihr Rahmen stammt aus Ivanovs Beweis für R(⟨3,3,3⟩) ≥ 21.

## Ziel (eines)

Schließe möglichst viele der sechs Restprofile aus: (4,6,10,1,4), (4,7,11,1,4), (5,9,13,1,3), (5,10,14,1,3), (5,10,14,1,4), (6,12,16,1,2), alle mit Δ = 2, η₁ = η₂ = 0.

Zwei Hebel aus Peng–Wu, keiner ist Pflicht:

1. **Zwei gekoppelte Räume:** Peng–Wu betrachten zwei Räume, die unter denselben Koordinatenmultiplikationen stabil sind, einen auf der Eingabe-, einen auf der Ausgabeseite; die Brent-Identitäten koppeln ihre Rückkehrabbildungen. Unser D^∨ ist in der gemeinsamen Normierung einer davon. Nimm den zweiten Raum und die Kopplung dazu. Ihr Viererbeweis testet zuerst auf einer Dreiebene und hält dann die Information aus der vierten Richtung fest, die beim Einschränken verloren geht. Prüfe, ob diese Kopplung zwischen einer Dreiebene und der vierten Richtung eines der Restprofile ausschließt. Eine bloße neue Dimensionsschranke zählt nicht als Erfolg.
2. **Exakte kleine Ränge als Bausteine:** Peng–Wu begrenzen die Zahl der Produkte, deren linke Faktoren auf einer projektiven Geraden liegen, mit R(⟨4,2,4⟩) = 26. Prüfe, ob sich Blöcke oder Punktklassen bei ⟨4,2,10⟩ ebenso über exakt bekannte Ränge kleinerer Formate begrenzen lassen: ⟨4,2,4⟩ = 26, ⟨4,2,5⟩ ≥ 32, ⟨3,2,m⟩ für m = 7, 8, 9 (35, 40, 45), ⟨4,2,m⟩ ≥ 6m + 2.

Besonders nah an der Gleichheit liegen (4,7,11,1,4) und (5,10,14,1,3/4): dort fehlt in (KT) nur eine Dimension.

## Abbruchregel

Höchstens zwei Ansätze. Ein Teilausschluss mit klar benanntem Rest ist ein gutes Ergebnis. Keine Suche nach Verfahren.

## Form

Markdown-Datei `chatgpt-4210-rest6-kopplung.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst mit der Liste der verbleibenden Profile, jeder Absatz markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Am Ende die Stellen, die eine Gegenlesung prüfen sollte. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
