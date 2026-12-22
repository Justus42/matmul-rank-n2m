Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Breite 17 (⟨3,2,17⟩), Dots Angriffsauswahl und M17a über F₂

Grundlage: `opus-m17-defekt.md` (Profile M17a, M17b, M17c bei Länge 83). Alle Berichte unten sind Uploads von Justus aus einem eigenen Dot-Chat, ohne Auftragsdatei im Repo, Lesestand jeweils `df6ce8c` oder `main`.

## Dot: `chatgpt-n2m-angriffsauswahl.md` mit Pilot unter `chatgpt-n2m-angriffsauswahl/` (20.12.2026)

**Ergebnis (übernommen).**
- Vergleich der Breiten 15, 17 und 25. Dots Wahl: Breite 17 (83–84 über jedem Körper), Angriff auf die untere Seite 83. Ein 83er gäbe mit dem 40er bei 8 auch 123 bei 25.
- Pilot oben: Der Schnitt des binären 89ers (m = 18) auf eine Spalte gibt bestenfalls 85, faserweise vollständig über 994 Repräsentanten. Keine Verkürzung des binären 84ers durch einen Austausch in einem Linksfenster bis Dimension drei.
- Vorgeschlagener nächster Schritt: M17a bei (k, L) = (15, 26) über F₂.

**Nachgerechnet (Begleitchat).** Die Eingaben sind gleich den Repo-Dateien (`catalog18.json` ist inhaltlich `katalog-export/bausteine/3x2x18-r89-gf2-binaryTerms18.json`; `cutbase.py` ist `3215-binaer/pruefer/cut.py` mit einer Leerzeile mehr). `pilot.py`, `small17.py` und `verify.py` (Brent, 85er an 10 404, Eingänge an 10 404 und 22 500 Koeffizienten) laufen, alle Ausgaben zeichengleich.

## Dot: `chatgpt-m17a-fano-kanaele.md` mit Prüfer unter `chatgpt-m17a-fano-kanaele/` (20.12.2026)

**Ergebnis (übernommen).**
- Im binären M17a bei (15, 26) gilt D_Ω = G′ mit Dimension zwei. Die geplante Abkürzung D_Ω = 0 ist damit unmöglich.
- S_Y = C_Y, beide zerfallen in die sieben Fano-Blöcke; der Fehlerträger auf Y sitzt in höchstens 2 − u Blöcken.
- Die Ω-Normalen haben in C/C_H Rang mindestens 5 + γ.
- Kein Ausschluss, kein 83er.

**Nachgerechnet (Begleitchat).** `fano.py` läuft, Ausgabe gleich `lauf.txt` (Fano-Ränge und die endliche Plausibilitätskontrolle). `profile_m17.py` ist bis auf eine Leerzeile am Dateiende gleich der Repo-Datei unter `opus-m17-defekt/` (in einer früheren Fassung dieser Notiz stand fälschlich „byte-gleich“).

## Dot: `chatgpt-m17a-normalentraeger.md` mit Prüfer unter `chatgpt-m17a-normalentraeger/` (20.12.2026)

**Ergebnis (übernommen).**
- Bei u = 2 fällt (B, a_b) = (3, 1): Die sieben Normalenklassen müssen zusammen mindestens sechs effektive Trägerdimensionen liefern, D kann unter dem Normalenquotienten nicht invariant sein.
- Von den 26 Hilfstupeln mit u = 2 bleiben 20; die 30 mit u < 2 sind nicht neu geprüft.
- Nächster enger Rest: u = 2, B = 3, R = 0, a_b = 0.

**Nachgerechnet (Begleitchat).** `normalen.py` läuft, Ausgabe gleich `lauf.txt`.

## Einordnung

Neue Front unten bei Breite 17. Dots Herleitungen stützen sich auf mehrere übernommene Prosa-Eingänge (Opus M17, Restprofile 9–11, Mischrang). Die Programme prüfen Ränge und Tupelfilter, nicht die Herleitungen. Gegenlesung erst gebündelt, wenn M17a geschlossen oder festgefahren ist.

## Dot: `chatgpt-m17a-rest.md` mit Prüfer unter `chatgpt-m17a-rest/` (20.12.2026)

Auftrag `auftrag-chatgpt-m17a-rest.md`, Lesestand `c713fda`.

**Ergebnis (übernommen).**
- Neues Lemma B + R ≤ 2 im Teilzweig u = 2, w = 0. Zwei Schritte: Die ersten Richtungsfehler haben für jede gute Richtung denselben Kern K (§2, über ein Büschel von Rang-eins-Abbildungen und L1); im gemeinsamen Kern verschwindet auch ψ (§3, über den zweiten Fehler einer gemischten Koszul-Syzygie, w = N₀x in Charakteristik 2).
- Damit fallen (B, R, a_b) = (3, 0, 0) und (2, 1, 1), je sechs Hilfstupel.
- Von den 26 Hilfstupeln mit u = 2 bleiben acht: vier mit (2, 0, 0), vier mit (2, 0, 1). Dort ist u_μ = T u_λ mit T ∈ GL(U); der neue Beweis trifft diese Gruppen nicht. Die 30 Tupel mit u < 2 sind weiter nicht behandelt.

**Nachgerechnet (Begleitchat).** `pruefer.py` läuft, Ausgabe gleich `ausgabe.txt` (Tupelfilter 26 → 20 → 8; Koordinatenidentität (4) auf 16 384 Belegungen über F₄). `profile_m17.py` ist bis auf eine Leerzeile am Dateiende gleich der Repo-Datei. Das Programm prüft Zählung und eine Termidentität, nicht die Herleitung.

**Einordnung.** Guter Fortschritt in einer Sitzung. M17a hat jetzt bei u = 2 noch acht Hilfstupel, dazu 30 mit u < 2; M17b (bedingt) und M17c bleiben offen. Gegenlesung der vier M17a-Berichte gebündelt, wenn der Zweig u = 2 zu ist oder hängt.

## Dot: `chatgpt-m17-f2-abschluss.md` mit Prüfer unter `chatgpt-m17-f2-abschluss/` (21.12.2026)

Upload ohne Auftragsdatei, Lesestand `6f1fc4d`.

**Ergebnis (übernommen, ungeprüft).**
- Lemma: Die drei Fano-Kubiken F_ij(X) = X_i X_j (X_i + X_j) verschwinden auf binären Rang-eins-Faktoren und liefern auf Ω bis auf Stellenfaktoren die Normalen. Ihre W-Multiplikate liegen in S ∩ F^Ω (W P₃ ⊂ J P₁ = S). Daraus 3s − w ≤ u_S ≤ g + 2d.
- M17a, M17b und M17c verletzen das (6 ≤ 2, 8 ≤ 2, 11 oder 12 ≤ 3) und fallen zugleich, ohne Hilfstupel. Mit B-040 und B-043 folgt R_{F₂}(⟨3,2,17⟩) = 84, bedingt auf die übernommenen Rahmen- und Profileingänge.
- Ersetzt die drei früheren M17a-Berichte und den bedingten M17b-Ausschluss. Gilt nur für binäre Faktoren, nicht für Charakteristik 2 allgemein.

**Nachgerechnet (Begleitchat).** `schlusspruefer.py` läuft, Ausgabe gleich `schlussausgabe.txt`: Identität (1) über F₄ und F₈ (512 Fälle), Opus-Tupel 124, 72 und 3351, in jeder Zelle untere Schranke größer als obere. Die Identität (1) habe ich zusätzlich von Hand an den vier Fällen geprüft. Das Programm prüft weder die Einbettung W P₃ ⊂ S noch die Normalenskalierung.

**Einordnung.** Falls das trägt, ist es ein neuer exakter Rang über F₂ und ein mögliches allgemeines Werkzeug. Das Argument ist aber auffällig kurz, und es stützt sich auf Opus' ungegengelesenen Profilfilter. Gegenlesung an Fable vergeben (`auftrag-fable-gegenlesung-m17-abschluss.md`), mit einer Gegenprobe des Lemmas an echten binären Verfahren.

## Fable, Pull Request 1781: `fable-gegenlesung-m17-abschluss.md` (21.12.2026)

