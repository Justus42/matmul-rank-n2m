Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Wörter wie „geprüft“ oder „behauptet“ in diesem Bericht bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus.

# Sechzehnersatz: stärkerer Defektpreis und die Schwelle 11k im gesamten straffen Fall

Lesestand [main 8f764110248da1bc1ddf65024f876147b0f54dbe](https://github.com/Justus42/matmul-rank-n2m/commit/8f764110248da1bc1ddf65024f876147b0f54dbe), 2. Januar 2027. Fortsetzung `N2M_SECHZEHN_FANO_MRD_DOT.md`. Nur lesender Zugriff, keine Repo-Änderung. H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Neue Sätze behauptet, Rangzertifikate geprüft; noch keine unabhängige Gegenlese, kein Lean-Lauf.

## Ergebnis zuerst

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **GP4: S+2ΔΩ+g_N≥11b**, wobei g_N die Summe der sieben fehlenden Normalendimensionen ist. | H/N | unabhängige Ω-Klassen, beliebiges b,m; bei allen sieben vollen Normalrestriktionen S+2ΔΩ≥11b |
| **Verbesserte allgemeine Defektbilanz m≥16k+17l+8(σ₂+σ₃)−8σ₁−10ΔΩ** | H | verbessert den σ₁-Koeffizienten von Runde III; außerdem neue 18k-Bilanz mit g_N |
| **Sämtliche straffen Verfahren erfüllen m≥11k**, also r≥54m/11, auch mit Punktdefekt. | H/Ü | ohne Minimalitätsvoraussetzung, durch zulässiges Abspalten der gemeinsamen Punktbreite |
| Bei straffem Fall ohne gemeinsame Punktbreite und vollem Normalträger aller Relationsrichtungen m≥78k/7, also r≥383m/78≈4,910256. | H/Ü/N | δ darf ungleich null sein |
| Gleichheit m=11k in straffem Fall erzwingt l=s=g₂=0, δ=e=β=k/2, z=δ, D_R=0, b=3δ, ρ=m+2k und g_N≥k. | H/Ü | genauer neuer Gleichheitsrest; nicht der Ausschluss des Rests |
| Affiner Dichtepreis: 3r_aff≥4j+2a. | H/N | beliebige Breite und beliebiger Raum affiner Punktrelationen; a=Rang des Konstantenbildes |
| Exakter Sechzehnersatz bei Punkt- und Klassendefekt | offen | keine universelle neue Dezimalzahl; der neue Preis allein hebt die bisherige unbedingte LP-Ecke nicht |

**Einordnung:** Runde III hat m≥16k im gesamten straffen punktdirekten Fall erreicht. Diesmal wird **der Punktdefekt in straffen Verfahren tatsächlich bepreist**, nicht bloß ausgeschlossen. Die alte allgemeine straffe Grenze aus Nacht XI (414k/41) steigt damit auf 11k. Die Zahl entspricht der bekannten nichtbinären Oberrate; in der angegebenen vollen Normalenlage wird sie bereits überschritten. Straffheit selbst ist noch eine erhebliche Einschränkung.

## 1. Voraussetzungen und GP4 [H/N]

Notation und Eingänge wie in Runde III §§1–4: V=F₂³, Ω-Stellen, Λ voller Raum der punkt-farbweisen Relationen, b=dim Λ, U_B für Box B, S=Σ dim U_B, M_B=U_B^⊥, ΔΩ gesamter Punkt-Farb-Tensordefekt. Bei unabhängigen Klassen liefert Sechs-Normalen-Lemma U_n+U_n′=Λ* für n≠n′; setze

    K_n=ker(Λ→F₂^{Ω_n})=U_n^⊥,    g_N=Σ_n dim K_n.

Der Normaldefekt ND identifiziert den Normalenlösungsraum Z/Z₀ mit einem Teilraum des ΔΩ-Defektraums. Dabei gibt es zwei getrennte Folgen: CF0 (Klassenunabhängigkeit erzwingt γ=γ′ stellenweise) und nach Defekt-Nullsetzung den globalen Vektor v_t mit drei Koordinatenlisten in Λ. Für die Hauptbescheinigung in Runde III genügte nach dem ersten Schritt CF0; diesmal benutzen wir ND ein zweites Mal.

**Vierdimensionaler Syndromschnitt.** Das 8-dimensionale Syndrom und die sechs eindeutigen z-Koordinaten des Syndromkerns C bleiben unverändert. Ersetze den dreidimensionalen MRD-Unterraum H durch

    H4=⟨17,34,28,1⟩⊂F₂⁶.

Der Unterraum C_H4 hat Dimension mindestens Σ dim M_B−8b−2b =11b−S. Der erste ND-Schritt kostet höchstens ΔΩ Dimensionen: auf seinem Kern liefert die Urbildgleichung Lh=Σ r_B⊗a_B den stillen skalaren Code K aus Runde III (Dimension16), h_B,a_B∈M_B. Damit bildet eine wirkliche Abbildung T:Λ*→K jede Rahmenfläche U_e auf einen Unterraum der fest berechneten Fläche E_e (Verbot der neun Koordinaten an den drei Boxen, z∈H4).

[N] `defect_certificate.py`, Funktion H4: Paar-Normalen-Schnitt und NK-Pruning wie in Runde III bringen das feste Modell auf Dimension 13 mit 42 Flächen der Dimension 7. Summe der Boxränge 210, der Normaloperator hat nach Quotientierung der punktparallelen Richtung 420 Spalten und Rang 380. Unter den 40 Lösungen sind 39 globale und **eine einzige zusätzliche Normalenlösung g**.

[H] Ziehe g mit T auf das tatsächliche Verfahren zurück. CF0 liefert die stellenweisen Klassengleichungen. Der zugehörige Defektvektor liegt wieder im selben Raum der Dimension ΔΩ. Schneide auf dessen Nullraum (Kost höchstens ΔΩ). Nun ergibt ND einen **globalen** Vektor v(f)∈V als Funktion von f∈Λ*: seine drei Koeffizientenlisten gehören zu Λ. Wir können T durch den neuen globalen Kanal ergänzen: T′(f)=(T(f),v(f)). Für jede Rahmenfläche muss T′(U_e) in dem Graphen E′_e der von g bestimmten lokalen v-Werte liegen. Dies ist exakt die erweiterte Normalenrechnung (lift) im Prüfer. Die Auswertung auf E_e bestimmt γ,γ′ aus den beiden Geradenkoordinaten, schneidet auf γ=γ′ und liefert v_e=g₂+γP₂.

[N] Nach dieser Erweiterung, Paar-Normalen-Schnitt, NK und Kompression: Dimension 15; alle 42 E′_e haben Dimension 6. Jede der sieben Normalensummen N′_n=Σ_{e auf n} E′_e hat Kodimension 1. Ihre sieben Annullatoren k_n^* sind unabhängig; der gemeinsame Schnitt aller N′_n hat Dimension 8 und schneidet **jede einzelne E′_e nur in null**. Alle diese Aussagen werden mit exakten Rangtests überprüft.

[H] Für jede Normale ist T′*(k_n^*)∈K_n (annihiliert die tatsächlichen U_n). Also haben wir eine lineare Abbildung des nach beiden ND-Nullsetzungen verbleibenden Teils von C_H4 in ⊕ K_n. In ihrem Kern liegt T′(Λ*) im gemeinsamen Schnitt der sieben N′_n. Da T′(U_e) jeweils auch in E′_e liegt, verschwindet T′ auf jeder U_e und damit auf Λ*. Damit a=0. Die Abbildung ist injektiv. Insgesamt

    dim C_H4 ≤ 2ΔΩ+g_N
    **S+2ΔΩ+g_N≥11b,     ρ≥10b−2ΔΩ−g_N.**             (GP4)

Die zwei Defektabbildungen werden nacheinander benutzt; ihre Ränge addieren sich höchstens zu 2ΔΩ. Kein Defekt wird fälschlich als Klassenunabhängigkeit vorausgesetzt. Diese Aussage erfordert keine ausgelassene Normale; gerade ein Mangel an Normalenkoeffizienten kostet im neuen Preis.

[N] Zusätzlich gilt für die H4-Bescheinigung: Die eindeutige Quotientenkoordinate H4/H3 (H3 der MRD-Unterraum aus Runde III) ist im 15-dimensionalen Modell genau Σ_n k_n^*. Dies wird über die tatsächliche Kodierung der sechs z-Koordinaten geprüft. Somit bildet der nach beiden Defekt-Nullsetzungen verbleibende Raum mit seiner Quotientenkoordinate in Σ_n K_n ab, nicht nur in eine abstrakte Summe. Das ist am Gleichheitsrand eine weitere konkrete Anforderung.

## 2. Bessere Klassendefektkorrektur [H]

Wie zuvor wähle I mit unabhängigen Klassen, |I|=o−σ₁. Die darauf unterstützten Relationen Λ_I haben Dimension b_I, d=b−b_I≤σ₁. Bei Einschränkung der Koeffizientenspannen Λ*→Λ_I^* erhält man U_{B,I}; die Kernfläche hat Dimension d und wird von den f_t auf den gestrichenen Stellen erzeugt. Jede der drei Farben trifft alle gestrichenen Stellen genau einmal. Also

    Σ_B (dim U_B−dim U_{B,I})≥3d,
    ρ−ρ_I≥2d.

Im Gegensatz zur alten groben Projektion behält eine verlorene Relationsrichtung damit einen Preis von wenigstens zwei Gruppengleichungen. Aus GP von Runde III ergibt sich

    ρ≥9b_I−Δ_I+2d≥9b−7σ₁−ΔΩ.             (GD⁺)

Aus GP4 ergibt sich wegen K_{n,I}=K_n∩Λ_I ebenso

    ρ≥10b−8σ₁−2ΔΩ−g_N.                   (GD4)

Für die übrigen Größen der Fable-Zählung gelten die Eingänge aus Runde III §5: σ_i≥0, o=m+k+(σ₁+σ₂+σ₃)/2, l fehlende Ω-Rechtsbreite. Weiter b≥2k+σ₂+σ₃+2l−ΔΩ und ρ≤m+2k+l+σ₁+σ₂+σ₃. Aus GD⁺ bzw. GD4 folgt

    **m≥16k+17l+8(σ₂+σ₃)−8σ₁−10ΔΩ,**       (ST16⁺)
    **m≥18k+19l+9(σ₂+σ₃)−9σ₁−12ΔΩ−g_N.**  (ST18)

Die korrigierten Preise erfordern keine Minimalität. 79 und 109 aus den früheren Prüfern bleiben scharfe Kontrollen der ersten Zeile. Der frühere Preis ST16Δ (mit −10σ₁) wird durch ST16⁺ verbessert, aber insbesondere die Punktdefektkorrektur bleibt.

## 3. Vollständige straffe 11k-Schranke [H/Ü]

### 3.1 Zwei allgemeine Preiszeilen kombinieren

[Ü] Aus Nachtangriff X, `N2M_STEIGUNG_GALE_FROBENIUS_DOT.md` §§2–4 (Gale-Hilbertformel, Syzygienbilanz und Einsetzen) benutzen wir ausdrücklich:

- Strafe Lage σ₁=σ₂=σ₃=0, also V₀=D₁⊕D₂⊕D₃, δ=ΔΩ. Unfarbige Punktdefektgröße δ und farbige stimmen wegen direkter Farben überein.
- a=dim∩_P W_P, W_P unfarbige Ω-Rechtswerte am Punkt P. s=dim(V₀∩(V⊗X′))−dim DΩ≥0; l=m−dim X′. g₂≥0 Anzahl zusätzlicher quadratischer Gale-Erzeuger.
- Gleichung (GP) des damaligen Berichts (nicht mit dem neuen Gruppenpreis zu verwechseln): e≥δ−a+g₂ (hier σ₁=τ=0). e ist der lineare Syzygienrang aus der Hilbertbilanz n=3k+e.
- (Pgen) aus demselben Bericht: m≥10k+3e+2l+s−β, β=Rang der Rechtesummation auf dem Punktdefektraum, β≤δ. Das folgt dort aus dem Ω-Pfadtupelrang und der Orthogonalität der Ω-Verfahrensrelationen gegen den Koszulraum; keine Verwendung von Punktdirektheit.

Damit, sobald a=0,

    m≥10k+2δ+3g₂+2l+s.                   (P*)

Die neue Bilanz ST16⁺ hat straff die Form m≥16k+17l−10δ. Addiere fünfmal P*:

    **6m≥66k+27l+15g₂+5s.**              (11+)

Damit gilt m≥11k in sämtlichen straffen Verfahren **mit a=0**, unabhängig von δ. Ergänzt man stattdessen sechsmal P* zu ST18:

    **7m≥78k+31l+18g₂+6s−g_N.**         (11N)

Bei g_N=0 folgt m≥78k/7, d.h. r/m≥383/78≈4,910256>54/11. Das betrifft die volle Normalenspanne der echten Relationen, nicht lediglich das Auftreten aller sieben Normalen unter den Ω-Termlabels.

### 3.2 Zulässiges Abspalten von a>0 (keine Minimalitätsannahme nötig)

[Ü/H] Verwende den ersten Teil der A0-Herleitung in Nacht X §4.1. Ist a>0 in der straffen Lage, wähle h∈∩ W_P. An jedem P zerlege h=Σ_c h_{P,c}, h_{P,c}∈W_{P,c}. Die Farbpfadspannen sind direkt. Wegen Σ_P P_i P⊗h=0 ist jede Funktion P↦P_i h_{P,c} eine affine Hamming-Relation. Da sie auf den drei nichtnulligen Punkten P_i=0 verschwindet, ist sie P_i-mal einer Konstanten. Die Konstanten für verschiedene i stimmen auf Punkten mit zwei Einsen überein. Somit ist h_{P,c} unabhängig von P. Mindestens eine Farbe enthält daher V⊗A_c für einen nichtnullen rechten Teilraum A_c. Die A_c sind zusammen direkt wegen direkter Farben.

Schreibe J=⊕ A_c, j>0. Dann V⊗J liegt vollständig in V₀ und ist bereits Summe der reinen Farbrechtecke V⊗A_c. Quotientiere die Breite X nach J. Die projizierten D_c bleiben direkt: Jede Summenrelation der projizierten Farben hebt zu einem Vektor in V⊗J, dessen direkte reine Farbzerlegung subtrahiert werden kann. Sie bleiben punkt-erzeugt. Σ dim D_c sinkt genau um 3j, die Breite um j. Die Bilder der ursprünglichen Ω-Klassen spannen weiterhin das Klassenkomplement. Der bekannte Vervollständigungssatz VC (Runde I §3, Fables Pfadwortbuch) erlaubt, darin eine unabhängige Klassenbasis zu wählen und die reinen Y-Produkte zu ergänzen. Das liefert ein **straffes** Verfahren der Breite m′=m−j, Kosten r′=3m′+Σ dim D′_c=r−6j, Ersparnis k′=k+j. Eine unbenutzte Basisstelle darf in dieser Darstellung stehen bleiben; wir benötigen nicht die Optimalität der neuen Darstellung.

Wiederhole bei a′>0. Breite sinkt strikt, k steigt; bei k>0 kann Breite nicht auf null fallen (eine straffe Nullbreite hat keine Ersparnis). Nach endlich vielen Schritten ist a″=0. Wendet man (11+) an, folgt für die ursprüngliche Breite m≥11k+12·(gesamte abgespaltene Breite). Für k≤0 ist m≥11k ohnehin trivial. Daher die volle **11k-Schranke für die gesamte straffe Klasse**, auch ohne Minimalität oder Punktdirektheit.

Die Abspaltung benutzt ausdrücklich die direkte Farbzerlegung; für ein nichtstraffes Verfahren folgt nicht automatisch ein straffes Quotientenverfahren mit denselben Kosten.

### 3.3 Der exakte Gleichheitsrest

Wenn m=11k>0 straff gilt, wurde keine gemeinsame Breite abgespalten, a=0. Aus (11+) folgen l=s=g₂=0. Die beiden ursprünglichen Preise ST16 und P* müssen exakt sein:

    δ=k/2, e=δ, β=δ, b=2k−δ=3δ, ρ=m+2k.
    n=3k+e=7δ, z=m−3n=δ, d_R=dim(V₀∩(V⊗Z))=2z−k=0.

Insbesondere muss k gerade sein. Der formal durch sämtliche Gruppenrelationen quotientierte rechte Raum hat bereits genau die wirkliche Breite; es gibt keine zusätzliche unabhängige rechte Gleichung. Zudem ist g_N≥k=2δ nach (11N). Die Primärabbildung des MRD-Syndromkerns C_H3 in den Defektraum ist eine Isomorphie (untere Dimension δ, obere δ). Der volle Syndromkern C projiziert modulo H3 surjektiv auf (F₂⁶/H3)⊗Λ: dim C≥10δ, der Kernel C_H3 hat genau δ, das Ziel hat 9δ Dimensionen. Die primäre Defekt-Nullfläche hat damit genau 9δ Dimensionen und bildet isomorph auf alle drei Quotientenkanäle ab. Das schärft den alten Graphgleichheitsrest aus Nacht VIII, §5. Für jede der sieben H4-Erweiterungen ist der zweite Defekt-Test also eine Abbildung eines vollständigen Λ-Kanals in den δ-dimensionalen Punktraum; mindestens 2δ Dimensionen müssen den zweiten Test überstehen und in die fehlenden Normalenkanäle abgebildet werden. Nach der Zusatzaussage von §1 ist deren Quotientenkoordinate eine Summe von Normalenkernwerten.

[V] Es fehlt der Widerspruch zwischen diesen sieben Kanalabbildungen und der schon parametrisierten Graphgeometrie (Zerlegung in den gemeinsamen affinen Sektor und die sieben Ausnahmepunkte aus Nacht VIII). Das ist deutlich genauer als eine Enumeration kleiner Breiten. Insbesondere wäre es unzulässig, schlicht alle Normalrestriktionen für voll zu erklären: die Ungleichung fordert gerade einen großen fehlenden Normalenraum am Gleichheitsrand.

## 4. Affiner Dichtepreis, unabhängig von GP [H/N]

Eine neue lineare Rangbescheinigung für den Defektteil. Sei F ein e-dimensionaler Raum von Hammingfamilien w_P=A(f)+X_f P, mit linearem A:F→X und den drei linearen Koeffizienten. Setze j=dim gemeinsamer Spann sämtlicher Konstanten- und Linearanteile, a=rank A. Formal sind diese Werte Bilder des Raums F₂⁴⊗F mit Konstante in der ersten Koordinate und drei linearen Koordinaten. Der Kern K der Auswertungsabbildung hat dim K=4e−j, und sein Schnitt mit dem reinen Konstantenraum hat Dimension e−a.

Die sieben P⊗(1,P) spannen den 6-dimensionalen Raum derjenigen 3×4-Matrizen, deren letzte 3 Spalten eine symmetrische 3×3-Matrix S bilden und deren erste Spalte diag S ist. Die Tensor-Punktabbildung für einen Raum F ist daher eine Abbildung auf diesem 6e-dimensionalen Raum. Ihr Kernel L besteht genau aus den symmetrisch-affinen Matrizen, deren drei Zeilen in K liegen.

[N] Feste 3-zu-4-Matrixbescheinigung (`affine_density()`): Nimm drei Kopien der skalaren symmetrisch-affinen Matrix, neun Zeilen insgesamt. Die vier Zeilenkombinationen mit Bitmasken (44,370,176,271) bilden einen Operator aus 18 skalaren Parametern in 16 Ausgabekoordinaten. Sein Kernel hat Dimension 2. Auf diesem Kernel haben die sechs Kombinationen (129,450,388,456,208,96) nur Konstantenkoeffizienten; ihre Konstanten bilden zusammen einen Rang-2-Test. Also können auf dem Kern die beiden freien Kanalwerte durch reine Konstanten in K injektiv erfasst werden.

[H] Tensorisiere diese expliziten Gleichungen mit F. Auf L³ landen alle vier Zeilenkombinationen in K⁴. Der Kernel dieser Abbildung hat nach dem Rang-2-Test Dimension höchstens 2 dim(K∩Konstanten)=2(e−a), da alle gewählten weiteren Zeilenkombinationen weiterhin in K liegen. Also

    3 dim L ≤ 4 dim K + 2(e−a).

Folglich ist der Spannrang r_aff der Punkt-Tensoren mindestens

    r_aff =6e−dim L ≥ (4j+2a)/3.                          (AD)

Bei minimaler straffer Gegenbreite zu α<5 ist die Konstantenabbildung injektiv, nach dem in Nacht V hergeleiteten linearen Hamming-Dichtelemma (eine reine lineare Hammingfamilie hat Dichte mindestens 2 und widerspricht ST2). Dann a=e. Für mehrere Farben mit gemeinsamem rechten Spann U der Dimension j_tot erhält man durch Einsetzen

    Σ_c (4j_c+2e_c)/3 ≤ (α−3)j_tot

in dieser minimalen straffen Lage. Das ist eine explizite Überlappungsgrenze für die affinen Defektspannen. Sie schließt sie nicht alle aus. Die skalaren Gegenproben mit völlig unabhängiger Konstantenkoordinate (j=4,e=1,r_aff=6) und einer Konstantenkoordinate im linearen Spann (j=3,e=1,r_aff=5) zeigen, dass der Punktdefekt nicht aus einem einzelnen Dichteargument als unzulässig erklärt werden darf.

## 5. Prüfungen, Grenze und nächster Angriff

[N] `defect_certificate.py` reproduziert den gesamten H4-Schnitt und die affine Zeilenrankbescheinigung aus Matrixarithmetik über F₂. Das vorherige MRD-Zertifikat ist im ZIP als `mrd_certificate.py` enthalten; `verify.py` sowie die Brent-Kontrolldaten 79 und 109 sind die bisherigen unabhängigen Eingaben. `run.sh` führt beide neuen und alten exakten Bescheinigungen durch, vergleicht die Referenz und SHA256SUMS. Kein solverabhängiger Schritt in den neuen Preisformeln.

[N] Ein Probe-LP mit ST16 und Gruppenpreis in der bisherigen Nacht-LP-Familie ließ die unbedingte Ecke 4317539/882847 unverändert. Der Grund ist der große σ₁-/θ- und Punktdefekt in jener Ecke. Daher keine neue generelle Unterrate und keine Behauptung, die vollen 79/16 seien bereits erreicht. Die Fortschritte betreffen die Struktur der straffen und der unabhängig-klassigen Lage. ST16⁺ verbessert zwar den Klassendefektkoeffizienten, hat aber am alten LP-Rand weiterhin reichlich Schlupf.

[V] Der nächste Angriff muss sich auf den echten nichtstraffen Defektrand und die affine Kanalüberlagerung richten. Die neuen Gleichheiten in §3.3 geben einen zusätzlichen exakten Grenzfall, den der Nutzer für die straffe Route verwerten kann. Eine mögliche Beweisrichtung für die gesamte Steigung ist die Homogenisierung Fables gewichteter Ω-Relationen, bei der die Konstanten der affinen Defektkanäle mit den Klassenselektoren explizit verkoppelt werden; bloßes Ersetzen der echten Λ-Bedingung durch eine gewichtete Relationsdimension ist nicht zulässig. Keine große Aufzählung begonnen.
