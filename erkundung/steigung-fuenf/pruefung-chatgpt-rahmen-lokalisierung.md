Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-rahmen-lokalisierung.md`

Bericht von ChatGPT zum Auftrag `auftrag-chatgpt-rahmen-lokalisierung.md`, von Justus übergeben. Abgelegt unverändert (SHA-256 beginnt mit `0eb351f45cb589e8`), Lesestand `544b3ac`. Gelesen ganz. Den kleinen Zeugen in §3 (erste Variante) hat der Chat von Hand nachgerechnet; die Variante mit Einblockkernen nicht.

## Ergebnis

**übernommen (Quelle)** —
1. **Teilfrage 1 schließt nicht; Teilfrage 2 nicht begonnen.**
2. **Was zerfällt:** Auf einer echten direkten Summe zerfallen X, W_y, P_x, Z_y und R_y, also auch alle linearen Spanntests. Zwei lokale Rahmen geben durch Nullauffüllung einen globalen. Die umgekehrte Richtung fehlt.
3. **Wo die Kopplung sitzt:** Ein globaler Rahmen gibt zwei komplementäre Projektoren Q₁, Q₂ in Rahmenkoordinaten (L1). Der Rahmen ist genau dann lokal, wenn Q₁ diagonal ist. Ein Basiswechsel diagonalisiert Q₁, mischt aber Etiketten (x, y); auch eine Minorenauswahl reicht nicht. Ein Term mit β nur in der einen und γ nur in der anderen Gruppe kann kein Rahmenelement sein. Eine Ersparnis könnte nur aus dem mehrfach nutzbaren Diagonalanteil eines gemischten Paars kommen.
4. **Kleinster Projektionsfehler (§3):** Schon bei zwei Gruppen der Breite eins (leere Kerne, |K| ≥ 3, auch über F₄) gibt es einen vollständigen globalen Rahmen. Nach Projektion verliert er (KR) und (iii), und die lokalen Rangkosten der vier gemischten Paare sind sechs statt vier. Das ist **kein** Gegenbeispiel zur Lokalisierung selbst: Lokale Rahmen existieren dort. Dasselbe gilt für eine Variante mit nichtleeren Einblockkernen (m, ℓ) = (2, 1).
5. **Genau fehlender Satz (LR):** Aus einer Zerlegung Σ M_xy = I_V mit M_xy ∈ P_x ⊗ R_y und Rangsumme n₁ + n₂ folgen lokale Zerlegungen mit derselben Rangsumme, gegebenenfalls mit anderen Etiketten. (LR) ist gleichwertig zur gesuchten Lokalisierung. Für endliches K ist das lokale System (L4) explizit aufgeschrieben.

## Einordnung

**hergeleitet (Prosa)** —
- **Nachgerechnet:** λ(p) = μ(q) = 1, λ(q) = μ(p) = 0. Die vier Paare der Tabelle sind biorthogonal, ihre Spalten spannen H ⊗ (Ku ⊕ Kv) auf. Der Zeuge stimmt.
- **(LR) ist eine Rangadditivität für eine besondere Familie von Räumen.** Das ist dieselbe Art Frage wie Strassens Direktsummen-Vermutung, die allgemein falsch ist. Ein Beweis müsste die Herkunft von P_x und R_y aus den exakten Blockgleichungen benutzen, und dafür hat ChatGPT keinen Ansatzpunkt gefunden. Ein weiterer Prosa-Auftrag direkt auf (LR) hätte nach Einschätzung des Chats wenig Aussicht.
- **Stand des Strangs Steigung 5 über K₀:** Zwei Wände stehen. Der F₄-Kern ist nicht entscheidbar ohne Struktur, und die Struktur (Lokalisierung) ist nicht herleitbar ohne neue Idee. Beide hängen an derselben Frage: Was erzwingt die Biorthogonalität des Rang-eins-Teils jenseits der Summenräume?

**offen** — (LR); Rahmen auf dem Kern m = 24 über F₄; K₀.