Auftrag `auftrag-fable-gegenlesung-m17-abschluss.md` (Fable lief nach der übergebenen Fassung mit Effort medium).

**Urteil (übernommen).** Keine Lücke.
- Das Kubik-Lemma 3s − w ≤ u_S trägt: Identität (1) stimmt (Moore-Determinante für q = 2), τ und der Stellenfaktor hängen nur vom gemeinsamen inneren Wechsel ab, die Kubikmultiplikate haben den Rang von ΘΔ(W³) = 3s − w, und W P₃ ⊂ S folgt direkt aus den Definitionen der Quelle.
- Die Kette u_S ≤ d + q ≤ g + 2d trägt (L1 nachvollzogen, q ≤ g + d übernommen).
- **Präzisierung:** Opus' Profilfilter wird nicht gebraucht. Aus DIM1/DIM2 und der schwachen Form 2s ≤ g + 2d bleibt bei Länge 83 nur das A-Profil (6, 0, 0, 0, 1, 6, 0), und das fällt an 3n ≤ m. Für Längen ≤ 82 bleibt gar kein Profil.
- R_{F₂}(⟨3,2,17⟩) = 84 hängt damit noch an: dem bewegten Rahmen und DIM1/DIM2 (Lean in der Erkundung), Θ-Injektivität, K1, T17 (Hauptbaum), q ≤ g + d und den Ungleichungen ε ≤ g + 2d, σ ≤ d + p, B + R ≤ ε + σ (Prosa, von Fable nicht an der Quelle geprüft), dem Kubik-Lemma (gegengelesen).
- Gegenprobe an 13 echten binären Verfahren (84er, 79er, 89er, zehn Startpunkte m = 13–15): nirgends verletzt, aber leer (überall s = 0). An echten Daten geprüft sind Identität, Stellenfaktor und Rang auf H³; dazu 600 Kunstproben für die Kette.
- F₂ steckt nur in den linken Faktoren; rechte Faktoren und Ausgaben dürfen beliebig sein.

**Was sich ergibt (vermutet, Fable).** Binäre Untergrenze 8R ≥ 39m (Steigung 39/8, über 165/34; nur die Arithmetik bis m = 60 nachgerechnet), schärfer als B-040 ab m = 22; binär fielen B₁₀, B₁₁, C₁₁; dieselbe Idee über F₃ mit Quartiken.

**Nachgerechnet (Begleitchat).** `gegenprobe.py` (drei Startwerte), `kunstproben.py` und `profil_kubik.py` laufen, alle Ausgaben zeichengleich.

**Einordnung.** Damit ist der binäre Abschluss bei m = 17 gegengelesen, relativ zu den genannten Eingängen. Offen sind vor allem die Prosa-Eingänge q ≤ g + d und die drei Ungleichungen im bewegten Rahmen. Teil 2 Punkt 1 wäre ein neuer allgemeiner Satz über F₂.

## Dot: `chatgpt-steigung-39-8.md` mit Prüfer unter `chatgpt-steigung-39-8/` (21.12.2026)

Auftrag `auftrag-chatgpt-steigung-39-8.md`, Lesestand `ea80ea4`.

**Ergebnis (übernommen).**
- 8·R_{F₂}(⟨3,2,m⟩) ≥ 39m für alle m, ohne Fallprüfung. Mit x = 5r − 24m und DIM2 gilt exakt 8x − 3m = 5(8r − 39m) und 2(8r − 39m) = 3g + 4d + 6e + 2h* + κ mit dem Kubikrest κ = g + 2d − 2s ≥ 0. Alle Summanden sind nichtnegativ.
- Der Fall s = 0 braucht nichts Zusätzliches: Dann ist 8x − 3m = 10g + 15d + 15e + 5h* direkt aus DIM2.
- Dot baut den skalierten Rahmen ausdrücklich über F₂(y, z) aus einer kürzesten binären Zerlegung (gleiche Länge, kein Vergleich der Ränge über F und F₂).
- Eingänge (übernommen): DIM1/DIM2 und Nichtnegativität (`SlopeDimensionsIntegrated.lean`, Lean in der Erkundung, für jeden skalierten Rahmen), Θ-Injektivität (Hauptbaum), u_S ≤ d + q und q ≤ g + d (Prosa), das Kubik-Lemma (gegengelesen von Fable).
- Vergleich: über 165/34 (B-043); nach Aufrundung schärfer als B-040 erstmals bei m = 22 (108 statt 107).

**Nachgerechnet (Begleitchat).** `profil39.py` läuft, Ausgabe gleich `ausgabe.txt` (4 970 153 DIM-Profile bis m = 60, kein Gegenprofil, Zertifikatskoeffizienten geprüft). Die beiden Identitäten in §3 habe ich von Hand nachgerechnet: 8x − 3m = 40r − 195m = 5(8r − 39m), und 2/5 von 10g + 15d + 15e + 5h* − 5s ist 3g + 4d + 6e + 2h* + (g + 2d − 2s).

**Einordnung.** Sobald das Kubik-Lemma steht, ist die Steigung 39/8 eine Zeile Arithmetik. Sie hängt an denselben Prosa-Eingängen wie m = 17 (u_S ≤ d + q, q ≤ g + d), die Helium gerade gegenliest. Die Gleichheitsprofile (m durch 8 teilbar, s = g = d = e = h* = 0) sind nur Profilarithmetik; bei m = 8 ist der binäre Rang 40, nicht 39.

## Helium (Antigravity), Pull Request 1784: `antigravity-gegenlesung-m17-eingaenge.md` (21.12.2026)

Auftrag `auftrag-antigravity-gegenlesung-m17-eingaenge.md`.

**Urteil (übernommen).** Keine Lücke. Alle vier Eingänge tragen, drei mit Präzisierung.
- q ≤ g + d: trägt; die in `pruefung-chatgpt-omega-defekt.md` offene Inklusion P(cS) ⊆ P(aC) ist jetzt geschlossen. Charakteristikfrei. In Lean `omega_projection_bound` (verlangt `[Infinite K]`, bei F = k(z) erfüllt).
- ε ≤ g + 2d, σ ≤ d + p, B + R ≤ ε + σ: tragen. **Wichtig für F₂:** σ ≤ d + p braucht in Charakteristik 2 die zweite Hasse-Ableitung (`SlopeHasse.lean`); die Herleitung in `uebergabe-chatgpt.md` §5.4 teilt durch 2. B + R ≤ ε + σ braucht c_λ ≠ 0 auf Ω (ausdrücklich nennen).
- L1: trägt; braucht K^r = K′ ⊕ Θ(J³) und Θ-Injektivität auf ganz J³.
- Fables Profilarithmetik: trägt, mit eigenem Skript nachgerechnet (nicht abgelegt).
- Keiner der Eingänge braucht F₂, Charakteristik 2 oder FE; F₂ steckt nur im Kubik-Lemma.
- Die Lean-Dateien der Pakete 1, 11, 13, 14 und 16 sind zeichengleich mit `lean/YangBounds/`, die Eingänge liegen also schon im Hauptbaum.
- Nebenbefund: `profil_kubik.py` mit `SHARP = True` ist bei s = 3, w = 1 um eins zu scharf (8 statt 9); für m = 17 ohne Folgen, für spätere Rechnungen mit der scharfen Form zu beachten.

**Was sich ergibt (vermutet, Helium).** Bei g = d = 0 eine kürzere Kette ohne B, R, σ und FE; eine Lean-Fassung des m = 17-Abschlusses braucht im Wesentlichen nur das Kubik-Lemma und die Rahmenbrücke für binäre Faktoren.

**Einordnung.** Damit ist die ganze Kette zu R_{F₂}(⟨3,2,17⟩) = 84 und zur binären Steigung 39/8 einmal gegengelesen (Kubik-Lemma von Fable, Eingänge von Helium). Lean wäre machbar: Die Eingänge liegen im Hauptbaum, neu wären das Kubik-Lemma und die Rahmenbrücke.

## Dot: `chatgpt-f2-kubik-m12-15.md` mit Prüfer unter `chatgpt-f2-kubik-m12-15/` (21.12.2026)

Auftrag `auftrag-chatgpt-f2-kubik-m12-15.md`, Lesestand `3cdd9ee`.

