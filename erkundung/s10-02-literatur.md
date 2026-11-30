# S10-02: Literatur zu Hilbert-Funktionen, Koszul-Homologie und Betti-Tabellen; Yang v3 zu n = 4

- Auftrag: S10-02 (Stufe 10, Runde 1), Frage 5 aus `PROTOKOLL.md` Abschnitt 3, Stufe 10
- Datum: 30.11.2026, Abrufe von 01:22 bis 01:28 UTC
- Ausgangspunkt: `main` bei `3ebab48`
- Gelesen im Repo: `CLAUDE.md`, `PROTOKOLL.md` (Version 0.12, Abschnitte 1 bis 3, 6, 7, 11.3), `STATUS.md`, Ende von `LOG.md`, letzter Eintrag von `lit/WACHE.md` (S10-LW), `erkundung/s7-05-literatur.md` (Abschnitte 3 bis 5 und Anhang), die Treffer zu n = 4 in `lit/LESUNG-2026-11-29-S9.md` und `lit/QUELLEN.md`, Abschnitte 1 und 2 von `erkundung/s3-01-restfaelle-425.md`. Aus `erkundung/gemini-frage/` nur die Stellen, die die Wörter „Hilbert“, „Koszul“ oder „Betti“ enthalten, um zu sehen, welche Begriffe gemeint sind; nichts daraus wird hier als gegeben benutzt.
- Keine Subagenten, keine Fremdmodell-Anfrage, kein Eintrag ins Projektgedächtnis. Alle Abrufe ohne gesetzten User-Agent. Kein Umweg über Spiegel, Caches oder andere Hosts. Nichts aus fremden Texten ins Repo kopiert außer kurzen Zitaten mit Fundstelle.
- Diese Datei bewertet keine Beweise und vergibt keinen Status.

Kennzeichen bei jeder Fundstelle:

- **[V]** im Volltext gelesen (genannte Abschnitte oder, wo gesagt, nur über Textsuche im Volltext nach den Stichwörtern)
- **[A]** nur Abstract oder Titel gelesen
- **[N]** nicht erreichbar
- **[H]** eigene Einordnung oder Rechnung, keine Aussage der Quelle

---

## 1. Hilbert-Funktionen, Koszul-Homologie, Betti-Tabellen bei unteren Schranken für Matrixmultiplikation

### 1.1 Antwort in Kürze

- **Hilbert-Funktionen:** ja, aber nur für den **Grenzrang** (border rank) über ℂ, über die Methode „border apolarity“ von Buczyńska und Buczyński: Ein Ideal mit vorgeschriebener multigraduierter Hilbert-Funktion muss im Annullator des Tensors liegen. Damit haben Conner, Harper und Landsberg unter anderem R̲(⟨2,2,3⟩) = 10 und R̲(⟨2,3,3⟩) = 14 gezeigt, also Formate der Gestalt ⟨n,2,m⟩ bis auf Vertauschung. Für den **Tensorrang über beliebigen Körpern** und für ⟨n,2,m⟩ mit n ≥ 4 habe ich keine Arbeit gefunden, die Hilbert-Funktionen benutzt.
- **Koszul:** Benutzt werden **Koszul-Abflachungen** (Koszul flattenings), lineare Abbildungen der Form T∧p, deren Minoren Gleichungen der Sekantenvarietäten sind. Auch sie geben Schranken für den Grenzrang über ℂ; sie gelten für alle Formate ⟨m,n,l⟩, also auch für ⟨n,2,m⟩, sind dort aber schwach. **Koszul-Homologie** im eigentlichen Sinn (Homologie des Koszul-Komplexes eines Moduls) habe ich bei unteren Schranken für Matrixmultiplikations-Formate nicht gefunden.
- **Betti-Tabellen** oder Betti-Zahlen und Syzygien: bei Matrixmultiplikations-Formaten nicht gefunden. Gefunden nur bei der Waring-Rang-Schranke für die 3×3-Determinante (Boij, Teitler).
- **Projekteigen, keine Literatur:** Der Lean-Beweis zu B-035 benutzt ein Exaktheitslemma des Koszul-Komplexes im Grad 2 (`koszul_deg2`, zitiert in `lean/YangBounds/K327CaseE2SatzR.lean` Zeilen 16 und 194 und `lean/YangBounds/K327CaseE3SatzR.lean` Zeile 86). Ein Vorbild dafür in der Literatur zu ⟨n,2,m⟩ habe ich nicht gefunden.

Die Ansätze aus der Literatur arbeiten alle mit Idealen in Sym(A*)⊗Sym(B*)⊗Sym(C*) oder mit Abflachungen des ganzen Tensors. Eine Hilbert-Funktion eines Moduls über dem Polynomring in den Diagonalmatrizen eines Verfahrens (also einer Filtrierung wie J ⊆ J·P_1 ⊆ J·P_2 ⊆ …) habe ich in keiner gelesenen Arbeit gefunden [H].

### 1.2 Im Volltext gelesen [V]

