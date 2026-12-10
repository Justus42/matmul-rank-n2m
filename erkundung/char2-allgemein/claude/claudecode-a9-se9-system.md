Außerhalb der Stufen, ungeprüft, kein Status.

# A₉, ρ = 3: das endliche System SE9 im kleinsten Teilfall von (6,3,1)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-se9-system.md`. Skript: `claudecode-a9-se9-system.py` im selben Ordner. Kürzel (Pfade relativ zu `erkundung/char2-allgemein/`): SDE = `claude/chatgpt-a9-sechs-drei-eins.md`, RS = `claude/chatgpt-a9-r-hoechstens-sechs.md`, ORS = `claude/opus-gegenlesung-a9-r-hoechstens-sechs.md`, ZA = `claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md`, CC = `claude/claudecode-a9-sd6-system.md`, RE = `claude/chatgpt-a9-rho3-ersatz.md`, DQ = `chatgpt-a9-uomega7-defektgerade.md`.

**hergeleitet (Prosa)** — Ergebnis in drei Sätzen. Das System ist **leer**, und zwar nicht nur im kleinsten Teilfall, sondern für die ganze K₄-Außenform von (6,3,1): Schon die Quotientengleichung RE5 an den vier K₄-Knoten lässt für die Λ-Koeffizienten aller Paarrelationen zusammen höchstens einen zweidimensionalen Raum zu, der Relationsraum R ist aber dreidimensional und bettet nach RS6 in die Λ-Koeffizienten ein. Die lokalen Schritte sind durch Gröbner-Basen über GF(2) entschieden ({1}), der globale Schritt ist ein kurzes Graphenlemma, das die erschöpfende Suche über GF(2), GF(4) und GF(8) bestätigt. Kostenfall d_H, die Restblöcke P, Q, die Werte g_H, der Parameter β, J und p_H werden nicht gebraucht; für die übrigen Außenformen aus SE1 reicht das Argument nur generisch und unter Zusatzbedingungen (§4).

**offen** — Die Reduktion in §2 ist kurz, neu und von mir allein. Sie braucht eine unabhängige Gegenlesung, bevor sich jemand auf sie stützt. Sie stützt sich auf die ungeprüften Eingänge RE1, ZA6 (über SE1), RS3 und RS6.

## 0. Lesestand, Offenlegung, Verbrauch

**übernommen (Quelle: Repo)** — `main` bei `f4ed47cf5e8acd43205a45c707db7fb5e66db36f`. Gelesen (Blob, Umfang):

| Datei | Blob | Umfang |
|---|---|---|
| `CLAUDE.md` | `1152cc52` | ganz (eingeblendet und gelesen) |
| `claude/auftrag-claudecode-a9-se9-system.md` | `f24ca553` | ganz |
| SDE | `1e95031b` | ganz |
| RS | `c569d3fe` | ganz |
| ORS | `1f4d6340` | ganz (Übersicht und §1 bis §5; die Datei endet dort) |
| ZA | `bffbc6aa` | §0, Überschrift §1.1, §1.3, §1.4 |
| CC | `b466f2b6` | ganz |
| `claude/claudecode-a9-sd6-system.py` | `afa9477e` | ganz |
| RE | `9ce2f048` | §0 bis §4 |
| DQ | `d4f2451e` | §2 bis §5 |
| `versuche/V-C4-a9-koeffizientenspann.md` | `0d2d6a64` | Zeilen 1–30 |

**hergeleitet (Prosa)** — Offenlegung:

- Mehr gelesen als verlangt: CC ganz statt §2, §3; RE §0 und §4; ZA §0; ORS über die Übersicht hinaus. Benutzt habe ich daraus nur Notation und die in §2.1 genannten Eingänge.
- `versuche/`: Verzeichnisliste und `V-C4-a9-koeffizientenspann.md` (Rangroute über C₄). Kein Eintrag zu SE9 oder zu (6,3,1). Der Eintrag betrifft einen anderen Ansatz und geht nicht ein.
- Eine Liste von `erkundung/char2-allgemein/claude/` zeigte Dateinamen weiterer Aufträge und Gegenlesungen. Geöffnet habe ich davon keine. `STATUS.md`, `LOG.md`, `PROTOKOLL.md`, `pruefvermerke/` und `archiv/` habe ich nicht geöffnet; der Auftrag liegt außerhalb der Stufen und nennt sie nicht.
- Außer `CLAUDE.md` und dem Sitzungsauftrag wurde mir nichts aus dem Projekt eingeblendet, insbesondere kein Projektgedächtnis und kein Prüfvermerk.
- Die Körperarithmetik im Skript ist eigenständig, mit denselben Polynomen wie in CC (t² + t + 1, t³ + t + 1); für Teil 4 kommt x¹⁶ + x¹² + x³ + x + 1 dazu (Primitivität prüft das Skript).

**hergeleitet (Prosa)** — Verbrauch: kein Subagent, kein Fremdmodell. Ein Rechenblock von 14:23 bis 14:28 UTC, zusammen etwa 5 Minuten: ein erster Lauf (57 s), danach eine korrigierte Gegenprobe (§3.3) und Teil 4b, dann der Hauptlauf (2 min 41 s). Davor die Installation von SymPy.

## 1. Aufstellen

### 1.1 Inzidenztyp

**übernommen (Quelle: SDE §1.1, §2; Auftrag)** — Tripel (6,3,1): sechs Λ-Geraden, drei Defektgeraden H₁, H₂, H₃, eine Ausnahmegerade E mit X_E = W_E, dim X_E = 8. Außenform K₄: vier Zweierblöcke A, B, C, D außerhalb E, ein isolierter Einerblock Z, die sechs Λ-Geraden sind die Kanten XY; jede markiert einmal auf E und in ihren beiden Endknoten. Kleinster Teilfall: d_H = 0 für alle H; zwei Restblöcke P, Q auf E mit κ_Pκ_Q ≠ 0; alle g_H ≠ 0; gemeinsamer Schnittparameter β (SE5); dim J = 1 mit vollem Sechserträger; p_H = 6.

