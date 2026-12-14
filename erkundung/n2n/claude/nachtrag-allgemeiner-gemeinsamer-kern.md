Außerhalb der Stufen, ungeprüft, kein Status.

# Nachtrag: Gegenlesung und Rechenprobe zu `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`

Gegenstand ist der Beweisvorschlag (ChatGPT) für R_K(⟨n,2,n⟩) ≥ n² + 3n − 2 für alle n ≥ 5. Gegengelesen habe ich nur die Unterschiede zum Fall n = 5. Den Fall n = 5 selbst behandelt mein Bericht `erkundung/n2n/claude/gegenlesung-525-gemeinsamer-kern.md`, der auf dem Zweig von PR #1116 liegt und noch nicht auf `main` ist.

**Lesestand.** `main` auf Commit `9d96d6e`. Gelesen habe ich nur `CLAUDE.md`, den Gegenstand und erneut Yang, arXiv:2609.14393v3, Lemma 11 und 13. Nicht gelesen habe ich `PROTOKOLL.md`, `STATUS.md`, `LOG.md` und die Dateien `begleitchat-lesenotiz-*.md`. Aus dem Projektgedächtnis wurde mir nichts eingeblendet.

**Kurzfassung.** Alle fünf benannten Unterschiede tragen. Ich habe keinen Fehler und keine Lücke gefunden. Der Vorschlag benutzt nirgends stillschweigend n = 5. Das einzige n-abhängige Schwellenargument ist n − 5 ≥ 0 in (5), und das steht offen da. Die Rechenprobe für n = 6 mit 57 Produkten gelingt in den Charakteristiken 0, 2 und 3. Charakteristik 3 ging ohne Suche, weil die Konstruktion über GF(3¹³) funktioniert. Alle verlangten Ungleichungen halten.

Bezeichnungen wie im Gegenstand: d = n − 1, r = n² + 3n − 3, dim ker W = 3n − 3, dim Q = 2n − 3.

---

## 1. Die Unterschiede zu n = 5

### 1.1 Allgemeine Sternformel dim H(Γ) = (n−2)ρ + δ, also (2): trägt

Auf Γ ist H(c) = (Σ_{j=2}^{d} F_j u_j, −F₁u₂, …, −F₁u_d), denn für i, j ≥ 2 ist c_ij = 0.
- Die Projektion auf die hinteren n − 2 Komponenten hat das Bild I^{n−2}.
- Ihr Kern in H(Γ) besteht aus den Tupeln (s, 0, …, 0) mit s ∈ Σ_{j≥2} F_j(N).

Der Hinweis des Gegenstands ist richtig und wichtig: δ wird in Q gemessen, nicht in Q/I. Nur so bedeutet δ = 0, dass F_j(N) = 0. Die Rechenprobe (§2) und der synthetische Test mit δ > 0 (§2.3) bestätigen (2) exakt.

Auch die übrigen Schritte von §1.3 stimmen allgemein:
- 𝒯H und H̄ haben dasselbe Bild, denn jede alternierende Restmatrix lässt sich durch Nullen in erster Zeile und Spalte ergänzen.
- H(Γ) liegt im Kern von 𝒯.
- rk L̄ = l − ρ, weil I ⊆ im L.

### 1.2 Lemma 11 für n − 2 Komponenten, einschließlich der Skizze in §1.3: trägt

Die Skizze habe ich nachgerechnet. Aus C_{i,:} + C'_{i+1,:} = 0 folgt c'_{i+1,j} = −c_ij. Aus derselben Gleichung für die Zeile j − 1 folgt c'_{j,i+1} = −c_{j−1,i+1}. Mit der Antisymmetrie von C' und C ergibt sich daraus
c_ij = −c_{j−1,i+1} = c_{i+1,j−1}   für 1 ≤ i < j ≤ k.
Die Indizes liegen dabei im zulässigen Bereich: i ≤ k − 1 und 1 ≤ j − 1 ≤ k − 1.

Daraus folgt C = 0 durch Induktion über den Abstand j − i in Zweierschritten:
- Abstand 1: c_{i,i+1} = −c'_{i+1,i+1} = 0.
- Abstand 2: c_{i,i+2} = c_{i+1,i+1} = 0.

Dann ist c'_{i+1,j} = 0. Die erste Zeile von C' verschwindet wegen der Antisymmetrie, also ist auch C' = 0. Die Dimensionen stimmen: beide Seiten haben k(k−1)·dim U. Die Halbierung steht nur in einer Ungleichung zwischen ganzen Zahlen; das Argument gilt in jeder Charakteristik.

