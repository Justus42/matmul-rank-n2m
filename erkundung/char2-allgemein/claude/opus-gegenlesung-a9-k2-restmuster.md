Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von `chatgpt-a9-k2-restmuster.md` (KR1–KR5, §3)

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| KR1 | trägt | Keine Korrektur. Der Leitkoeffizientenschluss stimmt wörtlich mit TK5′(a) der früheren Gegenlesung überein. Der zweite Teil (Λ-Geraden mit E-Parameter v oder w nur an P_v, P_w, und dort nur im Zweierblock) benutzt die gemeinsame Palette {u,v,w}. Sie gilt im Vollkollisionsschema für alle sechs Geraden. |
| KR2 | trägt | Kleine Präzisierung: „Mehr als zwei Λ-Richtungen sind durch SE1 ohnehin ausgeschlossen“ ist falsch zitiert. SE1 macht Zentren außerhalb E skalar. Richtig ist: Das Argument für zwei Richtungen gilt für jedes Paar unter drei. Oder: M_{P_σ} ist nach TK5′(3) nicht skalar und hat deshalb höchstens zwei Eigenlinien. Abgleich mit TK5′(3) stimmig, Formel 6−a−b stimmt, das E-lokale Schema ist E-lokal stimmig (Zufallsdaten §7). |
| KR3 | trägt | Keine Korrektur. Wichtig für die Reichweite: M(v)=0 an den B-Blättern braucht τ_B=v an *beiden* B-Blättern, also die Vollkollision an B. |
| KR4 | trägt | Keine Korrektur. Außerhalb E bleibt nach der Kontraktion nur B. Der A-Block fällt aber wegen M_A(v)=0 weg, nicht wegen der Kontraktion. Die Kontraktion beseitigt nur die A-Blätter und die Λ-Richtungen mit E-Parameter v. Nebenbei folgt auch b₀′=0. |
| KR5 | trägt | Keine Korrektur. Der Lift benutzt nur die Injektivität von pr_E auf V∞ und w_L∈V∞. Die Fernvektor-Kontraktion aus GS §2 wird anders als in der Schlussbemerkung des Berichts gar nicht gebraucht. |
| §3 (K₃, 2+1+0, skalar) | trägt | Keine Korrektur. Zu ergänzen: Die Palette {u,v,w} gilt für alle sechs Geraden, die Blöcke außerhalb E sind genau A, B, C und die drei Blätter, und w_AC ist der einzige Summand. |

**hergeleitet (Prosa)** — Gesamturteil: Ich finde keinen Fehler in der Schlusskette. Unter den Eingängen gilt: Die sechs K₂-Restmuster (a,b) mit a+b≤2 im Vollkollisionsschema und das skalare K₃-Vollkollisionsrestmuster (2+1+0) führen zu K₂(v)=M(v)k=0. Das widerspricht ρ=3. Eingänge sind TK4 (über TK3), SE1, TK1, EI, FE, DQ C9/C10 und RE §1. Der tragende Mechanismus ist einfach und robust. Bei x=v verschwindet M(v) an A und an allen B-Blättern. Die Kontraktion von π₀K₂(v)=0 mit A^[2] tötet alle Geraden durch A. Übrig bleiben die zwei Vektoren B und P_v in F³, und die sind unabhängig. Das erzwingt d=0. Der Rest ist der Lift über den Isomorphismus pr_E und eine Blattprojektion. Die Gegenproben in §7 zeigen, dass beide Bausteine nötig sind: die Wahl A^[2] und die Vollkollision an den B-Blättern. **offen** — Teilkollisionen gehören nicht zur Restliste und bleiben unberührt (§8). Die Reichweite ist an TK3/TK4 gebunden.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit `0d87a7816c81b3a6c81fdf9631659fe4d3e33a13`. Gelesen (Blob-Präfix):

| Kürzel | Datei | Umfang, Blob |
|---|---|---|
| Auftrag | `erkundung/char2-allgemein/claude/auftrag-opus-gegenlesung-a9-k2-restmuster.md` | ganz |
| — | `CLAUDE.md` | ganz (eingeblendet), `1152cc52` |
| KR | `erkundung/char2-allgemein/claude/chatgpt-a9-k2-restmuster.md` | ganz, `f4a054a6` |
| TK | `erkundung/char2-allgemein/claude/chatgpt-a9-tau-kollisionen.md` | ganz, `7c61ac44` |
| OT | `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-tau-kollisionen.md` | §1, §2, §5; dazu Kopftabelle und Gesamturteil (Zeilen 1–14), `9067a62e` |
| SE | `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` | ganz, `1e95031b` |
| RE | `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` | Kopf, §0 bis §4 (mehr als §1–§3), `9ce2f048` |
| DQ | `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` | §2 bis §5, `d4f2451e` |

**hergeleitet (Prosa)** — Offenlegung: Bei OT habe ich über §1, §2, §5 hinaus die Kopftabelle mit Gesamturteil gelesen, außerdem per Suche die Liste der Abschnittsüberschriften. Bei RE habe ich mit einem Zeilenbereich auch Kopf, §0 und §4 mitgelesen. Keine dieser Stellen geht als Eingang in ein Urteil ein, ausgenommen die Notation aus RE §0. Keine Datei `pruefung-*.md`, kein `LOG.md`, kein `STATUS.md`, nichts unter `pruefvermerke/`, kein Lagebild und keine Übergabe geöffnet. Kein Projektgedächtnis eingeblendet. Verbrauch: kein Subagent, keine Fremdmodell-Anfrage. Ein Rechenblock von wenigen Minuten (Python, GF(2¹⁶), eigener Code, Anhang).

