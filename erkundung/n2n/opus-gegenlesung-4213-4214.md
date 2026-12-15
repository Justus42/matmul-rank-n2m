Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „⟨4,2,14⟩ bei Länge 86“ und „⟨4,2,13⟩: Ausschluss der vier Restprofile bei Länge 80“

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-4213-4214.md`. Gegenstand:
- `erkundung/n2n/chatgpt-4214-rest.md` (im Folgenden „4214“),
- `erkundung/n2n/chatgpt-4213-rest.md` (im Folgenden „4213“).

## 0. Urteile

**Urteil zu 4214: trägt.** In keinem der Prüfpunkte 1 bis 5 und 7 habe ich eine Lücke gefunden, die einen Schluss kippt. Eine Reparatur ist nicht nötig. Relativ zu den Eingängen in §9 gilt: Keines der beiden Fünftupel $(7,15,19,1,5)$ und $(9,16,22,0,5)$ ist Profil einer Zerlegung von ⟨4,2,14⟩ der Länge 86, über jedem Körper. Mit der übernommenen Restliste und der übernommenen Untergrenze 86 folgt $R_K(\langle4,2,14\rangle)\ge87$.

**Urteil zu 4213: trägt.** In keinem der Prüfpunkte 1 bis 7 habe ich eine Lücke gefunden, die einen Schluss kippt. Eine Reparatur ist nicht nötig. Das gilt auch für das neue Argument in §3.2 (Profil D, Schlupf 1). Relativ zu den Eingängen in §9 gilt: Keines der vier Fünftupel $(7,15,19,1,4)$, $(9,15,21,0,4)$, $(6,12,16,1,5)$ und $(8,14,19,0,5)$ ist Profil einer Zerlegung von ⟨4,2,13⟩ der Länge 80, über jedem Körper. Mit der übernommenen Restliste und der übernommenen Untergrenze 80 folgt $R_K(\langle4,2,13\rangle)\ge81$.

**hergeleitet.** Alle Zahlen der Zustandstabellen, (DM), (PW\*) und der Konduktorketten habe ich in einem Rechenblock nachgerechnet (§8). Sie stimmen in beiden Berichten. Dazu kommen elf Präzisierungen (§10). Keine davon ändert einen Schluss.

**übernommen (Quelle: Git).** Lesestand: `0dc96c8ebe465925ffc2204741147298bdaf885c` (Merge #1305 auf `main`). Das ist der erste Commit auf der Erstelternlinie von `main`, der die Auftragsdatei enthält. Hinzugefügt wurde sie im Commit `965c337a8692139fb48776a52bdddff6d7aeb92f`. An beiden Ständen haben die Gegenstände dieselben Blobs: 4214 `a4fab9a0`, 4213 `afcded22`. Beide Berichte nennen als eigenen Lesestand `fd41949`. Dort liegen `chatgpt-4210-rest6-kopplung.md` (Blob `dbe69dba`) und `chatgpt-familie-4m-einheitlich.md` (Blob `ab33f0b2`) mit denselben Blobs wie an meinem Lesestand. Rest6 hat außerdem denselben Blob wie bei der Gegenlesung `opus-gegenlesung-4210-rest6.md`.

**übernommen (gelesen).**
- `CLAUDE.md`, die Auftragsdatei;
- 4214 und 4213, vollständig;
- `chatgpt-4210-rest6-kopplung.md` §§0–2.9 und `opus-gegenlesung-4210-rest6.md`, vollständig;
- `chatgpt-familie-4m-einheitlich.md` §§2–3.4 (ZB, (N), (SB), (RH), (PZ+-a), BLOCK, RP links, statische Restriktion, Lemma 2, (ENV), (PZ+_m));
- `opus-gegenlesung-familie-4m.md` §0, §4 (Zusätze zu Lemma 2) und §9 (Restlisten m = 11 bis 15);
- `begleitchat-hk-teilraum/ausgabe.txt` und den Kopf von `begleitchat-hk-teilraum/hk_teilraum.py` (Form von (HK)).

Begleitchat-Lesenotizen und Prüfvermerke habe ich nicht gelesen. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

**offen.** Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls und keine Lean-Formalisierung. Sie setzt keinen Status. Die Eingänge in §9 habe ich nicht erneut hergeleitet.

**Notation.** Wie in den Berichten: $X=F^4$, $Y=F^m$, $r=6m+2$, $q_x=a(x)/u$, $A=q_X\ni1$, $B=b(Y)$, $P=AB$, $\mathcal K=\ker\widehat W$ mit $\dim\mathcal K=2m+2$, $\mathcal N=\mathcal K^\perp$ mit $\dim\mathcal N=4m$, $U=Y/D$, $L=P/B$, $V=X/Fx_0$, $k_U=m-s$, $j=k_U-\rho$, $q_0=l-\rho$, $\upsilon=l+6-h$, $\lambda=m+2-l$, $(J:M)=\{t:Mt\subseteq J\}$. Ich schreibe $n=m+2-\rho$ und $\kappa=3\rho-h$. Profile von 4213 heißen wie dort A, B, C, D.

## 1. Prüfpunkt 1: Zustände (4214 §2.1, §3; 4213 §2)

**Erste Lücke: keine.**

**hergeleitet ($t$).** (ZB) liefert $q_0\le2t$ und $h\ge2\rho+\delta+t$. In allen sechs Profilen fallen beide Schranken zusammen: $t=4$ für 4214-$(7,15,19,1,5)$, 4214-$(9,16,22,0,5)$ und A, $t=3$ für B, C und D. Die Werte stimmen mit der Restliste in `opus-gegenlesung-familie-4m.md` §9 überein.

**hergeleitet ($\Delta,\gamma,\epsilon,\eta$ bei Schlupf 2).** (PZ+-a) gilt für jede konstante Zweierscheibe. Mit $q\le\rho$ folgt daraus $l\le5\rho-2m+4\epsilon$ für jede solche Scheibe. Das ergibt:
- 4214-$(7,15,19,1,5)$: $15\le35-28+4\epsilon$, also $\epsilon\ge2$;
- A: $15\le35-26+4\epsilon$, also $\epsilon\ge2$;
- C: $12\le30-26+4\epsilon$, also $\epsilon\ge2$.

Die Scheibe aus Lemma 2 hat $\epsilon\le\Delta-\gamma\le\upsilon=2$. Also gilt $\Delta=2$, $\gamma=0$, $\epsilon=2$, und (SB) erzwingt $\eta_1=\eta_2=0$. Mit $\epsilon=2$ ergibt (PZ+-a) $q=7$ (4214), $q\in\{5,6,7\}$ (A) und $q=6$ (C). Das sind die Tabellenwerte. Der Zustand ist damit nicht nur für die ausgewählte Scheibe festgelegt. $\Delta=2$, $\gamma=0$ und $\eta_1=\eta_2=0$ sind Aussagen über die Zerlegung, und nur diese werden später benutzt (Präzisierung 9).

**hergeleitet (Schlupf 0 und 1).** Bei 4214-$(9,16,22,0,5)$ und B erzwingt $\upsilon=0$ in (SB) $\Delta=\eta_1=\eta_2=0$ und damit $\gamma=0$. (PZ+-a) mit $\epsilon=0$ lässt $q\in\{8,9\}$ bzw. $q\in\{7,8,9\}$ zu. Bei D ist $\upsilon=1$. Bei $\Delta\le1$ liefert Lemma 2 eine Scheibe mit $\epsilon=0$, und (PZ+-a) ergibt $14-q\le32-26$, also $q=8=\rho$. Die Zustände $(0,0,0)$, $(1,0,0)$, $(1,1,0)$ stimmen.

**hergeleitet (Kontrollen).** 4214: $\dim D^\vee=m+l-2=27$, $\dim A\mathcal K=86-27=59$, $\dim AP/P=3l-h=26$, und $29+26+4\lambda=59$ mit $\lambda=1$. A: $\dim D^\vee=26$, $\dim A\mathcal K=54=\dim AP$, $\lambda=0$. C: $\dim D^\vee=23$, $\dim A\mathcal K=45+12=57$, $\lambda=3$. (HK) hat die Form $s-d_0\le3k_U-h$. Die Zahlen $27-19=8$ und $27-22=5$ in 4214 stimmen. (HK) wird in keinem Ausschluss benutzt.

**hergeleitet (D bei $\Delta=0$).** In der Restliste der Familien-Gegenlesung §9 hat D nur den Zustand $\Delta=1$. Der Grund ist die strikte Wurzelschranke aus (RH) mit $n'=4$: Bei $\Delta=0$ verlangt sie $3m-l<3\rho$, also $25<24$. 4213 behandelt $\Delta=0$ trotzdem mit freier Rückkehr. Das ist überflüssig, aber richtig (Präzisierung 6).

## 2. Prüfpunkt 2: KL, H′ und $d_{\rm pair}$ in m-Form (4214 §2.2; 4213 §4.1)

**Erste Lücke: keine.**

**hergeleitet (KL).** Der Beweis benutzt nur $\dim V=3$, $j=2$, $\delta=1$ und die Injektivität von $U\to V^*\otimes L$. Diese folgt aus dem gemeinsamen Kern null. Für generisches $x$ ist $N_x\subseteq x^\perp\otimes C_x$, und beide Räume haben Dimension zwei. Die Schritte $\dim S'=c+2\ge2c$ und der Ausschluss von $c=2$ sind wörtlich die aus Rest6 §2.1. Dort habe ich sie gegengelesen (`opus-gegenlesung-4210-rest6.md` §2). In keinem Schritt kommen $m$, $s$ oder $D_0$ vor. Alle drei Profile mit $\delta=1$ haben $j=2$: $k_U-\rho=9-7$ (4214, A) bzw. $8-6$ (C).

**hergeleitet (H′).** Hier ist $U_C=V^*\otimes C$ dreidimensional. Für jede Basis $x_1,x_2,x_3$ von $V$ ist $f_i|_{U_C}$ die Auswertung an $x_i$ mal einem Erzeuger von $C$. Die drei Auswertungen bilden eine Basis von $U_C^*$. Also erzeugt $\mathcal H(U_C^3)$ ganz $C^3$, und wegen $\mathcal H(U_C^3)\subseteq C^3$ gilt $\operatorname{rk}\mathcal H'=h-3$. $f'_x$ ist für jedes $x$ wohldefiniert und für generisches $x$ injektiv. $\dim U'=k_U-3=\rho-1$ (wegen $j=2$), $\dim L'=l-1$.

**hergeleitet ($d_{\rm pair}$).** Untere Schranke: $\dim L'/I'_1=l-\rho\le r_2+r_3=2d_{\rm pair}$, denn die Bilder der drei Quotientensterne spannen $L'$. Obere Schranke: Ein Kerntupel von $\mathcal H'$ ist durch seine dritte Komponente bestimmt, und diese liegt im Kern der gestapelten Abbildung. Also ist $\operatorname{rk}\mathcal H'\ge2(\rho-1)+\tau$. Mit $h=l+4$ (in allen drei Profilen) gilt:

| Profil | $\lceil(l-\rho)/2\rceil$ | $h-3-2(\rho-1)$ | $d_{\rm pair}$ | $\dim\ker\mathcal H'=3\rho-h$ | $\dim(I_1+I_2)$ |
|---|---:|---:|---:|---:|---:|
| 4214 $(7,15,19,1,5)$ | 4 | 4 | 4 | 2 | 11 |
| A $(7,15,19,1,4)$ | 4 | 4 | 4 | 2 | 11 |
| C $(6,12,16,1,5)$ | 3 | 3 | 3 | 2 | 9 |

Die Formel $d_{\rm pair}=l-2\rho+3$ in 4213 §4.1 stimmt für A und C. $C\subseteq I_1\cap I_2$ gibt $\dim(I_1+I_2)=\rho+d_{\rm pair}$.

## 3. Prüfpunkt 3: (DM) und (PW\*) in m-Form, $c=1$, $E_1=Z_x$, $E_0/E_1\cong U'$ (4214 §§2.3–2.4; 4213 §§4.2–4.3)

**Erste Lücke: keine.**

**hergeleitet ((DM)).** Aus der zweiten Sättigung folgt $M\mathcal K\cap AP=MP$ und $\dim(M\mathcal K+AP)/AP=3\lambda$. Aus der ersten folgt $AP/MP\cong L/(I_1+I_2)$. Beide Schritte sind m-frei. Bei $\lambda=0$ (A) sind die Aussagen zur zweiten Sättigung trivial. Mit $\dim D^\vee=m+l-2$ ergibt sich
$$d_M=(m+l-2)+(m+2-l)+(l-\rho-d_{\rm pair})=2m+l-\rho-d_{\rm pair}=2m+\rho-3.$$
Die letzte Gleichheit benutzt $d_{\rm pair}=l-2\rho+3$. Zahlen: 32 (4214), 30 (A), 29 (C). Gegenprobe über $d_M=r-\dim M\mathcal K$ mit $\dim M\mathcal K=\dim AP-(l-\rho-d_{\rm pair})+3\lambda$: $86-54=32$, $80-50=30$, $80-51=29$. Die Bemerkung in 4214, dass der Rest6-Ausdruck $17+\rho$ hier $24$ statt $32$ gäbe, stimmt.

**hergeleitet ((PW\*)).** $J=\mathcal K/E_0$ und $J^\vee=E_0^\perp/\mathcal N$ sind perfekt gepaart, beide mit Dimension $(2m+2)-(m+c)=m+2-c$. Die Rangsumme der beiden gestapelten Abbildungen ist höchstens $2\dim J$:
$$(m+c-z_M)+(4m-d_M)\le2(m+2-c)\quad\Longleftrightarrow\quad d_M+z_M\ge3m-4+3c.$$
4214 schreibt $3(4m+\dim E_0)-2r$. Das ist dieselbe Zahl, $38+3c$ bei $m=14$. Der Beweis benutzt nur Kommutativität und die Paarung, kein (SN) auf $E_0$, und er gilt auch in Charakteristik zwei.

**hergeleitet ($c=1$).** $Z_x\cap B$ ist das Urbild von $E_0/B$ (Dimension $c$) unter $Y\to L$, $y\mapsto[q_xb(y)]$, mit Rang $\rho$. Also ist $\dim(Z_x\cap B)\le m-\rho+c$ und $z_M\le\dim Z_x\le m-\rho+2c$. Zusammen mit (DM):
$$3m-4+3c\le(2m+\rho-3)+(m-\rho+2c)=3m-3+2c,$$
also $c\le1$ und damit $c=1$. Die Gleichheit $d_M+n=3m-1$ gilt in allen drei Fällen: $32+9=41$, $30+8=38$, $29+9=38$. Hier geht $m$ nur über $\dim\mathcal K$, $\dim\mathcal N$ und $\dim B$ ein, und es kürzt sich heraus.

**hergeleitet ($E_1=Z_x$, $E_0/E_1\cong U'$).** Der Schluss über generische Paare ist derselbe wie in Rest6 §2.4. Für ein Paar $(x,w)$ aus der offenen Menge $\Omega$ (siehe Rest6-Gegenlesung, Präzisierung 5) ist $Z_x=Z_x\cap Z_w=Z_w$. Linearität in $w$ gibt $E_1=(E_0:A)=Z_x$ mit $\dim E_1=n$. Das Urbild von $C$ unter $f_x$ ist $U_C$, weil $N_x\subseteq U_C$ und $f_x(U_C)=C\subseteq I_x$. Also ist $E_1\cap B$ das Urbild von $U_C$ in $B$, mit Dimension $s+3=m-\rho+1=n-1$. Wegen $\dim E_0/B=1$ und $E_1\not\subseteq B$ folgt $E_0=B+E_1$ und $E_0/E_1\cong U/U_C=U'$ mit Dimension $\rho-1$. Die Multiplikationen mit $q_i$ von $E_0/E_1$ nach $P/E_0=L'$ sind die $f'_i$. Werte: $E_0=15,E_1=9$ (4214), $14,8$ (A), $14,9$ (C).

## 4. Prüfpunkt 4: Iteration bis $E_4$ (4214 §2.5; 4213 §4.4)

**Erste Lücke: keine.**

**hergeleitet (gemeinsamer Kern null).** Für $i\ge1$ und $[t]\in V_i=E_{i-1}/E_i$ mit $q_jt\in E_{i-1}$ für alle $j$ gilt $At\subseteq E_{i-1}$, also $t\in(E_{i-1}:A)=E_i$. Die Bildsumme der $g_{j,i}$ ist $AE_{i-1}/E_{i-1}$, denn $1\in A$. Beides gilt in jeder Stufe, ohne weitere Voraussetzung.

**hergeleitet (Schritt 1).** $g_{j,1}=f'_j$, also $\dim\mathcal S_1=\dim\ker\mathcal H'=3(\rho-1)-(h-3)=\kappa=2$ in allen drei Profilen. (KQ) gibt $\dim E_2\ge n-2$. (W2) mit $d=\dim E_2\ge2$ gibt $\dim E_2\le n-2$. Gleichheit in (W2) liefert $\dim(E_2\cap B)=n-3$ und $AE_2=E_1$.

**hergeleitet (Rang-eins-Lemma).** Eine Abbildung vom Rang höchstens eins ist $v\otimes\phi$. Zwei solche Abbildungen, bei denen beide Faktoren unabhängig sind, haben eine Summe vom Rang zwei. Also teilt in einem Raum aus Rang-≤1-Abbildungen jede Abbildung mit einer festen einen Faktor. Gäbe es eine Abbildung, die nur den Bildfaktor teilt, und eine, die nur den Funktionalfaktor teilt, so hätte ihre Summe wieder Rang zwei. Also gibt es eine gemeinsame Bildgerade oder einen gemeinsamen Kern der Kodimension höchstens eins. Auf einem zweidimensionalen Definitionsraum ist das zweite ein gemeinsamer Kernvektor ungleich null. Die Fassungen in 4214 und 4213 sind also gleichwertig. Keine Charakteristikausnahme.

**hergeleitet (Schritt 2).** $\dim V_2=2$. Die Bildsumme $AE_1/E_1$ hat Dimension mindestens $(n-1)+3-n=2$. Dafür wird (W) auf $E_1\cap B$ angewandt, und $AE_1\subseteq E_0$. Gemeinsamer Kern null und Bildsumme der Dimension mindestens zwei schließen beide Fälle des Rang-eins-Lemmas aus. Also gibt es eine Richtung, deren Abbildung Rang zwei hat. Injektivität ist eine offene Bedingung, also ist die Abbildung einer generischen Richtung injektiv. Der Lösungsraum $\mathcal S_i$ hängt nur von $A$ ab: Ein Basiswechsel in $V$ transformiert die Lösungstupel linear. Deshalb darf man diese Richtung als erste Basisrichtung nehmen. Dann gilt $\dim\mathcal S_2\le2$, also $\dim E_3\ge n-4\ge4$. (W2) mit $d\ge2$ erzwingt Gleichheit, $\dim(E_3\cap B)=n-5$ und $AE_3=E_2$.

**hergeleitet (Schritt 3).** $\dim V_3=2$. Die Bildsumme ist $AE_2/E_2=E_1/E_2$ wegen $AE_2=E_1$ aus Schritt 1, mit Dimension zwei. Wie in Schritt 2 gibt es eine injektive Richtung, also $\dim E_4\ge n-6\ge2$. (W2) mit $d\ge2$ erzwingt $\dim E_4=n-6$, $\dim(E_4\cap B)=n-7$ und $AE_4=E_3$.

**hergeleitet (W2 nur auf $B$).** (W) wird nur auf $E_{i+1}\cap B\subseteq B$ angewandt. Dass dieser Schnitt Kodimension höchstens eins in $E_{i+1}$ hat, folgt aus $E_{i+1}\subseteq E_0$ und $\dim E_0/B=1$. (SN) für Elemente von $E_i\setminus B$ wird nirgends benutzt. Die Mindestdimension $d\ge2$ ist bei jedem der drei Einsätze eingehalten. Der kleinste Wert ist $\dim E_4=2$ bei A.

| Profil | $E_0$ | $E_1$ | $E_2$ | $E_3$ | $E_4$ | $E_4\cap B$ |
|---|---:|---:|---:|---:|---:|---:|
| 4214 $(7,15,19,1,5)$ | 15 | 9 | 7 | 5 | 3 | 2 |
| A $(7,15,19,1,4)$ | 14 | 8 | 6 | 4 | 2 | 1 |
| C $(6,12,16,1,5)$ | 14 | 9 | 7 | 5 | 3 | 2 |

Die Tabellen in 4214 §2.5 und 4213 §4.4 stimmen.

## 5. Prüfpunkt 5: K7 und Endwiderspruch (4214 §2.6; 4213 §4.5)

**Erste Lücke: keine.**

**hergeleitet (K7 ist m-frei).** Die Voraussetzungen sind $\dim A=4$, $1\in A$, (SN) auf $A\times B$, $B\subseteq E_0$ mit $\dim E_0/B=1$ und $A^2b\subseteq E_0$. In keiner davon kommt $m$ vor. Der Beweis in 4214 §2.6 und 4213 §4.5 ist der aus Rest6 §2.8, den ich dort gegengelesen habe (`opus-gegenlesung-4210-rest6.md` §6). Kneser wird nur in $F^S$ und $F^I$ angewandt, also in endlichen Produkten des Körpers. Die beiden Schnitte mit $B$ brauchen nur die Kodimension eins.

**hergeleitet (Inklusion).** Für $b\in E_4\cap B$ gilt $Ab\subseteq AE_4\subseteq E_3$, also $A^2b\subseteq AE_3\subseteq E_2\subseteq E_0$. Damit ist K7 anwendbar.

**hergeleitet (Koordinatenschluss bei $\dim E_2=7$: 4214 und C).** K7 gibt $\dim A^2b\ge7=\dim E_2$, also $A^2b=E_2$ für jedes $b\ne0$ in $E_4\cap B$. Wähle eine Koordinate $e$, an der $E_2$ nicht verschwindet. Die Auswertung an $e$ ist auf dem zweidimensionalen Raum $E_4\cap B$ ein lineares Funktional. Sein Kern enthält ein $b\ne0$. Für dieses $b$ verschwindet jedes Element von $A^2b$ an $e$, denn $(ab)_e=a_eb_e$. Das widerspricht $A^2b=E_2$.

**hergeleitet (direkter Schluss bei $\dim E_2=6$: A).** $E_4\cap B$ ist eindimensional. Für $b\ne0$ darin ist $A^2b\subseteq E_2$ mit $\dim E_2=6<7$. Das widerspricht K7.

**hergeleitet.** Der Vergleich mit Rest6 §2.9 in 4213 §4.5 stimmt: Dort gab es den Koordinatenschluss bei $n=7$ mit Ziel $E_1$ und Eingaberaum $E_3\cap B$. Hier liegt er eine Stufe tiefer, bei $n=9$ mit Ziel $E_2$ und Eingaberaum $E_4\cap B$. In 4214 §2.6 steht „zwei Konduktorstufen tiefer“. Gemeint ist dasselbe (Präzisierung 1).

## 6. Prüfpunkt 6: 4213 §3.2, Profil D mit Schlupf 1

**Erste Lücke: keine.**

**hergeleitet (Ausgangslage).** D $=(8,14,19,0,5)$, $m=13$, $k_U=8$, $j=0$, $\upsilon=1$. Bei $\Delta=0$ ist $R_z$ konstant, und die freie Rückkehr gibt $20\le13$ (vgl. §7). Bei $\Delta=1$ ist $\eta_1=\eta_2=0$ und $\gamma\in\{0,1\}$, $d=\Delta-\gamma$. Unter der Identifikation $R_z\cong H^\vee$ entspricht $T=AD^\vee=\bigoplus_IT_I$ einem Teilraum $R_T$ der Kodimension $d$.

**hergeleitet ((CS-Z) bei $\gamma=0$).** Nach (BLOCK) ist $\dim A_I=1$ für jeden Block. Nach RP links und $T_I\ne0$ ist $S_I\ne0$, also $V_{I,z}=F\ell$ mit konstantem $\ell$. Jede linke Zeile des Blocks ist statisch. Die statische Restriktion mit $Z=X$ legt die Funktionale von $T_I$ in den konstanten Anteil $R^c$. Der Schluss läuft blockweise: Für $\zeta\in\ker M_z$ verschwindet $(\dot ab)(\zeta)$ auf dem statischen Block $I$, und $\phi_wW$ hat Träger in $I$, also $\phi_w(\zeta)=\langle\phi_wW,(\dot ab)(\zeta)\rangle=0$. Das ist die Rechnung aus Familien-Gegenlesung §4, Zusatz 2, Schritte 3–4, dort für alle Blöcke zugleich. $R_z$ wird von den originalen Produktzeilen aufgespannt. Also gibt es eine Zeile $a_t(z)\otimes b_t(z)$ außerhalb von $R_T$, und sie ergänzt $R_T$ zu $R_z$. Ihr linker Koeffizientenraum $\langle A_t,C_t\rangle$ hat Dimension höchstens zwei. Für $Z$ in seinem Annulator verschwindet die Zeile auf $Z\otimes Y$. Also ist $R_Z=R_T|_{Z\otimes Y}\subseteq F\cdot R^c|_{Z\otimes Y}\subseteq R_Z$. Das ist (CS-Z). Die Konstruktion ist dieselbe wie im Zusatz zu Lemma 2 (Familie §3.4). 4213 zeigt dazu nur ausdrücklich, dass die Restriktion aus dem *globalen* konstanten Anteil kommt.

**hergeleitet ((CS-Z) bei $\gamma=1$).** Hier ist $d=0$, also $T=H^\vee$ und $R_z=\bigoplus_IR_{T_I}$. Nach (BLOCK) hat höchstens ein Block $\dim A_I=2$. Alle übrigen sind wie oben statisch und liegen in $R^c$. Für den Zweierblock ist $S_I\ne0$ (Familien-Gegenlesung, Präzisierung 3), also $\dim S_I\in\{1,2\}$ und $\dim S_I^\perp\ge2$. Für $Z\subseteq S_I^\perp$ liegen die Funktionale des Blocks nach RP links in $S_I\otimes Y^*$ und verschwinden auf $Z\otimes Y$. Bei $\dim S_I=2$ ist $Z=S_I^\perp$ erzwungen. Damit gilt (CS-Z). Ohne Zweierblock ist jede konstante Scheibe zulässig.

**hergeleitet ($q=8$, $N_v$ konstant).** (PZ+-a) gilt für jede konstante Zweierscheibe. Bei $\epsilon=0$ ergibt sie $q=8$. Für $v\in Z\setminus0$ und $w\in Z$ unabhängig ist $N_v$ der Kern von $Y\to M_z(Z\otimes Y)/M_z(v,Y)$, $y\mapsto[M_z(w,y)]$. Nach (SN) ist $\dim M_z(v,Y)=m$. Die Abbildung hat Rang $q$, also ist $\dim N_v=m-q=5$. Für konstantes $v$ ist $N_v$ die Projektion des konstanten Raums $\ker M_z\cap(Z\otimes Y)$ (konstant nach (CS-Z)) auf den $w$-Faktor. Also ist $N_v$ konstant.

**hergeleitet ($D(v)=N_v$).** $D(v)\subseteq N_v$ ist klar. Für die Gegenrichtung betrachte
$$\Phi_v:Y\oplus Y^4\to(F^r)^4,\quad(y,y'_1,\dots,y'_4)\mapsto\bigl(M_z(x_k,y)-M_z(v,y'_k)\bigr)_k$$
mit einer Basis $x_1,\dots,x_4$ von $X$. Nach (SN) ist $M_z(v,-)$ injektiv. Also ist die Projektion von $\ker\Phi_v$ auf $y$ injektiv, und ihr Bild ist $D(v)$. Die Einträge von $\Phi_v$ sind linear in $v$, und $\dim\ker\Phi_v$ ist oberhalbstetig. Beim generischen Anker ist $\dim D(x_0)=s$. Also gilt $\dim D(v)\ge s=5$ für jedes $v\in F^4\setminus0$, auch für $v$, an denen $a(v)$ Nullkoordinaten hat. Mit $\dim N_v=5$ folgt $D(v)=N_v$. Das ist die Begründung „Rangminoren“ in 4213, ausgeschrieben (Präzisierung 3). An dieser Stelle gehen die Profilzahlen von D ein: $\dim N_v=m-q=m-\rho=s+j=s$ braucht $q=\rho$ und $j=0$ (Präzisierung 5).

**hergeleitet (Konstanz der vollen Rückkehr).** Für $y\in N_v$ und $x\in X$ gilt $x\otimes y-v\otimes E^v_yx\in\ker M_z$, also $r(x,y)=r(v,E^v_yx)$ für jedes $r\in R_z$. Nach (SN) ist $\ker M_z\cap(v\otimes Y)=0$, also ist die Restriktion $R_z\to(v\otimes Y)^*$ surjektiv. Nach (CS-Z) hat $R^c$ dieselbe Restriktion auf $Z\otimes Y\supseteq v\otimes Y$. Die konstanten Formen $r(v,-)$, $r\in R^c$, spannen also $Y^*$ auf. Für konstante $x,y$ ist das System $r(v,E)=r(x,y)$, $r\in R^c$, ein System über $k$ mit vollem Spaltenrang und einer Lösung über $F$. Die Lösung ist eindeutig und durch eine Linksinverse über $k$ gegeben, also konstant. Eine Division durch $a_t(v)$ kommt nicht vor.

**hergeleitet (Injektivität von $T_v$, einschließlich $u_t=0$).** $T_v:X\otimes N_v\to Y$ ist über $k$ definiert. Also ist $\ker T_v$ der $F$-Spann seiner konstanten Elemente, und es genügt, konstante $\zeta=\sum_ix_i\otimes y_i$ zu betrachten. Aus $T_v\zeta=0$ folgt $M_z\zeta=M_z(v,T_v\zeta)=0$. Zu zeigen ist $(\dot ab)(\zeta)_t=0$ an jeder Koordinate $t$. Mit $W(\dot ab)=I$ folgt dann $\zeta=0$. Die Fälle sind vollständig, denn $a_t\not\equiv0$ (keine Nullterme):
1. $u_t=a_t(v)\equiv0$: Aus $a_t(x)b_t(y)=u_tb_t(E^v_yx)=0$ und $a_t(x)\ne0$ für ein $x$ folgt $b_t|_{N_v}=0$. Die gemischte Auswertung verschwindet.
2. Die linke Zeile ist statisch: $\dot a_t=\mu_ta_t$ mit $\mu_t\in F$. Dann ist $(\dot ab)(\zeta)_t=\mu_t(M_z\zeta)_t=0$.
3. $A_t,C_t$ sind unabhängig und $u_t\not\equiv0$: Für konstantes $y\in N_v$ ist $\theta_t(y)a_t(x)=b_t(E^v_yx)$ für jedes konstante $x$ ein Polynom vom Grad höchstens eins. Mit $a_t(x)=1$ bzw. $a_t(x)=z$ folgt, dass $\theta_t(y)$ und $z\theta_t(y)$ solche Polynome sind, also $\theta_t(y)\in k$. Setze $x^*=\sum_i\theta_t(y_i)x_i\in k^4$. Dann ist $0=(M_z\zeta)_t=u_ta_t(x^*)$, also $A_t(x^*)=C_t(x^*)=0$, und $(\dot ab)(\zeta)_t=u_tC_t(x^*)=0$.

Also ist $T_v$ injektiv, und $4\cdot5\le13$ ist falsch. Profil D fällt. Der Schritt „aus $T_v\zeta=0$ folgt $a_t(z)(\sum\theta_t(y_i)x_i)=0$“ in 4213 läuft über $M_z\zeta=0$ und $u_t\ne0$ (Präzisierung 4).

## 7. Prüfpunkt 7: freie Rückkehr bei Schlupf 0 (4214 §3; 4213 §3.1)

**Erste Lücke: keine.**

**übernommen (Familie Lemma 2 und (RH); Familien-Gegenlesung §4, Zusatz 2).** Bei $\Delta=0$ ist $R_z$ konstant. Für $V=X$, $n'=4$ ist dann $R_X^+=R_z$. Die Hüllenrückkehr ist die volle Rückkehr, und (RH) gibt $4\dim D(v)\le m$ für generisches konstantes $v$.

**hergeleitet (Nachvollzug in 4214 §3).** Ich habe den Nachvollzug in 4214 nachgerechnet:
- $R_z+\operatorname{span}\{C_i\otimes B_i\}=(X\otimes Y)^*$, denn $\sum_iW_iC_i\otimes B_i=I$ ist der Koeffizient von $z^0$ in $W(\dot ab)=I$.
- Ist $a_i$ oder $b_i$ statisch, so liegt $C_i\otimes B_i$ bereits in $R_z$. Das folgt aus der Konstanz von $R_z$ durch Koeffizientenvergleich in $a_i(z)\otimes b_i(z)\in R_z$.
- An aktiven Indizes ist $z_i=-A_i(x_0)/C_i(x_0)\in k$, $p_i=a_i(z_i)\ne0$, $d_i=b_i(z_i)\ne0$, $p_i\otimes d_i\in R_z$ und $C_i\otimes B_i\equiv C_i\otimes d_i$ modulo $R_z$.
- $d_i\perp D(x_0)$ folgt aus $p_i(x_0)=0$.
- Damit ist $R_z\to(X\otimes D(x_0))^*$ surjektiv, und $\mu_D$ ist injektiv.

Dafür muss $x_0$ konstant sein. $\dim D(x_0)=s$ gilt dann für generisches konstantes $x_0$, weil $k^4$ in $F^4$ Zariski-dicht ist und $\dim D(v)$ nach §6 durch $\dim\ker\Phi_v$ gegeben ist (Präzisierung 2).

**hergeleitet (Ausschluss).** 4214-$(9,16,22,0,5)$: $4\cdot5=20>14$. B: $4\cdot4=16>13$. D bei $\Delta=0$: $20>13$. Weder $m=10$ noch $D_0=0$ gehen ein.

## 8. Nachrechnung

**hergeleitet.** Ein Rechenblock, Python 3, nur Ganzzahlarithmetik, Laufzeit unter einer Sekunde. Das Skript steht im Anhang. Es rechnet für jedes der sechs Profile:
- $k_U$, $j$, $q_0$, $\upsilon$, $\lambda$, die zulässigen $t$ aus (ZB) und die rechte Seite von (HK);
- die Zustände $(\Delta,\gamma,\epsilon)$ mit den zulässigen $q$ nach (PZ+_m) und Lemma 2;
- bei Schlupf 0 und bei D den Test $4s\le m$;
- bei den drei Profilen mit $\delta=1$: $\dim D^\vee$, $d_{\rm pair}$ (beide Grenzen), $d_M$ auf drei Wegen, die zulässigen $c$ in (PW\*), die Gleichheit in (PW\*), $\kappa$ und die erzwungene Kette.

```text
m=14 (7, 15, 19, 1, 5)  kU=9 j=2 q0=8 ups=2 lam=1 t=[4]  HK: 5-d0 <= 8
   states (Delta,gamma,eps) -> q: [((2, 0, 2), [7])]
    {'kU': 9, 'j': 2, 'lam': 1, 'dimDv': 27, 'dimAP_P': 26, 'dimAK': 59, 'dpair': 4, 'dM': 32, 'c': 1, 'n': 9, 'kappa': 2, 'chain': [15, 9, 7, 5, 3], 'E4capB': 2, 'verdict': 'K7 forces A^2b=E2 on dim-2 space E4^B; coordinate argument'}
