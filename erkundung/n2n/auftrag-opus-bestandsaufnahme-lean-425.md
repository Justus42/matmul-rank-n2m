Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Bestandsaufnahme ⟨4,2,5⟩ ≥ 32 in Lean

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 11), dann `erkundung/chatgpt-425-geschlossene-beweisfassung.md` vollständig, `erkundung/opus-gegenlesung-425-b2-minoren.md` und `erkundung/begleitchat-lesenotiz-425-b2.md`. Schau dir an, was unter `lean/` für ⟨4,2,4⟩ schon formalisiert ist (Normalform, Satz B und E für ⟨4,2,4⟩) und was die Pakete unter `erkundung/n2n/lean/` (quadrat, rechteck, n4) an Bausteinen bieten.

**Ziel:** Ein Plan, wie R_K(⟨4,2,5⟩) ≥ 32 über jedem Körper in Lean kommt, und eine Antwort auf die Frage, wie groß das ist. Kein Lean in diesem Auftrag.

Im Einzelnen:

1. Für jeden Schritt der Beweisfassung (§§2–8): was er braucht, was davon in Lean schon vorliegt (Datei und Satzname), was neu ist, grobe Größe.
2. Satz Z und Satz A: Benutzen sie algebraische Geometrie über dem algebraischen Abschluss so, dass Lean teuer wird? Gibt es eine polynomiale Abkürzung wie die für B2? Benenne sie oder sag, warum nicht.
3. R3: Lässt sich die Generizität aus B1 (Beweisfassung §§2–3) als Nichtverschwinden endlich vieler Polynome auf den Geradenkoordinaten schreiben? Das setzt die B2-Fassung voraus und ist bisher von niemandem nachgelesen.
4. Etappenplan mit Reihenfolge; was parallel gehen kann; was an Lean für n = 4 ab m = 6 (`erkundung/n2n/lean/paket-n4/`) wiederverwendbar ist.

**Abbruchregel:** Eine Sitzung, kein Lean, keine neuen mathematischen Beweise außer kurzen Skizzen für Punkt 2 und 3. Findest du einen Fehler in der Prosa, beschreibe ihn genau.

**Form:** `erkundung/n2n/opus-bestandsaufnahme-lean-425.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst (Gesamtgröße in Sitzungen, größtes Risiko). Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
