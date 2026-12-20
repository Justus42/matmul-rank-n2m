Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot A₁₃ über F₂ mit Astras Abstieg

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-moonshot-a13-f2.md](auftrag-opus-moonshot-a13-f2.md), Auftragsnummer `opus-moonshot-a13-f2`.

**Lesestand:** `1f642f004994f73ed8d90c8ad8e3da7748fcebc0` (Merge von PR #1723). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Die Datei selbst entstand in `7f7f8c9eb0b2a965e2ecd0a2bc07cdc1e59836fd` auf dem Seitenzweig.

**Belegarten.** *hergeleitet*: eigener Schluss in diesem Text. *nachgerechnet*: mit eigenem Programm gezählt oder eine fremde Herleitung Schritt für Schritt nachvollzogen. *übernommen*: aus der genannten Quelle, nicht nachgeprüft. Die Kennzeichnung am Absatzanfang gilt bis zur nächsten.

**Verbrauch.** Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: `rahmen.py` reduziert 43 s, `rahmen.py --full` unter 15 min (nicht genau gemessen), alle anderen Programme unter 10 s. Astras `test.py` einmal neu ausgeführt, Ausgabe zeichengleich mit dem abgelegten `run.log`.

**Gelesen.** [codex-astra-a11-a12-f2.md](codex-astra-a11-a12-f2.md) ganz mit `test.py`; [antigravity-gegenlesung-a11-a12.md](antigravity-gegenlesung-a11-a12.md) Teil 2; meine [opus-gegenlesung-m11.md](opus-gegenlesung-m11.md) Teil 1b; [opus-c12-resttest.md](opus-c12-resttest.md) Kopf und `kriterium.py`; `chatgpt-restprofile-9-11.md` §0; [chatgpt-3213-binaer-14er-fanokern.md](../moonshots/chatgpt-3213-binaer-14er-fanokern.md) §§1–4 (die Datei liegt unter `erkundung/moonshots/`, nicht im Unterordner `3213-fanokern/`, wie der Auftrag schreibt); aus `3213-fanokern/` die Lesenotiz, `auftrag-chatgpt-rand25-luecke.md` und den Abschnitt zu Bericht 1 in `opus-gegenlesung-fanokette.md`; alle Dateien unter `versuche/` nach Namen, `V-A11-A12-farbrang.md` ganz.

**Programme** in [opus-moonshot-a13-f2/](opus-moonshot-a13-f2/), Python 3.10+, nur Standardbibliothek, alles über [run.sh](opus-moonshot-a13-f2/run.sh):
- [ungleichungen.py](opus-moonshot-a13-f2/ungleichungen.py): alle Zählfälle (r_c, l, e_c, b, S) für 8 ≤ m ≤ 13, k ≤ 14 und zum Vergleich für m ≤ 16, k ≤ 17;
- [rahmen.py](opus-moonshot-a13-f2/rahmen.py): eigene Neufassung von Astras Rahmentest für alle Budgets S = 14 bis 17, mit und ohne Farb-/GL₂-Reduktion;
- [kontrolle.py](opus-moonshot-a13-f2/kontrolle.py): alle Zwischengrößen an den echten binären Verfahren der Länge 5m − 1 für m = 16, 17, 18, mit Abstieg, falls er greift;
- [rest_b1.py](opus-moonshot-a13-f2/rest_b1.py): kombinatorischer Test für den Restfall (gescheitert, siehe [V-A13-b1-rahmentest.md](../../versuche/V-A13-b1-rahmentest.md)).

---

## Kurzergebnis

**Hergeleitet und nachgerechnet, bedingt auf die Eingänge von Astra §§1–2 bei m = 13.** Der Abstieg lässt sich auf 8 ≤ m ≤ 13, m + 1 ≤ k ≤ 14 verlängern. Er schließt A₁₃ über F₂ bis auf **einen** Restfall aus:

- Der weggefallene Schluss „b ≤ 2 aus k ≤ 13“ wird durch die Zählung 7b ≤ S ≤ 3k − D ersetzt. Sie ist schärfer als die Rangsummen 11 und 14 und erledigt alle Hilfsfälle k > m + 1 bis m = 13 auf einen Schlag (§1.3).
- Im Hauptfall b = 2 ist das Budget S ≤ 17. Der Rahmentest gibt dort höchstens M = 12, nötig sind 14 (§2). **Die Vermutung M ≤ 11 stimmt nicht allgemein:** Bei S = 17 kommt M = 12 vor. Für den Ausschluss reicht das trotzdem.
- Neu ist ein Ausnahmefall mit Defekt 2 in einer Farbe (r_c = 10 oder 11). Mit b = 2 läuft er in denselben Test (§1.5). Mit b = 1 und r_c = 11 fällt er wie bei Astra. **Offen bleibt b = 1 mit Farbrängen (10, 7, 8)** und lokalem Überschuss eins in der Farbe mit r_c = 10 (§1.6).
- Negativkontrolle (§3): Der binäre 79er (m = 16) steht ohne Abstieg im Hauptfall b = 2. Alle Ungleichungen sind dort mit Gleichheit erfüllt, und er besteht den Rahmentest mit S = 20, M = 18 ≥ 17 = S − 3. Das Argument versagt bei m = 16 also genau im Rahmentest, weil das Budget S ≤ m + 4 mit m wächst. Bei m = 13 ist S ≤ 17, und dort reicht die Kapazität nicht.
- Für ⟨3,2,13⟩ (§4): Dots 14er-Kerntest für die beiden gesättigten Profile k = 39 ist genau eine Instanz der Induktionsdaten bei (m, k) = (13, 14). Schließt man den Restfall, fallen beide Profile über F₂, ohne die Eingänge aus Astra §1. Dann bleiben nur die fünf ungesättigten Profile k ∈ {40, 41}.

---

## 1. Verlängerung des Abstiegs auf m ≤ 13, k ≤ 14

**Übernommen.** Bezeichnungen wie in Astra §§3–5: r_c Rang der Endpunkttensoren der Farbe c, D_{Pc} rechter Endpunktspann an P in Farbe c, w_c = dim Σ_P D_{Pc}, D_c^+ = Σ_P dim D_{Pc}, e_c = D_c^+ − r_c, D = Σ_c D_c^+, l = m − dim W′, Λ der Kern von F^k → ⊕ D_{Pc} mit b = dim Λ, B_{Pc} der Spaltenraum von Λ an den Stellen der Gruppe (P, c), S = Σ dim B_{Pc}.

**Hergeleitet.** Die Induktionsaussage ist Astras, mit 13 durch 14 ersetzt: Für 8 ≤ m ≤ 13 und m + 1 ≤ k ≤ 14 gibt es keine Daten der Art von Astra §3. Die Startdaten von A₁₃ liegen bei (13, 14).

### 1.1 Was unverändert bleibt

| Schritt (Astra) | bei k ≤ 14 | Beleg |
|---|---|---|
| §2 Farbzerlegung, Basis der Klassen, Direktheit | hängt nicht an m | übernommen (in [opus-gegenlesung-m11.md](opus-gegenlesung-m11.md) A.2–A.6 für m = 11 geprüft, dort nichts m-Abhängiges) |
| §3 Fehlerschranke Σr_c − dim(Σ Spanne) ≤ k − (m + 1) | hängt nicht an k | hergeleitet: Astras Rechnung (Abfall um ≥ 2, Zuwachs ≤ t − 2) benutzt keine obere Schranke für k |
| §3 Abstieg über u ∈ D_{Pc} ∩ D_{Qc} | bleibt im Bereich | hergeleitet: t ∈ {2, 3}, also k′ = k − 3 + t ≤ k ≤ 14 und k′ ≥ k − 1 ≥ m = (m − 1) + 1. Der Bereich k ≤ 14 ist unter dem Abstieg abgeschlossen |
| §3 Anker m = 8 | unverändert | nachgerechnet: für k ≥ 11 gibt es bei m = 8 kein Tripel r_c ≥ ⌈k/2⌉ mit Σ ≤ 15 (`ungleichungen.log`) |
| §4 Ungleichung b ≥ k − D + m − l und Σr_c ≤ 2m − 1 − 3l | unverändert | hergeleitet: beide benutzen nur die Summationsabbildung und §3 |
| §4 „Jede Nichtnullrelation lässt höchstens eine Gerade aus“ | unverändert | übernommen (A.12 in meiner m = 11-Gegenlesung) |
| §5 N ≤ M und N ≥ S − 3 für b = 2, e = 0 | unverändert | übernommen (A.16 dort) |

### 1.2 Defektschranken

**Nachgerechnet** (`ungleichungen.log`). Mit r_c ≥ ⌈k/2⌉, Σr_c ≤ 2m − 1 und r_c − w_c ≤ ⌊(2r_c − k)/3⌋ ist der Defekt höchstens eins, außer an zwei Stellen: (m, k) = (11, 12) mit r_c = 9 (wie bei Astra) und neu (13, 14) mit r_c ∈ {10, 11}. Dort ist der Defekt höchstens zwei. In allen neuen Hilfsfällen mit k = 14 (m = 11, 12) ist er null oder eins.

**Hergeleitet.** Astras Schluss „Defekt ≤ 1 ⇒ e_c = 0, Defekt 2 ⇒ e_c ≤ 1“ benutzt nur dim K = r_c − w_c ≤ 2, die trivialen paarweisen Schnitte und die Fano-Geometrie, nicht m oder k. Ich habe ihn Schritt für Schritt nachvollzogen (nachgerechnet): Eine zusätzliche lokale Richtung an P erzwingt, dass die Kontraktion ganz K ist. Die Spaltenmatrix von K legt dann P (als Summe zweier Punkte gleicher Spalte) und alle Koeffizienten außerhalb von P fest. Zwei Defekt-2-Farben gibt es bei (13, 14) nicht, denn 10 + 10 + 7 > 25. Also Σe_c ≤ 1.

### 1.3 Ersatz für „b ≤ 2 aus k ≤ 13“

**Hergeleitet.** Bei k = 14 erlaubt die Rangsumme einen dreidimensionalen Relationsraum (minimale Rangsumme 14, nachgerechnet, ebenso 6, 11, 17 für b′ = 1, 2, 4). An ihre Stelle tritt die Zählung, die Astra in §5 schon für b = 2 benutzt, jetzt für beliebiges b:

- **Untere Schranke.** An jedem Punkt spannen die drei B_{Pc} zusammen F₂^b, weil keine Nichtnullrelation alle drei Geraden durch P auslässt. Also S ≥ 7b.
- **Obere Schranke.** dim B_{Pc} ist höchstens die Dimension des lokalen Kerns, n_{Pc} − dim D_{Pc}. Summiert: S ≤ 3k − D.
- **Zusammen** mit D ≥ k + m − l − b (aus b ≥ k − D + m − l) folgt **6b ≤ 2k − m + l**.

**Hergeleitet.** Mit b ≥ k − m + 1 + 2l − Σe_c und e = 0 heißt das für k = m + j: m ≥ 4j + 6 + 11l. Für j = 1 also m ≥ 10 und l = 0 (das erledigt m = 8, 9 wie bei Astra), für j = 2 erst m ≥ 14. **Bis m = 13 gibt es also keinen Hilfsfall k > m + 1, und im Hauptfall gilt l = 0, b ≤ 2.** Für (13, 14) mit e = 0: b ≥ 2 und 6b ≤ 15, also b = 2, und S ≤ 3k − D ≤ 42 − 25 = 17.

**Nachgerechnet.** `ungleichungen.py` zählt alle Fälle (Tripel, l, e, b) mit 7b ≤ S ≤ 3k − D. Im Bereich k ≤ 14 bleiben genau: (10, 11) mit S = 14; (11, 12) mit S ≤ 15 einschließlich Astras Ausnahmefall; (12, 13) mit S ≤ 16; und bei (13, 14) die neun Fälle der folgenden Tabelle. Bei (11, 13), (11, 14), (12, 14) und allen (m, k) mit m ≤ 10, k ≥ m + 2 bleibt nichts.

| r (aufsteigend) | e | b | D | S-Bereich | weiter in |
|---|---|---|---|---|---|
| (7,7,10), (7,8,10) | 0 | 2 | 25 | 14–17 | §2 |
| (7,7,11), (7,9,9), (8,8,9) | 0 | 2 | 25 | 14–17 | §2 |
| (7,7,10) | 1 | 2 | 25 | 14–17 | §1.5, §2 |
| (7,7,11), (7,8,10) | 1 | 2 | 26 | 14–16 | §1.5, §2 |
| (7,7,11) | 1 | 1 | 26 | 7–16 | §1.6, fällt |
| (7,8,10) | 1 | 1 | 26 | 7–16 | §1.6, **offen** |

### 1.4 Hauptfall bei (13, 14)

**Hergeleitet.** b = 2, l = 0, Σr_c = 25, e = 0, 14 ≤ S ≤ 17. Astras §5 gibt N ≤ M und N ≥ S − 3. Das Budget je Punkt ist mindestens 2 und höchstens 5 (Summe 17, sechs Punkte mit mindestens 2). Der Test in §2 prüft S = 14, 15, 16, 17.

### 1.5 Ausnahmefall mit b = 2

**Hergeleitet.** In §5 benutzt Astra e_c = 0, damit die Endpunkttensoren nach dem Streichen Rang D′ haben. Mit Σe_c ≤ 1 hat der Kern von ⊕ P ⊗ D′_{Pc} → A ⊗ W höchstens Dimension eins, denn die neuen lokalen Räume liegen in den alten. Der Rang ρ der Endpunkttensoren ist also mindestens D′ − 1. Dann gilt

N ≤ 3w′ − ρ ≤ 3w′ − D′ + 1, N − 2 ≤ D′ − w′, also 4N − 7 ≤ 2D′, D′ ≥ 2N − 3.

Das ist dieselbe Schranke wie bei e = 0, weil 4N − 7 ungerade ist. Mit D′ ≤ 3N − S folgt wieder N ≥ S − 3. Aus 2 = b ≥ k − D + m − l = 27 − D − l und D ≤ Σr_c + 1 ≤ 26 − 3l folgen l = 0 und D ∈ {25, 26}, also S ≤ 3k − D ≤ 17. Dieser Fall läuft in denselben Test wie §1.4.

### 1.6 Ausnahmefall mit b = 1

**Hergeleitet.** b = 1 verlangt D = 26, also Σr_c = 25, l = 0 und e = 1 in der Defekt-2-Farbe c₀. Astras Argument für m = 11 überträgt sich: Die eine Relation trifft in c₀ mindestens drei Punkte, weil zwei Punkte höchstens fünf Geraden überdecken. An jedem getroffenen Punkt liegt ein eigener lokaler Kernvektor, und die lokalen Kerne bilden eine direkte Summe der Dimension k − D_{c₀}^+ = 14 − r_{c₀} − 1.

- r_{c₀} = 11: Kerndimension 2 < 3. **Der Fall fällt.**
- r_{c₀} = 10, die anderen Farben 7 und 8: Kerndimension 3. **Kein Widerspruch.** Die Relation trifft c₀ an genau drei Punkten mit je eindimensionalem lokalem Kern.

**Hergeleitet.** Was ich über den Restfall weiß: w = (8, 7, 8), k = 3w_{c₀} − r_{c₀} mit Gleichheit, also V ∩ (A ⊗ W_{c₀}) = T_{c₀}. In der Farbe mit r = w = 7 gilt ebenfalls Gleichheit k = 3w − r. Dann ist ⊕_P (A/P) ⊗ D_{P} → E/V ein Isomorphismus, und die Stellen der Gruppe (P, c) bilden eine Basis von (A/P) ⊗ D_P. Insbesondere hat jede Gruppe dieser Farbe genau 2·dim D_P Stellen. S ≤ 16.

**Nachgerechnet (gescheitert).** Der auf b = 1 übertragene Rahmentest schließt den Restfall nicht aus: 208 Treffer unter den 2¹⁸ möglichen Rahmenmengen (`rest_b1.log`). Mit b = 1 ist jeder Spaltenraum 0 oder F₂, der Test trägt dann zu wenig. Abgelegt in [V-A13-b1-rahmentest.md](../../versuche/V-A13-b1-rahmentest.md).

### 1.7 Wo genau der Abstieg bei m = 13 steht

**Hergeleitet.** Der Abstieg selbst bricht nicht. Alle Hilfsfälle k > m + 1 sind leer, und der Hauptfall fällt im Test aus §2. Es fehlt genau ein lokales Lemma: Bei (13, 14) gibt es keine Daten mit Farbrängen (10, 7, 8), e = (1, 0, 0) und genau einer Relation. Dieser Fall ist terminal, denn ohne Schnitte D_{Pc} ∩ D_{Qc} findet kein Abstieg mehr statt. Nach unten (m ≤ 12) ist die Induktion vollständig.

---

## 2. Rechnung: Rahmentest für S = 14 bis 17

**Nachgerechnet.** `rahmen.py` ist eine eigene Neufassung von Astras Test (gleiche notwendige Bedingungen: Spann der sechs Rahmenschnitte je Gerade, keine Relation zweimal ausgelassen; M = Summe der Rahmendimensionen). Die Budgets werden als Bahnen unter GL₃(F₂) aufgezählt. Am ersten Punkt wird wie bei Astra nach Farbvertauschung × GL₂ normiert. Die Option `--full` lässt diese Normierung weg.

| S | Budgets (Bahnvertreter) | Belegungen reduziert / voll | max. M | nötig |
|---:|---|---:|---:|---:|
| 14 | 2222222 | 0 / 0 | – | 11 |
| 15 | 2222223 | 28 / 144 | 11 | 12 |
| 16 | 2222233, 2222224 | 372 / 2016 | 11 | 13 |
| 17 | 2232332 (kollinear), 2222333, 2222234, 2222225 | 6208 / 33084 | **12** | 14 |

**Nachgerechnet.** Kontrollen: (i) reduziert und voll geben dasselbe Maximum bei jedem Budget. (ii) 144 · 7 = 1008 ist genau meine frühere Zählung für A₁₁ ohne jede Normierung (A.17 in [opus-gegenlesung-m11.md](opus-gegenlesung-m11.md)). (iii) Astras `test.py` neu ausgeführt, Ausgabe zeichengleich. Die Zahlen weichen von Astras Tabelle ab, weil Astra den Überschuss an Punkt 1 legt, ich an die letzten Punkte. Die Maxima stimmen überein. (iv) Positivkontrolle an echten Daten: Die B-Räume der binären 79er, 84er und 89er durchlaufen denselben Filter ohne Doppelauslassung, mit M = 18, 18, 21 (§3).

**Hergeleitet.** Im Hauptfall und im Ausnahmefall mit b = 2 ist N ≥ S − 3 ≥ 14 > 12 ≥ M für S = 17 und ebenso für S ≤ 16. Damit fallen alle Fälle aus §1.4 und §1.5.

**Nachgerechnet.** Zur Vermutung aus der Helium-Gegenlesung (Teil 2, Punkt 2): M ≤ 11 gilt bis S = 16, aber nicht bei S = 17. Dort haben 2304 der 13 968 Belegungen zum kollinearen Budget M = 12 (volle Zählung). Bei den echten Verfahren mit m ≥ 16 ist M sogar 18 oder 21.

---

## 3. Negativkontrolle an den binären Verfahren der Länge 5m − 1

**Nachgerechnet** (`kontrolle.log`). Daten aus `erkundung/katalog-export/bausteine/3x2x1{6,7,8}-*`. Ω sind die Terme mit linkem Rang zwei. V ist der Spann aller drei Farbauswertungen aller Terme. Farbe 0 hat Punkt a und rechten Wert q, Farbe 1 Punkt b und Wert p, Farbe 2 Punkt a + b und Wert p + q.

| | m = 16 (79) | m = 17 (84) | m = 18 (89) |
|---|---|---|---|
| k = \|Ω\|, dim V | 17, 31 | 18, 33 | 19, 35 |
| Klassen Basis von E/V | ja | ja | ja |
| r_c, Σ | (11, 11, 9), 31 | (12, 11, 10), 33 | (13, 11, 11), 35 |
| Direktheit | ja | ja | ja |
| w_c, Defekte, e_c, l | = r_c, 0, 0, 0 | = r_c, 0, 0, 0 | = r_c, 0, 0, 0 |
| paarweise Schnitte D_{Pc} ∩ D_{Qc} | keine | keine | keine |
| b, S (Budget m + 4) | 2, 20 (20) | 2, 20 (21) | 2, 21 (22) |
| Kosten je Punkt | 2,2,2,3,4,4,3 | 2,2,2,2,4,4,4 | 2,2,2,3,4,4,4 |
| N nach Zusammenfassung, S − 3, M | 17, 17, 18 | 18, 17, 18 | 19, 18, 21 |
| Stellen je Gerade | 2,2,3,3,3,4 und eine leer | 2,2,2,4,4,4 und eine leer | 2,3,3,3,4,4 und eine leer |
| höchstens eine Gerade je Relation ausgelassen | ja | ja | ja |

**Hergeleitet.** Beim 79er findet kein Abstieg statt, er steht direkt im Hauptfall b = 2, l = 0. Alle Ungleichungen sind dort mit Gleichheit erfüllt: b = k − D + m = 2, S = 3k − D = 20, N = S − 3 = 17. Das Argument versagt also an genau einer Stelle, dem Rahmentest: Bei S = 20 lässt die Kapazität M = 18 ≥ 17 zu. Bei m = 13 ist das Budget nur 17, und die Kapazität bleibt bei 12.

**Hergeleitet.** Weitere Gründe, warum der Beweis bei m = 16 nicht durchginge, liefert `ungleichungen.log` für den Bereich m ≤ 16, k ≤ 17. Ab m = 14 sind Hilfsfälle mit b = 3 möglich (S = 21 = 7b), bei (15, 16) und (16, 17) Defekte bis 3, für die Astras e_c-Argument nicht greift. Der 79er braucht keinen davon. Das Argument bei m = 13 benutzt nichts, was bei m = 16 nicht auch gälte, außer der Größe des Budgets. Die Negativkontrolle ist damit bestanden.

**Hergeleitet.** Nebenbei prüft die Kontrolle die Herleitungen an echten Daten: Farbdirektheit, die Basis der Klassen, Σr_c ≤ 2m − 1, k ≤ 3w_c − r_c, höchstens eine Auslassung je Relation, N ≤ M und N ≥ S − 3 gelten bei allen drei Verfahren.

**Nicht geprüft.** Ob die drei Verfahren die Rahmeneingänge aus Astra §1 (g = d = 0 usw.) erfüllen. Die Kontrolle rechnet nur mit den Daten ab §2.

---

## 4. Folgen für das binäre ⟨3,2,13⟩

**Übernommen** ([chatgpt-3213-binaer-14er-fanokern.md](../moonshots/chatgpt-3213-binaer-14er-fanokern.md) §§2–3, in [opus-gegenlesung-fanokette.md](../moonshots/3213-fanokern/opus-gegenlesung-fanokette.md) Punkt 3 gegengelesen). In den beiden Yang-Profilen (ℓ, h, k) = (12, 10, 39) und (12, 9, 39) hat ein binärer 64er 25 Paare und 14 Kernterme. Für die Kernterme gilt: Die Farbräume P_c sind direkt, dim P ≤ 25, und die 14 Klassen d_t sind modulo P unabhängig.

**Hergeleitet.** Das ist eine Instanz der Induktionsdaten bei (m, k) = (13, 14). Mit Punkt a = u₀, b = u₁ und R(a) = f₁, R(b) = f₀ sind die p_{ct} genau die Endpunkttensoren. Die Klasse [b ⊗ R(a)] = u₁ ⊗ f₁ ist nach Dot ≡ d_t modulo E. Für V nimmt man P ⊕ X mit einem Komplement X von P + ⟨d_t⟩ in Z, dim V = 25. Die Induktion benutzt von V nur: Es enthält die Endpunkttensoren, hat Kodimension 14, und die Klassen bilden eine Basis. Für diesen Weg braucht man die Rahmeneingänge aus Astra §1 nicht, auch nicht bei m = 13. Das ist günstig, denn AF reicht nur bis m = 11, und Astra übernimmt die Rahmenidentitäten bei m = 12 ohne Quelle für m = 13.

**Hergeleitet.** Erledigt ist damit, bedingt auf Dot §§2–3:
- beide gesättigten Profile k = 39, **bis auf den Restfall aus §1.6**;
- mit ihnen alles, was in `3213-fanokern/` zu k = 39 offen war: die 62 Lastbahnen aus Dot §4, der Gleichlastfall mit Rang 9 an allen Punkten (Dot, Fanokern-Schnitte, dort bis s ≤ 6), die 797 übrigen Rangprofile;
- nicht erledigt sind die fünf ungesättigten Profile k ∈ {40, 41}. Für sie gibt es keinen Paarzwang, und mein Argument setzt dort nicht an.

**Nicht geprüft.** Ob Dots Lastschranke „keine Gerade mit mehr als vier Kerntermen“ den Restfall aus §1.6 einschränkt. Die echten 79er bis 89er haben ebenfalls höchstens vier Stellen je Gerade (Tabelle §3, nachgerechnet).

**Vermutet.** Fällt auch der Restfall, ist R_F₂(⟨3,2,13⟩) = 65 auf die fünf ungesättigten Profile reduziert. Über F₄ realisiert sich das Profil (12, 10, 3, 39) laut Dots Kontrollrechnung. Der Ausschluss hängt also wirklich an F₂: Die Fano-Ebene und die binären Rahmenschnitte gehen ein.

---

## 5. Offene Punkte

1. **Restfall §1.6** (hergeleitet als einzige Lücke). Kein Datum bei (13, 14) mit r = (10, 7, 8), e = (1, 0, 0), b = 1. Vermutlich hilft die Gestalt von K in der Ausnahmefarbe: Die markierten Punkte liegen auf den drei Geraden durch den Überschusspunkt P₀, und die Relation trifft c₀ an genau drei Punkten. Ein weiterer Ansatz ist die Isomorphie in der Farbe mit r = w = 7.
2. **Eingänge** (übernommen). Für den allgemeinen A₁₃-Weg (nicht über Dot) gelten die Rahmeneingänge aus Astra §1 bei m = 13 ohne eigene Quelle.
3. **Gegenlesung** der neuen Schritte §1.3 und §1.5. Beide sind kurz. Das e_c ≤ 1-Argument aus Astra §3 habe ich nur nachvollzogen und für m-unabhängig befunden, nicht neu bewiesen.
