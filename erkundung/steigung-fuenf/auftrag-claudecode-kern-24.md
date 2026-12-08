Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: der Blockkern m = 24, ℓ = 25 über F₂ und der Konik-Rahmen

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle. Höchstens zwei Rechenblöcke zu je 30 Minuten.

Ergebnis: `erkundung/steigung-fuenf/claudecode-kern-24.md`, Skripte daneben (`claudecode-kern-24*.py`). Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil.

## Hintergrund

**übernommen (Quelle)** — `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` (Fable, ungeprüft):
- Bei Δ_A = 0 ist ein Verfahren für ⟨3,2,m⟩ genau ein exakter Blockkern plus ein Konik-Rahmen (i) bis (iii) auf K² ⊗ X mit X = S^⊥ (§1.4). Die Länge ist dann 6m − ℓ.
- §3.2 baut aus vier gedrehten Kopien eines F₂-Kerns m = ℓ = 6 mit dim W₀ = 11 und einem angebauten Rang-zwei-Paar einen exakten Blockkern mit m = 24 und ℓ = 25. Die Kerne m = 6 stehen in `erkundung/abflachung-bloecke/allgemein/w0_m6_f2.txt`.
- Trägt dieser Kern einen Konik-Rahmen, gibt es ein Verfahren der Länge 119 < 120 für ⟨3,2,24⟩ über F₂. Scheitert er, schließt die Biorthogonalität (KR) eine in m lineare Lücke der Blockgleichungen.

## Ein Ziel

**Den Kern bauen und prüfen, ob er einen Konik-Rahmen tragen kann.** Drei Schritte, jeder mit eigenem Ergebnis:

1. **Konstruktion.** Baue den Kern nach §3.1 und §3.2 über F₂ aus einem der dreißig Kerne in `w0_m6_f2.txt`. Prüfe exakt: die Blockgleichungen B_uC_tA_u = δ_{tu}I₂, die Unabhängigkeit der M_u modulo W₀, dim F und dim X = 3m − ℓ = 47. Gelingt die Konstruktion nicht, stelle fest, an welcher Stelle sie scheitert, auch ob es an der Wahl des Kerns liegt, und höre nach Schritt 1 auf.
2. **Lineare Tests.** Spaltentest (Spann der zulässigen Rang-eins-Spalten, Bedingung (i)) und Zeilentest (Rang von Λ_y, Bedingung (ii)) für alle y ∈ P¹(F₂). Vorhandene Werkzeuge: `erkundung/abflachung-bloecke/allgemein/span_engine.py`, `zeugen.py`.
3. **Rahmen.** Über F₂ gibt es nur drei y-Punkte. Prüfe, ob ein Rahmen mit (i), (ii), (iii) existiert: zuerst mit dem iterierten Biorthogonalitätsfilter aus `versuche/V-C1-kompression-zusammenlegen.md` (B), dann mit (KR) aus Fable §1.5 je y-Punkt. Ist eine vollständige Entscheidung über F₂ in der Zeit möglich, führe sie durch; sonst liefere, wie weit die Filter kommen. Wiederhole Schritt 3, wenn die Zeit reicht, über F₄ (fünf y-Punkte).

**Positivkontrolle:** Wende die Filter aus Schritt 3 vorher auf ein Hopcroft–Kerr-Verfahren mit Δ_A = 0 an (etwa m = 4 oder 5 aus `zeugen.py`); dort muss ein Rahmen existieren.

**Abbruchregel:** Scheitert Schritt 1, berichte und höre auf. Finden die Filter in Schritt 3 einen Widerspruch, ist das das Ergebnis. Findet die Rechnung einen Rahmen, also ein mutmaßliches Verfahren der Länge 119, prüfe es unabhängig an den vollen Brent-Gleichungen für ⟨3,2,24⟩ über F₂ und lege es als Datei ab; mach dann nichts weiter. Kein Folgelauf ohne Absprache.

## Lies

- `CLAUDE.md`, `versuche/` (besonders V-C1)
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` (ganz)
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.5 und §6.3
- `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` §1, §2 und die Skripte dort, so weit nötig
- `erkundung/claudecode-zusammenlegen-ergaenzung.md` für den Biorthogonalitätsfilter

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Lieferung

Bericht auf Deutsch, Absätze mit **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Am Anfang ein Urteil in drei Sätzen. Inhalt: Konstruktion mit allen Daten (oder Ort des Scheiterns), Ergebnisse der Schritte 2 und 3 mit Zahlen, Positivkontrolle, Aufruf, Laufzeit, Rohausgabe, SHA-256 der Skripte. Skripte mit fester Wahl des Kerns und festem Seed. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
