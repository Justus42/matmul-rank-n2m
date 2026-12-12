Außerhalb der Stufen, ungeprüft, kein Status.

# G2 über weiteren Körpern und über ℚ

**Gerechnet:** sechs neue Volltreffer mit (ℓ,m,e,D,D̃,ẽ,x,σ)=(29,27,4,35,70,12,0,0) über GF(8), GF(9), GF(11), GF(13), GF(17) und ℚ. Jedes Verfahren hat 133 Produkte und besteht alle 324 Matrixeinheitenpaare bzw. 26.244 Brent-Gleichungen. Für jedes neue Verfahren gilt die vollständige (H)-Kontrolle. Keine exakte Rangbestimmung behauptet.

## Lesestand

`Justus42/matmul-rank-n2m`, main @ [`6bbe763d39db3e7eb5310fe189678580ee821817`](https://github.com/Justus42/matmul-rank-n2m/commit/6bbe763d39db3e7eb5310fe189678580ee821817). Gelesen: `erkundung/steigung-fuenf/pappus/chatgpt-pappus-g2.md`, `chatgpt-g2-kern-gf7.json`, `3x2x27-r133-gf7-g2.json`. Die lokal vorhandenen Originaldateien haben dieselben Git-Blob-Hashes wie die Repo-Dateien: `1817c9c7e22aaad3f17e33e2b1d106ddf06d7806` (Kern), `91ccdaa6605ed9e7c573cfee57b31e0c26b8e3d1` (Zertifikat). Der frühere unabhängige GF(7)-Prüfer wurde erneut ausgeführt und bestand. Die vorherige mutate-Routine und die Ergänzungsroutine aus dem Reproduktionspaket sind die Basis.

## 1. Neue endliche Körper

Die Feldarithmetik ist exakt. GF(8)=F₂[X]/(X³+X+1), binäre Polynomkodierung; GF(9)=F₃[X]/(X²+1), a+3b kodiert a+bX. Primkörper in Restklassenkodierung. Die beiden Moduli sind irreduzibel (kein Nullpunkt im jeweiligen Primkörper). Die mutate-Suche wurde auf ℓ=29 beschränkt, mit drei Kopien der L9-Geometrie und zwei zusätzlichen verschiedenen Zellen; bis zu drei Paare werden an einer Farbe zum Schnittpunkt umgehängt. Lokale Hyperflächen bzw. Schnitte von Hyperflächen werden durch direkte Nullraum-Stichproben statt einer großen Tabelle aller Vektoren befüllt. Der Seed ist 202612121+q. Bis zu 4000 Versuche je Feld, Abbruch beim ersten vollständig ranggeprüften Treffer. Es handelt sich nicht um identische Zufallsstichproben wie im GF(7)-Lauf und nicht um eine erschöpfende Aufzählung.

| Körper | Versuche (bis Treffer) | Bilanzfilter und e=4 bestanden | Farbränge | (x,σ) |
|---|---:|---:|---|---|
| GF(8) | 1969 | 1911 | (17,17,18) | (0,0) |
| GF(9) | 682 | 661 | (18,17,17) | (0,0) |
| GF(11) | 4 | 4 | (18,17,17) | (0,0) |
| GF(13) | 1678 | 1629 | (17,17,18) | (0,0) |
| GF(17) | 97 | 94 | (17,17,18) | (0,0) |
| ℚ | ein exakter Lift des GF(7)-Kerns | 1 | (17,18,17) | (0,0) |

Alle sechs Blöcke: 29 Terme, rechte Dimension 27, D=35 (auch tatsächlich), D̃=70, ẽ=12, e=4, Σδ=17, dim W=52, dim(W+Q)=81, rechter Termrang durchgehend 2, keine privaten Terme in der ausgegebenen Gewichtsbasis. Tatsächlicher und formaler Schlupf beide 0. Die lokale Produktcode- und direkte Blockrechnung stimmen überein. Sämtliche H-Tests bestanden.

## 2. Exakter rationaler Lift des GF(7)-Kerns

Gleiche 29 beschriftete Terme, gleiche zehn farbige Punkte, gleiche elf geometrische Tripel. Keine zusätzliche Verklebung, kein Wechsel der Kombinatorik. Die Pappus-L9-Parameter können zu t=3, v=4 angehoben werden. Die Punkte in Reihenfolge A₀,A₁,A₂,B₀,B₁,B₂,C₀,C₁,C₂,B_neu sind normiert:

```
(1,0,0), (0,0,1), (1,3/2,1/4),
(0,1,0), (1,3,1), (1,1,1/12),
(1,1,0), (0,1,1/3), (1,3,1/4), (1,1,1/4).
```

B_neu ist der Schnitt der Geraden A₁B₂ und A₂B₀. Die lokalen Gewichtsräume vom Rang 3 bei B₀ und B₂ haben mod 7 die Normalen (-1,1,1,1) und (-2,-2,1,1). Diese Normalen werden über ℚ verwendet. Die übrigen freien Gewichtskomponenten werden als zentrierte ganzzahlige Vertreter der alten GF(7)-Komponenten eingesetzt, die abhängigen Komponenten werden durch rationale Elimination bestimmt. Die Spalten 14 und 15 bleiben gleich. Alle Punktkoordinaten und alle Gewichtskoeffizienten reduzieren sich modulo 7 exakt auf den alten Kern. Vollständige Koeffizienten stehen in `core-q.json`.

Die Berechnung verwendet SymPy DomainMatrix über QQ für RREF und Inversion. Alle Ränge sind exakt, nicht bloß modulare Indizien. Das aus der rationalen Basis erzeugte Verfahren wird nochmals unabhängig geprüft: Der Prüfer multipliziert jede Produktzeile auf einen ganzzahligen Nenner und akkumuliert die vollständige Tensoridentität mit einem gemeinsamen Nenner ausschließlich in ganzzahliger Arithmetik. Die fünf endlichen Zertifikate werden unabhängig mit skalarer Körperarithmetik als vollständiger Tensor expandiert, ohne Import der Suchroutinen.

## 3. Vollständige (H)-Prüfung

Die C++-Routine des vorherigen Auftrags wird mit den exakten Feldtabellen versorgt. Je endlichem Körper werden sämtliche 2^29 Teilmengen geprüft. Für ℚ wird die Gleichheit der globalen und lokalen Rangbudgets mit dem GF(7)-Kern genutzt: für jeden Komplementträger C ist die Summe der lokalen rationalen Restriktionsränge mindestens die entsprechende mod-7-Summe. Der globale Rang ist höchstens 4. Wo 2 Summe(rk_mod7)−2|C|−12 ≥ 0 gilt, ist H damit geprüft. Die 489 verbleibenden nichtleeren Komplementmengen werden über QQ vollständig nachgerechnet. Das leere Komplement ist separat trivial. Kein H-Verstoß. Diese Vorgehensweise setzt voraus, dass die rationalen Kerndaten modulo 7 definiert sind; diese Reduktion wird in rational.py exakt kontrolliert. Sie setzt nicht voraus, dass das ergänzte Tensorzertifikat selbst mod 7 reduzierbar ist.

## 4. Körperreichweite des Ergebnisses

Über jedem Körper, der einen der geprüften Körper enthält, gilt die obere Schranke R_K(⟨3,2,27⟩) ≤ 133, insbesondere über jedem Körper der Charakteristik 0 und jeder Körpererweiterung von GF(7), GF(8), GF(9), GF(11), GF(13), GF(17). Die rationale Tensoridentität hat Nennerprimteiler genau aus der Menge {2,3,5,7,13,31,47,61,67,109,31189}; daher gilt sie nach Reduktion über jedem Körper mit positiver Charakteristik außerhalb dieser Menge. Zusammen mit den endlichen Zertifikaten sind 7 und 13 ebenfalls vollständig abgedeckt. In Charakteristik 2 bzw. 3 sind damit insbesondere Körper mit einem Teilkörper GF(8) bzw. GF(9) abgedeckt. Die verbleibenden Fälle in Charakteristik 2,3 sowie 5,31,47,61,67,109,31189 bleiben mit diesen Zertifikaten offen. Das sind Ausnahmen dieses Zertifikats, keine Nichtexistenzbefunde. Die Reduktion liefert zunächst ein Tensorverfahren; die vollständigen G2-Blockränge werden nur für die explizit geprüften Kerne und ihre Körpererweiterungen behauptet.

## 5. Rohausgabe und Reproduktion

Die Dateien `mutate*.txt`, `rational.txt`, `h-results.txt`, `h-q.txt`, `verification.txt` und `h-q-mod7-exceptions.txt` enthalten die unveränderten Ausgaben. Die Ausgabe des ersten Suchprüfers steht je Feld in `mutate*.txt`. Die unabhängige Tensorprüfung lautet:

```text
3x2x27-r133-gf8-g2.json rank 133 pairs 324 failed_pairs 0 Brent 26244 errors 0 sha256 a6e4a9be7f3f944c7ba170b31737b5d15d1db8bfcb14c0df148c0cf5faf08a69
3x2x27-r133-gf9-g2.json rank 133 pairs 324 failed_pairs 0 Brent 26244 errors 0 sha256 a48f8d83a1cec9df8363b268da0e8bb4728903db2f6a5d06816fc9764217ca5e
3x2x27-r133-gf11-g2.json rank 133 pairs 324 failed_pairs 0 Brent 26244 errors 0 sha256 211c9525cd7c6a0628412e3353cc92c0818ea186924f89704cee6a7b343aa678
3x2x27-r133-gf13-g2.json rank 133 pairs 324 failed_pairs 0 Brent 26244 errors 0 sha256 d99d0088900caf9d8416d38cc5f8365351d084d455fde2683d200c810059dcce
3x2x27-r133-gf17-g2.json rank 133 pairs 324 failed_pairs 0 Brent 26244 errors 0 sha256 845ad6d157f735277686d6d2a139d627765b315235137adb47244b73dce83414
3x2x27-r133-q-g2.json rank 133 pairs 324 failed_pairs 0 Brent 26244 errors 0 sha256 c528781ccb0d9a16fbe57a5729eb40dbc90500b7f52fd7c307336975cd0ab3b4
Q denominator primes [2, 3, 5, 7, 13, 31, 47, 61, 67, 109, 31189] denominator digits 27
```

H-Prüfung:

```text
candidate-8-mutate-0-0.json H_PASS subsets 536870912 min_nonempty_slack 0 exact_rank_calls 508
candidate-9-mutate-0-0.json H_PASS subsets 536870912 min_nonempty_slack 0 exact_rank_calls 476
candidate-11-mutate-0-0.json H_PASS subsets 536870912 min_nonempty_slack 0 exact_rank_calls 474
candidate-13-mutate-0-0.json H_PASS subsets 536870912 min_nonempty_slack 0 exact_rank_calls 503
candidate-17-mutate-0-0.json H_PASS subsets 536870912 min_nonempty_slack 0 exact_rank_calls 469
candidate-7-mutate-0-0.json H_PASS subsets 536870912 min_nonempty_slack 0 exact_rank_calls 489
Q H_PASS subsets 536870912 mod7 lower bound cases 536870422 exact Q exception cases 489 empty subset separately min_exception_slack 1
```

Reproduktion im entpackten Verzeichnis (Python 3, NumPy, SymPy, C++17):

```sh
for q in 8 9 11 13 17; do python mutate_new.py "$q" 4000; done
python rational.py
python verify_all.py
# verify_all.py ergänzt auch die genaue GF(8)/GF(9)-Kodierung im JSON.
g++ -O3 -march=native -std=c++17 hcheck_ext.cpp -o hcheck_ext
python check_h.py candidate-8-mutate-0-0.json candidate-9-mutate-0-0.json candidate-11-mutate-0-0.json candidate-13-mutate-0-0.json candidate-17-mutate-0-0.json original-gf7-core.json
python check_h_q.py
```

Abbruch vor dem 45-Minuten-Limit: sämtliche angefragten Körper erfolgreich. Suchumfang, Seeds und die rationale Parametrisierung sind eigene Entscheidungen. Keine Repo-Änderung, keine Lean-Formalisation, kein Statuswechsel, keine globale Ausschlussaussage.
