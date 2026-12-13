# Auftrag S16-02: Bericht zum zweiten Prüfprogramm für die Zertifikate der Pappus-Sätze

Rolle: Zweitprüfer nach Auftrag S16-02 (Stufe 16), Auftraggeber Begleitchat.
Programm: `pruefer/zweitpruefung-s16/pruefe.py` (Python 3, nur Standardbibliothek).
Den Status setzt Justus. Dieser Bericht enthält kein Statuswort als Urteil.

## 1. Ergebnis in einer Zeile

Alle achtzehn Dateien haben die SHA-256 aus der Tabelle des Auftrags. In allen achtzehn Dateien gelten alle Brent-Gleichungen exakt im Zahlbereich, wie ich das Feld `ring` auslege (Abschnitt 4). Beide Rechenwege des Programms stimmen überein. `rank` ist überall gleich der Zahl der Produkte, und n, k, m, rank passen überall zum Dateinamen. Formatabweichungen gibt es in neun Dateien (Abschnitt 6).

## 2. Aufruf, Umgebung, Laufzeit

Aus der Wurzel des Repos:

```
python3 -I pruefer/zweitpruefung-s16/pruefe.py
python3 -I pruefer/zweitpruefung-s16/pruefe.py --gegenprobe
python3 -I pruefer/zweitpruefung-s16/pruefe.py --selbsttest
```

- Python 3.13.18, Linux, Stand des Repos `main` bei `50f4e57`. Zwischen `9375494` und `50f4e57` ist unter `erkundung/steigung-fuenf/pappus/` keine Datei geändert (`git diff --stat 9375494 50f4e57` leer).
- Ohne Optionen: Rückgabewert 0, Gesamtzeit 579 ms (Wanduhr 0,63 s) für alle achtzehn Dateien, Selbsttest eingeschlossen.
- Mit `--gegenprobe`: Rückgabewert 0, Gesamtzeit 5720 ms (Wanduhr 5,8 s).
- Rückgabewert 1, sobald eine Datei eine andere SHA-256 hat, nicht lesbar ist, eine Gleichung verletzt oder die beiden Rechenwege sich widersprechen. Ich habe das mit einer Kopie von `3x2x16-r79-gf2.json` mit einem zusätzlichen Leerzeichen ausprobiert: SHA-256 `7dde5158…`, Meldung „ABWEICHUNG vom Tabellenwert … nicht nachgerechnet“, Rückgabewert 1.
- Ohne Pfadangabe liest das Programm die achtzehn Dateien unter `erkundung/steigung-fuenf/pappus/`, relativ zum Ort des Programms. Mit Pfaden als Argumenten liest es nur diese. Der Dateiname muss in der Tabelle stehen.

## 3. Wie das Programm rechnet

Keine Gleitkommazahl entsteht. JSON-Zahlen mit Dezimalpunkt oder Exponent würden als Text behalten und als Befund gemeldet. In den achtzehn Dateien kommen keine vor.

Gleichungen nach `verfahren/README.md`, Abschnitt 2, mit nicht transponiertem `w`:

