Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zu A₁₀ bei 2 ≠ 0

Gegenstand: `chatgpt-a10-ungerade.md` (ChatGPT, Auftrag `auftrag-chatgpt-a10-ungerade.md`). Vom Begleitchat abgelegt.

**übernommen (Quelle)** — Kernaussagen von ChatGPT:

1. **Neue Kernidentität (4):** S⁽¹⁾ = {f ∈ S : a₁f, a₂f ∈ S} = J, in einer gemeinsamen generischen Karte.
2. **Paar-Rang (9):** u_Ω = 9 − dim D, also u_Ω ∈ {8, 9}, als Gleichheit.
3. **Spektralbudget (13), (14), (15):** Σδ_β = 20 − u_Ω, m_β ≥ 3δ_β, Σε_β = 3u_Ω − 22. Damit ist Fables Kandidat K3 für A₁₀ hergeleitet.
4. **Weitere Filter:** δ_β ≤ m_β − max_G m_{β,G}, 2δ_β + ε_β ≤ 9 und der Geradenträgertest (19)/(20).
5. **Satz A** aus der A₉-Arbeit überträgt sich nicht.
6. **Satz B** gilt nur unter einer zusätzlichen Rahmenrelation.
7. **Kein Ausschluss:** Es bleiben die Zweige (u_Ω, dim D) = (8, 1) und (9, 0).

ChatGPT gibt außerdem ein exaktes Chartproblem mit höchstens etwa 215 Parametern an. Die Spektralgleichung f(C_P) = 0 ersetzt dort die einzelnen Y-Summanden. Für das Problem gibt es einen Rechenplan über eine Gröbnerbasis über ℚ und den Transfer der Zertifikate auf jede Charakteristik ≠ 2 über ihre Ausnahmeprimzahlen.

**hergeleitet (Prosa)** — Nachrechnung durch den Chat:
- **Skript im Anhang:** lief hier fehlerfrei, die Ausgabe ist zeichengleich.
  - Beide GF(7)-Datensätze aus der Familienarbeit haben Paar-Rang 11, liegen also außerhalb von u_Ω ≤ 9.
  - Die Zählung der Zahlenprofile ergibt 341 bzw. 2733.
- **Von Hand nachgerechnet:**
  - π₀M(x,y)(xv − yẑ) = 0 aus (7);
  - die Zählung Σε_β = 3u_Ω − 22 aus |Y| = 38, Σδ_β = 20 − u_Ω und m_β = 3δ_β + ε_β.

**offen** — Nicht gelesen sind die neuen Eingänge, die ChatGPT selbst als erste Gegenleseziele nennt:
- (4), mit der Wahl von X₀ und den gemischten Graden;
- (6) bis (9), mit dem Annihilator von S⁽¹⁾;
- die Vorzeichen und die doppelte Schranke in (12), (13).

Eine Gegenlesung durch eine andere Modellfamilie steht aus.

Das Chartproblem ist groß. Nach ChatGPTs eigener Einschätzung ist ohne weitere Reduktion kein praktisch absehbarer Lauf zu erwarten. Ein Pilotlauf auf einem kleinen Chart wäre der nächste sinnvolle Rechenschritt.
