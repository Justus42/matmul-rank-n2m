Außerhalb der Stufen, ungeprüft, kein Status.

# D’Ambrosios gekoppelter Relationspreis: der Acht-Slot-Test bei 13.3

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert), 22.12.2026.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| D’Ambrosios Ein-Überschuss-Lemma ist der Spezialfall einer Quotienten-Rangbilanz; die direkte Übertragung verschenkt hier keine Dimensionen. | hergeleitet | Drei binäre Innenschnitte, Profil 13.3, π′=4, θ=2, (u,dΩ,qΩ)=(0,1,1) |
| Neue gemeinsame Acht-Slot-Bilanz: Zwei Paketspalten und sechs Produktkoeffizienten müssen Rang acht haben. | hergeleitet | Projektion auf X/W₀ bei β=w=(5,8,8), acht inaktiven Ω mit r₁=r₂=8 |
| Unterschiedliche Paketpunkte: 14.400 Kombinationen notwendiger Außenpaare, 2.080 mit ausreichendem gemeinsamen Slotrang, 80 mit genug weiteren Schlüsseln; keine Ergänzung. | nachgerechnet | Vollständiger endlicher Test des reduzierten Modells |
| Gleiche Paketpunkte: keine drei außen unabhängigen Schlüssel mit gemeinsamem Slotrang acht. | nachgerechnet | Vollständiger endlicher Test des reduzierten Modells |
| **Die zwei Zeilen (κ₀,j,r)=(8,12,(4,8,8)) und (8,13,(5,8,8)) entfallen.** | hergeleitet aus übernommenen Eingängen und nachgerechnetem Test | Jeweils die einzige Breitensignatur, beide Möglichkeiten für die Paketpunkte. Keine Annahme aus dem jüngsten Halbbinaritätsbericht nötig. |
| Allgemeine Formel Rang ≤ 3 dim F₀ + t für t Dreierpakete bei derselben Slotarchitektur. | hergeleitet | Weitere Profile nur dann, wenn die Voraussetzungen an den Rechtsquotienten erfüllt sind |

## 1. Was aus D’Ambrosio tatsächlich übertragen wird

**Übernommen:** Ian D’Ambrosio, *The Exact F₂-Rank of 2×3 by 3×4 Matrix Multiplication*, §§2–5, https://hexagonmath.org/pdf/2612.04535 (Manuskriptdatum 11.08.2026, öffentliche Indexierung 20.12.2026, https://aixiv.online/abs/2612.07630). Dort ist der vorgeschlagene Rang 19 durch drei Innenschnitte ausgeschlossen. Die dortige erste Kapazitätsaufzählung stützt sich auf Wangs Zertifikate; diese habe ich nicht unabhängig reproduziert. Nur das algebraische Prinzip wird hier benutzt.

**Hergeleitet:** Ein eingeschränkter Tensor hat als Abflachung Rang h und wird durch k Dyaden v_i⊗w_i beschrieben. Setze L(e_i)=v_i. Die Projektion der w_i modulo den Zielbildraum ist ein Tensor in ker L ⊗ Q. Daher spannen die projizierten w_i höchstens k−h Dimensionen. Bei Rang h und k=h+1 ist eine einzige Relation möglich; über F₂ ist jeder nichtnullige Quotientenwert gleich. Das ist der Kern von D’Ambrosios Lemma 3. Seine Zählung in §5 benutzt zusätzlich die paarweise verschiedenen Linksfaktoren in seinem kleinen Format. Letzteres gilt bei uns ausdrücklich nicht.

**Hergeleitet:** Im Profil 13.3 sei Π das rohe Pfadbild mit den drei Farben. Die nullgemachten inneren Linksfaktoren sind die jeweilige Y-Gruppe. Der Fehlerraum im Schnitt c ist genau die Projektion D_c des Pfadraums (bis auf Wahl der inneren Koordinaten). Die drei Schnitte verlangen je 39 Zielflächendimensionen. Hier gibt es 48 Y und 16 Ω; jedes Y überlebt zwei Schnitte, jedes Ω drei. Die Summe der Überschüsse ist (2·48+3·16)−3·39=27. Zugleich gilt Σ_c dim D_c=25+θ=27. Die drei Ungleichungen sind also sämtlich scharf. Das ist die Erklärung, warum das unmittelbare D’Ambrosio-Argument in unserem Fall bereits im Pfadmodell steckt. Die neue Anwendung ist ein weiterer Quotient, in dem alle drei Fehler gleichzeitig korrigiert werden müssen.