| Arbeit | Fundstelle | Was dort steht | Tensorrang oder Grenzrang | Format |
|---|---|---|---|---|
| W. Buczyńska, J. Buczyński, *Apolarity, border rank and multigraded Hilbert scheme*, arXiv:1910.01944v2 | S. 4, Satz 1.2 („Weak border apolarity“); S. 5 | Hat F Grenzrang höchstens r, dann gibt es ein multihomogenes Ideal I ⊂ Ann(F), dessen Stück in jedem Multigrad D die Kodimension min(r, dim S[X]_D) hat. S. 5: „Theorem 1.2 is applied in [CHL19] to provide lower bounds for (and in some cases, calculate the exact value of) the border ranks of matrix multiplication tensors“. Die Hilbert-Funktion kommt in der Arbeit 58-mal vor (Textsuche), z. B. „the multigraded Hilbert scheme parameterises ideals with a fixed Hilbert function“ (Abschnitt 2) | Grenzrang, über ℂ | allgemein; Matrixmultiplikation nur als Anwendungsverweis |
| A. Conner, A. Harper, J. M. Landsberg, *New lower bounds for matrix multiplication and the 3x3 determinant*, arXiv:1911.07981v1 | S. 3, Satz 1.3 und 1.4(1); S. 2; S. 4, Bem. 1.8; S. 5, Abschnitt 2.3; S. 13, Abschnitte 7.2 und 7.3 | Satz 1.3: R̲(M⟨223⟩) = 10. Satz 1.4(1): R̲(M⟨233⟩) = 14. Abschnitt 2.3: zu einer Grenzrang-Zerlegung gehört ein Z³-graduiertes Ideal I mit „codim I_ijk = r“ für i + j + k > 1 (das ist eine Bedingung an die Hilbert-Funktion [H]). S. 2: Koszul-Abflachungen waren vorher die Hauptmethode; „Koszul flattenings, even combined with the border substitution method […] have been shown to be near the limit of their utility“. S. 3: „Koszul flattenings [24] give R̲(M⟨22n⟩) ≥ 3n“. Bem. 1.8: Koszul-Abflachungen versagen, wenn eine der drei Dimensionen viel größer als die anderen beiden ist | Grenzrang, über ℂ | ⟨2,2,3⟩ und ⟨2,3,3⟩ (Vertauschungen von ⟨3,2,2⟩ und ⟨3,2,3⟩), ⟨2,2,n⟩, ⟨2,n,n⟩, ⟨3,n,n⟩, ⟨3,3,3⟩ |
| T. Mańdziuk, *Border rank lower bounds beyond weak border apolarity*, arXiv:2609.12121v1 | Abstract; Abschnitt 2.4 „Hilbert function tests“ (Textsuche) | Hilbert-Funktions-Tests im Rahmen der border apolarity; neue Grenzrang-Schranke unter anderem für die erste Schönhage-Summe von Matrixmultiplikations-Tensoren | Grenzrang | direkte Summen; nicht ⟨n,2,m⟩ |
| M. Doležálek, M. Michałek, *Nonlinear methods for tensors: determinantal equations for secant varieties beyond cactus*, arXiv:2602.12762v1 | Abstract; Abschnitt 5.1 (Textsuche) | Kronecker-Koszul-Abflachungen; neuer Beweis von R̲(⟨2,2,2⟩) = 7; Hilbert-Funktionen apolarer Algebren als Hilfsmittel | Grenzrang | ⟨2,2,2⟩ |
| J. M. Landsberg, G. Ottaviani, *New lower bounds for the border rank of matrix multiplication*, arXiv:1112.6007v3 | S. 2, Satz 1.1 und Formel (4) | „Let n ≤ m. For all l ≥ 1, R̲(M⟨m,n,l⟩) ≥ nl(n + m − 1)/m“, gewonnen aus der Abbildung (M⟨m,n,l⟩)∧p_A. Diese Abbildungen heißen bei Conner, Harper, Landsberg (S. 2) Koszul-Abflachungen | Grenzrang | alle ⟨m,n,l⟩. Für ⟨4,2,m⟩ (mittlere Größe 2) ergibt Einsetzen 5m/2 [H], weit unter 6m + 1 |
| J. M. Landsberg, M. Michałek, *A 2n² − log(n) − 1 lower bound for the border rank of matrix multiplication*, arXiv:1608.07486v1 | Abstract; S. 1, 3 bis 5 (Textsuche „Koszul“) | Grenz-Substitution kombiniert mit Koszul-Abflachungen | Grenzrang | ⟨n,n,n⟩ |
| J. M. Landsberg, M. Michałek, *On the geometry of border rank algorithms for matrix multiplication and other tensors with symmetry*, arXiv:1601.08229 | Abstract; Abschnitt 4 (Textsuche „Hilbert“) | R̲(M⟨n⟩) ≥ 2n² − n + 1; die „wilde“ Struktur des Hilbert-Schemas als Hindernis; Hilbert-Funktion lokaler Gorenstein-Schemata (Bsp. 4.7) | Grenzrang | ⟨n,n,n⟩ |
| J. M. Landsberg, *New lower bounds for the rank of matrix multiplication*, arXiv:1206.1530v2 | Abstract; Satz 1.1 | Rangschranke R(M⟨n,n,m⟩) aus den Gleichungen von Landsberg–Ottaviani in Koordinaten. Die Wörter „Koszul“, „Hilbert“, „Betti“ kommen im Text nicht vor (Textsuche) | **Tensorrang** | ⟨n,n,m⟩; für ⟨n,2,m⟩ nur bei n = 2 |
| J. Jelisiejew, J. M. Landsberg, A. Pal, *Concise tensors of minimal border rank*, arXiv:2205.05713v4 | Abstract; Einleitung (Textsuche) | p = 1-Koszul-Abflachungen und 111-Gleichungen; Hilbert-Funktionen der zugehörigen Moduln im Quot-Schema | Grenzrang (minimaler Grenzrang) | m×m×m, m = 5, 6; nicht Matrixmultiplikation |
| M. Doležálek, J. Jagiełła, P. Oszer, T. Seynnaeve, C. Stastny, *Geometric and homological interpretations of tensor flattenings*, arXiv:2610.17875v1 | Abstract; Textsuche | Abflachungen von Strukturtensoren endlicher Algebren und Moduln, verknüpft mit Ext- und Tor-Moduln und dem Hilbert-Schema von Punkten | Glattheit, minimaler Grenzrang | Algebren und Moduln; keine Schranke für Matrixmultiplikation |
| M. Boij, Z. Teitler, *A bound for the Waring rank of the determinant via syzygies*, arXiv:1908.08896v1 | Abstract; Textsuche („Betti“ 19-mal) | Waring-Rang der 3×3-Determinante über graduierte Betti-Zahlen des apolaren Ideals | Waring-Rang | Determinante, nicht Matrixmultiplikation |
| L. Chiantini, *Hilbert functions and tensor analysis*, arXiv:1807.00642v1 | Textsuche | Hilbert-Funktionen (41 Treffer) für Identifizierbarkeit und Rang von Tensoren; „matrix multiplication“ kommt nicht vor | – | allgemein |
| Y. Friedman, *Inner rank and lower bounds for matrix multiplication*, arXiv:1706.04225v1 | Textsuche | keine Treffer zu Hilbert, Koszul, Betti | Rang und Grenzrang | ⟨2,2,2⟩, ⟨n,n,n⟩ |
| J. D. Hauenstein, C. Ikenmeyer, J. M. Landsberg, arXiv:1305.0779v2; J. M. Landsberg, N. Ryder, arXiv:1509.08323v1 | Textsuche | Hilbert 4 Treffer bzw. 0, Koszul 0, Betti 0 | Grenzrang | ⟨2,2,2⟩ bzw. ⟨n,2,2⟩ |

