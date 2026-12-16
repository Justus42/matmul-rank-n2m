Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung ⟨4,2,6⟩ und ⟨4,2,7⟩: Antigravity-Rest und Astra-Pakete A und B (Opus)

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-4m-m6-m7.md`.

## 0. Lesestand und Gesamturteil

**Lesestand.** Der erste Commit auf der ersten Elternlinie von `main`, der die Auftragsdatei enthält, ist `3f5c7adacf79024c5aff5e1687144a9c0ea2d9dd` (Merge #1355). Die Datei selbst kam mit `8e85cedcf3ca87efced5afc96ef23eb19051987f` ins Repo. Mein Arbeitszweig geht von `3f5c7ad` ab. Gelesen habe ich `CLAUDE.md`, die drei Berichte des Gegenstands samt Programmordnern und Aufträgen. Dazu kamen die benutzten Eingänge in den genannten Abschnitten: `opus-rest-4m-m9.md` §§1–3 und 5.1, `opus-rest-4m-runde2.md` §3, `codex-astra-rest-4m.md` §§2 und 5, `chatgpt-4m-paket-a8-2.md` §6.1 sowie meine eigene Vorsortierung und ihr Programm, Letzteres nur für den Prüfpunkt e ≤ 1. Andere Gegenlesungen dieser drei Berichte habe ich nicht gelesen. Mir wurden keine Prüfurteile aus dem Projektgedächtnis eingeblendet.

**Gesamturteil.** Ich habe keinen Fehler gefunden, der einen der behaupteten Ausschlüsse umwirft. Gefunden habe ich eine echte Lücke in Paket A §3.1. Antigravity hat sie selbst gefunden und richtig geschlossen (§3.1 unten). Dazu kommen einige knapp begründete Schritte, die keine Lücke sind, aber eine zweite Lesung verdienen (§§1, 2). Alle Zahlenschritte habe ich von Hand und mit einem eigenen Aufzählprogramm nachgerechnet. Sie stimmen. Die drei Programme laufen und reproduzieren ihre Ausgaben byteweise. Die Tabellen der Berichte stimmen mit den Ausgaben überein.

Die Ausschlüsse tragen **relativ zu zwei neuen Lemmata aus Paket A**, nämlich der k = 2-Schranke (3) in §3 und der Hüllenschranke e ≤ G₀ − 2 in §5.1. Beide habe ich in allen Schritten nachvollzogen. Bei zwei Unterschritten bleibt meine Lesung aber dünner als beim Rest (§1.3, §1.5). Alle sieben ganzen Ausschlüsse von Antigravity hängen an (3), drei davon zusätzlich an §5.1.

Die Schranke e ≤ 1 bei γ = 1 und dim S = 2 wird in keinem der drei Berichte benutzt. In meiner Vorsortierung wird sie in Pass 1 und Pass 2 benutzt. Sie streicht dort aber nur je zwölf Zweige aus je zehn Zuständen, und alle diese Zustände gehören zu Paket B. Kein ganz gefallener Zustand hängt an ihr (§4).

Nach meiner Lesung bleiben bei m = 6 noch 66 Zustände offen, bei m = 7 noch 31 (Tabelle §7). Davon stammen 11 bzw. 6 aus den Paketen A und B. Die übrigen sind die zurückgestellten Gruppen der Vorsortierung.

## 1. Codex Astra, Paket A (`codex-astra-4m-m6-m7-paket-a.md`)

### 1.1 §1, Eingänge und Wurzelprodukte

**Urteil: trägt.** Die Schritte p_i ⊗ d_i ∈ P_v und C_i ⊗ B_i ≡ C_i ⊗ d_i mod P sind die gegengelesenen Werkzeuge aus A8-2 und der reparierten Astra-Zählung. Neu ist nur, dass P auch R⁺ nach Restriktion auf konstante Unterräume sein darf. Das ist richtig, weil die drei Koeffizienten jeder restringierten Zeile in R⁺|_{X⊗H} liegen und W(CB) = I nach Restriktion den Dualraum von X⊗H aufspannt. Keine Lücke.

### 1.2 §2, Zählen mit einem zusätzlichen Rang, (1), (2) und M = 2

**Urteil: trägt.** Nachgerechnet:

- g ≤ (n − 1)d − k: Die Klassen liegen in X*⊗D, und P ∩ (X*⊗D) enthält W₀ der Dimension d + k.
- (2), also 2b + j ≤ ℓ: Es gilt dim P ∩ (U⊗H*) = ℓ, weil das genau der Kern der Auswertung am Annullator von U ist (SN). Die Auswertung an v hat darauf Rang mindestens b. Das folgt, weil (A_i + zC_i)(v)·(B_i + zJ_i) als Koeffizientenvektoren den Raum ⟨B_i, J_i⟩ aufspannen.
- u = max(1, ⌊(ℓ − 1)/2⌋ − 1) folgt aus (2) mit j = 1 durch d − b + 2b − 1 ≤ d + ⌊(ℓ − 1)/2⌋ − 1.
- M = 2 ⇒ g ≤ 2: Der duale Annullator-Tensor hat nach SN Rang zwei und Bild L₂^⊥. Daraus folgt L₂ = L₃. Sind alle L_i gleich, liegen alle Klassen in L⊗H* der Dimension 4, wovon P drei Koeffizienten einer Zeile abzieht.

Erste Lücke: keine.

### 1.3 §3, Lemma (3) für k = 2

**Urteil: trägt, mit einer Lücke in §3.1, die Antigravity geschlossen hat.**

- *Kollinearer Fall.* Nachgerechnet: j + f ≤ 2 (Projektion modulo der Geradenebene); bei j = 2 folgt f = h = 0, und (2) mit (1) gibt d + ⌊(ℓ − 2)/2⌋ − 2. Bei j = 1, h ≤ 1 ergibt sich d + 1 + 2u. Bei j = 1, h = 2 gilt f = 1, und die Projektion modulo β gibt d + 1 + u. Alle Werte liegen unter dem Maximum in (3).
- *Ohne kollineare Relation.* Nachgerechnet: dim pA ≤ a + 2, dim pB ≥ dim B + 2, also pA gleich dem ganzen rechten Relationsraum, daraus b ≥ 4 und N ≥ 9. Weiter: Rang zwei auf Geraden, paarweise Unabhängigkeit der Koordinatenfunktionale, kein kollineares Tripel (drei Rang-eins-Tensoren mit paarweise unabhängigen Faktoren haben Rang drei) und die Induktion beim Streichen von Koordinaten. Auch der Schluss auf den Kegelschnitt stimmt: Ein singulärer linearer Raum von 2×2-Matrizen hat gemeinsamen Kern oder gemeinsames Bild, über algebraisch abgeschlossenem Körper in jeder Charakteristik. Dass Klassen am selben Punkt dieselbe Ebene L_i haben, folgt aus der generischen Wahl von v. Das steht in §2 und wird in §3 still benutzt.
- *§3.1, Lücke (erste Lücke des Berichts).* Der Satz „Vier kollineare darunter würden mindestens drei Punkte von zu L windschiefen Geraden enthalten“ ist falsch, wenn die gemeinsame Gerade L selbst ist. Bei N = 9 darf L vier Nachbarn haben, und ihre vier Schnittpunkte liegen dann alle auf L. Antigravity (§1 dort) teilt in „Gerade T ≠ L mit vier Punkten“ und „keine solche Gerade“. Dann wird mit der Grenzkonik nach der Zahl k der Nachbarn unterschieden. Ich habe beide Fälle nachgerechnet. Bei k ≥ 3 enthält jede Grenzkonik L, und die mindestens vier übrigen Punkte müssten auf einer Restgeraden liegen. Bei k ≤ 2 bleiben mindestens sechs Punkte außerhalb von L, und die Restgerade ist unabhängig vom frei gewählten Grenzpunkt auf L. **Reparatur: die von Antigravity, sie trägt.**
- *§3.1, Fall „genau drei oder vier durch O“.* Hier wird die Singularität des Grenzkegelschnitts in O über den linearen Term in τ begründet. Den Schritt habe ich nachvollzogen, aber nicht in allen Koordinaten nachgerechnet. Ich halte ihn für richtig. Er ist der knappste Teil von §3 und sollte bei einer weiteren Lesung zuerst angesehen werden.
- *§3.2, Zählung auf der Quadrik.* Nachgerechnet. B + TB ist nicht T-invariant, weil keine Spalte null ist und die t_i verschieden sind, also gilt dim D ≤ b + 1. Jede Regelschar liefert höchstens 2(b + 1) − (b + 2) = b Klassen, zusammen also 2b < N.

### 1.4 §4, Sternkern bei δ = 1 und Projektion entlang der Faser

**Urteil: trägt.**

- *§4.1.* Nachgerechnet. d = 4, dim T = 2, eine gemeinsame Bildgerade wegen s = 0, also 8 − 1 = 7 > 6. Die Zahl d = 4 folgt aus g = 3m − l ∈ {10, 11} und d ≤ ρ − δ = 4.
- *§4.2.* Die generische Faser aus `codex-astra-rest-4m.md` §5 benutzt nur SPEC-t (Hyperebene in U⊗K_U), die Eindeutigkeit der Faser und den Gradschluss. Q10 und ein konstantes R werden dafür nicht gebraucht. Die Übertragung auf R_z über dem algebraischen Abschluss von F ist richtig. Den konstanten Block in R⁺ liefert der Nullstellensatz. Nachgerechnet: dim P_T = 4r − binom(r, 2), der Paarkern des Blocks hat Dimension drei bzw. zwei bei r = 1, der Liftdefekt ist eins nur bei r = 4, und alle Zeilen der Zahlentabelle stimmen.

Eine sauberere Form der Kernschranke steht in §3.4 unten (Lemma L4, Teil 4a). Erste Lücke: keine.

### 1.5 §5, bewegte Räume und §5.1 (e ≤ G₀ − 2)

**Urteil: trägt, ein Unterschritt ist knapp.** Die Kette

e ≤ 2c − (w − 2(b − c)) = 2b − w ≤ w − 2 ≤ G₀ − 2

habe ich nachgerechnet. Die Ausnahmeprodukte liegen in S⊗J, S⊗J_c hat dort Kodimension 2(b − c), und R_z + S⊗J_c = R^c + S⊗J_c ist konstant. Zu zeigen bleibt w ≥ b + 1, also dass w = b ein konstantes R_z erzwingt. Nachgerechnet habe ich:

- die Eigenwertzerlegung von J nach normierten linken Klassen;
- das klassenweise Verschwinden von Σ h_i b_i;
- die Nullbeiträge bewegter Klassen, weil dort a_i = κ_i a_c mit κ_i ∈ k gilt.

**Erster knapper Schritt.** Bei statischen Klassen wird der Zweitschnitt aus `chatgpt-4210-schlupf-eins.md` §3.1 in einem Satz übertragen. Er soll zeigen, dass Σ h_i J_i im konstanten Teil des Klassenspanns liegt. Ich halte das für richtig, habe es aber nur gegen die Quelle gelesen und nicht unabhängig ausgeschrieben. Das ist keine Lücke, aber der Punkt mit dem höchsten Restrisiko unter den Eingängen der Antigravity-Ausschlüsse.

Die Projektionsfassung modulo β ist richtig. Der Projektionskern ist konstant, also ändert sich e nicht, und die Ausnahmezeilen bleiben in G. Der Schluss „K = 2, t = 1 und bewegter Block ⇒ zwei konstante volle Blöcke, e ≥ 2“ ist richtig, ebenso M = m − 2, ℓ = l + e − 6 und k ≤ e − 2.

### 1.6 §5.2 und §§6–7, Zahlen, Programm und Tabelle

**Urteil: stimmt.** `count.py` reproduziert `ausgabe.txt` byteweise, `verify.py` gibt `distinct states: 38 open branches: 41`. Die Tabelle in §7 stimmt mit der Ausgabe überein: 11 offene Zustände bei m = 6 und 3 bei m = 7.

Anmerkung zum Programm: `test()` zieht δ auch bei Δ = 1 von der Schranke für d ab (d ≤ min(m, ρ + e) − δ). Im Text ist das nur für Δ = 0 begründet. Es wirkt sich nicht aus, weil alle Δ = 1-Zustände in Paket A δ = 0 haben. Bei späterer Wiederverwendung sollte die Zeile angepasst werden.

## 2. Codex Astra, Paket B (`codex-astra-4m-m6-m7-paket-b.md`)

**Urteil: die 24 + 24 Ausschlüsse tragen relativ zu den Eingängen. Mehrere davon sind durch Lemma L1 inzwischen überbestimmt.**

- *§1, Kontrollumfang.* Die zwölf zurückgegebenen Tripel je m stimmen. Ich habe sie mit einem eigenen Lauf nachgezählt (§4).
- *§2, FR, Return, SPEC, V, GL.* Die Anwendungen sind richtig. Im V-Schluss habe ich SV in der Form 2m − L < 2(2a − m + b) mit der Quelle `opus-rest-4m-m9.md` §5.1 verglichen. GL braucht nur q = ρ, nicht dim S = 1. Die Folgerung ρ⁺ ≤ ρ + e − 1 gilt für jedes dim S (Quelle §3, Folgerung).
- *§2, Diagonal.* Richtig. Unabhängig davon gibt Paket A §5.1 bei g = 2 schon e ≤ 0 und bei g = 3 sogar e ≤ 1. Das ist ein zweiter Weg für denselben Schluss.
- *§3, Verschärfung und Randtupel (7, 5, 2).* Die Verschärfung ist dieselbe wie in Paket A §2. `roots.py` stimmt. Das Randtupel (7, 5, 2) fällt nach Paket A (3) direkt, denn g = 11 > 10. Der Viererblock-Schluss in §3 wird damit nicht mehr gebraucht.
- *§4, Container und Container bei g = 2.* Richtig, aber jetzt überbestimmt. Beide Lagen haben ℓ = l + e ≤ 7 auf H = Y bei M = 6 und fallen nach L1.
- *§4, Block.* Bei konstantem K und bei m = 7 nachgerechnet.
- *§4, bewegtes K bei m = 6 (erster knapper Schritt in Paket B).* Der Schritt über die Abbildung D ist sehr knapp. Für γ = 0 und für γ = 1 mit dim S = 2 gibt es einen kürzeren Weg. Bewegt sich K in J₀, so enthält R⁺ zwei unabhängige Spezialisierungen, also X*⊗J₀. Dazu gilt e ≤ 2 (γ = 0) bzw. e ≤ l − q − 2 = 1 (Paket A §5.1). Auf H = J₀^⊥ folgt dann M = 4 und ℓ ≤ 6 + 7 + e − 8 − 4 ≤ 3 bei g ≥ 9. Das ist leer. Für γ = 1 mit dim S = 1 bleibt Astras Weg nötig. Den habe ich nachvollzogen, aber nicht ausgeschrieben.
- *§5, Faser bei m = 7 und l = 8.* Richtig. Die Faserübertragung entspricht §1.4 oben. Hier wird VAR bei 2q ≠ m benutzt. Das ist zulässig, denn die Schranke dim{r(x, −)|_{N_v}} ≤ ρ − q gilt allgemein (A8-2 §6.1, Familie §3.3). Nur der dortige Zählschritt Y = N_v ⊕ N_w braucht 2q = m. Paket B benutzt ihn nicht, sondern ergänzt um J₀. Nach dem Schritt „Gerade“ bleibt nur konstantes K₁ mit n = 6 und L ≤ 7, und das fällt nach L1. Damit fallen auch die Restschritte „q = 4“ und „q = 5, γ = 1“, ohne dass sie gebraucht werden.
- *§6, Programme und Tabelle.* `branches.py` und `roots.py` reproduzieren `ausgabe.txt` byteweise. Die Schlusstabelle stimmt mit der Ausgabe überein (5 + 5 offene Zustände, Zweige wie angegeben).

Erste Lücke in Paket B: keine, die einen Ausschluss berührt.

## 3. Antigravity (`antigravity-rest-4m-m6-m7.md`)

### 3.1 §1, Präzisierung von Paket A §3.1

**Urteil: richtig.** Siehe §1.3 oben.

### 3.2 Lemma L1 (M = 6, ℓ ≤ 7)

**Urteil: richtig.** Die Fallunterscheidung stimmt. Mein Aufzählprogramm mit (1), (3), M = 2 und d + k ≤ ℓ gibt für M = 6, ℓ ≤ 7 keine Lösung. L1 braucht weder s noch eine Schranke an k.

### 3.3 Lemma L2 (Q10-Hülle, Q10-M4)

**Urteil: richtig, auch in Charakteristik 2.** Nachgerechnet habe ich:

- Die Zeilenidentität a_t(x)b_t(y₀) = a_t(v)b_t(E x) gilt, weil der Kern von X⊗H → P* in ℒ⁺ ⊆ ker M liegt.
- μ_t ist auf links bewegten Zeilen konstant.
- Der Schluss auf statischen Zeilen stimmt.
- Für die Polaridentität W(μ̇ a(x₁)a(x₂)) = −(x₁⊗Ex₂ + x₂⊗Ex₁) wird nur W(ȧb) = I und W(aḃ) = −I in X⊗Y benutzt.
- In Charakteristik 2 gilt ζ = w², und w⊗E(w) ∈ ker M widerspricht SN.

Die Folgerung Q10-M4 stimmt. Für M = 4, ℓ ≤ 5 bleibt nach den Zählschranken nur (ℓ, d, k) = (5, 3, 2), und das fällt wegen M + ℓ = 9 < 10. Der Zusatz „bei s ≤ 1“ ist überflüssig, denn L2 benutzt s nicht.

### 3.4 Lemma L3 (Dreierscheibe bei dim S = 1)

**Urteil: richtig.**

- *Q6-V.* Nachgerechnet, einschließlich der Charakteristik-2-Fassung. Typ-0- und Typ-II-Zeilen tragen auf Λ²V ⊗ D null bei, Typ-I-Zeilen tragen (C ∧ A) ⊗ γ_t bei. Aus √γ₁ a(w₁) + √γ₂ a(w₂) = 0 folgt (C ∧ A)(w₁ ∧ w₂) = 0. Mit W(CB) = I ergibt das einen Widerspruch. Kleiner Formulierungsfehler: Die Ungleichung 6b_H ≤ dim H + L_H ist für b_H = 1 nicht „trivial“, wie es dort heißt. Sie folgt aber aus demselben Injektivitätsbeweis. Benutzt wird sie nur mit b_H = 2 und dim H = 6.
- *WS3-V.* Richtig. Im Gleichheitsfall folgt N_x = N_{x₁} = N_{x₂} ⊆ D_V(v), also j_V = 0.
- *AG9-V.* Richtige Verallgemeinerung von AG9 (`opus-rest-4m-m9.md` §5.1). Dort ist j_V = 0 vorausgesetzt. Benutzt wird aber nur, dass D_V(v) im Paarsternkern liegt, und das gilt immer.
- *V-Fibre.* Richtig. Der Fall T(α₀) ≠ 0 gibt V*⊗β₁ ⊆ R_V durch Polarisation ohne Faktor 2. Der Fall T(α₀) = 0 gibt S⊗im T ⊆ R_z, also l_V ≤ l − r. Ich habe alle Zahlen mit n = 3 nachgerechnet. Bei m = 7 bleibt nur (5, 4, 1), und dort ist b_H = 2 gegen Q6-V.
- *GL-V.* Richtig. Der Kern der Restriktion R^c ∩ (Π₀^⊥⊗Y*) → (R_V)_{Π₀} ist R^c ∩ (S⊗Y*), und es gilt dim R_z ∩ (S⊗Y*) = c_S + 1.

### 3.5 Lemma L4 (T-Slice)

**Urteil: richtig.** Nachgerechnet:

- Teil 1 und Teil 2: T(Z^⊥) ⊆ J₀ nach SJ (d), r ≤ 2 + r₀, und die Untergrenze k₀r + binom(r₀ + 1, 2), auch in Charakteristik 2.
- Teil 3: T₂ existiert nach dem Nullstellensatz, und dim(P_{T₁} + P_{T₂}) ≥ dim P_{T₁} + dim P_{T̄₂} gilt.
- Teil 4: Die Dichotomie (4a)/(4b) ist vollständig.

Die Kernschranke in (4a) gilt in der Form

dim P_{v,x} ≤ dim (R⁺)_{v,x} + 2r − dim B.

Kürzeste Begründung: Das Urbild Π von P_{v,x} in R⁺ hat Dimension dim P_{v,x} + dim B. Es bildet nach ⟨v, x⟩*⊗I (Dimension 2r) ab, mit Kern (R⁺)_{v,x}.

In (4b) bleibt e unverändert, weil die konstante Hülle der Projektion die Projektion von R⁺ enthält. Paket A §5.1 überträgt sich, weil der Projektionskern P_T in R^c liegt und G₀ = (l − q) − dim(P_T ∩ G_z) exakt ist.

### 3.6 Die sieben ganzen Ausschlüsse

Ich habe jede Zahl nachgerechnet. Die Restlisten habe ich zusätzlich mit meinem Aufzählprogramm kontrolliert. Urteil je Zustand:

| Nr. | Zustand | Urteil | Hängt an |
|---|---|---|---|
| 1 | m = 6, (4,5,10,1,1), γ = 0 | fällt | L1, also (3) |
| 2 | m = 7, (5,8,13,1,1), γ = 0 | fällt | Paket B §5 (Faser), L1 |
| 3 | m = 6, (4,6,11,1,0), γ = 0 | fällt | L1, HH, GL-Folgerung bei q = ρ, HROOT |
| 4 | m = 6, (4,6,11,1,1), γ = 0 | fällt | wie Nr. 3, dazu L2, VZ, CT, SJ (d) |
| 5 | m = 6, (5,8,13,1,0), γ = 1 | fällt | Faser, L3, L4, (3), Paket A §5.1 |
| 6 | m = 6, (5,8,12,0,1), γ = 1 | fällt | Faser, L2, L3, L4, (3), Paket A §5.1 |
| 7 | m = 7, (6,9,14,0,1), γ = 1 | fällt | wie Nr. 6 |

Einzelheiten:

- Nr. 3 und 4: Die GL-Folgerung ρ⁺ ≤ ρ + e − 1 bei q = ρ gilt auch bei dim S = 2 (siehe §2). In Nr. 4 stimmt die Doppelrechnung 7 ≠ 6. Der Kern der Restriktion symmetrischer Formen auf Z × X ist Sym² von (X/Z)*, also dreidimensional. Nach SJ (d) liegt ℒ_Z in Z⊗Y₀.
- Nr. 5 bis 7: e = 1 fällt für alle r, und zwar unabhängig von s und γ. Bewegtes im T fällt mit L4 Teil 3. Die Fälle q = 3 bei m = 6 und q = 4 bei m = 7 schließen r = 1 bzw. r = 4 über J₀ aus. Die übrigen r fallen über (4a) mit Q10-M4 oder über (4b) mit Paket A §5.1.

Erste Lücke: keine.

### 3.7 Teilausschlüsse

**Urteil: richtig.** Nachgerechnet habe ich §3.3 (γ = 0), §3.4 (alle Zweige mit dim S = 1, beide γ), §4.1 (γ = 0), §4.2, §4.3 und §4.4 (β ≥ 1).

- In §4.4 ist der Schluss auf X*⊗kγ richtig: Ein linearer Raum von Abbildungen mit Rang ≤ 1 hat gemeinsamen Kern oder gemeinsames Bild.
- In §3.4 ist die Struktur bei q ∈ {4, 5} kein Ausschluss. Sie benutzt VAR richtig bei 2q ≠ m.

Zwei Kleinigkeiten:

- §4.3, letzter Spiegelpunkt: Die Begründung von [A₂, A₃] = 0 auf ker β₁ über „h = 13 = 3 + rk(Kos|_{H³})“ kann ich nicht nachvollziehen. Die Notation ist im Bericht nicht erklärt. Die Aussage wird für keinen Ausschluss benutzt. Ich lese sie als vermutet.
- In den Restlagen der s = 1-Profile mit konstantem K₁ (§4.1, γ = 0, m = 6) ist neben k = 2 auch (ℓ, d, k) = (7, 4, 3) zahlenmäßig zulässig. Der Bericht nennt dort keine Tupel, also steht nichts Falsches da. Bei einer weiteren Bearbeitung sollte k = 3 aber mitgeführt werden.

Bei den s = 0-Lagen (§3.3, §4.3) sind die angegebenen Tupel (5, 7, 4, 2) und (5, 7, 5, 2) vollständig.

### 3.8 Restabelle §6

**Urteil: stimmt.** 24 Ausgangszustände, sieben gefallen, 17 offen (5 aus Paket B, 12 aus Paket A). Die angegebenen q, t, dim S und Restlagen decken sich mit meiner Nachrechnung.

## 4. Die Schranke e ≤ 1 bei γ = 1 und dim S = 2

**Befund.** In `opus-vorsortierung-4m-m6-m7/vorsortierung.py` setzt `e_bound` bei γ = 1 und dim S = 2 pauschal 1 ein. Benutzt wird der Wert im HH-Test (ρ + e − [q = ρ] < ⌈3m/4⌉) und im CT-Test, in Pass 1 wie in Pass 2. Ich habe das Programm mit und ohne diese Regel laufen lassen (Skript in meinem Arbeitsordner, nicht im Repo).

- Pass 1 und Pass 2 verhalten sich gleich. Bei m = 6 und bei m = 7 ändern sich je zehn Zustände. Alle zehn bleiben offen und gewinnen Zweige dazu, zusammen je zwölf. Kein Zustand, der gefallen ist, hängt an der Regel.
- Betroffen sind bei m = 6 die Δ = 1-Zustände mit γ = 1 von (4,4,9,1,s), (4,5,10,1,s), (4,6,10,1,s), (4,6,11,1,s) und (4,6,11,2,s), jeweils s = 0, 1. Bei m = 7 sind es (5,7,12,1,s), (5,8,13,1,s), (5,9,13,1,s), (5,9,14,1,s) und (5,9,14,2,s), ebenfalls s = 0, 1. Alle gehören zu Paket B. Astra hat genau diese zwölf Tripel je m zurückgenommen und erneut geschlossen (branches.py, mit „+“ markiert).
- Paket A benutzt e ≤ l − q − 2, Paket B leitet jede verwendete e-Schranke im Einzelfall her (CT, Diagonal, VAR), und Antigravity benutzt nur Paket A §5.1 oder CT. Die pauschale Schranke kommt also nirgends mehr vor.
- In `kalibrierung-m8-m9.txt` wirkt die Regel ebenfalls. Das gehört nicht zum Gegenstand.

Folge für die Vorsortierung: Die Zahlen in deren §0 bleiben richtig. Nur die Zweiglisten der genannten zehn Zustände je m sind zu kurz.

## 5. Programme und Tabellen

| Ordner | Aufruf | Ergebnis |
|---|---|---|
| `codex-astra-4m-m6-m7-paket-a/` | `python3 -I count.py`, `python3 -I verify.py` | byteweise gleich; `distinct states: 38 open branches: 41` |
| `codex-astra-4m-m6-m7-paket-b/` | `python3 -I branches.py; python3 -I roots.py` | byteweise gleich mit `ausgabe.txt` |
| `opus-vorsortierung-4m-m6-m7/` | `python3 -I vorsortierung.py` | byteweise gleich |

Zusätzlich habe ich die Zählschranken (1), (3), M = 2, M = 1, die Rückkehrbedingung und Q10-M4 unabhängig aufgezählt, für n = 4 und n = 3. Alle von Antigravity und Astra angegebenen leeren Fälle sind leer. Alle angegebenen Restlisten stimmen, mit der Ergänzung (7, 4, 3) aus §3.7. Laufzeit unter einer Sekunde.

## 6. Anwendung der Eingänge aus m = 8 und 9

Richtig angewandt sind:

- HH mit ⌈3m/4⌉ (5 bzw. 6);
- die GL-Folgerung bei q = ρ für jedes dim S;
- HROOT (d ≤ ρ⁺, N_x⁺ ⊆ T);
- CT;
- SJ (d) und PR;
- SPEC-t;
- SV in der Form d_V ≤ 2a − m + b;
- FR und FR-V;
- Q10, in L2 neu hergeleitet;
- VAR als allgemeine Schranke ρ − q;
- die reparierte Wurzelzählung für k ≤ 1.

AG9 wird in L3 über die Voraussetzung j_V = 0 hinaus benutzt. Das ist zulässig (§3.4). Die Faserrechnung aus `codex-astra-rest-4m.md` §5 wird auf nichtkonstantes R_z übertragen. Auch das ist zulässig (§1.4). Ich habe keinen Eingang gefunden, der außerhalb seiner Voraussetzungen benutzt wird.

## 7. Offene Zustände bei m = 6 und m = 7 nach meiner Lesung

Hier gilt ein Zustand als gefallen, wenn ihn einer der folgenden Berichte schließt: Pass 1 oder 2 der Vorsortierung, `opus-4m-m6-m7-sat2.md` (34 Zustände der Gruppe SAT2), Paket A, Paket B oder Antigravity. Die Vorsortierung und den SAT2-Bericht habe ich nicht gegengelesen, denn sie gehören nicht zu meinem Gegenstand. Die Pakete A und B und Antigravity habe ich nach §§1–3 gelesen. Alle Zustände mit Δ = 1 haben ε = 0.

**Aus den Paketen A und B, nach Antigravity:**

| m | (ρ,l,h,δ,s) | Δ | γ | offene q | offene t | dim S | Restlage |
|---|---|---|---|---|---|---|---|
| 6 | (5,8,13,1,0) | 1 | 0 | 4, 5 | 2 | 2 | e = 2; konstantes K₁ ⊆ J₀ mit (M, ℓ) = (5, 7), oder bei q = 4 exaktes konstantes P_T vom Rang 4 |
| 6 | (5,8,13,0,1) | 0 | – | – | 3 | – | R konstant, Q10, β = 0 |
| 6 | (5,8,14,0,1) | 0 | – | – | 3, 4 | – | R konstant, Q10, β = 0 |
| 6 | (6,8,14,0,0) | 0 | – | – | 2 | – | R konstant |
| 6 | (5,6,11,0,1) | 1 | 0 | 3, 4, 5 | 1 | 2 | e = 2, (M, ℓ) = (6, 8) |
| 6 | (5,7,12,0,1) | 1 | 0 | 3, 4, 5 | 2 | 1, 2 | e ∈ {1, 2} |
| 6 | (5,7,12,0,1) | 1 | 1 | 3, 4 | 2 | 2 | bei q = 4 ist e = 1 |
| 6 | (5,8,12,0,1) | 1 | 0 | 4, 5 | 2 | 2 | e = 2; konstantes K₁ (k ≤ 3), oder bei q = 4 exaktes P_T vom Rang 4 |
| 6 | (5,8,13,0,1) | 1 | 0 | t = 2: 4, 5; t = 3: 3, 4, 5 | 2, 3 | t = 2: nur 2; t = 3: 1, 2 | t = 2 wie in der Zeile davor |
| 6 | (5,8,13,0,1) | 1 | 1 | 3, 4, 5 | 3 | 1, 2 | – |
| 6 | (6,8,13,0,0) | 1 | 0 | 4, 5 | 1 | 2 | e = 2, konstantes K₁ ⊆ J₀ |
| 7 | (5,9,14,1,0) | 1 | 0 | 4, 5 | 3 | 2 | q = 4: e = 1; q = 5: e = 2 |
| 7 | (5,9,14,1,1) | 1 | 0 | 4, 5 | 3 | 2 | wie oben |
| 7 | (5,9,14,1,0) | 1 | 1 | 4, 5 | 3 | 2 | wie oben |
| 7 | (5,9,14,1,1) | 1 | 1 | 4, 5 | 3 | 2 | wie oben |
| 7 | (6,9,15,0,1) | 0 | – | – | 3 | – | R konstant, Q10 |
| 7 | (6,9,14,0,1) | 1 | 0 | 4, 5, 6 | 2 | 2 | e = 2; konstantes K₁, oder bei q = 5 exaktes P_T vom Rang 4 |

Das sind 11 Zustände bei m = 6 und 6 bei m = 7.

**Zurückgestellte Gruppen der Vorsortierung (§4.4 dort), unverändert:**

| m | Gruppe | Zahl | Zustände |
|---|---|---|---|
| 6 | SAT2-open | 37 | Δ = 2 mit (γ, ε) ∈ {(0,2), (1,1)} von (3,5,9,1,1), (3,5,9,2,1); Δ = 2 mit (γ, ε) ∈ {(0,2), (1,1), (2,0)} von (4,5,9,0,2), (4,6,10,0,2), (4,6,10,1,0), (4,6,10,1,1), (4,7,11,1,1), (4,8,12,1,0), (4,8,12,1,1), (4,8,12,2,0), (4,8,12,2,1), (5,7,11,0,1), (5,8,12,0,1) |
| 6 | UNSAT2 | 12 | Δ = 2 mit (γ, ε) ∈ {(0,2), (1,1)} von (3,5,8,1,1), (3,6,9,1,1), (3,7,9,1,1); Δ = 2 mit (γ, ε) ∈ {(0,2), (1,1), (2,0)} von (4,8,11,1,0), (4,8,11,1,1) |
| 6 | Δ = 3 | 5 | (3,5,8,1,1), (3,6,9,1,1), (3,7,9,1,1), (4,8,11,1,0), (4,8,11,1,1) |
| 6 | Δ = 4 | 1 | (3,7,9,1,1) |
| 7 | SAT2-open | 19 | Δ = 2 mit (γ, ε) ∈ {(0,2), (1,1), (2,0)} von (4,6,10,1,1), (5,8,12,0,2), (5,9,13,0,2), (5,9,13,1,0), (5,9,13,1,1); Δ = 2 mit (γ, ε) ∈ {(0,2), (1,1)} von (4,8,12,1,1), (4,8,12,2,1) |
| 7 | UNSAT2 | 4 | Δ = 2 mit (γ, ε) ∈ {(0,2), (1,1)} von (4,8,11,1,1), (4,9,12,1,1) |
| 7 | Δ = 3 | 2 | (4,8,11,1,1), (4,9,12,1,1) |

**Summe.** Bei m = 6 bleiben 11 + 37 + 12 + 5 + 1 = 66 Zustände offen, bei m = 7 bleiben 6 + 19 + 4 + 2 = 31. Die Gesamtzahlen der Vorsortierung (125 bzw. 85 offene Zustände nach Pass 2) gehen auf: Bei m = 6 kommen 125 − 66 = 59 Zustände dazu, die gefallen sind (16 aus Paket A, 24 aus Paket B, 14 aus SAT2, 5 durch Antigravity). Bei m = 7 sind es 85 − 31 = 54 (8 aus Paket A, 24 aus Paket B, 20 aus SAT2, 2 durch Antigravity).

## 8. Abgrenzung

Ich habe nur diese Datei angelegt und keine anderen Dateien geändert. Gescheiterte Ansätze gibt es keine, also auch keinen Eintrag unter `versuche/`. Es gab keine Fremdmodell-Anfragen und keine Subagenten. Die Rechnungen dauerten insgesamt weniger als eine Minute. Diese Lesung ist keine Prüfung nach Abschnitt 5 des Protokolls.
