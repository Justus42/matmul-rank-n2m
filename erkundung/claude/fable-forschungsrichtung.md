> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 11.12.2026, 14:46
> - Batch: Auftrag claude:msgbatch_01CXFSZEpKiG5bKde1bvuxvT, abgegeben 11.12.2026, 14:12, fertig 11.12.2026, 14:16
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 39.982 · Ausgabe 23.271 (davon Denken 18.549)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,63 US-$ (Eingabe 39.982 × 4 $/M, Ausgabe inkl. Denken 23.271 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

Außerhalb der Stufen, ungeprüft, kein Status.

# Drei Forschungsrichtungen neben A₉ (Antwort Fable)

Gelesen: `CLAUDE.md` und die fünf beigefügten Dateien. Nichts ausgeführt, nichts aus dem Projektgedächtnis eingeblendet. Den MathOverflow-Beitrag #265468 kenne ich nur aus der Beschreibung im Auftrag.

## Rangfolge

1. **Extremalprofil der Steigungszeilen:** eine neue Zeile jenseits von 63/13, dort wo die jetzige Schranke scharf ist.
2. **A₁₀ bei 2 ≠ 0:** der Einzelwert R(⟨3,2,10⟩) = 50 in Charakteristik ≠ 2.
3. **Moonshot, verengt auf den Hesse-Prüfstein und (NL₀):** ein Werkzeug, vorerst keine Steigung.

**Leitbeobachtung, hergeleitet (Prosa), bitte nachrechnen.** Ich lese Rahmen §2 so, dass die vorhandenen Zeilen einer Kappe ℓ ≤ m + (7/6)·Δ_A entsprechen. Mit r + ℓ = 6m + Δ_A folgt r ≥ 5m − Δ_A/6. Der Wert 63m/13 wird also bei Δ_A = 12m/13 angenommen, mit ℓ = 27m/13 und r − ℓ = 36m/13. Die allgemeine Schranke ist damit weit weg von Δ_A = 0 scharf, bei rund doppelt so vielen Rang-zwei-Termen wie in Hopcroft–Kerr. Der Moonshot arbeitet am anderen Ende. Daher steht er hinten, obwohl sein Ziel das größte ist.

## 1. Extremalprofil der Steigungszeilen

1. **Ziel.** Eine Zeile, die das Zahlenprofil (r, ℓ, Δ_A) = (63, 27, 12)·m/13 ausschließt. Am Ende stünde R ≥ s·m − O(1) mit s > 63/13, zuerst bei 2 ≠ 0, im Korridor bis 39/8. Das ist die einzige Richtung, die die allgemeine Untergrenze selbst bewegt.
2. **Chance: mittel.**
   - übernommen (Lagebild): Jede bisherige Steigung entstand aus einer neuen Zeile und kam bis nach Lean.
   - übernommen (Lagebild): Die Strata-Steigungen 73/15 (d_Ω = 1) und 243/50 (d_Ω = o(m)) liegen über 63/13. Sie stammen von Antigravity und sind nicht gegengelesen.
   - hergeleitet (Prosa): Trägt das, dann hat das Extremalprofil d_Ω linear in m. Die Lücke ist benennbar: eine Zeile, die d_Ω oder allgemeiner Δ_A = g + u + d_Ω + q belastet.
   - Dagegen spricht die Grenzanalyse (Stand 06.12.): Die damals bekannten Zeilen waren ausgereizt. Der Abstand 243/50 − 63/13 = 9/650 ist klein.
3. **Hauptrisiko.** Das Stratum mit großem d_Ω. Die Gram-Form trägt bisher nur bei Überschuss 1 oder 2. Bei Δ_A ≈ m hat der Paarraum Dimension ≈ m, und dafür gibt es kein Werkzeug.
4. **Lokal-global-Test.** Diese Richtung ist am stärksten gefährdet.
   - Zählzeilen sind Rangbudgets. Ein Scheinverfahren aus Wörtern gleicher Ziffernsumme erfüllt sie nach Bauart. Das Extremalprofil ist schon so ein Scheinobjekt auf Zahlenebene.
   - Was die echte Zerlegung zusätzlich hat: P = LR mit invertierbarem P. Das sind die vollen Brent-Gleichungen in abgeflachter Form. Dazu kommt Π = I − RP⁻¹L als Projektor, nicht nur als Zahl Δ_A.
   - Eine neue Zeile hält nur, wenn sie Π als Operator benutzt: Idempotenz, Lage von Kern und Bild zu den Blöcken, Gram-Form.
   - Probe für jede Kandidatenzeile: Gilt sie auch für die Kerne aus Sechserkern-Kopien (ℓ = 25m/24), ohne Π zu benutzen? Dann ist sie eine Zählzeile und fällt unter die Grenzanalyse.
5. **Erster Auftrag (Claude Code).**
   - Das lineare Programm der 63/13-Zeilen aufstellen.
   - Primales Optimum mit allen Profilkoordinaten (g, u, d_Ω, q, ℓ und weitere) und duales Zertifikat ausgeben, dazu die Dimension der Optimalseite.
   - Die Strata-Zeilen als hypothetische Zeilen zufügen und das neue Optimum melden.
   - Ziel: eine Tabelle „Extremalprofil“.
   - Abbruch: Die Optimalseite hat Dimension über 2, oder die Strata-Zeilen bewegen das Optimum nicht.
   - Parallel liest Fable PR #555 gegen, mit der Frage, ob o(m) durch δ·m mit ausgewiesenem Verlust ersetzbar ist.

## 2. A₁₀ bei 2 ≠ 0

1. **Ziel.** R(⟨3,2,10⟩) = 50 über jedem Körper mit 2 ≠ 0.
   - übernommen (Lagebild): A₁₀ ist dort die einzige offene Familie.
   - Zweiter Ertrag: der erste Übertrag der A₉-Technik auf m + 1. Er zeigt, ob der erzwungene Korang mit m wächst (Ideensammlung §1). Das wäre der gesuchte Operatoreingang für Richtung 1.
2. **Chance: mittel.**
   - übernommen (Lagebild): Die Reduktion auf u_Ω ∈ {8, 9} und der leere Dreipunkt-Pilot sind gegengelesen.
   - hergeleitet (Prosa), offen im Detail: Die Brücke (38) führt bei δ_H = 0 auf ein Verfahren der Länge 44 für m = 9. Bei 2 ≠ 0 steht die Schranke 45 in Lean. Also wäre δ_H ≥ 1 dort ohne A₉ in Charakteristik 2 verfügbar. Das gilt nur, wenn die Brücke charakteristikfrei ist. Ihre Quelle liegt unter `char2-allgemein/`.
3. **Hauptrisiko.**
   - Die nichtinzidente Kopplung.
   - Die Überdeckung von 10⁵ bis 10⁶ Zahlentypen, falls kein Struktursatz sie verkleinert.
   - G1 und G2 des Starrheitssatzes brauchen Charakteristik 2 und übertragen sich nicht wörtlich.
   - Gemischte Relationen können den Rangverlust ausgleichen.
4. **Lokal-global-Test.** Bei festem m droht kein asymptotisches Scheinobjekt, aber das endliche Gegenstück ist belegt.
   - übernommen (Lagebild): „Sättigung allein erfüllt auch Hopcroft–Kerr.“
   - übernommen (A₁₁-Bericht R2.6): Ein lokaler Datensatz besteht Gradfilter und vollen Θ-Rang.
   - Globale Identitäten, die die Fallarbeit trägt: das exakte Blocksystem ohne Ausgabevektoren (volle Brent-Gleichungen in Normalform), die Quotientenbasis von E/V (Q2), der Paarraumtest Q4, der Intertwiner Q7.
   - Regel: Jeder Teilausschluss nennt, welche davon er benutzt. Ausschlüsse nur aus Inzidenzzahlen oder Einzelblockrängen gelten als verdächtig.
5. **Erster Auftrag (ChatGPT, Prosa).**
   - Die Brücke (38) Zeile für Zeile bei 2 ≠ 0 nachvollziehen.
   - δ_H ≥ 1 mit u_Ω ∈ {8, 9} und der Mischrang-Quantisierung Q11 verbinden.
   - Ziel: eine gezählte Liste der verbleibenden Zahlentypen.
   - Abbruch: Die Brücke benutzt an einer Stelle Charakteristik 2, oder es bleiben mehr als etwa 10³ Typen. Dann die Stelle melden und enden.
   - Danach Gegenlesung durch Fable. Claude Code erst für die Überdeckung.

## 3. Moonshot, verengt auf zwei Entscheidungstests

1. **Ziel.** (NL₀): bei η = 0 kein Paket. Danach (VD₀): 𝔥₂ ≤ 4η.
   - Der Ertrag ist ein Werkzeug: der erste Mechanismus, bei dem T und N Vektoren von V∞ außerhalb des Liftspanns erzwingen.
   - Eine Steigung ergibt sich nur im Stratum Δ_A = 0, d = 0, blocktreu. Nach der Leitbeobachtung bewegt das die allgemeine Schranke nicht.
   - K₀ bleibt trotzdem die reinste Form der Frage nach Steigung 5.
2. **Chance: gering.** übernommen (χ-Bericht):
   - Der χ-Weg ist erschöpft.
   - (NL₀) ist nur der Fall η = 0.
   - Der T-Transport ist nicht geschlossen.
   - Das Hesse-Fenster 21 ≤ b_I ≤ 30 ist offen.
3. **Hauptrisiko.** Die Abgeschlossenheit T(Λ_Ω) ⊆ Λ_Ω + span{z_ω} verträgt sich mit Paketen. Dann gibt es Hesse-Blockdaten mit σ_a = σ_c = 0, und λ′, λ″, λ‴ liefern nichts.
4. **Lokal-global-Test.**
   - übernommen (χ-Bericht §3): (V5), χ und (P1) bis (P6) benutzen von T und N nur Blocktreue und eine Gleichung. In dieser Form hält der Ansatz dem Test nicht stand. Die Hesse-Konfiguration ist genau das Scheinobjekt auf Relationsebene.
   - hergeleitet (Prosa) aus Rahmen §5: Methoden, die nur die Blockgleichungen sehen, haben im Stratum Δ_A = 0 die Decke r = 6m − 25m/24 = 119m/24.
   - Global, und ohne Gegenstück in einer Ziffernsummen-Konstruktion, sind drei Dinge:
     - σ_b(Ω) = 0, weil die θ_ω eine Basis von E/V sind. Lokal kann σ_b(I) > 0 sein.
     - Q(β_s)·z_s = 0 für alle Y-Terme mit demselben Paar T, N.
     - Nach (X3) ein gemeinsames Netz für alle Karten g. Lokale Büschel ohne gemeinsames Netz reichen nicht.
   - Der Ansatz besteht den Test also nur in der T/N- und Netz-Fassung.
5. **Erster Auftrag (Claude Code).**
   - Zuerst die Vorkontrollen (X1) und (X3) an HK-Daten.
   - Dann der Hesse-Rechenauftrag aus §5 des χ-Berichts über F₇ und F₁₃. Auszugeben sind b_I, σ_a, σ_c, σ_b.
   - Abbruch: ein Rechenblock je Körper.
   - Gibt es eine Lösung mit σ_a = σ_c = 0, folgt genau ein Beweisversuch von Fable an (NL₀) mit T-Transport. Schließt er nicht, ruht die Linie.
   - Gibt es keine Lösung, fasst Fable den Grund des Scheiterns als Lemma.

## Nicht weiterverfolgen

- **A₁₁ in Charakteristik 2 bis zum Ende:** Bei m = 11 sind dort vier Familien offen (A, E, B, C), bei 2 ≠ 0 zwei. Ein Einzelwert entsteht so nicht. R2.6 zeigt, dass Gradfilter und Θ-Rang nicht schließen. Die Linie sollte ruhen, bis A₁₀ zeigt, ob Q4 trägt.
- **Ebenfalls nicht:** lokale Schlupfbilanzen (χ), weitere Umgewichtung der vorhandenen Zählzeilen, die SAT-Suche am Kern 24 und Grenzrang-Werkzeuge. Rahmen §5 und der χ-Bericht nennen dafür jeweils eine feste Decke.