m=14 (9, 16, 22, 0, 5)  kU=9 j=0 q0=7 ups=0 lam=0 t=[4]  HK: 5-d0 <= 5
   states (Delta,gamma,eps) -> q: [((0, 0, 0), [8, 9])]
   free return: 4s=20 <= m=14 ? False
m=13 (7, 15, 19, 1, 4)  kU=9 j=2 q0=8 ups=2 lam=0 t=[4]  HK: 4-d0 <= 8
   states (Delta,gamma,eps) -> q: [((2, 0, 2), [5, 6, 7])]
    {'kU': 9, 'j': 2, 'lam': 0, 'dimDv': 26, 'dimAP_P': 26, 'dimAK': 54, 'dpair': 4, 'dM': 30, 'c': 1, 'n': 8, 'kappa': 2, 'chain': [14, 8, 6, 4, 2], 'E4capB': 1, 'verdict': 'K7 vs dim E2=6'}
m=13 (9, 15, 21, 0, 4)  kU=9 j=0 q0=6 ups=0 lam=0 t=[3]  HK: 4-d0 <= 6
   states (Delta,gamma,eps) -> q: [((0, 0, 0), [7, 8, 9])]
   free return: 4s=16 <= m=13 ? False
m=13 (6, 12, 16, 1, 5)  kU=8 j=2 q0=6 ups=2 lam=3 t=[3]  HK: 5-d0 <= 8
   states (Delta,gamma,eps) -> q: [((2, 0, 2), [6])]
    {'kU': 8, 'j': 2, 'lam': 3, 'dimDv': 23, 'dimAP_P': 20, 'dimAK': 57, 'dpair': 3, 'dM': 29, 'c': 1, 'n': 9, 'kappa': 2, 'chain': [14, 9, 7, 5, 3], 'E4capB': 2, 'verdict': 'K7 forces A^2b=E2 on dim-2 space E4^B; coordinate argument'}
