Außerhalb der Stufen, ungeprüft, kein Status.

# Abbau mit Zusammenlegen und Ausschlusstest der Ergänzung

**übernommen (Quelle)** — Auftrag: `erkundung/auftrag-claudecode-zusammenlegen-ergaenzung.md`. Skript: `erkundung/claudecode-zusammenlegen-ergaenzung.py`, als Ausgangspunkt diente `erkundung/claudecode-traeger-deltaA0.py`. Gelesener Stand von `main`: Commit `2fa81c4`.

## Urteile vorab

**hergeleitet (Prosa)** — **Zeuge 40 → 35:** Er existiert in dieser Rechnung nicht.
- **Suche:** Für HK8 wurden alle 6946 zulässigen Restriktionen der Kodimension 1 aus der Kandidatenliste exakt ausgewertet, mit Zusammenlegen in allen drei Slots. Der beste Gesamtgewinn ist g = 4. Kein Fall erreicht g = 5.
- **ChatGPTs Restriktion:** Die Koordinatenrestriktion des Zwischenberichts (erste Spalte, gelöschte Produkte 1, 2, 18, 38) ist darunter. Dort bleibt keine Gruppe mit Rangabfall übrig, also g = 4.
- **Vollständigkeit:** Im Rahmen dieser Kandidaten ist g ≤ 4 für k = 1 bei m = 8 vollständig nachgerechnet. Die Kandidatenmenge ist größer als die Trägerlinien aus (C), weil (C) für das Zusammenlegen allein keine endliche Liste liefert (Abschnitt 2). Eine Vollständigkeit über alle Restriktionen über ℚ zeigt diese Rechnung nicht.

**hergeleitet (Prosa)** — **Teil A, k = 1:** HK5, HK6, HK7, HK8, s422e und hk5+hk3 haben alle den besten Gewinn g = 4 = 5k − 1. Zusammenlegen erreicht denselben Wert wie reines Löschen, nie mehr. Es gibt keinen Zeugen mit g ≥ 5 und deshalb keine JSON-Datei.

**hergeleitet (Prosa)** — **Teil A, k = 2:** Kein ausgewertetes Paar erreicht g ≥ 10. Für m ≤ 6 (HK5, HK6, s422e) sind alle Ebenen aus zwei k = 1-Kandidaten abgedeckt, für m ≥ 7 (HK7, HK8, hk5+hk3) eine reduzierte Ebenenliste (Abschnitt 4). Der beste ausgewertete Wert ist überall g = 9 = 5k − 1.

**hergeleitet (Prosa)** — **(V3) mit Zusammenlegen:** Zusammenlegen bringt den fehlenden Ω-Summanden an keinem der sechs Verfahren zurück, weder bei k = 1 noch im abgedeckten Teil von k = 2. Die besten Fälle mit Zusammenlegen fassen je einen Ω-Summanden mit zwei Y-Summanden zusammen und brauchen dafür dieselben Produkte, die sonst die Ausgabelöschung entfernt (Abschnitt 5).

**hergeleitet (Prosa)** — **Teil B, Projektortest:** Er schließt den F₅-Kern `m=4 F_5 alle-rkB2` nicht aus: vec(P) liegt in H, dim H = 169. Der Test enthält auch keine Information über die beiden getrennten Spanntests hinaus, denn H ist stets das Tensorprodukt der beiden Summenräume (Abschnitt 6).

**hergeleitet (Prosa)** — **Teil B, Länge 13:** Eine weitere notwendige Bedingung, der iterierte Biorthogonalitätsfilter, schließt für diesen Kern jede Ergänzung durch 13 Rang-eins-Summanden über F₅ aus.
- Von 43 Spalten überleben 9 mit Spann 5, von 251 Zeilen eine.
- Das ist ein endliches, exaktes Ausschlussargument über F₅ für genau diesen Kern, kein lineares Funktional.
- Die Positivkontrolle an HK5 modulo 5 besteht: vec(P) ∈ H, der Filter bleibt bei vollem Spann stehen, und alle 20 bekannten Ergänzungspaare überleben.

## 1. Quellen und Rahmen

**übernommen (Quelle)** — Aus `erkundung/chatgpt-ergaenzung-kompression.md` §A: Die exakte Einsparung einer formatgetreuen Restriktion mit Zusammenlegen ist g = r − Σ_G h_G. Dabei ist h_G der Matrixrang des Gruppenanteils einer Gruppe mit gemeinsamer projektiver Faktorlinie in einem Slot. Daraus übernommen sind auch die Koordinatentabelle (Maxima 4 und 9) und die Meldung, dass 40 → 35 nicht reproduziert ist. Aus §B stammen der Projektortest P = Σ c_i d_i, die Räume E_x und F_y, der Spann H und die Positivkontrolle an HK5.

**übernommen (Quelle)** — Aus `erkundung/chatgpt-kompression.md` §3.1, §3.2, §5: die Restriktion E = S ⊕ D. Ein Produkt stirbt, wenn V_t ⊆ S^⊥ oder W_t ⊆ D. Kriterium (C), M_k und die Tabelle der HK-Verfahren.

**übernommen (Quelle)** — Aus `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` §1, §4.7, §5:
- **Kerngleichungen:** B_u C_t A_u + U_t V_u = δ_tu I₂.
- **Gestalt der Ergänzung:** augmentierte Spalten (x ⊗ B, q) und Dualzeilen (y ⊗ C, p).
- **Kern `m=4 F_5 alle-rkB2`:** ℓ = 6, Δ_A = 1, zulässige Spanns 13/13. Seine expliziten Zeugen scheitern an den (1,1)-Kreuzblöcken.

**hergeleitet (Prosa)** — Gelesen habe ich die Leseliste: `CLAUDE.md`, den Zwischenbericht ganz, die genannten Abschnitte der Kompression und des Antigravity-Berichts, `suche_delta1.py` (Kopf, Bau der Familie, `sample_best`, Hauptprogramm), `zeugen.py`, den Kopf und die Funktionsliste von `span_engine.py`, in `suche_delta1_ausgabe.txt` die Zeilen zum F₅-Kern, `verfahren/README.md` und die vier HK-Dateien, dazu meine eigenen Dateien. Keine Datei der Nicht-öffnen-Liste wurde geöffnet. Im Ordner `allgemein/` liegt eine Datei `pruefung-*.md`; sie erschien nur im Verzeichnislisting. Aus dem Projektgedächtnis wurde nichts eingeblendet.

## 2. Teil A: Modell und Kandidaten

**hergeleitet (Prosa)** — Eine Restriktion der Kodimension k ist ein Paar (Φ, D):
- Φ = S^⊥ ⊆ E* und D ⊆ E, beide k-dimensional, mit nicht ausgearteter Paarung Φ × D.
- Die restringierten Faktoren sind v′ = v mod Φ (Zeilen von v als Funktionale auf S) und w′ = w mod D.
- u bleibt unverändert, und das Ergebnis ist exakt ⟨3,2,m−k⟩.
- Basiswechsel in S und E/D ändern weder Proportionalitäten noch Ränge. Deshalb rechnet die Suche in Quotientenkoordinaten. Nur die Zeugenkonstruktion benutzt echte Matrizen X, Y mit XY = I.