**übernommen (Quelle)** — Notation wie KR §0, SE §0, RE §0, DQ C7–C15. Charakteristik 2. V=⊕_P X_P, X_P=P²⊗G_P, G_P⊆(P^[2])⊥, P₀=1. π₀(P²⊗g)=P⊗g, V∞=ker π₀, k∈ker B, K₂(x)=M(x)k∈V∞, M(x)=x²I+xT+N blocktreu. pr_E:V∞→X_E ist ein Isomorphismus (SE §1.1). w_L∈V∞ hat genau an den drei Markierungen von L nichtnullige Komponenten. Im K₂-Vollkollisionsschema gilt r_A={u,v}, r_B={u,w}, τ_A=w an allen A-Kanten, τ_B=v an allen B-Kanten, AB mit E-Parameter u. a bzw. b zählen die A-Blätter mit E-Parameter v bzw. die B-Blätter mit E-Parameter w.

**hergeleitet (Prosa)** — Nachzählung der Restliste (KR §0): Aus den Wurzelregeln folgt m(v)=6−a, m(w)=6−b, m(u)=a+b. TK3 erlaubt höchstens zwei Parameter mit m≥3. Also a+b≤2, und v,w sind eigene Markierungsparameter von E. Das ergibt genau die sechs Paare der Eingangstabelle. Die Zählung der E-Blockpunkte in KR §0 stimmt ebenfalls: Bei m_E=2 sind sechs Blockpunkte transversal (DQ C9). Ein Zweierblock ist stets markiert und transversal (DQ §2 vor C9). Daher gibt es 8 minus Zahl der Zweierblöcke Blockpunkte, also sechs, sieben oder acht.

## 1. KR1

**hergeleitet (Prosa)** — z_E∈X_E, weil E nichtdefekt ist. Die transversalen Bilder der Blockanteile von z_E=λ_Ea_E²⊗ν_E sind Vielfache μ_P·ev₄(P) und summieren sich zu null. Sind alle null, liegt a_E^{⊗2} im Spann von P_v^{⊗2}, P_w^{⊗2}. Dann ist [a_E]∈{P_v,P_w} (reines Quadrat im Spann zweier Quadrate, DQ §3.1 nach C15). Das widerspricht FE. Sind eins bis fünf nichtnull, widerspricht das DQ C10. Also sind es mindestens sechs, und bei sechs transversalen Punkten heißt das: alle. **Charakteristik 2:** Das Rangargument für das reine Quadrat braucht keine Division durch zwei. Das ist wörtlich OT §5 (a). Trägt.

**hergeleitet (Prosa)** — Unmarkierte E-Blöcke sind Einerblöcke, weil Zweierblöcke stets markiert sind. Dort spannt z_{E,P}≠0 den Block. h_E(v) liegt ganz in X_{P_v}, h_E(w) ganz in X_{P_w}. Wegen der direkten Blockzerlegung folgt M_P(v)=M_P(w)=0, also M_P(x)=(x+v)(x+w). Das ist TK5′(1). Ein eigener Markierungs-Einerblock hat G_P=Fν_E und trägt keine Λ-Markierung. Aus ν_L=cν_E folgt nämlich, dass c ein Quadrat ist (Koordinate mit n_{E,i}≠0), und dann n_L∝n_E. **Charakteristik 2:** Diese Frobeniusinjektivität gilt auch über nichtperfekten Körpern.

**hergeleitet (Prosa)** — Für den Schluss „E-Parameter v oder w nur an P_v, P_w, dort nur im Zweierblock“ braucht man die Wurzelmengen an der E-Markierung. Sie lauten {v,w}, {u,w}, {u,v} für E-Parameter u, v, w (EI). Das setzt voraus, dass jede der sechs Geraden die Palette {u,v,w} trägt. Im Vollkollisionsschema ist das so: AB hat (τ_A,τ_B,τ_M)=(w,v,u). Ein A-Blatt hat τ_A=w und {τ_Z,τ_M}=r_A={u,v}. Ein B-Blatt hat τ_B=v und {τ_Z,τ_M}={u,w}. Ohne Palette liefert TK5′(2) dieselbe Aussage in der Form „Außenpaar {v,w}“. Trägt.

## 2. KR2

**hergeleitet (Prosa)** — Kapazität. Am Zweierblock P_v mit zwei Λ-Richtungen d₁,d₂ ist M(v)z=ce mit e=P_v²⊗ν_E, und e ist zu keinem d_i proportional. Also sind beide Koordinaten von z und beide Eigenwerte π_i(v) nichtnull. M(w)z=0 erzwingt π₁(w)=π₂(w)=0. In der Palette heißt das π₁=π₂={u,w}, also bei beiden Geraden E-Parameter v. Das sind A-Blattgeraden. Zwei verschiedene schneiden sich schon in A und können sich nicht auch auf E treffen. Trägt. Zweiter, unabhängiger Weg über TK5′(3): Zwei Richtungen an P_σ müssen *verschiedene* Paare haben, die beide σ′ und keines σ enthalten. In der Palette gibt es nur eines, nämlich {σ′, dritter Wert}. Widerspruch, ohne Geometrie. Präzisierung: Bei drei Richtungen greift das Argument auf jedes Paar. Alternativ ist M_{P_σ} nach TK5′(3) nicht skalar und hat höchstens zwei Eigenlinien. Der Hinweis auf SE1 trägt dafür nicht, SE1 betrifft die Zentren außerhalb E.

**hergeleitet (Prosa)** — Abgleich mit TK5′(3): TK5′(3) ist die palettenfreie Aussage (höchstens zwei, mit Paarbedingungen). KR2 ist ihre Spezialisierung auf die Palette {u,v,w}. Das deckt sich mit der Folgerung in OT §5 („Jeder eigene Zweierblock trägt also höchstens eine Palettengerade“). Kein Widerspruch zwischen den Texten.

