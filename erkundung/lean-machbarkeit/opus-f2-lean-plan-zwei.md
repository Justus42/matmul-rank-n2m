Außerhalb der Stufen, ungeprüft, kein Status.

# Lean-Plan für 50, 55, 60 und 65 über den Sechzehner-Weg

- **Auftrag:** `erkundung/lean-machbarkeit/auftrag-opus-f2-lean-plan-zwei.md` (opus-f2-lean-plan-zwei)
- **Autor:** Opus-Sitzung im Auftrag des Begleitchats
- **Lesestand:** `main` bei `635abe2`
- **Gegenstand:** R₂(⟨3,2,m⟩) ≥ 5m für m = 10, 11, 12, 13, also die Werte 50, 55, 60 und 65, über die Induktion nach der kleinsten sparenden Breite. Verglichen wird mit dem alten Plan `erkundung/lean-machbarkeit/opus-f2-lean-plan.md` (#2026, im Folgenden „alter Plan“).
- **Belegarten:**
  - **[H]** hergeleitet, hier von Hand
  - **[N]** nachgerechnet, hier mit einem Programm, `grep` oder `wc` über den Lesestand oder einer Lean-Probe
  - **[Ü]** übernommen, mit Quelle
  - **[V]** vermutet. Alle Sitzungs-, Zeit- und Zeilenschätzungen sind [V], auch wo das nicht eigens dabeisteht.
- Diese Datei enthält kein neues Lean im Repo. Die Kernprobe aus §2.1 lag nur im Scratchpad.
- Abkürzungen: R(j) := R₂(⟨3,2,j⟩), r = 5m − 1, k = 5m − r. (IH_m) heißt R(j) ≥ 5j für 3 ≤ j < m, dazu R(1) = 6 und R(2) = 11 [Ü `opus-sechzehner-schlupf.md` Kopf].

## Kurzantwort

1. **Die Lage im Auftrag stimmt in einem Punkt nicht** [N, H]. „θ ≥ 1 ist für m ≤ 12 leer“ steht so nicht in `opus-sechzehner-theta-karte.md`. Die Karte rechnet nur m = 13, 14, 15. Mit ihrer eigenen Filterfunktion `rows()` (`karte.py`) und ihrer eigenen Regel aus §2.1 Punkt 2 gilt für m = 11 und 12:
   - Die Klasse von E₁₁, (g, h\*, n, d + e) = (0, 0, 4, 1), hat keine Zeile mit d = 0.
   - Die Klasse von C₁₂, (0, 1, 4, 1), hat ebenfalls keine Zeile mit d = 0.
   - **E₁₁ und C₁₂ liegen also ganz in θ ≥ 1**, genau wie 14.7/14.8 und 15.9/15.10 (Einzelheiten in §0).

   Gemeint war vermutlich Schlupf P3: Für m ∈ {10, 11, 12} gibt es kein *straffes Profil mit Defekt*. Das ist eine andere Aussage.
2. **Folge für 60:** C₁₂ bleibt der teure Teil der 60, wie im alten Plan (17–30 Sitzungen). Der Sechzehner-Weg ersetzt dort nur die straffe Seite A₁₂. Die war schon im alten Plan billig (1–2 Sitzungen) und läuft in beiden Plänen gleich: ≥ 9 Stellen und Griesmer bei |Ω| = 13 [H]. Die Theta-Karte streicht von den zehn lokalen Tupeln von C₁₂ (T2) nur (12, 23, 0, 0, 0). Das ist keiner der acht Fälle Nr. 1–8 [N].
3. **Folge für 65:** Hier ändert der Weg die Zusammensetzung.
   - Die straffe Seite bei m = 13 (13.1, 13.2 und der Zweig θ = 0 von 13.3) läuft über ein Programm, dessen Größen alle bekannt sind. Gebraucht werden Fables Aussagen E und F mit Griesmer, Defektarithmetik und die Singleton-Schranke, Lemma B(13) mit 266 T-Listen und 157 472 Knoten, dazu SK und der Basistausch S3.
   - Die Programme `marked.cpp` und `rahmen-audit.cpp` des alten P65-S, deren Größe nie erhoben wurde, braucht es nicht mehr.
   - Die 13.3-Kette mit θ ≥ 1 bleibt fast unverändert. Neu ist der Eingang Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31.
4. **50 und 55 sind fertig** [N]. Im neuen Rahmen werden `ten_rank_ge_50` und `E11DotSchluss.eleven_rank` zu Blättern, angeschlossen über zwei Einzeiler (§3).
5. **Induktionsrahmen** (§3).
   - k ≤ 1 kommt am billigsten aus dem Lean-Satz zur Steigung 44/9 (paket-kopplungspreis). Er gibt R(m) ≥ 5m − 1 für alle m ≤ 17 [N].
   - B-043 `lower_all` (165/34) reicht nur bis m ≤ 13 [N]. B-040 bleibt als zweite Quelle.
   - Das gemeinsame Prädikat `5m ≤ R(m) + m/16` passt zugleich auf 50 und 55 (m/16 = 0), auf 79 (B-043 `rank_16`), 84, 89 und 94 (`rank_m19`). Die Oberschranke `upper_floor16` liefert einen Wächter: Bei m = 16 gibt es keinen Induktionsschritt.
6. **Hopcroft–Kerr** (§4).
   - ⟨2,2,n⟩ ≥ ⌈7n/2⌉ steht nirgends in Lean, weder im Hauptbaum noch unter `erkundung/` [N].
   - Auch R(2) ≥ 11 fehlt; in Lean steht nur ≥ 10 [N, Ü alter Plan R1].
   - Vorschlag: beide als benannte Hypothesen in die 13.3-Pakete (`hHK : 31 ≤ R⟨2,2,9⟩`, `h11 : 11 ≤ R(2)`).
   - Ein optionales Paket formalisiert Shitovs Beweis aus Yang v3 §2. Es liefert beide Eingänge, den zweiten über ⟨3,2,2⟩ ≅ ⟨2,2,3⟩ und ⌈21/2⌉ = 11 [H].
7. **Kernprobe** (§2.1, [N]).
   - Gemessen ist eine Tiefensuche über die 42 Fano-Rahmen mit `decide +kernel` über Bitmasken in `Nat`: 3,2·10⁻⁴ s je Knoten. Das ist etwa 1,6·10⁴-mal langsamer als C.
   - Der Speicher ist der Engpass: 6,4 GB Spitze bei 1,6·10⁵ Knoten in *einem* Satz. Bei 7,3·10⁵ Knoten bricht der Lauf am Speicher ab.
   - Auf mehrere Sätze verteilt bleibt die Spitze gleich.
   - **Regel:** höchstens etwa 10⁵ Knoten je Satz, dann beliebig viele Sätze.
8. **Neue Schätzung** [V]:

   | Wert | neu | alter Plan | Hauptposten |
   |---|---|---|---|
   | 50 | 0 | 0 | steht in Lean |
   | 55 | 0 | 0 | steht in Lean |
   | 60 | 25–45 | 25–45 | C₁₂ 17–30, unverändert |
   | 65 | 31–61, mit Shitov-Paket 34–67 | 30–65 | straffe Seite 13–21 (alt 7–13 plus ungemessene Programme), Weiche und 13.3 mit θ ≥ 1 17–39 |

   **Die Gesamtspanne für 60 und 65 bleibt bei 55–110 (neu 56–106).** Der Gewinn liegt anderswo: Die straffe Seite ist vollständig vermessen. Ihre Bausteine (Typen, Keimpaare, Lemma B) tragen später bei 70 und 75 weiter. Die Risiken sitzen jetzt an zwei benannten Stellen, 13.3 mit π′ = 3 und (1,1,1) (5,5·10⁸, kein Umbau bekannt) und dem Eingang Hopcroft–Kerr.
9. **Größter Hebel vor jeder Lean-Arbeit an C₁₂** [H, Ü Fable §7/§9]: Fables Vermutung (V-h), h\* ≥ 2k für jedes binäre Verfahren. Bewiesen, ließe sie E₁₁, C₁₂, 14.7, 14.8, 15.9 und 15.10 ganz entfallen, also die 17–30 Sitzungen der 60. Ein Prosa-Auftrag dazu ist billiger als ein einziges C₁₂-Lean-Paket.
10. **Fünf sofort startbare, parallele Aufträge** (§6):

    | Auftrag | Inhalt | Sitzungen |
    |---|---|---|
    | L-A | Induktionsrahmen mit Register und Wächtern | 1–2 |
    | L-B | Schutzmodul Fano-Kombinatorik mit Brücke zu A10Dict und Messung der Stückgröße | 1–2 |
    | L-C | Arithmetisches Modul: Defektarithmetik und Singleton für m = 11 bis 15, mit Register | 1 |
    | L-D | A₁₂ (alter Auftrag L2, unverändert) | 1–2 |
    | L-E | SK (alter Auftrag L3, unverändert) | 2–3 |

    Keiner hängt an einer Workflow-Datei. Jeder liefert eine Bauliste im Format von `paket-a9-module.txt` und baut lokal.

---

## §0 Befund: θ ≥ 1 bei m = 11 und 12

**[N]** `rows(m)` aus `erkundung/moonshots/claude/opus-sechzehner-theta-karte/karte.py` mit den dortigen Filtern (Lemma F, K, Q0, d = 0 ⇒ 3n ≤ m, SK), aufgerufen für m = 10, 11, 12. Die Zeilen sind (g, d, e, h\*, n):

| m | Zeilen | Klassen (g, h\*, n, d+e) | Zeile mit d = 0? | Profil |
|---|---|---|---|---|
| 10 | (0,0,0,2,3) | (0,2,3,0) | ja | A₁₀ |
| 11 | (0,0,0,3,3), (0,1,0,0,4) | (0,3,3,0); (0,0,4,1) | ja; **nein** | A₁₁; **E₁₁** |
| 12 | (0,0,0,4,3), (0,1,0,1,4) | (0,4,3,0); (0,1,4,1) | ja; **nein** | A₁₂; **C₁₂** |

Die Zeilen decken sich mit `architecture.json` (Profile A10, A11, E11, 12.1/A12, 12.3/C12) [N].

**[H]** Der Vertreter mit d = 0 der Klasse (0, 0, 4, 1) bei m = 11 wäre (k,g,d,e,h\*,n) = (1,0,0,1,0,4). Er verletzt d = 0 ⇒ 3n ≤ m (12 > 11) und Q0 (6n = 24 > 2m − 1 = 21). Der Vertreter der Klasse (0, 1, 4, 1) bei m = 12 wäre (1,0,0,1,1,4) und verletzt Q0 (24 > 23).

Nach Theta-Karte §2.1, Punkt 2 (eine Klasse ohne zulässige Zeile mit d = 0 enthält nur Spanne mit θ ≥ 1) sind E₁₁ und C₁₂ also ganz θ ≥ 1. Die Herleitung in §2.1 benutzt nur S4 (g = 0 für k = 1, m ≤ 15), Satz I und (H5) und ist nicht an m ≥ 13 gebunden [H, Lesart].

**[N]** Lokale Tupel von C₁₂ aus `architecture.json`, jeweils (k_H, L, u, d_Ω, q):
- acht mit (12, 23) und zwei mit (11, 21);
- T2 streicht nur (12, 23, 0, 0, 0);
- die acht Fälle Nr. 1–8 aus `a10-a12/opus-moonshot-c12.md` haben alle d_Ω = 1 oder u = 2 [Ü Tafel dort], bleiben also stehen.

**Für den Plan heißt das:** Bei m = 12 erledigt der Sechzehner-Weg nur A₁₂. Bei m = 11 erledigt er nur A₁₁, und das steht schon in Lean. E₁₁ und C₁₂ bleiben Fallanalysen der Klasse θ ≥ 1.

---

## §1 Abhängigkeitskarte bis m = 13

### 1.1 Die Werte

| Wert | m | Endsatz | Stand | neuer Weg braucht | Kommentar |
|---|---|---|---|---|---|
| 50 | 10 | `ten_rank_ge_50` (paket-k6-k7/K7Rel.lean:164) | Lean [N] | – | Blatt |
| 55 | 11 | `E11DotSchluss.eleven_rank` (paket-e11-rang-drei/E11DotSchluss.lean:1331) | Lean [N] | – | Blatt; E₁₁ ist θ ≥ 1 (§0) |
| **60** | 12 | – | Prosa und Programme | (IH_12); A₁₂ (straff, punktdirekt nach P2) über ≥ 9 Stellen und Griesmer; C₁₂ ganz (θ ≥ 1) | wie im alten Plan |
| **65** | 13 | – | Prosa und Programme | (IH_13); SK; straff: E, F, Griesmer, Defektarithmetik, Singleton, P4, Lemma B(13); θ-Weiche: S3; 13.3 mit θ ≥ 1: die 13.3-Kette mit HK ⟨2,2,9⟩ ≥ 31 und R(2) = 11 | straffe Seite neu, 13.3 fast wie bisher |

### 1.2 Der Weg bei m = 13 als Baum

Voraussetzung: ein binäres Verfahren der Länge 64 bei m = 13 unter (IH_13). Das ist der Schritt der Induktion. [H, aus den gelesenen Berichten zusammengesetzt]

```
binary_rest_profile_omega (Lean)  →  Profil ∈ {13.1, 13.2, 13.3, 13.5, 13.7}
  13.5, 13.7 (g = 1)  ── SK (2g ≤ d+e) ──────────────────────────── fällt
  13.1, 13.2 (d = 0)  ── rahmenbruecke: g = d = 0 ⇒ straff ─────────┐
  13.3 (d = 1)        ── θ = 0 ── S3 (Basistausch) ⇒ straffe Basis ─┤
                      └─ θ ≥ 1 ── 13.3-Kette (π′ = 1…5, K13; hHK, h11) ── fällt
straff, |Ω| = 14 ◄──────────────────────────────────────────────────┘
  Defektarithmetik m = 13 ⇒ e_tot ≤ 1, drei Farbprofile
  e_tot = 0: C (b ≥ 2), E (≥ 9 Stellen, ≥ 10 außer Keim), Griesmer (b = 2), F (≤ 1 Keim) ⇒ 2|Ω| ≥ 29 ── fällt
  e_tot = 1: Singleton b ≤ δ_c − 2 und b ≥ 2m+1−Σr−e_tot ⇒ nur (10,8,1)(8,8)(7,7), b = 1
             P4 (Einrelationenstruktur) ⇒ Lemma B ⇒ Suche über 266 T-Listen ── fällt
```

- **[N]** Die Defektarithmetik ist die Vorlage `defect_arith` (m = 11) mit m + 1 + r_c ≤ 3w_c, 3e_c + 2w_c ≤ 2r_c und Σ r_c ≤ 2m − 1. Bei m = 13 lässt sie genau drei Tripel mit Defekt übrig, alle mit e_tot = 1: (10,8,1)(7,7)(7,7), (10,8,1)(8,8)(7,7) und (11,9,1)(7,7)(7,7). Bei m = 12 bleibt keines, bei m = 11 nur der bekannte Ausnahmefall (9,7,1)(6,6)(6,6). Die Übertragung der drei Ungleichungen auf m = 13 ist [V] wie im alten Plan §4.3; die Ungleichung Σ r_c ≤ 25 braucht dort R(12) = 60, also (IH_13).
- **[H]** Die Singleton-Schranke b ≤ δ_c − 2 mit δ_c = m + 1 − r_c − e_c (aus (L), Schlupf §6) und b ≥ 2m + 1 − Σ r_c − e_tot schließen die beiden anderen Tripel aus:
  - (10,8,1)(7,7)(7,7): b ≥ 2, aber b ≤ 1;
  - (11,9,1)(7,7)(7,7): b ≥ 1, aber b ≤ 0.

  Das ist P3 bei m = 13 als reine Arithmetik. P1 (die 417 199 Teilräume von F₂⁸) wird bei m = 13 nicht gebraucht, weil die Defektarithmetik e_tot ≤ 1 schon liefert.
- **[H]** Bei m = 12 ist |Ω| = 13. Nach P2 ist ein straffes Verfahren punktdirekt (die Defektarithmetik zeigt es ebenso, [N] oben). Jede Relation hat ≥ 9 Stellen. Griesmer für Länge 13 und Mindestgewicht 9 erlaubt nur Dimension 1 (9 + 5 = 14 > 13), gegen b ≥ 2. Das ist der alte Weg L2 (A₁₂); weder E noch F wird gebraucht.

### 1.3 Bausteine: was in Lean steht, was neu ist

| Baustein | gebraucht bei | Lean-Stand | neu zu tun |
|---|---|---|---|
| R(j) ≥ 5j, j ≤ 9 | E (Siebener), (IH) | `binary_nine_rank_zmod_two`, `binary_length_ge_five_mul (hm9 : m ≤ 9)` (paket-f2-rest), Hauptbaum über jedem Körper für 6, 7, 8 [N] | – |
| R(1) = 6 | (IH), Lemma S bei Restbreite 1 (f₁₂ = 22) | fehlt als Satz [N grep] | klein, Abflachungsrang [V] |
| R(2) = 11 | (IH), f₁₁ = 20; C₁₂ Nr. 1 | fehlt, nur ≥ 10 [N, Ü alter Plan R1] | Hypothese oder Shitov-Paket (§4) |
| k ≤ 1 für m ≤ 17 | Induktionsschritt, (S) mit κ ≤ 1 | `lower_bound_slope_44_9_zmod_two` (paket-kopplungspreis) [N] | Korollar, eine Zeile `omega` [V] |
| Lemma F (s = 0), DIM | alle | paket-lemma-f, generisch [Ü alter Plan, N] | – |
| Rahmenbrücke, Profil | Weiche | `rahmenbruecke`, `binary_rest_profile_omega (hm10 hm15 hr …)` (RBBridge, RBFrame), `indepProducts_of_le`, `tensorRank_attained` [N] | `*_omega_rval` für 12, 13 (alter I1) |
| SK | 13.5, 13.7 fallen; S4 | nur Baustein `koszul_bound` [Ü alter Plan] | alter L3 |
| Lemma S | E, F, 13.3 | `lemmaS`, `s1_of_tight` (K5Restrict), generisch [N] | – |
| (L) | Singleton, E | `six_le_lines` (K7Lines) [N] | – |
| Ω-Relationen, Gruppen, (G), minimale Relation | E, F, Lemma B | `OmegaT`, `frameOf`, `groups`, `GroupCond`, `IsRel`, `IsMinRel` (A10Dict), ≥ 8 Stellen (`eight_le_card_of_minRel`), „8 fällt“ (M11Eight, `EightCore`) [N, Ü alter Plan] | Rahmen*typ*, Gruppenzahl γ, Verschmelzung von Zwillingen |
| C (b ≥ 2k + 2l − e_tot) | punktdirekter Fall | nur bei m = 10: `K7Rel.two_le_finrank_ker_psi` [N] | generisch, oder die Fassung b ≥ 2m + 1 − Σr − e_tot aus Schlupf §6 [V: diese ist billiger] |
| Defektarithmetik | A₁₂, m = 13 | `defect_arith` fest auf m = 11 [Ü alter Plan] | generisch über m (L-C) |
| E (Typen bis 11 Rahmen) | punktdirekt; T-Listen in Lemma B | – | Aufzählung und Semantik (J2, J3) |
| F (Keimpaare) | punktdirekt, m = 13 | – | Aufzählung und Zertifikate (J4) |
| P4, Lemma B, (B1)–(B4) | e_tot = 1, m = 13 | – | lineare Algebra über F₂ und Suche (J6, J7) |
| θ, S3 | 13.3 mit θ = 0 | – | Basistausch (J8) |
| 13.3-Kette | 13.3 mit θ ≥ 1 | – | alter P65-G, P65-π1–5, P65-K |
| HK ⟨2,2,9⟩ ≥ 31 | 13.3, π′ = 4 | fehlt [N] | Hypothese oder Shitov-Paket (§4) |
| Zertifikatskern | F, Lemma B, 13.3 | `detF`, `indepCert`, `indep_of_sig` (E11EndtestDrei) [Ü alter Plan] | alter L6 |

**Nicht gebraucht, anders als im alten Plan** [H]:
- bei 65 B₀ und Bildraum für 13.1 und 13.2 (alter P65-S, I6);
- die Programme AS, OA und RF (`marked.cpp`, `rahmen-audit.cpp`);
- die Ersatzsätze Satz P und E₁₁ innerhalb der 13.3-Kette (Theta-Karte T5).

Unter (IH_13) sind die Ränge 55 und 60 Induktionsvoraussetzungen.

---

## §2 Endliche Prüfungen

### 2.1 Kernprobe

**Aufgabe:** eine Tiefensuche über die 42 Fano-Rahmen. Bei jedem Rahmen gibt es zwei Zweige, nehmen oder weglassen. Die Bedingung (G) wird an jeder Gruppe beim letzten Rahmen geprüft, der sie treffen kann. Am Blatt gelten |F| ≥ 1, (L) ≥ 6, γ ≥ 10 und |F| ≤ MAXS. Gezählt werden Knoten und Treffer. Die Kodierung ist in C und in Lean dieselbe: Bitmasken in `Nat`, Gruppen als 21-Bit-Masken, Geraden als 7-Bit-Maske. [N]

| Lauf | MAXS | Knoten | Treffer | Zeit | Speicherspitze |
|---|---:|---:|---:|---:|---:|
| C, `-O2` | 9 | 36 522 038 | 6 930 | 0,74 s | – |
| C | 10 | 116 849 095 | 57 414 | 2,3 s | – |
| C | 11 | 347 780 649 | 252 882 | 8,0 s | – |
| C | 12 | 964 366 177 | 1 347 549 | 21,3 s | – |
| Lean 4.36 `#eval` | 5 | 162 439 | 0 | 0,5 s (mit Start) | – |
| Lean 4.36 `decide +kernel`, ein Satz | 5 | 162 439 | 0 | 52 s | 6,4 GB |
| Lean, vier gleiche Sätze in einer Datei | 5 | 4 × 162 439 | 0 | 243 s | 6,5 GB |
| Lean, ein Satz | 6 | 727 530 | – | Abbruch nach 150 s am Speicher (16 GB im Container) | > 16 GB |

Die Knotenzahlen für MAXS = 5, 6, 7 kommen aus C (162 439, 727 530, 2 866 620). Lean bestätigt die erste.

**Folgerungen** [H aus N]:
- Der Kern braucht etwa 3,2·10⁻⁴ s je Knoten, C etwa 2·10⁻⁸ s. Der Faktor ist etwa 1,6·10⁴. Das passt zum alten Plan (≈ 10⁵ bei Rangtests, die mehr Arithmetik je Schritt tun).
- Der Speicher wächst je Satz etwa linear (≈ 40 KB je Knoten) und wird zwischen Sätzen freigegeben.
- **Stückregel:** höchstens etwa 10⁵ Knoten oder Elementarschritte je Satz. Dann reichen 7 GB, der kleinste übliche Runner [V], und die Zeit ist etwa 30 s je Satz.
- 10⁶ Schritte sind 10 Sätze und etwa 5 min, 10⁷ sind 100 Sätze und etwa 1 h, 10⁸ sind nicht mehr praktikabel.
- Ob eine andere Kodierung den Speicher je Knoten senkt, zum Beispiel ein `Bool`-Prüfer mit Treibstoff statt struktureller Rekursion über die Liste, habe ich nicht gemessen [V]. L-B misst es (§6).
- `native_decide` bleibt verboten [Ü alter Plan §3.2].

### 2.2 Die Prüfungen mit Größen und Weg

Wege wie im alten Plan §3.2: (a) `decide +kernel` in Stücken, (b) Zertifikat mit Prüfer, (c) Umbau in Prosa. Größen sind [Ü] aus den Berichten, Kernzeiten [H aus N] nach §2.1, die Empfehlung ist [V].

| Prüfung | Bericht | Größe | Kern direkt | Weg |
|---|---|---|---|---|
| **E-Typen** (γ ∈ {9,10,11}) | Fable §5.2 `atome.py` | 3 × 2450 Punkttripel, je ≤ 2¹² Rahmenmengen, also ≤ 3·10⁷ Teilmengen | ohne Reduktion ≈ 2,7 h in ≈ 300 Sätzen; mit Abschneiden nach (G) weniger | (a) je Punkttripel ein Satz; besser mit Bahnreduktion unter GL₃(F₂) × S₃ (Ordnung 1008): Vertreter mit Bahnzeugen als Zertifikat (b), dann nur die Vertreter durchsuchen |
| **Typen bis 11 Rahmen** für die T-Listen | Keimpaare Nr. 1 (Ausschnitt), Defekt §6 | gebraucht: 10.9.1, 11.10.1, 11.10.2, 11.11.1 (keine Typen mit 12 Gruppen) | wie oben, nur die Punktzahlen 3+3+4, 3+4+4, 3+3+5 | wie oben; mit E-Typen in einem Paket |
| **F** (Keimpaare, m = 13) | Fable §6 `keimpaare.py` | 168 Bilder, 473 978 Lagen, 456 Rangtests an ≤ 19 Stellen | ≈ 5·10⁶ Schritte, ≈ 25 min in 168 Sätzen; mit Stabilisator (6 Elemente) ≈ 4 min | (a) je Bild ein Satz für die Vollständigkeit; (b) je Rangtest ein Abhängigkeitszertifikat (Stellenmenge, Klassensumme im Endpunktspann) |
| **Lemma B(13)** | Defekt §6 | 266 T-Listen, 2 408 448 T-Belegungen, 49 152 nach T-Test, 157 472 Suchknoten | ≈ 2,6·10⁶ Schritte, ≈ 15 min in 266 Sätzen | (a), je T-Liste ein Satz |
| T-Listen selbst | Defekt §6 | 220 + 22 + 22 + 2 | klein | (a), aus den vier Typen erzeugt; dazu ein Satz, dass jedes T eine dieser Listen trägt (semantische Brücke) |
| Lemma B(14), Lemma B(15) | Defekt §6 | 2,7·10⁷ bzw. 2·10⁸ Belegungen | etwa 2,4 h bzw. 18 h | nicht für 65; für 75 nur nach Handbeweis „(B2) verhindert sechs Defektpunkte“ (Defekt §10, §12) |
| Keimpaare m = 14, 15 | Keimpaare | 823 Typen, 762 321 Rahmenmengen, 2 358 Lagen, 351 Zertifikate ≤ 14 Stellen | Vollständigkeit der Typenliste ist der teure Teil: naive Rahmensuche bis 12 Rahmen ≈ 10⁹ Knoten [N, §2.1] | nicht für 65; für 70/75 nur mit Bahnreduktion |
| 13.3, π′ = 4 | `chatgpt-13-3-pi-vier.md` | 3 955 Signaturen [Ü alter Plan] | ja | (a) oder (b) |
| 13.3, π′ = 1 | Kette | 2,4·10⁶ Rahmenmultimengen [Ü alter Plan] | 10³ s bis 4·10⁴ s, je nachdem ob ein Versuch ein Schritt oder ein Rangtest ist; grenzwertig | Bahnreduktion, dann (b) |
| 13.3, π′ = 3, (1,1,1) | Kette | 5,5·10⁸ Formen [Ü alter Plan] | nein | (c), kein Umbau bekannt (Risiko R4) |
| K13 | Kette | 262 143 Formen [Ü alter Plan] | ≈ 1,2 h nach altem Maß, in 4–8 Teilen | (a) mit Bitmasken |

**Im alten Plan, aber für den neuen Weg nicht mehr gebraucht:**
- Für 65: `marked.cpp` und `rahmen-audit.cpp`; ihre Größe war nie erhoben.
- Für 60 bleiben die C₁₂-Programme unverändert (alter Plan §3.3: Nr. 1 1,7·10⁶ Versuche, Nr. 4 1,09·10⁸ und andere).

### 2.3 Schutz nach Dots Jordan-Pilot

Dots §4 (`chatgpt-f2-jordan-pilot.md`) empfiehlt drei Schutzmaßnahmen. Hier sind sie auf die neuen Prüfungen übertragen [H, Ü Dot §4]:

1. **Definitorisches Schutzmodul (Paket J0, Auftrag L-B).** Die Definitionen von Rahmen, Gruppe, (G), (L), γ, Typ, Verschmelzung und universellem rechtem Raum werden *zuerst* eingefroren, in einem eigenen Modul, mit Brückensätzen zu den vorhandenen Begriffen aus A10Dict (`frameOf`, `groups`, `GroupCond`). Dazu kommen **Wächter**, also Sätze, die eine Hypothesenlöschung sichtbar machen:
   - Der Siebener (7 Rahmen, 3 + 3 + 3) erfüllt (G) und (L), hat aber γ = 9. Ein Prüfer, der (G) oder (L) nicht prüft, ließe auch 3 + 3 + 3-Typen mit 6 Rahmen durch. Dazu kommt ein Satz, dass es solche nicht gibt.
   - Der Keim (10.9.1) erfüllt alles. Das ist die Positivkontrolle.
   - Die vier Sparblöcke (zwei 79er, 84er, 89er) liefern Lagen, die alle endlichen Tests von F bestehen (Keimpaare Nr. 7). In Lean: `finiteTests lage79 = true`. Damit ist gezeigt, dass die Schranke m ≤ 15 im Satz nicht weggelassen werden kann. Das ist das Gegenstück zu Dots „Brent-Gegenbeispielen gegen Hypothesenlöschung“.
2. **Gemeinsames arithmetisches Modul mit Register (L-C).**
   - Die Defektarithmetik und die Singleton-Schranke werden *einmal* generisch über m bewiesen. Für m = 11, …, 15 steht die *exakte* Liste der Tripel als Satz, das Register.
   - Der bekannte Ausnahmefall bei m = 11 ((9,7,1)(6,6)(6,6)) muss im Register erscheinen. Das ist die Mutantenprobe: Eine zu starke Fassung würde ihn verlieren.
   - Für m = 13, 14, 15 muss das Register mit der Tafel P3 übereinstimmen (ein, ein, fünf Profil(e)).
3. **Semantisches Brückenlemma vor jedem Rechenzertifikat.** Vor jedem `decide`-Block steht ein Satz, der die Rechenaussage mit der mathematischen verbindet. „Der Prüfer gibt `true`“ allein zählt nicht.
   - Bei F: „universeller Test schlägt fehl ⇒ Klassen modulo V₀ abhängig ⇒ Widerspruch zu (T2)“.
   - Bei Lemma B: „jedes straffe Verfahren im Profil liefert (T, Belegung, S₁) mit (B1)–(B4)“.
   - Bei den Typen: „jede minimale Relation hat einen Typ aus der Liste“.

   Zu jedem Zertifikatsblock gehört außerdem eine **Mutante**, also ein bewusst gelockerter Filter, die *nicht* leer ausgeht: eine Lage oder Belegung, die der gelockerte Prüfer durchlässt. Vorbild sind die Gegenproben der Berichte, Keimpaare Nr. 8 und Defekt Nr. 8: Sechs bzw. fünf verfälschte Läufe meldeten dort weiter „kein Fall“.
4. **Einfrieren und getrennter Prüfer** [Ü Dot §4].
   - Definitionen (J0) und Endsatzaussagen (J1) werden vor den Rechenpaketen gemergt.
   - Spätere Pakete importieren sie und ändern sie nicht.
   - Ein Prüfer, der nicht am Bau beteiligt war, testet die Definitionen mit eigenen kleinen Gegenmodellen. Das ist kein Teil dieses Plans, aber er braucht J0 als festen Gegenstand.

---

## §3 Der Induktionsrahmen

### 3.1 Form

Statt „kleinste sparende Breite m₀“ mit `Nat.find` nimmt man starke Induktion über m. Beides ist gleichwertig [H]: m₀ ist die erste Breite, an der der Induktionsschritt gebraucht wird. Skizze, Namen [V]; die Aussagen sind [H]:

```lean
namespace F2Induction
open YangBounds

/-- Sixteen-bound predicate: at most `m / 16` products saved at width `m`. -/
def S16 (m : ℕ) : Prop := 5 * m ≤ tensorRank (ZMod 2) 3 2 m + m / 16

/-- No saving at width `m` (equals `S16 m` for `m ≤ 15`). -/
def NoSaving (m : ℕ) : Prop := 5 * m ≤ tensorRank (ZMod 2) 3 2 m

/-- Induction hypothesis at width `m`, as in the reports: widths `3 ≤ j < m`, plus 6 and 11. -/
structure IH (m : ℕ) : Prop where
  low : ∀ j, 3 ≤ j → j < m → NoSaving j
  one : 6 ≤ tensorRank (ZMod 2) 3 2 1
  two : 11 ≤ tensorRank (ZMod 2) 3 2 2

/-- The step at width `m`: no algorithm of length `5m - 1` under `IH m`. -/
def Step (m : ℕ) : Prop :=
  IH m → BilinearAlgorithm (ZMod 2) 3 2 m (5 * m - 1) → False

/-- k ≤ 1 for m ≤ 17, from the 44/9 slope (paket-kopplungspreis). -/
theorem saving_le_one {m : ℕ} (hm : m ≤ 17) : 5 * m ≤ tensorRank (ZMod 2) 3 2 m + 1

/-- Strong induction: steps for 10 ≤ m ≤ M give no saving up to M. -/
theorem no_saving_upto {M : ℕ} (hM : M ≤ 17)
    (h1 : 6 ≤ tensorRank (ZMod 2) 3 2 1) (h2 : 11 ≤ tensorRank (ZMod 2) 3 2 2)
    (hstep : ∀ m, 10 ≤ m → m ≤ M → Step m) : ∀ m, 3 ≤ m → m ≤ M → NoSaving m

/-- Leaves from the existing packages. -/
theorem step_ten : Step 10      -- from `ten_rank_ge_50`
theorem step_eleven : Step 11   -- from `E11DotSchluss.eleven_rank`

/-- Register of the known values as instances of `S16`. -/
theorem s16_ten : S16 10        -- 50
theorem s16_eleven : S16 11     -- 55
theorem s16_seventeen : S16 17  -- `binary_seventeen_rank_zmod_two` (84)
theorem s16_eighteen : S16 18   -- `binary_eighteen_rank_zmod_two` (89)
theorem s16_nineteen : S16 19   -- `rank_m19` (94)

/-- Guard: the step cannot hold at 16 (B-043 `upper_floor16` gives R(16) ≤ 79). -/
theorem not_noSaving_sixteen : ¬ NoSaving 16
end F2Induction
```

- **[H] Beweis von `no_saving_upto`:**
  - Für m ≤ 9 greift `binary_length_ge_five_mul` mit `tensorRank_attained`.
  - Für 10 ≤ m ≤ M nimmt man das Gegenteil an, R(m) ≤ 5m − 1. Mit `saving_le_one` ist R(m) = 5m − 1.
  - `tensorRank_attained` gibt ein Verfahren der Länge 5m − 1. Die Hypothesen von `IH m` liefert die Induktion, `Step m` den Widerspruch.
- **[H] Die Blätter** `step_ten` und `step_eleven` sind Einzeiler: Ein Verfahren der Länge 49 bzw. 54 gibt R ≤ 49 bzw. 54, gegen 50 bzw. 55. Den Satz „Verfahren der Länge r ⇒ tensorRank ≤ r“ habe ich nicht nachgeschlagen; er steht sicher in YangBounds (`tensorRank` ist ein Infimum über Verfahren) [V für den Namen].
- **[N] Zu k ≤ 1:**
  - `lower_bound_slope_44_9_zmod_two` gibt 44m ≤ 9R, das ist R ≥ ⌈44m/9⌉. Bei m = 17 ergibt das 84 = 5·17 − 1, bei m = 18 schon 88 < 89 [N, Python].
  - B-043 `lower_all` (165m ≤ 34R) gibt bei m = 14 nur 68 = 5·14 − 2. B-043 reicht also nur bis m ≤ 13 [N].
  - B-040 `yang_plus_one_from_twelve` gibt 59, 64, 69, 74 für m = 12 bis 15 [Ü, N].
  - Das ist **ein Unterschied zum Auftrag**: Der Auftrag nennt B-040/B-043. Für m ≤ 13 reichen beide, aber der Hauptbaum spricht über `MatMulRank.tensorRank`, und die Brücke `tensorRank_eq_yangBounds` kostet einen Schritt. Die 44/9 liegt schon über `YangBounds.tensorRank (ZMod 2)` vor [N].
- **[H] Wie 55 und 94 anschließen:**
  - 55 geht als Blatt in die Induktion ein (`step_eleven`) und zugleich als Register-Eintrag.
  - 94 liegt bei m = 19 außerhalb des Induktionsbereichs. Dort wird gespart (R(19) = 94 < 95). 94 schließt als `S16 19` an dasselbe Prädikat an, ebenso 84 und 89.
  - Bei m = 16 ist `S16 16` ⇔ R(16) ≥ 79. Das gibt der Hauptbaum über jedem Körper (B-043 `rank_16`), mit der Brücke `tensorRank_eq_yangBounds` [N, Signatur gelesen].
  - So steht die ganze Folge 50, 55, (60, 65, 70, 75 offen), 79, 84, 89, 94 unter einem Namen. Ein späterer Satz „S16 m für alle m“ hätte die Gestalt der Sechzehner-Vermutung. Das ist nur eine Formulierung, keine Aussage.
- **[H] Wächter** `not_noSaving_sixteen`: Er zeigt, dass `no_saving_upto` mit M ≥ 16 falsch wäre. Eine Fassung des Rahmens ohne die Schranke `hM` kann also nicht bewiesen werden, auch nicht versehentlich über einen falschen Schritt.

### 3.2 Wie die Schritte aussehen

- `Step 12 := twelve_step (h : IH 12) alg`: über `binary_rest_profile_omega` (A₁₂ oder C₁₂). Danach folgt A₁₂ (L-D) bzw. der C₁₂-Zusammenbau. Rangwerte gehen nur als Hypothesen aus `IH 12` ein [H, wie im alten Plan §4.2].
- `Step 13 := thirteen_step (h : IH 13) (hHK : 31 ≤ tensorRank (ZMod 2) 2 2 9) alg`: Baum aus §1.2. Der Endsatz für 65 trägt dann `hHK` als Voraussetzung, bis J9 sie liefert (§4).
- `IH` enthält R(2) ≥ 11 als Feld. Solange J9 fehlt, tragen *alle* Endsätze ab 60 diese Hypothese. Für 60 braucht nur C₁₂ Nr. 1 sie [Ü alter Plan R1]. Sonst geht sie nur über Lemma S bei Restbreite 2 ein (f₁₁ = 20), und das nur in der 13.3-Kette [Ü Theta-Karte §3.1]. Will man 60 ohne Hypothese, trennt man `IH` in einen Teil mit und einen ohne `two` [H].

---

## §4 Hopcroft–Kerr ⟨2,2,9⟩ ≥ 31

- **In Lean:** nein. [N]
  - `grep` über `lean/` und `erkundung/char2-allgemein/lean/` findet keine untere Schranke für `tensorRank … 2 2 n`.
  - `lean/YangBounds/PappusHopcroftKerr.lean` enthält nur die Oberschranke für ⟨3,2,m⟩ (das Hopcroft–Kerr-Verfahren als Konstruktion).
- **Im Repo als Text:**
  - Hopcroft–Kerr 1971, Satz 4 und 5: ⟨2,2,n⟩ braucht ⌈7n/2⌉ Multiplikationen in der nichtkommutativen Klasse, bewiesen über GF(2). Die Gleichsetzung mit dem bilinearen Rang über GF(2) ist Lesart des Berichts [Ü `palomar/nacharbeit/n-05-bericht.md` §5.1–5.2]. Für n = 9 gibt das 32 ≥ 31.
  - Shitov 2026 über jedem Körper, R(⟨2,2,m⟩) ≥ 7m/2. Yang v3 §2 gibt den Beweis vollständig wieder [Ü `lit/QUELLEN.md` Zeile Shitov26 und A-06].
- **Was die 13.3-Kette braucht** [Ü Theta-Karte §3.2]:
  - Nur ⟨2,2,9⟩ ≥ 31, in `chatgpt-13-3-pi-vier.md` §2, Fall h = 4.
  - Aus (IH_13) folgt nur ≥ 27.
  - Die 46 für ⟨2,2,13⟩ trägt nach der Theta-Karte nicht [V dort].
- **Vorschlag** [H]:
  1. **Sofort:** benannte Hypothese `hHK : 31 ≤ tensorRank (ZMod 2) 2 2 9` im Satz zu π′ = 4 und im Endsatz für 65. Kein Axiom, keine Lücke im Sinn der Regeln; der Endsatz ist dann bedingt.
  2. **Optional J9 (3–6 Sitzungen [V]):** Shitovs Satz `7 * n ≤ 2 * tensorRank K 2 2 n` nach Yang v3 §2, für ZMod 2 oder jeden Körper. Daraus folgt `hHK` (n = 9: 63 ≤ 2R ⇒ R ≥ 32).
     - Zusammen mit einem Transpositionslemma ⟨3,2,2⟩ ≅ ⟨2,2,3⟩ (n = 3: 21 ≤ 2R ⇒ R ≥ 11) folgt auch `h11`.
     - Vorbild für das Transpositionslemma: `lean/YangBounds/Transponiert444.lean`; ob es generisch ist, habe ich nicht gelesen [V].
     - Das schließt zugleich Risiko R1 des alten Plans.
  3. Die Lesart „HK über GF(2) = bilinearer Rang über F₂“ (Theta-Karte §3.4 Punkt 2) braucht dann keine eigene Prüfung mehr. Das Lean-Paket ersetzt sie.

---

## §5 Arbeitspakete

### 5.1 Pakete

Umfang je Paket 1–3 Sitzungen, Sitzungszahlen [V]. „Alt“ heißt: Paket aus dem alten Plan §4.1, unverändert übernommen.

**Gemeinsam (Rahmen und Schutz)**

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| J0 | Schutzmodul Fano: Definitionen, Brücke zu A10Dict, Wächter, Stückmessung (§2.3 Punkt 1) | – | 1–2 |
| J1 | Induktionsrahmen und Register (§3) | – | 1–2 |
| J1′ | Arithmetisches Modul: Defektarithmetik und Singleton, Register m = 11…15 (§2.3 Punkt 2) | – | 1 |
| I1 (alt) | Hülle `NoProfileAB`, `*_omega_rval` für 12, 13 | – | 1–2 |
| I2 (alt) | SK | – | 2–3 |
| I5 (alt) | Zertifikatskern | – | 1–2 |
| J9 (optional) | Shitov ⟨2,2,n⟩ und Transposition (§4) | – | 3–6 |

**Wert 60** (wie im alten Plan, nur A₁₂ in die neue Hülle gestellt)

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| P60-A (alt L2) | A₁₂ | J1′ (Defektarithmetik m = 12) oder eigene Fassung | 1–2 |
| I3, I4a–c (alt) | (G3), Parametrisierung der e11-Module | – | 7–11 |
| P60-C0 … C6 (alt) | C₁₂, sechs Fälle nach (G3) | I1, I3, I4, I5 | 17–30 |
| P60-Z | `twelve_step`, dann `no_saving_upto 12` | J1, alle P60 | 1 |

**Wert 65, straffe Seite** (neu)

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| J2 | Typen bis 11 Rahmen: Aufzählung über Punktmengen mit Bahnzeugen. Endsätze: γ = 9 mit (G), (L) ⇒ Siebener; γ ≥ 10 mit (G), (L), max(9, γ − 1) ≤ \|F\| ≤ 11 ⇒ einer der Typen 10.9.1, 11.10.1, 11.10.2, 11.11.1 | J0 | 2–3 |
| J3 | E semantisch: Verschmelzung, (S) für die ganze Relation mit κ ≤ 1, Siebener fällt, \|T\*\| ≥ γ − 1, ≥ 9 Stellen, ≥ 10 außer Keim | J0, J2, `lemmaS` | 2–3 |
| J4 | F und Griesmer bei m = 13: 168 Bilder in Sätzen, 456 Zertifikate, Brücke „universeller Test ⇒ (T2) verletzt“ | J0, J3, I5 | 2–3 |
| J5 | straff bei m = 13: C (b ≥ 2m + 1 − Σr − e_tot), Fall e_tot = 0 schließen | J1′, J3, J4 | 1–2 |
| J6 | P4 und Lemma B: Einrelationenstruktur, Raum B, (B1)–(B4) | J0, J1′ | 2–3 |
| J7 | Lemma B(13): T-Listen, Suche in 266 Sätzen, Brücke | J2, J6 | 1–2 |

**Wert 65, Weiche und 13.3**

| Paket | Inhalt | braucht | Sitzungen |
|---|---|---|---|
| J8 | θ und S3 (Basistausch): θ = g = 0 ⇒ straffe Basis derselben Länge | I1 | 2–3 |
| P65-G′ | 13.3-Gerüst für θ ≥ 1: Lemma S mit f₁ ≤ 1, Tupelliste nach T2 | I1, I3, J1 | 2–4 |
| P65-π1 … π5 (alt) | die π′-Fälle; π′ = 4 mit `hHK`; π′ = 3 mit q_Ω = 0 entfällt nach T2 [Ü Theta-Karte §2.3] | P65-G′, I5 | 11–28 |
| P65-K (alt) | K13 | I5 | 2–4 |
| P65-Z | `thirteen_step`, dann `no_saving_upto 13` | alle | 1 |

### 5.2 Abhängigkeiten und Parallelität

```
J0 ─┬─ J2 ─ J3 ─┬─ J4 ─┐
    │           ├──────┼─ J5 ─┐
    └─ J6 ─────┴─ J7 ─┘      │
J1′ ─┬──────────── J5, J6     ├─ P65-Z
     └─ P60-A ─┐              │
I1 ─┬─ J8 ─────┼──────────────┤
    ├─ P65-G′ ─┴─ π1…π5, K ───┤
I3, I4, I5 ─ C₁₂ ─ P60-Z ─────┤
I2 (SK) ──────────────────────┤
J1 ─────── P60-Z, P65-Z ──────┘
J9 (optional) ── ersetzt hHK, h11
```

- **Hypothesenform** wie im alten Plan §4.2: Jeder Fall nimmt seine Ränge als Hypothesen, hier gebündelt als `IH m`. Kein Fallpaket importiert ein Endsatzpaket. Erst P60-Z und P65-Z setzen ein.
- **Sofort parallel startbar:** J0, J1, J1′, P60-A, I2. Das sind die Aufträge L-A bis L-E in §6. Dazu passen die alten I1, I3, I4a und I5.
- **Kritischer Pfad 65, straffe Seite:** J0 → J2 → J3 → J4 → J5, etwa 8–13 Sitzungen nacheinander. Die 13.3-Pakete laufen daneben; ihr Pfad P65-G′ → π′ = 1 und 3 ist länger, solange der Umbau für π′ = 3 fehlt [V].
- **Wand-Zeit** [V]: Mit vier Strängen liegen 60 und 65 zusammen weiter bei 15–25 Runden, wie im alten Plan. Die 65 ist nicht früher fertig als die 60, denn `thirteen_step` braucht die 60 nicht als Lean-Satz. P65-Z braucht aber `no_saving_upto 12`, also P60-Z.

### 5.3 Neue Schätzung je Wert

| Wert | neu [V] | alt [Ü #2026] | Annahmen und Unterschied |
|---|---|---|---|
| 50 | 0 | 0 | Blatt |
| 55 | 0 | 0 | Blatt |
| 60 | 25–45 | 25–45 | unverändert: C₁₂ 17–30 und Infrastruktur 7–13. A₁₂ 1–2 in beiden. J1 ersetzt einen Teil von I1. |
| 65 | 31–61 (mit J9: 34–67) | 30–65 | straffe Seite 13–21 (J0, J2–J7, SK) statt 7–13 (P65-S, I6, SK); dafür keine ungemessenen Programme mehr. Weiche J8 und Gerüst P65-G′ 4–7 statt P65-G 3–5. 13.3 mit θ ≥ 1: 13–32 statt 14–34. Zusammenbau 1. |
| 60 + 65 | 56–106 | 55–110 | |

**Einordnung** [H, V]:
- Der Sechzehner-Weg macht 60 und 65 in Lean nicht billiger. Die Erwartung im Auftrag hing an der Prämisse aus §0.
- Er macht die 65 **planbarer**. Jede endliche Prüfung der straffen Seite hat eine bekannte Größe unter 10⁷ Schritten (§2.2), und der Rest hängt an zwei benannten Stellen (π′ = 3, `hHK`).
- Die neuen Pakete J0 und J2–J7 sind bei 70 und 75 wieder verwendbar:
  - J2 wird zur Typenliste bis 14 Rahmen erweitert;
  - J4 wird zu den Keimpaaren mit 2 358 Lagen;
  - J7 wird Lemma B(14).

  Die Pakete P65-S und I6 des alten Plans waren an m = 13 gebunden.

### 5.4 Risiken

- **R1 (verändert):** R(2) ≥ 11. Jetzt ist es ein Feld von `IH` und Hypothese aller Endsätze ab 60; J9 behebt das. [H]
- **R4 (unverändert):** 13.3 mit π′ = 3, (1,1,1), 5,5·10⁸ Formen, kein Umbau bekannt. Ohne Umbau ist die 65 in Lean nicht planbar. [Ü alter Plan]
- **R5 (neu): Speicher je Satz.** §2.1 zeigt etwa 40 KB je Knoten. Liegen F oder Lemma B je Bild bzw. T-Liste deutlich über 10⁵ Schritten (Lemma B: im Mittel ≈ 10⁴ je Liste, aber ungleich verteilt), müssen die Sätze feiner geteilt werden. Das ist harmlos, aber es kostet Planung. L-B misst es vorab. [H aus N]
- **R6 (neu): Bahnreduktion.** Ohne den Symmetriesatz (Invarianz von (G), (L), γ unter GL₃(F₂) × S₃ und Bahnzeugen) liegt J2 bei ≈ 3·10⁷ Schritten (≈ 300 Sätze, ≈ 3 h Bau). Das ist machbar, aber für jeden Lauf teuer. Der Symmetriesatz selbst ist endlich: 1 008 Gruppenelemente auf 42 Rahmen und 7 Geraden. [H, V für die Zeit]
- **R7 (neu): Übertragung der Defektarithmetik auf m = 13.** Die drei Ungleichungen sind bei m = 13 [V] (§1.2). Schlägt eine fehl, braucht J5 statt der Arithmetik P2 mit P1 (417 199 Teilräume, ≈ 2 h in Stücken). [H aus N]

---

## §6 Erste Aufträge

Die Aufträge L-A bis L-E starten sofort und parallel. Keiner braucht das Ergebnis eines anderen. Wo Namen zusammenkommen, verbindet sie später ein Zusammenbaupaket. Die Namen tragen den Präfix L-, damit sie nicht mit L1–L7 des alten Plans verwechselt werden; L-D und L-E *sind* die alten L2 und L3.

**Gemeinsame Regeln für alle fünf** [Ü alter Plan §5, ergänzt]:
- Jeder Auftrag liefert genau eine Lean-Datei in einem neuen Paketordner unter `erkundung/char2-allgemein/lean/` und einen Bericht `bericht.md` im selben Ordner.
- `sorry`, `admit`, `native_decide` und neue Axiome sind verboten. Am Ende steht `#print axioms` für jeden Endsatz; erlaubt sind nur propext, Classical.choice und Quot.sound.
- Bestehende Dateien werden nicht geändert. Die Datei importiert nur Mathlib und die genannten Pakete.
- **Unabhängig von Workflow-Dateien:**
  - Der Bericht enthält eine Bauliste im Format von `erkundung/steigung-150-31/lean/paket-a9-module.txt`: je Zeile ein Quellpfad unter `erkundung/`, in Bauordnung, die Abhängigkeiten zuerst.
  - Der Auftrag baut lokal wie `.github/workflows/erkundung-pakete.yml`: Dateien der Bauliste nach `lean/YangBounds/` des eigenen Arbeitsbaums kopieren, ohne sie zu committen, dann `lake exe cache get` und `lake build YangBounds.<Name>` für jedes Modul der Liste.
  - Der Bericht nennt Rückgabecode, Bauzeit, die Zeilen mit `sorry` (soll: keine) und die Ausgabe von `#print axioms`.
  - Ob und wann ein Workflow das wiederholt, entscheidet Justus. Die Bauliste ist so gebaut, dass ein Workflow nach dem Muster von `erkundung-pakete.yml` sie unverändert lesen kann.
- **Rechenblöcke:** höchstens 30 Minuten. Jeder `decide +kernel`-Satz hält die Stückregel aus §2.1 ein (≈ 10⁵ Schritte).
- **Abbruchregel:** Ist der Endsatz nach der Sitzungszahl des Auftrags nicht ohne `sorry` erreicht, wird mit dem Zwischenstand abgegeben. Dazu kommt eine Datei unter `versuche/` mit dem Grund, an dem es hing.

### L-A: Induktionsrahmen und Register (J1)

- **Ziel:** der Rahmen aus §3.1, in dem 60 und 65 später nur noch `Step 12` und `Step 13` liefern.
- **Lesen:**
  - `paket-kopplungspreis/BinarySlopeFortyFour.lean` (`lower_bound_slope_44_9_zmod_two`, Zeile 321);
  - `paket-f2-rest/BinaryRestProfiles.lean` (`binary_length_ge_five_mul`, `binary_nine_rank_zmod_two`, Zeile 215–240);
  - `paket-rahmenbruecke/RBCount.lean` (`tensorRank_attained`, `indepProducts_of_le`);
  - `paket-k6-k7/K7Rel.lean:164` (`ten_rank_ge_50`), `paket-e11-rang-drei/E11DotSchluss.lean:1331` (`eleven_rank`);
  - `paket-kubik/BinarySeventeen.lean:79`, `paket-lemma-f/BinaryZeroD.lean:207`, `paket-m19/BinaryTightData.lean` (`rank_m19`, Zeile 943);
  - `lean/MatMulRank/ChallengePappus.lean` (`rank_16`, `upper_floor16`), `lean/MatMulRank/Solution.lean` (`tensorRank_eq_yangBounds`);
  - diese Datei §3.
- **Datei:** `erkundung/char2-allgemein/lean/paket-f2-induktion/F2Induction.lean`, Bericht `paket-f2-induktion/bericht.md`.
- **Endsätze** (Signaturen wie §3.1):
  1. `S16`, `NoSaving`, `IH`, `Step` als Definitionen;
  2. `saving_le_one`;
  3. `no_saving_upto`;
  4. `step_ten`, `step_eleven`;
  5. `s16_ten`, `s16_eleven`, `s16_sixteen`, `s16_seventeen`, `s16_eighteen`, `s16_nineteen`;
  6. `not_noSaving_sixteen`.
- **Import-Vorsicht:** Die Blätter 55 und 94 ziehen große Pakete nach (e11: 52 Module; m19: 14 Dateien). Wird das zu schwer, legt der Auftrag die Blätter 4 und 5 in eine zweite Datei `F2InductionLeaves.lean` desselben Ordners. Das ist die einzige erlaubte zweite Datei. Die Datei mit 1–3 und 6 bleibt dann leicht und ist der feste Bezug für alle Schrittpakete.
- **Umfang:** 1–2 Sitzungen.
- **Abbruch:** Fehlt der Satz „Verfahren der Länge r ⇒ tensorRank ≤ r“ in YangBounds, ist er Teil des Auftrags. Das ist kein Abbruchgrund.

### L-B: Schutzmodul Fano-Kombinatorik (J0)

- **Ziel:** die eingefrorenen Definitionen für E, F, Lemma B und die Typen, mit Brücke zum Bestand und Wächtern (§2.3 Punkt 1). Dazu die Messung, wie groß ein `decide`-Stück sein darf.
- **Lesen:**
  - `paket-a10/A10Dict.lean` (`OmegaT`, `frameOf`, `groups`, `GroupCond`, `IsRel`, `IsMinRel`), `paket-a10/A10Fano.lean`, `paket-k5-k7/K7Lines.lean` (`six_le_lines`);
  - `erkundung/moonshots/claude/fable-sechzehner-satz.md` §§1, 5, 6 mit `fable-sechzehner-satz/relation.py`;
  - `erkundung/moonshots/claude/opus-sechzehner-keimpaare.md` Kopf, §§1–2 mit `opus-sechzehner-keimpaare/fano.py` und `typen.py`;
  - `erkundung/char2-allgemein/chatgpt-f2-jordan-pilot.md` §4; diese Datei §2.
- **Datei:** `erkundung/char2-allgemein/lean/paket-fano-schutz/FanoGuard.lean`, Bericht `paket-fano-schutz/bericht.md`.
- **Inhalt und Endsätze:**
  1. Kodierung: 7 Punkte, 7 Geraden, 42 Rahmen (geordnete Tripel P₁, P₂, P₁ + P₂), Rahmenmengen als `Nat`-Bitmasken. Dazu `Frame.ofBits`/`toBits` mit Korrektheitssatz.
  2. Definitionen: `groupsOf F` (Paare (Punkt, Farbe)), `gamma F`, `condG F` ((G) nach Fable §5.1: keine Gruppe aus genau einem Rahmen), `linesHit F`, `condL F` (≥ 6 Geraden), `typeIso F F'` (Bild unter GL₃(F₂) × S₃).
  3. Brückensätze zu A10Dict: Für die Ω-Stellen eines Verfahrens ist `groupsOf (frameOf '' T)` die Menge der Gruppen aus `groups`, und (G) im Sinn von `GroupCond` impliziert `condG` des verschmolzenen Typs. Gelingt die zweite Richtung nur mit Verschmelzung, wird nur die eine bewiesen und die andere im Bericht als Schnittstelle für J3 genannt.
  4. Wächter:
     - `seven_type : condG siebener ∧ condL siebener ∧ gamma siebener = 9`;
     - `germ_type : condG keim ∧ condL keim ∧ gamma keim = 10 ∧ card keim = 9`;
     - `small_search : search 5 = (162439, 0)`: die Probe aus §2.1 als Satz. Mit höchstens fünf Rahmen gibt es keine Rahmenmenge mit (G), (L) und γ ≥ 10. Zugleich ist das der Messpunkt für Punkt 6.
  5. Invarianz: `condG`, `condL`, `gamma`, `card` sind invariant unter den 1 008 Elementen von GL₃(F₂) × S₃, je über `decide` auf den Erzeugern und Komposition.
  6. **Messung** im Bericht: dieselbe Tiefensuche wie in §2.1 in zwei Kodierungen, strukturelle Rekursion über die Rahmenliste und `Bool`-Prüfer mit Treibstoff. Gemessen werden je Kodierung Zeit und Speicherspitze für 1,6·10⁵ Knoten in einem Satz und in vier Sätzen. Ergebnis ist die Stückregel für J2, J4 und J7.
- **Umfang:** 1–2 Sitzungen.
- **Abbruch:** Ist die Brücke in Punkt 3 nach einer Sitzung nicht absehbar, wird mit Punkt 1, 2, 4 und 6 abgegeben. Die Brücke steht dann als Befund im Bericht und geht in J3 über.

### L-C: Arithmetisches Modul mit Register (J1′)

- **Ziel:** Defektarithmetik und Singleton-Schranke einmal generisch, dazu das Register der exakten Tripel für m = 11 bis 15 (§1.2, §2.3 Punkt 2).
- **Lesen:**
  - `paket-m11-rest/M11Rest.lean` (`defect_arith`) und `paket-m11-rest/M11Defect.lean`;
  - `erkundung/moonshots/claude/opus-sechzehner-schlupf.md` §§5–6 mit `opus-sechzehner-schlupf/tafel.py`;
  - `erkundung/moonshots/claude/opus-sechzehner-defekt.md` §2 (Tafel δ, ex);
  - alter Plan §4.3; diese Datei §1.2.
- **Datei:** `erkundung/char2-allgemein/lean/paket-f2-arith/F2DefectArith.lean`, Bericht `paket-f2-arith/bericht.md`.
- **Endsätze** (reine Arithmetik über ℕ, kein Verfahren im Satz):
  1. `colour_ok m (r w e : ℕ) : Prop := m + 1 + r ≤ 3 * w ∧ 3 * e + 2 * w ≤ 2 * r`.
  2. `defect_register (m) (hm : 11 ≤ m ∧ m ≤ 15) (r w e : Fin 3 → ℕ) (hc : ∀ c, colour_ok m (r c) (w c) (e c)) (hs : r 0 + r 1 + r 2 ≤ 2 * m - 1) (he : 1 ≤ e 0 + e 1 + e 2) : (r, w, e) ∈ defectList m`, mit `defectList m` als expliziter Liste bis auf Farbvertauschung. Für m = 11 muss sie genau (9,7,1)(6,6)(6,6) enthalten, für 12 nichts, für 13 die drei Tripel aus §1.2. Für 14 und 15 legt der Auftrag die Listen selbst fest.
  3. `defect_arith_twelve : … → ∀ c, e c = 0` als Korollar (das braucht L-D) und `e_tot_le_one_thirteen`.
  4. `singleton_register (m) … (hb_up : ∀ c, b + 2 ≤ m + 1 - r c - e c) (hb_low : 2 * m + 1 ≤ b + (r 0 + r 1 + r 2) + (e 0 + e 1 + e 2)) (hb : 1 ≤ b) : (r, w, e, b) ∈ p3List m`. Bei m = 13 muss genau (10,8,1)(8,8)(7,7) mit b = 1 bleiben, bei 14 eins, bei 15 fünf, wie Schlupf P3. Hier sind die Voraussetzungen von P3 (Σ r_c ≤ 2m − 1 − 3l, l = 0) als Hypothesen zu wählen; der Auftrag liest sie in Schlupf §5–§6 nach und schreibt sie in den Bericht.
  5. Mutanten als Sätze: Ohne `hs` ist die Liste bei m = 13 größer. Ohne die zweite Ungleichung von `colour_ok` ist e_tot = 2 möglich. Beides wird je durch ein ausdrückliches Gegenbeispiel bewiesen.
- **Umfang:** 1 Sitzung.
- **Abbruch:** Weicht das Register bei m = 14 oder 15 von Schlupf P3 ab, wird abgegeben. Die Abweichung ist der Befund; sie betrifft nicht die 65.

### L-D: A₁₂ in Lean (alter L2)

Unverändert wie im alten Plan §5, Auftrag L2, mit zwei Ergänzungen:
- `defect_arith_twelve` darf aus L-C kommen. Da L-C parallel läuft, beweist L-D sie *selbst* mit identischer Signatur. Das Zusammenbaupaket identifiziert die beiden Fassungen per `rfl` oder Umbenennung.
- Die Rangvoraussetzungen schreibt L-D wie bisher als `(h50 : …) (h55 : …)`, nicht als `IH 12`. So bleibt L-D unabhängig von L-A.

**Umfang:** 1–2 Sitzungen.

### L-E: SK (alter L3)

Unverändert wie im alten Plan §5, Auftrag L3. Endsätze `sk_bound` und `binary_rest_profile_sk_thirteen` (ohne 13.5 und 13.7). Die Listen für 14 und 15 sind nur nötig, wenn die Zeit reicht.

**Umfang:** 2–3 Sitzungen.

### Nachrücker

| nach | Auftrag | Kern | Sitzungen |
|---|---|---|---|
| L-B | J2, Typen bis 11 Rahmen | Punktmengen-Vertreter mit Bahnzeugen, Tiefensuche je Vertreter in Sätzen nach Stückregel; Endsätze wie in §5.1 (Siebener; vier Typen bis 11 Rahmen); Mutante ohne \|F\| ≥ γ − 1 (Keimpaare `gegen.c relaxed`) | 2–3 |
| L-B | J6, P4 und Lemma B | lineare Algebra in F₂^Ω, Raum B, (B1)–(B4), keine Rechnung | 2–3 |
| L-B, J2 | J3, E semantisch | Verschmelzung, (S) für die ganze Relation, Siebener mit R(m−6) aus `IH`, ≥ 9 und ≥ 10 | 2–3 |
| J3, alter L6 | J4, F bei m = 13 | 168 Sätze, 456 Zertifikate, Brücke zu (T2); Positivkontrolle `lage79` | 2–3 |
| J2, J6 | J7, Lemma B(13) | 266 Sätze, Brücke; Mutante ohne (B2) mit 42 Knoten an (B3) wie Defekt §6 | 1–2 |
| alter L1 | J8, θ und S3 | Basistausch nach Schlupf §3 | 2–3 |
| – | J9, Shitov ⟨2,2,n⟩ | Yang v3 §2 nach Lean, Transposition | 3–6 |
| – | Prosa statt Lean: (V-h) | h\* ≥ 2k für jedes binäre Verfahren (Fable §7); würde C₁₂ und E₁₁ ersetzen | Moonshot, 1 Sitzung |

---

## Gelesen

- `CLAUDE.md`; `PROTOKOLL.md` (Kopf, §§1–2, Stufe 18, §§4–5); `STATUS.md` (Anfang); `LOG.md` (Ende)
- `erkundung/lean-machbarkeit/auftrag-opus-f2-lean-plan-zwei.md`, `opus-f2-lean-plan.md`
- `erkundung/moonshots/claude/`: `fable-sechzehner-satz.md`, `opus-sechzehner-keimpaare.md`, `opus-sechzehner-schlupf.md`, `opus-sechzehner-defekt.md`, `opus-sechzehner-theta-karte.md` mit `karte.py`, `begleitchat-lauf-straff.txt`
- `erkundung/moonshots/antigravity-gegenlesung-straff.md`
- `erkundung/char2-allgemein/chatgpt-sechzehner-defekt-m15.md` (Kopf), `chatgpt-f2-jordan-pilot.md` §4, `chatgpt-f2-architektur/architecture.json`
- `erkundung/a10-a12/opus-moonshot-c12.md` (Tafel der Reste)
- `erkundung/stand.yml` (Einträge f2-m13-\*, r-223)
- `palomar/nacharbeit/n-05-bericht.md` §5; `lit/QUELLEN.md` (Shitov26, A-06), `lit/WACHE.md`
- `.github/workflows/erkundung-pakete.yml`, `erkundung/steigung-150-31/lean/paket-a9-module.txt` (Kopf)
- **Lean, gezielt nach Signaturen:**
  - unter `erkundung/char2-allgemein/lean/`: paket-rahmenbruecke (RBBridge, RBFrame, RBCount), paket-a10 (A10Dict, A10Fano, A10Tail, A10Lower), paket-k5-k7, paket-k6-k7, paket-kubik, paket-kopplungspreis, paket-lemma-f, paket-f2-rest, paket-m11, paket-m19 (BinaryTightData, BinarySyzygyM19, BinaryProfileM19);
  - im Hauptbaum: `lean/MatMulRank/ChallengePappus.lean`, `YangPlusOneBundle.lean`, `Solution.lean` und die Dateiliste von `lean/YangBounds/` mit `PappusHopcroftKerr.lean`.
- `versuche/`: die Liste gesehen. Für einen Plan ohne Beweisversuch gibt es keinen gescheiterten Ansatz abzulegen.

## Offenlegung

Aus dem Projektgedächtnis wurde nichts eingeblendet. Fremdmodelle habe ich nicht befragt, Subagenten nicht vergeben. Im Repo steht kein Lean-Code von mir. Im Scratchpad der Sitzung lagen, nicht Teil der Lieferung:
- die Kernprobe (`fano.c`, `Probe.lean`, `Kernel5.lean` bis `Kernel7.lean`, `Chunk4.lean`);
- der Aufruf von `karte.rows` für m = 10 bis 12;
- die Abzählung der Defektarithmetik.

## Verbrauch

- Rechenblöcke, jeder unter 30 Minuten:
  - Rahmensuche in C für MAXS = 5 bis 12; den Lauf für MAXS = 14 habe ich abgebrochen;
  - Installation von Lean 4.36 ohne Mathlib;
  - drei Kernläufe: 52 s, 243 s, Abbruch am Speicher nach 150 s;
  - `karte.rows` für m = 10 bis 12;
  - Abzählung der Defektarithmetik. Ein erster, zu breit angesetzter Lauf wurde nach 2 min angehalten.
- Gesamtdauer etwa drei Stunden.
- Keine Subagenten, keine Fremdmodell-Anfragen.
