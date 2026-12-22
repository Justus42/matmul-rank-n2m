Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨3,2,14⟩ über F₂: Lage und Plan nach dem Dreizehner

- **Auftrag:** opus-m14-f2-lage (`erkundung/char2-allgemein/auftrag-opus-m14-f2-lage.md`).
- **Lesestand:** `main` bei `a9e4a63` (Auftragsdatei aus `b22a541`).
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus-m14-f2-lage/`, Reproduktion mit `run.sh` (nur Python-Standardbibliothek, etwa eine Minute).
- **Kennzeichnung:** *hergeleitet* (hier von mir hergeleitet), *nachgerechnet* (von einem Programm im Ordner ausgerechnet oder von mir nachgelaufen), *übernommen* (aus der genannten Datei, von mir nicht neu durchgesehen), *vermutet*. Das einzige Statuswort in diesem Bericht ist „vermutet“. Wo ein Satz auf einem übernommenen Eingang ruht, steht der Eingang dabei.
- **Bezeichnungen** wie in `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` (FA) und `chatgpt-13-3-punktdirektheit.md` (SP): Profil (v,g,d,e,h*,n,s), Länge r = 5m − 1, V = Pfadraum, f(U) = dim(V ∩ (A ⊗ U)³) für rechte Unterräume U, H-Raum der Dimension n, k_H = dim HP₁, u = dim(S ∩ F^Ω), Paarzahl β, π′ = dim V − β.

# Teil 1: Lage

## 0. Kurzantwort

| Gegenstand | Ergebnis | Art |
|---|---|---|
| Profilliste des binären 69ers | 225 DIM-Zeilen → 15 nach Kubik → 10 nach d = 0 ⇒ 3n ≤ m → 7 nach Lemma F (Q0 streicht keine weitere) → 5 nach 2g ≤ d + e: 14.1, 14.2, 14.3, 14.7, 14.8. Lemma D streicht keine Zeile, erzwingt aber u ≥ 1 in 14.7 und 14.8. | nachgerechnet (`profile.py`, gegen `restlisten.json` der Quelle) |
| Offen nach 14.1 (Typ 3000) und 14.2 (Typ 4001) | 14.3, 14.7, 14.8 in zwei Satz-I-Klassen: {14.2, 14.3} und {14.7, 14.8}. | nachgerechnet; 14.1, 14.2 übernommen, nicht gegengelesen |
| „Zweig θ = 0 von 14.3 offen“ (Auftrag; `lage-n2m.md` §3) | Trägt mit Korrektur: θ = 0 bei 14.3 heißt nach (H5), dass das Schema eine 14.2-Basis hat. Der Zweig fällt also mit 14.2 und ist kein eigener offener Fall, sondern hängt an der Gegenlesung von `chatgpt-typ-4001.md`. | hergeleitet aus FA (H5) und typ-4001 (übernommen) |
| f₁ ≤ 1 ohne die 65 | Für 14.7, 14.8 ja: Lemma S mit B-040 gibt f₁ ≤ 2, und bei f₁ = 2 erbt der 64er nach Satz P n′ = 5. Einen binären 64er mit n′ = 5 gibt es nach DIM, Lemma F und 2g ≤ d + e nicht. Für 14.3 braucht derselbe Weg die Ausschlüsse von 13.2 und 13.3, also den Kern der 65. | hergeleitet (Satz P übernommen), Liste nachgerechnet |
| Ebenenform von Satz P (neu) | Für eine binäre Ebene U mit f(U) ≥ 4 (g = 0) ist n′ ≥ n − 1. Damit f₂ ≤ 3 für 14.7, 14.8 ohne die 60, nur mit 59 und dem C₁₂-Ausschluss. Für 14.3 braucht f₂ A₁₂ und C₁₂. Bei Ebenen der Dimension drei trägt der Schluss nicht. | hergeleitet; erschöpfend über GF(2), GF(4) nachgerechnet (`adm.py`) |
| Was braucht die 65? | Nur 14.3, und dort nur bei f₁ (Teile 13.2, 13.3). Der straffe Zweig (14.1, 14.2) braucht sie nach typ-3000 S1 nicht. 14.7, 14.8 brauchen sie für f₁ und f₂ nicht. Die 55 (f₃) brauchen alle drei Profile, und mit A₁₂ (f₂ bei 14.3, S1 im straffen Zweig) kehrt bei 14 die Abhängigkeit von E₁₁ zurück, die bei 13 entfallen war. | hergeleitet, Eingänge übernommen |
| Übertrag der 13.3-Werkzeuge | Satz I/(H5), Satz P, Lemma D, die allgemeine Paarzählung und der Mechanismus von Lemma K übertragen sich wörtlich. Bei 14.3 verschwinden die Spielräume der beiden 13.3-Schlussbilanzen (π′ = 5 und (0,0,1)) genau: 28 gegen 28 und 24 gegen 24. K3 überträgt sich bei einem Geradenkern mit B-040 statt der 65. S24 gibt bei 14.3 nur ker F ≥ 3. Bei 14.7, 14.8 ist ℰ nie surjektiv (k_H ≤ 14 < 15); S24, Normalenpreis und K3 tragen dort nicht wörtlich. | nachgerechnet (`bilanz.py`), Formeln übernommen |
| `opus56-moonshot-m14-m15.md` | §§1, 3–8 tragen. §2 trägt mit Korrektur (die Begründung, warum der Zweig θ ≥ 1 bei 14 die 65 brauche, gilt für 14.7, 14.8 nicht). Der Programmlauf ist reproduziert: gleiche Gesamtausgabe, gleiche JSON-Dateien. | hergeleitet, nachgerechnet |

## 1. Eingänge (übernommen)

1. **DIM und Filter** aus `chatgpt-f2-kubik-m12-15.md` §§1–2 mit `chatgpt-f2-kubik-m12-15/restlisten.py`: x = 5r − 24m = v + g + 2d + 2e + h*, 5s = 3m − 8x + 10g + 15d + 15e + 5h*, n = v + s; Kubik-Lemma; d = 0 ⇒ 3n ≤ m. Lemma F (s = 0) und Q0 (d = 0 ⇒ 6n ≤ 2m − 1 − g) aus `a10-a12/opus-binaerer-schritt-m10-12.md` §§1–3. 2g ≤ d + e aus `chatgpt-m15-frobenius-koszul.md` §1 [gg: Opus #1865]. Rahmengrößen dim V = r − 3m, dim S = dim V − g, ρ_J = 3m − dim S, dim C = 3m + g + d aus `chatgpt-restprofile-9-11.md` §0.
2. **Satz I, Hüllensatz, (H5)** aus FA §§3–4: v, g, h*, n, s und d + e hängen nur vom Produktspann ab, d von der Basis. Für g = 0: θ = 0 ⇔ es gibt eine Basis mit d = 0 ⇔ es gibt eine straffe Basis.
3. **Lemma S** (FA; `chatgpt-typ-3000.md` S1): Für einen rechten Unterraum U der Dimension j gilt f(U) ≤ r − 3j − R(m − j); der Quotient nach U hat Länge r − 3j − f(U).
4. **Satz P** (SP §1.2 [gg: Opus #1942]): g = 0, binäre Gerade U mit f(U) ≥ 2 ⇒ jede generische H-Abbildung verschwindet auf U, und der Quotient hat n′ = n, k_H′ = k_H. Dazu die Definition H_v^map = {T : X_F → A_F mit wedge(id ⊗ T)(S_v) = 0} und die Injektivität der Auswertung bei g = 0 (SP §1.1).
5. **Lemma D** (`a10-a12/fable-beweisarchitektur.md` §8; [gg: Opus #1952]): u ≥ 3n − k_H. Dazu n + 3 ≤ k_H ≤ min(m, 3n) und die Zerlegung |Ω| = ρ_J + u + d_Ω + q mit 0 ≤ d_Ω ≤ d, q ≤ g + d (`chatgpt-restprofile-9-11.md` §3, (14)).
6. **Paarzählung** (`chatgpt-straffe-kette-13-3.md` §2.1, allgemeine Form): β ≥ 2y − 3 dim C_Y mit y = r − |Ω| und dim C_Y = dim C − ρ_J − u − d_Ω (g = 0). (K8): π′ = d + ρ_x ≥ d (FA).
7. **13.3-Werkzeuge** nach `begleitchat-lesenotiz-werkzeuge.md` und den Lesenotizen in `moonshots/3213-fanokern/`: Lemma K (Klassenformel je Farbe, `opus-13-3-pi-drei-quotient.md`), Normalenpreis 11 (`chatgpt-13-3-pi-drei.md` §3.3), K3 (`chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md` §3), S24 (`chatgpt-13-3-ohne-fuenfundfuenfzig.md`).
8. **Rangeingänge:** R₂(k) = 5k für k ≤ 10, R₂(1) = 6, R₂(2) = 11 (wie in `bilanz.py` vermerkt); B-040/B-043: R(k) ≥ 5k − 1 über jedem Körper, also 54, 59, 64 bei 11, 12, 13. R₂(12) = 60 über A₁₂ [gg: Helium #1699] und die C₁₂-Kette; R₂(13) = 65 als Prosa [Lage §3, Stand 22.12.]. A₁₂ hängt über Lemma S mit k ≤ 11 an E₁₁; der C₁₂-Ausschluss hängt nach SP §3 nicht an 55, 60 oder E₁₁ [gg: Opus #1942, mit Vorbehalten] (alles aus `lage-n2m.md`).
9. **14.1 und 14.2 fallen** nach `chatgpt-typ-3000.md` und `chatgpt-typ-4001.md` (beide in `stand.yml` „nicht gegengelesen“).

## 2. Die Profilliste (Punkt 1)

**Nachgerechnet (`profile.py`, Ausgabe `profile.out`).** Das Programm zählt DIM von Grund auf ab und setzt die Filter in fester Reihenfolge. Für m = 12 … 15 stimmt es mit `restlisten.json` der Quelle überein (Anzahl der DIM-Zeilen, Liste nach Kubik und 3n ≤ m).

| m | DIM | Kubik | 3n ≤ m | Lemma F | Q0 | 2g ≤ d + e |
|---|---|---|---|---|---|---|
| 12 | 112 | 6 | 5 | 4 | 2 | 2 |
| 13 | 162 | 10 | 7 | 5 | 5 | 3 |
| 14 | 225 | 15 | 10 | 7 | 7 | 5 |
| 15 | 305 | 21 | 17 | 11 | 8 | 5 |

Bei m = 14, Zeilen der Quelle und erster Filter, an dem sie scheitern:

| Zeile | (v,g,d,e,h*,n,s) | scheitert an | Klasse (v,g,h*,n,s,d+e) | k_H-Bereich | Lemma D |
|---|---|---|---|---|---|
| 14.1 | (3,0,0,0,6,3,0) | – (fällt nach typ-3000) | (3,0,6,3,0,0) | 6..9 | u ≥ 0 |
| 14.2 | (4,0,0,1,3,4,0) | – (fällt nach typ-4001) | (4,0,3,4,0,1) | 7..12 | u ≥ 0 |
| 14.3 | (4,0,1,0,3,4,0) | – | (4,0,3,4,0,1) | 7..12 | u ≥ 12 − k_H |
| 14.4 | (4,0,2,0,1,5,1) | Lemma F | | | |
| 14.5 | (4,1,0,0,4,4,0) | 2g ≤ d + e | | | |
| 14.6 | (4,1,1,0,2,5,1) | Lemma F | | | |
| 14.7 | (5,0,1,1,0,5,0) | – | (5,0,0,5,0,2) | 8..14 | u ≥ 1 |
| 14.8 | (5,0,2,0,0,5,0) | – | (5,0,0,5,0,2) | 8..14 | u ≥ 1 |
| 14.9 | (5,1,1,0,1,5,0) | 2g ≤ d + e | | | |
| 14.10 | (5,2,1,0,0,6,1) | Lemma F | | | |

Alle fünf übrigen Zeilen haben dim V = dim S = 27, ρ_J = 15 (nachgerechnet). Der Vertreter mit d = 0 der Klasse {14.7, 14.8} wäre (5,0,0,2,0,5,0); er scheitert schon an 3n = 15 > 14 und an Q0 mit 30 > 27 (nachgerechnet).

**Lemma D (hergeleitet aus 1.5).** u ≥ 3n − k_H. Bei 14.7, 14.8 ist 3n = 15 > 14 ≥ k_H, also u ≥ 1 in jeder Basis. Bei 14.3 ist 3n = 12 ≥ k_H, also u ≥ 12 − k_H, und bei k_H = 12 ist u = 0 erlaubt. Lemma D streicht keine Zeile.

**Urteil zur Liste im Auftrag:** „sieben Profile“ ist die Zahl nach Lemma F und Q0. Nach 2g ≤ d + e sind es fünf, nach den Dot-Berichten zu 14.1 und 14.2 drei. Die Lage nennt in der Tabelle §1 die drei richtig.

## 3. Was braucht die 65? Die Schnittschranken

### 3.1 Linienschnitt

**Nachgerechnet (`bilanz.py`, Abschnitt D).** Lemma S bei m = 14, r = 69:

| j | Rang der Breite 14 − j | f_j ≤ | mit der schwachen Schranke |
|---|---|---|---|
| 1 | R(13) = 65 | 1 | 64 (B-040): 2 |
| 2 | R(12) = 60 | 3 | 59: 4 |
| 3 | R(11) = 55 | 5 | 54: 6 |
| 4 … 11 | 5k exakt | 2j − 1 | – |

**Hergeleitet (Satz P bei m = 14).** Sei U eine binäre Gerade mit f(U) = 2 (mehr erlaubt B-040 nicht). Der Quotient hat Länge 69 − 3 − 2 = 64 (1.3), ist binär und g = 0. Nach Satz P ist n′ = n und k_H′ = k_H. Der Quotient ist also ein binärer 64er mit n′ = n. Nach §2 gibt es bei m′ = 13 nach DIM, Lemma F und 2g ≤ d + e nur n′ = 3 (13.1) und n′ = 4 (13.2, 13.3); kein Profil mit n′ ≥ 5 (nachgerechnet, `profile.py` Teil B: auch bei 11 und 12 keins).

- **14.7, 14.8 (n = 5):** Kein 64er mit n′ = 5. Also f₁ ≤ 1 ohne die 65. Benutzt werden nur B-040, Satz P und die Filter. Hergeleitet. Von Hand: n′ = 5 heißt g′ + d′ + e′ = 2. g′ = 0 gibt h*′ = 13 − 8 − 6 < 0, g′ = 1 verletzt 2g′ ≤ d′ + e′.
- **14.3 (n = 4):** Der Quotient wäre 13.2 oder 13.3, nicht 13.1. f₁ ≤ 1 braucht also die Teile des 65-Beweises für 13.2 und 13.3, nicht den für 13.1. Hergeleitet.
- **14.1, 14.2 (straffer Zweig):** Nach typ-3000 S1 genügt bei j = 1 B-040 und kein straffer 64er (K39). Übernommen.

### 3.2 Ebenenform von Satz P

**Satz P′ (hergeleitet).** Sei g = 0 und U eine binäre Ebene mit f(U) ≥ 4. Dann haben die Einschränkungen T|_U der generischen H-Abbildungen höchstens Rang eins, sie bilden einen Raum der Dimension höchstens eins, und der Quotient nach U hat n′ ≥ n − 1.

**Herleitung.** Sei S ⊆ A_F ⊗ U_F der ausgewertete Schnitt; dim S = f(U) wegen der Injektivität bei g = 0 (1.4). Für φ : U → A sei w_φ : A ⊗ U → Λ²A, P ⊗ u ↦ P ∧ φ(u), und Adm(S) = {φ : w_φ(S) = 0}. Jede Einschränkung T|_U liegt in Adm(S). Wie in SP §1.2 ist H′ = {T ∈ H : T|_U = 0}, denn S_v′ ist das Bild von S_v. Also n′ ≥ n − dim Adm(S).
- Hat φ Rang zwei mit Bildebene Π, so ist w_φ surjektiv (A ∧ Π = Λ²A), also dim ker w_φ = 6 − 3 = 3 < 4. Ein solches φ liegt nicht in Adm(S).
- Hat φ Rang eins, φ = a ⊗ λ, so ist ker w_φ = A ⊗ ker λ + a ⊗ U, Dimension 3 + 2 − 1 = 4. Dann muss S = ker w_φ sein.
- Zwei unabhängige φ, φ′ ∈ Adm(S): Jede Linearkombination hat Rang höchstens eins. Also teilen sie das Bild a (dann λ ≠ λ′) oder den Kern ker λ (dann a ≠ a′). Im ersten Fall ist ker w_φ ≠ ker w_φ′: Das Element P ⊗ u mit u ∈ ker λ′ \ ker λ und P ∉ ⟨a⟩ liegt im zweiten, nicht im ersten. Im zweiten Fall unterscheiden sie sich am Summanden a ⊗ U. Beide Kerne müssten aber gleich S sein, Widerspruch. Also dim Adm(S) ≤ 1.

**Nachgerechnet (`adm.py`).** Erschöpfend für alle S der Dimension 4 und 5 in A ⊗ U: über GF(2) (651 bzw. 63 Unterräume) und GF(4) (93 093 bzw. 1 365). dim Adm ist stets ≤ 1 bei dim S = 4 und stets 0 bei dim S = 5. Bei j = 1 und dim S = 2 ist Adm über GF(2), GF(4), GF(8) stets null; das ist die Probe für Satz P. Die Herleitung gilt über jedem Körper, auch dem Funktionenkörper von SP §1.1; die Rechnung ist nur eine Kontrolle.

**Folgerungen (hergeleitet).** Lemma S mit 59 gibt f₂ ≤ 4. Bei f₂ = 4 hat der Quotient Länge 69 − 6 − 4 = 59 bei m′ = 12, und n′ ∈ {n − 1, n}. Nach §2 gibt es bei 12 nur 12.1 = A₁₂ (n′ = 3) und 12.3 = C₁₂ (n′ = 4); B₁₂ fällt an Q0.
- **14.7, 14.8:** n′ ∈ {4, 5}, also nur C₁₂. f₂ ≤ 3 folgt aus 59, Satz P′ und dem profilweisen C₁₂-Ausschluss. Dieser braucht nach SP §3 weder 55 noch 60 noch E₁₁ (übernommen).
- **14.3:** n′ ∈ {3, 4}, also A₁₂ oder C₁₂. Das ist im Wesentlichen die volle 60, und über A₁₂ hängt sie an E₁₁.

### 3.3 Dreierschnitt und Abhängigkeiten

**Nachgerechnet (`adm.py --j3`, 40 s).** Bei j = 3 und dim S = 6 gibt es über GF(2) Schnitte mit dim Adm = 3 (sieben von 788 035, Beispiel S = A ⊗ U₀); die Verteilung ist {0: 781 392, 1: 6 636, 3: 7}. **Hergeleitet:** Damit fällt die Untergrenze n′ ≥ n − dim Adm bei j = 3 bis auf n − 3. Selbst mit dim Adm ≤ 1 wäre der Quotient bei 14.7, 14.8 (n′ ∈ {4, 5}, m′ = 11) noch E₁₁ = (4,0,1,0,0,4,0). f₃ ≤ 5 braucht also bei allen drei Profilen die 55.

**Zusammenfassung (hergeleitet, Eingänge übernommen):**

| Schranke | straffer Zweig (14.1, 14.2, θ = 0 von 14.3) | 14.3, θ ≥ 1 | 14.7, 14.8 |
|---|---|---|---|
| f₁ ≤ 1 | B-040, kein straffer 64er | 13.2- und 13.3-Teil der 65 | B-040, Satz P, Filter |
| f₂ ≤ 3 | nach typ-3000 die C₁₂-Kette und die bekannten Ränge bis 12 | A₁₂ und C₁₂ (Satz P′) | 59, Satz P′, C₁₂ |
| f₃ ≤ 5 | 55 | 55 | 55 |
| f_j, j ≥ 4 | exakte Ränge ≤ 10 | ebenso | ebenso |

**Vermutet.** Im straffen Zweig genügen statt der vollen 60 und 55 die straffen Profile A₁₂ und A₁₁. typ-4001 sagt (übernommen), ein kritischer Rechtsquotient mit g = 0 lasse sich wieder straff wählen. Bei 11 gibt es nach §2 nur A₁₁ und E₁₁, und E₁₁ hat d = 1. Ob die straffe Kette dann ohne E₁₁ schließt, hängt am Beweis von A₁₂, der Lemma S mit k ≤ 11 benutzt.

**Ob die 14er-Kette f₂ und f₃ überhaupt braucht, ist offen.** Bei 13 hat Dots Atlas (`chatgpt-13-3-ohne-fuenfundfuenfzig.md`) die direkten Nutzungen der 55 ersetzt (übernommen). Ein solcher Atlas für 14 fehlt (Teil 2, Auftrag 4).

## 4. Werkzeuge je Profil (Punkt 3)

### 4.1 Was wörtlich trägt (hergeleitet)

Satz I, Hüllensatz und (H5); Satz P und Satz P′; Lemma D; die allgemeine Paarzählung 1.6; (K1)–(K4), (K6)–(K8), (A1)–(A6) aus FA mit 2m − 1 − π′ Paaren und m + 1 + 2π′ Kerntermen (FA §9, übernommen). Keiner dieser Schritte benutzt m außer über die Rahmenzahlen. Der Mechanismus von Lemma K überträgt sich ebenso: Die Klassenformel (K) 3m − dim E₀ ≤ 3 dim Ŵ_c − β_c + i_c wird je Farbe aus Rahmendimensionen gewonnen (Herleitung in `opus-13-3-pi-drei-quotient.md` §§2–4, von mir auf m-Unabhängigkeit durchgesehen). Die Zahlen ändern sich.

(K5) k₀ ≤ m braucht bei m = 14 nur, dass es keinen straffen 69er gibt (FA §9: „kein Datensatz von Astra bei (m, m + 1)“). Das sind 14.1 und 14.2, also typ-3000/typ-4001, nicht die 65. Hergeleitet aus FA §9.

### 4.2 14.3 (n = 4, Klasse von 14.2)

**Paarzählung (nachgerechnet, `bilanz.py` E; Kontrolle bei 13: β ≥ 22 + u + d_Ω − 2q reproduziert).** In einer Basis mit d = 1: β ≥ 24 + u + d_Ω − 2q, also π′ ≤ 3 + 2q − u − d_Ω ≤ 5, und π′ ≤ 3 bei q = 0. Mit Lemma D gilt k_H ≥ 12 − u. Das ist dieselbe Gestalt wie bei 13.3, nur um zwei verschoben (dim V = 27 statt 25). Die Fallstruktur von 13.3 (π′ ∈ {3, 4, 5}, Kollisionstypen) überträgt sich also eins zu eins.

**ℰ und S24 (nachgerechnet, F).** ℰ : X = F₂¹⁴ → A ⊗ M (dim M = 4, Ziel 12) hat einen Kern der Dimension mindestens 2 statt einer Geraden. S24 gibt rank F ≤ 24 bei dim V = 27, also ker F ≥ 3 statt 1. **Hergeleitet:** Der 13.3-Schluss „Kerngerade, f ≤ 1“ wird bei 14 zu einer Kernebene K. Für sie folgt f(K) ≤ 3 aus Lemma S mit der 60 oder aus Satz P′ mit den Ausschlüssen von A₁₂ und C₁₂ (§3.2). Das ist die neue Zahl, die 14.3 braucht.

**Normalenpreis (übernommen, Bedingung hergeleitet).** dim U_c ≥ 11 gilt bei α ≠ 0 für ein binäres, surjektives ℰ vom Rang 12. Bei 14 ist Surjektivität möglich (Kern ≥ 2, Kokern ≥ 0), der Preis überträgt sich also, wenn k_H = 12 und ℰ binär ausgerichtet ist. Ob die Schranke 11 bei dim X = 14 steigt, habe ich nicht untersucht.

### 4.3 14.7, 14.8 (n = 5, eigene Klasse)

**Rahmen (nachgerechnet).** k_H ≤ 14 < 15 = 3n. ℰ : F₂¹⁴ → A ⊗ F₂⁵ (Ziel 15) ist also nie surjektiv, Kokern ≥ 1. S24 hat Ziel 30 > dim V = 27 und gibt keinen Kern. **Hergeleitet:** Normalenpreis, S24 und K3 setzen in 13.3 ein surjektives binäres ℰ voraus und tragen hier nicht wörtlich. Was trägt: f₁ ≤ 1 und f₂ ≤ 3 ohne die 65 und die 60 (§3), u ≥ 1 (Lemma D).

**Paarzählung (nachgerechnet).** In einer Basis mit d = 1 (14.7): k_H ∈ {13, 14}, u ∈ {1, 2}, π′ ≤ 4. In einer Basis mit d = 2 (14.8): π′ ≤ 9, k_H ≥ 11. Nach (K8) ist π′ ≥ d. Hergeleitet: Die d = 1-Basis ist der engere Zugang. Nach Satz I liegen 14.7 und 14.8 in einer Klasse, aber ob jedes Schema eine Basis mit d = 1 hat, sagt Satz I nicht (θ ≥ 1 heißt nur: keine Basis mit d = 0).

**Vermutet.** Der Zugang über FA §6 mit n = 5, π′ ≤ 4, u ≥ 1 und dem nicht surjektiven ℰ ist kürzer als bei 13.3, weil der Kokern von ℰ eine zusätzliche lineare Bedingung an H gibt.

## 5. Kleine Proben (Punkt 4)

**Nachgerechnet (`bilanz.py` F), jeweils zuerst bei 13 als Kontrolle:**

| Probe | m = 13 | m = 14 (Profil 14.3) |
|---|---|---|
| Farbbilanz (0,0,1): Lemma K + Normalenpreis, Bedarf gegen β | 23 > 22: Widerspruch | 24 = 24: kein Widerspruch; Aufteilungen (6, 8, 10), (6, 10, 8) bleiben |
| π′ = 5, Normalenpreis gegen Hüllendimension | 28 > 26: Widerspruch | 28 = 28: kein Widerspruch |
| K3, beide α = 0-Vektoren auf einer Geraden | Quotient ≤ 58 < 59: Widerspruch | Quotient ≤ 63 < 64: Widerspruch, nur mit B-040 |
| K3, auf zwei Geraden eines Ebenenkerns | ≤ 55, aber 54 erlaubt: kein Schluss | ≤ 60, 59 erlaubt: kein Schluss |

**Hergeleitet.** Die beiden Bilanzen, mit denen 13.3 schließt, hatten genau eine Einheit Spielraum. Bei 14 ist er null. Die Eingänge zur Probe sind die 13.3-Preise mit unveränderten Konstanten (β_0 aus dim E/E₀ = 3m − β − 1, β_{1,2} wie bei 13, Normalenpreis 10 für β_c*). Bleiben die Preise bei 14 gleich, braucht 14.3 eine zusätzliche Einheit. Kandidaten dafür sind die Kernebene aus §4.2 und eine größere Normalenschranke. K3 überträgt sich im Geradenfall mit B-040 und braucht dafür keine 65.

**Leichter Ausschluss?** Keine der Proben schließt ein Profil aus (hergeleitet). 14.7 und 14.8 haben bisher keine Bilanz, weil die 13.3-Bilanzen ein surjektives ℰ voraussetzen.

## 6. Gegenlesung `opus56-moonshot-m14-m15.md` (Punkt 2)

| Abschnitt | Urteil | Begründung | Art |
|---|---|---|---|
| §0, §1 Eingänge | trägt | Die Profile stimmen mit §2 überein; die Eingänge sind richtig zitiert. | nachgerechnet (Profile), übernommen (Rest) |
| §2, 14.7/14.8 und 15.9/15.10 haben θ ≥ 1 | trägt | Q0 gibt 30 > 27 bzw. 30 > 29. Bei 14 scheitert der d = 0-Vertreter schon an 3n ≤ m. | nachgerechnet |
| §2, 14.3/15.3 haben θ ≥ 1 | trägt, bedingt | Ruht auf typ-4001 (14.2, 15.2), das nicht gegengelesen ist. | hergeleitet |
| §2, „Warum ich sie nicht ausschließe“ | trägt mit Korrektur | Die Begründung nach FA §9 (Lemma S braucht die 65) gilt für 14.3. Für 14.7, 14.8 gilt f₁ ≤ 1 ohne die 65 (§3.1) und f₂ ≤ 3 ohne die 60 (§3.2). Bei 15.9, 15.10 entsprechend vermutet; nicht nachgerechnet. | hergeleitet |
| §3 Quotientenlemma (Q) | trägt | Herleitung Schritt für Schritt nachvollzogen: A ⊗ W = Σ_t ℓ_t ⊗ R_t aus Straffheit, Projektion modulo U′, ℓ_c, ℓ_c″ erzeugen ℓ_t. In der markierten Form gilt dim(T_c mod A ⊗ U) ≤ r_c − ds_c, weil die markierten Endpunkttensoren in A ⊗ U liegen, und dim U′ ≤ w_T + w_c′ − w^T_c′, weil W^T ∩ W_c′ die markierten Werte der Farbe c′ enthält. | hergeleitet |
| §4 Aufbau des markierten Tests | trägt | Die Spannschranken (W_i + W_j + W^T = W; jede unmarkierte Stelle erhöht w_c um höchstens eins) habe ich nachvollzogen; ds_0 ≤ r_0 + 1 ist harmlos zu schwach. Die von `mark14.py` übernommenen Bedingungen habe ich nicht neu durchgesehen. | hergeleitet, übernommen |
| §§4–5, 7–8 Ergebnisse | trägt | `run.sh` neu laufen lassen (7 min 32 s): Gesamtausgabe zeichengleich bis auf die Zeile „exit 0“ am Ende der Originaldatei, alle vier `survivors-*.json` byte-gleich (`nachlauf-opus56.txt`). Die Summe 62 stimmt. | nachgerechnet |
| §6 Hilfssätze und drei Zwölferfälle | trägt | Sättigung, Ein Überschuss (höchstens ein neuer Punkt P*, dim G_{P*,c} ≤ 1, also gleicher Wert u*), Klassenpaar (modulo V₀ ist jede Klasse ℓ_a ⊗ ρ_b, Summe P* ⊗ u* ∈ T_c). Die Fälle (12,14,(8,8,9)), (12,14,(8,9,8)) bei (11,9,9) und (12,14,(9,8,8)) bei (12,8,9) habe ich an der Fano-Ebene von Hand nachvollzogen. Den offenen Fall γ begründet der Bericht richtig: Durch einen affinen Punkt geht je Punkt von {1,2,3} nur eine Gerade. | hergeleitet |
| §7 Vermutung zu α, β, γ | – | Vermutung, nicht beurteilt. | – |

Die Spalte „trägt“ bedeutet, dass ich keinen Fehler gefunden habe, und ist kein Status.

## 7. Korrekturen an der Lage

1. **θ = 0 von 14.3** (Auftrag; `lage-n2m.md` §3, Liste nach dem Baum, Punkt 5): kein eigener offener Fall. Er ist 14.2 (§0). Offen ist nur die Gegenlesung von typ-3000 und typ-4001. Hergeleitet.
2. **„Lemma S braucht R₂(13) = 65“:** gilt für 14.3, nicht für 14.7, 14.8 (§3.1) und nicht für den straffen Zweig (typ-3000 S1, übernommen). Hergeleitet.
3. **„Paarschranke π′ ≤ 3 neu zu rechnen“** (`lage-n2m.md` §3, Baum; FA §9): Bei 14.3 gilt π′ ≤ 3 + 2q − u − d_Ω ≤ 5, wie bei 13.3. Bei 14.7, 14.8 in der Basis mit d = 1 π′ ≤ 4. Nachgerechnet.
4. **E₁₁ und m = 14:** Bei 13 entfällt E₁₁, bei 14 kehrt es über die 55 (f₃, alle Profile) und über A₁₂ (f₂ bei 14.3) zurück, solange kein Atlas diese Nutzungen ersetzt. Hergeleitet.

# Teil 2: Plan

## 8. Reihenfolge

1. **Zuerst die billigen Gegenlesungen**, weil von ihnen abhängt, was überhaupt offen ist: typ-3000 und typ-4001 (14.1, 14.2 und damit θ = 0 von 14.3, (K5) bei 14). Dabei soll geklärt werden, ob S1 im straffen Zweig nur straffe Quotienten braucht (§3.3, vermutet).
2. **Dann die neuen Aussagen dieses Berichts** gegenlesen (Satz P′, Satz-P-Weg für n = 5, Paarzählung, Proben). Davon hängt ab, ob 14.7, 14.8 ohne die 65 angegangen werden können.
3. **Dann 14.7/14.8.** Vermutet ist das die leichtere Klasse: kleinerer π′-Bereich (≤ 4), u ≥ 1, ℰ mit Kokern, f₁ ≤ 1 und f₂ ≤ 3 ohne neue Rangeingänge.
4. **Parallel dazu ein 14er-Atlas** der Nutzungen von f₂ und f₃, wie Dots Atlas bei 13. Er entscheidet, ob m = 14 an E₁₁ hängt.
5. **Zuletzt 14.3, θ ≥ 1.** Das ist die schwerste Klasse: das 13.3-Gerüst mit null Spielraum in den Schlussbilanzen, dazu die Kernebene statt der Kerngeraden. Sie braucht die 65 (13.2-, 13.3-Teil) bei f₁.

## 9. Vorgeschlagene Aufträge (höchstens fünf)

1. **Gegenlesung typ-3000 und typ-4001 bei m = 14.** Positivliste: `chatgpt-typ-3000.md` mit `mark14.py` und Ausgabe, `chatgpt-typ-4001.md`, FA §§3–4, §9, `a10-a12/fable-beweisarchitektur.md` §§1–3, 7, `opus-moonshot-a13-f2.md` §4, `chatgpt-a13-restfall.md`. Frage zusätzlich: Braucht S1 bei j = 2, 3 die volle C₁₂-Kette und 55 oder nur straffe 59er/54er? Der Nebenbefund von opus56 §8 ist ein zweiter Weg für drei der vier Fortsetzungsschlüsse.
2. **Gegenlesung dieses Berichts, §§2–5.** Positivliste: dieser Bericht mit Ordner, SP §§1–2, FA §§3–4, 9, `chatgpt-straffe-kette-13-3.md` §2.1, `a10-a12/fable-beweisarchitektur.md` §8, `chatgpt-restprofile-9-11.md` §§0, 3. Kern: Satz P′ (§3.2) und die Folgerung f₁ ≤ 1 für n = 5 (§3.1).
3. **Klasse {14.7, 14.8}: Zweig θ ≥ 1 neu aufstellen.** FA §6 mit n = 5, Basis mit d = 1, π′ ≤ 4, u ∈ {1, 2}, k_H ∈ {13, 14}, f₁ ≤ 1, f₂ ≤ 3 aus §3 und dem Kokern von ℰ. Ziel: Ausschluss oder ein genau benannter Rest. Dazu: Hat jedes Schema der Klasse eine Basis mit d = 1?
4. **14er-Atlas für f₂ und f₃.** Wie `chatgpt-13-3-ohne-fuenfundfuenfzig.md` bei 13: Wo im 14er-Gerüst werden f₂ ≤ 3 und f₃ ≤ 5 tatsächlich gebraucht, und lassen sie sich durch Satz P′, B-040 und profilweise Ausschlüsse (C₁₂) ersetzen? Ergebnis: Hängt m = 14 an E₁₁?
5. **14.3, θ ≥ 1: Register und die fehlende Einheit.** Das 13.3-Register mit den Zahlen von 14 (§4.2). Gesucht ist die zusätzliche Einheit für die beiden Schlussbilanzen (§5): Kernebene K mit f(K) ≤ 3, ker F ≥ 3, eine Normalenschranke über 11 bei dim X = 14. Erst nach den Aufträgen 1 und 4.

# Anhang

## 10. Programme, Rechenblöcke, Verbrauch

**Dateien** in `erkundung/char2-allgemein/opus-m14-f2-lage/`:

| Datei | Inhalt |
|---|---|
| `profile.py`, `profile.out` | DIM-Liste und Filter m = 9 … 15, Abgleich mit der Quelle, Klassen, k_H, Lemma D, Quotientenlisten (§2, §3.1) |
| `adm.py`, `adm.out`; `adm-j3.out`, `adm-j3.zeit` | Adm(S) für Linien und Ebenen, `--j3` für j = 3 (§3.2, §3.3) |
| `bilanz.py`, `bilanz.out` | Lemma-S-Tafel, Paarzählung, Proben (§§3–5) |
| `nachlauf-opus56.txt` | Ergebnis des Nachlaufs von opus56 (§6) |
| `run.sh` | ruft `profile.py`, `bilanz.py`, `adm.py` auf; `--j3` getrennt (40 s) |

**Rechenblöcke (alle unter 30 Minuten).** (1) `profile.py` mit Abgleich, unter einer Sekunde; (2) `adm.py`, Linien und Ebenen, einige Sekunden; (3) `adm.py --j3`, 40 s; (4) `bilanz.py`, unter einer Sekunde, einmal korrigiert (S24-Zeile gab zuerst eine falsche Rangschranke aus); (5) Nachlauf von opus56 `run.sh` in einer Kopie im Arbeitsverzeichnis, 7 min 32 s. Dazu Kurzläufe zur Syntaxprüfung.

**Weitere Angaben.** Keine Subagenten, keine Fremdmodell-Anfragen. Gescheiterte Ansätze: Satz P′ bei j = 3 (§3.3) und die wörtliche Übertragung von Normalenpreis, S24 und K3 auf n = 5 (§4.3). Beide stehen hier mit Grund; eine eigene Datei in `versuche/` habe ich nicht angelegt, weil der Auftrag genau eine Datei mit Ordner verlangt.

## 11. Gelesen, Offenlegung

**Gelesen:** `CLAUDE.md`; `versuche/README.md`, `V-M1415-moonshot-restprofile.md`, `V-M13-beweisarchitektur.md`; der Auftrag; `lage-n2m.md`; `begleitchat-lesenotiz-werkzeuge.md`; `stand.yml` (Einträge f2-restlisten-m12-15, f2-typ-3000, f2-typ-4001, f2-frobenius-koszul-2g); `char2-allgemein/opus56-moonshot-m14-m15.md` ganz, mit Programmen; `chatgpt-f2-kubik-m12-15.md` mit `restlisten.py`; `chatgpt-typ-3000.md` §§1–5; `chatgpt-typ-4001.md` §1; `chatgpt-restprofile-9-11.md` §§0, 1, 3; `a10-a12/fable-beweisarchitektur.md` §8; `a10-a12/begleitchat-lesenotiz.md` (Stellen zu A₁₂); in `moonshots/3213-fanokern/`: `fable-beweisarchitektur-m13.md` ganz, `chatgpt-13-3-punktdirektheit.md` §§0–3, `chatgpt-13-3-ohne-fuenfundfuenfzig.md` §§1, 2.1–2.3, 6, `opus-gegenlesung-register-und-lemma-d.md`, `opus-13-3-pi-drei-quotient.md` §§0–6, `chatgpt-gegenlesung-13-3-pi-drei-null-null-eins.md` §3, `chatgpt-13-3-pi-drei.md` §3.3, `chatgpt-straffe-kette-13-3.md` §§2.1–2.2, `gegenlesung-13-3-pi-drei-kern.md` (Stellen zum Normalenpreis), `begleitchat-lesenotiz.md` (Schlussteil). Von `PROTOKOLL.md` nur die Überschriften, von `STATUS.md` den Kopf, von `LOG.md` den Schluss.

**Offenlegung.** Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Alle übernommenen Eingänge sind Texte ohne Status unter `erkundung/`; die Ergebnisse dieses Berichts hängen an ihnen, insbesondere an Satz P, typ-3000, typ-4001 und dem C₁₂-Ausschluss.
