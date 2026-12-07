Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum globalen Preis der aktiven Blöcke

Gegenstand: `chatgpt-globale-kopplung.md` (ChatGPT, Auftrag `../auftrag-chatgpt-globale-kopplung.md`, Lesestand `main` bei `437bb69`, SHA-256 der Datei beginnt mit `306404666fd5973c`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Urteil von ChatGPT: **offen**, bei 2 ≠ 0 und bei 2 = 0. Weder (i) noch (ii) ist im reinen Stratum hergeleitet, und es gibt kein Gegenverfahren. Das Abbruchkriterium des Auftrags ist nach eigener Angabe ausgelöst. Neu sind:
- **GK1, exakte Erhaltung bei d_Y = 0:** u + Σ_y η_y = d_Ω + τ + g. Dabei ist η_y = 2c_y − n_y die Dimension des Y-Überlappungsraums O_y. Im reinen Stratum folgt u + η ≤ 2d_Ω (GK1a). Das gilt auch bei geteilten Ausgaben.
- **GK2:** eine Beschreibung derselben Räume über den Ausgaberaum von Ω.
- **GK3/GK4:** die Überschussrechnung von Antigravity in einer Fassung für geteilte Ausgaben. Ein fester Überschuss je aktivem Block folgt daraus nicht (GK3a).
- **GK5/GK6:** eine gemeinsame Fehlerformel über eine einzige Liftsektion, ohne Additivitätsannahme.
- **GK7/GK8:** Für k aktive einfache Ω-Dreierblöcke ist ein gewichteter Liftoperator surjektiv auf die externe Summe der festen Ebenen. Das nutzt die vollen Brent-Ausgaben und gilt charakteristikfrei. Folgerung: η ≥ 2k, mit GK1a also 2k + u ≤ 2d_Ω. Das ist extensiv, aber halb so stark wie der Viertelpreis.
- **Bedingter Spezialfall (§4):** Wenn die wirksamen Y-Fasern einfach und nicht geteilt sind und τ ≤ k gilt, folgt (i). Diese Voraussetzungen erzwingt die Struktur nicht.
- **Zweiblockfall d_Ω = 2 (GK9, GK10):** Bei t_λ = 2 und zwei einfachen Dreierblöcken gilt u = 0, η = 4, |Ω| ≥ 8 und r ≤ 6m − 4. Der Fall nur mit den sechs Blockkoordinaten ist ausgeschlossen. Ein Liftmodell mit fünf geteilten Y-Fasern erreicht alle lokalen Werte, scheitert aber an den vollen Ausgaben. Es ist kein Verfahren.
- **Charakteristik 2:**
  - Alle neuen Strukturzeilen GK1 bis GK10 sind ohne Faktor 2.
  - Im charakteristikfreien Kern-LP bringen (i) und (ii) gar nichts: Der Wert bleibt 591/122.
  - Nur in einer erweiterten, bedingten Relaxation steigt er. Diese enthält quadratische Zeilen, die Lesart e_Ω ≤ EE und die neue Paar-Rangzeile GK11. Dann ergibt sich 160/33 unter (i) und 33614/6933 unter (ii). Ohne e_Ω ≤ EE fällt alles auf 591/122 zurück.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- **GK1** aus den Dimensionen selbst. Es gilt dim C = u + Σc_y = r − 3m und d_Ω + τ = |Ω| − u − ρ mit ρ = 6m − r + g. Daraus folgt d_Ω + τ = 2r − 6m − |Y| − u − g = u + Σ(2c_y − n_y) − g. Die Rechnung stimmt, sie ist eine reine Buchhaltungsidentität.
- **GK8** in der Argumentlinie nachvollzogen: die Zeilen R^A, R^B annullieren C und faktorisieren deshalb über die Ausgabe. Die Surjektivität kommt aus der freien Wahl von v ∈ F^Ω. Die Einzelschritte von GK7 sind nicht Zeile für Zeile nachgerechnet.
- **Beide Skripte** in Claude Science neu ausgeführt, mit `-I -B`, Laufzeit 3 s:
  - das Graphmodell in beiden Varianten, mit und ohne `--six`;
  - das LP mit allen Varianten.
  - Die Ausgaben stimmen mit Anhang A und B überein: Schnitt 1 bzw. 0, gewichteter Rang 4; x = 76/341, 8/33, 1678/6933 und 27/122 an denselben Stellen.

**hergeleitet (Prosa)** — Einordnung:
- **Blockzerlegung:** Die Linie hat mit GK1 und GK8 ihren besten strukturellen Stand erreicht. Der Viertelpreis fehlt weiter, und zwar um den Faktor zwei: η ≥ 2k statt 4k. Nach dem Abbruchkriterium der Wegekarte (§7 Punkt 2) und dieses Auftrags ruht die Linie, bis ein konkreter Mechanismus für die fehlenden Dimensionen vorliegt.
- **Charakteristik 2:**
  - Auch eine vollständig bewiesene Schranke (i) hebt die charakteristikfreie Steigung nur unter der ungeprüften Lesart e_Ω ≤ EE. Dann steigt sie von 591/122 ≈ 4,8443 auf 160/33 ≈ 4,8485.
  - Ohne diese Lesart bleibt es bei 591/122.
  - Der Hebel für Charakteristik 2 liegt also nicht in der Blockschranke, sondern in den quadratischen Zeilen und im Diagonalkern δ_T.
- **Bemerkenswert:** Schon ohne (i) gibt die erweiterte Relaxation 1652/341 ≈ 4,8446. Ob die Lesart e_Ω ≤ EE trägt, ist daher eine eigene, kleinere Frage. Sie würde die charakteristikfreie Grenze ganz ohne Blockschranke leicht anheben.

**hergeleitet (Prosa)** — Berichtigung des Chats (07.12.2026, nach der Ablage). Die beiden letzten Punkte der Einordnung oben sind falsch:
- Das „erweiterte LP“ des Berichts gilt nur für das reine Stratum (g = d_Y = 0). Die Werte 1652/341, 160/33 und 33614/6933 sind deshalb keine globalen Grenzen.
- e_Ω ≤ EE ist keine offene Lesart. Mit e_Ω = dim(EE|_Ω) folgt es aus der Definition, und die Grenzanalyse führt es als charakteristikfrei (§1.4, „P/alle“). Es steckt schon im globalen LP mit 591/122.
- Auch GK11 (B + R ≤ ε + σ mit ε ≤ d_Ω + t_λ) ist dort schon enthalten.
- Global hebt also nur eine Verbesserung von δ_T die Grenze über jedem Körper: δ_T ≤ N gibt 63/13, δ_T ≤ 2v oder δ_T ≤ h* + v gibt 606/125. Nachgerechnet mit dem LP aus Grenzanalyse Anhang A. Dazu ist der Auftrag `../../char2-allgemein/auftrag-chatgpt-diagonalkern.md` geschrieben.

**offen** — Zwei Dinge bleiben offen:
- Die Herleitung von GK7 im Einzelnen sowie GK9 und GK10 sind nicht gegengelesen.
- Ob GK1 und GK8 im globalen LP mit neuen Variablen etwas bewirken, ist nicht gerechnet.
