Außerhalb der Stufen, ungeprüft, kein Status.

# Wo tragen die neuen F₂-Werkzeuge noch? Landkarte und Rangfolge

Auftragsnummer: `opus-werkzeug-transfer` (Auftrag: `erkundung/char2-allgemein/auftrag-opus-werkzeug-transfer.md`). Lesestand: `main` bei 3d02685 (Merge #2206). Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen, zwei Pilotrechnungen (zusammen unter zwei Minuten).

Kennzeichnung: **[H]** hergeleitet (hier, ohne fremde Prüfung), **[N]** nachgerechnet (mit Programm in `opus-werkzeug-transfer/`), **[Ü]** übernommen (mit Quelle), **[V]** vermutet. R₂(m) für offene m ist kein Eingang. Werte aus dem Projekt, die ich als Rahmen nenne (etwa die obere Schranke 99 bei m = 20 aus B-043), dienen nur der Lagebeschreibung.

**Gegengelesen / nicht gegengelesen.** Gegengelesen sind die Werkzeuge der Teile I–III (Antigravity), IV (Antigravity #2199), NR (Opus #2197), V und DK-Bericht (Opus #2200), Lemma K (Antigravity #2201). **Nicht gegengelesen und hier als vorläufig behandelt:** Teil VI (PH, NKern, NK6, VP6), Teil VII (FS, P2, UQ7, IP7, N7/Q7, SP7) und der Codewort-Inzidenztest (Opus). Jede Zeile unten, die auf VI oder VII ruht, trägt das Zeichen **(vorl.)**. Die Gegenlesung von VI und VII (#2205) lief beim Lesestand noch.

## 0. Rangtafel

| Rang | Feld | Werkzeuge | verletzte Voraussetzungen (Stelle) | erwarteter Gewinn | nächster Auftrag |
|---|---|---|---|---|---|
| 1 | **m = 20 über F₂** (Teil von Feld 2, Brücke zu Feld 1) | H5-Filter, Theta-Karte T1/T2, G-Lemma, Bildraumtest aus m19; im Randprofil die lokalen x.3-Werkzeuge N/C, DK, VP, PH (vorl.) | m19-Bildtest braucht dim S = 6n, hier dim S − 6n = 2 (§3.1); Ω-Referenzen statt Y-Referenzen im Randprofil (§3.2); G-Lemma (G3) nur für k = 1 | Wert R₂(20) = 99 statt Spanne {98, 99}, falls beide Profile fallen; erstes Brett für die ganze Randfamilie m = 9k+2 | **Dot:** den m19-Bildraumtest auf zwei τ (dim S − 6n = 2) für das straffe 20er-Profil (0,0,0,4,6) verallgemeinern und das Randprofil (0,1,0,1,7) mit θ ≥ 1 durch die Theta-Karte führen. |
| 2 | **m = 14, übrige θ ≥ 2-Tupel** (Feld 3, erster Teil) | N, C, C0, BM, SKl, O, DK, VP; PH, FS (vorl.) | Zwei-Y-Referenz-Tafeln (N6, NL, N0, SR1, P2) nur für (0,1,1), π′ = 2 (§4.1); Normalenquotient N für Ω-Referenzen fehlt | ein ganzes 14er-Register weniger je Tupel; derselbe Baustein schließt die Tupel (1,1,1), (2,1,1) am 44/9-Rand (Rang 1, 3) | **Antigravity:** Satz N/C für eine Ω-Referenz neu ansetzen und an (1,1,1) bei m = 14 vorführen. |
| 3 | **Steigung über F₂** (Feld 1) | Fables β-Ecke, G-Lemma, H5-Filter; FS-Mechanismus (vorl.) als Kandidat für Hebel 2 | DK: Konstante 162θ, an der LP-Ecke ist θ ~ k (§2.3); (IH_m) und Lemma S (§2.2); Kernschranken K(A–C) bis m ≤ 14 | nur über β: β = 24 → 885/181, β = 12 → 357/73, β = 6 → 93/19 [N] | **Opus:** prüfen, ob der Frobenius-Schluss aus FS (W(t²) = W(t)) den Diagonalteil a_i²ψ(h) in Fables Hebel 2 bindet und so β senkt. |
| 4 | **14.7, 14.8, (V-h)** (Feld 3, zweiter Teil) | FS-Binaritätsmechanismus (vorl.), VP | (V-h) hat keine Verdrehung, n = n₀ ist das Ziel, nicht die Voraussetzung (§4.3) | [V] ein Weg zu n = n₀ ohne Astras Hüllenschluss; Lean-Hebel ≈ 45–85 Sitzungen (Plan §4) | **Opus:** nach Abschluss der Gegenlesung #2205 klären, ob die FS-Sättigung in (V-h) gilt. |
| 5 | **Lean-Verkürzung** (Feld 5) | X3 I–III, NR, BM, VR/VP, DK, PR⁺/SP, PH/FS/P2 (vorl.) | θ ≥ 2 bei m = 13 hängt weiter an der alten Kette; VI/VII vorläufig | θ = 1-(0,0,1)-Register 13.3/14.3/15.3 ersetzbar; Fall I ohne 128 Mio. Inaktivmodelle | **Opus:** den Plan `opus-lean-sechzehner.md` um eine Spalte „ersetzt durch x.3-Werkzeug“ ergänzen, Reihenfolge VR/VP → DK → PR⁺/SP → FS. |
| 6 | **m = 15, Rest 2 und θ ≥ 2** (Feld 2) | X3-T, K12, Paletten, N(11,7,8) | (IH₁₅) braucht R₂(14) = 70 (offen); Lemma S mit f₁₄ = 27 | erst nach m = 14 | keiner jetzt; nach Rang 2 **Dot:** Rest 2 (16 Paletten, π′ = 4) neu rechnen. |
| 7 | **Andere Formate, Körper** (Feld 4) | nur VP | Λ²A ≅ A* nur für dim A = 3; Fano-Ebene; Frobenius t ↦ t² ist über F₂ linear; F₄ hat fünf statt drei Farben | keiner absehbar | Abbruchregel (§6). |

## 1. Wo die m-Unabhängigkeit bricht

Die Autoren schreiben, die meisten Werkzeuge hingen nicht von m ab. Beim Lesen trennen sich vier Gruppen [H], jeweils mit der Stelle, an der m eingeht.

**(a) Induktionsannahme und Lemma S.** (IH_m) braucht R₂(m − j) = 5(m − j) für kleine j, Lemma S schreibt f(T) ≤ 2 dim T − 1. [Ü] In `opus-14-3-h6-codewort-inzidenz.md` (§C4) steht die Folge f_j = 2j − 1 für j ≤ 11, f₁₂ = 22, f₁₃ = 24, f₁₄ = 27. [H] Die glatte Form 2j − 1 reißt, sobald ein R₂(m − j) unter 5(m − j) liegt, also für m − j ≥ 16 wegen R₂(16) = 79 (B-043, gegengelesen). Allgemein liefert Lemma S nur f(T) ≤ 2j − k(m − j) + Korrektur, wobei k(m−j) die Ersparnis bei m − j ist. Für m ≥ 17 hängt jede Ungleichung, die Lemma S mit glattem f benutzt, an einer Fallunterscheidung. Betroffen: X3-T (I §2), Kt, PR⁺, SP (V), ZK, NK, alle Kernschranken der Form dim ker ℰ ≤ 2/3 · (…).

**(b) Kernschranken bis m ≤ 14.** [Ü] PR⁺, Kt, ZK und NK greifen auf K(A–C) zurück, die nur bis m ≤ 14 nachgerechnet sind (V §9, IV §9). [H] Am 44/9-Rand (§2.1) ist k_H = m und der Kern leer. Dort ist diese Bruchstelle harmlos.

**(c) Zahl der Y-Referenzen.** [Ü] Die Tafeln N6, NK, NL, N0, P2 und SR1 rechnen für (0,1,1) mit π′ = 2, also zwei Y-Referenzen (Normalen-Bericht §§4–6, V §5, VII §6). [H] Für die Randprofile B_k (§2.1) sind die Referenzen Ω-Referenzen. Satz N/C gibt dafür keinen Normalenquotienten. Das ist die Lücke für Rang 1 und Rang 2 zugleich.

**(d) k = 1-spezifisch.** dim N = 4, höchstens zwei Labels, der Neun-Slot (N(11,7,8)), Paletten mit QK und Satz L (IV) setzen k = 1, n = 4 und das x.3-Profil voraus. [H] Diese Werkzeuge tragen nicht über k = 1 hinaus.

**(e) Breitenfrei.** [H] PH (vorl.), FS (vorl.), DK, VR/VP, SKl, O, BM und Satz N/C (für Y-Referenzen) benutzen m nirgends, nur den Rahmen A = F₂³, die Paarbasis und lokale Dimensionen. Der Schritt „W = X“ in VI nutzt nur R₂(1) = 6, nicht (IH_m). [N] Pilot 2 prüft PH und FS unabhängig von m bis Höhe h = 6 (§7.2).

## 2. Feld 1: große m und Steigung

### 2.1 Was die Kopplung bei großem m übrig lässt

[Ü] Dot (`chatgpt-f2-kopplungspreis-44-9.md`, gegengelesen Opus #1977) gibt mit dem Profil (g, d, e, h*, n) die Ungleichung (K) m ≥ 9k + 2g + d + 3e + ν + (g + d − q), dazu (K+) und den Null-Defekt-Satz (d = 0 ⇒ 2m ≥ 19k + 7g + 6e). Formel (B): R₂(m) ≥ 5m − max(⌊2m/19⌋, ⌊(m − 2)/9⌋), in Lean als `lower_bound_slope_44_9_zmod_two`. Der Rand der Formel liegt bei m = 9k + 2 mit g = e = 0, d = 1, ρ_H = 1, n = 3k + 1, h* = k − 1, dΩ = q = 1, u ∈ {1, 2}.

[H] Das lokale Tupel (u, dΩ, q) dieses Randes ist (1,1,1) oder (2,1,1). Das sind genau zwei der offenen θ ≥ 2-Tupel bei m = 14 (Feld 3). Darin liegt die Brücke: Wer (1,1,1) und (2,1,1) bei m = 14 lokal ausschließt, hat das Werkzeug für die ganze Randfamilie B_k, soweit der Ausschluss breitenfrei ist (Gruppe (e)).

[H] **H5-Filter.** Satz I (Fable, `fable-beweisarchitektur-m13.md`, gegengelesen Opus #1870) sagt: d + e, n, h*, g sind basisinvariant, d ist es nicht, und bei g = 0 gilt θ = 0 genau dann, wenn eine Basis mit d = 0 existiert. Wenn das Profil (0, 0, d + e) mit denselben Invarianten gegen den Null-Defekt-Satz verstößt, kann keine Basis d = 0 haben, also ist θ ≥ 1 in jeder Basis. Ich nenne das den H5-Filter. [N] Pilot 1, Teil F: Auf allen überlebenden Randprofilen B_k mit k ≤ 22 ist θ ≥ 1 so erzwungen. Damit fällt der Rand in den Geltungsbereich der Theta-Karte T1/T2 (`opus-sechzehner-theta-karte.md`, gegengelesen Antigravity #2044): θ + σ₃ = g + u + dΩ + q, bei g = 0 und θ ≥ 1 gilt θ ≤ u + dΩ + q ≤ 4.

### 2.2 Was DK, VP, PH, FS für die Steigung bringen

[Ü] Fable (`fable-randtyp-steigung.md` §§6–8, gegengelesen Opus #1998) beweist dim K₂(H) ≤ 7D + 5u − 3μ₀ ≤ 24(g + d) und daraus 181R ≥ 885m. Die Steigung hängt nur an der Konstanten β in dim K₂(H) ≤ β(g + d): m/k ≥ 9 + 1/(β − 4). [N] Pilot 1, Teil G, reproduziert Fables Tafel für β = 24 (erste verbesserte Breite 209, bei m ≤ 700 insgesamt 105 Breiten, Werte 1023, 1067, 1111, 1815, 1859) und rechnet die Tafel für kleinere β:

| β | Schranke m/k ≥ | Steigung ≥ | erste verbesserte Breite |
|---|---|---|---|
| 24 | 181/20 | 885/181 ≈ 4,88950 | 209 |
| 17 | 118/13 | 577/118 ≈ 4,88983 | 146 |
| 12 | 73/8 | 357/73 ≈ 4,89041 | 101 |
| 8 | 37/4 | 181/37 ≈ 4,89189 | 65 |
| 6 | 19/2 | 93/19 ≈ 4,89474 | 47 |

[H] Damit ist der Gewinn jedes Werkzeugs für die Steigung genau an β ablesbar. Es zählt nur, was dim K₂(H) gegen g + d drückt.

- **DK.** [Ü] DK schließt mit einer Konstanten 162θ (`chatgpt-f2-dualer-defektkern.md`). [H] An Fables LP-Ecke wächst θ mit k (T1: θ ≤ g + u + dΩ + q, und an der Ecke sind diese Größen proportional zu k). Die Schranke 162θ ist dort schwächer als 24(g + d). DK bringt für die Steigung nichts.
- **VP.** [H] VP verklebt Paare, liefert aber keine Schranke für K₂(H). Kein Anknüpfungspunkt.
- **PH (vorl.).** [H] PH begrenzt Spannweiten in einem festen Punkt (VI §2). Es kann einzelne Summanden in Fables Satz 1 bestätigen, senkt aber die Konstante 7 vor D nicht. Kein direkter Gewinn.
- **FS (vorl.).** [V] Fables Hebel 2 scheitert am Diagonalteil a_i²ψ(h) (`versuche/V-RS-randtyp-steigung.md`: mit Identitäten erster Ordnung nicht zu halbieren). FS nutzt W(t²) = W(t), also die Linearität von t ↦ t² über F₂ (VII §3.1). Genau diese Struktur steckt im Diagonalteil. Ob sie ihn bindet, ist offen. Das ist der einzige Kandidat, den ich für β sehe.

[H] **Abbruch für eine m-freie neue Schranke aus DK/VP/PH.** Eine bessere untere Schranke für alle m lässt sich mit diesen drei Werkzeugen nicht begründen: DK skaliert falsch (θ ~ k), VP und PH haben keinen Term, der dim K₂(H) gegen g + d stellt. Der Weg geht nur über β (Hebel 2 oder Dots (NS) nach V-RS).

### 2.3 Rand der Gültigkeit

[H] Fables Randtyp fällt erst für k ≥ 23 (u = 1: k ≥ 18). Unterhalb bleibt (B) die beste Schranke. Bei m ≤ 200 ändert keines der Werkzeuge die Steigung; dort zählen nur Einzelwerte (Rang 1).

## 3. Feld 2: m = 20 und m = 15 bis 19

### 3.1 m = 20

[N] Pilot 1, Teil D und E: Für m = 20 lässt die Profilarithmetik (mit 2g ≤ d + e, 2n ≤ m, d = 0 ⇒ 6n ≤ dim S, (K)-Form, Fables β = 24) bei r = 98 genau zwei Profile übrig:

| Profil (g,d,e,h*,n) | dim S | 6n − dim S | Art |
|---|---|---|---|
| (0,0,0,4,6) | 38 | −2 | straff (θ = 0 möglich) |
| (0,1,0,1,7) | 38 | 4 | Randprofil B₂, θ ≥ 1 erzwungen (H5-Filter) |

Die untere Schranke aus (B) ist 98, die obere aus B-043 ist 99. [H] Fallen beide Profile, folgt R₂(20) ≥ 99.

[Ü] Der Bildraumtest aus m = 19 (`chatgpt-m19-f2-kopplungspreis-abschluss.md`, gegengelesen Opus #1985) schließt das straffe Profil (2,0,0,0,3,6) über einen augmentierten Rang ≤ 20 statt 21, weil dort dim S = 6n und genau ein τ frei ist. [H] Bei m = 20 ist dim S = 38 = 6n + 2, also zwei τ und |Ω| = 22. Der Test überträgt sich nicht wörtlich. Er braucht eine Version mit zwei freien Richtungen. Das ist eine Rechnung, keine neue Idee.

[Ü] Für das Randprofil (0,1,0,1,7) gilt nach dem G-Lemma (`chatgpt-f2-architektur.md` §1.2, gegengelesen Opus #1994): ρ_H = 1, k_H = 20, L = 38 = dim S, dim K₂(H) = 4 = 3 (Koszul-Teil ℛP₁) + 1. [H] Die eine Nicht-Koszul-Syzygie schließt das G-Lemma nicht aus. Hier greifen die lokalen x.3-Werkzeuge: Das Tupel ist (1,1,1) oder (2,1,1) (§2.1), N/C fehlt aber für die Ω-Referenz (§1 (c)). DK ist hier brauchbar, weil θ ≤ 4 fest ist (T2), nicht ~ k.

**Nächster Auftrag (Dot):** den m19-Bildraumtest auf zwei τ verallgemeinern und am straffen Profil (0,0,0,4,6) rechnen; das Randprofil (0,1,0,1,7) folgt nach Rang 2.

### 3.2 m = 21 und die Randfamilie

[N] Bei m = 21 bleibt dasselbe Muster: (0,0,0,5,6) straff und (0,1,0,2,7) mit θ ≥ 1. Bei m = 29 (k = 3) und m = 38 (k = 4) ebenso: genau ein straffes Profil und das Randprofil B_k. [H] Wer B₂ lokal schließt, hat die Vorlage für B_k bei jedem k, solange die lokale Rechnung breitenfrei bleibt (§1 (e)). Für den straffen Teil wächst die Zahl freier τ mit m − (9k + 2), der Bildraumtest wird teurer.

### 3.3 m = 15

[Ü] Offen sind Rest 2 (16 Paletten, π′ = 4) und θ ≥ 2 (`lage-n2m.md`, Restatlas). [H] Die x.3-Werkzeuge der Teile I–IV tragen bei m = 15 grundsätzlich (k = 1, gleiche Profilform x.3), aber (IH₁₅) braucht R₂(14) = 70, und das ist offen. Jeder Schluss bei m = 15 ist daher bedingt. Ich setze m = 15 hinter m = 14 (Rang 6).

### 3.4 m = 16 bis 19

[Ü] R₂(16) = 79 (B-043), R₂(17) = 84, R₂(18) = 89 und R₂(19) = 94 sind im Projekt gegengelesen (Stand.yml). [H] Hier ist nichts mehr zu übertragen. Die Werkzeuge könnten allenfalls Lean-Beweise verkürzen (Feld 5).

## 4. Feld 3: m = 14, übrige θ ≥ 2-Tupel, 14.7, 14.8, (V-h)

### 4.1 Tupel (1,1,0), (1,1,1), (2,1,1), (0,1,1) mit π′ = 3, 4

[Ü] Für (0,1,1) mit π′ = 2 gibt es die Tafeln N6, NL, N0 (Normalen-Bericht), SR1 (V), NK6 (VI, vorl.) und P2 (VII, vorl.). [H] Die Voraussetzung „zwei Y-Referenzen“ ist für die übrigen Tupel verletzt:

| Tupel | Referenzen | greift | fehlt |
|---|---|---|---|
| (0,1,1), π′ = 3, 4 | Y, mehr Paletten | N, C, BM, DK, VP, PH (vorl.) | Tafeln über π′ = 2 hinaus |
| (1,1,0) | eine Ω-Referenz | DK, VP, SKl, O | Normalenquotient für Ω |
| (1,1,1), (2,1,1) | Ω-Referenzen | DK, VP, PH (vorl.), FS (vorl.) | Normalenquotient für Ω; dieselben Tupel wie B_k (§2.1) |

[H] Der fehlende Baustein ist in allen drei Zeilen derselbe: Satz N/C für eine Ω-Referenz. Er hätte doppelten Nutzen (m = 14 und Randfamilie). Daher Rang 2.

**Nächster Auftrag (Antigravity):** Satz N/C für eine Ω-Referenz neu ansetzen und an (1,1,1) bei m = 14 vorführen.

### 4.2 14.7, 14.8

[Ü] Beide Profile sind im Restatlas offen und haben andere Profilformen als x.3 (`lage-n2m.md`). [H] Breitenfreie Werkzeuge (§1 (e)) greifen formal, aber die x.3-Tafeln setzen n = 4 und k = 1 im x.3-Zuschnitt voraus. Ohne neuen Zuschnitt kein tragfähiger Anknüpfungspunkt; nach der Abbruchregel stelle ich 14.7 und 14.8 hinter (V-h).

### 4.3 (V-h)

[Ü] Astra (`moonshots/astra-verdrehung.md`) zeigt n ≥ n₀ über eine Hülle, n = n₀ bleibt offen. (V-h) ist der größte Hebel im Lean-Plan (`opus-lean-sechzehner.md` §4, netto ≈ 45–85 Sitzungen). [V] FS (VII §3.1) schließt aus W(t²) = W(t), dass ein binärer Raum konstant ist. In (V-h) gibt es keine Verdrehung, also gilt die Frobenius-Invarianz vielleicht direkt. Dann gäbe FS einen zweiten Weg zu n = n₀. Voraussetzung ist die Sättigung aus VII, die in (V-h) noch nicht gezeigt ist. [N] Pilot 2 zeigt nur, dass FS ohne Sättigung tatsächlich scheitert (30 bis 363 Fälle je Höhe); die Sättigung ist also nicht entbehrlich.

**Nächster Auftrag (Opus):** nach Abschluss von #2205 prüfen, ob die FS-Sättigung in (V-h) gilt.

## 5. Feld 5: Lean-Verkürzung

[Ü] Plan `opus-lean-sechzehner.md` §§3–4. [H] Ersetzbar sind:

| Register im Plan | ersetzt durch | Stand |
|---|---|---|
| θ = 1-(0,0,1)-Register 13.3, 14.3, 15.3 | X3-T, SKl, Kt, NP, N2R, O (I–III) | gegengelesen |
| Fall I (128 Mio. Inaktivmodelle) | NR | gegengelesen |
| Basiswechsel-Fallunterscheidungen | BM | gegengelesen |
| kleine endliche Zertifikate | PH, FS, P2 | vorläufig |

[H] Reihenfolge nach Gewinn je Aufwand: VR/VP → DK → PR⁺/SP → FS. θ ≥ 2 bei m = 13 hängt weiter an der alten Kette; dafür gibt es noch kein x.3-Werkzeug. m = 15 bleibt an (IH₁₅) gebunden.

**Nächster Auftrag (Opus):** den Plan um eine Spalte „ersetzt durch x.3-Werkzeug“ ergänzen.

## 6. Feld 4: andere Formate und Körper — Abbruch

[H] Die Werkzeuge brauchen F₂ oder A = F₂³ wesentlich:
- Λ²A ≅ A* gilt nur für dim A = 3 (Kreuzprodukt in `ph_fs.py` und in I §1).
- Paarbasis, Labels und Punktträger J_P sind Fano-spezifisch (sieben Punkte, sieben Geraden).
- FS braucht t ↦ t² linear, das ist Frobenius über F₂.
- Über F₄ gibt es fünf statt drei Farben; die Farbzählungen in K12, Paletten und N(11,7,8) ändern sich.

Nur VP ist über jedem Körper formuliert, liefert aber allein keinen Ausschluss. Nach der Abbruchregel: **kein tragfähiger Anknüpfungspunkt**, außer VP als Hilfsmittel.

## 7. Pilotrechnungen

Verzeichnis `erkundung/char2-allgemein/opus-werkzeug-transfer/`, Start mit `sh run.sh` (POSIX, Python 3, nur Standardbibliothek). Das Skript vergleicht beide Ausgaben mit `ref/` und gibt 0 zurück. Laufzeit etwa 1,5 Minuten.

### 7.1 Pilot 1: `profile.py` (Kandidat Rang 1 und 3)

Exakte Profilarithmetik mit den Zeilen R1 2g ≤ d + e, R2 2n ≤ m, R3 d = 0 ⇒ 6n ≤ dim S, R4 max(0, 3n − m) ≤ g + 2d − [g = 0 ∧ d > 0], R5 6n − dim S ≤ β(g + d), dazu der H5-Filter.

**Gegenproben:** [N]
- Teil A: ohne R5 stimmt die Schranke für m = 1..700 mit Dots (B) überein (0 Abweichungen).
- Teil B: mit β = 24 stimmen fünf Werte, die erste verbesserte Breite 209 und die Zahl 105 bis m = 700 mit Fables Tafel.
- Teil C (Positivtest): Die bekannten binären Blöcke 79er (0,0,2,2,5), 84er (0,0,2,3,5), 89er (0,0,2,4,5) und die Summen 79+79, 79+84, 79×3 überleben alle Zeilen.

**Ergebnisse:** [N] Teil D–G wie in §§2–3. Ohne Gegenprobe wären die Zeilen R3 bis R5 nicht glaubhaft; Teil A und C zeigen, dass sie weder zu viel noch zu wenig schneiden.

### 7.2 Pilot 2: `ph_fs.py` (Kandidat Rang 2 und 4)

Bitmasken-Algebra über F₂, Invarianten aus VI §2 (PH) und VII §3.1 (FS). Geprüft wird, ob PH, die Teilungleichungen (ℓ ≥ 2l, D ≥ 3l, b ≤ 3u − v) und FS bei δ = 0 (D ≥ 2ℓ − l) auf rein erzeugten Räumen gelten.

| Höhe h | Räume | gesättigt | PH/Teil/FS verletzt | FS ohne Sättigung verletzt |
|---|---|---|---|---|
| 2 (erschöpfend) | 1044 | 708 | 0 | 0 |
| 3 (erschöpfend, dim U ≤ 5) | 218 302 | 103 348 | 0 | 0 |
| 3 (zufällig) | 5203 | 4067 | 0 | 30 |
| 4 (zufällig) | 5142 | 3131 | 0 | 82 |
| 5 (zufällig) | 5274 | 2244 | 0 | 189 |
| 6 (zufällig) | 5299 | 1644 | 0 | 363 |

**Gegenproben:** [N] Bewusst falsche Varianten (PH ohne min-Term, FS ohne −l) werden in 130 485 Fällen verletzt; das Programm findet also Fehler, wenn es welche gibt. Ein nicht rein erzeugter Raum U = ⟨e₁⊗μ₁ + e₂⊗μ₂⟩ gibt den PH-Deckel −1; die Voraussetzung „rein erzeugt“ ist echt.

[H] Pilot 2 zeigt Machbarkeit und Breitenfreiheit (Höhe bis 6), keinen Beweis. Er stützt die Einordnung von PH und FS als breitenfrei (§1 (e)), ersetzt aber nicht die Gegenlesung #2205.

## 8. Abgleich mit `erkundung/bestandsaufnahme-werkzeuge-f2.md`

[Ü] Die Bestandsaufnahme hat den Lesestand #1920 (21.12.) und ist um 13.3 gebaut. [H] Es fehlen dort:

1. alle x.3-Werkzeuge der Teile I–VII, NR, DK, VR/VP, PR⁺ bis ZK und der Codewort-Inzidenztest;
2. der Steigungsrahmen: Kopplungspreis 44/9, Fables 885/181 mit β, G-Lemma, Theta-Karte T1/T2, H5-Filter (neu hier), m19-Bildraumtest, Astras Hülle;
3. eine Spalte zur Abhängigkeit von m und k (die Gruppen (a)–(e) in §1);
4. eine Spalte gegengelesen / vorläufig.

[H] Überholt ist dort Rang 2 („Kette ohne 55“): 13.3 hängt seit dem 22.12. nicht mehr an E₁₁. Ich schlage vor, die Bestandsaufnahme nicht umzuschreiben, sondern die Tafel in §0 dieses Berichts als Nachtrag zu führen.

## 9. Offenlegung

- Gelesen habe ich: `CLAUDE.md`, `PROTOKOLL.md` (§§2, 5), `STATUS.md` (Kopf), `LOG.md` (Ende), `erkundung/lage-n2m.md`, die acht Werkzeugberichte der Auftragstafel, ihre Gegenlesungen (Kurzübersichten), `bestandsaufnahme-werkzeuge-f2.md`, `lean-machbarkeit/opus-lean-sechzehner.md` §§3–4, `chatgpt-f2-kopplungspreis-44-9.md`, `opus-gegenlesung-kopplungspreis.md`, `chatgpt-m19-f2-kopplungspreis-abschluss.md`, `moonshots/astra-verdrehung.md`, `fable-randtyp-steigung.md` (§§6–8, 11), `versuche/V-RS-randtyp-steigung.md`, `opus-sechzehner-theta-karte.md`, `fable-beweisarchitektur-m13.md`, `chatgpt-f2-architektur.md` §1.2, `chatgpt-m18-f2-fortsetzung.md`, `chatgpt-m15-sk-eins.md` (Kopf) und die zugehörigen Einträge in `stand.yml`.
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet.
- Keine Fremdmodelle, keine Subagenten. Nichts ist geprüft; alle Aussagen [H] und [V] sind behauptet oder vermutet im Sinn des Protokolls.
- Gescheiterte Ansätze im Sinn von `versuche/`: keiner. Die Nicht-Übertragbarkeit des m19-Bildraumtests (§3.1) ist eine Voraussetzungsverletzung, kein gescheiterter Versuch.
