Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, elfter Teil – gekoppelter Kartentest für die 153 Restformen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil X (`chatgpt-f2-x-drei-zehn.md`, Prüferordner `chatgpt-f2-x-drei-zehn/`) ist nicht gegengelesen und vom Begleitchat nachgelaufen. B10, GL10 und IQ10 nehmen 58 von 211 Formen heraus. Es bleiben **153 Formen**:
  - 20 mit k₂ = 1;
  - 133 injektive mit k₂ = 0.
- Für alle gilt ρ′ = 0, sechs oder sieben aktive Schlüssel und Σ_c g_c ≤ 1. Das heißt: Höchstens eine Farbe trägt eine einzige rechte Relation, die anderen sind direkte Rechtssummen.
- Deine Hängestelle (§3): Im Rest ist I_R = U, also gibt IQ10 nichts her. Die drei Relaxierungen (directforce, normgap, support) koppeln die Aufteilung der sieben Ω_P auf die Farben nicht an die gemeinsamen J_*-Verschiebungen und die rechten Relationen.
- Dein Defektprojektor-Bericht (`chatgpt-defektprojektor-transfer-333.md`) nennt den Slotdualitätstest SD. Er braucht einen physischen Eingabelift; das Fünferkernmodell hat keinen. SD ist deshalb hier kein Pflichtwerkzeug.
- Teile VIII, IX und X werden parallel gegengelesen. Das gehört nicht zu diesem Auftrag.

## Ziel

Ein Ziel: **Schließe die 153 Formen mit einem gekoppelten Test.**

Gekoppelt heißt: Die Karten N_c → (A⊗W)/B aus GL10, die zwei Y-Korrekturen, die ν-Wahlen der aktiven Schlüssel und die diagonale Verschiebung γ ∈ J_* werden gemeinsam gewählt, mit derselben rechten Relation. Die Rechtslücke ist jetzt 0 oder 1; das sollte die Kopplung klein halten. Nutze das, bevor du Faser- oder Farbkoordinaten aufzählst.

Reihenfolge: zuerst die 20 Formen mit k₂ = 1, dann die 133 mit k₂ = 0. Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung, getrennt nach Familie;
- die genaue Bruchstelle mit einem kleinen Gegenmodell zum gekoppelten Test.

Eingänge: (IH_m), die Eingänge von Teil X und Teil X selbst. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an Teil VIII, IX oder X hängen (alle drei nicht gegengelesen).

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-elf.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt. Nenne die gemessene Laufzeit im Bericht.
  - Referenzen; keine Dateien mit der Endung `.out` (das Repo ignoriert sie), nimm `.txt`;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
