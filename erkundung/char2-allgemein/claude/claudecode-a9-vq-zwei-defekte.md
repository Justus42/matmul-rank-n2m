Außerhalb der Stufen, ungeprüft, kein Status.

# Zwei leere Defektgeraden mit gemeinsamem J: Schnitt der Räume A_{n_H}U_H (A₉, ρ = 3, Charakteristik 2, Tripel (6, 4, 0), j = 1, p_H = 6, D = ∅)

Auftrag: `erkundung/char2-allgemein/claude/auftrag-claudecode-a9-vq-zwei-defekte.md`. Kürzel (Pfade unter `erkundung/char2-allgemein/claude/`): VQ = `chatgpt-a9-vn6.md`, OG = `opus-gegenlesung-a9-vn6.md`, VN = `chatgpt-a9-sechs-vier-null.md`. Schreibweise: A_h := A_{n_{H_h}} U_{H_h} ⊆ V∞, J = F j_* mit j_* = Σ_L c_L w_L. Eine „Lage“ ist eine Konfiguration im Minimaltyp aus OG §3.2: ein Punkt P mit drei Λ-Markierungen (Block P² ⊗ (P^[2])^⊥), 15 einfache Blöcke Q² ⊗ ν_L, exakte Inzidenzen, alle H leer, p_H = 6, Blockrang 17, kubischer Rang der beteiligten Normalen voll, VQ2 für alle beteiligten H mit einem gemeinsamen c.

## Übersicht

| Körper | Methode | Zahl der Lagen | größte Schnittdimension | Jacobi-Rang |
|---|---|---:|---:|---|
| GF(2⁸) | Stichproben, zwei H, duale Zahlen | 200 | 1 | Lagen: 43 Gleichungen vom Rang 43, Dimension 25. Lage ↦ (J, A₁, A₂): Rang 22, mit drei Bahntangenten 25 |
| GF(2¹⁶) | dasselbe | 50 | 1 | wie GF(2⁸) |
| GF(2⁸), GF(2¹⁶) | Stichproben, drei H | 60 + 30 | 1 | Lagen: Dimension 22. Abbildung: Rang 19, mit Bahntangenten 22 |
| GF(2⁸) | Stichproben, vier H (Vorfilter OG) | 30 | 1 | Lagen: Dimension 19. Abbildung: Rang 16, mit Bahntangenten 19 |
| GF(8) | gezielte Suche, zwei H | 0 (10⁸ Versuche) | — | — |
| GF(16) | gezielte Suche, zwei H | 2 419 434 | 2 (100 Lagen) | Bedingung dim ≥ 2: Rang 4 an allen 100 Treffern |
| GF(32) | gezielte Suche, zwei H | 3 906 289 | 2 (8 Lagen) | Bedingung dim ≥ 2: Rang 4 an allen 8 Treffern |
| GF(16) | gezielte Suche, drei H | 26 187 (78 561 Paare) | 2 (14 Paare) | in der Dreierfamilie Rang 3 (11-mal) und 4 (3-mal); dieselben Punkte in der Zweierfamilie: Rang 4 (14-mal) |
| alle | dim = 3 (A₁ = A₂) | — | nie erreicht | Kodimension 10 im Konfigurationsraum; erwartete Trefferrate etwa q⁻¹⁰, Suche nicht durchführbar (§2.5) |

**gerechnet (Programm)** — Ergebnis: dim(A₁ ∩ A₂) ≥ 2 ist im Minimaltyp für zwei leere H mit gemeinsamem J erreichbar. An jedem der 108 Treffer hat der Jacobi-Rang der Bedingung den vollen Wert 4. Dort ist der Ort glatt von der Kodimension 4 in der 25-dimensionalen Lagenfamilie, hat also die lokale Dimension 21. Die Trefferraten über GF(16) und GF(32) liegen bei etwa 2,7 · q⁻⁴ bzw. 2,1 · q⁻⁴. Das passt zur Kodimension 4. Für zwei und für drei H mit gemeinsamem J ist der Schnitt nur in J demnach das allgemeine Verhalten und keine Eigenschaft der Lage. Die 46 Beispiele von OG stammen aus der Familie mit vier H. Diese Familie habe ich nicht durchsucht; dort erwartet die Zählung 15 als Dimension (§1.5), gemessen ist das nicht. In allen Treffern ist die Schnittdimension genau 2; dim = 3 trat nie auf und ist mit Zufallssuche nicht erreichbar. Lagen mit VQ2 für ein drittes H und einem Paar der Dimension 2 gibt es über GF(16) (14 Paare). Dort schneidet das dritte A die beiden anderen jeweils nur in J. In der Dreierfamilie ist der Jacobi-Rang an den meisten Treffern nur 3; das ist offen (§2.4).

**hergeleitet (Prosa)** — Nebenbefund für jede künftige Dimensionszählung in diesem Rahmen: Translationen und Streckungen der affinen Ebene wirken auf V∞ nur über a², b², λ². **Charakteristik 2:** Ihre erste Ableitung verschwindet. Ein Jacobi-Rang der Abbildung Lage ↦ (A₁, A₂) unterschätzt die Bilddimension deshalb um 3 (§1.4).

## 0. Lesestand und Offenlegung

**übernommen (Quelle)** — `main` bei Commit `b94cbb2dafd2515748caad0929a6c60275a2e718`, mit dem Arbeitszweig gleich. Blobs: `CLAUDE.md` `1152cc52`, Auftrag `4ee91724`, VQ `ee9b5990`, OG `795e9d11`, VN `d0e67050`.

**hergeleitet (Prosa)** — Nach der Leseregel des Auftrags gelesen: `CLAUDE.md` (auch als Systemeinblendung), der Auftrag, VQ ganz, OG ganz mit allen Anhängen, VN ganz. Nicht geöffnet: `PROTOKOLL.md`, `STATUS.md`, `LOG.md`, `pruefung-*.md`, die Übergaben, `erkundung/lage-n2m.md`, `versuche/` und alle anderen Dateien. Zu sehen waren außerdem nur Dateinamen und Commitbetreffe: die ersten 80 Einträge des Verzeichnisses `erkundung/char2-allgemein/claude/` und der Betreff des letzten Merge-Commits auf `main`. Inhaltlich ist daraus nichts eingegangen. Der Python-Code aus OG Anhang B ist als unabhängige Nachrechnung wiederverwendet (§2.2). Keine Subagenten, keine Fremdmodelle. Ein Rechenblock, Verbrauch in §4.

## 1. Teilfrage 1: Kodimension

### 1.1 Parametrisierung der Lagen

**übernommen (Quelle)** — VQ1, VQ2 und ihre Gleichwertigkeit nach OG §2: VQ2 für H gilt genau dann, wenn j_* ∈ A_H. Der Minimaltyp, die Zählung τ₃ + 2τ₄ = 1 + e′ und die Blockzerlegung ohne weitere Unbekannte stammen aus OG §3.2. Der Vorfilter für vier H stammt aus OG §3.3. A_H ⊆ V∞ und dim A_H = 3 stammen aus VQ §1 und VN3.

**hergeleitet (Prosa)** — Zwei H. Normiere t_{H₁} = 1 und setze s = t_{H₂}. Elimination von c_L aus VQ2 gibt für jedes L die eine Gleichung

  G_L(n₁) D_L(n₂) = s · G_L(n₂) D_L(n₁).

Dabei ist G_L(n_h) = ∏_i (α_h + t_{Li} β_h) mit α_h = n_h(A_L) und β_h = n_h(δ_L); die t_{Li} sind die Parameter der Markierungen A_L + t δ_L. Bei gegebenen t_{L1}, t_{L2} ist die Gleichung affin-linear in t_{L3} und liefert t_{L3} rational. Danach ist c_L = G_L(n₁)/D_L(n₁). **Charakteristik 2:** Pluszeichen überall. Freie Parameter:

- P: 2,
- drei Richtungen von Λ₀, Λ₁, Λ₂ durch P: 3,
- drei weitere Λ-Normalen: 6,
- zwei H-Normalen: 4,
- s: 1,
- Markierungsparameter: 1 je Gerade durch P (dort ist eine Markierung P), 2 je weitere Gerade, zusammen 9.

Das sind 25. Dieselbe Zahl gibt die Zählung nach OG §5: 16 Normalenkoordinaten, 18 Markierungen, 6 + 2 − 1 Skalare, abzüglich 12 VQ2-Gleichungen und 4 Dreifachpunktgleichungen.

**hergeleitet (Prosa)** — Drei H. Je L legen zwei Gleichungen (H₂ und H₃ gegen H₁) die elementarsymmetrischen Funktionen σ₁, σ₂ der beiden übrigen Markierungsparameter linear fest. Diese müssen als Wurzeln von x² + σ₁x + σ₂ in F liegen. **Charakteristik 2:** Wurzeln über die Tabelle y ↦ y² + y. Die Dimension ist 22. Vier H: Vorfilter von OG, Dimension 19.

### 1.2 Dimension der Lagen

**gerechnet (Programm)** — Unbekannte bei m H:

- alle Normalen mit drei Koordinaten,
- alle 18 Markierungen mit zwei affinen Koordinaten,
- c_L und t_h.

Gleichungen:

- 18 Inzidenzen n_L(Q_{Li}) = 0,
- 4 für den gemeinsamen Punkt P,
- 6m VQ2-Gleichungen c_L D_L(n_h) + t_h G_L(n_h) = 0,
- je Normale eine projektive Normierung, dazu c₀ fest.

Die Jacobi-Matrix wird mit dualen Zahlen über GF(2^k) exakt gebildet. Bei m = 2 hat sie 43 Zeilen und 68 Spalten und an allen 250 Stichproben (GF(2⁸), GF(2¹⁶)) den Rang 43. Die Lagenfamilie ist dort glatt von der Dimension 25. Bei m = 3 sind es 50 × 72, Rang 50, Dimension 22; bei m = 4 sind es 57 × 76, Rang 57, Dimension 19. Das stimmt mit §1.1 und mit OG §5 (19 für vier H) überein. In allen Stichproben ist dim(A_h ∩ A_{h′}) = 1.

### 1.3 Die Bedingung als Rückzug aus einem festen Konfigurationsraum

**hergeleitet (Prosa)** — V = ker tr ist ein fester 17-dimensionaler Teilraum des 18-dimensionalen symmetrischen Tensorraums. π₀ ist eine feste lineare Abbildung. Also ist V∞ = V ∩ ker π₀ ein fester 8-dimensionaler Raum; nur die Blockzerlegung hängt von der Lage ab. Die Abbildung

  Θ: Lage ↦ (J, A₁, A₂) ∈ I := {(J, A₁, A₂) : J ⊆ A₁ ∩ A₂} ⊆ P(V∞) × Gr(3, V∞)²

hat einen glatten Zielraum der Dimension 7 + 10 + 10 = 27. Darin liegen zwei Orte:

- Σ₂ = {dim(A₁ ∩ A₂) ≥ 2}. Zählung: Z ∈ Gr(2, 8) gibt 12, J ∈ P(Z) gibt 1, A_h ⊇ Z gibt je 5, zusammen 23. Kodimension 4. Normalenraum an einem Punkt mit dim = 2: Hom(Z/J, V∞/(A₁ + A₂)), Dimension 1 · 4 = 4.
- Σ₃ = {A₁ = A₂}. Zählung: 7 + 10 = 17, Kodimension 10. Normalenraum Hom(A/J, V∞/A), Dimension 2 · 5 = 10.

Die Bedingungen des Auftrags sind Θ⁻¹(Σ₂) und Θ⁻¹(Σ₃).

**hergeleitet (Prosa)** — Folge für die Messung: An einer zufälligen Lage ist die Bedingung nicht erfüllt. Ihr Jacobi-Rang ist dort nicht erklärt; die definierenden Minoren verschwinden nicht. Die Transversalität lässt sich nur an Punkten des Ortes prüfen, also an Treffern (§2.3). An zufälligen Lagen lässt sich der Rang von dΘ messen, also die Dimension des Bildes in I.

### 1.4 Rang von Θ und drei unsichtbare Richtungen

**gerechnet (Programm)** — An allen 250 Stichproben mit m = 2 hat dΘ den Rang 22. Teilränge: Lage ↦ J hat 7, also voll in P(V∞); Lage ↦ A₁ hat 15, also voll in Gr(3, 8); Lage ↦ (A₁, A₂) hat 22. Der Kern von dΘ ist dreidimensional; die Fasermessung steht in Anhang C. Die Kernrichtungen ändern nur die Koordinaten n₀ der Normalen und verschieben die Markierungen. Eine davon verschiebt alle Markierungen um (1, 0) und ändert nur die n₀; das ist die infinitesimale Translation.

**hergeleitet (Prosa)** — Erklärung. Eine affine Abbildung P ↦ gP (die erste Koordinate bleibt 1) wirkt auf Tensoren P² ⊗ h durch g ⊗ g ⊗ (g^[2])^{−T}; die Strukturen tr, π₀, V∞ und Σ_i bleiben erhalten. Auf V∞ liegt der symmetrische Faktor in Sym²⟨e₁, e₂⟩. Eine Translation (x, y) ↦ (x + a, y + b) wirkt dort als h ↦ (h₀ + a²h₁ + b²h₂, h₁, h₂), eine Streckung um λ als h₀ ↦ λ²h₀. **Charakteristik 2:** (g^[2])^T ist unipotent und ist zu sich selbst invers; d(a²) = 0. Die drei Bahnen sind also nicht konstant, ihre erste Ableitung verschwindet aber. Θ ist längs dieser Bahnen inseparabel.

**gerechnet (Programm)** — Fügt man die drei Bahntangenten in den Parametern u = a², v = b², μ = λ² hinzu (explizit: der Anteil h₀ erhält h₁, h₂ bzw. h₀), so ist der Rang an allen Stichproben 25. Bei m = 3 sind es 19 + 3 = 22, bei m = 4 sind es 16 + 3 = 19, jeweils gleich der Lagendimension. Das Bild von Θ hat also die volle Dimension der Lagen: 25 in dem 27-dimensionalen I, Kodimension 2. Kontrollen ohne Abweichung:

- Residuen an der Lage null;
- alle Tangentenbilder in V∞;
- j_* bleibt in erster Ordnung in jedem A_h (Folge von VQ2, hier unabhängig nachgerechnet).

### 1.5 Erwartete Dimension

**hergeleitet (Prosa)** — Liegt das Bild von Θ allgemein zu Σ₂ und Σ₃, so ergibt sich:

| Familie | Dimension der Lagen | dim ≥ 2 (Kodimension 4) | dim = 3 (Kodimension 10) |
|---|---:|---:|---:|
| zwei H | 25 | 21 | 15 |
| drei H, ein Paar | 22 | 18 | 12 |
| vier H, ein Paar | 19 | 15 | 9 |

Die erwartete Dimension der Lösungsmenge ist in allen Fällen positiv, auch für dim = 3. Zum Vergleich: Gleichheit aller vier A_h hat im entsprechenden Raum I₄ (Dimension 7 + 4 · 10 = 47) die Kodimension 3 · 10 = 30. Die erwartete Dimension wäre 19 − 30 = −11, also negativ.

**offen** — Das sind Zählungen unter der Annahme allgemeiner Lage. Für dim ≥ 2 bei zwei H ist sie an den Treffern bestätigt (§2.3). Für dim = 3 und für die Gleichheit aller vier A_h fehlt jede Bestätigung. §2.4 zeigt bei drei H Hinweise auf einen Überschuss; die Zählungen für drei und vier H sind daher mit Vorsicht zu lesen.

## 2. Teilfrage 2: Gezielte Suche

### 2.1 Verfahren

