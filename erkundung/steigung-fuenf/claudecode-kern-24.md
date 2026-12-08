Außerhalb der Stufen, ungeprüft, kein Status.

# Der Blockkern m = 24, ℓ = 25 über F₂ und der Konik-Rahmen

Auftrag: `erkundung/steigung-fuenf/auftrag-claudecode-kern-24.md`. Einzelne Claude-Code-Sitzung, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle.

## Urteil

**hergeleitet (Prosa)** — Der Kern nach Fable §3.1 und §3.2 lässt sich aus jedem der dreißig Sechserkerne über F₂ exakt bauen: B_uC_tA_u = δ_{tu}I₂ für alle 25 Blöcke, die M_u sind modulo W₀ unabhängig, dim W₀ = dim X = 47 und dim F = 72. Über F₂ trägt er keinen Konik-Rahmen. Schon der lineare Zeilentest (ii) scheitert: Die reinen Zeilen spannen nur 82 der nötigen 94 Dimensionen, also scheitern auch die (KR)-Zählung (Σ_y (dim X − dim W_y) = 82 < 94) und der Filter (B) in der ersten Runde. Ein Verfahren der Länge 119 mit diesem Kern gibt es über F₂ demnach nicht. Über F₄ bestehen dagegen beide linearen Tests, die (KR)-Zählung und der Filter (B): Dort entscheidet keiner der Filter, und die Frage bleibt offen.

## 0. Quellen und Abweichungen

