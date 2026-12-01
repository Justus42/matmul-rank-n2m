Außerhalb der Stufen, ungeprüft, kein Status.

# Defektklassifikation für ⟨3,2,12⟩ bei Länge 59 und ⟨3,2,13⟩ bei Länge 64

## Herkunft

- `defektklassifikation.py`: geschrieben von ChatGPT (nach Angabe von Justus vermutlich GPT 6.2 Sol, niedrige Stufe) in einem normalen ChatGPT-Chat, auf eine Frage aus dem Chat außerhalb des Projekts. Unverändert abgelegt.
- `ausgabe.txt`: hier neu erzeugt mit `python3 -I -B defektklassifikation.py --conditions`.
- `zusatz_e0_e1.py` und `ausgabe_zusatz_e0_e1.txt`: Zusatztest des Chats, der (E0) und (E1) als weitere Filter einbaut. Annahme dabei: Beide gelten für beliebiges m, nicht nur für m = 8.

## Was das Skript tut

Es zählt alle ganzzahligen Defekttupel (g, d, e, h_*, v, s) und Zusatzgrößen, die die Dimensionsbedingungen aus `erkundung/astra-erweiterung-6/openrouter/hebel-sol.md` und `erkundung/astra-erweiterung-7/openrouter/antwort.md` erfüllen. Jede Bedingung nennt im Quelltext ihre Zeile. Eine Existenzprüfung von Zerlegungen ist es nicht.

## Ergebnis

| | m = 12, r = 59 | m = 13, r = 64 |
|---|---|---|
| Kerntupel, normalisierter Rahmen | 37 | 60 |
| davon mit d = 0 | 22 | 32 |
| Kerntupel, bewegter Rahmen (Steigung) | 95 | 141 |
| beide Bedingungssysteme | 37 | 60 |

Der Lauf hier gab dieselben Zahlen wie die Angabe von ChatGPT. Mit (E0) und (E1) fällt kein Kerntupel weg, nur etwa 1 Prozent der erweiterten Tupel.

## Vom Chat nachgesehen

- Die zitierte Fassung von `hebel-sol.md` ist die auf `main` (Git-Blob `6542a3ff`).
- Gegen die angegebenen Zeilen gehalten: die Definitionen von z, e, h_*, n (H 47–61), die beiden exakten Gleichungen (H 63–64), g+2d ≤ x−2 (H 70), das verfeinerte Fehlerbudget (H 77), die kubische Schranke (H 89) und die Identität für |Ω| (A 94). Alle stehen so in der Quelle.

## Nicht nachgeprüft

- Die mit „D" markierten eigenen Herleitungen von ChatGPT, etwa t ≤ 2s, s+t ≤ n und „d = 0 ⇒ η = 0, s ≤ 4δ". Ist eine falsch, sind die Zahlen zu niedrig.
- Die Prosasätze selbst, auf denen die Bedingungen beruhen.

## Einordnung

Die Zahlen sind Dimensionsprofile, keine Beweisfälle. Jedes Profil bräuchte ein eigenes strukturelles Argument, außer es findet sich ein einheitliches. Naheliegender Kandidat: die Fälle mit d = 0, in denen die Modulstruktur aus Satz K vorliegt.

## Nachtrag: Fälle mit d = 0 und Büschel-Hilfssatz

- `buendel.md`: Antwort von ChatGPT als Markdown, nach zwei Einwänden des Chats präzisiert (Wahl des Rahmens mit (FB) vor der Bestimmung der Defekte über `R328.frame_b0`; Trägerinklusion Z ⊆ K^Ω aus Θ(j) = c₁j₁ + c₂j₂). Unverändert abgelegt.
- `defektklassifikation_erweitert.py`, `ausgabe_erweitert.txt`: Skript von ChatGPT, Ausgabe hier neu erzeugt. Kerntupel mit d = 0: 22 → 18 (m = 12) und 32 → 27 (m = 13); entfernt nur durch den neuen Hilfssatz.
- Vom Chat gelesen, nicht geprüft: Die Schritte in §2 und §3 folgen beim Lesen. Das Büschel-Lemma `R328.pencil` verlangt genau drei paarweise verschiedene Stellen (`Fin 3`, injektiv); „drei Fasern genügen" passt also zu dessen Voraussetzung. In §2 zitiert die Notiz (T8) als K^r = K″ + b₀K′; in `antwort.md` steht M + b₀M = K^r mit M = 𝒜K′. Bei d = 0 und η = 0 ist M = K″, der Schluss K^T ⊆ K″ bleibt damit bestehen.
- Grenze: Bei g = 0 bleiben für beide Formate je zwei Tupel mit p = s = 0, an denen (E0), (E1) und das Büschel nichts ausrichten. Die Linie ruht.
