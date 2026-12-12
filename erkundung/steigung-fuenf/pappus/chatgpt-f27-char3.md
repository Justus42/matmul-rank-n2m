Außerhalb der Stufen, ungeprüft, kein Status.

# F27 in Charakteristik 3: 123 Produkte bei m = 25, einschließlich GF(3)

## 0. Ergebnis

**gerechnet** — Volltreffer über GF(3), GF(9) und F₃(t). Alle drei Konstruktionen verwenden genau die 27 gewichteten Termtripel des ursprünglichen F27-Kerns, liefern x = σ_f = 0 und ergeben nach Ergänzung 123 Produkte. Der getrennte Prüfer kontrolliert pro Zertifikat alle 300 Matrixeinheitenpaare bzw. 22.500 skalaren Brent-Identitäten; sämtliche Fehlerzahlen sind null. Der direkte GF(3)-Treffer besitzt drei zusätzliche geometrische Inzidenzen; keine davon wird als zusätzliche Termecke verwendet. Die strenge Realisierung ohne zusätzliche Inzidenzen gelingt über GF(9) und F₃(t).

**hergeleitet** — Für jeden Körper K der Charakteristik 3 gilt somit

$$R_K(\langle 3,2,25\rangle)\leq123=5\cdot25-2.$$

Der direkte GF(3)-Treffer genügt bereits für sämtliche solchen Körper durch Basiswechsel. Die obere Steigung aus direkter Wiederholung des Blocks ist 123/25 = 4,92. Der symbolische Lift hat das Nenner-kgV L(t) = t³ − t; seine Spezialisierungen gelten in allen Körpern der Charakteristik 3 mit mehr als drei Elementen. GF(3) ist durch das separate Primkörperzertifikat erfasst, nicht durch Spezialisierung des ausgelieferten symbolischen Zertifikats.

## 1. Lesestand