## 2. Eingänge, genau die beiden Zeilen

**Übernommen:** Alle Pfade in diesem Abschnitt relativ zu erkundung/moonshots/3213-fanokern/ im öffentlichen Repo Justus42/matmul-rank-n2m, main. Die normalisierte Kerndarstellung und Paketstruktur stammen aus chatgpt-13-3-pi-drei.md §§1–3 und chatgpt-13-3-pi-vier.md §§1–2. Die Paarzahl ist in gegenlesung-paarzahl.md §§3.4,4 nachvollzogen. Der aktuelle Eingang ist chatgpt-13-3-pi-vier/ref/rest.jsonl, die zwei Zeilen sind unverändert in ref/rows.jsonl beigelegt.

A=F₂³, X=F₂¹³, E=A⊗X. Ein Produkt (p,q)⊗(x,y) hat Pfad

    Π = (p⊗x, q⊗y, (p+q)⊗(x+y)).

Der Ausgabekern τ(E) besteht aus zwei gleichen Kreuzblöcken (Diagonalen null). Der Produktspann enthält ihn vollständig. B=⊕B_c ist der Spann aller reinen Pfade, β=21. Jede reine Basisrichtung hat zwei Y-Partner, deren Summe τ(P⊗r) ist. W_c ist der rechte Spann von B_c. Bei θ=2, π′=4 und (u,dΩ,qΩ)=(0,1,1) bestehen die 48 Y aus 21 Graphpaaren und zwei Dreierpaketen. Die Pakete am Punkt P_i mit farbigen Rechten r_{ic} (i=1,2; c=0,1,2) haben Produkte

    (P_i,P_i)⊗(r_i0,r_i1),
    (P_i,0)⊗(r_i0,r_i0+r_i2),
    (0,P_i)⊗(r_i1+r_i2,r_i1).

Ihre Summe ist τ(P_i⊗(r_i0+r_i1+r_i2)).
Die Pakete erzeugen V/B ≅ T², T=F₂²; in jeder Farbe ist die Labelabbildung auf T injektiv. Ein Farbtripel hat Labels (t₀,t₁,t₀+t₁). Der maximale Inaktivenparameter κ₀ ist acht. Es bleiben acht aktive Ω mit verschiedenen Schlüsseln (linke Matrix, Labeltupel). Gleichheit eines solchen Schlüssels bei zwei Produkten erlaubt eine Basisoperation (Summe der beiden mit gleicher linker Matrix) und erzeugt eine weitere inaktive Ω-Stelle. Dies widerspricht der Maximalwahl; siehe chatgpt-13-3-pi-vier.md §4.

**Übernommen, Tabellenwerte:**

| κ₀ | j | r | D_in | r_inaktiv | β | w | mögliche Paketpunktlage |
|---:|---:|---|---:|---|---|---|---|
| 8 | 12 | (4,8,8) | 20 | (4,8,8) | (5,8,8) | (5,8,8) | gleich / verschieden |
| 8 | 13 | (5,8,8) | 21 | (5,8,8) | (5,8,8) | (5,8,8) | gleich / verschieden |

Je Zeile genau eine Breitensignatur, mit Farbumbenennung zulässig. Keine andere Zeile wird in diesem Bericht gestrichen. Insbesondere stütze ich mich nicht auf die Halbbinarität der H-Abbildungen.

## 3. Der Rechtsquotient mit acht Slots

**Hergeleitet:** Die acht inaktiven Ω haben in den Farben 1 und 2 jeweils acht rechts unabhängige Endpunkte. Nenne diese x_i^1 und x_i^2, ihre dritten rechten Endpunkte x_i^0=x_i^1+x_i^2 gehören zu W₀. Die Farbpfade aus den inaktiven Ω sind rein. In Farbe 1 bzw. 2 bilden sie wegen β_c=8 eine Basis der reinen Pfade. Also ist W₂ ⊆ W₀+W₁.

