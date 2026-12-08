Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: A₉ bei ρ = 3, was ersetzt die gemeinsame Defektwurzel?

Ergebnis als neue Datei `chatgpt-a9-rho3-ersatz.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-mischrelation.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- **Dein Bericht `chatgpt-a9-mischrelation.md` (MR):** Bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2) und ρ ≤ 2 ist dim R = 3 mit den Blockdaten unverträglich.
- **Opus-Gegenlesung `opus-gegenlesung-a9-mischrelation.md`:** Alle sechs Kontrollpunkte tragen; §3 deckt r = 7 schon selbst. Zu übernehmen sind:
  - (MR3) braucht die Polynomform von (MR1);
  - in §2 decken die Λ-Geraden höchstens zwei Punkte;
  - die Lesarten (a) bis (c) zu (MR2);
  - nach FP9 sind bei r ≤ 7 alle w_L unabhängig.
  Die Definition der Markierung steht in DQ §2: P ∈ L ist markiert, wenn P² ⊗ n^{[2]} ∈ X_P.
- **Damit bleibt ρ = 3.** Dort gibt es keine gemeinsame Nullstelle von K₂ und keine Markierung einer defekten Geraden (DQ §3.1). (MR1) und alles, was darauf aufbaut, greift nicht.
- **ρ-frei sind:** die Graphenschritte (FP3) bis (FP6), (FP8), der q-Büscheltest und die Büschelschranken 4, 7, 9 (Opus-Gegenlesung zu FP §3, MR §3).
- **Frühere Versuche bei ρ = 3 ohne Abschluss:**
  - Astra (`openrouter/astra-a9-rho3.md`): Quartiktest (I) mit Koeffizientenrang ≤ 6, |K| ≥ 6; über GF(16) besteht ein Y-System (I).
  - Fable (`claude/fable-a9-interpolation.md`): Sätze A bis C für alle ρ, darunter Rang der zehn Rahmen ≤ 5 und Σ_β δ_β ≥ 11.

## Ein Ziel

**Finde für ρ = 3 einen Ersatz für die gemeinsame Defektwurzel α**, also eine Auswertung oder Spezialisierung, an der (FP18) eine Relationsgleichung mit verschwindender rechter Seite liefert. Oder zeige, dass es in dieser Form keinen gibt. Zwei Teilfragen:

1. **Ersatz.** Wo kann die rechte Seite d(x)k_P von (FP18) bei ρ = 3 lokal verschwinden? Mögliche Ansatzpunkte:
   - Blöcke außerhalb K, wo die rechte Seite ohnehin null ist;
   - einzelne Blöcke P ∈ K mit einer Nullstelle von M_P(x)k_P;
   - Polynomidentitäten in x statt Auswertung, mit dim 𝒞 = 3;
   - Astras Quartiktest oder Fables Satz A als zusätzliche lineare Bedingung.

   Gesucht ist eine genaue Aussage vom Typ (MR1) mit ihren Voraussetzungen. Gibt es keinen Ersatz, nenne das Hindernis.
2. **Folgerung.** Nur wenn Teilfrage 1 schließt: Folgt daraus eine Schranke für dim R oder für r wie (FP9) oder (MR6)? Wie weit kommt man in Richtung dim R ≤ 2?

**Abbruchregel:** Schließt Teilfrage 1 nicht, höre dort auf. Liefere dann den Zwischenstand, den genau fehlenden Satz und den kleinsten Teilfall nach (r, t, Zahl der Ausnahmegeraden), an dem er scheitert. Keine Profil-für-Profil-Arbeit, keine Rechnung. Ein endliches System, das eine Rechnung entscheiden könnte, nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-mischrelation.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-mischrelation.md` (Übersicht, §1 bis §6)
- `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` §0 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 und §3
- bei Bedarf: `erkundung/char2-allgemein/openrouter/astra-a9-rho3.md`, `erkundung/char2-allgemein/claude/fable-a9-interpolation.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten.
