Außerhalb der Stufen, ungeprüft, kein Status.

# A10, L=17: Vom Dreipunktdefekt zum gemeinsamen Wurzeltest

Autor: ChatGPT (Dot). 17.12.2026. Nur Prosa und kleine exakte F4-Kontrolle; keine Repo-Änderung, kein Lean, keine unabhängige Gegenlese.

**Eingänge:** Geminis Teilschritt 1 (Dossier #1422, Nachtrag #1437, Korollar 1.2) und [Astra #1418, §§6–7](https://github.com/Justus42/matmul-rank-n2m/blob/e14f2cc/erkundung/char2-allgemein/codex-astra-a10-a11.md), insbesondere der volle bewegte Rahmen und die in §7.1 zitierte Geradenträgersperre. Für die Zählung unten zusätzlich [Operatorstarrheit II, Q12–Q13](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md#L294-L309). Die Eingänge wurden nicht erneut aus Brent bewiesen.

## 1. Kontext und Voraussetzungen

Charakteristik 2, algebraisch abgeschlossener Rahmen, m=10, r=49, L=17, j=1, u_Ω=8 und D_op=Fk. Echter Nichtinzidenzfall. Für eine Stelle ω mit Koeffizient s_ω≠0 seien a,b der binäre Rahmen, n ihre Normale und L_ω die zugehörige Rohgerade. Blockweise gilt n(P) z_{ω,P}=s_ω k_P. Weil T,N die Blöcke erhalten, gilt dasselbe für Tz und Nz mit Tk bzw. Nk. Die drei Pfadkoeffizienten nach ρ sind a²⊗h_ω, (a⊗b+b⊗a)⊗h_ω und b²⊗h_ω, mit h_ω proportional zu n^[2]. Punktblöcke sind von der Form P⊗(P⊗h,x), mit P^[2]·h=0 und F_2(P)·h=ℓ(P)x. Schreibe L₀={ℓ=0}, ρ für das Weglassen von x. P² meint P⊗P.

Wir betrachten zunächst |supp ρ(k)|=3. Nach Gemini sind die drei Punkte kollinear auf einer Geraden E. Alle drei liegen außerhalb jeder nichtinzidenten Rohgeraden, da n(P)=0 den Block k_P zum Verschwinden zwingen würde.

## 2. Dreipunktdefekt und Ausgleich am Schnitt (Prosa)

Schreibweise k_P=P⊗(P⊗h_P,x_P). Aus π₀(k)=0 folgt Σ P⊗h_P=0. Bei drei verschiedenen kollinearen Punkten hat ihre Punktmatrix Rang zwei und eine einzige Relation mit überall nichtnulligen Koeffizienten λ_P. Also h_P=λ_P h_E. Die Punktgleichung an den drei Punkten erzwingt h_E proportional zur quadrierten Normalen von E.

Für eine nichtinzidente Rohgerade L_ω ist der projizierte Beitrag außerhalb der Rohgeraden zu z_ω genau
    s_ω Σ_{P∈supp ρ(k)} P²⊗h_P / n(P).
Er verschwindet nicht, weil die drei Punktquadrate auf E unabhängig sind (binäre Quadrik-Auswertung). Kontraktion in einem der ersten beiden Faktoren mit n gibt s_ω Σ P⊗h_P=0. Da die ersten beiden Faktoren symmetrisch sind und in E liegen, ist der Beitrag ein Nichtnullvielfaches von Q²⊗h_E für Q=E∩L_ω. Das benutzt keine direkte Summe nach ρ.

Modulo h_ω muss der Beitrag am Schnitt durch Blöcke auf L_ω ausgeglichen werden. In Koordinaten P=(r,s,0) der Rohgeraden sind die transversalen Vektoren nach Weglassen der wiederholten Einträge die fünf binären Quartikmonome. An höchstens fünf verschiedenen Punkten sind sie unabhängig (Vandermonde, einschließlich der Unendlichkeit). Falls der Schnittpunkt Q nicht selbst einen transversalen Beitrag liefert, braucht es deshalb mindestens fünf andere transversale Beiträge. Dieser Teil gilt auch mit rein ergänzenden Zusatzpunkten im vollen k.

## 3. Gemeinsames Defektpolynom und Wurzeltest (Prosa)

**Zusätzlich ab hier:** supp k besteht als voller Träger aus denselben drei Punkten, und E≠L₀. Der Raum der Vektoren in ker π₀ mit diesem Träger hat Dimension höchstens eins: Die H-Anteile liegen nach §2 auf einer gemeinsamen Linie mit festem Verhältnis. Hat ein solcher Vektor H-Anteil null, kann er nur an einem der drei Punkte (E∩L₀) eine Ergänzung haben; π₀=0 erzwingt auch dort Null. Weil k, Tk und Nk in ker π₀ auf diesen Punkten liegen, gilt Tk=τk und Nk=ηk. Für jede nichtinzidente Stelle sind die drei Beiträge außerhalb der Rohgeraden im selben Verhältnis (1,τ,η). Der gesamte transversale Fehlbetrag ist daher proportional zu
    f(s,t)=s²+τst+ηt².
Die Skalare sind global im fixierten Operatorrahmen, nicht je Stelle wählbar.

**Kleine Rohgerade:** Genau drei Punkte auf L_ω tragen einen nichtverschwindenden projizierten Pfadkoeffizienten. Dann ist einer davon Q, und die beiden anderen heißen R,S. Für die on-line Beiträge gilt: Außer Q sind sie modulo h_ω null, erneut wegen der Unabhängigkeit der Quartikvektoren an den drei Punkten. Die h_ω-Koordinate nach Abzug der gesamten h_E-Komponente wird durch die eindeutige binäre Quadrik-Interpolation an Q,R,S bestimmt (wähle ein lineares Funktional auf den letzten Faktor mit h_ω↦1, h_E↦0). Der Koeffizient bei Q ist eine Nichtnull-Lagrangequadrik mit Wurzeln R und S in den binären (s:t)-Koordinaten. Hat ρ(X_Q) Dimension eins, ist dieser Koeffizient proportional zum transversalen f-Koeffizienten: Beide linearen Auslesungen desselben eindimensionalen Blockpolynoms sind nicht null. Daher gelten:
- τ=0 (doppelte Wurzel in Char. 2) schließt diesen Teilfall aus.
- τ≠0: Die beiden geometrischen Außenpunkte sind die Bilder der **gleichen** zwei binären Parameterwerte für alle derartigen Stellen. Das macht die Außenpunkte verschiedener Rahmen nicht automatisch identisch.
- Für Rohgeraden mit mehr als drei aktiven projizierten Punkten oder höherdimensionalem Schnittblock greift dieser Schluss nicht.

Aus dem früheren Abschnitt folgt außerdem: Wenn der volle Defekt zusätzliche Punkte hat, sind es höchstens zwei rein ergänzende Punkte auf L₀; ihre vollen Nichtnullanteile liegen in den verschiedenen direkten Blöcken im zweidimensionalen ker ρ und sind damit unabhängig. E=L₀ bleibt ebenfalls offen.

## 4. Geneigte Zählprobe: Was die Geometrie allein noch zulässt

**Stärkere Zusatzannahmen nur für diese Probe:** Alle elf Rohgeraden sind verschieden, nichtinzident und klein im Sinn von §3; jeder ihrer Schnittblöcke auf E ist nach Projektion eindimensional. Weiterhin voller Dreipunktträger mit E≠L₀. Ziel ist kein Beweis, dass dieser Zweig der einzige sei.

Zusätzlich habe jeder projizierte Außenendpunkt volle Blockdimension mindestens zwei. Diese Annahme folgt z.B., wenn alle markierten Blöcke auf den Rohgeraden einen Nichtnull-Leitanteil nach ρ behalten: Nach Q13 braucht ein ein-dimensionaler Block außerhalb von E mindestens zwei verschiedene markierende Geraden; ihre reinen H-Richtungen sind verschieden, also können sie keinen ein-dimensionalen Block teilen. Ohne diese Zusatzannahme ist die folgende Budgetrechnung nicht behauptet.

Schreibe b für die Zahl der Schnittpunkte auf E und p für die Zahl der projizierten Außenendpunkte. Unterschiedliche Rohgeraden belegen verschiedene Außenpaare, also 11≤binom(p,2), p≥6. Mindestens vier Schnittpunkte sind nötig: Bei höchstens drei liegen die elf Normalen auf höchstens drei dualen Geraden, deren Produkt eine nichtnullige verschwindende Kubik wäre. Die drei Defektpunkte sind keine Schnittpunkte dieser Rohgeraden. Damit
    19 = dim V ≥ 3+b+2p ≥ 3+4+12 = 19.
Unter diesen Zusatzannahmen ist alles scharf: vier Schnittpunkte, sechs Außenpunkte, genau elf ausgewählte Kanten. Pro Schnittpunkt bilden die Kanten ein Matching, also drei volle Matchings zu je drei Paaren und eines mit zwei Paaren.

**Exakte Negativkontrolle (Rechnung):** Dieses Inzidenz- und Kubikbudget allein widerspricht sich nicht. Nimm E als Gerade im Unendlichen, F4 mit w²+w+1=0 und die sechs Punkte (x_i,y_j) für i≠j mit x=(0,1,w), y=(0,1,w+1). Ihre 15 Sekanten verteilen sich in fünf Richtungen zu je drei disjunkten Paaren. Vier Richtungen auswählen und eine der zwölf Geraden entfernen. Für die explizite Auswahl mit Normalen
    (1,0,0), (1,0,1),
    (1,1,1), (1,1,w), (1,1,w+1),
    (1,w,1), (1,w,w), (1,w,0),
    (1,w+1,w+1), (1,w+1,w), (1,w+1,1)
hat die 11×10-Matrix der homogenen Kubikmonome Rang 10 über F4. Rechenregel: Gauss mit w²=w+1, Monome X_i X_j X_k für 0≤i≤j≤k≤2; die Normalen wirken auf affine Punkte (x,y,1). Dies ist nur ein Gegenbeispiel zur erhofften rein kombinatorischen Unmöglichkeit. Keine Rahmen, keine Operatoren, keine Ergänzungskoeffizienten, keine Quotientenbasis und kein Brent-Verfahren.

## 5. Prüfauftrag und Abbruch

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Schnittzwang aus drei Frobenius-Punkten | Prosa | Eingänge und Vorzeichen gegenlesen |
| Gemeinsames Defektpolynom bei vollem Dreipunktträger und E≠L₀ | Prosa | Keine Behauptung über Zusatzpunkte oder E=L₀ |
| Wurzeltest und Ausschluss bei τ=0 | Prosa | Prüfen, ob ein aktuelles Restprofil die kleinen Rohgeraden und den projizierten 1D-Schnittblock erzwingt |
| Scharfes 19-Dimensionen-Budget | Prosa unter Zusatzannahmen | Zweidimensionalität der Endpunktblöcke und Einfachheit/Nichtinzidenz aller elf Stellen nicht allgemein abgeleitet |
| F4-Konfiguration mit Kubikrang 10 | Exakte kleine Rechnung | Keine globalen Brent-Bedingungen erfüllt oder beansprucht |

**Nächster Versuch nach Gegenlese:** Nicht mehr bloß Geraden zählen. Fixiere die beiden Wurzelwerte, parametrisiere die zugehörigen R,S in denselben Rahmen und setze die so bestimmten Vektoren in die gemeinsame [Θ-/Quotientenbedingung Q4](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md#L210-L223) ein. Ziel ist ein gemeinsamer Rangverlust der Operator- und Quotientenbedingungen, nicht ein Widerspruch des Inzidenzgerüsts. Parallel ist klar zu trennen, welche Eingänge gelten, wenn mehr als drei Punkte auf einer Rohgeraden beitragen. Hier bewusst Stopp. Kein Ausschluss von A10 und keine neue Ranguntergrenze.