**hergeleitet (Prosa)** — Bezeichnungen: E(X) sind die drei Kanten am Knoten X, M_L ist der Markierungsblock von L auf E, b_E die Zahl der Zweierblöcke auf E. Keine drei Knoten sind kollinear (sonst fielen zwei Kanten zusammen). Die Verteilung der sechs E-Markierungen auf die Blöcke von E und die Lage von P, Q (Einerblock ohne Markierung oder Zweierblock mit genau einer Markierung) bilden eine endliche Fallliste. Ich stelle sie nicht auf; §2 braucht sie nicht.

### 1.2 Unbekannte und Gleichungen

**hergeleitet (Prosa)** — Liste nach SDE §2 (SE9 mit den echten RE1-Faktoren, zwei Basisrelationen aus C_Δ, dritte mit c_E = 1), dazu SE1 bis SE8. Alle Rechnungen über F, Charakteristik 2; Ungleichungen über Hilfsvariablen (u·f + 1 = 0). Die Zählung gilt für die naheliegende Kodierung in Blockkoordinaten, wie in CC §1.2.

| Nr. | Gruppe | Unbekannte | Gleichungen | Ungleichungen | Quelle |
|---|---|---|---|---|---|
| U1 | Blockpunkte (affin, P₀ = 1) | außen 10, auf E 2(8 − b_E) | Inzidenz mit E: 8 − b_E | Punkte verschieden; keine drei Knoten kollinear | SE1, DQ (C7) |
| U2 | Richtung G_P an Einerblöcken | 9 − 2b_E | – | – | DQ §2 vor (C9) |
| U3 | Normalen n_L, zehn Geraden | 20 | Kanten durch ihre Knoten: 12; durch M_L: 6 | kubische Unisolvenz; n_H(P) ≠ 0 an allen 13 − b_E Blöcken (d_H = 0) | DQ §2, SE1 |
| U4 | Rahmen a_L, b_L, λ_L | 60 | n_L(a_L) = n_L(b_L) = 0: 20 | λ_L ≠ 0; FE: [a_L] kein Blockpunkt | RE §0 |
| U5 | Blockoperatoren T_P, N_P | 50 + 4b_E | – | – | DQ §2 |
| U6 | k in Blockkoordinaten | 17 | Bk = 0: 27 | rk B = 16; rk(k, Tk, Nk) = 3 | DQ (C12) |
| U7 | Blockkoordinaten von z_L | 170 (Hilfsgrößen) | Zerlegung λa²⊗ν: 10 × 18 | z_L genau an den Markierungen ≠ 0 (Λ) | FL/EI |
| G1 | Rohpfade M(x)z_L = h_L(x) | – | Tz_L, Nz_L: 10 × 34 = 340 | – | SDE §2 |
| G2 | Defekt / nichtdefekt | s₁, s₂, s₃ | A_{n_H}z_H = s_Hk: 51; A_{n_L}z_L = 0 auf Λ ∪ {E}: 119 | s_H ≠ 0 | DQ (C13) |
| G3 | volle Begleiteigenbasis | Eigenvektoren, Eigenwerte je Block | Eigengleichungen | Basisdeterminante ≠ 0 je Block | RE §2.1, DQ §5.1 |
| G4 | K₄-Wurzeln | α, γ_A, …, γ_D | M_X(x) = (x + α)(x + γ_X)I: 32 (folgt aus G1, G3) | γ_X paarweise verschieden und ≠ α | SE1, ZA6 |
| G5 | Restkoordinate | – | – | κ_P, κ_Q ≠ 0; g_H ≠ 0 nach SE3: 3 | SE2, SE3 |
| G6 | gemeinsamer Parameter | β | K₂(β) außen null: 9; [βa_H + b_H] ∈ E: 3 | – | SE5 |
| G7 | J = D⁺ ∩ W | θ_L: 6; (u, v, w): 3 | Σθ_Lw_L = uk + vTk + wNk: 17; dim J = 1 (Rangbedingung) | θ_L ≠ 0; p_H = 6: Schnittpunkte H ∩ L verschieden | SE8, SDE §1.5 |
| G8 | SE9, zwei Basisrelationen | c_L: 12; d_c: 4 | je Block und Koeffizient: 2 × 17 × 2 = 68 | – | SE9 |
| G9 | dritte Relation, c_E = 1 | c_L: 6; d_c: 2 | volle RE1 mit E-Beitrag: 34 | – | SDE §2, letzter Absatz |

**hergeleitet (Prosa)** — Summe: 224 Unbekannte, unabhängig von b_E, dazu 170 Hilfsgrößen. Es kommen rund 925 Gleichungen zusammen (926 − b_E); G3 ist nicht mitgezählt, weil seine Größe von der Blockgestalt abhängt. Den Grad des vollen Systems habe ich nicht bestimmt. Die Fernvektoren w_L brauchen keine eigenen Unbekannten: w_L ist ein festes nichtnulliges Vielfaches des Lifts v_L = c_i⁻¹(A_i + a_iI)z_L (RS1, RS2).

### 1.3 Eingänge und wie sie eingehen

**hergeleitet (Prosa)** —

