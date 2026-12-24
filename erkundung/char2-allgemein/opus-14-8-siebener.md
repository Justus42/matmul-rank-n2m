Außerhalb der Stufen, ungeprüft, kein Status.

# opus-14-8-siebener · Siebenerraum h=7 für (2,2,1) und (2,2,2)

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| (2,2,1) offen, (2,2,2) offen | hergeleitet und nachgerechnet | Profil 14.8, h=7. Für h=6 kein neues Ergebnis (§9). |
| D₃-Klasse (1312 Masken, drei unabhängige Rang-eins-Richtungen): ausgeschlossen für beide Tupel | übernommen (binäre D₃-Formen), hergeleitet und nachgerechnet (Ausschluss) | dim V_sat=7, h=7, u=1 und u=2. Bestätigt Codex' projizierten Ausschluss mit vollen binären Modellen. Fällt schon am universellen Zielspann. |
| D₂-Klasse, gleicher Außenpunkt (8 Masken): offen | nachgerechnet | Nach vollem gemeinsamem Lift mit 19 Zielrichtungen, Normalenrest, ξ, Ein-Normalen-Filter und Punktpreis bleiben 864 Tafeln bei u=2 und 1872 bei u=1. Hängestelle §8.1. |
| D₂-Klasse, verschiedene Außenpunkte (136 Masken): offen | nachgerechnet | Modell (3,5): 152 Tafeln bei u=2, 132 bei u=1. Modell (3,7): 152 bei u=2, 208 bei u=1. Hängestelle §8.1. |
| c=4 fällt im Siebenerraum der beiden D₂-Klassen auch bei u=2 | nachgerechnet | Alle 84 Tafeln mit c=4 scheitern am Punktpreis. Bei u=1 war c=4 schon nach Codex ausgeschlossen. |
| dim V_sat=8 (gemeinsame Rechtsform φ, 328 Masken): offen | hergeleitet und nachgerechnet | Im projizierten Schnitt bleiben auch mit Dots Zweipunktbedingungen und χ alle 24 Blocksätze von Codex bei u=2 stehen. Hängestelle: binäre Normalformen der 328 Masken fehlen (§8.2). |
| Dots Schranken verkleinern Codex' drei offene projizierte Klassen zahlenmäßig nicht. Sie zerlegen sie in Zweige. | hergeleitet | §1 |
| In den Koordinaten von ρ_t lauten (F2) und χ mit vertauschten Indizes gegenüber Dots Text. Wörtlich in ρ-Koordinaten angewandt, liefern sie einen falschen Ausschluss. | hergeleitet und nachgerechnet | §7.3. Dots Text ist in der Konvention ρ_t(z)=B_tᵀJ₂z richtig. |
| Die Bedingung ℓ_t·T_i=0 im Ω-Kern folgt aus den W-Gleichungen | nachgerechnet | Gegenprobe ohne Wirkung, §10 |

