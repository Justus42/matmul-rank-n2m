Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6AX: Brent-Test bei (9, 0, 3, I, 13) und (10, 0, 2, I, 13) durch vollständige Aufzählung der Inaktivmodelle

- **Ziel:** Die beiden Zeilen mit k = 0, Fall I, j = 13 und slackS = 0 im Restregister von H6 bei 14.3, u = 0, ρ′ = 1 schließen. Dazu sollte die Stichprobe aus `opus-14-3-h6-fall-zwei.md` §4 durch eine vollständige Aufzählung ersetzt werden.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-abgleich-x-drei.md`, Teil B.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-abgleich-x-drei.md` und der gleichnamige Ordner.
  - Vorher (Teil A desselben Auftrags): Keine der 82 offenen Zeilen fällt unter Dots Rest 1. Alle haben θ = 2.
- **Idee:**
  - Alle Inaktivmodelle aufzählen: Geradenmengen bis auf GL₃(F₂), alle lokalen Codes, alle Mengen S_P.
  - Jedes Modell mit dem vollen Brent-Test mit Slot prüfen (`brent_n`).
  - Eine neue notwendige Bedingung aus K4 beschleunigt die Aufzählung (Lemma Fl im Bericht).
- **Woran es scheiterte:** an der Größe, nicht an einem Modell.
  - (9, 0, 3, I, 13): Die Aufzählung ist vollständig. Es gibt 949 512 Geradenmengen bis auf GL₃, 947 282 davon mit Modell, zusammen **128 037 857 Inaktivmodelle**. Der Brent-Test braucht etwa 1,1 Kernsekunden je Modell, also rund 40 000 Kernstunden für alle.
  - (10, 0, 2, I, 13): Es gibt 25 204 969 Geradenmengen bis auf GL₃, die die Vorfilter bestehen. Schon die Aufzählung der Modelle braucht nach einer Stichprobe einige hundert Kernstunden. Die genaue Modellzahl habe ich nicht.
  - Auf den neuen Stichproben aus der vollständigen Liste besteht wieder kein Modell den Brent-Test.
- **Was man daraus lernt:**
  - Eine Aufzählung Modell für Modell trägt bei k = 0 nicht. Bei κ₀ = 9 sind es etwa 135 Modelle je Geradenmenge, fast alle durch die Wahl der Codes L₁, L₂ und der Mengen S_P.
  - Gebraucht wird eine Reduktion des Brent-Tests auf weniger Daten, etwa auf die Lage von X₀ = ⟨ā_i⟩ und der Gruppenräume, oder ein Handargument mit der fast scharfen Zählung aus Lemma P (Schlupf 1 bei κ₀ = 9).
- **Runde und Datum:** außerhalb der Stufen, 29.12.2026.
