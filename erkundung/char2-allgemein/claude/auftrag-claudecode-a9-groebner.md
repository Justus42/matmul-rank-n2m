Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Machbarkeitsprobe für ein Gröbner-Zertifikat zu A₉ in Charakteristik 2

Modell: Opus 5.5, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle. Höchstens zwei Rechenblöcke zu je 30 Minuten.

Ergebnis: `erkundung/char2-allgemein/claude/claudecode-a9-groebner.md`, die Skripte daneben (`claudecode-a9-groebner*.py`, bei Bedarf Eingabedateien für das Rechenprogramm). Pull Request an `main`, Titel ohne Ziffern, Zahlwörter und Urteil. Dateien unter `lean/` und auf dem Zweig `stufe15` nicht anfassen.

## Hintergrund

**übernommen (Quelle)** — Für R(⟨3,2,9⟩) = 45 über jedem Körper fehlt nur noch der Fall A₉ in Charakteristik 2. Die Prosa hat ihn schrittweise eingeengt, aber nicht geschlossen:
- Übrig ist im einfachsten Spektralprofil 10 × (1,3) + 1 × (1,4) der Defektrang ρ = 3 (`claude/chatgpt-a9-saettigung.md` §5, `claude/chatgpt-a9-typ3.md` §4).
- Die übrigen Profile mit Σδ = 11 sind nicht behandelt.
- Der letzte Weg über dim C₄ ≥ 7 trägt nicht (`claude/claudecode-c4-blocksysteme.md` §1.3, §3.4): Mit vollen Geradendaten ist er gleich dem Ziel; der Hebel ist die Ergänzbarkeit zu zehn kubisch unisolventen Ω-Geraden.

**hergeleitet (Prosa)** — Neuer Zugang: Liegt die 1 im Ideal eines Polynomsystems über GF(2), das die Existenz eines A₉-Verfahrens beschreibt, dann hat das System in keinem Körper der Charakteristik 2 eine Lösung (Nullstellensatz über dem algebraischen Abschluss von GF(2)). Umgekehrt liefert ein Ideal ≠ (1) eine Lösung über einem endlichen Körper der Charakteristik 2, also einen Kandidaten für ein Gegenmodell. Ungleichungen gehen über Hilfsvariablen ein (u·x − 1). Nach `versuche/` und `erkundung/` wurde das noch nicht versucht.

## Ziel

Ein Ziel: **Feststellen, ob ein solches Zertifikat rechnerisch erreichbar ist.** Ein Abschluss von A₉ ist nicht verlangt.

1. **System aufstellen und zählen.** Schreibe zwei Fassungen als explizite Polynomsysteme über GF(2) auf, je mit Liste der Variablen, Gleichungen, Ungleichungen und Fundstelle jeder Bedingung:
   - **Fassung V (voll):** die A₉-Präsentation aus `chatgpt-a-familie-9-11.md` §2.4 und §3 für m = 9 in Charakteristik 2, mit den Normalformen aus §2.1, ohne die späteren Profil-Reduktionen. Sie deckt alle Spektralprofile zugleich ab.
   - **Fassung R (Rest):** das Profil 10 × (1,3) + 1 × (1,4) mit ρ = 3 nach `chatgpt-a9-saettigung.md` §5 und `chatgpt-a9-typ3.md` §4, mit den Bedingungen B1 bis B8 und L1 bis L9 aus `claudecode-c4-blocksysteme.md` §1.1 und §1.2 und den vollen Ω-Daten.

   Gib für jede Fassung an: Zahl der Variablen, der Gleichungen und ihrer Grade, der Ungleichungen; welche Bedingungen sich nicht als Polynomgleichung schreiben ließen, etwa Rangbedingungen, und wie du sie ersetzt hast (Minoren, Hilfsvariablen) oder dass du sie weggelassen hast. Eine weggelassene notwendige Bedingung macht das System schwächer; ein Zertifikat bleibt dann gültig, ein Ideal ≠ (1) beweist nichts. Eine zusätzliche, nicht belegte Bedingung macht ein Zertifikat ungültig. Kennzeichne beides.
2. **Werkzeug.** Prüfe, welches Programm Gröbner-Basen über GF(2) rechnen kann und hier läuft: Singular, Macaulay2, msolve oder als Notbehelf SymPy. Prüfe an einem kleinen Beispiel, dass das Programm wirklich in Charakteristik 2 rechnet. Nenne Version und Installationsweg.
3. **Rechnen.** Versuche die Gröbner-Basis zuerst für Fassung R, dann, wenn die Zeit reicht, für Fassung V oder eine Teilfamilie davon (etwa nach Festlegung der Blockzerlegung oder einzelner Punkte). Bevorzuge Fälle, die das Gegenbeispiel aus `claudecode-c4-blocksysteme.md` §3 enthalten. Bei 1 im Ideal: Kofaktoren ausgeben und die Identität unabhängig nachrechnen. Bei einem Ideal ≠ (1): Dimension und, wenn billig, einen Punkt über einem kleinen GF(2^k) angeben.

**Abbruchregel:** Lässt sich in Schritt 1 eine Fassung nicht eindeutig aus den Quellen aufstellen, liefere die Liste mit den offenen Punkten und rechne nur mit der anderen. Schließt keine Rechnung innerhalb der beiden Blöcke, liefere die Größen, den Rechenverlauf (Laufzeit, Speicher, größter Grad) und eine Schätzung, ob ein längerer Lauf oder ein anderes Programm Aussicht hätte. Kein Folgelauf ohne Absprache.

## Lies

Alle Pfade relativ zu `erkundung/char2-allgemein/`.

- `CLAUDE.md`, `versuche/`
- `chatgpt-a-familie-9-11.md` §0 bis §3 und §6
- `claude/chatgpt-a9-saettigung.md` §0 und §5, weitere Abschnitte nur bei Bedarf
- `claude/chatgpt-a9-typ3.md` §0, §2 und §4
- `claude/claudecode-c4-blocksysteme.md` ganz, mit Skript
- bei Bedarf `chatgpt-a9-uomega7-defektgerade.md`, `claude/opus-gegenlesung-a9-saettigung.md`, `claude/opus-gegenlesung-a9-typ3.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Lieferung

Bericht auf Deutsch, Absätze mit **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Am Anfang ein Urteil in drei Sätzen. Inhalt:

- beide Systeme mit Variablen, Gleichungen, Ungleichungen und Fundstellen, dazu die Größen;
- Programm, Version, Kontrollbeispiel in Charakteristik 2;
- je Rechnung: Fassung, Teilfamilie, Laufzeit, Ergebnis (1 im Ideal, Ideal ≠ (1) mit Dimension, oder abgebrochen);
- bei einem Zertifikat: die Kofaktoren als Datei und die unabhängige Nachrechnung;
- welche Prosa-Schritte ein Zertifikat für Fassung R noch voraussetzt (die Reduktionskette bis zum Profil), damit klar ist, was es allein trägt;
- Aufruf, Laufzeit, Rohausgabe, SHA-256 jeder Skript- und Eingabedatei.

Skripte mit festem Seed. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
