Außerhalb der Stufen, ungeprüft, kein Status.

# codex-astra-c12-rest3 · C₁₂ über F₂, Rest Nr. 3

**Nachgerechnet.** Lesestand `e359a0a4761a573c99ec46e8898a81694eb79128`, erster Commit auf der ersten Elternlinie von main mit dem [Auftrag](auftrag-codex-astra-c12-rest3.md). Die Datei entstand in `8e8a32c6a511e5d43eaa69766b5d3c009aef7192`. Die Belegart am Absatzanfang gilt bis zum nächsten Wechsel.

**Hergeleitet und nachgerechnet.** Unter den unten übernommenen Eingängen ist Rest Nr. 3 ausgeschlossen. Nach Projektion längs des konstanten Teils bleibt genau eine Normalform. In jeder Vervollständigung der dafür notwendigen sieben Stellen passen höchstens **zehn** verschiedene Ω-Produkte zum Pfadraum. Benötigt werden **17**. Der Schluss betrifft nur diesen Rest.

## 1. Welche Äquivalenz benutzt wird

**Übernommen.** Aus [Fables Vorbericht](fable-c12-neuer-ansatz.md) §§1–2, [Dot](chatgpt-c12-f2-e11-hebel.md) §§2,4,5 und [Opus](opus-moonshot-c12.md) §§1,3 mit den dortigen Eingängen aus [Helium](antigravity-c12-reste.md) übernehme ich für Nr. 3 die Unabhängigkeit der Produkte, 42 Y- und 17 Ω-Stellen, den direkten Punkt- und Farbzerfall von B der Dimension 21, den Y-Pfadraum als Produkt der drei Farbräume, die Erzeugung von X durch die rechten Y-Werte und den binären Raum 𝒟 der Dimension fünf. H ist ein generischer Hyperraum darin, dessen zwölf Koordinatenformen X* nach Körpererweiterung aufspannen. Weiter übernehme ich Lemma B einschließlich des Ausschlusses von Grad zwei für den primitiven Faktor und die Abwesenheit linearer Annullatoren von U. Diese Profileingänge werden hier nicht unabhängig nachgeprüft.

**Hergeleitet.** Schreibe V=F₂³, E=V⊗X, A=sa+tb, Q=sq+tp. Der Pfad z besteht aus den drei Werten von A⊗Q an den binären projektiven Punkten in der Reihenfolge q,p,q+p. Die zusätzliche Koordinate a⊗p macht den linearen Übergang vom Produkt in den vier Blöcken zu (z,a⊗p) invertierbar. Der Pfadkern besteht aus den 36 Zielrichtungen mit gleichen Diagonalblöcken und verschwindenden Nebendiagonalen. Bei Produktrang 59 und Pfadrang 23 enthält der Produktspann somit alle Ziele, wie in [Astra §7](codex-astra-e11-c12-f2.md). Damit sind Ausgaben ergänzbar.

Die Auswertung x ↦ (T ↦ Tx) bettet X in V⊗Λ ein, Λ=𝒟*, weil bereits H gemeinsamen Kern null hat. Die Punktbedingung auf 𝒟 gibt W_{P,c}=P⊗Λ_{P,c} in diesen Koordinaten. Also ist B die direkte Summe der PPᵀ⊗Λ_{P,c}, mit B_c als Summe der Teile von Farbe c. Die Y-Produkte liegen in (∏ B_c) × B und füllen diesen Raum wegen ihrer Anzahl und Unabhängigkeit. Umgekehrt kann man für jeden Basisvektor einer Λ_{P,c} zwei Y-Produkte nehmen. Die linke und rechte innere Linearform verschwinden an je einer der beiden anderen Farben, in beiden möglichen Reihenfolgen. Beide Pfade sind nur in c besetzt, ihre Summe liefert in der Zusatzkoordinate den zugehörigen B-Basisvektor. So ist der Y-Spann festgelegt, die Liste der Y-Produkte ist entbehrlich.

Die Signatur ist die Klasse des **ganzen** Pfades modulo ∏ B_c. Sie muss Rang zwei haben. Auf dem Kern der Signaturmatrix muss die Summe der a⊗p modulo B bijektiv nach E/B gehen. Das folgt durch Quotientieren nach dem Y-Spann und ist auch hinreichend für die beiden Ränge. Damit präzisiere ich [Fable §§3–7](fable-c12-quotient-222.md). Freie Etiketten reichen nicht. Auch die Zugehörigkeit zu Nr. 3 folgt für sich genommen nicht aus der Ausgabeergänzung. Ich benutze die generische H-Bedingung ausdrücklich. Bei inaktiven Stellen verlange ich nur Pfadmitgliedschaft, keine vorab gewählte punktweise Darstellung. Die Schranken für die Zahl der inaktiven Stellen und Satz F werden nicht gebraucht.