**hergeleitet (Prosa)** — Sechs Plätze. Plätze sind die unmarkierten Einerblöcke (Kapazität eins) und die eigenen Zweierblöcke (Kapazität eins nach Kapazitätsschritt). Ihre Zahl ist die Zahl der transversalen Punkte, also sechs. Sechs E-Markierungen füllen jeden Platz genau einmal. Am eigenen Zweierblock bilden z_{E,P} und ℓ_P eine Basis, denn M(σ)z∈Fe∖0 und M(σ)ℓ∈Fℓ. Die gemeinsame Kerndimension je Block habe ich nachgerechnet. Am Zweierblock P_σ mit Basis z,ℓ und e=αz+βℓ (α,β≠0) liegt γz+δℓ in ker M(σ) genau bei γ=0 und δπ(σ)=0. Es liegt in ker M(σ′) genau bei δπ(σ′)=0. Der gemeinsame Kern ist also Fℓ genau bei π={v,w} (E-Parameter u), sonst null. Am eigenen Einerblock ist er null, am unmarkierten Einerblock eins. Summe 6−a−b. Die Formel trägt (Tabelle in §7). Anmerkung: KR3–KR5 brauchen die Formel nicht, nur die Bildbeschreibung an P_v, P_w.

**hergeleitet (Prosa)** — E-lokales Schema (nur Stimmigkeit). Die einzige Transversalrelation s=Σd_ie_i hat alle d_i≠0 (sechs Punkte, je fünf unabhängig nach C10), und s liegt in U_E=Γ²(ker n_E)⊗Fν_E. Kontraktion mit A^[2] gibt n_E(A)²S=d₅n₅(A)²P₅²+d₆n₆(A)²P₆². Daraus folgt S≠0 vom Rang zwei und nicht alternierend. **Charakteristik 2:** Die Diagonalform φ↦S(φ,φ) ist das Quadrat einer Linearform. Sie hat höchstens eine Nullrichtung R₀. Der gemischte Koeffizient B_s(P,Q)=S(ann Q, ann P) verschwindet bei festem P für höchstens ein Q. Die Wahl unter vier Punkten ist also möglich. In den Zufallsdaten sind sogar alle zwölf geordneten Paare zulässig. Unabhängigkeit der acht Richtungen, Basis s, P_v²⊗ν_E, P_w²⊗ν_E von U_E und die Koeffizientenquadriken habe ich nachgerechnet. Die Quadriken sind f_s∝tq, f_v∝t(t+(A_s/B_s)q), f_w∝q(q+(C_s/B_s)t), mit Plus wegen **Charakteristik 2**. f_v hat die Wurzeln w und r_v≠v, w. Mit A_s≠0 sind die Wurzeln verschieden, die Begleiteigenbasis ist also vorhanden. Die volle Pfadidentität M(x)z_E=h_E(x) gilt. Die Zuordnung (x+v)(x+w) an allen e_i passt zum E-Parameter u der sechs Geraden. Das Schema ist E-lokal stimmig. Zwei Wortkorrekturen: „bilden folglich W_E“ heißt E-lokal „spannen X_E auf“. Die Gleichheit X_E=W_E und die Isomorphie pr_E sind globale Eingänge (ZA1), die das Schema nicht prüft. Ebenso prüft es FE nur gegen die sechs E-Punkte. Gegenproben §7: Mit B_s=0 fällt der Rang auf sieben. Mit A_s=0 bekommt f_v eine Doppelwurzel.

## 3. KR3

**hergeleitet (Prosa)** — Außerhalb E liegen genau A, B und die fünf Blätter: b=2, also neun Dimensionen in zwei Zweier- und fünf Einerblöcken, alle Einerblöcke sind Blätter (SE1). A hat Grad vier, ist also skalar mit M_A(x)=(x+u)(x+v). Daher M_A(v)=0. Am B-Blatt Y ist das Eigenpolynom (x+τ_B)(x+τ_M)=(x+v)(x+τ_M), also M_Y(v)=0. **Das braucht τ_B=v an jedem B-Blatt**, also die Vollkollision an B. Am A-Blatt Z ist das Eigenpolynom (x+w)(x+τ_M). Bei E-Parameter v ist M_Z(v)=0. Bei E-Parameter u ist M_Z(v)≠0, aber X_Z=FZ²⊗ν_{AZ}, und ⟨ν_{AZ},A^[2]⟩=n_{AZ}(A)²=0 (**Charakteristik 2**: Σn_i²A_i²=(Σn_iA_i)²). Trägt.

**hergeleitet (Prosa)** — Auf E: Unmarkierte Blöcke ergeben null. Am Einerblock P_v ist M(v)k_{P_v}∈Fe_v, am Einerblock P_w ist M_{P_w}(v)=0. Am Zweierblock P_σ mit Basis z,ℓ gilt M(v)(γz+δℓ)=γ·M(v)z+δπ(v)ℓ. Dabei ist M(v)z_{E,P_v}∈Fe_v∖0 und M(v)z_{E,P_w}=0. π(v)≠0 gilt genau bei E-Parameter v, und solche ℓ stammen von A-Blättern. Damit hat der E-Anteil von K₂(v) die Form d·e_v plus A-Blatt-Richtungen, mit eindeutigem d. Trägt.

## 4. KR4

**hergeleitet (Prosa)** — π₀K₂(v)=0, weil D⁺⊆V∞. Kontraktion des letzten Faktors mit A^[2] ist linear und vertauscht mit π₀. Beiträge: A null (M_A(v)=0), B-Blätter null, A-Blätter null (Kontraktion), unmarkierte E-Blöcke null, A-Richtungen auf E null (Kontraktion). Es bleiben K₂(v)_B=B²⊗g_B mit ⟨g_B,A^[2]⟩B=b₀′B und d·n_E(A)²P_v. B und P_v sind affin und projektiv verschieden (B∉E), also unabhängig. n_E(A)≠0. Folglich d=0 und auch b₀′=0. Die Aussage „nach der Kontraktion trägt außerhalb E nur B bei“ stimmt, mit der Präzisierung aus der Tabelle: A fällt durch M_A(v)=0 weg. Trägt.

