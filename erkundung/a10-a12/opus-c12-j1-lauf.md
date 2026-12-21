Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂, Lücke bei j = 1: Punktsumme an der Quelle und Lauf mit der begründeten Schranke

**Autor:** Claude Code (Opus, Effort medium). **Auftrag:** [auftrag-opus-c12-j1-lauf.md](auftrag-opus-c12-j1-lauf.md), Auftragsnummer `opus-c12-j1-lauf`. **Lesestand:** `5c52ce6` (erster Commit auf `main` mit der Auftragsdatei); gearbeitet auf `b7a0293`, das unter `erkundung/a10-a12/` mit `5c52ce6` übereinstimmt.

**Belegarten.** *übernommen*: aus der genannten Datei. *hergeleitet*: eigenes Argument in diesem Bericht. *nachgerechnet*: eigener Lauf, Programme und Ausgaben in [`opus-c12-j1-lauf/`](opus-c12-j1-lauf/). Eine Kennzeichnung gilt bis zur nächsten.

Gelesen: `CLAUDE.md`, `PROTOKOLL.md` (Abschnitte 1, 4 bis 6, 11), `STATUS.md` und `LOG.md` (Kopf und letzte Einträge), `versuche/` (Liste der C₁₂-Einträge), Dots `chatgpt-c12-singulaere-projektion.md` mit Anhang, Heliums `antigravity-gegenlesung-c12-singulaer.md` (Teil 1 Punkte 2 und 3, Teil 2 Punkt 1), Fables `fable-c12-neuer-ansatz.md` §2 und `fable-beweisarchitektur.md` §3 (Lemma S, S1, S2). Dots Dateien sind unverändert.

## Ergebnis

| Frage | Antwort | Belegart |
|---|---|---|
| Begründete Punktsumme bei j = 1 | Σ_P (5 − h + dim D_P) ≥ 21 − k mit k ≤ 3, also **≥ 18**. Fables (B4) liefert keine stärkere Schranke. Heliums Befund trifft zu. | hergeleitet |
| Decken Dots drei Achtdimensionalräume auch Summe 18 und 19? | Ja. | hergeleitet |
| Zusätzliche Bahnen | 1 110: (h, Summe) = (3, 19): 201, (4, 18): 575, (4, 19): 315, (5, 18): 19 | nachgerechnet |
| „linear“ in den zusätzlichen Bahnen | **0** in beiden Gradfällen | nachgerechnet |

Damit fällt der Fünferfall bei a₀ = 4 (j = 1) auch unter der begründeten Schranke ≥ 18 im projizierten Test, unter denselben übernommenen Struktureingängen wie bei Dot §2. Die Lücke 1 aus Heliums Gegenlesung ist im Sinn des Auftrags geschlossen. Das Ergebnis ist eine Rechnung in Dots unverändertem Testrahmen. Ob dieser Rahmen selbst trägt, prüft dieser Bericht nicht (Helium, Punkt 3: trägt innerhalb der Schranke). Der Fall j = 0 (`search.cpp`, Schranke ≥ 21) ist nicht berührt.

## 1. Die Punktsumme bei j = 1 an der Quelle

**Übernommen** (Fable, `fable-c12-neuer-ansatz.md` §2):

- (B1), (B2): B = B₁ ⊕ B₂ ⊕ B₃, dim B = 21, B_c = ⊕_P P ⊗ W_{P,c}.
- (B4): Für U′ ⊆ X mit dim U′ = j ≥ 1 gilt Σ_c dim(B_c ∩ F₂³ ⊗ U′) ≤ 2j − 1. Für j = 1: Zu jedem w ≠ 0 gibt es höchstens ein Paar (P, c) mit w ∈ W_{P,c}.
- (B4) ist Lemma S aus `fable-beweisarchitektur.md` §3 mit R_{F₂}(⟨3,2,12 − j⟩) = 5(12 − j). Die Aussage betrifft die **einzelnen Farbräume** B_c, nicht ihre Summe.

**Übernommen** (Dot §2): Ξ(W_P) liegt in P ⊗ Λ_P mit dim Λ_P = 5 − h + dim D_P. Der Test verlangt Σ_P dim Λ_P ≥ Σ_P dim Ξ(W_P), mit W_P = W_{P,1} + W_{P,2} + W_{P,3}.

**Hergeleitet.**