## 2. Die Projektion

**Übernommen.** Nach [Dot §§1–3](chatgpt-c12-lemma-b.md) hat der Rohfehler A×T(Q) die Form c(T)V₀. Die Signaturen σ sind in geeigneter Basis die Koeffizienten von V₀ an den Stellen bezüglich zweier generisch unabhängiger Vektorformen. Bei Grad e=0 sind ihre Werte Normalen a×b, bei e=1 sind es (a×d,b×d) für ein d je aktiver Stelle. Der Faktor V₀ ist primitiv. H ist der Kern von c am generischen Argument.

**Hergeleitet.** Sei M:Λ→Mat₃(F₂) durch eine Basis der drei Gleichungen von X definiert. Auf P⊗λ ist ihr gemeinsamer Wert M(λ)P. Schreibe C=ker M, D=im M, h=dim D. Der projizierte Raum X' in V⊗D ist der Kern der Kontraktion P⊗m ↦ mP und hat Dimension 3h−3, denn V⊗C liegt ganz in X. Die Koeffizientenform c mit Werten in Λ erfüllt

    det M(c(1,Z)) ≠ 0  in F₂[Z].

Sonst läge ein nichtnulliges P⊗c(1,Z) in X über dem Funktionenkörper und verschwände auf H. Damit ist h≥1. Bei h=1 wäre X'=0, also würden alle X-Werte nur C benutzen, im Widerspruch zur linearen Unabhängigkeit der fünf Abbildungen von 𝒟.

Für jeden Punkt P setze D_P={m∈D : mP=0}. Notwendig sind

    Σ_P (5−h+dim D_P) ≥ 21,     dim Σ_P P⊗D_P = 3h−3.

Wir vergrößern das projizierte B auf B' = Σ PPᵀ⊗D_P und setzen F gleich B' plus allen a⊗b⊗m für unabhängige a,b und m∈D_a∩D_b. Das erfasst alle inaktiven Zusatzkoordinaten, denn Fehler null erzwingt Q=Aη durch Koeffizientenvergleich. Hier und im Folgenden steht Aη für A⊗η.

Mit x,y,z als projizierten Koeffizienten von c in absteigender s-Potenz lauten die aktiven Lösungen vor der Prüfung q,p∈X'

    e=0     q=aη+b x,   p=b(η+y)+a z
    e=1     q=aη+d x,   p=bη+d y.

Einsetzen liefert den vorgegebenen Kreuzfehler, die Differenz zweier Lösungen hat Fehler null. Bei festem Rahmen genügt eine passende Wahl von η. Alle weiteren ändern die Pfade nur um B' je Kanal und die Zusatzkoordinate nur um F.

Die Zeilen (σ,[a⊗p] mod F) müssen Rang 2+9h−9−dim F haben, weil die Klassenabbildung auf dem Signaturkern auch nach Projektion surjektiv bleibt. Die Pfade modulo B' je Kanal müssen zugleich linear von σ abhängen. Man darf zwei vorkommende verschiedene Nichtnullsignaturen wählen, je einen möglichen Pfad festhalten und für die dritte deren Summe fordern. Auch wenn die dritte fehlt, testet das Programm so eine Obermenge.

**Nachgerechnet.** [search.cpp](codex-astra-c12-rest3/search.cpp) und [Ausgabe](codex-astra-c12-rest3/search.txt). Die Matrizen sind spaltenweise mit drei Bits je Spalte kodiert. Für h von 1 bis 5 ergeben sich 3, 17, 95, 239, 239 Bahnen. Die beiden Punktbedingungen lassen bei h≥2 zusammen 33 Vertreter zu.

| e | reguläre Koeffiziententupel | mit Signaturebene | nach Rang | auch linear verträglich |
|---|---:|---:|---:|---:|
| 0 | 13427 | 93989 | 1230 | 6 |
| 1 | 765 | 476595 | 640 | 0 |