**übernommen (Quelle: eigene Rechnung, Anhang)** — Gegenprobe zur Notwendigkeit der Bausteine (§7 (b)). Kontrahiert man statt mit A^[2] mit einem generischen g, bleiben die drei A-Blätter, und es gibt Lösungen mit d≠0. Haben beide B-Blätter τ_B≠v, gibt es mit A^[2] ebenfalls Lösungen mit d≠0. Mit A^[2] im Vollkollisionsschema ist d stets null.

## 5. KR5

**hergeleitet (Prosa)** — K₂(v) und Σθ_Lw_L liegen in V∞ und haben dasselbe pr_E-Bild. pr_E ist auf V∞ injektiv, also gilt die Gleichheit in V. Jedes L der Summe ist ein A-Blatt AZ mit E-Parameter v. An Z ist M_Z(v)=0, also K₂(v)_Z=0. (w_L)_Z≠0, und kein anderes w_{L′} der Summe hat eine Komponente an Z, weil Z∉L′=AZ′. Also θ_L=0 für alle L, und K₂(v)=0. Bei ρ=3 ist v²k+vTk+Nk≠0 (RE §1). Widerspruch. Leere Summe (a=0): direkt K₂(v)=0. Trägt.

**hergeleitet (Prosa)** — Symmetrisches Argument bei w: M_B(w)=0. An jedem A-Blatt ist M(w)=0, wegen τ_A=w, also wieder Vollkollision, diesmal an A. B-Blatt-Richtungen annihilieren B^[2]. Übrig bleiben a′A+d′n_E(B)²P_w=0, also d′=0, dann Projektion auf die B-Blätter mit E-Parameter w. Trägt. Die Schlussbemerkung von KR §2 sagt, die Fernvektor-Kontraktion aus GS §2 sei „mitbenutzt in ihrer stärkeren Form π₀w_L=0“. Präziser: Benutzt wird π₀K₂(v)=0 aus k∈ker B. Von den w_L braucht man nur w_L∈V∞ für den Lift. Die GS-Relation der Außenkoeffizienten kommt nicht vor. Die Aussage, RE1, die Defektlifts und die g_H würden nicht gebraucht, trifft zu.

## 6. §3: das skalare K₃-Restmuster (2+1+0)

**hergeleitet (Prosa)** — r_A={u,v}, r_B={u,w}, r_C={v,w}. TK1 liefert: AB (w,v;u), AC (τ_A=w, τ_C=u; E-Parameter v), BC (τ_B=v, τ_C=u; E-Parameter w). Die A-Blätter haben (w, τ_Z=v; u), das B-Blatt hat (v, τ_Z=w; u). Alle sechs Geraden tragen die Palette {u,v,w}, also gilt §1 unverändert. KR2: Zwei Richtungen am selben eigenen Block bräuchten beide E-Parameter v (bzw. beide w). Es gibt aber nur AC bzw. BC. Trägt. Das deckt sich mit OT §5 (K₃-Restmuster: P_v, P_w Zweierblöcke mit je einer Λ-Markierung).

**hergeleitet (Prosa)** — Außerhalb E: b=3, drei Einerblöcke, also genau A, B, C und die drei Blätter. Bei v gilt: M_A(v)=0, M_C(v)=0 (C skalar mit r_C∋v), am B-Blatt (x+v)(x+w), also null. Die A-Blätter werden durch A^[2] getötet, ebenso AC. Es bleibt b₀′B+d·n_E(A)²P_v=0, also d=0. Danach gilt K₂(v)=θw_AC. An C ist K₂(v)_C=0, aber (w_AC)_C≠0, und es gibt keinen weiteren Summanden. Also θ=0 und K₂(v)=0. Widerspruch. Trägt. Die Beschränkung auf skalares C ist nötig, weil M_C(v)=0 die Skalarität benutzt. ChatGPT nennt die Beschränkung selbst.

## 7. Rechenblock

**übernommen (Quelle: eigene Rechnung, Anhang)** — GF(2¹⁶), eigener Code, Laufzeit etwa eine Sekunde je Skript.

- (S) E-lokales Schema für (a,b)=(0,0), sechs Seeds. E ist die Gerade P₂=0, A,B zufällig, AB∩E als erster Punkt. Ergebnis jeweils: Relation mit allen d_i≠0. Die Kontraktion mit A^[2] stimmt mit n_E(A)²S überein. Alle zwölf geordneten Paare sind zulässig. Die acht Richtungen haben Rang 8. f_s hat die Wurzeln {v,w}, f_v hat zwei Wurzeln einschließlich w, f_w zwei Wurzeln einschließlich v. Die Pfadidentität gilt an acht Stellen, auch bei v, w, 0. KR1 gilt, der gemeinsame Kern hat Dimension 6, h_E(v)≠0 an P_v.
- (T) Blocktabelle für den Zweierblock P_σ mit einer Λ-Richtung: gemeinsame Kerndimension 1 für das Paar {v,w}, sonst 0, an P_v und P_w.
- Gegenproben: (a) P_w mit B_s=0 (eindeutiger Punkt) ergibt Rang 7 statt 8. P_w=R₀ (A_s=0, eindeutiger Punkt) macht f_v zu t², also eine Doppelwurzel. (b) Kontrahierte Gleichung: Mit A^[2] im Vollkollisionsschema ist d stets null (Kern nur aus den Nullspalten der A-Blätter). Mit generischem g gibt es Lösungen mit d≠0. Mit A^[2] und τ_B≠v an beiden B-Blättern ebenfalls.

**hergeleitet (Prosa)** — Das ist kein Modell der globalen Bedingungen. Es kontrolliert die E-lokale Stimmigkeit und die Blockarithmetik von KR2 und KR4.

## 8. Bilanz und offene Punkte

**hergeleitet (Prosa)** — Alle sechs Kontrollpunkte tragen. Korrekturen sind nur Präzisierungen: das falsche Zitat SE1 in KR2, „W_E“ statt E-lokal „X_E“ im Schema, der Grund für das Wegfallen von A in KR4, und dass die GS-Kontraktion in KR5 nicht benutzt wird. Formhinweis: Der letzte Absatz von KR §2 benutzt für KR1–KR5 ein Verb aus der Wortfamilie, die CLAUDE.md Regel 6 dem Status geprüft vorbehält. Besser wäre „liefern“.