**übernommen (Quelle)** — Gelesen: `CLAUDE.md`, `versuche/` (README, V-C1), `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` (ganz), `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.5 und §6.3, `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` §1 und §2, `zeugen.py`, `positivkontrollen.py`, Teile von `span_engine.py`, `erkundung/claudecode-zusammenlegen-ergaenzung.md` §6. Nicht geöffnet: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben. Eingeblendet wurde mir nichts aus diesen Dateien.

**übernommen (Quelle)** — Begriffe aus Fable: Kern (A_t, B_t, C_t)_{t∈Ω}, W₀ = Σ_u A_u sl₂ B_u, M_u = A_uE₁₁B_u, F = W₀ + span{M_u}, S = span{C_t}, X = S^⊥, W_y = span{A_t w_y y B_t}, Konik-Rahmen (i) bis (iii) (§1.4) und (KR) (§1.5). Den iterierten Biorthogonalitätsfilter (B) übernehme ich aus V-C1 und `claudecode-zusammenlegen-ergaenzung.md` §6, mit n = 6m − 2ℓ = 94.

**hergeleitet (Prosa)** — Zwei Abweichungen vom Auftrag:
- `zeugen.py` enthält kein Hopcroft–Kerr-Verfahren, sondern den Sechserkern und den Defekt-eins-Zeugen. Für die Positivkontrolle nehme ich HK m = 4 aus `positivkontrollen.py` (`build_hk4_Z`, über ℤ gebaut und Brent-geprüft) und HK m = 5 aus `verfahren/3x2x5-r25-hk71.json`, wie `positivkontrollen.py` selbst. Beide werden modulo 2 reduziert. Das Skript prüft die Brent-Gleichungen modulo 2 und Δ_A = 0 erneut.
- Die Werkzeuge `span_engine.py` und `zeugen.py` rechnen über Primkörpern und kennen F₄ nicht. Ich habe die Tests deshalb neu geschrieben (F₂ mit Bitmasken, F₄ durch Realifizierung über F₂) und `span_engine.py` nicht benutzt. Den Vergleich mit den Spanntabellen von Antigravity liefert die Positivkontrolle.

**hergeleitet (Prosa)** — Koordinaten der Skripte: Die Spalte x⊗B hat die Einträge x_i B[b][k], die Zeile y⊗C die Einträge y_b C[k][i], das Skalarprodukt ist yᵀBCx. Die Kernspalten sind A_u e_z ⊗ B_u, die Kernzeilen e_z ⊗ C_t. Ein Verfahren mit genau diesem Kern und Δ_A = 0 ist dann gleichwertig zu 94 reinen Spalten c_s = x_s⊗B_s und 94 reinen Zeilen d_s = y_s⊗C_s mit R₀c_s = 0, d_sL₀ = 0 und d_s c_{s′} = δ_{ss′}. Grund: LR = P ist gleichwertig zu (RP⁻¹)L = I für quadratische Matrizen. An den HK-Kontrollen ist diese Paarung bestätigt: Die bekannten Paare sind biorthogonal, Brent gilt modulo 2.

## 1. Konstruktion (Schritt 1)

**hergeleitet (Prosa)** — Fester Kern: Index 0 in `w0_m6_f2.txt`, also der erste der dreißig Kerne in Dateireihenfolge. Rechnung:
- Sechserkern: Blockgleichungen erfüllt, dim W₀ = 11, dim F = 17.
- F^⊥ wird vom einzigen Funktional Φ (6×3, Zeilen k) = [[0,0,0],[0,0,1],[0,1,0],[1,0,0],[1,0,0],[0,0,0]] aufgespannt. Gewählt sind die erste von null verschiedene Zeile k₀ = 1 (0-basiert) und ρ = (0, 0, 1).
- Drehungen: g₁ = g₂ hat ρ als erste Zeile, also ρg⁻¹ = e₁ᵀ; g₃ = g₄ hat ρ als zweite Zeile, also ρg⁻¹ = e₂ᵀ. Die übrigen Zeilen sind Einheitsvektoren in fester lexikographischer Wahl: g₁ = [[0,0,1],[1,0,0],[0,1,0]], g₃ = [[1,0,0],[0,0,1],[0,1,0]].
- Vier Kopien auf den Spaltengruppen 6i … 6i+5 mit (A_u, C_t) ↦ (g_iA_u, C_tg_i⁻¹): Blockgleichungen erfüllt, dim W₀ = 44, dim F = 68.
- Neues Paar: A = [e₁ e₂], B^{(i)} = v_i e_{k₀}ᵀ mit v = (e₁, e₂, e₁, e₂). Dann ist G_i = B^{(i)}Φg_i⁻¹A = E₁₁, E₂₁, E₁₂, E₂₂ (Rang 4), dim T = 4 und T ∩ F = 0, wie in Fable §3.2 angegeben.
- Alle 25 C_t werden neu aus B_uC_tA_u = δ_{tu}I₂ gelöst (100 Gleichungen je t, 72 Unbekannte). Die Lösung ist eindeutig. Neu bestimmt werden müssen sie, weil die alten C_t der Kopien auf T nicht verschwinden. In den Kerndaten unten haben die Blöcke 1, 7, 13 und 19 deshalb Einträge außerhalb ihrer eigenen Spaltengruppe.

**hergeleitet (Prosa)** — Exakte Prüfung am Kern m = 24, ℓ = 25:

| Größe | Wert |
|---|---|
| B_uC_tA_u = δ_{tu}I₂ (625 Blockpaare) | erfüllt |
| M_u unabhängig modulo W₀ | 25 von 25 |
| dim W₀ | 47 |
| dim F = dim(W₀ + span M_u) | 72 = 3m |
| dim S | 25 |
| dim X = dim S^⊥ | 47 = 3m − ℓ |
| W₀ ⊂ X, W₀ = X | ja, gesättigt |

**hergeleitet (Prosa)** — Wahl des Kerns: Mit derselben festen Vorschrift (erste Zeile k₀ ≠ 0 von Φ, g wie oben) gelingt Schritt 1 für alle dreißig Kerne der Datei. Schritt 2 gibt dort dieselben Zeilenzahlen (Rohausgabe, Teil `--all`). Die dim E_x hängen vom Kern ab; Spaltenspann und Zeilenspann tun es nicht. An der Wahl des Kerns liegt das Ergebnis über F₂ also nicht. Andere Drehungen g und andere Anbaupaare (A, B) habe ich nicht untersucht.

**hergeleitet (Prosa)** — Kerndaten aller 25 Blöcke, wie das Skript sie ausgibt:
- A als Spaltenmasken (Bit i = Zeile i, i = 0, 1, 2);
- B als Zeilenmasken (Bit k = Spalte k);
- C (24×3) als drei Spaltenmasken (Bit k = Zeile k).

Damit sind auch die Faktoren γ_t = C_tᵀ des Verfahrens festgelegt.

```
t= 1 A=[4, 2] B=['0x1', '0x2'] C=['0x18000', '0x201a', '0x4005']
t= 2 A=[1, 2] B=['0x1', '0x4'] C=['0x1', '0x4', '0x4']
t= 3 A=[4, 1] B=['0x8', '0x10'] C=['0x10', '0x10', '0xc']
t= 4 A=[4, 7] B=['0x20', '0x12'] C=['0x0', '0x38', '0x24']
t= 5 A=[1, 7] B=['0x20', '0xc'] C=['0x20', '0x20', '0x4']
t= 6 A=[3, 5] B=['0x18', '0x37'] C=['0x0', '0x8', '0x4']
t= 7 A=[4, 2] B=['0x40', '0x80'] C=['0x600000', '0x80680', '0x100140']
t= 8 A=[1, 2] B=['0x40', '0x100'] C=['0x40', '0x100', '0x100']
t= 9 A=[4, 1] B=['0x200', '0x400'] C=['0x400', '0x400', '0x300']
t=10 A=[4, 7] B=['0x800', '0x480'] C=['0x0', '0xe00', '0x900']
t=11 A=[1, 7] B=['0x800', '0x300'] C=['0x800', '0x800', '0x100']
t=12 A=[3, 5] B=['0x600', '0xdc0'] C=['0x0', '0x200', '0x100']
t=13 A=[4, 1] B=['0x1000', '0x2000'] C=['0x1a002', '0x18', '0x5004']
t=14 A=[2, 1] B=['0x1000', '0x4000'] C=['0x4000', '0x1000', '0x4000']
t=15 A=[4, 2] B=['0x8000', '0x10000'] C=['0x10000', '0x10000', '0xc000']
t=16 A=[4, 7] B=['0x20000', '0x12000'] C=['0x38000', '0x0', '0x24000']
t=17 A=[2, 7] B=['0x20000', '0xc000'] C=['0x20000', '0x20000', '0x4000']
t=18 A=[3, 6] B=['0x18000', '0x37000'] C=['0x8000', '0x0', '0x4000']
t=19 A=[4, 1] B=['0x40000', '0x80000'] C=['0x680080', '0x600', '0x140100']
t=20 A=[2, 1] B=['0x40000', '0x100000'] C=['0x100000', '0x40000', '0x100000']
t=21 A=[4, 2] B=['0x200000', '0x400000'] C=['0x400000', '0x400000', '0x300000']
t=22 A=[4, 7] B=['0x800000', '0x480000'] C=['0xe00000', '0x0', '0x900000']
t=23 A=[2, 7] B=['0x800000', '0x300000'] C=['0x800000', '0x800000', '0x100000']
t=24 A=[3, 6] B=['0x600000', '0xdc0000'] C=['0x200000', '0x0', '0x100000']
t=25 A=[1, 2] B=['0x2002', '0x80080'] C=['0x600002', '0x80018', '0x100004']
```

## 2. Lineare Tests (Schritt 2)

**hergeleitet (Prosa)** — Spaltenseite über F₂: E_x = {B ∈ K^{2×24} : BC_tx = 0 für alle t}, also dim E_x = 2(24 − rk[C_tx]_t). Die Werte (rk, dim E_x) für x = 001, 010, 011, 100, 101, 110, 111 sind (16, 16), (17, 14), (17, 14), (17, 14), (17, 14), (15, 18), (19, 10). Der Spann aller reinen Spalten ist 94 = dim ker R₀; alle sind zulässig (col_adm = 94). Bedingung (i) ist als Spannbedingung erfüllt, wie Fable §3.2 vorhersagt.

**hergeleitet (Prosa)** — Zeilenseite: Λ_y : C ↦ (yᵀB_uCA_u)_u (50×72) und F_y = ker Λ_y.

| Körper | y | rk Λ_y | dim F_y | dim W_y | 47 − dim W_y |
|---|---|---|---|---|---|
| F₂, F₄ | 10 | 42 | 30 | 17 | 30 |
| F₂, F₄ | 01 | 46 | 26 | 21 | 26 |
| F₂, F₄ | 11 | 46 | 26 | 21 | 26 |
| F₄ | 1ω | 50 | 22 | 25 | 22 |
| F₄ | 1ω² | 50 | 22 | 25 | 22 |

Die Gleichung dim F_y = dim X − dim W_y aus Fable (1.3) stimmt in allen fünf Zeilen.

**hergeleitet (Prosa)** — Zeilentest (ii):
- Über F₂ spannen die reinen Zeilen ⋃_y y⊗F_y nur **82** Dimensionen statt 94. Zulässig sind 82 (row_adm). Eine zweite Rechnung löst d·L₀ = 0 direkt für jede Form y⊗C, ohne Λ_y; sie gibt dieselben Werte 30, 26, 26 und den Spann 82.
- Über F₄ ist der Zeilenspann 94 und der Spaltenspann 94; dim E_x reicht dort von 10 bis 18 (Liste in der Rohausgabe).

**hergeleitet (Prosa)** — Warum es über F₂ nicht reicht. Für y = 10, 01, 11 sind die Matrizen w_y y = E₂₁, E₁₂, I + E₁₂ + E₂₁. Sie spannen sl₂(F₂), also gilt W₁₀ + W₀₁ + W₁₁ = W₀. Die Rechnung bestätigt dim(W₁₀ + W₀₁ + W₁₁) = 47. Der Zeilentest verlangt Σ_y dim F_y ≥ 2 dim X, also Σ_y dim W_y ≤ dim X. Bei einem gesättigten Kern (W₀ = X) heißt das: Die drei Konikschnitte müssen W₀ direkt zerlegen.
- An HK4 und HK5 über F₂ gilt das mit Gleichheit: 2 + 2 + 4 = 8 = dim X und 3 + 3 + 4 = 10 = dim X.
- Am Kern m = 24 ist Σ dim W_y = 17 + 21 + 21 = 59 > 47.

**hergeleitet (Prosa)** — Der Sechserkern selbst (m = ℓ = 6, dim X = 12, Soll 24) besteht den Zeilentest über F₂ ebenfalls nicht:
- über F₂: Zeilenspann 21, dim W_y = 4, 5, 5, dim F_y = 8, 7, 7;
- über F₄: Zeilenspann 24.

Das gilt für alle dreißig Sechserkerne (Rohausgabe, Teil `--all`). Keiner von ihnen lässt sich also über F₂ zu einem Verfahren der Länge 30 ergänzen. Antigravity hatte für diese Kerne nur den Spaltenspann 24 gemeldet (Tabelle 2.1). Die Werte am Kern m = 24 passen zu 4·(4, 5, 5) + 1 = (17, 21, 21). Diese Zerlegung habe ich nicht getrennt nachgerechnet.

**hergeleitet (Prosa)** — Direkte Summen über F₂: Bei Kopien auf disjunkten Spaltengruppen zerfallen die Bedingungen yᵀB_uCA_u = 0 nach Gruppen. Also zerfallen F_y und X, und für k Kopien des Kerns m = 24 gilt Σ_y dim F_y = 82k < 94k. Damit scheitert die ganze Reihe m = 24k, ℓ = 25k aus Fable §3.2 über F₂ am Zeilentest.

**offen** — Die Kronecker-Form von Λ_y aus Fable (1.6) habe ich nicht berechnet, nur Rang und Kern.

## 3. Rahmen (Schritt 3)

### 3.1 Über F₂: vollständige Entscheidung

**hergeleitet (Prosa)** — (KR)-Zählung: Nach (KR) gilt f_y = dim G_y ≤ dim X − dim W_y = dim F_y und Σ_y f_y = 94. Über F₂ ist Σ_y (47 − dim W_y) = 30 + 26 + 26 = 82 < 94: ein Widerspruch.

**hergeleitet (Prosa)** — Filter (B), erste Runde: Jede reine Spalte müsste von reinen Zeilen vom Rang ≥ 93 annulliert werden. Alle reinen Zeilen zusammen haben aber Rang 82. Also fallen alle 394 233 reinen Spalten (Σ_x (2^{dim E_x} − 1)) in Runde 1 heraus, und in Runde 2 alle Zeilen. Die etwa 2³⁰ + 2·2²⁶ reinen Zeilen musste ich dafür nicht aufzählen.

**hergeleitet (Prosa)** — Ergebnis über F₂: Das ist ohne Filter schon eine vollständige Entscheidung, denn 94 linear unabhängige Zeilen passen nicht in einen Raum der Dimension 82.
- Für diesen Kern gibt es über F₂ keinen Konik-Rahmen, also kein Verfahren der Länge 119 für ⟨3,2,24⟩, dessen Rang-zwei-Terme genau diese 25 Blöcke sind. Δ_A = 0 folgt aus r + ℓ = 144.
- Dasselbe gilt mit denselben Zahlen für die Kerne aus den anderen 29 Sechserkernen und nach §2 für die direkten Summen m = 24k.
- Nach der Abbruchregel ist das das Ergebnis für F₂. Eine Brent-Datei der Länge 119 gibt es nicht.

### 3.2 Über F₄: die Filter entscheiden nicht

**hergeleitet (Prosa)** — (KR)-Zählung über F₄: Die Schranken f_y ≤ 47 − dim W_y sind 26, 30, 26, 22, 22, zusammen 126 ≥ 94. Kein Widerspruch.

**hergeleitet (Prosa)** — (KR) für einen y-Punkt allein gibt nicht mehr als diese Zählung. Begründung:
- κ_y : K²⊗X_x → X_x ist surjektiv, mit X_x = X ∩ (x⊗K^{1×m}). Jedes Element von X_x ist also y-Kontraktion einer reinen Spalte.
- Weil Σ_x X_x = X gilt (Spaltenspann 94), findet man f_y ≤ dim X − dim W_y reine Elemente, die modulo W_y unabhängig sind, und dazu ein Komplement X_y ⊇ W_y.
- Schärfer wird (KR) erst, wenn alle y-Punkte gleichzeitig gelten. Das ist dann die volle Existenzfrage.

**hergeleitet (Prosa)** — Filter (B) über F₄. Eine vollständige Aufzählung ist nicht möglich: Es gibt etwa 4²⁶/3 reine Zeilen je y-Punkt. Ich benutze ein einseitiges Zertifikat:
- Der Filteroperator ist monoton. Eine Menge S reiner Zeilen und Spalten, in der jedes Element das Kriterium schon bezüglich S erfüllt, liegt deshalb im größten Fixpunkt des vollständigen Filters.
- Stichprobe mit festem Seed 20261208: je x-Punkt 6·dim P_x zufällige reine Spalten (1440), je y-Punkt 8·dim R_y zufällige reine Zeilen (1008).
- Die Iteration innerhalb der Stichprobe stabilisiert sich nach zwei Runden bei 1431 Spalten und 1008 Zeilen, mit Spann 94 auf beiden Seiten.

**hergeleitet (Prosa)** — Folgerungen über F₄:
- Der größte Fixpunkt von (B) hat vollen Spann. Filter (B) kann über F₄ keinen Widerspruch liefern.
- Er greift dort fast gar nicht: In Runde 1 fallen 9 von 1440 Spalten und keine Zeile heraus. Die Überlebenden sind also generische Elemente.
- Bei HK5 überleben dagegen nur spezielle Elemente (§4).
- Über F₄ entscheiden die Filter (B) und (KR) die Existenz eines Rahmens nicht.

**offen** — Ob der Kern über F₄ (oder über größeren Körpern) einen Konik-Rahmen trägt, bleibt offen. Dafür bräuchte man die Bedingungen (ii) und (iii) gleichzeitig für alle fünf y-Punkte, etwa als Zerlegung K²⊗X = ⊕_{x,y} V_{xy} mit V_{xy} ⊂ K²⊗X_x und Z_y ⊂ ⊕_{y′≠y} T_{y′}. Dabei ist T_y = ⊕_x V_{xy} und Z_y das Urbild von W_y unter κ_y. Nach der Abbruchregel habe ich keinen Folgelauf begonnen.

## 4. Positivkontrolle

**hergeleitet (Prosa)** — HK m = 4 und m = 5 über F₂, vollständige Aufzählung aller reinen Spalten und Zeilen:

| | HK4 | HK5 |
|---|---|---|
| Terme, ℓ, Δ_A, Brent mod 2, Blockgleichungen | 20, 4, 0, ja, ja | 25, 5, 0, ja, ja |
| dim X, (dim W_y) für y = 10, 01, 11 | 8, (2, 2, 4) | 10, (3, 3, 4) |
| (KR)-Zählung Σ(dim X − dim W_y) | 16 = n | 20 = n |
| reine Spalten / Zeilen | 45 / 141 | 57 / 317 |
| Filter (B): Fixpunkt nach Runde 1 (stabil in Runde 2) | 22 Spalten / 28 Zeilen | 24 / 24 |
| Spann des Fixpunkts | 16 / 16 | 20 / 20 |
| bekannte Paare biorthogonal und überlebend | ja | ja |

**hergeleitet (Prosa)** — (KR) am bekannten HK-Rahmen, je y-Punkt mit den Rang-eins-Termen als Gruppen:
- HK4: f_y = 6, 6, 4; HK5: f_y = 7, 7, 6.
- Jeweils gilt dim G_y = f_y, X_y + G_y = X direkt und W_y ⊂ X_y.
- Die Bedingung gilt also dort, wo ein Rahmen existiert, und zwar mit Gleichheit in der Zählung.

**hergeleitet (Prosa)** — HK m = 5 über F₄:
- Vollständige Aufzählung (345 Spalten und 12 969 Zeilen bis auf Skalare): Der Filter stabilisiert sich nach drei Runden bei 312 Spalten und 5124 Zeilen. Spann 20/20, die 20 bekannten Paare überleben.
- Dasselbe Stichprobenverfahren wie in §3.2 bleibt hier einseitig. Mit 8·dim R_y Zeilen fällt die Stichprobe leer, mit 24·dim R_y erreicht sie 20/20.
- Ein leeres Ergebnis des Stichprobenverfahrens ist also kein Widerspruch. Ein voller Spann wie am Kern m = 24 ist dagegen ein Zertifikat.

## 5. Einordnung

**hergeleitet (Prosa)** — Zu Fable §3.4 und dem Prüfstand in §2 dort:
- Über F₂ scheitert der Kern m = 24, ℓ = 25 schon an der linearen Bedingung (ii), noch vor der Biorthogonalität (iii). Die Ursache ist die Zahl der y-Punkte: Drei Konikschnitte müssten W₀ direkt zerlegen und überlappen um 12 Dimensionen. Das ist der Kleinkörper-Effekt der Zeilenseite, den Fable §1.6 allgemein beschreibt.
- Für den in m linearen Abstand ℓ = 25m/24 der Blockgleichungen heißt das: Über F₂ trägt keiner der so gebauten Kerne einen Rahmen (alle dreißig Ausgangskerne und alle direkten Summen).
- Über F₄ gilt das nicht mehr. Dort lassen die linearen Tests, die (KR)-Zählung und der Filter (B) den Kern durch.
- Ob (ii) und (iii) zusammen die Lücke allgemein in Charakteristik 2 schließen, ist mit dieser Rechnung nicht entschieden.

**offen** — Nicht untersucht:
- die Existenz eines Rahmens über F₄, F₈ und größeren Körpern;
- andere Drehungen g_i und Anbaupaare (A, B);
- die Kronecker-Form von Λ_y;
- ein Kern mit ℓ > m in Charakteristik ≠ 2 (Fable §5.5).

## 6. Aufruf, Laufzeit, Verbrauch

**hergeleitet (Prosa)** — Aufruf aus `erkundung/steigung-fuenf/`, Python 3.13, nur Standardbibliothek:
- `python3 claudecode-kern-24.py 0 --all`: Schritte 1 und 2 für Kern 0, dazu die Kurzform für alle dreißig Kerne. Laufzeit 1,3 s.
- `python3 claudecode-kern-24-schritt3.py`: Positivkontrollen, Schritt 3 über F₂ und F₄. Das Skript baut Kern 0 selbst, Seed 20261208. Laufzeit 18,1 s.
- Hilfsmodule ohne eigenen Aufruf: `claudecode-kern-24_lib.py` (F₂-Algebra, Ein- und Ausgabe, Brent-Prüfung) und `claudecode-kern-24_f4.py` (F₄ durch Realifizierung, lineare Tests über F₄).

**hergeleitet (Prosa)** — Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen. Ein Rechenblock; alle Läufe zusammen, Entwicklungsläufe eingeschlossen, unter fünf Minuten Rechenzeit.

**hergeleitet (Prosa)** — SHA-256 der Skripte:

```
12509a956338ad4957a57616cb91575fbec046d06fd13a2bb9b0828820cd001b  claudecode-kern-24.py
a32df51180eb9e71410e40f3ed9185c2309bf5d42925b6c6db4272654e4da778  claudecode-kern-24-schritt3.py
4e7b1610530bfe35ce729f08b7d43ecdf90ab62f3ff8c2a91b41a5b1d20bfb27  claudecode-kern-24_lib.py
2a95594b0ca79383afd2705c7bb732e8976755bfba521e0302868cfbbe41b30a  claudecode-kern-24_f4.py
```

## 7. Rohausgabe

**hergeleitet (Prosa)** — `python3 claudecode-kern-24.py 0 --all`:

```
Datei erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt: 30 Kerne mit dim W0 = 11; gewaehlt: Index 0
Sechserkern: Blockgleichungen True, dim W0 = 11, dim F = 17
Phi (6x3, Zeilen k) = [[0, 0, 0], [0, 0, 1], [0, 1, 0], [1, 0, 0], [1, 0, 0], [0, 0, 0]]; k0 = 1, rho = [0, 0, 1]
g1 = g2 = [[0, 0, 1], [1, 0, 0], [0, 1, 0]]; g3 = g4 = [[1, 0, 0], [0, 0, 1], [0, 1, 0]]
Vier gedrehte Kopien, m = 24, l = 24: Blockgleichungen True, dim W0 = 44, dim F = 68
G_i = B^(i) Phi_i A: [[[1, 0], [0, 0]], [[0, 0], [1, 0]], [[0, 1], [0, 0]], [[0, 0], [0, 1]]]; Rang der vier G_i: 4
dim T = 4, dim (T cap F) = 0
C_t fuer l = 25 geloest, Loesungsraum je t hat Dimension 0 (0 = eindeutig)
Kern m = 24, l = 25: Blockgleichungen B_u C_t A_u = delta I_2: True; dim W0 = 47; M_u unabhaengig modulo W0: 25 von 25; dim F = 72; dim S = 25; dim X = 47 (3m - l = 47); W0 in X: True; W0 = X: True
Schritt 2: {"E_x": {"001": [16, 16], "010": [17, 14], "011": [17, 14], "100": [17, 14], "101": [17, 14], "110": [15, 18], "111": [19, 10]}, "col_adm": 94, "col_span": 94, "dim_kerL0T": 94, "dim_kerR0": 94, "gram": true, "req": 94, "row_adm": 82, "row_span": 82, "rows": {"01": {"dim_F_y": 26, "dim_W_y": 21, "rank_Lambda_y": 46}, "10": {"dim_F_y": 30, "dim_W_y": 17, "rank_Lambda_y": 42}, "11": {"dim_F_y": 26, "dim_W_y": 21, "rank_Lambda_y": 46}}}
dim(W_01 + W_10 + W_11) = 47, Summe der dim W_y = 59, dim W0 = dim X = 47
Sechserkern selbst (m = l = 6, dim X = 12, Soll n = 24): F_2: Spaltenspann 24, Zeilenspann 21, dim W_y [4, 5, 5], dim F_y [8, 7, 7]; F_4: Spaltenspann 24, Zeilenspann 24, dim W_y [5, 4, 5, 6, 6]
Kerndaten (25 Bloecke): A als Spaltenmasken (Bit i = Zeile i), B als Zeilenmasken hex (Bit k = Spalte k), C als Spaltenmasken hex (Bit k = Zeile k von C, drei Spalten)
  t= 1 A=[4, 2] B=['0x1', '0x2'] C=['0x18000', '0x201a', '0x4005']
  t= 2 A=[1, 2] B=['0x1', '0x4'] C=['0x1', '0x4', '0x4']
  t= 3 A=[4, 1] B=['0x8', '0x10'] C=['0x10', '0x10', '0xc']
  t= 4 A=[4, 7] B=['0x20', '0x12'] C=['0x0', '0x38', '0x24']
  t= 5 A=[1, 7] B=['0x20', '0xc'] C=['0x20', '0x20', '0x4']
  t= 6 A=[3, 5] B=['0x18', '0x37'] C=['0x0', '0x8', '0x4']
  t= 7 A=[4, 2] B=['0x40', '0x80'] C=['0x600000', '0x80680', '0x100140']
  t= 8 A=[1, 2] B=['0x40', '0x100'] C=['0x40', '0x100', '0x100']
  t= 9 A=[4, 1] B=['0x200', '0x400'] C=['0x400', '0x400', '0x300']
  t=10 A=[4, 7] B=['0x800', '0x480'] C=['0x0', '0xe00', '0x900']
  t=11 A=[1, 7] B=['0x800', '0x300'] C=['0x800', '0x800', '0x100']
  t=12 A=[3, 5] B=['0x600', '0xdc0'] C=['0x0', '0x200', '0x100']
  t=13 A=[4, 1] B=['0x1000', '0x2000'] C=['0x1a002', '0x18', '0x5004']
  t=14 A=[2, 1] B=['0x1000', '0x4000'] C=['0x4000', '0x1000', '0x4000']
  t=15 A=[4, 2] B=['0x8000', '0x10000'] C=['0x10000', '0x10000', '0xc000']
  t=16 A=[4, 7] B=['0x20000', '0x12000'] C=['0x38000', '0x0', '0x24000']
  t=17 A=[2, 7] B=['0x20000', '0xc000'] C=['0x20000', '0x20000', '0x4000']
  t=18 A=[3, 6] B=['0x18000', '0x37000'] C=['0x8000', '0x0', '0x4000']
  t=19 A=[4, 1] B=['0x40000', '0x80000'] C=['0x680080', '0x600', '0x140100']
  t=20 A=[2, 1] B=['0x40000', '0x100000'] C=['0x100000', '0x40000', '0x100000']
  t=21 A=[4, 2] B=['0x200000', '0x400000'] C=['0x400000', '0x400000', '0x300000']
  t=22 A=[4, 7] B=['0x800000', '0x480000'] C=['0xe00000', '0x0', '0x900000']
  t=23 A=[2, 7] B=['0x800000', '0x300000'] C=['0x800000', '0x800000', '0x100000']
  t=24 A=[3, 6] B=['0x600000', '0xdc0000'] C=['0x200000', '0x0', '0x100000']
  t=25 A=[1, 2] B=['0x2002', '0x80080'] C=['0x600002', '0x80018', '0x100004']

