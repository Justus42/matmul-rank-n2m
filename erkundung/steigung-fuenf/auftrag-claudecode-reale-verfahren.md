Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (oder Claude Code): Defektmessung an echten Verfahren jenseits von HK

Außerhalb der Stufen. Lies zuerst `CLAUDE.md`; seine Regeln gelten für dich wie für jede Claude-Sitzung. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; die Abgabe steht unten. Keine Subagenten, keine Fremdmodelle. Fremden Code übernimmst du nicht. Fremde Daten (Zerlegungen) lädst du nur, wenn ihre Lizenz das erlaubt. Die Lizenz nennst du im Bericht.

## Leseliste

- `erkundung/steigung-fuenf/chatgpt-m2-kreuzraum.md`: §1 (Normalform, n_ij, Δ_A, Δ_B), §2.1 (Kreuzoperator D). Anhang A ist ein Vorbild für Lader und Brent-Prüfung.
- `erkundung/steigung-fuenf/begleitchat-m2-sl2-pruefung.py`: Das Netz D_M für M ∈ sl₂, die Konikfamilie M(z) und die Kopplungsgröße u_A. Du darfst es erweitern.
- `erkundung/steigung-fuenf/claude/fable-m3-stoerung.md`: §0 (Aufbau), §1 (Defektgrößen ρ_C, δ_Y, γ, ϵ, ε₁, ρ_q), §3 (Zerlegung (Z) Δ = 2ρ_C + δ_Y + γ) und §6 (Messvorschläge).
- `erkundung/steigung-fuenf/pruefung-m2-m3-gemini.md`: §9 (Kronecker-Breite, Schwelle für kurze Blöcke).
- `verfahren/3x2x5-r25-hk71.json` bis `verfahren/3x2x8-r40-hk71.json`: Vergleichsdaten.

## Hintergrund in zwei Sätzen

Alle vorhandenen ⟨3,2,m⟩-Verfahren mit r = 5m (HK) haben Δ_A = Δ_B = 0. Ein Basiswechsel ändert das nicht, weil er die Ränge der Faktoren A_t und B_t erhält. Für die laufende Forschung fehlen deshalb echte Verfahren mit Δ > 0. Ebenso fehlt ein echtes Verfahren, das die Hopcroft–Kerr-Schranke eines verwandten Formats unterbietet.

## Ziel

Ein Programm, das für jedes Verfahren unten zuerst alle Brent-Gleichungen exakt prüft und dann diese Größen ausgibt.

**Pflichtgrößen (für jedes Format ⟨n,2,m⟩):**

- r, n₁₁, n₁₂, n₂₁, n₂₂;
- ℓ_A = n₂₁ + n₂₂ und Δ_A aus r + ℓ_A = 2nm + Δ_A;
- ℓ_B = n₁₂ + n₂₂ und Δ_B aus r + ℓ_B = 2nm + Δ_B;
- u_A = Zahl der Relationen unter den Ausgabefunktionalen der Terme mit rk A_t = 2, und u_B ebenso;
- ρ×, z× und ρ₁₁ für D = D_J in der gegebenen Basis;
- die Ränge von D_M für M(z) = [[−z, 1], [−z², z]] (Konik, mehrere zufällige z) und für ein zufälliges M ∈ sl₂ (generisch);
- die Kontrolle D_M·E = 0 für jedes M.

**Für Verfahren ⟨3,2,m⟩ mit Δ_A > 0 zusätzlich**, soweit sich Fables Konstruktion (§0) sauber umsetzen lässt:

- ρ_C, δ_Y, γ, ε₁ und ρ_q;
- die Prüfung von (Z) Δ_A = 2ρ_C + δ_Y + γ;
- die Prüfung von ρ_q ≤ ρ_C.

Lässt sich eine Größe nicht eindeutig definieren, schreib das und lass sie weg.

## Verfahren, in dieser Reihenfolge

