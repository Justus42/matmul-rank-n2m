Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Opus-Gegenlesung der Diagonalkern-Zeile

Gegenstand: `opus-gegenlesung-diagonalkern.md` (Opus in Claude Code, Auftrag `auftrag-opus-gegenlesung-diagonalkern.md`, Pull Request #673, SHA-256 der Datei beginnt mit `9a264945925b827f`).

**übernommen (Quelle)** — Urteil von Opus:
- Keine Lücke, die DK, DK-a oder DK-b bricht.
- Die Kontrollpunkte 2 und 4 bis 9 tragen, darunter der konstante fehlerfreie Eingaberaum (§3.2), der Hasse-Lift (§3.3), DK2, DK4 und DK5.
- Die Kontrollpunkte 1 (y = 0) und 3 (Rang drei auf ker w) tragen nur mit Korrektur:
  - Das zweite Argument in DK §1 ist lückenhaft. Beim Anwenden von π auf die Relation fehlt der Term ℓ·π(h).
  - Ersatz: K35a über F (h, a₁h, a₂h linear unabhängig für 0 ≠ h ∈ H) zusammen mit einem Trägerargument. Dieses verlegt eine Relation über einer Erweiterung zurück nach F.
  - Für §3.1 genügt die Erweiterung F^{1/2}, der algebraische Abschluss ist nicht nötig.
- **Unterschied zu `claudecode-606-char2.md` §2.2:** Dort ist die Zeugenkomponente e₀|_Ω nicht ausgewertet. Der dortige Koszul-Anteil überschätzt also, die Schranke bleibt als obere Schranke richtig.
- **Ausdrücklich übernommen und nicht geprüft:**
  - K35a über F;
  - T-17′;
  - DK3;
  - die Rahmenlemmata.
- Opus hat drei Identitäten zusätzlich mit SymPy kontrolliert.

**hergeleitet (Prosa)** — Einordnung des Chats:
- **Stand der Zeile:** DK übersteht die erste unabhängige Gegenlesung. Damit gilt die Prosa-Steigung 1347/278 über jedem Körper mit genau benannten Eingängen.
- **K35a als neuer Eingang:**
  - K35a kommt im Repo als Lean-Baustein vor („PR 402 K35a“ in `steigung-150-31/lean/bauplan-k52-m9.md`). Status und Reichweite über F sind dort nachzusehen.
  - Ob das Trägerargument von Opus trägt, ist nicht gegengelesen.
- **Status:** Für einen Status nach Abschnitt 5 fehlen Prüfer, Fremdmodell und Lean. Nichts davon ist hier angestoßen.

**offen** — Die Gegenlesung umfasst nicht:
- DK §§6–9;
- das LP;
- die Nebenschranke max(0, dim E′ − 2).
