Außerhalb der Stufen, ungeprüft, kein Status.

# Dimensionsbilanz des reduzierten Kleinfeldsystems (ED4, `chatgpt-a9-ep5.md` §2)

| Körper | Zahl der Lagen (Schritt 4, vier H) | lokale Dimension | Kodimension von Schritt 5 | Treffer |
|---|---|---|---|---|
| GF(2⁸) | 0 erzeugt | nicht messbar. Erwartet (Zählung): −7 | formal 21, an Lagen nicht gemessen | 0 |
| GF(2⁴), GF(2⁵), GF(2⁶) | 0 erzeugt | nicht messbar | nicht gemessen | 0 |
| GF(2⁸), eine H, Kontrolle T = Identität (nach ED4 **unzulässig**, a = b) | 3 Stichproben | Tangentialraum 16, Rang 13 von 29 Unbekannten | entfällt | entfällt |
| GF(2⁴) … GF(2⁸), **eine** H, zulässiges T (a ≠ b, θ je Kante verschieden) | 0 in rund 3,4·10⁷ Kandidaten (Anhang) | — | — | 0 |

**gerechnet (Programm), hergeleitet (Prosa)** — Kurzfassung.

1. Schritte 1–3 sind umgesetzt und über GF(2⁸) an Stichproben nachgeprüft (§2). Die Lagen aus Schritt 4 mit vier H habe ich **nicht** erzeugt. Nach Abbruchregel liefere ich Schritte 1–3 und den Grund (§5).
2. **hergeleitet (Prosa)** Schritt 4 lässt sich auf lineare Algebra in den neun Koordinaten von k zurückführen (§3). Jede H kostet neun unabhängige Bedingungen und zwei Parameter. Die erwartete Dimension der Lagen ist 21 − 7m, mit m = Zahl der H: 14, 7, 0 und für m = 4 **negativ, nämlich −7**. Das ist eine Zählung, an Lagen nicht bestätigt. Schritt 5 setzt formal 21 weitere Bedingungen. Die erwartete Dimension der Lösungsmenge wäre dann −28, falls es Lagen gäbe.
3. **gerechnet (Programm)** Die Zählung für m = 1 liefert 14, gefunden habe ich **keine** zulässige Lage mit einer H, obwohl die Zählung bei den durchsuchten Körpern über 90 Treffer erwartet. Es gibt eine strukturelle Auffälligkeit (§4). Das ist ein Hinweis, kein Beweis.
4. Weder Leere noch Treffer über kleinen Körpern schließen etwas aus. Das gilt auch hier: Nur die Karte n₀ = 1 und nur die Fälle dim G₁ = 2, dim U₁ = 1 (§4) sind durchsucht. Körper mit k ≥ 10 sind nicht durchsucht.

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — Nach der Leseregel des Auftrags gelesen: `CLAUDE.md`, der Auftrag, `chatgpt-a9-ep5.md` ganz, `chatgpt-a9-endpunkte.md` (EP2, EP4 und Umgebung, die Datei ganz ausgegeben), `claudecode-a9-vq-zwei-defekte.md` (Methode, Dimensionszählung §1, Anhang nur bis Zeile 582 der Ausgabe). Nicht geöffnet: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`, `versuche/`. Keine Subagenten, keine Fremdmodelle. Der Code aus der Vorgängerdatei wurde nicht wiederverwendet, das System ist ein anderes. Eingeblendet war außerdem die Kopie von `CLAUDE.md`. Ein Rechenblock, deutlich unter 30 Minuten (rund 4 Minuten Wandzeit für die Läufe, Entwicklung und Kontrollläufe kommen hinzu).

**hergeleitet (Prosa)** — Lesarten, wo `chatgpt-a9-ep5.md` §2 nicht eindeutig ist. Sie gehen in alle Aussagen unten ein:

- Z_j = Σ_P K_P / n_j(P) = Σ_P (n_E(P)/n_j(P)) P⊗g_P, Z'_j = Σ_P t_P K_P / n_j(P). T_out wirkt auf Y_P als Multiplikation mit t_P.
- Die Bedingung „Σ_P n_E(P) g_P = Σ_P t_P n_E(P) g_P = 0“ ist wörtlich übernommen (Kontraktion von k mit e₀ im ersten Faktor, das ist das „C“ dort). Mit n_E(P) = x-Koordinate.
- Ich normiere a = 1 (globale Parameterskalierung, wie in Schritt 2 erlaubt). Damit hat t fünf freie Werte (b und vier θ, t_X = 1, t_{B_i} = b, t_P = θ_Q an der Einzelkante).
- Z_L, Z'_L für die fünf Λ ist als Formel gegeben, enthält keine Unbekannte und wird hier nicht weiter ausgewertet (§3).
- Für die Suche ist n_j = (1, n₁, n₂) (Karte n₀ = 1).
- n_Λ = P×Q ohne Normierung, ν_Λ = n_Λ^[2].

## 1. Schritte 1–3 (Geometrie, Parameter, Außenbasis, k)

**gerechnet (Programm)** — `ed4lib.py`, `ed4check.py` (Anhang A). Umgesetzt und an den Stichproben der Kontrolle (GF(2⁸)) geprüft:

1. **Geometrie.** E: n_E(P) = x. X = (1,1,0). Sieben weitere affine Punkte mit x ≠ 0, paarweise verschieden. Die fünf Λ-Normalen sind Kreuzprodukte. Geprüft: E-Schnitt affin (n_Λ[2] ≠ 0), exakte Inzidenzen (jeder Punkt liegt nur auf seiner Λ, X auf drei), die Normalen von E, fünf Λ und H sind projektiv verschieden, n_j(P) ≠ 0 an allen acht Punkten, die kubische Auswertungsmatrix hat vollen Rang. Bei einer H sind das sieben Normalen, Rang 7 von 7. Die 10×10-Matrix mit vier H ist in `ed4lib.cubic_rank` vorhanden, an Lagen mit vier H aber nicht getestet, weil es keine gibt.
2. **Parameter.** a, b, vier θ. t_X = a, t_{B_i} = b, t_P = θ_Q an einer Einzelkante PQ. Die Markierungsparameter θ_X = b, θ_{B_i} = a gehen erst in Schritt 5 ein.
3. **Außenbasis.** G_X = (X^[2])^⊥ = ⟨(1,1,0), (0,0,1)⟩, G_P = F ν_Λ an den Einerblöcken. Die neun Vektoren P⊗h in Y = F³⊗F³ sind unabhängig (Rang 9, Bedingung EA1, an den Stichproben erfüllt). k hat neun Koordinaten: sieben Skalare λ_P und zwei Koordinaten am X.

**hergeleitet (Prosa)** — Zählung der Freiheitsgrade ohne H: sieben Punkte 14, t fünf, g aus den sechs linearen Bedingungen (E1: Σ n_E g = 0, E2: Σ t n_E g = 0) auf neun Koordinaten: 9 − 6 = 3, projektiv 2. Das sind 21. Die Jacobi-Matrix der Gleichungen E1, E2 hat dort Rang 6, die Dimension ist 21 (so gezählt; bei den Kontrollpunkten durch §3 mitgemessen, nicht eigens an Punkten ohne H).

**hergeleitet (Prosa)** — Restgruppe der Normierung. Die affinen Abbildungen, die E: x = 0 und X = (1,1,0) festhalten, sind y ↦ δy + ε(x+1), zweidimensional. Sie wirken auf die Punktkoordinaten **sichtbar** (die Tangente hat einen von null verschiedenen Punktanteil), denn die Unbekannten sind Punkte und keine Quadrate wie in `claudecode-a9-vq-zwei-defekte.md`. Kontrolle in `ed4orbit.py`: an den Kontrollpunkten liegen beide Bahnrichtungen in erster Ordnung im Kern der Jacobi-Matrix (Anhang C). Die Bahnrichtungen sind hier also nicht unsichtbar und müssen nicht ergänzt werden. Translation von E und Streckung der x-Achse sind durch die Normierung n_E = x, X = (1,1,0) verbraucht. Ob dabei andere inseparable Richtungen versteckt bleiben (etwa über ν = n^[2], dessen Ableitung in Charakteristik 2 null ist), ist nicht untersucht: **offen**.

## 2. Nachprüfung der Schritte 1–3 an der Kontrolle

**gerechnet (Programm)** — `out_kontrolle.txt`: drei Kontrollpunkte über GF(2⁸) (T = Identität, siehe §4). Alle Prüfpunkte aus §1 wahr bis auf die, die bei T = Identität zwangsläufig falsch sind: „Σ K, Σ tK unabhängig“ (falsch, denn t ≡ 1) und die Zulässigkeitsbedingungen n_E(A_j) ≠ 0, A_j,B_j unabhängig (falsch, denn A ∝ B ∝ E×n_j). Das ist erwartet und zeigt, dass die Kontrolle **keine** Lage nach ED4 ist. Die Residuen des Systems (Anhang B) verschwinden an den Kontrollpunkten (Programm bricht sonst ab), die Gleichungen sind also in Python und in C gleich implementiert.

## 3. Schritt 4 als lineare Algebra und erwartete Dimension

**hergeleitet (Prosa)** — Für festes (Punkte, n_j, t) sind alle Bedingungen von Schritt 4 linear in g (und in u := T g). Für eine H, ν = n^[2], W_ν = F³⊗ν:

- Z = A⊗ν heißt Z(g) ∈ W_ν. Das sind sechs Gleichungen. Ihre n_j-Kontraktion ist Σ n_E g (E1), also sind zwei davon eine Folge von E1: effektiv vier.
- Dasselbe für Z' = B⊗ν (g durch u = Tg ersetzt): effektiv vier, zwei folgen aus E2.
- n_j(A) = n_j(B) = 0 folgen aus E1, E2 (automatisch). n_E(B) = 0 ist eine **zusätzliche** Gleichung: V(g) := Σ_P (n_E(P)²/n_j(P)) g_P = n_E(A_g) ν. Sie ist die einzige Gleichung, die nicht aus E1, E2 folgt.
- n_E(A) ≠ 0, e₀(A) ≠ 0, A,B unabhängig, FE sind offene Bedingungen.

Mit G₁ = {g : E1(g) = 0, Z(g) ∈ W_ν} (aus 9 Zeilen, Rang 7, also dim ≥ 2) und U₁ = {u ∈ G₁ : V(u) = 0} (dim ≥ 1, **U₁ ⊂ G₁**) lautet das System für eine H: g ∈ G₁, u = κ T g ∈ U₁. Das ergibt je H effektiv 4 + 4 + 1 = 9 Bedingungen, 2 Parameter (n_j). Für m H: Unbekannte 14 + 5 + 2 + 2m, Bedingungen 9m, **erwartete Dimension 21 − 7m**: m = 1: 14; m = 2: 7; m = 3: 0; m = 4: −7. Der Rang der Gleichungen hat dazu bei vier H 36 effektive Bedingungen auf 29 Unbekannte (ohne die schon eingerechnete a = 1).

**hergeleitet (Prosa)** — Gleiche Zahl auf zweitem Weg: Für vier H erzwingen die Bedingungen an g eine nichttriviale Lösung der 19 Zeilen (E1 und 4 je H) auf neun Spalten, das hat Kodimension 11. Die an u (3 + 5m = 23 Zeilen) Kodimension 15. Dazu kommt die Gleichheit der drei Blattquotienten und die Parallelität am X: 3. Zusammen 29 Bedingungen auf 14 + 8 = 22 Parameter (Punkte und vier n_j): −7. Das stimmt mit 21 − 7·4 überein.

**hergeleitet (Prosa)** — Schritt 5. Rang eins der 8×4-Matrix (sieben Differenzzeilen und g): Kodimension (8 − 1)(4 − 1) = 21 im Raum aller 8×4-Matrizen. Das ist als Kodimension in der Lage nur dann gültig, wenn die 21 Bedingungen an den Lagen unabhängig sind. ED2 (gemeinsames t_i für alle Spalten) lässt die Differenzzeilen für B₂, B₃ nicht automatisch in Fg liegen. Messen lässt sich das nur an Lagen mit vier H. Die gibt es hier nicht. Erwartete Dimension der Lösungsmenge von Schritt 4 und 5 zusammen: −7 − 21 = **−28**, **offen**, an keiner Lage bestätigt. Beide Zahlen sind Zählungen und gelten nur unter Unabhängigkeit der Bedingungen.

## 4. Suche nach Lagen mit einer H und Befund

**gerechnet (Programm)** — Verfahren (`ed4gen.c`, Anhang A). Zu zufälligen Punkten wird über alle n = (1, n₁, n₂) ∈ F² die Lösungsmenge G₁ (Kern, dim 2) und U₁ (dim 1) berechnet. Gesucht ist g ∈ G₁ mit u = κTg, T = diag(a,b,b,b,t₄,…,t₇): Das sind drei lineare Bedingungen in einem Parameter (die Blattquotienten und die Parallelität am X). Die Zählung erwartet pro n etwa q⁻³ Treffer, also pro Punktmenge etwa q²·q⁻³ = 1/q.

**gerechnet (Programm)** — Ergebnis, `roh/err_k*.txt`: Die Dimensionen sind in allen Kandidaten dim G₁ = 2, dim U₁ = 1 (alle gemessenen, keine Ausnahme). In allen n ist die Lösungsmenge der drei Bedingungen mindestens die triviale (g ∝ u, T = Identität, also a = b und gleiche θ, nach ED4 nicht zulässig; Muster „7“ in der Rohausgabe). Zulässige Lösungen (a ≠ b, θ_P ≠ θ_Q an beiden Einzelkanten, alle t ≠ 0) hat kein Lauf gefunden:

| Körper | Punktmengen | Kandidaten n mit dim (2,1) | Zählung erwartet (≈ q⁻³ je n) | gefunden |
|---|---:|---:|---:|---:|
| GF(2⁴) | 20 000 | 191 137 | ≈ 47 | 0 |
| GF(2⁵) | 5 000 | 1 038 898 | ≈ 32 | 0 |
| GF(2⁶) | 1 250 | 2 300 252 | ≈ 9 | 0 |
| GF(2⁸) | 600 | 32 266 025 | ≈ 2 | 0 |

Die Spalte „erwartet“ ist die naive Zählung, kein Maß für die Verteilung. Ein frühere Fassung desselben Programms durchsuchte auf GF(2⁸) 2 400 Punktmengen (rund 1,3·10⁸ Kandidaten) ohne Treffer. Diese Rohausgabe liegt nicht mehr bei, die Aussage hängt daran nicht.

**gerechnet (Programm)** — Strukturbefund, `ed4dbg.c`, `roh/dbg_k*.txt`. Ein zulässiges g bedeutet: ein g′ ∈ G₁, g′ ∦ u, mit verschwindendem X-Anteil, dessen Blattanteil zu u parallel ist (die Differenz zu einem Vielfachen von u). Gezählt über alle n mit dim (2,1): Es gibt viele n mit einem Vektor in G₁, der am X verschwindet (Zeile cs0, Rate ≈ 1/q). Davon hat über die Hälfte einen Blattanteil null, also auf den vier Einzelpunkten getragen (cs1): Dieses g′ ändert T nicht. In den übrigen ist der Blattanteil nur in cs4 = 396 (k = 6), 603 (k = 5), 776 (k = 4) Fällen zu u parallel, und in **allen** diesen Fällen ist u_X = 0, also nicht zulässig (cs5 = 0 in allen drei Körpern, k = 4: 20 000 Punktmengen, k = 5: 3 000, k = 6: 1 000). Wo die Blattbedingungen also erfüllbar scheinen, bricht der X-Anteil von u weg. Das sieht nach einer Identität im System aus, die ich nicht hergeleitet habe: **offen**.

**gerechnet (Programm)** — Kontrolle der Messkette. Die triviale Lösung (T = Identität) tritt in jedem Kandidaten auf (Rohausgabe „minor pattern 7“ gleich Zahl der Kandidaten). An drei solchen Punkten über GF(2⁸): 27 Gleichungen, 29 Unbekannte, Jacobi-Rang 13, Tangentialraum **16**, übereinstimmend mit der Familie dieser Lösungen (14 Punktkoordinaten, 2 für n_j, t fest, g durch U₁ festgelegt: 16). Die Dimension 14 der Zählung für m = 1 ist also an **keiner** zulässigen Lage gemessen.

**hergeleitet (Prosa)** — Einordnung. Gibt es für m = 1 keine zulässige Lage, dann auch keine für vier H, denn die Bedingungen einer H sind Teilbedingungen von Schritt 4. Der Satz „keine zulässige Lage für eine H“ ist nicht bewiesen, nur über kleinen Körpern in einer Karte und im Fall (2,1) nicht gefunden. Ausgeschlossen sind nicht: andere Karte (n₀ = 0, Anteil 1/q aller n), dim G₁ ≥ 3 oder dim U₁ ≥ 2 (kam in keinem Kandidaten vor), Körper mit k ≥ 10, Punktmengen mit Zusatzkoinzidenzen.

## 5. Abbruch und Grund

**gerechnet (Programm), offen** — Die Erzeugung von Lagen aus Schritt 4 mit vier H gelang nicht. Gründe:

1. Schon mit einer H zeigt die Suche keine zulässige Lage (§4). Ohne Lagen mit einer H lassen sich solche mit vier nicht aus ihnen ableiten.
2. Für zwei und mehr H gibt es hier kein Verfahren, das mit linearer Algebra und einer Aufzählung über n auskommt: Bei m = 2 verlangt die Zählung elf Bedingungen auf 18 Parameter, bei vier H 29 auf 22. Die Trefferwahrscheinlichkeit bei Zufallssuche wäre bei der Zählung q⁻⁷ je Punktmenge für m = 4 (nach der Zählung: −7 Dimensionen) — bei q = 256 nicht erreichbar.
3. Es bleibt die erwartete Dimension aus der Zählung (§3): Lagen −7, mit Schritt 5 insgesamt −28. Die Zählung ist keine Aussage über das tatsächliche Schnittverhalten (nicht transversal, Identitäten wie in §4 senken die Kodimension oder heben die Existenz auf). Weder die Leere über GF(2⁴) … GF(2⁸) noch die Zählung schließen die beauftragte Lage aus.

**Beantwortung der Frage 2 des Auftrags.** Die erwartete Dimension nach Zählung ist **negativ** (−7 für Schritt 4, −28 mit Schritt 5), die Zählung ist nicht gemessen. Treffer: keine.

## Anhang A: Zusatzdateien und Aufrufe

Alle Dateien liegen unter `erkundung/char2-allgemein/claude/claudecode-a9-ed4-code/`. Python 3.13, `gcc` 13.3, sonst nichts.

- `ed4lib.py` — Körper GF(2^k) (k ∈ {8, 10, 12, 16}), duale Zahlen für die Jacobi-Matrix, Schritte 1–3, Residuen des Systems (E1, E2, V, Z-, Z'-Bedingungen je H), lineare Algebra, kubischer Rang.
- `ed4gen.c` — Erzeugung für eine H, nach Schema §4. `gcc -O2 -o ed4gen ed4gen.c`. `./ed4gen k Startwert Punktmengen` für die Suche, `./ed4gen k Startwert Punktmengen 1 Anzahl` für die Kontrolle mit T = Identität. Die Läufe der Tabelle: `./ed4gen 4 5 20000`, `./ed4gen 5 5 5000`, `./ed4gen 6 5 1250`, `./ed4gen 8 21 600`; Kontrolle `./ed4gen 8 3 2 1 3`.
- `ed4check.py` — unabhängige Nachprüfung der Schritte 1–4 an einer Lösungsdatei und Jacobi-Rang. `python3 ed4check.py ctl8.txt 3`.
- `ed4orbit.py` — Kontrolle der Bahnrichtungen. `python3 ed4orbit.py ctl8.txt 3`.
- `ed4dbg.c` — die Zählung aus §4 (Strukturbefund). `./ed4dbg k Startwert Punktmengen`.
- `ctl8.txt` — die drei Kontrollpunkte. `out_kontrolle.txt`, `out_orbit.txt` — deren Ausgabe. `roh/err_k4.txt … err_k8.txt`, `roh/dbg_k4.txt … dbg_k6.txt` — Rohausgaben der Suche.

## Anhang B: Gleichungen des Systems (Programm `ed4lib.residuals`)

Unbekannte (m = 1): sieben Punkte (14), b, θ₁…θ₄, c₁…c₈ (c₀ = 1 fixiert), n₁, n₂: 29. Gleichungen: E1, E2 (je 3), je H V (3), Z·w_k und Z'·w_k mit w_k = ν×e_k (je 9, Rang 6): zusammen 27. Der Rang der Jacobi-Matrix zählt unabhängige Bedingungen, Redundanzen (die genannten Folgerungen aus E1, E2) senken ihn nicht. Dimension des Tangentialraums = 29 − Rang.

## Anhang C: Rohausgabe der Kontrolle (Auszug)

```
k=8 ... n=(1,0,0)  t=[1, 1, 1, 1, 1, 1, 1, 1]
    kubischer Rang (7, 7)   Y direkte Summe (Rang 9) True   Sum n_E g = 0, Sum t n_E g = 0 True
    Sum K, Sum tK unabhaengig False        (T = Identität)
    H1: {'rein': True, 'nA': True, 'nB': True, 'e0A': False, 'nEA': False, 'nEB': True, 'unabh': False}
    Jacobian: 27 Gleichungen, 29 Unbekannte, Rang 13, lokale Dimension (Tangentialraum) 16
k=8  Streckung y->d*y: tangent to zero set (to first order)? True   (rank J_rest 13, augmented 13)
k=8  Scherung y->y+e*(x+1): tangent to zero set (to first order)? True   (rank J_rest 13, augmented 13)
```

Vollständig in `out_kontrolle.txt`, `out_orbit.txt`.
