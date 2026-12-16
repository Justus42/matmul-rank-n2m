Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung „Drei Schnitte im selben Minorenraum“ (⟨4,2,m⟩, bedingte Bewegungsschranke)

Gegenlesung von `erkundung/codex-drei-schnitte-minoren.md` nach dem Auftrag `erkundung/n2n/auftrag-opus-gegenlesung-codex-drei-schnitte.md`. Im Folgenden heißt die Datei kurz „Bericht“. Die Marken „hergeleitet“, „übernommen“ und „offen“ sagen, woher eine Aussage kommt. Sie sagen nicht, dass sie stimmt. Diese Lesung ist keine Prüfung im Sinne von Abschnitt 5 des Protokolls.

## 0. Urteile

**Gesamturteil: §§1–4 tragen, unter den übernommenen Eingängen.** Ich habe in keinem Prüfpunkt eine Lücke gefunden. Alle Dimensionsabschätzungen in §§2–3 rechne ich nach. Zwei Schritte in §3 sind schwächer als nötig. Mit den Verbesserungen V1 und V2 (§3 unten) erhält man

$$
 b_2\le\Delta+2t+3\zeta\le3\lambda+57e,\qquad 2m\le36\lambda+715e .
$$

Damit reicht schon $\lambda\le\alpha m$ mit $\alpha<1/18$ statt $\alpha<1/24$. Die Aussagen des Berichts bleiben richtig, sie werden nur schärfer.

- **Prüfpunkt 1 (§1): stimmt.** Erste Lücke: keine. Die Generizität der drei Paare, die gemeinsame Normierung, $V_a\subset N$, die Disjunktheit und die Skalierung von (N) rechne ich nach. Präzisierungen P1 bis P4 betreffen die Begründung der Generizität, die Gleichheit der Kennzahlen für alle drei Paare, die Körpererweiterung und das Streichen von Nullsummanden. Für (N) gebe ich einen kurzen eigenen Beweis aus (1) und $V_0\perp M$.
- **Prüfpunkt 2 (§§2–3): stimmt.** Erste Lücke: keine. Lemma (2) stimmt in beiden Teilen. Den im Bericht knappen Schluss auf $b_2$ schreibe ich als P5 aus. In §3 gilt $\operatorname{rk}(Q_1:M\to F^r/M)\le\zeta$ statt $\le L$ (V1), und der Rang von $c$ modulo $M$ ist höchstens $3\zeta$ statt $4L$ (V2). Der Träger bei der Inversion ist richtig gewählt.
- **Prüfpunkt 3 (Konstanten): stimmt.** 4, 147, 48 und 1795 folgen aus den Zwischenschritten des Berichts. Mit V1 allein werden es 4, 75, 48 und 931, mit V1 und V2 3, 57, 36 und 715.
- **Prüfpunkt 4 (Einordnung):** Die Schranke gibt keine unbedingte Steigung. Wegen der Identität $\lambda=3s-2m+e+\tau+3\kappa$ ist die Bedingung $\lambda\le\alpha m$ bis auf $O(e)$ gleichwertig zu $s\le(2+\alpha)m/3$. Ein Gegenbeispiel zur Steigung bräuchte also $s\ge\tfrac{49}{72}m-O(e)$ (Bericht) bzw. $s\ge\tfrac{37}{54}m-O(e)$ (mit V1, V2). In allen bekannten echten Lagen ist $\lambda$ klein: in den Familienprofilen bei $e=2$ gilt $0\le\lambda\le8$, bei $m=15$ ist $\lambda=0$. In den gerechneten Zerlegungen mit $n=4$ gilt $0\le\lambda\le4$. Dort ist die Schranke aber leer, weil $e$ im Verhältnis zu $m$ groß ist. In den beiden Modellen, die zeigen, dass die lokalen Bedingungen keine Steigung erzwingen, ist dagegen $\lambda=m+o(m)$ bzw. $\lambda=m+l$. Die Bedingung ist dort verletzt.

**Rechnung.** Ein Rechenblock von etwa sechs Sekunden (§6). Er bestätigt an 65 Zuständen mit $n=2,3,4$ alle Inklusionen und Ungleichungen aus §§1–4, dazu V1 und V2. Bei $n=4$ war in allen Zuständen $s=0$, wie schon in der Lesung #1277. Dort sind die Rückkehrkopien aus §3 nur trivial berührt.

## 1. Lesestand und Gelesenes

