Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A9-2: Schlupf eins für ⟨4,2,9⟩ bei Länge 56

## 0. Ergebnis und Abgrenzung

**Hergeleitet, relativ zu den benannten Beweiseingängen:** Sieben der zwölf beauftragten Zustände Δ=1 fallen über jedem Körper. Das sind die fünf Musterprofile sowie beide bisherigen Trägerbilanz-Restprofile (6,8,13,0,3) und (6,9,14,0,3). Für letztere braucht man nicht die Schärfe der alten EXT-Bilanz. Beim ersten wird ein neuer konstanter quadratischer Spann benutzt, beim zweiten die Konstanz des rechten Trägers auf einer Scheibenrichtung.

**Hergeleitet (weitere Teilreduktion):** Bei den beiden Profilen (6,11,16,1,s), s=1,2, fällt q=5 durch ein Rang-eins-Argument auf den Scheibenkernen. Beim nachträglich zugewiesenen Profil (7,11,16,0,2) fällt der stabile Zweig γ=0 bei q=7 durch eine Kommutationsrechnung auch dann, wenn der quadratische Produktraum nicht injektiv ausgewertet wird.

**Offen:** Fünf Profilzustände bleiben; siehe §2 und §8. Kein Beweis der Ranguntergrenze 57. Keine unabhängige Gegenlesung und keine Lean-Formalisierung. Die Beweise in §§4–7 sind neu bzw. neu spezialisiert; besonders §5.2–5.3 (Transport vom speziellen zum generischen Anker und konstanter quadratischer Spann), §6 und §7 sind zu prüfen.

## 1. Lesestand, Eingänge und Notation

**Übernommen (GitHub-Abfrage von main):** Commit [`7f042ee96fe7b7abbc955083cd24de815fd45259`](https://github.com/Justus42/matmul-rank-n2m/commit/7f042ee96fe7b7abbc955083cd24de815fd45259). Die Auftragsdatei hat Blob-SHA `fa580f1989e4014bd3eec012ea7faf40c13cd6ee`. Nur lesende Zugriffe. Insbesondere ist die Ergänzung des Auftrags für (7,11,16,0,2) bereits enthalten.

**Übernommen (Quellen):** Alle Pfade unten relativ zu `erkundung/n2n/` an diesem Commit. Gelesen wurden die für den jeweiligen Angriff einschlägigen Abschnitte, nicht sämtliche Beweise der gesamten Familie von neuem.

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/auftrag-chatgpt-4m-pakete.md), vollständig; `opus-restlisten-4m-klein.md` §§1, 4.2, 5 und `opus-restlisten-4m-klein-programme/tabellen.md`, m=9.
- `chatgpt-familie-4m-einheitlich.md` §§2–3 (ZB, SB, PZ, CS, RH, BLOCK); Gegenlesungsstand übernommen aus der Restliste und dem Auftrag.
- `chatgpt-4211-rest.md` §4, `chatgpt-4212-rest.md` §3, `chatgpt-4213-rest.md` §3.2 (FR-konstant, CS, RP, VZ, EXT). Für die Reichweite der Werkzeuge siehe die im Auftrag genannten Opus-Gegenlesungen.
- `chatgpt-4210-schlupf-eins.md` §§1–3 (insbesondere spezielle Anker, FR-V, ROOT-V), `chatgpt-n4-beweisfassung.md` §§3.1–3.5 (R, QS, P7, HK), `chatgpt-4210-gesaettigt.md` §3.1 (Q20, WEDGE), `chatgpt-4m-paket-a9-1.md` §4 (Q20-Transfer und intrinsische Kommutationen), `chatgpt-4m-paket-a8-3.md` §6.1 (CS/VZ), `chatgpt-4m-paket-a9-4.md` §6 und `chatgpt-4m-paket-a8-4.md` §5 (Teilkernfilter).

**Übernommen:** Die Untergrenze `n4_rank_ge_six` macht eine hypothetische Zerlegung der Länge 56 nulltermfrei. Erweitere den Konstantenkörper zum algebraischen Abschluss k und arbeite über F=k(z). Für eine Ausschlussbehauptung genügt dies über jedem Ausgangskörper. Es gelten X=F⁴, Y=F⁹, ursprüngliche lineare Pencils a_t=A_t+z C_t, b_t=B_t+z J_t und die vier Brent-Identitäten

$$W(ab)=0,\quad W(\dot a b)=I,\quad W(a\dot b)=-I,\quad W(\dot a\dot b)=0.\tag{B4}$$

Schreibe M(x,y)=a(x)b(y), R_z=(ker M)^⊥, P̄=(X⊗Y)/ker M, p(x,y)=[x⊗y]. SN: M(x,y)≠0 für beide Argumente ≠0, auch nach Körpererweiterung. Insbesondere dim p(v,Y)=9 für jede Nichtnullrichtung v, auch eine spezielle Scheibenrichtung. dim R_z=dim P̄=9+l. Der volle Rückkehrkern zu v ist D(v)={y:p(X,y)⊆p(v,Y)}; E_y^v:X→Y ist die eindeutige Rückkehr p(x,y)=p(v,E_y^v x). Für einen generischen v gilt dim D(v)=s. An speziellen v gilt dim D(v)≥s, und alle Paarsternränge sind ≤ρ. Der generische Kern D₀ ist nach QS null, wird aber in den neuen Ausschlüssen nicht benötigt.

**Übernommen:** υ=l+6−h, λ=11−l, j=9−s−ρ. Der Schlupfzerlegung SB zufolge ist in sämtlichen beauftragten Δ=1-Zuständen η₁=η₂=0; γ=dim AD^∨−dim D^∨∈{0,1}. γ=0 bezeichnet AD^∨=D^∨ (stabiler Zweig), γ=1 bezeichnet AD^∨=H^∨ (nichtstabiler Zweig). Falls R_z trotzdem konstant ist, wird der Fall zuerst separat behandelt. Kein Rückgriff auf den nicht beauftragten Δ=0-Zweig des zwölften Profils.

## 2. Vollständige Zustandstabelle

**Übernommen:** Profile aus Restliste §4.2 plus Auftragsergänzung. **Hergeleitet:** j, λ, q-Bereiche und die Ausschlüsse bzw. Restzustände in der Tabelle. Für jede Zeile gilt υ=1, Δ=1, η₁=η₂=0, vor den weiteren Tests γ∈{0,1}. q ist der Rang auf der in §3 gewählten konstanten Zweierscheibe, nicht der volle Sternrang ρ. In der Spalte q sind alle ganzzahligen Möglichkeiten aus PZ erfasst; es handelt sich nicht um Realisierbarkeitsbehauptungen.

