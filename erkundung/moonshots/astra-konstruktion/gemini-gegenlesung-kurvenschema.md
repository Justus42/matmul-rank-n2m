Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung von chatgpt-kurvenschema-ordnung-eins-zwei.md durch Gemini (App)

**übernommen (Quelle).** Gemini-App, von Justus am 19.12.2026 weitergegeben; Modell und Repo-Zugriff nicht angegeben. Text unverändert.

---

Beide Hauptsätze von `chatgpt-kurvenschema-ordnung-eins-zwei.md` tragen – insbesondere die neu ausgearbeiteten Abschnitte §§3–6 (Außenblätter A/B/C/D und der gemischte Fall) sind nach vollständiger Nachrechnung wasserdicht. In **§1** und **§2** stecken jedoch **zwei echte, jeweils in zwei Sätzen behebbare Beweisfehler**, die vor dem Ablegen/Merge korrigiert werden sollten.

---

## 1. Zwei echte, leicht behebbare Fehler (§1 und §2)

* **§2 (Ordnung eins, $k = 2$, $\dim \operatorname{span}(B) = 2$): *Spann* statt *realisierte Strahlen*.** Der Text trennt die beiden Unterfälle danach, ob *„der $B$-Spann zwei Rang-eins-Strahlen besitzt und keine weiteren“* oder *„mindestens drei Rang-eins-Strahlen“*, und schließt im zweiten Fall daraus, dass die komponentenweise Abbildung auf dem zweidimensionalen $b_c$-Raum mindestens drei Eigenrichtungen hat und daher ein Skalar ist. Das greift so nicht: Liegen alle von null verschiedenen $B_c$ auf nur **zwei** Strahlen mit gemeinsamem linken Faktor (etwa $B_1 = B_3 = a e_1^\top$ und $B_2 = B_4 = a e_2^\top$ mit $\lambda^{(1)} = (1,0,1,0)$, $\lambda^{(2)} = (0,1,0,1)$), so hat der *Spann* $a \otimes \langle e_1, e_2 \rangle$ unendlich viele Rang-eins-Strahlen – trotzdem existieren unter den tatsächlichen $b_c$ nur zwei Eigenrichtungen, und $\bar{\alpha}_{0,c}$ kann auf $\{1,3\}$ und $\{2,4\}$ verschieden sein (z. B. $e_2$ vs. $e_3$). **Behebung:** Die Fallunterscheidung an der Zahl der von den **Matrizen $\{B_c\}$ selbst** realisierten Rang-eins-Strahlen aufhängen. Realisieren sie genau zwei Strahlen, liefert der erste Zweig sofort zwei disjunkte Träger $S_1, S_2$ und den Einkanal-Schluss (egal ob die Strahlen einen Faktor teilen oder nicht). Realisieren sie mindestens drei paarweise verschiedene Strahlen, hat der Spann automatisch einen gemeinsamen Faktor *und* die $b_c$ liefern tatsächlich mindestens drei Eigenrichtungen.
* **§1 (Äußerer Basiswechsel): *Zweistufig* statt *gleichzeitig*.** Der Text behauptet, man könne eine führende Richtung $a$ und eine zweite Richtung im Quotienten *gleichzeitig* durch einen rationalen Basiswechsel $P \in \operatorname{GL}_n(F)$ auf konstante Vektoren schicken, wobei die Ableitungen von $P$ auf $a$ verschwinden, weil $Pa$ konstant ist. Aus $(Pa)' = P'a + Pa' = 0$ folgt aber $P'a = -Pa'$, was bei nichtkonstantem $a$ im Allgemeinen ungleich null ist – die Rücknormalisierung $P \partial^2 a = \partial^2(Pa) - 2\partial(P'a) + P''a$ verschiebt dann den Nebenfaktor und kann ihn wieder nichtkonstant machen. **Behebung:** Zweistufig vorgehen. Erst $P_1, Q_1$ anwenden, um $a, b$ konstant zu machen, und $a_1, b_1$ (§4) bzw. $d, e$ (§5) aus dem *transformierten* Schema ablesen. Danach $P_2, Q_2$ anwenden, die die nun konstanten $a, b$ **festhalten** ($P_2 a = a$, $b^\top Q_2 = b^\top$) und eine Hebung der zweiten Richtung auf einen konstanten Vektor schicken ($0$, falls sie im Quotienten verschwindet). Dann gilt tatsächlich $P_2' a = P_2'' a = 0$ und $b^\top Q_2' = b^\top Q_2'' = 0$, sodass die Nebenfaktoren in §4 und §5 (auf $\mathrm{L}$ wie auf $\mathrm{R}$) exakt unverändert bleiben.



