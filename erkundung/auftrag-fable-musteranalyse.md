Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: Musteranalyse über alle Stränge

Dossier des Begleitchats vom 14.12.2026, aus `erkundung/LANDKARTE.md`, `lean/MatMulRank/ChallengePappus.lean` und den Lesenotizen des Tages. Der Auftrag ist in sich geschlossen; Fable braucht keinen Zugriff auf das Repo. Der Text ab „Auftrag“ wird unverändert eingefügt.

---

## Auftrag

Du bekommst den Stand eines Forschungsprojekts zum Tensorrang R_K(⟨n,2,m⟩) der Matrixmultiplikation (n×2 mal 2×m) über einem Körper K. Die Beweise haben KI-Modelle geschrieben, kein Mensch vom Fach hat sie gelesen. Die Marken sagen, wie belastbar eine Zahl ist: **geprüft** (Lean, formal abgeglichen), **Lean** (Lean ohne `sorry`, nicht formal abgeglichen), **gegengelesen** (Prosa, von einem zweiten Modell gelesen), **Prosa** (nur ein Modell), **gerechnet** (Programmlauf).

**Was ich von dir will:** Schau dir die Zahlen und die Beweiswerkzeuge als Ganzes an und sag, welche Muster du siehst, die wir übersehen haben. Du hast freie Hand beim Weg. Drei Fragen als Anhalt, keine Pflicht:

1. **Zahlen.** Welche Gestalt hat R(⟨3,2,m⟩) vermutlich? Wo bricht 5m zuerst? Was ist der Grenzwert L, und warum hängt er (vielleicht) am Körper?
2. **Werkzeuge.** Die Beweise für ⟨3,2,m⟩, ⟨4,2,m⟩ und ⟨n,2,n⟩ benutzen wiederkehrende Bausteine (unten). Gibt es ein gemeinsames Prinzip, aus dem mehrere davon als Spezialfälle folgen, oder eine Größe, die sie alle messen?
3. **Nächster Angriff.** Welche eine Vermutung lohnt am meisten, mit einem Test, der sie schnell widerlegen könnte?

Unterscheide streng zwischen dem, was du herleitest, und dem, was du vermutest. Eine Vermutung ohne Test ist weniger wert als eine kleinere mit Test. Erfinde keine Literatur; wenn du eine Quelle nennst, sag, wie sicher du dir bist.

**Form:** Markdown, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „vermutet“, „übernommen (Dossier)“ oder „offen“. Am Ende höchstens drei konkrete nächste Schritte, je mit Werkzeug (Beweis in Prosa, Rechnung, Lean) und Abbruchregel.

## Dossier

### A. ⟨3,2,m⟩

Vor dem Projekt: 5m ≥ R (Hopcroft–Kerr), untere Schranke von Yang (arXiv:2609.14393v3). R(m)/m konvergiert (Subadditivität).

| Aussage | Körper | Marke |
|---|---|---|
| R(7) = 35, R(8) = 40 | jeder | geprüft |
| R(9) = 45 | jeder (Charakteristik 2 war der schwere Fall) | Lean |
| R(13) = 64, R(14) = 69, R(15) = 74 | mit einem Element außer 0, 1 | geprüft |
| R(16) = 79 | jeder | geprüft |
| 122 ≤ R(25) ≤ 123, 481 ≤ R(99) ≤ 486 | mit einem Element außer 0, 1 | geprüft |
| R(m) ≤ 5m − ⌊m/16⌋ (m ≥ 3) | jeder | geprüft |
| R(m) ≤ 5m − ⌊2m/25⌋ (m ≥ 3) | mit einem Element außer 0, 1 | geprüft |
| 165m ≤ 34·R(m) | jeder | geprüft |
| 1626m ≤ 335·R(m) | 2 ≠ 0 | geprüft |
| 5R ≥ 24m + 7 (m ≥ 12); 24k + 11 ≤ R(5k+2); 24k + 16 ≤ R(5k+3) | jeder | geprüft |
| L existiert; 165/34 ≤ L ≤ 79/16; L ≥ 1626/335 bei 2 ≠ 0; L ≤ 54/11 mit einem Element außer 0, 1 | | geprüft |
| 626m ≤ 129·R(m) | jeder | Lean |
| m = 10, 11, 12: offen, ob 5m − 1 geht; wenige Restprofile übrig (bei m = 10 und 2 ≠ 0 nur eines) | | Prosa |
| m = 17 in Charakteristik 2: 83 ≤ R ≤ 84 | | Prosa |

Zahlen zum Vergleich: 165/34 ≈ 4,853; 1626/335 ≈ 4,854; 54/11 ≈ 4,909; 79/16 ≈ 4,938.