m=13 (8, 14, 19, 0, 5)  kU=8 j=0 q0=6 ups=1 lam=1 t=[3]  HK: 5-d0 <= 5
   states (Delta,gamma,eps) -> q: [((0, 0, 0), [8]), ((1, 0, 0), [8]), ((1, 1, 0), [8])]
   free return: 4s=20 <= m=13 ? False
```

**hergeleitet.** Alle Werte stimmen mit 4214 §§2.1–2.5, §3 und 4213 §§2, 4.1–4.4 überein. Das Skript prüft nicht die strikte Wurzelschranke. Deshalb steht bei D der Zustand $(0,0,0)$ mit in der Liste (vgl. §1).

## 9. Übernommene Eingänge, nicht erneut hergeleitet

**übernommen (Quellen wie angegeben).**
- Normalform, (B4), (SN) auf $A\times B$ über $F=k(z)$, $W(\dot ab)=I$, keine Nullterme bei minimaler Länge (Familie §1 und die dort genannten Vorarbeiten).
- Die Untergrenze $6m+2$ für $m\ge10$ über jedem Körper (Familie §1, G1).
- (ZB), (SB), (RH), (PZ+-a), (BLOCK), RP links, die statische Restriktion, Lemma 2 und (ENV) in m-Form (Familie §§2–3.4; Familien-Gegenlesung §§1–4).
- Die Restlisten: Familien-Gegenlesung §9 für $m=13$ (8 Fünftupel) und $m=14$ (4 Fünftupel), dazu der HK-Teilraumfilter (`begleitchat-hk-teilraum/ausgabe.txt`: 8 → 4 bzw. 4 → 2). Die vier bzw. zwei verbleibenden Fünftupel sind genau die Gegenstände der beiden Berichte. Die Vollständigkeit dieser Listen und den HK-Filter habe ich nicht erneut hergeleitet.
- Der lineare Kneser-Satz, Mirandola–Zémor Theorem 3.3 (wie in Rest6 und der Rest6-Gegenlesung §6).
- Die Teile von Rest6, die ich in `opus-gegenlesung-4210-rest6.md` gegengelesen habe: KL, (R3), (KR)/(KQ), (W), K7, die Wahl der offenen Menge $\Omega$.

**offen.** Eine unbedingte Aussage über $R_K(\langle4,2,13\rangle)$ oder $R_K(\langle4,2,14\rangle)$ folgt aus dieser Lesung nicht. Sie hängt an den Eingängen oben, besonders an der Vollständigkeit der Restlisten.

## 10. Präzisierungen (keine Reparatur nötig)

**hergeleitet.**
1. **4214 §2.6, letzter Absatz.** „zwei Konduktorstufen tiefer als der Startwert 9“ ist missverständlich. Gegenüber dem $n=7$-Fall von Rest6 §2.9 liegt der Schluss eine Stufe tiefer: Ziel $E_2$ statt $E_1$, Eingaberaum $E_4\cap B$ statt $E_3\cap B$. 4213 §4.5 sagt das richtig („um eine Schicht verschoben“).
2. **4214 §3 und §1, Anker.** Im Wurzelargument muss $x_0$ ein generischer *konstanter* Vektor sein, sonst liegt $z_i$ nicht in $k$. Dazuschreiben: $D$ ist dort $D(x_0)$ für konstantes $x_0$, und $\dim D(x_0)=s$ gilt, weil $k^4$ in $F^4$ Zariski-dicht ist und $\dim D(v)=\dim\ker\Phi_v$ (§6). Dasselbe gilt für 4213 §3.1 über (RH).
3. **4213 §3.2, $\dim D(v)\ge s$.** Die Begründung über „Rangminoren“ mit der Hilfsabbildung $\Phi_v$ aus §6 ausschreiben. Dann ist sofort klar, dass die Schranke für jedes $v\ne0$ gilt, auch bei Nullkoordinaten von $a(v)$.
4. **4213 §3.2, Fall 3.** „Aus $T_v\zeta=0$ folgt $a_t(z)(\sum_i\theta_t(y_i)x_i)=0$“: Der Weg ist $M_z\zeta=M_z(v,T_v\zeta)=0$, an der Koordinate $t$ also $u_ta_t(x^*)=0$, und $u_t\not\equiv0$. Dazuschreiben, dass die drei Fälle vollständig sind, weil $a_t\not\equiv0$.
5. **4213 §3.2, wo D eingeht.** $D(v)=N_v$ braucht $\dim N_v=m-q=s$, also $q=\rho$ und $j=0$. Das ist der Nullverlust, von dem der Bericht am Ende spricht. Man sollte es an der Stelle sagen, an der es benutzt wird.
6. **4213 §2 und §3.2, $\Delta=0$ bei D.** Die strikte Wurzelschranke $3m-l<3\rho$ schließt $\Delta=0$ bei D schon aus ($25<24$ ist falsch). Die Familien-Gegenlesung §9 führt D deshalb nur mit $\Delta=1$. Die Behandlung mit $20\le13$ ist richtig, aber entbehrlich.
7. **4213 §4.4, Schritt 2.** „$\dim E_3\ge\dim E_2-1\ge5$“ und „$\dim E_3\ge n-4\ge4$“ sind die Minima über A und C. Je Profil: A $5$ bzw. $4$, C $6$ bzw. $5$. Die Feststellung $\dim AE_1/E_1=2$ wird später nicht gebraucht (wie Rest6-Gegenlesung, Präzisierung 7).
8. **4214 §2.2 und 4213 §4.1, H′.** Bei $j=2$ ist $U_C=V^*\otimes C$ ganz. Die drei Auswertungen bilden für *jede* Basis von $V$ eine Basis von $U_C^*$. Die Sonderwahl von $x_3$ aus Rest6 §2.2 (Rest6-Gegenlesung, Präzisierung 4) ist hier unnötig.
9. **4214 §2.1 und 4213 §2, Reichweite der Zustände.** „Einziger Zustand für eine nach Lemma 2 ausgewählte Scheibe“ ist vorsichtiger als nötig. Weil (PZ+-a) für jede Scheibe gilt, hat jede konstante Zweierscheibe $\epsilon\ge2$. Lemma 2 liefert dann $\Delta-\gamma\ge2$. $\Delta=2$, $\gamma=0$ und $\eta_1=\eta_2=0$ sind also Aussagen über die Zerlegung selbst, und nur sie gehen in §§2.2–2.6 bzw. §4 ein.
10. **4214 §2.4 und 4213 §4.3, generische Paare.** Die offene Menge $\Omega$ ausdrücklich nennen: $\operatorname{rk}f_x=\operatorname{rk}f_w=\rho$ und $\dim(I_x+I_w)=\rho+d_{\rm pair}$, wie in der Rest6-Gegenlesung, Präzisierung 5. Sowohl (DM) für $M=\langle1,q_x,q_w\rangle$ als auch die Gleichheit $Z_x=Z_w$ brauchen ein Paar aus $\Omega$.
11. **4213 §3.2, (CS-Z) bei $\gamma=1$.** Die Familien-Gegenlesung (Präzisierung 3) gibt $S_I\ne0$ auch für den Zweierblock. Bei $\dim S_I=2$ ist $Z=S_I^\perp$ erzwungen. Das schadet nicht, denn alle späteren Schritte gelten für jede konstante Scheibe mit (CS-Z).

## Anhang: Skript

Aufruf: `python3 -I n2m_4213_4214.py`.

```python
# Integer bookkeeping for chatgpt-4214-rest.md and chatgpt-4213-rest.md.
# Only the inequalities stated (and re-derived) in the review are used.
from math import ceil

