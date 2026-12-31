Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Astras Brücke zwischen 14.8 in (V-h) und der älteren 14.8-Kette

Auftragsnummer: `opus-gegenlesung-astra-vh-14-8` ([Auftrag](auftrag-opus-gegenlesung-astra-vh-14-8.md)). Lesestand: `main` bei `ca24f1e` (Merge #2223). Gegenstand: [`erkundung/moonshots/astra-vh-14-8.md`](../moonshots/astra-vh-14-8.md) mit Prüferordner [`astra-vh-14-8/`](../moonshots/astra-vh-14-8/), hier **AS**.

Kennzeichnung: **[H]** hier hergeleitet oder Schritt für Schritt nachvollzogen. **[N]** nachgerechnet, mit Programmen des Prüferordners oder mit eigenen Kurzskripten (§8). **[Ü]** übernommen, mit Quelle, nicht neu durchgesehen. **[V]** vermutet. „Trägt“ heißt: Ich habe keinen Fehler gefunden. Das ist kein Status.

Abkürzungen (alle unter `erkundung/char2-allgemein/`, außer AS): **D** `chatgpt-14-8-bueschel.md`, **DE** `chatgpt-14-8-d-eins.md`, **UZ** `chatgpt-14-8-u-zwei.md`, **R** `chatgpt-14-8-rest.md`, **Bl** `chatgpt-14-8-bloecke.md`, **DV** `chatgpt-14-8-d-vier.md`, **DVR** `chatgpt-14-8-d-vier-rest.md`, **CX** `codex-14-8-schluss.md`, **D2** `opus-14-8-d2.md`, **KO** `opus-14-8-kopplung.md`, **S7** `opus-14-8-siebener.md`, **S8** `opus-14-8-sat8.md`, **A2W** `chatgpt-a2-webs-f2.md`. **OV1** ist mein Bericht `opus-vh-14-8.md`, **OV2** mein Bericht `opus-vh-14-8-injektiv.md`. Die Gegenlesungen heißen **GT** (`opus-gegenlesung-14-8-teil.md`), **GZ** (`opus-gegenlesung-14-8-zwei.md`) und **GA** (`antigravity-gegenlesung-14-8.md`).

Offenlegung: OV1 und OV2 sind meine eigenen, nicht gegengelesenen Berichte. AS baut auf OV1 auf, und Punkt (e) fragt nach OV2. Ich lese hier also teilweise in eigener Sache. Wo ein Urteil an OV1 oder OV2 hängt, sage ich es.

# Teil 1: Urteil

## 0. Überblick

| Punkt | Gegenstand | Urteil | Art |
|---|---|---|---|
| (a) | Übersetzung AS §5, Tupelzuordnung | **trägt mit Präzisierung.** Dasselbe Objekt. Die Zuordnung der Tupel ist für a_Ω = 3, 4 vollständig. Präzisierungen P1 bis P3. | [H], [N] |
| (b) | AS §§1–2: b ≥ 27 − a_Ω − ε, Rangtafel, zwei Modelle | **trägt** | [H], [N] |
| (c) | AS §§3–4: Punktzerlegung, zweite Ausgaberelation, sechs Restinstanzen | **trägt mit Präzisierung.** `tight.inc` und `prune.inc` sind korrekte notwendige Tests. Die Rechnung trägt die Eingänge von D2 und CX §§3–4 mit (P4). | [H], [N] |
| (d) | AS §5: j ≤ dim ev_v K₁, Fall D = 4 | **trägt mit Präzisierung.** Für j ≤ 2 bei u ≤ 2 zitiert AS A2W. Das ist ein zusätzlicher Eingang, ersetzbar durch DV §3.3 (P5). | [H] |
| (e) | H2 über die Tupelzuordnung | **Ja, die ältere Kette deckt H2 ab.** Ihr h = 6-Register unterscheidet nicht nach Ker κ. Der Normalenrang l = 18 ist genau der injektive Fall. Alle meine 987 Überlebenden aus OV2 fallen in der älteren Kette, aber an verschiedenen Stellen (§5). AS §5 nennt diese Zeilen nicht. Für a_Ω = 4 braucht H2 DV §8.2. | [H], [N] |
| (f) | Offene Eingänge | AS trägt DV §2, DV §6.3 und CX §2 weiter. DV §8.2 umgeht AS für H1, H2 braucht DV §8.2. Keiner der vier Eingänge ist inzwischen gegengelesen. DV, DVR und CX haben als ganze Berichte keine eigene Gegenlesung. | [H], [Ü] |
| (g) | Prüferordner | `run.sh`: Rückgabecode 0, 5 min 57 s, alle sieben Referenzvergleiche gleich. Drei eigene Gegenproben, Ergebnis in §7. | [N] |

**Schlusszeile.** Bedingt auf die ältere Kette ist 14.8 bei a_Ω = 3, 4 nach meinem Urteil vollständig ausgeschlossen, und zwar H1, H2 und H3. H2 deckt aber nicht AS ab, sondern die ältere Kette selbst. Es bleiben folgende Voraussetzungen: die vier offenen Eingänge DV §2, DV §6.3, DV §8.2 (mit dem h = 6-Register und den 20 Bahnen bei u = 1, davon 19 injektiv) und CX §2. Dazu kommen die Teile von DV, DVR und CX, die nur als Eingänge gelesen wurden: DV §1, §§3–5 und §8.1, DVR, CX §§3–4. Ferner D §2.1 und, falls man AS' H1-Weg will, AS §§1–4 selbst.

## 1. Punkt (a): die Übersetzung

**[H] Dasselbe Objekt.** Ich gehe die Gleichungen der Brücke einzeln durch.

| AS §5 | (V-h) (OV1 §0, Astra-verdrehung) | ältere Kette (D §0, DV Notation) | Begründung |
|---|---|---|---|
| H(v) = M_s | Transporter G: X_K → A_K mit ℓ × Gρ = 0 an jeder Stelle | ℓ_t(v) × Gρ_t(v) = 0 | wörtlich dieselbe Bedingung; v = (1, s) |
| H₀ = M₀ | binäre Transporter für alle drei binären Farben | binär konstanter Kern aller Koeffizientenbedingungen | Jede Bedingung ist eine binäre quadratische Form in v. Verschwindet a v₀² + b v₀v₁ + c v₁² an (1,0), (0,1), (1,1), so ist a = c = 0 und dann b = 0. Also ist „für alle drei Farben“ dasselbe wie „identisch in v“. |
| V_H = T | kleinster binärer Raum mit M_s ⊆ T_K | kleinster binär fester Koeffizientenspann | wörtlich |
| h = 5 + j | j = dim T − n, n = 5 | h = dim V_H | n = 5 in beiden |
| c = n₀ | n₀ = dim M₀ | c = dim H₀ | aus Zeile 2 |
| D = a_Ω | a = dim L − dim S_s, L = Spann der Ω-Ausgaben, dim S_s = 3n + h* = 15 | \|Ω\| = 15 + u + D, U_r = ker C_Ω ∩ F₂^Ω, dim U_r = u | rank C_Ω = \|Ω\| − u = 15 + D, und dim L = rank C_Ω |

Das Profil ist in beiden Rahmen dasselbe: m = 14, r = 69, n = 5, g = h* = 0, d = 2, e = 0, k_H = 14, eine einzige H-Zeilenrelation (D §0, OV1 §0). Auch u ist dasselbe: In (V-h) ist der Pfadspann 27-dimensional mit Y-Teil 27 − u (AS §1), in der Kette dim S = 27 und dim V_Y = 27 − u (DV (1)). Die Bilanz |Y| = 69 − |Ω| = 54 − a_Ω − u in AS §1 ist für D = 3 die Zahl 51 − u aus DE §0 und für D = 4 die Zahl 50 − u aus D2 §0.

**[H] Vollständigkeit der Tupel.** Aus 0 ≤ d_Ω, q_Ω ≤ 2 (D §0, [Ü] F2-Architektur) und D = a_Ω folgt: a_Ω = 3 gibt (1,2) und (2,1), a_Ω = 4 gibt (2,2). Weiter gilt 1 ≤ u ≤ D, denn ⟨Q_R⟩ ⊆ U ⊆ ℒ mit dim ℒ = D (D §0). Das sind genau die zehn Zeilen der Tafel in AS §5: (1,2,1..3), (2,1,1..3), (2,2,1..4). Die Zuordnung ist vollständig.

**Präzisierung P1 [H].** Die Unterscheidung H1/H2 nach dem Kern der Kreuzabbildung κ: A ⊗ T → L (OV1 §1) kommt in der älteren Kette als Normalenrang vor: DE §4 setzt L(a ⊗ G) = a × G und l = rank L. Das ist dim [A]_× T = 18 − dim Ker κ. Also gilt l = 17 genau bei H1 (Kerngerade) und l = 18 genau bei H2 (κ injektiv). Die Register von DE §3, DV §5 und DV §8.2 führen l in der Spalte `normalrank` (DE §6: „l“). [N] In `register/h6-u1-punktpreis.tsv` haben 11 der 47 Bahnen l = 17 und 36 haben l = 18. Die Bahnen 8224 und 16544, auf die `bridge.py` die drei Preis-1-Bahnen von H1 abbildet, haben l = 17. Das passt.

**Präzisierung P2 [H].** Die ältere Kette rechnet bei h = 6 über **alle** vierdimensionalen Relationstafeln des linearen Sechserraums (DE §3, DV §5, DV §8.2). Sie trennt dabei nicht nach Ker κ. j = 1 ist dort einfach h = 6. Deshalb deckt die Brücke H1 und H2 zugleich. AS §5 nennt für (2,2,1) und (2,2,2) nur „H1: §§1–4 dieses Berichts“ und H3. Für eine vollständige bedingte Aussage gehört eine weitere Zeile dazu: „(2,2,1), (2,2,2), H2 (h = 6, l = 18): DV §8.2, CX §4, D2, KO“. Siehe §5.

**Präzisierung P3 [Ü]/[H].** Der Auftrag nennt die ältere Kette „gegengelesen“. Das gilt für D, R, Bl (GT), für UZ und DE (GZ) und für S7, S8, D2, KO (GA). DV, DVR und CX haben keine eigene Gegenlesung ([Ü] CX §1: „Für beide D=4-Berichte lag am Lesestand keine Gegenlesung vor“; ich finde auch danach keine). GA liest sie nur als Eingänge. AS benutzt aus DV mehr als die vier im Auftrag genannten Stellen, nämlich DV §1 (ε = 0, 23 reine Richtungen, 4 − u Zusatzblöcke, Rang 27 an ω), DV §§2–3 und §§4–7. Dazu kommen DVR und CX §§3–4 über den Suchcode von D2.

## 2. Punkt (b): AS §§1–2

**[H] Die Ungleichung b ≥ 27 − a_Ω − ε.** Der Schluss ist richtig. Die Y-Produkte an einem Punkt p mit Pfadspann W_p haben einen Pfadkern der Dimension (Zahl der Y-Stellen an p) − dim W_p. Seine Elemente sind τ(p ⊗ x) ([Ü] Dot, Pfadkern). Für einen generischen Transporter gilt dann H(s)x ∥ p, koeffizientenweise also x ∈ B_p*. Die Kerne verschiedener Punkte sind direkt (unabhängige Produkte), τ ist auf A ⊗ X injektiv. Also ist b ≥ |Y| − Σ dim W_p = (54 − a_Ω − u) − (27 − u + ε) = 27 − a_Ω − ε. Bei a_Ω = 4 ist ε = 0 ([Ü] DV §1.2: d_Ω = 2 gibt direkte Punktzerlegung), also b ≥ 23. Das ist dieselbe Schranke wie DV (1) mit P + C₃ = 23. Bei (1,2) ist ε = 1 (DE (Y1)) und b ≥ 23, bei (2,1) ist ε = 0 und b ≥ 24.

**[N] Rangtafel.** Die vier Zeilen (3, 15, 14, 4 Bahnen) ergeben zusammen die 36 Überlebenden von OV1 E5. Die Preise Zielrang − 17 = 1, 2, 2, 4 ergeben 3 Bahnen mit Preis 1, 29 mit Preis 2 und 4 mit Preis 4, wie OV1 §3.4. `scan.py` reproduziert die Tafel im Lauf (§7). Die 15 Bahnen mit b = 22 und die 4 mit b = 21 fallen bei a_Ω = 4. Dieser Schritt hängt an ε = 0 aus DV §1.2, also schon an der älteren Kette. Mit den Eingängen des AS-Auftrags allein bleibt es bei „Strukturbedingungen“, wie AS selbst schreibt.

**[H]/[N] Zwei Modelle.** Der innere Farbwechsel s ↦ s + 1 ist eine Symmetrie des ganzen Problems: Er ist der innere GL₂-Wechsel, den auch DE §6 benutzt. Er schickt G + s wξ auf (G + wξ) + s wξ, die Hülle bleibt gleich. Die Bitrechnung 40 xor 5 = 45, danach 45 xor 1 = 44, habe ich nachvollzogen. `bridge.py` findet im Lauf für (2,40) und (2,44) dieselbe Tafel (81,1024,65536,8224), einmal mit G = 5 und einmal mit G = 4 + 5. Die dritte Bahn (2,4,24) geht auf (81,1024,65536,16544). In OV1 habe ich drei Bahnen gezählt, weil meine Gruppe den Farbwechsel nicht enthielt. AS hat recht: Es sind zwei Modelle.

## 3. Punkt (c): AS §§3–4

**[H] Punktzerlegung und Rangungleichung.** 27 − b − u ≤ r ≤ 4 − u folgt aus DV §1 ([Ü]: ε = 0, Rang 27 der Auswertung an ω, 4 − u Zusatzblöcke) und aus der Projektion modulo B*. Der Schritt „B* liegt im ausgewerteten Pfadraum“ stützt sich auf D §2.1 ([Ü], von GT getragen). Die Folgerungen für b = 23 und b = 24 sind richtig.

**[H] Gemeinsame Auswahl (AS §3).** Das ist das Kriterium von CX §3 mit dem Punktpreis aus CX §4 und D2. AS setzt es direkt an den H1-Spalten an, nicht am Register der 47 Tafeln. [N] `scan.txt` und `summary.txt` werden reproduziert: u = 1 hat 595 Instanzen und 0 Rest, u = 2 hat 27 Instanzen und 6 Rest.

**[H] Zweite Ausgaberelation (AS §4, `tight.inc`, `prune.inc`).** Ich habe beide Einschübe im Code gelesen. Sie sind notwendige Tests:
- *Lokale Spalte.* Ist μ an p lokal auf S, also μ_t = f(R_p(t)) für t ∈ S, so setzt dieselbe Linearform f die Spalte auf den Abschluss C fort. C hat an jedem Punkt dieselbe lokale Dimension d_p. `forms[p]` zählt genau die 2^{d_p} Spalten auf (mit Assertion). Bei zwei lokalen Punkten stimmen die Spalten auf S überein. Das Behalten nur übereinstimmender Kandidaten (`keep`) verliert S also nicht.
- *Rang 20.* Auf S gilt rk[v, μ] = 20 = N + 1. S liegt in `keep`, also ist der Rang dort mindestens 20. Mehr als N + 1 ist nicht möglich. Die Abfrage `aug.rk == I.N+1` ist also notwendig.
- *Zahlung.* Ist μ an p nicht lokal, dann ist rk[R_p, μ] = d_p + 1 ≤ h_p + 2 (KO (K2)). Das ist `dims[p]++` mit der Kostenprüfung. Gibt es keine lokale Wahl, wird der Zweig zugelassen. Das ist konservativ.
- *Größere Abschlüsse.* Scheitert C, verzweigt `tight.inc` über alle neuen Kandidaten. Ausgelassen werden nur Kandidaten, die an einem vollen Punkt nicht im lokalen Spann liegen (die Kapazität würde überschritten), und Kandidaten, deren Abschluss einen früheren Geschwisterkandidaten enthält (dort schon erfasst). Das Abbrechen bei `best<=limit || aborted` gibt es nur bei Suchgrenze. Der Volllauf hat keine Grenze.
- *`prune.inc`.* Hat [v, R_p] auf der Obermenge (Abschluss und alle einzeln bezahlbaren, nicht verbotenen Kandidaten) Rang ≤ 19, so ist R_p dort linear in v. Dann ist auch jede lokale Spalte linear in v, und rk[v, μ] ≤ 19. Die Spalte muss an p also nicht lokal sein und kostet eine Dimension. Die Obermenge enthält jedes S des Teilbaums. Der Schluss ist richtig.

**Präzisierung P4 [H].** Die Rechnung übernimmt `h6sim.cpp`, `search.hpp` und `h6inst.py` aus D2 unverändert. Damit trägt sie die Eingänge von D2 mit: das Kriterium und den Punktpreis aus CX §§3–4 und `count ≥ 1` (GA, Präzisierung 2). Für die sechs Restinstanzen gibt AS zusätzlich einen zweiten Weg an, über Tafel 16544 und KO §§3–4. Er ist [Ü] und gleichwertig.

**[N] Die Gegenprobe in `versuche/V-VH148-astra-vh-14-8.md`** (`control.txt`: Abschluss mit 101 Kandidaten, jeder Punkt einzeln erfüllbar, gemeinsam nicht) wird reproduziert. Sie zeigt, dass der gemeinsame Test mehr leistet als ein Test pro Punkt.

## 4. Punkt (d): H3 in AS §5

**[H] j ≤ dim ev_v K₁.** Die Auswertung G ↦ W_G(v) auf T_K hat Kern genau M_s, also Rang dim T − n = j. Aus W(T) ⊆ P₁(z)K₁ ([Ü] DV §1.1) folgt W_G(v) ∈ ev_v K₁. Ist K₁ = P₁k, so ist ev_v K₁ = ⟨k⟩ eindimensional. Der Schluss ist richtig.

**[H] D = 3.** DE §1.2 (für (1,2)) und UZ §1 (für (2,1), von GZ getragen) geben dim K₁ = 1 oder K₁ = P₁k. Also ist j = 1. H3 ist bei a_Ω = 3 leer. Das ist neu gegenüber OV1 (dort j ≤ 4) und kommt ohne Aufzählung aus.

**[H] D = 4.** Für u ≤ 2 zitiert AS „A₂ §3, K2-Web“: dim K₁ ≤ 2, also j ≤ 2.

**Präzisierung P5.** A2W gehört nicht zu der im Auftrag genannten älteren Kette und ist nicht gegengelesen. Derselbe Schluss h ≤ 7 bei u = 1, 2 steht aber in DV §3.3 (Nullfarbensatz), und DV §8.1 wiederholt ihn. Für u = 3, 4 verwendet AS DV §§2–3 ([Ü]). Damit ist H3 bei D = 4 der Fall h = 7. Für (2,2,3) und (2,2,4) deckt DV §§4–7 und DVR alle h ab. Für (2,2,1) und (2,2,2) gilt bei h = 7: Sättigung 8 → S8; Sättigung 7 mit drei Außenpunkten → S7 (und unabhängig CX §5); c = 4 → S7 mit CX §2; D₂-Klassen → D2. GA lässt alle vier tragen. AS braucht die Schranke j ≤ 2a − 2 aus OV1 nicht. Das stimmt.

**[N] `masks.py`.** Die Klassen 8, 136, 1312 und 328 mit reinen Spannen 23 werden aus den 1784 Zeilen von `f4-high.txt` neu berechnet und stimmen mit DV §2.4 überein. Die Vollständigkeit der 1784 Zeilen bleibt [Ü] (DV §2).

## 5. Punkt (e): H2

**Antwort: Ja.** Die ältere Kette deckt über die Tupelzuordnung auch den injektiven Fall ab. Der Grund ist P2: Das h = 6-Register enthält alle linearen Tafeln, auch die mit l = 18. AS selbst sagt das nicht. Es ist eine Eigenschaft der Kette.

**[N] Zuordnung meiner Überlebenden.** Ich habe alle 987 Lagen aus `opus-vh-14-8-injektiv/ref/ueberlebende.txt` in die Bitordnung von DE übersetzt. Bit 6i + j ist Koordinate i, die Spalten j = 0..3 sind konstant, j = 4 ist G₀ = U₁ und j = 5 ist G₁ = U₂. Mit `key` und `trans` aus `chatgpt-14-8-d-eins/linear/orbits.py` habe ich sie bis auf GL₃ × GL₂, Konstantenbasis und Verschiebungen kanonisiert und mit den 564 Tafeln in 47 Bahnen aus `chatgpt-14-8-d-vier/register/h6-filter.tsv` verglichen. Skript in §8.

| OV2-Lagen | Zahl | in der älteren Kette |
|---|---:|---|
| linear, Preis 0 (a_Ω = 3 und 4) | 6 | Register, Bahnen (81,1024,8226,131072) und (147,1088,65699,131072); B* = 24, l = 18 |
| linear, Preis 1, B* ≥ 23 | 706 | Register, B* = 23, l = 18 |
| linear, Preis 1, B* = 22 | 267 | **nicht im Register.** Sie scheitern an b ≥ 23 (DV (1), AS §1 mit ε = 0). Alle haben F₄-Rang 3 und rank T(p) ≥ 2. |
| voll (t = 2), Preis 1 | 8 | gehören zum quadratischen Zweig mit c = 3, siehe unten |

[N] Die 712 linearen Lagen mit B* ≥ 23 treffen **alle 36** Registerbahnen mit l = 18 und keine mit l = 17. Das ist eine unabhängige Gegenprobe zu DV §8.2: Mein Register in OV2 ist mit anderen Mitteln erzeugt (Abbildungsform, alle S̄, Eingangstest, Preis), und die beiden injektiven Teile stimmen bahnweise überein. Ausgenommen ist nur die Einschränkung durch die Preisformel E2 von OV2.

**[H] Der volle Typ.** H₁ = sU₁ + U₂, H₂ = sU₂ + U₃ ist der Kern der Auswertung G ↦ a₁v₀² + a₂v₀v₁ + a₃v₁². Das ist DEs quadratischer Zweig mit c = 3 und t = 3 (DE §1.2, DV §5). Bei u ≤ 2 ist K₀ = 0, und der Zweig tritt nicht auf (DE §1.2, DV §8.1). Bei u = 3, 4 fällt er nach DE §7, UZ §6 und DV §5 (die 12 Fälle mit B* = 23 am 19er-Lift, ausdrücklich „gilt auch bei u = 3“).

**Wo die Gegenmodelle scheitern.** E6 aus OV2 ist genau die Tafel (81,1024,8226,131072): B* = 24, Y-Zielkern 24, l = 18. Sie besteht alle linearen Tests und auch die Registerfilter. Sie scheitert erst an der gemeinsamen Ω-Auswahl und am Punktpreis, also an nichtlinearer Information, wie in OV2 §7 vermutet:

| Tupel | Stelle | Quelle |
|---|---|---|
| (1,2,1) | Mindestkosten 28 > 27 | DE §6, [Ü], GZ trägt |
| (1,2,2) | gemeinsamer Maskentest leer | DE §6 |
| (1,2,3) | O18 mit Y_pure | DE §4 |
| (2,1,1) | alle Tafeln bei P = 24, 23, 22 | R §4, Bl §§5, 7, [Ü], GT trägt |
| (2,1,2) | Dreierrest genau 8226, dann simultaner Fano-Label-Lift | UZ §§4–5, GZ trägt |
| (2,1,3) | linearer Zweig | UZ §4 |
| (2,2,1) | 8226 besteht den gelockerten Punktpreis aus DV §8.2 und fällt in D2 am exakten Punktpreis oder an der gemeinsamen Auswahl | D2 §§4–6, GA trägt mit Präzisierung |
| (2,2,2) | Zeuge in D2, fällt an der Kopplung über μ | KO §4, GA trägt |
| (2,2,3) | Sechserraum mit einem nichtreinen Zusatzblock | DVR §2, nicht gegengelesen |
| (2,2,4) | Y rein, linearer Zweig 0 von 1495 am 42er-Brent-Spann | DV §5, nicht gegengelesen |

Das Gegenmodell mit vollem Typ aus OV2 §5.3 scheitert am Zweigausschluss (K₀ = 0 bei u ≤ 2, Lift bei u ≥ 3). Die 267 Lagen mit B* = 22 scheitern an der Zählung der reinen Richtungen. Diesen Test hatte OV2 nicht. Die Liste der 234 Bahnen in OV2 E4 ist also zu groß, sobald man ε = 0 aus DV §1.2 dazunimmt. **Korrektur an OV2 [N]:** Mit b ≥ 23 bleiben von den 979 linearen Lagen 712. Sie liegen in 36 Registerbahnen.

**Was AS dazu fehlt [H].** Die Tafel in AS §5 hat für (2,2,1) und (2,2,2) keine Zeile für h = 6 mit l = 18. Der Weg dorthin führt durch DV §8.2 (Register, Y_all-Lift, gelockerter Punktpreis bei u = 1), CX §4, D2 und KO. [N] Von den 20 Bahnen, die DV §8.2 bei u = 1 ausscheidet und die D2 nicht wiederholt (GA, Präzisierung 1), haben 19 l = 18 und nur eine hat l = 17. AS' eigener H1-Weg umgeht DV §8.2 also für die eine H1-Bahn, aber nicht für H2. Für H2 bei (2,2,1) bleibt DV §8.2 tragend.

## 6. Punkt (f): offene Eingänge

| Eingang | Inhalt | trägt AS ihn weiter? | inzwischen geschlossen? |
|---|---|---|---|
| DV §2 | Vollständigkeit der 1456 + 328 F₄-Masken | ja, H3 über S7, S8, D2. `masks.py` rechnet nur die Geometrie der vorhandenen Zeilen nach. | nein |
| DV §6.3 | Normalform (7) und `canonical.py` für die D₂-Modelle | ja, H3 über S7 und D2 | nein |
| DV §8.2 | h = 6-Register (1495 → 564 Tafeln, 47 Bahnen), Ausschluss von 20 Bahnen bei u = 1 | für H1 nein (eigene Instanzen ab den H1-Spalten, alle 595 bei u = 1 ohne Vorauswahl). Für H2 bei a_Ω = 4 ja, 19 der 20 Bahnen sind injektiv. | nein. Teilstütze: Der injektive Teil des Registers stimmt mit OV2 bahnweise überein (§5), das ist aber selbst nicht gegengelesen. |
| CX §2 | c = 4 ausgeschlossen bei h = 7, u = 1 | ja, über S7 (H3) | nein |

Weitere Eingänge, die AS mitträgt und die nur als Eingänge gelesen wurden: DV §1 (ε = 0, 23 reine Richtungen, Rang 27 an ω), DV §3.3 oder ersatzweise A2W (j ≤ 2 bei u ≤ 2), DV §§4–7 und DVR für (2,2,3) und (2,2,4), CX §§3–4 (Kriterium und Punktpreis im Suchcode). Aus D kommen der Rang drei der Relation, die Formalkerne und §2.1, von GT getragen. Nach dem 25.12. finde ich im Repo keine Gegenlesung zu DV, DVR, CX oder A2W (Suche nach Verweisen in Dateien mit „gegenlesung“ im Namen; der Logbucheintrag vom 25.12. zu #2073 nennt die vier Stellen als nächste Prüfsteine).

## 7. Punkt (g): Prüferordner

**[N] Lauf.** `PYTHONSAFEPATH=1 sh run.sh` im Ordner, Python 3, `c++` mit `-std=c++17 -O3`, ein Kern: Rückgabecode 0, Laufzeit 5 min 57 s (real 356,9 s). `run.sh` bricht wegen `set -eu` bei jeder Abweichung ab. Alle sieben Vergleiche sind gleich: `scan.txt` (mit `bridge.py`), `summary.txt`, `result.txt` (Suchgrenze 100 000, Instanzen 5 und 6 `UNDECIDED`), `control.txt`, `full.txt` (alle sechs `full`), `masks.txt`. Die eingebauten Kontrollen laufen mit: Interpolation über F₄, Sternrang 1 gegen verfälscht 2, und der Basislauf ohne Kopplung lässt genau die sechs Instanzen durch (`('2','PASS'), 6`).

**[N] Eigene Gegenproben** (Kopie des Ordners im Scratch, Code dort verändert, nichts im Repo):

- **G1 (Wiederholung).** Unveränderter Code, volle Suche auf den sechs Instanzen: alle sechs `full`, 3 min 15 s, zusammen 11 116 511 Knoten. Das ist genau die Knotenzahl aus AS §4.
- **G2 (verfälschte Bedingung).** In `tight.inc` wird `aug.rk==I.N+1` durch `aug.rk>=I.N` ersetzt, also Rang 19 statt 20 verlangt. Mit Suchgrenze 2 000 000: Die Instanzen 1 bis 5 werden `PASS` mit ausgegebenem Zeugen, Instanz 6 bleibt `UNDECIDED`. Der Ausschluss hängt also an der Rangforderung 20, und der Test ist nicht leer.
- **G3 (Beschleunigung entfernt).** `prune.inc` wird geleert. Ergebnis: alle sechs `full`, 3 min 1 s, 11 238 374 Knoten. Die frühere Schranke ändert kein Urteil, nur die Knotenzahl (um etwa 1 %). Damit hängt der Ausschluss nur an `tight.inc`, dessen Logik ich in §3 nachvollzogen habe.

# Teil 2: Was sich ergibt (höchstens drei vermutete Punkte)

1. **[V] H2 bei a_Ω = 4 ohne DV §8.2.** AS' Weg für H1 (eigene Instanzen ab den Spalten, gemeinsame Auswahl, zweite Ausgaberelation) lässt sich auf die 36 injektiven Bahnen übertragen. Dafür braucht man in `scan.py` die Abbildungsform aus OV2 statt der H1-Spalten. Dann hinge der ganze Fall j = 1 bei (2,2,1) und (2,2,2) nicht mehr an DV §8.2, sondern nur an DV §1 und an D2, CX §§3–4. Das wäre der kürzeste Weg, einen der vier offenen Eingänge für 14.8 in (V-h) überflüssig zu machen.
2. **[V] Gegenlesung von DV §1 und §3.3 vor DV §2.** In AS hängen alle drei Lagen an DV §1 (ε = 0, b ≥ 23), H3 dazu an DV §3.3. Diese beiden Abschnitte sind kurz und reine Prosa. DV §2 (Vollständigkeit der Masken) ist rechnerisch und betrifft nur h = 7. Eine Gegenlesung von DV §§1, 3 würde mehr Last tragen als eine von DV §2.
3. **[V] Der Normalenrang als Brücke.** l = 18 − dim Ker κ (P1) übersetzt OV1 §1 (Kreuzkern) direkt in die Register der älteren Kette. Damit lässt sich in beiden Richtungen prüfen, ob eine Aufzählung vollständig ist: mein OV2-Register gegen DV §8.2 (hier getan, §5) und OV1 §3 (Kerngerade) gegen die 11 Bahnen mit l = 17. Den zweiten Abgleich habe ich nicht gerechnet.

## 8. Eigene Rechnung, Verbrauch, Offenlegung

**Skript zu §5** (im Scratch, nicht im Repo; Python 3, nur Standardbibliothek). Es lädt `key`, `trans` und `gl` aus `chatgpt-14-8-d-eins/linear/orbits.py` (ohne dessen Hauptteil) und `relation_coeff`, `r4`, `evalT`, `rank` aus `search.py` derselben Stelle.

```python
# conv: OV2 map form (block b, bits 4i+k) -> DE table (relation k, bit 6i+j)
def conv(maps):            # maps = [h1, h2, y1, ..., yr]
    rel = [0] * 4
    for b, m in enumerate(maps):
        j = 4 + b if b < 2 else b - 2      # h1 -> G0 (bit 4), h2 -> G1 (bit 5)
        for i in range(3):
            img = (m >> (4 * i)) & 15
            for k in range(4):
                if img >> k & 1:
                    rel[k] |= 1 << (6 * i + j)
    return tuple(rel)
canon = lambda T: min({key(trans(T, a, b)) for a in gl(3) for b in gl(2)})
# register: canon of every row of h6-filter.tsv (564 rows -> 47 orbits)
# B* = 36 - sum_p rank T(p) + rank span_p T(p)   (DE section 3)
```

Ergebnisse: 47 Registerbahnen, identisch mit den 47 Zeilen von `h6-u1-punktpreis.tsv`. Für E6 ergibt `conv` genau (81,1024,8226,131072).

Verbrauch: eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke: `run.sh` 6 Minuten, Gegenproben etwa 11 Minuten (Basissuche, drei Varianten), Zuordnungsskript unter einer Minute. Gelesen: `CLAUDE.md`, Gliederung von `PROTOKOLL.md`, Anfang von `STATUS.md`, Ende von `LOG.md`, der Auftrag, AS mit Ordner, OV1, OV2, D §0, DE §§0–8, DV §§0–5 und §8, CX §§1–6, D2 und KO (Kopf und Ergebnistafeln), GT, GZ, GA (Urteile), A2W (Kopf, §3). Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