**Die Quellen des Projekts zu ⟨n,2,m⟩**, im Volltext nach den Stichwörtern durchsucht: Yang arXiv:2609.14393v3, Tsyganov u. a. arXiv:2609.22054v1, arXiv:2609.18722v1 (split flattening), Wang arXiv:2609.06725v2 und arXiv:2603.07280v11. In keiner kommen „Hilbert“, „Koszul“, „Betti“ oder „syzyg“ vor [V, Textsuche].

**Verwandtes Werkzeug, getrennt davon [H]:** Yangs „skew augmentation“ h: U^{∧(n−1)} → ker(W)^{n−1} (2609.14393v3, S. 4, Lemma 11) verknüpft schiefsymmetrische Tupel mit Komponenten wie das erste Differential eines Koszul-Komplexes. Yang benutzt das Wort „Koszul“ nicht; die Ähnlichkeit ist meine Lesart. Yangs Lemma 11 (rk h ≥ (d−1)/2·rk ℓ) und Lemma 13 sind die einzigen Ungleichungen dieser Art, die ich für ⟨n,2,m⟩ mit n ≥ 3 und über beliebigen Körpern gefunden habe.

### 1.3 Nur Abstract oder Titel gelesen [A]

- arXiv:1609.00123 (Chiantini, Ottaviani, Vannieuwenhoven): Hilbert-Funktion für Identifizierbarkeit symmetrischer Tensoren, nicht Matrixmultiplikation.
- arXiv:2511.23035 (Waring-Zerlegungen des Produkts zweier Quadriken), arXiv:2505.14445 (Bertram, Ullery, Betti-Tabellen Gorensteinscher Ringe), arXiv:2608.09708 (Han, Song, Rang des 5×5-Permanententensors über Koszul-Abflachung und Fischer-Formel), arXiv:2610.08504 (Lovitz, Grenze linearer Abflachungen), arXiv:2503.12032 (rekursive Koszul-Abflachungen von Determinante und Permanente), arXiv:2411.14344 (Koszul-Young-Abflachungen zur Zerlegung), arXiv:2405.05895, arXiv:2105.08171, arXiv:1705.03866, arXiv:2601.01648, arXiv:1606.04253 (Bläser, Lysikov, Entartung von Algebren), arXiv:2004.01492 (Vorlesungsnotizen Ottaviani, Reichenbach, Apolarität für Waring-Rang): keine untere Schranke für ⟨n,2,m⟩ nach Abstract.
- Websuche (Treffer nur nach Titel): arXiv:2506.22564, arXiv:1907.03487, Carlini u. a. in Annali SNS (journals.sns.it, Artikel 581), arXiv:2103.07411, ECCC 2011/010, arXiv:2108.05871, arXiv:1706.09866, arXiv:2407.15740, arXiv:2104.14598, arXiv:2003.03019, arXiv:1204.1111, „Barriers for Rectangular Matrix Multiplication“ (pure.uva.nl). Die Zusammenfassungen der Suchmaschine nennen keine Arbeit, die Hilbert-Funktionen, Koszul-Homologie oder Betti-Zahlen für den Rang eines Matrixmultiplikations-Formats benutzt.
- Zenodo: 24645756 („Exact Local Dimension of the Brent Variety V(4,4,4 | 49) …“), 23652770, 24637856, 24662710, 24343929: nach Titel nicht zu ⟨n,2,m⟩.
- MathOverflow, Suche „Koszul "tensor rank"“: Fragen 212440, 347126, 436600, 475813, nach Titel nicht einschlägig. Suche „"Hilbert function" "matrix multiplication"“: 0 Ergebnisse.

