Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Sonnet): Extremalprofil der Steigungszeilen

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Anlass

Fable (`erkundung/claude/fable-forschungsrichtung.md`, Richtung 1) liest die Zeilen der Untergrenze 63/13 als Kappe ℓ ≤ m + (7/6)·Δ_A. Mit r + ℓ = 6m + Δ_A folgt daraus r ≥ 5m − Δ_A/6, und 63/13 wird beim Profil (r, ℓ, Δ_A) = (63, 27, 12)·m/13 angenommen. Die Begleitdatei bestätigt die Kappe sinngemäß: „Eine Kappe ℓ ≤ m + cΔ_A führt erst bei c < 7/6 über 63/13 hinaus.“ Ob das Optimum des vollen Zeilensystems wirklich dort liegt und welche Profilkoordinaten dort aktiv sind, ist nicht gerechnet.

## Leseliste

- `erkundung/claude/fable-forschungsrichtung.md`, Richtung 1.
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`, §2: Aufspaltung, Δ_A und die Kappe.
- `erkundung/char2-allgemein/opus-kette-63-13.md` und `erkundung/char2-allgemein/pruefung-opus-kette-63-13.md`: die Kette der Zeilen zu 63/13.
- `erkundung/char2-allgemein/claude/fable-zweiv-lp.py` mit `fable-zweiv.md` und `fable-zweiv-2.md`: ein vorhandenes LP. Prüfe zuerst, ob es das System schon enthält, und baue darauf auf.
- `erkundung/quadratisch/chatgpt-grenzanalyse-steigung.md`: die Grenzanalyse mit allen bekannten Zeilen.
- `erkundung/lage-n2m.md`, Abschnitt „Stand nach m“, Absatz „Steigungen“: die Strata-Steigungen 73/15 und 243/50 (PR #555, nicht gegengelesen).

## Ziel

1. **System aufstellen:** das lineare Programm aller Zeilen, die zusammen 63/13 geben, normiert auf m = 1, in den Profilkoordinaten der Quellen (g, u, d_Ω, q, ℓ, Δ_A und weitere). Jede Zeile mit Quelle (Datei und Gleichungsnummer).
2. **Optimum:** das minimale r mit Primallösung (alle Koordinaten), dualem Zertifikat (welche Zeilen mit welchem Gewicht), den aktiven Zeilen und der Dimension der Optimalseite. Bestätigt sich das Profil (63, 27, 12)/13? Rechne exakt (Brüche, etwa mit `fractions` oder einem exakten LP-Löser), nicht nur in Gleitkomma.
3. **Hypothetische Zeilen:** Füge die Strata-Zeilen aus PR #555 einzeln und zusammen hinzu, als Hypothese gekennzeichnet, und melde jeweils das neue Optimum und Profil.
4. **Ansatzstelle:** Für jede aktive Zeile am Optimum: Wie stark verschiebt eine Verschärfung um ε das Optimum (Dualwert)? Daraus eine Liste, welche Zeile am meisten bringt.

## Ablage

- Programm: `erkundung/claudecode-extremalprofil.py` (Python 3, exakt, Code englisch).
- Bericht: `erkundung/claudecode-extremalprofil.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“), mit der Zeilentabelle samt Quellen, der Tabelle „Extremalprofil“, dem dualen Zertifikat, den Ergebnissen mit den hypothetischen Zeilen und der unveränderten Rohausgabe.
- Marken „gerechnet (Programm)“, „übernommen (Quelle)“ oder „offen“. Keine neuen Zeilen herleiten, keine Beweise.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Ist eine Zeile in den Quellen nicht eindeutig in Profilkoordinaten übersetzbar, nimm sie nicht auf. Benenne sie im Bericht mit dem Grund.
- Abbruch: Die Optimalseite hat Dimension über 2, oder die hypothetischen Zeilen bewegen das Optimum nicht. Dann gibst du den Stand aus.
- Nach dem Öffnen des Pull Requests endet die Sitzung.

## Abgabe

Öffne einen Pull Request an `main` mit nur den beiden Dateien. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Extremalprofil der Steigungszeilen“. Lesenotiz und LOG schreibt der Begleitchat.
