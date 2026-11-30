# S12-02: Gegenprobe der Aussagen (D1) bis (D4), (E0), (E1) mit dem Rechner

Auftrag S12-02, Stufe 12. Exakte Rechnung über ℚ (`fractions.Fraction`, keine Gleitkommazahlen, keine fremden Pakete). Die Aussagen sind hier Behauptungen, die nachgerechnet werden; eine Rechnung an Beispielen beweist keine von ihnen.

## 0. Offenlegung (CLAUDE.md Regel 12)

- **Eingeblendet aus dem Projektgedächtnis** waren beim Start der Index `MEMORY.md` (Projektregeln, Vorgaben zu Stufe 12, Fremdmodell-Hinweise, Verweise auf zwei Einzeleinträge) und später während der Arbeit automatisch drei Einzeleinträge: `lean-upper-3x2x6` (Lean-Datei zu R(3x2x6) ≤ 30), `hk-verfahren-a10` (Verfahrensdateien 3x2x5 und 3x2x6) und `pruefer-python-s1-07` (Python-Prüfer). Keiner davon nennt etwas zu den sechs Aussagen. Ich habe nichts davon benutzt und nichts ins Gedächtnis geschrieben.
- **Gelesen** habe ich nur `CLAUDE.md`, Abschnitt 1 von `lean/prosa/s11_wegpruefung_vorlage.md` (bis vor „## 2.“), `erkundung/s10-01/gegenprobe.py`, die vier Dateien `verfahren/*.json` (nur über die Programme) und den Anfang von `verfahren/README.md` bis Abschnitt 6.
- **Versehentlich berührt:** Beim Anlegen des Zweigs habe ich ihn zuerst von einer veralteten lokalen Kopie von `origin/main` abgezweigt. Dabei hat Git die Arbeitskopie von `CLAUDE.md` auf eine ältere Fassung (Stufe 10) gesetzt, und das Werkzeug hat mir den Unterschied eingeblendet. Ich habe den Zweig danach mit dem aktuellen `main` zusammengeführt; der Pull Request ändert nur Dateien dieses Auftrags. Keine gesperrte Datei (`PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, andere Dateien unter `erkundung/` oder `lean/prosa/s12_*`, die beiden `.md`-Dateien in `verfahren/`, Zweig `stufe12`, fremde Pull Requests) wurde geöffnet.
- Die Bezeichnung π stützt sich in Abschnitt 1 auf „(T3)“ für die Wohldefiniertheit. (T3) steht in Abschnitt 2 und ist für mich gesperrt. Deshalb rechne ich die Wohldefiniertheit von π selbst nach (Abschnitt 2).

## 1. Ergebnis in Kürze

- **Kein Verstoß** gegen eine der sechs Aussagen, an keinem der 150 Normalformen aus `gegenprobe.py` mit n = 3 und an keinem der Zusatzfälle (Abschnitt 5).
- **Kein Befund zur Wohldefiniertheit:** π war in allen Normalformen wohldefiniert, und jedes in den Aussagen benötigte Argument von π lag in J.
- **Die Probe sagt wenig über (D3) und (E1):** V_0 war in **keiner** Normalform ≠ 0, weder in den Fällen von `gegenprobe.py` noch in den Zusatzfällen. (D3) wurde daher nirgends an einem Vektor geprüft, und (E1) war überall nur deshalb erfüllt, weil dim V_0 = 0 ist. Die Voraussetzung |Y| + 1 = 2·dim K′ von (E1) kommt in den Fällen von `gegenprobe.py` gar nicht vor, nur in den Zusatzfällen.
- (D2) und (D4) wurden nur an zwei Verfahren mit D_N ≠ 0 geprüft (HK71 für m = 5 und m = 7, je dim D_N = 1), in den Zusatzfällen auch an Verfahren mit |Y| + 1 = 2·dim K′.

## 2. Was genau gerechnet wurde

Programm: `erkundung/s12-02/aussagen.py`, Funktion `analyse`. Für eine Normalform (SC) eines Verfahrens für ⟨3,2,m⟩ der Länge r:

- a_i, b_i, c_i, p_k, q_k, W, K′ = ker W, J = span{q_k}, Y = {t : rk α_t = 1} genau wie in Abschnitt 1 der Vorlage. (SC) wird geprüft (a_0 = 1).
- **π wohldefiniert:** Für jedes y im Kern von y ↦ j_y wird Σ_k y_k·p_k = 0 geprüft. Zusätzlich wird bei jedem Aufruf π(h) geprüft, ob h ∈ J ist; sonst wird ein Befund notiert.
- D_N = J ∩ a_1^{-1}J ∩ a_2^{-1}J und V_0 = D_N ∩ a_1^{-1}D_N ∩ a_2^{-1}D_N als Unterräume (über Annihilatoren, exakt).
- **(D1):** dim D wird als 2·dim K′ − Rang der linearen Abbildung K′ × K′ → K^Y, (u, s) ↦ (b_0·u − s)|_Y berechnet und mit 2·dim K′ − |Y| verglichen.
- **(D2):** Für jeden Basisvektor h von D_N und jedes λ: F_λ(h) = (u, s) nach der Formel im Auftrag; geprüft wird u ∈ K′, s ∈ K′, (b_0·u − s)|_Y = 0 und b_0·u − s = c·(π(h) + b_0·h) als Gleichung in K^r.
- **(D3):** Für jeden Basisvektor v von V_0 und jedes λ: g und g′ wie im Auftrag; geprüft wird zusätzlich, ob ℓ·v ∈ D_N ist, und dann c²·v = c·u + ℓ·g − g′.
- **(D4):** Für jedes λ wird der Rang von {c·h : h Basis von D_N} mit dim D_N verglichen.
- **(E0)** und **(E1)** direkt aus den Dimensionen.
- **λ:** (1,0), (0,1), (1,1) und drei zufällige rationale λ ≠ 0 je Normalform, Zähler gleichverteilt in −9…9, Nenner in 1…9, aus `random.Random(1202)` (Hauptlauf) bzw. `random.Random(1203)` (Zusatz) bzw. Startwert + 1 (Suche). Die zufälligen λ jeder Normalform stehen in der letzten Spalte der Ausgabe. In 5 von 195 Normalformen fiel ein zufälliges λ mit (0,1) zusammen; dort gab es zwei weitere zufällige λ, sonst drei.

Die lineare Algebra in `aussagen.py` ist eigenständig geschrieben. Aus `gegenprobe.py` werden nur die Erzeuger der Verfahren und Normalformen importiert (`load`, `split`, `standard`, `lagrange`, `rand_inv`, `change`, `scale`, `brent_ok`); die Datei selbst ist unverändert.

## 3. Fälle von `gegenprobe.py` (Hauptlauf)

Aufruf: `python3 erkundung/s12-02/aussagen.py 10 20261130 1202 3` (dieselben Vorgaben wie `gegenprobe.py`: 10 Normalformen je Verfahren, Startwert 20261130). Das Programm spielt die Schleife von `gegenprobe.main()` mit derselben Zufallsfolge nach, also dieselben Verfahren, dieselben Zerlegungen (`split`), dieselben Basiswechsel S, T und dieselbe Skalierung auf (SC). Ausgabe: `erkundung/s12-02/ausgabe-10-20261130.txt`.

**Abgleich:** `gegenprobe.py` wurde mit denselben Vorgaben laufen gelassen (`erkundung/s12-02/gegenprobe-ausgabe-10-20261130.txt`). Für alle 150 Normalformen mit n = 3 stimmen m, r, dim K′, |Y|, dim D_N und dim V_0 Zeile für Zeile mit meiner Rechnung überein. Das belegt, dass ich dieselben Normalformen benutze.

**Ausgelassen:** Die Fälle mit n = 4 (`4x2x4-r26-s001.json` mit zwei Zerlegungen, `standard-4x2x2` mit einer Zerlegung, zusammen 50 Normalformen) gehören nicht zu ⟨3,2,m⟩. Ihre Zufallszahlen werden trotzdem gezogen, damit die Folge für die übrigen Fälle stimmt.

Je Verfahren waren alle zehn Normalformen in allen Zahlen gleich:

| Verfahren (wie in `gegenprobe.py`) | m | r | dim K′ | \|Y\| | 2·dim K′ | dim D | dim D_N | dim V_0 |
|---|---|---|---|---|---|---|---|---|
| 3x2x5-r25-hk71 | 5 | 25 | 10 | 20 | 20 | 0 | 1 | 0 |
| 3x2x6-r30-hk71 | 6 | 30 | 12 | 24 | 24 | 0 | 0 | 0 |
| 3x2x7-r35-hk71 | 7 | 35 | 14 | 28 | 28 | 0 | 1 | 0 |
| 3x2x5-r25-hk71 + split1 | 5 | 26 | 11 | 20 | 22 | 2 | 0 | 0 |
| 3x2x5-r25-hk71 + split3 | 5 | 28 | 13 | 18 | 26 | 8 | 0 | 0 |
| 3x2x6-r30-hk71 + split1 | 6 | 31 | 13 | 23 | 26 | 3 | 0 | 0 |
| 3x2x6-r30-hk71 + split3 | 6 | 33 | 15 | 21 | 30 | 9 | 0 | 0 |
| 3x2x7-r35-hk71 + split1 | 7 | 36 | 15 | 27 | 30 | 3 | 0 | 0 |
| 3x2x7-r35-hk71 + split3 | 7 | 38 | 17 | 26 | 34 | 8 | 0 | 0 |
| standard-3x2x2 | 2 | 12 | 6 | 12 | 12 | 0 | 0 | 0 |
| standard-3x2x2 + split2 | 2 | 14 | 8 | 10 | 16 | 6 | 0 | 0 |
| standard-3x2x3 | 3 | 18 | 9 | 18 | 18 | 0 | 0 | 0 |
| standard-3x2x3 + split2 | 3 | 20 | 11 | 18 | 22 | 4 | 0 | 0 |
| lagrange-m1 | 1 | 6 | 3 | 0 | 6 | 6 | 0 | 0 |
| lagrange-m2 | 2 | 12 | 6 | 0 | 12 | 12 | 0 | 0 |

In allen 150 Normalformen ist W surjektiv (Rang 3m, also dim K′ = r − 3m) und dim J = m.

**Wo die Voraussetzungen erfüllt waren (Hauptlauf, 150 Normalformen):**

| Aussage | Voraussetzung | erfüllt in | geprüfte Einzelfälle | Verstöße |
|---|---|---|---|---|
| (D1) | keine | 150 | 150 | 0 |
| (D2) | D_N ≠ 0 | 20 (HK71 m = 5 und m = 7) | 120 Paare (Basisvektor, λ) | 0 |
| (D3) | V_0 ≠ 0 | **0** | **0** | 0 |
| (D4) | D_N ≠ 0, λ ≠ 0 | 20 | 120 Paare (Normalform, λ) | 0 |
| (E0) | \|Y\| = 2·dim K′ | 50 (HK71 m = 5, 6, 7, standard-3x2x2, standard-3x2x3); davon D_N ≠ 0 in 20 | 50 | 0 |
| (E1) | \|Y\| + 1 = 2·dim K′ | **0** | **0** | 0 |

(E0) wurde nur an D_N der Dimension 0 oder 1 geprüft: 3·1 ≤ 5 und 3·1 ≤ 7.

## 4. Befunde zur Wohldefiniertheit

Keine. π war in allen Normalformen wohldefiniert (der Kern von y ↦ j_y war sogar 0, weil dim J = m). In (D2) lag ℓ·h für h ∈ D_N immer in J, in (D3) wäre ℓ·v ∈ D_N und ℓ²·v ∈ J nötig; da V_0 überall 0 war, kam dieser Fall nicht vor.

## 5. Zusatz: Fälle, in denen (E1) und (D3) greifen könnten

Weil der Hauptlauf (D3) und (E1) gar nicht erreicht, habe ich zusätzlich Verfahren gebaut, die nicht in `gegenprobe.py` vorkommen. Sie gehören nicht zur geforderten Probe und sind nur ein Zusatz.

**Rang-1-Zerlegung** (`erkundung/s12-02/zusatz.py`): Ein Produkt mit α_t = x·yᵀ (Rang 1) wird durch (α_t + γ)·β_t·C_t und (−γ)·β_t·C_t ersetzt, mit γ = x·y′ᵀ oder γ = x′·yᵀ. Beide neuen Formen haben Rang 1. Aus einem Verfahren mit |Y| = 2·dim K′ entsteht so eines mit |Y| + 1 = 2·dim K′. Normalformen wie in `gegenprobe.py` (`rand_inv`, `change`, `scale`). Aufruf `python3 erkundung/s12-02/zusatz.py 3 4711 1203 3`, Ausgabe `erkundung/s12-02/zusatz-ausgabe-3-4711.txt`: 15 Verfahren (HK71 m = 5, 6, 7 und standard-3x2x2, standard-3x2x3, je zweimal mit einer und einmal mit zwei Rang-1-Zerlegungen), je 3 Normalformen, zusammen 45.

| Verfahren | m | r | dim K′ | \|Y\| | dim D | dim D_N | dim V_0 |
|---|---|---|---|---|---|---|---|
| HK71 m = 5 + 1 Rang-1-Zerlegung (zwei Varianten) | 5 | 26 | 11 | 21 | 1 | 0 bzw. 1 | 0 |
| HK71 m = 5 + 2 | 5 | 27 | 12 | 22 | 2 | 0 | 0 |
| HK71 m = 6 + 1 (zwei Varianten) | 6 | 31 | 13 | 25 | 1 | 0 | 0 |
| HK71 m = 6 + 2 | 6 | 32 | 14 | 26 | 2 | 0 | 0 |
| HK71 m = 7 + 1 (zwei Varianten) | 7 | 36 | 15 | 29 | 1 | 0 bzw. 1 | 0 |
| HK71 m = 7 + 2 | 7 | 37 | 16 | 30 | 2 | 0 | 0 |
| standard-3x2x2 + 1 (zwei Varianten) | 2 | 13 | 7 | 13 | 1 | 0 | 0 |
| standard-3x2x2 + 2 | 2 | 14 | 8 | 14 | 2 | 0 | 0 |
| standard-3x2x3 + 1 (zwei Varianten) | 3 | 19 | 10 | 19 | 1 | 0 | 0 |
| standard-3x2x3 + 2 | 3 | 20 | 11 | 20 | 2 | 0 | 0 |

Ergebnis: |Y| + 1 = 2·dim K′ in 30 Normalformen, davon D_N ≠ 0 in 6. (D1) bis (D4), (E0), (E1) ohne Verstoß; (D2) an 36, (D4) an 36 Paaren geprüft. V_0 war wieder überall 0, also (E1) wieder nur mit dim V_0 = 0 und (D3) an keinem Vektor.

**Zufallssuche** (`erkundung/s12-02/suche_v0.py`): zufällige Verfahren aus HK71 (m = 5, 6, 7), standard-3x2x1 bis 3x2x3 und lagrange-m1, -m2, mit zufällig vielen allgemeinen Zerlegungen (`split` aus `gegenprobe.py`) und Rang-1-Zerlegungen, je eine Normalform. Ausgegeben werden nur Fälle mit D_N ≠ 0 oder erfüllter Voraussetzung von (E0) oder (E1), unten eine Zählung aller Fälle.

| Lauf | Fälle | \|Y\| = 2·dim K′ | \|Y\| + 1 = 2·dim K′ | D_N ≠ 0 | V_0 ≠ 0 | Verstöße |
|---|---|---|---|---|---|---|
| `suche_v0.py 300 99 2` (`suche-ausgabe-300-99.txt`) | 299 | 26 | 24 | 16 | 0 | 0 |
| `suche_v0.py 1000 7 4` (`suche-ausgabe-1000-7-4.txt`) | 999 | 34 | 28 | 21 | 0 | 0 |

Auch hier kam V_0 ≠ 0 nicht vor. Die größte gefundene Dimension von D_N mit erfüllter Voraussetzung von (E0) war 1.

## 6. Grenzen der Probe

- Gerechnet wird nur über ℚ. Über Körpern positiver Charakteristik sagt die Probe nichts.
- (D3) ist an keinem einzigen Vektor geprüft, weil V_0 in allen 1 543 untersuchten Normalformen (150 + 45 + 299 + 999; je ein Fall der Suche fand keine Normalform mit (SC) und entfiel) gleich 0 war. (E1) ist nur in der Form „dim V_0 = 0 ≤ 1“ bestätigt.
- (D2) und (D4) sind nur an Räumen D_N der Dimension 1 geprüft.
- Beobachtung beim Programmieren, nicht geprüft: Setzt man die Definitionen ein, ist der zweite Teil von (D2), b_0·u − s = c·(π(h) + b_0·h), eine Umformung punktweiser Produkte, die für jedes h mit h, ℓ·h ∈ J gilt. Auf Y ist c = 0 (aus rk α_t = 1 und (SC) folgt b_i(t) = a_i(t)·b_0(t)), also folgt auch das Verschwinden auf Y. Ebenso folgt die Gleichung in (D3) durch Einsetzen der Formel aus (D2). Die rechnerische Bestätigung dieser Teile ist daher wenig aussagekräftig. Inhaltlich prüft die Rechnung bei (D2) vor allem u ∈ K′ und s ∈ K′, dazu (D1), (D4), (E0) und (E1).

## 7. Dateien und Aufrufe

| Datei | Inhalt |
|---|---|
| `erkundung/s12-02/aussagen.py` | Prüfprogramm, Hauptlauf |
| `erkundung/s12-02/ausgabe-10-20261130.txt` | Ausgabe Hauptlauf (`aussagen.py 10 20261130 1202 3`), etwa 19 s |
| `erkundung/s12-02/gegenprobe-ausgabe-10-20261130.txt` | Ausgabe von `gegenprobe.py` mit Vorgaben, zum Abgleich, etwa 22 s |
| `erkundung/s12-02/zusatz.py`, `zusatz-ausgabe-3-4711.txt` | Rang-1-Zerlegungen (`zusatz.py 3 4711 1203 3`), etwa 5 s |
| `erkundung/s12-02/suche_v0.py`, `suche-ausgabe-300-99.txt`, `suche-ausgabe-1000-7-4.txt` | Zufallssuche, je unter 1 min |

Alle Läufe einkernig, jeder deutlich unter 30 Minuten. Ein erster Lauf von `suche_v0.py` blieb in einer Endlosschleife hängen (Rang-1-Zerlegung an einem Verfahren ohne Produkt vom Rang 1) und wurde nach etwa 12 Minuten abgebrochen; der Fehler ist behoben, die Ausgabe stammt aus dem Lauf danach.

Python 3, nur Standardbibliothek. Kein Fremdmodell, kein Subagent.
