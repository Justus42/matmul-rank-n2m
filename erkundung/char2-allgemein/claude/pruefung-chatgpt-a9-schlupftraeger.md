Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-a9-schlupftraeger.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-a9-schlupftraeger.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `6cfdcd8201a2aed6`), Lesestand `7d374a1`. Gelesen ganz. Nachgerechnet nur (ST4) und (ST5) im Kopf.

## Ergebnis

**übernommen (Quelle)** —
1. **Kein Ausschluss** des Teilfalls (3,10) mit e_β = 0. Keine Profile gestrichen.
2. **(KD6) bis (KD9) für diesen Zweig bestätigt,** mit Q_β = F·g (ST1) und den Grenzen 9 − t ≤ N_β ≤ 10 − t (ST2).
3. **Neue Alternative (ST5):** Der Fehlerträger Z hat genau drei Punkte mit Fehlerrichtung ν_J (Zweig N) oder mindestens fünf Punkte mit transversaler Komponente (Zweig T). Vier Punkte sind unmöglich.
4. **(ST7)/(ST8):** Jeder tatsächliche Zielpunkt einer defekten Geraden ist ein Einerblock außerhalb K. Im Zweig N ist er sogar ein affiner Einerblock auf J mit Bildrang 1.
5. **Bei b₂ = 3** gilt Zweig N, die drei vollen Bildblöcke sind Z, alle defekten Geraden gehen durch einen einzigen Einerblock R auf J, 1 ≤ t ≤ 4.
6. **Lokale Kontrollfamilie (§1.5):** Mehrere Geraden können denselben Fehlerträger mit verschiedenen Skalaren nutzen, ohne lokale Gleichungen zu verletzen. Kein Modell, zeigt aber, dass der Ausschluss die Operatoren und Ω-Paarrelationen braucht.
7. **Polynomsystem (§2, Anhang A):** Bedingungen S1 bis S17 mit Fundstellen, Reduktion auf β = 0, Fallunterscheidung nach Blockdimensionen und lokalen Vielfachheiten, Rang- und Nichtnullbedingungen als Polynome über GF(2). Etwa 278 Primärvariablen, dazu 170 linear eliminierbare Pfadkoordinaten und Rangzeugen.

## Nachgeprüft

**hergeleitet (Prosa)** — (ST4) und (ST5): Für P = (1, x, 0) und g_P = P² ⊗ (x²u, u, v) ist P^[2] · (x²u, u, v) = x²u + x²u = 0 in Charakteristik 2. π₀g = 0 gibt Σx^j u = 0 für j = 0, 1, 2, 3 und Σv = Σxv = 0. Vier Vandermonde-Zeilen erzwingen bei u ≠ 0 mindestens fünf Punkte. Bei u = 0 liegen alle Komponenten im dreidimensionalen Raum Γ²(ker j) ⊗ Fν_J, und Σv = Σxv = 0 erzwingt mindestens drei, also genau drei. Stimmt. Nicht nachgeprüft: (ST1) bis (ST3), (ST6) bis (ST9), §2.

## Einordnung

**hergeleitet (Prosa)** —
- **Das Polynomsystem ist für eine direkte Gröbner-Rechnung zu groß.** Die Machbarkeitsprobe (`claudecode-a9-groebner.md`) schloss schon mit 70 Variablen und freien Operatoren nicht ab. Hier kommen viele diskrete Fälle hinzu. Höchstens Fall (a) aus Anhang A, b₂ = 3 mit der erzwungenen Struktur aus Punkt 5, ist starr genug für einen Versuch.
- **Die Fallarbeit verzweigt weiter.** Jeder Teilfall liefert neue Teilfälle, und der Fortschritt pro Auftrag sinkt. Das ist ein Grund, A₉ an dieser Stelle zu pausieren und die Werkzeuge (KD), (ST) erst gebündelt gegenlesen zu lassen, wenn es weitergeht.
- **Bleibender Wert:** Die Alternative (ST5) und die Einerblock-Aussage (ST8) sind kurz und sauber. Das Polynomsystem dokumentiert genau, welche Bedingungen der Teilfall trägt.

**offen** — Teilfall (3,10) mit e_β = 0; alle übrigen Klassen mit Korang drei und zwei.
