Außerhalb der Stufen, ungeprüft, kein Status.

# Restprofile bei ⟨3,2,14⟩ und ⟨3,2,15⟩ über F₂: Quotientenlemma und markierter Test

- **Auftrag:** opus56-moonshot-m14-m15 (`erkundung/char2-allgemein/auftrag-opus56-moonshot-m14-m15.md`).
- **Lesestand:** erster Commit auf `main` mit der Auftragsdatei, `baf8d9d`; gelesen auf dem Stand `7eefb7f`.
- **Programme und Ausgaben:** `erkundung/char2-allgemein/opus56-moonshot-m14-m15/`, Reproduktion mit `run.sh` (nur Python-Standardbibliothek, etwa zehn Minuten auf vier Kernen).
- **Kennzeichnung:** *hergeleitet* (von mir hier hergeleitet), *nachgerechnet* (von einem Programm in diesem Ordner ausgerechnet), *übernommen* (aus einer genannten Datei des Repos, von mir nicht neu durchgesehen). Das einzige Statuswort in diesem Bericht ist „vermutet“.

## 0. Kurzantwort

| Gegenstand | Ergebnis | Art |
|---|---|---|
| 14.3, 15.3 | Gehören zum Zweig θ ≥ 1 (keine Basis mit d = 0, keine straffe Basis). Nicht ausgeschlossen. | hergeleitet aus übernommenen Eingängen |
| 14.7, 14.8 | Eine Klasse (Satz I). Q0 verbietet jede Basis mit d = 0, also θ ≥ 1. Nicht ausgeschlossen. | hergeleitet aus übernommenen Eingängen |
| 15.9, 15.10 | Wie 14.7, 14.8, eine Klasse mit θ ≥ 1. Nicht ausgeschlossen. | hergeleitet aus übernommenen Eingängen |
| Neues Werkzeug für straffe Schemata | Quotientenlemma (Q): A ⊗ (W/(U + W_c′)) = Bild T_c + Bild T_c″ für jeden rechten Unterraum U und jede Farbe c′. | hergeleitet; an den Katalogschemata der Breiten 16, 17, 18 nachgerechnet |
| Einrelationenrest von 15.1, Fall r = (11,8,10), w = (9,8,9) | Kein markierter Datensatz übersteht den markierten Test mit (Q). Dieser Fall fällt. | nachgerechnet (Test), hergeleitet ((Q), Filter) |
| Einrelationenrest, übrige drei Fälle | Nach (Q) bleiben 65 markierte Datensätze. Davon schließe ich drei der vier Zwölferdatensätze von Hand aus. **Es bleiben 62 markierte Datensätze**, genau benannt in §7. | nachgerechnet, hergeleitet |
| Nebenbefund bei m = 14 | (Q) ersetzt im Einrelationenfall bei 14 drei der vier Fortsetzungsschlüsse aus `chatgpt-typ-3000.md`; es bleibt nur der Zwölferdatensatz, für den dort der Schluss über die affine Ergänzung steht. | nachgerechnet |

Kein Profil ist damit insgesamt ausgeschlossen. Ein Argument, das mehrere der sieben Gegenstände zugleich trifft, habe ich nur in schwacher Form: Alle sechs Profile liegen in Klassen von Produktspannen, deren Vertreter mit d = 0 ausgeschlossen sind (durch Q0 bzw. durch den Fall von 14.2, 15.2; §2); das schließt sie nicht aus, ordnet sie aber einheitlich dem Zweig θ ≥ 1 zu. Das Quotientenlemma trifft alle vier Fälle des Einrelationenrests zugleich.

## 1. Eingänge (übernommen)

