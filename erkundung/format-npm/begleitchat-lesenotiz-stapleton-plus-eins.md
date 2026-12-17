Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Stapleton + 1 für ⟨n,p,m⟩

Gelesen: `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` (ChatGPT-Moonshot, von Justus gestartet, Lesestand `752652eb…`), vollständig.

**übernommen (ChatGPT, Beweisentwurf):** Für jeden Körper und n ≥ 4, p ≥ 3, m ≥ 4 mit (p − 1)m ≥ n − 1 gilt R(⟨n,p,m⟩) ≥ (n + p)m + n − 1. Das ist eins mehr als Stapletons Satz (Zenodo 24732045). Der Bericht leitet Stapletons Hauptungleichung ade ≥ ah − l neu her, über eine Dualinklusion für alle a = p − 1 inneren Richtungen. Neu sind zwei Bausteine:

- ein geometrisches Restbudget auf einem Segre-Schnitt (7);
- die Zweikernbarriere (10), übertragen auf beliebige innere Dimension, mit gewichteter Quadrikeninjektivität auch in Charakteristik 2.

Der allgemeine Fall endet nach §6 in Arithmetik. Nur bei (d, a) = (4, 2), (3, 3) braucht er die Zweikernbarriere. Der Fall n = 4, p = 3 läuft über eine Büschel-Normalform wie beim Glied G8 von ⟨4,2,10⟩. Beispiele: ⟨4,3,5⟩ ≥ 38, ⟨5,3,5⟩ ≥ 44, ⟨4,4,5⟩ ≥ 43. Bei ⟨4,4,3⟩ ergibt sich nur 31, Peng–Wu haben 32.

**nachgerechnet (Begleitchat, von Hand):**

- (12) folgt aus (2) und (6) mit l = ρ + q, und C ≥ 0 gilt für d ≥ 3, a ≥ 2.
- Aus (12) und ρ ≥ d folgt e ≥ d − 1 − 1/a, also Stapletons Satz. Für +1 bleibt genau e = d − 1 auszuschließen.
- Außer bei (3, 2) ist a(d − 1) − 1 > d gleichwertig mit (a − 1)(d − 1) ≥ 3. Daraus folgen ρ = d und (13).
- Der q-Koeffizient 1 − (a − 1)(d − 2)/2 ist außer bei (3, 2) höchstens 0. Damit widerspricht der Zweig j ≤ m + d − 1 der Ungleichung (7).
- Im Zweig j ≥ m + d gilt l ≥ ad, und (13) verlangt C(a − 1) ≤ 1. Das lassen nur (4, 2) und (3, 3) zu. Dort folgen δ = 0 und k = d < 2d − 1, Widerspruch zu (10).
- n = 4, p = 3: 3ρ + 2δ ≤ 12, k ≤ 5, s ≥ 3. Mit (10) bleibt nur ρ = 3, δ = 1, k = 5.
- §7.1 und §7.2: t ≤ 2, ⌈q/2⌉ ≤ t ≤ ⌈q/2⌉, und beide Zweige ergeben q ≥ 3. Übrig sind q = 3 und q = 4 mit t = 2.
- Die Tabelle in §8 stimmt mit (n + p)m + n − 1 überein.

Nicht geprüft habe ich (SN) im mehrdimensionalen Fall, (5), die geometrische Aussage (7) und die Herleitung von (9) und (10). Ebenso wenig die Büschelschlüsse §7.3 und §7.4. Davon hängt der Satz ab.

**Literatur (Begleitchat, nur Suche):** Bläser 2003 gibt R(⟨n,m,n⟩) ≥ 2mn + 2n − m − 2 für m ≥ n ≥ 3 über jedem Körper. (S+1) gibt dort 2nm + n − 1, das ist m − n + 1 mehr. Bläsers Schranke lm + mn + l − m + n − 3 (1999, über algebraisch abgeschlossenen Körpern, also über jedem Körper) gibt bei ⟨n,3,m⟩ mit m ≥ n höchstens (n + 2)m + n, also weniger. Gesehen habe ich nur, wie Wang (arXiv:2603.07280) diese Sätze wiedergibt, nicht die Originale. Landsbergs Schranken habe ich nicht verglichen. Eine Literaturwache ist beauftragt.

**Einordnung:** Ist der Beweis richtig, gibt es eine neue allgemeine Schranke für alle Formate mit kleinster Dimension mindestens 3 und n ≥ 4. Sie hebt keinen bekannten Einzelwert bei 334, 344 oder 444. Ob sie über den besten bekannten Werten für ⟨4,3,5⟩, ⟨5,3,5⟩ usw. liegt, klärt die Literaturwache. Für ⟨n,p,m⟩ wird das ein eigener Strang (Landkarte, Strang 12).

