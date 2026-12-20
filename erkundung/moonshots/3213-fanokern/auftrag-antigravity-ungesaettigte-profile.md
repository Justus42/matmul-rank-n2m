Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning high): binärer Dreizehner, ein globaler Ausschluss für den festen Fano-Zweig

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15) und `versuche/`. Auftragsnummer `antigravity-ungesaettigte-profile`.

## Lage, kurz

Frage ist, ob über F₂ ein Verfahren der Länge 64 für ⟨3,2,13⟩ existiert (über Körpern mit mindestens drei Elementen gibt es eines). Die gesättigten Profile sind erledigt (`erkundung/a10-a12/opus-moonshot-a13-f2.md`, `erkundung/a10-a12/chatgpt-a13-restfall.md`, ungegengelesen). Offen sind die ungesättigten Profile; dort bleibt ein fester Fano-Zweig mit 26 bis 28 Innentermen.

Lies dazu genau diese drei Berichte unter `erkundung/moonshots/3213-fanokern/`:
1. `chatgpt-3213-rand25-normalzeilen.md` (der Zweig und seine sieben Tabellenzeilen);
2. `chatgpt-3213-ausgabequotient.md` (Raum D der Ausgabereparaturen, exakter innerer Test);
3. `chatgpt-3213-zweig-28-36.md` (Zweig 28/36: Normalgleichungen immer lösbar, lokale Bausteine tragen nicht, alle 48 Profile offen).

Alle bisherigen Versuche sind lokal (Bausteine, Suchläufe, Filter). Sie leeren den Zweig nicht.

## Frage (eine)

Gibt es für den Zweig **28/36 (δ = 10, t = 5)** einen globalen Ausschluss, etwa über eine Rang- oder Dimensionsbilanz des ganzen inneren Resttensors, eine Invariante der drei Gruppen zusammen oder ein Argument, das die Fano-Struktur der Außenspaltung nutzt? Ein vollständiger Beweis ist nicht verlangt. Ein Ansatz, der einen Teil der 48 Profile sicher leert, ist ein Ergebnis.

Kontrolle: Benenne die Stelle, an der F₂ gebraucht wird. Über Körpern mit mindestens drei Elementen existiert ein 64er; ein Argument ohne F₂ ist falsch.

**Abbruchregel:** höchstens zwei Ansätze. Trägt keiner, beschreibe, wo jeder hängt, und höre auf. Keine anderen Zeilen der Tabelle, keine großen Suchläufe.

## Lieferung

Ein Bericht `erkundung/moonshots/3213-fanokern/antigravity-ungesaettigte-profile.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen; Rechnungen mit Programm und Ausgabe im Ordner daneben. Schreibe den Bericht selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
