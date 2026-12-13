Außerhalb der Stufen, ungeprüft, kein Status.


## Die alte 39/8-Route mit dem heutigen gemeinsamen Brent-Fehler

**13.12.2026 · ausschließlich Charakteristik ungleich 2 · private Arbeitsnotiz.**

**Urteil:** (9′) bleibt offen. Der neue gemeinsame Fehlerquotient lässt sich exakt auf den alten gerichteten Projektor abbilden. Er liefert jedoch nicht den benötigten zusätzlichen Rangabzug. Am dokumentierten Rand des reduzierten ungeraden Systems erzwingen die alten gerichteten Fehlerbudgets sogar $t_\lambda=45$, $d_Y=0$, $\nu=24$, sofern der Rand durch diese Budgets ergänzt werden kann. Dann fehlen in (9′) 357 Einheiten. Das ist eine Aussage über Zahlenbedingungen, keine Widerlegung für Verfahren. Ein weiterer, in der ungeraden Rechnung verwendbarer gemeinsamer Liftabzug ist $2p_Y$ mit $p_Y=\dim(\operatorname{im}u_B\cap V_Y)$; er müsste aber durch eine neue Strukturbehauptung quantitativ groß gemacht werden. Die getestete GF(3)-Pappus-Zerlegung sieht den fraglichen Fehler nicht.

### Lesestand und Reichweite

