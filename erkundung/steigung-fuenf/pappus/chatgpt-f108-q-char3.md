Außerhalb der Stufen, ungeprüft, kein Status.

# F108 über ℚ und in Charakteristik 3: 486 Produkte bei m = 99

## 0. Ergebnis

**gerechnet** — Beide verlangten Teile gelingen. Dieselben 108 gewichteten Termtripel des F108-Kerns wurden über ℚ, GF(9) und F₃(t) realisiert. In jedem Fall liefert der Rangtest vor der Ergänzung x = σ_f = 0, m = 99. Die F27-Ergänzung ergibt 486 Produkte. Ein vom Konstruktor getrenntes Programm liest jede endgültige Tensor-JSON neu ein und prüft sämtliche 1188 Matrixeinheitenpaare bzw. 352836 skalaren Brent-Identitäten; alle Fehlerzahlen sind null.

| Körper | Parameter (b,t) | Produkte | Nenner-kgV | Fehler Brent |
|---|---|---:|---|---:|
| ℚ | (2,2) | 486 | 6 | 0 |
| GF(9), X² = 2 | (2,X) | 486 | 1 | 0 |
| F₃(t) | (2,t) | 486 | t²(t−1)(t+1)² | 0 |

**hergeleitet** — Das rationale Zertifikat liegt in ℤ[1/6], sämtliche Eingabefaktoren sind ganzzahlig. Der symbolische Lift deckt alle Körper der Charakteristik 3 mit mehr als drei Elementen ab. Zusammen gilt damit

$$R_K(\langle3,2,99\rangle)\leq486=5\cdot99-9$$

für alle Körper der Charakteristik ungleich 2 und 3 sowie für sämtliche Körper der Charakteristik 3 außer dem Primkörper GF(3). Durch direkte Summen ergibt sich die obere asymptotische Steigung 486/99 = 54/11. GF(3) und Charakteristik 2 sind durch diese Lieferung nicht erfasst. Kein Statuswechsel, keine Aussage über Optimalität.

## 1. Lesestand