1. W_P = W_{P,1} ⊕ W_{P,2} ⊕ W_{P,3} ist direkt, weil B = ⊕_c B_c direkt ist. Also Σ_P dim W_P = 21.
2. Bei j = 1 ist ker Ξ = ⟨x₀⟩. Daher dim Ξ(W_P) = dim W_P − [x₀ ∈ W_P] und Σ_P dim Ξ(W_P) = 21 − k mit k = #{P : x₀ ∈ W_P}.
3. **k ≤ 3.** Liegt x₀ in W_P für P aus einer Menge S, so liegen die P ⊗ x₀ (P ∈ S) in den direkten Summanden P ⊗ W_P von B. Eine lineare Abhängigkeit unter den Punkten aus S ergäbe eine verschwindende Summe nichtnuller Elemente verschiedener Summanden. Also ist S linear unabhängig in F₂³ und k ≤ 3. (Das ist Heliums Argument.)
4. **(B4) erzwingt nicht k ≤ 1.** (B4) mit j = 1 zählt nur Paare (P, c) mit x₀ ∈ W_{P,c}. Liegt x₀ in W_P als Summe x₀ = w_{P,1} + w_{P,2} (+ w_{P,3}) mit mindestens zwei nichtnullen Anteilen, so liegt P ⊗ x₀ in B, aber in keinem B_c. Dots Satz „ein rechter Nichtnullwert darf in höchstens einem W_{P,c} vorkommen“ bindet diesen Fall nicht.
5. Auch (B4) mit größerem U′ schließt k = 2, 3 nicht allgemein aus. Sei N die Zahl der nichtnullen Anteile w_{P,c} über die k Punkte und U′ ihr Spann. Die P ⊗ w_{P,c} sind unabhängig und liegen in den B_c ∩ F₂³ ⊗ U′, also N ≤ 2 dim U′ − 1. Wegen der k − 1 Relationen Σ_c w_{P,c} = Σ_c w_{P′,c} ist dim U′ ≤ N − k + 1. Mit (B4) für j = 1 ist N ≥ 2k − 1. Für k = 3, N = 5, dim U′ = 3 sind alle diese Bedingungen erfüllt. Ein Ausschluss bräuchte zusätzliche Information (etwa Heliums Zusatzschranke über V ⊗ C, Teil 2 Punkt 1). Sie wird hier nicht verwendet, weil der Auftrag die Logik sonst unverändert lässt.
6. Also ist bei j = 1 nur Σ_P (5 − h + dim D_P) ≥ 18 begründet, nicht ≥ 20.

**Hergeleitet (Abdeckung).** Es ist dim D_P = h − rk_P mit rk_P dem Rang von m ↦ mP auf D. Damit gilt Σ_P (5 − h + dim D_P) = 35 − Σ_P rk_P, und aus ≥ 18 folgt Σ_P rk_P ≤ 17. Hätte höchstens ein Punkt rk_P ≤ 2, so wäre Σ_P rk_P ≥ 6 · 3 = 18. Also haben mindestens zwei Punkte Bildrang ≤ 2. Dots Reduktion auf die drei Achtdimensionalräume (Muster `pat` 0, 1, 2) bleibt gültig, ebenso h ≥ 2. Helium kommt zum selben Schluss (Punkt 3, Hinweis).

## 2. Der Lauf

**Programm.** [`opus-c12-j1-lauf/search4orb-j1.cpp`](opus-c12-j1-lauf/search4orb-j1.cpp) ist Dots `search4orb.cpp` mit genau einer geänderten Zeile ([`search4orb-j1.diff`](opus-c12-j1-lauf/search4orb-j1.diff)):

```diff
@@ -138,7 +138,7 @@
    }
    sum+=D.n+5-h;
  }
- if(sum<20||X.n!=3*h-4)return;
+ if(sum<18||X.n!=3*h-4)return;
  int mat[5]={};for(int i=0;i<h;i++)mat[i]=M[1<<i];
  if(!seen4.insert(canon4(mat,h)).second)return;
  for(const auto& mp:group4)for(int c=0;c<4;c++){
```

Zur Aufschlüsselung dienen zwei Varianten, die nur dieselbe Zeile weiter einschränken: [`search4orb-j1-nur18-19.cpp`](opus-c12-j1-lauf/search4orb-j1-nur18-19.cpp) (nur Summe 18 und 19, [`nur18-19.diff`](opus-c12-j1-lauf/nur18-19.diff)) und [`search4orb-j1-klasse.cpp`](opus-c12-j1-lauf/search4orb-j1-klasse.cpp) (nur ein Paar (h, Summe), zur Übersetzungszeit gesetzt, [`klasse.diff`](opus-c12-j1-lauf/klasse.diff)).

**Hergeleitet.** Die Filter Summe und h sind unter der Bahnenoperation invariant (Helium, Punkt 3, übernommen für sum und X.n; h ist die Dimension). Jede Bahn wird deshalb in allen Varianten am selben ersten Vertreter getestet. Die Zählungen der Varianten müssen sich addieren. Sie tun es (unten).

**Nachgerechnet.** [`run.sh`](opus-c12-j1-lauf/run.sh) übersetzt und startet alles, g++ 13.3.0, `-O3`, ein Kern, zusammen gut eine Minute. Der volle Lauf mit Schranke 18 dauert etwa 21 Sekunden. Ein Rechenblock reicht, die Abbruchregel greift nicht.

