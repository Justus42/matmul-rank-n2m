# S7-02: Der Restfall für ⟨3,2,12⟩ bei Länge 58

> **Hinweis vorab.** Erkundung nach Protokoll 0.9, Abschnitt 3, Stufe 7, Frage 2. Diese Datei setzt keinen Status und enthält kein Prüfurteil. Nichts hier ist bewiesen. Was in Abschnitt 4 und 5 als „hergeleitet“ steht, ist eine Rechnung von Hand in diesem Auftrag, ungeprüft; nach den Statuswörtern höchstens **vermutet**. Den Status setzt nur der Orchestrator. Nichts davon ist öffentlich als Ergebnis zu bezeichnen.

- Auftrag: S7-02, Stufe 7, Runde 1. Einer von zwei unabhängigen Subagenten für Frage 2.
- Grundlage: `main` bei d2b1757. Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 2, 3, 5), `STATUS.md`, `LOG.md`, `lean/prosa/s6_327_bauplan.md` (ganz), `lean/prosa/s5_327_kette.md` (Abschnitt 1.2 bis 1.4, K-12 bis K-37), Kopf von `lean/YangBounds/K327SatzGM.lean`, Satzköpfe in `lean/YangBounds/YangN3.lean` und `YangN3Teil3.lean`, `verfahren/README.md` (Format). Nach der eigenen Rechnung zu Abschnitt 2 und 4.1 zum Abgleich gelesen: `versuche/s4-blind-r4.md` (Pflicht nach `CLAUDE.md` Regel 7; einzige Datei in `versuche/`, die den Gleichheitsfall behandelt).
- Nicht gelesen: keine Datei, kein Zweig und kein Pull Request eines anderen Auftrags der Stufe 7, nichts unter `erkundung/s7-*` außer `erkundung/s7-02/`. Keine Abstimmung mit anderen Threads. `archiv/` nicht gelesen.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen. Eingeblendet war der Index des Projektgedächtnisses; er enthält nichts zum Inhalt dieser Rechnung.
- Zeiten: aus den Git-Zeitstempeln des Zweigs `claude/project-thread-l4mhml`.

Kennzeichnung: **[gerechnet]** = Ausgabe eines Programms unter `erkundung/s7-02/`; **[abgelesen]** = aus Kette oder Bauplan übernommen; **[hergeleitet]** = eigene Rechnung von Hand in diesem Auftrag, ungeprüft; **[Vermutung]** = nicht belegt.

---

## 0. Antwort in vier Sätzen

1. Der Restfall für m = 12, r = 58 ist eindeutig: dim Q = 10, rk L = 10, rk H = 6, dim N = 6, Δ = 2, dim Ŝ = 4, dazu dim K′ = 22, dim J³_0 = 14 **[gerechnet, hergeleitet]**.
2. Der Beweisweg von 3×2×7 bricht zuerst bei **G-05 (`vector_w`, Glied K-23)**: Wegen dim Ŝ = 4 statt 1 gibt es keinen bis auf einen Faktor eindeutigen Vektor w, und f_0(N) = w·P_1 ist falsch (dim f_0(N) = 6, dim w·P_1 = 3). G-01 bis G-04 tragen mit geänderten Zahlen.
3. Ein Ersatz ist sichtbar: Statt w nimmt man den Raum 𝒲 := f_0(Ŝ) (dim 4); dann gilt f_0(N) = 𝒲 + a_1·𝒲 + a_2·𝒲. Die Fallunterscheidung nach e (G-10 bis G-14) trägt nicht (e läge in {2, …, 6}), wird aber durch eine Koszul-Zählung über J ersetzt, die dim K″ = 36 und (KS) ohne Fallunterscheidung liefert. G-19 trägt nur abgeschwächt, G-21 trägt für jedes w ∈ 𝒲 **[hergeleitet]**.
4. Nach dieser Rechnung führt der so geänderte Kern auch für m = 12, r = 58 auf einen Widerspruch; ich habe keine Stelle gefunden, an der der geänderte Weg nicht weitergeht **[Vermutung, ungeprüft]**. Das muss ein Prüfer Schritt für Schritt nachlesen, bevor irgendetwas daraus folgt.

---

## 1. Rahmen und Bezeichnungen