**hergeleitet (Prosa)** — Eine vollständige Aufzählung scheidet aus: Selbst modulo der affinen Gruppe bleiben 19 Parameter, über GF(8) also 8¹⁹ Wahlen. Gezielt erzwungen wird deshalb alles außer der Schnittbedingung selbst. Liegen die Normalen fest, betrifft jede Bedingung an den Markierungen einer Geraden L nur L. Eine Markierung von L darf weder auf einer anderen Λ-Geraden liegen (Exaktheit) noch auf einem H; damit sind Zusammenfälle zwischen Geraden schon ausgeschlossen. Für q ≤ 256 werden deshalb je L alle zulässigen Markierungstripel aufgezählt: VQ2 ist linear in t_{L3} (zwei H) bzw. linear in (σ₁, σ₂) (drei H). Eines wird gleichverteilt gewählt. Bei drei H werden zusätzlich alle (t_{H₂}, t_{H₃}) ∈ (F*)² auf Zulässigkeit der drei Geraden durch P getestet, und eines der zulässigen Paare wird gleichverteilt gewählt. Danach folgen Blockrang 17, kubischer Rang und die Kontrolle j_* ∈ A_h. Die Bedingung dim ≥ 2 wird nicht linearisiert, sondern am Rang von [A₁ | A₂] getestet. Erwartete Rate je Lage bei Kodimension 4: etwa q⁻⁴. Die Stichprobe ist gleichverteilt in den Normalen und (bei zwei H) in t_H und, gegeben diese, in den Markierungen; über alle Lagen zusammen ist sie nicht genau gleichverteilt.

### 2.2 Ergebnisse

**gerechnet (Programm)** — Läufe des Rechenblocks (Anhang C):

| Körper | Familie | Versuche | Lagen | Paare mit dim 2 | Rate je Paar | Rate · q⁴ |
|---|---|---:|---:|---:|---:|---:|
| GF(8) | zwei H | 10⁸ | 0 | — | — | — |
| GF(16) | zwei H | 9 · 10⁷ | 2 419 434 | 100 | 4,13 · 10⁻⁵ | 2,7 |
| GF(32) | zwei H | 2 · 10⁷ | 3 906 289 | 8 | 2,05 · 10⁻⁶ | 2,1 |
| GF(16) | drei H | 4,8 · 10⁸ | 26 187 (78 561 Paare) | 14 | 1,78 · 10⁻⁴ | 11,7 |

**gerechnet (Programm)** — Bei zwei H fällt die Rate von GF(16) nach GF(32) um den Faktor 20. Kodimension 4 sagt 16 voraus, Kodimension 3 sagt 8, Kodimension 5 sagt 32. Mit 8 Treffern über GF(32) ist der Zufallsfehler etwa ±35 %. Die Zahlen passen zu 4. Alle Treffer haben genau dim 2; dim 3 kam nie vor. Über GF(8) entstand in 10⁸ Versuchen keine gültige Lage. Fast alle Versuche (99 999 707) scheiterten schon im Generator: P auf einer weiteren Geraden oder auf einem H, p_H ≠ 6 oder kein zulässiges Markierungstripel auf einer Geraden. Am Blockrang 17 scheiterten 293 Kandidaten.

**hergeleitet (Prosa)** — In jedem Treffer gilt Z ∩ W = J für Z = A₁ ∩ A₂. Denn Z ⊆ A₁, und A₁ ∩ W = J (Quartikkern bei p_H = 6, VN3; in OG an 46 Beispielen nachgerechnet). Der zusätzliche Vektor in Z liegt also nicht in W.

**gerechnet (Programm)** — Unabhängige Nachrechnung mit dem Python-Code aus OG Anhang B (andere Basis des Dreifachblocks, andere Lösungsroutine): zwei Treffer eines Vorlaufs über GF(16) (mit der Endfassung reproduzierbar: `./vq_pair search 2 4 2000000 12 3`), Treffer 1 über GF(32) (Startwert 102) und Treffer 1 der Dreierfamilie (Startwert 304). Kontrolliert wurden VQ2, Exaktheit, die 16 Blockpunkte, Blockrang 17, kubischer Rang 8 bzw. 9 und j_* ∈ A_h. Die Schnittdimensionen stimmen überein: [2], [2], [2] und [1, 1, 2] (Anhang C).

### 2.3 Jacobi-Rang der Bedingung an den Treffern

**gerechnet (Programm)** — An einem Treffer mit Z = A₁ ∩ A₂ der Dimension 2 wähle z ∈ Z ∖ J mit z = B₁x₁ = B₂x₂. Dabei ist B_h die Basis von A_h aus U_H. Für jede Tangente τ der Lagenfamilie ist (dB₁ x₁ + dB₂ x₂) mod (A₁ + A₂) ∈ V∞/(A₁ + A₂) die Ableitung der Bedingung in Richtung τ; das ist die Normalenkomponente nach §1.3. Ihr Rang über die 25 Tangenten ist an allen 100 Treffern über GF(16) und an allen 8 über GF(32) gleich 4. Die Lagenfamilie ist dort glatt (Rang 43). Nach dem Jacobi-Kriterium ist Θ⁻¹(Σ₂) an jedem Treffer glatt von der Kodimension 4, hat also die lokale Dimension 21 über dem algebraischen Abschluss. Damit ist die Zählung 25 − 4 = 21 aus §1.5 an diesen Punkten bestätigt.

**hergeleitet (Prosa)** — Die Bahnen aus §1.4 liegen ganz in Θ⁻¹(Σ₂), denn die affine Gruppe erhält Schnittdimensionen. Ihre Unsichtbarkeit in erster Ordnung senkt den gemessenen Rang daher nicht.

### 2.4 Ein drittes H

**gerechnet (Programm)** — (a) An jedem Treffer der Zweierfamilie wurden alle Geraden über dem Körper durchsucht. Gesucht waren Geraden n, die leer sind, p = 6 haben und VQ2 mit demselben c erfüllen. Keine erfüllt alle sechs L-Gleichungen. Über alle 100 Treffer über GF(16) zusammen waren 2377 Geraden zulässig; davon erfüllt eine fünf Gleichungen, 3 erfüllen vier, 84 erfüllen drei. Über GF(32) (8 Treffer, 3091 zulässige Geraden) erfüllt keine mehr als drei. Bei zufälliger Lage erwartet man je Treffer etwa (Zahl zulässiger Geraden) · q⁻⁵, also rund 2 · 10⁻⁵ über GF(16) und 1 · 10⁻⁵ über GF(32). Diese Suche hat daher keine Aussagekraft.

**gerechnet (Programm)** — (b) Aussagekräftig ist die Dreierfamilie, in der VQ2 für drei H von vornherein gilt. Über GF(16) gibt es 14 Lagen, in denen ein Paar die Dimension 2 hat. In jeder davon hat genau ein Paar die Dimension 2; die beiden anderen Paare haben Dimension 1. Das dritte A_h trifft die beiden anderen also nur in J. Jacobi-Rang der Bedingung innerhalb der 22-dimensionalen Dreierfamilie: 3 an 11 Treffern, 4 an 3 Treffern. Dieselben 14 Punkte in der Zweierfamilie (das dritte H weggelassen): Rang 4 an allen 14.

**offen** — Deutung von (b). Die Dreierfamilie trifft den glatten 21-dimensionalen Ort der Zweierfamilie an den meisten Treffern nicht transversal. Dazu kommt die Rate je Paar: 11,7 · q⁻⁴ = 0,73 · q⁻³, also deutlich über der Rate der Zweierfamilie (2,7 · q⁻⁴). Beides deutet darauf hin, dass die Bedingung dim ≥ 2 in der Dreierfamilie eine Komponente der Kodimension 3 hat (lokale Dimension 19 statt der erwarteten 18). Entschieden ist das nicht: 14 Treffer über einem Körper mit 16 Elementen, und nicht transversale Punkte können über kleinen Körpern gehäuft auftreten. Prüfen ließe es sich durch eine Suche in der Dreierfamilie über GF(32) oder durch eine lokale Dimensionsbestimmung an einem Treffer. Ein Überschuss mit wachsender Zahl der H wäre für die Frage A₁ = … = A₄ = D⁺ wichtiger als die Zählung in §1.5.

### 2.5 dim = 3

**hergeleitet (Prosa)** — Für A₁ = A₂ ist die Rate je Lage bei Kodimension 10 etwa c · q⁻¹⁰. Mit c ≈ 2,7 wie bei dim ≥ 2 ist das über GF(16) rund 2,5 · 10⁻¹². Bei etwa 10⁴ gültigen Lagen je Sekunde und Kern (Zweierfamilie über GF(16) gemessen) wären rund 4 · 10¹¹ Lagen nötig, also etwa 4 · 10⁷ Kernsekunden, gut ein Kernjahr je erwarteten Treffer. Über GF(32) ist es schlechter, über GF(8) gab es keine Lagen. Auch eine Suche nur auf dem Ort dim ≥ 2 hilft nicht: Dort fehlen noch 6 Bedingungen (Rate q⁻⁶), und jeder Punkt dieses Ortes kostet etwa 2,4 · 10⁴ Lagen; das ist dieselbe Größenordnung. Nötig wäre eine algebraische Reduktion der Gleichung A₁ = A₂, etwa eine Darstellung, in der sie in einigen Parametern linear wird. Das habe ich nicht versucht.

**offen** — Ob A₁ = A₂ bei zwei leeren H mit gemeinsamem J vorkommt, bleibt offen. Die Zählung erwartet eine 15-dimensionale Lösungsmenge, wenn allgemeine Lage herrscht. Die Rechnung bestätigt das nicht und schließt es nicht aus.

## 3. Was die Rechnung finden kann und was nicht

**hergeleitet (Prosa)** — Sie kann:

- Punkte der Lagenfamilie im Minimaltyp über GF(2^k) mit dim(A_h ∩ A_{h′}) ≥ 2 finden, mit einer Rate von etwa q⁻⁴ je Lage;
- an solchen Punkten den Jacobi-Rang messen und damit die lokale Dimension des Ortes über dem algebraischen Abschluss bestimmen;
- die Bilddimension von Θ messen, mit dem Zusatz für die drei inseparablen Richtungen.

**hergeleitet (Prosa)** — Sie kann nicht:

- dim = 3 finden (Rate etwa q⁻¹⁰);
- über GF(8) überhaupt Lagen finden;
- andere Blocktypen erfassen (τ₄ = 1 oder e′ ≥ 1);
- die Operatoren T, N, die Rahmen, die Paarrelationen, RE1, die Begleiteigenbasis, Rang B = 16 oder die gemeinsame Basis (k, Tk, Nk) erfassen;
- die volle kubische Unisolvenz der zehn Normalen erfassen (bei zwei H nur Rang 8);
- die Familie mit vier H über GF(16) durchsuchen: Ein Eichlauf (`search 4 4 1000000 42`, nicht in Anhang C) ergab in 10⁶ Versuchen keine Lage, und die Paarrate wäre etwa 6 · q⁻⁴ je Lage.

**hergeleitet (Prosa)** — Ein Treffer zeigt nur, dass die hier modellierten Bedingungen über diesem Körper zusammen mit dim ≥ 2 erfüllbar sind. Leere über einem kleinen Körper (GF(8), dim = 3) schließt nichts aus. Ein Treffer ist kein Kandidat für das Tripel (6, 4, 0), sondern höchstens ein Ausgangspunkt für die übrigen Stufen von VQ3. Die Raten sind Schätzungen mit einer nicht genau gleichverteilten Stichprobe (§2.1).

## 4. Rechenblock

**gerechnet (Programm)** — Ein Rechenblock, auf vier Kernen. Teil 1 (`run_block.sh`) lief 4 min 11 s bei 13 min 34 s Prozessorzeit. Die Wiederholung der Dreierfamilie mit Startwert 207 dauerte 20 s. Teil 2 (`run_block2.sh`) lief 1 min 58 s bei 7 min 49 s Prozessorzeit. Vorher liefen Vorläufe von zusammen etwa 2 Minuten Prozessorzeit: Entwicklung, Eichung, Fasermessung, eine Generatorfassung ohne Aufzählung. Dazu kommen die Python-Nachrechnung (wenige Sekunden), ein Kontrolllauf des aus diesem Bericht ausgeschnittenen Programms (6 s) und ein Fehlstart ohne Rechnung (fehlendes `/usr/bin/time`). Insgesamt etwa 8 Minuten Wandzeit und 24 Minuten Prozessorzeit. Keine Subagenten, keine Fremdmodelle.

**gerechnet (Programm)** — Hinweis zur Rohausgabe. Der Teil „search m=3“ in `out_p4.txt` lief noch ohne die Zusatzzeilen „seen with H_a, H_b only“; diese Ausgabe wurde erst danach eingebaut. Die Wiederholung `out_p5.txt` mit der Endfassung und demselben Startwert gibt dieselben zwei Treffer und ergänzt diese Zeilen. In der Summe der Dreierfamilie (§2.2) zählt `out_p4.txt`, `out_p5.txt` nicht noch einmal. Alle übrigen Läufe stammen aus der Endfassung des Programms in Anhang B.

## Anhang A: Lauf und benötigte Dateien

**gerechnet (Programm)** — `vq_pair.c` ist eine einzelne C-Datei. Sie bindet sich selbst zweimal über den Präprozessor ein, einmal für Körperelemente und einmal für duale Zahlen. Sie braucht nur die C-Standardbibliothek und keine Datei aus dem Repo. Übersetzt mit gcc 13.3.0: `gcc -O2 -o vq_pair vq_pair.c`. Aufrufe:

- `./vq_pair jac m k Stichproben Startwert` für die Jacobi-Ränge an zufälligen Lagen,
- `./vq_pair search m k Versuche Startwert [Ausgabezahl]` für die Suche,
- `./vq_pair fiber m k Stichproben Startwert` für die Faser von dΘ.

`run_block.sh` und `run_block2.sh` (Anhang B) liegen neben `vq_pair.c` und erzeugen die Dateien `out_p1.txt` … `out_p4.txt` und `out_m3_301.txt` … `out_m3_304.txt`. Die übrigen Läufe:

- `./vq_pair search 3 4 17200000 207 5` erzeugt `out_p5.txt` (in Anhang C ohne die Zeilen mit vier Leerzeichen am Anfang);
- `./vq_pair fiber 2 8 4 3` erzeugt `out_fiber.txt`.

**gerechnet (Programm)** — `verify_hit2.py` braucht zusätzlich `check_vn6.py`, den ersten Codeblock aus Anhang B von `opus-gegenlesung-a9-vn6.md`, im selben Ordner. Sonst nur die Python-Standardbibliothek (getestet mit Python 3.13.18). Aufruf: `python3 verify_hit2.py`.

## Anhang B: Code

`vq_pair.c`:

