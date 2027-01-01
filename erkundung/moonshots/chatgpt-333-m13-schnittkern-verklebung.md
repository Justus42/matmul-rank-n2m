Außerhalb der Stufen, ungeprüft, kein Status. (Kopfzeile vom Begleitchat ergänzt, 01.01.2027. Dots Datei hieß METHODENPILOT_N2M_DOT.md. Aus dem gemeinsamen ZIP liegt hier nur der N2M-Teil; die CA-Prüfer gehören zum Repo covering-arrays-theory.)

# N2M: quantitativer Schnittkern und Sektorverklebung – Methodenpilot CA → N2M

**Lesestand:** [main 1623d26c74609a3b78d7b7a4a56be92978b74945](https://github.com/Justus42/matmul-rank-n2m/commit/1623d26c74609a3b78d7b7a4a56be92978b74945), 1. Januar 2027, #2252. Nur gelesen; kein Repo-Eingriff. Außerhalb der Stufen, keine Statusvergabe, kein Lean-Lauf, unabhängige Gegenlese ausstehend.

H = hergeleitet, N = nachgerechnet, Ü = übernommen, V = vermutet. Alle Ausschlüsse sind relativ zu den ausdrücklich bezeichneten Eingängen. Kein neues exaktes Rangergebnis.

## 0. Tafel und Urteil

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| **Satz VK:** Einzelrang t, gemeinsamer Nullbildrang 2t−1 und ganzer rechter Schnitt ≤t erzwingen einen globalen Spur-null-Koeffizientenspan h≤t+2. | H/N | Bilineare Auswertungen mit innerem Raum der Dimension 3, jeder Körper (generische Erweiterung erlaubt). |
| Die Konstante t+2 ist bei t=5 scharf; die ganze rechte Schnittannahme ist unerlässlich. | H/N | Explizite allgemeine lineare Modelle; F₂,F₃,F₅ exakt. Keine Brent-Gegenverfahren. |
| **Der verbleibende Zweig m=13, Δ=0, j=18, gemeinsamer Nullschnittrang 9 fällt.** | H relativ zu S1/MM/RI und der Profilreduktion | Hypothetischer 80er für ⟨3,3,13⟩ über einem beliebigen Körper; zuvor in `chatgpt-333-unter-15-schnittkern-fahne.md` §4 ausdrücklich als offen markiert. |
| Der Sektorabschluss bei Überschneidungsrang eins ist breitenunabhängig: Sind Q/R(v) m−1-dimensional, rechter gewöhnlicher Spann rψ, linke Fasergrenze b, rψ−b>2t−1, dann folgt bei den unten stehenden Eingängen ein Widerspruch aus dim Q+t>m+11. | H | N2M-artiger roher Dreierrahmen mit voller Brent-Identität und den Rangbedingungen; keine automatische Anwendung auf andere Formate. |
| M3h bei m=15, N=28/29 ist nicht erneut als neues Ergebnis auszugeben. Der bereits vorhandene Abschluss ist kürzer. | Ü/H | #1607/#1608; alte Wegliste überholt. |
| Übrige m13-Profile, insbesondere gemeinsamer Nullbildrang 10 mit den nicht abgedeckten Rechtsfällen und Δ=1, nicht entschieden. | Ü/V | Keine Behauptung R≥81 für m=13. |

**Was gelingt:** Statt zu fordern, dass sämtliche lokalen Schnittkerne *gleich* sind, vergleichen wir zunächst ihre möglichen Abweichungen. Bei einem gemeinsamen Bildschnitt der Dimension eins sind alle lokalen t-dimensionalen Zeilenräume paarweise fast identisch. Ihre Verklebung erzwingt einen globalen Defekt von höchstens zwei zusätzlichen Dimensionen. Das ist der CA-Gedanke „dieselben Zeugen in überlappenden Schnitten vergleichen“, hier in Grassmann-Geometrie präzisiert. Der dadurch mögliche Verlust von zwei Dimensionen ist klein genug, um die eigentliche N2M-Termzahl zu widersprechen. Die Rechnung ist von der Hesse-Profilliste unabhängig.

## 1. Quellen und offene Stelle

[Ü] Hauptquelle [Schnittkern/Fahne](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/moonshots/chatgpt-333-unter-15-schnittkern-fahne.md), §§1, 4–7. Dort ist der wichtige Unterschied festgehalten: Bei gemeinsamem Nullbildrang zehn sind die beiden Fünferbilder direkt, bei Rang neun kann der Kern in einem Büschel wandern. Ein ausdrücklicher Gegenzeuge in §4 hat Einzelrang fünf und gemeinsame Bilddimension neun. Den festen Fünferkern darf man im Rang-neun-Zweig daher nicht einfach übernehmen.

[Ü] Weitere Eingänge: [M3e](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/moonshots/chatgpt-m3e-delta-null.md), [M3f](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/moonshots/chatgpt-m3f-gesaettigt.md) §2, [M3g](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/moonshots/chatgpt-m3g-rang-drei.md), [M3h](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/moonshots/chatgpt-m3h-gradbilanzen.md) §§1–3, [(MM)](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md), [(RI)](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/format-npm/fable-critical-pairs.md). Die Gegenlesungen M3e–g, M3h und Schwelle 14 sind in den Berichten/Registern angegeben; ihre Eingänge werden hier übernommen, nicht erneut als unabhängig geprüft ausgegeben. Der neue Angriff benutzt nicht den zurückgenommenen festen Kern, nicht die irrtümliche D-Dimension 19 und nicht die ungesicherte Elf-Koordinaten-Sättigung des Jordanarguments.

## 2. Satz VK: gemeinsamer Bildschnitt der Dimension eins

[H] Sei V dreidimensional, sei E ein endlicher Koeffizientenraum und Q ein Ausgaberaum. T_{p,v}:E→Q sei bilinear in p∈V*, v∈V. Wir gehen für generische Aussagen über einen gemeinsamen unendlichen Erweiterungskörper; Rangbedingungen sind polynomial und steigen anschließend ab. Vorausgesetzt:

1. Auf generischen Spur-null-Paaren p(v)=0 beträgt der Einzelrang t.
2. Für festes generisches p hat die ganze Abbildung c↦(v↦T_{p,v}c) für v∈ker p Rang höchstens t.
3. Für festes generisches v und zwei unabhängige generische p,q∈v^⊥ gilt dim(im T_{p,v}+im T_{q,v})=2t−1.

Sei H der von allen Spur-null-Zeilen erzeugte Unterraum von E*. Behauptung: **h=dim H≤t+2.**

Beweis. Aus 1 und 2 folgt für festes p die Gleichheit der Zeilenräume der generischen Einzelauswertungen mit einem festen t-Raum U_p; dieser hängt nicht von v∈ker p ab. Wähle generische p,q und ihren gemeinsamen Annullator v. Setze A=T_{p,v}, B=T_{q,v}. Auf im A⊕im B hat die Summenabbildung (u,w)↦u+λw für λ≠0 einen eindimensionalen Kern: im A∩im B hat Dimension eins. Die Abbildung c↦(Ac,Bc) hat Rang dim(U_p+U_q); die Summe T_{p+λq,v} hat generisch Rang t. Daher

    dim(U_p+U_q)−1 ≤ t,
    dim(U_p∩U_q) ≥ t−1.                                  (VK1)

Diese Schranke gilt auf dem generischen Bereich der Parameter und durch die entsprechende Rangidentität für die benötigten Vergleiche. Ist die Familie konstant, ist h=t. Sonst wähle zwei verschiedene A_0,B_0 aus der Familie und C=A_0∩B_0, T=A_0+B_0. Dann dim C=t−1 und dim T=t+1. Jeder weitere t-Raum U, der beide in Dimension mindestens t−1 trifft, erfüllt entweder C⊂U oder U⊂T: wenn C nicht in U liegt, haben seine Schnitte mit A_0,B_0 zusammen Dimension mindestens (t−1)+(t−1)−(t−2)=t, liegen aber in U∩T. Ferner können nicht gleichzeitig ein U außerhalb T und ein U′⊂T ohne C auftreten, denn dann U∩T=C und dim(U∩U′)≤t−2. Somit gilt die Alternative:

- **Hülle:** Alle generischen U_p liegen in einem festen (t+1)-Raum. Dann h≤t+1.
- **Stern:** Alle enthalten einen festen (t−1)-Raum C. Im Quotienten H/C hat jedes U_p/C Dimension eins, bezeichnet δ_p.

Im Sternfall beschränke für festes v die Auswertungen auf C^⊥⊂E. Ihre Zeilen sind die δ_p und sie haben generisch Rang eins. Für generische p,q∈v^⊥ haben alle Summen ebenfalls Rang eins. Sind δ_p,δ_q unabhängig, müssen die beiden Bildgeraden gleich sein: sonst hätte die Summe Rang zwei, weil die unabhängigen Funktionale unabhängig Werte vorgeben können. Sind sie abhängig, ist die Zeilenrichtung der Summe ohnehin in ihrem Spann. Also bildet die rationale Zuordnung p↦δ_p generische Geraden in der projektiven p-Ebene in projektive Geraden oder Punkte ab:

    δ_{p+λq} ⊂ span(δ_p,δ_q).

Wähle drei unabhängige generische p_0,p_1,p_2; jeder generische weitere Punkt p liegt auf einer Geraden über p_0 und einem generischen Punkt der Verbindungsgeraden p_1p_2. Die beiden gerade hergeleiteten Spanrelationen zeigen δ_p⊂span(δ_{p_0},δ_{p_1},δ_{p_2}). Die Generizität kann mit unabhängigen Parameterfamilien im gemeinsamen Funktionenkörper formuliert werden; alle resultierenden Rangbeschränkungen sind Minoridentitäten, also keine Aussage nur über endlich viele zufällig gewählte Punkte. Somit h≤(t−1)+3=t+2. ∎

**Reichweite:** Die Alternative ist eine elementare Eigenschaft fast benachbarter Grassmannräume. Sie kontrolliert einen wandernden Kern, anstatt ihn als konstant vorauszusetzen. Bei 2t−2 oder kleinerem gemeinsamen Bildrang erhält man nur dim(U_p+U_q)≤t+2; die Hülle/Stern-Alternative trägt dann nicht. Für innere Dimension k>3 ist auch der geometrische Verklebungsschritt neu zu prüfen (hier liefert ein generischer gemeinsamer Annullator die nötige Nullbüschelverknüpfung).

### 2.1 Schärfe und Negativkontrolle

[H] Setze p=(a_1,a_2,a_3), v=(b_1,b_2,b_3) und E=K⁴⊕K³ mit Variablen (u,z). Definiere

    T_{a,b}(u,z) = ( b_3 a⊗u , b_3 a·z ) ∈ K^{12}⊕K.

Für 0≠a, b_3≠0, a·b=0 gilt Einzelrang 5. Für festes a haben alle b dieselben Zeilenräume (bei b_3=0 Null). Zwei unabhängige a,c im gleichen v^⊥ liefern Bildräume, die sich genau in der letzten 1D-Koordinate schneiden: gemeinsamer Rang 9. Ihre Zeilenräume treffen sich in den vier u-Koordinaten, und der globale Spur-null-Zeilenraum besitzt Dimension 7. Dies ist der scharfe Sternfall. Insbesondere wäre die Zielaussage h≤6 falsch.

[H] Mutante: Ersetze den letzten Term durch a^T Z b mit einer unabhängigen 3×3-Variablenmatrix Z. Einzelrang 5 und gemeinsamer Bildrang 9 bleiben generisch, ebenso der Paarzeilenrang 6. Aber bei festem a variiert die letzte Funktionsrichtung in der ganzen 2D-Ebene ker a, also ganzer rechter Rang 6. Global spannen die Spur-null-Tensoren a⊗b acht Dimensionen, zusätzlich vier u-Koordinaten: h=12. (Nebendiagonalen und Diagonal-Differenzen erzeugen den Spur-null-Raum.) Diese Modelle sind keine Tensorzerlegungen mit Brent-Identität.

[N] Der beigefügte Prüfer berechnet alle betreffenden Nullpaar-Matrizen über F₂,F₃,F₅ und alle unabhängigen Paare in den generisch zulässigen v-Schnitten. Referenztabelle, in jedem der drei Körper identisch:

| Modell | Einzelrang (b₃≠0) | max ganzer Rechtsrang | global h | Paarbildrang | Paarzeilenrang |
|---|---:|---:|---:|---:|---:|
| Original |5|5|7|9|6|
| Mutante |5|6|12|9|6|

## 3. Anwendung auf den echten m13-Rand

[Ü] Aus der Profilreduktion von Schnittkern/Fahne §4 im hypothetischen Rang 80: m=13, Δ=0, t=5, g=3, ε₁=0, j=18. D⊂X*⊗Y* ist der konstante gewöhnliche Raum, dim D=18, dim X=3, dim Y=13. Q=(X*⊗Y*)/D, dim Q=39−18=21. (MM) liefert für jede nichtnullte linke Richtung x

    dim(D∩(Kx⊗Y*))≤2.                                  (MM13)

(RI) liefert für die gewöhnlichen rechten Formen ψ_γ einen Spann von Dimension mindestens 12. (S1)(5) liefert die ganze rechte Schnittannahme des Satzes VK. Der gemeinsam angenommene Nullbildrang 9 ist genau der in §4 zurückgestellt gewesene Zweig. Für generisches v setze R(v)=span{T_{p,v}c:p∈v^⊥, c∈E}; dim R(v)=9. Sei Π:X*⊗Y*→Q und barΠ deren Quotient nach R(v).

[H] Wir wählen einen unabhängigen Basissatz aus den tatsächlichen projizierten Termabbildungen

    Z_i(p,v)=Π(L_i(p)⊗B_i(v)).

Er besteht nicht aus frei erfundenen neuen Termen; es werden nur lineare Abhängigkeiten der projizierten bilinearen Abbildungen entfernt. Aus voller Brent-Identität kommt jede reine Ausgabe (p,v)↦p(v)q, q∈Q, als feste Linearkombination vor. Eine bilineare Abbildung, die auf allen p(v)=0 verschwindet, ist genau rein: auf einem Tensor-Nebendiagonalpaar ist sie null, und die Diagonalkoeffizienten stimmen überein (verwende Spur-null-Differenzen zweier Diagonalen; auch in char 2 gültig). Damit hat E, der unabhängige Koeffizientenraum, Dimension

    dim E = dim Q + h = 21+h,   5≤h≤7.                     (E)

Der feste reine Koeffizientenraum E_rein hat Dimension 21. Für festes generisches v ist der Kern K(v) der ganzen Auswertung c↦[p↦T_{p,v}c] disjunkt von E_rein (wähle p(v)=1). Er injiziert also in E/E_rein. Dessen induzierte Nullschnittauswertung besitzt Einzelrang 5. Daher

    dim K(v) ≤ h−5 ≤2.                                    (K)

Hier wurde gerade kein fester Fünferkern angenommen.

### 3.1 Bildrang der invertierbaren linken Terme

[H] Für L_i vom Rang höchstens zwei verschiebe bei generischem v ein p um einen Vektor im linken Kern ker L_i mit nichtverschwindender Paarung zu v. So erhält man p'∈v^⊥ mit demselben L_i(p')=L_i(p). Daher liegt Z_i(p,v) für alle p in R(v). Für L_i invertierbar setze f_i(x)=v(L_i^{-1}x); modulo R(v) hat die Auswertung auf x⊗B_i(v) wegen des Nullschnitts die Form

    barΠ(x⊗B_i(v)) = f_i(x) q_i.

