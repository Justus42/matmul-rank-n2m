Außerhalb der Stufen, ungeprüft, kein Status.

# Moonshot I — Defektstabile Operatorstarrheit: symmetrisches Lift-Büschel

**hergeleitet (Prosa)** — Ergebnis dieses ersten Durchgangs: Die Operatorbrücke aus dem Vorschlag trägt im gesamten exakten A-Split-Fall, ohne A-Profil, Frobeniusrelation oder Voraussetzung an die Charakteristik. Das gesuchte Lift-Kernlemma ist äquivalent zu einer Normalrangschranke für ein lineares Matrizenbüschel. Neu ist dessen Symmetrie: Es entsteht aus einem eingebetteten Unterraum binärer symmetrischer Quadrattensoren. Alle rechten Minimalindizes sind mindestens zwei; Minimalindex zwei entspricht genau einem vollständigen binär-quadratischen Paket. Mit deren Zahl h₂ erhält man die konditionale Zwischenbilanz

$$7r\ge34m+4\eta-h_2.$$

Dies ist noch keine Verbesserung der allgemeinen Schranke 63/13. Ein Satz h₂ ≤ 4η + c·dim D mit einer universellen Konstanten c < 1 würde jedoch schon im exakten Split-Fall über 63/13 hinausführen. Der stärkere Lift-Kernsatz, der diesen Fall vollständig abschließen würde, bleibt offen.

**gerechnet (Programm)** — HK3, HK8, HK8⊕HK8, verschränkte und gedrehte Kopien, HK8 mit einer Rang-zwei-B-Spalte sowie HK8⊕naiv1 bestehen die exakten Kontrollen über Q. HK8 und seine Kopien sind nichttriviale Kontrollen: Die Paarrelationsräume haben Dimension eins bzw. zwei, der Liftrang ist ebenso eins bzw. zwei. Die vollständigen Brent-Gleichungen wurden für alle tatsächlich verwendeten Verfahren geprüft. Kein rechter singulärer Block in diesen Lift-Büscheln. Keine Stichprobenfolgerung auf beliebige Verfahren.

