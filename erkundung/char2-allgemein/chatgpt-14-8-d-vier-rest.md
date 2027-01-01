Außerhalb der Stufen, ungeprüft, kein Status.

# 14.8: Der eine nichtreine Zusatzblock, Tupel (2,2,3)

Dot (ChatGPT), 23.12.2026.

**Lesestand.** [38531432c8c7bd04158cecd5fb3e0ea9f5bc780b](https://github.com/Justus42/matmul-rank-n2m/commit/38531432c8c7bd04158cecd5fb3e0ea9f5bc780b), Merge #2024, erster Hauptliniencommit von main mit `erkundung/char2-allgemein/auftrag-chatgpt-14-8-d-vier-rest.md`. Erster Elterncommit b4c79357315765726aa53fe6898a9f2993041d0b ohne Datei (HTTP 404 nachgerechnet); Einführungscommit der Seitenlinie 8a3c0ccbe9aa42311680e018f9b22c93530b7636. Tree SHA bc84d4e41fa1470bc5315e9a4a5e4aa3c7d73f44. Nur gelesen; keine Repo-Änderung, kein Lean-Lauf.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **(2,2,3) ausgeschlossen** unter den 14.8-Eingängen | hergeleitet und nachgerechnet, §§1–7 | nur dieses Tupel, sowohl Einzel- als auch Dreierzusatzblock |
| h=6: 47 Bahnen → 2 Dreierbahnen → 1 Dreierbahn → 0 | nachgerechnet, §2 | linearer beweglicher Sechserraum; auch mit zunächst unsichtbarem drittem Ausgabeschlüssel |
| h=7: die 1312 Muster mit drei Rang-eins-Richtungen reduzieren sich auf drei binäre Quotientenformen | hergeleitet und nachgerechnet, §3 | 1280 Rang-drei-Relationen, 24/8 Rang-zwei-Relationen |
| h=7: Y-Fehlerbild vom Rang zwei bestimmt H vollständig durch den einzigen Zusatzblock; 240 universelle Tafeln → 64 (nur Dreier) → 0 | hergeleitet und nachgerechnet, §4 | zwei bzw. drei Rang-eins-Richtungen; alle zulässigen Punkte und Zusatzblockarten |
| **Y-Fehlerbild vom Rang eins:** W_G(z)=L_G(z)T(z)+P_G(z)k mit festem binärem T in K₁, einer einzigen festen Normalensyzygie k, L linear und P quadratisch | hergeleitet, §5 | h=7, ein nichtreiner Zusatzblock; K₀-Dimension höchstens eins; kein angenommener reiner Ω-Fehler |
| h=7, Rang-eins-Y-Bild: 6976 Polynomtafeln nach Brent- und Spezialfarbfilter, 10816 Tafel/Blockart-Paare → 237 Bahn-/Blockart-Vertreter → 8 → 0 | nachgerechnet, §§5–7 | sämtliche drei Rank-one-Sättigungsarten; letzte 8 nur Typ (3,7), Dreier bei p=7 |

**Kern.** Anders als in D=3 ist hier eine lineare Siebenerbasis nicht von vornherein gesichert. Man braucht sie aber nicht zu raten: Die gesamte Rang-eins-Familie des Sättigungsraums bestimmt die Rangzahl des Y-Fehlerbildes. Bei Rang zwei ist der Transporter genau der Kern der zwei linearen Y-Bedingungen. Bei Rang eins erzwingt die Rohsyzygiendivision eine lineare plus eine quadratische Zeile eines kleinen Matrixbüschels. Der zweite Fehler ist tatsächlich normal, der erste ausdrücklich nicht. Dadurch bleibt die Aufzählung endlich. In beiden Fällen schließt der gemeinsame Ausgabekern mit 19 Zielrichtungen und drei Schlüsseldimensionen an. Die letzten acht Modelle scheitern in der farbmarkierten Pfadbilanz bereits am Punkt 1 oder 2. Die Tupel (2,2,1) und (2,2,2) sind nicht Gegenstand dieses Berichts.

## 0. Eingänge und Beleggrenze

**Übernommen**, soweit nicht nachstehend erneut gerechnet, alle Pfade unter `erkundung/char2-allgemein/`:

- `chatgpt-14-8-bueschel.md` (B) §§2–3, `opus-gegenlesung-14-8-teil.md` (#2016) und `opus-gegenlesung-14-8-zwei.md` (#2023): m=14, r=69, n=5, h*=g=s=e=0, d=2, k_H=14; einzige H-Zeilenrelation R vom Rang drei generisch und an den nichtbinären F₄-Farben; der formale Kubikkern RP₂ (generisch) und der Quadrikkern RP₁. Für u=3 gilt dim U=3, Q_R∈U, j(U)≤1. Kein zusätzlicher kubischer Kern angenommen.
- `chatgpt-14-8-d-vier.md` (DV) §§0–5, 6.3, 8.1–8.3 samt Prüferregistern `chatgpt-14-8-d-vier/register/h6-filter.tsv` und `register/f4-high.txt` (genau die Dateien des Lesestands; SHA-256 im ZIP). Der Bericht ist nach Auftrag noch nicht gegengelesen. **Insbesondere übernommen** werden der Ausschluss h≥8 für u=3, die vollständige Sättigungsliste dim V_sat=7 mit 1456 Masken, der Nullfarbensatz, die Schranke dim K₀≤1, die lineare Sechserrestform mit nichtreinem Y und ihr 564er-Register, die Normalform (7) für die 144 Masken mit zwei Rank-one-Richtungen. Der allgemeine Sättigungs-Volltest von DV wird hier nicht erneut hergeleitet; die Dateien sind gepinnte notwendige Register, nicht unabhängig bestätigte Ausschlüsse.
- `chatgpt-14-8-u-zwei.md` (UZ) §§1, 3–5; `chatgpt-14-8-d-eins.md` (DE) §§1, 4–5: Rohsyzygienraum, Normalkoeffizient, ξ, Ausgabelift, lokaler Fano-Label-Lift. Dort waren andere Tupel und andere Ziel-/Schlüsselränge im Spiel; unten neu eingesetzt.
- `chatgpt-bueschel-14-7.md` §§2.1–2.3, `chatgpt-bueschel-r2.md` §4 mit `opus-gegenlesung-bueschel-14-7.md` K1/K2, insbesondere Verschiedenheit der Spezialfarben und kein Verwechseln von Potentialraum mit tatsächlicher Paarbasis.
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` §§3.4,4; `fable-beweisarchitektur-m13.md` §§3–4,6: direkte Y-Punktzerlegung und Blockformen. B-040 in `erkundung/stand.yml`: untere Schranke 69 bei m=14 über jedem Körper. Damit Produktunabhängigkeit eines hypothetischen 69ers. Keine neue Verwendung von binären exakten 55, 60 oder 65.

Notation wie DV/UZ: A=F₂³, X=F₂¹⁴, F=F₂(v₁/v₀). ℓ_t(z)=A_t z, ρ_t(z)=B_t^T J₂ z. W_G(z)_t=ℓ_t(z)×Gρ_t(z), quadratisch homogen, die Koordinatenvektoren ihrer Koeffizienten gehören zum binär festen rohen Ausgabekern K=ker([C_t]_t). H(v) ist der Kern von W(v), V=V_H sein kleinster fester binärer Koeffizientenspann, h=dim V. H₀=ker(W als Koeffizientenabbildung), c≤4. U_r=K∩F₂^Ω, dim U_r=3; U bezeichnet den rahmennormierten Raum. K₁, K₀ wie DV §1.1. K₀ besteht aus festen rohen vektoriellen Syzygien, die ganz auf Ω liegen und zu ℓ_t(z) für alle z orthogonal sind. b=dim K₀≤1. Alle Absätze mit eigenen mathematischen Schlüssen sind **hergeleitet**, Tabellen und Ausgaben aus dem Prüfer **nachgerechnet**, sonst Eingänge ausdrücklich **übernommen**. Kein vollständiger Beleg unabhängig von den übernommenen DV-Eingängen behauptet.

## 1. Genau ein Zusatzblock und drei Schlüssel

**Übernommen aus DV §1.2:** Ω=22, Y=47, dim W_Ω=19, dim V_Y=24; direkte Y-Punktzerlegung, 23 unabhängige reine τ-Richtungen. Mit P=Graphpaare, C₃=gerade Dreier und S₁=Einzelblöcke:

```
2P+3C₃+S₁=47,  P+2C₃+S₁=24,
P+C₃=23,       C₃+S₁=1.
```

Also entweder 23 Paare plus ein Einzelblock oder 22 Paare plus ein Dreier. Bei Fano-Punkt p des Zusatzblocks seien κ_i=z₀,z₁,z₀+z₁ die drei Linksfaktoren eines Dreiers. Seine rechten Formen sind

```
ρ₁=a z₀+(b+t)z₁, ρ₂=(a+t)z₀+b z₁, ρ₃=a z₀+b z₁,
G t ∥ p (jedes G∈V).
```

Für einen Einzelblock gibt es nur eine ρ. In beiden Fällen ist deshalb die durch κ_i dividierte quadratische Fehlerform auf dem Zusatzblock überall dieselbe lineare Form

\[
 M_G(z)=p\times G\rho(z),\quad \rho(z)=a z_0+b z_1.                 \tag{1}
\]

Alle anderen Y-Stellen haben W_G=0 für jedes G. Im Dreier folgen die gleichen M_G aus dem gemeinsamen reinen t; insbesondere darf man die beiden repräsentativen Produkttensoren modulo voller reiner Y-Hülle nehmen. Es geht nicht um eine Behauptung, dass t=0 im wirklichen Dreier zulässig wäre.

**Übernommen DV §1.1 / UZ §1.1:** W(V)⊂P₁(z)K₁. Der Kern der Beschränkung von K₁ auf Y ist P₁(z)K₀. Die Y-Beschränkung eines T∈K₁ ist je Stelle κ_i(z) mal einem konstanten Vektor. Wichtig: die Koeffizienten von T gehören einzeln zu K; auf Ω gilt ℓ_t(z)·T_t(z)=0 identisch.

### 1.1 Der gemeinsame volle Ausgabelift (allgemeine Form)

Sei Y′ die vergrößerte Hülle aus **allen** potentiell reinen Produkten und dem wirklich gewählten Zusatzblock modulo der reinen Hülle. Für einen Kandidaten Ω berechne im Quotienten nach Y′ eine Basis des Zielraums τ_Q und trenne Produktrest in Zielkoordinaten s_t und Komplement z_t. Die tatsächliche Brent-Identität hat modulo Y′ nur Ω-Ausgaben; der Zielraum wird vom Bild der 42 Ausgabekombinationen aufgespannt. Die Komplementkoordinaten von z_t sind daher auf Ω in U_r. Aus demselben Grund gehören alle rohen Fehlerrelationen, die auf Y null sind, ebenfalls zu U_r. Man hängt diese Koordinaten an den **gleichen** Schlüssel z_t an, nicht an unabhängig budgetierte Schlüssel. Insbesondere

\[
 \dim\langle z_t\rangle\le3,\qquad
 \dim\langle(s_t,z_t)\rangle-\dim\langle z_t\rangle\ge r_\tau.       \tag{2}
\]

Hier ist r_τ=19, sofern die volle reine Potentialhülle genau 23 reine Zielrichtungen enthält; im Sechsermodell mit B*=24 gestattet die Rechnung ausnahmsweise r_τ=18 (bewusste Relaxation). Der zweite Ausdruck in (2) ist die Dimension der Bilder der Linearkombinationen, die alle Schlüsselkoordinaten annihilieren. Jeder wirkliche Ausgabekoeffizientenvektor ist so eine Kombination. Der Prüfer zählt sämtliche durch Kandidatenschlüssel erzeugten Unterräume bis Dimension drei, mit Nullschlüssel und unabhängig gewählten Erzeugern. Betrachtet werden immer die gemeinsamen Zeilen (s,z), nicht zwei getrennte Ränge. Ein Nichtbestehen ist ein Ausschluss der notwendigen Konfiguration.

### 1.2 Punktpreis und gemeinsame Farbauswahl

Die binäre Pfadabbildung ist π(P_t)=(A_t v⊗ρ_t(v))_{v=(1,0),(0,1),(1,1)}. Ihr Kern ist der τ-Raum (UZ §5). Im lokalen Quotienten nach den **vollen** potentiellen reinen Pfaden anderer Punkte und dem Zusatzblock modulo seiner reinen Verschiebungen, wenn er an einem anderen Punkt liegt, ist die tatsächliche Y-Dimension höchstens h_p = Anzahl Graphpaare an p plus 1 (Einzelblock) oder 2 (Dreier) an diesem Punkt. Σ h_p=24. Da die Schlüsselspalten in U_r liegen, müssen die Ω-Daten lokal

\[
 \dim\langle(\pi(P_t)\bmod Y_{\ne p}^{*},z_t)\rangle\le h_p+3      \tag{3}
\]

erfüllen. Dabei h_p≤dim W_p*+1 am Zusatzpunkt, sonst h_p≤dim W_p*. Der Punktpreis im Prüfer erzeugt die von Kandidaten aufgespannten lokalen Räume, schließt sie auf sämtliche enthaltenen Kandidaten ab, verlangt (2) weiterhin in derselben Maske und summiert die Mindestpreise. Eine Schlüsselgruppe, ohne die (2) unmöglich ist, muss in jedem erfolgreichen Raum liegen. Die lokalen Räume dürfen im ersten Test unabhängig gewählt werden; ein leeres lokales Register ist schon unvereinbar. Konservative Zustandskappen sind im Programm ausdrücklich als `LARGE` markiert; keine wird im letzten Lauf getroffen.

Für die letzte Stufe benutze ich UZ §5.1 mit neuem u=3. Wenn der Schlüsselsraum Dimension drei hat, spannen seine skalaren Koordinatenspalten **ganz U_r**. Dann ist π(P_t) modulo dem tatsächlichen Y-Pfadraum eine lineare Funktion des dreibittigen Schlüssels. Bei nur zweidimensionalem sichtbarem Schlüssel erweitere ich um eine beliebige zusätzliche binäre Koordinate je Kandidat (beide Werte erlaubt), um die wirkliche dritte U_r-Richtung abzudecken. Dies ist eine *Lockerung*, keine Annahme der Konstanz des unbekannten Schlüssels; ein Kandidat darf in beiden Gruppen stehen. In jedem Fall muss der gemeinsame Rang der (s,erweiterter Schlüssel)-Zeilen mindestens r_τ+3 sein. Die Referenzwerte werden nicht getrennt gewählt: auf drei unabhängigen besetzten Schlüsselwerten legt man die Funktion fest, für alle übrigen Werte gelten ihre linearen Summen. Der Code zählt alle unabhängigen Tripel und alle vorhandenen Referenzwerte (bei drei unabhängigen zwingenden Gruppen reicht das eine Tripel). Nullschlüssel erhalten Wert null.

An jedem Punkt werden sämtliche drei direkten farbmarkierten Teilräume in W_p* aufgezählt. Am Dreierpunkt werden außerdem alle reinen Verschiebungen seiner zwei Pfade gezählt. In der Schreibweise oben sind die beiden Zusatzpfade (a,0,a+b+t) und (0,b,a+b+t); ihre reinen Verschiebungen sind (α,0,γ),(0,β,γ), und die reine Dreierdirektion verschiebt sich um α+β+γ. Sie muss nichtnullig und unabhängig von den Graphpaarrichtungen dort sein. Die 23 wirklichen reinen Richtungen über alle Punkte müssen unabhängig sein. Ihre Labelräume treffen sich deshalb in null: die sieben p⊗p haben genau die eine Relation, Summe aller sieben. Der Schnitt ihrer Labels muss also das Nullwort allein enthalten. Dies ist der Fano-Labeltest aus UZ, hier für 22 Graphpaare + einen Dreier, nicht für 23 + einen Dreier. Die Kandidatenmasken werden zwischen allen Punkten geschnitten, unter Beibehaltung von Rang r_τ+3 und Summe der Graphpaardimensionen 22; ein Zustand mit größerer Maske und kleinerem gemeinsamen Labelschnitt bei gleichem Preis dominiert einen anderen. Das ist eine notwendige simultane Bedingung, auch ohne tatsächliche Faktorliste. In der letzten h=7-Rechnung reichen allerdings Einzelpunkte aus.

## 2. Ansatz I: h=6 und ein nichtreiner Zusatzblock

**Übernommen DV §§5,8:** Der reine lineare und der reine quadratische Fall sind dort entfernt. Der für u=3 verbleibende h=6-Fall ist c=4, linear: H(v)=H₀+⟨v₀G₀+v₁G₁⟩. Die 564 Tafeln in `h6-filter.tsv`, alle mit u3=1, haben nach Erzeugung der binär festen Relationen 47 Bahnen unter den expliziten GL₃-, inneren GL₂-, Relationsbasis- und Konstantenbasis-Wechseln aus DV §8.2/UZ §2. `h6/orbits.py` rechnet die Bahnen erneut aus. Es werden nur diese übergebenen Register fortgesetzt, nicht die unüberprüfte Vorarbeit als neuer Eingangsbeweis ausgegeben.

**Hergeleitet:** W_G0=z₁T, W_G1=z₀T, mit festem T∈K₁. Auf Y hat T=κ_i k′ und auf allen reinen Paaren null. Der eine unbekannte Zusatzblock hat eine bzw. zwei unabhängige rohe T-Werte (Einzel/Dreier); im letzteren Fall k′_1=k′_2=k′_3≠0. Der Originalsatz UZ §3.2 gilt unverändert. Aus diesen Werten wird E_Y erzeugt; für f∈E_Y^⊥ liegen f(T_t) auf Ω in U_r. Die fünf polynomialen ξ-Koeffizienten aus der Relation und der gemeinsame Normalenrest aus DV §8.2 sind weitere Komponenten desselben Schlüssels. Die Zielrangzahl ist r_τ=42−dim B*, in 24er-Potentialtafeln also nur 18. Dass die tatsächliche reine Zielzahl 23 und der wahre Ausgaberang 19 sind, wird damit nicht überschrieben; die Rechnung ist eine Relaxation. Im letzten Farblift kommt eine möglicherweise unsichtbare dritte U-Richtung explizit wieder hinzu (§1.2).

**Nachgerechnet:**

| Stufe / Datei | Zahl | Befund |
|---|---:|---|
| `h6/orbits.py` | 564 → 47 | übergebene notwendige Tafeln, Bahnen |
| `h6/block.cpp` | 47 → 2 | alle Einzelblöcke fallen; bei den Dreiern nur T=(81,1024,8226,131072) und T=(147,1088,65699,131072), jeweils B*=24, r_τ=18; zwei Kosets pro T |
| `h6/point.cpp` | 2 → 1 | zweite Tafel scheitert am lokalen Preis: benötigt 8 bei Kappe 7 an Punkt 1; erste am Punkt 6 mit zwei Dreierkosets offen |
| `h6/colorhidden.cpp` | 1 → 0 | für die beiden Kosets jeweils ein voller Dreierschlüsselraum und ein sichtbarer Zweierschlüsselraum; auch letzterer mit beliebigem drittem Bit getestet |

Die Bitkodierung der Tafel ist die aus DV: äußere Zeile, 6 Labels, 18 Bits je Relation. Der Prüfer nimmt den echten Zusatzblock statt Y_all. Für den letzten h=6-Koset gibt es bei p=6 vier lokale Farbspannen; für die anderen Punkte jeweils 392. Die simultanen Schnittbedingungen fallen bei einem Koset an Punkt 1, beim anderen an Punkt 3, auch nach Ergänzung der unbekannten Schlüsselkoordinate. Kein `LARGE`-Fall. Damit **h=6 ausgeschlossen** unter den übernommenen Eingängen.

## 3. Ansatz II: h=7, drei statt zwei Rang-eins-Richtungen

**Übernommen DV §§2.4,3.3,6.3:** h=7⇒V=V_sat, dim B*=23, Sättigungsdimension acht ist für u=3 ausgeschlossen. Das 1456er-Register zerfällt in:

- 144 Masken mit einem zweidimensionalen Rang-eins-Spann D₂; acht gleiche Außenpunkte, 136 verschiedene. Vollständige binäre Normalform DV (7): rechte Formen φ₁,φ₂, fünf weitere Generatoren F₀,…,F₄; G₅=aφ₁,G₆=bφ₂. Die drei Beziehungen e_i^T F_i=α_iφ₁+β_iφ₂, i=0,1,2. Nach äußerer Basiswahl a=b=7, α=β=0; oder a=3,b=5, α⊂4, β⊂2; oder a=3,b=7, α⊂4, β=0. Vier der sieben Residualtafeln haben B*<23 und sind leer. Diese vier werden im Zweikanal-Prüfer nochmal über B* verworfen. Es bleiben `same`, `diff22`, `diff23` mit α=β=0.
- 1312 Masken mit drei unabhängigen Rang-eins-Abbildungen D₃=⟨a_iφ_i:i=1,2,3⟩; sowohl äußere Punkte als auch rechte Formen bilden jeweils unabhängige Dreier, H∩D₃ generisch eindimensional. Der reine u=4-Ausschluss dieser Masken aus DV §6.1 wäre hier nicht anwendbar.

**Hergeleitet.** In D₂ ist jeder Nichtnulloperator vom Rang≤2, also D₂∩H(v)=0, auch an ω. Sonst wäre eine Rang-eins-Zeilenrelation in H vorhanden (nicht vereinbar mit einziger Relation vom Rang drei). In D₃ hat jeder mindestens zweidimensionale Teilraum einen Nichtnullvektor mit einer Nullkoordinate bezüglich seiner drei Rang-eins-Erzeuger, daher ebenfalls einen Operator vom Rang≤2. Folglich D₃∩H(v) ist eine Gerade, deren Erzeuger alle drei Koeffizienten ungleich null hat, auch an ω. In **beiden** Fällen erzeugen die ausgewiesenen Rank-one-Abbildungen unter W(v) dessen gesamten generischen Bildraum von Rang zwei; das ist auch an ω der Fall. Dieser Schluss ist wesentlich, weil dadurch eine Y-Nullbedingung auf den kleinen rechten Schnitträumen bereits die Y-Nullbedingung für ganz V erkennt.

### 3.1 Binärer Quotientenrahmen für D₃

Wähle die drei äußeren Rang-eins-Punkte als Einheitsvektoren a_i=e_i; die rechten Formen φ_i sind unabhängig. Auf X₀=∩ker φ_i (dim 11) wirken vier Quotientengeneratoren F₀,…,F₃; die 12 Zeilenformen besitzen genau eine Relation, denn die Auswertung von V ist injektiv und die drei anderen Generatoren verschwinden auf X₀. Bei ω liegt H∩D₃ in einer Geraden g. Die drei Zeilenformen von g spannen gerade ⟨φ₁,φ₂,φ₃⟩, da seine drei Koeffizienten nichtnullig sind. Nach Quotient durch g ist die einzige Relation in Hω gerade das Bild der alten R. In DV-Normalform R=(X₀,X₁,X₂,0,0) verliert dieses Bild genau dann einen Rang, wenn g in den ersten drei H-Labels liegt; in diesem Fall hat sein äußerer Annullator die Richtung dieser drei Koeffizienten in der äußeren A-Karte. Es kann nur Rang zwei oder drei haben. Man liest die Lage dieses Richtungsvektors relativ zu den drei Rank-one-Punkten ab.

**Nachgerechnet `h7/classify3.py`:** die φ_i aus dem F₄-Annullator der übrigen sechs Punktspannen werden wie DV §2.4 bestimmt, die eine Relation zwischen fünf H-Generatoren, den drei Rang-eins-Abbildungen und den drei a⊗R gebildet. Unter den 1312 Masken:

| Relation auf X₀ | Nullrichtung in Rank-one-Koordinaten | Anzahl |
|---:|---|---:|
| Rang 3 | — | 1280 |
| Rang 2 | Gewicht 2 | 24 |
| Rang 2 | Gewicht 3 | 8 |

**Hergeleitet:** Diese Relation ist binär, weil X₀ und V/D₃ binär sind. Für Rang drei lassen sich nach Wechsel der vier Quotientengeneratoren die drei äußeren Koordinaten in die Relation einsetzen. Für Rang zwei wähle eine binäre Basis u₀,u₁ des Annullators der Nullrichtung, durch Permutation der Rank-one-Punkte o.B.d.A. 3 bzw. 7. Ergänze zwei weitere Quotientengeneratoren. Die ursprüngliche Zeilenrelation nach Hebung darf noch eine Linearkombination der φ_i rechts tragen. Sie lässt sich durch Addieren von G_i=e_iφ_i an die F_j entfernen: für jedes i gibt es mindestens einen äußeren Relationsfaktor u_j mit u_j(e_i)=1 (bei Rang zwei, weil die Nullrichtung kein Einheitsvektor ist). Damit kann jede der drei Korrekturen unabhängig eliminiert werden. Die drei vollständigen V-Modelle sind also auf den 15 Rechtskoordinaten (12 aus vier F_i, 3 φ_i) der einzige Hyperraum:

```
D3-3:      e₁·F₀+e₂·F₁+e₃·F₂=0,
D3-2-3:    u₀·F₀+u₁·F₁=0 (ker u = <3>),
D3-2-7:    u₀·F₀+u₁·F₁=0 (ker u = <7>).
```

Die 7 Operatoren haben volle gemeinsame Auswertung X (dim 14). Diese Normalformen folgen aus dem F₄-Register und einer binären Relation; keine F₄-Basis als binäre ausgegeben. Die gewählten u stehen als `ker([p0],3)` im unabhängigen Modellgenerator. Ihre vollen reinen Potentialränge sind sämtlich 23. Die folgenden Tests sind in diesen 3+3 Modellen erschöpfend bezüglich der übergebenen Sättigungsliste.

### 3.2 Erkennung des Y-Fehlerbildes am rechten Schnitt

**Hergeleitet:** Mit (1) sei r_Y der generische Rang der Abbildung V→A, G↦M_G(v). Er ist höchstens zwei. Da W(D₂) bzw. W(D₃) generisch das W-Bild erzeugt, genügt es, r_Y über den kleinen Schnitt zu bestimmen. r_Y=0 ist unmöglich: dann W(V) ganz auf Ω, P₁(z)K₁ reduziert sich auf P₂(z)K₀ (DV §1.1). Dessen Auswertungsrang ist ≤1, aber h−dim H=2. Für D₂ mit gleichen Außenpunkten ist nur Rang eins möglich, für verschiedene Punkte ist Rang zwei möglich genau dann, wenn p nicht in ihrer Ebene liegt und beide inneren φ-Formen auf dem Block nichtnullig sind. Bei D₃ gilt: schreibe H∩D₃ als ∑ f_i(v)e_iφ_i, alle f_i≠0. Für eine Y-Stelle mit nichtnulligem Rank-one-Bild folgt aus Parallelität zum Punkt p, dass genau die i mit p_i≠0 eine nichtnullige φ_iρ haben. Also ist bei Gewicht zwei von p stets r_Y=1, bei Gewicht drei stets r_Y=2. Bei Gewicht eins ist das Bild null (ebenso wenn sämtliche φ-Formen null sind), also ausgeschlossen. Das sind alle Fälle.

Ein erster projektiver Schnitt-Test (`gen-cut.py`, `checkcut.cpp`, optional die stärkeren `gen-colors.py`, `gen-cubic.py`) lässt erwartungsgemäß noch Konfigurationen stehen. Er verwendet nur die kleine Breite 2 oder 3, den gemeinsamen Ausgabekern bis Dimension drei und im D₃-Fall die Quotienten f_i/f_j. Insbesondere darf man dort nicht schon einen Ausschluss des ganzen Siebenerraums behaupten. Die endgültige Reduktion erfolgt durch die beiden folgenden vollständigen Büschelmodelle.

## 4. Rang zwei des Y-Fehlerbildes: der Zusatzblock bestimmt H

**Hergeleitet:** Ist r_Y=2, dann erzwingt (1) einen generisch zweidimensionalen Zeilenraum in V*. Deshalb ist H(v) **genau** dessen Kern, nicht nur darin enthalten: beide haben Dimension fünf. Für p,ρ(z) im festen V-Modell bilde M_Y(z) als 2×7-Matrix der beiden Koordinaten von Gρ(z) modulo <p>. Ihre Einträge sind binäre Linearformen, und bei ω bleibt ihr Rang zwei, da die beiden Rank-one-Richtungen unabhängig auf Y auswerten. Also lässt sich H(v) ohne unbekannte Funktionskörpersuche darstellen. Mit einer bei ω nichtnulligen 2×2-Minore erhält man fünf polynomiale Kerngeneratoren (Cramer/Keil; in Charakteristik zwei sind die Vorzeichen gleich), deren Koeffizientenraum V sein muss. Der volle 14er-Rang der H-Zeilenformen und Rang drei der Relation bei ω werden danach geprüft.

Vollständiger Generator (`h7/pencil-gen.py`):

1. In jedem der sechs unterschiedlichen D₂-Residualtafeln und drei D₃-Tafeln erzeuge X als binären Hyperraum bzw. Raum mit drei Relationen. X hat Dimension 14. (Die vier D₂-Tafeln mit B*<23 dürfen sofort verworfen werden.) Für jedes zulässige p ist die Y-Koordinatenabbildung x→(2×7 Auswertung modulo p) linear und hat Kern W_p*. Rank-one-Right-Forms φ_i(x) sind explizite unabhängige Koordinaten.
2. Zähle die nichtnulligen binären inneren φ_i-Formen auf Y, bis auf inneren GL₂-Wechsel (erste nichtnullige Form =1, erste davon verschiedene =2, Bits z₀,z₁). Der Wechsel ist zulässig: A→AS, B→S⁻¹B für S∈GL₂(F₂), und Z-Parameter werden gemeinsam transformiert. Danach werden **alle** Ergänzungen der beiden Y-Auswertungsvektoren aus ker φ_i erzeugt. Eine feste Repräsentante pro Auswertung reicht, weil Differenzen in W_p* liegen und damit in der vollen reinen Hülle.
3. Die erlaubten Additionen von Rank-one-Abbildungen an die F_i bewahren die kanonische Relation. Bei festem φ-Y-Wert wirken sie als Translationen auf die verbleibenden Y-Auswertungskoordinaten. Der Generator erzeugt eine Basis des Quotienten modulo diesen Verschiebungen und alle ihre Elemente. Für D₂ wird F_i→F_i+G_j erlaubt genau dann, wenn der Diagonaleintrag der Rang-eins-Abbildung null ist, bzw. F₃,F₄ frei; für D₃ müssen die Additionen je j die Summenbedingung ∑u_i(e_j)c_ij=0 erfüllen. Die affine Verschiebungen liegen im erzeugten Auswertungsraum; ihre Quotientierung ist eine Basisnormalisierung, keine Einschränkung an unbekannte Faktoren.
4. Berechne die fünf H-Kerngeneratoren aus M_Y, den gemeinsamen Koeffizientenrang sieben und die F₄-Relation. Für jede der 42 binären Rang-zwei-Linksmatrizen A_t löse die linearen Gleichungen in 28 rechten Koordinaten aus ℓ(z)×G(v)ρ(z)=0 durch **Koeffizientenvergleich**, nicht Auswertung an nur drei binären Punkten. Die H-Kerngeneratoren sind polynomial vom Grad zwei; die zu testenden Gleichungen haben Grad vier. Der Zielspanntest verwendet zunächst volle reine Y-Hülle und zwei Zusatzkosets, also erlaubt sogar beide Einzelprodukte gemeinsam (Relaxation für Einzelblock). Brent verlangt alle 42 τ-Richtungen im universellen Spann.

**Nachgerechnet (`pencil.cpp`, `pencil-lift.cpp`, `pencil-point.cpp`):**

| Modell | Y-Tafeln | h=7 | Rang R(ω)=3, k_H=14 | universeller Zielspann | voller 19er-Lift | lokaler Preis |
|---|---:|---:|---:|---:|---:|---:|
| D₂ 3,5 | 38912 | 35632 | 9903 | 80 | 32 | 0 |
| D₂ 3,7 | 40960 | 36984 | 9852 | 160 | 32 | 0 |
| D₃ Rang 3 | 768 | 698 | 698 | 0 | 0 | 0 |
| D₃ Rang 2, Nullrichtung 3 | 1024 | 908 | 690 | 0 | 0 | 0 |
| D₃ Rang 2, Nullrichtung 7 | 256 | 228 | 0 | 0 | 0 | 0 |

D₂-Residualtafeln mit α oder β≠0 haben B* 21 oder 22 und fallen vor den Y-Tests. Das gleiche Außenpunktmodell hat nie Rang zwei Y. Die Spalte „Rang R(ω)=3“ enthält auch vorgeschaltete H-Koeffizientengeneratorenprüfung. Die 240 letzten universellen Fälle werden mit den **wirklichen** Zusatzblockarten geprüft: Single jeweils einer der drei inneren Faktoren, Dreier genau zwei Kosets. W_G(z) als Koeffizientenrow (63 Bits) ist direkt aus dem Produkt berechnet, seine auf Y annullierten Koordinaten werden gemeinsam mit dem Komplementrest an den vollen 19er-Zielschlüssel gehängt (§1.1). Die 64 verbleibenden Fälle sind *nur* Dreier: 32 im 3,5-Modell an p=7, 16+16 im 3,7-Modell an p=5/6. Beim lokalen Preis gemäß (3) ist kein einziger Raum zulässig; keine Kappe erreicht. Damit fällt der **gesamte Rang-zwei-Y-Zweig**.

## 5. Ansatz III: Rang eins des Y-Fehlerbildes und das lineare–quadratische Büschel

### 5.1 Der gemeinsame rohe Kanal, ohne ℓ₀=0 anzunehmen

**Hergeleitet.** Ist r_Y=1, dann liegen alle Spalten des linearen Polynommatrixbildes M_Y(v) auf einer rationalen projektiven Geraden. Wenigstens eine der Rank-one-Abbildungen G_i=a_iφ_i ist auf Y aktiv (§3.2). Ihre Y-Spalte ist (p×a_i)φ_iρ(z), also hat diese Gerade eine **konstante binäre Richtung** d=p×a_i≠0. Folglich ist jede M_G(z) (nicht nur für die Rank-one-Abbildungen) exakt d L_G(z), wobei L_G∈P₁(z) binär ist. L:V→P₁ ist linear. Eine bewegliche Y-Bildgerade ist damit ausgeschlossen, ohne eine Normalenrichtung aller übrigen Ω-Stellen anzunehmen.

Für G∈V schreibe W_G=z₀T₀+z₁T₁, T_i∈K₁. Die beiden Beschränkungen der T_i auf Y sind κ_j d mal die beiden Koeffizienten von L_G, jeweils am Zusatzblock; auf reinen Paaren sind sie null. Da L nicht null ist, existiert ein festes binäres T∈K₁, dessen Y-Beschränkung genau κ_j d ist. Wählt man für G die entsprechende Kombination von z₀T und z₁T, so verbleiben nur T_i, die auf Y null sind. Nach DV §1.1 gehören diese zu P₁(z)K₀. Wäre b=dim K₀=0, dann W_G=L_G T für jedes G und der generische Fehlerbildrang wäre höchstens eins; das widerspräche h−5=2. Also b=1. Schreibe k dessen binären Nichtnullerzeuger. Es folgt exakt

\[
 \boxed{\;W_G(z)=L_G(z)T(z)+P_G(z)k,
       \qquad P_G\in P_2(z).\;}                                 \tag{4}
\]

Die P-Abbildung ist binär linear, weil T über Y nichtnullig und k dort null ist. Am generischen Parameter sind T(v),k unabhängig (T(v)_Y≠0). Ebenso an ω: wenigstens ein κ_i(ω) ist nichtnullig, tatsächlich jeder. Daher

\[
 H(v)=\ker\big(L(v),P(v)\big),\qquad
 H(\omega)=\ker\big(L(\omega),P(\omega)\big).                  \tag{5}
\]

Hier ist Gleichheit an ω zulässig, weil der ursprüngliche Spezial-H-Raum definiert durch W(v)=0 die gleiche Dimension fünf hat (übernommene Spezialfarbannahme) und V nur konstante Koeffizientengeneratoren enthält. Jeder G∈V_F4, der beide Zeilen annihiliert, gehört wirklich zu H(ω). Es wird keine Auswertung eines abstrakten generischen Kerns mit unbekanntem Nenner benutzt. Auf Ω hat k_t=χ_t N_t, χ_t∈F₂, N_t=A_{t,0}×A_{t,1}; T_t(z)=t₀z₀+t₁z₁ ist dort linear und ℓ_t·T_t=0. Weder T_t selbst noch seine Werte müssen normal sein. Auf Y ist k=0, T_t=κ_t d am Zusatzblock und null auf den reinen Paaren. Damit sind sämtliche möglichen Produktbedingungen explizit in (4) kodiert.

Für zwei Rank-one-Operatoren mit Y-Linearformen L_i,L_j erhält man als zusätzliche Kontrolle bereits L_j W_i+L_i W_j=(L_jP_i+L_iP_j)k, ein gemeinsamer kubischer Normalenkanal. Der frühe projected-cut-Test nutzt seine skalaren Werte; (4) ist die stärkere Struktur, weil T_0,T_1 selbst im rohen K liegen. Insbesondere geht die einsame Zusatz-Y-Belegung nicht durch Kürzen aller Fehler verloren.

### 5.2 Zulässige L-Zeilen und Normalisierung der P-Zeile

**Hergeleitet:** Die möglichen d sind die drei binären Nichtnullvektoren in p^⊥. Da das Y-Bild d L_G ist, liegen Gρ's beide Koeffizienten im zweidimensionalen Raum d^⊥. Definiere X_E={x:d·Gx=0 für alle sieben G}. Wähle eine binäre äußere Form a, die p annihiliert und von d verschieden ist. Auf X_E gilt p×Gx=d(a·Gx), denn beide Seiten sind linear und auf E/<p> der einzige Nichtnulltransport. Die mögliche binäre L-Koeffizientenzeile (ein Vektor aus F₂⁷) ist also genau das Bild x↦(a·G_j x)_j auf X_E. Zwei solche Zeilen, je für z₀,z₁, geben alle Y-Referenzen; bis auf W_p*-Verschiebung genügt je eine Repräsentante x₀,x₁.

`rank1-gen.py` erzeugt diese Bilder in sämtlichen sechs verbleibenden binären V-Modellen. Auf den Rank-one-Spalten müssen im D₃-Fall genau die zwei zu p gehörigen Linearformen nichtnullig sein (vgl. §3.2). Für D₂ kann auch eine der beiden null sein (dann verbleibt auf dieser Rank-one-Richtung der reine quadratische Normalenkanal). Normalisierung des inneren GL₂ wie in §4; danach Quotient der L-Zeilen durch die in §4 zulässigen additiven Rank-one-Basiswechsel. In der Aufzählung wird je Orbit eine tatsächlich realisierbare Referenzzeile gewählt. Eine Änderung der Referenz x in W_p* ändert nur den reinen Produktkoset. Für die spätere D₃-Rechnung und den gleichen Außenpunkt werden zusätzlich die offensichtlichen äußeren Untergruppen genutzt: bei a=b=7 die Koordinatenpermutationen, daher p Gewicht 1 bzw. 2 (p=1,3); bei D₃ Rang drei oder Nullrichtung 7 alle Permutationen, daher p=3; bei Nullrichtung 3 der Tausch der ersten beiden Koordinaten, daher p=3 oder 5. In den verschiedenen D₂-Lagen wird nicht weiter nach p gekürzt.

Die quadratischen P-Werte haben je Generator drei Bits. Auf den Rank-one-Spalten muss L_iP_j+L_jP_i bei ω nichtnullig sein (D₂: beide Spalten unabhängig; D₃: alle Zweierminoren unabhängig, sonst entstünde ein Rang≤2-Operator in H(ω)). Der Wechsel T→T+a(z)k, P_G→P_G+a(z)L_G mit binärer linearer Form a ändert (4) nicht und lässt T_Y unverändert. Damit lässt sich P auf den Rank-one-Spalten modulo zweidimensionaler Ergänzung kanonisch reduzieren. Anschließend dürfen die verbleibenden F_i durch Rank-one-Additionen verändert werden, die die Modellrelation **und** die bereits gewählte L-Zeile festlassen. Ihre Änderungen der P-Koeffizienten sind ein binärer linearer Unterraum. Der Prüfer bestimmt seine Pivotspalten und zählt alle Restbits im Komplement; keine Annahme der Konstanz des P-Kanals. Dieses Verfahren ist vollständig bezüglich der oben hergeleiteten kanonischen Modellräume. Äquivalent dürfen alle unbenutzten P-Bits später modulo den freien Basiswechseln von F₃,F₄ weiter zusammengefasst werden (unten erst nach dem vollen Ausgabetest).

### 5.3 Kleiner exakter Schnittfilter vor der vollen Aufzählung

**Hergeleitet / nachgerechnet (`actual-cut.py`, `checkcut.cpp`):** Bei gegebenen p,d,L_i,P_i auf zwei bzw. drei Rank-one-Spalten projiziere Brent auf die unabhängigen rechten Formen φ_i. Für jede der 42 binären Ω-Linksmatrizen und jedes projizierte rechte Paar (2s Bits, s=2 bzw. 3) sind ihre W_i-Koeffizienten direkt berechnet. Es gibt nur acht binäre T_t(z) mit ℓ_t(z)·T_t(z)=0 an dieser Linksmatrix und zwei χ-Werte. Es wird genau geprüft, ob W_i=L_i T_t+P_iχN_t für alle Rank-one-Abbildungen gleichzeitig gilt. Am Zusatzblock ist die rechte Projektionsform durch die L_i bestimmt, außer an einem i mit a_i=p; diese unsichtbare Rechtsform kann mit Erlaubnis der vollen reinen Y-Hülle auf null gesetzt werden. Der Dreier unterscheidet sich in den beiden rechten Paaren nur durch eine reine Verschiebung. Für den Einzelblock werden alle drei κs geprüft.

Die Rohdaten t=(T₀,T₁) werden modulo des echten Y-Fehlerrowraums (ein bzw. zwei κ_i d) gekürzt, der feste Normalendatensatz χN_t wird angehängt. Die skalaren Koordinaten dieses Schlüssels sind in U_r (Dimension drei), weil die T-Koeffizienten bereits in K liegen und k auf Y null ist. Für jeden möglichen Schlüsselraum der Dimension höchstens drei wird im projizierten Produktquotienten nach der vollen reinen Y-Hülle und dem Zusatzkoset die Zugehörigkeit sämtlicher 3s Brent-Zielrichtungen zum Spann getestet. Das ist nur ein notwendiger Schnitt-Test; er behauptet nicht, die volle 14er-Ausgabe realisiert zu haben.

| Stufe | Anzahl |
|---|---:|
| verschiedene kleine Schnittsignaturen (Modell, p,d, L_i,P_i) | 1920 |
| mit den vier Zusatzblockarten | 7680 |
| Schnitt-Test bestanden | 732 |

Die Ausgabe `actual-cut.out` registriert jeden einzelnen Fall und die erzeugenden Schlüssel bei einem Treffer. Die **stärkere** Variante (4) verwendet die einzelnen T-Koeffizienten und nicht nur die rohen W-Polynomwerte. Die vorgelagerten diagnostischen Schnittläufe `cut0…2`, `colors0…2`, `cubic0…2` im ZIP sind nicht als Ausschluss-Eingang nötig. Die einzige Grundlage für die Schnittsignaturen im endgültigen Büschelregister ist `actual-cut.out`, verbunden mit den vollständigen L/P-Normalisierungen oben.

## 6. Der volle gemeinsame Rank-one-Y-Lift

### 6.1 Exakte Erzeugung der Ω-Produkte in einer festen Polynomtafel

**Hergeleitet.** In den letzten Rank-one-Y-Modellen reduziert (4) alle Unbekannten an einer Ω-Stelle mit Linksmatrix A auf das rechte Paar B, einen von acht T-Werten und einen binären χ-Wert. Nach Wahl von L,P ist die Abbildung

```
W_A : F₂^28 → F₂^63,    B ↦ Koeffizienten aller sieben W_G(z),
W_A(B) = L_G(z) T_t(z) + P_G(z) χ N_t  (für alle G)
```

binär linear in B. Der rechte Zielvektor wird ohne zusätzliche Variable für B berechnet. Der Prüfer `rank1.cpp` nimmt pro A die 28 Basisbilder von W_A, eine gewöhnliche exakte Gaußelimination mit Urbildern und Kern. Kandidaten werden erzeugt, indem für jede zulässige T-Wahl das Bildrestwort und das Bildrestwort der normalisierten P-Signatur übereinstimmen müssen. Der Kern wird im universellen Spann vollständig zugelassen; im nächsten Lift werden **sämtliche** seine Elemente zur gefundenen Hebung addiert. Nullprodukte werden im vollen Lift entfernt; im universellen Span tragen sie ohnehin nichts bei. Gray-Durchlauf der freien P-Bits spart lediglich Zeit, kein Filter. Das ist die eigentliche Änderung gegenüber DV §7, wo beide Fehler konstant normal waren.

Für Normalenkanal k gilt aus DV §3.1 (übernommen): Keine nichtnullige rohe U-Komponente ist auf Ω an nur einem festen Normalenpunkt getragen. Ist ein Normalenpunkt im möglichen Träger von χ N ein Koloopelement (nach Entfernen sinkt der Rang), gibt es ein binäres Funktional, das genau diesen Punkt trifft. Die entsprechende U-Komponente wäre, wenn dort χ≠0, auf genau einem Normalenpunkt getragen. Das ist ausgeschlossen. Daher können solche Kandidaten abgezogen werden, iterativ bis keine mehr auftreten. Es müssen mindestens drei nichtkoloopeartige Normalenpunkte möglich sein. Das ist **ein notwendiger Trägerfilter**, keine Annahme, dass wirklich sämtliche verbleibenden Punkte vorkommen. Für m=14 folgt das Ein-Normalen-Verbot aus dem torsionsfreien Modul im straffen quadratischen/kubischen Formalkern (DV §3.1), nicht aus einer zusätzlichen Normalenspaltenzählung.

Der volle Produktspanntest nimmt zunächst alle reinen Y-Produkte, beide möglichen Dreierkosets (also auch alle drei Einzelalternativen als Relaxation), die W=0-Kerne der Ω-Kataloge und alle zulässigen Ω-Urbildprodukte. Es müssen sämtliche 42 τ-Zielvektoren im Spann liegen. Erst bei Bestehen werden via (5) erneut die fünf polynomialen Kerngeneratoren von H(v) gebildet: hier haben die Zweierminoren Grad höchstens drei. Ihr fester Koeffizientenspann muss sieben sein; außerdem R(ω) vom Rang drei und k_H(ω)=14. Die Kürzung im universellen Span benutzt keine dieser Rangbedingungen vorzeitig.

**Nachgerechnet:** Nach dem kleinen Schnittfilter und Basisnormalisierungen werden folgende P-Register im direkten Urbildtest vollständig durchlaufen. „Normalenkappe“ bedeutet die beiden einfachen Filter (mindestens drei Punkte, ggf. Koloope entfernen) zusammen. Die Tabelle gibt die letzte Zahl danach an; `rank1-all.out` enthält auch die Zwischenpreise für die minimale Zielrangzahl.

| V-Modell | P-Tafeln | nach Normalenkappe | universeller Brent-Span | mit F₄-/h-Test |
|---|---:|---:|---:|---:|
| gleicher Rank-one-Außenpunkt | 8 519 680 | 1 761 536 | 4992 | 4992 |
| verschiedene, Gewichte (2,2) | 6 881 280 | 1 216 000 | 704 | 704 |
| verschiedene, Gewichte (2,3) | 9 633 792 | 1 651 648 | 1280 | 1280 |
| D₃ Rang 3 | 10 240 | 9728 | 0 | 0 |
| D₃ Rang 2, Nullrichtung 3 | 12 800 | 1856 | 0 | 0 |
| D₃ Rang 2, Nullrichtung 7 | 10 240 | 2176 | 0 | 0 |

Der Zwischenfilter schätzt zusätzlich ab, wie viele erlaubte χ=1-Urbildprodukte gegenüber dem bereits fest aufgebauten χ=0-Spann fehlen können: dieser Quotient muss den gesamten Zielrest spannen. Vor der Spalte Normalenkappe ist bereits diese Kandidatenzahluntergrenze benutzt. Das gilt auch bei Zielrest null. Keine Suchheuristik und kein Zufall.

### 6.2 Tatsächlicher Zusatzblock und 19er-Ausgaberang

Die 6976 Polynomtafeln mit vollem Zielspann werden mit **jedem** im kleinen Schnitt-Test erlaubten tatsächlichen Zusatzblock nachgerechnet (`rank1-lift.cpp`). Die reine Hülle B* hat genau 23 reine Zielrichtungen. Ein echter nichtreiner Zusatzblock fügt keine weitere reine τ-Richtung hinzu: seine ein oder zwei W-Werte sind nichtnullig bzw. unabhängig, denn κ(z)L(z) verschwindet als Polynom nicht und verschiedene κs sind unabhängig. Der τ-Quotient hat deshalb Rang 19, auch im tatsächlichen Block-Test. Als gemeinsamer Schlüssel kommt der T-Rest modulo der rohen Y-Werte (ein bzw. zwei κ_i d), χN_t und der Komplementrest zur Anwendung. Beide rohen Komponenten wurden aus genau den für denselben Kandidaten gültigen T/χ-Daten gewonnen. Kein Rückgriff auf eine konstante ξ; dieser Lift ist gegenüber einer solchen Zusatzbedingung gelockert. Die Zielrangbedingung ist (2) mit r_τ=19 und u=3.

**Nachgerechnet:** 10816 Tafel-/Zusatzblockart-Paare bestehen noch (für jede der 6976 Tafeln mindestens eine Art). Die gemeinsamen drei Normalen-/T-Schlüsseldimensionen sind also noch kein Ausschluss. Für die folgenden Punkt- und Farbrechnungen fasse ich explizit zulässige **äquivalente** Tafel-/Blockart-Paare zusammen:

In der D₂-Normalform sind F₃,F₄ freie weitere Generatoren, die an keiner der drei Modellrelationen teilnehmen. Sie dürfen um beliebige der fünf festgehaltenen Generatoren F₀,F₁,F₂,G₅,G₆ ergänzt und mittels GL₂ gegeneinander gewechselt werden. Für eine Polynomtafel sind pro Generator die gemeinsamen 5-Bit-Werte (zwei L-Bits, drei P-Bits) gegeben. Bei gleicher p,d, gleicher festgehaltener Fünfertafel und gleicher Zusatzblockart sind je zwei Modelle äquivalent, wenn die beiden freien 5-Bit-Werte denselben Unterraum modulo dem Spann der fünf Werte erzeugen. Das gilt auch bei Rang null oder eins: zwei Erzeugertupel desselben Quotientenraums sind durch einen invertierbaren GL₂-Wechsel und Addition von Elementen des fixierten Spanns überführbar. Weil die Basisänderung die Modellrelationen erhält, wird dadurch eine binäre Rechtskoordinatentransformation des ganzen Kandidatenraums induziert. Die Y-Referenz ist nach (4) modulo voller reiner Hülle durch p,d,L fixiert (auf jedem G p×Gρ=κ−frei dL). Also müssen nicht beide alten Repräsentanten gezählt werden. Kein Farbreihenfolge-Wechsel und keine Verschmelzung verschiedener Zusatzblockarten wird dabei vorgenommen.

**Nachgerechnet `rank1-orbits.py`:** 10816 Paare → 237 frei normalisierte Tafel/Blockart-Vertreter: 198 gleichpunktig, 11 (3,5), 28 (3,7). An ihnen wird der gesamte 19er-Ausgabelift erneut aufgerufen; nicht bloß ein alter Schlüssel wiederverwendet.

## 7. Letzter Punktpreis und gemeinsame Farbauswahl

**Nachgerechnet (`rank1-point.cpp`):** Auf den 237 Vertretern fällt der gleiche Rank-one-Punkt vollständig, ebenso die Lage (3,5). Im Typ (3,7) bleiben acht Tafel/Blockart-Vertreter; alle ein gerader Dreier am Punkt 7. Der Punktpreis ist exakt an der Grenze h₁+h₂+…+h₇=24; für die Fälle der letzten Tabelle sind die Preise für (7,1,2,3,4,5,6) gleich (4,4,4,4,4,2,2). Die U-Dimension des tatsächlich benötigten sichtbaren Schlüssels ist jeweils drei; für andere Schlüsse wurde sie nicht vorab angenommen. Im Punktfilter wird bei unzureichendem Gewicht nur die betreffende Kandidatenmaske fallengelassen, und die nächste vollständige Schlüsselbasis wird geprüft. Kein Zustandsgrößenabbruch im Lauf. Die letzten acht sind (Bitordnung L: zwei 7-Bit-Koeffizientenzeilen, P: drei Bits je der sieben Generatoren):

| Seed | L | P | x₀ | x₁ | Punkt | Art | nichtzero/zero Schlüsselgruppen gesamt | letzter leerer Punkt |
|---:|---:|---:|---:|---:|---:|---|---:|---:|
|1164|162|524492|4104|2|7|Dreier|7|2|
|1164|162|524684|4104|2|7|Dreier|7|1|
|1168|163|786573|4106|2|7|Dreier|7|2|
|1168|163|786829|4106|2|7|Dreier|7|1|
|1173|289|524513|4098|8|7|Dreier|7|1|
|1173|289|524705|4098|8|7|Dreier|7|2|
|1180|291|786601|4106|8|7|Dreier|7|1|
|1180|291|786857|4106|8|7|Dreier|7|2|

**Nachgerechnet (`rank1-color.cpp`):** Wieder werden alle aus den Kandidatenschlüsseln erzeugbaren ≤3-Räume geprüft. Für jeden verbleibenden Raum erzeugt der Test am Punkt 7 die 90 möglichen reinen Farbspannen mit allen Dreier-Verschiebungen; genau eine zulässige lokale Maske bleibt dort. An Punkt 1 gibt es 392 Farbspannen. Vier Tafeln fallen schon bei diesem Punkt; die anderen vier scheitern bei Punkt 2 (ebenfalls 392 Spannen). Beispielsweise bei Seed 1164, P=524492: Punkt 7 hat 90 Spannen und 219 Referenzabbildungen, eine Maske; Punkt 1 392 Spannen und 1773 Abbildungen, eine Maske; Punkt 2 392 Spannen und 1439 Abbildungen, keine Maske. Es bedarf daher in diesem letzten Rank-one-Y-Zweig nicht mehr der abschließenden Sieben-Punkte-Schnittkombination. Der gemeinsame Rang 22 (19 Zielkoordinaten plus 3 Schlüssel) ist bei jedem Referenztest erforderlich, ebenso die Kappe der wirklichen Graphpaarräume, nicht die unbekannte volle Y-Spanne. Keine Kappe erreicht. Alle acht fallen. Keine 69er-Faktorliste.

**Ergebnis (hergeleitet und nachgerechnet):** h=6 fällt in §2; bei h=7 sind die Sättigungsmuster nach §3 vollständig auf die sechs binären Modelle zurückgeführt, r_Y=0 unmöglich, r_Y=2 fällt in §4, r_Y=1 fällt in §§5–7. Unter sämtlichen übernommenen Eingängen aus §0 ist **(d_Ω,q_Ω,u)=(2,2,3) ausgeschlossen**. Es verbleiben in 14.8 dann die beiden Tupel (2,2,1) und (2,2,2), zu denen hier keine neue mathematische Aussage getroffen wird.

Wichtig für die Gegenlesung: Der Kern, den man zuerst prüfen sollte, sind (4) aus der Y-Beschränkung der festen Rohsyzygien und die Binärnormalform für die drei Rank-one-Richtungen (§3.1). Die Rechnerteile sind notwendige Spann- und Regionsprüfungen mit exakter Erzeugung, keine Formalsätze über jedes beliebige Verfahren ohne die DV-Eingänge. Der Übergang h=7 zur festen Auswertung V benutzt die übergebene Sättigungsliste und nicht etwa einen neuen Ausschluss von h≥8. Es ist auch nicht behauptet, dass ein mehrfacher Zusatzblock wieder eine lineare plus eine quadratische Zeile ergeben muss.

## 8. Reproduktion und Lieferumfang

Die beiden übernommenen TSV-/Maskenregister in den Eingabedateien stammen aus dem Lesestand #2024; SHA-256:

```
034aa36e72729f5424dfb7c6308750868ab77eafefb5b7f9d891dbb4063cbd5e  h6/h6-filter.tsv
91972534d7e047a5e5cd28b64674d5e251e02aebd5cb5ae3127ede78b8b6d93a  h7/f4-high.txt
```

Die vollständigen vorherigen D=4-Erzeuger befinden sich unter `erkundung/char2-allgemein/chatgpt-14-8-d-vier/` (übernommen; werden hier nicht erneut zur Erzeugung des 1784er-Registers ausgeführt). `run.sh` kopiert die Quellen in ein temporäres Verzeichnis, erzeugt alle neuen Zwischenregister aus diesen Eingängen, kompiliert C++17-Programme mit `-O3` und vergleicht **alle Standardausgaben** mit den Referenzdateien in `ref/h6` und `ref/h7`. Die Python-Importverzeichnisse werden explizit auf die aus den übergebenen Quellen erstellte temporäre Kopie gesetzt, sodass `PYTHONSAFEPATH=1` funktioniert. Keine Zufallsfilter, keine externen Solver, keine Repo-Schreibaktion. Die optionalen Diagnoseprogramme aus §3.2 werden ebenfalls verglichen; sie sind für den letzten Ausschluss unnötig. Die generierten Zwischenregister `*.in` werden nicht beigelegt, sie werden lokal erstellt. Keine behauptete unabhängige Gegenlesung, keine Lean-Formalisierung.

**Zusatzkontrolle:** Für jeden der 237 Quotientenrepräsentanten prüft `rank1-orbits.py` zusätzlich bei jeder Kollision des Orbitkeys explizit einen der sechs invertierbaren Wechsel der zwei freien Generatoren modulo der festgehaltenen fünf Werte. In beiden Y-Pencilgeneratoren werden die bei der L-Normalisierung verwendeten Verschiebungsvektoren ausdrücklich auf Zugehörigkeit zum erlaubten Auswertungsraum geprüft. Für die letzten acht Modelle läuft `rank1-color-check.cpp` den Farbschritt außerdem mit **allen 28 unabhängigen Dreierbasen** des Schlüssels (ohne die Beschleunigung auf eine Basis aus zwingend belegten Gruppen). Auch dieser Kontrolllauf liefert acht leere lokale Endbedingungen. Das ist eine zusätzliche Variantenprüfung desselben endlichen Tests, keine unabhängige Fremdgegenlesung.

**Vollständiger Referenzlauf:** `PYTHONSAFEPATH=1 sh run.sh`, Laufzeit 133,71 Sekunden, Rückgabecode 0. Ausgabe: `Referenzvergleich identisch; (2,2,3): h=6 und h=7 Rest leer.`

---

## Nachtrag des Begleitchats (01.01.2027): Korrektur in `h7/rank1-orbits.py`

Außerhalb der Stufen, ungeprüft, kein Status. Der Text oben bleibt unverändert.

- **Fund:** Antigravity (`antigravity-gegenlesung-naht-b-dreiundzwanzig.md`, DVR-5/DVR-6) hat ihn gemeldet. In `h7/rank1-orbits.py` überschrieb die Schleife `for i in sorted(bb):` (Zeile 12) die Seed-ID `i` aus Zeile 7. Dadurch schrieb das Programm für 68 der 237 Bahnenvertreter eine falsche Seed-ID nach `rank1-point-input.txt`. `rank1-point.cpp` übersprang diese Vertreter still.
- **Korrektur:** Die Laufvariable heißt jetzt `pi` (Zeilen 12 und 14). Die Rechnung ist sonst unverändert.
- **Neue Referenzen**, erzeugt mit `MAKE_REF=1`: `ref/h7/rank1-point-input.txt`, `rank1-point.out`, `rank1-color.out`, `rank1-color-check.out`. Alle übrigen Referenzen blieben bytegleich.
- **Ergebnis des korrigierten Laufs:**
  - Alle 237 Vertreter erreichen `KEY`.
  - Im Typ (3,7) (`diff23`) bleiben nach dem Punktpreis **zwölf** Tafel/Blockart-Vertreter, nicht acht wie in §7 oben. Dazu kommen die Seeds 1164, 1168, 1173 und 1180.
  - Alle zwölf fallen in `rank1-color` und in `rank1-color-check` (alle 28 Basen).
  - `same` und `diff22` sind nach dem Punktpreis leer.
  - Der Schluss von §7, „(2,2,3): h = 7 Rest leer“, bleibt.
- **Läufe:** siehe `begleitchat-lauf-dvr-korrektur.txt`.