Alle Kerne (Schritte 1 und 2, Kurzform):
0 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
0 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
1 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
1 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
2 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
2 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
3 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
3 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (18, 12), '011': (18, 12), '111': (20, 8)}
4 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
4 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
5 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
5 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (18, 12), '011': (18, 12), '111': (20, 8)}
6 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
6 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
7 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
7 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
8 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
8 k0 0 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
9 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
9 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (13, 22), '001': (16, 16), '101': (18, 12), '011': (18, 12), '111': (20, 8)}
10 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
10 k0 0 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (19, 10), '001': (16, 16), '101': (19, 10), '011': (19, 10), '111': (15, 18)}
11 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
11 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (16, 16), '101': (20, 8), '011': (20, 8), '111': (16, 16)}
12 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
12 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
13 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
13 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
14 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
14 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
15 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
15 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (19, 10), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
16 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
16 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
17 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
17 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (19, 10), '001': (20, 8), '101': (16, 16), '011': (16, 16), '111': (20, 8)}
18 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
18 k0 0 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
19 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
19 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (13, 22), '001': (16, 16), '101': (18, 12), '011': (18, 12), '111': (20, 8)}
20 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
20 k0 0 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (13, 22), '001': (16, 16), '101': (18, 12), '011': (18, 12), '111': (20, 8)}
21 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
21 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
22 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
22 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (13, 22), '001': (16, 16), '101': (18, 12), '011': (18, 12), '111': (20, 8)}
23 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
23 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (17, 14), '010': (17, 14), '110': (15, 18), '001': (16, 16), '101': (17, 14), '011': (17, 14), '111': (19, 10)}
24 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
24 k0 0 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (19, 10), '001': (16, 16), '101': (19, 10), '011': (19, 10), '111': (15, 18)}
25 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
25 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (16, 16), '101': (20, 8), '011': (20, 8), '111': (16, 16)}
26 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
26 k0 0 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (16, 16), '101': (20, 8), '011': (20, 8), '111': (16, 16)}
27 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
27 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (19, 10), '001': (16, 16), '101': (19, 10), '011': (19, 10), '111': (15, 18)}
28 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
28 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (17, 14), '001': (16, 16), '101': (20, 8), '011': (20, 8), '111': (16, 16)}
29 Sechserkern F_2: Zeilenspann 21 Spaltenspann 24
29 k0 1 col_span 94 row_span 82 col_adm 94 row_adm 82 rows {'10': (42, 30, 17), '01': (46, 26, 21), '11': (46, 26, 21)} E_x {'100': (15, 18), '010': (15, 18), '110': (19, 10), '001': (16, 16), '101': (19, 10), '011': (19, 10), '111': (15, 18)}
Laufzeit: 1.3 s