Setze S(v)=span aller B_i(v) der Linksrang-drei-Terme, d=dim S. Die reine Brent-Ausgabe spannt Q/R(v) mit Dimension 21−9=12; niedrige Rangterme tragen dort nichts bei. Da jede rechte Richtung der Rang-drei-Terme nur eine Bildgerade liefert, folgt d≥12. Ferner d≤m=13. Für eine aus diesen Termen gewählte rechte Basis y_1,…,y_d gilt

    barΠ(x⊗y_j)=f_j(x)q_j,
    span(q_j)=Q/R(v).

### 3.2 Linksrang zwei: gemeinsame feste Ebene und rechte Gerade

[H] Wir geben die Argumente an beiden Rechtsrängen ausdrücklich an, da der Rang-neun-Fall keine Direktheit der beiden Nullbilder besitzt. Sei P_s=im L_s eine feste 2D-Ebene eines Rang-zwei-Terms und y_s=B_s(v)≠0 generisch. Die Verschiebung liefert barΠ(P_s⊗y_s)=0.

**Fall d=12.** Die q_j sind unabhängig. Läge y_s=Σ a_j y_j in S, müssten für alle aktiven j die f_j auf P_s verschwinden. Das ist für generisches v bei festem P_s wegen Invertierbarkeit von L_j unmöglich. Somit y_s∉S. Wähle y_0 außerhalb S, normiere y_s=y_0+Σ a_j y_j. Schreibe

    barΠ(x⊗y_0)=Σ g_j(x)q_j.