Für jede binäre Ebene L durch die zwei Paketpunkte spannen die rechten puren Außenpfade (linke Punkte außerhalb L) ganz X. Zur Herleitung (auch chatgpt-13-3-pi-vier.md §2): Sei f ein von null verschiedenes linkes Annullatorfunktional für L. Die Paketpfade verschwinden unter f. Bei einem Produkt mit nichtverschwindender eingeschränkter Linker bleiben genau zwei der drei binären Farbwerte nicht null. Die Rechten beider Farben liegen durch die Pfadgleichungen im rechten Spann der reinen Außenpfade; damit auch beide ursprünglichen rechten Koordinaten. Das gilt auch für Produkte mit linker Rang-eins-Matrix. Die vollständige eingeschränkte Multiplikation auf einer Außenzeile benötigt den ganzen rechten Raum X. Folglich W₀+W₁+W₂=X; mit W₂⊆W₀+W₁ folgt X=W₀⊕W₁, da die Dimensionen fünf und acht sind.

Projiziere rechts auf X'=X/W₀, Breite acht. Die x_i^1 ergeben eine Basis, und x_i^2 projizieren auf dieselbe Basis. In jedem Koordinatenslot i gibt es damit genau eine reine Basisrichtung R_i⊗e_i in Farbe 1 und S_i⊗e_i in Farbe 2, keine in Farbe 0. Es gilt R_i≠S_i, weil sie vom selben linken Ω-Rang-zwei-Produkt stammen. Somit ist L_i=⟨R_i,S_i⟩ eine Ebene, mit eindeutigem binären Normalenfunktional n_i. Die Ebene darf nicht beide Paketpunkte enthalten: Sonst könnte man L=L_i wählen, und die reinen Außenpfade hätten im Slot i keine Komponente mehr. Das widerspricht dem gerade bewiesenen vollen Außenspann. Bei gleichen Paketpunkten heißt das P∉L_i.

**Wichtig:** Das ist derselbe Quotient für beide Zeilen. Auch wenn der inaktive Rechtsspann j=12 ist, muss der vollständige reine Rechtsspann X sein. Daher sind es auch dort genau acht Slots, nicht sieben.

