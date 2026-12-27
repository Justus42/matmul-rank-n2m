Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung: Dots letzte drei Berichte zu H4 außen im Profil 14.3

Auftrag `auftrag-opus-gegenlesung-h4-schluss.md`. Lesestand: `c735d1d` (main, Merge von Pull Request #2145). Gegenstand sind die drei Berichte mit ihren Prüferordnern:

- AC = `chatgpt-14-3-h4-achter.md` (Präfixrang, Einlinien-Sättigung, Siebenermuster N₂);
- AS = `chatgpt-14-3-h4-asym.md` (Farbtransporter T_in, Verschärfung (D), vier asymmetrische Masken);
- SY = `chatgpt-14-3-h4-sym.md` (J-Menge, Siebenbitquotient, vier symmetrische Masken).

Pfade ohne Präfix liegen unter `erkundung/char2-allgemein/`. Die vier vorausgehenden Berichte (KLB = `chatgpt-14-3-h4-klebung.md`, TR = `chatgpt-14-3-h4-transporter.md`, G = `chatgpt-14-3-h4-gruppencode.md`, R = `chatgpt-14-3-h4-rest.md`) liest Antigravity in einem eigenen Auftrag. Ihre Aussagen und Register sind hier Eingänge. Dazu gehören (IH₁₄), K4, f₁, die Punktdirektheit, die Fix-U-Graphen, die Labelregister und die Vertreterzuordnung der Zweige.

Belegarten:
- *hergeleitet*: eigene Herleitung in diesem Text;
- *nachgerechnet*: mit Dots Programmen nachgelaufen, mit eigenen Skripten (Anhang A) oder mit eigenen Abwandlungen von Dots Programmen (Anhang A) gerechnet;
- *übernommen*: aus der genannten Datei, hier nicht neu abgesichert;
- *vermutet*: nur in Teil 2.

Bezeichnungen wie bei Dot: A = F₂³, M = F₂⁴, X = F₂¹⁴, ℰ: X → U = A⊗M + ⟨4⊗η⟩ mit Kern ⟨e⟩, X₀ = ℰ⁻¹(A⊗M), X_in der Spann der inaktiven Rechten mit j = dim X_in, n = g die Zahl der inaktiven Ω, δ = t − g, V = F₂²ⁿ/L der formale Paarraum, α(a) = Σ aᵢνᵢ, T = (α, α) auf V.

## Urteil in Kürze

| Punkt | Gegenstand | Urteil |
|---|---|---|
| (a) | AC §2: (P_E), (P_K), (Q_K); GL₃-Normierung im reinen Rangtest | trägt mit Präzisierung (P1) |
| (b) | AC §5: Ausschluss von N₂ | trägt |
| (c) | AS §§2–3: T_in auf X₀, (D), Ψ_φ, Schnitttest mit freien aktiven T-Bits | trägt mit Präzisierung (P2) |
| (d) | AS §4, SY §5: lexikographische Symmetriereduktion, Abdeckung durch Vertreter | trägt |
| (e) | SY §§2–3: J-Menge bei δ = 1, Siebenbitquotient bei j = 12, Dots drei Prüfstellen | trägt mit Präzisierung (P3) |
| (f) | Registerbilanz 48 → 44 → 0; Zeile 12199 | trägt unter den Eingängen; 12199 ist durch zwei vollständige Bäume entschieden |
| (g) | Kodierung, Stichprobe | kein Widerspruch zwischen Programm und Bericht gefunden; zwei irreführende Programmkommentare (P4) |

Eine Lücke habe ich nicht gefunden. Die Präzisierungen:

- **P1** (zu (a)): Die Begründung von (P_K) braucht, dass die Register-Codes L_c die *vollständigen* Relationscodes der einzelnen Farben sind. Sonst ist eine Gruppe auf ihrem formalen Spann nicht injektiv. AC sagt das in §2.1 („genau in den einzelnen Farbgruppen gültigen Codes"), es ist aber ein Eingang, kein Ergebnis von AC.
- **P2** (zu (c)): (D) folgt aus w₂ = 9 nur zusammen mit dim Z₀ = 8, also L₂ = 0 und L₀ ∩ L₁ = 0, und mit der übernommenen Aussage, dass der Farb-2-Rechtsraum von den acht zᵢ und den beiden Slots erzeugt wird. AS nennt beides, die erste Bedingung prüft `finish.py` an allen 4 034 Zeilen.
- **P3** (zu (e)): Für j = 12 gibt `rawShape` in SY ohne Rohlift „positiv" zurück (`src/raw.h`, „Only j=13 is lifted here"). Das ist konservativ. Der Ausschluss der Profile 0–5 beruht deshalb allein auf Präfixtests und dem Siebenbitquotienten. Es wird dort kein Blatt erreicht (`seven.err`: leaves 0). Die ganze Last liegt also auf §3 von SY, und die trägt (unten).
- **P4** (zu (g)): `chatgpt-14-3-h4-achter/src/deep/symnew.h` kommentiert beim Verbot „gleiches ν und gleiche Orientierung": „For t>g … not ruled out here". Der Code verbietet den Fall trotzdem, auch bei t > g (Profile 9 und 14, ebenso in SY `src/search.h`). Das Verbot ist auch bei t > g richtig (Herleitung in (g)). Zweitens steht in SY `src/raw.h` der Kommentar „The 7-bit quotient is already exact enough for j=12". Der Code behält dort aber jedes Blatt, er schließt keines aus (P3).

**Nachgerechnet, zusätzlich zur Stichprobe:** Der Asym-Prüfer `standalone` aus AS, ohne die alten Präfixtabellen und *ohne jede Symmetriereduktion*, schließt nicht nur die 830 Vertreter, sondern **alle 12 980** ursprünglichen asymmetrischen Code-γ-Graph-Slot-Wahlen aus: 7 144 642 Knoten, kein Blatt, keine CAP, 83 Sekunden. Damit hängt der Schritt 48 → 44 nicht mehr an den Streichungen 12 980 → 4 034 aus AC §3.2 und deren alten Tabellen aus KLB.

## Teil 1: Urteil

### (a) AC §2: Präfixrang, Kreuzrang, Einlinien-Sättigung, GL₃

**Übernommen.** V → X_in ist surjektiv mit Kern R̄ der Dimension δ. ℰ hat auf X_in einen Kern der Dimension höchstens eins (⊆ ⟨e⟩). Die reinen Gruppen p⊗W_(c,p) bilden eine direkte Summe. Die Kreuzklassen q_i⊗x_i sind unabhängig modulo dem vollen reinen Tensorraum (K4). Die Gruppen sind punktdirekt.

**Hergeleitet, (P_E).** Die formale Auswertung E auf V ist ℰ∘π mit π: V → X_in. Also gilt dim ker E ≤ δ + 1. Für jeden Teilraum V_J ⊆ V ist ker(E|V_J) = ker E ∩ V_J, also dim V_J − rank(E|V_J) ≤ δ + 1. Das gilt für jedes Präfix, unabhängig von der restlichen Orientierung. Trägt.

**Hergeleitet, (P_K).** Eine formale Gruppe G_J(c,p) wird von den formalen Endpunkten einer Farbe c an einem Punkt p erzeugt. Liegt eine Kombination im Kern von π, so ist sie eine Relation innerhalb der Farbe c. Ist L_c der volle Code dieser Relationen, dann ist sie schon in V null. Also ist π auf jeder formalen Gruppe injektiv (P1). Der formale Rang der Präfixtensoren ist mindestens ihr wirklicher Rang, weil A⊗π linear ist. Der wirkliche Rang ist nach der reinen Direktheit gleich Σ dim G_J(c,p), nach K4 kommt |J| hinzu. Nach oben sind beide Größen durch die Konstruktion beschränkt. Also müssen die formalen Ränge genau diese Werte haben. Trägt.

**Hergeleitet, (Q_K).** Sei δ = 1 und erreiche ein Präfix in (P_E) die Differenz zwei. Dann ist der zweidimensionale Kern H von E|V_J schon der ganze Kern von E. Er enthält also R̄ = ⟨d⟩. Der Übergang A⊗V → A⊗(V/⟨d⟩) hat den Kern A⊗⟨d⟩ = {p⊗d}. Schneidet K_J diesen Kern, fällt der wirkliche Rang von K_J unter den Wert aus (P_K). Ist d = x + y mit x, y ≠ 0 aus verschiedenen besetzten Gruppen, dann identifiziert der Quotient zwei Gruppenvektoren, gegen die Punktdirektheit. Liegt d selbst in einer Gruppe, fängt das schon p⊗d ∈ K_J. Die sieben Einzeltests p⊗d sind daher exakt. Trägt.

**Hergeleitet, GL₃.** Ein g ∈ GL₃(F₂) wirkt gleichzeitig auf alle Punkte. Dann wirkt g⊗id auf A⊗M und auf A⊗V. Es erhält Ränge, die Zuordnung (c,p) ↦ (c,gp), den dritten Punkt p+q und die erzwungenen Punktgleichheiten. Der reine Rangtest benutzt keine Graphpunkte. Er entscheidet nur, ob es zu einem Code *irgendeine* zulässige Orientierung gibt. Deshalb darf eine Lösung so transformiert werden, dass die erste Orientierung (1,2) ist. GL₃ ist auf geordneten Paaren verschiedener Nichtnullpunkte transitiv. Der Stabilisator von 1 und 2 fixiert die Ebene {1,2,3} punktweise und bildet 4 auf jeden der vier Punkte außerhalb ab. Also darf der erste Punkt außerhalb, in fester Prüfreihenfolge (p vor q), zu 4 gemacht werden.

**Nachgerechnet (Code).** `src/asym0/rankonly.h` (`dfsRank`) setzt genau das um: Position 0 nur (1,2), danach bis zum ersten Punkt ≥ 4 nur Punkte aus {1,2,3} oder 4, und zwar p vor q. Ab dann gibt es keine Einschränkung mehr. Der Test enthält keine Schnitt-, Graph- oder Slotbedingung. Er streicht eine Zeile nur bei leerem Baum ohne CAP. Trägt.

### (b) AC §5: Ausschluss von N₂

**Hergeleitet, die 48 Automorphismen.** N₂ = (1,2,4,8,3,5,9) mit γ = 1. Die sechs Werte ungleich γ zerfallen in die Paare {x, x+γ} = {2,3}, {4,5}, {8,9}. Ein F ∈ GL(M) mit F(γ) = γ, das die Menge N₂ erhält, bildet Paare auf Paare ab, denn F(x+γ) = F(x)+γ. Umgekehrt legt die Wahl von F(2) (sechs Möglichkeiten), F(4) (vier, aus einem anderen Paar) und F(8) (zwei, aus dem letzten Paar) ein F fest. Das Bild von (1,2,4,8) ist stets eine Basis, denn Ersetzen von x durch x+1 in der Basis (1,2,4,8) ergibt wieder eine Basis. Das sind 6·4·2 = 48 Elemente. N₂ hat keinen doppelten Wert und es gilt L_c = 0. Jedes F definiert also genau eine Indexpermutation π mit F(νᵢ) = ν_π(i). Linke Punkte, Labels, Keilkarte (sie hängt nur von γ und η ab), Graph 909 und Slottypen bleiben fest. Der Rohlift eines Treffers und der seines Bildes sind deshalb gleichwertig.

**Nachgerechnet.** `sevenorbits.py` bildet genau diese 48 Abbildungen (`permutations([2,4,8])` × drei γ-Verschiebungen) und lässt sie als o′(π(i)) = o(i) wirken. Die 768 Treffer zerfallen in 16 Bahnen der Größe 48. Die Treffer stammen aus einem Baum ohne Symmetriereduktion und ohne Abbruch beim ersten Treffer (`sevenAll.err`: leaves 768, cap 0). Damit ist die Bahnzerlegung vollständig.

**Hergeleitet, das entspannte Rohlabelsystem** (`sevenrawall.py`). Für jeden der 16 Vertreter und jede der drei Linien d des zweidimensionalen Kerns gilt: f mit f(d) = 0, f(d′) = 1 koordinatisiert X₀. Die Fortsetzung f̃(u) = 0 am ersten η-Slot ist frei wählbar, weil X = X₀ ⊕ ⟨u⟩. Beide Slot-M-Werte werden voll durchlaufen (16·16), der zweite e-Bit und das zweite η-Bit (nur bei Punkt 4) ebenso. Danach werden Gruppenränge (7,7,9) und Farbspanne (7,7,9), paarweise Punktdirektheit und K4 (Rang 23 + 7) verlangt. Die Unbekannten sind 6·5 + 10·6 = 90: natives P⊗m + εe nach TR (affiner Lösungsraum der Keilgleichung, übernommen), aktive p⊗m, q⊗m mit gemeinsamem m und zwei e-Bits. Die unteren BR-Zeilen fehlen ganz. Das ist eine Entspannung. Hat schon das System der aktiven (L)-Gleichungen keine Lösung, ist der Fall ausgeschlossen.

**Nachgerechnet.** Mein Nachlauf von `run.sh` liefert byteidentisch `sevenrawall.out` (16 Modelle, 48 Linien, 49 152 Slotversuche, 14 336 lokale Modelle, null affine Lösungen) und `sevenrawcheck.out` (Spaltenelimination, 16 von 16 negativ). Trägt.

### (c) AS §§2–3: T_in, (D), Ψ_φ, freier Schnitttest

**Hergeleitet, Faktorisierung.** Die Inklusion L = (L₀,0) + (0,L₁) + diag L₂ ⊆ ker(F₂¹⁶ → X₀) ist klar. Die Summe ist direkt, also dim L = dim L₀ + dim L₁ + dim L₂ = 2 + 1 + 0 = 3. Bei j = 13 ist die Abbildung surjektiv auf X₀, ihr Kern hat also Dimension 16 − 13 = 3. Damit gilt Gleichheit. T = (α, α) tötet L, weil L_c ⊆ ker α. Also ist T_in: X₀ → M⊕M wohldefiniert.

**Hergeleitet, (D).** (a,a) ∈ L genau dann, wenn a ∈ L₂ + (L₀ ∩ L₁) gilt. Bei L₂ = 0 und L₀ ∩ L₁ = 0 sind die acht zᵢ unabhängig, dim Z₀ = 8. u liegt nicht in X₀ (η_X(u) = 1), also dim(Z₀ + ⟨u⟩) = 9 = w₂. Wird der Farb-2-Rechtsraum von Z₀ und den beiden Slots erzeugt (übernommen), so gilt W₂ = Z₀ + ⟨u⟩, also v ∈ Z₀ + ⟨u⟩. Wegen η_X(Z₀) = 0 ist der Koeffizient von u gleich ε = η_X(v). Das gibt d = v + εu ∈ Z₀. Bei ε = 1 liegen beide Slots an 4, und die η-Anteile heben sich in ℰ(d) auf. Trägt (P2).

**Hergeleitet, Ψ_φ auf ganz X.** X = X₀ ⊕ ⟨u⟩. T ist durch T_in auf X₀ und T(u) = 0 linear festgelegt. Die Zerlegung U = A⊗M ⊕ ⟨4⊗η⟩ ist direkt, weil η ∉ M. Also sind die A⊗M-Komponente von ℰ und die η-Koordinate η_X lineare Funktionen auf X. E_φ = (id_A⊗φ) ∘ (A⊗M-Komponente) ist linear. Ψ_φ ist damit auf ganz X wohldefiniert. Es braucht weder T(e) = 0 noch eine Annahme über T auf weiteren Slots. Aus d ∈ Z₀ folgt T_φ(d) = (φ(μ), φ(μ)) mit μ = Σ νᵢ über die Träger von d, also (SD): Ψ_φ(d) ∈ Z₂,φ mit zwei gleichen T-Bits.

**Hergeleitet, der Schnitttest ist notwendig.** Für einen wirklichen Datensatz und jedes φ setze man die Variablen auf die wahren Projektionen. Das sind beim nativen Recht der E_φ-Anteil φ(m) am Paketpunkt und die zwei wahren T_φ-Bits, beim aktiven Ω der gemeinsame Bitwert φ(m) und je zwei wahre T_φ-Bits. Dann gelten alle Gleichungen als Projektionen wirklicher Gleichungen. Die unteren BR-Zeilen sind nur auf E_φ und η_X festgelegt. Der Code maskiert dort beide Seiten mit `tn(7,39)` (Bits 0–2 und 5) und lässt so unbekannte T-Werte weg. Der projizierte Produktspann enthält τ(A⊗Z). Nach (IH₁₄) für die Breite dim Z ≤ 6 hat er mindestens den Rang 5·dim Z, denn der Spann der Produkte ist mindestens der Tensorrang. Freie aktive T-Bits vergrößern nur die Lösungsmenge. Ein reiner Produkt-Pfad projiziert auf ein Vielfaches des Gruppenbildes, und mindestens einer projiziert nicht auf null. Deshalb ist `pure(...)` mit dem Gruppenbild exakt der projizierte reine Spann. Trägt.

**Nachgerechnet (Code, `src/scalar.h` von AS).** `passes` setzt Ψ(xᵢ) = pᵢ | 8, Ψ(yᵢ) = qᵢ | 16, Ψ(u) = 32 | 4a. Es verlangt d ∈ Z₂,φ (`Z.red(d)`) mit t ∈ {0, 3}, b frei, und setzt y = d ⊕ ε·Ψ(u). Es hat 63 Variablen (18 + 5·9). Bei mehr als acht freien Bits bleibt der Fall stehen (`return 4`). Das deckt sich mit §§2–3.

### (d) Lexikographische Symmetriereduktion und Abdeckung (AS §4, SY §5)

**Hergeleitet.** Sei Stab die Menge der Paare (F, π) mit F(νᵢ) = ν_π(i), F(γ) = γ und π(L_c) = L_c. Sie ist eine Gruppe. Ist o eine zulässige vollständige Orientierung, dann ist o∘π für jedes π ∈ Stab das Bild von o unter (F⁻¹, π⁻¹) und ebenfalls zulässig. Alle benutzten Tests sind unter Stab invariant:
- erzwungene Gruppengleichheiten (aus π(L_c) = L_c);
- das Verbot gleicher (ν, Orientierung);
- die Menge der Schnitte |S_φ| ≤ 4 (φ ↦ φ∘F⁻¹) mit h = φ(γ);
- die γ-Zeugen (vals[S] = γ);
- die E-Bildtabelle (Träger der Punkte);
- die Ränge (P_E), (P_K);
- der Skalartest, der nur von Punktmengen, Graph, Shape und h abhängt;
- bei δ = 1 die J-Menge, deren Nichtleere invariant ist (J ↦ (FJ₀, FJ₁)).

Alle Prüfungen am Präfix sind monoton: Erfüllt das Blatt sie, dann auch jedes Präfix. Der Code vergleicht (o[ord₀], o[ord₁], …) mit (o[π(ord₀)], …), bricht an der ersten unbekannten Stelle ohne Streichung ab und streicht nur bei einer festen Stelle mit o > o∘π. Für das lexikographische Minimum m der Bahn gilt m ≤ m∘π für alle π. Die erste Differenz hat dort das Zeichen <, also wird kein Präfix von m gestrichen. Dafür genügt, dass jedes benutzte π in Stab liegt. Vollständigkeit der Liste ist nicht nötig. Die Suchreihenfolge `ord` ist während eines Baums fest. Ein Lauf in anderer Reihenfolge (12199, `old`) ist in sich vollständig.

**Hergeleitet, Abdeckung.** `prep.py` (SY) und `orbits.py` (AS) bilden jede Zeile durch ein (F, π) auf das Minimum ihrer Bahn im Register ab. Die Shape-Masken werden über die Bahn vereinigt, nie geschnitten. Shapes und Slots hängen nicht von M ab, bleiben also unter (F, π) fest.

**Nachgerechnet.** Ein eigenes Skript (Anhang A.1), unabhängig von Dots Kontrollen, prüft für SY alle 17 284 Zertifikate:
- F invertierbar, F(γ) = γ′, F(νᵢ) = ν′_π(i), π(L_c) = L′_c, gleiche Profilnummer;
- die Zeilenmaske liegt in der Maske des Vertreters, und die Vertretermaske ist genau die Vereinigung der Bahnmasken;
- alle 25 094 Stabilisatorelemente: F aus den Bildern der Standardbasis ν₀..ν₃ invertierbar, alle νᵢ, γ und alle Codewörter erhalten; das neutrale Element ist jeweils enthalten.

Für AS prüft Anhang A.2 dasselbe an 4 034 Zertifikaten und 12 096 Stabilisatorelementen, dazu, dass alle 830 Ergebnisse negativ sind. Beide Skripte laufen ohne Befund.

**Nachgerechnet, Läufe ohne Symmetriereduktion.** Die Abwandlung in Anhang A.3 leert die Stabilisatorliste.
- AS, alle 830 Vertreter ohne Symmetrie, Grenze 3 000 000: alle negativ, keine CAP, 916 328 Knoten (mit Symmetrie 871 644).
- SY, je Profilblock die Vertreter mit den größten Stabilisatoren, Grenze 30 000 000, alle negativ, keine CAP: 16201 (Profil 0, |Stab| = 48), 14475 (Profil 6, 48), 14928 (Profil 9 = N₁, 24), 4308 (Profil 11, 96), 2497 (Profil 11, 64), 4327 (Profil 12, 96), 3719 (Profil 13, 32), 3944 und 3799 (Profil 14, je 64). Bei 4308 und 4327 entstehen ohne Symmetrie je 4 608 volle Orientierungsblätter und 9 246 208 bzw. 9 715 200 lokale Rohmodelle; kein Rohsystem ist lösbar.

Trägt.

### (e) SY §§2–3: J-Menge und Siebenbitquotient

**Hergeleitet, J-Menge bei δ = 1.** T = (α, α) ist auf V wohldefiniert. Für die wahre Defektlinie ⟨d⟩ sei J = T(d) ∈ M² und für φ ≠ 0 def = (φ(J₀), φ(J₁)) ∈ F₂². Die Abbildung (E_φ, T_φ mod ⟨def⟩, η_X) tötet d: E_φ(d) = (id⊗φ)E(d) = 0, T_φ(d) = def ≡ 0, η_X = 0 auf X_in. Sie faktorisiert also durch V/⟨d⟩ = X_in, auch bei def ≠ 0. Bei def = 0 ist es die volle T_φ. Der kanonische Rest `tc(t,def)` ist eine lineare Schnittabbildung F₂² → F₂²/⟨def⟩: bei def = 1 ist er t ↦ t∧2, bei def = 2 ist er t ↦ t∧1, bei def = 3 ist er t ↦ t₀ + t₁. Das ist linear und unabhängig vom Vertreter. Ein wahres d liefert ein einziges J für alle Schnitte. Die Tabelle `allowedDef[f][d]` streicht genau die J mit (φ_f(J₀), φ_f(J₁)) = d, wenn der Schnitttest mit diesem d scheitert. Das wahre J bleibt also stehen. Am Blatt werden nur Linien aus `rawD` (Q_K und Gruppenidentifikation) mit `coeff(d)` in der J-Menge gehoben. Die Kodierung J₀ = Bits 0–3, J₁ = Bits 4–7 ist in `allowedDef` und `coeff` dieselbe. Trägt.

**Hergeleitet, Siebenbitquotient bei j = 12.** Bei δ = 0 ist T auf X_in = V wohldefiniert, und X_in ⊆ X₀ ist zwölfdimensional. X/X_in hat die Koordinaten (η_X, ζ). Der erste Anker hat η = 1, der zweite einen davon verschiedenen Nichtnullvektor (η, ζ). Damit sind die beiden Anker unabhängig, X = X_in ⊕ ⟨a₁, a₂⟩, und T = 0 auf beiden Ankern ist eine lineare Fortsetzung. Alle übrigen Slots, alle nativen und alle aktiven Rechte liegen im Bild W. Die Schranke `er.r ≥ 2` folgt aus dim ker(id_A⊗φ) = 9 und dim ℰ(X_in) ≥ 11. Am Ende ist E_φ(X) = A, also Rang 3. Die vier Kontraktionen (T vergessen, T modulo einer Linie) sind weitere lineare Quotienten von X. Jede ist für sich notwendig, weil (IH₁₄) für jede Breite gilt.

**Nachgerechnet.** Die Zuordnung „vier Slots ⇔ j = 12" stimmt auf dem ganzen Register (Profile 0–5: vier Slots, 6–8: drei, 9, 11–13: zwei, 14: einer). Damit ist der Stellvertretertest `m.slots.size()==4?2:3` für die E-Bildrangschranke genau. Die ζ-Familien sind wirklich affin (`prep.py` verlangt |T| = 2^dim(T − t)). `controls.py` expandiert sie als Mengen und vergleicht sie mit dem Eingangsregister. In `status` geht jede Familie über freie Variablen ein (`extra`), also genau die Registermenge, nicht mehr.

**Dots drei Prüfstellen (SY §6).**
1. *Gemeinsame Fortsetzung von T über den ungesättigten Paarraum*: T ist auf V aus den Codedaten allein definiert, ohne Kenntnis der Orientierung. Ein geschlossener Schnitt hängt nur von den Orientierungen seiner Indizes ab. Ein Schnitttest vor der Sättigung ist daher für das wahre J notwendig. Trägt (hergeleitet).
2. *Weglassen der e-Koordinate nur bei den unteren BR-Zeilen*: Eine BR-Zeile kennt nur ihr ℰ-Bild (γ- und η-Anteil). Ihr Rohwert ist dieses Bild plus ε·e mit unbekanntem ε. Der Code maskiert Bit 12 in allen drei A-Blöcken auf *beiden* Seiten, also an der Zeile, an den nativen e-Variablen und an der Hülle (`Q.add(x&mask)`). Das ist eine lineare Projektion und damit eine Entspannung. Die aktiven (L)-Gleichungen bleiben im vollen Rohraum. Im Skalarfall entspricht dem die Maske `tn(7,39)`, die T und ζ der BR-Zeilen weglässt. Trägt (hergeleitet, Code gelesen).
3. *(IH₁₄) im Siebenbitquotienten*: dim W ≤ 7 < 14. Gebraucht wird R₂(⟨3,2,k⟩) ≥ 5k für k ≤ 7. Das ist der Inhalt von (IH₁₄) (übernommen). Für k = 7 steht es zusätzlich als Lean-Satz B-035 im Repo (Protokoll Abschnitt 2, jeder Körper). Die Projektion X → W ist surjektiv, weil W als Bild definiert ist. Der Spann der projizierten Produkte ist mindestens der Tensorrang des projizierten Tensors. Trägt.

Trägt mit P3.

### (f) Registerbilanz 48 → 44 → 0 und Zeile 12199

**Nachgerechnet, 48 → 44.** `finish.py` (AS) streicht die Zweige 215, 241, 265 und 286, weil alle ihnen in `fixed-map.jsonl` zugeordneten Graphen in {793, 794, 809, 810} liegen und diese leer sind. Wie oben gesagt, schließt der AS-Prüfer zusätzlich alle 12 980 ursprünglichen Wahlen aus, nicht nur die 4 034 aus AC. Der Schritt ruht also nur auf AS §§2–3 und den Eingängen.

**Nachgerechnet, 44 → 0.**
- Alle 6 533 Labelmodelle in `qregister-final.jsonl` kommen in `symrecords.jsonl` vor und hängen damit an Shapes des Sym-Registers (eigene Prüfung, Anhang A.4).
- Die 44 Zweige verteilen sich laut `fixed-map.jsonl` auf die sechs Graphen 890, 898, 904, 907, 908 (je acht) und 909 (vier).
- Alle 4 101 Vertreter sind ohne CAP negativ. Damit ist jede (Zeile, Shape)-Inzidenz leer, jedes Modell, jeder Graph und jeder Zweig.
- `finish.py` (SY) prüft nur, dass keine Zeile bleibt, und schreibt die Folgeregister leer. Die Abbildung Zweig → Graph prüft es nicht neu. Das habe ich in Anhang A.4 nachgeholt.

**Übernommen, 25 420 → 17 284 (AC §4).** Diese Streichungen von AC habe ich nur durch den byteidentischen Nachlauf nachgerechnet, nicht unabhängig. Gelesen habe ich `src/deep/symnew.h`. Es streicht nur an Präfixen mit notwendigen Tests (P_E mit δ+1, P_K, γ-Zeugen, E-Bildtabelle) und behält jedes erreichte Blatt und jede CAP. Ein Ausschluss durch eine Suchgrenze ist dort nicht möglich.

**Zeile 12199 (Profil 14).** Im Hauptlauf erreicht der Vertreter die Grenze 300 000 und wird als CAP behalten (`fourteen.txt`, letztes Feld 1). Der zweite Lauf `./main 14 14 12199 12200 100000 old` unterscheidet sich nur in der Bewertung der Suchreihenfolge. In `solve2` ist der Bonus 1000 bei `old` aus, sonst ist der Code gleich. Der Lauf endet nach 6 350 Knoten ohne CAP (`tail.err`, `tail.txt`: Maske 0, CAP 0). `finish.py` lässt das Überschreiben nur zu, wenn der erste Eintrag CAP oder negativ war. Der zweite Lauf ist ein vollständiger Baum mit eigener, fester Reihenfolge und eigener lexikographischer Reduktion (siehe (d)). **Nachgerechnet:** Ich habe denselben Vertreter in der *neuen* Reihenfolge mit der Grenze 40 000 000 laufen lassen. Er endet nach 598 471 Knoten negativ, ohne CAP, in 17 Sekunden. Zeile 12199 ist damit in beiden Reihenfolgen durch vollständige Bäume entschieden. Die erste Grenze war nur knapp zu klein. **Nachgerechnet, ohne Symmetrie:** Mit der Abwandlung aus Anhang A.3 und der Grenze 60 000 000 endet derselbe Vertreter nach 2 283 967 Knoten negativ, ohne CAP, in 43 Sekunden. Das Ergebnis hängt also auch nicht an der lexikographischen Reduktion.

**Hergeleitet.** H4 außen ist nach AS und SY unter den übernommenen Eingängen leer: Die acht ursprünglichen Masken mit ihren 48 Zweigen fallen vollständig.

### (g) Kodierung, Stichprobe

**Nachgerechnet, Nachläufe.** Alle drei `run.sh` liefen byteidentisch zu den Referenzen durch:
- SY in 6 min 45 s; alle Vergleiche bestanden, darunter `eight.txt`, `fourteen.txt`, `tail.txt`, `seven.txt` und die leeren Folgeregister; die absichtliche Gegenprobe scheitert wie vorgesehen;
- AS in 1 min 2 s, beide Bäume, `independent.py` und die absichtlichen Gegenproben;
- AC in 12 min 44 s (Wanduhr), Ausgang 0, `Referenzvergleich: identisch`. Danach `sevenrawcheck.py` im Ordner `work/sevenAll`: Ausgabe byteidentisch zur Referenz `ref/sevenrawcheck.out`.

**Gelesen und mit dem Bericht verglichen:**
- SY `src/scalar.h` (`status`): Bitbelegung 0–2 E, 3–4 T, 5 η, 6 ζ. Native Variable: E am Paketpunkt und zwei T-Bits. Aktive Variable: gemeinsames E-Bit an p und q und je zwei T-Bits. Die drei (L)-Gleichungen gelten modulo der vollen projizierten Hülle C[c], die BR-Zeilen modulo der maskierten Hülle. Vorab der Rangtest `Base.r + 6 + keys < 5·W.r`. Beim Oberraum ist jedes Produkt affin in den Variablen, also ist der Spann von make(z) und make(z⊕k) ⊕ make(z) ein Oberraum. Bei höchstens acht freien Bits werden alle Lösungen einzeln getestet. `Eq.lift` setzt in aufsteigender Pivotreihenfolge zurück, das ist richtig, weil jede Zeile ihr Pivot als höchstes Bit hat. `B.red` ist linear (eindeutiger Rest ohne Pivotbits). Das deckt sich mit SY §4.
- SY `src/search.h`:
  - `push` prüft die Punktdirektheit gegen alle Gruppen und die Dimensionsgrenze b;
  - Ränge wie (P_E) mit δ+1 und (P_K) mit Kreuzklasse q⊗x;
  - Blatt nur bei Gruppensummen = b, formalem Rang j+δ und E-Rang ≥ j−1;
  - `rawD` setzt (Q_K) und die Gruppenidentifikation um;
  - CAP setzt `found = M`, behält also alles.
- SY `src/raw.h` (`rawShape`):
  - Koordinaten (E, f, η) mit f(L + ⟨d⟩) = 0 und f(comp) = 1;
  - erster Slot mit e = 0, übrige Slots mit e ∈ {0, 1}, M voll;
  - Gruppen (7,7,9) mit paarweiser Punktdirektheit, K4-Rang 23 + n;
  - Rohsystem mit sechs nativen Rechten zu je fünf Bits und aktiven Rechten zu je sechs Bits.
- AS `src/standalone.h`: Witness-Filter für disjunkte γ-Darstellungen (Ausnahme an der η-freien Slotgruppe bzw. an 4, wenn beide Slots η tragen), Symmetrietest, Schnitttest über `Scalar::passes`, dieselben Präfixränge.
- AC `sevenorbits.py` und `sevenrawall.py` wie in (b).

**Hergeleitet, zu P4.** Das Verbot „gleiches ν und gleiche Orientierung" gilt auch bei t > g. Aus ℰ(xᵢ) = ℰ(xⱼ) und ℰ(yᵢ) = ℰ(yⱼ) folgen xᵢ + xⱼ, yᵢ + yⱼ ∈ ⟨e⟩. Ist eine der Differenzen e, so liegt e in zwei verschiedenen Gruppen; f₁ verbietet das (KLB §2, Punkt 1, übernommen). Sind beide null, so ist qᵢ⊗xᵢ = qⱼ⊗xⱼ, und K4 scheitert. Die Berufung auf g = κ in KLB ist dafür nicht nötig.

**Nicht nachgerechnet.**
- Die Herleitung der Eingangsregister (Fix-U-Graphen, Labelmodelle, `actualimage.txt`, `smallplus.out`) aus den früheren Berichten. Das ist Antigravitys Auftrag.
- Die Programme der AC-Teile §3.2 und §4 jenseits des Nachlaufs (`direct.cpp`, `static`, `deep`), soweit nicht oben genannt.
- Den Lauf `run-n1.sh` (N₁-Pilot) habe ich nicht wiederholt. Er streicht nichts, und N₁ entscheidet SY.

## Teil 2: Was sich ergibt

**Vermutet 1: Die Symmetriereduktion ist entbehrlich. Das vereinfacht ein späteres Zertifikat.** Ohne Stabilisatoren braucht AS 916 328 statt 871 644 Knoten. Die SY-Stichproben ohne Symmetrie enden ebenfalls in Sekunden bis Minuten. Ein Prüfer, der die Bäume nachprüfen soll, zum Beispiel ein späteres endliches Zertifikat in Lean, käme dann ohne Bahnen, Stabilisatoren und lexikographische Ordnung aus. Er müsste nur Rangtests, Schnittsysteme und die Vertreterabbildung der Zeilen prüfen. Die Vertreterabbildung ließe sich ebenso streichen, wenn man alle 17 284 Zeilen direkt laufen lässt. Bei AS sind es alle 12 980 Zeilen in 83 Sekunden. Für SY habe ich das nicht gerechnet. Die Rohlifte der Achterprofile dürften ohne Bahnen den größten Teil der Zeit kosten. Bei 4308 sind es ohne Symmetrie 9,2 Millionen lokale Rohmodelle für einen Vertreter.

**Vermutet 2: δ = 2 mit einer Ebenen-Menge statt der J-Menge.** Bei δ = 2 ist der Defekt eine Ebene D ⊆ V, und T(D) ⊆ M² ist ein Unterraum der Dimension höchstens zwei. Der Schnitt φ liefert (φ⊕φ)T(D) ⊆ F₂², und der Quotient modulo diesem Bild faktorisiert wie bei δ = 1. Statt einer 256-Bit-Menge hält man die Menge der möglichen T(D). Das sind 1 + 255 + 10 795 Unterräume von F₂⁸ der Dimension ≤ 2, also etwa elftausend Bits je Shape. Das ist noch handhabbar. Der Test wäre derselbe, nur mit def als Unterraum statt als Vektor. Wo im Projekt δ = 2 auftritt (etwa bei größeren t − g in H5 oder bei m = 15), wäre das der direkte Anschluss. Dots Bemerkung in SY §7 („ein Raum von Abbildungen zweier gemeinsamer Defektvektoren") ist gröber als nötig: Es kommt nur auf das Bild T(D) an, nicht auf eine Basis.

**Vermutet 3: Übertragung auf das nichtbinäre H6 bei 14.3 nur über eine endliche Spezialisierung.** Die Technik lebt von drei endlichen Dingen: dem binären Paarraum F₂²ⁿ/L, dem Koeffizientenraum M = F₂⁴ mit seinen 15 Schnitten und der endlichen J-Menge. Im nichtbinären Fall (M über F = F₂(z)) gibt es weder endlich viele Schnitte noch eine endliche J-Menge. Ein gangbarer Weg wäre, zuerst einen Spezialisierungs- oder Normalformsatz zu beweisen, der die Koeffizienten auf einen endlichen Körper oder auf binäre Daten zurückführt. Danach ließen sich die Transporterquotienten wie hier anwenden. Ohne einen solchen Satz sehe ich keinen direkten Übertrag. Die Schnittkopplung über eine gemeinsame Defektgröße (J) ist aber unabhängig vom Körper formulierbar und könnte als Lemma vorweg stehen.

## Anhang A: eigene Prüfskripte und Abwandlungen

Alle Läufe arbeiteten auf Kopien der Prüferordner im Scratchpad, nicht im Repo.

**A.1 SY-Bahnen** (`python3 -I symorb.py <work>`, nach `run.sh` im Arbeitsordner von SY). Kern:

```python
def lin(img,x):  # F aus Bildern von 1,2,4,8
    z=0
    for j in range(4):
        if x>>j&1: z^=img[j]
    return z
def pmap(w,pi):  # Indexpermutation auf Codewort
    z=0
    for j in range(len(pi)):
        if w>>j&1: z|=1<<pi[j]
    return z
# je Zertifikat (i,r,pi,img): Profil gleich, F invertierbar, F(gamma_i)=gamma_r,
# F(nu_j)=nu'_pi(j), pi(L_c)=L'_c, Maske_i ⊆ Maske_r; Vertretermaske = Vereinigung;
# je Stabilisator: F aus nu[pi[0..3]], F invertierbar, nu, gamma, Codes erhalten, Identität enthalten.
```
Ausgabe: `rows 17284 certs 17284 reps 4101 stabilizers 25094 ok`.

**A.2 AS-Bahnen**: dasselbe auf `asym-rest-new.txt`, `orbit-cert.txt`, `rep-autos.txt`, dazu alle 830 Ergebnisse negativ. Ausgabe: `rows 4034 reps 830 stabilizers 12096 results negative 830`.

**A.3 Ohne Symmetrie.**
- SY: in `src/main.cpp` hinter `if(id<r0||id>=r1||p<low||p>high)continue;` den Zusatz `if(getenv("NOSYM"))autos.clear();`.
- AS: in `src/standalone.cpp` hinter `aut=autos[k];` den Zusatz `if(getenv("NOSYM"))aut.clear();`.
- Für alle 12 980 AS-Zeilen eine `rep-autos.txt` mit der Identität je Zeile. Aufruf `NOSYM=1 ./sa_nosym 0 12980 3000000`. Ausgabe: `rows 12980 0 0 visits 7144642 leaves 0 … rawcap 0`.

**A.4 Registerbilanz**: Jedes Modell `[*q[:6], m]` aus `qregister-final.jsonl` kommt in `symrecords.jsonl` vor: 6 533 von 6 533. Die Zweige aus `branches-final.jsonl` verteilen sich über `fixed-map.jsonl` auf {890}: 8, {898}: 8, {904}: 8, {907}: 8, {908}: 8, {909}: 4.

**A.5 Zeile 12199 neu**: `./main 14 14 12199 12200 40000000` im SY-Arbeitsordner. Ausgabe: `12199 0 … 0`, `visits 598471 leaves 0`, 17 s. Ohne Symmetrie: `NOSYM=1 ./main_nosym 14 14 12199 12200 60000000`, Ausgabe `12199 0 … 0`, 2 283 967 Knoten, 43 s.

## Gelesen, Offenlegung, Verbrauch

**Gelesen:**
- `CLAUDE.md` und der Auftrag;
- `PROTOKOLL.md`: Abschnitte 1 bis Anfang 3; Kopf von `STATUS.md` und Ende von `LOG.md`;
- AC, AS und SY ganz;
- die Programme wie in (g) genannt;
- aus KLB nur §2 Punkt 1 (Verbot gleicher ν und Orientierung) und die Stellen zu (IH₁₄) in KLB und R;
- die Dateiliste von `versuche/`. Kein Eintrag betrifft H4 außen.

**Offenlegung:**
- Aus dem Projektgedächtnis war nichts eingeblendet.
- Prüfurteile habe ich keine gelesen oder übernommen.
- Die Prüfer des Begleitchats habe ich nicht gelesen (`begleitchat-lauf-14-3-h4-*.txt`). Mein Urteil stützt sich auf eigene Läufe.
- SY wurde nach einem Rechnerneustart rekonstruiert (SY §0). Ich habe die rekonstruierte Fassung gelesen und nachgelaufen, nicht die ursprüngliche.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke, jeder unter 30 Minuten:
- die drei `run.sh` (SY 6:45 min, AS 1:02 min, AC 12:44 min, danach `sevenrawcheck.py` in etwa einer Minute);
- AS ohne Symmetrie (41 s) und über alle 12 980 Zeilen (83 s);
- SY-Stichproben ohne Symmetrie (neun Vertreter, zusammen etwa neun Minuten);
- 12199 in neuer Reihenfolge (17 s) und ohne Symmetrie (43 s);
- die Skripte A.1, A.2 und A.4 (Sekunden).
