Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: Gegenlesung von `chatgpt-a9-tau-kollisionen.md` (TK1–TK5)

| Kontrollpunkt | Urteil | Korrektur oder fehlender Satz |
|---|---|---|
| 1. TK3, erster Absatz | trägt | Keine Korrektur. Jeder Schritt lässt sich aus DQ C9/C10, DQ §3.1 (reines Quadrat im Spann zweier Quadrate) und der Blocktreue nachvollziehen. Die Schranke ist im Zufallsmodell scharf (Rang genau sechs tritt auf). |
| 2. TK3, zweiter Absatz | trägt | Gilt ohne Skalarität der Außenblöcke und ohne Annahme an g_H. Benutzt werden nur E1/E2 an der E-Markierung, FE und die Isomorphie pr_E: V∞→X_E. „Parameter“ heißt dabei Wert der gemeinsamen Operatorvariablen x, nicht Lage auf einer bestimmten Geraden. |
| 3. TK1, TK2 | trägt | Kleine Präzisierung zu TK2: Bei Grad zwei (k_X≠0) ist der Rang zwei genau bei zwei nichtnulligen Quotientenbildern mit verschiedenen τ, sonst eins. Für den Rangschluss am Blatt wichtig: Die Blattspalte kann im Quotienten verschwinden, ihr τ ist dann frei (siehe 4). |
| 4. TK4 | trägt; Ausschluss beider K₄−e-Schemata robuster als angegeben | Die fünf inneren Kanten allein geben m(u)=4, m(v)=m(w)=3. Der Ausschluss hängt also nicht von den Parametern der Blattkante ab, auch nicht bei einer im Quotienten unsichtbaren Blattspalte. Die Restmuster bei K₂ und K₃ sind richtig gezählt, gelten aber nur unter der Annahme einer gemeinsamen Dreierpalette auch für die Blätter. |
| 5. TK5 | trägt; die angegebene Vorsicht ist unnötig, zwei Korrekturen | (a) Mit FE folgt dieselbe Aussage auch für den Leitkoeffizienten z_E. Bei m_E=2 hat z_E an allen sechs transversalen Blöcken einen nichtnulligen transversalen Anteil. (b) Jeder Zweierblock auf E ist eigene Markierung von E. Der Vorbehalt „auf Zweierblöcken darf eine andere Eigenrichtung vorhanden sein“ betrifft daher nur die beiden eigenen Markierungspunkte selbst. Daraus folgt die Schärfung TK5′ in §5. |