- **SE1 mit ZA6** (K₄-Form, gemeinsame Wurzel α, verschiedene γ_X): geht in §2 als Markierungsparameter τ_{XY,X} = γ_Y ein. Nur ihre Verschiedenheit an jedem Knoten wird gebraucht.
- **RE1 für jedes c ∈ R**: geht an den vier Knoten ein, in der Quotientenform RE5. Die Geometrie der Defektterme (RS7) wird nicht ausgewertet.
- **RS3** (dim R = 3) und **RS6** (jede nichttriviale Paarrelation hat mindestens fünf aktive Ω-Geraden): gehen in die Zählung R3 ein.
- **SE2 bis SE9, d_H = 0, G5 bis G9**: gehen in das Teilsystem nicht ein. Das Teilsystem ist damit schwächer als das volle; seine Leere überträgt sich, und zwar auf alle Teilfälle der K₄-Form (§4.1).
- **Operatorfortsetzung, Begleiteigenbasis, kubische Unisolvenz**: nur soweit sie in ZA6 und RE1 stecken; nicht als eigene Gleichung.

## 2. Reduzieren

### 2.1 Übernommene Eingänge

**übernommen (Quelle: SDE, ZA, RE, RS, ORS, DQ)** —

- (E1) SE1, ZA6: An jedem Knoten X sind T_X, N_X skalar, M_X(x) = (x + α)(x + γ_X)I, die γ_X sind paarweise verschieden. Für die Kante XY gilt τ_{XY,X} = γ_Y, τ_{XY,Y} = γ_X, τ_{XY,M} = α.
- (E2) FL/EI, DQ §2: z_L (L ∈ Λ) hat genau an den drei Markierungen nichtnullige Komponenten, an X in Richtung X²⊗ν_L. Die drei Richtungen an einem Knoten sind paarweise unabhängig (ν_L nicht proportional, Frobeniusinjektivität, **Charakteristik 2**).
- (E3) RE1: Für jedes c ∈ R gibt es ein lineares d_c(x) mit Σ_{L∈Ω} c_L F_{L,P}(x)z_{L,P} = d_c(x)k_P an jedem Block P. Auf L ist F_{L,P}(x) = (x + τ_{L,P})/(τ_{L,P} + b_{L,0}), der Nenner ist nichtnullig (P affin).
- (E4) DQ (C13), Tabelle: Defektgeraden tragen bei ρ = 3 nur Einerblöcke; also meidet jede H die vier Knoten, und an einem Knoten gilt z_{H,X} = s_Hk_X/n_H(X). E ist nichtdefekt, z_E ∈ X_E, und die Knoten liegen nicht auf E.
- (E5) RS3, RE §0: R = ker(F^Ω → U′) hat Dimension drei.
- (E6) RS6 (in ORS §3 nachgerechnet, mit der Bemerkung, dass es für jede Menge von höchstens vier Geraden gilt): Höchstens vier verschiedene Ω-Paarzeilen sind unabhängig.

### 2.2 Die Reduktion

**hergeleitet (Prosa)** — (R0) Knotengleichung. An einem Knoten X tragen nach (E2), (E4) nur die drei Kanten XY bei; die Defektterme sind Vielfache von k_X, E trägt nichts bei. (E3) lautet dort

  Σ_{Y} c_{XY} (x + γ_Y) u_{XY} = B_X(c; x) k_X,  u_{XY} = z_{XY,X}/(γ_Y + b_{XY,0}),

mit B_X(c; x) = d_c(x) + Σ_H c_H s_H F_{H,X}(x)/n_H(X) (**Charakteristik 2**: Plus beim Umstellen). Das ist RS7 an X. Die Vektoren u_{XY} sind nichtnullig und paarweise unabhängig.

**hergeleitet (Prosa)** — (R1) Lokales Lemma. Seien u₁, u₂, u₃ paarweise unabhängig in einem zweidimensionalen Raum, γ₁, γ₂, γ₃ verschieden und κ beliebig. Der Raum N(κ) der (a₁, a₂, a₃), für die ein lineares b(x) mit Σ a_j(x + γ_j)u_j = b(x)κ existiert, ist

- null, wenn κ = 0 ist *(System N0)*;
- höchstens eine Gerade *(System N1)*, und zwar
- mit vollem Träger, wenn κ ≠ 0 zu keinem u_j proportional ist *(System N2)*;
- die Einheitsgerade von j, wenn κ ≠ 0 zu u_j proportional ist *(System N3)*.

Begründung. Bei κ = 0 liefert der Koeffizientenvergleich Σ a_ju_j = 0 und Σ a_jγ_ju_j = 0. Drei paarweise unabhängige Vektoren in der Ebene haben eine eindimensionale Relationsmenge mit vollem Träger. Liegen (a_j) und (a_jγ_j) beide darin und ist a ≠ 0, so folgt γ₁ = γ₂ = γ₃. Bei κ ≠ 0 rechne im eindimensionalen Quotienten nach Fκ, mit Bildern η_j der u_j; höchstens ein η_j ist null. Die Bedingungen sind Σ a_jη_j = 0 und Σ a_jη_jγ_j = 0. Sind alle η_j ≠ 0, ist die Lösung (a_jη_j) ∈ F·(γ₂ + γ₃, γ₁ + γ₃, γ₁ + γ₂), voller Träger. **Charakteristik 2:** Summe und γ-gewichtete Summe dieses Vektors verschwinden. Ist η₁ = 0, so folgt a₂η₂(γ₂ + γ₃) = 0, also a₂ = a₃ = 0, und a₁ ist frei. Zu jeder solchen Lösung liegt die linke Seite in F[x]κ, b(x) existiert also.