**hergeleitet** — Nur lesender Zugriff auf [Justus42/matmul-rank-n2m, main](https://github.com/Justus42/matmul-rank-n2m). Pfade relativ zu `erkundung/steigung-fuenf/pappus/`. Der Branch-HEAD wurde nicht separat fixiert; die gelesenen Blob-SHAs identifizieren die verwendeten Dateistände.

| Datei | Git-Blob-SHA | Nutzung |
|---|---|---|
| `claude/fable-umleitung.md` | `b4032a0e481db68cfcc030f49516250d1e825ee6` | §5 Flip-Regel |
| `begleitchat-f40-f108-bau.py` | `af47152a70dc0b3e99327cba47ec110739861caa` | Reihenfolge, Koordinaten und Gewichte |
| `begleitchat-f108-kern-gf11.json` | `df138a120c905f8fee08d08f340546edb20e9812` | Originalkern |
| `chatgpt-f108-zertifikat.md` | `f24f1d11c2b914bc9f1ed7645b26d93c283d3c50` | Rangtest und Ergänzung |
| `chatgpt-f27-q.md` | `dcfdb86c5386824cc0b436bc8c33d199f7251b2c` | Zweiparameter-Netz |
| `chatgpt-f27-char3.md` | `178d1c002fa6fa10d99e1d10da52aecdbfdced42` | Lift und Ergänzung |
| `3x2x25-r123-q-f27.json` | `4d6d525ceb47d8467d7c476f70e10be2067e307d` | JSON-Kopf |
| `3x2x25-r123-gf9-f27.json` | `351c26af651a980e3593deea5213513d12daf9de` | JSON-Kopf |
| `3x2x25-r123-f3t-f27.json` | `e197901ca8ee190bb68052d4de15da4bea49007f` | JSON-Kopf |

**gerechnet** — Kein direkter Git-Netzzugriff aus dem Rechencontainer; Abruf über den GitHub-Connector. Die vorhandene kompakte GF(11)-Kern-JSON wurde mittels der neu implementierten Flip-Regel rekonstruiert. `reconstruct.py` ergibt 9802 Bytes und den exakt passenden Git-Blob-SHA `df138a120c905f8fee08d08f340546edb20e9812`; SHA-256 `c4a82134663fe0c34601f13d76706dc6072aa1b8ba2bd05d77d414b2febf2e5a`. Damit sind Termreihenfolge und Gewichtsmatrix des Originals festgehalten. Für die neuen Körper werden nur die geometrischen Koordinaten ersetzt. Die große GF(11)-Tensor-JSON wurde nicht als Eingabe benötigt und nicht erneut geprüft. Kein fremdes Repo-Skript ausgeführt.

## 2. Geometrie

**hergeleitet** — Zweiparameterform wie F27:

```
A1=(1,0,0), A2=(0,0,1), B1=(0,1,0),
C1=(1,1,0), C2=(0,1,-1),
B2=(b,1,-1), B3=(1,1,t), C3=(b,1,t),
A3=(b,b+t(b-1),t).
```

Gerade ℓ_ik = A_i C_k enthält B_j mit j ≡ k−i+1 (mod 3, 1..3). Die neun Klassenpaarschnittpunkte sind die Kreuzprodukte der Normalen aller Paare disjunkter Netzgeraden. Geometrische Punkte werden auf die erste Nichtnullkoordinate normiert. Jede der neun Geraden muss verschieden sein; alle neun Netzpunkte und neun Zusatzpunkte müssen paarweise verschieden sein, jede Klasse aus drei paarweise disjunkten Netzgeraden darf nicht konkurrent sein. Zusätzlich prüft der Konstruktor sämtliche 18·9 = 162 Punkt-Geraden-Inzidenzen exakt: die neun Netzpunkte liegen je auf drei Sollgeraden, die neun Klassenpaarschnittpunkte auf exakt ihren zwei Sollgeraden. Keine weiteren Inzidenzen zugelassen.

**hergeleitet** — Die 18 Dreiecksatome sind die Tripel (a,b,c) der drei Farben, die kein Netztripel sind. Für jedes Atom werden die drei reinen Terme auf den Geraden ohne Treffpunkt mit dem Atom und die drei umgeleiteten Terme gemäß §5 erzeugt. Die Gewichtsspalte eines reinen Terms ist der Einheitsvektor des Atoms. Die eines umgeleiteten Terms ist die Summe der zwei Einheitsvektoren der durch den Farbflip gepaarten Atome. Die Umleitung geschieht zum Schnitt der zwei beteiligten disjunkten Netzgeraden. Farblich gezählt gibt es 36 Punkte (9 Netzpunkte und 27 Zusatzpunkte); geometrisch sind es genau 18.

**gerechnet** — Vollständige Enumeration von b,t ∈ GF(9) mit X²=2 und Kodierung a+3b für a+bX: 81 Paare, davon 32 mit erster Abweichung Nullpunkt/Nullgerade, 19 mit erster Abweichung Klassenkonkurrenz, 30 streng gültig. Erster zulässiger Kandidat in Kodierungsreihenfolge ist (2,3), also (2,X). Das Polynom X²+1 ist irreduzibel in GF(3). In ℚ wurden die 49 Paare aus {−3,−2,−1,1,2,3,4}² auf die Geometrie getestet; 29 sind streng gültig. Gewählt wurde (2,2), siehe Nennervergleich in §5. Für den Lift wird (2,t) mit transzendentem t benutzt. Alle drei ausgewählten Realisierungen bestehen die strengen Geometrietests. Keine zusätzliche Inzidenz wurde zugelassen. GF(27) nicht separat benötigt.

## 3. Rangtest vor der Ergänzung

**hergeleitet** — Die gespeicherten ersten beiden Eckpunkte werden zu g_j,h_j skaliert, so dass g_j+h_j gleich dem gespeicherten Vertreter der dritten Ecke ist. Die Skalare werden durch ein nichtverschwindendes 2×2-Minor bestimmt. Der formale Raum F=K^216 besitzt die Koordinaten ρ_j,s_j pro Term. Pro farbigem Punkt und Gewichtskoordinate wird eine Relation aus den Eckzeilen s_j, −ρ_j, ρ_j−s_j eingetragen. Ihr Spann heißt N. Der Quotient F/N wird mittels freier Koordinaten einer reduzierten Zeilenstufenform realisiert.

Die lokalen Gewichtsränge werden direkt eliminiert; für B1 wird je farbigem Punkt der Rang der Normalen-Gewichts-Vektoren a_j⊗(g_j×h_j) bestimmt und mit dem Doppelten des lokalen Gewichtsrangs verglichen. Im Quotienten werden die drei Farbräume P₁,P₂,P₃ durch g_j⊗s_j, h_j⊗ρ_j, (g_j+h_j)⊗(ρ_j−s_j) erzeugt; W ist ihre Summe und U = W + ⟨g_j⊗ρ_j⟩. Die Ränge werden tatsächlich eliminiert, nicht aus Fables Satz R′ oder einer Dimensionsvermutung übernommen. Dünnbesetzte exakte Elimination mit QQ-Elementen, eigener GF(9)-Arithmetik und SymPy-Bruchkörperarithmetik über GF(3).

**gerechnet** — In allen drei Fällen wurde vor der Ergänzung das folgende Sollprofil erreicht:

| Größe | ℚ | GF(9) | F₃(t) |
|---|---:|---:|---:|
| ℓ | 108 | 108 | 108 |
| D | 135 | 135 | 135 |
| Summe lokaler B1-Ränge | 270 | 270 | 270 |
| rank N | 117 | 117 | 117 |
| e = D−rank N | 18 | 18 | 18 |
| m = 216−rank N | 99 | 99 | 99 |
| dim P₁,P₂,P₃ | 63,63,63 | 63,63,63 | 63,63,63 |
| dim W | 189 | 189 | 189 |
| dim U | 297 | 297 | 297 |
| x = 4ℓ−D−dim U | 0 | 0 | 0 |
| σ_f = 2ℓ−2D+3e | 0 | 0 | 0 |
| 3m−dim U | 0 | 0 | 0 |

Alle lokalen B1-Tests und alle 108 rechten Termraum-Rangtests (Rang 2) bestanden. Keine erste Abweichung. Das Programm stoppt vor der Ergänzung, falls x oder ein weiterer Sollwert abweicht. Die Rangrechnung ist eine neue Implementierung; kein zweiter separater Rangprüfer wurde geschrieben.

## 4. Ergänzung nach F27

**hergeleitet** — Wähle sämtliche 108 q_j=g_j⊗ρ_j und jeweils 63 unabhängige ursprüngliche Eckgeneratoren je Farbe. Der Konstruktor bildet die dualen Ausgabematrizen d_i aus den Spalten der Inversen der 297×297-Basiszeilenmatrix. Alle 88209 dualen Paarungen werden exakt kontrolliert. Der Kernterm verwendet u=[g_j h_j], v=[ρ_j;s_j], w=d_j. Mit w₁=g⊗s, w₂=h⊗ρ, w₃=(g+h)⊗(ρ−s) hat sein innerer Block die Form

```
[q, w1]
[w2, q+w2−w1−w3].
```

Für einen ausgewählten Eckgenerator a⊗b mit dualem d und bisherigem Kern-Ausgabeanteil z = Σ_j ⟨w_kj,d⟩ d_j wird wie in F27 ergänzt:

| Farbe | S = uvᵀ | R = u′v′ᵀ | Ausgaben zu S,R |
|---|---|---|---|
| 1 | (1,0)ᵀ(1,1) | (−1,1)ᵀ(0,1) | d, d+z |
| 2 | (1,−1)ᵀ(1,0) | (0,1)ᵀ(1,1) | d, d−z |
| 3 | (1,0)ᵀ(1,0) | (0,1)ᵀ(0,1) | d, d+z |

S+R=I₂; der innere Rang-eins-Faktor uvᵀ liefert die Eingabematrizen auᵀ und vbᵀ. Es entstehen zwei Terme pro Eckbasisvektor, also 108 + 2·189 = 486 Produkte. Quotientenbasis, Auswahl der Pivots, Projektivnormalisierung und Reihenfolge sind eigene deterministische Implementierungsentscheidungen. Die ersten 108 Produkte sind Kernterme, anschließend 378 Ergänzungsterme. Alle Faktoren sind nichtnull.

## 5. Rationale Nenneroptimierung

**gerechnet** — Die unnormierte Ergänzung bei (2,2) hat Nenner-kgV 36. Nach primitiver ganzzahliger Skalierung beider Eingabefaktoren je Produkt, mit Übertrag der Skalare in die Ausgabe, sinkt das Nenner-kgV auf 6. Dazu sei a=ggT(Lu)/L, L das kgV der Nenner von u, und analog b für v. Ersetze u durch u/a, v durch v/b, w durch abw. Das verändert jeden elementaren Tensor exakt um den Faktor eins. `normalize.py` implementiert diese Skalierung.

Sechs der geometrisch zulässigen Parameterpaare wurden vollständig bis zur Ergänzung und Nennerbestimmung verfolgt (keine anderen Kerne):

| (b,t) | kgV roh | kgV nach Normierung | Primzahlen nach Normierung |
|---|---:|---:|---|
| (2,2) | 36 | 6 | 2,3 |
| (−2,−2) | 180 | 6 | 2,3 |
| (−1,2) | 180 | 12 | 2,3 |
| (3,1) | 72 | 12 | 2,3 |
| (3,3) | 1440 | 24 | 2,3 |
| (2,−3) | 72 | 12 | 2,3 |

Nur das Hauptzertifikat (2,2) wurde unabhängig vollständig nachgeprüft und ausgeliefert. Für die endgültige JSON: u und v ganzzahlig, w mit Nennern aus {1,2,3,6}. Nennerhistogramm über alle 243486 Einträge: 1:237190; 2:2814; 3:2791; 6:691. Kein weiterer Primfaktor. Das Hauptzertifikat ist somit über ℤ[1/6] gültig. Keine globale Minimierung der Nennerprimzahlmenge oder vollständige rationale Parametersuche.

## 6. Unabhängige exakte Brent-Prüfung

**gerechnet** — `verify.py` importiert keinen Konstruktionscode und liest die endgültigen JSONs separat ein. Pro Körper werden alle 486 Faktortripel auf Form und Nichtnullheit kontrolliert. Die Koeffizienten werden als gekürzte rationale Zahlen, GF(9)-Residuen bzw. Polynombrüche gelesen. Für ℚ wird jeder Faktor mit dem aus der Datei bestimmten gemeinsamen Nenner L=6 multipliziert und im ganzzahligen Tensor mit Sollwert 0 oder L³ verglichen. GF(9) wird durch ganzzahlige Polynomkoeffizienten und Reduktion X²=2, modulo 3, geprüft. Für F₃(t) wird der gemeinsame monische Polynomnenner L aus den tatsächlichen Koeffizienten bestimmt. Nach Multiplikation jedes einzelnen Faktors mit L wird die Identität im Polynomring F₃[t] mit Sollwert 0 oder L³ geprüft. Die Polynomfaltung erfolgt mit exakten ganzzahligen Arrays und anschließend modularer Reduktion, ohne numerische Toleranz.

Für jedes i,h∈{0,1,2}, a,b∈{0,1}, j,k∈{0,…,98} wird geprüft:

$$\sum_{s=1}^{486}u_s[i,a]v_s[b,j]w_s[h,k]=\delta_{ab}\delta_{ih}\delta_{jk}.$$

| Kontrolle | ℚ | GF(9) | F₃(t) |
|---|---:|---:|---:|
| Produkte | 486 | 486 | 486 |
| Matrixeinheitenpaare | 1188 | 1188 | 1188 |
| Fehlerhafte Paare | 0 | 0 | 0 |
| Skalare Brent-Identitäten | 352836 | 352836 | 352836 |
| Fehlerhafte Identitäten | 0 | 0 | 0 |
| Erste Abweichung | keine | keine | keine |

**gerechnet** — Überlaufkontrolle: absolute obere Schranken der nichtreduzierten Koeffizientensummen im Prüfer sind 22674816 (ℚ), 31104 (GF(9)), 1990656 (F₃(t)); alle weit unter 2^62. Für den Symbolprüfer ist die maximale Länge eines nach Nennerbeseitigung erhaltenen Koeffizientenpolynoms 8. Die Prüfläufe melden PASS. Die SymPy-Faktorisierung gibt eine DeprecationWarning bezüglich der Sortierung modularer Ganzzahlen aus; die Faktorisierung und die exakte Prüfung sind erfolgreich. Symbolische Brüche werden vor Ausgabe kanonisch auf einen monischen Nenner gebracht (`canonical.py`). Konstruktor und Prüfer verwenden teilweise dieselbe SymPy-Bibliothek, aber unterschiedliche Tensorprüflogik. Kein unabhängiges zweites Modell.

**gerechnet** — Der separate Spezialisierungsvergleich in `specialize.py` setzt t=X, X²=2, im symbolischen Zertifikat ein und verwendet eine eigene Paararithmetik. Alle 243486 Koeffizienten stimmen mit dem direkt konstruierten GF(9)-Zertifikat überein. Abweichungen: 0.

## 7. Symbolischer Nenner und Körperabdeckung

**gerechnet** — Aus den gekürzten Koeffizienten der endgültigen JSON ergibt sich das monische Nenner-kgV

$$L(t)=t^5+t^4+2t^3+2t^2=t^2(t-1)(t+1)^2\in\mathbb F_3[t].$$

Die einzigen Nullstellen im algebraischen Abschluss sind 0,1,−1; Vielfachheiten 2,1,2. Der Nenner ist nicht bloß eine obere geometrische Abschätzung, sondern das tatsächliche kgV.

**hergeleitet** — Sei K ein Körper der Charakteristik 3 mit |K|>3. Wähle α∈K\GF(3). Dann ist L(α)≠0; die durch den Prüfer kontrollierten polynomialen Identitäten spezialisieren sich bei t=α, und Division durch L(α)³ ergibt die 486-Produkt-Identität über K. Insbesondere GF(9), GF(27), alle höheren endlichen Erweiterungen und sämtliche unendlichen Körper der Charakteristik 3 sind erfasst. GF(3) ist anders als bei F27 hier nicht erfasst: jede Spezialisierung des vorliegenden L in GF(3) verschwindet. Die strenge F108-Geometrie ist dort wegen 18 erforderlicher Punkte und nur 13 Punkten in PG(2,3) unmöglich. Dies ist keine Unmöglichkeitsaussage für beliebige 486-Produkt-Verfahren über GF(3) oder entartete F108-Realisierungen. Keine solche weitere Suche vorgenommen.

## 8. SHA-256 und Reproduktion

**gerechnet** — Endgültige Tensor-JSONs, Repo-Schema (`format_version`, `id`, `n`, `k`, `m`, `rank`, `ring`, `products`, je Produkt u,v,w):

```
892590267d73ab253692029b5e5f9dcb46d16f71313e4591f8351cf156472c64  3x2x99-r486-q-f108.json
533466590b3f9f2adea974a4420d872c0cf54dfc03f5dcdc539c0e2df63a298a  3x2x99-r486-gf9-f108.json
9483d24c16151483b3fc618197674925ec8bb06dcc8b378c4783e780238cbdda  3x2x99-r486-f3t-f108.json
```

**hergeleitet** — ZIP enthält Bericht, drei endgültige Zertifikate, drei neue beschriftete Kerne, rekonstruierten Originalkern, Konstruktor, Normierung, Symbolkanonisierung, unabhängigen Brent-Prüfer, Spezialisierungsvergleich, Parametersuche, Protokolle und SHA256SUMS. Python 3 mit SymPy und NumPy. In einem entpackten Verzeichnis:

```sh
python reconstruct.py
python build.py search
python build.py q 2 2 --rank-only
python build.py gf9 2 3 --rank-only
python build.py f3t 2 --rank-only
python build.py q 2 2
python normalize.py 3x2x99-r486-q-f108.json
python build.py gf9 2 3
python build.py f3t 2
python verify.py 3x2x99-r486-q-f108.json 3x2x99-r486-gf9-f108.json 3x2x99-r486-f3t-f108.json
python specialize.py
sha256sum -c SHA256SUMS
# optional: sechs rationale Parameterpaare bis zur Nennerbestimmung
python trials.py
```

Der Symbolaufbau wurde zunächst mit SymPy-internen Koeffizientenstrings ausgeführt; die kanonische Ausgabe wurde anschließend separat erzeugt und geprüft. Dieselbe Kanonisierung ist im ausgelieferten Konstruktor integriert. Die gesamte Reproduktionssequenz mit dem nachträglich integrierten Schritt wurde nicht nochmals von Anfang bis Ende durchlaufen. Alle ausgelieferten endgültigen JSONs wurden hingegen direkt geprüft; die Symbol-JSON blieb seit ihrem PASS unverändert. Der erste gemeinsame Prüflauf hatte einen korrigierten NumPy-Broadcasting-Fehler, danach liefen die Prüfungen erfolgreich. Der zuletzt erneut gestartete kombinierte Prüflauf wurde nach dem PASS der normalisierten rationalen und der GF(9)-Datei vom Zeitlimit abgeschnitten; der vorherige erfolgreiche separate Symbolprüflauf für dieselbe SHA-256 ist im Protokoll beigefügt.

## 9. Abbruch und Grenzen

**gerechnet** — Abbruch nach den drei Treffern, Nenneroptimierung und vollständiger Brent-Prüfung. Kein anderer Kern, kein Lean, kein Push, kein PR, keine Repo-Änderung.

**offen** — GF(3) und Charakteristik 2 nicht erfasst. Keine globale Minimierung der Nennerprimzahlmenge oder Produktzahl, keine Neuheitsprüfung, keine neue Aussage zur allgemeinen Modellschranke, keine externe Gegenlesung und kein Statuswechsel.
