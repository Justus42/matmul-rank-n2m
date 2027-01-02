Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Astras Summenkern bei κ₀ = m−3 und Register bei m = 15

Autor: Claude Code (Opus). Auftrag: [auftrag-opus-gegenlesung-astra-fuenfzehn](auftrag-opus-gegenlesung-astra-fuenfzehn.md). Gegenstand:
- SV = [astra-summenkern-vierzehn.md](astra-summenkern-vierzehn.md) (#2267) mit Ordner;
- GF = [astra-gegenbeispiel-fuenfzehn.md](astra-gegenbeispiel-fuenfzehn.md) (#2271) mit Ordner.

Rahmen: AK = [astra-lean-kuerzung.md](astra-lean-kuerzung.md) mit meiner [Gegenlesung](opus-gegenlesung-astra-lean-kuerzung.md) (#2260), LB = [Lagebild](../lage-fuenfundsiebzig.md). Lesestand: `main` bei `55216f4` (Merge #2273).

Marken: [H] hergeleitet, [N] nachgerechnet, [Ü] übernommen, [V] vermutet. Die Urteile gelten relativ zu den Eingängen, die Astra selbst als übernommen nennt (Satz D, Griesmer, AK §§3–5, x.3 IV §1, Satz K §1, Verdrehung §§1–2, D3 §2). Diese Eingänge habe ich nicht neu gegengelesen, außer wo es dasteht. Eigene Programme liegen im Ordner [opus-gegenlesung-astra-fuenfzehn/](opus-gegenlesung-astra-fuenfzehn/).

## Teil 1: Urteil

### SV · Summenkern bei 12 ≤ m ≤ 14

| Abschnitt | Urteil | Begründung in einem Satz |
|---|---|---|
| §1 Eingänge, Sichtbarkeit, (1) | **trägt** | (1) ist die Bilanz aus AK §3 mit dim W_c = β_c − d_c, und der Blocktest bei d_c = 0 folgt aus direkten Rechten. |
| §2 Dimensionsrechnung im Summenkern | **trägt mit Präzisierung** | Alle Zahlen stimmen: dim J = m−3, dim L = m−6+s, j ≤ m−s+1, s ≤ 4, s ≥ 2, j = m−s+1. Zwei Schritte sollten ausgeschrieben werden: dass die Schnittgrenze hier bei j < m greift, und warum die Slotprojektion alle Slots in eine Farbe zwingt. |
| §3 Projektionen auf zwei Slots, Paartest | **trägt mit Präzisierung** | Der Paartest ist eine notwendige Bedingung und so programmiert. Im Text fehlt, warum ein Paar „genau gemeinsam auslesbar“ ist: Der Quotient nach den beobachteten Rechten und den übrigen Slots ist eindimensional. |
| §4 Pivottest | **trägt** | Der gemeinsame Pivotkoeffizient je Fehlereintrag folgt aus der einen Rechtsrelation. `local.possible` setzt das als Lockerung richtig um, und der Mutant zeigt, dass der Test wirkt. |
| §5 u = 2 | **trägt mit Präzisierung** | Maskennormierung, Mindestwerte für ρ′, Erweiterung um einen sechsten Schlüssel und Trägerschluss stimmen. Der Punktpreis aus OBU lässt sich durch GF §3 ersetzen, ohne die Annahme k ≤ 4. |
| §6 Grenze | **trägt** | Die offenen Fälle sind richtig benannt. |

### GF · Register für 15.3 bei θ ≥ 2

| Abschnitt | Urteil | Begründung in einem Satz |
|---|---|---|
| §1 Karte bei θ ≥ 2 | **trägt mit Präzisierung** | `tree.py` setzt die Ungleichungen genau um, die 14 Zeilen stimmen, und der Sonderfall gleicher Kerne bei u = 2 fällt (vier Rahmen von Hand nachgezählt). Die Ungleichungen selbst sind aus D3 §2 und x.3 IV übernommen. |
| §2 Rang der Ausgabespalten, (2) | **trägt mit Präzisierung** | (2) folgt aus dem Basisargument. Das Symbol δ_c ist nicht erklärt, und die Herleitung von ΣG_c ≤ 14 fehlt. Sie lautet δ_c ≤ 2 − k_c, Σk_c = 2, Σj_c = 2 − u. |
| §3 Punktpreis ohne Schranke für den Auswertungskern | **trägt** | Vollständig von Hand nachvollzogen. Der Preis 2, 4, 5 für ρ_c = 1, 2, 3 braucht nur f(1) ≤ 1, gilt also für jedes m. |
| §4 n = 4 und n = 5 | **trägt mit Präzisierung** | Die Rechnung „30 Treffer bei 15 lokalen Dimensionen“ und die Zerlegung nach Spaltentypen stimmen. Im Schlusssatz fehlt, woran es scheitert: Fehlt ein Typ, gibt es zwei disjunkte Wörter vom Gewicht ≥ 9, also 18 > 14 Stellen. |
| §5 κ = 12 mit einer Relation | **trägt mit Präzisierung** | Die Zählungen und der Lauf stimmen. Bei s = 1 ist J ⊂ G_in durch die Schnittgrenze nicht ausgeschlossen, denn f(14) = 26, sondern nur durch den Einzelslottest; das steht nur implizit da. Die vertauschte zweite Lage ist durch Symmetrie erfasst (nachgerechnet), nicht eigens gerechnet. |
| §6 dualer Test | **trägt mit Präzisierung** | Das formale Modell liefert eine Obermenge von D*. Auch η ↦ Matrix injektiv, der Ausschluss von Rang eins bei n = 6 und `separate` stimmen. Bei m = 13, 14 hängen die Ausschlüsse aber an den Eigenschaften von ℰ in diesen Breiten. Der Bericht belegt sie nur für 15. |
| §7 Restliste, Anschlussaufgabe | **trägt** | 91+17+1+19+1+3 = 132 sowie 0, 6 und 27 stimmen mit dem Lauf überein. Die Quotientendimension m der Anschlussaufgabe folgt, weil der Dreifachschnitt der Codes null ist. |
| §8 Was fehlt | **trägt** | Es werden keine Ausschlüsse beansprucht. Die Trennung der skalaren Bilder (gleiche Bildgerade oder gleicher Zeilenraum) ist richtig. |
| §9 Fenster, n ≤ t−2 und 3n−1 ≤ k | **trägt** | Beide Ungleichungen folgen, die Tafel stimmt rechnerisch, und h zählt alle binären Rang-eins-Matrizen (eigene Gegenprobe). |
| §9.1 erzwungene Gerade | **trägt mit Präzisierung** | n+h−t = 1 in den fünf Paaren, der Körper GF(512), die Gradschranke und die Bahnzerlegung der 167 Geraden stimmen. „Bei f(p) = 1 nur Nullblock“ und der Kunstgriff mit der vierten Koordinate bei h = 3 sind nicht eigens begründet, ich habe sie nur über den Lauf nachvollzogen. |
| §10 Fenster 0.1 bei n = 5 | **trägt mit Präzisierung** | Nur gelesen und den Lauf nachvollzogen, nicht unabhängig hergeleitet. Der Ausschluss gilt nur mit festem Außenteil, und so sagt es der Bericht auch. |
| §11 Nachlauf | **trägt** | Beide Läufe stimmen zeichengleich mit den Referenzen überein. |

**Zu den vier Schwerpunkten des Auftrags:**
- SV §§2–4: Die Dimensionsrechnung im Summenkern und der Paartest tragen.
- GF §§2–5: Der Punktpreis ohne Schranke für den Auswertungskern trägt, und zwar breitenunabhängig.
- GF §6: Der duale Test trägt bei m = 15. Bei m = 13, 14 trägt er nur relativ zu den dortigen ℰ-Daten.
- GF §9.1: Die Fensterrechnung (n ≤ t−2, 3n−1 ≤ k) trägt.

Für keinen Abschnitt lautet das Urteil „trägt nicht“.

### Läufe

**[N]** Python 3.13.18, g++ 13.3.0.
- `sh erkundung/moonshots/astra-summenkern-vierzehn/run.sh`: Rückgabe 0, 10 s. `diff` gegen `reference.txt` ist leer. Die Mutante ohne Pivottest liefert 376 bzw. 12 Kandidaten.
- `run.sh` von GF, von `/` aus: Rückgabe 0, 46 s. Alle Prüfsummen stimmen, alle fünf `diff` sind leer.
- Mein `opus-gegenlesung-astra-fuenfzehn/run.sh` ruft beide Skripte unverändert auf und danach `check.py` (zusammen rund 65 s). Die Ausgabe ist gleich `reference.txt`.

### Zu SV im Einzelnen

**§2 [H].**
- G ist der äußere Gruppenraum der Dimension β, und die Summenabbildung nach X ist surjektiv. Also dim J = 2m−3−m = m−3.
- Zwei Relationen der κ₀ = m−3 Tripel gäben Gesamtgewicht ≥ 27 > 2κ₀ ≤ 22. Also gibt es genau eine Relation, und dim I = m−4.
- Der Kern der Abbildung F₂^{3κ₀} → G_in zerfällt nach Gruppen und hat Dimension 3(m−3)−(2m−3−s) = m−6+s.
- j ≤ (β−s) − dim I = m−s+1.
- Die Schnittgrenze β−s ≤ f(j) gibt s ≤ 4. Für s = 2, 3, 4 schließt sie j = m−s aus: 2m−5 > 2m−6, 2m−6 > 2m−7, 2m−7 > 2m−9. Bei s = 2 braucht man dafür den Zusatzterm [m−j ∈ {1,2}], also R₂(2) = 11 aus J9, wie schon in AK.
- *Präzisierung:* Die Schnittgrenze gilt nur für 0 < j < m. Das ist hier erfüllt, weil s ≥ 2 aus 10 ≤ γ ≤ m−6+s folgt. Der Bericht schreibt beides, aber nicht in dieser Reihenfolge.

**§3, Farbe mit d_c = 1 [H].** Die Behauptung „höchstens eine Farbe mit d_c = 1, dann enthält sie alle Slots“ braucht nur G_c ∩ I = 0, also L_{c′} ∩ L_{c″} = ⟨M⟩. Das ist der Zusammenhangsschluss aus AK §4 mit höchstens zwei Zusatzwörtern.
- Dann ist G_c ∩ J höchstens eindimensional.
- Ein Nichtnullelement g_c = e + i mit i ∈ I ⊂ G_in hat dieselbe Slotprojektion wie e, also Bit eins auf allen Slots. Wegen g_c ∈ G_c liegen dann alle Slots in Farbe c.
- Eine zweite Farbe mit d = 1 müsste ebenfalls alle Slots enthalten. Das ist unmöglich.

Der Satz über die Schnitte zweier Farbcodes am Ende von §2 wird dafür nicht gebraucht.

**§3, Paartest [H].** Warum ist ein Paar gemeinsam auslesbar?
- Die s Slots tragen modulo der beobachteten Rechten genau s−1 Dimensionen, mit der einzigen Relation „Summe aller Slots“.
- Nach den beobachteten Rechten und den s−2 übrigen Slots bleibt ein eindimensionaler Quotient. Beide Slots des Paares haben darin den Wert eins.
- Das zugehörige Funktional φ tötet alle Inaktiven. Das Bild von B_c ist der Spann der Slotpunkte in Farbe c. Genau das setzt `pairs_for_mask` mit `pure[c]` an.

Die Obergrenze β_c ≤ κ₀−3+s_c (`upper`) gilt, weil dim L_c ≥ 3 ist: Jede Farbe von T trifft mindestens drei Gruppen. Die Untergrenze `lower` ist (1). **trägt**

**§4 [H].** Setze w_b = Σ_{r≠b} w_r. Dann hat jedes Element von B_c auf der Koordinate von w_r einen Wert in ⟨r⟩ + β·b, und β hängt nicht von r ab. Das ist genau `code` in `local.table`. Drei Lockerungen vergrößern die Kandidatenmenge und sind deshalb zulässig:
- verschiedene Zeilen als Zeugen;
- je Label ein eigenes Koeffizientenwort;
- alle Obermengen der Slots mit |S| ≥ 3.

|S| ≥ 3 folgt aus f(1) ≤ 1. **trägt**

**§5 [H].**
- *Masken:* Die drei Kerntypen und die Formen (0,1,1), (0,2,2) bzw. (2,0,2) habe ich für (4,0,0), (1,2,0) und (1,3,0) von Hand hergeleitet. Bei (1,3,0) kommt Label 3 nicht vor, weil sonst (1,2,0) gewählt würde. Jede andere Wahl der Formen hätte nur eine Nichtnullform.
- *Mindestwerte für ρ′:* Sie folgen aus κ₀ = m+3−n, 6−n−ρ′ Relationen und den Griesmer-Längen 9, 14, 17, 19. Für n = 0, 1 ginge sogar ρ′ ≥ 3. Der schwächere Wert 2 ist zulässig.
- *Erweiterung:* Der Schluss auf alle n ≥ 6 ist richtig, weil `missing` und `transverse` beim Hinzufügen von Schlüsseln nur strenger werden.
- *Träger:* Bei m ≤ 14 ist höchstens ein Zusatzwort möglich. Mit f = h = 0 gibt es keinen Zusatz. Bei 13 bleibt also nur der Neuner mit 9 ≠ 11 Stellen, bei 14 nur die 21 Bilder des Zwölfers.
- *Präzisierung:* §5 übernimmt für ρ′ > 0 den Preis aus OBU (E44, mit Ausrichtung und k ≤ 4). GF §3 liefert denselben Preis d_c ≥ 2ρ′_c für ρ′_c ≤ 2 ohne diese Voraussetzungen. SV §5 sollte sich darauf stützen.

### Zu GF im Einzelnen

**§1 [H/N].**
- `tree.py` setzt genau die Ungleichungen aus §1 um. Dazu kommen die drei Paketregeln: höchstens ein Y bei dim D_Y = 1, höchstens drei Y mit Paket bei dim D_Y = 2, zwei Pakete erst ab dim D_Y = 4.
- Die Ausgabe hat 14 Schlüssel, genau die Zeilen der Tafel.
- *Sonderfall gleicher Kerne (u = 2).* Mit den Formen 1, 2, 3 bleiben für P₀ ∈ {2,4,6}, P₁ ∈ {1,4,5}, P₂ = P₀+P₁ ∈ {3,4,7} genau die Rahmen 213, 257, 617, 653.
- Bei n ≤ 2 gibt es mindestens zwei Punktrelationen (κ = 16, 17, 18). Also Σd ≥ 4, während (2) Σd ≤ n ≤ 2 gibt. **trägt**
- Die Ungleichungen der Karte sind aus D3 §2 und x.3 IV §1 übernommen. Die Karte ist eine notwendige Liste, und so sagt es der Bericht auch.

**§2 [H].** Zur Herleitung von (2):
- Die Spalten der Inaktiven liegen in A⊗W_c.
- Die n aktiven Spalten tragen modulo A⊗W_c höchstens G_c Dimensionen bei.
- Es gilt dim((A⊗W_c + Bᵉ)/Bᵉ) ≤ 3(β_c−d_c) − β_c, weil B_c ⊂ A⊗W_c ∩ Bᵉ.

Also m+3 ≤ 2β_c − 3d_c + G_c.

Die zweite Schranke zählt so: Die Bits sind auf der erlaubten Menge der Referenzbits linear, denn h(l_i) ∈ {0, P_i}. Die Dimension δ_c dieser Menge ist höchstens 2 − k_c. Dazu kommt je Y-Nullpunkt eine Labelzeile. Summe über die Farben: 3Σd_c ≤ ΣG_c ≤ 3(6−2) + (2−u) = 14 − u.
- `scan.cpp`, Funktion `price`: Die Bitmaske `ok` ist der Blocktest. Die Zeilen entstehen nur, wenn ein transversales Bit möglich ist (`ok&1`). `seen` ist die Sichtbarkeit.
- `need` = 6 − n minus die Zahl der Relationen, die auf κ Stellen passen (9, 14, 17).
- `lo` = ⌈(m+3−G+3·max(gap, 2ρ_c))/2⌉.

Alles stimmt mit der Prosa überein.

**§3 [H], vollständig nachvollzogen.**
- *Form der Relationswörter:* Die Funktionen g: A∖0 → F₂ mit Σ g(P)P = 0 bilden den Hamming-Code [7,4]. Er ist der Orthogonalraum des Simplex-Codes und enthält die Konstante und die drei Koordinaten. Daraus folgt v_P = b + JP.
- *J injektiv:* Aus Jk = 0 folgen gleiche Werte an den drei Paaren {P, P+k}. Mit f(1) ≤ 1 sind sie null. Dann bliebe nur v_k ≠ 0 mit k⊗v_k = 0, Widerspruch. Also hat jedes Nichtnullwort höchstens eine Nullstelle.
- *Abbildung A*⊗R → Rechtskern:* Ein Element ist eine Abbildung T: A → R. Es verschwindet genau dann, wenn T(P) an P eine Nullstelle hat, für alle P.
- *Rang von T:* Rang eins verlangt vier Nullstellen eines Worts, Rang zwei je zwei Nullstellen der drei Bildwörter. Rang drei legt T durch die Nullstellenzuordnung fest.
- *Ergebnis:* Injektiv bei s ≤ 2, Kern höchstens eindimensional bei s = 3. Mit 3s − [s = 3] ≤ d_c + s folgt d_c ≥ 2, 4, 5.
- *Schranke:* ρ ≤ 2 folgt aus Σd ≤ 4.
- *Fall t = 0:* Σ_P P⊗P = 0 und Rang 6 > f(3) = 5. Das ist richtig.
- Den Blocktest für t ≠ 0 (`affine`) habe ich nur über den Lauf nachvollzogen („only zero shift“, 40/13/2).

**§4 [H].**
- *n = 4:* Der Code auf 14 Stellen hat Dimension genau zwei, denn drei Relationen brauchen 17 Stellen. Damit I = J und s = 0.
- Die 15 lokalen Dimensionen geben höchstens 30 Treffer, und 30 nur, wenn jede benutzte Gruppe Rang eins hat.
- Jede Gruppe sieht dann nur einen Spaltentyp τ. Die Stellen vom Typ τ summieren sich gruppenweise zu null und bilden eine Relation.
- Kommen alle drei Typen vor, sind das drei disjunkte Relationen, gegen Dimension zwei. Fehlt ein Typ, gibt es zwei disjunkte Wörter vom Gewicht ≥ 9, also 18 > 14 Stellen.
- *n = 5:* Der Neuner hat vier Zusätze in zwei Wörtern verschiedener Farben, also gleiche c₁- und c₂-Punkte und damit denselben Rahmen. Summenlesen gibt eine freie Zeile. Bei γ = 11 gibt es höchstens ein Wort und mindestens einen Zusatz. **trägt**

**§5 [H/N].**
- s ≤ 4 aus 27−s ≤ 2(16−s)−1, s ≥ 1 aus 9+s ≥ 10. **trägt**
- Bei s = 1 ist j = 14 mit J ⊂ G_in zahlenmäßig möglich, denn f(14) = 26 = β−1. Es fällt nur, weil der Slot dann allein auslesbar wäre (Einzelslottest, höchstens 3 < 6). Der Text sagt das mit „Sonst wäre ein Slot allein auslesbar“.
- `cores.rank` rechnet nur die Lage `POS`, nicht die Lage mit vertauschten letzten Farben. Die 21 Bilder des Zwölfers sind unter dieser Vertauschung abgeschlossen (`check.py`: True), und Slots und Kern sind invariant. Die zweite Lage ist also erfasst.
- `extras.py` legt die Werte 1, 2, 3 in die Wortfarbe und 4, 8, 16 in die zyklisch nächste Farbe. Die umgekehrte Zuordnung geht durch den Basiswechsel 4 ↦ 4+1, 8 ↦ 8+2, 16 ↦ 16+3 daraus hervor.
- Die Normalform im sechsdimensionalen Quotienten habe ich nicht unabhängig hergeleitet [Ü].

**§6 [H].** Die Bausteine einzeln:
- *Bilanz:* Aus I = J und s = 0 folgt d_c = dim(L_i ∩ L_j) und d_i+d_j ≤ ℓ_c, weil der Dreifachschnitt null ist. **trägt**
- *Nullwerte:* Reine Spalten geben f(P)·η(ℰ x) = 0. Inaktive geben f(p)·η(q⊗α) mit q⊗α = ℰ(y) ∈ U.
- *Injektivität:* Verschwindet die Matrix, so verschwindet η auf A⊗N, weil die Kontraktionen (f⊗id)ℰ(X) ganz N aufspannen.
- *Rang eins bei n = 6:* Zwei f im Linkskern geben (f⊗ξ)U = 0, also (id⊗ξ)U ⊆ Gerade. Die Inaktivrechten spannen X, also gibt es ein α mit ξ(α) = 1, und die Ebene ⟨p,q⟩ liegt im Bild. **trägt**
- *Formales Modell in `dual.py`:* Jede wirkliche Koordinate hat ihr Bitwort in `rows[r]` der eigenen Gruppe. Gruppenerzeuger gehen nach W_{c,r}, also ℰ(·) ∈ r⊗M; freie Erzeuger erhalten drei Koeffizienten. `rel` enthält nur Kombinationen, die unter jeder Spezialisierung σ null werden. `red` ist eine lineare Projektion mit Kern W. Damit liegt η∘(id⊗σ) im berechneten Zeilenraum, und das Maximum ohne Rang-eins-Matrix ist eine obere Schranke für dim D*. **trägt**
- *`separate`:* Eine formale Nullsumme an einem Punkt P geht unter σ nach null, wegen Injektivität auch in X. Wegen g = 0 (B₀ + B₁ + B₂ direkt) verschwindet jede Farbkomponente. Die Farbteilsummen gehören also zu Recht zu `rel`. Der Sichtbarkeitstest geht in die richtige Richtung: Formale Zugehörigkeit zieht wirkliche Zugehörigkeit nach sich. **trägt**
- *Gewicht der Schritte, [N] mit eigenen Mutanten:*
  - Ohne Rang-eins-Ausschluss fallen bei m = 13 nur 1 statt 16 Zeilen, bei m = 14 16 statt 24.
  - Ohne `separate` fällt bei m = 15 keine der 29 Zeilen.
  - Die beiden von Hand nachvollzogenen Schritte tragen also fast die ganze Kürzung.
- *Präzisierung 1:* (3) braucht dim₂ N ≥ 5, und das kommt aus dim_F M = 4 und F-Rang ≥ 10 (Astra: ≥ 11). GF zitiert dafür Satz K §1 und x.3 IV §1 für 15.3. Für die Zeilen bei m = 13 und 14 (16 und 24 Ausschlüsse) müssen diese Daten auch in den Profilen 13.3 und 14.3 mit θ = 2 gelten. Der Bericht nennt als Vorbehalt nur, dass die Karte aus der Auswertung kommen muss.
- *Präzisierung 2:* Bei u = 1 wählt `run` die zweite Referenz neu unter den Ω. Dass das nur ein Basiswechsel der Klassenrechnung ist, übernehme ich aus SV §5 [Ü].

**§7 [N/H].**
- Vor dem dualen Test stehen 234 Vertreter; die Zahlen je Zeile stimmen mit dem Lauf überein.
- Nach dem Test bleiben 5+1 bei m = 13, 25+2 bei m = 14 und 91+17+1+19+1+3 = 132 bei m = 15.
- Die Anschlussaufgabe: (L₀,0)+(0,L₁)+diag L₂ ist direkt, weil L₀∩L₁∩L₂ = 0. Also dim X = 2κ − (m−6) = m bei κ = m−3. **trägt**

**§9 [H/N].**
- *Linearität:* (p+sq)×G(x+sy) = (1+s)·p×Gx + (s+s²)·q×Gy + s·(p+q)×G(x+y). Die Bedingung ist also linear im Pfad, und ein reiner Pfad verlangt Gz ∈ KP.
- *n ≤ t−2:* Zwei binäre Rang-eins-Matrizen spannen über K nur Matrizen vom Rang ≤ 2. Nichtnull-Transporter haben Rang drei (Verdrehung §2), also schneidet M diesen Raum nur in null.
- *3n−1 ≤ k:* Aus ρ = 3n − k_H ≤ 1 (Verdrehung §1 [Ü]) und k_H ≤ k.
- *Tafel:* Die Spalte „n höchstens“ = min(t−2, ⌊(k+1)/3⌋) stimmt für alle neun Fenster.
- *h:* `frozen.py` schlüsselt Rang-eins-Matrizen nach dem Punkt. Ohne diesen Schlüssel ergibt sich dieselbe Zahl (`check.py`, Zusicherung). **trägt**

**§9.1 [H/N].**
- n+h−t = 1 gilt genau in den fünf genannten Paaren, in den übrigen Paaren ist es 0.
- s⁹+s+1 gibt einen Körper (eigene Prüfung).
- Die Einträge haben Grad ≤ 2, also die 4×4-Minoren Grad ≤ 8 < 9. Die Ränge über GF(512) sind daher die über F₂(s).
- Die Bahnen summieren sich zu 4+24+1+8+8+4+4+24+24+6+12+48 = 167, und `projected.orbits` sichert die disjunkte Zerlegung zu.
- Der Schluss von „Schnitt ≤ 10 bei Rang ≤ 2“ auf „Rang drei, also genau eine Dimension“ ist richtig.
- Nicht eigens hergeleitet sind „bei f(p) = 1 nur Nullblock“ und die Ergänzung bei h = 3 (Einzelprodukte mit rechter Zusatzrichtung, λ₄ = 0 als Gleichung). Beides ist plausibel und fließt in den Lauf ein, ich habe es aber nicht unabhängig nachvollzogen.

## Was die Lean-Form der 70 verkürzt, was nur m = 15 betrifft

**Verkürzt die 70** (m = 14 und die Fälle 12, 13 derselben Induktion), jeweils nur unter den Voraussetzungen aus AK §3: θ = 2, skalare Karte mit zwei verschiedenen Nichtnullformen, g = 0. Die Reduktion dorthin bleibt Arbeit, wie in #2260.
1. **SV §§2–4:** κ₀ = m−3, ρ′ = 0, mit Inaktivrelation, u ≤ 1. Das ist ein weiterer Teil von B40/B41 neben AKs κ₀ = m−2.
2. **SV §5:** u = 2 bei allen κ₀, ein Teil von B39. Mit GF §3 statt OBU/E44 entfällt dort die Voraussetzung k ≤ 4.
3. **GF §3:** der Punktpreis als breitenunabhängiges Lemma, nur aus f(1) ≤ 1.
4. **GF §6 bei m = 12, 13, 14:** Der offene Fall aus SV §6 (κ₀ = m−3 ohne Relation, u ≤ 1) schrumpft auf 0, 6 und 27 Registerzeilen. Er ist damit **nicht geschlossen**. Die 33 Zeilen brauchen die Anschlussaufgabe aus §7. Die Kürzung steht zudem unter Präzisierung 1 zu §6.

**Weiter offen für die 70:**
- u ≤ 1 mit κ₀ ≤ m−4. Nach (2) bleiben bei m = 13 18 Auswahlen, bei m = 14 195 (eigener Lauf von `scan.cpp` für alle n bei m ≤ 14).
- u ≤ 1 mit ρ′ > 0 bei κ₀ = m−3 und kleiner. Siehe Teil 2, Punkt 1.
- die ungesättigten Teile von B40/B41.

**Nur m = 15:**
- die Karte in §1;
- die Ausschlüsse von ρ > 0, n = 4, n = 5 und der Inaktivrelation bei κ = 12 (§§3–5, in dieser Form mit m = 15 gerechnet);
- die 132 Restzeilen;
- die Fenster in §§9–10, obere Seite.

## Teil 2: Was sich ergibt (vermutet)

1. **[V] Punktrelationen bei der 70.** Ich habe `scan.cpp` auch bei m = 12, 13, 14 für alle n und u laufen lassen und dabei ρ ≥ 1 erzwungen. Mit (2) und dem Preis aus GF §3 bleibt dann bei m = 14 nichts, bei m = 13 eine Auswahl (u = 0, n = 5), bei m = 12 nichts ([N], `check.py`). Vermutlich schließt damit ein Lean-Lemma (der Preis) mit einer endlichen Zählung den Zweig ρ′ > 0 dieser Lage für die 70 und ersetzt dort E44. Nächste Frage: Fällt die eine Auswahl bei 13 am Blocktest aus §3?
2. **[V] Kleinere κ₀ bei der 70.** Bei κ₀ ≤ m−4 und u ≤ 1 bleiben nach (2) 18 bzw. 195 Auswahlen. Der duale Test aus §6 gilt dort bei d = (0,0,0) ebenfalls: Ohne den Rang-eins-Ausschluss braucht er weder I = J noch n = 6. Bei m = 14 verlangt (3) dim D* ≥ 1. Ein Lauf von `register.py` und `dual.py` auf diesen Zeilen wäre billig und könnte den offenen Teil von SV §6 weiter verkleinern.
3. **[V] Ein formales Lemma für drei Tests.** Drei Stellen benutzen denselben Schluss: `core_rank` (AK §5), `cores.rank` (GF §5) und `dual.limit` (GF §6). Aus den zulässigen Bitwörtern je Gruppe wird ein formaler Raum gebaut, und jede wirkliche Belegung ist ein Bild davon. In Lean könnte das ein einziger Satz über Quotienten freier Räume sein, gefolgt von drei endlichen Zertifikaten. Das dürfte den Lean-Aufwand für die Register stärker senken als jede einzelne Zählung.

## Gelesen, Verbrauch

**Gelesen:**
- `CLAUDE.md`, der Auftrag;
- die Gliederung von `PROTOKOLL.md` (Überschriften). `STATUS.md` und `LOG.md` habe ich nicht gelesen; der Auftrag liegt außerhalb der Stufen.
- SV und GF ganz, mit allen Programmen in beiden Ordnern. `lift.py` und `lift.cpp` habe ich nur überflogen.
- AK §§3–5 und meine Gegenlesung #2260;
- LB ganz;
- aus `astra-verdrehung.md` §§1–2, aus `opus-satz-k-d-allgemein.md` §1, aus `chatgpt-f2-x-drei-vier.md` die Kopfzeilen (Textsuche);
- die beiden Lauf-Dateien des Begleitchats (Kopf und Ende).

Nicht gelesen habe ich D3 §2, OBU, die Architektur-JSON (nur über `tree.py`) und die Quellen hinter ℰ bei m = 13, 14. In `versuche/` liegt zu diesem Gegenstand nichts.

**Verbrauch:** Die Rechenblöcke waren die beiden Läufe von Astra (10 s und 46 s) und mein Lauf (rund 65 s einschließlich beider). Keine Subagenten, keine Fremdmodelle, kein Lean-Lauf. Ins Projektgedächtnis habe ich nichts geschrieben.
