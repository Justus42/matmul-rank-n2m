Außerhalb der Stufen, ungeprüft, kein Status.

# opus-14-3-h6-theta-zwei: H6 bei θ ≥ 2 im Profil 14.3

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-theta-zwei.md` (auf dem Zweig `begleitchat-auftrag-h6-theta-zwei`, nicht auf `main`). Rechnungen: Ordner `opus-14-3-h6-theta-zwei/` neben dieser Datei. Gescheiterte Ansätze: `versuche/V-OH6TZ-h6-theta-zwei.md`.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet.

Abkürzungen der Quellen:
- H6 = `chatgpt-14-3-h6.md` (Dot; gegengelesen nur für θ = 1),
- TZB = `chatgpt-14-3-theta-zwei-binaer.md` (Dot; Satz L, K-Schnitt, B′; nicht gegengelesen),
- GL6 = `opus-gegenlesung-dot-h6-theta-eins.md`,
- S16 = `chatgpt-14-3-h6-sechzehn.md` (Sätze F–H),
- FTZ = `erkundung/moonshots/claude/fable-theta-zwei.md` (Satz M),
- OTZL = `erkundung/moonshots/claude/opus-theta-zwei-laenge.md` (Satz P, Labelisomorphismus),
- KD = `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` (Satz D, Griesmer-Tafel).

---

## 0. Ergebnis in Kürze

H6 bei θ ≥ 2 ist **nicht entschieden**. Ausgeschlossen ist genau ein Teil: der binäre Labeltyp δ = (0,2,2) des Tupels (2,1,1) bei θ = 2. Alles andere bleibt als Restregister mit genauer Stelle.

| Tupel | θ | Labeltyp δ (bis auf Farben) | Y-Lage | binär: Zeilen | binär: überlebend | binär | nichtbinär |
|---|---:|---|---|---:|---:|---|---|
| (0,1,1) | 2 | (0,2,2) | gleiche Nullfarbe | 5 274 | 27 | Restregister §4.2 | Restregister §5 |
| (0,1,1) | 2 | (1,1,2) | verschiedene Nullfarben | 8 952 | 36 | Restregister §4.2 | Restregister §5 |
| (1,1,1) | 2 | (0,2,2) | eine Y | 2 142 | 27 | Restregister §4.2 | Restregister §5 |
| (1,1,1) | 2 | (1,1,2) | eine Y | 6 552 | 24 | Restregister §4.2 | Restregister §5 |
| (1,1,1) | 3 | (1,2,2) | eine Y | 7 257 | 54 | Restregister §4.2 | Restregister §5 |
| (2,1,1) | 2 | (0,2,2) | keine Y | 1 197 | 0 | **ausgeschlossen** (§4.1) | Restregister §5 |
| (2,1,1) | 2 | (1,1,2) | keine Y | 7 092 | 36 | Restregister §4.2 | Restregister §5 |
| (2,1,1) | 3 | (1,2,2) | keine Y | 16 101 | 108 | Restregister §4.2 | Restregister §5 |
| (2,1,1) | 4 | (2,2,2) | keine Y | 7 650 | 9 | Restregister §4.2 | Restregister §5 |

**[N]** Die Zahlen stammen aus `run.sh` (Zeilen aus `src/gen.py`, Suche `src/search.cpp`, Register `ref/register.txt`). Eine Zeile ist ein notwendiger Datensatz (Labeltyp, Y-Lage, Farbbudgets), keine Konfiguration. Ihre Realisierbarkeit wird nicht behauptet.

Die Stelle, an der alle binären Überlebenden hängen, ist eine einzige **[N]**: Jede überlebende Zeile ist **ungesättigt**. Die Kernsumme ihres Zeugen ist Σκ_c = 4 oder 5, das Budget 3 + θ = 5, 6 oder 7 (Σκ_c = 5 nur bei θ = 3). Der Punktpreis B′ braucht die Gleichheit Σκ_c = 3 + θ (Direktheit der Farbhüllen) und greift deshalb nicht. Die Überlebenden zerfallen in drei Klassen:
- (R0) ohne reine Relation (ρ = 0), nur bei θ = 3;
- (R1) mit einer vollen reinen Relation in einer Farbe mit dim D_c ≤ 12;
- (R1′) mit einer vollen reinen Relation in einer Farbe mit dim D_c ∈ {13, 14}. Dort ist der Ausschluss aller Labelvergleiche (H6 §2) nicht verfügbar.

Im nichtbinären Teil gibt es keinen Ausschluss. Nach Satz M muss jeder Ausschluss die Länge benutzen; ein solcher Eingang liegt für H6 nicht vor (§5).

---

## 1. Rahmen

**[Ü]** (H6 §1, §7.) Profil 14.3 von ⟨3,2,14⟩ über F₂, π′ = dim D = 2, β = 25, |Ω| = 15 + u + 2, also 17, 18, 19 für u = 0, 1, 2. Die lokalen Kernräume K_c ⊂ D haben δ_c = 2 − dim K_c und Schnitt null. θ = Σδ_c − 2, Σ dim D_c = 27 + θ, Σκ_c ≤ 3 + θ. Direktheit der drei Farbhüllen ist gleichbedeutend mit Σκ_c = 3 + θ. Die neun Labeltypen und die Y-Lagen sind die aus H6 §7.

**[Ü]** (H6 §7.) Für eine realisierte Klasse gibt es mindestens zwei aktive Farben, für eine Y-Referenz genau zwei. Singletonlabels sind verboten, wenn sie mit einer an einer Referenz schon einfach realisierten lokalen Klasse zusammenfallen. Die Farboptionen (Lemma S: β_c ≤ f(w_c); (Q): 3(w_c + t_c) − β_c + u + j_c ≥ |Ω|; K_c ⊂ Q_c; t-Regeln; Σβ = 25; Σw ≥ 14; w + t ≤ 14) sind die aus `chatgpt-14-3-h6/arith.py`. `src/gen.py` setzt sie neu um.

## 2. Aufteilung in binär und nichtbinär

**[Ü]** (FTZ, nach TZ Folgerung Q.1; TZB §1; H6 §2.) Sei r_σ der Rang des Keilteils σ. Genau a − r_σ Erzeuger haben den Grad null, und ℰ ist genau dann binär, wenn r_σ = 0. Bei r_σ = 0 gilt K(C): ℰ ist binär und surjektiv, dim K = 2, M = F₂⁴, alle Produkte sind ausgerichtet, die Normalen spannen A* ⊗ M. Das ist der **binäre Teil**. Bei r_σ ≥ 1 liegt der **nichtbinäre Teil** vor.

**[Ü]** (FTZ Lemma S1.) Bei r_σ = 1, einem Erzeuger vom Grad eins und θ ≤ 2 liegen alle Keilwerte in a₀ ∧ A für einen eindeutigen binären Punkt a₀. Für θ ≥ 3 und für r_σ ≥ 2 gibt es diesen Keilpunkt nicht.

## 3. Binärer Teil: Übertrag von Satz L, K-Schnitt und B′

### 3.1 Was übertragen wird

**[Ü]** (TZB §§2–3.) Satz L (gemeinsame Labelrelationen, lokale Modelle mit K-Graphen), der affine Preis der vollen Relationen (purecost ≤ β_c − w_c), der gemeinsame K-Schnitt (f₂ ≤ 3, f₁ ≤ 1, direkte reine K-Teile) und der Punktpreis B′ bei Sättigung. Die Funktionen `models` und `joint` in `src/core.hpp` sind aus `chatgpt-14-3-theta-zwei-binaer/src/filter.cpp` übernommen (repositoryintern, Lizenzfrage entfällt).

**[H]** Die Herleitungen in TZB §2 benutzen über die H4/H5-Lage hinaus nur dim D_c < 15 (Rang der Labelvergleiche ≤ 1 je Farbe), die Binarität und das Budget 3 + θ. Die Lücke β_c − w_c geht nur als obere Schranke in den affinen Preis ein. Ich wende Satz L daher auf alle binären H6-Zeilen an, auch bei Lücke ≥ 2. **Risiko:** TZB hatte nur Zeilen mit Lücke ≤ 1. Ob ein Schritt dort stillschweigend Lücke ≤ 1 benutzt, ist nicht gegengelesen.

**[Ü]** (H6 §1, §7.) Punktkapazität je Farbe und lokalem Label: eins bei transversalem Label, sonst 2, 3 oder 7 bei Lücke 0, 1 oder ≥ 2.

**[Ü]** (TZB §1, H6 §2.) An fester linker Matrix sind die Defektvektoren der aktiven Ω unabhängig, also höchstens zwei aktive Ω je linker Matrix. Die Klassen der Y und der aktiven Ω spannen D.

### 3.2 Reine Relationen und die Zahl der aktiven Ω

**[Ü]** (KD §3, H6 §2.) Satz D mit Griesmer: Δ = β + ρ − 14 = 11 + ρ, dim C ≥ κ₀ − Δ, Mindestgewicht ≥ 9.

**[H]** Aus der Griesmer-Schranke g(k, 9) = 9, 14, 17, 19, … folgt κ₀ ≤ 12, 14, 15 für ρ = 0, 1, 2. Damit ist die Mindestzahl aktiver Ω gleich N_act = |Ω| − 12, − 14, − 15.

**[Ü]** (H6 §2, KD Satz 9.) Eine volle reine Punktrelation in Farbe c kostet β_c − w_c ≥ 2 und erzeugt S ⊗ ⟨a⟩, also u_c ≥ 11. Im binären Fall sind reine K-Relationen durch f₁ ausgeschlossen, also ρ_c ≤ ⌊(β_c − w_c)/2⌋.

**[Ü]** (H6 §2.) In einer Farbe mit dim D_c ≤ 12 ist eine volle reine Relation mit jedem Labelvergleich unverträglich.

**[H]** Daraus die Varianten der Suche je Zeile:
- ρ = 0: alle Farben gewöhnlich (Modus 0), N_act = |Ω| − 12.
- ρ = 1 in Farbe c (β_c − w_c ≥ 2, dim D_c ≥ 11): bei dim D_c ≤ 12 Modus 1 (nur billige Relationen, Kappe κ_c ≤ dim D_c − 11); bei dim D_c = 13, 14 Modus 3 (alle Relationen wie Modus 0, aber Kappe κ_c ≤ dim D_c − 11 wegen u_c ≥ 11); bei dim D_c ≥ 15 frei. N_act = |Ω| − 14.
- ρ = 2: zwei Farben je Modus 1/3, oder eine Farbe mit Lücke ≥ 4 frei. N_act = |Ω| − 15.
- Farben mit dim D_c ≥ 15 sind in allen Varianten frei (keine lokalen Bedingungen), weil Satz L dort nicht gilt.

ρ ≥ 3 tritt nicht auf: Σ⌊(β_c − w_c)/2⌋ ≤ 2 in allen Zeilen **[N]**.

**Offenlegung.** Eine erste Fassung der Suche kannte nur ρ ≤ 1, ließ die reine Relation in Farben mit dim D_c ≥ 15 aus und benutzte Modus 1 auch bei dim D_c = 13, 14. Das war zu eng. Sie hatte 186 Überlebende. Die hier berichtete Fassung hat 321. Alle 186 alten Überlebenden sind darunter **[N]**.

### 3.3 Das Suchverfahren

**[H]** Für jede Zeile und jede Variante: Tiefensuche über abgeschlossene Labelmasken L = (L₀, L₁, L₂), eine je Farbe, ausgehend von den nativen Y-Stellen. Eine Maske ist zulässig, wenn
- (a) die Punktkapazitäten gelten,
- (b) der gemeinsame Test `joint` (lokale Modelle aus Satz L, K-Schnitt, Budget 3 + θ, bei Sättigung B′) ein Modell findet.

Die Suche endet erfolgreich, wenn die Maske mindestens N_act aktive Ω-Schlüssel (p, q; d) trägt, höchstens zwei je linker Matrix, und deren Klassen mit den Y-Klassen D spannen.

**[H]** Die Zulässigkeit ist monoton fallend in L: Mehr Labelstellen erzeugen mehr Relationen. Daher wird eine unzulässige Maske nicht erweitert. Masken werden bis auf GL₃(F₂) kanonisiert. Eine Zeile gilt als ausgeschlossen, wenn keine Variante einen Erfolg findet.

**[H]** Dominanz (`src/drive.py`): Die Zulässigkeit ist auch monoton in den Zeilendaten (dim D_c, Lücke, transversale Labels, Punktkapazität; die Variantenwahl wächst mit dim D_c und Lücke). Eine Zeile, deren Farbdaten alle mindestens so locker sind wie die einer ausgeschlossenen Zeile derselben Gruppe, ist darum ebenfalls ausgeschlossen. Gerechnet werden zuerst die maximalen Zeilen, dann der nicht dominierte Rest.

### 3.4 Kontrollen

**[N]** (`run.sh`.)
1. Hashes der erzeugten Zeilen und des Gesamtergebnisses gleich der Referenz.
2. Überlebendenliste und Register gleich der Referenz.
3. Bekanntes Positiv: Der Typ (2,1,1), θ = 2, δ = (0,2,2) hat keinen Überlebenden.
4. Absichtlich verfälschte Gegenprobe: Die Behauptung „dieser Ausschluss braucht B′ nicht“ wird geprüft, indem B′ abgeschaltet wird (`pointmode 1`). Dann erscheinen Überlebende (24 Zeilen), die Gegenprobe wird also erkannt.

**[N]** Unabhängig vom Lauf: Die drei Fassungen der Suche (Schlüsselmengen, Labelmasken, Labelmasken mit GL₃-Kanonisierung) stimmen auf gemeinsamen Teilmengen überein. Verglichen wurden die ersten 3 000 Zeilen, 200 Zeilen mit u = 2 und die Teilläufe mit 29 963 bzw. 31 489 Zeilen. Das gilt für die erste Fassung der Varianten (§3.2, Offenlegung). Die Dominanz gibt auf den ersten 3 000 Zeilen dasselbe wie die Suche ohne Dominanz.

## 4. Binäre Ergebnisse

### 4.1 Ausgeschlossen

**[N, unter den Eingängen von §3]** Tupel (2,1,1), θ = 2, Labeltyp δ = (0,2,2), keine Y: alle 1 197 Zeilen ausgeschlossen. 423 maximale Zeilen werden gesucht, die übrigen sind dominiert. Ohne B′ überleben 24 Zeilen: Der Ausschluss hängt am Punktpreis.

Die Gültigkeit hängt an Satz L, K-Schnitt und B′ aus TZB (nicht gegengelesen) und an deren Übertrag auf Lücke ≥ 2 (§3.1).

### 4.2 Restregister

**[N]** Je Typ die Überlebenden nach Variante. Die Variante ist durch die Moduskennung je Farbe gegeben, z. B. `variant003`: Farbe 2 im Modus 3. Vollständig in `ref/register.txt` und `ref/survivors.txt` (Zeugen: Schlüssel, Masken, K-Graphen).

| Tupel, θ, δ | ρ = 0 | ρ = 1, Modus 1 (dim D_c ≤ 12) | ρ = 1, Modus 3 (dim D_c = 13, 14) | Σκ_c des Zeugen / Budget |
|---|---:|---:|---:|---|
| (0,1,1), 2, (0,2,2) | 0 | 15 | 12 | 4 / 5 |
| (0,1,1), 2, (1,1,2) | 0 | 24 | 12 | 4 / 5 |
| (1,1,1), 2, (0,2,2) | 0 | 9 | 18 | 4 / 5 |
| (1,1,1), 2, (1,1,2) | 0 | 12 | 12 | 4 / 5 |
| (1,1,1), 3, (1,2,2) | 21 | 15 | 18 | 4 oder 5 / 6 |
| (2,1,1), 2, (1,1,2) | 0 | 0 | 36 | 4 / 5 |
| (2,1,1), 3, (1,2,2) | 63 | 27 | 18 | 4 oder 5 / 6 |
| (2,1,1), 4, (2,2,2) | 0 | 0 | 9 | 4 / 7 |

Keine Zeile überlebt nur über die Variante ρ = 2 **[N]**. Bei θ = 2 überlebt keine Zeile ohne reine Relation **[N]**. Der Ausschluss von ρ = 0 bei θ = 2 ist also vollständig. Offen ist dort nur die Lage mit einer vollen reinen Relation.

**Genaue Stellen (je ein Zeuge, Zeilennummer aus `gen.py`):**
- **(R1), θ = 2, u = 0, δ = (0,2,2), Zeile 160.** β = (7,7,11), (w,t) = ((7,1),(7,1),(9,0)), dim D = (9,9,11). Reine Relation in der δ = 0-Farbe (Lücke 2). N_act = 3, getragen von (1,2;1), (3,1;1), (3,2;1). Σκ = 4 < 5.
- **(R1′), θ = 2, u = 0, δ = (0,2,2), Zeile 970.** β = (6,11,8), (w,t) = ((6,2),(9,1),(8,0)), dim D = (8,13,8). Reine Relation in Farbe 1 mit dim D_1 = 13. Schlüssel (2,1;3), (3,1;1), (3,2;1).
- **(R1), θ = 2, u = 0, δ = (1,1,2), Zeile 1929.** β = (7,8,10), dim D = (9,9,11), Relation in Farbe 2.
- **(R1′), θ = 2, u = 2, δ = (1,1,2), Zeile 45383.** β = (6,7,12), (w,t) = ((6,2),(7,1),(10,0)), dim D = (8,8,13). N_act = 5.
- **(R0), θ = 3, u = 1, Zeile 15207.** β = (7,11,7), (w,t) = ((7,1),(9,1),(7,1)), dim D = (9,13,8). N_act = 6, getragen von (1,2;1), (1,3;1), (1,4;1), (3,2;1), (3,2;2), (3,4;1).
- **(R0), θ = 3, u = 2, Zeile 38568.** β = (7,11,7), dim D = (9,13,8). N_act = 7.
- **(R1′), θ = 4, u = 2, Zeile 31159.** β = (7,7,11), (w,t) = ((7,1),(7,1),(9,1)), dim D = (9,9,13). N_act = 5.

**[H]** Gemeinsame Hängestelle aller drei Klassen: Der Zeuge ist ungesättigt (Σκ_c < 3 + θ), die Farbhüllen sind also nicht direkt. B′ und die Skalarzyklen aus S16 setzen Direktheit und Sättigung voraus (S16 Satz F: „direkte, an allen Farb-Punkt-Stellen saturierte Koeffizientenkonfiguration“). Sie greifen deshalb nicht. Benötigt wird ein Punktpreis für nicht direkte Farbhüllen. Für (R1′) genügt eventuell schon eine schärfere lokale Aussage: Schließt eine volle reine Relation auch bei dim D_c = 13, 14 Labelvergleiche aus, oder kosten diese κ_c ≥ 2? H6 §2 skizziert die zweite Form („billig kostet zusätzlich κ ≥ 2; voll mit anderem a gibt u > 12; voll mit gleichem a … κ ≥ 2“). Ich habe sie nicht als Modell eingebaut, weil die Abbildung auf die K-Graphen von Satz L nicht hergeleitet ist **[V]**: Mit ihr fiele ein Teil von (R1′).

### 4.3 Gescheiterter Weiterversuch im binären Rest

**[H]** Verallgemeinerter Punktpreis ohne Direktheit: |Ω| ≤ 2(u_c + s_c) + ε + γ. Dabei ist ε = Σu_c − 24 der Überschuss der Hüllen und γ die Dimension der Familien, deren Farbbilder alle verschwinden.

**[N]** (`src/gamma.py`, nicht in `run.sh`.) Der skalare Teil auf den 42 geordneten Punktpaaren hat Dimension 16 und Mindestgewicht 6. Es gibt 35 Wörter vom Gewicht 6, darunter die sieben Wörter aus allen sechs geordneten Paaren einer Geraden. γ = 0 ist also nicht automatisch.

**[H]** Für (R1) mit u = 0, u = (7,7,11), ε = 1 ergibt die Schranke 15 + γ. Ein Ausschluss bräuchte γ ≤ 1; eine Schranke dafür fehlt. Für (R0) reicht die Schranke selbst bei γ = 0 nicht. Abgelegt in `versuche/V-OH6TZ-h6-theta-zwei.md`.

## 5. Nichtbinärer Teil

**[Ü]** (FTZ, Satz M.) Ein Ausschluss der nichtbinären Lagen muss die Länge m = 14 benutzen. Rein lokale Label-, Keil- und Budgetdaten haben Modelle.

**[Ü]** (H6 §7, `keil_obstruction.py`.) Für jeden der neun Typen gibt es lokale Keilmodelle ohne gemeinsamen binären Normalenpunkt.

**[Ü]** (OTZL §§2–3.) Satz P als Gleichung (δ + dim(𝒰 ∩ 𝔗) = 1 bei ω_L = 0) und Labelisomorphismus V/B ≅ (a₀ ∧ A) ⊗ J*.

**[H, Skizze]** Strukturaussage für r_σ = 1, θ = 2 und die Typen mit einer Farbe δ_c = 0 (das ist δ = (0,2,2) bei θ = 2, für alle drei Tupel):
- In dieser Farbe ist T_c = D/K_c = 0, die Keilform also null.
- Aus der Keilgleichung Σ_c σ_c(l_c(d)) = 0 folgt σ_a = σ_b für die beiden anderen Farben, als Abbildungen D → a₀ ∧ A.
- Ist diese Abbildung ein Isomorphismus, so gehört zu jeder Klasse d ≠ 0 eine Gerade L_d durch a₀. Aus ℓ_c ∧ σ = 0 folgt dann, dass alle linken Punkte jedes aktiven Ω der Klasse d auf L_d liegen. Das sind höchstens sechs linke Matrizen je Klasse, und alle Vergleiche sind kollinear.
- Ist sie nicht injektiv, so hat eine Klasse in allen Farben verschwindenden Keil.

Das schränkt die Geometrie ein, schließt aber nichts aus.

**[H]** Satz P gibt bei θ = 2 wie bei H4 die Bilanz Σκ ≤ 1 + ω_L, also eine freie Einheit. Bei θ ≥ 3 und bei r_σ ≥ 2 fehlt der Keilpunkt aus Lemma S1 (FTZ).

**Restregister nichtbinär:** alle neun Typen, jeweils ganz. Die genaue Stelle: Es fehlt ein Eingang, der die Länge sieht. OTZL nennt dafür eine Untergrenze für einen nicht von Produkten erzeugten Teilraum von R (Kreuzwertraum, R ∩ A² ⊗ U′² oder den exakten eingeschränkten Rang). Für H6 kommt hinzu, dass bei u > 0 die Y-Struktur fehlt, an der OTZL die Paketgeometrie festmacht.

**Abbruchregel.** Im nichtbinären Teil habe ich zwei eigene Ansätze ohne Ausschluss verfolgt: die Keilstruktur und die Satz-P-Bilanz. Die Längenrouten aus OTZL habe ich nicht neu angesetzt; deren Scheitern im Typ (3,1) ist in `versuche/V-OTZL-theta-zwei-laenge.md` dokumentiert. Hängestelle und Ablage in `versuche/V-OH6TZ-h6-theta-zwei.md`.

## 6. Abgrenzung und Risiken

- Der einzige Ausschluss (§4.1) ist nachgerechnet unter Eingängen, die nicht gegengelesen sind: Satz L, K-Schnitt und B′ aus TZB sowie ihr Übertrag auf Lücke ≥ 2. Die Punktkapazitäten und die reine Relation aus H6 §§1–2 sind für θ = 1 gegengelesen. Ihr Gebrauch bei θ ≥ 2 ist nicht gegengelesen.
- Die Zeilen von `gen.py` sind eine eigene Umsetzung von `arith.py` mit anderer Entdoppelung: je Y-Lage nach Farbdaten, nicht nach Q-Kernen. Die Zeilenzahlen sind daher nicht mit H6 §7 vergleichbar.
- (IH_14) und die Berichte zu 14.3 sind die Eingänge; R₂(14) wird nicht benutzt.
- Keine Überlebende wird als realisierbar behauptet.

## 7. Reproduktion

`sh erkundung/char2-allgemein/opus-14-3-h6-theta-zwei/run.sh`. Gebraucht werden python3 (nur Standardbibliothek) und g++ mit C++17; pip wird nicht benutzt, PIP_TARGET und PYTHONPATH werden gelöscht. Rückgabecode 0 genau dann, wenn alle vier Kontrollen aus §3.4 bestehen. **[N]** Laufzeit auf zwei Kernen (`taskset -c 0,1`): 382 Sekunden, Rückgabecode 0.

## 8. Gelesen, Offenlegung, Verbrauch

- **Gelesen:**
  - `CLAUDE.md`; `PROTOKOLL.md` (Abschnitte 1, 4, 5, 6 überflogen); Anfang von `STATUS.md`; Ende von `LOG.md`;
  - H6 ganz; TZB ganz; GL6 (Urteil, §§7.3–10, Teil 2); FTZ ganz; OTZL §§0–3, 7; KD §§2.5, 3; `opus-14-3-normalen.md` §2; S16 (Satztafel);
  - `versuche/V-TZ-theta-zwei-kopplung.md` und `versuche/V-OTZL-theta-zwei-laenge.md` (Anfang);
  - Programme `chatgpt-14-3-h6/arith.py`, `keil_obstruction.py` und `chatgpt-14-3-theta-zwei-binaer/{run.sh, README.md, src/prepare.py, src/filter.cpp}`.
- **Offenlegung:**
  - Der Auftrag liegt nicht auf `main`, sondern auf dem Zweig `begleitchat-auftrag-h6-theta-zwei`.
  - Die Korrektur der Varianten (§3.2) habe ich nach dem ersten Vollauf selbst gefunden.
  - Prüfurteile oder Zwischenstände aus dem Projektgedächtnis wurden mir nicht eingeblendet.
- **Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenzeit: mehrere Vollläufe von je etwa 3,5 Minuten auf vier Kernen, dazu `run.sh` mit 382 Sekunden auf zwei Kernen.
