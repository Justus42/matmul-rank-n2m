Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz zu `gemini-app-konik-rahmen.md`

Ergebnis der Gemini-App (vier Schritte nach `auftrag-gemini-app-konik-rahmen.md`, mit gekürzten Prompts und zwei Zwischenfragen), von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `dcbbc31ea6f54aa9`). Gelesen ganz. Keine Rechnungen.

## Ergebnis

**übernommen (Quelle)** —
1. **Begleitoperator T (§1):** Mit einem unbenutzten Punkt z (gegebenenfalls über einer Erweiterung, bei F₄ über F₁₆) ist die lineare (KR)-Bedingung gleichwertig zur Diagonalisierbarkeit von T = [[0, A], [I, B]] mit Eigenwerten λ_y und W_y ⊂ im Q(λ_y), Q(λ) = λ²I − λB − A. Rahmenunabhängig gilt Q(λ)(−A_tE₁₂B_t) = p_t(λ); A und B sind auf W_z durch den Kern festgelegt.
2. **Paarzerlegung (§2):** Lauter Rang-eins-B_s ⇔ A, B kommutieren und sind simultan diagonalisierbar, X = ⊕ Y_{ik} mit Y_{ik} = ker Q(λ_i) ∩ ker Q(λ_k). Das ist Fables Lemma C in der Sprache von T. Bei drei Punkten kommutieren A und B immer; Geminis frühere Korrektur zum Dreipunktfall ist zurückgenommen. Ab vier Punkten und Rang-zwei-B_s kann [A, B] ≠ 0 sein; dann sehen die Paarsummen nur den kommutativen Anteil.
3. **Direkte Summen (§3):** T erhält die Summanden im Allgemeinen nicht (Beispiel schon mit trivialen Kernen). Immer erhalten bleiben die Mischblöcke null auf W_{z,i}; bei drei Punkten ist K² ⊗ W_{0,i} invariant, ab vier Punkten linear nicht mehr.
4. **Weitere Kandidaten:** Mischungsdefekt δ(E) (Kandidat 1) und Kronecker-Überschuss (Kandidat 3), beide nicht ausgearbeitet.
5. **Fehlende Sätze (§4):** Kontrolle von [A, B] ≠ 0 gegen Rang-zwei-B_s; Ausschluss bei Rang-eins-B_s mit Überlappungen; Entkopplungssatz (T-Form von (LR)); Umgehung über den Fluchtrang.

## Einordnung

**hergeleitet (Prosa)** —
- **Hauptwert:** unabhängige Bestätigung von Fables Lemma C durch ein Modell einer dritten Familie, und eine Sprache für den offenen Fall: Rahmen mit Rang-zwei-B_s sind genau die mit nichtkommutativem (A, B).
- **Vorsicht:** Kandidat 3 enthält Identitäten, die nicht zu Fables Kronecker-Daten für den Kern 24 passen (siehe Chat vom 08.12.2026); nicht übernehmen ohne Prüfung. Mehrere Formeln fehlten in den Zwischenausgaben; die Datei ist vollständiger.

**offen** — Kontrolle des nichtkommutativen Anteils; Entkopplungssatz.
