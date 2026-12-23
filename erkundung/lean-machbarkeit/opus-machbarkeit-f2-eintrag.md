Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Machbarkeit eines gemeinsamen F₂-Eintrags: R_F₂(⟨3,2,12⟩) ≥ 60 und R_F₂(⟨3,2,13⟩) ≥ 65

**Autor:** Claude Code (Opus). **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-machbarkeit-f2-eintrag.md` (Auftragsnummer `opus-machbarkeit-f2-eintrag`).

**Lesestand:** `main` bei `241f9fc8443616d0177ab9bffeadfb0af88422d1` (Merge von Pull Request #1979). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Die Datei selbst entstand in `b3e8568`. Ich habe keine Lean-Datei geschrieben oder gebaut.

**Belegarten.**
- *hergeleitet*: eigener Schluss in diesem Text.
- *nachgerechnet*: am Repo gezählt (Zeilen, Bytes, Commit-Daten) oder mit eigenem Lauf gemessen.
- *übernommen*: aus der genannten Quelle, nicht nachgeprüft.
- *geschätzt*: Schätzung ohne Beleg im engeren Sinn. Alle Zeilen- und Sitzungszahlen sind geschätzt, sofern nicht anders vermerkt.
- *vermutet*: nicht belegt.

Eine Kennzeichnung am Anfang eines Absatzes oder einer Tabelle gilt bis zur nächsten.

---

## Kurzantwort

1. **60 und 65 kosten in Lean eine Größenordnung mehr als 50 und 55** (geschätzt, Begründung in §1).
   - R_F₂(⟨3,2,12⟩) ≥ 60: etwa 20 bis 55 Formalisierungssitzungen, grob 17 000 bis 44 000 Zeilen. Fast alles davon ist C₁₂.
   - R_F₂(⟨3,2,13⟩) ≥ 65: zusätzlich etwa 50 bis 120 Formalisierungssitzungen, grob 40 000 bis 100 000 Zeilen. Fast alles davon ist der Zweig 13.3 mit θ ≥ 1.
   - Zum Vergleich (nachgerechnet): Die 50 kostete in Lean 7 Sitzungen und 5 721 Zeilen. Der eine E₁₁-Fall (11,21) kostete bisher 12 Sitzungen und 9 690 Zeilen und ist noch nicht fertig.
   - Für beide Zahlen liegt die Hülle schon in Lean: die Profillisten, die Rahmenbrücke bis m = 15, Lemma S, die Untergrenze 5m − 1 und die Obergrenze 5m. Es fehlen die Ausschlüsse der Restprofile.
2. **Die Programme sind der Engpass.** Ich habe die C₁₂-Programme einzeln gemessen (nachgerechnet, §2.1). Sie fallen in drei Klassen:
   - **Klasse I:** Prüfer unter etwa einer Sekunde. Sie gehen mit `decide +kernel` oder mit Zertifikaten wie `coord_certificates.py`.
   - **Klasse II:** Suchen in C++ von einigen Sekunden über 10⁵ bis 10⁷ Versuche.
   - **Klasse III:** Suchen ab 10⁸ Versuchen oder einigen Minuten.

   Klasse II und III lassen sich nach meiner Schätzung nicht direkt in den Kern übertragen. Dafür braucht es einen Umbau des Beweises (eine Handzählung statt der Suche, wie bei m = 10 und 11 schon geschehen) oder eine Zerlegung mit Symmetrie und Zertifikaten.
   - Die teuersten Programme bei C₁₂: die Grad-eins-Lifts von Nr. 2 (`tl_fast`, 126 Seeds), `search4orb-j1` in Nr. 4 (1,1·10⁸ Versuche) und die Suchen von Nr. 1, 3 und 4.
   - Die teuersten Programme bei 13.3: π′ = 3 mit 5,5·10⁸ Formen, π′ = 1 mit 2,4·10⁶ Rahmenmultimengen und die Register von π′ = 4 mit 3 955 Breitensignaturen.
3. **Mein Vorschlag für den Zuschnitt** (hergeleitet, §3): drei Fassungen.
   - **Fassung 1 jetzt:** 44/9, 50 und 55. Etwa 9 bis 18 Sitzungen bis zur Einreichung. Daran hängen nur der E₁₁-Rest und die laufende 44/9-Formalisierung.
   - **Fassung 2 später:** 60. Davor ein Pilot an einem C₁₂-Fall mit Tor. Mit Stufenablauf etwa 28 bis 65 Sitzungen.
   - **Fassung 3 danach:** 65, mit Stufenablauf etwa 55 bis 125 Sitzungen. Die 65 setzt die C₁₂-Fallbeweise voraus, über Satz P (der geerbte 59er hat Profil C₁₂). Die Reihenfolge 60 vor 65 ergibt sich also aus der Sache.
   - Alles zusammen (etwa 90 bis 210 Sitzungen) würde die fertigen Teile um Wochen bis Monate aufhalten. Das empfehle ich nicht.

   Ob Palomar einen Eintrag später erweitern lässt oder ob es dann zwei Einträge werden, weiß ich nicht. Die Entscheidung trifft Justus.

---

## 1. Frage 1: Kosten von 60 und 65 in Lean

### 1.0 Maßstab

**Nachgerechnet (Zeilen mit `wc -l`, Bytes mit `wc -c`, Sitzungen aus den Berichten und Commit-Daten):**

| Vorhaben | Pakete | Lean-Zeilen | Sitzungen | Zeilen je Sitzung |
|---|---|---|---|---|
| 50 ≤ R(10), Fables Weg | `paket-lemma-f`, `-kubik`, `-f2-rest`, `-a10`, `-rahmenbruecke`, `-k5-k7`, `-k6-k7` | 5 721 | 7 | ≈ 820 |
| A₁₁ (55 unter ¬E₁₁) | `paket-m11`, `-m11-rest` | 1 877 | 2 | ≈ 940 |
| E₁₁ (11,21), bisher | zehn Pakete `paket-e11*` | 9 690 | 12 (21. bis 23.12.) | ≈ 810 |

**Nachgerechnet:** Verhältnis von Lean-Bytes zu Prosa-Bytes.
- Fables Architektur (37 kB) gegen die sieben Pakete der 50 (256 kB): 6,9.
- Astras und Dots E₁₁-Texte (65 kB) gegen die E₁₁-Pakete (508 kB): bisher 7,8. Geschätzt am Ende 10 bis 12, weil Astra §5 (Rang eins) und §6 (u ≤ 1) noch fehlen (Auftrag `opus-lean-e11-festigkeit`).
- Die Lean-Dateien haben im Mittel 52 Bytes je Zeile.

**Übernommen** aus `opus-machbarkeit-a9-plus-zwei.md`: 500 bis 900 neue Zeilen je Sitzung. Das bestätigen die drei Zeilen der Tabelle.

**Hergeleitet:** E₁₁ ist der beste Maßstab für die Restprofile bei 12 und 13. Es ist ein Fall nach Astras Muster (Paarliste, Hilfstupel, Programmteile), und C₁₂ hat dieselbe Bauart. Vorbehalt V1 der Gegenlesung #1974 sagt sogar: Ein C₁₂-Teilfall schließt mit demselben Beweismuster wie E₁₁ §§3–5.

### 1.1 Was schon in Lean vorhanden ist

**Nachgerechnet** (Satzköpfe gelesen; ob sie bauen, übernehme ich aus den Berichten und den Actions-Läufen, die dort genannt sind):

| Baustein | Fundstelle | für 60 | für 65 |
|---|---|---|---|
| Untergrenze 5m − 1 | B-040 im Hauptbaum, `rank_three_two_yang_plus_one`; auch `binary_slope` (39m ≤ 8r) in `paket-kubik` | 59 | 64 |
| Obergrenze 5m | Hopcroft–Kerr, B-043, Hauptbaum | 60 | 65 |
| Profilliste | `binary_rest_profile_twelve`, `binary_rest_profile_thirteen` (`paket-f2-rest`, Z. 165, 175) | A₁₂, C₁₂ | 13.1, 13.2, 13.3, 13.5, 13.7 |
| Rahmenbrücke K3/K4 | `binary_rest_profile_omega` für 10 ≤ m ≤ 15 (`paket-rahmenbruecke`) | ja | ja |
| Lemma F, 6n ≤ dim S | `paket-lemma-f` | ja | ja |
| Lemma S | `lemmaS` (`paket-k5-k7/K5Restrict.lean`, Z. 415), für jede Einschränkung | ja | ja |
| kleinere Ränge | `five_mul_le_rank` (k ≤ 9), `ten_rank_ge_50`; 55 nur als `eleven_rank_of_noE11` | 45, 50 | 45, 50, (55, 60) |
| Fables Satz 3, kombinatorisch | `paket-a10`, `paket-m11`, `paket-m11-rest` (Dreiecksverbot, Achterzeilen, `eleven_not_A11`) | Muster für A₁₂ | Muster für A₁₃ |
| E₁₁-Maschine | `paket-e11*` (Rahmen, CrossY, Sieben-Punkt-Zerlegung, Quadrik, Rang drei) | Muster für C₁₂-Hebel | – |
| R(⟨3,2,2⟩) = 11 | nur ≥ 10 in Lean (übernommen, #1974, K5e) | an einer Stelle gebraucht | – |

**Hergeleitet.** Die Hülle ist in beiden Fällen fast fertig. Es fehlen die Abschriften `twelve_omega_rval` und `thirteen_omega_rval` nach dem Muster `eleven_omega_rval` und die Endsätze. Das sind 200 bis 400 Zeilen je Breite (geschätzt). Alles Teure steckt in den Ausschlüssen der Restprofile.

### 1.2 R_F₂(⟨3,2,12⟩) ≥ 60

Gliederung nach der Gegenlesung #1974 (`a10-a12/opus-gegenlesung-m12-ohne-e11.md`, übernommen): K0–K3 Hülle, K4 A₁₂, K5a–g C₁₂.

| Baustein | Prosa | Programme | Zeilen | Sitzungen | Bemerkung |
|---|---|---|---|---|---|
| Hülle (K0–K3) | – | – | 200–400 | ½ | §1.1 |
| A₁₂, Weg (a): Fables Satz 3 | FB §§3–6 | – | 800–2 000 | 1–3 | Er braucht S1 und S2 mit R(11) = 55 (übernommen, #1974 K4a). In einem Bündel mit der 55 ist das kein Nachteil, weil die 55 dann ohnehin in Lean steht. FB §9.3 sagt dazu „keine Mehrkosten, sobald m = 11 steht“ (übernommen). Ob die kombinatorische Tabelle bei 13 Rang-zwei-Stellen neue Zeilen braucht, ist offen (vermutet: wenige). |
| A₁₂, Weg (b): Astra AS §§3–6 | 112 Zeilen, dicht | `test.py`, `rahmen.py 16` (78 s Python) | 2 000–4 000 | 3–5 | Er ist ohne die 55 und wiederverwendbar für A₁₃ (Abstieg bis 13). Der Rahmentest muss umgebaut oder zerlegt werden (§2). |
| C₁₂, Rahmen: Paarliste und k = 10 | Astra e11-c12 §§1–3 | `test.py` | 1 000–2 500 | 1–3 | Er läuft parallel zu den E₁₁-Paketen. Diese sind auf m = 11 festgelegt und müssen für m = 12 neu gefasst werden. |
| C₁₂, Hebel §3, §5 und Helium-Reste | `chatgpt-c12-f2-e11-hebel`, `antigravity-c12-reste` | zwei Prüfer (0,2 s; Python) | 3 000–6 000 | 4–8 | E₁₁-Methode (V1). Was aus `paket-e11*` übertragbar ist, hängt davon ab, ob die Sätze dort m-frei formuliert sind (nicht geprüft). |
| C₁₂, Nr. 5–8 | Restfälle, Nr.-7-Berichte, Nr. 8 | Klasse I außer `iia_normalformen` (37 s) | 4 000–9 000 | 5–11 | Handrechnungen und kleine Prüfer |
| C₁₂, Nr. 1, 3 und 4 | Nr. 1 (fünf Berichte), Rest 3, singuläre Projektion, j1-Lauf | Klasse II und III | 5 000–14 000 | 6–17 | Ohne Umbau nicht kernfähig (§2) |
| C₁₂, Nr. 2 (Lifts) | gemeinsamer Lift, Atomreste, Grad zwei | `tl_fast` (126 Seeds), `projection`, `trio`, `lift` | 3 000–10 000 | 4–12 | Der teuerste Fall. Den Projektionsschritt hat bisher niemand unabhängig nachgebaut (V2 in #1974). |
| **Summe 60** (mit Weg (a)) | | | **≈ 17 000–44 000** | **≈ 21–54** | dazu ein Pilot (§3) und die Prosa-Arbeit für Umbauten |

**Gegenprobe über Bytes (nachgerechnet, dann geschätzt).** Die 19 C₁₂-Berichte und AS haben zusammen 343 kB Prosa und 9 156 Zeilen Programme. Ich nehme an, dass die Hälfte bis vier Fünftel der Prosa Beweis ist (der Rest sind Tabellen, Lagebeschreibung und Programmbeschreibung). Mit dem Faktor 7 bis 12 aus §1.0 ergeben sich 1,2 bis 3,3 MB Lean, also etwa 23 000 bis 63 000 Zeilen. Das liegt etwas über der Tabelle, aber in derselben Größenordnung. Ich halte die Tabelle für die bessere Schätzung, weil sie die Fälle einzeln bewertet.

**Risiko (hergeleitet).** Hoch.
- Die Fälle Nr. 1–8 sind Prosa mit Programmen. Die Gegenlesungen haben vor allem Eingänge und Abhängigkeiten geprüft. „Die Richtigkeit der Fallbeweise selbst habe ich nicht geprüft“ (übernommen, #1974, K5).
- Bei E₁₁ hat die Formalisierung schon eine Rahmenfrage aufgeworfen (`opus-lean-e11-rahmenfrage.md`). Mit ähnlichen Funden ist bei C₁₂ zu rechnen.

### 1.3 R_F₂(⟨3,2,13⟩) ≥ 65

Gliederung nach `lage-n2m.md` §3 und `fable-beweisarchitektur-m13.md` §1 (übernommen).

| Baustein | Prosa | Programme | Zeilen | Sitzungen |
|---|---|---|---|---|
| Hülle | – | – | 200–400 | ½ |
| 13.5 und 13.7: 2g ≤ d + e | `char2-allgemein/chatgpt-m15-frobenius-koszul.md` §§1–2 | – | 400–1 000 | ½–1 |
| 13.1, 13.2, θ = 0: straffe Kette, Abstieg 8 ≤ m ≤ 13, Rahmentest S ≤ 17, A₁₃-Restfall | SK, `opus-moonshot-a13-f2`, `chatgpt-a13-restfall` | `marked.cpp`, `rahmen-audit.cpp`, Restfall 208 → 58 → 5 | 3 000–6 000 (ohne Weg (b) aus 1.2: dazu 2 000–4 000) | 4–8 |
| 13.3, Gerüst: Produktspann, θ, π′, Paarzahl β ≥ 20, Satz P (Punktdirektheit), Atlas ohne die 55 | Fable-Architektur §§3–6, SK §2, PD, Atlas | `spann.py`, `pvcheck.py` u. a. | 5 000–10 000 | 6–12 |
| 13.3, π′ = 1 | `pi-eins`, `pi-eins-rest` | 2,4·10⁶ Rahmenmultimengen; 2 502 Programmzeilen | 6 000–15 000 | 8–18 |
| 13.3, π′ = 2 | `pi-zwei`, `-rest`, `-schluss` | 2 min 33 s und kleiner | 5 000–12 000 | 6–15 |
| 13.3, π′ = 3 | D3, Nebentupel, (1,1,1), (0,1,1) samt Hebung, (0,0,1) über den 60er-Quotienten, Registerregeln, Lemma D | bis 5,5·10⁸ Formen (111), 3 min 52 s (D3) | 10 000–25 000 | 12–30 |
| 13.3, π′ = 4 | PV, TZ, Fable-Rest, K14, E13, K13, F5 | 3 955 Signaturen, 262 143 Formen (K13), 4 min 33 s (PV) | 10 000–25 000 | 12–30 |
| 13.3, π′ = 5 | (Opus #1899, übernommen aus der Lage) | – | 1 000–3 000 | 1–4 |
| **Summe 65 ohne C₁₂** | | | **≈ 41 000–98 000** | **≈ 50–119** |
| C₁₂-Fallbeweise | über Satz P (§1.2) | | wie in 1.2 | wie in 1.2 |

**Nachgerechnet.** Die 26 Berichte der Kette haben 727 kB Prosa und etwa 15 000 Programmzeilen. Dazu kommen drei weitere Berichte (83 kB), bei denen ich nicht geklärt habe, ob sie im Endweg stehen: `stationaritaet`, `kappa-zehn` und `dambrosio-transfer`. Die Gegenprobe über Bytes wie in 1.2 gibt 49 000 bis 134 000 Zeilen.

**Hergeleitet: Die 65 braucht C₁₂, nicht die 60.** Satz P (`chatgpt-13-3-punktdirektheit.md`) vererbt bei f(U) = 2 einen 59er für ⟨3,2,12⟩, und der gehört nur zu C₁₂. Dann schließen die C₁₂-Fallbeweise (übernommen, #1942 Punkte 4–8). In Lean heißt das: Die C₁₂-Fälle müssen als Satz über jeden binären 59er mit Profil C₁₂ vorliegen. Genau das braucht auch die 60. Wer die 65 will, baut also den teuersten Teil der 60 ohnehin. Umgekehrt gilt (vermutet): Steht die 60 in Lean, dann steht R(k) = 5k für alle k ≤ 12. Dann könnte Fables Satz 3 auch 13.1 und 13.2 billig erledigen, wie A₁₂ in Weg (a). Das spart den Teil 4–8 der Tabelle zum Teil. Ich habe das nicht geprüft.

**Risiko (hergeleitet).** Sehr hoch.
- Der Baum ist breit: π′ = 1 bis 5, jeweils mit Registern, Klassen und Modellen.
- Den größten Teil hat Dot geschrieben. Die Gegenlesungen bestätigen die Zahlen mit eigenen Programmen (übernommen). Sie bilden aber die Suchen nach und beweisen nicht deren Vollständigkeit von Hand.
- Ein Formalisierer muss für jede Suche zeigen, dass sie alle Fälle erfasst. Das ist der eigentliche Aufwand.

---

## 2. Frage 2: Wie die Suchprogramme nach Lean kommen

### 2.1 Messung der C₁₂-Programme

**Nachgerechnet.** Ich habe jedes Programm einzeln in einem Arbeitsverzeichnis außerhalb des Repos gemessen. Dabei liefen g++ 13 mit `-O3` und Python 3, auf vier Kernen, mit Wanduhr. Ausgabe und Skript liegen nicht im Repo (eine Lieferdatei). Die Zeilen zeigen die letzte Ausgabezeile des Programms, gekürzt.

| Programm | Fall | Zeit | Umfang laut Ausgabe | Klasse |
|---|---|---|---|---|
| `c12-e11-hebel-pruefer.py` | Hebel | 0,2 s | 79 052 Prüfungen | I |
| `restfaelle/pruefer.py`, `l0-reste/pruefer.py`, `lemma-b`, `nr7-iia3` | Nr. 1, 5–7 | 0,1–0,4 s | – | I |
| `nr1-rest/h3` | Nr. 1 | 0,2 s | 18 392 Versuche | I |
| `verify_nr8.py`, `verify_nr7_r3.py` | Nr. 7, 8 | 0,1–0,2 s | 9 Kombinationen | I |
| Opus Nr. 7: `a1_*`, `iia_projektion*`, `iia_rahmen*` | Nr. 7 | 0,0–5,5 s | – | I |
| `iia_normalformen.py` | Nr. 7 | 37,2 s | Bahnen zu 1 344 | II |
| `nr2-grad2/verify.py` | Nr. 2 | 3,7 s | 4 096 Tupel | I–II |
| `codex-astra-c12-rest3/search`, `lift` | Nr. 3 | 9,1 s; 1,5 s | 476 595 Versuche | II |
| `singulaere-projektion/search`, `search4orb full` | Nr. 4 | 9,7 s; 4,0 s | 1,07·10⁶; 2,1·10⁷ Versuche (33 933 reguläre) | II |
| `opus-c12-j1-lauf/search4orb-j1 full` | Nr. 4 | 30,2 s | **1,09·10⁸ Versuche** (175 533 reguläre) | III |
| `nr1-luecke/pruefer`, `nr1-drei-rahmen/pruefer` | Nr. 1 | 7,5 s; 7,2 s | – | II |
| `nr1-rest/projection` | Nr. 1 | 10,3 s | 1,7·10⁶ Versuche | II |
| `gemeinsamer-lift/projection`, `lift` | Nr. 2 | 7,2 s; 2,1 s | – | II |
| `atomreste/trio`, `zwei` | Nr. 2 | 7,9 s; 7,5 s | – | II |
| `atomreste/tl_fast`, 126 Seeds in 6 Teilen | Nr. 2 | 39 s Wanduhr auf 4 Kernen | höchstens 19 Kandidaten, Rang 10 | III |
| `opus-nachbau-c12-lifts --full` (unabhängiger Nachbau) | Nr. 2 | 1 066 s (übernommen, #1974) | – | III |

Zwei Läufe brachen sofort ab (`codex-astra-*/test.py` und `c12_reste_check.py`). Sie erwarten den Repo-Baum als Umgebung, den mein Messskript nicht nachbaut. Laut #1974 laufen sie in 3 s bzw. innerhalb von 168 s für den ganzen Teil c12b (übernommen).

**Übernommen** (Lauf-Dateien des Begleitchats unter `moonshots/3213-fanokern/`), die größten Rechnungen bei 13:

| Bericht | Laufzeit (`run.sh`) | Umfang |
|---|---|---|
| `pi-drei-eins-eins-eins` | 110 s | 5,5·10⁸ Formen im f-Test, 2,1·10⁷ konsistente |
| `pi-drei` (D3) | 3 min 52 s | – |
| `pi-vier` (PV) | 4 min 33 s | – |
| `pi-zwei` | 2 min 33 s | – |
| `pi-drei-nebentupel` | 277 s | – |
| `pi-eins` | – | 2 370 816 Rahmenmultimengen |
| `klasse-dreizehn-schnitt` (K13) | 9 s | 262 143 Formen (18 Bit) |
| `fable-13-3-rest` | – | 3 955 Breitensignaturen, 71 Zeilen |

### 2.2 Drei Wege nach Lean

**(a) `decide +kernel` über einen Prüfer in Lean.** Man schreibt den Prüfer als Lean-Funktion, die einen `Bool` liefert, auf Bitmasken über `Nat`, und beweist einmal, dass er korrekt ist. Die Rechnung macht dann der Kern.
- *Vorbild (übernommen, Hauptbaum):* `binary18_check` in `PappusBinary18.lean` prüft die Brent-Gleichungen eines binären 89ers für ⟨3,2,18⟩ mit `decide +kernel` und `maxHeartbeats 64000000`. Das sind etwa 10⁶ Bitoperationen (geschätzt: 11 664 Gleichungen mit je 89 Termen).
- *Schätzung:* Der Kern rechnet etwa 10³- bis 10⁴-mal langsamer als übersetztes C++. Eine C++-Sekunde entspricht dann grob 15 Minuten bis 3 Stunden im Kern, ein Programm der Klasse II (etwa 10 s) also 3 bis 30 Stunden. Ein Actions-Job darf nach meinem Kenntnisstand höchstens 6 Stunden laufen. Das ist alles nicht gemessen.
- Für Klasse I geht das: Python unter einer Sekunde sind höchstens etwa 10⁶ Operationen.
- Für Klasse II nur mit Teilung in viele Sätze (Matrix-Jobs in Actions) und mit Symmetrie.
- Für Klasse III nicht ohne Umbau.
- `native_decide` und Löser-Zertifikate, die `Lean.ofReduceBool` brauchen, scheiden aus. Das Protokoll verbietet `native_decide`, und das Werkzeug fügt ein Axiom hinzu. Dass `bv_decide` auf `ofReduceBool` beruht, ist mein Kenntnisstand, im Repo nicht nachgeprüft.

**(b) Zertifikate.**
- *Positive Aussagen* sind billig: Rang ≥ k, Zugehörigkeit zu einem Spann, eine Identität. Ein externes Programm liefert den Zeugen, Lean prüft ihn mit `decide` oder `linear_combination`.
  - Vorbild (übernommen): `paket-e11-quadrik/coord_certificates.py`. Lean prüft dort 18 Identitäten je Lage als `linear_combination` mit F₂-Zertifikat.
- *Negative Aussagen* wie „keine Belegung besteht“ brauchen ein Überdeckungszertifikat. Das ist ein Suchbaum, der an jedem Blatt einen Grund nennt, und Lean muss zeigen, dass der Baum alle Fälle erfasst.
  - Die Größe wächst mit der Zahl der Blätter. Bei `search4orb-j1` sind das bis zu 175 533 reguläre Lagen. Bei je etwa 1 kB Grund sind das rund 100 MB, für den Kern zu viel (geschätzt).
  - Für Klasse II geht es nur nach einer Reduktion durch Symmetrie, etwa unter GL₃(F₂) und den Farbvertauschungen.

**(c) Umbau des Beweises.** Die Suche wird durch einen Struktursatz mit Handbeweis ersetzt. Danach bleibt nur ein kleiner `decide`.
- *Vorbilder (übernommen):*
  - Bei m = 10 ersetzt `card_add_two_le_groups` Fables Aufzählung K8. Das waren bis zu 979 776 Multimengen in 12 s Python. In Lean ist es ein Handbeweis mit `decide +kernel` nur über die Fano-Tabelle (`paket-a10`, `versuche/V-A10-LEAN-f2-restprofile.md`).
  - Bei m = 11 ersetzt `eightCore` Fables Achterzeilen (`paket-m11`).
  - Bei 13.3 ersetzt Opus' Satz B die Suche für d = 1 durch eine Zählung (#1917).
  - Die Zählgegenlesung #1924 zeigt: Die Klassen 1–6, 8, 11, 12 und 14 von π′ = 4 fallen schon durch Zählen.
- *Kosten:* neue Prosa und eine Gegenlesung vor der Lean-Arbeit. Dafür wird der Lean-Teil oft kürzer als der Prüfer.
- *Gescheitert ist SAT (übernommen, `versuche/V-O133-gleichheitsfaelle-sat.md`):* Rangbedingungen sind für den Löser teuer, und für Lean bräche der Weg ohnehin am Axiom.

### 2.3 Empfehlung je Klasse

**Hergeleitet:**

| Klasse | Programme (Auswahl) | Weg | Kosten je Programm |
|---|---|---|---|
| I | Hebel-Prüfer, Restfälle, l0-Reste, Lemma B, Nr. 7 (außer Normalformen), Nr. 8, `h3`, Grad zwei | (a) oder (b) direkt | 100–500 Zeilen |
| II | Nr. 1 (`projection`, `pruefer` ×2), Nr. 3 (`search`, `lift`), Nr. 4 (`search`, `search4orb`), Nr. 2 (`projection`, `trio`, `zwei`, `lift`), `iia_normalformen`; bei 13: K13, π′ = 4-Register, Rahmentests | (c), falls eine Zählung erkennbar ist, sonst (b) nach Symmetriereduktion | 500–3 000 Zeilen, dazu Prosa |
| III | `tl_fast` (Nr. 2), `search4orb-j1` (Nr. 4); bei 13: π′ = 3 (1,1,1) mit 5,5·10⁸ Formen, π′ = 1 mit 2,4·10⁶ Multimengen | (c), unbedingt | offen; ohne Umbau nicht planbar |

**Die teuersten zuerst (hergeleitet aus §2.1):**
1. C₁₂ Nr. 2, Grad-eins-Lifts (`tl_fast`, 126 Seeds). Nicht unabhängig nachgebaut im Projektionsschritt (V2).
2. C₁₂ Nr. 4, `search4orb-j1` mit 1,1·10⁸ Versuchen.
3. 13.3 π′ = 3, Nebentupel (1,1,1) mit dem f-Test über 5,5·10⁸ Formen.
4. 13.3 π′ = 1, Rest (2 502 Programmzeilen, 2,4·10⁶ Rahmenmultimengen).
5. 13.3 π′ = 4, Register (3 955 Signaturen) und K13 (262 143 Formen).
6. C₁₂ Nr. 1, 3 und 4, Suchen über 10⁵ bis 10⁷ Versuche.

---

## 3. Frage 3: Zuschnitt und Zeitachse

### 3.1 Möglichkeiten

| Zuschnitt | Sitzungen bis zur Einreichung | Risiko | Bemerkung |
|---|---|---|---|
| **(A) Fassung 1: 44/9, 50, 55** | 9–18 | mittel | Die 50 steht als Lean-E (#1859). Für die 55 fehlt der E₁₁-Rest: Festigkeit, Astra §5 Rang eins, §6 u ≤ 1. Geschätzt 3–8 Sitzungen, der Auftrag `opus-lean-e11-festigkeit` läuft. 44/9: Auftrag `opus-lean-kopplungspreis` läuft, geschätzt 1–3 Sitzungen. Laut #1977 hat er etwa den Umfang von `BinaryFrameBridge.lean` (320 Zeilen) und braucht dazu die Portierung von `paket-lemma-f` (übernommen). Gemeinsame Aussagen-Datei 1 Sitzung, Stufenablauf 4–6 wie bei A₉ (übernommen, `opus-machbarkeit-a9-plus-zwei.md`). |
| (B) alles zusammen: 44/9, 50, 55, 60, 65 | etwa 90–210 | sehr hoch | Die fertigen Teile warten Wochen bis Monate auf 13.3. |
| **(C) gestuft: (A), dann 60, dann 65** | (A) wie oben; 60: 28–65 (mit Pilot und Stufenablauf); 65: 55–125 (mit Stufenablauf) | (A) mittel, 60 hoch, 65 sehr hoch | Die Reihenfolge folgt aus §1.3: Die 65 braucht die C₁₂-Fälle. |
| (D) (A) und A₁₂ als bedingter Satz („60, falls C₁₂ leer“) | (A) + 1–3 | wie (A) | Als Zwischenziel in der Erkundung brauchbar. Einreichbar ist es nach meinem Verständnis nicht, weil es keinen Rang festlegt. |

(Hergeleitet aus §§1–2. Die Sitzungszahlen sind geschätzt.)

### 3.2 Zeitachse für (C)

**Hergeleitet. Das Tempo** (nachgerechnet aus Commit-Daten): Die zwölf E₁₁-Sitzungen liefen vom 21. bis 23.12., also etwa vier je Tag. Mit diesem Tempo hieße das, ohne Wartezeit für Gegenlesungen und Merges:

| Abschnitt | Inhalt | Sitzungen | bei 4 je Tag |
|---|---|---|---|
| 1 | E₁₁-Rest, 44/9, Endsätze, Aussagen-Datei | 5–12 | 2–3 Tage |
| 2 | Stufenablauf für Fassung 1 (Portierung, Abgleich, Literaturwache, Schlusslauf) | 4–6 | 1–2 Tage, dazu die Wartezeit auf Justus |
| 3 | **Pilot und Tor:** ein C₁₂-Fall der Klasse I ganz (Vorschlag: Nr. 8 oder Nr. 7) und ein Fall der Klasse II (Vorschlag: Nr. 3) nach Weg (c) oder (b). Ziel: Zeilen je Fall und Kerntauglichkeit messen. | 3–5 | 1 Tag |
| 4 | Umbau-Prosa für Klasse II/III bei C₁₂ (Nr. 2, Nr. 4) mit Gegenlesung | parallel zu 5 | – |
| 5 | C₁₂ ganz, A₁₂ (Weg (a)), Hülle 60 | 21–54 | 1–2 Wochen |
| 6 | Stufenablauf für Fassung 2 | 4–6 | – |
| 7 | 13.3: Gerüst, dann π′ = 1 bis 5, 2g ≤ d + e, straffe Kette | 50–119 | 2–5 Wochen |
| 8 | Stufenablauf für Fassung 3 | 4–6 | – |

**Hergeleitet. Tor nach Abschnitt 3:**
- Kostet der Pilotfall der Klasse II mehr als etwa 5 Sitzungen, oder lässt er sich weder umbauen noch zertifizieren, dann sind die Spannen für 60 und 65 nach oben zu korrigieren. Dann ist zu prüfen, ob sich Fassung 2 lohnt.
- Kostet er weniger als 2 Sitzungen, dann liegt die untere Hälfte der Spannen nahe.

### 3.3 Empfehlung

**Hergeleitet.**
1. **Fassung 1 (44/9, 50, 55) als gemeinsamer F₂-Eintrag, sobald E₁₁ in Lean steht.** Sie ist in wenigen Tagen erreichbar und hängt an keinem Suchprogramm. E₁₁ hat in Lean Programmteile (§5: 117 Paare, 48 Pfadebenen; §6: 651 und 1 834 Flachs, übernommen aus `opus-lean-e11-quadrik.md`). Die sind schon als Zertifikatszuschnitt vorgesehen.
2. **Die 60 erst nach dem Pilot (Abschnitt 3).** A₁₂ über Fables Satz 3 ist billig, sobald die 55 steht. Die Entkopplung der 60 von E₁₁ (#1974) braucht der Lean-Weg also nicht.
3. **Die 65 erst nach der 60.** Sie braucht die C₁₂-Fälle ohnehin, über Satz P. Vorher lohnt sich ein Umbau der großen Suchen bei 13.3 in Prosa, vor allem π′ = 1 und π′ = 3 (1,1,1). Die Zählgegenlesung #1924 zeigt bei π′ = 4, dass solche Umbauten Klassen ganz ohne Suche leeren.
4. **Formulierung mit m als Parameter**, wo es billig ist: Rahmen der Paarliste, Hebel, Satz-3-Tabelle. Die E₁₁-Pakete sind auf m = 11 festgelegt (vermutet aus den Paketnamen und Satzköpfen; nicht vollständig geprüft). Für C₁₂ sind sie dann neu zu fassen.

Die Entscheidung über Zuschnitt und Einreichung trifft Justus.

---

## Gelesen, Offenlegung, Verbrauch

**Gelesen.**
- `CLAUDE.md` (eingeblendet) und der Auftrag.
- Ganz: `erkundung/lage-n2m.md`, `lean-machbarkeit/opus-machbarkeit-f2-kette.md`, `a10-a12/opus-gegenlesung-m12-ohne-e11.md` samt `run.sh` und `nachlauf.txt`.
- In Teilen:
  - `erkundung/stand.yml` (`r-3210` bis `r-3213` und die F₂-Einträge);
  - die Kurzfassungen von `opus-lean-k5-k7`, `-k6-k7`, `-a10`, `-m11`, `-m11-rest`, `-rahmenbruecke` und `-lemma-f`;
  - `opus-lean-e11-quadrik.md` (Zertifikate) und `auftrag-opus-lean-e11-festigkeit.md`, `auftrag-opus-lean-kopplungspreis.md`;
  - `fable-beweisarchitektur.md` §§7–9, `fable-beweisarchitektur-m13.md` (Kurzantwort, §§0–1), `fable-13-3-rest.md` (Kurzantwort), `opus-moonshot-a13-f2.md` (Kurzergebnis), `chatgpt-straffe-kette-13-3.md` (Teil 1, §2.1);
  - `opus-gegenlesung-ohne-fuenfundfuenfzig-und-sechzig.md` (Übersicht, Tabelle in §8);
  - `moonshots/3213-fanokern/begleitchat-lesenotiz.md` (Einträge ab #1917 und ab #1974) und die Lauf-Dateien `begleitchat-lauf-13-3-*.txt` (Zeiten und Umfänge).
- Lean, Satzköpfe: `BinaryRestProfiles.lean` (`binary_rest_profile*`), `K5Restrict.lean` (`lemmaS`, `five_mul_le_rank`), `K7Rel.lean`, `K7Lines.lean`, `M11Rest.lean`, `BinaryKubik.lean`, `PappusBinary18.lean` (Hauptbaum).
- `versuche/`: die Liste, dazu `V-A10-LEAN-f2-restprofile.md`, `V-K57-LEAN-k5-k7.md`, `V-RB-LEAN-rahmenbruecke.md` (Stellen zu `decide`) und `V-O133-gleichheitsfaelle-sat.md`. Einen Ansatz habe ich nicht begonnen, also auch keinen gescheiterten abzulegen.
- `PROTOKOLL.md` nur per Textsuche (`native_decide`). `STATUS.md`, `LOG.md`, `pruefvermerke/` und `archiv/` habe ich nicht gelesen. Der Auftrag braucht sie nicht.

**Zählungen (nachgerechnet).** Zeilen und Bytes mit `wc` über die genannten Dateien. Prosa der C₁₂-Kette: die 19 Berichte aus §1.2 und AS. Prosa der Kette bei 13: die 26 Berichte aus §1.3 einschließlich `opus-moonshot-a13-f2` und `chatgpt-a13-restfall`. Programme: `.py`, `.cpp`, `.c`, `.js`, `.cjs` in den zugehörigen Ordnern. Die Auswahl, welche Berichte zum Endweg gehören, ist meine Lesung der Lage und der Lesenotiz (hergeleitet). Sie kann einzelne Berichte zu viel oder zu wenig enthalten.

**Offenlegung.**
- Die Lean-Berichte zu m = 10 und 11, die E₁₁-Berichte, #1974 und mehrere Gegenlesungen bei 13 stammen vom selben Modell wie ich. Ihre Zahlen habe ich als übernommen gekennzeichnet, ihre Urteile nicht als Beleg benutzt.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

**Verbrauch.**
- Zwei Rechenblöcke, beide unter 30 Minuten:
  1. ein erster Messlauf, der nach Sekunden ohne Ergebnis endete, weil `/usr/bin/time` im Container fehlt;
  2. der Messlauf aus §2.1, etwa 5 Minuten.
- Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.