| Nr. | (ρ,l,h,δ,s) | j | λ | q vor Ausschlüssen | Werkzeug | Ergebnis |
|---:|---|---:|---:|---|---|---|
| 1 | (5,5,10,0,4) | 0 | 6 | 5 | FR, Nullverlust | ausgeschlossen |
| 2 | (5,6,11,0,4) | 0 | 5 | 5 | FR, Nullverlust | ausgeschlossen |
| 3 | (5,7,12,1,2) | 2 | 4 | 5 | VZ + Konstanz + SV | ausgeschlossen |
| 4 | (5,7,12,1,3) | 1 | 4 | 5 | VZ + FR | ausgeschlossen |
| 5 | (6,10,15,0,3) | 0 | 1 | 5,6 | FR, RP, konstanter Träger | ausgeschlossen |
| 6 | (6,8,13,0,3) | 0 | 3 | 5,6 | FR, RP, neuer quadratischer Spann | ausgeschlossen |
| 7 | (6,9,14,0,3) | 0 | 2 | 5,6 | FR, RP, konstanter Träger | ausgeschlossen |
| 8 | (6,10,15,1,1) | 2 | 1 | 5,6 | VZ, Rangsummen | offen (q=5,6; γ=0,1) |
| 9 | (6,10,15,1,2) | 1 | 1 | 5,6 | VZ, Rangsummen, Teilkern | offen (q=5,6; γ=0,1) |
| 10 | (6,11,16,1,1) | 2 | 0 | 5,6 | Rang-eins-Scheibenlemma, VZ | offen nur q=6 (γ=0,1) |
| 11 | (6,11,16,1,2) | 1 | 0 | 5,6 | Rang-eins-Scheibenlemma, VZ | offen nur q=6 (γ=0,1) |
| 12 | (7,11,16,0,2) | 0 | 0 | 5,6,7 | CS, Nullverlust, Q-Kommutationen | offen q=5,6 (γ=0,1) und q=7 (γ=1) |

Die verbleibenden γ-Werte sind notwendige, nicht hinreichende Möglichkeiten. In Nr. 12 ist die Verwerfung eines konstanten R_z zusätzlich zu den neuen Schritten aus A9-1 §4 übernommen; dessen Gegenlesung steht am Auftragsstand noch aus. Die Ausschlüsse Nr. 1–7 und die q=5-Reduktion Nr. 10–11 brauchen A9-1 nicht.

## 3. Gemeinsame Vorbereitung: konstante Scheibe, rechte Träger

### 3.1 Konstante Fälle und Wahl der Scheibe

**Übernommen (FR/SV, 4210 Schlupf eins §2.1, 4212 §§2–3):** Ist R_z konstant, gelten 4s≤9 und 27−l<3(ρ−δ). Die Striktheit benötigt dim ker M>0, hier 27−l≥16. Die ersten sieben Profile sind damit im konstanten Fall ausgeschlossen: Nr. 1,2,4,5,6,7 durch 4s≥12>9; Nr. 3 durch 20<12 (falsch). Bei Nr. 8–11 ist 27−l∈{17,16}, während 3(ρ−δ)=15. Nr. 12 ist der Randfall der konstanten Q20-Kommutationsrechnung aus A9-1 §4: h≥18 widerspricht h=16 (übernommen, ungeprüfter Paketbaustein).

**Übernommen (CS-Z, 4213 §3.2; 4212 §3):** Sei also R_z nicht konstant. Es gibt einen konstanten linken Träger S⊂X* mit 1≤dim S≤2, so dass R_z=R^c+(R_z∩(S⊗Y*)), wobei R^c der maximale konstante Teil von R_z ist. Wähle eine konstante Zweierscheibe Z⊂S^⊥; setze S_Z=Z^⊥ (Dimension 2). Schreibe

$$G_z=R_z\cap(S_Z\otimes Y^*),\qquad G^c=R^c\cap(S_Z\otimes Y^*),\quad g=\dim G_z=l-q.$$

Es gilt R_z=R^c+G_z, R_z|_{Z⊗Y}=R^c|_{Z⊗Y} konstant. Im stabilen Zweig ist dim R^c=9+l−1, dim G^c=g−1, und es gibt eine originale Produktzeile r_*(z)=a_*(z)⊗b_*(z) mit a_*(z)∈S, so dass R_z=R^c+F r_*(z). Im nichtstabilen Zweig besteht die Variation in einem Ausnahmeblock mit linkem Träger S. Ist dim S=2, so ist dessen ganze Pencilebene konstant, und RP rechts liefert den konstanten rechten Träger B_z (siehe §4.2). Diese Struktur gilt ohne irgendeine Annahme der Konstanz des gesamten R_z.

**Übernommen (PZ, Familie §3, CS-Z mit ε=0):**

$$5\le q\le\rho,\qquad l-q\le4\rho-18.\tag{PZ9}$$

**Hergeleitet:** Für ρ=5 ist q=5. Für ρ=6 beträgt die rechte Seite 6; alle l=8,9,10,11 lassen q=5,6 zu. Für ρ=7 beträgt sie 10 und l=11 lässt q=5,6,7 zu. Im Falle g=0 ist R_z bereits konstant; bei Nr. 1 kann man also auch direkt so abbrechen.

### 3.2 Rückkehrkonstanz und Variation

**Übernommen (SLICE, DC, FR-proj, 4212 §3.1; 4211 §4.1):** Für jede konstante 0≠v∈Z sei N_v der Kern der Rückkehr innerhalb der Scheibe. Er ist konstant, dim N_v=9−q und D(v)⊆N_v. Die freie konstante Scheibenrückkehr gibt

$$Y_0\cong Z\otimes D_q,\quad \dim D_q=9-q,\quad N_v=v\otimes D_q,\quad J_0=Y_0^\perp,\quad \dim J_0=2q-9.$$

Hier ist D_q ein fester Identifikationsraum, nicht der volle Rückkehrkern D. Für q=5,6,7 betragen dim N_v=4,3,2, dim Y₀=8,6,4 und dim J₀=1,3,5. Definiere

$$B_z=\operatorname{span}\{r(x,-):r\in G_z,\ x\in X\},\qquad \bar B_z=B_z|_{Y_0}.$$

Sei D^c(v) der volle Rückkehrkern des konstanten Quotienten durch (R^c)^⊥. Da die Kontraktion von R^c an v mit derjenigen von R_z übereinstimmt und nach SN surjektiv auf Y* ist, ist seine Rückkehr E^c eindeutig und konstant. D^c(v)⊆N_v. Die Gleichungen der verbleibenden G_z haben wegen G_z(v,Y)=0 genau die Form r(x,y)=0 für alle x,r. Also

$$D(v)=D^c(v)\cap B_z^\perp,\qquad E^v|_{D(v)}=E^c|_{D(v)}.\tag{DC9}$$

