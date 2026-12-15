Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Stapleton, Zenodo 24732045 (⟨3,3,m⟩ und ⟨n,l,m⟩)

Gelesen am 15.12.2026. Justus hat vier Dateien übergeben: das Papier `matmul_universal_lb.pdf` (4 Seiten, 01.12.2026, M. Drake Stapleton) sowie `StrongNorm.lean`, `SkewAug.lean` und `MasterBound.lean`. Die Dateien liegen **nicht** im Repo. Sie sind unvollständig, und `.lean`-Dateien ohne `module` in der ersten Zeile würden die Palomar-Regel des Workflows verletzen. Lizenz laut Eintragsseite: CC-BY-4.0.

## Behauptungen

- Satz A: R_K(⟨3,3,m⟩) ≥ 6m + 1 für jedes m ≥ 1 und jeden Körper K.
- Satz B: R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2 für n ≥ 4, l ≥ 3 und n − 1 ≤ (l−1)m, über jedem Körper.
- Laut Papier ist alles in Lean 4.36.0 mit Mathlib geprüft (29 Sätze, ohne `sorry`, nur Standardaxiome).
- Neu gegenüber dem Stand vom 01.12. sind laut Papier nur +1 oder +2 auf 27 Formate bis 7 (⟨3,3,m⟩ erst ab m = 6).
- Als frühere Schranken zitiert das Papier unter anderem unsere Palomar-Einträge B-034, B-035 und B-036.

## Was der Begleitchat geprüft hat

**hergeleitet (Lesung).** Aufbau des Beweises, nach den Lean-Dateien nachvollzogen:

1. **Übergang zum algebraischen Abschluss und Normierung** (`StrongNorm.lean`). Nach einem Basiswechsel werden die Vektoren f_i(v) = D(e_{i,0})β(v) für jedes v ≠ 0 linear unabhängig, wie unsere (SN). Daraus folgt Lemma 8: dim Σ f_i(S) ≥ dim S + n − 1 für jeden Unterraum S ≠ 0. Der Rang über K ist mindestens der Rang über dem Abschluss, also ist der Übergang zulässig.
2. **Hauptungleichung** (`MasterBound.lean`). Die Abbildung Φ auf U^{n−1} × Alt(U)^{l−1} hat den Kern {0} × (ker h)^{l−1}. Grund: Diagonaloperatoren kommutieren, die alternierende Doppelsumme verschwindet, D(e_{0,0}) ist injektiv, und die Ausgabeabbildung liest die Zeilen ab. Die Dimensionsbilanz mit dim K_mod = r − (n+l−1)m gibt (l−1)(n−1)(n+l)m + (l−1)·rk H ≤ (l−1)(n−1)r + rk L. Die Buchführung habe ich nachgerechnet.
3. **Alternierende Lemmata** (`SkewAug.lean`), ohne Division durch 2. Lemma 11 ist 2·rk H ≥ (d−1)·rk L, über eine injektive Verklebung zweier alternierender Matrizen. Lemma 13 ist 2·rk H ≥ d·ρ + (d−2)·rk L, über einen Basiswechsel γ ↦ erste Zeile und einen Quotienten nach im F_γ.
4. **Lemma 12 für n = 3** (`n3_nullity_le_one`). Ist 2·rk H ≤ rk L + 1, so gilt (l−1)m ≤ rk H + 1. Der innere Rückkehrkern wird mit Lemma 8 klein gehalten: Alle f_i bilden ihn in f_0(D) ab, also gilt dim D ≥ dim D₁ + 2. Das Argument ist **charakteristikfrei**.

**hergeleitet (Rechnung).** Die Schlussidentitäten (Satz A, Fälle 1 und 2; Satz B, Identität (9)) habe ich exakt an 2000 Zufallspunkten ausgewertet. Sie gelten. Für Satz A Fall 2 gilt sogar r ≥ (33m − 2)/5. Gegen bekannte Obergrenzen gibt es keinen Widerspruch: ⟨3,3,3⟩ 19 ≤ 23, ⟨3,3,6⟩ 37 ≤ 40, ⟨4,3,2⟩ 16 ≤ 20.

**offen.**
- Nicht gebaut: Hier gibt es kein Lean, und `Defs.lean` und `Main.lean` fehlen. Damit sind die Definitionen von `BilinearAlgo`, `RankLE`, `rankLE_algClosure`, `exists_nonzero_alpha` und `changeBasis` ungesehen, und dort kann eine Aussage leer werden. Immerhin passt die Gültigkeitsbedingung, die `outMap_diagA_betaVec` benutzt (A·B = Σ α_t(A)β_t(B)C_t), zur gewöhnlichen Definition.
- Lemma 13 und die Injektivität von Φ habe ich in Lean gelesen, aber nicht Zeile für Zeile geprüft.
- Kapsel, Hashes und die „OM-2“-Rechnungen sind nicht prüfbar und für die Mathematik ohne Belang.

**Urteil des Begleitchats:** Keinen Fehler gefunden. Der Beweis ist eine saubere mehrzeilige Verallgemeinerung von Yangs Schiefaugmentierung. Er ist plausibel, aber nicht gebaut und nicht gegengelesen.

## Bedeutung für das Projekt

**hergeleitet.**

1. **⟨n,2,m⟩ ist nicht berührt.** Der letzte Schritt von Satz B braucht l − 1 ≥ 2. Erst dann folgt aus (l−1)·X ≥ −1 mit ganzzahligem X schon X ≥ 0. Bei l = 2 liefert die Identität (9) nur Yangs (n+2)m + n − 3. Vertauschungen helfen auch nicht: ⟨m,n,2⟩ gibt mit Satz B höchstens 3m + 2n − 2. Unser Yang + 1 für ⟨n,2,m⟩ ist also weder vorweggenommen noch impliziert, wie schon `lit/WACHE.md` Z. 1457 festhält. Das Papier nennt am 01.12. Yangs (n+2)m + n − 3 als Stand für ⟨n,2,m⟩.
2. **Kleinste Dimension 3** (`erkundung/fable-innere-dimension-drei.md`). Satz A ist die Zahl aus Fables §2.5. Stapletons Lemma 12 läuft über Lemma 8 und ist charakteristikfrei. Fables Einschränkung „Charakteristik 0 oder groß“ für e ≥ 1 bei n = 3 ist damit vermutlich unnötig. Eine Ungleichung wie Fables (H) oder den Zeilendefekt σ_R gibt es im Papier nicht.
3. **Wo eine Steigung über 6 für ⟨3,3,m⟩ hängen müsste.** Die Hauptungleichung allein gibt 4r ≥ 24m + (2·rk H − rk L). Fall 2 (2·rk H ≤ rk L + 1) führt schon auf etwa 6,6m. Eine Steigung über 6 braucht also eine Schranke 2·rk H − rk L ≥ c·m mit c > 0, oder das Gegenteil liefert ein Modell. Das ist die Stelle, an der Fables (H) ansetzen müsste. Ob (H) sich in diese Größen übersetzt, ist **offen**.
4. **Literatur und Zitate.** Das Papier zitiert drei unserer Palomar-Einträge. Für spätere Meldungen ist das ein Beleg, dass die Einträge gelesen werden.

## Vorschlag

- Kein eigener Auftrag. Wer die Schranke für ⟨3,3,m⟩ braucht, kann die vollständigen Dateien von Zenodo in einer eigenen Claude-Code-Sitzung bauen, außerhalb des Repos.
- Die Opus-Gegenlesung zu kleinster Dimension 3 soll diese Notiz mitlesen: Lemma 12 über Lemma 8, charakteristikfrei.