real	0m1.354s
user	0m1.343s
sys	0m0.008s
```

**hergeleitet (Prosa)** — `python3 claudecode-kern-24-schritt3.py`:

```
=== Positivkontrollen ueber F_2 (vollstaendige Aufzaehlung) ===
HK m = 4 ueber F_2: 20 Terme, l = 4, Delta_A = 0, Brent mod 2: True, Blockgleichungen: True, n = 16
  [HK4 F_2] (KR)-Zaehlung: f_y <= dim X - dim W_y = {(1, 0): 6, (0, 1): 6, (1, 1): 4}; Summe 16, Soll sum f_y = 16: erfuellbar
  [HK4 F_2] (KR) am bekannten Rahmen, y = [1, 0]: f_y = 6, dim G_y = 6, dim X_y = 2, dim(X_y + G_y) = 8 (dim X = 8), W_y in X_y: True (dim W_y = 2) -> True
  [HK4 F_2] (KR) am bekannten Rahmen, y = [0, 1]: f_y = 6, dim G_y = 6, dim X_y = 2, dim(X_y + G_y) = 8 (dim X = 8), W_y in X_y: True (dim W_y = 2) -> True
  [HK4 F_2] (KR) am bekannten Rahmen, y = [1, 1]: f_y = 4, dim G_y = 4, dim X_y = 4, dim(X_y + G_y) = 8 (dim X = 8), W_y in X_y: True (dim W_y = 4) -> True
  [HK4 F_2] alle reinen Spalten: 45, alle reinen Zeilen: 141 (vollstaendige Aufzaehlung)
  [HK4 F_2] Paarungsmatrix 141 Zeilen x 45 Spalten in 0.0 s
  [HK4 F_2] Filterrunde 1: Zeilen 141 -> 28, Spalten 45 -> 22; Spann Spalten 16, Spann Zeilen 16 (Soll 16), Zeit 0.0 s
  [HK4 F_2] Filterrunde 2: Zeilen 28 -> 28, Spalten 22 -> 22; Spann Spalten 16, Spann Zeilen 16 (Soll 16), Zeit 0.0 s
  [HK4 F_2] bekannte 16 Paare biorthogonal: True; alle ueberleben den Filter: True
