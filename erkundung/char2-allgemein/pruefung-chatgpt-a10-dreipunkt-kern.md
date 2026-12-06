Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum kombinatorischen Kern der Dreipunkt-Familie von A₁₀ bei 2 ≠ 0

Gegenstand: `chatgpt-a10-dreipunkt-kern.md` (ChatGPT, Auftrag `auftrag-chatgpt-a10-dreipunkt-kern.md`), vom Begleitchat abgelegt.

**übernommen (Quelle)** — ChatGPT urteilt:

1. **Z1 bis Z7 tragen.** Z4 trägt mit einer Präzisierung: Gezählt wird die Vereinigung der markierten Punkte einer Rohgeraden.
2. **Der erhoffte einheitliche Ausschluss ist im Kernmodell falsch.**
   - Das Modell K(n) umfasst Inzidenzen, lokale Wurzelpaare, die Klassenregel und die Rohgeradenbedingungen.
   - Für n = 11, 12, 13 und 14 reguläre Punkte gibt ChatGPT je ein vollständiges Blatt an. Alle vier haben nur einfache Rohgeraden und erfüllen m_β ≤ 13.
   - Das Blatt für n = 11 braucht keine Zusatzannahme, denn dort ist K₀ = 0 automatisch.
   - Die Blätter sind keine geometrischen Realisierungen und keine Brent-Verfahren.
3. **Z7 als neuer Filter.** Die Relationsbedingung Z7 schließt alle vier Blätter wieder aus, und zwar durch einen rein kombinatorischen Abbau der Träger (Z7-Peeling). Ob das für alle Blätter gilt, ist offen. Freiwillige zusätzliche h-Gleichheiten müssten dafür mitgesucht werden.
4. **Lemma D.** In der ganzen regulären Dreipunkt-Familie gibt es höchstens eine doppelt belegte Rohgerade, falls K₀ = 0 und keine Rohgerade durch P_* läuft. Ihre gemeinsamen Zweierpunkte erfüllen c ≥ 14 − n. Das Lemma braucht keine Steigungsrechnung.
5. **Doppelgeraden im Rechner:**
   - n = 11, 12 und 14: leer;
   - n = 13: drei Teilfälle am Zeitlimit von fünf Sekunden, kein Ausschluss.
6. **Pilot n = 10:** erneut leer, mit 102 600 beschrifteten Typen, 98 Bahnen und keinem Blatt.
7. **Rohgeraden durch P_*:** ohne Rechnung. Die Klassenregel fällt weg, weil Klassen bis Größe drei möglich werden. Das Matching und das Budget Z5 gelten in der bisherigen Form nicht mehr.

**hergeleitet (Prosa)** — Nachlauf durch den Chat:
- **Alle vier Programme habe ich kompiliert bzw. ausgeführt:** `pilot.cpp`, `double.cpp`, `verify.py` und `n14.cpp` samt der `sed`-Variante `n14_double.cpp`.
  - `pilot`, `verify.py`, `n14` und `n14_double` liefern zeichengleich die abgedruckte Ausgabe.
  - `double` für n = 11, 12, 13: Alle vollständig durchlaufenen Teilfälle stimmen mit allen Zählern überein. Die drei Teilfälle für n = 13 enden auch hier am Zeitlimit; nur ihre Zähler weichen leicht ab, weil sie von der Laufzeit abhängen.
- **Lemma D, Zählschritte (§3.1).** Ich habe die Zählschritte gelesen und nachgezählt.
  - Teilen zwei Doppelgeraden einen Punkt: Die sieben übrigen Stellen brauchen 21 Inzidenzen, verfügbar sind höchstens 18.
  - a = 3: Benötigt werden mindestens 10 äußere Inzidenzen, verfügbar sind 2.
  - a = 2: Jede der sieben einfachen Stellen muss eine Doppelgerade treffen, Z6 erlaubt höchstens sechs.
  - a = 1: Der Ausschluss von b = 7 äußeren Punkten gibt c ≥ 14 − n.
  
  Die Eingänge G1b, G3 und Z6 habe ich nicht nachgeprüft.
- **Das Z7-Peeling (Anhang C)** habe ich an der Ausgabe für n = 11 von Hand verfolgt. Die Abbaurunden 10 → (0, 7) → (3, 4, 8) → Rest folgen aus den lokalen Gruppen wie angegeben.

**hergeleitet (Prosa)** — Einordnung: Über A₁₀ selbst sagen die Blätter nichts. Sie zeigen nur, dass K(n) als Lockerung zu schwach ist. Die tragende neue Zutat ist Z7, und damit wandert die Last auf zwei ungeprüfte Schritte:
- die Herleitung von Z7 aus U (7) und U (9), also einen gemeinsamen Relationsraum der Dimension mindestens zwei mit punktweisem Faktor τ ≠ 0;
- die Zulässigkeit des Peelings bei nicht festgelegten h-Klassen.

**offen** — Nicht nachgeprüft:
- die Gegenlesung Z1 bis Z7 in §1, insbesondere Z6 (Θ-Rangschritt mit gemeinsamem Punkt Q) und Z7 (§1.7);
- die Reichweitentabelle §2.2;
- der Zusatz zu (g) (dim K₀ ≤ 1).

Offen bleiben außerdem die drei Teilfälle für n = 13 und K₀ = 0 bei n = 13 und 14. Ob K(n) zusammen mit Z7 für alle n leer ist, wurde nicht untersucht. Eine Gegenlesung durch eine andere Modellfamilie als ChatGPT steht aus.
