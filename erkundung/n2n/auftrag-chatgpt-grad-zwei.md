Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Polynommodell bei Grad 2, ⟨4,2,10⟩ mit 62 Produkten?

Repo: github.com/Justus42/matmul-rank-n2m, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `erkundung/n2n/chatgpt-zweite-familie.md` (deine Ergänzung bei Grad 1), `erkundung/n2n/begleitchat-lesenotiz-zweite-familie.md` und `erkundung/fable-grundfragen.md` §3.6 (Definition und Tabelle des Modells).

**Ziel (eine Frage):** Lässt sich Fables Polynommodell für n = 4, Grad D = 2 (m = 10, Länge r = 62, a(X) = Auswertungen von 𝒫₁, b(Y) = Auswertungen von 𝒫₂ in drei Variablen, erster Produktraum 𝒫₃ von Dimension 20, Ausgabekern der Dimension 22) zu einer echten Zerlegung mit allen vier Brent-Gleichungen ergänzen?

- **Gelingt es,** ist das eine Zerlegung von ⟨4,2,10⟩ mit 62 Produkten, unter der Hopcroft–Kerr-Länge 65. Gib dann alle Faktoren α_t, β_t und den Ausgabefaktor W explizit an und prüfe die Matrixmultiplikation exakt über ℚ (oder einem genannten endlichen Körper) an allen Basispaaren, wie in deinem Grad-1-Bericht. Ohne diese exakte Prüfung gilt nichts als gefunden.
- **Gelingt es nicht,** benenne die Gleichung oder Bedingung, an der es scheitert, so genau, dass man sie als Werkzeug verwenden kann. Das wäre die fehlende Bedingung aus Fables §3.7.

Hinweis: Sind die Faktoren α_t, β_t gewählt, ist die Existenz von W ein lineares Gleichungssystem; ein Ansatz kann also mit exakter linearer Algebra getestet werden. Wenn es hilft, beginne mit n = 3, D = 2 (m = 6, Länge 30 = 5m) als Aufwärmfall für die Struktur bei Grad 2.

**Abbruchregel:** Zwei Ansätze. Ohne Ergänzung und ohne benannte Hürde danach aufhören und den Punkt des Scheiterns beschreiben. Keine allgemeine Computersuche ohne Struktur; keine anderen Formate.

**Form:** Markdown-Datei `chatgpt-grad-zwei.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst. Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