Die Rechenprobe bestätigt, dass μ für k = 2 bis 7 über GF(2), GF(3) und GF(1000003) bijektiv ist (`synthetisch-n-ausgabe.txt`). Bei skalaren Einträgen genügt das, denn der Fall mit Einträgen in U ist eine direkte Summe von dim U Kopien. Angewandt mit k = n − 2 ergibt sich (3): rk H̄ ≥ ((n−3)/2)·(l − ρ).

### 1.3 Umformung (4) und Gleichheitsfolgerung (5): trägt

**(4):**
- (n−2)ρ + ((n−3)/2)(l − ρ) = ((n−1)/2)ρ + ((n−3)/2)l.
- Also h − l ≥ ((n−1)/2)ρ + ((n−5)/2)l + δ = (n−3)ρ + δ + ((n−5)/2)(l − ρ).

Beide Umformungen habe ich ausmultipliziert. Für n = 5 ist das genau (3) der 525-Datei.

**(5):** Zusammen mit (1), also h − l ≤ (n−1)(n−3), ergibt sich
0 ≥ (n−3)(ρ − (n−1)) + δ + ((n−5)/2)(l − ρ).

Alle drei Summanden sind nichtnegativ:
- **erster Summand:** n − 3 > 0, und ρ ≥ n − 1 nach Lemma 14. Die eigene Kontrolle des Gegenstands in §1.2 trägt: J ∩ Ψ(x,Y) ⊆ {Elemente von J, die auf den gewählten n − 1 Koordinaten verschwinden}, und dieser Raum hat die Dimension 1.
- **zweiter Summand:** δ ist eine Dimension.
- **dritter Summand:** n − 5 ≥ 0 gilt genau ab n = 5, und l ≥ ρ, weil im F₁ ⊆ im L.

Also gilt ρ = n − 1, δ = 0, dim N = 1, für n ≥ 6 zusätzlich l = ρ, und N ist gemeinsamer Kern. Die Tabelle im Gegenstand stimmt: h = l + (n−1)(n−3) = (n−1)(n−2) und dim P = 2n − 1.

### 1.4 Ohne (SN-R): die einseitige Normalisierung reicht

Ich habe jede Stelle des Gegenstands durchgesehen, an der die 525-Datei (SN-R) oder y₀ heranzog. Überall genügen (SN-L) und die Nicht-Null-Eigenschaft der Formen b_t:

| Gebraucht wird | woher |
|---|---|
| Yangs Lemma 10 und Gl. (1) | nur D(e₀₀) invertierbar, also a(x₀) mit vollem Träger, und f₀ injektiv |
| b injektiv | direkt: b(y) = 0 heißt A·(vyᵀ) = 0 für alle A, also y = 0 |
| Lemma 14, ρ ≥ n − 1 | Korollar 7 = (SN-L) |
| x ↦ Ψ(x, y_*) injektiv in (7) | (SN-L) mit B = v y_*ᵀ ≠ 0 |
| b(y_*) hat vollen Träger, μ_t ≠ 0 | J hat vollen Träger, weil a(x₀)_t ≠ 0 und b_t keine Nullform ist (z transzendent, β_t ≠ 0) |
| a injektiv, A_t spannen Fⁿ (Charakteristik 2) | direkt wie bei b, oder aus (SN-L) |

(SN-R) und y₀ kamen in der 525-Datei nur in §1.1 und im entbehrlichen Abschnitt §3.3 vor. Der Wegfall ist richtig. Die Begründung von (SN-L) im Gegenstand ist die vollständige Fassung des Trägerarguments: Die innere Zeile q lässt sich sogar in K² wählen. Damit entfällt die Lücke, die ich in der 525-Gegenlesung zu (SN-R) benannt hatte.

### 1.5 Quadrikenschluss mit n(n+1)/2 > 3n − 3: trägt

n(n+1)/2 − (3n − 3) = (n² − 5n + 6)/2 = (n−2)(n−3)/2 > 0 für n ≥ 4.

Das Bild von q ↦ (μ_t q(A_t))_t liegt in P ⊆ ker W, und dim ker W = 3n − 3. (9) und (12) sind dimensionsfrei; die Vorzeichen sind dieselben wie bei n = 5. Auch der Schluss in Charakteristik 2 (Additivität, Spann der A_t) ist dimensionsfrei. In der Rechenprobe gilt (9) exakt für n = 6, über ℚ und über GF(2³¹).

**Die Zählung ist scharf.** Bei der Konstruktion mit (3n² + n)/2 Produkten ist dim Q = (n² − n)/2. Im Probelauf ist l = dim Q, also dim P = n + l = n(n+1)/2 = dim ker W. Für n = 6 heißt das: die Abbildung auf die Quadriken hat den Rang 21 und den Kern 0, obwohl (S) gilt. Allgemein gilt: Wenn (S) an einem generischen Punkt gilt, schließt §2.3/§2.4 jede Länge r < (3n² + n)/2 aus. Diese Grenze ist die Hopcroft–Kerr-Zahl. Für den Schluss wird das nicht gebraucht; es ist nur eine Plausibilitätsbeobachtung.

