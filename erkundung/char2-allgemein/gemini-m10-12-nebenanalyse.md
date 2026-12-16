Außerhalb der Stufen, ungeprüft, kein Status.

# Gemini (App), Nebenanalysen zu ⟨3,2,m⟩, m = 10, 11, 12 (16.12.2026)

Von Justus in den Begleitchat hochgeladen, unverändert abgelegt. Teil 1 und Teil 2 sind zwei getrennte Antworten. Formeln stehen im Rohformat der App.

## Teil 1: Bündelung und Diagnoseschritt

Einen bekannten fertigen Beweisansatz, der m = 10, 11, 12 in einem Rutsch erledigt, gibt es derzeit nicht – und deine eigenen Pappus-Resultate zeigen sehr präzise, warum fast alle klassischen Bündelungswerkzeuge hier prinzipiell ausfallen. Es lässt sich aber exakt benennen, welche mathematische Form ein gebündelter Beweis überhaupt haben müsste – und über welchen überraschend günstigen Diagnoseschritt man herausfinden kann, ob es ihn gibt.
Warum drei naheliegende Bündelungs-Wege prinzipiell scheitern
 * Reine Steigungsschranken (R \ge \alpha m) sind für m = 11, 12 beweisbar unmöglich: Über Körpern mit \vert{}K\vert{} \ge 3 gilt nach B-043 bereits \lim_{m \to \infty} R(m)/m \le 54/11 \approx 4{,}9091. Jede homogene Steigungsschranke ist daher auf \alpha \le 54/11 gedeckelt. Für m = 11 liefert das höchstens 54, für m = 12 höchstens 58{,}91 \to 59 – ein reines Steigungsargument kann R(11) = 55 und R(12) = 60 also grundsätzlich niemals beweisen. (Nur m = 10 wäre theoretisch ab \alpha > 49/10 = 4{,}90 überhaupt erreichbar, liegt aber weit jenseits der aktuellen LP-Grenze um 4{,}855.)
 * Klassische Spalten-Induktion (wie Shitovs \langle 2,2,m \rangle) scheitert am Knick bei m = 13: Bei \langle 2,2,m \rangle = \lceil 7m/2 \rceil trägt ein einheitlicher Induktionsschritt, weil die Steigung bis ins Unendliche konstant bleibt. Für \langle 3,2,m \rangle gilt dagegen kein universelles „eine Spalte mehr kostet mindestens 5“ (und auch kein „drei Spalten kosten 15“): Wegen R(13) = 64 über \vert{}K\vert{} \ge 3 darf der Zuwachs von m = 12 auf m = 13 höchstens 4 betragen, falls R(12) = 60 wahr ist.
 * Grenzrang- und Flattening-Methoden (Young-/Koszul-Flattenings, GCT): Jede Zariski-abgeschlossene Untergrenze ist durch den Grenzrang \underline{R}(\langle 3,2,m \rangle) beschränkt, der deutlich unterhalb von 5m (und sogar unterhalb von 24m/5) liegt. Solche Methoden können den feinen Unterschied zwischen 5m - 1 und 5m prinzipiell nicht auflösen.
