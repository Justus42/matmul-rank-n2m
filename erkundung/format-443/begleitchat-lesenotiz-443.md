Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: ⟨4,4,3⟩ (15.12.2026)

**Gegenstand:** `chatgpt-moonshot-443.md` (R ≥ 31) und `chatgpt-moonshot-443-ii.md` (R ≥ 32), beide ChatGPT, von Justus außerhalb der Auftragsreihe gestartet, nur Prosa, nicht gegengelesen.

**Neuheit — Befund des Begleitchats:** R_K(⟨3,4,4⟩) ≥ 32 **über jedem Körper ist bereits bekannt**: Peng und Wu, „All-field lower bounds for three small matrix multiplication tensors“, Theorem `th:main` (Repo zxcipo753/all-field-matmul-lower-bounds, Release v1.0.0, 9.12.2026, CC BY 4.0): R(⟨3,3,4⟩) ≥ 26, R(⟨3,4,4⟩) ≥ 32, R(⟨4,4,4⟩) ≥ 37, jeweils für jeden Körper. Der Begleitchat hat die Satzaussage in der TeX-Quelle gelesen. Peng–Wu benutzen dabei R(⟨4,2,4⟩) = 26 aus diesem Projekt (zitiert als Jeserigk). Unsere eigene Literaturwache (`erkundung/literatur/chatgpt-literaturwache-satz-f.md`, Tabelle) führt den Satz ebenfalls. Beide 443-Berichte nennen als allgemeine Untergrenze nur Bläsers 28 und über 𝔽₂ Wu–Pengs 32 und übersehen diesen Satz.

**Einordnung:** Trägt der Beweis, ist er ein unabhängiger zweiter Beweis eines bekannten Werts, mit eigenen Mitteln: Zwei-Schnitt-Dualraum (DS3) mit Faktor 2, Flachlegung 48, Kegelschnitt-Lemma (Hopf), Schur-Koeffizient C A B = 0. Eine neue Schranke wäre erst R ≥ 33 über jedem Körper. Die bekannte Obergrenze über ℂ ist 38 (Smirnov).

**Methodisch interessant** für die Hauptstränge:
- (DS3) Bei innerer Dimension p ≥ 2 liefern die p − 1 Gegenrichtungen eine Ungleichung (p − 1)·dim(A D_V) ≤ dim P. Die Dualspaltbilanz von ⟨4,2,m⟩ wird damit auf größere innere Dimension übertragen.
- Der dritte Schur-Koeffizient C_f A_f B_f = 0 im Matrixbüschel. Er ist charakteristikfrei und für Restprofile mit δ = 1 brauchbar.
- Die Flachlegung Σ rk β_t ≥ 48 zählt die Ränge der Koeffizientenmatrizen.

**Vom Begleitchat nachgerechnet:** nur die Arithmetik in Moonshot II §6, also die Tabelle für l = 3, …, 7 aus (RB), (Rest2) und (Grow2). Die Herleitungen sind nicht geprüft.

**Vorschlag:** Keine Gegenlesung, solange der Wert bekannt ist. Ein Angriff auf Länge 32, also R ≥ 33, wäre neu. ChatGPT nennt in Moonshot II §8 Punkt 6 schon, was dafür neu zu buchen wäre. Ob sich das lohnt, entscheidet Justus.