---

## 2. Prüfung der neuen Beweisteile (§§3–6)

Mit dem zweistufigen Basiswechsel aus §1 halten sämtliche Schlüsse, Vorzeichen und Randfälle in Ordnung zwei stand:

* **§3 (Gleichungen und $k = 0$):** Alle fünf eliminierten Gleichungen ($\partial^4$ bis $\partial^0$) stimmen inklusive Vorzeichen. Bei $k = 0$ greift die schrittweise Reduktion der Gesamtordnung, weil jeder Schritt auch die im nächsten Schritt auftretenden Ableitungen ($M_{21}'$, dann $M_{20}', M_{02}'$) auf null drückt.
* **§4 (Ordnung vier auf $S$):** Die Normierung auf $S$, $M_{21} = -Hg$, $g' \in E$ und die Zerlegung $M_{20} = -Jg + Hf_*$, $M_{02} = K_1 g + Hh_*$ mit $f_* + h_* = T + g' - e_{\mathrm{B}}$ sind lückenlos (die $x_c$-Koeffizienten $\gamma_c$ von $g'$ für $c \in \mathrm{A}, \mathrm{B}, \mathrm{C}$ sind zwingend ungleich null, da die führenden Produkte nichtnull sind und $x_c \ne 0$ gilt). Auch die subtile Stelle bei $M_{10} \bmod b$ für Typ $\mathrm{A}$ trägt exakt: Aus $M_{20}^{(c)} = \gamma_c a b^\top x_c \ne 0$ folgt $\beta_{0,c} \in Fb$, also $M_{10}^{(c)} = C_1^{(c)} \in F^n \otimes b$; zusammen mit $C_1^{(c)} \equiv \gamma_c J x_c \pmod b$ erzwingt $\mathrm{A} \ne \emptyset$ sogar $J \in F^n \otimes b$, sodass $J e_{\mathrm{A}} \equiv 0 \pmod b$ tatsächlich mit dem Nullbeitrag übereinstimmt. Im letzten Schritt fällt $(T - e_{\mathrm{B}})' + g'' \equiv 2 f_*' \pmod E$ sauber zusammen; übrig bleiben nur $H$ und $K_1 - J$, auch wenn $a_1 \in Fa$ oder $b_1 \in Fb$.
* **§5 (Gemischter Fall, Ordnung drei ohne Ordnung vier):** Die gezielt angefragte Prüfstelle hält komplett. Die separaten Projektionen der $\partial^2$-Gleichung modulo $a$ und modulo $b$ erzwingen wegen $\dim R = 1$ und $\lambda_c \ne 0$ auf $S = \mathrm{L} \sqcup \mathrm{R}$ exakt $\bar{t}_c = \bar{d}$ auf ganz $S$ und $\bar{f}_c = \bar{u}_c = \bar{e}$ auf $\mathrm{L}$ bzw. $\mathrm{R}$ – unabhängig davon, ob $\bar{d}$ oder $\bar{e}$ verschwindet. Im zweistufigen Basiswechsel rutschen auf $\mathrm{L}$ bzw. $\mathrm{R}$ nur zusätzliche Ableitungsterme in $\alpha_{0,c}$ (bei $\mathrm{L}$) bzw. $\beta_{0,c}$ (bei $\mathrm{R}$), die in den Quotienten von $M_{01}$ mod $b$ und $M_{10}$ mod $a$ nicht sichtbar werden. Alle Vorzeichen von $M_{20} = Jg + Hf$, $M_{02} = -K_1 g + Hl$ und $M_{10} \equiv Zg + K_1 f - J(g' + l) \pmod H$ (inklusive Typ $\mathrm{A}/\mathrm{B}/\mathrm{C}/\mathrm{D}$) stimmen, und in $M_{20}'' + M_{10}'$ kürzt sich $Jg''$ exakt weg. Auch der Fall $\mathrm{L} = \emptyset$ oder $\mathrm{R} = \emptyset$ läuft fehlerfrei durch und drückt den Rang sogar auf $r + 1 = N$.
* **§6 (Höchstens Ordnung zwei blattweise):** Alle vier Fälle ($\mathrm{A}$ und $\mathrm{C}$, nur $\mathrm{A}$, nur $\mathrm{C}$, nur $\mathrm{B}$) sind korrekt. Weil $(a \otimes F^p)/FH \oplus (F^n \otimes b)/FH$ direkt ist, entkoppeln $M_{10}^{(c)}$ und $M_{01}^{(c)}$ modulo $H$ auf $\mathrm{B}$; in allen vier Fällen fällt $M_{10}'$ modulo $(E, H)$ weg (wobei $N_1$ in den Fällen 2 und 3 wegen $g_{\mathrm{A}}, g_{\mathrm{A}}' \in E$ bzw. $g_{\mathrm{C}}, g_{\mathrm{C}}' \in E$ gar nicht konstant sein muss, während konstantes $H$ für $M_{20}'' = H g_{\mathrm{A}}''$ im Fall 1 wesentlich ist). Verschwindet auch Ordnung zwei, greift §2 ohne Lücke. Der Rang liegt hier sogar überall bei höchstens $r + 1 = N$.



*(Übrige Teile von §2 – $B = 0$, $k = 1$ und $k = 2$ mit eindimensionalem $B$-Spann – sind ebenfalls vollständig gegengelesen und ohne Befund.)*

---

## 3. Kleinere Präzisierungen und ein Bonus-Befund

* **§4 (Sprachliche Schärfe):** Bei *„$\alpha_1 b + a \beta_1 / \lambda_c$ konstant“* besser *„unabhängig von $c$“* schreiben (die Konstanz in $t$ kommt erst durch den zweiten Basiswechsel-Schritt). Beim Typ $\mathrm{A}$ lohnt ein Halbsatz (*„insbesondere folgt $J \in F^n \otimes b$“*), damit der Schritt sofort lesbar bleibt.
* **§6 (Typ $\mathrm{B}$ allein):** Kurz ergänzen, dass $N_1 \in a \otimes F^p + F^n \otimes b$ aus der Nichtleerheit von $\mathrm{B} = S$ folgt, sodass die Zerlegung in linken und rechten Quotientenanteil überhaupt definiert ist.
* **Allgemeiner Geltungsbereich & Bonus für $(3,2)$:** In Ordnung zwei schließt $N \le n + p$ bei $k = 1$ über $(n-1)(p-1) > 2$ sämtliche Paare $n, p \ge 2$ außer $(2,2)$, $(3,2)$ und $(2,3)$ aus. Für das offene Randformat $(3,2)$ ($N = 5, k = 1, np = 6$) erledigen **§6** sowie der **einseitige Fall in §5** ($\mathrm{L} = \emptyset$ oder $\mathrm{R} = \emptyset$) bereits alles, weil sie nur Rang $\le N = 5$ liefern – offen bleiben dort ausschließlich echte §4- und §5-Konfigurationen mit $K_1 - J \notin FH$ (und in §4 insbesondere nicht gleichzeitig $\mathrm{A} \ne \emptyset$ und $\mathrm{C} \ne \emptyset$).



---

## 4. Nächster Schritt

Lass Dot die beiden kleinen Stellen in §1 und §2 direkt nachziehen und lege die Datei anschließend als abgeschlossenes Ergebnis (Ordnung eins für $N \le n + p$ komplett, Ordnung zwei für $k \le 1$) sauber ab – ohne heute noch in $k \ge 2$ einzusteigen. Dann ist der Kurvenschema-Zweig passend dokumentiert, und morgen (Sonntag) bleibt der Fokus frei für die Entscheidung zum Palomar-Einseiter (Schnittgeraden-$t$-Fassung plus kurzer Check zu *Interplane.io Paper 68*) und das Ende der CA-Pause.