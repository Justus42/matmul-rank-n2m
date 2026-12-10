Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von DB1–DB6 in `chatgpt-a9-k3-drei-blaetter.md`

| Kontrollpunkt | Urteil | Korrektur |
|---|---|---|
| 1. DB1: Wurzellage, Häufigkeiten, TC1/TC2 | trägt | Keine inhaltliche. Die Begründung für TC1 lässt sich schärfer fassen: L_C liegt an keinem der beiden Bezugszentren, und die Gegenenden der inneren Slots sind selbst skalar. |
| 2. DB2: zwei eigene E-Parameter | trägt | keine |
| 3. DB3: ein eigener E-Parameter | trägt | Tabellenzeile „Signatur (4)“: Die gemeinsame E-Markierung schließt nur L_B und L_C als zweite Ausnahme aus. Für L_A braucht man die Zählung m(u)=3 aus dem Fließtext. Der Satz „γ_H ≠ a“ in DB5 ist überflüssig. |
| 4. DB4: Grad-3-Ersatz für KK2, k_X ≠ 0 | trägt | Das Argument liefert mehr als positiven Rang: Der Kern der Sternrestriktion hat Dimension höchstens eins. |
| 5. DB5, DB6: gemeinsamer Wert u, u-Sperre, Achsenwahl, Schluss | trägt | DB6, zweites Argument im A-Stern-Fall: Der letzte Schritt (übrig bleiben höchstens drei aktive Λ-Geraden, gegen RS6) gehört ausgeschrieben. |

**hergeleitet (Prosa)** — Gesamtbild: Ich habe die Schritte DB1–DB6 einzeln nachvollzogen und keinen Fehler gefunden. Unter den übernommenen Eingängen (TK1, TK3, TK5′, TC4, RS, SE, KK1–KK8, ES1–ES6) ergibt sich für K₃ mit drei Blättern dieselbe Kette wie in der Datei. Das Dreieck und jede Zweier-Signatur des Sterns fallen durch die E-Punktzählung. Bei genau einem häufigen Wert bleibt bis auf Umbenennung nur die Lage aus der DB3-Tabelle. Diese fällt durch die Kette k_X ≠ 0, γ_H = u, u-Sperre und Achsenwahl. Die Korrekturen in der Tabelle betreffen nur die Darstellung.

**gerechnet (Programm)** — Zwei Kontrollrechnungen (Abschnitt 6, Anhänge A und B):

- Eine Aufzählung aller Gleichheitsmuster der 18 Markierungsparameter unter TK1 und den Filtern TK3, TK5′(2),(3) und TC4. Sie bestätigt die Listen in DB1–DB3. Eine zweite, unabhängig geschriebene Aufzählung kommt auf dieselben Muster.
- Ein lokales Quotientenmodell der vollen RE1-Bedingung an den drei Zentren für den Resttyp. Es reproduziert dim N = 3 bei Blattrichtung (CC §4.2) und gibt nach der u-Sperre höchstens zwei. Eine Gegenprobe über ein gemeinsames Gleichungssystem liefert dieselben Werte.

**offen** — Die Gegenlesung ist nur so belastbar wie die übernommenen Eingänge, insbesondere TK3, TK5′, TC4, KK1, KK3, RS4–RS6 und RE1. Ein Ausschluss des ganzen Tripels (6,3,1) folgt nur zusammen mit den Ausschlüssen der anderen Außenformen. Darüber urteile ich hier nicht.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Commit `001101d7e36a4118e021f4fee9f1bd20ca12c4a2`. Gelesen (Pfade unter `erkundung/char2-allgemein/claude/`, außer CLAUDE.md):

| Kürzel | Datei | Umfang, Blob |
|---|---|---|
| Auftrag | `auftrag-opus-gegenlesung-a9-k3-drei-blaetter.md` | ganz, 8b069069 |
| — | `CLAUDE.md` | ganz, 1152cc52 |
| DB | `chatgpt-a9-k3-drei-blaetter.md` | ganz, 2dde00d2 |
| KK | `chatgpt-a9-kopplung-k.md` | ganz, 34939bd4 |
| ES | `chatgpt-a9-einer-signaturen.md` | ganz, bcc4b270 |
| TK | `chatgpt-a9-tau-kollisionen.md` | ganz (verlangt TK1, TK3), 7c61ac44 |
| TC | `chatgpt-a9-teilkollisionen.md` | ganz (verlangt TC1–TC4), 2188cbfd |
| GT | `chatgpt-gegenlesung-a9-tk5-strich.md` | ganz, de5f86ca |
| SE | `chatgpt-a9-sechs-drei-eins.md` | ganz (verlangt Notation, SE1), 1e95031b |
| CC | `claudecode-a9-se9-system.md` | nur §4, e7d86ab7 |
| OB | `opus-gegenlesung-a9-bc1-drei-formen.md` | §5 und die Funktionen `placements_two`, `placement_one` aus Anhang A, be3c6d87 |

**hergeleitet (Prosa)** — Offenlegung:

- TK, TC und SE habe ich ganz gelesen, obwohl der Auftrag nur Teile verlangt. Nach ihrem Wortlaut sind die Abschnitte ganze Dateien oder unklar abgegrenzt. Mathematisch gehen nur TK1–TK3, TC1–TC4, die SE-Notation und SE1 ein.
- Bei der Suche nach `bmcheck.py` hat ein `grep` die Dateinamen einiger `pruefung-*.md` ausgegeben. Ihren Inhalt habe ich nicht geöffnet. Ebenso nicht `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, die Übergaben und `erkundung/lage-n2m.md`.
- Aus OB habe ich nur die Belegungsregeln abgeglichen. Mein Code baut nicht auf `bmcheck.py` auf, sondern ist neu geschrieben.
- Kein Gesprächskontext früherer Sitzungen eingeblendet.

**hergeleitet (Prosa)** — Verbrauch: keine Subagenten, keine Fremdmodelle, ein Rechenblock von zusammen unter fünf Minuten. Ein erster Lauf von `k3local.py` mit allen 257² Richtungspaaren je Zentrum war zu breit. Ich habe ihn nach etwa zwei Minuten abgebrochen und durch die Fassung in Anhang A ersetzt.

**übernommen (Quelle)** — Bezeichnungen wie in DB. Die Zentren A, B, C sind Zweierblöcke vom Grad drei, die Blätter L_X = XZ_X enden in Einerblöcken Z_X. Jede Λ-Gerade hat zwei Außenmarkierungen und eine E-Markierung. Das „Ziel an X“ einer Kante ist ihr Markierungsparameter τ_{L,X} an X, das „Komplement“ eines Blatts sein Parameter p_X am Einerblock. Häufig heißt m(β) ≥ 3.

## 1. Kontrollpunkt 1: DB1

**hergeleitet (Prosa)** — *Nur Dreieck und Stern.* Alle drei Zentren haben drei verschiedene Λ-Eigenlinien in einem zweidimensionalen Block, sind also skalar. An einer Kante XY gilt nach TK1 r_X = {τ_Y, τ_M} und r_Y = {τ_X, τ_M}. Die drei Parameter sind verschieden, also r_X ∩ r_Y = {τ_M} und r_X ≠ r_Y. In K₃ ist jedes Zentrenpaar verbunden. Setze r_A = {u,a}, r_B = {u,b}, a ≠ b. Enthält r_C den Wert u, so ist r_C = {u,c} mit c ∉ {a,b} (sonst r_C = r_A bzw. r_B): Stern. Sonst muss r_C je ein Element aus r_A∖{u} und r_B∖{u} enthalten, also r_C = {a,b}: Dreieck. Die Liste ist vollständig.

**hergeleitet (Prosa)** — *Stern.* Für AB gilt τ_M ∈ r_A ∩ r_B = {u}, τ_B = a und τ_A = b. Das Außenpaar ist {a,b}, das Ziel an X ist a_Y, wie in DB. Am Blatt L_X ist r_X = {p_X, τ_M}, also p_X ∈ r_X, und das Ziel t_X liegt außerhalb r_X. Damit stimmt die Häufigkeitsformel:

- u kommt in keinem inneren Paar vor und nie als Ziel, also m(u) = #{p_X = u}.
- a_X kommt zweimal innen vor. Hinzu kommen p_X = a_X sowie die Ziele t_Y = a_X der anderen Blätter. p_Y ∈ {u, a_Y} trifft a_X nicht, ebenso t_X ∉ r_X.
- Ein neuer Wert s kommt nur als Ziel vor.

Ist ein Komplement sekundär, wird dieser Wert häufig. Sonst sind alle Komplemente u und m(u) = 3. Die Nullsignatur entfällt.

**hergeleitet (Prosa)** — *Dreieck und Kandidatenliste.* r_A = {u,v}, r_B = {u,w}, r_C = {v,w}. Die inneren Kanten haben die Außenpaare {v,w}, {u,w}, {u,v} mit den E-Parametern u, v, w. Jeder Wert beginnt mit Häufigkeit zwei. Die drei Komplemente liegen in r_A, r_B, r_C. Wegen r_A ∩ r_B ∩ r_C = ∅ sind sie nicht alle gleich, also werden mindestens zwei Werte häufig. Nach TK3 sind es genau zwei, x und y. Der dritte Wert z darf in keinem Zusatzslot stehen, ein neuer Wert höchstens zweimal.

- Das Zentrum mit Paar {x,z} hat das Komplement x und das Ziel y oder einen neuen Wert.
- Das Zentrum mit Paar {y,z} hat das Komplement y und das Ziel x oder einen neuen Wert.
- Das Zentrum mit Paar {x,y} hat das Komplement x oder y und ein neues Ziel.

Das ergibt genau (3,4), (3,5), (4,4), (4,5). Die Rechnung bestätigt das mit 54 Mustern, alle zwei-häufig, und keine weitere Signatur (Anhang B).

**hergeleitet (Prosa)** — *TC1 und TC2.* TC1 setzt zwei Bezugszentren vom Grad 4 und 3 voraus, an denen alle übrigen Kanten liegen. Hier liegt L_C an keinem der Zentren A, B. Zudem sind die Gegenenden von AC und BC skalar, was zusätzliche Bindungen gibt. TC1 ist also nicht wörtlich anwendbar, und die Sternformel ersetzt es richtig. Die Begründung in DB („AB plus die zwei übrigen Sterne …“) ist knapp, trifft aber zu. TC2 lebt davon, dass vier gewählte Zeilen bei Rang ≤ 3 abhängig sein müssen. Hier gibt es nur drei Zentren. Drei Zeilen dürfen bei Rang ≤ 3 unabhängig sein, also liefert TC2 nichts. Das passt zu CC §4.2 (generisch dim N = 3) und zu Abschnitt 6. Urteil: trägt.

## 2. Kontrollpunkt 2: DB2

**hergeleitet (Prosa)** — *Dreieck.* Die zwei häufigen Werte sind nach TK3 eigene E-Parameter. E hat höchstens zwei, also R_E = {x,y} ⊂ {u,v,w}. Jede Zweiermenge aus {u,v,w} ist eines der Paare r_A, r_B, r_C. An diesem Zentrum X liegt das Ziel jeder der drei Kanten außerhalb r_X = R_E. Ihr Außenpaar ist also ≠ R_E. Nach TK5′(2) markieren sie E an den eigenen Punkten. Ihre E-Schnittpunkte sind paarweise verschieden: Sie gehen durch X ∉ E und sind verschiedene Geraden. Drei Punkte passen nicht in zwei. Das trägt.

**hergeleitet (Prosa)** — *Stern, Verallgemeinerung von BM1.* An jedem Zentrum X gehen drei Geraden mit paarweise verschiedenen E-Punkten durch. Höchstens zwei davon sind eigene Punkte. Also markiert mindestens eine Kante an einem nicht eigenen Punkt und hat nach TK5′(2) das Außenpaar R_E. Das Außenpaar einer Kante durch X ist {τ_X, τ_anderes}. Dabei gilt τ_X ∉ r_X und τ_anderes ∈ r_X, denn r_X ist die Menge der beiden anderen Parameter der Kante. Also |R_E ∩ r_X| = 1, und zwar für jedes X.

**hergeleitet (Prosa)** — Folgerung für R_E: Ohne u müsste R_E die drei verschiedenen Werte a, b, c enthalten. Mit u ist das zweite Element keines von a, b, c, also R_E = {u,s} mit neuem s. Die inneren Paare {a,b}, {a,c}, {b,c} sind ≠ R_E. Je zwei innere Kanten teilen ein Zentrum außerhalb E, also haben sie paarweise verschiedene E-Punkte. Drei Punkte passen nicht in zwei.

**hergeleitet (Prosa)** — Der Schluss braucht weder Kapazitäten noch die Paarbedingung aus TK5′(3), nur TK5′(2) und die Inzidenz. Die zwei eigenen Punkte gelten global für alle drei Sterne. Das ist der in DB genannte gemeinsame Charakter. Rechnung: Von 136 zwei-häufigen Sternmustern verletzen 135 schon |R_E ∩ r_X| = 1. Das eine verbleibende hat R_E = {u,s} mit allen Komplementen u und allen Zielen s. Es fällt an den inneren Kanten. Urteil: trägt.

## 3. Kontrollpunkt 3: DB3

**hergeleitet (Prosa)** — *TC4 bei drei skalaren Zentren.* Der Beweis von TC4 benutzt nur E-interne Eingänge:

- TK3 und TK5′(b): Zweierblöcke auf E sind eigene Punkte, eigene Einerblöcke tragen kein Λ.
- C9/C10 für z_{E,P} ≠ 0 auf nicht eigenen Blöcken.
- h_E(β) liegt allein am Punkt P_β.
- Die E-Projektionsunabhängigkeit, also höchstens zwei Λ-Richtungen am eigenen Zweierblock.

Die einzige graphische Zutat ist die Aussage, dass zwei Geraden mit gemeinsamem Außenknoten keinen weiteren gemeinsamen Punkt haben. Sie gilt allgemein. Grad 4 kommt nicht vor. TC4 gilt also hier: Bei genau einem häufigen Wert β hat E genau eine eigene Markierung. Ist die Markierung zweifach, sind nach TC4 erster Teil beide Werte häufig. Alle β-freien Kanten markieren am Punkt P_β, höchstens zwei, also m(β) ≥ 4.

**hergeleitet (Prosa)** — *Ausschluss von u und neuen Werten.* m(u) ≤ 3 und m(s) ≤ 3 folgen direkt aus der Formel. Alternativ sind bei β = u alle drei inneren Kanten u-frei, also drei Ausnahmen. Daher ist β ein sekundärer Wert, etwa a. Das trägt.

**hergeleitet (Prosa)** — *Parametertabelle.* BC ist a-frei, also eine Ausnahme bei P_a. L_B ist a-frei genau dann, wenn t_B ≠ a, denn p_B ∈ {u,b}. Wäre L_B ebenfalls Ausnahme, gingen BC und L_B durch B und P_a, wären also gleich. Also t_B = a, ebenso t_C = a. Dann gilt:

- m(b) = 2 + [p_B = b] + [t_A = b], denn t_C = a. Nicht häufig verlangt p_B = u und t_A ≠ b. Ebenso p_C = u und t_A ≠ c.
- Mit p_A = u wäre m(u) = 3, also gäbe es einen zweiten häufigen Wert. Damit p_A = a und t_A = s ∉ {u,a,b,c}.
- m(a) = 2 + 1 + 2 = 5, alle anderen Werte höchstens zwei.

Die Tabelle in DB stimmt Zeile für Zeile, einschließlich der E-Parameter. L_A hat den E-Parameter u, als zweite Wurzel von r_A neben p_A = a. L_B, L_C haben b, c. (6) ist unmöglich, weil BC stets a-frei ist. (4) ist unmöglich: Als zweite Ausnahme kommt nur L_A mit p_A = u in Frage, und dann ist m(u) = 3. P_a trägt eine Λ-Richtung, ist also nach TK5′(b) ein eigener Zweierblock. Nach TC4 (m = 5) hat er genau diese eine. Rechnung: Von den ein-häufigen Sternmustern bleiben genau drei, nämlich β = a, b, c je einmal. Das Muster für β = a ist zeichengleich die DB-Tabelle (Anhang B). Urteil: trägt.

**hergeleitet (Prosa)** — Korrektur zur Übersichtstabelle von DB, Zeile „Signatur (4)“: Die gemeinsame E-Markierung der zwei Ausnahmen schließt nur L_B und L_C aus. Die Wahl L_A fällt durch m(u) = 3, wie der Fließtext von DB3 richtig sagt. Sie gehört dann zum Zwei-häufig-Fall DB2. Inhaltlich fehlt nichts.

**hergeleitet (Prosa)** — Der lokale Quotiententest am Ende von DB3 stimmt. Mit k_X in Blattrichtung bleiben an jedem Zentrum die zwei inneren Richtungen mit verschiedenen Zielen sichtbar:

- an A: b und c,
- an B: a und c,
- an C: a und b.

Der Rang ist zwei, also sind die inneren Koeffizienten null und N ist der Spann der drei Blätter. Abschnitt 6 reproduziert das.

## 4. Kontrollpunkt 4: DB4

**hergeleitet (Prosa)** — *Grad-3-Ersatz für KK2.* Liegt c ∈ R_Δ im Kern der Restriktion auf den X-Stern, ist sein Λ-Träger in {YZ, L_Y, L_Z} enthalten. Hat dieser Kern Dimension ≥ 2, gibt es ein c ≠ 0 darin mit c_{L_Z} = 0. Sein Λ-Träger liegt dann in {YZ, L_Y}, zwei Geraden durch Y. KK1 verbietet das. Benutzt wird nur, dass Y ein Zweierblock ist und deshalb von allen H gemieden wird. Das gilt hier, KK1 hängt nicht an den Namen A, B der K₂-Form. Also hat der Kern Dimension ≤ 1, und der Rang ist ≥ dim R_Δ − 1 ≥ 1. DB nennt nur „positiven Rang“. Das reicht für alles Weitere, ist aber schwächer als das, was das Argument gibt. Die A-Injektivität aus KK2 ist hier wirklich nicht zu haben: Der Komplementärgraph hat drei Kanten, und ein zweidimensionaler Kern erlaubt nur eine zusätzliche Nullsetzung.

**hergeleitet (Prosa)** — *k_X ≠ 0.* An X ist z_{E,X} = 0, denn z_E ∈ X_E. Weiter gilt z_{H,X} = s_H k_X / n_H(X), denn H meidet X. Bei k_X = 0 bleibt nach RE1 Σ c_L (x + τ_{L,X}) u_{L,X} = 0 über die drei Sterngeraden, für jedes c ∈ R. Die drei Richtungen sind paarweise unabhängig in Dimension zwei. Der Leitkoeffizient erzwingt also (c_L) in einer Linie mit vollem Träger, der konstante Koeffizient ebenso (τ_L c_L). Bei c ≠ 0 folgt τ_L = λ für alle drei L. Die inneren Ziele an X sind im Stern verschieden. Also ist der ganze Stern in jeder Relation null, gegen den positiven Rang. Das trägt, für alle drei Zentren. Abschnitt 6: In allen Läufen erzwingt k_X = 0 lokal das Verschwinden aller Sternkoeffizienten.

## 5. Kontrollpunkt 5: DB5, DB6

**hergeleitet (Prosa)** — *γ_H.* [a_H] ∉ E nach KK3/ES1, denn dieser Teil hängt nicht von der Form ab. h_H(γ_H) liegt in X_E. A_{n_H} ist blocktreu, also K₂(γ_H) ∈ X_E ∩ V∞, und K₂(γ_H) ≠ 0. Weil k_X ≠ 0 und M_X skalar ist, folgt M_X(γ_H) = 0, also γ_H ∈ r_X für X = A, B, C. Schon r_A ∩ r_B = {u} genügt. Somit γ_H = u für alle H und K₂(u) ∈ X_E. γ_H ≠ a stimmt (Argument wie ES1), folgt aber schon aus γ_H = u. Der Satz ist überflüssig, nicht falsch. Ein Widerspruch entsteht hier noch nicht, denn u ist kein eigener E-Parameter.

**hergeleitet (Prosa)** — *u-Sperre für alle c ∈ R.* Auf RE1 wird blockweise M_P(u) angewendet, mit M_P(u) z_{L,P} = h_{L,P}(u). Außerhalb E fallen weg:

- die H-Terme (h_H(u) ∈ X_E),
- der E-Term,
- die rechte Seite d_c(x) K₂(u).

Das gilt für jedes c ∈ R, auch bei c_E ≠ 0. Am Einerblock Z_B steht nur die Richtung von L_B. Ihre beiden anderen Parameter sind a (Ziel an B) und b (E-Parameter), also h_{L_B,Z_B}(u) = (u+a)(u+b) z ≠ 0. Der F-Faktor ist ein nichtnulliges lineares Polynom. Daher c_{L_B} = 0, ebenso c_{L_C} = 0. An Z_A hat L_A die Wurzeln {s,u}, also gibt es dort keine Sperre. Das ist richtig, L_A bleibt frei. Die Nebenbemerkung k_{Z_B} = k_{Z_C} = 0 stimmt auch, wird aber nicht gebraucht.

**hergeleitet (Prosa)** — *Achsenwahl an B und C.* An B bleiben AB mit Ziel a und BC mit Ziel c. Sind beide Koeffizienten in einer Relation ≠ 0, so sind (c₁, c₂) und (a c₁, c c₂) unabhängig. Die Determinante ist c₁c₂(a+c) ≠ 0 (**Charakteristik 2**). Beide müssten aber in F k_B liegen. Also c_AB · c_BC = 0 in jeder Relation, und ein linearer Teilraum in der Vereinigung zweier Achsen liegt in einer Achse. Dasselbe gilt an C mit den Zielen a, b. Die Achse ist für den ganzen Raum R gewählt, nicht pro Relation. Das ist der entscheidende Punkt, und DB behandelt ihn richtig.

**hergeleitet (Prosa)** — *Schluss.* Ist BC irgendwo aktiv, sind AB und AC überall null. Die Λ-Projektion liegt dann in ⟨BC, L_A⟩, hat also Dimension ≤ 2. Das widerspricht dim R = 3 und der Injektivität nach RS6 (nur vier Nicht-Λ-Geraden). Ist BC überall null, liegt alles im A-Stern. Wegen k_A ≠ 0 ist X_A / F k_A eindimensional. Die Abbildung (c_L) ↦ [Σ c_L u_{L,A}] ist surjektiv, weil die drei Richtungen X_A spannen. Ihr Kern hat Dimension zwei, also dim R ≤ 2. Widerspruch.

**hergeleitet (Prosa)** — Das zweite Argument in DB stimmt ebenfalls. Nach RS4 gibt es eine reine Relation mit höchstens zwei aktiven H. Kontrahiert man mit A^[2], verschwinden die A-Sterngeraden, und es bleibt Σ c_H λ_H n_H(A)² (a_H, b_H) = 0 mit höchstens zwei nicht proportionalen Rahmenpaaren. Also c_H = 0, und die Relation hat höchstens drei aktive Λ-Geraden, gegen RS6. Dieser letzte Schritt fehlt in DB. Das ist eine Ergänzung, keine Lücke im Ergebnis, denn das erste Argument reicht allein. Abschnitt 6: Nach der u-Sperre ist im lokalen Modell dim N ≤ 2. Der Fall k_A ∥ L_A, k_B ∥ BC, k_C ∥ BC erreicht zwei mit N = ⟨BC, L_A⟩, genau die erste Alternative von DB6. Urteil DB5, DB6: trägt.

**hergeleitet (Prosa)** — Zum Abschnitt über das generische CC-Muster: Mit k_X in allen drei Blattrichtungen ist N = ⟨L_A, L_B, L_C⟩. Nach der u-Sperre bleibt ⟨L_A⟩. Das stimmt mit Abschnitt 6 überein: ohne Sperre maximal drei, genau bei den drei Blattrichtungen.

## 6. Rechenblock

**gerechnet (Programm)** — `k3enum.py` (Anhang A), Python 3.13, nur Standardbibliothek.

- **Methode A:** Backtracking über die 18 Markierungsparameter mit kanonischer Nummerierung, sodass jedes Gleichheitsmuster genau einmal vorkommt. Die Bedingungen sind TK1: drei verschiedene Werte je Gerade, an jedem Zentrum für alle drei Geraden dieselbe Menge der beiden anderen Parameter, das Ziel außerhalb dieser Menge. Die Wurzellage (Stern oder Dreieck) wird nicht vorgegeben.
- **Filter:** TK3 (höchstens zwei häufige Werte). Bei zwei häufigen Werten eine Belegung der Ausnahmen auf die beiden eigenen Punkte nach TK5′(2),(3): Kapazität zwei, Paarbedingung, kein gemeinsamer Außenknoten. Bei einem häufigen Wert TC4: höchstens zwei Ausnahmen, ohne gemeinsamen Außenknoten.
- **Methode B (Gegenprobe):** Erzeugung aus der Parametrisierung von DB1 (Stern oder Dreieck, p_X ∈ r_X, t_X aus den Wurzeln und drei neuen Werten) und eigene Filterlogik. Dabei wird jede der sechs Geraden einem eigenen Punkt oder „sonst“ zugeordnet.

**gerechnet (Programm)** — Ergebnis:

- 416 TK1-Muster: 296 Sterne, 120 Dreiecke, keine weitere Wurzellage. Methode B erzeugt dieselben 416, die Klassen stimmen einzeln überein.
- Dreiecke: 66 fallen an TK3, 54 sind zwei-häufig mit genau den Signaturen (3,4), (3,5), (4,4), (4,5). Alle 54 fallen bei der Belegung.
- Sterne: 129 fallen an TK3, keines hat null häufige Werte. 136 sind zwei-häufig und fallen alle. 31 sind ein-häufig: 28 fallen (16 mit Signatur (3), 12 mit (4)), 3 bleiben, alle mit Signatur (5), je eines für β = a, b, c.
- Das Muster für β = a ist die DB3-Tabelle.

**gerechnet (Programm)** — `k3local.py` (Anhang A), GF(2⁸) mit x⁸+x⁴+x³+x²+1. Modell an jedem Zentrum X: Σ_{L∋X} c_L (x + τ_{L,X}) u_{L,X} = (β₁x + β₀) k_X. Dabei sind die u_{L,X} zufällige, paarweise verschiedene Richtungen, und die Ziele τ stammen aus der DB3-Tabelle mit zufälligen verschiedenen u, a, b, c, s. Erlaubt sind die lokalen Sternräume S_X(k_X) für k_X = 0, für k_X parallel zu jeder der drei Sternrichtungen (vollständig) und für 16 zufällige generische k_X je Zentrum (Stichprobe). Danach wird N über alle Kombinationen geschnitten, ohne und mit c_{L_B} = c_{L_C} = 0. Gegenprobe: dim N noch einmal aus einem gemeinsamen System mit zwölf Unbekannten.

**gerechnet (Programm)** — Ergebnis, fünf Saaten: Die Gegenprobe zeigt null Abweichungen. k_X = 0 löscht den Stern. Ohne Sperre ist max dim N = 3, erreicht bei k in den drei Blattrichtungen. Mit Sperre ist max dim N = 2.

**offen** — Grenzen der Rechnung:

- Die Aufzählung prüft nur die kombinatorischen Filter, so wie DB und GT sie formulieren. Sie ist nicht unabhängig von diesen Eingängen.
- Das lokale Modell ignoriert die Fernvektorkopplung, die Defektpfade und k ∈ ker B. Es ist nur ein Gegenbild zu DB4 und DB6, kein Ausschluss.
- Generische k_X sind nur stichprobenartig erfasst. Der Schluss in DB6 stützt sich aber nicht darauf, sondern auf das Prosaargument.

## 7. Bilanz

**hergeleitet (Prosa)** — DB1–DB6 tragen. Korrekturen, alle in der Darstellung:

- Übersichtstabelle von DB, Zeile „Signatur (4)“: Die Wahl L_A als zweite Ausnahme fällt durch m(u) = 3, nicht durch die gemeinsame E-Markierung.
- DB5: Der Satz „γ_H ≠ a“ ist überflüssig.
- DB6: Das zweite Argument im A-Stern-Fall braucht den Schlussschritt über RS6.
- DB4 liefert mehr als positiven Rang: einen Kern der Dimension ≤ 1.

**offen** — Die Gegenlesung hängt an den übernommenen Eingängen, vor allem an TK3, TK5′, TC4, KK1, KK3, RS4–RS6 und RE1. Eine Entscheidung des Tripels (6,3,1) folgt nur zusammen mit den Ausschlüssen der anderen fünf Außenformen. Darüber urteile ich nicht. Kein Statuswechsel.

## Anhang A: Code

**gerechnet (Programm)** — Beide Skripte stehen für sich und brauchen nur Python 3 mit der Standardbibliothek. Sie lesen keine weiteren Dateien des Repos und bauen nicht auf `bmcheck.py` auf. Zum Nachrechnen genügt es, die beiden Blöcke unten als `k3enum.py` und `k3local.py` zu speichern und mit `python3` aufzurufen.

### `k3enum.py`

```python
#!/usr/bin/env python3
"""K3 with three leaves (1+1+1): enumerate all equality patterns of the
18 marking parameters under TK1 and filter them by TK3, TK5'(2),(3) and TC4.
Method A: from scratch (canonical labelling of the 18 slots).
Method B (cross-check): from the parametrisation in DB1 (star / triangle,
complement p_X, target t_X), with independently written filters."""
import itertools
from collections import Counter, defaultdict