```c
/* vq_pair.c -- empty defect lines H with common J (VQ2), characteristic 2, triple (6,4,0),
 * subcase j = 1, p_H = 6, D = empty.  Minimal block type: one point P with three Lambda
 * markings (block P^2 (x) (P^[2])^perp, dimension 2) and 15 simple blocks Q^2 (x) nu_L.
 *
 * Families: m = 2, 3, 4 defect lines H_1..H_m, VQ2 for all of them with one common c.
 *   A_h := A_{n_{H_h}} U_{H_h}  (3-dim subspace of the fixed 8-dim V_inf).
 * Modes:
 *   jac    m k samples seed        Jacobian ranks at random points over GF(2^k) (dual numbers)
 *   search m k tries seed [maxpr]  random search for dim(A_h cap A_h') >= 2 over GF(2^k);
 *                                  at hits: Jacobian rank of the condition, scan for a further H
 * Build: gcc -O2 -o vq_pair vq_pair.c      (single file, includes itself once per number type)
 * Nothing else is modelled: no operators T, N, no frames, no pair relations, no RE1.
 */
#ifndef VQ_TEMPLATE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>

/* ------------------------------------------------------------------ GF(2^k) */
static int K, Q;
static int *EXPT, *LOGT, *HALF;              /* HALF[v] = y with y^2 + y = v, or -1 */
static const int POLY[17] = {0,0,0,0xB,0x13,0x25,0x43,0x83,0x11D,0,0,0,0,0,0,0,0x1100B};

static void field_init(int k) {
    K = k; Q = 1 << k;
    EXPT = malloc(sizeof(int) * 2 * Q); LOGT = malloc(sizeof(int) * Q); HALF = malloc(sizeof(int) * Q);
    char *seen = calloc(Q, 1);
    int x = 1;
    for (int i = 0; i < Q - 1; i++) {
        if (seen[x]) { fprintf(stderr, "polynomial not primitive\n"); exit(1); }
        seen[x] = 1; EXPT[i] = x; LOGT[x] = i;
        x <<= 1; if (x & Q) x ^= POLY[k];
    }
    if (x != 1) { fprintf(stderr, "polynomial not primitive\n"); exit(1); }
    for (int i = Q - 1; i < 2 * Q; i++) EXPT[i] = EXPT[i - (Q - 1)];
    LOGT[0] = 0; free(seen);
    for (int v = 0; v < Q; v++) HALF[v] = -1;
    for (int y = 0; y < Q; y++) { int v = 0; /* y^2 + y */
        v = (y ? EXPT[2 * LOGT[y]] : 0) ^ y; HALF[v] = y; }
}
static inline int fmul(int a, int b) { return (a && b) ? EXPT[LOGT[a] + LOGT[b]] : 0; }
static inline int finv(int a) { if (!a) { fprintf(stderr, "inverse of 0\n"); exit(1); } return EXPT[(Q - 1) - LOGT[a]]; }
static inline int fdiv(int a, int b) { return fmul(a, finv(b)); }

/* ------------------------------------------------------------------ dual numbers a + b*eps */
typedef struct { int a, b; } D;
static inline D dadd(D x, D y) { D r = {x.a ^ y.a, x.b ^ y.b}; return r; }
static inline D dmul(D x, D y) { D r = {fmul(x.a, y.a), fmul(x.a, y.b) ^ fmul(x.b, y.a)}; return r; }
static inline D dinv(D x) { int ia = finv(x.a); D r = {ia, fmul(fmul(ia, ia), x.b)}; return r; }  /* char 2 */

/* ------------------------------------------------------------------ RNG */
static uint64_t RS = 88172645463325252ULL;
static inline uint64_t rnd64(void) { RS ^= RS << 13; RS ^= RS >> 7; RS ^= RS << 17; return RS; }
static inline int frnd(void) { return (int)((rnd64() >> 20) & (uint64_t)(Q - 1)); }
static inline int frndnz(void) { int x; do x = frnd(); while (!x); return x; }

/* ------------------------------------------------------------------ plain linear algebra */
#define MAXC 96
static int rref(int *M, int r, int c, int *piv) {          /* in place, returns rank */
    int rk = 0;
    for (int col = 0; col < c && rk < r; col++) {
        int p = -1;
        for (int i = rk; i < r; i++) if (M[i * c + col]) { p = i; break; }
        if (p < 0) continue;
        if (p != rk) for (int k = 0; k < c; k++) { int t = M[p * c + k]; M[p * c + k] = M[rk * c + k]; M[rk * c + k] = t; }
        int iv = finv(M[rk * c + col]);
        for (int k = 0; k < c; k++) M[rk * c + k] = fmul(M[rk * c + k], iv);
        for (int i = 0; i < r; i++) if (i != rk && M[i * c + col]) {
            int f = M[i * c + col];
            for (int k = 0; k < c; k++) M[i * c + k] ^= fmul(f, M[rk * c + k]);
        }
        if (piv) piv[rk] = col;
        rk++;
    }
    return rk;
}
static int rank_of(const int *M, int r, int c) {
    if (r == 0) return 0;
    int *W = malloc(sizeof(int) * r * c); memcpy(W, M, sizeof(int) * r * c);
    int rk = rref(W, r, c, NULL); free(W); return rk;
}
/* null vectors x (length c) with M x = 0; returns their number, stored row-wise in out */
static int nullspace(const int *M, int r, int c, int *out) {
    int *W = malloc(sizeof(int) * (r > 0 ? r : 1) * c); int piv[MAXC];
    int rk = 0;
    if (r > 0) { memcpy(W, M, sizeof(int) * r * c); rk = rref(W, r, c, piv); }
    int ispiv[MAXC] = {0};
    for (int i = 0; i < rk; i++) ispiv[piv[i]] = 1;
    int n = 0;
    for (int f = 0; f < c; f++) if (!ispiv[f]) {
        int *v = out + n * c; memset(v, 0, sizeof(int) * c); v[f] = 1;
        for (int i = 0; i < rk; i++) v[piv[i]] = W[i * c + f];   /* char 2: no sign */
        n++;
    }
    free(W); return n;
}

static const int PI6[6] = {0, 0, 0, 1, 1, 2}, PJ6[6] = {0, 1, 2, 1, 2, 2};

/* ------------------------------------------------------------------ templated pipeline */
#define VQ_TEMPLATE
#define T int
#define TADD(x, y) ((x) ^ (y))
#define TMUL(x, y) fmul(x, y)
#define TINV(x) finv(x)
#define TNZ(x) ((x) != 0)
#define TISZ(x) ((x) == 0)
#define TZ 0
#define TO 1
#define FN(x) x##_p
#include __FILE__
#undef T
#undef TADD
#undef TMUL
#undef TINV
#undef TNZ
#undef TISZ
#undef TZ
#undef TO
#undef FN
#define T D
#define TADD(x, y) dadd(x, y)
#define TMUL(x, y) dmul(x, y)
#define TINV(x) dinv(x)
#define TNZ(x) ((x).a != 0)
#define TISZ(x) ((x).a == 0 && (x).b == 0)
static const D DZ = {0, 0}, DO = {1, 0};
#define TZ DZ
#define TO DO
#define FN(x) x##_d
#include __FILE__
#undef VQ_TEMPLATE

/* ------------------------------------------------------------------ configurations */
typedef struct {
    int m;
    int nl[6][3], nh[4][3];
    int AL[6][3], dL[6][3];       /* affine point and direction at infinity of Lambda_L */
    int tp[6][3];                 /* marking parameters: marking i of L is AL + tp*dL; L<3: i=0 is P */
    int mk[6][3][3];
    int c[6], th[4];
    int P[3];
} Lage;

static int DLn(const int n[3], int L, int nl[6][3]) {      /* D_L(n) = prod_{M!=L} det(n, n_L, n_M) */
    int r = 1, cr[3];
    for (int M = 0; M < 6; M++) if (M != L) { cross_p(nl[L], nl[M], cr); r = fmul(r, dot_p(n, cr)); }
    return r;
}
static int GLn(const int n[3], int mk[3][3]) { return fmul(fmul(dot_p(n, mk[0]), dot_p(n, mk[1])), dot_p(n, mk[2])); }

static void rand_normal(int n[3]) { do { n[0] = frnd(); n[1] = frnd(); n[2] = frnd(); } while (!n[1] && !n[2]); }

static int cubic_rank(int nn[][3], int N) {
    static const int mon[10][3] = {{3,0,0},{2,1,0},{2,0,1},{1,2,0},{1,1,1},{1,0,2},{0,3,0},{0,2,1},{0,1,2},{0,0,3}};
    int M[10 * 10];
    for (int a = 0; a < N; a++) for (int b = 0; b < 10; b++) {
        int v = 1;
        for (int i = 0; i < 3; i++) for (int e = 0; e < mon[b][i]; e++) v = fmul(v, nn[a][i]);
        M[a * 10 + b] = v;
    }
    return rank_of(M, N, 10);
}

/* binary cubic roots x^3+e1x^2+e2x+e3 by brute force (small fields) */
static int cubic_roots(int e1, int e2, int e3, int *r) {
    int n = 0;
    for (int x = 0; x < Q; x++) {
        int x2 = fmul(x, x);
        if ((fmul(x2, x) ^ fmul(e1, x2) ^ fmul(e2, x) ^ e3) == 0) { if (n < 3) r[n] = x; n++; }
    }
    return n;
}
static int quad_roots(int s1, int s2, int *r) {            /* x^2 + s1 x + s2, two distinct roots */
    if (!s1) return 0;
    int v = fdiv(s2, fmul(s1, s1));
    if (HALF[v] < 0) return 0;
    r[0] = fmul(s1, HALF[v]); r[1] = fmul(s1, HALF[v] ^ 1); return 2;
}

/* admissible parameter t for a single marking A_L + t d_L: not P, on no other Lambda line, on no H */
static int adm1(Lage *G, int L, int t, const int *tP) {
    if (L < 3 && t == tP[L]) return 0;
    int Qp[3]; for (int k = 0; k < 3; k++) Qp[k] = G->AL[L][k] ^ fmul(t, G->dL[L][k]);
    for (int M = 0; M < 6; M++) if (M != L && !dot_p(G->nl[M], Qp)) return 0;
    for (int h = 0; h < G->m; h++) if (!dot_p(G->nh[h], Qp)) return 0;
    return 1;
}

/* Generate a candidate; returns 1 if produced (full validation separate).
   Normals and t_H at random; markings per line.  All conditions on the markings of one line
   (avoid the other Lambda lines, the H, P; distinct; VQ2) involve only that line once the normals
   are fixed, so for q <= 256 all admissible marking sets of each line are enumerated and one is
   chosen uniformly; for larger q random parameters are tried. */
#define MAXQ 65536
static unsigned char ALLOW[6][MAXQ];
/* options (t1,t2,t3) for line L in the family m = 3 with t_H = (1, s2, s3) */
static int m3_opts(Lage *G, int L, int s2, int s3, int al[6][4], int be[6][4], int Dv[6][4], const int *tP, int enumerate, int (*opt)[3]) {
    int nopt = 0, ntry = enumerate ? (L < 3 ? 1 : Q) : (L < 3 ? 1 : 200);
    for (int z = 0; z < ntry; z++) {
        int t1 = L < 3 ? tP[L] : (enumerate ? z : frnd());
        if (L >= 3 && !(enumerate ? ALLOW[L][t1] : adm1(G, L, t1, tP))) continue;
        int a[3]; for (int h = 0; h < 3; h++) a[h] = al[L][h] ^ fmul(t1, be[L][h]);
        int M[2][3];
        for (int r = 0; r < 2; r++) {
            int h = r + 1, sh = r ? s3 : s2;
            int u = fmul(a[0], Dv[L][h]), v = fmul(fmul(sh, a[h]), Dv[L][0]);
            M[r][0] = fmul(u, fmul(al[L][0], be[L][0])) ^ fmul(v, fmul(al[L][h], be[L][h]));
            M[r][1] = fmul(u, fmul(be[L][0], be[L][0])) ^ fmul(v, fmul(be[L][h], be[L][h]));
            M[r][2] = fmul(u, fmul(al[L][0], al[L][0])) ^ fmul(v, fmul(al[L][h], al[L][h]));
        }
        int det = fmul(M[0][0], M[1][1]) ^ fmul(M[0][1], M[1][0]);
        if (!det) continue;
        int s1 = fdiv(fmul(M[0][2], M[1][1]) ^ fmul(M[0][1], M[1][2]), det);
        int sg2 = fdiv(fmul(M[0][0], M[1][2]) ^ fmul(M[0][2], M[1][0]), det);
        int r2[2]; if (quad_roots(s1, sg2, r2) != 2) continue;
        if (r2[0] == t1 || r2[1] == t1) continue;
        if (enumerate ? (!ALLOW[L][r2[0]] || !ALLOW[L][r2[1]]) : (!adm1(G, L, r2[0], tP) || !adm1(G, L, r2[1], tP))) continue;
        if (opt) { opt[nopt][0] = t1; opt[nopt][1] = r2[0]; opt[nopt][2] = r2[1]; }
        nopt++;
        if (!opt) return nopt;
    }
    return nopt;
}

static int gen(int m, Lage *G) {
    G->m = m;
    G->P[0] = 1; G->P[1] = frnd(); G->P[2] = frnd();
    for (int L = 0; L < 3; L++) {
        int R[3] = {1, frnd(), frnd()};
        if (R[1] == G->P[1] && R[2] == G->P[2]) return 0;
        cross_p(G->P, R, G->nl[L]);
    }
    for (int L = 3; L < 6; L++) rand_normal(G->nl[L]);
    for (int h = 0; h < m; h++) rand_normal(G->nh[h]);
    for (int L = 0; L < 6; L++) {
        if (!G->nl[L][1] && !G->nl[L][2]) return 0;
        affpt_p(G->nl[L], G->AL[L]); delta_p(G->nl[L], G->dL[L]);
    }
    for (int L = 3; L < 6; L++) if (!dot_p(G->nl[L], G->P)) return 0;      /* P only on Lambda_0..2 */
    for (int h = 0; h < m; h++) if (!dot_p(G->nh[h], G->P)) return 0;
    int al[6][4], be[6][4], Dv[6][4];
    for (int L = 0; L < 6; L++) for (int h = 0; h < m; h++) {
        al[L][h] = dot_p(G->nh[h], G->AL[L]); be[L][h] = dot_p(G->nh[h], G->dL[L]);
        Dv[L][h] = DLn(G->nh[h], L, G->nl);
        if (!Dv[L][h]) return 0;                                   /* p_H = 6 */
    }
    int tP[3];
    for (int L = 0; L < 3; L++) {
        int *A = G->AL[L], *d = G->dL[L];
        tP[L] = d[1] ? fdiv(G->P[1] ^ A[1], d[1]) : fdiv(G->P[2] ^ A[2], d[2]);
    }
    int enumerate = Q <= 256;
    /* admissible parameters of single markings on each line */
    #define ADM(L, t) (enumerate ? ALLOW[L][t] : adm1(G, L, t, tP))
    if (enumerate) for (int L = 0; L < 6; L++) for (int t = 0; t < Q; t++) ALLOW[L][t] = adm1(G, L, t, tP);
    if (m == 2) {
        int s = frndnz(); G->th[0] = 1; G->th[1] = s;
        static int opt[MAXQ * 2][2];
        for (int L = 0; L < 6; L++) {
            int nopt = 0, ntry = enumerate ? (L < 3 ? Q : Q * Q) : 200;
            for (int z = 0; z < ntry; z++) {
                int t1, t2;
                if (enumerate) { if (L < 3) { t1 = tP[L]; t2 = z; } else { t1 = z / Q; t2 = z % Q; } }
                else { t1 = L < 3 ? tP[L] : frnd(); t2 = frnd(); }
                if (t1 == t2 || !ADM(L, t2) || (L >= 3 && !ADM(L, t1))) continue;
                int g1 = fmul(al[L][0] ^ fmul(t1, be[L][0]), al[L][0] ^ fmul(t2, be[L][0]));
                int g2 = fmul(al[L][1] ^ fmul(t1, be[L][1]), al[L][1] ^ fmul(t2, be[L][1]));
                int a = fmul(g1, Dv[L][1]), b = fmul(fmul(s, g2), Dv[L][0]);
                int co = fmul(a, be[L][0]) ^ fmul(b, be[L][1]), rh = fmul(a, al[L][0]) ^ fmul(b, al[L][1]);
                if (!co) continue;
                int t3 = fdiv(rh, co);
                if (t3 == t1 || t3 == t2 || !ADM(L, t3)) continue;
                if (!enumerate) { G->tp[L][0] = t1; G->tp[L][1] = t2; G->tp[L][2] = t3; nopt = 1; break; }
                opt[nopt][0] = (t1 << 16) | t2; opt[nopt][1] = t3; nopt++;
            }
            if (!nopt) return 0;
            if (enumerate) { int z = (int)(rnd64() % (uint64_t)nopt);
                G->tp[L][0] = opt[z][0] >> 16; G->tp[L][1] = opt[z][0] & 0xFFFF; G->tp[L][2] = opt[z][1]; }
        }
    } else if (m == 3) {
        /* lines through P have no free marking parameter: for q <= 256 all (t_2,t_3) in (F*)^2 are
           tried and one admissible pair is chosen uniformly */
        static int opt[MAXQ][3];
        int s2 = 0, s3 = 0;
        if (enumerate) {
            static int good[MAXQ * 4]; int ng = 0;
            for (int x = 1; x < Q; x++) for (int y = 1; y < Q; y++) {
                int okl = 1;
                for (int L = 0; L < 3 && okl; L++) okl = m3_opts(G, L, x, y, al, be, Dv, tP, enumerate, NULL) > 0;
                if (okl) { if (ng < MAXQ * 4) good[ng++] = (x << 16) | y; }
            }
            if (!ng) return 0;
            int z = (int)(rnd64() % (uint64_t)ng); s2 = good[z] >> 16; s3 = good[z] & 0xFFFF;
        } else { s2 = frndnz(); s3 = frndnz(); }
        G->th[0] = 1; G->th[1] = s2; G->th[2] = s3;
        for (int L = 0; L < 6; L++) {
            int nopt = m3_opts(G, L, s2, s3, al, be, Dv, tP, enumerate, opt);
            if (!nopt) return 0;
            int z = (int)(rnd64() % (uint64_t)nopt);
            for (int i = 0; i < 3; i++) G->tp[L][i] = opt[z][i];
        }
    } else {                                                        /* m == 4: Opus prefilter */
        int C[6][4][4];
        for (int L = 0; L < 6; L++) {
            int V[4 * 8];
            for (int h = 0; h < 4; h++) {
                int a = al[L][h], b = be[L][h];
                int row[4] = {fmul(fmul(a, a), a), fmul(fmul(a, a), b), fmul(fmul(a, b), b), fmul(fmul(b, b), b)};
                for (int k = 0; k < 4; k++) { V[h * 8 + k] = row[k]; V[h * 8 + 4 + k] = (k == h) ? Dv[L][h] : 0; }
            }
            int piv[8]; if (rref(V, 4, 8, piv) < 4 || piv[3] != 3) return 0;   /* four distinct images */
            for (int k = 0; k < 4; k++) for (int h = 0; h < 4; h++) C[L][k][h] = V[k * 8 + 4 + h];
        }
        int R[3 * 4];
        for (int L = 0; L < 3; L++) {
            int t = tP[L], mon[4] = {fmul(fmul(t, t), t), fmul(t, t), t, 1};
            for (int h = 0; h < 4; h++) { int v = 0; for (int k = 0; k < 4; k++) v ^= fmul(mon[k], C[L][k][h]); R[L * 4 + h] = v; }
        }
        int ns[4 * 4]; if (nullspace(R, 3, 4, ns) != 1) return 0;
        for (int h = 0; h < 4; h++) { if (!ns[h]) return 0; G->th[h] = finv(ns[h]); }
        for (int L = 0; L < 6; L++) {
            int g[4]; for (int k = 0; k < 4; k++) { g[k] = 0; for (int h = 0; h < 4; h++) g[k] ^= fmul(C[L][k][h], ns[h]); }
            if (!g[0]) return 0;
            int e1 = fdiv(g[1], g[0]), e2 = fdiv(g[2], g[0]), e3 = fdiv(g[3], g[0]);
            if (L < 3) {
                int t = tP[L], s1 = e1 ^ t, sg2 = e2 ^ fmul(t, s1), r2[2];
                if (quad_roots(s1, sg2, r2) != 2) return 0;
                G->tp[L][0] = t; G->tp[L][1] = r2[0]; G->tp[L][2] = r2[1];
            } else {
                if (Q > 256) { fprintf(stderr, "m=4 needs k<=8\n"); exit(1); }
                int r3[3]; if (cubic_roots(e1, e2, e3, r3) != 3) return 0;
                for (int i = 0; i < 3; i++) G->tp[L][i] = r3[i];
            }
            for (int i = (L < 3); i < 3; i++) if (!ADM(L, G->tp[L][i])) return 0;
        }
    }
    #undef ADM
    for (int L = 0; L < 6; L++) for (int i = 0; i < 3; i++) for (int k = 0; k < 3; k++)
        G->mk[L][i][k] = G->AL[L][k] ^ fmul(G->tp[L][i], G->dL[L][k]);
    for (int L = 0; L < 6; L++) {               /* c_L from VQ2 with H_1: c_L D_L(n_1) = t_1 G_L(n_1) */
        int g = GLn(G->nh[0], G->mk[L]); if (!g) return 0;
        G->c[L] = fdiv(fmul(G->th[0], g), Dv[L][0]);
    }
    return 1;
}

/* validation of all rules of the minimal block type; 0 = ok, otherwise reason code */
static int validate(Lage *G) {
    int m = G->m, N = 6 + m, all[10][3];
    for (int L = 0; L < 6; L++) memcpy(all[L], G->nl[L], sizeof(int) * 3);
    for (int h = 0; h < m; h++) memcpy(all[6 + h], G->nh[h], sizeof(int) * 3);
    for (int a = 0; a < N; a++) { if (!all[a][1] && !all[a][2]) return 1;
        for (int b = a + 1; b < N; b++) { int cr[3]; cross_p(all[a], all[b], cr); if (!cr[0] && !cr[1] && !cr[2]) return 1; } }
    for (int L = 0; L < 6; L++) for (int h = 0; h < m; h++) if (!DLn(G->nh[h], L, G->nl)) return 2;
    for (int L = 0; L < 6; L++) {
        if (G->tp[L][0] == G->tp[L][1] || G->tp[L][0] == G->tp[L][2] || G->tp[L][1] == G->tp[L][2]) return 3;
        for (int h = 0; h < m; h++) if (!GLn(G->nh[h], G->mk[L])) return 4;
    }
    for (int L = 0; L < 3; L++) if (memcmp(G->mk[L][0], G->P, sizeof(int) * 3)) return 5;
    int pts[16][3], own[16];                                       /* owner: -1 = P (lines 0,1,2) */
    memcpy(pts[0], G->P, sizeof(int) * 3); own[0] = -1;
    int np = 1;
    for (int L = 0; L < 6; L++) for (int i = 0; i < 3; i++) if (!(L < 3 && i == 0)) { memcpy(pts[np], G->mk[L][i], sizeof(int) * 3); own[np] = L; np++; }
    for (int a = 0; a < 16; a++) for (int b = a + 1; b < 16; b++) if (!memcmp(pts[a], pts[b], sizeof(int) * 3)) return 6;
    for (int L = 0; L < 6; L++) for (int a = 0; a < 16; a++) {
        int on = dot_p(G->nl[L], pts[a]) == 0;
        int marked = own[a] == L || (own[a] == -1 && L < 3);
        if (on != marked) return 7;                                /* exact incidences */
    }
    if (cubic_rank(all, N) != N) return 8;                         /* cubic unisolvence (rank N) */
    for (int L = 0; L < 6; L++) if (!G->c[L]) return 9;
    for (int h = 0; h < m; h++) if (!G->th[h]) return 9;
    for (int L = 0; L < 6; L++) for (int h = 0; h < m; h++)
        if (fmul(G->c[L], DLn(G->nh[h], L, G->nl)) != fmul(G->th[h], GLn(G->nh[h], G->mk[L]))) return 10;
    return 0;
}

/* evaluation over the base field */
typedef struct { int jv[18]; int A[4][3][18]; int pd[4][4]; int ok; } Eval;
static int evaluate(Lage *G, Eval *E) {
    int m = G->m;
    if (!pipe_p(m, G->nl, G->nh, G->mk, G->c, E->jv, E->A)) return 11;   /* block decomposition not direct */
    for (int i = 0; i < 9; i++) if (E->jv[i]) return 12;
    for (int h = 0; h < m; h++) {
        int M[4 * 18];
        for (int i = 0; i < 3; i++) memcpy(M + 18 * i, E->A[h][i], sizeof(int) * 18);
        for (int i = 0; i < 3; i++) for (int r = 0; r < 9; r++) if (E->A[h][i][r]) return 12;   /* in V_inf */
        if (rank_of(M, 3, 18) != 3) return 13;
        memcpy(M + 54, E->jv, sizeof(int) * 18);
        if (rank_of(M, 4, 18) != 3) return 14;                    /* j_* in A_h (VQ2) */
    }
    for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) {
        int M[6 * 18];
        for (int i = 0; i < 3; i++) { memcpy(M + 18 * i, E->A[a][i], sizeof(int) * 18); memcpy(M + 18 * (3 + i), E->A[b][i], sizeof(int) * 18); }
        E->pd[a][b] = E->pd[b][a] = 6 - rank_of(M, 6, 18);
    }
    return 0;
}

/* ------------------------------------------------------------------ Jacobian machinery */
#define NV(m) (3 * (6 + (m)) + 36 + 6 + (m))
#define IN(k, i) (3 * (k) + (i))
#define IMK(m, L, i, c) (3 * (6 + (m)) + (3 * (L) + (i)) * 2 + (c))
#define IC(m, L) (3 * (6 + (m)) + 36 + (L))
#define IT(m, h) (3 * (6 + (m)) + 42 + (h))

static void pack(Lage *G, int *X) {
    int m = G->m;
    for (int L = 0; L < 6; L++) for (int i = 0; i < 3; i++) X[IN(L, i)] = G->nl[L][i];
    for (int h = 0; h < m; h++) for (int i = 0; i < 3; i++) X[IN(6 + h, i)] = G->nh[h][i];
    for (int L = 0; L < 6; L++) for (int i = 0; i < 3; i++) { X[IMK(m, L, i, 0)] = G->mk[L][i][1]; X[IMK(m, L, i, 1)] = G->mk[L][i][2]; }
    for (int L = 0; L < 6; L++) X[IC(m, L)] = G->c[L];
    for (int h = 0; h < m; h++) X[IT(m, h)] = G->th[h];
}
static void unpack_d(int m, const D *X, D nl[6][3], D nh[4][3], D mk[6][3][3], D c[6], D t[4]) {
    for (int L = 0; L < 6; L++) for (int i = 0; i < 3; i++) nl[L][i] = X[IN(L, i)];
    for (int h = 0; h < m; h++) for (int i = 0; i < 3; i++) nh[h][i] = X[IN(6 + h, i)];
    for (int L = 0; L < 6; L++) for (int i = 0; i < 3; i++) { mk[L][i][0] = DO; mk[L][i][1] = X[IMK(m, L, i, 0)]; mk[L][i][2] = X[IMK(m, L, i, 1)]; }
    for (int L = 0; L < 6; L++) c[L] = X[IC(m, L)];
    for (int h = 0; h < m; h++) t[h] = X[IT(m, h)];
}
/* residuals: incidences (18), triple point (4), VQ2 c_L D_L(n_h) + t_h G_L(n_h) (6m) */
static int resid_d(int m, const D *X, D *res) {
    D nl[6][3], nh[4][3], mk[6][3][3], c[6], t[4]; unpack_d(m, X, nl, nh, mk, c, t);
    int n = 0;
    for (int L = 0; L < 6; L++) for (int i = 0; i < 3; i++) res[n++] = dot_d(nl[L], mk[L][i]);
    for (int k = 1; k < 3; k++) { res[n++] = dadd(mk[1][0][k], mk[0][0][k]); res[n++] = dadd(mk[2][0][k], mk[0][0][k]); }
    for (int L = 0; L < 6; L++) for (int h = 0; h < m; h++) {
        D Dl = DO, Gl = DO, cr[3];
        for (int M = 0; M < 6; M++) if (M != L) { cross_d(nl[L], nl[M], cr); Dl = dmul(Dl, dot_d(nh[h], cr)); }
        for (int i = 0; i < 3; i++) Gl = dmul(Gl, dot_d(nh[h], mk[L][i]));
        res[n++] = dadd(dmul(c[L], Dl), dmul(t[h], Gl));
    }
    return n;
}

typedef struct {
    int nv, neq, rankJ, dimT;
    int tan[MAXC][MAXC];
    int j0[18], A0[4][3][18];
    int dj[MAXC][18], dA[MAXC][4][3][18];
    int resid_bad, vinf_bad, keep_j_bad;
    int with_orbit;
} Jac;

static int jac_compute(Lage *G, Jac *J) {
    int m = G->m, nv = NV(m), X0[MAXC]; pack(G, X0);
    J->nv = nv;
    D X[MAXC], res[64];
    int nres = 0, rows = 0;
    static int JF[128 * MAXC];
    for (int k = 0; k < nv; k++) {
        for (int i = 0; i < nv; i++) { X[i].a = X0[i]; X[i].b = (i == k); }
        nres = resid_d(m, X, res);
        for (int r = 0; r < nres; r++) JF[r * nv + k] = res[r].b;
        if (k == 0) { J->resid_bad = 0; for (int r = 0; r < nres; r++) J->resid_bad += res[r].a != 0; }
    }
    rows = nres;
    for (int k = 0; k < 6 + m; k++) {                       /* projective normalisation of normals */
        int idx = -1; for (int i = 2; i >= 0; i--) if (X0[IN(k, i)]) { idx = IN(k, i); break; }
        memset(JF + rows * nv, 0, sizeof(int) * nv); JF[rows * nv + idx] = 1; rows++;
    }
    memset(JF + rows * nv, 0, sizeof(int) * nv); JF[rows * nv + IC(m, 0)] = 1; rows++;   /* scale of (c,t) */
    J->neq = rows;
    J->rankJ = rank_of(JF, rows, nv);
    static int ns[MAXC * MAXC];
    J->dimT = nullspace(JF, rows, nv, ns);
    for (int a = 0; a < J->dimT; a++) memcpy(J->tan[a], ns + a * nv, sizeof(int) * nv);
    J->vinf_bad = 0; J->keep_j_bad = 0;
    for (int a = 0; a < J->dimT; a++) {
        for (int i = 0; i < nv; i++) { X[i].a = X0[i]; X[i].b = J->tan[a][i]; }
        D nl[6][3], nh[4][3], mk[6][3][3], c[6], t[4], jv[18], A[4][3][18];
        unpack_d(m, X, nl, nh, mk, c, t);
        if (!pipe_d(m, nl, nh, mk, c, jv, A)) return 0;
        for (int r = 0; r < 18; r++) { J->j0[r] = jv[r].a; J->dj[a][r] = jv[r].b; }
        for (int h = 0; h < m; h++) for (int i = 0; i < 3; i++) for (int r = 0; r < 18; r++) { J->A0[h][i][r] = A[h][i][r].a; J->dA[a][h][i][r] = A[h][i][r].b; }
        for (int r = 0; r < 9; r++) { if (J->dj[a][r]) J->vinf_bad++; for (int h = 0; h < m; h++) for (int i = 0; i < 3; i++) if (J->dA[a][h][i][r]) J->vinf_bad++; }
    }
    return 1;
}

/* annihilator rows of span(vecs) in F^18 */
static int annih(int vecs[][18], int k, int *out) { return nullspace(&vecs[0][0], k, 18, out); }
static void apply_rows(const int *N, int nr, const int *v, int *o) { for (int r = 0; r < nr; r++) { int s = 0; for (int c = 0; c < 18; c++) s ^= fmul(N[r * 18 + c], v[c]); o[r] = s; } }

/* rank of tangent map tau -> (dj mod j [if usej], dA_h mod A_h for h in set) */
static int theta_rank(Jac *J, int usej, int hmask, int m) {
    static int Nj[18 * 18], NA[4][18 * 18]; int nj = 0, na[4] = {0};
    int jj[1][18]; memcpy(jj[0], J->j0, sizeof(jj[0]));
    if (usej) nj = annih(jj, 1, Nj);
    for (int h = 0; h < m; h++) if (hmask >> h & 1) na[h] = annih(J->A0[h], 3, NA[h]);
    int len = nj; for (int h = 0; h < m; h++) if (hmask >> h & 1) len += 3 * na[h];
    static int M[MAXC * 256];
    for (int a = 0; a < J->dimT; a++) {
        int *row = M + a * len, p = 0;
        if (usej) { apply_rows(Nj, nj, J->dj[a], row + p); p += nj; }
        for (int h = 0; h < m; h++) if (hmask >> h & 1) for (int i = 0; i < 3; i++) { apply_rows(NA[h], na[h], J->dA[a][h][i], row + p); p += na[h]; }
    }
    int nrow = J->dimT;
    if (J->with_orbit) {                 /* add the orbit tangents of u = a^2, v = b^2, mu = lambda^2 */
        for (int g = 0; g < 3; g++) {
            int src = g == 0 ? 1 : (g == 1 ? 2 : 0);
            int xj[18], xa[4][3][18];
            for (int p = 0; p < 6; p++) for (int l = 0; l < 3; l++) {
                xj[3 * p + l] = l == 0 ? J->j0[3 * p + src] : 0;
                for (int h = 0; h < m; h++) for (int i = 0; i < 3; i++) xa[h][i][3 * p + l] = l == 0 ? J->A0[h][i][3 * p + src] : 0;
            }
            int *row = M + nrow * len, p = 0;
            if (usej) { apply_rows(Nj, nj, xj, row + p); p += nj; }
            for (int h = 0; h < m; h++) if (hmask >> h & 1) for (int i = 0; i < 3; i++) { apply_rows(NA[h], na[h], xa[h][i], row + p); p += na[h]; }
            nrow++;
        }
    }
    return rank_of(M, nrow, len);
}
/* check: j_* stays in every A_h to first order (consistency of the tangent space with VQ2) */
static int keep_j_check(Jac *J, int m) {
    int bad = 0;
    for (int h = 0; h < m; h++) {
        int M[18 * 4], xs[4 * 4];                               /* solve A0[h] x = j0 */
        for (int r = 0; r < 18; r++) { for (int i = 0; i < 3; i++) M[r * 4 + i] = J->A0[h][i][r]; M[r * 4 + 3] = J->j0[r]; }
        int n = nullspace(M, 18, 4, xs); if (n != 1 || !xs[3]) { bad++; continue; }
        int x[3]; for (int i = 0; i < 3; i++) x[i] = fdiv(xs[i], xs[3]);
        int NA[18 * 18], na = annih(J->A0[h], 3, NA);
        for (int a = 0; a < J->dimT; a++) {
            int v[18], o[18];
            for (int r = 0; r < 18; r++) { v[r] = J->dj[a][r]; for (int i = 0; i < 3; i++) v[r] ^= fmul(x[i], J->dA[a][h][i][r]); }
            apply_rows(NA, na, v, o);
            for (int r = 0; r < na; r++) if (o[r]) { bad++; break; }
        }
    }
    return bad;
}
/* Jacobian rank of the condition dim(A_a cap A_b) >= 2 at a point where it holds (dim = 2 or 3):
   normal map tau -> (dA_a x_a + dA_b x_b) mod (A_a + A_b) for all z = A_a x_a = A_b x_b in the
   intersection that are not multiples of j_*.  For dim 2: target V_inf/(A_a+A_b), dimension 4.
   With want3: rank of the condition A_a = A_b (target Hom(A/j, V_inf/A), dimension 10). */
static int cond_rank(Jac *J, int a, int b, int want3) {
    int M[18 * 6], ns[6 * 6];
    for (int r = 0; r < 18; r++) for (int i = 0; i < 3; i++) { M[r * 6 + i] = J->A0[a][i][r]; M[r * 6 + 3 + i] = J->A0[b][i][r]; }
    int n = nullspace(M, 18, 6, ns);
    int S[6][18], ns_ = 0;                                      /* span A_a + A_b */
    for (int i = 0; i < 3; i++) { memcpy(S[ns_++], J->A0[a][i], sizeof(S[0])); memcpy(S[ns_++], J->A0[b][i], sizeof(S[0])); }
    int NS[18 * 18], nn = annih(S, 6, NS);
    int use[6], nu = 0;                                         /* null vectors whose z is not ~ j */
    for (int k = 0; k < n; k++) {
        int z[18]; for (int r = 0; r < 18; r++) { z[r] = 0; for (int i = 0; i < 3; i++) z[r] ^= fmul(ns[k * 6 + i], J->A0[a][i][r]); }
        int Z2[2][18]; memcpy(Z2[0], z, sizeof(z)); memcpy(Z2[1], J->j0, sizeof(z));
        if (rank_of(&Z2[0][0], 2, 18) == 2) use[nu++] = k;
    }
    if (!want3 && nu > 1) nu = 1;                               /* one z beyond j suffices for dim 2 */
    static int R[MAXC * 64]; int len = nu * nn;
    for (int t = 0; t < J->dimT; t++) for (int u = 0; u < nu; u++) {
        int k = use[u], v[18];
        for (int r = 0; r < 18; r++) { v[r] = 0; for (int i = 0; i < 3; i++) v[r] ^= fmul(ns[k * 6 + i], J->dA[t][a][i][r]) ^ fmul(ns[k * 6 + 3 + i], J->dA[t][b][i][r]); }
        apply_rows(NS, nn, v, R + t * len + u * nn);
    }
    return rank_of(R, J->dimT, len);
}

/* scan all lines for a further H with VQ2 (same c); returns histogram of matched L-equations */
static void scan_further_H(Lage *G, Eval *E, int *hist7, int *full, FILE *out) {
    int n[3];
    for (int z = 0; z < 7; z++) hist7[z] = 0;
    *full = 0;
    for (int a = 0; a < Q; a++) for (int b = 0; b < Q; b++) for (int typ = 0; typ < 3; typ++) {
        if (typ == 0) { n[0] = 1; n[1] = a; n[2] = b; }
        else if (typ == 1) { if (a) continue; n[0] = 0; n[1] = 1; n[2] = b; }
        else { if (a || b) continue; n[0] = 0; n[1] = 0; n[2] = 1; }
        if (!n[1] && !n[2]) continue;
        int dup = 0, cr[3];
        for (int L = 0; L < 6 && !dup; L++) { cross_p(n, G->nl[L], cr); if (!cr[0] && !cr[1] && !cr[2]) dup = 1; }
        for (int h = 0; h < G->m && !dup; h++) { cross_p(n, G->nh[h], cr); if (!cr[0] && !cr[1] && !cr[2]) dup = 1; }
        if (dup) continue;
        int Dv[6], Gv[6], okk = 1;
        for (int L = 0; L < 6; L++) { Dv[L] = DLn(n, L, G->nl); Gv[L] = GLn(n, G->mk[L]); if (!Dv[L] || !Gv[L]) okk = 0; }
        if (!okk) continue;                                       /* p_H = 6 and H empty */
        int t = fdiv(fmul(G->c[0], Dv[0]), Gv[0]), cnt = 0;
        for (int L = 0; L < 6; L++) cnt += fmul(G->c[L], Dv[L]) == fmul(t, Gv[L]);
        hist7[cnt]++;
        if (cnt == 6) {
            (*full)++;
            if (out) fprintf(out, "      further H with VQ2: n = (%d,%d,%d), t = %d\n", n[0], n[1], n[2], t);
        }
    }
}

static void print_lage(Lage *G, FILE *f) {
    fprintf(f, "    P = (%d,%d,%d)\n    Lambda normals =", G->P[0], G->P[1], G->P[2]);
    for (int L = 0; L < 6; L++) fprintf(f, " (%d,%d,%d)", G->nl[L][0], G->nl[L][1], G->nl[L][2]);
    fprintf(f, "\n    H normals =");
    for (int h = 0; h < G->m; h++) fprintf(f, " (%d,%d,%d)", G->nh[h][0], G->nh[h][1], G->nh[h][2]);
    fprintf(f, "\n    markings =");
    for (int L = 0; L < 6; L++) { fprintf(f, " ["); for (int i = 0; i < 3; i++) fprintf(f, "(%d,%d,%d)", G->mk[L][i][0], G->mk[L][i][1], G->mk[L][i][2]); fprintf(f, "]"); }
    fprintf(f, "\n    c ="); for (int L = 0; L < 6; L++) fprintf(f, " %d", G->c[L]);
    fprintf(f, "   t ="); for (int h = 0; h < G->m; h++) fprintf(f, " %d", G->th[h]);
    fprintf(f, "\n");
}

/* ------------------------------------------------------------------ modes */
static int gen_valid(int m, Lage *G, Eval *E, long *tries, long maxtries) {
    while (*tries < maxtries) {
        (*tries)++;
        if (!gen(m, G)) continue;
        if (validate(G)) continue;
        if (evaluate(G, E)) continue;
        return 1;
    }
    return 0;
}

static void mode_jac(int m, int samples) {
    int hist_rank[MAXC + 1] = {0}, hist_dimT[MAXC + 1] = {0};
    int hj[MAXC + 1] = {0}, hA1[MAXC + 1] = {0}, hA12[MAXC + 1] = {0}, hjA12[MAXC + 1] = {0}, hall[MAXC + 1] = {0}, hpair[4] = {0}, oA1[MAXC + 1] = {0}, ojA12[MAXC + 1] = {0}, oall[MAXC + 1] = {0};
    int bad = 0, vbad = 0, kbad = 0, done = 0; long tries = 0;
    Lage G; Eval E; static Jac J;
    while (done < samples) {
        if (!gen_valid(m, &G, &E, &tries, 1L << 40)) break;
        if (!jac_compute(&G, &J)) { bad++; continue; }
        if (J.resid_bad) bad++;
        vbad += J.vinf_bad; kbad += keep_j_check(&J, m);
        hist_rank[J.rankJ]++; hist_dimT[J.dimT]++;
        hj[theta_rank(&J, 1, 0, m)]++;
        hA1[theta_rank(&J, 0, 1, m)]++;
        hA12[theta_rank(&J, 0, 3, m)]++;
        hjA12[theta_rank(&J, 1, 3, m)]++;
        hall[theta_rank(&J, 1, (1 << m) - 1, m)]++;
        J.with_orbit = 1;
        oA1[theta_rank(&J, 0, 1, m)]++; ojA12[theta_rank(&J, 1, 3, m)]++; oall[theta_rank(&J, 1, (1 << m) - 1, m)]++;
        J.with_orbit = 0;
        for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) hpair[E.pd[a][b]]++;
        done++;
    }
    printf("jac m=%d GF(2^%d): %d samples, %ld generator tries; unknowns %d, equations %d\n", m, K, done, tries, NV(m), J.neq);
    printf("  residual nonzero at sample: %d; tangent leaves V_inf: %d; j_* leaves some A_h to first order: %d\n", bad, vbad, kbad);
#define PH(name, h) do { printf("  %-34s", name); for (int z = 0; z <= MAXC; z++) if (h[z]) printf(" %d:%d", z, h[z]); printf("\n"); } while (0)
    PH("rank of the equation Jacobian", hist_rank);
    PH("dimension of the tangent space", hist_dimT);
    PH("rank tau -> j_* (in P(V_inf))", hj);
    PH("rank tau -> A_1 (in Gr(3,8))", hA1);
    PH("rank tau -> (A_1,A_2)", hA12);
    PH("rank tau -> (j_*,A_1,A_2) (in I)", hjA12);
    PH("rank tau -> (j_*,A_1..A_m)", hall);
    PH("  same + 3 orbit tangents: A_1", oA1);
    PH("  same + 3 orbit tangents: (j,A_1,A_2)", ojA12);
    PH("  same + 3 orbit tangents: (j,all A)", oall);
    printf("  dim(A_h cap A_h') over all pairs:"); for (int z = 0; z < 4; z++) if (hpair[z]) printf(" %d:%d", z, hpair[z]); printf("\n");
}

/* diagnostic: tangent directions that keep all A_h (and j_*) fixed, by variable groups */
static void mode_fiber(int m, int samples) {
    Lage G; Eval E; static Jac J; long tries = 0;
    for (int s = 0; s < samples; s++) {
        if (!gen_valid(m, &G, &E, &tries, 1L << 40)) break;
        if (!jac_compute(&G, &J)) continue;
        static int Nj[18 * 18], NA[4][18 * 18]; int na[4], nj;
        int jj[1][18]; memcpy(jj[0], J.j0, sizeof(jj[0])); nj = annih(jj, 1, Nj);
        for (int h = 0; h < m; h++) na[h] = annih(J.A0[h], 3, NA[h]);
        int len = nj; for (int h = 0; h < m; h++) len += 3 * na[h];
        static int Mt[256 * MAXC];                       /* columns = tangent directions */
        for (int a = 0; a < J.dimT; a++) {
            int row[256], p = 0;
            apply_rows(Nj, nj, J.dj[a], row + p); p += nj;
            for (int h = 0; h < m; h++) for (int i = 0; i < 3; i++) { apply_rows(NA[h], na[h], J.dA[a][h][i], row + p); p += na[h]; }
            for (int r = 0; r < len; r++) Mt[r * J.dimT + a] = row[r];
        }
        static int ker[MAXC * MAXC]; int nk = nullspace(Mt, len, J.dimT, ker);
        int nv = J.nv;
        static int Fv[MAXC * MAXC];                       /* fibre directions in unknown space */
        for (int f = 0; f < nk; f++) for (int i = 0; i < nv; i++) { int v = 0; for (int a = 0; a < J.dimT; a++) v ^= fmul(ker[f * J.dimT + a], J.tan[a][i]); Fv[f * nv + i] = v; }
        /* ranks of the fibre directions restricted to variable groups */
        int grp_n = 3 * (6 + m), grp_mk = 36;
        static int Sub[MAXC * MAXC];
        int rn, rl, rhh, rmk, rc;
        for (int f = 0; f < nk; f++) for (int i = 0; i < 18; i++) Sub[f * 18 + i] = Fv[f * nv + i];
        rl = rank_of(Sub, nk, 18);
        for (int f = 0; f < nk; f++) for (int i = 0; i < 3 * m; i++) Sub[f * 12 + i] = Fv[f * nv + 18 + i];
        rhh = rank_of(Sub, nk, 3 * m);
        for (int f = 0; f < nk; f++) for (int i = 0; i < grp_n; i++) Sub[f * grp_n + i] = Fv[f * nv + i];
        rn = rank_of(Sub, nk, grp_n);
        for (int f = 0; f < nk; f++) for (int i = 0; i < grp_mk; i++) Sub[f * grp_mk + i] = Fv[f * nv + grp_n + i];
        rmk = rank_of(Sub, nk, grp_mk);
        for (int f = 0; f < nk; f++) for (int i = 0; i < 6 + m; i++) Sub[f * (6 + m) + i] = Fv[f * nv + grp_n + grp_mk + i];
        rc = rank_of(Sub, nk, 6 + m);
        printf("  sample %d: fibre dim %d; rank on Lambda normals %d, H normals %d, all normals %d, markings %d, (c,t) %d\n", s, nk, rl, rhh, rn, rmk, rc);
        if (s == 0) for (int f = 0; f < nk; f++) { printf("   dir %d:", f); for (int i = 0; i < nv; i++) printf(" %d", Fv[f * nv + i]); printf("\n"); }
    }
}

static void mode_search(int m, long maxtries, int maxprint) {
    long tries = 0, valid = 0, hits = 0, hits3 = 0;
    long pairhist[4] = {0};
    int crh[16] = {0}, cr3h[16] = {0}, furtherh[7] = {0}, furtherfull = 0, furtherfull_hits = 0;
    int reasons[16] = {0};
    Lage G; Eval E; static Jac J;
    clock_t t0 = clock();
    while (tries < maxtries) {
        tries++;
        if (!gen(m, &G)) { reasons[0]++; continue; }
        int r = validate(&G); if (r) { reasons[r]++; continue; }
        r = evaluate(&G, &E); if (r) { reasons[r]++; continue; }
        valid++;
        int best = 0, ba = 0, bb = 1;
        for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) { pairhist[E.pd[a][b]]++; if (E.pd[a][b] > best) { best = E.pd[a][b]; ba = a; bb = b; } }
        if (best >= 2) {
            hits++; if (best == 3) hits3++;
            int crank = -1, crank3 = -1;
            if (jac_compute(&G, &J) && !J.resid_bad) {
                crank = cond_rank(&J, ba, bb, 0); crh[crank]++;
                if (best == 3) { crank3 = cond_rank(&J, ba, bb, 1); cr3h[crank3 < 16 ? crank3 : 15]++; }
            }
            int hist7[7], full = 0;
            if (m < 4) { scan_further_H(&G, &E, hist7, &full, hits <= maxprint ? stdout : NULL);
                for (int z = 0; z < 7; z++) furtherh[z] += hist7[z];
                furtherfull += full; furtherfull_hits += full > 0; }
            if (m == 3 && hits <= maxprint) {          /* same point seen in the family of the pair alone */
                Lage G2 = G; static Jac J2; G2.m = 2;
                memcpy(G2.nh[0], G.nh[ba], sizeof(G.nh[0])); memcpy(G2.nh[1], G.nh[bb], sizeof(G.nh[0]));
                G2.th[0] = G.th[ba]; G2.th[1] = G.th[bb];
                if (!validate(&G2) && jac_compute(&G2, &J2) && !J2.resid_bad)
                    printf("  hit %ld seen with H_%d, H_%d only: tangent dim %d, Jacobian rank of the condition %d\n", hits, ba + 1, bb + 1, J2.dimT, cond_rank(&J2, 0, 1, 0));
            }
            if (hits <= maxprint) {
                printf("  hit %ld (try %ld): pair (%d,%d) dim %d, all pair dims:", hits, tries, ba + 1, bb + 1, best);
                for (int a = 0; a < m; a++) for (int b = a + 1; b < m; b++) printf(" %d", E.pd[a][b]);
                printf("; tangent dim %d, Jacobian rank of the condition %d", J.dimT, crank);
                if (best == 3) printf(", of A=A' %d", crank3);
                if (m < 4) { printf("; further H: matched-L histogram"); for (int z = 0; z < 7; z++) printf(" %d", hist7[z]); }
                printf("\n");
                print_lage(&G, stdout);
            }
        }
    }
    double sec = (double)(clock() - t0) / CLOCKS_PER_SEC;
    printf("search m=%d GF(2^%d): %ld tries, %ld valid configurations, %.1fs\n", m, K, tries, valid, sec);
    printf("  rejections: gen %d, normals %d, p_H %d, marks %d, H meets mark %d, P %d, points %d, exactness %d, cubic %d, c %d, VQ2 %d, blocks %d, V_inf %d, rank %d, j %d\n",
           reasons[0], reasons[1], reasons[2], reasons[3], reasons[4], reasons[5], reasons[6], reasons[7], reasons[8], reasons[9], reasons[10], reasons[11], reasons[12], reasons[13], reasons[14]);
    long npairs = 0; for (int z = 0; z < 4; z++) npairs += pairhist[z];
    printf("  pair dims: 0:%ld 1:%ld 2:%ld 3:%ld  (pairs %ld); configurations with a pair of dim>=2: %ld, dim 3: %ld\n",
           pairhist[0], pairhist[1], pairhist[2], pairhist[3], npairs, hits, hits3);
    printf("  rate of pairs with dim>=2: %.3e   q^-4 = %.3e\n", npairs ? (double)(pairhist[2] + pairhist[3]) / npairs : 0.0, 1.0 / ((double)Q * Q * Q * Q));
    printf("  Jacobian rank of the condition dim>=2 at hits:"); for (int z = 0; z < 16; z++) if (crh[z]) printf(" %d:%d", z, crh[z]); printf("\n");
    if (hits3) { printf("  Jacobian rank of A=A' at dim-3 hits:"); for (int z = 0; z < 16; z++) if (cr3h[z]) printf(" %d:%d", z, cr3h[z]); printf("\n"); }
    if (m < 4) { printf("  further H over all hits, histogram of matched L (0..6):"); for (int z = 0; z < 7; z++) printf(" %d", furtherh[z]);
        printf("; lines with full VQ2: %d (in %d hits)\n", furtherfull, furtherfull_hits); }
}

int main(int argc, char **argv) {
    if (argc < 6) { fprintf(stderr, "usage: %s jac|search m k n seed [maxprint]\n", argv[0]); return 1; }
    int m = atoi(argv[2]), k = atoi(argv[3]); long n = atol(argv[4]); uint64_t seed = strtoull(argv[5], 0, 10);
    RS ^= seed * 0x9E3779B97F4A7C15ULL; if (!RS) RS = 1; for (int i = 0; i < 20; i++) rnd64();
    field_init(k);
    printf("== %s m=%d k=%d n=%ld seed=%llu\n", argv[1], m, k, n, (unsigned long long)seed);
    if (!strcmp(argv[1], "jac")) mode_jac(m, (int)n);
    else if (!strcmp(argv[1], "fiber")) mode_fiber(m, (int)n);
    else mode_search(m, n, argc > 6 ? atoi(argv[6]) : 5);
    return 0;
}

#else  /* ================================================================ template body */
static inline T FN(dot)(const T *a, const T *b) { return TADD(TADD(TMUL(a[0], b[0]), TMUL(a[1], b[1])), TMUL(a[2], b[2])); }
static inline void FN(cross)(const T *a, const T *b, T *o) {        /* char 2: no signs */
    o[0] = TADD(TMUL(a[1], b[2]), TMUL(a[2], b[1]));
    o[1] = TADD(TMUL(a[2], b[0]), TMUL(a[0], b[2]));
    o[2] = TADD(TMUL(a[0], b[1]), TMUL(a[1], b[0]));
}
static inline void FN(affpt)(const T *n, T *A) {                    /* affine point A, A0 = 1, n(A) = 0 */
    A[0] = TO;
    if (TNZ(n[1])) { A[1] = TMUL(n[0], TINV(n[1])); A[2] = TZ; }
    else { A[1] = TZ; A[2] = TMUL(n[0], TINV(n[2])); }
}
static inline void FN(delta)(const T *n, T *d) { d[0] = TZ; d[1] = n[2]; d[2] = n[1]; }   /* e0 x n */
/* symmetric tensor in the first two factors, coordinates (pair p = 00,01,02,11,12,22) x (l = 0,1,2):
   b == NULL: a (x) a (x) g;  otherwise (a (x) b + b (x) a) (x) g */
static void FN(tens)(const T *a, const T *b, const T *g, T *out) {
    for (int p = 0; p < 6; p++) {
        int i = PI6[p], j = PJ6[p]; T s;
        if (!b) s = TMUL(a[i], a[j]);
        else s = (i == j) ? TZ : TADD(TMUL(a[i], b[j]), TMUL(a[j], b[i]));
        for (int l = 0; l < 3; l++) out[3 * p + l] = TMUL(s, g[l]);
    }
}
/* Block decomposition (minimal type), A_{n_h} U_h for all h, and j_* = sum c_L w_L.
   P = mk[0][0] (= mk[1][0] = mk[2][0]); block of P: P^2 (x) (P^[2])^perp; the 15 other markings
   carry Q^2 (x) nu_L.  The 17 x 17 system drops the coordinate (22, l=2), which is fixed by tr = 0. */
static int FN(pipe)(int m, T nl[6][3], T nh[][3], T mk[6][3][3], const T *c, T *jv, T A[][3][18]) {
    T cols[17][18], bpt[17][3]; int nc = 0;
    T *P = mk[0][0];
    T ga[3] = {TMUL(P[1], P[1]), TO, TZ}, gb[3] = {TMUL(P[2], P[2]), TZ, TO};
    FN(tens)(P, NULL, ga, cols[nc]); memcpy(bpt[nc], P, sizeof(T) * 3); nc++;
    FN(tens)(P, NULL, gb, cols[nc]); memcpy(bpt[nc], P, sizeof(T) * 3); nc++;
    T nu[6][3];
    for (int L = 0; L < 6; L++) {
        for (int i = 0; i < 3; i++) nu[L][i] = TMUL(nl[L][i], nl[L][i]);
        for (int i = 0; i < 3; i++) if (!(L < 3 && i == 0)) {
            FN(tens)(mk[L][i], NULL, nu[L], cols[nc]); memcpy(bpt[nc], mk[L][i], sizeof(T) * 3); nc++;
        }
    }
    int ncol = 17 + 3 * m;
    T aug[17][17 + 12];
    for (int r = 0; r < 17; r++) for (int col = 0; col < 17; col++) aug[r][col] = cols[col][r];
    for (int h = 0; h < m; h++) {
        T AH[3], dH[3], nuH[3], u[3][18];
        FN(affpt)(nh[h], AH); FN(delta)(nh[h], dH);
        for (int i = 0; i < 3; i++) nuH[i] = TMUL(nh[h][i], nh[h][i]);
        FN(tens)(AH, NULL, nuH, u[0]); FN(tens)(AH, dH, nuH, u[1]); FN(tens)(dH, NULL, nuH, u[2]);
        for (int i = 0; i < 3; i++) for (int r = 0; r < 17; r++) aug[r][17 + 3 * h + i] = u[i][r];
    }
    for (int col = 0; col < 17; col++) {
        int p = -1;
        for (int r = col; r < 17; r++) if (TNZ(aug[r][col])) { p = r; break; }
        if (p < 0) return 0;
        if (p != col) for (int k = 0; k < ncol; k++) { T t = aug[p][k]; aug[p][k] = aug[col][k]; aug[col][k] = t; }
        T iv = TINV(aug[col][col]);
        for (int k = 0; k < ncol; k++) aug[col][k] = TMUL(aug[col][k], iv);
        for (int r = 0; r < 17; r++) if (r != col && !TISZ(aug[r][col])) {
            T f = aug[r][col];
            for (int k = 0; k < ncol; k++) aug[r][k] = TADD(aug[r][k], TMUL(f, aug[col][k]));
        }
    }
    for (int h = 0; h < m; h++) {
        T sc[17];
        for (int col = 0; col < 17; col++) sc[col] = FN(dot)(nh[h], bpt[col]);   /* A_n: factor n(P), P0 = 1 */
        for (int i = 0; i < 3; i++) for (int r = 0; r < 18; r++) {
            T s = TZ;
            for (int col = 0; col < 17; col++) s = TADD(s, TMUL(cols[col][r], TMUL(sc[col], aug[col][17 + 3 * h + i])));
            A[h][i][r] = s;
        }
    }
    for (int r = 0; r < 18; r++) jv[r] = TZ;
    for (int L = 0; L < 6; L++) {
        T d[3], w[18]; FN(delta)(nl[L], d); FN(tens)(d, NULL, nu[L], w);
        for (int r = 0; r < 18; r++) jv[r] = TADD(jv[r], TMUL(c[L], w[r]));
    }
    return 1;
}
#endif
```

