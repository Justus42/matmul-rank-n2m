> **OpenRouter-Antwort**
>
> - Modell: openai/gpt-6.2-sol
> - Betreiber: OpenAI (laut OpenRouter)
> - Datum: 01.12.2026, 13:17
> - Batch: Auftrag openrouter:batch-1796126847-qdg26FkbjkjXwF2CT1X3, abgegeben 01.12.2026, 13:07, fertig 01.12.2026, 13:11
> - Eingelesene Dateien: speichert OpenRouter nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 46.677 · Ausgabe 5.974 (davon Denken 3.266) · gesamt 52.651
> - Kosten laut OpenRouter: 0,08 US-$
> - Datenregel: Batch: laut OpenRouter kein Training (Konto-Regel und Betreiber aus provider.only); kein ZDR, 30 Tage gespeichert, USA
> - Denkstufe: high
> - finish_reason: stop

---

**Ergebnis:** Der Beweis von s ≤ 6ε über K(z) trägt. Auch die Längenschranke folgt, aber der Verweis auf den Fehlerraumbeweis reicht dafür nicht: `hebel-sol.md` setzt diesen Satz voraus. Die fehlende Rechnung lässt sich mit den angegebenen Hilfssätzen ergänzen.

### Abschnitt 1 – Bewegter Rahmen und Abbruch

**1. Spaltenwechsel – folgt.** Die Kontraktionsidentität erhält das Verfahren über F = K(z). Jeder Eintrag von A₀(z) ist bei z = 0 ungleich null, also in F invertierbar. Die Normierung erfordert die inverse Skalierung der Ausgaben. Der bei z = 0 nichtverschwindende Minor von q existiert nach (T3); damit ist π(q_z H) = pH wohldefiniert.

**2. Partielle Ableitung – folgt.** Bei R_i(z;H,K) = 0 gilt q_z K = a_i h für h = q_z H. H und K sind beim Ableiten nach X konstant. Die vier Terme ergeben nach Einsetzen −A₀(z)[π(a_i h) − a_iπ(h) + c_i h]. Die Klammer ist u_i(h), die erste Komponente von F_λ für λ = e_i. Ihre Definitionsvoraussetzung h ∈ D_N liegt vor.

**3. Identische Zweierkette – folgt.** Nach Homogenisierung gilt koordinatenweise A₀² q_X L = A₁² q_X H. Wo c₁ ≠ 0 ist, sind die homogenisierten Linearformen über F teilerfremd. Also teilt A₀² die homogene Linearform q_X H; diese ist dort null. Homogenisierung ist wichtig, auch wenn A₀ als Polynom in X konstant ist. Aus c₁h = 0 folgt h = 0 nach (D4): Der Satz gilt über jedem Körper für λ ≠ 0 auf D_N, hier λ = (1,0). Dann ist H = 0.

### Abschnitt 2 – Sechs Rangkosten und Länge

**4. Erste vier Rangkosten – folgt.** Der Ausgangsraum q_z⁻¹(V₀) hat Dimension s. Für h ∈ V₀ liegen h und a₁h in D_N, also a_jh und a_ja₁h in J. Damit existieren K_j und L_j eindeutig und hängen F-linear von H ab. Jede der vier Fehlerabbildungen hat Bild in E und kostet höchstens ε. Auf W verschwinden bei beiden Paartypen Wert und partielle Ableitung.

**5. Erste totale Ableitung – folgt.** Die Kettenregel liefert für jedes j die angegebenen Relationen mit punktierten Koeffizienten, weil der jeweilige partielle Ableitungsterm null ist. Damit liegen q_zḢ und q_zḰ₁ nicht nur in J: Für beide sind auch die Produkte mit a₁ und a₂ in J. Genau das liefert die benötigte Zugehörigkeit zu D_N.

**6. Letzte zwei Rangkosten, zweite totale Ableitung und Taylor – folgt.** Die beiden neuen Abbildungen nach E sind additiv. Bei H ↦ fH entstehen die Zusatzterme f′u₁(h) und f′u₁(a₁h), die auf W verschwinden. Erst damit sind es zwei F-lineare Rangkosten von je höchstens ε. Die totale Ableitung von R₁′ = 0 liefert für beide Paare R₁″ plus R₁′ auf den punktierten Koeffizienten. Schritt 5 erlaubt dort die Anwendung von Schritt 2; die neuen Bedingungen töten diesen Term. In der Basis 1, X−z, (X−z)² sind Wert, erste Ableitung und halbe zweite Ableitung die Koeffizienten. Bei Charakteristik ≠ 2 folgt der identische Abbruch. Der verbleibende Raum ist null, also s ≤ 6ε.