### 1.6 Wo wird doch n = 5 benutzt?

Nirgends stillschweigend. Ich habe jeden Schritt gegen die Tabelle in §3 des Gegenstands abgeglichen. Für die Schritte, die von n abhängen, gilt:
- **(A):** Yangs Satz 2 gilt für m ≥ n ≥ 4.
- **(B), (C) und (1):** allgemein in n ausgerechnet.
- **Lemma 14:** braucht nur m = n ≥ n − 1.
- **Lemma 11 mit k = n − 2:** allgemein; siehe 1.2.
- **Nichtnegativität in (5):** braucht n ≥ 5; offen ausgewiesen.
- **(7):** braucht m = n, also dim X = dim J. Das ist offen ausgewiesen und der Grund, warum der Beweis nur für quadratische Formate gilt.
- **(10):** gilt ab n = 4.

Die Anmerkung aus der 525-Gegenlesung überträgt sich: Yangs Satz 2 wird nur gebraucht, um kürzere Zerlegungen und Nullfaktoren auszuschließen. Dieselbe Kette leistet das selbst. Für eine minimale Zerlegung der Länge r' < n² + 3n − 3 liefert (1) die Ungleichung h − l ≤ (n−1)(r' − n² − 2n) < (n−1)(n−3), und das widerspricht (4) mit ρ ≥ n − 1. Von Yang braucht der Vorschlag also nur Lemma 6 und Korollar 7 sowie Lemma 10 mit Gl. (1).

Eine kleine Anmerkung: Im Abschnitt „Rechteck“ ist der Hinweis richtig, dass dim J = m > n die Gleichung (7) verhindert. Das gehört nicht zum Auftrag und wurde nicht weiter geprüft.

---

## 2. Rechenprobe für n = 6

Die Skripte liegen in `nachtrag-allgemein/`. Gerechnet wird exakt, in Python 3 ohne Zusatzpakete. Jeder Lauf brauchte nur wenige Minuten.

Ein Teil der Dateien sind Kopien vom Zweig von PR #1116, damit dieser Zweig für sich läuft:
- `felder.py`, ergänzt um GF(3^k);
- `verfahren_nn.py`, die verallgemeinerte Konstruktion;
- `symmetrie_n.py`, auf allgemeines n umgestellt.

### 2.1 Das Verfahren mit 57 Produkten

Die Konstruktion aus der 525-Rechenprobe hat für allgemeines n die Länge 2n + 3·n(n−1)/2 = (3n² + n)/2, für n = 6 also 57. Sie braucht n paarweise verschiedene Werte a_i, also einen Körper mit mindestens n Elementen. Die Zerlegungsidentität ist für den ganzen Tensor exakt verifiziert:

| Körper | Werte a_i |
|---|---|
| ℚ | 0, …, 5 |
| GF(1000003) | 0, …, 5 |
| GF(7) | 0, …, 5 |
| GF(2³¹) | 0, 1, x, x+1, x², x²+1 |
| GF(3¹³) | 0, 1, 2, x, x+1, x+2 |

Charakteristik 3 brauchte keine Suche: Schon GF(9) hat genug Elemente, gerechnet wurde in GF(3¹³), damit der Zufallspunkt z generisch ist. Ein Verfahren mit Koeffizienten im Primkörper GF(2) oder GF(3) ist das nicht.

### 2.2 Zahlen am zufälligen inneren Punkt (`rechenprobe_n.py`, `lauf_n6.py`)

Je Körper gab es zwei Läufe mit verschiedenen Zufallswerten, über ℚ, GF(1000003), GF(2³¹) und GF(3¹³). Alle acht Läufe lieferten dieselben Zahlen:

| r | dim ker W | dim J | dim Q | l | h | ρ | dim N | δ | dim H(Γ) | rk L̄ | rk H̄ | rk Φ | gem. Kern |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 57 | 21 | 6 | 15 | 15 | 40 | 5 | 1 | 0 | 20 | 10 | 20 | 70 | 1 |

Die verlangten Ungleichungen, alle wahr:
- **(1):** (n−1)n + h ≤ l + (n−1)·dim Q, also 70 ≤ 90. Gleichwertig: h − l = 25 ≤ (n−1)(r − (n+2)n) = 45.
- **(2):** dim H(Γ) = (n−2)ρ + δ, also 20 = 4·5 + 0.
- **(4):** 2(h − l) ≥ 2(n−3)ρ + 2δ + (n−5)(l − ρ), also 50 ≥ 30 + 0 + 10.

