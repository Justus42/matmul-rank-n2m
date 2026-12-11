Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Sonnet): Hesse-Prüfstein für quadratische Pakete

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Leseliste

- `erkundung/steigung-fuenf/claude/fable-schnittterm-chi.md` (kurz FC): §1 (Notation λ_ω, y_ω, μ_{ω,P}, Schlupfgrößen σ_a, σ_b, σ_c), §4 (X3) und vor allem §5 (Hesse-Konfiguration und Rechenauftrag).
- `erkundung/steigung-fuenf/chatgpt-vd0-viereck.md` (kurz VQ): §1 (Blockträger, (V1), (V2)) und §2.1 (b_I, W_I, Kanalbilanz (V5)).
- `erkundung/steigung-fuenf/claude/fable-moonshot-lift-kernlemma.md`: nur §2.1 und §2.2 (P4)–(P6) für die Begriffe.
- `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md`: nur §1 für Rahmen und Konventionen. Den Programmstil aus Anhang A und `erkundung/steigung-fuenf/claudecode-paketmessung.py` kannst du übernehmen.

## Frage

FC §5 zeigt: Die zwölf Geraden der Hesse-Konfiguration (vier Dreiecke des Büschels x³ + y³ + z³ und xyz) tragen einen zweidimensionalen Relationsraum R_I. Er erfüllt alle Bedingungen, die nur R und die Geraden sehen, und hat ein ebenes quadratisches Paket. **Gibt es dazu lokale Blockdaten, die zusätzlich die Blocktreue und die exakte Quotientenbedingung erfüllen?**

## Vorgehen

1. **Modellierung zuerst.** Schreibe im Bericht einen kurzen Abschnitt, der FC §5 in konkrete lineare Algebra übersetzt:
   - der Körper (F₇ oder F₁₃, dritte Einheitswurzeln vorhanden);
   - die zwölf Geraden und die 21 Schnittpunkte (neun Wendepunkte mit je vier Geraden, zwölf Ecken mit je zwei Geraden);
   - die Wahl von a_ω auf L_ω, die Größen ν_{ω,P}, die Koeffizienten ρ¹, ρ² mit (ρ¹_ω, ρ²_ω) = κ_ω·(α_k, β_k);
   - die Unbekannten ζ_{ω,P} in einem rechten Raum W der Dimension k;
   - die Gleichungen aus FC §5, Punkt 2.

   Ist eine Konvention in FC oder VQ mehrdeutig, wähle eine, begründe sie und rechne die naheliegende Alternative mit. Ist sie nicht auflösbar, hör auf und beschreibe die Mehrdeutigkeit genau. Das ist dann das Ergebnis.
2. **Rechnung.** Für feste Wahl von a_ω und κ_ω (mehrere Zufallswahlen, Saat im Bericht) und k von 2 bis 6 ist das Gleichungssystem linear in den ζ. Bestimme jeweils:
   - die Dimension des Lösungsraums;
   - ob eine Lösung existiert, bei der jede Gerade mindestens drei aktive Punkte hat (zufällige Lösung im Lösungsraum, mehrere Versuche);
   - ob für diese Lösung die zwölf Klassen [c_ω ⊗ q_ω] modulo V_I unabhängig sind (FC §5, Punkt 3);
   - b_I, und wenn möglich σ_a, σ_c, σ_b nach FC §1. Kontrolliere (V5): 2b_I ≥ 4s − 3r_I mit s = 12 und r_I = 2.
3. **Gegenprobe.** Rechne dasselbe für einen zufälligen zweidimensionalen Relationsraum auf zwölf zufälligen Geraden, ohne Hesse-Struktur. Dann siehst du, ob sich die Hesse-Konfiguration unterscheidet.

## Deutung (aus FC §5, nicht selbst erweitern)

- **Lösung mit σ_a = σ_c = 0:** Dann ist auch der lokale Schlupfweg widerlegt, und nur T und N können helfen.
- **Keine Lösung:** Dann ist der genaue Grund, also welche Gleichung oder welche Unabhängigkeit scheitert, der Kandidat für das fehlende Lemma. Beschreibe ihn so genau wie möglich.

## Ablage

- Programm: `erkundung/steigung-fuenf/claudecode-hesse-pruefstein.py` (Python 3, exakte Arithmetik über dem endlichen Körper, Code englisch).
- Bericht: `erkundung/steigung-fuenf/claudecode-hesse-pruefstein.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“). Er enthält die Modellierung, eine Tabelle je Körper und k, die unveränderte Rohausgabe und eine Zeile Ergebnis.
- Absätze tragen die Marke „gerechnet (Programm)“ oder „offen“. Keine Folgerungen über allgemeine Verfahren, keine Beweise.

## Grenzen

- Jeder Rechenblock dauert höchstens 30 Minuten, die ganze Sitzung höchstens etwa zwei Stunden.
- Keine Suche über alle Konfigurationen, nur Hesse und die Gegenprobe.
- Nach dem Öffnen des Pull Requests endet die Sitzung.

## Abgabe

Öffne einen Pull Request an `main` mit nur den beiden Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Hesse-Prüfstein für quadratische Pakete“. Lesenotiz und LOG schreibt der Begleitchat.