# lines: name -> (first outer node, second outer node)
LINES = {'AB': ('A', 'B'), 'AC': ('A', 'C'), 'BC': ('B', 'C'),
         'LA': ('A', 'ZA'), 'LB': ('B', 'ZB'), 'LC': ('C', 'ZC')}
ORDER = ['AB', 'AC', 'BC', 'LA', 'LB', 'LC']
CENTRES = ['A', 'B', 'C']
# slot order: for each line (node1, node2, 'E')
SLOTS = [(l, n) for l in ORDER for n in (*LINES[l], 'E')]

def canon(P):
    """P: dict (line,node)->label. Relabel by first occurrence in SLOTS."""
    m, out = {}, []
    for s in SLOTS:
        v = P[s]
        if v not in m:
            m[v] = len(m)
        out.append(m[v])
    return tuple(out)

def as_dict(t):
    return dict(zip(SLOTS, t))

def others(P, l, node):
    return frozenset(P[(l, n)] for n in (*LINES[l], 'E') if n != node)

def outer_pair(P, l):
    a, b = LINES[l]
    return frozenset((P[(l, a)], P[(l, b)]))

def roots(P, X):
    return others(P, next(l for l in ORDER if X in LINES[l]), X)

# ------------------------------------------------------------ method A
def tk1_ok_partial(P):
    for l in ORDER:
        vals = [P[(l, n)] for n in (*LINES[l], 'E') if (l, n) in P]
        if len(vals) != len(set(vals)):
            return False
    for X in CENTRES:
        sets = []
        for l in ORDER:
            if X in LINES[l]:
                keys = [(l, n) for n in (*LINES[l], 'E') if n != X]
                if all(k in P for k in keys):
                    sets.append(frozenset(P[k] for k in keys))
        if len(set(sets)) > 1:
            return False
        # target at X must avoid the common root set
        if sets:
            r = sets[0]
            for l in ORDER:
                if X in LINES[l] and (l, X) in P and P[(l, X)] in r:
                    return False
    return True

