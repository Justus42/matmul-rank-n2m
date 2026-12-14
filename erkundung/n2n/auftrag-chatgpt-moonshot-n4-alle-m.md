Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Moonshot): Yang + 1 für ⟨4,2,m⟩ für alle m ≥ 10

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand f1bb8151edb5ccd674f28af5d4727bdbc32d84b6. Lies `erkundung/n2n/chatgpt-n4-beweisfassung.md` (deine Fassung für m = 6 bis 9, vollständig) und `erkundung/n2n/chatgpt-n4-fastgleichheit.md` (§7, die Anwendung von H-Kern und (Qshort) für großes m).

**Ziel (nur eins, Beweis):** R_K(⟨4,2,m⟩) ≥ 6m + 2 für alle m ≥ 10 über jedem Körper. Zusammen mit m = 4 bis 9 wäre Yangs Satz 2 bei n = 4 nirgends scharf.

**Lage:** Bei Länge 6m + 1 gilt δ ≤ 1, und für m ≥ 8 entweder s = dim D ≤ 1 oder 2 ≤ s ≤ m − 7. Ab m = 10 lassen die Zählfakten s ≤ 1 nicht mehr zu. Es bleiben wenige Zahlenprofile (Rechnung des Begleitchats, nur mit gegengelesenen Ausschlüssen): m = 10: (ρ, l, h, δ) = (5, 11, 14, 1) mit dim U = m − s = 7; m = 11: 2; m = 12: 4; m = 13: 7; m = 14: 9; alle mit δ = 1 oder vereinzelt δ = 0, ρ ≥ 6, und dim U ∈ {7, 8, 9, …}. Die Werkzeuge der Beweisfassung hängen an dim U nur über die Kodimension des Rückkehrspanns: Für dim U = k gilt dim U_* ≥ 5, also 2q ≤ 3t + (k − 5); dazu (S_t), (MP) mit gemischtem Koeffizienten, t ≤ ρ, (Tline), (SI), H-Kern s − d ≤ 3k − h und (Qshort).

**Was ich suche:** ein Argument, das für alle m gleichmäßig trägt, nicht eine Fallliste je m. Den Weg wählst du.

**Teilfragen (höchstens zwei):**

1. **Gleichmäßiger Ausschluss.** Beweise den Ausschluss aller verbleibenden Profile für m ≥ 10, etwa durch Induktion über k = dim U, durch eine Verschärfung von (P_s) unter Zuhilfenahme von (R) und W, oder auf anderem Weg. Ein gleichmäßiger Ausschluss nur des Zweigs δ = 0 oder nur von dim U = 7 ist ein brauchbares Teilergebnis.
2. **Nur wenn Teilfrage 1 nicht schließt:** Beschreibe die verbleibenden Familien als Funktion von m (welche (ρ, δ, k) überleben jede bekannte Ungleichung?) und nenne für die kleinste Familie die Normalform eines hypothetischen Verfahrens.

**Abbruchregel:** Liefert Teilfrage 1 nach dem ersten tragfähigen Ansatz nichts Gleichmäßiges, gib den Zwischenstand mit der genau benannten offenen Stelle ab und geh zu Teilfrage 2. Keine Rechnersuche, kein Lean, keine Arbeit an m ≤ 9 oder an n ≠ 4.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit. Keine Kontaktaufnahme, keine Einreichung.