Σ_r u_r[i][j] · v_r[j'][l] · w_r[i'][l'] = 1 bei i = i', j = j', l = l', sonst 0.

Das sind (nk)(km)(nm) = 36·m² Gleichungen je Datei. Das Programm baut den Tensor aller Summen dünn auf, also nur aus Einträgen ungleich null. Dann vergleicht es jede Stelle, an der eine Summe entsteht, und jede der n·k·m Diagonalstellen mit dem Sollwert. Jede andere Stelle hat keinen Beitrag und ist damit 0 wie verlangt. So sind alle 36·m² Gleichungen erfasst.

Zwei getrennte Rechenwege; jede Datei durchläuft beide:

1. **Gemeinsame Nenner.** Für ℚ multipliziert das Programm u, v und w je mit dem kgV ihrer Nenner (Du, Dv, Dw) und rechnet in ℤ. Der Sollwert auf der Diagonale ist dann Du·Dv·Dw. Für 𝔽₂(t) geschieht dasselbe mit Polynomen über GF(2), gespeichert als Bitmasken (Bit i ist der Koeffizient von t^i, Addition ist XOR, Multiplikation ist trägerlose Multiplikation). Bei GF(p) wird erst am Ende mod p reduziert, bei GF(4) erst am Ende modulo X²+X+1. Weil ℚ und 𝔽₂(t) Körper sind und Du·Dv·Dw ≠ 0 ist, ist das gleichwertig zu den Gleichungen selbst.
2. **Direkt im Körper.** Hier wird nach jeder Operation reduziert: `fractions.Fraction` für ℚ, Reste mod p für GF(p), Reste modulo X²+X+1 für GF(4), gekürzte Brüche von GF(2)[t]-Polynomen für 𝔽₂(t).

Weichen die Zahlen der Verletzungen der beiden Wege voneinander ab, meldet das Programm einen internen Widerspruch und wertet die Datei als nicht bestanden. Das ist bei keiner Datei vorgekommen.

**Selbsttest** (läuft bei jedem Aufruf vorab, 16 Fälle, 0 Fehler):
- Strassen ⟨2,2,2;7⟩ aus `verfahren/README.md` Abschnitt 7 über ℤ, ℚ und, mit gestrichenen Vorzeichen, über 𝔽₂(t) mit einer t-Skalierung.
- Die Gegenprobe aus Abschnitt 7 (Vorzeichen von `w[1][1]` in M2): 2 verletzte Gleichungen über ℤ und GF(3), keine über GF(2), wie erwartet.
- Eine Skalierung mit Brüchen über ℚ, richtig und falsch.
- GF(4): X·(X+1) = 1 in der Kodierung 2·3·1, dazu eine falsche Variante.
- 𝔽₂(t): t·(1/t) = 1, t·1/(t+1) ≠ 1 und (t²+t)/t² · t/(t+1) = 1. Eine Summe zweier Produkte t/(t+1) + 1/(t+1) = 1.
- Ein Nenner t²+t+1 im Ring 𝔽₂[t, 1/(t(t+1))] muss als Befund erscheinen. Ein Dateiname, der nicht zu n, k, m passt, muss als Befund erscheinen, die Gleichungen werden trotzdem nachgerechnet.
- Hilfsfunktionen: Zerlegung über GF(2), Irreduzibilität, Primtest.

**Gegenprobe** (`--gegenprobe`): In jeder der achtzehn Dateien verändert das Programm im Speicher einzeln je einen Koeffizienten ungleich null in `u`, `v` und `w`, im ersten, mittleren und letzten Produkt, also neunmal je Datei. Dazu addiert es ein Element ungleich null: +1 in ℚ und GF(p), +1 in GF(4), „+1“ in 𝔽₂(t). Jede der 162 Veränderungen wurde als Verletzung erkannt.

## 4. Auslegung des Felds `ring`

`verfahren/README.md` Abschnitt 4 kennt nur `Z`, `Q` und `GF(p)`. Für die anderen Werte lege ich meine Auslegung offen. Nach ihr rechnet das Programm.

- **`Q`**: Brüche nach dem regulären Ausdruck aus Abschnitt 3, gekürzt. Das Programm gibt die Primteiler der gekürzten Nenner aus.
- **`GF(2)`, `GF(3)`**: ganze Zahlen ohne Bruchstrich, mod p reduziert. In den Dateien kommen nur 0, 1 bzw. 0, 1, 2 vor.
- **`GF(4), 2 = X, 3 = X+1, X^2 = X+1`**: GF(4) = GF(2)[X]/(X²+X+1). Die Kodierung ist 0 = 0, 1 = 1, 2 = X, 3 = X+1. Gelesen werden die Klauseln „Zahl = Polynom in X“ und „X^2 = Polynom“. Das Programm prüft, dass X²+X+1 über GF(2) irreduzibel ist und dass die Kodierung eine Bijektion auf die vier Körperelemente ist. Die Kodierung entspricht der Lesart „Bit i ist der Koeffizient von X^i“. Koeffizienten außer `"0"`–`"3"` würden als nicht lesbar gemeldet.
- **`F2(t), polynomial expressions with coefficients mod 2, ^ denotes exponent`**: der rationale Funktionenkörper 𝔽₂(t). Jeder Koeffizient ist ein Ausdruck in t nach der Grammatik
  `expr := term (('+'|'-') term)*`, `term := factor (('*'|'/') factor)*`, `factor := atom ('^' Zahl)?`, `atom := Zahl | t | '(' expr ')'`.
  Zahlen als Konstanten werden mod 2 reduziert, Exponenten gelten wie geschrieben. Leerzeichen und andere Zeichen sind nicht erlaubt. In den Dateien kommen nur die Zeichen `()+/01234^t` vor. Die Formen sind Polynome wie `t^3+t+1` und Brüche wie `(t^2+t+1)/(t^2+t)`.
- **`F2[t,1/(t*(t+1))]`**: der Teilring 𝔽₂[t, 1/(t(t+1))] von 𝔽₂(t). Die Koeffizienten werden wie bei 𝔽₂(t) gelesen. Zusätzlich muss jeder gekürzte Nenner ein Produkt von Potenzen der irreduziblen Faktoren t und t+1 von t(t+1) sein. Die Gleichungen werden in 𝔽₂(t) nachgerechnet. Ein Element dieses Teilrings ist genau dann 0 oder 1, wenn es das in 𝔽₂(t) ist.
- **Liste der Nenner bei 𝔽₂(t)**: alle Nenner, die auftreten, nach dem Kürzen, jeweils in irreduzible Faktoren zerlegt. Das Programm vergleicht auch die Nenner, wie sie hinter `/` geschrieben stehen. In allen fünf 𝔽₂(t)-Dateien sind beide Listen gleich; kein Bruch steht ungekürzt da.
- **Feld `nonzero`** (Liste von Polynomen): gelesen als die Polynome, deren Nichtverschwinden vorausgesetzt wird. Verglichen wird die Menge ihrer irreduziblen Faktoren mit der Menge der irreduziblen Nennerfaktoren und mit den Faktoren des Nenners im Feld `ring`.
- **Feld `denominator_factors`** (Einträge `polynomial`, `multiplicity`, `degree`): Das Programm vergleicht Polynom, Irreduzibilität und Grad. `multiplicity` lese ich als höchste Vielfachheit des Faktors in einem einzelnen gekürzten Nenner. Das ist meine Auslegung, die Datei erklärt das Feld nicht.
- **Feld `parameter`**: muss gleich der Variablen im Feld `ring` sein (hier `t`).

## 5. Ergebnis je Datei

„Gleichungen“ ist die Zahl der nachgerechneten Gleichungen (nk)(km)(nm). Jede SHA-256 ist gleich dem Tabellenwert des Auftrags.

| Datei | SHA-256 | Zahlbereich | Gleichungen | Ergebnis | Nennerfaktoren (𝔽₂(t)) bzw. Primteiler der Nenner (ℚ) |
|---|---|---|---|---|---|
| `3x2x13-r64-f2t-g2-readable.json` | `e7f091693f33663594b1150d0800c2939c0ee9f16fd18eb5ed9074445ca78e0e` | 𝔽₂(t) | 6084 | alle erfüllt | t (bis Vielfachheit 2), t+1 (bis 2) |
| `3x2x13-r64-q-from3.json` | `e3919a9e7778e2ca87ec2d44c54d1b5c3301a558be723178a4ddf9680d677687` | ℚ | 6084 | alle erfüllt | 2 (Nenner 2, 4, 8) |
| `3x2x14-r69-f2t-m7.json` | `ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2` | 𝔽₂[t, 1/(t(t+1))] | 7056 | alle erfüllt | t (bis 2), t+1 (bis 2) |
| `3x2x14-r69-q-m7.json` | `e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec` | ℚ | 7056 | alle erfüllt | 2 (Nenner 2, 4) |
| `3x2x15-r74-f2t.json` | `6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15` | 𝔽₂[t, 1/(t(t+1))] | 8100 | alle erfüllt | t (bis 3), t+1 (bis 2) |
| `3x2x15-r74-gf3.json` | `ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b` | GF(3) | 8100 | alle erfüllt | – |
| `3x2x15-r74-gf4.json` | `bc228c098572e8308a57e729c738b060442ce5f8816524b27919fbae132f5b9b` | GF(4) | 8100 | alle erfüllt | – |
| `3x2x15-r74-q.json` | `9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1` | ℚ | 8100 | alle erfüllt | 2 (Nenner 2, 4, 8) |
| `3x2x16-r79-f2t.json` | `830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d` | 𝔽₂[t, 1/(t(t+1))] | 9216 | alle erfüllt | t (bis 3), t+1 (bis 2) |
| `3x2x16-r79-gf2.json` | `ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef` | GF(2) | 9216 | alle erfüllt | – |
| `3x2x16-r79-gf3.json` | `9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467` | GF(3) | 9216 | alle erfüllt | – |
| `3x2x16-r79-gf4.json` | `bad29183ef64b53636e1ef0f64274212931c9eeb628759ce379532cd95712902` | GF(4) | 9216 | alle erfüllt | – |
| `3x2x16-r79-q.json` | `2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93` | ℚ | 9216 | alle erfüllt | 2 (Nenner 2, 4, 8) |
| `3x2x17-r84-gf2.json` | `88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70` | GF(2) | 10404 | alle erfüllt | – |
| `3x2x18-r89-gf2.json` | `897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c` | GF(2) | 11664 | alle erfüllt | – |
| `3x2x25-r123-f2t-f27.json` | `906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99` | 𝔽₂(t) | 22500 | alle erfüllt | t (bis 2), t+1 (bis 2) |
| `3x2x25-r123-gf3-f27.json` | `fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35` | GF(3) | 22500 | alle erfüllt | – |
| `3x2x25-r123-q-f27.json` | `be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2` | ℚ | 22500 | alle erfüllt | 2, 3 (Nenner 2, 3, 6) |

Kein Produkt hat einen ganz verschwindenden Faktor `u`, `v` oder `w`.

### 5.1 Nenner der 𝔽₂(t)-Dateien im Einzelnen

Gekürzte Nenner, zerlegt, mit der Zahl der Koeffizienten (über alle u, v, w), die diesen Nenner haben. Geschriebene und gekürzte Nenner sind in allen fünf Dateien gleich.

**`3x2x13-r64-f2t-g2-readable.json`** (ring 𝔽₂(t)): t (234), t+1 (230), t² (14), t²+1 = (t+1)² (103), t²+t = t(t+1) (89), t³+t = t(t+1)² (5).
Irreduzible Faktoren: t und t+1, je Grad 1, höchste Vielfachheit 2 und 2. Das Feld `denominator_factors` (t, Vielfachheit 2, Grad 1; t+1, Vielfachheit 2, Grad 1) stimmt damit überein. Gemeinsame Nenner im ersten Rechenweg: u (t+1), v t(t+1)², w t²(t+1)².

**`3x2x14-r69-f2t-m7.json`** (ring 𝔽₂[t, 1/(t(t+1))]): t (137), t+1 (290), t² (28), (t+1)² (100), t(t+1) (93), t(t+1)² (18), t³+t² = t²(t+1) (12), t⁴+t² = t²(t+1)² (2).
Irreduzible Faktoren: t (höchste Vielfachheit 2), t+1 (2). Alle Nenner liegen im Ring aus `ring`. Das Feld `nonzero` = [t, t+1] stimmt mit den Faktoren überein, `parameter` = t passt. Nenner treten nur in w auf, gemeinsamer Nenner t²(t+1)².

**`3x2x15-r74-f2t.json`** (ring 𝔽₂[t, 1/(t(t+1))]): t (118), t+1 (67), t² (56), (t+1)² (37), t(t+1) (97), t³ (3), t(t+1)² (22), t²(t+1) (39), t²(t+1)² (3), t⁴+t³ = t³(t+1) (4).
Irreduzible Faktoren: t (höchste Vielfachheit 3), t+1 (2). Alle Nenner liegen im Ring aus `ring`. `nonzero` = [t, t+1] stimmt überein, `parameter` = t passt. Nenner treten nur in w auf, gemeinsamer Nenner t³(t+1)².

**`3x2x16-r79-f2t.json`** (ring 𝔽₂[t, 1/(t(t+1))]): t (124), t+1 (152), t² (69), (t+1)² (35), t(t+1) (135), t³ (6), t(t+1)² (25), t²(t+1) (31), t²(t+1)² (4), t³(t+1) (1).
Irreduzible Faktoren: t (höchste Vielfachheit 3), t+1 (2). Alle Nenner liegen im Ring aus `ring`. `nonzero` = [t, t+1] stimmt überein, `parameter` = t passt. Nenner treten nur in w auf, gemeinsamer Nenner t³(t+1)².

**`3x2x25-r123-f2t-f27.json`** (ring 𝔽₂(t)): t (356), t+1 (550), t² (35), (t+1)² (212), t(t+1) (62), t(t+1)² (6), t²(t+1)² (2).
Irreduzible Faktoren: t (höchste Vielfachheit 2), t+1 (2). Die Datei hat weder `nonzero` noch `denominator_factors`, daher gibt es nichts zu vergleichen. Gemeinsame Nenner: u t²(t+1), v 1, w t²(t+1)².

### 5.2 Folgerung zum Zahlbereich (nicht Teil der Rechnung)

Die folgenden Sätze sind meine Folgerung aus den Ergebnissen oben, keine Ausgabe des Programms.

- Dateien über ℚ gelten nach `verfahren/README.md` Abschnitt 4 über jedem Körper, dessen Charakteristik keinen Nenner teilt. Das ist Charakteristik ≠ 2 bei vier Dateien und Charakteristik ≠ 2, 3 bei `3x2x25-r123-q-f27.json`.
- Dateien über GF(2) und GF(3) gelten über jedem Körper der Charakteristik 2 bzw. 3. Dateien über GF(4) gelten über jedem Körper, der GF(4) enthält.
- In den fünf 𝔽₂(t)-Dateien ist jeder Nenner ein Produkt von Potenzen von t und t+1. Die Gleichungen gelten deshalb schon im Ring 𝔽₂[t, 1/(t(t+1))]. Für jeden Körper K der Charakteristik 2 und jedes t₀ ∈ K mit t₀ ∉ {0, 1} ergibt das Einsetzen von t₀ ein Verfahren mit derselben Zahl von Produkten über K. Der kleinste solche Körper ist GF(4).

## 6. Abweichungen vom Format (Befunde)

Grundlage ist `verfahren/README.md`, Abschnitte 3, 4, 5 und 9. Die Gleichungen wurden in jedem Fall trotzdem nachgerechnet.

| Datei | Befund |
|---|---|
| `3x2x13-r64-f2t-g2-readable.json` | zusätzlicher Schlüssel `denominator_factors` auf oberster Ebene (9.2.1); `id` ist `3x2x13-r64-f2t-g2`, Dateiname ohne Endung ist `3x2x13-r64-f2t-g2-readable` (9.4.1); `ring` außerhalb von Abschnitt 4 |
| `3x2x14-r69-f2t-m7.json` | zusätzliche Schlüssel `parameter`, `nonzero` (9.2.1); `ring` außerhalb von Abschnitt 4 |
| `3x2x15-r74-f2t.json` | zusätzliche Schlüssel `parameter`, `nonzero` (9.2.1); `ring` außerhalb von Abschnitt 4 |
| `3x2x15-r74-gf4.json` | `ring` außerhalb von Abschnitt 4 (Erweiterungskörper, laut Abschnitt 4 und Annahme 8 erst für eine Formatversion 2 vorgesehen) |
| `3x2x16-r79-f2t.json` | zusätzliche Schlüssel `parameter`, `nonzero` (9.2.1); `ring` außerhalb von Abschnitt 4 |
| `3x2x16-r79-gf4.json` | `ring` außerhalb von Abschnitt 4 (wie oben) |
| `3x2x25-r123-f2t-f27.json` | Pflichtfeld `origin` fehlt; `ring` außerhalb von Abschnitt 4 |
| `3x2x25-r123-gf3-f27.json` | Pflichtfeld `origin` fehlt |
| `3x2x25-r123-q-f27.json` | keine |
| übrige neun Dateien | keine |

Folgerungen aus `ring` außerhalb von Abschnitt 4: Die Koeffizienten der 𝔽₂(t)-Dateien passen nicht zum regulären Ausdruck aus Abschnitt 3. Bei GF(4) sind `"2"` und `"3"` Kodierungen von Körperelementen und keine ganzen Zahlen mod p. Diese Folgen meldet das Programm nicht einzeln, sie sind im Befund zu `ring` enthalten.

Ohne Befund in allen achtzehn Dateien: gültiges UTF-8 ohne Byte-Order-Mark, keine doppelten Schlüssel, keine einzelnen Surrogate, keine JSON-Zahlen mit Dezimalpunkt oder Exponent, `format_version` = 1, k = 2, n, k, m und rank passen zum Dateinamen, rank = Zahl der Produkte, alle Matrizen haben die richtige Form, Produkte enthalten nur `u`, `v` und `w`. Wo `origin` vorhanden ist, hat es genau die Pflichtschlüssel, keinen leeren Wert und ein gültiges Datum (`2026-12-12`). Die Koeffizienten der ℚ- und GF(p)-Dateien passen zum regulären Ausdruck aus Abschnitt 3; bei GF(p) gibt es keinen Bruchstrich und keinen Wert außerhalb von 0 … p−1.

## 7. Was das Programm nicht tut

- Es prüft nur die Gleichungen, die Form der Datei und die angegebenen Felder. Aussagen über Ränge, Schranken oder Minimalität prüft es nicht.
- Für die Formatversion 1 setzt es nicht jede Einzelregel aus Abschnitt 9 als eigenes Testmuster um. Abgedeckt sind die Regeln, die für diese achtzehn Dateien eine Rolle spielen können: 9.1.1 bis 9.1.3 und 9.1.5, 9.2.1 bis 9.2.6, 9.3, 9.4, 9.5 und 9.6. Die Ausgabe folgt nicht dem Zeilenformat `ANGENOMMEN` / `ABGELEHNT` / `FEHLERHAFT` aus Abschnitt 6. Der Auftrag verlangt einen Bericht je Datei über achtzehn Dateien in einem Lauf.
- Die Zerlegung von Nennern in ℚ geschieht durch Probedivision bis 10⁶ mit einem deterministischen Primtest für den Rest unter 2⁶⁴. Bei den vorkommenden Nennern (höchstens 8) spielt das keine Rolle.

## 8. Offenlegung nach Abschnitt 5.4 und CLAUDE.md Regel 12

Gelesen habe ich nur `CLAUDE.md` (eingeblendet), Abschnitt 5 von `PROTOKOLL.md`, `verfahren/README.md`, den Auftrag `erkundung/stufe16/s16-02-auftrag-zweitpruefer.md` und die achtzehn JSON-Dateien. Kein Prüfurteil zu diesen Verfahren habe ich gesehen. Folgende Spuren lege ich offen:

1. Zum Überblick habe ich den Ordner `erkundung/steigung-fuenf/pappus/` aufgelistet. Dabei sah ich die Namen weiterer Dateien dort: JSON-Dateien zu anderen Zahlbereichen und Formaten, Markdown-Dateien, deren Namen auf Aufträge, Gegenlesungen und Berichte hindeuten, und einen Unterordner. Ein Erkundungsskript gab vor der Einschränkung auf die Liste auch die obersten Schlüssel, die Schlüssel von `origin` und das Feld `ring` weiterer JSON-Dateien dieses Ordners aus, die nicht auf meiner Liste stehen. Die Ausgabe war gekürzt. Inhalte von Berichten, `.py`- oder `.lean`-Dateien habe ich nicht geöffnet. Danach habe ich nur die achtzehn Dateien gelesen.
2. Beim Anlegen des Zielordners zeigte `ls pruefer/` die Namen `README.md`, `abgleich`, `berichte`, `python`, `rust`. Geöffnet habe ich nichts davon. `verfahren/README.md` (auf meiner Liste) beschreibt in Abschnitt 10 das Verhalten der vorhandenen Programme A-08 und A-09 nach ihren READMEs; den Code dieser Programme habe ich nicht gesehen.
3. Die Felder `origin` der Dateien nennen Quellen und Programme (etwa `g2.py`, `codex-schlupfsuche.py`, `codex-pappus-koerper.py`, `glue.py`, `build.py` und Markdown-Dateien). Gesehen habe ich nur die Namen.
4. `git log` zeigte die Betreffe der letzten Commits auf `main`: „Auftrag zum zweiten Prüfprogramm, Logbuch“ und die Merges der Zweige `begleitchat-stufe16-zweitpruefer` und `begleitchat-stufe16-start`.

Keine Fremdmodell-Anfrage, kein Subagent. Ein Rechenblock dauerte höchstens wenige Sekunden.

## Anhang: Ausgabe des Laufs `python3 -I pruefer/zweitpruefung-s16/pruefe.py`

```
Zweitprüfung S16-02, Python 3.13.18
Selbsttest vor dem Lauf:
ok     2x2x2-r7-strassen.json             alle 64 Gleichungen erfüllt
ok     2x2x2-r7-strassenq.json            alle 64 Gleichungen erfüllt
ok     2x2x2-r7-falsch.json               Gleichungen verletzt (2 von 64)
ok     2x2x2-r7-falschgf2.json            alle 64 Gleichungen erfüllt
ok     2x2x2-r7-falschgf3.json            Gleichungen verletzt (2 von 64)
ok     2x2x2-r7-skaliert.json             alle 64 Gleichungen erfüllt
ok     2x2x2-r7-skaliertfalsch.json       Gleichungen verletzt (4 von 64)
ok     1x1x1-r1-gf4.json                  alle 1 Gleichungen erfüllt
ok     1x1x1-r1-gf4falsch.json            Gleichungen verletzt (1 von 1)
ok     1x1x1-r1-f2t.json                  alle 1 Gleichungen erfüllt
ok     1x1x1-r1-f2tfalsch.json            Gleichungen verletzt (1 von 1)
ok     1x1x1-r1-f2tb.json                 alle 1 Gleichungen erfüllt
ok     1x1x1-r2-f2tc.json                 alle 1 Gleichungen erfüllt
ok     1x1x1-r1-loc.json                  alle 1 Gleichungen erfüllt
ok     2x2x2-r7-f2t.json                  alle 64 Gleichungen erfüllt
ok     2x2x3-r7-name.json                 alle 64 Gleichungen erfüllt
Selbsttest: 16 Fälle, 0 Fehler

==============================================================================
Datei: 3x2x13-r64-f2t-g2-readable.json
  SHA-256: e7f091693f33663594b1150d0800c2939c0ee9f16fd18eb5ed9074445ca78e0e
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: 𝔽₂(t), rationale Funktionen über GF(2)
  Feld ring: 'F2(t), polynomial expressions with coefficients mod 2, ^ denotes exponent'
  verschiedene Nenner nach Kürzen: 6
    Nenner t = t  (234 Koeffizienten)
    Nenner t+1 = (t+1)  (230 Koeffizienten)
    Nenner t^2 = t^2  (14 Koeffizienten)
    Nenner t^2+1 = (t+1)^2  (103 Koeffizienten)
    Nenner t^2+t = t*(t+1)  (89 Koeffizienten)
    Nenner t^3+t = t*(t+1)^2  (5 Koeffizienten)
  Nenner wie geschrieben: dieselben
  irreduzible Nennerfaktoren: t (Grad 1, höchste Vielfachheit 2), t+1 (Grad 1, höchste Vielfachheit 2)
  Befund (Format): zusätzliche Schlüssel auf oberster Ebene: ['denominator_factors'] (9.2.1)
  Befund (Format): id '3x2x13-r64-f2t-g2' weicht vom Dateinamen '3x2x13-r64-f2t-g2-readable' ab (9.4.1)
  Befund (Format): ring 'F2(t), polynomial expressions with coefficients mod 2, ^ denotes exponent' liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))
  Hinweis: Feld denominator_factors stimmt überein (Faktoren, Grad, Vielfachheit gelesen als höchste Vielfachheit in einem gekürzten Nenner)
  Hinweis: gemeinsame Nenner: u (t+1), v t*(t+1)^2, w t^2*(t+1)^2
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 6084
  Ergebnis: alle 6084 Gleichungen erfüllt
  Zeit: 73 ms
==============================================================================
Datei: 3x2x13-r64-q-from3.json
  SHA-256: e3919a9e7778e2ca87ec2d44c54d1b5c3301a558be723178a4ddf9680d677687
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: ℚ
  Feld ring: 'Q'
  Nenner (gekürzt): [2, 4, 8]
  Primteiler der Nenner: [2]
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 6084
  Ergebnis: alle 6084 Gleichungen erfüllt
  Zeit: 30 ms
==============================================================================
Datei: 3x2x14-r69-f2t-m7.json
  SHA-256: ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: 𝔽₂[t, 1/(t*(t+1))] = 𝔽₂[t, 1/(t*(t+1))], Teilring von 𝔽₂(t)
  Feld ring: 'F2[t,1/(t*(t+1))]'
  verschiedene Nenner nach Kürzen: 8
    Nenner t = t  (137 Koeffizienten)
    Nenner t+1 = (t+1)  (290 Koeffizienten)
    Nenner t^2 = t^2  (28 Koeffizienten)
    Nenner t^2+1 = (t+1)^2  (100 Koeffizienten)
    Nenner t^2+t = t*(t+1)  (93 Koeffizienten)
    Nenner t^3+t = t*(t+1)^2  (18 Koeffizienten)
    Nenner t^3+t^2 = t^2*(t+1)  (12 Koeffizienten)
    Nenner t^4+t^2 = t^2*(t+1)^2  (2 Koeffizienten)
  Nenner wie geschrieben: dieselben
  irreduzible Nennerfaktoren: t (Grad 1, höchste Vielfachheit 2), t+1 (Grad 1, höchste Vielfachheit 2)
  Befund (Format): zusätzliche Schlüssel auf oberster Ebene: ['parameter', 'nonzero'] (9.2.1)
  Befund (Format): ring 'F2[t,1/(t*(t+1))]' liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))
  Hinweis: alle Nenner sind Produkte der in ring erlaubten Faktoren ['t', 't+1']
  Hinweis: Feld parameter = 't' passt zur Variablen in ring
  Hinweis: Feld nonzero ['t', 't+1']: stimmt mit den irreduziblen Nennerfaktoren überein
  Hinweis: gemeinsame Nenner: u 1, v 1, w t^2*(t+1)^2
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 7056
  Ergebnis: alle 7056 Gleichungen erfüllt
  Zeit: 54 ms
==============================================================================
Datei: 3x2x14-r69-q-m7.json
  SHA-256: e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: ℚ
  Feld ring: 'Q'
  Nenner (gekürzt): [2, 4]
  Primteiler der Nenner: [2]
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 7056
  Ergebnis: alle 7056 Gleichungen erfüllt
  Zeit: 27 ms
==============================================================================
Datei: 3x2x15-r74-f2t.json
  SHA-256: 6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: 𝔽₂[t, 1/(t*(t+1))] = 𝔽₂[t, 1/(t*(t+1))], Teilring von 𝔽₂(t)
  Feld ring: 'F2[t,1/(t*(t+1))]'
  verschiedene Nenner nach Kürzen: 10
    Nenner t = t  (118 Koeffizienten)
    Nenner t+1 = (t+1)  (67 Koeffizienten)
    Nenner t^2 = t^2  (56 Koeffizienten)
    Nenner t^2+1 = (t+1)^2  (37 Koeffizienten)
    Nenner t^2+t = t*(t+1)  (97 Koeffizienten)
    Nenner t^3 = t^3  (3 Koeffizienten)
    Nenner t^3+t = t*(t+1)^2  (22 Koeffizienten)
    Nenner t^3+t^2 = t^2*(t+1)  (39 Koeffizienten)
    Nenner t^4+t^2 = t^2*(t+1)^2  (3 Koeffizienten)
    Nenner t^4+t^3 = t^3*(t+1)  (4 Koeffizienten)
  Nenner wie geschrieben: dieselben
  irreduzible Nennerfaktoren: t (Grad 1, höchste Vielfachheit 3), t+1 (Grad 1, höchste Vielfachheit 2)
  Befund (Format): zusätzliche Schlüssel auf oberster Ebene: ['parameter', 'nonzero'] (9.2.1)
  Befund (Format): ring 'F2[t,1/(t*(t+1))]' liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))
  Hinweis: alle Nenner sind Produkte der in ring erlaubten Faktoren ['t', 't+1']
  Hinweis: Feld parameter = 't' passt zur Variablen in ring
  Hinweis: Feld nonzero ['t', 't+1']: stimmt mit den irreduziblen Nennerfaktoren überein
  Hinweis: gemeinsame Nenner: u 1, v 1, w t^3*(t+1)^2
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 8100
  Ergebnis: alle 8100 Gleichungen erfüllt
  Zeit: 37 ms
==============================================================================
Datei: 3x2x15-r74-gf3.json
  SHA-256: ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(3)
  Feld ring: 'GF(3)'
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 8100
  Ergebnis: alle 8100 Gleichungen erfüllt
  Zeit: 8 ms
==============================================================================
Datei: 3x2x15-r74-gf4.json
  SHA-256: bc228c098572e8308a57e729c738b060442ce5f8816524b27919fbae132f5b9b
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(4) = GF(2)[X]/(X^2+X+1), Kodierung 0 = 0, 1 = 1, 2 = X, 3 = X+1
  Feld ring: 'GF(4), 2 = X, 3 = X+1, X^2 = X+1'
  Befund (Format): ring 'GF(4), 2 = X, 3 = X+1, X^2 = X+1' liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 8100
  Ergebnis: alle 8100 Gleichungen erfüllt
  Zeit: 9 ms
==============================================================================
Datei: 3x2x15-r74-q.json
  SHA-256: 9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: ℚ
  Feld ring: 'Q'
  Nenner (gekürzt): [2, 4, 8]
  Primteiler der Nenner: [2]
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 8100
  Ergebnis: alle 8100 Gleichungen erfüllt
  Zeit: 20 ms
==============================================================================
Datei: 3x2x16-r79-f2t.json
  SHA-256: 830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: 𝔽₂[t, 1/(t*(t+1))] = 𝔽₂[t, 1/(t*(t+1))], Teilring von 𝔽₂(t)
  Feld ring: 'F2[t,1/(t*(t+1))]'
  verschiedene Nenner nach Kürzen: 10
    Nenner t = t  (124 Koeffizienten)
    Nenner t+1 = (t+1)  (152 Koeffizienten)
    Nenner t^2 = t^2  (69 Koeffizienten)
    Nenner t^2+1 = (t+1)^2  (35 Koeffizienten)
    Nenner t^2+t = t*(t+1)  (135 Koeffizienten)
    Nenner t^3 = t^3  (6 Koeffizienten)
    Nenner t^3+t = t*(t+1)^2  (25 Koeffizienten)
    Nenner t^3+t^2 = t^2*(t+1)  (31 Koeffizienten)
    Nenner t^4+t^2 = t^2*(t+1)^2  (4 Koeffizienten)
    Nenner t^4+t^3 = t^3*(t+1)  (1 Koeffizienten)
  Nenner wie geschrieben: dieselben
  irreduzible Nennerfaktoren: t (Grad 1, höchste Vielfachheit 3), t+1 (Grad 1, höchste Vielfachheit 2)
  Befund (Format): zusätzliche Schlüssel auf oberster Ebene: ['parameter', 'nonzero'] (9.2.1)
  Befund (Format): ring 'F2[t,1/(t*(t+1))]' liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))
  Hinweis: alle Nenner sind Produkte der in ring erlaubten Faktoren ['t', 't+1']
  Hinweis: Feld parameter = 't' passt zur Variablen in ring
  Hinweis: Feld nonzero ['t', 't+1']: stimmt mit den irreduziblen Nennerfaktoren überein
  Hinweis: gemeinsame Nenner: u 1, v 1, w t^3*(t+1)^2
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 9216
  Ergebnis: alle 9216 Gleichungen erfüllt
  Zeit: 34 ms
==============================================================================
Datei: 3x2x16-r79-gf2.json
  SHA-256: ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(2)
  Feld ring: 'GF(2)'
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 9216
  Ergebnis: alle 9216 Gleichungen erfüllt
  Zeit: 12 ms
==============================================================================
Datei: 3x2x16-r79-gf3.json
  SHA-256: 9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(3)
  Feld ring: 'GF(3)'
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 9216
  Ergebnis: alle 9216 Gleichungen erfüllt
  Zeit: 8 ms
==============================================================================
Datei: 3x2x16-r79-gf4.json
  SHA-256: bad29183ef64b53636e1ef0f64274212931c9eeb628759ce379532cd95712902
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(4) = GF(2)[X]/(X^2+X+1), Kodierung 0 = 0, 1 = 1, 2 = X, 3 = X+1
  Feld ring: 'GF(4), 2 = X, 3 = X+1, X^2 = X+1'
  Befund (Format): ring 'GF(4), 2 = X, 3 = X+1, X^2 = X+1' liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 9216
  Ergebnis: alle 9216 Gleichungen erfüllt
  Zeit: 10 ms
==============================================================================
Datei: 3x2x16-r79-q.json
  SHA-256: 2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: ℚ
  Feld ring: 'Q'
  Nenner (gekürzt): [2, 4, 8]
  Primteiler der Nenner: [2]
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 9216
  Ergebnis: alle 9216 Gleichungen erfüllt
  Zeit: 20 ms
==============================================================================
Datei: 3x2x17-r84-gf2.json
  SHA-256: 88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(2)
  Feld ring: 'GF(2)'
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 10404
  Ergebnis: alle 10404 Gleichungen erfüllt
  Zeit: 11 ms
==============================================================================
Datei: 3x2x18-r89-gf2.json
  SHA-256: 897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(2)
  Feld ring: 'GF(2)'
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 11664
  Ergebnis: alle 11664 Gleichungen erfüllt
  Zeit: 9 ms
==============================================================================
Datei: 3x2x25-r123-f2t-f27.json
  SHA-256: 906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: 𝔽₂(t), rationale Funktionen über GF(2)
  Feld ring: 'F2(t), polynomial expressions with coefficients mod 2, ^ denotes exponent'
  verschiedene Nenner nach Kürzen: 7
    Nenner t = t  (356 Koeffizienten)
    Nenner t+1 = (t+1)  (550 Koeffizienten)
    Nenner t^2 = t^2  (35 Koeffizienten)
    Nenner t^2+1 = (t+1)^2  (212 Koeffizienten)
    Nenner t^2+t = t*(t+1)  (62 Koeffizienten)
    Nenner t^3+t = t*(t+1)^2  (6 Koeffizienten)
    Nenner t^4+t^2 = t^2*(t+1)^2  (2 Koeffizienten)
  Nenner wie geschrieben: dieselben
  irreduzible Nennerfaktoren: t (Grad 1, höchste Vielfachheit 2), t+1 (Grad 1, höchste Vielfachheit 2)
  Befund (Format): fehlende Pflichtfelder: ['origin']
  Befund (Format): ring 'F2(t), polynomial expressions with coefficients mod 2, ^ denotes exponent' liegt außerhalb von Abschnitt 4 (Formatversion 1 kennt nur Z, Q, GF(p))
  Hinweis: gemeinsame Nenner: u t^2*(t+1), v 1, w t^2*(t+1)^2
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 22500
  Ergebnis: alle 22500 Gleichungen erfüllt
  Zeit: 119 ms
==============================================================================
Datei: 3x2x25-r123-gf3-f27.json
  SHA-256: fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: GF(3)
  Feld ring: 'GF(3)'
  Befund (Format): fehlende Pflichtfelder: ['origin']
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 22500
  Ergebnis: alle 22500 Gleichungen erfüllt
  Zeit: 22 ms
==============================================================================
Datei: 3x2x25-r123-q-f27.json
  SHA-256: be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2
  SHA-256 gleich dem Tabellenwert
  Zahlbereich: ℚ
  Feld ring: 'Q'
  Nenner (gekürzt): [2, 3, 6]
  Primteiler der Nenner: [2, 3]
  Hinweis: zweiter Rechenweg (direkt im Körper, ohne gemeinsame Nenner): 0 Verletzungen
  Gleichungen nachgerechnet: 22500
  Ergebnis: alle 22500 Gleichungen erfüllt
  Zeit: 59 ms
==============================================================================
Übersicht
3x2x13-r64-f2t-g2-readable.json | e7f091693f33663594b1150d0800c2939c0ee9f16fd18eb5ed9074445ca78e0e | gleich | 𝔽₂(t), rationale Funktionen über GF(2) | 6084 | alle 6084 Gleichungen erfüllt | t (Vielfachheit bis 2), t+1 (Vielfachheit bis 2) | 3
3x2x13-r64-q-from3.json | e3919a9e7778e2ca87ec2d44c54d1b5c3301a558be723178a4ddf9680d677687 | gleich | ℚ | 6084 | alle 6084 Gleichungen erfüllt | Primteiler der Nenner: [2] | 0
3x2x14-r69-f2t-m7.json | ebdd3d2868d0b21a924dc076b35cc17fea46b2c84c8cd7076ab81ffa55f47bb2 | gleich | 𝔽₂[t, 1/(t*(t+1))] = 𝔽₂[t, 1/(t*(t+1))], Teilring von 𝔽₂(t) | 7056 | alle 7056 Gleichungen erfüllt | t (Vielfachheit bis 2), t+1 (Vielfachheit bis 2) | 2
3x2x14-r69-q-m7.json | e112153584e4c23ba4ecdd67acdd35ce6ce131991c459c260e90a26f99c015ec | gleich | ℚ | 7056 | alle 7056 Gleichungen erfüllt | Primteiler der Nenner: [2] | 0
3x2x15-r74-f2t.json | 6c68b7a8bb93827124c40b6c65ceefc92221e0186cd5a972172f6e7aa307db15 | gleich | 𝔽₂[t, 1/(t*(t+1))] = 𝔽₂[t, 1/(t*(t+1))], Teilring von 𝔽₂(t) | 8100 | alle 8100 Gleichungen erfüllt | t (Vielfachheit bis 3), t+1 (Vielfachheit bis 2) | 2
3x2x15-r74-gf3.json | ee9699b9264727f877a2ed21e2e48148e231e6737b9f37e87396f1e4b0ee703b | gleich | GF(3) | 8100 | alle 8100 Gleichungen erfüllt |  | 0
3x2x15-r74-gf4.json | bc228c098572e8308a57e729c738b060442ce5f8816524b27919fbae132f5b9b | gleich | GF(4) = GF(2)[X]/(X^2+X+1), Kodierung 0 = 0, 1 = 1, 2 = X, 3 = X+1 | 8100 | alle 8100 Gleichungen erfüllt |  | 1
3x2x15-r74-q.json | 9881d13ec2804c646bcc1b5b2ce7c5b89e452a06c4330716450cf500ef31e5a1 | gleich | ℚ | 8100 | alle 8100 Gleichungen erfüllt | Primteiler der Nenner: [2] | 0
3x2x16-r79-f2t.json | 830649916b08c8374bd0b4e5250f5dafba1c32f533fceab3a2579b27b9f1294d | gleich | 𝔽₂[t, 1/(t*(t+1))] = 𝔽₂[t, 1/(t*(t+1))], Teilring von 𝔽₂(t) | 9216 | alle 9216 Gleichungen erfüllt | t (Vielfachheit bis 3), t+1 (Vielfachheit bis 2) | 2
3x2x16-r79-gf2.json | ce5e9d5f50a8953af043b2a003c835d4504919354faee664b4fced3e287d11ef | gleich | GF(2) | 9216 | alle 9216 Gleichungen erfüllt |  | 0
3x2x16-r79-gf3.json | 9f9f513776ea4227907abe95d97015297141aa412d0bda707c150e936783e467 | gleich | GF(3) | 9216 | alle 9216 Gleichungen erfüllt |  | 0
3x2x16-r79-gf4.json | bad29183ef64b53636e1ef0f64274212931c9eeb628759ce379532cd95712902 | gleich | GF(4) = GF(2)[X]/(X^2+X+1), Kodierung 0 = 0, 1 = 1, 2 = X, 3 = X+1 | 9216 | alle 9216 Gleichungen erfüllt |  | 1
3x2x16-r79-q.json | 2f2d7eb6a782bae732790410eb7bea5f2c1c41ca1304bfad4e1f1245d737be93 | gleich | ℚ | 9216 | alle 9216 Gleichungen erfüllt | Primteiler der Nenner: [2] | 0
3x2x17-r84-gf2.json | 88dc55d7d64112dbb58a405dfa58450c6d1aa23012e03128baeb0919f003dd70 | gleich | GF(2) | 10404 | alle 10404 Gleichungen erfüllt |  | 0
3x2x18-r89-gf2.json | 897a422d743c5c7c8e47ee56c9c4a01886feb95a6eba30bc49d374340a80d71c | gleich | GF(2) | 11664 | alle 11664 Gleichungen erfüllt |  | 0
3x2x25-r123-f2t-f27.json | 906050142ce4e91b1533f5c527f7faa5b00af8cf202e2d1d776106b2866fcf99 | gleich | 𝔽₂(t), rationale Funktionen über GF(2) | 22500 | alle 22500 Gleichungen erfüllt | t (Vielfachheit bis 2), t+1 (Vielfachheit bis 2) | 2
3x2x25-r123-gf3-f27.json | fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35 | gleich | GF(3) | 22500 | alle 22500 Gleichungen erfüllt |  | 1
3x2x25-r123-q-f27.json | be13184f457cafe379fc9c19ce80c1af3c26d719c43be213c201dda8598f76d2 | gleich | ℚ | 22500 | alle 22500 Gleichungen erfüllt | Primteiler der Nenner: [2, 3] | 0
Gesamtzeit: 579 ms
Gesamtergebnis: alle nachgerechneten Dateien erfüllen alle Gleichungen
```