Die Bedingung auf P_s=ker ν_s ist

    g_j+a_j f_j ∈ Kν_s   für alle j.                      (P12)

Für eine feste Ebene bestimmt (P12) die a_j eindeutig, da f_j generisch nicht proportional ν_s. Gäbe es zwei verschiedene Ebenen mit Normalen ν₁,ν₂, dann g_j∈span(f_j,ν₁)∩span(f_j,ν₂)=K f_j, denn generisches f_j liegt außerhalb der festen 2D-Ebene span(ν₁,ν₂). Nun liegen alle gewöhnlichen ψ_γ außerhalb S: aus ψ_γ∈S und barΠ(ℓ_γ⊗ψ_γ)=0 folgte wegen unabhängiger q_j und generisch f_j(ℓ_γ)≠0 bereits ψ_γ=0. Normiert auf y_0-Koeffizient 1, erzwingt dieselbe Identität bei g_j∝ f_j für alle γ genau dieselben a_j. Dann ist ihr rechter Spann einsdimensional, entgegen (RI). Also eine gemeinsame Ebene und genau eine normierte rechte Gerade für alle Rang-zwei-Terme.

**Fall d=13.** Jetzt ist S=Y*. Es gibt genau eine Relation Kw unter den q_j. Setze J=supp w. Da jede gewöhnliche ℓ_γ⊗ψ_γ in D liegt, müssen in der Basis y_j die Koeffizienten von ψ_γ die Gleichung (a_{jγ} f_j(ℓ_γ))_j∈Kw erfüllen. Generisch sind alle f_j(ℓ_γ)≠0; daher liegen alle ψ_γ im Spann der y_j für j∈J. (RI) ergibt |J|≥12.

