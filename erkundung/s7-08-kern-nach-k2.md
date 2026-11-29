# S7-08: Der geänderte Kern nach K″ für ⟨3,2,12⟩ bei Länge 58

> **Hinweis vorab.** Erkundung nach Protokoll 0.9, Abschnitt 3, Stufe 7. Diese Datei setzt keinen Status und enthält kein Prüfurteil. Nichts hier ist bewiesen; was als Herleitung dasteht, ist eine Rechnung von Hand in diesem Auftrag, ungeprüft, nach den Statuswörtern höchstens **vermutet**. Kein Beweisangriff, keine Suche nach Verfahren. Den Status setzt nur der Orchestrator. Nichts davon ist öffentlich als Ergebnis zu bezeichnen.

- Auftrag: S7-08, Stufe 7, Runde 2. Beginn und Ende stehen in den Git-Zeitstempeln des Zweigs `claude/project-thread-eub29c` (Basis `main` bei f225272).
- Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitt 3, Stufe 7 im Wortlaut), `STATUS.md`, `LOG.md`, `erkundung/s7-01-uebertragbarkeit.md`, `erkundung/s7-02-restfall-m12.md`, `erkundung/s7-03-restfall-m12.md`, `lean/prosa/s6_327_bauplan.md` (ganz), aus `lean/prosa/s5_327_kette.md` die Abschnitte 1.1 bis 1.4, K-6, K-13 bis K-17, K-21 bis K-27, K-35 bis K-37, Kopf und Anfang des Beweises von `lean/YangBounds/K327Local.lean`, die Satzköpfe in `K327SatzG.lean`, `K327SatzG4.lean`, `K327Operators.lean`. Aus `erkundung/s7-04-gegenprobe.md` nur die Zeile zu m = 12 (Abschnitt 3, Tabelle). Nach Regel 7 `versuche/s4-blind-r4.md` (die einzige Datei dort zum Gleichheitsfall); sie behandelt diesen Weg nicht.
- Nicht gelesen: Zweige, Pull Requests und Dateien von S7-05 bis S7-07; `archiv/`.
- Keine Subagenten, kein Fremdmodell, kein Kontakt nach außen, kein Lean (auf der Maschine ist kein Lean installiert; versucht habe ich nichts, gesperrte Domains sind mir daher nicht bekannt). Eingeblendet war der Index des Projektgedächtnisses; er enthält nichts zum Inhalt dieser Rechnung.
- Drei Hilfsrechnungen unter `erkundung/s7-08/` (Abschnitt 8), zusammen etwa 2 Sekunden.

**Kennzeichen:** **[A]** abgelesen aus Bauplan, Kette, Lean oder einem Bericht der Runde 1; **[R]** gerechnet mit einem Programm aus `erkundung/s7-08/`; **[H]** eigene Herleitung von Hand, ungeprüft; **[V]** Vermutung.

---

## 1. Antwort in Kürze

1. **Unter der Annahme dim K″ ≤ 36 geht der Weg von K″ bis zum Widerspruch für m = 12, r = 58 Glied für Glied durch** [H]. Ich habe keine Stelle gefunden, an der er bricht. Die Annahme wird genau einmal gebraucht, in G-17 (aus „K′ ⊕ Θ(J³_0) ⊆ K″“, Dimension 36, wird Gleichheit). Alles andere, auch Θ(J³_0) ⊆ K″ und (KS) in geänderter Form, gilt im Restfall ohne die Annahme.
2. **Geänderte Glieder:** G-17 (Satz G (GM)) aus der Annahme statt aus G-05, G-11, G-13; G-18 mit **|Y| = 44, |Ω| = 14** (stimmt, [H, R]); G-19 nur abgeschwächt: zu jedem z ∈ Ω gibt es v ∈ V_0 := f_0(Ŝ) mit v(z) ≠ 0, Fasern in Ω haben höchstens 4 Elemente statt genau 1; G-20 mit 22 statt 13; G-21 für **jedes** v ∈ V_0; G-22 neu zusammengesetzt. G-14 (Koszul) wird nicht mehr gebraucht. G-15, G-16, G-23 bis G-28 tragen unverändert oder mit 58, 12 statt 34, 7.
3. **„Für jedes Element des Raums“ trägt, und zwar genau mit dem Raum V_0 = f_0(Ŝ).** G-19 wird zu einer Existenzaussage (∃ v ∈ V_0), G-21 zu einer Allaussage (∀ v ∈ V_0); beide passen zusammen. Der Beweis von G-21 braucht von v nur v·P_2 ⊆ J. Mit nur v·P_1 ⊆ J (also für beliebige Elemente von f_0(N)) erzwingt das lokale Gleichungssystem v(z) = 0 nicht mehr (Rechnung 2) [R].
4. **(R2) aus S7-01 steht im Restfall zur Verfügung, ohne jede Annahme über K″** [H, R für die Identitäten]: J³_0 ⊆ (V_0·P_2)³ folgt aus f_0(N) = V_0·P_1 und der Zählung 3·dim N − dim Ŝ = 18 − 4 = 14 = dim J³_0. (R1) aus S7-01 ist im Restfall gleichwertig zur Annahme dim K″ ≤ 36.
5. **Allgemein m = 5k + 2, r = 24k + 10:** Die Rechnung geht für **jedes k ≥ 1** auf, unter der Annahme dim K″ ≤ 3m [H, R für k ≤ 40]. Jede Zählung, an der der Weg hängt, ist eine Identität in k (Tabelle in Abschnitt 6). Für k = 1 ist es der Weg von 3×2×7 ohne G-10 bis G-14.

