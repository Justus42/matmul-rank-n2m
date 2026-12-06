Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an GPT 6.2 Astra: A-Familie bei m = 9, 10, 11

Du bekommst drei Dateien aus dem Repository `Justus42/matmul-rank-n2m`:
- `erkundung/char2-allgemein/chatgpt-a-familie-9-11.md`: Hauptgrundlage, die Gleichungsnummern unten beziehen sich darauf.
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`: Herkunft der Profile.
- `erkundung/fable-char2/fable-char2-fallA-antwort.md`: Fables Normalform N1–N6 für A₉.

Gegenstand ist das Profil (v,g,d,e,h*,n,s) = (3,0,0,0,m−8,3,0) bei der kritischen Länge r = 5m − 1, also ein hypothetisches Verfahren für ⟨3,2,m⟩ der Länge 5m − 1. Gesucht ist ein Ausschluss oder ein klar benanntes Hindernis. Die Prosa der Grundlagen ist ungeprüft. Übernimm daraus nichts ungeprüft, was du benutzt.

## Fragen, nach Vorrang

1. **A₉ in Charakteristik 2 (Fall A).** Bei j = 0 und L = 17 wird das Blocksystem aus §3 zu: zehn Frobenius-Kubiken auf zehn Ω-Normalen, 𝓥 der Dimension 17, Y-Blöcke X_P ⊆ 𝓥_P mit eindeutigen T_P, N_P nach (26)/(27) und diagonalisierbarer Begleitmatrix (23). Zeige, dass dieses System keine Lösung hat, oder bestimme das kleinste Teilsystem, das noch lösbar ist.
2. **Starrheit.** Erzwingen die direkte Zerlegung 𝓥 = ⊕ X_P und die Diagonalisierbarkeit der Begleitmatrizen Projektoren oder eine Algebrastruktur (etwa eine kommutative Algebra, erzeugt von T und N), die mit den Ω-Daten (13)/(15) unverträglich ist? Vorbild ist das Starrheitsargument von Yang, Zhao et al. (arXiv 2609.18722) zur Untergrenze für 3×3 über 𝔽₂. Gib an, welche Teilschritte über beliebigen Körpern gelten.
3. **Brücke δ_H.** Für A₁₀ und A₁₁ bei L = 17: Ist der Ergänzungskern 𝓚_pr aus (38) unter T und N invariant (δ_H = 0)? Ein Beweis würde diese Zweige auf A₉ zurückführen. Ein Gegenbeispiel auf Ebene der Operatoren wäre ebenso wertvoll.
4. **A₁₀ bei L = 18, 2 ≠ 0.** Verbot der Blockexistenz (24)/(23) zu den Ω-Daten aus §4.2, zuerst unter der Annahme dim X_P ≤ 2 für alle P.

Kontrolliere bei jeder benutzten Stelle die Hinlänglichkeit in §3.3 und die Restriktion (35)–(39). Melde Fehler dort zuerst.

## Form

- Deutsch, Markdown. Die Datei beginnt mit „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jeder Absatz trägt eine Marke: **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**.
- Verwende die Wörter „bewiesen“ und „gelöst“ nicht.
- Rechnungen, die du nicht ausgeführt hast, kennzeichnest du als nicht ausgeführt.
- Am Ende eine Bilanztabelle: Frage, Ergebnis, Marke, fehlender Schritt.