Alle Bezeichnungen wie in der Kette, Abschnitte 1.2 und 1.4, mit 7 → m und 34 → r **[abgelesen]**. Insbesondere: U = {x ∈ K^{2×m} : Zeile 0 von x ist 0}, dim U = m; K′ = ker W, dim K′ = r − 3m (T3); J = f_0(U), dim J = m; Q = K′/J, dim Q = r − 4m; L, H, N, Δ = 2 rk H − rk L, Ŝ wie in Kette 1.2. Lage (L) wie im Bauplan 1.2, mit ⟨3,2,m⟩ und Länge r statt ⟨3,2,7⟩ und 34: (SC), (SN2), (FE).

Yangs Schranke für m = 12: ⌈(24·12 + 2)/5⌉ = ⌈290/5⌉ = 58. Die Schranke geht ohne Rest auf; r = 58 ist der Gleichheitsfall. Allgemein für m ≡ 2 mod 5: r = (24m + 2)/5 **[gerechnet]**.

Allgemein gelten für den Gleichheitsfall die Formeln (für m = 7 und m = 12 nachgerechnet, allgemein **[hergeleitet]**):

| Größe | allgemein | m = 7, r = 34 | m = 12, r = 58 |
|---|---|---|---|
| dim K′ = r − 3m | (9m + 2)/5 | 13 | 22 |
| dim Q = r − 4m | (4m + 2)/5 | 6 | 10 |
| rk L | = dim Q | 6 | 10 |
| rk H = m − dim N | (2m + 6)/5 | 4 | 6 |
| dim N | 3(m − 2)/5 | 3 | 6 |
| Δ | 2 | 2 | 2 |
| dim Ŝ | (3m − 16)/5 | 1 | 4 |
| dim J³_0 = 6m − r | (6m − 2)/5 | 8 | 14 |
| dim K″ | 3m | 21 | 36 |
| \|Y\| = 2·dim K′ | (18m + 4)/5 | 26 | 44 |
| \|Ω\| = 6m − r | (6m − 2)/5 | 8 | 14 |

Die letzten drei Zeilen gelten erst nach dem Ersatz in Abschnitt 4.

---

## 2. Der Restfall (Gegenstück zu G-01)

**Rechnung von Hand [hergeleitet], Schritt für Schritt wie K-19.** dim Q = 58 − 48 = 10 (K-14 (i)). (G): 2·12 + rk H ≤ rk L + 2·10, also

  rk H ≤ rk L − 4.  (1)

Mit rk L ≤ dim Q = 10 folgt rk H ≤ 6, also dim N = 12 − rk H ≥ 6 ≥ 2. K-17 gibt Δ ≥ 2, also

  rk L + 2 ≤ 2·rk H.  (2)

Aus (1) und (2): rk L + 2 ≤ 2·rk H ≤ 2·rk L − 8, also rk L ≥ 10, also rk L = 10. Dann rk H ≤ 6 nach (1) und rk H ≥ 6 nach (2), also rk H = 6, dim N = 6, Δ = 2·6 − 10 = 2. K-16 gibt dim Ŝ ≥ 6 − 2 = 4, also Ŝ ≠ 0, und K-13 für X = Ŝ gibt dim Ŝ + 2 ≤ dim f_0(N) = 6. Also **dim Ŝ = 4**.

**Ergebnis:** (dim Q, rk L, rk H, dim N, Δ, dim Ŝ) = **(10, 10, 6, 6, 2, 4)**.

**Rechnung zur Kontrolle [gerechnet].** `erkundung/s7-02/restfall.py` (Python 3, nur ganze Zahlen, ohne Abhängigkeiten, SHA-256 `235aac382efd33b6cddc6c929b7245f5caefe76463bb6d46d6ec0e0af11bced8`) zählt alle ganzzahligen Tupel (rk L, rk H, dim N, Δ, dim Ŝ) ab, die (G), rk L ≤ dim Q, K-16, K-17 und „Ŝ ≠ 0 ⇒ dim Ŝ + 2 ≤ dim N“ erfüllen. Aufruf `python3 erkundung/s7-02/restfall.py`, Laufzeit unter 1 Sekunde, Ausgabe vollständig in `erkundung/s7-02/restfall-ausgabe.txt`. Auszug wörtlich:

```
<3,2,7> r=34: q=dim Q=6, dim K'=13, Yang bound ceil((24m+2)/5)=34
  1 residual tuple(s) (rkL, rkH, dimN, Delta, dimS):
    (6, 4, 3, 2, 1)  dimJ30=8 koszul=8 dimK''<= 21 dimK''>= 21  => dimK''=21, |Y|=26, |Omega|=8
<3,2,12> r=57: q=dim Q=9, dim K'=21, Yang bound ceil((24m+2)/5)=58
  0 residual tuple(s) (rkL, rkH, dimN, Delta, dimS):
<3,2,12> r=58: q=dim Q=10, dim K'=22, Yang bound ceil((24m+2)/5)=58
  1 residual tuple(s) (rkL, rkH, dimN, Delta, dimS):
    (10, 6, 6, 2, 4)  dimJ30=14 koszul=14 dimK''<= 36 dimK''>= 36  => dimK''=36, |Y|=44, |Omega|=14
```

Die Zeile für m = 7 stimmt mit K-19 überein (Gegenprobe des Programms). r = 57 hat keinen Restfall (Yangs Schranke). Für m = 17, 22, …, 62 findet das Programm ebenfalls genau ein Tupel, mit den Formeln aus Abschnitt 1. Die Spalten rechts vom Tupel benutzen die Zählung aus Abschnitt 4.3 und gelten nur unter deren Herleitung.

**Abgleich.** `versuche/s4-blind-r4.md`, Abschnitt 2.2 („Satz A“, dort behauptet) hat dieselben Formeln für den Gleichheitsfall, dort mit n = dim N und Σ = Ŝ, einschließlich f_0(N) = f_0(Ŝ) + f_1(Ŝ) + f_2(Ŝ) für m ≥ 12. Ich habe die Datei erst nach meiner Rechnung gelesen.

**Nebenbei (K-20, nicht im kurzen Weg) [hergeleitet]:** rk H ≥ ρ und rk L ≤ 2ρ geben 5 ≤ ρ ≤ 6; ρ = 5 hieße rk L = 2ρ, und K-20 (b) gäbe ρ = m = 12. Also ρ = 6 über einem algebraisch abgeschlossenen Körper.

---

## 3. Die Glieder G-01 bis G-27 der Reihe nach

Reihenfolge wie der Beweis sie braucht (Bauplan 3.6). „trägt“ heißt: Aussage und Beweis aus der Kette gehen mit den Zahlen aus Abschnitt 1 wörtlich durch. „bricht“ heißt: die Aussage ist für m = 12, r = 58 falsch oder ihr Beweis geht nicht mehr. Alle Einträge **[hergeleitet]**, soweit nicht anders vermerkt.

