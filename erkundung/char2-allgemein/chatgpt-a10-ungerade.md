Außerhalb der Stufen, ungeprüft, kein Status.

# A₁₀ bei 2 ≠ 0 — exaktes Spektralbudget, Defekt und reduziertes Restproblem

**hergeleitet (Prosa)** — Hauptergebnis: Der in Fables Querschnitt §3.3 noch offene Baustein (i) von K3 lässt sich für A₁₀ aus der gemischten Relationspräsentation und der Y-Blockzerlegung herleiten. In einem geeigneten gemeinsamen Rahmen gilt sogar

\[
 u_\Omega=9-\dim D,\qquad
 \sum_\beta\delta_\beta=20-u_\Omega,\qquad
 m_\beta\ge 3\delta_\beta.
\]

**hergeleitet (Prosa)** — Damit bleiben nur \((u_\Omega,\dim D)=(8,1),(9,0)\), mit exaktem Spektralschlupf 2 bzw. 5. Der lokale GF(7)-Datensatz aus §4.3 der Familienarbeit erfüllt die neue Paar-Rangschranke nicht (Rang 11, auch nach den dort angegebenen lokalen Verschiebungen). Das ist kein Ausschluss anderer Ω-Daten. Für die verbleibenden Fälle leite ich außerdem einen Geradenträgertest mit höchstens eindimensionalem Defekt her und formuliere eine kleinere algebraische Suchaufgabe, die die Spektralbedingungen vor der Rekonstruktion sämtlicher Brent-Summanden einsetzt.

**offen** — Urteil zu Kontrollpunkt 3: **teilweise erreicht**. Kein Ausschluss der beiden verbleibenden Paar-Rang-Zweige. Insbesondere ist aus diesem Bericht kein vollständiger Abschluss für m=10 abzuleiten.

## 0. Lesestand, Rahmen und Grenzen

