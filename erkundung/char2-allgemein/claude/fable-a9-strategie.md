> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 21:18
> - Batch: Auftrag claude:msgbatch_01Ji9ThrUfrsLhz71vnZjZks, abgegeben 10.12.2026, 20:20, fertig 10.12.2026, 20:27
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 87.427 · Ausgabe 79.122 (davon Denken 72.894)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,93 US-$ (Eingabe 87.427 × 4 $/M, Ausgabe inkl. Denken 79.122 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Strategieanalyse zum Interpolationskern

**übernommen (Quelle)** — Lesestand: nur `CLAUDE.md` und die beigefügten Dateien (Kerndossier, Pfadräume, Restliste, beide Fable-Berichte mit Gegenlesungen, Astra VQ3). Keine Rechnung, kein Lean, keine Suche. Alle Herleitungen unten sind Handskizzen und brauchen Gegenlesung.

## 1. Diagnose

**hergeleitet (Prosa)** — *(a) Alle Werkzeuge lokalisieren an einer Parameterstelle.* Budget, (GA)/(GB)/(DET), VQ2 und P3′ werten jeweils an einem β, einem H oder einer Geraden aus. Die Zählungen werden im Rest mit Gleichheit erfüllt (23 = 23, Schlupf 1 verbraucht). Nur (F12-pol) koppelt mehrere Stellen, und zwar in der Variablen x. In der Variablen n hat es bisher niemand getan.

**hergeleitet (Prosa)** — *(b) Die H wurden als Unbekannte behandelt, nicht als Punkte einer Faser.* E_n ist für jede Normale n definiert, die keinen Blockpunkt trifft. Auch E_n ∩ W ≠ 0 gilt für jedes n, schon wegen 3 + 6 > 8. VQ2 sagt also nur: Die vier n_H liegen in einer Faser der global definierten Abbildung n ↦ [G_L(n)/D_L(n)]_L, VN6 entsprechend in einer Faser von n ↦ E_n. Über Grad und Basisort dieser Abbildungen wurde nie argumentiert.

**hergeleitet (Prosa)** — *(c) Beide Rechenwerkzeuge sind für das Ziel blind.* Naive Parameterzählung auf der Karte „ein Dreifachpunkt, 15 Einerblöcke“ bei k Geraden H: 18 + 2k Parameter gegen 15(k−1) Gleichungen (5 für das gemeinsame J, 10 für P3), netto 33 − 13k. Das ergibt +7 für Paare, −6 für Tripel, −19 für vier.
- Ein Paarsatz „E_n ≠ E_m“ ist danach vermutlich falsch. Die Schwelle liegt bei drei.
- Unter VQ2-Kandidaten hat Rang null bei naiver Unabhängigkeit eine Trefferwahrscheinlichkeit um 16⁻³⁰. „Nie null in 126 Fällen“ trägt daher keine Information.
- Eine einparametrige symbolische Familie sieht nur Orte der Kodimension ≤ 1. Astras Ideal (1) sagt deshalb wenig über die ganze Karte.

**hergeleitet (Prosa)** — *(d) Die Daten enthalten ein unerklärtes Signal.* Eine zufällige 5×6-Matrix über GF(16) hat Rang 5 mit Wahrscheinlichkeit etwa 1 − 16⁻². Astra meldet aber 105-mal Rang 4 und 8-mal Rang 3. Die 30 Gleichungen aus P3′ sind also stark abhängig; die vier Räume haben typischerweise ein gemeinsames annullierendes Funktional. Diese Identität steht in keinem Bericht. Sie kann ein Artefakt der Stichprobenauswahl sein.

**hergeleitet (Prosa)** — *(e) Ungenutzte Struktur.*
- Charakteristik 2: a⊗b + b⊗a ist alternierend und hängt nur von a×b = n ab. Der mittlere Pfadvektor l_L ist damit rahmenunabhängig und kubisch in n_L (Ansatz 1).
- Frobenius: Über dem perfekten Abschluss ist jedes g ∈ G_P ein μ^[2] mit einer Geraden μ durch P. Für X = H∩H′ steht y = X^[2] auf ν_H und ν_H′ zugleich senkrecht (Ansatz 2).
- Die Unisolvenz der zehn Normalen wurde nur als „höchstens vier konkurrent“ benutzt, nie als Interpolationsaussage in höherem Grad.

## 2. Ansätze

### Ansatz 1 — Die kanonische Quartik κ und die Zehn-Punkte-Rangschranke

**hergeleitet (Prosa)** — Kernidee:
1. Sei ι(n) der symmetrische Tensor mit Nulldiagonale zu n (ι(a×b) = a⊗b + b⊗a). Setze τ(n) = ι(n)⊗n^[2] ∈ V, kubisch in n, und κ(n) = A_n τ(n), quartisch in n.
2. Wegen π₀A_n = π_n und n⌟ι(n) = 0 liegt κ(n) für jedes n in V∞.
3. Im Rahmen des Kernsatzes A ist l_L = λ_L τ(n_L) und A_{n_L} l_L = s_L k₁. Also liegt κ(n_L) in F·k₁ für alle zehn Ω-Geraden.
4. Für jedes φ ∈ V∞* mit φ(k₁) = 0 ist φ∘κ eine Quartik durch die zehn Normalen. Die Unisolvenz macht die zehn Bedingungen auch auf Quartiken unabhängig; dieser Raum hat Dimension 15 − 10 = 5.
5. Also gilt **dim span{κ(n)} ≤ 6**, obwohl V∞ Dimension 8 hat. Die Koeffizientenmatrix K (8×15) hängt nur von den Blockdaten ab, nicht von Rahmen, T, N oder den H.

In VN6 verschwindet κ an den sechs n_L von selbst. Die Forderung lautet dann rk K ≤ 6 statt des erwartbaren Rangs 8, und die vier n_H liegen in einer Faser der Quartikabbildung [κ]. Das ist ein Gradargument, das Charakteristik 2 und die Unisolvenz wesentlich benutzt.

**offen** — Erster Test, zwei Teile:
- *ChatGPT, eine halbe Seite:* Punkte 1–5 gegenlesen. Insbesondere prüfen, ob A_{n_L} l_L ∈ F·k₁ in den Gruppen B und C auch für Ausnahmegeraden gilt.
- *Astra, wenige Minuten:* κ(n) = B·D(n)·(RB)⁻¹R·τ(n) wie in P2 aufbauen. rk K berechnen
  - für die vier Blocksysteme aus Anhang A der ersten Gegenlesung und 1000 zufällige;
  - für die 126 GF(16)-Kandidaten, dazu den Rang der Matrix [κ(n_H)]_H (VQ3 verlangt 1, Raumgleichheit höchstens 3);
  - für 10⁶ zufällige Λ-Daten über GF(8) ohne H, als Histogramm.

**offen** — Abbruchkriterium: Haben schon beliebige Blocksysteme rk K ≤ 6, ist die Schranke leer. Der Ansatz trägt für VN6 auch dann nicht, wenn die VQ2-Kandidaten gehäuft rk K ≤ 6 mit proportionalen κ(n_H) zeigen.

**offen** — Reichweite: VN6 und Gruppe A direkt. B und C, soweit Punkt 3 dort gilt. Es wäre eine neue notwendige Bedingung an die Blockdaten im gesamten Zweig u_Ω = 7, ρ = 3.

### Ansatz 2 — Gale-/Cayley–Bacharach-Form (außerhalb des bisherigen Rahmens)

**hergeleitet (Prosa)** — Kernidee:
- V∞ ist der Raum der Gewichtssysteme g = (g_P ∈ G_P) mit Σ_P P⊗g_P = 0, also linearer Abhängigkeiten der 17 Tensoren P⊗g.
- Dann gilt: g ∈ E_n genau dann, wenn für jedes y mit n^[2](y) = 0 die skalaren Gewichte g_P(y)/n(P) alle Quadriken auf den Blockpunkten annullieren. Die H treten nur als Division der Gewichte durch n_H(P) auf.
- Paarfolge: Für X = H∩H′ und y = X^[2] annulliert μ_P = g_P(X^[2])/(n_H(P)·n_H′(P)) alle Kubiken durch X. Die Blockpunkte tragen also zusammen mit dem Knoten X eine Kubikabhängigkeit mit expliziten Gewichten.
- Geordnete Fassung: k(y)/n_H ist auf Quadriken die Auswertung an a_H, bis auf einen Skalar. Dasselbe Gewichtssystem liefert so Interpolationsformeln für vier Punkte auf vier Geraden. Teilen durch weitere Defektnormalen gibt eine Leiter in höheren Graden.
- Für Einerblöcke ist g_P(u^[2]) = γ_P·n_L(u)². An u = H∩L fallen die Markierungen von L aus dem Träger.

Homologisch ist V∞ der Sockel des Blockmoduls. Die Hilbertfunktion (3, 9, 17, 17, …) erzwingt nach meiner Rechnung die Betti-Zahlen: eine Quadrik (die Spur), zehn Kubiken, acht Quartik-Syzygien. Ob die zehn kubischen Erzeuger den zehn Ω-Geraden entsprechen, ist eine billige Nebenfrage.

**offen** — Erster Test (ChatGPT, eine Seite):
1. Die Gale-Form und die Paarfolge nachrechnen.
2. Kontrolle: Für g = j muss VQ2 als Residuensatz auf H herauskommen.
3. Für g = κ(n_H) die Bedingung „κ(n_H) ∈ E_{n_H′}“ ausschreiben. Sie ist explizit, weil A_n⁻¹κ(n) = τ(n) ist.
4. Prüfen, ob aus den sechs Knoten u = H∩L und den Knoten X eine Träger- oder Lagebedingung folgt, etwa Blockpunkte auf einer Kubik durch die Knoten.

**offen** — Abbruchkriterium: Nach einer Seite steht nur eine Umschrift von P3′ da, ohne Träger-, Grad- oder Lageaussage.

**offen** — Reichweite: Gruppe A vollständig als Sprache, denn es gehen nur die Blöcke und das gemeinsame (k, k₁, k₂) ein. Für B und C liefert die geordnete Fassung dieselben Gewichtsformeln. Ob sie dort etwas entscheidet, ist offen.

### Ansatz 3 — Kodimensionsleiter und verborgene Identität

**hergeleitet (Prosa)** — Kernidee: Rangschichten mit sichtbarer Häufigkeit messen statt nach Rang null zu suchen. Die Häufigkeit von „Rang ≤ r“ skaliert wie q^(−Kodimension). Zwei Körper geben die wahre Kodimension jeder Schicht und damit die erwartete Dimension des Rang-null-Orts im elfdimensionalen Normalenraum. Zugleich wird das gemeinsame Funktional aus Diagnose (d) ausgelesen. Lässt es sich intrinsisch beschreiben, schrumpft P3′ auf die wirklich unabhängigen Gleichungen. Der Test zeigt auch, ob die Raumgleichheit überhaupt leer sein kann oder ob erst VQ3 und die Operatoren schließen.

**offen** — Erster Test (Astra, vorhandenes Programm, unter 30 Minuten):
- 10⁷ Ziehungen über GF(16) und ein Lauf über GF(32).
- Je VQ2-Kandidat: Rang der 5×6-Differenzmatrix, die sechs Paarränge rk(F_i − F_j) und der Annullator von ΣE_{n_H} in V∞*.
- Den Annullator gegen einfache Kandidaten testen: Träger am Dreifachpunkt, Unabhängigkeit von den H, Annullation von κ(n) für alle n.
- Zusätzlich VQ2-Paare direkt erzeugen. Bei zwei H ist die Interpolation der G_L linear mit zwei freien Koeffizienten. Die Häufigkeit von rk(F_n − F_m) ≤ 1 mit q⁻⁴ vergleichen.

**offen** — Abbruchkriterium: Der Rangabfall verschwindet bei unverzerrter Stichprobe. Oder die Leiter ergibt Kodimension ≤ 11 für Rang null. Dann ist der Raumtest als Ausschlussziel ungeeignet, und nur VQ3 mit Operatoren bleibt.

**offen** — Reichweite: nur VN6. Das Verfahren ist auf andere Instanzen der Gruppe A übertragbar, nicht auf B und C.

### Ansatz 4 — Vollständige Elimination auf der Normalenkarte

**hergeleitet (Prosa)** — Kernidee: Auf Karten mit Markierungsrang 17 sind alle Daten rationale Funktionen der zehn Normalen. Drei lineare Gleichungen am Dreifachpunkt bestimmen ρ_H, und die Begleitmatrizen ersparen die Wurzeln (Astra). Das sind elf Parameter. Statt P3′ kommen die kleineren Systeme aus Ansatz 1 hinein: rk K ≤ 6 und die 2×2-Minoren von [κ(n_H)], gegebenenfalls die Reduktion aus Ansatz 3. Das Einheitsideal wird über wachsende Schnittdimension angegangen. Ein d-dimensionaler Schnitt erkennt Orte der Kodimension ≤ d. Erst d = 11 oder eine Kette aufeinander folgender Minoren gibt eine Aussage über die ganze Karte. Die übrigen Karten (Doppelpunkte, wiederholte Projektionsbilder, Markierungsrang unter 17) sind endlich viele und haben weniger Parameter, brauchen aber je eine eigene Parametrisierung.

**offen** — Erster Test (Astra, 30 Minuten): zufällige affine Schnitte der Dimension 2 und 3 über GF(2^k). Das Ideal aus VQ2-Interpolation und κ-Minoren aufstellen, nach den Zulässigkeitsdeterminanten saturieren, Gröbnerbasis rechnen. Laufzeit und Ergebnis je Dimension notieren.

**offen** — Abbruchkriterium: Schon d = 3 sprengt die Zeit; dann ist d = 11 ohne weitere Strukturreduktion aussichtslos. Oder es bleibt ein zulässiger Punkt übrig; der geht als Kandidat an den VQ3-/Operatortest.

**offen** — Reichweite: VN6 kartenweise. Für D_mark ≠ ∅ und e = 0, r ≤ 5 nur mit neuen Karten. Nicht B und C.

## 3. Reihenfolge

**hergeleitet (Prosa)** — Nach Ertrag je Aufwand:

1. **Ansatz 1 zuerst.** Die Herleitung passt auf eine halbe Seite, die Rechnung dauert Minuten. Der Ertrag wäre der breiteste: eine Bedingung allein an die Blockdaten, die A, B und C zugleich betrifft und VN6 auf sechs Geraden ohne H zurückführt. Das Abbruchkriterium entscheidet sofort.
2. **Ansatz 3 im selben Codex-Lauf.** Er benutzt das vorhandene Programm. Er klärt, ob die Raumgleichheit das richtige Ziel ist, wie viele H man braucht und welche Identität hinter dem Rangabfall steht. Ohne diese Auskunft ist jede weitere Rechnung zu VN6 ungezielt.
3. **Ansatz 2 danach, als Prosaauftrag.** Er ist der einzige mit Aussicht auf ein körperunabhängiges Lageargument und reicht als Sprache am weitesten. Sein Ertrag ist am wenigsten vorhersagbar. Mit den Ergebnissen aus 1 und 3 wird der Test konkreter.
4. **Ansatz 4 zuletzt.** Er ist der teuerste und lohnt erst, wenn 1 bis 3 das Gleichungssystem verkleinert haben. Er bleibt der einzige Weg zu einer Aussage über ganze Karten, falls kein Strukturargument entsteht.

**offen** — Keiner der vier Ansätze ist ausgeführt. Die Rangschranke in Ansatz 1 und die Gale-Form in Ansatz 2 sind ungeprüfte Handherleitungen. Die Parameterzählung 33 − 13k setzt Unabhängigkeit voraus, der Diagnose (d) gerade widerspricht.