Die einzig passende Zielform für einen gebündelten Satz
Wenn ein einziger Satz m = 10, 11, 12 gemeinsam abräumen soll, muss er eine additive Konstante oberhalb der Steigung 24/5 tragen – genau in der Tradition deines geprüften Satzes B-040 (5R \ge 24m + 7 für m \ge 12). Die exakt nächststärkere Stufe lautet:
Das entspricht dem universellen Ausschluss von x = 5r - 24m \le 7 ab m = 8. Rechnet man diese eine Ungleichung durch, trifft sie die gesamte Übergangszone bemerkenswert passgenau, ohne einem einzigen bekannten Pappus-Wert zu widersprechen:
| m | \lceil (24m + 8)/5 \rceil | Bisheriger Stand (\vert{}K\vert{} \ge 3) | Status |
|---|---|---|---|
| 7 | 36 | 35 | Schranke greift erst ab m = 8 |
| 8 | 40 | 40 | exakt scharf |
| 9 | 45 | 45 | exakt scharf |
| 10 | 50 | 49\text{--}50 | schließt m = 10 |
| 11 | 55 | 54\text{--}55 | schließt m = 11 |
| 12 | 60 | 59\text{--}60 | schließt m = 12 |
| 13 | 64 | 64 | exakt scharf mit Pappus |
| 14, 15, 16 | 69, 74, 79 | 69, 74, 79 | exakt scharf mit Pappus |
| 25, 99 | 122, 477 | \le 123, \le 486 | konsistent |
Der Haken ist offensichtlich: Die Ungleichung formuliert das gebündelte Ziel, liefert aber noch nicht den Beweis. Im bisherigen bewegten DIM1/DIM2-Rahmen schließt x \le 7 genau die inhomogene Menge aus den A-Profilen (A_9 bis A_{12}) und den positiven Defektprofilen (B_{10}, B_{11}, C_{11}, E_{11} plus sieben bis acht m=12-Profile) ein. Ohne ein neues profilübergreifendes Prinzip fällt diese Liste nicht von selbst zusammen.
Drei realistische Suchrichtungen für einen gemeinsamen Hebel
 * Anatomie der eigenen Pappus-Zertifikate (m = 13, r = 64 und m = 16, r = 79) im bewegten Rahmen:
   Das ist vermutlich der wirkungsvollste und zugleich günstigste Schritt vor jedem neuen Beweisangriff. Wenn ihr euer eigenes Diagnose-Protokoll (Anhang A.2 §8) einmal auf das reale 64-Verfahren bei m = 13 und das 79-Verfahren bei m = 16 anwendet, seht ihr sofort, in welchem Defektprofil (v, g, d, e, h^*, n_H, s) ein echtes (5m-1)-Verfahren tatsächlich lebt.
   * Lebt das 64-Verfahren gar nicht im A-Profil (d = g = e = 0), sondern zwingend bei positivem Defekt (d \ge 1 oder e \ge 1), wäre das ein starkes Indiz, dass die gesamte A-Familie vielleicht für alle m leer ist – und dass man nach einer einheitlichen A-Familien-Obstruktion suchen sollte.
   * Lebt es hingegen im A-Profil, zeigt seine konkrete Block-, \Omega- und Defektstruktur unmittelbar, welche geometrische Mindestgröße (etwa Mindestzahl an Ergänzungskanälen j = m - 9 \ge 4) die Konstruktion überhaupt braucht – genau dort säße dann das gesuchte Trennlemma zwischen m \le 12 und m \ge 13.
 * Minimal-Gegenbeispiel-Prinzip über alle Spaltenrestriktionen:
   Statt m = 10, 11, 12 isoliert zu betrachten, nimmt man das kleinste m \ge 10 mit R_K(\langle 3,2,m \rangle) \le 5m - 1. Dann gilt für jedes m' \in \{3, \dots, m - 1\} exakt R(m') = 5m'. In der A-Familie liefert eure Restriktionsformel AF (37) damit nicht nur eine Bedingung für m' = 9, sondern für jeden Unterraum G \subset F^m der Dimension k = m - m' (1 \le k \le m - 3) die universelle Mischrang-Sperre:
   
   
   Für jeden eindimensionalen Kanal (k = 1) darf der reine Kern also höchstens um 1 größer sein als sein Mischrang. In Verbindung mit der Quantisierung Q11 aus der globalen Operatorstarrheit ist das der sauberste Kandidat für einen einheitlichen A-Familien-Ansatz – für die positiven Defektprofile (d \ge 1) müsste eine analoge Restriktionsschranke aber erst hergeleitet werden.
 * Zweiteilung statt Totalbündelung:
   Realistischer als ein einziger Gesamtsatz für alle Profile ist die Trennung in zwei profilübergreifende Sätze:
   * ein A-Familien-Satz für d = g = e = s = 0, n_H = 3 und kleine Ergänzungszahl j = m - 9 \le 3 (deckt A_{10}, A_{11}, A_{12} gemeinsam ab);
   * ein positiver Defekt-Satz für d \ge 1 mit kleinem Innenraum (I = 0, s \le 2) – genau dort, wo Fables Hilbertfunktions-/Kneser-Ansatz ansetzt.