def enum_A():
    res = []
    def rec(i, P, mx):
        if i == len(SLOTS):
            res.append(canon(P)); return
        for v in range(mx + 2):
            P[SLOTS[i]] = v
            if tk1_ok_partial(P):
                rec(i + 1, P, max(mx, v))
            del P[SLOTS[i]]
    rec(0, {}, -1)
    return sorted(set(res))

def mult(P):
    c = Counter()
    for l in ORDER:
        for v in outer_pair(P, l):
            c[v] += 1
    return c

def lines_share_node(l1, l2):
    return bool(set(LINES[l1]) & set(LINES[l2]))

def place_two_A(P, R):
    s1, s2 = sorted(R)
    exc = [l for l in ORDER if outer_pair(P, l) != R]
    sols = []
    for assign in itertools.product((s1, s2), repeat=len(exc)):
        ok = True
        for s in (s1, s2):
            g = [l for l, t in zip(exc, assign) if t == s]
            if len(g) > 2:
                ok = False; break
            if len(g) == 2:
                o = s2 if s == s1 else s1
                p1, p2 = outer_pair(P, g[0]), outer_pair(P, g[1])
                if p1 == p2 or o not in p1 or o not in p2 or s in p1 or s in p2:
                    ok = False; break
                if lines_share_node(*g):
                    ok = False; break
        if ok:
            sols.append(dict(zip(exc, assign)))
    return exc, sols