**Ergebnis (übernommen).** Kein neuer exakter binärer Rang. Restlisten an den kritischen Längen nach DIM, berichtigtem Kubik-Filter, 3n ≤ m bei d = 0 und Abgleich mit dem Repo:
- m = 12 (Länge 59): 112 → 5 → **1**, nur C₁₂.
- m = 13 (64): 162 → 7 → **3** (mit Opus' A₁₃-Abstieg und Dots Restfall; ohne sie 5).
- m = 14 (69): 225 → 10 → **7**.
- m = 15 (74): 305 → 17 → **8**.
- Neu benutzt: Opus' Lemma F (Frobenius-Decodierung) schließt alle Profile mit s > 0 aus, längenunabhängig; Q0 (d = 0 ⇒ 6n ≤ 2m − 1 − g) weitere.
- Ein Ansatz an C₁₂: Frobenius-Restbüschel, Bedingung D_a + D_b ≤ 38 für je zwei binäre Richtungen. Kein Ausschluss.

**Nachgerechnet (Begleitchat).** `restlisten.py` und `frobenius-kontrolle.py` laufen, Ausgaben und `restlisten.json` gleich.

**Einordnung.** Für einen binären Rang 60 bei m = 12 fehlt allein C₁₂. Bei m = 13 bis 15 bleiben mehrere Profile; der F₂-Eintrag hätte damit sicher m = 10, 11 und 17 und die Steigung 39/8, m = 12 nur mit C₁₂.

## Opus, Pull Request 1791: `opus-kubik-fq.md` (21.12.2026)

Auftrag `auftrag-opus-kubik-fq.md`, Lesestand `60575ad`.

**Ergebnis (übernommen).**
- Moore-Identität G_ij(α + τβ) = (τ − τ^q)(α_iβ_j − α_jβ_i) für G_ij = X_i^q X_j − X_i X_j^q, mit gemeinsamem Stellenfaktor; q + 1 ist der kleinste Grad, und die G_ij sind dort die einzigen Formen.
- Einbettung J_q P_{q+1} ⊂ S für die Kette J₀ = J, J₁ = H, J₂ = W, J₃ = I. Lemma über F_q: 3·dim J_q − dim J_{q+1} ≤ u_S ≤ g + 2d − q_Y; für q = 3: 3w − w′ ≤ u_S ≤ g + 2d − q_Y.
- **Neu für die Kette:** Die obere Schranke stützt sich auf den Lean-Satz `first_budget` (u_S + q_Y ≤ g + 2d, `lean/YangBounds/SlopeBrentImage.lean`, Hauptbaum, ohne Annahme an die Charakteristik). Damit sind auch für das binäre Lemma die Prosa-Eingänge u_S ≤ d + q und q ≤ g + d durch einen Hauptbaum-Satz ersetzbar.
- Keine Dimensionsidentität für w; als Brücke nur w ≥ s − 2v (aus Lean `finrank_HP1_le`).
- **R_{F₃}(⟨3,2,m⟩) ≥ 3303m/680 ≈ 4,8574 m**, knapp über 1626/335 ≈ 4,8537 (2 ≠ 0) und 165/34, mit exaktem LP-Zertifikat aus dem Lemma und Lean-Zeilen von `slope_1626_moving`. Kein exakter ternärer Rang bis m = 80.
- Allgemeines q: knapp über den Körper-freien Steigungen für q = 4, 5, 7, 8, der Gewinn schwindet mit q.
- Gegenprobe an acht ternären bzw. ganzzahligen Verfahren: Lemma gilt, aber leer (s = w = 0).
- Hängestelle: eine Schranke w ≥ s − λv mit kleinerem λ (λ = 0 gäbe 39/8 auch über F₃).

**Nachgerechnet (Begleitchat).** `moore.py`, `lp_steigung.py`, `ilp_laengen.py 80` und `gegenprobe_f3.py` (drei Startwerte) laufen, alle Ausgaben gleich.

**Einordnung.** Kleiner, aber echter Zusatz: eine Steigung über F₃ über allen Körper-freien Werten. Wichtiger ist der Hinweis auf `first_budget`: Die obere Hälfte der Kette zum binären Lemma liegt damit schon im Hauptbaum, was eine Lean-Fassung von m = 17 und 39/8 kürzer macht.

## Dot: `chatgpt-m18-f2-fortsetzung.md` (21.12.2026)

Upload von Justus, ohne Auftragsdatei; Lesestand des Berichts `7e62c1e`.

**Ergebnis (übernommen).**
- Mit k = 5m − r, s = 0 (Lemma F) und DIM1/DIM2: 2g + 3d + 3e + h* = m − 8k, n = 3k + g + d + e, dim S = 2m − k − g (vom Begleitchat aus DIM1/DIM2 nachvollzogen).
- **m = 18, Länge 88:** nur (0, 0, 0, 2, 6) und (1, 0, 0, 0, 7); Null-Defekt-Fassung L = 6n ≤ dim S verlangt 36 ≤ 34 bzw. 42 ≤ 33. Mit B-043 oben: R_{F₂}(⟨3,2,18⟩) = 89. Benutzt die FE-Fassung auch bei g = 1, d = 0.
- Randklassen: bei d = 0 gilt 2m ≥ 19k + 7g + 6e, bei d > 0 m ≥ 8k + 3; damit eins über 39/8 für m ≡ 0, 1, 2 mod 8 ab m = 16.
- §3, mit zusätzlichem Prosa-Eingang (Dreieckszeugenbudget, gemeinsame Fehlerabschätzung aus `chatgpt-restprofile.md`): 67·R ≥ 327m ≈ 4,8806 m für alle m.
- m = 19, Länge 93: zwei Tupel offen, das straffe (0, 0, 0, 3, 6) mit HP₂ = S und (0, 1, 0, 0, 7) mit sechs fehlenden Dimensionen.

**Nachgerechnet (Begleitchat).** `pruefer.py` läuft, Ausgabe gleich `ausgabe.txt`.

**Einordnung.** Der kurze Beweis bei m = 18 hängt nur an Eingängen, die schon m = 17 trug, plus der Null-Defekt-Fassung bei g = 1. Die Steigung 327/67 trennt Dot selbst davon; sie hat einen Eingang mehr und sollte getrennt gegengelesen werden. Gegenlesung gebündelt nach m = 19.

## Dot: `chatgpt-m19-f2.md` (21.12.2026)

Auftrag `auftrag-chatgpt-m19-f2.md`, Lesestand `0390467`.

**Ergebnis (übernommen).**
- Straffes Tupel (0, 0, 0, 3, 6) bei Länge 93: S = K′ = HP₂, dim HP₁ = 18, J = HP₁ ⊕ Fτ; drei H-wertige Quadriken Q_i mit Q_i(a) = a_iτ; der kubische Auswertungskern hat genau die Basis X_iQ_j − X_jQ_i.
- Z = F^Ω, |Ω| = 21, |Y| = 72; H zerfällt direkt in die sieben Kerne an den Fano-Punkten.
- Auf jeder Rang-zwei-Geraden Q(x) = xℓ(x) (aus beiden Brent-Fehlerfreiheiten); die 21 augmentierten Normalenzeilen müssen unabhängig sein.
- Relaxationsmodell: augmentierter Rang 66 von 66, also keine universelle Nullrelation; ein fester Sechser-Split erreicht 20 von 21 (Kontrollfall, keine Schranke).
- **Kein Ausschluss.** Es fehlt der Satz, dass jede zulässige Wahl der sieben H-Komponenten und des Quadrikvektors den augmentierten Rang auf höchstens 20 drückt. Das Tupel mit d = 1 nicht angefasst.
- Zusätzliche Null-Defekt-Eingänge (übernommen): `chatgpt-restprofile-9-11.md` §0, `chatgpt-omega-defekt.md` §1, `paket-11/bericht-11.md`, `uebergabe-chatgpt.md` §4.3 (L1). Kein Eingang aus §3 des m-18-Berichts.

**Nachgerechnet (Begleitchat).** `pruefer.py` läuft, Ausgabe gleich `ausgabe.txt`.

**Einordnung.** Die Abbruchregel hat gegriffen. Neu ist eine genaue Strukturbeschreibung der Gleichheitslage HP₂ = S, die ein Ausschluss brauchen würde; der Prüfer zeigt nur, dass die lokalen Linienbedingungen allein nicht reichen. Bei m = 19 bleibt 93 ≤ R ≤ 94.

## Opus, Pull Request 1801: `opus-gegenlesung-m18.md` (21.12.2026)

Auftrag `auftrag-opus-gegenlesung-m18.md`, Lesestand `816501e`.

**Ergebnis (übernommen).**
- A (89er bei m = 18): trägt mit Präzisierung. Die Null-Defekt-Fassung 6n ≤ dim HP₂ ≤ dim S gilt bei d = 0 für jedes g und steht im Lean-Hauptbaum (`zero_d_brentU`, `zero_d_brentQ`, `zero_brent_quadratic_budgets`, `quadratic_budget_two`, `HP2_le_S`); offen in Lean ist nur Lemma F (DH = 0). Rahmen ist der bewegte Lean-Rahmen. Dots Prosaquellen deckten g = 1 nur dem Argument nach.
- B (Randklassen): trägt.
- C (327/67): trägt mit Präzisierung. Alle sechs Budgets sind Lean-Sätze im Hauptbaum; Prosa bleibt nur Lemma F und die Rahmenbrücke. Kürzerer Weg über `brent_row_seven` ohne h* und ν.
- Profilarithmetik unabhängig aus DIM1/DIM2 nachgerechnet, Tabelle §4 und Randfamilie reproduziert.
- Anhang m = 19: Strukturaussagen tragen; beim Fano-Zerfall eine Lücke im Wortlaut, von Opus geschlossen; Linienbedingung nur der Form nach geprüft.
- Teil 2 (vermutet): ein kleines Lean-Paket (Lemma F als `DH M = ⊥`) schlösse A, B und C bis auf die Rahmenbrücke; beim d = 1-Tupel bei m = 19 wäre B ≤ 2d − 1 die nächste Frage; endliche Fallunterscheidung im straffen Tupel über die Dimensionsmuster der sieben Fano-Kerne.

**Nachgerechnet (Begleitchat).** `nachrechnung.py` läuft, Ausgabe zeichengleich.

**Einordnung.** Der 89er ist gegengelesen und hängt bis auf Lemma F an Lean-Sätzen des Hauptbaums. Damit ist Lemma F in Lean der eine Baustein, der m = 17, m = 18, 39/8 und 327/67 zugleich näher an eine formale Fassung bringt.

## Fable, Pull Request 1800: `fable-dimensionsformel-h.md` (21.12.2026)

Auftrag `auftrag-fable-dimensionsformel-h.md`, Lesestand `161cdd6`.

**Ergebnis (übernommen).**
- Identität der H-Stufe: w = s − v + 2(5m − r) + d + e + h* + h₂* − g_H, mit g_H = dim J/HP₁ und dem Koszul-Defekt h₂* der H-Stufe. Die neuen Defekte ließen sich nicht durch g, d, e, h* beschränken.
- Macaulay-Schranke (jeder Körper, jeder Teilraum, ohne Brent): s − w ≤ v + ⌊v/3⌋, also λ = 4/3 statt 2; ohne Brent scharf (synthetische Räume).
- Richtungskette s − w ≤ v + D₃(λ) ≤ v + D₂(λ) ≤ v + D₁(λ) mit D₁(λ) = γ_λ − 2(5m − r) − d − e.
- Folgen: über jedem Körper nichts (1626/335 bleibt); über F₃ **551·R ≥ 2677m ≈ 4,85844 m** (über 3303/680), mit Prosa-Zeile N2 141/29; über F₂ nichts. Kein exakter ternärer Rang bis m = 80.
- Gegenprobe an 16 Verfahren: alles gilt, Schranke dort leer (s = 0).
- Hängestelle (`versuche/V-DFH-dimensionsformel-h-stufe.md`): λ ≤ 1 bräuchte ein Brent-Lemma „D₃(λ) ≤ Budget in g, d“ oder eine obere Schranke für g_H − h₂*.

**Nachgerechnet (Begleitchat).** `synthetisch.py 1`, `lp.py 80` und `gegenprobe.py` (Startwerte 1, 2) laufen, alle Ausgaben zeichengleich.

**Einordnung.** Ein echter, kleiner Fortschritt über F₃ und ein sauberer allgemeiner Satz (Macaulay in zwei Variablen), aber die eigentliche Dimensionsformel mit beschränkten Defekten gibt es nicht. Für F₂ und über jedem Körper ändert sich nichts. Der F₃-Faden kann ruhen.

## Opus, Pull Request 1805: `opus-lean-lemma-f.md` (21.12.2026)

Auftrag `auftrag-opus-lean-lemma-f.md`, Lesestand `c176fe3`.

**Ergebnis (übernommen).**
- Lean-Paket `erkundung/char2-allgemein/lean/paket-lemma-f/` (drei Module, 47 Sätze), ohne `sorry`, nur Standardaxiome.
- Lemma F: Kern ohne Charakteristik-Annahme über einen Frobenius-Zeugen (`diag_injective`, `V0_eq_bot`, `DH_eq_bot`); in Charakteristik 2 liefert jeder binäre Rahmen den Zeugen (`frobWitness_of_moves`, `kappa_ne_zero`).
- Rahmenbrücke: im Hauptbaum fehlte nur die Gestalt des Rahmens (`Fam.frame_gen` ist reiner Existenzsatz); geschlossen im Paket durch `frame_gen_binary`, eine Zeile-für-Zeile-Kopie mit zusätzlicher Ausgabe `BinaryFrame`. Vorschlag: eine zweite Fassung von `frame_gen` im Hauptbaum.
- `six_n_le_S`: 6n ≤ dim S bei d = 0.
- **`binary_eighteen_length`:** über jedem Körper mit 2 = 0 hat jedes Verfahren für ⟨3,2,18⟩ mit binären α-Koeffizienten Länge ≥ 89; **`binary_eighteen_rank_zmod_two`: 89 ≤ tensorRank (ZMod 2) 3 2 18.** B-040 wird dabei nicht gebraucht (Yangs Schranke und r′ = 87 mit ausgeschlossen).
- Nicht formalisiert: F3 (2n ≤ m), die Steigung 327/67, die Obergrenze (B-043). Kein Aussagen-Abgleich.

**Nachgeprüft (Begleitchat).** Der Actions-Lauf des Workflows `erkundung-n2n.yml` am Pull Request ist für `paket-lemma-f` grün. Die fünf älteren Pakete des Workflows (quadrat, rechteck, n4, 425, stapleton) schlagen dort fehl, weil ihre Dateien inzwischen verändert im Hauptbaum `lean/YangBounds/` liegen („exists and differs“); das liegt nicht an diesem Pull Request und wäre auf jedem neuen Lauf so.

**Einordnung.** Der binäre 89er bei m = 18 ist damit unten in Lean geschlossen, ohne Prosa-Eingang. Zusammen mit der geprüften Obergrenze B-043 wäre R_{F₂}(⟨3,2,18⟩) = 89 ein Kandidat für einen formalen Eintrag. Dasselbe Paket trägt Lemma F für m = 17, 39/8 und 327/67; dort fehlen noch die jeweiligen Endsätze.

## Fable, Pull Request 1806: Nachtrag zu `fable-dimensionsformel-h.md` (21.12.2026)

**Ergebnis (übernommen).**
- Punktepaar-Lemma über F_q (§8): mit G_e = ℓ^qℓ′ − ℓℓ′^q für rationale Punkte e und einer Θ-Injektivitätsrechnung. Über F₃: 2(s − v) + q_Y ≤ g + 2d; über F₂: 2(2n − m) + q_Y ≤ g + 2d.
- Daraus λ = 1 mit Defektterm, eine obere Schranke für g_H − h₂*, und über F₃ **71·R ≥ 345m ≈ 4,85915 m** ohne Opus' Lemma auf I; mit Prosa-Zeile N2 1143/235.
- Über beliebigem Körper weiter keine Brent-Schranke.

**Nachgerechnet (Begleitchat).** `lp_punktepaar.py 80` läuft, Ausgabe zeichengleich. `punktepaar.py` (40 Läufe) nicht nachgelaufen.

**Einordnung.** Über F₃ ein weiterer kleiner Schritt; über F₂ ist die neue Ungleichung 2(2n − m) + q_Y ≤ g + 2d eine Defektfassung von F3 (2n ≤ m) und gilt ohne Lemma F.

## Opus, Pull Request 1811: `opus-lean-m17.md` (21.12.2026)

Auftrag `auftrag-opus-lean-m17.md`, Lesestand `5c52ce6`.

**Ergebnis (übernommen).**
- Lean-Paket `erkundung/char2-allgemein/lean/paket-kubik/` auf `paket-lemma-f` (fünf Module, 62 Sätze), ohne `sorry`, nur Standardaxiome.
- `binary_kubik` (3s − w + q_Y ≤ g + 2d) steht, aber nicht über die Fano-Kubiken: Lemma F gibt im binären bewegten Rahmen schon s = w = 0, die rechte Hälfte ist `first_budget`. Im binären Fall ist das Kubik-Lemma also schwächer als Lemma F.
- **`binary_seventeen_rank_zmod_two`: 84 ≤ tensorRank (ZMod 2) 3 2 17**, allgemein Länge ≥ 84 für binäre α-Koeffizienten über jedem Körper mit 2 = 0. An Länge 83 bleibt nur das A-Profil; es fällt an `six_n_le_S` (36 ≤ 32). B-040 wird nicht gebraucht.
- **`binary_slope`: 39m ≤ 8r** für jedes m, aus s = 0 und DIM2 allein.
- Abgleich-Notiz in gewöhnlicher Sprache für die Endsätze beider Pakete (§6); ersetzt keinen Aussagen-Abgleich.

**Nachgeprüft (Begleitchat).** Actions-Lauf am Pull Request grün für `paket-plus-eins`, `paket-lemma-f` und `paket-kubik`.

**Einordnung.** Damit stehen für F₂ zwei exakte Werte bei m = 17 und m = 18 unten in Lean, je mit der geprüften Obergrenze B-043, dazu die Steigung 39/8. Die Prosa zu M17a/b/c ist für binäre Verfahren überholt: Lemma F schließt alle Profile mit s > 0 schon aus. Für eine Einreichung fehlen noch ein formaler Aussagen-Abgleich durch einen anderen und eine Prüfung nach Protokoll.

## Opus, Pull Request 1817: `opus-lean-f2-restprofile.md` (21.12.2026)

Auftrag `auftrag-opus-lean-f2-restprofile.md`, Lesestand `f244931`.

**Ergebnis (übernommen).**
- Lean-Paket `erkundung/char2-allgemein/lean/paket-f2-rest/` (eine neue Datei auf `paket-lemma-f` und `BinaryKubik.lean`), ohne `sorry`, 287 Sätze mit Standardaxiomen.
- **`binary_rest_profile`:** Für 10 ≤ m ≤ 15 und binäre Verfahren in Charakteristik 2 der Länge 5m − 1 liegt das Profil (v, g, d, e, h*, n, s) in einer ausdrücklichen Liste mit 1, 2, 2, 5, 7, 8 Einträgen. Für m = 10, 11, 12 sind das genau A₁₀; A₁₁, E₁₁; A₁₂, C₁₂. Für m = 13 bis 15 zeilengleich mit Dots Restlisten ohne dessen Prosa-Eingänge K39 und A12.
- Gebraucht nur Lemma F, DIM1/DIM2, Nichtnegativität, `six_n_le_S`; nicht das Kubik-Lemma, nicht 3n ≤ m, nicht Yangs Schranke.
- Nebenbei: `binary_length_ge_five_mul` (m ≤ 9: Länge ≥ 5m) und `45 ≤ tensorRank (ZMod 2) 3 2 9` ohne B-045.
- **A₁₀ in Lean offen.** Steht nur als Reduktion `binary_ten_rank_zmod_two_of_no_A10`: 50 ≤ tensorRank (ZMod 2) 3 2 10 unter der Voraussetzung, dass kein bewegter Rahmen der Länge 49 das Profil A₁₀ hat. Abbruch nach Regel; Ansatz in `versuche/V-A10-LEAN-f2-restprofile.md`.
- Abweichung in Dots Text (nicht in seiner Liste): bei m = 15 haben drei, nicht zwei der acht Zeilen d = 0.

**Nachgeprüft (Begleitchat).** Actions-Lauf am Pull Request grün für alle vier Pakete.

**Einordnung.** Die binären Lücken sind jetzt in Lean genau benannt: m = 10 hängt nur an A₁₀, m = 11 an A₁₁ und E₁₁, m = 12 an A₁₂ und C₁₂. Für A₁₀, A₁₁, A₁₂ gibt es die gegengelesene Prosa (Fables straffer Weg, Astra); sie in Lean zu bringen ist der nächste Schritt.

## Opus, Pull Request 1828: `opus-lean-a10.md` (21.12.2026)

Auftrag `auftrag-opus-lean-a10.md`. Abbruch nach der Abbruchregel; das Ziel 50 ≤ tensorRank (ZMod 2) 3 2 10 ohne Zusatzannahme ist nicht erreicht.

**Ergebnis (übernommen).** Paket `paket-a10` (vier Module): Fano-Kern mit `decide +kernel`, minimale Relationen haben mindestens acht Stellen, keine zwei Relationen bei höchstens elf Rang-zwei-Stellen, (S) aus S1 mit Punktdirektheit, Wörterbuch für `BilinearAlgorithm (ZMod 2) 3 2 m r` und `ten_rank_of_openA10`. Offen bleibt `∀ alg, OpenA10 alg`, das sind Fables Schritte K3 bis K7 (Rahmenbrücke, Gestalt straffer Verfahren, Lemma S, Punktdirektheit, R1 und (L)).

**Geprüft am Pull Request (Begleitchat).** Actions am Kopf `6b8fe6bc`: alle fünf Pakete grün, darunter `paket-a10`. Workflow: ein neuer Matrixeintrag und zwei Pfade.

**Einordnung.** Der lineare und kombinatorische Schluss von Fables Weg steht in Lean; der eigentliche Brocken (K3 bis K7) ist benannt. Ein Folgeauftrag sollte genau dort ansetzen, möglichst getrennt nach K3/K4 und K5 bis K7.

## Opus, Pull Request 1844: `opus-lean-m11.md` (21.12.2026)

Auftrag `auftrag-opus-lean-m11.md`. Abbruch nach der Abbruchregel; 55 ≤ tensorRank (ZMod 2) 3 2 11 ohne Zusatzannahme nicht erreicht.

**Ergebnis (übernommen).** Paket `paket-m11` (vier neue Module): 54 ≤ tensorRank (ZMod 2) 3 2 11 ohne Voraussetzung; 55 ≤ …, sobald A₁₁ und E₁₁ an der Länge 54 ausgeschlossen sind; Fables Satz 3 bei m = 11 im kombinatorisch-linearen Teil (Lemma R3 für T′ ≠ T, Dreiecksverbot, Achterzeilen von Fables Tabelle als Handbeweis); `eleven_rank_of_openA11`. Offen: E₁₁ ganz (keine der Rahmenaussagen der Kette in Lean) und für A₁₁ die Rahmenschritte K3 bis K7 wie bei `OpenA10`.

**Geprüft am Pull Request (Begleitchat).** Actions: alle sechs Pakete grün, darunter `paket-m11`. Workflow: ein Matrixeintrag.

**Einordnung.** m = 10 und m = 11 hängen in Lean an derselben Stelle: der Rahmenbrücke (K3/K4), also der Übertragung zwischen bewegtem Rahmen und binärem Verfahren. Ein gemeinsamer Auftrag dafür öffnet beide. E₁₁ in Lean ist ein eigener, größerer Brocken.

## Opus, Pull Request 1850: `opus-lean-rahmenbruecke.md` (21.12.2026)

Auftrag `auftrag-opus-lean-rahmenbruecke.md`. Ziel erreicht.

**Ergebnis (übernommen).** Paket `paket-rahmenbruecke` (drei neue Module, 934 Sätze im Achsen-Scan, keine nicht-standard Axiome): K3 und K4 allgemein in m (6m ≤ |Ω| + r; |Ω| + r ≤ 6m + 4g + 4d; bei g = d = 0 Gleichheit und alle Rechtswerte ≠ 0), mit Rückübertragung vom bewegten Rahmen auf F₂. Folgen: Jedes Verfahren der Länge 49 für ⟨3,2,10⟩ über ZMod 2 hat genau elf Rang-zwei-Stellen mit Rechtswerten ≠ 0; `ten_rank_of_rest` führt 50 ≤ R auf `RestA10` zurück ((L), `PointS1`, zwei Relationen). Bei m = 11 dasselbe für A₁₁, dazu der Ausschluss von E₁₁.

**Geprüft am Pull Request (Begleitchat).** Lokaler Bau laut Bericht ohne `sorry`; Actions zum Zeitpunkt der Ablage noch nicht fertig (`paket-a10` grün, übrige laufen). Workflow: ein Matrixeintrag samt Pfaden.

**Einordnung.** Der gemeinsame Engpass ist geschlossen. Für m = 10 bleiben in Lean K5 bis K7 (Auftrag `auftrag-opus-lean-k5-k7.md`), für m = 11 dieselben plus E₁₁.

## Opus, Pull Request 1854: `opus-lean-k5-k7.md` (21.12.2026)

Auftrag `auftrag-opus-lean-k5-k7.md`. Abbruch nach der Abbruchregel; Ziel nicht ganz erreicht.

**Ergebnis (übernommen).** (L) bei m = 10 ohne Voraussetzung (`ten_lines`), bei m = 11 für |Ω| = 12 (`eleven_lines`); Lemma S (K5), (T1), S1 ohne Punktdirektheit (`ten_s1`, `eleven_s1`). Offen: K6 (`PointS1` über Lemma H, Lemma P, Astras Ungleichung, e_c = 0) und K7 (R1, b ≥ 2), also `∀ alg, RestA10' alg`.

**Geprüft am Pull Request (Begleitchat).** Actions: alle acht Pakete grün, darunter `paket-k5-k7`. Workflow: ein Matrixeintrag.

**Einordnung.** Für m = 10 in Lean fehlen noch K6 und K7 (Auftrag `auftrag-opus-lean-k6-k7.md`).

## Opus, Pull Request 1859: `opus-lean-k6-k7.md` (21.12.2026)

Auftrag `auftrag-opus-lean-k6-k7.md`. **Ziel erreicht.**

**Ergebnis (übernommen).** `ten_restA10'` und `ten_rank_ge_50 : 50 ≤ tensorRank (ZMod 2) 3 2 10`, ohne Zusatzannahme und ohne `sorry`; Astras Ungleichung mitbewiesen (`card_add_finrank_S_le`). Achsen nur `propext`, `Classical.choice`, `Quot.sound`. Stützt sich auf die achtzehn unveränderten Module der Vorgängerpakete und den Hauptbaum `lean/`.

**Geprüft am Pull Request (Begleitchat).** Actions: alle neun Pakete grün, darunter `paket-k6-k7`. Workflow: ein Matrixeintrag.

**Einordnung.** Mit der Obergrenze 5m = 50 (Hopcroft–Kerr, im Hauptbaum) ist R_{F₂}(⟨3,2,10⟩) = 50 damit in Lean vollständig, als Erkundungspaket, nicht im Hauptbaum und nicht nach 5.1 geprüft. Für eine Einreichung bräuchte es eine Stufe mit Portierung, Aussagen-Abgleich und Schlusslauf. Nächster Lean-Schritt: m = 11 (`auftrag-opus-lean-m11-rest.md`).

## Dot: `chatgpt-m19-zwei-profile.md` (21.12.2026)

Upload von Justus, Fortsetzung von `chatgpt-m19-f2.md`. Programme unter `chatgpt-m19-zwei-profile/`, Lauf in `begleitchat-lauf-m19-zwei-profile.txt`.

**Ergebnis (übernommen).** Bei ⟨3,2,19⟩ über F₂, Länge 93: Das straffe Profil (0, 0, 0, 3, 6) fällt, vollständige Aufzählung mit dem binären Abstieg aus 13.5 (maximaler augmentierter Rang 20 statt 21). Für das zweite Profil (0, 1, 0, 0, 7): (k_H, L) = (18, 33) oder (19, 36), H_λ = H generisch; bei k_H = 19 kein linearer Annullator in S, erster Fehler höchstens eindimensional; 39 numerische Hilfstupel bleiben. Das Intervall 93 ≤ R_{F₂}(⟨3,2,19⟩) ≤ 94 bleibt.

**Nachgerechnet (Begleitchat).** `run.sh` (Node, Python): „Aufzählung und Gegenlauf stimmen überein.“, Rest-Ausgabe gleich.

**Einordnung.** Ein echter Profilausschluss bei m = 19, gestützt auf den gegengelesenen Abstieg von 13.5. Gegenlesen zusammen mit dem nächsten m = 19-Schritt.

## Dot: `chatgpt-m15-frobenius-koszul.md` (21.12.2026)

Upload von Justus. Programme unter `chatgpt-m15-frobenius-koszul/`, Lauf in `begleitchat-lauf-m15-frobenius-koszul.txt`.

**Ergebnis (übernommen).** Neue Schranke **2g ≤ d + e**: Lemma F gibt 3m ≤ dim SP₁; der Kern von μ : T ⊗ P₁ → J ⊗ P₂ hat Dimension n (alternierende Matrizen aus h ∈ H), also dim SP₁ ≤ 6m − 3ρ + n = 3m + d + e − 2g. Damit fallen alle Profile mit g = 1 bei m = 13 bis 15: 13.5 (kurzer Alternativweg), 13.7, 14.5, 14.9, 15.6, 15.12, 15.17. Übrig: m = 13 nur 13.3; m = 14: 14.1, 14.2, 14.3, 14.7, 14.8; m = 15: 15.1, 15.2, 15.3, 15.9, 15.10. Bei 14.1 und 15.1 Gleichheit (alle Grad-zwei-Relationen linear erzeugt). Außerdem vier Fenster des binären 74ers ausgeschlossen (0.2, 2.8, 2.11, 2.4); 74 ≤ R_{F₂}(⟨3,2,15⟩) ≤ 75 bleibt.

**Nachgerechnet (Begleitchat).** `run.sh`: Ausgabe zeichengleich (Profiltabelle, vollständige Aufzählung der vier Fenster, Quotientenzeugen). Die übernommenen Programme und Startdaten sind byte-gleich mit `erkundung/moonshots/3215-binaer/fenster-pruefer/`; neu sind `profilecheck.py`, `omegainput.py`, `2.11.kill`, `2.4.kill`.

**Einordnung.** Wenn die Schranke trägt, ist das ein großer, kurzer Schritt: g = 0 überall, m = 13 bis auf 13.3. Die Profiltypen wiederholen sich bei m = 14 und 15: (3,0,0,0), (4,0,0,1), (4,0,1,0), (5,0,1,1), (5,0,2,0). Gegenlesung an Opus (`auftrag-opus-gegenlesung-frobenius-koszul.md`); nächster Dot-Auftrag: Typ (4,0,1,0) einheitlich (`auftrag-chatgpt-typ-4010.md`).

## Opus, Pull Request 1865: `opus-gegenlesung-frobenius-koszul.md` (21.12.2026)

Auftrag `auftrag-opus-gegenlesung-frobenius-koszul.md`.

**Ergebnis (übernommen).** Die Schranke **2g ≤ d + e trägt**, keine Lücke, nichts falsch; die Kernbestimmung von μ ist richtig und charakteristikfrei (dim ker μ = n exakt, mit Skript). Präzisierungen: Fundstelle von Lemma F ist §1.1–§2.2 (F4, κ ≠ 0); der Rest bei m = 13 hängt außer an der Schranke an K39 (13.1, 13.2); eine Teilungleichung für 16 ≤ |Ω| ≤ 24 in §3 steht so nicht in der Quelle, das Ergebnis bleibt. Die vier Fenster sind mit einem unabhängigen Löser nachgerechnet.

**Nachgerechnet (Begleitchat).** `kern_mu.py` (fester Zufallssamen) und `profile_dim.py`: Ausgaben gleich. `omega_cpsat.py` braucht OR-Tools und ist nicht nachgelaufen.

## Opus, Pull Request 1864: `opus-lean-m11-rest.md` (21.12.2026)

Auftrag `auftrag-opus-lean-m11-rest.md`. Ziel nicht ganz erreicht.

**Ergebnis (übernommen).** `eleven_not_A11` und `eleven_rank_of_noE11`: 55 ≤ tensorRank (ZMod 2) 3 2 11, sobald E₁₁ an der Länge 54 ausgeschlossen ist; Astras Ausnahmefall r = (9,6,6) mitbewiesen, über eine neue Defektschranke 3e_c + 2w_c ≤ 2r_c. Offen ist nur `NoProfile11 (ZMod 2) profileE11`; dafür fehlen in Lean zuerst die Räume des bewegten Rahmens mit Dimensionen.

**Geprüft am Pull Request (Begleitchat).** Actions: alle zehn Pakete grün, darunter `paket-m11-rest`. Workflow: ein Matrixeintrag.

## Dot: `chatgpt-typ-3000.md` (21.12.2026)

Auftrag `auftrag-chatgpt-typ-3000.md`. Programme unter `chatgpt-typ-3000/`, Lauf in `begleitchat-lauf-typ-3000.txt`.

**Ergebnis (übernommen).** Schnittstabilität: Eine kritische Rechtskürzung eines straffen Verfahrens bleibt straff, wenn das Ziel g = 0 hat; damit S1 bei m = 14 ohne den Rang 65 vorauszusetzen. Zwei Verstärkungen von Fables Relationstest (Punktüberschuss höchstens eins, b ∈ {1, 2}). **14.1 fällt** (Zweirelationenfall an Kapazität 14 statt 15; Einrelationenfall in vier Fortsetzungswidersprüchen). Bei **15.1** fällt der Zweirelationenfall (alle 24 444 markierten Datensätze mit Klassenrang 15 statt 16); der Einrelationenfall mit einer Ausnahmefarbe bleibt offen.

**Nachgerechnet (Begleitchat).** `run.sh`: Ausgabe zeichengleich (`capuniv.cpp`, `mark14.py`).

**Einordnung.** Bei m = 14 bleiben 14.2, 14.3, 14.7, 14.8; bei m = 15 dazu der Rest von 15.1. Die Vier-Fall-Argumentation für den Einrelationenfall ist neu und braucht Gegenlesung. Nächster Dot-Auftrag: Typ (4,0,0,1) (`auftrag-chatgpt-typ-4001.md`); Lean: E₁₁ erster Abschnitt (`auftrag-opus-lean-e11.md`).

## Dot: `chatgpt-typ-4001.md` (21.12.2026)

Auftrag `auftrag-chatgpt-typ-4001.md`. Programme unter `chatgpt-typ-4001/` (die Quellen `capuniv.cpp`, `mark14.py` liegen unter `chatgpt-typ-3000/` und sind dort byte-gleich), Lauf in `begleitchat-lauf-typ-4001.txt`.

**Ergebnis (übernommen).** **14.2 fällt**: Der Ausschluss des straffen 69ers aus `chatgpt-typ-3000.md` §§2–4 braucht n = 3 nicht. **15.2 fällt**: Mit 14.2 und den übrigen Profilen bei 14 gilt S1 bei 15; dann zwei gekoppelte Rang-12-Bedingungen über H₀ (dim HP₁ = 12, markierter Normalenrang 12), ein vollständiger markierter Test (27 203 Dreierräume je großer Rahmenmenge), Rechtsquotienten und ein vollständiger Vierstellen-Lift (96 affine Familien je Datensatz, keine trägt). Nebenbei: Bei diesem Typ ist dim SP₁ = 3m, nicht 3m + 1; die Koszul-Obergrenze wird um eins unterschritten.

**Nachgerechnet (Begleitchat).** `run.sh`: beide Ausgaben gleich den beigelegten Referenzen (typ-3000 und typ-4001), alle 14 Schlusslisten für 15.2 leer.

**Einordnung.** Bei m = 14 bleiben 14.3, 14.7, 14.8; bei m = 15 der Einrelationenrest von 15.1 sowie 15.3, 15.9, 15.10. Hängt an `chatgpt-typ-3000.md` (nicht gegengelesen); Gegenlesung gebündelt mit typ-3000, wenn m = 14 abgeschlossen ist. Dots nächster Auftrag (`erkundung/moonshots/3213-fanokern/auftrag-chatgpt-straffe-kette-13-3.md`) ersetzt die reine Gegenlesung der straffen Kette: Urteil zur Kette, dann Versuch, 13.3 zu schließen.

## Opus, Pull Request 1871: `opus-lean-e11.md` (21.12.2026)

Auftrag `auftrag-opus-lean-e11.md`. Ziel teilweise erreicht.

**Ergebnis (übernommen).** Neues Paket `paket-e11` (drei Module, nur Mathlib): die Räume X·P_i, H, T und die Koszul-Abbildung abstrakt über einer kommutativen Algebra, unabhängig von m und F₂; `koszul_bound` (die obere Schranke hinter 2g ≤ d + e, vor dem Einsetzen der DIM-Identitäten), die formale Seite auf H (`finrank_HP_add_Rel`), E₁₁ bei (11, 21) und die C₁₂-Eingänge E1, E2 als reine Dimensionssätze. Nicht erreicht: die Brücke zum Hauptbaum und Astras Kubikbudget.

**Geprüft am Pull Request (Begleitchat).** Actions: alle elf Pakete grün, darunter `paket-e11`. Workflow: ein Matrixeintrag samt Pfaden.

**Folgeauftrag:** `auftrag-opus-lean-e11-bruecke.md`.

## Opus, Pull Request 1873: `opus-lean-e11-bruecke.md` (21.12.2026)

Auftrag `auftrag-opus-lean-e11-bruecke.md`. Ziel teilweise erreicht.

**Ergebnis (übernommen).** Neues Paket `paket-e11-bruecke` (baut über die Bauliste `paket-e11`, `paket-lemma-f`, `paket-kubik`, `paket-f2-rest` und `M11Reduce.lean` byte-gleich mit). Brücke: die abstrakten Räume sind die Rahmenräume des Hauptbaums (subP1, f0N, V0, HP2, J30; bei g = 0 auch K′ = JP₁, K″ = SP₁). `e11_data`: dim J = 11, dim S = 21, dim C = 34, dim H = 4, dim T = 12, kein h ≠ 0 mit P₁h ⊆ H, K35a. Astras Kubikbudget (a), (b), (d), (e); von (c) nur die binäre Normalenidentität. `e11_frame_k11`. Offen: (c) im Rahmen, u ≤ 2, Astra §§3–7, ChatGPTs vier Schritte.

**Geprüft am Pull Request (Begleitchat).** Actions: alle zwölf Pakete grün, darunter `paket-e11-bruecke`. Workflow: ein Matrixeintrag samt Pfaden.

**Folgeauftrag:** `auftrag-opus-lean-e11-kubik.md`.

## Opus, Pull Request 1880: `opus-lean-e11-kubik.md` (21.12.2026)

Auftrag `auftrag-opus-lean-e11-kubik.md`. Ziel teilweise erreicht.

**Ergebnis (übernommen).** Neues Paket `paket-e11-kubik`: Teil (c) über F₂ (`part_c`: dim HP₂ + 12 ≤ dim HP₃ + u), u ≤ 2 (`u_le_two`), die zwei Fälle (11, 21) oder (10, 18, 2) (`e11_cases_F2`), die Gleichheiten im Fall k = 10 (`e11_k10_sharp`). Offen: Ausschluss von k = 10 (Astra §3 ab dem zweiten Absatz), §§4–6, ChatGPTs vier Schritte.

**Geprüft am Pull Request (Begleitchat).** Actions: alle dreizehn Pakete grün, darunter `paket-e11-kubik`. Workflow: ein Matrixeintrag samt Pfaden.

**Folgeauftrag:** `auftrag-opus-lean-e11-k-zehn.md`.

## Opus, Pull Request 1882: `opus-lean-e11-k-zehn.md` (21.12.2026)

Auftrag `auftrag-opus-lean-e11-k-zehn.md`. Ziel teilweise erreicht.

**Ergebnis (übernommen).** Neues Paket `paket-e11-k-zehn`: Der Ausschluss von (k, L, u) = (10, 18, 2) ist auf die Aussage `CrossY M` zurückgeführt (Fehlertripel verschwinden, ℓ₀ = 0, Syzygien in S³ sind a × j, `e11_k11_of_crossY`); auf Y ist a(t) ein binärer Punkt. `CrossY` selbst (Astra §3, zweiter und dritter Absatz) ist offen, §4 nicht begonnen.

**Geprüft am Pull Request (Begleitchat).** Actions: alle vierzehn Pakete grün. Workflow: ein Matrixeintrag samt Pfaden.

**Folgeauftrag:** `auftrag-opus-lean-e11-crossy.md`.

## Opus, Pull Request 1885: `opus-lean-e11-crossy.md` (21.12.2026)

Auftrag `auftrag-opus-lean-e11-crossy.md`.

**Ergebnis (übernommen).** `crossY_k10`, `e11_k11`, `k11_false`, `e11_false_F2`: Im Rahmen der Pakete seit `paket-e11-kubik` (Koeffizienten mit x² = x, `Moves`, `Scaled`) ist das Profil E₁₁ durch eine Punktzählung auf Y (nur vier Punkte (1, x, y)) widersprüchlich, ohne Astras Argument. **Wichtige Einschränkung von Opus selbst:** `NoProfile11 (ZMod 2) profileE11` quantifiziert über Algorithmen über `RatFunc (ZMod 2)` mit `BinaryFrame` (Basiswechsel, bis zu sieben Punkte auf Y). Dafür liefert `e11_false_F2` nichts, und dieselbe Einschränkung betrifft `e11_cases_F2` und `e11_k11_of_crossY`. Dass der Widerspruch so leicht kommt, spricht dafür, dass der Rahmen zu eng ist.

**Geprüft am Pull Request (Begleitchat).** Actions: alle fünfzehn Pakete grün. Workflow: ein Matrixeintrag samt Pfaden.

**Einordnung.** E₁₁ ist für `NoProfile11` weiter offen. Folgeauftrag `auftrag-opus-lean-e11-rahmenfrage.md`: zuerst entscheiden, ob `NoProfile11` sich auf den binären Rahmen zurückführen lässt, sonst die Kette auf `BinaryFrame` umstellen.

## Opus, Pull Request 1889: `opus-lean-e11-rahmenfrage.md` (21.12.2026)

Auftrag `auftrag-opus-lean-e11-rahmenfrage.md`.

**Ergebnis (übernommen).** **Antwort: nein.** `NoProfile11 (ZMod 2) profileE11` lässt sich nicht auf den binären Rahmen mit `Moves` zurückführen: Die Kette seit `paket-e11-kubik` setzt x² = x im Koeffizientenkörper voraus, was über `RatFunc (ZMod 2)` falsch ist (`not_idem_ratFunc`); eine Zurückführung wäre so stark wie die Aussage selbst (`reduces_iff`); im Rahmen von `NoProfile11` gibt es bis zu sieben Punkte auf Y (`a_on_Y_frame`). Neues Paket `paket-e11-rahmen`: Rahmenkoordinaten ã, Normalenidentität im Rahmen (`frame_normal_identity`), Teil (c) (`part_c_frame`), Reduktion von k = 10 auf `CrossY` im Rahmen. Offen: Punktzählung mit sieben Punkten, `CrossY` bei (10, 18, 2), der Fall (11, 21).

**Geprüft am Pull Request (Begleitchat).** Actions: alle sechzehn Pakete grün. Workflow: ein Matrixeintrag samt Pfaden.

**Einordnung.** Die Sätze der Pakete `paket-e11-kubik`, `paket-e11-k-zehn`, `paket-e11-crossy` tragen für `NoProfile11` nichts. Folgeauftrag `auftrag-opus-lean-e11-sieben.md` (gestartet mit Opus 5.5). Moonshot zu m = 14, 15: `auftrag-opus56-moonshot-m14-m15.md`.

## Opus, Pull Request 1892: `opus-lean-e11-sieben.md` (21.12.2026)

Auftrag `auftrag-opus-lean-e11-sieben.md` (Opus 5.5). Ziel teilweise erreicht.

**Ergebnis (übernommen).** Neues Paket `paket-e11-sieben`: Punktzählung mit bis zu sieben Punkten (`finrank_HP2_Y_le_sum`, `card_pts_frame`), lokale Verluste (`local_loss`, `Tsp_eq_bot_of_inj3`), die beiden Fälle mit Zählung (`k10_seven`, `k11_seven`). Die Zählung allein entscheidet keinen Fall (Beispiel mit sieben Punkten, je dim 3 und λ = 1). Offen: Quadrikformel, K35a, Kubiken, Rang 13, dann (11, 21).

**Geprüft am Pull Request (Begleitchat).** Actions: alle siebzehn Pakete grün. Workflow: ein Matrixeintrag samt Pfaden.

**Folgeauftrag:** `auftrag-opus-lean-e11-quadrik.md`.

## Opus, Pull Request 1901: `opus-lean-e11-quadrik.md` (22.12.2026)

Auftrag `auftrag-opus-lean-e11-quadrik.md` (Opus 5.5, Effort medium), vier von zehn Rechenblöcken.

**Ergebnis (übernommen).** Neues Paket `paket-e11-quadrik` (eine Datei `E11Quadrik.lean`, 1855 Zeilen, dazu `coord_certificates.py`). Quadrikrelation in der gebrauchten Form ⨆_P (H ∩ ker(·)_{Y_P}) = H (`sup_ker_eq`), höchstens ein Nullpunkt, b ≤ 2 über Kubiken, Rang 13 je Ebene in sieben Lagen mit F₂-Zertifikaten. Damit **`CrossY` im Fall (10, 18, 2)** im Rahmen `BinaryFrame` (`crossY_frame`), und **nur (11, 21) bleibt** (`e11_k11_frame`, `e11_k11_noProfile`). Die Rangzahl 13 selbst ist nur per Programm nachgerechnet; Lean prüft die 18 Identitäten. Nächster Schritt: Astra §§4–6, zuerst u = 2 (formale Kerne in Grad zwei und drei).

**Geprüft am Pull Request (Begleitchat).** Actions: alle achtzehn Pakete grün. Workflow: ein Matrixeintrag samt Pfaden.

**Folgeauftrag:** `auftrag-opus-lean-e11-elf.md`.

## Opus, Pull Request 1900: `opus56-moonshot-m14-m15.md` (22.12.2026)

Auftrag `auftrag-opus56-moonshot-m14-m15.md` (lief mit Opus 5.5, Effort medium), zehn Rechenblöcke.

**Ergebnis (übernommen).**
- 14.3, 14.7, 14.8, 15.3, 15.9, 15.10 liegen alle im Zweig θ ≥ 1 (keine Basis mit d = 0; über Satz I, Q0 und den Fall von 14.2, 15.2). Nicht ausgeschlossen.
- Neues Werkzeug **Quotientenlemma (Q)** für straffe Schemata, an den Katalogschemata der Breiten 16 bis 18 nachgerechnet.
- Einrelationenrest von 15.1: der Fall r = (11,8,10), w = (9,8,9) fällt; drei Zwölferdatensätze von Hand; **62 markierte Datensätze bleiben** (§7, Bauarten α, β, γ). Vermutet: α und β fallen mit einem Fortsetzungstest über die unmarkierten Stellen.
- Nebenbefund: (Q) ersetzt bei 14 drei der vier Fortsetzungsschlüsse aus `chatgpt-typ-3000.md`.

**Nachgerechnet (Begleitchat).** Nur die Kontrollteile (`quotlemma_control.py`, `planes15_check.py`, `mark15.py control`); der volle Lauf (rund 40 CPU-Minuten) nicht.

**Einordnung.** Die sechs θ ≥ 1-Profile brauchen Fables Architektur für m = 14, 15, und die braucht R(⟨3,2,13⟩) = 65 als Eingang. Darum zuerst 13.3.
