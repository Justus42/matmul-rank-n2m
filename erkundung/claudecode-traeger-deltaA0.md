Außerhalb der Stufen, ungeprüft, kein Status.

# Trägertabellen für Verfahren mit Δ_A = 0

**übernommen (Quelle)** — Auftrag: `erkundung/auftrag-claudecode-traeger-deltaA0.md`. Skript: `erkundung/claudecode-traeger-deltaA0.py`. Gelesener Stand von `main`: Commit `8af6749cb5a693f400303dde6812902898a57af1`.

## Auf einen Blick

**hergeleitet (Prosa)** — Das Skript hat 30 Einträge geladen oder gebaut. 29 davon sind exakte ⟨3,2,m⟩-Zerlegungen: Die Brent-Gleichungen gelten in exakter rationaler Arithmetik. Die Datei `hk45_perturbed.json` verletzt 6 Brent-Gleichungen und fällt heraus.
- **Δ_A = 0 haben 24 Verfahren**: 16 mit r = 5m (Klasse D0opt) und 8 mit r > 5m (Klasse D0sub).
- **Δ_A > 0 haben 5 Verfahren** (Klasse D+): Sie dienen als Gegenproben.
- **Nicht unabhängig:** Von den 24 Verfahren sind 13 hier gebaut, als Block, direkte Summe oder Basiswechsel. Die Dateien `nf-hk71` und die beiden Basiswechsel sind basisäquivalent zu HK5, HK7 und s422e.

**hergeleitet (Prosa)** — Die Gruppenrate ist |I ∪ J|/κ. Gezählt sind die natürlichen Gruppen und ihre Vereinigungen aus bis zu drei Gruppen, jeweils mit κ ≤ m − 3:

| Klasse | beste Rate | beste Rate ohne Blockgruppe | schlechteste Rate |
|---|---|---|---|
| D0opt (16 Verfahren) | 15/3 = 5 (HK6, ein HK3-Block) | 4/1 (z. B. HK5: Y-Faser Y001 mit Ausgabelinie W3) | 1/2 (jeder Ω-Einzelsummand, z. B. HK5 O11) |
| D0sub (8 Verfahren) | 6/1 (naiv, Eingabelinie V1) | 6/1 | 1/2 (hk3+st O7) |
| D+ (5 Verfahren) | 6/1 (hk5+dual V1) | 6/1 | 1/2 (s422a O6) |

**hergeleitet (Prosa)** — Drei Vermutungen. Jede gilt an allen Daten dieses Berichts; für keine liegt ein Beweis vor. Die Zählungen stehen in der Musterprüfung am Ende der Rohausgabe.
- **(V1) Δ_A = 0 ⇒ Δ_B = 0.**
  - Gilt in 24 von 24 Fällen (16 D0opt, 8 D0sub).
  - Gleichwertig, unter (4.1): Jeder Y-Summand hat rk β_t = 1, siehe Abschnitt 5.
  - Bei Δ_A > 0 ist Δ_B in 3 von 5 Fällen gleich 0 und in 2 Fällen ungleich 0. Die Umkehrung gilt also nicht.
- **(V2) Δ_A = 0 und r = 5m ⇒ Paarstruktur.** Die 4m Y-Summanden liegen auf genau 2m Eingabelinien V_t, je zwei auf einer Linie. Die beiden Summanden einer Linie haben denselben Bildpunkt a von α_t.
  - Gilt in 16 von 16 D0opt-Fällen.
  - Gilt in keinem der 8 D0sub- und keinem der 5 D+-Fälle. Die Paarstruktur trennt also die optimalen Verfahren mit Δ_A = 0 von allen anderen Daten.
- **(V3) Δ_A = 0, r = 5m, 5 ≤ m ≤ 8, k = 1 … m − 3 ⇒ M_k ≤ 5k.** Gleichheit tritt genau dann ein, wenn der Zeuge ein Block einer direkten Summe mit Breite k ist. Sonst gilt M_k = 5k − 1. Jeder Zeuge tötet genau 4k Y-Summanden, dazu k − 1 Ω-Summanden ohne Block und k mit Block.
  - Gestützt von 36 Fällen (Verfahren, k) aus 11 Verfahren: 31-mal 5k − 1 ohne Block, 5-mal 5k mit Block. Kein Fall liegt über 5k.
  - Mit kontrahierten Trägern bleibt der Verlust −1 in 28 der 31 Fälle ohne Block. In 3 Fällen geht er auf 0: k = 2 in HK6, hk5+hk3 und s422e+hk3.

## 1. Quellen

**übernommen (Quelle)** — Kriterium (C), die Definitionen von a, b, p, κ und die Orthogonalität (4.1) stammen aus `erkundung/chatgpt-kompression.md`, §2 bis §4.2. Das Skript aus Anhang A dort habe ich für M_k nach Python übertragen. Die Werte stimmen mit der dortigen Tabelle überein: HK5 4, 9; HK6 4, 9, 15; HK7 4, 9, 14, 19; HK8 4, 9, 14, 19, 24.

**übernommen (Quelle)** — Die Zerlegung Δ_A = g + u + d_Ω + q und die Angabe, dass `hk45` Δ_A = Δ_B = 0 hat, stammen aus `erkundung/radar/methodentransfer-antigravity.md` (§1, §3, Zeile 80). Die Rechnung hier bestätigt Δ_A = Δ_B = 0 für `hk45`.

**übernommen (Quelle)** — Konventionen nach `verfahren/README.md`:
- u ist 3×2 (α), v ist 2×m (β), w ist 3×m und nicht transponiert, γ = wᵀ.
- V_t = Zeilenraum von v_t ⊆ E*, W_t = Zeilenraum von w_t ⊆ E.
- Δ_A = Σ rk α_t − 6m. Δ_B und Δ_C sind entsprechend für β und γ definiert.

**hergeleitet (Prosa)** — Gelesen habe ich nur die Leseliste: `CLAUDE.md`, `versuche/README.md`, die Kompression ganz, die Methodentransfer-Abschnitte, `erkundung/abflachung-bloecke/` (Antwort, `hk_bloecke.py`, `blocksuche.py` und deren Ausgaben), `verfahren/README.md` und die JSON-Dateien. Dazu kamen die unten genannten Datendateien, von denen ich nur Kopf und Produkte gelesen habe. Keine Datei der Nicht-öffnen-Liste wurde geöffnet. Aus dem Projektgedächtnis wurde nichts eingeblendet.

## 2. Verfahren

**hergeleitet (Prosa)** — Zusammenstellung. Die volle Liste mit Δ_A, Δ_B, Δ_C, |Y| und |Ω| steht in der Rohausgabe unter „Uebersicht“.

| Herkunft | Verfahren | Klasse |
|---|---|---|
| `verfahren/3x2x{5,6,7,8}-*-hk71.json` | HK5, HK6, HK7, HK8 | D0opt |
| `versuche/s4-spurB-r4/daten/3x2x5-r25-s422e.json` (ℤ) | s422e | D0opt |
| `versuche/s4-spurB-r4/daten/3x2x7-r35-s422a.json` (ℚ) | s422a, Δ_A = Δ_B = 1 | D+ |
| `versuche/s4-spurB-r3/daten/3x2x{5,7}-*-nf-hk71.json` | nf5, nf7 (Basiswechsel) | D0opt |
| `erkundung/char2-fallA/suche/hk45.json` | hk45 = HK6 ⊕ HK3, m = 9 | D0opt |
| `pruefer/abgleich/faelle/naiv-3x2x5/3x2x5-r30-naiv.json` | Schulmethode m = 5 | D0sub |
| Block aus HK6 (Produkte 1–15, Spalten 0–2) | hk3 | D0opt |
| Strassen nach README §7 auf Zeilen 0, 1 und 4 Schulprodukte | strassen+4, m = 2, r = 11 | D0sub |
| Schulmethode | schul-1, schul-8 | D0sub |
| α_t als duale Basis zu sechs Rang-eins-Matrizen | dual-321, m = 1, Δ_A = 2 | D+ |
| direkte Summen | hk3+st, st+st, hk3+sb1, hk5+sb1 | D0sub |
| direkte Summen | hk5+hk3, s422e+hk3, hk5+hk5, hk5+s422e, hk7+hk3 | D0opt |
| direkte Summen | hk5+dual, hk3+dual, s422a+hk3 | D+ |
| Basiswechsel in GL₃ × GL₂ × GL_m | hk5-bw, s422e-bw | D0opt |

**hergeleitet (Prosa)** — Nicht aufgenommen wurden:
- **`blocksuche.py`:** Das Skript liefert nur partielle Rang-zwei-Blockfamilien über F_q und keine vollständigen Zerlegungen.
- **`kand35_*.json`:** Diese Dateien enthalten Gleitkommazahlen und passen nicht zur exakten Arithmetik.
- **`hk45_perturbed.json`:** Die Brent-Gleichungen sind verletzt.

**hergeleitet (Prosa)** — Kontrollen der Konstruktionen:
- **Basiswechsel:** u′ = P^{−T} u Qᵀ, v′ = Q^{−T} v Rᵀ, w′ = P w R^{−1}. Sie erhalten Δ_A, Δ_B, Δ_C, κ jeder Gruppe und M_k. Das zeigen hk5-bw und s422e-bw im Vergleich zu ihren Vorlagen und die nf-Dateien im Vergleich zu HK5 und HK7.
- **Direkte Summen:** Die Paarung zerfällt blockdiagonal. Deshalb addieren sich a, b, p, κ und die Hülle über die Blöcke. Das Skript erkennt Blöcke selbst als Zusammenhangskomponenten der Spalten und sichert die Additivität beim Zusammensetzen der Blockteile mit einem `assert`.

## 3. Verfahren der Rechnung

**hergeleitet (Prosa)** — Gruppen:
- **Y-Fasern:** die Rang-eins-α_t mit gleichem Punkt a ∈ P(im α). Etikett `Y` mit den Koordinaten von a.
- **Ω-Summanden:** rk α_t = 2, einzeln. Etikett `O` mit der Summandennummer.
- **Eingabelinien:** gemeinsame eindimensionale V_t von mindestens zwei Summanden, Etikett `V`.
- **Ausgabelinien:** gemeinsame eindimensionale W_t von mindestens zwei Summanden, Etikett `W`.
- **Blöcke der direkten Summe:** Etikett `B` mit dem Spaltenbereich.

**hergeleitet (Prosa)** — Für eine Gruppe G ist κ der kleinste Wert von a + b − p über alle Teilungen G = I ⊔ J.
- **Suche:** Es reicht, die Abschlussräume V der V_t, t ∈ G, aufzuzählen. Bei festem V ist J = G \ A_G(V) die beste Wahl, weil κ = a + dim(W ∩ V^⊥) in V und W monoton ist.
- **Ausgabe:** Für das Minimum werden |I ∪ J| = |G|, a, b, p, κ und |G| − 5κ ausgegeben. Dazu kommt die Hülle H = |A(V) ∪ B(W)|: die Zahl aller Summanden, die dieselbe Restriktion tötet.
- **Vereinigungen** aus 2 und 3 Gruppen werden nach ihrer Mitgliedermenge entdoppelt. Gleiche Summandenmengen erscheinen nur einmal.

**hergeleitet (Prosa)** — Kontrahierte Träger:
- **Y-Summand:** X_t = ⟨b_tᵀ β_t⟩ und Y_t = ⟨γ_t a_t⟩, beide eindimensional.
- **Ω-Summand:** X_t = Zeilenraum von β_t und Y_t = Spaltenraum von γ_t α_t.
- **Überschuss:** eV = dim V_t − dim X_t und eW = dim W_t − dim Y_t.
- **Vergleich:** Jede Tabellenzeile zeigt neben κ auch κ_c mit X, Y anstelle von V, W.

**hergeleitet (Prosa)** — M_k wird für 5 ≤ m ≤ 8 und k = 1 … m − 3 exakt berechnet, nach Anhang A über alle Flats mit Masken.
- **Zeuge:** Ausgegeben wird der erste Maximierer (V, W). Seine Zusammensetzung (|A(V)|, |B(W)|, Ω- und Y-Anteil, Σ eW) wird zerlegt, und das Skript prüft, ob er einen Block der Breite k bildet.
- **Kontrollrechnung:** Derselbe Lauf wird mit kontrahierten Trägern wiederholt. Er misst nur, was der Überschuss kostet. Eine kontrahierte „Restriktion“ ist keine echte Restriktion.

**hergeleitet (Prosa)** — Arithmetik und Lauf:
- **Exakt:** `fractions.Fraction` für Brent, Gram und (4.1). Ganzzahlige, bruchfreie Elimination mit primitiven Zeilen für Unterräume. Keine Gleitkommazahl.
- **Aufruf:** `python3 -I -B erkundung/claudecode-traeger-deltaA0.py` aus der Wurzel des Repos. Die Option `--voll` gibt zusätzlich jede Vereinigungszeile aus. Die Standardausgabe listet nur Vereinigungen mit |I ∪ J| − 5κ ≥ 0, die übrigen erscheinen dort nur in der Statistik nach Tiefe und Gruppenart.
- **Laufzeit** des Anhangs: 3 min 58 s.

## 4. Trägertabellen

**hergeleitet (Prosa)** — Die vollständigen Tabellen stehen im Anhang, je Verfahren:
- die Einzelgruppen, insgesamt 901 Zeilen;
- die Statistik der Vereinigungen nach Tiefe und Gruppenart: Anzahl, größter und kleinster Wert von |I ∪ J| − 5κ, Zahl der Fälle ≥ 0, dazu die Hülle bei κ ≤ m − 3;
- die günstigen Vereinigungen;
- M_k mit Zeugen.

**hergeleitet (Prosa)** — Gruppengröße und κ in D0opt, Einzelgruppen aus allen 16 Verfahren:

| Gruppe | Größe | κ | Fälle | Rate |
|---|---|---|---|---|
| Y-Faser | 2 | 1 | 83 | 2 |
| Y-Faser | 4 | 2 | 50 | 2 |
| Y-Faser | 6 | 3 | 13 | 2 |
| Eingabelinie V | 2 | 1 | 222 | 2 |
| Ausgabelinie W | 2 | 1 | 73 | 2 |
| Ausgabelinie W | 3 | 1 | 42 | 3 |
| Ω-Summand | 1 | 2 | 111 | 1/2 |
| Block | 15, 25, 35 | 3, 5, 7 | — | 5 |

**hergeleitet (Prosa)** — Lesart der Tabelle:
- **Y-Fasern und Eingabelinien:** Ihr κ wächst genau mit der Größe. Eine Faser der Größe 2s hat κ = s, nach (V2) ist sie eine Vereinigung von s Linienpaaren. Ihre Rate bleibt 2.
- **Ausgabelinien:** Sie sind die einzigen Einzelgruppen mit Rate 3. Ein Summand geht nach I, die anderen nach J, mit a = b = p = 1.
- **Beste Rate ohne Block:** 4/1 entsteht zum Beispiel bei HK5 Y001+W3. Die Ausgabelinie W3 der Größe 3 teilt den Summanden 5 mit dem Linienpaar {5, 6}, und die Vereinigung {5, 6, 14, 18} hat κ = 1.

**hergeleitet (Prosa)** — Günstige Vereinigungen mit |I ∪ J| ≥ 5κ:
- **D0opt:** Sie bestehen nur aus ganzen Blöcken einer direkten Summe (HK6, hk45, hk5+hk3, s422e+hk3, hk5+hk5, hk5+s422e, hk7+hk3) und haben dann κ = m, sind also nicht zulässig. Bei κ ≤ m − 3 hat keine Vereinigung ohne Block |I ∪ J| − 5κ ≥ 0.
- **Hülle bei κ ≤ m − 3:** H − 5κ erreicht 0 nur in Verfahren, die einen Block der Breite ≤ m − 3 enthalten (HK6, hk45, hk5+hk3, s422e+hk3, hk5+hk5, hk5+s422e, hk7+hk3). In allen übrigen D0opt-Verfahren ist das Maximum −1.
- **D0sub und D+:** Hier gibt es günstige Vereinigungen ohne Block, zum Beispiel naiv VV mit +2, st+st VW mit +0 und s422a VW mit +0.

## 5. Kreuzidentitäten und Überschuss

**hergeleitet (Prosa)** — Die Gram-Matrix Γ_ts = R_tᵀ β_s γ_t L_s ist in allen 29 exakten Verfahren idempotent mit rk(I − Γ) = Δ_A. Die Orthogonalität (4.1), α_t β_s γ_t α_s = δ_ts α_t, wurde über alle geordneten Paare (t, s) nachgerechnet:
- **Δ_A = 0:** In allen 24 Verfahren gibt es keine Verletzung.
- **Δ_A > 0:** Jedes Verfahren verletzt sie. s422a in 108 von 1225 Paaren, dual-321 in 8 von 36, hk5+dual und hk3+dual je in 8, s422a+hk3 in 108 von 2500.

**hergeleitet (Prosa)** — Aus (4.1) folgen die Ranggleichungen:
- **Ω-Summand:** α_t β_t γ_t α_t = α_t mit rk α_t = 2 erzwingt rk β_t = 2.
- **Zählung bei Δ_A = 0:** Es gilt |Y| + 2|Ω| = 6m, also Δ_B = Σ_{t∈Y} (rk β_t − 1). Damit ist (V1) gleichwertig zu „jeder Y-Summand hat rk β_t = 1“.
- **Zählung bei r = 5m:** Mit r = |Y| + |Ω| folgt |Ω| = m und |Y| = 4m. So steht es auch in jeder D0opt-Zeile der Übersicht.

**hergeleitet (Prosa)** — Überschuss der vollen Träger über die kontrahierten:
- **Eingabeseite:** In allen 29 Verfahren gilt V_t = X_t (Σ eV = 0).
- **Ausgabeseite bei Δ_A = 0:** Σ eW = Δ_C in allen 24 Fällen. Beispiele: HK5 9, HK6 12, HK7 8, HK8 6, s422e 6, hk45 18, hk5+hk3 15.
- **Ausgabeseite bei s422a und s422a+hk3:** Σ eW = Δ_C − 1 (30 bzw. 36).
- **Verteilung bei Δ_A = 0:** Der Überschuss sitzt nur auf Y-Summanden mit eW ∈ {0, 1, 2}. Ω-Summanden haben eW = 0. Bei s422a hat ein Ω-Summand eW = 1.

**hergeleitet (Prosa)** — Was der Überschuss kostet:
- **Einzelgruppen:** In jedem Verfahren mit Δ_A = 0 gilt κ_c = κ für jede natürliche Einzelgruppe. Die einzigen Abweichungen unter allen Einzelgruppen sind s422a Y010 und s422a+hk3 Y010, beide mit Δ_A = 1.
- **M_k:** Der Überschuss erhöht κ nur in den 3 genannten Fällen bei k = 2, in Verfahren mit HK3-Block. Sonst verliert M_k auch mit kontrahierten Trägern genau einen Summanden gegenüber 5k.
- **Folgerung:** Der Verlust in (V3) liegt in 28 von 31 Fällen nicht am Überschuss der Träger, sondern an der Lage der kontrahierten Vektoren selbst.

## 6. Muster

**hergeleitet (Prosa)** — Verlust und Gruppenart in D0opt:
- **Ω-Summanden** sind die schlechtesten Gruppen (Rate 1/2). Jeder kostet allein κ = 2.
- **In den M_k-Zeugen ohne Block** stecken genau k − 1 Ω-Summanden und 4k Y-Summanden. Das ergibt 5k − 1. Ein Block der Breite k hat dagegen k Ω-Summanden und 4k Y-Summanden, also 5k.
- **Der Verlust von einem Summanden** ist in allen 31 Fällen ohne Block genau der fehlende Ω-Summand.

**hergeleitet (Prosa)** — Verlust und Fasergröße: Die Rate der Y-Fasern hängt nicht von der Größe ab. Sie ist 2 bei den Größen 2, 4 und 6. Große Fasern helfen nicht, weil (V2) jede Faser in Linienpaare zerlegt, die einzeln je κ = 1 kosten.

**hergeleitet (Prosa)** — Blockgrenzen:
- **Gewinn:** Nur ein ganzer Block erreicht in D0opt die Rate 5.
- **Additivität:** In direkten Summen addieren sich κ und |I ∪ J| exakt. Gruppen über eine Blockgrenze gewinnen also nichts.
- **Folge:** M_k = 5k tritt genau bei k = Blockbreite auf (k = 3 in HK6, hk5+hk3, s422e+hk3; k = 5 in hk5+hk3, s422e+hk3). Bei k = 4 in hk5+hk3 und s422e+hk3 fällt M_k auf 19 = 5k − 1 zurück.

**hergeleitet (Prosa)** — Bezug zum Ziel c > 24/5: Aus M_k = 5k − 1 folgt die Rate (5k − 1)/k. Sie ist 4, 9/2, 14/3, 19/4 und 24/5 für k = 1 … 5 und übertrifft 24/5 erst ab k = 6. Mit Block ist die Rate 5. Ob das für ein Lemma reicht, ist eine Frage der Abzählung in der Kompression, nicht dieser Daten.

## 7. Gegenproben mit Δ_A > 0

**hergeleitet (Prosa)** — Was bei Δ_A > 0 anders ist:
- **s422a** (Δ_A = Δ_B = 1, r = 5m) erreicht M_1 = 5 ohne Block. Der Zeuge tötet 5 Y-Summanden. (V3) setzt Δ_A = 0 voraus und ist davon nicht berührt; der Fall zeigt aber, dass die Schranke ohne diese Voraussetzung nicht trägt.
- **Die übrigen M_k von s422a** sind 8, 13, 19 (5k − 2, −2, −1), also schlechter als bei HK7.
- **(V2) fällt:** Linienbelegung 1 bis 3.
- **(4.1)** ist in 108 Paaren verletzt.
- **Kontrahierte Träger:** s422a Y010 (κ = 3, κ_c = 2) und dieselbe Faser in s422a+hk3 (κ = 4, κ_c = 3) sind die einzigen Einzelgruppen aller Verfahren mit κ_c ≠ κ.

**hergeleitet (Prosa)** — Die gebauten Fälle mit dual-321 (Δ_A = 2, Δ_B = 0) zeigen, dass Δ_B = 0 allein (V2) nicht erzwingt. Ihre M_1 = 6 kommt aus dem Block dual-321 (Breite 1, Rate 6). In D0sub liegt M_k zwischen 5k und 5k + 5, der größte Wert ist schul-8 bei k = 5. Dort zahlt r > 5m den Gewinn, nicht Δ_A.

