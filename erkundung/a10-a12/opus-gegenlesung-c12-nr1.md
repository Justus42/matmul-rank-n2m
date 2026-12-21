Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Ausschluss von C₁₂ Nr. 1 über F₂ (Dot, vier Berichte)

Claude Code (Opus), Auftrag `opus-gegenlesung-c12-nr1`. Lesestand: `185ac47` (erster Commit auf `main` mit dem Auftrag); gelesen auf `01f5395`. Die Gegenprüfer mit ihren Ausgaben liegen in [`opus-gegenlesung-c12-nr1/`](opus-gegenlesung-c12-nr1/).

Verbrauch: sieben Rechenblöcke, jeder unter einer Minute. Keine Subagenten, keine Fremdmodell-Anfragen. `versuche/` enthält zu diesem Gegenstand keinen Eintrag.

## Teil 1: Urteil

### Gesamturteil

Der Ausschluss von Nr. 1 über F₂ **trägt mit Präzisierungen**, unter den ausdrücklich übernommenen Rahmeneingängen. Ich habe keinen falschen Schritt und keine Lücke im Beweisgang gefunden. Alle Programme reproduzieren ihre Zahlen. Die vier Ausgabedateien des Restberichts stimmen bytegleich mit den Prüfsummen in `SHA256SUMS` überein. Unabhängig nachgerechnet habe ich vier Stellen: den Dreirahmen-Test, den Gradfilter, den Geradenschritt von `projection.cpp` und das Rangbudget. Für das Rangbudget habe ich alle neun Muster direkt gerechnet, ohne Symmetriereduktion. Allein von einem Programm getragen bleibt nur die vorgelagerte Seed-Aufzählung von `projection.cpp`; sie liefert die Kandidatenlisten. Die Fallabdeckung von Nr. 1 ist:

| Zweig | Grad 1 | höherer Grad |
|---|---|---|
| zwei Einzelatome, gleiche Nullfarbe | `L₀=L`: Helium A1c; `L₀≠L`: ≤2 Rahmen Bericht 2, drei Rahmen Bericht 3 | Helium A1e (Senkung auf Grad 1) |
| zwei Einzelatome, verschiedene Nullfarben | Bericht 2 (höchstens zwei Kandidatenrahmen je Gerade) | Bericht 4 §2 (Gradfilter) |
| Dreier + Einzel, Dreier + Dreier | Bericht 4 §§3–4 | Bericht 4 §2 (Gradfilter) |

### Einzelurteile

| Nr. | Schritt | Urteil |
|---|---|---|
| U1 | Bericht 2 §1: Rücknahme der p-Relation aus `chatgpt-c12-l0-reste.md` §3 | trägt |
| U2 | Bericht 2 §2: höchstens zwei aktive Rahmen, nur q-Moment | trägt |
| U3 | gleiches Gewicht in beiden Momenten (Bericht 3 §1, Bericht 4 §1, (M)) | trägt mit Präzisierung |
| U4 | `ℓ_z ∈ H` und `h_t = ℓ_z(η_t)` (Bericht 3 §2) | trägt mit Präzisierung |
| U5 | Bericht 3 §3: Rang drei mit H-Skalarzeile, Schluss | trägt |
| U6 | Bericht 4 §2: Gradfilter aus beiden rohen Fehlern, Schluss auf Grad eins | trägt mit Präzisierung |
| U7 | Bericht 4 §3: Ausnahmegerade `L`, Einrahmenfall, Vierrahmenform | trägt mit Präzisierung |
| U8 | Bericht 4 §4: Rangbudget `s − 4` der binären H-Kanäle mit (4) | trägt mit Präzisierung |
| U9 | Programme: Übereinstimmung mit dem Text, Vollständigkeit | trägt mit Präzisierung |
| U10 | Heliums Gegenlesung A1a–A1e | trägt; A1d ist durch U5 geschlossen |

### U1. Rücknahme der p-Relation — trägt