**hergeleitet (Prosa)** — Gruppen und Gewinn:
- **Klassen:** In jedem Slot bilden die überlebenden Produkte Klassen gleicher projektiver Faktorlinie (u, v′ oder w′).
- **Gruppenkosten:** Eine Gruppe G in Slot A kostet rk Σ λ_i v′_i ⊗ w′_i, in Slot B rk Σ λ_i u_i ⊗ w′_i, in Slot C rk Σ λ_i u_i ⊗ v′_i.
- **Wahl der Gruppen:** Jedes Produkt geht in höchstens eine Gruppe. Innerhalb einer Klasse lohnt nur eine Gruppe, weil der Rang subadditiv ist. Eine Klasse mit vollem Rang hat nur Teilmengen mit vollem Rang und fällt weg.
- **Optimum:** Die übrigen Klassen zerfallen in Komponenten, die durch gemeinsame Produkte verbunden sind. Jede Komponente wird erschöpfend durchsucht. Gewinn g = Zahl der Gelöschten + Σ (|G| − h_G).

**hergeleitet (Prosa)** — Warum (C) hier nicht reicht: Für reines Löschen genügen nach (C) die Trägerlinien. Beim Zusammenlegen hängt der Gewinn aber nicht nur von der Menge der getöteten Produkte ab, sondern von der genauen Lage von Φ und D.
- **Beispiel:** Zwei Rang-eins-Eingaben c φ_sᵀ und c φ_tᵀ mit gleichem Spaltenvektor c werden für jedes Φ auf der Geraden durch φ_s und φ_t proportional, also auf unendlich vielen Kandidaten.
- **Was trotzdem gilt:** Die Menge {(Φ, D) : g ≥ g₀} ist Zariski-abgeschlossen, weil Proportionalität und Rangabfall abgeschlossene Bedingungen sind. Ein Maximum liegt deshalb auf Schnitten der Ereignisorte.

**hergeleitet (Prosa)** — Kandidatenliste für k = 1, getrennt für Φ (aus den v) und für D (aus den w):
- **Trägerpunkte:** eindimensionale V_t bzw. W_t.
- **Büschelpunkte:** für jedes Produktpaar (s, t) die rationalen λ mit rk(v_s − λ v_t) ≤ 1, Punkt = Zeilenraum.
- **Ereignislinien:** Büschel, die ganz aus Rang ≤ 1 bestehen, und alle Geraden durch zwei Trägerpunkte.
- **Schnittpunkte:** Linie mit Linie und Linie mit Trägerraum der Dimension ≥ 2, wenn der Schnitt ein Punkt ist.
- **Generische Punkte:** ein Punkt auf jeder Ereignislinie, dazu ein globaler generischer Punkt.
- **Auswertung:** jedes Paar (Φ, D) mit φ·d ≠ 0.

**offen** — Grenzen der Kandidatenliste. Nicht abgedeckt sind:
- Abhängigkeitsorte von drei oder mehr Faktoren, die keine dieser Linien sind;
- gemeinsame Bedingungen an (Φ, D), die von den Verhältnissen λ_i abhängen (Rangabfall einer B- oder C-Gruppe, wenn beide Seiten zugleich ausgeartet sind);
- irrationale Punkte.
- **Folge:** Für diese Fälle ist das Maximum nicht gezeigt.

## 3. Teil A, k = 1

**hergeleitet (Prosa)** — Ergebnisse je Verfahren (Kandidaten Φ × D, zulässige Paare, bester Gewinn):

| Verfahren | m | Kandidaten Φ | Kandidaten D | Restriktionen | bester Gewinn g | g − 5 |
|---|---|---|---|---|---|---|
| HK5 | 5 | 56 | 22 | 857 | 4 | −1 |
| HK6 | 6 | 81 | 34 | 1671 | 4 | −1 |
| HK7 | 7 | 106 | 54 | 3475 | 4 | −1 |
| HK8 | 8 | 137 | 88 | 6946 | 4 | −1 |
| s422e | 5 | 56 | 32 | 1288 | 4 | −1 |
| hk5+hk3 | 8 | 138 | 49 | 3492 | 4 | −1 |

**hergeleitet (Prosa)** — Wie g = 4 zustande kommt: Bei HK5 bis HK8 und hk5+hk3 auf zwei Wegen.
- **Reines Löschen:** zwei Eingabe- und zwei Ausgabelöschungen. Bei HK8 ist das die Restriktion des Zwischenberichts, Φ = D = ⟨e₁⟩ mit den Produkten 1, 2, 18, 38.
- **Löschen und Zusammenlegen:** zwei Eingabelöschungen und zwei B-Gruppen aus je drei Produkten mit Rang 2. Bei HK8 sind das B[4, 17, 18] und B[16, 38, 40] mit D = ⟨e₁ − e₂⟩.

**hergeleitet (Prosa)** — Die Gruppen enthalten genau die Produkte, die die Ausgabelöschung sonst entfernt (bei HK8 18 und 38, bei HK5 12 und 23, bei HK7 17 und 35). Eine Mischform ist ebenfalls g = 4: bei HK8 drei Löschungen und B[16, 38, 40], bei s422e drei Löschungen und B[14, 18, 22]. Der fünfte Summand fehlt also in beiden Formen.

**hergeleitet (Prosa)** — Kontrolle des Modells: Für jedes Verfahren baut das Skript einen besten Fall mit Zusammenlegen als echtes Verfahren mit X, Y, XY = I und prüft die Brent-Gleichungen exakt.
- **Ganzzahlige Faktorisierung:** Die Gruppenmatrizen werden über eine Gitterbasis ganzzahlig mit genau h_G Termen faktorisiert.
- **Ergebnis:** Alle sechs Kontrollen ergeben ein Verfahren der Länge r − 4 für ⟨3,2,m−1⟩ über ℤ ohne verletzte Gleichung, zum Beispiel HK8 → ⟨3,2,7⟩ mit 36 Produkten, 1764 Gleichungen, 0 verletzt.

## 4. Teil A, k = 2

**hergeleitet (Prosa)** — Kandidaten für k = 2:
- **Ebenen Φ und D:** alle Ebenen, die von zwei k = 1-Kandidaten aufgespannt werden, dazu die zweidimensionalen Trägerräume und eine generische Ebene.
- **Reduzierte Liste ab m = 7:** Die volle Paarzahl wäre zu groß, deshalb gelten für HK7, HK8 und hk5+hk3 nur Ebenen aus zwei besonderen Punkten (Träger-, Büschel- und Schnittpunkte) oder aus einem besonderen und dem generischen Punkt. Es fehlen dort die Ebenen durch generische Punkte von Ereignislinien.
- **Schranke:** Ausgewertet wird jedes zulässige Paar, dessen obere Schranke 10 erreicht. Die Schranke ist die Summe zweier Seitenschranken: Löschungen der Seite, Σ(|Klasse| − 1) im eigenen Slot und für jede u-Klasse (lebende Mitglieder − Rang ihrer Faktoren auf dieser Seite).
- **Gültigkeit der Schranke:** Nach Sylvester ist der Gewinn einer A-Gruppe höchstens (|G| − rk X) + (|G| − rk Y). Die Größe |T| − rk ist monoton beim Entfernen von Mitgliedern.