Zusätzlich, ebenfalls alle wahr:
- **Lemma 10:** rk Φ = (n−1)n + h = 70.
- **Lemma 14:** ρ ≥ 5.
- **rk L̄ = l − ρ**, also 10 = 15 − 5.
- **rk 𝒯(H) = rk H̄.**
- **(3):** 2 rk H̄ ≥ (n−3)(l − ρ), also 40 ≥ 30.
- **h ≥ dim H(Γ) + rk H̄**, also 40 ≥ 40.
- **Lemma 11 mit d = n − 1:** 2h ≥ (n−2)l, also 80 ≥ 60.
- **Weiteres:** (8), H(Γ) ⊆ im H, l und h ändern sich beim Basiswechsel nicht, a und b sind injektiv.

Rohdaten: `rechenprobe-n6-ausgabe.txt`.

### 2.3 Gemeinsamer Kern bei n = 6 (`symmetrie_n.py`, `lauf_sym_n6.py`)

Das Verfahren hat auch bei n = 6 einen eindimensionalen gemeinsamen Kern. Daran habe ich mit dualen Zahlen z + ε nachgerechnet, über ℚ und über GF(2³¹):
- (7) Ψ(X, y_*) = J gilt.
- (S) gilt bis zur ersten Ordnung in ε.
- μ_t ≠ 0 für alle t, und E ist invertierbar.
- (9) gilt mit dem Vorzeichen des Gegenstands.
- Die Abbildung auf die Quadriken hat den Rang 21 = n(n+1)/2, ihr Kern ist 0; siehe 1.5.

Rohdaten: `symmetrie-n6-ausgabe.txt`.

### 2.4 Synthetischer Test mit δ > 0 (`synthetisch_n.py`)

Im Verfahren ist δ = 0. Deshalb habe ich (2), rk L̄ = l − ρ, (3) für n − 2 Komponenten, h ≥ dim H(Γ) + rk H̄ und (4) zusätzlich an zufälligen Abbildungen F₁ … F_{n−1} niedrigen Rangs getestet, mit ρ := rk F₁. Getestet wurden n = 6 und n = 7 über GF(2), GF(3), GF(1000003) und GF(2³¹), je 60 Versuche. Alle Prüfungen gelten, und in allen beobachteten Profilen ist δ > 0. Rohdaten: `synthetisch-n-ausgabe.txt`.

### 2.5 Grenzen der Probe

Die Probe ist eine Positivkontrolle, kein Beweis.
- Der Punkt ist ein zufälliges Körperelement, nicht transzendent.
- Ein Verfahren der Länge n² + 3n − 3 existiert nicht als Testobjekt; den Gleichheitsfall (5) kann die Probe deshalb nur an der Algebra prüfen, nicht an einem Beispiel.

---

## Gesamturteil

| Unterschied | Urteil |
|---|---|
| Sternformel (2) für n − 2 freie Einträge | trägt |
| Lemma 11 für n − 2 Komponenten, Skizze in §1.3 | trägt (Skizze vollständig nachgerechnet) |
| Umformung (4), Gleichheit (5), drei nichtnegative Summanden | trägt (n ≥ 5 offen benutzt) |
| Wegfall von (SN-R) | trägt (jede Verwendungsstelle durchgesehen) |
| Quadrikenschluss n(n+1)/2 > 3n − 3 | trägt |

Ich habe weder einen Fehler noch eine Lücke gefunden. Ein verdeckter Gebrauch von n = 5 kommt nicht vor. Nach meiner Gegenlesung trägt der Schluss auf R_K(⟨n,2,n⟩) ≥ n² + 3n − 2 für alle n ≥ 5 unter denselben Voraussetzungen wie im Fall n = 5, nämlich dass Yangs Lemma 6, Korollar 7 und Lemma 10 tragen. Für n = 6 ergäbe sich mit dem Verfahren aus 2.1 das Intervall 52 bis 57. Den Status setze ich nicht.

## Dateien in `nachtrag-allgemein/`

| Datei | Inhalt |
|---|---|
| `felder.py` | exakte Körper, darunter neu GF(3^k), duale Zahlen, Gauß-Elimination |
| `verfahren_nn.py` | Konstruktion mit (3n² + n)/2 Produkten, Zerlegungsprüfung |
| `rechenprobe_n.py`, `lauf_n6.py` | Invarianten und Ungleichungen am Zufallspunkt, n = 6 |
| `symmetrie_n.py`, `lauf_sym_n6.py` | (7), (S), (9) und der Quadrikenrang für n = 6 |
| `synthetisch_n.py` | Bijektivität von μ für k ≤ 7 und Zufallstest der Kette mit δ > 0 |
| `*-ausgabe.txt` | Rohausgaben |

Aufruf aus `nachtrag-allgemein/`: `python3 lauf_n6.py`, `python3 lauf_sym_n6.py`, `python3 synthetisch_n.py`.
