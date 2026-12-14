Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Reichweite der Spektralschranke (Konsistenztest bei n = 3, allgemeines n)

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Stand main. Lies `erkundung/n2n/chatgpt-n6-steigung-kernstabilitaet.md` (deine Vorarbeit), `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md` und Jason Yang, arXiv:2609.14393v3 (Satz 2 und die dort benutzten Lemmata).

**Ziel (nur eins):** Klären, für welche n die Spektralkette aus §3–§4 der Vorarbeit eine Schranke R_{𝔽_q}(⟨n,2,m⟩) ≥ ((n+2) + ε_{n,q})m liefert, und die Formel für ε_{n,q} angeben.

**Teilfragen (höchstens zwei):**

1. **Konsistenztest n = 3.** Nach B-043 (`lean/MatMulRank/ChallengePappus.lean`, `upper_floor16`) gilt R(⟨3,2,m⟩) ≤ 5m − ⌊m/16⌋ über jedem Körper, auch über 𝔽₂. Eine Schranke 5m + εm darf es dort also nicht geben. Benenne den ersten Schritt der Kette (Yangs Normalform und Satz 2, Defektbilanz, Sternabschätzung, generischer Minorenübergang (13), Spektralkettenlemma (12), Zählung (14)), der bei n = 3 nicht trägt, und warum. Trägt jeder Schritt, ist das ein Fehler in der Vorarbeit: dann benenne die Stelle, an der der Widerspruch entsteht, und lass Teilfrage 2 weg.
2. **Allgemeines n.** Für die n, bei denen die Kette trägt: Formel für ε_{n,q} (Konstanten aus Defektbilanz und Sternabschätzung als Funktion von n), Tabelle für n = 4 bis 8 und q = 2, 3, 4. Vergleich mit den bekannten Obergrenzen für ⟨n,2,m⟩ aus dem Katalog von Lille (fmm.univ-lille.fr), soweit dort vorhanden; ein Widerspruch zu einer bekannten Obergrenze ist sofort zu melden.

**Abbruchregel:** Schließt Teilfrage 1 nicht eindeutig, liefere den Zwischenstand mit der offenen Stelle und lass Teilfrage 2 weg. Keine Suche nach einzelnen Rängen, kein Lean, keine Arbeit an den Brückenlemmata A* und B*.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-spektralschranke-reichweite.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit bzw. Abrufdatum. Keine Kontaktaufnahme, keine Einreichung.