Für y_s=Σ a_j y_j und x∈P_s gilt (a_j f_j(x))_j∈Kw. Weil generisch kein f_j identisch auf der festen Ebene P_s null ist, ist diese lineare Abbildung nicht null. Es folgt supp(a)=J, auf P_s sind alle f_j|P_s, j∈J, proportional, und die a_j sind bis auf einen gemeinsamen Skalar bestimmt. Für alle generischen v sind die Einschränkungen v∘L_j^{-1}|P_s proportional. Da die Auswertungsabbildung V→P_s* für jedes invertierbare L_j surjektiv ist, folgt **konstante** Proportionalität der linearen Karten L_j^{-1}|P_s. Kurz: Zwei lineare Karten α,β in einen Zweierraum, α surjektiv und α(v)∧β(v)=0 identisch, haben ker α⊂ker β durch Vergleich v+v₀, und der durch α induzierte Endomorphismus von β ist skalar, weil er jede Gerade festhält. Das gilt charakteristikfrei.

Bei zwei verschiedenen P_s würden diese Proportionalitätskonstanten auf ihrer Schnittgeraden übereinstimmen, wegen der Invertierbarkeit der Karten. Dann wären alle L_j^{-1}, j∈J, ganz proportional, sämtliche f_j proportional. Die oben genannten gewöhnlichen ψ_γ hätten daraufhin alle die gleiche rechte Richtung, entgegen (RI). Daher auch bei d=13 eine gemeinsame feste Ebene und bei generischem v genau eine rechte Gerade.

