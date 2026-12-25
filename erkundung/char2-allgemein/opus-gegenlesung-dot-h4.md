Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots Innenfall bei 14.3, H4 (§§2–4) und der Codepreis bei β = w (§6)

Auftrag `auftrag-opus-gegenlesung-dot-h4.md`. Lesestand: `11f6caa` (Merge von Pull Request #2083). Gegenstand ist `chatgpt-14-3-h4.md` mit Ordner (im Folgenden „Dot“). Nicht Gegenstand sind §5 sowie §§7 und 8, also der Außenrest.

Kurznamen:
- überschuss = `chatgpt-14-3-ueberschuss.md`;
- meine Gegenlesung dazu = `opus-gegenlesung-dot-ueberschuss.md` (darin P1–P4, V1–V3);
- h3, kappa, normalen = `opus-14-3-h3.md`, `opus-14-3-kappa.md`, `opus-14-3-normalen.md`;
- pi-vier, TZ = `erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-vier.md` und `…/chatgpt-13-3-pi-vier-theta-zwei.md`;
- Fable m13 = `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`, Fable a10 = `erkundung/a10-a12/fable-beweisarchitektur.md`.

Pfade ohne Präfix liegen unter `erkundung/char2-allgemein/`.

Belegarten:
- *hergeleitet*: eigene Herleitung in diesem Text.
- *nachgerechnet*: mit Dots `run.sh` gerechnet oder mit dem Skript in Anhang A.
- *übernommen*: aus der genannten Datei, hier nicht neu abgesichert.
- *vermutet*: nicht belegt (nur in Teil 2).

Bezeichnungen wie bei Dot:
- A = F₂³, X = F₂¹⁴, F = F₂(z), M mit dim_F M = 4, ℰ: X_F → A_F ⊗ M.
- L = ker f ist eine Ebene durch beide Paketpunkte P₁, P₂ (sie dürfen gleich sein).
- M_f = fℰ(X), h = dim₂ M_f, U = ℰ(X).
- B = ⊕ B_c mit β = 23, W_{c,R} = {w : R ⊗ w ∈ B_c} (der ganze reine Punktrechtsraum).
- I, i, o, X_c, x_out, G, Φ, Δ wie in überschuss §1.
- T = F₂² ist der Labelraum, S_{c,R} ⊆ T der Raum der Labels mit einfachem Vertreter R ⊗ r in D_c.

## Urteil in Kürze

| Stelle bei Dot | Urteil | Belegart | hier |
|---|---|---|---|
| §2, Grundlagen: Δ(I) = L ⊗ M, (i, o) ∈ {(9, 14), (8, 15)}, bei i = 8 ist Δ\|I injektiv | trägt | hergeleitet | 1.1 |
| §2.1: i = 8, x_out = 14, κ_out ≤ 8 ohne (C2) | trägt | hergeleitet, nachgerechnet | 1.2 |
| §2.2: i = 8, x_out = 15, κ_out ≤ 10 | trägt | hergeleitet, nachgerechnet | 1.3 |
| §3: keine inaktiven inneren Ω, Kollisionsinjektion, innere Schlüssel ≤ 6 bzw. ≤ 8 | trägt mit Präzisierung (Q1) | hergeleitet, nachgerechnet | 1.4 |
| §4: (4.1), (4.2), A ⊗ M_f = U, also h ≤ 4 | trägt mit Präzisierung (Q2) | hergeleitet, nachgerechnet | 1.5 |
| §6: Mindestgewicht 7, κ₀ ≤ 11 bei β = w | trägt mit Präzisierung (Q3); (K5) wird nicht gebraucht | hergeleitet, nachgerechnet | 1.6 |

Ich habe keine Lücke und kein Gegenbeispiel gefunden. Damit ist H4 mit allen aktiven Ω in einer Ebene durch die Paketpunkte ausgeschlossen, für h = 4, 5, 6 und für gleiche wie verschiedene Paketpunkte. Das gilt unter den übernommenen Eingängen; ein Zeuge der Lage ist das nicht.

Die Präzisierungen:
- **Q1 (§3).** Die Kollisionsinjektion braucht σ = 0 an genau einer Stelle: Erst σ = 0 legt das ℰ-Bild des *nichtreinen* einfachen Vertreters U ⊗ r_U in U ⊗ M. Bei h = 4 ist σ = 0 erzwungen, also trägt der Schritt dort. Dots Umweg über Φ ist entbehrlich, der direkte Koeffizientenvergleich genügt (1.4).
- **Q2 (§4).** Der Schluss braucht drei übernommene Dinge, die Dot nicht ausdrücklich nennt:
  - die Zusammensetzung der Basis (46 Paarglieder, sechs Paket-Y, 17 Ω) mit (K3), dass jeder inaktive Kernterm ein Ω ist;
  - die Linearität des Labels auf R;
  - die Keilgleichung für *jede* Farbkomponente eines Produkts, nicht nur für Paketwerte.

  Alle drei sind vorhanden. (4.2) hat eine kürzere Herleitung (1.5).
- **Q3 (§6).** Die übernommene Grenze κ₀ ≤ 14 (K5) ist überflüssig. Die Griesmer-Schranke allein schließt jedes κ₀ ≥ 12 aus, denn ab Dimension b ≥ 3 verlangt sie die Länge b + 10, verfügbar sind b + 9. Das ist wichtig, weil (K5) bei m = 14 bedingt ist: Es hängt am Ausschluss eines Astra-Datensatzes bei (14, 15) (Fable m13 §9, Tafel). Mit Q3 hängt §6 nicht mehr daran. Der Satz über „Rang eins“ im Geradenargument ist entbehrlich, und die Verklebung der vier Karten braucht alle drei Konsistenzgleichungen; sie folgen aber aus der Linearität auf den vier Geraden (1.6).

**Nebenbefund (hergeleitet).** Das Argument aus §2.1 braucht weder (C2) noch eine Aussage über Φ auf der Kerngeraden, nur W_{c,R} ∩ K = 0 bei i = 8. Damit trägt der Schritt „κ_out ≤ 8“ auch in H3a bei i = 8 und x_out = 14 für jede Kerngerade, auch für den Rang-2-Vektor T_rk aus meiner P3. Den offenen Teil (a) meiner V1 schließt es also. Teil (b) meiner V1 (ε = 1, keine sechs Schlüssel bei θ = 2) schließt Dots §3.2.

Dots Prüfer läuft: `PYTHONSAFEPATH=1 sh chatgpt-14-3-h4/run.sh` aus einem Arbeitsverzeichnis im Scratchpad, 47 Sekunden, Rückgabecode 0, Schlusszeile „all three counterprobes and all reference comparisons passed“ (**nachgerechnet**). Das Repo blieb dabei unverändert. Mein Urteil ruht auf der Handrechnung in Teil 1 und auf Anhang A.

## Teil 1: Urteil

### 1.1 Grundlagen von §2 (h = 4, alle aktiven Ω in L)

**Übernommen** (h3 §4.1, pi-vier §2):
- Bei h = 4 ist ℰ binär in einer binären Basis von M_f, und σ = 0.
- K = ker ℰ ist binär mit dim K = 2.
- f₁ ≤ 1 gilt (Lemma S, unabhängig von θ).
- Jedes inaktive Ω hat dasselbe α in allen drei Farben.
- Die äußeren reinen Rechten spannen X (P4); dafür muss L beide Paketpunkte enthalten.

**Hergeleitet.** Die Schritte aus überschuss §2 übertragen sich wörtlich; θ = 1 wird nirgends benutzt.
1. *(1) i = Σ dim W_{c,R}.* Folgt aus f₁, wie in meiner Gegenlesung 1.1.
2. *Δ(I) = L ⊗ M.* Alle äußeren Ω sind inaktiv, ihre Innenkomponente R ⊗ z liegt in I und hat Δ-Bild R ⊗ α. Die Normalenprojektion modulo Λ²L ⊗ M bekommt nur von ihnen Beiträge, denn aktive Ω und innere Ω liegen in Λ²L ⊗ M. Sie hat Rang 8.
3. *(i, o).* Es gilt x_out ≤ o, denn (f ⊗ id) bildet B_c auf X_c ab, und der Kern G_c enthält I_c. Mit x_out ≥ 14 bleiben (9, 14) und (8, 15).
4. *Δ(G) ⊆ L ⊗ M.* Für b ∈ G_c gilt (f ⊗ id ⊗ id)Φ(b) = ℰ((f ⊗ id)b) = 0. Also liegt Φ(b) in L ⊗ A ⊗ M und ist symmetrisch, liegt also in Sym(L) ⊗ M.
5. *Bei i = 8 ist Δ|I injektiv.* Wegen Δ(Σ R ⊗ w_{c,R}) = ℰ(Σ w_{c,R}) folgt mehr als Dot ausschreibt: Die neun Räume W_{c,R} stehen in X in direkter Summe, ℰ ist auf ihrer Summe injektiv, und insbesondere ist W_{c,R} ∩ K = 0.

Der Fall i = 9 ist überschuss §6, in meiner Gegenlesung 1.7 als tragend beurteilt.

### 1.2 §2.1: i = 8, x_out = 14

**Hergeleitet. Trägt.** Prüfpunkt 1 des Auftrags.

- dim G = 23 − 14 = 9. Mit 1.1 Punkte 4 und 2 folgt dim ker(Δ|G) = 1. Die X_c sind direkt, weil ihre Summe X ist.
- Eine Relation Σ z = 0 in einer Stelle (c, R) gibt wie in Satz C (4), T_d, T_e ∈ ker(Δ|G) und (5). Also ist einer der beiden null, und Φ(T_d) = Φ(T_e) = 0. Das ist mein 1.4 (a), (b) zu überschuss.
- **„Alle vier gruppierten Rechten gleich, also null.“** Sei T_e = 0, gruppiert T_e = Σ_{U′ ∉ L} U′ ⊗ y_{U′} mit y_{U′} ∈ W_{e,U′} (der ganze Punktrechtsraum ist unter Summen abgeschlossen). Die vier äußeren Punkte haben genau eine lineare Relation, ihre Summe (**nachgerechnet**, Anhang A, Block a). Darum ist der Kern von (y_{U′}) ↦ Σ U′ ⊗ y_{U′} die Diagonale, und alle y_{U′} sind gleich einem y. Ist y ≠ 0, so liegen U′ ⊗ y für vier Punkte U′ in B_e ⊆ V, also mindestens zwei unabhängige Pfade über ⟨y⟩. Das widerspricht f₁ ≤ 1. Also y = 0. **Trägt.**
- **x_U ∈ K.** Φ(T_d) = Σ_U U² ⊗ a_U = 0 mit ℰ(x_U) = U ⊗ a_U. Die vier äußeren U² sind unabhängig (Anhang A, Block a), also a_U = 0.
- **W_{c,R} ∩ K = 0 bei i = 8.** Nach 1.1 Punkt 5. Für ein k in diesem Schnitt ist R ⊗ k ∈ I mit Δ-Bild ℰ(k) = 0, also k = 0. **Trägt.**
- **Abschluss.** Die Gruppe mit äußerem Punkt U in Farbe d hat den äußeren Punkt U + R in Farbe e und die linke Matrix ist fest. Ihre innere Summe ist z_U = x_U + y_{U+R} = x_U ∈ W_{c,R} ∩ K = 0. Also summieren sich in jeder Gruppe alle drei Farbrechten zu null, und die Summe der Produkte der Gruppe ist null. Eine nichtleere Gruppe widerspricht der Basisunabhängigkeit. Die z jeder Stelle sind unabhängig, mit (1) folgt κ_out ≤ i = 8.

Wesentlich ist: Der Schluss braucht nur Φ(T_d) = 0, nicht T_d = 0. Darum stört eine Kerngerade mit Φ = 0, etwa der Rang-2-Vektor über K, nicht. Er würde x_U ≠ 0 in K und damit z_U ≠ 0 in W_{c,R} ∩ K verlangen.

### 1.3 §2.2: i = 8, x_out = 15

**Hergeleitet, nachgerechnet. Trägt.** Prüfpunkt 2.

- **G = I.** dim G = 23 − 15 = 8 = i und I ⊆ G.
- **Der Summationskern ist eindimensional.** Er ist der Kern von ⊕ X_c → X; die Summe ist X (P4), also ist seine Dimension 15 − 14 = 1. **Trägt.**
- **Injektion der Relationen.** Für eine Relation λ einer Gruppe (c, R) sei v = Σ λ x = Σ λ y. Dann liegt (0, v, v) im Summationskern, mit den Einträgen in den Farben c, d, e. Bei v = 0 liegen T_d, T_e in G = I mit Δ = 0, also sind sie null. Weiter wie in 1.2 sind dann alle gruppierten Rechten null, und die Relation ist leer. Die lineare Abbildung λ ↦ v ist also injektiv, und jede Gruppe hat höchstens eine Relation. Der einzige Nichtnullvektor des Summationskerns legt die Farbe c als die Farbe mit Eintrag null fest. Alle fehlerhaften Gruppen haben also dieselbe Farbe c und dasselbe v.
- **Gleiche gruppierte Außenrechte.** T_d(R) und T_d(R′) haben dieselbe f-Kontraktion v und dasselbe Δ-Bild ℰ(v). Ihre Summe liegt in G_d = I_d mit Δ = 0, ist also null. Der Vergleich nach äußeren Punkten mit f₁ gibt x_U(R) = x_U(R′), ebenso für y.
- **v liegt in drei paarweisen Summen.** Sei a = R + R′. Die Translation um a ist eine fixpunktfreie Involution auf den vier äußeren Punkten. Die Translation um R bildet a-Paare auf a-Paare ab. Darum durchläuft {U + R, U + R′} über Vertreter U der beiden a-Paare jeden äußeren Punkt genau einmal (**nachgerechnet**, Anhang A, Block b: 168 Fälle). Also gilt
  Σ_{Vertreter} (z_R(U) + z_{R′}(U)) = Σ_{alle U} y_U = v,
  und v ∈ W_{c,R} + W_{c,R′}.
- **Höchstens zwei fehlerhafte Gruppen.** Nach 1.1 Punkt 5 stehen W_{c,R}, W_{c,R′}, W_{c,R″} in direkter Summe. In A ⊕ B ⊕ C ist (A + B) ∩ (A + C) ∩ (B + C) = 0: Aus a + b = a′ + c folgt b = c = 0, und a ∈ B + C gibt a = 0. Drei fehlerhafte Punkte widersprechen also v ≠ 0. Es folgt κ_out ≤ 8 + 2 = 10.

### 1.4 §3: innere Schlüssel

**Keine inaktiven inneren Ω. Hergeleitet, trägt.** Prüfpunkt 3, zweiter Teil.
- Ein Produkt mit linker Ebene L und Π-Bild in B hat drei reine Komponenten an inneren Punkten, liegt also in I. Sein Δ-Bild ist ℰ(x + y + (x + y)) = 0.
- Bei i = 8 folgt Π = 0, also x = y = 0.
- Das gilt in beiden x_out-Fällen. Folgerung: An einer festen linken Matrix ℓ ist die Menge S_ℓ der realisierbaren Labeltupel ein Teilraum (die Summe zweier Produkte mit gleicher Linker ist eines). Die Labels der dort gewählten Basis-Ω sind darin unabhängig, sonst gäbe es ein nichtnulliges inaktives inneres Ω.

**Kollisionsinjektion. Hergeleitet, trägt mit Q1.** Prüfpunkt 3, erster Teil.
- *Wohldefiniert.* S_{c,U} ist ein Teilraum: zwei einfache Vertreter am selben Punkt addieren sich zu einem. Für t ∈ S_{c,U} ∩ S_{c,V} hat U ⊗ r_U(t) + V ⊗ r_V(t) die Klasse 0, liegt also in B_c. Seine f-Kontraktion ist null, weil U, V ∈ L. Es liegt also in G_c. Ein anderer Vertreter am selben Punkt unterscheidet sich um einen reinen inneren Pfad, also um ein Element von I_c. Die Abbildung nach G_c/I_c ist also wohldefiniert und bei linearen Vertreterwahlen linear.
- *Injektiv.* Liegt das Bild in I_c, so gilt
  U ⊗ (r_U + w_U) + V ⊗ (r_V + w_V) + W ⊗ w_W = 0
  mit reinen Korrekturen w und W = U + V. Der Koeffizientenvergleich gibt r_U + w_U = r_V + w_V = w_W. (Dazu braucht man Φ nicht.)
- *Hier geht σ = 0 ein.* Wegen σ = 0 gilt λ_c U ∧ ℰ(r_U) = σ(t) = 0, also ℰ(r_U) ∈ U ⊗ M. Dann liegt ℰ(w_W) zugleich in U ⊗ M und in W ⊗ M, also ist er null. Damit ist w_W ∈ W_{c,W} ∩ K = 0 (1.1 Punkt 5), also r_U = w_U rein und t = 0. Ohne σ = 0 wäre nur ℰ(r_U) ∈ U ⊗ M + W ⊗ M bekannt, und der Schluss bräche. Bei h = 4 ist σ = 0 erzwungen (1.1).
- *Zielraum.* Bei x_out = 15 ist G = I, also schneiden sich die S_{c,·} an verschiedenen inneren Punkten trivial. Bei x_out = 14 ist dim G/I = 9 − 8 = 1. Weil G/I = ⊕ G_c/I_c, gibt es genau eine besondere Farbe c* mit Quotient der Dimension eins.

**Ortsbindung. Hergeleitet, trägt.** In jeder Farbe gilt e₁ ∈ S_{c,P₁} und e₂ ∈ S_{c,P₂}, denn jedes Paket zeigt sich in allen drei Farben.
- *Verschiedene Paketpunkte, reguläre Farbe.* S_{c,P} = ⟨e₁⟩, S_{c,Q} = ⟨e₂⟩ und S_{c,P+Q} ⊆ ⟨e₁ + e₂⟩. Läge e₁ + e₂ an P, so ergäbe die Summe mit dem e₁-Vertreter einen e₂-Vertreter an P.
- *Gleiche Paketpunkte.* S_{c,P} = T, und an den beiden anderen inneren Punkten ist S = 0.

**Zählungen. Hergeleitet, nachgerechnet. Trägt.** Prüfpunkt 3, dritter Teil.
- *x_out = 15, verschiedene Punkte.* An jedem Punkt ist der Labelraum höchstens eindimensional, mit verschiedenen Erzeugern an verschiedenen Punkten. Genau zwei aktive Farben hätten dasselbe Nichtnulllabel an zwei verschiedenen Punkten, das geht nicht. Je linker Matrix ist also dim S_ℓ ≤ 1. Es gibt sechs linke Matrizen, also höchstens sechs aktive innere Ω.
- *x_out = 15, gleiche Punkte.* Zwei der drei Punkte tragen Label null, also auch der dritte wegen der Nullsumme. Es gibt kein aktives inneres Ω.
- *x_out = 14, verschiedene Punkte.* Die beiden regulären Farben haben je höchstens ein freies Bit mit verschiedenen Erzeugern, die besondere Farbe ist durch die Nullsumme bestimmt. dim S_ℓ = 2 verlangt also S_{c*,ℓ_{c*}} = T. Nach der Injektion trägt höchstens ein Punkt X* in c* den ganzen Raum T. Zu ℓ_{c*} = X* gehören genau zwei linke Matrizen. Also höchstens 2 · 2 + 4 · 1 = **8**.
- *x_out = 14, gleiche Punkte.* Beitragen können nur linke Matrizen mit einer regulären Farbe am Paketpunkt und c* an einem fremden Punkt, wo S_{c*,·} höchstens eindimensional ist. Das sind 2 · 2 = 4 Matrizen mit je dim ≤ 1, also höchstens **4**.
- **Nachgerechnet** (Anhang A, Block c): Ich zähle alle Belegungen der Teilräume S_{c,X} ⊆ T an den drei inneren Punkten in allen drei Farben, unter Paketbedingung und Schnittbedingungen, für jede Wahl von c*. Die Maxima sind 6 und 0 bei x_out = 15 sowie 8 und 4 bei x_out = 14. Ohne die Kollisionsinjektion sind es 12 und 8, wie Dots erste Gegenprobe.

**Bilanz.** Alle äußeren Ω sind inaktiv, innere inaktive gibt es nicht. Also gilt 17 ≤ 10 + 6 bzw. 8 + 8, beides 16. Widerspruch. Das schließt den früheren Unterfall ε = 1 ein, ohne das Ergänzungslemma.

### 1.5 §4: h = 5 und 6

**(4.1). Hergeleitet, trägt.** Prüfpunkt 4, erster Teil.
- Die Keilabbildung w_c(a ⊗ x) = a ∧ ℰ(x) ist linear auf A ⊗ X und tötet B_c, denn reine Pfade sind ausgerichtet. Also gilt λ_c w_c(v) = σ(Klasse von v) für jedes v ∈ D_c (übernommen, TZ §2), insbesondere für jede Farbkomponente ℓ_c ⊗ ρ_c eines Produkts.
- Die Kontraktion mit f ist i_f(a ∧ m) = f(a)m + a ⊗ f(m) (Charakteristik 2). Mit i_f σ(e_i) = P_i ⊗ γ_i und f(P_i) = 0 folgt
  λ_c(f(ℓ_c)ℰ(ρ_c) + ℓ_c ⊗ a_c) = Σ_i t_{ci} P_i ⊗ γ_i,
  und nach Division durch λ_c genau (4.1).
- An den Paketwerten selbst folgt a_{ic} = fℰ(r_{ic}) = γ_i/λ_c ∈ M_f. Mit λ = (s(s + t), t(s + t), st) stehen die Kehrwerte im Verhältnis t : s : s + t, also gilt a_{i1} = z a_{i0} und a_{i2} = (1 + z) a_{i0}.

**(4.2). Hergeleitet, trägt.** Kürzer als bei Dot:
- Aus den Gleichungen der Farben 0 und 1 liegen S₀ = p ⊗ s₀ und S₁ = q ⊗ s₁ ausgerichtet vor, mit a₀ = s₀ und a₁ = z s₁.
- Farbe 2 lautet (p + q) ⊗ (s₀ + z s₁) = (1 + z)(p ⊗ s₀ + q ⊗ s₁). Nach Koeffizienten von p und q getrennt gibt das z(s₀ + s₁) = 0 und s₀ + s₁ = 0, also s₀ = s₁.
- Daraus folgt a₁ = z a₀ und Z = q ⊗ a₀ = q ⊗ s₁ = S₁. Das ist eine Gleichheit in A ⊗ M zwischen binären Vektoren aus A ⊗ M_f.
- **Nachgerechnet** (Anhang A, Block d): Über GF(16) mit z ∉ {0, 1} und dim M = 1 ist das System genau bei s₀ = s₁ lösbar, und dann gilt a₁ = z a₀ und a₀ = s₁.
- Für die sechs Paket-Y habe ich (4.2) in allen drei Lagen der Nullfarbe einzeln nachgeprüft (**hergeleitet**). Bei Nullfarbe 2 ist Z = P_i ⊗ b_i = S₁. Bei Nullfarbe 1 ist Z = 0 = S₁. Bei Nullfarbe 0 ist a₀ = a_{i1} + a_{i2} = b_i, also Z = P_i ⊗ b_i = S₁.

**A ⊗ M_f = U. Hergeleitet, trägt mit Q2.** Prüfpunkt 4, zweiter Teil.
- *U ⊆ A ⊗ M_f.* Für einen äußeren reinen Pfad P ⊗ r gilt ℰ(r) = P ⊗ fℰ(r), und die äußeren reinen Rechten spannen X. Also dim₂ U ≤ 14.
- *Der Kreuzwert.* Z(Produkt) = Block (q, x) von (p, q) ⊗ (x, y) nach id ⊗ fℰ. Das ist linear auf dem Tensorraum, und Z(τ(a ⊗ b)) = a ⊗ fℰ(b). Der Ausgabekern liefert also ganz A ⊗ M_f.
- *Die Basis.* Übernommen aus (K2), (K3) in Fable m13 §6.1 und h3: Sie besteht aus Paargliedern, den sechs Paket-Y und den Ω, und jeder inaktive Kernterm ist ein Ω.
  - Ein Paarglied hat Z ∈ {0, P ⊗ fℰ(r)} = {0, f(P)ℰ(r)} ⊆ U.
  - Ein inaktives äußeres Ω hat Z ∈ U. Liegt sein Innenpunkt in Farbe 2, so ist Z = ℓ₁ ⊗ α = ℰ(ρ₁). In Farbe 0 ist Z = 0. In Farbe 1 ist Z = ℓ₀ ⊗ a₀ + ℓ₂ ⊗ a₂.
  - Alle aktiven Produkte sind innen und haben Z = S₁(t), linear im Label.
- *Abschluss.* Jedes Element von τ(A ⊗ X) ⊆ ker Π ist eine Kombination von Basisprodukten mit Labelsumme null (Labels sind linear auf R, Paare und inaktive Ω haben Label null). Der aktive Anteil von Z ist also S₁(0) = 0, und A ⊗ M_f ⊆ U. Es folgt 3h ≤ 14, also h ≤ 4.

**Ohne binäre ℰ. Hergeleitet, trägt.** Prüfpunkt 4, dritter Teil. Gebraucht werden nur:
- die Ausrichtung reiner Pfade;
- das gemeinsame α inaktiver Ω (übernommen, pi-vier §2, auch über F);
- P4 und die Keilgleichung mit drei verschiedenen λ_c.

Binarität und das Ergebnis von h3 §4.1 (h ≤ 6) gehen nicht ein. Bei h = 4 ist σ = 0, also S₁ = 0, und der Schluss gibt 12 ≤ 14, ohne Widerspruch. Die alte Schätzung „aktiver Beitrag höchstens eins“ (pi-vier §2, h3 §4.1) war also grob. Der aktive Beitrag ist genau null, sobald man die Labels mitführt.

### 1.6 §6: β = w, κ₀ ≤ 11

**Punktdirektheit, dim Z = 9. Hergeleitet, trägt.**
- Eine Basis P_j ⊗ u_j von B_c aus reinen Pfaden hat bei β_c = w_c unabhängige u_j. Für einen reinen Pfad P ⊗ w = Σ c_j P_j ⊗ u_j gibt der Koeffizient bei u_j c_j P_j = (w)_j P, also c_j = 0 für P_j ≠ P. Damit ist W_{c,P} = ⟨u_j : P_j = P⟩, direkt über P.
- Z ist der Kern von W₀ ⊕ W₁ ⊕ W₂ → X. Mit Σ W_c = X (P4) folgt dim Z = 23 − 14 = 9.
- Eine Relation Σ_T (x_i, y_i) = 0 gibt in jeder Farbe Σ ρ_{i,c} = 0 mit ρ_{i,c} ∈ W_{c,ℓ_{i,c}}. Nach der Punktdirektheit zerfällt sie in Gruppenrelationen (Farbe, Punkt).

**Das Geradenargument mit (K4). Hergeleitet, trägt mit Q3.** Prüfpunkt 5, erster Teil.
- (K4) übernommen aus Fable m13 §6.1: Die Klassen [ℓ_a ⊗ ρ_b] mod B^E der inaktiven Kernterme sind unabhängig. Nach Fable m13 §9 gilt (K4) bei m = 14 unverändert.
- Für ein inaktives Ω auf der Geraden N ist R_Ω: N → X, ℓ_c ↦ ρ_c, linear. Weil ℓ_c ⊗ ρ_c ∈ B^E, ist (p, q) ↦ p ⊗ R_Ω(q) mod B^E alternierend auf N. Sein Wert an zwei verschiedenen Punkten ist die Klasse des Ω.
- Für R_N = Σ R_Ω ist die Summe der Klassen auf N gleich β_{R_N}(p, q). Hat R_N einen Kernpunkt p ≠ 0, so ist sie q ⊗ R_N(p) = 0, gegen (K4). Also ist R_N an allen drei Punkten nichtnull. Dots Zusatz „bei Rang eins …“ ist ein Sonderfall davon und entbehrlich.

**„Kein Punkt auf genau einer Geraden“. Hergeleitet, nachgerechnet, trägt.** Prüfpunkt 5, zweiter Teil.
- Die Summe der Gruppenrelationen am Punkt P über alle Farben gibt Σ_{N ∋ P} R_N(P) = 0. Ein Punkt auf genau einer getroffenen Geraden hätte R_N(P) = 0.
- Die fehlenden Geraden sind unter „zwei fehlende → dritte durch ihren Schnittpunkt fehlt“ abgeschlossen. Dual ist das ein Teilraum der Dualebene: leer, ein Punkt, eine Gerade (ein Büschel) oder alles.
- **Nachgerechnet** (Anhang A, Block e): Unter allen 127 nichtleeren Geradenmengen haben genau die mit 4, 6 oder 7 Geraden keinen Punkt auf genau einer. Die sieben Vierermengen sind die Komplemente der Büschel.
- *Verklebung.* Im Viererfall setze R(P) = R_N(P) für die beiden Geraden durch P ≠ v. Sei d_P = R(P + v) + R(P) für P ∈ L₀ = ⟨1, 2⟩. Linearität auf {1, 6, 7}, {2, 5, 7} und {1, 2, 3} gibt d₃ = d₂ und d₃ = d₁. Die vierte Gerade {3, 5, 6} ist dann automatisch verträglich. Also ist R linear. Dots Satz nennt nur eine der beiden Gleichungen; sein Prüfer zählt die Verklebungen vollständig.
- **Nachgerechnet:** An allen sieben Büscheln gibt es genau acht verträgliche Skalarkarten, alle linear.
- Σ_{P ≠ 0} P ⊗ R(P) = 0 gilt für jedes lineare R (**nachgerechnet** an allen 512 R, von Hand: Σ_P P_j P_k ist gerade), also liegt auch v ⊗ R(v) in B^E. Die vier Normalen der Geraden ohne v sind die affine Ebene {n : n(v) = 1}, ihre Summe ist null (**nachgerechnet**). Die vier Klassensummen ergeben also null, gegen (K4). Folglich trifft T mindestens sechs Geraden.

**Färbungsschranke. Hergeleitet, nachgerechnet, trägt.** Prüfpunkt 5, dritter Teil.
- Ein inaktives Ω hat drei nichtnullige Rechten. Bei ρ_c = 0 wären die beiden anderen gleich und gäben zwei reine Pfade über einer Geraden in zwei Farben, gegen f₁.
- Jede berührte Gruppe hat also mindestens zwei Stellen. Bei sechs Stellen auf sechs verschiedenen Geraden trägt jeder Punkt zwei oder drei davon, und zwar alle in derselben Farbe.
- Jede getroffene Gerade ist dann bunt. Die Zahl bunter Geraden ist höchstens a · b ≤ 4 (Paare aus den beiden kleinsten Klassen bestimmen die Gerade).
- **Nachgerechnet:** Das Maximum über alle 3⁷ Färbungen ist 4.

**Griesmer-Form bei Dimension κ₀ − 9. Hergeleitet, nachgerechnet, trägt.** Prüfpunkt 5, vierter Teil.
- Der Relationscode hat Länge κ₀, Dimension b ≥ κ₀ − 9 und Mindestabstand d ≥ 7. Die Griesmer-Schranke n ≥ Σ_{j<b} ⌈d/2^j⌉ ist Literatur (übernommen), wächst in b und d, und ihr Einsatz mit der Untergrenze b = κ₀ − 9 ist zulässig.
- Die Werte sind g(1) = 7, g(2) = 11, g(3) = 13 und g(b) = b + 10 für b ≥ 3.

**Die übernommene Grenze κ₀ ≤ 14 (K5). Hergeleitet: nicht nötig (Q3).** Prüfpunkt 5, fünfter Teil.
- Für jedes κ₀ ≥ 12 ist b ≥ 3, und die Schranke verlangt κ₀ ≥ b + 10 ≥ κ₀ + 1. Das gilt für alle κ₀, nicht nur für 12, 13 und 14. κ₀ ≤ 11 folgt also ohne (K5).
- κ₀ = 11 schließt die Schranke nicht aus, ein [11, 2, 7]-Code existiert (**nachgerechnet**, Anhang A).
- **Nachgerechnet** (Anhang A, Block e): Bei dim Z = 9 und d ≥ 7 erlaubt Griesmer genau κ₀ ≤ 11.

Damit gilt: mindestens sechs aktive Ω, sofern β = w in allen drei Farben. Das gilt unabhängig von σ und h, denn §6 benutzt weder ℰ noch Labels.

## Teil 2: Was sich ergibt

Drei vermutete Punkte, keine ausgeführten Beweise.

**V1 (Außenrest, binär: h = 4, σ = 0). Vermutet.**

Hergeleitet in Skizze:
- Bei σ = 0 hat jedes Ω, auch ein aktives, dasselbe α in allen drei Farben. Denn ℰ(ρ_c) = ℓ_c ⊗ α_c, und (ℓ₀ + ℓ₁) ⊗ α₂ = ℓ₀ ⊗ α₀ + ℓ₁ ⊗ α₁ erzwingt α₀ = α₁ = α₂.
- Für jede Ebene L durch die Paketpunkte gilt (f ⊗ id)(D_c) = X_c, denn die Paketwerte liegen an Punkten in L. Schritt (4) von Satz C, also Σ x ∈ X_d, gilt deshalb auch für äußere *aktive* Ω.
- Die Normalenprojektion auf L ⊗ M kommt also von allen äußeren Ω an ihrem Innenpunkt.
- Was bricht: Die Innenkomponente eines äußeren aktiven Ω ist ein einfacher Vertreter R ⊗ z mit Label t ∈ S_{c,R} ∖ 0, also nicht in I.

Vermutung: Der Hebel ist die Innenmaschine von §§2–3 relativ zu J = I + Σ_{c,R ∈ L} R ⊗ (Vertreter von S_{c,R}) statt I. Δ ist auf J definiert, weil bei σ = 0 die Vertreter ausgerichtet sind. Die Kollisionsinjektion beschränkt dim J/I durch die Labelräume S_{c,R}. Eine §2.1-Fassung von Satz C sollte dann *alle* äußeren Ω an einer Stelle (c, R) durch dim W_{c,R} + dim S_{c,R} plus einen kleinen Defekt beschränken. Zusammen mit §6 (mindestens sechs aktive bei β = w) und der Wahl einer Ebene L mit möglichst wenigen äußeren aktiven Ω müsste die Bilanz 17 ≤ … die Masken aus §7 erheblich kürzen.

Nach meiner Lesung benutzen §§5 und 7 die globale Kopplung über Δ, G/I und die Injektion nicht. Ihre Tests sind farbweise lokal (DP) oder an K gebunden. Genau diese Kopplung nennt Dot als Hängestelle.

Für §8 (σ ≠ 0) bleibt der Schritt aus §4 nur modulo U gültig: Der unbekannte Teil der äußeren Diagonalen ist ℰ(ρ_c) ∈ U. Dort ist die Hängestelle die Lage von U, nicht die Labels.

**V2 (§4 bei H5 und H6). Vermutet: trägt, wo die Bausteine vorliegen.**

Der Schluss in 1.5 braucht nur:
- (a) eine Ebene L, die alle Punkte der Defekterzeuger enthält, mit allen aktiven Produkten in L;
- (b) die Keilgleichung λ_c ℓ_c ∧ ℰ(ρ_c) = σ(t_c) mit drei verschiedenen λ_c und Kontraktion i_f σ(e) = P ⊗ γ, P ∈ L;
- (c) P4, also U ⊆ A ⊗ M_f;
- (d) die Basiszusammensetzung mit (K3).

Dann ist der aktive Kreuzwert exakt linear im Label, und es gilt 3h ≤ dim U ≤ 14.

Bei H5 mit (0,1,1) und θ = 1 (ein Paket, zusätzliche Y-Klasse) gäbe das im Unterfall „alle aktiven Ω in L“ h = 4, also die Binarität von ℰ. Genau dort fehlte normalen §8 („bei 14 fehlt wie in H4 eine Dimension“) eine Dimension. Voraussetzung ist, dass auch der Punkt der Y-Klasse in L liegt.

Bei (1,1,1) mit k_H = 11 ist ℰ nicht surjektiv. Dann ist schon h ≥ 4 neu zu begründen.

Bei H6 sind die Defekterzeuger keine Pakete. Ob (a) und (b) dort in dieser Form gelten, habe ich nicht geprüft.

**V3 (§6 bei H5 und H6; Verschärfung bei H4). Vermutet; Arithmetik nachgerechnet.**

- §6 überträgt sich nicht wörtlich. Bei β = w und Σ W_c = X ist dim Z = β − 14: 10 bei H5 (β = 24), 11 und 12 bei H6 (β = 25 und 26). Mit d ≥ 7 gibt Griesmer dort keine Schranke für κ₀ (**nachgerechnet**, Anhang A, Block e). Die Schranke greift nur bei dim Z ≤ 9.
- Vermutung: Fables Lemma R3 (S) aus Fable a10 §5 überträgt sich:
  - (G) gilt hier über f₁ (1.6).
  - S1 lautet hier Σ_{P,c} dim(W_{c,P} ∩ U′) ≤ dim V ∩ (A ⊗ U′)³ ≤ f_{j′} ≤ 2j′ − 1. Das gilt bei m = 14 für alle j′ ≤ 14 (übernommen, kappa E6: f₁₂ = 22, f₁₃ = 24, f₁₄ = 27).
- Dann hätte jede Relation mindestens neun Stellen (Fable a10, Satz 2, dessen Aufzählung nur (L), (G) und (S) benutzt). Mit d ≥ 9 gibt Griesmer (**nachgerechnet**):

  | Zweig | dim Z | κ₀ ≤ |
  |---|---:|---:|
  | H4 | 9 | 10, also mindestens sieben aktive Ω |
  | H5 | 10 | 11 |
  | H6, π′ = 2 | 11 | 12 |
  | H6, π′ = 1 | 12 | 14, für das von kappa §3 benötigte κ₀ ≤ 11 nicht genug |

  Offen ist, ob die untere Schranke im Beweis von R3 (Rang |T′| − λ im Summationskern) ohne Fables Straffheit (T3) trägt.

## Anhang A: Nachrechnung

Das Skript läuft mit `python3 -I` in einigen Sekunden, nur mit der Standardbibliothek. Ausgabe:

```
2.1: outer points one relation, outer squares independent: ok
2.2: translation pairing, cases 168
3: points distinct x_out=15 max 6 x_out=14 max 8 without injection 12
3: points equal x_out=15 max 0 x_out=14 max 4 without injection 8
4: (4.2) algebra over GF(16), consistent cases 224
6: hit-line sets with no point on exactly one hit line: sizes [4, 6, 7] four-line sets 7
6: gluing on all seven pencils ok, four normals sum to zero
6: sum of P(x)R(P) over the Fano points vanishes for all 512 linear R
6: max rainbow lines over all 3^7 colourings 4
6: d>=7 dim Z=9: kappa0 allowed by Griesmer up to 11
6: d>=7 dim Z=10: kappa0 allowed by Griesmer up to unbounded
6: d>=7 dim Z=11: kappa0 allowed by Griesmer up to unbounded
6: d>=7 dim Z=12: kappa0 allowed by Griesmer up to unbounded
6: d>=9 dim Z=9: kappa0 allowed by Griesmer up to 10
6: d>=9 dim Z=10: kappa0 allowed by Griesmer up to 11
6: d>=9 dim Z=11: kappa0 allowed by Griesmer up to 12
6: d>=9 dim Z=12: kappa0 allowed by Griesmer up to 14
6: [11,2,7] code exists
```

„unbounded“ heißt: Für jedes b bis 29 ist b + dim Z ≥ g(b), Griesmer allein gibt also keine Schranke.

```python
import itertools
PTS = range(1, 8)
LINES = sorted({frozenset((a, b, a ^ b)) for a in PTS for b in PTS if a != b}, key=sorted)
assert len(LINES) == 7

def rank(vs):
    basis = []
    for v in vs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    return len(basis)

def sq(p):
    return sum(1 << (3 * i + j) for i in range(3) for j in range(3) if (p >> i) & 1 and (p >> j) & 1)

# (a) section 2.1: four outer points have exactly one relation; four outer squares independent
for L in LINES:
    out = [p for p in PTS if p not in L]
    rels = [s for s in itertools.product((0, 1), repeat=4) if any(s) and
            (lambda acc: acc == 0)(__import__('functools').reduce(lambda a, b: a ^ b, [u for u, e in zip(out, s) if e], 0))]
    assert rels == [(1, 1, 1, 1)]
    assert rank(sq(u) for u in out) == 4
print('2.1: outer points one relation, outer squares independent: ok')

# (b) section 2.2: translation pairing covers each outer point once
cnt = 0
for L in LINES:
    out = [p for p in PTS if p not in L]
    for R, R2 in itertools.permutations(L, 2):
        a = R ^ R2
        pairs = {frozenset((u, u ^ a)) for u in out}
        assert len(pairs) == 2
        for reps in itertools.product(*[sorted(p) for p in pairs]):
            hit = []
            for u in reps:
                hit += [u ^ R, u ^ R2]
            assert sorted(hit) == sorted(out)
            cnt += 1
print('2.2: translation pairing, cases', cnt)

# (c) section 3: label capacities
SUB = [(), (1,), (2,), (3,), (1, 2, 3)]
def span(s):
    return set(s) | {0}
def inter_dim(s, t):
    n = len(span(s) & span(t))
    return {1: 0, 2: 1, 4: 2}[n]
def capacity(Lpts, S):
    tot = 0
    for perm in itertools.permutations(Lpts):
        n = 0
        for t0 in span(S[0][perm[0]]):
            for t1 in span(S[1][perm[1]]):
                if t0 ^ t1 in span(S[2][perm[2]]):
                    n += 1
        tot += {1: 0, 2: 1, 4: 2}[n]
    return tot
def run(equal, special, inj=True):
    if equal:
        P1 = P2 = 1; Lpts = (1, 2, 3)
    else:
        P1, P2 = 1, 2; Lpts = (1, 2, 3)
    best = 0
    percol = []
    for c in range(3):
        opts = []
        for a in itertools.product(SUB, repeat=3):
            d = dict(zip(Lpts, a))
            if 1 not in span(d[P1]) or 2 not in span(d[P2]):
                continue
            lim = 1 if c == special else 0
            if c == special and not inj:
                lim = 2
            if all(inter_dim(d[x], d[y]) <= lim for x, y in itertools.combinations(Lpts, 2)):
                opts.append(d)
        percol.append(opts)
    for S in itertools.product(*percol):
        best = max(best, capacity(Lpts, S))
    return best
for equal in (False, True):
    r15 = run(equal, None)
    r14 = max(run(equal, s) for s in range(3))
    r14f = max(run(equal, s, inj=False) for s in range(3))
    print('3: points', 'equal' if equal else 'distinct', 'x_out=15 max', r15, 'x_out=14 max', r14, 'without injection', r14f)

# (d) section 4: algebra over GF(16), z not in {0,1}: solvable iff s0 == s1
def gmul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a & 16: a ^= 0b10011
    return r
ok = 0
for z in range(2, 16):
    for s0 in range(16):
        for s1 in range(16):
            # unknown a0,a1 in GF(16) (M of dimension one); p,q independent, so the
            # three tensor equations split into coefficients of p and q
            sols = [(a0, a1) for a0 in range(16) for a1 in range(16)
                    if a0 == s0 and a1 == gmul(z, s1)
                    and (a0 ^ a1) == gmul(1 ^ z, s0)       # coefficient of p in colour 2
                    and (a0 ^ a1) == gmul(1 ^ z, s1)]      # coefficient of q in colour 2
            assert (len(sols) == 1) == (s0 == s1)
            if sols:
                a0, a1 = sols[0]
                assert a1 == gmul(z, a0) and a0 == s1
                ok += 1
print('4: (4.2) algebra over GF(16), consistent cases', ok)

# (e) section 6
inc = lambda P, H: sum(1 for N in H if P in N)
valid = []
for k in range(1, 8):
    for H in itertools.combinations(LINES, k):
        if all(inc(P, H) != 1 for P in PTS):
            valid.append(H)
sizes = sorted({len(H) for H in valid})
four = [H for H in valid if len(H) == 4]
assert all(len({P for P in PTS if inc(P, H) == 0}) == 1 for H in four)
print('6: hit-line sets with no point on exactly one hit line: sizes', sizes, 'four-line sets', len(four))
# gluing: scalar maps R_N : N -> F2 linear on the four lines not through v, agreeing at the six points
glued = 0
for v in PTS:
    H = [N for N in LINES if v not in N]
    lin = []
    for N in H:
        a, b = sorted(N)[:2]
        lin.append([{a: x, b: y, a ^ b: x ^ y} for x in (0, 1) for y in (0, 1)])
    comp = []
    for maps in itertools.product(*lin):
        val = {}
        good = True
        for m in maps:
            for P, x in m.items():
                if val.setdefault(P, x) != x:
                    good = False
        if good:
            comp.append(val)
    assert len(comp) == 8
    for val in comp:
        # extends to a linear functional on F2^3
        assert any(all(val[P] == bin(P & w).count('1') % 2 for P in val) for w in range(8))
    glued += 1
    # normals of the four lines sum to zero
    s = 0
    for N in H:
        w = next(w for w in range(1, 8) if all(bin(P & w).count('1') % 2 == 0 for P in N))
        s ^= w
    assert s == 0
print('6: gluing on all seven pencils ok, four normals sum to zero')
# sum_P P (x) R(P) = 0 for linear R : F2^3 -> F2^3
for Rm in itertools.product(range(8), repeat=3):
    R = lambda P: Rm[0] * (P & 1) ^ Rm[1] * ((P >> 1) & 1) ^ Rm[2] * ((P >> 2) & 1)
    acc = 0
    for P in PTS:
        acc ^= sum(1 << (3 * i + j) for i in range(3) for j in range(3) if (P >> i) & 1 and (R(P) >> j) & 1)
    assert acc == 0
print('6: sum of P(x)R(P) over the Fano points vanishes for all 512 linear R')
mx = 0
for col in itertools.product(range(3), repeat=7):
    c = dict(zip(PTS, col))
    mx = max(mx, sum(1 for N in LINES if len({c[P] for P in N}) == 3))
print('6: max rainbow lines over all 3^7 colourings', mx)
def gries(b, d):
    s, j = 0, 0
    while j < b:
        s += -(-d // (2 ** j)); j += 1
    return s
for d in (7, 9):
    for dZ in (9, 10, 11, 12):
        allowed = [b + dZ for b in range(0, 30) if b + dZ >= gries(b, d)]
        print('6: d>=%d dim Z=%d: kappa0 allowed by Griesmer up to' % (d, dZ),
              'unbounded' if allowed[-1] == 29 + dZ else max(allowed))
# an [11,2,7] code exists, so Griesmer alone cannot exclude kappa0 = 11
g1 = 0b11111110000; g2 = 0b00001111111
assert min(bin(x).count('1') for x in (g1, g2, g1 ^ g2)) == 7
print('6: [11,2,7] code exists')
```

Block (c) kodiert die Labels e₁ = 1, e₂ = 2, e₁ + e₂ = 3 und die Teilräume von T als Listen ihrer Nichtnullelemente. Die Paketbedingung lautet e₁ ∈ S_{c,P₁} und e₂ ∈ S_{c,P₂} in jeder Farbe. Reguläre Farben haben paarweise triviale Schnitte, die besondere Farbe Schnitte der Dimension ≤ 1. Die Kapazität ist Σ dim S_ℓ über die sechs Anordnungen der drei inneren Punkte. Block (d) prüft nur die skalare Algebra hinter (4.2), nicht das Modell.

## Gelesen, Offenlegung, Verbrauch

**Gelesen:**
- `CLAUDE.md` und der Auftrag;
- `PROTOKOLL.md`: nur Überschriften; Anfang von `STATUS.md`, Ende von `LOG.md`;
- `chatgpt-14-3-h4.md` ganz, mit `run.sh`-Lauf;
- meine Gegenlesung zu überschuss ganz, `chatgpt-14-3-ueberschuss.md` ganz, `auftrag-chatgpt-14-3-h4.md`;
- `opus-14-3-h3.md` ganz, `opus-14-3-kappa.md` §§0–4.1, `opus-14-3-normalen.md` §§7–10;
- pi-vier §§1–5, TZ §§1–4;
- Fable m13 §6.1 und §9, Fable a10 §5 (Lemma R1 bis Satz 2);
- die Dateiliste von `versuche/` und den Kopf von `V-M1415-moonshot-restprofile.md`. Kein Eintrag betrifft den Innenfall von H4.

**Offenlegung:**
- Aus dem Projektgedächtnis war nichts eingeblendet. Prüfurteile habe ich keine übernommen.
- Dots Prüfer liest Kopien gelesener Dateien aus seinem Ordner. Ich habe die Originale gelesen.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke: Dots `run.sh` (47 Sekunden) und das Skript aus Anhang A (einige Sekunden).