Folgerung, falls alles hält und die Annahme zu haben ist [V]: Über keinem Körper gibt es ein Verfahren der Länge 24k + 10 für ⟨3,2,5k+2⟩, also R(⟨3,2,5k+2⟩) ≥ 24k + 11; für m = 12 also ≥ 59. Eine obere Schranke 59 liegt nicht vor; die Gegenprobe S7-04 nennt für m = 12 nur Verfahren der Länge 60 [A]. Ob dim K″ ≤ 3m im Restfall gilt, rechnet ein anderer Auftrag nach; hier ist es Annahme.

---

## 2. Rahmen, Annahme und Bezeichnungen

Lage (L) wie im Bauplan 1.2, mit ⟨3,2,12⟩ und Länge 58: K ein beliebiger Körper, V̂ ein Verfahren der Länge 58 mit (SC), (SN2), (FE). Bezeichnungen aus Kette 1.2 und 1.4 mit 7 → 12, 34 → 58 [A].

**Zahlen des Restfalls** (G-01 für m = 12). Beide Berichte der Runde 1 und S7-01 geben (dim Q, rk L, rk H, dim N, Δ, dim Ŝ) = (10, 10, 6, 6, 2, 4), dim J = 12, dim K′ = 22 [A]. Ich habe das für allgemeines k selbst nachgerechnet [H]: dim Q = r − 4m = 4k + 2; (G) gibt rk H ≤ rk L − 2k; mit rk L ≤ 4k + 2 folgt dim N ≥ 3k ≥ 2; Lemma I gibt rk L + 2 ≤ 2 rk H ≤ 2 rk L − 4k, also rk L = 4k + 2, rk H = 2k + 2, dim N = 3k; Lemma H gibt dim Ŝ ≥ 3k − 2 ≥ 1; Lemma B für X = Ŝ gibt dim Ŝ + 2 ≤ dim f_0(N) = 3k. Also dim Ŝ = 3k − 2. Rechnung 1 bestätigt das durch Abzählen der ganzzahligen Lösungen für k = 1 bis 40 und findet bei r − 1 keinen Fall [R].

**Die Annahme.**

> **(A36)** In Lage (L) für ⟨3,2,12⟩ bei Länge 58 ist dim K″ ≤ 36.

Allgemein (A3m): dim K″ ≤ 3m. Mit G-06 (dim K″ ≥ r − dim K′ = 3m) heißt das dim K″ = 3m.

**Schreibweisen.** V_0 := f_0(Ŝ), dim V_0 = 4. Für einen Unterraum X ist X·P_d := Σ_{x ∈ X} x·P_d. Für h = (h_01, h_02, h_12) sei

  δ(h) := (a_1·h_01 + a_2·h_02, −h_01 + a_2·h_12, −h_02 − a_1·h_12)

(die Abbildung heißt in S7-02 κ, in S7-03 δ; κ ist hier schon durch K-22 belegt).

---

## 3. Vier Ersatzstücke, die im Restfall ohne (A36) gelten [H]