`run_block.sh`:

```bash
#!/bin/bash
# compute block: four parallel processes
cd "$(dirname "$0")"
gcc -O2 -o vq_pair vq_pair.c || exit 1
TIMEFORMAT="wall %R s"
run() { time ./vq_pair "$@"; }
( run search 2 4 90000000 101 3 ) > out_p1.txt 2>&1 &
( run search 2 5 10000000 102 5 ) > out_p2.txt 2>&1 &
( run search 2 5 10000000 103 5 ) > out_p3.txt 2>&1 &
( for a in "jac 2 8 200 201" "jac 2 16 50 202" "jac 3 8 60 203" "jac 3 16 30 204" "jac 4 8 30 205" "search 2 3 100000000 206 5" "search 3 4 80000000 207 5"; do
    run $a; done ) > out_p4.txt 2>&1 &
wait
```

`run_block2.sh`:

```bash
#!/bin/bash
# second part of the compute block: family with three H over GF(16), four seeds
cd "$(dirname "$0")"
TIMEFORMAT="wall %R s"
run() { time ./vq_pair "$@"; }
for s in 301 302 303 304; do ( run search 3 4 100000000 $s 40 ) > out_m3_$s.txt 2>&1 & done
wait
```

`verify_hit2.py`:

```python
# Independent re-check of hits with the helpers of check_vn6.py (appendix B of the counter-reading),
# any number of H; all pair dimensions.
import sys
sys.path.insert(0, '.')
from check_vn6 import GF, Blocks, sqt, symt, sq, affpt, delta, dot, D_L, rank, nullspace, lin, cubic_rank

def check(k, P, lam, Hs, marks, c, t):
    F = GF(k)
    for h, nH in enumerate(Hs):
        for L in range(6):
            G = F.prod(dot(F, nH, Q) for Q in marks[L])
            assert G != 0 and D_L(F, nH, L, lam) != 0
            assert F.mul(c[L], D_L(F, nH, L, lam)) == F.mul(t[h], G), "VQ2"
    pts = {}
    for L in range(6):
        for Q in marks[L]: pts.setdefault(tuple(Q), set()).add(L)
    assert len(pts) == 16 and sorted(len(v) for v in pts.values()) == [1] * 15 + [3]
    for Q, Ls in pts.items():
        for L in range(6):
            assert (dot(F, lam[L], list(Q)) == 0) == (L in Ls), "exactness"
    blocks = []
    for Q, Ls in pts.items():
        Q = list(Q)
        if len(Ls) == 3: blocks.append((Q, nullspace(F, [sq(F, Q)], 3)))
        else: blocks.append((Q, [sq(F, lam[next(iter(Ls))])]))
    B = Blocks(F, blocks)
    Dp = []
    for nH in Hs:
        nu = sq(F, nH); AH = affpt(F, nH); dH = delta(F, nH)
        U = [B.coords(x) for x in (sqt(F, AH, nu), symt(F, AH, dH, nu), sqt(F, dH, nu))]
        Dp.append([B.A(nH, x) for x in U])
    wc = [B.coords(sqt(F, delta(F, n), sq(F, n))) for n in lam]
    j = lin(F, c, wc)
    print(f"GF(2^{k}), {len(Hs)} H: cubic rank {cubic_rank(F, lam + Hs)}, block rank {rank(F, B.vecs)}, "
          f"j_* in all A_h {all(rank(F, D + [j]) == 3 for D in Dp)}, pair dims",
          [6 - rank(F, Dp[a] + Dp[b]) for a in range(len(Hs)) for b in range(a + 1, len(Hs))])

# the two hits of a trial run over GF(2^4) before the compute block
check(4, [1,8,3],
      [[13,14,13],[15,10,0],[14,12,13],[2,4,9],[14,2,14],[11,0,1]],
      [[4,10,5],[12,1,0]],
      [[[1,8,3],[1,10,10],[1,4,0]],[[1,8,3],[1,8,1],[1,8,6]],[[1,8,3],[1,11,12],[1,3,2]],[[1,11,3],[1,3,15],[1,5,10]],[[1,11,14],[1,7,0],[1,10,8]],[[1,7,11],[1,6,11],[1,4,11]]],
      [8,1,11,7,10,12], [1,7])
check(4, [1,6,12],
      [[15,6,15],[0,6,3],[1,1,3],[0,5,14],[11,0,11],[10,15,5]],
      [[1,1,5],[4,8,15]],
      [[[1,6,12],[1,15,7],[1,3,14]],[[1,6,12],[1,4,8],[1,15,13]],[[1,6,12],[1,13,4],[1,0,14]],[[1,3,2],[1,11,3],[1,9,14]],[[1,14,1],[1,7,1],[1,5,1]],[[1,12,5],[1,11,12],[1,8,9]]],
      [9,7,15,6,3,4], [1,2])
# hit 1 of the search over GF(2^5) with seed 102
check(5, [1,15,26],
      [[16,22,16],[3,24,10],[28,13,5],[3,3,16],[16,22,15],[15,11,18]],
      [[14,22,7],[13,24,15]],
      [[[1,15,26],[1,6,15],[1,7,17]],[[1,15,26],[1,29,7],[1,22,0]],[[1,15,26],[1,31,14],[1,0,13]],[[1,29,11],[1,9,19],[1,15,23]],[[1,30,7],[1,29,8],[1,10,9]],[[1,9,9],[1,16,28],[1,28,15]]],
      [19,27,9,3,6,23], [1,31])
# hit 1 of the search in the family with three H over GF(2^4), seed 304
check(4, [1,12,6],
      [[13,13,12],[4,11,10],[3,5,3],[11,14,15],[14,2,7],[9,4,5]],
      [[9,6,11],[12,0,14],[9,4,10]],
      [[[1,12,6],[1,11,2],[1,1,0]],[[1,12,6],[1,11,3],[1,1,8]],[[1,12,6],[1,7,8],[1,5,14]],[[1,15,9],[1,13,8],[1,11,11]],[[1,2,9],[1,5,11],[1,0,2]],[[1,11,14],[1,0,12],[1,4,2]]],
      [2,2,2,5,11,13], [1,1,14])
```

