Außerhalb der Stufen, ungeprüft, kein Status.

# C₁₂ über F₂: Lässt sich Astras Resttest rechnen?

**Autor:** Claude Code (Opus). **Auftrag:** [auftrag-opus-c12-resttest.md](auftrag-opus-c12-resttest.md). **Lesestand:** `main` bei [`2d0107734752e64826de88f540db6191fca54da8`](https://github.com/Justus42/matmul-rank-n2m/commit/2d0107734752e64826de88f540db6191fca54da8). Das ist der erste Commit auf der ersten Elternlinie von `main`, der den Auftrag enthält. Hinzugefügt wurde der Auftrag in `5f45256fa61bd1cfd524d29225279f7811bfa403`. Der spätere Commit `f0ccf4c` auf `main` betrifft nur E₁₁-Dateien, die ich nicht benutze.

**Verbrauch:** keine Subagenten, keine Fremdmodell-Anfragen. Zwei Rechenblöcke, jeder unter 30 Minuten: `run.sh` 25 min 28 s, `run_links.sh` 10 min 0 s. Dazu kamen kurze Probeläufe unter einer Minute.

**Belegarten.** *hergeleitet* heißt eigene Herleitung in diesem Text. *nachgerechnet* heißt eigenes Programm in [opus-c12-resttest/](opus-c12-resttest/) mit Log. *übernommen (Quelle)* heißt nicht nachgeprüft. Eine Kennzeichnung gilt bis zur nächsten.

**Gelesen:** [codex-astra-e11-c12-f2.md](codex-astra-e11-c12-f2.md) samt `test.py`, [opus-binaerer-schritt-m10-12.md](opus-binaerer-schritt-m10-12.md) Kopf und §1, `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, alle Dateien unter `versuche/` nach Namen und `V-E11-C12-pfadraeume.md` ganz. Daten kamen aus `verfahren/3x2x{5,6,7,8}-*-hk71.json` und `erkundung/katalog-export/bausteine/3x2x{3,4}-*-hk*.json`, `3x2x16-r79-gf2-binaryTerms16.json`, `3x2x17-r84-gf2-terms17.json` und `3x2x18-r89-gf2-binaryTerms18.json`.

## Kurzantwort

1. **Der Test aus Astras §7 ist richtig, notwendig und hinreichend** (hergeleitet, für m = 1 bis 12 nachgerechnet). Der Kern der Pfadabbildung besteht genau aus den 3m Zielrichtungen. Ausgaben existieren also genau dann, wenn Produktrang minus Pfadrang gleich 3m ist. Die Zahlen stimmen: 21 Rang-eins-Typen, 42 Rahmen, Produktrang 59, Pfadrang 23. Für C₁₂ gilt |Ω| ∈ {13, …, 17} und |Y| = 59 − |Ω| ∈ {42, …, 46}.
2. **Der Test ist aber das volle Problem** (hergeleitet). Er entscheidet, ob ⟨3,2,12⟩ über F₂ eine Zerlegung der Länge 59 hat. Vom Profil C₁₂ enthält er nur die Zahl |Ω|. Die Größen k_H, L, n, d_Ω und q_Ω sind global und leben über F₂(z). Sie filtern nur vollständige Kandidaten, keine Teilbelegungen. Eine getrennte Rechnung für die drei Paare (k_H, L) ist deshalb kein kleineres Problem.
3. **Die Rechnung ist nicht in vertretbarer Zeit machbar** (nachgerechnet). Schon die linken Multimengen bilden unter GL₃(F₂) × GL₂(F₂) genau 3 062 566 493 256 681 510 460 165 893 ≈ 2^91,3 Bahnen (Burnside). Zu jeder linken Liste gibt es nach GL₁₂(F₂) und Vertauschungen noch mindestens 2^1008 rechte Belegungen. Mein SAT-Löser widerlegt schon die bekannten Fälle m = 2, r = 10 und m = 3, r = 14 nicht in 1500 s. Bei festgehaltenen linken Faktoren eines bekannten Verfahrens findet er bei m = 4 in 600 s keine Lösung.
4. **Nebenergebnis** (hergeleitet, nachgerechnet): S = ker Γ ist der Spaltenraum der Pfadmatrix. Damit ist u = 23 − rk Π_Y binär und ohne Ausgaben prüfbar. Bei den drei binären Verfahren der Länge 5m − 1 (m = 16, 17, 18) gilt |Ω| = m + 1 und u = 0.
5. **Kleinster Zwischenschritt mit Aussicht auf einen Ausschluss** (§4): Zuerst ein Strukturlemma, das die rechten Y-Zeilen an jedem Fano-Punkt in feste binäre Räume legt, wie Astras §4 für E₁₁ bei u = 2. Danach eine Projektion wie in Astras §5.1. Am nächsten liegt der Zweig u = 2, also |Ω| = 17 und d_Ω = q_Ω = 1. Diesen Zweig lassen alle drei Paare zu.

## 1. Prüfung von §7

### 1.1 Das Kriterium

**Hergeleitet.** Ein Term hat den linken Faktor α ∈ F₂^{3×2} mit den Spalten a, b und den rechten Faktor β ∈ F₂^{2×m} mit den Zeilen p, q. Seine Produktzeile ist vec(α) ⊗ vec(β) ∈ F₂^6 ⊗ F₂^{2m}. Astras Pfadabbildung (in `test.py` die Funktion `paths` mit `endpoints`) ist auf reinen Tensoren
\[
 \Phi\big((a|b)\otimes(p;q)\big)=\big(a\otimes q,\; b\otimes p,\; (a+b)\otimes(p+q)\big)\in (F^{3}\otimes F^{m})^{3}.
\]
Sie ist bilinear, also linear auf F^6 ⊗ F^{2m}. In den vier Blöcken X_{ap}, X_{aq}, X_{bp}, X_{bq} lautet sie (X_{aq}, X_{bp}, X_{ap} + X_{aq} + X_{bp} + X_{bq}). Sie ist surjektiv. Ihr Kern ist {X_{aq} = X_{bp} = 0, X_{ap} = X_{bq}} und hat Dimension 3m. Das Ziel c_{ij} = a_{i0}b_{0j} + a_{i1}b_{1j} hat X_{ap} = X_{bq} = E_{ij} und sonst null. Also gilt ker Φ = Spann der 3m Ziele.

Sei V der Spann der r Produktzeilen. Die Ziele liegen genau dann in V, wenn dim(V ∩ ker Φ) = 3m ist. Das ist gleichwertig mit rk(Produkte) − rk(Pfade) = 3m, denn dim Φ(V) = dim V − dim(V ∩ ker Φ). Bei r = 59 und der Untergrenze R(⟨3,2,12⟩) ≥ 59 (übernommen, README, Status geprüft) muss der Produktrang 59 sein. Sonst reichten weniger Produkte. Damit ist der Pfadrang 23 = 2m − 1. Die Bedingung ist notwendig und für die Ausgabeergänzung hinreichend. Ausgaben über einem Oberkörper sind schon binär, weil die Ziele binär sind und V binär erzeugt ist.

**Nachgerechnet** (`kriterium.py`, `kriterium.log`):
- Für m = 1 bis 12 hat ker Φ die Dimension 3m und enthält die 3m unabhängigen Ziele.
- Die 63 nichtverschwindenden binären 3×2-Matrizen sind 21 vom Rang eins und 42 vom Rang zwei. Ein Rang-zwei-Faktor ist genau ein geordnetes Paar unabhängiger Spalten, also ein Rahmen im Sinn Astras.
- **Positivkontrollen.** Neun binäre Verfahren bestehen den Test: Hopcroft–Kerr für m = 3 bis 8 (Länge 5m, Z-Daten mod 2) und die drei GF(2)-Verfahren der Länge 5m − 1 bei m = 16, 17, 18. Jedes hat volle Brent-Probe mit den mitgelieferten Ausgaben und Produktrang r. Der Pfadrang ist 2m bzw. 2m − 1.
- **Hinreichend, konstruktiv.** Aus dem Test allein rekonstruiert das Programm die Ausgaben durch Elimination. Die volle Brent-Probe besteht dann für alle neun Verfahren.
- **Negativkontrollen.** Streicht man irgendeinen Term, fällt der Test in allen Fällen durch. Ein zufälliges Bit in β wurde je Term einmal gekippt. Danach bestanden vier Varianten den Test (zwei bei m = 16, je eine bei m = 17 und 18). Auch für sie besteht die Brent-Probe mit den rekonstruierten Ausgaben. Es sind also echte andere Verfahren und keine Fehler des Tests.

### 1.2 Was der Test nicht leistet

**Hergeleitet.** Über F₂ ist jede Zerlegung binär. Der Test mit 21 bzw. 42 Typen links und beliebigen binären Zeilen rechts ist deshalb die vollständige Frage, ob R_{F₂}(⟨3,2,12⟩) = 59. Die Einschränkung auf C₁₂ geht nur über Zusatzbedingungen ein. Astra schreibt dazu „Verlange die genannten Ränge und Bedingungen im bewegten Rahmen“. Diese Bedingungen sind:

| Größe | binär lokal prüfbar? | Bemerkung |
|---|---|---|
| \|Ω\| (Zahl der Rang-zwei-Stellen) | ja, je Stelle | Kardinalitätsbedingung |
| u = dim(S ∩ F^Ω) | nur am ganzen Kandidaten, binär | u = 23 − rk Π_Y, §1.4 |
| d_Ω, q_Ω, dim C = 37 | nur am ganzen Kandidaten, über F₂(z) | C = S P₁ braucht a = α(1,z)ᵀ |
| n = dim H = 4, k_H, L | nur am ganzen Kandidaten, über F₂(z) | J = Spaltenraum von zP + Q |

Keine dieser Größen beschneidet eine Teilbelegung, mit Ausnahme von |Ω|. Für die Paare gilt nach Astras Tabelle: bei (11, 20) ist u ∈ {1, 2}, also |Ω| ∈ {15, 16, 17}. Bei (11, 21) und (12, 23) ist u ∈ {0, 1, 2}, also |Ω| ∈ {13, …, 17}. Die Trennung nach (k_H, L) verkleinert den Suchraum vorab also nur über diese Schranke für |Ω|.

### 1.3 Die Zahlen für C₁₂

**Hergeleitet aus Astras Formeln, deren Eingänge übernommen sind** (`codex-astra-e11-c12-f2.md` §1, §2, §7):
- ρ = dim T = 3m − dim S = 36 − 23 = 13.
- |Ω| = ρ + u + d_Ω + q_Ω mit d_Ω, q_Ω ∈ {0, 1} und ℓ₀ = d_Ω + q_Ω − u ≥ 0.
- Daraus folgt: u = 0 gibt |Ω| ∈ {13, 14, 15}, u = 1 gibt {15, 16}, u = 2 gibt 17. Insgesamt also |Ω| ∈ {13, …, 17} und |Y| ∈ {42, …, 46}, wie Astra schreibt.

Bemerkung: q_Ω = |Ω| − dim(C ∩ F^Ω) gilt nach Definition. Die Formel ist also eine Zerlegung von |Ω|. Inhalt haben die Schranken d_Ω ≤ 1 und q_Ω ≤ 1 (übernommen). Die Untergrenze |Ω| ≥ ρ folgt aus der Injektivität von Θ auf T mit Bild in F^Ω (übernommen, §1 bei Astra).

### 1.4 S ist der Spaltenraum der Pfadmatrix

**Hergeleitet.** Die r Produktzeilen ρ_t seien unabhängig, und Π sei die r × 9m-Matrix der Pfadzeilen π_t = Φ(ρ_t). Die Spalte von Γ zum Ziel (i, j) ist der Koordinatenvektor y des Ziels in der Basis ρ_t. Wegen Φ(Ziel) = 0 gilt Σ y_t π_t = 0, also y ⊥ jede Spalte von Π. Damit liegt der Spaltenraum von Π in S = {x : xᵀΓ = 0}. Beide haben Dimension r − 3m, wenn der Test besteht. Also sind sie gleich. Folglich ist S binär und ohne Ausgaben bekannt, und es gilt
\[
 u=\dim(S\cap F^\Omega)=\operatorname{rk}\Pi-\operatorname{rk}\Pi_Y = 23-\operatorname{rk}\Pi_Y .
\]
Die Skalierung der Koordinaten mit λ₀ im bewegten Rahmen ändert diese Dimension nicht.

**Nachgerechnet.** Bei allen neun Verfahren stimmt u aus den Pfaden mit u aus den Ausgaben überein. Für m = 16, 17, 18 (Länge 5m − 1) ist |Ω| = m + 1 und u = 0. Das passt zu |Ω| = ρ + u + d_Ω + q_Ω mit ρ = m + 1, falls dort g = 0 ist. Das habe ich nicht geprüft.

## 2. Größe des Suchraums

**Nachgerechnet** (`groesse.py`, `groesse.log`):

| Größe | Wert |
|---|---|
| Unbekannte im Brent-System (α, β, γ) | 59 · (6 + 24 + 36) = 3894 |
| kubische Gleichungen über F₂ | 6 · 24 · 36 = 5184 |
| ungeordnete Termmengen (α, β), 59 aus 63 · (2^24 − 1) | ≈ 2^1502 |
| nach GL₃ × GL₂ × GL₁₂ (Untergrenze für Bahnen) | ≥ 2^1350 |
| linke Multimengen, \|Ω\| = 13, …, 17 | 2^95,2 bis 2^100,5 je \|Ω\| |
| deren Bahnen unter GL₃(F₂) × GL₂(F₂) (Burnside, exakt) | 2^85,2 bis 2^90,5 je \|Ω\|, zusammen 2^91,3 |
| rechte Belegungen je linker Liste nach GL₁₂(F₂) und 59! | ≥ 2^1008 |

**Hergeleitet.** Die Symmetrien sind GL₃(F₂) × GL₂(F₂) links (Ordnung 1008), GL₁₂(F₂) rechts (Ordnung ≈ 2^142,2) und die Vertauschung der Terme. Skalierungen sind über F₂ trivial. Eine Transpositionssymmetrie bildet ⟨3,2,12⟩ nicht auf sich ab. Selbst nach voller Symmetriereduktion bleiben links 2^91 Fälle, rechts bleibt ein Rest jenseits jeder Aufzählung.

**Hergeleitet, als Vorfilter schwach.** Weitere linke Vorfilter liefert die Substitution: Man schränkt A auf einen Unterraum W ein und bekommt #{t : α_t verschwindet auf W} ≤ 59 − R(T|_W). Für W = {A : Ae₂ = 0} ist T|_W = ⟨3,1,12⟩ vom Rang 36. Also liegen höchstens 23 Faktoren in derselben inneren Richtung x·yᵀ mit festem y. Solche Schranken schneiden nur Ränder der Multimengen ab und ändern die Größenordnung 2^91 nicht. Ich habe sie deshalb nicht codiert.

## 3. Rechnung für die drei Paare

**Nicht durchgeführt.** Die Paare (11, 20), (11, 21) und (12, 23) unterscheiden sich binär nur in der zulässigen Menge für |Ω| (§1.2). Eine getrennte Rechnung wäre dreimal das volle Problem.

**Nachgerechnet, zur Kalibrierung** (`sat_klein.py`, `sat.log`, `links.log`). Das Brent-System für ⟨3,2,m⟩ der Länge r ist als SAT-Problem codiert (CaDiCaL 1.5.3 über python-sat). Nach §1.1 ist es dem Resttest gleichwertig. Linke Faktoren sind lexikographisch geordnet, alle Faktoren ungleich null. Jede gefundene Lösung prüft das Programm mit der Brent-Probe und dem Pfadtest aus `kriterium.py`.

| m | r | linke Faktoren | Ergebnis | Zeit |
|---|---|---|---|---|
| 1 | 6 | frei | lösbar | 0,0 s |
| 1 | 5 | frei | unlösbar | 0,1 s |
| 2 | 11 | frei | lösbar | 24,9 s |
| 2 | 11 | frei, \|Ω\| = 2 verlangt | lösbar | 7,3 s |
| 2 | 10 | frei | keine Entscheidung | > 1500 s |
| 3 | 15 | frei | keine Entscheidung | > 1500 s |
| 3 | 14 | frei | keine Entscheidung | > 1500 s |
| 3 | 15 | fest = HK m = 3 | lösbar | 1,1 s |
| 3 | 14 | fest = HK m = 3 ohne Term 0 | unlösbar | 13,5 s |
| 4 | 20 | fest = HK m = 4 | keine Entscheidung | > 600 s |
| 4 | 19 | fest = HK m = 4 ohne Term 0 | keine Entscheidung | > 600 s |
| 5 | 25 | fest = HK m = 5 | keine Entscheidung | > 600 s |

Übernommen (README, Literaturbericht): R(⟨3,2,2⟩) = 11 (Alekseyev) und R(⟨3,2,3⟩) = 15 (Burichenko). Die Fälle r = 10 bei m = 2 und r = 14 bei m = 3 sind also unlösbar. Der Löser kann das in 25 Minuten nicht zeigen.

**Positivkontrolle im Sinn des Auftrags.** Der Test erkennt alle neun bekannten Verfahren (§1.1). Als Suche findet er mit den linken Faktoren von Hopcroft–Kerr ein Verfahren der Länge 15 bei m = 3 in 1,1 s. Frei findet er bei m = 3 in 1500 s keines. Die Kontrolle „findet ein bekanntes Verfahren der Länge 5m“ besteht also nur mit festgehaltener linker Seite, und nur bis m = 3.

## 4. Warum die volle Rechnung zu groß ist, und was kleiner ginge

**Hergeleitet aus §2 und §3.** Drei Gründe:

1. Links allein sind es 2^91 Bahnen. Jede bräuchte einen eigenen Lauf mit festen linken Faktoren. Bei m = 3 kostet ein unlösbarer Fall 13,5 s. Bei m = 4 reichen 600 s schon für einen lösbaren Fall nicht. Bei m = 12 mit 59 Termen ist ein Lauf je Bahn nicht absehbar.
2. Frei gestellt ist das System mit 3894 Unbekannten und 5184 kubischen Gleichungen gut sechsmal so groß wie das Brent-System für ⟨3,3,3⟩ mit 22 Termen (22 · 27 = 594 Unbekannte, 729 Gleichungen). **Übernommen aus Literaturkenntnis, nicht nachgeprüft:** Ob ⟨3,3,3⟩ über F₂ Rang 22 hat, ist offen, auch nach SAT-Suchen (Heule, Kauers, Seidl 2019). Mein Lauf bei m = 2 mit 3190 Variablen nach Tseitin entscheidet schon nicht.
3. Die Profilgrößen außer |Ω| wirken erst auf vollständige Kandidaten (§1.2). Sie helfen also nicht beim Beschneiden.

**Kleinster Zwischenschritt, der noch etwas ausschließen könnte** (hergeleitet als Plan, nicht gerechnet):

- *Schritt A, Beweis, keine Rechnung.* Ein Lemma wie Astras §4 für E₁₁ bei u = 2: Die rechten Y-Zeilen liegen nach Skalierung an jedem der sieben Fano-Punkte P in einem festen binären Raum W_P. Für C₁₂ ist u = 2 nur mit d_Ω = q_Ω = 1 möglich, also |Ω| = 17 und |Y| = 42 (§1.3). Astras Beweis benutzt d_Ω = 1 (Zerfall von S_Y nach Punkten) und ℓ₀ = 0. Beides gilt in diesem Zweig. Ob der Rest des Beweises ohne E₁₁-Spezifika (J = HP₁) durchgeht, habe ich nicht geprüft. Das ist **vermutet**.
- *Schritt B, Rechnung.* Mit festen W_P wird die Y-Seite linear. Dann bleibt die Wahl der W_P bis auf GL₁₂(F₂), vermutlich eine fahnenartige Datenmenge mit wenigen Bahnen, und die 17 Ω-Produkte. Eine Projektion außen modulo eines Punktes und rechts auf wenige Koordinaten wie in Astras §5.1 macht das endlich. Die Größe lässt sich erst nach Schritt A schätzen.
- *Billigster binärer Filter, sofort verfügbar.* u = 23 − rk Π_Y (§1.4) trennt die drei u-Zweige an jedem vollständigen Kandidaten, ohne F₂(z). Für eine Suche taugt er nicht als Beschneidung.

Ohne Schritt A sehe ich keinen endlichen Zwischenschritt, der in einem 30-Minuten-Block etwas über C₁₂ ausschließt.

## 5. Dateien und Lauf

- [opus-c12-resttest/run.sh](opus-c12-resttest/run.sh) startet `kriterium.py`, `groesse.py` und die freien SAT-Läufe. Die Logs sind `kriterium.log`, `groesse.log`, `sat.log` und zusammengefasst `run.log`. Die Laufzeit liegt unter 30 min, die SAT-Läufe sind durch `timeout` begrenzt. Nach dem Lauf habe ich `kriterium.py` um die Spalte `u_from_paths` ergänzt und `groesse.py` um die Schranke mit 59!. Beide Logs sind danach neu erzeugt, die Ergänzungen dauern unter zwei Sekunden.
- [opus-c12-resttest/run_links.sh](opus-c12-resttest/run_links.sh) startet die Läufe mit festen linken Faktoren. Das Log ist `links.log`, mit Zeit in `run_links.log`.
- Voraussetzungen: Python 3.10+. `kriterium.py` und `groesse.py` brauchen nur die Standardbibliothek, `sat_klein.py` braucht `python-sat` (MIT-Lizenz, über pip installiert, nicht im Repo).
- Gescheiterter Ansatz: [versuche/V-C12-resttest-direkt.md](../../versuche/V-C12-resttest-direkt.md).
- Kein Lean-Lauf.