def place_one_A(P, beta):
    exc = [l for l in ORDER if beta not in outer_pair(P, l)]
    if len(exc) > 2:
        return exc, False
    if len(exc) == 2 and lines_share_node(*exc):
        return exc, False
    return exc, True

def rtype(P):
    r = [roots(P, X) for X in CENTRES]
    if r[0] & r[1] & r[2]:
        return 'star'
    return 'triangle'

def classify_A(pats):
    out = defaultdict(list)
    for t in pats:
        P = as_dict(t)
        m = mult(P)
        F = sorted(v for v in m if m[v] >= 3)
        key = None
        if len(F) >= 3:
            key = 'TK3'
        elif len(F) == 2:
            exc, sols = place_two_A(P, frozenset(F))
            key = 'two-own-survives' if sols else 'two-own-excluded'
        elif len(F) == 1:
            exc, ok = place_one_A(P, F[0])
            key = 'one-own-survives' if ok else 'one-own-excluded'
        else:
            key = 'none-frequent'
        out[(rtype(P), key)].append(t)
    return out

# ------------------------------------------------------------ method B
NEW = ['n1', 'n2', 'n3']

def build_B(kind, p, t):
    """DB1 parametrisation. kind 'star': r_A={u,a}, r_B={u,b}, r_C={u,c};
    'tri': r_A={u,v}, r_B={u,w}, r_C={v,w}. p[X] in r_X, t[X] not in r_X."""
    if kind == 'star':
        r = {'A': ('u', 'a'), 'B': ('u', 'b'), 'C': ('u', 'c')}
    else:
        r = {'A': ('u', 'v'), 'B': ('u', 'w'), 'C': ('v', 'w')}
    P = {}
    for l in ('AB', 'AC', 'BC'):
        X, Y = LINES[l]
        mE = (set(r[X]) & set(r[Y])).pop()
        P[(l, 'E')] = mE
        P[(l, X)] = (set(r[Y]) - {mE}).pop()   # target at X = other root of r_Y
        P[(l, Y)] = (set(r[X]) - {mE}).pop()
    for X in CENTRES:
        l = 'L' + X
        P[(l, X)] = t[X]
        P[(l, 'Z' + X)] = p[X]
        P[(l, 'E')] = (set(r[X]) - {p[X]}).pop()
    return P, r