**hergeleitet (Prosa)** — Gesamturteil: Der tragende Schritt TK3 hält in beiden Absätzen. TK1, TK2 und die Zählungen in TK4 stimmen. TK5 lässt sich mit zwei kurzen Beobachtungen aus FE und DQ §2 deutlich verschärfen: Bei zwei eigenen E-Markierungen mit Parametern v,w hat jede Λ-Gerade, die E außerhalb dieser beiden Punkte markiert, das Außenpaar {v,w}. Das gilt ohne Palettenannahme. Eigene Zweierblöcke von E tragen höchstens zwei Λ-Markierungen, mit den in §5 genannten Paarbedingungen. Für das K₃-Restmuster ist damit die Blockgestalt von E vollständig festgelegt. Ein Widerspruch folgt daraus nicht. **offen** — Keine der vier Formen ist durch diese Gegenlesung erledigt. Die Schärfung TK5′ ist neu und braucht ihrerseits eine Gegenlesung.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main` bei `87bd78e9931b4da44fbe20804ae89e78866a298e`. Gelesen (Pfade unter `erkundung/char2-allgemein/`, außer CLAUDE.md):

| Kürzel | Datei | Blob | Umfang |
|---|---|---|---|
| Auftrag | `claude/auftrag-opus-gegenlesung-a9-tau-kollisionen.md` | `be0680b0` | ganz |
| — | `CLAUDE.md` | `1152cc52` | ganz (eingeblendet) |
| TK | `claude/chatgpt-a9-tau-kollisionen.md` | `7c61ac44` | ganz |
| GS | `claude/chatgpt-gegenlesung-a9-se9.md` | `1ec52f94` | ganz |
| CC | `claude/claudecode-a9-se9-system.md` | `e7d86ab7` | §0 bis §2 |
| SE | `claude/chatgpt-a9-sechs-drei-eins.md` | `1e95031b` | ganz |
| RS | `claude/chatgpt-a9-r-hoechstens-sechs.md` | `c569d3fe` | ganz |
| RE | `claude/chatgpt-a9-rho3-ersatz.md` | `9ce2f048` | §0 bis §3 |
| DQ | `chatgpt-a9-uomega7-defektgerade.md` | `d4f2451e` | §2 bis §5 |

**hergeleitet (Prosa)** — Offenlegung: RE §0 und die ersten Zeilen von RE §1 kamen mit dem Abruf von §1 bis §3 mit; benutzt habe ich daraus nur Notation. Eine Verzeichnisliste von `versuche/` und eine gefilterte Liste von `erkundung/char2-allgemein/claude/` zeigten Dateinamen, darunter eine Datei `pruefung-…` zu TK. Geöffnet habe ich keine davon, ebenso wenig `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md` und die Übergaben. Außer CLAUDE.md und dem Sitzungsauftrag wurde mir nichts aus dem Projekt eingeblendet, insbesondere kein Projektgedächtnis und kein Prüfvermerk. In `versuche/` gibt es keinen Eintrag zu diesem Gegenstand. Alle Schlüsse sind konditional auf die in GS/SE/RS/RE/DQ formulierten Eingänge (SC/FE, FL/EI, Paarraum, DQ C7–C13).

**hergeleitet (Prosa)** — Verbrauch: kein Subagent, kein Fremdmodell. Ein Rechenblock von 18:32 bis 18:35 UTC (reine Laufzeit unter einer Minute pro Lauf, zwei Läufe mit verschiedenen Startwerten). Code und Rohausgabe stehen im Anhang.

**übernommen (Quelle)** — Notation wie TK/SE/DQ: Charakteristik 2, V=⊕X_P, X_P=P²⊗G_P, G_P⊆(P^[2])⊥, M(x)=x²I+xT+N blocktreu. Rohpfad h_L(x)=M(x)z_L=λ_L(xa_L+b_L)²⊗ν_L, also z_L=λ_La_L²⊗ν_L. FE: [a_L] ist kein Y-Punkt, für alle zehn Geraden, also auch für E. E ist nichtdefekt, d_E=8, m_E≤2, k_E=8−m_E (DQ C9), X_E=W_E, pr_E: V∞→X_E ist ein Isomorphismus (SE §1.1). Für die Λ-Gerade L mit Markierungen X,Y (außen) und M (auf E) ist τ_{L,P} der Parameter von P auf L. Das Außenpaar von L ist {τ_{L,X},τ_{L,Y}}, der E-Parameter τ_{L,M}. Ein eigener Markierungsparameter von E ist ein σ mit [σa_E+b_E] eigene Markierung von E; P_σ bezeichnet diesen Block.

## 1. Kontrollpunkt 1: TK3, erster Absatz

**hergeleitet (Prosa)** — (i) h_E(β)≠0 in X_E. λ_E≠0 und βa_E+b_E≠0, weil a_E,b_E unabhängig sind. Da E nichtdefekt ist, gilt A_{n_E}z_E=0, also z_E∈X_E (GS E4). Mit der Blocktreue liegt auch h_E(β)=M(β)z_E in X_E, und zwar blockweise h_{E,P}(β)=M_P(β)z_{E,P}. Trägt.

**hergeleitet (Prosa)** — (ii) Projektion modulo Fν_E. Die Abbildung „letzter Faktor modulo Fν_E“ ist linear auf dem Tensorraum. Sie annulliert h_E(β), weil dessen letzter Faktor ν_E ist. Die Bilder der Blockanteile summieren sich also zu null. Verschwinden alle, liegt jeder Anteil in X_P∩(P²⊗Fν_E). Dieser Schnitt ist genau an den eigenen Markierungen von E nicht null (Definition vor DQ C9). Trägt.

**hergeleitet (Prosa)** — (iii) Reines Quadrat im Spann. Aus h_E(β)=Σ c_P P²⊗ν_E über höchstens zwei verschiedene Markierungspunkte folgt (βa_E+b_E)^{⊗2}=Σ c_P P^{⊗2}/λ_E. Zwei verschiedene projektive Punkte sind unabhängige Vektoren. Bei c_{P₁}c_{P₂}≠0 hat die rechte Seite als symmetrische Matrix Rang zwei, die linke Rang eins. Also ist ein c null, und [βa_E+b_E] ist ein Markierungspunkt. Das ist dasselbe Argument wie in DQ §3.1. **Charakteristik 2:** Das Rangargument benutzt keine Division durch zwei. P^{⊗2} liegt auch in dividierter Konvention im Raum der symmetrischen Tensoren. Ohne Markierungen wäre h_E(β)=0. Trägt.

**hergeleitet (Prosa)** — (iv) DQ C9/C10. Für P∈E ist (P^[2])⊥ zweidimensional und enthält ν_E, denn ν_E(P^[2])=n_E(P)²=0 (**Charakteristik 2**). Modulo Fν_E bleibt eine Gerade. Das transversale Bild jedes Blockanteils ist also ein Vielfaches μ_P des quartischen Auswertungsvektors von P. Aus Σμ_P·ev₄(P)=0 und der Unabhängigkeit von höchstens fünf verschiedenen Auswertungen folgt: Die Zahl der P mit μ_P≠0 ist null oder mindestens sechs. Verschiedene Blöcke sind verschiedene Punkte. m_E≤2 steht in der Tabelle nach DQ C13 (nichtdefekte Ausnahmegerade). Trägt.

**hergeleitet (Prosa)** — (v) Rang. Jeder der mindestens sechs Blöcke hat 0≠h_{E,P}(β)=M_P(β)z_{E,P}∈M_P(β)X_P. Wegen der Blocktreue ist das Bild von M(β)|X_E die direkte Summe der Blockbilder. Also gilt Rang≥6 und Korang≤2. Trägt.

**übernommen (Quelle: eigene Rechnung, Anhang)** — Zufallsmodell über GF(8) und GF(16), siehe §6. Für jedes β, das kein eigener Markierungsparameter ist, ist die Zahl transversaler Anteile null oder mindestens sechs, und es gilt Rang≥6. Der kleinste beobachtete Rang ist sechs. Gegenprobe: An eigenen Markierungsparametern ist die Zahl stets null, und der Rang fällt unter sechs. Die Voraussetzung an β ist also nötig.

## 2. Kontrollpunkt 2: TK3, zweiter Absatz

**hergeleitet (Prosa)** — Eigenrichtung. Für eine nichtdefekte reguläre Λ-Gerade bilden die drei markierten Quadrate eine Basis von Γ²(ker n_L), weil drei verschiedene Punkte unabhängige Quadrate haben. Der Koeffizient von M²⊗ν_L in λ_L(xa_L+b_L)²⊗ν_L ist ein quadratisches Polynom. Es verschwindet an τ_{L,X} und τ_{L,Y}. Sein Leitkoeffizient ist nicht null, weil [a_L] nach FE nicht X oder Y ist. Also gilt M_M(x)(M²⊗ν_L)=(x+τ_{L,X})(x+τ_{L,Y})M²⊗ν_L (GS E1/E2, DQ §5.1). Die E-Komponente von w_L ist ein nichtnulliges Vielfaches von z_{L,M}. Für v_L∝w_L ist der Faktor (M_i+a_i)/c_i=1/(τ_{L,M}+b_{L,0})≠0 (**Charakteristik 2**, GS §2). Trägt.

**hergeleitet (Prosa)** — Unabhängigkeit. w_L hat genau eine Komponente auf E, also ist pr_E(w_L) diese Komponente. Die w_L sind unabhängig (RS2), und pr_E ist auf V∞ injektiv (ZA1, SE §1.1: der Kern V∞∩X_{P∉E} ist das A_{n_E}-Bild von W_E, und W_E=X_E wird annulliert). Damit sind die sechs E-Komponenten unabhängig, auch wenn zwei im selben Block liegen. Ein solcher Block ist nach §5 (b) eine eigene Markierung von E. Trägt.

**hergeleitet (Prosa)** — Schluss. Ist β∈{τ_{L,X},τ_{L,Y}}, so gilt M(β)pr_E(w_L)=0. Bei m(β)≥3 hat ker M(β)|X_E Dimension mindestens drei. Nach dem ersten Absatz ist β dann ein eigener Markierungsparameter. Dabei sind τ_{L,X} (Lage auf L) und β (Lage auf E) Werte derselben Operatorvariablen x. Das ist die einzige gemeinsame Größe, und TK benutzt sie richtig. Verwendet werden: E1/E2 an der E-Markierung, FE für Endlichkeit und Leitkoeffizienten, RS2, SE §1.1 und der erste Absatz. Nicht verwendet werden: Skalarität der Außenblöcke, Wurzelverteilungen an den Zentren, g_H, die Defektpfade und RE1. Die Behauptung „ohne Skalarität, ohne g_H“ trägt. Da E höchstens zwei eigene Markierungen hat, erreichen höchstens zwei Parameter m(β)≥3. Trägt.

## 3. Kontrollpunkt 3: TK1 und TK2

**hergeleitet (Prosa)** — TK1, Kante. An skalarem X ist r_X die Wurzelmenge des gemeinsamen Eigenpolynoms. Nach §2 ist das für jede markierende Kante deren Paar der beiden anderen Parameter. Daraus folgen r_X={τ_Y,τ_M}, r_Y={τ_X,τ_M} und, wegen paarweise verschiedener Parameter auf L, r_X∩r_Y={τ_M}. Trägt.

**hergeleitet (Prosa)** — TK1, Blatt. Für die Blattkante XZ gilt r_X={τ_Z,τ_M}. Die Rolle von τ_M innerhalb r_X ist frei, τ_X∉r_X ist zwingend, und am Einerblock Z gilt M_Z(x)=(x+τ_X)(x+τ_M). Am nichtskalaren Grad-2-Zentrum gilt die Regel pro Eigenrichtung. Die zwei Markierungsrichtungen sind unabhängig, und nichtskalar heißt genau verschiedene Eigenpolynome. Die Bemerkungen zu FE stimmen: Drei verschiedene endliche Parameter und drei Punkte legen den Rahmen bis auf Skalar fest, [a] ist dann keiner der drei, aber „kein Y-Punkt“ bleibt eine Zusatzbedingung. Die Fallunterscheidung bei K₃ (Stern oder Dreieck für drei paarweise schneidende, verschiedene Zweiermengen) ist vollständig. Trägt.

**hergeleitet (Prosa)** — TK2. Die lokale Gleichung entsteht aus RE1 an X so: Λ-Geraden durch einen Zweierblock markieren ihn stets. Für H gilt z_{H,X}=s_Hk_X/n_H(X), denn H meidet die Zweierblöcke (DQ C13). z_{E,X}=0, denn X∉E und z_E∈X_E. **Charakteristik 2:** Beim Umstellen der Defektterme steht Plus. Im eindimensionalen Quotienten nach Fk_X (k_X≠0) hat die Koeffizientenmatrix die Spalten η_L(1,τ_{L,X}). Ihr Rang ist eins genau dann, wenn alle τ mit η_L≠0 gleich sind. Null ist der Rang nicht, weil höchstens ein η_L verschwindet (paarweise unabhängige Richtungen). Trägt.

**hergeleitet (Prosa)** — Präzisierung für Grad zwei, die TK2 nicht ausspricht: Bei d=2 und k_X≠0 ist der Rang zwei genau dann, wenn beide η nichtnullig und die beiden τ verschieden sind, sonst eins. Bei k_X=0 ist er stets zwei: Schon der x-Koeffizient Σc_Lu_L=0 erzwingt c=0, weil die beiden u_L unabhängig sind. Für den Formenausschluss entscheidend ist die schon in TK2 genannte Lücke: Das τ einer Richtung, die im Quotienten verschwindet (k_X∝u_{L,X}), geht in keine Zeile ein.

## 4. Kontrollpunkt 4: TK4

**hergeleitet (Prosa)** — Zählung. Bei der Palette {u,v,w} benutzt jede Gerade jeden Wert genau einmal. Also ist m(β) die Zahl der Geraden minus e(β), und Σe=6. Haben alle drei e≤3, so ist jedes m≥3, und TK3 verlangt drei eigene Markierungsparameter. Widerspruch zu m_E≤2. Trägt.

**hergeleitet (Prosa)** — K₄−e, beide GS-Schemata. Mit r_A={u,v}, r_B={u,w}, r_C=r_D={v,w}, ohne CD, ergeben sich die Außenpaare der fünf inneren Kanten: AB {v,w}, AC und AD {u,w}, BC und BD {u,v}. E-Parameter sind u einmal, v zweimal, w zweimal, wie TK sagt. Daraus folgt aber schon m(u)=4, m(v)=3, m(w)=3 **aus den inneren Kanten allein**. TK3 verlangt damit drei eigene Markierungsparameter, ein Widerspruch. Der Ausschluss gilt also für jede Wahl an der Blattkante und für beide Blattlagen. Das ist wichtig: In GS ist die Blattspalte am Ansatzknoten im Quotienten null (k_X in Blattrichtung). Nach TK2 ist ihr τ dort unsichtbar und muss nicht in {u,v,w} liegen. TKs Formulierung „die Blattkante erhöht genau eine dieser Häufigkeiten“ setzt eine gemeinsame Palette voraus, die das GS-Schema nicht erzwingt. Das Ergebnis bleibt richtig, die Begründung ist auf die inneren Kanten zu verkürzen. Trägt mit dieser Korrektur der Begründung.

**hergeleitet (Prosa)** — K₃ (2+1+0), skalares Dreieck. Die inneren Außenpaare sind AB {v,w}, AC {u,w}, BC {u,v}. Jeder Wert hat also bisher m=2. Erst die Blätter entscheiden. Unter der Annahme, dass alle drei Blätter die Palette {u,v,w} benutzen (τ_A=w, τ_B=v), ist TKs Schluss richtig: e(β)≥4 nur, wenn alle drei Blätter dasselbe β∈r_A∩r_B={u} wählen. Dann ist e(u)=4, und v,w sind eigene Markierungsparameter. Trägt, mit der Einschränkung: Ein Blatt mit im Quotienten unsichtbarer Spalte kann ein viertes τ tragen. Dann gilt TK4 nicht, und TK3 ist direkt anzuwenden, wie TK §3 selbst sagt.

**hergeleitet (Prosa)** — K₂ (3+2), Vollkollision. Die Werte e(u)≥1, e(v)≤3 (nur A-Blätter), e(w)≤2 (nur B-Blätter) sind richtig. Daher ist e(u)≥4, also wählen mindestens drei Blätter u. Dann gilt e(v)+e(w)≤2 und m(v),m(w)≥4, also sind v,w eigene Markierungsparameter. Trägt, mit derselben Palettenannahme.

## 5. Kontrollpunkt 5: TK5, mit Schärfung

**hergeleitet (Prosa)** — TK5 wie geschrieben: Bei eigenen Markierungen mit Parametern v,w gilt d_E=8, m_E=2, k_E=6. h_E(v) ist ein nichtnulliges Vielfaches von P_v²⊗ν_E∈X_{P_v}. Wegen der direkten Blockzerlegung verschwinden alle anderen Blockanteile, also M_P(v)z_{E,P}=0 für P≠P_v. Ebenso für w. Abziehen der beiden Gleichungen gibt (v+w)²z+(v+w)Tz=0, also Tz=(v+w)z und Nz=vwz. Das ist das Eigenpolynom (x+v)(x+w) (**Charakteristik 2**: (v+w)²=v²+w²). Die Folgerung am Einerblock stimmt. Trägt.

**hergeleitet (Prosa)** — (a) Korrektur: Der Leitkoeffizient ist ohne Operatorargument zugänglich. z_E=λ_Ea_E²⊗ν_E ist selbst ein reines Quadrat mal ν_E. Wörtlich wie in §1 (ii)–(iv), mit a_E statt βa_E+b_E: Verschwinden alle transversalen Anteile von z_E, so ist [a_E] eine eigene Markierung von E. Das widerspricht FE. Also hat z_E an mindestens sechs Blöcken einen nichtnulligen transversalen Anteil. Bei m_E=2 sind das genau die k_E=6 transversalen Blöcke, und an jedem gilt z_{E,P}≠0. TKs Satz „ohne Operatorargument unzulässig“ ist damit zu streichen. Bei m_E=1 (bzw. 0) folgt nur „an mindestens sechs von sieben (bzw. acht)“. Im Zufallsmodell kommen bei m_E≤1 Zerlegungen vor, in denen z_E an einem transversalen Einerblock verschwindet (Anhang, „kind T1“). Diese Instanzen sind wegen h_{E,P}≢0 unverträglich und wurden verworfen. Sie zeigen nur, dass die Quartikdichotomie allein dort nicht mehr liefert, und sind kein Modell.

**hergeleitet (Prosa)** — (b) Korrektur: Jeder Zweierblock P auf E ist eigene Markierung von E. Es gilt X_P=P²⊗(P^[2])⊥∋P²⊗ν_E (DQ §2 vor C9: „Ein Zweierblock ist stets markiert“). Bei m_E=2 liegen alle Zweierblöcke von E unter {P_v,P_w}. Alle anderen Blöcke sind transversale Einerblöcke. Eigene Markierungen, die Einerblöcke sind, haben die Richtung P²⊗ν_E und tragen keine Λ-Markierung.

**hergeleitet (Prosa)** — (TK5′) Aus (a), (b) und TK5 folgt bei m_E=2 mit eigenen Parametern v,w ohne jede Palettenannahme:

1. Jeder Block P∉{P_v,P_w} auf E ist ein Einerblock mit M_P(x)=(x+v)(x+w).
2. Jede Λ-Gerade, deren E-Markierung nicht in {P_v,P_w} liegt, hat das Außenpaar {v,w}.
3. Ist P_σ (σ∈{v,w}, σ′ der andere Wert) ein Zweierblock, so ist M_{P_σ} nicht skalar, und P_σ trägt höchstens zwei Λ-Markierungen. Trägt es zwei, so sind deren Außenpaare verschieden, beide enthalten σ′, keines enthält σ.

**hergeleitet (Prosa)** — Begründung zu 3: Setze e=P_σ²⊗ν_E und z=z_{E,P_σ}. Dann gilt M_{P_σ}(σ′)z=0 und M_{P_σ}(σ)z=ce mit c≠0. Nach (a) hat z einen nichtnulligen transversalen Anteil, ist also nicht proportional zu e. Ein skalares π(x)I gäbe π(σ)z=ce, ein Widerspruch. Also ist M_{P_σ} nicht skalar und hat höchstens zwei Eigenlinien. Λ-Richtungen sind paarweise unabhängige Eigenlinien. Bei zweien, d₁,d₂ mit Paaren π₁,π₂, schreibe z=αd₁+βd₂. e ist zu keinem d_i proportional, denn ν_E und ν_L sind nicht proportional (Frobeniusinjektivität, **Charakteristik 2**). Aus απ₁(σ)d₁+βπ₂(σ)d₂=ce folgen α,β≠0 und π₁(σ),π₂(σ)≠0. Aus M(σ′)z=0 folgt dann π₁(σ′)=π₂(σ′)=0. π₁≠π₂ gilt, sonst wäre der Block skalar. Bei einer einzigen Λ-Richtung folgt keine Paarbedingung: z ist dann zu d₁ unabhängig, und M_{P_σ}(x)z=(x+σ′)((x+σ)z+c(σ+σ′)⁻¹e) ist mit jedem Paar von d₁ verträglich.

**hergeleitet (Prosa)** — Folgerung für eine gemeinsame Palette {u,v,w} mit eigenen Parametern v,w: Nur eine einzige Zweiermenge aus {u,v,w} enthält σ′ und nicht σ. Jeder eigene Zweierblock trägt also höchstens eine Palettengerade. Alle übrigen Λ-Geraden haben das Außenpaar {v,w}, also den E-Parameter u. Das liefert e(u)≥4 auf einem zweiten Weg und legt die Lage fest:

- **K₂-Restmuster.** Die höchstens zwei Geraden mit E-Parameter v oder w liegen einzeln an verschiedenen eigenen Zweierblöcken von E.
- **K₃-Restmuster** (e(u)=4, e(v)=e(w)=1). AC (Außenpaar {u,w}) und BC ({u,v}) liegen an verschiedenen eigenen Zweierblöcken. Gemeinsam an einem Block verletzen sie 3. Also sind P_v und P_w beide Zweierblöcke mit genau einer Λ-Markierung. Die vier u-Geraden belegen die vier transversalen Einerblöcke (2·2+4=8, k_E=2+4=6). Die zwei fehlenden Richtungen von Q^E liegen je eine in P_v und P_w. Das ist der dritte Typ aus SE2 oder der zweite. Im zweiten sind alle g_H=0, weil der Block ohne κ ein Zweierblock ist und H keine Zweierblöcke trifft.

**offen** — TK5′ ist neu und von mir allein. Teil 1 und die Nichtskalarität aus Teil 3 sind im Zufallsmodell mitgerechnet (§6, Tests (d), (e)). Die Paarbedingung in Teil 3 ist nur in Prosa begründet. TK5′ liefert keinen Widerspruch für K₂ (etwa im Muster mit allen Blatt-E-Parametern u) und keinen für das K₃-Restmuster. Es engt nur die Lage ein.

## 6. Rechenblock

**übernommen (Quelle: eigene Rechnung, Anhang)** — Reines Python, eigene Arithmetik in GF(8) (x³+x+1) und GF(16) (x⁴+x+1), Primitivität im Skript kontrolliert. Zwei Startwerte, gleiche Ergebnisse.

- **Teil 1, Quartiktest DQ C10 auf Tensorebene.** Auf drei Zufallsgeraden über GF(8) und einer über GF(16) wurden alle Teilmengen von 1 bis 6 Punkten (einschließlich Fernpunkt) mit zufälligem transversalem g_P untersucht. Der Rang von P⊗P⊗g_P modulo F³⊗F³⊗ν ist stets min(r,5): 1395 bzw. 21777 Fälle, keine Abweichung. Gegenprobe: Derselbe Punkt mit zwei verschiedenen transversalen g ergibt stets Rang eins, sechs Punkte stets Rang höchstens fünf.
- **Teil 2, lokales Modell auf X_E.** E, Blöcke auf E, z_E=λa²⊗ν_E und Blockoperatoren mit M(x)z_E=λ(xa+b)²⊗ν_E. Die Operatoren werden an Einerblöcken eindeutig bestimmt, an Zweierblöcken zufällig unter den Lösungen gewählt. Inkonsistente Einerblöcke werden verworfen, die Reproduktion von h_E wird für jedes β kontrolliert. Fünf Blockgestalten: m_E=2 mit 2+1+5, 2+2+4 (GF(8)) und 1+1+6 (GF(16)) Dimensionen, m_E=1 und m_E=0 (GF(16)). Tests (a) Dichotomie „0 oder ≥6“ und (b) Rang≥6 für alle Nichtmarkierungsparameter: keine Abweichung. (c) Leitkoeffizient transversal an allen sechs Blöcken bei m_E=2: keine Abweichung. (d) M_P=(x+v)(x+w) an Einerblöcken außerhalb P_v,P_w: keine Abweichung. (e) An eigenen Zweierblöcken reproduziert kein skalarer Operator h_E: alle untersuchten Zweierblöcke, einschließlich solcher in später verworfenen Instanzen. Gegenprobe an eigenen Parametern: Zahl null, Rang unter sechs, in allen Fällen.

**hergeleitet (Prosa)** — Reichweite: Das Modell enthält weder Λ-Geraden noch Defekte noch k. Es kontrolliert nur die lokalen Schritte TK3 (erster Absatz), TK5 und TK5′ (1) sowie die Nichtskalarität aus (3) an Zufallsdaten. Es ist kein Nachweis und kein Gegenmodell des Rahmens.

## 7. Bilanz

**hergeleitet (Prosa)** — Kontrollpunkte 1 bis 3 tragen ohne Korrektur. Bei 4 ist die Begründung des K₄−e-Ausschlusses auf die fünf inneren Kanten zu stützen, das Ergebnis wird dadurch robuster. Bei 5 sind der Vorbehalt zum Leitkoeffizienten und der zu Zweierblöcken zu streichen. An ihre Stelle tritt TK5′.

**offen** — Fehlende Sätze, unverändert gegenüber TK §3, aber genauer gefasst:

- K₂: Ausschluss des Musters mit allen sechs Außenpaaren {v,w}, unter vollständiger E-, Defekt- und RE1-Identität. Nach TK5′ (2) ist das für alle an Einerblöcken markierenden Geraden ohnehin erzwungen.
- K₃: Ausschluss der jetzt starren E-Gestalt (zwei eigene Zweierblöcke mit je einer Λ-Markierung, vier transversale Einerblöcke) zusammen mit den inneren Richtungen AC und BC.
- K₂, K₃ und K₄−e ohne gemeinsame Palette: Anwendung von TK3/TK5′ auf Teilkollisionen und auf Blätter mit im Quotienten unsichtbarem τ.

**hergeleitet (Prosa)** — Kein Statuswechsel, keine Untersuchung von K₃ mit 1+1+1 Blättern oder anderer Tripel.

## Anhang A: Code `tk3check.py`

```python
#!/usr/bin/env python3
"""Random-data checks for TK3/TK5 (A9, rho=3, exceptional line E), char 2.

Part 1: DQ C10 quartic test at tensor level: for distinct points P on a line E
        and transversal g_P in (P^[2])^perp \\ F nu_E, the tensors P(x)P(x)g_P
        modulo F^3(x)F^3(x)nu_E have rank min(r,5).  Counter-check: repeated point
        and r=6 give dependence.
Part 2: local model on X_E (d_E = 8): blocks on E, z_E = lam a^2 (x) nu_E,
        block operators T_P,N_P with M(x) z_E = lam (x a + b)^2 (x) nu_E.
        Checks: (a) for every finite beta the number of blocks with nonzero
        transversal part of h_{E,P}(beta) is 0 or >= 6; (b) rank M(beta)|X_E >= 6
        for beta not an own marking parameter; (c) leading coefficient z_E has
        nonzero transversal part at every transversal block when m_E = 2;
        (d) 1-blocks off the own markings have M_P(x) = (x+v)(x+w);
        (e) at own 2-blocks no scalar block operator reproduces h_E.
        Counter-check: at own marking parameters (a) gives 0 and rank drops.
"""
import itertools, random, sys