1. **Profile und Typen** (übernommen aus dem Auftrag und `begleitchat-lesenotiz-m17.md`): 14.3 = (4,0,1,0,3,4,0), 14.7 = (5,0,1,1,0,5,0), 14.8 = (5,0,2,0,0,5,0), 15.1 = (3,0,0,0,7,3,0), 15.3 = (4,0,1,0,4,4,0), 15.9 = (5,0,1,1,1,5,0), 15.10 = (5,0,2,0,1,5,0), Einträge (v,g,d,e,h*,n,s). Länge r = 5m − 1.
2. **Satz I, Hüllensatz, (H5)** (übernommen aus `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` §3, §4): g, n, s, h*, v und d + e hängen nur vom Produktspann ab, d hängt von der Basis ab. Für g = 0 sind gleichwertig: θ = 0; es gibt eine Basis mit d = 0; es gibt eine straffe Basis. §9 dort: 14.3, 15.3 liegen in der Klasse von 14.2, 15.2.
3. **Q0** (übernommen aus `chatgpt-f2-kubik-m12-15.md`, Zeile Q0, mit den dort genannten Quellen): Bei d = 0 gilt 6n ≤ dim S = 2m − 1 − g.
4. **14.2 und 15.2 fallen** (übernommen aus `chatgpt-typ-4001.md` und der Zusammenfassung in `begleitchat-lesenotiz-m17.md`).
5. **Straffe Maschine und Einrelationenrest von 15.1** (übernommen aus `chatgpt-typ-3000.md` §§3–5 und den dort genannten Berichten von Fable und Astra): Bei einem straffen Schema der Länge 5m − 1 gibt es m + 1 Ω-Stellen; jede trägt eine Gerade ℓ_t von A = F₂³ mit drei Punkten ℓ_c(t) (Farben c = 0, 1, 2, Summe null) und drei rechte Werte ρ_c(t) ∈ W = F₂^m (Summe null, je ungleich null). T_c = Spann der Endpunkttensoren ℓ_c(t) ⊗ ρ_c(t), r_c = dim T_c, w_c = dim W_c mit W_c = Spann der ρ_c(t). V₀ = T_0 ⊕ T_1 ⊕ T_2 hat Dimension 2m − 1, die Klassen [ℓ_1(t) ⊗ ρ_0(t)] bilden eine Basis von A ⊗ W modulo V₀. Bei 15 bleibt im Einrelationenfall b = 1, eine Ausnahmefarbe 0 mit Punktüberschuss e_0 = 1, die anderen Farben punktdirekt (e_1 = e_2 = 0), und (r, w) ∈ {((11,8,10),(9,8,9)), ((11,8,10),(9,8,10)), ((11,9,9),(9,9,9)), ((12,8,9),(10,8,9))}. Die eigentliche Tensorrelation der Ausnahmefarbe trifft mindestens sechs Punkte. Der markierte Teil ist punktdirekt, D_T ≥ 2N − 1, w_T ≥ N.
6. **Lemma S** (übernommen aus `chatgpt-typ-3000.md`, Fables Fassung): Für einen rechten Unterraum der Dimension w ist die Endpunktdimension D_T der Stellen mit Werten darin höchstens r − 3w − R(m − w), mit R(1) = 6, R(2) = 11, R(k) = 5k sonst.
7. **Die markierte Konstruktion** (übernommen aus `chatgpt-typ-3000/mark14.py`): formale rechte Erzeuger je Stelle, Quotient nach den Gruppengleichungen, Test von Klassenunabhängigkeit und Tensorrang, rechte Quotienten.

## 2. Die sechs Profile mit θ ≥ 1

**Hergeleitet aus 1.1–1.4.**

- 14.7 und 14.8 haben dieselben Werte (v, g, h*, n, s, d + e) = (5, 0, 0, 5, 0, 2). Nach Satz I liegen Schemata beider Profile in einer Klasse von Produktspannen, und jeder Vertreter mit d = 0 hätte das Profil (5,0,0,2,0,5,0). Q0 verlangt dann 30 = 6n ≤ 2m − 1 − g = 27. Das ist falsch. Also hat kein Schema dieser Klasse eine Basis mit d = 0, nach (H5) also θ ≥ 1.
- 15.9 und 15.10: dieselbe Rechnung mit (5, 0, 1, 5, 0, 2) und 30 ≤ 29. Ebenfalls θ ≥ 1.
- 14.3 und 15.3: Ein Vertreter mit d = 0 hätte das Profil 14.2 = (4,0,0,1,3,4,0) bzw. 15.2 = (4,0,0,1,4,4,0). Diese fallen (1.4). Also θ ≥ 1.

**Folgerung (hergeleitet).** Alle sechs Profile sind in jeder Basis nicht straff und haben d ≥ 1. Die straffe Maschine aus 1.5, das Quotientenlemma (§3) und der markierte Test (§4) sind auf sie nicht anwendbar.

