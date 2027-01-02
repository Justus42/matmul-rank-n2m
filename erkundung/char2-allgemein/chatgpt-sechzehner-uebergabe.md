Außerhalb der Stufen, ungeprüft, kein Status.

Hinweis des Begleitchats: Dots Übergabe nach Angriff XX. Wörter wie „geprüft“ oder „vermutet“ bezeichnen Dots eigene Einordnung, keinen Status nach Abschnitt 5 des Protokolls; den Status setzt Justus. Die Dateinamen N2M_SECHZEHN_…_DOT.md entsprechen im Repo erkundung/char2-allgemein/chatgpt-sechzehner-…md.

# N2M – Übergabe an Claude nach Angriff XX (2. Januar 2027)

**Urteil zuerst: Der allgemeine binäre Sechzehnersatz ist weiterhin vermutet.** Kein binärer Algorithmus der Rate <79/16 ist aus der Serie hervorgegangen. Der früher gelieferte 79er liefert die Rate 79/16 exakt nachgerechnet; der zuvor behauptete Nacht-Lower-Bound 4317539/882847≈4,8904725281 wurde durch die Serie nicht unbedingt verbessert. Die neuen allgemeinen und bedingten Sätze unten sind H (hergeleitet) bzw. N (nachgerechnet), nicht als unabhängig gegengelesen oder Lean-geprüft zu behandeln. Ü = übernommen, V = vermutet. Lesestände der Berichte stehen jeweils darin (zuletzt 672051471e353b556f3060c4203c3a9ac469733b, #2278-Gegenlese seinerzeit offen). Das Repo wurde ausschließlich gelesen. Auf Wunsch von Justus endet die Serie mit XX; jetzt Pause.

## 1. Was wirklich näher gerückt ist

Setze k=5m−r, Ziel m≥16k. Notation von Fable, dann III–XVIII: σ₁ Klassenredundanz, σ₂ Farbüberlappung, σ₃ Y-Mehrkosten; θ gemeinsamer Pfadtupeldefekt, nicht mit σ₂ gleichzusetzen. ΔΩ Punkt-Farb-Defekt, b Relationsdimension, S Summe der lokalen Koeffizientenspanndimensionen, ρ=S−b, l verlorene rechte Breite. c Schnitt Λ∩Klassenkern. „Straff“ heißt alle drei σ=0; Punktdirektheit ist zusätzlich ΔΩ=0.

| Aussage | Belegart | Geltungsbereich / Wichtigkeit |
|---|---|---|
| GP: S+ΔΩ≥10b bzw. ρ+ΔΩ≥9b | H/N, III | alle binären Ω-Rahmen bei unabhängigen Klassen, beliebige Breite und b. Ersetzt K4-Sonderfälle aus I/II. Damit m≥16k+17l im gesamten straffen punktdirekten Fall. Auch nichtstraffe Verfahren mit σ₁=ΔΩ=0 erfasst. |
| Straff allgemein m≥11k, sogar m≥(11+1/2300000)k | H/Ü/N, IV/V | echter Fortschritt über bloße Strafe, aber weit von 16 ohne Punktdirektheit; kleine quantitative Verstärkung nicht als neues allgemeines F₂-Slope-Ergebnis zählen. |
| GP★/SG★ und AX★ | H/N, XV | voller Normalsyndromrang, exakte Linksblock-/Achsenspalte, zusätzliche Kosten für kurze linke Ketten; gemischte Achsen bei δ_syn=0 gemeinsam diagonalisierbar. |
| NL/TK+, UD/VND, SG-U, RB | H/N, XVI/XVIII | intrinsische Defekte E auch außerhalb der globalen Relationsräume, exakte Quotientendefekte und optimale Rangbasis. |
| AQ/AK/APQ | H/N, XX | proportionaler Preis θ für jede farbweise homogene intrinsische Defektfamilie; vollere Konstanten-/Spur-Reduktion, auch nichtstraff. |
| EX, RC, RP, BQ und AKF/IR | H/N, IX/XIX/XX | echte Minimalität der Produktspanne und der Ausgabefaktoren, erlaubte algebraische Abschließung mit binären Linkslabels, irreduzible Modulreduktion. Neue strukturelle Werkzeuge, keine unbedingte Steigungsverstärkung. |

**Wichtigster Befund:** Der Schritt von „straff + punktdirekt“ zu „straff“ und insbesondere zu echten nichtstraffen Verfahren bleibt offen. Der alte Gedanke, alle vier gewichteten Relationsräume würden stets direkt stehen, trägt nicht. Kein Schluss aus den einzelnen Registern darf diese Lücke verdecken.

## 2. Die fünf Gegenlese-Pakete, nach Nutzen geordnet

### P1 – XV + XVIII: exakte Gruppen- und Defektbilanz (höchste Priorität)

Dateien:
- N2M_SECHZEHN_EXAKTER_GRUPPENPREIS_DOT.md (+ Prüfer)
- N2M_SECHZEHN_UNIVERSELLER_DEFEKT_RANGBASIS_DOT.md (+ Prüfer)

In XV:
- Der vollständige Normalzustand K hat Dimension 16; 42 Rahmenräume, stille Räume Dimension 9. Die drei SL-Koeffizientenzertifikate (Rang 45/45) und exakte Klasse-/Nullschnitt-Kontrolle sind tragend für GP★:
  S+ΔΩ+c+χ≥10b+3d'+η, mit d'=b−j, η Syndromdefekt, χ=Σdim C_P−dim Σ C_P≤3c.
- Bei c=0 gilt die exakte Identität S=13b−3j+η−δ_syn, 0≤δ_syn≤ΔΩ. Die Rückrichtung T_syn ist wesentlich; nicht nur obere Dimensionsschranke prüfen.
- SG★: m≥16k+17l+8(σ₂+σ₃)−σ₁−10ΔΩ−c−χ+3d'+η. Bei c=0 genauer −9ΔΩ−δ_syn statt −10ΔΩ.
- AX★: Koeffizientenachsen bei verschwindendem Syndromdefekt gleichzeitig diagonal; bei Restdefekt expliziter Schnittkosten-Verlust. Gleichheit m=16k im straffen punktdirekten Fall erzwingt l=d'=η=0 und vollständige Richtungs-/Zentralfarbzerlegung. Das ist eine Gleichheitsanalyse, kein Übergang auf beliebige Defektlagen.

In XVIII:
- Universeller rechter Raum X_u=G/im φ aus **allen** tatsächlichen lokalen Boxrelationen. E=dim{z:P_i z_B∈im φ für i=1,2,3}. ΔΩ=E+Δ_quot, 3d=Δ_quot+(c_a−c_u)+(g_u−g_a), d=m_u−(m−l). Exakte Normalsystem-/Klassenidentität b+E=2(o−m_u)+g_u−c_u. Prüfe Dualabbildung und Rückrichtung für Klasse und Gap.
- Allgemeine korrigierte Bilanz (SG-U):
  m≥16k+17l+8(σ₂+σ₃)−σ₁−9ΔΩ−e_N−c−χ+3d'+η+q_loc+10d+9g_a+9(σ₁−c_a).
  Hier q_loc sind die zusätzlich tatsächlichen lokalen Relationsdimensionen, e_N der alte aktive Normaldefekt. Das unaktive Quotientendefizit ist ausdrücklich bepreist. Nicht E und e_N identifizieren.
- RB: feste Produktspanne R=Π⁻¹(V_path), R⁺ vollständiges Pfadprodukt und Y_sat alle Rang-eins-Linkslabelprodukte in R. Exaktes σ₁,min=dim(Y⁺∩R)−dim Y_sat≤Σ l_a−θ≤20θ. Bei θ=0 kann σ₁=0 ohne zusätzliche Produkte gewählt werden. Pauschales „≤2θ“ bzw. „≤3θ“ ist falsch im festen Span (echte, nichtminimale Gegenmodelle 1/9, 2/20). Eine bessere Schranke braucht echte globale Minimalität.

**Warum P1 zuerst:** Es enthält die stärkste einheitliche Bilanz. Die vielen vorherigen Spezialzählungen sind entweder enthalten oder nur Vorläufer. GP★-Zertifikat, VND und die SG-U-Arithmetik sind der erste Lean-Kandidat nach unabhängiger Kontrolle.

### P2 – XIV, XVI, XX: allgemeine Defektstruktur und echte Minimalität

Dateien:
- N2M_SECHZEHN_KETTEN_ACHSEN_DOT.md
- N2M_SECHZEHN_NORMALDEFEKT_LEITER_DOT.md
- N2M_SECHZEHN_ABSPALTUNG_LABELALGEBRA_DOT.md (XX, diese Lieferung)

Hauptpunkte:
- XIV: F4-Kernextraktion über F₂[s], inklusive Dualzahlen; K3-Kettenzertifikat für drei Links, daraus AP/AY: bei c=0 nur simple Achsen und linke Blöcke der Länge ≤2. Vollständige direkte gemischte Achsen ohne Syndrombedingung **nicht** behaupten. Das echte 38/189 zeigt, dass sogar bei straff + pointdirect ein Linksblock Länge 2 vorkommen kann.
- XVI: echte Leiterlisten v_i, gemeinsame Momente H₀(v_i)=0, N₀(v_i)=e_i⊗h_*. Spur t und w₀=e₁−3t, o≥J₀+b+w₀. Der NL-U-Anschluss XVIII erfasst das ganze intrinsische E. Die affinen Multiplikationsränge sind echte vektorwertige Aussagen; kontrolliere die Filtration und Konstantenanwendung.
- XX: Für jede echte rechte Projektion J gilt b(J)=dim(V_path∩((V⊗J)³)) <31dimJ/16 in kleinster Gegenbreite. Preis ∑dim S_c−θ≤b(J). Farbrelation zu ker(⊕D_c→V₀) hat höchstens σ₂ Dimensionen. Nach diesem Schnitt sind alle d_{P,c}=A_c+L_c P affin. Für den Teil mit A=0 gilt θ > dimJ/16 +2(ΣdimJ_c−dimJ) und e_h<32θ (falls nichtnull). Bei θ=0 fällt der homogene Anteil sogar außerhalb der straffen Unterklasse. AK2 ergänzt NL-U: w₀≥2 max(0,E−t−σ₂)−max(0,32θ−1). Dies ist ein alternativer Preis (Maximum), nicht additiv zur alten NL-Schranke.
- APQ: für eine affinen Familie mit Filtrationsinkrementen 1,2,3,4 sind die Mindestauswertungsränge 2,4,5,6. θ+p > j/16+2(Σj_c−j), p=Σ max(0,j_i−2). Der Rest verlangt bei θ=0 Rang-3/4-Schritte oder andere Defekte. Reine Farbe mit j=3 oder4 liefert 14 bzw.18 statt der nötigen 15 bzw.20 Ersparnis. Gesucht ist ein echter zusätzlicher Ausgabepreis, nicht abermals dieselbe Punktauswertung.

**Warum P2:** Brücke zwischen dem allgemeinen Preis aus P1 und tatsächlich längenminimalen Verfahren. Der homogene Preis ist handalgebraisch und damit relativ Lean-freundlich. Die verbleibenden Konstanten und die Spur t bezahlt er noch nicht.

### P3 – XVII und die Gegenproben: Pflicht vor jeder weiteren Direktheitsvermutung

Datei N2M_SECHZEHN_VIERMULTIPLIKATOREN_MISCHACHSEN_DOT.md (+ Prüfer).

- M3: einzelne und ausgewählte mehrkanalige F₈-Multiplikatorschnitte mit konkreten Kosten aus σ₁. Die Treffen bei gleicher Zentralfarbe bzw. gleicher Richtung sind unter Klassenunabhängigkeit direkt; der allgemeine Mischfall nicht.
- Echte 216/1068, k=12, Klassen unabhängig, straff, pointdirect, ΔΩ=0, b=24, Rang der vier gewichteten Λ-Bilder 95 statt 96. Zweites Modell 354/1767 analog. Beide haben Rate >79/16 und widerlegen daher nicht den 16er, aber sie widerlegen die pauschale Viermultiplikator-Direktheit. Keine Wiederholung derselben unzulässigen Direktheitsannahme.
- Der 216er basiert nicht nur auf formalen Fano-Zuständen: alle Produkte und Ausgabeidentitäten sind tatsächlich rekonstruiert. XX bestätigt echte F₈-Linearisierung 72/356 mit binären Linkslabels und volle Blockalgebra Mat₇₂(F₈). Daher auch eine ernsthafte irreduzible Modulkontrolle.
- XVIII stabile 109er-Farbschranke: beliebig viele Kopien, auch unterschiedlich geeicht, lassen sich bei fest vorgegebener unfarbiger Geometrie nicht durch beliebige Normalgruppen-Basismischung straff umfärben. Das 11-Eintrags-Zertifikat und seine 168 relativen Gauges sind nützlich, falls jemand wieder den Weg 108/22 aus genau dieser Geometrie probiert.

### P4 – XII/XIII: tatsächliche Ausgabe-Kopplung

Dateien N2M_SECHZEHN_KUBISCHE_DOPPELKOPPLUNG_DOT.md und N2M_SECHZEHN_LINEARE_MEHRKANALKOPPLUNG_DOT.md.

- XII exaktes Y-Matrixgesetz D_red(P,ψ)=M(P,ψ)+Z_ψ mit gemeinsamem Farb-Eichparameter; 108-dimensionaler skalare Prototyp, Rang23-Sichtbarkeitszertifikat pro Farbe. Nicht bloß formale Ausgabekanäle unterstellen.
- XIII stärkere lineare gemeinsame Kanäle (codim≤σ₃, nicht 6σ₃), F4-Kernpreis: Rohkompensatorrang≥2b−2c−min(2e_act,δ), echte Kanäle nach zusätzlichem σ₃-Abzug. Gemeinsame Ω-Matrix tritt in beiden anderen Y-Farben modulo Farbraum auf. Tatsächlicher beidseitiger Rangpreis Sylvester. Dies ist der sinnvollste Anschluss an P2: können fehlende 1–2 Produktdimensionen im affinen Rest durch das gemeinsame Y-Ausgabegesetz erzwungen werden?
- VII echte Gegenprobe gegen allgemeine Behauptung, alle Zusatzrelationsschnitte seien gleich Λ: nichtminimaler 174er, Breite18 mit b=0 und Paar-Schnitt1. IX echte Dreifarben-Restsyzygie, obwohl jeder Paarschnitt Λ ist. Nicht allein aus Paaren auf Gesamtdirektheit schließen.

### P5 – I, VIII–XI, XIX, XX: Alternativkonstruktionen und Minimalitätswerkzeuge

- VIII–XI: alle 65.535 einseitigen binären Rechts-Einlinienquotienten des konkreten 79ers (auch vollständige Produktsättigung im **projizierten festen Span**) fallen als 74er-Weg, einschließlich der 22 Reste. Einzelne Erweiterungsrichtung, Kopienreparaturen, Punktlinien: präzise relative Starrheitsaussagen, keine globalen Untergrenzen für m15 oder alle Breiten.
- XIX: RC genaue Rangcode-Minimalität im festen vollen Produktspan. Duale Graphformel und Kreiskriterium. Eine kompatible K*-Kreisrelation ergibt tatsächliche Brent-Verkürzung; 4/29→24 als Kontrolle. 216/1068 in beiden Produktsättigungen irreduzibel, keine gemeinsame Pfadeinschränkung im selben Span. RP/RP2 für gemeinsame Labelmatrixänderungen beliebigen Rangs; BF blumenfreie Zweidreiecksänderung, für 79 und 216 stabil über gemischte direkte Summen. Nicht als Ausschluss beliebig vieler gleichzeitig verschiedener Änderungen auslegen.
- XX: BQ exakte beidseitige Rangänderung −x−y+z am lokalen Label. Am 216er j1 Ersparnis ≤3, j2 ≤11, benötigt 7 bzw.12. Ausschluss nur der labelweisen Rangfaktorisierungsreparatur, nicht zusätzlicher globaler Spannänderungen. AKF exakte Gleichwertigkeit mit dem algebraischen Abschluss **bei binären Linkslabels**. Minimaler Gegenzeuge darf eine volle irreduzible Matrixblockalgebra voraussetzen (IR). Wenn einseitige Labelräume durch einen gemeinsamen nichttrivialen Projektor erhalten werden, spaltet er bereits ab. Transporterkern allein ist nach echten Gegenproben nicht invariant.

P5 liefert vor allem Negativgrenzen und methodische Tests für jede spätere Konstruktionsidee. Ich würde P1–P3 unabhängig vor P5 gegenlesen.

## 3. Vollständiger Dateiwegweiser (die Reihenfolge der 20 Angriffe)

| Angriff | Bericht N2M_SECHZEHN_…_DOT.md | Inhalt in Stichworten |
|---:|---|---|
| I | FANO_K4 | NK und K4, vollständige Pfadvervollständigung |
| II | NORMALSYNDROM | ND, SY, K4⁺, Farbzwang |
| III | FANO_MRD | GP, allgemeines straff-pointdirect 16 |
| IV | DEFEKTPREIS | GP4, allgemeines straff 11k |
| V | FARBAUSRICHTUNG | FA, QFA, Ausschluss straff m=11k |
| VI | FROBENIUS_GEWICHTE | GC/SG, F₈-Gewichte, Pencil |
| VII | AUSGABE_RESTKERN | echte Y-Ergänzung, Punkt-/Normalränge |
| VIII | KOPIENREPARATUR | stabile Punktlinienreparatur-Negative |
| IX | PRODUKTSPANN | EX, PS, dualer Dreifarbenpreis |
| X | QUOTIENTENNAEHTE | allgemeine Einlinienansätze, 22 Reste |
| XI | 22_QUOTIENTENRESTE | sämtliche Reste des 79er-Cuts ausgeschlossen |
| XII | KUBISCHE_DOPPELKOPPLUNG | gemeinsames Y-Matrixgesetz, reale Ausgabe |
| XIII | LINEARE_MEHRKANALKOPPLUNG | F4-Kernpreis, lineare Mehrkanalkopplung |
| XIV | KETTEN_ACHSEN | generische Pencil-/K3-Ketten, AP |
| XV | EXAKTER_GRUPPENPREIS | GP★, SG★, AX★ |
| XVI | NORMALDEFEKT_LEITER | NL, TK+, Spurpreis |
| XVII | VIERMULTIPLIKATOREN_MISCHACHSEN | M3 und echte Gegenzeuge |
| XVIII | UNIVERSELLER_DEFEKT_RANGBASIS | UD/VND, SG-U, RB, stabile 109-Umfärbung |
| XIX | RANGCODE_MATRIXWECHSEL | RC, RP, BF, echte Minimalität |
| XX | ABSPALTUNG_LABELALGEBRA | AQ/AK/APQ, BQ, AKF/IR |

Jeder Prüf-ZIP wurde im jeweiligen Bericht mit Referenzausgabe, POSIX-run.sh und frischer Entpackung unter PYTHONSAFEPATH=1 ausgeliefert. Die Rechenprüfungen sind **keine** unabhängige Gegenlese der Handableitungen. Die langen Berichte sollten nicht ungeprüft zusammengezogen werden; spätere exakte Sätze ersetzen manche älteren schwächeren Vorläufer, aber nicht die dort dokumentierten Gegenproben.

## 4. Wenn die Gegenlese trägt: Vorschlag für die nächste Forschungsphase (noch nicht begonnen)

1. **Nur ein allgemeiner Rest:** SG-U und AQ/AK mit P2/P4 kombinieren und den verbleibenden Affin-/Spurdefekt in echter Ausgabe bepreisen. Für die reinen kritischen Affin-Schnitte j3/j4 fehlen genau ein/zwei Produktdimensionen, sofern θ=0 und die restlichen Defekte getrennt gehalten werden. Das isoliert einen *konkreten* mathematischen Hebel; es ersetzt noch nicht den allgemeinen Defektpreis.
2. **Irreduzible Modulfrage statt weiterer Profile:** Über dem algebraischen Abschluss (binäre Labels) darf der kleinste Gegenzeuge voll irreduzibel sein. Welche Sektoren der universellen Quelle aus XVIII und welche Achsenprojektoren XV induzieren tatsächlich einen rechten Labelstabilisator? Ein echter nichttrivialer Idempotent würde eine Abspaltung erzwingen. Nicht den Transporterkern selbst vorschnell als invarianten Teil behandeln.
3. **Nur wenn neues Werkzeug:** 216/1068 konstruktiv verändern über mehrdimensionale neue Produktspannrichtungen, nicht feste Pfade oder einzelne/two Dreiecke oder die schon erledigten kleinen Rechtsquotienten. Der 216er ist ein ernstes irreduzibles Kontrollmodell, kein naher Beweis der exakten unteren Steigung.

**Empfehlung:** P1, P2, P3 zuerst gegenlesen (in dieser Reihenfolge). P4 ist der natürliche nächste allgemeine Angriff nach der Pause. Keine weitere automatische Fortsetzung von Dot, bis Justus dafür einen neuen Auftrag gibt.

— Ende der Übergabe —