| Verfahren | Ebenen Φ | Ebenen D | Paare mit Schranke ≥ 10 | exakt ausgewertet | Paare mit g ≥ 10 | bestes g | Abdeckung |
|---|---|---|---|---|---|---|---|
| HK5 | 1244 | 185 | 109953 | 69015 | 0 | 9 | voll |
| HK6 | 2639 | 464 | 835255 | 460613 | 0 | 9 | voll |
| HK7 | 337 | 157 | 49061 | 15022 | 0 | 9 | reduziert |
| HK8 | 449 | 431 | 174952 | 47374 | 0 | 9 | reduziert |
| s422e | 1229 | 400 | 271985 | 190046 | 0 | 9 | voll |
| hk5+hk3 | 449 | 174 | 75165 | 16783 | 0 | 9 | reduziert |

**hergeleitet (Prosa)** — Paare unter der Schranke können g ≥ 10 nicht erreichen. In den abgedeckten Ebenenlisten gibt es also kein Paar mit g ≥ 10. Auch hier hat jedes Verfahren einen besten Fall mit Zusammenlegen, der als echtes Verfahren für ⟨3,2,m−2⟩ gebaut und per Brent mit 0 Verletzungen bestätigt wurde. Bei HK6 sind es zwei A-Gruppen über die Blockgrenze (A[9, 24] und A[14, 29] mit Rang 1), über ℚ.

**offen** — Für m ≥ 7 fehlen die Ebenen durch generische Punkte von Ereignislinien. Die Abbruchgrenze war die Rechenzeit: Die volle Liste hätte bei HK8 etwa 3,6 · 10⁷ Paare. Ebenen aus Ereignissen mit drei Faktoren fehlen bei allen m.

## 5. (V3) mit Zusammenlegen

**hergeleitet (Prosa)** — Die Trägertabellen zeigten M_k = 5k − 1 ohne Block, und im Zeugen fehlte ein Ω-Summand. Mit Zusammenlegen ändert sich der Wert in den hier abgedeckten Fällen nicht: k = 1 bei allen sechs Verfahren, k = 2 in den abgedeckten Ebenenlisten. Zusammenlegen bringt den fehlenden Summanden an keinem der Verfahren zurück.

**hergeleitet (Prosa)** — Das Muster aus Abschnitt 3: Die gewinnbringenden B-Gruppen der gezeigten besten Fälle bestehen aus einem Ω-Summanden und zwei Y-Summanden. Die u der drei Produkte haben zusammen Rang 2, das u des Ω-Summanden liegt also im Spann der beiden Y-u.
- **Daten:** Das gilt für die zwölf B-Gruppen aus HK5 bis HK8 und s422e, die in der Rohausgabe stehen (Modus U des Skripts, Anhang 2). Nicht nachgerechnet sind die Gruppe B[27, 32, 34] von hk5+hk3 und die C-Gruppe C[5, 8, 21] von s422e bei k = 2.
- **Lage:** In allen zwölf Gruppen liegen die beiden Y-Linien in der Eingabeebene V_t des Ω-Summanden. Φ macht die drei v′ proportional.
- **Mechanismus:** Bei generischem w′ ist der Gruppenrang dann rk{u} = 2. Die Gruppe spart genau einen Term, sie nimmt den Ω-Summanden in die beiden Y-Summanden auf.

**hergeleitet (Prosa)** — Folgerung für (V3): Zusammenlegen spart gerade einen Ω-Summanden, aber nur zusammen mit zwei Y-Summanden, von denen einer sonst durch die Ausgabelöschung fällt. Zusammenlegen ersetzt in den Daten die Ausgabelöschung, es ergänzt sie nicht. Deshalb bleibt es bei 5k − 1.

**offen** — Ob dieses Muster allgemein aus (4.1) und (V2) folgt, ist nicht untersucht. Ebenso offen ist, ob mehrfach nacheinander angewandtes Zusammenlegen mit neuen Faktoren mehr bringt. Die neuen Faktoren aus einer Rangfaktorisierung sind nicht eindeutig, und dieser Schritt wurde nicht gerechnet.

## 6. Teil B: Projektortest am F₅-Kern

**hergeleitet (Prosa)** — Kern: Das Skript ruft `sample_best` aus `suche_delta1.py` mit derselben Familie, denselben Seeds (s·29 + 101, s = 1 … 20) und t = s = 2 auf. Die Auswahlzeile ist identisch mit der Zeile in `suche_delta1_ausgabe.txt` (n = 7, col_adm = 13, row_adm = 13). Die sechs Blöcke (A_t, B_t, C_t, U_t, V_t) stehen in der Rohausgabe.

**hergeleitet (Prosa)** — Bau der Matrizen, Koordinaten (i, b, k) mit 6m = 24 Stellen und eine augmentierte Stelle (N = 25):
- **Spalte (u, z′) von L0:** A_u[i, z′] · B_u[b, k], augmentiert V_u[z′].
- **Zeile (t, z) von R0:** δ_{bz} · C_t[k, i], augmentiert U_t[z].
- **Paarung:** Das Skalarprodukt ist dann yᵀ B C x + pᵀq, und R0 L0 = (B_u C_t A_u + U_t V_u)_{t,u} = I₁₂. Das Skript bestätigt das.
- **Projektor:** E = ker R0 und F = ker L0ᵀ haben beide Dimension 13. P = I − L0 R0 ist idempotent vom Rang 13 mit R0 P = 0 und P L0 = 0.

**hergeleitet (Prosa)** — E_x und F_y über alle Punkte:
- **E_x:** Unbekannte (B, q). Nur 8 der 31 Punkte haben E_x ≠ 0: x = 001 mit Dimension 1, dazu 013, 104, 111, 122, 130, 133, 140 mit Dimension 2, zusammen 15.
- **F_y:** Unbekannte (C, p). Die Dimensionen sind 4, 1, 3, 3, 1, 3 für y = 01, 10, 11, 12, 13, 14.
- **Summenräume:** Beide haben Dimension 13.
- **H:** Aus den 225 Erzeugern vec(e f) hat H die Dimension 169, und vec(P) liegt in H. Ein Ausschlusszertifikat in Form eines Funktionals gibt es daher nicht.

**hergeleitet (Prosa)** — Warum das so kommen musste: Der Spann der Produkte e ⊗ f mit e ∈ E_x, f ∈ F_y über alle (x, y) ist wegen der Bilinearität gleich (Σ_x E_x) ⊗ (Σ_y F_y).
- **Folge:** vec(P) liegt genau dann in H, wenn das Bild von P in Σ_x E_x und der Zeilenraum von P in Σ_y F_y liegt. Bei vollen Summenräumen ist das immer erfüllt.
- **Gegen den Zwischenbericht:** Der Projektortest ist damit gleichwertig zu den beiden getrennten Spanntests. Er benutzt nicht mehr Information, wie §B des Zwischenberichts annimmt. Der Antigravity-Bericht hatte beide Spanns schon als voll gemeldet (13/13).