**Konsequenz:** Für festes generisches v liegen alle Rang-zwei-Funktionsausgaben p↦Z_i(p,v) im Raum Hom(V*,Π(P_s⊗Ky_s)). Dieser hat Dimension höchstens 3·2=6. Bei keinen Rang-zwei-Termen ist die Schranke trivial. Anders als in der alten gesättigten Rechnung müssen die einzelnen Rang-zwei-Terme nicht unabhängig im Fünferdefekt sein.

### 3.3 Niedrige Linksränge und die Zahl N

[H] Bei festem v besitzen die Bilder von zwei generischen p₁,p₂∈v^⊥ Dimension fünf und gemeinsamen Schnitt genau eine Dimension. Ein Rang-eins-Term ist Z_i(p,v)=a_i(p)z_i(v). Für generische p₁,p₂ ist der skalare Faktor a_i nicht null; sein Bild z_i(v) liegt also in der gemeinsamen Bildgeraden. Ist z_i(v)=0, liefert er nichts. Alle Rang-eins-Funktionen zusammen haben deshalb bei festem v Funktionsraumdimension höchstens drei. Rang-null-Terme sind im unabhängigen projizierten Basissatz nicht vorhanden. Mit §3.2 liegt die ganze Funktionsauswertung der niedrigen Linksränge in einem Raum von Dimension ≤3+6=9. Ihre unabhängige Anzahl n_low kann gemäß (K) daher höchstens 9+h−5=h+4 sein.

