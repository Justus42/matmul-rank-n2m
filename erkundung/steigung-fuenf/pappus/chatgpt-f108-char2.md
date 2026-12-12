Außerhalb der Stufen, ungeprüft, kein Status.

# F108 in Charakteristik 2: 486 Produkte bei m = 99

**gerechnet (Programm) — Volltreffer.** Das vollständige F108-Netz mit allen 9 Netzpunkten und 9 geometrischen Klassenschnittpunkten lässt sich schon über GF(4) realisieren. Mit unveränderten 108 Gewichtsspalten ergeben sich dort und über F₂(t) jeweils x = 0 und die vollständige Ergänzung zu 486 Produkten. Ein vom Konstruktor getrennter Prüfer hat beide endgültigen JSON-Dateien eingelesen: 1188 Matrixeinheitenpaare bzw. 352836 skalare Brent-Identitäten pro Körper, jeweils null Fehler.

**hergeleitet (Prosa).** Der gemeinsame Nenner aller Koeffizienten des symbolischen Zertifikats ist exakt

$$L(t)=t^3(t+1)^3=t^6+t^5+t^4+t^3.$$

Seine Nullstellen im algebraischen Abschluss sind genau 0 und 1, beide mit Vielfachheit 3. Damit folgt für jeden Körper K der Charakteristik 2 mit |K| > 2:

$$R_K(\langle3,2,99\rangle)\le486=5\cdot99-9.$$

Durch Wiederholung des 99er-Blocks erhält man die asymptotische obere Steigung 486/99 = 54/11 ≈ 4,909091. Der Gewinn gegenüber F27 (123/25) beträgt 3/275. Keine Aussage über die Optimalität oder den Körper F₂.

## 1. Lesestand

