Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, Zweig π′ = 4: H3a, H3b und H4 bei ⟨3,2,14⟩ über F₂

Auftrag `auftrag-opus-14-3-h3.md`. Lesestand: `c2e2e47` (Merge von Pull Request #2058). Grundlage ist `opus-14-3-kappa.md` (im Folgenden „kappa“) mit dem Kopplungsmodell aus `opus-14-3-kappa/`. Davor kommen `opus-14-3-theta-zwei.md` und `opus-14-3-theta.md`.

Belegarten: *hergeleitet* heißt eigene Herleitung in diesem Text. *nachgerechnet* heißt mit einem Programm aus `opus-14-3-h3/` gerechnet oder mit einem Programm aus `opus-14-3-kappa/`, das `opus-14-3-h3/run.sh` unverändert aufruft. *übernommen* heißt aus der genannten Datei, hier nicht neu abgesichert. *vermutet* heißt nicht belegt.

## Ergebnis in Kürze

- **H3a:** Ein neues *Ergänzungslemma* (§2.1) ersetzt das Spannkriterium aus kappa §2.3. Es genügt nicht mehr, dass die Produkte in W das Urbild aufspannen. Fehlende Richtungen von τ(L ⊗ K_f) lassen sich für je zwei Produkte ergänzen. Damit ist **κ_out ≤ 9 in beiden Aufteilungen (9, 14) und (8, 15) ausgeschlossen**. Davon ausgenommen ist ein Unterfall von (8, 15), in dem ein Ω mit Ebene L sein Π-Bild außerhalb des inneren reinen Teils und des Paketanteils hat (ε = 1, §2.3). **Offen** bleiben κ_out ≥ 10 und dieser Unterfall.
- **H3b:** Die Zeile „voll c / billig d“ ist bis auf eine Vertauschung der Farben genau das Kopplungsmodell von H2 (a). Mit dessen 14 Klassen ist sie **ausgeschlossen** (§3.2). Die beiden Zeilen „billig / billig“ (neu bei 14) bleiben **offen**: Unter ihren Schranken kommt (8, 8, 8) vor, und dort ist das Kopplungsmodell erfüllbar (§3.3). Das ist dieselbe Hängestelle wie bei H2 (b).
- **H4** (θ = 2) bleibt **offen**. Der Satz „die Paketgerade muss verlassen werden“ (`chatgpt-13-3-pi-vier.md` §2) trägt bei 14 im Fall h = 5 nicht mehr: Gebraucht wird eine zusätzliche Ausgabedimension, und die aktiven Produkte liefern höchstens eine. Bei 13 waren es zwei. Der Fall h = 4 ist die Zählung von H3a, mit demselben Rest. Bei 14 kommt h = 6 hinzu. Das Register des Zweigs bei 13 habe ich nicht übertragen (§4).
- **H2 (b)** mit {7, 8, 9} und {7, 7, 10}: nicht entschieden. Ich habe nur abgeschätzt, wie groß eine Klassenaufzählung der engsten Farbe wäre (§5).

## Tafel

| Punkt | Fall | Ergebnis | Belegart | Stelle |
|---|---|---|---|---|
| H3a | Werkzeug | **Ergänzungslemma:** Für jede unabhängige Menge S von Produkten in W = L² ⊗ K′² mit dim K′ = n gilt R(⟨2,2,n⟩) ≤ 4n − \|S\| + 2 dim Π(span S) | hergeleitet, nachgerechnet (`h3a.py`, Blöcke 1, 2) | 2.1 |
| H3a | (9, 14), κ_out = 9 | **ausgeschlossen**: 34 < 35 | hergeleitet, nachgerechnet (`h3a.py`, Block 4) | 2.2 |
| H3a | (8, 15), Σ dim X_c = 15, κ_out ∈ {8, 9} | **ausgeschlossen**: 33 bzw. 34 < 35 | hergeleitet, nachgerechnet | 2.2 |
| H3a | (8, 15), Σ dim X_c = 14, ε = 0, κ_out ∈ {8, 9} | **ausgeschlossen**: 33 bzw. 34 < 35 | hergeleitet, nachgerechnet | 2.2 |
| H3a | (8, 15), Σ dim X_c = 14, ε = 1 | **offen**, wenn κ_out + q ≥ 10. Dabei ist q die kleinste Zahl von Ω mit Ebene L, deren Wegnahme ε auf 0 senkt. Bei κ_out + q ≤ 9 ausgeschlossen | hergeleitet | 2.3 |
| H3a | alle Aufteilungen, κ_out ≥ 10 | **offen**; Wert 25 + κ_out + 2ε ≥ 35. Gebraucht wird höchstens eine Relation unter den X_t ⊗ α_t | hergeleitet, nachgerechnet | 2.4 |
| H3b | voll c / billig d, β = (10, 7, 6) | **ausgeschlossen**: Schranken (u_c) ≤ (11, 7, 8), volle Farbe ū ≤ 5. Bis auf Farbtausch ist das H2 (a), alle 14 Klassen unerfüllbar | hergeleitet, nachgerechnet (`run.sh`, Blöcke 2, 3) | 3.2 |
| H3b | billig c / billig d (anderes k), β ∈ {(10,7,6), (9,8,6), (9,7,7)} | **offen**; Schranken (9,7,8), (8,8,8), (8,7,9); (8,8,8) erfüllbar | hergeleitet, nachgerechnet (`run.sh`, Block 4) | 3.3 |
| H3b | billig zweimal in c (k ≠ k′), β ∈ {(9,6,8), (9,7,7), (10,6,7), (11,6,6)} | **offen**; Schranken (6,8,10), (6,9,9), (7,8,9), (8,8,8); (8,8,8) erfüllbar | hergeleitet, nachgerechnet | 3.3 |
| H4 | alle aktiven Ω in L, h = 4 | offen; gleiche Zählung und gleicher Rest wie H3a | hergeleitet | 4.1 |
| H4 | alle aktiven Ω in L, h = 5 | **offen**; Bedarf 3h − dim U ≥ 1, aktiver Beitrag ≤ 1, kein Widerspruch | hergeleitet | 4.1 |
| H4 | alle aktiven Ω in L, h = 6 | offen; bei 14 nicht von vornherein ausgeschlossen. **Vermutet:** fällt mit demselben Argument (Bedarf 4) | hergeleitet bis auf die Vermutung | 4.1 |
| H4 | ein aktives Ω verlässt L | **offen**, nicht übertragen; bei 13 brauchte der Zweig das Register und eine Klassenanalyse | – | 4.2 |
| H2 (b) | {7, 8, 9}, {7, 7, 10} | **offen**, nicht entschieden; Aufwandsabschätzung für die Klassenaufzählung | nachgerechnet (Zählung) | 5 |

„Ausgeschlossen“ heißt: Unter den Eingängen in §1 gibt es in diesem Fall kein Verfahren. Ungeprüft.

## 1. Eingänge

- **E0 (IH_14)** (übernommen, kappa E0): R₂(j) ≥ 5j für 3 ≤ j < 14, R(⟨3,2,1⟩) = 6, R(⟨3,2,2⟩) = 11. R₂(14) ist kein Eingang.
- **E1 Gerüst** (übernommen, kappa E1, `opus-14-3-theta.md` §§1–2): r = 69, A = F₂³, X = F₂¹⁴, Π(p, q) ⊗ (x, y) = (p ⊗ x, q ⊗ y, (p + q) ⊗ (x + y)), R = Π⁻¹(V), dim V = 27, β = 27 − π′ = 23 bei π′ = 4. ℰ: X → A ⊗ M ist binär und surjektiv vom Rang 12 (θ = 1), K = ker ℰ ist eine Ebene. Jedes Ω hat dasselbe α_ω in allen drei Farben.
- **E2 Kopplungsmodell** (übernommen, kappa §4.1 Punkte 1–6 und §5.1): Zulässigkeit, Normalenspann von A* ⊗ M, u_c = Σ_P dim M_{P,c} − s_c, s_c = 0 bei u_c ≤ 10, volle Farbe modulo α*. Dazu die Programme `kopplung.py`, `farbe2.py`, `pruefe_modell.py` und die Klassenliste `farbe2-klassen.txt`.
- **E3 Paketgerade** (übernommen, `chatgpt-13-3-pi-vier.md` §§1–2, mit den Zahlen bei 14 aus kappa §2): τ(e) sind die beiden gleichen Kreuzblöcke. Die Pakete erzeugen V/B mit Bildrang 4. Die inneren reinen Rechten liegen in K_f. In kappa §2.1–2.2 stehen κ_out ≥ 8, (i, o) ∈ {(9, 14), (8, 15)} und die Inklusion B_c ∩ L ⊗ X ⊆ L ⊗ K_f, also dim V ∩ (L ⊗ K_f)³ = 27 − Σ_c dim X_c. Eine Menge von Produkten in W = L² ⊗ K_f², deren Spann τ(L ⊗ K_f) enthält, gibt ein Verfahren für ⟨2,2,dim K_f⟩ dieser Länge. Nach demselben Grundsatz schließt kappa §2.3 aus „33 Produkte spannen“ auf „⟨2,2,10⟩ ≤ 33“.
- **E4 Paarbasis** (übernommen, kappa E9 = Fable (K2), (K4)): Die 69 Produkte bilden eine Basis von R.
- **E5 Hopcroft–Kerr** (übernommen, Literatur, wie in kappa E7): R(⟨2,2,n⟩) ≥ ⌈7n/2⌉ über F₂, also ⟨2,2,10⟩ ≥ 35 und ⟨2,2,9⟩ ≥ 32.
- **E6 Hüllen bei π′ = 4** (übernommen, `opus-14-3-theta-zwei.md` §2, Tafel Zeile π′ = 4): δ = (dim D_c/B_c)_c = (1, 2, 2). Die Farbe mit δ = 1 ist nach `chatgpt-13-3-pi-vier.md` §1 die Farbe mit L_c = ⟨e₁ + e₂⟩, also die Farbe der bekannten Kollision. Ich nenne sie c₀.
- **E7 Falltabelle bei 14** (übernommen, `opus-14-3-theta.md` §5 unter H3a): Untergrenzen 10 + 7 + 6 (voll c / billig d), 9 + 7 + 6 (billig / billig in d, anderes k), 9 + 6 + 6 (billig / billig in c, anderes k). Eine billige Kollision in Farbe c gibt nach kappa E3 einen zweidimensionalen Raum A′ ⊗ k_c in D_c ∩ A ⊗ K.

## 2. H3a: π′ = 4, (0,1,1), θ = 1, alle aktiven Ω in L

Bezeichnungen wie in kappa §2: L = ker f ist die Paketebene, K_f = ker(fℰ) mit dim K_f = 10, W = L² ⊗ K_f². Dazu i, o, X_c, κ_out und I = ⊕ I_c, der innere reine Teil.

### 2.1 Das Ergänzungslemma

**Hergeleitet, nachgerechnet (`h3a.py`, Blöcke 1 und 2).** Sei L ⊆ A eine Ebene, K′ ⊆ X ein Teilraum mit dim K′ = n und W′ = L² ⊗ K′². Sei S eine linear unabhängige Menge von Produkten (p, q) ⊗ (x, y) mit p, q ∈ L und x, y ∈ K′, und sei j = dim Π(span S). Dann enthält der Spann von |S| + 2d Produkten in W′ den Raum τ(L ⊗ K′), mit d = 2n − (|S| − j). Nach E3 folgt

  **R(⟨2,2,n⟩) ≤ |S| + 2d = 4n − |S| + 2j.**

Beweis.
1. *ker Π ∩ W′ = τ(L ⊗ K′).* Π bildet W′ (Dimension 8n) auf (L ⊗ K′)³ (Dimension 6n) ab, und zwar surjektiv. Es gilt (p, 0) ⊗ (x, 0) ↦ (p ⊗ x, 0, p ⊗ x), (0, q) ⊗ (0, y) ↦ (0, q ⊗ y, q ⊗ y) und (p, 0) ⊗ (0, y) ↦ (0, 0, p ⊗ y). Also hat der Kern die Dimension 2n. τ(L ⊗ K′) liegt im Kern und hat die Dimension 2n.
2. *span S ∩ ker Π = τ(E_S)* mit E_S ⊆ L ⊗ K′ und dim E_S = |S| − j (Rangformel für Π auf span S).
3. *Ergänzung.* L ⊗ K′ hat eine Basis aus Tensoren a ⊗ b. Ergänze eine Basis von E_S aus ihr durch d = 2n − (|S| − j) solche Tensoren e_k = a_k ⊗ b_k.
4. *Preis zwei.* τ(a ⊗ b) = (a, 0) ⊗ (0, b) + (0, a) ⊗ (b, 0), und beide Summanden sind Produkte in W′.
5. Also enthält der Spann von S und den 2d Summanden τ(E_S) + τ(⟨e_k⟩) = τ(L ⊗ K′). ∎

Spezialfall: Spannt S das Urbild R ∩ W′, so ist d = 0 und |S| = dim(R ∩ W′). Das ist das Kriterium aus kappa §2.3. Neu ist, dass jede fehlende Richtung nur zwei Produkte kostet und keinen Widerspruch zur Spannbedingung braucht.

`h3a.py` Block 1 prüft Π(τ) = 0 und die Zerlegung in Punkt 4. Bei n = 3 prüft er erschöpfend, dass kein Rang-eins-Tensor in τ(E) liegt (3969 getestet). An Zufallsfällen bei n = 3 und 10 prüft er W′ ∩ τ(E) = τ(L ⊗ K′). Block 2 baut für 60 zufällige unabhängige S (Paarglieder, Ω-artige und Y-artige Produkte; L = ⟨e₁, e₂⟩, n = 10) die Ergänzung aus Punkt 3 und prüft zweierlei: Der Spann enthält τ(L ⊗ K′), und die Zahl ist 40 − |S| + 2j.

### 2.2 Anwendung

**Hergeleitet aus E1, E3, E4.** Sei S die Menge der Produkte der Basis, die in W liegen und hier gezählt werden. Das sind die 2i inneren Paarglieder, die sechs Paket-Y und die 17 − κ_out Ω mit Ebene L (kappa §2.1, Punkt 1). Ihre Rechten liegen in K_f (kappa §2.2, „Rechte innen“, E3). Nach E4 sind sie unabhängig, also |S| = 2i + 23 − κ_out.

Π(span S) liegt in V ∩ (L ⊗ K_f)³. Diese Dimension ist 27 − Σ_c dim X_c (E3). Die Paarglieder liefern I (Dimension i). Die sechs Y liefern den Paketanteil (Dimension 4, schneidet B trivial, E3). Also ist j = i + 4 + ε mit

  0 ≤ ε ≤ (27 − Σ_c dim X_c) − (i + 4) = o − Σ_c dim X_c.

Mit n = 10 gibt das Lemma

  R(⟨2,2,10⟩) ≤ 40 − (2i + 23 − κ_out) + 2(i + 4 + ε) = **25 + κ_out + 2ε**.

Der Wert hängt nicht von i ab. Gegen E5 (≥ 35) ergibt sich ein Widerspruch genau bei κ_out + 2ε ≤ 9.

| (i, o) | Σ dim X_c | ε | Wert | Ergebnis |
|---|---:|---|---|---|
| (9, 14) | 14 (erzwungen) | 0 | 25 + κ_out | κ_out ∈ {8, 9} ausgeschlossen, κ_out ≥ 10 offen |
| (8, 15) | 15 | 0 | 25 + κ_out | κ_out ∈ {8, 9} ausgeschlossen, κ_out ≥ 10 offen |
| (8, 15) | 14 | 0 | 25 + κ_out | κ_out ∈ {8, 9} ausgeschlossen, κ_out ≥ 10 offen |
| (8, 15) | 14 | 1 | 27 + κ_out | kein Widerspruch; §2.3 |

Kontrolle bei m = 13 (dim K_f = 9, ⟨2,2,9⟩ ≥ 32, nur (8, 13)): Der Wert ist 22 + κ_out. Ausgeschlossen ist dort also κ_out ≤ 9. Die Kette bei 13 hätte mit dem Lemma statt κ₀ ≤ 8 schon κ₀ ≤ 9 genügt. Bei κ_out = 8 und (9, 14) bei 14 gibt das Lemma 33, wie kappa.

**Nachgerechnet (`h3a.py`, Block 4).** Die Zählung läuft über alle (i, o), Σ dim X_c, ε und κ_out = 8, …, 14, bei m = 13 und 14. Zwei Gegenproben ändern die Ausgabe, wie verlangt: `--kosten-eins` rechnet eine Ergänzung (falsch) mit einem Produkt, `--nur-spannen` nimmt nur das alte Spannkriterium. Mit dem alten Kriterium bleibt allein (9, 14), κ_out = 8.

### 2.3 Der Unterfall ε = 1

**Hergeleitet.** ε = 1 geht nur bei (8, 15) mit Σ dim X_c = 14. Dann hat V ∩ (L ⊗ K_f)³ eine Dimension mehr als I und der Paketanteil zusammen. Wegen Π(Paarglieder) = I und Π(Y) = Paketanteil muss ein Ω mit Ebene L ein Π-Bild außerhalb von I + Π(span Y) haben. Sei q die kleinste Zahl solcher Ω, nach deren Wegnahme alle übrigen Π-Bilder in I + Π(span Y) liegen. Das Lemma mit S′ = S ohne diese q gibt

  40 − (|S| − q) + 2(i + 4) = 25 + κ_out + q.

Ein Widerspruch steht also bei κ_out + q ≤ 9. **Offen** bleibt ε = 1 mit κ_out + q ≥ 10, also q ≥ 1 bei κ_out = 9 und q ≥ 2 bei κ_out = 8.

### 2.4 Der Rest κ_out ≥ 10

**Hergeleitet.** Nach kappa §2.4 hat das System der κ_out Klassen X_t ⊗ α_t ∈ L ⊗ M genau κ_out − 8 unabhängige Relationen. Das Lemma braucht κ_out ≤ 9, also **höchstens eine** solche Relation. Gebraucht wird dazu nur κ_out, nicht κ₀; κ_in ist gleichgültig. Nach (K5) gilt κ_out ≤ 14.

**Die genaue Hängestelle H3a nach diesem Bericht:** (α) κ_out ≥ 10 in jeder Aufteilung, das heißt mindestens zwei Relationen unter den X_t ⊗ α_t der äußeren inaktiven Ω. (β) Der Unterfall ε = 1 aus §2.3.

### 2.5 Ansätze ohne Fortschritt am Rest (Abbruchregel)

1. *Das Lemma an anderen Ebenen.* Ich habe es an Ebenen L′ ≠ L angesetzt und an Teilräumen X′ ⊆ K_f, die die Paketrechten enthalten. Das gibt nur Schranken für die Zahl der Ω mit Ebene L′ (in der Größenordnung ≤ 6 bzw. ≤ 5) und keine für κ_out. Die Herleitung stammt aus dem ersten Kontextabschnitt und ist hier nicht wiederholt. Keine Aussage dieses Berichts ruht darauf.
2. *Budgetungleichungen bei π′ = 4.* Mit denselben einfachen Ungleichungen wie kappa §3 (aus der straffen Kette bei 13) bleiben bei m = 14 Restfälle für jedes κ₀ = 8, …, 14. Bei m = 13 bleiben sie ebenso bis κ₀ = 13. Der Rest κ_out ≥ 10 braucht also die Maschinerie, aus der bei 13 κ₀ ≤ 8 kam (`chatgpt-13-3-pi-drei.md` §§5–6). Das ist ein Teil von H7. Die Nebenrechnung liegt nicht im Ordner, und keine Aussage ruht auf ihr.
3. *Ergänzungen zum Preis eins.* Eine Ergänzung τ(a ⊗ b) kostet nur ein Produkt, wenn einer ihrer Summanden schon in span S liegt. Einen allgemeinen Grund dafür habe ich nicht gefunden. Was der Preis eins brächte, zeigt die Gegenprobe `--kosten-eins`.

## 3. H3b: π′ = 4, (0,1,1), θ = 1, die Falltabelle

### 3.1 Schranken für die Kopplung

**Hergeleitet aus E1, E2, E6, E7.** Es gilt dim D_c = β_c + δ_c mit δ = (1, 2, 2) und c₀ als Kollisionsfarbe. Der Kern von id ⊗ ℰ auf D_c ist D_c ∩ A ⊗ K. Also gilt u_c = dim U_c ≤ β_c + δ_c − dim(D_c ∩ A ⊗ K). Eine billige Kollision in Farbe c zieht 2 ab (E7). Zwei billige Kollisionen in derselben Farbe mit verschiedenen Kernvektoren k ≠ k′ ziehen 4 ab, denn A′ ⊗ k und A″ ⊗ k′ schneiden sich trivial. Eine volle Farbe hat u_c ≥ 11 (E2: 6 + ⌈9/2⌉).

| Zeile | β | (u_c) ≤ | Σ |
|---|---|---|---:|
| voll c₀ / billig d | (10, 7, 6) | (11, 7, 8), volle Farbe ū ≤ 5 | 26 |
| billig c₀ / billig d | (10, 7, 6) | (9, 7, 8) | 24 |
| billig c₀ / billig d | (9, 8, 6) | (8, 8, 8) | 24 |
| billig c₀ / billig d | (9, 7, 7) | (8, 7, 9) | 24 |
| billig zweimal in c₀ | (9, 6, 8) | (6, 8, 10) | 24 |
| billig zweimal in c₀ | (9, 7, 7) | (6, 9, 9) | 24 |
| billig zweimal in c₀ | (10, 6, 7) | (7, 8, 9) | 24 |
| billig zweimal in c₀ | (11, 6, 6) | (8, 8, 8) | 24 |

Die β-Listen sind die Aufteilungen von Σβ = 23 über den Untergrenzen aus E7. In der zweiten Gruppe sind die Farben 1 und 2 dabei symmetrisch. Die Tafel gibt `h3a.py` Block 4 aus.

### 3.2 Zeile „voll c₀ / billig d“: ausgeschlossen

**Hergeleitet aus E2.** Die Schranken sind u_{c₀} = 11 (volle Farbe, ū ≤ 5), u_d ≤ 7 und u_{c₂} ≤ 8 für die dritte Farbe. Das Kopplungsmodell (kappa §4.1, Punkte 1–6) benutzt außer den Schranken nur dreierlei: das gemeinsame α_ω, den Normalenspann und die volle Farbe modulo α*. Unter Vertauschung der Farben ist es symmetrisch: Ein Tripel (p, q, p + q) geht in ein Tripel derselben Form mit derselben Normale über (kappa §4.1). Mit der Zuordnung c₂ ↦ 0, d ↦ 1 und c₀ ↦ 2 ist die Zeile also genau das Modell von H2 (a) mit den Schranken (8, 7, 5).

**Nachgerechnet (`run.sh`, Blöcke 2 und 3; `../opus-14-3-kappa/kopplung.py` unverändert, Löser CaDiCaL 1.5.3).** Der Kodierungstest `kopplung.py fest 1` gibt 40 Fälle mit 0 Abweichungen, gleich der Referenz von kappa. Alle 14 Farbe-2-Klassen mit den Schranken (8, 7, 5) sind **unerfüllbar**. Die Ausgabe ist zeichengleich mit `opus-14-3-kappa/zeile-a-referenz.txt`. Ich habe die Rechnung in diesem Auftrag neu laufen lassen, einmal in der Erkundung und einmal in `run.sh`.

Damit ist die Hängestelle H3b aus `opus-14-3-theta-zwei.md` §5.3 („eine Einheit in der billigen Farbe d der Zeile voll c / billig d“) unter den Eingängen geschlossen. Die Normalenkopplung, die dort als Kandidat stand, trägt.

### 3.3 Zeilen „billig / billig“: offen

**Nachgerechnet (`run.sh`, Block 4).** `kopplung.py ohne 8 8 8 --fix` ist erfüllbar. `pruefe_modell.py` (Standardbibliothek) bestätigt das Modell: Σ dim = (8, 8, 8), Schnitte null, Normalenrang 12 in jeder Farbe und insgesamt, 21 zulässige Tripel, Lemma S an den 990 nachgerechneten ℰ-Urbildern ohne Verletzung. Die Gegenprobe gilt: Ein Modell mit verfälschter Schranke (7, 8, 8) lehnt `pruefe_modell.py` ab.

Die Schranken (8, 8, 8) kommen in beiden Gruppen vor (β = (9, 8, 6) bzw. (11, 6, 6)). Die Kopplung allein schließt die Zeilen also nicht aus. Die übrigen Schranken der Tafel habe ich nicht gerechnet. An der Hängestelle ändern sie nichts.

**Die genaue Hängestelle H3b nach diesem Bericht:** die Zeilen „billig / billig“, mindestens bei β = (9, 8, 6) mit billigem c₀ und billigem d sowie bei β = (11, 6, 6) mit zwei billigen Kollisionen in c₀. Ein Widerspruch braucht dort wie bei H2 (b) Information, die nicht über ℰ läuft (kappa §5.2).

## 4. H4: π′ = 4, (0,1,1), θ = 2

### 4.1 Fall „alle aktiven Ω in L“

**Hergeleitet, Übertragung von `chatgpt-13-3-pi-vier.md` §2 auf m = 14.** Wie bei 13 liefern die inaktiven Ω außerhalb von L die acht Normalendimensionen außerhalb von Λ²L ⊗ M. Ihre acht inneren Endpunktsrechten liegen in K_f und sind unabhängig: Aus Σ ρ_t = 0 folgte Σ X_t ⊗ α_t = 0. Also gilt dim K_f ≥ 8. Wie bei 13 gilt h ≥ 4. Bei 14 folgt aus dim K_f ≥ 8 aber nur **h ≤ 6**, bei 13 war es h ≤ 5.

- *h = 4.* Wie bei 13 ist ℰ in einer binären Basis von M_f binär, denn die äußeren puren Rechten spannen X und enthalten eine Basis. Es folgt σ_i = 0, und alle aktiven Rechten liegen in K_f mit dim K_f = 10. Das ist die Lage von H3a mit denselben Zahlen. Das Ergänzungslemma schließt κ_out ≤ 9 aus (außer ε = 1). Der Rest ist der von H3a (§2.4).
- *h = 5.* Das Argument von §2 der Vorlage braucht, dass Paare und aktive Produkte zusammen A ⊗ M_f erzeugen (Dimension 3h = 15). Paare liefern U mit dim U ≤ dim X. Bei 13 fehlten also mindestens 15 − 13 = 2 Dimensionen, bei 14 nur **15 − 14 = 1**. Die aktiven Produkte liefern modulo U höchstens eine Dimension: feste Rechte (a₀, a₁), der Raum L ⊗ ⟨a₀, a₁⟩ hat modulo U höchstens die Dimension 1. Das ist bei 14 **kein Widerspruch**. Für γ_i = 0 bei allen i bleibt der Schluss gültig, denn dann ist der aktive Beitrag 0 < 1.
- *h = 6.* Gebraucht werden 18 − 14 = 4 Dimensionen. Sind alle γ_i null, ist der aktive Beitrag 0, und der Fall fällt. Sonst ist der F-Kern von M_f ⊗ F → M zweidimensional. Dann gilt der Schritt „alle nichtnullen γ_i liefern dieselbe Ebene“ der Vorlage nicht mehr wörtlich. **Vermutet:** Jede der höchstens zwei Ebenen trägt modulo U höchstens eine Dimension, zusammen höchstens 2 < 4, und h = 6 fällt. Nicht hergeleitet.

**Die genaue Stelle:** Im Fall h = 5 fehlt bei 14 eine Einheit. Der Bedarf sinkt von 2 auf 1, weil X eine Dimension mehr hat. Der aktive Beitrag bleibt ≤ 1.

### 4.2 Fall „ein aktives Ω verlässt L“

**Nicht übertragen.** Bei 13 steht dieser Fall in `chatgpt-13-3-pi-vier.md` §§4–5 (straffe Rechtsschnitte, Defektverlust) und in `chatgpt-13-3-pi-vier-theta-zwei.md` (gemeinsamer Keilraum, Register der 73 numerischen Zeilen). Er reicht weiter in `chatgpt-13-3-pi-vier-rest.md` (71 Zeilen) und `fable-13-3-rest.md` mit der Klassenanalyse der Folgeberichte. Diese Maschinerie ist registerbasiert. Ihre Zahlen kommen aus m = 13: Breitensignaturen, f₁ = 1, Rechtskern K₀ eine Gerade bei θ = 1, Rangpreise mit ⌈(12 − h)/2⌉ und Restbreiten. Bei 14 müsste das Register neu erzeugt werden. Das habe ich nicht getan. **Offen.**

## 5. H2 (b): {7, 8, 9} und {7, 7, 10}

**Nachgerechnet (kurze Zählung, nicht im Ordner).** kappa §6 schlägt vor, wie bei Zeile (a) die engste Farbe vorab nach Klassen aufzuzählen. Hier ist das eine Farbe mit Σ_P dim M_P ≤ 7 in M = F₂⁴. Notwendig ist Σ_P P^⊥ ⊗ M_P = A* ⊗ M (kappa §4.1, Punkt 4). Gleichwertig gibt es kein T ≠ 0 in Hom(M, A) mit T(M_P) ⊆ ⟨P⟩ für alle P. Rohzahl der Tupel: 2 377 610 880 mit Σ dim = 7 und 333 934 195 mit Σ dim = 6, als Koeffizienten von (1 + 15x + 35x² + 15x³ + x⁴)⁷. Die Gruppe GL₃ × GL₄ hat 168 · 20 160 = 3 386 880 Elemente. Zu erwarten sind also mindestens einige Hundert Klassen, jede mit einem eigenen SAT-Lauf. Die Aufzählung bräuchte eine kanonische Erweiterung statt roher Aufzählung in Python. Das habe ich nicht mehr begonnen. **Offen, nicht entschieden.**

## 6. Gescheiterte Ansätze

- H3a, Rest κ_out ≥ 10: drei Ansätze ohne Fortschritt in §2.5, danach Abbruch nach der Regel des Auftrags.
- H4, h = 5: Die Übertragung von §2 der Vorlage scheitert an der Zahl, wie in §4.1 beschrieben. Einen Ersatz für die fehlende Einheit habe ich nicht gesucht, weil auch der Fall „Ω verlässt L“ nicht übertragen ist.
- H2 (b): nur die Aufwandsabschätzung in §5.

Da der Auftrag genau eine Datei verlangt, stehen die gescheiterten Ansätze hier und nicht unter `versuche/`.

## 7. Reproduktion

`opus-14-3-h3/run.sh` (POSIX-sh; geprüft mit `dash`, mit `PYTHONSAFEPATH=1` und aus einem fremden Arbeitsverzeichnis; Rückgabecode 0, Laufzeit etwa zwei Minuten mit vier parallelen Läufen):

1. `h3a.py` (Standardbibliothek, unter zwei Sekunden): Blöcke 1–4 wie in §§2–3, Ausgabe gleich `h3a-referenz.txt`. Gegenproben: `--kosten-eins` und `--nur-spannen` müssen die Ausgabe von Block 4 ändern. Block 3 ergänzt das: An 40 zufälligen ausgerichteten Modellen (dim X = 14, dim M = 4) gelten die Identität (id ⊗ fℰ) = ℰ(f ⊗ id) auf B^E und B^E ∩ L ⊗ X ⊆ L ⊗ K_f. Ein absichtlich nicht ausgerichteter Pfad wird erkannt.
2. Kodierungstest `../opus-14-3-kappa/kopplung.py fest 1` gegen `../opus-14-3-kappa/fest-referenz.txt`.
3. H3b, Zeile „voll / billig“: 14 Klassen mit (8, 7, 5), alle unerfüllbar, gleich `../opus-14-3-kappa/zeile-a-referenz.txt`.
4. Kontrolle (8, 8, 8): erfüllbar. Das Modell prüft `../opus-14-3-kappa/pruefe_modell.py`. Gegenprobe mit verfälschter Schranke.

Die Programme aus `opus-14-3-kappa/` ruft das Skript unverändert über ihren Pfad auf. Es schreibt nichts in jenen Ordner (`PYTHONDONTWRITEBYTECODE=1`). Fehlt `pysat`, legt `run.sh` eine eigene venv unter `$TMPDIR` an (Vorgabe `/tmp`), installiert `python-sat==1.9.dev27` und ruft deren `bin/python` auf. So ist es auch beim Testlauf geschehen.

## 8. Gelesen, Offenlegung, Verbrauch

**Gelesen:** `CLAUDE.md`, der Auftrag, `opus-14-3-kappa.md` mit `opus-14-3-kappa/` (`run.sh`, `kopplung.py`, `farbe2.py`, `zaehlung.py`, `pruefe_modell.py`, Referenzen), `opus-14-3-theta-zwei.md`, `opus-14-3-theta.md`, `versuche/README.md`, `versuche/V-O133-gleichheitsfaelle-sat.md`, `versuche/V-M17-kopplungszaehlung.md`, `versuche/V-F133-rest.md`, `versuche/V-O133-klassen-eins-zwei-vollsuche.md`. Unter `erkundung/moonshots/3213-fanokern/`: `chatgpt-13-3-pi-vier.md`, `chatgpt-13-3-pi-vier-theta-zwei.md`, der Kopf von `chatgpt-13-3-pi-vier-rest.md` und von `fable-13-3-rest.md`, `fable-beweisarchitektur-m13.md` Zeilen 100–175, `chatgpt-13-3-pi-drei.md` Zeilen 100–140. Dazu `erkundung/stand.yml` Zeilen 198–214, nur zur Einordnung des Zweigs bei 13.

**Offenlegung:** Die Arbeit lief über zwei Kontextabschnitte. Das Ergänzungslemma, die Zählung in §2.2, den Unterfall in §2.3, die Schranken in §3.1, die Rückführung in §3.2 und die Zahlen in §4.1 habe ich im letzten Abschnitt neu hergeleitet. Die Rechnungen sind in diesem Abschnitt neu gelaufen. Der Ansatz 1 in §2.5 stammt aus dem ersten Abschnitt und ist als solcher gekennzeichnet. Aus dem Projektgedächtnis war mir nichts eingeblendet. Prüfurteile habe ich keine übernommen.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke, jeder unter 30 Minuten:
- `h3a.py`, mehrfach, je unter zwei Sekunden;
- die 14 Klassen von H2 (a) in der Erkundung, etwa 4 Minuten mit zwei parallelen Läufen;
- der Kodierungstest und die Kontrolle (8, 8, 8), je unter zehn Sekunden;
- `run.sh` vollständig mit frischer venv, etwa zwei Minuten;
- eine Budget-Nebenrechnung (§2.5, Ansatz 2) und die Zählung in §5, je unter einer Sekunde.