**offen** — Reichweite. Der Schluss bei v benutzt von den Außenparametern nur: M_A(v)=0, τ_B=v an allen B-Blättern, und dass jede Λ-Richtung auf E mit M(v)ℓ≠0 durch A geht. Die E-Analyse KR1/KR2 benutzt zusätzlich die Palette. Bei Teilkollisionen hängen alle drei Punkte an der jeweiligen Parameterverteilung. Beispiel: Hat genau ein B-Blatt Y τ_B≠v, so enthält die kontrahierte Gleichung B, Y, P_v. Diese drei sind generisch unabhängig. Ob der Rest der Kette dann trägt, hängt an der palettenfreien E-Analyse (TK5′). Das ist nicht untersucht. Gegenprobe (b) zeigt: Bei zwei solchen B-Blättern versagt schon der Kontraktionsschritt.

**offen** — Die Anwendung auf die Restliste ist konditional auf TK3/TK4 und auf die übernommenen Eingänge SE1, EI, FE, DQ C9/C10. Diese Gegenlesung prüft sie nicht erneut. Kein Statuswechsel.

## Anhang A: Code

`k2check.py`:

```python
#!/usr/bin/env python3
"""Random-data checks for the E-local scheme (KR2) and the block kernel table.
Field GF(2^16), modulus x^16+x^12+x^3+x+1."""
import random, sys

M = 16; POLY = (1<<16)|(1<<12)|(1<<3)|(1<<1)|1; Q = 1<<M
EXP = [0]*(2*Q); LOG = [0]*Q
x = 1
for i in range(Q-1):
    EXP[i] = x; LOG[x] = i
    x <<= 1
    if x & Q: x ^= POLY
for i in range(Q-1, 2*Q): EXP[i] = EXP[i-(Q-1)]
assert len(set(EXP[:Q-1])) == Q-1   # primitive
def mul(a,b): return 0 if a==0 or b==0 else EXP[LOG[a]+LOG[b]]
def inv(a): assert a; return EXP[(Q-1)-LOG[a]]
def sq(a): return mul(a,a)
def rnd(): return random.randrange(1,Q)

def rank(rows):
    rows=[r[:] for r in rows]; rk=0; ncol=len(rows[0]) if rows else 0
    for c in range(ncol):
        p=next((i for i in range(rk,len(rows)) if rows[i][c]),None)
        if p is None: continue
        rows[rk],rows[p]=rows[p],rows[rk]; iv=inv(rows[rk][c])
        rows[rk]=[mul(iv,v) for v in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]:
                f=rows[i][c]; rows[i]=[a^mul(f,b) for a,b in zip(rows[i],rows[rk])]
        rk+=1
    return rk
def nullspace(cols):
    """kernel of matrix whose columns are given vectors"""
    n=len(cols); m=len(cols[0])
    A=[[cols[j][i] for j in range(n)] for i in range(m)]
    piv=[]; r=0
    for c in range(n):
        p=next((i for i in range(r,m) if A[i][c]),None)
        if p is None: continue
        A[r],A[p]=A[p],A[r]; iv=inv(A[r][c]); A[r]=[mul(iv,v) for v in A[r]]
        for i in range(m):
            if i!=r and A[i][c]:
                f=A[i][c]; A[i]=[a^mul(f,b) for a,b in zip(A[i],A[r])]
        piv.append(c); r+=1
    free=[c for c in range(n) if c not in piv]; basis=[]
    for fc in free:
        v=[0]*n; v[fc]=1
        for i,pc in enumerate(piv): v[pc]=A[i][fc]
        basis.append(v)
    return basis
def cross(a,b):
    return [mul(a[1],b[2])^mul(a[2],b[1]), mul(a[2],b[0])^mul(a[0],b[2]), mul(a[0],b[1])^mul(a[1],b[0])]
def dot(a,b):
    s=0
    for x,y in zip(a,b): s^=mul(x,y)
    return s
def tens(P,g):   # P (x) P (x) g as 27-vector
    return [mul(mul(P[i],P[j]),g[k]) for i in range(3) for j in range(3) for k in range(3)]
def add(u,v): return [a^b for a,b in zip(u,v)]
def scal(c,u): return [mul(c,a) for a in u]

def scheme(seed, gegenprobe=None):
    random.seed(seed)
    nE=[0,0,1]; nuE=[0,0,1]                 # E: P2=0, nu_E=n_E^[2]
    def Ept(): return [1,rnd(),0]
    A=[1,rnd(),rnd()]; B=[1,rnd(),rnd()]
    Epts=[]
    while len(Epts)<6:
        p=Ept()
        if p not in Epts: Epts.append(p)
    # lines: first four through A (Epts[0] on AB), last two through B (B-leaves)
    AB=cross(A,B)  # make Epts[0] = AB cap E
    # AB cap E: solve n_AB . (1,y,0)=0 -> y = AB[0]/AB[1]
    Epts[0]=[1,mul(AB[0],inv(AB[1])),0]
    centers=[A,A,A,A,B,B]
    nL=[cross(centers[i],Epts[i]) for i in range(6)]
    assert nL[0]==AB or rank([nL[0],AB])==1
    nuL=[[sq(c) for c in n] for n in nL]
    e=[tens(Epts[i],nuL[i]) for i in range(6)]
    # checks: lines distinct, B-leaf lines miss A, A-lines through A
    for i in range(6):
        assert dot(nuL[i],[sq(c) for c in Epts[i]])==0     # nu_L in (P^[2])^perp
    assert all(dot(nL[i],A)==0 for i in range(4)) and all(dot(nL[i],A)!=0 for i in (4,5))
    # transversal projection: drop entries with last index 2
    def tr(v): return [v[idx] for idx in range(27) if idx%3!=2]
    ns=nullspace([tr(v) for v in e])
    assert len(ns)==1 and all(ns[0]), ns
    d=ns[0]
    s=[0]*27
    for i in range(6): s=add(s,scal(d[i],e[i]))
    assert tr(s)==[0]*18 and any(s)
    # S = first tensor (coords 0,1 of first two factors)
    S=[[s[(i*3+j)*3+2] for j in range(2)] for i in range(2)]
    assert all(s[(i*3+j)*3+2]==0 for i in range(3) for j in range(3) if i==2 or j==2)
    # contraction with A^[2] gives combination of B-leaf squares only
    A2=[sq(c) for c in A]
    con=[0]*9
    for i in range(6):
        c=dot(nuL[i],A2)
        for a in range(3):
            for b in range(3): con[a*3+b]^=mul(mul(d[i],c),mul(Epts[i][a],Epts[i][b]))
    P5=Epts[4];P6=Epts[5]
    lhs=[mul(sq(dot(nE,A)),s[(a*3+b)*3+2]) for a in range(3) for b in range(3)]
    assert con==lhs
    # coefficients of S in basis (P,Q) restricted to coords (0,1)
    def coeffs(P,Qp):
        # S = As P^2 + Bs (PQ+QP) + Cs Q^2 ; solve 3 unknowns from S00,S01,S11
        rows=[[sq(P[0]),mul(P[0],Qp[0])^mul(Qp[0],P[0]),sq(Qp[0]),S[0][0]],
              [mul(P[0],P[1]),mul(P[0],Qp[1])^mul(Qp[0],P[1]),mul(Qp[0],Qp[1]),S[0][1]],
              [sq(P[1]),mul(P[1],Qp[1])^mul(Qp[1],P[1]),sq(Qp[1]),S[1][1]]]
        sol=nullspace([[r[0] for r in rows],[r[1] for r in rows],[r[2] for r in rows],[r[3] for r in rows]])
        assert len(sol)==1 and sol[0][3]
        f=inv(sol[0][3]); return [mul(f,sol[0][k]) for k in range(3)]
    cand=[(i,j) for i in range(4) for j in range(4) if i!=j]
    good=[(i,j) for (i,j) in cand if all(coeffs(Epts[i],Epts[j]))]
    if gegenprobe=='mixed0':
        # replace P_w by the point Q on E with mixed coefficient zero w.r.t. P_v=Epts[0]
        Pv=Epts[0]
        # B_s(Pv,Q)=0: scan for Q by solving linear condition: S(ann(Q),ann(Pv))=0
        hits=[y for y in range(Q) if [1,y,0]!=Pv and coeffs(Pv,[1,y,0])[1]==0]
        if not hits: return ('mixed0','no point found')
        Qp=[1,hits[0],0]
        Pv_,Pw_=Pv,Qp
        dirs=e+[tens(Pv_,nuE),tens(Pw_,nuE)]
        return ('mixed0', 'points with B_s=0:', len(hits), 'rank of 8 directions', rank(dirs))
    assert good, 'no admissible pair'
    iv,iw=good[0]
    Pv,Pw=Epts[iv],Epts[iw]
    As,Bs,Cs=coeffs(Pv,Pw)
    dirs=e+[tens(Pv,nuE),tens(Pw,nuE)]
    r8=rank(dirs)
    # frame on E: a_E=(1,alpha,0), choose v,w; solve (v+w)a = c1 Pv + c2 Pw
    v,w=rnd(),rnd()
    while w==v: w=rnd()
    while True:
        aE=[1,rnd(),0]
        # c1,c2 from first two coords
        det=mul(Pv[0],Pw[1])^mul(Pw[0],Pv[1])
        vw=v^w
        r0,r1=mul(vw,aE[0]),mul(vw,aE[1])
        c1=mul(mul(r0,Pw[1])^mul(Pw[0],r1),inv(det)); c2=mul(mul(Pv[0],r1)^mul(r0,Pv[1]),inv(det))
        if c1==0 or c2==0: continue
        bE=add(scal(c1,Pv),scal(v,aE))
        # check w a + b = c2 Pw
        if add(scal(w,aE),bE)!=scal(c2,Pw): raise SystemExit('frame error')
        break
    lamE=rnd()
    # decompose X^2 (X=x aE+bE) in basis S,Pv^2,Pw^2 -> polynomials f_s,f_v,f_w (deg<=2) via coords t,q
    # X = t Pv + q Pw  with t(x),q(x) linear
    def tq(X):
        det=mul(Pv[0],Pw[1])^mul(Pw[0],Pv[1])
        t=mul(mul(X[0],Pw[1])^mul(Pw[0],X[1]),inv(det)); q=mul(mul(Pv[0],X[1])^mul(X[0],Pv[1]),inv(det))
        return t,q
    ta,qa=tq(aE); tb,qb=tq(bE)
    def poly_mul(p,r):
        out=[0]*(len(p)+len(r)-1)
        for i,a in enumerate(p):
            for j,b in enumerate(r): out[i+j]^=mul(a,b)
        return out
    T=[tb,ta]; Qp=[qb,qa]           # coefficient lists, index = power of x
    iB=inv(Bs)
    fs=[mul(iB,c) for c in poly_mul(T,Qp)]
    fv=add(poly_mul(T,T),[mul(mul(As,iB),c) for c in poly_mul(T,Qp)])
    fw=add(poly_mul(Qp,Qp),[mul(mul(Cs,iB),c) for c in poly_mul(T,Qp)])
    def ev(p,x0):
        r=0
        for c in reversed(p): r=mul(r,x0)^c
        return r
    def roots(p):   # brute force over field for quadratics
        return [x0 for x0 in range(Q) if ev(p,x0)==0]
    lead=[fs[2],fv[2],fw[2]]
    rv=roots(fv); rw=roots(fw); rs=roots(fs)
    # operator: e_i -> (x+v)(x+w); Pv^2 nu_E -> fv/lead ; Pw^2 nu_E -> fw/lead
    sv=tens(Pv,nuE); sw=tens(Pw,nuE)
    def Mx_on_zE(x0):
        out=scal(mul(lamE,mul(lead[0],mul(x0^v,x0^w))),s)
        out=add(out,scal(mul(lamE,ev(fv,x0)),sv))
        out=add(out,scal(mul(lamE,ev(fw,x0)),sw))
        return out
    zE=add(add(scal(mul(lamE,lead[0]),s),scal(mul(lamE,lead[1]),sv)),scal(mul(lamE,lead[2]),sw))
    assert zE==scal(lamE,tens(aE,nuE)), 'z_E decomposition'
    ok_path=all(Mx_on_zE(x0)==scal(lamE,tens(add(scal(x0,aE),bE),nuE)) for x0 in [rnd() for _ in range(5)]+[v,w,0])
    # KR1: transversal component of z_E nonzero at all six transversal points
    kr1=all(d[i]!=0 for i in range(6)) and lead[0]!=0
    # common kernel of M(v),M(w) on X_E: blocks: 4 one-blocks (scalar (x+v)(x+w)) + two two-blocks
    # build M(x) as 8x8 diagonal in basis dirs
    def Mdiag(x0):
        return [mul(x0^v,x0^w)]*6+[mul(ev(fv,x0),inv(lead[1])),mul(ev(fw,x0),inv(lead[2]))]
    kv=[i for i,c in enumerate(Mdiag(v)) if c==0]; kw=[i for i,c in enumerate(Mdiag(w)) if c==0]
    common=len(set(kv)&set(kw))
    return dict(seed=seed,admissible_pairs=len(good),rank8=r8,ABC_nonzero=bool(As and Bs and Cs),
                roots_fs=sorted(rs)==sorted([v,w]), fv_roots=(len(rv),w in rv), fw_roots=(len(rw),v in rw),
                leads_nonzero=all(lead), path_identity=ok_path, KR1=kr1, common_kernel_dim=common,
                hEv_at_Pv=ev(fv,v)!=0, hEw_at_Pw=ev(fw,w)!=0)

def block_table(seed):
    """two-block P_sigma with one Lambda direction l (pair pi), z with M(s')z=0, M(s)z=c e.
    Count dim ker M(v) cap ker M(w) for each palette pair."""
    random.seed(seed)
    u,v,w=random.sample(range(1,Q),3)
    out={}
    for sigma,sigp in ((v,w),(w,v)):
        for name,pi in (('{v,w}',(v,w)),('{u,w}',(u,w)),('{u,v}',(u,v))):
            # basis (z,l); e = alpha z + beta l with alpha,beta != 0
            alpha,beta,c=rnd(),rnd(),rnd()
            # M(x) z = (x+sigp)[(x+sigma) z + c/(sigma+sigp) e]
            k=mul(c,inv(sigma^sigp))
            def Mz(x0):
                f=x0^sigp
                return [mul(f,(x0^sigma)^mul(k,alpha)), mul(f,mul(k,beta))]
            def Ml(x0): return [0, mul(x0^pi[0],x0^pi[1])]
            # matrix columns: images of z and l
            # stacked: rows of M(v) and M(w)
            cols=[Mz(v)+Mz(w), Ml(v)+Ml(w)]
            dimk=len(nullspace(cols))
            # check M(sigma) z = c e, M(sigp) z = 0
            assert Mz(sigp)==[0,0] and Mz(sigma)==[mul(c,alpha),mul(c,beta)]
            out[('P_v' if sigma==v else 'P_w',name)]=dimk
    return out

if __name__=='__main__':
    for sd in range(1,7):
        print('scheme',scheme(sd))
    print('gegenprobe B_s=0:',scheme(11,gegenprobe='mixed0'))
    for sd in (1,2):
        print('block table',block_table(sd))
```