**hergeleitet (Prosa)** — In den Kantenkoordinaten c_{XY} ist der lokale Lösungsraum N_X ⊆ F^{E(X)} das Bild von N(k_X) unter Division durch die festen Faktoren aus u_{XY}. Diese Umskalierung erhält die drei Typen. Also ist N_X null, eine Gerade mit vollem Träger oder die Einheitsgerade einer Kante an X.

**hergeleitet (Prosa)** — (R2) Globales Lemma. Sei N = {c ∈ F^Λ : c|_{E(X)} ∈ N_X für alle vier Knoten}, wobei jedes N_X einen der drei Typen aus R1 hat (oder in einem solchen liegt). Dann ist dim N ≤ 2.

- Kein Knoten hat vollen Träger. Dann kann c_e ≠ 0 nur sein, wenn beide Endknoten von e die Einheitsgerade von e tragen. Jeder Knoten zeigt auf höchstens eine Kante, diese Kanten bilden eine Paarung im K₄, also höchstens zwei Kanten. N liegt im Spann ihrer Einheitsvektoren.
- Ein Knoten X hat N_X = Fv mit vollem Träger. Setze f(c) durch c|_{E(X)} = f(c)v. Im Kern von f verschwinden die drei Kanten an X. Ein anderer Knoten Y hat dann an XY den Eintrag null; trägt Y vollen Träger oder die Einheitsgerade von XY, ist c|_{E(Y)} = 0. Übrig bleiben Kanten YY′ des Dreiecks gegenüber X, deren beide Enden auf YY′ zeigen. Davon gibt es höchstens eine, denn zwei Dreieckskanten teilen einen Knoten. Also dim ker f ≤ 1 und dim N ≤ 2.

Gleichheit tritt nur im ersten Fall bei einer perfekten Paarung auf; dann hat jedes c ∈ N höchstens zwei aktive Kanten.

**hergeleitet (Prosa)** — (R3) Zählung. Die Projektion p_Λ: R → F^Λ ist injektiv: Ein c ∈ R mit c|_Λ = 0 ist eine Paarrelation unter den vier äußeren Geraden H₁, H₂, H₃, E, also nach (E6) null. Nach (E5) ist dim p_Λ(R) = 3. Nach R0 und R1 liegt p_Λ(R) in N, nach R2 ist dim N ≤ 2. Widerspruch. *(Systeme N0 bis N3 und die globale Suche)*

**hergeleitet (Prosa)** — Damit ist die K₄-Außenform von (6,3,1) unerfüllbar. Benutzt werden nur (E1) bis (E6). Nicht benutzt werden: d_H, die Lage und Art von P, Q, die Werte g_H und damit die Einheitsfälle aus SE2, der Parameter β (SE4, SE5), SE6, SE7, J und p_H (SE8), die Geometrie der Defektterme in B_X, die Wahl der Basisrelationen in SE9, kubische Unisolvenz, FE außer der Endlichkeit der τ, die Begleiteigenbasis außer über ZA6. Ein Abgleich mit SDE ergibt keinen Widerspruch zu dessen Aussagen: SDE §2 nennt den K₄-Kostenteilfall ausdrücklich als nicht ausgeschlossen und als Prüfstein, und RE §2.2 hält fest, dass RE5 an einem einzelnen Zweierblock in K keine Unmöglichkeit liefert. Das stimmt mit R1 überein; der Widerspruch entsteht erst aus der Kopplung der vier Knoten über die Kanten.

### 2.3 Die Fragen aus Schritt 2

**hergeleitet (Prosa)** — K₂(β) in W oder nicht: Für das Ergebnis muss das nicht entschieden werden. Als Nebenbefund folgt β = α in beiden Fällen, und zwar ohne SE6 und SE7. Nach SE5 (im Teilfall des Auftrags vorausgesetzt) verschwindet K₂(β) außerhalb E, an den Knoten also (β + α)(β + γ_X)k_X. Ist β ≠ α, so ist β höchstens einem γ_X gleich, und mindestens drei Knoten liegen außerhalb K. Nach R1 (Typ null) verschwinden dann für jedes c ∈ R alle Kanten an diesen drei Knoten. Jede K₄-Kante hat einen Endpunkt unter ihnen, also p_Λ(R) = 0, im Widerspruch zu R3.

**hergeleitet (Prosa)** — Die volle Polynomgleichung RS7 an den Knoten: Ihr Quotient nach Fk_X (RE5) legt die drei Kantenkoeffizienten an X auf eine Gerade fest (R1). Die k_X-Komponente bestimmt danach nur noch B_X(c; x). Der Widerspruch braucht diese zweite Hälfte nicht, also auch nicht die Defektterme Σ_H c_H s_H F_{H,X}/n_H(X).

### 2.4 Normierung und Größe der Teilsysteme

**hergeleitet (Prosa)** — Normierung im Skript: Ein Basiswechsel in X_X bewegt die u_j und k_X gemeinsam. Er bringt u₁, u₂ auf die Richtungen (1, 0), (0, 1). Die Skalierungen der u_j gehen in die a_j ein; Dimension und Träger von N(κ) ändern sich dabei nicht. Also u₁ = (1, 0), u₂ = (0, 1), u₃ = (p, q) mit pq ≠ 0 (paarweise Unabhängigkeit). k_X = (k₁, k₂) ist beliebig, auch null. Die γ_j bleiben allgemein.

**übernommen (Quelle: eigene Rechnung)** — Größe der Teilsysteme (Ungleichungen als Hilfsvariablen mitgezählt, Grad = höchster Totalgrad):

