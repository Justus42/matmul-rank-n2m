Außerhalb der Stufen, ungeprüft, kein Status.

# opus-nachbau-c12-lifts · Unabhängiger Nachbau der zwei Grad-eins-Lifts von C₁₂ Nr. 2

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-nachbau-c12-lifts.md](auftrag-opus-nachbau-c12-lifts.md), Auftragsnummer `opus-nachbau-c12-lifts`. **Lesestand:** [`21d7892e1eac6d98bdab7bf48e2d162481995702`](https://github.com/Justus42/matmul-rank-n2m/commit/21d7892e1eac6d98bdab7bf48e2d162481995702) auf `main`, der Merge mit dem Auftrag. **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. Rechenblöcke einzeln höchstens 9 min 19 s (Wanduhr, vier Kerne), alle Blöcke zusammen etwa 50 min; Arbeitszeit insgesamt etwa zwei Stunden. Die Zeiten der Referenzläufe stehen in [ref/timings.txt](opus-nachbau-c12-lifts/ref/timings.txt).

**Gegenstand.**
- Fall 1: [chatgpt-c12-gemeinsamer-lift.md](chatgpt-c12-gemeinsamer-lift.md) mit [ausgabe.txt](chatgpt-c12-gemeinsamer-lift/ausgabe.txt), Nr. 2, Einzelatom, Grad eins.
- Fall 2: [chatgpt-c12-atomreste.md](chatgpt-c12-atomreste.md) §2 mit [coverage.txt](chatgpt-c12-atomreste/coverage.txt) und [trio.txt](chatgpt-c12-atomreste/trio.txt), Nr. 2, Dreieratom, Grad eins.

**Eigener Prüfer** unter [opus-nachbau-c12-lifts/](opus-nachbau-c12-lifts/), Python ohne fremde Pakete:
- [algebra.py](opus-nachbau-c12-lifts/algebra.py): Räume, Tensoren, symmetrische Zerlegung.
- [lift.py](opus-nachbau-c12-lifts/lift.py): Zustände, Gültigkeit, Verträglichkeit, Pivot-Verzweigung.
- [case1.py](opus-nachbau-c12-lifts/case1.py), [case2.py](opus-nachbau-c12-lifts/case2.py): Aufbau der beiden Fälle, Seeds, Läufe.
- [control.py](opus-nachbau-c12-lifts/control.py): Positivkontrolle der Verzweigung.
- [verify.py](opus-nachbau-c12-lifts/verify.py): zweite, unabhängige Nachrechnung der Zeugen.
- [compare.py](opus-nachbau-c12-lifts/compare.py): Vergleich mit den Referenzausgaben und den Originalausgaben.
- [run.sh](opus-nachbau-c12-lifts/run.sh): Stichprobenmodus als Standard, `--full` für den vollen Lauf.
- Referenzausgaben in [ref/](opus-nachbau-c12-lifts/ref/).

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit dem eigenen Prüfer. *übernommen*: aus den genannten Berichten, hier nicht nachgerechnet. Eine Kennzeichnung gilt bis zur nächsten.

**Reihenfolge.** Ich habe den Prüfer allein aus der Prosa der beiden Berichte und ihren Eingängen gebaut. Gelesen habe ich [opus-moonshot-c12.md](opus-moonshot-c12.md), [codex-astra-c12-rest3.md](codex-astra-c12-rest3.md), [chatgpt-c12-restfaelle.md](chatgpt-c12-restfaelle.md) §1 und [chatgpt-c12-singulaere-projektion.md](chatgpt-c12-singulaere-projektion.md) §§1, 4. Den Originalcode (`lift.cpp`, `tl_fast.cpp`) habe ich erst gelesen, als Fall 1 vollständig gelaufen war.

---

# Teil 1: Urteil

## Kurzfassung

| Fall | Urteil |
|---|---|
| 1: Nr. 2, Einzelatom, Grad eins | **trägt.** Alle 27 Seeds laufen ohne Treffer durch, auch in der zweiten Normierung (160, 161). Die Höchstwerte des Berichts sind ausdrücklich auf seine Blätter beschränkt und stimmen so. Die Normalform, die 414 Produkte und die 27 Seeds sind aus der Prosa nachgerechnet. |
| 2: Nr. 2, Dreieratom, Grad eins | **trägt mit Korrektur.** Der Ausschluss trägt: Alle 126 Seeds laufen ohne Treffer durch, in beiden Normierungen (1, 160) und (1, 161). Zu korrigieren ist nur die Nebenangabe in der Ergebnistabelle, „an vollständigen Blättern Ausgaberang höchstens 10“. Es gibt gültige volle Belegungen mit Ausgaberang **11** (sieben Seeds), unabhängig nachgerechnet. Richtig ist die Einschränkung aus dem Fließtext von §2: „unter den vollständig geprüften Blättern“. Am Ausschluss ändert das nichts, denn nötig wäre Rang 15. |

Die Seed-Zahlen und Produktzahlen der Berichte habe ich aus der Prosa nachgebaut, ohne den Code zu lesen, und sie stimmen in beiden Fällen. Die Abweichungen bei den Höchstwerten haben ihre Ursache in der **Suche**, nicht in Prosa oder Modell. Beide Prüfer erreichen verschiedene volle Zustände, und die Berichte nennen Maxima nur über die Zustände, die ihr Prüfer erreicht (§6).

## 1. Gemeinsames Modell (hergeleitet aus der Prosa)

**Übernommen.** Aus dem Projektionsschritt beider Berichte stammen drei Dinge. Das Bild von M ist der Matrixraum ⟨160, 1⟩ (h = 2). Die projizierten Stiftkoeffizienten (x̄, ȳ) sind in Fall 1 (1, 161) oder (160, 161), in Fall 2 linear unabhängig. Ihren Herkunftslauf (`projection.cpp`, `trio.cpp` mit Astras Orbitgeneratoren) habe ich nicht nachgebaut. Ebenfalls übernommen sind die Rahmeneingänge der Berichte: 43 Y-Produkte und 16 Ω-Produkte, die Fehlerform vom Grad eins, die Normalform der Y-Atome und der Y-Spann aus den Farbräumen.

**Hergeleitet.** Mit diesen Eingängen ist der Raum endlich und klein:
- V = F₂³, Λ = F₂⁵. Die Basis ist e₀ = A, ein Urbild der Matrix 1, dann e₁ = D, ein Urbild von 160, dann drei Vektoren von C = ker M. Die Stiftkoeffizienten sind selbst Basisvektoren: In Fall 1 ist x = A und y = A + D, in Fall 2 x = A und y = D. Das ist eine Wahl der Basis, keine Einschränkung.
- X = ker(P ⊗ λ ↦ M(λ)P) = V⊗C ⊕ L⊗A ⊕ ⟨d₀⟩⊗D. Dabei ist L = ⟨2, 4⟩ und d₀ = 1, und es gilt dim X = 12. Weiter ist E = V⊗X mit dim E = 36.
- Λ_P = {λ : M(λ)P = 0} hat die Dimension 4 für P ∈ {1, 2, 4, 6} und 3 für P ∈ {3, 5, 7}. B_max = Σ_P PPᵀ⊗Λ_P hat die Dimension 22 und enthält jedes zulässige B.
- Ein Produkt ist (a, b, q, p). Sein Pfad ist (a⊗q, b⊗p, (a+b)⊗(q+p)) und sein vierter Wert ist a⊗p, beides in V⊗V⊗Λ, also mit 45 Bit.
- Ω-Produkte vom Grad eins sind q = a⊗η + d⊗x und p = b⊗η + d⊗y mit q, p ∈ X. Bei d = 0 sind sie inaktiv mit η ≠ 0, bei d ≠ 0 aktiv. Die Signatur ist die Klasse des Pfads modulo symmetrischer Tensoren. Für aktive Produkte entspricht sie (a×d, b×d).
- Ein Zustand ist eine Belegung der Farbräume Λ_{P,c} ⊆ Λ_P für P = 1..7 und c = 0, 1, 2. Dazu gehören B_c = Σ_P PPᵀ⊗Λ_{P,c} und B = B₀ + B₁ + B₂.
- Ein Zustand ist gültig, wenn vier Bedingungen gelten:
  - Die drei Farben sind an jedem Punkt direkt.
  - Die sieben Punktsummen W_P haben trivialen Schnitt. Das ist genau die Direktheit über die Punkte, denn die einzige Relation der sieben PPᵀ ist ihre Summe.
  - Die Dimensionssumme ist höchstens das Budget: 21 in Fall 1, 20 in Fall 2.
  - In Fall 2 liegt zusätzlich P⊗R nicht in B.

  Alle vier Bedingungen sind monoton: Hinzufügen repariert keine verletzte.
- Verträglichkeit eines Ω-Produkts w: Die Signatur bestimmt die Koeffizienten bezüglich der Referenzen. In jedem Kanal muss der Rest Π_c(w) − Σ coef · Π_c(ref) in B_c liegen. Seine Darstellung Σ_P PPᵀ⊗t_P ist eindeutig bis auf einen gemeinsamen Vektor μ an allen sieben Punkten. Die zulässigen μ bilden eine Nebenklasse von C. Alle acht Verschiebungen werden durchprobiert, Lemma S wird nicht benutzt. Der korrigierte vierte Wert ist z_w = w₄ − Σ coef · ref₄.
- Ziel: Z + B = E bei voller Dimension von B. Dabei ist Z der Spann der z_w aller verträglichen Produkte, in Fall 2 zusammen mit P⊗R. Das ist die Brent-Bedingung: Der Pfadkern der 59 Produkte erreicht alle 36 Zielrichtungen.

## 2. Suche (eigener Entwurf)

**Hergeleitet.** Die Suche verzweigt nach Produkten, nicht nach Punkten. Ein früherer Nachbau ([V-C12-nr2-grad1-punktlift](../../versuche/V-C12-nr2-grad1-punktlift.md)) ist an der Zuweisung Punkt für Punkt gescheitert.
1. **Seeds.** Ich projiziere längs C, also Λ → Λ/C. Der Quotient von E′ nach B_max und den inaktiven vierten Werten hat vier Dimensionen, dazu kommen die Signaturen. Jede Lösung enthält deshalb fünf aktive Produkte verschiedener Typen, deren Zeilen mit dem Atom vollen Rang haben: 6 in Fall 1, 7 in Fall 2. Ein Seed ist eine solche Fünfermenge, Seeds werden modulo des Tauschs 4 ↔ 6 gezählt. Diese Symmetrie ist e₃ ↦ e₂ + e₃. Sie fixiert d₀, L und den Atompunkt 3.
2. **Referenzen.** Die Referenz r ist das erste Seed-Produkt, dessen Signatur nicht im Spann der Atomsignaturen liegt. Die C-Anteile von Atom und r werden bis auf GL(C) aufgezählt: 16 Bahnen in Fall 1 für (τ, υ, η_r), 50 in Fall 2 für (τ, υ, ρ, η_r) mit ρ ≠ 0. Die übrigen vier Seed-Produkte kommen mit allen acht Hebungen und allen gültigen Verschiebungen dazu. Zustände werden modulo des Stabilisators in GL(C) gemerkt.
3. **Pivot-Verzweigung.** Ist Z + B_max ≠ E, so wähle ich eine Linearform φ, die auf Z + B_max verschwindet, aber nicht auf E. Da B ⊆ B_max, enthält jede Lösung oberhalb des Zustands ein verträgliches Produkt w mit φ(z_w) = 1. Verzweigt wird über alle solchen w und alle Arten, w verträglich zu machen. Ist Z + B_max = E, so verzweige ich mit φ auf Z + B zusätzlich über einzelne reine Vektoren. Ein Blatt mit Z + B = E wäre ein Treffer.
4. **Schranke.** Ein Zustand fällt weg, wenn Z + B_max zusammen mit den z_w aller noch möglichen Produkte E nicht erreicht. Noch möglich heißt: Das Produkt lässt sich aus dem Zustand gültig verträglich machen. Beide Eigenschaften sind monoton, darum prüft ein Kind nur die Liste seines Elternknotens.

Vollständigkeit: Jede Lösung enthält einen Seed (1.) und eine Referenz in Seed-Normalform (2.). Ab dem Seed folgt sie einem Zweig von 3., weil jeder Schritt nur Vektoren hinzufügt, die in der Lösung schon liegen. Die Schranke 4. ist notwendig. Die Pivot-Verzweigung ist nur für einen festen Zielraum vollständig, nicht für ein bloßes Rangziel; darauf ist die Kontrolle in §5 abgestimmt.

## 3. Fall 1: Einzelatom

**Nachgerechnet** ([ref/case1-full.txt](opus-nachbau-c12-lifts/ref/case1-full.txt)).
- Aktive Rahmen (a, b, d) mit q, p ∈ X gibt es 21, jeder mit 8 Hebungen. Neun davon haben Signatur der Form (n, 0), also d = b. Es sind genau die Typen I–III der Tabelle in §2 des Berichts, mit denselben η (D, A + D, A). Die anderen zwölf liegen nicht in der Signaturebene. Inaktive Produkte gibt es 342, zusammen 9 · 8 + 342 = **414**, wie im Bericht.
- Einzelstelle: Nur a ∈ {3, 5, 7} mit d ≡ d₀ ist mit X verträglich. Normiert ist a = 3, d = 1, τ, υ ∈ A + C frei. Das passt zu „survivor … left 3/5/7“ in `ausgabe.txt`.
- Seeds: **54**, modulo 4 ↔ 6 **27**, wie im Bericht. Lässt man alle 21 Rahmentypen zu, entstehen dieselben 54. Die Ebene (n, 0) ist also bei gegebenem Koeffizientenpaar erzwungen, nicht gewählt.
- Lauf: 27 von 27 Seeds, 66 894 Knoten, **kein Treffer**. Laufzeit 1 min 53 s mit vier Kernen.
- In der zweiten Normierung (x̄, ȳ) = (160, 161): wieder 54 bzw. 27 Seeds, 69 189 Knoten, kein Treffer ([ref/case1-xy160161.txt](opus-nachbau-c12-lifts/ref/case1-xy160161.txt)). An vollen Zuständen höchstens 11 verträgliche Produkte und Ausgaberang 9.

**Maxima.** Die höchsten Werte an vollen Zuständen, also bei Dimensionssumme 21, sind:
- mit der gemeinsamen Schranke 11 verträgliche Ω-Produkte und Ausgaberang 8;
- mit der schwächeren, kanalweisen Schranke (`C12_BOUND=channel`, Seed 5) **11 und 9** ([ref/case1-channel-seed5.txt](opus-nachbau-c12-lifts/ref/case1-channel-seed5.txt)).

`verify.py` rechnet den Zeugen unabhängig nach und findet 11 und 9. Der Bericht nennt „zehn passende Ω-Produkte und Rang acht“ an den Blättern, die sein Prüfer vollständig durchläuft. Das stimmt als Aussage über die von seiner Suche erreichten Blätter, und der Bericht schränkt es selbst so ein. Ein Maximum über alle gültigen vollen Belegungen ist es nicht. Der Ausschluss braucht Rang 15 und berührt das nicht.

## 4. Fall 2: Dreieratom

**Hergeleitet.** Das Dreieratom liegt am Punkt P mit Rest d:
- t₁ = (P, 0, L, M + R), t₂ = (0, P, L + R, M), t₃ = (P, P, L, M).
- L = P⊗τ + d⊗x, M = P⊗υ + d⊗y, R = P⊗ρ mit ρ ∈ C, ρ ≠ 0.
- Das Programm prüft zwei Gleichungen: Die drei Pfade summieren sich zu null, und die vierten Werte summieren sich zu P⊗R.
- Nur P ∈ {3, 5, 7} mit d ≡ 1 ist mit X verträglich, normiert ist P = 3, d = 1.
- Referenzen sind t₁, t₂ und r. Das Budget ist 20, und P⊗R zählt zum Pfadkern und darf nicht in B liegen.

**Nachgerechnet** ([ref/case2-block1.txt](opus-nachbau-c12-lifts/ref/case2-block1.txt), [ref/case2-block2.txt](opus-nachbau-c12-lifts/ref/case2-block2.txt)).
- In der Normierung (x̄, ȳ) = (1, 160):
  - 21 aktive Rahmen. Alle 252 Seeds liegen in **einer** Signaturebene {0, 4, 18, 22, 32, 36, 50, 54}, und in ihr liegen **13** aktive Typen. Das ergibt 13 · 8 + 342 = **446** Produkte, modulo 4 ↔ 6 **126** Seeds, wie im Bericht.
  - Lauf: 126 von 126 Seeds in zwei Blöcken (9 min 19 s und 5 min 11 s), 1 390 111 Knoten, 712 037 volle Zustände, **kein Treffer**. Für 13 Seeds erreicht die Suche keinen vollen Zustand: Die Schranke schneidet vorher alles ab.
- In der Normierung (1, 161) des Originals sind die 13 Typen genau die `keys` von `tl_fast.cpp`. Seeds wieder 252 bzw. 126. Lauf: 126 von 126 Seeds ([ref/case2-xy161-block1.txt](opus-nachbau-c12-lifts/ref/case2-xy161-block1.txt), [ref/case2-xy161-block2.txt](opus-nachbau-c12-lifts/ref/case2-xy161-block2.txt)), 1 397 548 Knoten, **kein Treffer**. Auch hier haben 13 Seeds keinen vollen Zustand.

**Maxima.** An vollen Zuständen (Dimensionssumme 20) gibt es höchstens **19** verträgliche Ω-Produkte, wie im Bericht, aber Ausgaberang bis **11**. Rang 11 erreichen sieben Seeds (Seed-Indizes 2, 10, 18, 26, 30, 34, 42 meiner Zählung), jeweils mit 14 verträglichen Produkten. `verify.py` rechnet alle Zeugen unabhängig nach (§5). In der Normierung (1, 161) des Originals ergeben sich dieselben Höchstwerte 19 und 11. Der Bericht nennt im Fließtext „bis zu 19 Ω-Kandidaten“ und Rang 10 „unter den vollständig geprüften Blättern“, in der Tabelle ohne diesen Zusatz. Die Zustände mit Rang 11 haben weniger als 16 verträgliche Produkte. Das Original schneidet solche Zustände an der Kappe von 16 Kandidaten ab, bevor sie Blatt werden. Das erklärt, warum sie dort nicht vorkommen (§6). Gemessen wird dasselbe: der Rang der korrigierten vierten Werte modulo B, ohne P⊗R.

## 5. Kontrollen

**Nachgerechnet.**
- **Positivkontrolle der Verzweigung** ([ref/control-case1.txt](opus-nachbau-c12-lifts/ref/control-case1.txt), [ref/control-case2-0.txt](opus-nachbau-c12-lifts/ref/control-case2-0.txt)). Für jeden Startzustand eines Seeds zähle ich zuerst ohne Schranke alle Zustände auf, die durch rangerhöhende Produkte erreichbar sind. Das ergibt den höchsten Rang k modulo B_max und einen Zustand, der ihn erreicht. Dann muss die Pivot-Suche mit dessen Spann als Zielraum einen Treffer finden. Mit diesem Spann plus einer weiteren Richtung von E darf sie keinen finden.
  - Fall 1, Seeds 0 und 12: 2041 Startzustände (ohne Kanonisierung gezählt), alle 2041 stimmig. Der höchste Rang modulo B_max ist 9, wie in der Suche.
  - Fall 2, Seed 0: 147 Startzustände, alle 147 stimmig, höchster Rang 9. Im Stichprobenmodus läuft die Kontrolle für Fall 1, Seed 0.

  Eine erste Fassung der Kontrolle verlangte nur „Rang ≥ k“. Dafür ist die Pivot-Verzweigung nicht vollständig, und die Kontrolle schlug fehl. Fehlerhaft war die Kontrolle, nicht die Suche: Das Argument aus §2 gilt für einen festen Zielraum, und die Suche verlangt den festen Zielraum E.
- **Zeugen.** Jede Seed-Zeile hat eine `WITNESS`-Zeile mit dem vollen Zustand, der den höchsten Ausgaberang erreicht. `verify.py` rechnet diese Zustände ohne die Verschiebungsbuchhaltung nach:
  - Gültigkeit;
  - Verträglichkeit als Zugehörigkeit des 135-Bit-Pfads zu ∏ B_c + ⟨Referenzpfade⟩;
  - den Rang als Dimension des Pfadkerns des ganzen Spanns minus dim B.

  Ergebnis ([ref/verify-case1.txt](opus-nachbau-c12-lifts/ref/verify-case1.txt), [ref/verify-case2.txt](opus-nachbau-c12-lifts/ref/verify-case2.txt)):
  - Fall 1: 18 von 18 Zeugen mit der Standardschranke, 1 von 1 mit der kanalweisen Schranke (Rang 9), 17 von 17 in der Normierung (160, 161).
  - Fall 2: 59 + 54 = 113 von 113 in (1, 160), 58 + 55 = 113 von 113 in (1, 161).

  Seeds ohne vollen Zustand haben keinen Zeugen.
- **Determinismus.** Die Seed-Zeilen hängen nicht davon ab, welche anderen Seeds im selben Prozess laufen. `compare.py` vergleicht einen neuen Lauf zeilenweise mit `ref/`, ohne Laufzeiten.

## 6. Abgleich mit dem Originalcode (nach dem eigenen Lauf gelesen)

**Nachgerechnet.** Das Modell stimmt überein. Der Unterschied liegt nur in der Suchstrategie.
- `nn(p)` in `lift.cpp` ist Λ_P. Bei `A = 16`, `D = 8` sind die drei niedrigen Bits C.
- `gen(P, j, k)` erzeugt die Typen I–III mit den Hebungen k ∈ C, gleich meiner Tabelle.
- `sing(t, u)` ist q = 2⊗A + 3⊗t, p = 1⊗D + 2⊗A + 3⊗u mit t, u ∈ C. Ausmultipliziert ist das meine Einzelstelle mit τ = A + t, υ = A + u.
- `Space::add` prüft dieselben drei Bedingungen: Direktheit am Punkt, gemeinsamer Schnitt, Budget.
- `split` und die Schleife über `q` sind die Zerlegung mit gemeinsamer Verschiebung. Beide C-Normierungen (`bound`, `next_r`) sind dieselbe kanonische Erweiterung wie meine Bahnvertreter.
- `tl_fast.cpp` baut das Dreieratom wie oben, mit (x̄, ȳ) = (1, 161). Seine 13 `keys` sind meine 13 Typen in dieser Normierung.

**Abweichungen, die die Zahlen erklären.**
- Das Original nennt ein Blatt jeden **vollen** Zustand, den die Suche erreicht. Viele davon entstehen schon direkt nach dem Seed („partial good dimensions 21:2248“). Es schneidet stärker, nämlich mit gemeinsamem Optimismus über die Kanäle, „mindestens 16 Kandidaten“ und einem Cliquentest mit Budget. Sein Pivot ist das Koordinatenbit mit den wenigsten Treffern. Darum erreicht es andere volle Zustände als mein Prüfer, und die Höchstwerte an Blättern sind suchabhängig (§3, §4). Die Blattzahlen 5260 und die Knotenzahlen sind nicht vergleichbar und werden nicht verglichen.
- In Fall 2 prüft das Original P⊗R ∉ B nur in der Form ρ ∉ W₃ (`s.p[3]>>triolabel`), also ohne Verschiebung. Das ist schwächer als meine Bedingung und darum als Schnitt zulässig. Am Blatt verlangt es Rang 15 der z_w modulo B ohne P⊗R. Das ist konservativ: Es würde auch einen Fall melden, in dem P⊗R im Spann liegt.
- Die Originalläufe habe ich nicht wiederholt. Verglichen werden ihre abgelegten Ausgaben.

| Größe | Bericht / Ausgabe | eigener Prüfer |
|---|---|---|
| Fall 1: Produkte | 414 (9 Typen · 8 + 342) | 414, dieselben Typen |
| Fall 1: Seeds | 27 | 27 (54 vor Symmetrie) |
| Fall 1: Treffer | keiner | keiner |
| Fall 1: Höchstwerte an vollen Blättern | 10 Produkte, Rang 8 | 11 Produkte, Rang 8 (Standard); Zeuge mit Rang 9 |
| Fall 2: Produkte | 446 (13 Typen · 8 + 342) | 446, dieselben Typen in (1, 161) |
| Fall 2: Seeds | 126 | 126 (252 vor Symmetrie) |
| Fall 2: Treffer | keiner | keiner, in beiden Normierungen |
| Fall 2: Höchstwerte an vollen Blättern | 19 Kandidaten, Rang 10 | 19 Produkte, **Rang 11**, sieben Seeds, nachgerechnet |

---

# Teil 2: Vermutete Punkte

1. **Vermutet: Der Projektionsschritt ist jetzt der einzige rechnerische Eingang beider Lifts ohne Nachbau.** Mein Prüfer übernimmt den Matrixraum ⟨160, 1⟩ und die Koeffizientenpaare. Alles danach habe ich unabhängig nachgebaut: Typen, Atomnormalform, Signaturebene, Seeds und Lift. Die Zahlen 65/951/387 810/2684/12 (Fall 1) und 100/3891/971 730/12 360/36 (Fall 2) stammen allein aus `projection.cpp` bzw. `trio.cpp` mit Astras Orbitgeneratoren. Ein Nachbau dieses Schritts würde die Kette bis zum Ausschluss ganz unabhängig machen.
2. **Vermutet: Lemma S würde beide Lifts stark verkleinern.** Beide Prüfer lassen gemeinsame Verschiebungen μ ≠ 0 zu, also denselben Vektor an allen sieben Punkten einer Farbe. Das Argument in `chatgpt-c12-atomreste.md` §1 schließt eine solche Darstellung mit Lemma S aus, dort für Nr. 1. Gilt das auch hier, so fielen viele Zweige ohne Suche weg. Für den Ausschluss ist das nicht nötig, eine Prüfung wäre aber eine billige zweite Sicht.
3. **Vermutet: Der Abstand zu Rang 15 ist groß und stabil.** Über alle Zustände, die meine Suchen erreichen, liegt der Ausgaberang an vollen Belegungen bei höchstens 11 (Fall 2) bzw. 9 (Fall 1). Die Höchstwerte der Berichte sind suchabhängig, aber keine Suche kommt in die Nähe von 15. Ein globales Maximum über alle gültigen vollen Belegungen habe ich nicht bestimmt.

---

## Lauf

```
bash run.sh          # Stichprobe (Standard): Fall 1 ganz, Fall 2 mit 21 Seeds, Kontrollen, Vergleich
bash run.sh --full   # zusätzlich Fall 2 ganz, in zwei Blöcken zu 63 Seeds
```

**Nachgerechnet.** Der Stichprobenmodus mit gesetztem `PYTHONSAFEPATH=1` endet mit Code 0 nach 6 min 33 s (vier Kerne). Sein Protokoll liegt in [ref/sample-run.txt](opus-nachbau-c12-lifts/ref/sample-run.txt). Der Lauf umfasst:
- Fall 1 ganz;
- Fall 2 mit 21 Seeds;
- Fall 2 in der Normierung (1, 161) mit vier Seeds;
- die Positivkontrolle für Fall 1, Seed 0 (229 von 229 stimmig);
- die Nachrechnung der Zeugen (18 von 18, 20 von 20);
- den Vergleich: alle 52 Seed-Zeilen gleich der Referenz, kein Treffer.

`--full` braucht zusätzlich etwa 15 min für Fall 2. Jeder Block ist ein eigener Prozess mit 30-Minuten-Grenze. Die Zahl der Kerne setzt `JOBS`, Standard ist höchstens vier. Python ab 3.10 mit Standardbibliothek genügt.