**Warum ich sie nicht ausschließe (hergeleitet).** Der Weg wäre Fables Architektur für den Zweig θ ≥ 1 bei m = 13 (Paarbasis, aktive Kernterme, (K1)–(K8), (A1)–(A6)). Nach Fables eigener Tabelle in §9 der Architektur braucht sie bei m = 14 Lemma S mit dem exakten Rang ⟨3,2,13⟩ = 65, der hier nicht als gegeben gilt, und die Paarschranke π′ ≤ 3 neu gerechnet. Für 14.7, 14.8, 15.9, 15.10 müsste §6 dort mit π′ = d + ρ_x ≥ 1 neu aufgestellt werden. Das habe ich nicht getan. Zwei kürzere Versuche (Q0 auf Spann-Ebene; (Q) ohne Straffheit) tragen nicht; sie stehen in `versuche/V-M1415-moonshot-restprofile.md`.

## 3. Das Quotientenlemma (Q)

**Aussage (hergeleitet).** Sei ein straffes Schema wie in 1.5 gegeben. Für jeden rechten Unterraum U ≤ W und jede Farbe c′ mit den beiden anderen Farben c, c″ sei U′ = U + W_c′ und π: A ⊗ W → A ⊗ (W/U′) die Projektion. Dann

  A ⊗ (W/U′) = π(T_c) + π(T_c″).

Insbesondere: 3 · (m − dim U′) ≤ dim(T_c mod A ⊗ U) + dim(T_c″ mod A ⊗ U).

**Herleitung.** Für eine Ω-Stelle t sei R_t = Spann der ρ_c(t). Wegen ρ_0 + ρ_1 + ρ_2 = 0 ist dim R_t ≤ 2, und ℓ_t ⊗ R_t wird von den drei Endpunkttensoren und der Klasse ℓ_1 ⊗ ρ_0 erzeugt: Mit ℓ_2 = ℓ_0 + ℓ_1 und ρ_2 = ρ_0 + ρ_1 ist ℓ_2 ⊗ ρ_2 + ℓ_0 ⊗ ρ_0 + ℓ_1 ⊗ ρ_1 = ℓ_0 ⊗ ρ_1 + ℓ_1 ⊗ ρ_0, also liegen alle ℓ_a ⊗ ρ_b im Spann. Nach 1.5 ist A ⊗ W = V₀ + Spann der Klassen, und beides liegt in Σ_t ℓ_t ⊗ R_t. Also A ⊗ W = Σ_t ℓ_t ⊗ R_t. Modulo U′ wird ρ_c′(t) ∈ W_c′ zu null, also ρ̄_c(t) = ρ̄_c″(t) =: x_t, und π(ℓ_t ⊗ R_t) = ℓ_t ⊗ x_t. Da ℓ_c(t) und ℓ_c″(t) verschiedene Punkte ungleich null der Geraden ℓ_t sind, erzeugen sie ℓ_t, und ℓ_t ⊗ x_t wird von π(ℓ_c ⊗ ρ_c) und π(ℓ_c″ ⊗ ρ_c″) erzeugt. Summieren über t gibt die Gleichung. Die Ungleichung folgt aus U ⊆ U′.

**Form für markierte Daten (hergeleitet).** Sei U = W^T der Spann der rechten Werte der N markierten Stellen, w_T = dim U, ds_c der Rang ihrer Endpunkttensoren in Farbe c (diese liegen in A ⊗ U) und w^T_c = dim Spann der markierten ρ_c. Dann dim(T_c mod A ⊗ U) ≤ r_c − ds_c und dim U′ ≤ w_T + w_c′ − w^T_c′, also für jede Farbe c′:

  (Q)  3 · (m − w_T − w_c′ + w^T_c′) ≤ (r_c − ds_c) + (r_c″ − ds_c″).

**Kontrolle (nachgerechnet, `quotlemma_control.py`).** An den Katalogschemata der Längen 79, 84, 89 (Breiten 16, 17, 18; Dateien unter `erkundung/katalog-export/bausteine/`): Straffheit (m + 1 Ω-Stellen, Σ r_c = 2m − 1 = dim V₀, V₀ + Klassen = A ⊗ W), dann die Gleichung (Q) als exakte Dimensionsgleichheit für U = 0, für Spanne der Werte zufälliger Stellenmengen und für Spanne zufälliger Vektoren, je drei Farben: 1200 Tests je Breite, keine Abweichung.

## 4. Markierter Test bei m = 15