| System | Inhalt | Fälle | Variablen | Gleichungen | davon Ungleichungen | Grad |
|---|---|---:|---:|---:|---:|---:|
| N0 | k_X = 0, Lösung mit c_j ≠ 0 | 3 | 14 | 10 | 6 | 3 |
| N1 | zwei Lösungen mit nichtnulligem 2×2-Minor | 3 | 23 | 14 | 6 | 3 |
| N2 | k_X zu keinem u_j proportional, Lösung mit c_j = 0 ≠ c_l | 6 | 21 | 14 | 9 | 3 |
| N3 | k_X proportional u_j, Lösung mit c_l ≠ 0 (l ≠ j) | 6 | 18 | 11 | 6 | 3 |

## 3. Entscheiden

### 3.1 Gröbner-Basen über GF(2)

**übernommen (Quelle: eigene Rechnung)** — SymPy 1.14.0, `groebner(..., modulus=2, order='grevlex')`. Kontrolle wie in CC: GB(x² + 1, x + 1) ist mod 2 gleich [x + 1] und über ℚ gleich [1]. Ergebnisse:

| System | GB = {1} | Zeit je Fall | Zertifikat |
|---|---|---:|---|
| N0, drei Fälle | ja | unter 0,01 s | Kofaktoren, mod 2 nachgerechnet |
| N1, drei Minoren | ja | 4,0 s / 5,9 s / 6,4 s | nur GB |
| N2, sechs Fälle | ja | unter 0,1 s | nur GB |
| N3, sechs Fälle | ja | unter 0,05 s | nur GB |

**hergeleitet (Prosa)** — GB = {1} über GF(2) heißt: 1 liegt im Ideal, also hat das System in keinem Körper der Charakteristik 2 eine Lösung (Nullstellensatz über dem algebraischen Abschluss). Die Kofaktoren für N0 baut das Skript aus einer Identität der Form Σa_if_i = Π_j(f_j + 1) über Ungleichungen f_j (Teleskopsumme) und rechnet Σh_if_i − 1 mod 2 als null nach. Für N0 mit c₃ ≠ 0 lautet die Identität y₁₃ w_p u (g₁f₁ + f₃) = (f₈ + 1)(f₅ + 1)(f₁₀ + 1), denn g₁f₁ + f₃ = (g₁ + g₃)c₃p.

### 3.2 Erschöpfende Suche über GF(4) und GF(8)

**übernommen (Quelle: eigene Rechnung)** — Unabhängig von der Gröbner-Rechnung, mit Tabellenarithmetik und stapelweiser Gauß-Elimination (numpy).

| Körper | 2a lokal: alle (γ₁, γ₂, γ₃) verschieden, p, q ≠ 0, alle k_X | 2b global: alle 4-Tupel zulässiger Geraden v_X |
|---|---|---|
| GF(2) | – (keine drei verschiedenen γ) | 5⁴ = 625 Fälle, max dim N = 2 (3 Fälle, alle perfekte Paarungen) |
| GF(4) | 3456 Fälle; max dim N_X = 1; k_X = 0 ⇒ N_X = 0; Typen wie in R1 in allen Fällen | 13⁴ = 28561 Fälle, max dim N = 2 (3 Fälle, alle perfekte Paarungen) |
| GF(8) | 1053696 Fälle; max dim N_X = 1; k_X = 0 ⇒ N_X = 0; Typen wie in R1 in allen Fällen | 53⁴ = 7890481 Fälle, max dim N = 2 (3 Fälle, alle perfekte Paarungen) |

**hergeleitet (Prosa)** — In 2a rechnet das Skript den Lösungsraum direkt aus den vier Koeffizientengleichungen in (c₁, c₂, c₃, b₁, b₀) und projiziert auf c. Die Typprüfung läuft über Zusatzzeilen: Bei k_X ohne Proportionalität macht jede Bedingung c_j = 0 den Raum null; bei k_X ∥ u_j ändert die Bedingung „alle anderen Kanten null“ den Raum nicht. In 2b sind die zulässigen v_X: null, alle Geraden mit vollem Träger (erster Eintrag 1), die drei Einheitsgeraden. Die Umskalierung aus R1 bildet diese Menge auf sich ab, deshalb deckt 2b die echten N_X ab.

### 3.3 Gegenproben

**übernommen (Quelle: eigene Rechnung)** — Ohne die jeweils entscheidende Voraussetzung werden die Systeme lösbar:

- N1 ohne γ₁ ≠ γ₂ (Minor 13): GB ≠ {1} (119 Elemente). Die Suche findet dim N_X = 2 in 1512 Fällen über GF(4) und 82320 über GF(8), wenn die γ nicht verschieden sein müssen.
- N1 ohne p ≠ 0 (u₃ ∥ u₂ erlaubt, Minor 23): GB ≠ {1} (65 Elemente). Suche: dim N_X = 2 in 576 bzw. 37632 Fällen.
- N0 ohne verschiedene γ: GB ≠ {1} (12 Elemente).
- Global: dim N = 2 wird erreicht (perfekte Paarung aus Einheitsgeraden). Die Schranke in R2 ist also scharf; mit nur einem zweidimensionalen Relationsraum, etwa C_Δ allein, käme kein Widerspruch zustande. Gebraucht wird der volle Raum R, einschließlich der Relationen mit c_E ≠ 0.

**hergeleitet (Prosa)** — Eine erste Fassung der Gegenprobe benutzte den Minor 12 und blieb leer. Das ist kein Fehler des Systems: Bei γ₁ = γ₂ ≠ γ₃ entsteht dim N_X = 2 nur für k_X ∥ u₃, und dann ist N_X = F(a₁, a₂, 0) ⊕ F(0, 0, 1) mit festem Verhältnis a₁ : a₂; darin verschwindet der Minor 12. Das Skript führt beide Fassungen auf, die erste mit erwartetem Ergebnis {1}.

### 3.4 Ergebnis je Körper