`k2check2.py`:

```python
#!/usr/bin/env python3
"""Two Gegenproben, reusing field code from k2check.py.
(a) P_w chosen with diagonal coefficient A_s=0: f_v gets a double root (no Begleiteigenbasis).
(b) KR4 contraction: full collision forces d=0; with a generic contraction vector,
    or with both B-leaves having tau_B != v (partial collision), d != 0 is possible."""
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from k2check import *

def gegen_a(seed):
    random.seed(seed)
    # S nonalternating rank 2: S = a P5^2 + b P6^2 on coords (0,1)
    P5=[1,rnd(),0]; P6=[1,rnd(),0]; a5,a6=rnd(),rnd()
    S=[[mul(a5,mul(P5[i],P5[j]))^mul(a6,mul(P6[i],P6[j])) for j in range(2)] for i in range(2)]
    Pv=[1,rnd(),0]
    # A_s(Pv,Q)=coefficient of Pv^2 = S(annQ,annQ)/... vanishes iff Q = R0; search R0
    def coeffs(P,Qp):
        rows=[[sq(P[0]),0,sq(Qp[0]),S[0][0]],
              [mul(P[0],P[1]),mul(P[0],Qp[1])^mul(Qp[0],P[1]),mul(Qp[0],Qp[1]),S[0][1]],
              [sq(P[1]),0,sq(Qp[1]),S[1][1]]]
        sol=nullspace([[r[k] for r in rows] for k in range(4)])
        f=inv(sol[0][3]); return [mul(f,sol[0][k]) for k in range(3)]
    # R0: the form q(phi)=a5 phi(P5)^2+a6 phi(P6)^2 is a square; zero direction phi0; R0 = ker phi0
    hits=[]
    for y in range(Q):
        Qp=[1,y,0]
        if Qp!=Pv and coeffs(Pv,Qp)[0]==0: hits.append(y)
    As,Bs,Cs=coeffs(Pv,[1,hits[0],0])
    # f_v ∝ t(t + (As/Bs) q): with As=0 it is t^2 -> double root
    return dict(points_with_As0=len(hits), As=As, Bs_nonzero=Bs!=0, fv='t^2 (double root)' if As==0 else 'two roots')

def gegen_b(seed):
    """Contracted equation sum_P c_P * P = 0 over blocks with nonzero contracted contribution.
    (i) contraction with A^[2], full collision: only B and P_v survive -> d forced 0.
    (ii) contraction with a generic g instead of A^[2]: the A-block (M_A(v)=0 still) drops,
        but the three A-leaves (M(v)!=0 for E-param u) survive -> d free.
    (iii) A^[2], but both B-leaves with tau_B != v (partial collision): d free."""
    random.seed(seed)
    A=[1,rnd(),rnd()]; B=[1,rnd(),rnd()]; Pv=[1,rnd(),0]; nE=[0,0,1]
    Zs=[[1,rnd(),rnd()] for _ in range(3)]   # A-leaves
    Ys=[[1,rnd(),rnd()] for _ in range(2)]   # B-leaves
    A2=[sq(c) for c in A]; g=[rnd(),rnd(),rnd()]
    def c(line_n,vec): return dot([sq(x) for x in line_n],vec)
    def solve(cols): 
        ns=nullspace(cols); return len(ns), any(v[-1] for v in ns)
    i=solve([B]+[scal(c(cross(A,Z),A2),Z) for Z in Zs]+[scal(sq(dot(nE,A)),Pv)])
    ii=solve([B]+[scal(c(cross(A,Z),g),Z) for Z in Zs]+[scal(c(nE,g),Pv)])
    iii=solve([B]+[scal(c(cross(B,Y),A2),Y) for Y in Ys]+[scal(sq(dot(nE,A)),Pv)])
    return {'(i) A^[2], full':i, '(ii) generic g':ii, '(iii) A^[2], partial B-leaves':iii}

if __name__=='__main__':
    for sd in (21,22): print('gegenprobe a',gegen_a(sd))
    for sd in (31,32): print('gegenprobe b',gegen_b(sd))
```