### 1.4 Nicht erreichbar oder nicht gelesen [N]

- `https://arxiv.org/pdf/1211.6320v3` (Massarenti, Raviolo, Rangschranke für ⟨n,n,n⟩) → 404. Nicht weiter verfolgt.
- `https://arxiv.org/pdf/1601.08229v2` → 404; ohne Versionsangabe (`…/pdf/1601.08229`) → 200, gelesen wie oben.
- Semantic Scholar, Suche `https://api.semanticscholar.org/graph/v1/paper/search?…` → 429 (gedrosselt, ohne Schlüssel), viermal, zuletzt nach etwa einer Minute Pause. Nicht gesichtet.
- ECCC: nicht abgefragt. S10-LW meldet um 00:39 UTC für `https://eccc.weizmann.ac.il/reports/` ohne gesetzten User-Agent „curl: (52) Empty reply from server“ (`lit/WACHE.md`, Eintrag vom 30.11.2026, Punkt 6). Kein Versuch mit anderer Kennung.
- Verlagsseiten (SIAM, Springer, Elsevier) und Bücher (Landsberg, *Geometry and Complexity Theory*; Bürgisser, Clausen, Shokrollahi; Bläser 2013, Theory of Computing Library): nicht versucht, nicht freigegeben bzw. nicht nötig. Insbesondere ist nicht nachgesehen, ob Lehrbücher Hilbert-Funktionen für Rangschranken von Matrixmultiplikation erwähnen. Ebenso nicht der Satz von Alder und Strassen (Filtrierung durch Potenzen des Radikals), der als verwandtes Werkzeug für Strukturtensoren von Algebren in Frage käme [H].

### 1.5 Grenze dieser Antwort

Die Suche ist nicht vollständig. Gesucht wurde in den Abstracts von arXiv (Suchwörter unten), mit einer allgemeinen Websuche, in Zenodo und MathOverflow. Arbeiten, die eine Hilbert-Funktion im Beweis benutzen, ohne das Wort im Abstract zu nennen, findet diese Suche nur, wenn ich sie im Volltext gelesen habe.

---

## 2. Was Yang v3 über n = 4 sagt

Quelle: J. Yang, *New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6*, arXiv:2609.14393v3 (12.10.2026). Gelesen im PDF (8 Seiten, `https://arxiv.org/pdf/2609.14393v3`, SHA-256 `d556d15c…c010`) und im Quelltext (`https://arxiv.org/src/2609.14393v3`, Datei `new_lower_bounds__2,n,m___n+2_m+n-3.tex`, SHA-256 des Archivs `ef757300…b700`) [V]. Seitenzahlen nach dem PDF. Formeln aus dem Quelltext, in Klartext übertragen.

### 2.1 Aussagen zu ⟨4,2,m⟩ im Wortlaut