| Nr. | Glied | m = 12, r = 58 | Begründung |
|---|---|---|---|
| G-01 | K-19 | trägt mit (10, 10, 6, 6, 2, 4) | Abschnitt 2 |
| G-02 | K-12, K-33 (i) | trägt wörtlich | hängt nicht an m, r |
| G-03 | K-21 | trägt mit dim K′ = 22, dim f_0(N) = 6, dim f_0(Ŝ) = 4 | (b) braucht nur rk L = dim Q, (c), (d) nur die Definitionen |
| G-04 | K-22 | trägt wörtlich (36 Vektoren b_i·q_k, K^58 = K′ ⊕ span) | Brent-Gleichungen, dim K′ = r − 3m |
| **G-05** | **K-23** | **bricht zuerst** | siehe 3.1 |
| G-06 | K-24 | trägt: K^58 = K″ + b_0·K′, dim K″ ≥ 58 − 22 = 36 | allgemein |
| G-07 | K-25 | trägt: dim J³_0 = 36 − 22 = 14, Θ injektiv, Θ(J³_0) ∩ K′ = 0 | braucht K′ = J + a_1J + a_2J (G-03) und (D) |
| G-08 | K-26 | trägt wörtlich | allgemein |
| G-09 | K-27 | Voraussetzungen „IsW w“ und (KS) mit einem w brechen | Ersatz 4.2, 4.3 |
| G-10, G-11 | K-28, K-29 (e = 3) | brechen | e := dim(𝒲·P_2) − 6 liegt nur in {2, …, 6}; die Zerlegungen K′ = w·P_3 ⊕ u·P_1 usw. sind nicht mehr bestimmt |
| G-12, G-13 | K-30, K-31 (e = 2) | brechen | ebenso |
| G-14 | K-3 | trägt (hängt nicht an m) | wird nach 4.3 nicht mehr gebraucht |
| G-15, G-16 | K-2, K-6 | tragen wörtlich | für beliebiges r formuliert |
| G-17 | K-35 (GM) | Zusammensetzung bricht mit G-05, G-11, G-13 | Ersatz 4.3, 4.4: dim K″ = 36, 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (𝒲·P_2)³ |
| G-18 | K-35 (G0) bis (G3) | trägt nach Ersatz mit \|Y\| = 44, \|Ω\| = 14, Σ_{T_ξ ⊆ Y} d_ξ = 22 | 4.5 |
| G-19 | K-35 (G4) | bricht im Wortlaut | Ersatz 4.6, schwächer |
| G-20 | K-36 | trägt mit dim K″\|_Y = 22 | 4.7 |
| G-21 | K-37 | trägt für jedes w ∈ 𝒲 | 4.8 |
| G-22 | Kern | folgt aus den Ersatzaussagen | 4.9 |
| G-23 bis G-26 | Rahmen | tragen wörtlich | im Bauplan schon für ⟨3,2,m⟩ und Länge r formuliert **[abgelesen]** |
| G-27 | K-18 (c) | trägt | `YangN3.yang_n3_infinite` gilt für jedes m ≥ 2 (`24 * m + 2 ≤ 5 * r`) **[abgelesen]**; Streichen einer Nullform gäbe Länge 57 < 58 |
| G-28 bis G-30 | Rahmen, Endsatz | tragen mit 58 statt 34 | Zusammensetzung |
| G-31, G-32 | obere Schranke | entfallen | für m = 12 liegt kein Verfahren der Länge 59 im Repo; Hopcroft-Kerr gibt 60 |

### 3.1 Wo G-05 bricht

G-05 sagt für jedes w mit `IsW alg w` (w = f_0(v), v ∈ Ŝ, v ≠ 0):

1. w ∈ J, w ≠ 0: **trägt**.
2. **f_0(N) = w·P_1: falsch.** dim w·P_1 = 3 (nach (SN2) sind w, a_1·w, a_2·w unabhängig), dim f_0(N) = 6. Es gilt nur w·P_1 ⊊ f_0(N).
3. dim w·P_1 = 3: trägt.
4. w·P_2 ⊆ J, w·P_3 ⊆ K′: **trägt**, weil w·P_1 ⊆ f_0(N) (Definition von Ŝ) und a_i·f_0(N) ⊆ J.
5. dim w·P_2 ∈ {5, 6}: trägt (K-13 für X := f_0^{−1}(w·P_1), dim 3).
6. **w′ = c·w für je zwei solche w: falsch**, weil dim Ŝ = 4.

Die erste Zählung, die nicht mehr aufgeht, ist also dim f_0(N) = dim w·P_1, das heißt 3 = 3 bei m = 7 gegen 6 ≠ 3 bei m = 12. Die Ursache ist dim Ŝ = (3m − 16)/5, das nur für m = 7 gleich 1 ist.

---

## 4. Der sichtbare Ersatz [hergeleitet, ungeprüft]

In 4.1 bis 4.9 gilt Lage (L) für ⟨3,2,12⟩ und Länge 58 über einem beliebigen Körper K. Alle Schritte benutzen nur Glieder aus Abschnitt 3, die „trägt“ haben, und lineare Algebra.

### 4.1 Ersatz für K-23: der Raum 𝒲

Setze **𝒲 := f_0(Ŝ)**, dim 𝒲 = 4, und 𝒲·P_d := Σ_{w ∈ 𝒲} w·P_d. Dann:

- (b′) **f_0(N) = 𝒲·P_1 = 𝒲 + a_1·𝒲 + a_2·𝒲.** Denn „⊆“ ist die Definition von Ŝ (G-03 (d)), und K-13 für X = Ŝ gibt dim 𝒲·P_1 ≥ 4 + 2 = 6 = dim f_0(N).
- (c′) 𝒲·P_2 = f_0(N)·P_1 ⊆ J und 𝒲·P_3 ⊆ K′. Für jedes einzelne w ∈ 𝒲 ist w·P_2 ⊆ J.
- (e′) dim 𝒲·P_2 liegt in {8, …, 12} (K-13 für X = N gibt ≥ 8, J hat Dimension 12). Mehr ist ohne weitere Mittel nicht zu sagen.