## 0. Lesestand, Ziel und Abbruch

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, `main`, Commit [`9be650a601ef6828cbe3e2c09fc71da545186b5d`](https://github.com/Justus42/matmul-rank-n2m/commit/9be650a601ef6828cbe3e2c09fc71da545186b5d). Lesebasis im Zusammenhang des vorangegangenen Moonshot-Vorschlags: `README.md`, `STATUS.md` (nur Überblick), `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` §§2–7, `chatgpt-zweitmeinung-steigung.md`, `chatgpt-inzidenzlemma.md`, `claudecode-hk-inzidenzen.py` (Datenkonventionen, zulässige Basiswechsel), `erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md` (GO, Q1–Q5 und Q14), `erkundung/ideensammlung.md`. Testdaten `verfahren/3x2x6-r30-hk71.json` (erster Dreierblock), `verfahren/3x2x8-r40-hk71.json` (ganz); für Vorläufe auch HK5/HK7. Kein formaler Repo-Auftrag; der Forschungsangriff und die Beschränkung auf den exakten Split-Fall sind selbst gewählt gemäß Justus' Startsignal. Keine Repository-Änderung, kein Lean, keine Fremdmodell-Anfrage, kein vollständiger Neuheitsabgleich.

**offen** — Abbruchregel des ersten Durchgangs: Kernlemma auf tatsächlichen HK-Verfahren und zulässigen Mischungen prüfen; wenn ein sich linear vervielfältigender Gegenbefund entsteht, diese konkrete Fassung ablegen. Andernfalls präzises Strukturproblem angeben. Nicht zugleich die allgemeine Split-Defekt-Stabilität oder alle A₁₁-Fälle bearbeiten. Ein allgemeiner Gegenbeispiel- oder Ausschlusssatz wird nicht beansprucht.

## 1. Vom exakten Split zum gemeinsamen Operator (M1)

**übernommen (Quelle)** — Exakte A-Split-Abflachung Δ_A=0. Schreibe ℓ=|Ω| für die Rang-zwei-Erstfaktoren, r=6m−ℓ und k=3m−ℓ. V=X aus der Konik-Begleitdatei: Annihilator der Ω-Ausgabefaktoren in E=A⊗W, A=F³, W=F^m. Also dim V=k, |Y|=2k. Die Blockgleichungen B_u C_t A_u=δ_tu I₂ und die Konik-Rahmenäquivalenz (Begleitdatei §§3–4) werden übernommen. Insbesondere sind die markierten dualen Y-Vektoren Teil der Eingabe, nicht nur deren Summenräume.

**hergeleitet (Prosa)** — Nach Bedarf Körpererweiterung und gemeinsamer innerer Scherung A_t→A_t H, B_t→H⁻¹ B_t; wähle eine Linearform g auf A mit g(a_t)≠0 an jeder ersten Spalte, dann reskaliere jeden A-Faktor mit reziproker Reskalierung seines B-Faktors. Es gilt g(a_t)=1, A_t=(a_t,b_t), B_t=(p_t;q_t). Diese Normalisierung ist über einem unendlichen Erweiterungskörper möglich und erhält die Tensorzerlegung sowie Split-Exaktheit. Für s∈Y ist b_s=β_s a_s. Schreibe

$$z_t=a_t\otimes q_t,\quad w_t=a_t\otimes p_t,\quad l_t=b_t\otimes q_t-a_t\otimes p_t,\quad n_t^{row}=-b_t\otimes p_t.$$

Auf Ω liefern die exakten Blockgleichungen z_t,l_t,n_t^{row}∈V und die ℓ Klassen [b_t⊗q_t]=[a_t⊗p_t] als Basis von E/V; dies folgt durch Auswertung mit den C_u (Diagonaleinträge sind δ_ut, gemischte Einträge null). Auf Y sind z_s,w_s∈V. Die Paare c_s=(z_s,w_s) bilden eine Basis von V². Die dualen Funktionale sind

$$d_s(v,w)=\langle C_s,\beta_s v+w\rangle.$$

Dies ist gerade die Biorthogonalität (iii) des exakten Konik-Rahmens in der Reihenfolge (q,p). Definiere Kc_s=β_s c_s. Aus d_s(0,v)=⟨C_s,v⟩ und d_s(v,0)=β_s⟨C_s,v⟩ folgt K(0,v)=(v,0). Daher gibt es eindeutige Operatoren T,N auf V mit

$$K(v,w)=(Tv+w,-Nv).\tag{M1}$$

Für Ω annihiliert C_s den Rohvektor (b_t−β_s a_t)⊗(p_t+β_s q_t). Also ist ⟨C_s,β_s² z_t−β_s l_t+n_t^{row}⟩=0. Auswertung aller dualen d_s liefert K²(0,z_t)−K(0,l_t)+(0,n_t^{row})=0, damit Tz_t=l_t und Nz_t=n_t^{row}. Diese Operatoridentitäten sind somit nicht auf den A-Familienrahmen beschränkt.

Sei π_f die Kontraktion im ersten Faktor mit der Linearform f. π_g|V ist surjektiv: q_Ω=π_g z_Ω, und p_Ω=g(b_Ω)q_Ω−π_g l_Ω liegen in π_g V; dasselbe gilt für q_Y,p_Y. Alle rechten Eingabezeilen zusammen spannen W, sonst widerspricht eine nichtnullige gemeinsame annihilierte Eingabe der vollständigen Brent-Identität. Setze V∞=ker π_g, dim V∞=k−m.

**hergeleitet (Prosa)** — Definiere für jede Linearform f den Operator 𝒜_f auf V² durch 𝒜_f c_s=f(a_s)c_s. Alle 𝒜_f kommutieren miteinander und mit K; 𝒜_g=I. Bezeichne die Blockmatrix auf V⊕V mit

$$\mathcal A_f=\begin{pmatrix}A_f&B_f\\C_f&E_f\end{pmatrix}.$$

Die Kontraktionsgleichung (π_g⊕π_g)𝒜_f=π_f⊕π_f gilt auf der Y-Basis und damit überall. K𝒜_f=𝒜_f K gibt A_f−E_f=T B_f, C_f=−N B_f. Also mit

$$\mathcal B=(\pi_g,\pi_gT,-\pi_gN),\qquad D=\ker\mathcal B,\quad d=\dim D$$

gilt im B_f⊂D: Die erste und dritte Kontraktion verschwinden unmittelbar, die zweite aus π_g(A_f−E_f)=0. Die anderen beiden Blockgleichungen der Kommutation ergeben nach Anwenden von π_g

$$\boxed{\mathcal B A_f=(\pi_f,\pi_fT,-\pi_fN).}\tag{M2}$$

Dies ist die vollständige Brücke, die im Startvorschlag nur skizziert war. Keine Invarianz von D unter T,N angenommen. Insbesondere folgt aus d=0 die Blockdiagonalform 𝒜_f=diag(A_f,A_f); im Allgemeinen bleiben die Nebendiagonalbilder gemeinsam in D bzw. N D.

## 2. Exakter Lift, Rangbilanz und Matrizenbüschel

**hergeleitet (Prosa)** — Für ω∈Ω setze c_ω^A=b_ω−g(b_ω)a_ω∈ker g, u_ω=(q_ω,p_ω), U′=span u_ω und u=dim U′; U:F^ℓ→W² sendet e_ω auf u_ω. R=ker U. Hier ist c_ω^A ein linker Richtungsvektor, nicht der Y-Basisvektor c_s. Definiere linear in f die Spaltenabbildung

$$M_f e_\omega=(A_f-f(a_\omega)I)z_\omega.\tag{M3}$$

Aus (M2) und Tz=l,Nz=n^{row} folgt

$$\mathcal B M_f e_\omega=(0,f(c_\omega^A)q_\omega,f(c_\omega^A)p_\omega).\tag{M4}$$

Insbesondere M_f hat Bild in V∞. Für generisches f ist die Diagonalmatrix D_f=diag(f(c_ω^A)) invertierbar. Der Lift auf R ist dann

$$\mathcal L_f=M_f D_f^{-1}|_R:R\to D.$$

Die zusätzliche Bilddimension η=dim(𝓑(V∞)/(0×U′)) ist wohldefiniert durch (M4). Rang-Nullität gibt

$$u=2m-\ell-d-\eta,\qquad \dim R-d-\eta=2(\ell-m).\tag{M5}$$

M_fD_f⁻¹ bildet die Paarerzeuger auf Lifts ab. Da 𝓑 ihr Bild auf U′ projiziert, ist rk M_f=u+rk 𝓛_f. Äquivalent identifiziert D_f den Kern von M_f mit ker 𝓛_f. Der gewünschte Satz dim ker 𝓛_f≤η würde daher ℓ≤m liefern; äquivalent ist der Normalrang von M_f mindestens ℓ−η. Bis hierher ist dies eine genaue Reduktion, nicht der gesuchte Beweis.

Da M_g=0, wählen wir zwei Linearformen f₀,f₁, deren Einschränkungen eine Basis von H_∞^* bilden, H_∞=ker g. Setze M(t)=M_{f₀}+tM_{f₁} über F(t). Sei h=ℓ−rk_{F(t)} M(t) die generische Rechtsnullität. Weil M_f in 𝓑⁻¹(0×U′)⊂V∞ liegt, gilt

$$h\ge \ell-u-d=2(\ell-m)+\eta.\tag{M6}$$

Der Moonshot-Kernsatz lautet h≤η. Ein einzelner zulässiger f-Wert mit vollem Spaltenrang beweist vollen Normalrang für das konkrete Büschel, nicht für andere Verfahren. Ein singulärer Spezialwert widerlegt den generischen Satz dagegen nicht.

## 3. Neue Symmetrie — warum die kurzen Ketten ausgeschlossen sind

**hergeleitet (Prosa)** — Aus 𝒜_h𝒜_f=𝒜_f𝒜_h folgt in den oberen linken Blöcken A_h A_f+B_h C_f=A_f A_h+B_f C_h. Nach Kontraktion mit π_g fallen beide B-Terme weg. Daher

$$\pi_h A_f=\pi_f A_h.$$

Auf z_ω=a_ω⊗q_ω gilt π_h z_ω=h(a_ω)q_ω. Somit

$$\boxed{\pi_h M_f=\pi_f M_h.}\tag{M7}$$

Das ist eine zusätzliche Struktur des tatsächlichen vollständigen Y-Rahmens, nicht bloß eine Folge des Paar-Rangs. Sie gilt auch wenn B_f≠0. Analog liefert (M2) durch Anwenden von π_gT und −π_gN auf die obere linke Kommutatorgleichung eine symmetrische zweite Momentenabbildung; nach dem Abzug f(a) treten dort die antisymmetrischen Normalenkoeffizienten (h(a)f(b)−f(a)h(b))(q,p) auf. Dieser Zusatz wird unten nicht benötigt.

Wähle e₀,e₁ als Basis von H_∞ dual zu f₀,f₁ und bilde

$$\mathcal S:F^\ell\longrightarrow H_\infty\otimes V_\infty,\quad v\longmapsto e_0\otimes M_{f_0}v+e_1\otimes M_{f_1}v.$$

Da V∞⊂H_∞⊗W, besagt (M7) genau

$$\mathcal S(F^\ell)\subseteq\Gamma^2H_\infty\otimes W,\tag{M8}$$

wobei Γ² die unter Vertauschung invarianten Tensoren bezeichnet (kein Quotient Sym²; gilt auch in Char. 2).

**hergeleitet (Prosa)** — 𝒮 ist injektiv. Aus 𝒮(v)=0 folgt M_{f_i}v=0 und nach (M4) Σv_ω f_i(c_ω^A)u_ω=0 für i=0,1. Also Σv_ω c_ω^A⊗u_ω=0. Die 2ℓ Vektoren a_ω⊗u_ω,b_ω⊗u_ω sind bereits modulo V² unabhängig, weil ihre Bilder die beiden Kopien der Basis [b_ω⊗q_ω] liefern. Da c_ω^A=b_ω−g(b_ω)a_ω≠0, sind die ℓ Vektoren c_ω^A⊗u_ω unabhängig. Also v=0. Das benutzt die exakte Ω-Quotientenbasis, nicht das gesuchte Kernlemma.

**hergeleitet (Prosa)** — Sei v(t)∈F[t]^ℓ eine nichtnullige polynomiale Lösung von M(t)v(t)=0. Wegen (M8) hat 𝒮(v(t)) die symmetrischen Koeffizienten (a(t),b(t),c(t))∈W[t]^3 in der Basis e₀², e₀⊗e₁+e₁⊗e₀, e₁². Kontraktion mit f₀+t f₁ ergibt a+t b=0 und b+t c=0, daher

$$\boxed{\mathcal S(v(t))=(e_1-t e_0)^2\otimes c(t).}\tag{M9}$$

Wegen Injektivität von 𝒮 ist c(t)≠0, und deg v=deg 𝒮(v)=deg c+2 (der e₀²-Koeffizient ist t²c). **Jeder nichtnullige polynomiale Rechtskernvektor hat somit Grad mindestens zwei.** Äquivalent besitzen sämtliche rechten Kronecker-Minimalindizes ν≥2; insbesondere sind Index 0 und Index 1 ausgeschlossen. Keine Division durch zwei und keine Anwendung auf einen bloßen willkürlichen Ω-Teildatensatz. Der Satz gilt im ganzen exakten Split-Rahmen, auch wenn η,d positiv und B_f nichtnullig sind.

## 4. Index zwei ist genau ein quadratisches Paket

**hergeleitet (Prosa)** — Definiere den Paketkanalraum

$$G_2=\{w\in W:\Gamma^2H_\infty\otimes w\subseteq\mathcal S(F^\ell)\}.$$

Dies ist ein linearer Unterraum. Nach (M9) ist jeder polynomiale Kernvektor vom Grad zwei eindeutig einem nichtnulligen konstanten c(t)=w∈G₂ zugeordnet: Seine drei Koeffizientenbilder sind e₁²⊗w, −(e₀⊗e₁+e₁⊗e₀)⊗w, e₀²⊗w. Umgekehrt liefern diese drei Paketvektoren, sofern enthalten, über die injektive Abbildung 𝒮 genau einen solchen Kernvektor. Der Raum polynomialer Kernvektoren vom Grad ≤2 ist also isomorph zu G₂. In der üblichen Kronecker-Normalform eines linearen Büschels zählt seine Dimension wegen des Ausschlusses von Grad 0,1 genau die Anzahl h₂ der rechten Minimalindizes 2. Somit

$$\boxed{h_2=\dim G_2.}\tag{M10}$$

Dies liefert einen linearen, exakten Test für die gefährlichsten verbleibenden Ketten. Allgemein entspricht ein Minimalindex ν einem polynomialen Kanal c(t) vom Grad ν−2 in (M9). Höhere Ketten sind damit als Veronese-Pakete mit nichtkonstantem Kanal formuliert, nicht als einzelne spektrale Fälle.

Aus (M8) folgt zusätzlich

$$G_2\subseteq G_\infty(g):=\{w\in W:H_\infty\otimes w\subseteq V\}.$$

G_∞ hängt nur vom tatsächlich gewählten Ω-Ausgaberaum und der affinen Kontraktion g ab. In Matrixsprache:

$$G_\infty(g)=\{w: w^T C_\omega\in Fg\ \text{für alle }\omega\in\Omega\}.$$

Dabei C_ω ist in der Kernkonvention m×3. Dies ist der gemeinsame Links-Kern zweier unabhängiger Auswertungen des alten Ω-Netzes [C_ω x], nicht dessen einzelner generischer Linkskorang. Für G_∞=0 sind keine quadratischen Pakete möglich. **Nicht** als universelles Nulllemma vorschlagen: HK8⊕naiv1 liefert unten G_∞≠0, aber keine Pakete. Die Einbettung 𝒮 muss benutzt werden.

## 5. Quantitative Folge: präzise Schwelle zum Überschreiten von 63/13

**hergeleitet (Prosa)** — In der Kronecker-Normalform hat jeder rechte singuläre Block mit Minimalindex ν genau ν+1 Spalten. Die Anzahl rechter Blöcke ist h. Nach (M9) verbrauchen die h₂ Blöcke vom Index zwei je drei Spalten, alle übrigen mindestens vier. Folglich

$$\ell\ge3h_2+4(h-h_2)=4h-h_2.$$

Zusammen mit (M6) ergibt dies 7ℓ≤8m−4η+h₂ und r=6m−ℓ:

$$\boxed{7r\ge34m+4\eta-h_2.}\tag{M11}$$

Der alte Quotientendimensionstest 3u≥2ℓ (direkt aus den 2ℓ unabhängigen Ω-Quotientenvektoren in A⊗U′) und (M5) ergeben unabhängig

$$5r\ge24m+3(d+\eta).\tag{M12}$$

**hergeleitet (Prosa)** — Drei quantitativ überprüfbare Ziele:

1. Starkes Moonshot-Ziel: h≤η. Dann ℓ≤m und r≥5m im gesamten exakten Split-Fall.
2. Zwischenziel: h₂≤4η, etwa G₂=0. Dann r≥(34/7)m ≈ 4,857142857m im exakten Split-Fall. Das ist streng größer als 63/13 (Differenz 1/91), aber nur eine **konditionale** Folgerung in dieser Teilklasse.
3. Defektstabile Benchmark-Variante: h₂≤4η+c d mit einer universellen Konstante c≥0. Aus dreimal (M11) und c-mal (M12) folgt

$$r\ge\frac{102+24c}{21+5c}m+\frac{3c\eta}{21+5c}.\tag{M13}$$

Für c=1 ist die Steigung genau 63/13; c<1 würde sie übertreffen; c=0 ergibt 34/7. Diese Schwelle ist kein bereits hergeleitetes Paketbudget. Der neue Beweisangriff ist jetzt, quadratische Pakete nicht durch bloße Netzkoränge, sondern durch die tatsächlich eingebettete Symmetrie und die vollständige duale Y-Basis zu kontrollieren.

**offen** — Kein Beleg für h₂≤4η+c d, auch nicht für c=1. Kein allgemeines Normalranglemma h≤η. Die vorhandenen Abflachungs- und KCF-Rechnungen allein beweisen nicht diese Zielschranken. Für Δ_A>0 fehlt darüber hinaus die Stabilisierung des Operators und der unabhängigen Ω-Klassen. Eine Verbesserung nur bei Δ_A=0 verbessert die allgemeine Lean-Untergrenze nicht automatisch. Die vorliegende 63/13-Schranke ist unabhängig von dieser Erkundung.

## 6. Exakte Positivkontrollen und Mischungen (M2/M3 des Arbeitsplans)

**gerechnet (Programm)** — Python 3, SymPy 1.14.0, exakte rationale Matrixrechnung. Die original ganzzahligen HK-Daten wurden kompakt im Programm eingebettet; jede Eingabezerlegung (auch jede Mischung) wird vor der Auswertung über alle 6·2m·3m Brent-Koeffizienten geprüft. Die NumPy-Brent-Rechnung verwendet ausschließlich nachgewiesen ganzzahlige, gegen int64-Überlauf abgesicherte Eingaben. Die anschließenden Ränge verwenden DomainMatrix bzw. Nullräume in SymPy. Die Formeln (M1)–(M8), die direkte Defektbilanz, die injektive gemeinsame Spaltenabbildung und G₂ werden unabhängig aus den Daten geprüft. Für G₂ wird die linke Annihilatormatrix des 3m×ℓ-Symmetriebildes berechnet und auf die drei Koordinatenblöcke eingeschränkt. G_∞ wird unmittelbar aus den Ω-Ausgaben ermittelt. Die vollständige Rohausgabe steht unten.

| Verfahren (Q) | ℓ | u | d | η | dim R | rk 𝓛_f | h | G_∞-Dim. | h₂ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| HK3 | 3 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| HK8 | 8 | 7 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |
| HK8⊕HK8 | 16 | 14 | 2 | 0 | 2 | 2 | 0 | 0 | 0 |
| verschränkte HK8-Kopien | 16 | 14 | 2 | 0 | 2 | 2 | 0 | 0 | 0 |
| HK8 mit Rang-zwei-B-Term | 8 | 7 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |
| HK8⊕gedrehtes HK8 | 16 | 14 | 2 | 0 | 2 | 2 | 0 | 0 | 0 |
| HK8⊕naiv1 (m=9,r=46) | 8 | 7 | 3 | 0 | 1 | 1 | 0 | 1 | 0 |

**hergeleitet (Prosa)** — Ein vollständiger Spaltenrang an einem zulässigen f bestätigt h=0 für das jeweilige Büschel in der getesteten Karte. Bei HK8⊕HK8 werden zwei echte Paarrelationen erfasst. Der gemeinsame direkte Summenaufbau von V und den Y-Basen macht die Operatoren, D, η und die Lift-Abbildungen additiv für ein gemeinsames generisches Koordinatensystem; mithin auch die Normalnullität. Zulässige Y-Basiswechsel innerhalb desselben (linker Punkt P, inneres Etikett β)-Eigenraums lassen K und alle 𝒜_f unverändert, weil diese dort skalare Operatoren sind. Sie ändern die Ω-Daten nicht. Die geprüfte Mischung zwischen Kopien und der HK8-Rang-zwei-B-Basiswechsel sind gerade solche Änderungen. Das ist der Unterschied zur früheren nicht invarianten termweisen Inzidenzzählung. Für andere Mischungen, die Eigenetiketten ändern, wird keine Invarianz behauptet.

**offen** — Alle vorliegenden exakten Kontrollen haben η=0 und rang B_f=0 in den ausgewerteten Karten; die Prosa (M2),(M7) erlaubt diese Größen positiv, der Programmteil demonstriert noch keine echte nichtblocktreue Lage. Die Beispiele HK8⊕naiv1 zeigen auch, dass rk 𝓛=d oder G_∞=0 keine notwendigen Aussagen für beliebige (nicht optimal kurze) exakte Verfahren sind. Der Vergleich mit den F₂-Sechserkernen und dem angebauten Kern 24/25 wurde nicht ausgeführt: Sie haben keine bekannte vollständige Y-Basis; die Lift-Matrix ist deshalb dort nicht aus den Kerndaten allein definiert. Ein erster modularer Pilot über F101/F103 mit HK3/5/6/7/8 und HK3-Mischungen bestätigte dieselbe Lift-Kappe, wird nicht als zusätzlicher Nachweis in diesem Bericht verwendet. Anfängliche Testläufe mit einer fehlerhaften manuellen HK8-Kompaktübertragung bzw. einer nichtunimodularen Drehung wurden durch die Brent-Prüfung abgefangen; der Datensatz und die Drehung sind korrigiert. Der vollständige abschließende Lauf folgt unverändert. Ein f-Wert der gedrehten Kopien hat Nullnenner und wird ausdrücklich als unzulässig verworfen, nicht als Kerngegenbeispiel.

## 7. Nächster Forschungsangriff, nicht schon ausgeführt

**offen** — Vorrangig: Paketlemma h₂≤4η+c d, zunächst c=1 als Kalibrierung, dann c<1 als echte neue Steigung in der exakten Schicht. Die kleine geometrische Aufgabe lautet: Falls ein ganzer binärer Quadratraum Γ²H_∞⊗w im Bild der Ω-Displacement-Matrix liegt, welche zusätzlichen globalen Kosten erzwingt die **vollständige** duale Y-Basis? Dabei w nicht mit irgendeinem Element des Ω-Netzkerns gleichsetzen. Die antisymmetrischen Normalenkoeffizienten aus §3 und die Injektivität von GO (Q4) geben zwei neue, konkret zusammenführbare Nebenbedingungen. Noch nicht gezeigt, dass sie das gewünschte Budget erzwingen.

Erster konkreter Prüfstein: G₂ statt nur G_∞ in künstlichen oder exakten Rahmenvarianten mit η>0 bzw. B_f≠0. Ein abstraktes symmetrisches Büschel kann durchaus ein vollständiges quadratisches Paket enthalten (ganzer Γ²H_∞⊗w), also muss der nächste Satz die eingebetteten Ω- und Y-Daten benutzen. Keine allgemeine SAT-/Profilrechnung und keine Wiederholung der alten Netzkorang-Suche. Falls eine tatsächliche HK-Mischung das generische Kernlemma widerlegt, dessen Direkt-Summen-Verhalten prüfen und die konkrete Fassung gemäß Abbruchregel ablegen. Erst nach dieser Gegenlesung zur Stabilität bei Δ_A>0 übergehen.

**offen** — Gegenlesung besonders nötig: Herleitung aus exaktem Split statt A-Profil (§1), gemeinsames Bild in D, Symmetrie (M7), Minimalindex-Identifikation (M9)–(M10), Spaltenbudget (M11) und die Abgrenzung zur allgemeinen Steigung. Kein Statuswechsel. Ende des ersten Durchgangs.

## Anhang A — Vollständiger ausgeführter Python-Code

```python
"""Exact control of the lift lemma in the Delta_A=0 case.
Source: Justus42/matmul-rank-n2m, 9be650a601ef6828cbe3e2c09fc71da545186b5d,
verfahren/3x2x6-r30-hk71.json (first 15 terms, first 3 columns),
verfahren/3x2x8-r40-hk71.json (all terms).
Compact encoding: '-' = -1, '0'=0, '1'=1. Full Brent identities checked first.
"""
import sympy as s
from itertools import product
import numpy as np
HK3 = '''010000 100100 101100000
1-0000 100000 1-0000100
001-00 000010 0001-00-0
001000 010010 010011000
000001 000001 000001101
000010 001000 001000011
01-000 1000-0 0-0-00000
010-00 000110 000-00000
10-000 110000 010000000
00010- 01-01- 00000-000
001--1 01-000 0000000-0
001-01 01-010 00000-010
-1001- 000-01 000000100
-00010 -01-01 00-000000
-10010 -00-01 001000-00'''
HK8 = '''010000 1000000010000000 100000001000000000000000
1-0000 1000000000000000 1-0000010000000--000000-
001000 0100000001000000 010000000100000001000000
001-00 0000000001000000 000000001--0000000000000
000001 0010000000100000 001000000010000000100000
00001- 0010000000000000 0000000000000000011-0000
100000 0001000000010000 000100000001000000010000
1-0000 0000000000010000 001--0000000000000000000
000100 0000100000001000 000010000000100000001000
001-00 0000100000000000 0000010000011-0000000000
000010 0000010000000100 000000000000010000000100
00001- 0000000000000100 00000010000000-000001--0
010100 0000001000000010 000000000000001000000010
1-1-00 0000001000000000 000001000000001-00000000
100010 0000000100000001 000000010000000000000000
1-001- 0000000000000001 00000010000000-0-000000-
01-000 100000000-000000 0-000000-000000000000000
010-00 0000000011000000 00000000-000000000000000
10-000 1100000000000000 010000000000000000000000
00010- 0000000001-00000 0000000000-0000000000000
0010-0 01-0000000000000 00000000000000000-000000
00100- 0010000001000000 00000000001000000-000000
-00001 00100000000-0000 00-0000000000000000-0000
0-0001 0000000000110000 00-000000000000000000000
-00010 0011000000000000 000000000000000000010000
010-00 000000000001-000 0000-0000000000000000000
10-000 0001-00000000000 00000000000-000000000000
100-00 0000100000010000 00001000000-000000000000
0001-0 0000100000000-00 0000010000000-000000-000
00010- 0000000000001100 00000000000000000000-000
0010-0 0000110000000000 00000-000000010000000000
0-0-01 00000000000001-0 00000010000000-0000000-0
-0-010 000001-000000000 00000-000000000000000000
0-0-10 0000001000000100 00000--00000001000000010
-101-0 000000100000000- 000000-00000001-00000000
00010- 0000000000000011 000000-00000001000000000
0010-0 0000001100000000 000000000000000100000000
000001 00000000-0000001 0000000000000000-0000000
000010 -000000100000000 0000000-0000000100000001
1-0010 1000000000000001 0000000-0000000110000001'''

def decode(src,m):
    return [tuple(s.Matrix(k,n,[{'-':-1,'0':0,'1':1}[c] for c in v]) for v,(k,n) in zip(line.split(),[(3,2),(2,m),(3,m)])) for line in src.splitlines()]
def flat(M): return s.Matrix(list(M))
def row(M,i): return M[i,:].T
def outer(a,b): return flat(a*b.T)
def dot(a,b): return (a.T*b)[0]
def stack(*xs): return s.Matrix.vstack(*xs)
def cols(xs,n): return s.Matrix.hstack(*xs) if xs else s.zeros(n,0)
def rank(M): return M.to_DM().rank()
def zero(M): return M == s.zeros(*M.shape)
def check_brent(S):
    m=S[0][1].cols
    assert all(x.q==1 for term in S for M in term for x in M)
    max_entry=max(abs(int(x)) for term in S for M in term for x in M)
    assert len(S)*max_entry**3 < 2**63
    a=np.array([list(A) for A,B,C in S],dtype=np.int64)
    b=np.array([list(B) for A,B,C in S],dtype=np.int64)
    c=np.array([list(C) for A,B,C in S],dtype=np.int64)
    out=np.einsum('ta,tb,tc->abc',a,b,c)
    want=np.zeros((6,2*m,3*m),dtype=np.int64)
    for i,k,j in product(range(3),range(2),range(m)): want[2*i+k,m*k+j,m*i+j]=1
    assert np.array_equal(out,want)
def naive(m):
    out=[]
    for i,k,j in product(range(3),range(2),range(m)):
        A=s.zeros(3,2);B=s.zeros(2,m);C=s.zeros(3,m)
        A[i,k]=B[k,j]=C[i,j]=1;out.append((A,B,C))
    return out

def direct(S1,S2):
    m,n=S1[0][1].cols,S2[0][1].cols
    return [(A,B.row_join(s.zeros(2,n)),C.row_join(s.zeros(3,n))) for A,B,C in S1]+[(A,s.zeros(2,m).row_join(B),s.zeros(3,m).row_join(C)) for A,B,C in S2]
def mix(S, split):
    S=list(S)
    for i in range(split):
        for j in range(split,len(S)):
            A,B,C=S[i]; A2,B2,C2=S[j]
            if A==A2 and rank(A)==1:
                S[i]=(A,B,C+C2); S[j]=(A2,B2-B,C2)
                return S,(i+1,j+1)
    raise ValueError('no equal rank-one first factor')

def proportional(A,B):
    a,b=list(A),list(B)
    i=next((i for i,x in enumerate(a) if x),None)
    if i is None or not b[i]: return None
    t=b[i]/a[i]
    return t if B==t*A else None

def mix_B2(S):
    for i,(A,B,C) in enumerate(S):
        if rank(A)!=1: continue
        for j in range(i+1,len(S)):
            A2,B2,C2=S[j]; lam=proportional(A,A2)
            if lam is None or rank(B+lam*B2)!=2: continue
            out=list(S);out[i]=(A,B+lam*B2,C);out[j]=(A,lam*B2,C2-C)
            return out,(i+1,j+1)
    return None,None

def mix_A(S):
    for i,(A,B,C) in enumerate(S):
        if rank(A)!=1: continue
        for j in range(i+1,len(S)):
            A2,B2,C2=S[j]; lam=proportional(B,B2)
            if lam is None or rank(A2)!=1: continue
            if rank(A+lam*A2)!=1 or proportional(A,A2) is not None: continue
            out=list(S);out[i]=(A+lam*A2,B,C);out[j]=(lam*A2,B,C2-C)
            return out,(i+1,j+1)
    return None,None

def analyze(S,g,f,tag):
    m=S[0][1].cols;n=3*m;g=s.Matrix(g);f=s.Matrix(f)
    t=next(t for t in range(100) if all(dot(g,A[:,0]+t*A[:,1])!=0 for A,B,C in S))
    O=[];Y=[]
    for A,B,C in S:
        aa=A[:,0]+t*A[:,1]; c=dot(g,aa); a=aa/c;b=A[:,1]/c
        p=c*row(B,0);q=c*(row(B,1)-t*row(B,0));beta=dot(g,b)
        z=outer(a,q);w=outer(a,p);l=outer(b,q)-w;N=-outer(b,p)
        item=(a,b,p,q,z,w,l,N,flat(C),beta)
        (O if rank(A)==2 else Y).append(item)
    ell=len(O); k=n-ell
    assert len(Y)==2*k
    Z=cols([x[4] for x in Y],n); W=cols([x[5] for x in Y],n);F=stack(Z,W)
    V=cols(Z.row_join(W).columnspace(),n);assert V.cols==k
    dual=s.Matrix.vstack(*[s.Matrix([[*(x[9]*x[8]),*x[8]]]) for x in Y]);assert dual*F==s.eye(2*k)
    beta=s.diag(*[x[9] for x in Y]);K=F*beta*dual
    M=F*s.diag(*[dot(f,x[0]) for x in Y])*dual
    T=K[:n,:n];N=-K[n:,:n];A=M[:n,:n];Bf=M[:n,n:]
    pi=lambda h:s.kronecker_product(h.T,s.eye(m))
    P=pi(g);Bop=stack(P,P*T,-P*N)
    assert K[:n,n:]*V==V and zero(K[n:,n:]*V)
    assert zero((M*K-K*M)*stack(V.row_join(s.zeros(n,k)),s.zeros(n,k).row_join(V)))
    assert zero(Bop*Bf*V) and zero((P*A-pi(f))*V)
    assert zero((P*T*A-pi(f)*T)*V) and zero((-P*N*A+pi(f)*N)*V)
    assert all(T*x[4]==x[6] and N*x[4]==x[7] for x in O)
    U=cols([stack(x[3],x[2]) for x in O],2*m);R=cols(U.nullspace(),ell)
    u=rank(U);d=k-rank(Bop*V);eta=k-m-d-u
    assert rank(P*V)==m and eta>=0
    den=[dot(f,x[1])-dot(f,x[0])*x[9] for x in O]
    if not all(den):
        print(f'{tag}: inadmissible f (zero denominator)'); return None
    L=cols([(A*x[4]-dot(f,x[0])*x[4])/h for x,h in zip(O,den)],n)
    assert Bop*L==stack(s.zeros(m,ell),U)
    Lr=L*R;lr=rank(Lr);kr=R.cols-lr
    # New symmetric displacement pencil and quadratic packet test.
    e0,e1=g.T.nullspace()
    P0,P1=cols([g,e0,e1],3).inv()[1,:].T,cols([g,e0,e1],3).inv()[2,:].T
    ZO=cols([x[4] for x in O],n)
    def disp(h):
        Ah=(F*s.diag(*[dot(h,x[0]) for x in Y])*dual)[:n,:n]
        return Ah*ZO-ZO*s.diag(*[dot(h,x[0]) for x in O])
    M0,M1=disp(P0),disp(P1)
    assert zero(P*M0) and zero(P*M1)
    assert pi(P1)*M0==pi(P0)*M1 and rank(stack(M0,M1))==ell
    S=stack(pi(P0)*M0,pi(P1)*M0,pi(P1)*M1)
    assert rank(S)==ell
    H=cols(S.T.nullspace(),3*m).T
    packet_dim=m-rank(stack(H[:,:m],H[:,m:2*m],H[:,2*m:]))
    G=m-rank(s.Matrix.vstack(*[y.T*s.Matrix(3,m,list(x[8])) for x in O for y in [e0,e1]])) if O else m
    assert 0<=packet_dim<=G and (kr!=0 or packet_dim==0)
    assert zero(Bop*Lr)
    assert R.cols-d-eta==2*(ell-m)
    print(f'{tag}: m={m}, ell={ell}, u={u}, d={d}, eta={eta}, R={R.cols}, rank_L={lr}, ker_L={kr}, rank_Bf={rank(Bf*V)}, G_infty={G}, quad_packets={packet_dim}, cap={kr<=eta}, shear={t}')
    return (u,d,eta,R.cols,lr,kr)

if __name__=='__main__':
    h3=decode(HK3,3);h8=decode(HK8,8)
    h88=direct(h8,h8);h88m,ij=mix(h88,len(h8))
    g=(1,2,4);f=(1,3,9)
    for tag,S in [('HK3',h3),('HK8',h8),('HK8+HK8',h88),('HK8+HK8 mixed',h88m)]:
        check_brent(S);print(tag+': full Brent OK')
        analyze(S,g,f,tag)
    print('mixed term indices (1-based):',ij)
    S=direct(h8,naive(1));check_brent(S);print('HK8+naive1: full Brent OK')
    analyze(S,g,f,'HK8+naive1')
    for label,fun in [('B2',mix_B2),('A-mix',mix_A)]:
        for name,S in [('HK3',h3),('HK8',h8)]:
            v,ij2=fun(S)
            if v is None:
                print(f'{name} {label}: no matching pair');continue
            check_brent(v);print(f'{name} {label} {ij2}: full Brent OK')
            analyze(v,g,f,f'{name} {label}')
    G=s.Matrix([[1,1,0],[0,1,1],[1,1,1]])
    hr=[(G*A,B,G.inv().T*C) for A,B,C in h8]
    S=direct(h8,hr);check_brent(S);print('HK8+rotated HK8: full Brent OK')
    for j in [9,11,13,17,19,23,29,31]:
        if analyze(S,g,(1,3,j),f'HK8+rotated HK8 f=(1,3,{j})') is not None: break
    for j in [5,7,11,13,17]: analyze(h8,g,(1,3,j),f'HK8 f=(1,3,{j})')

```

## Anhang B — Unveränderte Rohausgabe des abschließenden Laufs

```text
HK3: full Brent OK
HK3: m=3, ell=3, u=3, d=0, eta=0, R=0, rank_L=0, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8: full Brent OK
HK8: m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8+HK8: full Brent OK
HK8+HK8: m=16, ell=16, u=14, d=2, eta=0, R=2, rank_L=2, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8+HK8 mixed: full Brent OK
HK8+HK8 mixed: m=16, ell=16, u=14, d=2, eta=0, R=2, rank_L=2, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
mixed term indices (1-based): (1, 41)
HK8+naive1: full Brent OK
HK8+naive1: m=9, ell=8, u=7, d=3, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=1, quad_packets=0, cap=True, shear=3
HK3 B2: no matching pair
HK8 B2 (2, 8): full Brent OK
HK8 B2: m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK3 A-mix: no matching pair
HK8 A-mix: no matching pair
HK8+rotated HK8: full Brent OK
HK8+rotated HK8 f=(1,3,9): inadmissible f (zero denominator)
HK8+rotated HK8 f=(1,3,11): m=16, ell=16, u=14, d=2, eta=0, R=2, rank_L=2, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8 f=(1,3,5): m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8 f=(1,3,7): m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8 f=(1,3,11): m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8 f=(1,3,13): m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
HK8 f=(1,3,17): m=8, ell=8, u=7, d=1, eta=0, R=1, rank_L=1, ker_L=0, rank_Bf=0, G_infty=0, quad_packets=0, cap=True, shear=3
```