Jedes Stück benutzt nur Glieder, die nach S7-01, S7-02 und S7-03 mit neuen Zahlen tragen (G-02, G-03, G-04, G-07, G-08, also K-12, K-13, K-21, K-22, K-25, K-26) [A], und lineare Algebra. Ich habe jedes selbst nachgerechnet; es deckt sich mit S7-02 Abschnitte 4.1, 4.2 und S7-03 Abschnitt 3.2.

**(E1) f_0(N) = V_0·P_1, V_0·P_2 ⊆ J.** a_i·V_0 ⊆ f_0(N) nach K-21 (d), also V_0·P_1 ⊆ f_0(N). K-13 für X = Ŝ gibt dim V_0·P_1 ≥ 4 + 2 = 6 = dim f_0(N). Dann V_0·P_2 = f_0(N)·P_1 ⊆ J nach K-21 (c). Für jedes einzelne v ∈ V_0 ist v·P_2 ⊆ J.

**(E2) (KS′): J³_0 = δ(f_0(N)³).** Für h ∈ f_0(N)³ liegen die Komponenten von δ(h) in J (a_i·f_0(N) ⊆ J), und j_0 + a_1j_1 + a_2j_2 = 0 durch Ausmultiplizieren. Kern: j_1 = j_2 = 0 gibt h_01 = a_2h_12, h_02 = −a_1h_12, dann ist j_0 = 0 von selbst; die Bedingung h_01, h_02 ∈ f_0(N) heißt h_12 ∈ f_0(Ŝ). Also dim ker δ = 4 und dim δ(f_0(N)³) = 18 − 4 = 14. Weil K′ = J + a_1J + a_2J (rk L = dim Q, G-03) ist dim J³_0 = 36 − 22 = 14 (G-07). Also Gleichheit.

**(E3) Θ(J³_0) ⊆ K″.** Mit b_i = c_i + a_i·b_0 ergibt Ausmultiplizieren Θ(δ(h)) = −c_1·h_01 − c_2·h_02 − ω_12·h_12, ω_12 = a_1b_2 − a_2b_1 = a_1c_2 − a_2c_1. Wegen ω_0k = c_k ist das −Σ_{i<k} ω_ik·h_ik, und jeder Summand liegt nach K-26 in K″ (h_ik ∈ J). Mit G-07 (Θ(J³_0) ∩ K′ = 0, Θ injektiv): **K′ ⊕ Θ(J³_0) ⊆ K″, Dimension 22 + 14 = 36.**

**(E4) (R2): J³_0 ⊆ (V_0·P_2)³.** j_i = Σ_k a_k·h_ik mit h_ik ∈ f_0(N) = V_0·P_1 (E1, E2), also j_i ∈ V_0·P_2. Dazu W_2 := {v : v·P_2 ⊆ J} = V_0 (S7-01 2.1; ich habe die Umformung nachgelesen: v·P_2 ⊆ J heißt v ∈ f_0(N) und a_i·v ∈ f_0(N), das ist f_0(Ŝ)).

Die Identitäten in (E2) bis (E4) (Bild in J³_0, dim ker δ = dim Ŝ, Formel für Θ(δ(h)), W_2 = f_0(Ŝ)) prüft Rechnung 3 an Zufallsdaten über GF(1000003) [R]. Rechnung 3 ist kein Verfahren und kein Restfall, nur eine Probe allgemeiner linearer Algebra.

**Mit (A36)** wird aus (E3): **K″ = K′ ⊕ Θ(J³_0).** Dann ist K″ ein 𝒜-Modul: a_l·K′ ⊆ K″ nach Definition, und a_l·Θ(δ(h)) = −Σ ω_ik·(a_l·h_ik) mit a_l·h_ik ∈ a_l·f_0(N) ⊆ J, also in K″ nach K-26 [H]. Das ist der einzige Gebrauch von (A36).

---

## 4. G-14 bis G-32 Glied für Glied

„trägt“: Wortlaut und Beweis gehen mit den neuen Zahlen durch. „geändert“: es braucht eine andere Fassung; welche, steht in der Spalte und in 4.1 bis 4.6. Alle Einträge [H], soweit nicht anders vermerkt.