**übernommen.** Nur lesender Zugriff auf [Justus42/matmul-rank-n2m, main](https://github.com/Justus42/matmul-rank-n2m), Pfade unter `erkundung/steigung-fuenf/pappus/`. Der Branch-Kopf wurde nicht separat fixiert; zur Reproduzierbarkeit sind die beim Abruf gemeldeten Git-Blob-SHAs angegeben.

| Datei | Git-Blob-SHA | Verwendung |
|---|---|---|
| `claude/fable-umleitung.md` | `b4032a0e481db68cfcc030f49516250d1e825ee6` | §5: alle Dreiecksatome, Flip-Paarung |
| `begleitchat-f40-f108-bau.py` | `af47152a70dc0b3e99327cba47ec110739861caa` | Reihenfolge, Koordinaten und Gewichte |
| `begleitchat-f108-kern-gf11.json` | `df138a120c905f8fee08d08f340546edb20e9812` | Referenzkern |
| `3x2x99-r486-gf11-f108.json` | `71b981b6dea53eae8858f66f5a21df627ca52c90` | Format (Kopf inspiziert) |
| `chatgpt-f108-zertifikat.md` | `f24f1d11c2b914bc9f1ed7645b26d93c283d3c50` | Fächerquotient und F27-Ergänzung |
| `chatgpt-f27-char2.md` | `074608c0c3f318baa135b02e688f6d0573f62285` | Parametrisierung und Lift |
| `3x2x13-r64-gf4-new.json` | `dc2619c9d6606d01fbc291918fbecff3bfa404a5` | Kodierung GF(4) |
| `3x2x13-r64-f2t-g2-readable.json` | `84b7ca26a61397fd1b32e1d445f29d03393989db` | Polynombruchformat |

**gerechnet (Programm).** Direkter Netzwerkzugriff aus der Rechenumgebung war nicht verfügbar; Abruf über den GitHub-Connector. `source_check.py` rekonstruiert aus der gelesenen Bauvorschrift die 9802 Bytes des GF(11)-Kerns. Dessen Git-Blob-SHA stimmt mit dem Abruf exakt überein; SHA-256 `c4a82134663fe0c34601f13d76706dc6072aa1b8ba2bd05d77d414b2febf2e5a`. Beide neuen Kern-Dateien haben exakt dieselbe 18×108-Gewichtsmatrix in derselben Termreihenfolge. Das bereits vorhandene GF(11)-Tensorzertifikat wurde nicht erneut Brent-geprüft.

## 2. Geometrie: GF(4) genügt

**hergeleitet (Prosa).** Wie bei F27, mit w = s = t, verwende ich in Charakteristik 2:

$$\begin{aligned}
A_1&=(1,0,0),& A_2&=(0,0,1),& A_3&=(1,t^2+t+1,t^2),\\
B_1&=(0,1,0),& B_2&=(1,t,t),& B_3&=(1,1,t),\\
C_1&=(1,1,0),& C_2&=(0,1,1),& C_3&=(1,t,t^2).
\end{aligned}$$

Die Gerade ℓ_ik = A_i C_k enthält B_j mit j ≡ k − i + 1 (mod 3). Die neun Klassenpaar-Schnitte ergeben sich als normalisierte Kreuzprodukte der jeweiligen Geradennormalen. In GF(4) ist t = X mit X² + X + 1 = 0; die Kodierung ist 0, 1, 2 = X, 3 = X+1.

**gerechnet (Programm).** Die neun Netzpunkte über GF(4) sind:

| Farbe | Punkt 1 | Punkt 2 | Punkt 3 |
|---|---|---|---|
| A | (1,0,0) | (0,0,1) | (1,0,3) |
| B | (0,1,0) | (1,2,2) | (1,1,2) |
| C | (1,1,0) | (0,1,1) | (1,2,3) |

**gerechnet (Programm).** Sämtliche Klassenschnitte:

| Geradenpaar | GF(4) | F₂(t) |
|---|---|---|
| 11,23 | (1,2,0) | (1,t,0) |
| 11,32 | (1,3,0) | (1,t+1,0) |
| 12,21 | (1,1,1) | (1,1,1) |
| 12,33 | (1,3,3) | (1,t²,t²) |
| 13,22 | (0,1,2) | (0,1,t) |
| 13,31 | (1,3,1) | (1,1/t,1) |
| 21,33 | (1,1,3) | (1,1,t²) |
| 22,31 | (0,1,3) | (0,1,t/(t+1)) |
| 23,32 | (1,2,1) | (1,t,1) |

In beiden Körpern sind alle 18 geometrischen Punkte und alle neun Geraden verschieden. Jeder Sollpunkt liegt auf seiner Sollgeraden; jede der neun Geraden enthält genau fünf der 18 geometrischen Punkte (drei Netzpunkte und zwei Klassenschnitte). Insbesondere sind die Klassen {11,23,32}, {12,21,33}, {13,22,31} nicht konkurrent. Die neun Klassenschnittpunkte liefern je drei **farbig getrennte** Zusatzpunkte, also 27 farbige Zusatzpunkte. Alle 108 Termtripel sind kollinear und haben jeweils drei verschiedene Punkte.

**gerechnet (Programm).** In der zweiparametrigen F27-Normalform wurden alle vier Kombinationen w,s ∈ {X,X+1} geprüft: zwei gültige Konfigurationen (X,X) und (X+1,X+1); die beiden gemischten Paare scheitern an Klassenschnittkollisionen bzw. Konkurrenz. Für w=0 kollidiert B₂ mit A₁, für w=1 kollidiert C₃ mit B₃; für s=0 kollidiert B₃ mit C₁, für s=1 kollidiert C₃ mit B₂. Das ist keine Enumeration aller denkbaren projektiven Realisierungen; sie ist nach dem ersten Erfolg nicht erforderlich. Gewählt wurde (X,X) wie im früheren F27. Kein zusätzlicher Suchlauf in GF(8) oder GF(16).

## 3. Unabhängige Rangrechnung vor der Ergänzung

**hergeleitet (Prosa).** Aus jedem gespeicherten Termtripel (u_j,v_j,c_j) werden mittels eines nichtverschwindenden 2×2-Minors die Skalierungen g_j,h_j mit g_j+h_j=c_j bestimmt. Im formalen 216-dimensionalen Raum F mit Basis ρ_j,s_j pro Term sind die Eckzeilen s_j,ρ_j,ρ_j+s_j. Für jeden farbigen Punkt und jede der 18 Gewichtskomponenten wird die entsprechende gewichtete Summe als Relation in N eingefügt. Die lokale B1-Prüfung erfolgt mit den Vektoren a_j⊗(g_j×h_j).

Vor Quotientenbasiswahl wird in K³⊗F modulo K³⊗N eliminiert. Es gelten die Generatorlisten

$$P_1=\langle g_j\otimes s_j\rangle,\quad P_2=\langle h_j\otimes\rho_j\rangle,\quad P_3=\langle(g_j+h_j)\otimes(\rho_j+s_j)\rangle,$$
$$W=P_1+P_2+P_3,\qquad U=W+\langle g_j\otimes\rho_j\rangle.$$

Die Elimination verwendet Sparse-Dictionaries mit exakter Feldarithmetik. Über GF(4) werden die Feldoperationen mittels binärer Polynome modulo X²+X+1 berechnet, über F₂(t) mittels kanonisch gekürzter binärer Polynomquotienten. Keine Gleitkommaarithmetik.

**gerechnet (Programm).** Die folgenden Werte wurden in beiden Körpern separat berechnet (nicht vom GF(11)-Kern übernommen):

| Größe | GF(4) | F₂(t) |
|---|---:|---:|
| ℓ | 108 | 108 |
| Rang der Gewichtsmatrix | 18 | 18 |
| D | 135 | 135 |
| Summe der lokalen B1-Ränge | 270 | 270 |
| rank N | 117 | 117 |
| e = D − rank N | 18 | 18 |
| m = 2ℓ − rank N | 99 | 99 |
| dim P₁,P₂,P₃ | 63,63,63 | 63,63,63 |
| dim W | 189 | 189 |
| dim U | 297 | 297 |
| x = 4ℓ − D − dim U | 0 | 0 |
| σ_f = 2ℓ − 2D + 3e | 0 | 0 |
| 3m − dim U | 0 | 0 |

**gerechnet (Programm).** Lokale Profile, identisch in beiden Körpern: 9 Netzpunkte mit (Grad,Gewichtsrang,B1-Rang) = (30,12,24), 27 farbige Zusatzpunkte mit (2,1,2). Die drei Farbräume sind direkt und Q liefert 108 zusätzliche Richtungen. Alle 108 rechten Termräume haben im Quotienten Rang 2. Keine Abweichung vom Sollprofil; keine Abbruchbedingung ausgelöst.

## 4. Ergänzung nach F27

**hergeleitet (Prosa).** Durch freie Koordinaten der reduzierten Relationsmatrix realisiere ich F/N als K^99. Als Basis von K³⊗(F/N) dienen zunächst alle 108 Q-Generatoren, anschließend je 63 in Termreihenfolge gewählte ursprüngliche Eckgeneratoren pro Farbe. Die dualen Ausgabematrizen d_j sind die Spalten der Inversen dieser 297×297-Basismatrix. Die ersten 108 Produkte besitzen Eingabematrizen [g_j h_j] und [ρ_j;s_j] und Ausgabe d_j.

Zu einem ausgewählten Eckgenerator a⊗b der Farbe k mit dualer Matrix d_i berechne ich den bisherigen Ausgabeanteil z_i aus den 108 Kernprodukten. In Charakteristik 2 wird die erforderliche Ergänzung zu S_k d_i + R_k(d_i+z_i), mit folgenden Rang-eins-Faktoren in den inneren Indizes:

| Farbe | S_k | R_k |
|---|---|---|
| 1 | (1,0)^T(1,1) | (1,1)^T(0,1) |
| 2 | (1,1)^T(1,0) | (0,1)^T(1,1) |
| 3 | (1,0)^T(1,0) | (0,1)^T(0,1) |

Ein innerer Faktor uv^T ergibt Eingabematrizen au^T und vb^T. Die Minuszeichen aus dem GF(11)-Aufbau werden sämtlich zu Pluszeichen. Es entstehen 108 + 2·189 = 486 Produkte. Quotientenbasis, Auswahl der Eckbasis, normalisierte Punktvertreter und JSON-Serialisierung sind eigene deterministische Implementierungsentscheidungen, keine Änderungen am Flip-Bauplan.

**gerechnet (Programm).** Alle 88209 dualen Paarungen sind korrekt, alle 486 Faktortripel sind nichtnull. JSON-Schema wie im Repository: `format_version`, `id`, `n`, `k`, `m`, `rank`, `ring`, `products` mit je `u`, `v`, `w`. GF(4)-Koeffizienten werden als Dezimalstrings 0 bis 3 gespeichert, symbolische Koeffizienten als gekürzte Polynombruchstrings mit `^` als Potenzzeichen. Die ersten 108 Produkte sind Kernterme, anschließend 378 Ergänzungsterme.

## 5. Vollständige Brent-Prüfung und Nenner

**gerechnet (Programm).** `verify.py` importiert nichts aus `build.py`. Es liest die geschriebenen Zertifikate neu. Über GF(4) verwendet es eine separat ausgeschriebene Multiplikationstabelle; über F₂(t) liest es sämtliche Polynombruchstrings, kürzt sie und bestimmt den kgV L aller Nenner. Jeder Koeffizient wird mit L multipliziert, danach werden alle Brent-Gleichungen als binäre Polynomidentitäten geprüft (Zielwert 0 oder L³). Dazu wird jedes nichtnull Koeffizientenprodukt in das vollständige 1188×297-Ergebnisfeld akkumuliert und schließlich jeder Eintrag mit dem Soll verglichen. Auch Nullkoeffizienten, die in der sparsamen Akkumulation nicht vorkommen, werden beim abschließenden Vergleich geprüft. Kein Auswertungsstichprobentest als Ersatz für die symbolische Prüfung.

$$\sum_{j=1}^{486}u_j[i,a]v_j[b,c]w_j[h,d]=\delta_{ab}\delta_{ih}\delta_{cd},\qquad 0\le i,h<3,\;0\le a,b<2,\;0\le c,d<99.$$

| Kontrolle | GF(4) | F₂(t) |
|---|---:|---:|
| Produkte | 486 | 486 |
| Matrixeinheitenpaare | 1188 | 1188 |
| Fehlerhafte Paare | 0 | 0 |
| Skalare Brent-Identitäten | 352836 | 352836 |
| Fehlerhafte Gleichungen | 0 | 0 |
| Termtyp (2,2) | 108 | 108 |
| Termtyp (1,1) | 378 | 378 |
| Andere Termtypen | 0 | 0 |
| Δ_A, Δ_B | 0,0 | 0,0 |

Die Eingaberänge werden unabhängig durch sämtliche 2×2-Minoren (bis zum ersten nichtnull Minor) bestimmt. Die Splitdefekte sind 486+108−594=0.

**gerechnet (Programm).** Die Faktorisierung des aus den serialisierten Koeffizienten bestimmten gemeinsamen Nenners lautet:

| Irreduzibler Faktor | Grad | Exponent |
|---|---:|---:|
| t | 1 | 3 |
| t+1 | 1 | 3 |

Keine weiteren Faktoren. Somit L=t³(t+1)³. Die Spezialisierung des symbolischen Zertifikats bei X∈GF(4) stimmt koeffizientenweise mit dem separat konstruierten GF(4)-Zertifikat überein: 486·(6+198+297)=243486 verglichene Koeffizienten, null Abweichungen.

**hergeleitet (Prosa).** Für jeden Körper K der Charakteristik 2 und jeden Parameter a∈K\{0,1} gilt L(a)≠0. Die nach Nennerbeseitigung geprüften polynomialen Brent-Identitäten spezialisieren sich; Division durch L(a)^3 liefert die Tensoridentitäten über K. Damit sind GF(4), GF(8), GF(16), alle größeren endlichen Körper der Charakteristik 2 sowie alle unendlichen Körper dieser Charakteristik abgedeckt. Es werden weder primitive dritte Einheitswurzeln noch ein bestimmter Erweiterungsgrad benötigt. Bei weiteren Spezialisierungen könnten einzelne Produkte verschwinden; dies schadet der oberen Schranke nicht. Für die Schlussfolgerung ist keine neue Rangprüfung der spezialisierten Kerne erforderlich.

## 6. Dateien, SHA-256 und Reproduktion

**gerechnet (Programm).** SHA-256 der endgültigen Tensorzertifikate:

```text
1c6b74453622fe275a9596349d861712030b88b0b83866027885ebb53d9517d5  3x2x99-r486-gf4-f108.json
6e59e25680da8a65fa8f41f1fa471faf55747f3e16880f47aa8b66545dea0e65  3x2x99-r486-f2t-f108.json
```

Das ZIP `f108-char2-skripte.zip` enthält diesen Bericht, beide Tensorzertifikate, beide Kernel-JSONs, den rekonstruierten Referenzkern, `build.py`, `verify.py`, `source_check.py`, die Programmlogs und `SHA256SUMS`. Reproduktion aus dem entpackten Verzeichnis mit Python 3 (getestet mit 3.13) und SymPy für die abschließende Nennerfaktorisierung:

```sh
python3 build.py search
python3 build.py gf4
python3 build.py f2t
python3 source_check.py
python3 verify.py 3x2x99-r486-gf4-f108.json
python3 verify.py 3x2x99-r486-f2t-f108.json 3x2x99-r486-gf4-f108.json
sha256sum -c SHA256SUMS
```

**gerechnet (Programm).** Beide endgültigen Brent-Prüfungen enden mit `PASS`. Ein erster Prüflauf scheiterte an einem Tippfehler in der Metadaten-Assertion (vier statt fünf Vergleichswerte); nach Korrektur wurden beide vollständigen Prüfungen neu ausgeführt. Die Konstruktion und Zertifikate waren davon unberührt. SymPy meldete eine DeprecationWarning bei der Faktorsortierung, die Faktorisierung selbst wurde vollständig ausgeführt. Konstruktor und Prüfer benutzen dieselbe Python-Laufzeit, aber getrennte Feldarithmetik und keinen gemeinsamen Konstruktionscode.

## 7. Abschluss und Grenzen

**gerechnet (Programm).** Ziel erreicht beim GF(4)-Test und dem Lift derselben Parameterwahl nach F₂(t). Abbruch nach den vollständigen Brent-Prüfungen. Keine separaten GF(8)- oder GF(16)-Zertifikate, weil die Nennerrechnung deren Existenz bereits liefert. F₂ nicht verfolgt. Kein Lean, keine Änderung am Repository, kein Push, kein PR.

**offen.** Keine Optimalitätsaussage, keine externe Neuheitsprüfung, keine Gegenprüfung der allgemeinen Sätze R′ und T oder der Modellgrenze aus Fables Bericht. Die direkte Tensorprüfung hängt nicht von diesen allgemeinen Aussagen ab. Die neu erzeugten Dateien und die exakten Prüfprotokolle stehen zur unabhängigen Gegenrechnung bereit. Kein Statuswechsel.
