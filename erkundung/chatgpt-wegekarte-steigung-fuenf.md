Außerhalb der Stufen, ungeprüft, kein Status.

# Wegekarte zur Steigung 5 für ⟨3,2,m⟩

**Lesestand:** `main` @ [`6e60df42eace5db1bfa4c88644232f8be127f2e6`](https://github.com/Justus42/matmul-rank-n2m/tree/6e60df42eace5db1bfa4c88644232f8be127f2e6), 07.12.2026. Nur lesender Zugriff; kein Lean-Lauf, keine Änderung des Repos. Lesetiefe und Quellenkritik am Ende.

## Kurzfassung

**hergeleitet (Prosa)** — Z1, Z2 und Z3 sind hier als mathematische Ziele äquivalent: Ein einziger exakter Baustein unter 5k würde durch Wiederholung sogar jede asymptotische Steigung 5 ausschließen. Auch Z2 auf einer unbeschränkten Restklasse genügt für Z3 überall.
**übernommen (Quelle)** — Die heutige homogene LP-Abrechnung endet bei 591/122 (alle Körper) bzw. 606/125 (2 ≠ 0); das sind keine Grenzen der exakten Substitutionsmethode als solcher.
**hergeleitet (Prosa)** — Reine grenzrangfeste Verfahren sind über ℂ durch 14/3 < 5 asymptotisch ausgeschlossen; exakte Substitution und ergänzte Blockorthogonalität sind davon nicht betroffen.
**übernommen (Quelle)** — (9) ist der konkreteste nächste Hebel für 39/8 bei 2 ≠ 0; in Charakteristik 2 fehlen zusätzlich Diagonalkern- und Fehlerkopplungskontrolle.
**hergeleitet (Prosa)** — Für 5 braucht es eine strukturelle Kontrolle des gesamten Defizits n−g−d−e, eine globale Blockzählung ℓ≤m+Δ_A oder einen verlustfreien Abbau um 5k Terme für k Spalten.
**offen** — Keine dieser globalen Aussagen ist derzeit verfügbar. Die nächste Koszul-Schicht und die Trägergeometrie können neue Kopplungen liefern, nicht bloß neue Gewichte für alte Zeilen.
**hergeleitet (Prosa)** — Empfehlung: Stufe 14 absichern; 39/8 als messbares nächstes Hauptziel, 5 als Fernziel; Kleinprofile und Blockgeometrie auf wiederverwendbare Struktur statt bloße Fallzahlreduktion ausrichten.

## Wegtabelle

**übernommen (Quelle)** — Erreichte Werte gemäß Lesestand. **hergeleitet (Prosa)** — „Obergrenze“ bezeichnet die Grenze des jeweils präzisierten Werkzeugs, nicht eine obere Schranke für den tatsächlichen Rang. a = allgemeiner Ausschluss für dieses Werkzeug; b = feste Relaxation; c = keine allgemeine Grenze bekannt, lediglich fehlender Fortschritt. Wo ein Ansatz mehrere Varianten hat, werden sie getrennt. „Keines“ bedeutet keines von Z1–Z3; „Z3 prinzipiell“ ist ausdrücklich keine Erfolgsvorhersage. Die drei Ziele sind nach §4 äquivalent.

| Weg | beste Steigung im Repo | Obergrenze des Weges | Art der Grenze (a/b/c) | Beleg (Datei und Abschnitt oder Quelle) | erreichbar höchstens Z1/Z2/Z3 |
|---|---|---|---|---|---|
| Exakte Substitution, **heutige homogene skalare Zeilen**, alle Körper | 1647/340 in explorativem Lean; 591/122 in Prosa | 591/122 | b | Grenzanalyse §2, Anhang A; Ecke §5.5 | keines mit diesen Zeilen |
| Dieselbe Relaxation, 2 ≠ 0 | 606/125 | 606/125 | b | Grenzanalyse §2 und Anhang A | keines mit diesen Zeilen |
| Erweiterte exakte Substitution mit echter neuer Defektkopplung | s. vorherige Zeilen | keine bekannte unter 5 | c | Grenzanalyse §§3–5; Bauplan | Z3 prinzipiell |
| Gerichtete Ränge, (9) zusätzlich, 2 ≠ 0 | 606/125 unbedingt; 39/8 konditional | 39/8 im um (9) erweiterten LP | b | Grenzanalyse §5.1; R8 §C; Fable §3 | keines im erweiterten LP |
| (9) zusätzlich, 2 = 0, ohne weitere neue Kopplungen | 591/122 unbedingt; 165/34 konditional | 165/34 | b | Grenzanalyse §5.1 | keines |
| Relative projektive Verluste, gekoppelt mit globalen Stabilisatorblöcken und Ketten | Teilfälle, 606/125 bei 2 ≠ 0 | keine allgemeine Grenze unter 5 bekannt | c | R8 §§B.2–B.7; AG §§2,4,5; V-R9 | Z3 prinzipiell |
| Nächste Koszul-Schicht innerhalb einer exakten Zerlegung | keine neue unbedingte Steigung; neue Identitäten | keine bekannte; Identitäten allein genügen nicht | c | Grenzanalyse §5.2; AG-Empirie §3 | Z3 prinzipiell |
| Gewöhnliche lineare Abflachung des Ausgangstensors | 3 | 3 (maximale gewöhnliche Abflachungsdimension) | a | Tensorformat 6 × 2m × 3m, m≥3 | keines |
| Koszul-Abflachung auf dem ersten Faktor des Ausgangstensors, ggf. Projektion | bis höchstens 4 nach Dimensionsbudget | 4 | a | §3.3, eigene Dimensionsrechnung; PDF S.19 | keines |
| Alle reinen grenzrangfesten Ranguntergrenzen (auch Border-Apolarität) über ℂ | keine projektinterne Steigung über der Grenzrangdecke | asymptotisch ≤14/3 | a | CHL 2023; §3.2 | keines |
| Split-Flattening als bloße Rangsumme | r≥3m, Δ_A≥0 | 3 allein | a | §3.4; S7 §2 | keines |
| Split-Flattening plus exakte Gram-/Blockkopplung, Δ_A beliebig | kleine Δ_A-Zweige; N0/N1 tragen 1647/340 mit übriger Buchhaltung | keine bekannte allgemeine Grenze unter 5 | c | Blockberichte A/B; Ecke §5; Radar-Transfer §2 | Z3 prinzipiell |
| Spezieller Blockweg über dim W₀≥2ℓ | kein allgemeiner Satz | gewünschte Hilfsungleichung falsch, auch mit linearer Lücke | a | `abflachung-bloecke/allgemein/antwort.md` A, Gegenbeispiel | keines über diese Hilfsungleichung |
| Moduldefekt-M3 in der uneingeschränkten Form η≤d | keine | explizites Gegenverfahren | a | `versuche/V-M3-moduldefekt.md` | keines über M3 in dieser Form |
| Restprofile / feste Verbesserung von Yang, m≡2,3 mod 5 und weitere Klassen | 24/5, mit konstantem Zuschlag | 24/5 für die konkrete Aussagefamilie (keine Aussage über die Gesamtmethode) | b | `ergebnisse/schranke-familie*.md`; Stufe14 §2 | keines mit festem Yang-Zuschlag |
| Strukturelle Kleinfallanalyse und mögliche Induktion mit variablem Defizit | exakte Werte bis m=8, weitere Restfälle | keine bekannte allgemeine Grenze unter 5 | c | Lagebild; Restprofile §0; S7/S10 | Z3 bei globaler Abbauaussage |
| SAT/exakte algebraische Suche auf fester Instanz | lokale Ausschlüsse, keine allgemeine Steigung | endlicher Parameterbereich des jeweiligen Laufs | b | Blockberichte; Restprofile; §1.6 | keines durch endlich viele Instanzen allein |
| Flip-Graph, lokale Suche, Empirie echter Verfahren | obere Schranke 5, kein neuer unterer Steigungssatz | keine bekannte Vollständigkeit; Stichproben | c | AG-Empirie; AG-Kurzverfahren; Fable §4 | keine positive Z-Stärke allein; ein Gegenfund entscheidet alle negativ |

## 1. Bestandsaufnahme (Kontrollpunkt 1)

### 1.1 Gemeinsamer Rahmen und Stand der Aussagen

**übernommen (Quelle)** — Sei R_K(m)=R_K(⟨3,2,m⟩). Hopcroft–Kerr geben R_K(m)≤5m für m≥3. Yangs Untergrenze ist ⌈(24m+2)/5⌉ für m≥3 über jedem Körper. Das Projekt behandelt exakte bilineare Zerlegungen (Brent-Gleichungen), nicht den Grenzrang. Der bewegte Rahmen wird aus einem tatsächlichen Verfahren über einem geeigneten Erweiterungskörper gewonnen (SC/FE); Länge und Tensoridentität bleiben erhalten. Die Größen der verschiedenen Texte dürfen nur nach Abgleich der Definitionen identifiziert werden. Insbesondere bezeichnet R in einigen LP-Zeilen einen gerichteten Fehlerrang, nicht R_K(m); e in älteren Familienarbeiten ist nicht notwendig e der neuen DIM-Abrechnung.

**übernommen (Quelle)** — Lesestand nach `STATUS.md`, ausschließlich Tabelle Hauptergebnisse, und `ergebnisse/`:

| Aussage | Einordnung gemäß den zugelassenen Quellen |
|---|---|
| B-034: R_K(⟨4,2,4⟩)=26 | geprüft; anderes Format |
| B-035: R_K(7)=35 | geprüft |
| B-036: R_K(5k+2)≥24k+11, k≥1 | geprüft |
| B-037: R_K(5k+3)≥24k+16, k≥2 | geprüft; k=1 separat über B-038 |
| B-038: R_K(8)=40 | geprüft |
| B-039: 402m≤83R_K(m) | laut STATUS geprüft auf `stufe13` @ 9491c97, noch nicht auf `main`; Freigabe offen |
| 1647m≤340R_K(m) | nach Lagebild und Stufe14-Vorbereitung explorative Lean-Fassung (Paket 18); nicht mit B-039 gleichsetzen |
| 24m+7≤5R_K(m), m≥12 | exploratives Bündel in Vorbereitung (Pakete 12,14–16,19); Teile schon B-036/B-037 |
| 591m≤122R_K(m) | Prosa; nicht als abgenommener Satz behandeln |

**offen** — Die Registrierungsangabe zu B-037 ist zwischen der Tabelle Hauptergebnisse und der Ergebnisdatei mit späterer Registrierungsangabe nicht konsistent. Die Frage ist für die mathematische Wegekarte ohne Bedeutung und wird hier nicht durch Abruf weiterer Projektdateien entschieden. Keine der hier übernommenen Aussagen wird neu eingestuft. Ein Fachgutachten durch Menschen ist in den Ergebnisdateien nicht angegeben.

### 1.2 Substitutionsmethode und skalare Defekte

**übernommen (Quelle)** — Der ältere Steigungsbauplan S-01–S-25 zerlegt den Weg in Körper-/Rahmenwechsel, Dimensionsrechnung, gemeinsamen Fehlerraum, bewegte Relationen und abschließende lineare Kombination. Die substanzielle Neuerung ist, dass tatsächliche Zerlegungen gleichzeitig Bedingungen für K′, K″, J, S, H und die Komponentenfehler liefern. Ausgehend von 24/5 stieg die erreichbare Schranke wie folgt; die Liste ist eine Wegchronik, keine Behauptung, alle Zwischenstufen seien schon im selben Prüfstand.

| Herkunft / Zwischenstufe | Steigung | numerisch |
|---|---:|---:|
| Yang | 24/5 | 4,800000 |
| früher Bauplan, 2 ≠ 0 | 24/5+3/440 | 4,806818 |
| erste bewegte allgemeine Steigungen | 198/41 | 4,829268 |
| verbesserte bewegte Abrechnung | 150/31 | 4,838710 |
| Alternative für 2=0 ohne R43 | 1806/373 | 4,841823 |
| Paket 17 / B-039 | 402/83 | 4,843373 |
| N0/N1, Paket 18 | 1647/340 | 4,844118 |
| optimale heutige homogene Relaxation, alle | 591/122 | 4,844262 |
| quadratische Zeile, 2≠0 | 606/125 | 4,848000 |
| (9) zusätzlich, 2≠0 (Ziel) | 39/8 | 4,875000 |

**übernommen (Quelle)** — Notation im folgenden wie Grenzanalyse §0 (Kürzel GA). x=5r−24m, r Länge eines tatsächlichen Verfahrens; S=JP₁, C=K′P₁=K″, H erste innere Kette, W=V₀ zweite innere Kette. n=dim H, s=dim W, v=n−s. Alle Defektzahlen v,g,d,e,h*≥0. Die drei Kernidentitäten sind

$$x=v+g+2d+2e+h^*,\qquad 5s=3m-8x+10g+15d+15e+5h^*,$$
$$5n=3m-3x+5g+5d+5e.$$

**übernommen (Quelle)** — Weitere Größen: U=K′∩F^Ω, U_S=S∩U, u=dim U, u_S=dim U_S; d=d_Ω+d_Y, q=τ=dim P(F^Ω), q≤g+d; B=codim_H E, E=ker ψ|_H, N=n−B, t=dim(W∩E), EE Dimension des gemeinsamen Fehlers auf E, R gerichteter Rang auf E, ε und σ gerichtete Fehlergrößen, ν der gerichtete Y-Rang. Für L=dim HP₂ gilt n≤L≤min(n+5v,dim S). Die alte Moduldefektgröße η aus S7/S10 ist von der GA-Größe η zu unterscheiden.

**übernommen (Quelle)** — Tragende Schnitte (GA §§1.2–1.4; Ecke §5):

- Q19: B+R+ν≤2g+4d (charakteristikfrei).
- R43: s≤t+3κ+4ν, mit κ+2t≤B+EE, EE≤2R.
- Paarraum: u+u_S+q_Y≤D_S≤u+d+q, ferner D_S≤g+u_S+d_Ω+q; R≤a″_S≤d.
- N0: 2s+B+R+2a″_S≤3D_S+u_S+3ν; daraus N1: 2s+B+3R≤3g+4u_S+3d+3q+3ν. Die Version mit d_Ω statt d ist schärfer.
- Gewichteter Schnitt: 68x≥15m+28v+131e+53h*+13R; ergibt 1647/340.
- Neues Dual: 122x≥27m+50v+235e+95h*+25R+20ν; ergibt 591/122.
- Quadratik: 6(n−B)≤L+q_Y+3e_Ω+δ_T; insbesondere 25x+2δ_T≥6m+9v+5g+48e+17h*+4ν. Bei 2≠0 gilt für diesen Zeugen δ_T=0; bei 2=0 nicht allgemein.

**hergeleitet (Prosa)** — Der Unterschied zwischen 1647/340 und 591/122 beträgt nur 3/20740 ≈0,000145. Die technische Arbeit am neuen Paarraumschnitt ist trotzdem bedeutsam: Sie führt von einer groben Fehlerkostensumme zu einem gemeinsam realisierten Paarraum. Das könnte der Keim einer neuen geometrischen Zeile sein. Eine weitere reine Umgewichtung ist dagegen nach §2 nicht aussichtsreich.

### 1.3 Die gerichtete Rangschranke (9)

**übernommen (Quelle)** — R8 = `chatgpt-8-rangschranke.md`, AG = `antigravity-rangschranke.md`. Rohkoordinaten D=A₀+zB₀, L_λ=A_λ+zB_λ, Δ_λ=A₀B_λ−A_λB₀; im gemeinsamen Rahmen projiziert t_λ den Raum der zulässigen f mit Df,L_λf∈J_z durch f↦B₀Δ_λ f mod Q. Nicht mit t oder p=t_W verwechseln. Bereits vorhanden: t_λ≤d_Ω+g, t_λ≤t_all≤q, ε≤d_Ω+t_λ. Bei 2≠0 auch p≤t_λ und die FP6-Abrechnungen. Eine davon lautet

$$6n-L\le12(d_\Omega+t_\lambda)+h^*-2\nu.$$

**übernommen (Quelle)** — (7a) im gleichen Rahmen, mit w=t_λ−d_Y:

$$3m+10g+3d+15e+4h^*+2\nu\le8x+12w.$$

**hergeleitet (Prosa)** — Aus der gesuchten Zeile (9), 4w≤d+3g, folgt durch Einsetzen in (7a)

$$8x\ge3m+g+15e+4h^*+2\nu,$$

also 8r≥39m. Auch (9′), 12w≤3d+10g+15e+4h*+2ν, genügt. Das ist ein exakt beziffertes nächstes Ziel, kein universeller Durchbruch auf 5. Die Zeile (7a) und ihre Verwertung sind nicht einfach charakteristikfrei, nur weil (9) als nackte Dimensionsungleichung so formuliert werden kann.

### 1.4 Die nächste Koszul-Schicht (Weg (c) in GA)

**übernommen (Quelle)** — GA §5.2 unterscheidet die inneren Ketten J_j={f∈J:P_j(a)f⊆J}, j=0,1,2,3 mit J₀=J, J₁=H, J₂=W, J₃=I und i=dim I. Die linearen Koszul-Abbildungen besitzen durch die Kommutativität der a_i einen expliziten Kern. Mit h_j als Resthomologiedimension ergeben sich

$$h_j=3\dim J_j-\dim(J_jP_1)-3\dim J_{j+1}+\dim J_{j+2}\ge0,$$
$$\dim HP_1=3v+i-h_1.$$

**übernommen (Quelle)** — Aus der quadratischen Abbildung D₂:(W⊗P₁)³→ker(H⊗P₂→HP₂), mit den drei Multiplikatoren X₁−a₁X₀, X₂−a₂X₀, a₁X₂−a₂X₁, folgen die zwei disjunkten sichtbaren Kernräume (W und I⊗P₁). GA schreibt zunächst

$$L=6n-8s+3i+k_2-h_2.$$

AG-Empirie §3.2 präzisiert k₂=0 über jedem Körper. Der Text enthält eine algebraische Herleitung, nicht nur Messdaten.

**hergeleitet (Prosa)** — Gegenkontrolle dieser Präzisierung: Aus dem verschwindenden Polynom D₂(f)=0 definiere u=−c_{02,1}−a₁c_{12,1} und g₀=c_{12,0}−u, g₁=c_{12,1}, g₂=c_{12,2}, wobei c_{ab,j} die neun Koeffizienten von f sind. Zunächst liegen u,g₀ in H. Die Koeffizienten von X₀X₁, X₀X₂ liefern a₂g₀=c_{01,0}∈W und −a₁g₀=c_{02,0}∈W. Also g₀∈I (zuerst g₀∈W, dann die beiden Produkte in W), damit u∈W. Die X₁²-, X₂²- und X₁X₂-Gleichungen geben entsprechend a₁g₁,a₂g₁,a₁g₂,a₂g₂∈W, somit g₁,g₂∈I. Die Zerlegung in u(X₂,−X₁,X₀)+(Σg_jX_j)(a₂,−a₁,1) folgt. Der Schnitt ist null per Vergleich des X₀-Koeffizienten der dritten und X₂-Koeffizienten der ersten Komponente. Kein Schritt teilt durch 2. Mithin

$$L=n+5v-3(s-i)-h_2.$$

**hergeleitet (Prosa)** — Dies ist eine neue interne Strukturinformation, nicht automatisch ein neues Rangresultat. Die lineare Projektion auf die bisherigen Größen lässt die Möglichkeit n=s=i, v=h₂=0 und L=n im homogenen Grenzprofil weiterhin zu. Der entscheidende nächste Satz muss die Tiefe s−i oder h₂ oder weitere Kettenstufen relativ zu m, d und den Fehlerbildern kontrollieren. Die quadratische Koszul-Abbildung auf H ist nicht dasselbe wie eine Koszul-Abflachung des Ausgangstensors.

### 1.5 Abflachung, Split-Flattening und exakte Blockorthogonalität

**übernommen (Quelle)** — Die Aufspaltung der ersten Linearform nach Matrixrang liefert mit ℓ=|Ω| Anzahl der Rang-zwei-Formen (Nullterme vorher entfernen)

$$\sum_t\operatorname{rk}\alpha_t=r+\ell=6m+\Delta_A,\qquad \Delta_A=g+u+d_\Omega+q=2u+\ell_0.$$

Hier ℓ₀=g+d_Ω+q−u. Der Split-Flattening-Rang liefert zunächst nur Δ_A≥0. Die rechte Seite der Zerlegungsformel ist jedoch eine feinere Aussage über exakte Zerlegungen. Das Ziel ist

$$\boxed{\ell\le m+\Delta_A.}$$

**hergeleitet (Prosa)** — Dies ist exakt äquivalent zu r≥5m. Anders als die stärkere, falsche Forderung ℓ≤m für alle Verfahren der Länge 5m berücksichtigt es Rang-zwei-Überschüsse. Ist Δ_A=0, ergibt es wieder ℓ≤m. Das A-Profil ist in diesem Sinne die Sättigungsschicht; kleine positive Δ_A-Schichten sind kontrollierte Abweichungen davon.

**übernommen (Quelle)** — In der Gram-Fassung ist P=LR die invertierbare gesplittete Abflachung der Größe 6m; N=r+ℓ. Γ=RP⁻¹L ist idempotent mit Rang 6m; Π=I_N−Γ hat Rang Δ_A. Bei Δ_A=0 erhält man die Blockorthogonalität B_u C_t A_u=δ_{tu}I₂ für Rang-zwei-Blöcke. Bei Δ_A>0 ist das gemeinsame Korrekturbudget Π vom Rang Δ_A, nicht je Block frei wählbar. `abflachung-bloecke/allgemein/antwort.md` A/B sowie die Transferdatei im Radar behandeln die Kopplung. Der Paarraumschnitt N0 ist eine tatsächlich weiterführende dimensionsmäßige Kopplung, nicht bloß erneutes Zählen der Rangsumme.

**übernommen (Quelle)** — Konkrete Fortschritte und Grenzen der Blockroute:

- Spurdualität: W₀=Σ_u A_u sl₂ B_u. Exakte Blockbedingungen sind äquivalent zur Unabhängigkeit der M_u=A_u E₁₁ B_u mod W₀. Also dim W₀+ℓ≤3m; zudem dim Σ_u(P_u⊗Q_u)=dim W₀+ℓ.
- Gemeinsame Gerade in den P_u erlaubt einen schärferen Rangschluss; bis drei Blöcke ebenfalls. Vier und fünf Spalten sind durch spezielle Strukturargumente erfasst (Fünf-Spalten-Weg nur aus der erlaubten Übersicht übernommen).
- Vollständige Orbitsuche laut allgemeinem Bericht A: für m=4,5 über F₂,F₃ keine ℓ=m+1-Familie; für m=6,F₂ ist die Stufe ℓ=6 nicht randscharf in dim W₀.
- Gegenbeispiel m=ℓ=6 über F₂: sechs exakte Blöcke, dim W₀=11<12, dim F=17; durch Spaltenblockwiederholung m=ℓ=6k, dim W₀=11k. Die lineare Lücke zerstört den Weg über dim W₀≥2ℓ dauerhaft, nicht das Ziel ℓ≤m.
- Ein anderer äußerer Produkttest liefert 2ℓ+dim span(s_u)≤3m. Die s_u sind bereits in echten HK-Verfahren nicht unabhängig (m=6: Dimension 4; m=8: 7). Auch dies ist kein Gegenbeispiel zu ℓ≤m.
- Defekt eins: Der allgemeine Bericht B enthält für m=4,F₂ einen Sechserkern, der die reduzierten Blockgleichungen zulässt. Er lässt sich nicht durch die erforderlichen 13 unabhängigen Rang-eins-Spalten vervollständigen. Die vollständige Enumeration des Ergänzungstests meldet 216 Kerne mit Spannrang 4, 360 mit Rang 6, 2592 mit Rang 10. Das ist aussagekräftiger als eine isolierte Kernzählung.

**hergeleitet (Prosa)** — Die komplementären Rang-eins-Terme sind deshalb kein nachträglicher kosmetischer Teil, sondern notwendiger Teil eines zukünftigen Beweises. Schon bei Δ_A=0 ist S^⊥=span{x⊗b : b(Sx)=0} für S=span(C_u) eine notwendige Ergänzungsbedingung. Bei Δ_A>0 muss man den gemeinsamen Korrekturraum mitführen. Ein Kern, der die Blockbedingungen erfüllt, ist noch kein vollständiges Brent-Verfahren.

### 1.6 Kleinprofile, Familien und Rechnersuchen

**übernommen (Quelle)** — S7 beurteilt den ersten Familienweg m=5k+2: Im hypothetischen Yang-Gleichheitsfall ist das Resttupel erzwungen; V₀ ersetzt die alte einzelne Gerade, eine entscheidende Dimensionszählung lautet dim K″+3dim J≤3dim K′+dim f₀(N) im damaligen Rahmen. S10 zeigt, dass die Übertragung auf allgemeines n und ein neuer kurzer Weg nicht automatisch neue Schranken ergeben. Das ältere Lemma dim V₀≤2e_alt und e_alt≤2δ+2η_alt haben andere Variablendefinitionen als GA. Für ⟨4,2,m⟩ brachte der dortige Ansatz keinen Ausschluss der vier betrachteten Restfälle; das ist keine allgemeine Unmöglichkeitsaussage.

**übernommen (Quelle)** — Lagebild (06.12.2026, 12 Uhr), Restprofile §0, Stufe14-Vorbereitung: m=9 bei 2≠0 explorativ in Lean, A₉ bei 2=0 offen; m=10 A₁₀ in beiden Charakteristiken, B₁₀ nur bei 2=0, C₁₀ dort in Prosa ausgeschlossen; m=11 A₁₁ und E₁₁ in beiden, B₁₁ und C₁₁ nur bei 2=0, D₁₁/F₁₁ dort in Prosa ausgeschlossen. Für m≥12 ist Yang+1 in den Paketen vorbereitet, darunter der besondere m=16-Zweig. Das ist ein anderer Arbeitsstand als der geprüfte Stand in `STATUS.md`.

**übernommen (Quelle)** — Die A-Familie benutzt ein exaktes gekoppeltes Blocksystem, nicht bloß Sättigung. A₉: volle Inzidenz führt nach den Berichten zu einer Reduktion u_Ω≤7 (mit einem noch zu sichernden Glied zur reduzierten Kubik); die nichtinzidente Kopplung bleibt zentral. Die Zweige nach ρ=dim⟨k,Tk,Nk⟩=1,2,3 reduzieren auf gekoppelte Interpolation. Lagebild meldet Rang der zehn Ω-Rahmen ≤5, einen globalen Tensor Υ, Σ_βδ_β=11, m_β≥3δ_β und höchstens zwölf Eigenwerte; kein vollständiger Zweigabschluss. A₁₀ ist auf u_Ω∈{8,9} reduziert; ein regulärer Dreipunkt-Pilot war leer, vollständige Überdeckung wesentlich größer. E₁₁ bei Δ_A≤1 und B₁₀/B₁₁ bei Δ_A=2 sind in Prosa ausgeschlossen. E₁₁ bei Δ_A=2: 6 von 66 Hilfstupeln ausgeschlossen; Δ_A=4: die neue N0-Zeile allein lässt laut Ecke noch 438 Charakteristik-2-Hilfstupel zu. Ein großer Unterschied besteht zwischen einem ausgeschlossenen Hilfstupel und einem ausgeschlossenen vollständigen Brent-System.

**übernommen (Quelle)** — Die Rechnersuchen wurden zu verschiedenen Zwecken eingesetzt:

| Quelle | Test | Aussagekraft |
|---|---|---|
| S7-Einschätzung §2, S10 §2 | 252 akzeptierte Verfahren; darunter nicht randscharfe HK-Längenprofile; 17 450 erzeugte kleine Verfahren im älteren Lemmatest | widerlegt pauschale Profilbehauptungen; viele Nulltests bei V₀=0 |
| Fable §4, V-R9 | 18 000 Flip-Zustände ab HK(3,2,3), Längen 15–19 | H_λ=0 überall; keinerlei Test der nichttrivialen projizierten Rangfrage |
| AG-Empirie §§2–3 | 163 vollständige Brent/SC/FE-geprüfte Verfahren; aktive Beispiele, künstlich aufgebaute Polynomketten | keine Verletzung von (9); alle bei r≥5m; positive Ketten- und Homologiedefekte messbar |
| AG-Kurzverfahren §§0–3 | 490 voll geprüfte Läufe, zusätzlich 1008 gescreente Flip-Zustände; 42 Fälle t_λ≥1 | alle aktiven Fälle r/m≥7,2, damit jenseits der automatischen 19/3-Schwelle; kein Test des kritischen kurzen aktiven Fensters |
| AG-Kurzverfahren §3 | 186 Fälle im reinen d-Stratum mit H_λ≠0 in Char. 2, 166 spaltengekoppelt | alle t_λ=0; interessante Struktur, keine Universalaussage |
| Blockbericht A/B | exakte endliche Bahnsuche und Ergänzungsrang | echte lokale Ausschlüsse, aber nur in erfassten Dimensionen/Körpern und unter den jeweiligen Parametern |
| README/Lagebild/Radar | SAT-, Flip-Graph- und lokale Suchansätze für kleine Ränge, insbesondere A₉ | kein bekanntes Verfahren unter 5m; negative Suchergebnisse ohne vollständigen Zertifikatsraum kein Rangbeweis |

**hergeleitet (Prosa)** — In der neuen Empirie ist S₉=4d_Y+d+3g−4t_λ von 256 auf 26 reduziert worden. Der Quotient 4t_λ/(4d_Y+d+3g) stieg von 1,54 % auf 13,33 %; das aktive Bestbeispiel m=4,r=29,g=8,d=d_Ω=6,q=1,t_λ=1 bleibt jedoch weit vom Zielwert 100 % und von r/m≈4,875 entfernt. Ein echtes t_W>0 bei nichttrivialem ker(u_λ|H_λ) wäre ein qualitativ neuer Test. Der sinnvolle Suchzweck ist derzeit vor allem Falsifikation und Kalibrierung der neuen Lemmas, nicht eine statistische Extrapolation des Rangs.

## 2. Welche Grenzen sind wirklich Grenzen? (Kontrollpunkt 2)

### 2.1 Die LP-Grenze als exaktes Zahlenzeugnis (Art b)

**übernommen (Quelle)** — Die GA analysiert das homogene LP mit m=1, exakter rationaler Rekonstruktion sowohl primaler als auch dualer Lösungen. Hier zwei der primalen Punkte, ohne Rundung auf endliche Restprofile; m wurde mit dem jeweiligen Nenner multipliziert. Nicht aufgeführte LP-Größen sind null (soweit in GA Anhang A vorgesehen). Diese Tabelle erlaubt den direkten Vergleich derselben Variablen in den beiden Charakteristiken.

| Größe | alle / zwei | 2≠0 |
|---|---:|---:|
| m | 122 | 125 |
| r | 591 | 606 |
| x | 27 | 30 |
| v,g,d,e,h* | 0,3,12,0,0 | 0,0,15,0,0 |
| n,s | 72,72 | 72,72 |
| t,B,N | 18,54,18 | 15,57,15 |
| R,EE,ε,σ,ν | 0,0,27,27,0 | 3,6,30,30,0 |
| κ,δ_T | 18,36 | 27,0 |
| u,u_S,d_Ω,q | 30,27,12,15 | 30,30,15,15 |
| ℓ₀,ℓ (GA-Notation!),D_S,a″_S | 0,0,57,0 | 0,0,60,3 |
| L,q_Y,e_Ω,η | 72,0,0,0 | 72,0,6,0 |
| t_λ,p,a_U | 15,15,12 | 15,15,15 |

**hergeleitet (Prosa)** — Nachrechnung zentraler Gleichheitszeilen: Im charakteristikfreien Profil 3+24=27=x und 5s=366−216+30+180=360. Q19 ist 54=6+48; R43 ist 72=18+54; N0 ist 198=171+27. Im ungeraden Profil x=2d=30, 5s=375−240+225=360. Q19 ist 57+3=60, N0 ist 144+57+3+6=210=180+30. LPQ ist dort 6(72−57)=90=72+18. Beide Profile sättigen die einschlägigen dualen Kombinationen

$$244x\ge54m+100v+470e+190h^*+50R+40\nu,$$
$$75x\ge18m+27v+15g+144e+51h^*\quad(2\ne0).$$

Einsetzen von x=5r−24m liefert die angegebenen Steigungen. Den vollständigen Zeilenabgleich und die Dualgewichte liefert GA Anhang A; hier ist keine unabhängige vollständige Wiederholung des Optimierungslaufs erfolgt. Die Definitionen und Dimensionalitäten der tatsächlichen Räume sind erheblich reicher als diese Zahlenliste.

**hergeleitet (Prosa)** — Entscheidend: Die Punkte mit s=n>0 und v=0 verletzen die *affinen* Wachstumsbedingungen für tatsächliche Ketten (s>0⇒v≥2, s≥2⇒v≥3). Das erste Profil sättigt außerdem δ_T=2N, entgegen der schärferen affinen Kappe bei N>0. Sie sind also keine realisierten Brent-Verfahren. Für die homogene Relaxation zählt nur das Zahlenzeugnis. Ein Ausschluss mittels eines festen additiven Zuschlags 1,2,3 in einer für alle m gültigen Budgetzeile erbringt für sich genommen keine positive zusätzliche Steigung; dazu ist eine extensive Lücke nötig. Es wäre falsch, aus diesen Punkten zu schließen, es gebe tatsächliche Gegenverfahren oder es könne kein neuer homogenen Schnitt entdeckt werden.

**übernommen (Quelle)** — Weitere konditionale LP-Optima der GA, Anhang A (jeweils bei sonst unverändertem Modell):

| Zusatzannahme | alle / zwei | 2≠0 |
|---|---:|---:|
| keine | 591/122 | 606/125 |
| (9) | 165/34 | 39/8 |
| u≤d | 723/149 | 243/50 |
| s=0 | 161/33 | 327/67 |
| u=0 | 39/8 | 551/113 |
| B=0 | 44/9 | 93/19 |
| δ_T≤N | 63/13 | bereits δ_T=0 |
| δ_T=0 | 606/125 | 606/125 |
| (9), δ_T≤N | 2976/613 | 39/8 |
| (9), δ_T=0 | 996/205 | 39/8 |
| (9), δ_T=0, σ≤ε−ν | 39/8 | 39/8 |

**hergeleitet (Prosa)** — Das ist eine besonders ernüchternde Grenze: Nicht einmal das vollständige Verschwinden einzelner großer Defektgrößen im entsprechenden Zahlenmodell reicht an 4,9 heran. Die Implikation „δ_T=0 genügt“ ist falsch im Modell, und „(9) ist der Weg zu 5“ ist bei alleiniger Ergänzung um (9) ebenfalls falsch. Aber weder das Verschwinden der Größen noch ihr hypothetischer Ersatz ist im Allgemeinen ein bereits verfügbarer Satz über tatsächliche Verfahren. Bedingte zusätzliche Zeilen können in einem echten Stratum stärkere Folgen haben als im homogenen LP. Diese Zahlen sind genau Art (b), nicht Art (a).

### 2.2 Welche lokalen Argumente sind tatsächlich widerlegt? (Art a, eng begrenzt)

**übernommen (Quelle)** — Alle sechs V-Dateien und das README von `versuche/`:

| Vermerk | Widerlegung / Grenze | Folgerung für die Wegekarte |
|---|---|---|
| V-M3 | η_alt≤d allgemein falsch; 10 von 410 erzeugten Verfahren, 7 mit FE; z.B. m=5,r=26,d=2,η_alt=5 | nicht erneut universell fordern; eine für kurze Verfahren konditionierte Form ist noch nicht widerlegt |
| V-Q1 | K35a verbietet Rang-eins-Tripel im Diagonalkern, nicht Rang-zwei-Tripel A²f=B²g; in Char. 2 fällt das betreffende 2a₁c₁f weg | Rang-drei-Konstantheitsargument reicht nicht; eine echte Ω-Trägerbedingung muss hinein |
| V-Q2 | 22 Versuche an Strassen-Blöcken, auch mit Splits, überall H=0 und ℬ=0 | Nullmessung, keine mathematische Widerlegung; neue Testfamilien erforderlich |
| V-R9 | Rang eines einzelnen X_λ kann voll sein; Symmetrie T_iC_k=T_kC_i verträglich mit invertierbarem T_λ; höhere Ableitungen ohne neue Information | diese einzelnen Relaxationen tragen keinen relativen Verlust; t_λ≤cτ mit c<1 sogar an realem Verfahren falsch |
| V-S1-12 | direkter simp/ring-Nachlauf scheiterte am Heartbeat-Budget | lediglich technische Schranke, integerbasierter Identitätscheck ein erfolgreicher Ersatz |
| V-S2-16 | abstrakte F_i-Tripel mit den verbotenen Zielrängen konstruiert (300/300 je Unterfall) | die F-Daten allein reichen nicht; die zugrunde liegende Bilinearform Ψ ist entscheidend; betrifft das benachbarte 4,2,4-Problem |

**hergeleitet (Prosa)** — Für V-Q1 ist noch nicht gezeigt, dass ein Diagonalkern aus tatsächlichen SC/FE-Daten Rang-zwei-Tripel enthält, die die gewünschte Schranke verletzen. Deshalb wäre die Einordnung des gesamten Diagonalkernwegs als Art (a) zu stark. Die Formel η_alt≤d ist dagegen mit ausdrücklicher realer Gegeninstanz falsifiziert; ebenso die unter §1.5 genannte bloße W₀-Dimensionsforderung an Blockkerne. Die engeren, falsifizierten Aussagen sind zu verwerfen, die übergeordneten Wege nicht.

### 2.3 Fehlender Fortschritt (Art c)

**hergeleitet (Prosa)** — Im aktuellen Projekt gibt es keine allgemeine Barriere für eine exakte, zerlegungsabhängige, nicht homogen skalare Abrechnung, für ein neues induktives Kompressionslemma oder für die vollständige Gram-Kopplung. Auch aus dem Ausbleiben einer aktiven Realisierung mit t_λ>0 nahe r=5m lässt sich kein solcher Satz ableiten. Es fehlt gerade eine Klassifikation der zulässigen Lösungen jenseits der Dimensionsdaten. Die Unterscheidung ist methodisch wichtig: Eine Art-(c)-Lücke bleibt ein mathematisches Risiko, aber kein Ausschlussgrund.

## 3. Grenzrang und Reichweite der Werkzeuge (Kontrollpunkt 3)

### 3.1 Formale Barriere

**hergeleitet (Prosa)** — Fixiere zunächst K=ℂ, T einen Tensor und die Mengen S_r={T:R(T)≤r}. Der geometrische Grenzrang ist durch die Zariski-Abschließung von S_r definiert. Gilt eine notwendige Bedingung für Rang≤r, deren Erfüllungsmenge Zariski-abgeschlossen ist, so gilt sie auch für den Grenzrang≤r. Aus einer Familie solcher Bedingungen kann man für einen gegebenen Tensor keine Untergrenze größer als seinen Grenzrang gewinnen. Dass die Menge exakter Verfahren mit einer gegebenen Länge selbst algebraisch durch Brent-Gleichungen beschrieben ist, ändert daran nichts: Die Projektion auf die Tensorvariablen ist im Allgemeinen nicht abgeschlossen. Exakte Rank-Existenzaussagen sind nicht mit abgeschlossenen Tensorinvarianten zu verwechseln.

**hergeleitet (Prosa)** — Für jede lineare Abflachung F:T↦Mat_{a,b} mit maximalem Bildrang k eines Rang-eins-Tensors gilt rank F(T)≤kr bei exaktem Rang≤r, und dieselbe Ungleichung gilt für den Grenzrang. Der Grund ist die Abgeschlossenheit durch (kr+1)-Minoren. Das gilt auch für lineare Young-/Koszul-Abflachungen, falls ihre Voraussetzung nur dieser Rangtest ist. Nicht gilt der Schluss pauschal für Methoden, die vor Anwendung einer Abflachung Summanden eines exakten Verfahrens auswählen, eliminieren und die Zahl der wegfallenden Summanden abrechnen.

### 3.2 Nachprüfung der im PDF genannten Schranke

**übernommen (Quelle)** — Austin Conner, Alicia Harper, J. M. Landsberg, *New lower bounds for matrix multiplication and det₃* (Preprint 2019, Forum of Mathematics, Pi 2023, [arXiv:1911.07981](https://arxiv.org/abs/1911.07981), [DOI](https://doi.org/10.1017/fmp.2023.14)). Der Primärtext des Preprints, S. 1–3, Definitionen und Theoreme 1.3, 1.4(1), wurde abgerufen, die Theoremseite visuell kontrolliert. Dort stehen über ℂ der Grenzrang 10 für M⟨2,2,3⟩ und 14 für M⟨2,3,3⟩; als Urheber der oberen Schranke 14 nennen sie Smirnov, der oberen Schranke 10 Bini et al. Die vollständigen unteren Nachweise und die Originaldegenerationen wurden nicht neu geprüft. Für die folgende Rechnung wird ausschließlich die obere Hälfte der beiden Aussagen verwendet. Symmetrie durch zyklische Permutation und Transposition gibt die entsprechenden Formate ⟨3,2,2⟩ und ⟨3,2,3⟩.

**hergeleitet (Prosa)** — Die gemeinsame erste Matrix A beeinträchtigt die Subadditivität nach Spalten nicht. Schreibe m=3q+s, 0≤s<3. Für jede Spaltengruppe definiere den eingebetteten Tensor T_i durch Inklusion in den zugehörigen Eingangs- und Ausgangsblock; der A-Faktor bleibt derselbe. Die Summe ist T_m. Für eingebettete Grenzrangzerlegungen in diesen Summanden kann man denselben Degenerationsparameter verwenden (oder allgemeiner den Abschluss der Summenabbildung benutzen); damit ist der Grenzrang subadditiv. Ein einzelner Spaltenblock hat die Schulbuchzerlegung der Länge 6. Somit

$$\underline R_\mathbb C(m)\le 14q+\begin{cases}0&s=0,\\6&s=1,\\10&s=2.\end{cases}$$

| Rest s | obere Schranke minus 14m/3 |
|---|---:|
| 0 | 0 |
| 1 | 4/3 |
| 2 | 2/3 |

**hergeleitet (Prosa)** — Also tatsächlich

$$\underline R_\mathbb C(\langle3,2,m\rangle)\le\frac{14}{3}m+\frac43.$$

Die zweite kleine obere Schranke (s=2) ist nötig, wenn man genau diese Restkonstante aus dem 3er-Baustein ableiten will. Bloß 14 und die Schulbuchschranke 12 für den Zweierrest ergäben 8/3. Mit 14/3≈4,6667 ist jede reine grenzrangfeste Route sogar unterhalb von Yangs 4,8 gedeckelt. Für m>4 liegt die obige Schranke strikt unter 5m. Insbesondere sind 39/8 und 5 dadurch über ℂ unerreichbar. Der im PDF behauptete asymptotische Ausschluss ist in diesem exakt umrissenen Sinn korrekt.

**übernommen (Quelle)** — Auch die Archivnotiz `archiv/gedaechtnis/grenzrang-244.md` nennt als Beispiel 22≤Grenzrang(⟨2,4,4⟩)≤24 über ℂ, während der exakte Rang nach dem Projektergebnis 26 ist. Die Primärquelle CHL, Theorem 1.4(2) und Folgeabsatz, bestätigt diese beiden Grenzrangzahlen (obere Schranke nach Smirnov). Das ist eine zweite, formatverschiedene Demonstration derselben Hürde. Die weiteren Zahlen 31 für ⟨2,4,5⟩ und 33 für ⟨2,3,7⟩ in der Archivnotiz wurden hier nicht an ihren Originaldegenerationen geprüft.

**hergeleitet (Prosa)** — Für allgemeines ⟨n,2,m⟩ kann man vergleichbar Spalten- und Zeilenblöcke einbetten, z.B. über ℂ bei n=3a+b, m=3q+s den Beitrag 14aq für die 3×3-Teilblöcke plus Restbeiträge. Das ist eine Konstruktionsobergrenze, keine allgemeine exakte Grenzrangformel. Symmetrien und kombinierte Blöcke können weitere Verbesserungen liefern. Keine Grenzrang-Untergrenze in einem quadratischen Format beantwortet automatisch die gesuchte feste-3-Steigung.

**hergeleitet (Prosa)** — Reichweite in anderen Körpern:

- Über algebraisch abgeschlossenen Körpern der Charakteristik null ist die Zugehörigkeit eines Tensors mit ganzzahligen Koordinaten zur geometrischen Sekantenvarietät durch Körpererweiterung aus Q bzw. deren algebraischem Abschluss übertragbar (polynomiale Definition der abgeschlossenen Bildmenge). Die geometrische Schranke ist keine Aussage über reellen oder rationalen analytischen Grenzrang mit nur reellen bzw. rationalen Degenerationsdaten.
- Schon die komplexe Barriere genügt, um eine *universell über alle Körper* geltende grenzrangfeste Beweisstrategie für Steigung 5 auszuschließen. Eine spezielle Methode über F₂, die die arithmetischen Besonderheiten des Grundkörpers nutzt, wird nicht allein durch eine komplexe Degeneration ausgeschlossen.
- Aus dem zitierten komplexen Satz folgt nicht ohne Weiteres dieselbe Schranke für geometrischen Grenzrang in Charakteristik 2 oder jeder positiven Charakteristik. Dazu müsste eine konkrete Degeneration mit Einheitenbedingungen bzw. ganzzahligen Koeffizienten und nicht verschwindendem Leitkoeffizienten modulo p vorgelegt werden. Bei einer festen algebraischen Degeneration aus Charakteristik null kann man grundsätzlich nach Entfernen endlich vieler schlechter Primzahlen spezialisieren; welche Primzahlen, und insbesondere ob 2 ausgenommen ist, bleibt ohne die Originalformeln offen.
- Eine asymptotische Potenz-Ranggröße (Tensorpotenzen bei wachsendem Exponenten) ist nicht dieselbe wie m→∞ mit festem n=3,l=2. Ein Grenzrangverfahren der Länge 14 mit Fehlertermen ist kein exaktes Verfahren mit 14 Multiplikationen für den 3er-Block. Interpolation oder Hilfsprodukte sind nicht kostenlos.

### 3.3 Konkrete Deckel für gewöhnliche und Koszul-Abflachungen

**hergeleitet (Prosa)** — Der Tensor hat Faktorgrößen 6,2m,3m. Die gewöhnlichen Matrixränge der drei Abflachungen sind diese drei Größen (Präzision), daher liefern sie für m≥3 höchstens 3m. Es gibt für eine reine Abflachung dieses Typs keine andere Gewichtung, die daraus eine Untergrenze 5m macht. Auch Split-Flattening als bloße Rangsumme r+ℓ≥6m und ℓ≤r liefert nur r≥3m; die Zahlen r=ℓ=3m erfüllen sie. Erst die gemeinsame Nebenstruktur der exakten Summanden ändert das.

**hergeleitet (Prosa)** — Für eine Koszul-Abflachung auf einer Projektion des 6-dimensionalen Faktors auf a≤6 Dimensionen, Abbildung Λ^p K^a⊗(K^{2m})*→Λ^{p+1}K^a⊗K^{3m}, ist der Rang pro Rang-eins-Summand höchstens binom(a−1,p) (für nichtnullen projizierten ersten Vektor exakt dieser Rang). Ihr Dimensionsdeckel ist also

$$m\cdot\min\left(\frac{2\binom a p}{\binom{a-1}p},\frac{3\binom a{p+1}}{\binom{a-1}p}\right)=m\cdot\min\left(\frac{2a}{a-p},\frac{3a}{p+1}\right).$$

Für 1≤a≤6 und 0≤p<a erreicht das Maximum 4m (a=4,p=2 oder a=6,p=3; Vertauschen der beiden anderen Faktoren entspricht p↔a−1−p). Das ist der elementare Dimensionsdeckel für genau diese Familie, nicht die Behauptung, alle tatsächlichen Abflachungsränge erreichten ihn. Für Koszul-Abflachungen auf den großen Faktoren oder andere Flattenings genügt ohnehin die allgemeine Grenzrangbarriere für den Ausschluss von 5. Der PDF-Hinweis auf 4m ist für diese präzisierte Familie nachvollziehbar.

### 3.4 Abgrenzung der verbleibenden Werkzeuge

**hergeleitet (Prosa)** — Einordnung (für das jeweilige ausdrücklich bezeichnete Werkzeug, nicht bloß den Namen):

| Werkzeug | Grenzrangfest? | Warum? |
|---|---|---|
| klassische lineare Flattenings, Koszul-/Young-Flattenings als Minoren | ja | Rangbedingung abgeschlossen |
| Grenzrang-Apolarität, secant-/cactus-Methoden soweit die Aussage auch für Grenzrang gilt | ja | genau auf der abgeschlossenen Rangrelaxation angesetzt |
| Exakte Substitution (Weg Yang und Projekt) | nein als allgemeines Rangargument | rechnet eliminierte Summanden in einer vorhandenen exakten Zerlegung ab; verlangt Wahl und lineare Unabhängigkeit von tatsächlichen Faktoren |
| Border-Substitution | ja im definierten Grenzrangrahmen | andere Version der Substitution, mit eigenen Zulässigkeitsbedingungen |
| Kombination exakter Substitution mit anschließendem gewöhnlichem/Koszul-Rangtest auf dem Resttensor | nicht notwendigerweise | der Rangtest ist abgeschlossen, der vorangehende exakte Abbau nicht |
| DIM, Q19, R43, N0, FE- und Kettenbudget, (9) | keine entsprechende Garantie | Formulierung in Räumen eines festen exakten Verfahrens und gewähltem Rahmen; Dimensionen ändern sich bei Spezialisierung; vollständige daraus abgeleitete exakte Schranken >14/3 demonstrieren den Unterschied |
| Split-Flattening als bloße Summenrangabschätzung | ja als Tensorabflachungsargument | höchstens 3m, wie oben |
| Invertierbare P=LR, Gram-Komplement von Rang Δ_A in einem exakten Verfahren, Ergänzbarkeit durch Rang-eins-Terme | nicht als bloßer Grenzrangtest | Anzahl und Matrixrang der Faktoren gehören zur exakten Zerlegung; Faktoren können divergieren bzw. ihre Rangprofile ändern |
| Hilbertfunktionen, Jets, Apolarität auf den tatsächlichen Ω-Punkten oder auf einem exakten Resttensor | abhängig von Aussage | kann ein echtes lokales Algebra-/Geometrie-Lemma in der exakten Methode sein, muss nicht den Ausgangstensor durch eine abgeschlossene Gleichung testen |
| SAT / Brent-Gleichungssystem über K | nein | sucht Existenz mit endlichen Parametern, nicht Punkte im Abschluss der Tensorbilder |

**hergeleitet (Prosa)** — Die Notiz zur Blockliteratur nennt ein Grenzbeispiel mit m=ℓ=2, dessen Fremdblöcke asymptotisch verschwinden, während Faktoren entarten. `abflachung-bloecke/allgemein/antwort.md` A formuliert korrekt, dass dieses die schärfere Aussage ℓ≤1 bei m=2 betrifft, nicht ℓ≤m: Die Parameter erfüllen ℓ=m. Deshalb kann dieses Beispiel **allein** nicht als genereller Barrieresatz für die Blockzählung ℓ≤m verwendet werden. Es belegt die Gefährlichkeit einer Kompaktifizierung der Blockdaten. Die echte allgemeine Grenzrangbarriere oben betrifft den vollständigen Ausgangstensor, nicht jedes Hilfssystem mit faktorenabhängigem Zusatzbudget.

### 3.5 Was aus dem PDF-Bericht methodisch übrig bleibt

**übernommen (Quelle)** — `erkundung/literatur/gemini-deep-research-barrieren.pdf`, S. 1–20 einschließlich der Priorisierung S. 18–20 (S. 21–26 Quellenliste): Blockade 1 betrifft planare Punkte, Hilbertfunktionen, Nichtreduziertheit und Richtungs-/Jet-Kopplungen in Charakteristik 2; Blockade 2 die relative projizierte Rangschranke. Die Vorschläge umfassen Davis/Bigatti–Geramita–Migliore/Ellia–Peskine, Cayley–Bacharach für nichtreduzierte Schemata, kurvilineare Reduktionen, geteilte Potenzen/Katallektikanten; ferner Kronecker–Forney, Split-Flattening, genaue Substitution, Kompressionsräume, geometrischen Rang und partielle Degenerationen. Die bibliographischen Einzelbehauptungen des Berichts sind keine Nachweise für einen Projektlemmakopf. Die Sätze aus 2026 sind hier nicht als mathematische Prämissen verwendet.

**hergeleitet (Prosa)** — Die zwei Blockaden sollten nicht zusammengezogen werden. Im ersten Fall kann klassische Geometrie eines endlichdimensionalen Schemas helfen; im zweiten muss eine *relative* Dimension eines zusammengesetzten linearen Operators über ein wachsendes System beschränkt werden. Aus einer Klassifikation einzelner Punkte, Kegelschnitte oder Matrixbüschel folgt noch nicht die relevante extensive Kostenabschätzung. Auch der Satz in der PDF-Synthese, wonach ein Ausschluss acht spezieller Kubiknetze die ganze erste Blockade schließen könne, ist nur dann tragfähig, wenn zuvor exakt nachgewiesen wird, dass jeder verbleibende Brent-Zweig zu einem dieser Netze mit den angegebenen Hypothesen gehört. Diese Vollständigkeitsbrücke ist im Projekt nicht als Resultat vorhanden.

**hergeleitet (Prosa)** — Ein notwendiger Korrekturpunkt in der PDF-Empfehlung zu Blockade 2: Gesucht ist ein Verlust relativ zu d_Ω (bzw. d) und eine geeignete Kappe vor g, nicht bloß ein Faktor kleiner eins vor d_Y. Im kritischen reinen d-Stratum ist d_Y=0 und (9) verlangt 4t_λ≤d_Ω. Eine Abschätzung proportional zu d_Y wäre dort entweder leer (wenn sie nur diesen einen Anteil verbessert) oder eine ganz andere, stärkere Aussage. Der korrekte quantitative Bedarf wird in §6 angegeben.

## 4. Ist 5 die richtige Zielgröße? (Kontrollpunkt 4)

### 4.1 Exakte Werte und Evidenz

**übernommen (Quelle)** — Die Tabelle trennt kleine Formate, Literatur und den Projektstand. m=2 ist ausdrücklich kein 5m-Gleichheitsfall; seine richtige obere Hopcroft–Kerr-Zahl ist wegen max(3,2)=3 gleich 11. Die Literaturzuordnung folgt `lit/QUELLEN.md`, `gemini-literatur-32m-notiz.md`, `literatur-nachpruefung.md` und den Ergebnisdateien, nicht einer neuen vollständigen externen Prüfung aller kleinen Ränge.

| m | exakter Rang bzw. offene Schranke über K | Beleg / Einordnung |
|---:|---|---|
| 1 | 6 | gewöhnliche Abflachung der Größe 6; Schulbuch |
| 2 | 11 | Alekseyev 1985 (Verlagsabstract unabhängig bestätigt); auch ⟨2,2,3⟩ in der von Yang wiedergegebenen Shitov-Untergrenze |
| 3 | 15 | ältere HK-/Burichenko-Literatur; aus Yangs Schranke und HK-Konstruktion |
| 4 | 20 | Yang und HK |
| 5 | 25 | Yang, Tsyganov et al. und HK |
| 6 | 30 | Yang v3 und HK |
| 7 | 35 | Projekt B-035 |
| 8 | 40 | Projekt B-038 |
| 9 | 44–45 | explorativ 45 bei 2≠0; A₉ in Char. 2 offen |
| 10 | 49–50 | Restprofile; kein allgemeiner Abschluss im zugelassenen Lagebild |
| 11 | 54–55 | Restprofile; kein allgemeiner Abschluss im zugelassenen Lagebild |

**hergeleitet (Prosa)** — Für m≥3 ist das Ziel 5m konsistent mit den verfügbaren exakten Werten. Die exakten kleinen Werte sind aber als Evidenz nach oben viel weniger aussagekräftig als ein globales Strukturlemma: Ein einziges Gegenverfahren beliebig großer fester Breite reicht aus. Nach den Literaturprüfungen vom 5./6.12.2026 gibt es kein bekanntes solches Verfahren für die 3er-Familie, auch nicht über kleinen endlichen Körpern. FMM-Katalog, Flip-Graph-Verfahren und die untersuchten HK-Varianten liefern zahlreiche Gleichheitskonstruktionen. Das schließt nicht aus, dass ein Verfahren mit anderen Trägerstrukturen, in einer größeren Dimension oder in einer bisher wenig untersuchten Charakteristik existiert. Die breitere Hopcroft–Kerr-Vermutung für variable erste Dimension hat laut Literaturberichten Gegenbeispiele in Formaten mit p≥4; sie kann daher nicht als allgemeines Gesetz zur Stützung von p=3 angeführt werden. Das sagt nicht, dass die Vermutung für *jede* Dimension p≥4 falsch sein muss.

**übernommen (Quelle)** — Die Literatur-Nachprüfung meldet auch, dass Nazarov 2023 im russischen Original gelesen wurde und keine stärkere charakteristikfreie Steigung für dieses Format liefert; die Notiz trennt dies von zuvor nicht zugänglichem Volltext. Für F₂ liegt die ältere zitierte Schranke von Ja'Ja'–Takche bei ⌈105m/23⌉. Sie wird bereits durch Yang übertroffen. Die historischen Rangwerte und Zitate wurden hier nicht an den Originalarbeiten nachgerechnet. Ebenso wurden Yang 2026 und die neuen 2026er-Katalogarbeiten nur über die dokumentierten Projektlesungen eingeordnet, nicht als aktuell unabhängig überprüfte Konkurrenzlage ausgegeben.

### 4.2 Subadditivität macht die drei Ziele äquivalent

**hergeleitet (Prosa)** — Für jeden festen Körper K ist die Folge R_K(m) subadditiv:

$$R_K(m+n)\le R_K(m)+R_K(n).$$

Verfahren auf zwei Spaltengruppen dürfen dieselbe A-Matrix benutzen; sie verwenden jeweils nur die entsprechende B-Spaltengruppe und tragen zu getrennten C-Spaltengruppen bei. Es handelt sich nicht um die schwierige allgemeine Direkt-Summen-Frage des Tensorrangs in allen drei Faktoren, sondern um eine explizite Zusammensetzung als bilineare Abbildung.

**hergeleitet (Prosa)** — Sei für ein k≥3 ein Verfahren der Länge r_k<5k gegeben. Schreibe r_k=5k−a, a≥1. Für m=qk+s, 0≤s<k, benutze q Kopien und für den Rest die Schulbuchzerlegung mit 6s Produkten. Dann

$$R_K(m)\le q(5k-a)+6s=(5-a/k)m+(1+a/k)s\le (5-a/k)m+(1+a/k)(k-1).$$

Damit ist limsup R_K(m)/m≤5−a/k<5. Die Lücke ist bei festem k linear, nicht konstant und auch nicht bloß auf Vielfache von k beschränkt. Umgekehrt folgt aus der Abwesenheit sämtlicher Gegenbausteine R_K(k)<5k für k≥3 direkt R_K(m)=5m für alle m≥3 (HK nach oben).

**hergeleitet (Prosa)** — Insbesondere gelten für einen festen Körper die Äquivalenzen

$$\mathrm{Z1}\ \Longleftrightarrow\ \mathrm{Z2}\ \Longleftrightarrow\ \mathrm{Z3}\ \Longleftrightarrow\ \forall m\ge3:\ R_K(m)=5m.$$

Z3 ab einer beliebigen Schwelle impliziert die Fassung ab 3; Z2 schon für eine beliebige unbeschränkte Teilfolge impliziert Z1 im Sinne des exakten Rangs überall. Noch schwächer formuliert genügt limsup_{m∈M,m→∞}R_K(m)/m=5 für eine unbeschränkte Menge M. Der Beleg ist der obige Widerspruch, nicht der Austausch eines Grenzwertes mit einer nichtuniformen Quantifizierung. Für die universelle Körperaussage darf man für jeden K separat argumentieren; Uniformität in K der Schwelle für Z1 ist für die Äquivalenz nicht nötig. Ein Gegenverfahren in einem K widerlegt die universelle Zielaussage. In Erweiterungskörpern desselben K gilt das Verfahren weiter; aus einer Degeneration oder einem Verfahren nur über einem Erweiterungskörper darf man dagegen nicht ohne Zusatzargument auf den exakten Rang im kleineren Grundkörper schließen.

**hergeleitet (Prosa)** — Ein Satz von der Form R_K(m)≥(5−δ)m−O(1) gibt ebenfalls eine Konsequenz für die Mindestgröße eines hypothetischen Gegenbausteins: Für r_k≤5k−1 müsste 1/k≤δ sein, also k≥1/δ. Das ist bei δ=1/8 lediglich k≥8, bei δ=1/10 k≥10. Ein konstantes Yang+1 verbessert kleine Fälle, aber ist asymptotisch nur 4,8 und bleibt daher ein wirklich schwächeres Ziel. Ein Z2-Satz mit Steigung 5 auf nur *einer* unbeschränkten Restklasse hingegen ist kein wirklich kleineres Fernziel.

**offen** — Um alle Gegenbausteine auszuschließen, reicht kein abgeschlossener Bereich fester m, solange es keine nachgewiesene Schranke für die kleinste Gegeninstanz gibt. Nötig wäre entweder eine globale Rangungleichung, eine strukturelle Zerlegung jedes hypothetischen minimalen Gegenverfahrens in kleinere Formate mit nichtnegativem Defizit oder eine uniform abschließende algebraische Klassifikation. Es ist möglich, dass der tatsächliche Beweis von Z1 asymptotische Werkzeuge nutzt und formal weniger scharf aussieht als ein direkter Gleichheitssatz. Die äquivalenten Zielaussagen können also sehr verschiedene Beweisschwierigkeiten haben.

### 4.3 Die exakte Defizitvariable als gemeinsame Zielfunktion

**hergeleitet (Prosa)** — Definiere im SC/FE-Rahmen die Größe

$$D=n-g-d-e.$$

Aus DIM3 folgt ohne eine weitere Abschätzung

$$D=\frac35(m-x)=3(5m-r).$$

Aus der Split-Flattening-Identität in §1.5 folgt zugleich D=3(ℓ−m−Δ_A). Damit existiert eine sehr einfache Brücke zwischen Substitution, Blockzählung und dem Fernziel. Die drei Aufgaben verlangen im hypothetischen kurzen Verfahren:

| Ziel | äquivalente Forderung an D |
|---|---|
| 39/8 | D≤3m/8, äquivalent D≤x |
| 4,9 | D≤3m/10, äquivalent D≤3x/5 |
| Z1 | D≤o(m), uniform über die betrachteten Verfahren für festes K |
| Z2 | D≤3c |
| Z3 | D≤0 |

**hergeleitet (Prosa)** — Diese Äquivalenzen sind kein neuer Rangbeweis. Sie bestimmen aber die gemeinsame Zielgröße für weitere Lemmas. Es genügt z.B., für jede ε>0 eine nichttautologische Defektkopplung D≤ε x+O_ε(1) zu zeigen; dann folgt aus der Identität x≥3m/(3+5ε)−O_ε(1), somit Z1 und nach §4.2 Z3. Dabei darf ε als frei wählbare Genauigkeit auftreten; eine einzige kleine feste Konstante genügt nicht für Z1. Ein Kettenabbruch mit Kosten o(m) und begrenztem Blockverlust ist deshalb als Beweisform sinnvoll, obwohl das Endergebnis exakt ist.

## 5. Charakteristik 2 (Kontrollpunkt 5)

### 5.1 Was entfällt tatsächlich?

**übernommen (Quelle)** — `char2-allgemein/bestandsaufnahme.md` unterscheidet W1 (bewegte Fehlerkopplung, L4), W2 (quadratische Kernungleichung) und W3 (höhere Ableitung in der älteren Steigung). Die damalige Liste ist eine Momentaufnahme vor den neueren Paketen. Q19, R43 und N0 sind nach GA/EV inzwischen charakteristikfrei; die ältere Bestandsaufnahme darf also nicht als aktueller Beweis der Notwendigkeit von 2≠0 für diese Zeilen verwendet werden.

| Baustein | Situation bei 2=0 | Konsequenz |
|---|---|---|
| SC/FE, DIM1–3, Paarraum und Δ-Kern, N0 | charakteristikfrei im aktuellen Rahmen | tragen den Weg zu 1647/340 und die skalare Prosa 591/122 |
| W1: gewöhnliches Differenzieren von u_λ(h)=0 | ein Faktor 2 vor w_λ(h) verschwindet | σ≤ε−ν nicht verfügbar; die charakteristikfreie Summe ν+σ≤g+2d ist schwächer |
| W2: quadratischer symmetrischer Zeuge | die Diagonalkoeffizienten sind nicht wie im odd-Zeugen recoverbar; weiterer Kernverlust möglich | δ_T nicht einfach auf 0 setzen; K35a gegen Rang-eins-Tripel genügt nicht zur Eliminierung von Rang-zwei-Tripeln |
| W3: zweiter Hasse-/Ableitungsschritt | Zusatzterm R(D₂X,D₂Y) muss separat kontrolliert werden | kein automatischer Übertrag des alten 2≠0-Beweises |
| (9), t_all, FP3, Konstant-Syzygien, zweite Fundamentalform | als Ziele/Definitionen und mehrere Teilabschätzungen charakteristikfrei | odd-Rangschluss braucht zusätzliche Fehlerkopplung und Diagonalkernbudget |
| nächste Koszul-Schicht k₂=0 | charakteristikfrei, nur Koeffizientenvergleich und Kommutativität | brauchbarer neuer gemeinsamer Ansatz |
| Split-Flattening, Spurdualität (sl₂) und gemeinsame Defektkorrektur | charakteristikfrei; Annullator von sl₂ weiterhin KI₂ | gute Alternative zu gewöhnlichem symmetrischem Differenzieren |
| Hilbert-/Punktgeometrie auf Ω | viele elementare Dimensionsaussagen charakteristikfrei, manche geometrischen Hilfslemmata nicht | Fano-/Frobenius- und nichtreduzierte Jet-Phänomene müssen eigens behandelt werden |

**hergeleitet (Prosa)** — Die vollständige δ_T-Kontrolle ist nicht mit der Hasse-Ableitung selbst gleichzusetzen. Hasse-Leibniz stellt die korrekten Taylor-Koeffizienten wieder her, gibt aber nicht automatisch die Inklusion des zweiten Fehlerraums im ersten. Fable §2.1–2.3 liefert eine gute gemeinsame Sprache: ∇^[k]=D⁻¹∂^[k]D, mit ∂^[k]a_i=(−b₀)^{k−1}c_i. Aus der Hasse-Leibniz-Regel folgt für h∈H_λ die Kongruenz b₀c_λh≡c_λ∇h mod K′+ℓK′. Daraus t_λ=rk(h↦P(c_λκ(h))) mit κ(h)=π(h)−b₀h∈K′. Das ist auch bei 2=0 eine brauchbare Faktorisierung, nicht schon die für 39/8 notwendige stärkere Rangkappe.

**übernommen (Quelle)** — `gemini-5-kronecker.md` beschreibt die polynomiale Büschelform C₀+zC₁+z²C₂. In Charakteristik 2 bleibt beim ersten Ableiten nur C₁; auf ker C₁ entkoppelt sich die Variation im Parameter z². Positive minimale Indizes können schon in kleinen lokalen Modellen auftreten. Eine reine Umstellung auf Hasse- statt gewöhnliche Ableitungen oder eine Klassifikation lokaler ε=1-Kronecker-Blöcke liefert aus sich heraus keinen relativen Verlust. Auch die Zahl der positiven minimalen Indizes κ_p muss mit d_Ω bzw. den tatsächlichen Trägerblöcken gekoppelt werden.

### 5.2 Ein Unterschied der Beweisstruktur, kein nachgewiesener Rangunterschied

**übernommen (Quelle)** — Besonders aussagekräftig ist die von AG-Empirie §3.1 gemeldete gleiche HK-Konstruktion m=3,r=15: In Charakteristik ungleich 2 ist (n,s,v,g,d,e,h*,L)=(0,0,0,0,0,0,3,0); in Charakteristik 2 (1,0,1,0,0,1,0,6). In beiden Fällen x=3. Die h*-Kosten wechseln zu v und e, während der Rang gleich bleibt. Die 186 gekoppelten oder blockweisen reinen d-Beispiele in AG-Kurzverfahren mit H_λ≠0 und t_λ=0 zeigen ebenfalls eine ausgeprägte Veränderung der Zwischenräume gegenüber ungerader Charakteristik, aber keine Absenkung des exakten Rangs unter 5m.

**hergeleitet (Prosa)** — Ein Wechsel in der Rangbuchhaltung ist also kein Beleg für eine andere asymptotische Steigung. Da 5m eine ringunabhängige Konstruktion besitzt, können kleine Charakteristiken höchstens bessere exakte Verfahren eröffnen, nicht das Ziel nach oben verschieben. Dass die gegenwärtige Ranguntergrenze bei 2=0 etwas schwächer ist, misst bisher den Stand der Argumente. Der Beweis über eine Erweiterung von F₂ auf einen hinreichend großen Körper muss die Aussagen tatsächlich in der Charakteristik erhalten; eine gute generische Wahl beseitigt keinen fehlenden Faktor 2.

### 5.3 Punktgeometrie: warum der PDF-Hinweis relevant ist

**hergeleitet (Prosa)** — Ein kleines unabhängiges Beispiel für das Risiko einer ungeprüften Übertragung gewöhnlicher Tangentenargumente: In Charakteristik 2 verschwinden die Kubiken

$$f_1=xy(x+y),\quad f_2=xz(x+z),\quad f_3=yz(y+z)$$

an sämtlichen sieben rationalen Punkten von P²(F₂). Für einen Punkt p=(a:b:c) ist F_p=c²f₁+b²f₂+a²f₃ eine nichttriviale Kubik, die dort singulär ist: Ihre drei partiellen Ableitungen an p sind c²b²+b²c², c²a²+a²c², b²a²+a²b², also null. Da die Euler-Identität bei Grad 3 in Char. 2 den Koeffizienten 1 hat, liegt p auf der Kubik. Hingegen erzwingt die gewöhnliche Euler-Identität bei Grad 2 in Char. 2 nicht, dass ein Punkt mit verschwundenem Gradienten auf der Konik liegt. In einer Jet-Matrix müssen deshalb die Wertebedingungen bei einem doppelten Punkt ausdrücklich enthalten sein. Das Fano-Beispiel zeigt lediglich eine geometrische Besonderheit; es ist keine tatsächliche Ω-Konfiguration eines kurzen Brent-Verfahrens.

**offen** — In der A-Familie muss die Hilbertfunktion der tatsächlichen Normalen mit ihren durch k,Tk,Nk bestimmten Richtungen und den Kopplungen auf Y kombiniert werden. Eine reine Klassifikation reduzierter Punktmengen oder ein charakteristik-0-Satz über gewöhnliche Geraden greift zu kurz. Der PDF-Bericht weist auf genau diese Gefahr hin. Für A₉ sind der Defekt der regulären Geraden und nichtkollineare K-Zweige die geeigneten Tests; ohne eine lokale und dann globale Kopplung erklärt das noch keine Steigung für m→∞.

## 6. Verbleibende Wege und nächste Sätze (Kontrollpunkt 6)

### 6.1 Rangschranke (9): der kürzeste konkrete Weg zu 39/8

**hergeleitet (Prosa)** — Aus der Eckanalyse folgt der tatsächlich benötigte relative Verlust. Setze D_verl=d_Ω+g−t_λ≥0. Dann

$$(9)\quad\Longleftrightarrow\quad4D_{\rm verl}\ge3d_\Omega+g-5d_Y.$$

Im reinen d-Stratum lautet das D_verl≥3d_Ω/4, also t_λ≤d_Ω/4. Das ist eine erhebliche Verbesserung der bisherigen Kappe t_λ≤d_Ω, keine bloß marginale Verschärfung. Schon die schwächere (9′) aus §1.3 reicht für 39/8. Für den Bereich, in dem r/m≥39/8 ohnehin feststeht, muss keine zusätzliche Zeile erzwungen werden; man kann das Lemma auf hypothetische Gegenverfahren konditionieren. Dies erweitert den verfügbaren Raum an Hypothesen und vermeidet Forderungen, die in langen Verfahren offensichtlich falsch sind.

**übernommen (Quelle)** — Die genauen Teilgrenzen sind in AG §2.1 enthalten: Bei 2≠0 gilt

$$3m+2v+19d_Y+19e+6h^*+2\nu\le10x+5d_\Omega.$$

Für d_Ω=o(m) folgt daraus liminf r/m≥243/50 (nicht zwingend die exakte endliche Schranke 243m/50). Im Stratum d_Ω=1 meldet AG die zusätzliche Aussage t_λ≤v+h* und daraus

$$3m+17d_Y+17e+4h^*+2\nu\le9x+6,\qquad r\ge(73m-2)/15.$$

Sie besitzt nach Lagebild noch keine unabhängige Gegenlesung. Das bestätigt, dass kleine d_Ω-Schichten nicht genügen: Es bleiben extensive d_Ω und/oder viele Blockdefekte. Die genaue Relation ist (9), nicht ein pauschales relatives t_λ/τ-Budget. Das explizite Verfahren in AG §3 mit t_λ=t_all=κ_p=τ=1 schließt eine allgemeine t_λ≤cτ mit c<1 aus.

**offen** — Konkretes nächstes Lemma (klein): Bei d=d_Ω=1,g=d_Y=0 gilt t_λ=0. In Fable §2.4 ist dies auf eine einzige Formfrage gebracht: Für j*=τ₁j₁+τ₂j₂ aus κ(H_λ) folgt ψ(j*)=0; zu zeigen ist φ(j*)=0. Im ganzen J wäre φ proportional ψ eine hinreichende, womöglich zu starke Forderung. Der richtige minimale Satz ist die Kerninklusion *auf der tatsächlichen Bildmenge* der j*. Hier müssen Brent/FE über die abstrakte Büschelsymmetrie hinaus benutzt werden. AG-Kurzverfahren §3 liefert erstmals nichttriviale echte Char.-2-Vergleichsverfahren in dieser Schicht. Als Erfolg zählt eine Herleitung oder ein vollständiges exaktes Gegenverfahren, nicht weitere Nullmessung.

**offen** — Konkretes nächstes Lemma (groß): Eine summierbare Verlustabschätzung über Stabilisatorblöcke B, etwa mit den vorhandenen δ_B,τ_B und Größen b_B,

$$t_{\rm all}\le\sum_B\min\{\tau_B,\max(0,b_B-2)\delta_B\},\qquad \sum_B\delta_B\le d_\Omega,\quad\sum_B\tau_B=q.$$

Die Summe ist bereits R8 FP3; neu wäre eine Kopplung mit κ_p, die bei wachsendem d_Ω die oben nötige extensive Verlustzeile liefert. Man darf nicht annehmen, dass die Blockindikatoren auch T₀ stabilisieren; das ist Fables konkrete offene Stelle. Ein guter Ansatz ist ein Quotient der zweiten Fundamentalform auf dem Syzygienraum, dessen konstante Teile nach AG A3 verschwinden, kombiniert mit der minimalen Basis und dem interpolierenden Polynom auf jedem tatsächlichen Träger. Die Grad-1-Spezialnormierung aus FP5 darf nur benutzt werden, wenn SC auf Y erhalten bleibt. Andernfalls bleibt der generische γ-Beitrag bestehen (AG §2.2).

**hergeleitet (Prosa)** — Höchste konkret berechnete Steigung beim alleinigen Erfolg von (9): 39/8 bei 2≠0, 165/34 im all-LP. Ohne weitere neue Information keine 4,9. Für 4,9 müsste der ganze Ansatz z.B. eine weitere Zeile mit s≤(3−δ)d plus Kontrolle anderer Defekte liefern; bloße Verbesserung der s-Kappe allein ist nach GA §4 unzureichend. Nächstliegende Arbeit: R8 B.1–B.5, AG §§2,4,5, Fable §§2.2–2.6, gezielte Empirie. Dieser Weg ist kurzfristig am besten operationalisiert, für Z1 aber nur ein Einstieg in eine größere Kopplungstheorie.

### 6.2 Koszul-Schicht und globale Ketten-/Defektkopplung

**hergeleitet (Prosa)** — Aus k₂=0 (s. §1.4) erhält man unmittelbar das neue Budget

$$L=n+5v-3(s-i)-h_2.$$

Setzt man dieses statt L≤n+5v in die bisherige odd-quadratische Abrechnung ein, verbessert sich Q21 um 6(s−i)+2h₂. Genauer: LPQ liefert 6n≤L+6B+q_Y+3e_Ω+δ_T; Q19 und EE≤2R geben 6B+3e_Ω≤6(B+R)≤12g+24d−6ν, Q20 liefert q_Y≤h*+4ν. Damit

$$5s+3(s-i)+h_2\le12g+24d+h^*-2\nu+\delta_T.$$

Multipliziere diese Zeile mit 2 und verwende DIM1/2 zur Eliminierung von s,d. Es folgt charakteristikfrei, soweit derselbe quadratische Zeuge LPQ mit seinem Verlust benutzt wird,

$$25x+2\delta_T\ge6m+9v+5g+48e+17h^*+4\nu+6(s-i)+2h_2.$$

Bei 2≠0 setzt man δ_T=0. Bei 2=0 kann die neue Ketteninformation also direkt einen Teil der Verluste bezahlen, wenn eine geeignete zusätzliche Relation zu δ_T gelingt. Gegenüber GA ist die neue Anwendung von k₂=0 der wesentliche Schritt, nicht die Entdeckung des Koszulkomplexes selbst. (Der Übergang ist mit dem Kettenverlust in R8 §B.6/B.7 abzugleichen.)

**hergeleitet (Prosa)** — Die neuen Zahlen geben ein überprüfbares Zwischenziel: Auf hypothetischen Verfahren mit x<Xm genügt eine Untergrenze

$$9v+5g+48e+17h^*+4\nu+6(s-i)+2h_2-2\delta_T\ge(25X-6)m.$$

Für 39/8 ist die rechte Seite 27m/8, für 4,9 ist sie 13m/2, für 5 ist sie 19m. Diese ausreichende Bedingung muss *nicht* für alle realen Verfahren bei oder oberhalb des Ziels gelten; z.B. der HK-Punkt bei 2≠0 hat linke Seite 17m und x=m. Es wäre deshalb falsch, die letzte Zeile pauschal als notwendige Bedingung für jedes HK-Verfahren zu fordern.

**übernommen (Quelle)** — GA §4 liefert außerdem die scharfen Schwellen für einzelne neue Kappen:

| Ziel | x/m≥X | s≤αd (größtes α) | u≤βd (größtes β), alle / odd | d≥γn (kleinstes hinreichendes γ) |
|---|---:|---:|---|---:|
| 4,85 | 1/4 | 23/5 | 89/75 / 9/5 | 5/23 |
| 39/8 | 3/8 | 3 | 0 / 1/5 | 1/3 |
| 4,9 | 1/2 | keines ≥0 | keines ≥0 | 5/11 |
| 5 | 1 | keines ≥0 | keines ≥0 | 1 |

**hergeleitet (Prosa)** — Unabhängige elementare Kontrolle zweier Schwellen: Aus DIM2 und 5s≤15d folgt 3m≤8x−10g−15e−5h*≤8x. Für die letzte Spalte: n≥3(m−x)/5+d und d≤x/2 ⇒ d/n≤5x/(6m−x) für x<m. d≥[5X/(6−X)]n erzwingt x≥Xm. Das ist keine neue Strukturabschätzung. d≥n ist zudem als *unbedingte* Zeile für alle realen Verfahren falsch: In der HK-Konstruktion Char. 2 mit n=1 und d=0 liegt bereits ein Gegenbeispiel vor. Der Satz müsste auf hypothetische kurze Verfahren eingeschränkt oder zu einer g,d,e-Kopplung abgeschwächt werden. n≤g+d+e ist genau die Zielschranke in anderer Schreibweise; ein unabhängiges Argument ist nötig.

**offen** — Nächster Satz mit echtem strukturellem Inhalt: Eine begrenzte Gesamtkettentiefe oder eine globale Kostenbilanz, die s−i, h₁, h₂ und die gemeinsamen projizierten Fehler mit g,d,e und dem Diagonalkern verbindet. Fable §2.5 T1/T2 sagt, dass J keinen Vektor auf einer einzelnen Faser trägt und die Kette J_j schließlich null wird. Dies allein gibt nur einen endlichen Abbruch für jede Zerlegung, nicht eine uniforme maximale Tiefe. R8 §B.7 illustriert mit polynomiellen Ketten, wie n quadratisch und v nur linear mit der Tiefe wachsen können. Es gibt keinen Beleg, dass dieses abstrakte Modell die vollständigen Brent-Gleichungen erfüllt. Ein geeigneter neuer Satz müsste gerade diese Realisierbarkeit einschränken.

**offen** — Präziser Vorschlag für einen gestuften Test: Für jedes feste j die Zahlen dim J_j, dim J_jP₁, h_j und die Restriktionen der Ω-Fehler und δ_T auf J_j erfassen; dann ein extensives Budget nach Summieren über die Kette suchen. Zunächst auf den beiden exakten Grenzprofilen aus §2 mit einem neuen i,h₂-Test, anschließend auf der gesamten Menge x/m≤3/8 und x/m≤1/2, jeweils als rationales LP mit vollständigem primal-dualem Zertifikat. Falls die neue Zeile auch beide alten Grenzprofile mit i=s,h₂=0 zulässt, ist sie nicht allein steigernd. Keine weitere Umgewichtung ohne neue Zeile. Der Fernziel-Benchmark ist eine Herleitung von D≤εx+O_ε(1) für beliebiges ε, oder ein uniformer Abbau um 5k aus §6.4.

**hergeleitet (Prosa)** — Bei Erfolg einer proportionalen Kappe n≤3d auf hypothetischen Gegenverfahren wäre 39/8 erreicht, bei 5n≤11d wäre 4,9 erreicht; für d≥n (dort konditioniert) wäre die Steigung 5 erreicht. Solange nur k₂=0 und die bisherigen Defektzeilen vorliegen, gibt es keine solche Verbesserung. Nächstliegende Arbeit: GA §5.2, AG-Empirie §3.2, die Fable-Verbindungs-/Kettenlemmata, R8 B.7; für die charakteristikfreie Version zusätzlich V-Q1 und die Hasse-Kronecker-Rechnung.

### 6.3 Exakte Blockroute mit vollständigem Rang-eins-Komplement

**hergeleitet (Prosa)** — Diese Route ist dem Ziel 5 inhaltlich am direktesten. R=6m+Δ_A−ℓ, daher ist die Aufgabe ein Verhältnis von *Anzahl* und *gemeinsamem Defekt* der Rang-zwei-Blöcke. Der isolierte Spezialfall Δ_A=0 genügt nicht für allgemeine r/m<5. Er könnte aber einen strukturellen Grund für die konstante Kostenrate eines Defekts zeigen.

**hergeleitet (Prosa)** — Quantitative neue Zwischenzielrechnung: Angenommen, die Blockanalyse liefert für hypothetisch kurze Verfahren eine echte obere Kappe

$$\ell\le m+c\Delta_A,\qquad c\ge1.$$

Schon ohne SC/FE gilt Δ_A≤2r−6m, also r≥[(6c−1)/(2c−1)]m. Im aktuellen gemeinsamen Rahmen ist das besser nutzbar: Δ_A=g+u+d_Ω+q≤2(g+d_Ω+q)≤4g+4d≤4x. Damit

$$5m-r\le(c-1)\Delta_A\le4(c-1)x,$$
$$x\ge\frac{m}{1+20(c-1)},\qquad r/m\ge\frac{24+1/(1+20(c-1))}{5}.$$

| gewünschte Steigung | hinreichende Kappe c bei Δ_A≤4x |
|---|---:|
| 4,85 | 23/20 |
| 39/8 | 13/12 |
| 4,9 | 21/20 |
| 5 | 1 |

**hergeleitet (Prosa)** — Diese Tabelle ist eine ausreichende lineare Folgerung, kein scharfes LP-Optimum und keine Behauptung, die Kappen seien schon verfügbar. Ein Rang-eins-Ergänzungslemma könnte z.B. zuerst c=13/12 im gemeinsamen Defektrahmen oder eine Kappe mit Rest O(1) liefern. Gelingt c=1+ε für beliebiges ε>0, mit einem von m unabhängigen Rest je ε, dann Z1=Z3. Bei c=1 und Rest O(1) ebenfalls. Eine selbständige Blockroute benötigt nicht einmal die Kopplung t_λ. Der Grund, warum die 5-nahe Kappe schwer ist, liegt in der gemeinsamen Gram-Struktur, nicht bloß in der Anzahl ℓ.

**offen** — Nächster Satz im Nullüberschuss: Für beliebiges m erzwingt vollständige Blockorthogonalität mit *ergänzendem Rang-eins-Teil* ℓ≤m. Die reduzierte Aussage B_u C_t A_u=δ_{tu}I₂ allein könnte wahr oder falsch sein; auch ein Gegenbeispiel hierzu würde nicht den vollen Satz widerlegen. Statt der falschen dim W₀≥2ℓ-Forderung müssen beide gemischten Blöcke und die duale Ergänzbarkeit verwendet werden. Die exakten HK-Beispiele mit Abhängigkeiten der s_u sind zwingende Positivkontrollen für jedes neue Argument. Bei Defekt eins als nächster Schritt: Die in `abflachung-bloecke/allgemein/antwort.md` B beschriebene Ergänzungsspanngrenze für allgemeines m herleiten (nicht weitere Enumeration allein).

**hergeleitet (Prosa)** — Nächster Satz für Δ_A>0 lässt sich sehr konkret formulieren. Sei Γ=RP⁻¹L, Π=UV, wobei U:F^Δ→F^N eine Basisinjektion des Komplements und V:F^N→F^Δ die zugehörige Projektion ist, VU=I. Da Γ und Π komplementäre Projektoren sind, gilt LU=0, VR=0, und

$$\widehat L=\binom{L}{V},\qquad\widehat R=(RP^{-1}\mid U)$$

sind zueinander inverse quadratische Matrizen (in geeigneten Koordinaten). Alle augmentierten Spalten sind also unabhängig. Die gemischten Blockgleichungen erhalten gemeinsam die Korrektur U_tV_u, vom globalen Rang Δ. Für ein fixiertes Rang-zwei-Kernsystem muss der Raum zulässiger augmentierter Rang-eins-Spalten mit ihren dualen Zeilen mindestens r−ℓ=6m+Δ−2ℓ Dimensionen besitzen; sonst kann das System nicht ergänzt werden. Dies ist ein rigoroser notwendiger Test und die verallgemeinerte Form der in der Defekt-eins-Suche verwendeten Ergänzungshürde.

**offen** — Gesucht ist ein nichttrivialer universeller oberer Rangtest für diesen zulässigen Spann, der bei ℓ>m+cΔ (zunächst Δ=0,1, später c=13/12) strikt kleiner als 6m+Δ−2ℓ wird. Eine lokale Schranke für jeden gemischten Block, in der die Korrektur Δ mehrfach gezählt wird, reicht asymptotisch nicht. Die Gram-Beschreibung erlaubt die gemeinsame Korrektur; sie zwingt noch nicht ihren optimalen Preis. Nächstliegende Arbeit: die beiden Blockberichte, der Paarraum N0, der Radar-Transfer §2.2. Für den Vollständigkeitstest ist auch der tatsächliche C/B- und nicht nur der A-Slot mitzuführen. Das ist ein c-Weg mit größtem potentiellen Nutzen für 5, aber derzeit ohne bekannte extensive Blockzählung.

### 6.4 Von Kleinprofilen zu einem Induktions- oder Kompressionssatz

**hergeleitet (Prosa)** — B-036 und B-037 zeigen, dass kleine Defektprofile uniform in k analysiert werden können. Ihre Aussagen 24k+11 und 24k+16 sind feste additive Gewinne über die alte Steigung 24/5, nicht Bausteine eines Satzes mit asymptotischer Rate 5, solange keine zusätzliche variable Verbesserung in k gefunden wird. Weder ein neuer Kleinfall noch das Ausschließen aller Ränge unter 5m bis zu einer weiteren festen Schwelle ersetzt ein globales Lemma.

**offen** — Konkretes nichtzirkuläres Induktionsziel: Für jedes hypothetische minimale Gegenverfahren der Breite m≥m₀ existiert ein k mit 1≤k≤m−3, eine Basisänderung im gemeinsamen Spaltenraum und eine Einschränkung auf m−k Eingangs- und die korrespondierenden Ausgangsspalten, bei der mindestens 5k tatsächliche Summanden verschwinden. Das kann z.B. nachgewiesen werden durch β_t, die auf dem neuen B-Raum null sind, oder γ_t, deren Ausgangsprojektion null ist; jeder eliminierte Summand zählt nur einmal. Die resultierende Zerlegung hat Länge ≤r−5k. Dann r≥5k+R_K(m−k); bei einem kleinsten Gegenverfahren widerspricht dies R_K(m−k)=5(m−k). Eine uniforme, endliche Schranke für m₀ würde die noch zu prüfenden Kleinformate genau bestimmen. Eine Variante mit mehreren Schritten und einem gesamten Fehler o(m) genügt ebenfalls für Z1, muss aber die Verluste über alle Schritte gemeinsam bilanzieren.

**hergeleitet (Prosa)** — Die konkrete 9→8-Substitution in der A₉-Normalform ist laut Lagebild redundant; die obige Forderung ist daher *nicht* einfach ein erneuter Auftrag, eine beliebige Spalte zu löschen. Sie verlangt fünf Produkte je gelöschter Spalte im tatsächlichen Verfahren. Für m→m−1 in einem kurzen Gegenprofil ist genau dieser Zusatz entscheidend. Wu–Pengs Pivotwahl (Radar-Transfer §2.3, Sekundärbericht) könnte bei der Suche nach einem kompatiblen Pivot helfen; sie garantiert nicht den Faktor fünf. Eine alte Induktion über Yang-Gleichheitsprofile müsste auf wachsende Defizite erweitert werden.

**offen** — Das nächste konkrete Projektstück ist, in der A₉/A₁₀/A₁₁-Familie die Y-Biorthogonalität und die Defektgeraden so auszuwerten, dass eine solche lokale Eliminationsrate oder eine echte Zerlegbarkeit als Konsequenz erscheint. Die Tensor-Υ- und Blockrahmen-Daten sind mögliche Startpunkte. Für E₁₁ und B₁₀/B₁₁ mit positivem Δ ist die gemeinsame Gram-Korrektur der natürliche Kandidat. Eine finite Klassifikation nur dieser Profile wäre wertvoll für die exakten Ränge m=9–11, aber nicht ausreichend für Z1. Erst ein wiederverwendbarer Satz mit parametrisierter Dimension ist eine Brücke zur Steigung 5.

### 6.5 Rechnersuche und exakte Zertifikate

**hergeleitet (Prosa)** — Dieser Weg hat eine besondere logische Asymmetrie: Ein einziges vollständig geprüftes Verfahren mit r<5m liefert eine endgültige negative Antwort für Z1–Z3 in der jeweiligen Charakteristik. Ein positiver SAT-/UNSAT-Bericht für die Nicht-Existenz kurzer Verfahren in einer endlichen Liste von Formaten liefert keine positive asymptotische Antwort. Unvollständige Flip-Graph-Wanderungen sind noch schwächer; es ist nicht bekannt, dass alle Zerlegungen einer Länge aus den verwendeten Startpunkten erreichbar sind.

**offen** — Nächstes Rechenziel sollte deshalb die Widerlegung der *neuen Hilfslemmata* sein. Für (9): untersuche r/m<19/3 bei t_λ>0 und nichttrivialem ker u_λ, vorzugsweise nahe 5m; zusätzlich die Zielschicht g=d_Y=0,d_Ω=1. Für die Blockroute: suche echte Rang-zwei-Kerne mit ℓ>m (zunächst m=6,7,8), verlange gleichzeitig die beidseitige Rang-eins-Ergänzung und schließlich die Brent-Gleichungen. Für die Kettenroute: gezielt große s/n und kontrollierte h₂, nicht die Häufigkeit trivialer H=0-Beispiele. In allen Fällen sind vollständige Brent-Prüfung, gemeinsamer generischer Rahmen und genaue Rangbedingungen zwingend. Für falsifizierte abstrakte Schnitte separat speichern, ob ein Gegenmodell nur die Relaxation oder tatsächlich Brent erfüllt.

**hergeleitet (Prosa)** — Eine algebraische Suche könnte für feste m und r über einem algebraisch abgeschlossenen Körper statt nur über F₂ arbeiten. Brent-Gleichungen sind polynomiale Gleichungen mit ganzzahligen Koeffizienten. Nichtnullbedingungen (z.B. Normierung und ausgewählte Minoren) lassen sich in endlichen Karten durch Hilfsvariablen für Inversen ausdrücken. Ein Idealzertifikat 1=Σ_i h_i f_i über Q würde eine bestimmte Instanz in Charakteristik null ausschließen und nach Nennerbeseitigung auch außerhalb endlich vieler schlechter Primzahlen. Die restlichen Primzahlen sind gesondert zu behandeln. Die Vollständigkeit aller Karten, insbesondere der Rang- und Rahmenvorgaben, wäre eigens zu zeigen. Ein SAT-Zertifikat über F₂ gilt dagegen nicht automatisch über F_{2^k} oder über dem algebraischen Abschluss. Das sind konkrete Möglichkeiten für einen kleinen, überprüfbaren Ausschluss, keine allgemeine Rangsteigung.

### 6.6 Rangfolge nach Aussicht auf das Fernziel

**hergeleitet (Prosa)** — Die Rangfolge ist eine Forschungsentscheidung, keine mathematische Erfolgswahrscheinlichkeit. Ich gewichte vor allem die Reichweite für Z1, nicht die Leichtigkeit des unmittelbar nächsten Lemmas. Für den nächsten kurzen Projektzyklus ist die Reihenfolge anders (siehe §7).

| Priorität für Z1 | Weg | Nächster überprüfbarer Erfolg | Höchste konkret ableitbare Steigung beim genannten Erfolg | Nähe zum Repo |
|---:|---|---|---|---|
| 1 | Exakte Substitution plus tiefere Ketten-/Paarraum- und Fehlerkopplung | k₂=0 in das Budget integrieren; neue extensive Zeile für s−i,h₂ und Fehler, zuerst x≥3m/8 | zunächst 39/8; d≥(5/11)n gäbe 4,9, eine uniforme o(m)-Defizitkontrolle 5 | GA §5.2; AG-Empirie §3; N0 |
| 2 | Vollständige Blockorthogonalität mit Rang-Δ-Korrektur und Rang-eins-Ergänzung | allgemeines Null-/Einsdefekt-Ergänzungslemma, dann Kappe ℓ≤m+(13/12)Δ_A | 39/8 mit obiger Kappe; c→1 oder c=1 und sublinearer Rest führt zu 5 | Blockberichte, Radar-Transfer, N0 |
| 3 | Gerichtete Ränge und (9)/(9′), neue global gekoppelte Projektionskappe | d_Ω=1 atomarer Test, dann summierbarer Verlust bei d_Ω∼m | 39/8 (odd) allein; Char. 2 mit weiteren zwei Kappen ebenfalls 39/8 | R8/AG/Fable; exakte Testverfahren |
| 4 | Strukturinduktion / Kompression | uniforme Eliminationsrate aus echten A-/B-/E-Profilen, kein bloßes Löschen einer Spalte | 5 bei dem globalen Abbaulemma; zunächst nur zusätzliche exakte Ränge | Lagebild, S7/S10, Familien |
| 5 | Hilbertfunktionen, Jets, Kronecker-Forney als Hilfswerkzeuge | exakte geometrische Vollständigkeitsbrücke bzw. Kopplung der minimalen Indizes mit d_Ω | lokal; keine eigene Steigung ohne Integration in Weg 1–4 | PDF, Fable, Gemini-5, A-Familie |
| 6 | SAT, endliche Algebra, Flip-Graph, Empirie als Hilfswerkzeuge | tatsächliche aktive Kurzverfahren und überprüfbare Ausschlusszertifikate | kein positiver asymptotischer Satz allein; echtes Gegenverfahren widerlegt alle Ziele | AG-Kurzverfahren, lokale Suchen |

**hergeleitet (Prosa)** — Warum 1 vor 3? Der kombinierte Substitutionsweg hat eine lange Kette realer Fortschritte und mit k₂=0 einen noch nicht verbrauchten strukturellen Gewinn; die heute genau untersuchte Zeile (9) ist dagegen selbst im Erfolgsfall nur 39/8. Warum 2 vor 3? Die Blockroute adressiert ℓ−m−Δ direkt und ist charakteristikfrei. Sie könnte ein vollständig anderes globales Argument eröffnen, besitzt aber bislang nur kleine und bedingte Ausschlüsse. Warum 4 nicht weiter oben? Der feste Familienweg ist stark, doch die entscheidende verlustfreie Eliminationsrate wurde noch nicht einmal für die kleinsten verbleibenden A-Zweige gefunden. Sollte aus der Blockroute ein solches Abbaulemma entstehen, würde sie an die erste Stelle rücken. Die Wege 1–4 sind keine disjunkten Forschungsprogramme; ein Ergebnis an einer Schnittstelle kann wichtiger sein als eine zusätzliche Nachkommastelle in einer isolierten Zeile.

## 7. Gesamteinschätzung und konkreter nächster Arbeitszyklus (Kontrollpunkt 7)

**hergeleitet (Prosa)** — Steigung 5 ist als Fernziel vernünftig und nicht durch die heute vorhandenen *exakten* Methodenbarrieren ausgeschlossen. Es ist jedoch mit den derzeitigen bekannten Zeilen und den derzeitigen lokalen Lemmata kein realistisches kurzfristiges Lieferziel. Die Differenz von 4,844 bis 5 sieht klein aus, entspricht aber einer qualitativen Lücke: x/m muss von etwa 0,22 auf 1 steigen. Die genaue Rangzielgröße D muss von positiv linear auf nichtpositiv bzw. zunächst sublinear gedrückt werden. Das ist keine Frage einer etwas besseren LP-Gewichtung. Selbst die vollständige Beseitigung von s oder u oder B isoliert liegt im gegenwärtigen Modell unter 4,9. Ein neuer Mechanismus ist erforderlich.

**hergeleitet (Prosa)** — Meine Empfehlung für die nächste Phase, in dieser Reihenfolge:

1. Das Stufe-14-Bündel 1647/340 und Yang+1 ab m≥12 sichern, mit den im Stufe14-Dokument angegebenen Abhängigkeiten und Statusgrenzen. Die beiden Schranken haben ihren rationalen Schnitt zwischen m=31 und 32; aufgerundete Gleichstände ändern daran nichts. Die vorhandenen Paarraumresultate sollten nicht hinter einem noch unbestimmten Fernziel zurückgestellt werden.
2. Einen klar abgegrenzten 39/8-Auftrag bei 2≠0 verfolgen: (9′) genügt; atomarer Fable-Test, dann globale FP3/κ_p-Verzahnung. Abbruchkriterium: Die neue Aussage muss auch extensive d_Ω behandeln; wenn sie lediglich d_Ω=0,1 erneut ausschließt, als Kleinfallresultat ablegen, nicht als Steigungserfolg. Für 2=0 parallel ein echtes verbessertes δ_T-Budget und eine Ersatzkopplung für σ prüfen, mit 63/13 oder 606/125 als überprüfbaren Teilschwellen. Kein Anspruch, dass einer dieser Sätze bereits gilt.
3. Einen unabhängigen explorativen Blockstrang mit einem präzisen Ziel erhalten: allgemeiner Ergänzungstest bei Δ_A=0,1, danach ein *gemeinsamer* Preis der Korrektur. Jedes neue Lemma durch die W₀-Gegenbeispiele, echte HK-Verfahren in beiden Charakteristiken und die 438 noch offenen Hilfstupel der Viererschicht testen. Ein Ausschluss der isolierten Kernkonfigurationen ist nicht erforderlich, wenn die Ergänzungsbedingung sie ausschließt.
4. Die nächste Koszul-Schicht mit den neuen Größen tatsächlich in die quadratische Fehlerrechnung einsetzen und ein neues exaktes Zertifikat erstellen. Vor weiteren großen Kleinfall-Enumerationen die Frage stellen, welche Struktur auf beliebige m verallgemeinert werden kann. Einen neuen reinen LP-Lauf nur akzeptieren, wenn die neue Zeile unabhängig hergeleitet oder als ausdrücklich hypothetischer Zieltest gekennzeichnet ist.
5. Kleine Ränge m=9–11 weiter verfolgen, aber nach der strukturellen Übertragbarkeit priorisieren: A₉ (Char. 2), der gemeinsame A₁₀/A₁₁-Kopplungssatz und die positiven Überschussschichten. Bei jeder endlichen Suche vollständige Überdeckung, tatsächliche Brent-Bedingungen, Körperreichweite und Zertifikat getrennt angeben. Nicht jedes offene Hilfstupel braucht eine eigene dauerhaft gepflegte Beweisspur.

**hergeleitet (Prosa)** — Zum vorgeschlagenen kleineren Ziel „Z2 auf bestimmten Restklassen“: In der hier definierten exakten Rangfamilie ist das bei unendlich vielen m und festem c bereits äquivalent zur ganzen Hopcroft–Kerr-Aussage. Das sollte in künftigen Auftragsformulierungen ausdrücklich stehen. Wirklich kleinere Ziele sind z.B. 39/8, 4,9, feste Verbesserungen von Yang in beliebigen Klassen, oder exakte Gleichheit auf endlich vielen weiteren m. Man kann den Beweisweg asymptotisch organisieren, aber nicht die mathematische Zielstärke durch bloßes Einschränken auf eine unbeschränkte Teilfolge reduzieren.

**offen** — Ob die Substitutionsmethode mit noch unentdeckten Kopplungen tatsächlich bis 5 reicht oder ein grundsätzlich neuer exakter Struktursatz nötig ist, bleibt unbekannt. Die Grenzrangbarriere sagt, dass eine solche Neuerung die Exaktheit der Zerlegungen nutzen muss; sie sagt nicht, wie. Es gibt derzeit auch keinen belastbaren Grund für verschiedene exakte asymptotische Steigungen in verschiedenen Charakteristiken. Ich würde 39/8 als nächstes messbares Ziel festlegen und 5 nicht aufgeben. Der größte langfristige Erkenntnisgewinn wäre ein nachvollziehbarer gemeinsamer Defektpreis bzw. ein exakt rangbewahrendes Kompressionsprinzip, auch wenn dessen erste Version noch nicht 5 erreicht.

## Anhang A. Leseprotokoll und Reichweite der Überprüfung

**übernommen (Quelle)** — Alle folgenden Pfade beziehen sich auf den am Anfang genannten festen Commit. Abgerufen wurden nur die Auftragsdatei und die erlaubten Dateien; bei Ordnern `ergebnisse/` und `versuche/` die zugelassenen Dateilisten. Keine der verbotenen Dateien wurde als Quelle geöffnet. Die in zitierten Berichten enthaltenen eigenen Leselisten oder Verweise auf solche Dateien sind keine von mir nachverfolgten Quellen. `STATUS.md` ausschließlich für die Tabelle Hauptergebnisse ausgewertet; `chatgpt-restprofile-9-11.md` für §0. Kein Repo-Write.

**offen** — Lesetiefe: Der Abruf einer vollständigen Datei durch die Schnittstelle ist nicht dasselbe wie die vollständige gedankliche Durcharbeitung. Bei mehreren langen Sammelantworten war die sichtbare Ausgabe begrenzt; die betreffenden Texte wurden nachgefordert oder schwerpunktmäßig ausgewertet. Insbesondere die älteren Ergebnisnachweise und langen Rechnungsanhänge der Spezialberichte habe ich nicht Zeile für Zeile geprüft. Damit ist die ausdrücklich gewünschte vollständige gründliche Lektüre *nicht für jeden Unterabschnitt sämtlicher Quellen erreicht*. Die nachfolgende Liste macht die verbleibende Einschränkung prüfbar; keine unbekannten Abschnitte werden als selbst kontrolliert ausgegeben.

| Erlaubte Quelle | Lesung / Verwendung |
|---|---|
| `erkundung/auftrag-chatgpt-wegekarte-steigung-fuenf.md` | vollständig, zweimal am fixierten Commit |
| `erkundung/README.md` | Inhaltsübersicht gelesen, zur Orientierung |
| `erkundung/lage-n2m.md` | vollständig; später nochmals Lage-/Steigungszeilen kontrolliert |
| `erkundung/stufe14-vorbereitung.md` | Hauptabschnitte, Bündel und Abhängigkeiten ausgewertet, Randdetails überflogen |
| `STATUS.md` | nur Tabelle Hauptergebnisse |
| `ergebnisse/` (`rang-327.md`, `rang-328.md`, `rang-444.md`, `schranke-familie-3.md`, `schranke-familie.md`) | alle abgerufen; Aussagensätze, Einordnung, Gliederungen und Schlüsse gelesen, interne Einzelbeweise/Anhänge überflogen |
| `erkundung/s7-einschaetzung.md` | Kernaussagen Übertragbarkeit, Restprofil, Gegenprobe, Literatur und Empfehlung; längere Belegmatrizen überflogen |
| `erkundung/s10-einschaetzung.md` | Kernaussagen Lemma A/B, empirische Kontrolle, Verkürzung und n=4; längere Detailabgleiche überflogen |
| `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` | vollständig in mehreren Abschnitten einschließlich Anhängen A/B abgerufen und gelesen; Primalpunkte, wesentliche Dualzeilen, Zieltabellen und beide nächsten Wege kontrolliert; Skripte nicht erneut ausgeführt |
| `…/chatgpt-ecke-deltaA-vier.md` | Defektrechnung, N0/N1, Viererschicht und Steigungsgewichte; lange Enumerationsdetails überflogen |
| `…/chatgpt-8-rangschranke.md` | Zielrechnung, gerichtete/projizierte Ränge, Blockabschätzung und Kettenhindernis; nicht jede Teilherleitung/Anhang neu geprüft |
| `…/antigravity-rangschranke.md` | wesentliche Teilsätze, A1–A4, aktive Realisierung, Rahmenproblem und Empfehlungen; Rechenanhang überflogen |
| `…/antigravity-empirie-rangschranke.md` | empirische Kerndaten und §3.1–3.2 gezielt gelesen, k₂=0 nachvollzogen; alle Ausgabelisten nicht neu geprüft |
| `…/antigravity-kurzverfahren-tlambda.md` | zentrale Daten §§0–1, reine d-Schicht, aktive Beispiele und Grenzen; lange Rohausgaben überflogen |
| `…/fable-rangschranke.md` | Zusammenhang, Fundamentalform, Faktorisierung, atomarer Test und Grenzen §2.1–2.6, LP-/Empiriekern; übrige technische Detailrechnung überflogen |
| `…/gemini-5-kronecker.md` | Büschel- und Charakteristik-2-Kernaussagen, Schluss; übrige Herleitungen überflogen |
| `erkundung/steigung-bauplan/bauplan.md` | Rahmen, Schnittstellen und Arbeitsreihenfolge; einzelne Lean-Signaturen überflogen |
| `erkundung/char2-allgemein/bestandsaufnahme.md` | W1–W3, Ausfallfolgen, Empfehlung und Grenzen; ältere technische Codeblöcke überflogen |
| `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` | §0 ausgewertet, keine späteren Abschnitte als Quellen verwendet |
| `erkundung/abflachung-bloecke/antwort.md` | Blockidentität, Rangtests, Ergänzung und Gegenproben; einzelne numerische Details überflogen |
| `erkundung/abflachung-bloecke/allgemein/antwort.md` | Spurdualität und Gegenbeispiel, kleine Dimensionen, Defekt-eins- und Ergänzungstest; Suchskript nicht erneut ausgeführt |
| `erkundung/abflachung-bloecke/literatur/einordnung.md` | vollständig, Grenze des m=2-Beispiels mit allgemeinem Blockbericht abgeglichen |
| `archiv/gedaechtnis/grenzrang-244.md` | vollständig |
| `erkundung/radar/radar-2026-12-06.md` | Themen, Quellen- und Strategieabschnitte; keine selbständige Aktualisierung sämtlicher Meldungen |
| `erkundung/radar/methodentransfer-antigravity.md` | Split-Sättigung, Gram-Transfer und Pivotwahl, Vergleichstabelle; lange Quellenauszüge/Details überflogen |
| `erkundung/literatur/literatur-nachpruefung.md` | Literaturabgleich, Nazarov und Nachträge gelesen; Originale nicht erneut beschafft |
| `erkundung/literatur/gemini-literatur-32m-notiz.md` | vollständig |
| `erkundung/s7-05-literatur.md`, `erkundung/s10-02-literatur.md` | zentrale Literaturbefunde ausgewertet; bibliographische Einzelheiten überflogen |
| `lit/QUELLEN.md` | Quellenliste, HK-/Yang- und Formatabgleich; ältere Detailtabellen überflogen |
| `versuche/README.md`, `V-M3-moduldefekt.md`, `V-Q1-diagonalkern-rang-drei.md`, `V-Q2-kleinstfall-strassen-bloecke.md`, `V-R9-relativer-rangverlust.md`, `V-S1-12-simp-matrixliterale.md`, `V-S2-16-f-daten-58.md` | alle sechs Vermerke und README gelesen; keine dort referenzierten Zusatzdateien geöffnet |
| `erkundung/literatur/gemini-deep-research-barrieren.pdf` | tatsächlicher PDF-Blob `db3ff02c612558c9f68f95fc1320b6a08d6caa5e` über GitHub in Base64, 26 Seiten. PDF-Streams und ToUnicode-Zuordnungen dekodiert; Text aller Seiten erschlossen, in mehreren Ausgaben gelesen. Einige lange Mittelpassagen/Quellenlistendetails nur überflogen; keine visuelle Kontrolle der internen PDF-Seiten, Formel-/Layout-Extraktion nicht vollständig zuverlässig. Kein Anspruch auf Nachprüfung jeder Literaturangabe. Für die entscheidende Grenzrangbehauptung wurde der zugängliche Originalsatz zusätzlich visuell kontrolliert. |

**hergeleitet (Prosa)** — Eigene mathematische Nachrechnungen in diesem Bericht: Primalpunkte an den tragenden Zeilen, Dualschluss auf die Steigungen, k₂=0 (Koeffizientenargument), Grenzrang-Blockzusammensetzung und Koszul-Dimensionsmaximum, Subadditivitätsäquivalenz der drei Ziele, Defizitbrücke D, Fano-Kubikbeispiel, Einsetzen des neuen Koszul-Verlusts in Q21, quantitative Blockkappe c und augmentierte Ergänzungsmatrix. Diese Ableitungen sind als Prosa bezeichnet; sie ersetzen keine unabhängige Abnahme des Projekts. Kein numerischer Suchlauf, kein vollständiger LP-Neulauf, kein Lean-Lauf. Die genannten Testzahlen und LP-Optima stammen aus den jeweiligen Repo-Berichten.

## Anhang B. Literatur und Quellenkritik

**übernommen (Quelle)** — Die Primärliteratur, die ich in diesem Durchgang extern eingesehen habe oder deren Aussagen aus den zugelassenen Projektberichten wiedergegeben werden. „Repo“ bezeichnet ausschließlich dort dokumentierten Lesestand; es bedeutet nicht meine eigene Primärlektüre. Die 2026er-Angaben werden nicht als neue, unabhängig verifizierte Sätze eingeführt. Bei nicht erreichbaren Volltexten ist bewusst keine mathematische Abhängigkeit von einer neuen externen Behauptung aufgebaut worden.

| Autor, Titel, Jahr, Link | Zugriff und Verwendung |
|---|---|
| Austin Conner, Alicia Harper, J. M. Landsberg, *New lower bounds for matrix multiplication and det₃*, 2019/2023, [Preprint](https://arxiv.org/abs/1911.07981), [DOI](https://doi.org/10.1017/fmp.2023.14) | eigener Zugriff auf Primärtext §§1–1.1, Theoreme 1.3,1.4 und deren Seite visuell kontrolliert; nicht alle nachfolgenden Nachweise gelesen; direkte Grundlage für §3.2 |
| Valery B. Alekseyev, *On the Complexity of Some Algorithms of Matrix Multiplication*, 1985, [DOI](https://doi.org/10.1016/0196-6774(85)90019-7) | eigener Zugriff auf Verlagsabstract, Rang 11 über beliebigem Körper dort ausdrücklich genannt; kein vollständiger Nachweis neu gelesen |
| Joseph Ja'Ja', Jean Takche, *Improved lower bounds for some matrix multiplication problems*, 1985, [DOI](https://doi.org/10.1016/0020-0190(85)90016-X) | bibliographische Angaben extern bestätigt; Schranke für F₂ nur aus Repo-Sekundärbericht, nicht Originalvolltext |
| J. E. Hopcroft, L. R. Kerr, *On minimizing the number of multiplications necessary for matrix multiplication*, technischer Bericht 1969, Artikel 1971, [Cornell-Bericht](https://hdl.handle.net/1813/5902), [DOI](https://doi.org/10.1137/0120004) | laut `lit/QUELLEN.md` Projektlesung des technischen Berichts, nicht des Artikels; hier aus Repo übernommen (obere Schranke auch Auftragsprämisse) |
| Jason Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, 2026, [arXiv:2609.14393](https://arxiv.org/abs/2609.14393) | laut Repo v3 vollständig gelesen; eigene externe Primärlesung nicht erfolgt; historische Vergleichsschranke aus Repo |
| Askar Tsyganov, Uliana Parkina, Sergey Samsonov, Maxim Rakhuba, *A lower bound for ⟨3,2,m⟩ matrix multiplication*, 2026, [arXiv:2609.22054](https://arxiv.org/abs/2609.22054) | laut Repo Volltext v1; hier nur dortiger Lesestand |
| Yaroslav Shitov, *Determining the tensor rank of (2,2,m) matrix multiplication with GPT-5.6 Sol*, 2026, [DOI](https://doi.org/10.13140/RG.2.2.29432.61441) | sekundär aus Yang/Repo, kein eigener Volltext; für m=2 ist Alekseyev unabhängig als Quellenangabe vorhanden |
| A. Novikov, N. Vũ, M. Eisenberger et al., *AlphaEvolve: A coding agent for scientific and algorithmic discovery*, 2025, [arXiv:2506.13131](https://arxiv.org/abs/2506.13131) | Tabellen und Notebook laut Repo gesichtet, hier nicht erneut; nur Kontext zur breiteren Vermutung |
| Andrew I. Perminov, *Fast Matrix Multiplication in Small Formats: Discovering New Schemes with an Open-Source Flip Graph Framework*, 2026, [arXiv:2603.02398](https://arxiv.org/abs/2603.02398) | laut Repo §7.4 gelesen; hier nur Sekundärangaben zu Suche und Verfahren |
| Benoit Lacelle, *A catalog of fast matrix multiplication algorithms with exhaustive derivations*, 2026, [arXiv:2606.13408](https://arxiv.org/abs/2606.13408) | Projektlesung §§1–3,7,10; keine eigene Aktualisierung |
| Chengu Wang, *Automated Lower Bounds for Tensor Rank over Finite Fields*, 2026, [arXiv:2603.07280](https://arxiv.org/abs/2603.07280) | Projekt: Auszüge, hier nur sekundär |
| V. Nazarov, *A Lower Bound for Bilinear Complexity of Matrix Multiplication over a Finite Field*, 2023, [englische DOI](https://doi.org/10.3103/S0278641923040155) | laut Literatur-Nachprüfung russisches Original projektintern gelesen; hier Sekundärbericht, keine eigene Originallektüre |
| Markus Bläser, *Lower bounds for the multiplicative complexity of matrix multiplication*, 1999, [DOI](https://doi.org/10.1007/s000370050028) | Repo-Zitat, kein eigener Volltext, nicht als neues Resultat genutzt |
| G. D. Forney Jr., *Minimal Bases of Rational Vector Spaces, with Applications to Multivariable Linear Systems*, 1975, [DOI](https://doi.org/10.1137/0313029) | methodischer Hintergrund der PDF-/Kronecker-Diskussion; keine konkrete externe Satzanwendung |
| Weronika Buczyńska, Jarosław Buczyński, *Apolarity for border cactus decompositions*, 2026, [arXiv:2601.19558](https://arxiv.org/html/2601.19558v1) | HTML-Primärtext §1 eingesehen, nicht vollständig gelesen; keine Anwendung der dortigen neuen Theoreme; Barriere §3.1 elementar hergeleitet |

**offen** — Weitere 2026er-Verweise des PDF-Berichts und des Radars (u.a. Yang–Zhao et al. `arXiv:2609.18722`, Tomar `arXiv:2610.11823`, Wu–Peng `2612.00461`, die im PDF genannten neuen Arbeiten zu Hilbertfunktionen und Kompressionsräumen) sind hier lediglich Forschungsanregungen aus Sekundärquellen. Die Versuche, einige davon extern als vollständigen Primärtext zu öffnen, waren nicht erfolgreich bzw. ergaben keinen vollständig gelesenen Nachweis. Die im Bericht genannten Transfermöglichkeiten werden daher nicht als externe Theoreme benutzt. Ihre genaue Prüfung muss jeweils vor einer Verwendung als Prämisse erfolgen. Insbesondere behaupte ich weder eine vollständige aktuelle Neuheitssuche noch eine Verifikation der 2026er-Quellenliste. Alle für den Grenzrang-Barriereschluss benötigten externen Zahlen stehen bereits in CHL 2019/2023; die restlichen neuen Aussagen sind aus den Repo-Dimensionen explizit abgeleitet oder als offene Arbeitsziele markiert.