Für m = 7 ist 𝒲 = K·w, und (b′) ist K-23 (b).

### 4.2 Ersatz für (KS): Koszul-Elemente aus f_0(N)

Für h = (h_01, h_02, h_12) ∈ J³ sei

  κ(h) := (a_1·h_01 + a_2·h_02, −h_01 + a_2·h_12, −h_02 − a_1·h_12).

Es ist j_0 + a_1·j_1 + a_2·j_2 = 0 für (j_0, j_1, j_2) = κ(h) (Ausmultiplizieren).

- Für h ∈ f_0(N)³ liegt κ(h) in J³ (weil a_i·f_0(N) ⊆ J), also in J³_0.
- Kern von κ auf f_0(N)³: κ(h) = 0 heißt h_01 = a_2·h_12, h_02 = −a_1·h_12, und dann ist die erste Komponente von selbst 0. Also ist der Kern {(a_2·g, −a_1·g, g) : g ∈ f_0(N), a_1·g, a_2·g ∈ f_0(N)} ≅ f_0(Ŝ) = 𝒲, Dimension 4.
- dim κ(f_0(N)³) = 3·6 − 4 = 14 = dim J³_0.

Also **J³_0 = κ(f_0(N)³)**. Das ist (KS) in der Form: j_i = Σ_k a_k·h_{ik} mit h_{ik} = −h_{ki} ∈ f_0(N) = 𝒲·P_1, h_{ii} = 0. Für m = 7 ist das K-27 (KS) mit h_{ik} = w·ψ_{ik}. Allgemein im Gleichheitsfall: 3·dim N − dim Ŝ = (6m − 2)/5 = 6m − r, die Zählung geht für jedes m ≡ 2 mod 5, m ≥ 7, auf.

Weiter ist Θ(κ(h)) = −c_1·h_01 − c_2·h_02 − ω_12·h_12 (Ausmultiplizieren mit b_i = c_i + a_i·b_0; ω_12 = a_1·b_2 − a_2·b_1 = a_1·c_2 − a_2·c_1). Nach K-26 liegt jeder Summand in K″. Also **Θ(J³_0) ⊆ K″**.

### 4.3 Ersatz für K-28 bis K-31: dim K″ = 36 ohne Fallunterscheidung

Sei σ : K′³ → K^58, (x_0, x_1, x_2) ↦ x_0 + a_1·x_1 + a_2·x_2. Ihr Bild ist K″. Dieselbe Formel κ wie in 4.2, jetzt auf ganz J³:

- κ(J³) ⊆ K′³, weil J ⊆ K′ und a_i·J ⊆ K′ (G-04 (A)).
- σ ∘ κ = 0 (dieselbe Rechnung wie in 4.2).
- Kern von κ auf J³: {(a_2·g, −a_1·g, g) : g ∈ J, a_1·g, a_2·g ∈ J} ≅ f_0(N) (G-03 (c)), Dimension 6.

Also dim ker σ ≥ dim κ(J³) = 36 − 6 = 30 und

  **dim K″ ≤ 3·22 − 30 = 36.**

Mit G-06 (dim K″ ≥ 36) folgt **dim K″ = 36** und K^58 = K″ ⊕ b_0·K′ mit dim b_0·K′ = 22.

Allgemein: dim K″ ≤ 3·dim K′ − 3m + dim N für jedes skalierte Verfahren. Im Gleichheitsfall ist die rechte Seite 3r − 12m + 3(m − 2)/5 = 3m, gleich der unteren Schranke aus K-24. Für m = 7 gibt das dim K″ ≤ 39 − 21 + 3 = 21 ohne K-28 bis K-31 und ohne K-3. Diese Abkürzung des Wegs von 3×2×7 ist selbst ungeprüft.

### 4.4 Ersatz für K-27 und K-35 (GM)

Aus 4.2 und 4.3: K′ ⊕ Θ(J³_0) ⊆ K″ (direkt nach G-07), Dimension 22 + 14 = 36 = dim K″. Also **K″ = K′ ⊕ Θ(J³_0)**. 𝒜-Modul: a_l·K′ ⊆ K″ nach Definition, und a_l·Θ(κ(h)) = −Σ ω_{ik}·(a_l·h_{ik}) mit a_l·h_{ik} ∈ a_l·f_0(N) ⊆ J, also in K″ nach K-26. Weiter J³_0 ⊆ (𝒲·P_2)³ und K^58 = K″ + b_0·K′.

