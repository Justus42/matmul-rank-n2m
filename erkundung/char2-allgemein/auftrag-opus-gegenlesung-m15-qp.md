Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der Qp-Kette bei ⟨3,2,15⟩ (dim K₀ = 1, ε = 0)

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Gegenstand

Die Qp-Zeilen von {15.9, 15.10} sind für dim K₀ = 1 und ε = 0 bei u = 2 und u = 3 nach einer Kette von Berichten unter `erkundung/char2-allgemein/` ausgeschlossen. Keiner davon ist gegengelesen.
1. `fable-m15-q-merkmal.md` (Fable): Lemma B, Lemma P, P1/P2, Satz Z, Formklassen, die 162 bei u = 3 und 24 bei u = 2 gefallenen Modelle.
2. `opus-m15-qp-farben.md` §§1–3 (Opus): Graphpaar- und Farbzerlegung, Satz R. Ein Opus-Text; lies ihn trotzdem kritisch, nicht als eigenen.
3. `chatgpt-m15-qp-rest.md` (Dot): Teilrangpreis RP, gemeinsame Hebung, Zielpreis; die 30 Modelle bei u = 2.
4. `chatgpt-m15-u-drei.md` (Dot): Farbzerlegung bei u = 3, RP₃, Signatur KS, Kodimension-zwei-Normalform, dritte Referenz; die 66 Modelle bei u = 3.

Die vorgelagerten Eingänge (`chatgpt-m15-theta.md`, `chatgpt-m15-theta-vier.md`, `chatgpt-m15-k0-zwei.md`) sind nur so weit Gegenstand, wie die Kette sie wörtlich benutzt.

## Aufgabe

**Teil 1, Urteil, zuerst und vollständig:** Trägt der Ausschluss der Qp-Zeilen bei dim K₀ = 1, ε = 0 für u = 2 und u = 3 unter (IH_15)?
- Urteil je Bericht und je tragendem Schritt: trägt, trägt mit Präzisierung, trägt nicht.
- Bei jeder Lücke die genaue Stelle und ob sie sich schließen lässt.
- Prüfe besonders:
  - Lemma P und Satz Z (Fable), auf denen alles aufbaut;
  - die Vollständigkeit der Formklassen-Normalform;
  - dass RP und ZP wirklich notwendige Bedingungen sind (qp-rest §§2–4, u-drei §1.2–1.3);
  - die Vollständigkeit der Kodimension-zwei-Normalform und der Symmetrie in u-drei §§4.2, 5;
  - die Behandlung der unbekannten dritten Merkmalszeile (u-drei §3, §6.1).
- Die Prüfer sind vom Begleitchat nachgelaufen. Lies den Code dort, wo ein Handschritt an einer Programmzahl hängt.

**Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.

## Lieferung

- `erkundung/char2-allgemein/opus-gegenlesung-m15-qp.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-gegenlesung-m15-qp` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
