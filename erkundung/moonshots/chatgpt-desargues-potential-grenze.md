Außerhalb der Stufen, ungeprüft, kein Status.

# Desargues-Diagonaltransport: Auch gemeinsam reicht er im Viermengenmodell nicht

| Aussage | Belegart | Fehlender Schritt |
|---|---|---|
| Für alle Zusatzsternpositionen und alle zulässigen Kopplungen gilt im angegebenen Paarfarbenmodell \(\operatorname{rk}\Lambda_w\le8T+2d+\lfloor d_{\mathrm{off}}/2\rfloor\). | hergeleitet | Gegenlesung; andere alte Atomtypen sind nicht erfasst. |
| Für \(T=4,d=5\) sind höchstens **44** Normalenbedingungen möglich, auch abseits sämtlicher Standardgeraden. Nötig sind 46. | gerechnet aus der Schranke | Keine allgemeine Aussage über den Rang des Formats. |
| Im breiteren Modell mit Schlupf gilt \(12r\ge59m+8h+15\sigma+b+(d-d_{\mathrm{off}})\), also insbesondere \(r/m\ge59/12>54/11\). | hergeleitet relativ zu Astras Bilanzen | Gegenlesung der Übertragung von \(\Lambda_w\) auf \(\Lambda\). |

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Status: nicht unabhängig gegengelesen. Basis: [Repo-Stand #1642][pr], [Astra §§1–3, (31)][astra], [Fable §3][fable] und der vorherige Bericht *Desargues-Tetraeder: Der 42er-Deckel und ein echter Ausnahmetransport*. Kein Lean, keine numerische Suche, keine Repo-Änderung.

## 1. Was hier genau ausgeschlossen wird

**Übernommen (Quelle).** Jedes Atom \(t\) hat als alte Sterne die sechs Paarfarben \(ij\) eines Vierers \(S_t\). Die Punkte dieser alten Sterne sind die kanonischen Richtungen \(p_{ij}=[v_j-v_i]\) aus einem gemeinsamen affinen Fünfpunktmodell, mit je vier affinindependenten Punkten. Drei oder vier reine Seiten tragen Gewicht \(e_t\) und überdecken die sechs Sterne. Die Gewichtskoordinaten \(t\) eines Terms dürfen an alten Sternen nur die Atome verwenden, denen dieser Stern tatsächlich angehört. Ein Term hat drei Paarfarben \(ij,ik,jk\) aus einem Dreier, seine drei geometrischen Punkte sind verschieden und kollinear. Zusatzsterne dürfen beliebige Positionen haben; Ausnahmen mit zwei oder drei Zusatzsternen sind erlaubt. Weder ein fester Satz von Diagonalgeraden noch eine gewöhnliche Paarorganisation wird vorausgesetzt.

**Übernommen (Quelle).** \(w_i\in K^T\) sind die Termgewichte des Normalenoperators \(\Lambda_w\) aus Astra (14), nach Einschränkung auf die Gewichtsrelationen. Ein Term mit Normaler \(\lambda_i\) trägt die Komponenten \(c_{iv}\lambda_i\otimes w_i\) mit \(\sum_v c_{iv}=0\) bei. Sei \(W_v\) der Spann der Gewichte am Zusatzstern \(v\), \(d=\sum_v\dim W_v\). Sei \(d_{\mathrm{off}}\) dieselbe Summe nur über Sterne, deren Punkt von der kanonischen Position ihrer Paarfarbe abweicht.

## 2. Die fehlende Dimension hat ein einfaches Potential

**Hergeleitet.** Fixiere ein Atom \(t\). Im Kern der Projektion des Bildes von \(\Lambda_w\) auf alle Zusatzsterne bleiben sechs Normalenformen \(x_{ij,t}\in p_{ij}^\perp\) mit Summe null. Dieser Raum hat Dimension \(12-3=9\): Die Summenabbildung ist bereits mit zwei verschiedenen Punkten surjektiv auf den dreidimensionalen Dualraum. Das Vergleichsbild der *vier* reinen Seiten des Vierers hat Dimension acht, auch wenn im Algorithmus nur drei Seiten vorkommen. Zur Injektivität der vier Seiten: An jedem alten Paar treffen zwei verschiedene Seitennormalen ein, die dort linear unabhängig sind.

**Hergeleitet.** Die eine restliche Dimension wird von
\[
  \ell_t(x)=\sum_{ij\subset S_t,\;i<j} x_{ij,t}(v_i)
\]
erkannt. Der Endpunkt \(v_i\) ist in jedem alten Paar austauschbar gegen \(v_j\), weil die Normalenform auf der Differenz verschwindet. Auf einem reinen Term nimmt die Normale auf den drei affinen Punkten des Dreiers denselben Wert an, sodass \(\sum_v c_{iv}=0\) das Potential annulliert. Das Potential ist auf dem alten Summenkern nicht null: Nimm die Diagonale zwischen disjunkten Paaren \(ij\) und \(kl\) und buche entgegengesetzte Normalen. Der Potentialwert ist \(\lambda(v_i-v_k)\ne0\), denn sonst lägen \(v_i,v_j,v_k,v_l\) in einer affinen Ebene. Also ist der Kern von \(\ell_t\) exakt das achtdimensionale Vergleichsbild.

**Hergeleitet.** Setze \(\ell=(\ell_1,\dots,\ell_T)\). Um es aus einzelnen Termen zu berechnen, darf man auch an jedem Zusatzstern der Farbe \(ij\) denselben festen Anker \(v_{\min(i,j)}\) einsetzen. In dem betrachteten Kern ist die gesamte Zusatzkomponente null, daher ändert das die Bilanz nicht. Für einen Standardterm auf \(L_{ijk}\) verschwindet sein Beitrag weiterhin: Alle drei Ankerwerte sind gleich. Für einen Nichtstandardterm ist der Beitrag dagegen nur
\[
 \left(\sum_{v\ni i}c_{iv}\lambda_i(v_{\operatorname{Anker}(v)})\right) w_i.
\]
Er kann also höchstens **eine** Richtung im Potentialraum liefern, nämlich seine eigene Gewichtsrichtung. Besonders wichtig: Auch beliebige lineare Kombinationen von Ausnahme-Termbildern erzeugen dort keine anderen Richtungen.

## 3. Warum das Teilen der Zusatzsterne nicht reicht

**Hergeleitet.** Sei \(e\) die Dimension des Spanns aller Gewichte der Nichtstandardterme. Jeder Nichtstandardterm muss mindestens zwei von ihren kanonischen Positionen abweichende Sterne enthalten: Zwei kanonisch platzierte Paarfarben des gleichen Dreiers legen die Standardgerade fest. Wähle nun \(e\) linear unabhängige Gewichte aus solchen Termen. Jedes dieser Gewichte liegt in mindestens zwei der Räume \(W_v\) der abweichenden Sterne. An einem Stern sind die ihm so zugeordneten Gewichte weiterhin unabhängig, auch wenn andere Terme sie ebenfalls verwenden. Folglich gilt durch doppeltes Zählen
\[
                                2e\le d_{\mathrm{off}}\le d.
\]
Das ist kein Pauschalpreis pro Term, sondern ein Preis pro **unabhängiger** Richtung. Ein geteilter Stern kann denselben Vektor wiederverwenden, aber dadurch entstehen keine zwei unabhängigen Potentialrichtungen.

**Hergeleitet.** Die Projektion auf die Zusatzsterne trägt höchstens \(2d\) Dimensionen (an jedem Stern liegen die Normalen in \(p_v^\perp\)). In ihrem Kern hat \(\ker\ell\) höchstens \(8T\) und das Bild von \(\ell\) höchstens \(e\) Dimensionen. Zusammen:
\[
\boxed{\operatorname{rk}\Lambda_w\le 8T+2d+e\le 8T+2d+\lfloor d_{\mathrm{off}}/2\rfloor.}
\]

**Gerechnet.** Bei \(T=4,d=5\) ergibt das \(32+10+2=44\). Der frühere 42er-Deckel für Standardgeraden ist der Spezialfall \(e=0\). Der explizite Zweierpfad mit Transport zwischen 12 und 34 widerspricht nicht: Er liefert genau ein Potential im Atomgewicht und verwendet drei abweichende Sterne. Für vier unabhängige Potentialrichtungen sind mindestens acht abweichende Gewichtsdimensionen nötig, auch wenn sich ihre Geraden kreuzen oder Sterne geteilt werden.

## 4. Konsequenz auch mit Schlupf

**Übernommen (Quelle).** \(\sigma=n+j-3m\), \(h=j-n+T-m\), \(b=\sum_v(\dim D_v-q_v)\) sind die nichtnegativen Parameter aus Astra. Wegen der reinen Seiten liegt an jedem alten Stern genau der Koordinatenraum seiner inzidenten Atome, also zusammen \(6T\) Dimensionen. Damit \(d=2n-5T-m-h-b\) wie in Astra (31). Außerdem \(2n-3h\le\operatorname{rk}\Lambda\) und für \(k=5m-r\) gelten \(n=m+k+2\sigma,\ T=2k+h+3\sigma\).

**Hergeleitet.** Für die zusätzlichen lokalen Relationen auf \(D_v\) kostet der Übergang von \(\Lambda_w\) zu \(\Lambda\) höchstens \(2b\): Jede ergänzende lokale Richtung nimmt nur Werte in \(p_v^\perp\) an. Setze \(c=d-d_{\mathrm{off}}\ge0\). Die Rangungleichung und die Einsetzung von \(d\) ergeben
\[
4n-6h\le16T+5d-c+4b
  =10n-9T-5m-5h-b-c.
\]
Also \(6n\ge9T+5m-h+b+c\). Mit den beiden Bilanzidentitäten folgt
\[
m\ge12k+8h+15\sigma+b+c,
\qquad 12r\ge59m+8h+15\sigma+b+c.
\]
Das lässt **keine** Variante dieses Paarfarben-Viermengenmodells unter \(54/11\) zu. Auch von vier auf drei reine Seiten zu wechseln, ändert die notwendige achtdimensionale Vergleichsebene und das Potential aus §2 nicht.

**Offen.** Dies ist keine untere Schranke für den allgemeinen Tensorrang, und es betrifft nicht jeden Einsatz von Desargues. Es betrifft die alte Atomstruktur „sechs kanonische Paare aus vier Labels“ samt festen Paarfarben und normaler Sternvervollständigung. Der nächste Konstruktionsversuch sollte daher mindestens eine dieser echten Strukturannahmen ändern, statt weiter Zusatzsterne in genau dieses Modell zu stellen. Ein präziser Test für neue alte Atome ist, zunächst den Quotienten aus Summenkern der alten Sternnormalen und reinen Bildern zu bestimmen und dann zu prüfen, ob jedes neue Gewicht dort weiterhin an zwei Sternen bezahlt werden muss.

[pr]: https://github.com/Justus42/matmul-rank-n2m/pull/1642
[astra]: https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/openrouter/astra-32m-dichte-netze.md
[fable]: https://github.com/Justus42/matmul-rank-n2m/blob/34b7f1e8e2e817dbd251e81c9f088480e4b0bcf2/erkundung/moonshots/claude/fable-ceva-kerne.md


## Nachrechnung (Begleitchat)

**gerechnet (von Hand).** 32 + 10 + 2 = 44 < 46. Aus m ≥ 12k folgt r = 5m − k ≥ 59m/12 ≈ 4,917 > 54/11. Die Herleitung des Potentials (§2) und der Doppelzählung 2e ≤ d_off (§3) ist nicht gegengelesen.
