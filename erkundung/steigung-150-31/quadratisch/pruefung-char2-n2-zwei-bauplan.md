Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zum Bauplan für N₂ = 2 in Charakteristik 2 (PR 478)

Gegenstand: `erkundung/steigung-150-31/quadratisch/claudecode-char2-r0-sieben-n2-zwei-bauplan.md` und `.py` (Claude Code, Opus 5.5, Prompt vom Chat). Gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5. Der Bauplan behauptet keinen Ausschluss. Deshalb genügt die Lesung des Chats, ein zweites Modell braucht es hier nicht.

**Ergebnis:** Der Bauplan ist klar gegliedert und offen über seine Grenzen. Er kommt zu einem ernüchternden Ergebnis. Im besten Fall liegt die Bézout-Zahl des teilerfremden Paars bei d = 0 genau auf der zulässigen Höchstzahl, also bei Rand 0. Meist liegt sie darüber, Rand −1 bis −7. Die Methode von A8 reicht damit voraussichtlich nicht. Ein neuer Hebel ist nötig (H1: drei Kurven zugleich mit der Plücker-Relation; H2: die Ω-Kubiken aus Satz 11).

## Nachgerechnet

- **Faserzahlen:** N₁ = 17 − 4 = 13. |S| = 13 − k, zulässig sind 12 − k.
- **Kernzahl:** M_q hat Grad 6 mit Ordnungen (4,2,2,1), Φ_{u,q} hat Grad 7 mit (5,2,2,2). Bézout: 42 − (20 + 4 + 4 + 2) = 12. Bei k = 0 ist der Rand also 0.
- **Normalformen:** jordan₃ wird zulässig, weil nur ein Eigenpunkt in P₂ nötig ist. Bei N₂ = 3 schied jordan₃ genau deshalb aus, weil zwei Eigenpunkte in P₂ verlangt waren.
- **Skript:** Im Chat mit `python3 -I -B` gelaufen, Exitcode 0. SHA-256 `874d93c0…` stimmt mit dem Bericht überein. Nur Standardbibliothek. Die Ausgabe enthält „smallest margin at d=0 over all Lagen: -7“ und „order rules … violations 0“.

## Nur gelesen

- Die Ordnungsregeln in §1.3: Sie sind an Zufallskubiken über GF(2⁸) kontrolliert, aber kein Argument.
- Die übrigen Zeilen der Tabelle in §3.2.
- Die Übertragungstabelle in §2.
- Das Schnittzahllemma mit Gewicht (1,3) für jordan₃: Es ist neu und muss noch ausgeschrieben werden.

## Einordnung

- Ein Rand von höchstens 0 schon bei d = 0 heißt: Ohne eine stärkere Bedingung als ein Kurvenpaar schließt keine Lage. Bei N₂ = 3 lag der Rand bei d = 0 bei 1 bis 2, und schon das reichte nur mit drei Sonderregeln.
- Die Prüfliste aus der Fehlerkunde in §4 ist für Stufe 2 nützlich und sollte in jeden Folgeauftrag.
- Vorschlag des Chats: Erst den Hebel erkunden (Gliederung §5, Schritte 1 bis 3), dazu eine gleich grobe Zahlenübersicht für N₂ = 1. Erst danach entscheiden, ob die Ausarbeitung lohnt.

## Formales

Beide Dateien beginnen mit der Statuszeile. Jeder Abschnitt trägt eine Marke. Die Wörter „bewiesen“ und „gelöst“ kommen nicht vor. PR-Titel und Commit-Betreff sind identisch und ohne Zahlwort.
