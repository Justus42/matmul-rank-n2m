Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Hesse-Superatom für ⟨3,2,m⟩

Vorgesehen für Opus; wenn Justus es so entscheidet, Fable. Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 10, 11, 15) und `versuche/`, dann:

- `erkundung/fable-musteranalyse.md` §1 (Graph-Buchführung: Atome, Umleitungen, Steigung 5 − 1/(14 − d̄))
- `erkundung/fable-grundfragen.md` §§2.4 und 4 (Kernbuchführung, Signatur der bekannten Bausteine, Schwellen 44/9 und 39/8)
- `erkundung/steigung-fuenf/claudecode-hesse-pruefstein.md` und die Lesenotiz `erkundung/steigung-fuenf/pruefung-claudecode-hesse-pruefstein.md` (frühere lokale Prüfung der Hesse-Pakete)
- die Verfahren unter `erkundung/steigung-fuenf/pappus/` und `erkundung/grundfragen-programme/kernel_ledger.py`

**Ziel:** Gibt es einen Baustein aus der Hesse-Konfiguration 9₄12₃ (vier Geraden je Punkt; über Körpern mit dritten Einheitswurzeln, etwa F₄, F₇, F₁₃), der mehr als eine Umleitung je Farbe trägt, also d̄ > 3, und damit eine Steigung unter 54/11? Oder scheitert er an einer benennbaren Stelle, etwa der Geradenkomponenten-Schnittschranke (GKS)?

Den Weg wählst du. Ein Kandidat muss nach Fables Buchführung dieselbe Signatur zeigen wie die bekannten Bausteine (λ = υ = 0, s = 3σ, freie Rückkehr); prüfe jedes Zwischenergebnis mit `kernel_ledger.py` und mit den Brent-Gleichungen.

**Abbruchregel:** Höchstens drei Rechenblöcke zu je 30 Minuten. Ein gefundenes Verfahren unter 54/11 · m wird gemeldet und als JSON abgelegt, sonst nichts daran ändern. Ein Hindernis wird genau benannt und zusätzlich unter `versuche/` abgelegt. Ein Nichtfund ist kein Beweis.

**Form:** `erkundung/steigung-fuenf/claudecode-hesse-superatom.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst. Programme unter `erkundung/steigung-fuenf/hesse-superatom/`, Funde als JSON im Schema von `erkundung/steigung-fuenf/pappus/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