- Dots Originallauf, unverändert übersetzt, gibt eine Ausgabe, die mit seiner `search4.txt` byte-gleich ist (`cmp` in `run.sh`; die Wiederholung liegt als `ausgabe-dot-wiederholt.txt` bei).
- Zählmodus mit Schranke 18 ([`ausgabe-j1-zaehlmodus.txt`](opus-c12-j1-lauf/ausgabe-j1-zaehlmodus.txt)): 2 413 Bahnen gegen 1 303 bei Dot, also 1 110 zusätzliche. Nach (h, Summe): (3, 19) 201, (4, 18) 575, (4, 19) 315, (5, 18) 19. Das stimmt mit Heliums Tabelle überein.

**Nachgerechnet. Zusätzliche Bahnen (Summe 18 und 19), Zählungen wie in Dots Tabelle.** Spalten: Koeffiziententupel = `regular`, mit Signaturebene = `trials`, nach Rang = `rank`, linear = `compatible`. Grad 0 ist `e 0`, Grad 1 ist `e 1`.

| (h, Summe) | Bahnen | Grad | Koeffiziententupel | mit Signaturebene | nach Rang | linear |
|---|---:|---:|---:|---:|---:|---:|
| (3, 19) | 201 | 0 | 83.693 | 585.851 | 0 | **0** |
| | | 1 | 7.779 | 4.846.317 | 0 | **0** |
| (4, 18) | 575 | 0 | 1.868.844 | 13.081.908 | 2.330 | **0** |
| | | 1 | 89.424 | 55.711.152 | 0 | **0** |
| (4, 19) | 315 | 0 | 701.105 | 4.907.735 | 2.495 | **0** |
| | | 1 | 33.021 | 20.572.083 | 42 | **0** |
| (5, 18) | 19 | 0 | 486.080 | 3.402.560 | 27.264 | **0** |
| | | 1 | 11.376 | 7.087.248 | 0 | **0** |
| **zusammen** | **1.110** | 0 | 3.139.722 | 21.978.054 | 32.089 | **0** |
| | | 1 | 141.600 | 88.216.800 | 42 | **0** |

Die Zeile (5, 18) stimmt in allen Zahlen mit Heliums Stichprobe überein. Die Zeile „zusammen“ ist die Ausgabe von `search4orb-j1-nur18-19.cpp` ([`ausgabe-j1-zusatz.txt`](opus-c12-j1-lauf/ausgabe-j1-zusatz.txt)) und gleich der Summe der vier Klassen.

**Nachgerechnet. Gesamtlauf a₀ = 4 mit Schranke 18** ([`ausgabe-j1-voll.txt`](opus-c12-j1-lauf/ausgabe-j1-voll.txt)), zum Vergleich mit Dots Zeilen:

| Lauf | Grad | Koeffiziententupel | mit Signaturebene | nach Rang | linear |
|---|---:|---:|---:|---:|---:|
| Dot, Summe ≥ 20 | 0 | 349.205 | 2.444.435 | 468 | 0 |
| | 1 | 33.933 | 21.140.259 | 2.208 | 0 |
| neu, Summe ≥ 18 | 0 | 3.488.927 | 24.422.489 | 32.557 | **0** |
| | 1 | 175.533 | 109.357.059 | 2.250 | **0** |

Die Differenz „neu − Dot“ ist in jeder Spalte gleich der Zeile „zusammen“ oben. In keiner Ausgabe steht eine Zeile `survivor`.

## 3. Folgerung und Grenzen

**Hergeleitet aus den Zählungen.** „Linear“ bleibt in allen 1 110 zusätzlichen Bahnen und in beiden Gradfällen null. Nach dem Auftrag ist die Lücke 1 damit geschlossen: Dots Ausschluss des Fünferfalls bei a₀ = 4 hängt nicht mehr an der zu starken Schranke ≥ 20.

Grenzen:

- Die Rechnung übernimmt Dots Testrahmen unverändert: Rangbedingung, Sollrang, Pfadtest, Gruppen und Invarianz. Helium hält sie für tragfähig (Punkt 3); dieser Bericht prüft sie nicht neu.
- Die Struktureingänge (Astras Rahmen, Fables (B1)–(B4), die Voraussetzungen zu Nr. 4 bis 6) sind übernommen, wie bei Dot.
- Heliums übrige Lücke (Punkt 4, §3 bei annullierbarem U) und die Reste mit ℓ₀ > 0 sind nicht berührt.
- Der Lauf ist eine endliche Rechnung über F₂ und kein Beweis nach Abschnitt 5.1.

## Verbrauch

Keine Subagenten, keine Fremdmodell-Anfrage. Rechenzeit insgesamt unter drei Minuten auf einem Kern.