HK m = 5 ueber F_2: 25 Terme, l = 5, Delta_A = 0, Brent mod 2: True, Blockgleichungen: True, n = 20
  [HK5 F_2] (KR)-Zaehlung: f_y <= dim X - dim W_y = {(1, 0): 7, (0, 1): 7, (1, 1): 6}; Summe 20, Soll sum f_y = 20: erfuellbar
  [HK5 F_2] (KR) am bekannten Rahmen, y = [1, 0]: f_y = 7, dim G_y = 7, dim X_y = 3, dim(X_y + G_y) = 10 (dim X = 10), W_y in X_y: True (dim W_y = 3) -> True
  [HK5 F_2] (KR) am bekannten Rahmen, y = [0, 1]: f_y = 7, dim G_y = 7, dim X_y = 3, dim(X_y + G_y) = 10 (dim X = 10), W_y in X_y: True (dim W_y = 3) -> True
  [HK5 F_2] (KR) am bekannten Rahmen, y = [1, 1]: f_y = 6, dim G_y = 6, dim X_y = 4, dim(X_y + G_y) = 10 (dim X = 10), W_y in X_y: True (dim W_y = 4) -> True
  [HK5 F_2] alle reinen Spalten: 57, alle reinen Zeilen: 317 (vollstaendige Aufzaehlung)
  [HK5 F_2] Paarungsmatrix 317 Zeilen x 57 Spalten in 0.0 s
  [HK5 F_2] Filterrunde 1: Zeilen 317 -> 24, Spalten 57 -> 24; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.0 s
  [HK5 F_2] Filterrunde 2: Zeilen 24 -> 24, Spalten 24 -> 24; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.0 s
  [HK5 F_2] bekannte 20 Paare biorthogonal: True; alle ueberleben den Filter: True