1. **Abstract, S. 1:** „The tensor rank of n × 2-with-2 × m matrix multiplication is at least ⌈(24m+2)/5⌉ if m ≥ n = 3 and at least (n + 2)m + n − 3 if m ≥ n ≥ 4, over arbitrary fields.“
2. **Satz 2, S. 1:** „Theorem 2. For m ≥ n ≥ 4, R(⟨n,2,m⟩) ≥ (n + 2)m + (n − 3).“ Für n = 4: R(⟨4,2,m⟩) ≥ 6m + 1 für m ≥ 4.
3. **S. 1, nach Satz 2:** „Additionally, Theorem 2 proves R(⟨4,2,4⟩) ≥ 25 and R(⟨4,2,5⟩) ≥ 31, which are each one away from the current upper bounds [4] [5].“ ([4] Hopcroft–Kerr 1971, [5] AlphaEvolve 2025.)
4. **Abschnitt 4, S. 3:** „For the ⟨n,2,m⟩ tensor with m, n ≥ 3, define U, f_i, g, J similarly as in ⟨2,2,m⟩. Then dim(U) = m, dim(ker(W)) = r − nm, and dim(ker(W)/J) = r − (n + 1)m.“
5. **Gleichungen (1) und (2), S. 4** (aus Lemma 10 durch Dimensionsvergleich):
   - (1) (n − 1)·dim(U) + rk(H) ≤ rk(L) + (n − 1)·dim(ker(W)/J)
   - (2) r ≥ (n + 2)m + (rk(H) − rk(L))/(n − 1)
6. **Lemma 11, S. 4** (Beweis S. 5): „Let V and W be vector spaces, d be a positive integer, and ℓ: V^d → W be a linear map. Define h: V^{∧d} → W^d, h(c) := (ℓ(c_{1,:}), …, ℓ(c_{d,:})). Then rk(h) ≥ (d−1)/2·rk(ℓ).“
7. **Abschnitt 4.2 „n ≥ 4“, S. 6:** „Lemma 11 gives rk(H) ≥ (n−2)/2·rk(L) and, and Lemma 8 (strong normalization) gives rk(L) ≥ n−1. Applying these inequalities directly to Eq. 2 would yield r ≥ (n+2)m + (n−4)/2.“ Für n = 4 ergibt das r ≥ 6m [H, Einsetzen].
   Definitionen dort: F_i(x) = f_i(x) + J; ρ = max_{γ ∈ F^{n−1}} rk(Σ_i γ_i F_i).
8. **Lemma 13, S. 6** (Beweis S. 6 bis 7): „rk(H) ≥ (n−1)/2·ρ + (n−3)/2·rk(L).“ Für n = 4: rk(H) ≥ (3/2)ρ + (1/2)rk(L).
9. **Lemma 14, S. 7:** „If m ≥ n, then ρ ≥ n − 1.“
10. **S. 7, Zusammenfassung für n ≥ 5:** „r ≥ (n+2)m + 1/(n−1)·(rk(H) − rk(L)) if m ≥ n“, „r ≥ (n+2)m + 1/(n−1)·((n−1)/2·ρ + (n−5)/2·rk(L))“, und mit rk(L) ≥ n − 1 „for n ≥ 5 the bound simplifies to r ≥ (n+2)m + (n−3)“.
11. **Abschnitt 4.2.1 „n = 4“, S. 7:** „The case n = 4 must be handled separately because the (n−5)/2 coefficient is negative. In this case, our goal is to prove r ≥ 6m + 1. We already know r ≥ 6m due to Eq. 2 and the skew-augmentation bound rk(H) ≥ (4−2)/2·rk(L) = rk(L).“
12. **Lemma 15, S. 7:** „rk(L) ≤ (n − 1)ρ. Furthermore, equality forces rk(L) = (n − 1)m if n ≥ 3.“ Im Beweis wird für den Gleichheitsfall Lemma 9 angewandt („Thus, applying Lemma 9 forces N = 0, so ρ = m.“).
13. **Schluss, S. 7:** „Suppose r = 6m: then Eq. 2 forces rk(H) − rk(L) ≤ 0, which is tight with the skew-augmentation bound and thus forces rk(H) = rk(L). By Lemma 13, rk(L) ≥ (n−1)/2·ρ + (n−3)/2·rk(L) = (3/2)ρ + (1/2)rk(L), implying rk(L) ≥ 3ρ = (n−1)ρ ≥ rk(L), forcing rk(L) = 3ρ. By Lemma 15, rk(L) = (n−1)m = 3m. But rk(L) ≤ dim(ker W/J) = r − 5m = m: contradiction.“

Das ist alles, was die Arbeit zu n = 4 sagt. Eine Aussage über ⟨4,2,m⟩ mit r = 6m + 1 oder mehr enthält sie nicht.

### 2.2 Voraussetzungen, wie sie im Text stehen