def configs_B():
    for kind in ('star', 'tri'):
        labels = (['u', 'a', 'b', 'c'] if kind == 'star' else ['u', 'v', 'w']) + NEW
        _, r = build_B(kind, {'A': 'u', 'B': 'u', 'C': 'v' if kind == 'tri' else 'u'},
                       {X: 'n1' for X in CENTRES})
        pch = {X: r[X] for X in CENTRES}
        tch = {X: [x for x in labels if x not in r[X]] for X in CENTRES}
        for pA, pB, pC in itertools.product(pch['A'], pch['B'], pch['C']):
            for tA, tB, tC in itertools.product(tch['A'], tch['B'], tch['C']):
                p = {'A': pA, 'B': pB, 'C': pC}
                t = {'A': tA, 'B': tB, 'C': tC}
                P, _ = build_B(kind, p, t)
                yield kind, P

def filt_B(P):
    """Independent filter: assign every line to an E-point class
    ('own', s) or 'other'; 'other' needs outer pair == R (TK5'(2)).
    Own point: <=2 lines, no common outer node, pair rule (TK5'(3))."""
    pairs = {l: outer_pair(P, l) for l in ORDER}
    m = Counter(v for l in ORDER for v in pairs[l])
    F = [v for v in m if m[v] >= 3]
    if len(F) >= 3:
        return 'TK3'
    if len(F) == 0:
        return 'none-frequent'
    if len(F) == 2:
        R = frozenset(F)
        cls = [('own', F[0]), ('own', F[1]), 'other']
        for a in itertools.product(cls, repeat=6):
            good = True
            for l, c in zip(ORDER, a):
                if c == 'other' and pairs[l] != R:
                    good = False; break
            if not good:
                continue
            for s in F:
                g = [l for l, c in zip(ORDER, a) if c == ('own', s)]
                o = [x for x in F if x != s][0]
                if len(g) > 2 or any(lines_share_node(x, y) for x, y in itertools.combinations(g, 2)):
                    good = False; break
                if len(g) == 2:
                    q1, q2 = pairs[g[0]], pairs[g[1]]
                    if q1 == q2 or not (o in q1 and o in q2 and s not in q1 and s not in q2):
                        good = False; break
            if good:
                return 'two-own-survives'
        return 'two-own-excluded'
    beta = F[0]
    # TC4: every line marking a non-own point contains beta; own point holds <=2
    g = [l for l in ORDER if beta not in pairs[l]]
    if len(g) <= 2 and not any(lines_share_node(x, y) for x, y in itertools.combinations(g, 2)):
        return 'one-own-survives'
    return 'one-own-excluded'

# ------------------------------------------------------------ DB2 lemma
def db2_lemma(P, R):
    """|R ∩ r_X| = 1 for all centres (necessary for two-own survival)."""
    return all(len(R & roots(P, X)) == 1 for X in CENTRES)

def main():
    pats = enum_A()
    print('method A: TK1 patterns', len(pats))
    rt = Counter(rtype(as_dict(t)) for t in pats)
    print('  root types', dict(rt))
    clsA = classify_A(pats)
    for k in sorted(clsA):
        print('  ', k, len(clsA[k]))

    setB, clsB = set(), defaultdict(set)
    for kind, P in configs_B():
        c = canon(P)
        setB.add(c)
        clsB[('star' if kind == 'star' else 'triangle', filt_B(P))].add(c)
    print('method B: patterns', len(setB))
    for k in sorted(clsB):
        print('  ', k, len(clsB[k]))
    print('A == B (all TK1 patterns):', set(pats) == setB)
    print('A == B per class:', {k: set(clsA[k]) == clsB[k] for k in set(clsA) | set(clsB)})

    # frequency signatures per class
    print('signatures (sorted frequent multiplicities):')
    for k in sorted(clsA):
        sig = Counter(tuple(sorted(x for x in mult(as_dict(t)).values() if x >= 3)) for t in clsA[k])
        print('  ', k, dict(sorted(sig.items())))

    # DB2 lemma check on all two-frequent star patterns
    bad = 0; tot = 0
    for t in clsA[('star', 'two-own-excluded')] + clsA[('star', 'two-own-survives')]:
        P = as_dict(t); m = mult(P)
        R = frozenset(v for v in m if m[v] >= 3)
        exc, sols = place_two_A(P, R)
        tot += 1
        if sols and not db2_lemma(P, R):
            bad += 1
    print('DB2 lemma: two-frequent star patterns', tot, 'violations among survivors', bad)
    # which pairs R pass the necessary condition |R ∩ r_X|=1 (before E-point count)
    cnt = Counter()
    for t in clsA[('star', 'two-own-excluded')]:
        P = as_dict(t); m = mult(P)
        R = frozenset(v for v in m if m[v] >= 3)
        rs = [roots(P, X) for X in CENTRES]
        u = next(iter(rs[0] & rs[1]))
        typ = 'contains u' if u in R else 'no u'
        cnt[(typ, db2_lemma(P, R))] += 1
    print('  star two-frequent: (R type, |R∩r_X|=1 for all X) ->', dict(cnt))

    # survivors in detail
    print('one-own survivors:')
    for t in clsA[('star', 'one-own-survives')] + clsA.get(('triangle', 'one-own-survives'), []):
        P = as_dict(t); m = mult(P)
        beta = [v for v in m if m[v] >= 3][0]
        rs = {X: tuple(sorted(roots(P, X))) for X in CENTRES}
        u = (set(rs['A']) & set(rs['B'])).pop()
        sec = {X: (set(rs[X]) - {u}).pop() for X in CENTRES}
        name = {u: 'u'}
        for X, nm in zip(CENTRES, 'abc'):
            name[sec[X]] = nm
        k = 0
        for s in SLOTS:
            if P[s] not in name:
                name[P[s]] = 's' + str(k); k += 1
        row = []
        for l in ORDER:
            a, b = LINES[l]
            row.append(f"{l}:{{{name[P[(l,a)]]},{name[P[(l,b)]]}}}/E={name[P[(l,'E')]]}")
        print('   beta=%s m=%d ' % (name[beta], m[beta]), ' '.join(row))