Die reinen Paardifferenzen erzeugen nach Projektion je Slot die zwei Ausgaberichtungen R_i,S_i. Im Ausgaberaum τ(E') bleibt modulo diesen Richtungen pro Slot ein Bit, durch n_i gemessen. Der verbleibende Ausgabequotient hat also Dimension acht. Die projizierten inaktiven Ω können nur ihre zwei reinen Slotpfade benutzen. Korrigiert man sie mit den zwei reinen Paarpartnern, bleibt eine Ausgaberichtung in ⟨R_i,S_i⟩, also null im betrachteten Quotienten.

## 4. Das gemeinsame Relationsbudget: Rang acht oder Widerspruch

**Hergeleitet:** Die projizierten Paketrechten seien im Slot i die sechs Bits a_{kc} (k=1,2; c=0,1,2, Slotindex unterdrückt). Schreibe P_1=P, P_2=Q und t_c=(t_{c1},t_{c2}). Für eine aktive Ω-Linksform (p,q) und Rechtsbits (x,y) müssen im Slot die folgenden drei Gleichungen zusammen gelten:

    p x                 = Σ_k t₀k P_k a_k0
    q y                 = Σ_k t₁k P_k a_k1 + λ R
    (p+q)(x+y)          = Σ_k (t₀k+t₁k) P_k a_k2 + μ S

mit λ,μ∈F₂, t₀,t₁ nicht beide null, p,q ungleich null und p≠q. Das sind genau die Rohgleichungen nach Projektion. Ein lokaler Test darf alle a_{kc}, R,S,λ,μ frei lassen, aber der Schlüssel (p,q,t₀,t₁) ist in allen Slots derselbe.

Entferne für jedes t₀k=1 den Paketpartner mit linker Matrix (P_k,0), für t₁k=1 den Partner (0,P_k), und entsprechend die reinen Farbpartner. Die korrigierte Ausgabe ist in τ(E'). Für die Koordinaten des Ausgabequotienten berechne den Kreuzblock q⊗x; n tötet jede reine Korrektur. Definiere die beiden Paketspalten

    m_k = n(P_k)(a_k0+a_k1+a_k2).

Dann ist der Restwert der aktiven Ω (über F₂)

    z = n(q)x + Σ_k t₁k n(P_k)(a_k1+a_k2)
      = n(q)x + Σ_k t₁k n(P_k)a_k0 + Σ_k t₁k m_k.       (1)

Der Wert ist unabhängig von der Wahl der erlaubten Rechtsbits: Differenz zweier Lösungen hat x=0, damit ändert sich (1) nicht.

**Hergeleitet (notwendige Spanngleichung):** Die Korrekturen können im ursprünglichen Raum als feste lineare Sektion des Pfadraums gewählt werden: pro reine Basisrichtung ein Paarpartner, pro Paket seine zwei fixierten Partner. Bei einer Summe von Produkten, die eine τ-Ausgabe ergibt, löschen sich diese Sektionsteile exakt. Nach Projektion dürfen auch rohe Pfade abhängig werden; das ändert die notwendige Ausgabespannung nicht, weil die Sektion vor Projektion definiert wurde. Die reinen Paardifferenzen und die inaktiven Ω-Reste verschwinden im Slot-Ausgabequotienten. Nur die beiden Dreierpaketsummen und die acht aktiven Reste bleiben. Folglich muss die binäre Matrix mit 8 Slotzeilen und 10 Spalten

    M = (m_1, m_2, z_1,...,z_8)

Rang acht haben.

Setze a_i=(a_10,a_20) im Slot i. Für einen festen Schlüssel ist x eine lineare Funktion von a_i: p≠0, wähle ein binäres f_p mit f_p(p)=1 und wende es auf die erste Gleichung an. Nach (1) liegen alle Restspalten im Spann der zwei Paketspalten und der sechs Merkmalspalten

    n_1 a_10, n_2 a_10, n_3 a_10,
    n_1 a_20, n_2 a_20, n_3 a_20.

Genauer: Wenn F₀=⟨a_i : i=1,...,8⟩, ist der Rang höchstens 3 dim F₀+2. Also muss dim F₀=2 gelten, und die gemeinsame Merkmalsmatrix (diese sechs Spalten, beide Paketspalten) hat Rang acht. Das ist der entscheidende D’Ambrosio-artige gemeinsame Schluss: sechs Farbenmerkmale und zwei Paketspalten sind ein Gesamtbudget, kein unabhängiger Test der Farben.

## 5. Nur noch 174 bzw. 198 Schlüssel

**Hergeleitet:** Weil die erste Rohgleichung für einen festen Ω-Schlüssel auf F₀ ganz F₂² gilt, muss jedes einzelne t₀k P_k in ⟨p⟩ liegen.

- Verschiedene Punkte: Fano-Normierung P=1,Q=2. Entweder t₀=0 (126 Schlüssel), t₀=e₁ und p=P (24), oder t₀=e₂ und p=Q (24). Insgesamt 174 statt 630.
- Gleiche Punkte: P=Q=1. Entweder t₀=0 (126), oder p=P und t₀≠0 (72). Insgesamt 198.

Für verschiedenes P,Q ist x=a_10 bei t₀=e₁, x=a_20 bei t₀=e₂ und x=0 bei t₀=0. Bei gleichen Punkten ist x=t₀·a. Ziehe in (1) die beiden Paketspalten mit den t₁-Koeffizienten ab. Der verbliebene z-Koeffizient in A⊕A (Dimension sechs) ist nun in beiden Fällen

    C(key) = (t₁1 P + t₀1 q, t₁2 Q + t₀2 q).

Die acht Schlüssel müssen diese sechs Dimensionen aufspannen, sonst können (1) und die zwei Paketspalten keinen Rang acht erzeugen. Das ermöglicht einen kleinen Volltest statt einer Enumeration aller Achtmengen.

**Hergeleitet:** Bei P≠Q projiziere die Koeffizienten auf (A/⟨P⟩)⊕(A/⟨Q⟩) (Dimension vier). Ein Schlüssel mit t₀=e₁ trägt ausschließlich links q mod P, einer mit t₀=e₂ ausschließlich rechts q mod Q, einer mit t₀=0 nichts. Man braucht also mindestens zwei Schlüssel jeder aktiven Art, jeweils mit unabhängigen q-Quotienten. Bei P=Q braucht man vier Schlüssel mit unabhängigen Offdiagonalkoeffizienten t₀⊗(q mod P).

## 6. Exakter Test und Resultat

**Hergeleitet, Vollständigkeit des Tests:**

1. `gen.py` / `gen-equal.py` erzeugen alle R,S≠0, R≠S, die verbotenen Paketebenen aus §3 ausgenommen, und alle 64 Belegungen der sechs Bits. Für jeden der 630 Schlüssel prüfen sie die vier Möglichkeiten für x,y. Sie speichern den Restwert 0/1 oder Punkt (Key unzulässig). Der Rohpfad der korrigierten Matrix wird direkt auf null geprüft; bei mehrfacher Lösung ist der Restwert identisch. Nur vollständig nullige und daher für Rang acht wertlose Slotzeilen entfallen. Identische Zeilen (beide Paketbits, ternäre Keytabelle) werden einmal gespeichert: Wären solche Zeilen beide in einer Rang-8-Matrix, wären sie abhängig. Derselbe Schluss erlaubt Wahl eines beliebigen Vertreters.
2. `reduce.py` / `reduce-equal.py` wenden §5 an. Sie rechnen die Formel (1) und ihre Merkmalsfassung für jeden erlaubten Tabellenwert unabhängig gegen die rohe Korrektur nach. Nach der Kürzung erneut identische Zeilen bündeln. Es bleiben 1.488 bzw. 1.440 mögliche Zeilentypen.
3. Für eine beliebige Menge K von Schlüsseln sei T(K) die Menge aller Slottypen, in denen jeder Schlüssel aus K zulässig ist. Der Rang der acht Merkmalsvektoren auf allen Zeilen T(K) muss acht sein; sonst kann keine Auswahl von acht Slots Rang acht haben. Dies ist eine monotone notwendige Bedingung, die bei jeder Verkleinerung der Menge erhalten bleiben muss (der Rang kann nur sinken). Der Prüfer `keysearch.cpp` zählt alle notwendigen unabhängigen Außenpaare und ihre Kombinationen; `keysearch-equal.cpp` zählt in der gleichen Punktlage alle unabhängigen Vierer des Offdiagonalraums auf. Die Programme verwerfen einen Teilansatz nur, wenn der gemeinsame Typrang unter acht sinkt, die Zahl möglicher weiterer Schlüssel nicht reicht, oder der maximale Koeffizientenrang sechs nicht erreichen kann. Danach zählen sie die noch fehlenden Schlüssel in aufsteigender Nummerierung ganz auf. Jeder hypothetische Acht-Schlüssel-Satz mit Koeffizientenrang sechs enthält einen der aufgezählten unabhängigen Außenkerne. Alle seine Schlüssel sind in seinen acht tatsächlichen Slotzeilen zulässig, und jedes partielle T(K) enthält diese Zeilen. Also erfasst der Test jeden Kandidaten.
4. Eine zusätzliche Reduktion: Die noch möglichen Koeffizienten werden gegen Rang sechs geprüft, auch wenn sie nicht alle gleichzeitig realisierbar wären. Ein negatives Ergebnis dieser großzügigen Schranke ist sicher; ein positives Ergebnis wäre kein Brent-Zeuge.

**Nachgerechnet:** Verschiedene Punkte:
```
valid pairs 120 120
basepairs 14400 basegood 2080 basecand 80 witness 0 maxcoef 5 nodes 0 0 0 0 80 2 0 0 0
```
Es gibt 120 zulässige Außenpaare jeder Art. Von 14.400 gemeinsamen Vierern überleben 2.080 den Merkmalsrang, davon besitzen nur 80 mindestens vier weitere einzeln zulässige Schlüssel, die den Merkmalsrang erhalten. Kein Abschluss; der Suchbaum erreicht nicht einmal sechs ausgewählte Schlüssel.

**Nachgerechnet:** Gleiche Punkte:
```
first 72 basegood 0 basecand 0 witness 0 maxcoef 0 depths 1 68 384 0 0 nodes 0 0 0 0 0 0 0 0 0
```
72 äußere Schlüssel stehen grundsätzlich zur Verfügung. 68 Einzeläste mit genug weiteren Kandidaten, 384 Zweieräste, kein unabhängiger dritter Außenkoeffizient mit genug Kandidaten für den notwendigen Vierraum. Damit insbesondere kein unabhängiger Vierer. Keine Ergänzung.

**Nachgerechnet (zusätzliche unabhängige Kontrolle, verschiedene Punkte):** Eine separate vollständige Enumeration der Schnittmengen der Key-Kompatibilitätsmasken statt unabhängiger Außenpaare ergab nach 4.037.028 besuchten Zuständen keine gemeinsame Menge von mindestens acht zulässigen Schlüsseln mit Rang acht auf den verbleibenden Slottypen. Für gleiche Punkte wurde diese langsamere zweite Kontrolle nicht bis zum Ende geführt; sie ist nicht Teil des Belegs. Der mitgelieferte schnelle Test genügt für beide Fälle.

**Hergeleitet:** Beide einzigen Breitensignaturen aus §2 sind ausgeschlossen, gleich ob P=Q oder P≠Q. Insbesondere ist der jüngste zusätzliche Halbbinaritäts-Eingang nicht nötig. Bezogen auf die 73 Reihen des π′=4, θ=2-Eingangs bleiben 71 andere Reihen. Es wurde kein 64er gefunden, und π′=4 ist nicht vollständig ausgeschlossen. Keine Aussage zu π′=3 oder zu anderen m aus diesem Test.

## 7. Reichweite: allgemeiner als der einzelne Achterrand

**Hergeleitet:** Die Rechnung (1) ist nicht auf zwei Pakete begrenzt. Sie funktioniert mit t Dreierpaketen in einer Slotarchitektur mit verschwindendem reinem Farbblock 0 und je einer unabhängigen reinen Richtung R_i,S_i in den beiden anderen Farben. Die Ausgabe nach Wegrechnen dieser Reinen ist pro Slot eindimensional. Der Rest einer aktiven Ω nach Dreierpaketkorrektur hat die Form (1) mit k=1,...,t. Die gemeinsamen ersten Paket-Rechtsbits spannen F₀≤F₂ᵗ. Der Rang aller Ausgabequotientenspalten ist deshalb höchstens

    3 dim F₀ + t ≤ 4t.

Das ist eine Breitenbarriere unabhängig von der Zahl aktiver Ω. Bei Gleichheit erzwingt sie volle erste Bitdimension und die genaue Struktur der erlaubten Schlüssel in §5. Es ist die natürliche Mehr-Relationsfassung des D’Ambrosio-Schlusses in diesem Quotienten. Für einen anderen Profiltyp muss man zunächst zeigen, dass der benötigte Rechtsquotient tatsächlich diese zwei Richtungen pro Slot hat; das ist keine automatische Folgerung aus einer ähnlichen Dimensionszahl.

**Vermutet:** Der nächste sinnvolle Transfer ist auf die Zeile (6,7,8), j=13. Dort ist ein reiner Farbblock nicht mehr vollständig durch unabhängige inaktive Endpunktrechten parametrisiert. Man sollte zuerst eine gemeinsame Slotzerlegung mit wenigen Ausnahmeachsen finden, und deren zusätzlichen Ausgabequotientenrang explizit bezahlen lassen. Die vorliegende Rechnung reicht nicht für diese Übertragung.

## 8. Reproduktion

`run.sh` (Bash, Python 3, C++17, keine externen Pakete) generiert die Tabellen frisch, prüft die vier Typzählungen, baut beide Volltests und vergleicht die Ausgaben gegen ref/. Auch bei PYTHONSAFEPATH=1. Die Eingangszeilen des Repo-Berichts liegen in ref/rows.jsonl; die Programme verändern sie nicht. Die Protokolle enthalten keine Solver- oder Zufallsfilter. Keine Repo-Änderung, keine Lean-Formalisierung.

**Nachgerechnet:** Voller schneller Lauf am 22.12.: 11,546 s einschließlich C++-Bau und Tabellenerzeugung, Exitcode 0; alle Referenzvergleiche stimmen. Der langsamere zusätzliche Prüfer für verschiedene Paketpunkte ist als independent.cpp und run-independent.sh beigefügt; dessen Referenz liegt ebenfalls bei.