STATS_E = []

class GF:
    def __init__(self, k, poly):
        self.k, self.poly, self.q = k, poly, 1 << k
        self.exp, self.log = [0] * (2 * self.q), [0] * self.q
        x = 1
        for i in range(self.q - 1):
            self.exp[i] = x; self.log[x] = i
            x <<= 1
            if x & self.q: x ^= poly
        assert len(set(self.exp[: self.q - 1])) == self.q - 1, "poly not primitive"
        for i in range(self.q - 1, 2 * self.q): self.exp[i] = self.exp[i - (self.q - 1)]
    def mul(self, a, b):
        return 0 if a == 0 or b == 0 else self.exp[self.log[a] + self.log[b]]
    def inv(self, a):
        assert a; return self.exp[(self.q - 1) - self.log[a]]

def rank(F, rows):
    rows = [list(r) for r in rows]; r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        iv = F.inv(rows[r][c]); rows[r] = [F.mul(iv, x) for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                f = rows[i][c]; rows[i] = [x ^ F.mul(f, y) for x, y in zip(rows[i], rows[r])]
        r += 1
    return r

def solve(F, cols, target):
    """coefficients x with sum x_j cols[j] = target (cols independent), or None"""
    n, m = len(cols), len(target)
    A = [[cols[j][i] for j in range(n)] + [target[i]] for i in range(m)]
    r, pivs = 0, []
    for c in range(n):
        piv = next((i for i in range(r, m) if A[i][c]), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        iv = F.inv(A[r][c]); A[r] = [F.mul(iv, x) for x in A[r]]
        for i in range(m):
            if i != r and A[i][c]:
                f = A[i][c]; A[i] = [x ^ F.mul(f, y) for x, y in zip(A[i], A[r])]
        pivs.append(c); r += 1
    if any(A[i][n] for i in range(r, m)): return None
    x = [0] * n
    for i, c in enumerate(pivs): x[c] = A[i][n]
    return x

def dot(F, u, v):
    s = 0
    for a, b in zip(u, v): s ^= F.mul(a, b)
    return s
def sq(F, v): return [F.mul(a, a) for a in v]
def tens(F, a, b, c):  # a (x) b (x) c as 27-vector
    return [F.mul(F.mul(a[i], b[j]), c[k]) for i in range(3) for j in range(3) for k in range(3)]
def add(u, v): return [x ^ y for x, y in zip(u, v)]
def scal(F, s, u): return [F.mul(s, x) for x in u]

def perp_basis(F, w):
    """basis of {g : w.g = 0}"""
    sols = []
    for g in itertools.product(range(F.q), repeat=3):
        if any(g) and dot(F, w, g) == 0 and rank(F, sols + [list(g)]) > len(sols):
            sols.append(list(g))
            if len(sols) == 2: return sols
    return sols

def random_line(F, rng):
    while True:
        n = [rng.randrange(F.q) for _ in range(3)]
        if n[1] or n[2]:  # not the line at infinity
            return n

def points_on(F, n):
    """projective points on n.P=0, affine ones normalized P0=1, plus infinity point(s)"""
    aff, inf = [], []
    for y in range(F.q):
        for z in range(F.q):
            if dot(F, n, [1, y, z]) == 0: aff.append([1, y, z])
    for p in ([0, 1, 0], *[[0, y, 1] for y in range(F.q)]):
        if dot(F, n, p) == 0: inf.append(p)
    return aff, inf

def transversal_g(F, P, nu, rng):
    B = perp_basis(F, sq(F, P))
    while True:
        c = [rng.randrange(F.q) for _ in range(2)]
        g = add(scal(F, c[0], B[0]), scal(F, c[1], B[1]))
        if any(g) and rank(F, [g, nu]) == 2: return g

def mod_nu_rows(F, tensors, nu):
    """rank of tensors modulo F^3(x)F^3(x)nu: append the 9 generators"""
    gens = [tens(F, [int(i == a) for i in range(3)], [int(i == b) for i in range(3)], nu)
            for a in range(3) for b in range(3)]
    return rank(F, tensors + gens) - rank(F, gens)

def part1(F, rng, lines=4):
    ok = bad = 0; cc_dup = cc_six = 0
    for _ in range(lines):
        n = random_line(F, rng); nu = sq(F, n)
        aff, inf = points_on(F, n); pts = aff + inf
        g = {tuple(P): transversal_g(F, P, nu, rng) for P in pts}
        for r in range(1, 7):
            for S in itertools.combinations(pts, r):
                T = [tens(F, P, P, g[tuple(P)]) for P in S]
                rk = mod_nu_rows(F, T, nu)
                if rk == min(r, 5): ok += 1
                else: bad += 1
                if r == 6 and rk < 6: cc_six += 1
        # counter-check: same point twice with two different transversal g
        for P in pts[:3]:
            g2 = transversal_g(F, P, nu, rng)
            T = [tens(F, P, P, g[tuple(P)]), tens(F, P, P, g2)]
            if mod_nu_rows(F, T, nu) < 2: cc_dup += 1
    return ok, bad, cc_dup, cc_six

def param_of(F, P, a, b):
    """x with [x a + b] = [P] (finite), or None"""
    for x in range(F.q):
        v = add(scal(F, x, a), b)
        if rank(F, [v, P]) == 1: return x
    return None

def part2_instance(F, rng, layout):
    """layout: list of block kinds on E: 'M1' own-marked 1-block, 'M2' 2-block, 'T1' transversal 1-block"""
    n = random_line(F, rng); nu = sq(F, n)
    aff, _ = points_on(F, n)
    if len(aff) < len(layout) + 1: return None, "few points"
    rng.shuffle(aff)
    blocks = aff[: len(layout)]; a = aff[len(layout)]   # [a] affine, not a block point
    # b: another point of E (direction), independent of a
    while True:
        bb = rng.choice(aff[: len(layout)] + aff[len(layout) + 1:])
        b = scal(F, rng.randrange(1, F.q), bb)
        if rank(F, [a, b]) == 2: break
    lam = rng.randrange(1, F.q)
    basis, owner = [], []
    for P, kind in zip(blocks, layout):
        if kind == 'M1': gs = [nu]
        elif kind == 'M2': gs = perp_basis(F, sq(F, P))
        else: gs = [transversal_g(F, P, nu, rng)]
        for g in gs:
            basis.append(tens(F, P, P, g)); owner.append(len(owner) and owner[-1] or 0)
        owner[-len(gs):] = [blocks.index(P)] * len(gs)
    if rank(F, basis) != 8: return None, "not direct"
    z = scal(F, lam, tens(F, a, a, nu))
    l = scal(F, lam, add(tens(F, a, b, nu), tens(F, b, a, nu)))
    nr = scal(F, lam, tens(F, b, b, nu))
    cz, cl, cn = solve(F, basis, z), solve(F, basis, l), solve(F, basis, nr)
    assert cz is not None and cl is not None and cn is not None
    # block operators
    ops = {}
    for bi, kind in enumerate(layout):
        idx = [j for j in range(8) if owner[j] == bi]
        zP = [cz[j] for j in idx]; lP = [cl[j] for j in idx]; nP = [cn[j] for j in idx]
        if len(idx) == 1:
            if zP[0] == 0:
                if lP[0] or nP[0]: return None, "inconsistent 1-block (z_P=0, h_P!=0) kind " + kind
                t = rng.randrange(F.q); s = rng.randrange(F.q)
                ops[bi] = ([[t]], [[s]], True)
            else:
                iz = F.inv(zP[0]); ops[bi] = ([[F.mul(lP[0], iz)]], [[F.mul(nP[0], iz)]], False)
        else:
            if not any(zP): return None, "z_P = 0 on 2-block"
            # (e) own 2-block: no scalar operator reproduces h_E (z_P, l_P, n_P span the block)
            STATS_E.append(rank(F, [zP, lP, nP]) == 2)
            y = [1, 0] if rank(F, [zP, [1, 0]]) == 2 else [0, 1]
            # matrix with columns zP,y -> (lP, rand), (nP, rand)
            def opmap(img_z):
                img_y = [rng.randrange(F.q), rng.randrange(F.q)]
                # Op * [zP y] = [img_z img_y]  => Op = [img_z img_y] [zP y]^-1
                det = F.mul(zP[0], y[1]) ^ F.mul(zP[1], y[0]); idt = F.inv(det)
                inv = [[F.mul(y[1], idt), F.mul(y[0], idt)], [F.mul(zP[1], idt), F.mul(zP[0], idt)]]
                C = [[img_z[0], img_y[0]], [img_z[1], img_y[1]]]
                return [[F.mul(C[i][0], inv[0][j]) ^ F.mul(C[i][1], inv[1][j]) for j in range(2)] for i in range(2)]
            ops[bi] = (opmap(lP), opmap(nP), False)
    own = {bi: param_of(F, blocks[bi], a, b) for bi, k in enumerate(layout) if k in ('M1', 'M2')}
    return dict(F=F, n=n, nu=nu, blocks=blocks, layout=layout, a=a, b=b, lam=lam,
                basis=basis, owner=owner, cz=cz, ops=ops, own=own), "ok"

def Mbeta(F, op, beta):
    T, N = op[0], op[1]; d = len(T); b2 = F.mul(beta, beta)
    return [[(b2 if i == j else 0) ^ F.mul(beta, T[i][j]) ^ N[i][j] for j in range(d)] for i in range(d)]

def part2(F, rng, layout, trials):
    stats = dict(inst=0, skipped={}, a_ok=0, a_bad=0, b_ok=0, b_bad=0, c_ok=0, c_bad=0,
                 d_ok=0, d_bad=0, cc_zero=0, cc_rank_low=0, cc_total=0, min_rank_nonmark=99)
    for _ in range(trials):
        inst, why = part2_instance(F, rng, layout)
        if inst is None:
            stats['skipped'][why] = stats['skipped'].get(why, 0) + 1; continue
        stats['inst'] += 1
        nu, a, b, lam = inst['nu'], inst['a'], inst['b'], inst['lam']
        basis, owner = inst['basis'], inst['owner']
        own_params = set(inst['own'].values())
        for beta in range(F.q):
            h = scal(F, lam, tens(F, *(2 * [add(scal(F, beta, a), b)]), nu))
            ch = solve(F, basis, h)
            # (a) transversal count via block components
            cnt = 0; rk = 0
            for bi in range(len(layout)):
                idx = [j for j in range(8) if owner[j] == bi]
                comp = [0] * 27
                for j in idx: comp = add(comp, scal(F, ch[j], basis[j]))
                if any(comp) and mod_nu_rows(F, [comp], nu) == 1: cnt += 1
                rk += rank(F, Mbeta(F, inst['ops'][bi], beta))
            # consistency: block operator reproduces h
            for bi in range(len(layout)):
                idx = [j for j in range(8) if owner[j] == bi]
                zP = [inst['cz'][j] for j in idx]; MB = Mbeta(F, inst['ops'][bi], beta)
                img = [0] * len(idx)
                for i in range(len(idx)):
                    for j in range(len(idx)): img[i] ^= F.mul(MB[i][j], zP[j])
                assert img == [ch[j] for j in idx], "operator does not reproduce h_E"
            if beta in own_params:
                stats['cc_total'] += 1
                if cnt == 0: stats['cc_zero'] += 1
                if rk < 6: stats['cc_rank_low'] += 1
            else:
                if cnt == 0 or cnt >= 6: stats['a_ok'] += 1
                else: stats['a_bad'] += 1
                if cnt >= 6: pass
                if rk >= 6: stats['b_ok'] += 1
                else: stats['b_bad'] += 1
                stats['min_rank_nonmark'] = min(stats['min_rank_nonmark'], rk)
        # (c) leading coefficient transversal at every transversal block (m_E = 2)
        if sum(k in ('M1', 'M2') for k in layout) == 2:
            for bi, kind in enumerate(layout):
                if kind == 'M1': continue
                idx = [j for j in range(8) if owner[j] == bi]
                comp = [0] * 27
                for j in idx: comp = add(comp, scal(F, inst['cz'][j], basis[j]))
                if any(comp) and mod_nu_rows(F, [comp], nu) == 1: stats['c_ok'] += 1
                else: stats['c_bad'] += 1
            # (d) 1-blocks off own markings: M_P(x) = (x+v)(x+w)
            v, w = sorted(own_params)
            for bi, kind in enumerate(layout):
                if kind != 'T1': continue
                T, N = inst['ops'][bi][0][0][0], inst['ops'][bi][1][0][0]
                if T == v ^ w and N == F.mul(v, w): stats['d_ok'] += 1
                else: stats['d_bad'] += 1
    return stats

if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 20261209
    rng = random.Random(seed)
    GF8, GF16 = GF(3, 0b1011), GF(4, 0b10011)
    print("seed", seed)
    for F in (GF8, GF16):
        print(f"[part1 GF({F.q})] quartic test ok/bad, dup-countercheck, six-dependent:",
              part1(F, rng, lines=3 if F.q == 8 else 1))
    layouts = {
        "GF8: M2 M1 T1x5": (GF8, ['M2', 'M1'] + ['T1'] * 5),
        "GF8: M2 M2 T1x4": (GF8, ['M2', 'M2'] + ['T1'] * 4),
        "GF16: M1 M1 T1x6": (GF16, ['M1', 'M1'] + ['T1'] * 6),
        "GF16: M1 T1x7 (m_E=1)": (GF16, ['M1'] + ['T1'] * 7),
        "GF16: T1x8 (m_E=0)": (GF16, ['T1'] * 8),
    }
    for name, (F, lay) in layouts.items():
        STATS_E.clear()
        print(f"[part2 {name}]", part2(F, rng, lay, trials=40 if F.q == 8 else 25),
              "(e) own 2-blocks non-scalar:", sum(STATS_E), "of", len(STATS_E))
```

Aufruf: `python3 tk3check.py 20261209` und `python3 tk3check.py 7`, Python 3 ohne Zusatzpakete.

## Anhang B: Rohausgabe

```
seed 20261209
[part1 GF(8)] quartic test ok/bad, dup-countercheck, six-dependent: (1395, 0, 9, 252)
[part1 GF(16)] quartic test ok/bad, dup-countercheck, six-dependent: (21777, 0, 3, 12376)
[part2 GF8: M2 M1 T1x5] {'inst': 31, 'skipped': {'not direct': 4, 'inconsistent 1-block (z_P=0, h_P!=0) kind M1': 5}, 'a_ok': 186, 'a_bad': 0, 'b_ok': 186, 'b_bad': 0, 'c_ok': 186, 'c_bad': 0, 'd_ok': 155, 'd_bad': 0, 'cc_zero': 62, 'cc_rank_low': 62, 'cc_total': 62, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 36 of 36
[part2 GF8: M2 M2 T1x4] {'inst': 37, 'skipped': {'not direct': 3}, 'a_ok': 222, 'a_bad': 0, 'b_ok': 222, 'b_bad': 0, 'c_ok': 222, 'c_bad': 0, 'd_ok': 148, 'd_bad': 0, 'cc_zero': 74, 'cc_rank_low': 74, 'cc_total': 74, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 74 of 74
[part2 GF16: M1 M1 T1x6] {'inst': 21, 'skipped': {'inconsistent 1-block (z_P=0, h_P!=0) kind M1': 4}, 'a_ok': 294, 'a_bad': 0, 'b_ok': 294, 'b_bad': 0, 'c_ok': 126, 'c_bad': 0, 'd_ok': 126, 'd_bad': 0, 'cc_zero': 42, 'cc_rank_low': 42, 'cc_total': 42, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 0 of 0
[part2 GF16: M1 T1x7 (m_E=1)] {'inst': 12, 'skipped': {'inconsistent 1-block (z_P=0, h_P!=0) kind T1': 9, 'not direct': 3, 'inconsistent 1-block (z_P=0, h_P!=0) kind M1': 1}, 'a_ok': 180, 'a_bad': 0, 'b_ok': 180, 'b_bad': 0, 'c_ok': 0, 'c_bad': 0, 'd_ok': 0, 'd_bad': 0, 'cc_zero': 12, 'cc_rank_low': 12, 'cc_total': 12, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 0 of 0
[part2 GF16: T1x8 (m_E=0)] {'inst': 17, 'skipped': {'inconsistent 1-block (z_P=0, h_P!=0) kind T1': 7, 'not direct': 1}, 'a_ok': 272, 'a_bad': 0, 'b_ok': 272, 'b_bad': 0, 'c_ok': 0, 'c_bad': 0, 'd_ok': 0, 'd_bad': 0, 'cc_zero': 0, 'cc_rank_low': 0, 'cc_total': 0, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 0 of 0
```

```
seed 7
[part1 GF(8)] quartic test ok/bad, dup-countercheck, six-dependent: (1395, 0, 9, 252)
[part1 GF(16)] quartic test ok/bad, dup-countercheck, six-dependent: (21777, 0, 3, 12376)
[part2 GF8: M2 M1 T1x5] {'inst': 30, 'skipped': {'not direct': 7, 'inconsistent 1-block (z_P=0, h_P!=0) kind M1': 3}, 'a_ok': 180, 'a_bad': 0, 'b_ok': 180, 'b_bad': 0, 'c_ok': 180, 'c_bad': 0, 'd_ok': 150, 'd_bad': 0, 'cc_zero': 60, 'cc_rank_low': 60, 'cc_total': 60, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 33 of 33
[part2 GF8: M2 M2 T1x4] {'inst': 33, 'skipped': {'not direct': 7}, 'a_ok': 198, 'a_bad': 0, 'b_ok': 198, 'b_bad': 0, 'c_ok': 198, 'c_bad': 0, 'd_ok': 132, 'd_bad': 0, 'cc_zero': 66, 'cc_rank_low': 66, 'cc_total': 66, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 66 of 66
[part2 GF16: M1 M1 T1x6] {'inst': 21, 'skipped': {'inconsistent 1-block (z_P=0, h_P!=0) kind M1': 2, 'not direct': 2}, 'a_ok': 294, 'a_bad': 0, 'b_ok': 294, 'b_bad': 0, 'c_ok': 126, 'c_bad': 0, 'd_ok': 126, 'd_bad': 0, 'cc_zero': 42, 'cc_rank_low': 42, 'cc_total': 42, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 0 of 0
[part2 GF16: M1 T1x7 (m_E=1)] {'inst': 12, 'skipped': {'inconsistent 1-block (z_P=0, h_P!=0) kind T1': 10, 'not direct': 2, 'inconsistent 1-block (z_P=0, h_P!=0) kind M1': 1}, 'a_ok': 180, 'a_bad': 0, 'b_ok': 180, 'b_bad': 0, 'c_ok': 0, 'c_bad': 0, 'd_ok': 0, 'd_bad': 0, 'cc_zero': 12, 'cc_rank_low': 12, 'cc_total': 12, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 0 of 0
[part2 GF16: T1x8 (m_E=0)] {'inst': 15, 'skipped': {'inconsistent 1-block (z_P=0, h_P!=0) kind T1': 8, 'not direct': 2}, 'a_ok': 240, 'a_bad': 0, 'b_ok': 240, 'b_bad': 0, 'c_ok': 0, 'c_bad': 0, 'd_ok': 0, 'd_bad': 0, 'cc_zero': 0, 'cc_rank_low': 0, 'cc_total': 0, 'min_rank_nonmark': 6} (e) own 2-blocks non-scalar: 0 of 0
```

Lesehilfe: In Teil 1 bedeutet das Tupel (Fälle mit Rang min(r,5), Abweichungen, Gegenprobe Doppelpunkt mit Rang <2 von je drei Punkten pro Gerade, Sechserteilmengen mit Rang <6). In Teil 2 zählen a/b je (Instanz, Nichtmarkierungsparameter), c/d je transversalem Block, cc je (Instanz, eigenem Parameter). Verworfene Instanzen („skipped“) sind Zufallsdaten, die die Rohpfadidentität an einem Einerblock nicht erfüllen können oder keine direkte Blockzerlegung ergeben.
