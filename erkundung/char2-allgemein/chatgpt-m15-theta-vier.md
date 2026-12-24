Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, θ≥1, k_H=15: die sieben Qp-Zeilen der Klasse {15.9, 15.10}

Lesestand: `main` bei `c2e2e474e256cde27b11f0c2a6778e58518b8e74` (Merge #2058). Das ist der erste Commit auf der Erstelternkette von `main`, der `erkundung/char2-allgemein/auftrag-chatgpt-m15-theta-vier.md` enthält. Sein Vorgänger `b8fa516` enthält die Datei nicht.

Die Kennzeichnungen sind **hergeleitet**, **nachgerechnet** (Programm im ZIP), **übernommen** (mit Fundstelle) und **vermutet**. Es kommen keine Statuswörter außer diesen fünf vor: vermutet, behauptet, geprüft, widerlegt, aufgegeben. Kein Satz dieses Berichts hat einen Status. R₂(15) wird nicht benutzt.

## Tafel

| Profil | (u,dΩ,q) | B/ε | c≥/h≤ | Ergebnis | Hängestelle |
|---|---|---|---|---|---|
| 15.9 | (2,1,1) | 27/0 | 1/7 | offen | Für dim K₀=1 bleiben 54 Modelle in 3 Relationentafeln, siehe H1. dim K₀=2 ist nicht bearbeitet, siehe H3. |
| 15.10 | (2,0,2) | 25/4 | 3/6 | offen | dim K₀=1 ist erzwungen. Die ganze Zeile hängt an den 54 Modellen von H1. |
| 15.10 | (2,1,1) | 26/2 | 3/6 | offen | wie (2,0,2) |
| 15.10 | (2,2,0) | 27/0 | 3/6 | offen | wie (2,0,2) |
| 15.10 | (3,1,2) | 25/2 | 0/8 | offen | Für dim K₀=1 bleiben 228 Modelle in 11 Tafeln, siehe H2. dim K₀=2,3 ist nicht bearbeitet, siehe H3. |
| 15.10 | (3,2,1) | 26/0 | 0/8 | offen | wie (3,1,2) |
| 15.10 | (4,2,2) | 25/0 | 0/9 | offen | Für dim K₀=1 bleiben 228 Modelle in 11 Tafeln, siehe H2. dim K₀=2,3,4 ist nicht bearbeitet, siehe H3. |

Keine der sieben Zeilen ist ausgeschlossen. Erreicht ist dies:

- Der reine Sechserraum (dim K₀=1) ist für k_H=15 vollständig registriert. Statt der Relationsbedingung von k_H=14 gilt dabei die Determinantenbedingung aus §1.1, Punkt 5.
- Nach dem vollen Zielspanntest bleiben 228 Modelle in 11 Relationentafeln.
- Für u=2 bleiben nach dem gemeinsamen Normalenpreis 54 Modelle in 3 Tafeln. Alle haben B*≥27.
- Jedes der 54 Modelle enthält einen beweglichen Rang-eins-Transporter. Dieser Transporter erklärt, warum der Normalenpreis dort nicht greift (§4).

Damit ist die fehlende Kopplung mit Q aus `chatgpt-m15-theta.md` §6 im Fall dim K₀=1 auf eine endliche, benannte Modellliste zurückgeführt. Es fehlen zusätzliche Merkmalszeilen in U_r: eine bei u=2 und u=3, zwei bei u=4 (H1, H2).

## 0. Eingänge

Übernommen aus `chatgpt-m15-theta.md`:
- §1.2: Q ist die eindeutige Quadrik in H⊗P₂ und hat Polarrang drei. HP₁ hat bei k_H=15 Rang 15.
- §5.1: die Y-Zählung. Sie liefert P_b+T_b=B, T_b+S_b=ε, y=58−u−D und D=dΩ+q. Daraus folgt dim B(V_H)≥B, also B*≥B als notwendige Bedingung.
- §6: die Tafel und der Restcode Qp. Für 15.10 mit D=2 und d=2 gilt dim K₀=1, h=6 und c≥3.

Übernommen aus `chatgpt-m15-theta-drei.md`:
- §3/§3.1: das Relationenregister T⊂A*⊗V und seine Vollständigkeit.
- §4: das reine Sechserraummodell. Es gilt W_G=k·p_G. Auf Ω ist k_t=χ_tN_t mit einem gemeinsamen χ_t für alle beweglichen Labels, auf Y gilt W=0. Dazu kommt der Zielspanntest mit 45 Zielrichtungen.
- §5: der gemeinsame Merkmalspreis. Die Zeilen der Stellenmatrix aus K₀ liegen in U_r mit dim U_r=u. Hier wird er nur mit den drei K₀-Zeilen benutzt, ohne den ξ-Teil.

Übernommen aus `chatgpt-14-8-u-zwei.md` §§0–3: K₁=P₁(z)K₀ im reinen Fall, also W(V)⊂K₀⊗P₂(z) und h≤5+dim K₀.

Schreibweise wie dort:
- ℓ_t(z)=z₀a₀+z₁a₁ und ρ_t(z)=z₁b₀+z₀b₁ (J₂-Tausch).
- G_g∈Hom(X,A) für die Labels g=0,…,5. Die Labels 0,…,c−1 sind konstant (p_g=0), die übrigen beweglich.
- p_g∈P₂(z) mit den Bits z₀², z₀z₁, z₁², und N_t=a₀×a₁.
- X'⊂A⊗V* ist das Bild von X. T=ann X' ist die Relationentafel, ihre Koordinaten x_{i,g} sind A-Koordinate i und Label g.
- B* ist die reine Potentialdimension nach der Fano-Formel: B*=36−Σ_p rk T(p)+rk span T(p).

## 1. Das k_H=15-Register im Sechserraum (Ansatz 1)

### 1.1 Herleitung der Filter (hergeleitet)

1. **m'=15.** k_H=15 heißt: A*⊗H(v)→X* hat generisch Rang 15. Dann trennen die Transporter aus H(v) die Punkte von X. Also ist X→A⊗V* injektiv, m'=15 und dim T=18−15=3.
2. **dim V=6.** H(v)⊂V hat Dimension ≥5. Wäre h=5, so wäre H(v)=V für generisches v, also H konstant. Das schließt Qp aus. Also ist h≥6. Mit dim K₀=1 und h≤5+dim K₀ folgt h=6.
3. **c∈{3,4}.**
   - p:V→P₂(z) hat den Kern H₀, also gilt 6−c≤3 und damit c≥3.
   - Bei c=5 gibt es nur ein bewegliches Label g. Für generisches v ist p_g(v)≠0, also H(v)=H₀ für alle generischen v. Dann ist H konstant, was für Qp ausgeschlossen ist. Bei c=6 ist H ebenfalls konstant.
4. **Injektivität V→Hom(X,A).** Kein Labelvektor λ darf A*⊗λ⊂T erfüllen, sonst wäre G_λ=0. Wegen dim T=3 bedeutet das T≠A*⊗λ.
5. **Determinantenbedingung.** Für generisches v ist H(v)={G: p_G(v)=0}, also dim H(v)=c+(6−c)−1=5. Daher gilt k_H=15 genau dann, wenn A*⊗H(v)→X* injektiv ist. Das heißt T∩(A*⊗H(v))=0, also T→A*⊗(V/H(v))≅A* bijektiv. Das ist genau
   ```
   det M(v) ≢ 0,   M(v)[i][k] = Σ_{g beweglich} T_k[i][g]·p_g(v).
   ```
   Bei k_H=14 trat hier stattdessen eine Rang-drei-Relation auf (`chatgpt-m15-theta-drei.md` §5). Deshalb sind die dortigen Registerzahlen für „m'=15" nicht mit den hiesigen vergleichbar.
6. **Normalform.** Die beweglichen Spalten Q (ein Dreierraum in F₂^{3×(6−c)}) werden nur bis auf GL(A)×GL(bewegliche Labels) gewählt. Die Polynomfamilien laufen dabei über alle geordneten Basen. Die konstanten Spalten werden modulo der beweglichen Spalten reduziert, denn G_mov+G_const ändert p nicht. Danach werden sie durch GL_c in eine Basis eines Unterraums des festen Komplements gebracht. Die Vollständigkeit folgt wie in `chatgpt-m15-theta-drei.md` §3.1 (übernommen).

### 1.2 Rechnung (nachgerechnet, `src/sext15.cpp`)

Für jede Tafel mit B*≥25, jede Familie mit det≢0 und jeden der 63 Typen A wird der erlaubte Raum der rechten Faktoren (b₀,b₁,χ) exakt berechnet (Gauß über F₂). Es gelten:
- T(b₀)=T(b₁)=0;
- W_g=χ·N·p_g auf jedem Label;
- W=0 auf den konstanten Labels.

Dann wird dim(Ziel∩Spann) berechnet. Ziel ist der Spann der 45 Zielrichtungen e_p⊗y in a₀/b₀ plus e_p⊗y in a₁/b₁ (y∈X'), Spann der Spann aller erlaubten A⊗B. Das Modell besteht genau dann, wenn der Wert 45 ist.

Anmerkung: Eine erste Fassung zählte die einzelnen Basis-Zielrichtungen im Spann. Diese Zahl hängt von der Basis von X' ab. Bei 45 stimmen beide Größen überein, die Überlebenden sind also dieselben. Die Stichprobe in Gegenprobe A hat den Unterschied aufgedeckt, weil C++ und Python verschiedene Basen wählen. Die Histogramme in `ref/*.sum` enthalten jetzt die basisunabhängige Dimension.

| | c=4 | c=3 |
|---|---:|---:|
| Q-Räume / Bahnen | 1395 / 11 | 788035 / 95 |
| Familien | 42 | 168 |
| Tafeln T | 573163 | 431506 |
| davon injektiv | 573162 | 431505 |
| davon B*≥25 | 5301 | 5914 |
| Modelle mit det≢0 | 190260 | 758256 |
| volle Zielspanne (45/45) | 6 | 222 |

Die überlebenden Tafeln bis auf Symmetrie (Bits i·6+g von T, nachgerechnet):

| c | T | B* | Modelle | u=2-Ebene |
|---|---|---:|---:|---|
| 4 | {32,1024,65536}: x₀,₅=x₁,₄=x₂,₄=0 | 28 | 6 | N₀=0 |
| 3 | {16,512,32768}: x₀,₄=x₁,₃=x₂,₃=0 | 28 | 24 | N₀=0 |
| 3 | {8,5152,32768}: x₀,₃=x₂,₃=0, x₂,₀+x₁,₄+x₀,₅=0 | 27 | 24 | N₁=0 |
| 3 | {32,1024,32768} | 27 | 6 | keine |
| 3 | sieben Tafeln (Liste in `ref/tables.txt`) | 26 | 7·24 | keine |

Bei c=4 sind die sechs Familien die geordneten Paare aus {z₀z₁, z₀(z₀+z₁), z₁(z₀+z₁)}. Sie haben also einen gemeinsamen Linearfaktor im Pinsel.

**Folge für die Zeilen (hergeleitet aus der Rechnung und B*≥B):** B*≥B schneidet nichts weg, denn alle Überlebenden haben B*≥26 und die Qp-Zeilen haben B≤27. Das Register reduziert also auf 228 Modelle, schließt aber keine Zeile aus.

## 2. Gemeinsamer Normalenpreis bei u=2 (Ansatz 2)

Übernommen aus `chatgpt-m15-theta-drei.md` §5: Die drei Zeilen (χ_tN_t)_l der Stellenmatrix liegen in U_r. Also hat der Spann aller χ_tN_t (t∈Ω) höchstens Dimension u. Bei u=2 liegen dann alle χ_tN_t in einer gemeinsamen Ebene {N: n·N=0} mit n∈F₂³∖0.

Der Test arbeitet so: Für jede der sieben Ebenen werden die Typen mit N∉Ebene auf χ=0 gezwungen. Danach wird der Zielspann neu gebildet. Wie in theta-drei wird kein Faktor einzeln gewählt und kein Solver benutzt.

**Nachgerechnet:** Von den 228 Modellen erreichen genau 54 für mindestens eine Ebene den vollen Zielspann, und zwar jeweils für genau eine Ebene: 6 (c=4, B*=28, N₀=0), 24 (c=3, B*=28, N₀=0) und 24 (c=3, B*=27, N₁=0). Alle Tafeln mit B*=26 fallen bei u=2 weg.

**Folge:** Für die vier u=2-Zeilen bleiben im Fall dim K₀=1 genau diese 54 Modelle mit B*∈{27,28}. Die Bedingung B*≥B ist bei allen erfüllt, auch bei der Randzeile 15.10 (2,2,0) mit B=27. Für u=3 und u=4 hat der Normalenpreis keine Wirkung, da χN∈F₂³ ohnehin höchstens Dimension 3 aufspannt.

## 3. Schranke aus dem Ω-Rang (Ansatz 3a)

**Hergeleitet:** Die C-Funktionale, die alle C_t mit t∈Ω annullieren, bilden einen Raum der Dimension 45−rk C_Ω=45−(16+D)=29−D. Dabei ist rk C_Ω=16+D übernommen aus der Profilzählung der Vorberichte (|Ω|=16+u+D, dim W_Ω=16+D). Für jedes dieser Funktionale liegt der Zielschnitt im Spann der tatsächlichen Y-Produkte. Die 45 Zielschnitte sind linear unabhängig. Daraus folgt:

    dim(Ziel ∩ 𝒴_univ) ≥ dim(Ziel ∩ 𝒴_akt) ≥ 29−D.

Dabei ist 𝒴_univ der Spann aller erlaubten Y-Typen, also des χ=0-Kerns mit W=0 auf allen Labels.

**Nachgerechnet** (`check/verify.py`) für alle 228 Überlebenden: dim(Ziel∩𝒴_univ) ist 38 (B*=26), 39 bzw. 40 (B*=27) und 41 (B*=28). Das liegt weit über 29−D≤27.

**Ergebnis:** Kein Schnitt. Diese Zählung bindet die Y-Seite zu schwach, denn sie kennt weder die Zahl y=58−u−D noch die Blockstruktur aus §5.1. In einer Vorfassung hatte ich dim(Ziel∩𝒴_univ)=B* angenommen. Die Rechnung zeigt, dass das nicht stimmt: Die Werte liegen um 12 bis 13 höher. Die Schranke B*≥29−D wird deshalb hier nicht verwendet.

## 4. Struktur der 54 u=2-Überlebenden (Ansatz 3b)

**Nachgerechnet** (`check/verify.py`): Ein Überlebender besteht den u=2-Test genau dann, wenn V einen Transporter G=e_j⊗φ vom Rang eins mit nichtverschwindendem beweglichen Anteil enthält. In der Tafel heißt das e_i*⊗λ∈T für beide i≠j. Die einzige passende Ebene ist dann N_j=0. Das gilt für alle 228 Überlebenden. Die 174 ohne einen solchen Transporter fallen alle bei u=2.

**Hergeleitet (warum):** Ist G=e_j⊗φ, so gilt W_G=ℓ_t×(e_j·φ(ρ_t)). Die j-te Komponente eines Kreuzprodukts mit e_j verschwindet, also ist (W_G)_j≡0. Wegen W_G=χ_tN_tp_G mit p_G≠0 folgt χ_tN_{t,j}=0 für alle t. Der Rang-eins-Transporter legt also die Ebene N_j=0 schon selbst fest. Der K₀-Teil des Merkmals hat in diesen Modellen von vornherein Rang ≤2, und der Preis von theta-drei §5 kann dort ohne weitere Merkmalszeilen nicht greifen.

Bei B*=28 passt das zum Sättigungshebel in `chatgpt-m15-theta.md` §5.2: Ein zusätzlicher Transporter hat dort modulo H einen Rang-eins-Vertreter. Das ist ein Abgleich, keine neue Aussage.

Zwei Notizen zur c=4-Tafel. Beide sind von Hand bzw. mit Wegwerfskripten gerechnet und nicht im ZIP, daher nur vermutet. Keine ergibt einen Ausschluss:
- Beim Filter k_H(v)≥14 auf ω∈F₄ hat der ggT der 2×2-Minoren nur binäre Wurzeln, und det M(ω)≠0.
- Die Rang-eins-Dekodierung der Ω-Typen erzwingt U_r=⟨κ₁,κ₂⟩ mit κ₀=0. Das ist widerspruchsfrei.

## 5. Hängestellen

**H1 (u=2, dim K₀=1; betrifft 15.9 (2,1,1) und die drei 15.10-Zeilen mit u=2).** Es fehlt eine vierte Zeile der Stellenmatrix in U_r, die auf den erlaubten Ω-Typen nicht im Spann der drei χN-Koordinaten liegt. Bei k_H=14 lieferte der Relationsvektor R_v diese Zeilen (ξ, theta-drei §5). Bei k_H=15 gibt es kein R_v, nach §1.1 Punkt 5 ist T∩(A*⊗H(v))=0.

Der natürliche Kandidat ist die Auswertung der drei Polarkoeffizienten von Q auf den Ω-Typen. Vermutet wird: Diese Auswertung ist binär definiert, liegt in U_r und ist auf den Rang-eins-Typen der 54 Modelle nicht durch N_j=0 erklärt. Dann würde der Dimensionspreis ≤2 bei allen 54 Modellen greifen. Nicht hergeleitet ist die Gleichung, die diese Auswertung mit den rechten Faktoren verbindet, also das Gegenstück zu A_tᵀg_t=ξ_t(ω,1).

Eine Teilbeobachtung habe ich nur skizziert, sie ist daher **vermutet**: Für ein Graphpaar, also den unzerlegbaren D₄-Baustein (1;1,1) aus `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md`, mit reinem τ hat jedes der beiden Produkte die Form p·u_iᵀ⊗(w_i⊗pξ) mit gemeinsamem ξ. Daraus folgt ξ⊥Q(v)(p) für alle v. Ob daraus mit Polarrang drei eine obere Schranke für die Zahl der Graphpaare folgt, die unter B liegt, ist nicht geschlossen. Für die c=4-Tafel ergibt eine punktweise Rechnung B_akt≤27, das ist **vermutet**, nicht vollständig ausgeschrieben. Das wäre höchstens bei B=28 wirksam, also bei keiner Qp-Zeile.

**H2 (u=3,4, dim K₀=1; betrifft 15.10 (3,1,2), (3,2,1) und (4,2,2)).** Hier bleiben alle 228 Modelle aus 11 Tafeln. Der K₀-Teil des Merkmals hat höchstens Rang 3≤u. Nötig wären mindestens u+1−3 weitere Merkmalszeilen aus Q, also eine bei u=3 und zwei bei u=4. Ohne R_v fehlt dieselbe Gleichung wie in H1.

**H3 (dim K₀≥2).** Für die Zeilen mit h≤7, 8 oder 9 ist der Fall dim K₀≥2 nicht registriert.
- Die Schranken dim K₀≤2 (15.9 (2,1,1)), ≤3 (D=3) und ≤4 (D=4) habe ich aus dem j(U)-Preis (theta §1.3) und h≤5+dim K₀ abgelesen. Sie sind hier nicht ausgeschrieben und daher nur **vermutet**.
- Dann ist W_G=k₁p¹_G+k₂p²_G mit zwei Normalenfeldern, auf Ω also mit zwei unabhängigen χ-Koordinaten.
- Das Register hat h=7 und dim T=6, also mehr Tafeln. Es wurde nicht gebaut.
- Für die vier 15.10-Zeilen mit D=2 entfällt H3, denn dort ist dim K₀=1 übernommen (theta §6).

**Abbruchregel.** Pro Zeile wurden drei Ansätze verfolgt:
1. Registertest mit k_H=15-Determinante: Er reduziert, schließt aber nichts aus.
2. Gemeinsamer Normalenpreis: Er reduziert bei u=2 und wirkt nicht bei u≥3.
3. Ω-Rangschranke (§3) sowie Strukturanalyse (§4): Sie schneiden nichts weg.

Ein Ausschluss gelang nicht. Ich bin nach den drei Ansätzen nicht weiter in H1 bis H3 vorgedrungen.

## 6. ZIP, Gegenproben und Verbrauch

`m15-theta-vier.zip` enthält:
- `run.sh` (POSIX, `set -eu`, Arbeitsverzeichnis per `mktemp`, Python nur mit `-I`, Rückgabecode 0 nur bei vollem Abgleich);
- `src/sext15.cpp` (Register);
- `check/verify.py` (unabhängige Nachrechnung);
- `ref/` mit den Referenzen und eine README mit den gelesenen Repo-Dateien.

`run.sh` hat diese Schritte:
1. Übersetzen.
2. und 3. c=4-Register sowie c=3-Register in drei Teilen, parallel. Abgleich gegen `ref/c4.*` und `ref/c3.*`.
4. Tafelübersicht gegen `ref/tables.txt`.
5. Start von Gegenprobe B im Hintergrund.
6. Gegenprobe A, danach der Abgleich von B.
7. Gegenprobe C.

Gegenproben:

- **A, unabhängige Nachrechnung.** Das Python-Programm teilt keinen Code mit dem C++-Programm. Es parametrisiert b₀ und b₁ auf einer Basis von X' statt über Gleichungen und prüft det≢0 durch Auswertung in GF(256) statt durch Polynomentwicklung. Es rechnet für jeden Überlebenden B*, det, den 45er-Zielspann, die Ebenenmenge, den Rang-eins-Befund aus §4 und dim(Ziel∩𝒴_univ) aus §3 nach. Dazu kommt eine Stichprobe abgelehnter Modelle (jedes 9000. bei c=4, jedes 40000. je Teil bei c=3). Bei ihnen muss dim(Ziel∩Spann) in beiden Programmen gleich und kleiner als 45 sein.
- **B, Mutationen auf c=4.** Jede der drei Abwandlungen muss die Zählung ändern und gegen ihre eigene Referenz stimmen.
  - Modus 1, χ unabhängig je beweglichem Label: 252 volle Zielspannen statt 6.
  - Modus 2, ohne Determinantenbedingung: 222642 statt 190260 getestete Modelle, dieselben 6 Überlebenden. Die det≡0-Modelle fallen also schon am Zielspann.
  - Modus 3, ohne J₂-Tausch in ρ: 0 volle Zielspannen.

  Die Lockerungen 1 und 2 müssen alle Überlebenden von Modus 0 behalten.
- **C, Bahnüberdeckung.** Die Zahl der Q-Räume muss den Gaußschen Binomialkoeffizienten [6 über 3]₂=1395 und [9 über 3]₂=788035 gleichen, die Zahl der Familien 42 und 168.

Laufzeit von `run.sh` auf 4 Kernen: 11 min 44 s Wandzeit, 26 min 29 s CPU. Der Lauf ging unter dash, aus `/` gestartet und mit `PYTHONSAFEPATH=1`, und endete mit Rückgabecode 0. Das Protokoll liegt als `lauf.txt` im ZIP. Fremdmodell-Anfragen: 0. Subagenten: 0. Am Repo wurde nichts geändert.