**Hergeleitet.** Die Bahnsuche erweitert jeden Vertreter der vorigen Dimension um jede Matrix außerhalb und markiert die ganze Bahn per Zeilen- und Spaltenwechsel. Jeder Raum hat einen solchen Vorgänger bis auf Basiswechsel. Zyklus und Transvektion erzeugen je GL₃ durch elementare Additionen und deren Kommutatoren. Links wechselt die Gleichungsbasis, rechts die Punktbasis, die Normalen transformieren dual. Alle Koeffizienten und Signaturebenen werden danach neu aufgezählt. Die reduzierte Basis dient als exakter Schlüssel. Die Determinante wird nach Spalten als Polynom expandiert. Bei e=1 verwirft der Code generisch abhängige Paare und gemeinsame binäre Nullrichtungen, die einen gemeinsamen linearen Faktor gäben. Die drei Nichtnullwerte jeder Ebene werden in numerischer Reihenfolge genommen.

## 3. Die verbleibende Form

**Nachgerechnet.** Alle sechs Zeilen haben e=0, D=⟨160,1⟩, Signaturnormalen 2,4,6 und y=161. Die drei Werte x,z,x+y+z sind jeweils eine Permutation von 0,160,1.

**Hergeleitet.** GL₂ auf dem inneren Argument permutiert die drei Farben beliebig, erhält die Normalen und tauscht die Werte der Quadrik entsprechend. Wir nehmen x=0, y=161, z=160 in D. Sei d=1 als Punkt, L=⟨2,4⟩. Die Matrix 1 hat Kern L, die Matrix 160 Kern ⟨d⟩. Wähle Urbilder A₀,B₀ von 1,160 so, dass die tatsächlichen Koeffizienten (ξ,A₀+B₀,B₀) sind. Das geht durch Wahl des dritten Koeffizienten und der Summe des zweiten und dritten als Basisergänzung zu C. Dabei ist ξ∈C frei. X' ist (L⊗1) ⊕ (⟨d⟩⊗160).

Jede aktive Gerade enthält d und genau einen Punkt P∈{2,4,6}. Die Signatur lässt sich linear mit P identifizieren. Für λ∈C addiere zur folgenden Tabelle jeweils aλ+bξ bei q und bλ bei p. In der Tabelle stehen die übrigen Teile, mit A₀,B₀ als gewählten Vertretern.

| Typ | a | b | q | p |
|---|---|---|---|---|
| I | d | P | d B₀ | P A₀ + d B₀ |
| II | P | d+P | P A₀ | d B₀ |
| III | d+P | P | 0 | P A₀ + d B₀ |

Zur Vollständigkeit schreibe η modulo C als iA₀+jB₀. Dann müssen ia und (i+1)b in L sowie ja und (j+1)b+a in ⟨d⟩ liegen. Bei b=d ist die letzte Bedingung unmöglich. Bei b=P folgt i=0 und j ist durch die d-Komponente von a bestimmt. Bei b=d+P folgt i=1, a=P und j=0.

Modulo F bleiben in der Zusatzkoordinate genau die beiden gemischten Blöcke d⊗L⊗1 und L⊗d⊗160. Denn B' enthält den symmetrischen L-Block und den d-Block, und die inaktiven Stellen ergänzen den L-Block vollständig. Mit Signatur sind die drei Zeilentypen also (P,P,0), (P,0,P), (P,P,P). Die drei Muster sind unabhängig. Rang sechs verlangt **je zwei verschiedene P je Typ**. Außerdem fehlt modulo B' noch die nichtsymmetrische Richtung im L-Block. Aktive Stellen liefern dort nur symmetrische Matrizen. Also ist mindestens eine inaktive Stelle mit Rahmen in L und η∈A₀+C erforderlich.

## 4. Farben und vollständige Zählung

**Hergeleitet.** [lift.cpp](codex-astra-c12-rest3/lift.cpp) wählt diese sieben Stellen. Bei Typ III können wir durch GL(L) die Punkte 2,4 nehmen. Der verbleibende Tausch erlaubt für den bei Typ I ausgelassenen Punkt m die Werte 6,4 und bei m=6 für den bei Typ II ausgelassenen Punkt n ebenfalls 6,4. Sonst ist n beliebig. Der Wechsel auf L erhält die Kernzerlegung und lässt sich durch den entsprechenden Wechsel der Gleichungsbasis kompensieren. Alle sechs geordneten Rahmen in L sind zugelassen.