**hergeleitet (Prosa)** — Weitere notwendige Bedingung für die Länge 13: Eine Ergänzung durch 13 Rang-eins-Summanden ist eine Basis c₁ … c₁₃ von E und Zeilen d₁ … d₁₃ in F mit d_i c_j = δ_ij (DC = I; dann CD = P). Dabei ist jedes c_i ein Punkt eines E_x und jedes d_i ein Punkt eines F_y, jeweils mit nichtverschwindendem physischen Anteil.
- **Bedingung:** Jedes d_i annulliert die 12 übrigen, linear unabhängigen c_j. Also muss die Menge der von d_i annullierten Spalten Rang ≥ 12 haben, und d_i darf nicht alle Spalten annullieren. Dual gilt dasselbe für jedes c_i.
- **Iteration:** Die c_i und d_i jeder Ergänzung überleben jede Filterrunde. Spannen die Überlebenden weniger als 13 Dimensionen, gibt es keine Ergänzung.
- **Endliche Rechnung:** Über F₅ sind die Spalten- und Zeilenmengen endlich (43 Spalten, 251 Zeilen). Die Prüfung ist eine vollständige Aufzählung.

**hergeleitet (Prosa)** — Ergebnis am Kern:
- **Zeilen:** Die von einer Zeile annullierten Spalten haben höchstens Rang 10, außer bei einer einzigen Zeile mit Rang 12.
- **Spalten:** Die annullierenden Zeilen haben je Spalte Rang 9 bis 12.
- **Erste Runde:** Es bleiben 1 Zeile und 9 Spalten mit Spann 1 bzw. 5, weit unter 13.
- **Folgerung:** Dieser Kern lässt sich über F₅ nicht durch 13 Rang-eins-Summanden zu einem Verfahren ergänzen. Ein solches Verfahren hätte für ⟨3,2,4⟩ die Länge 6 + 13 = 19. Die Aussage gilt für genau diesen Kern und über F₅, nicht für andere Kerne oder Körper.

**hergeleitet (Prosa)** — Positivkontrolle am selben Programm: HK5 modulo 5 mit den fünf Ω-Summanden als Kern (Δ_A = 0, N = 30).
- **Matrizen:** R0 L0 = I₁₀, E und F haben Dimension 20, alle 31 Punkte x haben E_x ≠ 0, dim H = 400 = 20², und vec(P) ∈ H.
- **Filter:** Er stabilisiert sich nach zwei Runden bei 38174 Zeilen und 611 Spalten mit vollem Spann 20.
- **Bekannte Ergänzung:** Die 20 Paare aus den Y-Summanden (Spalte x ⊗ v, Zeile y ⊗ wᵀ mit u = x yᵀ) überleben alle und sind biorthogonal.
- **Folgerung:** Der Filter entfernt bei bekannter Ergänzung nichts Nötiges.

**offen** — Grenzen von Teil B:
- **Kein Funktional:** Der Ausschluss ist kein lineares Funktional, sondern eine vollständige endliche Aufzählung über F₅. Ein Gegenleser kann ihn mit den ausgegebenen Überlebenden und den Rang-Histogrammen nachvollziehen.
- **Nicht untersucht:** der Kern über F₁₀₀₀₇, Erweiterungskörper von F₅ und die anderen Vollrang-Zeugen der Tabelle in §5 des Antigravity-Berichts.

## 7. Verbrauch

**hergeleitet (Prosa)** — Drei Rechenblöcke:
- **Block 1:** Probeläufe an HK5 und ein erster, abgebrochener HK6-Lauf für k = 2, parallel der erste Lauf von Teil B.
- **Block 2:** Zeitmessungen nach dem Umbau der Auswertung.
- **Block 3:** der Lauf im Anhang, 12 min 19 s.
- **Sonst:** keine Subagenten, keine Fremdmodelle. Kein Eintrag in `versuche/`; der Auftrag nennt nur Bericht und Skript.

## Anhang: Rohausgabe

**hergeleitet (Prosa)** — Aufruf aus der Wurzel des Repos: `python3 -I -B erkundung/claudecode-zusammenlegen-ergaenzung.py`. Teil B importiert `suche_delta1.py` und `span_engine.py` aus `erkundung/abflachung-bloecke/allgemein/`, um den Kern unverändert nachzubauen; die Zeile `m4_F5_alle_rkB2 …` stammt aus diesem Quellskript. Die Ausgabe ist unverändert. Der Modus U (Anhang 2) wurde nach diesem Lauf ins Skript aufgenommen; der Code der Teile A und B blieb dabei unverändert.