**Hergeleitet.** Aus `a_iF ⊥ Z₄` und `J = HP₁` folgt nur `Σ c_t ℓ(q_t) = 0` für alle rechten Koordinaten ℓ, also `Σ c_t q_t = 0`. Für die p-Zeilen müsste `c` zusätzlich die Auswertungen `ℓ(p_t)` annullieren. Diese liegen nicht in `J`. Bericht 2 zieht den Schritt zu Recht zurück. Heliums Befund A1d („Lücke") war richtig. Präzisierung zu A1d: Die dort als nicht vorhanden bezeichnete Datei `chatgpt-c12-l0-reste.md` liegt auf dem Lesestand vor. Ihr §3 enthält genau den beanstandeten Übergang.

### U2. Höchstens zwei aktive Rahmen — trägt

**Hergeleitet.** Pro Rahmen ist das projizierte Rohpaar eindeutig, ebenso `d` und `η̄`. Inaktive Produkte projizieren auf `L₀ ≠ L` zu null. Damit ist `Σ_σ u_σ v_σ(z) = 0` korrekt. Bei ein oder zwei Kandidatenrahmen mit unabhängigen `v_σ` folgt `u_σ = 0`. Dann liefert jeder der mindestens vier Rahmen ein Nichtnullelement seines `G_σ ⊆ ker M`: entweder ein inaktives Produkt oder die Differenz zweier aktiver Hebungen. Das widerspricht `dim ker M = 3`. **Nachgerechnet (eigener Prüfer [`dreier.py`](opus-gegenlesung-c12-nr1/dreier.py)):** 72/360/216 Listen mit 1/2/3 Rahmen. Bei verschiedenen Nullfarben sind es 72/144/0 Listen, bei gleicher Nullfarbe 0/216/216. Alle Zweierlisten haben q-Rang 2, alle Dreierlisten q-Rang 2. `(d, η̄)` ist für jedes gelistete Rohpaar eindeutig.

### U3. Gleiches Gewicht in beiden Momenten — trägt mit Präzisierung

**Hergeleitet.** Schreibe allgemein `a_t = ν_t A_t`, `q_t = μ_t Q_t` und `(a×b)_t = ρ_t N`. `h_t` ist durch `T_h(q_t) = a_t h_t` definiert, also gilt `T_h(Q_t) = A_t h'_t` mit `h'_t = h_t ν_t/μ_t`. Der erste Moment gibt über `J = HP₁` das Gewicht `F_t ρ_t μ_t` an `Q_t`. Der zweite Moment `λ⁻¹F ⊥ Z₄` gibt `F_t ρ_t λ_t⁻¹ μ_t/ν_t` an `h'_t`. Beide Gewichte sind **genau dann gleich, wenn `ν_t = λ_t⁻¹`**, also `a = A/λ` mit demselben `λ` wie in `λ⁻¹Z₄ ⊆ HP₃`. Genau das ist Astras Festlegung (§2: „λ die Normalisierung mit a=X/λ"; §6: `Σ F_t h_t/λ_t³ = 0`). Beide Berichte verwenden `a = A/λ`. Damit trägt (M).

**Präzisierung.** Bericht 3 normiert `q = λ⁻¹Q` (Gewicht `w = F/λ³` an `(Q, h)`). Bericht 4 normiert `q = λQ` (Gewicht `ω = F/λ` an `(Q, ĥ)`, `ĥ = h/λ²`). Beide Normierungen gehen durch eine stellenweise Eichung `q ↦ λ²q` ineinander über; `h`, `H`, `C` und `F` transformieren dabei mit. Die beiden Gewichtssysteme sind dann identisch (`F₄/λ = F₃/λ³`, `ĥ = h₃`). Das sollte einmal ausdrücklich stehen: Die Gleichgewichtung hängt nur an der linken Normierung, nicht an der Wahl der q-Normierung.

### U4. `ℓ_z ∈ H` und `h_t = ℓ_z(η_t)` — trägt mit Präzisierung

**Hergeleitet.** Nach dem gemeinsamen Lift §1 annulliert `H` die Labellinie `x + zy`. Beide Räume haben Dimension vier in `K⁵`, also ist `H = (x+zy)^⊥`. `ℓ_z` mit `ℓ_z(x) = z`, `ℓ_z(y) = 1` und `ℓ_z|ker M = 0` ist wohldefiniert, wenn `Λ = ker M ⊕ ⟨x, y⟩` gilt, also bei unabhängigen `x̄, ȳ`. Es gilt `ℓ_z(x+zy) = 0`, also `ℓ_z ∈ H`. Mit (2) folgt `T_{ℓ_z}(Q_t) = A_t ℓ_z(η_t)`, also `h_t = ℓ_z(η_t)`, auch für inaktive Stellen (dort null).

**Präzisierung.** Die Unabhängigkeit von `x̄, ȳ` gilt nicht für alle 216 Treffer von `zwei.cpp`. In 432 der 648 Geraden-Datensätze (je 144 mit `x̄ = 0`, `ȳ = 0` und `x̄ = ȳ`; eigener Auszug, siehe `run.sh`) sind sie abhängig. Sie gilt aber in allen 216 Dreierlisten. Der Prüfer bricht dort per Assertion ab, und [`dreier.py`](opus-gegenlesung-c12-nr1/dreier.py) prüft es erneut. Nur dort wird `ℓ_z` gebraucht. Der Satz in Bericht 3 §1 („Die Bilder x̄, ȳ … sind dort unabhängig") ist also auf die Dreierlisten zu beschränken. Bericht 4 behandelt den abhängigen Fall richtig mit einer binären Form, die `x̄ + zȳ` annulliert.

### U5. Dreirahmen-Test — trägt

**Nachgerechnet (eigener Prüfer).** Für alle 216 Dreierlisten hat die erweiterte Spalte `(Q̄, ℓ_z(η̄))` Rang drei über `F₂(z)`. Mein Prüfer rekonstruiert `η̄` und `ℓ_z` selbst und rechnet die Ränge mit einem anderen Verfahren als der Dot-Prüfer (siehe U9). **Hergeleitet.** Aus Rang drei folgt `u_σ = 0` für alle drei Rahmen. Ein Rahmen mit genau einer aktiven und keiner inaktiven Stelle hätte `u_σ = w_t ≠ 0`. Also liefert jeder der mindestens vier Rahmen eine eigene `G_σ`-Richtung, und das sind zu viele für `dim ker M = 3`. Der Schluss ist vollständig.

### U6. Gradfilter — trägt mit Präzisierung

**Hergeleitet.** Bedingung (1) ist für eine Ω-Stelle binär-linear in den Koeffizientenpaaren von `(G₁, G₂)`. Die rechte Seite ist die Skalarerweiterung des binären Raums `{(α×e, β×e)}`. Also gilt (1) für jedes Element des binären Spanns `D` ✓. Auch der Trägerfilter ist richtig: Jede nichtnullige binäre Kombination der Atom-Lifts ist ein Nichtnullvektor in `S`. Spannen die linken Faktoren auf ihrem Träger nicht ganz `K³` auf, so hätte er einen linearen Annullator. Weil die Rahmenmenge eine Obermenge des wirklichen Trägers ist, ist der Filter notwendig. Die Normalisierungen (Farben `10, 01`; Einzelfarbe `10` beim Dreier, dessen Farbmenge unter `GL₂` invariant ist; gleiche bzw. verschiedene Punkte) sind zulässig.

**Nachgerechnet (eigener Prüfer [`gradfilter.py`](opus-gegenlesung-c12-nr1/gradfilter.py), ohne `indep`-Vorfilter).** Ich habe dieselben Zahlen wie `local.py` erhalten: 6/8 Räume der Dimension eins, keiner höher, für alle drei Atomtypen. Höhere Räume fallen also schon am Trägerfilter, nicht erst am Vorfilter.

**Präzisierung.** Der Schritt von `T mod H₀ = κ(z)(T₀ + zT₁)` zu „κ konstant" braucht erst `κ ∈ F₂[z]`. Das folgt aus `gcd(z v, v) = 1` wie in Heliums Präzisierung zu A1e. Bericht 4 sagt das nicht ausdrücklich. Danach folgt Grad eins aus der Primitivität.

### U7. Ausnahmegerade, Einrahmenfall, Vierrahmenform — trägt mit Präzisierung

**Hergeleitet.** *Ausnahmegerade.* Hier sind alle Stellen inaktiv. Ihre Labels liegen in `ker M + ⟨A⟩`, und die Summe `Σ ω η` liegt nach dem Labelmoment in `K(x+zy)`. Weil `M(x+zy)` regulär ist, schneiden sich beide trivial. Direktheit trennt dann rahmenweise, und es folgt ein Widerspruch ✓ (wie Helium A1c). *Einrahmenfall.* Der Schluss `Σωd ∥ A_σ`, `g_σ ∈ ker M_K` und die Zerlegung nach den drei Kernrichtungen trägt. Dabei sind `A_σ` und `A_{σ'}` für verschiedene geordnete Rahmen projektiv verschieden. **Präzisierung:** „mindestens einer der drei anderen Rahmen kommt einzeln vor" folgt aus der Zählung `2 + 3·2 = 8 > 7`. Eine solche einzelne Stelle muss inaktiv sein, weil ein einzelnes aktives Produkt ein Aggregat ungleich null hätte. Beides sollte im Text stehen.

**Nachgerechnet (eigener Prüfer [`geraden.py`](opus-gegenlesung-c12-nr1/geraden.py)).** Eingabe sind alle Kandidatenlisten je Gerade, die `projection.cpp` nach seinen Seed-Filtern bildet. Das sind 198 verschiedene Listen. Für diese Listen habe ich alle Teilmengen getestet, deren projizierte Momentenspalten eine Abhängigkeit mit lauter Nichtnullkoeffizienten zulassen. Dabei habe ich **ohne** den Kapazitäts- und Ausgabefilter von `projection.cpp` gerechnet. Ergebnis: Es kommen nur Einrahmen-Abhängigkeiten vor, mit Rang eins und zwei oder drei Kandidaten auf demselben Rahmen. Sonst gibt es nur die Vierrahmenform mit vier Kandidaten und Rang drei, je neun Listen pro Atomtyp. Die Assertion `frames.size()==4 && used==4 && r0==3 && k==4` hängt also nicht am Kapazitätsfilter. Auch `(d, η̄)` ist für jeden Kandidaten eindeutig.

### U8. Rangbudget der binären H-Kanäle — trägt mit Präzisierung

**Hergeleitet.** `Z₄` verschwindet auf `Y`, weil dort `a × b = 0` gilt, und hat auf den 15 Ω-Stellen Rang 12. Also ist `dim (Z₄|_Ω)^⊥ = 3`. Auf `I = supp ω ⊆ L₀` ist `Z₄|_I` bis auf Diagonalskalierung gleich `H|_I`. Die Nullität der rohen H-Matrix auf `I` ist darum höchstens drei. Mindestens drei ist sie wegen `ω, A₀ω, A₁ω` aus (M). Dass `(1, A)` auf den vier Rollen Rang drei hat, rechnet man direkt nach: Der Minor aus den Spalten der Rollen `(1,2), (2,1), (1,3)` ist `z² + z ≠ 0`. Also ist der Rang `s − 3`. `H` enthält genau den dreidimensionalen binären Teil `⟨x, y⟩^⊥` und eine bewegliche Richtung. Darum hat der binäre Teil auf `I` Rang mindestens `s − 4`. Jeder binäre H-Kanal `b` erfüllt (4), weil `ω` und `A_jω` im Kern liegen. `ψ` liegt im binären Teil und ist durch (3) bereits erfüllt.

**Präzisierung.** (4) ist für echte Kanäle das Bild von (M) unter `ℓ`. Neu ist also nicht die Gleichung, sondern die Zählung. Die verborgenen Labelkoordinaten müssen `s − 4` unabhängige Masken liefern, und diese müssen mit **denselben** Nichtnullgewichten verträglich sein. Dass die Masken in `h3.cpp` frei sind, ist eine Abschwächung und darum zulässig. Außerdem setzt das Budget voraus, dass alle vier Rollen ein Aggregat ungleich null tragen. Das ist gerechtfertigt: Der projizierte Kern ist eindimensional mit lauter Nichtnullkoordinaten. Bei lauter Nullaggregaten wären es vier G-Richtungen.

**Nachgerechnet (eigener Prüfer [`budget.cpp`](opus-gegenlesung-c12-nr1/budget.cpp)).** Der Prüfer läuft auf **allen neun** Vierrahmenmustern aus `projection.out`, ohne die Symmetriereduktion von `bit.py`. Die Rangtests sind exakt, die Maskensuche ist eigene Implementierung. Er prüft außerdem für jede Multimenge, dass `ψ` nichts Neues erzwingt. Für jedes Muster ergibt sich: 16/288/2744/18392 Multimengen, 0/0/60/1112 bestehen (3), 0/0/0/632 haben eine weitere Maske, und **0** erreichen das Budget. Das stimmt mit `h3.out` überein.

### U9. Programme — trägt mit Präzisierung

| Programm | prüft, was der Text sagt | vollständig | Gegenprüfer |
|---|---|---|---|
| `zwei.cpp` / `pruefer.cpp` (Bericht 2) | ja; Feldrang per Minoren in `F₂[z]` | ja, siehe unten zu `break` | `dreier.py` |
| `pruefer.cpp` (Bericht 3) | ja; `ell()` prüft die Eindeutigkeit von `η̄`, `form()` prüft `x̄, ȳ` | ja | `dreier.py` |
| `local.py` | ja | ja (67 Unterräume, 42 Rahmen) | `gradfilter.py` |
| `projection.cpp` | ja | Seed-Aufzählung nur durch dieses Programm belegt | `geraden.py` (Geradenschritt) |
| `bit.py` | ja (neun Muster, eine Bahn) | ja | durch `budget.cpp` entbehrlich |
| `h3.cpp` | ja; bruchfreie Ränge in `F₂[z]` | ja für die Standardform | `budget.cpp` (alle neun Muster) |

**Hergeleitet (zu `break` in den Optionsschleifen).** `zwei.cpp` und `projection.cpp` nehmen je Rahmen und `d` nur das erste zulässige `t`. Ich habe geprüft, ob dabei etwas verloren geht. Zwei zulässige Werte unterscheiden sich um `δ` mit `M(δ)·a = M(δ)·b = 0`. Im Raum `⟨160, 1⟩` geht das nur mit `M(δ) = 1` und `a, b ∈ L`. Außerhalb von `L` ist `t` also eindeutig. Auf `L` liegt die Verschiebung in `B` bzw. `freeRows`. Pfad, Wert und Signatur bleiben dann gleich, und die Assertion „keine Treffer auf `L`" bleibt vollständig.

**Befund zur Ablage.** Im Ordner `chatgpt-c12-nr1-rest/` fehlen die vier Referenzausgaben `local.out`, `projection.out`, `bit.out` und `h3.out`. `run.sh` vergleicht aber mit ihnen und bricht deshalb im Repo beim ersten `diff` ab. `SHA256SUMS` nennt die Dateien. Ursache ist sehr wahrscheinlich die Zeile `*.out` in `.gitignore`: Sie hält solche Dateien ohne `git add -f` aus jedem Commit heraus. Meine Neuläufe treffen alle vier Prüfsummen bytegleich. Es fehlt also nur die Ablage, nicht der Inhalt. Meine eigenen Ausgaben sind mit `git add -f` abgelegt.

**Verbleibende Ein-Programm-Stelle.** Die Seed-Aufzählung von `projection.cpp` habe ich nicht selbst nachimplementiert. Gemeint sind die Orbits der M-Räume, die Atomformen, der Pfadabgleich, der Zielrang `9h − 9 − freeRows.n + r` und der Annullatorfilter. Der Aufbau folgt `trio.cpp` (Helium A2a). Neu sind die Atomtypen, der Annullatorfilter und die Gruppierung je Gerade. Was danach kommt, ist unabhängig nachgerechnet: Geradenschritt, Muster und Budget. Ob die Kandidatenlisten vollständig sind, ruht allein auf diesem Programm.

### U10. Heliums Gegenlesung — trägt

Ich bestätige A1a–A1c und A1e. Heliums Gewicht `w_t = F_t/λ_t³` in A1c ist dasselbe wie in Bericht 3 §1. Das Gegenbeispiel in A1d (q-Rang 2 in allen 216 Dreierlisten) bestätigt mein `dreier.py`. A1d war eine echte Lücke. Bericht 3 schließt sie mit dem in A1d schon angedeuteten `(1, X)`-Moment, aber über den skalaren H-Wert an einer einzigen Form `ℓ_z`, nicht über eine p-Relation. Damit fällt auch der Vorbehalt in A1e weg, der an A1d hing.

## Teil 2: Was sich ergibt (vermutet)

1. **Übertragung auf Nr. 2 Grad zwei (vermutet).** Das Gleichgewichtsargument aus U3 hängt nur an `a = A/λ`, an `J = HP₁` und daran, dass die Momentenstellen auf einer binären Geraden liegen. Für Nr. 2 mit `(12, 23)` gelten die ersten beiden ebenfalls. `H` hat auch bei Grad zwei genau drei binäre und eine bewegliche Richtung, also ist die Ergänzung weiter höchstens eindimensional. Wegen `|Ω| = 16` ist aber `dim (Z₄|_Ω)^⊥ = 4`, und das Budget sinkt auf `s − 5`. Der skalare Zusatzwert verlangt eine Form, die die quadratische Labelkurve annulliert; bei Grad zwei braucht `Λ/ker M` dafür mehr Platz. Nächste Frage: Wo liegt bei `u = 1` der Momententräger nach Astra §6, und reicht das um eins schwächere Budget dort noch aus?
2. **Nr. 7 nur teilweise (vermutet).** Für `(11, 20)` gilt `J ≠ HP₁`. Der q-Moment liefert dann nur auf den elf Koordinaten in `HP₁` eine Gleichung; die zwölfte rechte Koordinate bleibt frei. Der skalare Moment `Σ ω ĥ = 0` und das Rangbudget sind davon unberührt. Ein Ansatz für Nr. 7 sollte daher mit dem H-Teil von (M) und dem Budget beginnen und den q-Teil nur auf `HP₁` verwenden.
3. **Werkzeug und offene Ein-Programm-Stelle (vermutet).** Ränge über `F₂(z)` lassen sich exakt und schnell an einem Erzeuger von `GF(2¹³)` auswerten, solange alle Minoren Grad unter 13 haben (hier höchstens 7). Das macht unabhängige Gegenprüfer billig, siehe `gf.h`. Nächster sinnvoller Schritt für die Belastbarkeit: eine unabhängige Nachimplementierung der Seed-Aufzählung von `projection.cpp`, dazu die Ablage der vier fehlenden `.out`-Dateien.

## Nachrechnung

`opus-gegenlesung-c12-nr1/run.sh` (g++ C++17, Python 3). Das Skript fügt in unveränderte Kopien von `chatgpt-c12-nr1-drei-rahmen/pruefer.cpp` und `chatgpt-c12-nr1-rest/projection.cpp` je eine Ausgabezeile ein (`dump.py`; sonst keine Änderung). Dann ruft es die vier Gegenprüfer auf und vergleicht mit `budget.out`, `dreier.out`, `gradfilter.out` und `geraden.out`. Laufzeit etwa eine halbe Minute.