Zwischenzeit 0.0 s

=== Kern m = 24, l = 25 ueber F_2 ===
  [Kern24 F_2] (KR)-Zaehlung: f_y <= dim X - dim W_y = {(1, 0): 30, (0, 1): 26, (1, 1): 26}; Summe 82, Soll sum f_y = 94: WIDERSPRUCH
  [Kern24 F_2] Spann aller reinen Zeilen: 82; jede reine Spalte wird hoechstens von einem Zeilenraum dieser Dimension annulliert, also Rang <= 82 < n - 1 = 93: Filter (B) verwirft in Runde 1 alle 394233 reinen Spalten.
  [Kern24 F_2] Gegenrechnung direkt aus L0: y = [1, 0]: 30 unabhaengige reine Zeilen
  [Kern24 F_2] Gegenrechnung direkt aus L0: y = [0, 1]: 26 unabhaengige reine Zeilen
  [Kern24 F_2] Gegenrechnung direkt aus L0: y = [1, 1]: 26 unabhaengige reine Zeilen
  [Kern24 F_2] Gegenrechnung: Spann 82 (Soll 94)
Zwischenzeit 0.1 s

=== Kern m = 24, l = 25 ueber F_4 (Stichproben-Zertifikat fuer Filter (B)) ===
  [Kern24 F_4] lineare Tests ueber F_4: Spaltenspann 94, Zeilenspann 94, Soll 94; dim F_y: y=01: 26 (dim W_y 21, rk Lambda_y 46), y=10: 30 (dim W_y 17, rk Lambda_y 42), y=11: 26 (dim W_y 21, rk Lambda_y 46), y=12: 22 (dim W_y 25, rk Lambda_y 50), y=13: 22 (dim W_y 25, rk Lambda_y 50)
  [Kern24 F_4] dim P_x = dim E_x (21 Punkte): [10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 10, 14, 14, 14, 14, 16, 18]
  [Kern24 F_4] (KR)-Zaehlung: f_y <= dim X - dim W_y = {'01': 26, '10': 30, '11': 26, '12': 22, '13': 22}; Summe 126, Soll sum f_y = 94: erfuellbar
  [Kern24 F_4] Stichprobe: 1440 reine Spalten (6 x dim P_x je x), 1008 reine Zeilen (8 x dim R_y je y)
  [Kern24 F_4] Paarungsmatrix 1008 Zeilen x 1440 Spalten in 1.9 s
  [Kern24 F_4] Filterrunde 1: Zeilen 1008 -> 1008, Spalten 1440 -> 1431; Spann Spalten 94, Spann Zeilen 94 (Soll 94), Zeit 4.0 s
  [Kern24 F_4] Filterrunde 2: Zeilen 1008 -> 1008, Spalten 1431 -> 1431; Spann Spalten 94, Spann Zeilen 94 (Soll 94), Zeit 6.3 s
  Ergebnis: selbstkonsistente Menge mit Spann Spalten 94, Zeilen 94 (Soll 94)