**7. Dimensionsgleichungen und Fehlerbudget – folgt mit Ergänzung.** Die Dimensionsrechnung aus `hebel-sol.md` gilt über F allein mit (SC): Mit n = dim D_N, k = dim K′ und ρ = dim J³₀ gibt die Summenabbildung ρ = 3m−k+g. Nach (T16) hat die Koszul-Abbildung auf J³ Kern der Dimension n und Bild im Kern der Summenabbildung auf (K′)³; dafür genügt a_iJ ⊆ K′ aus (T4). Auf D_N³ hat sie Kern der Dimension s und Bild in J³₀. Das ergibt e = 3k−3m+n−dim K″ ≥ 0 und h_* = ρ−3n+s ≥ 0. Mit k = r−3m aus (T3) und d ≥ 0 aus (K1) folgen durch Einsetzen beide Gleichungen. Weder (SN2) noch (FE) geht ein.

Für das Fehlerbudget fehlt im zitierten Text die Herleitung. Setze S = J·P₁, wähle ein Komplement G von S in K′ und projiziere mit P auf F^r/K″. Nach (T8) ist P b₀ auf K′ surjektiv, mit Kerndimension dim K″−3m = g+d. Nach (T5) gilt c_iJ ⊆ K″. Ferner hat P a_j auf K″ Rang höchstens d: Es verschwindet auf K′ + Θ(J³₀) nach (K1), einschließlich der dortigen Aussage a_jΘ(J³₀) ⊆ K″. Somit liegen beide Räume P c_iK′ in der Summe P a₁K″ + P a₂K″ + P c₁G + P c₂G, von Dimension höchstens 2d+2g. Nach (D2) und (T5) gilt für h ∈ D_N:
P(b₀u_i(h)) = P(c_i(π(h)+b₀h)) = −P(c_iκ(h)),
denn c_iπ(h) ∈ K″ und b₀h = π(h)−κ(h). Da κ(h) und u_i(h) in K′ liegen, hat der gemeinsame Spann der Fehlerbilder Dimension höchstens (g+d)+(2d+2g). Alle verwendeten Fassungen gelten für das normierte Verfahren über F; (T15) wird nicht gebraucht.

**8. Längenrechnung – folgt.** Aus s ≤ 18(g+d) folgt 3m/5 ≤ 8x/5 +16g+15d−3e−h_* ≤ 88x/5, weil g+2d ≤ x. Also x ≥ 3m/88 und r ≥ (24/5+3/440)m. Für den Rangschluss darf man Nullsummanden entfernen und den Körper unendlich erweitern: Eine vorhandene Zerlegung bleibt gültig. Der Rahmen kann dann nach (1a) gewählt werden; gebraucht wird davon nur (SC).

### Abschnitt 3 – Fester Rahmen

**9. Vorzeichenmodell und Ausgaben – folgt.** Die Monombilder liefern B_lq und A_lp als dieselbe Ausgabeeinheit: Beim zweiten Produkt bleibt nach Subtraktion genau die Ableitung des Faktors A_l. Die Kreuzprodukte A_lq und B_lp landen bei null. Injektive Auswertung erlaubt die Fortsetzung der Ausgabe; Normierung gibt (SC), die verschiedenen Punkte geben (FE).

**10. Räume, Fehler und Gegenprobe – folgt.** Nach Nennerbeseitigung erkennt die Auswertung die Identitäten bis Grad D+2. Teilerfremdheit liefert erst A₀ | Q und bei Wiederholung A₀² | Q. Damit folgen N = D_N, s = D(D−1)/2 und t = D. Die Quotientenregel mit Minuszeichen liefert u_i = 0. Das widerlegt die feste Variante ohne (SN2), nicht Schritt 6. Als Gegenprobe im *bewegten* Modell habe ich die Relation A₀(z)q_z(K) = A₁(z)q_z(H) getestet: Der Vergleich der V-Koeffizienten ergibt A₀(z)K = A₁(z)H als Polynomidentität. Da H nur von den A-Variablen abhängt, kann A₀+zB₀ es nicht teilen, außer H = 0. D_N springt hier tatsächlich auf null. Ich finde darin keinen Gegenfall unter den Voraussetzungen des generischen Beweises.

