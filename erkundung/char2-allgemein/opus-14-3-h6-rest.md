Außerhalb der Stufen, ungeprüft, kein Status.

# H6 bei θ ≥ 2 im Profil 14.3: Fehlerkorrektur, binärer Rest, skalarer Filter des nichtbinären Teils

Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-rest.md`. Programme: Ordner `erkundung/char2-allgemein/opus-14-3-h6-rest/`. Der Ordner `opus-14-3-h6-ungesaettigt/` ist unverändert.

Kennzeichnung: **[H]** hergeleitet, **[Ü]** übernommen (mit Quelle), **[N]** nachgerechnet (mit Programm), **[V]** vermutet. Eingänge sind (IH₁₄) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

Kurznamen der Quellen (alle unter `erkundung/char2-allgemein/`):

- OUG = `opus-14-3-h6-ungesaettigt.md` (B″, Inzidenztafeln, Restregister von 33 Zeilen)
- OTZ = `opus-14-3-h6-theta-zwei.md` (Zeilengenerator, binärer Filter, Modi 0 bis 3)
- H6 = `chatgpt-14-3-h6.md`
- TZB = `chatgpt-14-3-theta-zwei-binaer.md` (Satz L, K-Schnitt)
- H5U = `chatgpt-14-3-h5-ungesaettigt.md` (Slotcode, skalarer Filter, (D2), (D3))
- OGH5 = `opus-gegenlesung-h5-kette.md` (P1, P2, P6)
- AGH6 = `antigravity-gegenlesung-h6-ungesaettigt.md` (die beiden Programmfehler)

## 1. Ergebnis

| Teil | Ergebnis | Art |
|---|---|---|
| 1. Fehler in `core.hpp` | Beide Fehler behoben. Die korrigierte Suche liefert auf den 312 Zeilen mit θ ≤ 3 dieselbe Ergebnisdatei wie OUG, Byte für Byte. Die Ausschlüsse von OUG und OTZ bleiben bestehen. | [H] und [N] |
| 2. Binärer Rest, 33 Zeilen | **Alle 33 ausgeschlossen** (24 bei θ = 3, 9 bei θ = 4). Neuer Eingang ist Lemma R (§3): Es leitet die starke Form der Vermutung zu (R1′) her. Mit Lemma R fallen alle 321 binären Restzeilen von OTZ in einem Lauf. | [H] und [N] |
| 3. Nichtbinärer Teil | **Kein Ausschluss.** Der skalare Filter von H6 auf Breite eins ist auf Typebene bestimmt (§4). Einzelslotwörter fallen nur bei u = 0 mit beiden Y am selben Punkt (dort ω = 3). Sonst sind sie überall oder fast überall zulässig. Sättigung, Slotcode und Farbpreis scheitern an fehlenden Eingängen (§4.4). | [H], [N], [V] |

Damit ist der **binäre Teil von H6 bei θ ≥ 2 ausgeschlossen**, unter den Eingängen von OTZ, OUG und Lemma R. Der nichtbinäre Teil bleibt ganz offen. Seine Hängestelle steht in §4.4, das Restregister in §5.

## 2. Teil 1: die beiden Fehler und ihre Folgen

### 2.1 Die Fehler

**[Ü]** (AGH6.) Zwei Fehler in `opus-14-3-h6-ungesaettigt/src/core.hpp`:

1. In `models()`, Z. 111, fehlt bei der Dominanzreduktion die Bedingung, dass ein Modell mit `full = true` kein Modell mit `full = false` verdrängen darf. Volle Modelle haben die engere Kappe dim D_c − 11, billige die weitere Kappe dim D_c − 6. Ein billiges Obermodell darf also nicht wegfallen, nur weil ein volles Untermodell existiert.
2. Der Schlüssel des Zwischenspeichers `b2cache` enthält die `full`-Merker nicht. Diese steuern aber die Kappen in `b2feasible`.

**[H]** Korrektur in `opus-14-3-h6-rest/src/core.hpp`:

- Z. 111 bekommt `if(b.full&&!a.full)continue;`.
- Der Schlüssel enthält `array<bool,3>{a[0]->full,a[1]->full,a[2]->full}`.
- Der Kommentar zur alten Schranke `eps + 6 gamma_c` ist durch die tatsächlich benutzte Schranke ersetzt (Tafeln bei ε ≤ 4, Zählschranke bei ε = 5).

### 2.2 Die früheren Ausschlüsse bleiben

**[H]** Warum die Ausschlüsse von OTZ bestehen bleiben:

1. OTZ benutzt dieselbe Funktion `models()` mit demselben Fehler.
2. Die korrigierte Modellliste ist eine Obermenge der fehlerhaften. Jedes zusätzliche Modell enthält ein echtes Untermodell aus der alten Liste, nämlich das volle Untermodell, das es fälschlich verdrängt hatte.
3. Die gemeinsamen Bedingungen von OTZ (Labelklassen, K-Schnitt, Kappen) sind unter Teilgraphen monoton. Was ein Obermodell erfüllt, erfüllt auch das Untermodell, mit gleicher oder engerer Kappe. Damit ändert die Obermenge an der Annahme durch OTZ nichts.
4. OUG nimmt ein Tripel nur unter strengeren Bedingungen an als OTZ:
   - Ein ungesättigtes Tripel braucht `b2feasible`.
   - Bei Sättigung wird `wdim` verlangt statt jedes K-Ω.
   - Bei Σu_c = 24 gilt min_c 2(u_c + s_max) ≤ 16 von selbst.
5. Jeder Ausschluss von OTZ bleibt also ein Ausschluss.

Für OUG selbst prüft die Neuberechnung beide Fehler zugleich.

**[N]** (`run.sh`, Schritt 1.) Die korrigierte Suche ohne Lemma R auf den 312 Zeilen mit θ ≤ 3 des OTZ-Registers liefert:

- `build/result.txt` mit SHA-256 `74825ca7…7850f`, gleich `ref/sha256-result.txt` von OUG;
- die Überlebendenliste gleich `ref/survivors.txt` (24 Zeilen bei θ = 3);
- das Teilregister gleich `ref/register.txt`.

Die beiden Fehler haben das Ergebnis von OUG also nicht verändert. Eine erste Rechnung mit dem nur fehlerbereinigten Programm, ohne die Beschleunigungen aus §2.3, gab denselben Hash (vier Prozesse, 8 min 11 s).

### 2.3 Beschleunigungen

Die Suche bei θ = 4 brauchte mit dem nur fehlerbereinigten Programm mehr als einen Rechenblock. `src/core.hpp` hat deshalb drei Beschleunigungen, die das Ergebnis nicht ändern:

1. **Symmetrie [H].** Der Schlüssel des Zwischenspeichers ist die kanonische Form des Graphtripels unter GL₃(F₂) × GL(K) (1008 Abbildungen, simultan auf A ⊗ K in allen drei Farben).
   - `b2feasible` hängt vom Tripel nur über Größen ab, die unter dieser Gruppe gleich bleiben: Ränge, Klassen nach Labels (Labels werden nicht bewegt), Geraden von A für f₁, Direktheit reiner K-Spannen, `wdim` und die Schranke B″.
   - Die Kontextgrößen (D, Modi, Budget, |Ω|, Klassenkarte, `full`-Merker) stehen unverändert im Schlüssel.
   - Die Erweiterungen laufen über alle Vektoren von A ⊗ K und sind damit gleichverteilt unter der Gruppe.
2. **Memo [H].** Innerhalb eines Aufrufs von `b2feasible` werden gescheiterte Zwischenzustände (drei Graphen, Restzahl der Erweiterungen) gespeichert. Der Rest der Suche hängt bei festem Kontext nur davon ab.
3. **Frühes Verwerfen [H].** Die K-Schnitt-Bedingungen (f₁ ≤ 1, f₂ ≤ 3, direkte reine K-Spannen) gehen auf Teilgraphen über. Ein Zwischenzustand, der sie verletzt, lässt sich durch weitere Erweiterungen nicht mehr reparieren.

**[N]** Mit diesen Änderungen gibt der Lauf aus §2.2 denselben Hash. Er braucht 31 s auf vier Prozessen statt 8 min.

**[N]** Gegenrechnung für θ = 4: Das nur fehlerbereinigte Programm ohne die drei Beschleunigungen schließt die θ = 4-Zeile 37276 mit Lemma R ebenfalls aus, mit derselben Ausgabezeile (§8). Für die anderen acht θ = 4-Zeilen gibt es diese Gegenrechnung nicht. Dort stützt sich der Ausschluss auf das beschleunigte Programm und auf die Gleichheit der Hashes in §2.2.

## 3. Teil 2: die 33 binären Zeilen

### 3.1 Lage

**[Ü]** (OUG §§1, 5.) Binär bleiben 33 Zeilen: 24 bei θ = 3 und 9 bei θ = 4.

- Jede Zeile liegt in der Klasse (R1′): eine volle reine Relation in der Farbe mit (β_c, w_c) = (11, 9) und dim D_c = 13.
- Die Suche nimmt sie nur in Modus 3 an. Dort sind alle Labelrelationen erlaubt, bei Kappe κ_c ≤ dim D_c − 11.
- Modus 1 (nur billige Labelrelationen, gleiche Kappe) schließt die 24 Zeilen bei θ = 3 aus. Das war bisher nur bedingt durch die Vermutung zu (R1′).

### 3.2 Lemma R

**[Ü]** Begriffe aus H6 §2, TZB und OTZ §3:

- Binärer Zweig (r_σ = 0): ℰ: X → A ⊗ M ist binär und surjektiv, M = F₂⁴, K = ker ℰ, dim K = 2.
- U_c = (id ⊗ ℰ)(D_c) ⊂ S ⊗ M mit dim S = 6. Es gilt u_c = dim U_c = dim D_c − κ_c.
- M_{c,p} sind die Punktkoeffizienten von U_c. Es gilt s_c = dim ⋂_p M_{c,p}.
- Eine volle Relation (rein oder Labelvergleich) mit Richtung a ≠ 0 erzeugt S ⊗ ⟨a⟩ in U_c. Dann liegt a in jedem M_{c,p}, und u_c ≥ 11 (H6 §2 nach E §2).
- Die Labelrelationen R_L einer Farbe tragen die lineare Richtungsabbildung α: R_L → M. Eine Relation mit α(r) = 0 ist billig: Sie braucht K-Vertreter J_p, und ihr K-Graph ist der des Satzes L.

**[Ü]** (Normalenungleichung (N), opus-14-3-kappa §4.1, wie in OUG §2 benutzt.)

    12 ≤ 2u_c − 9s_c.

**Lemma R [H].** Im binären Zweig trage eine Farbe c eine volle reine Punktrelation mit Richtung a, und es gelte dim D_c ≤ 14. Dann gilt:

1. α(R_L) ⊂ ⟨a⟩.
2. Nach einer Verschiebung um Vielfache der reinen Relation sind alle Labelrelationen der Farbe c billig, mit unverändertem Labelmuster.
3. Für die Suche genügt in dieser Farbe der Modus 1: nur billige Relationen (Funktional h = 0 in Satz L) und Kappe κ_c ≤ dim D_c − 11.

*Beweis.*

(1) Angenommen, es gibt r ∈ R_L mit a′ = α(r) ∉ ⟨a⟩. Dann ist a′ ≠ 0, und r ist ein voller Labelvergleich mit Richtung a′. Er erzeugt S ⊗ ⟨a′⟩ in U_c. Also liegen a und a′ in jedem M_{c,p}, und s_c ≥ 2. Aus (N) folgt 12 ≤ 2u_c − 18, also u_c ≥ 15. Aber u_c ≤ dim D_c ≤ 14. Das ist ein Widerspruch.

(2) Nach (1) ist α = φ·a mit einer Linearform φ: R_L → F₂. Sei ρ̃ die volle reine Relation, mit α(ρ̃) = a. Ersetze jede Labelrelation r durch r′ = r + φ(r)·ρ̃.

- Dann gilt α(r′) = 0.
- Der Zusatz φ(r)·ρ̃ besteht aus reinen Gruppenwerten. Er ändert also nur reine Anteile, nicht die Labelanteile und nicht die K-Vertreter modulo reiner Werte.
- Damit hat r′ dasselbe Labelmuster wie r und liegt in demselben Relationsraum R, den `models()` aus der Labelmaske bildet.
- Alle Labelrelationen sind nun billig, also h = 0.

(3) u_c ≥ 11 wegen der reinen Relation. Also gilt κ_c = dim D_c − u_c ≤ dim D_c − 11. Modus 1 zählt genau die Modelle mit h = 0 und dieser Kappe auf. ∎

**[H] Abgleich mit den Quellen.**

- H6 §2 schließt den vollen Vergleich mit anderem a nur bei dim D_c ≤ 12 aus („u > 12“).
- Die Normalenungleichung (N) mit s_c ≥ 2 trägt dieses Argument bis dim D_c ≤ 14.
- Den vollen Vergleich mit gleichem a („κ ≥ 2“) braucht Lemma R nicht als eigenen Fall: Er wird durch die Verschiebung in (2) billig, und Modus 1 erfasst seinen K-Graphen.

**Prüfhinweis.** Die tragende Stelle ist Schritt (2): Die Verschiebung um ρ̃ ändert den K-Graphen des Satzes L nicht. Sie verlangt, dass die volle reine Relation in derselben Farbe als Relation zwischen reinen Gruppenwerten vorliegt. So ist sie in OTZ §3 („ρ = 1 in Farbe c“) eingeführt. Fehlt diese Lesart, so fällt Teil 2 auf den Stand von OUG zurück. Auf Teil 1 und auf §4 hat das keinen Einfluss.

### 3.3 Ergebnisse

**[N]** (`run.sh`, Schritt 2; Umgebungsvariable `R1STRICT`, die jede Farbe mit voller reiner Relation und dim D_c ≤ 14 in Modus 1 rechnet.)

| Zeilen | Lauf | Ergebnis |
|---|---|---|
| 24 bei θ = 3 (OUG-Rest) | Lemma R | alle 24 ausgeschlossen |
| 9 bei θ = 4 (Kennungen 31159, 31250, 31341, 32764, 32845, 32926, 37214, 37245, 37276) | Lemma R | alle 9 ausgeschlossen |
| alle 321 Restzeilen von OTZ (θ = 2, 3, 4) | Lemma R | alle 321 ausgeschlossen, SHA-256 von `build/strict.txt` gleich `ref/sha256-strict.txt` |

Die neun θ = 4-Zeilen brauchten mit vier Prozessen zusammen 600 s Wandzeit. Die 312 Zeilen mit θ ≤ 3 brauchten 28 s.

**[H]** Handrechnung zu θ = 4, nur zur Lesart, nicht als Ersatz der Suche:

- Bei |Ω| = 19 und ρ = 1 ist N_act = 5. Das verlangt Klasse-1-Vergleiche in beiden Farben mit dim D_c = 9, also κ₀, κ₁ ≥ 2.
- Bei κ = (2, 2, 0) gibt e = 0 den Defekt d = 0 (f₁). Eine Erweiterung ist also nötig.
- Bei κ = (2, 2, 1) und ε = 2 braucht B″ einen Defekt d ≥ 2. Jedes W_{p,q} hat aber Dimension höchstens eins, wenn κ₂ = 1.
- Die Suche bestätigt, dass keine Erweiterung alle Bedingungen erfüllt.

**Folgerung [H].**

- Zusammen mit OTZ §4.1 (binärer Filter) und OUG §5 (θ = 2 und (R0), (R1) bei θ = 3) ist der binäre Teil von H6 bei θ ≥ 2 ausgeschlossen, für alle drei Tupel (0,1,1), (1,1,1), (2,1,1).
- Eingänge: OTZ (Zeilengenerator, Varianten ρ, Satz L über TZB), OUG (B″ mit Inzidenztafeln), (N) und Lemma R.

## 4. Teil 3: der nichtbinäre Teil

### 4.1 Was übertragbar ist und was nicht

**[Ü]** (OGH5, P6 und Abschnitt „Übertrag“.)

- Slotcode, (D2) und (D3) aus H5U hängen nur an vier Bedingungen: (i) W = X, (ii) Punktdirektheit, (iii) inaktive Endpunkte in den reinen Gruppen mit demselben ν, (iv) Satz D.
- Profilabhängig sind der skalare Filter auf Breite eins, die Y-Struktur und die Klassenformel (S1).
- Die Punktdirektheit braucht P1: β_c − w_c ≤ 1 in jeder Farbe, eine Eigenschaft der Eingangsregister.
- Die Ausrichtung P2 ist unter P1 und k ≤ 3 hergeleitet.

**[Ü]** (FTZ nach OTZ §2.) Im nichtbinären Teil (r_σ ≥ 1) ist ℰ nicht binär. Die Ausrichtung aller Produkte, wie sie K(C) im binären Teil liefert, ist dort nicht gegeben. Nach Satz M (FTZ, OTZ §5) muss jeder Ausschluss die Länge m = 14 benutzen.

**[H]** Für H6 gilt β − m = 25 − 14 = 11 statt 10 in H5. In den Formeln von H5U tritt 11 an die Stelle von 10:

    dim R_* = 11 − t,   δ = 11 − g   (D2).

### 4.2 Der skalare Filter auf Typebene

Für den nichtbinären Teil von H6 gibt es kein Schlüsselregister wie das Sättigungsregister von H5. Der Filter lässt sich daher nur auf Typebene bestimmen: je Labeltyp K = (K₀, K₁, K₂) aus `gen.types` und je Lage der Y.

**[H] Modell** (die großzügigste Produktspanne, nach H5U §2.1):

1. Ein Wort w ∈ R_*^⊥ projiziert auf Breite eins. Dabei verschwinden die Inaktivwerte und die beobachteten reinen Pfade. Sichtbar bleiben die Slots im Träger von w als Farb-Punkt-Werte (H5U §2).
2. Ein Produkt mit Labelklasse d ∈ F₂² hat den Wert ν(d) + σ:
   - ν(d) = d₁ν(1) + d₂ν(2) kommt von den beiden Referenzen;
   - σ liegt im Spann der sichtbaren Slots.
   Werte sind Tripel (pₓ, q_y, (p+q)(x+y)) ∈ A³.
3. Eine Y-Referenz mit Nullfarbe c₀ an Punkt P hat einen Wert Π(p, q, x, y) mit Farbkomponente c₀ gleich null.
4. Eine Nicht-Y-Referenz (u ≥ 1, wirkliche Ω-Referenz) durchläuft alle Π(p, q, x, y) mit p ≠ q.
5. Für d ∈ K_c liegt die Farbkomponente c von ν(d) im Spann der Slotpunkte der Farbe c.
6. Brent-Test: Der Spann aller Rang-eins-Urbilder der zulässigen Werte muss die drei τ-Ziele [0, t, t, 0], t = 1, 2, 4, enthalten.

Der Test ist notwendig, nicht hinreichend. Ein positiver Ausgang ist keine Faktorliste.

**[V]** Ob Punkt 2 auf H6 übertragbar ist, ist offen. Es geht um die Labelkorrektur über die u Ω-Referenzen und die π′ − u Y-Referenzen (H6 §1, Klassenformel mit Referenzbits). H5U leitet diesen Punkt für die H5-Paketgeometrie her. Für H6 fehlt diese Herleitung, unter anderem wegen P1 und P2.

**[N]** (`src/scalar_h6.py`, Tafel `ref/scalar.txt`, 67 Zeilen: alle beschrifteten Typen und Y-Lagen.)

| u | Y-Lage | Typen | zulässige Einzelslots | Punkte der Einzelslots | zulässige Zweier | ω |
|---|---|---|---:|---|---:|---:|
| 0 | beide Y am selben Punkt | 9 | **0** | – | 108 | **3** |
| 0 | Y an verschiedenen Punkten P, R | 9 | 12 | die vier Punkte außerhalb ⟨P, R⟩, je Farbe | 174 | 13 |
| 1 | eine Y an P | 18 | 18 | alle Punkte ≠ P, je Farbe | 207 | 19 |
| 2 | keine Y | 31 | 21 | alle | 210 | 21 |

Auf dieser Ebene hängt der Filter nur von u und der Y-Lage ab, nicht vom Labeltyp K.

### 4.3 Folgerungen aus dem Filter

**[H]**

- **u = 0, beide Y am selben Punkt.**
  - Kein Einzelslotwort ist zulässig, wie in H5.
  - Unter den Voraussetzungen (i) bis (iv) aus §4.1 hat jede Spalte der Relationsmatrix von R_* einen Eintrag ungleich null. Der Zweiergraph ist schleifenfrei (OGH5, P6).
  - Es gilt s_* ≤ (2^{dim R_*} − 1)·3 mit dim R_* = 11 − t.
  - Ohne eine Schranke für t ist das keine Einschränkung.
- **u = 0 mit verschiedenen Y-Punkten, u = 1 und u = 2.** Einzelslotwörter sind zulässig. Die Cliquenschranke des Slotcodes greift nicht, und dim R_* bleibt unbeschränkt bis 11.

**[V]** (Übertrag OGH5, Abschnitt „Übertrag“.) Liefert Sättigung g = β − m = 11, so folgt in der Lage „u = 0, beide Y am selben Punkt“ sofort G_in = G. Dann ließe sich die Rechnung aus H5U §5 übernehmen. Das setzt aber P1 und P2 voraus.

### 4.4 Hängestelle: Sättigung, Slotcode, Farbpreis

Drei Ansätze am skalaren Filter, ohne Ausschluss:

1. **Universeller Einzelslottest** ohne Typdaten: Alle (ν(1), ν(2)) ∈ (A³)² sind erlaubt. Ergebnis **[N]**: 1368 von 262144 Paaren lassen in jeder Slotfarbe einen Einzelslot zu.
2. **Mit Labeltyp** (Bedingung 5 aus §4.2), ohne Y-Struktur. Ergebnis **[N]**: in jedem der neun Typen zulässige Einzelslots in jeder Farbe, zum Beispiel 408/408/768 bei δ = (2, 2, 0) und 1368 in jeder Farbe bei δ = (2, 2, 2).
3. **Mit Y-Nullfarben, Y-Lage und Zweiergraph** (§4.2). Ergebnis: Nur die Lage „u = 0, gleicher Y-Punkt“ verbietet Einzelslots.

**Hängestelle [H].** Für einen Ausschluss fehlen drei Eingänge:

1. **Sättigungsregister.** Es gibt kein Schlüsselregister des nichtbinären H6 mit tatsächlichen Labelmasken und Schlüsselwerten, wie es H5U aus dem H5-Sättigungsbericht übernimmt. Ohne dieses Register sind t (für dim R_* = 11 − t) und g (für δ = 11 − g in (D2)) unbekannt. Weder die Cliquenschranke noch der Farbpreis lassen sich auswerten.
2. **P1 und P2.**
   - P1 (β_c − w_c ≤ 1) ist eine Registereigenschaft. Im binären H6 kommen Farben mit Lücke zwei vor: Alle 24 θ = 3-Zeilen haben eine Farbe mit (β_c, w_c) = (11, 9).
   - Für den nichtbinären Teil gibt es kein Register, an dem P1 festzustellen wäre.
   - Die Ausrichtung (P2) liefert im binären Teil K(C). Im nichtbinären Teil fehlt sie.
   - Damit fehlen die Punktdirektheit (ii) und der Eingang (iii) für Slotcode, (D2) und (D3).
3. **Länge.** Der skalare Filter benutzt die τ-Ziele, aber keine Rangschranke der projizierten Multiplikation. Nach Satz M kann er allein nicht ausschließen. Das passt zum Befund: Nur die Lage mit gleichem Y-Punkt ist überhaupt eingeschränkt.

Abgelegt in `versuche/V-OH6R-h6-rest-nichtbinaer.md`.

## 5. Restregister

**Binär, θ ≥ 2:** leer **[N]**, unter den Eingängen von §3.3.

**Nichtbinär, θ ≥ 2:** alle neun Labeltypen der drei Tupel (0,1,1), (1,1,1), (2,1,1), jeweils ganz. Genaue Lage:

| Lage | skalarer Filter | was fehlt |
|---|---|---|
| u = 0, beide Y am selben Punkt (θ = 2, neun beschriftete Typen) | kein Einzelslot, ω = 3 | t, also dim R_* = 11 − t; P1, P2 für die Slotcode-Grundlage |
| u = 0, Y an verschiedenen Punkten (θ = 2) | Einzelslots an den vier Punkten außerhalb der Y-Ebene, ω = 13 | Schranke für Einzelslots aus anderer Quelle; Sättigungsregister |
| u = 1, eine Y (θ = 2, 3) | Einzelslots an allen Punkten außer dem Y-Punkt, ω = 19 | ebenso |
| u = 2, keine Y (θ = 2, 3, 4) | alle Einzelslots, ω = 21 | ebenso |

## 6. Programme und Lauf

### 6.1 Ordner `opus-14-3-h6-rest/`

Kopie von `opus-14-3-h6-ungesaettigt/` mit diesen Änderungen:

- `src/core.hpp`: die beiden Korrekturen (§2.1) und die drei Beschleunigungen (§2.3).
- `src/search.cpp`: nur der Kommentar zu `R1STRICT`.
- `src/scalar_h6.py` (neu): der skalare Filter (§4.2). Die Option `--drop-tau4` lässt das Ziel t = 4 weg und dient als verfälschte Gegenprobe.
- `ref/sha256-strict.txt`, `ref/scalar.txt` (neu).
- `run.sh` und `README.md` neu geschrieben.

### 6.2 `run.sh`

POSIX-Shell, Exit-Code 0 nur, wenn alle Prüfschritte bestehen. Kein pip, `PIP_TARGET` und `PYTHONPATH` werden gelöscht, Python mit `-I`. Ablauf:

1. Zeilen aus `gen.py`, Hash gleich OTZ.
2. Korrigierte Suche ohne Lemma R auf den 312 Zeilen mit θ ≤ 3: Hash, Überlebendenliste und Teilregister gleich OUG.
3. Mit Lemma R auf allen 321 Zeilen: alle ausgeschlossen, die 9 θ = 4-Zeilen eingeschlossen, Hash gleich `ref/sha256-strict.txt`.
4. Skalarer Filter, Tafel gleich `ref/scalar.txt`, kein Einzelslot in der Lage Y11.
5. Verfälschte Gegenproben, jede muss erkannt werden:
   - (a) „Lemma R allein schließt die 24 θ = 3-Zeilen aus, ohne B″“: Lauf mit `R1STRICT` und der alten Annahme ungesättigter Zeugen. Erkannt, alle 24 überleben.
   - (b) „Der Filter braucht nur t = 1, 2“: `--drop-tau4` ändert die Tafel und lässt bei Y11 Einzelslots zu.
   - (c) „Die 24 θ = 3-Zeilen fallen ohne Lemma R“: Schritt 2 lässt 24 überleben.
6. Mit `FULL=1` zusätzlich die Tafeln, Geraden und Elementtypen von OUG (etwa fünf Minuten mehr).

### 6.3 Läufe

**[N]** Vollständiger Lauf von `run.sh` mit `taskset -c 0,1` (zwei Kerne): Exit-Code und Wandzeit stehen in §8.

**[N]** Gegenrechnung ohne Beschleunigungen: das Programm aus `opus-14-3-h6-ungesaettigt/src/` mit nur den beiden Korrekturen aus §2.1, Zeile 37276, `R1STRICT`, ein Kern. Ausgang in §8.

## 7. Abbruchregel

- **Teil 1:** abgeschlossen.
- **Teil 2:** abgeschlossen.
  - Erster Ansatz: Beschleunigung durch ein Memo gescheiterter Zustände. Es gab keinen Gewinn, das Memo traf nie.
  - Zweiter Ansatz: frühes Verwerfen über den K-Schnitt. Geringer Gewinn.
  - Dritter Ansatz: Symmetrie im Schlüssel des Zwischenspeichers. Etwa neunmal weniger Fehlzugriffe, und der Lauf bei θ = 4 passte in einen Rechenblock.
- **Teil 3:** drei Ansätze am skalaren Filter (§4.4). Der Filter ist bestimmt. Sättigung, Slotcode und Farbpreis ließen sich mangels Eingängen nicht ansetzen. Hängestelle und Ablage in §4.4.

## 8. Offenlegung und Verbrauch

**Gelesen:**

- `CLAUDE.md`, `PROTOKOLL.md`, `STATUS.md` (Kopf), `LOG.md` (Ende)
- der Auftrag
- OUG samt Ordner, AGH6, OTZ, H6, TZB, H5U samt `src/scalar.py`, OGH5
- `opus-14-3-normalen.md` §§0–2.3
- `versuche/V-OH6UG-h6-ungesaettigt.md`, `versuche/V-OH6TZ-h6-theta-zwei.md`

(N) ist über OUG übernommen. `opus-14-3-kappa.md` habe ich nicht selbst neu gelesen.

**Projektgedächtnis:** Mir wurde nichts aus einem Projektgedächtnis eingeblendet. Ich habe nichts hineingeschrieben.

**Verbrauch:**

- keine Subagenten, keine Fremdmodelle;
- Rechenblöcke jeweils unter 30 Minuten;
- längster Einzellauf: θ = 4 mit Lemma R, 600 s auf vier Prozessen.

**Lauf von `run.sh` [N]:** `taskset -c 0,1 sh run.sh` (zwei Kerne), alle Prüfschritte bestanden, Exit-Code 0, Wandzeit 845 s. Alle drei verfälschten Gegenproben wurden erkannt: (a) 24 von 24 überleben, (b) 9 Typen bekommen Einzelslots, (c) 24 überleben ohne Lemma R.

**Gegenrechnung Zeile 37276 ohne Beschleunigungen [N]:** Ausgabe `37276 EXCL 27653`, gleich der Ausgabezeile des beschleunigten Programms. Ein Kern, 1343 s. Nicht in `run.sh`, weil zu lang für die übrigen acht Zeilen.