Zwischenzeit 6.5 s

=== Positivkontrolle HK m = 5 ueber F_4, vollstaendige Aufzaehlung ===
  [HK5 F_4 exakt] alle reinen Spalten bis auf Skalare: 345, alle reinen Zeilen: 12969
  [HK5 F_4 exakt] Paarungsmatrix 12969 Zeilen x 345 Spalten in 4.0 s
  [HK5 F_4 exakt] Filterrunde 1: Zeilen 12969 -> 6802, Spalten 345 -> 312; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 8.1 s
  [HK5 F_4 exakt] Filterrunde 2: Zeilen 6802 -> 5124, Spalten 312 -> 312; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 9.9 s
  [HK5 F_4 exakt] Filterrunde 3: Zeilen 5124 -> 5124, Spalten 312 -> 312; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 11.0 s
  [HK5 F_4 exakt] bekannte 20 Paare (aus F_2) ueberleben: True
  Ergebnis: Fixpunkt mit Spann Spalten 20, Zeilen 20 (Soll 20)
Zwischenzeit 17.4 s

=== HK m = 5 ueber F_4 mit dem Stichprobenverfahren (nur Vergleich, einseitig) ===
  [HK5 F_4 Stichprobe 8] lineare Tests ueber F_4: Spaltenspann 20, Zeilenspann 20, Soll 20; dim F_y: y=01: 7 (dim W_y 3, rk Lambda_y 8), y=10: 7 (dim W_y 3, rk Lambda_y 8), y=11: 6 (dim W_y 4, rk Lambda_y 9), y=12: 5 (dim W_y 5, rk Lambda_y 10), y=13: 5 (dim W_y 5, rk Lambda_y 10)
  [HK5 F_4 Stichprobe 8] dim P_x = dim E_x (21 Punkte): [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, 4]
  [HK5 F_4 Stichprobe 8] (KR)-Zaehlung: f_y <= dim X - dim W_y = {'01': 7, '10': 7, '11': 6, '12': 5, '13': 5}; Summe 30, Soll sum f_y = 20: erfuellbar
  [HK5 F_4 Stichprobe 8] Stichprobe: 288 reine Spalten (6 x dim P_x je x), 240 reine Zeilen (8 x dim R_y je y)
  [HK5 F_4 Stichprobe 8] Paarungsmatrix 240 Zeilen x 288 Spalten in 0.0 s
  [HK5 F_4 Stichprobe 8] Filterrunde 1: Zeilen 240 -> 148, Spalten 288 -> 230; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.1 s
  [HK5 F_4 Stichprobe 8] Filterrunde 2: Zeilen 148 -> 127, Spalten 230 -> 224; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.1 s
  [HK5 F_4 Stichprobe 8] Filterrunde 3: Zeilen 127 -> 126, Spalten 224 -> 166; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.1 s
  [HK5 F_4 Stichprobe 8] Filterrunde 4: Zeilen 126 -> 93, Spalten 166 -> 166; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.1 s
  [HK5 F_4 Stichprobe 8] Filterrunde 5: Zeilen 93 -> 93, Spalten 166 -> 78; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.1 s
  [HK5 F_4 Stichprobe 8] Filterrunde 6: Zeilen 93 -> 9, Spalten 78 -> 78; Spann Spalten 20, Spann Zeilen 9 (Soll 20), Zeit 0.2 s
  [HK5 F_4 Stichprobe 8] Filterrunde 7: Zeilen 9 -> 9, Spalten 78 -> 0; Spann Spalten 0, Spann Zeilen 9 (Soll 20), Zeit 0.2 s
  [HK5 F_4 Stichprobe 8] Filterrunde 8: Zeilen 9 -> 0, Spalten 0 -> 0; Spann Spalten 0, Spann Zeilen 0 (Soll 20), Zeit 0.2 s
  [HK5 F_4 Stichprobe 8] Filterrunde 9: Zeilen 0 -> 0, Spalten 0 -> 0; Spann Spalten 0, Spann Zeilen 0 (Soll 20), Zeit 0.2 s
  Ergebnis (8 x dim R_y): selbstkonsistente Menge mit Spann Spalten 0, Zeilen 0 (Soll 20)
  [HK5 F_4 Stichprobe 24] lineare Tests ueber F_4: Spaltenspann 20, Zeilenspann 20, Soll 20; dim F_y: y=01: 7 (dim W_y 3, rk Lambda_y 8), y=10: 7 (dim W_y 3, rk Lambda_y 8), y=11: 6 (dim W_y 4, rk Lambda_y 9), y=12: 5 (dim W_y 5, rk Lambda_y 10), y=13: 5 (dim W_y 5, rk Lambda_y 10)
  [HK5 F_4 Stichprobe 24] dim P_x = dim E_x (21 Punkte): [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 4, 4, 4]
  [HK5 F_4 Stichprobe 24] (KR)-Zaehlung: f_y <= dim X - dim W_y = {'01': 7, '10': 7, '11': 6, '12': 5, '13': 5}; Summe 30, Soll sum f_y = 20: erfuellbar
  [HK5 F_4 Stichprobe 24] Stichprobe: 288 reine Spalten (6 x dim P_x je x), 720 reine Zeilen (24 x dim R_y je y)
  [HK5 F_4 Stichprobe 24] Paarungsmatrix 720 Zeilen x 288 Spalten in 0.1 s
  [HK5 F_4 Stichprobe 24] Filterrunde 1: Zeilen 720 -> 469, Spalten 288 -> 235; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.3 s
  [HK5 F_4 Stichprobe 24] Filterrunde 2: Zeilen 469 -> 394, Spalten 235 -> 235; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.4 s
  [HK5 F_4 Stichprobe 24] Filterrunde 3: Zeilen 394 -> 394, Spalten 235 -> 232; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.4 s
  [HK5 F_4 Stichprobe 24] Filterrunde 4: Zeilen 394 -> 394, Spalten 232 -> 232; Spann Spalten 20, Spann Zeilen 20 (Soll 20), Zeit 0.5 s
  Ergebnis (24 x dim R_y): selbstkonsistente Menge mit Spann Spalten 20, Zeilen 20 (Soll 20)
Laufzeit: 18.1 s

real	0m18.137s
user	0m18.025s
sys	0m0.028s
```
