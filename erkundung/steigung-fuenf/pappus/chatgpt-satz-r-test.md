Außerhalb der Stufen, ungeprüft, kein Status.

# Satz R und Verlustbuchhaltung – vier exakte Kerntests

## 0. Ergebnis

**gerechnet** — Alle vier genannten Dateien erfüllen die geometrischen Voraussetzungen von Satz R. Die unabhängig aufgebauten Matrizen ergeben in der Reihenfolge F27, F27-Zufallsbasis, GKS27 und 64er die Schlupfdimensionen 0, 0, 3, 0, jeweils auf beiden Wegen. Die punktweise Verlustregel und die Rangbuchhaltung stimmen für beide verlangten x=0-Kerne; sogar jeder einzelne Punkt erfüllt die Verlustregel mit Gleichheit. Kein Ausschluss, keine Abweichung, keine Teilkernsuche.

**übernommen / Quellen** — Repository [Justus42/matmul-rank-n2m](https://github.com/Justus42/matmul-rank-n2m), nur lesend. `main` wurde auf [`3c858552d4afe3016b37d5bb1d11dd44a2e71fea`](https://github.com/Justus42/matmul-rank-n2m/commit/3c858552d4afe3016b37d5bb1d11dd44a2e71fea) festgeschrieben (Merge PR #1029, „Binäres Verfahren bei achtzehn Spalten und Familienschranke“). Alle folgenden Dateien unter `erkundung/steigung-fuenf/pappus/` wurden an diesem Commit gelesen:

- [`claude/fable-e4.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3c858552d4afe3016b37d5bb1d11dd44a2e71fea/erkundung/steigung-fuenf/pappus/claude/fable-e4.md), §1, §4, §5, §7; Blob `2871ee910e0f89bf075051f90f7af695eb25599c`.
- `claude/fable-dichte-bloecke-codes.md`, Definition B1 und §2 (duales Kriterium/Punktsatz).
- `begleitchat-f27-kern-gf11.json`, Blob `b2647beeefee224caf8c6d6f9871744317796de8`.
- `begleitchat-f27-kern-gf11-zufall.json`, Blob `d84e657b9a014d755a84ff77fabea6ad3a199115`.
- `chatgpt-gks27-best-smallcore.json`, Blob `f989f8c1d9cb4a93a072d28dd010461b7fb491c4`.
- `chatgpt-g2-unter-14-best-7-14-714.json`, Blob `605d9dd2ce34787bc804f5c3c27da1991f123017`.

**gerechnet / Reproduzierbarkeit** — Die vier Eingaben wurden über GitHub gelesen und lokal bytegetreu rekonstruiert; alle vier Git-Blob-SHA1 stimmen mit den Serverangaben überein. Kein direkter Git-Checkout (DNS im Rechencontainer nicht verfügbar); die Leseschnittstelle funktionierte. Die Eingaben, der Hash-Prüfer, die beiden Matrixaufbauten und der vollständige Ergebnisauszug sind im ZIP enthalten. Keine Repository-Änderung.

**Abgrenzung** — Der Auftrag sagt „drei Kerne“, nennt aber vier Dateien: zwei Belegungen desselben F27-Netzes und zwei weitere Kerne. Alle vier werden geprüft. Der GKS27-Kern ist durch Dateiname und Blob eindeutig; sein JSON nennt `trial=615`, nicht 234. Eine Gleichsetzung der Kandidatennummer 234 mit diesem Suchlauf ist nicht zusätzlich verifiziert. Maßgeblich ist die ausdrücklich genannte Datei.

## 1. Rechenwege

**gerechnet (Verfahren A, volle Matrix)** — Aus jedem farbigen Tripel wird der projektive Normalenvektor η_t durch Kreuzprodukt berechnet und auf erste Nichtnullkoordinate 1 normiert. Die Spalten a_t sind die Gewichte (Transponieren der e×ℓ-Matrix im JSON). Je Term drei Unbekannte λ_(t,i), je Farbe eine. Eine Zeile je Term erzwingt Σ_i λ_(t,i)=0. Je farbigem Punkt c werden 3e Zeilen für Σ_(t∋c) λ_(t,c) η_t⊗a_t=0 eingefügt, einschließlich redundanter und möglicher Nullzeilen. Keine Verwendung von I_c, κ_(c,τ), B1 oder der erwarteten Schlupfdimension bei der Konstruktion dieser Matrix. Nullität = 3ℓ − Rang. Die Normierung η_t ist für sämtliche Gleichungen konsistent.

**gerechnet (Verfahren B, komprimiert)** — Die Terme werden nach geometrischer Gerade (nicht nach gefärbtem Tripel) gruppiert. Jeder Netzpunkt hat drei benutzte Geraden, jeder Zusatzpunkt zwei. Zusätzlich wird die geometrische Inzidenz mit *allen* neun Geraden geprüft: keine unbeabsichtigte dritte Gerade am Zusatzpunkt. Jede Gerade enthält genau einen Netzpunkt jeder Farbe, und die beiden Geraden eines Zusatzpunkts haben keinen gemeinsamen Netzpunkt. Die Gewichte jeder gesamten Gerade sind linear unabhängig. Für jeden Netzpunkt wird die Normalenrelation aus dem Kern der 3×3-Matrix seiner Normalen berechnet; die Relation hat Dimension 1 und alle drei Koeffizienten sind ungleich null. W_(τ,c) enthält ausschließlich die Gewichte der Terme, die tatsächlich durch c laufen. I_c wird aus den vereinigten Annihilatorbasen der drei W_(τ,c) per Nullraum berechnet. Jede Basisrichtung v von I_c liefert eine Spalte mit Block κ_(c,τ)v an Gerade τ, sonst null. Rang der resultierenden (9e)×Σ dim I_c-Matrix liefert ihre Nullität. Kein Zugriff auf Rang oder Nullraum der vollen Matrix.

**gerechnet (gemeinsame Arithmetik)** — Beide Aufbauten benutzen denselben exakten modularen Gauß-Jordan-Kern (Python-Integer, modulare Inversen, keine Gleitkommazahlen). Die beiden Matrixaufbauten sind unabhängig, die Rangroutine ist gemeinsam. B1 wird separat über Rang der lokalen Tensorproduktspalten = 2 Rang der lokalen Gewichte geprüft. D = Summe der lokalen Gewichtränge über alle farbigen Punkte; σ_f = 2ℓ − 2D + 3e und x = s − σ_f. Keine gespeicherten Rangwerte als Eingabe für die Rechnung.

## 2. Ergebnis der beiden Nullitätsrechnungen

**gerechnet** — Alle vier Datensätze haben neun Geraden und neun Netzpunkte, drei pro Farbe. Alle Zusatzpunkte entsprechen den Voraussetzungen. Alle Geraden haben unabhängige Gewichtsspalten. B1 stimmt an jedem Punkt. Die skalare Normalenrelationsmatrix C hat stets Rang 6.

| Kern | Körper | e | ℓ | D | σ_f | B1 | Volle Matrix (Zeilen×Spalten; Rang) | Komprimiert (Zeilen×Spalten; Rang) | s voll | s komp. | x |
|---|---|---:|---:|---:|---:|---|---|---|---:|---:|---:|
| F27 | GF(11) | 4 | 27 | 33 | 0 | ja | 171×81; 81 | 36×15; 15 | 0 | 0 | 0 |
| F27 (Zufallsbasen) | GF(11) | 4 | 27 | 33 | 0 | ja | 171×81; 81 | 36×15; 15 | 0 | 0 | 0 |
| GKS27 (Datei best-smallcore) | GF(11) | 4 | 27 | 33 | 0 | ja | 135×81; 78 | 36×15; 12 | 3 | 3 | 3 |
| 64er | GF(7) | 2 | 14 | 17 | 0 | ja | 74×42; 42 | 18×8; 8 | 0 | 0 | 0 |

**gerechnet** — Die Folgerung x = ℓ − 3e − Σ dim I_c bei s=0 und B1 stimmt für F27 (beide Basen) mit 27−12−15=0 und für den 64er mit 14−6−8=0. Beim GKS27 gilt s=3; die Folgerung mit s=0 ist dort nicht anwendbar, obwohl auch dort Σ dim I_c=15 und B1 gilt. Die nichtverschwindende Schlupfdimension ist auf beiden Wegen 3.

## 3. F27, punktweise

**gerechnet** — κ_c = e − Rang(V_c), u_c = Anzahl der Terme auf einer der drei Geraden durch c, deren Ecke dieser Farbe durch einen Zusatzpunkt ersetzt ist. Termnummern sind 1-basiert in JSON-Reihenfolge. Die Namen folgen Fables §5. K bezeichnet global die Rangsumme der Zusatzpunkte, nicht eine lokale Größe.

| Punkt | Koordinaten | Grad | Rang V_c | κ_c | dim I_c | u_c | Umleitung (Terme) | κ_c ≤ u_c |
|---|---|---:|---:|---:|---:|---:|---|---|
| A1 | (1,0,0) | 7 | 3 | 1 | 1 | 1 | 19 | ja |
| A2 | (0,0,1) | 7 | 3 | 1 | 1 | 1 | 6 | ja |
| A3 | (1,5,9) | 11 | 4 | 0 | 3 | 0 | – | ja |
| B1 | (0,1,0) | 7 | 3 | 1 | 1 | 1 | 2 | ja |
| B2 | (1,10,1) | 11 | 4 | 0 | 3 | 0 | – | ja |
| B3 | (1,1,2) | 7 | 3 | 1 | 1 | 1 | 27 | ja |
| C1 | (1,1,0) | 7 | 3 | 1 | 1 | 1 | 23 | ja |
| C2 | (0,1,10) | 11 | 4 | 0 | 3 | 0 | – | ja |
| C3 | (1,10,9) | 7 | 3 | 1 | 1 | 1 | 4 | ja |

**gerechnet** — Zusatzpunkte: a′=(1,1,10), Farbe A, Terme 6 und 19, Rang 1; b′=(1,3,0), Farbe B, Terme 2 und 27, Rang 1; c′=(1,9,7), Farbe C, Terme 4 und 23, Rang 1. Somit K=3. Σκ_c=6, Σdim I_c=15, Σu_c=6.

Buchhaltung: 15e/2−ℓ+K = 30−27+3 = 6 = Σκ_c. Die Verlustregel gilt an allen neun Punkten sogar mit Gleichheit. Auch die globale Ungleichung Σκ_c≤2K ist hier Gleichheit. Dieselben lokalen Dimensionen, Umleitungen und Zusatzpunktränge ergeben sich für die Zufallsbasisdatei; sogar die berechneten I_c-Unterräume stimmen überein.

## 4. 64er, punktweise

**gerechnet** — Namen A1–C3 werden hier lokal anhand der Koordinaten vergeben, da Fables §5-Namen das GF(11)-Netz bezeichnen. Die Koordinaten und Termnummern sind die eindeutige Referenz.

| Punkt | Koordinaten | Grad | Rang V_c | κ_c | dim I_c | u_c | Umleitung (Terme) | κ_c ≤ u_c |
|---|---|---:|---:|---:|---:|---:|---|---|
| A1 | (1,0,0) | 4 | 2 | 0 | 0 | 0 | – | ja |
| A2 | (1,0,3) | 5 | 2 | 0 | 1 | 0 | – | ja |
| A3 | (0,0,1) | 5 | 2 | 0 | 1 | 0 | – | ja |
| B1 | (0,1,0) | 3 | 1 | 1 | 1 | 1 | 3 | ja |
| B2 | (1,3,1) | 6 | 2 | 0 | 2 | 0 | – | ja |
| B3 | (1,1,1) | 3 | 1 | 1 | 1 | 1 | 10 | ja |
| C1 | (1,1,0) | 5 | 2 | 0 | 1 | 0 | – | ja |
| C2 | (0,1,5) | 4 | 2 | 0 | 0 | 0 | – | ja |
| C3 | (1,3,3) | 5 | 2 | 0 | 1 | 0 | – | ja |

**gerechnet** — Zusatzpunkt b′=(1,1,3), Farbe B, Terme 3 und 10, Rang 1. K=1. Σκ_c=2, Σdim I_c=8, Σu_c=2. Buchhaltung: 15e/2−ℓ+K = 15−14+1 = 2 = Σκ_c. Alle neun punktweisen Ungleichungen sind Gleichheiten; Σκ_c=2K.

## 5. Reichweite, Abbruch und Übergabe

**gerechnet (zusätzliche Kontrolle, kein weiterer Suchlauf)** — Beim GKS27 ohne Zusatzpunkte ist K=0, Σκ_c=3=30−27; es gibt keine Umleitungen. Die unqualifizierte punktweise Verlustregel wäre an A=(1,0,0), A=(0,0,1) und B=(1,10,1) falsch (je κ_c=1, u_c=0). Dieser Kern hat s=x=3 und ist kein x=0-Block. Das ist keine Abweichung von Satz R und kein Gegenbeispiel zur Verlustregel für die verlangten x=0-Blöcke. Es unterstreicht, dass die Verlustregel nicht bloß aus B1 und Netzgeometrie folgen kann.

**offen** — Die vier Datentests ersetzen keine allgemeine Herleitung von Satz R und insbesondere nicht die in §4 von Fable offen gelassene Additivität der Verluste. Die Beobachtung Σκ_c=2K ist nur für diese beiden x=0-Geometrien gemessen. Keine Aussage über beliebige Zusatzpunkte, andere Netze, andere lokale Codes oder andere Körper. Die Nebenbedingungen außerhalb der hier verlangten Satz-R-Rechnung, insbesondere B2 und Brent-Identitäten, wurden nicht erneut geprüft.

**Abbruchregel** — Alle vier Eingaben erfüllen die Voraussetzungen. Die beiden Nullitäten stimmen jeweils überein; daher keine Suche nach einem kleinsten abweichenden Teilkern. Die mitgelieferte Routine enthält für den Abweichungsfall eine exakte, nach Teilkerngröße aufsteigende Suche unter den weiterhin zulässigen Teilkernen; sie wurde in diesem Lauf nicht ausgelöst.

**Lieferung** — `chatgpt-satz-r-test.md`, `chatgpt-satz-r-skripte.zip`. ZIP enthält Originaldaten mit geprüften Blob-Hashes, `test_satz_r.py`, `results.json`, `prepare.py` (Rekonstruktion), `make_report.py` und `README.md`. Reproduktion ohne externe Pakete: `python3 test_satz_r.py`. Kein Push, kein PR, kein Lean.
