Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket 21, konstante fehlerfreie Eingaben und Hasse-Lift (Probe für die Rückkehrkette)

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle.

Neuer Zweig von `main`. Neuer Ordner `erkundung/steigung-150-31/lean/paket-21/`.

## Stand

**übernommen (Quelle)** — Paket 20 (`paket-20/bericht-20.md`) lässt für 63/13 über jedem Körper nur noch eine Aussage offen: bei 2 = 0 die Schranke dim 𝒟′ ≤ (n − B) + 4v + q_Y + 4R − 2·dim EE + 2ν. Die Prosa dazu ist RET = `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md` §2 und §3. Der Bauplan `erkundung/char2-allgemein/bauplan-rueckkehrkette.md` teilt sie in die Pakete B bis E. Dieses Paket ist B. Es ist eine Machbarkeitsprobe: Der konstante Eingaberaum gilt als größter Posten der Kette.

## Ziele

Alles bei 2 = 0 und über dem bewegten Rahmen von Paket 20. Setze E₀ = E ∩ ker u₁ ∩ ker u₂ und 𝒟₀ = 𝒟′ ∩ E₀³, mit 𝒟′ = `DEprime` aus Paket 20.

1. **Konstanz-Lemma** (Bauplan §1): Eine lineare Abbildung, deren Matrix Einträge im Konstantenkörper k hat, vertauscht mit der koordinatenweisen Hasse-Ableitung `hasse k n` (`SlopeHasse.lean`). Allgemein, ohne Bezug zur Matrixmultiplikation.
2. **Beschreibung von E₀:** q_z ξ ∈ E₀ genau dann, wenn ξ das konstante Liftsystem aus RET §2.1 löst (DK §3.2: Wahl des Nenners je Stelle, F_Ω). Folgerung mit Ziel 1: Mit ξ löst auch die Hasse-Ableitung von ξ das System.
3. **Erster Lift:** Für f ∈ 𝒟₀ liegt f^♯ in 𝒟₀ (RET (6), (7)).
4. **Zweiter Lift:** Für f ∈ 𝒟₀ liegt w(f) in 𝒬₀ = E₀ + a₁²E₀ + a₂²E₀ (RET (8)), und ∇w(f) = w(f^♯) (RET vor H1), punktweise. H1 als Aussage über Unterräume ist nicht verlangt.

Bestätigt sich in Ziel 2, dass die Kette den Raum G₀ über k nur in der Form aus Ziel 1 braucht, schreibe das in den Bericht. Braucht sie mehr (zum Beispiel eine Dimensionszählung über k), beschreibe genau, wo.

**Abbruchregel:** Ziel 2 ist die Probe. Schließt es im ersten Block nicht, liefere den Zwischenstand mit einer Einschätzung, woran es hängt und wie groß der Rest ist, und höre auf. Die Ziele 3 und 4 nur, wenn Ziel 2 steht.

## Probe

- Lokaler Bau ohne `sorry`, wie in Paket 20 (`lean-project.yml` baut nur `lean/`).
- `#print axioms` für die Sätze der Ziele 1 bis 4, nur `propext`, `Classical.choice` und `Quot.sound`.

## Lies

- `CLAUDE.md`, `versuche/`
- `erkundung/char2-allgemein/bauplan-rueckkehrkette.md`
- RET §1.1 und §2.1; `erkundung/char2-allgemein/chatgpt-diagonalkern.md` §3.2 und §3.3; `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md` §4
- `erkundung/steigung-150-31/lean/paket-20/` (Bericht, beide Lean-Dateien)
- `lean/YangBounds/SlopeHasse.lean`; weitere Kopfsätze unter `lean/YangBounds/`, so weit nötig

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, die Übergaben.

## Regeln

- Bestehende Dateien unter `lean/` und in den Paketen 1 bis 20 nicht ändern.
- Höchstens zwei Blöcke zu je 30 Minuten.
- Commit-Betreffe und Titel ohne Ziffern, Zahlwörter und Urteil. Kein Force-Push.

## Lieferung

- Lean-Dateien in `paket-21/`, auf Englisch.
- `bericht-21.md` auf Deutsch, mit den Marken **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Inhalt:
  - Sätze mit Datei und Zeile;
  - wo die Lean-Fassung von der Prosa abweicht;
  - Einschätzung des Aufwands für C bis E;
  - Build-Befehl und Ausgabe, Axiome, SHA-256.
- Pull Request an `main`. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