**Nächste Schritte:** Gegenlesung durch Opus (`erkundung/format-npm/auftrag-opus-gegenlesung-stapleton-plus-eins.md`); Literaturwache durch ChatGPT (`erkundung/format-npm/auftrag-chatgpt-literaturwache-stapleton-plus-eins.md`).

## Nachtrag 15.12.2026, 20:45: Gegenlesung und Literaturwache

**Opus** (`opus-gegenlesung-stapleton-plus-eins.md`, #1298): trägt. In allen fünf Prüfpunkten keine Lücke, nur Präzisierungen. Opus hat die Mehrschnitt-Inklusion (5) an vier Lille-Verfahren nachgerechnet, auch mit j > 0, und die Fallunterscheidungen in §6 und §7 ganzzahlig abgezählt.
**ChatGPT-Literaturwache** (`chatgpt-literaturwache-stapleton-plus-eins.md`):
- Keine frühere Schranke enthält (S+1) im ganzen Geltungsbereich. Stapleton liegt nach optimaler Orientierung genau eins darunter, Bläser 1999 rechteckig mindestens zwei, Bläser 2003 um t − s + 1.
- In Einzelfällen sind andere Schranken stärker: Bläsers quadratische Schranke 5/2 n² − 3n ab ⟨8,8,8⟩ (136 gegen 135), Landsberg 2014 über ℂ bei manchen ⟨s,s,t⟩, Peng–Wu bei ⟨3,4,4⟩.
- Die fünf Testformate: ⟨3,4,5⟩ 38, ⟨3,5,5⟩ 44, ⟨3,5,6⟩ 52 und ⟨3,4,6⟩ 45 lägen eins über Stapleton und zwei über dem Besten ohne Stapleton (Yang plus Substitution). Leaps in Bounds führt 34, 40, 47 und 40. Bei ⟨4,4,5⟩ folgt 43 über 𝔽₂ schon aus Wu–Peng (444 ≥ 39) durch Substitution, über jedem Körper bisher nur 41.
- Offen: Nazarov 2023 (der Begleitchat hat Nazarov im Volltext gelesen, siehe `erkundung/literatur/begleitchat-lesung-nazarov-2023.md`; dort nur ⟨n,2,m⟩ und ⟨3,3,m⟩ über endlichen Körpern ausgewertet).
**Stand:** gegengelesen durch Opus. Was fehlt, ist ein Leser außerhalb von Claude.

## Nachtrag 15.12.2026, 21 Uhr: unabhängige Lesung

**Antigravity** (Gemini 4 Hydrogen, `antigravity-lesung-stapleton-plus-eins.md`, #1303): Alle vier Teile tragen, ohne Lücke. Gelesen wurden die Dualinklusion (5) mit (6), das Segre-Restbudget (7), die Zweikernbarriere (9) und (10) sowie die Fallunterscheidung §6 und §7. Antigravity hat keine `opus-`- oder `begleitchat-`Datei gelesen. Es hat die Brent-Gleichungen ausgeschrieben, die Charakteristik 2 in der Quadrikeninjektivität eigens geprüft und die ganzzahlige Reduktion für d, a < 15 und m < 15 abgezählt. Ergänzung zu §7.4: Schon rk C₂ + rk C₃ ≥ q = 3 bei rk C_i ≤ 2 erzwingt ein C_i vom Rang 2.
**Stand:** (S+1) ist von Opus und unabhängig von Antigravity gelesen, beide ohne Lücke. Es gibt kein Lean und keine Prüfung nach Abschnitt 5.

## Nachtrag 15.12.2026, 21:10: Stapleton + 2 (Teilfamilie)

**ChatGPT** (`chatgpt-stapleton-plus-zwei.md`, nicht gegengelesen): R(⟨n,p,m⟩) ≥ (n + p)m + n für m ≥ n ≥ 6 mit ⌊(n − 1)/2⌋ + 3 ≤ p ≤ n und für n = p = 5, m ≥ 5. Insbesondere R(⟨n,n,m⟩) ≥ 2nm + n für m ≥ n ≥ 5, etwa ⟨5,5,10⟩ ≥ 105. Neue Werkzeuge:
- Lemma (DG): Wo die Auswertungsmatrix von R einen v-dimensionalen Kern hat, liefert eine Determinantenvarietät eine größere Segre-Familie als in (7). Daraus folgt l ≥ d + (a − v)(w + v).
- (Q-out): Die Quadriken eines Rückkehrvektors liegen in P, also k + l ≥ n(n + 1)/2 − 1, sobald s > 0.
**nachgerechnet (von Hand):** (12+), 6C − d(a + 1) = (2a − 1)d − 6a − 6 > 0, u + q ≤ 5, l < ad, D = d − a + 1 < d/2, u = 0, s = d(2a − d − 1) + 1 > 0, die Schranke k + l < d(d + 3)/2. Bei n = p = 5: k = 7, δ = 1, q = 3, w = 0, dann DG mit v = 2: l ≥ 8 > 7. Alles stimmt.
**Nicht geprüft:** Lemma (DG) selbst und (Q-sub). Davon hängt alles ab. Gegenlesung an Opus. Bei p = 3 bleibt laut Bericht schon ein Zahlenfall übrig.

## Nachtrag 15.12.2026, 21:40: Gegenlesung Stapleton + 2

**Opus** (`opus-gegenlesung-stapleton-plus-zwei.md`, #1307): trägt. Opus hat Lemma (DG), (W), (G+), (P+), (Q-sub), (Q-out) und die Fallrechnung in §4.1 und §4.2 nachgerechnet und keine Lücke gefunden, nur Präzisierungen. Stand: (n + p)m + n in der Teilfamilie gegengelesen durch Opus; ein Leser außerhalb von Claude fehlt.

## Nachtrag 17.12.2026, 12:00: Stapleton + 2, äußeres Restprofil, Dualrangabfall (Dot)

**Quelle:** `chatgpt-stapleton-plus-zwei-dualrueckkehr.md` (ChatGPT, Dot; von Justus hochgeladen; nur Prosa, nicht gegengelesen). Es geht um das eine äußere Restprofil aus §5.1 des Stapleton-+-2-Berichts: n = 2t + 1, p = t + 2, d = 2t ≥ 6, m ≥ n. Erstes Format: ⟨7,5,m⟩.

**Behauptet, ohne Ausschluss des Profils:**
- **Dualrangprofil:** T(x) hat Rang j oder j − 1. Der Ort Z der Rangabfälle hat genau Dimension t − 1, und jeder Punkt von Z hat genau eine linke Nullrichtung.
- **Kopplung (K):** span{E_x η : x ∈ L_r, η ∈ D_R} ⊂ (V_r)^a, mit demselben Rückkehrkern und demselben Dualraum. Daraus folgt t + 1 ≤ e ≤ 2t − 1.
- **Extremfall e = 2t − 1:** Die Schranken in (K) fallen zusammen. Das Rückkehrbüschel auf der Geraden L_r hat genau Zuwachs eins und spannt (V_r)^a.
- **§4:** zwei frühere Filter, hier nur eingeordnet, mit einem lokalen Gegenmodell zum Paritätstest. Dot rät, diesen Weg nicht weiter zu verfolgen.

**Nachgerechnet (von Hand, symbolisch):** Die Zahlen sind in sich stimmig.
- B_* = 2t + (t + 1)t = t(t + 3).
- (t + 1)·dim ker T(x) ≤ t(t + 3) ergibt dim ker T(x) ≤ t + 1. Zusammen mit dim ker ≥ m − j = t folgt Rang j oder j − 1.
- Die Kodimension der Rangabfälle ist m − j + 1 = t + 1, also dim Z ≥ t − 1. Von oben: dim Z ≤ t(t + 3) − (t + 1)² = t − 1.
- Mit s = am − k wird die Ungleichung aus (K) zu k ≥ te + 2t. Wegen k = t(2t + 1) folgt e ≤ 2t − 1. Aus P(L_r) ⊂ Z folgt 2t − e ≤ t − 1, also e ≥ t + 1.
- Bei e = 2t − 1 ist a(m − e) = s + 1, die Schranken fallen zusammen. Die Lücke ist allgemein t(2t − 1 − e).
- Bei t = 3 ist e ∈ {4, 5}, die Faser eine Ebene bzw. eine Gerade.

**Nicht nachgerechnet:**
- die Eingänge (SN), B_* und die Gleichheit in Q-out aus dem Bericht;
- ob „keine gemeinsamen Nullstellen der B_* übrigen Formen“ auf der Inzidenzvarietät so angewandt werden darf;
- die Herleitung von (K) aus der Kanalidentität. Hier liegt das Neue.

**Einschätzung:** Das ist ein echter Strukturgewinn im einzigen Restprofil, aber noch kein Ausschluss. Dot nennt als Nächstes: im Format ⟨7,5,m⟩ den Fall e = 5 (Gerade) mit der quadratischen Gleichheit und der Koordinatenstruktur verzahnen. Davor sollten (K) und die Rangrechnung gegengelesen werden. Das passt in eine gebündelte Gegenlesung, sobald Dot den Fall e = 5 abgeschlossen oder aufgegeben hat.

## Nachtrag 17.12.2026, 12:15: Rang-5-Fall als Kette (Dot) und Gegenlesung vergeben

**Quelle:** `chatgpt-stapleton-plus-zwei-kette.md` (Chatnachricht von Dot, unverändert abgelegt).

**Behauptet** (⟨7,5,m⟩, e = 5):
- **Kette:** Der ganze Rückkehrkern ist entlang der dualen Geraden eine einzige Kette g, zg, …, z^(s−1)g mit z = q_y/q_x, also ein gewichteter Polynom-Auswertungscode.
- **Quotienten:** Aus der quadratischen Injektivität folgen mindestens s + 2 verschiedene Quotienten, bei ⟨7,5,m⟩ also mindestens 4m − 19.

Kein Ausschluss von Rang 5.

**Nachgerechnet:**
- s = am − k = 4m − 21 bei t = 3, also s + 2 = 4m − 19.
- Der Schluss „pro Schritt höchstens eine Dimension weniger“ stimmt formal. Ein Vektor aus D_i geht unter z nach D_(i−1). Also ist D_(i+1) der Kern der Abbildung D_i → D_(i−1)/D_i, und dieser Quotient hat Dimension höchstens 1.
- Ob die Normalform den Eigenvektor ausschließt, auch eingeschränkt auf die Koordinaten der Geraden, habe ich nicht geprüft.

**Vergeben:** gebündelte Gegenlesung an Opus, `auftrag-opus-gegenlesung-stapleton-dualrueckkehr.md`, mit genau Dots drei Punkten: Kanalidentität hinter (K), Dimensionssatz auf der Inzidenz, Kette.

## Nachtrag 17.12.2026, 13:00: Gegenlesung Dualrangabfall und Kette (Opus, Pull Request 1458)

**Quelle:** `opus-gegenlesung-stapleton-dualrueckkehr.md` (Claude Code, Opus; Lesestand `114d647`). Gegenlesung, kein Status.

**Urteil:** Kein Fehler, die Abbruchregel greift nicht.
- **Punkt 1, Dualrangprofil: trägt.** Opus führt die Schranke über das Projektivbündel der Kerne je Komponente von Z. Ergebnis: Z ist rein (t − 1)-dimensional, das ist mehr, als Dot braucht.
- **Punkt 2, Kanalidentität, (K) und Schranken für e: trägt.**
- **Punkt 3, Extremfall und Kette: trägt mit Lücke.** Es sind vier Lücken in der Darstellung, keine Fehler, und Opus schließt sie mit den Mitteln des Textes:
  - (a) die lineare Unabhängigkeit von g, zg, …, z^(s−1)g;
  - (b) was „erreichte Koordinaten“ heißt;
  - (c) die „Normalform“, die den Eigenvektor ausschließt, ist SN selbst;
  - (d) auf welcher Koordinatenmenge die Quotienten gezählt werden.

**Folge:** Die Kette Dualrangabfall → (K) → Kette gilt als gegengelesen, relativ zu den Eingängen aus S1 und S2. Kein Ausschluss des Profils. Dot kann jetzt den nächsten Schritt machen: die Auswertungscode-Form gegen die volle quadratische Expansion stellen.

## Nachtrag 17.12.2026, 13:30: Randabschluss (Dot) – das Profil war schon durch (KD) geschlossen

**Quelle:** `chatgpt-stapleton-plus-zwei-randabschluss.md` (Dot; nur Prosa, nicht gegengelesen).

**Behauptet:**
- **Gleichheit im Dualbudget:** Im Randprofil aus S2 §5.1 gilt j = dim D^∨ = m − t. Daraus folgt A D^∨ = D^∨.
- **Rang-eins-Zeuge:** Ein Vektor mit kleinstem Träger liefert einen Rang-eins-Zeugen r = λ ⊗ ψ in R.
- **Ausschluss:** Ganz P(ker λ) liegt dann in Z, Dimension 2t − 1 > t − 1. Als Direktrechnung fehlen t Formen: t(t + 4) gegen B_* = t(t + 3).
- **Folgerung:** Das Profil ist ausgeschlossen. Bei ⟨7,5,m⟩ etwa ergibt das R ≥ 12m + 7.

**Nachgerechnet:**
- m − d·d + d² − d/2 = m − t.
- (2t − 1) + (t + 1)² = t(t + 4).
- Der Schritt über den kleinsten Träger ist richtig, weil die Produkte koordinatenweise genommen werden.

**Aber, und das ist der Hauptbefund:** Dieses Randprofil ist schon geschlossen. Antigravity (`antigravity-stapleton-potential.md` §2.1) hat das Lemma (KD) aufgestellt, und Opus (#1370) und Sol (#1385, mit Reparatur) haben es gegengelesen.
- **Dieselbe Idee:** (KD) benutzt sie genau so. Δ = 0, also A D^∨ = D^∨. Die Eigenraumzerlegung liefert Rang-eins-Zeugen, und das widerspricht der Schranke für l.
- **Ausdrücklich erledigt:** Der Text stellt fest, dass in „(Rand) in S2 §5.1“ σ_w = 0 gilt, und schließt den ganzen Streifen p ≥ ⌊(n − 1)/2⌋ + 2 für m ≥ n ≥ 5. Das schließt n = 2t + 1, p = t + 2 ein.
- **Im Dashboard sichtbar:** In `stand.yml` steht das unter `stapleton-plus-zwei-kdg`.

Dots Randabschluss ist also ein zweiter, unabhängiger Weg zum selben Ausschluss. Er läuft über dim Z statt über die Schranke für l. Als Gegenprobe hat er Wert, neues Gebiet erschließt er nicht.

**Auch die Arbeit von heute Vormittag betraf dieses schon geschlossene Profil:** die Dualrückkehr, die Kopplung (K), die Kette und die Gegenlesung #1458. Die Ergebnisse bleiben als Strukturaussagen richtig, schließen aber nichts Neues. Der Begleitchat hat die Überschneidung beim Ablegen nicht bemerkt. Er hätte `stand.yml` und die Lesenotiz zu (KD) vorher abgleichen müssen.

**Wirklich offen bei Stapleton + 2** (laut `stand.yml`):
- (K-DG) unterhalb von m₀(n,p);
- p = 3 bei n ∈ {5, 6};
- der Schritt über die Teilfamilien hinaus zum allgemeinen (n + p)m + n.

## Nachtrag 17.12.2026, 16:15: „Plus zwei überall“, Lückenkarte (Opus, Pull Request 1474)

**Quelle:** `opus-plus-zwei-ueberall.md` (Claude Code, Opus; Lesestand `d371877`).

**Ergebnis:**
- **Lückenkarte** für (n+p)m + n mit 4 ≤ n ≤ m, p ≥ 3. Nach Umorientierung liegen alle Lücken bei 3 ≤ p ≤ n ≤ m, in sechs Bereichen:
  - L1: n = 4, p = 3, m ≥ 5;
  - L2: n = p = 4, m ≥ 6;
  - L3: n = 5, p = 3;
  - L4: n = 6, p = 3;
  - L5: p = 3, n ≥ 7, m < m₀(n,3);
  - L6: 4 ≤ p ≤ ⌊(n−1)/2⌋ + 1, m < m₀(n,p), erst ab großem n, zum Beispiel p = 4 ab n = 16.
  
  Ein Skript hat die Formel bis zur Dimension 60 ohne Abweichung geprüft.
- **Neuheitskarte:** Über jedem Körper erreicht die Literatur T nur im Bläser-Band (p ≥ 8) und bei Peng–Wu ((4,3,4), (4,4,4)), in Charakteristik 0 zusätzlich bei Landsberg. Sonst ist T im Bestand neu.
- **Schritt 2:** am Schwellenrand gescheitert. Restprofil (u, q, l, s) = (0, 0, d, 0). Dort versagt der quadratische Preis, weil er nur bei s > 0 greift. Ein Teillemma (Q-H) erledigt Teile für p ≥ 4.

**Einschätzung:** Die Karte ist das wichtigste Ergebnis. Die kleinen Lücken L1 bis L4 (n ≤ 6, p = 3 und n = p = 4) sind endlich viele Familien und die natürlichen nächsten Ziele. Der Schwellenrand braucht ein Werkzeug für s = 0, verwandt mit dem Fable-Auftrag zu Δ > 0. Ich habe den Bericht nicht nachgerechnet; das Skript ist nicht abgelegt, weil der Auftrag nur eine Datei erlaubte.