Insbesondere gilt für einen konstanten Teilraum D'⊆D(v) die Konstanz der vollen Rückkehr auf D'.

**Übernommen und nachvollzogen (FR-konstant):** Ist D' konstant und ist die volle Rückkehr E^v auf D' konstant, dann ist X⊗D'→Y, x⊗y↦E_y^v x, injektiv. Für einen konstanten Tensor ζ im Kern gilt Mζ=0. Ist a_t(v)=0, folgt b_t(D')=0 aus der Rückkehrgleichung und a_t≠0. Ist die linke Zeile statisch, ist dot a_t proportional zu a_t und die gemischte Auswertung auf ζ null. Andernfalls ist b_t(y)/a_t(v) für konstantes y∈D' konstant, weil dieses Verhältnis und sein Produkt mit z durch die Rückkehrgleichung linear-polynomial sind (wähle konstante linke Argumente mit a_t-Auswertung 1 bzw. z). Aus Mζ=0 ergibt sich dann eine konstante Relation in der linken Richtung, die auch von dot a_t annulliert wird. B4 erzwingt ζ=0. Der Kern ist konstant und wird von solchen ζ aufgespannt. Insbesondere: Konstanz von D(v) ergibt 4s≤9. Dies gilt auch bei speziellen v mit Nullkoordinaten von a(v).

**Übernommen (VAR/VZ, 4211 §4.1, A8-3 §6.1):** Für jede v∈Z und x∈X ist

$$\dim\{r(x,-)|_{N_v}:r\in G_z\}\le\rho-q.\tag{VAR9}$$

Begründung: Der duale Stern ist die Kontraktion des Raums R_{v,0}={r∈R_z:r(v,-)=0}; in einer unabhängigen Scheibenrichtung w hat diese Rang q und Kern G_z. Im Schurkomplement eines Rang-q-Blocks ist der aus dem Kern in den Kokern gehende Block von Rang höchstens ρ−q (Rangtest der linearen Kombination mit dem Stern in Richtung x). Sein Bild ist genau die Einschränkung auf N_v. Dasselbe Argument liefert den lokalen Spezialfall: Wenn bei festem v alle Paarsternränge ≤q sind, dann ist B_z|_{N_v}=0, auch falls die generische ρ größer als q ist. Bei q=ρ erhält man B_z⊆J₀, weil zwei unabhängige v ihre N_v zu Y₀ aufspannen. Dann D(v)=D^c(v) konstant und G_z⊆S_Z⊗J₀. Bei g=2 dim J₀ ist G_z der ganze konstante Raum, also R_z konstant.

## 4. Musterprofile und Trägerbilanz (Nr. 1–7)

### 4.1 Nullverlust und VZ (gemeinsame Reduktion)

**Hergeleitet:** Nr. 1–2: q=5, dim N_v=4=s, D(v)=N_v konstant, also 16≤9, unmöglich. Nr. 3–4: q=5=ρ, dim J₀=1, g=7−5=2. VZ gibt G_z=S_Z⊗J₀ konstant, also R_z konstant; Nr. 3 widerspricht SV 20<12, Nr. 4 widerspricht FR 12≤9. Damit sind alle γ-Zweige der ersten vier Zeilen geschlossen. Für Nr. 5–7 bei q=6 ist dim N_v=3=s, also wieder Nullverlust und 12≤9. Es bleibt bei Nr. 5–7 nur q=5, s=3, dim N_v=4, dim J₀=1 und g=5,3,4 (in der Reihenfolge Nr. 5,6,7).

**Hergeleitet:** Falls dim S≤1, gibt es eine konstante Dreierscheibe Z₃⊂S^⊥ mit derselben Restriktionsgleichheit wie bei Z. Nach FR-V/RH hat der Rückkehrkern der Dreierscheibe Dimension ≤⌊9/3⌋=3; da er D(v) enthält und dim D(v)≥s=3, ist er exakt D(v). Er ist konstant und FR-konstant liefert 12≤9. Daher muss bei den drei verbliebenen q=5-Zweigen dim S=2 gelten. Dann Z=S^⊥, S=S_Z.

### 4.2 Nichtstabiler Zweig γ=1 (Ansatz 1 für Nr. 5–7)

**Übernommen (RP, 4212 §3.4, 4211 §4.2, gegengelesen):** Im Ausnahmeblock mit konstanter Pencilebene S bezeichne J_z den rechten Spann seiner originalen Pencils, J_c dessen konstanten Anteil. Es gibt einen Endomorphismus T von Y mit dot b_t−b_t T∈J_c auf dem Block. Der zugehörige Funktionalraum R_I⊆S⊗J_c, denn für φ∈R_I mit h^∨=φ Ŵ auf dem Block getragen gilt

$$\phi(x,y)=-\langle h^\vee,q_x\dot b(y)\rangle=-\langle h^\vee,q_x(\dot b-bT)(y)\rangle.$$

Die zweite Gleichheit folgt aus h^∨⊥P. Alle originalen Produktzeilen des Blocks liegen in G_z (ihre linken Pencils liegen in S). Somit J_c⊆B_z. Weil G_z=G^c+R_I, ist B_z genau die Summe des konstanten rechten Trägers von G^c und J_c. Beide Inklusionen sind dadurch gedeckt.

**Hergeleitet:** B_z ist konstant. Nach DC9 sind D(v) und die volle Rückkehr konstant. Für alle drei Profile folgt 12≤9, unabhängig von g. Kein Schärfevergleich der Trägerbilanz nötig. Damit ist γ=1 für Nr. 5–7 erledigt.

### 4.3 Stabiler Zweig γ=0: konstanter rechter Träger (Ansatz 2 für Nr. 5 und 7)

**Hergeleitet (neuer kurzer Schärfeersatz):** Bezeichne mit B_c den konstanten rechten Träger von G^c. Dann G^c⊆S_Z⊗B_c und dim G^c=g−1. Weil dim N_v=4 und dim D(v)≥3, hat B_z|_{N_v} Rang höchstens eins, für jedes v. Ist g≥4, dann

$$\dim G^c=g-1\ge3>2\dim J_0=2.$$

Also B_c⊄J₀. Für wenigstens eine konstante Richtung v∈Z ist B_c|_{N_v}≠0, denn zwei solche N_v spannen Y₀. Da B_c⊆B_z und die Einschränkung von B_z Rang ≤1 hat, gilt bei diesem v

$$ B_z|_{N_v}=B_c|_{N_v}.$$

Die rechte Seite ist konstant. Mit DC9 folgt D(v)=D^c(v)∩B_c^⊥ konstant. FR-konstant widerspricht 12≤9. Konkret: Nr. 5 hat g=5, dim G^c=4; Nr. 7 hat g=4, dim G^c=3. Das Argument benötigt weder den scharfen EXT-Schritt noch die Konstanz des ganzen B_z. Es ist auch bei g=4 und nicht scharfer alter Trägerbilanz gültig. Nr. 5 und 7 sind vollständig ausgeschlossen.

