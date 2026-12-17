Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): „Plus zwei überall“ – Lücken vermessen und die kleinste schließen

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht. Du bist Autor. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 11, 15) und `versuche/`, soweit es ⟨n,p,m⟩ mit p ≥ 3 betrifft.

**Ziel der Linie:** eine einheitliche Aussage

> (n + p)m + n ≤ R_K(⟨n,p,m⟩) für jeden Körper K, alle 4 ≤ n ≤ m und p ≥ 3,

ohne eine Schwelle m₀. Das ist um eins stärker als Satz 2 von B-044, der (n+p)m + n − 1 gibt.

**Bestand, nur Prosa, gegengelesen wie vermerkt:**
- `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`, die Teilfamilie (Opus #1307);
- `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1: (KD) für ⌊(n−1)/2⌋ + 2 ≤ p ≤ n, m ≥ n ≥ 5; (K-DG) ab m₀(n,p); ⟨4,4,5⟩ ≥ 44. Gegengelesen von Opus (#1370) und Sol (#1385, mit Reparatur);
- `erkundung/format-npm/sol-drittlesung-stapleton-plus-zwei.md` mit den Reparaturen;
- Literatur aus `lit/WACHE.md` (Eintrag 17.12.): Peng–Wu, Bläser, Landsberg, Wu–Peng.

**Schritt 1, Lückenkarte:** Bestimme genau, welche (n, p, m) mit 4 ≤ n ≤ m und p ≥ 3 noch nicht von einer der folgenden Quellen gedeckt sind:
- vom Bestand oben;
- von einer Literaturschranke, die gleich (n+p)m + n oder stärker ist, über jedem Körper, mit Quelle.

Gib die Lücken als Liste von Bereichen an, zum Beispiel n = 4 mit p ≥ 3, oder p = 3 mit n ∈ {5, 6}, oder m < m₀(n,p) mit der Formel. Prüfe die Grenzen mit einem kleinen Skript über alle Formate bis zu einer Größe deiner Wahl.

Halte für jeden gedeckten Bereich auch fest, ob (n+p)m + n dort neu ist oder ob die Literatur schon gleich viel oder mehr gibt. Daraus entsteht die Neuheitskarte für einen späteren Eintrag.

**Schritt 2:** Wähle die Lücke, die am ehesten mit den vorhandenen Werkzeugen aufgeht, und schließe sie. Werkzeuge sind S1/S2, (DG), (Q-out), (Q-sub), (KD) und (K-DG). Begründe die Wahl in zwei Sätzen.

**Abbruchregel:** Geht die gewählte Lücke nicht auf, hörst du auf. Benenne das Restprofil und den Schritt, der nicht greift. Fang keine zweite Lücke an. Ein gescheiterter Ansatz kommt als eigener Abschnitt in den Bericht.

**Grenzen:** Kein Lean. Keine Fremdmodelle, keine Subagenten. Höchstens drei Rechenblöcke zu je 30 Minuten.

**Form:**
- Ergebnisdatei `erkundung/format-npm/opus-plus-zwei-ueberall.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst: Lückenkarte als Tabelle, dann die Neuheitskarte, dann Schritt 2.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien.