def zb_t(rho, l, h, dl):
    # (ZB): q0 <= 2t, h >= 2 rho + delta + t, 0 <= t <= rho
    q0 = l - rho
    return [t for t in range(0, rho + 1) if q0 <= 2 * t and h >= 2 * rho + dl + t]

def states(m, rho, l, h):
    # (PZ+_m): q+eps >= ceil(m/2), 0 <= l-q <= 4rho-2m+4eps, q <= rho, 0 <= eps <= Delta-gamma <= ups
    # Lemma 2: Delta <= 1 -> some slice with eps = 0; Delta - gamma = d.
    ups = l + 6 - h
    out = []
    for Delta in range(0, ups + 1):
        for gamma in range(0, Delta + 1):
            d = Delta - gamma
            epss = [0] if Delta <= 1 else range(0, d + 1)
            for eps in epss:
                qs = [q for q in range(0, rho + 1)
                      if q + eps >= ceil(m / 2) and 0 <= l - q <= 4 * rho - 2 * m + 4 * eps]
                if qs:
                    out.append(((Delta, gamma, eps), qs))
    return out

def chain(m, rho, l, h, dl, s):
    r = 6 * m + 2
    kU = m - s; j = kU - rho; lam = m + 2 - l
    assert dl == 1 and j == 2 and h == l + 4
    dimDv = m + l - 2                       # Delta = 2
    dimAP = m + l + (3 * l - h)             # eta1 = 0
    dimAK = dimAP + 4 * lam                 # eta2 = 0
    assert r - dimAK == dimDv
    p = rho - 1                             # dim U'
    lo = ceil((l - rho) / 2); up = (h - 3) - 2 * p
    assert lo == up; dpair = lo
    dimMK = (dimAP - (l - rho - dpair)) + 3 * lam
    dM = r - dimMK
    assert dM == dimDv + lam + (l - rho - dpair) == 2 * m + l - rho - dpair == 2 * m + rho - 3
    # (PW*): dM + zM >= 3m-4+3c ; zM <= m - rho + 2c
    cs = [c for c in range(1, 20) if dM + (m - rho + 2 * c) >= 3 * m - 4 + 3 * c]
    assert cs == [1]
    E0 = m + 1; n = m + 2 - rho
    assert dM + n == 3 * E0 - 4             # equality in (PW*)
    kappa = 3 * rho - h                     # dim S_1 = dim ker H'
    assert kappa == 3 * p - (h - 3) == 2
    E = [E0, n]
    # i=1: E2 >= n - kappa (KQ), E2 <= n - 2 (W2, needs E2 >= 2)
    E2 = n - kappa; assert E2 >= 2 and E2 == n - 2; E.append(E2)
    # i=2: images span AE1/E1, dim >= (n-1)+3-n = 2 ; dim S_2 <= 2 ; W2
    assert (n - 1) + 3 - n >= 2
    E3 = E2 - 2; assert E3 >= 2; E.append(E3)
    # i=3: images span AE2/E2 = E1/E2, dim 2 ; dim S_3 <= 2 ; W2
    assert E[1] - E[2] == 2
    E4 = E3 - 2; assert E4 >= 2; E.append(E4)
    B4 = E4 - 1
    if E2 < 7:
        verdict = "K7 vs dim E2=%d" % E2
    else:
        assert E2 == 7 and B4 >= 2
        verdict = "K7 forces A^2b=E2 on dim-%d space E4^B; coordinate argument" % B4
    return dict(kU=kU, j=j, lam=lam, dimDv=dimDv, dimAP_P=3*l-h, dimAK=dimAK, dpair=dpair,
                dM=dM, c=cs[0], n=n, kappa=kappa, chain=E, E4capB=B4, verdict=verdict)

PROFILES = [(14, (7, 15, 19, 1, 5)), (14, (9, 16, 22, 0, 5)),
            (13, (7, 15, 19, 1, 4)), (13, (9, 15, 21, 0, 4)),
            (13, (6, 12, 16, 1, 5)), (13, (8, 14, 19, 0, 5))]
for m, (rho, l, h, dl, s) in PROFILES:
    kU = m - s; j = kU - rho; ups = l + 6 - h; lam = m + 2 - l
    print("m=%d %s  kU=%d j=%d q0=%d ups=%d lam=%d t=%s  HK: %d-d0 <= %d"
          % (m, (rho, l, h, dl, s), kU, j, l - rho, ups, lam, zb_t(rho, l, h, dl), s, 3 * kU - h))
    print("   states (Delta,gamma,eps) -> q:", states(m, rho, l, h))
    if ups == 0 or (dl == 0 and ups == 1):
        print("   free return: 4s=%d <= m=%d ? %s" % (4 * s, m, 4 * s <= m))
    if dl == 1 and j == 2:
        print("   ", chain(m, rho, l, h, dl, s))
```

## Verbrauch

Ein Rechenblock unter einer Minute. Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean.