**Offen nach diesem Teil:** Bei Nr. 6, g=3, ist dim G^c=2 und B_c⊆J₀ möglich. Hier endet der bloße Schärfeersatz; der folgende Abschnitt ist der neue stabile Ansatz für Nr. 6.

## 5. Nr. 6: (6,8,13,0,3), γ=0, q=5 (Ansatz 2)

### 5.1 Zwei konstante volle Rückkehrkerne an einem speziellen Anker

**Hergeleitet:** Sei R^+=span_k aller konstanten Koeffizientenvektoren eines polynomialen Erzeugersystems von R_z (äquivalent der kleinste konstante Raum, der R_z enthält, mit anschließender Skalarerweiterung nach F). Im stabilen Zweig ist R_z=R^c+F r_*(z), r_*=a_*(z)⊗b_*(z). Daher

$$\dim R^+\le \dim R^c+3=(9+l-1)+3=9+l+2.\tag{HULL}$$

Für Nr. 6 ist dies 19. Diese obere Schranke verwendet wesentlich die **eine originale** Produktzeile als Ergänzung und deren Polynomgrad höchstens zwei.

Fixiere eine konstante Richtung v∈Z. DC9 und das stabile CS geben D(v)=D^c(v)∩ker b_*(z), weil die Ergänzungszeile an v null ist. Wenn D(v) konstant ist, folgt 12≤9, also darf dies nicht eintreten. Da D^c(v) konstant ist, dim D(v)≥3 und dim D^c(v)≤dim N_v=4, muss D^c(v)=N_v (Dimension 4) gelten: bei dim D^c(v)=3 wäre D(v) gleich D^c(v). Auf N_v schreiben wir b_*(z)=B_*+zJ_*.

$$D' := N_v\cap\ker B_*\cap\ker J_*$$

ist konstant und hat Dimension mindestens zwei. Es liegt in D(v) für jedes z. Die volle Rückkehr auf D' ist die konstante E^c aus DC9. Nach FR-konstant ist dim D'≤2, also exakt 2. Damit sind zwei konstante volle Rückkehrkerne an einer speziellen Richtung gewonnen. Das allein erlaubt noch **nicht** die Anwendung von Q20; a_t(v) kann identisch null sein.

### 5.2 Transportlemma: spezielle Richtung → generischer Anker

**Hergeleitet:** Allgemein seien m=9, j=0, also s=9−ρ. Sei v eine konstante Scheibenrichtung, D'⊆D(v) ein konstanter Teilraum mit konstanter voller Rückkehr. Angenommen, für generisches x hat der Paarstern zu (v,x) Rang ρ. Wähle solch ein x konstant, zusätzlich mit allen a_t(x)≠0. Eine solche Wahl existiert, da k unendlich ist und die endliche Menge offener Rang- und Nichtnullbedingungen über F auf k⁴ erfüllbar ist (ein nichtnull Polynom über F kann nicht auf ganz k⁴ verschwinden).