| Körper | Ergebnis |
|---|---|
| jeder Körper der Charakteristik 2 (Gröbner über GF(2) für R1, Prosa für R2, R3) | leer |
| GF(4) (Suche lokal und global) | leer |
| GF(8) (Suche lokal und global) | leer |

**hergeleitet (Prosa)** — Meldung nach Schritt 3: **leer**. Die Rechnung entscheidet die lokalen Teilsysteme und kontrolliert das Graphenlemma. Die Leere des vollen Systems folgt aus der Reduktion §2, also aus Prosa. Das volle System aus §1.2 habe ich nicht als Ganzes gerechnet.

## 4. Reichweite

### 4.1 Innerhalb der K₄-Form

**hergeleitet (Prosa)** — Das Argument sieht weder d_H noch die Restverteilung auf E. Es schließt deshalb die ganze K₄-Außenform von (6,3,1) aus: alle Kostenfälle (H tragen nur Einerblöcke, also nie einen Knoten), alle drei Typen aus SE2 einschließlich der Einheitsfälle, beide Fälle von SE7. Der kleinste Kostenteilfall aus dem Auftrag ist ein Spezialfall.

### 4.2 Die anderen Außenformen aus SE1

**übernommen (Quelle: eigene Rechnung)** — Dasselbe Argument verlangt für jede Außenform dim N ≤ 2, wobei N jetzt aus RE5 an allen äußeren Zweierblöcken entsteht. Blätter (Einerblöcke) setze ich ohne Bedingung an: Das deckt Blätter in K ab und Blätter auf einer Defektgeraden, an denen der Blockterm von H den Koeffizienten c_L mit c_H koppelt. Teil 4 rechnet mit zufälligen Daten über GF(2¹⁶), zwei Versuchen je Fall, Minimum (generischer Wert), über alle Muster „Knoten außerhalb K / in K allgemein / in K mit k_X ∥ einer Kante“:

| Außenform | generisch max dim N, τ am Knoten verschieden | Fälle mit dim N ≥ 3 | mit beliebig zusammenfallenden τ am Knoten |
|---|---:|---|---|
| K₂, Blätter 3+2 | 2 | keiner | bis 4 (728 von 2250 Fällen) |
| K₃, Blätter 1+1+1 | 3 | alle drei Dreiecksknoten in K, k_X ∥ Blattrichtung | 3 (460 von 15625) |
| K₃, Blätter 2+1+0 | 2 | keiner | 3 (681 von 18000) |
| K₄, isolierter Einerblock (Kontrolle) | 2 | keiner | – (ZA6) |
| K₄ − e, Blatt am Grad-3-Knoten | 2 | keiner | 3 (180 von 144000) |
| K₄ − e, Blatt am Grad-2-Knoten | 2 | keiner | 2 (0 von 125000) |

**hergeleitet (Prosa)** — Lesart:

- K₃ mit Blättern 1+1+1 fällt auch generisch nicht: Zeigt k_X an allen drei Dreiecksknoten in die Blattrichtung, so ist N der Spann der drei Blatt-Einheitsvektoren.
- Bei den übrigen vier Formen reicht die Rechnung nur generisch und nur bei verschiedenen τ an jedem Knoten. Außerhalb der K₄-Form ist diese Verschiedenheit kein Eingang. Bei K₃ kann sie sogar fehlen: Haben die Wurzelmengen den Dreieckstyp r_A = {u, v}, r_B = {u, w}, r_C = {v, w}, so ist τ_{AB,A} die zweite Wurzel von r_B und τ_{AC,A} die zweite Wurzel von r_C, beide gleich w. Für einen Ausschluss fehlen ein exaktes Graphenlemma wie R2 (Sonderwerte können die Dimension über den generischen Wert heben) und eine Kontrolle der τ-Gleichheiten.
- K₄ − e mit Blatt am Grad-2-Knoten ist der aussichtsreichste Kandidat: generisch dim N ≤ 2 auch bei beliebigen τ-Gleichheiten. Eine exakte Herleitung fehlt.
- (6,4,0) und die anderen Tripel: nicht berührt. SE1 setzt die Ausnahmegerade E voraus. Die Zählung R3 braucht außerdem höchstens vier äußere Geraden für die Injektivität aus RS6, also r ≥ 6.

## 5. Offene Punkte für eine Gegenlesung

**offen** —

1. (E3) für jedes c ∈ R, also auch für die Relationen mit c_E ≠ 0: Ist RE1 dort mit genau diesen Faktoren gültig, und trägt E an den Knoten wirklich nichts bei (z_E ∈ X_E, Knoten nicht auf E)?
2. (E4): Meidet jede Defektgerade bei ρ = 3 alle Zweierblöcke, sodass ihr Beitrag an einem Knoten ein Vielfaches von k_X ist?
3. (E1): Trägt ZA6 unverändert von (7,2,1) auf die K₄-Form von (6,3,1) über, insbesondere τ_{XY,X} = γ_Y mit paarweise verschiedenen γ (SE1 sagt das, hergeleitet ist es in ZA §1.3 für r = 7)?
4. (R3): Die Injektivität R → F^Λ stützt sich allein auf RS6 für vier Geraden (H₁, H₂, H₃, E). ORS §3 hat RS6 in dieser Form nachgerechnet; RS3 und LR10 bleiben ungeprüfte Eingänge.
5. Reichweite: Das Ergebnis reicht weiter als der Auftrag (ganze K₄-Form statt des kleinsten Teilfalls) und macht SE2 bis SE9 für diese Form entbehrlich. Gerade deshalb sollte jemand prüfen, ob die K₄-Form in SE1 selbst von einem Teilfall abhängt. Für die anderen fünf Außenformen sagt §4.2 nur Generisches.
6. Kein Statuswechsel. Die Prosa ist knapp und von mir allein, eine unabhängige Gegenlesung steht aus.

