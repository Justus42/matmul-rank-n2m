Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Opus: Gegenlesung der neuen Diagonalkern-Zeile

Modell: Claude Opus in Claude Code, Aufwand mittel. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnisdatei `erkundung/char2-allgemein/opus-gegenlesung-diagonalkern.md`, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Gegenstand

`erkundung/char2-allgemein/chatgpt-diagonalkern.md` (kurz DK). Der Bericht leitet in Charakteristik 2 die Zeile δ_T ≤ L + ℓ₀ − 3t + 3v + 6R + 7ν her (DK, DK-a, DK-b). Im LP der Grenzanalyse hebt sie die Steigung über jedem Körper von 591/122 auf 1347/278. Prüfe, ob die Herleitung trägt. Das LP ist bereits nachgerechnet und nicht dein Auftrag.

## Kontrollpunkte

1. **Gestalt des Kerns (DK §2.1):** Verschwindet der gemischte Koszul-Anteil y im vollständigen Dreieckszeugen? Prüfe Gleichung (3): Fallen die Beiträge von π(a₁a₂y) und a₁a₂b₀y bei 2 = 0 wirklich weg? Folgt dann y = 0 aus der c-Paar-Injektivität und §1? Vergleiche mit `quadratisch/claudecode-606-char2.md` §2.2, wo ein Koszul-Anteil stehen bleibt. Woher kommt der Unterschied?
2. **Herkunft von B (§2.2):** Ist (5) richtig, und steht der B-Term in den alten Kappen genau dort?
3. **Voller Komponentenrang auf ker w (§3.1):** Formeln (6) bis (9). Ist die Kernform (8) der Normalenabbildung auf H³ richtig? Trägt das Argument mit Quadratwurzeln der λ_i nach Körpererweiterung?
4. **Konstanter fehlerfreier Eingaberaum (§3.2), der kritischste Schritt:**
   - Haben die Bedingungen (10) bis (12) wirklich konstante Koeffizienten über F₀?
   - Ist F_Ω als konstante Abbildung wohldefiniert, auch an Stellen, an denen A₀ oder B₀ null ist?
   - Ist die volle Fehlerfreiheit auf Y richtig übersetzt?
   - Folgt, dass mit ξ auch die Hasse-Ableitung ξ^(2) im Raum liegt?
5. **Hasse-Lift (§3.3, DK1):**
   - Gelten (13) und (14)?
   - Ist die zweite Hasse-Ableitung von A_i(z)² in Charakteristik 2 gleich B_i²?
   - Gilt die Identität auch auf Y?
   - Folgt w(𝒟₀) ⊂ E₀P₂ ∩ S ∩ U?
6. **Kosten des Übergangs zu 𝒟₀ (DK2, (15)):** Sind die Kodimensionen je Komponente richtig, insbesondere die Abzüge r₁^Ω und r₂^Ω?
7. **Überlappung (DK3, DK4):** dim O_Y = ℓ₀ ist vom Begleitchat nachgerechnet; prüfe nur DK4. Bildet h ↦ π(h)|_Y den Raum H ∩ F^Ω in O_Y ab, und ist ψ auf dem Kern injektiv?
8. **Drei Bilder modulo U (DK5, (16), (17)):**
   - Sind die Kodimensionen v, R und 2ν in (16) richtig?
   - Liegen die beiden benutzten Fehler in U?
   - Ist die gemeinsame Injektivität der drei Familien in F^Ω/U schlüssig?
9. **Zusammensetzung (18):** nur prüfen, ob dim(HP₂ ∩ F^Ω) ≤ L − n + dim(H ∩ F^Ω) gilt.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/chatgpt-diagonalkern.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §2
- `erkundung/char2-allgemein/chatgpt-kernungleichung.md` §1, §2
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1.4
- bei Bedarf `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-K1-koszul-kette-untere-schranke.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Je Kontrollpunkt ein Urteil: trägt, trägt mit Korrektur (welche) oder trägt nicht (welche Lücke, und ob sie sich schließen lässt).
- Kurz halten: keine Wiederholung der Herleitung, nur Prüfung und Befund.