if __name__ == '__main__':
    main()
```

### `k3local.py`

```python
#!/usr/bin/env python3
"""Local TK2/RE1 quotient model for the single surviving type of DB3
(star, beta=a, signature (5)) over GF(2^8).
At centre X the full local RE1 condition is
    sum_{L through X} c_L (x + tau_{L,X}) u_{L,X} = (beta1 x + beta0) k_X
with pairwise independent directions u_{L,X} in F^2.  For k_X = 0 and
k_X parallel to each of the three star directions (all such cases) and
for 16 random generic k_X per centre (sample) the admissible star
coefficient space S_X(k_X) is computed;
the global space N is the intersection over the three centres.
Checks: (1) k_X = 0 forces the star to vanish (DB4);
(2) max dim N without the u-lock on L_B, L_C (expected 3, cf. CC 4.2);
(3) max dim N with c_LB = c_LC = 0 (DB5) (expected <= 2, DB6)."""
import random, itertools

POLY = 0x11D  # x^8+x^4+x^3+x^2+1
EXP, LOG = [0]*512, [0]*256
x = 1
for i in range(255):
    EXP[i] = x; LOG[x] = i
    x <<= 1
    if x & 0x100: x ^= POLY
for i in range(255, 512): EXP[i] = EXP[i-255]
def mul(a, b): return 0 if a == 0 or b == 0 else EXP[LOG[a]+LOG[b]]
def inv(a): return EXP[255-LOG[a]]