`Justus42/matmul-rank-n2m`, `main` bei [9ae8cb78201c9baf9c49b883513bd34de5f35f10](https://github.com/Justus42/matmul-rank-n2m/tree/9ae8cb78201c9baf9c49b883513bd34de5f35f10) (Merge #1086, 13.12.2026, 14:09 UTC). Alle maßgeblichen Abrufe auf diesen Commit fixiert. Keine Änderung am Repo oder an der Einreichung.

Quellen (Pfade relativ zu diesem Commit; im Folgenden `Q/` = `erkundung/steigung-150-31/quadratisch/`, `S150/` = `erkundung/steigung-150-31/`):

- [Wegekarte §1.3](https://github.com/Justus42/matmul-rank-n2m/blob/9ae8cb78201c9baf9c49b883513bd34de5f35f10/erkundung/chatgpt-wegekarte-steigung-fuenf.md), [Astra 3](https://github.com/Justus42/matmul-rank-n2m/blob/9ae8cb78201c9baf9c49b883513bd34de5f35f10/erkundung/astra-lage-3/antwort.md), insbesondere (2)–(7); `Q/chatgpt-8-rangschranke.md` Teile A, B.1–B.5; `Q/chatgpt-2-606-125.md` Q17–Q25. Das sind die Eingänge für (7a).
- `Q/antigravity-rangschranke.md`, §§1–2.1, 3–4, und `Q/fable-rangschranke.md`, §1, §3 und Gegenproben; `Q/chatgpt-grenzanalyse-steigung.md`, gerichtete Zeilen und Abschnitt zur Künstlichkeit des Randes. Die älteren Rechenanhänge wurden nicht erneut ausgeführt und die langen Berichte nicht vollständig neu begutachtet.
- [Astra 558/115](https://github.com/Justus42/matmul-rank-n2m/blob/9ae8cb78201c9baf9c49b883513bd34de5f35f10/erkundung/steigung-150-31/astra-steigung-558-115.md), §§2–4, 5.2, 6, sowie [Paket 558-115](https://github.com/Justus42/matmul-rank-n2m/tree/9ae8cb78201c9baf9c49b883513bd34de5f35f10/erkundung/steigung-150-31/lean/paket-558-115): Bericht und Definitionen/Satzköpfe in `SlopeBrentImage.lean`, `SlopeBrentLift.lean`, die Kombination in `Slope558.lean`. Zusätzlich Definitionsabgleich mit `lean/YangBounds/SlopeQuadratic.lean`, `SlopeBrentFixed.lean` und den dokumentierten Eingängen. Keine Lean-Ausführung und keine vollständige Neuprüfung der formalen Beweisterme.
- [Neuere Y-Rückkehr](https://github.com/Justus42/matmul-rank-n2m/blob/9ae8cb78201c9baf9c49b883513bd34de5f35f10/erkundung/steigung-150-31/chatgpt-qy-rueckkehr-rand.md), insbesondere §4, (17), (24)–(26), (10′), (11′). Nur der charakteristikfreie Liftteil wird verwendet; nicht die dortige quadratische Rückkehr speziell bei $2=0$.
- Für die eine gezielte Verfahrenskontrolle: [3x2x13-r64-gf3-new.json](https://github.com/Justus42/matmul-rank-n2m/blob/9ae8cb78201c9baf9c49b883513bd34de5f35f10/erkundung/steigung-fuenf/pappus/3x2x13-r64-gf3-new.json), Blob `fda3a7b56f4956cb33a35d65bc7ac203eedb946e`.

## 1. Hergeleitet

### 1.1 Gemeinsamer Rahmen; genaue Identifikation

Ein tatsächliches bilineares Verfahren der (nach Entfernen verschwindender linker Formen verbliebenen) Länge $r$ für $\langle3,2,m\rangle$. Körpererweiterung innerhalb derselben Charakteristik, generische konstante Vorrahmung, bewegter Scherparameter $z$, Skalierung (SC), Faserreinheit und Faserkonstanz auf $\Omega$ (FE). Alle Dimensionen über dem entstehenden Funktionenkörper $F$. Produkte in $V=F^r$ sind koordinatenweise. $V_\Omega,V_Y$ sind die durch Nullfortsetzung eingebetteten Trägerräume. $a_0=1$, $c_i=b_i-a_ib_0$, $c_i|_Y=0$. Mit $J=\operatorname{im}Q$, $\pi(Q\xi)=p\xi$ (rechte Eingabe), $K'=\ker\Gamma$ (normierte Ausgabe) gilt

$$
S=J+a_1J+a_2J\subseteq K',\qquad K''=K'+a_1K'+a_2K',\qquad
\mathcal J=\{(j_i)\in J^3:\sum a_i j_i=0\}.
$$

$\Theta(j)=\sum b_i j_i$, $Z=\Theta(\mathcal J)\subseteq V_\Omega$, $K'\cap Z=0$, $\Theta|_{\mathcal J}$ injektiv. $H=\{h\in J:a_1h,a_2h\in J\}$, $W=\{h\in H:a_1h,a_2h\in H\}$; $n=\dim H$, $s=\dim W$, $v=n-s$. Dagegen ist $H_\lambda=\{h\in J:a_\lambda h\in J\}$ im Allgemeinen größer als $H$.

Die Defekte sind genau die alten:

$$
g=\dim K'-\dim S,\quad d=\dim K''-\dim K'-\dim Z,\quad
e=3\dim K'-3m+n-\dim K'',\quad h_*=\dim\mathcal J-3n+s.
$$

$h_*=\dim Z-3n+s$ ist dieselbe Größe wegen der Injektivität von $\Theta$. $U=K'\cap V_\Omega$, $U_S=S\cap V_\Omega=S\cap U$, $b=\dim U_S$. Setze $M_\Omega=K''\cap V_\Omega$ und

$$
d_Y=\dim(K''|_Y)-\dim(K'|_Y),\quad d_\Omega=\dim M_\Omega-\dim(U\oplus Z),\quad d=d_\Omega+d_Y.
$$

Die letzte Gleichung folgt, indem man $K''/(K'\oplus Z)$ auf $K''|_Y/K'|_Y$ abbildet: Im Kern kann man den Y-Anteil durch Subtraktion eines geeigneten Vektors aus $K'$ entfernen. Dieser Kern ist $M_\Omega/(U\oplus Z)$.

Für die vollen Fehler definiere

$$u_B(j)=\sum a_i\pi(j_i)-\Theta(j),\qquad w_B(j)=\sum b_i\pi(j_i),\qquad G(j)=b_0u_B(j)-w_B(j).$$

Setze $\mathcal F=\operatorname{im}u_B$, $f=\dim\mathcal F$ und $q_Y=\dim(\mathcal F|_Y)$. Für eine Richtung $\lambda=(1,t)$ auf **ganz** $H_\lambda$ gilt

$$
u_\lambda(h)=\pi(a_\lambda h)-a_\lambda\pi(h)+c_\lambda h,\quad
w_\lambda(h)=b_0\pi(a_\lambda h)-b_\lambda\pi(h),\quad
\psi_\lambda(h)=(\pi(h)+b_0h)|_\Omega.
$$

Das Paar ist das Negative von $(u_B,w_B)$ auf $(-a_\lambda h,h,th)\in\mathcal J$. Insbesondere

$$b_0u_\lambda(h)-w_\lambda(h)=c_\lambda\psi_\lambda(h).\tag{I}$$

Für die alte Projektion verwende ich $P:V\to V/K''$ und $\mathfrak b:K'\to V/K''$, $\mathfrak b(x)=P(b_0x)$, $L_0=\ker\mathfrak b$. Mit $A=S\cap D_1$, $D_1=\{x\in K':b_0x|_Y\in K'|_Y\}$, gelten die Bildidentitäten aus Astra 3: $\mathcal F\subseteq A$, $\mathfrak b(A)=P(V_\Omega)$, $\dim(A\cap L_0)=d_\Omega$. Schreibe $\tau=\dim P(V_\Omega)\le g+d$. Damit

$$\dim A=d_\Omega+\tau,\quad \dim\ker(\mathfrak b|_{\mathcal F})\le d_\Omega.$$

**Abgleichstabelle** (gleich nur bei identischem bewegten Rahmen):

| Alte Route | Neue Brent-Rechnung | Beziehung |
|---|---|---|
| $S,K',K'',J,H,W,Z,U,U_S,\Omega,Y$ | dieselben Räume; $H$ = `f0N`, $W$ = `V0`, $U_S$ = `USp`, Syzygien = `J30` | identisch |
| $g,d,e,h_*,n,s,v$ | gleichnamige Defekte (`hStar` usw.) | identisch; $d_\Omega,d_Y$ sind zusätzliche Zerlegung des gleichen $d$ |
| alter Gesamtfehler $E=u(\mathcal J)$ | $\mathcal F=\operatorname{im}u_B$, `firstRank` = $f$ | identisch, bis auf unschädliche gemeinsame Vorzeichen bei Richtungen |
| $E_\lambda=u_\lambda(H_\lambda)$ | Bild von `directionalU`; `uOnH` nur dessen Einschränkung auf $H$ | letzteres nicht mit $E_\lambda$ gleichsetzen |
| altes $H_e$ | $E=\ker(\psi|_H)$ = `HE`; $B=b_e=\dim\psi(H)$ = `bE`; $N=n-B$ | gleich; aber neues $E$ ist **nicht** der alte volle Fehler $E$ |
| $E_e=u_1(H_e)+u_2(H_e)$ | `EE`, $T=\dim EE$ | identisch; $T$ ist hier keine Richtung, kein geordnetes Paar und nicht die ältere Kettentiefe |
| $r_e=\operatorname{rk}(u_\lambda|_{H_e})$ | `rE` für dieselbe Richtung | identisch; $a_*$ ist dagegen der Rang des geordneten Paars auf $H_e$ |
| $q_Y$, $\nu=\dim(E_\lambda|_Y)$ | `qY`, `nu l` | identisch; neuer Lift zählt auch kleinere Y-Ränge auf $H,W$; weder $\nu$ noch $q_Y$ ist $d_Y$ |
| $\mathfrak b=P\circ b_0$, altes $B(\cdot)$ | Projektion in `first_budget` / `finrank_S_inf_L0` | dieselbe Abbildung; neues $B=b_e$ dagegen eine Zahl |
| $\tau$ (in mancher LP-Notation $q$) | $\dim P(V_\Omega)$, `omega_projection_bound` | identisch; nicht $q_Y$ und nicht rechte Eingabematrix $Q$ |
| $M_\Omega=K''\cap V_\Omega$ | $\mathcal M=U_S+G(\mathcal J)$, `actualSpace` | nicht identisch; beide auf $\Omega$, aber $\mathcal M$ muss nicht in $K''$ liegen |
| $D_1$, $d_C$, $g_\lambda$ | `lossA`, `lossC` | nicht identisch; alte Größen gehören zum Projektionsdefekt, neue Verluste zu zwei aufeinanderfolgenden Liftabbildungen |
| $P:V\to V/K''$ | $V\to V/U_S$ für $\beta,\gamma$; $V\to V/(c_\lambda U_S)$ für Lift | drei verschiedene Quotienten; erster faktorisiert durch den zweiten, nicht automatisch durch den dritten |
| alter gerichteter Rang $t_\lambda$ | $T$, $a_*$, $f$, $\mu=\dim\mathcal M$ | keine dieser Zahlen ist $t_\lambda$ |
| $w=t_\lambda-d_Y$ | zweiter Fehler $w_B$, $w_\lambda$, Kettenraum $W$ | keine Identifikation; $w$ in (9′) ist eine möglicherweise negative Zahl |

Der alte Rohprojektor ist dennoch **exakt** derselbe wie $\mathfrak b$ auf dem gerichteten Bild. Mit $D=A_0+zB_0$, $L=A_\lambda+zB_\lambda$, $\Delta=A_0B_\lambda-A_\lambda B_0$, $C=K'_{\rm roh}$ und $\mathcal Q_{\rm roh}=\sum_i(A_i+zB_i)C$ gilt $K'=D^{-1}C$ und $K''=D^{-2}\mathcal Q_{\rm roh}$. $h=Df_0$ identifiziert $H_\lambda$ mit $\{f_0:Df_0,Lf_0\in J_z\}$. Da $c_\lambda=\Delta/D^2$, ergibt $D^2 b_0c_\lambda h=B_0\Delta f_0$. T-13 liefert $\mathfrak b(u_\lambda(h))=P(b_0c_\lambda h)$ (der andere Term liegt in $K''$). Also

$$t_\lambda=\dim\mathfrak b(E_\lambda)=\operatorname{rk}\big(f_0\mapsto B_0\Delta f_0\bmod\mathcal Q_{\rm roh}\big).\tag{II}$$

Weder die rechte Eingabematrix $Q$ noch der neue Liftquotient ist $\mathcal Q_{\rm roh}$.

### 1.2 Welche Richtung ist zulässig?

Die alte gerichtete Route verlangt eine bezüglich $z$ konstante, generische Richtung $\lambda=(1,t)$, insbesondere $c_\lambda$ nirgends null auf $\Omega$ sowie die gemeinsame Rangdominanz (T-48) für die verwendeten gerichteten Ränge: $\operatorname{rk}u_i|_{H_e}\le r_e$ und $\operatorname{rk}(u_i(H)|_Y)\le\nu$, $i=1,2$. Die letztere Abschätzung reicht für Q20; dort kann zunächst der gerichtete Y-Rang auf $H$ genommen und dann durch denjenigen auf $H_\lambda$ majorisiert werden. Die Differentiationsschritte für L4/L5 verlangen Konstanz der Richtung, nicht bloß eine beliebige gute Richtung im Funktionenkörper.

Im neuen Paket verlangen `brent_row_seven`, `brent_row_eleven` nur `GoodDirection` (und für die zweite Zeile $\lambda_1=1$); `brent_rows` in `Slope558.lean` wählt über $F$ eine solche. Keine Rangmaximalität ist dort nötig. Diese Sätze sind für jede so gute Richtung verfügbar, also insbesondere für die ältere generische konstante Wahl. Man darf deshalb **gemeinsam** eine ältere zulässige Richtung wählen, nötigenfalls nach rein transzendenter Konstantenerweiterung: Die Nichtnullbedingungen und die maximalen Ränge endlich vieler Büschel werden durch endlich viele nichtverschwindende Polynome in $t$ gesichert; $t$ bleibt bezüglich $z$ konstant. Rang und Länge des gegebenen Verfahrens werden durch diese Erweiterung nicht geändert. Die beliebige Zeugenrichtung aus dem neuen Lean-Beweis darf man umgekehrt nicht automatisch für die älteren gerichteten Ableitungsformeln einsetzen. Ein Spezialrahmenwechsel allein zum Nullmachen von $t_\lambda$ wäre keine Rechtfertigung, falls die anderen Hypothesen verloren gehen.

### 1.3 Rekonstruktion von (7a) und (9′)

Übernommen aus Astra 3 (4)–(5), R8 A.3 und Q17–Q20, mit obiger gemeinsamer Wahl. Schreibe $\varepsilon=\dim E_\lambda$, $W_\lambda=w_\lambda(\ker u_\lambda|_{H_\lambda})$, $\omega=\dim W_\lambda$, $L=\dim HP_2$ (nicht die Rohzeile $L$ aus (II)). Bei $2\ne0$:

$$
\begin{aligned}
&\varepsilon\le d_\Omega+t_\lambda,\qquad t_\lambda\le d_C+g_\lambda\le d_\Omega+g,\qquad t_\lambda\le t_{\rm all}=\dim\mathfrak b(\mathcal F)\le\tau,\\
&W_\lambda\subseteq E_\lambda\cap U,\quad \omega\le\varepsilon-\nu,\quad B+r_e\le\varepsilon+\omega,\\
&\dim E_e\le2r_e,\quad q_Y\le4\nu+h_*,\quad 6(n-B)\le L+q_Y+3\dim E_e,\quad L\le n+5v.
\end{aligned}
$$

Hier ist $d_C$ die Bilddimension von $c_1J+c_2J$ in $K''/(K'\oplus Z)$, $g_\lambda$ der Rang von $\pi(h)-b_0h\bmod S$ auf $H_\lambda$. Die erste Zeile ist eine Projektionsrechnung, die zweite enthält die ungerade zweite Rückkehr. Q17/Q18 kontrollieren quadratische Relationen über $H_e$; der Schritt der Injektivität verwendet $2\ne0$.

Durch Einsetzen folgt, ohne einen neuen Satz vorauszusetzen,

$$\begin{aligned}6n-L&\le6B+q_Y+3\dim E_e\le6(\varepsilon+\omega)+q_Y\\&\le12(d_\Omega+t_\lambda)+h_*-2\nu.\end{aligned}$$

Wegen $6n-L\ge5s$ ergibt sich $5s\le12(d+w)+h_*-2\nu$, mit $w=t_\lambda-d_Y$. Die DIM-Identitäten in Astra (12) bzw. `slope_dimension_identities` sind

$$x=5r-24m=v+g+2d+2e+h_*,\quad 5s=3m-8x+10g+15d+15e+5h_*.$$

Nach Umstellen erhält man exakt

$$\boxed{3m+10g+3d+15e+4h_*+2\nu\le8x+12w.}\tag{7a}$$

Setze $C_9=3d+10g+15e+4h_*+2\nu$. Die schwächere, hier ausschließlich untersuchte Zielzeile lautet

$$\boxed{12w\le C_9.}\tag{9′}$$

Zusammen mit (7a) ist $3m\le8x=40r-192m$, also $39m\le8r$. Nach Rahmenrückschluss wäre dies über dem ursprünglichen Körper gültig, denn die verbliebene Länge ist nicht größer als die Ausgangslänge. (9′) ist eine hinreichende, nicht als notwendig für jede Zerlegung behauptete Bedingung; sie muss für eine *gemeinsam* zulässige Wahl hergeleitet werden. Ich greife (9) nicht an.

### 1.4 Was der neue gemeinsame Quotient tatsächlich abzieht

Die neuen Rückkehridentitäten sind stärker als eine unabhängige Abschätzung zweier Fehlerbilder:

$$u_B(\mathcal J)\subseteq S,\quad w_B(\mathcal J)\subseteq K',\quad G(\mathcal J)\subseteq V_\Omega,\quad w_B(\ker u_B)\subseteq U_S.\tag{III}$$

Die letzte Inklusion ist die zweite Hasse-Rückkehr (`moving_second_brent_range'`); sie gilt auf dem Kern des **vollen** Fehlers. Insbesondere $W_\lambda\subseteq U_S$ auch auf ganz $H_\lambda$. Die Abbildung

$$\beta:\mathcal F\to V/U_S,\qquad \beta(u_B(j))=[w_B(j)]$$

ist wohldefiniert. Setze $\gamma(x)=[b_0x]-\beta(x)$, $\mathcal M=U_S+G(\mathcal J)$, $\mu=\dim\mathcal M$. Dann $\operatorname{im}\gamma=\mathcal M/U_S$. Weil $\beta$ Werte in $K'/U_S$ annimmt, liefert der natürliche Quotient $\overline P:V/U_S\to V/K''$ das kommutative Diagramm

```text
                  gamma
F = im(u_B)  -------------> V/U_S
    |                          |
    | b (alte Projektion)      | Pbar
    v                          v
  V/K''        =             V/K''
```

Das ist kein Vergleich bloß gleichnamiger Ränge: $\mathfrak b|_{\mathcal F}=\overline P\gamma$. Deshalb gelten die exakten Identitäten

$$
\begin{aligned}
t_\lambda&=\dim\gamma(E_\lambda)-\dim\big(\gamma(E_\lambda)\cap(K''/U_S)\big),\\
t_{\rm all}&=\mu-\dim(\mathcal M\cap M_\Omega),\\
\dim(E_\lambda\cap L_0)&=\dim(E_\lambda\cap\ker\gamma)+\dim\big(\gamma(E_\lambda)\cap(K''/U_S)\big).
\end{aligned}\tag{IV}
$$

Die Quotientenräume in den ersten und dritten Zeilen sind Unterräume von $V/U_S$. Die zweite Zeile benutzt $\mathcal M\subseteq V_\Omega$. Man erhält insbesondere den gemeinsamen Rangabzug

$$t_\lambda\le t_{\rm all}\le\mu-b=\operatorname{rk}\gamma\le f-T.\tag{V}$$

Denn (I) zeigt, dass $\gamma$ den gesamten Raum $EE=u_1(E)+u_2(E)$ vernichtet. Der auf $E_\lambda$ unmittelbar verfügbare Teil dieses Verlusts ist $E_\lambda\cap EE$ (insbesondere $u_\lambda(E)$). Dieser ist **bereits** in $E_\lambda\cap L_0$ enthalten. Er kann dort nicht ein zweites Mal abgezogen werden. Die neuen Zeilen bestimmen nicht die Lage von $\gamma(E_\lambda)$ relativ zu $K''/U_S$.

Zur Einordnung des Liftverlustes: Mit $y=g+2d$, $E_0=E\cap\ker u_1\cap\ker u_2$ und $a_*=\dim E-\dim E_0$ hat Astra

$$f\le b+q_Y\le y,\qquad B\le\mu\le b+f-T.\tag{VI}$$

Die linke Inklusion in der zweiten Zeile wird durch das injektive Multiplikat $c_\lambda\psi(H)\subseteq\mathcal M$ begründet. Für die neueren `lossA`, `lossC` gilt

$$D_a=\{z_0\in U_S:a_\lambda z_0\in U_S\},\quad D_c=\{z_0\in U_S:c_2 z_0\in c_\lambda U_S\},\quad i_a=\dim D_a,\ i_c=\dim D_c.$$

Schreibe $P_*=\ker(u_\lambda|_H)\cap\ker(u_2|_Y)$ und $P_0=P_*\cap\ker u_2$. Die gemischte Syzygie gibt $u_2(P_*)\subseteq D_a$, danach (I) $c_\lambda\psi(P_0)\subseteq D_c$. Weil der Kern der letzten Abbildung auf $P_0$ gerade $E_0$ ist, folgt $B+a_*\le f+q_Y+i_a+i_c$. Im Liftquotienten $V/(c_\lambda U_S)$ wird das Bild von $W'\times W'$ ($W'=W\cap\ker(u_\lambda|_Y)$) durch $\mathcal M+a_\lambda\mathcal M+c_2U_S$ getragen. Das Bild der Abbildung $(h,k)\mapsto[c_\lambda(c_\lambda h+c_2k)]$ ist injektiv auf der Quelle; dies folgt durch Division auf $\Omega$ und die Brent-Ausgabeseparation der beiden Richtungen. Die beiden nacheinander berechneten Zuwächse sind höchstens $\mu-i_a$ und $b-i_c$. So gilt

$$2s+i_a+i_c\le2\mu+b+2q_Y.$$

Die Abzüge betreffen unterschiedliche Abbildungen. Es wird nicht $D_a\cap D_c=0$ vorausgesetzt. Einsetzen ergibt die heutigen Zeilen (Nummern **des neuen** Berichts, nicht der alten Wegekarte):

$$B+T+q_Y\le2y,\tag{N7}$$
$$2s+B+a_*+2T\le6y.\tag{N11}$$

Mit der ungeraden quadratischen Zeile $6(n-B)\le L+q_Y+3T$ und $L\le n+5v$:

$$5s\le6B+6v+q_Y+3T.\tag{N15}$$

Der alte zweite Fehlerraum $W_\lambda$ ist nicht $\mathcal M$. Die beiden neuen Verlusträume sind ebenfalls keine Unterräume von $\ker\gamma$ kraft ihrer Definition. Zwar liegen sie in $U_S\subseteq K''$, aber die alte Fehlerabbildung ist $x\mapsto P(b_0x)$, nicht $x\mapsto P(x)$. Gerade die Multiplikation mit $b_0$ verhindert die direkte Übertragung der zwei Liftabzüge auf (IV).

### 1.5 Ein neuerer gemeinsamer Abzug, der auch im ungeraden Zweig zulässig ist

Der Liftteil von `chatgpt-qy-rueckkehr-rand.md` §4 ist charakteristikfrei. Ich übertrage ihn hier auf den ungeraden Zweig, ohne den charakteristik-zwei-spezifischen RET-Schritt zu benutzen. Setze

$$\mathcal F_0=\mathcal F\cap U_S,\quad \mathcal P_Y=\mathcal F\cap V_Y,\quad p_Y=\dim\mathcal P_Y.$$

Dann $\dim\mathcal F_0=f-q_Y$ und $\dim\mathcal F/(\mathcal F_0+\mathcal P_Y)=q_Y-p_Y$. Keine Zerlegung in reine Träger wird unterstellt. Im Liftziel $\mathcal L=V/(c_\lambda U_S)$ sei $\mathcal L_0$ das Bild von $\mathcal M+a_\lambda\mathcal M+c_2U_S$. Die volle Liftabbildung auf $W\times W$ ist wie oben injektiv. Nach Quotientieren um $\mathcal L_0$ bleibt aus der Liftidentität $c_\lambda h=a_\lambda\psi(h)-\psi(a_\lambda h)+\operatorname{pr}_\Omega u_\lambda(h)$ genau

$$ (h,k)\longmapsto[c_\lambda u_\lambda(h)+c_2u_\lambda(k)]\bmod\mathcal L_0.$$

Beide Abbildungen $x\mapsto[c_i x]$ ($i=\lambda,2$) auf $\mathcal F$ vernichten in diesem Ziel $\mathcal F_0$ und $\mathcal P_Y$; letztere wegen $c_i|_Y=0$. Daher kosten beide Restbilder zusammen höchstens $2(q_Y-p_Y)$, ohne Annahme der Unabhängigkeit. Es gilt $2s+i_a+i_c\le2\mu+b+2q_Y-2p_Y$. Wie oben folgt die verstärkte Zeile

$$2s+B+a_*+2T+2p_Y\le6y.\tag{N11′}$$

Die vorliegende ungerade Quadratik (N15) bleibt unverändert. Zehnmal (N11′), zweimal (N7), zweimal (N15) mit der Orientierung der Zertifikatsrechnung und den Dimensionsidentitäten liefern

$$\boxed{335r-1626m\ge15g+7v+128e+49h_*+10a_*+16T+20p_Y.}\tag{VI′}$$

Zur Kontrolle der Gewichte: fünfmal (N11′) plus (N7) plus (N15) ergibt $15s+5a_*+8T+10p_Y\le32y+6v$; Verdopplung und DIM liefern (VI′). Dies ist eine Prosafolgerung aus den genannten Zeilen, keine neue formale Abnahme. Dieser Abzug verbessert die gemeinsame Rechnung tatsächlich, liefert aber noch keine Schranke (9′). Insbesondere garantiert $q_Y>0$ nicht $p_Y>0$. Der RET-Schritt aus der anderen Charakteristik kann hier gerade nicht den reinen Y-Fehler liefern: in dessen zweimaliger Liftidentität bleibt bei $2\ne0$ der Term $2a_1c_1h$ erhalten. Ich führe diese andere Route nicht weiter aus.

## 2. Gerechnet

### 2.1 Der aktuelle ungerade Randpunkt: eine gezielte Zahlenrechnung

Quelle: Astra 558/115 §6, reduzierte ungerade Relaxation. Die Angaben sind auf $m=335$ skaliert:

| Größe | Wert |
|---|---:|
| $m,r,x$ | $335,1626,90$ |
| $g,d,e,h_*,v$ | $0,45,0,0,0$ |
| $y=g+2d$ | 90 |
| $n=s=L$ | 192 |
| $B,N=n-B$ | $156,36$ |
| $T,a_*$ | $0,0$ |
| $q_Y$ | 24 |

Die DIM-Identitäten ergeben $90=2\cdot45$ und $5s=1005-720+675=960$. Aus (N7), (N11), (N15) jeweils Gleichheit:

- $156+24=180=2y$;
- $384+156=540=6y$;
- $960=6\cdot156+24$.

Daraus folgt auch $335r-1626m=0$. Die neuere Liftzeile (N11′) verlangt hier $p_Y=0$; mit diesem Wert ist sie scharf. Das ist eine Randbedingung, kein Beweis der Existenz eines solchen Fehlerraums.

**Ergänzung um die gerichteten Zeilen.** Schon (VI) erzwingt $156\le\mu\le b+f\le b+90\le156$. Somit $b=66,f=90,\mu=156$, und $\ker\gamma=0$. Da $g=0$, ist $U=U_S$. Weiter erzwingt $T=0$ den Rang $r_e=0$. Die alte L5-Abrechnung und (III) liefern

$$156=B\le\varepsilon+\omega\le\varepsilon+66,\qquad\varepsilon\le d_\Omega+t_\lambda\le2d_\Omega\le90.$$

Alle Ungleichungen sind deshalb Gleichheiten. Insbesondere **müssten**, wenn der Punkt diese gerichteten Zeilen erfüllt, die folgenden Werte gelten:

$$d_Y=0,\quad d_\Omega=d_C=45,\quad g_\lambda=0,\quad t_\lambda=t_{\rm all}=\tau=45,\quad \varepsilon=f=90,\quad \omega=b=66.$$

$E_\lambda=\mathcal F$ folgt aus Inklusion und gleicher Dimension; daher $\nu=q_Y=24$ und $W_\lambda=U_S$. Insbesondere ist das alte volle Fehlerbild $\mathcal F=A$ (beide von Dimension 90). Der gemeinsame Kernabzug in (IV) ist exakt $\dim(\mathcal F\cap L_0)=45$, davon kommt **null** aus $\ker\gamma$ und alles aus dem zweiten Quotienten. Die beiden neuen Liftverluste erfüllen im selben Zahlenmodell

$$42=B-f-q_Y\le i_a+i_c\le2\mu+b+2q_Y-2s=42.$$

Die Zahlen erzwingen also eine Summe von 42, aber keine weiteren 42 unabhängigen Richtungen im alten Projektionskern.

Kontrolle von (7a), (9′):

| Zeile | links | rechts | Befund |
|---|---:|---:|---|
| alte (7a) | $3\cdot335+3\cdot45+2\cdot24=1188$ | $8\cdot90+12\cdot45=1260$ | Rest 72 |
| Ziel (9′) | $12\cdot45=540$ | $3\cdot45+2\cdot24=183$ | **Verletzung 357** |
| Q18 | $6(192-156)=216$ | $192+24=216$ | scharf |
| Q20 | 24 | 96 | erfüllt |
| FP6a | $6n-L=960$ | $12(45+45)-48=1032$ | erfüllt |
| alternative Gesamtfehlerzeile | 960 | $12(45+45)-5\cdot24=960$ | scharf |

Auch der zusätzliche R8-Rang $t_W=\dim\mathfrak b(W_\lambda)$ müsste mindestens $66-45=21$ sein. Die FP6b-Zeile $6n-L\le12d_\Omega+6(t_\lambda+t_W)+4\nu+h_*$ ist damit nicht ausschlaggebend: ihre rechte Seite ist mindestens $1032$. Die projizierte zweite Rückkehr kann man nicht kommentarlos auf null setzen.

Unabhängiger arithmetischer Mindestrest ohne die konkrete gerichtete Ergänzung: (7a) erzwingt bei diesem $m,x$ bereits $12w-C_9\ge3m-8x=285$, während (9′) $12w-C_9\le0$ verlangen würde. Der konkretere Wert 357 entsteht aus der vorstehenden Ergänzung. Der Abstand der beiden Steigungen beträgt $39/8-1626/335=57/2680$.

**Reichweite:** Dies prüft die reduzierten aktuellen Zeilen und die hier explizit aufgeführten alten gerichteten Zeilen durch Einsetzen, nicht sämtliche jemals aufgestellten strukturellen oder LP-Bedingungen. Der Punkt ist schon wegen $v=0,s>0$ kein echtes endliches Verfahren: $H=W$ wäre unter beiden $a_i$ stabil; die kommutierenden diagonalen Multiplikatoren hätten dort einen gemeinsamen Eigenvektor, im Widerspruch zur Brent-Separation/Faserbedingung. Die alte Grenzanalyse §3 behandelt genau diese Künstlichkeit des homogenen Randes. Weder ein Modell sämtlicher Unterräume noch ein Gegenbeispiel zu (9′) wird behauptet. Insbesondere ist aus dem bloßen Ausschluss des exakten Randpunkts ohne skalierenden Gewinn keine Verbesserung auf 39/8 ableitbar.

### 2.2 Eine Pappus-Kontrolle über GF(3): sieht sie den Fehler?

Verwendet wurde ausschließlich die bereits vorhandene Datei `3x2x13-r64-gf3-new.json` (Blob oben), 64 Produkte, keine Nullfaktoren, 14 Rang-zwei-Stellen $\Omega$ und 50 Rang-eins-Stellen $Y$. Kein erneuter Suchlauf, keine neue Zerlegung. Die vollständige Brent-Verifikation des vorhandenen Zertifikats wurde in diesem Durchgang nicht wiederholt; geprüft wurde gezielt der tatsächlich relevante Fehlerraum.

**Exakte Rangrechnung über GF(3)$(z)$**, nicht bloße Auswertung bei einem zufälligen Scherparameter. Aus den linken Spalten $A_i,B_i$ und rechten Zeilen $p,q$ der 64 Produkte bilde ich die $64\times39$-Matrix

$$\mathcal P(z)_{t,(i,j)}=(A_{i,t}+zB_{i,t})(q_{t,j}-zp_{t,j})=P_0+zP_1+z^2P_2.$$

Dabei $P_1=B_iq-A_ip$, $P_2=-B_ip$ (jeweils die entsprechenden Produkte von Koeffizienten). Nach nichtverschwindender Normalisierung der ersten Zeile durch einen konstanten generischen Zeilenwechsel ist $\mathcal J$ in Eingabekoordinaten der Kern dieser Matrix. Die invertierbare Diagonalskalierung und ein konstanter invertierbarer Wechsel der drei linken Zeilen beeinflussen die folgenden Rangdifferenzen nicht. Auf $\ker\mathcal P(z)$ sind die rohen vollen Fehler $-\mathcal P'(z)$ und $-P_2$ (anschließend Multiplikation mit $D^{-1}$). **Wichtig im ungeraden Fall:** $\mathcal P'(z)=P_1+2zP_2$; es genügt nicht, nur $P_1$ zu betrachten.

Berechnet durch Polynomzeilenreduktion mit führender Position in der Ordnung (Grad, Spaltennummer), Koeffizienten modulo 3:

| Matrix | Rang über GF(3)$(z)$ |
|---|---:|
| $\mathcal P(z)$ | 25 |
| gestapelt $(\mathcal P(z);P_1)$ | 25 |
| gestapelt $(\mathcal P(z);P_2)$ | 25 |

Reproduktionspseudocode (keine numerischen Toleranzen):

```text
for each product t:
  for i = 0,1,2 and j = 0,...,12:
    P[t,i*13+j] = A[i]*q[j] + z*(B[i]*q[j]-A[i]*p[j]) - z^2*B[i]*p[j]
    P1[t,i*13+j] = B[i]*q[j]-A[i]*p[j]
    P2[t,i*13+j] = -B[i]*p[j]
rank(rows):
  basis = {}                       # keyed by leading column
  for row in rows:
    v = copy(row)
    while v != 0:
      (d,j) = max((degree(v[k]),k) over nonzero entries)
      if j not in basis: basis[j]=v; break
      if degree(basis[j][j]) > d: swap(v,basis[j])
      w = basis[j]
      v -= lc(v[j])/lc(w[j]) * z^(degree(v[j])-degree(w[j])) * w
  return len(basis)
```

Die Reduktion vermindert die führende Position; die verbleibenden Zeilen mit paarweise verschiedenen führenden Spalten sind über dem rationalen Körper unabhängig (nach Beseitigung der Nenner mittels führender Terme). Die Zeilenoperationen erhalten den rationalen Spann. Der Maximalgrad ist zwei. In GF(3) ist der Kehrwert eines Nichtnullelements gleich ihm selbst.

Für beliebiges $R$ ist $\operatorname{rk}(R|_{\ker\mathcal P})=\operatorname{rk}(\mathcal P;R)-\operatorname{rk}\mathcal P$. Also verschwinden $P_1$ und $P_2$ auf dem Syzygienkern, mithin beide vollen Fehler. Daraus folgen $f=q_Y=0$, $W_\lambda=0$, $t_\lambda=t_{\rm all}=0$ für jede zulässige Richtung. Auch $G=0$, und $\mathcal M=U_S$, sodass $\gamma=0$. Der volle relevante Fehlerraum ist hier tatsächlich null. (9′) ist trivial erfüllt, **aber die Kontrolle liefert keinerlei positive Evidenz für den gesuchten relativen Rangabzug**. Ich habe keinen zweiten Pappus-Kern getestet. Ein nichttrivialer älterer Kontrollfall existiert laut Antigravity §3 bereits mit $t_\lambda=1$ bei $m=15,r=151$, über einem Körper ungerader Charakteristik; er ist stark überlängig, nicht die hier gesuchte Pappus-Kontrolle und wurde nicht erneut gerechnet.

## 3. Offen

### 3.1 Erste fehlende Aussage, in den richtigen Räumen

Die mathematisch präzise Lücke lautet mit den oben definierten echten Fehlerbildern:

$$
12\dim\big(\gamma(E_\lambda)\cap(K''/U_S)\big)
\ \ge\ 12\dim\gamma(E_\lambda)-12d_Y-C_9.\tag{Lücke}
$$

Wenn die rechte Seite negativ ist, ist sie bereits erfüllt. Sonst ist dies exakt die **relative Inzidenzaussage im richtigen Quotienten**, die (IV) zur gewünschten (9′) macht. Äquivalent muss der gesamte Kern von $\mathfrak b|_{E_\lambda}$ mindestens $\varepsilon-d_Y-C_9/12$ Dimensionen besitzen; der schon bekannte gemeinsame Kern $E_\lambda\cap\ker\gamma$ ist dabei nur einmal zu zählen. Das ist eine Lokalisierung der fehlenden Behauptung, keine von (9′) unabhängige Lösung.

Der erste konkrete, nicht durch die neue gemischte Syzygie oder Hasse-Rückkehr getragene Schritt bei einer direkten Übernahme der beiden Liftverluste wäre etwa

$$
\gamma\big(c_\lambda\psi(P_0)\big)\stackrel{?}{\subseteq} K''/U_S,
\quad\text{bzw.}\quad P\big(b_0c_\lambda\psi(P_0)\big)\stackrel{?}{=}0.
$$

Hier liegt $c_\lambda\psi(P_0)=-w_\lambda(P_0)\subseteq W_\lambda\subseteq E_\lambda\cap U_S$ wirklich in der Quelle von $\gamma$; die Frage ist also wohldefiniert. Bewiesen ist seine Inklusion in $D_c\subset U_S$, **nicht** das Verschwinden nach Multiplikation mit $b_0$. Für den ersten Verlust $u_2(P_*)$ fehlt sogar die Inklusion in das gerichtete Bild $E_\lambda$; gesichert ist zunächst nur $u_2(P_*)\subseteq\mathcal F\cap D_a$. Auch bei Nachweis der betreffenden Projektionsnullität wären die Ränge modulo dem bereits bezahlten Kern und relativ zueinander zu zählen. Bloße Addition von $i_a+i_c$ zum Kernrang wäre unzulässig. Die fragliche Inklusion ist eine mögliche Brücke, nicht als notwendige Bedingung von (9′) oder als allein hinreichend behauptet.

**Quantifizierung am geprüften Rand:** $\dim\gamma(E_\lambda)=90$, der Schnitt in (Lücke) hat Dimension 45. (9′) verlangte bei $C_9=183$ mindestens $90-183/12=74{,}75$, also ganzzahlig 75 Schnittdimensionen. Das kollidiert mit der bereits bekannten Obergrenze $d_\Omega=45$ für den gesamten alten Kern. Folglich kann an diesem Zahlenrand ein zusätzlicher Verlust nicht einfach nachträglich als weiterer Unterraum im alten Kern verbucht werden: er müsste die gleichzeitig hohe erste Fehlerrangzahl (oder die übrige Randbilanz) strukturell ausschließen. Bei festem $d_\Omega,d_Y,C_9$ wäre $\varepsilon\le45+183/12=60{,}25$ notwendig, während die alte gemeinsame Fehlerrechnung hier $\varepsilon=90$ erzwingt. Diese erhebliche Lücke erklärt, warum die neue Faktorisierung allein nicht den gewünschten Faktor liefert.

### 3.2 Was nach diesem Durchgang nicht behauptet wird

- Kein allgemeiner Beweis von (9′), keine neue untere Steigung 39/8, kein Gegenbeispiel aus echten Brent-Verfahren.
- Der aktuelle Rand ist ein Zeugnis der Grenze der konkret benutzten homogenen Zahlenzeilen, nicht der gesamten Substitutionsmethode. Die neuen gemeinsamen Quotienten werden nicht mit den alten Projektionskernen identifiziert. Der zusätzliche reine-Y-Liftabzug (VI′) bleibt am Zahlenrand null; ohne eine skalierende Strukturkopplung von $p_Y$ oder der tatsächlichen Schnittdimension in (Lücke) kann er die Route nicht schließen.
- Eine positive Kontrolle muss $t_\lambda>0$ oder wenigstens einen relevanten nichttrivialen projizierbaren Fehlerraum aufweisen. Der untersuchte GF(3)-Pappus-Fall erfüllt das nicht. Die alte aktive Antigravity-Konstruktion ist bereits dokumentiert, wurde aber weder variiert noch neu getestet.

**Abbruch:** ein symbolischer Durchgang für den schwächeren gerichteten Rang und die gemeinsamen Quotienten, eine gezielte Randrechnung, eine Kontrolle eines bereits vorliegenden GF(3)-Zertifikats (nur Fehlerränge). Keine neue LP-Optimierung, keine Verfahrenssuche, kein Lean-Lauf, kein Push, keine PR und keine Änderung der laufenden Einreichung. Die zusätzliche Prosazeile (VI′) ist ungeprüft und bleibt außerhalb der Stufen.