Aus der Rückkehrgleichung folgt E_y^v x∈ker F_v^x, wobei F_v^x(y')=[p(v,y')] modulo p(x,Y). Dieser Kern hat Dimension 9−ρ=s und enthält D(x), dessen Dimension ≥s ist. Daher ker F_v^x=D(x). Insbesondere liegt der konstante Raum D''=E^v_x(D') in D(x) und hat dieselbe Dimension wie D' (Injektivität folgt aus SN). Für jedes y∈D' und u∈X gilt sogar

$$ E^{x}_{E_y^v x}(u)=E_y^v u.\tag{TR}$$

Zum Beweis auf allen Koordinaten t mit a_t(v)≠0: Die ursprüngliche Rückkehr an v liefert b_t(E_y^v x)=a_t(x)b_t(y)/a_t(v). Die Rückkehr an x liefert folglich

$$b_t(E^{x}_{E_y^v x}(u))=a_t(u)b_t(y)/a_t(v)=b_t(E_y^v u).$$

Die rechten Zeilen b_t mit a_t(v)≠0 bilden eine injektive Auswertung auf Y: Wer auf ihnen null ist, wird von M(v,-) annulliert, gegen SN. Daher gilt TR in Y, auch wenn am alten Anker v einzelne a_t(v) identisch null waren. Weil E^v auf D' konstant ist, ist die volle Rückkehr an x auf D'' konstant. Nun ist der Anker x generisch und seine linke Auswertung koordinatenweise invertierbar. Der Transport benutzt keine Konstanz von R_z und keine unzulässige Division durch die Nullkoordinaten des alten Ankers.

**Hergeleitet (Anwendbarkeit in Nr. 6):** Wenn zu unserem festen v jeder Paarstern Rang ≤5 hätte, ergäbe der lokale VAR9-Schluss B_z|_{N_v}=0. Dann wäre D(v)=D^c(v) konstant und FR gäbe 12≤9. Also hat bei festem v eine offene Menge x den maximalen Rang 6. Mit j=0, s=3 gelten die Voraussetzungen des Transportlemmas. Es liefert einen konstanten zweidimensionalen Teilraum D'' des vollen Kerns zu einem generischen konstanten Anker x₀ mit konstanter voller Rückkehr E. Wir nennen diesen Teilraum für den Rest des Abschnitts C (nicht C_t).

### 5.3 Konstanter quadratischer Spann (Q20-hull)

**Hergeleitet (neues Lemma aus Q20):** Sei C ein konstanter zweidimensionaler Teilraum des vollen Rückkehrkerns an einem generischen konstanten Anker x₀ mit a_t(x₀)≠0 für alle t, und E die auf C konstante volle Rückkehr. Dann gilt unabhängig von Konstanz des gesamten R_z:

$$\boxed{\dim R^+\ge20.}\tag{Q20-hull}$$

Wichtig: Behauptet wird hier nur das Nichtvorhandensein einer *konstanten* Quadrikenrelation, nicht die Injektivität der quadratischen Auswertung über F. Diese Unterscheidung ist wesentlich.

**Beweis (hergeleitet, mit den Eingängen B4, R und WEDGE aus 4210 gesättigt §3.1):** FR-konstant liefert die Injektivität E:X⊗C→Y. Schreibe μ_y=b(y)/a(x₀). Dann b(E_y x)=μ_y a(x), also ist die Produktauswertung Q:Sym²X⊗C→F⁵⁶ symmetrisch. Wähle konstante Basen und lifte jedes Monom xx'⊗y zu x⊗E_y x' in X⊗Y. Diese Liftabbildung ist konstant. Eine konstante Relation, welche von R^+ annulliert wird, ist deshalb eine konstante Relation in Q.

An jeder projektiv bewegten linken Zeile ist μ_{y,t} für konstantes y konstant: μ_{y,t} und zμ_{y,t} sind linear-polynomial durch die Rückkehrgleichung. Sei γ_t(y) diese konstante Form auf C. An statischen Zeilen schreibe a_t(z)=u_t(z)p_t mit konstantem p_t. Angenommen, eine konstante Relation ∑_{i≤j} e_i e_j⊗y_{ij} werde von Q annulliert. An bewegten Zeilen verschwinden die μ-Ableitungen; an statischen Zeilen dividiere die Relation durch u_t² und differenziere die so entstandene Relation mit konstanten p_t und y_{ij}. Damit gilt an allen Zeilen auch die Nullrelation mit dot μ statt μ. Die polare Identität (R) aus der Beweisfassung §3.1, direkt aus B4, gibt

$$\sum_{i\le j}(e_i\otimes E_{y_{ij}}e_j+e_j\otimes E_{y_{ij}}e_i)=0.$$

Injektivität von E und Koeffizientenvergleich liefern y_{ij}=0 für i<j sowie 2y_{ii}=0. In Charakteristik ≠2 ist man fertig. Die Argumentation hat die Konstanz der Relation benutzt, nicht die Konstanz von ker Q.

In Charakteristik 2 verbleibt bezüglich einer konstanten Basis c₁,c₂ von C (und algebraisch abgeschlossenem k) eine reine Quadratrelation w₁²⊗c₁+w₂²⊗c₂ mit w₁,w₂ konstant. Die Abbildung Λ²X⊗C→ker M, (x∧x')⊗y↦x⊗E_y x'−x'⊗E_y x, ist wegen E injektiv. Die gemischten Formen C_t⊗B_t spannen auf diesem Raum den gesamten Dualraum nach W(CB)=I. Auf statischen linken Zeilen verschwinden ihre Einschränkungen (dort sind die rechten Rückkehrauswertungen proportional zur statischen linken Form), auf bewegten sind sie (C_t∧A_t)⊗γ_t. Somit spannen letztere den ganzen Dualraum (WEDGE). Die reine Quadratrelation gilt als Polynomidentität auf jeder bewegten Zeile:

$$\gamma_t(c_1)a_t(z)(w_1)^2+\gamma_t(c_2)a_t(z)(w_2)^2=0.$$

Sind w₁,w₂ unabhängig, müssen für jedes t mit γ_t≠0 die beiden linearen Polynome proportional sein oder eines null sein. Dann annulliert jedes WEDGE-Funktional (w₁∧w₂)⊗c₁, Widerspruch. Sind sie abhängig und nicht beide null, schreibe w_i=α_i w, d=α₁²c₁+α₂²c₂≠0. Wo γ_t(d)≠0, gilt a_t(z)(w)=0, also annulliert jedes WEDGE-Funktional (w∧u)⊗d für u unabhängig von w. Wieder Widerspruch. Daher ist auch in Charakteristik 2 keine nichtnull konstante Relation möglich.

Folglich ist die konstante Abbildung Sym²X_k⊗C_k→(R^+)^* mittels der konstanten Lifts injektiv. Ihre Quelldimension ist 10·2=20. Das beweist Q20-hull. □

**Hergeleitet (Ausschluss Nr. 6):** HULL liefert dim R^+≤19, Q20-hull liefert dim R^+≥20. Widerspruch. Zusammen mit §4 fällt Nr. 6 vollständig. Der Hebel ist nicht ein Transfer von Q20-Injektivität über F auf bewegte Räume, sondern der konstante Spann und die echte Rückkehr nach Ankertransport.

## 6. Nr. 8–11: vier δ=1-Profile (ein Scheibenansatz, danach Teilkernprüfung)

### 6.1 Rang-eins-Scheibenlemma für q=5, ρ=6, g≥5

**Hergeleitet:** Setze Q=D_q, dim Q=4, und identifiziere Y₀=Z⊗Q wie in §3.2. Für jede konstante Richtung v∈Z sei G_v das Bild von G_z bei Einschränkung auf X⊗N_v; wir fassen es als Teilraum von S_Z⊗Q* auf. Nach VAR9 hat die Kontraktion von G_v an jeder linken Richtung x Rang höchstens ρ−q=1.

Ein elementarer Rang-eins-Befund: Ein Raum H⊆S_Z⊗Q*, dim S_Z=2, mit dieser Eigenschaft hat Dimension höchstens zwei; wenn seine Dimension zwei ist, hat er die Form S_Z⊗T mit T einer Geraden in Q*. Beweis: Kontrahiere an einer Basis des zweidimensionalen linken Dualraums. Beide Bildräume haben Dimension ≤1. Wenn beide nichtnull und verschieden sind, müssen die beiden Auswertungsabbildungen auf H proportionale Koeffizientenfunktionale besitzen, da sonst ihre Summe Rang zwei hätte. Ihre gemeinsame Abbildung ist injektiv auf H, also wäre dim H≤1. Andernfalls liegt H in S_Z⊗T, Dimension ≤2; bei Gleichheit ist es der ganze Raum. Dieser Beweis gilt auch bei char 2.

Sei C₀ die Einschränkung von G_z auf X⊗Y₀; ihr Kern liegt in S_Z⊗J₀, Dimension höchstens 2. Daher dim C₀≥g−2. Zwei unabhängige Richtungen v,w bestimmen C₀ durch die gemeinsamen Einschränkungen auf N_v,N_w. Bei g≥5 ist dim C₀≥3. Für generisches v muss folglich dim G_v=2 gelten, denn sonst würden zwei generische unabhängige Richtungen dim C₀≤2 erzwingen. Es gilt also G_v=S_Z⊗T_v mit T_v einer Geraden in Q*.

Wähle generische unabhängige konstante v,w. Sind T_v,T_w verschieden, so ist die Auswertung von C₀ an v+w injektiv: Die beiden Komponenten liegen in S_Z⊗T_v bzw. S_Z⊗T_w und können sich in ihrer Summe nur dann aufheben, wenn beide null sind. Das folgt direkt aus Y₀=Z⊗Q und der Identifikation N_v=v⊗Q. Es ergäbe sich dim G_{v+w}≥3, gegen den Rang-eins-Befund. Also T_v=T_w=T. Nun liegt C₀ in S_Z⊗Z*⊗T, und damit

$$G_z\subseteq S_Z\otimes J(T),\qquad J(T)=\{b\in Y^*:b|_{Y_0}\in Z^*\otimes T\},\qquad \dim J(T)=1+2=3.\tag{G6}
$$

Bei g=5 oder 6 hat der rechte Träger B_z Dimension mindestens ⌈g/2⌉=3, daher B_z=J(T). Bei g=6 gilt sogar G_z=S_Z⊗B_z.

### 6.2 Anwendung auf l=11: q=5 fällt vollständig

**Hergeleitet:** Für Nr. 10–11 sind l=11, g=6 bei q=5. Somit G_z=S_Z⊗B_z mit B_z=J(T_z), wie in G6. Wir zeigen, dass dieser Raum in beiden γ-Zweigen konstant ist.

- γ=0: dim G^c=g−1=5. Wenn T_z nicht konstant ist, sind T_z,T_w für unabhängige Transzendente z,w verschieden (sonst wäre die reduzierte Zeilenstufenform über k(z) und k(w) dieselbe, also über k definiert). Nach gemeinsamer Skalarerweiterung folgt B_z∩B_w=J₀ und G^c⊆S_Z⊗J₀, also 5≤2, Widerspruch. Daher T_z und B_z konstant.
- γ=1, dim S=2: RP aus §4.2 liefert B_z konstant, unabhängig von s; hier ist wieder Z=S^⊥.
- γ=1, dim S≤1: Der variable Teil von R_z liegt in S⊗Y*. Weil Z⊂S^⊥, gilt G_z=G^c+R_I mit R_I⊆S⊗Y*. Wähle eine konstante x∈S^⊥\Z. Die Kontraktion von G_z an x stimmt mit der von G^c überein, ist also konstant. Wegen G_z=S_Z⊗B_z und x∉Z ist diese Kontraktion aber ganz B_z. Folglich ist auch hier B_z konstant.

In allen Zweigen wird G_z=S_Z⊗B_z konstant, also R_z=R^c+G_z konstant. SV verlangt 27−11=16<3(6−1)=15, Widerspruch. Damit ist q=5 für beide Zeilen ausgeschlossen. Kein Gebrauch von FR mit 4s>9.

### 6.3 Die übrigen Scheibenzustände und der Teilkerntest

**Hergeleitet:** Bei Nr. 8–9 (l=10, q=5, g=5) gibt G6 denselben rechten Träger B_z=J(T_z) von Dimension 3, jedoch ist G_z nur eine Hyperebene im sechsdimensionalen Raum S_Z⊗B_z. Im stabilen Zweig erzwingt die Konstanz von G^c der Dimension 4 wieder T_z konstant (4>2); im nichtstabilen Zweig mit dim S=2 liefert RP dies ebenfalls. Bei dim S=1 ist die Kontraktion in einer Richtung x∈S^⊥\Z konstant und hat Rang mindestens zwei, aber die Surjektivität auf B_z ist nicht gesichert. Deshalb wird hier für diesen Zweig keine Konstanz von B_z behauptet. Selbst bei konstantem B_z kann die Hyperebene G_z variieren. DC9 liefert im Falle eines konstanten B_z zwar einen konstanten v-Rückkehrkern, doch 4s=4 bzw. 8 widerspricht nicht 9. Also bleibt q=5 für Nr. 8–9 offen.

Bei q=6 (alle Nr. 8–11) ist q=ρ und VZ liefert B_z⊆J₀ mit dim J₀=3. Die Räume G_z haben Dimension g=4 bzw. 5 in S_Z⊗J₀ von Dimension 6. Die volle Rückkehr auf D(v) ist konstant, aber 4s≤9 und g<6; weder FR noch die Gleichheitsfassung von VZ schließt diese Fälle aus. Ein Aufstieg zu einem generischen Anker nach §5.2 ist hier nicht zulässig: j ist 1 oder 2, nicht null, also muss der Paarsternkern nicht der volle Rückkehrkern sein.

**Übernommen (A9-4 §6, A8-4 §5, noch ungeprüfte Paketbausteine):** Als zweiter Ansatz ist der Teilkernfilter RK+ anzuwenden. Sei t die Kodimension des gemeinsamen Sternkerns modulo I₁, q₀=l−ρ, e=2t−q₀. Es gelten q₀≤2t und h≥2ρ+δ+t. Die Teilkernschranke verlangt m−t≥s−e+5, sofern s−e≥2.

**Hergeleitet:** Bei l=10 ist q₀=4, h=15, ρ=6, δ=1. Daher t=2, e=0, m−t=7. Für s=2 ergibt sich genau 7≥7; für s=1 ist die Voraussetzung s−e≥2 falsch. Bei l=11 ist q₀=5, h=16, also t=3, e=1, m−t=6. Für s=1,2 gilt s−e≤1, die Voraussetzung ist wieder falsch. Der Teilkernfilter streicht keinen weiteren Zustand. Insbesondere wäre es unzulässig, P7 in diesen Fällen auf einen eindimensionalen Teilkern anzuwenden.

**Offen:** Nr. 8–9: q=5 oder 6, beide γ. Nr. 10–11: q=6, beide γ. Abbruch nach den zwei benannten Ansätzen (Scheibenrang/-träger, Teilkern). Keine Realisierbarkeitsbehauptung.

## 7. Ergänztes Profil Nr. 12: (7,11,16,0,2)

### 7.1 Scheibenangriff: q=7 und Transport

**Hergeleitet:** υ=1, λ=0, Δ=1, η₁=η₂=0; q∈{5,6,7}. Für q=5,6 beträgt g=6 bzw. 5, dim N_v=4 bzw. 3, dim J₀=1 bzw. 3, und ρ−q=2 bzw. 1. Die Konstanz des ganzen R_z ist wie in §3.1 ausgeschlossen (übernommener A9-1-Baustein). FR allein gibt hier keinen Widerspruch, da s=2 und 4s=8≤9. Bei q=5,6 schließt keiner der oben bewiesenen Trägerhebel das Profil aus: Im Unterschied zu §6.2 ist bei q=5 der VAR-Rang 2, bei q=6 der Raum S_Z⊗J₀ sechsdimensional und g=5, nicht 6.

Bei q=7=ρ gilt D(v)=N_v (Dimension 2). Die volle Rückkehr ist konstant nach DC9. Da schon der Paarstern zwischen zwei unabhängigen Richtungen aus Z Rang 7 hat, hat bei festem v auch der generische Paarstern Rang 7. Wegen j=0 ist der Transport §5.2 anwendbar; er ergibt einen generischen konstanten Anker mit invertierbaren linken Koordinaten und konstantem vollem Rückkehrkern C der Dimension 2 samt konstanter E. Insbesondere ist E:X⊗C→Y injektiv, Y_*=E(X⊗C) hat Dimension 8, und Q20-hull gilt. Wir dürfen noch nicht schließen, dass Q über F injektiv ist.

### 7.2 Zweiter Ansatz: tatsächlicher quadratischer Rang und Kommutationen, q=7, γ=0

**Hergeleitet:** Im stabilen Zweig ist R_z=R^c+F r_*(z). Betrachte die tatsächliche symmetrische Abbildung

$$Q_D:\operatorname{Sym}^2 X\otimes C\longrightarrow\bar P,\quad xx'\otimes y\longmapsto p(x,E_y x').$$

Sei P_D ihr Bild, K_Q ihr Kern und d=dim P_D. Der konstante Spann des Dualraums ihrer Auswertungen hat Dimension 20 nach dem Beweis von Q20-hull (§5.3). Die Restriktionen der konstanten Formen R^c auf die konstanten quadratischen Lifts bilden einen konstanten Raum L_c. Der übrige Teil ist genau die Restriktion der einen polynomialen Produktzeile r_* vom Grad ≤2. Deren Koeffizienten können über L_c höchstens drei Dimensionen beitragen; der Rang über F ist entweder dim L_c+1 oder dim L_c. Im zweiten Fall liegt die ganze polynomial abhängige Zeile in dem konstanten Raum L_c, folglich auch alle ihre Koeffizienten, und d=20. Im ersten Fall kann die Dimension des konstanten Spanns höchstens d+2 sein. Daher

$$18\le d\le20,\qquad \dim K_Q=20-d\in\{0,1,2\}.\tag{Qrange}$$

**Übernommen (intrinsische Kommutationsdimension, 4210 gesättigt §1 und A9-1 §4.2):** Sei

$$\mathscr C=\operatorname{span}\{x\otimes p(x',y)-x'\otimes p(x,y):x,x'\in X,y\in Y\}\subseteq X\otimes\bar P.$$

Es gilt dim 𝒞=3m+h=27+16=43. Die Paare mit der Einheitsrichtung liefern 27 Dimensionen, die übrigen modulo diesem Raum den Koszul-Rang h; der mögliche Projektionskern auf der Einheitskomponente ist null wegen der Multiplikation in der normierten Koordinatenalgebra. Der Schluss gilt unabhängig von Konstanz des Dualraums.

**Hergeleitet:** Schreibe V₂=Sym² X⊗C, V₃=Sym³ X⊗C und Θ:X⊗V₂→V₃ für die symmetrische Multiplikation. Die Dimensionen sind 80 und 40, Θ ist surjektiv. Ihr Kern hat Dimension 40 und wird von den Kommutationen x⊗(x'w⊗y)−x'⊗(xw⊗y) erzeugt (monomweise Differenz aller Zerlegungen desselben kubischen Monoms, auch char 2). Da die Rückkehr auf C symmetrisch ist, gilt für den Kommutationsraum 𝒞_* mit rechten Argumenten in Y_* genau

$$\mathscr C_*=(1\otimes Q_D)(\ker\Theta),\qquad
\dim\mathscr C_*=40-\dim(\ker\Theta\cap(X\otimes K_Q)).\tag{C*}$$

Wähle y_e∉Y_* (dim Y/Y_*=1). Da Y_*+Fy_e=Y und P_D=p(X,Y_*), ist die lineare Abbildung U_e:X→P̄/P_D, x↦p(x,y_e) mod P_D, surjektiv. Im Quotienten X⊗(P̄/P_D) wird das Bild von 𝒞 durch

$$x\wedge x'\mapsto x\otimes U_e(x')-x'\otimes U_e(x)$$

erzeugt. Für eine surjektive U_e vom Rang e_0=20−d hat diese Abbildung Kern Λ²ker U_e und Rang 6−(4−e_0)(3−e_0)/2. Das folgt durch eine an ker U_e angepasste Basis; die Koeffizienten der Bivektoren mit mindestens einem Index außerhalb des Kerns müssen sämtlich null sein. Gilt auch in char 2.

**Fall d=18 (hergeleitet):** K_Q hat Dimension zwei. Für eine Basis Q₁,Q₂ von K_Q ist der Raum linearer Syzygien ℓ₁Q₁+ℓ₂Q₂=0 von Dimension höchstens eins. Denn bei einer nichtnull Syzygie müssen die linearen ℓ_i unabhängig sein, sonst wären Q₁,Q₂ abhängig. Komponentenweises Kürzen der teilerfremden ℓ_i im freien Polynommodul ergibt Q₁=ℓ₂ L, Q₂=−ℓ₁ L mit einem nichtnull linearen L∈X⊗C. Jede weitere lineare Syzygie ist dann ein skalares Vielfaches der ersten, weil mindestens eine Komponente von L nichtnull ist und die Polynomalgebra nullteilerfrei ist. Also ist nach C* dim 𝒞_*≥39. Da e_0=2, liefert die äußere Richtung im Quotienten Rang 5; folglich dim 𝒞≥39+5=44>43. Widerspruch.

**Fall d=19 (hergeleitet):** K_Q=FQ₀ ist eindimensional, Q₀≠0. Die Multiplikation X⊗K_Q→V₃ ist injektiv, also dim 𝒞_*=40. Jetzt ist e_0=1, äußere Quotientenkommutationen haben Rang 3. Weil dim 𝒞=43, muss der Kern der Projektion 𝒞→X⊗(P̄/P_D) genau 𝒞_* sein. Sei H=ker U_e (Dimension 3), x₁,x₂,x₃ eine Basis davon. Für x_i∈H können wir p(x_i,y_e) durch Q_i∈V₂ liften. Die Kommutationen für x_i,x_j liegen nach dem Kernschluss in 𝒞_*. Nach C* ist dann

$$x_i Q_j-x_j Q_i=\ell_{ij}Q_0\quad (i<j)$$

in V₃, mit linearen Formen ℓ_{ij}∈X. Erklärung: Der Lift x_i⊗Q_j−x_j⊗Q_i liegt in ker Θ+(X⊗K_Q); Anwenden von Θ gibt genau die Gleichung. Die Dreifachidentität und Q₀≠0 im freien Polynommodul liefern

$$x_1\ell_{23}-x_2\ell_{13}+x_3\ell_{12}=0.$$

Für drei unabhängige lineare Polynome und lineare ℓ_{ij} folgt ℓ_{ij}=x_i c_j−x_j c_i mit Skalaren c_i: Ergänze x₁,x₂,x₃ zu einer Basis; die Koeffizienten des vierten Basisvektors in allen ℓ_{ij} sind null; die quadratischen Koeffizienten zwingen ℓ₁₂ in span(x₁,x₂), ℓ₁₃ in span(x₁,x₃), ℓ₂₃ in span(x₂,x₃), und die drei verbleibenden Kreuzkoeffizienten geben die behauptete Darstellung. Dies ist nur Koeffizientenvergleich, nicht Division durch 2.

Ersetze Q_i durch Q'_i=Q_i−c_i Q₀ (gleicher Lift in P_D). Nun gilt x_i Q'_j=x_j Q'_i. Teilerfremdheit der unabhängigen x_i ergibt komponentenweise Q'_i=x_i L mit demselben L∈X⊗C. Mit y_*=E(L)∈Y_* folgt p(x_i,y_e)=p(x_i,y_*). Also p(x_i,y_e−y_*)=0, gegen SN und y_e∉Y_*. Widerspruch.

**Fall d=20 (hergeleitet, A9-1 §4.2 neu angewandt):** P_D=P̄ und Q_D injektiv, dim 𝒞_*=40. Identifiziere Q(x)=Q_D^{-1}(p(x,y_e))∈V₂. Im Quotienten durch 𝒞_* sind die äußeren Kommutationen die Bilder von

$$\Lambda^2 X\to V_3,\quad x\wedge x'\mapsto xQ(x')-x'Q(x).$$

Ihr Kern darf keinen nichtnull zerlegbaren Bivektor enthalten, auch nach Erweiterung zum algebraischen Abschluss von F: Für unabhängige x,x' mit xQ(x')=x'Q(x) liefert Kürzen Q(x)=xL, Q(x')=x'L, L∈X⊗C, und SN wird wie im vorigen Fall verletzt. Jeder mindestens zweidimensionale Unterraum von Λ²X über einem algebraisch abgeschlossenen Körper enthält einen solchen Bivektor, denn das Pfaff-Kriterium p₁₂p₃₄−p₁₃p₂₄+p₁₄p₂₃=0 definiert die zerlegbaren Bivektoren und eine homogene Quadrik hat auf jeder projektiven Geraden eine Nullstelle. Dieses Kriterium gilt auch in char 2. Somit ist der Kern höchstens eindimensional, der Rang mindestens 5. Folglich dim 𝒞≥40+5=45>43. Widerspruch.

