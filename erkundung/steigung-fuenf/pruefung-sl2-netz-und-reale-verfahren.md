Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: sl₂-Netz (ChatGPT) und Defektmessung an echten Verfahren (Codex, PR #962)

Lesenotiz des Begleitchats, 11.12.2026, keine Prüfung nach Abschnitt 5. Gelesen:

- `chatgpt-sl2-netz.md`, ganz;
- der Codex-Bericht `claudecode-reale-verfahren.md` aus PR #962 (Zweig `codex/defektmessung-reale-verfahren`, Kopf `15c9b02`).

Eigene Nachrechnung: `begleitchat-zeuge-w1.py`.

## 1. Kurzurteil

- **Echte kurze Verfahren mit Δ > 0 gibt es.**
  - Für ⟨3,2,3⟩ über F₂ hat Codex bei r = 15 vier verschiedene Verfahren mit Δ_A = Δ_B = 1 gefunden. Jedes hat elf Terme vom Typ (1,1) und vier vom Typ (2,2).
  - Für ⟨3,2,4⟩ hatten alle 441 Funde Δ = 0.
- **Damit ist das Ziel a = 1 aus M3 an echten Daten verfehlt.** An den Zeugen gilt ε₁ = 1 und h = 0, was a ≥ 2 erzwingt. Den Kronecker-Umweg (Lesenotiz `pruefung-m2-m3-gemini.md` §9) trägt das nicht.
- **Der ⟨4,2,5⟩-Brecher von AlphaEvolve arbeitet im exakten Split:** Δ_A = Δ_B = 0 bei ℓ = 8 > 7,5. Ein Beweis gegen Mauer 1 muss also etwas benutzen, das für n = 3 gilt und für n = 4 nicht.
- **ChatGPT (SN):** Im beidseitig exakten Split gibt es eine exakte Rangformel für das ganze Netz. Ein abstrakter Zeuge zeigt aber, dass die linearen Netzbedingungen allein bei 44/9 stehen bleiben. Der AlphaEvolve-Befund bestätigt das an einem echten Verfahren.

## 2. Codex-Messung

**gerechnet (Programm), eigene Nachrechnung:** Zeuge W1 besteht über F₂ alle Brent-Gleichungen, mit 11 Termen (1,1), 4 Termen (2,2) und Δ_A = Δ_B = 1.

**übernommen (Quelle), Codex:**

- **Fables Defektbilanz (Z)** Δ_A = 2ρ_C + δ_Y + γ gilt an allen gemessenen Verfahren mit Δ > 0:
  - W1–W3: 1 = 0 + 0 + 1;
  - R1: 7 = 0 + 2 + 5;
  - R2: 4 = 0 + 1 + 3.
- **ρ_q ≤ ρ_C** gilt ebenfalls an allen.
- An W1–W3:
  - ε₁ = 1;
  - das gestörte Büschel hat vollen Rang (h = 0, keine kurzen Minimalindizes);
  - ℓ − m = 1.
- **AlphaEvolve ⟨4,2,5⟩, r = 32** (CC BY 4.0): Δ_A = Δ_B = 0, n₂₂ = 8. Die Vergleichskonstruktion mit r = 33 hat n₂₂ = 7.
- **⟨6,2,6⟩, r = 56** (Kauers–Moosbauer, Zertifikat unter MIT): Δ_A = 1, Δ_B = 0.

**hergeleitet (Prosa):**

- **Folge für den Verlust a:** Fables (M6)_Δ lautet h ≥ 2(ℓ − m) + η_Δ − aΔ. An W1 heißt das 0 ≥ 2 + η_Δ − a, also a ≥ 2.
- **Das gilt auch linear in m:** Direkte Summen entlang m (die B-Spalten nebeneinander) ergeben Verfahren für ⟨3,2,3k⟩ mit r = 15k, Δ = k und ℓ − m = k. Ist h additiv, wie bei blockdiagonalen Büscheln zu erwarten, bleibt a ≥ 2. Nicht ausgerechnet.
- **Folge für den Kronecker-Umweg:** Die Zeile lautet x ≥ 3η + (5 − 3a)Δ − (2h₀ + h₁). Mit a ≥ 2 wird der Koeffizient von Δ negativ, die Zeile ist also wertlos.
  - Gemeint ist der Umweg in der Form von §9, also gestützt auf Fables (M6)_Δ.
  - Eine schärfere untere Schranke für h als (M6)_Δ würde ihn wieder öffnen. Sie müsste aber an W1 mit h = 0 bestehen.
- **Folge für Mauer 1:**
  - Der ⟨4,2,5⟩-Brecher erfüllt alle Aussagen, die n nicht benutzen: Split-Bilanz, Kreuzoperator, sl₂-Netz, Sekantenzerlegung. Er überschreitet trotzdem das ⟨4,2,m⟩-Gegenstück von ℓ ≤ m bei Δ = 0.
  - Jedes Argument für ℓ ≤ m im exakten Split muss deshalb eine n = 3-spezifische Zutat haben, etwa drei Multiplikatoren oder die Dimension 3 der A-Zeilen.
  - Das ist der schärfste neue Filter für künftige Beweisideen.

## 3. ChatGPT: exakte Sekantenformel (SN)

**nachgesehen:**

- **Beweisgang von §2.1:** Blockorthogonalität aus den beiden Split-Dualitäten (3), Zerlegung X = ⊕X_e mit je 2d_e Spalten je Sekante, Faktorisierung der Ω-Spalten über l_e(M) aus (4), daraus die Bildidentität (5). Ich habe keinen Fehler gefunden. Der entscheidende Schritt (4) benutzt beide Split-Inversen, was zur Voraussetzung Δ_A = Δ_B = 0 passt.
- **Abgleich mit den HK-Zahlen:** Die Stückdimensionen summieren sich zu c = 3m − ℓ (6, 8, 10, 12, 14, 16). Die Konik-Rangabfälle an den Dreieckspunkten sind Summen zweier d_e, etwa bei HK5 3 + 3 = 6 und 3 + 4 = 7. Das passt zur Rohausgabe.
- **Der abstrakte Zeuge (§2.3) bei r/m = 44/9:** Die Identität (6) habe ich nachgerechnet. Auf X ergibt sich (f_e + f′_e)·I = tr M·I, und der q-Anteil hebt sich auf. Der Zeuge ist ausdrücklich kein Verfahren, weil die äußere Tensorfaktorisierung fehlt.
- **Neu gegenüber meiner Lesenotiz §5:** Die Kappe k× ≤ g_A gilt nur generisch, nicht punktweise. Das stand dort richtig als „generisches H“.

## 4. Empfehlung

- **Den Fable-Auftrag zum Kronecker-Umweg nicht schicken.** Die Daten widerlegen seine Voraussetzung a < 5/3.
- **Neue Richtung für Mauer 1:** ein Vergleich von HK (n = 3) mit dem AlphaEvolve-Brecher (n = 4) im exakten Split, an Sekantenstücken, Paarzerlegung und Ω-Faktorisierung W_e.
  - Leitfrage: Welche Aussage über die Ω-Spalten gilt für n = 3 und ist am ⟨4,2,5⟩-Verfahren verletzt?
  - Die Daten liegen jetzt im Repo, sobald #962 gemergt ist.
- **Die Zeugen W1–W3** sind Pflichtprüfsteine für jede künftige Aussage bei Δ > 0.