| Nr. | Glied | gebraucht? | m = 12, r = 58 |
|---|---|---|---|
| G-14 | K-3 (Koszul) | **nein** | Wurde nur in K-29, K-31 gebraucht; (KS′) kommt aus (E2) |
| G-15 | K-2 | ja | trägt (schon für jedes r [A]); gebraucht für χ_ξ in G-16 |
| G-16 | K-6 | ja | trägt (schon für jedes r [A]); gebraucht in G-18, G-20 |
| G-17 | K-35 (GM) | ja | **geändert**: aus (A36) und Abschnitt 3 statt aus G-05, G-11, G-13; 4.1 |
| G-18 | K-35 (G0)–(G3) | ja | trägt mit **\|Y\| = 44, \|Ω\| = 14**, Σ_{T_ξ ⊆ Y} d_ξ = 22; 4.2 |
| G-19 | K-35 (G4) | ja | **geändert, schwächer**: (G4′) ∃ v ∈ V_0 mit v(z) ≠ 0; \|T_ξ\| ≤ 4 statt = 1; 4.3 |
| G-20 | K-36 | ja | trägt mit dim K″\|_Y = 22; 4.4 |
| G-21 | K-37 | ja | **geändert**: für jedes v ∈ V_0; 4.5 |
| G-22 | Kern | ja | **neu zusammengesetzt**; 4.6 |
| G-23 bis G-26 | Rahmen | ja | tragen, schon für ⟨3,2,m⟩ und Länge r formuliert [A] |
| G-27 | K-18 (c) | ja | trägt: eine Nullform streichen gäbe Länge 57, und `yang_n3_infinite` (24m + 2 ≤ 5r [A]) schließt 57 aus (290 > 285) |
| G-28 | Rahmen | ja | trägt mit 58, 12 (S7-01: Gruppe B [A]) |
| G-29 | Teil von K-41′ | ja | `IsEmpty (BilinearAlgorithm K 3 2 12 58)` für unendliches K, aus G-28 und G-22 |
| G-30 | K-41′ | ja | 59 ≤ R(⟨3,2,12⟩): Yang gibt r ≥ 58, G-29 schließt 58 aus |
| G-31 | Endsatz | **entfällt** | keine obere Schranke 59; S7-04 nennt für m = 12 nur Länge 60 [A] |
| G-32 | Aussagen-Datei | **entfällt in dieser Form** | ginge nur als `59 ≤ tensorRank K 3 2 12` |

Die Lean-Aussagen G-18, G-20 und G-21 tragen im Bauplan die Voraussetzung `IsW alg w` [A]. Im Beweis von G-18 und G-20 dient sie nur dazu, über G-17 (GM) zu bekommen [A, Kopfkommentare von `K327SatzG.lean`, `K327Operators.lean`]. Für m = 12 träte an ihre Stelle (A36). In G-21 benutzt der Lean-Beweis aus G-05 nur w ∈ J und w·P_2 ⊆ J [A, `K327Local.lean` Zeilen 90 und 91].

### 4.1 G-17 (GM)

(GM) für m = 12: dim K″ = 36, K″ ist ein 𝒜-Modul, K″ = K′ ⊕ Θ(J³_0), J³_0 ⊆ (V_0·P_2)³, K^58 = K″ + b_0·K′. Die ersten drei folgen aus (A36) und (E3) (Abschnitt 3), das vierte ist (E4), das fünfte G-06. Die Fallunterscheidung e ∈ {2, 3} (G-05 (e), G-10 bis G-13) wird nicht gebraucht.

### 4.2 G-18 (Satz G, (G0) bis (G3))

Der Beweis (Kette K-35, Schritte 1 bis 4) benutzt (FE), K-33 (i), K-6, (GM) und Θ(j) = c_1·j_1 + c_2·j_2 (G-07) [A]. Mit den neuen Zahlen:

- (G0), (G1): unverändert, sie hängen nur an (FE) und am Rang von α̂_t.
- Schritt 3: K″ = ⊕_ξ M_ξ (G-16), |T_ξ| ≤ 2 d_ξ, auf Fasern in Ω d_ξ = |T_ξ|. Summe: 58 − 36 = 22 = Σ_{T_ξ ⊆ Y} (|T_ξ| − d_ξ) ≤ |Y|/2, also |Y| ≥ 44, |Ω| ≤ 14.
- Schritt 4: Θ(J³_0) ⊆ K″ ∩ K^Ω = K^Ω, Dimension 14, also |Ω| ≥ 14.
- Ergebnis: **|Y| = 44, |Ω| = 14**, |T_ξ| = 2 d_ξ auf jeder Faser in Y, Σ_{T_ξ ⊆ Y} d_ξ = 22, K′ ∩ K^Ω = 0, K″ = K′ ⊕ K^Ω, Θ(J³_0) = K^Ω.

