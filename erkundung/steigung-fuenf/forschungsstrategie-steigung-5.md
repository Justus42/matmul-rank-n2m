Außerhalb der Stufen, ungeprüft, kein Status.

**übernommen (Quelle)** — Strategiesynthese, von Justus am 11.12.2026 als Datei in den Begleitchat gegeben; das Modell nennt die Datei nicht, laut Text eine Synthese aus einer vorangegangenen Analyse mit ChatGPT. Unverändert bis auf diesen Kopf.

---

# N2M – Forschungsstrategie für eine Steigung über 4,9 bis hin zu 5

**Stand der Untersuchung:** 11. Dezember 2026  
**Repository:** [Justus42/matmul-rank-n2m](https://github.com/Justus42/matmul-rank-n2m)  
**Lesestand:** `main` @ [`ba4ed5fa9ba423ec9af3775d05f84b25a4863de9`](https://github.com/Justus42/matmul-rank-n2m/tree/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9)  
**Charakter:** Strategische Forschungssynthese außerhalb der Stufen. Kein neuer Projektstatus, keine Repo-Änderung, keine neue Lean-Prüfung.

## Kurzfassung

- Die formal abgesicherte allgemeine Steigung beträgt 63/13 ≈ 4,846154 über jedem Körper. Mit N0+ liegt bereits eine gegengelesene Prosaherleitung für 354/73 ≈ 4,849315 vor; ihre Formalisierung ist am Lesestand noch offen.
- Für eine Steigung über 4,9 muss das erzwungene Überschussbudget `x = 5r − 24m` gegenüber der neuen Prosaschranke mehr als verdoppelt werden. Ein weiterer kleiner LP-Schnitt genügt nicht als Forschungsstrategie.
- Die zentrale Limitation ist die fehlende globale Verträglichkeit der skalaren Defektbudgets. Die LP-Extremalprofile sind Zahlenhaushalte, keine tatsächlichen Brent-Verfahren. N0+ zeigt, dass sich geometrische Information durch zusätzliche Disjunktheit zurückgewinnen lässt, aber das neue Optimum weicht in andere Defektkoordinaten aus.
- Das bisherige Extremalprofil liegt bei positivem, linearem Split-Defekt Δ_A. Ein Abschluss des exakten Split-Falls allein würde die allgemeine Steigung nicht automatisch verbessern.
- Ein quantitativ hinreichendes Fernziel lautet `|Ω| ≤ m + c Δ_A` mit `1 ≤ c < 21/20`. Diese Aussage ist offen; aus ihr folgt mithilfe der bestehenden Buchhaltung eine Steigung strikt über 4,9. Für c = 1 folgt die volle Hopcroft–Kerr-Schranke.
- Fünf Moonshots werden vorgeschlagen: globale Sättigungsstabilität, gemeinsame A-/B-Defektstarrheit, defektstabile Operatorstarrheit, globale Syzygien und amortisierter Blockabbau. Die ersten drei haben Priorität.

---

## 1. Forschungsstand

Schreibe `R_K(m) = R_K(⟨3,2,m⟩)` für den exakten Tensorrang über einem Körper K und r für die Länge einer tatsächlichen exakten Zerlegung. Für m ≥ 3 ist die bekannte Hopcroft–Kerr-Obergrenze 5m.

| Untergrenze bzw. Ziel | Steigung | Einordnung am Lesestand |
|---|---:|---|
| Yang | 4,800000 | Literatur |
| 150/31 | 4,838710 | Lean-Zwischenstufe |
| 402/83 | 4,843373 | Lean-Zwischenstufe |
| 1647/340 | 4,844118 | Lean-Zwischenstufe |
| 63/13 | **4,846154** | Lean, Palomar |
| 354/73 | **4,849315** | Prosa, gegengelesen, exaktes Dualzertifikat |
| 4,9 | 4,900000 | offen |
| Hopcroft–Kerr | 5,000000 | offen |

Die formal abgesicherte Schranke ist `63m ≤ 13 R_K(m)`. Sie ist zusammen mit der Verbesserung von Yang um einen Term für m ≥ 12 im Palomar-Eintrag [PALOMAR-2026-12-10-000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1) registriert. Die Registrierung und maschinelle Prüfung sind keine menschliche Begutachtung und kein Neuheitszertifikat.

**N0+ (11. Dezember):** Die neue charakteristikfreie Paarraumzeile liefert nach der vorliegenden Herleitung und Gegenlesung

$$R_K(m)\ge\left\lceil\frac{354m}{73}\right\rceil.$$

Das ganzzahlige Dualzertifikat wurde im Begleitchat exakt nachgerechnet. Die Formalisierung der neuen Zeile und der zusätzlich verwendeten Eingänge ist am Lesestand noch nicht abgeschlossen. Die neue Schranke übertrifft auch 606/125 ≈ 4,848, die ältere Prosaschranke für Charakteristik ungleich zwei.

Repo-Quellen: [README](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/README.md), [Ergebnisse](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/ergebnisse/schranken-32m.md), [N0+-Herleitung](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/chatgpt-paarraumzeile.md), [Fable-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/pruefung-fable-n0plus-strata.md).

## 2. Die quantitative Hürde

Setze wie in der DIM-Abrechnung

$$x=5r-24m.$$

| Ziel | Erforderliches x/m |
|---|---:|
| Yang: 4,8 | 0 |
| 63/13 | 3/13 ≈ 0,230769 |
| 354/73 | 18/73 ≈ 0,246575 |
| 4,875 | 0,375 |
| 4,9 | 0,5 |
| 4,95 | 0,75 |
| 5 | 1 |

Das bisher nachgewiesene Überschussbudget müsste ungefähr verdoppelt werden, um 4,9 zu erreichen. Für strikt mehr als 4,9 ist x/m > 1/2 mit einem festen positiven Abstand zu erzwingen, nicht nur der Ausschluss eines einzelnen Gleichheitsprofils.

Die Steigung 5 ist besonders anspruchsvoll: Existierte über einem Körper auch nur ein einziges exaktes Verfahren mit weniger als 5k Produkten für ein festes k ≥ 3, ließe sich dieses durch horizontale Blockwiederholung beliebig oft einsetzen. Daher würde bereits eine asymptotische Steigung 5 für diesen Körper die vollständige Hopcroft–Kerr-Vermutung im Format ⟨3,2,m⟩ für m ≥ 3 entscheiden. Eine Steigung strikt über 4,9 ist ein eigenständiges, möglicherweise deutlich leichteres Zwischenziel.

---

## 3. Warum das bisherige Vorgehen nicht ausreicht

### 3.1 Skalare LP-Zeilen verlieren geometrische Information

Der erfolgreichste bisherige Weg besteht aus der Überführung einer exakten Brent-Zerlegung in einen bewegten Rahmen, der Identifikation von Kernräumen und Defekten, der Herleitung von Dimensionsungleichungen, linearer Optimierung und schließlich Lean-Formalisierung der Zertifikate.

Diese Strategie hat Yang verbessert. Ihre Limitation ist, dass bei der Ersetzung der geometrischen Objekte durch Dimensionen ihre wechselseitige Abhängigkeit teilweise verschwindet. Ein LP-Punkt kann alle eingetragenen Ungleichungen erfüllen, ohne von einem tatsächlichen Matrixmultiplikationsverfahren realisiert zu werden.

Das [Extremalprofil von Claude Code](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/claudecode-extremalprofil.md) zeigt erstmals sehr genau, wo die 63/13-Relaxation ihre schlechteste Stelle hat. Das vollständige LP hat einen einzigen Optimalpunkt. In ganzzahligen Einheiten:

| Größe | Extremalprofil bei m = 26 |
|---|---:|
| r | 126 |
| \|Ω\| (Rang-zwei-Terme) | 42 |
| \|Y\| (Rang-eins-Terme) | 84 |
| Δ_A | 12 |
| D_S | 12 |
| n = s = L | 15 |
| u = u_S | 6 |
| d = d_Ω = q | 3 |
| d_Y, g, e, h*, v | 0 |

**Wichtig:** Das ist kein konstruiertes Verfahren mit Rang 126, sondern ein zulässiger Zahlenhaushalt der Relaxation.

Die Konsequenz: Nicht bloß Gewichte verändern, sondern nach mathematischen Gründen suchen, warum die entsprechenden Räume ihre Budgets nicht gleichzeitig ausschöpfen können.

### 3.2 Der exakte Split-Fall ist nicht das allgemeine Problem

Sei ℓ = |Ω| und Δ_A der Überschuss der A-Split-Abflachung:

$$\Delta_A=\sum_t\operatorname{rk} A_t-6m.$$

Die fundamentale Bilanz lautet

$$r+\ell=6m+\Delta_A,$$

also

$$r=5m-(\ell-m-\Delta_A).$$

Die Ersparnis gegenüber Hopcroft–Kerr ist folglich genau ℓ − m − Δ_A. Wir müssen die Überschusszahl der Rang-zwei-Terme kontrollieren.

Das 63/13-LP hat seine schlechteste Stelle bei Δ_A/m = 6/13 ≈ 0,4615, nicht bei Δ_A = 0. Die untere Hüllkurve des vollständigen LP vor N0+ ist stückweise linear:

| Δ_A/m | minimale LP-Steigung |
|---:|---:|
| 0 | 44/9 ≈ 4,888889 |
| 2/27 | 263/54 ≈ 4,870370 |
| 1/12 | 409/84 ≈ 4,869048 |
| 3/8 | 543/112 ≈ 4,848214 |
| 141/346 | 1677/346 ≈ 4,846821 |
| **6/13** | **63/13 ≈ 4,846154** |
| 17/31 | 601/124 ≈ 4,846774 |
| 8/7 | 34/7 ≈ 4,857143 |
| 4 | 5 |

Damit würde selbst ein vollständiger Beweis von r ≥ 5m für Δ_A = 0 die allgemeine Steigung nicht automatisch verbessern. Der exakte Split-Fall ist ein wertvolles Labor, aber wir brauchen defektstabile Starrheit.

### 3.3 N0+ – ein erfolgreicher Eingriff und seine Grenze

N0+ verschärft

$$2s+B+R+2a''_S\le 3D_S+3\nu+u_S$$

zu

$$2s+B+R+2a''_S\le 3D_S+3\nu.$$

Der Gewinn kommt aus der Disjunktheit

$$(c_1^2W+c_1c_2W)\cap c_1U_S=0.$$

Ein schon im oberen Budget enthaltener Unterraum muss mit voller Dimension zusätzlich in der unteren Zählung berücksichtigt werden. Das ist das Muster einer echten strukturellen LP-Verstärkung.

Aber der neue optimale Zahlenhaushalt weicht unmittelbar aus:

| Größe, normiert auf m = 1 | Vor N0+ | Nach N0+ (ein optimaler Primalvektor) |
|---|---:|---:|
| r | 63/13 | 354/73 |
| g | 0 | 16/219 |
| v | 0 | 4/219 |
| d_Ω | 3/26 | 17/219 |
| q | 3/26 | 33/219 |
| Δ_A | 6/13 | 124/219 |
| δ_T | 3/26 | 80/219 |

Der Split-Defekt nimmt in diesem Primalvektor sogar zu. Vormals verschwindende Fehlergrößen werden positiv. Wir schließen einzelne günstige Defektkonfigurationen aus, aber noch nicht den Mechanismus, durch den Defekte einander ersetzen können.

### 3.4 Weitere bisherige Wege und ihre Limitationen

| Forschungsweg | Ertrag | Verbleibendes Hindernis |
|---|---|---|
| Quadratische Wachstumsketten | Kleinfallfilter, Steigungszeilen | Keine ausreichend starke globale Wachstumsschranke |
| Gerichtete Rangschranke (9) | Konditional 39/8 bei 2 ≠ 0 | Selbst 39/8 = 4,875 genügt nicht |
| Konik-Rahmen und Inzidenzen | Struktur der Rang-eins-Ergänzung | Lokale Inzidenzen erzwingen keine globale Biorthogonalität |
| Kern 24 über F₄ | Notwendige Kosten auf B-Seite | Defekt wird auf B verschoben, nicht ausgeschlossen |
| Rahmenlokalisierung (LR) | Kleine Pakete lokal reparierbar | Gemischte Rahmen nicht allgemein verlustfrei lokalisierbar |
| Operatorstarrheit I und II | Gemeinsame Operatoren, Quotienten- und Liftstruktur | Fehlende Stabilität für positiven Split-Defekt |
| Quadratische Pakete (V5) | Ausschluss kleiner Relationsträger | Überlappungen verhindern Summation |
| χ-Weg | Erklärung lokalen Schlupfs | Keine unabhängige neue Budgetgröße |
| Kompression | Exaktes Restriktions- und Gruppenkriterium | Ein Term Verlust gegenüber gewünschter Abbaurate |
| SAT und endliche Enumeration | Konkrete Ausschlüsse | Kein Mechanismus zur Skalierung in m |

Quellen: [Wegekarte](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/chatgpt-wegekarte-steigung-fuenf.md), [LR-Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-chatgpt-lr-ueberlappend.md), [Rahmenlokalisierung](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-chatgpt-rahmen-lokalisierung.md), [Rang-zwei-Spalten](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-chatgpt-rang-zwei-spalten.md), [Kompressionsrechnung](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/claudecode-zusammenlegen-ergaenzung.md).

### 3.5 Hesse-Prüfstein: ein wertvoller negativer Befund

Über F₇, F₁₃ und F₄₃ konnten lokale Blockdaten zur Hesse-Konfiguration konstruiert werden, welche die untersuchten Relationsbedingungen, die direkte Blocksumme und die geforderte Unabhängigkeit von zwölf Quotientenklassen modulo des lokalen Raums erfüllen. Dafür waren Dimensionen von W ab 14 nötig; kleine Dimensionen reichen nicht.

Das sind ausdrücklich keine vollständigen Brent-Verfahren und keine Widerlegung des Lift-Kernlemmas. Die lokale Modellierung erfasst weder die volle globale Einbettung noch die gemeinsamen Operatoren T,N. Sie zeigt aber, dass selbst recht starke lokale geometrische Bedingungen gefährliche Konfigurationen nicht ausschließen.

Wir haben damit einen nichttrivialen Prüfstein für neue globale Aussagen. HK-Positivkontrollen allein sind unzureichend: Sie erfüllen bereits ℓ ≤ m, und viele der neuen Zielungleichungen gelten an ihnen aus trivialen Dimensionsgründen.

Quellen: [Hesse-Prüfstein](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/claudecode-hesse-pruefstein.md), [Lesenotiz](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-claudecode-hesse-pruefstein.md), [Paketmessung](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-claudecode-paketmessung.md).

---

## 4. Eine quantitative Zielreduktion für eine Steigung über 4,9

**Hergeleitet (Prosa):** Gesucht ist eine universelle Kappe

$$\boxed{\ell\le m+c\Delta_A.}$$

Für c = 1 wäre die Hopcroft–Kerr-Untergrenze unmittelbar bewiesen. Für 4,9 genügt bereits eine schwächere Kappe.

Aus den bestehenden LP-Zeilen folgt

$$\begin{aligned}
x&=v+g+2d+2e+h^*,\\
u&\le g+d_\Omega+q,\\
q&\le g+d,\qquad d_\Omega\le d.
\end{aligned}$$

Dabei sind die Defektgrößen nichtnegativ. Die zweite Zeile folgt aus ℓ₀ = g + d_Ω + q − u ≥ 0. Somit

$$\begin{aligned}
\Delta_A&=g+u+d_\Omega+q\\
&\le 4(g+d)\\
&\le 4x.
\end{aligned}$$

Für c ≥ 1 ergeben die hypothetische Kappe und die Split-Identität

$$5m-r\le(c-1)\Delta_A\le4(c-1)(5r-24m).$$

Umstellen liefert

$$\boxed{\frac rm\ge5-\frac{4(c-1)}{1+20(c-1)}.}$$

| Hypothetische Kappe c | Hinreichende Steigung |
|---:|---:|
| 4/3 | 4,826087 |
| 7/6 | 4,846154 |
| 1,10 | 4,866667 |
| **1,05** | **4,900000** |
| 1,04 | 4,911111 |
| 1,02 | 4,942857 |
| 1 | 5 |

Ein konkretes Fernziel wäre demnach

$$\boxed{\ell\le m+\frac{26}{25}\Delta_A.}$$

Das ergäbe 221/45 ≈ 4,911111. Allgemein genügt c < 21/20, sofern c ≥ 1. Diese Konstanten sind hinreichend, nicht nachgewiesenermaßen notwendig. Eine Auswertung des vollständigen LP mit N0+ und zusätzlichen Kappen könnte für weniger strenge c bessere Werte liefern; ein solcher Lauf wurde für diese Synthese nicht durchgeführt.

**Offen:** Die universelle Kappe selbst. Es handelt sich nicht um eine neue unbedingte Ranguntergrenze.

---

## 5. Fünf Moonshot-Kandidaten

| Nr. | Ansatz | Forschungspriorität | Langfristiges Potenzial |
|---|---|---|---|
| M1 | Globale Sättigungsstabilität | sehr hoch | hoch |
| M2 | Gemeinsame A-/B-Defektstarrheit | sehr hoch | sehr hoch |
| M3 | Defektstabile Operatorstarrheit | hoch | sehr hoch |
| M4 | Globale Syzygien und Modulwachstum | mittel | sehr hoch |
| M5 | Amortisierter Blockabbau | mittel | sehr hoch |

Die Einstufung ist eine qualitative Forschungspriorisierung, keine statistische Erfolgsprognose.

### M1 – Globale Sättigungsstabilität des bewegten Rahmens

**Ausgangspunkt:** Extremalprofil-LP und Erfolg von N0+.

Die einzelnen notwendigen Bedingungen entstehen oft aus Einbettungen von Unterräumen. Am Extremalpunkt werden mehrere Einbettungen gleichzeitig zu Gleichheiten. Zu untersuchen ist die Verträglichkeit dieser Gleichheits- und Beinahe-Gleichheitsfälle in tatsächlichen Brent-Verfahren.

Beispielsweise:

$$D_S\le u+d+q,\qquad q\le g+d,\qquad d_\Omega\le d.$$

Können alle diese Budgets nahezu ausgeschöpft werden, ohne an einer anderen Stelle einen großen Verlust zu erzwingen?

**Neue Idee:** Ein gemeinsamer quantitativer Stabilitätssatz für mehrere Sättigungsbedingungen. Ein Ansatzpunkt ist die gemeinsame Abrechnung der nichtnegativen Schlupfgrößen

$$\begin{aligned}
\sigma_1&=u+d+q-D_S,\\
\sigma_2&=g+d-q,\\
\sigma_3&=d-d_\Omega.
\end{aligned}$$

Gesucht ist eine neue Ungleichung, welche diese Größen und die Rückkehrdefekte miteinander koppelt. Die genaue Form sollte das aktualisierte Extremalprofil-LP vorgeben, nicht umgekehrt.

**Quantitatives Ziel:** Die bereits hergeleitete gewichtete Schranke lautet

$$73x\ge18m+140e+55h^*+5a''_S.$$

Für x ≥ m/2 muss der rechte Zusatz jenseits der 18m insgesamt mindestens 18,5m betragen; für eine strikt größere Steigung entsprechend mehr. Diese Zusatzlast kann durch bestehende positive Restgrößen und neue gekoppelte Schlupfterme entstehen.

N0+ hat gezeigt, dass einzelne zusätzliche Disjunktheiten aus der Brent-Identität einen ganzen Extremalpunkt abschneiden können. Nun sollte der gesamte noch zulässige Bereich r/m ≤ 4,9 untersucht werden, nicht nur eine Ecke.

**Methodentransfer:** Die CA-Forschung und der Ansatz von Grishin und Zabokritskiy, *Quantitative tiling stability from quadratic discrepancy in Hamming spaces*, liefern die konzeptionelle Parallele: lokale Abweichungen werden durch eine globale Diskrepanzgröße gekoppelt. In N2M wäre das Analogon ein Schnittdefekt, ein Rangdefekt eines globalen Operators oder die Homologie eines Komplexes. Positive reelle Quadratsummen dürfen nicht unbesehen auf beliebige Körper übertragen werden; erforderlich ist eine charakteristikfreie Rang- oder Dimensionsidentität.

**Erster Forschungsauftrag:** Aktualisiere das vollständige LP mit N0+, bestimme die kritische Region für x ≤ m/2, und suche eine einzige gemeinsame Brent-Rangidentität, die mindestens zwei der bisher getrennt abgerechneten Sättigungsbedingungen koppelt.

**Abbruchregel:** Keine Fortsetzung, wenn die vorgeschlagene neue Zeile nur den alten 63/13-Punkt ausschließt oder das neue LP-Optimum geringfügig verschiebt, ohne einen Weg zur gesamten kritischen Region zu eröffnen.

### M2 – Gemeinsame A-/B-Defektstarrheit

**Ausgangspunkt:** Split-Flattening-Bilanzen, Konik-Rahmen, Rang-zwei-B-Spalten, Kern 24 über F₄.

Bisherige A-seitige Analysen erzwingen oft zusätzliche notwendige Kosten auf der B-Seite. Der Defekt verschwindet dabei nicht, sondern wandert. Für den F₄-Kern mit m = 24 erzwingt die B2-Abschätzung mindestens sechs Rang-zwei-B-Spalten, also unter den Rahmenhypothesen Δ_B ≥ 6. Das ergibt noch keinen Widerspruch.

**Neue Idee:** Beide Split-Abflachungen derselben Zerlegung gleichzeitig analysieren. Seien n_{ij} die Anzahlen der Summanden mit rk A_t = i und rk B_t = j für i,j ∈ {1,2}. Dann gilt bei nichtverschwindenden Summanden

$$\ell_A=n_{21}+n_{22},\qquad \ell_B=n_{12}+n_{22}.$$

Der Typ (2,2) tritt auf beiden Seiten gleichzeitig auf. Aus den beiden Split-Bilanzen folgt

$$\ell_A-\Delta_A=\ell_B-\Delta_B=6m-r.$$

Die scheinbar unterschiedlichen Probleme besitzen also dieselbe zu kontrollierende Überschussgröße.

Der Moonshot besteht darin, eine Kreuzrangabschätzung zu beweisen, bei der ein struktureller Defekt auf einer Seite nicht kostenlos auf der anderen Seite kompensiert werden kann. Ein mögliches Endziel wäre

$$\min\{\Delta_A,\Delta_B\}\ge C(5m-r)$$

mit einer hinreichend großen universellen Konstanten C und geeigneten oberen Defektbudgets. Die A-seitige Zielfassung Δ_A ≥ C(5m−r) entspricht für C > 0 der Kappe ℓ_A ≤ m + (1+1/C)Δ_A; C > 20 genügt nach Abschnitt 4. Eine gemeinsame Min-Schranke ist stärker als die bloße A-Kappe.

Eine bloße Transposition der A-Abschätzungen löst das Problem nicht: Die Faktoren besitzen unterschiedliche Dimensionen und der bewegte Rahmen muss jeweils neu gerechtfertigt werden.

**Erster Forschungsauftrag:** Konstruiere eine gemeinsame Normalform beider Split-Abflachungen mit den vier Termtypen n₁₁, n₁₂, n₂₁, n₂₂. Suche einen einzigen Kreuzraum, der A- und B-Fehler erfasst und dessen Dimension nicht doppelt belastet werden kann.

**Abbruchregel:** Entsteht nur eine untere Schranke für Δ_B ohne Rückwirkung auf A oder r, ist das eine Wiederholung des Kern-24-Problems.

### M3 – Defektstabile globale Operatorstarrheit

**Ausgangspunkt:** Gemeinsame Operatoren T,N, symmetrisches Lift-Büschel, globaler Quotientenoperator.

Im exakten Split-Fall entsteht aus der Y-Basis ein Begleitoperator

$$K=\begin{pmatrix}T&I\\-N&0\end{pmatrix}.$$

Die zusätzliche Symmetrie des Lift-Büschels führt zu

$$\mathcal S(F^\ell)\subseteq\Gamma^2H_\infty\otimes W.$$

Alle rechten Minimalindizes sind mindestens zwei. Minimalindizes zwei entsprechen vollständigen quadratischen Paketen; h₂ zählt diese Pakete.

Die hergeleitete Zwischenbilanz lautet

$$7r\ge34m+4\eta-h_2.$$

Selbst h₂ = 0 ergibt aus dieser Zeile alleine (ohne einen positiven η-Beitrag) lediglich r ≥ (34/7)m ≈ 4,857143m. Wir müssen nicht nur quadratische Pakete ausschließen, sondern die gesamte generische Rechtsnullität h des Büschels kontrollieren. Das starke ursprüngliche Ziel h ≤ η würde im exakten Split-Fall r ≥ 5m ergeben.

**Neue Idee:** Störung statt perfekter Starrheit. Die Operatoridentitäten sollen auf Δ_A > 0 erweitert werden. Die nicht mehr exakt geltenden Identitäten werden durch einen gemeinsamen Störraum ersetzt, dessen Rang quantitativ durch Δ_A kontrolliert sein muss.

Ein mögliches Fernziel besteht aus den beiden hypothetischen Abschätzungen

$$h\ge2(\ell-m)+\eta-a\Delta_A$$

und

$$h\le\eta+b\Delta_A.$$

Gemeinsam würden sie

$$\ell\le m+\frac{a+b}{2}\Delta_A$$

implizieren. Für (a+b)/2 zwischen 1 und 21/20 greift Abschnitt 4; für (a+b)/2 ≤ 1 folgt bereits die stärkere HK-Schranke. Insbesondere wäre a+b < 2,1 hinreichend, um über 4,9 zu gelangen. Dieses Konstantenbudget ist ein Prüfziel, kein belegtes Störlemma.

**Methodentransfer:** Beschränkte Rangstörungen von Matrizenbüscheln, Kronecker-Invarianten und Vervollständigung. Literaturkandidaten aus der ursprünglichen Analyse:

- [Bounded Rank Perturbations of Quasi-Regular Pencils Over Arbitrary Fields](https://epubs.siam.org/doi/full/10.1137/22M1504068).
- [Bounded rank perturbations of matrix pencils without nontrivial invariant factors](https://www.tandfonline.com/doi/abs/10.1080/03081087.2023.2277210).
- [Minimal rank perturbations of matrix pencils](https://www.sciencedirect.com/science/article/pii/S002437952500103X).

Diese Arbeiten sind methodische Anknüpfungspunkte, keine bereits verifizierten Anwendungen auf die Brent-Struktur.

**Verhältnis zum χ-Weg:** Nicht erneut eröffnen. Die Gegenlesung zeigt, dass χ lediglich eine Umschreibung des bestehenden Schlupfs ist und zudem von der gewählten Paketbasis abhängt. Wir benötigen eine basisunabhängige Invariante, die tatsächlich die gemeinsamen Operatoren T,N benutzt. Der Hesse-Prüfstein soll dabei als negative Kontrolle für zu schwache lokale Bedingungen dienen.

**Erster Forschungsauftrag:** Konstruiere für positiven Split-Defekt einen gemeinsamen Quotientenoperator oder ein augmentiertes Lift-Büschel und bestimme den exakten Rang der Störung. Noch keine Klassifikation aller Minimalindizes.

**Abbruchregel:** Ist die Störung nur mit einem zu großen Vielfachen von Δ_A kontrollierbar, quantifiziere diesen Verlust. Kein technisch umfangreicher Stabilitätssatz ohne ausreichenden asymptotischen Ertrag.

Repo-Quellen: [Operatorstarrheit I](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md), [Lift-Kernlemma, Gegenlesung](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-fable-moonshot-lift-kernlemma.md), [Globale Operatorstarrheit II](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md), [χ-Abschluss](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-fable-schnittterm-chi.md), [V5-Summierbarkeit](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-fuenf/pruefung-chatgpt-vd0-summierbarkeit.md).

### M4 – Globale Syzygien und Hilbert-Funktionswachstum

**Ausgangspunkt:** Quadratische Wachstumsketten, Koszul-Identitäten, Rückkehrlemma, fehlende Summierbarkeit der Pakete.

Bisher betrachtet die Forschung oft einzeln erzeugte Räume

$$H,\ HP_1,\ HP_2,\ HP_3$$

und kontrolliert ihr Wachstum, ihre Schnitte und ihre Rückkehr in andere Räume. Das ist bereits eine Art Modulrechnung, aber überwiegend in Form isolierter Dimensionsungleichungen.

**Neue Idee:** Die gesamte Multiplikations- und Relationsstruktur als graduierten Modul oder als geeigneten Komplex organisieren. Syzygien sollen erfassen, welche scheinbar unabhängigen lokalen Relationen tatsächlich zusammenhängen.

Die bisherige Paketsummation scheitert an

$$b_{I\cup J}=b_I+b_J-\chi(I,J).$$

Lokale Beiträge sind wegen gemeinsamer Blockpunkte nicht additiv; χ selbst ist keine geeignete neue globale Invariante. Der Syzygienansatz würde Überlappungen nicht nachträglich abziehen, sondern von Anfang an als Teil der globalen Relationsstruktur behandeln.

Gesucht wäre beispielsweise ein Satz, der genügend Wachstum erzwingt, sobald eine große Zahl unabhängiger Rückkehrrelationen vorhanden ist.

**Warum dies mehr sein muss als eine Koszul-Abflachung:** Nach der bisherigen Wegekarte liegt über ℂ die asymptotische Grenzrangdecke unseres Formats bei höchstens 14/3 < 4,9. Eine reine grenzrangfeste Untergrenzenmethode kann deshalb das Ziel nicht erreichen. Der Komplex muss aus einer tatsächlichen exakten Zerlegung und ihrer Brent-Biorthogonalität entstehen, nicht allein aus dem Ausgangstensor und einer auch unter Degenerationen stabilen Rangbedingung.

**Konkreter Anschluss:** Die neue Strata-Gegenlesung liefert charakteristikfrei

$$3m+2v+7d_Y+19e+6h^*+2\nu\le10x+5d_\Omega+\delta_T.$$

Die Rückkehrgröße δ_T ist ein interessanter Träger fehlender Information. Der in der N0+-Rohausgabe angegebene optimale Primalvektor erfüllt auch diese neue Zeile: bei m = 1 stehen 681/219 ≤ 705/219. A1* allein schneidet diesen Punkt also nicht ab. Es braucht eine stärkere Kontrolle von δ_T oder seine Kopplung mit anderen Fehlergrößen.

**Erster Forschungsauftrag:** Formuliere den Rückkehrdefekt δ_T als Kern-, Quotienten- oder Homologiedimension eines konkreten exakten Komplexes. Prüfe, ob die nächste Syzygienschicht eine zusätzliche, in m skalierende Beschränkung ergibt.

**Abbruchregel:** Ist die Modul- oder Komplexnotation nur eine Umformulierung von Q20, RET-v oder den bestehenden DIM-Zeilen, wird dieser Ansatz nicht weiterverfolgt.

### M5 – Amortisierter Blockabbau mit Defektpotential

**Ausgangspunkt:** Kompressionsversuche, A₉→A₈-Restriktion, LR und Suche nach einer globalen Induktionsmethode.

| Restriktion | Gewünschter Gewinn | Beobachtetes Muster bei nicht blockzerfallenden HK-Referenzen |
|---|---:|---:|
| 1 Spalte entfernen | 5 | 4 |
| 2 Spalten entfernen | 10 | 9 |
| 3 Spalten entfernen | 15 | 14 |
| 4 Spalten entfernen | 20 | 19 |
| 5 Spalten entfernen | 25 | 24 |

Bei echten direkten Summen kann der volle Gewinn 5k auftreten. Die ergänzende Suche mit Zusammenlegen konnte den fehlenden Term in den untersuchten Fällen nicht zurückgewinnen. Für HK8 wurden 6946 zulässige Restriktionen der verwendeten Kandidatenliste ausgewertet. Das ist keine Vollständigkeit über alle Restriktionen oder Körper hinweg.

**Neue Idee:** Möglicherweise ist der lokale Induktionsschritt zu stark gewählt. Wenn eine Restriktion fester Breite k immer mindestens 5k−1 Produkte einspart, genügt bereits k = 11:

$$\frac{5k-1}{k}=\frac{54}{11}\approx4,909091.$$

Eine solche universelle Abbauregel bis zu beschränkter Restbreite würde nach Iteration eine asymptotische Ranguntergrenze mit dieser Rate und einem O(1)-Randverlust liefern. Für eine streng kleinere Rate α > 4,9 folgt die reine Schranke r ≥ αm für hinreichend große m; eine geeignete zusätzliche Blockwiederholungsargumentation kann die asymptotische Schranke auf alle Breiten übertragen.

Noch allgemeiner wäre eine amortisierte Ungleichung mit einem nichtnegativen Defektpotential Φ:

$$g\ge\alpha k+\Phi(\mathcal A)-\Phi(\mathcal A'),\qquad \alpha>4,9.$$

Hier ist g die tatsächliche Einsparung und A' das restringierte Verfahren. Bei wiederholter Anwendung teleskopieren die Potentialdifferenzen. Bei beschränkter Restbreite und kontrolliertem Restpotential folgt eine asymptotische Steigung mindestens α. Das zentrale offene Lemma ist die Existenz einer solchen Restriktion für jedes relevante Verfahren.

**Methodentransfer:** Exakte Substitution, eingeschränkte Rangadditivität, Randtensoren. Allgemeine Rangadditivität darf nicht vorausgesetzt werden: Shitovs Gegenbeispiele widerlegen Strassens allgemeine Direktsummenvermutung ([A counterexample to Strassen's direct sum conjecture](https://arxiv.org/abs/1712.08433)). Die spezielle horizontale Blockstruktur unserer Matrixmultiplikation müsste im Beweis wesentlich benutzt werden. Ein weiterer Literaturhinweis aus der ursprünglichen Analyse ist *Exact Rank of the One-Layer Boundary of Matrix Multiplication* (Fan und Wang, 6. Dezember 2026): Eliminations- und Slice-Argumente für Randtensoren könnten als Inspiration für kontrollierte Randkosten dienen; ein unmittelbarer Transfer ist nicht nachgewiesen.

**Erster Forschungsauftrag:** Prüfe, ob der beobachtete Verlust 5k−1 durch eine einzige globale Randrelation erklärt werden kann. Suche eine strukturelle Erweiterung für Blockbreiten k ≥ 11 oder ein geeignetes Defektpotential.

**Abbruchregel:** Keine bloße Wiederholung der HK-Kompressionsmessungen. Ein weiterer Auftrag ist nur sinnvoll, wenn eine mathematische Aussage über beliebige Verfahren oder eine skalierende Klasse von Verfahren formuliert wird.

---

## 6. Methodentransfers und externe Forschung

| Forschungsgebiet | Übertragbares Werkzeug | Relevanz |
|---|---|---|
| Matrizenbüschel / Kronecker-Theorie | Rangstörungen, Minimalindizes, Vervollständigung | sehr hoch |
| Extremale Kombinatorik / CA-Forschung | Quantitative Stabilität, globale Defektidentitäten | sehr hoch |
| Kommutative Algebra | Syzygien, Hilbert-Funktionen, Modulwachstum | hoch |
| Darstellungen von Algebren | Gemeinsame Operatoren, invariante Quotientenräume | hoch |
| Exakte Substitution | Amortisierte Restriktion, Randkosten | hoch |
| Rangadditivität | Lokale Reparatur, gemischte Rahmen | mittel |
| Endliche projektive Geometrie | Anspruchsvolle Prüfsteine | mittel |
| Border-Apolarität | Geometrische Teilwerkzeuge | gering als eigenständiger Weg |

### 6.1 Parallelen zur Covering-Arrays-Forschung

| Covering Arrays | N2M |
|---|---|
| Lokale Würfeldefekte | Lokale Raum- und Rückkehrdefekte |
| Überlappende Würfel | Überlappende Paketträger |
| Globale Realisierbarkeit | Globale Brent-Biorthogonalität |
| Spektrale Kopplung | Gemeinsame Operatoridentitäten |
| Skalierender Überschuss | Skalierendes Rangbudget |

In beiden Projekten besteht die Schwierigkeit weniger darin, weitere lokale Bedingungen zu finden. Entscheidend ist, nachzuweisen, dass diese Bedingungen über ein großes System nicht unabhängig voneinander realisiert werden können.

Eine ausgeschriebene globale spektrale Identität im CA-Projekt sollte gezielt auf ihre Übertragbarkeit in die Operator- und Modulstruktur von N2M untersucht werden. Ein Transfer ist noch nicht bewiesen und muss insbesondere in Charakteristik zwei überprüft werden.

### 6.2 Konkurrenz und externe Ansätze

Die ursprüngliche Recherche ordnete Lluis Erikssons Arbeit *Primal-Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of ⟨3,2,m⟩* (10. Dezember 2026) als Analyse des bewegten Rahmens des Repos ein: Paritätsverschärfungen, LP-Optimalitätszertifikate sowie eine Konstruktion der allgemeinen HK-Obergrenze. Die dort untersuchten Steigungen lagen laut dieser Recherche im Bereich 63/13 bis 606/125. Für das Ziel über 4,9 wurde kein grundlegend neuer Mechanismus identifiziert. Paritätsideen bleiben für Einzelwerte wertvoll, während N0+ bereits eine darüber hinausgehende Prosaschranke liefert.

**Quellenhinweis:** Die externen Literaturhinweise in dieser Datei sind aus der vorangegangenen Analyse übernommen. Für die Dateizusammenstellung wurden die externen Volltexte und die bibliographischen Angaben nicht erneut verifiziert; die Einordnung externer Neuheit und Konkurrenz ist daher als vorläufig zu behandeln. Die verlinkten Repo-Quellen sind der primäre Beleg für die mathematische Diagnose.

---

## 7. Was nicht weiter verfolgt werden sollte

| Ansatz | Entscheidung |
|---|---|
| Reine Umgewichtung vorhandener LP-Zeilen | abschließen |
| χ als eigenständige Defektgröße | ablegen |
| Weitere lokale Hesse-Ausschlüsse ohne T,N | nicht verfolgen |
| Große SAT-Suche am Kern 24 ohne neue Struktur | zurückstellen |
| Ungezielte Enumeration von immer mehr m | zurückstellen |
| Reine Grenzrangmethoden | als Hauptweg ausschließen |
| Weitere HK-Positivkontrollen ohne schwierige Negativkontrollen | reduzieren |
| Kleinfallanalyse A₁₀/A₁₁ | separat, wenn struktureller Ertrag oder konkreter Rangabschluss möglich ist |

Einzelwertforschung und Steigungsforschung sollten getrennte Erfolgskriterien besitzen. Ein Abschluss von m = 9,10,11 wäre ein wichtiger Erfolg, aber kein unmittelbarer Beweis für eine bessere asymptotische Steigung. Umgekehrt kann eine neue allgemeine Steigung wertvoll sein, obwohl sie zunächst keinen weiteren exakten Rang bestimmt.

## 8. Empfohlene Organisation der Forschungsarbeit

| Moonshot | Vorgeschlagener Anteil am Steigungsbudget | Besetzung | Erster Kontrollpunkt |
|---|---:|---|---|
| M1 – Sättigungsstabilität | 30 % | Claude Code + ChatGPT | Neue Zeile für die kritische Region bis 4,9 |
| M2 – A-/B-Starrheit | 25 % | Fable + Astra | Gemeinsame Kreuzraumidentität |
| M3 – Operatorstarrheit | 25 % | ChatGPT + Fable | Störsatz für Δ_A > 0 |
| M4 – Syzygien | 10 % | Gemini + Astra | Neue globale Invariante für Rückkehrdefekte |
| M5 – Blockabbau | 10 % | Fable + Claude Code | Strukturlemma für konstante Randkosten |

Diese Verteilung ist ein Vorschlag, kein bereits abgestimmter Arbeitsplan oder eine Erfolgswahrscheinlichkeit. Parallel sollte die Formalisierung von N0+ gesichert werden.

Ich würde zunächst M1, M2 und M3 eröffnen, M4 und M5 als methodisch unabhängige Alternativen bereithalten. M1 hat den unmittelbarsten Anschluss an den bisherigen Erfolg. M2 ist der konzeptionell interessanteste neue Angriff. M3 bietet die stärkste Perspektive auf einen allgemeinen Starrheitssatz, braucht aber dringend eine Stabilisierung außerhalb des exakten Split-Falls.

## 9. Gesamteinschätzung

1. Die bisherige Methode stagniert nicht aus Mangel an weiteren lokalen Bedingungen, sondern weil ihre Relaxationen die gleichzeitige Ausschöpfung verschiedener Defektbudgets gestatten, ohne deren vollständige geometrische Verträglichkeit zu verlangen.
2. Die Steigung 4,9 ist als eigenständiges Zwischenziel zu behandeln. Wir müssen nicht sofort sämtliche quadratischen Pakete ausschließen, die vollständige Lokalisierung beweisen oder die exakte HK-Struktur aller Verfahren klassifizieren. Eine hinreichend scharfe globale Stabilitätsaussage genügt.
3. Der stärkste Weg zur langfristigen Lösung ist wahrscheinlich die Verbindung von Split-Flattening, gemeinsamen Operatoren und quantitativer Defektstabilität.

Die angestrebte logische Kette lautet:

`Exakte Brent-Zerlegung → bewegter Rahmen + Split-Flattening → gemeinsame globale Defektidentität → quantitative Stabilität (>4,9) → vollständige Starrheit (5).`

Das zentrale Fernziel sollte lauten:

$$\boxed{\ell-m\le(1+\varepsilon)\Delta_A,\qquad 0\le\varepsilon<1/20.}$$

Das ist eine präzise, überprüfbare und in m skalierende Zielaussage, die mit der bestehenden Buchhaltung über 4,9 führen würde. Für ε = 0 folgt sogar die vollständige HK-Untergrenze.

---

## 10. Lesebasis, Umfang und Grenzen

Die vorangegangene Untersuchung wertete gezielt die einschlägigen aktuellen Forschungsberichte, Extremalprofil-Rechnungen, Gegenlesungen und negativen Ergebnisse des angegebenen Commits aus. Weitere zentrale Belege:

- [Grenzanalyse der Steigungszeilen](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md).
- [Vergleich der Forschungsrichtungen](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/vergleich-forschungsrichtung.md).
- [N0+-Lesenotiz und Dualzertifikat](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/steigung-150-31/quadratisch/pruefung-chatgpt-paarraumzeile.md).
- [Trägertabellen Δ_A = 0](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/claudecode-traeger-deltaA0.md).
- [Kompression](https://github.com/Justus42/matmul-rank-n2m/blob/ba4ed5fa9ba423ec9af3775d05f84b25a4863de9/erkundung/chatgpt-kompression.md).

Keine vollständige Zeilenprüfung sämtlicher Repo-Dateien oder externer Volltexte. Die neue Zielreduktion zur Split-Kappe, das Störkonstantenbudget und die Abbaurate sind algebraische Implikationen unter ausdrücklich offenen Voraussetzungen. Die Moonshots sind Forschungsprogramme, keine neuen bewiesenen Rangschranken. Die Rangfolgen, Prioritäten und Arbeitsaufteilung sind eigene strategische Vorschläge. Für diese Synthese wurden keine neuen LP-Läufe oder Lean-Prüfungen vorgenommen und das Repository nicht verändert.
