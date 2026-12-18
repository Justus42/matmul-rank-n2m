Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,3,m⟩ ≥ 6m + 3 unter m = 16

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** Lässt sich R_K(⟨3,3,m⟩) ≥ 6m + 3 unter m = 16 ausdehnen, am besten auf alle m ≥ 5?

**Lage:**
- ab 16: deine Berichte `erkundung/format-npm/chatgpt-333-unter-28.md` und `chatgpt-333-schwelle-16.md`, von Neon gegengelesen (`erkundung/format-npm/antigravity-gegenlesung-buendel-1218.md`, Punkte 2 und 3);
- die offenen Ränder bei m = 15: Δ = 0, t = 5, j = 21 (der Schnitt liefert mit b_ν = 1 noch genau 30) und Δ = 1, t = 3 (ein reiner Reed–Solomon-Block der Dimension 3 neben 19 Klassen vom Gewicht 1); Fables Beschreibung in `erkundung/format-npm/fable-critical-pairs.md` §6;
- Fables Filter (RT)/(RI) (§5 dort, gegengelesen von Sol und Neon) greift hier nach deiner Einschätzung nicht, weil ρ mit m wächst;
- R_K(⟨3,3,m⟩) ≥ 6m + 2 gilt für alle m ≥ 5 (Stufe 17, eingereicht).

**Erfolg ist eines davon:**
- 6m + 3 für alle m ≥ m₀ mit m₀ < 16, relativ zu den Eingängen;
- einer der beiden Ränder bei m = 15 geschlossen, mit genauer Angabe, was dann als Nächstes offen ist;
- ein klar benanntes Hindernis, zum Beispiel ein zulässiges Zahlenprofil bei m = 15, das keine vorhandene Schranke ausschließt, mit dem Grund dafür.

Den Weg wählst du. Schreibe jede Schwelle ganzzahlig aus.

**Nicht verfolgen:**
- Lean;
- eine Steigung über 6;
- andere Formate;
- Fallrunden mit Rechenprogramm über mehr als eine Handvoll m.

**Abbruchregel:** Schließt ein erster Durchgang keinen der beiden Ränder bei m = 15, hörst du auf und benennst, woran es hängt.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Nenne den Lesestand (Commit von `main`) und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).