**übernommen (Quelle: Git).** Der Auftrag verlangt als Lesestand den ersten Commit auf `main`, der ihn enthält. Einen solchen gab es beim Lesen nicht. Die Auftragsdatei lag nur auf dem Zweig `begleitchat-ablage-1350-1353`, Commit `9ac64183cf72ddfb48d61cf85286790db3549238` (Blob `bcab2809`). Dort habe ich sie gelesen. Alle übrigen Dateien habe ich auf `main` bei `8e44c316f54962a7e7f3b4182f312e1075a1699b` (Merge #1353) gelesen. Der Bericht kam mit `c455ed6e` auf `main`. Blobs:

- `erkundung/codex-drei-schnitte-minoren.md`: `b30fb46a`
- `erkundung/codex-astra-bruecke.md` (#1274): `83da0c6e`
- `erkundung/opus-gegenlesung-astra-bruecke.md` (#1277, die Gegenlesung von #1274): `98235914`
- `erkundung/n2n/chatgpt-moonshot-steigung-n4.md`: `cf93420f`
- `erkundung/n2n/antigravity-yang-lemmata-10-11.md` (#1288): `4fbebf54`
- `erkundung/n2n/chatgpt-familie-4m-einheitlich.md`: `ab33f0b2`
- `erkundung/n2n/opus-gegenlesung-familie-4m-programme/ausgabe.txt`: `07104f76`

**Gelesen.** `CLAUDE.md`, der Auftrag und der Bericht ganz. Gegengelesen habe ich §§1–4, §5 nur für Prüfpunkt 4, §6 nicht. Eingang ist #1274 §1 mit seiner Gegenlesung #1277; beide habe ich ganz gelesen. Von der Moonshot-Steigung habe ich §§1–4 gelesen, insbesondere (BUD), (DS/SB/N), §3 und §4.3. Von #1288 habe ich alles gelesen. Von der Familie habe ich §1 und §2 überflogen und die Profilliste aus `ausgabe.txt` ausgewertet. Fables Berichte habe ich nicht gelesen; ich benutze von ihnen nur, was #1274 und #1277 wiedergeben. `versuche/` habe ich nicht gelesen, denn ich beginne keinen eigenen Ansatz.

**Rahmen.** Keine Fremdmodelle, keine Subagenten, kein Lean. Im Projektgedächtnis steht aus dieser Sitzung nichts, und dort wurde mir nichts eingeblendet. Bezeichnungen wie im Bericht. Insbesondere ist $H=\ker U$, $R=H^\perp=\operatorname{row}U$, $\Phi_a(x_i\otimes y)=a_i\,b(y)$, und $R_a:=\operatorname{row}(\Phi_aU)$. Für eine Diagonalmatrix $J$ schreibe ich $k(J)=\dim(M+JM)-\dim M$ für den Rang von $J$ auf $M$ modulo $M$. Achtung: Der Bericht benutzt $g$ in §3 für $\operatorname{rk}(E_1\bmod D_a)=\operatorname{rk}G_1$, #1274 dagegen für $nm-\rho_R-\dim\mathfrak L$. Der Bericht verwendet sein $g$ in §4 richtig, nämlich mit $\operatorname{rk}G_1\le\tau+\kappa$.

## 2. Prüfpunkt 1: §1 des Berichts

**hergeleitet. Die drei Paare sind Schnitte.** Mit (1) gilt $UA_iB=0$ und $UC_iT=0$. Für das dritte Paar ist

$$
 U(A_i+C_i)(B-T)=0-x_i\otimes-+x_i\otimes--0=0 .
$$

Es entspricht der inneren Dualrichtung $p+p'$ mit $(p+p')(v-v')=0$. **Stimmt.** Das Vorzeichen in $B-T$ ist für $V_+$ und $M$ gleichgültig, denn beide hängen nicht von $b$ ab. Für $D_+$ in §3 ist es dagegen nötig, denn $(A+C,B+T)$ ist außerhalb Charakteristik zwei kein Schnitt.

**hergeleitet. Generizität.** Die Einträge von $p,p'$ und $x_0,\dots,x_{n-1}$ sind unabhängig transzendent. Die Abbildung $(p,p')\mapsto(p,p+p')$ und ihre Varianten sind lineare Automorphismen über dem Primkörper. Sie erhalten algebraische Unabhängigkeit. Also ist jedes der drei Paare von Richtungen zusammen mit der Basis $x$ ein generischer Punkt. Alle drei zusammen sind es nicht, das wird aber nirgends gebraucht.

**Präzisierung P1.** Der Bericht begründet die Generizität mit der Transitivität von Basiswechseln auf geordneten Paaren. Genauer ist der Schluss oben. Er zeigt auch, dass die Basis $x$ gemeinsam mit jedem Paar generisch bleibt.

**Präzisierung P2.** Daraus folgt, dass $d=\dim V_a$, $p=\operatorname{rk}\Phi_a$, $\Delta$, $s=\dim D_a$ und $\operatorname{rk}G_1$ für alle drei Paare dieselben Werte haben. Es sind Ränge von Matrizen, deren Einträge Polynome in den Parametern sind. An einem generischen Punkt nehmen sie ihren generischen Wert an. Ebenso ist $b_2=\operatorname{rk}[\Phi_0;\Phi_\infty]-p$ die Bewegung zweier unabhängiger generischer Schnitte. Die gemeinsame Diagonalskalierung mit $u^{-1}$ ändert diesen Rang nicht. Die Rechnung bestätigt die Gleichheit in allen Zuständen, auch $b_2$ für das Paar $(0,+)$.

**hergeleitet. Körpererweiterung.** Die Schlüsse betreffen eine feste Zerlegung. Über $F$ bleibt sie eine Zerlegung derselben Länge, ohne Nullsummanden, und alle Größen sind Größen dieser Zerlegung über $F$. Dass der Rang über $F$ kleiner sein könnte als über $K$, spielt keine Rolle. Für die Anwendung auf $R_K$ nimmt man eine minimale Zerlegung über $K$; sie hat keine Nullsummanden. **Stimmt.**

**Präzisierung P3.** Ein Rangabfall durch eine rein transzendente Erweiterung ist über unendlichem $K$ ohnehin ausgeschlossen: Man spezialisiert die Parameter in $K$. Über endlichem $K$ ist das nicht klar. Der Bericht braucht es in keinem Fall.

**Präzisierung P4.** „Nullsummanden kann man vorab streichen“ ändert $r$ und im Allgemeinen auch $\lambda$. Die Bedingung $\lambda\le\alpha m$ betrifft dann die bereinigte Zerlegung. Das ist dieselbe Lage wie P1 in #1277.

**hergeleitet. $V_a\subset N$.** Den Kurzbeweis des Berichts für $V_0$ rechne ich nach. Für $v\in V_0$ ist $vA_i=\phi_iU$. Mit (1) gilt $\langle vA_i,C_jB(y)\rangle=\phi_i(x_j\otimes y)=\langle vA_i,A_jT(y)\rangle$. Die rechte Seite ist $\langle v,A_iA_jT(y)\rangle$ und symmetrisch in $i,j$. Also $v\perp(A_iC_j-A_jC_i)B(y)$. Ferner $\langle vA_i,C_jT(y)\rangle=\phi_i(UC_jT(y))=0$, also $v\perp A_iC_jT(y)$ für alle $i,j$. **Stimmt.** Die Normierung $A_0=1$ wird dafür nicht gebraucht.

**hergeleitet. Disjunktheit.** Für $v\in V_0\cap V_\infty$ ist $vC_j=\psi_jU$. Dann $\langle vA_i,C_jB(y)\rangle=\psi_j(UA_iB(y))=0$, also $\phi_i=0$ und $v=vA_0=0$. **Stimmt.**

**hergeleitet. „Basiswechsel gibt die übrigen Fälle“, ausgeschrieben.** Mit $C'=A+C$ und $T'=T-B$ erfüllt $(A,B),(C',T')$ wieder alle vier Gleichungen (1): $UC'_iB=x_i\otimes-$, $UA_iT'=x_i\otimes-$, $UC'_iT'=0$. Die Minoren sind dieselben, und $B(Y)+T'(Y)=B(Y)+T(Y)$. Also $V_+\subset N$ und $V_0\cap V_+=0$. Für $V_\infty\cap V_+$ nimmt man $(C,T)$ als erstes Paar und $(A+C,T-B)$ als zweites. Die Minoren wechseln nur das Vorzeichen. Im Disjunktheitsschluss tritt $C_0=c$ an die Stelle von $A_0=1$. Da $c$ eine Einheit ist, folgt wieder $v=0$. **Stimmt.**

**hergeleitet. Skalierung von (N).** Normiert man am Paar $a$ neu, so ist die Ausgabe $U\operatorname{diag}(a_0)$ und der Produktcode $\operatorname{diag}(a_0)^{-1}\Phi_a$. Der native Dualkern ist $(\sum_i (a_i/a_0)\,a_0^{-1}H)^\perp=a_0^2V_a$. Der native Zeilenraum ist $\operatorname{row}(\operatorname{diag}(a_0)^{-1}\Phi_aU\operatorname{diag}(a_0))=R_a\,a_0$. Division durch $a_0$ gibt $a_0V_a\subset R_a$. **Stimmt.**

**hergeleitet. (N) direkt.** Für §2 wird $V_0\subset R_0$ gebraucht, nicht nur $V_0\subset R$. Das folgt hier in drei Zeilen. Es ist $R_0=(\ker\Phi_0U)^\perp$. Sei $Uk=\sum_ix_i\otimes y_i$ mit $\sum_iA_iB(y_i)=0$. Dann liegt $k-\sum_iC_iB(y_i)$ in $H$. Für $v\in V_0$ ist $v=vA_0\perp H$, und wegen $v\perp M$ gilt $\langle v,C_iB(y_i)\rangle=\langle v,cA_iB(y_i)\rangle$. Also

$$
 \langle v,k\rangle=\Big\langle vc,\ \sum_iA_iB(y_i)\Big\rangle=0 .
$$

Somit $V_0\subset R_0$, und $\Delta=p-d\ge0$. Für die anderen Paare gilt dasselbe nach Neunormierung. Ich brauche also (N) aus der Vorarbeit an dieser Stelle nicht.

## 3. Prüfpunkt 2: §§2–3 des Berichts

### 3.1 Lemma (2), erster Teil

**hergeleitet. $t\ge0$.** $V_0\oplus V_\infty\subset N$, also $\dim N\ge2d$. **Stimmt.**

**hergeleitet. Gemischte Bedingung.** Aus $(A_i+C_i)(u+v)\in R$, $A_iu\in R$ und $C_iv\in R$ folgt $C_iu+A_iv\in R$. **Stimmt.**

**hergeleitet. Raum der möglichen $v$.** $V_+$ und $V_0\oplus V_\infty$ liegen in $N$. Also hat ihr Schnitt Dimension mindestens $d+2d-(2d+t)=d-t$. Die Projektion auf $V_\infty$ längs $V_0$ hat den Kern $V_+\cap V_0=0$. Ebenso ist die Projektion auf $V_0$ injektiv. Zu jedem $v$ gehört also genau ein $u$. **Stimmt.**

**hergeleitet. Ein solches $v$ in $R$ ist null.** Aus $i=0$ folgt $cu+v\in R$, also $cu\in R$. Wegen $u\perp(C_j-cA_j)B(y)\in M$ ist $\langle u,C_jB(y)\rangle=\langle cu,A_jB(y)\rangle$. Das verschwindet, weil $A_jB(y)\in H$. Wegen $u=uA_0\in R$ ist $u=\psi U$ und $\psi(x_j\otimes y)=0$ für alle $j,y$. Also $u=0$, dann $v\in V_+\cap V_\infty=0$. **Stimmt.**

**hergeleitet. Zählung.** Der Raum der $v$ hat Dimension mindestens $d-t$, liegt in $V_\infty$ und trifft $R$ nur in null. Also $\dim(R\cap V_\infty)\le t$. Weil $V_0\subset R$, ist $R\cap(V_0\oplus V_\infty)=V_0\oplus(R\cap V_\infty)$, mit Dimension höchstens $d+t$. Außerhalb kommen höchstens $\dim N-2d=t$ hinzu. Also $\dim(R\cap N)\le d+2t$. **Stimmt.**

### 3.2 Lemma (2), zweiter Teil

**hergeleitet. Transposition.** Für diagonales $c$ ist $(cM)^\perp=c^{-1}N$. Daraus folgt

$$
 \dim(M+cM)-\dim M=\dim N-\dim(N\cap cN)=\dim(N+cN)-\dim N .
$$

**Stimmt.** Ich schreibe $k_c=k(c)$.

**hergeleitet. $cV_\infty$ bis auf $k_c$ in $R\cap N$.** Es ist $cV_\infty\subset R$ nach (N) für das Paar $\infty$. Wegen $cV_\infty\subset cN$ und $\dim(cN\cap N)=\dim N-k_c$ gilt $\dim(cV_\infty\cap N)\ge d-k_c$. **Stimmt.**

**Präzisierung P5. Der Schluss auf $b_2$.** Der Bericht schreibt nur „Der zweite Zeilenraum hat gegenüber $cV_\infty$ noch $\Delta$ Dimensionen“. Ausgeschrieben: Da $U$ surjektiv ist, ist $\varphi\mapsto\varphi U$ injektiv, und

$$
 b_2=\dim(R_0+R_\infty)-p=p-\dim(R_0\cap R_\infty).
$$

Nun liegen $V_0$ und $cV_\infty\cap N$ beide in $R\cap N$, mit Dimension höchstens $d+2t$. Also

$$
 \dim(R_0\cap R_\infty)\ge\dim(V_0\cap cV_\infty)\ge d+(d-k_c)-(d+2t)=d-2t-k_c .
$$

Mit $p=d+\Delta$ folgt $b_2\le\Delta+2t+k_c$. **(2) stimmt.**

### 3.3 §3: Rückkehrkopien in $M$

**hergeleitet. Die Kopien.** Für das Paar $0$ ist $(A_0C_i-A_iC_0)B(y)=(C_i-cA_i)B(y)\in M$. Unter $U$ wird daraus $x_i\otimes y-x_0\otimes E_iy$, denn $UcA_iB(y)=UC_0B(E_iy)$. Für das Paar $\infty$ ist $c^{-1}(cA_i-C_i)T(y)=A_iT(y)-T(E_iy)$, mit dem Bild $x_i\otimes y-x_0\otimes E_iy$. Für das Paar $+$ mit $a'=A$ ist $(1+c)^{-1}(cA_i-C_i)(B-T)(y)$, mit dem Bild $-(x_i\otimes y-x_0\otimes E_iy)$. Projektion modulo $x_0$ zeigt die Unabhängigkeit. Jede Kopie $S_a$ hat also Dimension $(n-1)s$. **Stimmt.**

**Verbesserung V1.** Der Bericht verlangt für den Kern von $Q_1$ modulo $M$ nur die $y$ mit $E_1y\in D_a$, weil dann die Kopie in sich übergeht. Das ist unnötig. $M$ enthält jeden Minor mal jedes Element von $B(Y)+T(Y)$, nicht nur die Kopie. Für das Paar $0$ und jedes $y\in D$ ist

$$
 A_1(C_i-cA_i)B(y)=(C_i-cA_i)B(E_1y)\in M ,
$$

gleich, ob $E_1y$ in $D$ liegt. Für die beiden anderen Paare geht es ebenso. Also $Q_1S_a\subset M$ und

$$
 \operatorname{rk}(Q_1:M\to F^r/M)\le\dim M-(n-1)s=\zeta .
$$

Der Term $(n-1)g$ in $L$ entfällt. Die Aussage des Berichts mit $L=\zeta+(n-1)g$ bleibt richtig.

### 3.4 §3: Träger und Inversion

**hergeleitet. Träger.** Auf einer Koordinate $j$ mit $\operatorname{rk}L_j=1$ ist $L_j(h)(x)=h(w_j)\xi_j(x)$. Jeder Minor verschwindet dort. Also liegt $M$ im Koordinatenraum $F^{T_2}$ der Rang-zwei-Koordinaten. Dort ist $(C_1-cA_1)_j$ bis auf $u_j^{-2}$ die Determinante der Matrix $(L_j(h)(x_k))_{h\in\{p,p'\},k\in\{0,1\}}$. Sie ist für generisches $x_0,x_1$ ungleich null, für alle endlich vielen $j$ zugleich. **Stimmt.** Auf den Rang-eins-Koordinaten ist $c$ beliebig. Das stört nicht, weil alle Ränge modulo $M$ nur Koordinaten in $T_2$ sehen.

**hergeleitet. Die Formel.** Mit $P=A_1$, $Q=C_1/c$, $S=(A_1+C_1)/(1+c)$ ist

$$
 S-P=\frac{C_1-cA_1}{1+c},\qquad Q-S=\frac{C_1-cA_1}{c(1+c)},\qquad c=(S-P)(Q-S)^{-1}\ \text{auf }T_2 .
$$

**Stimmt.** Die drei Regeln des Berichts stimmen ebenfalls: $k(J^{-1})=k(J)$, weil $J(M+J^{-1}M)=JM+M$. Aus $KM\subset M+X_K$ folgt $JKM\subset M+X_J+JX_K$, also $k(JK)\le k(J)+k(K)$. Ebenso $k(J-K)\le k(J)+k(K)$. Mit $k(P),k(Q),k(S)\le L$ sind $k(S-P),k(Q-S)\le2L$, also $k_c\le4L$ wie im Bericht.

**Verbesserung V2.** Man kommt mit drei statt vier Verlusten aus. Setze $M'=M\cap P^{-1}M\cap Q^{-1}M\cap S^{-1}M$. Dann ist $\dim M'\ge\dim M-k(P)-k(Q)-k(S)$. Für $m'\in M'$ liegen $(Q-S)m'$ und $(S-P)m'$ in $M$, und es gilt

$$
 c\,(Q-S)m'=(S-P)m'\in M .
$$

Weil $Q-S$ auf $T_2$ invertierbar ist, ist $m'\mapsto(Q-S)m'$ injektiv. Also enthält $M\cap c^{-1}M$ einen Raum der Dimension $\dim M'$, und

$$
 k_c\le k(P)+k(Q)+k(S)\le3\zeta .
$$

Die Rechnung bestätigt $k_c\le k(P)+k(Q)+k(S)$ und $k(P),k(Q),k(S)\le\zeta$ in allen Zuständen.

## 4. Prüfpunkt 3: Konstanten

**hergeleitet. Die Bilanz.** Es ist $t+\zeta=\dim N-2d+\dim M-(n-1)s=r-2d-(n-1)s$. Bei $n=4$ setze $d=m+l-\Delta$, $r=6m+e$ und $3s=3m-l-\tau-3\kappa$ aus (BUD) ein. Das gibt

$$
 t+\zeta=m+e-l+\tau+3\kappa+2\Delta=\lambda+\tau+3\kappa+2\Delta .
$$

**Stimmt.** Dabei ist $\lambda=\dim\ker W-\operatorname{rk}\Phi_z=(2m+e)-(m+l)=m+e-l$, wie im Bericht.

**hergeleitet. $t+\zeta\le\lambda+18e$.** Aus $\kappa\le\tau$ und $\tau+\kappa\le6e$ folgt $\kappa\le3e$, also $\tau+3\kappa\le12e$. Mit $\Delta\le3e$ ist $2\Delta\le6e$. **Stimmt.**

**hergeleitet. Die Konstanten des Berichts.** Aus (2) und $k_c\le4L=4\zeta+12g$:

$$
 b_2\le\Delta+2t+4\zeta+12g\le\Delta+4(t+\zeta)+12g\le3e+4\lambda+72e+72e=4\lambda+147e .
$$

Mit $2m\le31e+12b_2$ aus #1274 (6) folgt $2m\le48\lambda+(31+1764)e=48\lambda+1795e$. **4, 147, 48 und 1795 stimmen.** Aus $\lambda\le\alpha m$ folgt $e\ge(2-48\alpha)m/1795$, positiv genau für $\alpha<1/24$. **Stimmt.**

**hergeleitet. Mit V1 und V2.** Mit V1 allein entfällt $12g$: $b_2\le4\lambda+75e$ und $2m\le48\lambda+931e$. Mit V1 und V2 ist

$$
 b_2\le\Delta+2t+3\zeta\le\Delta+3(t+\zeta)=3\lambda+3\tau+9\kappa+7\Delta\le3\lambda+57e ,
$$

denn $3\tau+9\kappa\le36e$ unter $\kappa\le\tau$, $\tau+\kappa\le6e$, und $7\Delta\le21e$. Daraus $2m\le31e+36\lambda+684e=36\lambda+715e$. Eine lineare Lücke folgt dann schon für $\lambda\le\alpha m$ mit $\alpha<1/18$, nämlich $e\ge(2-36\alpha)m/715$.

**übernommen. Herkunft der Eingänge.** Gebraucht werden $\kappa\le\tau$, $\tau+\kappa\le6e$, $\Delta\le3e$, (BUD) für $3s$ und #1274 (6). Nach V1 wird $\operatorname{rk}G_1\le\tau+\kappa$ in dieser Kette nicht mehr gebraucht, wohl aber in #1274 (6) selbst.

- $\kappa\le\tau$ hat #1277 nachgerechnet (P4 dort).
- $\tau+\kappa\le6e$ folgt aus $\tau+2\delta\le6e$. Dessen Eingänge, Yangs Lemmata 10 und 11, liest #1288 als tragend, über jedem Körper und ohne Minimalität, nur ohne Nullsummanden.
- $\Delta\le3e$ folgt aus $\Delta\le\upsilon$ (SB, Moonshot 4210, gegengelesen in `opus-gegenlesung-ds.md`) und $\upsilon\le3e$, also $h\ge l$. Letzteres folgt aus $h-l\ge\tau/2+\delta$ (#1288). (SB) habe ich nicht nachgerechnet.
- #1274 (6) hat #1277 nachgerechnet.

Die offene Abhängigkeit, die #1277 für (6) nannte, ist durch #1288 geschlossen, soweit man #1288 folgt.

## 5. Prüfpunkt 4: Einordnung

**hergeleitet. Keine unbedingte Steigung.** Die Schranke sagt nur: Eine Folge mit $e=o(m)$ hat $\lambda\ge m/24-o(m)$ nach dem Bericht und $\lambda\ge m/18-o(m)$ mit V1 und V2. Für die Frage, ob die Steigung über sechs liegt, ist das eine Lokalisierung, wie die Schranke aus #1274. Anders als dort ist die Bedingung nicht zur Steigung gleichwertig. Aus $r\ge(6+\varepsilon)m$ folgt keine Schranke für $\lambda$ außer $\lambda\le m+e$. Die Bedingung $\lambda\le\alpha m$ ist also eine echte Strukturannahme. Sie ist hinreichend, nicht notwendig.

**hergeleitet. Was $\lambda$ misst.** Aus $\lambda=m+e-l$, $l=3\rho-\tau$ und $\rho=m-s-\kappa$ folgt die Identität

$$
 \lambda=3s-2m+e+\tau+3\kappa .
$$

Wegen $0\le\tau+3\kappa\le12e$ gilt $3s-2m+e\le\lambda\le3s-2m+13e$. Die Bedingung $\lambda\le\alpha m$ ist also bis auf $O(e)$ gleichwertig zu $s\le(2+\alpha)m/3$. (BUD) gibt umgekehrt $s\ge(2m-13e)/3$. Ein Gegenbeispiel zur Steigung bräuchte daher einen Rückkehrkern mit

$$
 s\ge\tfrac{49}{72}m-O(e)\ \ (\text{Bericht}),\qquad s\ge\tfrac{37}{54}m-O(e)\ \ (\text{mit V1, V2}),
$$

und nach #1274 zugleich $b_2\ge m/6-O(e)$. Diese Fassung über $s$ halte ich für nützlicher als die über $\lambda$. Sie schließt direkt an die Schichtrechnungen der Moonshot-Steigung §4 an.

**Rechnung. Familienprofile.** In der Familie bei $e=2$ (Restliste aus `opus-gegenlesung-familie-4m-programme/ausgabe.txt`, Profile $(\rho,l,h,\delta,s)$) gilt $\lambda=m+2-l$. Die Restprofile haben:

| m | Profile | λ | s |
|---:|---:|---|---|
| 11 | 32 | 0 bis 8 | 0 bis 7 |
| 12 | 19 | 0 bis 6 | 2 bis 7 |
| 13 | 8 | 0 bis 4 | 4 bis 7 |
| 14 | 4 | 0 bis 2 | 5 bis 7 |
| 15 | 1 | 0 | 7 |

Das letzte Profil $(8,17,21,0,7)$ hat $\lambda=0$, $\tau=7$, $\kappa=0$. Die Identität stimmt: $21-30+2+7=0$. Die Bedingung $\lambda\le\alpha m$ ist in diesen Lagen also meist erfüllt. Die Schranke ist dort aber leer, denn $2m\le36\lambda+715e$ verlangt bei $e=2$ nur $m\le715$. Nützlich wird sie erst bei $m>357{,}5\,e$ (Bericht: $m>897{,}5\,e$), und dann nur bei kleinem $\lambda$.

**Rechnung. Echte Zerlegungen.** In den 40 Zuständen mit $n=4$ aus §6 liegt $\lambda$ zwischen 0 und 4, bei der besten bekannten Länge $\langle4,2,4\rangle$ mit $r=26$ ist $\lambda=0$. Alle haben $s=0$ und $e\ge m/2$. Sie sagen nichts über den Bereich $e=o(m)$.

**übernommen (Quelle: Moonshot-Steigung §4.3, Bericht §5). Modelle.** Im lokalen Auswertungsmodell der Moonshot-Steigung ist $e=2l$ und $\lambda=m+l$, mit $l=O(m^{2/3})$ und $s=m-O(m^{2/3})$. Im abgeschnittenen Modell nach Fable gibt der Bericht $\lambda=m+o(m)$ an; das habe ich nicht nachgelesen. Beide Modelle liegen also weit außerhalb der Bedingung. Das passt zur Identität: Dort ist $s\approx m$. Die Schranke schließt diese Modelle nicht aus. Sie zeigt nur, dass jedes echte Gegenbeispiel in diesem Punkt den Modellen ähneln muss.

**hergeleitet. Folgerung.** Die Schranke trennt zwei Lagen. Bei kleinem $\lambda$, also kleinem Rückkehrkern, gibt es eine lineare Lücke. Bei großem Rückkehrkern greifen die Rückkehr- und Schichtargumente. Ob sich beide Seiten zu einer unbedingten Steigung zusammensetzen lassen, ist offen. Ich sehe in den gelesenen Texten keine Schranke, die $s\ge\tfrac{37}{54}m$ bei $e=o(m)$ ausschließt.

## 6. Rechnung

**Rechnung, kein Beweis.** Ein Block, etwa sechs Sekunden. Alle Ränge sind modulo $P=2^{31}-1$ an Zufallspunkten gerechnet, mit zwei Keimen, die dieselben Werte geben müssen. Das Programm steht im Anhang. Es benutzt die Hilfsfunktionen aus `schnitt.py` und `flipwalk.py` und übernimmt die Eingaben aus dem Programm von #1277.

**Eingaben.** Strassen und direkte Summen: $\langle2,2,m\rangle$ für $m=2,4,5$, $\langle4,2,2\rangle$, $\langle4,2,3\rangle$, $\langle4,2,4\rangle$. Aus dem Repo `verfahren/4x2x4-r26-s001.json`, die Lagen $\langle3,2,m\rangle$ von hk71 für $m=5,6$ und $\langle4,2,m\rangle=\text{hk71}\oplus\langle1,2,m\rangle$ für $m=5$ bis $8$. Auf jede Eingabe kamen 0, 1 oder 3 Störpaare und 60 Flips. Zusammen 65 Zustände: 15 mit $n=2$, 10 mit $n=3$, 40 mit $n=4$.

**Geprüft je Zustand.** Die Identitäten (1) in der Basis $x_i\otimes e_c$. Dass alle drei Paare Schnitte sind. $V_a\subset N$ und paarweise Disjunktheit, gleiches $d$ und gleiches $p$. $a_0V_a\subset R_a\subset R$. $b_2$ für $(0,\infty)$ und $(0,+)$ gleich. $t\ge0$, $\dim(R\cap V_\infty)\le t$, $\dim(R\cap N)\le d+2t$, $b_2\le\Delta+2t+k_c$. Die Kopien $S_a$: Dimension $(n-1)s$, Lage in $M$ und $Q_1S_a\subset M$ (V1). $k(Q_1)\le\zeta$ für alle drei Paare, $M\subset F^{T_2}$ und $k_c\le k(P)+k(Q)+k(S)\le3\zeta$ (V2). $t+\zeta=r-2d-(n-1)s$. Bei $n=4$ zusätzlich die Bilanz aus §4, beide Schranken des Berichts und beide verbesserten Schranken.

**Befund.** Alle 65 Zustände bestehen alle Prüfungen. $b_2>0$ kommt in 30 Zuständen vor, $k_c>0$ in 22, $d>0$ in 56. $s>0$ kommt nur bei $n=2$ (7 Zustände) und $n=3$ (1 Zustand) vor. In allen Zuständen war $\dim(R\cap V_\infty)=0$. Das würde (2) zu $\dim(R\cap N)\le d+t$ verschärfen. Ich habe dafür keinen Beweis und behaupte es nicht.

**Grenze der Rechnung.** Bei $n=4$ ist überall $s=0$. Dort ist $\zeta=\dim M$, und die Rückkehrkopien sind leer. Die Zustände liegen weit außerhalb von $e=o(m)$. Wie in V-Q2 und V-M3 festgehalten, sagen sie nichts über den Bereich, in dem die Aussage gebraucht wird.

## 7. Grenzen dieser Lesung

- Eine Sitzung, ein Modell. Gegengelesen habe ich §§1–4 des Berichts. §5 nur, soweit Prüfpunkt 4 ihn braucht, §6 nicht.
- (SB), also $\Delta\le\upsilon$, und (BUD) für $3s$ habe ich übernommen, nicht nachgerechnet. Fables Modell aus `fable-grundfragen.md` habe ich nicht gelesen.
- V1 und V2 sind meine Herleitungen. Sie sind so ungeprüft wie der Bericht.

## Anhang: Programm

Aufruf vom Wurzelverzeichnis des Repos: `python3 -I drei_schnitte_check.py`. Ausgabe je Zustand: `n m r e l lam d Delta t M zeta s g b2 kc kP kQ kS RN RVi supp rho tau kap | ok`. Dabei ist `RN` $=\dim(R\cap N)$, `RVi` $=\dim(R\cap V_\infty)$, `supp` die Zahl der Rang-zwei-Koordinaten. Letzte Zeile `ALL OK`.

```python
#!/usr/bin/env python3
"""Numerical sample (Opus cross-reading, outside the stages, unverified) for
codex-drei-schnitte-minoren.md §§1-4 (inner dimension 2). Ranks mod P at random points."""
import sys
import numpy as np
R_ = 'erkundung'                                   # run from the repository root
sys.path.insert(0, R_ + '/innere-dimension-drei-programme'); sys.path.insert(0, R_ + '/bruecke-programme')
from schnitt import P, modmat, rank, nullspace, load, orientations, brent_ok
from flipwalk import moves, flip, add_junk

def inv(a): return pow(int(a) % P, P - 2, P)
def rnd(rng, *s): return rng.integers(1, P, size=s, dtype=np.int64)
def mul(a, b): return modmat(a, b)
def hs(*ms): return np.hstack(ms) % P
def rk(M): return rank(M) if M.shape[1] else 0
def cap(Aa, Bb): return rk(Aa) + rk(Bb) - rk(hs(Aa, Bb))     # dim of intersection of column spaces
def perp(M):                                                  # orthogonal complement of col(M) in F^r
    return nullspace(M.T % P)
def matinv(X):
    n = X.shape[0]; A = np.hstack([X % P, np.eye(n, dtype=np.int64)])
    for c in range(n):
        piv = next(i for i in range(c, n) if A[i, c] % P)
        A[[c, piv]] = A[[piv, c]]; A[c] = A[c] * inv(A[c, c]) % P
        for i in range(n):
            if i != c and A[i, c]: A[i] = (A[i] - A[i, c] * A[c]) % P
    return A[:, n:]
def kmod(J, M):                     # rank of m -> J m mod M on M
    return rk(hs(M, J[:, None] * M % P)) - rk(M)

def analyse(n, m, u, v, w, seed):
    rng = np.random.default_rng(seed)
    r = u.shape[0]
    # generic dual bases: p,p' of inner dual, v' ,v of inner space with p(v)=p'(v')=0, p(v')=p'(v)=1
    Pm = rnd(rng, 2, 2)                                   # rows p, p'
    Vm = matinv(Pm)                                       # columns e1,e2 with Pm Vm = I : p(e1)=1,p(e2)=0,p'(e1)=0,p'(e2)=1
    p, pp = Pm[0], Pm[1]; vv, vp = Vm[:, 1], Vm[:, 0]     # v=e2 (p(v)=0,p'(v)=1), v'=e1 (p(v')=1,p'(v')=0)
    X = rnd(rng, n, n)                                    # generic basis x_0..x_{n-1} (columns)
    W = np.array([w[t].reshape(-1) for t in range(r)]).T % P
    La = np.array([mul(X.T, mul(u[t], p.reshape(2, 1)))[:, 0] for t in range(r)])
    Lb = np.array([mul(X.T, mul(u[t], pp.reshape(2, 1)))[:, 0] for t in range(r)])
    uu = La[:, 0] % P; assert all(uu != 0)
    ui = np.array([inv(x) for x in uu])
    A = [La[:, i] * ui % P for i in range(n)]; C = [Lb[:, i] * ui % P for i in range(n)]
    B = np.array([mul(vv.reshape(1, 2), v[t])[0] for t in range(r)]) % P
    T = np.array([mul(vp.reshape(1, 2), v[t])[0] for t in range(r)]) % P
    U = W * uu[None, :] % P
    Xi = matinv(X); Ux = mul(np.kron(Xi, np.eye(m, dtype=np.int64)), U)      # U in the basis x_i (x) e_c
    I_nm = np.eye(n * m, dtype=np.int64)
    def blk(vecs, Bm): return np.hstack([vec[:, None] * Bm % P for vec in vecs])   # columns x_i (x) e_c
    assert not mul(Ux, blk(A, B)).any() and not mul(Ux, blk(C, T)).any()
    assert np.array_equal(mul(Ux, blk(C, B)), I_nm) and np.array_equal(mul(Ux, blk(A, T)), I_nm)
    c = C[0]
    Hk = nullspace(U); Rr = U.T % P                       # H = ker U, R = row U (as columns)
    pairs = {'0': (A, B), 'inf': (C, T), '+': ([(A[i] + C[i]) % P for i in range(n)], (B - T) % P)}
    for key_, (a, b) in pairs.items():                    # each pair is a cut: U a_i b = 0
        assert not mul(Ux, blk(a, b)).any()
    V = {k_: perp(np.hstack([a_i[:, None] * Hk % P for a_i in a])) for k_, (a, b) in pairs.items()}
    d = {k_: V[k_].shape[1] for k_ in V}
    Mcols = []
    for i in range(n):
        for j in range(i + 1, n):
            mn = (A[i] * C[j] - A[j] * C[i]) % P
            Mcols.append(mn[:, None] * hs(B, T) % P)
    M = hs(*Mcols); N = perp(M); dM = rk(M); dN = N.shape[1]
    res = {}
    ok = True
    ok &= len(set(d.values())) == 1; dd = d['0']
    ok &= all(cap(V[k_], N) == dd for k_ in V)                                   # V_a in N
    ok &= cap(V['0'], V['inf']) == 0 and cap(V['0'], V['+']) == 0 and cap(V['inf'], V['+']) == 0
    Phi = {k_: blk(a, b) for k_, (a, b) in pairs.items()}                       # r x nm
    pr = {k_: rk(Phi[k_]) for k_ in Phi}; ok &= len(set(pr.values())) == 1; p_ = pr['0']
    a0 = {'0': np.ones(r, dtype=np.int64), 'inf': c, '+': (1 + c) % P}
    Ra = {k_: mul(Ux.T, Phi[k_].T % P) for k_ in Phi}                            # row(Phi_a U) as columns
    ok &= all(cap(a0[k_][:, None] * V[k_] % P, Ra[k_]) == dd for k_ in V)       # a_0 V_a in row(Phi_a U)
    ok &= all(cap(Ra[k_], Rr) == p_ for k_ in Ra)
    b2 = rk(np.vstack([Phi['0'], Phi['inf']]) % P) - p_
    b2plus = rk(np.vstack([Phi['0'], Phi['+']]) % P) - p_
    ok &= b2 == b2plus
    t = dN - 2 * dd; Delta = p_ - dd
    RN = cap(Rr, N); RVinf = cap(Rr, V['inf'])
    kc = kmod(c, M)
    ok &= t >= 0 and RVinf <= t and RN <= dd + 2 * t and b2 <= Delta + 2 * t + kc
    # section 3
    def ret(a, b):
        Q = [a[i] * inv_vec(a[0]) % P for i in range(n)]
        Mt = np.zeros(((n - 1) * r, m + (n - 1) * m), dtype=np.int64)
        for k_, i in enumerate(range(1, n)):
            Mt[k_ * r:(k_ + 1) * r, :m] = Q[i][:, None] * b % P
            Mt[k_ * r:(k_ + 1) * r, m + k_ * m:m + (k_ + 1) * m] = (-b) % P
        Nn = nullspace(Mt)
        return Q, Nn[:m], Nn[m:2 * m]
    sv = {}; kq = {}; g = {}
    for k_, (a, b) in pairs.items():
        Q, Dm, E1 = ret(a, b); s_ = Dm.shape[1]; sv[k_] = s_
        if s_:                                         # copies of D_a in M
            aprime = C if k_ != 'inf' else A
            cop = hs(*[(((a[0] * aprime[i] - a[i] * aprime[0]) % P)[:, None] * mul(b, Dm) % P) for i in range(1, n)])
            ok &= rk(cop) == (n - 1) * s_ and cap(cop, M) == (n - 1) * s_
            ok &= cap(Q[1][:, None] * cop % P, M) == (n - 1) * s_          # Q_1 maps the copies into M
            g[k_] = rk(hs(Dm, E1)) - s_
        else:
            g[k_] = 0
        kq[k_] = kmod(Q[1], M)
    ok &= len(set(sv.values())) == 1; s = sv['0']
    zeta = dM - (n - 1) * s
    ok &= all(kq[k_] <= zeta for k_ in kq)
    # support of rank-two coordinates and the inversion
    mn01 = (A[0] * C[1] - A[1] * C[0]) % P
    supp = mn01 != 0
    ok &= not M[~supp].any()                                                      # M lives on the rank-two support
    ok &= kc <= kq['0'] + kq['inf'] + kq['+'] <= 3 * zeta
    lam = 2 * m + (r - (n + 2) * m) - p_                                          # dim ker W - rk Phi
    e = r - (n + 2) * m; l = p_ - m
    ok &= t + zeta == r - 2 * dd - (n - 1) * s
    res = dict(n=n, m=m, r=r, e=e, l=l, lam=lam, d=dd, Delta=Delta, t=t, M=dM, zeta=zeta, s=s, g=g['0'],
               b2=b2, kc=kc, kP=kq['0'], kQ=kq['inf'], kS=kq['+'], RN=RN, RVi=RVinf, supp=int(supp.sum()))
    if n == 4:
        def Fr(x):
            Ax = mul(np.array(A).T, x.reshape(n, 1))[:, 0]
            return rk(hs(B, Ax[:, None] * B % P)) - m
        rho = max(Fr(rnd(rng, n)) for _ in range(3))
        tau = 3 * rho - l; kap = m - s - rho
        ok &= t + zeta == lam + tau + 3 * kap + 2 * Delta
        ok &= b2 <= Delta + 2 * t + 3 * zeta <= 3 * lam + 57 * e
        ok &= b2 <= 4 * lam + 147 * e and 2 * m <= 48 * lam + 1795 * e and 2 * m <= 36 * lam + 715 * e
        res.update(rho=rho, tau=tau, kap=kap)
    res['ok'] = bool(ok)
    return res

def inv_vec(x): return np.array([inv(y) for y in x], dtype=np.int64)

def strassen():
    U = [[[1,0],[0,1]],[[0,0],[1,1]],[[1,0],[0,0]],[[0,0],[0,1]],[[1,1],[0,0]],[[-1,0],[1,0]],[[0,1],[0,-1]]]
    V = [[[1,0],[0,1]],[[1,0],[0,0]],[[0,1],[0,-1]],[[-1,0],[1,0]],[[0,0],[0,1]],[[1,1],[0,0]],[[0,0],[1,1]]]
    Wc = [[[1,0],[0,1]],[[0,0],[1,-1]],[[0,1],[0,1]],[[1,0],[1,0]],[[-1,1],[0,0]],[[0,0],[0,1]],[[1,0],[0,0]]]
    return [np.array(x, dtype=np.int64) % P for x in (U, V, Wc)]

def naive(n, q, m):
    u, v, w = [], [], []
    for i in range(n):
        for j in range(q):
            for c in range(m):
                a = np.zeros((n, q), np.int64); a[i, j] = 1; b = np.zeros((q, m), np.int64); b[j, c] = 1
                o = np.zeros((n, m), np.int64); o[i, c] = 1; u.append(a); v.append(b); w.append(o)
    return [np.array(x) for x in (u, v, w)]

def dsum(f1, f2, axis):
    u1, v1, w1 = f1; u2, v2, w2 = f2
    n1, q, m1 = u1.shape[1], u1.shape[2], v1.shape[2]; n2, m2 = u2.shape[1], v2.shape[2]
    if axis == 'm':
        u = np.concatenate([u1, u2]); v = np.zeros((len(u), q, m1 + m2), np.int64); w = np.zeros((len(u), n1, m1 + m2), np.int64)
        v[:len(u1), :, :m1] = v1; v[len(u1):, :, m1:] = v2; w[:len(u1), :, :m1] = w1; w[len(u1):, :, m1:] = w2
    else:
        v = np.concatenate([v1, v2]); u = np.zeros((len(v), n1 + n2, q), np.int64); w = np.zeros((len(v), n1 + n2, m1), np.int64)
        u[:len(u1), :n1] = u1; u[len(u1):, n1:] = u2; w[:len(u1), :n1] = w1; w[len(u1):, n1:] = w2
    return [u % P, v % P, w % P]

if __name__ == '__main__':
    st = strassen(); assert brent_ok(2, 2, 2, *st)
    one = naive(2, 2, 1)
    cases = {}
    cases['<2,2,2> Strassen'] = (2, 2, st)
    cases['<2,2,4> 2S'] = (2, 4, dsum(st, st, 'm'))
    cases['<2,2,5> 2S+naiv'] = (2, 5, dsum(dsum(st, st, 'm'), one, 'm'))
    cases['<4,2,2> 2S'] = (4, 2, dsum(st, st, 'n'))
    s4 = dsum(st, st, 'm'); cases['<4,2,4> 4S'] = (4, 4, dsum(s4, s4, 'n'))
    n0, k0, m0, u0, v0, w0 = load('verfahren/4x2x4-r26-s001.json', 3)
    for o in orientations(n0, k0, m0, u0, v0, w0):
        if o[1] == 2 and o[0] == 4: cases['<4,2,4> s001'] = (4, 4, list(o[3:]))
    for fn in ['3x2x5-r25-hk71.json', '3x2x6-r30-hk71.json']:
        n0, k0, m0, u0, v0, w0 = load('verfahren/' + fn, 3)
        for o in orientations(n0, k0, m0, u0, v0, w0):
            if o[1] == 2 and o[0] == 3: cases['<3,2,%d> %s' % (o[2], fn[:-5])] = (3, o[2], list(o[3:]))
    for fn in ['3x2x5-r25-hk71.json', '3x2x6-r30-hk71.json', '3x2x7-r35-hk71.json', '3x2x8-r40-hk71.json']:
        n0, k0, m0, u0, v0, w0 = load('verfahren/' + fn, 3)
        for o in orientations(n0, k0, m0, u0, v0, w0):
            if o[1] == 2 and o[0] == 3:
                cases['<4,2,%d> %s+naiv' % (o[2], fn[:-5])] = (4, o[2], dsum(list(o[3:]), naive(1, 2, o[2]), 'n'))
    cases['<4,2,3> 2S+naiv'] = (4, 3, dsum(dsum(st, st, 'n'), naive(4, 2, 1), 'm'))
    keys = ['n','m','r','e','l','lam','d','Delta','t','M','zeta','s','g','b2','kc','kP','kQ','kS','RN','RVi','supp','rho','tau','kap']
    allok = True
    print('case junk walk | ' + ' '.join(keys) + ' | ok')
    for name, (n, m, f) in cases.items():
        for junk in [0, 1, 3]:
            for walk in range(2 if junk else 1):
                rng = np.random.default_rng(100 * junk + walk + 7)
                fac = add_junk([x.copy() for x in f], junk, rng)
                for _ in range(60):
                    mv = moves(fac)
                    if not mv: break
                    flip(fac, mv[int(rng.integers(len(mv)))], int(rng.choice([1, P - 1])))
                assert brent_ok(n, 2, m, *fac)
                rs = [analyse(n, m, *fac, sd) for sd in (1, 2)]
                same = all(rs[0][k] == rs[1][k] for k in rs[0] if k != 'rho')
                ok = rs[0]['ok'] and rs[1]['ok'] and same
                allok &= ok
                x = rs[0]
                print(name, junk, walk, '|', ' '.join(str(x.get(k, '-')) for k in keys), '|', 'ok' if ok else 'FAIL', flush=True)
    print('ALL OK' if allok else 'SOME FAIL')
```