**Obere Seite.** Die Verfahren unter 5m entstehen aus Blöcken („Pappus/G2“): ein Kern aus wenigen Spalten wird mit Kopien verklebt; ein Block mit e gesparten Produkten auf ℓ Spalten gibt die Steigung 5 − e/ℓ. Gefunden: 1 auf 16 (jeder Körper), 2 auf 25 (Körper mit einem Element außer 0, 1). In einer Bauklasse 𝔐 (Blöcke aus Einschränkungen einer festen Matrix) gilt eine Vollrang-Schranke 69/14; darunter braucht man Punkte kleinen Rangs (Prosa). Über F₂ in einer Teilklasse ist 79/16 scharf (Prosa). Flip-Graph-Suchen über GF(2) und GF(3) bei m = 25 bis 30 fanden nichts Kürzeres (gerechnet, 8 Kernstunden).

**Untere Seite.** Die Schranken kommen aus Profil-Ungleichungen über Strukturgrößen eines hypothetischen kurzen Verfahrens (Rangdefekte, Korang von Teilnetzen) und einem linearen Programm über diese Größen. Das LP ist bei 591/122 bzw. 606/125 ausgereizt; eine Familie von Hebeln ist bei 1722/355 gedeckelt; über 165/34 hinaus braucht es neue Ungleichungen (Prosa).

### B. ⟨n,2,m⟩ mit n ≥ 4

| Aussage | Marke |
|---|---|
| Yang: R(⟨n,2,m⟩) ≥ (n+2)m + n − 3 | Literatur |
| Yang + 1: R ≥ (n+2)m + n − 2 für alle 5 ≤ n ≤ m, jeder Körper | Lean |
| R(⟨4,2,4⟩) = 26 | geprüft |
| R(⟨4,2,5⟩) ≥ 32, jeder Körper; Obergrenze 32 bei 2 ≠ 0, 33 in Charakteristik 2 | Prosa, Teile gegengelesen |
| 38 ≤ R(⟨5,2,5⟩) ≤ 40; bei Länge 38 bleiben Profilgruppen T1 bis T3 und V ohne Werkzeug | Prosa |
| Über F_q: Steigung echt über n + 2 für n ≥ 4, ε etwa (n−3)/((n−1)(q² + q)) | gegengelesen |
| Hopcroft–Kerr oben: ⌈(3nm + max(n,m))/2⌉ | Literatur |

Bei n = 4 liegen beide bekannten Punkte (26, 32) genau auf Yang + 1 = 6m + 2. Für m ≥ 6 ist offen, ob Länge 6m + 1 geht.

### C. Wiederkehrende Bausteine der unteren Schranken

- **Normalform (Yang):** Nach Basiswechsel und Auswertung über K(z) wird ein Verfahren zu zwei Auswertungsabbildungen a: X → F^r, b: Y → F^r (r = Länge) mit „starker Normalisierung“: a(x) ⊙ b(y) = 0 nur bei x = 0 oder y = 0.
- **Profil (ρ, l, h, δ):** Ränge der Abbildungen F_x(y) = a(x) ⊙ b(y) mod J, wobei J = a(x₀) ⊙ b(Y). ρ ist der maximale Rang, δ misst, wie weit die Kerne gemeinsam sind. Yangs Gleichung gibt h ≤ l + 3 (bei n = 4, Länge 6m + 1); eine „Sternabschätzung“ gibt 2h ≥ 3ρ + l + 2δ.
- **Gemeinsamer Kern D:** y mit F_x(y) = 0 für alle x. Jedes y ≠ 0 in D gibt eine injektive Abbildung E_y: X → Y mit b(E_y x) = μ_y ⊙ a(x) („Multiplikator“).
- **Rückkehridentität und Quadrikenschluss:** Ableiten nach z und die Brent-Gleichungen zeigen, dass Sym²X → F^r, xx′ ↦ μ_y ⊙ a(x) ⊙ a(x′), injektiv ist, auch in Charakteristik 2.
- **Zweikernbarriere (neu, 14.12.):** Für unabhängige y₀, y₁ in D schneiden sich E_{y₀}(X) und E_{y₁}(X) höchstens in einer Geraden, also spannen sie mindestens 2·dim X − 1 auf. Bei ⟨4,2,5⟩ ersetzt das eine lange Kettenargumentation; bei ⟨4,2,m⟩ schließt es für m ≥ 6 alle Profile mit δ = 0, ρ ≤ 4 aus (Prosa, von Neon gegengelesen: trägt).
- **Profilzählung:** Bei ⟨4,2,m⟩ und Länge 6m + 1 wächst die Zahl der Profile, die kein Werkzeug ausschließt, etwa quadratisch in m (75 bei m = 12), fast alle mit δ ≥ 1.
- **Charakteristik 2:** Wo Beweise durch 2 teilen oder Quadrate brauchen, fallen in Charakteristik 2 Fälle heraus (m = 9 Fall A; die Konstante 1626/335 gilt nur bei 2 ≠ 0). Oben ist es umgekehrt: Die besten Blöcke brauchen ein Element außer 0 und 1, also keinen F₂.