**Hergeleitet:** Alle drei Werte in Qrange fallen. Im stabilen Zweig bei q=7 ist Nr. 12 also ausgeschlossen. Der Kommutationsangriff vermeidet die Annahme der vollständigen Injektivität von Q_D über F. Im nichtstabilen Zweig bei q=7 ist zwar derselbe konstante Kern C samt Q20-hull gewonnen, die untere Schranke d≥18 ist aber aus der vorliegenden Ausnahmeblockstruktur nicht gesichert. Die drei Ausschlussfälle d=18,19,20 selbst brauchen keine Stabilität; folglich bleibt hier nur d≤17 (bei q=7, γ=1). Es wird keine solche Ranglage als realisierbar behauptet.

**Offen:** Bei q=5,6 in beiden γ-Zweigen reicht der Scheibenangriff nicht; eine konstante zweidimensionale generische Rückkehr wurde dort nicht allgemein gewonnen. Bei q=7 bleibt γ=1 mit dim Q_D≤17. Abbruch nach Scheiben-/Transportangriff und Kommutationsangriff. Insbesondere wird Q20-hull nicht stillschweigend mit Q20 verwechselt.

## 8. Restzustände, Abbruch und Prüfpflicht

**Hergeleitet (Zusammenfassung):**

| Profil | Noch nicht ausgeschlossene notwendige Zustände (Δ=1) | Zusätzliche Einschränkung |
|---|---|---|
| (6,10,15,1,1) | q=5,6; γ=0,1 | q=5: B_z=J(T), dim B_z=3; q=6: B_z⊆J₀, dim J₀=3 |
| (6,10,15,1,2) | q=5,6; γ=0,1 | wie oben; t=2, P7 auf dem Teilkern ist nur scharf |
| (6,11,16,1,1) | q=6; γ=0,1 | G_z⊆S_Z⊗J₀, Dimension 5 in Dimension 6 |
| (6,11,16,1,2) | q=6; γ=0,1 | wie oben; t=3, e=1 |
| (7,11,16,0,2) | q=5,6; γ=0,1; oder q=7, γ=1 | q=7: konstanter generischer Zweikern; tatsächlicher quadratischer Rang ≤17 |