## Anhang B: Rohausgabe

```
scheme {'seed': 1, 'admissible_pairs': 12, 'rank8': 8, 'ABC_nonzero': True, 'roots_fs': True, 'fv_roots': (2, True), 'fw_roots': (2, True), 'leads_nonzero': True, 'path_identity': True, 'KR1': True, 'common_kernel_dim': 6, 'hEv_at_Pv': True, 'hEw_at_Pw': True}
scheme {'seed': 2, 'admissible_pairs': 12, 'rank8': 8, 'ABC_nonzero': True, 'roots_fs': True, 'fv_roots': (2, True), 'fw_roots': (2, True), 'leads_nonzero': True, 'path_identity': True, 'KR1': True, 'common_kernel_dim': 6, 'hEv_at_Pv': True, 'hEw_at_Pw': True}
scheme {'seed': 3, 'admissible_pairs': 12, 'rank8': 8, 'ABC_nonzero': True, 'roots_fs': True, 'fv_roots': (2, True), 'fw_roots': (2, True), 'leads_nonzero': True, 'path_identity': True, 'KR1': True, 'common_kernel_dim': 6, 'hEv_at_Pv': True, 'hEw_at_Pw': True}
scheme {'seed': 4, 'admissible_pairs': 12, 'rank8': 8, 'ABC_nonzero': True, 'roots_fs': True, 'fv_roots': (2, True), 'fw_roots': (2, True), 'leads_nonzero': True, 'path_identity': True, 'KR1': True, 'common_kernel_dim': 6, 'hEv_at_Pv': True, 'hEw_at_Pw': True}
scheme {'seed': 5, 'admissible_pairs': 12, 'rank8': 8, 'ABC_nonzero': True, 'roots_fs': True, 'fv_roots': (2, True), 'fw_roots': (2, True), 'leads_nonzero': True, 'path_identity': True, 'KR1': True, 'common_kernel_dim': 6, 'hEv_at_Pv': True, 'hEw_at_Pw': True}
scheme {'seed': 6, 'admissible_pairs': 12, 'rank8': 8, 'ABC_nonzero': True, 'roots_fs': True, 'fv_roots': (2, True), 'fw_roots': (2, True), 'leads_nonzero': True, 'path_identity': True, 'KR1': True, 'common_kernel_dim': 6, 'hEv_at_Pv': True, 'hEw_at_Pw': True}
gegenprobe B_s=0: ('mixed0', 'points with B_s=0:', 1, 'rank of 8 directions', 7)
block table {('P_v', '{v,w}'): 1, ('P_v', '{u,w}'): 0, ('P_v', '{u,v}'): 0, ('P_w', '{v,w}'): 1, ('P_w', '{u,w}'): 0, ('P_w', '{u,v}'): 0}
block table {('P_v', '{v,w}'): 1, ('P_v', '{u,w}'): 0, ('P_v', '{u,v}'): 0, ('P_w', '{v,w}'): 1, ('P_w', '{u,w}'): 0, ('P_w', '{u,v}'): 0}

real	0m1.200s
user	0m1.183s
sys	0m0.009s
gegenprobe a {'points_with_As0': 1, 'As': 0, 'Bs_nonzero': True, 'fv': 't^2 (double root)'}
gegenprobe a {'points_with_As0': 1, 'As': 0, 'Bs_nonzero': True, 'fv': 't^2 (double root)'}
gegenprobe b {'(i) A^[2], full': (3, False), '(ii) generic g': (2, True), '(iii) A^[2], partial B-leaves': (1, True)}
gegenprobe b {'(i) A^[2], full': (3, False), '(ii) generic g': (2, True), '(iii) A^[2], partial B-leaves': (1, True)}
```

Lesart von (b): Das Paar ist (Kerndimension, ob ein Kernvektor d≠0 hat). In (i) sind die drei Kernrichtungen die Nullspalten der A-Blätter, d ist stets null.