**Aufbau (hergeleitet aus 1.5 und 1.7; die Kernsumme m + 1 − r_0 − 1 und r_0 ≤ 12 übernommen aus `chatgpt-typ-3000.md` §5).** Die Summe der lokalen Stellenkerne der Ausnahmefarbe ist 16 − r_0 − 1: also 4 bei r_0 = 11 und 3 bei r_0 = 12. Bei r_0 = 12 gibt es genau drei markierte Punkte der Farbe 0 mit je einer lokalen Relation. Bei r_0 = 11 gibt es entweder vier markierte Punkte mit je einer Relation oder drei markierte Punkte, von denen einer zwei lokale Relationen trägt (im Programm „extra“). Bis auf GL(3,2) sind drei Punkte kollinear (1,2,3) oder ein Dreieck (1,2,4), vier Punkte enthalten drei kollineare (1,2,3,4) oder sind die affine Ergänzung einer Geraden (4,5,6,7). Weil die Tensorrelation mindestens sechs Punkte trifft, gibt es mindestens 6 − |H| unmarkierte Stellen, also N ≤ 16 − (6 − |H|).

**Programm `mark15.py` (nachgerechnet).** Verallgemeinerung von `mark14.py` mit denselben Rahmen- und Gruppenfiltern und derselben universellen Konstruktion. Neu:

- Punktmengen H mit drei oder vier Punkten, Flag „extra“;
- alle zulässigen rechten Dimensionen w_T mit N ≤ w_T, D_T ≥ 2N − 1, w_T ≤ D_T − N + 1 und Lemma S, D_T ≤ r − 3w_T − R(m − w_T); D_T wird vorab durch die Gruppenuntergrenzen abgeschätzt (Rang einer Gruppe mindestens die Hälfte ihrer Länge, aufgerundet; Farbe-0-Gruppe Länge minus eins, bei „extra“ eine Gruppe Länge minus zwei);
- Quotienten der Kodimension 0, 1 (alle Geraden) und 2. Ebenen werden nur gebildet, wenn alle drei ihrer Geraden die monotonen Bedingungen erfüllen (Gruppenrang mindestens halbe Länge, Kern der Farbe-0-Gruppen höchstens eins bzw. zwei, D_T ≥ 2N − 1, Klassen unabhängig modulo Endpunkten). Diese Bedingungen bleiben beim Übergang zu einem kleineren Quotienten erhalten (hergeleitet: Ränge fallen unter weiterer Projektion, eine Klassenrelation bleibt eine). Punktdirektheit gehört nicht dazu: Sie ist unter weiterer Projektion nicht monoton und wird erst im vollen Test verlangt. Ist die Liste der Geraden länger als 1500, wird die Ebenensuche aufgeschoben (Ausgabezeile DEFERRED) und in `planes15.py` nachgeholt;
- der volle Test verlangt zusätzlich: Kern jeder Farbe-0-Gruppe genau eins (bei „extra“ einmal zwei), ds_c ≤ r_c (Farbe 0: ≤ r_0 + 1), w^T_c ≤ w_c ≤ w^T_c + (m + 1 − N), w_T + w_i + w_j − w^T_i − w^T_j ≥ m für je zwei Farben, D_T gleich dem Endpunkt-Tensorrang (Punktdirektheit), D_T ≤ Lemma S, N − 1 ≤ D_T − w_T;
- danach (Q) aus §3.

Herkunft der Bedingungen: Gruppen-, Klassen-, Tensorrang-Bedingungen und N − 1 ≤ D_T − w_T wie in `mark14.py` (übernommen). Hergeleitet sind die Spannschranken: Jede unmarkierte Stelle erhöht w_c um höchstens eins; je zwei Farben erzeugen zusammen mit W^T ganz W, weil die drei Werte jeder Stelle die Summe null haben. In Farbe 0 lässt das Programm ds_0 ≤ r_0 + 1 zu (Punktüberschuss); das ist schwächer als nötig und schadet nicht.

**Positive Kontrolle bei 14 (nachgerechnet, `control.out`).** `mark15.py control` gibt bei m = 14, r = (11,8,8), w = (9,8,8) dieselbe Tabelle wie `mark14.py`: H = (1,2,3): (N, w_T) = (9,9) zweimal vier Datensätze, (10,10) 36, (11,12) zwölf, (12,14) einer; H = (1,2,4): zwei.

**Ergebnisse bei 15 (nachgerechnet, `m15-case0.out` bis `m15-case3.out`).** Schlüssel: (N, w_T, (ds_0, ds_1, ds_2), (w^T_0, w^T_1, w^T_2)). Nur Zeilen mit Datensätzen:

