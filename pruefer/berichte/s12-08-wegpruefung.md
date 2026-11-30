# S12-08: Wegprüfung von Glied 5 (Hauptfall |Y| = 28)

## Gegenstand und gelesene Dateien

- Geprüfter Text: `lean/prosa/s12_wegpruefung_vorlage.md` am Commit `cf4f875` (Zweig `stufe12`), Abschnitt 4 („Glied 5“) mit (5R.1) bis (5R.4) und (5.0) bis (5.18). Die Abschnitte 1 bis 3 habe ich als vorausgesetzt genommen und nicht geprüft.
- Außerdem gelesen: `CLAUDE.md` auf `main` und von `PROTOKOLL.md` auf `main` nur Abschnitt 5. Um Abschnitt 5 zu finden, habe ich die Liste der Abschnittsüberschriften des Protokolls ausgegeben (nur die Zeilen, die mit `## ` beginnen), aber keinen anderen Abschnitt gelesen.
- Sonst habe ich nichts geöffnet: keine Lean-Datei, keine andere Datei unter `lean/prosa/`, nicht `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, `erkundung/` und keinen Pull Request.

## Offenlegung (CLAUDE.md Regel 12)

Eingeblendet war mir der Index des Projektgedächtnisses (`MEMORY.md`): Beschreibung des Projekts, Rollen und Rechte des Orchestrators, Regeln und Vorgaben von Justus zu Stufe 12 (Zahl der Runden, Tor nach Runde 2, Fremdmodelle, Sammelzweig `stufe12`), Hinweise zur Arbeitsweise sowie zwei Verweise auf Einträge zum Datenformat der Verfahren und zum Actions-Workflow, ohne deren Inhalt. Ein Prüfurteil, ein Befund oder ein erwünschtes Ergebnis zu diesem Beweisgang stand darin nicht. Einzeleinträge waren nicht eingeblendet. Der Auftrag selbst nannte den Text „Beweisgang“ und den Gegenstand „Hauptfall“, aber kein erwünschtes Ergebnis.

## Gesamtbefund

**Ich habe in Abschnitt 4 keine Stelle gefunden, an der ein Schritt aus dem Vorangehenden und den Abschnitten 1 bis 3 nicht folgt.** Jeden Schritt habe ich von Hand nachvollzogen. Die algebraischen Identitäten und Zahlen habe ich zusätzlich mit einem Programm in exakter Arithmetik nachgerechnet (siehe unten). Einige Stellen sind knapp begründet. Sie sind unten als „folgt, knapp begründet“ markiert, mit der Ergänzung, die die Lücke schließt. Keine davon braucht eine Voraussetzung, die nicht im Text steht.

## Befund Schritt für Schritt

### 4.2 Beweis von (5R)

| Schritt | Befund | Bemerkung |
|---|---|---|
| (5R.1) | folgt | Für s ∉ ker φ ist φ(s) ≠ 0, also folgt aus der linearen Abhängigkeit ψ(s) = λ(s)·φ(s) mit eindeutigem λ(s). Koeffizientenvergleich für s_1 + s_2 und für (s_1 + k_0, s_2) ist richtig, k_0 ∉ span{s_1, s_2}. Gilt über jedem Körper. Zusätzlich über F_2 und F_3 vollständig durchgezählt: kein Gegenbeispiel. |
| (5R.2) | folgt | S·e_{0j}·T = s·τ_j, also ist der neue Wert s^⊤M_tτ_j^⊤ (symbolisch nachgerechnet). Der Nenner ist der Wert an e_{00}, nach (R) ungleich null. |
| (5R.3) | folgt | g_{t,t′} = −det(μ; μ′)·det T (symbolisch nachgerechnet, wegen (μ; μ′)·T^⊤ und det T^⊤ = det T). Ein Polynom mit einem von null verschiedenen Wert ist nicht das Nullpolynom. |
| (5R.4) | folgt, knapp begründet | (1) „auch g verschwindet nicht überall“: Jedes g_{t,t′} ist als Polynom nicht null; das Produkt von Polynomen ungleich null ist ungleich null (Polynomring nullteilerfrei), und über einem unendlichen Körper verschwindet ein solches Polynom nicht überall. Der Umweg über Polynome ist nötig, weil über einem endlichen Körper das Produkt von Funktionen, die jeweils nicht überall verschwinden, überall verschwinden kann. (2) „Wären sie proportional“: Gemeint ist Proportionalität der Formen von V. Sie ist unter A ↦ S·A·T mit invertierbaren S, T dieselbe wie im neuen Verfahren, und die Ränge bleiben nach (R) gleich; damit ist (t, t′) ein Paar aus (5R.3). (3) b_0(t) − b_0(t′) = g_{t,t′}/(Nenner_t·Nenner_{t′}) ist symbolisch nachgerechnet. Ein leeres Produkt (keine solchen Paare) ist g = 1 und unschädlich. |

### 4.3 Beweis von (5H)

| Schritt | Befund | Bemerkung |
|---|---|---|
| (5.0) | folgt | (V1), (V2), (V3) sind mit (SC), (SN2), (FE) anwendbar. Fall 2: 78 ≤ 76 falsch; Fall 1: 78 ≤ 78, also Gleichheit, dim K″ = 25. Z ⊆ K″, Z ∩ K′ = 0, dim Z = 10 (Θ injektiv auf J³_0), also K″ = K′ ⊕ Z. |
| (5.1) | folgt | Aus (FE) und rk α_t = 2 folgt α_{t′} = α_t, also t′ ∈ Ω. (c_1(T), c_2(T)) ≠ (0, 0) nach (T1). |
| (5.2 a) | folgt | (T10) mit X = K″ (ein 𝒜-Modul nach (5.0)). Σ_T \|T\| = r, weil die Fasern die Indizes zerlegen. |
| (5.2 b) | folgt, knapp begründet | Gezeigt ist K^T ⊆ M_T + b_0·M_T. Die Umkehrung (M_T + b_0·M_T ⊆ K^T, da M_T ⊆ K^T) ist nicht ausgeschrieben, aber offensichtlich. K′ ⊆ K″ gilt nach Definition von K″. |
| (5.2 c) | folgt | b_0 auf T konstant nach (5.1). |
| (5.2 d) | folgt | Umformung geprüft: Σ_{T⊆Y}(2d_T − \|T\|) = \|Y\| − 2·Σ_{T⊆Y}(\|T\| − d_T). Linke Seite 28 − 2·(39 − 25) = 0. |
| (5.2 e) | folgt | dim(M_T + b_0·M_T) = 2d_T erzwingt dim(b_0·M_T) = d_T und M_T ∩ b_0·M_T = 0. |
| (5.3) | folgt | Mit x = χ_T·u, y = χ_T·s ∈ M_T und b_0·x = y gibt (5.2 e) x = y = 0. |
| (5.4) | folgt | dim D = 30 − 28 = 2 = 2·dim U. |
| (5.5) | folgt | Identität Θ(j) − b_0·(Syzygie) = c_1·j_1 + c_2·j_2 symbolisch nachgerechnet; c_1 = c_2 = 0 auf Y nach (T1). |
| (5.6) | folgt | |
| (5.7) | folgt | Zerlegung nach K″ = K′ ⊕ Z. |
| (5.8) | folgt | Beide Identitäten für δ symbolisch nachgerechnet. Komponenten von δ(h) in J wegen h_i ∈ J und a_i·h_i ∈ J. Kern: h_2 ∈ D_N, a_1·h_2 = −h_1 ∈ D_N, a_2·h_2 = h_0 ∈ D_N, also h_2 ∈ V_0; h ↦ h_2 ist auf dem Kern injektiv. 12 − 2 = 10. |
| (5.9) | folgt, knapp begründet | Die Linearkombination ist w(t*)·v − v(t*)·w; sie ist ungleich null, weil v, w unabhängig sind. P ∩ V_0 ⊆ W, weil alle Elemente von P außerhalb {1, …, t*} verschwinden, und v ∈ P ∩ V_0. 2 + 3 − 1 = 4. Der Buchstabe W ist hier lokal neu belegt (in Abschnitt 1 ist W die Abbildung v ↦ Σ v(t)·C_t); das ist nur eine Bezeichnungsdoppelung. |
| (5.10) | folgt | χ_T·V_0 ist ein Unterraum; a_i, c_i, ω_12 sind auf T konstant (5.1). Formel für Θ(δ(h)) nach (T16). |
| (5.11) | folgt | (D2) mit h = v und h = ℓ·v (beide in D_N), (5.3) gibt u, s, u′, s′ ∈ U; (D3) mit G(u, s) = b_0·u − s. Der Satz „Ist T leer“ ist überflüssig, weil Fasern nach Definition nicht leer sind. |
| (5.12) | folgt | K^T ⊆ χ_T·U = K·(χ_T·x), also \|T\| ≤ 1 und x(z) ≠ 0. |
| (5.13) | folgt | (FB) auf einelementige Fasern angewandt; \|Ω\| = 11. |
| (5.14) | folgt | ℓ, c und π(ℓ·h) = λ_1·π(a_1·h) + λ_2·π(a_2·h) sind linear in λ, und in beiden Komponenten von F_λ(h) kommt kein Produkt zweier von λ abhängiger Größen vor. |
| (5.15) | folgt, knapp begründet | „F_{e_i} ist linear“ (in h) wird benutzt, aber nicht begründet; es folgt, weil π auf J linear ist und alle Terme von F_λ(h) linear in h sind. Auswertung an z und Division durch x(z) ≠ 0 richtig. Der Buchstabe X steht hier für eine Zahl, in Abschnitt 1 für einen Unterraum. |
| (5.16) | folgt | Entwicklung von p(X) symbolisch nachgerechnet. Grad ≤ 2 mit drei Nullstellen gibt (i), (ii), (iii). Fallunterscheidung vollständig: R = 0 oder S = 0; p, q abhängig; f, g abhängig; sonst h, h′ mit (f, g)(h) = (1, 0), (f, g)(h′) = (0, 1), und (iii) gibt det(p, q) = 0. |
| (5.17) | folgt | G(0, 0) = 0, (D3) gibt c²·h = 0, (D4) gibt h = 0. |
| (5.18) | folgt | (A1): F_λ = 0 auf D_N nach (5.14), (5.17) gibt V_0 = 0 gegen dim V_0 = 2. (A2): ker f hat in D_N Kodimension 1, also dim(V_0 ∩ ker f) ≥ 1; f(a_i·v) ist erklärt, weil a_i·v ∈ D_N; λ ≠ 0 mit f(ℓ·v) = 0 existiert; (5.17) gibt v = 0. |

## Nachrechnung mit dem Rechner

Hilfsprogramme in `pruefer/berichte/s12-08/` (Python 3, sympy bzw. ganze Zahlen modulo p, keine Gleitkommazahlen; Laufzeit je unter einer Sekunde):

- `check_identities.py`: (5R.2), (5R.3), (5R.4), (5.5), die beiden Identitäten in (5.8), die Entwicklung von p(X) in (5.16) und die Zahlen in (5.0), (5.2 d), (5.4), (5.8), (5.9). Ausgabe: alle Prüfungen bestanden; Fall 1: 78 ≤ 78, Fall 2: 78 ≤ 76 falsch; |Y| − 2(r − dim K″) = 0; dim D = 2; 12 − 2 = 10; 2 + 3 − 1 = 4.
- `check_5R1.py`: Hilfssatz (5R.1) über F_2 (42 Matrizen vom Rang 2) und F_3 (624 Matrizen vom Rang 2) für alle Paare nicht proportionaler Matrizen durchgezählt: kein Gegenbeispiel.

Das Programm ersetzt die Prüfung von Hand nicht; es sichert nur die Rechnungen ab.

## Ergebnis

Keine Stelle in Abschnitt 4, an der ein Schritt nicht folgt. Knapp begründet, aber folgend: (5R.4), (5.2 b), (5.9), (5.15), jeweils mit der oben genannten Ergänzung. Einen Status setze ich nicht.