**übernommen (Quelle)** — Repository `Justus42/matmul-rank-n2m`, `main`, Commit [`354ba9e1b6a16e5144af2cb3629fbf5a60f1d19c`](https://github.com/Justus42/matmul-rank-n2m/commit/354ba9e1b6a16e5144af2cb3629fbf5a60f1d19c). Geöffnete Grundlagen (Pfade relativ zum Repository; alle nach Festlegung des Commitstands):

- `erkundung/char2-allgemein/auftrag-chatgpt-a10-ungerade.md` (Auftrag).
- `CLAUDE.md`.
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md` (im Folgenden AF; insbesondere §§0–4, 7–8 und Anhang A).
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` (RP; §0 und §10 als Eingänge).
- `erkundung/char2-allgemein/claude/fable-a9-interpolation.md` (FI).
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9.md` (FG; insbesondere §§1–4).
- `erkundung/char2-allgemein/claude/fable-querschnitt-9-11.md` (FQ; §3.3).
- Verzeichnisliste `versuche/` sowie `versuche/README.md`, `versuche/V-M3-moduldefekt.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-Q2-kleinstfall-strassen-bloecke.md`.

**offen** — Die rekursive Durchsicht sämtlicher älterer Dateien in `versuche/` ist nicht vollständig: Ein weiterer Sammelabruf scheiterte am Aufruflimit. Die drei einschlägigen neueren Vermerke betreffen den Moduldefekt, Diagonalkern und Kleinstfall-Strassen-Tests. Keinen dieser Ansätze setze ich hier erneut an. Die Quellen C29–C36 wurden nicht zusätzlich geöffnet; die Rechnung stützt sich auf die in AF ausgeschriebenen Präsentations- und Blocklemmata. Keine der ausdrücklich gesperrten Dateien, kein Lean-Lauf, keine Änderung des Repositories. Eine vollständige unabhängige Prüfung der früheren Eingänge wird nicht beansprucht. Eingeblendeter früherer Gesprächskontext wurde nicht als mathematische Quelle verwendet.

**hergeleitet (Prosa)** — Rahmen: ausschließlich A₁₀, SC/FE, 2 ≠ 0. Zulässig sind Körpererweiterungen zur generischen Koordinatenwahl. Für den Ausschluss genügt ein Argument über dem algebraischen Abschluss jeder Charakteristik ≠2; Ränge ändern sich bei Körpererweiterung nicht. Alle nachfolgenden Identitäten sind über dem jeweils gewählten gemeinsamen Körper F zu lesen. Ich benutze die AF-Vorzeichen, insbesondere p_H=−b⊗h auf Ω. D bezeichnet unten den Kern eines Zeilenoperators B, nicht den Paarraum oder Gram-Defekt der Steigungsarbeit. β bezeichnet einen Y-Eigenwert, nicht eine Matrix von rechten Faktoren.

## 1. Kontrollpunkt 1 — Bestandsaufnahme

**übernommen (Quelle)** — RP §0, §10 und AF §§0–1: Das Profil lautet (v,g,d,e,h*,n,s)=(3,0,0,0,2,3,0). Es gilt r=49, |Ω|=11, |Y|=38, dim H=3, dim J=10, dim HP₁=9, dim S=dim K′=19, dim C=30, U=0, V₀=0 und L=dim HP₂=18. Die Brent- und Richtungsfehler verschwinden, C=S⊕F^Ω. Der Paarraum der Steigungsarbeit ist null. A₉ fällt bei 2≠0 schon durch L=18>dim S=17. A₁₀ hat einen zusätzlichen Kanal G₀, weshalb dieser Dimensionswiderspruch nicht greift.

**übernommen (Quelle)** — AF (4)–(8): J=HP₁⊕G₀ mit dim G₀=1. Schreibe \(\mathcal M_i=(H\otimes\mathcal P_i)\oplus(G_0\otimes\mathcal P_{i-1})\), i=1,2,3, und \(\mathscr R=\ker(\mathcal M_2\to S)\). Die Auswertung auf \(\mathcal M_1\) ist injektiv; \(\dim\mathscr R=2\) und

\[
 \ker(\mathcal M_3\to C)=\mathcal P_1\mathscr R,
 \qquad \mathcal P_1\otimes\mathscr R\longrightarrow\mathcal M_3\ \text{injektiv}.
 \tag{1}
\]

**übernommen (Quelle)** — Beide Relationen sind gemischt, ihre Ergänzungsspalten unabhängig. In homogenen Koordinaten mit \(\ell_1=X_1,\ell_2=X_2\) schreibe \(R_i=(F_i,-\ell_i)\) und \(\kappa=X_2F_1-X_1F_2\). Dann \(\kappa\ne0\), \(\kappa(P_*)=0\) für \(P_*=(1,0,0)\), und dim HP₃=29. Die rationale Spaltenunabhängigkeit von R folgt aus (1), vgl. AF §1.3. Nach Eichung bleiben 27 freie Koeffizienten von κ. Es fehlt eine reine H-Quadrik, insbesondere die Frobeniusrelation von A₉ bei 2=0.

**übernommen (Quelle)** — AF §§2–3: Setze \(E=F^3\otimes F^{10}\), \(\mathcal V=\mathcal X^\perp\subset E\) mit \(\dim\mathcal X=11\), \(\dim\mathcal V=19\). Für Ω-Daten a,b,h,x,y gilt

\[
 q=(a\otimes h,x),\quad p=(-b\otimes h,y),\quad a_0=1,\quad a\times b\ne0,\quad h\ne0,
\]
\[
 F_i(sa+tb)\cdot h=\ell_i(sa+tb)(sx-ty)\quad(i=1,2).
 \tag{2}
\]

**übernommen (Quelle)** — Die elf Klassen \(b_\omega\otimes q_\omega+\mathcal V\) bilden eine Basis von E/𝒱 (Θ-Test). Der Koszulanteil hat Rang neun und besteht aus \((a\times b)\otimes h\); hinzu kommen zwei gemischte Spalten. Setze

\[
 z_t=a_t\otimes q_t,\quad l_t=b_t\otimes q_t-a_t\otimes p_t,\quad n_t^{row}=-b_t\otimes p_t.
\]

**übernommen (Quelle)** — AF (20)–(27): Es existieren Endomorphismen T,N auf 𝒱 mit Tz=l, Nz=n^row. Auf Y gilt \(a=P, b=\beta P\), und es gibt eine direkte Zerlegung

\[
 \mathcal V=\bigoplus_P X_P,\qquad
 X_P\subseteq\mathcal V_P=\{P\otimes(P\otimes h,x):F_i(P)h=\ell_i(P)x\},\qquad \sum_P d_P=19,
 \tag{3}
\]

**übernommen (Quelle)** — mit \(d_P=\dim X_P>0\), T,N blocktreu. Die Begleitmatrix \(C_P=\left(\begin{smallmatrix}0&I\\-N_P&T_P\end{smallmatrix}\right)\) besitzt eine Eigenbasis \((z_s,\beta_s z_s)\) für die 2d_P Stellen auf Y_P. Auf jedem Block spannen die projizierten Ω-z den Block; die beiden Operatoren sind durch die projizierten Ω-l und Ω-n eindeutig festgelegt. Genau die Ranggleichungen (27) und die Diagonalisierbarkeit aller C_P bleiben zu prüfen. Aus diesen Daten lässt sich gemäß AF §3.3 ein Verfahren der Länge 49 rekonstruieren. FE verlangt keine gemeinsame Ω-/Y-Faser und die einschlägige Gleichheit der α-Rahmen bei mehrfacher Ω-Faser.

**übernommen (Quelle)** — Lokale Dimensionen AF (29): d_P≤2 für P≠P_* und κ(P)≠0, d_P≤3 für P≠P_* und κ(P)=0, d_{P_*}≤4−rk(F₁(P_*),F₂(P_*)). Die binären Tests auf Ω sind 6×5-Kerntests. Außerhalb des Basispunktbüschels sind sie äquivalent zu \(\kappa|_L\cdot h=0\) mit eindeutiger Ergänzungslinearform; im Büschel ist zusätzlich die Teilbarkeit zu prüfen.

**hergeleitet (Prosa)** — Die genaue Grenze in AF §4.3 ist nicht ein Fehler bei der Primitivität von κ oder der Θ-Auswertung. Es existiert der dortige lokale Datensatz mit Θ-Rang 11, Koszulrang 9 und, nach lokalen Verschiebungen, gleichem Rang 11 der Ω-z und der verketteten Ω-(z,l,n)-Zeilen. Daraus folgt nur die Existenz linearer Operatorfortsetzungen auf 𝒱, nicht ihre gemeinsame Blocktreue, nicht das Spektrum und nicht (3). Die fehlende Gleichung ist die simultane Interpolation AF (24)/(27) mit Begleitmatrixbedingung (23). Der neue Paar-Rang-Test in §2.3 unten trennt bereits dieses konkrete lokale Beispiel vom tatsächlichen A₁₀-Rest.

## 2. Kontrollpunkt 2 — Übertragung der A₉-Werkzeuge

### 2.1 Neue Kernidentität auf S

**hergeleitet (Prosa)** — Setze \(S^{(1)}=\{f\in S:a_1f,a_2f\in S\}\). Ich zeige in einer geeigneten gemeinsamen affinen Karte

\[
 \boxed{S^{(1)}=J.}\tag{4}
\]

**hergeleitet (Prosa)** — Die Inklusion J⊆S^(1) folgt aus S=JP₁. Für die Umkehrung wähle X₀ generisch als Linearform, sodass die rationale Spaltenunabhängigkeit von R nach Reduktion mod X₀ erhalten bleibt. Das ist möglich: Ein nichtnulliger Zweierminor der gemischten Relationsmatrix kann nur endlich viele verschiedene lineare Faktoren haben. Zugleich kann X₀ an allen tatsächlichen a-Punkten und am Basispunkt P_* nichtnull gewählt werden, nach Erweiterung des Körpers. X₁,X₂ dürfen weiterhin die beiden unabhängigen Ergänzungsformen sein. Dies ist eine homogene Koordinatenwahl wie in AF §4.1, kein individueller Wechsel je Ω-Stelle. Schreibe A=F[X₁,X₂] für den Quotienten des homogenen Polynomrings durch X₀.

**hergeleitet (Prosa)** — Für f∈S^(1) wähle Q,Q_i∈𝓜₂, die f bzw. a_i f darstellen. Dann liegt X_i Q−X₀Q_i im kubischen Kern (1). Daher existieren zweikomponentige Vektoren L_i aus Linearformen mit

\[
 X_i Q-X_0Q_i=R L_i\quad(i=1,2).
\]

**hergeleitet (Prosa)** — Modulo X₀ folgt durch Kreuzmultiplikation und die rationale Unabhängigkeit von \(\bar R\) über Frac(A): \(X_2\bar L_1=X_1\bar L_2\). Da X₁,X₂ teilerfremd sind und die L_i Grad eins haben, gilt \(\bar L_i=X_i c\) für denselben konstanten Vektor c∈F². Division der Gleichung \(X_1(\bar Q-\bar R c)=0\) im freien Modul liefert \(\bar Q=\bar R c\). Also ist \(Q-Rc=X_0Q'\) mit Q′∈𝓜₁ (auch die Ergänzungskomponente hat den richtigen Grad). Auswertung bei a₀=1 ergibt f∈J. Damit (4). Dieses Argument benötigt keine reine Frobeniusquadrik und benutzt 2≠0 nur in den für A₁₀ bereits angenommenen Eingängen.

### 2.2 Der Operator B und die Ω-Lifts mit korrekten Vorzeichen

**hergeleitet (Prosa)** — Für i=0,1,2 sei π_i:E→F¹⁰ die Kontraktion am i-ten linken Koordinatenvektor, sodass \(\pi_i(a\otimes q)=a_iq\). π_i wird auch auf 𝒱 eingeschränkt. Definiere \(A_i=\bigoplus_P P_i I_{X_P}\) auf (3), mit A₀=I. Weil auf allen Y-z \(\pi_i=\pi_0 A_i\) gilt und diese 𝒱 aufspannen, gilt diese Identität auf ganz 𝒱. A_i kommutiert mit T,N. Der Rang von π₀ auf 𝒱 ist m=10: col Q=J hat Dimension 10 und die z-Zeilen spannen 𝒱. Setze

\[
 V_\infty=\ker\pi_0,\quad \dim V_\infty=9,\qquad
 B=(\pi_0,\pi_0T,\pi_0N),\quad D=\ker B\subset V_\infty.
 \tag{5}
\]

**hergeleitet (Prosa)** — Für ω∈Ω und i=1,2 setze \(w_{\omega,i}=(A_i-a_{\omega,i}I)z_\omega\), \(c_{\omega,i}=b_{\omega,i}-a_{\omega,i}b_{\omega,0}\). Aus Tz=l, Nz=n^row und der Kommutation folgt komponentenweise

\[
 B w_{\omega,i}=c_{\omega,i}(0,q_\omega,-p_\omega).
 \tag{6}
\]

**hergeleitet (Prosa)** — Insbesondere liegt w in V∞. Für jede Ω-Stelle ist mindestens ein c_i nichtnull. Wähle v_ω=w_{ω,i}/c_{ω,i} für einen solchen Index und \(\hat z_\omega=z_\omega-b_{\omega,0}v_\omega\). Dann

\[
 Bv_\omega=(0,q_\omega,-p_\omega),\qquad
 B\hat z_\omega=(q_\omega,-p_\omega,0).
 \tag{7}
\]

**hergeleitet (Prosa)** — Die v_ω sind modulo D kanonisch. Für die zweite Gleichung benutze ich ausdrücklich \(Bz_\omega=(q_\omega,b_{\omega,0}q_\omega-p_\omega,-b_{\omega,0}p_\omega)\). In FI stehen in Charakteristik 2 Pluszeichen. In der vorliegenden Rechnung wird kein Pluszeichen aus FI unverändert an einer Stelle übernommen, an der AF ein Minuszeichen verlangt.

### 2.3 Rangtest u_Ω und Gleichheit — gilt mit neuer Herleitung

**hergeleitet (Prosa)** — Identifiziere 𝒱* mit S durch f_t=η(z_t). Das ist bijektiv, weil col Zmat=S und die z-Zeilen 𝒱 aufspannen. Für η∈𝒱* gilt: a_i f∈S genau dann, wenn η(A_i−a_{ω,i}I)z_ω=0 für alle ω. Denn auf Y muss die darstellende Linearform von a_i f gleich ηA_i sein, da die Y-z die ganze 𝒱 aufspannen. Auf Ω ist dann gerade die angegebene Gleichung zu prüfen. Somit ist der Annihilator des Spanns aller w_{ω,i} exakt S^(1), nach (4) gleich J. Folglich

\[
 \operatorname{span}_{\omega,i} w_{\omega,i}=V_\infty.
 \tag{8}
\]

**hergeleitet (Prosa)** — Setze \(U'=\operatorname{span}\{(q_\omega,p_\omega):\omega\in\Omega\}\subset F^{20}\), \(u_\Omega=\dim U'\). Nach (6),(8) ist \(B(V_\infty)=\{(0,q,-p):(q,p)\in U'\}\). Damit folgt die gesuchte Gleichheit (nicht nur eine obere Schranke):

\[
 \boxed{u_\Omega=9-\dim D\le9,\qquad V_\infty=\operatorname{span}\{v_\omega\}+D.}
 \tag{9}
\]

**hergeleitet (Prosa)** — Die GF(7)-Kontrolle aus AF Anhang A wird im Anhang dieses Berichts exakt nachgerechnet, um den neuen Filter abzugleichen. Die ursprünglichen Daten haben Paar-Rang 11; auch die angegebenen unabhängigen lokalen Verschiebungen haben Paar-Rang 11. Die verschobene Lage besteht zwar Θ=11, Koszul=9 und Ω-Z=Ω-Verkettungsrang=11, fällt jedoch durch (9). Das ist ein Ausschluss dieser beiden konkreten lokalen Lagen, nicht aller Änderungen derselben Kubik und nicht aller Ω-Daten. Der Test darf vor jeder Y-Suche ausgeführt werden.

### 2.4 Satz C und K3 — gelten mit Vorzeichen- und Dimensionsänderung

**hergeleitet (Prosa)** — Schreibe \(M(x,y)=x^2 I+xyT+y^2N\). Für (x,y)≠0 definiere

\[
 \mathcal K(x,y)=\operatorname{span}_{\omega}\{xv_\omega-y\hat z_\omega\}+D.
\]

**hergeleitet (Prosa)** — Nach (7) ist das B-Bild der Liftgeneratoren \((-yq,xq+yp,-xp)\). Diese Abbildung des gepaarten Zeilenraums ist für jeden Parameter injektiv (wenn y≠0, bestimme zuerst q und dann p; wenn y=0, bestimme beide direkt). Also hat 𝒦 nach (9) Dimension \(u_\Omega+\dim D=9\). Ferner

\[
 \pi_0M(x,y)(xv-y\hat z)
 =-x^2yq+xy(xq+yp)-xy^2p=0,
\]

**hergeleitet (Prosa)** — und π₀M(x,y)D=0. Damit \(M(x,y)\mathcal K(x,y)\subseteq V_\infty\). Dies ist die charakteristikfreie Fassung von FI (F7),(F8), und sie schließt nun die in FQ §3.3 ausdrücklich offen gelassene Dimensionsvoraussetzung für A₁₀.

**hergeleitet (Prosa)** — Für einen Y-Eigenwert β setze \(M_\beta=M(-\beta,1)=\beta^2I-\beta T+N\), \(E_\beta=\ker M_\beta\), \(m_\beta=|\{t\in Y:b_{0,t}=\beta\}|\), \(\Pi_\beta=\operatorname{span}\{(q_t,p_t):t\in Y_\beta\}\), und

\[
 H_\beta=\{\chi\in(F^{10})^*: \chi\pi_0 M_\beta=0\},\qquad
 \delta_\beta=\dim H_\beta=10-\operatorname{rk}\pi_0M_\beta.
\]

**hergeleitet (Prosa)** — Wegen der Begleitmatrix-Eigenbasis ist dim E_β=m_β. Sei 𝒦_β=𝒦(−β,1). Die Schnittrechnung lautet

\[
 \dim(V_\infty\cap\operatorname{im} M_\beta)=9-m_\beta+\delta_\beta,
 \quad \dim(\mathcal K_\beta\cap E_\beta)\ge m_\beta-\delta_\beta.
 \tag{10}
\]

**hergeleitet (Prosa)** — Auf E_β hat B das Bild der injektiven Abbildung \(\iota_\beta(q,p)=(q,\beta q-p,-\beta p)\) von Π_β. Denn die z_t zu β sind eine Basis von E_β und erfüllen diese Formel. Auf 𝒦_β ist das B-Bild gerade ι_β(U′), weil die Generatoren bis auf Vorzeichen \(\hat z+\beta v\) sind. Der Kern auf E_β und auf 𝒦_β∩E_β ist in beiden Fällen D∩E_β. Abziehen derselben Kerndimension in (10) liefert

\[
 \dim((\Pi_\beta+U')/U')\le\delta_\beta.
 \tag{11}
\]

**hergeleitet (Prosa)** — Die gepaarten Y-Zeilen spannen F²⁰: Die Paare \((z_s,\beta_s z_s)\) bilden eine Basis von 𝒱² und die Abbildung \((v,w)\mapsto(\pi_0v,\pi_0w-\pi_0Tv)\) ist surjektiv (π₀ surjektiv); ihre Werte auf dieser Basis sind (q_s,p_s). Also folgt aus (11)

\[
 \sum_\beta\delta_\beta\ge20-u_\Omega.
 \tag{12}
\]

**hergeleitet (Prosa)** — Wie FG (G1),(G2), aber mit den hiesigen Vorzeichen: Zu χ∈H_β gehört das Funktional \(f_{\beta,\chi}(q,p)=\chi(\beta q+p)\). Es annihiliert alle Ω-Paare, denn \(\pi_0M_\beta v_\omega=-\beta q_\omega-p_\omega\) nach (7). Es annihiliert auch alle Y-Paare anderer Eigenwerte γ, denn auf deren z gilt \(\pi_0M_\beta z=(\beta-\gamma)(\beta q+p)\). Setze \(\mathcal A_\beta=\{f_{\beta,\chi}:\chi\in H_\beta\}\). Diese Räume liegen in (U′)^⊥ und summieren sich direkt: Eine Summe null erzwingt durch Auswertung auf jeder Π_γ das Verschwinden des zugehörigen Summanden auch auf Π_γ; die Y-Paare spannen F²⁰. Da die Einbettung χ↦f injektiv ist, folgt zusammen mit (12)

\[
 \boxed{\sum_\beta\delta_\beta=20-u_\Omega,\qquad (U')^\perp=\bigoplus_\beta\mathcal A_\beta.}
 \tag{13}
\]

**hergeleitet (Prosa)** — Dual folgt die direkte Zerlegung \(F^{20}/U'=\bigoplus_\beta(\Pi_\beta+U')/U'\) mit Dimension δ_β je Summand. (11) ist Gleichheit; wie in FG (G3) wird dadurch auch (10) für die Schnittdimension zur Gleichheit, und \(M_\beta\mathcal K_\beta=V_\infty\cap\operatorname{im}M_\beta\). Insbesondere ist δ_β=0 äquivalent zu Π_β⊆U′. Dies ist stärker als der in FQ nur verlangte Baustein (i).

**hergeleitet (Prosa)** — Baustein (ii) ist ebenfalls charakteristikfrei: Setze die rechte Eingabe der Matrixmultiplikation gleich \(Y_\chi=(\chi;\beta\chi)\) für χ∈H_β. Der rechte Faktor ist f_{β,χ}; alle Summanden außerhalb Y_β verschwinden. Für beliebige linke Eingabe X ist das Produkt \((X(1,\beta)^T)\otimes\chi\). Diese Produkte spannen beim Variieren von X und χ den Raum F³⊗H_β der Dimension 3δ_β. Die rechte Seite der Brent-Identität liegt im Span der m_β Ausgaben dieser Klasse. Deshalb

\[
 \boxed{m_\beta\ge3\delta_\beta.}\tag{14}
\]

**hergeleitet (Prosa)** — Für eine gesättigte Klasse (m_β=3δ_β) bilden ihre Ausgabevektoren eine Basis von F³⊗H_β. Bei positivem Schlupf hat ihr Ausgabespan höchstens die entsprechende Zahl zusätzlicher Dimensionen. Das Argument benutzt die echte Brent-Identität oder ihre Rekonstruktion nach AF §3.3; bloße isolierte Y-Blöcke genügen dafür nicht.

**hergeleitet (Prosa)** — Definiere ε_β=m_β−3δ_β≥0. Aus (9),(13),(14) und |Y|=38 folgt K3 einschließlich des exakten Schlupfs:

\[
 3u_\Omega\ge22,\qquad \sum_\beta\varepsilon_\beta=3u_\Omega-22.
 \tag{15}
\]

| u_Ω | dim D | Σδ_β | Σε_β |
|---:|---:|---:|---:|
| 8 | 1 | 12 | 2 |
| 9 | 0 | 11 | 5 |

**hergeleitet (Prosa)** — Damit ist der Kandidat K3 für A₁₀ im angegebenen Rahmen hergeleitet, einschließlich der strengeren Gleichheits- und Quotientenfassung. Die Rechnung setzt weder Satz A noch Satz B voraus. Für A₁₁ wäre insbesondere die Spaltenunabhängigkeit und der Beweis von (4) gesondert zu kontrollieren; hier keine Übertragung auf dieses Profil behauptet.

### 2.5 Weitere C-Verschärfungen — gelten mit Änderung

**hergeleitet (Prosa)** — Für eine projektive Gerade G sei X_G die Summe der Blöcke auf G. Die Projektion von V∞ auf X_G ist surjektiv. Andernfalls wäre π₀ auf dem Komplement von X_G nicht surjektiv (äquivalente lineare Ergänzungsbedingung), und es gäbe χ≠0 auf F¹⁰, dessen J-Vektor f=χ(q_t) auf Y nur auf G getragen ist. Für eine Geradengleichung ℓ_G ist ℓ_G(a)f∈S und verschwindet auf Y, also wegen U=0 überall. Das widerspricht der Unabhängigkeit der linearen Multiplikate eines Nichtnullvektors in J (RP §0, K35a). Dieser Nachweis benötigt nicht Fables reine Frobeniusrelation. Damit gilt wie in FG §1.3

\[
 \delta_\beta\le m_\beta-\max_G m_{\beta,G}.
 \tag{16}
\]

**hergeleitet (Prosa)** — Hier m_{β,G} ist die Zahl der Stellen mit β auf den Blöcken von G. Zur Ableitung: der linke Nullraum von M_β hat Dimension m_β und sein auf G getragener Teil Dimension m_{β,G}; dessen Restriktion auf V∞ ist nach obiger Projektionssurjektivität injektiv. Der Kern der Restriktion auf V∞ hat Dimension δ_β (genau χπ₀ mit χ∈H_β). Somit (16). Eine beitragende Klasse benötigt mindestens drei nichtkollineare Punkte; eine kollineare Klasse hat δ=0.

**hergeleitet (Prosa)** — Aus (10) folgt für jede Klasse

\[
 2\delta_\beta+\varepsilon_\beta\le9,\qquad \delta_\beta\le4,
 \tag{17}
\]

**hergeleitet (Prosa)** — und daher m_β≤13. Falls D=Fk eindimensional und M_βk≠0, ist 𝒦_β∩E_β echt in 𝒦_β, mithin 2δ_β+ε_β≤8. Im Zweig u=8 erfordert also δ=4, ε=1 eine Nullstelle von M_βk; im Unterschied zu A₉ erzwingt δ=4, ε=0 noch keine solche Nullstelle. M(x,y)k hat höchstens zwei gemeinsame projektive Nullstellen (sein x²-Koeffizient k ist nichtnull); bei Rang der Koeffizienten 2 höchstens eine, bei Rang 3 keine. Das ist nur die entsprechende bedingte Verzweigung, kein Ersatz für die A₉-Tabelle.

**hergeleitet (Prosa)** — Die Zahl der verschiedenen β beträgt höchstens Σδ+Σε, also höchstens 14 für u=8 und 16 für u=9. Mindestens drei beitragende Klassen sind nötig. Der Anhang zählt die ungeordneten rein numerischen Profile (δ,ε) mit (13),(15),(17), ohne Geometrie oder zusätzliche Nullstellenbedingungen: 341 bzw. 2733. Die Zahlen sind keine Realisierungszahlen. Die vielen verschiedenen β und sämtliche Klassenprofile außerhalb dieser Budgets sind ausgeschlossen.

### 2.6 Satz A (Rahmen-Hyperebene) — nicht unmittelbar übertragbar

**übernommen (Quelle)** — FI §2 und FG §2: Für A₉ bei 2=0 stammen die gepaarten H-Zeilen aus \(M_\omega\otimes n_\omega^{[2]}\), mit zehn verschiedenen kubisch unisolventen Normalen. Eine Relation auf konkurrenten Geraden ist dort ausgeschlossen. Der Hopf-Schritt liefert rk Rahmen≤u_Ω−2, also ≤5 für u_Ω=7. Die Aussage über konkurrierende Vierer benutzt die Frobeniuspotenz wesentlich.

**hergeleitet (Prosa)** — Bei A₁₀ ist statt n^[2] der freie lokale Kernvektor h zu verwenden; (2) liefert im Allgemeinen keine projektive Identifikation h∼n^[2]. Mehrfache Rohgeraden sind nicht durch kubische Unisolvenz verboten. Die volle Θ-Matrix besteht aus neun n_i h_j und zwei gemischten Spalten. Daher fehlt sowohl die Identifikation eines Nullstellensatzes θ(h)=0 mit einem Geradenbüschel als auch die für den Viererfall benutzte quadratische Abhängigkeit der Koeffizienten. Außerdem ist der Relationenraum der vollen Paare wegen (9),(15) nur zwei- bzw. dreidimensional.

**hergeleitet (Prosa)** — Ein konditionaler Hopf-Rest bleibt: Sei R_pair der Kern der 11 gepaarten Ω-Zeilen, und R_frame der Kern der 11 Rahmenzeilen (a,b). Für μ∈R_pair folgt aus den H-Komponenten \(\sum\mu_\omega(a_\omega,b_\omega)\otimes h_\omega=0\). Also bildet das komponentenweise Produkt θ(h_ω)μ_ω, θ∈H*, nach R_frame ab. Wenn diese bilineare Abbildung über dem algebraischen Abschluss nullteilerfrei wäre, ergäbe die projektive Segre-Dimensionsrechnung wie FG §2.2 \(\dim R_{frame}\ge3+(11-u_\Omega)-1\), somit rk Rahmen≤u_Ω−2. Das ergibt für u=8 lediglich ≤6, für u=9 ≤7 (der Raum hat ohnehin Dimension sechs). Selbst unter dieser zusätzlichen, hier nicht hergeleiteten Nullteilerfreiheit ergäbe sich also keine Hyperebene.

**offen** — Urteil zu Satz A: Die A₉-Herleitung und ihre numerische Schranke ≤5 gelten nicht als übertragene Folgerung. Ob die Rahmen-Hyperebene für das vollständige A₁₀-System aus anderen Gründen notwendig ist, bleibt offen; ich behaupte kein vollständiges Gegenbeispiel. Die beiden Ergänzungsspalten können neue Relationen oder neue Restriktionen erzeugen; ihr Effekt ist nicht durch Ersetzen von 10 durch 11 im Hopf-Schritt bestimmt.

### 2.7 Satz B (Tensor Υ) — konditional, mit Ergänzungskoordinate

**hergeleitet (Prosa)** — Nehme zusätzlich an, dass ein nichtnulliges Rahmenfunktional (g₁,g₂) mit g₁(a_ω)+g₂(b_ω)=0 für alle Ω existiert. Sei pr_H:F¹⁰→F³⊗F³ die Projektion auf die neun H-Produktkoordinaten, π_H=pr_Hπ₀. Setze

\[
 \Lambda(v)=g_1\mathbin{\lrcorner}\pi_HTv+g_2\mathbin{\lrcorner}\pi_HNv\in F^3.
\]

**hergeleitet (Prosa)** — Nach (7) ist Λ(v_ω)=(g₁(a_ω)+g₂(b_ω))h_ω=0; Λ(D)=0. Nach (9) verschwindet Λ auf ganz V∞. Also existiert genau eine lineare Abbildung \(\Upsilon:F^{10}\to F^3\) mit Λ=Υπ₀. Ihre 30 Koeffizienten enthalten die drei Ergänzungskoeffizienten; auf \(\hat z_\omega\) folgt \(\Upsilon(q_\omega)=g_1(b_\omega)h_\omega\).

**hergeleitet (Prosa)** — Identifiziere X_P mit dem Raum G_P⊆F³⊕F der Paare (h,x), die in (3) vorkommen. Für v=P⊗(P⊗h,x) gilt dann

\[
 \Upsilon(P\otimes h,x)=g_1(P)\operatorname{pr}_H^0 T_P(h,x)+g_2(P)\operatorname{pr}_H^0 N_P(h,x),
 \tag{18}
\]

**hergeleitet (Prosa)** — wobei pr_H^0(h,x)=h bezeichnet. Diese Gleichung ist die H-Komponentenfassung von FI (F6). Die Y-Operatoren wirken jetzt auf einem Teilraum von F³⊕F; man darf nicht behaupten, Υ_P erhalte diesen ganzen Raum, da Υ keinen Ergänzungsausgang besitzt. Die A₉-Folgerung über den linken Eigenvektor P^[2] am Zweierblock ist ebenfalls nicht verfügbar. Bei einem Einerblock bleibt die analoge projizierte Gleichung mit T_P=β+γ, N_P=βγ für zwei verschiedene Wurzeln β,γ gültig.

**hergeleitet (Prosa)** — Auch die parameterabhängige Faktorisation aus FI §3 besitzt eine konditionale H-Fassung, wenn die Vorzeichen angepasst werden: Setze \(\Lambda_1^{(x,y)}=(yg_1+xg_2)\lrcorner\pi_H+yg_2\lrcorner\pi_HT\). Auf \(xv-y\hat z\) ist ihr Wert \(-y^2(g_1\lrcorner q_H-g_2\lrcorner p_H)\), da die beiden gemischten Terme sich exakt aufheben. Unter der Rahmenrelation ist dies null; auch auf D verschwindet Λ₁. Für rk π₀M(x,y)=10 folgt wegen dim 𝒦=9 die Gleichheit ker π₀M(x,y)=𝒦(x,y), somit faktorisiert Λ₁ eindeutig über π₀M(x,y). Bei Rangabfall ist die Faktorisation nicht automatisch gültig.

**offen** — Urteil zu Satz B: Der Quotientenfaktor gilt mit Änderung und unter der zusätzlichen Rahmenannahme, nicht als unbedingter Satz über A₁₀. Insbesondere keine automatische Υ-Invarianz oder Skalarität und keine Rechtfertigung, T,N gemeinsam zu diagonalisieren.

## 3. Kontrollpunkt 3 — Gleichmäßiger Ausschlussversuch

### 3.1 Geradenträger mit kleinem Defekt

**hergeleitet (Prosa)** — Ein weiterer notwendiger Test folgt aus den Operatoridentitäten und ist unabhängig von Satz A. Für eine Ω-Stelle mit Normale \(n_\omega=a_\omega\times b_\omega\) und Rohgerade \(L_\omega=\{P:n_\omega\cdot P=0\}\) setze \(A_{n_\omega}=\sum_i n_{\omega,i} A_i\). Es gilt

\[
 \boxed{A_{n_\omega}z_\omega\in D.}\tag{19}
\]

**hergeleitet (Prosa)** — Denn \(\pi_0 A_{n_\omega}z_\omega=\sum n_i\pi_i z_\omega=(n\cdot a)q=0\). Wegen der Kommutation und der Form von l,n^row sind die beiden anderen B-Komponenten \((n\cdot b)q-(n\cdot a)p=0\) und \(-(n\cdot b)p=0\). Damit (19). Der Test wird auf jeden Ω-Datensatz angewendet, auch bei gleicher Rohgerade und mehreren verschiedenen h-Vektoren.

**hergeleitet (Prosa)** — Im Zweig u=9, D=0: Alle projizierten z_ω außerhalb L_ω sind null. T,N sind blocktreu, also gilt das auch für l_ω,n_ω^row. Tatsächlich müssen mindestens drei verschiedene Y-Punkte auf jeder Rohgeraden einen Nichtnullanteil von z_ω tragen. Zum Nachweis projiziere auf den H-Teil und kontrahiere dessen H-Faktor mit einem Funktional, das h_ω auf 1 abbildet (h_ω≠0). Die drei Bilder von z,l,n^row sind \(a\otimes a,b\otimes a+a\otimes b,b\otimes b\). Diese sind unabhängig, weil a,b unabhängig sind; sie spannen die symmetrischen Tensoren des zweidimensionalen Raums span(a,b). Von einem einzelnen Y-Block kann der kontrahierte H-Anteil nur ein Vielfaches von P⊗P sein. Weniger als drei verschiedene P könnten die drei Bilder daher nicht tragen. Das Argument zählt Punkte, nicht die Dimension d_P oder die Anzahl der einzelnen Y-Stellen.

**hergeleitet (Prosa)** — Im Zweig u=8, D=Fk: Für jedes ω existiert ein Skalar s_ω mit \(A_{n_\omega}z_\omega=s_\omega k\). Blockweise gilt also

\[
 (n_\omega\cdot P)\,z_{\omega,P}=s_\omega k_P.
 \tag{20}
\]

**hergeleitet (Prosa)** — Liegt s_ω=0 vor, gilt der vorige Geradenträger- und Dreipunkt-Test unverändert. Ist s_ω≠0, gilt außerhalb L_ω zwingend \(z_{\omega,P}=s_\omega k_P/(n_\omega\cdot P)\); auf L_ω muss k_P=0 sein. Insbesondere liegen die nichtinzidenten projizierten z aller Ω-Stellen an jedem festen Block in höchstens einer gemeinsamen Richtung. Ist k_P≠0 und s_ω≠0, so darf P nicht auf L_ω liegen. Bei der Prüfung von l_ω,n_ω^row folgt zusätzlich außerhalb L_ω durch Blocktreue dieselbe Proportionalität zu T_Pk_P bzw. N_Pk_P. Damit ist die nichtinzidente Kopplung als ein einziger Vektor parametrisiert und muss nicht für jedes ω separat gesucht werden.

**hergeleitet (Prosa)** — Zusätzlich gilt für jeden Block die notwendige Bedingung, dass alle z_{ω,P} diesen Block aufspannen (AF (26)). Im defektfreien Zweig trägt daher jeder Y-Block auf mindestens einer der Ω-Geraden. Im eindimensionalen Defektzweig gilt dies für jeden Block mit k_P=0; ein Block abseits aller Ω-Geraden ist höchstens eindimensional. Das folgt, weil dort alle z_{ω,P} proportional zu k_P sind. Diese Aussagen reduzieren die Punkt- und Grassmannsuche, nicht aber ohne weitere Rechnung die Zahl der spektralen Klassen.

### 3.2 Was der Ausschlussversuch tatsächlich beseitigt

**hergeleitet (Prosa)** — Die gleichmäßigen algebraischen Obstruktionen (9),(13)–(17),(19),(20) beseitigen sämtliche Paar-Ränge außerhalb 8,9, ferner sämtliche nicht passenden spektralen Klassenprofile und sämtliche Y-Blocklagen, die den Geradenträger-/Defekttest verletzen. Keine dieser Folgerungen ist eine Stichprobe in einem Primkörper. Der ausgeführte GF(7)-Test dient lediglich der Lokalisierung, an welcher neu hinzugekommenen Bedingung das alte lokale Beispiel scheitert.

**offen** — Für einen vollständigen Ausschluss müsste insbesondere im Zweig u=9 eine Inzidenz-/Kapazitätsrechnung für die drei notwendigen Markierungen je Ω-Stelle mit den zwei gemischten Relationen entwickelt werden. Anders als bei A₉ kann ich keine kubische Unisolvenz der Normalen oder die dortige Höchstzahl konkurrierender Rohgeraden annehmen. Im Zweig u=8 kommt (20) hinzu. Die alten Frobenius-Zählungen und die Rahmen-Hyperebene lassen sich nicht unverändert einsetzen. Eine bloße Addition der Markierungen über alle Geraden ist kein Widerspruch, da ein Y-Punkt zu mehreren Rohgeraden gehören kann. Auch das numerische Spektralbudget allein ist verträglich (z.B. bei u=8 zwölf Klassen mit δ=1, davon zwei mit ε=1, die übrigen ε=0; bei u=9 elf Klassen δ=1 mit insgesamt fünf zusätzlichen Stellen). Diese Beispiele sind ausschließlich Zahlenprofile.

**offen** — **Urteil Kontrollpunkt 3: teilweise erreicht.** Die Reduktion auf genau zwei Defekthaushalte und die exakten spektralen sowie geometrischen Bedingungen sind erreicht. Weder u=8 noch u=9 als ganzer Zweig ist hier ausgeschlossen. Der Engpass ist nun die gemeinsame Realisierbarkeit dieser Bedingungen, der gemischten Kubik und der lokalen Operatorinterpolation. Es ist nicht gerechtfertigt, daraus einen vollständigen Rangabschluss für m=10 zu folgern.

## 4. Kontrollpunkt 4 — Kleinstes hier erhaltenes exaktes Problem und Rechenplan

### 4.1 Eingabegrößen und polynomiales System ohne einzelne Y-Summanden

**hergeleitet (Prosa)** — Das kleinste exakte Problem, das ich in diesem Durchgang formulieren kann, ist AF §8 mit vorangestellten (9), (15) und (19)/(20) sowie einer einzigen quadratfreien Spektralgleichung. Die folgenden Daten genügen; die zusätzlichen Filter sind notwendige Konsequenzen einer vollständigen Lösung, daher darf man sie ohne Verlust in die Suche aufnehmen. Ich behaupte keine absolute Minimalität der Variablenzahl.

**hergeleitet (Prosa)** — (A) Wähle die 27 Koeffizienten von κ≠0 in der AF-Eichung, konstruiere R, die elf Syzygiespalten und 𝒱. Verwende nur eine gemeinsame affine Karte, die (4) zulässt; dies ist über dem Abschluss ohne Verlust möglich. Für eine vollständige algebraische Chartbeschreibung genügt, dass mindestens ein Zweierminor von R modulo X₀ nicht identisch null ist. (B) Wähle elf Ω-Daten nach (2), prüfe die Θ-Basisbedingung, FE, u=8 oder 9 mittels exaktem Paar-Rang und den Ω-Zeilenkonsistenztest. Pro Ω-Zeile gibt es fünf Rahmenparameter und in einem Rang-/Projektivchart höchstens zwei lokale Kernparameter, da der lokale 6×5-Kern injektiv nach H projiziert. Es sind also höchstens 77 weitere Parameter auf den entsprechenden rationalen Charts. Ohne lokale Elimination sind es 99: fünf Rahmen- und vier projektive Koordinaten pro Stelle, mit den 66 binären Koeffizientengleichungen.

**hergeleitet (Prosa)** — (C) Wähle die Partition 19=Σd_P mit d_P≤4 und Y-Punkte und Grassmann-Charts nach (3). Die Räume X_P müssen direkt die ganze 𝒱 ergeben. Im regulären Zweig benötigt ein Einerblock höchstens drei Parameter, ein voller Zweierblock zwei. Im Sonderzweig mit lokaler Dimension ≤4 genügen höchstens fünf Parameter pro belegter Dimension (zwei Punktkoordinaten plus d_P(D_P−d_P) Grassmann-Parameter pro Block, D_P=dim 𝒱_P). Damit ergeben sich insgesamt höchstens 95 Parameter für (C), im rein regulären Zweig höchstens 57. Die grobe Summe der Chartparameter aus (A)–(C) ist 199 bzw. regulär 161, vor den verbleibenden Gleichungen und Nichtnullbedingungen.

**hergeleitet (Prosa)** — Die Blockbasen ergeben eine 30×19-Matrix Q_X. Wähle einen invertierbaren 19×19-Zeilenminor; damit sind die Koordinaten aller Ω-z,l,n^row rational in den gewählten Parametern. Auf jedem Block prüfe AF (27): rk Z_P=d_P und rk[Z_P;L_P;N_P^data]=d_P. Ein invertierbarer d_P×d_P-Spaltenminor legt T_P,N_P eindeutig rational fest. Alle Nenner werden als Nichtnullbedingungen aufgenommen. Im Zweig u=9 darf (19) als Inzidenzfilter vor der Interpolation benutzt werden; im Zweig u=8 lässt sich D aus B nach der Interpolation bestimmen und (20) kontrollieren (oder als zusätzliche Projektivvariable k mit Bk=0 und Rang D=1 vorziehen). Hier sind keine freien 19×19-Operatoren nötig.

**hergeleitet (Prosa)** — (D) Wähle eines der numerischen Spektralprofile aus Anhang B und paarweise verschiedene β₁,…,β_b (b≤14 bzw. 16). Statt freier Eigenbasen oder einzelner Y-Summanden genügt über dem algebraischen Abschluss

\[
 f(Z)=\prod_{j=1}^b(Z-\beta_j),\qquad
 \boxed{f(C_P)=0\quad\text{für jeden P}.}\tag{21}
\]

**hergeleitet (Prosa)** — Da f quadratfrei ist, ist (21) exakt die Diagonalisierbarkeit aller C_P mit Spektrum in der vorgegebenen Liste. Fordere zusätzlich für jedes j die beiden exakten Ränge \(\operatorname{rk}M_{\beta_j}=19-m_{\beta_j}\), \(\operatorname{rk}\pi_0M_{\beta_j}=10-\delta_{\beta_j}\), wobei m_j=3δ_j+ε_j>0. Die erste Bedingung erzwingt die jeweilige Eigenwertvielfachheit und stellt sicher, dass jeder aufgelistete Wert tatsächlich vorkommt; die zweite implementiert die neue Korangbedingung. Die Anzahl zusätzlicher Spektralparameter ist höchstens 16. (21) braucht keine zusätzlichen Eigenvektorkoordinaten und ist auch in positiver Charakteristik korrekt, unabhängig von Mehrfachheiten einzelner charakteristischer Polynomwurzeln.

**hergeleitet (Prosa)** — Das System hat auf den rationalen Charts höchstens 215 Koordinaten (regulär höchstens 177), plus Hilfsvariablen zur Nennerinvertierung. Diese Zahlen sind obere Parameterbudgets, nicht die Dimension des Lösungsraums und nicht die Zahl der Gröbnerbasis-Monomiale. Für (21) hat die Matrixgröße höchstens 8×8, im regulären Zweig höchstens 4×4. Vor Nennerbeseitigung hat das Polynom f Grad höchstens 16 in der Begleitmatrix. Bei der Blockkonsistenz sind insgesamt höchstens 2·19·11=418 skalare Operatorgleichungen zu kontrollieren (die 19 Zeilendimensionen über alle Blöcke summiert). Die übrigen Bedingungen sind binäre Relationskoeffizienten, kleinere lokale Minoren, der globale 19×19-Minor, der Θ-Rang und die Spektralränge. Die Grade nach Ausmultiplizieren der globalen Inversen können erheblich größer sein; die genannte Größe ist kein Laufzeitversprechen.

**hergeleitet (Prosa)** — Exaktheit: Jeder tatsächliche A₁₀-Rahmen erfüllt einen solchen Chart nach den Herleitungen oben. Umgekehrt liefern die Daten aus (A)–(D), wenn sie alle AF-Bedingungen erfüllen, die Eigenbasen aus (21) und daraus p,q auf Y gemäß AF (25). Anschließend liefert der Zeilenrangtest AF (17) die Brent-Ausgaben. Es sind 38 Y- und elf Ω-Summanden. Die zusätzlichen Spektralbedingungen schränken somit das exakte Problem ein, ohne eine nur notwendige geometrische Relaxation als hinreichend auszugeben. Für eine positive Lösung in einem Chart ist die vollständige Brent-Kontrolle zwingender letzter Schritt. Für einen Ausschluss müssen alle Charts abgedeckt sein, einschließlich P_* und κ(P)=0 sowie sämtlicher möglichen FE-Mehrfachlagen.

### 4.2 Was eine Gröbnerbasis über ℚ entscheiden kann

**hergeleitet (Prosa)** — Für einen festen endlichen Chart werden die Rangbedingungen als verschwindende Minoren plus die Nichtnullheit eines geeigneten Minors geschrieben (oder über eine endliche Überdeckung entsprechender Charts). FE-Ungleichungen, Verschiedenheit, Normierungen und Nenner werden ebenso polynomial erfasst. Nach Zusammenfassung der Nichtnullbedingungen in einem Produkt Δ kann man eine einzige Rabinowitsch-Variable w hinzufügen und wΔ−1=0 fordern. Eine endliche Überdeckung vermeidet die Annahme eines bestimmten, eventuell verschwindenden Pivots. Man erhält endlich viele Ideale über ℤ, nach Invertieren von 2 über ℤ[1/2].

**hergeleitet (Prosa)** — Über ℚ ist die Existenzfrage (über dem algebraischen Abschluss, nicht nur über rationalen Punkten) durch Gröbnerbasis/Nullstellensatz algorithmisch entscheidbar: Die Gröbnerbasis enthält 1 genau dann, wenn der Chart keine geometrische Lösung besitzt. Eine rationale Lösung ist nicht erforderlich, und das Nichtfinden rationaler Punkte ist kein Ausschluss. Der Algorithmus ist endlich, jedoch ohne hier gesicherte praktisch brauchbare Komplexität.

**hergeleitet (Prosa)** — Übertragung in alle Charakteristiken ≠2: Liefert ein Chart über ℚ ein explizites Zertifikat \(1=\sum_i g_i f_i\) mit rationalen Koeffizienten, kann man die Nenner beseitigen und \(N=\sum_i G_i f_i\) mit ganzzahligen Koeffizienten und N≠0 erhalten. Dann ist der Chart in jeder Charakteristik p mit p∤N leer. Nur die endlich vielen ungeraden Primteiler von N bleiben. Für diese braucht man je einen Nullstellensatz über GF(p), d.h. ein Zertifikat 1 im reduzierten Ideal; auch hier entscheidet man über dem algebraischen Abschluss, nicht nur durch Enumeration der GF(p)-Punkte. Die Vereinigung der Ausnahmemengen aller Charts ist endlich, wenn sämtliche Charts über ℚ ausgeschlossen werden. Ein direktes Einheitszertifikat in ℤ[1/2] würde alle Charakteristiken ≠2 gleichzeitig abdecken. Eine positive geometrische Lösung in einem dieser Ideale verhindert dagegen diesen Ausschluss und muss als Kandidat rekonstruiert werden. Eine bloße Liste negativer Rechnungen über kleinen endlichen Körpern ist für keine dieser Aussagen ein Ersatz.

### 4.3 Konkrete Ausführungsreihenfolge und Aufwand

**hergeleitet (Prosa)** — Für eine weitere Rechenhand empfehle ich folgende Reihenfolge, unter Beibehaltung der 30-Minuten-Grenze je Rechenblock aus CLAUDE.md:

1. Implementiere die exakten AF-Rangtests und (9), (13)–(17), (19)–(21). Regression: Die beiden GF(7)-Datensätze aus Anhang A müssen am Paar-Rang scheitern, der verschobene trotz des vollen Ω-Z-Rangs. Teste Vorzeichen und Rekonstruktion separat.
2. Enumeriere die numerischen Spektralprofile (Anhang B); verwerfe weitere Profile nach den Nullstellenbedingungen für M(x,y)k, sofern anwendbar. Kein Schleifenlauf über alle einzelnen 38 Y-Eigenwerte.
3. Beginne mit u=9, regulären Y-Punkten und d_P≤2. Wähle zunächst abstrakte Inzidenztypen der Rohgeraden, ohne generelle Lage oder ein Verbot mehrfacher Rohgeraden anzunehmen. Nutze (19) und den Dreipunkttest, um die freien Y-Punktcharts zu reduzieren. Bei u=8 trenne s_ω=0 und s_ω≠0; nutze (20) zur Eliminierung der nichtinzidenten Projektionen, bevor der Spektraltest ausmultipliziert wird.
4. Führe erst dann symbolische Elimination auf kleinen Inzidenz- und lokalen Rangcharts aus: Eliminationsreihenfolge lokale x,y, lokale h-Pivotvariablen, Blockmatrizen, spektrale Variablen, erst zuletzt freie Kubikkoeffizienten. Verwende für lineare Gleichungen Gauß-Elimination mit expliziten Chartnennern; nach Möglichkeit für die restlichen Ideale modular unterstützte Gröbnerbasen mit exakter Rückprüfung über ℚ. Speichere nicht nur die Meldung '1', sondern die Darstellung als Kombination der ursprünglichen ganzzahligen Gleichungen.
5. Prüfe bei jedem rationalen Einheitszertifikat seine ungeraden Ausnahmeprimzahlen wie in §4.2. Dokumentiere alle nicht behandelten Sondercharts (insbesondere κ(P)=0, P_*, mehrfache Ω-Geraden, höhere d_P). Nur eine vollständige Überdeckung ist ein gleichmäßiger Ausschluss. Bei einer positiven Lösung rekonstruiere sämtliche Brent-Gleichungen und kontrolliere das Profil im gemeinsamen SC/FE-Rahmen.

**offen** — Erwarteter Rechenaufwand: Die exakten Rangtests bei festen Daten sind klein (Matrizen bis 30 Zeilen bzw. kleine lokale Operatoren); die beiden Anhangsrechnungen sind tatsächlich ausgeführt. Eine vollständige Gröbnerbasis mit bis zu etwa 215 Parametern und allen Inzidenzcharts ist ohne weitere symbolische Reduktion nicht als praktisch absehbarer Lauf einzustufen. Als Arbeitsplanung, nicht gemessene Prognose, sind für feste Daten Sekunden, für einen kleinen stark reduzierten Chart ein Pilotlauf von Minuten und für die allgemeine Eliminierung möglicherweise weit mehr als ein einzelner Rechenblock anzusetzen. Für eine seriöse erwartete Gesamtlaufzeit fehlen Pilotdaten (Anzahl zulässiger Inzidenztypen, Restvariablen, Gradentwicklung, Speicherbedarf). Ich empfehle als Abbruchkriterium pro Chart 30 Minuten, Protokollierung der erreichten Eliminationsstufe und keine automatische Budgetverlängerung. Ein Timeout ist kein mathematischer Ausschluss. Eine Gröbnerbasis-Rechnung wurde in diesem Durchgang nicht ausgeführt.

## 5. Bilanz für die Gegenlesung

| Kontrollpunkt | Marke | Ergebnis / notwendige Nachprüfung |
|---|---|---|
| 1: Ausgangsprofil und Rest | **übernommen (Quelle)** / **hergeleitet (Prosa)** | AF §3/§8 präzisiert; A₉-Dimensionswiderspruch gilt nicht für A₁₀. GF(7)-Beispiel war nur Ω-lokal. |
| 2: Rangtest | **hergeleitet (Prosa)** | (4)–(9): u=9−dim D. Generische Karte und Kernidentität auf S zentral. |
| 2: C / K3 | **hergeleitet (Prosa)** | (10)–(17): exakte Korangsumme und Quotientenzerlegung, Klassenbudget, nur u=8,9. |
| 2: A | **offen** | Frobenius-/Hopf-Eingang nicht übertragbar; selbst konditionale Schranke u−2 ergibt keine Hyperebene. |
| 2: B | **hergeleitet (Prosa)** / **offen** | Unter Rahmenrelation Υ:F¹⁰→F³ und projizierte Gleichung (18); unbedingte Rahmenrelation und volle Invarianz offen. |
| 3: Ausschluss | **teilweise erreicht** | (19),(20) und neue uniforme Filter; kein vollständiger Ausschluss der Zweige u=8,9. |
| 4: Exaktes Rechenproblem | **hergeleitet (Prosa)** / **offen** | Chartproblem ohne Y-Einzelstellen/Ausgaben, spektral gefiltert; Entscheidbarkeit über Abschluss von ℚ, Zertifikatstransfer über Ausnahmeprimzahlen. Kein allgemeiner Eliminationslauf. |

**hergeleitet (Prosa)** — Empfohlene erste Gegenlesung: (4), insbesondere die Wahl von X₀ und die gemischten Grade; (6)–(9), insbesondere die Identifikation des Annihilators mit S^(1); danach die Vorzeichen und die doppelte Schranke in (12),(13). Diese drei Schritte sind die neuen Eingänge, von denen der Rest abhängt. Die K3-Reduktion ist unabhängig von der Rahmen-Hyperebene. Danach (19),(20) und die spektrale Chartgleichung (21) auf ihre Verwendbarkeit in der Fortsetzung prüfen.

## Anhang A/B — vollständiger ausgeführter Python-Code

**hergeleitet (Prosa)** — Teil A übernimmt ausschließlich die expliziten GF(7)-Daten aus AF Anhang A, prüft die sechs binären Gleichungen je Stelle erneut, berechnet Θ, die Ω-Zeilenränge sowie den neuen Paar-Rang. Teil B zählt ausschließlich die ungeordneten Zahlenprofile aus (13),(15),(17). Keine Enumeration aller Körper oder Geometrien und kein Test eines vollständigen Verfahrens. Standardbibliothek; sämtliche Ränge über GF(7) durch modulare Gauß-Elimination. Code:

```python
# Exact GF(7) replay of the data of A-family Appendix A.
p=7
raw=[((0,0,1),(1,0,0),(0,1,0),(0,0,1,0,0)),((0,1,1),(1,0,0),(0,1,6),(5,3,3,3,1)),((0,2,1),(1,0,0),(0,1,5),(5,0,5,1,0)),((0,2,1),(1,0,0),(0,1,5),(4,0,3,0,1)),((0,3,1),(1,0,0),(0,1,4),(0,3,0,5,1)),((0,4,1),(1,0,0),(0,1,3),(5,4,3,1,0)),((1,1,1),(1,0,6),(0,1,6),(0,6,0,6,1)),((3,2,1),(1,0,4),(0,1,5),(1,0,0,2,1)),((3,6,1),(1,0,4),(0,1,1),(5,3,3,3,1)),((4,6,1),(1,0,3),(0,1,1),(0,0,3,4,1)),((5,1,1),(1,0,2),(0,1,6),(3,0,6,2,1))]
shifts=[2,6,3,5,3,4,6,4,1,1,3]
F=[[[0,0,1,0,0,5],[0,0,1,0,0,1],[0,0,1,0,0,2]],[[0,4,0,5,6,4],[0,2,0,2,2,6],[0,0,5,0,4,5]]]
mon=((0,0),(0,1),(0,2),(1,1),(1,2),(2,2))
def rank(A):
    A=[[x%p for x in r] for r in A]; k=0
    for j in range(len(A[0])):
        i=next((i for i in range(k,len(A)) if A[i][j]),None)
        if i is None: continue
        A[i],A[k]=A[k],A[i]
        v=pow(A[k][j],-1,p); A[k]=[x*v%p for x in A[k]]
        for i in range(k+1,len(A)):
            v=A[i][j]; A[i]=[(x-v*y)%p for x,y in zip(A[i],A[k])]
        k+=1
        if k==len(A): break
    return k
def ten(a,b): return [x*y%p for x in a for y in b]
def cross(a,b): return [(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3])%p for i in range(3)]
def run(ts):
    pairs=[]; frames=[]; H=[]; th=[]; Z=[]; joint=[]; hpairs=[]
    for (n,a,b,sol),t in zip(raw,ts):
        h=sol[:3]; x,y=sol[3:]; a=tuple((u+t*v)%p for u,v in zip(a,b)); x=(x-t*y)%p
        n=cross(a,b)
        assert any(n)
        for k in range(2):
            c=[sum(h[l]*F[k][l][j] for l in range(3))%p for j in range(6)]
            assert sum(v*a[i]*a[j] for v,(i,j) in zip(c,mon))%p==a[k+1]*x%p
            assert sum(v*(a[i]*b[j]+b[i]*a[j]) for v,(i,j) in zip(c,mon))%p==(b[k+1]*x-a[k+1]*y)%p
            assert sum(v*b[i]*b[j] for v,(i,j) in zip(c,mon))%p==(-b[k+1]*y)%p
        q=ten(a,h)+[x]; pp=[-v%p for v in ten(b,h)]+[y]
        z=ten(a,q); l=[(u-v)%p for u,v in zip(ten(b,q),ten(a,pp))]; nr=[-v%p for v in ten(b,pp)]
        theta=[(b[k+1]*x-sum(h[l]*sum(fij*b[i]*a[j] for fij,(i,j) in zip(F[k][l],mon)) for l in range(3)))%p for k in range(2)]
        th.append(ten(n,h)+theta); pairs.append(q+pp); hpairs.append(q[:9]+pp[:9]); frames.append(list(a)+list(b)); H.append(h); Z.append(z); joint.append(z+l+nr)
    print('rank Theta, Koszul, Z, joint, paired, paired-H, frame, h:',rank(th),rank([r[:9] for r in th]),rank(Z),rank(joint),rank(pairs),rank(hpairs),rank(frames),rank(H))
