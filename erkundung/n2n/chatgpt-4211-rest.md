Außerhalb der Stufen, ungeprüft, kein Status.

# ⟨4,2,11⟩ bei Länge 68 — Ausschluss der 24 Profile

## 0. Ergebnis

**hergeleitet (relativ zu den bezeichneten Eingängen): Alle 24 Profile fallen, darunter alle 16 nach dem zusätzlichen Schlupf-null-Filter.** Unter der übernommenen Vollständigkeit des Familien-/HK-Filters und der vorhandenen Untergrenze 68 folgt für jeden Körper K

$$\boxed{R_K(\langle4,2,11\rangle)\ge69.}$$

**hergeleitet.** Drei Besonderheiten des Transfers nach m=11:

- Bei Schlupf eins und q=6 ist der konstante rechte Annulator der Zweierscheibe nur eindimensional. Bei den zwei nichttrivialen δ=0-Profilen mit s=4 reichen die Trägerbilanz und EXT aus; der komplizierte LAST-Fall aus m=10 entsteht nicht. Bei den zwei δ=1-Profilen mit s=2 bzw. 3 erzwingt q=ρ=7 zusammen mit VZ die Konstanz des gesamten Dualraums, nicht bloß eine freie Rückkehr auf s Dimensionen.
- Bei (6,12,16,1,3) ist γ=1 numerisch nicht ausgeschlossen. Aber Δ=2 und die beiden Sättigungen sind erzwungen, unabhängig von γ. Der Konduktor hat Startdimensionen 12,7 und erreicht 5,3. K7 und eine Koordinate genügen eine Stufe früher als in den größeren Fällen.
- Bei δ=2 ist die feste Bildebene aus 4212 §5 mit Rangblock 5 statt 6 konstruierbar. Der Quotienten-Koszul-Kern ist null, und die PW-Bilanz liefert wieder exakt Kodimension zwei. Der daraus folgende invariante Raum ist mit SN unvereinbar.

**offen (Prüfpflicht).** Dies ist eine neue Prosa-Herleitung, keine unabhängige Gegenlesung und keine Lean-Formalisierung. Insbesondere die Vollständigkeit der 24er-Liste wird übernommen; die Rechnung des Begleitchats ist nicht selbst Beweis. Keine Behauptung des exakten Ranges 69, kein Statuswechsel.

## 1. Lesestand und Eingänge