def rref(M, ncols):
    M = [r[:] for r in M]; piv = []; r = 0
    for c in range(ncols):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        iv = inv(M[r][c]); M[r] = [mul(iv, v) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [a ^ mul(f, b) for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
        if r == len(M): break
    return M[:r], piv

def nullspace(M, ncols):
    R, piv = rref(M, ncols)
    free = [c for c in range(ncols) if c not in piv]
    basis = []
    for f in free:
        v = [0]*ncols; v[f] = 1
        for row, p in zip(R, piv):
            v[p] = row[f]  # char 2: minus = plus
        basis.append(v)
    return basis

LINES = ['AB', 'AC', 'BC', 'LA', 'LB', 'LC']
STAR = {'A': ['AB', 'AC', 'LA'], 'B': ['AB', 'BC', 'LB'], 'C': ['AC', 'BC', 'LC']}

def run(seed):
    rnd = random.Random(seed)
    u, a, b, c, s = rnd.sample(range(1, 256), 5)
    # targets tau_{L,X} from the DB3 table
    tau = {('AB', 'A'): b, ('AC', 'A'): c, ('LA', 'A'): s,
           ('AB', 'B'): a, ('BC', 'B'): c, ('LB', 'B'): a,
           ('AC', 'C'): a, ('BC', 'C'): b, ('LC', 'C'): a}
    # pairwise independent directions per centre: (1, d) with distinct d
    dirs = {}
    for X in 'ABC':
        ds = rnd.sample(range(256), 3)
        for L, d in zip(STAR[X], ds):
            dirs[(L, X)] = (1, d)
    # k_X: zero, parallel to each of the three star directions, 16 random generic
    P1 = {}
    for X in 'ABC':
        sp = [dirs[(L, X)] for L in STAR[X]]
        gen = [(1, t) for t in rnd.sample([t for t in range(256) if (1, t) not in sp], 16)]
        P1[X] = sp + gen
    spaces = {}
    for X in 'ABC':
        found = {}
        for k in P1[X] + [(0, 0)]:
            # unknowns: c_L for 6 lines, beta1, beta0  (8 columns)
            rows = []
            for comp in range(2):
                lead = [0]*8; const = [0]*8
                for L in STAR[X]:
                    j = LINES.index(L)
                    lead[j] = dirs[(L, X)][comp]
                    const[j] = mul(tau[(L, X)], dirs[(L, X)][comp])
                lead[6] = k[comp]; const[7] = k[comp]
                rows += [lead, const]
            ns = nullspace(rows, 8)
            proj = [v[:6] for v in ns]
            R, _ = rref(proj, 6) if proj else ([], [])
            key = tuple(tuple(r) for r in R)
            found.setdefault(key, []).append(k)
        spaces[X] = found
    # (1) k_X = 0
    zero_ok = True
    for X in 'ABC':
        for key, ks in spaces[X].items():
            if (0, 0) in ks:
                for r in key:
                    if any(r[LINES.index(L)] for L in STAR[X]):
                        zero_ok = False
    # global intersection: N = {c : for each X the star part lies in S_X}
    # realise via kernels: c in S_X  <=>  c orthogonal to annihilator of S_X (restricted to star)
    def constraints(key, X):
        # S_X (as span of rows, star coords meaningful, others free)
        idx = [LINES.index(L) for L in STAR[X]]
        sub = [[r[i] for i in idx] for r in key]
        ann = nullspace(sub, 3) if sub else [[1, 0, 0], [0, 1, 0], [0, 0, 1]]
        cons = []
        for w in ann:
            row = [0]*6
            for i, wi in zip(idx, w): row[i] = wi
            cons.append(row)
        return cons
    def joint_dim(ks, lock):
        # cross-check: one joint system in c (6), beta1_X, beta0_X (6) -> 12 cols
        rows = []
        for xi, X in enumerate('ABC'):
            k = ks[xi]
            for comp in range(2):
                lead = [0]*12; const = [0]*12
                for L in STAR[X]:
                    j = LINES.index(L)
                    lead[j] = dirs[(L, X)][comp]
                    const[j] = mul(tau[(L, X)], dirs[(L, X)][comp])
                lead[6 + 2*xi] = k[comp]; const[7 + 2*xi] = k[comp]
                rows += [lead, const]
        if lock:
            for L in ('LB', 'LC'):
                r = [0]*12; r[LINES.index(L)] = 1; rows.append(r)
        ns = nullspace(rows, 12)
        proj = [v[:6] for v in ns]
        return len(rref(proj, 6)[0]) if proj else 0
    mismatch = 0
    best = {False: (-1, None), True: (-1, None)}
    keysets = {X: [kk for kk, ks in spaces[X].items() if ks != [(0, 0)]] for X in 'ABC'}
    for kA, kB, kC in itertools.product(keysets['A'], keysets['B'], keysets['C']):
        cons = constraints(kA, 'A') + constraints(kB, 'B') + constraints(kC, 'C')
        for lock in (False, True):
            cc = cons[:]
            if lock:
                for L in ('LB', 'LC'):
                    row = [0]*6; row[LINES.index(L)] = 1; cc.append(row)
            d = len(nullspace(cc, 6)) if cc else 6
            ks = (spaces['A'][kA][0], spaces['B'][kB][0], spaces['C'][kC][0])
            if joint_dim(ks, lock) != d:
                mismatch += 1
            if d > best[lock][0]:
                def kind(X, k):
                    for L in STAR[X]:
                        if dirs[(L, X)] == k: return L
                    return 'gen'
                ex = tuple(kind(X, spaces[X][kk][0]) for X, kk in zip('ABC', (kA, kB, kC)))
                best[lock] = (d, ex)
    ntypes = {X: len(keysets[X]) for X in 'ABC'}
    return zero_ok, ntypes, best, mismatch

for seed in range(1, 6):
    z, nt, best, mm = run(seed)
    print(f'seed {seed}: joint-system mismatches {mm}; k_X=0 kills star: {z}; distinct S_X types {nt}; '
          f'max dim N without lock {best[False][0]} (k at A,B,C along {best[False][1]}); '
          f'with u-lock {best[True][0]} (first case {best[True][1]})')
```

## Anhang B: Rohausgabe

### `python3 k3enum.py`

```
method A: TK1 patterns 416
  root types {'triangle': 120, 'star': 296}
   ('star', 'TK3') 129
   ('star', 'one-own-excluded') 28
   ('star', 'one-own-survives') 3
   ('star', 'two-own-excluded') 136
   ('triangle', 'TK3') 66
   ('triangle', 'two-own-excluded') 54
method B: patterns 416
   ('star', 'TK3') 129
   ('star', 'one-own-excluded') 28
   ('star', 'one-own-survives') 3
   ('star', 'two-own-excluded') 136
   ('triangle', 'TK3') 66
   ('triangle', 'two-own-excluded') 54
A == B (all TK1 patterns): True
A == B per class: {('star', 'one-own-excluded'): True, ('star', 'one-own-survives'): True, ('triangle', 'TK3'): True, ('star', 'TK3'): True, ('star', 'two-own-excluded'): True, ('triangle', 'two-own-excluded'): True}
signatures (sorted frequent multiplicities):
   ('star', 'TK3') {(3, 3, 3): 37, (3, 3, 3, 3): 3, (3, 3, 4): 51, (3, 3, 5): 9, (3, 4, 4): 21, (3, 4, 5): 6, (4, 4, 4): 2}
   ('star', 'one-own-excluded') {(3,): 16, (4,): 12}
   ('star', 'one-own-survives') {(5,): 3}
   ('star', 'two-own-excluded') {(3, 3): 52, (3, 4): 51, (3, 5): 12, (4, 4): 15, (4, 5): 6}
   ('triangle', 'TK3') {(3, 3, 3): 8, (3, 3, 3, 3): 2, (3, 3, 4): 30, (3, 3, 5): 6, (3, 4, 4): 12, (3, 4, 5): 6, (4, 4, 4): 2}
   ('triangle', 'two-own-excluded') {(3, 4): 24, (3, 5): 12, (4, 4): 12, (4, 5): 6}
DB2 lemma: two-frequent star patterns 136 violations among survivors 0
  star two-frequent: (R type, |R∩r_X|=1 for all X) -> {('no u', False): 120, ('contains u', False): 15, ('contains u', True): 1}
one-own survivors:
   beta=b m=5  AB:{b,a}/E=u AC:{c,a}/E=u BC:{c,b}/E=u LA:{b,u}/E=a LB:{s0,b}/E=u LC:{b,u}/E=c
   beta=c m=5  AB:{b,a}/E=u AC:{c,a}/E=u BC:{c,b}/E=u LA:{c,u}/E=a LB:{c,u}/E=b LC:{s0,c}/E=u
   beta=a m=5  AB:{b,a}/E=u AC:{c,a}/E=u BC:{c,b}/E=u LA:{s0,a}/E=u LB:{a,u}/E=b LC:{a,u}/E=c

real	0m0.371s
user	0m0.363s
sys	0m0.004s
```

### `python3 k3local.py`

```
seed 1: joint-system mismatches 0; k_X=0 kills star: True; distinct S_X types {'A': 19, 'B': 19, 'C': 19}; max dim N without lock 3 (k at A,B,C along ('LA', 'LB', 'LC')); with u-lock 2 (first case ('LA', 'BC', 'BC'))
seed 2: joint-system mismatches 0; k_X=0 kills star: True; distinct S_X types {'A': 19, 'B': 19, 'C': 19}; max dim N without lock 3 (k at A,B,C along ('LA', 'LB', 'LC')); with u-lock 2 (first case ('LA', 'BC', 'BC'))
seed 3: joint-system mismatches 0; k_X=0 kills star: True; distinct S_X types {'A': 19, 'B': 19, 'C': 19}; max dim N without lock 3 (k at A,B,C along ('LA', 'LB', 'LC')); with u-lock 2 (first case ('LA', 'BC', 'BC'))
seed 4: joint-system mismatches 0; k_X=0 kills star: True; distinct S_X types {'A': 19, 'B': 19, 'C': 19}; max dim N without lock 3 (k at A,B,C along ('LA', 'LB', 'LC')); with u-lock 2 (first case ('LA', 'BC', 'BC'))
seed 5: joint-system mismatches 0; k_X=0 kills star: True; distinct S_X types {'A': 19, 'B': 19, 'C': 19}; max dim N without lock 3 (k at A,B,C along ('LA', 'LB', 'LC')); with u-lock 2 (first case ('LA', 'BC', 'BC'))

real	0m11.596s
user	0m11.455s
sys	0m0.008s
```