## Anhang: Aufruf, Laufzeit, Rohausgabe

**übernommen (Quelle: eigene Rechnung)** — Python 3.13.18, SymPy 1.14.0 (`pip install sympy`), numpy 2.5.3. Zufallszahlen nur in Teil 4 und 4b, mit festem Startwert 20261209. Aufruf aus dem Ordner `erkundung/char2-allgemein/claude/`:

```
python3 claudecode-a9-se9-system.py
```

Laufzeit 2 min 41 s (real), davon Teil 1 bis 3 65 s, Teil 4 unter 1 s, Teil 4b 96 s. SHA-256 des Skripts: `be9c4044de370ff762d37447275cd5dc5fb6fa662d48d2844ff953f90e76baa9`.

Rohausgabe:

```
Part 0: control (characteristic 2 versus 0)
  GB(x^2+1, x+1) mod 2 = [x + 1]   over Q = [1]
Part 1: Groebner bases over GF(2), local node systems
  N0 (k_X = 0, c1 != 0): vars=14 eqs=10 maxdeg=3  GB=[1]: True  (0.00s)  OK
     certificate N0 c1: True
  N0 (k_X = 0, c2 != 0): vars=14 eqs=10 maxdeg=3  GB=[1]: True  (0.00s)  OK
     certificate N0 c2: True
  N0 (k_X = 0, c3 != 0): vars=14 eqs=10 maxdeg=3  GB=[1]: True  (0.01s)  OK
     certificate N0 c3: True
  N1 (dim N_X <= 1, minor 12): vars=23 eqs=14 maxdeg=3  GB=[1]: True  (4.00s)  OK
  N1 (dim N_X <= 1, minor 13): vars=23 eqs=14 maxdeg=3  GB=[1]: True  (5.86s)  OK
  N1 (dim N_X <= 1, minor 23): vars=23 eqs=14 maxdeg=3  GB=[1]: True  (6.43s)  OK
  N2 (k generic, c1 = 0, c2 != 0): vars=21 eqs=14 maxdeg=3  GB=[1]: True  (0.03s)  OK
  N2 (k generic, c1 = 0, c3 != 0): vars=21 eqs=14 maxdeg=3  GB=[1]: True  (0.09s)  OK
  N2 (k generic, c2 = 0, c1 != 0): vars=21 eqs=14 maxdeg=3  GB=[1]: True  (0.07s)  OK
  N2 (k generic, c2 = 0, c3 != 0): vars=21 eqs=14 maxdeg=3  GB=[1]: True  (0.07s)  OK
  N2 (k generic, c3 = 0, c1 != 0): vars=21 eqs=14 maxdeg=3  GB=[1]: True  (0.02s)  OK
  N2 (k generic, c3 = 0, c2 != 0): vars=21 eqs=14 maxdeg=3  GB=[1]: True  (0.03s)  OK
  N3 (k parallel z1, c2 != 0): vars=18 eqs=11 maxdeg=3  GB=[1]: True  (0.01s)  OK
  N3 (k parallel z1, c3 != 0): vars=18 eqs=11 maxdeg=3  GB=[1]: True  (0.01s)  OK
  N3 (k parallel z2, c1 != 0): vars=18 eqs=11 maxdeg=3  GB=[1]: True  (0.01s)  OK
  N3 (k parallel z2, c3 != 0): vars=18 eqs=11 maxdeg=3  GB=[1]: True  (0.01s)  OK
  N3 (k parallel z3, c1 != 0): vars=18 eqs=11 maxdeg=3  GB=[1]: True  (0.03s)  OK
  N3 (k parallel z3, c2 != 0): vars=18 eqs=11 maxdeg=3  GB=[1]: True  (0.03s)  OK
  Part 1 time 16.8s
Part 2: exhaustive search over GF(4) and GF(8)
  GF(4) 2a local: cases 3456; max dim N_X = 1 (expected 1); dim 1 occurs 3240 times
      k_X = 0: max dim 0 (expected 0)
      k_X generic: a solution with one zero entry is zero: True; dim 1 there in 1296 of 1296 cases
      k_X parallel z_j: N_X = unit line on edge j: True
      counter-check gamma not distinct: max dim N_X = 2 (1512 cases with dim >= 2)
      counter-check p q = 0 (dependent directions): max dim N_X = 2 (576 cases)
      GF(4) 2a time 0.0s
  GF(8) 2a local: cases 1053696; max dim N_X = 1 (expected 1); dim 1 occurs 1037232 times
      k_X = 0: max dim 0 (expected 0)
      k_X generic: a solution with one zero entry is zero: True; dim 1 there in 691488 of 691488 cases
      k_X parallel z_j: N_X = unit line on edge j: True
      counter-check gamma not distinct: max dim N_X = 2 (82320 cases with dim >= 2)
      counter-check p q = 0 (dependent directions): max dim N_X = 2 (37632 cases)
      GF(8) 2a time 10.2s
  GF(2) 2b global: 5^4 = 625 configurations; max dim N = 2 (expected 2); counts by dim {0: 473, 1: 149, 2: 3, 3: 0}; every dim-2 case is a perfect matching of unit lines: True  (0.0s)
  GF(4) 2b global: 13^4 = 28561 configurations; max dim N = 2 (expected 2); counts by dim {0: 27271, 1: 1287, 2: 3, 3: 0}; every dim-2 case is a perfect matching of unit lines: True  (0.1s)
  GF(8) 2b global: 53^4 = 7890481 configurations; max dim N = 2 (expected 2); counts by dim {0: 7856627, 1: 33851, 2: 3, 3: 0}; every dim-2 case is a perfect matching of unit lines: True  (20.9s)
Part 3: counter-checks (Groebner); the exhaustive ones are printed in Part 2
  N1 minor 12 without g1 != g2 (stays empty, see report): vars=22 eqs=13 maxdeg=3  GB=[1]: True  (2.40s)  OK
  N1 minor 13 without g1 != g2: vars=22 eqs=13 maxdeg=3  GB=[1]: False  (8.15s)  OK
     GB size 119  first elements: [b0**2*q**2 + b0*c2**2*e1*g2*m*p + b0*c2**2*e1*g3*m*p + b1**2*g3**2*q**2 + b1*c2**2*e0*g2*m*p + b1*c2**2*e0*g3*m*p, b0*e1*q**2*y23 + b1**2*d2**2*m*p + b1*e0*q**2*y23 + c2**2*e1**2*m*p, b0*c2*e1*q*y23 + b1**2*c1*d2**2*m + b1*c2*e0*q*y23 + c1*c2**2*e1**2*m]
  N1 minor 23 without p != 0 (z3 parallel z2 allowed): vars=22 eqs=13 maxdeg=3  GB=[1]: False  (6.06s)  OK
     GB size 65  first elements: [b0**2*q + b0*c2**2*e1*g2*m + b0*c2**2*e1*g3*m + b1**2*g3**2*q + b1*c2**2*e0*g2*m + b1*c2**2*e0*g3*m, b0**2 + b0*b1*g2 + b0*b1*g3 + b0*c2*c3*e1*g2*m + b0*c2*c3*e1*g3*m + b1**2*g2*g3 + b1*c2*c3*e0*g2*m + b1*c2*c3*e0*g3*m, b0**2*wq + b0*c3**2*e1*g2*m + b0*c3**2*e1*g3*m + b1**2*g2**2*wq + b1*c3**2*e0*g2*m + b1*c3**2*e0*g3*m]
  N0 c3 without distinct gammas: vars=11 eqs=7 maxdeg=3  GB=[1]: False  (0.01s)  OK
     GB size 12  first elements: [c1*q + c2*p, c1 + c3*p, c2 + c3*q]
  Part 1-3 time 64.6s
Part 4: reach, the six outer forms of SE1, generic random data over GF(2^16)
  K2, leaves 3+2: patterns 30, generic max dim N = 2; patterns with dim >= 3: 0 []
  K3, leaves 1+1+1: patterns 125, generic max dim N = 3; patterns with dim >= 3: 1 [(2, 2, 2)]
  K3, leaves 2+1+0: patterns 120, generic max dim N = 2; patterns with dim >= 3: 0 []
  K4, isolated one-block: patterns 625, generic max dim N = 2; patterns with dim >= 3: 0 []
  K4-e, leaf at degree 3: patterns 480, generic max dim N = 2; patterns with dim >= 3: 0 []
  K4-e, leaf at degree 2: patterns 500, generic max dim N = 2; patterns with dim >= 3: 0 []
  Part 4 (distinct tau) time 65.2s
Part 4b: reach with coinciding marking parameters at the nodes (generic otherwise)
  K2, leaves 3+2: cases 2250, generic max dim N = 4; cases with dim >= 3: 728; examples [(('out', 'gen'), ([[0, 1, 2, 3]], [[0, 1, 2]])), (('out', 0), ([[0, 1, 2, 3]], [[0], [1, 2]])), (('out', 0), ([[0, 1, 2, 3]], [[0, 1, 2]]))]
  K3, leaves 1+1+1: cases 15625, generic max dim N = 3; cases with dim >= 3: 460; examples [(('gen', 'gen', 'gen'), ([[0, 1, 2]], [[0, 1, 2]], [[0, 1, 2]])), (('gen', 'gen', 0), ([[0, 1, 2]], [[0, 1, 2]], [[0], [1, 2]])), (('gen', 'gen', 0), ([[0, 1, 2]], [[0, 1, 2]], [[0, 1, 2]]))]
  K3, leaves 2+1+0: cases 18000, generic max dim N = 3; cases with dim >= 3: 681; examples [(('gen', 'gen', 'gen'), ([[0, 1, 2, 3]], [[0, 1, 2]], [[0, 1]])), (('gen', 'gen', 0), ([[0, 1, 2, 3]], [[1], [0, 2]], [[0], [1]])), (('gen', 'gen', 0), ([[0, 1, 2, 3]], [[1], [0, 2]], [[0, 1]]))]
  K4-e, leaf at degree 3: cases 144000, generic max dim N = 3; cases with dim >= 3: 180; examples [(('gen', 0, 0, 0), ([[0, 1, 2, 3]], [[0], [1], [2]], [[0], [1]], [[0], [1]])), (('gen', 0, 0, 0), ([[0, 1, 2, 3]], [[0], [1], [2]], [[0, 1]], [[0], [1]])), (('gen', 0, 0, 0), ([[0, 1, 2, 3]], [[0], [1], [2]], [[0, 1]], [[0], [1]]))]
  K4-e, leaf at degree 2: cases 125000, generic max dim N = 2; cases with dim >= 3: 0; examples []
total time 160.9s

real	2m41.215s
user	2m39.771s
sys	0m0.612s
```

**hergeleitet (Prosa)** — Lesehilfe zu Teil 4: Ein Muster nennt je Zweierblock `out` (außerhalb K), `gen` (in K, k_X zu keiner Markierungsrichtung proportional) oder einen Kantenindex j (k_X ∥ Richtung der j-ten Kante in der Kantenliste des Knotens im Skript). In 4b steht dazu je Knoten die Partition der Kanten in Klassen gleicher τ.