**hergeleitet** — Nur lesender Zugriff auf [Merge von PR #1030](https://github.com/Justus42/matmul-rank-n2m/pull/1030), Merge-Commit `9e5a75007c340ce1e5d43536f8e8efb094f12d63`. Der Connector meldet merged=true. Pfade relativ zu `erkundung/steigung-fuenf/pappus/`. Die folgenden Quellen wurden inhaltlich bzw. für das Schema gelesen; große Tensor-JSONs wurden nicht erneut vollständig geprüft.

| Datei | Git-Blob-SHA | Nutzung |
|---|---|---|
| `claude/fable-e4.md` | `2871ee910e0f89bf075051f90f7af695eb25599c` | §5, Gewichte und Termtripel |
| `begleitchat-f27-kern-gf11.json` | `b2647beeefee224caf8c6d6f9871744317796de8` | Originalkern, auf main abgerufen |
| `chatgpt-f27-char2.md` | `074608c0c3f318baa135b02e688f6d0573f62285` | Quotient, Rangtest, Lift |
| `chatgpt-f27-q.md` | `dcfdb86c5386824cc0b436bc8c33d199f7251b2c` | Vorzeichen in ungerader Charakteristik, Parameterform und Ergänzung |
| `3x2x25-r123-q-f27.json` | `4d6d525ceb47d8467d7c476f70e10be2067e307d` | Kopf und Schema |
| `3x2x25-r123-f2t-f27.json` | `aa684aff002c0385b5fdc2b2b9bfae81d38a892d` | Symbolisches Schema |
| `3x2x15-r74-gf3.json` | `88102ae1aea79efbdc39cbff0c668d3175b78c6d` | GF(3)-Schema |
| `3x2x13-r64-gf4-new.json` | `dc2619c9d6606d01fbc291918fbecff3bfa404a5` | Erweiterungskörper-Kodierung |
| `3x2x25-r123-gf11-f27.json` | `3744f49949608310fa525b1bbdb558f36dae90c6` | F27-Schema |

Die ersten vier Quellen wurden auf main gelesen; der Abruf der Abschnitte aus dem rationalen Bericht und des Kopfs des Char2-Berichts am festen Merge-Commit bestätigt deren Blob-SHAs. Für Fables Text und die Originalkern-JSON wurde kein zusätzlicher Abruf am festen Commit durchgeführt. Der lokale Git-Netzzugriff war nicht verfügbar; die Quellen wurden über den GitHub-Connector gelesen. Keine fremden Skripte ausgeführt.

**gerechnet** — Die 27 Tripel und ihre Gewichte wurden aus dem GF(11)-Kern in beschrifteter Form übernommen. Rückübersetzung mit den GF(11)-Koordinaten aus §5 und Serialisierung im Originalformat reproduziert den vollständigen Git-Blob-SHA `b2647beeefee224caf8c6d6f9871744317796de8`. Der Konstruktor kontrolliert dies vor jeder Rechnung. Damit ist insbesondere die Reihenfolge der 27 Terme samt Gewichtsmatrix identisch.

## 2. Geometrie und Suche

**hergeleitet** — Benutze die Zweiparameterform aus dem rationalen Bericht, jetzt modulo 3:

```
A1=(1,0,0), A2=(0,0,1), B1=(0,1,0),
C1=(1,1,0), C2=(0,1,-1),
B2=(b,1,-1), B3=(1,1,t), C3=(b,1,t),
A3=(b,b+t(b-1),t).
```

Die Zusatzpunkte sind die Kreuzprodukte der Normalen der jeweils zwei vorgegebenen Geraden: ap = A2C1 ∩ A1C2, bp = A1C1 ∩ A3C2, cp = A1C3 ∩ A3C1. Die neun Sollgeraden sind in der Reihenfolge des Originals A1C1, A1C3, A2C1, A2C3, A2C2, A3C3, A1C2, A3C1, A3C2. Der Test normalisiert projektiv, kontrolliert zwölf verschiedene Punkte, neun verschiedene Geraden, alle 108 Punkt-Geraden-Paare und die Kollinearität aller 27 tatsächlichen Tripel.

**gerechnet** — Vollständige Enumeration der Parameterpaare (b,t) in dieser Form. Die Fehlermeldung bezeichnet jeweils den ersten abweichenden Test:

| Körper | Paare | Nullpunkt/-gerade | Punktkollision | Inzidenzabweichung | Streng gültig |
|---|---:|---:|---:|---:|---:|
| GF(3) | 9 | 5 | 3 | 1 | 0 |
| GF(9) | 81 | 17 | 15 | 19 | 30 |

Über GF(3) ist das Paar (2,1) die einzige Realisierung im Ansatz mit zwölf verschiedenen Punkten und neun verschiedenen Geraden. Es hat sämtliche Sollinzidenzen und zusätzlich:

- bp auf A2C3,
- cp auf A2C2,
- ap auf A3C3.

Die drei Zusatzpunkte liegen also jeweils auf drei statt zwei Netzgeraden. Das ergibt 36 statt 33 geometrische Inzidenzen. Keine der drei neuen Inzidenzen wird in den Termtripeln genutzt. Da der Rangtest direkt aus den unveränderten Termtripeln erfolgt und die fertige Tensoridentität separat geprüft wird, wurde dieser Kandidat trotz der zusätzlichen Inzidenzen zugelassen. Dies ist die entscheidende eigene Entscheidung gegenüber dem strengen Geometrietest des Char2-Berichts. Es wird keine Anwendung von Satz R auf dieses erweiterte Inzidenzmuster vorausgesetzt.

**gerechnet** — Über GF(9) mit X² = −1 = 2 ist der erste streng gültige Kandidat (b,t)=(2,X). Das Polynom X²+1 hat keine Nullstelle in GF(3), ist also irreduzibel. Kodierung a+3b bezeichnet a+bX mit a,b ∈ {0,1,2}. Der symbolische Lift verwendet (b,t)=(2,t). Die normierten Koordinaten der beiden endlichen Treffer:

| Punkt | GF(3) | GF(9), Kodierung |
|---|---|---|
| A1 | (1,0,0) | (1,0,0) |
| A2 | (0,0,1) | (0,0,1) |
| A3 | (1,0,2) | (1,7,6) |
| ap | (1,1,2) | (1,1,2) |
| B1 | (0,1,0) | (0,1,0) |
| B2 | (1,2,1) | (1,2,1) |
| B3 | (1,1,1) | (1,1,3) |
| bp | (1,2,0) | (1,4,0) |
| C1 | (1,1,0) | (1,1,0) |
| C2 | (0,1,2) | (0,1,2) |
| C3 | (1,2,2) | (1,2,6) |
| cp | (0,1,1) | (1,8,7) |

Die GF(9)- und die symbolische Realisierung bestehen den strengen Inzidenztest. GF(27) wurde nicht mehr separat durchsucht, da das Ziel bereits über GF(3) und GF(9) erreicht ist.

## 3. Rangprüfung des Kerns vor der Ergänzung

**hergeleitet** — Zu jedem Term skaliere ich die ersten zwei Vertreter zu g_j,h_j mit g_j+h_j gleich dem normierten dritten Punkt. Die Skalierung wird mit einem nichtverschwindenden 2×2-Minor berechnet. Die lokalen Gewichtsrelationen werden in F=K^54 mit Basis ρ_j,s_j als die Eckzeilen s_j, −ρ_j, ρ_j−s_j eingetragen. Das sind 48 Zeilen. Ihr Spann heißt N. Der Quotient F/N wird durch die freien Koordinaten der reduzierten Zeilenstufenform realisiert. Die Normalen η_j=g_j×h_j liefern den lokalen B1-Test: An jedem farbigen Punkt ist der Rang von a_j⊗η_j doppelt so groß wie der Rang der Gewichte a_j. Die Rechnung verwendet exakt die gleichen 27 Gewichtsspalten wie der GF(11)-Kern.

Im Quotienten werden die drei Farbräume P1,P2,P3 von den Eckvektoren g⊗s, h⊗ρ, (g+h)⊗(ρ−s) erzeugt; W=P1+P2+P3 und U=W+⟨g_j⊗ρ_j⟩. Die Ränge werden durch exakte Elimination im Quotienten ermittelt, nicht aus Satz R oder einer geometrischen Dimensionsvermutung übernommen.

**gerechnet** — In allen drei Fällen:

| Größe | GF(3) | GF(9) | F₃(t) |
|---|---:|---:|---:|
| ℓ | 27 | 27 | 27 |
| D | 33 | 33 | 33 |
| Summe lokaler B1-Ränge | 66 | 66 | 66 |
| rank N | 29 | 29 | 29 |
| e=D−rank N | 4 | 4 | 4 |
| m=54−rank N | 25 | 25 | 25 |
| Farbränge | (16,16,16) | (16,16,16) | (16,16,16) |
| dim W | 48 | 48 | 48 |
| dim U | 75 | 75 | 75 |
| x=4ℓ−D−dim U | 0 | 0 | 0 |
| σ_f=2ℓ−2D+3e | 0 | 0 | 0 |
| 3m−dim U | 0 | 0 | 0 |

Die lokalen B1-Gleichheiten werden einzeln kontrolliert. Sämtliche rechten Termräume haben Rang 2. Die Farbräume sind direkt und die 27 Q-Generatoren unabhängig modulo W. Die Rechnung ist unabhängig von der Annahme, dass ein Zusatzpunkt geometrisch auf genau zwei Geraden liegt.

## 4. Ergänzung

**hergeleitet** — Wähle alle 27 Vektoren q_j=g_j⊗ρ_j und je 16 Eckgeneratoren pro Farbe als Basis des 75-dimensionalen Raums. Der Konstruktor invertiert die Zeilenmatrix B dieser Basis und überprüft sämtliche 5.625 dualen Paarungen. Die Spalten von B⁻¹ sind die dualen Ausgabematrizen d_i. Für die ersten 27 Produkte werden u=[g_j h_j], v=[ρ_j;s_j] und w=d_j eingesetzt.

Mit w1=g⊗s, w2=h⊗ρ, w3=(g+h)⊗(ρ−s) haben die inneren Blöcke eines Kernterms die Form

```
[q, w1]
[w2, q+w2−w1−w3].
```

Für einen ausgewählten Eckvektor a⊗b mit dualer Ausgabe d sei z der mit dessen dualer Koordinate gewichtete Kern-Ausgabeanteil. Die Ergänzung benutzt dieselben Rang-eins-Faktoren wie im rationalen Bericht:

| Farbe | S | R | Ausgaben zu S,R |
|---|---|---|---|
| 1 | (1,0)^T(1,1) | (−1,1)^T(0,1) | d, d+z |
| 2 | (1,−1)^T(1,0) | (0,1)^T(1,1) | d, d−z |
| 3 | (1,0)^T(1,0) | (0,1)^T(0,1) | d, d+z |

S+R=I₂; jedes uv^T in den inneren Indizes liefert Eingabefaktoren au^T und vb^T. Damit ergeben sich 27+2·48=123 Produkte. Quotientenbasis, Wahl der Pivots, Projektivnormalisierung und Reihenfolge der Ergänzung sind deterministische eigene Implementierungsentscheidungen.

## 5. Unabhängige exakte Brent-Prüfung

**gerechnet** — `verify.py` liest die endgültigen JSON-Dateien separat neu ein und importiert nichts aus `build.py`. GF(3) wird mit Ganzzahlresten geprüft, GF(9) mit separat ausgeschriebener Multiplikationsformel für X²=2. Für den symbolischen Fall werden die Koeffizienten als gekürzte Polynombrüche modulo 3 gelesen und das kgV aller Nenner bestimmt. Nach Multiplikation jedes einzelnen Koeffizienten mit L werden alle Identitäten im Polynomring F₃[t] mit Sollwert 0 oder L³ geprüft, ohne Stichproben oder numerische Näherung.

Für alle i,h=0,1,2, a,b=0,1, c,d=0,…,24 wird getestet:

$$\sum_{j=1}^{123} u_j[i,a]v_j[b,c]w_j[h,d]=\delta_{ab}\delta_{ih}\delta_{cd}.$$

| Kontrolle | GF(3) | GF(9) | F₃(t) |
|---|---:|---:|---:|
| Produkte | 123 | 123 | 123 |
| Matrixeinheitenpaare | 300 | 300 | 300 |
| Fehlerhafte Paare | 0 | 0 | 0 |
| Skalare Brent-Identitäten | 22.500 | 22.500 | 22.500 |
| Fehlerhafte Identitäten | 0 | 0 | 0 |
| Termtyp (2,2) | 27 | 27 | 27 |
| Termtyp (1,1) | 96 | 96 | 96 |
| Andere Termtypen | 0 | 0 | 0 |

Alle Faktoren sind nichtnull; die Eingaberänge werden unabhängig über 2×2-Minoren bestimmt. Im symbolischen Fall ändert die gemeinsame nichtnull Skalierung mit L die Ränge nicht. Die Spezialisierung des symbolischen Zertifikats bei t=X in GF(9) reproduziert exakt alle 16.113 Koeffizienten des separat konstruierten GF(9)-Zertifikats (Abweichungen: 0).

## 6. Nenner und Körperabdeckung

**gerechnet** — Das monische kgV aller gekürzten Koeffizientennenner des ausgelieferten symbolischen JSON lautet

$$L(t)=t^3-t=t(t-1)(t+1).$$

Die drei Faktoren haben jeweils Vielfachheit eins. Seine Nullstellen im algebraischen Abschluss sind genau 0,1,−1, also alle drei Elemente des Primkörpers. Keine weiteren Faktoren. Der Prüfer bestimmt das kgV aus den tatsächlich serialisierten Einträgen und nicht aus einer geometrischen Parameterannahme.

**hergeleitet** — Ist K ein Körper der Charakteristik 3 mit mehr als drei Elementen, wähle α∈K\F₃; dann ist L(α)≠0. Die polynomiale Brent-Identität spezialisiert sich, und Division durch L(α)³ ergibt das gewünschte Verfahren über K. Damit sind insbesondere GF(9), GF(27) und alle höheren endlichen Erweiterungen sowie sämtliche unendlichen Körper erfasst.

Für K=GF(3) ist die Spezialisierung dieses symbolischen Zertifikats an keiner Stelle möglich. Das separate GF(3)-Zertifikat ist jedoch bereits ein Verfahren mit 123 Produkten. Jede Einbettung des Primkörpers in einen Körper K der Charakteristik 3 transportiert die Brent-Identitäten. Also ist die gesamte Charakteristik 3 sogar ohne den symbolischen Lift abgedeckt. Es ist nicht erforderlich, für GF(27) eine eigene JSON auszugeben.

## 7. SHA-256, Dateien und Reproduktion

**gerechnet** — SHA-256 der endgültigen Tensorzertifikate (auch in `SHA256SUMS`):

```
1dc877910e2eb1ad9a69349b08d1f0220c62f912f464e91557b87116d65aeb1f  3x2x25-r123-f3t-f27.json
fbf63db2760c9a8452690fcb2ce9978a78e01c0e7250d56ead5a5a927ddd5c35  3x2x25-r123-gf3-f27.json
4d50bae1da8c64a881f34a1f7027e19f680174d63fc5a762c5e0664bdf234695  3x2x25-r123-gf9-f27.json
```

**hergeleitet** — JSON-Kopf und Produktstruktur wie im Repo: `format_version`, `id`, `n`, `k`, `m`, `rank`, `ring`, `products`; je Produkt `u`, `v`, `w`. GF(3)-Koeffizienten sind Dezimalstrings 0,1,2. GF(9)-Koeffizienten sind Dezimalstrings 0,…,8 in der oben angegebenen Kodierung. F₃(t)-Koeffizienten sind Polynombruchstrings mit ^ als Potenzzeichen und Auswertung modulo 3; Vorzeichen und Einheit im Nenner werden vom Prüfer kanonisiert. Die ersten 27 Produkte sind jeweils der F27-Kern. Die begleitenden Kern-JSONs im ZIP enthalten die beschrifteten Punkte, Tripel und Gewichtsspalten in lesbarer Form.

Das ZIP enthält `build.py`, `verify.py`, drei Tensor-JSONs, drei Kern-JSONs, `build.log`, `verify.log`, `SHA256SUMS` sowie diesen Bericht. Reproduktion mit Python und SymPy:

```sh
python build.py
python verify.py
sha256sum -c SHA256SUMS
```

**gerechnet** — Beide Programmläufe enden ohne Fehler. SymPy gibt bei der Faktorsortierung eine DeprecationWarning zu Vergleichen modularer Ganzzahlen aus; Faktorisierung, symbolische Prüfung und Spezialisierungsvergleich laufen vollständig durch. SymPy stellt in seinem Bruchkörper äquivalente Ausdrücke wie 2/2 und 1 nicht immer strukturell identisch dar. Der Konstruktor prüft solche Gleichheiten daher durch exakte Differenz null, und der unabhängige Prüfer verwendet kanonisierte Polynome. Kein numerisches Toleranzkriterium.

## 8. Abbruch und Grenzen

**gerechnet** — Abbruch nach den drei Treffern und vollständiger Brent-Prüfung. Keine weiteren Kerne, kein Lean, kein Push, kein PR, keine Repo-Änderung. Die Geometriesuche war eine vollständige Enumeration innerhalb der angegebenen Zweiparameterform über GF(3) und GF(9); keine vollständige Aufzählung aller denkbaren projektiven Konfigurationen. Nur der erste streng gültige GF(9)-Kandidat wurde bis zur Ergänzung verfolgt. GF(27) nicht separat getestet.

**offen** — Keine Behauptung über Optimalität des Rangs oder des Nenner-kgV, keine externe Neuheitsprüfung, keine unabhängige Gegenlesung durch ein weiteres Modell. Die zusätzliche GF(3)-Inzidenzstruktur ist nicht mit der strengen 33-Inzidenzen-Fassung gleichzusetzen; eine Verwendung von Satz R dafür wäre gesondert zu rechtfertigen. Die direkte exakte Tensorprüfung benötigt Satz R nicht. Kein Statuswechsel.