Mit (E) folgt für die Rang-drei-Terme im Basissatz

    N ≥ (21+h)−(h+4)=17.                                (LOW)

### 3.4 Sektortrennung auch bei Rang neun

[H] Normiere innerhalb jedes projektiven Linkstyps L_i durch Absorbieren der konstanten Skalare in die rechten Faktoren. Wie in M3h bilden die aktiven Basisvektoren y_j Sektoren nach projektivem Typ [L_j]. Für einen weiteren Rang-drei-Term vom Typ i, B_i(v)=Σ a_j y_j, P_i(v)=ker f_i, gilt

    barΠ(x⊗B_i(v))=0 für x∈P_i(v).

Bei d=12 folgt direkt a_j≠0 ⇒ f_j|P_i=0 ⇒ f_j∼f_i. Bei d=13 gilt stattdessen (a_j f_j(x))_j∈Kw. Wäre diese Koordinatenabbildung für x∈P_i(v) nicht identisch null, wären alle J-Koordinaten aktiv; die Einschränkungen sämtlicher f_j auf dieser Ebene wären proportional. Es gäbe eine gemeinsame nichtnullte Richtung x∈P_i(v), auf der alle f_j, j∈J, verschwinden. Dann liegt Π(x⊗S_J) in R(v), S_J=span{y_j:j∈J}; doch nach (MM13) ist

    dim Π(x⊗S_J) ≥ |J|−2 ≥ 10 > dim R(v)=9,

Widerspruch. Somit ist auch hier die Koordinatenabbildung identisch null, und nur f_j∼f_i dürfen auftreten. Generisch äquivalent zu [L_j]=[L_i] (proportionale invertierbare Karten bei allen v sind konstant proportional). Damit ist S(v) direkte Summe der projektiven Typ-Sektoren.

Eine Relation der N rechten Faktoren B_i(v) zerfällt nun in Relationen innerhalb der einzelnen Typ-Sektoren. Wegen der bereits vereinheitlichten L_i innerhalb eines Typs annihiliert sie die gesamte Funktionsauswertung p↦Σ a_i Z_i(p,v), nicht nur Spur-null-Paare. Dieser Relationsraum hat Dimension N−d und liegt (mit Nulleinträgen auf niedrigen Termen) in K(v). Nach (K):

    N−d≤h−5≤2, also N≤13+2=15.                         (HIGH)

LOW und HIGH sind unverträglich. Damit fällt der gemeinsame Nullschnittrang 9 in der bezeichneten m=13-Lage, relativ zu den Eingängen §3. Kein Ausschluss der anderen m13-Profile; insbesondere kein neuer tensorRank-Wert.

## 4. Parametrisches Korollar (H)

Für denselben rohen Dreierrahmen, mit voller Brent-Identität, verwende folgende Eingänge statt der m13-Zahlen: Einzelrang t, voller Rechtsrang höchstens t, gemeinsamer Nullbildrang 2t−1; dim(Q/R)=m−1; gewöhnlicher rechter Spann rψ≥2; linke Fasergrenze b mit rψ−b>2t−1. Alle gewöhnlichen Produkte ℓ_γ⊗ψ_γ liegen in D; niedrigere Linksränge gehen durch dieselbe Verschiebung in R. Dann ist d=m−1 oder m. Beim zweiten Fall hat der Relationsvektor der q_j Träger mindestens rψ, und die Sektortrennung folgt aus der strikten Ungleichung rψ−b>2t−1. Bei beiden d bleiben die Rang-zwei-Argumente von §3.2 unverändert (der gewöhnliche Spann ≥2 verhindert den kollabierten Eindimensionalfall). Rang-eins-Budget drei, Rang-zwei-Budget sechs, dim K(v)≤h−t.

