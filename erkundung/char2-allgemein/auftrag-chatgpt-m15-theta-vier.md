Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,2,15⟩ über F₂, Klasse {15.9, 15.10}, die k_H = 15-Zeilen mit Restcode Qp

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Deine drei Berichte `erkundung/char2-allgemein/chatgpt-m15-theta*.md` haben 14 der 51 Tupel ausgeschlossen; 37 sind offen. Die Prüfer liefen beim Begleitchat gleich. Nicht gegengelesen.
- Bei k_H = 14 bleiben vier gemischte D = 3-Zeilen und vier D = 4-Zeilen.
- Bei k_H = 15 sind die Zeilen mit Restcode **Qp** (D ≥ 2, ℓ₀ = 0, rein) die nächstliegenden. Dort gilt: Q hat Polarrang drei, H ist nicht konstant, K₀ ≠ 0, h ≤ 5 + dim K₀. Es fehlt die Kopplung der normalen Quadriken mit drei unabhängigen Polarkoeffizienten von Q (`chatgpt-m15-theta.md` §6).
- Deine reinen Sechserraumtests (`chatgpt-m15-theta-drei.md` §§4–5) und der gemeinsame Merkmalspreis könnten dort direkt greifen.

## Ziel

Ein Ziel: **die Qp-Zeilen ausschließen**, also die sieben Zeilen mit „offen Qp“ in der Tafel von `chatgpt-m15-theta.md` (eine bei 15.9, sechs bei 15.10, alle k_H = 15). Für jede Zeile ein Ergebnis: ausgeschlossen, mit Herleitung und Rechnung, oder offen, mit der genauen Hängestelle. Eingänge: (IH_15) und die in deinen Berichten genannten. R₂(15) ist kein Eingang.

**Abbruchregel:** Gibt es bei einer Zeile nach drei Ansätzen keinen Fortschritt, geh zur nächsten.

## Lieferung

- Einen Bericht `chatgpt-m15-theta-vier.md` als Datei, mit Tafel am Anfang.
- Ein ZIP mit POSIX-`run.sh` (Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH), Referenzen und mindestens zwei Gegenproben.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
