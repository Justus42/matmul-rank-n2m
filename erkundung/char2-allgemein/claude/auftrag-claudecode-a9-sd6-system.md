Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: das endliche System zum Typ SD6

Modell: Claude Opus in Claude Code. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle. Höchstens ein Rechenblock von 30 Minuten. Rückfragen an Justus.

Ergebnis: Bericht `erkundung/char2-allgemein/claude/claudecode-a9-sd6-system.md` mit Skript daneben, Pull Request an `main`. Titel ohne Ziffern (auch keine tiefgestellten), Zahlwörter und Urteil.

## Zweck

Bei A₉ (u_Ω = 7, dim D = 1, Charakteristik 2, ρ = 3) ist der Fall mit sieben Λ-Geraden und drei defekten Geraden auf den Typ SD6 reduziert (`chatgpt-a9-sieben-zwei-defekte.md` §1.4, gegengelesen in `opus-gegenlesung-a9-sieben-zwei-defekte.md`). Offen ist der Satz: Es gibt keine Daten vom Typ SD6. ChatGPT §2 beschreibt dafür ein endliches symbolisches System. Diese Rechnung stellt es für den kleinsten Kostentyp auf und entscheidet es, wo möglich.

## Schritte

1. **Aufstellen.** Kleinster Kostentyp aus ChatGPT §2: d_{H_j} = 2 für j = 1, 2, 3, vier aktive Partner, Doppelkonkurrenzen Q₁₁ = Q₁₂ und Q₂₁ = Q₂₃, die übrigen Punkte Q₁₃, Q₂₂ verschieden. Unbekannte und Gleichungen genau nach ChatGPT §2 und Opus §5 (mit π₀Φ_L(x, y) = (x + y)·λ_L(y a_L + b_L) ⊗ ν_L und der Definition von ψ̃_L dort). Keine freien Fehlerskalare je Block. Schreibe auf, welche Bedingungen Eingänge sind (Paarbasis aus LR10, Operatorfortsetzung) und wie sie eingehen.
2. **Reduzieren.** Normiere mit der projektiven Gruppe (vier Punkte in allgemeiner Lage), eliminiere lineare Unbekannte, melde Zahl der Unbekannten und Gleichungen.
3. **Entscheiden.** Gröbnerbasis oder Zerlegung über F₂ mit generischen Parametern, wo machbar; sonst erschöpfende Suche über GF(4) und GF(8) für die verbleibenden Parameter. Melde: leer, nicht leer (mit einer Lösung), oder nicht entschieden mit dem Grund.
4. **Nur wenn Schritt 3 leer ergibt:** derselbe Test für den Typ mit fünf Partnern (d_H-Summe fünf), soweit im Zeitrahmen.

Abbruchregel: Ist das System im Zeitrahmen nicht aufstellbar, liefere die vollständige Liste der Unbekannten und Gleichungen und die Stelle, an der das Aufstellen scheitert. Keine Profil-für-Profil-Arbeit.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-lambda-rho3.md` §0 bis §2
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5
- vorhandene Werkzeuge: `erkundung/char2-allgemein/reserve.py` und Skripte unter `erkundung/char2-allgemein/claude/` (GF(2^k)-Arithmetik), soweit nützlich

## Form

Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle: eigene Rechnung)** oder **offen**. Tabelle der Unbekannten und Gleichungen, Ergebnis je Körper, Rohausgabe im Anhang, Aufruf und Laufzeit angeben.