### 4.5 K-35 (G0) bis (G3)

Der Beweis von (G0) bis (G3) (Kette K-35, Schritte 1 bis 4) benutzt nur (FE), K-33 (i), K-6, (GM) und Θ(j) = c_1·j_1 + c_2·j_2 auf J³_0 (G-07). Mit den neuen Zahlen: Σ_ξ d_ξ = 36; 58 − 36 = 22 = Σ_{T_ξ ⊆ Y} (|T_ξ| − d_ξ) ≤ |Y|/2, also |Y| ≥ 44, |Ω| ≤ 14; Θ(J³_0) ⊆ K^Ω mit dim 14, also |Ω| ≥ 14. Ergebnis: **|Y| = 44, |Ω| = 14**, |T_ξ| = 2·d_ξ auf jeder Faser in Y, Σ_{T_ξ ⊆ Y} d_ξ = 22, K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.

Zum Vergleich mit der Beobachtung im Protokoll (Verfahren der Länge 5m mit 4m Formen vom Rang 1 und m vom Rang 2): Bei m = 12 hätte ein Verfahren der Länge 60 mit diesem Profil 48 und 12. In Lage (L) bei Länge 58 wären es zwingend 44 und 14.

### 4.6 Ersatz für K-35 (G4)

Der Beweis von (G4) in der Kette (Schritt 5) gibt hier nur: Θ(J³_0) ⊆ 𝒜·f_0(N) = 𝒜·𝒲, also K^{T_ξ} ⊆ span{χ_ξ·w : w ∈ 𝒲} für jede Faser in Ω, also |T_ξ| ≤ 4. **Dass jede Faser in Ω nur einen Index hat, folgt so nicht**, und „w(z) ≠ 0“ für ein festes w auch nicht. Das ist der Bruch von G-19.

Was der Kern braucht, folgt aber direkt: Für z ∈ Ω ist der Einheitsvektor e_z in K^Ω = Θ(J³_0), also e_z = Θ(κ(h)) mit h ∈ f_0(N)³. An der Stelle z: 1 = −c_1(z)·h_01(z) − c_2(z)·h_02(z) − ω_12(z)·h_12(z). Also hat ein Element von f_0(N) = 𝒲·P_1 an z einen Wert ≠ 0. Wegen (w·g)(z) = w(z)·g(ξ(z)) gilt:

  **(G4′) Für jedes z ∈ Ω gibt es w ∈ 𝒲 mit w(z) ≠ 0.**

### 4.7 K-36

Der Beweis (Kette K-36) benutzt K-6, K-22 und (G0), (G2), (GM), nicht w. Mit den neuen Zahlen: K″|_Y = ⊕_{T_ξ ⊆ Y} M_ξ hat Dimension 22, K^{T_ξ} = M_ξ ⊕ b_0·M_ξ wegen |T_ξ| = 2·d_ξ, τ und ν wie dort.

### 4.8 K-37 für jedes w ∈ 𝒲

Der Beweis von K-37 (Kette, Abschnitt 8) benutzt von w nur: w·G ∈ J für G ∈ P_2, also (w·G)(z) = η((w·G)|_Y) und (w·G)|_Y = G·(w|_Y). Das gilt nach 4.1 (c′) für jedes w ∈ 𝒲. Alles andere (E bijektiv wegen K′ ∩ K^Ω = 0 und dim K″|_Y = 22 = dim K′, (P_i), (Q_0), (Q_i), die Wahl von ε, die vier Werte) hängt nicht an m, r, nicht an der Eindeutigkeit von w und nicht an der Größe der Faser von z. Ich habe die vier Werte mit G ∈ {1, ℓ*, ℓ*²} ⊆ P_2 nachgerechnet. Ergebnis:

  **(G21′) Für jedes w ∈ 𝒲 und jedes z ∈ Ω ist w(z) = 0.**

### 4.9 Zusammensetzung