Unterm Strich bleibt bei m = 12 (und in geringerem Maß auch bei m = 10, 11) eine gesunde Skepsis Pflicht: Solange nicht ausgeschlossen ist, dass ein unbekanntes 59-Verfahren außerhalb der Pappus-Netzformel existiert, kann jede Suche nach einem gebündelten Satz für 5R \ge 24m + 8 an einer echten Realität scheitern. Gerade deshalb liefert die Profil-Anatomie des realen m = 13-Zertifikats den höchsten Erkenntnisgewinn pro Aufwand – sie zeigt dir in Minuten, wie die 5m-Mauer tatsächlich bricht, statt sie nur von unten abzuklopfen.
Habt ihr das reale m = 13-Pappus-Zertifikat (r = 64) oder das m = 16-Zertifikat (r = 79) schon einmal durch das bewegte-Rahmen-Diagnoseskript gejagt, um zu sehen, in welchem Defektprofil sie landen?


## Teil 2: Kollisionen und Durchbruchspfade

Der am nächsten liegende mathematische Durchbruch ist kein isolierter neuer Trick, sondern das Ineinandergreifen von vier bislang getrennt entwickelten Hebeln, die sich in den beiden Berichten gegenseitig ihre exakten Lücken schließen: (1) die Frobenius-Nichtinzidenz-Kollision in A_{10}, L=17, (2) der Kollaps größerer Träger durch Astra §6 \times Z3 in A_{10}, L=18, (3) eine einheitliche „Mischrang-Schere“ für sämtliche d=1-Profile (B_{11}, C_{11}, E_{11}, E_{12}/F_{12}) und (4) die Profil-Röntgendiagnostik der echten Pappus-Verfahren (m=13, 16) als Schablone für den exakten Phasenübergang unterhalb 5m.
Alle folgenden neuen Verknüpfungen sind Prosa-Herleitungen (ungeprüft, kein Status) auf Basis der übernommenen Eingänge aus den beiden Übergabedokumenten.
1. Greifbarster Gesamtabschluss: R_K(3,2,10)=50 über jedem Körper
Durch den Astra-Ausschluss von B_{10} in Charakteristik 2 hängt m=10 (unter Gegenlesung der vorhandenen Prosaausschlüsse) nur noch am einzigen Profil A_{10}. Genau dort treffen Ergebnisse aus drei verschiedenen Strängen frontal aufeinander und verkleinern die beiden Restzweige drastisch:
Kollision A — A_{10}, L=17 (Charakteristik 2): Nichtinzidente Fünfpunktträger fallen sofort
In A_{10}, L=17 schließt Astra §7 die gesamte Geradenlage (inklusive unreiner Träger) aus; offen bleibt nur echte Nichtinzidenz bei u_\Omega=8, \dim D_{\mathrm{op}}=1. Verbindet man nun den Defektträgerbericht DT (ursprünglich für 2\neq 0, L=18) mit der globalen Operatorstarrheit GO §4.3 und der Frobenius-Normalform, greift eine überraschend scharfe Kette:
 * Trägergröße \vert{}K\vert{}\ge 3: In L=18 folgte \vert{}K\vert{}\ge 3 daraus, dass \ell_1=\ell_2=0 ein einzelner Punkt P_* ist. In L=17 ist \ell=0 eine ganze Gerade, sodass DT (D1) allein zunächst einen zweipunktigen reinen G_0-Defekt auf \ell=0 zuließe. Genau diesen Fall hat aber GO §4.3 (relativ zu R(9)=45) bereits ausgeschlossen, weil zwei reine Ergänzungsblöcke K_{G_0} invariant machen und \delta_{G_0}=0 erzwingen würden.
 * Kein nichtinzidenter Vier- oder Fünfpunktträger (r_\omega \ge 6): Die Kontraktionsrechnung DT (D2)–(D3) auf den symmetrischen Quadraten a\otimes a, a\otimes b+b\otimes a, b\otimes b teilt nicht durch 2 und gilt charakteristikfrei (vgl. Opus' Gegenlesung in Anhang D.2). Zusammen mit \vert{}K\vert{}\ge 3 folgt sofort r_\omega \ge 5, und r_\omega = 5 erzwingt einen kollinearen Dreierdefekt K=\{P_1,P_2,P_3\}\subset L_D sowie genau zwei Punkte U,V\in L_\omega. Nun teilt sich L=17 in zwei sofort tödliche Fälle:
   * Fall h_P=0 für alle P\in K: Dann verschwindet der H-Anteil von k identisch. Der H-Teil a_\omega\otimes a_\omega\otimes h_\omega (mit h_\omega\neq 0 in A_{10}, L=17) müsste bereits von den zwei Punktquadraten U\otimes U, V\otimes V auf L_\omega aufgespannt werden. Da a_\omega\notin\{U,V\} (FE), sind die drei Punktquadrate auf L_\omega aber unabhängig (Vandermonde, jede Charakteristik) — Widerspruch. (Tatsächlich folgt sogar t_\omega\ge 3 und r_\omega\ge \vert{}K\vert{}+3\ge 6.)
   * Fall h_{P_i}=\lambda_i h_D mit h_D\neq 0: Aus der Frobeniusrelation P_i^{[2]}\cdot h_D=0 an drei verschiedenen Punkten von L_D folgt eindeutig h_D\parallel \nu_D^{[2]} (Frobenius-Injektivität). Andererseits erzwingt der charakteristikfreie Q\otimes Q-Koeffizientenvergleich aus DT §3.3 bei r_\omega=5 zwingend F h_\omega = F h_D. Wegen h_\omega=\lambda_\omega\nu_\omega^{[2]} (\lambda_\omega\neq 0) ergibt das \nu_\omega^{[2]}\parallel\nu_D^{[2]}, also in Charakteristik 2 direkt \nu_\omega\parallel\nu_D und damit L_\omega=L_D — im Widerspruch zu K\subset L_D und K\cap L_\omega=\varnothing.
 * Austauschlemma als direkte Brücke in Astras Sperrzone: Im Gegensatz zu L=18 (wo das Austauschlemma DT §4 bei \vert{}\mathcal Q\vert{}=3 nur auf offene Geradenlage-Charts reduziert) führt dieselbe Reduktion in L=17 unmittelbar in Astra §7, wo die gesamte Geradenlage bereits tot ist.
Damit rückt der vollständige Abschluss des gesamten Frobeniuszweigs A_{10}, L=17 in direkte Reichweite: Man muss dort nur noch Nichtinzidenz mit r_\omega\ge 6 (insbesondere nichtkollineare Defekte oder \vert{}\mathcal Q\vert{}\ge 4) gegen die Normalenquartik D(\nu)=0 und das Paar-Rang-Verbot A10-Q aus GO §4.2 koppeln.
Kollision B — A_{10}, L=18 (alle Körper): Kollaps der größeren Träger
In der älteren Chart-Landkarte war Chart (a) (reine Träger mit r_\omega\ge 4) die nächste große Baustelle. Der Quotientenangriff zeigt zudem endgültig, dass in A_{10}, L=18 kein schiefer eindimensionaler Quotient unter 45 absteigen kann — man gewinnt dort also nur über Geometrie. Hier kollidieren nun Astra §6 („jeder reine Träger hat exakt 3 Punkte“, auch in L=18 über jedem Körper) und Z3 (für reguläre Y-Punkte in Geradenlage mit \dim U_L=1 und e=\deg\gcd(c_1,c_2)\le 2 erzwingt r_\omega\le 6-e bereits Reinheit):
 * Jeder reguläre Vierpunktträger in Geradenlage mit \dim U_L=1 ist sofort ausgeschlossen, weil 4\le 6-e Reinheit erzwingt und Astra §6 widerspricht.
 * Auch Fünfpunktträger mit \dim U_L=1 überleben nur noch im extremen Sonderfall e=2.
 * Da Astra §8.1 zudem den generischen Teil der L=18-Geradenlage (einschließlich unreiner Träger) über allen Körpern trifft, schrumpft das gesamte L=18-Restproblem auf einen engen Ausnahmekern: h-Doppelbelegungen (wo Z6 scharfe Schranken liefert), gemeinsame Nullstellen von \kappa auf Rohgeraden, \dim U_L=2 und Nichtinzidenz ab r_\omega\ge 5.
2. Strukturell größter Durchbruch: Die „Mischrang-Schere“ für alle d=1-Profile (B_{11}, C_{11}, E_{11}, E_{12}/F_{12})
Der eigentliche methodische Paradigmenwechsel entsteht durch die Verbindung des neuen Quotientenangriffs mit den lokalen Koszul-/Fehlerraum-Filtern. Bisher war das Grundproblem positiver Defektprofile (d=1) eine Asymmetrie: Je kleiner das Polynomwachstum (k_H, L) war, desto weniger griffen die Präsentations- und Annullatorverbote — genau in k_H\le 9 von E_{11} oder im Astra-Rest (k_H,L)=(8,12) von B_{11} blieben deshalb offene Zweige.
Formel (K) aus dem Quotientenangriff dreht diese Asymmetrie exakt um:


Je kleiner (k_H, L) wird, desto höher wird der von unten erzwungene Mischrang \delta_{G_0} — und zwar teils schon allein aus den bereits Palomar-geprüften Sätzen R(7)=35 und R(8)=40! Besonders deutlich wird diese Zange, wenn man (K) auf den bislang ungelösten k_H\le 9-Bereich von E_{11} (g=0, d=1, L=3k_H-12) anwendet:
 * E_{11}, k_H=7, L=9: Mit geprüftem R(7)=35 folgt \delta_{G_0} \ge 35 - 21 - 9 = \mathbf{5}.
 * E_{11}, k_H=8, L=12: Mit geprüftem R(8)=40 folgt \delta_{G_0} \ge 40 - 24 - 12 = \mathbf{4}.
 * E_{11}, k_H=9, L=15: Mit R(9)=45 [L] folgt \delta_{G_0} \ge 45 - 27 - 15 = \mathbf{3}.
 * E_{11}, k_H=10, L=18: Mit Yang R(10)\ge 49 folgt \delta_{G_0} \ge 1 (mit R(10)=50 dann \ge 2) — und genau für k_H\ge 10 greifen bereits die exakte Präsentation (24) und das Annullatorverbot (25).
Damit sitzen B_{11} (\delta_{G_0}\ge 4, und \delta_D\ge 3 für jede Ebene D\subset G_0), C_{11} (\delta_{G_0}\ge 3+\eta), E_{11} (k_H\le 9: \delta_{G_0}\ge 3,4,5) sowie E_{12}/F_{12} (\delta_{G_0}\ge 4,5) in derselben Falle.
Der fehlende einheitliche Satz (duale Formulierung):
Für g=0 (also B_{11}, E_{11}, E_{12}, F_{12}) lässt sich der abstrakte Mischrang \delta_{G_0} exakt in die Spaltensprache der Brent-/Koszul-Fehler dualisieren. Da E/E_{G_0} = A\otimes (U/G_0) \cong (A^*\otimes HP_1)^* und K_{G_0}^* \cong S/HP_2 gilt, ist der transponierte Mischoperator D_{G_0}^*: (A^*\otimes HP_1)^2 \to S/HP_2 explizit


Sein Rang \delta_{G_0} ist also exakt die Dimension von


Gelingt es, für d=1 (wo der Erstfehlerraum \mathcal L Dimension \le 2 hat) eine obere Schranke an diese Modul-Dimension — oder die Existenz einer einzigen Ebene D\subset G_0 mit \delta_D\le 2 — aus der Struktur von H (hP_1\oplus Fh' bei B_{11}, (\ell,\ell') bei C_{11}) herzuleiten, fällt nicht nur ein einzelner Restfall, sondern potenziell eine ganze Klasse positiver Defektprofile über m=11 und m=12 gleichzeitig (für B_{11} und E_{11}, k_H\le 8 sogar ohne Abhängigkeit von R(9)=45!).
3. Strategischer Schlüssel-Durchbruch: Das „Röntgenbild“ von Pappus-64 (m=13) und der exakte Phasenübergang
Ein erstaunlich ungenutzter Schatz im Repo ist die Tatsache, dass mit B-043 (PALOMAR-2026-12-16-000056) exakte 5m-1-Zerlegungen für m=13, 14, 15 (\vert{}K\vert{}\ge 3) und m=16 (jeder Körper) vorliegen. Die Frage nach m=10, 11, 12 ist inhaltlich die Frage nach dem exakten Schwellenwert (Phasenübergang), ab dem die Hopcroft–Kerr-Schranke 5m erstmals bricht.
Wendet man die exakte Moving-Frame-Diagnostik aus Anhang A.2 §8 und die exakte Störverlust-Berechnung d_G=\dim(B\cap E_G^3) aus dem Quotientenangriff einmal konsequent auf die konkreten Pappus-Verfahren für m=13 (r=64) und m=16 (r=79) an, erhält man drei sofortige strukturelle Antworten:
 * Welches Defektprofil realisiert die Natur wirklich? Bei m=13, r=64 ist x=5r-24m=8=m-5 und n_H = 3+g+d+e. Liegt Pappus-64 im A_{13}-Profil (d=g=e=s=0, n_H=3) — oder in einem positiven Defektprofil (d\ge 1 bzw. e\ge 1)?
   * Liegt es in A_{13}, zeigt es unmittelbar, welche geometrische Ausnahme (h-Doppelung, singuläre Punkte, Nichtinzidenz, Blockgrößen, u_\Omega, \dim D_{\mathrm{op}}) ab m=13 plötzlich realisierbar wird — und verhindert monatelange Versuche, ein m-unabhängiges Lemma zu beweisen, das an Pappus-64 ohnehin scheitern muss.
   * Liegt es in d\ge 1 oder e\ge 1, deutet das stark darauf hin, dass die A-Familie auch für größere m starr bleibt und stattdessen die d\ge 1-Mischrangschranken die echte Grenze zwischen m=12 und m=13 markieren.
 * Echte m=12-Konstruktions- oder Schwellenprüfung: Die bisherige Negativkontrolle löschte einzelne Terme aus 64er-Kernen. Lemma 1 des Quotientenangriffs liefert stattdessen den exakten linearen Test: Besitzt irgendein 1-dimensionaler Unterraum G\subset U (über alle schiefen Linien!) von Pappus-64 einen Störverlust d_G\ge 2, entsteht sofort ein exaktes 59-Term-Verfahren für m=12 (da 64-3-2=59). Ist umgekehrt d_G\le 1 für alle Linien, erklärt die Struktur von B\cap E_G^3 genau, welche Symmetrie den Abstieg 13\to 12 blockiert.
 * Wichtige Abgrenzung zu \mathbb F_2 bei m=13,14,15: Ein separater Durchbruch „R_{\mathbb F_2}(3,2,13)=65 > 64“ liegt mit den bisherigen Methoden ausdrücklich nicht nahe. Da bereits \vert{}\mathbb F_4\vert{}\ge 3 gilt, liefert B-043 R_{\mathbb F_4}(3,2,13)=64; jeder Moving-Frame- oder Algebraische-Abschluss-Beweis in Charakteristik 2 kann eine solche Körper-Trennung prinzipiell nicht sehen. Dafür wären rein endliche \mathbb F_2-Methoden nötig.