| Fall (r; w) | H | vor (Q) | nach (Q) |
|---|---|---|---|
| (11,8,10); (9,8,9) | (1,2,3) | (9,9,(6,5,6)) ×4 | – |
| | (1,2,4) | (9,9,(6,5,6)) ×1 | – |
| (11,8,10); (9,8,10) | (1,2,3) | (9,9,(6,5,6)) ×4 | – |
| | (1,2,4) | (9,9,(6,5,6)) ×1 | – |
| | (4,5,6,7) | (9,9,(5,6,6)) ×8, (10,10,(6,6,7)) ×36, (11,12,(7,7,8)) ×12, (12,14,(8,8,9)) ×1 | (11,12,(7,7,8)) ×12, (12,14,(8,8,9)) ×1 |
| (11,9,9); (9,9,9) | (1,2,3) | (9,9) ×4 + ×4, (10,10) ×36, (11,12) ×12, (12,14) ×1 | – |
| | (1,2,3) extra | (11,11,(7,7,7)) ×48, (12,13,(8,8,8)) ×6 | – |
| | (1,2,4) | (9,9) ×2 | – |
| | (4,5,6,7) | (9,9,(5,6,6)) ×8, (10,10,(6,6,7)) ×36, (10,10,(6,7,6)) ×36, (11,11,(7,7,7)) ×96, (11,12,(7,7,8)) ×12, (11,12,(7,8,7)) ×12, (12,13,(8,8,8)) ×12, (12,14,(8,8,9)) ×1, (12,14,(8,9,8)) ×1 | (9,9,(5,6,6)) ×8, (11,12,(7,7,8)) ×12, (11,12,(7,8,7)) ×12, (12,14,(8,8,9)) ×1, (12,14,(8,9,8)) ×1 |
| (12,8,9); (10,8,9) | (1,2,3) | (9,9) ×4 + ×4, (10,10) ×36, (11,12) ×12, (12,14) ×1 | (9,9,(6,5,6)) ×4, (11,12,(8,7,7)) ×12, (12,14,(9,8,8)) ×1 |
| | (1,2,4) | (9,9) ×2 | (9,9,(6,5,6)) ×1 |

In allen anderen Zeilen (H = (1,2,3,4) stets, „extra“ in den Fällen mit r_0 = 11 außer der genannten Zeile) gibt es schon vor (Q) keinen Datensatz. Bei r_0 = 12 sind nach dem Aufbau nur drei markierte Punkte und kein „extra“ möglich. Die markierten Werte und Rahmen aller Datensätze nach (Q) stehen in `survivors-0.json` bis `survivors-3.json`.

## 5. Ebenenquotienten der aufgeschobenen Zwölferrahmen

**Nachgerechnet (`planes15.py`, `planes15-case0.out` bis `planes15-case2.out`).** Aufgeschoben werden in den drei Fällen mit r_0 = 11 und H = (4,5,6,7) genau zwei Rahmenmengen mit zwölf Stellen (universelle rechte Dimension 14, die beiden symmetrischen Mengen in `planes15.py`). Für sie bestehen 11 518 Geraden die monotonen Bedingungen (davon 24, die ohne Punktdirektheit bestehen, mit ihr nicht); es gibt 15 242 584 Ebenen, deren drei Geraden alle bestehen. `planes15.py` rechnet für jede die Gruppenränge, Farbspannen und D_T aus der Mitgliedschaft der drei Vektoren der Ebene in den Gruppenspannen und prüft dann (Q) und den vollen Test. Ergebnis: Jede dieser Ebenen scheitert an der D_T-Bedingung (D_T ≥ 2N − 1, D_T ≤ Lemma S, N − 1 ≤ D_T − w_T); kein Datensatz.

**Gegenprobe (nachgerechnet, `planes15_check.py`).** An 3000 zufälligen Ebenen je Rahmenmenge stimmen die so berechneten Ränge und Spannen mit dem expliziten Quotienten überein.

## 6. Die Zwölferdatensätze (N = 12, w_T = 14) von Hand

Hier ist k̄ = m − w_T = 1 und es gibt M = 16 − 12 = 4 unmarkierte Stellen.

**Drei Hilfssätze (hergeleitet aus 1.5).**