print('GF(7), original frames:'); run([0]*11)
print('GF(7), independently shifted frames:'); run(shifts)
# Enumerate unordered numerical spectra, not geometries.
def profiles(ds,es):
    types=[(d,e) for d in range(5) for e in range(es+1)
           if 0<3*d+e and 2*d+e<=9]
    def go(i,d,e,cur):
        if d==e==0:
            yield tuple(cur); return
        for j in range(i,len(types)):
            a,b=types[j]
            if a<=d and b<=e:
                yield from go(j,d-a,e-b,cur+[(a,b)])
    return list(go(0,ds,es,[]))
for u in (8,9):
    ds=20-u; es=3*u-22
    a=profiles(ds,es)
    assert all(sum(3*d+e for d,e in x)==38 for x in a)
    print('u, sum_delta, sum_epsilon, unordered profiles, min/max classes:',u,ds,es,len(a),min(map(len,a)),max(map(len,a)))

```

**hergeleitet (Prosa)** — Vollständige Rohausgabe des ausgeführten Skripts:

```text
GF(7), original frames:
rank Theta, Koszul, Z, joint, paired, paired-H, frame, h: 11 9 9 11 11 9 3 3
GF(7), independently shifted frames:
rank Theta, Koszul, Z, joint, paired, paired-H, frame, h: 11 9 11 11 11 11 4 3
u, sum_delta, sum_epsilon, unordered profiles, min/max classes: 8 12 2 341 3 14
u, sum_delta, sum_epsilon, unordered profiles, min/max classes: 9 11 5 2733 3 16
```
