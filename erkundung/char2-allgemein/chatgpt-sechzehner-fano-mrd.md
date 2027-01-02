Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: der allgemeine Fano-Gruppenpreis mit einem MRD-Zertifikat

Lesestand [main 8f764110248da1bc1ddf65024f876147b0f54dbe](https://github.com/Justus42/matmul-rank-n2m/commit/8f764110248da1bc1ddf65024f876147b0f54dbe), 2. Januar 2027. Fortsetzung der Dot-Berichte `N2M_SECHZEHN_FANO_K4_DOT.md` und `N2M_SECHZEHN_NORMALSYNDROM_DOT.md`. Nur lesender Zugriff; keine Änderung am Repo. Eigene Herleitung und exakter endlicher Prüfer, **noch keine unabhängige Gegenlese, kein Lean-Lauf**. Status der neuen Sätze: behauptet; die angegebenen Rangtests sind geprüft. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet.

## Ergebnis

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **GP: S + ΔΩ ≥ 10b, also ρ + ΔΩ ≥ 9b.** | H/N | jeder binäre Ω-Rahmendatensatz mit unabhängigen Klassen, beliebige Breite und Relationsdimension, alle 42 Rahmen, alle sieben Normalen |
| **Der Sechzehnersatz gilt für sämtliche straffen punktdirekten binären Verfahren: m ≥ 16k + 17l.** | H/Ü | keine K4-, Zentralfarben-, Kommutativitäts- oder Normalenträgerannahme mehr |
| GD: ρ ≥ 9b − 9σ₁ − ΔΩ | H | auch bei abhängigen Klassen, durch unabhängige Teilmenge |
| **Allgemeine korrigierte Steigungsbilanz: m ≥ 16k + 17l + 8(σ₂+σ₃) − 10(σ₁+ΔΩ)** | H/Ü/N | jedes binäre Verfahren mit unabhängigen Produktfaktoren im Sinn der Fable-Wörterbuch-Zählung; Gleichheit bei 79 und 109 |
| Allgemeiner Sechzehnersatz ohne Defektkorrektur | offen | insbesondere Punktdefekt bzw. Klassendefekt; der volle Satz ist noch nicht erreicht |

**Das ist eine wesentliche Reduktion der offenen Aufgabe:** Fables Gruppenpreisvermutung V-ρ aus `fable-sechzehner-satz.md` §4 und §7 trägt im gesamten straffen punktdirekten Fall. Das endliche Zertifikat hat keine Breitenvariable und keine Aufzählung von Relationsräumen. Es ersetzt auch die beiden K4-Herleitungen. Der letzte Schritt benötigt lediglich ein 12-dimensionales Koeffizientenmodell und dessen drei zusätzliche Normalenlösungen.

## 1. Eingänge und zwei allgemeine Lemmata

[Ü] Notation: V=F₂³, X=F₂^m, E=V⊗X. Eine Ω-Stelle t hat einen geordneten Rahmen (P₀,P₁,P₂=P₀+P₁), drei rechte Werte x₀,x₁,x₂=x₀+x₁ und Normale n_t. V₀ ist der gesamte Pfadraum (einschließlich Pfaden auf Y). Die Ω-Klasse ist [P₀⊗x₁] im Quotienten E/V₀. Jeder andere Kreuzterm liefert dieselbe Klasse. Λ ist der **volle** Raum der Koeffizienten λ=(λ_t) mit punkt- und farbweisen verschwindenden rechten Summen. Bezeichne b=dim Λ, f_t∈Λ* die Koordinatenfunktion, U_B=⟨f_t:t∈B⟩ für jede der 21 Boxen B=(P,c), S=Σ dim U_B, G_B=Spann der rechten Werte dieser Box. Setze

    M_B=U_B^⊥⊆Λ,
    ΔΩ=dim ker (⊕_B G_B→E, (v_B)↦Σ_B P_B⊗v_B).

U_e=Spann der f_t einer Rahmenorientierung e. U_n=Σ_{e auf n}U_e. Der Gruppenrang ist ρ=S−b (siehe Fable §4, nachgewiesen im vorigen Bericht): Das Nullsystem der formalen Gruppengleichungen identifiziert die drei Boxkoeffizienten an jeder Stelle, und diese gemeinsame Liste gehört genau zum vollen Λ. Die hier benötigte Defektgröße ΔΩ betrifft nur die Ω-Gruppen, enthält aber sowohl Punkt- als auch Farbüberschneidungen.

**Sechs Normalen (Ü/H).** Bei unabhängigen Klassen kann keine nichtnull Ω-Relation zwei Normalen auslassen; deshalb U_n+U_{n′}=Λ* für jedes n≠n′. Der Beweis steht bereits in `N2M_SECHZEHN_NORMALSYNDROM_DOT.md` §1 (auch Astra in Fables Architektur §5). Kurz: Bei zwei fehlenden Normalen muss die dritte durch ihren gemeinsamen Punkt ebenfalls fehlen, da die gewichtete Gerade sonst dort einen Nullwert hat und ihre Klassensumme verschwindet. Die vier übrigen Geraden stimmen an ihren sechs Schnittpunkten überein, erzeugen eine gemeinsame lineare rechte Abbildung V→X; ihre Klassen summieren sich wegen Alterniertheit und der Normalensumme null. Widerspruch. Insbesondere Σ_c U_{P,c}=Λ* an jedem P (die drei Normalen durch P enthalten mindestens zwei verschiedene). Keine Kommutativitätsannahme.

**ND (Ü/H).** Aus dem vorigen Bericht §2. Sei Z der Raum von Boxabbildungen g_B:U_B→V mit

    n_e·g_{B₀}(f) = n_e·g_{B₁}(f) = n_e·g_{B₂}(f)       (N)

auf U_e jeder Rahmenorientierung e. Trivialraum Z₀ sind globale Abbildungen Λ*→V plus boxweise P-parallele Abbildungen. dim Z₀=S+3b; die Schnittdimension der beiden Anteile ist null, da eine globale Abbildung, die an jeder Stelle parallel zu drei verschiedenen Punkten ist, dort null ist. Es gibt eine Injektion Z/Z₀ in den Defektraum der Dimension ΔΩ.

Die zwei entscheidenden Schritte von ND werden gebraucht. Für jeden t schreibe

    g₀(f_t)+g₂(f_t)=αP₀+γP₂,
    g₁(f_t)+g₂(f_t)=βP₁+γ′P₂.

Die Ausdrücke sind durch (N) eindeutig. Die Summe Σ g_B(f_t)⊗x_{c,t} verschwindet, weil jedes g_B von einer linearen Abbildung auf Λ* eingeschränkt werden kann und die Boxrelationen gelten. Bis auf Pfadterme ist ihr Beitrag pro Stelle (γ+γ′) mal die Ω-Klasse. Unabhängigkeit erzwingt γ=γ′ einzeln. Dies nennen wir **Klassenfilter CF0**. Danach existieren eindeutig v_t und a_{c,t} mit g_c(f_t)=v_t+P_c a_{c,t}. Definiere d_B=Σ_{t∈B}a_{c,t}x_{c,t}. Die d_B geben eine Tensorrelation, also einen Vektor im Defektraum. Falls alle d_B null sind, sind die drei Koordinatenlisten von v_t echte Λ-Relationen, denn die Gruppensummen von g_B(f_t) und a_{c,t} verschwinden. Daher g∈Z₀. Umgekehrt ist für g∈Z₀ der Defekt null. Wichtig: CF0 benutzt **nur** Klassenunabhängigkeit, noch nicht Defektfreiheit. ND benutzt volles Λ, keine Breitenannahmen.

## 2. Das Acht-Syndrom auf allen 42 Rahmen [H/N]

Alle 42 geordneten Rahmen e=(n,fr) werden lexikographisch angeordnet (n=1,…,7; Punkte fr=(P₀,P₁,P₂) als Bitmasken). Boxen (P,c) nach P=1,…,7, c=0,1,2. Der skalare Normalenoperator L hat 84 Zeilen (zwei Gleichungen pro Rahmen, jeweils c=1,2 gegen die Farbe 0), 63 Spalten (drei V-Koordinaten pro Box). In einer Zeile e,c steht n an den Boxen B₀,B_c, sonst null. Rang 39; der Kokern hat Dimension 45. Modulo der je Box punktparallelen Richtung genügen 42 Spalten, weiterhin Rang 39.

Definiere einen Residualvektor r_B in den 84 Zeilen für jede Box. An jedem der sechs inzidenten Rahmen sind die beiden Einträge des Blocks zunächst (in Bitmaske) o_c=(1,2,1) für c=0,1,2. Addiere optional die eigene Linienmaske h_c=(3,1,2), entsprechend der sechs Bits von (0x16,0x15,0x15), in der Reihenfolge der inzidenten Rahmen. Auf den übrigen Rahmen ist r_B null. (0x16=22, 0x15=21.)

[N] Mit σ(r) als Projektion auf den Kokern von L haben die 21 Spalten σ(r_B) Rang 8 und exakt denselben linearen Kern wie

    (1,P) ⊗ C_c       mit C₀=(1,0), C₁=(0,1), C₂=(1,1).          (2)

Der Prüfer erzeugt alles aus den Punktmasken und vergleicht beide Kerne, nicht bloß ihre Dimensionen. Die Reihenfolge für (1,P) im Code ist P+8 (die Konstante ist das höherwertige Bit). Rang 8, Kerndimension 13. Somit ist eine Familie a_B∈M_B genau dann im Syndromkern C, falls

    Σ_B (1,P_B) ⊗ C_c ⊗ a_B = 0.                              (3)

Dabei dim C ≥ Σ dim M_B−8b=13b−S, unabhängig davon, ob die 8 Kanäle im tatsächlichen Modell voll getroffen werden.

[H] Wegen der Fano-Matrix (1,P) mit Rang 4 hat ihr Kernel auf sieben Koordinaten genau die Gestalt P↦P·z (z∈F₂³). Dies folgt, weil die gleichzeitigen Punkt- und Konstantensummen einer linearen Punktfunktion null sind (bitweise: vier Einsen auf jeder nichtnullen Linearform, zwei Einsen für zwei unabhängige Formen), und der Kern Dimension 3 hat. Tensorisiert mit Λ folgt aus (3) die exakte Form

    a_(P,0)+a_(P,2) = P·z₀,
    a_(P,1)+a_(P,2) = P·z₁,                  z₀,z₁ ∈ Λ³.        (4)

Die sechs z-Koordinaten sind eindeutig die Farbdifferenzen an P=1,2,4. C→Λ⁶, a↦(z₀,z₁), ist injektiv: bei z=0 sind an jedem Punkt alle drei a gleich und liegen in ∩_c M_(P,c)=0 (Sechs-Normalen-Eigenschaft).

## 3. Warum ein einziger MRD-Unterraum genügt [H]

Wähle H⊂F₂⁶, dim H=3, mit Basismasken

    H=⟨17,34,28⟩,

also Graph der F₈-Multiplikation x↦θx in der Basis (1,θ,θ²), θ³=θ+1, in 2×3-Schreibweise. Jeder der sieben nichtnullen 2×3-Rahmen in H hat Rang zwei: θ ist weder 0 noch 1. Das ist der MRD-Teil (maximum rank distance); es geht nicht um ein Körperwechselargument für die eigentliche Matrixmultiplikation.

Sei C_H der Teil von C mit (z₀,z₁)∈H⊗Λ. Es gelten nur Dimensionsschätzungen:

    dim C_H ≥ dim C − 3b ≥ 10b − S.                           (5)

Für a∈C_H liegt Σ_B r_B⊗a_B im Bild von L⊗id_Λ, also existiert linear in a eine Urbildfamilie g_B:Λ*→V. Nach Projektion auf die Boxen U_B ist g in Z: auf e verschwinden genau die a_B aus seinen drei Boxen auf ganz U_e. ND gibt daher einen linearen Defektvektor d(a) im Raum der Dimension ΔΩ. Wir zeigen

    ker(d|C_H) = 0.                                           (6)

Ist d(a)=0, dann ist g modulo den Boxannihilatoren trivial. Subtrahiere die globale und die punktparallelen Abbildungen; beide haben L-Bild null. Wähle je Box einen Vertreter modulo P, so dass die verbleibenden zwei Koordinaten h_B in M_B liegen. Es gilt weiterhin

    L h = Σ_B r_B ⊗ a_B.                                     (7)

Den Kernfall (6) haben wir damit auf ein einziges skalares Koeffizientenmodell reduziert. Es werden im Folgenden **keine** Kombinationen von einzelnen Basisvektoren eines b-dimensionalen Relationsraums aufgezählt.

## 4. Endliches Zertifikat: der stille MRD-Raum ist null [H/N]

### 4.1 Ein 16-dimensionaler skalarer Code

Für jede Box wähle die beiden ersten unabhängigen Spalten des lokalen Blocks von L; das ist eine Basis des Quotienten modulo P. Bilde den Spaltenkern K der Matrix `[L_red | R]` (84×63), wo L_red 42 Spalten und R die 21 Residualspalten r_B hat. dim K=16. Seine Koordinaten sind die beiden lokalen h-Koordinaten und eine a-Koordinate pro Box. Die sechs linearen Formen z auf K sind die Farbdifferenzen bei P=1,2,4. Löse die drei festen linearen Bedingungen z∈H. Für jede Rahmenorientierung e bilde den Unterraum E_e aus K mit z∈H und allen neun Koordinaten h_B,a_B an seinen drei Boxen null. Alle 42 E_e haben Dimension 6.

**Warum das für beliebiges b gilt:** (7) ist eine Matrixgleichung mit Werten in Λ. Für jedes f∈Λ* liefert die Auswertung von h_B und a_B einen skalaren K-Vektor. Somit haben wir eine lineare Abbildung T:Λ*→K. Ihre Einschränkung auf U_e liegt in E_e, da h_B,a_B∈M_B für jede der drei Boxen. Jede zusätzliche lineare Bedingung, die wir für diese Bilder erzwingen, gilt gleichzeitig für alle f und alle Breiten.

### 4.2 Rangpruning

Aus U_n+U_{n′}=Λ* folgt

    T(Λ*) ⊆ ⋂_{n≠n′} (E_n+E_{n′}),              E_n=Σ_{e auf n} E_e.             (8)

Die berechnete rechte Seite hat Dimension 12. Schneide E_e damit und beschränke den gesamten Zielraum auf den tatsächlichen Spann der E_e. Im Prüfer wird zusätzlich NK (Runde I) angewendet: Σ n⊗U_{B,n}=P^⊥⊗U_B erlaubt das Schneiden auf diejenigen v, für die beide unabhängigen Normalentensoren n⊗v im gemeinsamen Spann liegen. In diesem ersten Schritt ändert NK die E_e nicht. Danach: Zielraum 12, 42 Rahmenflächen der Dimension 6. Alle zulässigen T bleiben erhalten.

### 4.3 Drei universelle Normalenlösungen und der Klassenfilter

Bilde im 12-dimensionalen reduzierten festen Modell W_B=Σ_{e∋B}E_e. Σ dim W_B=189. Schreibe das Normalengleichungssystem (N) auf allen E_e, wobei wir pro Box modulo P nur noch zwei Komponenten verwenden (378 Variablen). Der exakte Rang ist 339. Es gibt also 39 Lösungen, davon 36 globale (3·12). Ergänze diese durch drei beliebige linear unabhängige Lösungen g^(1),g^(2),g^(3) zum Gesamtraum.

Für eine wirkliche Abbildung T aus 4.1 sind die drei Kompositionen g_B^(i)∘T auf U_B zulässige Normalenlösungen für das ursprüngliche Verfahren. **CF0 aus §1 erzwingt für jede dieser Lösungen, an jeder Stelle, γ=γ′.** Das sind drei homogene lineare Gleichungen auf jedem E_e. Der Prüfer berechnet γ,γ′ ausschließlich durch zwei 3×2-Koordinatenauflösungen im betreffenden Fano-Rahmen, und schneidet jede E_e mit diesen drei Nullbedingungen. Jede der 42 Flächen hat danach Dimension 3.

[N] Nach diesem Schnitt ist der Schnitt (8) **null**. Das ist exakt geprüft; sogar NK ist in diesem letzten Schritt nicht nötig. Damit ist T(Λ*)=0, folglich sind alle a_B=0. Das zeigt (6). Die vier Zahlen 12,189,339,3 und der abschließende Nullschnitt gehören ausschließlich zu diesem festen Zertifikat.

Es wird nicht vorausgesetzt, dass der gesamte Normalenlösungsraum in 4.3 wirklich von einem Verfahren stammt. Es genügt, dass jede wirkliche Abbildung T in dieses Raumarrangement hineinbildet, dann sind die Pullbacks echte Normalenlösungen und CF0 gilt auf ihren tatsächlichen Klassen. Dieser Unterschied verhindert die falsche Verwendung eines universellen Maximalmodells.

**Konsequenz:** dim C_H≤ΔΩ wegen (6). Mit (5) folgt der versprochene universelle Gruppenpreis

    S+ΔΩ≥10b,                  ρ+ΔΩ≥9b.                        (GP)

Das gilt ohne irgendeine Hypothese über das Auslassen einer gemeinsamen Normale, über zentrale Farben, kommutierende Projektoren oder die Länge von minimalen Defektkreisen. Auch die Defektkorrektur hat nur Koeffizient 1: Die drei zusätzlichen Normalenlösungen in 4.3 verwenden nur CF0, also keine weiteren Defektbudgets.

## 5. Folgerung auf die Matrixmultiplikation [H/Ü]

[Ü] Fable `erkundung/a10-a12/fable-beweisarchitektur.md` §§2–5 und `erkundung/moonshots/claude/fable-sechzehner-satz.md` §4: Matrixmultiplikation ⟨3,2,m⟩, Produktfaktoren unabhängig (insbesondere minimale Verfahren). r=5m−k, o=|Ω|. Die drei nichtnegativen Fehlmassen der Pfad-Zählung sind

    σ₁=o−codim V₀,   σ₂=Σ_c dim D_c−dim V₀,
    σ₃=Σ_c (dim V_path−dim D_c−|Y_c|).
    o=m+k+(σ₁+σ₂+σ₃)/2.

V_path ist der dreifarbige Pfadspann, D_c die Farbspannen. Die Ω-Klassen spannen E/V₀. Im straffen Fall sind alle drei σ null. In diesem Fall ist Punktdirektheit äquivalent zu ΔΩ=0. Schreibe w=dim X′=m−l für die von Ω-Rechtswerten erzeugte Breite.

[H] Auch ohne unabhängige Klassen können wir eine Teilmenge I der Größe o−σ₁ mit unabhängigen Klassen wählen. Die darauf unterstützten Relationen haben Dimension b_I≥b−σ₁. Ihre Gruppengleichungen sind Gleichungen des Gesamtsystems (mit Nullen außerhalb I), also ρ≥ρ_I. Ihr Punkt-Farb-Defekt Δ_I≤ΔΩ (Einschluss der rechten Boxspannen). Anwendung von GP ergibt

    ρ ≥ 9b − 9σ₁ − ΔΩ.                                   (GD)

[H] Verfeinerte allgemeine Preisbilanz. Weil alle Ω-Klassen Vertreter in V⊗X′ haben und E/V₀ aufspannen, projiziert V₀ surjektiv auf V⊗(X/X′). Folglich liegt DΩ (der Spann aller Ω-Pfade) in V₀∩(V⊗X′) und

    dim DΩ ≤ dim V₀−3l = 3m−o+σ₁−3l.
    Σ_B dim G_B = dim DΩ+ΔΩ.

Die Abbildung F₂^Ω→⊕G_B hat Kernel Λ, und ihr Bild liegt im Summationskern nach X′, weil je Stelle die drei rechten Endpunkte null summieren. Dieser Summationskern hat Dimension Σ dim G_B−w. Daher

    b ≥ o−Σ dim G_B+w
      ≥ 2o−2m−σ₁+2l−ΔΩ
      = 2k+σ₂+σ₃+2l−ΔΩ.

Der formale Gruppenrang ρ hat 2o formale rechte Koordinaten und alle echten rechten Werte erfüllen die Gruppengleichungen; deren Spann hat Dimension w. Somit

    ρ ≤ 2o−w = m+2k+l+σ₁+σ₂+σ₃.

Zusammen mit GD folgt die allgemeine, korrigierte Steigungsbilanz

    m + 2k+l+σ₁+σ₂+σ₃ ≥ 9(2k+σ₂+σ₃+2l−ΔΩ)−9σ₁−ΔΩ
    m ≥ 16k + 17l + 8(σ₂+σ₃) − 10(σ₁+ΔΩ).                  (ST16Δ)

Im gesamten straffen punktdirekten Fall ergibt das **m ≥ 16k+17l**, also r≥79m/16. Sogar nichtstraffe Algorithmen mit σ₁=ΔΩ=0 sind erfasst. Der allgemeine Sechzehnersatz ohne Defektkorrektur ist noch nicht erreicht; nötig ist eine Stärkung im verbleibenden Klassendefekt oder Punkt-Farb-Defekt.

[N] Vollständige unabhängige Brent-Koeffizientenrechnung und Zählprüfung an den beiden positiven Kontrollen:

| Kontrolle | σ₁,σ₂,σ₃ | ΔΩ | l | m | rechte Seite ST16Δ |
|---|---|---:|---:|---:|---:|
| echter 79er | 0,0,0 | 0 | 0 | 16 | 16 |
| echter 109er aus Runde I | 0,1,1 | 1 | 0 | 22 | 22 |

Der frühere echte 109er (r=109,k=1) zeigt, dass diese korrigierte Formel sogar an einem nichtstraffen Defektexemplar scharf ist. Er ist *kein* Gegenbeispiel zum Sechzehnersatz.

## 6. Gegenproben und Reproduzierbarkeit [N]

`mrd_certificate.py` benutzt ausschließlich Python-Standardbibliothek und binäre exakte Rangrechnung. Alle Rahmenlisten und Matrizen werden neu aus den Punktmasken erzeugt. `verify.py` enthält die elementaren Rangfunktionen und die unabhängigen Brent-Tests der beiden Eingabedateien aus den vorigen Berichten. Kein Gleitkomma, kein MILP, kein externer Solver, keine zufällige Auswahl in der Hauptbescheinigung. Die Ergänzung des Normalenraums verwendet eine deterministische Basiswahl, darf aber beliebig erfolgen.

Gezielte Gegenproben:
- Im Zertifikat mit einer rank-eins-Richtung H=⟨1⟩ statt der MRD-Dreifläche schrumpft das erste Modell nur auf Dimension 4; der Klassenfilter schneidet dort nichts ab. Der vollere ND-Lift ergibt schließlich Dimension 7. Das zugehörige lokale universelle Endpunktmodell hat m=98,o=84,d₀=175,Klassenrang 84, ΔΩ=0, aber die Klassen haben eine Abdeckungslücke 35. Es ist kein vollständiger Matrixmultiplikationsalgorithmus. Diese Probe zeigt, dass der Normaldefekt-Schritt nicht aus bloßem Rang- oder Dimensionsvergleich folgt.
- Eine einzelne Rang-zwei-Richtung H=⟨17⟩ fällt nach sieben zusätzlichen Normalenlösungen. Der Hauptangriff fasst mit der MRD-Dreifläche sieben Rang-zwei-Richtungen und ihre **beliebigen Mehrkanalkopplungen** in einem einzigen linearen Zertifikat zusammen; es ist keine Extrapolation aus den sieben Einzelrichtungen.
- Der 109er hat einen wirklichen Defekt; ein Preis ρ≥9b ohne ΔΩ wäre dort falsch, und ST16Δ berücksichtigt ihn exakt.

Die ersten Versuche eines Syndroms vom Rang 11 und einer bloßen Injektion des Defektkreiskerns über drei ausgewählte Koordinaten wurden aufgegeben. Grund: Es gibt echte lokale, klassendirekte Punkt-Farb-Rahmenmodelle mit einem nichtverschwindenden stillen Raum. Das jetzige MRD-Zertifikat erzwingt nur auf einem geeigneten dreidimensionalen Richtungsraum eine Nullfläche und ist gerade deshalb breitenunabhängig.

[V] Nächster Angriff: ST16Δ legt die gesamte verbleibende arithmetische Hürde offen. Für die Schlussform 16 müsste nun entweder 10(σ₁+ΔΩ) ≤ 17l+8(σ₂+σ₃) aus der echten vollständigen Brent-Kopplung folgen, oder ein zweiter kompensierender Preis. Besonders beim straffen Punktdefekt (σ=0) darf dieser nicht einfach mit der straffen Punktdirektheit gleichgesetzt werden. Alternativ die Normalrechnung um affine Punktdefektkanäle erweitern und direkt den gewichteten Λ-Raum von Fable, nicht nur den punktweisen Raum, bepreisen. Die kleinen Fälle m≤15 ersetzen diesen Schritt für beliebiges k nicht.