## Anhang C: Rohausgabe

**gerechnet (Programm)** — Vollständig, sofern nicht anders vermerkt. Feldelemente als ganze Zahlen; Polynome 0xB, 0x13, 0x25, 0x11D, 0x1100B für k = 3, 4, 5, 8, 16. Normalen n = (n₀, n₁, n₂) mit der Geraden n₀ + n₁x + n₂y = 0, Punkte (1, x, y).

`out_p4.txt` (Jacobi-Stichproben, GF(8), Dreierfamilie Startwert 207):

```text
== jac m=2 k=8 n=200 seed=201
jac m=2 GF(2^8): 200 samples, 242 generator tries; unknowns 68, equations 43
  residual nonzero at sample: 0; tangent leaves V_inf: 0; j_* leaves some A_h to first order: 0
  rank of the equation Jacobian      43:200
  dimension of the tangent space     25:200
  rank tau -> j_* (in P(V_inf))      7:200
  rank tau -> A_1 (in Gr(3,8))       15:200
  rank tau -> (A_1,A_2)              22:200
  rank tau -> (j_*,A_1,A_2) (in I)   22:200
  rank tau -> (j_*,A_1..A_m)         22:200
    same + 3 orbit tangents: A_1     15:200
    same + 3 orbit tangents: (j,A_1,A_2) 25:200
    same + 3 orbit tangents: (j,all A) 25:200
  dim(A_h cap A_h') over all pairs: 1:200
wall 0.984 s
== jac m=2 k=16 n=50 seed=202
jac m=2 GF(2^16): 50 samples, 50 generator tries; unknowns 68, equations 43
  residual nonzero at sample: 0; tangent leaves V_inf: 0; j_* leaves some A_h to first order: 0
  rank of the equation Jacobian      43:50
  dimension of the tangent space     25:50
  rank tau -> j_* (in P(V_inf))      7:50
  rank tau -> A_1 (in Gr(3,8))       15:50
  rank tau -> (A_1,A_2)              22:50
  rank tau -> (j_*,A_1,A_2) (in I)   22:50
  rank tau -> (j_*,A_1..A_m)         22:50
    same + 3 orbit tangents: A_1     15:50
    same + 3 orbit tangents: (j,A_1,A_2) 25:50
    same + 3 orbit tangents: (j,all A) 25:50
  dim(A_h cap A_h') over all pairs: 1:50
wall 0.067 s
== jac m=3 k=8 n=60 seed=203
jac m=3 GF(2^8): 60 samples, 86 generator tries; unknowns 72, equations 50
  residual nonzero at sample: 0; tangent leaves V_inf: 0; j_* leaves some A_h to first order: 0
  rank of the equation Jacobian      50:60
  dimension of the tangent space     22:60
  rank tau -> j_* (in P(V_inf))      7:60
  rank tau -> A_1 (in Gr(3,8))       15:60
  rank tau -> (A_1,A_2)              19:60
  rank tau -> (j_*,A_1,A_2) (in I)   19:60
  rank tau -> (j_*,A_1..A_m)         19:60
    same + 3 orbit tangents: A_1     15:60
    same + 3 orbit tangents: (j,A_1,A_2) 22:60
    same + 3 orbit tangents: (j,all A) 22:60
  dim(A_h cap A_h') over all pairs: 1:180
wall 0.492 s
== jac m=3 k=16 n=30 seed=204
jac m=3 GF(2^16): 30 samples, 222 generator tries; unknowns 72, equations 50
  residual nonzero at sample: 0; tangent leaves V_inf: 0; j_* leaves some A_h to first order: 0
  rank of the equation Jacobian      50:30
  dimension of the tangent space     22:30
  rank tau -> j_* (in P(V_inf))      7:30
  rank tau -> A_1 (in Gr(3,8))       15:30
  rank tau -> (A_1,A_2)              19:30
  rank tau -> (j_*,A_1,A_2) (in I)   19:30
  rank tau -> (j_*,A_1..A_m)         19:30
    same + 3 orbit tangents: A_1     15:30
    same + 3 orbit tangents: (j,A_1,A_2) 22:30
    same + 3 orbit tangents: (j,all A) 22:30
  dim(A_h cap A_h') over all pairs: 1:90
wall 0.055 s
== jac m=4 k=8 n=30 seed=205
jac m=4 GF(2^8): 30 samples, 167346 generator tries; unknowns 76, equations 57
  residual nonzero at sample: 0; tangent leaves V_inf: 0; j_* leaves some A_h to first order: 0
  rank of the equation Jacobian      57:30
  dimension of the tangent space     19:30
  rank tau -> j_* (in P(V_inf))      7:30
  rank tau -> A_1 (in Gr(3,8))       15:30
  rank tau -> (A_1,A_2)              16:30
  rank tau -> (j_*,A_1,A_2) (in I)   16:30
  rank tau -> (j_*,A_1..A_m)         16:30
    same + 3 orbit tangents: A_1     15:30
    same + 3 orbit tangents: (j,A_1,A_2) 19:30
    same + 3 orbit tangents: (j,all A) 19:30
  dim(A_h cap A_h') over all pairs: 1:180
wall 3.823 s
== search m=2 k=3 n=100000000 seed=206
search m=2 GF(2^3): 100000000 tries, 0 valid configurations, 21.8s
  rejections: gen 99999707, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 0, c 0, VQ2 0, blocks 293, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:0 2:0 3:0  (pairs 0); configurations with a pair of dim>=2: 0, dim 3: 0
  rate of pairs with dim>=2: 0.000e+00   q^-4 = 2.441e-04
  Jacobian rank of the condition dim>=2 at hits:
  further H over all hits, histogram of matched L (0..6): 0 0 0 0 0 0 0; lines with full VQ2: 0 (in 0 hits)
wall 21.878 s
== search m=3 k=4 n=80000000 seed=207
  hit 1 (try 3249935): pair (2,3) dim 2, all pair dims: 1 1 2; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 14 8 0 0 0 0
    P = (1,5,0)
    Lambda normals = (10,2,12) (0,0,14) (9,12,9) (11,12,7) (0,10,4) (1,2,0)
    H normals = (8,15,2) (1,5,13) (1,3,4)
    markings = [(1,5,0)(1,13,13)(1,10,11)] [(1,5,0)(1,1,0)(1,7,0)] [(1,5,0)(1,3,15)(1,12,12)] [(1,7,3)(1,10,9)(1,4,2)] [(1,8,7)(1,4,10)(1,12,13)] [(1,9,1)(1,9,7)(1,9,10)]
    c = 9 9 12 10 14 5   t = 1 12 8
  hit 2 (try 17164087): pair (1,3) dim 2, all pair dims: 1 2 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 14 6 1 0 0 0
    P = (1,4,0)
    Lambda normals = (9,15,12) (10,11,11) (14,10,14) (7,13,7) (15,13,5) (4,13,5)
    H normals = (3,11,10) (4,2,1) (13,12,8)
    markings = [(1,4,0)(1,13,6)(1,6,11)] [(1,4,0)(1,14,10)(1,8,12)] [(1,4,0)(1,7,4)(1,9,14)] [(1,11,6)(1,12,11)(1,3,10)] [(1,4,8)(1,11,12)(1,3,9)] [(1,13,2)(1,15,14)(1,5,7)]
    c = 1 3 1 11 7 12   t = 1 12 10
search m=3 GF(2^4): 80000000 tries, 4426 valid configurations, 94.6s
  rejections: gen 79972547, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 146, c 0, VQ2 0, blocks 22881, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:13276 2:2 3:0  (pairs 13278); configurations with a pair of dim>=2: 2, dim 3: 0
  rate of pairs with dim>=2: 1.506e-04   q^-4 = 1.526e-05
  Jacobian rank of the condition dim>=2 at hits: 3:2
  further H over all hits, histogram of matched L (0..6): 0 28 14 1 0 0 0; lines with full VQ2: 0 (in 0 hits)
wall 95.134 s
```