**11. Hebung – folgt.** Die reduzierbaren Tupel bilden einen linearen Raum; ein linearer Schnitt liefert linear vom Anfangswert abhängige erste Koeffizienten. Die z-Terme der beiden Gleichungstypen sind genau die Gleichungen aus Schritten 5 und 6. Nach höchstens zwei weiteren Rangkosten greift daher der Abbruch auf den Anfangstupeln. Mit den vier ersten Kosten folgt b ≤ s ≤ b+6ε. Damit ist die Äquivalenz der beiden O(t+ε)-Schranken korrekt; der Hebungssatz für (SN2) bleibt offen.

### Abschnitt 4 – Charakteristik 2

**12. Schnittdimension – folgt.** Pro Rahmen gilt s−2ε ≥ 3m/5−8x/5−4g−3d ≥ 3m/5−28x/5. Über dem gemeinsamen Körper K(z,w) kostet der Schnitt höchstens die Summe der Kodimensionen in der gemeinsamen m-dimensionalen Koeffizientendomäne.

**13. Zwei doppelte Nullstellen – folgt.** In Charakteristik 2 bleibt in R₁′ nur der Linearkoeffizient F₀K−F₁H. Daher kosten die beiden nacheinander verlangten Gleichheiten der Fortsetzungen je höchstens k₀. Zwei verschiedene doppelte Nullstellen erzwingen auch in Charakteristik 2 ein identisch verschwindendes Polynom vom Grad höchstens zwei. Schritt 3 gilt unverändert. Aus der Schnittdimension folgt die behauptete Untergrenze für k₀.

**14. Bedingter Rangsatz – folgt als Implikation.** Der Vergleich mit der vermuteten Obergrenze ergibt x ≥ γm/(C+28/5); die Obergrenze selbst ist nicht bewiesen.

### Abschnitt 5 – Stellenargument und bekannte Verfahren

**15. Stellenzahlen und η – folgt mit expliziter Verwendung von (FE).** (D1) und (T3) liefern die Stellenzahl; (K3) liefert s ≤ 2e_D, auch direkt durch die nach (D2)–(D4) injektive Abbildung h ↦ (F_e₁(h), F_e₁(a₁h)) von V₀ nach D². Für die η-Rechnung liefert (T8) die Überdeckung und (T10) die Zerlegung des 𝒜-Moduls M, nicht die von K″. Erst (FE) macht b₀ auf den Ω-Fasern skalar und trennt Y- von Ω-Fasern. Damit folgt |Y| ≥ 2(r−dim M) und per (D1) e_D ≤ 2δ+2η.

**16. Bild und Kodimension – folgt.** (T16) parametrisiert den Kern auf N³ wie angegeben; für die Rückrichtung gilt a_iV₀ ⊆ N. (T7) ist auf ganz J³ anwendbar, (T17) mit (T1) gibt den Träger. Die Kodimension ist daher e_D−g+3(v−t)+h_* ≥ s/2−x. Bei x = o(m) ist sie linear in m; insbesondere ist zugleich e_D = o(m) nicht möglich.

**17. Bekannte Verfahren – folgt.** Bei r = 5m ist x = m. Für s = 0 ist W = 0, und die k₀-Untergrenze ist negativ. Die neue Längenschranke bleibt unter der angegebenen oberen Schranke 5m und widerspricht keinem der angeführten Verfahren.

**Lückenliste:** Schritt 7: Der Fehlerraumsatz wird in der Vorlage nur vorausgesetzt; die Rechnung oben schließt die Lücke. Schritt 15: Der Faserbeweis braucht ausdrücklich (FE), das im Ausgangsrahmen vorliegt. Keine weitere Lücke gefunden. Die schwächste Stelle der Vorlage ist Schritt 7, weil ohne das Fehlerbudget aus s ≤ 6ε noch keine Längenschranke folgt.