- **Sättigung.** Ist ds_c = r_c für eine punktdirekte Farbe c, so ist T_c der markierte Anteil. Wegen der Punktdirektheit (T_c = ⊕_P P ⊗ G_{P,c}) liegt dann der Farbe-c-Punkt jeder unmarkierten Stelle unter den markierten Farbe-c-Punkten.
- **Ein Überschuss.** Ist ds_c = r_c − 1 für eine punktdirekte Farbe c, so gibt es höchstens einen Punkt P* außerhalb der markierten Farbe-c-Punkte, und alle unmarkierten Stellen mit Farbe-c-Punkt außerhalb tragen den Punkt P* und denselben Wert u* (ρ_c ≠ 0, dim G_{P*,c} ≤ 1).
- **Klassenpaar.** Haben zwei verschiedene Stellen den Farbe-c-Endpunkt P* ⊗ u* und die Farbe-0-Punkte P und P + P*, so ist die Summe ihrer Klassen in V₀. Denn modulo V₀ ist jede Klasse gleich ℓ_a ⊗ ρ_b für jedes Paar a ≠ b (Rechnung aus §3), hier also P ⊗ u* und (P + P*) ⊗ u*, deren Summe P* ⊗ u* ∈ T_c ⊆ V₀ ist. Das widerspricht der Unabhängigkeit der Klassen.

Dazu: Die Tensorrelation der Ausnahmefarbe trifft mindestens sechs Punkte (1.5), also gibt es mindestens 6 − |H| verschiedene unmarkierte Farbe-0-Punkte außerhalb von H.

**Fall (11,9,9); (9,9,9), Schlüssel (12,14,(8,8,9)) (hergeleitet).** Markierte Punkte: Farbe 0 und 1 auf {4,5,6,7}, Farbe 2 auf {1,2,3} (aus `survivors-2.json`). Farbe 2 ist gesättigt (ds_2 = 9 = r_2), Farbe 1 hat einen Überschuss (8 = 9 − 1). Mindestens zwei unmarkierte Stellen haben Farbe-0-Punkte P ≠ P′ in {1,2,3}. Ihr Farbe-2-Punkt liegt in {1,2,3}, also liegt die Stelle auf der Geraden {1,2,3}, und ihr Farbe-1-Punkt liegt dort, also nicht unter den markierten Farbe-1-Punkten {4,5,6,7}. Er ist P* ∈ {1,2,3} mit Wert u*. Die Farbe-0-Punkte sind dann die beiden anderen Punkte der Geraden, P und P + P*. Klassenpaar: Widerspruch.

**Fall (11,9,9); (9,9,9), Schlüssel (12,14,(8,9,8)) (hergeleitet).** Dasselbe mit vertauschten Farben 1 und 2.

**Fall (12,8,9); (10,8,9), Schlüssel (12,14,(9,8,8)), H = (1,2,3) (hergeleitet).** Markierte Punkte: Farbe 0 auf {1,2,3}, Farben 1 und 2 auf {4,5,6,7}. Farbe 1 gesättigt (8 = r_1), Farbe 2 ein Überschuss (8 = 9 − 1). Mindestens drei unmarkierte Stellen haben verschiedene Farbe-0-Punkte in {4,5,6,7}. Ihr Farbe-1-Punkt liegt in {4,5,6,7}, also ist ihr Farbe-2-Punkt als Summe zweier verschiedener Punkte von {4,5,6,7} in {1,2,3}, nicht markiert, also P* mit Wert u*. Durch P* ∈ {1,2,3} gehen nur zwei Geraden, die {4,5,6,7} treffen. Von drei verschiedenen Farbe-0-Punkten liegen zwei auf derselben, also sind sie P und P + P*. Klassenpaar: Widerspruch.

**Fall (11,8,10); (9,8,10), Schlüssel (12,14,(8,8,9)): offen (hergeleitet).** Markierte Punkte: Farbe 0 und 1 auf {4,5,6,7}, Farbe 2 auf {1,2,3}. Farbe 1 gesättigt (8 = r_1), Farbe 2 ein Überschuss (9 = 10 − 1), Farbe 0 drei freie Dimensionen. Mindestens zwei unmarkierte Stellen haben Farbe-0-Punkte P ≠ P′ in {1,2,3}, Farbe-1-Punkt in {4,5,6,7}, Farbe-2-Punkt also in {4,5,6,7}, d. h. P* ∈ {4,5,6,7}. Durch den affinen Punkt P* geht je Punkt von {1,2,3} genau eine Gerade, also ist P′ ≠ P + P*. Das Klassenpaar greift nicht. (Q) hat hier Spielraum (§7).

## 7. Der genaue Rest