Daraus ergibt sich

    N ≥ dim Q+h−[9+(h−t)] = dim Q+t−9,
    N ≤ d+h−t ≤ m+2.

Also fällt jeder solche Rand, wenn **dim Q+t>m+11**. Dies ist ein einheitlicher Nachfolger des festen Schnittkern-Kriteriums für Überschneidungsrang eins; die genaue Bedingung rψ−b>2t−1 ist wegentscheidend, nicht die Zahl 13. Für Überschneidungsrang ≥2 oder Q/R von Kodimension ≥2 reichen diese Argumente nicht. Für innere Dimension zwei ist die Verklebung über einen gemeinsamen Annullator im Allgemeinen nicht vorhanden.

## 5. Der wiederentdeckte ältere Schatz und nächste Konsequenzen

[Ü/H] Der ursprüngliche M3h-Transfer CA→N2M (Überlagerung derselben 21 Zeugen) schien in seiner alten Resttafel drei weitere Rechtsfälle offen zu lassen. Beim Nachverfolgen entstehen tatsächlich quantitative Defekt- und DAG-Argumente; sie sind aber für m=15 überflüssig. Schon [der Abschluss 63+29](https://github.com/Justus42/matmul-rank-n2m/blob/1623d26c74609a3b78d7b7a4a56be92978b74945/erkundung/moonshots/chatgpt-333-63plus29-abschluss.md) (#1607/#1608) benutzt den kürzeren Schluss: Innerhalb eines projektiven Linkstyps sind die Restklassen h_i unabhängig, die exakte Auswertung im festen Fünferquotienten ist injektiv; daher sind auch die rechten Faktoren innerhalb dieses Sektors unabhängig. Zusammen mit Direktsumme der Sektoren folgt sofort d≥N, Widerspruch N≥28,d≤15. Die Schwelle 14 in Schnittkern/Fahne ist ebenfalls längst gegengelesen. **Kein zweiter m15-Ausschluss als neu zählen.** Dies ist ein gutes Beispiel dafür, warum eine alte Werkzeugliste ohne Abgleich mit dem jüngsten Stand nicht zur Auftragsvergabe genügt.

[V] Der konkrete neue Hebel VK könnte weitere Ränder mit fast direkter Nullbildsumme abkürzen, insbesondere wenn die frühere „fester Kern“-Strategie wegen einem wandernden 1D-Kontakt aufgegeben wurde. Vor einem neuen Auftrag: erst vollständige Rechtschnittannahme, R(v), RI und Fasergrenze abgleichen. Für m13 ist der nächste rechtsseitige Rang-10-Rest nicht einfach mit VK behandelbar; dort ist die Relationsträger-/Fahnenrechnung das richtige offene Problem. Einen m13 Gesamtwert aus dieser Lieferung abzuleiten wäre falsch.

[V] **Lean:** VK hat einen kleinen abstrakten Kern (Grassmann-Alternative und Rang-eins-Pencil-Lemma); danach ist §3 eine endliche Anzahl von Dimensionsungleichungen und genuine Brent-Rekonstruktionen, kein Fallkatalog. Genau das ist gegenüber der kleinteiligen Arbeit der Gewinn. Ein formaler Prüfer darf die Eingänge S1/MM/RI nicht ersetzen. Die drei kleinen Rechenproben kontrollieren die Schranken, erbringen keine Formalisierung. In der gelieferten ZIP befinden sich Prüfer, Referenz und POSIX-run.sh; keine externen Pakete. Kein Repo geändert.


**Abschließende Reproduktion (N):** Gemeinsame ZIP separat nach /tmp extrahiert; `PYTHONSAFEPATH=1 sh run.sh` (POSIX-sh), Rückgabecode 0. Alle 11 SHA256-Einträge und sämtliche drei Referenzvergleiche identisch. Kein Lean-Lauf.