Die Zahlen stimmen mit S7-01 4.2, S7-02 4.5 und S7-03 3.3 überein [A], und Rechnung 1 prüft |Y| + |Ω| = r, |Y| = 2(r − 3m) = 18k + 8, |Ω| = 6m − r = 6k + 2 für k ≤ 40 [R]. Σ rk α_t = 44 + 2·14 = 72 = 6·12, also der randscharfe Fall aus S7-01 4.1.

### 4.3 G-19 (G4) und der Ersatz (G4′)

Der Wortlaut von G-19 (T_{ξ(z)} = {z} und w(z) ≠ 0) folgt so nicht. Schritt 5 der Kette gibt mit (E4) nur K^Ω = Θ(J³_0) ⊆ 𝒜·V_0, also K^{T_ξ} ⊆ span{χ_ξ·v : v ∈ V_0} und |T_ξ| ≤ 4 für Fasern in Ω (wie S7-02 4.6, S7-03 3.3 [A]). Gebraucht wird aber nur:

> **(G4′)** Für jedes z ∈ Ω gibt es v ∈ V_0 mit v(z) ≠ 0.

Herleitung ohne Interpolation [H]: Der Einheitsvektor e_z liegt in K^Ω = Θ(J³_0) (G-18), also e_z = Θ(δ(h)) = −c_1·h_01 − c_2·h_02 − ω_12·h_12 mit h ∈ f_0(N)³ (E2, E3). An der Stelle z steht 1, also ist h_ik(z) ≠ 0 für ein ik. Weil h_ik ∈ f_0(N) = V_0·P_1, also h_ik = Σ_l v_l·g_l mit v_l ∈ V_0, g_l ∈ P_1 und h_ik(z) = Σ_l v_l(z)·g_l(ξ(z)), ist v_l(z) ≠ 0 für ein l.

Ob die Fasern in Ω einelementig sind, bleibt offen; der Widerspruch braucht es nicht (4.6). Auch K-36 und K-37 benutzen die Größe der Faser von z nicht (nachgelesen in Kette K-36, K-37).

### 4.4 G-20 (K-36)

Der Beweis benutzt K-6, K-22 und (G0), (G2), (GM), nicht w [A, Bauplan zu K-36]. K″|_Y = ⊕_{T_ξ ⊆ Y} M_ξ hat Dimension Σ_{T_ξ ⊆ Y} d_ξ = 22 = dim K′. K^{T_ξ} = M_ξ ⊕ b_0·M_ξ wegen |T_ξ| = 2 d_ξ; τ und ν entstehen wie bei m = 7 und vertauschen mit 𝒜. Trägt mit 13 → 22.

### 4.5 G-21 (K-37) für jedes v ∈ V_0

Der Beweis von K-37 benutzt [A, Kette K-37 und Bauplan]: a_0 = 1; (B), (C′), π(j) = b_0·j + κ(j), κ(j) ∈ K′, J ⊆ K′; K″ als 𝒜-Modul und K^r = K″ + b_0·K′; (G0) bis (G3); τ, ν; und von w nur w·P_2 ⊆ J. Keiner dieser Punkte hängt an m, r oder an der Eindeutigkeit von w. Die Fortsetzungsabbildung η braucht nur die Injektivität von K′ → K″|_Y (K′ ∩ K^Ω = 0); die Lean-Fassung verzichtet sogar auf dim K′ = dim K″|_Y [A, Kopf von `K327Local.lean`]. Für m = 12 sind beide Dimensionen 22.

Ersetzt man w durch ein beliebiges v ∈ V_0, dann gilt v·P_2 ⊆ J (E1), und die drei Gleichungsgruppen (P_i), (Q_i), (Q_0) gelten für j = v·G, G ∈ P_2. Die vier Werte mit G ∈ {1, ℓ*, ℓ*²} geben v(z) = 0. Also:

> **(G21′)** Für jedes v ∈ V_0 und jedes z ∈ Ω ist v(z) = 0.

Rechnung 2 löst das lineare Gleichungssystem (P_i), (Q_i), (Q_0) mit G über alle Monome von P_2 exakt über ℚ, mit zufälligen Werten für z, b_0(z), c(z), und unbekannten Funktionalen 𝔱, 𝔫 auf P_3 [R]:

- c(z) ≠ (0, 0): v(z) = 0 ist in allen 50 Fällen erzwungen (auch bei c_1(z) = 0 oder c_2(z) = 0 allein).
- c(z) = (0, 0): in keinem Fall erzwungen (Kontrolle; daher ist (G1) nötig).
- G nur aus P_1: in keinem Fall erzwungen.

Der dritte Punkt zeigt, dass der Ersatz genau den Raum V_0 braucht: Für ein Element h ∈ f_0(N) außerhalb V_0 ist nur h·P_1 ⊆ J bekannt, und dann folgt h(z) = 0 aus dem lokalen System nicht. Das steht nicht im Widerspruch zu (G4′), weil (G4′) ein Element von V_0 liefert.

### 4.6 G-22, neu zusammengesetzt

Gegeben Lage (L) für ⟨3,2,12⟩ bei Länge 58 und (A36). G-18 gibt |Ω| = 14, also ein z ∈ Ω. (G4′) gibt v ∈ V_0 mit v(z) ≠ 0. (G21′) für dieses v gibt v(z) = 0. Widerspruch [H].

Gegenüber m = 7 ändert sich die Logik nur in der Reihenfolge der Quantoren: Bei m = 7 wird zuerst w gewählt (G-05, ∃), dann gilt w(z) ≠ 0 (G-19, ∀ z) und w(z) = 0 (G-21). Für m = 12 wird z zuerst gewählt, dann v ∈ V_0 passend zu z (G4′, ∃ v), und G21′ gilt für alle v. G-05 in der Form „∃ w mit IsW“ wird nicht mehr gebraucht; dass V_0 ≠ 0 ist, folgt aus (G4′).

---

## 5. Steht (R2) im Restfall zur Verfügung?

**Ja, ohne Annahme über K″** [H]. (R2) aus S7-01 2.3 lautet J³_0 ⊆ (W_2·P_2)³ mit W_2 = f_0(Ŝ). Im Restfall ist das (E4). Gebraucht werden dafür nur:

1. K′ = J + a_1J + a_2J (rk L = dim Q, aus G-01), damit dim J³_0 = 3m − dim K′ = 14;
2. dim f_0(N) = dim Ŝ + 2 (Gleichheit in K-13 für X = Ŝ), damit f_0(N) = V_0·P_1;
3. die Zählung dim δ(f_0(N)³) = 3·dim N − dim Ŝ = 14.

Alle drei sind Gleichheiten, die im Restfall aus den Zahlen (10, 10, 6, 6, 2, 4) folgen. Außerhalb des Gleichheitsfalls gelten sie nicht notwendig (S7-01 2.2: dort ist rk L = dim Q nicht erzwungen) [A].

**(R1)** aus S7-01 (K″ ist ein 𝒜-Modul, Θ(J³_0) ⊆ K″, dim K″ = 3m) ist im Restfall **gleichwertig zu (A36)** [H]: Θ(J³_0) ⊆ K″ gilt ohnehin (E3), dim K″ = 36 ist (A36) zusammen mit G-06, und die 𝒜-Modul-Eigenschaft folgt daraus (Abschnitt 3). Umgekehrt enthält (R1) die Dimension.

Nebenbemerkung zur Abhängigkeit von (A36) [H]: Gilt nur dim K″ = 36 + δ mit δ > 0, dann ist K′ ⊕ Θ(J³_0) ein echter Teilraum von K″, die 𝒜-Modul-Eigenschaft folgt auf diesem Weg nicht mehr, und ohne sie fehlen die Fasersumme (G-16) und damit G-18 bis G-21. Selbst wenn K″ ein 𝒜-Modul wäre, gäbe Satz G nur 14 ≤ |Ω| ≤ 14 + 2δ (S7-01 4.2 „mit Spielraum“ [A]), und die Bijektion K′ → K″|_Y in K-37 ginge verloren. (A36) ist also keine bequeme Abkürzung, sondern die tragende Stelle.

---

## 6. Allgemeines m = 5k + 2, r = 24k + 10

Rechnung 1 [R] (Herleitung der Formeln [H] in Abschnitt 2):