**Nachgerechnet und hergeleitet.** Vom Einrelationenrest von 15.1 bleiben genau die folgenden 62 markierten Datensätze. Spalten: Fall, Menge H der markierten Farbe-0-Punkte, Schlüssel (N, w_T, ds, w^T), Anzahl, markierte Punkte je Farbe (aus den JSON-Dateien), M = 16 − N unmarkierte Stellen, k̄ = m − w_T, r − ds, w − w^T, und (Q) als Paare (linke Seite, rechte Seite) für c′ = 0, 1, 2.

| Bauart | Fall (r; w) | H | Schlüssel | Anz. | Punkte Farbe 0 / 1 / 2 | M | k̄ | r − ds | w − w^T | (Q) |
|---|---|---|---|---|---|---|---|---|---|---|
| α | (11,8,10); (9,8,10) | (4,5,6,7) | (11,12,(7,7,8),(7,7,8)) | 12 | {4..7} / {4..7} / {1,2,3} | 5 | 3 | (4,1,2) | (2,1,2) | (3,3), (6,6), (3,5) |
| α | (11,9,9); (9,9,9) | (4,5,6,7) | (11,12,(7,7,8),(7,7,8)) | 12 | {4..7} / {4..7} / {1,2,3} | 5 | 3 | (4,2,1) | (2,2,1) | (3,3), (3,5), (6,6) |
| α | (11,9,9); (9,9,9) | (4,5,6,7) | (11,12,(7,8,7),(7,8,7)) | 12 | {4..7} / {1,2,3} / {4..7} | 5 | 3 | (4,1,2) | (2,1,2) | (3,3), (6,6), (3,5) |
| α | (12,8,9); (10,8,9) | (1,2,3) | (11,12,(8,7,7),(8,7,7)) | 12 | {1,2,3} / {4..7} / {4..7} | 5 | 3 | (4,1,2) | (2,1,2) | (3,3), (6,6), (3,5) |
| β | (11,9,9); (9,9,9) | (4,5,6,7) | (9,9,(5,6,6),(5,6,6)) | 8 | {4..7} / {1,2,3} / Dreiermenge aus {4..7}, oder Farben 1 und 2 vertauscht (je vier) | 7 | 6 | (6,3,3) | (4,3,3) | (6,6), (9,9), (9,9) |
| β | (12,8,9); (10,8,9) | (1,2,3) | (9,9,(6,5,6),(6,5,6)) | 4 | {1,2,3} / {4..7} / Dreiermenge aus {4..7} | 7 | 6 | (6,3,3) | (4,3,3) | (6,6), (9,9), (9,9) |
| β | (12,8,9); (10,8,9) | (1,2,4) | (9,9,(6,5,6),(6,5,6)) | 1 | {1,2,4} / {1,2,4,7} / {3,5,6} | 7 | 6 | (6,3,3) | (4,3,3) | (6,6), (9,9), (9,9) |
| γ | (11,8,10); (9,8,10) | (4,5,6,7) | (12,14,(8,8,9),(8,8,9)) | 1 | {4..7} / {4..7} / {1,2,3} | 4 | 1 | (3,0,1) | (1,0,1) | (0,1), (3,4), (0,3) |

Summe: 12 + 12 + 12 + 12 + 8 + 4 + 1 + 1 = 62.

**Was über den Rest bekannt ist (hergeleitet).** In α ist (Q) für zwei Farben c′ mit Gleichheit erfüllt, in β für alle drei. Gleichheit in (Q) für c′ heißt, dass jede Ungleichung der Kette in §3 scharf ist: W^T ∩ W_c′ ist genau der Spann der markierten Farbe-c′-Werte; T_c ∩ (A ⊗ W^T) ist genau der markierte Anteil von T_c, ebenso für c″; und die Bilder von T_c und T_c″ modulo U′ schneiden sich nur in null. Einen Widerspruch habe ich daraus nicht gewonnen; die Zähl- und Spannbedingungen im Quotienten W/W^T allein ergeben keinen Widerspruch, soweit ich sie von Hand durchgegangen bin (`versuche/V-M1415-moonshot-restprofile.md`, Punkt 3).

**Vermutet.** α und β fallen mit einem Fortsetzungstest, der Sättigung, Punktdirektheit und gleiche Werte über W (nicht nur modulo W^T) wie in §6 benutzt, also mit einem Universalraum über die M unmarkierten Stellen. γ im Fall (11,8,10); (9,8,10) fällt vermutlich mit einem Zusatzargument über die drei freien Dimensionen der Farbe 0.