`out_p1.txt` (Zweierfamilie, GF(16)):

```text
== search m=2 k=4 n=90000000 seed=101
  hit 1 (try 1481794): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 21 3 1 0 0 0
    P = (1,7,11)
    Lambda normals = (14,1,11) (6,6,8) (9,0,11) (15,8,15) (3,3,15) (10,3,9)
    H normals = (13,15,8) (6,12,1)
    markings = [(1,7,11)(1,8,13)(1,12,10)] [(1,7,11)(1,9,6)(1,14,9)] [(1,7,11)(1,6,11)(1,5,11)] [(1,13,2)(1,12,14)(1,2,10)] [(1,13,13)(1,4,1)(1,15,8)] [(1,10,14)(1,6,0)(1,7,6)]
    c = 9 1 1 7 3 11   t = 1 7
  hit 2 (try 2634983): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 21 3 0 0 0 0
    P = (1,11,14)
    Lambda normals = (0,3,1) (9,10,14) (6,12,14) (4,5,3) (0,0,7) (3,14,4)
    H normals = (4,14,6) (2,0,7)
    markings = [(1,11,14)(1,5,15)(1,10,13)] [(1,11,14)(1,13,6)(1,2,1)] [(1,11,14)(1,8,7)(1,14,6)] [(1,8,6)(1,6,7)(1,0,13)] [(1,15,0)(1,13,0)(1,8,0)] [(1,6,13)(1,11,6)(1,15,8)]
    c = 6 13 7 14 3 11   t = 1 3
  hit 3 (try 5319003): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 16 6 2 0 0 0
    P = (1,11,10)
    Lambda normals = (7,0,2) (4,7,0) (15,13,6) (15,0,13) (14,7,2) (10,13,9)
    H normals = (9,4,1) (7,13,4)
    markings = [(1,11,10)(1,15,10)(1,8,10)] [(1,11,10)(1,11,6)(1,11,15)] [(1,11,10)(1,9,0)(1,7,3)] [(1,9,9)(1,10,9)(1,2,9)] [(1,7,4)(1,6,14)(1,12,6)] [(1,14,0)(1,2,6)(1,6,4)]
    c = 14 3 12 7 3 15   t = 1 9
search m=2 GF(2^4): 90000000 tries, 2419434 valid configurations, 248.9s
  rejections: gen 83929219, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 0, c 0, VQ2 0, blocks 3651347, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:2419334 2:100 3:0  (pairs 2419434); configurations with a pair of dim>=2: 100, dim 3: 0
  rate of pairs with dim>=2: 4.133e-05   q^-4 = 1.526e-05
  Jacobian rank of the condition dim>=2 at hits: 4:100
  further H over all hits, histogram of matched L (0..6): 0 1648 641 84 3 1 0; lines with full VQ2: 0 (in 0 hits)
wall 250.099 s
```

