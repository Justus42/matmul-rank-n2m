Außerhalb der Stufen, ungeprüft, kein Status.

# Profil 14.3, H4: Paketgerade, gemeinsame Keilkontraktion und der Außenrest

Dot (OpenAI ChatGPT; genaue Modellversion nicht verifiziert), 25.12.2026.

Lesestand: [f594c4b4dafe0310d9830a933b9a2e7a2d3ee6f1](https://github.com/Justus42/matmul-rank-n2m/commit/f594c4b4dafe0310d9830a933b9a2e7a2d3ee6f1), Merge #2080. Das ist der erste Commit auf der ersten Elternlinie von main mit `erkundung/char2-allgemein/auftrag-chatgpt-14-3-h4.md`; am vorherigen main-Stand `9c1283566fc9221060b99831dcf5118061485c2a` liefert die Datei HTTP 404. Nur gelesen; kein Repo-Eingriff. Blob-Prüfsummen der Auftrags- und Lesedateien in `ref/repo-blobs.txt`; keine Kopie von CLAUDE.md oder fremden Berichten im ZIP.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **H4, alle aktiven Ω in L, h=4: ausgeschlossen.** Der alte i=9-Zweig bleibt ausgeschlossen. Für i=8 und x_out=14 gilt κ_out≤8 auch bei Φ(ker Δ)=0. Bei x_out=15 gilt κ_out≤10. Zusammen mit 8 bzw. 6 inneren Schlüsseldimensionen ergibt sich jeweils höchstens 16 Ω. | hergeleitet, Lokaltest nachgerechnet | IH₁₄, θ=2, π′=4, (0,1,1), alle aktiven Ω in Paketebene L, gleiche und verschiedene Paketpunkte |
| **H4, alle aktiven Ω in L, h=5 oder 6: ausgeschlossen.** Auf diesen Ω hängt der kontrahierte Kreuzblock exakt linear von den echten Paketlabels ab. Labelnull liefert keinen Beitrag. 3h≤14 wäre nötig. | hergeleitet, 22 Kontraktionsmodelle nachgerechnet | auch σ≠0, ohne binäre ℰ |
| **Jedes H4-Verfahren braucht in jeder Ebene durch die Paketpunkte ein aktives Ω außerhalb.** | hergeleitet | gleicher Zweig |
| **Außen, σ=0: β=(7,8,8) ausgeschlossen.** Der gemeinsame billige K-Labeltest verlangt bei verschiedenen Punkten höchstens vier aktive Ω; alle noch erlaubten Farbrechten sind direkt. Eine neue Griesmer-Zählung gibt dann κ₀≤11, also mindestens sechs aktive. Bei gleichen Punkten fällt bereits der billige K-Labeltest. | hergeleitet, endlicher Test | β kanonisch sortiert; alle Farben niedrig, alle rohen Vergleichsrelationen billig |
| **Außen, σ=0, gleiche Paketpunkte:** nur β=(6,7,10) oder (7,7,9), mit einer vollen Vergleichsrelation in der großen Farbe. | hergeleitet, nachgerechnet | notwendige Restmodelle; ohne Volltest des Lifts |
| **Außen, σ≠0:** h≤6, beide kontrahierten γ entweder gleich oder einer null; binärer Koeffizientenspann der Keile höchstens zwei. Bei gleichen Paketpunkten nur β=(7,7,9), w=(7,7,8), t=(1,1,1), Keilkoeffizientenrang eins. | hergeleitet, nachgerechnet | kombinierter Kontraktions-/Labeltest; bei verschiedenen Punkten bleiben fünf β-Tripel |
| **H4 nicht vollständig entschieden:** 2.108 binäre und 1.040 nichtbinäre Außenmodelle (Masken, nicht Verfahren) verbleiben; genaues Register `ref/rest.jsonl`. | nachgerechnet | kein Rang-69-Verfahren als Zeuge, kein Ausschluss des ganzen H4 |

**Kern:** Die fehlende Innenrichtung aus H3a wird durch die Injektivität der inneren Diagonale bei i=8 beherrscht. Ganz unabhängig davon eliminiert die echte Labelnull-Bedingung den scheinbaren Schlupf bei h=5. Ein σ≠0 mit allen aktiven Ω in L kann entgegen der groben alten Kreuzschätzung nicht eine zusätzliche Ausgaberichtung liefern. Der Außenrest wird danach neu und gemeinsam über die drei Farben verkleinert.

## 1. Eingänge und Notation

**Übernommen.** `erkundung/char2-allgemein/opus-14-3-h3.md` §§1–2,4, `opus-14-3-normalen.md` §§1–2,7, `opus-14-3-kappa.md` §§1–2,4, `opus-14-3-theta.md` §§1–3,5, `opus-14-3-theta-zwei.md` sowie `chatgpt-14-3-acht.md` und `chatgpt-14-3-ueberschuss.md` §§1–6. Die Eingänge zu H3a und A/B/C werden als solche übernommen, nicht neu insgesamt gegengelesen. Insbesondere K5 (κ₀≤14) relativ zu den im Repo genannten Eingängen (Astra-Datensatz, nicht Rang R₂(14)); hier ist weder R₂(14)≥70 noch ein Ausschluss von H5/H6 Eingang.

**Übernommen.** Aus `erkundung/moonshots/3213-fanokern/`:
- `chatgpt-13-3-pi-drei.md` §§2–3, `chatgpt-13-3-pi-vier.md` §§1–3 (Paketstruktur und binäre Auswertung, wenn σ=0).
- `chatgpt-13-3-pi-vier-theta-zwei.md` §§1–6 und `chatgpt-13-3-pi-vier-rest.md` §§1–2 (gemeinsame Keilabbildung, gemeinsamer binärer Normalenpunkt, Kontraktion, Quotienten- und Querbudgets). Zahlen aus m=13 werden nicht übernommen.
- `chatgpt-13-3-klassen-elf-bis-dreizehn.md` §1 und `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md` §§0–1 (Koordinatenprüfung einfacher Labelvertreter, echte Labelunabhängigkeit, eine weitere reine Rechtsrelation); `fable-13-3-rest.md` §§1–3 (Klassen- und Farbenspann). Nur das koordinatenweise Werkzeug wird übertragen, keine alte Klassentabelle und keine Schranke κ₀≤8.
- `fable-beweisarchitektur-m13.md` §6.1 (K1–K6) und `erkundung/a10-a12/fable-beweisarchitektur.md` §5 (Relationen, Geradenargument); unten eigene kürzere Relationenzählung für direkte Rechten. IH₁₄ und Lemma S aus den obigen 14.3-Berichten.

**Übernommen.** A=F₂³, X=F₂¹⁴, F=F₂(z), M von F-Dimension vier. B=⊕_c B_c der reine Pfadraum in V, dessen Bildsumme B^E⊂A⊗X ebenfalls direkt ist (g=0, K1). V hat Dimension 27, B Dimension β=23. Die 69 Basisprodukte sind 46 Paarglieder, sechs Paket-Y und 17 Ω. ℰ:X_F→A_F⊗M ist surjektiv. Im binären Fall ist ℰ binär und K=ker ℰ hat binäre Dimension zwei. Stets f₁≤1, f₂≤3 unter IH₁₄. Jedes reine P⊗w erfüllt ℰ(w)∈P⊗M; jedes inaktive Ω hat ein gemeinsames α in seinen drei farbweisen Auswertungen.

**Übernommen.** Paketpunkte P₁,P₂, ggf. gleich; zwei Labels im Raum T=F₂². Wegen θ=2 sind alle drei D_c/B_c wirklich T, und V/B sind die Nullsummen-Labeltupel t₀+t₁+t₂=0. Die gemeinsame Keilabbildung σ:T→Λ²A_F⊗M erfüllt

    λ_c ℓ_c∧ℰ(ρ_c)=σ(t_c),
    λ=(s(s+t),t(s+t),st).

In σ=0 gilt dieselbe Ausrichtung auch für nichtreine einfache Vertreter. Eine aktive Ω-Stelle hat irgendein Nichtnulltupel (t₀,t₁,t₂); anders als in θ=1 darf ein einzelner Summenlabel e₁+e₂ nicht als rein angenommen werden.

**Hergeleitet, Notation.** Fixiere eine Fano-Ebene L durch beide Paketpunkte, f∈A* mit ker f=L. h=dim₂ M_f für M_f=fℰ(X), K_f=ker(fℰ)∩X. W_{c,R} die *ganzen* reinen Punktrechte (R⊗W⊆B_c), I_c=Σ_{R∈L∖0} R⊗W_{c,R}, I=⊕I_c, i=dim I, o=23−i. X_c=(f⊗id)(B_c), x_out=Σ dim X_c, G=⊕_c ker((f⊗id)|B_c). G ist der innere Schnitt in B, I der reine innere Teil.

Für das folgende reicht auf reinen Pfaden die Definition aus überschuss:
Φ=id⊗ℰ, Δ_c=(δ⊗id)Φ mit δ(R²)=R auf dem invarianten symmetrischen Tensorraum, Δ auf der äußeren direkten Summe summiert die drei Δ_c. Bei h=4 ist ℰ binär: äußere reine Rechten spannen X (Begründung in §2), ihr ℰ-Bild liegt in A⊗M_f; eine binäre Basis von M_f ist dann eine F-Basis von M. Die skalierte Keilgleichheit für alle drei Paketfarben erzwingt σ=0. Bei h>4 werden wir die Kontraktion direkt benutzen, ohne diese Binarität zu unterstellen.

## 2. Binärer Innenfall: i/o und die zwei Möglichkeiten bei i=8

**Hergeleitet.** Die äußeren reinen Rechten spannen X sogar wenn aktive Ω außerhalb L vorkommen. Für jedes Farbpfadbild im V ist seine f-Kontraktion in X_c, weil sämtliche Paketkomponenten an Punkten in L liegen. Für eine äußere Ω-Stelle liegen die beiden äußeren Rechten folglich in den entsprechenden X_c, und die dritte ist ihre Summe; für eine innere Stelle verschwinden die durch f kontrahierten linken Werte. Die projizierte gesamte Ausgabe auf der Außenzeile benötigt alle X-Richtungen. Also Σ X_c=X, x_out≥14 und o≥x_out.

**Hergeleitet im Innenfall.** Sind alle aktiven Ω in L und h=4, so kommen alle acht Normalendimensionen modulo Λ²L⊗M von äußeren inaktiven Ω. An ihrem eindeutigen Innenpunkt R hat die Rechte z den Wert ℰ(z)=R⊗α. Daher Δ(I)=L⊗M (Dimension acht). Es gilt

    i=Σ_{c,R∈L∖0} dim W_{c,R} ≥8,    i+o=23,
    (i,o)=(9,14) oder (8,15).

Die erste Gleichung folgt aus f₁≤1, wie in überschuss §2: eine Relation an den drei inneren Punkten in einer festen Farbe erfordert dieselbe nichtnullige Rechte an allen drei Punkten. Bei i=8 ist Δ|I injektiv. Insbesondere stehen die **rechten** W_{c,R} der neun Innenstücke in direkter Summe, auch über die Farben, denn Δ einer Summe reiner Pfade ist die ℰ-Auswertung der Summe ihrer Rechten.

**Übernommen und hergeleitet, i=9.** x_out=14, die X_c sind direkt und G=I. Satz C (überschuss §3) gibt κ_out≤9; κ_out≥8. Nach dem Ergänzungslemma h3 §2 ist ε=0, und R₂(⟨2,2,10⟩)≤25+κ_out≤34<35 (Hopcroft–Kerr-Eingang in h3 E5). Der i=9-Fall aus überschuss §6 wird damit übernommen; er benötigt keine volle Paketkollision.

### 2.1 i=8, x_out=14: Satz C ohne (C2)

**Hergeleitet.** G hat Dimension neun; Δ(G)⊂L⊗M und Δ(I)=L⊗M. Deshalb dim ker Δ|G=1. Die X_c sind in direkter Summe. Es ist **nicht** nötig zu entscheiden, ob Φ auf der Kerngeraden nichtnull ist.

Betrachte eine Relation Σ z=0 unter den inneren Rechten äußerer Ω in derselben Stelle (c,R), und die beiden anderen Farben d,e. Schreibe die Außenpunkte U,U+R und die zugehörigen Rechten x,y; z=x+y. Wie in Satz C:

    Σx=Σy=0,
    T_d=Σ U⊗x ∈ ker(Δ|G),
    T_e=Σ (U+R)⊗y ∈ ker(Δ|G),
    Φ(T_d)=Φ(T_e)=0.

Denn die beiden Tensoren leben in verschiedenen Farben einer Kerngeraden, einer muss null sein; ihre Φ-Bilder sind gleich durch Σα=0 und ΣU⊗α=0 (überschuss (5)). Nehmen wir ohne Beschränkung T_e=0. Gruppiere seine Summe nach den vier äußeren Punkten: die vier Punkte haben genau eine lineare Relation, ihre Gesamtsumme. Daher sind alle vier gruppierten Rechten gleich. Wegen f₁≤1 sind sie null. Die gruppierten Rechten x_U in Farbe d sind in K, da Φ(T_d)=0 und die vier äußeren U² unabhängig sind. Für jedes U ist also die gruppierte innere Rechte z_U=x_U+y_{U+R}=x_U in W_{c,R}∩K. Dieser Schnitt ist null wegen Δ|I injektiv. Folglich sind auch sämtliche x_U null. Innerhalb jeder linken Matrix summieren sich die ursprünglichen Produktfaktoren rechts zu null. Basisunabhängigkeit verbietet die nichtleere Relation.

**Ergebnis (hergeleitet).** Jede innere Gruppe hat unabhängige Rechten. Deshalb κ_out≤Σ dim W_{c,R}=8. Der Fall Φ=0 auf der Kerngeraden ist genauso erfasst wie Φ≠0; ein zusätzliches Rang-zwei-Element über K in G/I schadet nicht.

### 2.2 i=8, x_out=15: höchstens zwei fehlerhafte Punktgruppen

**Hergeleitet.** G=I. Der Summationskern der äußeren Farbrechtsräume, ker(⊕X_c→X), hat Dimension eins (15−14). Eine Relation Σ z=0 in einer festen inneren Gruppe (c,R) liefert Σx=Σy=v; ihr Bild im Summationskern liegt auf genau den beiden anderen Farben d,e, mit gleichen Rechten.

Ist v=0, liegen T_d,T_e in I und haben Δ-Bild null. Sie sind null. Wie gerade über die vier äußeren Punkte gezeigt, sind alle vier gruppierten Außenrechten je Farbe null; Originalproduktabhängigkeit. Somit ist die Abbildung vom Relationsraum jeder inneren Gruppe in den Summationskern injektiv. Pro Gruppe höchstens eine überschüssige Relation. Wenn es eine gibt, hat der einzige Nichtnullvektor des Summationskerns genau zwei aktive Farben d,e und v≠0 in beiden. Alle fehlerhaften Gruppen liegen daher in **derselben** inneren Farbe c, an höchstens drei Punkten R∈L.

**Hergeleitet, gemeinsame Rechte bei zwei fehlerhaften Punkten.** Sei R und R′ fehlerhaft, und wähle je die nichtnullige Relation. Dann haben T_d(R) und T_d(R′) f-Kontraktion v und Δ-Bild ℰ(v). Ihre Differenz liegt in G=I, Δ null, also sind sie gleich. Ebenso T_e(R)=T_e(R′). Vergleich der vier äußeren Punktgruppen und f₁ wie oben zeigt jetzt Gleichheit der gruppierten Außenrechten selbst; nenne sie x_U,y_U nach ihren Punkten in den Farben d,e. Sie sind für alle fehlerhaften R dieselben. Für jeden R und jeden äußeren U gilt

    z_R(U)=x_U+y_{U+R} ∈ W_{c,R},
    Σ_U y_U=v.

Setze a=R+R′≠0. Die Translation durch a zerlegt die vier äußeren Punkte in zwei Paare. Wähle je einen Vertreter U. Dann

    Σ_{Vertreter U} (z_R(U)+z_{R′}(U))
      = Σ_{Vertreter U} (y_{U+R}+y_{U+R′}) = v.

Also v∈W_{c,R}+W_{c,R′}. Gäbe es drei fehlerhafte Punkte, läge v in allen drei paarweisen Summen ihrer rechten Räume. Diese stehen nach Δ|I injektiv in direkter Summe. Schnitt der drei paarweisen Summen ist null, gegen v≠0. Maximal zwei Gruppen haben daher je einen Defekt.

**Ergebnis (hergeleitet).** κ_out≤i+2=10. Der mögliche Überhang wird im ursprünglichen rechten Raum gezählt, nicht in den U_c.

## 3. Innere Schlüssel: der Rest ε=1 fällt ohne Ergänzung

**Hergeleitet, i=8.** In beiden x_out-Fällen gibt es kein nichtnulliges inaktives Ω mit linker Ebene L. Denn sein Π-Bild liegt in I und hat Δ-Bild ℰ(x+y+(x+y))=0; aus Δ|I injektiv folgt Π=0, also alle Rechten null. Für eine feste linke Matrix sind damit die Labelpaare der dort gewählten Ω unabhängig (eine nichttriviale Labelnullsumme wäre ein nichtnulliges inaktives Ω). Folglich zählt im Folgenden die **Dimension** möglicher Labelpaare, nicht ihre bloße Anzahl.

**Hergeleitet, Kollisionsinjektion.** Sei S_{c,R}⊂T der Teilraum einfacher Labels am inneren Punkt R in Farbe c. Für zwei verschiedene innere Punkte U,V ist die folgende lineare Abbildung wohldefiniert:

    S_{c,U}∩S_{c,V} → G_c/I_c,
    t ↦ [U⊗r_U(t)+V⊗r_V(t)].

Wähle lineare Vertreter an den Punkten (lineare Faserabbildungen). Zwei Vertreter desselben Labels am selben Punkt differieren um einen reinen Pfad in I_c. Deshalb ist die Abbildung unabhängig von der Wahl. Sie ist injektiv: Bei ihrem Kernlabel liegt die Differenz in I_c. Ergänze die beiden einfachen Farbwerte durch die drei inneren puren Punktkorrekturen. Nach Φ und unabhängigen inneren Quadraten haben alle drei gruppierten Rechten ℰ-Wert null. Die Korrektur am dritten inneren Punkt ist ein reiner innerer K-Pfad, also null. Die verbleibende Zweipunktgleichung erzwingt, dass die beiden Vertreter rein waren; Label null. Das benutzt σ=0, nicht eine Kollisionstyp-Annahme.

**Hergeleitet.** Wenn G_c=I_c, besitzt kein Nichtnulllabel zwei verschiedene innere Punktorte. Bei verschiedenen Paketpunkten P,Q erhält e₁ seinen Ort P, e₂ seinen Ort Q, und e₁+e₂ kann höchstens am dritten R=P+Q vorkommen: am P würde Addition des vorhandenen e₁-Vertreters einen e₂-Vertreter an P liefern, am Q analog. Jeder Punkt trägt also einen Labelraum der Dimension höchstens eins, und die möglichen Nichtnulllabel unterscheiden sich an verschiedenen Punkten. Bei gleichen Paketpunkten P haben alle Labels ihren Ort P, keine anderen inneren Punkte dürfen Nichtnulllabel tragen.

### 3.1 x_out=15

**Hergeleitet.** Alle drei Farben erfüllen G_c=I_c. Bei verschiedenen Paketpunkten ist ein inneres aktives Ω mit genau zwei aktiven Farben nicht möglich: diese hätten gleiches Nichtnulllabel an verschiedenen linken Punkten. Mit drei aktiven Farben bleibt je linker Matrix höchstens ein Labelpaar (e₁/e₂/e₁+e₂, an den jeweiligen Punkten). Somit höchstens sechs innere aktive Ω. Bei gleichen Punkten sind es null. Zusammen mit κ_out≤10 und fehlenden inaktiven inneren Ω ergibt sich 17≤10+6=16, Widerspruch.

### 3.2 x_out=14

**Hergeleitet.** G/I hat Dimension eins, und weil es eine äußere direkte Summe der Farbquotienten ist, gibt es genau eine besondere Farbe mit dim G_c/I_c=1. Die beiden anderen Farben sind regulär, G_c=I_c. Nach Kollisionsinjektion haben je zwei verschiedene innere Punkte der besonderen Farbe einen gemeinsamen Labelraum von Dimension höchstens eins. Insbesondere kann **höchstens ein** Punkt in der besonderen Farbe den ganzen Labelraum T tragen.

Bei verschiedenen Paketpunkten sind die erlaubten Nichtnulllabel in den regulären Farben eindeutig an P,Q,R gebunden. Fixiere eine innere linke Matrix. Die Labels in den regulären Farben haben je höchstens eine freie Bitkoordinate, die andere Farbe ist durch die Nullsumme bestimmt. Zwei unabhängige Labelpaare zu derselben Linken erfordern, dass beide verschiedenen Nichtnulllabel der regulären Punkte auch am Punkt der besonderen Farbe vertreten werden. Dort müsste der ganze Labelraum T vorkommen. Das ist nur an einem der drei Punkte möglich; es gibt genau zwei Linksmatrizen mit diesem Punkt in der besonderen Farbe. Die anderen vier tragen höchstens ein aktives Produkt. Also höchstens 2·2+4=8 innere aktive Ω. Bei gleichen Paketpunkten können nur die vier Permutationen mit einer regulären Farbe am Paketpunkt beitragen; die andere reguläre Farbe ist inaktiv und der fremde Punkt der besonderen Farbe hat gemeinsamen Labelraum mit dem Paketpunkt von höchstens Dimension eins. Also höchstens vier.

Mit κ_out≤8 folgt 17≤8+8=16. Widerspruch. Insbesondere ist der alte ε=1-Unterfall unabhängig von der Zahl q in h3 §2.3 ausgeschlossen.

**Nachgerechnet.** Vollständige kleine Aufzählung aller Tripel binärer Labelteilräume an den drei inneren Punkten der besonderen Farbe (5 mögliche Teilräume pro Punkt), unter den nativen Labelbedingungen und den paarweisen Schnittschranken. Bei verschiedenen Punkten 13 Tupel, Maximalpreis 8; bei gleichen 16 Tupel, Maximalpreis 4. Ohne die Kollisionsinjektion steigt der Maximalpreis auf 12 bzw. 8 (erste Gegenprobe). Das Argument benutzt weder die sechs Schlüssel aus θ=1 noch κ₀≤8 im Voraus.

## 4. Nichtbinärer Innenfall: der labelkorrigierte Kreuzblock verschwindet

**Hergeleitet.** Dieser Teil gilt für beliebiges h, wenn alle aktiven Ω in L liegen. Setze U=ℰ(X) als binären Raum. Da die äußeren reinen Rechten X spannen (§2), ist U⊂A⊗M_f: für einen äußeren reinen Pfad P⊗r gilt ℰ(r)=P⊗α, α=fℰ(r)∈M_f. Also dim₂ U≤14.

Für die zwei Paketlabels i schreiben wir

    i_fσ(e_i)=P_i⊗γ_i,
    a_ic=γ_i/λ_c=fℰ(r_ic) ∈ M_f.

Nach gemeinsamer Skalierung gilt a_i1=z a_i0 und a_i2=(1+z)a_i0, also a_i0+a_i1+a_i2=0. (λ₀/λ₁=s/t=z, λ₀/λ₂=(s+t)/t.) Die Formeln setzen keine relative binäre Unabhängigkeit der γ_i voraus.

Für ein Produkt mit Farbwerten ℓ=(p,q,p+q), Rechten ρ=(x,y,x+y), Labels t=(t₀,t₁,t₀+t₁) setze a_c=fℰ(ρ_c). Kontraktion der Keilidentität liefert genau

    ℓ_c⊗a_c = f(ℓ_c)ℰ(ρ_c) + Σ_i t_ci P_i⊗a_ic.           (4.1)

Für ein inneres Ω sind p,q unabhängig in L, daher f(ℓ)=0. Schreibe b_i=a_i0, S₀=Σ t₀i P_i⊗b_i, S₁=Σ t₁i P_i⊗b_i. Die drei Gleichungen lauten

    p⊗a₀ = S₀,
    q⊗a₁ = z S₁,
    (p+q)⊗(a₀+a₁) = (1+z)(S₀+S₁).

Addition und Einsetzen geben

    p⊗a₁ + q⊗a₀ = z p⊗a₀ + (1/z) q⊗a₁.

Wegen der Unabhängigkeit von p,q über F folgt a₁=z a₀ und somit

    Z=q⊗a₀ = S₁ = Σ_i t₁i P_i⊗b_i.                        (4.2)

Das ist eine Gleichheit der tatsächlichen Tensoren in A⊗M_f, nicht nur eine Kongruenz nach U: beide Seiten sind binäre Vektoren in der durch Einbettung M_f⊂M gegebenen Struktur und die Gleichheit gilt in M. Für jedes der sechs inneren Paket-Y gilt (4.2) ebenfalls, direkt aus seinen zwei sichtbaren Auswertungen und der Addition für die unsichtbare Rechte. Der Kreuzblock nach Abzug der Labelabbildung verschwindet also auf **allen** aktiven Produkten innen.

**Hergeleitet.** Reine Paarprodukte und inaktive Produkte liefern im projizierten Kreuzblock nur Werte in U. Bei den inaktiven Ω ist ℰ in den drei Farben am entsprechenden Punkt ausgerichtet mit gemeinsamem α; bei äußerer Ebene ist ein a_c null, die anderen gleich und die beiden äußeren Diagonaltensoren in U. Addition gibt auch den Kreuzwert in U. Bei inneren inaktiven Ω ist a_c=0. Alle diese Produkte haben Label null.

Der volle Ausgabekern τ(A⊗X) liefert nach Projektion den ganzen Kreuzraum A⊗M_f. Jede Darstellung eines solchen Ausgabeelements hat Π=0 und insbesondere Labelsumme null. Nach (4.2) summieren sich die aktiven Kreuzbeiträge zu null; die übrigen liegen in U. Also notwendig

    A⊗M_f = U,    3h=dim₂ U≤14.

Folglich h≤4. Dies schließt h=5 und h=6 vollständig aus; der alte Wert „höchstens eine zusätzliche Ausgaberichtung“ in h3 §4.1 war nur eine grobe Schätzung ohne die echten Labels. Auch der alte h=6-Mehrplanenfall braucht keine Aufteilung nach γ-Verhältnissen.

**Nachgerechnet.** In allen 22 Kontraktionsmodellen (je zwei Punktlagen und elf Typen der γ; einschließlich der zur Kontrolle übergroßen proportional4-Modelle) stimmen die unkorrigierten Kreuzwerte der inneren aktiven Ω mit der Labelabbildung überein; Labelnullrang stets null. Dritte Gegenprobe: unkorrigierter Kreuzrang im Modell γ₁=γ₂, P,Q verschieden, ist zwei, aber nach Labelnull ist er null.

**Zwischenresultat (hergeleitet):** H4 **ohne** aktives Ω außerhalb einer beliebig gewählten Ebene durch beide Paketpunkte fällt in allen h-Fällen des Auftrags. Falls P=Q, muss ein noch mögliches Verfahren jede der drei solchen Ebenen verlassen. Der Außenrest ist damit notwendig, nicht eine willkürliche Aufteilung von Fällen.

## 5. Außenzweig: neue Breiten- und Punkt-/Labelmodelle

**Hergeleitet.** Dieser Abschnitt betrifft ausschließlich Verfahren mit einem aktiven Ω außerhalb L. Wir unterscheiden σ=0 und σ≠0. Aus dem Querbudget (pi-vier §3 und h3, auf m=14 eingesetzt) folgt für jede Farbe c:

    μ_c=max(0,17+β_c−3w_c) ≤ 3t_c,
    0≤t_c≤2,    w_c≤β_c,    Σw_c≥14.

Dabei w_c der rechte Spann von B_c, t_c die Dimension der zwei Paketrechten modulo dieses Spanns. Die beiden Kreuzkanäle der Farbe müssen je μ_c Richtungen erzeugen: Die volle Ausgabebreite 42−3w_c im Quotienten steht gegen β−β_c Paarbeiträge und zwei Paket-Y der Nullfarbe c, also 42−3w_c−(23−β_c)−2. Somit β_c≥6. Die kanonisch sortierten β sind exakt (6,6,11), (6,7,10), (6,8,9), (7,7,9), (7,8,8). Alle Farbreihenfolgen sind durch gleichzeitige innere GL₂-Permutation erfasst. Der Prüfer benutzt alle fünf Transversaltypen (a₁,a₂)=(0,0),(1,0),(0,1),(1,1),(1,2), Index 0…4, wobei 1,2 unabhängige Basisrichtungen bedeuten. 515 Eingabesignaturen (β,w,Typ,t). Keine alten m13-Restzahlen als Eingang.

**Hergeleitet, Labelbedingung.** Für eine linke Matrix (p,q) sind die vierdimensionalen Labelpaare der aktiven Ω in der maximal inaktiven Paarbasis unabhängig: Eine zulässige nichtleere Nullrelation bei gleicher Linker ließe sie durch ein neues inaktives Rang-eins-Produkt austauschen (alter P4/K5-Eingang). Also muss die Summe der Labelränge der 42 möglichen Linken mindestens 17−κ₀≥3 sein. Dieses Kriterium wird als obere Kapazität berechnet; man verlangt nicht, dass die großzügige Schlüsselmenge gemeinsam realisiert ist.

**Hergeleitet, Ansatz 1: exakter lokaler Label-DP.** Für eine Farbe mit β−w=0 oder 1 werden alle möglichen Punkt-/Labelmasken erzeugt, einschließlich des Falls einer weiteren reinen Rechtsrelation. Wähle w unabhängige reine Rechte u_j mit Punkten d_j. Bei d=β−w=1 trägt der weitere reine Tensor einen Punkt D und eine Rechte in ihrem Spann. Setze Q=(P₁,P₂) für d=0 bzw. Q=(D,P₁,P₂) für d=1. Je Basisstelle sind d+2 Koeffizienten a_j frei (höchstens 56 Typen (a_j,d_j)). Der zusätzliche reine Koeffizient k∈F₂^d und Label t bilden zusammen c=k+2^d t. Dann

    F_j(c)=Σ_i (a_j)_i c_i Q_i,
    G(c)=Σ_i t_i P_i⊗ā_i.

Ein einfacher Vertreter am Punkt R mit Koeffizienten c verlangt und gestattet genau G(c)∈R⊗T_c und F_j(c)∈⟨R,d_j⟩ für jede Stelle. Die unabhängige D_c-Basis verlangt, dass für kein c≠0 zugleich G(c)=0 und alle F_j(c)∈⟨d_j⟩ gelten. DP hält die zwei Masken dieser Bedingungen gemeinsam und schneidet je Stelle mit einem möglichen Typ. Wiederholung des Nulltyps erlaubt Auffüllen. Am Schluss verwirft man nichtnullige Abhängigkeitsmaske und projiziert vom Koeffizienten c auf t. Bei d≥2 wird bewusst nur die Transversalbedingung benutzt (Relaxation, keine fehlende Zeile verworfen).

**Hergeleitet.** Die drei Farbmasken werden mit (p,q,p+q),(t₀,t₁,t₀+t₁) gleichzeitig geschnitten; für jede zulässige Schlüsselmenge wird der Rang der beiden möglichen Kreuzwerte ℓ_e⊗ρ̄_c für alle Farben c und e≠c geprüft. Die Außenforderung muss für jede Ebene durch beide Paketpunkte gelten. Die Rangobergrenze der möglichen Labelpaare wird ebenfalls geprüft. Bei β=w in allen drei Farben gilt zusätzlich die in §6 hergeleitete Kapazität mindestens sechs.

**Nachgerechnet.** Nach dem DP allein bei P=Q nur 900 notwendige Schlüsselmasken mit neun Breitensignaturen (nur β=(6,7,10),(7,7,9)); bei P≠Q 1352 Masken mit 37 Signaturen. Alle Masken werden erzeugt, nicht aus alten Registern abgeschrieben. Die Zahlen sind Masken in Kombination mit ihren Breitensignaturen, nicht Isomorphieklassen und nicht Brent-Realisierungen.

## 6. Direkte Rechten: neuer κ₀-Preis über Mindestabstand sieben

**Hergeleitet.** Wenn alle drei β_c=w_c, können wir aus reinen Tensorbasen der B_c auch unabhängige rechte Basen wählen; jeder weitere reine Pfad in B_c ist eine Kombination von Basisslots mit demselben Punkt (Koordinatenvergleich). In jeder Farbe sind daher die reinen Punktrechte direkt. Die inaktiven Ω haben rechte Paare (x_i,y_i) im Raum

    Z={ (x,y): x∈W₀, y∈W₁, x+y∈W₂ },
    dim Z=Σ w_c−dim(W₀+W₁+W₂)=23−14=9.

Jede binäre Relation unter diesen Paaren ist durch Punktdirektheit eine **gruppenweise** Relation (Farbe, Punkt), einschließlich des dritten rechten Werts. Wir zeigen, dass jede nichtnullige solche Relation mindestens sieben Stellen benötigt. Das braucht nur die schwache Form des Geradenarguments aus Fables Architektur, nicht seinen vollständigen Neunertest.

**Hergeleitet, Geradenargument ausgeschrieben.** Für eine nichtleere Relation T und jede getroffene Fano-Gerade N sei R_N:N→X die lineare Summe der Rechten der Stellen von T auf N; jede einzelne Stelle definiert einen solchen linearen R. Für jede Stelle ist die Ausgabeklasse p⊗R(q) modulo B^E unabhängig von der Wahl zweier verschiedener Punkte p,q der Geraden: alle p⊗R(p) liegen in B^E, daher ist die induzierte Bilinearform alternierend auf N. Entsprechend ist die Summe der Klassen auf N die Klasse von p⊗R_N(q). Hätte R_N Rang kleiner zwei, fände man einen Nichtnullpunkt mit R_N(p)=0; bei Rang eins sind die anderen zwei Rechten gleich r, und p⊗r ist die Summe ihrer beiden Endpunkttensoren in B^E. In jedem Fall wäre die Summe der Klassen auf der getroffenen Geraden null. Das widerspricht (K4) (unabhängige Klassen der inaktiven Ω). Folglich R_N an allen drei Punkten nichtnull.

Aus der gruppenweisen Relation folgt an jedem Fano-Punkt die Summe der anliegenden R_N-Werte null. Somit kann kein Punkt auf genau einer getroffenen Geraden liegen. Fehlen zwei Geraden, so fehlt auch die dritte durch ihren Schnittpunkt v. Sind überhaupt Geraden getroffen, müssen dann alle vier übrigen getroffen sein: sie schneiden sich paarweise in sechs verschiedenen Punkten, jeder braucht beide Geraden. Ihre vier linearen Karten R_N kleben zu einer linearen R:A→X. Zur direkten Verifikation normiere v=4 und L₀=⟨1,2⟩; die vier komplementären Ebenen sind Graphen der vier linearen Karten L₀→⟨v⟩. Die Konsistenz an den zwei Punkten über 3 gibt R(1)+R(1+v)=R(2)+R(2+v); dies definiert R(v) und ergibt genau eine globale lineare Karte R. Für jeden der sechs Punkte P≠v ist P⊗R(P) in B^E. Die Relation Σ_{P≠0} P⊗R(P)=0 (Fano-Quadrate) gibt dies auch am v. Damit ist p⊗R(q) modulo B^E auf ganz A alternierend. Die vier Normalen der komplementären Geraden summieren sich zu null (affine Ebene im Dualraum); die vier Klassen summieren sich also zu null, wieder gegen (K4). Daher trifft T mindestens sechs Geraden.

Eine Relation mit höchstens sechs Stellen müsste nun sechs verschiedene Geraden je einmal treffen. Jedes getroffene Punkt-Farb-Stück hat wegen Gruppenrelation wenigstens zwei Stellen, denn in einem inaktiven Ω sind alle drei Rechten nichtnull (sonst zwei gleich in zwei reinen Farben, f₁-Widerspruch). An jedem Punkt mit zwei oder drei anliegenden gewählten Geraden muss die Farbe daher dieselbe sein. Das ergibt eine Drei-Farben-Färbung der sieben Punkte mit sechs bunten Geraden. Unmöglich: bei Farbklassengrößen a≤b≤c liegt die Zahl bunter Geraden höchstens bei a·b≤4. Damit Mindestgewicht mindestens sieben.

**Hergeleitet, Codepreis.** Der Relationscode der κ₀ rechten Paare hat Länge κ₀, Dimension mindestens κ₀−9 und Mindestgewicht ≥7. Für einen binären linearen Code von Dimension b und Mindestgewicht d gilt n≥Σ_{j=0}^{b−1}⌈d/2^j⌉: punktiere auf dem Träger eines Minimalworts (Kern genau seine Gerade), im Bild Mindestgewicht mindestens ⌈d/2⌉, weil man zwischen einem Lift und dem Lift plus Minimalwort wählen kann. Iteration gibt die angegebene Schranke. κ₀=12,13,14 würden bei b≥3,4,5 die Längen 13,14,15 verlangen. Mit der übernommenen Grenze κ₀≤14 folgt **κ₀≤11**, unabhängig von σ. Also mindestens sechs aktive Ω, sofern β=w.

**Nachgerechnet.** Alle sieben fehlenden Fano-Büschel, je alle 4⁴ skalaren Karten auf den vier komplementären Geraden: genau acht verträgliche, identisch mit den globalen linearen Karten; alle 3⁷ Farbzuweisungen, maximal vier bunte Geraden. Codepreise 13,14,15 separat. Wir brauchen nicht Fables vollständige Aufzählung der Relationen ≤8.

## 7. Außenzweig σ=0: billige K-Labelräume

**Hergeleitet, Ansatz 2.** Bei binärer ℰ hat jeder rohe Vergleich eines einfachen Labelvertreters mit einer Kombination der Paketvertreter und reinen Korrekturen die sieben Auswertungskoeffizienten gleich, nach der Fano-Quadratrelation. Eine volle Relation (α≠0) liefert den Normalenpreis u_c≥11. Folglich sind in einer Farbe β_c≤8 **alle** solche Relationen billig (dim D_c=β_c+2≤10). In einer größeren Farbe erlauben wir im Hauptlauf alle Punktlabels als Relaxation; im Zusatzlauf unterstellen wir auch dort nur billige Vergleiche.

Die billigen Vergleiche liefern einen kleinen exakten Labelträger über K. Wir bezeichnen mit B^K_c den durch alle einfachen reinen K-Pfade in dieser Farbe erzeugten Raum. Wegen f₁≤1 hat jeder der drei Nichtnullvektoren k∈K höchstens eine Farb-Punkt-Stelle, die ihn trägt. Wir zählen alle 22 Möglichkeiten je k (keine, oder 21 Stellen) und verlangen Schließung bei gleichem Punkt/Farbe. B^K ist die **äußere** Farbensumme. Alle folgenden Repräsentanten werden modulo B^K_c gerechnet.

Bei verschiedenen Paketpunkten erfassen wir die Eignung von e₁ an P₁ und e₂ an P₂, durch einen K-Vektor repräsentiert zu werden (je keine oder ein Nichtnull-k), samt ihrer linearen Kombination. Ein fremder Vertreter eines Einzellabels e_i erzwingt diese K-Eignung am Paketpunkt: Im rohen billigen Vergleich liegen die gruppierten Korrekturen und die Nichtnullkomponenten in K. Für e₁+e₂ an einem Punkt verschieden von beiden Paketpunkten werden beide einzelnen native Paketlabels K-geeignet. Für e₁+e₂ am Paketpunkt P₁ addiere den einfachen nativen Vertreter von e₁ an demselben Punkt; der resultierende fremde e₂-Vertreter ist der Einzellabelfall. Analog am P₂. Damit sind sämtliche möglichen Punkte **enthalten**: native Labels, alle einfachen Vertreter der K-geeigneten Labelkombinationen im Quotienten (A⊗K)/B^K_c, danach lineare Schließung der Labels am Punkt. Für gleiche Paketpunkte kann jede der drei Nichtnullklassen nativ vertreten werden; die über K vertretenen Klassen bilden einen Labelteilraum E_c≤T, dessen Dimension 0,1,2 vollständig mit K-Repräsentanten gezählt wird.

**Hergeleitet, gemeinsamer K-Schnitt.** Zu den reinen K-Pfaden addiere für alle Nullsummenlabeltupel (t₀,t₁,t₂) mit t_c in den gewählten K-geeigneten Klassen die entsprechenden drei K-Vertreter. Diese liegen tatsächlich in V: ihr Tupel ist in V/B, und B⊂V, also kann der Vertreter durch B geändert werden. Ihr Raum muss Dimension≤3 und für jede K-Gerade Schnittdimension≤1 haben. Diese Eigenschaften werden direkt am 18-Bit-Vektorraum (A⊗K)³ getestet. Auch wenn der ganze K-Schnitt größer ist als dieser erzeugte Raum, ist der Test notwendig. In der großen Farbe ohne Billigannahme wird die K-Eignung leer gesetzt, die Punktmaske vollständig; das ist eine erlaubte Relaxation.

**Nachgerechnet.** 9325 gemeinsame Belegungen der reinen K-Punkte nach Schließung, je Punktlagen- und Farbtyp. Bei der All-billig-Aufzählung und P,Q verschieden 23.630.938 kleine Trägertupel, 1.296.382 bestehen f₁/f₂; daraus 1459 verschiedene Labelmaskentripel. Bei gleichen Punkten 27.362.944, 2.641.060, 1702. In der Relaxation der großen Farbe sind es 700 bzw. 811 Maskentripel. Alle werden mit den Transversal- und Kreuzbudgets gekoppelt, nicht nur einzeln gezählt.

**Nachgerechnet, niedrige Farben.** Bei β=(7,8,8) fallen für gleiche Punkte alle Masken. Bei verschiedenen Punkten bleiben vor dem direkten DP nur 16 Breitensignaturen, sämtlich w=β=(7,8,8), und maximale aktive Labelkapazität vier. (Ausgabe cheap_filter.) Nach §6 brauchen sie mindestens sechs aktive Ω. Die ganze niedrige β-Klasse ist also im binären Außenzweig ausgeschlossen.

**Nachgerechnet, hohe Farben, Ansatz 3 (gemeinsamer DP).** Schneidet man die DP-Masken aus §5, den billigen K-Test in den niedrigen Farben und die beiden Kreuzbudgets gleichzeitig und verlangt die tatsächlichen notwendigen Labelkapazitäten, verbleiben:

| Paketpunkte | β | w (bis auf bereits kanonische Farbreihenfolge) | Anzahl Schlüsselmasken mit Breitensignatur |
|---|---|---|---:|
| gleich | (6,7,10) | (6,7,9) | 180 |
| gleich | (7,7,9) | (7,7,8) | 720 |
| verschieden | (6,6,11) | (6,6,10) | 16 |
| verschieden | (6,7,10) | (6,7,9) oder (6,7,10) | 448 |
| verschieden | (6,8,9) | (6,8,9) | 28 |
| verschieden | (7,7,9) | (6,7,9),(7,6,9),(7,7,8),(7,7,9) | 716 |

Bei gleichem Paketpunkt und auch in der großen Farbe ausschließlich billigen Vergleichen bleibt **keine** Maske. Somit muss ein noch mögliches binäres Modell dort eine volle Vergleichsrelation in der großen Farbe besitzen. Bei verschiedenen Punkten bleiben unter All-billig-Annahme 228 Masken, deren genaue Breiten in `ref/rest-allcheap.jsonl` stehen. Keine der hohen vier kanonischen β-Signaturen wird für beide Punktlagen insgesamt ausgeschlossen.

**Genaue Hängestelle (hergeleitet).** Die verbleibenden Masken erlauben fremde Vertreter und ausreichend viele Labelränge, aber nicht notwendigerweise eine gemeinsame Wahl der u_j, der reinen Punktrechte und der sechs rohen Paketrechten. Vor allem fehlen die gekoppelten Normalenrang- und K-Liftbedingungen in der großen Farbe, sobald dort eine volle Relation möglich ist. Der alte Punktpreis A/B setzt die Direktheit voraus, die hier nicht hergeleitet ist. Nach diesen drei Außenansätzen keine Behauptung über die tatsächliche Existenz einer Zeile.

## 8. Außenzweig σ≠0: korrigierte Kreuzwerte und gemeinsamer Filter

**Übernommen und hergeleitet.** Der gemeinsame binäre Normalenpunkt aus TZ §2 trägt für m=14 unverändert, weil 14<15: falls σ(T)⊂Λ²L'⊗M für eine binäre Ebene L', erweitern die Nullkeil-Paketpfade die reine Menge. Ihre äußeren Rechten spannen X. Projektion mit f'ℰ zeigt 3 dim₂ M_f'≤14, also M_f' binär mit Dimension vier. Die drei verschiedenen λ_c mit binären Keilkoeffizienten erzwingen σ=0. Das genügt, um diesen Typ zu verwerfen. Für eine Ebene L durch beide Paketpunkte ist deshalb im nichtbinären Fall mindestens eine Kontraktion γ_i≠0.

**Hergeleitet, alle γ-Typen.** Setze D_f=⟨a_ic⟩₂, d'=dim₂ D_f, r'=dim_F⟨D_f⟩. Dann h≥4+d'−r', weil M_f F-Rang vier und D_f den angegebenen binären Relationsdefekt hat. Die vollständige Typenliste ist die aus TZ §5: one1/one2, equal (d',r')=(2,1); independent (4,2); proportional disjoint (4,1); proportional mit Schnitt (3,1), Verhältnis aus den sechs Quotienten zweier verschiedener Vektoren aus {1,z,1+z}. Im Programm heißen sie only1, only2, equal, indep, proportional4, sowie 1/2,…,3/2 (Polynombitmaske). Begründung: ein gemeinsamer Nichtnullvektor zweier binärer Ebenen γ⟨1,z⟩ bestimmt genau ein solches Verhältnis; kein Schnitt bedeutet vier unabhängige binäre Werte.

Normiere P=1,Q=2 oder P=Q=1, f=4. In Normalenkoordinaten ist σ₁=(0,γ₁,δ₁), σ₂=(γ₂,0,δ₂) bei verschiedenen Punkten bzw. (0,γ₂,δ₂) bei gleichen. Für δ₁,δ₂ zählen bezüglich der binären Spanne der γ nur ihre binären Relationen. Normiere den ersten neuen Vektor auf eine neue Basisrichtung, den zweiten entweder in deren Nebenklasse oder als weitere neue Richtung. Das gibt 11 δ-Paare bei γ-Binärdimension eins und 29 bei Dimension zwei. Der Prüfer verifiziert diese Typenzahlen unabhängig aus allen Paaren in F₂⁴ unter dem festgehaltenen Gamma-Spann. Die Keilbedingungen sind dann exakt binär: ℓ_c·σ(t_c)=0. Gemeinsamer binärer Normalenpunkt wird verworfen.

**Hergeleitet, korrigierter Außenkreuzwert.** Verwende (4.1), G_c=Σ t_ci P_i⊗a_ic, und Z=q⊗a₀ modulo U. Für äußere Ebene ist genau eine Farbe c innen. Aus (4.1) ist ihr a_c bestimmt, sofern G_c bei ℓ_c ausgerichtet ist. Wie in TZ §4 erhält man die Kongruenzen

| innere Farbe | Vertreter von Z modulo U |
|---|---|
| 0 | q⊗a₀ |
| 1 | G₀+G₁+G₂+p⊗a₁ |
| 2 | G₁+q⊗a₂ |

Bei Innenebene gilt (4.2), also Z direkt. Subtrahiere nun **in allen Fällen** S₁=Σ t₁i P_i⊗b_i (b_i=a_i0). Die so korrigierte Spalte Z* liegt in einem formalen A⊗D_f von höchstens zwölf Dimensionen. Die Paket-Y liefern Z*=0. Auf einer Ausgabekombination verschwinden ihre Gesamtlabels; reine und inaktive Beiträge sind in U. Deshalb muss der Span der Z* der zulässigen aktiven Ω mindestens 3h−14 Dimensionen haben. Das ist ein notwendiger Rangtest, unabhängig von der unbekannten Lage von U, und gilt auch wenn die großzügige Auswahl aller möglichen Schlüssel benutzt wird.

**Nachgerechnet, Ansatz 1.** Universeller Keil-/Kontraktionstest über alle 42×15 aktiven Schlüssel: Maximaler korrigierter Z*-Rang acht. Daher h≥8 unmöglich (3h−14≥10). Alle Modelle mit gemeinsamem Normalenpunkt oder ohne Rangbedarf werden verworfen. Die genaue Ausgabe in `ref/keil.txt` enthält die universelle und die durch Transversalbudgets gekürzte Zählung.

**Nachgerechnet, Ansätze 2–3.** Die zulässigen Keilschlüssel werden danach mit **denselben** lokalen DP/Punktmasken aus §5, den beiden Kreuzquotienten jeder Farbe und der echten Labelkapazität geschnitten; nicht getrennte Schlüsselvorräte für verschiedene Anforderungen. Bei β=w legt §6 mindestens sechs aktive Produkte fest. Das Programm erzeugt alle gemeinsamen überlebenden Masken und die jeweils mögliche Spanne

    4+d'−r' ≤ h ≤ floor((14+rank Z*)/3).

Die Folge der gemeinsamen Rechnung: h≥7 fällt ebenfalls, alle verbleibenden γ-Modelle sind only1, only2 oder equal. Es gibt keine getrennt unabhängigen γ-Ebenen, keine proportionale Verschiebung. Die tatsächliche binäre Spanne der γ und δ hat Dimension ≤2 (δ höchstens ein zusätzlicher binärer Vektor in den Restzeilen). Die Ergebnisse:

| Paketpunkte | β | w | Masken mit Modellen |
|---|---|---|---:|
| gleich | (7,7,9) | (7,7,8) | 144 |
| verschieden | (6,6,11) | (6,6,10) | 8 |
| verschieden | (6,7,10) | (6,7,9) oder (6,7,10) | 192 |
| verschieden | (6,8,9) | (6,8,9) | 36 |
| verschieden | (7,7,9) | dieselben vier Breiten wie in §7 | 532 |
| verschieden | (7,8,8) | (7,8,8) | 128 |

Bei gleichen Punkten ist h∈{5,6}; δ liegt im binären Spanne von γ, also F-Keilrang eins. In der einzigen Breitentriplett-Zeile sind alle drei Transversaltypen die drei verschiedenen Rang-eins-Typen, t=(1,1,1). Bei verschiedenen Punkten sind 576 Masken auf h=5 reduziert, 320 gestatten h=5 oder 6; ausschließlich equal. Manche δ-Typen brauchen einen weiteren Koeffizienten, daher ist kein allgemeiner Rank-eins-Schluss für σ zulässig. Keine binäre Identifikation einer F-Relation mit einer binären Relation.

**Genaue Hängestelle.** Die gemeinsame Kontraktion liefert einen potentiell ausreichenden Ausgabespann, bestimmt aber den Schnitt dieses Spanns mit dem wirklichen U=ℰ(X) nicht. Die lokalen Masken erzwingen keine gemeinsame Wahl der Rohrechten oder des beweglichen H-Büschels. Insbesondere bleibt die Rang-14-Auswertung der äußeren puren Generatoren bei h=5,6 zu koppeln. Die lineare Keilkontraktion ohne diese Kopplung reicht im Außenzweig nicht zur Nichtexistenz. Kein neuer Ansatz außerhalb des Auftrags.

## 9. Prüfer und Verbrauch

**Nachgerechnet.** `run.sh` (POSIX) kopiert die Programme in ein temporäres Verzeichnis, kompiliert `cheap.cpp` mit C++17 und führt die Python-Programme unter -I und explizitem lokalem Modulpfad aus. Alle Referenztexte werden verglichen; die großen Ausgaben der DP-Masken, billigen Masken und kombinierten Restregister werden vollständig durch SHA256 verglichen. Die Restregister sind zusätzlich beigelegt; Feldreihenfolge steht in README.md. Der Prüfer braucht nur einen Kern und keine externe Python-Bibliothek.

**Nachgerechnet, Gegenproben.**
1. Absichtlich verfälschte Kollisionsinjektion (kein paarweiser Schnittpreis): die innere Labelkapazität steigt von acht auf zwölf. `structural.py --falsified` muss fehlschlagen, der erwartete Fehler wird vom Gesamtlauf kontrolliert.
2. Weglassen der Direktheit der inneren Rechten: ein gemeinsamer Nichtnullvektor in allen drei Paar-Summen, also kein Widerspruch bei drei fehlerhaften Gruppen.
3. Ohne Labelkorrektur hat das Beispiel equal, verschiedene Paketpunkte, einen inneren Kreuzrang zwei; mit der echten Labelnull-Bedingung ist er null.

**Hergeleitet, Grenzen.** H4 ohne Außen-Ω ist unter den übernommenen Eingängen entschieden, einschließlich des früheren ε=1-Unterfalls. Im Außenzweig sind die angegebenen Masken notwendige Bedingungen; sie sind weder eine Aufzählung der V noch eine Aufzählung von Brent-Zerlegungen. Die binäre hohe Farbe und der nichtbinäre bewegliche Raum sind genaue noch nicht entschiedene Unterfälle. Es wird nicht behauptet, dass H4 insgesamt leer ist. Kein anderer Profilzweig untersucht. Keine Lean-Ausführung, keine Fremdmodell-Anfragen, keine Subagenten, weder Repo-Änderung noch Einreichung.

**Nachgerechnet, voller Archivlauf.** Aus einem anderen Arbeitsverzeichnis mit `PYTHONSAFEPATH=1 sh run.sh`: 22,6 Sekunden Wandzeit, Rückgabecode 0. Der absichtlich falsche Einzeltest endet mit Code 1, und run.sh prüft genau den erwarteten Fehler und die Referenzausgabe. Alle übrigen Referenzvergleiche einschließlich der vollständigen beiden Restregister und vier SHA256-Vergleiche stimmen überein. Nur ein sequenzieller Rechenlauf, deutlich unter der Grenze von 30 Minuten.
