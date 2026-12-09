Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: das endliche System SE9 im kleinsten Teilfall von (6,3,1)

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/char2-allgemein/claude/claudecode-a9-se9-system.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

Bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) ist der Fall mit sechs Λ-Geraden, drei defekten Geraden und einer Ausnahmegeraden E eingeengt (`chatgpt-a9-sechs-drei-eins.md`). Kleinster offener Teilfall: alle drei defekten Geraden leer (d_H = 0), Außengraph K₄ mit isoliertem Einerblock, zwei Restblöcke P, Q auf E mit κ_P κ_Q ≠ 0, alle g_H ≠ 0 (keine Einheitsrelation), gemeinsamer Schnittparameter β (SE5), dim J = 1, p_H = 6. ChatGPT §2 beschreibt dafür das System SE9. Bei SD6 hat die Arbeit am System ein kurzes Argument für den ganzen Typ ergeben (`claudecode-a9-sd6-system.md` §2.2); dasselbe ist hier das Ziel.

## Schritte

1. **Aufstellen.** Unbekannte und Gleichungen nach ChatGPT §2 (SE9 mit den echten RE1-Faktoren, zwei Basisrelationen aus C_Δ, dritte mit c_E = 1), dazu SE1 bis SE8 als Nebenbedingungen. Schreibe auf, welche Bedingungen Eingänge sind und wie sie eingehen.
2. **Reduzieren.** Suche zuerst nach einem kurzen Argument wie in `claudecode-a9-sd6-system.md` §2.2: Was erzwingen SE5 bis SE7 an den vier K₄-Knoten und an P, Q? Insbesondere: Liegt K₂(β) in W (dann die volle K₄-Fernrelation) oder nicht (dann β = α)? Wie verhält sich die volle Polynomgleichung RS7 an den Knoten?
3. **Entscheiden.** Gröbner-Basen über GF(2) für die reduzierten Teilsysteme (SymPy oder was installierbar ist), erschöpfende Suche über GF(4) und GF(8) wo machbar; Gegenproben, die zeigen, dass das Ergebnis an der entscheidenden Voraussetzung hängt.
4. **Nur wenn Schritt 3 leer ergibt:** Reichweite: Welche anderen Außengraphen aus SE1 und welche Kostenfälle fallen mit demselben Argument?

Abbruchregel: Ist das System im Zeitrahmen nicht entscheidbar, liefere die Liste der Unbekannten und Gleichungen, das reduzierte Teilsystem und die Stelle, an der es hakt.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sechs-drei-eins.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-r-hoechstens-sechs.md` (ganz) und `opus-gegenlesung-a9-r-hoechstens-sechs.md` (Übersicht)
- `erkundung/char2-allgemein/claude/chatgpt-a9-zwei-defekte-eine-ausnahme.md` §1.3, §1.4
- `erkundung/char2-allgemein/claude/claudecode-a9-sd6-system.md` (§2, §3) und `.py`
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle: eigene Rechnung)** oder **offen**. Tabelle der Unbekannten und Gleichungen, Ergebnis je Körper, Rohausgabe im Anhang, Aufruf und Laufzeit angeben. Für jedes kurze Argument einen Abschnitt „Offene Punkte für eine Gegenlesung“.