**Übernommen.** Lesestand ist commit [570eee72ccbf92c9507028f2201a626a2b64bda3](https://github.com/Justus42/matmul-rank-n2m/commit/570eee72ccbf92c9507028f2201a626a2b64bda3) («Begleitchat: Flaggenpilot ablegen, Opus-Aufträge …»), der erste Commit auf main mit der Auftragsdatei. Beim Start der Sitzung war HEAD von main b6a7b44 (Merge #2036). Keine Fremdmodelle. Geändert werden nur dieser Bericht und der Ordner `opus-14-8-siebener/`.

**Übernommen.** Tupel (d_Ω,q_Ω,u): (2,2,1) ist u=1, (2,2,2) ist u=2. Profil 14.8: m=14, r=69, n=dim H=5, D=4.

## 0. Eingänge

**Übernommen** (ungeprüft, wie in den Quellen):
- Codex, `codex-14-8-schluss.md` §§1–6:
  - Zweikanalform W_G=L₁(G;z)T₁+L₂(G;z)T₂ mit H(v)=ker(L₁(v),L₂(v)) bei h=7;
  - der Ausschluss von c=4 bei u=1;
  - das gemeinsame Ausgabekriterium (Schlüssel z_t, dim⟨z_t⟩≤u, dim⟨(s_t,z_t)⟩=r_τ+dim⟨z_t⟩);
  - der Punktpreis (Σh_p=27−u, h_p≤dim W_p*+b_p+freie Blöcke);
  - der projizierte Test mit seinen Programmen.
- Dot, `chatgpt-a2-webs-f2.md` §§3–5: dim K₁≤2 (K2-Web); die beiden Normalformen bei c=3 und c=4; j(ℒ)=2 bei u=1; im Zweig u=2, j(ℒ)=3 nur Sättigung acht, der Zweipunktsatz, (BF), (F2), die 55 lokalen Typen und χ.
- `chatgpt-14-8-d-vier.md` (DV):
  - §§1–3: K₀=0, die Sättigungsliste 1456+328, V_H⊂V_sat;
  - §3.1: das Verbot von U-Richtungen auf nur einem Normalenpunkt;
  - §3.3: dim V_H∩(A⊗φ)≥2 bei h=7 in Sättigung acht, und A⊗φ⊄V_H;
  - §6.3: die binäre Normalform (7) der 144 D₂-Masken mit den Residualtafeln α,β.
- `chatgpt-14-8-d-vier-rest.md` (DVR) §3.1: die drei binären D₃-Quotientenformen. Ihre Modelle wurden dort für u=3 verwendet. Dazu `h7/pencil-gen.py` als Vorlage der Koordinaten.
- `chatgpt-14-8-bueschel.md`: k_H=14 und die Zeilenrelation R vom Rang drei, generisch und bei ω. Die 3c Zeilen von H₀ sind unabhängig.
- `chatgpt-bueschel-14-7.md` §2: der rohe Frobenius-Relationslift für ξ, mit Koeffizienten in U_r und ξ≠0.
- `chatgpt-14-8-u-zwei.md` §3: die Normalendecodierung.
- Y-Bilanz: P+C₃=23 und C₃+S₁=4−u. Die Y-Pfaddimension ist 27−u, die Ω-Ausgabedimension 19.

**Hergeleitet (Einschränkung des Geltungsbereichs).** DV §6.3 steht unter der Überschrift u=4. Die Normalform (7) folgt dort aus der Sättigungsgeometrie und dem Register `canonical.py`. DVR übernimmt sie für u=3 unverändert, ich übernehme sie für u=1,2 ebenso. Ob jeder Schritt von DV §6.2–6.3 ohne u=4 gilt, prüfe ich nicht. Die Ergebnisse zu den D₂-Klassen gelten unter dieser Übernahme.

## 1. Abgleich: Dots Schranken gegen Codex' drei offene projizierte Klassen

**Hergeleitet.** Codex' offene projizierte Klassen sind die gemeinsame Rechtsform aus dim V_sat=8, zwei Rechtsformen am selben Punkt und zwei Rechtsformen an verschiedenen Punkten. Die Dreierklasse fiel bei Codex. Dots drei Schranken wirken so:

1. **dim K₁≤2.** Codex leitet d_Y=dim D=2 aus der Minimalität von V her, unabhängig von K₁. Mit K₀=0 ist die Hebung D→K₁ injektiv, also dim K₁≥2. Dots Schranke ergibt dim K₁=2, also K₁=D. Die Zweikanalform ist dann W(V)⊂P₁⊗K₁ mit genau zwei rohen Richtungen. Das ist dieselbe Tafel. Die Klassen werden nicht kleiner, aber K₁ ist jetzt vollständig von Y bestimmt. Davon macht der Lift Gebrauch (§4).
2. **j(ℒ)=2 bei u=1.** Die Klassen sind über die Rang-eins-Geometrie von V_sat definiert, nicht über j. j=2 ist keine Bedingung an die Tafel L. Sie entfernt keine projizierte Klasse.
3. **Sättigung acht im Zweig j=3.** Dot zeigt: bei u=2 und j(ℒ)=3 ist dim V_sat=8. Also tritt j=3 in den beiden D₂-Klassen nicht auf, und dort gilt bei beiden Tupeln j=2. Bei Sättigung acht sind j=2 und j=3 möglich. Die Klasse mit gemeinsamer Rechtsform zerfällt so in einen Zweig j=3 (nur u=2), der dem Zweipunktmodell unterliegt, und einen Zweig j=2 ohne neue Bedingung.

**Hergeleitet.** Beide Berichte haben dieselben Normalformen: bei c=3 zwei lineare Bewegungsrichtungen, bei c=4 eine quadratische. Codex' Ausschluss von c=4 bei u=1 kommt aus dem linearen Relationslift M_j. Dots j(ℒ)=2 bei u=1 berührt ihn nicht.

**Hergeleitet.** In Codex' projiziertem Modell mit gemeinsamer Rechtsform sind die Operatoren e₁φ, e₂φ. Ihr Spann ist bei Dot E⊗φ=V_H∩(A⊗φ). Für die drei überlebenden Büschel (1,8), (1,10), (4,10) gibt es in E jeweils einen Punkt p mit L(pφ)=z₀·(eine T-Richtung) und einen Punkt q mit L(qφ)=z₁·(eine T-Richtung). Das ist Dots (BF): W_{pφ}=z₀T_p, W_{qφ}=z₁T_q. Für (1,4), (1,6), (4,9), (5,11) gibt es kein solches Paar. Bei diesen Büscheln besteht schon bei Codex kein Blocksatz. Die Zuordnung rechnet `twopoint.py` (Funktion `two_points`).

## 2. Die Y-Gleichung an einem Zusatzblock

**Hergeleitet.** Auf Y ist ℓ_t(z)=p κ_t(z), und T_{i,t} ist durch κ_t teilbar (übernommen). An einem nichtreinen Zusatzblock am Punkt p mit rechter Form ρ(z) gilt nach Division durch κ_t:
$$
p\times G\rho(z)=\delta_b\big(L(G;z)\big),\qquad \delta_b(e_i)=T_{i,t}/\kappa_t\in p^\perp .
$$
δ_b ist linear F₂²→p^⊥. Wegen K₀=0 ist die Y-Beschränkung K₁→Y injektiv. Die δ_b aller Zusatzblöcke sind deshalb gemeinsam injektiv. Auf Graphpaaren ist δ=0. Es gibt also zwei Familien:
- **A1:** ein Block hat bijektives δ. Dann ist L(G;z)=δ⁻¹(p×Gρ(z)), und die Tafel ist durch (p,ρ) bis auf Zeilen-GL₂ bestimmt.
- **A2:** kein δ ist bijektiv. Dann gibt es zwei Blöcke b,c mit Rang-eins-δ und verschiedenen Kernen. In einer Zeilenbasis sieht δ_b nur L₁ und δ_c nur L₂: p_b×Gρ_b(z)=L₁(G;z)d_b und p_c×Gρ_c(z)=L₂(G;z)d_c.

**Hergeleitet.** In A2 gilt: Für die Rang-eins-Spalten G_i=a_iφ_i ist der 2×2-Minor bei ω von null verschieden (Codex §5). Es gibt also i≠j mit L₁(G_i)≠0 und L₂(G_j)≠0. Dann ist d_b=p_b×a_i und d_c=p_c×a_j, insbesondere p_b≠a_i und p_c≠a_j. Mit dem inneren GL₂ wird L₁(G_i)=z₀. Der Stabilisator von z₀ bringt L₂(G_j) nach {z₀,z₁}. Für ein x mit p×Gx∈{0,d} für alle G ist das gleichbedeutend mit d·Gx=0 für alle G, weil d⊥p.

**Hergeleitet.** Für die Realisierbarkeit genügen deshalb ein Block (A1) oder zwei Blöcke (A2), die die Tafel tragen. Die weiteren der 4−u Blöcke gehen erst im Lift ein (§4).

## 3. Binäre Modelle und Y-Tafeln (`models.py`, `gen.cpp`)

**Übernommen.** Modelle:
- D₂ (DV (7) mit α=β=0): `same-7-7` (a=b=7), `diff-3-5`, `diff-3-7`.
- D₃ (DVR §3.1): `D3-3`, `D3-2-3`, `D3-2-7`.

Die vier D₂-Residualtafeln mit α oder β≠0 haben weniger als 23 reine Richtungen (DV, DVR). Alle sechs Modelle haben B*=23. Das rechnet `gen.cpp` nach (Spalte Bstar).

**Hergeleitet.** Der Generator erzeugt alle Tafeln M=(L₁,L₂) aus A1 und A2. Er normiert sie bis auf Zeilen-GL₂, inneres GL₂ und die erlaubten Basisverschiebungen F_i→F_i+ΣG_j des Modells: Minimum über die 36 Transformationen der verschiebungsreduzierten Tafel. Danach filtert er in dieser Reihenfolge:
1. Rang-eins-Minoren bei ω von null verschieden (in A1 und A2 schon bei der Erzeugung);
2. c≤4 und 3c unabhängige H₀-Zeilen;
3. h=7: der Spann der Cramer-Syzygien hat Dimension sieben;
4. bei ω: Zeilenrang 14 und Relationsrang drei.

**Nachgerechnet** (`ref/gen.txt`):

| Modell | Klassen | c≤4, H₀ | h=7 | Rang bei ω | davon c=3 / c=4 |
|---|---:|---:|---:|---:|---:|
| same-7-7 | 188656 | 126672 | 121020 | 86892 | 85092 / 1800 |
| diff-3-5 | 47488 | 31520 | 30232 | 17400 | 17016 / 384 |
| diff-3-7 | 47456 | 28960 | 27536 | 12376 | 12168 / 208 |
| D3-3 | 4608 | 4536 | 4284 | 4284 | 4172 / 112 |
| D3-2-3 | 3200 | 2992 | 2782 | 1638 | 1606 / 32 |
| D3-2-7 | 5504 | 5264 | 4946 | 3768 | 3648 / 120 |

**Nachgerechnet.** `check.cpp` prüft für die ersten 300 Tafeln jedes Modells 396004 zufällige Elemente der Ω-Kerne und der Blockkerne gegen die direkt ausmultiplizierten Polynomidentitäten (`ref/check.txt`).

## 4. Gemeinsamer Lift (`lift.cpp`)

**Hergeleitet.** Für jede Tafel rechnet `lift.cpp` in drei Stufen.

**(a) Universeller Zielspann.** Die reine Hülle (a∈{p,p≪3}, x∈W_p*, in beiden Slots), alle verträglichen Blockprodukte aller Punkte und alle Ω-Kandidaten werden aufgespannt. Ω-Kandidaten sind die Kerne von W_G+L·T=0 und ℓ·T_i=0 in (B, T₁, T₂). Die 42 Ziele müssen in diesem Spann liegen. Das ist eine notwendige Bedingung jeder Zerlegung.

**(b) Gemeinsamer Ausgabelift** mit tatsächlichen Blöcken. Gewählt werden injektive Blocksätze aus höchstens 4−u Zusatzblöcken, jeweils Einzelblock in drei Arten oder Dreier. Der Rest wird mit reinen Blöcken aufgefüllt. u=1 wird nur bei c=3 gerechnet.
- Y′ ist die reine Hülle plus die gewählten Blockprodukte.
- E_Y ist der Spann der Y-Werte der T.
- Der Schlüssel einer Ω-Zeile besteht aus vier Teilen:
  1. dem Produktrest modulo Y′ und Ziel;
  2. T modulo E_Y;
  3. dem Normalenrest n_t−nmap(s_t), wenn r_τ=19;
  4. den binären Komponenten von ξ(v*) mit v*=(1,a), a⁷+a+1=0.
- Bedingungen:
  - dim Schlüssel ≤u;
  - Rang[S Z]−Rang Z ≥ r_τ;
  - ξ≠0 ist im Schlüsselraum sichtbar;
  - keine Schlüsselrichtung ist nur an einem Normalenpunkt getragen (DV §3.1).

**Hergeleitet.** Das Weglassen von Schlüsselkomponenten und das Vergrößern von Y′ oder E_Y sind Relaxationen. Ein Ausschluss bleibt dann gültig. Der Normalenrest benutzt die Decodierung Σ_t N_t η_t(G) C_t[(j,x)]=e_j×Ge_x auf H(v). nmap wird aus den 42 Ausgaben bei v* gebaut. Bei r_τ=19 ist die Zuordnung konsistent, sonst lehnt das Programm ab («normal-inconsistent»). ξ(v*) kommt aus dem rohen Frobenius-Relationslift: g_t=Σ_ν η_t(G_ν)r_ν, ξ_t=A_{t,1}·g_t, und `etaxi` prüft A_{t,0}·g_t=z*ξ_t. Die binären Komponenten von ξ(v*)∈GF(128) sind F₂-Kombinationen der Koeffizientenvektoren von ξ, liegen also in U_r. Den generischen Syzygientest von Codex §3 wende ich nicht an. Das ist eine Relaxation; im Sechserraum entfernte er bei Codex nichts.

**(c) Punktpreis.** Codex §4 und DVR (3), mit u statt drei:
- Pfadabbildung π(P)=(a₀⊗x₀, a₁⊗x₁, (a₀+a₁)⊗(x₀+x₁)).
- An jedem Punkt p wird nach den vollen reinen Pfaden der anderen Punkte (alle drei Farben) und den Pfaden der gewählten Blöcke an anderen Punkten quotientiert.
- Gesucht wird die kleinste Dimension eines von Kandidaten erzeugten lokalen Raums, dessen Zeilen zusammen mit dem Schlüssel noch den vollen Rang r_τ+k tragen.
- Bedingungen: Preis ≤ dim W_p*+b_p+Auffüllung+u, Σ max(0, Preis−u) ≤ 27−u, und der Überschuss über dim W_p*+b_p passt in die Auffüllung.

**Nachgerechnet.** Suchgrenzen: mehr als 200 lokale Gruppen oder mehr als 5000 Zustände einer Ebene. Dann zählt nur die erreichte Untergrenze, das Ergebnis wird als bestanden gewertet. Wie oft das geschieht, steht in `ref/summary.txt` (Spalte capped). Im Endlauf wird keine Grenze erreicht, der Punktpreis ist also für alle Kandidatenräume exakt gerechnet. Mit Codex' Grenzen 40/200 blieben in diff-3-5 bei u=2 noch 240 statt 152 Tafeln, in same-7-7 1152 statt 864, in diff-3-7 bei u=1 272 statt 208. Erst die größeren Grenzen trennen.

## 5. Ergebnisse je Klasse

**Nachgerechnet** (`ref/summary.txt`, `ref/lift-*.txt`). Die Zahlen nennen Tafeln, bei denen wenigstens ein Blocksatz die jeweilige Stufe erreicht.

| Modell | Tafeln | universeller Spann | u=2: Ausgaberang / Punktpreis | u=1: Ausgaberang / Punktpreis |
|---|---:|---:|---:|---:|
| same-7-7 | 86892 | 5328 | 4620 / 864 | 1872 / 1872 |
| diff-3-5 | 17400 | 728 | 532 / 152 | 164 / 132 |
| diff-3-7 | 12376 | 840 | 608 / 152 | 336 / 208 |
| D3-3 | 4284 | 0 | – | – |
| D3-2-3 | 1638 | 0 | – | – |
| D3-2-7 | 3768 | 0 | – | – |

**Hergeleitet und nachgerechnet.** Die D₃-Klasse fällt für beide Tupel: keine einzige Tafel der drei D₃-Modelle hat die 42 Ziele im universellen Spann. Der Spann enthält alle denkbaren Blöcke, die Blockzahl spielt also keine Rolle. Das bestätigt Codex' Ausschluss der 1312 Masken unabhängig von dessen Projektion.

**Nachgerechnet.**
- Normalenkonsistenz und ξ-Sichtbarkeit entfernen in den D₂-Modellen keinen Blocksatz.
- Der Ein-Normalen-Filter entfernt bei u=1 wenige.
- Die Hauptarbeit leisten der Ausgaberang und danach der Punktpreis.
- Die c=4-Tafeln (84 über alle D₂-Modelle) erreichen bei u=2 alle den Ausgaberang, scheitern aber alle am Punktpreis.
- Bei same-7-7 und u=1 entfernt der Punktpreis keine Tafel (1872 vor und nach).

## 6. Die Klasse dim V_sat=8

**Übernommen (DV §3.3, Dot §5.3).** Es gilt V_H∩(A⊗φ)=E⊗φ mit dim E=2. ≥2 folgt aus h=7, ≠3 aus A⊗φ⊄V_H. Es kommen mindestens zwei verschiedene nichtnullige Formen φρ auf Y vor. Im Zweig j=3 liegen die zwei nichtreinen Blöcke an p und q mit den Formen z₁ bzw. z₀.

**Hergeleitet.** Ein voller gemeinsamer Lift wie in §4 braucht ein binäres Modell von V_H, also eine binäre Normalform der 328 Masken analog DV (7). Die gibt es am Lesestand nicht. Die Masken sind F₄-Punktmuster bei einer nichtbinären Farbe (DV §2), keine binären Tafeln. Ich habe keine solche Normalform hergeleitet. Möglich ist nur der projizierte Test im Schnitt E⊗φ (§7).

## 7. Zweig u=2, j(ℒ)=3: Zweipunktmodell im projizierten Schnitt (`twopoint.py`)

### 7.1 Kontrolle gegen Codex

**Nachgerechnet.** `twopoint.py -codex` baut Codex' projiziertes Modell mit gemeinsamer Rechtsform nach (Büschel, reine Hülle, Blockoptionen, Ω-Zeilen, Ziele). Es testet wie `projected.cpp` alle Blocksätze mit einem oder zwei Blöcken. Ergebnis: 424 Blocksätze, 24 bestehen. Das ist genau Codex' Zeile «shared-right 2 total» (`ref/twopoint-codex.txt`).

Die Kontrolle hat einen Fehler meiner ersten Portierung aufgedeckt. In der GF(128)-Elimination las die Schleife nach dem Umschreiben der Zeile weiter die alte Zeile. Damit bestanden 33 statt 24. Codex' Python-Hilfsfunktion `generic_full_rank` in `binary.py` hat dieselbe Schleifenform. Die projizierte Referenz kommt aus der C++-Fassung in `projected.cpp`, die richtig eliminiert.

**Nachgerechnet** (einmaliger Vergleich, nicht in `run.sh`): 20000 zufällige Eingaben mit ein bis sechs markierten Linkswerten, Schlüsseldimension eins oder zwei. Die Python-Fassung und eine berichtigte Fassung mit der Logik der C++-Fassung antworten so:

| | berichtigt wahr | berichtigt falsch |
|---|---:|---:|
| Python-Fassung wahr | 6220 | 357 |
| Python-Fassung falsch | 959 | 12464 |

**Hergeleitet.** Codex' `linear.py` benutzt die Python-Fassung im generischen Syzygientest des Sechserraums. Nach Codex' Bericht entfernt dieser Test dort keinen Schlüsselraum. Kein Ausschluss bei Codex hängt also an ihm. Eine berichtigte Fassung könnte dort höchstens mehr entfernen.

### 7.2 Zweipunktbedingungen

**Hergeleitet.** Für jedes Büschel mit Zweipunktnormalform (§1) gelten folgende Bedingungen:
- **Blöcke:** genau ein Zusatzblock an p und einer an q.
- **Ω-Zeilen (F2) in ρ-Koordinaten:** mit ρ_t(z)=B₀z₀+B₁z₁ und ℓ_t(z)=A₀z₀+A₁z₁ (Codex' Wortkonvention) tötet W_{pφ}=z₀T_p den z₁²-Term (A₁×p)φ(B₁). W_{qφ}=z₁T_q tötet den z₀²-Term (A₀×q)φ(B₀). Also gilt φ(B₀)≠0 ⇒ A₀∈⟨q⟩ und φ(B₁)≠0 ⇒ A₁∈⟨p⟩. Über die 42 Rang-zwei-Linksmatrizen ergibt das 42+6+6+1=55 Typen.
- **χ:** L_*(z)(N·ℓ_t(z)) mit L_*=φρ_t ist (φB₀z₀+φB₁z₁)(N·A₀z₀+N·A₁z₁). Die Quadrate verschwinden nach (F2), und es bleibt z₀z₁χ_t mit χ_t=φ(B₀)(N·A₁)+φ(B₁)(N·A₀), N=p×q.
- χ ist eine lineare Funktion des U-Schlüssels und kommt als weitere Schlüsselkoordinate hinzu. Der Schlüsselraum muss χ≠0 sehen.

**Nachgerechnet** (`ref/twopoint.txt`):
- (F2) entfernt keine einzige Zeile aus Codex' Katalog. Das ist folgerichtig: der Katalog verlangt schon W_G=L₁T₁+L₂T₂ mit der Büscheltafel, also (BF).
- Von den 13 Ω-Zeilen haben 8 χ=1, je vier mit (φB₀,φB₁)=(1,0) und (0,1). Der Typ (1,1) hat χ=0. Das stimmt mit Dots «genau acht der 55 Typen aktiv» überein.
- Ergebnis: 48 Blocksätze an p und q, 24 bestehen, also alle Blocksätze, die bei Codex bestehen. Die bestehenden Sätze haben an p die Form z₁ und an q die Form z₀, wie Dot vorhersagt.

**Hergeleitet.** Im projizierten Schnitt schließt das Zweipunktmodell also nichts aus. Der Zweig u=2, j=3 bleibt offen. Die Hängestelle ist dieselbe wie in §6.

### 7.3 Konvention

**Hergeleitet.** Dot schreibt (F2) als φ(B_{t,0})≠0 ⇒ A_{t,1}∈⟨p⟩ und χ_t=φ(B_{t,0})(N·A_{t,0})+φ(B_{t,1})(N·A_{t,1}). Das ist richtig, wenn B_{t,i} der Koeffizient von z_{1−i} in ρ_t ist, wie in Codex' Konvention ρ_t(z)=B_tᵀJ₂z. In Koordinaten von ρ_t vertauschen sich die Indizes von B.

**Nachgerechnet.** Wendet man Dots Formeln wörtlich auf die ρ-Koeffizienten von Codex' Programmwörtern an, dann gilt:
- (F2) entfernt 10 der 13 Zeilen;
- die vertauschte χ-Formel lässt keinen Blocksatz bestehen;
- jede der beiden Vertauschungen allein ergibt 0 statt 24 bestehende Blocksätze, also einen falschen Ausschluss.

Die Gegenproben `twopoint f2` und `twopoint chi` (§10) sind genau diese Vertauschungen.

## 8. Hängestellen

### 8.1 D₂-Klassen (gleicher Punkt, verschiedene Punkte), beide Tupel

**Hergeleitet.** Drei Ansätze mit Fortschritt, ohne Ausschluss:
1. universeller Spann;
2. gemeinsamer Lift mit wirklichen Blöcken, Normalenrest, ξ und Ein-Normalen-Filter;
3. Punktpreis, zuletzt mit größeren Suchgrenzen.

Nach der Abbruchregel höre ich hier auf. Die genaue Hängestelle:
- Der Punktpreis erlaubt an jedem Punkt eine eigene Kandidatenmenge.
- Eine wirkliche Zerlegung braucht dieselbe Ω-Auswahl an allen sieben Punkten, zusammen mit dem Ausgaberang und dem Schlüsselraum.
- Gezählt werden muss außerdem die Gesamtzahl der Ω-Produkte, r−|Y|.

Diese gemeinsame Auswahl rechnet kein Programm hier. Die überlebenden Konfigurationen stehen als PASS-Zeilen in `ref/lift-*.txt`, höchstens drei je Tafel und u.

### 8.2 dim V_sat=8, beide Tupel

**Hergeleitet.** Zwei Ansätze, beide ohne Ausschluss: der Strukturabgleich (§1, §6) und der projizierte Zweipunkttest (§7). Einen dritten Ansatz, die binäre Normalform selbst herzuleiten, habe ich nicht begonnen.
- Die Hängestelle ist die fehlende binäre Normalform der 328 Masken.
- Im projizierten Schnitt bleiben bei u=2 alle 24 Blocksätze, mit und ohne Zweipunktbedingungen. Bei u=1 bleiben Codex' 81; j=3 ist dort nach Dot unmöglich, und für j=2 habe ich keine neue Bedingung.
- Für den vollen Lift nach dem Muster von §4 fehlt das Modell der übrigen fünf Generatoren und der rechten Formen.

## 9. Sechserraum h=6

**Hergeleitet.** Der Lift hier setzt die Zweizeilentafel von h=7 voraus. Für h=6 fällt aus diesen Rechnungen nichts unmittelbar ab. Die Y-Gleichung aus §2 braucht nur K₀=0 und die Teilbarkeit auf Y. Sie gilt also auch dort, mit dim K₁ statt zwei Kanälen. Eine Rechnung dazu habe ich nicht gemacht.

## 10. Gegenproben

**Nachgerechnet** (`ref/gegenproben.txt`). Jede zentrale Filterstufe wird einmal bewusst verfälscht durchlaufen, nach dem Muster von `chatgpt-f2-jordan-pilot.md` §3.3. Das Ergebnis wird mit der unverfälschten Ausgabe verglichen. Spalten: DIFF heißt, der Vergleich erkennt die Verfälschung. ABORT heißt, der Lauf bricht an einer eingebauten Prüfung ab. SAME heißt, keine Wirkung.

- **`gen.cpp`**, Modelle D3-3 und diff-3-7, Ausgabe samt Tafeldatei:
  - `minor`: Rang-eins-Minor nicht geprüft;
  - `h0`: H₀-Zeilen nicht geprüft;
  - `h7`: h=7 nicht geprüft;
  - `f4`: Rang bei ω nicht geprüft.
- **`lift.cpp`**, Stichprobe aus den ersten 200 Tafeln von diff-3-5 und den ersten 30 von D3-3:
  - `universal`: Zielspanntest abgeschaltet;
  - `omega`: eine W-Gleichung im Ω-Kern gestrichen;
  - `lT`: ℓ·T₂=0 gestrichen;
  - `normal`: ein Bit der Normalendecodierung gekippt;
  - `xi`: ξ-Sichtbarkeit abgeschaltet;
  - `single`: Ein-Normalen-Filter abgeschaltet;
  - `rank`: Zielrang um eins gesenkt, auch im Punktpreis;
  - `price`: Punktpreis abgeschaltet.
- **`twopoint.py`**:
  - `f2`, `chi`: vertauschte Konvention (§7.3);
  - `blocks`: alle Blockpaare statt p,q;
  - `onenormal`: Filter auch auf Trägern mit zwei Normalen;
  - `rank`: Zielrang um eins gesenkt.

| Gegenprobe | Ergebnis |
|---|---|
| `gen minor D3-3` | DIFF |
| `gen minor diff-3-7` | DIFF |
| `gen h0 D3-3` | DIFF |
| `gen h0 diff-3-7` | DIFF |
| `gen h7 D3-3` | DIFF |
| `gen h7 diff-3-7` | DIFF |
| `gen f4 D3-3` | SAME |
| `gen f4 diff-3-7` | DIFF |
| `lift universal diff-3-5` | DIFF |
| `lift universal D3-3` | DIFF |
| `lift omega diff-3-5` | ABORT |
| `lift omega D3-3` | ABORT |
| `lift lT diff-3-5` | SAME |
| `lift lT D3-3` | SAME |
| `lift normal diff-3-5` | DIFF |
| `lift normal D3-3` | SAME |
| `lift xi diff-3-5` | DIFF |
| `lift xi D3-3` | SAME |
| `lift single diff-3-5` | DIFF |
| `lift single D3-3` | SAME |
| `lift rank diff-3-5` | DIFF |
| `lift rank D3-3` | SAME |
| `lift price diff-3-5` | DIFF |
| `lift price D3-3` | SAME |
| `twopoint f2` | DIFF |
| `twopoint chi` | DIFF |
| `twopoint blocks` | DIFF |
| `twopoint onenormal` | SAME |
| `twopoint rank` | DIFF |

**Nachgerechnet.** Jede Stufe wird wenigstens einmal erkannt, mit drei Ausnahmen ohne Wirkung:
- `lT`: ℓ·T₂=0 folgt aus den W-Gleichungen, weil L Rang zwei hat. Die Bedingung ist redundant, ihr Streichen ändert keinen Kern.
- `f4` bei D3-3: dort entfernt die Stufe ohnehin nichts (4284 vor und nach). Bei diff-3-7 wird sie erkannt.
- `twopoint onenormal`: im projizierten Schnitt greift der Filter nicht. In `lift.cpp` wird er erkannt (`single`).

Die Gegenproben bei D3-3 im Lift ändern nur dort etwas, wo D3-3 über den universellen Spann hinauskäme (`universal`). Die übrigen Stufen werden an diff-3-5 erkannt.

## 11. Reproduktion

`sh opus-14-8-siebener/run.sh` übersetzt `gen.cpp`, `lift.cpp` und `check.cpp` und erzeugt alle Ausgaben neu. Die Gegenproben laufen im selben Lauf, ihre Tabelle ist eine der verglichenen Ausgaben. Am Ende vergleicht es mit `diff -u` jede Datei gegen `ref/`, die Tafeldateien über `cksum` (POSIX). Rückgabe 0 nur bei identischem Vergleich. Der Lauf funktioniert auch mit gesetztem PYTHONSAFEPATH: die Python-Programme importieren nichts Lokales und werden mit `-B` gestartet. Die Lifts laufen je Modell in vier verschachtelten Teilen parallel (`-part=r/4`), jeder Teil deutlich unter 30 Minuten.

**Nachgerechnet.** Laufzeit auf vier Kernen: 1317 s (rund 22 Minuten) für den ganzen Lauf mit Vergleich, einschließlich Gegenproben, mit gesetztem PYTHONSAFEPATH, Rückgabe 0. Der Schreiblauf für `ref/` brauchte 1520 s. Der längste Einzelteil ist ein Viertel von same-7-7 mit rund 15 Minuten. Auf langsameren Rechnern kann der ganze Lauf an die Grenze von 30 Minuten kommen.
