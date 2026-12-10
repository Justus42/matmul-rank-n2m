Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Inzidenzen der Rang-eins-Terme mit den Kernräumen an HK-Verfahren

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/steigung-fuenf/claudecode-hk-inzidenzen.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Zweck

Nach der Zweitmeinung (`chatgpt-zweitmeinung-steigung.md`) ist der einzige konkrete Wiedereinstieg bei der Steigung 5 ein Inzidenzlemma für Fables lokale Identität (L_u) (`claude/fable-gemeinsame-groesse.md` §5): Es soll die Rang-eins-Terme eines Verfahrens mit den Kernräumen beider Seiten verbinden (Ebene im A_u, Zeilenraum von B_u). Diese Rechnung liefert die Daten dafür an echten Verfahren mit Δ_A = 0. Sie ist Fables Vorschlag §8.2, erweitert auf alle vorhandenen Verfahren mit Δ_A = 0. Es wird nichts bewiesen und nichts ausgeschlossen; gesucht sind Muster.

## Schritte

1. **Daten.** Alle Verfahren mit Δ_A = 0 aus `erkundung/claudecode-traeger-deltaA0.py` (16 mit r = 5m, 8 mit r > 5m), exakt über ℚ, dazu der HK5-Rahmen mit Basiswechsel (b₂ = 1) aus `opus-gegenlesung-rang-zwei-spalten.md` §2.2, falls rekonstruierbar. Je Verfahren: Kerntripel (A_u, B_u, C_u), Rang-eins-Terme (x_s, y_s, B_s, C_s).
2. **Inzidenztabellen je Rang-eins-Term s:** I_A(s) = {u : x_s ∈ im A_u}, I_B(s) = {u : Zeilenraum von B_s ⊆ Zeilenraum von B_u}, I_M(s) = {u : M_{s,u} = B_u C_s A_u ≠ 0}. Melde die Verteilung von (|I_A|, |I_B|, |I_M|) und ob I_A, I_B, I_M zusammenhängen (etwa I_M ⊆ I_A ∪ I_B).
3. **Doppeletikett und Diagonalform (Fable §1, §2):** Für Rang-eins-B_s das Paar (i, k) = (A-Punkt [y_s], B-Punkt [u_s]). Prüfe: w_{i(s)} ist Eigenvektor aller M_{s,u}; im doppelt exakten Fall ist M_{s,u} in der Basis (w_i, w_k) diagonal; π_{(i,k)} = π_{(k,i)} = Projektor auf Y_{ik}.
4. **(L_u) an echten Daten:** Prüfe die Identität Σ_s (y_s φ x_s) tr(ψ B_s) M_{s,u} = QP − tr(P) tr(Q) I₂ (P = φ A_u, Q = B_u ψ) für zufällige φ, ψ und jedes u, und die Auslöschung für φ = η ν_u. Melde, welche Terme in die Auslöschung eingehen (x_s ∉ im A_u) und wie sie sich gruppieren.
5. **Gegenproben:** dieselben Tabellen an den fünf Verfahren mit Δ_A > 0 (Klasse D+) aus demselben Skript.

Abbruchregel: Läuft Schritt 4 nicht im Zeitrahmen, Schritte 1 bis 3 und 5 vollständig liefern.

## Lies

- `erkundung/steigung-fuenf/claude/fable-gemeinsame-groesse.md` §1, §2, §5, §8
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md` §2, §3, §7
- `erkundung/claudecode-traeger-deltaA0.md` und `.py` (Datenquellen, (V1), (V2))
- `erkundung/steigung-fuenf/opus-gegenlesung-rang-zwei-spalten.md` §2.2

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle: eigene Rechnung)** oder **offen**. Tabellen für die Zahlen, ein kurzer Abschnitt „Beobachtete Muster“ mit höchstens fünf Punkten, Rohausgabe im Anhang, Aufruf und Laufzeit angeben.
