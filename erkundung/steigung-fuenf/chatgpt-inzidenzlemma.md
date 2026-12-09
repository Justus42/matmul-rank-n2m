Außerhalb der Stufen, ungeprüft, kein Status.

# Lokale Identität und Inzidenzlemma bei Δ_A = 0

**hergeleitet (Prosa)** — Urteil in drei Sätzen: Die Identität (L_u) ist charakteristikfrei richtig, auch bei Rang-zwei-B_s, und die untere Inzidenzsumme folgt ohne (I) durch Einschränkung auf lineare Schnitte der beiden surjektiven Abbildungen. Die termweisen Aussagen (I) und (II) sind dagegen selbst im doppelt exakten Fall falsch: Ein Basiswechsel zwischen zwei HK3-Kopien erhält das vollständige Verfahren, aber erzeugt einen Rang-eins-Term mit vier aktiven Kernindizes. Damit schließt Teilfrage 1 nicht; erforderlich ist ein neuer, basiswechselverträglicher Satz über die Kosten der lokalen Zerlegungen, und Teilfrage 2 bleibt nach der Abbruchregel unbearbeitet.

## 0. Lesebasis

**übernommen (Quelle)** — Repo `Justus42/matmul-rank-n2m`, Zweig `main`, fixierter Commit [`83de6491419dac332b46ebcfdc2a40f702c406b0`](https://github.com/Justus42/matmul-rank-n2m/commit/83de6491419dac332b46ebcfdc2a40f702c406b0). Ausgewertet wurden an diesem Commit:

- `erkundung/steigung-fuenf/auftrag-chatgpt-inzidenzlemma.md`, ganz;
- `CLAUDE.md`;
- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md`, §§1, 2, 5;
- `erkundung/steigung-fuenf/claudecode-hk-inzidenzen.md`, Auf einen Blick, §§2, 4, 6, 7;
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`, §§2, 3, 7;
- `erkundung/claudecode-traeger-deltaA0.md`, insbesondere die Aussagen V1 und V2.

**übernommen (Quelle)** — Die Schnittstelle hat die Dateien vollständig abgerufen; für die abschnittsweise verlangten Dateien wurden die betreffenden Abschnitte ausgewählt, bei der Trägerdatei erschienen auch benachbarte Muster und Trägerdaten. Die optionale Literaturdatei war nicht erforderlich. Keine gesperrte Datei geöffnet, keine weiteren Repo-Quellen aufgerufen, keine Repo-Änderung. Frühere Gesprächsinhalte zum Projekt und zur Zweitmeinung waren eingeblendet; die mathematischen Voraussetzungen dieses Berichts werden jedoch ausschließlich aus der genannten Lesebasis genommen. Keine numerische Rechnung, kein Programm, kein Fremdmodell. Die HK3-Ausgangsdaten werden aus der zugelassenen Quelle übernommen, nicht erneut geprüft.

## 1. Teilfrage 1 — Grundlage

### 1.1 Die lokale Identität (L_u)

**hergeleitet (Prosa)** — Es sei K ein beliebiger Körper. Verwende die Konvention der Begleitdatei: A_t ∈ K^{3×2}, B_t ∈ K^{2×m}, C_t ∈ K^{m×3} für die Ω-Terme, und A_s = x_s y_s für die übrigen Terme s ∈ Y. Die vollständige Brent-Identität, kontrahiert mit φ ∈ K^{2×3} und ψ ∈ K^{m×2}, lautet

    ψφ = Σ_{t∈Ω} tr(φ A_t) tr(ψ B_t) C_t
        + Σ_{s∈Y} (y_s φ x_s) tr(ψ B_s) C_s.

Hier ist y_s φ x_s die Spur von φ A_s. Der Ausdruck tr(ψ B_s) ist gleich tr(B_s ψ); dies gilt auch für rechteckige Faktoren. In diesem Schritt wird B_s nicht als Rang-eins-Matrix vorausgesetzt.

**hergeleitet (Prosa)** — Fixiere u ∈ Ω und klammere die Identität links mit B_u und rechts mit A_u ein. Wegen Δ_A = 0 gelten die exakten Kernblockgleichungen B_u C_t A_u = δ_{tu} I₂. Setze P = φ A_u, Q = B_u ψ und M_{s,u} = B_u C_s A_u. Dann verschwindet jeder Ω-Term außer dem u-ten; dessen Wert ist tr(P) tr(Q) I₂. Die rechte Seite nach der Einklammerung ist QP. Somit lautet die verbleibende Identität genau wie bei Fable:

    (L_u)   Σ_{s∈Y} (y_s φ x_s) tr(ψ B_s) M_{s,u}
                    = QP − tr(P) tr(Q) I₂.

**hergeleitet (Prosa)** — Es gibt keine Division durch zwei und keine Voraussetzung an |K|. In Charakteristik 2 ist die Subtraktion die Addition; bei P = Q = I₂ ergibt sich wie bei Fable I₂. Die Identität gilt für die tatsächlichen C_s des Verfahrens und nicht automatisch für beliebige Hebungen der Rahmenfunktionale c̄_s: Ein Zusatz aus span{C_t} verändert M_{s,u} um ein skalares Vielfaches von I₂. Die Eigenvektoreigenschaft aus der Rahmenbedingung ist zwar unter diesem Zusatz invariant, die Aussage M_{s,u} = 0 hingegen nicht. Für die Zählung sind die durch das vollständige Verfahren festgelegten Hebungen zu benutzen.

### 1.2 Auslöschung und die sechs lokalen Terme — (I) ist hierfür unnötig

**hergeleitet (Prosa)** — Setzt man φ A_u = 0 oder B_u ψ = 0, ist die rechte Seite von (L_u) null. So erhält man genau die beiden von Fable angegebenen Auslöschungsidentitäten. Dabei verschwindet auf der A-Seite jeder Term mit x_s ∈ im A_u, auf der B-Seite jeder Term, dessen gesamter Zeilenraum von B_s im Zeilenraum von B_u liegt. Das sind Aussagen über Summen; sie besagen noch nicht, dass die verbleibenden Summanden einzeln null sein müssen.

**hergeleitet (Prosa)** — Eine wichtige Vereinfachung gegenüber `claudecode-hk-inzidenzen.md` §4.2: Die Folgerung n_u ≥ 6 braucht (I) überhaupt nicht. Die Diagonalblockgleichung erzwingt Rang zwei für A_u und B_u. Daher sind die beiden Abbildungen φ ↦ φ A_u und ψ ↦ B_u ψ surjektiv auf K^{2×2}. Wähle je einen linearen Rechtsinversen, also lineare Schnitte P ↦ φ(P) und Q ↦ ψ(Q). Diese Schnitte existieren über K ohne Körpererweiterung.

**hergeleitet (Prosa)** — Setzt man die Schnitte in (L_u) ein, erhält man eine Zerlegung des festen bilinearen Tensors

    T(P,Q) = QP − tr(P) tr(Q) I₂

in höchstens n_u := |{s ∈ Y : M_{s,u} ≠ 0}| Terme: y_s φ(P) x_s ist eine Linearform in P, tr(ψ(Q) B_s) eine Linearform in Q und M_{s,u} ein fester Ausgabefaktor. Dies gilt unabhängig davon, ob die jeweiligen Linearformen vor der Einschränkung über P und Q faktorisieren. Manche eingeschränkten Terme können verschwinden; das schadet der unteren Schranke nicht. Insbesondere funktioniert das Argument unverändert für Rang-zwei-B_s.

**übernommen (Quelle)** — `claudecode-hk-inzidenzen.md` §4.2 verwendet den klassischen Satz R_K(⟨2,2,2⟩) = 7 über jedem Körper und nennt S. Winograd, „On multiplication of 2×2 matrices“, *Linear Algebra and its Applications* 4 (1971). Ich übernehme diesen Satz als Voraussetzung aus der Lesebasis; keine selbständige Literaturprüfung.

**hergeleitet (Prosa)** — Da QP aus T durch Hinzufügen des einen Terms tr(P) tr(Q) I₂ entsteht, ist R_K(T) ≥ 6. Folglich n_u ≥ 6 für jedes u. Doppeltes Zählen der Paare (s,u) mit M_{s,u} ≠ 0 liefert ohne (I) oder (II):

    Σ_{s∈Y} |I_M(s)| ≥ 6ℓ.

Dies ist der tragfähige Teil der vorgeschlagenen Inzidenzzählung. Er setzt allein die vollständige Brent-Identität, die A-Sättigung und den klassischen Rang sieben voraus. Die Aussage „genau sechs“ für beliebige Verfahren wird damit nicht erhalten; sie bleibt auf die genannten Ausgangsdaten beschränkt.

### 1.3 (I) und (II): bereits dokumentierte Gegenproben

**übernommen (Quelle)** — Die Tabelle in `claudecode-hk-inzidenzen.md` §2 enthält bei HK7-b2 und HK8-b2 je einen Term mit |I_M| = 4. Es handelt sich um Varianten mit Δ_A = 0 und b₂ = 1, nicht um Gegenproben mit Δ_A > 0. Dort steht auch, dass (I) termweise nicht mehr gilt; §4.1 erklärt die Auslöschung durch zwei gemischte Terme. Somit ist (II) für alle A-exakten Verfahren schon nach den im Auftrag erlaubten Daten falsch. Die 24 Ausgangsverfahren mit b₂ = 0 sind davon getrennt zu betrachten.

**hergeleitet (Prosa)** — Es wäre jedoch zu schwach, lediglich auf diese Rang-zwei-Varianten zu verweisen und (II) im doppelt exakten Fall erneut zu vermuten. Die folgenden zwei Kopien mit einem Basiswechsel liefern ein Gegenbeispiel auch mit b₂ = 0. Es verwendet keine Suche und keine Auswertung von Matrizen.

### 1.4 Gegenbeispiel im doppelt exakten Fall: zwei HK3-Kopien

**übernommen (Quelle)** — Arbeite zunächst über K = ℚ, also Charakteristik null und unendlichem Körper. Die Zeile `hk3` in `claudecode-hk-inzidenzen.md` §2 hat m = ℓ = 3, Δ_A = Δ_B = 0. Sie enthält sechs Rang-eins-Terme mit (|I_A|, |I_B|, |I_M|) = (2,2,2), wobei laut demselben Abschnitt I_M = I_A ∩ I_B. Wähle einen solchen Term. Bezeichne seine drei Faktoren mit A = x y, B = v bᵀ und C, wobei v ∈ K² und b ∈ K³ nicht null sind. Seine aktive Kernindexmenge sei J, mit |J| = 2. Das ist die einzige spezielle Eigenschaft der HK3-Daten, die für das Gegenbeispiel gebraucht wird.

**hergeleitet (Prosa)** — Bilde die direkte Summe zweier identischer Kopien dieses Verfahrens in getrennten Spaltengruppen. Beide Kopien benutzen denselben ersten Eingaberaum und dieselben A-Faktoren; B und C werden jeweils in die eigene Spaltengruppe eingebettet. Bezeichne die beiden Kopien des gewählten Terms mit (A,B₁,C₁) und (A,B₂,C₂). Sie haben den exakt gleichen ersten Faktor A und ihre B-Faktoren haben dieselbe K²-Bildgerade K v. Bezeichne mit J₁ und J₂ die jeweiligen Kopien von J in den disjunkten Kernindexmengen. Der Ausgang ist ein vollständiges Verfahren mit m = 6, r = 30 und ℓ = 6, Δ_A = Δ_B = 0.

**hergeleitet (Prosa)** — Ändere ausschließlich diese beiden Y-Terme durch den invertierbaren elementaren Basiswechsel

    (A,B₁,C₁) , (A,B₂,C₂)
       ↦ (A,B₁,C₁ + C₂) , (A,B₂ − B₁,C₂).

Dies ist eine exakte Tensoridentität: Weil der erste Faktor derselbe ist, heben sich die zusätzlich auftretenden Kreuzterme A ⊗ B₁ ⊗ C₂ gegenseitig auf. Beide neuen B-Faktoren haben weiterhin Rang eins: B₂ − B₁ hat nach wie vor die gemeinsame Bildgerade K v und ist wegen der getrennten Spaltenträger nicht null. Auch C₁ + C₂ ist nicht null. Die Termzahl und sämtliche Ränge der A- und B-Faktoren bleiben erhalten. Alle Ω-Tripel bleiben unverändert, insbesondere sämtliche exakten Blockgleichungen. Die Brent-Gleichungen des ganzen Verfahrens, Δ_A = Δ_B = 0 und b₂ = 0 bleiben also erhalten.

**hergeleitet (Prosa)** — Betrachte nun den ersten neuen Term s*. Für einen Kernindex u der ersten Spaltengruppe gilt B_u C₂ = 0, für einen der zweiten B_u C₁ = 0. Daher hat M_{s*,u} = B_u (C₁ + C₂) A_u in der jeweiligen Gruppe genau den alten Wert der dortigen Kopie. Es gibt keine Auslöschung zwischen den Gruppen, da jedes B_u nur seine eigene Gruppe sieht. Also ist

    I_M(s*) = J₁ ⊔ J₂,       |I_M(s*)| = 4.

Das verletzt (II). Der unveränderte B-Faktor B₁ von s* ist hingegen ausschließlich auf der ersten Spaltengruppe getragen. Sein nichttrivialer Zeilenraum kann nicht im Zeilenraum eines B_u der zweiten Gruppe liegen. Für jedes u ∈ J₂ liegt somit u in I_M(s*), aber nicht in I_B(s*). Das verletzt (I), selbst wenn man in (I) nur die verlangte Implikation und nicht die empirisch beobachtete Gleichheit betrachtet.

**hergeleitet (Prosa)** — Dieses Gegenbeispiel erfüllt mehr als die Blockgleichungen: Es stammt aus einem tatsächlichen Verfahren und damit aus einem tatsächlichen Konik-Rahmen. Es besitzt r = 5m und ist doppelt exakt. Insbesondere kann weder der Zusatz Δ_B = 0 noch der Zusatz r = 5m die beiden termweisen Behauptungen retten. Die Eigenvektor- beziehungsweise Diagonalform von M_{s,u} ist damit verträglich: Auf jeder einzelnen Gruppe ist M_{s*,u} dasselbe M wie vorher. Die neue Kopplung betrifft die Anzahl der aktiven Kernindizes, nicht die Eigenrichtungen der einzelnen Matrizen.

**hergeleitet (Prosa)** — Körperreichweite: Die Ausgangsdaten sind in der zugelassenen Quelle über ℚ ausgewertet. Das Gegenbeispiel genügt daher bereits zur Widerlegung der charakteristikfreien Behauptungen. Der Basiswechsel selbst ist über jedem Körper zulässig, auch in Charakteristik 2 (dort wird das Minus zum Plus). Auf andere Körper überträgt sich das Beispiel, sofern dort ein entsprechender Ausgangsterm mit den verlangten nichtverschwindenden Kopplungen vorliegt; das wird hier nicht unabhängig festgestellt.

**hergeleitet (Prosa)** — Der Mechanismus ist nicht auf zwei Kopien beschränkt. Bei beliebig vielen identischen, getrennten Kopien kann man das Ausgabeelement eines markierten Terms um die Ausgabeelemente der übrigen Kopien erweitern und die jeweils kompensierenden B-Faktoren ändern. Die gemeinsame B-Bildgerade bleibt erhalten. Der aktive Kernindexträger des einen Terms wächst dann mit der Kopienzahl, ohne dass Δ_A oder Δ_B wachsen. Es gibt deshalb keine absolute termweise Inzidenzkappe dieser Art, selbst mit der doppelten Exaktheit als Zusatz.

### 1.5 Warum eine Unterraumfassung etwas anderes leisten müsste

**hergeleitet (Prosa)** — Der Basiswechsel in §1.4 bleibt sogar innerhalb eines gemeinsamen Doppeletiketts (i,k), sofern man Fables Notation aus §§1–2 benutzt: y und die B-Bildgerade v sind in den beiden Kopien gleich, und die beiden neuen Rahmenspalten behalten diese Eigenschaften. Er ändert weder den von diesen Spalten aufgespannten Unterraum noch den durch sie und die dualen Funktionale definierten Projektor. Auch die Paarzerlegung als Unterraumdatum bleibt unverändert. Die termweisen I_M-Mengen ändern sich dennoch.

**hergeleitet (Prosa)** — Am Gegenbeispiel kann man die zwei gemischten Terme wieder zusammenfassen und durch den inversen Basiswechsel die alte, günstige Darstellung zurückerhalten. Das ist kein allgemeiner Satz über beliebige Unterraumrahmen. Insbesondere kann man bei einer Gruppierung nicht einfach die Vereinigung der aktiven Kernindizes durch zwei beschränken: Schon diese Zweiergruppe hat vier aktive Kernindizes. Eine bloße Gruppierung ohne Kostenregel ersetzt (II) daher nicht. Umgekehrt widerlegt das Beispiel nicht die Existenz einer anderen, für die Zählung geeigneten Basis jedes Rahmens.

**offen** — Genau hier fehlt ein Normalisierungs- oder Kapazitätslemma. Eine hinreichende, präzise Fassung wäre:

> (N) Zu jedem vollständigen Verfahren mit Δ_A = 0 gibt es eine Darstellung mit denselben Ω-Tripeln und höchstens gleich vielen Y-Termen, in der weiterhin alle Y-Faktoren A Rang eins haben, die Brent-Identität gilt und jeder Y-Term höchstens zwei nichtverschwindende M_{s,u} besitzt.

Die Zusatzforderung (I) könnte dabei entfallen, weil §1.2 sie nicht benötigt. Eine Unterraumvariante müsste stattdessen eine echte Rang- oder Kapazitätsbilanz bereitstellen: Nach Einschränkung auf P und Q muss jeder der ℓ lokalen Tensoren T durch die zugeordneten lokalen Rang-eins-Beiträge dargestellt sein, und die Summe der lokalen Kosten darf höchstens 2|Y| betragen. Es genügt nicht, nur eine Anzahl von Paarstücken oder deren gemeinsamen Projektor anzugeben. (N) ist eine hinreichende Formulierung, keine aus den vorliegenden Bedingungen hergeleitete Eigenschaft; die äquivalente Kostenfrage auf der Ebene lokaler Zerlegungen bleibt offen. Der kritische Punkt ist, warum die Rückführung einer Mischung wie in §1.4 für beliebige, insbesondere nicht in direkte Kopien zerfallende Rahmen möglich sein sollte.

### 1.6 Prüfstein 24m/5

**hergeleitet (Prosa)** — Die gewünschte konditionale Rechnung ist korrekt. Wäre (II) für eine zulässige Darstellung erfüllt, dann erhielte man zusammen mit §1.2 die Abschätzung

    6ℓ ≤ Σ_s |I_M(s)| ≤ 2|Y| = 2(6m − 2ℓ).

Die daraus folgende Kappe ist ℓ ≤ 6m/5; mit r = 6m − ℓ folgt r ≥ 24m/5. Dieselbe Folgerung ergäbe sich bei (N), weil die Normalisierung nicht mehr Y-Terme verwenden dürfte. Das ist der im Auftrag genannte bekannte Steigungswert, kein stärkerer Satz. Da (II) für den ursprünglichen Rahmen falsch und (N) offen ist, liefert diese Route die Schranke nicht unbedingt. Ich beanspruche keinen neuen Nachweis der bekannten Untergrenze.

**offen** — Eine endliche Gegenkontrolle, falls später verlangt: Man kann aus den rationalen `hk3`-Daten einen der in §2 ausgewiesenen doppelt inzidenten Terme wählen, zwei getrennte Kopien bilden, den in §1.4 angegebenen Basiswechsel durchführen und anschließend Brent-Gleichungen, beide Split-Defekte, B-Ränge und die I_M-/I_B-Mengen des markierten Terms kontrollieren. Erwartet werden vier aktive Kernindizes und fehlende B-Inzidenz in der zweiten Gruppe bei Δ_A = Δ_B = 0. Das ist lediglich eine Beschreibung der möglichen Kontrolle; sie wurde nicht ausgeführt.

## 2. Abbruch

**offen** — Teilfrage 1 schließt nicht, da (II) in der verlangten Allgemeinheit auch für vollständige doppelt exakte Verfahren scheitert. Eine basisunabhängige beziehungsweise durch zulässige Normalisierung erreichbare Kapazitätskappe nach §1.5 ist der genau fehlende Satz. Die lokale Identität und die untere Inzidenzsumme bleiben verwendbar. Teilfrage 2 (Zuordnung der Inzidenz-zwei- zu Inzidenz-eins-Termen, Mittelwert 3/2, Struktur kürzester Zerlegungen von T) wird entsprechend der Abbruchregel nicht begonnen. K₀ und die Hopcroft–Kerr-Vermutung selbst werden durch das Gegenbeispiel nicht berührt.
