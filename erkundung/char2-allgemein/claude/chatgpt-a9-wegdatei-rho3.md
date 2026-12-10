Außerhalb der Stufen, ungeprüft, kein Status.

# A₉ — Wegdatei für ρ = 3

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, Lesestand [e7ca62f55f62cb2228291ef89afc36b23c18505f](https://github.com/Justus42/matmul-rank-n2m/commit/e7ca62f55f62cb2228291ef89afc36b23c18505f). Auftrag `erkundung/char2-allgemein/claude/auftrag-chatgpt-a9-wegdatei-rho3.md`. Gelesen: Auftrag und `CLAUDE.md` ganz, A₉-Abschnitt der Übergabe `erkundung/begleitchat-uebergabe.md`, sämtliche zum Lesestand vorhandenen Markdown-Lesenotizen mit den Präfixen `pruefung-chatgpt-a9-` und `pruefung-opus-gegenlesung-a9-` (Ergebnis/Einordnung einschließlich einschlägiger Nachträge); ergänzend Kopftabellen der Berichte. Keine neue Mathematik, Rechnung, Gegenlesung der Originalherleitungen oder Repo-Änderung. Die spezielle Lieferform geht der allgemeinen PR-Anweisung vor. Die Übergabe vom 09.12. ist teilweise durch jüngere Lesenotizen überholt.

**übernommen (Quelle)** — Notation: Charakteristik 2, u_Ω=7, dim D=1, ρ=3; (r,t,e) zählt Λ-, reguläre Defekt- und Ausnahmegeraden, Summe zehn. V hat Dimension 17, V∞ Dimension acht, D=Fk, D⁺=⟨k,Tk,Nk⟩ Dimension drei, K=supp k, K₂(x)=M(x)k. R ist der Paarrelationsraum, dim R=3. W=span(w_L:L∈Λ). Alle Ausschlüsse unten sind konditional, keine Statusvergabe.

**Quellenschlüssel:** Pfade ohne Verzeichnis liegen unter `erkundung/char2-allgemein/claude/`. In den Tabellen bezeichnet ein Suffix `s` den Bericht `chatgpt-a9-s.md`; `C:s` bezeichnet `pruefung-chatgpt-a9-s.md`, `O:s` bezeichnet `pruefung-opus-gegenlesung-a9-s.md`. C ist die Lesenotiz des Begleitchats, nicht automatisch eine unabhängige Gegenlesung. O nennt Opus in Claude Code; N bezeichnet Gemini Neon, soweit ausdrücklich in C nachgetragen. PR-Nummern beziehen sich auf dieses Repo. Unbekannt bedeutet: kein eigener Gegenlesestand aus der zugelassenen Lesebasis feststellbar, nicht: sicher ungelesen.

## 1. Bedingte Ausschlüsse und erreichte Reduktionen

### 1.1 Λ-Satz und r=7

**übernommen (Quelle)** — Gemeinsamer Sockel siehe §3; besonders SC/FE, DQ, FL/EI, FP und RE. LR10 liefert r≤7 und R∩F^Λ=0; damit entfallen (9,1,0), (8,1,1), (8,2,0). Bei r=7 sind die äußeren Einheitsrelationen verfügbar. Quellen C/O:lambda-rho3 (PR #810).

| Tripel | Tragende Schritte und Datei | Übernommene Eingänge | Gegenlesestand laut Quellen |
|---|---|---|---|
| (7,1,2), auch (6,2,2) | SZ5–SZ8 (`sieben-eins-zwei`): zwei E kosten ≥14, Außenkapazität ≤5; e=2 ⇒ r≤5 | DQ C10, Blockkapazität, Unisolvenz; kein RE1/SZ4 nötig | O:sieben-eins-zwei #817; Ergänzung Einer-/Zweierkapazität; SZ4 nicht benötigt, nur konditional gelesen |
| (7,3,0) | SD1–SD8 (`sieben-zwei-defekte`): Reduktion auf SD6; anschließend `claudecode-a9-sd6-system.md` und GS=`chatgpt-gegenlesung-a9-sd6.md`: Ausschluss des Resttyps | LR10, DQ, FL/EI, FE, RE1, SZ, AS (`../openrouter/astra-a9-rho3.md`, Trägerschranken, soweit benutzt) | SD: O:sieben-zwei-defekte #820, Ergänzungen zu §1.1/SD4/SD8. SD6-System: Claude Code, ChatGPT-Gegenlesung GS laut Übergabe und O:zwei-defekte-eine-ausnahme; weitere Gegenleser unbekannt |
| (7,2,1) | ZA1–ZA10 (`zwei-defekte-eine-ausnahme`): Transfer, K₄+Blattkante, Doppelpaare und kurze Relationen bzw. Gleichheit der H | LR10, DQ, RE, FL/EI, SD/GS (Transfer), SZ; nicht SD6/SD7 als Zwischenreduktion | O:zwei-defekte-eine-ausnahme #836; Ergänzungen §1.4–1.7 übernehmen. Paarzeilenform nur übernommen; Unabhängigkeit für kleineres r danach RS |

**hergeleitet (Prosa)** — Nur Zusammenstellung: nach SZ und den beiden übrigen r=7-Ausschlüssen bleiben laut O:zwei-defekte-eine-ausnahme zwanzig Tripel mit r≤6. Die alten offenen Vermerke zu SD6 und (7,2,1) sind durch die genannten Folgearbeiten überholt.

### 1.2 (6,3,1): sämtliche sechs Außenformen

**übernommen (Quelle)** — Gemeinsame Eingänge: SC/FE, FL/EI, DQ, FP9 (bzw. dessen ρ-freie Teile), LR10, RS1–RS7 (RS7 als offene Mehrdefekt-Aufgabe, nicht als verfügbarer Ausschlusssatz), RE1, ZA1, SE. SE1 zählt die sechs Formen auf; SE2–SE5 geben Restkoordinate und gemeinsame E-Auswertung in den Nichteinheitslagen, SE6–SE8 den Transfer. Quelle C:sechs-drei-eins; eigener vollständiger Gegenlesestand SE1–SE8 **unbekannt**. Der Begleitchat hat SE1/SE3 nachvollzogen; das ist keine unabhängige Gegenlesung.

| Außenform (SE1) | Ausschlusskette (zusätzlich zum Sockel) | Gegenleser / Quelle |
|---|---|---|
| K₄, isolierter Einerblock | SE9: `claudecode-a9-se9-system.md` → `chatgpt-gegenlesung-a9-se9.md` | Claude Code → ChatGPT laut Übergabe; O:k3-drei-blaetter #873 bilanziert alle Formen. Weitere Gegenleser unbekannt |
| K₂, Blätter 3+2 | TK3/4 → KR1–5 (Vollkollision); TC/TK5′/BC1 → BM1–3 (D₈), KK1–8 (beide eigenen Paare), ES1–6 (Einer-Signaturen) | O:tau-kollisionen #852, O:k2-restmuster #856, O:teilkollisionen #861, O:bc1-drei-formen #866, O:kopplung-k #869, O:einer-signaturen #871 |
| K₃, Blätter 2+1+0 | wie K₂; KR für skalaren Vollkollisionsrest; KK/ES auch bei nichtskalarem C | dieselben O-Notizen; Reichweite nichtskalares C ausdrücklich #871 Punkt 6 |
| K₃, Blätter 1+1+1 | TK3/TK5′, TC4, BC1 → DB1–3 (Dreieck/Stern, zuletzt (5)); DB4–6 (KK1, ES2, gemeinsamer γ=u, Achsenwahl, RS6) | O:k3-drei-blaetter #873; alle DB-Schritte, mit Ergänzung Schluss DB6 und Kernschranke DB4 |
| K₄−e, Blatt an A | TK4 (Vollkollision) → TC/TK5′/BC1, BM, KK, ES (wie oben) | #852, #861, #863, #866, #869, #871 |
| K₄−e, Blatt an C | TK4; TC3 (vier Zweier-Signaturen), TK5′/TK1 → BC1/BC2 (Markierungshindernis); BC3 entbehrlich | O:tau-kollisionen #852, O:teilkollisionen #861, O:k4e-blatt-c #863 |

| Gemeinsames Werkzeug | Bericht (Suffix) | Lesestand / bei Übernahme zu beachten |
|---|---|---|
| TK1–5: Häufigkeit, E-Korang | `tau-kollisionen` | O #852; TK1/2 Grad-2-Ergänzung; TK5′ neu von Opus, ChatGPT in `chatgpt-gegenlesung-a9-tk5-strich.md` laut Übergabe |
| KR1–5: Kontraktion, Rückhebung | `k2-restmuster` | O #856; TK5′(3) statt SE1; KR4 nicht pauschal für Teilkollisionen verwendbar |
| TC1–4: Signaturen, Lage | `teilkollisionen` | O #861; Lagefilter ergänzt, fehlender Fall in Lagefilter ohne Ergebnisänderung laut #866 |
| BC1/2, BM1–3 | `k4e-blatt-c`, `bc1-drei-formen` | O #863/#866; BM benötigt TK5′(2), TC samt Lagefilter; D₈ je Form; Formkorrekturen #866 |
| KK1–8 | `kopplung-k` | O #869; KK1-Ergänzung: RS/Λ-Unabhängigkeit, wenn kein H aktiv bleibt; KK5 nur Richtung k_B; KK7 deckt (3,6) ab |
| ES1–6, DB1–6 | `einer-signaturen`, `k3-drei-blaetter` | O #871/#873; P_v Zweierblock (ES5); ES4-Verweis auf KR4 nicht separat verfolgt; DB6 Schluss via RS6 |

**hergeleitet (Prosa)** — Zusammenstellung gemäß O:k3-drei-blaetter: alle sechs Außenformen bedingt ausgeschlossen und jeweils von zwei Familien gelesen. Das ist keine neue Prüfung von SE oder seinen Eingängen. Die allgemeine Inzidenzregel aus O:k4e-blatt-c bleibt ein nicht gegengelesener Nebenbefund und wird nicht gebraucht.

### 1.3 Gruppe e=2, r≤5

**übernommen (Quelle)** — DA=`zwei-ausnahmen`, C/O:zwei-ausnahmen (#883); gemeinsame Eingänge SC/FE, DQ, FL/EI, ZA1 und KK3 (erster Teil). RS/RE1, ES2 und DB6 sind für den eigentlichen Ausschluss nicht nötig.

| Tripel / Außenlage | Tragender DA-Schritt | Gegenlesestand |
|---|---|---|
| alle sechs: kein tatsächlicher Zweierblock Q=E₁∩E₂, oder Außenblock zweidimensional / k_P=0 | DA1–2: Schnitt der gesättigten E-Räume, gemischte Projektion, Kubikfilter | Opus #883; Wahl ℓ in DA2 ergänzt |
| (5,3,2), (4,4,2) | DA2: drei äußere Einerblöcke in K, r≤3 | Opus #883; ohne RS |
| (3,5,2), (2,6,2), (1,7,2), (0,8,2) | DA3–5 bei kollinearen Außenpunkten: gemeinsame Auswertung, Quadrik; DA4/6 sonst: zwei Kubiken, Bézout mit drei mehrfachen Achsenschnitten | Opus #883; γ₁≠γ₂ und Schnittmultiplizität präzisiert |

O:zwei-ausnahmen beruht auf dem von Justus übergebenen Bericht; die Skripte wurden dort nicht neu ausgeführt. DA1–6 sind laut Notiz von zwei Familien gelesen. Die gesamte Gruppe e=2 fällt damit bedingt weg (r=6,7 bereits SZ).

### 1.4 (6,4,0): nur Teiltypen ausgeschlossen

**übernommen (Quelle)** — VN=`sechs-vier-null`, C/O:sechs-vier-null #876. Eingänge: SC/FE, DQ, FL/EI, LR10, RS1–6, SD/GS (Transfer), kein E und keine Defekt-Einheitsrelation. KK1/ES2/DB6 sind als spätere Werkzeuge vorgesehen, nicht als bereits erfolgter Abschluss.

| Schritt / Typ | Ergebnis | Gegenlesestand |
|---|---|---|
| VN1–3 | Projektion auf beliebige Gerade surjektiv; höchstens ein fehlender Außenblock; erweiterter Transfer, vier Typen, 1≤dim J≤2 | Opus #876, einschließlich Fernschnitt; Ergänzung um Q_* erforderlich |
| VN4: Doppelpunkt | endliches α, 0≠K₂(α) im Spann von höchstens zwei **Spalten des erweiterten Transfers** | Opus #876; H-Blockanteile nur auf dieser H kontrolliert. **Kein Ausschluss des Typs** |
| VN5: doppelpunktfrei, dim J=2 | entfällt durch Quadrik/Unisolvenz | Opus #876 |
| VN6: doppelpunktfrei, dim J=1 | offen, p_H=6 auf allen H; siehe §2 | VQ1–3 gegengelesen, kein Abschluss |

### 1.5 Gruppe e=1, r≤5: Teilfortschritte

**übernommen (Quelle)** — Sechs Tripel (5,4,1) bis (0,9,1); SC/FE, DQ, FL/EI, ZA1, RS, KK3 als Rahmen, später volle RE1 und ES2/KK1/DB6. Kein ganzes dieser Tripel ausgeschlossen.

| Kette / Bericht | Reichweite und bedingter Befund | Gegenlesestand |
|---|---|---|
| EA1–5 `eine-ausnahme` | alle sechs: Außenprojektion; EA2 Kubikfilter; EA3 dim C(D⁺)=2, alle H gleicher endlicher γ (ohne RE1); EA4/5 Kurven, kein Ausschluss des Piloten | N für EA3 laut C:ein-e-kopplung; EA1/2, EA4/5 eigener Gegenlesestand unbekannt |
| EK1–4 `ein-e-kopplung` (EA, ES, RS, KK, DB) | EK1/2 gruppenweit Sperre für R, höchstens ein Störblock; EK3 in (5,4,1) Störblock fällt weg, aktive Λ gut; EK4 Rest offen | N für EK3 laut Nachtrag C:ein-e-kopplung; EK1/2 in dichtestem Schritt mitgelesen, separate vollständige Gegenlesung unbekannt |
| EP1–5 `endpunkte` (EK/EA) | EP2: T_out invertierbar, R_Δ=R im Pilotrest; EP4 volle Außengleichung; EP5 Rangproblem | N EP2/4 laut C:endpunkte; EP1 unbekannt, EP5 offen. ED1/2/4 (`ep5`) nur Teilsystem; Gegenlesestand unbekannt |
| EH1–5 `eine-h-minimal` (EP/ED) | Minimallage (1;0,3,2) mit gemeinsamen Blattzielen, k_X≠0 und kontrolliertem Restträger entfällt schon an einer H | N EH2–4 laut C:eine-h-minimal (EH3 p,q≠0, Randfälle EH4); EH1–3 im Begleitchat nachvollzogen; volle Reichweite EH5 nicht separat gegengelesen |
| SR1–4 `541-rest`; LS1–3 `loeschsatz` | SR: zehn Budgetklassen, EH5 bedingt auch anderswo; SR4 2+1 nur unter Nichtentartung. LS: höheres Löschen über NZ/M(x)Z bringt keinen weiteren Freiheitsgrad | SR4 Gegenlesestand unbekannt; LS eigener Gegenlesestand unbekannt. Keine weitere Löschung behaupten |
| MH1–4 `mehrere-h` (LS, SR, EH) | MH2 gemeinsame PG(2,2) für sechs Normalen; MH3 Zielteilung 2+1 in der kleinsten Klasse entfällt auch entartet; MH4 drei Ziele offen | N MH2/3 laut C:mehrere-h; MH1/4 eigener Gegenlesestand unbekannt |
| FR1–3 `fano-reichweite` (MH, SR1/2, EA) | FR2 k_X≠0 an jedem äußeren Zweierblock (r≤5); FR3 dualer Filter, im Pilot b≤2, zweiter Zweierblock Rang zwei in pr D⁺. Fünf Klassen b=3,4 und b=2/Grad 3+3 in (2;1,4,0) entfallen | C:fano-reichweite: FR2/3 noch nicht gegengelesen; FR1 eigener Gegenlesestand unbekannt. Daher schwächster neuer Ausschlusszweig |

## 2. Offen

| Rest | Genau fehlendes / verbleibende Lage | Quelle |
|---|---|---|
| (6,4,0), VN6, D=∅ | VQ1/2 legen Markierungen fest, nicht die Normalen; vier Räume A_{n_H}U_H müssen dasselbe dreidimensionale D⁺ sein, nicht nur J gemeinsam haben. VQ3 volle Fortsetzung mit k, Operatoren, Paarraum/RE1. Kein Ausschluss durch 46 Beispiele | C/O:vn6 #879; Kandidat Schnitt=J schon für zwei leere H nur Hinweis; `auftrag-claudecode-a9-vq-zwei-defekte.md` laut Notiz |
| VN6, D≠∅; VN4-Doppelpunktlagen | D≠∅ nicht bearbeitet; auch nach kleiner Auswertung fehlt Kopplung mit KK1 für vier aktive H und Kontrolle der H-Blockanteile auf den anderen H | C:vn6, O:sechs-vier-null, O:vn6 |
| (5,4,1), b=1 | (1;0,3,2): insbesondere drei verschiedene Ziele; (1;0,4,1): Rest trotz k_X≠0. EH/MH nur unter ihren Hypothesen | C:mehrere-h; FR-Kopftabelle |
| (5,4,1), b=2 | (2;0,5,0), (2;1,3,1), (2;1,4,0): zweiter Block Rang zwei; bei 3+2 kein zweiter Fano-Filter, bei letzter Klasse 4+2 bleibt | C:fano-reichweite, FR-Kopftabelle |
| e=1, r≤4 | (4,5,1), (3,6,1), (2,7,1), (1,8,1), (0,9,1): b=0 und Lagen mit lauter Rang-zwei-Zweierblöcken offen; b=1 nicht allgemein ausgeschlossen (bei r≤1 Rang zwei nötig) | FR-Kopftabelle; C:fano-reichweite |
| e=0, r≤5 | (5,5,0), (4,6,0), (3,7,0), (2,8,0), (1,9,0), (0,10,0); E-Auswertung entfällt. Kein allgemeiner Ersatz | C:landkarte-r5, C:fano-reichweite |
| RS7, r≤3 | keine Defekt-Einheitsrelation; Konsistenz-/Trennsatz für mehrere aktive H fehlt. RS4/6 und RE8-Ersatz allein nicht hinreichend | C/O:r-hoechstens-sechs #842 |
| Frühere Ausschrift u_Ω≤6 | Ausschluss über Spektralbudget laut Übergabe, `notiz-a9-uomega-kleiner-sieben.md`; Ausschrift fehlt, eigener Gegenlesestand unbekannt | Übergabe A₉ |
| Reduzible Kubik | frühere Reduktion/fehlender Satz noch auszuschreiben bzw. zu klären; kein Ausschluss hier beansprucht, Gegenlesestand unbekannt | Auftrag Punkt 2; keine weitergehende Aussage aus zugelassener A₉-Lesebasis |
| Wegdatei ρ≤2 | FP9 + MR konditional profilunabhängig, Opus #771/#783; vollständige Eingangskette und Ausschrift fehlen | Übergabe; C/O:f12-pol, C/O:mischrelation |

**hergeleitet (Prosa)** — Reine Bestandsbilanz der vorstehenden Quelllisten: von den zwanzig Tripeln nach r=7 bleiben dreizehn nicht vollständig ausgeschlossene Tripel: ein VN-Tripel und je sechs mit e=1 bzw. e=0 und r≤5. FR streicht Teilklassen, nicht weitere ganze Tripel. Keine Hochrechnung auf einen Anteil am Gesamtproblem A₉.

## 3. Eingangskette — schwächste Glieder zuerst

**übernommen (Quelle)** — Die Gegenlesung einer Folgerung ersetzt nicht die Gegenlesung ihrer Eingänge. Alle unten genannten Befunde bleiben außerhalb der Stufen.

| Eingang / Datei | Eigenständiger Lesestand laut Notizen | Abhängigkeit / offene Prüfstelle |
|---|---|---|
| SC/FE: innerer Blockrahmen, Rohpfade, zehn kubisch unisolvente Normalen; besonders [a_L] kein Y-Punkt (DQ §5.1) | als Rahmen übernommen; vollständige Herleitung/Gegenlesung aus Brent unbekannt; O:lambda-rho3 nennt FE ausdrücklich nicht nachgeprüft | höchste Priorität vor einer Ausschrift; FE trägt FL; SC innere Summe trägt MR/RE und die ganze Blockrechnung |
| DQ=`../chatgpt-a9-uomega7-defektgerade.md` §§1–6 | Claude Code PR #544 `../pruefung-gegenlesung-b10-a9.md`, laut O:f12-pol: §3-Tabelle, C13, C16–19, Kapazität tragen, C14 mit Korrektur. §§1,6 nicht gegengelesen; §4–6 nur teilweise. MR-Opus ließ §4.1/4.2/5.2 unkontrolliert | C10 Quartik/Kapazität, §3.1 Defektquadrik, Markierungen §2, §5.1 FE. DQ §1/2 Lesarten a,b nach MR durch Begleitchat nachgelesen, keine neue Gegenlesung |
| FL/EI, FK, G §2 | `fable-a9-einheitlicher-hebel.md` → `chatgpt-gegenlesung-fable-a9-hebel.md`; ChatGPT-Gegenlesung laut Übergabe/O:mischrelation. O:f12-pol übernahm FL/EI/G §2. LR Teilfrage 1 liest G §2 erneut; O:lambda-rho3 trägt im Rahmen | FE vorausgesetzt; DET nur mit Basisannahme. Fano-Ausnahme der alten (1,3)-Schranke beachten |
| SE1–8 `sechs-drei-eins`; FR1–3 `fano-reichweite` | SE1/3 Begleitchat-Nachlesen, vollständiger eigener Gegenlesestand unbekannt; FR2/3 explizit noch nicht gegengelesen | SE für alle sechs Formen; FR für e=1-Teilklassen. Nicht aus nachgelagerten positiven Notizen einen vollständigen Eingangscheck ableiten |
| EA1/2 und weitere e=1-Zwischenlemmata | EA3, EK3, EP2/4, EH2–4, MH2/3 Neon laut Nachträgen; übrige Schritte nur wie §1.5 belegt, insbesondere SR4 und LS unbekannt | die Neon-Befunde sind lokal; FR übernimmt MH/SR/EA. Keine komplette Gegenlesung der gesamten e=1-Kette dokumentiert |
| AS=`../openrouter/astra-a9-rho3.md` | Trägerschranke in O:sieben-zwei-defekte übernommen, AS nicht gelesen; eigener Gegenlesestand unbekannt | nur soweit tatsächlich gebraucht, nicht pauschal für SE/DA/FR |
| FP1–18 `f12-pol` | Opus #771, mit Korrekturen FP6, FP9, FP18; FL/EI, G, DQ, FE nur übernommen | FP9 für ρ≤2; nur ρ-freie Graph-/Trägerteile in LR, nicht den ρ≤2-Schluss auf ρ=3 übertragen |
| RE1–9 `rho3-ersatz` | Opus #801: RE §§1–4, Indexunabhängigkeit, RE9; RE11 keine echte Reduktion | FP/DQ/AS/FA übernommen; volle RE1 nicht durch Quotient RE5 ersetzen |
| LR1–10 `lambda-rho3` | Opus #810: sechs Punkte, Ergänzungen LR3/6; Eingänge nicht erneut geprüft | FP, G §2, DQ, FE, FL/EI; Basis bei r=7, für alle r Unabhängigkeit |
| SZ/SD/ZA, GS, SE9 | Opus #817/#820/#836; GS und SE9 ChatGPT gegen Claude Code laut Übergabe; Korrekturen §1.1/1.2 | ZA1 als zentraler geometrischer Eingang für SE, DA, EA; kein automatischer Transfer der r=7-Einheitsrelation |
| RS1–RS6 `r-hoechstens-sechs` | Opus #842: fünf Punkte, RS2/3 übernehmen LR10; RS6 bis vier auch bei Fernpunkt | RS7 ist fehlende Trennung, keine bereits verfügbare Aussage |
| TK/KR/TC/BC/BM/KK/ES/DB | Opus #852–873 (Einzelzuordnung §1.2); TK5′ ChatGPT-Gegenlesung laut Übergabe | lokale Gegenlesungen mit übernommenem SE/RS/LR und Grundrahmen; insbesondere KK1-Ergänzung und ES4-Verweis beachten |
| DA1–6, VN1–5, VQ1–3 | Opus #883/#876/#879, jeweilige Einschränkungen §1 und §2 | DA endet konditional; VN4 ist Reduktion, VQ2 nur gemeinsame Kerngerade. Gleichheit der Räume bleibt offen |
| MR1–7 (früherer Zweig) | Opus #783, §3 deckt r=7; Lesarten a,b nachgelesen | SC/FE, FL/EI, DQ, FP9/13–18 übernommen; gemeinsame Nullstelle K₂(α)=0 fehlt bei ρ=3 |

**hergeleitet (Prosa)** — Wegreihenfolge als Quellenindex, nicht als neue Herleitung: SC/FE + DQ + FL/EI → FP/RE → LR10 → SZ/SD/ZA bzw. RS → SE und TK/KR/TC/BC/BM/KK/ES/DB; parallel ZA1 → DA; RS/SD → VN/VQ; ZA1/RS/KK → EA/EK → EP/ED/EH → SR/LS/MH → FR. Für die spätere Ausschrift zuerst die übernommenen Rahmen-/DQ-/FE-Eingänge, dann die selbst nicht vollständig gegengelesenen Knoten sichern. FR bleibt ein neuer, besonders prüfbedürftiger Endzweig. Kein neuer Auftrag und keine eigene Statusentscheidung.

**offen** — A₉ insgesamt; insbesondere die Restliste §2 und die schwachen Eingangsglieder §3. Hier endet die Zusammenstellung gemäß Abbruchregel.
