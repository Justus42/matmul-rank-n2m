# Einordnung des Literaturberichts von Gemini

Außerhalb der Stufen, ungeprüft, kein Status. Geschrieben vom Begleitchat (Claude, außerhalb des Projekts) am 02.12.2026.

`gemini-deep-research.pdf`: Bericht von Gemini Deep Research (Gemini-App) auf eine Frage des Chats nach Literatur zum Gleichheitsfall der Abflachung und zur Aussage „Bᵤ Cₜ Aᵤ = δₜᵤ·I₂ ⇒ l ≤ m". Gemini nennt je Quelle, ob es den Volltext oder nur Zusammenfassungen gelesen hat.

## Vom Chat nachgesehen

- Tomar, arXiv:2610.11823, Abschnitt 4.2 (Abruf der Abstract-Seite mit Zusammenfassung des Volltexts): Gram-Matrix Γ = Yᵀ P⁻¹ X, idempotent vom Rang 27, Komplement vom Rang Δ = Σ rk aₜ − 27; daraus aₜ Bₛ Cₜ aₛ = δₜₛ aₜ + lₜ mₛᵀ mit einer Korrektur vom Rang höchstens Δ. Für Δ = 0 das Sättigungslemma von Yang u. a. (arXiv:2609.18722, Prop. 5.3). Keine allgemeine Schranke für die Zahl der Rang-zwei-Faktoren.
- Damit sind die Blockorthogonalität (`../antwort.md`) und der Abflachungsdefekt aus `../../defektklassifikation/brent-kopplung/chatgpt-antwort-2.md` bekanntes Werkzeug, für ⟨3,3,3⟩ ausgearbeitet.
- Geminis Familie mit Grenzwert bei m = 2, l = 2 (Bericht, S. 13) nachgerechnet: Die Eigenblöcke sind exakt I₂, die fremden Blöcke O(ε). Folge: Bedingungen, die unter Grenzwerten abgeschlossen sind, können l ≤ m nicht beweisen.
- Umformulierung über sl₂ (S. 10 f.) nachgerechnet: Die Cₜ existieren genau dann, wenn die M_u = A_u E₁₁ B_u modulo W₀ = Σ_u A_u·sl₂·B_u linear unabhängig sind; also l ≤ 3m − dim W₀. Aus dim W₀ ≥ 2l folgte l ≤ m.

## Nicht nachgesehen

Alle übrigen Literaturangaben (Seiten, Sätze, Lesestatus), Geminis Rechnung zu m = 4 über 𝔽₂, die numerischen Läufe, die ganzzahligen Beispiele für l = m. Keine eigene Literaturprüfung.

## Stand nach dem Bericht

- Die Aussage l ≤ m für Rang-zwei-Blöcke bei 3×2 fand Gemini in der Literatur nicht. Prosabeweise im Projekt für m ≤ 5 (`../antwort.md`, `../m5/beweis.md`), ungeprüft.
- Fürs Ziel nötig wäre die Fassung mit Defekt: Korrektur vom Rang Δ ⇒ l ≤ m + Δ. Daraus folgte r = 6m + Δ − l ≥ 5m.
