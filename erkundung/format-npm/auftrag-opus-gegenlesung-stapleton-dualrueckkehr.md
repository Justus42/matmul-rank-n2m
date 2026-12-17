Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung „Stapleton + 2, Dualrangabfall und Kette“

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht. Du bist Leser, nicht Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15) und dann vollständig:

- `erkundung/format-npm/chatgpt-stapleton-plus-zwei-dualrueckkehr.md`;
- `erkundung/format-npm/chatgpt-stapleton-plus-zwei-kette.md` (Nachtrag zum Rang-5-Fall).

Die Eingänge stehen im Stapleton-+-2-Bericht `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`, vor allem §§1–3 und §5.1: (SN), Restbudget B_*, Gleichheit in Q-out, gewichtete Quadrikeninjektivität, Normalform. Lies sie nach Bedarf und nenne sie im Bericht. Die Eingänge selbst prüfst du nicht. Prüfe nur, ob sie so benutzt werden, wie sie dort stehen.

**Rahmen:** das einzige äußere Restprofil aus §5.1: d = 2t ≥ 6, n = 2t + 1, p = t + 2, a = t + 1, m ≥ n. Erstes Format ⟨7,5,m⟩ (t = 3).

**Ziel:** Tragen die folgenden Schritte? Getrennt je Punkt:

1. **Dualrangprofil** (§2 der ersten Datei): rk T(x) ∈ {j − 1, j} und dim Z = t − 1. Prüfe besonders, ob die Schranke über „keine gemeinsame Nullstelle der B_* übrigen Formen“ auf der projektiven Inzidenz über Z so angewandt werden darf: Dimension der Inzidenz, Segre-Einbettung, Komponenten von Z.
2. **Kanalidentität und Kopplung (K)** (§3): Gilt r(y, (E_x η)_i) = r(x, (E_y η)_i) aus M(y⊗E_x η) = M(x⊗E_y η) mit den Formen in R^a? Folgt daraus die Inklusion (K)? Prüfe dann die Bilddimension über SN und die Schranken t + 1 ≤ e ≤ 2t − 1, einschließlich der Aussage, dass ganz P(L_r) in Z liegt und die Fasern disjunkt sind.
3. **Extremfall und Kette** (§3, Extremfall, und Nachtrag):
   - Gleichheit span E_{L_r}(D_R) = (V_r)^a bei e = 2t − 1 mit Zuwachs eins.
   - Die Wahl von (x, y) mit q_x ≠ 0 an allen erreichten Koordinaten.
   - Der Kettenbeweis: Pro Schritt geht höchstens eine Dimension verloren. Stillstand ergibt einen Eigenvektor, und die Normalform schließt den aus. Daraus folgt die Basis g, zg, …, z^(s−1)g.
   - Die Folgerung von mindestens s + 2 verschiedenen Quotienten, bei ⟨7,5,m⟩ also mindestens 4m − 19.

Kleine Rechnungen zur Kontrolle sind erlaubt, höchstens ein Rechenblock zu 30 Minuten. Ein Beispiel wäre ein Zufallsmodell, das die Ketteneigenschaft bei Zuwachs eins prüft.

**Abbruchregel:** Beim ersten Fehler, der einen der Punkte 1 bis 3 kippt, hörst du auf und beschreibst ihn genau. Keine Reparatur im selben Auftrag.

**Form:**
- Ergebnisdatei `erkundung/format-npm/opus-gegenlesung-stapleton-dualrueckkehr.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, getrennt je Punkt 1 bis 3: trägt, trägt mit Lücke (welche), trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien.
