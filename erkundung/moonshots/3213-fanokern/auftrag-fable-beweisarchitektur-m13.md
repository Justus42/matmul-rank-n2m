Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Fable, Effort high): Beweisarchitektur für den binären Dreizehner

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Jeder Rechenblock dauert höchstens 30 Minuten. Auftragsnummer `fable-beweisarchitektur-m13`.

## Frage

Ist R_{F₂}(⟨3,2,13⟩) = 65, also gibt es kein binäres Verfahren der Länge 64? Über jedem Körper mit mindestens drei Elementen ist der Rang 64 (PALOMAR-2026-12-16-000056); über F₂ ist die Frage offen.

## Stand

- Nach den Restlisten (`erkundung/char2-allgemein/chatgpt-f2-kubik-m12-15.md`, Lean: `binary_rest_profile_thirteen` in `paket-f2-rest`) bleiben bei Länge 64 fünf Profile. 13.5 ist ausgeschlossen (`erkundung/moonshots/3213-fanokern/chatgpt-3213-modulprofil-13-5-ausschluss.md`, gegengelesen in `opus-gegenlesung-binaerer-abstieg.md`). Offen sind **13.3** und **13.7**, beide mit Moduldefekt eins; den Stand der übrigen Restprofile bei m = 13 prüfst du selbst an den Quellen.
- Dots letzter Versuch an 13.3 (`chatgpt-3213-profil-13-3-13-7.md`) findet ein gemeinsames Budget Σ rk 𝒟(a) ≤ 42 der drei binären Richtungen und einen linearen Quotienten vom Rang höchstens eins, aber keinen Ausschluss; er grenzt ab, warum die Werkzeuge aus C₁₂ hier nicht greifen.
- Die Arbeit am Fano-Zweig 28/36 (Lesenotiz unter `erkundung/moonshots/3213-fanokern/begleitchat-lesenotiz.md`) hat lokale Werkzeuge, aber seit 137 → 111 keinen Ausschluss gebracht.
- Bei m = 10 bis 12 hat deine Beweisarchitektur (`erkundung/a10-a12/fable-beweisarchitektur.md`) den Weg gezeigt, der jetzt in Lean steht; bei m = 12 hat C₁₂ eine lange Fallarbeit gebraucht.

**Nachtrag (21.12.2026, 15:30):** Dots Schranke 2g ≤ d + e (`erkundung/char2-allgemein/chatgpt-m15-frobenius-koszul.md`, noch nicht gegengelesen) schließt auch 13.7 aus; bei m = 13 bliebe nur 13.3, bei m = 14 und 15 je fünf Profile mit g = 0. Dot greift den Typ (4, 0, 1, 0) (13.3, 14.3, 15.3) an. Diesen Auftrag erst starten, wenn Dots Ergebnis vorliegt; dann gilt er für alle verbleibenden Profile bei m = 13 bis 15.

## Ziel

Ein Plan, der m = 13 über F₂ entscheidbar macht: einheitliche Argumente statt Fallarbeit, wo möglich, und eine Zerlegung in Schritte, die andere Agenten einzeln bearbeiten und prüfen können. Wo du einen Schritt selbst ausführst oder einen Ausschluss findest, umso besser. Wähle den Weg frei; Werkzeuge und Ergebnisse von m = 9 bis 12 und die Lean-Pakete unter `erkundung/char2-allgemein/lean/` darfst du nutzen.

**Abbruchregel:** höchstens zehn Rechenblöcke. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.

## Lieferung

Ein Bericht `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`, Programme mit Ausgaben unter `fable-beweisarchitektur-m13/`. Gescheiterte Ansätze nach `versuche/`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern und Zahlwörter.