`out_p2.txt` und `out_p3.txt` (Zweierfamilie, GF(32)):

```text
== search m=2 k=5 n=10000000 seed=102
  hit 1 (try 271559): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 344 45 1 0 0 0
    P = (1,15,26)
    Lambda normals = (16,22,16) (3,24,10) (28,13,5) (3,3,16) (16,22,15) (15,11,18)
    H normals = (14,22,7) (13,24,15)
    markings = [(1,15,26)(1,6,15)(1,7,17)] [(1,15,26)(1,29,7)(1,22,0)] [(1,15,26)(1,31,14)(1,0,13)] [(1,29,11)(1,9,19)(1,15,23)] [(1,30,7)(1,29,8)(1,10,9)] [(1,9,9)(1,16,28)(1,28,15)]
    c = 19 27 9 3 6 23   t = 1 31
  hit 2 (try 528133): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 320 60 4 0 0 0
    P = (1,15,3)
    Lambda normals = (7,20,16) (22,6,15) (4,22,27) (0,14,6) (19,28,21) (9,6,31)
    H normals = (13,29,14) (28,3,20)
    markings = [(1,15,3)(1,8,30)(1,7,9)] [(1,15,3)(1,25,29)(1,26,0)] [(1,15,3)(1,12,17)(1,23,7)] [(1,30,19)(1,31,13)(1,10,18)] [(1,12,16)(1,14,31)(1,22,17)] [(1,27,17)(1,19,5)(1,15,22)]
    c = 24 1 11 22 27 30   t = 1 21
  hit 3 (try 849067): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 314 69 3 0 0 0
    P = (1,0,31)
    Lambda normals = (24,27,10) (16,13,12) (9,5,29) (24,31,9) (0,0,10) (31,23,29)
    H normals = (3,16,1) (13,19,27)
    markings = [(1,0,31)(1,25,15)(1,10,4)] [(1,0,31)(1,12,18)(1,5,1)] [(1,0,31)(1,16,8)(1,7,27)] [(1,1,28)(1,6,10)(1,31,13)] [(1,22,0)(1,3,0)(1,19,0)] [(1,22,24)(1,19,11)(1,4,31)]
    c = 23 16 28 9 20 25   t = 1 27
  hit 4 (try 2287937): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 328 58 4 0 0 0
    P = (1,15,4)
    Lambda normals = (5,26,26) (23,6,4) (10,1,8) (17,31,24) (16,30,12) (28,8,15)
    H normals = (24,15,15) (23,22,25)
    markings = [(1,15,4)(1,13,6)(1,2,9)] [(1,15,4)(1,4,24)(1,5,11)] [(1,15,4)(1,19,21)(1,13,13)] [(1,18,18)(1,10,13)(1,3,2)] [(1,13,17)(1,29,28)(1,18,23)] [(1,28,6)(1,18,9)(1,31,15)]
    c = 7 2 8 28 8 29   t = 1 23
  hit 5 (try 2993309): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 322 59 5 0 0 0
    P = (1,1,13)
    Lambda normals = (19,6,29) (5,19,12) (4,3,8) (13,19,3) (29,30,30) (9,26,3)
    H normals = (26,0,31) (6,0,27)
    markings = [(1,1,13)(1,7,19)(1,28,11)] [(1,1,13)(1,9,12)(1,19,6)] [(1,1,13)(1,31,0)(1,3,22)] [(1,12,30)(1,15,13)(1,28,22)] [(1,6,30)(1,23,15)(1,2,26)] [(1,1,18)(1,26,6)(1,17,5)]
    c = 6 22 22 12 19 8   t = 1 18
search m=2 GF(2^5): 10000000 tries, 1951768 valid configurations, 220.8s
  rejections: gen 7164736, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 0, c 0, VQ2 0, blocks 883496, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:1951763 2:5 3:0  (pairs 1951768); configurations with a pair of dim>=2: 5, dim 3: 0
  rate of pairs with dim>=2: 2.562e-06   q^-4 = 9.537e-07
  Jacobian rank of the condition dim>=2 at hits: 4:5
  further H over all hits, histogram of matched L (0..6): 0 1628 291 17 0 0 0; lines with full VQ2: 0 (in 0 hits)
wall 221.760 s
== search m=2 k=5 n=10000000 seed=103
  hit 1 (try 313442): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 322 61 3 0 0 0
    P = (1,15,25)
    Lambda normals = (17,13,17) (18,12,6) (11,14,21) (6,1,26) (21,19,5) (14,21,5)
    H normals = (29,23,24) (23,29,13)
    markings = [(1,15,25)(1,30,20)(1,31,29)] [(1,15,25)(1,9,21)(1,24,18)] [(1,15,25)(1,9,3)(1,27,15)] [(1,8,8)(1,22,23)(1,15,12)] [(1,8,12)(1,13,31)(1,26,11)] [(1,12,30)(1,21,25)(1,18,15)]
    c = 24 5 1 25 4 10   t = 1 16
  hit 2 (try 1827648): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 321 58 6 0 0 0
    P = (1,27,15)
    Lambda normals = (31,30,28) (26,17,27) (30,24,31) (25,14,16) (26,20,28) (28,3,11)
    H normals = (13,25,30) (21,26,9)
    markings = [(1,27,15)(1,29,29)(1,30,20)] [(1,27,15)(1,17,14)(1,5,12)] [(1,27,15)(1,20,6)(1,12,13)] [(1,29,13)(1,7,30)(1,8,31)] [(1,22,30)(1,11,19)(1,10,10)] [(1,16,4)(1,7,23)(1,13,1)]
    c = 28 8 27 27 21 14   t = 1 7
  hit 3 (try 8951432): pair (1,2) dim 2, all pair dims: 2; tangent dim 25, Jacobian rank of the condition 4; further H: matched-L histogram 0 328 50 6 0 0 0
    P = (1,17,10)
    Lambda normals = (29,6,2) (21,26,7) (11,22,26) (19,12,2) (10,3,21) (13,24,13)
    H normals = (17,21,13) (23,16,17)
    markings = [(1,17,10)(1,3,25)(1,6,22)] [(1,17,10)(1,2,21)(1,0,7)] [(1,17,10)(1,21,18)(1,22,24)] [(1,30,21)(1,9,8)(1,19,30)] [(1,17,21)(1,3,2)(1,21,28)] [(1,31,23)(1,17,14)(1,28,22)]
    c = 8 29 13 14 28 10   t = 1 7
search m=2 GF(2^5): 10000000 tries, 1954521 valid configurations, 221.2s
  rejections: gen 7163094, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 0, c 0, VQ2 0, blocks 882385, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:1954518 2:3 3:0  (pairs 1954521); configurations with a pair of dim>=2: 3, dim 3: 0
  rate of pairs with dim>=2: 1.535e-06   q^-4 = 9.537e-07
  Jacobian rank of the condition dim>=2 at hits: 4:3
  further H over all hits, histogram of matched L (0..6): 0 971 169 15 0 0 0; lines with full VQ2: 0 (in 0 hits)
wall 222.475 s
```

`out_p5.txt` (Wiederholung Dreierfamilie Startwert 207 mit der Endfassung; ohne die Zeilen mit vier Leerzeichen am Anfang, die Lagen stehen in `out_p4.txt`):

