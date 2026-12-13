Außerhalb der Stufen, ungeprüft, kein Status.

# Kernsatz mit vorgegebenem Sternquotienten

**hergeleitet (Prosa)** — Eine sternweise Erweiterung von Satz B trägt über jedem Körper. Für die Vollquotientenfassung genügt die Gleichheit `rk Ψ⁺ + D⁺ = 3 rk R⁺`, wobei die zusätzlichen Relationszeilen in **beiden** Abbildungen R und Ψ berücksichtigt werden müssen. D⁺ kann entweder die Summe der Ränge der vorgegebenen lokalen Relationen oder die Summe ihrer globalen Sättigungen sein. Letztere Fassung ist schwächer in den Voraussetzungen. Auch die allgemeine Abschätzung `satzB_general` lässt sich mit diesen Größen übernehmen.

**gerechnet (Programm)** — Alle drei verlangten Blöcke erfüllen sogar die Gleichheit mit den vorgegebenen lokalen Rängen (ohne erst global sättigen zu müssen). Der GF(3)-74er benötigt eine Zusatzzeile, der GF(3)-79er zwei; der binäre 79er F1 fällt bereits unter den alten Satz B. Kein weiterer Block, keine Suche, keine Lean-Änderung, kein Push oder PR.

## 1. Lesestand und Datenstand