- Satz 2: m ≥ n ≥ 4, „over arbitrary fields“ (Abstract).
- Abschnitt 2, S. 2: ohne Einschränkung „𝔽 is infinite (otherwise we can replace 𝔽 with its algebraic closure)“ und „no α_r is constant 0“.
- Lemma 6 (S. 3, starke Normalisierung): Wahl generischer u, p; braucht nach dem Beweis einen unendlichen Körper [H].
- Lemma 9 (S. 3): „For 𝔽 algebraically closed“. Lemma 15 benutzt Lemma 9 im Gleichheitsfall, der Schluss für n = 4 benutzt Lemma 15. Der Abschluss über dem algebraischen Abschluss ist durch die Bemerkung in Abschnitt 2 gedeckt, die der Text nur für „infinite“ ausspricht [H].
- Abschnitt 4: m, n ≥ 3.
- Lemma 14 braucht m ≥ n. **Beobachtung [H]:** Der Schluss für n = 4 (Punkt 13) benutzt Gleichung (2), Lemma 11, Lemma 13 und Lemma 15, aber nicht Lemma 14. Die Voraussetzung m ≥ n kommt im Abschnitt 4.2.1 nicht vor; sie steht in Satz 2 und im Zwischenschritt „if m ≥ n“ von Abschnitt 4.2. Ob der Schluss für n = 4 und m = 3 durchgeht, habe ich nicht nachgerechnet; ⟨4,2,3⟩ ist eine Vertauschung von ⟨3,2,4⟩ und dort hat Satz 1 den Wert 20 = 6·3 + 2. Die Repo-Lesung `erkundung/s3-01-restfaelle-425.md` (Abschnitt 2, Zeile (14)) fasst Lemma 14 in Lean mit `d ≤ m`, also m ≥ n − 1.
- Kleinigkeiten im Text, ohne Wertung: S. 6 definiert eine Menge mit dem Namen W, die danach nicht vorkommt und mit der Abbildung W gleich heißt; S. 7 schreibt „H(Γ) ≥ (n − 2)ρ“, gemeint ist nach dem Zusammenhang dim H(Γ) [H]; S. 6 „and, and“.

### 2.3 Was offen bleibt

- Yang nennt selbst keine offenen Fälle und keine Fallliste. Er schreibt nur, dass 25 und 31 je um eins unter den bekannten oberen Schranken liegen (S. 1).
- Obere Schranke nach Hopcroft–Kerr, wie Yang sie zitiert (S. 1): ⌈(3nm + max(n,m))/2⌉, für n = 4 und m ≥ 4 also ⌈13m/2⌉ [H, Einsetzen]. Der Abstand zwischen Hopcroft–Kerr und Yangs 6m + 1 ist ⌈13m/2⌉ − (6m + 1) = ⌈m/2⌉ − 1, für m = 4 also 1 (26 gegen 25), für m = 5 und m = 6 je 2 [H]. Für m = 5 ist die beste obere Schranke 32 (AlphaEvolve, `lit/QUELLEN.md` A-05; FMM-Lille 2x4x5, `lit/WACHE.md` S10-LW Punkt 4), Lücke 1 zu 31.
- Stand im Projekt (nicht aus Yang): ⟨4,2,4⟩ ist mit B-034 geschlossen (26). Für ⟨4,2,5⟩ liegt der Wert zwischen 31 und 32; für m ≥ 6 zwischen 6m + 1 und der jeweils besten oberen Schranke.
- Die Restfälle bei r = 6m + 1 stammen nicht aus Yang, sondern aus den Rechnungen des Projekts: bei ⟨4,2,4⟩, r = 25, vier Fälle (ρ; rk L, rk H) = (3;3,6), (3;4,7), (3;5,7), (3;5,8) (B-008), bei ⟨4,2,5⟩, r = 31, sieben Fälle nach `erkundung/s3-01-restfaelle-425.md`, Abschnitt 1. Diese Listen entstehen aus Yangs Ungleichungen (2), (11), (13), (14), (15) und Dimensionsschranken; Yang selbst schreibt sie nicht hin.

---

## 3. Wörtliches Suchprotokoll

Alle Abrufe am 30.11.2026 aus dieser Umgebung, mit curl ohne gesetzten User-Agent bzw. mit dem Suchwerkzeug der Umgebung, in dieser Reihenfolge. Zeiten in UTC. Antwortcode in der letzten Spalte.

**Yang v3**

| Zeit | Adresse | Code |
|---|---|---|
| 01:22:29 | `https://arxiv.org/e-print/2609.14393v3` | 301, Weiterleitung auf `/src/2609.14393v3` |
| 01:22:29 | `https://arxiv.org/pdf/2609.14393v3` | 200, application/pdf, 110075 Byte |
| 01:22:33 | `https://arxiv.org/e-print/2609.14393v3` mit Folgen der Weiterleitung → `https://arxiv.org/src/2609.14393v3` | 200, application/gzip (tar, eine .tex-Datei und `00README.json`) |

Die Versionsliste von 2609.14393 hat S10-LW um 00:35 UTC gelesen (v3 bleibt neueste); nicht wiederholt.

**arXiv-API**, Adresse `https://export.arxiv.org/api/query?search_query=<q>&sortBy=relevance&max_results=25`, alle 200:

| Zeit | q | Gesamtzahl | Treffer |
|---|---|---|---|
| 01:23:16 | `abs:"Hilbert function" AND abs:"matrix multiplication"` | 0 | – |
| 01:23:20 | `abs:"Hilbert function" AND abs:"tensor rank"` | 1 | 1609.00123 |
| 01:23:23 | `abs:"Hilbert function" AND abs:"border rank"` | 1 | 2511.23035 |
| 01:23:27 | `abs:"Koszul" AND abs:"matrix multiplication"` | 6 | 1608.07486, 2602.12762, 2105.08171, 1705.03866, 2405.05895, 2411.14344 |
| 01:23:30 | `abs:"Koszul flattening"` | 8 | 2602.12762, 1608.07486, 2610.08504, 2608.09708, 2503.12032, 2609.09141, 1705.03866, 2105.08171 |
| 01:23:33 | `abs:"Koszul homology" AND abs:"tensor"` | 2 | 2205.00337, 2601.18153 (beide fachfremd nach Titel) |
| 01:23:37 | `abs:"Betti" AND abs:"matrix multiplication"` | 1 | 1306.1158 (fachfremd) |
| 01:23:40 | `abs:"Betti table" AND abs:"tensor"` | 1 | 2505.14445 |
| 01:23:44 | `abs:"syzygies" AND abs:"matrix multiplication"` | 2 | 1912.01848, 2403.02160 (Rechenverfahren, fachfremd) |
| 01:23:47 | `abs:"border apolarity"` | 11 | 2609.12121, 2601.19558, 2210.13579, 2304.00533, 2411.05721, 2011.14692, 2604.24879, 1912.13174, 2105.08171, 2208.07921, 1911.07981 |
| 01:23:57 | `abs:"apolarity" AND abs:"matrix multiplication"` | 7 | 2609.12121, 2004.01492, 2105.08171, 1910.01944, 2604.19872, 1911.07981, 2005.05143 |
| 01:24:01 | `abs:"multigraded Hilbert scheme" AND abs:"border rank"` | 3 | 1910.01944, 1912.13174, 2310.19625 |
| 01:24:04 | `abs:"Young flattening" AND abs:"matrix multiplication"` | 3 | 2405.05895, 1603.03757, 2411.14344 |
| 01:24:08 | `abs:"Hilbert series" AND abs:"tensor rank"` | 0 | – |
| 01:24:13 | `abs:"Hilbert function" AND abs:"rank" AND abs:"tensor" AND abs:"lower bound"` | 0 | – |
| 01:24:16 | `abs:"111-algebra"` | 1 | 2205.05713 |
| 01:24:19 | `abs:"minimal border rank" AND abs:"module"` | 3 | 2110.01684, 2610.17875, 2601.01648 |
| 01:24:23 | `abs:"commutative algebra" AND abs:"matrix multiplication" AND abs:"lower bound"` | 1 | 1606.04253 |
| 01:24:26 | `abs:"Betti numbers" AND abs:"tensor rank"` | 0 | – |
| 01:24:30 | `abs:"Koszul" AND abs:"tensor rank" AND abs:"lower bound"` | 3 | 2503.12032, 2608.09708, 2411.14344 |
| 01:24:33 | `abs:"border rank" AND abs:"matrix multiplication" AND abs:"2 x 2"` | 2 | 1509.08323, 1305.0779 |
| 01:24:37 | `abs:"border rank" AND abs:"M_{2,2,3}"` | 0 | – |

Die S10-LW hat dazu um 00:36 UTC schon `abs:"Hilbert function" AND abs:"tensor rank"`, `abs:"Koszul" AND abs:"matrix multiplication"` und `abs:"Betti" AND abs:"tensor rank"` (sortiert nach Datum) gestellt (`lit/WACHE.md`); hier mit anderer Sortierung wiederholt, gleiche Treffer.

- 01:24:46 `https://export.arxiv.org/api/query?id_list=2610.17875,2609.12121,2601.01648,1910.01944,1911.07981,1112.6007,1608.07486,2602.12762,2205.05713,2505.14445,2004.01492,1606.04253,2608.09708,2610.08504,1609.00123,1305.0779,1509.08323&max_results=30` → 200, Abstracts gelesen.

**Volltexte über `https://arxiv.org/pdf/<id>`** (mit Folgen von Weiterleitungen, Text mit `pdftotext -layout`):

| Zeit | id | Code |
|---|---|---|
| 01:24:55 | 1911.07981v1 | 200 |
| 01:24:58 | 1910.01944v2 | 200 |
| 01:25:00 | 1112.6007v3 | 200 |
| 01:25:03 | 1608.07486v1 | 200 |
| 01:25:05 | 2602.12762v1 | 200 |
| 01:25:07 | 2610.17875v1 | 200 |
| 01:25:10 | 1206.1530v2 | 200 |
| 01:25:12 | 1211.6320v3 | **404** |
| 01:25:14 | 2609.12121v1 | 200 |
| 01:25:17 | 2205.05713v4 | 200 |
| 01:25:20 | 1509.08323v1 | 200 |
| 01:25:22 | 1305.0779v2 | 200 |
| etwa 01:26 | 1601.08229v2 | **404** |
| etwa 01:26 | 1807.00642v1 | 200 |
| etwa 01:26 | 1908.08896v1 | 200 |
| etwa 01:26 | 1706.04225v1 | 200 |
| 01:26:30 | 1601.08229 (ohne Version) | 200 |
| 01:26:37 | 2609.22054v1 | 200 |
| 01:26:40 | 2609.18722v1 | 200 |
| 01:26:42 | 2609.06725v2 | 200 |
| 01:26:45 | 2603.07280v11 | 200 |

