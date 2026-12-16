Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Drei Brent-Projektionen“ (Kandidat 3874r ≥ 18807m für ⟨3,2,m⟩ bei 2 ≠ 0)

Claude Code (Opus 5.5), 16.12.2026, Auftrag `auftrag-opus-gegenlesung-codex-brent-drei-projektionen.md`.

## Lesestand

- Erster Commit auf `main` mit der Auftragsdatei: `bee44ff2e9c54373a24c9375abec502fe1fd4bdd` (Merge #1354). Der Gegenstand `codex-brent-drei-projektionen.md` ist dort unverändert gegenüber `8e44c316f54962a7e7f3b4182f312e1075a1699b` (Merge #1353).
- Gelesen: der Gegenstand vollständig. Dazu `chatgpt-39-8-gerichteter-fehler.md` §§1–2, `../astra-steigung-558-115.md` vollständig, `chatgpt-2-606-125.md` Q17–Q21, `../../steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md` vollständig, `../../steigung-fuenf/antigravity-gegenlesung-moonshot-v-rahmen.md` und `antigravity-rangschranke.md` (§3, Kopf von §6.2). Aus Lean auf `main` habe ich die Satzköpfe in `lean/YangBounds/SlopeFrame.lean` (`Moves`, `exists_moving_frame`), `SlopeQuadraticBound.lean`, `SlopeQuadratic.lean` (`quadratic_target_bound`), `SlopeBrentImage.lean` (`first_budget`), `SlopeHasse.lean` (`moving_second_brent_range'`) und `Slope558.lean` gelesen. Ich habe kein Lean gebaut.
- `STATUS.md`, `LOG.md` und `pruefvermerke/` habe ich nicht gelesen. Ausnahme ist die Zeile B-043 in `pruefvermerke/README.md`, die ich für die Einordnung des Vergleichswerts 1626/335 gelesen habe.

## Gesamturteil

**Ich finde keine Lücke, an der die Schranke $3874r\ge18807m$ bei $2\ne0$ scheitert.** Jeden Schritt von Lemma (1) habe ich unten einzeln ausgeschrieben und nachvollzogen. Die Schlussrechnung habe ich symbolisch neu gerechnet. Die beiden Zertifikatsidentitäten stimmen exakt. Das LP aus den drei Zeilen $L,N,Q_*\ge0$, den Dimensionsidentitäten und den Nichtnegativitäten hat genau den Optimalwert $18807/3874$. Damit ist das Zertifikat für diese Zeilen optimal.

Gefunden habe ich nur Präzisierungsbedarf: P1 bis P5 unten. Keine dieser Stellen verlangt eine neue Idee. Die Verbesserung kommt aus zwei Quellen:

1. Die ungerade Quadratik wird in der Form ohne den Summanden $6v$ benutzt. Das ist korrekt. Die Lean-Kette von B-043 verschenkt diese $6v$ in `slope_1626_moving` durch `omega` mit $v\ge0$. Allein bringt das keine bessere Steigung, denn am Rand $1626/335$ ist $v=0$.
2. Die neue Zeile (2). Sie schließt den alten Rand aus, und zwar über (8).

**Charakteristik 2 muss genau an einer Stelle ausgeschlossen werden: in $Q_*\ge0$.** Dort steckt `quadratic_dimension_budget` mit `hTwo`. In Q17 gilt $u(j)=-2\Theta(j)$, und aus $\Theta(j)=0$ folgt $j=0$. Lemma (1), (2), Astra (3), (5), (11), (12) und die Rahmenwahl sind charakteristikfrei.

Einschränkungen: Das ist eine einzelne Gegenlesung. Es gibt keine Lean-Fassung von Lemma (1). Ich habe Lemma (1) auch nicht numerisch an einem echten Verfahren mit $\Omega\ne\emptyset$ im generischen Rahmen getestet (siehe Prüfpunkt 5).

## Prüfpunkt 1: §1, Notation und Eingänge

**Urteil: trägt.** Die Notation passt zu den Eingängen. Tragend sind nur Astra (3), (5), (11), (12) und die Quadratik. Diese sind auf `main` in Lean vorhanden.

Abgleich:

- $J,\pi,S,K',K'',H,W,n,s,v,U,U_S,b,\Omega,Y$, $g,d,e,h_*$ stimmen mit gerichteter Fehler §1.1 und Astra §2 überein. $h_*=\rho-2n-v$ ist dasselbe wie $\dim\mathcal J-3n+s$. $F_1=u_B$ und $F_2=w_B$ stimmen mit Astra (2) überein, Vorzeichen eingeschlossen. $f$ ist `firstRank`, $q_Y$ ist `qY`.
- Die Eingänge als Lean-Sätze auf `main`:
  - Astra (3): `moving_brent_range`, `brent_pair_facts`, `moving_second_brent_range'`.
  - Astra (5): `first_budget`.
  - Astra (11): `brent_row_eleven` bzw. `brent_rows`.
  - Astra (12): `slope_dimension_identities`.
  - Quadratik: `quadratic_dimension_budget`, `quadratic_target_bound`.

  Alle setzen nur `Moves alg M` und `Scaled M` voraus, die Quadratik zusätzlich $2\ne0$. Sie gehören zur Beweiskette von `lower_bound_slope_1626_335`. Diese Kette verwendet `lean/MatMulRank/SolutionPappus.lean` für B-043.
- **Lesungen.** Die Prosa von Astra 558/115 ist selbst ungeprüft. Gebraucht werden aber nur die Zeilen, die in Lean vorliegen. Von `chatgpt-39-8-gerichteter-fehler.md` §§1.1–1.4 wird nur Notation übernommen. Die Gleichungen $p_\lambda=\varepsilon_\lambda+\omega$ und $\varepsilon_\lambda=t_\lambda+\dim(E_\lambda\cap L_0)$ sind Rang-Nullität für jede Richtung. Im Beweis werden sie nicht gebraucht. Moonshot V ist ungeprüfte Prosa mit einem Rahmeneinwand von Neon. Codex übernimmt von dort nur Ideen: das Sekanten-Lemma, $2h_\Omega\le u$ und den $\tau$-Wechsel. Diese Ideen beweist Codex im eigenen Text neu, und ich habe sie dort geprüft (Prüfpunkt 2).
- $B\le p_\lambda$: Auf $(-a_1h,h,0)$ ist das Paar $-(u_1,w_1)$, und $b_0u_1-w_1=c_1\psi$. Weil $c_1$ auf $\Omega$ invertierbar ist (siehe P2), gilt $\operatorname{rk}(F_1,F_2)\ge\operatorname{rk}(b_0F_1-F_2)\ge B$. ✓
- (3): $p_{\rm all}=\operatorname{rk}F_1+\dim F_2(\ker F_1)\le f+b$ wegen $w_B(\ker u_B)\subseteq U_S$. Weiter gilt $\operatorname{rk}F_2\le\operatorname{rk}(F_2|_Y)+\dim(\operatorname{im}F_2\cap V_\Omega)\le q_Y+u$. Dabei ist $F_2|_Y=b_0F_1|_Y$ und $\operatorname{im}F_2\subseteq K'$. ✓

**P1 (Notation, nicht tragend).** $L_0$ hat drei Bedeutungen: den alten Projektionskern in §1, das Blockbild $L_0=\mathrm{pr}_0\mathcal K$ ab §2 und, in Moonshot V, $\pi_2\mathcal K_0$. Ebenso steht $B$ einmal für die rohe linke Spalte und einmal für $\dim\psi(H)$, und $t$ steht für $\dim H_1-n$. Für eine Lean-Fassung umbenennen.

## Prüfpunkt 2: Rahmen und (4)–(9)

**Urteil: trägt.** Erste Präzisierungsstelle ist P2 (Rahmen). Danach folgen P3 (Symmetrie) und P4 (Sekante). Eine inhaltliche Lücke finde ich nicht.

**Rahmen (P2).** Die Konstanten sind $k_0=k(\text{innere Wechselvariablen},G)$, dann $k_1=k_0(\tau)$ und $F=k_1(z)$. Nach dem generischen inneren Wechsel und dem generischen $G$ sind für jede verbliebene linke Matrix $L_t\ne0$ (Nullsummanden sind entfernt) folgende Polynome nichtnull:

- $B_0(t)$,
- $\Delta_{01}(t)$ auf $\Omega$,
- $(A_1,B_1)(t)\ne0$,
- $(A_0,B_0)(t)\ne0$.

Nach dem $\tau$-Wechsel gilt dann:

- $\widetilde A_0=B_0\ne0$. Die Normierung ist möglich, also gilt `Scaled` für das gewechselte Verfahren. Das behebt den Einwand von Neon (Frage 1) gegen Moonshot V §3.
- $\widetilde A_0\widetilde B_1-\widetilde A_1\widetilde B_0=-\Delta_{01}$. Also ist $c_1\ne0$ auf $\Omega$.
- Der Zähler von $a_1$ ist $B_1+z(A_1+\tau B_1)$. Er ist nichtnull, also ist $a_1$ überall invertierbar.
- Der Zähler von $b_0$ ist $A_0+\tau B_0$. Er ist nichtnull, weil $\tau$ transzendent ist.
- $\widetilde P(z)=-z^2P(\tau+1/z)$ und $\widetilde P_2=-P(\tau)$. Ich habe beides nachgerechnet.

Danach liefert `exists_moving_frame` den Rahmen $M$. Alle Zahlen $g,\dots,T,a_*,q_Y$ und die Zeilen (11) und $Q_*$ beziehen sich auf dasselbe $M$. Die gute Richtung, die `brent_rows` intern wählt, ist davon unabhängig und stört nicht. Den Satz über die Faserbedingungen braucht keiner der verwendeten Eingänge. Er kann entfallen.

**(4).** Es gilt $DF_1=\sum(A_i+zB_i)p\xi_i-\sum B_i(q-zp)\xi_i=-P'(z)\xi$ und $DF_2=\sum B_ip\xi_i=-P_2\xi$. Ableiten von $P(z)\xi=0$ gibt $P\xi'=-P'\xi$. Der gemeinsame Kern ist $\mathcal C$: Aus $P_2\xi=0$ und $P'\xi=P_1\xi+2zP_2\xi=0$ folgt $P_1\xi=0$, danach $P_0\xi=0$. Dafür ist keine Division durch 2 nötig. ✓

**P3 (Symmetrie der drei Blöcke; tragend in (6)).** Unter $G\mapsto\Pi G$ gilt $\ker P^{\Pi G}=\Pi\ker P^G$. Die Blöcke werden also permutiert. Sei $\sigma$ der $k(\text{innere Variablen},\tau,z)$-Automorphismus von $F$, der die Einträge von $G$ zeilenweise permutiert. $\sigma$ bildet $\mathrm{pr}_i\mathcal K$, $\mathrm{pr}_i\mathcal C$ und $\mathrm{pr}_i\ker P_2$ auf die entsprechenden Räume für $\pi(i)$ ab. $\sigma$ fixiert $z$ und kommutiert deshalb mit $d/dz$. Daraus folgen gleiche $\dim L_i$, gleiche $\dim C_i$ und gleiche $\ell$. Die Normierung durch das alte $B_0(t)$ ist eine konstante Zeilendiagonale. Sie ändert die Kerne nicht und darf weggelassen werden. Die Nichtnullbedingungen aus P2 sind nicht $\sigma$-invariant, werden hier aber nicht gebraucht.

**Was präzisiert werden muss:** Die Einträge von $G$ müssen algebraisch unabhängig über dem Körper sein, den alle übrigen Daten erzeugen. Ohne die Symmetrie stünde in (6) $\sum_i\dim L_i$, und die Rechnung müsste neu gemacht werden.

**(5).** $\dim(\mathcal K\cap\{\xi_2=0\})=\dim H_1=n+t$ mit $H_1=\{h\in J:a_1h\in J\}\supseteq H$. Rang-Nullität für $\mathrm{pr}_2$ auf $\mathcal K$ gibt $\dim L_2=\rho-n-t=n+V_*-t$. Für das Paar auf $\mathcal K$ und auf dem Teil $\xi_2=0$ gilt $\dim L_2-\dim C_2=(\rho-\dim\mathcal C)-(n+t-\dim(\mathcal C\cap\{\xi_2=0\}))=p_{\rm all}-p_\lambda$. ✓

**P4 (Sekantenschritt).** $P(X)$ hat Koeffizienten in $k_0$. $L_i(X)=\mathrm{pr}_i\ker P(X)$ hat eine Basis über $k_0(X)$. $L_i^\infty=L_i(\tau)$ ist ihr Bild unter $k_0(X)\cong k_0(\tau)$. Die Elemente $X=\tau+1/z$ und $\tau$ sind algebraisch unabhängig über $k_0$. Ein Basisminor $\ne0$ in $k_0(X)$ bleibt an beiden Stellen $\ne0$. Daraus folgt:

- Die Kodimension $a$ von $L\cap L^\infty$ ist $\operatorname{rk}(M(X)-M(\tau))$.
- Der dividierte Differenzenquotient hat den Nenner $h(X)h(\tau)$. Er spezialisiert bei $\tau=X$ zu $M'(X)$, in jeder Charakteristik. Also gilt $a\ge\operatorname{rk}M'=\ell$.
- Wegen $d/dz=-z^{-2}d/dX$ bleibt der Rang gleich.
- $\mathcal C_i\otimes F$ liegt in $L_i$ und in $L_i^\infty$. Die Ableitung modulo $L_i$ verschwindet darauf.

Also hat die Ableitung auf $L_i\cap L_i^\infty$ Rang höchstens $\dim L_i-a-\dim C_i\le\eta-\ell$. ✓ Der Maximalrang-Schritt G1/G2 aus Moonshot V ist tatsächlich überflüssig. Denn es gilt direkt $\mathrm{pr}_i(\mathcal K\cap\ker P_2)\subseteq L_i\cap L_i^\infty$.

**(6).** $\mathcal K\subseteq L_0\oplus L_1\oplus L_2$. Der Kern von $P(z)$ auf dieser Quelle ist also $\mathcal K$, und $\dim I=3(n+V_*-t)-(2n+V_*)=n+2V_*-3t$. Für $h\in H$ ist $(-a_1h,h,0)$ eine Syzygie, und $P(z)(0,Q^{-1}h,0)=Da_1Qh'$ mit $h=Qh'$, also $=Da_1h$. ✓ $a_1$ ist invertierbar, also $\dim Da_1H=n$. Für $h\in H$ liegen $h$ und $a_1h$ in $J\subseteq K'$, und $a_1$ erhält den Träger. Also ist $a_1H\cap U=a_1(H\cap U)$, und der Schnitt mit $DU$ hat die Dimension $h_\Omega$. ✓

**(7).**

- $DU=\ker\Gamma_0\cap V_\Omega$ ist konstant, also erhält $\nabla$ den Raum $U$.
- Es gilt $\nabla(a_1h)-a_1\nabla h=D^{-1}B_1h-a_1D^{-1}B_0h=c_1h$. Nachgerechnet.
- $\Gamma_0(Dc_1h)=(\ast,Q^{-1}h,0)$, denn $\Gamma_0(Bq)=I$ und $\Gamma_0(Bp)=0$. Also ist $h\mapsto c_1h$ modulo $U$ injektiv auf $H\cap U$.
- $a_1U\cap U\supseteq a_1(H\cap U)$.

Daraus folgt $h_\Omega\le u-h_\Omega$. Weiter gilt $\dim(I\cap DU)\le h_\Omega+(\dim I-n)\le u/2+2V_*$. Der Summand $-3t$ wird verschenkt, und das ist zulässig. ✓

**(8).** Die Abbildung $\xi\mapsto DF_1(\xi)\bmod I$ faktorisiert über $(\partial_0\xi_0,\partial_1\xi_1,\partial_2\xi_2)\in\bigoplus F^m/L_i$, denn $P(z)(\bigoplus L_i)=I$. Ihr Rang ist also höchstens $3\ell$. $\operatorname{im}F_1\cap V_\Omega\subseteq S\cap V_\Omega=U_S\subseteq U$ hat die Dimension $f-q_Y$. Ein Teilraum von $\operatorname{im}DF_1$ hat im Quotienten höchstens $3\ell$ Dimensionen. Also gilt $f-q_Y\le\dim(I\cap DU)+3\ell$. Die linke Seite von (8) folgt aus $p_{\rm all}\le f+b$. ✓

**(9).** Auf $\mathcal K\cap\{\xi_2=0\}$ hat $F_2$ höchstens Rang $u+q_Y$ nach (3). Der Teil mit $F_2=0$ hat also im Paarbild mindestens $p_\lambda-u-q_Y$ Dimensionen. Aus $F_2=0$ folgt $b_0F_1|_Y=0$. Weil $b_0\ne0$ ist (P2), folgt $F_1|_Y=0$, also $F_1\in S\cap V_\Omega\subseteq U$. Die Urbilder liegen in $\ker P_2$. Also gilt $\xi_0,\xi_1\in L_i\cap L_i^\infty$ und $\xi_2=\xi_2'=0$. Der Quotientenrang ist nach P4 höchstens $2(\eta-\ell)$. ✓

**Kombination.** $2\cdot(8)+3\cdot(9)$ gibt $5p_\lambda\le\tfrac{11}2u+2b+5q_Y+4\eta+10V_*$. Ich habe das nachgerechnet. Mit $\eta\le f+b-p_\lambda$ folgt $18p_\lambda\le11u+12b+10q_Y+8f+20V_*$, also (1). Mit $u\le b+g$ und $23(b+q_Y)+8f\le31y$ folgt (2). ✓

## Prüfpunkt 3: Die Quadratik vor Astra (15)

**Urteil: trägt.** $Q_*=6B+q_Y+3T-5s\ge0$ folgt direkt aus den Lean-Sätzen `quadratic_dimension_budget` ($6(n-B)\le\dim HP_2+q_Y+3T$, mit $2\ne0$) und `quadratic_target_bound` ($\dim HP_2\le n+5v$). Es gilt $6n-6B\le n+5v+q_Y+3T$, also $5(n-v)=5s\le6B+q_Y+3T$.

Die Begründung im Text für $\dim HP_2\le n+5v$ ist richtig:

- $a_iW\subseteq H$, also kosten $a_1H$ und $a_2H$ modulo $H$ je höchstens $v$.
- $a_1^2W\subseteq a_1H$, $a_1a_2W\subseteq a_1H$ und $a_2^2W\subseteq a_2H$, also kosten die drei quadratischen Monome modulo $H+a_1H+a_2H$ je höchstens $v$.

Astra (15) und `slope_1626_moving` verwenden die um $6v$ schwächere Form. Der Lean-Beweis verliert die $6v$ beim `omega` mit $v\ge0$.

**Hier muss Charakteristik 2 ausgeschlossen werden:** Die Injektivität in Q17 (`quadratic_kernel_bound`) verwendet $u(j)=-2\Theta(j)\Rightarrow j=0$.

## Prüfpunkt 4: Schlussrechnung

**Urteil: trägt.** Ich habe neu gerechnet (sympy, exakte Brüche) und erhalte:

- $21L+138N+86Q_*=1479y+231g+420(v+h_*)-706s-187q_Y-138a_*-18T$. ✓
- $10(21L+138N+86Q_*)$ ergibt nach Einsetzen von $10s=6m-x+5g-15v-5h_*$, $y=x-v-2e-h_*$ und $x=5r-24m$ genau $77480r-376140m-(29580e+1220g+7060h_*+1870q_Y+1380a_*+180T)$. Die Differenz ist identisch $0$. Der Koeffizient von $v$ ist $0$. Division durch 20 gibt $3874r\ge18807m$. ✓
- Die Kontrollidentität mit $Q_{15}=Q_*+6v$ und den Gewichten $(9,354,86)$ stimmt ebenfalls exakt und gibt $6292r\ge30543m$. ✓
- Die Dimensionsidentität $10s=\dots$ habe ich aus Astra (12) neu hergeleitet. ✓
- $18807/3874-1626/335=1221/1297790$ und $39/8-18807/3874=315/15496$. ✓
- **Optimalität (eigenes LP, scipy/HiGHS):** Minimiere $r/m$ unter $L,N,Q_*\ge0$, den beiden Dimensionsidentitäten und der Nichtnegativität aller Größen. Das Ergebnis ist $18807/3874$. Mit zusätzlich N7 ändert sich nichts. Mit $Q_{15}$ statt $Q_*$ erhält man $30543/6292$. Der Randpunkt bei $m=3874$ ist exakt $r=18807$, $x=1059$, $y=1020$, $d=510$, $v=39$, $s=2160$, $n=2199$, $B=1800$ und $g=e=h_*=a_*=T=q_Y=0$. Dort ist $L=N=Q_*=0$. Das ist ein Zahlenprofil, kein Verfahren.
- **Zahlenprofil Moonshot V** ($m=432$, $r=2097$, $y=116$, $v=1$, $s=246$, $B=204$): $L=-56$. ✓ **Präzisierung P5:** Dort ist auch $Q_*=-6$. Das Profil fällt also schon an der scharfen Quadratik allein. Die Aussage „die neue Zeile verletzt das Profil“ ist richtig, zeigt aber nichts, was nur die neue Zeile leistet.
- **Profil 335:** $L=-330$, und (8) verlangt $66\le33$. ✓ Die Schranke $1/120$ folgt aus $|31|+|11|+|20|+|20|+|18|+|13|=113$. ✓

## Prüfpunkt 5: Das 151er-Beispiel

**Urteil: Das Beispiel prüft keinen der neuen Schritte, wo er greift.** Ich habe es nicht neu gerechnet. Ich lese aus den angegebenen Zahlen ab:

- **Was es zeigt:** Die Objekte sind nicht leer. $\rho=3$, $\dim L_i=2$, $\dim I=3=3\cdot2-3$ stimmt mit (6) überein, für $n\in\{0,1\}$. Es gilt $\ell=2=\eta$ (mit $\eta=p_{\rm all}-p_\lambda=3-1$). Also hat $DF_1$ einen nichttrivialen Quotienten modulo $I$, und die Kappe $\ell\le\eta$ aus P4 ist dort mit Gleichheit erreicht.
- **Was es nicht zeigt:**
  1. Gemessen wurde „in der ursprünglichen Dreierbasis“, also nicht im Rahmen aus §2. Es gibt dort kein generisches $G$ und keinen $\tau$-Wechsel. Symmetrie (P3) und Rahmen (P2) werden nicht getestet.
  2. Alle neuen Ungleichungen sind dort weit von der Schärfe entfernt. Die linke Seite von (8) ist $1+2-0-3=0$, die linke Seite von (9) ist $1-25-3<0$, und (1) lautet $18\le275+\dots$.
  3. $r/m\approx10{,}07$ liegt weit vom Rand.
  4. Die Rechnung über $\mathbb F_{101}$ und $\mathbb F_{10^9+7}$ ist eine Spezialisierung. Sie ersetzt keine generische Rangrechnung, wie Codex selbst schreibt.

Das Beispiel ist also eine Plausibilitätskontrolle der Definitionen und kein Test von Lemma (1).

## Nebenbefund (nicht Gegenstand, ungeprüft)

Zeile (2) ist charakteristikfrei. Zusammen mit Astra (7), (11) und der Zeile (13) für Charakteristik 2 ergibt das LP $1548/319$ statt $558/115$, ein Plus von $18/36685$. Ich habe nur das LP gerechnet, kein Zertifikat, und die Zeile (13) nicht gelesen. Das ist ein Hinweis an den Begleitchat.

## Rechnungen

Skripte im Arbeitsverzeichnis der Sitzung, nicht im Repo. Kern der symbolischen Prüfung:

```python
import sympy as S
m,r,g,v,e,h,a,T,B,q,x,y,s = S.symbols('m r g v e h a T B q x y s')
L=31*y+11*g+20*(v+h)-18*B-13*q; N=6*y-2*s-B-a-2*T; Qs=6*B+q+3*T-5*s; Q15=Qs+6*v
sub=lambda E:S.expand(E.subs(s,(6*m-x+5*g-15*v-5*h)/10).subs(y,x-v-2*e-h).subs(x,5*r-24*m))
assert sub(10*(21*L+138*N+86*Qs))-(77480*r-376140*m-(29580*e+1220*g+7060*h+1870*q+1380*a+180*T))==0
assert sub(10*(9*L+354*N+86*Q15))-(125840*r-610860*m-(48060*e+4700*g+16540*h+3540*a+4500*T+310*q))==0
```

Ausgabe: beide Differenzen `0`. LP-Optimum `4.854672173464119` $=18807/3874$, Randpunkt wie oben. Profile: `335: L,N,Q* = [-330, 0, 0]`, `432: L,N,Q*,Q15 = [-56, 0, -6, 0]`.

## Empfehlung

1. Lemma (1) zuerst in Lean fassen: Rahmen nach P2, Symmetrie P3, Sekante P4. Die übrigen Zeilen liegen schon vor. Die Schlussrechnung ist `linear_combination` mit den Gewichten $(21,138,86)$, und $Q_*$ ersetzt die Zeile `h15`.
2. Vor einer Formalisierung lohnt ein numerischer Test von (8) und (9) an einem echten Verfahren mit $\Omega\ne\emptyset$ im Rahmen aus §2, mit generischem $G$ und $\tau$-Wechsel.

Keine Statusänderung, keine Verfahrenssuche, kein Lean-Lauf.
