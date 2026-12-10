Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ — Wegdatei für ρ = 3, Fassung 2

**übernommen (Quelle)** — `Justus42/matmul-rank-n2m`, `main`, Commit [a6cf01429ae8d5a402ec60b6b2f3cd363ba5f2ad](https://github.com/Justus42/matmul-rank-n2m/commit/a6cf01429ae8d5a402ec60b6b2f3cd363ba5f2ad). Auftrag `auftrag-chatgpt-a9-wegdatei-update.md` zuerst ganz. Lesebasis: `CLAUDE.md`, Wegdatei v1 ganz, die vier Fable-Gegenlesungen mit Lesenotizen, Kettenprüfung mit Lesenotiz, FE-Rechtfertigung mit Lesenotiz, die sechs EA/EK/EP/EH/MH/FR-Lesenotizen einschließlich Neon-Nachträgen sowie MF-Bericht und Lesenotiz. Ergänzend die im Auftrag genannten Lean-Aussagen und die dort zitierte Anwendungsstelle in `SlopeRestProfiles.lean` gezielt eingesehen; keine Lean-Prüfung ausgeführt. Alte Gegenlesestände werden aus v1 übernommen, nicht neu geprüft. Keine Rechnung, neue Mathematik, Fremdmodell-Anfrage, Subagenten oder Repository-Änderung; spezielle Lieferform vor allgemeiner PR-Anweisung. Früherer Gesprächskontext sichtbar, kein zusätzlicher mathematischer Eingang.

**übernommen (Quelle)** — Rahmen: Charakteristik 2, u_Ω=7, D=Fk, ρ=dim D⁺=3, D⁺=⟨k,Tk,Nk⟩, K=supp k; dim V=17, dim V∞=8, dim R=3, K₂(x)=M(x)k. Tripel (r,t,e) zählt Λ-, reguläre Defekt- und Ausnahmegeraden, Summe zehn. Alle Ausschlüsse sind bedingt auf die jeweilige Eingangskette.

**Quellenschlüssel:** Pfade relativ zu `erkundung/char2-allgemein/claude/`, außer `lean/…` (Repo-Wurzel). Suffix `s` = `chatgpt-a9-s.md`, C:s = `pruefung-chatgpt-a9-s.md`, O:s = `pruefung-opus-gegenlesung-a9-s.md`; N = Gemini Neon (Nachträge in C). F-DQ, F-SE, F-A, F-R = `fable-gegenlesung-a9-dq.md`, `fable-gegenlesung-a9-se.md`, `fable-gegenlesung-a-familie.md`, `fable-gegenlesung-restprofile-9-11.md`; Lesenotizen `pruefung-fable-gegenlesung-a9-dq-se.md`, `pruefung-fable-gegenlesung-a-familie.md`, `pruefung-fable-gegenlesung-restprofile-9-11.md`. KPr = `chatgpt-a9-kettenpruefung.md` (R1–R3). FE-N = `pruefung-chatgpt-a9-fe-rechtfertigung.md`. „Unbekannt“ bedeutet: kein eigener Gegenlesestand in der Lesebasis dokumentiert. Lesenotizen und Modell-Gegenlesungen sind keine Statusvergabe.

## 1. Bedingte Ausschlüsse und erreichte Reduktionen

### 1.1 Λ-Satz und r=7 (unveränderte Ausschlussbilanz)

| Tripel | Tragende Kette | Gegenlesestand / Eingänge |
|---|---|---|
| (9,1,0), (8,1,1), (8,2,0) | LR10 (`lambda-rho3`): r≤7, R∩F^Λ=0 | O #810; SC/FE, DQ, FL/EI, FP (ρ-freie Teile), G §2; LR3/6 ergänzt |
| (7,1,2), (6,2,2) | SZ5–8 (`sieben-eins-zwei`): zwei E kosten ≥14; Außenkapazität ≤5 | O #817; DQ C10, Unisolvenz, Kapazitäten; SZ4/RE1 nicht nötig |
| (7,3,0) | SD1–8 (`sieben-zwei-defekte`) → SD6 → `claudecode-a9-sd6-system.md` → GS=`chatgpt-gegenlesung-a9-sd6.md` | O #820 (SD, Ergänzungen §1.1/SD4/SD8), GS laut v1; AS-Trägerschranken, LR10, DQ, FL/EI, RE1, SZ; weitere Gegenleser unbekannt |
| (7,2,1) | ZA1–10 (`zwei-defekte-eine-ausnahme`): Transfer, K₄+Blatt, Doppelpaare/kurze Relationen | O #836; Ergänzungen §1.4–1.7; SD/GS, LR10, DQ, FL/EI, RE, SZ; keine Zwischenreduktion SD6/7 nötig |

**übernommen (Quelle)** — Laut v1/O:zwei-defekte-eine-ausnahme bleiben nach r=7 zwanzig Tripel mit r≤6. Die neue DQ-Gegenlesung stärkt einen gemeinsamen Eingang; KPr prüft nicht eigens diese r=7-Ketten.

### 1.2 (6,3,1): sechs Außenformen, korrigierter Sockel (R1–R3)

**übernommen (Quelle)** — F-SE liest SE1–8 ohne Schlussfehler, bedingt auf RS/RE/ZA/DQ; SE1 vollständig. KPr hält die beiden Ausschlussketten dieser und der folgenden Sektion unter den drei Fable-Einwänden aufrecht. Neuer Sockel: SC/Blockrahmen, F′, FL/EI, DQ, LR10, ρ-freie FP-Teile, RS1–6, RE1, **SE1, ZA1 und SE2 nach Bedarf**. RS7 bezeichnet das offene Mehrdefektproblem, nicht einen Ausschlusssatz.

| Korrektur aus KPr | Verbindliche Lesart für die Ausschrift |
|---|---|
| R1 | SE9 §1.2 mit U4/G6 nur Spezialfall; tragendes System E1–E6. Der τ-Ausdruck des Liftfaktors gilt an endlichen Parametern, insbesondere Λ-Markierungen; bei P=[a_L] ist l_L(P)=0, F_{L,P}=1. Volle RE1 unverändert. Nebenbefund β=α aus SE9 §2.3 nicht in allgemeinen K₄-Ausschluss übernehmen. |
| R2 | SE5: gemeinsame β-Stelle bei allen g_H≠0; bei genau zwei nichtnulligen g_H nur deren gemeinsamer Wert (F-SE), SE6 dann nur für Relationen ohne dritte H bzw. mit gemeinsamem aktiven Wert. Keine pauschale Übertragung auf Einheitszweige. KK3/ES1/DB5/DA3 gewinnen die benötigten Werte unabhängig davon. |
| R3 | H hat keine **eigene** Markierung; H meidet K und Zweierblöcke, fremde Λ-Markierungen auf H sind zulässig. Keine zusätzliche Inzidenzannahme. F′ = [a_L] ist keine eigene Markierung von L (F-DQ §5.1: Blocktreue/Rohpfad); volle FE lokal in §1.2–1.3 nicht nötig. |

| Außenform | Ausschlusskette zusätzlich zum Sockel | Gegenlesestand laut v1 und KPr |
|---|---|---|
| K₄, isolierter Einerblock | SE9=`claudecode-a9-se9-system.md` E1–E6/R0–R3 | `chatgpt-gegenlesung-a9-se9.md`; F-SE SE1 (Wurzeltyp); KPr R1, auch Einheitsfälle; weitere Gegenleser unbekannt |
| K₂, Blätter 3+2 | TK3/4 → KR1–5 (Vollkollision); TC/TK5′/BC1 → BM1–3 → KK1–8 (beide eigenen Paare), ES1–6 (Einer-Signaturen) | O #852/#856/#861/#866/#869/#871; KPr: KK2/3 bzw. ES1 liefern γ, KR braucht keinen gemeinsamen Wert |
| K₃, Blätter 2+1+0 | wie K₂; KR für skalaren Vollkollisionsrest; KK/ES auch nichtskalares C | dieselben O, insbesondere #871 Punkt 6 |
| K₃, Blätter 1+1+1 | TK3/TK5′, TC4, BC1 → DB1–3 → DB4–6 (KK1, ES2, γ=u, Achsenwahl) | O #873; DB4 trifft alle Zentren, DB5 liefert gemeinsamen Wert; RS6-Schluss ergänzen |
| K₄−e, Blatt an A | TK4 → TC/TK5′/BC1 → BM/KK/ES | O #852/#861/#863/#866/#869/#871 |
| K₄−e, Blatt an C | TK4; TC3 → BC1/2, BC3 entbehrlich | O #852/#861/#863; kein gemeinsamer H-Wert nötig |

**übernommen (Quelle)** — Berichtszuordnung: TK=`tau-kollisionen`, KR=`k2-restmuster`, TC=`teilkollisionen`, BC=`k4e-blatt-c`, BM=`bc1-drei-formen`, KK=`kopplung-k`, ES=`einer-signaturen`, DB=`k3-drei-blaetter`; TK5′ in `chatgpt-gegenlesung-a9-tk5-strich.md`. Beibehalten: TK1/2 Grad-2-Ergänzung; KR2 mit TK5′(3), KR4 nicht pauschal bei Teilkollision; TC4 mit Lagefilter und #866-Korrektur; KK1 ergänzt RS/Λ-Unabhängigkeit bei fehlenden aktiven H, KK5 nur Richtung k_B; KK7 deckt (3,6); ES5 P_v Zweierblock, ES4/KR4-Verweis nicht separat verfolgt; DB4 Kernschranke, DB6 RS6. Keine Verwendung der nicht gegengelesenen allgemeinen Inzidenzregel aus #863. Alle sechs Formen weiterhin bedingt ausgeschlossen (v1/O #873, KPr), keine neue Gesamtprüfung.

### 1.3 Gruppe e=2, r≤5

| Tripel/Lage | Tragender DA-Schritt (`zwei-ausnahmen`) | Gegenlesestand |
|---|---|---|
| alle sechs; Schnitt Q bzw. fehlende Außenrichtung | DA1–2: gesättigte E-Räume, gemischte Projektion, Kubikfilter | O #883; Wahl ℓ ergänzt; KPr: F′ reicht für Λ∩E_i, KK3 erster Teil für H |
| (5,3,2), (4,4,2) | DA2: drei äußere Einerblöcke in K, r≤3 | O #883; ohne RS |
| (3,5,2), (2,6,2), (1,7,2), (0,8,2) | DA3–5: Doppel-E-Auswertung, Quadrik; DA4/6: zwei teilerfremde Kubiken, Bézout mit drei mehrfachen Achsenschnitten | O #883; γ₁≠γ₂ und Schnittmultiplizität präzisiert. DA3 gewinnt Werte selbst über die drei äußeren Blöcke in K; kein SE5/6. |

**übernommen (Quelle)** — SC/Blockrahmen, F′, DQ, FL/EI, ZA1, KK3 erster Teil; keine RE1/ES2/DB6 notwendig. O #883 beruht auf übergebenem Bericht, Skripte nicht neu ausgeführt. KPr R1–3 lassen Ausschlussgruppe bestehen; e=2 mit r=6,7 bereits SZ.

### 1.4 (6,4,0): nur Teiltypen ausgeschlossen

| Schritt | Befund | Quelle/Gegenlesestand |
|---|---|---|
| VN1–3 | beliebige Gerade, höchstens ein fehlender Außenblock, erweiterter Transfer, vier Typen, 1≤dim J≤2 | `sechs-vier-null`, O #876; Ergänzung Q_* zwingend |
| VN4 | Doppelpunkt liefert endliches α, 0≠K₂(α) im Spann von höchstens zwei **Spalten des erweiterten Transfers** | O #876; nur auf dieser H Fremdpfadanteile kontrolliert, kein Typausschluss |
| VN5 | doppelpunktfrei, dim J=2 entfällt (Quadrik/Unisolvenz) | O #876 |
| VN6 | doppelpunktfrei, dim J=1, p_H=6 auf allen H | `vn6`, O #879; VQ1–3 gegengelesen, kein Abschluss |

### 1.5 Gruppe e=1, r≤5: Teilfortschritte

| Kette (Bericht) | Befund / Reichweite | Gegenlesestand (Nachträge maßgeblich) |
|---|---|---|
| EA1–5 (`eine-ausnahme`) | alle sechs: Außenprojektion; EA2 Kubikfilter; EA3 dim C(D⁺)=2, alle H gleicher endlicher γ ohne RE1; EA4/5 Kurven ohne Ausschluss | N EA3 laut C:ein-e-kopplung; EA1/2/4/5 separat unbekannt |
| EK1–4 (`ein-e-kopplung`) | gruppenweite Sperre; höchstens ein Störblock; EK3 im Pilot (5,4,1) fällt auch dieser weg, aktive Λ gut; EK4 offen | N EK3a und Rangtest, auch Fernschnitt; EK1–3 im dichtesten Schritt von zwei Familien gelesen, übrige getrennte Gegenlesung unbekannt |
| EP1–5 (`endpunkte`), ED (`ep5`) | EP2 T_out invertierbar, R_Δ=R im Pilotrest; EP4 volle Außengleichung; EP5 Rangproblem; ED Teilsystem | N EP2/4 (konstanter Anteil bei Fernschnitt nicht zwingend null); EP1/ED unbekannt; EP5 offen |
| EH1–5 (`eine-h-minimal`) | Minimallage (1;0,3,2) mit gemeinsamen Blattzielen, k_X≠0 und kontrolliertem Restträger entfällt an einer H | N EH2–4 (EH3 p,q≠0, Randfälle EH4), EH1–3 Begleitchat; EH5 weitere Reichweite unbekannt |
| SR1–4 (`541-rest`), LS1–3 (`loeschsatz`) | zehn Budgetklassen; EH5 bedingt andernorts; SR4 2+1 unter Nichtentartung; LS keine zusätzliche Löschfreiheit über NZ/M(x)Z | eigene Gegenlesestände unbekannt; MH3 erweitert SR4 |
| MH1–4 (`mehrere-h`) | gemeinsame PG(2,2) für sechs Normalen (MH2); Zielteilung 2+1 in kleinster Klasse vollständig ausgeschlossen (MH3); drei Ziele siehe MF | N MH2/3 auch ohne Perfektheit; MH1/4 separat unbekannt |
| FR1–3 (`fano-reichweite`) | FR1 dim pr_X D⁺≤1; FR2 k_X≠0 an jedem äußeren Zweierblock; FR3 dualer Filter. Im Pilot b≤2, zweiter Zweierblock Rang zwei in pr D⁺; fünf Klassen b=3,4 und b=2/Grad 3+3 in (2;1,4,0) entfallen | **N FR2/3** laut C:fano-reichweite, ohne Perfektheit (fünf Fixpunkte/Projektivrahmen); FR1 separat unbekannt. Alte Gegenleselücke v1 aktualisiert. |
| MF1–4 (`mh4-fano`) | MH4 (drei Ziele) entfällt **unter Nicht-Fano-Lage aller drei Blattpunkte**; MF1 alle vier Sternpunkte dann in K, MF2 Nennerkürzung, MF3/4 zwei gemeinsame Punktrelationen | C:mh4-fano; eigene unabhängige Gegenlesung unbekannt, ausdrücklich ausstehend. Nicht-Fano-Prämisse im Auftrag ohne Herleitung; kein allgemeiner MH4-Ausschluss. |

## 2. Offen — Restliste

| Rest | Fehlende Aussage / Reichweitengrenze | Quelle |
|---|---|---|
| (6,4,0), VN6, D=∅ | VQ1/2 fixieren Markierungen, nicht Normalen. Vier A_{n_H}U_H müssen dasselbe dreidimensionale D⁺ sein, nicht nur J gemeinsam. VQ3 volle Fortsetzung mit k/Operatoren/Paarraum. 46 Beispiele nur Hinweis auf Schnitt=J bei zwei leeren H. | C/O:vn6 #879 |
| VN6 D≠∅; VN4-Doppelpunktlagen | D≠∅ nicht bearbeitet; auch mit kleiner Auswertung fehlen KK1 für vier aktive H und Kontrolle der übrigen H-Blockanteile. | O:sechs-vier-null, O:vn6 |
| (5,4,1), b=1 | (1;0,3,2): MH4 nach MF nur bedingt, Fano-Blattlage offen; (1;0,4,1) weiterhin offen. | C:mehrere-h, FR, MF |
| MH4 genauer | C:mh4-fano benennt Blatt primal-Fano außerhalb K, auf ≥2 H. MF1 liefert diese Implikation für Blätter außerhalb K; MF-Bericht lässt die Nicht-Fano-Eigenschaft allgemein offen. Ein Ausschluss auch primal-Fano in K ist dort nicht dokumentiert: Rest nicht auf außerhalb K verengen ohne weitere Quelle. MF2–4 nicht unverändert bei p×p^[2]=0. | MF §2, C:mh4-fano (abweichende Reichweitenformulierung offengelegt) |
| (5,4,1), b=2 | (2;0,5,0), (2;1,3,1), (2;1,4,0): zweiter Block Rang zwei; bei 3+2 kein zweiter Fano-Filter, in letzter Klasse 4+2 bleibt. | FR-Kopftabelle laut v1, C:fano-reichweite |
| e=1, r≤4 | (4,5,1), (3,6,1), (2,7,1), (1,8,1), (0,9,1): b=0 und nur Rang-zwei-Zweierblöcke offen; b=1 nicht allgemein ausgeschlossen, bei r≤1 Rang zwei nötig. | FR, v1 |
| e=0, r≤5 | (5,5,0), (4,6,0), (3,7,0), (2,8,0), (1,9,0), (0,10,0): allgemeiner Ersatz für E-Auswertung fehlt. | C:landkarte-r5, v1 |
| RS7, r≤3 | keine Defekt-Einheitsrelation; Konsistenz-/Trennsatz für mehrere aktive H fehlt. | O #842 |
| u_Ω≤6; reduzible Kubik | frühere Spektralbudget-Ausschrift bzw. fehlender Satz zur Kubik laut v1 offen; Gegenlesestände unbekannt. | v1 §2 |
| ρ≤2 | FP9+MR bedingt profilunabhängig (O #771/#783); eigene vollständige Wegdatei/Ausschrift fehlt. | v1 §2 |

**hergeleitet (Prosa)** — Bestandsbilanz unverändert: dreizehn von zwanzig Tripeln nach r=7 nicht vollständig ausgeschlossen (VN plus je sechs e=1 und e=0 mit r≤5). Neon und MF ändern Gegenlesestände bzw. Teilklassen, nicht die Zahl ganzer Tripel. Keine Hochrechnung auf A₉ insgesamt.

## 3. Eingangskette — schwächste Glieder zuerst

### 3.1 Noch nicht vollständig abgesicherte Quellenbrücken

| Eingang | Neuer Kenntnisstand / Quelle | Was konkret bleibt |
|---|---|---|
| Defektgleichung A_n z_L=s_L k bzw. A_n h_L=s_L K₂ | F-DQ §6 übernimmt (26); F-A Absatz F: (26) der A-Familie bedeutet dagegen span{pr_P z_ω}=X_P. | **offen:** richtige Originalfundstelle und Gegenlesung der Defektgleichung, zentral für RE/Transfer/DA. Stand unbekannt. Nicht mit A-Familien-(26) verwechseln. |
| Restprofile: Grundidentitäten (1),(3), c-Injektivität/K35, C16/(8), Θ-/Δ-Eingänge; §3 V=K′⊕Θ(J³), V=C+b₀K′ | F-R Tabelle und B/C/F: nicht erneut geprüft bzw. nur übernommen; (8) mit x∈K₂(E). | **offen:** genaue Herkunft/Abgleich, insbesondere Paarfehler e₁,e₂∈K′, q=0-Quelle, (4)-Restkern und Fable-Angabe in §2.2. Keine automatische Lean-Deckung der gesamten Prosa. |
| Anschluss SC/FE und P11 an Prosarahmen | FE-N und Lean-Fund §3.3; F-R E: alte Kürzel nicht definiert. | **offen:** genauer Abgleich von Moves/Scaled/FiberProp, a,b,z, guter Richtung und den vollständigen Fehlerfreiheitsfolgen; nur Aussagen/Fundstellen gelesen, kein Kernel-Lauf. |
| FL/EI, FK, G §2 | `fable-a9-einheitlicher-hebel.md` → `chatgpt-gegenlesung-fable-a9-hebel.md`; LR liest G §2 erneut; O #771/#810 übernimmt Eingänge. | Gesamter vorgelagerter FE-Gebrauch nicht von KPr erfasst; DET Basisannahme; Fano-Ausnahme der alten (1,3)-Schranke. |
| AS-Trägerschranken, EA1/2, EP1/ED, EH5, SR/LS, MH1, FR1, MF1–4 | AS in O #820 übernommen; separate Gegenlesestände unbekannt (MF ausdrücklich ausstehend); Neon nur nach §1.5. | lokale Eingangskontrolle/Restbearbeitung; MF-Nicht-Fano-Prämisse nicht hergeleitet. |

### 3.2 Fable-Gegenlesungen: hergeleitete, aber bedingte Zwischenstufen

| Baustein / Quelle | Tragender Eingang und dokumentierte Reichweite |
|---|---|
| T8 und U=0, `../chatgpt-restprofile-9-11.md` §2.2/§3 (15) | F-R A/B: T8 nicht wörtlich dort, folgt aus ℓ₀=0 und |Y|=34=2 dim K′; β-Injektivität erst mit Zählung und U=0. U=0 aus (1),(3), q=0, L₀=0; q-Quelle nachtragen. F-R nachgerechnet, Grundidentitäten übernommen. |
| Reine Diagonalrelation und H-Basis, Restprofile §2.1/2.2 | F-R: diagonal und unabhängige Koeffizienten hergeleitet/nachgerechnet, nicht bloß Eingang; Fehlerfreiheit, Θ-Injektivität, s=0, C16/(8), Δ-Dimension, c-Injektivität und dim S=17. Determinantenschluss (11) laut Notiz früher gelesen, hier nicht wiederholt. | 
| Profil A₉, |Ω|=10, dim S=17 | F-R: Werte innerhalb A₉ nachgerechnet; Eindeutigkeit m=9 über P11; ohne P11 blieb (3,1,0,0,0,4,1). FE-N ordnet dessen Wegfall dem Lean-Satz d=0⇒s=0 zu (§3.3). Fables Nebenrechnung ersetzt Fehlerfreiheit nur mit ergänzten Eingängen innerhalb A-Familie, nicht P11 im Profilfilter. |
| Ω-Rohform, T,N, Blockrahmen, (23), `../chatgpt-a-familie-9-11.md` §§2–3 | F-A B/C/E: (10)/(11) auf Fehlerfreiheit, Diagonalrelation und T8/U=0 gestützt; V=ker tr (A₉ dim 17), direkte Blockzerlegung und Begleiteigenbasis hergeleitet relativ zu T8/U=0/C=K′⊕F^Ω. Präzisierung a-Invarianz; F-A-Nebenrechnung nicht als eigenständig abgesicherter Eingang ausgeben. |
| Kubische Unisolvenz, A-Familie §2.3 | F-A D: Θ-Bijektivität → Θ-Matrix diag(λ)·M·C → kubische Monome in n (Char. 2) → λ≠0, det M≠0. Erweiterungsfest, nicht automatisch unter Spezialisierung. Kein neuer externer Lagezwang; abhängig von Profil, T8, Diagonalrelation, Θ. Nicht mehr bloß unbelegter Eingang. |
| DQ=`../chatgpt-a9-uomega7-defektgerade.md` §§1–6 | F-DQ: kein Rechen-/Schlussfehler, §4 Fallzahlen nachgerechnet; C5 direkt für A₉ (9−1=8), C8 Quelleneingang, C10 Frobeniusform, F′ statt FE in §5.1, Char.-2-Stellen ergänzen. (23),(26), Rohform, Blockrahmen, Unisolvenz nicht aus DQ selbst hergeleitet. Frühere O/Claude-Code-Teilgegenlesung #544 bleibt ergänzend (C14-Korrektur). Scherungshebel §6 offen. |
| SE1–8 (`sechs-drei-eins`) | F-SE: ZA1, sechs Graphen, K₄-Wurzeltyp, SE2/3, SE7/8 bedingt; RE1/2, RS5/6, DQ C18, ZA2 extern. SE5/6 Reichweite und eigene H-Markierung gemäß KPr R1–3. Ergänzungen d_H≤5, höchstens zwei Spalten/Punkt, Fernschnitt, leerer Fall; K₂(β) rein, nicht notwendig Richtung ν_L. |

### 3.3 Lean-Hauptbaum: dokumentierte Aussagen, nicht neuer Kernel-Nachweis

**übernommen (Quelle)** — FE-N (Lesestand a1839d6) ergänzt den ursprünglichen FE-Bericht, der an der P11-Quellenbrücke abbrach. Am aktuellen Commit wurden die folgenden Deklarationen gezielt abgeglichen:

| Datei unter `lean/YangBounds/` | Aussage / Reichweite |
|---|---|
| `K327Defs.lean` Z. 55, 80–83 | `Scaled`: α_t(e₀₀)=1; `FiberProp`: gleiche a-Punkte ⇒ gleiche α oder beide Rang 1. FE-N identifiziert damit FE₁ (Ω/Y getrennt) und FE₂ (normierte α auf Ω-Fasern gleich). |
| `R328Frame.lean` Z. 216–219 | `frame_b0` (L-10): über unendlichem Körper bei α_t≠0 Algorithmus gleicher Länge mit Scaled, SN2, FiberProp und B0Sep. FE-N: m=7-Spezialfall `K327Frame.lean` G-28. |
| `SlopeFrame.lean` Z. 142–143 | `exists_moving_frame` (S-05): aus Scaled alg ein bewegtes M gleicher Länge, Scaled M ∧ Moves alg M. |
| `SlopeFiberK52.lean` Z. 66–68 | `moving_fiberProp`: aus Scaled alg, FiberProp alg, Scaled M, Moves alg M folgt FiberProp M. |
| `SlopeHasse.lean` Z. 488–489 | `zero_d_s_eq_zero`: Moves, Scaled, FiberProp, d M=0 ⇒ s M=0. **Genau diese P11-Folge** deckt den Profilfilter. Nicht ohne weiteren Abgleich sämtliche in der Prosa unter P11 zusammengefassten Fehler-/Budgetfolgen als identische Lean-Aussage ausgeben. |
| `SlopeRestProfiles.lean` Z. 483–489 | `exclude_short_scaled_seventeen`: dokumentierte Anwendung der drei vorigen Sätze, dort für m≥17; keine A₉-Endaussage. |

**hergeleitet (Prosa)** — Zusammenstellung nach FE-N: Die geometrische FE-Annahme ist im bewegten Rahmen herstellbar; der frühere offene FE/P11-Einwand gegen den s-Filter ist durch die genannten Lean-Aussagen adressiert. Das zusätzliche Profil (3,1,0,0,0,4,1) entfällt laut FE-N über d=0⇒s=0, bedingt auf den Abgleich der Profile. Die Prosa-Rechtfertigung `fe-rechtfertigung` §1 trennt Körpererweiterung von Scherung und benutzt generische Umparametrisierung z↦z+w, nicht Erhaltung jedes spezialisierten Profils. **Offen:** Anschluss der konkreten Prosadaten, übrige P11-Folgen, Status/Kernel-Lauf nach Abschnitt 5 (nicht festgestellt). Kein Lean-Nachweis für A₉ insgesamt behauptet.

### 3.4 Nachgelagerte, bereits gegengelesene Knoten (aus v1)

| Eingang | Lesestand / Einschränkung |
|---|---|
| FP1–18, MR1–7 | O #771/#783, FP6/9/18-Korrekturen; MR §3 deckt r=7, Lesarten a,b nachgelesen; gemeinsame Defektwurzel nur ρ≤2. |
| RE1–9, LR1–10, RS1–6 | O #801/#810/#842; RE11 keine Reduktion; volle RE1 nicht durch RE5 ersetzen; LR10 für alle r; RS7 offen. |
| SZ/SD/ZA, GS, SE9 | O #817/#820/#836, GS/SE9 ChatGPT gegen Claude Code laut v1; R1–3 in §1.2; keine automatische Übertragung der r=7-Einheitsrelation. |
| TK/KR/TC/BC/BM/KK/ES/DB; DA; VN/VQ | O #852–873, #883, #876/#879; Einzelfundstellen und Korrekturen §1.2–1.4. VQ2 nur gemeinsame Kerngerade, nicht Gleichheit der Räume. |
| EA/EK/EP/EH/MH/FR | Neon-Stände in §1.5, FR2/3 nun gegengelesen; offene Zwischenlemmata siehe §3.1. |

**offen** — A₉ insgesamt. Für eine Ausschrift zuerst Defektgleichungsquelle, vorgelagerte Grundidentitäten und Lean–Prosa-Abgleich sichern; anschließend die bedingten Fable-/Opus-/Neon-Knoten mit ihren Ergänzungen zusammenführen. Keine weiteren Ausschlüsse oder neuen Aufträge. Ende gemäß Abbruchregel.