```text
=== Teil A: Abbau mit Zusammenlegen

--- 3x2x5-r25-hk71: m=5 r=25  Brent 900 Gleichungen, verletzt 0
 k=1, alle Paare (Phi, D) aus den Kandidatenlisten:
  Kandidaten Phi: 56 (Ereignislinien 35, Raeume 5); Kandidaten D: 22 (Ereignislinien 10, Raeume 13)
  Restriktionen ausgewertet: 857, Zeit 0 s
  Verteilung des Gewinns g: g=0:556  g=1:66  g=3:104  g=4:131
  bester Gewinn g = 4  (5k = 5, Differenz -1)
    Phi=<1,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,0> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 12, 23]  Gruppen: -
    Phi=<1,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,1> [Buendel]  geloescht=[1, 2]  Gruppen: B[3, 11, 12]->2 B[9, 23, 25]->2
    Phi=<1,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,-1,0,0,0> [Buendel]  geloescht=[1, 2]  Gruppen: B[3, 11, 12]->2 B[9, 23, 25]->2
  Kontrolle mit Zusammenlegen: Phi=<1,0,0,0,0> D=<1,0,0,0,1> Gruppen B[3, 11, 12]->2 B[9, 23, 25]->2: gebautes Verfahren <3,2,4> mit 21 Produkten ueber Z, Brent 576 Gleichungen, verletzt 0
 k=2, Ebenen aus zwei k=1-Kandidaten, exakte Auswertung aller zulaessigen Paare mit Schranke >= 10:
  Ebenen Phi: 1244, Ebenen D: 185, Paare gesamt 230140, Aufbau 0 s
  Paare mit Schranke >= 10: 109953, davon zulaessig und exakt ausgewertet: 69015, Zeit 11 s
  Verteilung des Gewinns g unter den ausgewerteten Paaren: g=0:4680  g=1:5678  g=2:2478  g=3:7911  g=4:26221  g=5:6613  g=6:3288  g=7:5434  g=8:2681  g=9:4031
  bester Gewinn unter den ausgewerteten Paaren: 9; Paare mit g >= 10: 0
    Phi=<0,0,0,1,0;0,0,0,0,1>  D=<0,0,0,1,0;0,0,0,0,1>  geloescht=[7, 8, 9, 10, 19, 20, 21, 22, 24]  Gruppen: -
    Phi=<0,0,0,1,0;0,0,0,0,1>  D=<1,0,0,0,1;0,0,0,1,0>  geloescht=[7, 8, 9, 10, 19, 20, 21, 22]  Gruppen: B[1, 24, 25]->2
    Phi=<0,0,0,1,0;0,0,0,0,1>  D=<0,0,1,-1,0;0,0,0,0,1>  geloescht=[7, 8, 9, 10, 20, 21, 22, 24]  Gruppen: B[6, 17, 19]->2
  Kontrolle mit Zusammenlegen: Phi=<0,0,0,1,0;0,0,0,0,1> D=<1,0,0,0,1;0,0,0,1,0> Gruppen B[1, 24, 25]->2: gebautes Verfahren <3,2,3> mit 16 Produkten ueber Z, Brent 324 Gleichungen, verletzt 0

--- 3x2x6-r30-hk71: m=6 r=30  Brent 1296 Gleichungen, verletzt 0
 k=1, alle Paare (Phi, D) aus den Kandidatenlisten:
  Kandidaten Phi: 81 (Ereignislinien 54, Raeume 6); Kandidaten D: 34 (Ereignislinien 15, Raeume 18)
  Restriktionen ausgewertet: 1671, Zeit 1 s
  Verteilung des Gewinns g: g=0:819  g=1:210  g=2:273  g=3:72  g=4:297
  bester Gewinn g = 4  (5k = 5, Differenz -1)
    Phi=<1,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,0,0> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 8, 13]  Gruppen: -
    Phi=<1,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,1,1,0,0,0> [Buendel]  geloescht=[1, 2]  Gruppen: B[3, 7, 8]->2 B[5, 13, 15]->2
    Phi=<1,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,1,0,0,0> [Buendel]  geloescht=[1, 2]  Gruppen: B[3, 7, 8]->2 B[5, 13, 15]->2
  Kontrolle mit Zusammenlegen: Phi=<1,0,0,0,0,0> D=<1,1,1,0,0,0> Gruppen B[3, 7, 8]->2 B[5, 13, 15]->2: gebautes Verfahren <3,2,5> mit 26 Produkten ueber Z, Brent 900 Gleichungen, verletzt 0
 k=2, Ebenen aus zwei k=1-Kandidaten, exakte Auswertung aller zulaessigen Paare mit Schranke >= 10:
  Ebenen Phi: 2639, Ebenen D: 464, Paare gesamt 1224496, Aufbau 0 s
  Paare mit Schranke >= 10: 835255, davon zulaessig und exakt ausgewertet: 460613, Zeit 332 s
  Verteilung des Gewinns g unter den ausgewerteten Paaren: g=0:23123  g=1:21766  g=2:79152  g=3:57406  g=4:145590  g=5:36780  g=6:43243  g=7:18016  g=8:22237  g=9:13300
  bester Gewinn unter den ausgewerteten Paaren: 9; Paare mit g >= 10: 0
    Phi=<0,0,0,0,1,0;0,0,0,0,0,1>  D=<0,1,0,0,3,0;0,0,1,0,0,3>  geloescht=[18, 19, 20, 21, 25, 26, 27]  Gruppen: A[9, 24]->1 A[14, 29]->1
    Phi=<0,0,0,0,1,0;0,0,0,0,0,1>  D=<0,0,0,0,1,0;0,0,0,0,0,1>  geloescht=[18, 19, 20, 21, 24, 25, 26, 27, 29]  Gruppen: -
    Phi=<0,0,0,0,1,0;0,0,0,0,0,1>  D=<0,0,0,1,-1,0;0,0,0,0,0,1>  geloescht=[18, 19, 20, 21, 25, 26, 27, 29]  Gruppen: B[17, 22, 24]->2
  Kontrolle mit Zusammenlegen: Phi=<0,0,0,0,1,0;0,0,0,0,0,1> D=<0,1,0,0,3,0;0,0,1,0,0,3> Gruppen A[9, 24]->1 A[14, 29]->1: gebautes Verfahren <3,2,4> mit 21 Produkten ueber Q, Brent 576 Gleichungen, verletzt 0

--- 3x2x7-r35-hk71: m=7 r=35  Brent 1764 Gleichungen, verletzt 0
 k=1, alle Paare (Phi, D) aus den Kandidatenlisten:
  Kandidaten Phi: 106 (Ereignislinien 77, Raeume 7); Kandidaten D: 54 (Ereignislinien 34, Raeume 15)
  Restriktionen ausgewertet: 3475, Zeit 1 s
  Verteilung des Gewinns g: g=0:2746  g=1:118  g=2:47  g=3:304  g=4:260
  bester Gewinn g = 4  (5k = 5, Differenz -1)
    Phi=<1,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,0,0,-1> [Buendel/Schnitt/Traeger]  geloescht=[1, 2]  Gruppen: B[4, 16, 17]->2 B[14, 34, 35]->2
    Phi=<1,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 17, 35]  Gruppen: -
    Phi=<1,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,-1,0,0,0,0,0> [Buendel/Schnitt]  geloescht=[1, 2]  Gruppen: B[4, 16, 17]->2 B[14, 34, 35]->2
  Kontrolle mit Zusammenlegen: Phi=<1,0,0,0,0,0,0> D=<1,0,0,0,0,0,-1> Gruppen B[4, 16, 17]->2 B[14, 34, 35]->2: gebautes Verfahren <3,2,6> mit 31 Produkten ueber Z, Brent 1296 Gleichungen, verletzt 0
 k=2, Ebenen aus zwei besonderen Punkten (Traeger, Buendel, Schnitt) oder einem besonderen und dem generischen Punkt, exakte Auswertung aller zulaessigen Paare mit Schranke >= 10:
  Ebenen Phi: 337, Ebenen D: 157, Paare gesamt 52909, Aufbau 0 s
  Paare mit Schranke >= 10: 49061, davon zulaessig und exakt ausgewertet: 15022, Zeit 6 s
  Verteilung des Gewinns g unter den ausgewerteten Paaren: g=0:1080  g=1:557  g=2:436  g=3:1874  g=4:3817  g=5:1411  g=6:1029  g=7:2353  g=8:1748  g=9:717
  bester Gewinn unter den ausgewerteten Paaren: 9; Paare mit g >= 10: 0
    Phi=<0,0,0,0,0,1,0;0,0,0,0,0,0,1>  D=<0,0,0,0,0,1,0;0,0,0,0,0,0,1>  geloescht=[11, 12, 13, 14, 27, 30, 31, 32, 33]  Gruppen: -
    Phi=<0,0,0,0,0,1,0;0,0,0,0,0,0,1>  D=<0,0,0,0,1,-1,0;0,0,0,0,0,0,1>  geloescht=[11, 12, 13, 14, 30, 31, 32, 33]  Gruppen: B[10, 27, 28]->2
    Phi=<0,0,0,0,0,1,0;0,0,0,0,0,0,1>  D=<1,0,0,0,0,0,-1;0,0,0,0,0,1,0>  geloescht=[1, 11, 12, 13, 14, 27, 30, 31, 32]  Gruppen: -
  Kontrolle mit Zusammenlegen: Phi=<0,0,0,0,0,1,0;0,0,0,0,0,0,1> D=<0,0,0,0,1,-1,0;0,0,0,0,0,0,1> Gruppen B[10, 27, 28]->2: gebautes Verfahren <3,2,5> mit 26 Produkten ueber Z, Brent 900 Gleichungen, verletzt 0

--- 3x2x8-r40-hk71: m=8 r=40  Brent 2304 Gleichungen, verletzt 0
 k=1, alle Paare (Phi, D) aus den Kandidatenlisten:
  Kandidaten Phi: 137 (Ereignislinien 104, Raeume 8); Kandidaten D: 88 (Ereignislinien 55, Raeume 13)
  Restriktionen ausgewertet: 6946, Zeit 6 s
  Verteilung des Gewinns g: g=0:5578  g=1:288  g=2:202  g=3:603  g=4:275
  bester Gewinn g = 4  (5k = 5, Differenz -1)
    Phi=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 18, 38]  Gruppen: -
    Phi=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,-1,-1,0,0,0,0,0> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 4]  Gruppen: B[16, 38, 40]->2
    Phi=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,-1,0,0,0,0,0,0> [Buendel/Schnitt]  geloescht=[1, 2]  Gruppen: B[4, 17, 18]->2 B[16, 38, 40]->2
  Kontrolle mit Zusammenlegen: Phi=<1,0,0,0,0,0,0,0> D=<1,-1,-1,0,0,0,0,0> Gruppen B[16, 38, 40]->2: gebautes Verfahren <3,2,7> mit 36 Produkten ueber Z, Brent 1764 Gleichungen, verletzt 0
 k=2, Ebenen aus zwei besonderen Punkten (Traeger, Buendel, Schnitt) oder einem besonderen und dem generischen Punkt, exakte Auswertung aller zulaessigen Paare mit Schranke >= 10:
  Ebenen Phi: 449, Ebenen D: 431, Paare gesamt 193519, Aufbau 0 s
  Paare mit Schranke >= 10: 174952, davon zulaessig und exakt ausgewertet: 47374, Zeit 41 s
  Verteilung des Gewinns g unter den ausgewerteten Paaren: g=0:5736  g=1:2179  g=2:1036  g=3:9015  g=4:12018  g=5:2687  g=6:3594  g=7:6361  g=8:3633  g=9:1115
  bester Gewinn unter den ausgewerteten Paaren: 9; Paare mit g >= 10: 0
    Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  D=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  geloescht=[13, 14, 15, 16, 32, 35, 36, 37, 39]  Gruppen: -
    Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  D=<0,0,0,0,0,1,1,0;0,0,0,0,0,0,0,1>  geloescht=[13, 14, 15, 16, 35, 36, 37, 39]  Gruppen: B[12, 32, 34]->2
    Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  D=<0,0,0,0,0,1,0,1;0,0,0,0,0,0,1,-1>  geloescht=[13, 14, 15, 16, 35, 36, 37]  Gruppen: B[2, 39, 40]->2 B[12, 32, 34]->2
  Kontrolle mit Zusammenlegen: Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1> D=<0,0,0,0,0,1,1,0;0,0,0,0,0,0,0,1> Gruppen B[12, 32, 34]->2: gebautes Verfahren <3,2,6> mit 31 Produkten ueber Z, Brent 1296 Gleichungen, verletzt 0

--- 3x2x5-r25-s422e: m=5 r=25  Brent 900 Gleichungen, verletzt 0
 k=1, alle Paare (Phi, D) aus den Kandidatenlisten:
  Kandidaten Phi: 56 (Ereignislinien 35, Raeume 5); Kandidaten D: 32 (Ereignislinien 17, Raeume 10)
  Restriktionen ausgewertet: 1288, Zeit 0 s
  Verteilung des Gewinns g: g=0:863  g=1:46  g=2:49  g=3:163  g=4:167
  bester Gewinn g = 4  (5k = 5, Differenz -1)
    Phi=<1,1,1,1,1> [Buendel/Schnitt/Traeger]  D=<1,1,0,0,-1> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 21]  Gruppen: B[14, 18, 22]->2
    Phi=<1,1,1,1,1> [Buendel/Schnitt/Traeger]  D=<0,0,0,1,0> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 17]  Gruppen: B[14, 18, 22]->2
    Phi=<1,1,1,1,1> [Buendel/Schnitt/Traeger]  D=<0,1,0,-1,-1> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 9, 22]  Gruppen: -
  Kontrolle mit Zusammenlegen: Phi=<1,1,1,1,1> D=<1,1,0,0,-1> Gruppen B[14, 18, 22]->2: gebautes Verfahren <3,2,4> mit 21 Produkten ueber Z, Brent 576 Gleichungen, verletzt 0
 k=2, Ebenen aus zwei k=1-Kandidaten, exakte Auswertung aller zulaessigen Paare mit Schranke >= 10:
  Ebenen Phi: 1229, Ebenen D: 400, Paare gesamt 491600, Aufbau 0 s
  Paare mit Schranke >= 10: 271985, davon zulaessig und exakt ausgewertet: 190046, Zeit 51 s
  Verteilung des Gewinns g unter den ausgewerteten Paaren: g=0:21115  g=1:20681  g=2:11354  g=3:34373  g=4:58744  g=5:12762  g=6:8960  g=7:12519  g=8:4397  g=9:5141
  bester Gewinn unter den ausgewerteten Paaren: 9; Paare mit g >= 10: 0
    Phi=<0,0,1,0,0;0,0,0,1,0>  D=<0,1,0,-1,0;0,0,1,0,-1>  geloescht=[3, 4, 6, 7, 15, 16, 20, 24]  Gruppen: C[5, 8, 21]->2
    Phi=<0,1,0,-3,1;0,0,1,3,0>  D=<0,1,0,-1,0;0,0,1,0,-1>  geloescht=[3, 4, 6, 7, 8, 16, 20, 24]  Gruppen: C[13, 15, 25]->2
    Phi=<0,1,0,0,0;0,0,0,1,0>  D=<0,1,0,0,-1;0,0,0,1,0>  geloescht=[2, 9, 13, 17, 19, 22, 23]  Gruppen: C[1, 10, 14]->2 C[7, 11, 25]->2
  Kontrolle mit Zusammenlegen: Phi=<0,0,1,0,0;0,0,0,1,0> D=<0,1,0,-1,0;0,0,1,0,-1> Gruppen C[5, 8, 21]->2: gebautes Verfahren <3,2,3> mit 16 Produkten ueber Z, Brent 324 Gleichungen, verletzt 0

--- hk5+hk3: m=8 r=40  Brent 2304 Gleichungen, verletzt 0
 k=1, alle Paare (Phi, D) aus den Kandidatenlisten:
  Kandidaten Phi: 138 (Ereignislinien 104, Raeume 8); Kandidaten D: 49 (Ereignislinien 28, Raeume 22)
  Restriktionen ausgewertet: 3492, Zeit 3 s
  Verteilung des Gewinns g: g=0:2467  g=1:348  g=2:72  g=3:218  g=4:387
  bester Gewinn g = 4  (5k = 5, Differenz -1)
    Phi=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  geloescht=[1, 2, 12, 23]  Gruppen: -
    Phi=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,0,0,0,1,0,0,0> [Buendel]  geloescht=[1, 2]  Gruppen: B[3, 11, 12]->2 B[9, 23, 25]->2
    Phi=<1,0,0,0,0,0,0,0> [Buendel/Schnitt/Traeger]  D=<1,-1,0,0,0,0,0,0> [Buendel]  geloescht=[1, 2]  Gruppen: B[3, 11, 12]->2 B[9, 23, 25]->2
  Kontrolle mit Zusammenlegen: Phi=<1,0,0,0,0,0,0,0> D=<1,0,0,0,1,0,0,0> Gruppen B[3, 11, 12]->2 B[9, 23, 25]->2: gebautes Verfahren <3,2,7> mit 36 Produkten ueber Z, Brent 1764 Gleichungen, verletzt 0
 k=2, Ebenen aus zwei besonderen Punkten (Traeger, Buendel, Schnitt) oder einem besonderen und dem generischen Punkt, exakte Auswertung aller zulaessigen Paare mit Schranke >= 10:
  Ebenen Phi: 449, Ebenen D: 174, Paare gesamt 78126, Aufbau 0 s
  Paare mit Schranke >= 10: 75165, davon zulaessig und exakt ausgewertet: 16783, Zeit 16 s
  Verteilung des Gewinns g unter den ausgewerteten Paaren: g=0:692  g=1:863  g=2:349  g=3:1232  g=4:4584  g=5:2051  g=6:638  g=7:2576  g=8:3035  g=9:763
  bester Gewinn unter den ausgewerteten Paaren: 9; Paare mit g >= 10: 0
    Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  D=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  geloescht=[28, 29, 30, 31, 34, 35, 36, 37, 39]  Gruppen: -
    Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  D=<0,0,0,0,0,1,-1,0;0,0,0,0,0,0,0,1>  geloescht=[28, 29, 30, 31, 35, 36, 37, 39]  Gruppen: B[27, 32, 34]->2
    Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  D=<0,0,0,0,0,1,0,1;0,0,0,0,0,0,1,0>  geloescht=[28, 29, 30, 31, 34, 35, 36, 37]  Gruppen: B[26, 39, 40]->2
  Kontrolle mit Zusammenlegen: Phi=<0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1> D=<0,0,0,0,0,1,-1,0;0,0,0,0,0,0,0,1> Gruppen B[27, 32, 34]->2: gebautes Verfahren <3,2,6> mit 31 Produkten ueber Z, Brent 1296 Gleichungen, verletzt 0

=== Teil A Uebersicht: bester Gewinn g je Verfahren
  3x2x5-r25-hk71: m=5  k=1: g=4 (-1)  k=2 (voll): kein Paar mit g >= 10, bestes ausgewertetes g=9
  3x2x6-r30-hk71: m=6  k=1: g=4 (-1)  k=2 (voll): kein Paar mit g >= 10, bestes ausgewertetes g=9
  3x2x7-r35-hk71: m=7  k=1: g=4 (-1)  k=2 (reduziert): kein Paar mit g >= 10, bestes ausgewertetes g=9
  3x2x8-r40-hk71: m=8  k=1: g=4 (-1)  k=2 (reduziert): kein Paar mit g >= 10, bestes ausgewertetes g=9
  3x2x5-r25-s422e: m=5  k=1: g=4 (-1)  k=2 (voll): kein Paar mit g >= 10, bestes ausgewertetes g=9
  hk5+hk3: m=8  k=1: g=4 (-1)  k=2 (reduziert): kein Paar mit g >= 10, bestes ausgewertetes g=9

=== Teil B: Projektortest der gemeinsamen Ergaenzung ueber F_5
 Kern aus suche_delta1.py (sample_best, Seeds s*29+101, t=s=2), Ausgabe des Quellskripts:
m4_F5_alle_rkB2 (rk1B=0)             m=4 F_5     ell= 6 rk1B=0 n=7       | R0= 6 col=13 col_adm=13 row_adm=13 / req=13 (hqa=1, hpa=1)
    t=1: A=[[1, 1], [2, 3], [1, 3]] B=[[4, 3, 3, 1], [1, 3, 2, 1]] C=[[0, 0, 0], [3, 4, 2], [2, 2, 2], [0, 0, 0]] U=[[1], [0]] V=[[3, 0]]
    t=2: A=[[1, 2], [2, 4], [1, 4]] B=[[3, 4, 4, 2], [2, 1, 4, 2]] C=[[3, 4, 3], [1, 3, 4], [4, 4, 4], [3, 3, 4]] U=[[0], [1]] V=[[1, 0]]
    t=3: A=[[3, 1], [0, 3], [0, 0]] B=[[1, 2, 0, 0], [2, 0, 0, 0]] C=[[0, 1, 0], [3, 1, 3], [3, 3, 3], [0, 0, 0]] U=[[4], [0]] V=[[2, 0]]
    t=4: A=[[2, 2], [0, 0], [0, 3]] B=[[1, 0, 3, 0], [2, 0, 0, 0]] C=[[2, 1, 3], [4, 2, 1], [2, 2, 0], [2, 2, 1]] U=[[0], [4]] V=[[3, 0]]
    t=5: A=[[0, 0], [4, 1], [4, 3]] B=[[0, 4, 0, 1], [0, 0, 0, 2]] C=[[1, 3, 1], [2, 1, 4], [3, 3, 3], [2, 2, 2]] U=[[0], [2]] V=[[4, 0]]
    t=6: A=[[0, 2], [4, 3], [4, 0]] B=[[0, 0, 4, 4], [0, 0, 0, 3]] C=[[0, 0, 0], [4, 2, 1], [1, 2, 1], [1, 0, 0]] U=[[3], [0]] V=[[1, 0]]
  Kern m=4 F_5 alle-rkB2: m=4, Delta_A=1, ell=6, N=25; R0 L0 = I_12: True
  dim E = dim ker R0 = 13, dim F = dim ker L0^T = 13, Soll 13
  P = I - L0 R0: P^2 = P: True, Rang P = 13, R0 P = 0: True, P L0 = 0: True
  E_x fuer alle 31 Punkte x in P^2(F_5): dim E_x = 001:1 010:0 011:0 012:0 013:2 014:0 100:0 101:0 102:0 103:0 104:2 110:0 111:2 112:0 113:0 114:0 120:0 121:0 122:2 123:0 124:0 130:2 131:0 132:0 133:2 134:0 140:2 141:0 142:0 143:0 144:0
  Summe dim E_x = 15, Punkte mit E_x != 0: 8
  F_y fuer alle 6 Punkte y in P^1(F_5): dim F_y = 01:4 10:1 11:3 12:3 13:1 14:3
  dim Summe E_x = 13 (von 13), dim Summe F_y = 13 (von 13)
  H = Spann der vec(e f): 225 Erzeuger, dim H = 169 (Produkt der Summendimensionen 169), Zeit 0 s
  vec(P) in H: True
  Bedingung fuer Laenge 13: Spalten (Punkte der E_x, physischer Anteil != 0): 43, Zeilen (Punkte der F_y, physischer Anteil != 0): 251
  Filterrunde 1: Rang der annullierten Spalten je Zeile (abgeschnitten bei 12; -1 = Zeile annulliert alle Spalten): 6:26 7:63 8:105 9:27 10:29 12:1
  Filterrunde 1: Rang der annullierenden Zeilen je Spalte: 9:2 10:8 11:24 12:9
  Filterrunde 1: Zeilen 251 -> 1, Spalten 43 -> 9; Spann Spalten 5, Spann Zeilen 1 (Soll 13), Zeit 0 s
  Ergebnis: keine Ergaenzung durch 13 Rang-eins-Summanden ueber F_5 (ueberlebende Spalten spannen 5 < 13 oder Zeilen 1 < 13).
    ueberlebende Spalte 0000000000000000111114141
    ueberlebende Spalte 0000000001040000030200000
    ueberlebende Spalte 0000000001040104030203020
    ueberlebende Spalte 0000000001040203030201040
    ueberlebende Spalte 0000000001040401030202030
    ueberlebende Spalte 0011000000440000000000000
    ueberlebende Spalte 0011001100440044000000000
    ueberlebende Spalte 0011002200440033000000000
    ueberlebende Spalte 0011004400440011000000000
    ueberlebende Zeile  1001000023240000223000001

 Positivkontrolle: HK5 modulo 5 (Delta_A = 0, Kern = die fuenf Omega-Summanden)
  Kern HK5 mod 5: m=5, Delta_A=0, ell=5, N=30; R0 L0 = I_10: True
  dim E = dim ker R0 = 20, dim F = dim ker L0^T = 20, Soll 20
  P = I - L0 R0: P^2 = P: True, Rang P = 20, R0 P = 0: True, P L0 = 0: True
  E_x fuer alle 31 Punkte x in P^2(F_5): dim E_x = 001:2 010:2 011:4 012:2 013:2 014:2 100:2 101:2 102:2 103:2 104:2 110:4 111:4 112:2 113:2 114:2 120:2 121:2 122:2 123:2 124:2 130:2 131:2 132:2 133:2 134:2 140:2 141:2 142:2 143:2 144:2
  Summe dim E_x = 68, Punkte mit E_x != 0: 31
  F_y fuer alle 6 Punkte y in P^1(F_5): dim F_y = 01:7 10:7 11:5 12:5 13:5 14:6
  dim Summe E_x = 20 (von 20), dim Summe F_y = 20 (von 20)
  H = Spann der vec(e f): 2380 Erzeuger, dim H = 400 (Produkt der Summendimensionen 400), Zeit 1 s
  vec(P) in H: True
  Bedingung fuer Laenge 20: Spalten (Punkte der E_x, physischer Anteil != 0): 636, Zeilen (Punkte der F_y, physischer Anteil != 0): 45311
  Filterrunde 1: Rang der annullierten Spalten je Zeile (abgeschnitten bei 19; -1 = Zeile annulliert alle Spalten): 15:9 16:175 17:1336 18:5617 19:38174
  Filterrunde 1: Rang der annullierenden Zeilen je Spalte: 18:25 19:611
  Filterrunde 1: Zeilen 45311 -> 38174, Spalten 636 -> 611; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 144 s
  Filterrunde 2: Rang der annullierten Spalten je Zeile (abgeschnitten bei 19; -1 = Zeile annulliert alle Spalten): 19:38174
  Filterrunde 2: Rang der annullierenden Zeilen je Spalte: 19:611
  Filterrunde 2: Zeilen 38174 -> 38174, Spalten 611 -> 611; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 119 s
  Ergebnis: Filter stabil, Spann 20/20; die Bedingung schliesst nichts aus.
  bekannte Ergaenzung: Spalten ueberleben 20/20, Zeilen ueberleben 20/20
  bekannte Ergaenzung biorthogonal (d_i c_j = 0 fuer i != j, d_i c_i != 0): True
```

