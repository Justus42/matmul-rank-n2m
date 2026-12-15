Außerhalb der Stufen, ungeprüft, kein Status.

# Paket A8-2: Schlupf eins für ⟨4,2,8⟩ bei Länge 50

## 0. Ergebnis

**hergeleitet (relativ zu den unten angegebenen Eingängen).** Von den 18 zugewiesenen Zuständen (13 ursprüngliche und fünf nachträglich ergänzte) schließe ich **11 vollständig aus**. Darunter sind die sieben Musterprofile und vier der sechs ursprünglich als neu bezeichneten Profile. Bei den übrigen sieben bleiben echte Restlagen; insbesondere behaupte ich keinen Ausschluss von Paket A8-2 als Ganzem.

Zwei neue, charakteristikfreie Hilfsargumente sind für die kleinen Zahlen nützlich:

- **(HH)** Wurzel-Starrheit und Q20 lassen sich auf die *konstante Hülle* des Produktdualraums anwenden. Für m=8, Hüllenzuwachs e und Hüllensternrang ρ⁺ gilt: Ist 8+l+e<20, dann ρ⁺≥7 und folglich ρ+e≥7. Hier wird weder Konstanz von R_z noch Gleichheit des Hüllenquotienten mit der tatsächlichen Produktauswertung unterstellt.
- **(QZ)** Bei einer zweidimensionalen konstanten vollen Rückkehr reicht eine konstante linke Scheibe, deren vollständig annullierte Originalzeilen auch rechts auf dem Scheibenrückkehrbild verschwinden, für quadratische Injektivität *auf den Monomen mit einem Faktor in der Scheibe*. Für eine Zweierscheibe bedeutet das Rang mindestens 14, also q≥6. Anders als ein unmittelbarer Einsatz von Q20 berücksichtigt der Beweis die Originalzeilen mit a_t(v)=0.

**offen.** Beide Erweiterungen und die neuen kleinen Trägerargumente bedürfen einer unabhängigen Gegenlesung. Keine Lean-Formalisierung, kein neuer Rangwert. Die nachfolgende Restliste sind notwendige Bedingungen nach den zwei Angriffen, keine Behauptung, dass auch nur eines der verbleibenden Profile realisierbar ist.

## 1. Lesestand und Eingänge