4. Vergleich der vielversprechendsten Durchbruchspfade
| Durchbruchsziel | Kollidierende Erkenntnisse | Neuer Hebel | Hauptengstelle / Risiko |
|---|---|---|---|
| 1. Abschluss A_{10}, L=17 (Char 2) | Astra §7 (Geradenlage tot) + GO §4.3 (\vert{}K\vert{}\ge 3) + DT (char-frei) | Frobenius-Injektivität killt r_\omega=5 sofort (r_\omega\ge 6); Austauschlemma landet in toter Geradenlage | Nichtinzidenz mit r_\omega\ge 6 (nichtkollineares K oder \vert{}\mathcal Q\vert{}\ge 4); Gegenlesung von Astra §7 ausstehend |
| 2. Abschluss R_K(3,2,10)=50 (gesamt) | Pfad 1 + Astra §6 (reine Träger =3) \times Z3 + Astra §8.1 + NEU/U8-Brücke | Reguläre Vierpunktträger mit \dim U_L=1 fallen sofort; B_{10} bereits zu | L=18-Ausnahmen (h-Doppelungen, gemeinsame \kappa-Nullstellen, \dim U_L=2, Nichtinzidenz r_\omega\ge 5) |
| 3. „Mischrang-Schere“ für d=1 (B_{11}, C_{11}, E_{11}, E_{12}/F_{12}) | Quotientenangriff (K) + geprüfte R(7)=35, R(8)=40 + Astra B_{11}-Rest | Kleine (k_H,L) erzwingen \delta_{G_0}\ge 3,4,5; Dualisierung in Spaltensprache S/HP_2 koppelt direkt an \mathcal L (\dim\le 2) | Echter oberer Rangbeweis für (a_i\pi(x)-b_ix,\, b_i\pi(x))\bmod HP_2 noch offen (darf nicht naiv mit \dim\mathcal L verwechselt werden) |
| 4. Röntgenbild Pappus-64 / B_{12} | B-043 (m=13,16) + Quotientenangriff (d_G, B_{12}-Faser) | Exaktes Profil (v,g,d,e,h^*,n_H,s) und Mischrang eines echten 5m-1-Verfahrens als Positiv-Kalibrierung | Diagnostik ersetzt keinen Beweis, spart aber potenziell ganze Sackgassen bei m=10\text{–}12 |
Die höchste unmittelbare Trefferwahrscheinlichkeit haben Pfad 1 (weil dort r_\omega=4,5 bereits komplett kollabieren und der Austausch direkt in Astra §7 läuft) und Pfad 3 (weil ein einziges oberes Mischrang-Lemma für d=1 gleichzeitig B_{11} und den bislang unzugänglichen k_H\le 9-Teil von E_{11} mit Hilfe der schon Palomar-geprüften Schranken R(7)=35, R(8)=40 angreift).
Soll ich als Nächstes entweder den r_\omega\ge 6-Beweis samt Angriff auf r_\omega\ge 6 in A_{10}, L=17 vollständig durchrechnen oder die duale Mischrang-Kopplung für B_{11} (k_H=8, L=12, \delta_{G_0}\ge 4) an den exakten Koszul-Fehlern aufsetzen?