|Ω| = 14, also gibt es z ∈ Ω. (G4′) gibt w ∈ 𝒲 mit w(z) ≠ 0, (G21′) gibt w(z) = 0. In Lage (L) für ⟨3,2,12⟩ bei Länge 58 entsteht also nach dieser Rechnung ein Widerspruch. Der Rahmen (G-23 bis G-28) trägt nach Abschnitt 3. **[Vermutung, ungeprüft]:** Hält jeder Schritt aus Abschnitt 4, dann gibt es über keinem Körper ein Verfahren der Länge 58 für ⟨3,2,12⟩, und die Rechnung geht wörtlich für jedes m ≡ 2 mod 5 mit m ≥ 7 durch (die Zahlen in Abschnitt 1). Das ist keine Aussage dieses Auftrags, sondern eine Spur für die Einschätzung; sie braucht einen Prüfer, der Abschnitt 4 ohne diese Zusammenfassung liest, und die Gegenprobe aus Frage 3 (ein bekanntes Verfahren der Länge 58 für ⟨3,2,12⟩ würde sie widerlegen).

---

## 5. Prüfrechnung an gespeicherten Verfahren [gerechnet]

Die neuen Schritte 4.1 (b′), 4.2 und 4.3 sind allgemeine lineare Algebra für jedes skalierte Verfahren. Ein Verfahren im Gleichheitsfall gibt es nicht zum Ausprobieren, aber die Identitäten selbst lassen sich an den gespeicherten Verfahren nachrechnen. `erkundung/s7-02/linalg_check.py` (Python 3, exakte Arithmetik in GF(1000003), ohne Abhängigkeiten, SHA-256 `499ca4f439969c66d4c19b2aeac90a3315fadad668d404720876c83a9e7013e9`) liest `verfahren/3x2x{5,6,7}-r*-hk71.json`, macht einen zufälligen Basiswechsel (S, T), skaliert, prüft die Brent-Gleichungen des Ergebnisses und rechnet dann die Dimensionen und Inklusionen nach. Aufruf `python3 erkundung/s7-02/linalg_check.py` (Saat 20261129, je 3 Basiswechsel), Laufzeit unter 1 Sekunde, Ausgabe in `erkundung/s7-02/linalg_check-ausgabe.txt`. Für alle neun Läufe:

- κ(J³) ⊆ K′³ und σ(κ(J³)) = 0; dim κ(J³) = 3m − dim f_0(N) (14, 18, 20).
- κ(f_0(N)³) ⊆ J³_0, dim κ(f_0(N)³) = 3·dim f_0(N) − dim f_0(Ŝ), Θ(κ(f_0(N)³)) ⊆ K″.
- dim K″ ≤ 3·dim K′ − 3m + dim f_0(N) (15 ≤ 16, 18 ≤ 18, 21 ≤ 22) und dim K″ ≥ r − dim K′.
- Profil der Formen: 20/5, 24/6, 28/7 (Rang 1/Rang 2), wie im Protokoll beobachtet.

Diese Verfahren liegen nicht im Gleichheitsfall (dort ist dim f_0(N) ∈ {0, 1}, dim Ŝ = 0). Die Rechnung belegt nur, dass die allgemeinen Identitäten in 4.2 und 4.3 an echten Daten stimmen, nicht die Folgerungen für m = 12.

---

## 6. Was offen bleibt

- Abschnitt 4 ist eine Rechnung von Hand ohne Prüfung. Besonders nachzulesen: 4.3 (die Koszul-Zählung ersetzt K-28 bis K-31; wenn sie stimmt, ist sie auch für m = 7 eine Abkürzung, was verdächtig einfach wirkt), 4.6 und 4.8.
- Ob jede Faser in Ω einelementig ist (G-19 im Wortlaut), bleibt für m = 12 offen; der Kern braucht es nach 4.9 nicht.
- Was (e′) über 𝒲·P_2 genauer sagt, ist nicht untersucht.
- Kein Lean. Eine Lean-Fassung der Zählung in 4.3 wäre klein (Rangsatz für κ und σ) und könnte unter `erkundung/` versucht werden; das habe ich nicht getan, weil der Auftrag eine Rechnung verlangt.

## 7. Dateien

- `erkundung/s7-02-restfall-m12.md` (diese Datei)
- `erkundung/s7-02/restfall.py`, `erkundung/s7-02/restfall-ausgabe.txt`
- `erkundung/s7-02/linalg_check.py`, `erkundung/s7-02/linalg_check-ausgabe.txt`