**Offen / unabhängige Gegenlesung besonders erwünscht:**

1. §4.3: Die Rang-eins-Einschränkung auf N_v folgt aus DC9 und dim D(v)≥3; der konstante Anteil von G_z hat bei γ=0 genau g−1 Dimensionen. Die Konstanz eines eingeschränkten Trägers genügt, nicht diejenige von ganz B_z.
2. §5.2: Transport nur unter j=0 und nach gesichertem maximalen Paarsternrang bei festem v. In Nr. 6 wird dieser Rang über den lokalen VAR9-Schluss nachgewiesen; keine implizite Annahme der Generizität von Z im vollen X. Die rechte Auswertung auf den nichtverschwindenden a_t(v)-Koordinaten ist injektiv nach SN.
3. §5.3: Der Q20-Beweis wird nur auf konstante Relationen angewandt. WEDGE auf einem echten konstanten Rückkehrraum, insbesondere char 2; keine volle Q-Injektivität bei bewegtem R_z. HULL zählt bei γ=0 die drei konstanten Koeffizienten der einen originalen Produktzeile.
4. §6: Rang-eins-Kontraktionen bei q=5; die Scheibenidentifikation N_v=v⊗D_q ist für alle Richtungen dieselbe. Das Argument unterscheidet den tatsächlichen linken Träger S von S_Z. Bei g=5 bleibt die Hyperebene ausdrücklich offen.
5. §7: Die Formeln C* und Qrange, besonders die beiden Fälle mit einem bzw. zwei quadratischen Relationen. Der d=19-Schluss benutzt drei unabhängige lineare Polynome und die exakte Kommutationsdimension; der d=18-Schluss zählt lineare Syzygien, nicht nur den Rang des quadratischen Quotienten. Die drei d-Fälle brauchen den Beweis von Q20-hull nur für die stabile Ranguntergrenze, nicht für ihre algebraischen Endwidersprüche.

**Offen:** Keine erneute Prüfung der Vollständigkeit des ursprünglichen Opus-Filters. Die Paketberichte A9-1/A8-3/A9-4/A8-4 waren zum Auftragsstand noch ungeprüft; ihre Verwendung wurde in den jeweiligen Abschnitten angegeben. Die neuen Schlussfolgerungen beruhen auf Prosa, nicht auf einer Rechnersuche oder Lean-Formalisation. Insbesondere steht die globale Untergrenze R_K(⟨4,2,9⟩)≥57 nicht fest.

**Abbruch:** Höchstens zwei Angriffsrichtungen pro Profil wie bezeichnet; gemeinsame Zustandsreduktionen sind Teil der jeweiligen Angriffe. Keine weitere Suche nach Verfahren, keine Ausweitung auf andere Pakete. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung, kein Statuswechsel.