## 8. Nebenbefund bei m = 14

**Nachgerechnet (`control.out`).** Wendet man (Q) auf die Tabelle von `mark14.py` an (m = 14, r = (11,8,8), w = (9,8,8)), bleibt nur (12,14,(9,8,8)) bei H = (1,2,3). Die Datensätze mit N = 9, 10, 11 und beide mit H = (1,2,4) fallen schon an (Q). Für den Zwölfer steht in `chatgpt-typ-3000.md` §5 der Schluss über die affine Ergänzung (übernommen). Das ist ein unabhängiger zweiter Weg für drei der vier Fortsetzungsschlüsse dort, kein neues Ergebnis bei 14.

## 9. Programme, Reproduktion, Verbrauch

**Dateien** in `erkundung/char2-allgemein/opus56-moonshot-m14-m15/`:

| Datei | Inhalt |
|---|---|
| `mark15.py` | markierter Test (§4), Kontrolle bei 14 |
| `quotlemma_control.py` | Kontrolle von (Q) an den Katalogschemata (§3) |
| `planes15.py` | Ebenenquotienten der aufgeschobenen Zwölferrahmen (§5) |
| `planes15_check.py` | Gegenprobe der Mitgliedschaftsrechnung (§5) |
| `run.sh` | ruft alles auf; Ausgaben `*.out`, `survivors-*.json`, Gesamtausgabe `lauf.txt`, Zeit `zeit.txt` |

**Rechenblöcke (zehn, jeder unter 30 Minuten).** (1) markierter Test, Kontrolle bei 14; (2) erster Lauf bei 15 ohne (Q); (3) Kontrolle mit (Q); (4) Lauf bei 15 mit allen Ebenen, abgebrochen wegen Laufzeit; (5) Lauf bei 15 mit Aufschub; (6) Lauf bei 15 mit Vorabschranke für D_T; (7) erste Fassung von `planes15.py`, fehlerhaft (falsche Farbe in der Gruppenspanne, siehe `versuche/`); (8) korrigierte Fassung; (9) Gesamtlauf über `run.sh`; (10) Gesamtlauf nach der Korrektur des Geradenfilters (Punktdirektheit aus den monotonen Bedingungen genommen, §4), 9 min 53 s. Die Ausgaben in diesem Ordner stammen aus Block (10). Die Korrektur betrifft nur die beiden aufgeschobenen Zwölferrahmen (je 24 zusätzliche Geraden, 104 312 zusätzliche Ebenen); die Tabellen nach (Q) und die JSON-Dateien sind gleich wie in Block (9) (nachgerechnet, Vergleich der Ausgaben). Dazu einige Kurzläufe von höchstens wenigen Sekunden (Fehlersuche und Läufe von `quotlemma_control.py` und `planes15_check.py`, Auszählung der JSON-Dateien, Syntaxprüfung).

**Weitere Angaben.** Keine Subagenten, keine Fremdmodell-Anfragen.

## 10. Gelesen, Offenlegung

**Gelesen:** `CLAUDE.md`, der Auftrag, `versuche/README.md`, `versuche/V-M13-beweisarchitektur.md`, `versuche/V-C12-moonshot-einheitlicher-hebel.md`, `erkundung/char2-allgemein/begleitchat-lesenotiz-m17.md`, `chatgpt-m15-frobenius-koszul.md`, `chatgpt-f2-kubik-m12-15.md`, `chatgpt-restprofile-9-11.md` §§0–4, `chatgpt-typ-3000.md` mit `chatgpt-typ-3000/mark14.py` und Ausgabe, `chatgpt-typ-4001.md` (Kopf und Schluss), `chatgpt-a13-restfall.md`, `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md` (mit §9), `erkundung/moonshots/3213-fanokern/begleitchat-lesenotiz.md` (Schluss), `erkundung/char2-allgemein/a10-a12/opus-binaerer-schritt-m10-12.md` §§1–2, `a10-a12/fable-beweisarchitektur.md` §§1–6, die drei Katalogdateien aus §3. Von `PROTOKOLL.md` und `STATUS.md` nur Überschriften bzw. Kopf; `LOG.md` nicht.

**Offenlegung.** Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Alle übernommenen Eingänge sind Texte ohne Status unter `erkundung/`; die Ergebnisse dieses Berichts hängen an ihnen.