In jedem Volltext gezählt (ohne Groß-/Kleinschreibung): „hilbert“, „koszul“, „betti“, „syzyg“; Zahlen in Abschnitt 1.2.

**Websuche** (Suchwerkzeug der Umgebung, Modus „standard“, etwa 01:25 bis 01:26 UTC; Antwort ist eine Trefferliste, kein Code):

1. `"Hilbert function" lower bound tensor rank matrix multiplication` → Treffer u. a. arxiv.org/pdf/2506.22564, /1907.03487, journals.sns.it (Annali, Artikel 581), /2609.12121, ar5iv 1807.00642, /2103.07411, eccc.weizmann.ac.il/report/2011/010, /1601.08229, /1305.0779, /1910.01944
2. `Betti numbers syzygies lower bound rank of matrix multiplication tensor` → Treffer u. a. /2108.05871, /1908.08896, /1706.09866, ar5iv 1112.6007, /2407.15740, /1706.04225, ar5iv 1206.1530, /2603.07280v5, /2104.14598
3. `Koszul complex lower bound bilinear complexity rectangular matrix multiplication n x 2 by 2 x m` → Treffer u. a. ar5iv 1206.1530, /abs/2003.03019, pure.uva.nl „Barriers for Rectangular Matrix Multiplication“, conferences.mpi-inf.mpg.de FLG_L3.pdf, /1204.1111, /2603.07280v1

Von den Treffern nur die arXiv-Volltexte abgerufen, die in der Tabelle oben stehen. Den ECCC-Treffer habe ich nicht aufgerufen.

**Semantic Scholar** `https://api.semanticscholar.org/graph/v1/paper/search?query=<q>&fields=title,year,externalIds&limit=10`:

| Zeit | q | Code |
|---|---|---|
| 01:26:55 | `Hilbert function tensor rank matrix multiplication lower bound` | **429** |
| 01:26:59 | `Koszul homology matrix multiplication rank` | **429** |
| 01:27:04 | `Betti table tensor rank lower bound` | **429** |
| 01:28:08 | wie 01:26:55, nach Pause | **429** |

**Zenodo** `https://zenodo.org/api/records?q=<q>&size=8`, alle 200:

| Zeit | q | Gesamtzahl |
|---|---|---|
| 01:27:08 | `"Hilbert function" AND "matrix multiplication"` | 1 (24645756) |
| 01:27:10 | `"Koszul" AND "matrix multiplication" AND rank` | 3 (23652770, 24637856, 24662710) |
| 01:27:11 | `"Betti" AND "matrix multiplication"` | 1 (24343929, fachfremd) |

**MathOverflow**, beide 200:

- 01:27:18 `https://mathoverflow.net/search?q=%22Hilbert+function%22+%22matrix+multiplication%22` → „0 results“
- 01:27:18 `https://mathoverflow.net/search?q=Koszul+%22tensor+rank%22` → „4 results“ (212440, 347126, 436600, 475813)

**Nicht abgefragt:** ECCC (siehe 1.4), mathnet.ru (die vier russischsprachigen Arbeiten sind in `lit/LESUNG-2026-11-29-S9.md` im Volltext gelesen und behandeln ⟨2,3,3⟩, ⟨m,2,2⟩, ⟨4,2,2⟩, ⟨5,2,2⟩), Verlagsseiten.

**Erreichbarkeit**

| Quelle | erreichbar |
|---|---|
| arxiv.org (pdf, src, e-print), export.arxiv.org | ja; 404 nur bei 1211.6320v3 und 1601.08229v2 |
| zenodo.org (API) | ja |
| mathoverflow.net | ja |
| api.semanticscholar.org | nein: 429 bei vier Abfragen |
| eccc.weizmann.ac.il | nicht abgefragt; laut S10-LW „curl: (52) Empty reply from server“ |

---

## 4. Abbruchregel 3

Kein Fund berührt B-034, B-035, B-036 oder eine der Fragen 1 bis 4 der Stufe 10 im Sinn von Abbruchregel 3: Keine gelesene Arbeit nennt eine untere Schranke für den Tensorrang von ⟨4,2,m⟩, ⟨3,2,m⟩ oder einer Vertauschung davon, die über Yang v3 hinausgeht, und keine enthält ein Lemma über V_0 oder eine Hilbert-Funktion eines Moduls aus den Diagonalmatrizen eines Verfahrens; die Grenzrang-Ergebnisse zu ⟨2,2,3⟩ und ⟨2,3,3⟩ liegen unter den bekannten Rängen. Den Status setzt der Orchestrator.