## 8. Offene Punkte und Grenzen

**offen** — Grenzen der Datenbasis:
- **Herkunft:** Alle Verfahren mit r = 5m und Δ_A = 0 stammen von HK5–HK8 und s422e ab, über Basiswechsel oder Summen. Unabhängige Familien fehlen.
- **Vielfalt:** Ob (V2) und (V3) für Verfahren anderer Herkunft gelten, zeigen diese Daten nicht.
- **blocksuche.py** liefert keine vollständigen Zerlegungen und konnte deshalb keine neue Familie beitragen.

**offen** — Grenzen der Rechnung:
- **Kein M_k ab m = 9:** Der Auftrag verlangt M_k nur für m ≤ 8. Für hk45 und die Summen mit m = 10 fehlt es, dort gibt es nur die Einzelgruppen und Vereinigungen. (V3) stützt sich daher nur auf m = 5 … 8.
- **Erster Maximierer:** Der Zeuge ist der erste gefundene Maximierer. Die Zerlegung 4k Y plus k − 1 Ω gilt für diesen Zeugen. Ob jeder Maximierer so zusammengesetzt ist, wurde nicht untersucht.
- **Tiefe der Vereinigungen:** Sie geht bis zu drei Gruppen. M_k deckt zwar alle Restriktionen ab, aber nur bis k = m − 3.

**offen** — Ob sich (V2) aus (4.1) und r = 5m ableiten lässt, ist nicht untersucht. In den Daten trennt die Paarstruktur D0opt von D0sub und D+ ohne Ausnahme. Ebenso offen ist, ob der fehlende Ω-Summand in (V3) aus der Paarstruktur folgt.

**hergeleitet (Prosa)** — Verbrauch:
- **Drei Rechenblöcke:** Ein Lauf mit Vorversuchen (etwa 13 min), ein abgebrochener zweiter Lauf (etwa 21 min, vor der Einführung der Blockadditivität im Skript) und der Lauf im Anhang (4 min).
- **Nicht verwendet:** keine Subagenten, keine Fremdmodelle.
- **Kein Eintrag in `versuche/`:** Ein gescheiterter Ansatz liegt nicht vor, und der Auftrag nennt nur Bericht und Skript als Dateien.

## Anhang: Rohausgabe

**hergeleitet (Prosa)** — Aufruf aus der Wurzel des Repos: `python3 -I -B erkundung/claudecode-traeger-deltaA0.py`. Die Ausgabe ist unverändert.

