Außerhalb der Stufen, ungeprüft, kein Status.

# 13.3, π′ = 4: Fables Gleichheitsfälle (Schritt S2)

**Autor:** Claude Code (Opus 5.5). **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-opus-13-3-gleichheitsfaelle.md` (Auftragsnummer `opus-13-3-gleichheitsfaelle`).

**Lesestand:** `e8e666b` auf `main`.

**Belegarten.** *hergeleitet*: eigene Herleitung in diesem Text. *nachgerechnet*: mit einem Programm aus `opus-13-3-gleichheitsfaelle/` gerechnet. *übernommen (Quelle)*: aus der genannten Datei, nicht nachgeprüft. *vermutet*: nicht belegt. Eine Kennzeichnung gilt bis zur nächsten. Nichts hier ist gegengelesen.

---

## Kurzantwort

**Der Auftrag ist nicht ganz erfüllt.** Für keinen der beiden Gleichheitsfälle habe ich gezeigt, dass er leer ist.

1. **Klassen 8 bis 10 mit ŵ_c = 8.** Hier ist β = (5, 8, 8), die Achterfarbe c ist straff, und b ist die andere Achterfarbe. Ich arbeite unter einer Normalform **(NF)**, die ich nicht herleiten konnte (§2, *vermutet*). Unter (NF) gilt:
   - **w_c = 8 (t_c = 0) ist leer.** Das ist hergeleitet, von Hand (§4).
   - **w_c = 7 (t_c = 1) ist leer.** Das ist nachgerechnet, mit einer vollständigen Aufzählung der Daten der Farbe c gegen hergeleitete notwendige Bedingungen (§5). Zwei unabhängige Implementierungen kommen zum selben Ergebnis.
   - **w_c = 6 (t_c = 2) bleibt offen.** Nach den Filtern bleiben sehr viele Datensätze. Bei P₁ ≠ P₂ verteilen sie sich auf 14 der 17 zulässigen Lagen der Farbe 0. Bei P₁ = P₂ sind es 6 der 11 Lagen, wenn man die SAT-Läufe hinzunimmt. Die Liste steht in §5.4.
2. **Klasse 3**, β = (5, 6, 10) mit ŵ = 9: Ich habe sie nicht bis zu einem Test gebracht (§7). Sie überlebt ganz.
3. Kein Datensatz besteht alle Tests in dem Sinn, dass daraus ein vollständiges Verfahren entsteht. Die Filter sind nur notwendige Bedingungen an die Daten einer Farbe. Ein Verfahren habe ich nicht gefunden und nicht gesucht. Die SAT-Läufe auf dem vollen Modell blieben für die nicht trivialen Konfigurationen offen (§6, `versuche/V-O133-gleichheitsfaelle-sat.md`).

Die Farbreihenfolge ist in allem frei (§3). Der Schluss braucht keine Zeilengröße des Registers.

---

## 0. Bezeichnungen

**Übernommen (`fable-13-3-rest.md` §0 bis §4, gegengelesen in `gegenlesung-fable-13-3-rest.md`).** A = F₂³, X = F₂¹³, E = A ⊗ X. D_c = B_c ⊕ ⟨P_i ⊗ r_{ic}⟩ mit dem Label λ_c, Ŵ_{P,c}, W_{P,c}, Ŵ_c, W_c. E_Y = B^E ⊕ S, Q = E/E_Y mit dim Q = 16, φ: E → Q die Projektion. Satz 1 (Klassenformel und Basis aus den 16 Ω), Satz 2 (e_c = dim((A ⊗ Ŵ_c) ∩ E_Y) − β_c), Satz 3 (R1 bis R4), Hilfssatz K, Satz U und Satz 4 samt §4.3. Dazu die Präzisierungen P1 bis P5 der Gegenlesung.

**Rollen.** Es sei a = 0 die Fünferfarbe (starr), c = 2 die Achterfarbe mit ŵ₂ = 8 und b = 1 die andere Achterfarbe. Dann ist e₂ = 3 · 8 − 8 − 16 = 0. Die Farbe c ist also straff, und ihre Breite ist w₂ ∈ {6, 7, 8} mit t₂ = 8 − w₂. β₁ = 8 gilt immer, denn β summiert sich zu 21. Das deckt die Klassen 8, 9 und 10 ab, in jeder Lage der Gleichheitsfarbe.

Bezeichnungen, die nur hier gelten:
- I = Ŵ₀ ∩ Ŵ₂.
- M_P = φ(A ⊗ Ŵ_{P,0}).
- d_P ist die Zahl der Hüllenvektoren der Farbe 0 an P. κ_P ∈ {0, 1, 2} ist die Zahl der Pakete an P.
- m_P = 2d_P + κ_P.
- n_P ist die Zahl der reinen Basisvektoren der Farbe 2 an P.
- Fall A heißt P₁ ≠ P₂, Fall B heißt P₁ = P₂.

## 1. Was aus der Gleichheit folgt

**(G1) Hergeleitet** (aus Satz 4 und §4.3, übernommen). Satz U mit (a, b, c) = (0, 1, 2) gibt 15 − dim 𝔊₁ ≤ ū₀ ≤ 5 und dim 𝔊₁ ≤ 10. Also gilt überall Gleichheit:
- id ⊗ ι ist auf D₁ injektiv, also **D₁ ∩ A ⊗ Ŵ₂ = 0**;
- ι(Ŵ₀) = Z₂, also Ŵ₀ + Ŵ₂ = X und **dim I = 7 + 8 − 13 = 2**.

**(G2) Hergeleitet.** Q = ⊕_P M_P mit dim M_P = m_P. Nach (R2) ist A ⊗ Ŵ₀ = ⊕_P A ⊗ Ŵ_{P,0}, und nach (R3) ist der Kern von φ auf A ⊗ Ŵ₀ genau B₀. Davon liegen d_P − κ_P Dimensionen im Block P. Also ist dim M_P ≤ 3d_P − (d_P − κ_P) = m_P. Weil Σ_P m_P = 14 + 2 = 16 = dim Q ist und die M_P zusammen Q erzeugen, ist die Summe direkt, mit Gleichheit in jedem Block.

**(G3) Hergeleitet** (Satz 2 mit e₂ = 0). φ induziert einen Isomorphismus (A ⊗ Ŵ₂)/B₂ → Q.

**(G4) Hergeleitet** (Satz 1 und R2). Für ein Basis-Ω ω mit ℓ₀(ω) = P ist

  [ω] = φ(P ⊗ y_ω),  y_ω = ρ₂ + Σ_i t_{0,i} r_{i2} ∈ Ŵ₂.

Nach Satz 1 ist [ω] = φ(n⁽¹⁾) mit n⁽¹⁾ = p ⊗ y + Σ t_{0,i} P_i ⊗ r_{i1}. Ferner ist p ⊗ x ≡ Σ t_{0,i} P_i ⊗ r_{i0} modulo B₀, und P_i ⊗ s_i ∈ E_Y. Also ist n⁽¹⁾ ≡ p ⊗ (x + y) + Σ t_{0,i} P_i ⊗ r_{i2}. Nach (R2) ist t_{0,i} ≠ 0 nur bei P = P_i.

**(G5) Hergeleitet** (aus G1 und Satz 1). Liegt ρ₀ eines Ω in Ŵ₂, so ist ρ₁ = 0. Denn ρ₁ = ρ₀ + ρ₂ ∈ Ŵ₂, also ℓ₁ ⊗ ρ₁ ∈ D₁ ∩ A ⊗ Ŵ₂ = 0. Dann ist [ω] = Σ_i t_{0,i} φ(P ⊗ r_{i1}).

## 2. Die Normalform (NF): vermutet

**(NF-i)** Nach Abänderung von r_{i0} um einen reinen Vektor aus W_{P_i,0} liegen r_{10} und r_{20} in Ŵ₂. Wegen dim I = 2 (G1) heißt das I = ⟨r_{10}, r_{20}⟩.

**(NF-ii)** Für jedes Basis-Ω mit ℓ₀ = P liegt seine Klasse in M_P. Gleichwertig, unter (NF-i): Kein Basis-Ω mit ℓ₀ ≠ P_i hat t_{1,i} ≠ 0.

*Gleichwertigkeit (hergeleitet).* Nach Satz 1 ist [ω] = φ(ℓ₁ ⊗ ρ₀) + Σ_i t_{1,i} φ(P_i ⊗ r_{i0}). Der erste Summand liegt in M_P, und φ(P_i ⊗ r_{i0}) ist ein Vektor ≠ 0 aus M_{P_i}. Die Summe in (G2) ist direkt, und bei P₁ = P₂ sind r_{10}, r_{20} modulo W unabhängig nach (R1).

*Zur Abänderung in (NF-i) (Skizze, nicht vollständig hergeleitet).* Ersetzt man r_{i0} durch r_{i0} + w mit P_i ⊗ w ∈ B₀, so ändern sich die beiden Paket-Y mit linker Matrix (P_i, P_i) und (P_i, 0) um Produkte mit dem reinen Pfad (P_i ⊗ w, 0, 0). Das dritte Paket-Y bleibt gleich. D₀, E_Y und das Label λ₀ bleiben gleich, denn P_i ⊗ w ∈ B₀. Dass die neuen Y zusammen mit Paaren und Ω wieder eine Basis von R bilden, habe ich nicht vollständig nachgerechnet. Ich rechne es zur Annahme (NF).

**Was fehlt.** Ich habe keine Herleitung von (NF). Es gibt zwei Ausnahmefälle:
- (a) Ein Paket i, bei dem kein Vektor aus r_{i0} + W_{P_i,0} in Ŵ₂ liegt.
- (b) Ein Basis-Ω mit ℓ₀ ≠ P_i und t_{1,i} ≠ 0.

Beide gehören zu den Überlebenden (§8). Die Programme verwenden (NF) als Annahme.

## 3. Folgerungen aus (NF)

Alle Aussagen dieses Abschnitts sind **hergeleitet**, unter (NF).

**(K1)** An jedem Punkt P liegen genau m_P Basis-Ω mit ℓ₀ = P, und ihre Klassen spannen M_P auf. Denn nach (NF-ii) liegen ihre Klassen in M_P und sind unabhängig, und die Summe der m_P ist 16.

**(K2)** Es sei Y_P der Spann der y_ω aus (G4) über die Ω mit ℓ₀ = P. Dann gilt dim Y_P = m_P und

  A ⊗ Ŵ₂ = B₂ ⊕ ⊕_P P ⊗ Y_P.

Das folgt aus (G3), (G4) und (K1).

**(K3)** m_P + n_P ≤ 8. Denn P ⊗ W_{P,2} ⊆ B₂, also Y_P ∩ W_{P,2} = 0. Basisvektoren von B₂ am selben Punkt haben unabhängige rechte Vektoren.

**(K4)** Für jede Gerade L ist Σ_{P∈L} (m_P + n_P) ≤ 16. Man projiziert A → A/L ≅ F₂. Das Bild Ŵ₂ (Dimension 8) wird von den 8 − n_L Basisvektoren von B₂ außerhalb von L und den Y_P mit P ∉ L erzeugt.

**(K5) (N1).** Für r ∈ I am Paketpunkt P_i gilt

  A ⊗ r ⊆ B₂ ⊕ P_i ⊗ Y_{P_i}.

Denn A ⊗ r ⊆ A ⊗ Ŵ_{P_i,0}, also φ(A ⊗ r) ⊆ M_{P_i} = φ(P_i ⊗ Y_{P_i}) nach (K1) und (K2), und (G3) gibt die Behauptung. Insbesondere ist (A/P_i) ⊗ r im Bild von B₂ in (A/P_i) ⊗ Ŵ₂ enthalten. Daraus folgt r ∈ W₂, und r ≠ 0 nach (R1).

**(K6)** Im Fall A sind die Bilder von A ⊗ r₁ und A ⊗ r₂ in (A ⊗ Ŵ₂)/B₂ unabhängig. Sie liegen nach (K5) in den Bildern von P₁ ⊗ Y_{P₁} und P₂ ⊗ Y_{P₂}, und diese bilden nach (K2) eine direkte Summe.

**(K7) Rado-Bedingung.** Es sei 𝒬 = (A ⊗ Ŵ₂)/B₂. V_P sei das Bild von P ⊗ Ŵ₂ und U das Bild von A ⊗ I. t_i sei die Dimension des Bildes von A ⊗ r_i (im Fall B: t₁ + t₂ = dim U). Setze m′_P = m_P, verkleinert um t_i an P = P_i. Dann gilt für jede Punktmenge T

  dim(Σ_{P∈T} V_P + U) − dim U ≥ Σ_{P∈T} m′_P.

*Beweis.* Die Bilder Ȳ_P von P ⊗ Y_P liegen in V_P, ihre Summe ist direkt, und das Bild von A ⊗ r_i liegt in Ȳ_{P_i}. Also ist U ∩ Σ_{P∈T} Ȳ_P die Summe der Bilder von A ⊗ r_i mit P_i ∈ T. Der Rest ist eine Dimensionszählung. Das ist die notwendige Richtung von Rados Satz. Nur sie wird gebraucht.

**(K8) Punktzahl an den Paketpunkten.** Im Fall A gilt d_{P_i} ≥ 2, im Fall B gilt d_P ≥ 3.

*Beweis.* Angenommen, im Fall A ist d_{P_i} = 1. Dann ist Ŵ_{P_i,0} = ⟨r_{i0}⟩ ⊆ Ŵ₂, und jedes der m_{P_i} = 3 Ω an P_i hat ρ₀ ∈ Ŵ₂. Nach (G5) liegen ihre Klassen in φ(P_i ⊗ ⟨r_{i1}⟩), einem Raum der Dimension höchstens 1. Das widerspricht ihrer Unabhängigkeit. Im Fall B ergibt d_P = 2 entsprechend sechs Klassen in einem Raum der Dimension höchstens 2.

**Farbreihenfolge (hergeleitet).** Gebraucht werden Satz 1 in allen drei Farben, (R1) bis (R4) für die Fünferfarbe und Satz U für die Reihenfolge (a, b, c). Fable formuliert und die Gegenlesung prüft das für jede Reihenfolge. Die Formel (G4) folgt für jedes Paar (a, c) wie oben, nach Umbenennung der Farben. Damit deckt die Rechnung jede Lage der Gleichheitsfarbe ab, in jeder Zeile des Registers.

## 4. w₂ = 8: leer (hergeleitet, unter NF)

Bei w₂ = 8 ist Ŵ₂ = W₂, und die rechten Vektoren v₀, …, v₇ der reinen Basis R_j ⊗ v_j von B₂ sind eine Basis von Ŵ₂. Das Bild von B₂ in (A/P) ⊗ Ŵ₂ ist dann ⊕_j ⟨R̄_j⟩ ⊗ v_j, je Koordinate höchstens eindimensional. Nach (K5) liegt (A/P₁) ⊗ r₁ darin. Hat r₁ eine Koordinate j ≠ 0, so liegt dort der zweidimensionale Raum (A/P₁) ⊗ v_j, ein Widerspruch. Also ist r₁ = 0, entgegen (R1).

## 5. w₂ = 7 und w₂ = 6: endlicher Test

### 5.1 Was aufgezählt wird

**Hergeleitet.** Die Bedingungen (K3) bis (K8) betreffen nur:
- die Daten der Farbe 2: Punkte R_j, Vektoren v_j;
- die Vektoren r_i ∈ W₂;
- die Zahlen m_P, also die Lage der fünf reinen Punkte S der Farbe 0 und der Paketpunkte.

Die Farbe 1 und die Ω gehen nicht ein. Alle Bedingungen sind unter GL(Ŵ₂) invariant.

**Normalformen.**
- **w₂ = 7.** v_j = e_j für j < 7 und v₇ = e₀ + … + e_{s−1} mit 1 ≤ s ≤ 7. Die Punkte R_j sind auf {0, …, s−1} und auf {s, …, 6} nicht fallend.
- **w₂ = 6.** v_j = e_j für j < 6, v₆ = u ≠ 0, v₇ = v ≠ 0. Die Koordinaten sind nach ihrem Typ (u_j, v_j) sortiert, und die R_j sind innerhalb eines Typs nicht fallend. Erst werden die Klassen der R_j modulo P₁ gewählt und (K5) bei P₁ getestet, dann die Punkte.
- Die Paketpunkte sind P₁ = 1, P₂ = 2 (Fall A) und P₁ = P₂ = 1 (Fall B). S läuft über die Bahnvertreter unter dem Stabilisator der Paketpunkte in GL(3, 2), mit den Bedingungen (K3), (K4) und (K8): 17 Konfigurationen im Fall A, 11 im Fall B (`configs.py`).
- Die R_j laufen über alle Punkte, ohne weitere Symmetrie.

**Prüfreihenfolge** (`enumc.c`, in Python `filt.py`):
1. (K5) an P₁ und P₂;
2. Unabhängigkeit der acht Tensoren R_j ⊗ v_j;
3. (K3) und (K4);
4. ein Vorfilter für (K7), der nicht von r abhängt;
5. (K6) und (K7) für jedes zulässige Paar (r₁, r₂).

### 5.2 Kontrollen

**Nachgerechnet** (`test_rado.py`):
- In 200 zufälligen Zerlegungen A ⊗ F₂⁸ = B₂ ⊕ ⊕ P ⊗ Y_P besteht der Rado-Test.
- In 300 zufälligen Fällen stimmt die Berechnung von (K5) mit der direkten Definition überein (Rang von A ⊗ r gegen B₂ + P ⊗ F₂⁸).
- Für w₂ = 7 liefern die Python-Fassung (`run7.py` mit `filt.py`) und die C-Fassung dieselben Zahlen.

### 5.3 w₂ = 7: leer (nachgerechnet, unter NF)

| Fall | Datensätze | nach (K5) | nach (K6) |
|---|---:|---:|---:|
| B (P₁ = P₂) | 530 628 | 0 | 0 |
| A (P₁ ≠ P₂) | 530 628 | 28 028 | 0 |

Im Fall B fällt alles schon an (K5). Im Fall A fällt alles an (K6): Die Bilder von A ⊗ r₁ und A ⊗ r₂ sind abhängig.

### 5.4 w₂ = 6: Überlebende (nachgerechnet, unter NF)

Aus `out/summary.txt` (Lauf von `run.sh`). Gezählt werden Datensätze (R_j, v_j) in der Normalform aus §5.1, nicht Bahnen. Die letzte Spalte zählt Paare aus einem Datensatz und einer Konfiguration S.

| Fall | Datensätze | nach (K5) | nach (K3), (K4) | nach (K6) | Paare mit S, die (K7) bestehen |
|---|---:|---:|---:|---:|---:|
| B (P₁ = P₂ = 1) | 11 981 088 | 11 981 088 | 8 448 000 | 8 448 000 | 49 190 400 |
| A (P₁ = 1, P₂ = 2) | 45 768 096 | 21 766 080 | 21 303 072 | 15 511 080 | 129 225 503 |

Für w₂ = 6 zählt die Spalte „Datensätze“ nur Punktmuster, deren Klassen modulo P₁ die Bedingung (K5) an P₁ schon bestehen (§5.1). Im Fall B sind deshalb die ersten beiden Spalten gleich.

**Konfigurationen S der Farbe 0 mit Überlebenden** (Punkte als Bitmasken 1 bis 7, je ein Beispiel; R = Punkte R₀…R₇, V = Vektoren v₀…v₇ als Bitmasken in F₂⁶, r = (r₁, r₂)):

Fall B, P₁ = P₂ = 1. Von 11 Konfigurationen haben 8 Überlebende:

| S | Datensätze | Beispiel |
|---|---:|---|
| (1,2,2,2,4) | 2 939 904 | R = 2,4,4,4,4,4,2,4; V = 1,2,4,8,16,32,63,63; r = 1, 62 |
| (1,2,2,3,4) | 2 939 904 | wie oben |
| (1,2,2,4,4) | 6 337 536 | R = 2,2,2,4,4,4,2,4; V wie oben; r = 7, 56 |
| (1,2,2,4,5) | 6 337 536 | wie die Zeile davor |
| (1,2,2,4,6) | 8 099 328 | wie die Zeile davor |
| (1,2,2,4,7) | 8 099 328 | wie die Zeile davor |
| (1,2,3,4,5) | 6 337 536 | wie die Zeile davor |
| (1,2,3,4,6) | 8 099 328 | wie die Zeile davor |

Ohne Überlebende: (1,2,2,2,2), (1,2,2,2,3), (1,2,2,3,3). Die SAT-Läufe aus §6 schließen bei w₂ = 6 zusätzlich (1,2,2,2,4) und (1,2,2,3,4) aus. Das gilt unter (NF) und unter der Annahme, dass `model2.py` richtig kodiert. Es bleiben im Fall B sechs Konfigurationen: (1,2,2,4,4), (1,2,2,4,5), (1,2,2,4,6), (1,2,2,4,7), (1,2,3,4,5), (1,2,3,4,6).

Fall A, P₁ = 1, P₂ = 2. Von 17 Konfigurationen haben 14 Überlebende:

| S | Datensätze | Beispiel |
|---|---:|---|
| (1,1,2,2,4) | 4 311 996 | R = 1,4,4,4,4,4,2,4; V = 1,2,4,8,16,32,63,63; r = 63, 1 |
| (1,1,2,3,4) | 4 311 996 | wie oben |
| (1,1,2,4,4) | 6 930 292 | R = 1,4,4,6,6,6,2,4; r = 63, 1 |
| (1,1,2,4,5) | 6 930 292 | wie die Zeile davor |
| (1,1,2,4,6) | 9 690 268 | R = 1,4,4,4,4,4,2,4; r = 63, 1 |
| (1,1,2,4,7) | 9 690 268 | wie die Zeile davor |
| (1,2,3,3,4) | 4 311 996 | R = 1,4,4,4,4,4,2,4; r = 63, 1 |
| (1,2,3,4,4) | 12 217 118 | R = 1,1,1,4,4,4,2,4; r = 63, 7 |
| (1,2,3,4,5) | 13 063 972 | wie die Zeile davor |
| (1,2,3,4,7) | 13 063 972 | wie die Zeile davor |
| (1,2,4,4,4) | 4 573 555 | R = 1,1,1,6,6,6,2,4; r = 63, 7 |
| (1,2,4,4,5) | 10 527 872 | wie die Zeile davor |
| (1,2,4,4,7) | 14 377 526 | R = 1,1,1,4,4,4,2,4; r = 63, 7 |
| (1,2,4,5,6) | 15 224 380 | wie die Zeile davor |

Ohne Überlebende: (1,1,2,2,3), (1,1,2,3,3), (1,2,3,3,3). Das sind genau die Konfigurationen mit allen reinen Punkten auf der Geraden {1, 2, 3}. Die SAT-Läufe aus §6 schließen sie ebenfalls aus.

**Einordnung.** Die Beispiele stammen alle aus der ersten Typverteilung der Aufzählung, u = v = (1,…,1). Dort haben zwei reine Basisvektoren der Farbe 2 denselben rechten Vektor an verschiedenen Punkten. Nach den Zwischenständen in `out/c6_*_layouts.txt` kommen auch Überlebende mit u ≠ v vor (nachgerechnet). Die Filter sehen weder die Farbe 1 noch die Ω einzeln. Nach meiner Einschätzung muss ein weiterer Schritt die Bedingung (Mb) aus `model2.py` einbeziehen, also die Projektion auf A ⊗ W₀, und die Farbe 1 mit (G5). *Vermutet:* Das wird die Zahl stark senken. Belegt ist das nicht.

## 6. SAT-Modelle (Nebenergebnis)

**Nachgerechnet.**
- `model.py` ist das exakte Modell der ganzen Basis (Paarprodukte, Paket-Y, Ω, Bedingung τ(E) ⊆ Spann). Es fand für ⟨3,2,7⟩ ein Verfahren mit 36 Produkten. `checker.py` bestätigt es unabhängig durch einen Rangtest aller Produkte (`smoke.py`, 196 s).
- `formtest.py` bestätigt an diesem Verfahren die Klassenformeln, die `model2.py` benutzt. Ausgelassen ist dabei eine Mehrdeutigkeit der Labels in der Farbe 2.
- `model2.py` ist das Modell in der Normalform (NF), mit (K5) als Zusatzbedingung. Damit waren bei w₂ ∈ {6, 7} sofort UNSAT:
  - Fall A: S = (1,1,2,2,3), (1,1,2,3,3), (1,2,3,3,3), bei w₂ = 6 und bei w₂ = 7;
  - Fall B: S = (1,2,2,2,2), (1,2,2,2,3), (1,2,2,3,3), bei w₂ = 6 und bei w₂ = 7, dazu bei w₂ = 6 auch (1,2,2,2,4) und (1,2,2,3,4).

  Darunter sind alle zulässigen S, deren fünf reine Punkte auf einer Geraden liegen.
- Die übrigen Läufe blieben bei 100 s offen, w₂ = 8 bei 240 s. Im Fall A kamen die Konfigurationen 12 bis 16 nicht mehr an die Reihe, weil ich den Block beendet habe.

Warum das nicht trägt, steht in `versuche/V-O133-gleichheitsfaelle-sat.md`.

## 7. Klasse 3: nicht bearbeitet

**Hergeleitet** (wie G1). Bei β = (5, 6, 10) mit ŵ_c = 9 in der Zehnerfarbe ist z_c = 4, und die Gleichheit in Satz U gibt Ŵ_a + Ŵ_c = X. Also ist **dim I = 7 + 9 − 13 = 3**.

Das ist mehr als die zwei Paketvektoren. Das Gegenstück zu (NF-i) ist also unmöglich: In I liegt ein Vektor, der kein abgeänderter Paketvektor ist. Ferner ist e_c = 1, also (A ⊗ Ŵ_c) ∩ E_Y = B_c ⊕ ⟨ξ⟩ mit einem Zusatzvektor ξ. (K2) und (K5) gelten dann nur modulo ⟨ξ⟩.

Eine Normalform dafür habe ich nicht aufgestellt. **Klasse 3 überlebt ganz.**

## 8. Überlebende, genau

1. Klasse 3, in jeder Zeile und Farbreihenfolge.
2. Klassen 8 bis 10 mit ŵ_c = 8:
   - alle Konfigurationen, die (NF) verletzen (§2, Fälle (a) und (b));
   - unter (NF) die Datensätze mit w_c = 6 aus §5.4.

   Ein solcher Datensatz ist nur ein Kandidat für die Daten der Farbe c. Ob er sich zu einem Verfahren ergänzen lässt, ist offen.

## 9. Programme und Rechenblöcke

Alle Programme liegen unter `opus-13-3-gleichheitsfaelle/`. `bash run.sh` wiederholt §5 vollständig. Auf vier Kernen dauerte das 13 Minuten. `bash run.sh sat` wiederholt zusätzlich §6. Die Ausgaben des letzten Laufs liegen unter `out/`.

| Datei | Inhalt |
|---|---|
| `configs.py` | Farbe-0-Konfigurationen, Zahlen m_P, Filter (K3), (K4), (K8) |
| `filt.py`, `run7.py` | Filter aus §3 in Python; w₂ = 7 |
| `enumc.c` | dieselben Filter in C; w₂ = 6 und 7 |
| `slist.py`, `collect.py` | Eingabe und Zusammenfassung für `enumc.c` |
| `test_rado.py` | Kontrollen aus §5.2 |
| `model.py`, `smoke.py`, `checker.py`, `formtest.py`, `run_case.py` | volles SAT-Modell und unabhängiger Rangtest |
| `model2.py`, `run2.py` | SAT-Modell in der Normalform |

**Rechenblöcke** (je höchstens 30 Minuten):

1. `smoke.py` (⟨3,2,7⟩), 196 s.
2. `smoke.py` mit 14 Ω (bei 110 s abgebrochen) und `formtest.py`.
3. `run_case.py` mit `model.py`, Konfiguration 0, nach etwa fünf Minuten abgebrochen.
4. `run2.py` ohne (K5), w₂ = 8, 110 s.
5. `run2.py` mit (K5), vier Läufe zu 240 s.
6. `run2.py` mit (K5), alle zulässigen Konfigurationen, w₂ = 6 und 7, 100 s je Lauf, nach etwa zehn Minuten beendet.
7. Aufzählung:
   - `run7.py` (w₂ = 7, beide Fälle);
   - ein Python-Lauf für w₂ = 6, abgebrochen, weil zu langsam;
   - eine erste C-Fassung, abgebrochen;
   - kurze Zeitmessungen.
8. `run.sh` vollständig.

**Verbrauch:**
- eine Sitzung, keine Subagenten, keine Fremdmodell-Anfragen;
- Dauer der Sitzung etwa zwei Stunden;
- Werkzeuge: pycryptosat und python-sat (mit pip installiert), gcc.

**Offenlegung.** Aus dem Projektgedächtnis war nichts eingeblendet.