```text
== search m=3 k=4 n=17200000 seed=207
  hit 1 seen with H_2, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 1 (try 3249935): pair (2,3) dim 2, all pair dims: 1 1 2; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 14 8 0 0 0 0
  hit 2 seen with H_1, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 2 (try 17164087): pair (1,3) dim 2, all pair dims: 1 2 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 14 6 1 0 0 0
search m=3 GF(2^4): 17200000 tries, 942 valid configurations, 19.9s
  rejections: gen 17194191, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 36, c 0, VQ2 0, blocks 4831, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:2824 2:2 3:0  (pairs 2826); configurations with a pair of dim>=2: 2, dim 3: 0
  rate of pairs with dim>=2: 7.077e-04   q^-4 = 1.526e-05
  Jacobian rank of the condition dim>=2 at hits: 3:2
  further H over all hits, histogram of matched L (0..6): 0 28 14 1 0 0 0; lines with full VQ2: 0 (in 0 hits)
wall 19.860 s
```

`out_m3_301.txt` … `out_m3_304.txt` (Dreierfamilie, GF(16)):

```text
== search m=3 k=4 n=100000000 seed=301
  hit 1 seen with H_1, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 1 (try 11596734): pair (1,3) dim 2, all pair dims: 1 2 1; tangent dim 22, Jacobian rank of the condition 4; further H: matched-L histogram 0 23 6 1 0 0 0
    P = (1,15,10)
    Lambda normals = (10,14,8) (10,4,7) (3,10,8) (2,9,6) (3,9,6) (0,2,6)
    H normals = (14,8,11) (15,6,4) (6,1,13)
    markings = [(1,15,10)(1,5,14)(1,2,6)] [(1,15,10)(1,9,5)(1,6,6)] [(1,15,10)(1,8,8)(1,11,15)] [(1,12,15)(1,8,1)(1,1,4)] [(1,10,1)(1,1,3)(1,12,8)] [(1,0,0)(1,4,13)(1,3,1)]
    c = 11 14 9 6 15 15   t = 1 9 8
  hit 2 seen with H_1, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 2 (try 41517932): pair (1,3) dim 2, all pair dims: 1 2 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 20 5 0 0 0 0
    P = (1,9,1)
    Lambda normals = (9,4,11) (11,1,2) (5,0,5) (0,7,4) (1,4,15) (6,12,14)
    H normals = (14,8,6) (15,9,5) (6,12,3)
    markings = [(1,9,1)(1,5,3)(1,15,0)] [(1,9,1)(1,7,6)(1,12,10)] [(1,9,1)(1,14,1)(1,5,1)] [(1,3,15)(1,10,4)(1,14,3)] [(1,8,13)(1,4,3)(1,0,8)] [(1,13,15)(1,1,13)(1,7,12)]
    c = 12 7 5 1 5 1   t = 1 10 10
  hit 3 seen with H_1, H_2 only: tangent dim 25, Jacobian rank of the condition 4
  hit 3 (try 61712308): pair (1,2) dim 2, all pair dims: 2 1 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 16 3 1 0 0 0
    P = (1,10,7)
    Lambda normals = (8,7,15) (1,3,14) (13,11,4) (11,7,3) (12,5,1) (2,4,6)
    H normals = (3,11,15) (9,13,1) (5,5,14)
    markings = [(1,10,7)(1,12,15)(1,7,9)] [(1,10,7)(1,0,3)(1,2,9)] [(1,10,7)(1,4,5)(1,3,4)] [(1,6,6)(1,10,9)(1,0,8)] [(1,9,7)(1,4,11)(1,13,0)] [(1,8,15)(1,7,5)(1,14,11)]
    c = 8 6 1 2 7 6   t = 1 7 13
  hit 4 seen with H_1, H_2 only: tangent dim 25, Jacobian rank of the condition 4
  hit 4 (try 64456157): pair (1,2) dim 2, all pair dims: 2 1 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 16 8 1 0 0 0
    P = (1,12,8)
    Lambda normals = (5,1,14) (1,14,6) (7,11,12) (12,14,15) (1,14,15) (11,5,7)
    H normals = (3,6,9) (13,4,3) (11,14,4)
    markings = [(1,12,8)(1,11,1)(1,3,10)] [(1,12,8)(1,14,3)(1,4,2)] [(1,12,8)(1,13,10)(1,0,3)] [(1,15,4)(1,8,14)(1,14,13)] [(1,13,7)(1,15,6)(1,10,13)] [(1,4,14)(1,11,9)(1,14,5)]
    c = 2 11 2 3 14 12   t = 1 8 3
  hit 5 seen with H_1, H_2 only: tangent dim 25, Jacobian rank of the condition 4
  hit 5 (try 76633244): pair (1,2) dim 2, all pair dims: 2 1 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 20 4 1 1 0 0
    P = (1,8,1)
    Lambda normals = (5,5,11) (1,2,2) (14,12,4) (4,3,13) (6,9,5) (15,12,14)
    H normals = (13,1,11) (4,1,15) (2,1,3)
    markings = [(1,8,1)(1,14,13)(1,1,0)] [(1,8,1)(1,6,15)(1,2,11)] [(1,8,1)(1,5,5)(1,10,7)] [(1,1,15)(1,2,8)(1,15,11)] [(1,1,3)(1,8,5)(1,3,8)] [(1,3,11)(1,13,7)(1,8,15)]
    c = 11 10 6 15 8 15   t = 1 6 6
search m=3 GF(2^4): 100000000 tries, 5504 valid configurations, 117.2s
  rejections: gen 99965374, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 191, c 0, VQ2 0, blocks 28931, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:16507 2:5 3:0  (pairs 16512); configurations with a pair of dim>=2: 5, dim 3: 0
  rate of pairs with dim>=2: 3.028e-04   q^-4 = 1.526e-05
  Jacobian rank of the condition dim>=2 at hits: 3:4 4:1
  further H over all hits, histogram of matched L (0..6): 0 95 26 4 1 0 0; lines with full VQ2: 0 (in 0 hits)
wall 117.795 s
== search m=3 k=4 n=100000000 seed=302
  hit 1 seen with H_1, H_2 only: tangent dim 25, Jacobian rank of the condition 4
  hit 1 (try 64330855): pair (1,2) dim 2, all pair dims: 2 1 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 19 5 0 0 0 0
    P = (1,7,4)
    Lambda normals = (12,8,13) (0,6,13) (14,2,0) (8,2,4) (15,3,2) (12,2,2)
    H normals = (0,0,1) (7,10,11) (9,13,0)
    markings = [(1,7,4)(1,9,6)(1,11,10)] [(1,7,4)(1,9,12)(1,8,7)] [(1,7,4)(1,7,12)(1,7,5)] [(1,8,6)(1,6,1)(1,10,7)] [(1,13,12)(1,10,1)(1,15,15)] [(1,15,9)(1,4,2)(1,11,13)]
    c = 3 1 1 13 12 8   t = 1 3 4
search m=3 GF(2^4): 100000000 tries, 5422 valid configurations, 117.0s
  rejections: gen 99965935, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 170, c 0, VQ2 0, blocks 28473, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:16265 2:1 3:0  (pairs 16266); configurations with a pair of dim>=2: 1, dim 3: 0
  rate of pairs with dim>=2: 6.148e-05   q^-4 = 1.526e-05
  Jacobian rank of the condition dim>=2 at hits: 3:1
  further H over all hits, histogram of matched L (0..6): 0 19 5 0 0 0 0; lines with full VQ2: 0 (in 0 hits)
wall 117.688 s
== search m=3 k=4 n=100000000 seed=303
  hit 1 seen with H_1, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 1 (try 63336663): pair (1,3) dim 2, all pair dims: 1 2 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 11 8 1 0 0 0
    P = (1,5,5)
    Lambda normals = (4,3,9) (5,10,11) (13,15,9) (12,11,7) (8,10,3) (3,10,11)
    H normals = (10,5,15) (5,2,6) (6,6,6)
    markings = [(1,5,5)(1,15,12)(1,13,0)] [(1,5,5)(1,7,13)(1,15,11)] [(1,5,5)(1,8,11)(1,6,1)] [(1,13,9)(1,11,13)(1,4,7)] [(1,9,10)(1,2,5)(1,7,8)] [(1,13,14)(1,15,6)(1,7,0)]
    c = 2 1 10 8 5 14   t = 1 1 1
  hit 2 seen with H_1, H_2 only: tangent dim 25, Jacobian rank of the condition 4
  hit 2 (try 90544289): pair (1,2) dim 2, all pair dims: 2 1 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 23 1 3 0 0 0
    P = (1,8,14)
    Lambda normals = (3,0,5) (7,10,11) (5,9,3) (14,5,6) (15,7,0) (3,9,15)
    H normals = (9,11,14) (11,4,5) (14,0,14)
    markings = [(1,8,14)(1,3,14)(1,9,14)] [(1,8,14)(1,11,2)(1,10,6)] [(1,8,14)(1,6,2)(1,11,7)] [(1,12,6)(1,5,2)(1,8,0)] [(1,4,2)(1,4,13)(1,4,4)] [(1,15,2)(1,10,5)(1,14,6)]
    c = 4 6 4 5 13 12   t = 1 14 5
search m=3 GF(2^4): 100000000 tries, 5447 valid configurations, 117.2s
  rejections: gen 99965794, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 186, c 0, VQ2 0, blocks 28573, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:16339 2:2 3:0  (pairs 16341); configurations with a pair of dim>=2: 2, dim 3: 0
  rate of pairs with dim>=2: 1.224e-04   q^-4 = 1.526e-05
  Jacobian rank of the condition dim>=2 at hits: 3:2
  further H over all hits, histogram of matched L (0..6): 0 34 9 4 0 0 0; lines with full VQ2: 0 (in 0 hits)
wall 117.891 s
== search m=3 k=4 n=100000000 seed=304
  hit 1 seen with H_2, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 1 (try 6419629): pair (2,3) dim 2, all pair dims: 1 1 2; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 15 8 1 0 0 0
    P = (1,12,6)
    Lambda normals = (13,13,12) (4,11,10) (3,5,3) (11,14,15) (14,2,7) (9,4,5)
    H normals = (9,6,11) (12,0,14) (9,4,10)
    markings = [(1,12,6)(1,11,2)(1,1,0)] [(1,12,6)(1,11,3)(1,1,8)] [(1,12,6)(1,7,8)(1,5,14)] [(1,15,9)(1,13,8)(1,11,11)] [(1,2,9)(1,5,11)(1,0,2)] [(1,11,14)(1,0,12)(1,4,2)]
    c = 2 2 2 5 11 13   t = 1 1 14
  hit 2 seen with H_1, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 2 (try 24631602): pair (1,3) dim 2, all pair dims: 1 2 1; tangent dim 22, Jacobian rank of the condition 4; further H: matched-L histogram 0 20 2 1 1 0 0
    P = (1,12,9)
    Lambda normals = (8,1,8) (15,1,6) (13,6,6) (7,10,11) (7,2,3) (4,12,14)
    H normals = (11,8,3) (4,6,10) (11,1,13)
    markings = [(1,12,9)(1,15,11)(1,2,12)] [(1,12,9)(1,7,13)(1,0,11)] [(1,12,9)(1,11,14)(1,9,12)] [(1,15,1)(1,10,6)(1,4,11)] [(1,10,0)(1,5,10)(1,4,5)] [(1,8,1)(1,4,3)(1,11,8)]
    c = 14 11 14 14 14 13   t = 1 1 15
  hit 3 seen with H_1, H_2 only: tangent dim 25, Jacobian rank of the condition 4
  hit 3 (try 69326541): pair (1,2) dim 2, all pair dims: 2 1 1; tangent dim 22, Jacobian rank of the condition 3; further H: matched-L histogram 0 16 4 0 0 0 0
    P = (1,12,11)
    Lambda normals = (5,6,1) (2,6,9) (7,7,2) (12,2,5) (2,5,4) (8,6,14)
    H normals = (7,7,14) (1,7,11) (2,1,14)
    markings = [(1,12,11)(1,2,9)(1,8,0)] [(1,12,11)(1,15,12)(1,4,1)] [(1,12,11)(1,7,9)(1,0,10)] [(1,10,9)(1,12,4)(1,2,7)] [(1,4,12)(1,11,4)(1,5,0)] [(1,1,1)(1,4,5)(1,8,4)]
    c = 1 4 6 5 9 1   t = 1 3 12
  hit 4 seen with H_2, H_3 only: tangent dim 25, Jacobian rank of the condition 4
  hit 4 (try 84834429): pair (2,3) dim 2, all pair dims: 1 1 2; tangent dim 22, Jacobian rank of the condition 4; further H: matched-L histogram 0 19 7 0 0 0 0
    P = (1,12,0)
    Lambda normals = (11,2,2) (14,6,12) (4,14,9) (3,11,7) (6,11,2) (7,12,13)
    H normals = (8,11,14) (10,14,15) (14,15,2)
    markings = [(1,12,0)(1,8,4)(1,14,2)] [(1,12,0)(1,14,1)(1,11,10)] [(1,12,0)(1,4,1)(1,7,3)] [(1,6,14)(1,12,2)(1,15,0)] [(1,3,4)(1,15,11)(1,12,12)] [(1,15,9)(1,1,10)(1,3,0)]
    c = 2 13 6 13 14 4   t = 1 14 6
search m=3 GF(2^4): 100000000 tries, 5388 valid configurations, 117.4s
  rejections: gen 99965520, normals 0, p_H 0, marks 0, H meets mark 0, P 0, points 0, exactness 0, cubic 191, c 0, VQ2 0, blocks 28901, V_inf 0, rank 0, j 0
  pair dims: 0:0 1:16160 2:4 3:0  (pairs 16164); configurations with a pair of dim>=2: 4, dim 3: 0
  rate of pairs with dim>=2: 2.475e-04   q^-4 = 1.526e-05
  Jacobian rank of the condition dim>=2 at hits: 3:2 4:2
  further H over all hits, histogram of matched L (0..6): 0 70 21 2 1 0 0; lines with full VQ2: 0 (in 0 hits)
wall 118.007 s
```

`out_fiber.txt` (Faser von dΘ, Zweierfamilie, GF(2⁸); Reihenfolge der 68 Unbekannten: acht Normalen zu je drei Koordinaten, 18 Markierungen zu je zwei affinen Koordinaten, c₀ … c₅, t₁, t₂):

```text
== fiber m=2 k=8 n=4 seed=3
  sample 0: fibre dim 3; rank on Lambda normals 3, H normals 2, all normals 3, markings 3, (c,t) 0
   dir 0: 196 0 0 151 0 0 113 0 0 103 0 0 185 0 0 0 0 0 207 0 0 91 0 0 184 105 96 151 44 71 184 105 65 105 167 105 184 105 109 125 28 135 194 66 208 47 239 32 211 68 247 30 21 182 224 77 105 1 0 0 0 0 0 0 0 0 0 0
   dir 1: 136 0 0 0 0 0 123 0 0 248 0 0 231 0 0 131 0 0 80 0 0 241 0 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 1 0 0 0 0 0 0 0 0 0
   dir 2: 44 0 0 246 0 0 155 0 0 193 0 0 36 0 0 5 0 0 139 0 0 104 0 0 184 104 96 150 44 70 184 104 65 104 167 104 184 104 109 124 28 134 194 67 208 46 239 33 211 69 247 31 21 183 224 76 105 0 0 1 0 0 0 0 0 0 0 0
  sample 1: fibre dim 3; rank on Lambda normals 3, H normals 2, all normals 3, markings 3, (c,t) 0
  sample 2: fibre dim 3; rank on Lambda normals 3, H normals 2, all normals 3, markings 3, (c,t) 0
  sample 3: fibre dim 3; rank on Lambda normals 3, H normals 2, all normals 3, markings 3, (c,t) 0
wall 0.021 s
```

`python3 verify_hit2.py`:

```text
GF(2^4), 2 H: cubic rank 8, block rank 17, j_* in all A_h True, pair dims [2]
GF(2^4), 2 H: cubic rank 8, block rank 17, j_* in all A_h True, pair dims [2]
GF(2^5), 2 H: cubic rank 8, block rank 17, j_* in all A_h True, pair dims [2]
GF(2^4), 3 H: cubic rank 9, block rank 17, j_* in all A_h True, pair dims [1, 1, 2]
```