```text
=== 3x2x5-r25-hk71  [Datei]  m=5 r=25  Quelle: verfahren/3x2x5-r25-hk71.json
Brent: 900 Gleichungen, verletzt 0
|Y|=20 |Omega|=5  Delta_A=0 Delta_B=0 Delta_C=9  5m-r=0
Gram: N=30 idempotent=True rk Gamma=30 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 625
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=9
Termprofil (Typ, eV, eW): Anzahl  O,0,0:5  Y,0,0:12  Y,0,1:7  Y,0,2:1
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  O: 5 (Groessen [1, 1, 1, 1, 1])  V: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 5 (Groessen [2, 2, 2, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  Y010           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y011           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  Y1-1-1         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  Y110           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W3             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
Vereinigungen von 2 bis 3 Gruppen: 1316 verschiedene Mitgliedermengen, 3179 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    10  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  2 OW  :    25  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    50  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    10  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    50  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    45  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 OOO :    10  max -17  min -22  >=0: 0   Huelle max - >=0: 0
  3 OOW :    50  max -10  min -20  >=0: 0   Huelle max - >=0: 0
  3 OOY :   100  max -11  min -21  >=0: 0   Huelle max - >=0: 0
  3 OWW :    50  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   250  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   225  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    10  max -3  min -8  >=0: 0   Huelle max -3 >=0: 0
  3 WWY :    89  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   222  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   120  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y001+W3), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..2): flatV=[1, 10, 35] flatW=[1, 5, 11]
  k=1: M_k=4 (5k=5, -1)  V=<1,0,0,0,0>  W=<1,0,0,0,0>  getoetet=[1, 2, 12, 23]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=2 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,0;0,1,0,0,0>  W=<1,0,0,0,0;0,1,0,0,0>  getoetet=[1, 2, 3, 4, 11, 12, 13, 15, 23]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=4 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)

=== 3x2x6-r30-hk71  [Datei]  m=6 r=30  Quelle: verfahren/3x2x6-r30-hk71.json
Brent: 1296 Gleichungen, verletzt 0
|Y|=24 |Omega|=6  Delta_A=0 Delta_B=0 Delta_C=12  5m-r=0
Gram: N=36 idempotent=True rk Gamma=36 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 900
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=12
Termprofil (Typ, eV, eW): Anzahl  O,0,0:6  Y,0,0:12  Y,0,1:12
Gruppen: Y: 6 (Groessen [4, 4, 4, 4, 4, 4])  O: 6 (Groessen [1, 1, 1, 1, 1, 1])  V: 12 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 6 (Groessen [2, 2, 2, 2, 2, 2])  B: 2 (Groessen [15, 15])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[5, 6, 20, 21] J=[]
  Y01-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[10, 11, 25, 26] J=[]
  Y010           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[3, 4, 18, 19] J=[]
  Y1-10          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[8, 9, 23, 24] J=[]
  Y10-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[13, 14, 28, 29] J=[]
  Y100           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[1, 2, 16, 17] J=[]
  O7             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[7]
  O12            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12]
  O15            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O27            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[27]
  O30            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[30]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[20, 21] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[25, 26] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[18, 19] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[28, 29] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[16, 17] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[25] J=[29]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[24] J=[26]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[23] J=[28]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[10] J=[14]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[11]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[8] J=[13]
  B0-2          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
  B3-5          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
Vereinigungen von 2 bis 3 Gruppen: 4080 verschiedene Mitgliedermengen, 1376 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  2 BO  :     6  max -9  min -9  >=0: 0   Huelle max - >=0: 0
  2 BW  :     6  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  2 BY  :    12  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  2 OO  :    15  max -13  min -18  >=0: 0   Huelle max +0 >=0: 6
  2 OV  :    72  max -7  min -12  >=0: 0   Huelle max +0 >=0: 6
  2 OW  :    36  max -7  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 OY  :    36  max -10  min -15  >=0: 0   Huelle max -5 >=0: 0
  2 VV  :    60  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    72  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    60  max -9  min -9  >=0: 0   Huelle max -5 >=0: 0
  2 WW  :    15  max -6  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    36  max -4  min -9  >=0: 0   Huelle max -4 >=0: 0
  2 YY  :    15  max -12  min -12  >=0: 0   Huelle max - >=0: 0
  3 BOO :     6  max -13  min -13  >=0: 0   Huelle max - >=0: 0
  3 BOW :    18  max -7  min -7  >=0: 0   Huelle max - >=0: 0
  3 BOY :    36  max -7  min -12  >=0: 0   Huelle max - >=0: 0
  3 BWW :     6  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  3 BWY :    36  max -1  min -6  >=0: 0   Huelle max - >=0: 0
  3 BYY :    30  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  3 OOO :    20  max -12  min -22  >=0: 0   Huelle max +0 >=0: 2
  3 OOV :   180  max -11  min -21  >=0: 0   Huelle max +0 >=0: 36
  3 OOW :    90  max -11  min -16  >=0: 0   Huelle max +0 >=0: 18
  3 OOY :    90  max -14  min -24  >=0: 0   Huelle max - >=0: 0
  3 OVV :   360  max -5  min -15  >=0: 0   Huelle max +0 >=0: 42
  3 OVW :   432  max -5  min -15  >=0: 0   Huelle max +0 >=0: 30
  3 OVY :   360  max -8  min -18  >=0: 0   Huelle max -4 >=0: 0
  3 OWW :    90  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   216  max -8  min -18  >=0: 0   Huelle max -3 >=0: 0
  3 OYY :    90  max -11  min -16  >=0: 0   Huelle max - >=0: 0
  3 VVV :   160  max -4  min -9  >=0: 0   Huelle max +0 >=0: 20
  3 VVW :   354  max -4  min -9  >=0: 0   Huelle max +0 >=0: 18
  3 VVY :   240  max -7  min -12  >=0: 0   Huelle max -4 >=0: 0
  3 VWW :   156  max -4  min -9  >=0: 0   Huelle max +0 >=0: 6
  3 VWY :   348  max -7  min -12  >=0: 0   Huelle max -3 >=0: 0
  3 VYY :   120  max -10  min -15  >=0: 0   Huelle max - >=0: 0
  3 WWW :    18  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  3 WWY :    78  max -2  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 WYY :    84  max -10  min -15  >=0: 0   Huelle max - >=0: 0
  3 YYY :    20  max -8  min -18  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 15/3 (B0-2), schlechteste 1/2 (O7)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 1 Zeilen
  B0-2+B3-5                       30 0 6 0 k=6 +0 H=30 +0
M_k exakt (k=1..3): flatV=[1, 12, 54, 110] flatW=[1, 6, 15, 20]
  k=1: M_k=4 (5k=5, -1)  V=<1,0,0,0,0,0>  W=<1,0,0,0,0,0>  getoetet=[1, 2, 8, 13]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=2 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,0,0;0,1,0,0,0,0>  W=<1,0,0,0,0,0;0,1,0,0,0,0>  getoetet=[1, 2, 3, 4, 7, 8, 9, 11, 13]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=4 Block=nein
  k=3: M_k=15 (5k=15, +0)  V=<1,0,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0>  W=<1,0,0,0,0,0;0,1,0,0,0,0;0,0,1,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
        |A(V)|=15 |B(W)|=15 Omega=3 Y=12 sum eW=6 Block=ja
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 10 (+0)  k=3: 15 (+0)

=== 3x2x7-r35-hk71  [Datei]  m=7 r=35  Quelle: verfahren/3x2x7-r35-hk71.json
Brent: 1764 Gleichungen, verletzt 0
|Y|=28 |Omega|=7  Delta_A=0 Delta_B=0 Delta_C=8  5m-r=0
Gram: N=42 idempotent=True rk Gamma=42 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 1225
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=8
Termprofil (Typ, eV, eW): Anzahl  O,0,0:7  Y,0,0:20  Y,0,1:8
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 4, 4, 4, 4])  O: 7 (Groessen [1, 1, 1, 1, 1, 1, 1])  V: 14 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 7 (Groessen [2, 2, 2, 3, 3, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[5, 6, 13, 14] J=[]
  Y010           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y011           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[9, 10, 18, 20] J=[]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  Y101           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 35] J=[]
  Y110           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[7, 8, 15, 17] J=[]
  Y111           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[11, 12, 21, 23] J=[]
  Y112           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[30, 32] J=[]
  Y121           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 26] J=[]
  Y122           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[27, 29] J=[]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O19            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[19]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O28            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[28]
  O31            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[31]
  O34            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[34]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[13, 14] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[11, 12] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[30, 32] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[9, 10] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[27, 29] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 26] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[21, 23] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 20] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 35] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[15, 17] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[32] J=[33]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[27] J=[30]
  W3             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[9] J=[26, 29]
  W5             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[7] J=[21, 24]
  W6             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[20, 23]
  W7             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[3] J=[15, 18]
  W9             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[17] J=[35]
Vereinigungen von 2 bis 3 Gruppen: 5071 verschiedene Mitgliedermengen, 4068 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    21  max -13  min -18  >=0: 0   Huelle max -3 >=0: 0
  2 OV  :    56  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :    49  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    70  max -7  min -15  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    24  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    56  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    72  max -6  min -9  >=0: 0   Huelle max -1 >=0: 0
  2 WW  :    21  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    70  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    45  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 OOO :    35  max -17  min -27  >=0: 0   Huelle max -3 >=0: 0
  3 OOV :   168  max -11  min -21  >=0: 0   Huelle max -2 >=0: 0
  3 OOW :   147  max -10  min -21  >=0: 0   Huelle max -2 >=0: 0
  3 OOY :   210  max -9  min -24  >=0: 0   Huelle max -1 >=0: 0
  3 OVV :   168  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :   392  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :   504  max -5  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :   147  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   490  max -4  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   315  max -5  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :    32  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :   168  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :   192  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :   161  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :   503  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :   288  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    35  max -3  min -8  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   200  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   312  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   120  max -4  min -18  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y010+W7), schlechteste 1/2 (O16)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..4): flatV=[1, 14, 77, 210, 294] flatW=[1, 9, 37, 86, 111]
  k=1: M_k=4 (5k=5, -1)  V=<1,0,0,0,0,0,0>  W=<1,0,0,0,0,0,0>  getoetet=[1, 2, 17, 35]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=1 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,0,0,0;0,1,0,0,0,0,0>  W=<1,0,0,0,0,0,0;0,1,0,0,0,0,0>  getoetet=[1, 2, 3, 4, 15, 16, 17, 18, 35]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=2 Block=nein
  k=3: M_k=14 (5k=15, -1)  V=<1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0>  W=<1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 15, 16, 17, 18, 19, 20, 23, 35]
        |A(V)|=12 |B(W)|=12 Omega=2 Y=12 sum eW=3 Block=nein
  k=4: M_k=19 (5k=20, -1)  V=<1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0;0,0,0,1,0,0,0>  W=<1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0;0,0,0,1,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 35]
        |A(V)|=17 |B(W)|=17 Omega=3 Y=16 sum eW=4 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)  k=3: 14 (-1)  k=4: 19 (-1)

=== 3x2x8-r40-hk71  [Datei]  m=8 r=40  Quelle: verfahren/3x2x8-r40-hk71.json
Brent: 2304 Gleichungen, verletzt 0
|Y|=32 |Omega|=8  Delta_A=0 Delta_B=0 Delta_C=6  5m-r=0
Gram: N=48 idempotent=True rk Gamma=48 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 1600
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=6
Termprofil (Typ, eV, eW): Anzahl  O,0,0:8  Y,0,0:27  Y,0,1:4  Y,0,2:1
Gruppen: Y: 9 (Groessen [2, 2, 2, 2, 4, 4, 4, 6, 6])  O: 8 (Groessen [1, 1, 1, 1, 1, 1, 1, 1])  V: 16 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 8 (Groessen [3, 3, 3, 3, 3, 3, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 7 0 1  I=[5, 6, 11, 12, 38, 39] J=[]
  Y01-1          6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 6 0 0  I=[20, 21, 30, 31, 36, 37] J=[]
  Y010           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[3, 4, 9, 10] J=[]
  Y1-10          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[18, 19, 26, 27] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 25] J=[]
  Y100           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[1, 2, 7, 8] J=[]
  Y101           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[15, 16] J=[]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[32, 33] J=[]
  Y110           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[13, 14] J=[]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O23            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[23]
  O28            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[28]
  O29            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[29]
  O34            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[34]
  O35            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[35]
  O40            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[40]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[15, 16] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[13, 14] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[36, 37] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[32, 33] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[11, 12] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[30, 31] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[26, 27] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[7, 8] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[5, 6] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 25] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[3, 4] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[38, 39] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V16            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  W1             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[15] J=[37, 39]
  W2             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[13] J=[32, 36]
  W3             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[11] J=[31, 33]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[9] J=[26, 30]
  W5             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[7] J=[25, 27]
  W7             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[20, 24]
  W8             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[3] J=[19, 21]
  W11            3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[1] J=[18, 38]
Vereinigungen von 2 bis 3 Gruppen: 7896 verschiedene Mitgliedermengen, 3584 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    28  max -13  min -18  >=0: 0   Huelle max -3 >=0: 0
  2 OV  :    96  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :    64  max -6  min -11  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    72  max -7  min -18  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    63  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    96  max -1  min -5  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    96  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    28  max -4  min -4  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    72  max -1  min -11  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    36  max -6  min -18  >=0: 0   Huelle max -2 >=0: 0
  3 OOO :    56  max -17  min -27  >=0: 0   Huelle max -3 >=0: 0
  3 OOV :   336  max -11  min -21  >=0: 0   Huelle max -2 >=0: 0
  3 OOW :   224  max -10  min -20  >=0: 0   Huelle max -2 >=0: 0
  3 OOY :   252  max -9  min -24  >=0: 0   Huelle max -1 >=0: 0
  3 OVV :   504  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :   768  max -4  min -14  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :   768  max -5  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :   224  max -3  min -13  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   576  max -4  min -20  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   288  max -5  min -22  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :   188  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :   504  max -4  min -8  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :   447  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :   328  max -3  min -7  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :   768  max -4  min -14  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :   336  max -4  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    56  max -6  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   250  max -2  min -13  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   288  max -4  min -20  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :    84  max -8  min -21  >=0: 0   Huelle max -2 >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y10-1+W5), schlechteste 1/2 (O17)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..5): flatV=[1, 16, 104, 352, 660, 672] flatW=[1, 11, 59, 182, 344, 382]
  k=1: M_k=4 (5k=5, -1)  V=<1,0,0,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0>  getoetet=[1, 2, 18, 38]
        |A(V)|=2 |B(W)|=3 Omega=0 Y=4 sum eW=2 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0>  getoetet=[1, 2, 3, 4, 17, 18, 19, 21, 38]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=2 Block=nein
  k=3: M_k=14 (5k=15, -1)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 17, 18, 19, 20, 21, 22, 24, 38]
        |A(V)|=12 |B(W)|=12 Omega=2 Y=12 sum eW=2 Block=nein
  k=4: M_k=19 (5k=20, -1)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 17, 18, 19, 20, 21, 22, 23, 24, 25, 27, 38]
        |A(V)|=17 |B(W)|=17 Omega=3 Y=16 sum eW=2 Block=nein
  k=5: M_k=24 (5k=25, -1)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 30, 38]
        |A(V)|=22 |B(W)|=22 Omega=4 Y=20 sum eW=3 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)  k=3: 14 (-1)  k=4: 19 (-1)  k=5: 24 (-1)

=== 3x2x5-r25-s422e  [Datei, Flip-Suche]  m=5 r=25  Quelle: versuche/s4-spurB-r4/daten/3x2x5-r25-s422e.json
Brent: 900 Gleichungen, verletzt 0
|Y|=20 |Omega|=5  Delta_A=0 Delta_B=0 Delta_C=6  5m-r=0
Gram: N=30 idempotent=True rk Gamma=30 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 625
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=6
Termprofil (Typ, eV, eW): Anzahl  O,0,0:5  Y,0,0:15  Y,0,1:4  Y,0,2:1
Gruppen: Y: 7 (Groessen [2, 2, 2, 2, 4, 4, 4])  O: 5 (Groessen [1, 1, 1, 1, 1])  V: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 6 (Groessen [2, 2, 2, 2, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[9, 11, 20, 21] J=[]
  Y010           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[1, 2, 7, 13] J=[]
  Y011           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 15] J=[]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[6, 8] J=[]
  Y101           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[12, 18] J=[]
  Y110           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 23] J=[]
  Y111           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[3, 10, 22, 24] J=[]
  O5             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[5]
  O14            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[14]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O19            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[19]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 15] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[3, 24] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[6, 8] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[10, 22] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 23] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[12, 18] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[7, 13] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 11] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[1, 2] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[2] J=[17]
  W2             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[7, 24]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[22]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[3] J=[6, 20]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[13] J=[23]
  W7             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[1] J=[21]
Vereinigungen von 2 bis 3 Gruppen: 2069 verschiedene Mitgliedermengen, 1585 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    10  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  2 OV  :    30  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :    30  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    35  max -5  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 VV  :    12  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    36  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    36  max -6  min -9  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    15  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    42  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    21  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 OOO :    10  max -17  min -22  >=0: 0   Huelle max - >=0: 0
  3 OOV :    60  max -11  min -21  >=0: 0   Huelle max - >=0: 0
  3 OOW :    60  max -10  min -20  >=0: 0   Huelle max - >=0: 0
  3 OOY :    70  max -9  min -21  >=0: 0   Huelle max - >=0: 0
  3 OVV :    60  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :   180  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :   180  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :    75  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   210  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   105  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :     8  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :    70  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :    60  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :    78  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :   210  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :    90  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    20  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :    99  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   122  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :    35  max -7  min -15  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y011+W2), schlechteste 1/2 (O5)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..2): flatV=[1, 10, 35] flatW=[1, 7, 18]
  k=1: M_k=4 (5k=5, -1)  V=<1,1,1,1,1>  W=<0,1,0,-1,-1>  getoetet=[1, 2, 9, 22]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=0 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,0;0,1,1,0,1>  W=<1,0,0,1,-1;0,1,0,-1,0>  getoetet=[1, 3, 5, 6, 8, 12, 18, 20, 21]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=3 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)

=== 3x2x7-r35-s422a  [Datei, Flip-Suche]  m=7 r=35  Quelle: versuche/s4-spurB-r4/daten/3x2x7-r35-s422a.json
Brent: 1764 Gleichungen, verletzt 0
|Y|=27 |Omega|=8  Delta_A=1 Delta_B=1 Delta_C=31  5m-r=0
Gram: N=43 idempotent=True rk Gamma=42 rk(I-Gamma)=1
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 108 von 1225
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=30
Termprofil (Typ, eV, eW): Anzahl  O,0,0:7  O,0,1:1  Y,0,0:7  Y,0,1:11  Y,0,2:9
Gruppen: Y: 7 (Groessen [1, 4, 4, 4, 4, 4, 6])  O: 8 (Groessen [1, 1, 1, 1, 1, 1, 1, 1])  V: 6 (Groessen [2, 2, 2, 2, 2, 3])  W: 2 (Groessen [2, 2])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[5, 7, 16, 27] J=[]
  Y010           4 3 0 0 k=3 -11 H=7 -8 | 3 4 3 k_c=2 | 3 6 0 2  I=[14, 19, 29, 31] J=[]
  Y011           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[4, 8, 10, 26] J=[]
  Y1-1-1         4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[20, 21, 24, 35] J=[]
  Y1-10          1 1 0 0 k=1 -4 H=3 -2 | 1 1 1 k_c=1 | 1 1 0 0  I=[3] J=[]
  Y10-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[12, 13, 25, 28] J=[]
  Y100           6 3 0 0 k=3 -9 H=7 -8 | 3 6 3 k_c=3 | 3 7 0 1  I=[1, 2, 11, 17, 18, 23] J=[]
  O6             1 0 2 0 k=2 -9 H=3 -7 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[6]
  O9             1 2 0 0 k=2 -9 H=4 -6 | 2 2 2 k_c=2 | 2 3 0 1  I=[9] J=[]
  O15            1 0 2 0 k=2 -9 H=3 -7 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  O22            1 0 2 0 k=2 -9 H=2 -8 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O30            1 2 0 0 k=2 -9 H=5 -5 | 2 2 2 k_c=2 | 2 2 0 0  I=[30] J=[]
  O32            1 0 2 0 k=2 -9 H=5 -5 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[32]
  O33            1 0 2 0 k=2 -9 H=2 -8 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[33]
  O34            1 0 2 0 k=2 -9 H=4 -6 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[34]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 4 0 2  I=[12, 25] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 10] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[8, 26] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 5 0 3  I=[20, 24] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 5 0 3  I=[5, 16] J=[]
  V15            3 1 0 0 k=1 -2 H=3 -2 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 3, 18] J=[]
  W3             2 0 1 0 k=1 -3 H=2 -3 | 2 1 1 k_c=1 | 2 1 0 0  I=[] J=[27, 31]
  W5             2 1 0 0 k=1 -3 H=3 -2 | 1 1 1 k_c=1 | 1 1 0 0  I=[1, 3] J=[]
Vereinigungen von 2 bis 3 Gruppen: 1789 verschiedene Mitgliedermengen, 235 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    28  max -8  min -18  >=0: 0   Huelle max -3 >=0: 0
  2 OV  :    48  max -6  min -12  >=0: 0   Huelle max -3 >=0: 0
  2 OW  :    16  max -7  min -12  >=0: 0   Huelle max -4 >=0: 0
  2 OY  :    56  max -8  min -15  >=0: 0   Huelle max -4 >=0: 0
  2 VV  :    14  max -5  min -6  >=0: 0   Huelle max -5 >=0: 0
  2 VW  :    11  max +0  min -6  >=0: 1   Huelle max +0 >=0: 1
  2 VY  :    35  max -2  min -14  >=0: 0   Huelle max -1 >=0: 0
  2 WW  :     1  max -1  min -1  >=0: 0   Huelle max +0 >=0: 1
  2 WY  :    12  max -2  min -10  >=0: 0   Huelle max +0 >=0: 1
  2 YY  :    21  max -5  min -17  >=0: 0   Huelle max -4 >=0: 0
  3 OOO :    56  max -12  min -27  >=0: 0   Huelle max -5 >=0: 0
  3 OOV :   168  max -6  min -21  >=0: 0   Huelle max -3 >=0: 0
  3 OOW :    56  max -11  min -21  >=0: 0   Huelle max -5 >=0: 0
  3 OOY :   196  max -9  min -24  >=0: 0   Huelle max -4 >=0: 0
  3 OVV :   112  max -4  min -15  >=0: 0   Huelle max -2 >=0: 0
  3 OVW :    88  max -4  min -15  >=0: 0   Huelle max -2 >=0: 0
  3 OVY :   280  max -6  min -18  >=0: 0   Huelle max -2 >=0: 0
  3 OWW :     8  max -5  min -10  >=0: 0   Huelle max -2 >=0: 0
  3 OWY :    96  max -6  min -18  >=0: 0   Huelle max -2 >=0: 0
  3 OYY :   168  max -7  min -21  >=0: 0   Huelle max -4 >=0: 0
  3 VVV :    16  max -8  min -9  >=0: 0   Huelle max -4 >=0: 0
  3 VVW :    23  max -3  min -9  >=0: 0   Huelle max -3 >=0: 0
  3 VVY :    65  max -5  min -17  >=0: 0   Huelle max -4 >=0: 0
  3 VWW :     5  max -4  min -4  >=0: 0   Huelle max -3 >=0: 0
  3 VWY :    55  max -5  min -13  >=0: 0   Huelle max -3 >=0: 0
  3 VYY :    85  max -8  min -20  >=0: 0   Huelle max -5 >=0: 0
  3 WWY :     5  max -7  min -8  >=0: 0   Huelle max -6 >=0: 0
  3 WYY :    30  max -6  min -16  >=0: 0   Huelle max -6 >=0: 0
  3 YYY :    35  max -11  min -23  >=0: 0   Huelle max -6 >=0: 0
Gruppenrate |IuJ|/kappa: beste 5/1 (V15+W3), schlechteste 1/2 (O6)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 1 Zeilen
  V15+W3                           5 1 1 1 k=1 +0 H=5 +0
M_k exakt (k=1..4): flatV=[1, 20, 183, 956, 2935] flatW=[1, 5, 21, 57, 91]
  k=1: M_k=5 (5k=5, +0)  V=<1,1,1,1,0,0,0>  W=<1,0,-1,1,1,1,-1>  getoetet=[1, 3, 18, 27, 31]
        |A(V)|=3 |B(W)|=2 Omega=0 Y=5 sum eW=1 Block=nein
  k=2: M_k=8 (5k=10, -2)  V=<1,0,0,1,0,0,1;0,1,1,0,0,0,-1>  W=<1,0,-1,1,1,0,0;0,0,0,0,0,1,-1>  getoetet=[1, 3, 8, 18, 26, 27, 31, 35]
        |A(V)|=5 |B(W)|=3 Omega=0 Y=8 sum eW=2 Block=nein
  k=3: M_k=13 (5k=15, -2)  V=<1,1,0,0,1,0,0;0,0,1,1,-1,0,0;0,0,0,0,0,1,1>  W=<1,0,-1,0,0,1,-1;0,2,-3,0,-3,3,-1;0,0,0,1,1,0,0>  getoetet=[1, 3, 7, 10, 11, 12, 18, 22, 25, 27, 31, 32, 33]
        |A(V)|=8 |B(W)|=5 Omega=3 Y=10 sum eW=8 Block=nein
  k=4: M_k=19 (5k=20, -1)  V=<2,0,0,2,-1,0,2;0,2,0,-2,3,0,-2;0,0,1,1,-1,0,0;0,0,0,0,0,1,1>  W=<3,0,0,-2,3,0,2;0,1,0,-2,-1,0,2;0,0,3,-5,0,0,2;0,0,0,0,0,1,-1>  getoetet=[1, 3, 5, 6, 7, 8, 11, 12, 14, 18, 21, 22, 25, 26, 27, 31, 32, 34, 35]
        |A(V)|=10 |B(W)|=9 Omega=4 Y=15 sum eW=12 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 5 (+0)  k=2: 8 (-2)  k=3: 13 (-2)  k=4: 19 (-1)

=== 3x2x5-r25-nf-hk71  [Datei, Basiswechsel]  m=5 r=25  Quelle: versuche/s4-spurB-r3/daten/3x2x5-r25-nf-hk71.json
Brent: 900 Gleichungen, verletzt 0
|Y|=20 |Omega|=5  Delta_A=0 Delta_B=0 Delta_C=9  5m-r=0
Gram: N=30 idempotent=True rk Gamma=30 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 625
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=9
Termprofil (Typ, eV, eW): Anzahl  O,0,0:5  Y,0,0:12  Y,0,1:7  Y,0,2:1
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  O: 5 (Groessen [1, 1, 1, 1, 1])  V: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 5 (Groessen [2, 2, 2, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y59-3          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  Y825-23        2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y9-531         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  Y10-310        2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  Y15-5755       2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  Y17208         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  Y23-3232       2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  Y31-79         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  Y32-3763       2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  Y481317        2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
Vereinigungen von 2 bis 3 Gruppen: 1316 verschiedene Mitgliedermengen, 3179 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    10  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  2 OW  :    25  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    50  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    10  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    50  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    45  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 OOO :    10  max -17  min -22  >=0: 0   Huelle max - >=0: 0
  3 OOW :    50  max -10  min -20  >=0: 0   Huelle max - >=0: 0
  3 OOY :   100  max -11  min -21  >=0: 0   Huelle max - >=0: 0
  3 OWW :    50  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   250  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   225  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    10  max -3  min -8  >=0: 0   Huelle max -3 >=0: 0
  3 WWY :    89  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   222  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   120  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y59-3+W1), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..2): flatV=[1, 10, 35] flatW=[1, 5, 11]
  k=1: M_k=4 (5k=5, -1)  V=<31,0,-128,128,-92>  W=<1,0,0,0,0>  getoetet=[1, 2, 12, 23]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=2 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<31,0,-128,128,-92;0,31,-92,100,32>  W=<1,0,0,0,0;0,1,0,0,0>  getoetet=[1, 2, 3, 4, 11, 12, 13, 15, 23]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=4 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)

=== 3x2x7-r35-nf-hk71  [Datei, Basiswechsel]  m=7 r=35  Quelle: versuche/s4-spurB-r3/daten/3x2x7-r35-nf-hk71.json
Brent: 1764 Gleichungen, verletzt 0
|Y|=28 |Omega|=7  Delta_A=0 Delta_B=0 Delta_C=8  5m-r=0
Gram: N=42 idempotent=True rk Gamma=42 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 1225
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=8
Termprofil (Typ, eV, eW): Anzahl  O,0,0:7  Y,0,0:20  Y,0,1:8
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 4, 4, 4, 4])  O: 7 (Groessen [1, 1, 1, 1, 1, 1, 1])  V: 14 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 7 (Groessen [2, 2, 2, 3, 3, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y3-2612        2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 35] J=[]
  Y3477          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[30, 32] J=[]
  Y5-22-30       2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[27, 29] J=[]
  Y825-23        2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y9-531         4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[9, 10, 18, 20] J=[]
  Y11-1-11       2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 26] J=[]
  Y14-271        4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[11, 12, 21, 23] J=[]
  Y17208         4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[5, 6, 13, 14] J=[]
  Y23-3232       2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  Y31-79         4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[7, 8, 15, 17] J=[]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O19            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[19]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O28            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[28]
  O31            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[31]
  O34            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[34]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[11, 12] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[30, 32] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[13, 14] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[27, 29] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[9, 10] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 26] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[21, 23] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 20] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 35] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[15, 17] J=[]
  W1             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[7] J=[21, 24]
  W2             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[20, 23]
  W3             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[3] J=[15, 18]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[32] J=[33]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[17] J=[35]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[27] J=[30]
  W7             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[9] J=[26, 29]
Vereinigungen von 2 bis 3 Gruppen: 5071 verschiedene Mitgliedermengen, 4068 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    21  max -13  min -18  >=0: 0   Huelle max -3 >=0: 0
  2 OV  :    56  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :    49  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    70  max -7  min -15  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    24  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    56  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    72  max -6  min -9  >=0: 0   Huelle max -1 >=0: 0
  2 WW  :    21  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    70  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    45  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 OOO :    35  max -17  min -27  >=0: 0   Huelle max -3 >=0: 0
  3 OOV :   168  max -11  min -21  >=0: 0   Huelle max -2 >=0: 0
  3 OOW :   147  max -10  min -21  >=0: 0   Huelle max -2 >=0: 0
  3 OOY :   210  max -9  min -24  >=0: 0   Huelle max -1 >=0: 0
  3 OVV :   168  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :   392  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :   504  max -5  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :   147  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   490  max -4  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   315  max -5  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :    32  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :   168  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :   192  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :   161  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :   503  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :   288  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    35  max -3  min -8  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   200  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   312  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   120  max -4  min -18  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y5-22-30+W7), schlechteste 1/2 (O16)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..4): flatV=[1, 14, 77, 210, 294] flatW=[1, 9, 37, 86, 111]
  k=1: M_k=4 (5k=5, -1)  V=<2,0,0,0,-32,32,-23>  W=<1,0,0,0,0,0,0>  getoetet=[1, 2, 17, 35]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=1 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<2,0,0,0,-32,32,-23;0,2,0,0,23,-25,-8>  W=<1,0,0,0,0,0,0;0,1,0,0,0,0,0>  getoetet=[1, 2, 3, 4, 15, 16, 17, 18, 35]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=2 Block=nein
  k=3: M_k=14 (5k=15, -1)  V=<2,0,0,0,-32,32,-23;0,2,0,0,23,-25,-8;0,0,2,0,8,20,17>  W=<1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 15, 16, 17, 18, 19, 20, 23, 35]
        |A(V)|=12 |B(W)|=12 Omega=2 Y=12 sum eW=3 Block=nein
  k=4: M_k=19 (5k=20, -1)  V=<2,0,0,0,-32,32,-23;0,2,0,0,23,-25,-8;0,0,2,0,8,20,17;0,0,0,2,-9,7,-31>  W=<1,0,0,0,0,0,0;0,1,0,0,0,0,0;0,0,1,0,0,0,0;0,0,0,1,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 35]
        |A(V)|=17 |B(W)|=17 Omega=3 Y=16 sum eW=4 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)  k=3: 14 (-1)  k=4: 19 (-1)

=== hk45  [Datei, direkte Summe]  m=9 r=45  Quelle: erkundung/char2-fallA/suche/hk45.json
Brent: 2916 Gleichungen, verletzt 0
|Y|=36 |Omega|=9  Delta_A=0 Delta_B=0 Delta_C=18  5m-r=0
Gram: N=54 idempotent=True rk Gamma=54 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 2025
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=18
Termprofil (Typ, eV, eW): Anzahl  O,0,0:9  Y,0,0:18  Y,0,1:18
Gruppen: Y: 6 (Groessen [6, 6, 6, 6, 6, 6])  O: 9 (Groessen [1, 1, 1, 1, 1, 1, 1, 1, 1])  V: 18 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 9 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2])  B: 3 (Groessen [15, 15, 15])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 9 0 3  I=[5, 6, 20, 21, 35, 36] J=[]
  Y01-1          6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 6 0 0  I=[10, 11, 25, 26, 40, 41] J=[]
  Y010           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 9 0 3  I=[3, 4, 18, 19, 33, 34] J=[]
  Y1-10          6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 6 0 0  I=[8, 9, 23, 24, 38, 39] J=[]
  Y10-1          6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 6 0 0  I=[13, 14, 28, 29, 43, 44] J=[]
  Y100           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 9 0 3  I=[1, 2, 16, 17, 31, 32] J=[]
  O7             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[7]
  O12            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12]
  O15            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O27            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[27]
  O30            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[30]
  O37            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[37]
  O42            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[42]
  O45            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[45]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[35, 36] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[40, 41] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[33, 34] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[43, 44] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[31, 32] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[38, 39] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[20, 21] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[25, 26] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[18, 19] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[28, 29] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[16, 17] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V16            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  V17            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V18            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[40] J=[44]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[39] J=[41]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[38] J=[43]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[25] J=[29]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[24] J=[26]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[23] J=[28]
  W7             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[10] J=[14]
  W8             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[11]
  W9             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[8] J=[13]
  B0-2          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
  B3-5          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
  B6-8          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45]
Vereinigungen von 2 bis 3 Gruppen: 12912 verschiedene Mitgliedermengen, 2268 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     3  max +0  min +0  >=0: 3   Huelle max +0 >=0: 3
  2 BO  :    18  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  2 BV  :    36  max -3  min -3  >=0: 0   Huelle max -3 >=0: 0
  2 BW  :    18  max -3  min -3  >=0: 0   Huelle max -2 >=0: 0
  2 BY  :    18  max -6  min -6  >=0: 0   Huelle max -6 >=0: 0
  2 OO  :    36  max -13  min -18  >=0: 0   Huelle max +0 >=0: 9
  2 OV  :   162  max -7  min -12  >=0: 0   Huelle max +0 >=0: 9
  2 OW  :    81  max -7  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 OY  :    54  max -13  min -18  >=0: 0   Huelle max -6 >=0: 0
  2 VV  :   153  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :   162  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    90  max -12  min -12  >=0: 0   Huelle max -8 >=0: 0
  2 WW  :    36  max -6  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    54  max -7  min -12  >=0: 0   Huelle max -7 >=0: 0
  2 YY  :    15  max -18  min -18  >=0: 0   Huelle max -6 >=0: 0
  3 BBB :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  3 BBO :     9  max -9  min -9  >=0: 0   Huelle max - >=0: 0
  3 BBW :     9  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  3 BBY :    18  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  3 BOO :    45  max -13  min -18  >=0: 0   Huelle max +0 >=0: 18
  3 BOV :   216  max -7  min -12  >=0: 0   Huelle max +0 >=0: 18
  3 BOW :   108  max -7  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 BOY :   108  max -10  min -15  >=0: 0   Huelle max -5 >=0: 0
  3 BVV :   180  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 BVW :   216  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BVY :   180  max -9  min -9  >=0: 0   Huelle max -5 >=0: 0
  3 BWW :    45  max -6  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BWY :   108  max -4  min -9  >=0: 0   Huelle max -4 >=0: 0
  3 BYY :    45  max -12  min -12  >=0: 0   Huelle max - >=0: 0
  3 OOO :    84  max -12  min -27  >=0: 0   Huelle max +0 >=0: 3
  3 OOV :   648  max -11  min -21  >=0: 0   Huelle max +0 >=0: 54
  3 OOW :   324  max -11  min -21  >=0: 0   Huelle max +0 >=0: 27
  3 OOY :   216  max -17  min -27  >=0: 0   Huelle max -5 >=0: 0
  3 OVV :  1377  max -5  min -15  >=0: 0   Huelle max +0 >=0: 63
  3 OVW :  1458  max -5  min -15  >=0: 0   Huelle max +0 >=0: 45
  3 OVY :   810  max -11  min -21  >=0: 0   Huelle max -5 >=0: 0
  3 OWW :   324  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   486  max -11  min -21  >=0: 0   Huelle max -4 >=0: 0
  3 OYY :   135  max -17  min -22  >=0: 0   Huelle max -5 >=0: 0
  3 VVV :   810  max -4  min -9  >=0: 0   Huelle max +0 >=0: 30
  3 VVW :  1368  max -4  min -9  >=0: 0   Huelle max +0 >=0: 27
  3 VVY :   630  max -10  min -15  >=0: 0   Huelle max -6 >=0: 0
  3 VWW :   621  max -4  min -9  >=0: 0   Huelle max +0 >=0: 9
  3 VWY :   792  max -10  min -15  >=0: 0   Huelle max -6 >=0: 0
  3 VYY :   180  max -16  min -21  >=0: 0   Huelle max -5 >=0: 0
  3 WWW :    81  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  3 WWY :   198  max -5  min -15  >=0: 0   Huelle max -5 >=0: 0
  3 WYY :   126  max -16  min -21  >=0: 0   Huelle max -5 >=0: 0
  3 YYY :    20  max -12  min -27  >=0: 0   Huelle max -3 >=0: 0
Gruppenrate |IuJ|/kappa: beste 15/3 (B0-2), schlechteste 1/2 (O7)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 4 Zeilen
  B0-2+B3-5                       30 0 6 0 k=6 +0 H=30 +0
  B0-2+B6-8                       30 0 6 0 k=6 +0 H=30 +0
  B3-5+B6-8                       30 0 6 0 k=6 +0 H=30 +0
  B0-2+B3-5+B6-8                  45 0 9 0 k=9 +0 H=45 +0

=== hk45_perturbed  [Datei, gestoert]  m=9 r=45  Quelle: erkundung/char2-fallA/suche/hk45_perturbed.json
Brent: 2916 Gleichungen, verletzt 6
  -> nicht exakt, ausgeschlossen
=== 3x2x5-r30-naiv  [Datei, Schulmethode]  m=5 r=30  Quelle: pruefer/abgleich/faelle/naiv-3x2x5/3x2x5-r30-naiv.json
Brent: 900 Gleichungen, verletzt 0
|Y|=30 |Omega|=0  Delta_A=0 Delta_B=0 Delta_C=0  5m-r=-5
Gram: N=30 idempotent=True rk Gamma=30 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 900
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=0
Termprofil (Typ, eV, eW): Anzahl  Y,0,0:30
Gruppen: Y: 3 (Groessen [10, 10, 10])  V: 5 (Groessen [6, 6, 6, 6, 6])  W: 5 (Groessen [6, 6, 6, 6, 6])  B: 5 (Groessen [6, 6, 6, 6, 6])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001          10 0 5 0 k=5 -15 H=30 +5 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[21, 22, 23, 24, 25, 26, 27, 28, 29, 30]
  Y010          10 0 5 0 k=5 -15 H=30 +5 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[11, 12, 13, 14, 15, 16, 17, 18, 19, 20]
  Y100          10 0 5 0 k=5 -15 H=30 +5 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5, 10, 15, 20, 25, 30]
  V2             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[4, 9, 14, 19, 24, 29]
  V3             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 8, 13, 18, 23, 28]
  V4             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[2, 7, 12, 17, 22, 27]
  V5             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 6, 11, 16, 21, 26]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5, 10, 15, 20, 25, 30]
  W2             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[4, 9, 14, 19, 24, 29]
  W3             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 8, 13, 18, 23, 28]
  W4             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[2, 7, 12, 17, 22, 27]
  W5             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 6, 11, 16, 21, 26]
  B0-0           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 6, 11, 16, 21, 26]
  B1-1           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[2, 7, 12, 17, 22, 27]
  B2-2           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 8, 13, 18, 23, 28]
  B3-3           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[4, 9, 14, 19, 24, 29]
  B4-4           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5, 10, 15, 20, 25, 30]
Vereinigungen von 2 bis 3 Gruppen: 84 verschiedene Mitgliedermengen, 885 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 VV  :    10  max +2  min +2  >=0: 10   Huelle max +2 >=0: 10
  2 VY  :    15  max -11  min -11  >=0: 0   Huelle max - >=0: 0
  2 YY  :     3  max -5  min -5  >=0: 0   Huelle max - >=0: 0
  3 VVV :    10  max +3  min +3  >=0: 10   Huelle max - >=0: 0
  3 VVY :    30  max -7  min -7  >=0: 0   Huelle max - >=0: 0
  3 VYY :    15  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  3 YYY :     1  max +5  min +5  >=0: 1   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 10/5 (Y001)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 21 Zeilen
  V1+V2                           12 0 2 0 k=2 +2 H=12 +2
  V1+V3                           12 0 2 0 k=2 +2 H=12 +2
  V1+V4                           12 0 2 0 k=2 +2 H=12 +2
  V1+V5                           12 0 2 0 k=2 +2 H=12 +2
  V2+V3                           12 0 2 0 k=2 +2 H=12 +2
  V2+V4                           12 0 2 0 k=2 +2 H=12 +2
  V2+V5                           12 0 2 0 k=2 +2 H=12 +2
  V3+V4                           12 0 2 0 k=2 +2 H=12 +2
  V3+V5                           12 0 2 0 k=2 +2 H=12 +2
  V4+V5                           12 0 2 0 k=2 +2 H=12 +2
  Y001+Y010+Y100                  30 0 5 0 k=5 +5 H=30 +5
  V1+V2+V3                        18 0 3 0 k=3 +3 H=18 +3
  V1+V2+V4                        18 0 3 0 k=3 +3 H=18 +3
  V1+V2+V5                        18 0 3 0 k=3 +3 H=18 +3
  V1+V3+V4                        18 0 3 0 k=3 +3 H=18 +3
  V1+V3+V5                        18 0 3 0 k=3 +3 H=18 +3
  V1+V4+V5                        18 0 3 0 k=3 +3 H=18 +3
  V2+V3+V4                        18 0 3 0 k=3 +3 H=18 +3
  V2+V3+V5                        18 0 3 0 k=3 +3 H=18 +3
  V2+V4+V5                        18 0 3 0 k=3 +3 H=18 +3
  V3+V4+V5                        18 0 3 0 k=3 +3 H=18 +3
M_k exakt (k=1..2): flatV=[1, 5, 10] flatW=[1, 5, 10]
  k=1: M_k=6 (5k=5, +1)  V=<1,0,0,0,0>  W=<1,0,0,0,0>  getoetet=[1, 6, 11, 16, 21, 26]
        |A(V)|=6 |B(W)|=6 Omega=0 Y=6 sum eW=0 Block=ja
  k=2: M_k=12 (5k=10, +2)  V=<1,0,0,0,0;0,1,0,0,0>  W=<1,0,0,0,0;0,1,0,0,0>  getoetet=[1, 2, 6, 7, 11, 12, 16, 17, 21, 22, 26, 27]
        |A(V)|=12 |B(W)|=12 Omega=0 Y=12 sum eW=0 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 6 (+1)  k=2: 12 (+2)

=== hk3  [Block]  m=3 r=15  Quelle: 3x2x6-r30-hk71, Produkte 1-15, Spalten 0-2
Brent: 324 Gleichungen, verletzt 0
|Y|=12 |Omega|=3  Delta_A=0 Delta_B=0 Delta_C=6  5m-r=0
Gram: N=18 idempotent=True rk Gamma=18 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 225
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=6
Termprofil (Typ, eV, eW): Anzahl  O,0,0:3  Y,0,0:6  Y,0,1:6
Gruppen: Y: 6 (Groessen [2, 2, 2, 2, 2, 2])  O: 3 (Groessen [1, 1, 1])  V: 6 (Groessen [2, 2, 2, 2, 2, 2])  W: 3 (Groessen [2, 2, 2])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  Y010           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  O7             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[7]
  O12            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12]
  O15            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[10] J=[14]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[11]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[8] J=[13]
Vereinigungen von 2 bis 3 Gruppen: 273 verschiedene Mitgliedermengen, 696 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :     3  max -13  min -13  >=0: 0   Huelle max - >=0: 0
  2 OW  :     9  max -7  min -7  >=0: 0   Huelle max - >=0: 0
  2 OY  :    18  max -7  min -12  >=0: 0   Huelle max - >=0: 0
  2 WW  :     3  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  2 WY  :    18  max -1  min -6  >=0: 0   Huelle max - >=0: 0
  2 YY  :    15  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  3 OOO :     1  max -12  min -12  >=0: 0   Huelle max - >=0: 0
  3 OOW :     9  max -11  min -11  >=0: 0   Huelle max - >=0: 0
  3 OOY :    18  max -11  min -11  >=0: 0   Huelle max - >=0: 0
  3 OWW :     9  max -5  min -5  >=0: 0   Huelle max - >=0: 0
  3 OWY :    54  max -5  min -10  >=0: 0   Huelle max - >=0: 0
  3 OYY :    45  max -5  min -10  >=0: 0   Huelle max - >=0: 0
  3 WWY :     9  max -4  min -9  >=0: 0   Huelle max - >=0: 0
  3 WYY :    42  max -4  min -9  >=0: 0   Huelle max - >=0: 0
  3 YYY :    20  max -4  min -9  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y001+W1), schlechteste 1/2 (O7)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen

=== strassen+4  [Block]  m=2 r=11  Quelle: Strassen (README 7) auf Zeilen 0,1 plus 4 Schulprodukte
Brent: 144 Gleichungen, verletzt 0
|Y|=10 |Omega|=1  Delta_A=0 Delta_B=0 Delta_C=0  5m-r=-1
Gram: N=12 idempotent=True rk Gamma=12 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 121
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=0
Termprofil (Typ, eV, eW): Anzahl  O,0,0:1  Y,0,0:10
Gruppen: Y: 4 (Groessen [2, 2, 2, 4])  O: 1 (Groessen [1])  V: 3 (Groessen [2, 4, 4])  W: 3 (Groessen [2, 4, 4])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 0 2 0 k=2 -6 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[8, 9, 10, 11]
  Y010           2 1 0 0 k=1 -3 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[2, 4] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[6, 7] J=[]
  Y100           2 1 0 0 k=1 -3 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[3, 5] J=[]
  O1             1 0 2 0 k=2 -9 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[1]
  V1             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[3, 5, 9, 11] J=[]
  V2             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[2, 4, 8, 10] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[6, 7] J=[]
  W1             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[3, 9, 11] J=[6]
  W2             2 1 1 1 k=1 -3 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[2] J=[5]
  W3             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[4, 8, 10] J=[7]
Vereinigungen von 2 bis 3 Gruppen: 96 verschiedene Mitgliedermengen, 124 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OV  :     2  max -5  min -5  >=0: 0   Huelle max - >=0: 0
  2 OW  :     3  max -5  min -7  >=0: 0   Huelle max - >=0: 0
  2 OY  :     4  max -5  min -7  >=0: 0   Huelle max - >=0: 0
  2 VV  :     1  max -2  min -2  >=0: 0   Huelle max - >=0: 0
  2 VW  :     4  max +0  min -2  >=0: 2   Huelle max - >=0: 0
  2 VY  :     4  max -4  min -4  >=0: 0   Huelle max - >=0: 0
  2 WW  :     3  max -2  min -4  >=0: 0   Huelle max - >=0: 0
  2 WY  :    12  max +0  min -6  >=0: 4   Huelle max - >=0: 0
  2 YY  :     6  max -4  min -6  >=0: 0   Huelle max - >=0: 0
  3 OVV :     1  max -1  min -1  >=0: 0   Huelle max - >=0: 0
  3 OVW :     4  max -1  min -4  >=0: 0   Huelle max - >=0: 0
  3 OVY :     4  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  3 OWW :     3  max -1  min -3  >=0: 0   Huelle max - >=0: 0
  3 OWY :    12  max -3  min -6  >=0: 0   Huelle max - >=0: 0
  3 OYY :     6  max -3  min -5  >=0: 0   Huelle max - >=0: 0
  3 VVY :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  3 VWY :     5  max -1  min -3  >=0: 0   Huelle max - >=0: 0
  3 VYY :     2  max -2  min -2  >=0: 0   Huelle max - >=0: 0
  3 WWY :     3  max -1  min -2  >=0: 0   Huelle max - >=0: 0
  3 WYY :    13  max -2  min -5  >=0: 0   Huelle max - >=0: 0
  3 YYY :     3  max -2  min -4  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 5/1 (Y010+W3), schlechteste 1/2 (O1)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 7 Zeilen
  Y010+W3                          5 1 1 1 k=1 +0 H=5 +0
  Y1-10+W1                         5 1 1 1 k=1 +0 H=5 +0
  Y1-10+W3                         5 1 1 1 k=1 +0 H=5 +0
  Y100+W1                          5 1 1 1 k=1 +0 H=5 +0
  V1+W2                            5 1 1 1 k=1 +0 H=5 +0
  V2+W2                            5 1 1 1 k=1 +0 H=5 +0
  Y1-10+V1+V2                     10 0 2 0 k=2 +0 H=11 +1

=== schul-1  [Block]  m=1 r=6  Quelle: Schulmethode, 6m Produkte
Brent: 36 Gleichungen, verletzt 0
|Y|=6 |Omega|=0  Delta_A=0 Delta_B=0 Delta_C=0  5m-r=-1
Gram: N=6 idempotent=True rk Gamma=6 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 36
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=0
Termprofil (Typ, eV, eW): Anzahl  Y,0,0:6
Gruppen: Y: 3 (Groessen [2, 2, 2])  V: 1 (Groessen [6])  W: 1 (Groessen [6])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           2 0 1 0 k=1 -3 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5, 6]
  Y010           2 0 1 0 k=1 -3 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 4]
  Y100           2 0 1 0 k=1 -3 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 2]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 2, 3, 4, 5, 6]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 2, 3, 4, 5, 6]
Vereinigungen von 2 bis 3 Gruppen: 3 verschiedene Mitgliedermengen, 17 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 YY  :     3  max -1  min -1  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 2/1 (Y001)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen

=== dual-321  [Block, Delta_A>0]  m=1 r=6  Quelle: duale Basis zu sechs Rang-eins-Matrizen
Brent: 36 Gleichungen, verletzt 0
|Y|=4 |Omega|=2  Delta_A=2 Delta_B=0 Delta_C=0  5m-r=-1
Gram: N=8 idempotent=True rk Gamma=6 rk(I-Gamma)=2
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 8 von 36
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=0
Termprofil (Typ, eV, eW): Anzahl  O,0,0:2  Y,0,0:4
Gruppen: Y: 3 (Groessen [1, 1, 2])  O: 2 (Groessen [1, 1])  V: 1 (Groessen [6])  W: 1 (Groessen [6])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           2 0 1 0 k=1 -3 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 6]
  Y01-1          1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5]
  Y10-1          1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[4]
  O1             1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1]
  O2             1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[2]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 2, 3, 4, 5, 6]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 2, 3, 4, 5, 6]
Vereinigungen von 2 bis 3 Gruppen: 20 verschiedene Mitgliedermengen, 36 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :     1  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  2 OY  :     6  max -2  min -3  >=0: 0   Huelle max - >=0: 0
  2 YY  :     3  max -2  min -3  >=0: 0   Huelle max - >=0: 0
  3 OOY :     3  max -1  min -2  >=0: 0   Huelle max - >=0: 0
  3 OYY :     6  max -1  min -2  >=0: 0   Huelle max - >=0: 0
  3 YYY :     1  max -1  min -1  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 1/1 (Y01-1)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen

=== hk3+st  [Summe]  m=5 r=26  Quelle: hk3 + strassen+4
Brent: 900 Gleichungen, verletzt 0
|Y|=22 |Omega|=4  Delta_A=0 Delta_B=0 Delta_C=6  5m-r=-1
Gram: N=30 idempotent=True rk Gamma=30 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 676
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=6
Termprofil (Typ, eV, eW): Anzahl  O,0,0:4  Y,0,0:16  Y,0,1:6
Gruppen: Y: 6 (Groessen [2, 2, 4, 4, 4, 6])  O: 4 (Groessen [1, 1, 1, 1])  V: 9 (Groessen [2, 2, 2, 2, 2, 2, 2, 4, 4])  W: 6 (Groessen [2, 2, 2, 2, 4, 4])  B: 2 (Groessen [11, 15])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           6 1 2 0 k=3 -9 H=13 -2 | 3 4 3 k_c=3 | 3 5 0 1  I=[5, 6] J=[23, 24, 25, 26]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  Y010           4 2 0 0 k=2 -6 H=6 -4 | 2 4 2 k_c=2 | 2 5 0 1  I=[3, 4, 17, 19] J=[]
  Y1-10          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[8, 9, 21, 22] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  Y100           4 2 0 0 k=2 -6 H=6 -4 | 2 4 2 k_c=2 | 2 5 0 1  I=[1, 2, 18, 20] J=[]
  O7             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[7]
  O12            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12]
  O15            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  O16            1 0 2 0 k=2 -9 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  V1             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 20, 24, 26] J=[]
  V2             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 19, 23, 25] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[21, 22] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  W1             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[18, 24, 26] J=[21]
  W2             2 1 1 1 k=1 -3 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[17] J=[20]
  W3             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[19, 23, 25] J=[22]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[10] J=[14]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[11]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[8] J=[13]
  B0-2          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
  B3-4          11 0 2 0 k=2 +1 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]
Vereinigungen von 2 bis 3 Gruppen: 1925 verschiedene Mitgliedermengen, 1351 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +1  min +1  >=0: 1   Huelle max - >=0: 0
  2 BO  :     4  max -8  min -9  >=0: 0   Huelle max - >=0: 0
  2 BV  :     2  max -1  min -1  >=0: 0   Huelle max - >=0: 0
  2 BW  :     6  max -1  min -3  >=0: 0   Huelle max - >=0: 0
  2 BY  :    10  max -2  min -6  >=0: 0   Huelle max - >=0: 0
  2 OO  :     6  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  2 OV  :    28  max -5  min -12  >=0: 0   Huelle max +1 >=0: 3
  2 OW  :    24  max -5  min -12  >=0: 0   Huelle max +1 >=0: 3
  2 OY  :    24  max -7  min -18  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    18  max -2  min -6  >=0: 0   Huelle max +1 >=0: 3
  2 VW  :    42  max +0  min -6  >=0: 6   Huelle max +1 >=0: 9
  2 VY  :    37  max -4  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    15  max -2  min -6  >=0: 0   Huelle max +1 >=0: 3
  2 WY  :    36  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    15  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOO :     3  max -12  min -12  >=0: 0   Huelle max - >=0: 0
  3 BOV :     2  max -5  min -5  >=0: 0   Huelle max - >=0: 0
  3 BOW :    12  max -5  min -7  >=0: 0   Huelle max - >=0: 0
  3 BOY :    22  max -5  min -11  >=0: 0   Huelle max - >=0: 0
  3 BVV :     1  max -2  min -2  >=0: 0   Huelle max - >=0: 0
  3 BVW :     4  max +0  min -2  >=0: 2   Huelle max - >=0: 0
  3 BVY :     4  max -4  min -4  >=0: 0   Huelle max - >=0: 0
  3 BWW :     6  max -2  min -5  >=0: 0   Huelle max - >=0: 0
  3 BWY :    30  max +0  min -6  >=0: 7   Huelle max - >=0: 0
  3 BYY :    21  max -4  min -6  >=0: 0   Huelle max - >=0: 0
  3 OOO :     4  max -12  min -22  >=0: 0   Huelle max - >=0: 0
  3 OOV :    42  max -11  min -21  >=0: 0   Huelle max - >=0: 0
  3 OOW :    36  max -11  min -16  >=0: 0   Huelle max - >=0: 0
  3 OOY :    36  max -11  min -19  >=0: 0   Huelle max - >=0: 0
  3 OVV :    72  max -1  min -15  >=0: 0   Huelle max +1 >=0: 3
  3 OVW :   168  max -1  min -15  >=0: 0   Huelle max +1 >=0: 9
  3 OVY :   148  max -5  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :    60  max -1  min -15  >=0: 0   Huelle max +1 >=0: 3
  3 OWY :   144  max -5  min -16  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :    60  max -5  min -16  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :    19  max +0  min -9  >=0: 1   Huelle max +1 >=0: 1
  3 VVW :   103  max -1  min -9  >=0: 0   Huelle max +1 >=0: 6
  3 VVY :    82  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :    88  max -2  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :   212  max -2  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :    78  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    18  max -5  min -9  >=0: 0   Huelle max - >=0: 0
  3 WWY :    78  max -1  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :    84  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :    20  max -7  min -15  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 11/2 (B3-4), schlechteste 1/2 (O7)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 17 Zeilen
  V1+W1                            5 1 1 1 k=1 +0 H=5 +0
  V1+W2                            5 1 1 1 k=1 +0 H=5 +0
  V2+W2                            5 1 1 1 k=1 +0 H=5 +0
  V2+W3                            5 1 1 1 k=1 +0 H=5 +0
  V3+W1                            5 1 1 1 k=1 +0 H=5 +0
  V3+W3                            5 1 1 1 k=1 +0 H=5 +0
  B0-2+B3-4                       26 0 5 0 k=5 +1 H=26 +1
  Y001+W4+B3-4                    15 1 3 1 k=3 +0 H=15 +0
  Y010+W3+B0-2                    20 1 4 1 k=4 +0 H=20 +0
  Y010+W5+B3-4                    15 1 3 1 k=3 +0 H=15 +0
  Y1-10+W1+B0-2                   20 1 4 1 k=4 +0 H=20 +0
  Y1-10+W3+B0-2                   20 1 4 1 k=4 +0 H=20 +0
  Y100+W1+B0-2                    20 1 4 1 k=4 +0 H=20 +0
  Y100+W6+B3-4                    15 1 3 1 k=3 +0 H=15 +0
  V1+V2+V3                        10 0 2 0 k=2 +0 H=11 +1
  V1+W2+B0-2                      20 1 4 1 k=4 +0 H=20 +0
  V2+W2+B0-2                      20 1 4 1 k=4 +0 H=20 +0
M_k exakt (k=1..2): flatV=[1, 9, 28] flatW=[1, 6, 13]
  k=1: M_k=5 (5k=5, +0)  V=<0,0,0,1,0>  W=<0,0,0,1,0>  getoetet=[17, 19, 22, 23, 25]
        |A(V)|=4 |B(W)|=4 Omega=0 Y=5 sum eW=0 Block=nein
  k=2: M_k=11 (5k=10, +1)  V=<0,0,0,1,0;0,0,0,0,1>  W=<0,0,0,1,0;0,0,0,0,1>  getoetet=[16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26]
        |A(V)|=11 |B(W)|=11 Omega=1 Y=10 sum eW=0 Block=ja
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 5 (+0)  k=2: 11 (+1)

=== st+st  [Summe]  m=4 r=22  Quelle: strassen+4 + strassen+4
Brent: 576 Gleichungen, verletzt 0
|Y|=20 |Omega|=2  Delta_A=0 Delta_B=0 Delta_C=0  5m-r=-2
Gram: N=24 idempotent=True rk Gamma=24 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 484
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=0
Termprofil (Typ, eV, eW): Anzahl  O,0,0:2  Y,0,0:20
Gruppen: Y: 4 (Groessen [4, 4, 4, 8])  O: 2 (Groessen [1, 1])  V: 6 (Groessen [2, 2, 4, 4, 4, 4])  W: 6 (Groessen [2, 2, 4, 4, 4, 4])  B: 2 (Groessen [11, 11])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           8 0 4 0 k=4 -12 H=22 +2 | 4 4 4 k_c=4 | 4 4 0 0  I=[] J=[8, 9, 10, 11, 19, 20, 21, 22]
  Y010           4 2 0 0 k=2 -6 H=8 -2 | 2 4 2 k_c=2 | 2 4 0 0  I=[2, 4, 13, 15] J=[]
  Y1-10          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[6, 7, 17, 18] J=[]
  Y100           4 2 0 0 k=2 -6 H=8 -2 | 2 4 2 k_c=2 | 2 4 0 0  I=[3, 5, 14, 16] J=[]
  O1             1 0 2 0 k=2 -9 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[1]
  O12            1 0 2 0 k=2 -9 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12]
  V1             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 16, 20, 22] J=[]
  V2             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 15, 19, 21] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 18] J=[]
  V4             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[3, 5, 9, 11] J=[]
  V5             4 1 0 0 k=1 -1 H=4 -1 | 1 2 1 k_c=1 | 1 2 0 0  I=[2, 4, 8, 10] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[6, 7] J=[]
  W1             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[14, 20, 22] J=[17]
  W2             2 1 1 1 k=1 -3 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[13] J=[16]
  W3             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[15, 19, 21] J=[18]
  W4             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[3, 9, 11] J=[6]
  W5             2 1 1 1 k=1 -3 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[2] J=[5]
  W6             4 1 1 1 k=1 -1 H=5 +0 | 2 1 1 k_c=1 | 2 1 0 0  I=[4, 8, 10] J=[7]
  B0-1          11 0 2 0 k=2 +1 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
  B2-3          11 0 2 0 k=2 +1 H=11 +1 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22]
Vereinigungen von 2 bis 3 Gruppen: 949 verschiedene Mitgliedermengen, 381 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +2  min +2  >=0: 1   Huelle max - >=0: 0
  2 BO  :     2  max -8  min -8  >=0: 0   Huelle max - >=0: 0
  2 BV  :     4  max +0  min +0  >=0: 4   Huelle max - >=0: 0
  2 BW  :     6  max +0  min -2  >=0: 4   Huelle max - >=0: 0
  2 BY  :     8  max -2  min -5  >=0: 0   Huelle max - >=0: 0
  2 OO  :     1  max -18  min -18  >=0: 0   Huelle max - >=0: 0
  2 OV  :    12  max -5  min -12  >=0: 0   Huelle max - >=0: 0
  2 OW  :    12  max -5  min -12  >=0: 0   Huelle max - >=0: 0
  2 OY  :     8  max -10  min -11  >=0: 0   Huelle max - >=0: 0
  2 VV  :    14  max -2  min -4  >=0: 0   Huelle max - >=0: 0
  2 VW  :    36  max +0  min -6  >=0: 12   Huelle max +0 >=0: 12
  2 VY  :    22  max -4  min -10  >=0: 0   Huelle max - >=0: 0
  2 WW  :    15  max -2  min -6  >=0: 0   Huelle max - >=0: 0
  2 WY  :    24  max -3  min -10  >=0: 0   Huelle max - >=0: 0
  2 YY  :     6  max -8  min -12  >=0: 0   Huelle max - >=0: 0
  3 BOV :     4  max -4  min -4  >=0: 0   Huelle max - >=0: 0
  3 BOW :     6  max -4  min -6  >=0: 0   Huelle max - >=0: 0
  3 BOY :     8  max -4  min -6  >=0: 0   Huelle max - >=0: 0
  3 BVV :     2  max -1  min -1  >=0: 0   Huelle max - >=0: 0
  3 BVW :     8  max +1  min -1  >=0: 4   Huelle max - >=0: 0
  3 BVY :     8  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  3 BWW :     6  max -1  min -3  >=0: 0   Huelle max - >=0: 0
  3 BWY :    24  max +1  min -5  >=0: 8   Huelle max - >=0: 0
  3 BYY :    12  max -3  min -5  >=0: 0   Huelle max - >=0: 0
  3 OOV :     6  max -14  min -16  >=0: 0   Huelle max - >=0: 0
  3 OOW :     6  max -14  min -16  >=0: 0   Huelle max - >=0: 0
  3 OOY :     4  max -10  min -14  >=0: 0   Huelle max - >=0: 0
  3 OVV :    28  max -1  min -13  >=0: 0   Huelle max - >=0: 0
  3 OVW :    72  max -1  min -15  >=0: 0   Huelle max - >=0: 0
  3 OVY :    44  max -6  min -13  >=0: 0   Huelle max - >=0: 0
  3 OWW :    30  max -1  min -13  >=0: 0   Huelle max - >=0: 0
  3 OWY :    48  max -6  min -13  >=0: 0   Huelle max - >=0: 0
  3 OYY :    12  max -7  min -11  >=0: 0   Huelle max - >=0: 0
  3 VVV :    16  max +0  min -5  >=0: 2   Huelle max - >=0: 0
  3 VVW :    74  max -1  min -7  >=0: 0   Huelle max - >=0: 0
  3 VVY :    44  max -3  min -10  >=0: 0   Huelle max - >=0: 0
  3 VWW :    70  max -1  min -9  >=0: 0   Huelle max - >=0: 0
  3 VWY :   116  max -1  min -10  >=0: 0   Huelle max - >=0: 0
  3 VYY :    26  max -6  min -10  >=0: 0   Huelle max - >=0: 0
  3 WWW :    18  max -3  min -7  >=0: 0   Huelle max - >=0: 0
  3 WWY :    52  max +0  min -12  >=0: 6   Huelle max - >=0: 0
  3 WYY :    30  max -6  min -11  >=0: 0   Huelle max - >=0: 0
  3 YYY :     4  max -4  min -8  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 11/2 (B0-1), schlechteste 1/2 (O1)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 41 Zeilen
  V1+W1                            5 1 1 1 k=1 +0 H=5 +0
  V1+W2                            5 1 1 1 k=1 +0 H=5 +0
  V1+B0-1                         15 1 2 0 k=3 +0 H=15 +0
  V2+W2                            5 1 1 1 k=1 +0 H=5 +0
  V2+W3                            5 1 1 1 k=1 +0 H=5 +0
  V2+B0-1                         15 1 2 0 k=3 +0 H=15 +0
  V3+W1                            5 1 1 1 k=1 +0 H=5 +0
  V3+W3                            5 1 1 1 k=1 +0 H=5 +0
  V4+W4                            5 1 1 1 k=1 +0 H=5 +0
  V4+W5                            5 1 1 1 k=1 +0 H=5 +0
  V4+B2-3                         15 1 2 0 k=3 +0 H=15 +0
  V5+W5                            5 1 1 1 k=1 +0 H=5 +0
  V5+W6                            5 1 1 1 k=1 +0 H=5 +0
  V5+B2-3                         15 1 2 0 k=3 +0 H=15 +0
  V6+W4                            5 1 1 1 k=1 +0 H=5 +0
  V6+W6                            5 1 1 1 k=1 +0 H=5 +0
  W1+B0-1                         15 1 3 1 k=3 +0 H=16 +1
  W3+B0-1                         15 1 3 1 k=3 +0 H=16 +1
  W4+B2-3                         15 1 3 1 k=3 +0 H=16 +1
  W6+B2-3                         15 1 3 1 k=3 +0 H=16 +1
  B0-1+B2-3                       22 0 4 0 k=4 +2 H=22 +2
  Y010+W3+W6                      10 2 2 2 k=2 +0 H=10 +0
  Y010+W3+B0-1                    16 1 3 1 k=3 +1 H=16 +1
  Y010+W6+B2-3                    16 1 3 1 k=3 +1 H=16 +1
  Y1-10+W1+W4                     10 2 2 2 k=2 +0 H=10 +0
  Y1-10+W1+W6                     10 2 2 2 k=2 +0 H=10 +0
  Y1-10+W1+B0-1                   16 1 3 1 k=3 +1 H=16 +1
  Y1-10+W3+W4                     10 2 2 2 k=2 +0 H=10 +0
  Y1-10+W3+W6                     10 2 2 2 k=2 +0 H=10 +0
  Y1-10+W3+B0-1                   16 1 3 1 k=3 +1 H=16 +1
  Y1-10+W4+B2-3                   16 1 3 1 k=3 +1 H=16 +1
  Y1-10+W6+B2-3                   16 1 3 1 k=3 +1 H=16 +1
  Y100+W1+W4                      10 2 2 2 k=2 +0 H=10 +0
  Y100+W1+B0-1                    16 1 3 1 k=3 +1 H=16 +1
  Y100+W4+B2-3                    16 1 3 1 k=3 +1 H=16 +1
  V1+V2+V3                        10 0 2 0 k=2 +0 H=11 +1
  V1+W2+B0-1                      16 1 3 1 k=3 +1 H=16 +1
  V2+W2+B0-1                      16 1 3 1 k=3 +1 H=16 +1
  V4+V5+V6                        10 0 2 0 k=2 +0 H=11 +1
  V4+W5+B2-3                      16 1 3 1 k=3 +1 H=16 +1
  V5+W5+B2-3                      16 1 3 1 k=3 +1 H=16 +1
M_k exakt (k=1..1): flatV=[1, 6] flatW=[1, 6]
  k=1: M_k=5 (5k=5, +0)  V=<1,0,0,0>  W=<1,0,0,0>  getoetet=[2, 4, 7, 8, 10]
        |A(V)|=4 |B(W)|=4 Omega=0 Y=5 sum eW=0 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 5 (+0)

=== hk3+sb1  [Summe]  m=4 r=21  Quelle: hk3 + schul-1
Brent: 576 Gleichungen, verletzt 0
|Y|=18 |Omega|=3  Delta_A=0 Delta_B=0 Delta_C=6  5m-r=-1
Gram: N=24 idempotent=True rk Gamma=24 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 441
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=6
Termprofil (Typ, eV, eW): Anzahl  O,0,0:3  Y,0,0:12  Y,0,1:6
Gruppen: Y: 6 (Groessen [2, 2, 2, 4, 4, 4])  O: 3 (Groessen [1, 1, 1])  V: 7 (Groessen [2, 2, 2, 2, 2, 2, 6])  W: 4 (Groessen [2, 2, 2, 6])  B: 2 (Groessen [6, 15])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[5, 6] J=[20, 21]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  Y010           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[3, 4] J=[18, 19]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  Y100           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[1, 2] J=[16, 17]
  O7             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[7]
  O12            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12]
  O15            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[16, 17, 18, 19, 20, 21]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[16, 17, 18, 19, 20, 21]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[10] J=[14]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[11]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[8] J=[13]
  B0-2          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
  B3-3           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[16, 17, 18, 19, 20, 21]
Vereinigungen von 2 bis 3 Gruppen: 590 verschiedene Mitgliedermengen, 1181 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BV  :     1  max +1  min +1  >=0: 1   Huelle max - >=0: 0
  2 BY  :     3  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  2 OO  :     3  max -13  min -13  >=0: 0   Huelle max - >=0: 0
  2 OV  :    12  max -7  min -12  >=0: 0   Huelle max - >=0: 0
  2 OW  :     9  max -7  min -7  >=0: 0   Huelle max - >=0: 0
  2 OY  :    18  max -7  min -15  >=0: 0   Huelle max - >=0: 0
  2 VV  :     3  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  2 VW  :    12  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    21  max -2  min -9  >=0: 0   Huelle max - >=0: 0
  2 WW  :     3  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  2 WY  :    18  max -2  min -9  >=0: 0   Huelle max -2 >=0: 0
  2 YY  :    15  max -6  min -9  >=0: 0   Huelle max - >=0: 0
  3 BYY :     3  max -1  min -1  >=0: 0   Huelle max - >=0: 0
  3 OOO :     1  max -12  min -12  >=0: 0   Huelle max - >=0: 0
  3 OOV :    12  max -11  min -12  >=0: 0   Huelle max - >=0: 0
  3 OOW :     9  max -11  min -11  >=0: 0   Huelle max - >=0: 0
  3 OOY :    18  max -11  min -14  >=0: 0   Huelle max - >=0: 0
  3 OVV :     9  max -5  min -10  >=0: 0   Huelle max - >=0: 0
  3 OVW :    36  max -5  min -10  >=0: 0   Huelle max - >=0: 0
  3 OVY :    63  max -5  min -13  >=0: 0   Huelle max - >=0: 0
  3 OWW :     9  max -5  min -5  >=0: 0   Huelle max - >=0: 0
  3 OWY :    54  max -5  min -13  >=0: 0   Huelle max - >=0: 0
  3 OYY :    45  max -5  min -13  >=0: 0   Huelle max - >=0: 0
  3 VVV :     1  max -9  min -9  >=0: 0   Huelle max - >=0: 0
  3 VVW :     9  max -4  min -9  >=0: 0   Huelle max - >=0: 0
  3 VVY :    12  max -4  min -12  >=0: 0   Huelle max - >=0: 0
  3 VWW :    12  max -4  min -9  >=0: 0   Huelle max - >=0: 0
  3 VWY :    63  max +0  min -12  >=0: 3   Huelle max - >=0: 0
  3 VYY :    45  max -4  min -12  >=0: 0   Huelle max - >=0: 0
  3 WWY :     9  max -7  min -12  >=0: 0   Huelle max - >=0: 0
  3 WYY :    42  max -5  min -12  >=0: 0   Huelle max - >=0: 0
  3 YYY :    20  max -4  min -12  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 1/2 (O7)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 4 Zeilen
  V1+B0-2                         21 0 4 0 k=4 +1 H=21 +1
  Y001+V1+W2                      10 1 2 1 k=2 +0 H=10 +0
  Y010+V1+W3                      10 1 2 1 k=2 +0 H=10 +0
  Y100+V1+W4                      10 1 2 1 k=2 +0 H=10 +0
M_k exakt (k=1..1): flatV=[1, 7] flatW=[1, 4]
  k=1: M_k=6 (5k=5, +1)  V=<0,0,0,1>  W=<0,0,0,1>  getoetet=[16, 17, 18, 19, 20, 21]
        |A(V)|=6 |B(W)|=6 Omega=0 Y=6 sum eW=0 Block=ja
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 6 (+1)

=== hk5+hk3  [Summe]  m=8 r=40  Quelle: 3x2x5-r25-hk71 + hk3
Brent: 2304 Gleichungen, verletzt 0
|Y|=32 |Omega|=8  Delta_A=0 Delta_B=0 Delta_C=15  5m-r=0
Gram: N=48 idempotent=True rk Gamma=48 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 1600
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=15
Termprofil (Typ, eV, eW): Anzahl  O,0,0:8  Y,0,0:18  Y,0,1:13  Y,0,2:1
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 4, 4, 4, 4, 4, 4])  O: 8 (Groessen [1, 1, 1, 1, 1, 1, 1, 1])  V: 16 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 8 (Groessen [2, 2, 2, 2, 2, 2, 3, 3])  B: 2 (Groessen [15, 25])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[5, 6, 30, 31] J=[]
  Y01-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[14, 15, 35, 36] J=[]
  Y010           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[3, 4, 28, 29] J=[]
  Y011           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  Y1-1-1         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  Y1-10          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[12, 13, 33, 34] J=[]
  Y10-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[20, 21, 38, 39] J=[]
  Y100           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[1, 2, 26, 27] J=[]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  Y110           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O32            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[32]
  O37            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[37]
  O40            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[40]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[30, 31] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[35, 36] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[28, 29] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[38, 39] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[26, 27] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 34] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V16            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[35] J=[39]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[34] J=[36]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[33] J=[38]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W6             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
  W7             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W8             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
  B0-4          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
  B5-7          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
Vereinigungen von 2 bis 3 Gruppen: 8720 verschiedene Mitgliedermengen, 5470 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  2 BO  :     8  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  2 BW  :     8  max -2  min -3  >=0: 0   Huelle max -1 >=0: 0
  2 BY  :    16  max -3  min -3  >=0: 0   Huelle max -3 >=0: 0
  2 OO  :    28  max -13  min -18  >=0: 0   Huelle max +0 >=0: 3
  2 OV  :    96  max -7  min -12  >=0: 0   Huelle max +0 >=0: 3
  2 OW  :    64  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 OY  :    80  max -7  min -15  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    60  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    96  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :   108  max -6  min -9  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    28  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    80  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    45  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOO :    13  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  3 BOW :    34  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOY :    68  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BWW :    13  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BWY :    68  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BYY :    60  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 OOO :    56  max -12  min -27  >=0: 0   Huelle max +0 >=0: 6
  3 OOV :   336  max -11  min -21  >=0: 0   Huelle max +0 >=0: 21
  3 OOW :   224  max -10  min -21  >=0: 0   Huelle max +0 >=0: 11
  3 OOY :   280  max -11  min -24  >=0: 0   Huelle max +0 >=0: 2
  3 OVV :   480  max -5  min -15  >=0: 0   Huelle max +0 >=0: 21
  3 OVW :   768  max -4  min -15  >=0: 0   Huelle max +0 >=0: 15
  3 OVY :   864  max -5  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :   224  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   640  max -4  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   360  max -5  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :   160  max -4  min -9  >=0: 0   Huelle max +0 >=0: 10
  3 VVW :   477  max -4  min -9  >=0: 0   Huelle max +0 >=0: 9
  3 VVY :   480  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :   315  max -3  min -9  >=0: 0   Huelle max +0 >=0: 3
  3 VWY :   855  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :   432  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    55  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   266  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   354  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   120  max -7  min -18  >=0: 0   Huelle max -2 >=0: 0
Gruppenrate |IuJ|/kappa: beste 25/5 (B0-4), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 1 Zeilen
  B0-4+B5-7                       40 0 8 0 k=8 +0 H=40 +0
M_k exakt (k=1..5): flatV=[1, 16, 104, 351, 646, 612] flatW=[1, 8, 29, 61, 80, 66]
  k=1: M_k=4 (5k=5, -1)  V=<1,0,0,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0>  getoetet=[1, 2, 12, 23]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=2 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0>  getoetet=[1, 2, 3, 4, 11, 12, 13, 15, 23]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=4 Block=nein
  k=3: M_k=15 (5k=15, +0)  V=<0,0,0,0,0,1,0,0;0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  W=<0,0,0,0,0,1,0,0;0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  getoetet=[26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
        |A(V)|=15 |B(W)|=15 Omega=3 Y=12 sum eW=6 Block=ja
  k=4: M_k=19 (5k=20, -1)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 23]
        |A(V)|=17 |B(W)|=17 Omega=3 Y=16 sum eW=7 Block=nein
  k=5: M_k=25 (5k=25, +0)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
        |A(V)|=25 |B(W)|=25 Omega=5 Y=20 sum eW=9 Block=ja
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 10 (+0)  k=3: 15 (+0)  k=4: 19 (-1)  k=5: 25 (+0)

=== s422e+hk3  [Summe]  m=8 r=40  Quelle: 3x2x5-r25-s422e + hk3
Brent: 2304 Gleichungen, verletzt 0
|Y|=32 |Omega|=8  Delta_A=0 Delta_B=0 Delta_C=12  5m-r=0
Gram: N=48 idempotent=True rk Gamma=48 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 1600
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=12
Termprofil (Typ, eV, eW): Anzahl  O,0,0:8  Y,0,0:21  Y,0,1:10  Y,0,2:1
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 4, 4, 6, 6])  O: 8 (Groessen [1, 1, 1, 1, 1, 1, 1, 1])  V: 16 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 9 (Groessen [2, 2, 2, 2, 2, 2, 2, 3, 3])  B: 2 (Groessen [15, 25])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 8 0 2  I=[9, 11, 20, 21, 30, 31] J=[]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[35, 36] J=[]
  Y010           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 7 0 1  I=[1, 2, 7, 13, 28, 29] J=[]
  Y011           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 15] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 34] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[38, 39] J=[]
  Y100           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[6, 8, 26, 27] J=[]
  Y101           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[12, 18] J=[]
  Y110           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 23] J=[]
  Y111           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[3, 10, 22, 24] J=[]
  O5             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[5]
  O14            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[14]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O19            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[19]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O32            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[32]
  O37            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[37]
  O40            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[40]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[30, 31] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[35, 36] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[28, 29] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[38, 39] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[26, 27] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 34] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 15] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[3, 24] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[6, 8] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[10, 22] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 23] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[12, 18] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[7, 13] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 11] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V16            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[1, 2] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[35] J=[39]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[34] J=[36]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[33] J=[38]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[2] J=[17]
  W5             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[7, 24]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[22]
  W7             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[3] J=[6, 20]
  W8             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[13] J=[23]
  W10            2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[1] J=[21]
  B0-4          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
  B5-7          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
Vereinigungen von 2 bis 3 Gruppen: 8342 verschiedene Mitgliedermengen, 6838 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  2 BO  :     8  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  2 BV  :     6  max -3  min -3  >=0: 0   Huelle max -3 >=0: 0
  2 BW  :     9  max -2  min -3  >=0: 0   Huelle max -1 >=0: 0
  2 BY  :    13  max -3  min -6  >=0: 0   Huelle max -3 >=0: 0
  2 OO  :    28  max -13  min -18  >=0: 0   Huelle max +0 >=0: 3
  2 OV  :    80  max -7  min -12  >=0: 0   Huelle max +0 >=0: 3
  2 OW  :    72  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 OY  :    80  max -7  min -18  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    43  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    90  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    90  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 WW  :    36  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    90  max -1  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    45  max -6  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 BOO :    13  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  3 BOV :    30  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOW :    39  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOY :    53  max -5  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 BVV :    12  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 BVW :    36  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BVY :    36  max -6  min -9  >=0: 0   Huelle max -2 >=0: 0
  3 BWW :    18  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BWY :    60  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 BYY :    36  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 OOO :    56  max -12  min -27  >=0: 0   Huelle max +0 >=0: 6
  3 OOV :   280  max -11  min -21  >=0: 0   Huelle max +0 >=0: 12
  3 OOW :   252  max -10  min -21  >=0: 0   Huelle max +0 >=0: 11
  3 OOY :   280  max -9  min -24  >=0: 0   Huelle max +0 >=0: 12
  3 OVV :   344  max -5  min -15  >=0: 0   Huelle max +0 >=0: 6
  3 OVW :   720  max -4  min -15  >=0: 0   Huelle max +0 >=0: 15
  3 OVY :   720  max -5  min -21  >=0: 0   Huelle max +0 >=0: 15
  3 OWW :   288  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   720  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   360  max -5  min -24  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :   102  max -4  min -9  >=0: 0   Huelle max +0 >=0: 1
  3 VVW :   385  max -4  min -9  >=0: 0   Huelle max +0 >=0: 3
  3 VVY :   350  max -4  min -15  >=0: 0   Huelle max +0 >=0: 6
  3 VWW :   351  max -3  min -9  >=0: 0   Huelle max +0 >=0: 3
  3 VWY :   804  max -4  min -15  >=0: 0   Huelle max +0 >=0: 6
  3 VYY :   360  max -4  min -21  >=0: 0   Huelle max +0 >=0: 3
  3 WWW :    83  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   345  max -2  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   398  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   120  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 25/5 (B0-4), schlechteste 1/2 (O5)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 1 Zeilen
  B0-4+B5-7                       40 0 8 0 k=8 +0 H=40 +0
M_k exakt (k=1..5): flatV=[1, 16, 104, 351, 646, 612] flatW=[1, 10, 42, 97, 133, 109]
  k=1: M_k=4 (5k=5, -1)  V=<1,1,1,1,1,0,0,0>  W=<0,1,0,-1,-1,0,0,0>  getoetet=[1, 2, 9, 22]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=0 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,0,0,0,0;0,1,1,0,1,0,0,0>  W=<1,0,0,1,-1,0,0,0;0,1,0,-1,0,0,0,0>  getoetet=[1, 3, 5, 6, 8, 12, 18, 20, 21]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=3 Block=nein
  k=3: M_k=15 (5k=15, +0)  V=<0,0,0,0,0,1,0,0;0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  W=<0,0,0,0,0,1,0,0;0,0,0,0,0,0,1,0;0,0,0,0,0,0,0,1>  getoetet=[26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40]
        |A(V)|=15 |B(W)|=15 Omega=3 Y=12 sum eW=6 Block=ja
  k=4: M_k=19 (5k=20, -1)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,1,0,0,0;0,0,0,1,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  getoetet=[1, 2, 3, 5, 6, 8, 9, 10, 11, 12, 13, 14, 17, 18, 19, 20, 21, 22, 23]
        |A(V)|=17 |B(W)|=17 Omega=3 Y=16 sum eW=5 Block=nein
  k=5: M_k=25 (5k=25, +0)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  getoetet=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
        |A(V)|=25 |B(W)|=25 Omega=5 Y=20 sum eW=6 Block=ja
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 10 (+0)  k=3: 15 (+0)  k=4: 19 (-1)  k=5: 25 (+0)

=== hk5+sb1  [Summe]  m=6 r=31  Quelle: 3x2x5-r25-hk71 + schul-1
Brent: 1296 Gleichungen, verletzt 0
|Y|=26 |Omega|=5  Delta_A=0 Delta_B=0 Delta_C=9  5m-r=-1
Gram: N=36 idempotent=True rk Gamma=36 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 961
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=9
Termprofil (Typ, eV, eW): Anzahl  O,0,0:5  Y,0,0:18  Y,0,1:7  Y,0,2:1
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 4, 4, 4])  O: 5 (Groessen [1, 1, 1, 1, 1])  V: 11 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 6])  W: 6 (Groessen [2, 2, 2, 3, 3, 6])  B: 2 (Groessen [6, 25])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[5, 6] J=[30, 31]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  Y010           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[3, 4] J=[28, 29]
  Y011           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  Y1-1-1         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  Y100           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[1, 2] J=[26, 27]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  Y110           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[26, 27, 28, 29, 30, 31]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[26, 27, 28, 29, 30, 31]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
  W5             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
  B0-4          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
  B5-5           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[26, 27, 28, 29, 30, 31]
Vereinigungen von 2 bis 3 Gruppen: 2161 verschiedene Mitgliedermengen, 4384 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BV  :     1  max +1  min +1  >=0: 1   Huelle max - >=0: 0
  2 BY  :     3  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  2 OO  :    10  max -13  min -18  >=0: 0   Huelle max -3 >=0: 0
  2 OV  :    20  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :    25  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    50  max -7  min -15  >=0: 0   Huelle max -1 >=0: 0
  2 VV  :     3  max -6  min -6  >=0: 0   Huelle max -3 >=0: 0
  2 VW  :    20  max -1  min -6  >=0: 0   Huelle max +0 >=0: 2
  2 VY  :    37  max -2  min -9  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    10  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    50  max -1  min -9  >=0: 0   Huelle max +0 >=0: 3
  2 YY  :    45  max -6  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 BYY :     3  max -1  min -1  >=0: 0   Huelle max - >=0: 0
  3 OOO :    10  max -17  min -22  >=0: 0   Huelle max - >=0: 0
  3 OOV :    40  max -11  min -21  >=0: 0   Huelle max -2 >=0: 0
  3 OOW :    50  max -10  min -20  >=0: 0   Huelle max -2 >=0: 0
  3 OOY :   100  max -11  min -24  >=0: 0   Huelle max -2 >=0: 0
  3 OVV :    15  max -5  min -15  >=0: 0   Huelle max -2 >=0: 0
  3 OVW :   100  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :   185  max -5  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :    50  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   250  max -4  min -18  >=0: 0   Huelle max +0 >=0: 6
  3 OYY :   225  max -5  min -18  >=0: 0   Huelle max +0 >=0: 6
  3 VVV :     1  max -9  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :    15  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :    24  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :    40  max -3  min -9  >=0: 0   Huelle max +0 >=0: 5
  3 VWY :   185  max +0  min -12  >=0: 9   Huelle max +0 >=0: 9
  3 VYY :   153  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    10  max -3  min -8  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :    89  max -3  min -12  >=0: 0   Huelle max +0 >=0: 6
  3 WYY :   222  max -4  min -12  >=0: 0   Huelle max +0 >=0: 6
  3 YYY :   120  max -4  min -12  >=0: 0   Huelle max +0 >=0: 6
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 10 Zeilen
  V1+B0-4                         31 0 6 0 k=6 +1 H=31 +1
  Y001+V1+W4                      10 1 2 1 k=2 +0 H=10 +0
  Y01-1+V1+W4                     10 1 2 1 k=2 +0 H=10 +0
  Y01-1+V1+W5                     10 1 2 1 k=2 +0 H=10 +0
  Y010+V1+W5                      10 1 2 1 k=2 +0 H=10 +0
  Y011+V1+W2                      10 1 2 1 k=2 +0 H=10 +0
  Y1-10+V1+W5                     10 1 2 1 k=2 +0 H=10 +0
  Y100+V1+W6                      10 1 2 1 k=2 +0 H=10 +0
  Y11-1+V1+W4                     10 1 2 1 k=2 +0 H=10 +0
  Y110+V1+W3                      10 1 2 1 k=2 +0 H=10 +0
M_k exakt (k=1..3): flatV=[1, 11, 45, 85] flatW=[1, 6, 16, 23]
  k=1: M_k=6 (5k=5, +1)  V=<0,0,0,0,0,1>  W=<0,0,0,0,0,1>  getoetet=[26, 27, 28, 29, 30, 31]
        |A(V)|=6 |B(W)|=6 Omega=0 Y=6 sum eW=0 Block=ja
  k=2: M_k=10 (5k=10, +0)  V=<1,0,0,0,0,0;0,0,0,0,0,1>  W=<1,0,0,0,0,0;0,0,0,0,0,1>  getoetet=[1, 2, 12, 23, 26, 27, 28, 29, 30, 31]
        |A(V)|=8 |B(W)|=8 Omega=0 Y=10 sum eW=2 Block=nein
  k=3: M_k=15 (5k=15, +0)  V=<1,0,0,0,0,0;0,1,0,0,0,0;0,0,0,0,0,1>  W=<1,0,0,0,0,0;0,1,0,0,0,0;0,0,0,0,0,1>  getoetet=[1, 2, 3, 4, 11, 12, 13, 15, 23, 26, 27, 28, 29, 30, 31]
        |A(V)|=13 |B(W)|=13 Omega=1 Y=14 sum eW=4 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 6 (+1)  k=2: 10 (+0)  k=3: 15 (+0)

=== hk5+dual  [Summe, Delta_A>0]  m=6 r=31  Quelle: 3x2x5-r25-hk71 + dual-321
Brent: 1296 Gleichungen, verletzt 0
|Y|=24 |Omega|=7  Delta_A=2 Delta_B=0 Delta_C=9  5m-r=-1
Gram: N=38 idempotent=True rk Gamma=36 rk(I-Gamma)=2
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 8 von 961
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=9
Termprofil (Typ, eV, eW): Anzahl  O,0,0:7  Y,0,0:16  Y,0,1:7  Y,0,2:1
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 3, 3, 4])  O: 7 (Groessen [1, 1, 1, 1, 1, 1, 1])  V: 11 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 6])  W: 6 (Groessen [2, 2, 2, 3, 3, 6])  B: 2 (Groessen [6, 25])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[5, 6] J=[28, 31]
  Y01-1          3 1 1 0 k=2 -7 H=8 -2 | 2 3 2 k_c=2 | 2 3 0 0  I=[14, 15] J=[30]
  Y010           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y011           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  Y1-1-1         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  Y10-1          3 1 1 0 k=2 -7 H=8 -2 | 2 3 2 k_c=2 | 2 3 0 0  I=[20, 21] J=[29]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  Y110           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O26            1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[26]
  O27            1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[27]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[26, 27, 28, 29, 30, 31]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[26, 27, 28, 29, 30, 31]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
  W5             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
  B0-4          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
  B5-5           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[26, 27, 28, 29, 30, 31]
Vereinigungen von 2 bis 3 Gruppen: 2736 verschiedene Mitgliedermengen, 5034 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BO  :     2  max -4  min -4  >=0: 0   Huelle max - >=0: 0
  2 BV  :     1  max +1  min +1  >=0: 1   Huelle max - >=0: 0
  2 BY  :     3  max -3  min -4  >=0: 0   Huelle max - >=0: 0
  2 OO  :    21  max -3  min -18  >=0: 0   Huelle max +1 >=0: 1
  2 OV  :    26  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :    35  max -6  min -12  >=0: 0   Huelle max +0 >=0: 4
  2 OY  :    70  max -5  min -16  >=0: 0   Huelle max -1 >=0: 0
  2 VV  :     3  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    20  max -1  min -6  >=0: 0   Huelle max +0 >=0: 2
  2 VY  :    37  max -2  min -10  >=0: 0   Huelle max -1 >=0: 0
  2 WW  :    10  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    50  max -1  min -10  >=0: 0   Huelle max +0 >=0: 3
  2 YY  :    45  max -6  min -10  >=0: 0   Huelle max -1 >=0: 0
  3 BOO :     1  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  3 BOY :     6  max -2  min -3  >=0: 0   Huelle max - >=0: 0
  3 BYY :     3  max -2  min -3  >=0: 0   Huelle max - >=0: 0
  3 OOO :    35  max -12  min -22  >=0: 0   Huelle max -2 >=0: 0
  3 OOV :    73  max -6  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 OOW :   105  max -5  min -20  >=0: 0   Huelle max +0 >=0: 2
  3 OOY :   210  max -4  min -24  >=0: 0   Huelle max -1 >=0: 0
  3 OVV :    21  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :   130  max -4  min -15  >=0: 0   Huelle max +0 >=0: 6
  3 OVY :   239  max -5  min -19  >=0: 0   Huelle max +0 >=0: 4
  3 OWW :    70  max -3  min -15  >=0: 0   Huelle max +0 >=0: 10
  3 OWY :   350  max -3  min -19  >=0: 0   Huelle max +0 >=0: 24
  3 OYY :   315  max -5  min -19  >=0: 0   Huelle max +0 >=0: 8
  3 VVV :     1  max -9  min -9  >=0: 0   Huelle max -2 >=0: 0
  3 VVW :    15  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :    24  max -4  min -13  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :    36  max -3  min -9  >=0: 0   Huelle max +0 >=0: 5
  3 VWY :   183  max +0  min -13  >=0: 9   Huelle max +0 >=0: 11
  3 VYY :   153  max -4  min -13  >=0: 0   Huelle max +0 >=0: 6
  3 WWW :    10  max -3  min -8  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :    91  max -3  min -13  >=0: 0   Huelle max +0 >=0: 6
  3 WYY :   222  max -4  min -13  >=0: 0   Huelle max +0 >=0: 13
  3 YYY :   120  max -4  min -13  >=0: 0   Huelle max +0 >=0: 13
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 10 Zeilen
  V1+B0-4                         31 0 6 0 k=6 +1 H=31 +1
  Y001+V1+W4                      10 1 2 1 k=2 +0 H=10 +0
  Y01-1+V1+W4                     10 1 2 1 k=2 +0 H=10 +0
  Y01-1+V1+W5                     10 1 2 1 k=2 +0 H=10 +0
  Y010+V1+W5                      10 1 2 1 k=2 +0 H=10 +0
  Y011+V1+W2                      10 1 2 1 k=2 +0 H=10 +0
  Y1-10+V1+W5                     10 1 2 1 k=2 +0 H=10 +0
  Y100+V1+W6                      10 1 2 1 k=2 +0 H=10 +0
  Y11-1+V1+W4                     10 1 2 1 k=2 +0 H=10 +0
  Y110+V1+W3                      10 1 2 1 k=2 +0 H=10 +0
M_k exakt (k=1..3): flatV=[1, 11, 45, 85] flatW=[1, 6, 16, 23]
  k=1: M_k=6 (5k=5, +1)  V=<0,0,0,0,0,1>  W=<0,0,0,0,0,1>  getoetet=[26, 27, 28, 29, 30, 31]
        |A(V)|=6 |B(W)|=6 Omega=2 Y=4 sum eW=0 Block=ja
  k=2: M_k=10 (5k=10, +0)  V=<1,0,0,0,0,0;0,0,0,0,0,1>  W=<1,0,0,0,0,0;0,0,0,0,0,1>  getoetet=[1, 2, 12, 23, 26, 27, 28, 29, 30, 31]
        |A(V)|=8 |B(W)|=8 Omega=2 Y=8 sum eW=2 Block=nein
  k=3: M_k=15 (5k=15, +0)  V=<1,0,0,0,0,0;0,1,0,0,0,0;0,0,0,0,0,1>  W=<1,0,0,0,0,0;0,1,0,0,0,0;0,0,0,0,0,1>  getoetet=[1, 2, 3, 4, 11, 12, 13, 15, 23, 26, 27, 28, 29, 30, 31]
        |A(V)|=13 |B(W)|=13 Omega=3 Y=12 sum eW=4 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 6 (+1)  k=2: 10 (+0)  k=3: 15 (+0)

=== hk3+dual  [Summe, Delta_A>0]  m=4 r=21  Quelle: hk3 + dual-321
Brent: 576 Gleichungen, verletzt 0
|Y|=16 |Omega|=5  Delta_A=2 Delta_B=0 Delta_C=6  5m-r=-1
Gram: N=26 idempotent=True rk Gamma=24 rk(I-Gamma)=2
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 8 von 441
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=6
Termprofil (Typ, eV, eW): Anzahl  O,0,0:5  Y,0,0:10  Y,0,1:6
Gruppen: Y: 6 (Groessen [2, 2, 2, 3, 3, 4])  O: 5 (Groessen [1, 1, 1, 1, 1])  V: 7 (Groessen [2, 2, 2, 2, 2, 2, 6])  W: 4 (Groessen [2, 2, 2, 6])  B: 2 (Groessen [6, 15])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 1 1 0 k=2 -6 H=8 -2 | 2 3 2 k_c=2 | 2 4 0 1  I=[5, 6] J=[18, 21]
  Y01-1          3 1 1 0 k=2 -7 H=8 -2 | 2 3 2 k_c=2 | 2 3 0 0  I=[10, 11] J=[20]
  Y010           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  Y10-1          3 1 1 0 k=2 -7 H=8 -2 | 2 3 2 k_c=2 | 2 3 0 0  I=[13, 14] J=[19]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  O7             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[7]
  O12            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[12]
  O15            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  O16            1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[16]
  O17            1 0 1 0 k=1 -4 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[17]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[16, 17, 18, 19, 20, 21]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[10, 11] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[13, 14] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[8, 9] J=[]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[16, 17, 18, 19, 20, 21]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[10] J=[14]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[11]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[8] J=[13]
  B0-2          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
  B3-3           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[16, 17, 18, 19, 20, 21]
Vereinigungen von 2 bis 3 Gruppen: 840 verschiedene Mitgliedermengen, 1460 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BO  :     2  max -4  min -4  >=0: 0   Huelle max - >=0: 0
  2 BV  :     1  max +1  min +1  >=0: 1   Huelle max - >=0: 0
  2 BY  :     3  max -3  min -4  >=0: 0   Huelle max - >=0: 0
  2 OO  :    10  max -3  min -13  >=0: 0   Huelle max +1 >=0: 1
  2 OV  :    18  max -7  min -12  >=0: 0   Huelle max - >=0: 0
  2 OW  :    15  max -7  min -7  >=0: 0   Huelle max - >=0: 0
  2 OY  :    30  max -5  min -15  >=0: 0   Huelle max - >=0: 0
  2 VV  :     3  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  2 VW  :    12  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    21  max -2  min -10  >=0: 0   Huelle max - >=0: 0
  2 WW  :     3  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  2 WY  :    18  max -1  min -10  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    15  max -6  min -10  >=0: 0   Huelle max - >=0: 0
  3 BOO :     1  max -3  min -3  >=0: 0   Huelle max - >=0: 0
  3 BOY :     6  max -2  min -3  >=0: 0   Huelle max - >=0: 0
  3 BYY :     3  max -2  min -3  >=0: 0   Huelle max - >=0: 0
  3 OOO :    10  max -12  min -17  >=0: 0   Huelle max - >=0: 0
  3 OOV :    33  max -6  min -16  >=0: 0   Huelle max - >=0: 0
  3 OOW :    30  max -6  min -11  >=0: 0   Huelle max - >=0: 0
  3 OOY :    60  max -4  min -16  >=0: 0   Huelle max - >=0: 0
  3 OVV :    15  max -5  min -10  >=0: 0   Huelle max - >=0: 0
  3 OVW :    54  max -5  min -10  >=0: 0   Huelle max - >=0: 0
  3 OVY :    93  max -5  min -14  >=0: 0   Huelle max - >=0: 0
  3 OWW :    15  max -5  min -10  >=0: 0   Huelle max - >=0: 0
  3 OWY :    90  max -3  min -13  >=0: 0   Huelle max - >=0: 0
  3 OYY :    75  max -5  min -14  >=0: 0   Huelle max - >=0: 0
  3 VVV :     1  max -9  min -9  >=0: 0   Huelle max - >=0: 0
  3 VVW :     8  max -5  min -9  >=0: 0   Huelle max - >=0: 0
  3 VVY :    12  max -4  min -13  >=0: 0   Huelle max - >=0: 0
  3 VWW :     6  max -4  min -9  >=0: 0   Huelle max - >=0: 0
  3 VWY :    59  max +0  min -13  >=0: 3   Huelle max - >=0: 0
  3 VYY :    45  max -4  min -13  >=0: 0   Huelle max - >=0: 0
  3 WWY :    11  max -4  min -12  >=0: 0   Huelle max - >=0: 0
  3 WYY :    42  max -4  min -13  >=0: 0   Huelle max - >=0: 0
  3 YYY :    20  max -4  min -13  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 1/2 (O7)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 4 Zeilen
  V1+B0-2                         21 0 4 0 k=4 +1 H=21 +1
  Y001+V1+W2                      10 1 2 1 k=2 +0 H=10 +0
  Y010+V1+W3                      10 1 2 1 k=2 +0 H=10 +0
  Y100+V1+W4                      10 1 2 1 k=2 +0 H=10 +0
M_k exakt (k=1..1): flatV=[1, 7] flatW=[1, 4]
  k=1: M_k=6 (5k=5, +1)  V=<0,0,0,1>  W=<0,0,0,1>  getoetet=[16, 17, 18, 19, 20, 21]
        |A(V)|=6 |B(W)|=6 Omega=2 Y=4 sum eW=0 Block=ja
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 6 (+1)

=== schul-8  [Schulmethode]  m=8 r=48  Quelle: Schulmethode, 6m Produkte
Brent: 2304 Gleichungen, verletzt 0
|Y|=48 |Omega|=0  Delta_A=0 Delta_B=0 Delta_C=0  5m-r=-8
Gram: N=48 idempotent=True rk Gamma=48 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 2304
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=0
Termprofil (Typ, eV, eW): Anzahl  Y,0,0:48
Gruppen: Y: 3 (Groessen [16, 16, 16])  V: 8 (Groessen [6, 6, 6, 6, 6, 6, 6, 6])  W: 8 (Groessen [6, 6, 6, 6, 6, 6, 6, 6])  B: 8 (Groessen [6, 6, 6, 6, 6, 6, 6, 6])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001          16 0 8 0 k=8 -24 H=48 +8 | 8 8 8 k_c=8 | 8 8 0 0  I=[] J=[33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48]
  Y010          16 0 8 0 k=8 -24 H=48 +8 | 8 8 8 k_c=8 | 8 8 0 0  I=[] J=[17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32]
  Y100          16 0 8 0 k=8 -24 H=48 +8 | 8 8 8 k_c=8 | 8 8 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16]
  V1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[8, 16, 24, 32, 40, 48]
  V2             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[7, 15, 23, 31, 39, 47]
  V3             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[6, 14, 22, 30, 38, 46]
  V4             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5, 13, 21, 29, 37, 45]
  V5             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[4, 12, 20, 28, 36, 44]
  V6             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 11, 19, 27, 35, 43]
  V7             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[2, 10, 18, 26, 34, 42]
  V8             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 9, 17, 25, 33, 41]
  W1             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[8, 16, 24, 32, 40, 48]
  W2             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[7, 15, 23, 31, 39, 47]
  W3             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[6, 14, 22, 30, 38, 46]
  W4             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5, 13, 21, 29, 37, 45]
  W5             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[4, 12, 20, 28, 36, 44]
  W6             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 11, 19, 27, 35, 43]
  W7             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[2, 10, 18, 26, 34, 42]
  W8             6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 9, 17, 25, 33, 41]
  B0-0           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[1, 9, 17, 25, 33, 41]
  B1-1           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[2, 10, 18, 26, 34, 42]
  B2-2           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[3, 11, 19, 27, 35, 43]
  B3-3           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[4, 12, 20, 28, 36, 44]
  B4-4           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[5, 13, 21, 29, 37, 45]
  B5-5           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[6, 14, 22, 30, 38, 46]
  B6-6           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[7, 15, 23, 31, 39, 47]
  B7-7           6 0 1 0 k=1 +1 H=6 +1 | 1 1 1 k_c=1 | 1 1 0 0  I=[] J=[8, 16, 24, 32, 40, 48]
Vereinigungen von 2 bis 3 Gruppen: 220 verschiedene Mitgliedermengen, 3056 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 VV  :    28  max +2  min +2  >=0: 28   Huelle max +2 >=0: 28
  2 VY  :    24  max -20  min -20  >=0: 0   Huelle max - >=0: 0
  2 YY  :     3  max -8  min -8  >=0: 0   Huelle max - >=0: 0
  3 VVV :    56  max +3  min +3  >=0: 56   Huelle max +3 >=0: 56
  3 VVY :    84  max -16  min -16  >=0: 0   Huelle max - >=0: 0
  3 VYY :    24  max -6  min -6  >=0: 0   Huelle max - >=0: 0
  3 YYY :     1  max +8  min +8  >=0: 1   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 6/1 (V1), schlechteste 16/8 (Y001)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 85 Zeilen
  V1+V2                           12 0 2 0 k=2 +2 H=12 +2
  V1+V3                           12 0 2 0 k=2 +2 H=12 +2
  V1+V4                           12 0 2 0 k=2 +2 H=12 +2
  V1+V5                           12 0 2 0 k=2 +2 H=12 +2
  V1+V6                           12 0 2 0 k=2 +2 H=12 +2
  V1+V7                           12 0 2 0 k=2 +2 H=12 +2
  V1+V8                           12 0 2 0 k=2 +2 H=12 +2
  V2+V3                           12 0 2 0 k=2 +2 H=12 +2
  V2+V4                           12 0 2 0 k=2 +2 H=12 +2
  V2+V5                           12 0 2 0 k=2 +2 H=12 +2
  V2+V6                           12 0 2 0 k=2 +2 H=12 +2
  V2+V7                           12 0 2 0 k=2 +2 H=12 +2
  V2+V8                           12 0 2 0 k=2 +2 H=12 +2
  V3+V4                           12 0 2 0 k=2 +2 H=12 +2
  V3+V5                           12 0 2 0 k=2 +2 H=12 +2
  V3+V6                           12 0 2 0 k=2 +2 H=12 +2
  V3+V7                           12 0 2 0 k=2 +2 H=12 +2
  V3+V8                           12 0 2 0 k=2 +2 H=12 +2
  V4+V5                           12 0 2 0 k=2 +2 H=12 +2
  V4+V6                           12 0 2 0 k=2 +2 H=12 +2
  V4+V7                           12 0 2 0 k=2 +2 H=12 +2
  V4+V8                           12 0 2 0 k=2 +2 H=12 +2
  V5+V6                           12 0 2 0 k=2 +2 H=12 +2
  V5+V7                           12 0 2 0 k=2 +2 H=12 +2
  V5+V8                           12 0 2 0 k=2 +2 H=12 +2
  V6+V7                           12 0 2 0 k=2 +2 H=12 +2
  V6+V8                           12 0 2 0 k=2 +2 H=12 +2
  V7+V8                           12 0 2 0 k=2 +2 H=12 +2
  Y001+Y010+Y100                  48 0 8 0 k=8 +8 H=48 +8
  V1+V2+V3                        18 0 3 0 k=3 +3 H=18 +3
  V1+V2+V4                        18 0 3 0 k=3 +3 H=18 +3
  V1+V2+V5                        18 0 3 0 k=3 +3 H=18 +3
  V1+V2+V6                        18 0 3 0 k=3 +3 H=18 +3
  V1+V2+V7                        18 0 3 0 k=3 +3 H=18 +3
  V1+V2+V8                        18 0 3 0 k=3 +3 H=18 +3
  V1+V3+V4                        18 0 3 0 k=3 +3 H=18 +3
  V1+V3+V5                        18 0 3 0 k=3 +3 H=18 +3
  V1+V3+V6                        18 0 3 0 k=3 +3 H=18 +3
  V1+V3+V7                        18 0 3 0 k=3 +3 H=18 +3
  V1+V3+V8                        18 0 3 0 k=3 +3 H=18 +3
  V1+V4+V5                        18 0 3 0 k=3 +3 H=18 +3
  V1+V4+V6                        18 0 3 0 k=3 +3 H=18 +3
  V1+V4+V7                        18 0 3 0 k=3 +3 H=18 +3
  V1+V4+V8                        18 0 3 0 k=3 +3 H=18 +3
  V1+V5+V6                        18 0 3 0 k=3 +3 H=18 +3
  V1+V5+V7                        18 0 3 0 k=3 +3 H=18 +3
  V1+V5+V8                        18 0 3 0 k=3 +3 H=18 +3
  V1+V6+V7                        18 0 3 0 k=3 +3 H=18 +3
  V1+V6+V8                        18 0 3 0 k=3 +3 H=18 +3
  V1+V7+V8                        18 0 3 0 k=3 +3 H=18 +3
  V2+V3+V4                        18 0 3 0 k=3 +3 H=18 +3
  V2+V3+V5                        18 0 3 0 k=3 +3 H=18 +3
  V2+V3+V6                        18 0 3 0 k=3 +3 H=18 +3
  V2+V3+V7                        18 0 3 0 k=3 +3 H=18 +3
  V2+V3+V8                        18 0 3 0 k=3 +3 H=18 +3
  V2+V4+V5                        18 0 3 0 k=3 +3 H=18 +3
  V2+V4+V6                        18 0 3 0 k=3 +3 H=18 +3
  V2+V4+V7                        18 0 3 0 k=3 +3 H=18 +3
  V2+V4+V8                        18 0 3 0 k=3 +3 H=18 +3
  V2+V5+V6                        18 0 3 0 k=3 +3 H=18 +3
  V2+V5+V7                        18 0 3 0 k=3 +3 H=18 +3
  V2+V5+V8                        18 0 3 0 k=3 +3 H=18 +3
  V2+V6+V7                        18 0 3 0 k=3 +3 H=18 +3
  V2+V6+V8                        18 0 3 0 k=3 +3 H=18 +3
  V2+V7+V8                        18 0 3 0 k=3 +3 H=18 +3
  V3+V4+V5                        18 0 3 0 k=3 +3 H=18 +3
  V3+V4+V6                        18 0 3 0 k=3 +3 H=18 +3
  V3+V4+V7                        18 0 3 0 k=3 +3 H=18 +3
  V3+V4+V8                        18 0 3 0 k=3 +3 H=18 +3
  V3+V5+V6                        18 0 3 0 k=3 +3 H=18 +3
  V3+V5+V7                        18 0 3 0 k=3 +3 H=18 +3
  V3+V5+V8                        18 0 3 0 k=3 +3 H=18 +3
  V3+V6+V7                        18 0 3 0 k=3 +3 H=18 +3
  V3+V6+V8                        18 0 3 0 k=3 +3 H=18 +3
  V3+V7+V8                        18 0 3 0 k=3 +3 H=18 +3
  V4+V5+V6                        18 0 3 0 k=3 +3 H=18 +3
  V4+V5+V7                        18 0 3 0 k=3 +3 H=18 +3
  V4+V5+V8                        18 0 3 0 k=3 +3 H=18 +3
  V4+V6+V7                        18 0 3 0 k=3 +3 H=18 +3
  V4+V6+V8                        18 0 3 0 k=3 +3 H=18 +3
  V4+V7+V8                        18 0 3 0 k=3 +3 H=18 +3
  V5+V6+V7                        18 0 3 0 k=3 +3 H=18 +3
  V5+V6+V8                        18 0 3 0 k=3 +3 H=18 +3
  V5+V7+V8                        18 0 3 0 k=3 +3 H=18 +3
  V6+V7+V8                        18 0 3 0 k=3 +3 H=18 +3
M_k exakt (k=1..5): flatV=[1, 8, 28, 56, 70, 56] flatW=[1, 8, 28, 56, 70, 56]
  k=1: M_k=6 (5k=5, +1)  V=<1,0,0,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0>  getoetet=[1, 9, 17, 25, 33, 41]
        |A(V)|=6 |B(W)|=6 Omega=0 Y=6 sum eW=0 Block=ja
  k=2: M_k=12 (5k=10, +2)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0>  getoetet=[1, 2, 9, 10, 17, 18, 25, 26, 33, 34, 41, 42]
        |A(V)|=12 |B(W)|=12 Omega=0 Y=12 sum eW=0 Block=nein
  k=3: M_k=18 (5k=15, +3)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0>  getoetet=[1, 2, 3, 9, 10, 11, 17, 18, 19, 25, 26, 27, 33, 34, 35, 41, 42, 43]
        |A(V)|=18 |B(W)|=18 Omega=0 Y=18 sum eW=0 Block=nein
  k=4: M_k=24 (5k=20, +4)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0>  getoetet=[1, 2, 3, 4, 9, 10, 11, 12, 17, 18, 19, 20, 25, 26, 27, 28, 33, 34, 35, 36, 41, 42, 43, 44]
        |A(V)|=24 |B(W)|=24 Omega=0 Y=24 sum eW=0 Block=nein
  k=5: M_k=30 (5k=25, +5)  V=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  W=<1,0,0,0,0,0,0,0;0,1,0,0,0,0,0,0;0,0,1,0,0,0,0,0;0,0,0,1,0,0,0,0;0,0,0,0,1,0,0,0>  getoetet=[1, 2, 3, 4, 5, 9, 10, 11, 12, 13, 17, 18, 19, 20, 21, 25, 26, 27, 28, 29, 33, 34, 35, 36, 37, 41, 42, 43, 44, 45]
        |A(V)|=30 |B(W)|=30 Omega=0 Y=30 sum eW=0 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 6 (+1)  k=2: 12 (+2)  k=3: 18 (+3)  k=4: 24 (+4)  k=5: 30 (+5)

=== hk5+hk5  [Summe]  m=10 r=50  Quelle: 3x2x5-r25-hk71 + 3x2x5-r25-hk71
Brent: 3600 Gleichungen, verletzt 0
|Y|=40 |Omega|=10  Delta_A=0 Delta_B=0 Delta_C=18  5m-r=0
Gram: N=60 idempotent=True rk Gamma=60 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 2500
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=18
Termprofil (Typ, eV, eW): Anzahl  O,0,0:10  Y,0,0:24  Y,0,1:14  Y,0,2:2
Gruppen: Y: 10 (Groessen [4, 4, 4, 4, 4, 4, 4, 4, 4, 4])  O: 10 (Groessen [1, 1, 1, 1, 1, 1, 1, 1, 1, 1])  V: 20 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 10 (Groessen [2, 2, 2, 2, 2, 2, 3, 3, 3, 3])  B: 2 (Groessen [25, 25])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[5, 6, 30, 31] J=[]
  Y01-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[14, 15, 39, 40] J=[]
  Y010           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[3, 4, 28, 29] J=[]
  Y011           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[9, 10, 34, 35] J=[]
  Y1-1-1         4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[23, 24, 48, 49] J=[]
  Y1-10          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[12, 13, 37, 38] J=[]
  Y10-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[20, 21, 45, 46] J=[]
  Y100           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[1, 2, 26, 27] J=[]
  Y11-1          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[18, 19, 43, 44] J=[]
  Y110           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[7, 8, 32, 33] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O36            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[36]
  O41            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[41]
  O42            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[42]
  O47            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[47]
  O50            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[50]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[34, 35] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[45, 46] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[32, 33] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[30, 31] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[43, 44] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[39, 40] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[28, 29] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[48, 49] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[26, 27] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[37, 38] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V16            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V17            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V18            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V19            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V20            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[45] J=[49]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[44] J=[46]
  W3             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[30] J=[39, 43]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[29] J=[38, 40]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[37] J=[48]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
  W7             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W8             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
  W9             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W10            2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
  B0-4          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
  B5-9          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
Vereinigungen von 2 bis 3 Gruppen: 19728 verschiedene Mitgliedermengen, 3698 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  2 BO  :    10  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  2 BW  :    10  max -2  min -3  >=0: 0   Huelle max -1 >=0: 0
  2 BY  :    20  max -3  min -3  >=0: 0   Huelle max -3 >=0: 0
  2 OO  :    45  max -13  min -18  >=0: 0   Huelle max -3 >=0: 0
  2 OV  :   200  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :   100  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :   100  max -10  min -15  >=0: 0   Huelle max -5 >=0: 0
  2 VV  :   180  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :   200  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :   180  max -9  min -9  >=0: 0   Huelle max -5 >=0: 0
  2 WW  :    45  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :   100  max -4  min -9  >=0: 0   Huelle max -4 >=0: 0
  2 YY  :    45  max -12  min -12  >=0: 0   Huelle max -4 >=0: 0
  3 BOO :    20  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  3 BOW :    50  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOY :   100  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BWW :    20  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BWY :   100  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BYY :    90  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 OOO :   120  max -17  min -27  >=0: 0   Huelle max +0 >=0: 10
  3 OOV :   900  max -11  min -21  >=0: 0   Huelle max +0 >=0: 10
  3 OOW :   450  max -10  min -21  >=0: 0   Huelle max +0 >=0: 4
  3 OOY :   450  max -14  min -24  >=0: 0   Huelle max -3 >=0: 0
  3 OVV :  1800  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :  2000  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :  1800  max -8  min -18  >=0: 0   Huelle max -4 >=0: 0
  3 OWW :   450  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :  1000  max -7  min -18  >=0: 0   Huelle max -3 >=0: 0
  3 OYY :   450  max -11  min -21  >=0: 0   Huelle max -4 >=0: 0
  3 VVV :   960  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :  1794  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :  1440  max -7  min -12  >=0: 0   Huelle max -4 >=0: 0
  3 VWW :   868  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :  1788  max -7  min -12  >=0: 0   Huelle max -3 >=0: 0
  3 VYY :   720  max -10  min -15  >=0: 0   Huelle max -3 >=0: 0
  3 WWW :   120  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   438  max -2  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 WYY :   444  max -10  min -15  >=0: 0   Huelle max -3 >=0: 0
  3 YYY :   120  max -8  min -18  >=0: 0   Huelle max -2 >=0: 0
Gruppenrate |IuJ|/kappa: beste 25/5 (B0-4), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 1 Zeilen
  B0-4+B5-9                       50 0 10 0 k=10 +0 H=50 +0

=== hk5+s422e  [Summe]  m=10 r=50  Quelle: 3x2x5-r25-hk71 + 3x2x5-r25-s422e
Brent: 3600 Gleichungen, verletzt 0
|Y|=40 |Omega|=10  Delta_A=0 Delta_B=0 Delta_C=15  5m-r=0
Gram: N=60 idempotent=True rk Gamma=60 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 2500
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=15
Termprofil (Typ, eV, eW): Anzahl  O,0,0:10  Y,0,0:27  Y,0,1:11  Y,0,2:2
Gruppen: Y: 12 (Groessen [2, 2, 2, 2, 2, 2, 4, 4, 4, 4, 6, 6])  O: 10 (Groessen [1, 1, 1, 1, 1, 1, 1, 1, 1, 1])  V: 20 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 11 (Groessen [2, 2, 2, 2, 2, 2, 2, 3, 3, 3, 3])  B: 2 (Groessen [25, 25])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 8 0 2  I=[5, 6, 34, 36, 45, 46] J=[]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  Y010           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 7 0 1  I=[3, 4, 26, 27, 32, 38] J=[]
  Y011           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[9, 10, 29, 40] J=[]
  Y1-1-1         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  Y100           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[1, 2, 31, 33] J=[]
  Y101           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[37, 43] J=[]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  Y110           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[7, 8, 42, 48] J=[]
  Y111           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[28, 35, 47, 49] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O30            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[30]
  O39            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[39]
  O41            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[41]
  O44            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[44]
  O50            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[50]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[29, 40] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[28, 49] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[31, 33] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[35, 47] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[42, 48] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[37, 43] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[32, 38] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[34, 36] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[45, 46] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[26, 27] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V16            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V17            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V18            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V19            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V20            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[27] J=[42]
  W2             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[29] J=[32, 49]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[34] J=[47]
  W4             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[28] J=[31, 45]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[38] J=[48]
  W7             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[26] J=[46]
  W8             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
  W9             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W10            3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
  W11            3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W12            2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
  B0-4          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25]
  B5-9          25 0 5 0 k=5 +0 H=25 +0 | 5 5 5 k_c=5 | 5 5 0 0  I=[] J=[26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
Vereinigungen von 2 bis 3 Gruppen: 16934 verschiedene Mitgliedermengen, 10786 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  2 BO  :    10  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  2 BV  :     6  max -3  min -3  >=0: 0   Huelle max -3 >=0: 0
  2 BW  :    11  max -2  min -3  >=0: 0   Huelle max -1 >=0: 0
  2 BY  :    17  max -3  min -6  >=0: 0   Huelle max -3 >=0: 0
  2 OO  :    45  max -13  min -18  >=0: 0   Huelle max -3 >=0: 0
  2 OV  :   140  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :   110  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :   120  max -7  min -18  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    87  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :   154  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :   154  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 WW  :    55  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :   132  max -1  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    66  max -6  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 BOO :    20  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  3 BOV :    30  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOW :    55  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOY :    85  max -5  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 BVV :    12  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 BVW :    36  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BVY :    36  max -6  min -9  >=0: 0   Huelle max -2 >=0: 0
  3 BWW :    25  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BWY :    92  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 BYY :    66  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 OOO :   120  max -17  min -27  >=0: 0   Huelle max +0 >=0: 10
  3 OOV :   630  max -11  min -21  >=0: 0   Huelle max +0 >=0: 9
  3 OOW :   495  max -10  min -21  >=0: 0   Huelle max +0 >=0: 4
  3 OOY :   540  max -9  min -27  >=0: 0   Huelle max +0 >=0: 2
  3 OVV :   870  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :  1540  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :  1540  max -5  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :   550  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :  1320  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   660  max -5  min -27  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :   314  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :   953  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :   876  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :   757  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :  1686  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :   770  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :   165  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   644  max -2  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   719  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   220  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 25/5 (B0-4), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 1 Zeilen
  B0-4+B5-9                       50 0 10 0 k=10 +0 H=50 +0

=== hk7+hk3  [Summe]  m=10 r=50  Quelle: 3x2x7-r35-hk71 + hk3
Brent: 3600 Gleichungen, verletzt 0
|Y|=40 |Omega|=10  Delta_A=0 Delta_B=0 Delta_C=14  5m-r=0
Gram: N=60 idempotent=True rk Gamma=60 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 2500
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=14
Termprofil (Typ, eV, eW): Anzahl  O,0,0:10  Y,0,0:26  Y,0,1:14
Gruppen: Y: 13 (Groessen [2, 2, 2, 2, 2, 2, 2, 4, 4, 4, 4, 4, 6])  O: 10 (Groessen [1, 1, 1, 1, 1, 1, 1, 1, 1, 1])  V: 20 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 10 (Groessen [2, 2, 2, 2, 2, 2, 3, 3, 3, 3])  B: 2 (Groessen [15, 35])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 9 0 3  I=[5, 6, 13, 14, 40, 41] J=[]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[45, 46] J=[]
  Y010           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[3, 4, 38, 39] J=[]
  Y011           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[9, 10, 18, 20] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[43, 44] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[48, 49] J=[]
  Y100           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[1, 2, 36, 37] J=[]
  Y101           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 35] J=[]
  Y110           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[7, 8, 15, 17] J=[]
  Y111           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[11, 12, 21, 23] J=[]
  Y112           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[30, 32] J=[]
  Y121           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 26] J=[]
  Y122           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[27, 29] J=[]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O19            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[19]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  O28            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[28]
  O31            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[31]
  O34            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[34]
  O42            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[42]
  O47            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[47]
  O50            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[50]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[40, 41] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[45, 46] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[38, 39] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[48, 49] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[36, 37] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[43, 44] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[13, 14] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[11, 12] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[30, 32] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[9, 10] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[27, 29] J=[]
  V12            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V13            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[24, 26] J=[]
  V14            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[21, 23] J=[]
  V16            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V17            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 20] J=[]
  V18            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V19            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[33, 35] J=[]
  V20            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[15, 17] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[45] J=[49]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[44] J=[46]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[43] J=[48]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[32] J=[33]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[27] J=[30]
  W6             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[9] J=[26, 29]
  W8             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[7] J=[21, 24]
  W9             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[20, 23]
  W10            3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[3] J=[15, 18]
  W12            2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[17] J=[35]
  B0-6          35 0 7 0 k=7 +0 H=35 +0 | 7 7 7 k_c=7 | 7 7 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
  B7-9          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
Vereinigungen von 2 bis 3 Gruppen: 15978 verschiedene Mitgliedermengen, 11742 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  2 BO  :    10  max -9  min -9  >=0: 0   Huelle max -3 >=0: 0
  2 BV  :     8  max -3  min -3  >=0: 0   Huelle max -3 >=0: 0
  2 BW  :    10  max -2  min -3  >=0: 0   Huelle max -1 >=0: 0
  2 BY  :    16  max -3  min -6  >=0: 0   Huelle max -3 >=0: 0
  2 OO  :    45  max -13  min -18  >=0: 0   Huelle max +0 >=0: 3
  2 OV  :   130  max -7  min -12  >=0: 0   Huelle max +0 >=0: 3
  2 OW  :   100  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 OY  :   130  max -7  min -18  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    73  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :   130  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :   156  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 WW  :    45  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :   130  max -1  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    78  max -6  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 BOO :    24  max -13  min -18  >=0: 0   Huelle max -3 >=0: 0
  3 BOV :    56  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOW :    58  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  3 BOY :    88  max -7  min -15  >=0: 0   Huelle max -2 >=0: 0
  3 BVV :    24  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 BVW :    56  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BVY :    72  max -6  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 BWW :    24  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  3 BWY :    88  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 BYY :    60  max -6  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 OOO :   120  max -12  min -27  >=0: 0   Huelle max +0 >=0: 1
  3 OOV :   585  max -11  min -21  >=0: 0   Huelle max +0 >=0: 9
  3 OOW :   450  max -10  min -21  >=0: 0   Huelle max +0 >=0: 9
  3 OOY :   585  max -9  min -27  >=0: 0   Huelle max +0 >=0: 9
  3 OVV :   730  max -5  min -15  >=0: 0   Huelle max +0 >=0: 6
  3 OVW :  1300  max -4  min -15  >=0: 0   Huelle max +0 >=0: 15
  3 OVY :  1560  max -5  min -21  >=0: 0   Huelle max +0 >=0: 15
  3 OWW :   450  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :  1300  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   780  max -5  min -24  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :   230  max -4  min -9  >=0: 0   Huelle max +0 >=0: 1
  3 VVW :   730  max -4  min -9  >=0: 0   Huelle max +0 >=0: 3
  3 VVY :   806  max -4  min -15  >=0: 0   Huelle max +0 >=0: 6
  3 VWW :   578  max -3  min -9  >=0: 0   Huelle max +0 >=0: 3
  3 VWY :  1559  max -4  min -15  >=0: 0   Huelle max +0 >=0: 6
  3 VYY :   858  max -4  min -18  >=0: 0   Huelle max +0 >=0: 3
  3 WWW :   119  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :   566  max -2  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   774  max -4  min -18  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   286  max -4  min -21  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 35/7 (B0-6), schlechteste 1/2 (O16)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 1 Zeilen
  B0-6+B7-9                       50 0 10 0 k=10 +0 H=50 +0

=== s422a+hk3  [Summe, Delta_A>0]  m=10 r=50  Quelle: 3x2x7-r35-s422a + hk3
Brent: 3600 Gleichungen, verletzt 0
|Y|=39 |Omega|=11  Delta_A=1 Delta_B=1 Delta_C=37  5m-r=0
Gram: N=61 idempotent=True rk Gamma=60 rk(I-Gamma)=1
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 108 von 2500
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=36
Termprofil (Typ, eV, eW): Anzahl  O,0,0:10  O,0,1:1  Y,0,0:13  Y,0,1:17  Y,0,2:9
Gruppen: Y: 8 (Groessen [2, 3, 4, 4, 6, 6, 6, 8])  O: 11 (Groessen [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1])  V: 12 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 2, 3])  W: 5 (Groessen [2, 2, 2, 2, 2])  B: 2 (Groessen [15, 35])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y001           6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 8 0 2  I=[5, 7, 16, 27, 40, 41] J=[]
  Y01-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[45, 46] J=[]
  Y010           6 4 0 0 k=4 -14 H=9 -11 | 4 6 4 k_c=3 | 4 9 0 3  I=[14, 19, 29, 31, 38, 39] J=[]
  Y011           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 6 0 2  I=[4, 8, 10, 26] J=[]
  Y1-1-1         4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[20, 21, 24, 35] J=[]
  Y1-10          3 2 0 0 k=2 -7 H=5 -5 | 2 3 2 k_c=2 | 2 3 0 0  I=[3, 43, 44] J=[]
  Y10-1          6 3 0 0 k=3 -9 H=6 -9 | 3 6 3 k_c=3 | 3 8 0 2  I=[12, 13, 25, 28, 48, 49] J=[]
  Y100           8 4 0 0 k=4 -12 H=9 -11 | 4 8 4 k_c=4 | 4 10 0 2  I=[1, 2, 11, 17, 18, 23, 36, 37] J=[]
  O6             1 0 2 0 k=2 -9 H=3 -7 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[6]
  O9             1 2 0 0 k=2 -9 H=4 -6 | 2 2 2 k_c=2 | 2 3 0 1  I=[9] J=[]
  O15            1 0 2 0 k=2 -9 H=3 -7 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[15]
  O22            1 0 2 0 k=2 -9 H=2 -8 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O30            1 2 0 0 k=2 -9 H=5 -5 | 2 2 2 k_c=2 | 2 2 0 0  I=[30] J=[]
  O32            1 0 2 0 k=2 -9 H=5 -5 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[32]
  O33            1 0 2 0 k=2 -9 H=2 -8 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[33]
  O34            1 0 2 0 k=2 -9 H=4 -6 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[34]
  O42            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[42]
  O47            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[47]
  O50            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[50]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[40, 41] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[45, 46] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[38, 39] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[48, 49] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[36, 37] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[43, 44] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 4 0 2  I=[12, 25] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 10] J=[]
  V11            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[8, 26] J=[]
  V15            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 5 0 3  I=[20, 24] J=[]
  V18            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 5 0 3  I=[5, 16] J=[]
  V21            3 1 0 0 k=1 -2 H=3 -2 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 3, 18] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[45] J=[49]
  W2             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[44] J=[46]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[43] J=[48]
  W6             2 0 1 0 k=1 -3 H=2 -3 | 2 1 1 k_c=1 | 2 1 0 0  I=[] J=[27, 31]
  W8             2 1 0 0 k=1 -3 H=3 -2 | 1 1 1 k_c=1 | 1 1 0 0  I=[1, 3] J=[]
  B0-6          35 0 7 0 k=7 +0 H=35 +0 | 7 7 7 k_c=7 | 7 7 0 0  I=[] J=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35]
  B7-9          15 0 3 0 k=3 +0 H=15 +0 | 3 3 3 k_c=3 | 3 3 0 0  I=[] J=[36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50]
Vereinigungen von 2 bis 3 Gruppen: 6961 verschiedene Mitgliedermengen, 2178 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 BB  :     1  max +0  min +0  >=0: 1   Huelle max - >=0: 0
  2 BO  :    11  max -9  min -9  >=0: 0   Huelle max -5 >=0: 0
  2 BV  :     6  max -2  min -3  >=0: 0   Huelle max -2 >=0: 0
  2 BW  :     5  max -3  min -3  >=0: 0   Huelle max -2 >=0: 0
  2 BY  :    13  max -3  min -11  >=0: 0   Huelle max -2 >=0: 0
  2 OO  :    55  max -8  min -18  >=0: 0   Huelle max +0 >=0: 3
  2 OV  :   121  max -6  min -12  >=0: 0   Huelle max +0 >=0: 3
  2 OW  :    55  max -7  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 OY  :    88  max -7  min -23  >=0: 0   Huelle max -2 >=0: 0
  2 VV  :    53  max -5  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    53  max +0  min -6  >=0: 1   Huelle max +0 >=0: 1
  2 VY  :    78  max -5  min -17  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    10  max -1  min -6  >=0: 0   Huelle max +0 >=0: 1
  2 WY  :    39  max -2  min -17  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    28  max -9  min -23  >=0: 0   Huelle max -4 >=0: 0
  3 BOO :    31  max -8  min -18  >=0: 0   Huelle max -3 >=0: 0
  3 BOV :    48  max -6  min -12  >=0: 0   Huelle max -3 >=0: 0
  3 BOW :    25  max -7  min -12  >=0: 0   Huelle max -4 >=0: 0
  3 BOY :    74  max -7  min -15  >=0: 0   Huelle max -4 >=0: 0
  3 BVV :    14  max -5  min -6  >=0: 0   Huelle max -5 >=0: 0
  3 BVW :    11  max +0  min -6  >=0: 1   Huelle max +0 >=0: 1
  3 BVY :    35  max -2  min -14  >=0: 0   Huelle max -1 >=0: 0
  3 BWW :     4  max -1  min -6  >=0: 0   Huelle max +0 >=0: 1
  3 BWY :    30  max -1  min -10  >=0: 0   Huelle max +0 >=0: 1
  3 BYY :    36  max -5  min -17  >=0: 0   Huelle max -4 >=0: 0
  3 OOO :   165  max -12  min -27  >=0: 0   Huelle max +0 >=0: 1
  3 OOV :   605  max -6  min -21  >=0: 0   Huelle max +0 >=0: 15
  3 OOW :   275  max -11  min -21  >=0: 0   Huelle max +0 >=0: 9
  3 OOY :   440  max -9  min -27  >=0: 0   Huelle max +0 >=0: 3
  3 OVV :   583  max -4  min -15  >=0: 0   Huelle max +0 >=0: 16
  3 OVW :   583  max -4  min -15  >=0: 0   Huelle max +0 >=0: 15
  3 OVY :   858  max -5  min -26  >=0: 0   Huelle max +0 >=0: 5
  3 OWW :   110  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   429  max -5  min -22  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   308  max -9  min -27  >=0: 0   Huelle max -3 >=0: 0
  3 VVV :   147  max -4  min -9  >=0: 0   Huelle max +0 >=0: 6
  3 VVW :   246  max -3  min -9  >=0: 0   Huelle max +0 >=0: 7
  3 VVY :   329  max -4  min -20  >=0: 0   Huelle max +0 >=0: 4
  3 VWW :    96  max -3  min -9  >=0: 0   Huelle max +0 >=0: 3
  3 VWY :   363  max -3  min -20  >=0: 0   Huelle max +0 >=0: 2
  3 VYY :   237  max -8  min -26  >=0: 0   Huelle max -2 >=0: 0
  3 WWW :     9  max -4  min -9  >=0: 0   Huelle max -2 >=0: 0
  3 WWY :    69  max -4  min -20  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   129  max -8  min -26  >=0: 0   Huelle max -2 >=0: 0
  3 YYY :    56  max -9  min -32  >=0: 0   Huelle max -5 >=0: 0
Gruppenrate |IuJ|/kappa: beste 35/7 (B0-6), schlechteste 1/2 (O6)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 3 Zeilen
  V21+W6                           5 1 1 1 k=1 +0 H=5 +0
  B0-6+B7-9                       50 0 10 0 k=10 +0 H=50 +0
  V21+W6+B7-9                     20 1 4 1 k=4 +0 H=20 +0

=== hk5-bw  [Basiswechsel]  m=5 r=25  Quelle: Basiswechsel von 3x2x5-r25-hk71
Brent: 900 Gleichungen, verletzt 0
|Y|=20 |Omega|=5  Delta_A=0 Delta_B=0 Delta_C=9  5m-r=0
Gram: N=30 idempotent=True rk Gamma=30 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 625
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=9
Termprofil (Typ, eV, eW): Anzahl  O,0,0:5  Y,0,0:12  Y,0,1:7  Y,0,2:1
Gruppen: Y: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  O: 5 (Groessen [1, 1, 1, 1, 1])  V: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 5 (Groessen [2, 2, 2, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y010           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  Y02-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  Y1-41          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  Y1-21          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  Y1-10          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  Y10-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  Y12-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  Y30-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  O11            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[11]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O17            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[17]
  O22            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[22]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 10] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[7, 8] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[5, 6] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[18, 19] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[23, 24] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[1, 2] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[14, 15] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[3, 4] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[12, 13] J=[]
  W1             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[20] J=[24]
  W2             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[13, 15]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[12] J=[23]
  W4             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[19] J=[21]
  W5             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[5] J=[14, 18]
Vereinigungen von 2 bis 3 Gruppen: 1316 verschiedene Mitgliedermengen, 3179 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    10  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  2 OW  :    25  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    50  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    10  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    50  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    45  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  3 OOO :    10  max -17  min -22  >=0: 0   Huelle max - >=0: 0
  3 OOW :    50  max -10  min -20  >=0: 0   Huelle max - >=0: 0
  3 OOY :   100  max -11  min -21  >=0: 0   Huelle max - >=0: 0
  3 OWW :    50  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   250  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   225  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    10  max -3  min -8  >=0: 0   Huelle max -3 >=0: 0
  3 WWY :    89  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   222  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :   120  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y010+W1), schlechteste 1/2 (O11)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..2): flatV=[1, 10, 35] flatW=[1, 5, 11]
  k=1: M_k=4 (5k=5, -1)  V=<2,1,0,1,1>  W=<1,-1,0,0,0>  getoetet=[1, 2, 12, 23]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=2 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<3,0,-2,3,3;0,3,4,-3,-3>  W=<1,0,-1,1,-1;0,1,-1,1,-1>  getoetet=[1, 2, 3, 4, 11, 12, 13, 15, 23]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=4 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)

=== s422e-bw  [Basiswechsel]  m=5 r=25  Quelle: Basiswechsel von 3x2x5-r25-s422e
Brent: 900 Gleichungen, verletzt 0
|Y|=20 |Omega|=5  Delta_A=0 Delta_B=0 Delta_C=6  5m-r=0
Gram: N=30 idempotent=True rk Gamma=30 rk(I-Gamma)=0
(4.1) alpha_t beta_s gamma_t alpha_s = delta_ts alpha_t: verletzte geordnete Paare 0 von 625
Ueberschuss je Term summiert: Eingabe sum(dim V_t - dim X_t)=0, Ausgabe sum(dim W_t - dim Y_t)=6
Termprofil (Typ, eV, eW): Anzahl  O,0,0:5  Y,0,0:15  Y,0,1:4  Y,0,2:1
Gruppen: Y: 7 (Groessen [2, 2, 2, 2, 4, 4, 4])  O: 5 (Groessen [1, 1, 1, 1, 1])  V: 10 (Groessen [2, 2, 2, 2, 2, 2, 2, 2, 2, 2])  W: 6 (Groessen [2, 2, 2, 2, 3, 3])
Einzelgruppen: Label |G| a b p kappa |G|-5k Huelle H-5k | kontrahiert: dimX dimY pc kappa_c | voll: dimV dimW eV eW
  Y010           4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[3, 10, 22, 24] J=[]
  Y1-31          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 23] J=[]
  Y1-1-1         2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 15] J=[]
  Y1-10          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 4 0 0  I=[1, 2, 7, 13] J=[]
  Y1-11          4 2 0 0 k=2 -6 H=4 -6 | 2 4 2 k_c=2 | 2 5 0 1  I=[9, 11, 20, 21] J=[]
  Y100           2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[12, 18] J=[]
  Y11-1          2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[6, 8] J=[]
  O5             1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[5]
  O14            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[14]
  O16            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[16]
  O19            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[19]
  O25            1 0 2 0 k=2 -9 H=7 -3 | 2 2 2 k_c=2 | 2 2 0 0  I=[] J=[25]
  V1             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[4, 15] J=[]
  V2             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[17, 23] J=[]
  V3             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[12, 18] J=[]
  V4             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[7, 13] J=[]
  V5             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[3, 24] J=[]
  V6             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[1, 2] J=[]
  V7             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[9, 11] J=[]
  V8             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[6, 8] J=[]
  V9             2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 3 0 1  I=[10, 22] J=[]
  V10            2 1 0 0 k=1 -3 H=2 -3 | 1 2 1 k_c=1 | 1 2 0 0  I=[20, 21] J=[]
  W1             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[4] J=[7, 24]
  W2             3 1 1 1 k=1 -2 H=4 -1 | 3 1 1 k_c=1 | 3 1 0 0  I=[3] J=[6, 20]
  W3             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[2] J=[17]
  W5             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[13] J=[23]
  W6             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[9] J=[22]
  W7             2 1 1 1 k=1 -3 H=3 -2 | 2 1 1 k_c=1 | 2 1 0 0  I=[1] J=[21]
Vereinigungen von 2 bis 3 Gruppen: 2069 verschiedene Mitgliedermengen, 1585 doppelte uebersprungen
Vereinigungen: (Tiefe, Gruppenarten): Anzahl, max(|IuJ|-5k), min(|IuJ|-5k), Anzahl >=0; bei kappa<=m-3: max(Huelle-5k), Anzahl Huelle-5k>=0
  2 OO  :    10  max -13  min -18  >=0: 0   Huelle max - >=0: 0
  2 OV  :    30  max -7  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OW  :    30  max -6  min -12  >=0: 0   Huelle max -2 >=0: 0
  2 OY  :    35  max -5  min -12  >=0: 0   Huelle max -1 >=0: 0
  2 VV  :    12  max -6  min -6  >=0: 0   Huelle max -2 >=0: 0
  2 VW  :    36  max -1  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 VY  :    36  max -6  min -9  >=0: 0   Huelle max -2 >=0: 0
  2 WW  :    15  max -4  min -6  >=0: 0   Huelle max -1 >=0: 0
  2 WY  :    42  max -1  min -9  >=0: 0   Huelle max -1 >=0: 0
  2 YY  :    21  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 OOO :    10  max -17  min -22  >=0: 0   Huelle max - >=0: 0
  3 OOV :    60  max -11  min -21  >=0: 0   Huelle max - >=0: 0
  3 OOW :    60  max -10  min -20  >=0: 0   Huelle max - >=0: 0
  3 OOY :    70  max -9  min -21  >=0: 0   Huelle max - >=0: 0
  3 OVV :    60  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVW :   180  max -4  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OVY :   180  max -5  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWW :    75  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OWY :   210  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 OYY :   105  max -3  min -15  >=0: 0   Huelle max -1 >=0: 0
  3 VVV :     8  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVW :    70  max -4  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VVY :    60  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VWW :    78  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 VWY :   210  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 VYY :    90  max -4  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WWW :    20  max -3  min -9  >=0: 0   Huelle max -1 >=0: 0
  3 WWY :    99  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 WYY :   122  max -2  min -12  >=0: 0   Huelle max -1 >=0: 0
  3 YYY :    35  max -7  min -15  >=0: 0   Huelle max - >=0: 0
Gruppenrate |IuJ|/kappa: beste 4/1 (Y1-1-1+W1), schlechteste 1/2 (O5)
Guenstige (|IuJ|-5k>=0) Vereinigungen: 0 Zeilen
M_k exakt (k=1..2): flatV=[1, 10, 35] flatW=[1, 7, 18]
  k=1: M_k=4 (5k=5, -1)  V=<1,1,1,1,1>  W=<1,1,-1,-1,-1>  getoetet=[1, 2, 9, 22]
        |A(V)|=2 |B(W)|=2 Omega=0 Y=4 sum eW=0 Block=nein
  k=2: M_k=9 (5k=10, -1)  V=<1,0,0,0,1;0,2,1,1,0>  W=<3,0,0,-1,-1;0,1,-1,0,0>  getoetet=[1, 3, 5, 6, 8, 12, 18, 20, 21]
        |A(V)|=7 |B(W)|=7 Omega=1 Y=8 sum eW=3 Block=nein
M_k mit kontrahierten Traegern X_t, Y_t statt V_t, W_t: k=1: 4 (-1)  k=2: 9 (-1)

=== Uebersicht
Name | Art | m | r | Delta_A Delta_B Delta_C | |Y| |Omega|
  3x2x5-r25-hk71 | Datei | 5 | 25 | 0 0 9 | 20 5
  3x2x6-r30-hk71 | Datei | 6 | 30 | 0 0 12 | 24 6
  3x2x7-r35-hk71 | Datei | 7 | 35 | 0 0 8 | 28 7
  3x2x8-r40-hk71 | Datei | 8 | 40 | 0 0 6 | 32 8
  3x2x5-r25-s422e | Datei, Flip-Suche | 5 | 25 | 0 0 6 | 20 5
  3x2x7-r35-s422a | Datei, Flip-Suche | 7 | 35 | 1 1 31 | 27 8
  3x2x5-r25-nf-hk71 | Datei, Basiswechsel | 5 | 25 | 0 0 9 | 20 5
  3x2x7-r35-nf-hk71 | Datei, Basiswechsel | 7 | 35 | 0 0 8 | 28 7
  hk45 | Datei, direkte Summe | 9 | 45 | 0 0 18 | 36 9
  hk45_perturbed | Datei, gestoert | 9 | 45 | nicht exakt
  3x2x5-r30-naiv | Datei, Schulmethode | 5 | 30 | 0 0 0 | 30 0
  hk3 | Block | 3 | 15 | 0 0 6 | 12 3
  strassen+4 | Block | 2 | 11 | 0 0 0 | 10 1
  schul-1 | Block | 1 | 6 | 0 0 0 | 6 0
  dual-321 | Block, Delta_A>0 | 1 | 6 | 2 0 0 | 4 2
  hk3+st | Summe | 5 | 26 | 0 0 6 | 22 4
  st+st | Summe | 4 | 22 | 0 0 0 | 20 2
  hk3+sb1 | Summe | 4 | 21 | 0 0 6 | 18 3
  hk5+hk3 | Summe | 8 | 40 | 0 0 15 | 32 8
  s422e+hk3 | Summe | 8 | 40 | 0 0 12 | 32 8
  hk5+sb1 | Summe | 6 | 31 | 0 0 9 | 26 5
  hk5+dual | Summe, Delta_A>0 | 6 | 31 | 2 0 9 | 24 7
  hk3+dual | Summe, Delta_A>0 | 4 | 21 | 2 0 6 | 16 5
  schul-8 | Schulmethode | 8 | 48 | 0 0 0 | 48 0
  hk5+hk5 | Summe | 10 | 50 | 0 0 18 | 40 10
  hk5+s422e | Summe | 10 | 50 | 0 0 15 | 40 10
  hk7+hk3 | Summe | 10 | 50 | 0 0 14 | 40 10
  s422a+hk3 | Summe, Delta_A>0 | 10 | 50 | 1 1 37 | 39 11
  hk5-bw | Basiswechsel | 5 | 25 | 0 0 9 | 20 5
  s422e-bw | Basiswechsel | 5 | 25 | 0 0 6 | 20 5

=== Musterpruefung
(V1) Klasse, Delta_B=0: Anzahl  D+,False:2  D+,True:3  D0opt,True:16  D0sub,True:8
  3x2x5-r25-hk71: Klasse D0opt, Linien 10, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  3x2x6-r30-hk71: Klasse D0opt, Linien 12, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  3x2x7-r35-hk71: Klasse D0opt, Linien 14, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  3x2x8-r40-hk71: Klasse D0opt, Linien 16, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  3x2x5-r25-s422e: Klasse D0opt, Linien 10, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  3x2x7-r35-s422a: Klasse D+, Linien 20, Linienbelegung [1]..[3], V2 nein, Paare mit gleichem Punkt a: ja
  3x2x5-r25-nf-hk71: Klasse D0opt, Linien 10, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  3x2x7-r35-nf-hk71: Klasse D0opt, Linien 14, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  hk45: Klasse D0opt, Linien 18, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  3x2x5-r30-naiv: Klasse D0sub, Linien 5, Linienbelegung [6]..[6], V2 nein, Paare mit gleichem Punkt a: ja
  hk3: Klasse D0opt, Linien 6, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  strassen+4: Klasse D0sub, Linien 3, Linienbelegung [2]..[4], V2 nein, Paare mit gleichem Punkt a: ja
  schul-1: Klasse D0sub, Linien 1, Linienbelegung [6]..[6], V2 nein, Paare mit gleichem Punkt a: ja
  dual-321: Klasse D+, Linien 1, Linienbelegung [4]..[4], V2 nein, Paare mit gleichem Punkt a: ja
  hk3+st: Klasse D0sub, Linien 9, Linienbelegung [2]..[4], V2 nein, Paare mit gleichem Punkt a: ja
  st+st: Klasse D0sub, Linien 6, Linienbelegung [2]..[4], V2 nein, Paare mit gleichem Punkt a: ja
  hk3+sb1: Klasse D0sub, Linien 7, Linienbelegung [2]..[6], V2 nein, Paare mit gleichem Punkt a: ja
  hk5+hk3: Klasse D0opt, Linien 16, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  s422e+hk3: Klasse D0opt, Linien 16, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  hk5+sb1: Klasse D0sub, Linien 11, Linienbelegung [2]..[6], V2 nein, Paare mit gleichem Punkt a: ja
  hk5+dual: Klasse D+, Linien 11, Linienbelegung [2]..[4], V2 nein, Paare mit gleichem Punkt a: ja
  hk3+dual: Klasse D+, Linien 7, Linienbelegung [2]..[4], V2 nein, Paare mit gleichem Punkt a: ja
  schul-8: Klasse D0sub, Linien 8, Linienbelegung [6]..[6], V2 nein, Paare mit gleichem Punkt a: ja
  hk5+hk5: Klasse D0opt, Linien 20, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  hk5+s422e: Klasse D0opt, Linien 20, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  hk7+hk3: Klasse D0opt, Linien 20, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  s422a+hk3: Klasse D+, Linien 26, Linienbelegung [1]..[3], V2 nein, Paare mit gleichem Punkt a: ja
  hk5-bw: Klasse D0opt, Linien 10, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
  s422e-bw: Klasse D0opt, Linien 10, Linienbelegung [2]..[2], V2 ja, Paare mit gleichem Punkt a: ja
(V2) Klasse, V2 erfuellt, gleicher Punkt: Anzahl  D+,False,True:5  D0opt,True,True:16  D0sub,False,True:8
(V3) Klasse, Zeuge, M_k-5k: Anzahl  D+,Block,+1:2  D+,kein Block,-2:2  D+,kein Block,-1:1  D+,kein Block,+0:3  D0opt,Block,+0:5  D0opt,kein Block,-1:31  D0sub,Block,+1:5  D0sub,kein Block,+0:4  D0sub,kein Block,+2:2  D0sub,kein Block,+3:1  D0sub,kein Block,+4:1  D0sub,kein Block,+5:1
     dasselbe mit kontrahierten Traegern:  D+,Block,+1:2  D+,kein Block,-2:2  D+,kein Block,-1:1  D+,kein Block,+0:3  D0opt,Block,+0:5  D0opt,kein Block,-1:28  D0opt,kein Block,+0:3  D0sub,Block,+1:5  D0sub,kein Block,+0:4  D0sub,kein Block,+2:2  D0sub,kein Block,+3:1  D0sub,kein Block,+4:1  D0sub,kein Block,+5:1
Rate |IuJ|/kappa bei kappa<=m-3, Klasse D0opt: beste 15/3 (3x2x6-r30-hk71 B0-2), beste ohne Blockgruppe 4/1 (3x2x5-r25-hk71 Y001+W3), schlechteste 1/2 (3x2x5-r25-hk71 O11)
Rate |IuJ|/kappa bei kappa<=m-3, Klasse D0sub: beste 6/1 (3x2x5-r30-naiv V1), beste ohne Blockgruppe 6/1 (3x2x5-r30-naiv V1), schlechteste 1/2 (hk3+st O7)
Rate |IuJ|/kappa bei kappa<=m-3, Klasse D+: beste 6/1 (hk5+dual V1), beste ohne Blockgruppe 6/1 (hk5+dual V1), schlechteste 1/2 (3x2x7-r35-s422a O6)
```
