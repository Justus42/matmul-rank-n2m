Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Chats zu `claudecode-char2-r0-sieben-f2.md` (PR 491)

Der Chat außerhalb der Stufen hat die Datei am 05.12.2026 gelesen, und zwar §0, §6 und die Gliederung. Das ist keine Prüfung nach Abschnitt 5.

## Inhalt

- **Ergebnis.** (F2) ist weder ausgeschlossen noch widerlegt. Die fehlende Aussage ist (F2′) in §6, sie ist nach §2.4 gleichwertig mit (F2).
- **Einzelvektor-Hilfssatz (§3.4).** Zu den Daten jedes einzelnen v gibt es passende Tv und T²v mit Q(v) ≡ 0. Ein Ausschluss braucht deshalb mindestens eins von drei Dingen: den zweiten Vektor mit demselben T, die Größe |S| ≥ 11 oder die Ω-Seite.
- **Korrektur an Z §2.6, Punkt 1.** Die Paritätsbedingung ist nur bei diag gleichwertig, bei den Jordanformen ist sie schwächer.
- **Paritätsmethode aus A2.** Sie überträgt sich nicht.
- **Unterfall v = v².** Die Konstantenfreiheit schließt Q ≡ 0 nicht aus.

## Kontrolle

- SHA-256 stimmt.
- Lauf mit `python3 -I -B`: Exitcode 0, `violations: 0`, 0,6 s.
- Die Teile B bis D sind nur Zufallskontrollen über GF(2⁸).

## Einordnung des Chats

C39 §5 (PR 489, beim Schreiben nicht bekannt) zeigt: (F2_K) ist hinreichend, aber stärker als nötig. Gebraucht wird nur V₊ ≠ 0. Das heißt dim P₀ ≥ 2 bei nichtskalarem T′, P₀ ≠ 0 bei skalarem T′ und dim P₀ ≥ 2 bei N₂ = 1.

Der Einzelvektor-Hilfssatz erklärt, warum (F2) schwer ist. Die schwächere Aussage betrifft dagegen von vornherein das Paar v¹, v², denn P₀ wird von Ψ₁ bis Ψ₄ aufgespannt. Genau dort setzt die erste der drei Zutaten an, der zweite Vektor mit gemeinsamem T. Der nächste Auftrag sollte deshalb nicht (F2), sondern V₊ ≠ 0 zum Ziel haben.

## Formales

- Titel und Commit-Betreff sind identisch und ohne Ziffern.
- Die Datei beginnt mit der Statuszeile.