**übernommen (Quelle)** — Hauptzweig zum Lesezeitpunkt: [`9e3186d2d3f8a7e7d0f0c886b237a05e255b5c75`](https://github.com/Justus42/matmul-rank-n2m/commit/9e3186d2d3f8a7e7d0f0c886b237a05e255b5c75). Im Baum dieses Commits liegt Etappe 1, aber noch weder Etappe 2 noch Etappe 3. Um den ausdrücklich verlangten Anschluss an `relMap` und `satzB_general` herzustellen, wurden Etappe 2 und die zugehörige Lean-Datei **abweichend vom Hauptzweig lesend** aus dem offenen [PR #1061](https://github.com/Justus42/matmul-rank-n2m/pull/1061) bei Head `3b15bf4ea26143cc405077e1473fd56e28821e2f` gelesen. Etappe 3 ([PR #1063](https://github.com/Justus42/matmul-rank-n2m/pull/1063)) war noch offen und wurde entsprechend der Vorgabe nicht als gemergte Grundlage verwendet.

**übernommen (Quelle)** — Lean-Schnittstellen:

- [`KernsatzAlgebra.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/9e3186d2d3f8a7e7d0f0c886b237a05e255b5c75/erkundung/steigung-150-31/lean/paket-kernsatz/KernsatzAlgebra.lean): tatsächliches `satzA'` (allgemeine Abschätzung, nicht nur Fables Spezialfall).
- [`bericht-kernsatz-etappe-2.md`](https://github.com/Justus42/matmul-rank-n2m/blob/3b15bf4ea26143cc405077e1473fd56e28821e2f/erkundung/steigung-150-31/lean/paket-kernsatz/bericht-kernsatz-etappe-2.md), Blob `e5a64ac4db748d7f0afb2a900a68ccf898a4f2bb`.
- [`KernsatzB.lean`](https://github.com/Justus42/matmul-rank-n2m/blob/3b15bf4ea26143cc405077e1473fd56e28821e2f/erkundung/steigung-150-31/lean/paket-kernsatz/KernsatzB.lean), Blob `72da8a6e2c4eac094a01df1f366a1f17d62a5e13`. Insbesondere `Kern`, `relMap`, `psiMap`, `terms`, `corner_sum_add_bigD_le`, `three_m_le`, `satzB_general`, `satzB_iii`.
- `erkundung/steigung-fuenf/pappus/claude/fable-kernsatz.md` §§2–3, 6, gelesen im vorherigen Auftrag bei Merge `03dc7bf4cc66357ca149d278d7c73ea1ad9c1cd3`, Blob `bed50b8d472186f323745cd1b12d01a5c58afd79`; eigene Vorarbeit `chatgpt-pappus-gf3-m15-sternrelationen.md`, §2.2 (private Übergabe, kein Repo-Status).

**übernommen (Quelle)** — Konstruktionsquellen und Zertifikate (alle drei Zertifikate erneut am oben angegebenen main-Commit gelesen; Formatversion 1, Datum 2026-12-12). Die folgenden relativen Pfade beginnen unter `erkundung/steigung-fuenf/`.

| Datei | Git-Blob / Herkunft |
|---|---|
| `pappus/3x2x15-r74-gf3.json` | `88102ae1aea79efbdc39cbff0c668d3175b78c6d`, Codex, `codex-schlupfsuche.py, C7-1`, `compact` |
| `pappus/3x2x16-r79-gf3.json` | `7aba0ea021324b9ed4aa5e9d02b24621a3e57b77`, Codex, derselbe Seed, `linked` (nicht `turned+`) |
| `pappus/3x2x16-r79-gf2.json` | `3dbe585a80a448dc1689a49288b8f0ce3579bd9a`, ChatGPT, F1-Verklebung (nicht das separate Codex-JSON) |
| `codex-epsilon.md` / `.py` | zweiter HIT F 3 / `candidate`: farbige Punktfächersummen, Seed mit acht Termen. Blobs im vorigen Lesecommit `d7a5ea4a13b36e7ab9a369c25f690804210363e8`, `5389f3744f9092a63700ee8fbb0f2c1b8f68641e` |
| `codex-schlupfsuche.md` / `.py` | `compact`, `linked`, `stack`, `identify`, `attach`, `complete`; Blobs im vorigen Lesecommit `d60763ccc83591d68a7326e43bd557afa7969188`, `e23dfea2902e44c19289ef77bfe10682333e9df1` |
| `pappus/chatgpt-fano-f1.md` | `2fa391ce76bc1871a0923491f4af7e3a9710c1e0`, kompletter Baucode `seed`, `glue`, `complete` |
| `pappus/chatgpt-t1-t2-dichte-bloecke.md` | `f5750d0725ff6a13d6da83ad28c8c0cabd82f7af`, Vergleichsprofile, keine Quelle der neu gewählten Relationen |

**gerechnet (Programm)** — Die drei Kerne wurden aus den Bauangaben, nicht aus den Ausgabematrizen der Zertifikate, rekonstruiert. Die rekonstruierten Eingabezeilen stimmen mit den aus GitHub abgerufenen ersten 16, 17 bzw. 17 Produkt-Eingaben überein (eintragsweiser Abgleich der ausgegebenen Zeilen, 576 bzw. 646 bzw. 646 Einträge). Der Anhang enthält zusätzlich einen automatischen JSON-Abgleich als optionalen Aufruf. Die ursprünglichen Sternmarken sind in beiden Konstruktionen Farbe plus projektiver Punkt; die verschiedenen ursprünglichen Kopien bleiben durch die Gewichte getrennt. Es wurden keine Sternmarken nachträglich optimiert. Eine erneute Brent-Prüfung aller drei Zertifikate war nicht Gegenstand dieses Laufs; für den 74er wurde sie im vorigen Auftrag ausgeführt, die beiden anderen haben Prüfprotokolle der Konstruktoren. Hier wird die hinreichende Rangbedingung unabhängig gerechnet.

## 2. Satz: vorgegebene lokale Zusatzrelationen

### 2.1 Daten und Definitionen

**hergeleitet (Prosa)** — Sei K ein beliebiger Körper, T eine endliche Termmenge, ℓ=|T|. Ausgangsdaten sind ein `Kern K T S n` wie in PR #1061: Rahmen g_t,h_t ∈ K³ mit η_t=g_t×h_t≠0, Gewichte a_t∈Kⁿ, je Farbe k∈{A,B,C} eine Sternmarkierung. Innerhalb eines Sterns c=(k,mark) sind die Ecken p_{t,k}=g_t,h_t,g_t+h_t proportional. Bezeichne mit T_c seine Termmenge. Leere Sterne verursachen keine Schwierigkeiten.

**hergeleitet (Prosa)** — Im formalen Relationsraum V=K^(2ℓ) seien r_t,s_t die Koordinateneinheitsvektoren. Es ist hilfreich, V als Zeilenraum zu lesen und seinen Dual V* als Spaltenraum; die kanonische Koordinatenpaarung identifiziert beide in der Matrixdarstellung. Setze

```
f_{t,A} = s_t,   f_{t,B} = -r_t,   f_{t,C} = r_t-s_t,
F_c = span{ f_{t,k} : t∈T_c } ⊆ V,
N_c^0 = span{ Σ_{t∈T_c} a_t[i] f_{t,k} : i=1,...,n }.
```

Die f-Vektoren eines einzelnen Sterns sind unabhängig (verschiedene Termkoordinaten, jeweils ein nichtverschwindender Vektor), also dim F_c=|T_c|. Das Vorzeichen bei B ist unverändert aus `lamX`, `lamY`. Die gewöhnliche Relationsmatrix R₀ hat die obigen Gewichtszeilen; N₀=row R₀, D₀=Σ dim N_c^0.

**hergeleitet (Prosa)** — **Neue Kandidatendaten:** Für jeden Stern c eine endliche Liste von Koeffizientenvektoren b_{c,j}∈K^{T_c}. Jeder beschreibt die formale Zusatzzeile v_{c,j}=Σ_{t∈T_c} b_{c,j}[t] f_{t,k}∈F_c. Die Listen dürfen leer oder abhängig sein. Es wird nicht verlangt, dass die Zeilen schon in N₀ liegen; genau das erlaubt einen echten zusätzlichen Quotienten. Die Sternlokalisierung ist eine Eingabebedingung, kein Ergebnis einer Brent-Rechnung. Es werden weder rechte Rahmen ρ,s noch Ausgabematrizen noch ein fertiges Verfahren vorausgesetzt.

**hergeleitet (Prosa)** — Setze L_c=N_c^0+span{v_{c,j}}, N=Σ_c L_c und R⁺ gleich R₀ gestapelt mit allen Zusatzzeilen. Definiere d=rk R⁺=dim N und m=2ℓ−d. Für eine Zeile v mit Termkoeffizienten (v_{r,t},v_{s,t}) ist ihre angehobene Schlupfzeile in Komponente j∈{1,2,3}

```
Ψ_v,j = ( (v_{r,t} η_t[j], v_{s,t} η_t[j]) )_{t∈T}.
```

Ψ⁺ besteht aus diesen drei Zeilen pro Zeile von R⁺; äquivalent Ψ⁺(x,y) hat pro v den Vektor Σ_t (v_{r,t}x_t+v_{s,t}y_t)η_t. Setze p=rk Ψ⁺. Abhängige Relationszeilen ändern p nicht, weil v↦Ψ_v,j linear ist. Man darf zur Rangrechnung also lokale Basen verwenden oder zuerst R⁺ global reduzieren. Wichtig: Nicht nur R, sondern auch Ψ muss erweitert werden, mit den unveränderten tatsächlichen Normalen, nicht willkürlich projektiv normierten Normalen.

**hergeleitet (Prosa)** — Zwei lokale Rangmaße:

- D_loc = Σ_c dim L_c (direkt aus den vorgegebenen Zeilen je Stern, unabhängig vom globalen Quotienten).
- D_sat = Σ_c dim(N∩F_c) (global gesättigt; jede zusätzliche lokal sichtbare Konsequenz zählt mit).

Es gilt D_loc≤D_sat. Der Sättigungsrang ist ebenfalls vor einem Verfahren berechenbar: `dim(N∩F_c) = d + |T_c| − rk([R⁺; B_c])`, wobei B_c aus den unabhängigen f-Zeilen des Sterns besteht. Gleichwertig kann man den Rang der Bilder von B_c im Quotienten abziehen. Das vermeidet einen Suchlauf in fertigen Verfahren.

### 2.2 Hinreichende Vollquotientenfassung

**hergeleitet (Prosa)** — **Satz SQ (Sternquotient):** Für obige Daten gilt für D=D_sat (und ebenso für D=D_loc)

```
p + D ≤ 3d.
```

Erfüllen sie

```
(*)    p + D = 3d,
```

so gilt mit m=2ℓ−d

```
tensorRank K 3 2 m ≤ 6*m − ℓ.
```

Hier ist D_sat die schwächere Voraussetzung; D_loc ist die leichter zu implementierende Version. Beide sind hinreichend. Ist (*) mit D_loc erfüllt, erzwingt die Ungleichung mit D_sat sogar D_loc=D_sat und damit L_c=N∩F_c an jedem Stern. Es braucht also im schnellen Filter keine vorausgesetzte Sättigung. Die Gleichheit wird nicht als notwendige Bedingung für Satz A oder für die Existenz eines Verfahrens behauptet.

**hergeleitet (Prosa)** — Vollständige Herleitung. Wähle eine Basis φ₁,…,φ_m von N^⊥=ker R⁺⊆V*, und bilde die Matrix Φ mit diesen Zeilen (in der Koordinatenidentifikation). Ihre Spalten sind ρ_t,s_t∈K^m. Die surjektive Abbildung V→K^m, v↦Φv^T, hat Kern N, weil sie N annulliert und beide Räume die passende Dimension haben. Definiere

```
Q_t = g_t ρ_t^T,
W^A_t = g_t s_t^T,
W^B_t = h_t ρ_t^T,
W^C_t = (g_t+h_t)(ρ_t−s_t)^T,
P_k = span_t W^k_t,
U = span_t Q_t + Σ_k P_k ⊆ Mat(3,m,K).
```

Das Minuszeichen in f_{t,B} ist für Spann und Dimensionsabschätzungen unschädlich. Die Zuordnung entspricht `κ.terms φ` aus Etappe 2.

**hergeleitet (Prosa)** — Schritt 1 (Schlupf). Die nichtentartete Eintragspaarung auf Mat(3,m,K) identifiziert den Annihilator von U mit den Matrizen Θ, die orthogonal zu jedem Q_t und W^k_t sind. Setze ξ_t=Θρ_t, υ_t=Θs_t. Die Orthogonalitäten sind

```
g_t·ξ_t=0, g_t·υ_t=0, h_t·ξ_t=0,
(g_t+h_t)·(ξ_t−υ_t)=0.
```

Aus den ersten drei und der vierten folgt zusätzlich h_t·υ_t=0. Da g_t,h_t unabhängig sind, ist ihr gemeinsamer Orthogonalraum in K³ eindimensional und von η_t erzeugt: ξ_t=x_tη_t, υ_t=y_tη_t, mit eindeutigen Skalaren x_t,y_t. Dieser Schritt gilt auch in Charakteristik 2 und verlangt nicht η_t·η_t≠0. Umgekehrt erfüllen solche Spalten die vier Orthogonalitäten.

Schreibe Ξ=ΘΦ. Weil die Zeilen von Φ eine Basis von N^⊥ bilden, ist Θ↦ΘΦ eine Bijektion auf die Matrizen Ξ, deren Zeilen in N^⊥ liegen. Für die soeben beschriebenen Spalten heißt dies: für jede Relationszeile v aus R⁺ ist Σ_t (v_{r,t}x_t+v_{s,t}y_t)η_t=0. Genau dies ist Ψ⁺(x,y)=0. Beide Zuordnungen sind linear und invers. Daher

```
dim U^⊥ = dim ker Ψ⁺ = 2ℓ−p,
dim U = 3m−2ℓ+p.                      (1)
```

Hier ist kein numerischer Befund und keine Annahme der Direktheit verwendet.

**hergeleitet (Prosa)** — Schritt 2 (Sternabschätzung). Sei c ein nichtleerer Stern. Wähle einen von null verschiedenen Repräsentanten der linken Eckrichtung p_c. Alle p_{t,k} in diesem Stern sind nichtverschwindende Vielfache von p_c. Daher ist der Spann der W^k_t für t∈T_c genau p_c⊗Φ(F_c); bei Farbe B lediglich mit einem gemeinsamen Vorzeichenwechsel der rechten Vektoren. Die Abbildung b↦p_c⊗b ist injektiv. Seine Dimension ist also |T_c|−dim(N∩F_c). Addiert man die Dimensionen der sternweisen Räume, erhält man eine obere Schranke für die Dimension des jeweiligen Farbraums; eine Direktheit zwischen Sternen wird dabei nicht unterstellt. Folglich

```
Σ_k dim P_k ≤ 3ℓ − D_sat ≤ 3ℓ − D_loc.   (2)
```

**hergeleitet (Prosa)** — Schritt 3 (Dimensionskette). Aus (1), (2) und der Erzeugung von U folgt für jede der beiden D-Wahlen

```
3m−2ℓ+p = dim U ≤ ℓ + Σ_k dim P_k ≤ 4ℓ−D.
```

Einsetzen von m=2ℓ−d und Umstellen ergibt p+D≤3d. Bei (*) sind beide Ungleichungen Gleichungen. Insbesondere dim U=ℓ+Σ dim P_k. Schreibe Q=span{Q_t}; dann dim Q≤ℓ und

```
dim U ≤ dim Q + dim(Σ P_k) ≤ ℓ + Σ dim P_k.
```

Gleichheit an beiden Stellen zwingt dim Q=ℓ, dim(Σ P_k)=Σ dim P_k und Q∩(Σ P_k)=0. Das sind exakt (Z1) und (Z2) aus Satz A′ der Prosa. Die Q_t sind damit unabhängig modulo der Eckräume; keine zusätzliche Direktheitsannahme ist nötig. Insbesondere ℓ≤3m, sodass die natürliche Subtraktion im Lean-Ziel keine Randfallprobleme macht.

**hergeleitet (Prosa)** — Schritt 4 (Ergänzung und Produktzahl). Je Farbe wähle eine Basis P_k aus den nichtverschwindenden Rang-eins-Erzeugern W^k_t. Zusammen mit allen Q_t ist dies eine unabhängige Familie. Ergänze sie durch Matrixeinheiten zu einer Basis der 3m-dimensionalen Matrixmenge. Die ergänzenden Matrixeinheiten sind Rang eins und erhalten beliebige Farben; sie werden in der Entwicklung der ursprünglichen W^k_t nicht benötigt. Somit sind A1 und A2 aus Satz A erfüllt. Die Schlitzidentität aus dessen Herleitung lautet π_t=⟨Q_t,AB⟩−τ^A(W^A_t)+τ^B(W^B_t)−τ^C(W^C_t). Jedes übrige Basisglied X_j hat zwei einzelne Rang-eins-Produkte σ_j,τ_j, deren Summe ⟨X_j,AB⟩ ist. Die τ_j-Korrekturen rekonstruieren die ℓ Q-Koordinaten durch die π_t. Entwicklung in der dualen Basis rekonstruiert AB. Damit gibt es ℓ+2(3m−ℓ)=6m−ℓ Produkte, wie verlangt. □

**hergeleitet (Prosa)** — Bemerkung zur Formulierung in Fables §6: Die gesättigte Bilanz ist eine sichere hinreichende Bedingung. Die Herleitung benötigt nicht die Umkehrung „Satz A′ ⇒ (*)“. Insbesondere darf ohne Zusatzargument nicht angenommen werden, dass sternweise Eckräume derselben Farbe unabhängig sind. Der hier benötigte Schluss geht ausschließlich von der Bilanz zur Direktheit. Keine Gleichsetzung einer bloßen Dimensionszahl mit A1/A2.

### 2.3 Allgemeine Fassung für die vorhandene Lean-Schnittstelle

**hergeleitet (Prosa)** — Die Etappe-2-Form von `satzB_general` wird sogar ohne Vollquotient übernommen. Für beliebige m linear unabhängige Vektoren φ_i∈ker R⁺ gilt

```
(SQ-general)    tensorRank K 3 2 m + 2D + 2p ≤ 11ℓ,
```

mit D_loc oder D_sat (letzteres weiterhin bezüglich des gesamten N=row R⁺, nicht nachträglich bezüglich des kleineren gewählten Raums). Es genügt für Existenz einer solchen Familie m+d≤2ℓ.

**hergeleitet (Prosa)** — Herleitung: Mit den φ_i als Zeilen von Φ bleibt Θ↦ΘΦ injektiv, da die Zeilen unabhängig sind. Der Schluss Θ⊥U ⇒ (x,y)∈ker Ψ⁺ aus Schritt 1 gilt unverändert, aber die Surjektivität wird nicht mehr benötigt. Also `3m+p ≤ dim U+2ℓ`. Für Schritt 2 gilt weiterhin, dass N∩F_c im Kern der Sternabbildung liegt, da jede φ_i alle Relationszeilen annulliert. Somit `Σ dim P_k+D≤3ℓ`. Die tatsächliche allgemeine Lean-Fassung `satzA'` in `KernsatzAlgebra.lean` lautet (für n=3):

```
tensorRank K 3 2 m ≤ ℓ + 2*(Σ dim P_k + (3*m − dim U)).
```

Sie verwendet je Farbe unabhängige Eck-Erzeuger und Matrixeinheiten modulo U; sie setzt Z1/Z2 nicht voraus. Wegen dim U≤3m ist die Differenz gewöhnliche nichtnegative Arithmetik. Die beiden neuen Schranken implizieren `Σ dim P_k ≤ 3ℓ−D` und `3m−dim U ≤ 2ℓ−p`. Einsetzen ergibt (SQ-general). Für den Vollquotienten und (*) ist die rechte Ranggrenze `11ℓ−2(p+D)=11ℓ−6d=6m−ℓ`. Das ist derselbe Anschluss wie in PR #1061 (arithmetischer Abschluss mit `omega`). □

### 2.4 Lean-Bauplan (Schnittstellenvorschlag, kein Lean-Lauf)

**hergeleitet (Prosa)** — Minimaler Eingriff: `Kern` und `terms` unverändert lassen. Eine endliche Zusatzindexmenge E erhält zu jedem e∈E eine Farbe k_e, Sternmarke c_e und einen Koeffizientenvektor `b e : T → K`, der außerhalb `κ.starSet k_e c_e` null ist. Ein lokaler Vektor auf dem Subtyp der Sternterme wäre gleichwertig, aber diese Variante vermeidet Subtyp-Konvertierungen in den Summen. Der Trägernachweis ist Pflicht. Die Zieltypen können Produkte sein; alte und neue Zeilen müssen nicht die gleiche Anzahl Gewichtskoordinaten haben.

**hergeleitet (Prosa)** — In der vorhandenen Notation `z : (T → K) × (T → K)`, `lamX`, `lamY`:

```
relMapPlus(z) = (κ.relMap z,
  fun e => Σ_t b[e,t] * (lamX k_e * z.1 t + lamY k_e * z.2 t))
psiMapPlus(z) = (κ.psiMap z,
  fun e => Σ_t (b[e,t] * (lamX k_e * z.1 t + lamY k_e * z.2 t)) • κ.normal t)
```

`rkRPlus` und `rkPsiPlus` wie bisher als `finrank K (LinearMap.range ...)`. Für `DlocPlus` nimmt man pro Stern im Koeffizientenraum auf `T_c` den Spann der Zeilen `fun t => κ.a t i` sowie der diesem Stern zugeordneten b-Zeilen. Die lokale Einbettung über `lamX,lamY` ist injektiv, also ist dessen Dimension dim L_c. Ohne Zusatzzeilen ist dies nach `finrank_span_transpose` genau `starRank`. Für `DsatPlus` alternativ: V als Produkt von zwei Funktionsräumen, `N = (ker relMapPlus)^⊥` in der Koordinatenpaarung; die Dimension von `N ⊓ F_c` summieren. Eine rechnerisch günstigere Implementierung verwendet die Ränge gestapelter Zeilenfamilien, siehe §2.1.

**hergeleitet (Prosa)** — Vorgeschlagene Satzköpfe (Pseudocode, Namen der neuen Definitionen sind Vorschläge; nicht als typgeprüfter Lean-Code zu lesen):

```lean
-- q : SternExtra κ; enthält E, Sternzuordnung, b und Trägernachweis
-- r, p, D : natürliche Ränge des erweiterten Systems
-- in der Namespace- und Typeclass-Umgebung aus KernsatzB.lean

theorem satzB_sternquotient_general (κ : Kern K T S n)
    (q : SternExtra κ) {m : ℕ}
    (φ : Fin m → (T → K) × (T → K))
    (hφ : LinearIndependent K φ)
    (hZ : ∀ i, q.relMapPlus (φ i) = 0) :
    tensorRank K 3 2 m + 2 * q.DlocPlus + 2 * q.rkPsiPlus
      ≤ 11 * Fintype.card T := ...

theorem satzB_sternquotient (κ : Kern K T S n) (q : SternExtra κ)
    (hx : q.rkPsiPlus + q.DlocPlus = 3 * q.rkRPlus) :
    tensorRank K 3 2 (2 * Fintype.card T - q.rkRPlus)
      ≤ 6 * (2 * Fintype.card T - q.rkRPlus) - Fintype.card T := ...
```

Dieselben Köpfe mit `DsatPlus` bilden die gesättigte Variante. Die Existenzfassung mit `m + q.rkRPlus ≤ 2 * Fintype.card T` folgt wie `satzB_general'`. Für die erste Lean-Etappe reicht die ungesättigte Version: alle drei Tests erfüllen sie, und die globale Schnittdimension muss nicht eigens formalisiert werden.

**hergeleitet (Prosa)** — Lokale Änderungen am Beweisweg von Etappe 2: (a) `star_bound` durch die größere Zeilenfamilie stärken; alle diese Zeilen annullieren die gewählten φ. (b) `three_m_le` durch `psiMapPlus` ersetzen; die alten und die neuen Relationen werden in demselben Annihilatorargument ausgewertet, `eq_smul_cross` bleibt unverändert. (c) `finrank_ker_relMap` und `exists_kernel_family` für die neue Zielabbildung verwenden. (d) `satzA'` unverändert einsetzen. (e) den Rangvergleich p+D≤3d aus der vollen Basis wie `satzB_ii` herleiten; Vollquotienten- und Existenzfassung danach rein arithmetisch. `weightRank`, die Netzwerklemmata und die ursprüngliche B′-Form werden für SQ nicht benötigt. Kein Aufruf von `satzB_general` mit unveränderten Rängen und bloß zusätzlichen Hypothesen: das würde den Effekt der Zusatzzeilen nicht erfassen.

## 3. Exakte Tests der drei Konstruktionen

**gerechnet (Programm)** — Ganzzahlige Gauß-Elimination mit Reduktion mod p, keine Gleitkommazahlen, keine Enumeration von Kandidaten. Der Anhang rekonstruiert für jeden Block erst die formal vorgegebenen Zeilen, dann R⁺ und Ψ⁺ aus denselben Zeilen. Unabhängige Kontrolle: die rekonstruierte ursprüngliche rechte Rahmenmatrix hat Rang m, alle R⁺-Zeilen liegen in ihrem Relationsraum, und die Ränge erzwingen Gleichheit der Relationsräume. Zusätzlich werden P_k, W=ΣP_k, U und die rechten Rahmenränge im neu konstruierten Nullraum gemessen. Keine Annahme, dass der von der Rangrechnung gewählte Quotientenbasiswechsel identisch mit der ursprünglichen Koordinatenwahl ist.

### 3.1 GF(3), m=15, `compact`

**übernommen (Quelle)** — `codex-schlupfsuche.md`, „Stapeln und Verbinden“: zwei Kopien des C7-1-Seeds (Termnummern 1–8 und 9–16); Kopiengewichte (1,0) und (0,1). Der Seed stammt aus `codex-epsilon.md`, zweiter HIT F 3. Die ursprüngliche Zeilenidentifikation ist e₂+e₁₂=0 im 16-dimensionalen rechten Zwischenraum. Im formalen Raum ist `s_5+s_14` ein Urbild dieser Zeile. Beide Terme liegen im Stern A:001. Zusatzliste genau dieses eine Element, alle anderen leer. Das ist die Konstruktion aus dem vorigen Auftrag.

**gerechnet (Programm)** — R₀ hat Rang 16, D₀=18, Ψ₀ Rang 30. Die zusätzliche Zeile erhöht den Relationsrang auf 17 und den Schlupfmatrixrang auf 32; D_loc=D_sat=19. Am Stern A:001, Reihenfolge 4,5,6,12,13,14, sind die zwei alten Koeffizientenzeilen `111000`, `000111` und die Zusatzzeile `010001`. Alle anderen Sternränge bleiben zwei. Der Rangtest ergibt `32+19=51=3·17`. Also m=32−17=15 und `tensorRank GF(3) 3 2 15 ≤ 90−16=74`. **Fällt unter SQ.**

### 3.2 GF(3), m=16, `linked`

**übernommen (Quelle)** — Derselbe Seed und dieselben beiden Kopien, hier ohne die Identifikation des 74ers. `codex-schlupfsuche.md`, „Verbindungsterme“: neuer Term t=17 mit g=e₃, h=e₂, ρ=−e₁₄, s=e₂ im gemeinsamen 16-dimensionalen rechten Raum (einbasierte Koordinaten). Im ursprünglichen Seed hat s₅=e₂; in der zweiten Kopie ist ρ₁₅=−e₁₄. Die Termnummern und Vorzeichen folgen direkt aus den Seedzeilen. Das gespeicherte Zertifikat hat exakt diesen neuen Rahmen, nicht die gedrehte Alternative.

**hergeleitet (Prosa)** — Wähle die beiden alten Kopiengewichte wie zuvor, den Verbindungsterm mit Gewicht (0,0), denn er kommt in keiner der beiden ursprünglichen Fächersummen vor. Nullgewicht ist in `Kern` zulässig. Verwende die ursprünglichen farbigen projektiven Punkte als Sternmarken, einschließlich des neuen C-Sterns 011. Die ausdrücklich vorgegebenen Zusatzzeilen sind

```
v_A = s_17 − s_5      ∈ F_(A:001),
v_B = r_17 − r_15     ∈ F_(B:010).
```

Bei Farbe B ist die Koeffizientenliste in den f=-r-Koordinaten entsprechend mit umgekehrtem Vorzeichen zu schreiben; der Relationsraum ist unverändert. Keine zusätzliche Relation am C-Stern 011: Sein einzelner Term hat dort Gewicht null. Die beiden neuen Zeilen identifizieren die zwei formalen Koordinaten des Verbindungsterms mit den alten rechten Zeilen; sie erzwingen genau die vorgeschriebene Erweiterung, ohne den rechten Zwischenraum weiter zu quotientieren.

**gerechnet (Programm)** — R₀ hat Rang 16, D₀=18 und Ψ₀ Rang 30 (jetzt in 34 formalen Spalten). R⁺ hat Rang 18, Ψ⁺ Rang 34 und D_loc=D_sat=20. Die Zusatzquotienten sind genau die beiden eindimensionalen an A:001 und B:010. Der neue C-Stern hat lokalen und gesättigten Relationsrang null. Die Ranggleichheit ist `34+20=54=3·18`. Also m=34−18=16 und `tensorRank GF(3) 3 2 16 ≤ 96−17=79`. **Fällt unter SQ.**

### 3.3 GF(2), m=16, F1

**übernommen (Quelle)** — `chatgpt-fano-f1.md` (Bau `seed`, `glue`): je neun Terme mit g aus (100,010,110), h aus (101,011,111), lexikographische Produktreihenfolge. Jeder der zehn farbigen Punkte des Seeds erhält eine Fächersumme. Die zweite Kopie wird links durch (x,y,z)↦(x+z,y+z,z) transformiert. Identifiziert werden beide rechten Zeilen von (0,1) der ersten Kopie und (0,0) der zweiten; beide Indizes hier ab null. Anschließend wird das Duplikat in der zweiten Kopie entfernt. Die übrigen fünf geometrisch koinzidenten Termpaare bleiben getrennt. Das ergibt die 17 Terme des gespeicherten F1-Zertifikats.

**hergeleitet (Prosa)** — Auf der verbleibenden Termmenge tragen die ersten neun Terme die erste Gewichtskoordinate, die letzten acht die zweite; der gemeinsame Term t=2 trägt **beide** (1,1). Die Gewichtszeilen lauten

```
11111111100000000
01000000011111111
```

Durch Einsetzen des gemeinsamen formalen Paars in die beiden ursprünglichen Fächersysteme wird die Gluing-Identifikation bereits auf Ebene der Termmenge vollzogen. Es bleiben ausschließlich gewöhnliche Sternrelationen mit diesen beiden Gewichten. Die formal vorherige Identifikation ist keine zusätzliche Relation im bereits reduzierten 17-Term-Raum. Die Zusatzlisten sind daher sämtlich leer. Dies folgt aus dem Bauplan, nicht aus einer nachträglichen Suche nach Gewichten.

**gerechnet (Programm)** — R₀=R⁺ im Sinne desselben Zeilenraums, Rang 18; Ψ₀=Ψ⁺, Rang 34; D₀=D_loc=D_sat=20. Alle elf Sternränge sind bereits gesättigt (neun vom Rang 2, zwei vom Rang 1). `34+20=54=3·18`. Also m=16, ℓ=17 und `tensorRank GF(2) 3 2 16 ≤ 79`. **Fällt unter SQ, bereits ohne Zusätze unter Satz B.** Der erweiterte Satz verlangt keine Unabhängigkeit der Gewichte je geometrischer Gerade; daher stören die aus T1 bekannten mehrfachen gefärbten Tripel nicht.

### 3.4 Gesamtbilanz

**gerechnet (Programm)** — Exakte Werte; p hier Schlupfmatrixrang (Körper jeweils in der ersten Spalte), d Relationsrang. `x0=3 d0−D0−p0` bezeichnet die ursprüngliche Gleichheitslücke, nicht eine Aussage über die Optimalität der Konstruktion.

| Block | ℓ | d₀ | D₀ | p₀ | x₀ | Zusatzzeilen | d | D_loc | D_sat | p | p+D_sat / 3d | m | Grenze |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|---:|
| GF(3) compact | 16 | 16 | 18 | 30 | 0 | 1 | 17 | 19 | 19 | 32 | 51/51 | 15 | 74 |
| GF(3) linked | 17 | 16 | 18 | 30 | 0 | 2 | 18 | 20 | 20 | 34 | 54/54 | 16 | 79 |
| GF(2) F1 | 17 | 18 | 20 | 34 | 0 | 0 | 18 | 20 | 20 | 34 | 54/54 | 16 | 79 |

**hergeleitet (Prosa)** — Dass x₀ in allen drei Zeilen bereits null ist, ist kein Widerspruch. Bei den GF(3)-Kernen ist die Dimension des *alten* Vollquotienten 16 bzw. 18; Satz B in seiner Vollquotientenfassung betrifft zunächst genau diese Dimensionen. Die ursprünglichen Gewichte erfassen nicht die zusätzliche Zeilenidentifikation bzw. die beiden neuen rechten Koordinaten des Verbindungsterms. Für die tatsächlichen Quotienten ist R⁺ und nicht R₀ maßgeblich. Man darf nicht d aus R⁺, aber D und p aus R₀ in derselben Gleichheit verwenden. Die Stärke von SQ ist, dass er die von Anfang an mitgelieferten lokalen Zusatzgleichungen korrekt erfasst.

**gerechnet (Programm)** — Unabhängige Rangkontrolle im jeweiligen Vollquotienten:

| Block | dim P_A,P_B,P_C | dim W | dim U | dim(U/W) | rechte Rahmenränge |
|---|---|---:|---:|---:|---|
| GF(3) compact | 9,10,10 | 29 | 45 | 16 | alle 2 |
| GF(3) linked | 10,10,11 | 31 | 48 | 17 | alle 2 |
| GF(2) F1 | 11,11,9 | 31 | 48 | 17 | alle 2 |

Die direkte Rangkontrolle bestätigt Z1/Z2 in allen drei Fällen. Für den Satz selbst wird sie nicht vorausgesetzt; sie ist ein Kontrollweg für die Rechnung. Die genauen Sternlisten stehen in Anhang B.

## 4. Reichweite und offene Punkte

**hergeleitet (Prosa)** — SQ ist ein Konstruktionssatz für vorab angegebene Rahmen, Sterne, Gewichte und lokale Quotientenrelationen. Er liefert eine prüfbare hinreichende Bedingung, bevor ein Verfahren ausgegeben wird. D_loc genügt bei allen drei verlangten Beispielen; D_sat kann in anderen Kandidaten eine schwächere hinreichende Voraussetzung geben. Es ist nicht erforderlich, die zusätzlichen Zeilen durch andere Sternrelationen herzuleiten: sie dürfen echte neue Relationen sein und ändern dann m. Der eigentliche Mechanismus ist die Kopplung der normalen Relationen und der mit Normalen angehobenen Relationen.

**offen** — Keine Behauptung, dass SQ alle unter Satz A ergänzbaren Kerne erfasst, oder dass alle erfolgreichen Quotienten durch lokal vorgegebene Zeilen erzeugbar sind. Keine Auswahlregel für neue Zusatzrelationen, keine Aussagen über neue Rekorde, Optimalität, andere Körper oder andere Blöcke. Der Satz ist hier Prosa, nicht neu formalisiert oder unabhängig gegengelesen. Die Lean-Köpfe sind Vorschläge; Etappe 2 ist zum gelesenen Stand nur PR-Head, kein main-Inhalt. Kein Lean-Lauf für diese Erweiterung. Die mitgelieferten Skripte rechnen nur die drei Kandidaten und verändern keine Dateien.

## Anhang A – ausgeführtes Rechenskript

**gerechnet (Programm)** — Python 3 mit NumPy, ganzzahlige Matrizen und modularer Gauß-Algorithmus. Das Skript kann ohne Repo-Zugriff laufen (die Seed-Daten stehen im Skript). Optional `python sterncheck.py /Pfad/zum/pappus-Ordner` vergleicht zusätzlich alle Kern-Eingabematrizen automatisch mit den drei Original-JSONs. Dieser optionale Datei-Aufruf wurde hier nicht ausgeführt; die rekonstruierten Zeilen wurden mit den per GitHub gelesenen Zeilen verglichen. Die Rangrechnung und die Originalbau-Rekonstruktion wurden vollständig ausgeführt.

```python
import numpy as np
from collections import defaultdict
from itertools import product

def rr(A,p,n=None):
    A=np.array(A,dtype=np.int64)
    if n is not None: A=A.reshape(-1,n)
    A=A.copy()%p; piv=[]
    for j in range(A.shape[1]):
        i=len(piv); z=next((k for k in range(i,len(A)) if A[k,j]),None)
        if z is None: continue
        A[[i,z]]=A[[z,i]]; A[i]=A[i]*pow(int(A[i,j]),-1,p)%p
        for k in range(len(A)):
            if k!=i: A[k]=(A[k]-A[k,j]*A[i])%p
        piv.append(j)
    return A[:len(piv)],piv

def rank(A,p,n=None):return len(rr(A,p,n)[1])
def null(A,p,n=None):
    B,piv=rr(A,p,n); n=B.shape[1]; f=[j for j in range(n) if j not in piv]
    C=np.eye(n,dtype=int)[:,f]; C[piv,:]=-B[:,f]%p
    return C

def norm(v,p):
    return tuple(int(x)%p*pow(int(next(x for x in v if x%p))%p,-1,p)%p for x in v)

def star_data(G,H,weights,p):
    ell=len(G); E=np.eye(2*ell,dtype=int).reshape(ell,2,-1)
    F=np.array([E[:,1],-E[:,0],E[:,0]-E[:,1]])%p
    stars=defaultdict(list)
    for k,points in enumerate((G,H,(G+H)%p)):
        for t,x in enumerate(points):stars[k,norm(x,p)].append(t)
    B={c:F[c[0],ts] for c,ts in sorted(stars.items())}
    loc={c:rr(weights[:,ts]@B[c],p)[0] for c,ts in sorted(stars.items())}
    return E,stars,B,loc

def calc(label,G,H,weights,extra,p,expected):
    ell=len(G); E,stars,B,loc=star_data(G,H,weights,p); R0=np.vstack(list(loc.values())); D0=sum(map(len,loc.values()))
    def psi(R):
        eta=np.cross(G,H)%p
        return (R[:,:,None]*np.repeat(eta,2,axis=0)[None,:,:]).transpose(0,2,1).reshape(-1,2*ell)%p
    aug={c:rr(np.vstack([rows,*extra.get(c,[])]),p)[0] for c,rows in loc.items()}
    for c,vecs in extra.items():
        assert c in B and rank(np.vstack([B[c],*vecs]),p)==len(B[c])
    R=np.vstack(list(aug.values())); d=rank(R,p); D=sum(map(len,aug.values())); P=psi(R); rp=rank(P,p)
    Phi=null(R,p); m=Phi.shape[1]; assert rank(expected,p)==m and expected.shape==(2*ell,m)
    assert not (R@expected%p).any()
    assert rank(np.vstack([Phi.T,expected.T]),p)==m
    # Equality of the actual formal relation subspace, independently of basis.
    Sat=0; pc=[[],[],[]]
    print('\n',label,'ell',ell,'m',m,'rkR0,D0,rkPsi0',rank(R0,p),D0,rank(psi(R0),p),'rkR,D,rkPsi',d,D,rp)
    for c,rows in aug.items():
        I=B[c]@Phi%p; sat=len(B[c])-rank(I,p); Sat+=sat
        assert sat>=len(rows)
        print('star',c,'terms',','.join(str(t+1) for t in stars[c]),'local',len(loc[c]),'aug',len(rows),'sat',sat)
        pc[c[0]].extend(np.outer((G,H,(G+H)%p)[c[0]][t], B[c][j]@Phi%p).ravel()%p for j,t in enumerate(stars[c]))
    Q=[np.outer(G[t],Phi[2*t]).ravel()%p for t in range(ell)]
    W=np.vstack([np.array(x) for x in pc]); U=np.vstack([Q,W]); dims=[rank(x,p) for x in pc]
    print('Dsat',Sat,'(*)',rp+Sat,3*d,'Dloc test',rp+D,3*d,'P',dims,'W',rank(W,p),'U',rank(U,p),'QmodW',rank(U,p)-rank(W,p))
    print('right frame ranks',sorted(set(rank(Phi[2*t:2*t+2],p) for t in range(ell))))
    return Phi

# Codex C7-1, directly from the second HIT F 3 in codex-epsilon.md.
seed='''100 010 10000100 10022122
100 212 00100001 21110001
100 111 00001000 02201210
001 020 20000000 02020000
001 121 00200000 01000000
001 222 00002000 00010000
102 020 00000200 00000020
102 121 00000002 00000010'''
def readrows(s):return [np.array([[int(ch) for ch in r.split()[j]] for r in s.strip().splitlines()]) for j in range(4)]
g,h,r,s=readrows(seed); G=np.vstack([g,g]); H=np.vstack([h,h]); weights=np.repeat(np.eye(2,dtype=int),8,axis=1)
Z=np.vstack([np.pad(np.stack([r,s],axis=1).reshape(16,8),((0,0),(0,8))),np.pad(np.stack([r,s],axis=1).reshape(16,8),((0,0),(8,0)))])
# compact: exactly the row identification e2+e12 of codex-schlupfsuche.py.
q=np.eye(16,dtype=int)[1]+np.eye(16,dtype=int)[11]
E,_,_,_=star_data(G,H,weights,3)
assert np.array_equal((E[4,1]+E[13,1])@Z%3,q)
C=Z@null([q],3)%3
Gcompact,Hcompact=G.copy(),H.copy()
calc('GF3 compact',G,H,weights,{(0,(0,0,1)):[E[4,1]+E[13,1]]},3,C)
# linked: explicit new frame in codex-schlupfsuche.md, right rows -e14,e2.
G2=np.vstack([G,[0,0,1]]); H2=np.vstack([H,[0,1,0]]); w2=np.pad(weights,((0,0),(0,1)))
Z2=np.vstack([Z, -np.eye(16,dtype=int)[13], np.eye(16,dtype=int)[1]])%3
E,_,_,_=star_data(G2,H2,w2,3)
assert np.array_equal(Z2[32],Z2[28]) and np.array_equal(Z2[33],Z2[9])
calc('GF3 linked',G2,H2,w2,{(0,(0,0,1)):[E[16,1]-E[4,1]],(1,(0,1,0)):[E[16,0]-E[14,0]]},3,Z2)
# F1: original 9-term fan and exact gluing from chatgpt-fano-f1.md.
def bits(x):return np.array([(x>>i)&1 for i in range(3)])
frames=list(product([1,2,3],[5,6,7])); g=np.array([bits(a) for a,b in frames]); h=np.array([bits(b) for a,b in frames]); _,_,_,L=star_data(g,h,np.ones((1,9),int),2)
# Original script uses insertion order for fans, but canonical RREF is unique.
base=null(np.vstack(list(L.values())),2); assert base.shape==(18,9)
# match first term index 1 and second index 0, quotient in 18-dimensional right space.
Z=np.vstack([np.pad(base,((0,0),(0,9))),np.pad(base,((0,0),(9,0)))])
Q=null([Z[2]+Z[18],Z[3]+Z[19]],2); V=Z@Q%2; assert np.array_equal(V[2:4],V[18:20])
transform=lambda A: (A+A[:,2,None]*np.array([1,1,0]))%2
G=np.vstack([g,transform(g)[1:]]); H=np.vstack([h,transform(h)[1:]])
w=np.zeros((2,17),int); w[0,:9]=1; w[1,1]=1; w[1,9:]=1
Z3=np.vstack([V[:18],V[20:]])
calc('GF2 F1',G,H,w,{},2,Z3)
# Optional: exact entrywise comparison with the original certificate files.
# Give the directory containing the three JSONs as argv[1]. No files are modified.
import sys, json
from pathlib import Path
if len(sys.argv)>1:
    for name,p,g,h,V in [('3x2x15-r74-gf3',3,Gcompact,Hcompact,C),
                         ('3x2x16-r79-gf3',3,G2,H2,Z2),
                         ('3x2x16-r79-gf2',2,G,H,Z3)]:
        data=json.loads((Path(sys.argv[1])/(name+'.json')).read_text())
        ell=len(g); m=V.shape[1]
        assert (data['format_version'],data['n'],data['k'],data['m'],data['rank'],data['ring'])==(1,3,2,m,6*m-ell,f'GF({p})')
        for t,prod in enumerate(data['products'][:ell]):
            assert np.array_equal(np.array(prod['u'],int),np.stack([g[t],h[t]],axis=1))
            assert np.array_equal(np.array(prod['v'],int),V[2*t:2*t+2])
        print(name,'all',ell*(6+2*m),'core input entries equal')

```

## Anhang B – unveränderte Rang-Rohausgabe

**gerechnet (Programm)** — Sterne in der Ausgabe sind 0=A, 1=B, 2=C; Termnummern ab eins. `local` ist dim N_c^0, `aug` ist dim L_c und `sat` ist dim(N∩F_c).

```text

 GF3 compact ell 16 m 15 rkR0,D0,rkPsi0 16 18 30 rkR,D,rkPsi 17 19 32
star (0, (0, 0, 1)) terms 4,5,6,12,13,14 local 2 aug 3 sat 3
star (0, (1, 0, 0)) terms 1,2,3,9,10,11 local 2 aug 2 sat 2
star (0, (1, 0, 2)) terms 7,8,15,16 local 2 aug 2 sat 2
star (1, (0, 1, 0)) terms 1,4,7,9,12,15 local 2 aug 2 sat 2
star (1, (1, 1, 1)) terms 3,6,11,14 local 2 aug 2 sat 2
star (1, (1, 2, 1)) terms 2,5,8,10,13,16 local 2 aug 2 sat 2
star (2, (0, 1, 2)) terms 2,4,10,12 local 2 aug 2 sat 2
star (2, (1, 1, 0)) terms 1,6,8,9,14,16 local 2 aug 2 sat 2
star (2, (1, 2, 2)) terms 3,5,7,11,13,15 local 2 aug 2 sat 2
Dsat 19 (*) 51 51 Dloc test 51 51 P [9, 10, 10] W 29 U 45 QmodW 16
right frame ranks [2]

 GF3 linked ell 17 m 16 rkR0,D0,rkPsi0 16 18 30 rkR,D,rkPsi 18 20 34
star (0, (0, 0, 1)) terms 4,5,6,12,13,14,17 local 2 aug 3 sat 3
star (0, (1, 0, 0)) terms 1,2,3,9,10,11 local 2 aug 2 sat 2
star (0, (1, 0, 2)) terms 7,8,15,16 local 2 aug 2 sat 2
star (1, (0, 1, 0)) terms 1,4,7,9,12,15,17 local 2 aug 3 sat 3
star (1, (1, 1, 1)) terms 3,6,11,14 local 2 aug 2 sat 2
star (1, (1, 2, 1)) terms 2,5,8,10,13,16 local 2 aug 2 sat 2
star (2, (0, 1, 1)) terms 17 local 0 aug 0 sat 0
star (2, (0, 1, 2)) terms 2,4,10,12 local 2 aug 2 sat 2
star (2, (1, 1, 0)) terms 1,6,8,9,14,16 local 2 aug 2 sat 2
star (2, (1, 2, 2)) terms 3,5,7,11,13,15 local 2 aug 2 sat 2
Dsat 20 (*) 54 54 Dloc test 54 54 P [10, 10, 11] W 31 U 48 QmodW 17
right frame ranks [2]

 GF2 F1 ell 17 m 16 rkR0,D0,rkPsi0 18 20 34 rkR,D,rkPsi 18 20 34
star (0, (0, 1, 0)) terms 4,5,6,12,13,14 local 2 aug 2 sat 2
star (0, (1, 0, 0)) terms 1,2,3,10,11 local 2 aug 2 sat 2
star (0, (1, 1, 0)) terms 7,8,9,15,16,17 local 2 aug 2 sat 2
star (1, (0, 0, 1)) terms 11,14,17 local 1 aug 1 sat 1
star (1, (0, 1, 1)) terms 2,5,8,12,15 local 2 aug 2 sat 2
star (1, (1, 0, 1)) terms 1,4,7,10,13,16 local 2 aug 2 sat 2
star (1, (1, 1, 1)) terms 3,6,9 local 1 aug 1 sat 1
star (2, (0, 0, 1)) terms 1,5,9,10,12 local 2 aug 2 sat 2
star (2, (0, 1, 1)) terms 3,7,14,16 local 2 aug 2 sat 2
star (2, (1, 0, 1)) terms 6,8,11,15 local 2 aug 2 sat 2
star (2, (1, 1, 1)) terms 2,4,13,17 local 2 aug 2 sat 2
Dsat 20 (*) 54 54 Dloc test 54 54 P [11, 11, 9] W 31 U 48 QmodW 17
right frame ranks [2]

```