| Größe | allgemein | k = 1 | k = 2 | k = 3 |
|---|---|---|---|---|
| m, r | 5k + 2, 24k + 10 | 7, 34 | 12, 58 | 17, 82 |
| (dim Q = rk L, rk H, dim N, Δ, dim Ŝ) | (4k+2, 2k+2, 3k, 2, 3k−2) | (6, 4, 3, 2, 1) | (10, 6, 6, 2, 4) | (14, 8, 9, 2, 7) |
| dim K′ = r − 3m | 9k + 4 | 13 | 22 | 31 |
| dim J³_0 = 3m − dim K′ | 6k + 2 | 8 | 14 | 20 |
| 3·dim N − dim Ŝ | 6k + 2 | 8 | 14 | 20 |
| dim Ŝ + 2 = dim N | 3k | 3 | 6 | 9 |
| dim K′ + dim J³_0 = 3m | 15k + 6 | 21 | 36 | 51 |
| \|Y\| = 2·dim K′ | 18k + 8 | 26 | 44 | 62 |
| \|Ω\| = 6m − r | 6k + 2 | 8 | 14 | 20 |
| dim K″\|_Y = dim K′ | 9k + 4 | 13 | 22 | 31 |

Jede Zahl, an der der Weg hängt, ist eine Identität in k, und die Ungleichungen, die gebraucht werden (dim N ≥ 2 für Lemma I, Ŝ ≠ 0 für K-13, |Ω| > 0), gelten für jedes k ≥ 1. Rechnung 1 prüft alle für k = 1 bis 40, und dass bei r − 1 kein Restfall bleibt [R]. Die Schritte aus Abschnitt 3 und 4 benutzen keine Zahl außer diesen. Also [H]: **Unter (A3m) geht die Rechnung für jedes k auf, nicht nur für einzelne.** Bei G-27 trägt das Streichen einer Nullform für jedes k, weil 5(r − 1) = 24m − 3 < 24m + 2.

**Für k = 1** fällt der Weg mit dem von 3×2×7 zusammen, nur ohne G-10 bis G-14: V_0 = K·w, (E2) ist (KS) mit h_ik = w·ψ_ik, und die 21 = dim K″ müsste dann aus (A3m) kommen statt aus den Gestaltsätzen. Das haben S7-02 und S7-03 schon bemerkt [A]; ich bestätige nur die Zählung 9 − 1 = 8 [H, R].

Für k ≥ 2 ist dim Ŝ = 3k − 2 ≥ 4. Die Fasern in Ω haben dann nach 4.3 höchstens 3k − 2 Elemente; die Einelementigkeit aus G-19 ist für den Widerspruch nicht nötig.

---

## 7. Wo „ein w“ durch „jedes Element des Raums“ ersetzt wird

| Stelle | m = 7 (Bauplan) | m = 5k + 2 | trägt? |
|---|---|---|---|
| G-05 | ∃ w, eindeutig bis auf Faktor, f_0(N) = w·P_1 | V_0 := f_0(Ŝ), f_0(N) = V_0·P_1 (E1); kein einzelnes w | ja, als Raum |
| G-09 / (KS) | j_i = w·Σ ψ_ik a_k | j_i = Σ a_k h_ik, h_ik ∈ f_0(N) (E2) | ja, aus Zählung |
| G-17 (GM) | J³_0 ⊆ (w·P_2)³ | J³_0 ⊆ (V_0·P_2)³ (E4) | ja |
| G-18, G-20 | Voraussetzung `IsW alg w` | Voraussetzung (A3m) | ja |
| G-19 | ∀ z ∈ Ω: w(z) ≠ 0 | ∀ z ∈ Ω ∃ v ∈ V_0: v(z) ≠ 0 (G4′) | ja, schwächer |
| G-21 | ∀ z ∈ Ω: w(z) = 0 | ∀ v ∈ V_0 ∀ z ∈ Ω: v(z) = 0 (G21′) | ja; braucht v·P_2 ⊆ J (Rechnung 2) |
| G-22 | w, dann z | z, dann v | ja |

---

## 8. Hilfsrechnungen

Alle unter `erkundung/s7-08/`, Python 3, ohne Abhängigkeiten. Aufruf aus der Wurzel des Repos. Die Ausgabedateien sind wörtlich die Ausgaben der genannten Aufrufe.