## Anhang 2: Rohausgabe von Modus U

**hergeleitet (Prosa)** — Aufruf aus der Wurzel des Repos: `python3 -I -B erkundung/claudecode-zusammenlegen-ergaenzung.py U`. Die Ausgabe ist unverändert.

```text
=== Modus U: u-Raenge und Eingabetraeger der B-Gruppen aus den besten Faellen
  3x2x5-r25-hk71 [3, 11, 12]: rk u_t = [1, 2, 1], rk{u} = 2, V_t = ['<0,1,0,0,0>', '<1,0,0,0,0;0,1,0,0,0>', '<1,1,0,0,0>'], Y-Linien in V des Omega-Summanden: True
  3x2x5-r25-hk71 [9, 23, 25]: rk u_t = [1, 1, 2], rk{u} = 2, V_t = ['<0,0,0,0,1>', '<1,0,0,0,-1>', '<1,0,0,0,0;0,0,0,0,1>'], Y-Linien in V des Omega-Summanden: True
  3x2x5-r25-hk71 [1, 24, 25]: rk u_t = [1, 1, 2], rk{u} = 2, V_t = ['<1,0,0,0,0>', '<1,0,0,0,-1>', '<1,0,0,0,0;0,0,0,0,1>'], Y-Linien in V des Omega-Summanden: True
  3x2x6-r30-hk71 [3, 7, 8]: rk u_t = [1, 2, 1], rk{u} = 2, V_t = ['<0,1,0,0,0,0>', '<1,0,0,0,0,0;0,1,0,0,0,0>', '<1,1,0,0,0,0>'], Y-Linien in V des Omega-Summanden: True
  3x2x6-r30-hk71 [5, 13, 15]: rk u_t = [1, 1, 2], rk{u} = 2, V_t = ['<0,0,1,0,0,0>', '<1,0,-1,0,0,0>', '<1,0,0,0,0,0;0,0,1,0,0,0>'], Y-Linien in V des Omega-Summanden: True
  3x2x7-r35-hk71 [4, 16, 17]: rk u_t = [1, 2, 1], rk{u} = 2, V_t = ['<0,1,0,0,0,0,0>', '<1,0,0,0,0,0,0;0,1,0,0,0,0,0>', '<1,1,0,0,0,0,0>'], Y-Linien in V des Omega-Summanden: True
  3x2x7-r35-hk71 [14, 34, 35]: rk u_t = [1, 2, 1], rk{u} = 2, V_t = ['<0,0,0,0,0,0,1>', '<1,0,0,0,0,0,0;0,0,0,0,0,0,1>', '<1,0,0,0,0,0,1>'], Y-Linien in V des Omega-Summanden: True
  3x2x7-r35-hk71 [10, 27, 28]: rk u_t = [1, 1, 2], rk{u} = 2, V_t = ['<0,0,0,0,1,0,0>', '<0,0,0,0,1,1,0>', '<0,0,0,0,1,0,0;0,0,0,0,0,1,0>'], Y-Linien in V des Omega-Summanden: True
  3x2x8-r40-hk71 [4, 17, 18]: rk u_t = [1, 2, 1], rk{u} = 2, V_t = ['<0,1,0,0,0,0,0,0>', '<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0>', '<1,1,0,0,0,0,0,0>'], Y-Linien in V des Omega-Summanden: True
  3x2x8-r40-hk71 [16, 38, 40]: rk u_t = [1, 1, 2], rk{u} = 2, V_t = ['<0,0,0,0,0,0,0,1>', '<1,0,0,0,0,0,0,-1>', '<1,0,0,0,0,0,0,0;0,0,0,0,0,0,0,1>'], Y-Linien in V des Omega-Summanden: True
  3x2x8-r40-hk71 [12, 32, 34]: rk u_t = [1, 1, 2], rk{u} = 2, V_t = ['<0,0,0,0,0,1,0,0>', '<0,0,0,0,0,1,-1,0>', '<0,0,0,0,0,1,0,0;0,0,0,0,0,0,1,0>'], Y-Linien in V des Omega-Summanden: True
  3x2x5-r25-s422e [14, 18, 22]: rk u_t = [2, 1, 1], rk{u} = 2, V_t = ['<1,0,0,0,0;0,1,1,1,1>', '<1,0,0,0,0>', '<0,1,1,1,1>'], Y-Linien in V des Omega-Summanden: True
```
