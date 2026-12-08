Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: trägt der Kern m = 24, ℓ = 25 über F₄ einen Konik-Rahmen?

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle. Höchstens zwei Rechenblöcke zu je 30 Minuten.

Ergebnis: `erkundung/steigung-fuenf/claudecode-kern-24-f4.md`, Skripte daneben. Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.

## Hintergrund

**übernommen (Quelle)** — `claudecode-kern-24.md` (PR #768): Der Kern m = 24, ℓ = 25 aus Fable §3.2 lässt sich über F₂ exakt bauen. Über F₂ trägt er keinen Konik-Rahmen, das ist aber ein Kleinkörpereffekt (auch die Sechserkerne scheitern dort am Zeilentest). Über F₄ bestehen beide linearen Tests (94, 94), die (KR)-Zählung gibt 126 ≥ 94, und eine Stichprobe des Filters (B) bleibt in sich verträglich. Nach Fable §1.4, von ChatGPT gegengelesen, wäre ein Rahmen über F₄ ein Verfahren der Länge 119 < 120 für ⟨3,2,24⟩ über F₄.

## Ein Ziel

**Entscheiden, ob der Kern über F₄ einen Konik-Rahmen (i) bis (iii) trägt.** Eine Stichprobe genügt nicht; gesucht ist eine vollständige Entscheidung oder eine scharfe Reduktion.

1. **Reduzieren statt blind suchen.** Nutze die Struktur, bevor du rechnest:
   - (KR) je y-Punkt: X = X_y ⊕ G_y, W_y ⊆ X_y, Σ_y f_y = 94 über die fünf y-Punkte von P¹(F₄).
   - Die Zerlegung des Kerns in vier gedrehte Sechserkerne plus den angebauten Block.
   - Den exakten, nicht gesampelten iterierten Biorthogonalitätsfilter, wenn die Zahl der reinen Spalten und Zeilen über F₄ das zulässt.
   - Die Galois-Wirkung von F₄ über F₂, wo sie hilft.
2. **Entscheiden.** Formuliere das verbleibende Problem exakt (Auswahl biorthogonaler Basen aus zulässigen reinen Spalten und Zeilen) und löse es, etwa durch Rückverfolgung mit dem Filter, als lineares Gleichungssystem mit Zusatzbedingungen oder mit einem SAT- oder Gröbner-Ansatz über F₂-Koordinaten. Wähle selbst, begründe die Wahl.
3. **Positivkontrolle:** Dasselbe Verfahren muss bei HK5 über F₄ einen Rahmen finden.

**Abbruchregel:** Findet die Rechnung einen Widerspruch, ist das das Ergebnis. Findet sie einen Rahmen, prüfe das entstehende Verfahren unabhängig an den vollen Brent-Gleichungen für ⟨3,2,24⟩ über F₄, lege es als Datei ab und höre auf; nichts weiter dazu schreiben oder veröffentlichen, nur Bericht. Entscheidet die Rechnung in zwei Blöcken nicht, liefere die Größe des reduzierten Problems und eine Einschätzung, was eine Entscheidung kosten würde. Kein Folgelauf ohne Absprache.

## Lies

- `CLAUDE.md`, `versuche/` (besonders V-C1)
- `erkundung/steigung-fuenf/claudecode-kern-24.md` und die Skripte daneben
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` §1, §3
- `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-rang-zwei.md` §1 bis §3
- bei Bedarf `erkundung/claudecode-zusammenlegen-ergaenzung.md` für den Filter

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Lieferung

Bericht auf Deutsch, Absätze mit **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Am Anfang ein Urteil in drei Sätzen. Inhalt: Reduktion mit Größen, gewählte Methode, Ergebnis, Positivkontrolle, Aufruf, Laufzeit, Rohausgabe, SHA-256 der Skripte. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