| Programm | SHA-256 | Aufruf | Ausgabe | Laufzeit |
|---|---|---|---|---|
| `zahlen.py` | `20de36ebacb141225dd3da5e2746b047df49994ce25172459a5955984ae4f2a6` | `python3 erkundung/s7-08/zahlen.py 40` | `zahlen-ausgabe.txt` | 0,1 s |
| `k37_lokal.py` | `0d8d993b3f983e4636bdf6e733c37d43d73cd9a525690060429dd92181677f95` | `python3 erkundung/s7-08/k37_lokal.py 50` | `k37_lokal-ausgabe.txt` | 1,1 s |
| `identitaeten.py` | `1fec4354d63ad87c56b8ba0a3d4b81879f9792e39345696bedf4253825bb4710` | `python3 erkundung/s7-08/identitaeten.py 10` | `identitaeten-ausgabe.txt` | 0,8 s |

- **Rechnung 1 (`zahlen.py`).** Zählt für k = 1 bis 40 alle ganzzahligen Tupel ab, die genau die Ungleichungen von K-19 erfüllen (K-14 (i), (G), Lemma I, Lemma H, Lemma B für Ŝ), bei r und bei r − 1, und prüft die Identitäten aus Abschnitt 6. Letzte Zeile der Ausgabe: `all identities hold for k = 1 .. 40 : True`.
- **Rechnung 2 (`k37_lokal.py`).** Das lokale Gleichungssystem von K-37 (Abschnitt 4.5), exakt über ℚ mit `fractions`, Saat 20261129. Ausgabe wörtlich:
  ```
  seed 20261129, 50 random data sets (z, beta, c) over Q
    G in P2, c!=0: W forced to 0 in 50 of 50
    G in P2, c=0: W forced to 0 in 0 of 50
    G in P1, c!=0: W forced to 0 in 0 of 50
  ```
  Grenze: Das System enthält genau die Gleichungen, die K-37 aus (B), (C′), (G1), τ und ν gewinnt. Ob diese Gleichungen im Restfall wirklich gelten, prüft die Rechnung nicht; das ist der Inhalt von G-18 bis G-20.
- **Rechnung 3 (`identitaeten.py`).** Zufällige a-Punkte (mit Wiederholungen), r = 58, J := V·P_2 + bis zu 4 Zufallsvektoren mit dim V = 4, über GF(1000003). Prüft (i) W_2 = f_0(Ŝ), (ii) δ(f_0(N)³) ⊆ J³_0, (iii) dim ker δ = dim f_0(Ŝ), (iv) die Formel für Θ(δ(h)) und ω_12 = a_1c_2 − a_2c_1. Alle 10 Läufe: `(True, True, True, True)`. Grenze: Das künstliche J hat Dimension 24 bis 28, nicht 12; geprüft sind nur die allgemeinen Identitäten, nicht der Restfall.

Ein Verfahren der Länge 58 für ⟨3,2,12⟩ zum Ausprobieren gibt es nicht, und eines zu bauen wäre eine Suche nach Verfahren; deshalb gibt es keine Rechnung am Restfall selbst.

---

## 9. Was offen bleibt

- **(A36) selbst.** Hier nur Annahme. S7-02 Abschnitt 4.3 gibt eine Herleitung von dim K″ ≤ 36, S7-03 Abschnitt 4 sieht keinen Ersatz [A]. Ich habe beides nicht nachgerechnet; der Weg in dieser Datei benutzt S7-02 4.3 nicht.
- Alle Herleitungen [H] sind ungeprüft, nicht in Lean geschrieben und von niemandem gegengelesen. Besonders nachzulesen: (G4′) in 4.3 (kurze Herleitung über e_z) und die Behauptung in 4.5, dass K-37 von w nur w·P_2 ⊆ J benutzt (abgelesen aus Bauplan und Lean-Kopf, im Beweis der Kette nachgelesen).
- Ob die Fasern in Ω für k ≥ 2 einelementig sind.
- Der Rahmen G-23 bis G-28 ist hier nicht neu durchgesehen; die Einordnung stammt aus S7-01 [A].
- Keine Literatur, keine Verfahren.

## 10. Verbrauch

- Subagenten: keine. Fremdmodell-Anfragen: keine.
- Rechenzeit: zusammen etwa 2 Sekunden auf einem Kern.
- Dauer: aus den Git-Zeitstempeln des Zweigs `claude/project-thread-eub29c` (erster Commit `e5e2c59`, 14:24:33 UTC).