**übernommen (GitHub).** Lesestand `main`: [`7f042ee96fe7b7abbc955083cd24de815fd45259`](https://github.com/Justus42/matmul-rank-n2m/commit/7f042ee96fe7b7abbc955083cd24de815fd45259), Merge #1315 („Ablage Paket A9-1, Paketauftrag ergänzt“), abgefragt am 15.12.2026. Auftrag an diesem Commit nochmals gelesen; Blob `fa580f1989e4014bd3eec012ea7faf40c13cd6ee`. Nur lesende Zugriffe.

Alle folgenden Dateinamen beziehen sich auf `erkundung/n2n/` an diesem Commit. Gelesen wurden insbesondere:

- [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/auftrag-chatgpt-4m-pakete.md), vollständig; [Restliste](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/opus-restlisten-4m-klein.md) §4.1 und [Tabellen](https://github.com/Justus42/matmul-rank-n2m/blob/7f042ee96fe7b7abbc955083cd24de815fd45259/erkundung/n2n/opus-restlisten-4m-klein-programme/tabellen.md), m=8. Vollständigkeit des Filters übernommen, nicht neu bewiesen.
- `chatgpt-familie-4m-einheitlich.md`, §§3.3–3.4 (PZ, VAR, BLOCK, RH); `chatgpt-4211-rest.md` §§1–4 und `opus-gegenlesung-4211.md`, Urteil trägt; `chatgpt-4212-rest.md` §3 (CS, FR-konstant, RP, EXT); `chatgpt-4213-rest.md` §3.2 (CS-Z und FR); die 4214-Konduktoren werden nicht benötigt.
- `chatgpt-4210-gesaettigt.md` §3.1 und `opus-gegenlesung-4210-gesaettigt.md` (Urteil trägt; Q20, ROOT); `chatgpt-4m-paket-a9-1.md` §§3–4.1 (WS1, WS2; neu, Gegenlesung ausstehend). HH unten wird eigens bewiesen, nicht bloß als Hüllenfassung zitiert.
- `chatgpt-4m-paket-a8-3.md` §6.1 (CS/VZ); `chatgpt-4m-paket-a8-4.md` §5 (Teilkern/P7; noch nicht gegengelesen). Den benötigten Teilkernschluss rechne ich unten separat nach.

**übernommen (Normalform, Familie; 4211 §1; Auftrag).** Lean-Untergrenze 6m+2=50. Eine hypothetische Zerlegung der Länge 50 ist also nulltermfrei. Konstantenkörper zum algebraischen Abschluss k erweitern, F=k(z), X=F⁴, Y=F⁸. Die ursprünglichen Pencils sind a_t=A_t+z C_t, b_t=B_t+z J_t. Die vier Brent-Identitäten lauten

$$W(ab)=0,\qquad W(\dot a b)=I,\qquad W(a\dot b)=-I,\qquad W(\dot a\dot b)=0.\tag{B4}$$

Insbesondere W(CB)=I. M_z(x⊗y)=a(x)b(y), R_z=(ker M_z)^⊥; p_z die Quotientenabbildung auf (X⊗Y)/ker M_z. SN: M_z(x,y)≠0 für beide Argumente ≠0, auch nach Körpererweiterung. dim R_z=8+l. Ein konstanter Raum meint stets den F-Spann eines k-Raums.

Bei generischer Einheitsrichtung x₀ mit u=a(x₀) gilt A=q_X, q_x=a(x)/u, B=b(Y), P=AB; D={y:Ab(y)⊂B}, s=dim D, U=Y/D, L=P/B, V=X/Fx₀. f_x:U→L die Sterne. j=8−s−ρ, λ=10−l, υ=l+6−h. Bei Δ=υ=1 gilt nach SB notwendig η₁=η₂=0, γ∈{0,1}; D₀=0 ist laut Auftrag aus QS verfügbar, wird hier aber nicht zusätzlich benötigt. Die fünf ergänzten Profile werden ausschließlich in ihrem Δ=1-Zweig bearbeitet.

## 2. Vollständige Zustandstabelle

**übernommen:** Profile aus Opus §4.1 und der Auftragsergänzung, alle υ=Δ=1. **hergeleitet:** q-Mengen aus PZ (s.u.), g=l−q, j, Ergebnisse. Die Konstantheitslage R_z konstant ist in jeder Zeile bereits ausgeschlossen, auch wenn sie bei Δ=1 eintreten sollte. Die angegebenen q-Werte sind zulässige numerische Eingänge, nicht Existenzbehauptungen.

| Nr. | (ρ,l,h,δ,s) | j | q | g je q (aufsteigend) | Werkzeug | Ergebnis Δ=1 |
|---:|---|---:|---|---|---|---|
| 1 | (4,4,9,1,2) | 2 | 4 | 0 | CS, SV | ausgeschlossen |
| 2 | (4,4,9,1,3) | 1 | 4 | 0 | CS, SV/FR | ausgeschlossen |
| 3 | (5,7,12,0,3) | 0 | 4,5 | 3,2 | FR, RP/EXT | ausgeschlossen |
| 4 | (5,9,14,1,1) | 2 | 5 | 4 | VZ, voller Träger, SV | ausgeschlossen |
| 5 | (5,9,14,1,2) | 1 | 5 | 4 | VZ, voller Träger, SV | ausgeschlossen |
| 6 | (5,9,14,2,0) | 3 | 5 | 4 | VZ, voller Träger, SV | ausgeschlossen |
| 7 | (5,9,14,2,1) | 2 | 5 | 4 | VZ, voller Träger, SV | ausgeschlossen |
| 8 | (5,7,12,1,1) | 2 | 4,5 | 3,2 | VAR, EXT, HH | offen: nur q=5,e=2 |
| 9 | (5,7,12,1,2) | 1 | 4,5 | 3,2 | VAR/HH; QZ | ausgeschlossen |
| 10 | (5,8,13,1,1) | 2 | 4,5 | 4,3 | VAR, EXT, HH | ausgeschlossen |
| 11 | (5,8,13,1,2) | 1 | 4,5 | 4,3 | VAR, EXT, HH | ausgeschlossen |
| 12 | (5,5,10,0,3) | 0 | 4,5 | 1,0 | FR, RP; HH | offen: nur q=4,γ=0,e=2 |
| 13 | (5,6,11,0,3) | 0 | 4,5 | 2,1 | FR, RP, EXT | ausgeschlossen |
| 14* | (6,8,13,0,2) | 0 | 4,5,6 | 4,3,2 | CS, HH/QZ; P7 | offen, t=1, dim Ab(D)=7 |
| 15* | (6,9,14,0,2) | 0 | 4,5,6 | 5,4,3 | CS, HH/QZ; Teilkern | offen, t=2 |
| 16* | (6,10,15,0,2) | 0 | 4,5,6 | 6,5,4 | CS, HH/QZ; Teilkern/P7 | offen, nur t=3 |
| 17* | (6,10,15,1,0) | 2 | 4,5,6 | 6,5,4 | CS/VZ, HH; Teilkern | offen, t=2 |
| 18* | (6,10,15,1,1) | 1 | 4,5,6 | 6,5,4 | CS/VZ, HH; Teilkern | offen, t=2 |

* = Ergänzung aus dem Auftrag an diesem Lesestand. In Nr. 14–18 kein Urteil über den Δ=0-Zweig von A8-1. Die ausgeschlossenen Nummern sind 1–7, 9–11 und 13. Offen bleiben 8, 12, 14–18.

## 3. Gemeinsame Schlupf-1-Reduktion

### 3.1 Konstante Scheibe, rechte Träger und Rückkehr

**übernommen (4211 §4, 4212 §3, 4213 §3.2; CS-Z).** Bei Δ=1 und nichtkonstantem R_z gibt es einen konstanten linken Träger S⊂X* mit 1≤dim S≤2, so dass

$$R_z=R^c+(R_z\cap(S\otimes Y^*)),\tag{CS}$$

wobei R^c der maximale konstante Anteil ist. Bei γ=0 ist R_T konstant von Kodimension eins in R_z, also R_T=R^c, und eine ursprüngliche Produktzeile a_t(z)⊗b_t(z) ergänzt diesen Raum. Man kann S als die Koeffizientenspanne des linken Pencils dieser Zeile wählen. Bei γ=1 liegt ein höchstens zweidimensionaler Ausnahmeblock vor; sein Funktionalraum R_I liegt im konstanten Anteil S seines linken Pencilebenenraums. Die anderen Blöcke sind konstant. Für dim S=2 liegen die ursprünglichen linken Pencils des Ausnahmeblocks selbst in S. Für S=0 wäre R_z konstant.

**hergeleitet.** Wähle eine konstante Zweierscheibe Z⊂S^⊥, S_Z=Z^⊥ (Dimension zwei), und G_z=R_z∩(S_Z⊗Y*). Dann R_z=R^c+G_z, R_Z=R^c|_{Z⊗Y} konstant, ε=0, dim R_Z=8+q. PZ gibt

$$4\le q\le\rho,\qquad g=\dim G_z=l-q\le4\rho-16.\tag{PZ8}$$

Bei jeder konstanten Nichtnullrichtung v∈Z ist der Scheibenkern N_v={y:p_z(Z,y)⊂p_z(v,Y)} konstant, dim N_v=8−q. Die freie Scheibenrückkehr identifiziert einen konstanten Raum Y₀⊂Y mit Z⊗D_q, dim D_q=8−q, so dass N_v=v⊗D_q. Insbesondere dim Y₀=2(8−q), J₀=Y₀^⊥ hat Dimension 2q−8. Die volle Rückkehr auf D(v)={y:p_z(X,y)⊂p_z(v,Y)} ist auch bei speziellen v definiert (SN), und dim D(v)≥s durch oberen Rang-/Kerndimensionsvergleich. Keine Normierung durch verschwindende a_t(v).

Definiere B_z=span{r(x,−):r∈G_z,x∈X}, b_*=dim B_z, und \bar B_z=B_z|_{Y₀}, p_*=dim \bar B_z (p_* in diesem Abschnitt ist eine Trägerdimension, nicht die P5-Größe). Die folgenden Formeln werden aus 4211/4212 übernommen und hier mit m=8 benutzt:

$$D(v)=D^c(v)\cap B_z^\perp,\quad D^c(v)\subset N_v \text{ konstant},\tag{DC}$$

wobei D^c(v) die volle Rückkehr bezüglich des konstanten Quotienten mit Dualraum R^c bezeichnet. Die Kontraktionen von R^c an v spannen Y* wegen SN und CS-Z, also ist dessen Rückkehr eindeutig. Ist D(v) konstant, ist auch seine volle Rückkehr konstant. FR-konstant besagt dann

$$E_v:X\otimes D(v)\longrightarrow Y\text{ injektiv},\qquad 4\dim D(v)\le8.\tag{FR8}$$

**hergeleitet (Nachvollzug FR8).** Für konstante y im Kern gilt a_t(x)b_t(y)=a_t(v)b_t(E_yx). Ist a_t(v) identisch null, so b_t(y)=0. Bei statischer linker Zeile ist C_t proportional zu a_t. Bei bewegter linker Zeile mit a_t(v)≠0 ist μ_t(y)=b_t(y)/a_t(v) konstant, weil Auswertungen 1 und z des linken Pencils sowohl μ_t als auch zμ_t linear-polynomial machen. Für eine konstante Relation in ker E_v verschwindet daher auf jeder Zeile die gemischte Auswertung (dot a)b, wie in 4211 §4.1. B4 erzwingt die triviale Relation. Der Kern von E_v ist konstant; damit folgt die Injektivität über F. Diese Begründung gilt auch, wenn Originalzeilen am Anker identisch verschwinden.

**übernommen (VAR, VZ, 4211 §4.1; Familie §3.3).** Für jedes x∈X und v∈Z\{0} gilt dim{r(x,−)|_{N_v}:r∈G_z}≤ρ−q. Der Grund ist der untere rechte Block im Schur-Komplement eines Rang-q-Sterns mit maximalem Rang ρ. Insbesondere

$$q=\rho\quad\Longrightarrow\quad B_z\subset J_0,\quad G_z\subset S_Z\otimes J_0.\tag{VZ}$$

Hier ist D(v) konstant nach DC; der allgemeine Schluss ist nur FR8, bei s≤2 kein Widerspruch. Bei g=2dim J₀ wird G_z der ganze konstante Raum und somit R_z konstant.

**hergeleitet (Trägerbilanz).** Da D(v) mindestens s Dimensionen hat und B_z annulliert, ist dim(\bar B_z|_{v⊗D_q})≤d_s:=8−q−s. Zwei unabhängige Richtungen ergeben

$$p_*\le2d_s,\quad \lceil g/2\rceil\le b_*\le p_*+2q-8\le8-2s.\tag{TR8}$$

Bei q=ρ gilt zusätzlich p_*=0, b_*≤2q−8. Bei Gleichheit p_*=2d_s liefert EXT (4212 §3.5) die Produktform \bar B_z=Z*⊗T_z mit dim T_z=d_s: Die beiden Auswertungsbilder müssen in der Auswertung an einer Basis direkt und vollständig auftreten, die Auswertung an der Summe erzwingt identische rechte Bildräume.

**übernommen (RP, 4211 §4.2).** Im nichtstabilen Zweig γ=1 und dim S=2 ist B_z konstant. Zur Erinnerung: RP rechts auf den ursprünglichen Pencils des Ausnahmeblocks liefert dot b_t−b_tT im konstanten Anteil J_c ihres rechten Spanns. Für die Blockfunktionale φ gilt φ(x,y)=−⟨h^∨,q_x(dot b−bT)(y)⟩, da h^∨⊥P. Also R_I⊂S⊗J_c. Weil die originalen Zeilen des Blocks in G_z liegen, gilt J_c⊂B_z. Damit ist B_z genau die Summe von J_c und dem konstanten rechten Träger von R^c∩(S⊗Y*). Dieser Schluss setzt dim S=2 voraus, nicht bloß dim S_Z=2.

**übernommen (stabiler Zweig γ=0, 4211 §4.3).** G^c=R^c∩(S_Z⊗Y*) hat Dimension g−1, und G_z=G^c+F(a_t(z)⊗b_t(z)) mit einer originalen Ergänzungszeile. Insbesondere B_z=B^c+F b_t(z), B^c der konstante rechte Träger von G^c. Ist B_z konstant, so ist D(v) konstant. Wenn dim S≤1, kann man statt Z eine konstante Dreierscheibe Z₃⊂S^⊥ wählen; dort gilt RH, insbesondere 3s≤8. Das schließt s=3 bereits aus.

### 3.2 Konstantes R_z

**übernommen (FR, SV, 4211 §3).** Bei konstantem R_z gelten 4s≤8, 24−l≤3(ρ−δ). Für Nr. 1/2 ergibt SV 20≤9, für Nr. 3,12,13 scheitert FR (12≤8), für Nr. 4–7 gilt 15≤12 beziehungsweise 15≤9, für Nr. 8/9 gilt 17≤12, für Nr. 10/11 gilt 16≤12. Dies sind Widersprüche. Bei Nr. 14–18 reichen die einfachen Zahlen nicht; der allgemeinere Hüllenschluss in §5.1 schließt die Konstanz auch dort aus. Wir untersuchen also stets nichtkonstantes R_z.

## 4. Die sieben Musterprofile (ausgeschrieben für m=8)

### 4.1 Nr. 1 und 2

**hergeleitet.** PZ8: q≥4, q≤ρ=4, mithin q=4. g=l−q=4−4=0. CS liefert R_z=R^c. SV: 24−4=20>3(4−1)=9. Beide fallen. Bei Nr. 2 würde auch FR, 4s=12>8, genügen. Keine Annahme s>2 in Nr. 1.

### 4.2 Nr. 4–7

**hergeleitet.** Für alle vier gilt ρ=5,l=9,h=14. PZ8 liefert 9−q≤4, q≤5, also q=5. N_v hat Dimension 3, Y₀ Dimension 6, J₀ Dimension 2. VZ gibt G_z⊂S_Z⊗J₀, dim G_z=4=dim(S_Z⊗J₀). Daher G_z=S_Z⊗J₀ konstant, R_z konstant. SV: 24−9=15>3(5−1)=12 für Nr. 4/5, bzw. 15>3(5−2)=9 für Nr. 6/7. Alle vier fallen, auch s=0 und s=1. Der Schritt benutzt nicht j=0.

### 4.3 Nr. 3: (5,7,12,0,3)

**hergeleitet.** q=4 oder 5. Für q=5 liefert VZ konstantes D(v) und FR8 den Widerspruch 12≤8. Für q=4 gilt g=3, Y₀=Y, J₀=0, N_v Dimension vier. dim S≤1 scheitert an RH: 9>8. Sei also dim S=2.

- γ=1: RP macht B_z konstant. DC und FR8 ergeben 12≤8.
- γ=0: TR8 mit d_s=1: 2=⌈3/2⌉≤b_*≤2. Also b_*=p_*=2 und EXT liefert B_z=Z*⊗T_z mit dim T_z=1. Ist T_z konstant, folgt FR8. Sonst an zwei unabhängigen Transzendenten z,w Schnitt T_z∩T_w=0 (Gleichheit wäre Konstanz nach RREF), also B_z∩B_w=0. G^c hat Dimension g−1=2 und liegt in S⊗(B_z∩B_w), Widerspruch.

Das sind die beiden bekannten Trägerzweige in den neuen Dimensionen. Insbesondere wird bei q=4 kein nur numerisch vorhandener EXT-Schritt ohne Sättigung benutzt.

## 5. Zwei neue Hilfslemmata

### 5.1 (HH): Wurzel-Starrheit für eine konstante Produkthülle

**hergeleitet.** Bezeichne R⁺ als den kleinsten konstanten F-Raum, der R_z enthält, e=dim R⁺−dim R_z, und ℒ⁺=(R⁺)^⊥. Sei p⁺:X⊗Y→(X⊗Y)/ℒ⁺ der konstante Quotient. Seine Produktauswertung hat SN, da ℒ⁺⊂ker M_z. Es gibt eine kanonische Surjektion p⁺→p_z mit Kerndimension e (gemeint ist die Abbildung der Quotientenräume). Wähle einen generischen konstanten Anker v, und schreibe ρ⁺ für den generischen Sternrang modulo p⁺(v,Y). p⁺(v,Y) und p_z(v,Y) haben beide Dimension 8 und gehen isomorph ineinander über; der induzierte Quotient hat wiederum Kerndimension e. Folglich

$$\rho\le\rho^+\le\rho+e.\tag{HR}$$

Hier darf ρ⁺ nicht stillschweigend mit ρ gleichgesetzt werden.

**hergeleitet (ROOT für die Hülle).** Für jede ursprüngliche Zeile a_t(z)⊗b_t(z) liegen ihre drei polynomialen Koeffizienten in R⁺. Die Einschränkungen g_t=C_t⊗B_t|_{ℒ⁺} spannen (ℒ⁺)*, weil W(CB)=I. An einem aktiven Index g_t≠0 sind sowohl der linke als auch der rechte Pencil bewegt: Ist einer statisch, kann dessen skalares Polynom aus dem Produkt gekürzt werden, und Koeffizientenvergleich im konstanten R⁺ ergibt C_t⊗B_t∈R⁺. Wähle v generisch mit C_t(v)≠0 an allen aktiven Indizes und a_t(v)≠0 an allen Originalzeilen. Setze z_t=−A_t(v)/C_t(v), p_t=a_t(z_t), d_t=b_t(z_t). Beide Faktoren sind nichtnull, p_t(v)=0 und p_t⊗d_t∈R⁺. Modulo R⁺ ist C_t⊗B_t gleich C_t⊗d_t, denn C_t⊗J_t∈R⁺. Für J=span{d_t:t aktiv}, d=dim J, T=J^⊥, folgt

$$(X\otimes Y)^*=R^++X^*\otimes J,\qquad p^+|_{X\otimes T}\text{ injektiv}.\tag{HROOT}$$

Dieser Schritt benutzt nur B4 und Konstanz der Hülle, nicht, dass die tatsächliche Produktauswertung bei festem z die Hülle ausschöpft.

**hergeleitet (WS für die Hülle; Nachvollzug A9-1 §3).** Für generisches x liegt N_x⁺={y:p⁺(x,y)∈p⁺(v,Y)} in T: Anwendung von p_t⊗d_t auf die Rückkehrrelation liefert p_t(x)d_t(y)=0, und generisch sind alle p_t(x)≠0. Somit dim N_x⁺=8−ρ⁺≤dim T=8−d, also d≤ρ⁺. Ergänze v durch drei generische x_i zu einer Basis. Der Rückkehrraum in X⊗T enthält die direkte Summe v⊗T und x_i⊗N_{x_i}⁺. Wegen HROOT ist seine Dimension höchstens dim p⁺(v,Y)=8. Also

$$8-d+3(8-\rho^+)\le8,\qquad 3(8-\rho^+)\le d\le\rho^+.$$

Es folgt ρ⁺≥6. Bei ρ⁺=6 ist d=6, T zweidimensional und N_x⁺=T für jedes generische x. Diese x spannen X; daher ist der gemeinsame volle Hüllenrückkehrkern D⁺=T. Seine Rückkehr E:X⊗D⁺→Y ist konstant (p⁺ konstant, SN) und injektiv (HROOT), mithin ein Isomorphismus bei m=8. Weil die Rückkehridentitäten in p⁺ gelten, gelten sie für **alle** z in der ursprünglichen Produktauswertung. Der Anker v wurde generisch gewählt, insbesondere a_t(v)≠0; das ist für den folgenden quadratischen Schluss wesentlich.

**hergeleitet (Q20 auf der Hülle).** Die Abbildung Sym²X⊗D⁺→im p⁺, xx'⊗y↦p⁺(x,E_yx'), ist symmetrisch: Kommutativität gilt in allen M_z (normiere am generischen v), und ihre Koeffizienten gelten deshalb in p⁺. Sie hat konstanten Kern. Der Beweis von Q20 in `chatgpt-4210-gesaettigt.md` §3.1 benutzt gerade eine konstante Relation, die tatsächlichen Rückkehrgleichungen, B4 und FR; er gilt also auch hier. Zur unabhängigen Ausführung einschließlich char 2 siehe §5.2 mit Z_*=X (keine annullierten Zeilen). Er erzwingt Injektivität und dim R⁺≥20.

Damit ist bewiesen:

$$\boxed{8+l+e<20\quad\Longrightarrow\quad \rho^+\ge7,\qquad\rho+e\ge7.}\tag{HH}$$

Insbesondere ist R_z konstant unmöglich bei allen 18 Profilen (ρ≤6 und 8+l≤18). Bei ρ=5 verlangt HH einen Hüllenzuwachs mindestens zwei, falls e≤2 und 8+l+e<20. Im stabilen Zweig γ=0 gilt immer e≤2, da eine einzige originale Produktzeile von Grad höchstens zwei den konstanten Anteil ergänzt. e=2 verlangt, dass beide Pencils dieser Zeile bewegt sind: Ist einer statisch, genügt nach Kürzen eine Zeile vom Grad höchstens eins, e≤1.

**Prüfpflicht (offen).** HH ist eine neue Erweiterung von WS/Q20; insbesondere sind die Quotientenabbildung in HR, die Verwendung von ROOT auf ℒ⁺ statt auf ℒ und der konstante Relationskern des Hüllen-Q20 zu prüfen. Keine volle Multiplikationssättigung wird gebraucht.

### 5.2 (QZ): quadratische Injektivität auf der konstanten linken Scheibe

**hergeleitet.** Es sei Z_*⊂X konstant von Dimension a≥2 und R_{Z_*} konstant; für eine generische konstante Richtung v∈Z_* sei D' ein zweidimensionaler **konstanter** Teilraum von D(v) mit konstanter injektiver voller Rückkehr E:X⊗D'→Y. Wähle v so, dass a_t(v) nur dann identisch null ist, wenn a_t|_{Z_*}=0. Zusätzliche Bedingung:

$$a_t|_{Z_*}=0\quad\Longrightarrow\quad b_t(E(Z_*\otimes D'))=0.\tag{AZ}$$

Ohne AZ ist der folgende Schluss nicht zulässig. Setze K_{Z_*}=Z_*·X⊂Sym² X, den Spann der Monome mit mindestens einem Faktor in Z_*. Betrachte die lineare Abbildung

$$Q:K_{Z_*}\otimes D'\longrightarrow \operatorname{im}M_z|_{Z_*\otimes Y},\qquad wx\otimes y\longmapsto M_z(w,E_yx),\quad w\in Z_*.$$ 

Sie ist wohldefiniert: An nichtannullierten Zeilen folgt die Symmetrie aus der echten Rückkehrgleichung; an den übrigen ist a_t(w)=0 und b_t(E_yw)=0, also stimmen die beiden Schreibweisen ebenfalls überein. Für die Definition kann eine an Z_* angepasste konstante Basis benutzt werden und bei gemischten Monomen der Faktor aus Z_* links stehen. Der Kern von Q ist konstant, da diese Darstellung über die konstante E und den konstanten Quotienten mit Dualraum R_{Z_*} faktorisiert.

Setze für konstantes y∈D' an nichtannullierten Zeilen μ_t(y)=b_t(y)/a_t(v), an annullierten Zeilen μ_t(y)=0. Bei bewegten nichtannullierten linken Pencils ist μ_t(y) konstant, wie in FR8. An statischen Zeilen schreibe a_t(z)=u_t(z)p_t mit konstantem p_t. Für alle w∈Z_* gilt b_t(E_yw)=μ_t(y)a_t(w) einschließlich der annullierten Zeilen (AZ). Für x∈X gilt dieselbe Gleichung nach Multiplikation mit a_t(w), was auf annullierten Zeilen trivial ist. Differenziere die Rückkehrgleichung b_t(E_yx)=μ_t(y)a_t(x) an nichtannullierten Zeilen, multipliziere mit a_t(w); auf den anderen Zeilen gilt die multiplizierte Identität ebenfalls. B4 liefert, da E konstant ist,

$$W(\dot\mu_y a(w)a(x))=-w\otimes E_yx-x\otimes E_yw.\tag{POL-Z}$$

Beim zweiten Summanden wurde a(w)μ_y=b(E_yw) benutzt; genau deshalb ist AZ unverzichtbar.

Sei eine konstante Relation im Kern von Q gegeben. An bewegten Zeilen verschwindet die Relation mit dot μ anstelle von μ, an statischen folgt sie durch Division durch u_t² und Differenzieren, an annullierten trivial. POL-Z erzwingt somit das Verschwinden des polarisierten Tensors. Ziehe über die injektive Abbildung id_X⊗E zurück. In einer an Z_* angepassten Basis verschwinden alle gemischten Koeffizienten; in char≠2 auch alle Quadrate. In char 2 bleibt eine reine Quadratrelation, deren linke Quadrate alle in Z_* liegen.

**hergeleitet (char 2).** Sei d₁,d₂ konstante Basis von D'. Über dem algebraisch abgeschlossenen k ist die Quadratrelation w₁²⊗d₁+w₂²⊗d₂ mit w₁,w₂∈Z_* darstellbar. Der alternierende Einbettungsraum Λ² Z_*⊗D'→X⊗Y, (w∧w')⊗y↦w⊗E_yw'−w'⊗E_yw, ist injektiv und liegt in ker M_z. W(CB)=I besagt, dass die Einschränkungen der gemischten Formen seinen gesamten Dualraum spannen. An den statischen und den annullierten Zeilen sind diese Einschränkungen null, an den bewegten übrigen gleich (C_t∧A_t)⊗μ_t. Die Quadratrelation besagt dort

$$\mu_t(d_1)a_t(w_1)^2+\mu_t(d_2)a_t(w_2)^2=0.$$

Sind w₁,w₂ unabhängig, sind bei μ_t≠0 die beiden linearen Polynome proportional oder eines null. Also annullieren alle gemischten Einschränkungen (w₁∧w₂)⊗d₁, Widerspruch. Sind w_i=c_iw abhängig und nicht beide null, ist d=c₁²d₁+c₂²d₂≠0. Wo μ_t(d)≠0, gilt a_t(w)=0, also A_t(w)=C_t(w)=0. Damit annullieren alle Einschränkungen (w∧w')⊗d für ein w'∈Z_* unabhängig von w (a≥2), wieder Widerspruch. Also ist auch in char 2 die konstante Relation null.

Folglich ist Q injektiv. Die Dimension von K_{Z_*} beträgt 10−(4−a)(5−a)/2. Insbesondere

$$\boxed{\dim R_{Z_*}\ge 2\left(10-\frac{(4-a)(5-a)}2\right).}\tag{QZ}$$

Für a=2 ist die rechte Seite 14, für a=3 ist sie 18, für a=4 ist sie 20. Im Fall des Hüllenquotienten von §5.1 liest man den Beweis mit Z_*=X und Q mit Ziel p⁺ statt M_z; der konstante Kern ist gegeben, eine Relation in p⁺ liefert die gleichen ursprünglichen polynomialen Nullrelationen, und es gibt keine annullierten Zeilen. Dies ist genau der dort benötigte Q20-Schluss.

**hergeleitet (zwei gesicherte AZ-Fälle).**

1. Bei der CS-Zweierscheibe mit q=ρ gilt VZ, daher D(v) konstant und E konstant. Ist dim D(v)≥2, wähle D' zweidimensional (FR8 erlaubt nicht mehr). An einer Zeile mit a_t|Z=0 liegt a_t⊗b_t in G_z, also b_t∈B_z⊂J₀. Für w∈Z ist E_yw in Y₀ durch die Scheibenrückkehr. AZ gilt. QZ erzwingt 8+q≥14, also q≥6. Insbesondere fällt bei q=ρ=5 jeder Zustand mit s≥2.
2. Bei dim S≤1 und s≥2 wähle Z₃⊂S^⊥. R_{Z₃}=R^c|_{Z₃⊗Y} ist konstant. Für generisches konstantes v∈Z₃ hat der Dreierscheibenkern nach RH Dimension ≤⌊8/3⌋=2 und enthält D(v) von Dimension ≥s. Daher s=2 und D(v) ist genau der konstante Scheibenkern. D(v) und E sind konstant, FR8 gilt. Für generisches w∈Z₃ transportiert die konstante *Scheiben*rückkehr N_v nach N_w: Die Kommutativität innerhalb der Scheibe gilt, da links dort vollständig annullierte Zeilen beide Seiten annullieren. Der Zielkern hat wiederum Dimension zwei und ist D(w). Jede auf Z₃ vollständig annullierte Originalzeile b_t verschwindet auf D(w) (volle Rückkehr am Anker w, Nichtnullheit von a_t). Deshalb b_t(E_yw)=0 für generisches und per Linearität jedes w∈Z₃. Das ist AZ. QZ fordert dim R_{Z₃}≥18. Da R_z nichtkonstant und CS gilt, ist der Restriktionskern auf Z₃ nichtnull; somit dim R_{Z₃}≤8+l−1≤17. Widerspruch. Bei s=3 fiel dieser Zweig bereits mit RH.

**offen (Prüfpflicht).** Dies ist die neue eingeschränkte Q20-Fassung. In den obigen AZ-Fällen ist die notwendige Symmetrie ausdrücklich nachgewiesen; ohne sie ist weder QZ noch eine globale Sym²-Identifikation gerechtfertigt. Insbesondere habe ich bei q<ρ nicht angenommen, dass volle Rückkehrkerne entlang der Scheibe unter der Rückkehr transportiert werden. Nur Scheibenkerne haben diese gesicherte Transportregel.

## 6. Die sechs ursprünglichen neuen Profile

### 6.1 Nr. 8–11: q=4, Rang-eins-VAR und Hüllenabschluß (Ansatz 1)

**hergeleitet (neuer kleiner Trägerschluss).** Alle vier haben ρ=5, q=4 in diesem Zweig. Y₀=Y=Z⊗D_q mit dim D_q=4, g=l−4=3 oder 4. Für v∈Z\{0} projiziere G_z nach H_v⊂S_Z⊗N_v* mittels Restriktion des rechten Arguments auf N_v. VAR sagt: Für jeden x∈X hat der Raum {r(x,−):r∈H_v} Dimension ≤1. Wenn dim H_v≥2, folgt daraus, dass alle seine Abbildungen S_Z*→N_v* einen gemeinsamen eindimensionalen Bildraum haben. Beweis: Hat eine Abbildung Rang ≥2, muss jede punktweise von ihr abhängige Abbildung ein skalares Vielfaches sein (wähle zwei Argumente mit unabhängigen Bildern, danach deren Summe und den Kern). Sonst haben alle Rang höchstens eins, und zwei verschiedene Bildgeraden würden bei generischem Argument unabhängige Bilder liefern. Beides gilt über dem unendlichen F. Folglich dim H_v≤2 und bei dim H_v≥2 ist der rechte Träger auf N_v höchstens eindimensional.

Wäre der generische Rang dim H_v≤1, so wäre g≤2: Die Auswertungen an zwei unabhängigen generischen v,w sind gemeinsam injektiv, da Y=N_v⊕N_w. Das widerspricht g=3 oder 4. Also ist generisch dim H_v=2, somit dim(B_z|N_v)≤1. Durch Rangminoren gilt dies an allen v. Zwei unabhängige Richtungen und TR8-Untergrenze geben 2≤b_*≤2. Daher b_*=2, und EXT ergibt

$$B_z=Z^*\otimes T_z,\qquad \dim T_z=1.$$

**hergeleitet.** T_z ist konstant:

- γ=0: G^c hat Dimension g−1≥2. Bei nichtkonstantem T_z wäre B_z∩B_w=0 an unabhängigen Parametern, Widerspruch zu G^c⊂S_Z⊗(B_z∩B_w).
- γ=1, dim S=2: RP macht B_z konstant.
- γ=1, dim S≤1: Schreibe G_z=G^c+H mit H⊂S⊗B_z durch CS. dim H≤2, g≥3, also G^c≠0. Der gleiche Schnittschluss wie im stabilen Fall macht T_z konstant. Kein Einsatz von RP für einen möglicherweise bewegten Zweierblock.

Damit liegt G_z im konstanten vierdimensionalen Raum S_Z⊗B_z. Weil R_z=R^c+G_z, ist der Hüllenzuwachs e≤4−g. Für g=4 ist e=0, also Konstanz und SV-Widerspruch. Für g=3 ist e≤1. HH liefert ρ+e≤6 bei 8+l+e≤16<20, Widerspruch. Somit fällt der q=4-Zweig aller vier Profile, unabhängig von s. Für g=3 wäre bloße Konstanz des rechten Trägers (FR8) bei s≤2 kein Ausschluss gewesen; hier ist HH der zusätzliche Schritt.

### 6.2 Nr. 8–11: q=5 (Fortsetzung Ansatz 1, ggf. Ansatz 2)

**hergeleitet.** q=ρ=5, Y₀ Dimension 6, J₀ Dimension 2, G_z⊂S_Z⊗J₀ nach VZ. e≤4−g.

- Nr. 10/11: g=8−5=3, also e≤1. HH widerspricht ρ+e≤6 und 8+l+e≤17<20. Zusammen mit §6.1 sind beide vollständig ausgeschlossen.
- Nr. 9: g=2; HH schließt e≤1 aus, aber noch nicht e=2. Zweiter Ansatz QZ: D(v) ist nach VZ konstant, dim D(v)≥s=2, FR8 liefert einen konstanten Rückkehrisomorphismus X⊗D(v)→Y. AZ gilt wie in §5.2 Fall 1. QZ fordert 8+5≥14, also 13≥14. Widerspruch auch im e=2-Zweig. Nr. 9 fällt vollständig.
- Nr. 8: g=2, s=1. VZ und FR8 erlauben dim D(v)=1; falls sie bei generischem konstantem v∈Z zwei wäre, würde derselbe QZ-Schluss greifen. HH verlangt e=2 (8+l+e=17), dann ρ⁺=7. Mehr ergibt der zweite Ansatz QZ bei einem eindimensionalen Kern nicht.

**offen (Nr. 8, exakte Restlage nach den Ansätzen).** q=5, g=2, e=2, dim R⁺=17, ρ⁺=7, s⁺≤1; G_z⊂S_Z⊗J₀, seine konstante Hülle ist der volle vierdimensionale Raum (denn e=2). Für generisches konstantes v∈Z ist dim D(v)=1, die volle Rückkehr konstant, D(v)⊂N_v. dim S=2: Wäre dim S≤1, läge die Variation nach CS in S⊗J₀ von Dimension ≤2, mit mindestens einem nichtnull zusätzlichen Funktional, also e≤1. Ferner B_z=J₀: Falls b_*=1, wäre G_z=S_Z⊗B_z; bei γ=0 enthielte G_z die nichtnull konstante Gerade G^c, also wäre B_z konstant; bei γ=1 gilt RP. In beiden Fällen wäre R_z konstant, Widerspruch. Sowohl γ=0 als auch γ=1 bleiben bei b_*=2 offen. Im stabilen Zweig muss die ergänzende Originalzeile beidseits bewegt sein (e=2). Keine Behauptung über Realisierbarkeit dieses zweidimensionalen G_z. Abbruch.

### 6.3 Nr. 12 und 13: nicht scharfe Trägerbilanz

**hergeleitet (Ansatz 1: FR/RP/EXT mit kleinen Zahlen).** Beide haben ρ=5,s=3; q=4,5. Bei q=5 folgt aus VZ konstantes D(v) und 12≤8 (FR8), bei dim S≤1 aus RH auf der Dreierscheibe 9≤8. Sei also q=4 und dim S=2. Dann J₀=0, Y₀=Y, dim N_v=4, d_s=1; TR8: ⌈g/2⌉≤b_*=p_*≤2. Bei γ=1 liefert RP konstantes B_z, dann FR8-Widerspruch.

Bei Nr. 13 (l=6) ist g=2. Im stabilen Zweig hat G^c Dimension eins. Falls b_*=1, ist G_z=S_Z⊗B_z; eine nichtnull konstante Kontraktion der Geraden G^c liefert einen konstanten Erzeuger von B_z. Falls b_*=2, gilt EXT: B_z=Z*⊗T_z, dim T_z=1. Ein nichtkonstantes T_z ergäbe B_z∩B_w=0, unvereinbar mit G^c≠0. In beiden Fällen B_z konstant, DC/FR8 widersprechen s=3. Das schließt Nr. 13 vollständig aus, trotz der nicht scharfen unteren Trägerschranke.

Bei Nr. 12 (l=5) ist g=1. Im stabilen Zweig ist G^c=0 und G_z die einzelne originale Produktzeile, b_*=1. Der vorangehende Schnittbeweis hat hier keine konstante Gerade zur Verfügung. Ist B_z konstant, scheitert FR8; sonst verbleibt ein bewegter rechter Pencil.

**hergeleitet (Ansatz 2 für Nr. 12: HH).** Stabil bedeutet e≤2; HH streicht e≤1. Daher e=2, dim R⁺=15, ρ⁺=7. Die ergänzende Zeile ist beidseits bewegt, S hat Dimension zwei. Schreibe ihren rechten Pencil b_t=b_0+zb_1. Für jede konstante Nichtnullrichtung v∈Z gilt nach DC, dass D(v)=D^c(v)∩ker b_t(z) mindestens drei Dimensionen hat. Wenn D^c(v) Dimension drei hätte, wäre D(v) konstant, FR8-Widerspruch. Daher D^c(v)=N_v (Dimension vier). Sind die Restriktionen b_0|N_v,b_1|N_v abhängig, ist der rechte Pencileinschnitt auf N_v konstant (oder null), also D(v) konstant, wiederum Widerspruch. Somit ist notwendigerweise für jede solche v die 2×4-Auswertung der beiden rechten Koeffizienten von Rang zwei; D(v)=N_v∩ker b_t(z) ist bewegte Hyperebene mit konstantem Anteil von Dimension zwei. Diese Lage lässt sich durch die alten Trägerzahlen nicht ausschließen. Insbesondere FR8 für den **konstanten Anteil** ergibt nur 8≤8, nicht 12≤8. QZ auf diesem Anteil ist hier nicht gerechtfertigt: Der rechte Pencil muss nicht E(Z⊗D_const) annullieren.

**offen (Nr. 12).** Genau der stabile q=4-, g=1-, e=2-Zweig mit obigen beidseits bewegten Pencils und Rang-zwei-Restriktion auf jeder konstanten Richtung ist nach den beiden Ansätzen übrig. Abbruch, keine Behauptung eines Beispiels.

## 7. Die fünf ergänzten Profile (Nr. 14–18)

### 7.1 Ansatz 1: Scheiben-/Hüllenbedingungen

**hergeleitet.** Für alle fünf ist ρ=6; PZ8 erlaubt q=4,5,6. Ein konstanter Produktdualraum ist nach HH unmöglich. Daher gilt e≥1. Im stabilen Fall γ=0 ist 1≤e≤2. Wenn e=1, ist 8+l+e≤19 und HH erzwingt ρ⁺=7. Bei e≥2 verwende ich nur HR und die unten stehenden Trägerbedingungen (HH gilt auch dort, sofern 8+l+e<20). Bei q=6 gilt VZ und e≤8−g, da S_Z⊗J₀ acht Dimensionen hat. Bei q=4,5 ist die volle VZ-Inklusion nicht zulässig.

**hergeleitet (Nr. 14–16, s=2).** Der Träger S muss Dimension zwei haben: dim S≤1 widerspricht §5.2 Fall 2 (QZ auf einer Dreierscheibe). Die vollständige Trägerbilanz aus TR8 lautet:

| Nr. | q | g | dim N_v | dim J₀ | Obergrenze p_* | notwendiges Intervall b_* |
|---:|---:|---:|---:|---:|---:|---|
| 14 | 4 | 4 | 4 | 0 | 4 | 2…4 |
| 14 | 5 | 3 | 3 | 2 | 2 | 2…4 |
| 14 | 6 | 2 | 2 | 4 | 0 | 1…4 |
| 15 | 4 | 5 | 4 | 0 | 4 | 3…4 |
| 15 | 5 | 4 | 3 | 2 | 2 | 2…4 |
| 15 | 6 | 3 | 2 | 4 | 0 | 2…4 |
| 16 | 4 | 6 | 4 | 0 | 4 | 3…4 |
| 16 | 5 | 5 | 3 | 2 | 2 | 3…4 |
| 16 | 6 | 4 | 2 | 4 | 0 | 2…4 |

Stets b_*≤p_*+dim J₀; bei q=4 gilt b_*=p_*. Bei γ=1 macht RP den ganzen B_z konstant, bei γ=0 gilt G^c konstant, dim G^c=g−1, und B_z=B^c+F b_t(z). Wenn B_z konstant ist, so hat D(v) wegen DC/FR8 genau Dimension zwei, und seine konstante volle Rückkehr ist ein Isomorphismus X⊗D(v)→Y. Auch ohne Konstanz von B_z folgt dies für q=6 durch VZ. QZ auf Z hat dann genau das Budget 8+6=14, nicht einen Widerspruch. Bei q=4,5 muss für einen Einsatz von QZ zusätzlich AZ bewiesen werden; Konstanz von B_z allein genügt hierfür nicht.

**hergeleitet (zusätzliche notwendige Einschränkung für die Trägerform in Nr. 14–16).** Wenn \bar B_z konstant und von Produktform Z*⊗T mit T konstant ist, dann annihiliert B_z die Scheibenrückkehr von D(v) entlang ganz Z: Für y∈D(v)⊂N_v=v⊗D_q gilt y=v⊗d, d∈T^⊥. Die Scheibenrückkehr transportiert y nach w⊗d, also ebenfalls in B_z^⊥. Falls B_z selbst konstant ist (oder allgemeiner D(v) konstant ist), ergibt sich AZ, damit QZ. Insbesondere fällt bei q=4 und b_*=4 mit konstantem B_z die volle TR8-Gleichheit: EXT liefert T zweidimensional, AZ und QZ würden 12≥14 verlangen. Bei q=5 und konstantem B_z, p_*=2 liefert EXT T eindimensional und QZ würde 13≥14 verlangen. Auch p_*=0 mit konstantem D(v) ist bei q=5 unzulässig, da B_z dann ganz Y₀ annulliert. Diese Schlüsse dürfen nicht auf einen bewegten T_z übertragen werden.

Bei Nr. 16, q=4 kann man b_*=4 in beiden γ-Zweigen streichen. Für γ=1 gilt RP. Für γ=0 würde EXT bei b_*=4 den Raum B_z=Z*⊗T_z mit dim T_z=2 liefern. Falls T_z nichtkonstant wäre, hätte B_z∩B_w höchstens Dimension zwei; aber G^c konstant von Dimension fünf liegt in S⊗(B_z∩B_w) von Dimension höchstens vier. Also wäre T_z konstant, und der obige QZ-Widerspruch greift. Bei b_*=3 hat G^c im stabilen Fall Dimension fünf, somit rechter Träger B^c von Dimension mindestens drei, also B_z=B^c konstant. Im nichtstabilen Fall gilt RP. Es bleibt bei Nr. 16, q=4 nur b_*=3 mit konstantem B_z; ob AZ auch hier folgt, bleibt offen.

**hergeleitet (Nr. 17/18, s=0 bzw. 1).** Die Bilanz ist weniger scharf:

| Nr. | q | g | dim N_v | dim J₀ | Obergrenze p_* | notwendiges Intervall b_* |
|---:|---:|---:|---:|---:|---:|---|
| 17 | 4 | 6 | 4 | 0 | 8 | 3…8 |
| 17 | 5 | 5 | 3 | 2 | 6 | 3…8 |
| 17 | 6 | 4 | 2 | 4 | 0 | 2…4 |
| 18 | 4 | 6 | 4 | 0 | 6 | 3…6 |
| 18 | 5 | 5 | 3 | 2 | 4 | 3…6 |
| 18 | 6 | 4 | 2 | 4 | 0 | 2…4 |

Wieder b_*≤p_*+dim J₀ und VZ nur im letzten q-Wert. Bei q=6 ist D(v) konstant und 0≤dim D(v)≤2, bzw. 1≤dim D(v)≤2; FR8 und selbst bei dim D(v)=2 der QZ-Schluss (14≥14) genügen nicht. S kann hier auch eindimensional sein; für s=1 liefert die Dreierscheibe nur 3≤8. Bei γ=1 und dim S=2 gilt RP; bei γ=0 bleibt G^c von Dimension g−1, und HH verlangt bei e=1 den Hüllensternrang sieben. Die Gleichheit G_z=S_Z⊗J₀ ist bei q=6 nicht erzwungen (g=4<8).

**offen.** Die Tabellen nennen notwendige Zahlen nach dem Scheiben-/Hüllenangriff, nicht hinreichende Bedingungen. Die VAR-Beschränkung dim{r(x,−)|N_v}≤6−q gilt weiterhin in allen Zeilen, die EXT-Bedingung bei voller p_*-Schranke ebenfalls. Keine Behauptung, dass alle tabellierten Werte noch eine wirkliche Matrixfamilie liefern. Kein Schließen der offenen Zweige mittels eines unbegründeten globalen Q20 auf einer speziellen Richtung.

### 7.2 Ansatz 2: generischer Teilkern/P7 (unabhängig von γ, q und der Scheibe)

**übernommen (Sternnormalform, Familie §2; Beweisfassung §3.3; 4215 §3.1; A8-4 §5).** Jetzt wieder generische Einheitsrichtung x₀ mit allen a_t(x₀)≠0, nicht der möglicherweise annullierende Anker der konstanten Scheibe. Wähle eine generische Basis x₁,x₂,x₃ des Sternraums V, I=im f₁. Definiere M_*=ker \bar f₂∩ker \bar f₃⊂U, wobei der Balken Projektion modulo I bedeutet, und t=codim_U M_*. Dann

$$l-\rho\le 2t,\qquad h\ge2\rho+\delta+t.$$

Für y∈D sei G_i(y)=[E_y x_i] in U (hier echte normalisierte volle Rückkehr), so dass f_iG_j=f_jG_i. Daraus folgt G₁(D)⊂M_* und für die Projektionen g₂,g₃ nach U/M_* die Relation c₃g₂=c₂g₃, mit c_i:U/M_*→L/I. Der Raum dieser Relationen hat Dimension r_rel=2t−(l−ρ), da die Bilder von c₂,c₃ gemeinsam L/I aufspannen.

**hergeleitet.** Der Kern von y↦(g₂(y),g₃(y)) hat mindestens s−r_rel Dimensionen. Auf diesem Kern landen sämtliche echten Rückkehrbilder in π⁻¹(M_*), Dimension m−t=8−t. Falls s−r_rel≥2, wähle D' zweidimensional darin. P7 verlangt dim Ab(D')≥7: Zwei unabhängige Rückkehrbilder haben je vier Dimensionen durch SN und schneiden sich nach QS/I1 höchstens eindimensional. Also 7≤8−t. Dieser Nachvollzug braucht weder Sättigung noch Konstanz von R_z noch D₀≠0.

| Nr. | l−ρ | h−2ρ−δ | zulässiges t | r_rel | dim π⁻¹(M_*) | Ergebnis |
|---:|---:|---:|---|---|---|---|
| 14 | 2 | 1 | 1 | 0 | 7 | ganzes D, P7 scharf |
| 15 | 3 | 2 | 2 | 1 | 6 | Teilkern mindestens 1, P7 nicht anwendbar |
| 16 | 4 | 3 | 2 oder 3 | 0 oder 2 | 6 oder 5 | t=2 fällt, t=3 offen |
| 17 | 4 | 2 | 2 | 0 | 6 | D=0 |
| 18 | 4 | 2 | 2 | 0 | 6 | D eine Gerade, P7 fehlt |

**hergeleitet.** Nr. 14: t=1 und r_rel=0 erzwingen Ab(D)⊂b(π⁻¹(M_*)), also dim Ab(D)≤7, P7 gibt Gleichheit. Für jede Basis von D schneiden sich die beiden vierdimensionalen Rückkehrbilder exakt in einer Geraden. Das ist eine zusätzliche Starrheitslage, nicht der Widerspruch (die generische Rückkehr auf D muss nicht konstant sein).

Nr. 15: t=2 und r_rel=1 liefern mindestens eine Gerade im Teilkern. Wäre die ganze zweidimensionale D darin, ergäbe P7 7≤6. Also ist die Abbildung D→Relationsraum surjektiv und der Teilkern genau eindimensional. Der Rückkehrraum dieses einen Kernelements kann vierdimensional sein, innerhalb der sechs Dimensionen.

Nr. 16: t=2 ergäbe r_rel=0, P7 verlangt 7≤6, unmöglich. Bei t=3 ist r_rel=2; falls die Abbildung D→Relationsraum null wäre, würde wiederum P7 (7≤5) widersprechen. Rang eins oder zwei verbleibt. Nr. 17/18: t=2, r_rel=0, kein zweidimensionaler Teilkern; Nr. 18 hat eine volle Rückkehrgerade mit Rückkehrbild in π⁻¹(M_*) der Dimension sechs. Die vierdimensionale Einzelrückkehr widerspricht dem nicht.

**offen (Abbruch für die Ergänzung).** Nr. 14: q=4,5,6 gemäß den Trägerrestriktionen in §7.1, dim S=2, t=1, dim Ab(D)=7. Nr. 15: ebenso, t=2, genau eindimensionaler Teilkern und surjektiver Relationsraum. Nr. 16: ebenso (bei q=4 nur b_*=3 konstant), t=3, Relationsabbildung von Rang eins oder zwei. Nr. 17: q=4,5,6 mit den entsprechenden Träger-/Hüllenrestriktionen, t=2, s=0. Nr. 18: dieselben q-Werte, t=2, s=1 und volle Rückkehr in den Sechserraum. In allen fünf Fällen Δ=1, R_z nichtkonstant; kein Beweis, dass eine der Lagen möglich ist. Ansatz 1 und 2 erschöpft.

## 8. Prüfpflicht, Abbruch und Übergabe

**hergeleitet (Bilanz).** 11/18 zugewiesene Zustände ausgeschlossen, sieben offen. Die ursprünglichen sieben Muster sind vollständig mit Zahlen übertragen; die weiteren Ausschlüsse sind Nr. 9, 10, 11, 13. Die fünf Ergänzungen wurden nicht übergangen. Bei Nr. 16 wurde zusätzlich der Sternzweig t=2 ausgeschlossen.

**offen (Gegenleseschwerpunkte, in dieser Reihenfolge).**

1. HH (§5.1): Konstante Hülle vs. tatsächlicher Produktdualraum; insbesondere Wahl des generischen Ankers, dimensionsgenaue Projektion HR, ROOT auf ℒ⁺, Wurzel-Starrheit und Q20 bei Hüllenrang sechs. Der allgemeine Hüllenschluss könnte auch in anderen Paketen nützlich sein. Er wird hier für den Ausschluss Nr. 9–11 bei q=4 bzw. 5 und für die Restzustände benötigt.
2. QZ (§5.2): POL-Z mit den auf der Scheibe vollständig annullierten Originalzeilen; char 2 und die Einschränkung der alternierenden Funktionale. Ohne AZ ist kein solcher Schluss benutzt. Dies ist der neue Ausschluss des letzten q=5-Zweigs von Nr. 9, und liefert weitere notwendige Bedingungen in §7.1.
3. §6.1: Rang-eins-VAR auf H_v, Konstanz des rechten Trägers auch bei nichtstabilem, nur eindimensionalem S. Im Extremalfall muss die Schnittrechnung über zwei unabhängige Transzendente stattfinden, nicht über zwei möglicherweise zufällig gleiche Spezialisierungen.
4. §6.3: Bei g=2,b_*=1 genügt die konstante Gerade G^c zur Konstanz des ganzen rechten Trägers. Bei g=1 fehlt genau diese Gerade; keine unzulässige Übertragung.
5. §7.2: Generischer Anker, Abgrenzung von der Scheibenrechnung; P7 auf einem wirklichen zweidimensionalen Teilkern, keine Verwechslung mit D₀.

**offen (gezielte nächste Aufgaben, nicht ausgeführt).** Für Nr. 8 wäre ein Ausschluss zweidimensionaler G_z mit voller vierdimensionaler Hülle und eindimensionaler konstanter Rückkehr in der ρ=q=5-Scheibe der präzise nächste Schritt. Für Nr. 12 ist die verbleibende Schwierigkeit ein einzelner beidseits bewegter Ergänzungspencil, dessen rechte Koeffizienten auf jedem Viererkern unabhängig bleiben. Für Nr. 14 ist die scharfe P7-Gleichheit besonders konkret; bei Nr. 16 der Rangblock t=3. Nr. 17/18 benötigen einen Rückkehr-/Sternschluss auch ohne zweidimensionalen Kern. Diese Angaben sind eine Übergabe, keine dritten Angriffe.

**Abbruchregel eingehalten:** gemeinsame vorbereitende Reduktionen (SB, CS, PZ, FR/SV) sind keine separaten Angriffe. Bei den Musterprofilen die bekannten stabilen/nichtstabilen Alternativen; bei Nr. 8–11 die Träger-/Hüllenrechnung und gegebenenfalls eingeschränkte Quadrikeninjektivität; bei Nr. 12/13 die Trägerrechnung und ggf. HH; bei den Ergänzungen die Scheiben-/Hüllenrechnung und der generische Teilkern. Keine weiteren Versuche nach den offenen Restlagen. Nur lesender Zugriff auf das Repo, keine Kontaktaufnahme oder Einreichung. Kein externes Rechenzertifikat und keine unabhängige Formalisierung dieses Berichts.