**übernommen (GitHub).** Lesestand: abgefragter Kopf von `main` am 15.12.2026, [`6afa68dea10a80f61af731287bf7fd84d7756cc3`](https://github.com/Justus42/matmul-rank-n2m/commit/6afa68dea10a80f61af731287bf7fd84d7756cc3). [Auftrag](https://github.com/Justus42/matmul-rank-n2m/blob/6afa68dea10a80f61af731287bf7fd84d7756cc3/erkundung/n2n/auftrag-chatgpt-4211-rest.md), Blob `f0e6accfa88ce2ece60455ad4fd6e519f8dbd12e`. Alle Pfade unten beziehen sich auf `erkundung/n2n/` an diesem Commit. Nur lesender Zugriff.

**übernommen (Quellen und verwendete Teile).**

- `begleitchat-hk-teilraum/ausgabe.txt`, Abschnitt m=11, 32 → 24; `ausgabe_klein.txt`, m=11, 32 → 16, und `rest_klein.py`. Die Liste und den HK-Eingang übernehme ich, den zusätzlichen Filter rechne ich in §3 nach.
- `chatgpt-familie-4m-einheitlich.md`, §§1–3, sowie `opus-gegenlesung-familie-4m.md`, insbesondere §§2–4, 9: G1, SB, RH, PZ+, BLOCK und ENV. Nicht verwendet wird Lemma 1 als Satz für m=11 (seine Schlupfabschätzung setzt m≥15 voraus); die vorgelegte Restliste hat ohnehin Schlupf höchstens zwei.
- `chatgpt-4215-letztes-profil.md` §3 und `opus-gegenlesung-4215.md`, Prüfpunkte 1–4: HK, P-sub, Qshort und der HK-Filter.
- `chatgpt-4212-rest.md`, §§1–5: die m-Formen der Konstanz-/Trägerargumente, der Konduktorbilanz sowie die neue Ebene bei δ=2. Die Herleitungen für m=11 werden unten ausdrücklich mit den neuen Zahlen ausgeführt; ein unabhängiges Urteil zu 4212 wird nicht als Eingang behauptet.
- `chatgpt-4213-rest.md`, §§2–4, `chatgpt-4214-rest.md`, §§2–3, und `opus-gegenlesung-4213-4214.md`, §§0–7 (beide Urteile tragen): DM, PW*, KQ, W2, K7, CS-Z und FR-konstant.
- `chatgpt-4210-schlupf-eins.md` §§2–3, `chatgpt-4210-rho7.md` §§2–3 und `opus-gegenlesung-4210-rho7.md`: SV/STR, CS, VZ, RP, DC, FR-proj, EXT. Die m=10-spezifische Schlussrechnung LAST wird nicht übernommen.
- `chatgpt-4210-rest6-kopplung.md` in der Fassung, die in 4212 und den Gegenlesungen verwendet wird, und `opus-gegenlesung-4210-rest6.md` §§0–7: KL, SL, R3, SAT, DM, PW*, KQ, W2, K7. Die Gegenlesung sagt ausdrücklich, dass bei den dortigen Ausschlüssen γ, KT und Komplementarität nicht eingehen. Keine Verwendung der alten 238er-Liste.

**übernommen (Normalform, Familie §1, G1).** Wegen der Untergrenze $6m+2$ für m≥10 wäre eine Zerlegung der Länge 68 minimal und nulltermfrei. Nach algebraischem Abschluss der Konstanten k und Übergang zu $F=k(z)$ gelten die ursprünglichen linearen Pencils $a_t=A_t+zC_t$, $b_t=B_t+zJ_t$ und die vier Brent-Identitäten

$$ W(ab)=0,\qquad W(\dot a b)=I,\qquad W(a\dot b)=-I,\qquad W(\dot a\dot b)=0.\tag{B4}$$

Hier $X=F^4,Y=F^{11}$; $M_z(x\otimes y)=(a_t(x)b_t(y))_t$; $R_z=(\ker M_z)^\perp$. Für eine generische Einheitsrichtung $x_0$ setze $u=a(x_0),q_x=a(x)/u,A=q_X,B=b(Y),P=AB,\widehat W=W\operatorname{diag}(u),\mathcal K=\ker\widehat W,\mathcal N=\mathcal K^\perp$. Es gilt $1\in A$, $\dim A=4$, $\dim B=11$, $\dim P=11+l$, $\dim\mathcal K=24$, $\dim\mathcal N=44$, $P\subseteq\mathcal K$. Produkte sind komponentenweise, Raumprodukte deren linearer Spann. (SN): Für $0\ne a\in A,0\ne b\in B$ gilt $ab\ne0$; äquivalent ist $M_z(v,-)$ für jede Nichtnullrichtung v injektiv. SN wird nicht auf künstlich erweiterte Eingaberäume ausgedehnt.

**übernommen (Sternnormalform).** $D=\{y:Ab(y)\subseteq B\}$, $s=\dim D$, $U=Y/D$, $V=X/Fx_0$, $L=P/B$. Für $x\in V$ ist $f_x:U\to L$ der Stern. Die Sterne haben gemeinsamen Kern null; ihre Bilder spannen L. Setze $j=11-s-\rho$. Für generisches x hat $f_x$ Rang ρ und $\dim f(V,\ker f_x)=\delta$. Für eine Basis $x_1,x_2,x_3$ von V schreibe $f_i=f_{x_i}$, $I_i=\operatorname{im}f_i$. Der Operator

$$H(v_1,v_2,v_3)=(f_2v_1+f_3v_2,-f_1v_1+f_3v_3,-f_1v_2-f_2v_3)$$

hat Rang h. Die echte Rückkehr $E_y$ für $y\in D$ erfüllt $b(E_y x)=q_x b(y)$. Mit $G_i(y)=[E_y x_i]\in U$ gilt $f_iG_k=f_kG_i$. Setze $D_0=\bigcap\ker G_i$, $d_0=\dim D_0$. Aus HK folgt $s-d_0\le3(11-s)-h$. Qshort und P-sub geben für $d_0>0$ die Schranke $d_0+9\le11$ und für $d_0\ge2$ die Schranke $d_0+5\le s$. Insbesondere ist $d_0\le2$, und $d_0=2$ setzt $s\ge7$ voraus. Alle diese Aussagen sind aus 4215 §3 / Gegenlesung übernommen, nicht eine Annahme $D_0=0$.

**übernommen (P5, 4212 §1; 4215 §3).** Falls $s\ge2$, gilt

$$p_*:=\dim\sum_iG_i(D)=\dim Ab(D)-s\ge5.\tag{P5}$$

Die Mehrkernschranke gilt auf beliebigen Teilräumen von D und verlangt keinen Wert von $d_0$.

## 2. Vollständige Zustandstabelle

**übernommen:** die Fünftupel aus `ausgabe.txt`, m=11. **hergeleitet:** Schlupf $\upsilon=l+6-h$, j, notwendige Zustandsreduktionen, Werkzeuge und Ausschlüsse. Nummern bleiben in der Reihenfolge von `ausgabe.txt`.

Zustände: C = $\Delta=0$, konstantes $R_z$; S = nach Ausschluss des konstanten Falles $\Delta=1,\gamma\in\{0,1\},\epsilon=0$ auf einer geeigneten konstanten Zweierscheibe; T = $\Delta=2,\gamma=0,\epsilon=2$; T' = $\Delta=2,\gamma\in\{0,1\},\epsilon\in\{1,2\}$, stets $\epsilon\le2-\gamma$. T und T' beinhalten beide $\eta_1=\eta_2=0$. Bei S und T' sind die in der Tabelle angegebenen q die numerisch zulässigen Werte; keine Behauptung ihrer Realisierbarkeit.

| Nr. | $(\rho,l,h,\delta,s)$ | υ | j | Zustand; q | Werkzeug | Ergebnis |
|---:|---|---:|---:|---|---|---|
| 1 | (4,6,10,1,5) | 2 | 2 | T; 4 | KL, DM, PW, Kette n=9, K7 | ausgeschlossen |
| 2 | (5,9,13,1,4) | 2 | 2 | T; 4–5 | KL, DM, PW, Kette n=8, K7 | ausgeschlossen |
| 3 | (5,10,14,1,4) | 2 | 2 | T; 4–5 | KL, KQ/W2 | ausgeschlossen |
| 4 | (5,10,14,1,5) | 2 | 1 | T; 4–5 | SL: Gerade oder Ebene, KQ/W2 bzw. P5 | ausgeschlossen |
| 5 | (5,11,15,1,4) | 2 | 2 | T; 5 | KL, trivialer Quotienten-H-Kern, P5 | ausgeschlossen |
| 6 | (5,11,15,2,2) | 2 | 4 | T; 5 | feste Bildebene, DM/PW, Invarianz | ausgeschlossen |
| 7 | (5,11,15,2,3) | 2 | 3 | T; 5 | wie Nr. 6 | ausgeschlossen |
| 8 | (6,8,13,0,5) | 1 | 0 | C oder S; 6 | FR, Nullverlust | ausgeschlossen |
| 9 | (6,12,16,1,3) | 2 | 2 | T'; ε=1: 6; ε=2: 4–6 | SAT unabhängig von γ, Kette n=7, K7 | ausgeschlossen |
| 10 | (6,13,17,1,3) | 2 | 2 | T; 4–6 | KL, KQ/W2 | ausgeschlossen |
| 11 | (6,13,17,1,4) | 2 | 1 | T; 4–6 | SL: Gerade oder Ebene, KQ/W2 bzw. P5 | ausgeschlossen |
| 12 | (7,11,16,0,4) | 1 | 0 | C oder S; 6–7 | CS, FR, RP/EXT | ausgeschlossen |
| 13 | (7,12,17,0,4) | 1 | 0 | C oder S; 6–7 | CS, FR, RP/EXT | ausgeschlossen |
| 14 | (7,13,18,0,4) | 1 | 0 | C oder S; 7 | FR, Nullverlust | ausgeschlossen |
| 15 | (7,13,18,1,2) | 1 | 2 | C oder S; 7 | SV, VZ, voller Träger | ausgeschlossen |
| 16 | (7,13,18,1,3) | 1 | 1 | C oder S; 7 | wie Nr. 15 | ausgeschlossen |
| 17 | (7,13,19,1,2) | 0 | 2 | C | SV: 20>18 | ausgeschlossen |
| 18 | (7,13,19,1,3) | 0 | 1 | C | FR/SV | ausgeschlossen |
| 19 | (7,13,19,2,0) | 0 | 4 | C | SV: 20>15 | ausgeschlossen |
| 20 | (7,13,19,2,1) | 0 | 3 | C | SV: 20>15 | ausgeschlossen |
| 21 | (7,13,19,2,2) | 0 | 2 | C | SV: 20>15 | ausgeschlossen |
| 22 | (7,13,19,2,3) | 0 | 1 | C | FR/SV | ausgeschlossen |
| 23 | (8,12,18,0,3) | 0 | 0 | C | FR: 12>11 | ausgeschlossen |
| 24 | (8,13,19,0,3) | 0 | 0 | C | FR: 12>11 | ausgeschlossen |

**hergeleitet (Zustände).** Die Dualbilanz SB aus Familie §3.1 lautet mit $\lambda=13-l$, $D^\vee=(A\mathcal K)^\perp$ und $D^\vee\subseteq AD^\vee\subseteq H^\vee$ (letzteres identifiziert mit $R_z$):

$$\Delta+\eta_1+\eta_2=\upsilon,\qquad \Delta=\dim H^\vee-\dim D^\vee,\quad \gamma=\dim AD^\vee-\dim D^\vee.$$

Alle Defekte nichtnegative ganze Zahlen. Nach PZ+ und Lemma 2 der Familie gibt es für $\Delta\le2$ eine konstante Zweierscheibe mit Sternrang q und Hüllenzuwachs ε, für die

$$q+\epsilon\ge6,\quad 0\le l-q\le4\rho-22+4\epsilon,\quad q\le\rho,\quad 0\le\epsilon\le\Delta-\gamma.$$

Für $\Delta\le1$ gibt es eine solche Scheibe mit ε=0. Bei sämtlichen zehn Schlupf-zwei-Profilen ist $l>5\rho-22$; deshalb gilt Δ=2, also η₁=η₂=0. Bis auf Nr. 9 gilt sogar $l>5\rho-18$, also ε=2 und γ=0. Bei Nr. 9 ist $l=5\rho-18=12$, weshalb diese zweite Verschärfung NICHT zulässig ist. Aus ε=1 folgt dort q=6; ε=2 erlaubt q=4,5,6. Für Schlupf eins folgt mit ε=0: $q\ge6$ und $q\ge l-4\rho+22$. Bei Nr. 8 ist q=6, bei Nr. 12–13 q=6 oder 7, bei Nr. 14–16 q=7. Die Tabelle gibt damit nur notwendige Zustände an.

## 3. Schlupf null und der konstante Zweig bei Schlupf eins

**übernommen (FR, SV/STR; 4212 §2, Familie RH, 4210-Schlupf-eins §2.1, Gegenlesung 4213/4214 §7).** Wenn $R_z$ konstant ist, gelten

$$4s\le m,\qquad 3m-l\le3(\rho-\delta).\tag{FR,SV}$$

Zur Reichweite: Wähle den Anker generisch konstant. Die aktiven Wurzelfaktoren $d_t=b_t(z_t)$ aus den ursprünglichen Pencils spannen einen rechten Raum J, dessen Formen die generischen Sternkerne annullieren. Koeffizientenvergleich im Graphen des variierten Kerns zeigt, dass sie auch den δ-dimensionalen Bildanteil im Rangblock annullieren, somit $\dim J\le\rho-\delta$. Die gemischten Formen spannen modulo $R_z$ den ganzen Syzygiedualraum und liegen modulo $R_z$ in $X^*\otimes J$. Der Schnitt mit $R_z$ hat Dimension mindestens $\dim J$ (Wurzelprodukte). Das gibt $3m-l\le3\dim J$. Da J den Rückkehrkern D annulliert, wird die Rückkehr auf $X\otimes D$ injektiv. Diese beiden Folgerungen verwenden keinen besonderen m-Wert und keine Annahme an $D_0$.

**hergeleitet.** Bei υ=0 ist Δ=0, daher Konstanz. Nr. 17–18 scheitern an $33-13=20>3(7-1)=18$; Nr. 19–22 an $20>3(7-2)=15$; Nr. 23–24 an $4\cdot3=12>11$. Damit sind exakt die acht vom Begleitchat entfernten Profile ausgeschlossen. Kein Vertrauen in `rest_klein.py` als Beweis nötig. Bei Nr. 8 und 12–14 mit υ=1 scheitert jeder konstante Zweig an $4s\ge16>11$; bei Nr. 15–16 an $20>18$. Im Folgenden ist $R_z$ also nicht konstant und Δ=1.

## 4. Schlupf eins, sechs Profile

### 4.1 Gemeinsame Reduktion: konstante Zweierscheibe, Nullverlust

**übernommen (CS-Z, 4213 §3.2, Gegenlesung §6; Schlupf-eins §3.1; 4212 §3).** Bei Δ=1 und nichtkonstantem $R_z$ gibt es einen konstanten linken Träger $S\subset X^*$, $1\le\dim S\le2$, mit $R_z=R^c+(R_z\cap(S\otimes Y^*))$, wo $R^c$ der maximale konstante Anteil ist. Wähle eine konstante Zweierscheibe $Z\subseteq S^\perp$, setze $S_Z=Z^\perp$ und $G_z=R_z\cap(S_Z\otimes Y^*)$. Dann $R_Z=R^c|_{Z\otimes Y}$ konstant und $R_z=R^c+G_z$. Die Scheibe hat q wie in §2 und $g=\dim G_z=l-q$.

**übernommen (FR-V, SLICE, DC, FR-proj, VZ; 4210-Schlupf-eins §3.2, Rho7 §§2–3, 4212 §3).** Für jede konstante Richtung $v\in Z\setminus0$ ist der Scheibenkern $N_v$ konstant von Dimension $11-q$; die freie Scheibenrückkehr identifiziert den konstanten Raum $Y_0$ mit $Z\otimes D_q$, $\dim D_q=11-q$, so dass $N_v=v\otimes D_q$ (auch für nichtkonstante Richtungen). Der volle Rückkehrkern $D(v)$ liegt in $N_v$ und hat mindestens Dimension s, auch für spezielle v: die lineare Hilfsabbildung auf $(y,y'_1,\ldots,y'_4)$ mit Komponenten $M_z(x_i,y)-M_z(v,y'_i)$ hat nach SN Kern isomorph zu $D(v)$, dessen Dimension oberhalbstetig ist. Keine Division durch $a_t(v)$.

Setze $B_z=\operatorname{span}\{r(x,-):r\in G_z,x\in X\}$, $\bar B_z=B_z|_{Y_0}$. Aus $R_z=R^c+G_z$ und $G_z(v,Y)=0$ folgt $D(v)=D^c(v)\cap B_z^\perp$, wo $D^c(v)$ der konstante volle Rückkehrkern bezüglich $R^c$ ist, enthalten in $N_v$. Kontraktion von $R^c$ an v ist wegen SN surjektiv auf $Y^*$ (sie stimmt mit der von $R_z$ überein). Ist also $\bar B_z$ konstant, so ist auch $D(v)$ konstant und die volle Rückkehr auf diesem Raum konstant. Sie ist injektiv auf $X\otimes D(v)$ (FR-konstant). Der Nachweis benutzt B4: bei einer konstanten Relation der Rückkehr liegt die Relation im Kern von $M_z$. Eine statische linke Zeile liefert dort auch gemischte Auswertung null. Bei $a_t(v)=0$ gilt $b_t|_{D(v)}=0$; andernfalls, auf einer bewegten linken Zeile, ist $b_t(y)/a_t(v)$ für konstantes y konstant, weil dessen Produkte mit 1 und z beide linear-polynomial sind. Koeffizientenvergleich zeigt wieder gemischte Auswertung null. B4 erzwingt die triviale Relation. Folglich $4s\le11$.

**hergeleitet (VZ in m=11).** Für jede x gilt $\dim\{r(x,-)|_{N_v}:r\in G_z\}\le\rho-q$. Dies ist die gegengelesene VAR-Anwendung auf den Dualstern: Schur-Komplement der Linearkombination eines Rang-q-Sterns mit einem weiteren Stern, dessen generischer Rang höchstens ρ ist. Bei q=ρ folgt daher $B_z\subset J_0:=Y_0^\perp$, $\dim J_0=2q-11$. Insbesondere ist $\bar B_z=0$ konstant.

- Nr. 8: q=6, Nullverlust, $4s=20>11$.
- Nr. 12, 13 bei q=7 sowie Nr. 14: Nullverlust, $4s=16>11$.
- Nr. 15–16: q=7=ρ, aber der Rückkehrschluss allein genügt bei s=2 nicht. Hier gilt $\dim J_0=3$, $g=l-q=6$. Aus VZ folgt $G_z\subseteq S_Z\otimes J_0$, und beide Seiten haben Dimension sechs. Also $G_z=S_Z\otimes J_0$ konstant. Dann $R_z=R^c+G_z$ konstant, Widerspruch zu §3 (SV). Dies benutzt nicht j=0 und gilt für beide δ=1-Profile.

Damit bleiben in Schlupf eins ausschließlich Nr. 12–13 bei q=6. Nun $s=4$, $g=5$ bzw. 6, $\dim Y_0=10$, $\dim J_0=1$.

### 4.2 Nr. 12–13, q=6: nichtstabiler Zweig (Ansatz 1)

**hergeleitet.** Ist $\dim S=1$, gibt es sogar eine konstante Dreierscheibe in $S^\perp$ (CS-Z gilt auch auf ihr). Deren Rückkehrkern hat mindestens Dimension s=4, aber RH liefert $3\cdot4\le11$, Widerspruch. Sei daher $\dim S=2$, $Z=S^\perp$.

**übernommen (BLOCK, CS und RP, gegengelesen in Rho7 §2, 4213/4214 Gegenlesung §6; Übertragung in 4212 §3.4).** Im nichtstabilen Zweig $AD^\vee=H^\vee$ gibt es genau einen Ausnahmeblock mit linker Pencilebene. Bei konstantem S von Dimension zwei liegen die ursprünglichen Pencils dieses Blocks in S. Bezeichne den rechten Spann ihrer Pencils mit $J_z$ und dessen konstanten Anteil mit $J_c$. RP gibt einen Endomorphismus T von Y mit $\dot b_t-b_t T\in J_c$ auf dem Block. Der zugehörige Funktionalraum $R_I$ liegt deshalb in $S\otimes J_c$: Für $h^\vee=\phi\widehat W$ auf dem Block getragen,

$$\phi(x,y)=-\langle h^\vee,q_x\dot b(y)\rangle=-\langle h^\vee,q_x(\dot b-bT)(y)\rangle,$$

weil $h^\vee\perp P$. Alle ursprünglichen Produktzeilen des Blocks liegen in $G_z$, also $J_c\subset B_z$. Da $G_z=(R^c\cap(S\otimes Y^*))+R_I$, ist $B_z$ die Summe des konstanten rechten Trägers des ersten Summanden und $J_c$. Beide Inklusionen folgen aus der obigen Darstellung bzw. aus $J_c\subset B_z$. Damit ist $B_z$ konstant. FR-proj/FR-konstant aus §4.1 liefert $16\le11$, Widerspruch. Kein m=10-spezifischer Schritt und keine Annahme an $D_0$.

### 4.3 Nr. 12–13, q=6: stabiler Zweig (Ansatz 2)

**übernommen (Rho7 §3.1, EXT).** Bei $AD^\vee=D^\vee$ und nichtkonstantem $R_z$ ist $G^c=R^c\cap(S\otimes Y^*)$ konstant von Dimension g−1. Schreibe $b_* =\dim B_z$, $p=\dim\bar B_z$. Da $D(v)\subset N_v$ mindestens Dimension 4 hat und $B_z$ annulliert, gilt auf jeder Richtung v der Auswertungsrang höchstens $(11-6)-4=1$. Zwei unabhängige Richtungen geben $p\le2$. Damit

$$\left\lceil g/2\right\rceil\le b_*\le p+\dim J_0\le3.$$

**hergeleitet.** Für g=5 oder 6 erzwingt das $b_*=3,p=2,J_0\subset B_z$. EXT gibt $\bar B_z=Z^*\otimes T_z$ mit $\dim T_z=1$: Die beiden Auswertungsräume an einer Basis haben je Dimension eins, und deren direktes Produkt wird ganz angenommen. Die Auswertung an der Summe hat Rang höchstens eins; daher sind die beiden rechten Geraden identisch. Ist $T_z$ konstant, widerspricht FR-proj. Ist sie nicht konstant, so haben die beiden Geraden über unabhängigen Transzendenten z,w Schnitt null (Gleichheit würde durch reduzierte Zeilenstufenform Konstanz über k erzwingen). Deshalb $B_z\cap B_w\subseteq J_0$ und $\dim(B_z\cap B_w)\le1$. Aber

$$G^c\subseteq S\otimes(B_z\cap B_w)\quad\Longrightarrow\quad g-1\le2,$$

im Widerspruch zu $g-1=4$ bzw. 5. Beide Profile fallen. Die stabilen/nichtstabilen Zweige sind die zwei Ansätze für Nr. 12–13; die Nullverlustreduktion ist gemeinsame Vorbereitung, kein dritter Ansatz.

## 5. Schlupf zwei, δ=1: acht Profile

### 5.1 Gemeinsame Quotientierung und die beiden Sättigungen

**hergeleitet (aus SB, wie 4213/4214 und deren Gegenlesung §3).** Bei allen zehn Schlupf-zwei-Profilen gilt Δ=2, η₁=η₂=0. Die Multiplikationssurjektionen liefern daher die Isomorphismen

$$ AP/P\cong L^3/\operatorname{im}H,\qquad A\otimes(\mathcal K/P)\cong A\mathcal K/AP.\tag{SAT}$$

Im ersten Fall ist der Kern mindestens $\operatorname{im}H$, im zweiten mindestens null; die Dimensionsgleichheiten der Budgets erzwingen jeweils Exaktheit. Insbesondere braucht SAT nicht γ=0. Dies ist der entscheidende Punkt für Nr. 9, bei dem der Hüllenzuwachs nicht notwendig zwei beträgt. Der geometrische Hüllenschritt wird nach Bestimmung von Δ nicht weiter benutzt.

**übernommen (KL, Rest6 §2.1, Gegenlesung §2; 4212 §4.1).** Bei δ=1,j=2 gibt es eine feste Gerade $C\subset L$ und $U_C=V^*\otimes C\subset U\subset V^*\otimes L$ mit $\dim U_C=3$, $f_x(U_C)=C$ und $\ker f_x\subset U_C$ für generisches x. Die Sternraumdarstellung ist injektiv, da der gemeinsame Sternkern null ist. KL benutzt nur die Dimension drei von V und die Kern-/Bildwerte j=2,δ=1. Keine Hypothese über $D_0$ oder m.

**hergeleitet.** Für die Quotientensterne $f'_x:U'=U/U_C\to L'=L/C$ gilt generische Injektivität: Bei $f_x(u)\in C$ subtrahiere einen Vektor aus $U_C$ mit gleichem Bild. Es gilt $\dim U'=\rho-1$, $\dim L'=l-1$. Die drei Sternfunktionale auf $U_C$ erzeugen $C^3$ unter H; daher

$$\operatorname{rk}H'=h-3,\quad \kappa:=\dim\ker H'=3\rho-h.\tag{H'}$$

Dies gilt auch im j=1-Geradenfall aus §5.4: Dort sind zwei unabhängige Sternfunktionale auf dem zweidimensionalen $U_C$ vorhanden. Nach Basiswechsel ist das dritte null; direkt aus den drei Komponenten des Operators H folgt dann die Surjektivität nach $C^3$ auf $U_C^3$.

**hergeleitet (Nr. 5).** Hier κ=15−15=0. Die kommutierenden Rückkehrtupel $(G_3,-G_2,G_1)$ liegen modulo $U_C$ im Kern von H'. Also liegen sämtliche $G_i(D)$ in $U_C$ (Dimension drei), im Widerspruch zu P5 ($s=4$). Kein zweiter Ansatz. Insbesondere muss bei diesem Profil nicht fälschlich eine Gleichheit in R3 angenommen werden.

### 5.2 Dreiebenenbilanz und Konduktor in Kodimension eins

**hergeleitet (R3, m-freier Nachvollzug nach 4213 §4.1, 4212 §4.2).** Für Nr. 1–3,9–10 sowie die Geradenfälle der Nr. 4 und 11 betrachte eine generische Basis von V. Sei $d_{\rm pair}=\operatorname{rk}(f'_2\bmod I'_1)$, $I'_1=\operatorname{im}f'_1$, und τ der Rang der gestapelten Abbildungen $(f'_2\bmod I'_1,f'_3\bmod I'_1)$. Die beiden generischen Paarverluste sind gleich. Die drei Bilder spannen $L'$, so dass $l-\rho\le2d_{\rm pair}$. Für ein Kerntupel des Quotienten-H ist seine dritte Komponente in der Nullmenge der gestapelten Abbildungen; aufgrund der Injektivität von $f'_1$ bestimmt diese Komponente die übrigen beiden. Also $\kappa\le(\rho-1)-\tau$. Es folgt

$$\lceil(l-\rho)/2\rceil\le d_{\rm pair}\le\tau\le h-3-2(\rho-1)=l-2\rho+3.\tag{R3}$$

In allen sieben genannten (Teil-)Fällen sind die äußeren Werte gleich. Da die gemeinsame Gerade C in beiden ursprünglichen Bildern liegt, ist $\dim(I_1+I_2)=\rho+d_{\rm pair}$.

**hergeleitet (DM in m=11, auch für §6 verwendbar).** Wähle $M=\langle1,q_1,q_2\rangle\subset A$. SAT impliziert $M\mathcal K\cap AP=MP$ und $\dim((M\mathcal K+AP)/AP)=3\lambda$, denn die Multiplikation auf $A\otimes(\mathcal K/P)$ ist injektiv. Weiter gilt $AP/MP\cong L/(I_1+I_2)$: In $L^3/\operatorname{im}H$ werden die ersten beiden Komponenten durch M getötet, die dritte Projektion von $\operatorname{im}H$ ist $I_1+I_2$. Mit $(J:M)=\{v:Mv\subseteq J\}$ erhält man

$$\begin{aligned}
d_M&:=\dim(\mathcal N:M)=68-\dim M\mathcal K\\
&=(11+l-2)+(13-l)+l-\rho-d_{\rm pair}\\
&=22+l-\rho-d_{\rm pair}.\tag{DM}
\end{aligned}$$

Die zweite Zeile benutzt $\dim D^\vee=11+l-2$ und die beiden Budgets. Bei Gleichheit in R3 ist $d_M=19+\rho$. Die Formel ist unabhängig von γ und $D_0$.

**hergeleitet (PW/UP, Nachvollzug nach 4213/4214 und Gegenlesung §3).** Setze $E_0=(P:A)$, $c=\dim E_0-11$. Es gilt $B\subseteq E_0\subseteq P$. Aus $C^3\subset\operatorname{im}H$ und der ersten SAT-Gleichheit folgt, dass jeder Lift von C nach P in $E_0$ liegt: Die Multiplikationsabbildung auf $L^3$ tötet jeden einzelnen C-Eintrag, also liegt jedes $q_i$-Produkt des Lifts wieder in P. Damit c≥1. Sei $z_M=\dim(E_0:M)$. Die Räume $\mathcal K/E_0$ und $E_0^\perp/\mathcal N$ sind perfekt gepaart, beide von Dimension $13-c$. Die beiden Abbildungen

$$ E_0\to(\mathcal K/E_0)^2,\quad t\mapsto(q_1t,q_2t)\bmod E_0,$$
$$ \mathcal N\to(E_0^\perp/\mathcal N)^2,\quad n\mapsto(q_1n,q_2n)\bmod\mathcal N$$

sind wohldefiniert, da $ME_0\subset P\subset\mathcal K$ und daher $M\mathcal N\subset E_0^\perp$. Die Bilder sind bezüglich der perfekten Kreuzpaarung orthogonal, weil $\langle q_1t,q_2n\rangle-\langle q_2t,q_1n\rangle=0$. Dies gilt auch in Charakteristik zwei. Die Rangsumme ist höchstens $2(13-c)$. Damit

$$ (11+c-z_M)+(44-d_M)\le2(13-c),\qquad d_M+z_M\ge29+3c.\tag{PW}$$

Für generisches x sei $Z_x=\{t\in E_0:q_xt\in E_0\}$. Da $Z_x\cap B$ dem Urbild von $E_0/B$ unter einem Stern vom Rang ρ entspricht, folgt

$$\dim(Z_x\cap B)\le11-\rho+c,\qquad z_M\le\dim Z_x\le11-\rho+2c.\tag{UP}$$

Einsetzen von $d_M=19+\rho$ ergibt $29+3c\le30+2c$, also exakt c=1. Alle Abschätzungen sind gleich. Für generische Paare x,w (Ränge ρ, Paarverlust $d_{\rm pair}$) hat $Z_x\cap Z_w$ Dimension $n=13-\rho$, ebenso beide Einzelräume. Fixiere generisches x mit dichter offener Menge zulässiger w; Linearität in w ergibt $Z_x=(E_0:A)=:E_1$. Somit

$$\dim E_0=12,\quad\dim E_1=n=13-\rho,\quad\dim(E_1\cap B)=n-1.$$

Weil $E_0/B=C\subset I_x$, hat das Sternur­bild in B tatsächlich Dimension $11-\rho+1$. Also $E_0=B+E_1$, $E_1\cap B$ ist das Urbild von $U_C$ und $E_0/E_1\cong U/U_C$, $P/E_0\cong L/C$. Die drei induzierten Multiplikationen mit $q_i$ sind exakt die Quotientensterne. Keine Anwendung von SN auf $E_0\setminus B$.

### 5.3 Konduktoriteration (Nr. 1–3,9–10 und die Geradenfälle von Nr. 4,11)

**übernommen (KQ, W2, K7, Rest6 §§2.5–2.9; Gegenlesung §§5–6; 4213/4214 §§4–5 der Gegenlesung).** Setze $E_{-1}=P$ und iteriere $E_{i+1}=(E_i:A)$. Da $1\in A$, sind die Räume absteigend. Mit $V_i=E_{i-1}/E_i$ induzieren die Multiplikationen Sternabbildungen $g_{j,i}:V_i\to V_{i-1}$ mit gemeinsamem Kern null. Für den Lösungsraum $\mathcal S_i$ der kommutierenden Tupel ($g_{j,i}G_k=g_{k,i}G_j$) gilt

$$\dim E_i-\dim E_{i+1}\le\dim\mathcal S_i.\tag{KQ}$$

Denn die Multiplikationsrückkehrabbildung auf $E_i$ hat Kern $E_{i+1}$ und Bild in diesem Lösungsraum. Für i=1 gilt $\dim\mathcal S_1=\kappa$, und bei einer injektiven Richtungsabbildung für einen späteren Schritt gilt $\dim\mathcal S_i\le\dim V_i$ (eine Komponente bestimmt alle anderen).

**übernommen (W).** Aus SN auf $A\times B$ folgt $\dim AB'\ge\dim B'+3$ für $0\ne B'\subseteq B$. Dies ist das koordinatenweise Wachstumslemma, nicht eine Anwendung von SN auf die erweiterte Seite. Da $\dim E_0/B=1$, liefert es für $d=\dim E_{i+1}\ge2$

$$\dim E_i\ge\dim A(E_{i+1}\cap B)\ge d+2.\tag{W2}$$

Bei Gleichheit ist $\dim(E_{i+1}\cap B)=d-1$ und $AE_{i+1}=E_i$. W2 wird nur bei d≥2 und c=1 angewandt.

**hergeleitet (Zahlen).**

| Nr. | $d_{\rm pair}$ | $d_M$ | n | κ | erzwungene Dimensionen ab $E_0$ |
|---|---:|---:|---:|---:|---|
| 1 | 1 | 23 | 9 | 2 | 12,9,7,5,3 |
| 2 | 2 | 24 | 8 | 2 | 12,8,6,4,2 |
| 3, 4 (Gerade) | 3 | 24 | 8 | 1 | 12,8; KQ/W2 widersprechen |
| 9 | 3 | 25 | 7 | 2 | 12,7,5,3 |
| 10, 11 (Gerade) | 4 | 25 | 7 | 1 | 12,7; KQ/W2 widersprechen |

**hergeleitet.** Bei κ=1 liefert KQ $\dim E_2\ge n-1\ge6$, W2 jedoch $\dim E_2\le n-2$. Widerspruch für Nr. 3,10 und die beiden Geradenfälle.

**hergeleitet.** Bei κ=2 liefert KQ $\dim E_2\ge n-2\ge5$; W2 erzwingt Gleichheit. $V_2$ ist zweidimensional und die gemeinsamen Bilder der zugehörigen Sterne spannen mindestens zwei Dimensionen: $\dim(E_1\cap B)=n-1$, also $\dim AE_1\ge n+2$ nach W. Die Sterne auf $V_2$ haben gemeinsamen Kern null. Wären alle vom Rang höchstens eins, so hätten sie entweder eine gemeinsame Bildgerade oder einen gemeinsamen Kern von Kodimension höchstens eins (Rang-eins-Tensoren mit beiden Faktoren unabhängig würden eine Rang-zwei-Summe erzeugen). Beides ist unmöglich. Daher gibt es eine injektive Richtung, $\dim\mathcal S_2\le2$, somit $\dim E_3\ge n-4\ge3$. W2 erzwingt Gleichheit, $AE_3=E_2$ und $\dim(E_3\cap B)=n-5$. Für n=8,9 ist ebenso $V_3$ zweidimensional; die Bilder seiner Sterne spannen $AE_2/E_2=E_1/E_2$ (zweidimensional). Derselbe Schluss liefert $\dim E_4\ge n-6\ge2$; W2 erzwingt Gleichheit und $\dim(E_4\cap B)=n-7$.

**übernommen (K7, Rest6 §2.8, Gegenlesung §6).** Für $0\ne b\in B$ mit $A^2b\subset E_0$ und $\dim E_0/B=1$ gilt $\dim A^2b\ge7$. Externer Eingang ist der lineare Kneser-Satz für den komponentenweisen Produktraum in einer gespaltenen Koordinatenalgebra (Mirandola–Zémor, Theorem 3.3, [arXiv:1501.06419v2](https://arxiv.org/abs/1501.06419v2)). Der m-freie Beweis aus Rest6: Auf dem Träger von b hat A Rang vier (SN). Hätte das Quadrat T dieses eingeschränkten A Dimension höchstens sechs, hätte sein Stabilisator nach Kneser mindestens Dimension zwei. Stabilisatorblöcke zerlegen T direkt in Räume $T_I$ mit skalarem Stabilisator, für die Kneser $\dim T_I\ge2\dim A|_I-1$ liefert. Auf jedem Block hat $A|_I$ Rang höchstens drei (wegen $\dim T_I\le6$). Sobald $\dim T_I\ge2$, trifft $bT_I\subset E_0$ den Raum B nichttrivial; eine nichtnull Form aus A verschwindet auf I, im Widerspruch zu SN. Also sind alle $T_I$ eindimensional, ebenso alle $A|_I$. Zwei Blöcke geben einen zweidimensionalen Raum in $E_0$, dessen nichtnuller Schnittvektor mit B auf höchstens zwei Punktklassen getragen ist, wieder Widerspruch zu SN. Der Satz wird aus den gegengelesenen Arbeiten übernommen, nicht neu extern bewiesen.

**hergeleitet (Ende der drei Ketten).**

- Nr. 1, n=9: $E_4\cap B$ ist zweidimensional. Für jedes nichtnull b darin gilt $A^2b\subseteq E_2$ mit $\dim E_2=7$. K7 erzwingt Gleichheit. Eine Koordinate, an der $E_2$ nicht verschwindet, hat auf dem zweidimensionalen Raum $E_4\cap B$ einen nichtnullen Kernvektor b. Auf dieser Koordinate verschwindet aber ganz $A^2b$, Widerspruch.
- Nr. 2, n=8: $E_4\cap B$ ist eindimensional; für $0\ne b$ darin gilt $A^2b\subseteq E_2$ mit $\dim E_2=6<7$. Widerspruch zu K7.
- Nr. 9, n=7: Nicht blind bis $E_4$ fortsetzen, da die W2-Voraussetzung dort scheitern könnte. Bereits $\dim E_3=3$ und $\dim(E_3\cap B)=2$. Für jedes $0\ne b\in E_3\cap B$ gilt $A^2b\subseteq E_1$ mit $\dim E_1=7$. K7 (da $E_1\subset E_0$) erzwingt $A^2b=E_1$. Dieselbe Koordinatenwahl auf dem zweidimensionalen Raum $E_3\cap B$ liefert den Widerspruch. Das ist der frühere Endschritt, der auch in Rest6 bei n=7 vorkommt; keine Annahme γ=0 wurde verwendet.

### 5.4 Die beiden Einkernprofile Nr. 4 und 11 (j=1,δ=1)

**übernommen (SL, Rest6 §3.1, Gegenlesung §7; 4212 §4.4).** Sei $C'$ der Spann aller generischen Bildgeraden $C_x=f(V,\ker f_x)$, $c'=\dim C'$. Dann ist $U_C=\operatorname{span}_x\ker f_x$ von Dimension $c'+1$ und $U_C\subset V^*\otimes C'$. Generische Auswertung hat Bild $C'$ und Kern der Dimension eins; die Quotientensterne $U/U_C\to L/C'$ sind generisch injektiv. Zur Reichweite: Die generischen Kernlinien sind reine Tensoren, ihr irreduzibler Abschluss wird rational durch Minoren parametrisiert. Wähle eine Basis aus $c'+1$ solchen Tensoren, ein weiteres generisches Element hat alle Koeffizienten ungleich null. Sylvester-Rangungleichung bei Rang eins liefert, dass die ersten Faktoren höchstens einen zweidimensionalen Raum aufspannen; nicht nur eine Dimension, da kein festes Funktional an jeder generischen Richtung verschwinden kann. Insbesondere gibt es eine Richtung $w_0\ne0$ mit $f_{w_0}(U_C)=0$. Diese Klassifikation hängt nicht an m oder $D_0$.

**hergeleitet.** Der Quotient hat Eingabedimension $\rho-c'$; die beiden weiteren Bilder modulo dem ersten spannen $l-\rho$ Dimensionen. Somit $l-\rho\le2(\rho-c')$. Bei Nr. 4 ergibt $5\le2(5-c')$, bei Nr. 11 $7\le2(6-c')$. In beiden Fällen $1\le c'\le2$.

- Falls $c'=1$, gelten die Geradenrechnungen §§5.1–5.3. Die Sternfunktionale auf dem zweidimensionalen $U_C$ spannen zwei Dimensionen, H erzeugt also $C^3$. Mit κ=1 widersprechen KQ und W2.
- Falls $c'=2$, haben die generisch injektiven Quotientensterne Eingabedimension 3 bzw. 4. Der gestapelte Rang der letzten zwei Sterne modulo dem ersten Bild ist mindestens $\lceil(l-\rho)/2\rceil=3$ bzw. 4 (schon ein generischer Paarverlust ist mindestens dieser Wert). Er ist also maximal. Wie in R3 muss die dritte Komponente eines Quotienten-H-Kerntupels in dessen Kern liegen; sie ist null, und wegen Injektivität sind es die anderen beiden ebenfalls. Somit $G_i(D)\subseteq U_C$ für alle i, $\dim U_C=3$, während P5 mindestens fünf verlangt ($s=5$ bzw. 4). Widerspruch. Der alternative Eigenvektorbeweis aus 4212 wird nicht benötigt.

Damit sind beide Einkernprofile in ihren zwei möglichen Zweigen vollständig ausgeschlossen; kein dritter Ansatz.

## 6. Schlupf zwei, δ=2: Nr. 6 und 7

### 6.1 Feste Bildebene statt unzulässiger Verallgemeinerung von KL

**übernommen (maximalrangige Blockform, Familie §2; 4212 §5.1).** Bei diesen beiden Profilen gilt ρ=5,l=11,h=15,δ=2; j=4 bzw. 3, s=2 bzw. 3, $\lambda=2$ (anders als bei m=12, wo λ=0 war). Wähle generisches $f_1$ und identifiziere seinen Rangblock I (Dimension fünf) mit dem ersten Eingangssummanden. Mit $N=\ker f_1$ und $L_0=L/I$ (Dimension sechs) schreibt man

$$f_1=\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad f_i=\begin{pmatrix}A'_i&B'_i\\C'_i&0\end{pmatrix}\quad (i=2,3).$$

Der Nullblock und $C'_iB'_i=0$, $C'_iA'_iB'_i=0$ folgen aus dem verschwindenden Schur-Komplement von $f_1+t f_i$ durch formale Entwicklung des inversen Rangblocks. Kein Charakteristikvorbehalt.

**hergeleitet.** Setze $T=B'_2(N)+B'_3(N)\subset I$, Dimension zwei wegen δ=2. Die gemeinsame Abbildung $(B'_2,B'_3)$ auf N ist injektiv, da der gemeinsame Sternkern null ist. Wegen j≥3 können nicht sämtliche Ergänzungsrichtungen Rang höchstens eins auf N haben; für generische Wahl beider Ergänzungsrichtungen gilt daher $\operatorname{im}B'_i=T$ (Offenheit von Rang zwei; ihre Bilder liegen stets in T). Nun $T\subseteq\ker C'_i$, also $\operatorname{rk}C'_i\le3$. Die beiden Bilder der C-Blöcke spannen aber $L_0$ (Dimension sechs), denn die drei Sternbilder spannen L. Somit haben beide C-Blöcke Rang drei, disjunkte Bilder und $\ker C'_i=T$. Die dritten Schurkoeffizienten geben $A'_i T\subseteq T$. Damit ist

$$C=T\subset I\subset L,\qquad U_C=T\oplus N\subset U$$

eine feste Bildebene mit $f_x(U_C)\subseteq C$ für alle x, Gleichheit für generisches x. Das Urbild von C hat für generische x Dimension j+2; daher ist es genau $U_C$. Die Quotientensterne sind generisch injektiv mit $\dim U'=3$, $\dim L'=9$. Kein Gebrauch von KL für δ=2; die Ebene wurde explizit konstruiert.

### 6.2 Koszul-Kern null, beide Sättigungen und c=2

**hergeleitet.** Die drei Quotientensternbilder spannen $L'$, also ist ihre Summe direkt (Dimension 3+3+3=9). Aus der ersten Komponente von H' folgt für ein Kerntupel $v_1=v_2=0$, aus der zweiten $v_3=0$. Also $\operatorname{rk}H'=9$ und $\ker H'=0$. Das Bild von H hat Dimension 15 und projiziert auf das Bild von H'; sein Schnitt mit $C^3$ hat folglich Dimension sechs, also ist ganz $C^3\subseteq\operatorname{im}H$. Ferner $\dim(I_1+I_2)=2+3+3=8$, also $d_{\rm pair}=3$.

**hergeleitet.** SAT aus §5.1 gilt auch hier, insbesondere das zweite Budget mit λ=2. Aus der ersten Sättigung folgt wie in §5.2, dass $E_0=(P:A)$ das ganze Urbild von C enthält, somit c≥2. DM gilt unverändert, auch bei c=2, und ergibt

$$d_M=22+11-5-3=25.$$

PW und UP in §5.2 wurden ohne die Einschränkung c=1 hergeleitet. Sie liefern

$$29+3c\le d_M+z_M\le25+11-5+2c=31+2c,$$

also c≤2. Folglich c=2 und Gleichheit überall; $\dim E_0=13$, $E_0/B=C$, $z_M=10$. Für generische Paare x,w haben $Z_x\cap Z_w$ und beide Einzelräume Dimension zehn; Variation liefert wie zuvor $E_1=(E_0:A)=Z_x$ von Dimension zehn. Der Sternur­bildraum $E_1\cap B$ hat Dimension $11-5+2=8$. Deshalb $E_0=B+E_1$, $E_1\cap B$ ist das Urbild von $U_C$, und die drei Multiplikationen $E_0/E_1\to P/E_0$ sind genau die Quotientensterne ($3\to9$).

### 6.3 Invarianz und SN (kein W2 in Kodimension zwei)

**hergeleitet.** Für $t\in E_1$ ist das Tupel $(q_it\bmod E_1)_i$ ein kommutierendes Lösungstupel für diese Quotientensterne, denn die Produkte $q_iq_jt$ vertauschen. Deren Koszul-Kern ist null. Somit $q_it\in E_1$ für alle i; es gilt

$$AE_1\subseteq E_1.\tag{INV}$$

**hergeleitet (elementarer Endschritt in der Form von 4212 §5.4).** Ein A-invarianter Raum J mit $\dim J\ge3$ und $\operatorname{codim}_J(J\cap B)\le2$ widerspricht SN. Zerlege die Koordinaten in Punktklassen, indem i,j äquivalent sind, wenn sämtliche Elemente von A dort dieselben Werte besitzen. Weil F unendlich ist, gibt es ein $a_0\in A$, das die verschiedenen Klassen trennt (endlich viele zu vermeidende Hyperebenen). Polynominterpolation in der diagonalen Multiplikation durch $a_0$ ergibt die Projektoren auf die einzelnen Klassen. Diese erhalten J wegen INV, somit ist J die direkte Summe blockgestützter Teilräume. Wähle drei unabhängige Vektoren aus blockgestützten Basen von J, nicht notwendig aus drei verschiedenen Klassen. Ihr dreidimensionaler Spann hat aufgrund der Kodimension höchstens zwei einen nichtnullen Schnittvektor b mit B. Der Träger von b liegt in höchstens drei Klassen; die Einschränkung von A auf diesen Träger hat also Rang höchstens drei. Da $\dim A=4$, existiert ein nichtnulles $a\in A$ mit $ab=0$. Das widerspricht SN auf dem echten Eingabevektor b. Insbesondere ist keine SN-Eigenschaft für einen beliebigen Vektor aus J vorausgesetzt.

**hergeleitet.** Wende den Schluss auf $J=E_1$ (Dimension zehn, Schnitt mit B Dimension acht) an. Beide Profile fallen. W2 und K7 wurden bewusst nicht in Kodimension zwei verwendet. Der ganze Beweis benutzt weder $D_0=0$ noch den speziellen Rangblock 6 bzw. λ=0 aus 4212. Ein Ansatz für beide Profile.

## 7. Reichweite, Prüfpflicht, Abschluss

**hergeleitet (Werkzeugbilanz).**

| Werkzeug | Voraussetzung | Abhängigkeit von m oder $D_0$ |
|---|---|---|
| FR, SV, CS, VZ, RP | Konstanz bzw. Δ=1, echte Pencils | m-frei, kein $D_0$-Wert |
| Trägerbilanz, EXT | s≥4, q=6, g≥5, $\dim Y_0^\perp=1$ | Zahlen für m=11 neu; kein $D_0$-Wert |
| SB, PZ+, SAT | Δ=2 aus PZ+, e=2, $\dim X=4$ | m-Form, keine Annahme γ=0 für SAT |
| KL, SL, H' | δ=1, j=2 bzw. 1 | m-frei, keine innere-Kern-Hypothese |
| DM, PW, UP | beide Sättigungen, Dreiebene | m-Form für λ=13−l, beliebiges c |
| KQ | Kommutativität | m-frei, auch c=2 |
| W2/K7 | c=1, echte Eingabevektoren, W2 nur ab Dimension zwei | m-frei, nicht auf c=2 angewandt |
| P5 | s≥2 | keine Injektivität von $D\to U^3$ vorausgesetzt |
| Bildebene, INV | δ=2, j≥3, ρ=5,l=11,h=15, SAT | konkrete neue Profilzahlen, auch λ=2; kein $D_0$-Wert |

**offen (gezielte Gegenlesung).** Die folgenden Punkte sollten insbesondere geprüft werden:

1. Die Liste aus `begleitchat-hk-teilraum/ausgabe.txt` (24 Profile) und der zugrundeliegende Familienfilter. HK, Qshort und P-sub werden aus der Gegenlesung 4215 übernommen. Keine neue unabhängige Enumeration aller ursprünglichen Profile; §3 beweist nur den zusätzlich verlangten Schlupf-null-Filter. Die Rechnung `rest_klein.py` wird nicht als Beweisgrundlage verwendet.
2. In §4.1 die Verwendung von VZ bei q=ρ und δ≠0: Die *gesamte* rechte Trägersumme annulliert $Y_0$ (nicht nur ein ausgewählter Pencil). Bei Nr. 15–16 ist die Gleichheit $G_z=S_Z\otimes J_0$ entscheidend, da allein die freie Rückkehr bei s=2 keinen Widerspruch ergibt. In §4.2 wird die RP-Anwendung nur auf die ursprünglichen rechten Pencils des Ausnahmeblocks gemacht, nicht auf beliebige rational gewählte Erzeuger.
3. §4.3: Bei q=6,g=5 ist $b_*=3$ und p=2 zwingend, gerade weil $\dim J_0=1$ statt zwei wie bei m=10. Der Schnitt mit unabhängigem w und die daraus folgende Unmöglichkeit von $G^c$ ist die neue Rechnung. Kein Rückgriff auf den komplexen LAST-Fall.
4. Nr. 9: Die notwendige Sättigung ist Δ=2, η₁=η₂=0. Eine Reduktion auf γ=0 wäre hier unberechtigt. Prüfe, dass in DM/PW, der Quotientenidentifikation und der Kette n=7 tatsächlich kein γ eingeht. Die Gegenlesung Rest6 bestätigt dies ausdrücklich. Der letzte Schritt ist $A^2b=E_1$ für alle nichtnullen b aus dem zweidimensionalen $E_3\cap B$, nicht etwa ein unzulässiger W2-Schritt zu $E_4$.
5. Nr. 4/11: Die SL-Alternative $c'=2$ muss mit den neuen Quotientendimensionen 3 bzw. 4 und dem maximalen gestapelten Rang geprüft werden. Der Schluss P5 gilt auch ohne Injektivität der gesamten inneren Rückkehr.
6. §6: Die gemeinsame Ebene ist mit einem Rangblock der Dimension fünf und disjunkten C-Blockbildern der Dimension drei neu berechnet. Prüfe die Differenz $15-9=6$ für $C^3$, die DM-Bilanz mit λ=2, PW/UP bei c=2 und die exakte Identifikation $E_0/E_1\cong U/U_C$. In der letzten Invarianzargumentation SN nur auf den Schnittvektor b anwenden. Der 4212-Bericht selbst ist nicht als unabhängig gegengelesen vorausgesetzt.
7. G1 (Lean-Untergrenze 68) und der externe Kneser-Satz werden aus den Repo-Eingängen übernommen, hier nicht formal bzw. extern neu geprüft. Es wurde keine Literatur-Neuheitsprüfung beauftragt; keine Behauptung über Priorität.

**hergeleitet (Schluss relativ zu Eingängen).** Die acht Schlupf-null-, sechs Schlupf-eins- und zehn Schlupf-zwei-Profile sind ausgeschlossen. Unter der übernommenen Vollständigkeit des Filters gibt es keine minimale Zerlegung der Länge 68 über irgendeinem Körper. Mit G1 folgt $R_K(\langle4,2,11\rangle)\ge69$. Unter denselben Vorbehalten und den gesonderten Berichten für m=12–15 sowie der Familie ab m=16 ergäbe sich eine durchgehende Schwelle m=11 für Yang + 2. Die Aussage für m=10 ist ein eigenständiges Beweisbündel und wird hier nicht abgenommen.

**hergeleitet (Abbruch).** Je Profil höchstens zwei Ansätze, und zwar bei Nr. 12–13 die stabilen/nichtstabilen Zweige und bei Nr. 4,11 die Geraden-/Ebenenfälle; ansonsten je ein Ansatz. Die gemeinsame Zustandsreduktion ist jeweils Vorbereitung desselben Ansatzes. Keine Verfahrenssuche, kein Lean-Lauf, keine neue Enumeration. Der Bericht endet hier. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung, kein Statuswechsel.