1. **⟨3,2,3⟩ mit r = 15 und ⟨3,2,4⟩ mit r = 20 per Flip-Graph über F₂.**
   - Implementiere die Zufallswanderung nach Kauers–Moosbauer (Flips, Reduktionen; Plus-Übergänge erlaubt) selbst.
   - Start: das Standardverfahren oder HK3 bzw. HK4. HK3 sind die ersten 15 Terme und die ersten 3 Spalten von HK6, wie in der M2-Datei; HK4 wie dort im Anhang.
   - Sammle viele verschiedene Verfahren mit r = 5m.
   - Gib die Verteilung von (Δ_A, Δ_B, n₁₂, n₂₁) aus.
   - **Hauptfrage:** Kommen bei r = 5m überhaupt Verfahren mit Δ_A > 0 oder Δ_B > 0 vor?
   - Für bis zu drei Vertreter mit Δ > 0 alle Pflicht- und Zusatzgrößen.
   - Die Netzränge über F₂ brauchen einen Erweiterungskörper, etwa GF(2⁸). Ist das zu aufwendig, lass sie für F₂ weg und vermerke es.
2. **AlphaEvolve ⟨2,4,5⟩ mit r = 32**, als ⟨4,2,5⟩ gelesen.
   - Quelle: das öffentliche Repository `google-deepmind/alphaevolve_results` auf GitHub, falls erreichbar.
   - Die Koeffizienten liegen in Z[1/2]. Rechne exakt über Q oder über F₃ und F₁₀₁.
   - Pflichtgrößen ausgeben, mit 2nm = 40 und der Hopcroft–Kerr-Vergleichsgröße ℓ_A − Δ_A = 2nm − r = 8 gegenüber 7 bei r = 33.
   - Zum Vergleich ein HK-artiges Verfahren mit r = 33, falls du eines aus dem Repo oder einer Konstruktion gewinnst. Sonst weglassen.
3. **Optional, nur wenn öffentlich und lizenzrechtlich ladbar:** das in der Literatur genannte ⟨6,2,6⟩-Verfahren mit r = 56 (Kauers u. a.). Pflichtgrößen ausgeben. Nicht gefunden ist ein Befund, kein Fehler.
4. **Optional, nur für Verfahren aus Punkt 1 mit r = 5m und Δ_A > 0: das gestörte Büschel M^E(t).**
   - Baue es nach Fable §5.
   - Vorbild für Programm und Rahmen bei Δ = 0: `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md`, Anhang A, und `claudecode-paketmessung.py`.
   - Ausgeben:
     - h = ℓ − rk M^E(t);
     - die volle Verteilung der rechten Minimalindizes, insbesondere h₀, h₁, h₂;
     - η_Δ, falls definierbar;
     - den tatsächlichen Verlust a, aufgelöst aus h ≥ 2(ℓ − m) + η_Δ − aΔ.
   - Die Kenngröße ist (2h₀ + h₁)/Δ_A, zum Vergleich mit der Schwelle 1,625 aus `pruefung-m2-m3-gemini.md` §9.
   - Lässt sich M^E nicht eindeutig bauen, schreib das und lass den Punkt weg.
5. **Optional:** Restriktionen des AlphaEvolve-Verfahrens auf ⟨3,2,5⟩. Setze eine zufällige Linearkombination der vier A-Zeilen auf null, streiche Nullterme und prüfe Brent. Das gibt Verfahren mit r > 25 und meist Δ > 0. Für zwei Restriktionen Pflicht- und Zusatzgrößen, vor allem die Prüfung von (Z).

## Ablage

- Programm: `erkundung/steigung-fuenf/claudecode-reale-verfahren.py` (Python 3, Code englisch). Geladene Fremddaten als eigene Datei daneben ablegen, mit Quelle und Lizenz im Kopf.
- Bericht: `erkundung/steigung-fuenf/claudecode-reale-verfahren.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“).
  - Eine Tabelle aller Größen je Verfahren.
  - Die Verteilung aus Punkt 1.
  - Die unveränderte Rohausgabe.
- Absätze tragen die Marke „gerechnet (Programm)“ oder „offen“. Keine Folgerungen über allgemeine Verfahren.

## Grenzen

- Jeder Rechenblock dauert höchstens 30 Minuten. Die Flip-Graph-Suche brichst du nach dieser Zeit ab und meldest, was gefunden wurde.
- Ist eine Quelle nicht erreichbar, lass den Punkt weg und vermerke es.
- Keine Beweise.
- Nach dem Öffnen des Pull Requests endet die Sitzung.

## Abgabe

Öffne einen Pull Request an `main` nur mit den genannten Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Defektmessung an echten Verfahren“. Lesenotiz und LOG schreibt der Begleitchat.