Die beiden Pfade von Typ III legen Referenzpfade für alle Signaturen durch lineare Fortsetzung fest. Jede Differenz zum Referenzpfad muss kanalweise in B_c liegen. Die sieben PPᵀ haben nur die Relation ihrer Gesamtsumme, denn die drei Basisvektoren und ihre drei Paarsummen geben bereits eine Basis von Sym. Somit sind alle Koeffizientendarstellungen einer symmetrischen Matrix durch Addition desselben Vektors an allen Punkten gegeben. Diese Verschiebung liegt hier in C, da die Projektion an den Punkten d+P null sein muss.

Konkret entfernt die Funktion path pro Kanal die projizierten, in P linearen Terme 0, P⊗d⊗B₀ und d⊗P⊗A₀. Sie verschwinden in jeder Referenzdifferenz. Für den Teil in C genügt es, Diagonale und oberes Dreieck zu lesen, da die Differenz symmetrisch ist (der Kreuzfehler ist linear in der Signatur). Ein oberer Eintrag ij wird durch die Punkte eᵢ,eⱼ,eᵢ+eⱼ dargestellt. Für jeden Kanal probiert addChannel alle gemeinsamen Verschiebungen und nimmt die erzwungenen Koeffizienten in die jeweiligen Farbräume auf. Auch für die inaktive Stelle werden alle Darstellungen zugelassen.

Die Vektoren aus C werden in der Reihenfolge ihres ersten Auftretens normiert. Nach r unabhängigen Vektoren darf der nächste jede Kombination oder der nächste Basisvektor sein, weil der Stabilisator der bisherigen Basis auf ihrem Komplement als Punktmenge transitiv ist. Dies gilt auch für ξ und die Verschiebungen. Die Bitwerte für A₀,B₀ sind 8,16. Space speichert alle Nichtnullvektoren je Teilraum. Ein neuer Vektor in der bisherigen Punktsumme, aber außerhalb seiner Farbe, verletzt die Direktheit. Ein gemeinsamer Nichtnullvektor aller sieben Punktsummen verletzt sie wegen Σ PPᵀ=0. Beide Hindernisse sowie Dimensionssumme über 21 bleiben bei Erweiterung bestehen.

Jede überlebende Belegung wird bis zur Summe 21 durch alle zulässigen zusätzlichen Basisvektoren ergänzt. Die aufsteigende Reihenfolge der Tripel (Farbe,Punkt,Vektor) genügt, weil man jede Basisergänzung sortieren kann. Mehrfachzählung ist erlaubt. Danach zählt contains jede mögliche aktive oder inaktive Stelle mit passender Pfadklasse. Die zweite Rechnung recount erzeugt q,p direkt aus den Fehlerformeln, testet die Zugehörigkeit zu X und reduziert die drei vollständigen 45-Bit-Tensoren gegen die Farbbasen. Beide Zählungen müssen an jedem Blatt übereinstimmen. Identische Eingabeprodukte dürfen wegen Produktrang 59 nicht wiederholt werden.

**Nachgerechnet.** [Vollständige Ausgabe](codex-astra-c12-rest3/lift.txt). Nach den sieben Stellen bleiben 78 Durchläufe, davon 10 mit Dimension 19, 18 mit 20 und 50 mit 21. Die 28 568 vollständigen Durchläufe verteilen sich wie folgt.

| passende Ω-Stellen | Durchläufe mit Vielfachheit |
|---:|---:|
| 7 | 9623 |
| 8 | 17484 |
| 9 | 627 |
| 10 | 834 |

**Hergeleitet.** Schon die Anzahl unterschreitet 17 an jedem Blatt. Weitere Rangtests an vollständigen Listen sind damit entbehrlich.

**Nachgerechnet.** [run.sh](codex-astra-c12-rest3/run.sh), [README](codex-astra-c12-rest3/README.md). Sechs kurze Rechenblöcke einschließlich Entwicklung und Wiederholung, jeder unter 30 Minuten. Im vorletzten Lauf brach eine falsch übertragene Kontrollbedingung zu den Farbpermutationen ab. Die Paare (160,1) und (1,160) für (x,z) gehören dazu. Der letzte Lauf umfasst beide Programme vollständig. Kein Solver, kein Zufallsfilter, kein Lean-Lauf.

**Hergeleitet.** Auf Nr. 4 bis 6 ist die Suche in dieser Form nicht unmittelbar übertragbar. Die reguläre Determinante benutzt k_H=12, die Matrixgröße zusätzlich dim 𝒟=5.
