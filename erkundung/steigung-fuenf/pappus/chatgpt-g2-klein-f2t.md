Außerhalb der Stufen, ungeprüft, kein Status.

# G2-klein: 64 Produkte bei m = 13 über F₂(t)

**Gerechnet – Volltreffer.** Das beigefügte `3x2x13-r64-f2t-g2-readable.json` erfüllt die Brent-Identität exakt über F₂(t). Das kgV aller gekürzten Koeffizientennenner ist **L = t²(t+1)² = t⁴+t²**. Es gibt keine weiteren irreduziblen Faktoren. Damit ist die geforderte Nebenbedingung erfüllt, sogar ohne Rückgriff auf Ausnahmezertifikate.

## 1. Lesestand

`Justus42/matmul-rank-n2m`, vorgegebener [Commit `6266931542c026f72f6dd3d77dec971e4cf114d1`](https://github.com/Justus42/matmul-rank-n2m/commit/6266931542c026f72f6dd3d77dec971e4cf114d1). Gelesen unter `erkundung/steigung-fuenf/pappus/`:

| Datei | Git-Blob-SHA |
|---|---|
| `3x2x13-r64-gf4-new.json` | `dc2619c9d6606d01fbc291918fbecff3bfa404a5` |
| `3x2x13-r64-gf8-new.json` | `1626082530db38242e7193c9e377dbfe6eac89a8` |
| `chatgpt-g2-klein-koerper.md` | `19c1a9cad853cf60fe44ecd74b4c4cc145693eca` |
| `3x2x27-r133-f2t-g2-readable.json` | `769f5a6b8c41ec9ac083edefcb5d03e56fad35f1` |
| `chatgpt-pappus-g2-ausnahmechar.md` | `90cdfc413a3878a6b1ffc30c7bf6969114829c73` |

Ergänzend `chatgpt-pappus-m7.md` (Ergänzungsroutine), `claude/fable-pappus-mechanismus.md`, `claude/fable-dichte.md`, `chatgpt-g2-klein.md` und `erkundung/begleitchat-uebergabe.md` (Split-Bilanz). `g2.py` war am geprüften Pfad nicht verfügbar; Quotient und Ergänzung wurden eigenständig rekonstruiert. Nur lesender Zugriff.

## 2. Symbolischer Lift des GF(4)-Kerns

Aus den ersten 14 Produkten des Ausgangs-JSON wurden die linken Rahmen, die drei Eckzeilen pro Term, die zehn farbigen Punkte und der gemeinsame zweidimensionale Gewichtsraum rekonstruiert. Für den Lift der Pappus-Geometrie werden die Parameter (t,v)=(t,1/t) verwendet, wobei t bei Spezialisierung dem Element 3=X+1 in der ursprünglichen GF(4)-Kodierung entspricht. Der durch Mutation eingeführte Punkt der dritten Farbe ist (1,1,t). Die 14 beschrifteten Termtripel bleiben erhalten. Die Gewichtsspalten werden durch Anhebung ihrer projektiven Richtungen und Skalare gewählt, damit lokale Rang-eins-Bedingungen exakt erhalten bleiben.

Explizite Gewichtszeilen in der Reihenfolge der 14 Ausgangsterme (alle Rechnungen mod 2):

```text
0, t+1, t+1, t,   t+1, 0, t+1, 0, t+1,   0, 0, 1, 1, 0
1, t+1, t+1, t²,  t+1, 1, t+1, 1, t²+1, 1, 1, 0, 0, 1
```

Für jeden farbigen Punkt wird jede Restriktion dieser beiden Gewichtszeilen als Relation auf die zugehörigen formalen Eckzeilen s_j, r_j bzw. r_j+s_j übertragen. Im 28-dimensionalen formalen Zeilenraum hat der erzeugte Relationsraum Rang 15. Ein Nullraumbasisverfahren liefert die 28 Zeilen im 13-dimensionalen Quotienten. Die Rahmen g_j,h_j werden auf den symbolischen Punkten so skaliert, dass g_j+h_j auf der dritten Ecke liegt. Als Q-Vertreter dient g_j⊗r_j. Die 14 Q-Vertreter und 25 ausgewählte Eckelemente bilden die Ausgabebasis; die inverse Basis und die Farbkoeffizienten ergeben die 50 Rang-eins-Ergänzungsprodukte nach der Routine in `chatgpt-pappus-m7.md` (in Charakteristik 2).

**Kontrolle der tatsächlichen Anhebung:** Bei t=X+1 reproduziert der Lift die ursprünglichen 14 linken Rahmen exakt und die beiden rekonstruierten Gewichtszeilen exakt. Die 28 rechten Zeilen stimmen nach gemeinsamer invertierbarer Basisänderung überein (Rang des horizontalen Zusammensetzens der beiden 28×13-Matrizen: 13). Es handelt sich somit um einen Lift desselben Kerns, nicht bloß um einen anderen Treffer mit gleicher Breite.

| Größe | Wert |
|---|---:|
| ℓ, m | 14, 13 |
| D erzeugt / tatsächlich | 17 / 17 |
| e tatsächlich | 2 |
| Rang N | 15 |
| Farbränge | 8, 8, 9 |
| dim W | 25 |
| dim(W+Q) | 39 |
| kleinster rechter Termrang im Kern | 2 |
| x, σ | 0, 0 |

## 3. Vollständige Nennerfaktorisierung und Brent-Prüfung

Die JSON-Koeffizienten sind gewöhnliche Polynombruchstrings mit `^` als Potenzzeichen. Die vollständige Faktorisierung des kgV aller reduzierten Nenner über F₂ ist:

| irreduzibler Faktor | Grad | Vielfachheit |
|---|---:|---:|
| t | 1 | 2 |
| t+1 | 1 | 2 |

**L = t²(t+1)².** Keine weiteren Faktoren. Für jedes a≠0,1 eines Körpers K der Charakteristik 2 ist L(a)≠0; die Spezialisierung ergibt unmittelbar R_K(⟨3,2,13⟩) ≤ 64.

Der getrennte Prüfer liest die fertige JSON neu ein, kürzt die Polynomquotienten mittels SymPy über F₂ und bildet das kgV aller Nenner. Er multipliziert jeden Koeffizienten mit L und prüft dann die 6×26×39 Einträge der Tensoridentität als Polynomgleichungen mit Zielkoeffizienten 0 oder L³. Die Summen und Produkte werden durch XOR und binäre Polynomfaltung berechnet, ohne Import der Lift-/Ergänzungsroutine. Keine Punktstichprobe als Ersatz für die Identitätsprüfung.

```text
coefficient denominator LCM: t**4 + t**2
factorization: (1, [(Poly(t, t, modulus=2), 2), (Poly(t + 1, t, modulus=2), 2)])
pairs 156 failed_pairs 0 Brent identities 6084 errors 0
 types {(2, 2): 14, (1, 1): 50}
```

Die Typen wurden über sämtliche 2×2-Minoren der linken und rechten Eingabematrizen in der ausgelesenen JSON bestimmt:

- (n₁₁,n₂₂)=(50,14), n₁₂=n₂₁=0.
- Δ_A = r+n₂₁+n₂₂−6m = 64+14−78 = 0.
- Δ_B = r+n₁₂+n₂₂−6m = 64+14−78 = 0.

SHA-256 der ausgelieferten JSON-Datei: `e7f091693f33663594b1150d0800c2939c0ee9f16fd18eb5ed9074445ca78e0e`.

## 4. Abbruch

Ziel samt Nebenbedingung beim GF(4)-Lift erreicht; deshalb kein weiterer GF(8)-Lift erforderlich. Beide Ausgangskerne wurden gelesen und ihre lokalen Gewichts- und Fächerdaten rekonstruiert. Parameterwahl, Anhebung der projektiven Gewichtsrichtungen, Quotienten- und Ergänzungsbasis sind eigene Entscheidungen. Keine zusätzliche vollständige H-Aufzählung in diesem Lauf; die exakte Brent-Prüfung benötigt sie nicht. Keine Behauptung einer exakten Rangbestimmung. Kein Lean, keine Änderung im Repository, kein Statuswechsel.
